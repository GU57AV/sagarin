# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-18. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 18 Friday, 1982 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 89+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.7 points
per 40 minutes; pace = 69.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +7.16      376  |   +3.28   30 |   +3.88    4 |  +32.26   10 |  Vanderbilt
   2  Motiejus Krivas           =  +6.49      329  |   +4.00    9 |   +2.48   54 |  +24.01   88 |  Arizona
   3  Pryce Sandfort            =  +6.45      378  |   +5.13    1 |   +1.32  421 |  +24.50   76 |  Nebraska
   4  Quentin Coleman           =  +6.41      303  |   +4.78    3 |   +1.63  247 |  +31.28   12 |  Illinois
   5  Quinn Ellis               =  +6.34      409  |   +3.35   22 |   +2.98   16 |  +21.50  147 |  St. John's (NY)
   6  Dedan Thomas Jr.          =  +5.85      365  |   +3.35   23 |   +2.50   52 |  +23.62   96 |  Houston
   7  Donovan Dent              =  +5.70      424  |   +2.99   49 |   +2.71   30 |  +23.24  102 |  LSU
   8  Dallin Hall               =  +5.67      365  |   +4.12    6 |   +1.55  280 |  +28.88   24 |  Utah St.
   9  Andrej Stojakovic         =  +5.65      304  |   +5.03    2 |   +0.63  945 |  +30.63   14 |  Illinois
  10  Mason Falslev             =  +5.61      353  |   +4.14    5 |   +1.47  325 |  +29.30   22 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Brady Koehler             =  +5.50      380  |   +4.22    4 |   +1.28  441 |  +17.67  277 |  Notre Dame
  12  Caleb Holt                =  +5.41      362  |   +3.34   24 |   +2.07  114 |  +20.12  187 |  Arizona
  13  Austin Goosby             =  +5.40      349  |   +1.97  237 |   +3.43    9 |  +26.50   46 |  Texas
  14  Tounde Yessoufou          =  +5.40      313  |   +1.84  279 |   +3.56    6 |  +23.68   92 |  St. John's (NY)
  15  Jaeden Mustaf             =  +5.39      340  |   +2.69   77 |   +2.70   31 |  +27.25   40 |  Indiana
  16  Robert Wright III         =  +5.27      256  |   +3.92   11 |   +1.36  397 |  +26.23   50 |  BYU
  17  Shelton Henderson         =  +5.26      397  |   +0.98  736 |   +4.27    1 |  +25.47   62 |  Miami (FL)
  18  Tomislav Ivisic           =  +5.23      266  |   +3.70   13 |   +1.53  290 |  +33.14    7 |  Illinois
  19  Zavier Zens               =  +5.11      264  |   +3.46   18 |   +1.65  235 |  +31.07   13 |  Illinois
  20  Darren Harris             =  +5.00      357  |   +4.01    8 |   +0.99  628 |  +25.75   58 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Cruz Davis                =  +5.00      374  |   +1.04  687 |   +3.96    3 |  +22.79  112 |  Texas Tech
  22  Brayden Shorter           =  +4.93      291  |   +2.29  150 |   +2.64   37 |  +27.68   35 |  Murray St.
  23  Ethan Brown               =  +4.92      319  |   +3.04   45 |   +1.88  157 |  +29.34   21 |  Illinois
  24  Baba Oladotun             =  +4.91      216  |   +1.99  227 |   +2.92   21 |  +21.46  148 |  Maryland
  25  Brent Bland               =  +4.90      206  |   +2.97   50 |   +1.93  143 |  +33.98    3 |  Miami (FL)
  26  Johann Grünloh            =  +4.90      355  |   +1.78  305 |   +3.12   13 |  +23.60   97 |  Virginia
  27  Cayden Boozer             =  +4.82      281  |   +2.15  184 |   +2.67   34 |  +22.32  121 |  Duke
  28  Michael Ruzic             =  +4.81      283  |   +2.56   91 |   +2.25   85 |  +27.16   41 |  LSU
  29  Caleb Gaskins             =  +4.78      266  |   +1.57  389 |   +3.21   11 |  +32.73    9 |  Miami (FL)
  30  Joseph Tugler             =  +4.75      313  |   +2.86   54 |   +1.89  150 |  +22.11  126 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Ben Henshall              =  +4.75      267  |   +2.41  122 |   +2.34   72 |  +25.93   55 |  Ole Miss
  32  Jeremy Dent-Smith         =  +4.73      367  |   +3.68   14 |   +1.05  586 |  +13.81  458 |  Saint Mary's (CA)
  33  Royce Parham              =  +4.70      335  |   +2.67   79 |   +2.03  121 |  +21.55  143 |  Marquette
  34  Jalil Bethea              =  +4.68      274  |   +2.34  136 |   +2.34   73 |  +21.95  130 |  Pittsburgh
  35  Dovydas Butka             =  +4.66      359  |   +2.25  159 |   +2.41   61 |  +17.17  295 |  Boise St.
  36  Tre White                 =  +4.64      329  |   +2.30  146 |   +2.34   70 |  +18.57  242 |  Kansas
  37  Brandon Williams          =  +4.62      188  |   +2.73   68 |   +1.89  154 |  +33.77    4 |  UCLA
  38  Tyran Stokes              =  +4.59      257  |   +1.99  229 |   +2.60   41 |  +20.93  166 |  Kansas
  39  Asim Djulovic             =  +4.58      333  |   +3.38   20 |   +1.20  478 |  +16.72  311 |  Butler
  40  Kevair Kennedy            =  +4.56      389  |   +3.13   38 |   +1.43  364 |  +19.28  216 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Thijs De Ridder           =  +4.53      323  |   +2.73   70 |   +1.81  178 |  +24.34   80 |  Virginia
  42  Amari Allen               =  +4.52      390  |   +3.13   37 |   +1.38  381 |   +8.94  803 |  Alabama
  43  Lincoln Williams          =  +4.52      179  |   +3.36   21 |   +1.15  512 |  +33.71    5 |  Illinois
  44  Narcisse Ngoy             =  +4.51      177  |   +1.07  661 |   +3.44    8 |  +30.56   16 |  Auburn
  45  J.P. Estrella             =  +4.50      337  |   +3.59   15 |   +0.92  699 |  +11.86  591 |  Michigan
  46  Urban Klavzar             =  +4.49      281  |   +2.61   85 |   +1.89  153 |  +19.40  213 |  Florida
  47  Tre Singleton             =  +4.44      356  |   +1.18  602 |   +3.26   10 |  +21.01  162 |  Iowa St.
  48  Sadiq White Jr.           =  +4.43      273  |   +2.47  110 |   +1.96  139 |  +22.70  113 |  Syracuse
  49  Jaylen Petty              =  +4.43      311  |   +2.53   94 |   +1.89  151 |  +22.35  120 |  UCLA
  50  Ryan Prather Jr.          =  +4.42      351  |   +1.99  232 |   +2.43   57 |  +21.34  154 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Jeremy Fears Jr.          =  +4.41      321  |   +1.86  274 |   +2.55   46 |  +18.35  251 |  Michigan St.
  52  JJ Andrews                =  +4.38      213  |   +2.41  121 |   +1.97  136 |  +24.82   69 |  Arkansas
  53  Eric Dailey Jr.           =  +4.38      309  |   +1.90  259 |   +2.47   55 |  +22.63  114 |  UCLA
  54  Stefan Vaaks              =  +4.36      284  |   +3.27   32 |   +1.09  559 |  +28.98   23 |  Illinois
  55  John Mobley Jr.           =  +4.36      386  |   +3.30   29 |   +1.06  579 |  +12.49  545 |  Ohio St.
  56  Chase Foster              =  +4.35      383  |   +2.83   56 |   +1.52  301 |  +17.66  279 |  Pittsburgh
  57  Jake Hall                 =  +4.35      359  |   +2.35  131 |   +2.00  127 |  +13.13  500 |  New Mexico
  58  Adrien Stevens            =  +4.31      305  |   +2.53   95 |   +1.78  190 |  +21.54  144 |  Marquette
  59  David Punch               =  +4.30      347  |   +2.76   65 |   +1.54  286 |  +23.53   99 |  Texas
  60  Alijah Arenas             =  +4.29      400  |   +2.14  189 |   +2.16   99 |  +16.37  325 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Isaiah Johnson            =  +4.28      362  |   +2.09  202 |   +2.19   95 |  +21.62  140 |  Texas
  62  Damarion Dennis           =  +4.27      234  |   +1.34  506 |   +2.93   20 |  +28.25   28 |  Texas Tech
  63  Sam Lewis                 =  +4.26      332  |   +1.93  254 |   +2.34   74 |  +23.25  101 |  Virginia
  64  Samet Yigitoglu           =  +4.26      256  |   +1.68  345 |   +2.58   44 |  +28.00   31 |  Indiana
  65  Sebastian Williams-Adams  =  +4.25      286  |   +2.51  101 |   +1.75  193 |  +30.23   18 |  Vanderbilt
  66  Ace Glass III             =  +4.22      287  |   +2.37  129 |   +1.85  169 |  +30.25   17 |  Vanderbilt
  67  Sananda Fru               =  +4.22      273  |   +0.71  971 |   +3.51    7 |  +23.63   95 |  Marquette
  68  Simon Majok               =  +4.19      195  |   +1.55  400 |   +2.65   35 |  +22.98  106 |  Nevada
  69  Jamichael Stillwell       =  +4.17      243  |   +1.28  543 |   +2.89   22 |  +24.15   85 |  Texas Tech
  70  Adam Clark                =  +4.15      354  |   +2.23  164 |   +1.91  145 |  +21.20  159 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Adonis Ratliff            =  +4.14      226  |   +2.49  105 |   +1.66  234 |  +23.84   90 |  Southern California
  72  Braylon Mullins           =  +4.14      303  |   +3.10   40 |   +1.04  593 |  +19.61  203 |  UConn
  73  Kashie Natt               =  +4.13      342  |   +2.80   59 |   +1.32  416 |  +18.32  253 |  Oklahoma St.
  74  Josh Clark                =  +4.13      165  |   +2.64   83 |   +1.48  318 |  +29.74   20 |  Marquette
  75  Cale Jacobsen             =  +4.12      326  |   +1.04  685 |   +3.09   14 |  +21.06  161 |  Nebraska
  76  Peter Bandelj             =  +4.12      287  |   +1.59  385 |   +2.53   50 |  +17.22  293 |  Nevada
  77  Isaac Asuma               =  +4.11      357  |   +1.91  258 |   +2.20   93 |  +15.04  394 |  Minnesota
  78  Martin Somerville         =  +4.10      244  |   +2.59   87 |   +1.51  306 |  +25.01   68 |  West Virginia
  79  Layden Blocker            =  +4.09      310  |   +1.35  502 |   +2.75   29 |  +18.05  266 |  DePaul
  80  Tae Simmons               =  +4.08      224  |   +3.33   27 |   +0.74  837 |  +20.86  168 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Amadou Seini              =  +4.07      163  |   +1.57  388 |   +2.50   53 |  +30.61   15 |  West Virginia
  82  Matas Vokietaitis         =  +4.07      327  |   +1.39  471 |   +2.67   33 |  +24.45   77 |  Texas
  83  Thomas Haugh              =  +4.06      387  |   +3.49   17 |   +0.58  999 |  +13.92  446 |  Florida
  84  Moustapha Thiam           =  +4.06      230  |   +2.67   81 |   +1.39  377 |  +15.18  388 |  Michigan
  85  Jermaine O'Neal Jr.       =  +4.05      143  |   +2.32  139 |   +1.73  206 |  +35.78    2 |  SMU
  86  Ben Hammond               =  +4.05      331  |   +2.35  132 |   +1.70  219 |  +19.00  227 |  Virginia Tech
  87  Jayden Ross               =  +4.03      321  |   +1.99  230 |   +2.04  120 |  +19.45  211 |  UConn
  88  Jordan Scott              =  +4.02      266  |   +1.72  326 |   +2.30   78 |  +17.57  284 |  Michigan St.
  89  Chandler Bing             =  +4.01      297  |   +2.67   80 |   +1.34  404 |  +28.83   25 |  Vanderbilt
  90  Braden Huff               =  +4.01      314  |   +2.21  169 |   +1.80  182 |  +12.82  520 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Mihailo Petrovic          =  +3.99      213  |   +1.00  720 |   +2.99   15 |  +18.23  257 |  Seton Hall
  92  Elijah Perryman           =  +3.99      192  |   +2.59   86 |   +1.40  374 |  +26.13   52 |  Cincinnati
  93  Thomas Dowd               =  +3.99      270  |   +0.81  881 |   +3.18   12 |  +21.61  141 |  Auburn
  94  Ivan Kharchenkov          =  +3.98      351  |   +2.42  120 |   +1.55  277 |  +16.21  335 |  Arizona
  95  Cooper Koch               =  +3.97      305  |   +2.27  154 |   +1.70  218 |  +19.12  223 |  Iowa
  96  Kael Combs                =  +3.97      225  |   +2.69   74 |   +1.28  445 |  +21.87  132 |  Iowa
  97  Jacob Walker              =  +3.95      333  |   +2.22  165 |   +1.73  204 |  +18.42  249 |  Oklahoma St.
  98  Miles Sadler              =  +3.89      328  |   +2.71   71 |   +1.19  490 |  +20.26  184 |  West Virginia
  99  Brandon Bass Jr.          =  +3.89      222  |   +2.78   64 |   +1.11  544 |  +22.49  119 |  Florida St.
 100  Bryce Lindsay             =  +3.87      312  |   +2.81   58 |   +1.07  574 |  +22.83  109 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Leon Bond III             =  +3.86      209  |   +1.07  662 |   +2.79   26 |  +24.70   71 |  Iowa St.
 102  Santiago Trouet           =  +3.85      227  |   +1.43  457 |   +2.42   58 |  +26.06   53 |  Ole Miss
 103  Nojus Indrusaitis         =  +3.82      294  |   +3.04   43 |   +0.78  808 |  +14.45  421 |  California
 104  Robert Fields             =  +3.82      307  |   +2.51   98 |   +1.31  424 |  +20.74  172 |  Texas St.
 105  Tyler Tejada              =  +3.82      284  |   +2.39  125 |   +1.43  360 |  +20.43  179 |  Cincinnati
 106  Patrick Ngongba           =  +3.81      282  |   +0.96  756 |   +2.85   25 |  +18.00  269 |  Duke
 107  Leroy Blyden Jr.          =  +3.79      320  |   +1.20  594 |   +2.59   43 |  +17.59  282 |  Kansas
 108  Mason Williams            =  +3.78      267  |   +2.20  171 |   +1.58  266 |  +17.98  270 |  Seattle U
 109  Tamin Lipsey              =  +3.78      354  |   -0.49 2175 |   +4.27    2 |  +20.39  181 |  Iowa St.
 110  Chance Gladden            =  +3.76      271  |   +4.04    7 |   -0.28 1943 |  +17.04  298 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ryan Moesch               =  +3.75      312  |   +2.14  186 |   +1.61  254 |  +20.90  167 |  Syracuse
 112  Abdi Bashir Jr.           =  +3.75      292  |   +2.78   63 |   +0.97  655 |  +24.68   72 |  LSU
 113  Jalen Shelley             =  +3.74      309  |   +2.76   66 |   +0.98  638 |  +19.66  199 |  Texas A&M
 114  Hampton Sanders           =  +3.74      268  |   +2.95   51 |   +0.79  793 |  +16.31  329 |  Columbia
 115  Daniel Freitag            =  +3.72      355  |   +3.27   31 |   +0.45 1140 |  +20.07  191 |  Oregon St.
 116  Keanu Dawes               =  +3.72      234  |   +2.00  226 |   +1.72  212 |  +20.84  170 |  Kansas
 117  Leonardo Marangon         =  +3.71      190  |   +1.35  494 |   +2.36   67 |  +18.97  229 |  Providence
 118  Zak Smrekar               =  +3.70      367  |   +2.34  135 |   +1.36  395 |  +15.40  377 |  Boston College
 119  Mo Dioubate               =  +3.70      298  |   +2.37  128 |   +1.33  415 |  +22.80  111 |  LSU
 120  Luka Bogavac              =  +3.69      183  |   +1.71  334 |   +1.98  130 |  +23.58   98 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Silas Demary Jr.          =  +3.69      338  |   +2.35  134 |   +1.34  407 |  +17.29  290 |  UConn
 122  Blake Ellwein             =  +3.66      108  |   +1.81  289 |   +1.86  166 |  +26.80   43 |  South Dakota St.
 123  Joe Philon III            =  +3.66      222  |   +2.43  118 |   +1.23  460 |  +25.70   59 |  UCLA
 124  Mike McNair, Jr.          =  +3.66      316  |   +2.52   97 |   +1.14  518 |  +12.56  538 |  Maryland
 125  Brandon Benjamin          =  +3.66      238  |   +1.61  374 |   +2.05  118 |  +21.22  158 |  Boston College
 126  Coen Carr                 =  +3.65      238  |   +1.76  310 |   +1.89  156 |  +19.64  201 |  Michigan St.
 127  Berke Buyuktuncel         =  +3.61      295  |   +2.46  113 |   +1.15  511 |  +27.59   37 |  Vanderbilt
 128  Adam Olsen                =  +3.61      255  |   +1.44  445 |   +2.17   97 |  +20.94  164 |  Auburn
 129  Davi Remagen              =  +3.61      315  |   +2.48  108 |   +1.13  524 |   +9.36  764 |  UT Martin
 130  Justin Ray                =  +3.61      316  |   +3.92   10 |   -0.32 1987 |  +19.26  218 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Javan Buchanan            =  +3.60      224  |   +1.81  288 |   +1.79  186 |  +24.03   87 |  West Virginia
 132  Trevan Leonhardt          =  +3.60      206  |   +2.48  107 |   +1.12  536 |  +27.76   33 |  Nebraska
 133  Nikola Kusturica          =  +3.59      321  |   +1.72  327 |   +1.87  160 |  +19.84  197 |  UCLA
 134  Trey Kaufman-Renn         =  +3.59      289  |   +0.97  752 |   +2.63   39 |  +18.10  263 |  Kansas
 135  Jason Rivera-Torres       =  +3.59      294  |   +0.96  759 |   +2.63   38 |  +15.91  349 |  High Point
 136  Brayden Fagbemi           =  +3.58      140  |   +0.99  732 |   +2.60   42 |  +26.84   42 |  UC Davis
 137  Jackson Shelstad          =  +3.56      392  |   +1.31  527 |   +2.26   83 |  +10.09  728 |  Louisville
 138  Tim Ibukunoluwa           =  +3.55      471  |   +2.38  126 |   +1.17  500 |  +10.07  734 |  Siena
 139  Jayden Leverett           =  +3.55      111  |   +1.82  285 |   +1.73  205 |  +38.83    1 |  Vanderbilt
 140  Trevin Jirak              =  +3.55      227  |   +2.70   73 |   +0.85  746 |  +22.24  124 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  BJ Davis                  =  +3.55      361  |   +1.14  622 |   +2.41   60 |  +11.55  611 |  Creighton
 142  Gavin Hightower           =  +3.55      225  |   -0.31 2017 |   +3.86    5 |  +18.48  247 |  Providence
 143  Isaac Garrett             =  +3.54      302  |   +2.07  205 |   +1.48  324 |  +18.01  268 |  High Point
 144  Baye Ndongo               =  +3.54      383  |   +2.25  161 |   +1.29  437 |  +15.48  373 |  Pittsburgh
 145  Kur Teng                  =  +3.52      172  |   +2.68   78 |   +0.84  749 |  +24.10   86 |  Michigan St.
 146  JJ Mandaquit              =  +3.52      353  |   +1.81  290 |   +1.72  213 |  +16.20  336 |  Arizona
 147  Paul Djobet               =  +3.50      373  |   +1.99  231 |   +1.52  303 |  +18.51  245 |  Texas St.
 148  Josh Hubbard              =  +3.50      384  |   +1.80  292 |   +1.69  220 |  +12.13  573 |  Mississippi St.
 149  Jackson McAndrew          =  +3.50      242  |   +3.23   33 |   +0.26 1354 |  +15.78  354 |  Creighton
 150  Rodney Rice               =  +3.50      379  |   +1.77  307 |   +1.73  209 |  +15.97  346 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Aiden Sherrell            =  +3.49      349  |   +2.05  212 |   +1.45  352 |  +24.52   74 |  Indiana
 152  Nikos Chitikoudis         =  +3.49      192  |   +0.94  768 |   +2.55   47 |  +22.03  127 |  Xavier
 153  Kellen Pickett            =  +3.48      310  |   +2.28  152 |   +1.20  474 |  +14.96  401 |  Wright St.
 154  Seth Trimble              =  +3.48      246  |   +2.15  182 |   +1.33  413 |  +11.21  636 |  Louisville
 155  Mercy Miller              =  +3.48      337  |   +2.67   82 |   +0.81  774 |  +20.09  190 |  Houston
 156  Ilias Kamardine           =  +3.48      310  |   +1.14  619 |   +2.33   75 |  +21.42  151 |  Ole Miss
 157  Vincent Iwuchukwu         =  +3.46      295  |   +3.56   16 |   -0.10 1764 |  +17.50  285 |  Georgetown
 158  Kingston Tosi             =  +3.45      295  |   +2.31  143 |   +1.15  514 |  +25.96   54 |  Utah St.
 159  Blake Barkley             =  +3.45      260  |   +2.01  225 |   +1.45  350 |  +16.14  337 |  Grand Canyon
 160  Tyshawn Archie            =  +3.45      160  |   +1.54  404 |   +1.91  146 |  +32.79    8 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Damarius Owens            =  +3.44      183  |   +1.29  535 |   +2.15  101 |  +26.38   49 |  Marquette
 162  Jacob Cofie               =  +3.44      262  |   +0.66 1022 |   +2.78   27 |  +19.10  224 |  Southern California
 163  Omari Witherspoon         =  +3.40      268  |   +0.44 1235 |   +2.96   17 |  +22.80  110 |  George Washington
 164  Seydou Traore             =  +3.38      223  |   +2.21  170 |   +1.17  498 |  +22.60  116 |  West Virginia
 165  David Iweze               =  +3.37      114  |   +2.17  178 |   +1.20  477 |  +32.18   11 |  Cincinnati
 166  Trent Pierce              =  +3.37      293  |   +1.73  320 |   +1.64  243 |  +16.24  334 |  Missouri
 167  Nick Dorn                 =  +3.37      254  |   +1.79  296 |   +1.58  269 |  +24.77   70 |  Miami (FL)
 168  Na'jai Hines              =  +3.37      247  |   +2.55   92 |   +0.82  765 |  +19.98  193 |  UConn
 169  Sam Alexis                =  +3.37      219  |   +2.78   62 |   +0.58  994 |  +24.53   73 |  Indiana
 170  Toni Bryant               =  +3.36      309  |   +1.39  470 |   +1.97  135 |  +17.66  278 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Latrell Allmond           =  +3.36      187  |   +1.63  364 |   +1.74  198 |  +23.67   93 |  Oklahoma St.
 172  Keyshawn Hall             =  +3.36      384  |   +2.48  109 |   +0.88  722 |  +17.62  281 |  St. John's (NY)
 173  Will Hornseth             =  +3.36      289  |   +2.47  112 |   +0.89  715 |  +27.64   36 |  Utah St.
 174  Quentin Jones             =  +3.34      379  |   +2.85   55 |   +0.49 1100 |  +14.14  434 |  Saint Louis
 175  Braedan Lue               =  +3.32      179  |   +1.25  565 |   +2.07  113 |  +18.72  237 |  Tennessee
 176  Somto Cyril               =  +3.31      267  |   +1.34  504 |   +1.97  134 |  +26.49   47 |  Miami (FL)
 177  John Blackwell            =  +3.31      339  |   +1.60  378 |   +1.71  214 |  +16.54  319 |  Duke
 178  Alex Condon               =  +3.30      341  |   +2.02  222 |   +1.29  436 |  +13.84  455 |  Florida
 179  Junior County             =  +3.30      185  |   +1.79  299 |   +1.51  305 |  +21.37  153 |  UConn
 180  Lovro Urbiha              =  +3.30      276  |   +1.83  281 |   +1.47  332 |  +21.58  142 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Preston Edmead            =  +3.29      367  |   +3.75   12 |   -0.46 2162 |  +16.57  317 |  NC State
 182  Dante Allen               =  +3.29      372  |   +1.65  355 |   +1.63  244 |  +22.18  125 |  Miami (FL)
 183  Miles Heide               =  +3.28      198  |   +1.08  655 |   +2.19   94 |  +21.74  138 |  Virginia Tech
 184  Chauncey Wiggins          =  +3.25      155  |   +2.30  145 |   +0.95  672 |  +16.41  321 |  Gonzaga
 185  Dame Sarr                 =  +3.25      325  |   +1.25  562 |   +2.00  126 |  +17.22  292 |  Duke
 186  Pavle Nikolic             =  +3.25      168  |   +0.91  799 |   +2.34   71 |  +26.23   51 |  Murray St.
 187  Flory Bidunga             =  +3.24      345  |   +2.33  138 |   +0.91  708 |  +10.08  732 |  Louisville
 188  Solomon Callaghan         =  +3.24      303  |   +2.02  221 |   +1.22  466 |  +25.54   60 |  Utah St.
 189  Armelo Boone              =  +3.24      281  |   +0.93  784 |   +2.31   76 |   +8.93  805 |  Western Ky.
 190  London Jemison            =  +3.24      216  |   +3.40   19 |   -0.16 1826 |  +14.98  398 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Corey Hadnot II           =  +3.23      209  |   +1.35  496 |   +1.88  159 |  +23.98   89 |  Houston
 192  Taj DeGourville           =  +3.23      209  |   +1.61  375 |   +1.62  248 |  +21.97  129 |  Nebraska
 193  Abass Bodija              =  +3.22      262  |   +0.85  853 |   +2.38   65 |  +13.86  452 |  Fordham
 194  Joel Foxwell              =  +3.22      375  |   +1.40  469 |   +1.82  176 |  +13.71  465 |  Arizona St.
 195  Christian Bliss           =  +3.22      263  |   +0.98  740 |   +2.24   87 |  +15.51  368 |  Stanford
 196  Blake Harper              =  +3.21      310  |   +2.12  193 |   +1.08  562 |  +14.27  425 |  VCU
 197  Dra Gibbs-Lawhorn         =  +3.21      296  |   +1.05  672 |   +2.15  100 |  +20.94  165 |  Texas Tech
 198  MJ Collins                =  +3.20      298  |   +1.66  351 |   +1.54  284 |  +18.66  240 |  Cincinnati
 199  Collin Chandler           =  +3.20      268  |   +3.34   25 |   -0.14 1806 |  +19.33  214 |  BYU
 200  Jason Schofield           =  +3.19      234  |   +2.51   99 |   +0.68  899 |  +14.17  433 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Jaylen Crocker-Johnson    =  +3.19      345  |   +2.73   69 |   +0.45 1139 |  +12.77  525 |  Minnesota
 202  Chase McCarty             =  +3.18      198  |   +0.80  891 |   +2.39   62 |  +21.41  152 |  Houston
 203  Semaj Stampley            =  +3.18      242  |   +3.01   48 |   +0.17 1453 |  +13.80  459 |  South Dakota St.
 204  Derek Dixon               =  +3.18      361  |   +1.72  328 |   +1.46  340 |  +15.51  369 |  Arizona
 205  Ben Roseborough           =  +3.17      275  |   +2.12  194 |   +1.05  585 |  +12.94  511 |  Towson
 206  Aidan Mahaney             =  +3.17      242  |   +1.94  250 |   +1.23  461 |  +18.42  250 |  UC Santa Barbara
 207  Brock Harding             =  +3.16      372  |   +2.39  124 |   +0.77  816 |  +14.71  410 |  TCU
 208  Benjamin Bill             =  +3.16      302  |   +2.30  144 |   +0.85  743 |  +13.18  498 |  St. Bonaventure
 209  Elijah Williams           =  +3.16      206  |   +2.31  142 |   +0.85  745 |  +20.45  177 |  Baylor
 210  Gustav Winther            =  +3.15      203  |   +2.08  203 |   +1.07  573 |  +10.35  706 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Michael Gray Jr.          =  +3.15      210  |   +0.60 1075 |   +2.55   45 |  +16.27  331 |  Wichita St.
 212  Connor May                =  +3.14      161  |   +0.69  992 |   +2.45   56 |   +9.66  752 |  Yale
 213  Damon Wilkinson           =  +3.14      210  |   +1.23  578 |   +1.90  147 |  +22.53  118 |  Nebraska
 214  Tyler Betsey              =  +3.13      336  |   +2.15  183 |   +0.98  643 |  +17.23  291 |  BYU
 215  Chance Westry             =  +3.13      228  |   +1.50  415 |   +1.63  246 |  +19.66  198 |  Xavier
 216  Jamichael Davis           =  +3.12      226  |   +2.52   96 |   +0.60  977 |  +15.61  359 |  Rutgers
 217  RJ Keene                  =  +3.12      138  |   +1.55  401 |   +1.57  272 |  +24.51   75 |  NC State
 218  Brooks Bahr               =  +3.12      171  |   +1.57  392 |   +1.55  278 |  +21.07  160 |  BYU
 219  Jalen Stokes              =  +3.11      305  |   +1.48  426 |   +1.63  245 |  +13.43  483 |  UC Davis
 220  Rodney Brown Jr.          =  +3.11      232  |   +0.97  748 |   +2.14  103 |  +16.39  323 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jalen Reece               =  +3.11      163  |   +1.40  467 |   +1.71  217 |  +26.63   45 |  Texas A&M
 222  Juke Harris               =  +3.09      294  |   +0.98  734 |   +2.10  105 |  +13.19  497 |  Tennessee
 223  Mason Williams            =  +3.09      201  |   +2.13  191 |   +0.95  668 |  +15.33  381 |  Kentucky
 224  Ryder Frost               =  +3.09      172  |   +1.49  422 |   +1.60  256 |  +26.46   48 |  George Washington
 225  Christian Collins         =  +3.08      191  |   +1.35  498 |   +1.73  207 |  +18.84  233 |  Southern California
 226  Tyler Boston              =  +3.08      322  |   +0.13 1563 |   +2.95   18 |  +15.25  383 |  Seattle U
 227  Bryson Howard             =  +3.07      118  |   +1.45  438 |   +1.62  250 |  +28.10   30 |  Duke
 228  Brenen Lorient            =  +3.07      278  |   +2.18  174 |   +0.90  713 |  +19.97  195 |  West Virginia
 229  Sonny Wilson              =  +3.06      438  |   +3.21   34 |   -0.14 1813 |  +10.68  680 |  South Fla.
 230  Isiah Harwell             =  +3.06      285  |   +2.45  115 |   +0.61  963 |  +12.23  559 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Kyler Theophile           =  +3.06      247  |   +1.84  280 |   +1.22  462 |  +12.01  582 |  Kennesaw St.
 232  KJ Lewis                  =  +3.05      303  |   +1.32  520 |   +1.73  208 |  +17.39  287 |  Southern California
 233  Churchill Abass           =  +3.05      172  |   +2.31  141 |   +0.73  848 |  +13.23  491 |  UCF
 234  Dylan Mingo               =  +3.04      248  |   +1.36  486 |   +1.68  226 |  +17.87  273 |  Baylor
 235  Jordan Butler             =  +3.04      157  |   +1.65  357 |   +1.39  380 |  +18.59  241 |  Furman
 236  Isaiah West               =  +3.04      254  |   +0.17 1507 |   +2.86   24 |  +10.40  702 |  Belmont
 237  Jesse McCulloch           =  +3.04       90  |   +1.75  313 |   +1.28  443 |  +28.63   27 |  Michigan St.
 238  Anthony Robinson II       =  +3.03      230  |   +1.84  277 |   +1.18  492 |  +20.35  182 |  Florida St.
 239  Efrem Johnson             =  +3.03      211  |   +2.14  188 |   +0.89  717 |  +18.88  231 |  Virginia Tech
 240  Luke Ertel                =  +3.02      223  |   +2.32  140 |   +0.71  866 |  +11.25  633 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Gavin Walsh               =  +3.02      313  |   +2.79   61 |   +0.23 1391 |  +11.77  595 |  UNCW
 242  William Berg              =  +3.02      270  |   +1.54  405 |   +1.48  316 |  +14.96  400 |  Wichita St.
 243  Kimani Hamilton           =  +3.02      278  |   +1.56  395 |   +1.46  337 |  +13.87  451 |  Mississippi St.
 244  Warren Keel               =  +3.02      258  |   +1.92  255 |   +1.09  555 |   +2.66 1348 |  Radford
 245  Tomislav Buljan           =  +3.01      261  |   +2.35  133 |   +0.66  921 |  +13.70  466 |  Maryland
 246  Isaac Carr                =  +3.00      274  |   +1.26  554 |   +1.74  197 |  +18.15  261 |  Wake Forest
 247  Arafan Diane              =  +2.97      177  |   +1.12  633 |   +1.84  170 |  +25.19   66 |  Houston
 248  Ahmad Nowell              =  +2.96      229  |   +2.26  157 |   +0.70  872 |  +17.77  275 |  VCU
 249  Thierry Darlan            =  +2.95      241  |   +3.30   28 |   -0.35 2020 |  +11.14  643 |  Santa Clara
 250  DJ Hall                   =  +2.95      361  |   +2.41  123 |   +0.54 1039 |  +17.20  294 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Garrett Sundra            =  +2.94      281  |   +1.62  369 |   +1.32  419 |  +11.71  600 |  James Madison
 252  Chance Mallory            =  +2.94      314  |   +2.71   72 |   +0.23 1392 |  +20.35  183 |  Virginia
 253  Damari Wheeler-Thomas     =  +2.93      361  |   +2.56   89 |   +0.37 1230 |  +13.65  467 |  Boise St.
 254  Delrecco Gillespie        =  +2.92      267  |   +1.12  636 |   +1.81  179 |  +18.95  230 |  Houston
 255  Nasir Meyer               =  +2.92      336  |   +1.38  479 |   +1.54  285 |  +14.24  427 |  Wyoming
 256  Armoni Zeigler            =  +2.91      376  |   +1.26  555 |   +1.65  238 |  +13.52  476 |  Boston College
 257  Juan Fernández            =  +2.91      292  |   +1.24  574 |   +1.67  228 |  +13.96  440 |  South Carolina
 258  Jasper Johnson            =  +2.91      159  |   +1.02  701 |   +1.89  155 |  +15.72  357 |  Oregon
 259  Derrion Reid              =  +2.90      325  |   +1.11  640 |   +1.79  184 |  +14.61  414 |  Oklahoma
 260  Jack Stanton              =  +2.90      268  |   +2.16  181 |   +0.74  838 |   +7.39  931 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Caden Hinker              =  +2.90      256  |   +2.88   52 |   +0.01 1643 |  +12.82  519 |  Lamar University
 262  Jonathan Powell           =  +2.89      469  |   +1.04  686 |   +1.86  165 |  +13.49  478 |  Pittsburgh
 263  DeWayne Brown II          =  +2.89      322  |   +0.72  958 |   +2.17   96 |  +11.20  637 |  Tennessee
 264  Nolan Adekunle            =  +2.89      268  |   +1.86  271 |   +1.03  603 |  +22.61  115 |  Virginia
 265  Ismaila Diagne            =  +2.89      256  |   +0.69  998 |   +2.20   92 |  +10.32  710 |  San Francisco
 266  Karson Templin            =  +2.88      252  |   +2.54   93 |   +0.34 1261 |  +25.89   56 |  Utah St.
 267  Rowan Brumbaugh           =  +2.88      244  |   +1.38  482 |   +1.50  310 |  +15.19  385 |  SMU
 268  Jarin Stevenson           =  +2.87      299  |   +1.46  435 |   +1.42  370 |   +9.62  755 |  North Carolina
 269  Kenny Noland              =  +2.87      145  |   +0.79  893 |   +2.07  111 |  +17.71  276 |  Michigan
 270  Brian Carter Jr.          =  +2.86      291  |   +1.55  397 |   +1.30  429 |   +5.20 1110 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  DJ Thomas                 =  +2.85      269  |   +0.24 1437 |   +2.61   40 |  +17.29  289 |  TCU
 272  Nick Janowski             =  +2.85      399  |   +1.28  545 |   +1.58  268 |  +14.64  412 |  Davidson
 273  Billy Richmond III        =  +2.83      344  |   +1.74  319 |   +1.09  558 |  +14.54  419 |  Arkansas
 274  Luke Almodovar            =  +2.82      293  |   +2.44  116 |   +0.38 1213 |   +4.63 1164 |  Memphis
 275  François Wibaut           =  +2.82      203  |   +1.66  352 |   +1.16  506 |  +13.07  505 |  Penn St.
 276  Riley Allenspach          =  +2.81      141  |   +2.64   84 |   +0.17 1456 |  +25.37   64 |  Cincinnati
 277  Andrija Jelavic           =  +2.80      288  |   +1.66  349 |   +1.13  523 |  +12.18  568 |  Ohio St.
 278  Jayden Reid               =  +2.80      422  |   +1.46  433 |   +1.33  411 |   +4.72 1153 |  Memphis
 279  Chase Thompson            =  +2.79      317  |   +0.82  873 |   +1.98  131 |   +7.86  896 |  Clemson
 280  Bruce Branch III          =  +2.79      353  |   +0.15 1541 |   +2.65   36 |  +16.89  305 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Legend Smiley             =  +2.79      347  |   +3.04   46 |   -0.25 1905 |  +19.10  225 |  Oregon St.
 282  Kellen Thames             =  +2.78      280  |   +1.00  715 |   +1.78  189 |  +17.07  297 |  Saint Louis
 283  Miro Little               =  +2.78      223  |   +1.16  612 |   +1.62  251 |  +18.49  246 |  UC Santa Barbara
 284  Dillon Battie             =  +2.77      287  |   +2.50  104 |   +0.27 1351 |  +13.98  439 |  Wichita St.
 285  Tahj Staveskie            =  +2.77      251  |   +0.67 1017 |   +2.10  108 |  +12.91  515 |  Akron
 286  Jakai Newton              =  +2.76      331  |   +0.55 1119 |   +2.21   91 |   +6.16 1018 |  UMass Lowell
 287  Isaiah Denis              =  +2.76      113  |   +1.41  462 |   +1.35  399 |  +21.26  156 |  North Carolina
 288  Jeremiah Wilkinson        =  +2.76      212  |   +0.93  782 |   +1.83  173 |  +20.84  169 |  Arkansas
 289  Acaden Lewis              =  +2.76      426  |   +1.47  429 |   +1.28  442 |  +22.01  128 |  Miami (FL)
 290  Jahari Long               =  +2.75      318  |   +1.23  576 |   +1.52  299 |  +14.09  435 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Khadim Mboup              =  +2.75      213  |   +0.79  896 |   +1.96  138 |  +19.04  226 |  BYU
 292  Oziyah Sellers            =  +2.74      366  |   +1.01  708 |   +1.73  210 |  +13.09  504 |  SMU
 293  Darin Smith, Jr.          =  +2.74      206  |   +2.51  100 |   +0.23 1394 |  +16.03  342 |  Rutgers
 294  Divine Ugochukwu          =  +2.73      258  |   +0.71  962 |   +2.02  122 |  +22.30  123 |  LSU
 295  Malik Presley             =  +2.73      143  |   +1.39  474 |   +1.34  403 |  +23.76   91 |  George Mason
 296  Luigi Suigo               =  +2.73      259  |   +0.74  935 |   +1.99  129 |  +11.73  599 |  Villanova
 297  Trent Perry               =  +2.71      309  |   +0.66 1028 |   +2.05  117 |  +19.64  202 |  UCLA
 298  Kahmare Holmes            =  +2.69      190  |   +2.05  209 |   +0.64  940 |  +20.61  173 |  DePaul
 299  Felix Kossaras            =  +2.69      240  |   +0.95  762 |   +1.73  199 |  +22.99  105 |  George Washington
 300  George Kimble III         =  +2.68      198  |   +1.44  449 |   +1.25  453 |  +19.27  217 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Markus Burton             =  +2.68      332  |   +1.93  253 |   +0.75  826 |  +21.72  139 |  Indiana
 302  Zymicah Wilkins           =  +2.68      180  |   +3.07   41 |   -0.39 2082 |  +21.51  146 |  NC State
 303  Xaivian Lee               =  +2.68      251  |   -0.26 1961 |   +2.94   19 |  +12.57  537 |  Gonzaga
 304  Anthony Brown Jr          =  +2.68      202  |   +1.02  700 |   +1.66  233 |  +26.70   44 |  Vanderbilt
 305  Dimp Pernell              =  +2.67      311  |   +0.45 1226 |   +2.22   90 |  +19.56  207 |  Texas St.
 306  Christian Brown           =  +2.67       94  |   +1.24  573 |   +1.43  359 |  +33.37    6 |  Ole Miss
 307  Isaac Williams            =  +2.67      236  |   +0.93  779 |   +1.73  201 |  +17.82  274 |  Baylor
 308  Cam Hutson                =  +2.67      202  |   +2.22  166 |   +0.45 1147 |  +20.25  185 |  Saint Louis
 309  Skyy Clark                =  +2.66      393  |   +2.26  158 |   +0.41 1183 |  +18.69  239 |  LSU
 310  Tristan Reed              =  +2.65      222  |   +1.35  501 |   +1.31  427 |  +13.74  464 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Kam Williams              =  +2.64      159  |   +0.27 1414 |   +2.38   66 |  +12.88  516 |  Kentucky
 312  Vangelis Zougris          =  +2.64      374  |   +2.75   67 |   -0.12 1780 |  +10.62  686 |  Saint Mary's (CA)
 313  Alex Samodurov            =  +2.64      123  |   +0.97  743 |   +1.66  232 |  +19.17  220 |  North Carolina
 314  Marcus Scurry             =  +2.64      199  |   +1.94  251 |   +0.70  877 |  +11.57  609 |  SFA
 315  Alvaro Folgueiras         =  +2.64      302  |   +2.04  215 |   +0.59  980 |  +10.57  691 |  Louisville
 316  Tate Sage                 =  +2.63      239  |   +1.19  598 |   +1.44  355 |  +18.20  259 |  Iowa
 317  Quin Gorman               =  +2.63       90  |   +1.64  359 |   +0.98  640 |  +24.15   84 |  Stony Brook
 318  Jordan Ross               =  +2.63      283  |   +2.09  201 |   +0.54 1044 |  +11.35  627 |  California
 319  Taylen Kinney             =  +2.62      299  |   +1.66  354 |   +0.96  658 |  +15.52  367 |  Kansas
 320  T.O. Barrett              =  +2.62      166  |   +0.35 1321 |   +2.27   82 |  +28.75   26 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Pop Isaacs                =  +2.62      325  |   +1.43  456 |   +1.19  489 |  +13.85  454 |  Oklahoma
 322  Eduardo Klafke            =  +2.62      364  |   +2.69   75 |   -0.08 1740 |  +12.23  561 |  Butler
 323  Xavion Staton             =  +2.60      310  |   +2.50  103 |   +0.10 1526 |  +20.11  189 |  Oregon St.
 324  Sharron Young             =  +2.60      318  |   +0.73  951 |   +1.87  161 |   +5.85 1049 |  Western Ky.
 325  Rylan Griffen             =  +2.59      291  |   +0.17 1512 |   +2.42   59 |  +15.13  390 |  Texas A&M
 326  Kayden Mingo              =  +2.59      287  |   +1.60  379 |   +0.99  627 |  +13.94  442 |  Baylor
 327  Petar Majstorovic         =  +2.58      327  |   +1.83  282 |   +0.76  824 |   +8.79  818 |  Pepperdine
 328  Dior Johnson              =  +2.58      394  |   +2.17  177 |   +0.41 1179 |   +6.84  972 |  UCF
 329  Elijah Crawford           =  +2.58      325  |   +1.41  465 |   +1.17  499 |  +11.04  651 |  Villanova
 330  Myles Colvin              =  +2.57      201  |   +1.53  407 |   +1.05  588 |  +19.20  219 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Kristian Payne            =  +2.57      123  |   +0.86  842 |   +1.71  216 |  +14.28  424 |  CSU Bakersfield
 332  Paul McNeil, Jr.          =  +2.56      389  |   +1.98  233 |   +0.57 1001 |  +14.56  417 |  NC State
 333  Boden Kapke               =  +2.55      238  |   +2.05  210 |   +0.50 1095 |  +20.57  176 |  Nebraska
 334  Mading Kuany              =  +2.54      120  |   +0.93  778 |   +1.61  255 |  +21.52  145 |  Georgia
 335  Blue Cain                 =  +2.53      368  |   +1.33  510 |   +1.20  480 |  +11.61  607 |  Georgia
 336  Bangot Dak                =  +2.53      186  |   +1.50  414 |   +1.03  599 |  +27.71   34 |  Vanderbilt
 337  Jerrell Colbert           =  +2.53      153  |   +1.02  699 |   +1.51  308 |  +16.79  309 |  McNeese
 338  Josiah Lake II            =  +2.52      389  |   +2.18  173 |   +0.34 1259 |  +18.04  267 |  Oregon St.
 339  Michael Cooper            =  +2.52      293  |   +1.93  252 |   +0.59  987 |   +9.82  746 |  California
 340  Rihards Vavers            =  +2.52      352  |   +1.66  350 |   +0.86  740 |   +5.53 1077 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Kyle Jorgensen            =  +2.51      353  |   +1.27  548 |   +1.24  456 |   +6.07 1024 |  Colorado St.
 342  Fredrick King             =  +2.51      151  |   +2.05  214 |   +0.46 1134 |  +13.24  489 |  Creighton
 343  Daniel Culberson          =  +2.50      133  |   +0.88  824 |   +1.62  253 |  +12.69  530 |  CSUN
 344  Jacob Bannarbie           =  +2.50      244  |   +0.90  804 |   +1.60  257 |  +12.61  535 |  Providence
 345  Donovan Atwell            =  +2.49      240  |   -0.05 1745 |   +2.54   48 |  +17.66  280 |  Texas Tech
 346  Ethan Roberts             =  +2.49      310  |   +0.95  766 |   +1.55  281 |  +14.76  406 |  Notre Dame
 347  Keyshuan Tillery          =  +2.49      386  |   +1.84  278 |   +0.65  925 |   +9.78  748 |  Charlotte
 348  Latrell Davis             =  +2.49      289  |   +2.13  190 |   +0.35 1245 |  +13.22  493 |  San Diego St.
 349  Colin Porter              =  +2.48      137  |   +1.36  491 |   +1.12  532 |  +21.77  137 |  Marquette
 350  Josiah Moseley            =  +2.48      167  |   -0.41 2092 |   +2.89   23 |  +25.87   57 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Eemeli Yalaho             =  +2.48      169  |   +2.47  111 |   +0.01 1646 |  +20.21  186 |  NC State
 352  Gabriel Pozzato           =  +2.48      204  |   +1.76  312 |   +0.73  853 |  +19.15  221 |  Xavier
 353  Keitenn Bristow           =  +2.48      147  |   +0.95  765 |   +1.53  292 |  +16.91  303 |  Alabama
 354  Fred Payne                =  +2.47      309  |   +3.01   47 |   -0.54 2247 |   +9.13  787 |  Oregon
 355  Emmanuel Manyuon          =  +2.47      303  |   +0.16 1530 |   +2.31   77 |  +10.17  720 |  Marshall
 356  Mark Morano               =  +2.46      218  |   +1.21  589 |   +1.26  451 |  +24.15   83 |  Syracuse
 357  Elijah Fisher             =  +2.46      311  |   +1.34  505 |   +1.12  539 |  +12.13  572 |  Seton Hall
 358  Tom Koppens               =  +2.46      210  |   +2.21  168 |   +0.25 1373 |   +8.70  824 |  CSU Bakersfield
 359  Talis Soulhac             =  +2.46      275  |   +0.67 1012 |   +1.78  187 |  +21.26  157 |  Murray St.
 360  Parker Gerrits            =  +2.45      281  |   +0.88  827 |   +1.58  270 |  +14.99  396 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Gavin Ward                =  +2.45      267  |   +1.62  367 |   +0.82  762 |   +4.51 1177 |  William & Mary
 362  Tru Washington            =  +2.44      343  |   +0.90  813 |   +1.55  282 |  +13.20  496 |  Xavier
 363  Kyan Evans                =  +2.44      367  |   +1.45  443 |   +0.99  626 |  +10.97  657 |  Minnesota
 364  Luke Wilson               =  +2.43      232  |   +1.45  440 |   +0.99  635 |  +18.81  235 |  Syracuse
 365  Chaz Watson               =  +2.43      255  |   +1.83  284 |   +0.61  969 |  +10.85  667 |  Arkansas St.
 366  Kolby King                =  +2.43      203  |   +1.62  370 |   +0.81  772 |  +18.32  254 |  Auburn
 367  Evan Ipsaro               =  +2.42      270  |   +1.69  339 |   +0.74  843 |   +9.33  766 |  Miami (OH)
 368  Rubén Prey                =  +2.42      317  |   +0.83  863 |   +1.59  262 |  +16.28  330 |  St. John's (NY)
 369  Lateef Patrick Jr         =  +2.42      306  |   +3.04   44 |   -0.62 2324 |  +11.29  630 |  Fordham
 370  Antwone Woolfolk          =  +2.42      232  |   +0.43 1256 |   +1.99  128 |  +10.39  703 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Garwey Dual               =  +2.41      175  |   +1.39  473 |   +1.02  606 |  +14.97  399 |  Syracuse
 372  Drew Fielder              =  +2.41      274  |   +2.45  114 |   -0.04 1700 |   +7.24  945 |  Alabama
 373  Jaxon Kohler              =  +2.40      289  |   +2.05  208 |   +0.34 1260 |  +17.00  299 |  BYU
 374  ROBBIE.AVILA              =  +2.39      132  |   +1.52  409 |   +0.87  732 |  +16.10  340 |  TCU
 375  Jaden Toombs              =  +2.38      302  |   +1.88  268 |   +0.51 1080 |  +14.61  413 |  SMU
 376  Ben Kopetzki              =  +2.37      308  |   +1.26  559 |   +1.11  545 |   +5.20 1109 |  App State
 377  Cameron Williams          =  +2.36      114  |   +1.36  488 |   +1.00  621 |  +27.95   32 |  Duke
 378  Patton Pinkins            =  +2.36      282  |   +0.68 1002 |   +1.68  224 |  +20.42  180 |  Ole Miss
 379  Torey Alston              =  +2.36      252  |   +2.80   60 |   -0.44 2134 |  +15.07  393 |  VCU
 380  Jake Fiegen               =  +2.36      347  |   +0.20 1483 |   +2.16   98 |  +10.60  689 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Rakim Chaney              =  +2.36      344  |   +0.53 1139 |   +1.83  174 |   +7.42  928 |  Valparaiso
 382  Sebastian Wilkins         =  +2.36      199  |   +0.62 1054 |   +1.74  195 |  +17.10  296 |  Duke
 383  Dylan Grant               =  +2.36      235  |   +0.56 1113 |   +1.80  181 |  +13.82  457 |  Charlotte
 384  Jacobe Coleman            =  +2.35      307  |   +0.48 1184 |   +1.87  163 |   +0.33 1551 |  Sam Houston
 385  Kamrin Oriol              =  +2.35      162  |   +1.74  316 |   +0.61  967 |  +15.50  370 |  Akron
 386  Joson Sanon               =  +2.35      240  |   +1.77  309 |   +0.58  993 |  +20.44  178 |  West Virginia
 387  Jacob Patrick             =  +2.34       97  |   +1.35  493 |   +0.99  631 |  +24.41   78 |  SMU
 388  Jaylon Dean-Vines         =  +2.34      204  |   +1.47  430 |   +0.87  730 |  +12.49  544 |  McNeese
 389  Rueben Chinyelu           =  +2.34      293  |   +3.06   42 |   -0.72 2413 |  +13.51  477 |  Florida
 390  Jan Vide                  =  +2.34      116  |   +0.52 1153 |   +1.81  177 |  +25.53   61 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Mackenzie Mgbako          =  +2.34      333  |   +1.27  553 |   +1.07  572 |  +16.66  314 |  Texas A&M
 392  Jalen Haynes              =  +2.33      358  |   +1.96  241 |   +0.37 1221 |   +9.33  765 |  Southern Ill.
 393  Braden East               =  +2.33      132  |   +1.12  635 |   +1.21  470 |  +25.44   63 |  Houston
 394  Willie Burnett III        =  +2.33       94  |   +0.94  772 |   +1.39  378 |  +25.13   67 |  Mississippi St.
 395  Tahaad Pettiford          =  +2.32      255  |   +1.89  265 |   +0.43 1160 |  +16.55  318 |  Auburn
 396  Jake Ensminger            =  +2.31      348  |   +0.66 1027 |   +1.65  236 |   +8.70  823 |  Santa Clara
 397  Amari Evans               =  +2.31      208  |   +1.79  298 |   +0.52 1059 |  +25.31   65 |  Texas
 398  Martin Carrere            =  +2.31      119  |   +1.29  537 |   +1.02  608 |  +28.17   29 |  Virginia
 399  Jakub Nečas               =  +2.31      278  |   +0.76  917 |   +1.55  283 |  +14.99  397 |  South Carolina
 400  Terry Copeland Jr.        =  +2.31      169  |   -0.04 1738 |   +2.34   69 |  +16.82  308 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Trent Lincoln             =  +2.30      145  |   +0.19 1494 |   +2.12  104 |  +22.55  117 |  TCU
 402  Robert Miller III         =  +2.30      198  |   +1.36  490 |   +0.94  682 |  +22.85  108 |  Miami (FL)
 403  Dominick Stewart          =  +2.30      361  |   +1.32  522 |   +0.98  637 |   +7.35  937 |  Richmond
 404  Jordan Burks              =  +2.30      268  |   +2.35  130 |   -0.05 1709 |  +15.54  365 |  Oklahoma St.
 405  Drew Cooper               =  +2.30      154  |   +1.10  648 |   +1.20  475 |   +2.31 1372 |  Southeast Mo. St.
 406  Davion Thompson           =  +2.29      299  |   +2.12  198 |   +0.18 1447 |  +14.93  402 |  Arkansas
 407  Matas Deniusas            =  +2.29      241  |   +1.20  597 |   +1.09  557 |  +16.24  333 |  Rhode Island
 408  Ofri Naveh                =  +2.29      299  |   +1.49  420 |   +0.80  787 |   +4.23 1206 |  Middle Tenn.
 409  Jonah Butler              =  +2.28      154  |   +1.49  421 |   +0.79  794 |  +16.37  326 |  Stony Brook
 410  James Scott               =  +2.28      318  |   +1.70  336 |   +0.58  990 |  +12.09  575 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Azavier Robinson          =  +2.28      193  |   +2.50  102 |   -0.22 1880 |  +21.84  134 |  UCLA
 412  Austin Herro              =  +2.28      250  |   +1.80  293 |   +0.47 1121 |   +9.20  783 |  St. Thomas (MN)
 413  Chris Howell              =  +2.26      222  |   +1.55  399 |   +0.71  860 |  +12.24  558 |  New Mexico
 414  Cade Phillips             =  +2.26      143  |   +0.80  886 |   +1.46  339 |  +30.09   19 |  Texas A&M
 415  Gallagher Placide         =  +2.26      250  |   +1.22  585 |   +1.04  591 |  +18.98  228 |  Wake Forest
 416  Jean Aranguren            =  +2.26      265  |   +1.68  348 |   +0.58  991 |  +19.98  192 |  George Washington
 417  Luke Moore                =  +2.26      264  |   +0.83  862 |   +1.43  363 |   +0.57 1519 |  Central Ark.
 418  Chris Davis Jr            =  +2.26      384  |   +1.74  317 |   +0.52 1069 |  +10.09  730 |  South Fla.
 419  Kalu Anya                 =  +2.26      160  |   +0.62 1055 |   +1.64  242 |  +22.30  122 |  Virginia
 420  Samis Calderon            =  +2.25      264  |   +0.31 1366 |   +1.94  142 |  +12.74  527 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Tylik Weeks               =  +2.24      376  |   +1.10  646 |   +1.15  515 |   +4.14 1215 |  Memphis
 422  Caleb Williams            =  +2.24      255  |   +1.68  344 |   +0.56 1018 |  +15.41  375 |  Georgetown
 423  Jayden Thomas             =  +2.24      177  |   +0.90  808 |   +1.34  402 |   +6.02 1028 |  North Dakota
 424  Josh Gatete               =  +2.24      216  |   +1.59  383 |   +0.65  930 |   +9.50  758 |  Air Force
 425  Antwane Daniels           =  +2.24      148  |   +0.14 1546 |   +2.10  109 |  +13.21  495 |  Kennesaw St.
 426  Lefteris Liotopoulos      =  +2.24      192  |   +0.97  744 |   +1.26  449 |  +18.33  252 |  St. John's (NY)
 427  Matt Able                 =  +2.24      317  |   +2.06  206 |   +0.18 1442 |   +7.89  891 |  North Carolina
 428  Kanon Catchings           =  +2.23      337  |   +1.12  631 |   +1.10  549 |  +10.93  660 |  Georgia
 429  Christian Gurdak          =  +2.23      253  |   +2.14  187 |   +0.09 1544 |  +11.69  603 |  Rutgers
 430  Dillan Shaw               =  +2.23      380  |   +1.44  447 |   +0.79  798 |  +12.00  583 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Micah Robinson            =  +2.22      366  |   +2.03  219 |   +0.19 1430 |  +12.99  509 |  TCU
 432  Baraka Okojie             =  +2.22      302  |   +0.33 1343 |   +1.89  152 |  +15.49  372 |  George Mason
 433  Sebastian Rancik          =  +2.22      380  |   +2.27  155 |   -0.05 1706 |  +14.69  411 |  Florida St.
 434  Amarri Monroe             =  +2.22      230  |   +2.25  160 |   -0.03 1690 |  +18.82  234 |  Syracuse
 435  ZZ Clark                  =  +2.22      226  |   +1.43  460 |   +0.79  792 |   +5.28 1102 |  William & Mary
 436  Carmelo Pacheco           =  +2.22      240  |   +3.11   39 |   -0.89 2572 |   +8.26  859 |  UCF
 437  Nikola Dzepina            =  +2.22      328  |   +1.44  448 |   +0.78  806 |   +6.61  981 |  Washington
 438  Deron Rippey Jr.          =  +2.21      142  |   +0.35 1329 |   +1.87  162 |  +21.45  149 |  Duke
 439  Aaron Bradshaw            =  +2.21      193  |   +0.76  916 |   +1.45  348 |   +5.80 1054 |  Tennessee St.
 440  Wes Enis                  =  +2.21      386  |   +1.57  387 |   +0.63  942 |   +8.82  817 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Jaden Matingou            =  +2.21      190  |   +0.35 1327 |   +1.86  164 |  +10.75  674 |  Hawaii
 442  Khaden Bennett            =  +2.20      321  |   +1.79  297 |   +0.41 1175 |  +13.10  502 |  Wyoming
 443  Tyler Johnson             =  +2.20      242  |   +0.67 1014 |   +1.53  294 |  +15.87  351 |  Virginia Tech
 444  Tyler Perkins             =  +2.20      355  |   +0.10 1598 |   +2.10  106 |   +9.24  779 |  Villanova
 445  Jalen Cox                 =  +2.19      137  |   +0.41 1269 |   +1.78  188 |  +24.22   82 |  Southern California
 446  Derwin Hodge              =  +2.19      200  |   +0.52 1147 |   +1.66  231 |   +2.81 1334 |  South Carolina St.
 447  Jaden Henley              =  +2.19      350  |   +0.11 1573 |   +2.07  112 |  +10.48  695 |  Grand Canyon
 448  B.J. Edwards              =  +2.18      331  |   +1.43  453 |   +0.75  835 |  +12.31  556 |  Oklahoma
 449  Franck Kepnang            =  +2.18       98  |   -0.08 1781 |   +2.26   84 |  +17.90  272 |  Kentucky
 450  Andrija Grbovic           =  +2.18      145  |   +0.82  870 |   +1.36  390 |  +19.53  208 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Kaspar Sepp               =  +2.18      221  |   +1.34  509 |   +0.83  755 |   +8.86  813 |  Cornell
 452  Shaun Arnold              =  +2.17      206  |   +0.98  738 |   +1.19  486 |  +10.26  712 |  Tennessee Tech
 453  Bubz Alvarez              =  +2.17      221  |   +1.06  669 |   +1.11  542 |  +11.04  650 |  Houston Christian
 454  Tavari Johnson            =  +2.17      335  |   +2.13  192 |   +0.04 1603 |   +5.56 1075 |  Col. of Charleston
 455  Jordan Smith Jr           =  +2.17      303  |   +2.30  147 |   -0.13 1793 |  +12.62  534 |  Arkansas
 456  Jaylen Lawal              =  +2.16      268  |   +0.78  903 |   +1.38  383 |  +13.58  472 |  Tulsa
 457  Efe Demirel               =  +2.16      297  |   +0.86  841 |   +1.30  430 |  +10.61  688 |  Grand Canyon
 458  Jordan Pope               =  +2.16      329  |   +1.79  300 |   +0.38 1219 |  +15.61  360 |  Texas A&M
 459  Fedor Zugic               =  +2.16      235  |   +0.60 1073 |   +1.56  275 |  +11.24  634 |  Santa Clara
 460  Colben Landrew            =  +2.15      325  |   +1.15  616 |   +1.01  618 |  +13.88  450 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Jahnathan Lamothe         =  +2.15      240  |   +0.46 1208 |   +1.69  222 |  +10.17  719 |  UNCW
 462  Mantas Juzenas            =  +2.15      458  |   +2.11  200 |   +0.04 1610 |   +8.92  807 |  Saint Mary's (CA)
 463  Terrence Hill Jr.         =  +2.13      305  |   +0.07 1628 |   +2.06  116 |  +10.61  687 |  Tennessee
 464  Elyjah Freeman            =  +2.13      302  |   +1.27  546 |   +0.85  742 |  +20.57  175 |  Texas
 465  Kalek House               =  +2.13      227  |   +0.65 1037 |   +1.48  321 |  +13.59  471 |  Xavier
 466  Shon Abaev                =  +2.13      191  |   +0.91  798 |   +1.21  467 |  +21.85  133 |  Florida St.
 467  Ted Neal                  =  +2.13      178  |   +0.89  815 |   +1.23  458 |   +9.26  775 |  App State
 468  Logan Carey               =  +2.12      183  |   +1.06  667 |   +1.06  577 |  +14.08  436 |  Saint Joseph's
 469  Josh Scovens              =  +2.12      418  |   +0.98  735 |   +1.14  522 |  +13.21  494 |  Davidson
 470  Jaxon Johnson             =  +2.10      161  |   +1.10  647 |   +1.00  620 |  +11.03  653 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Caleb Williams            =  +2.10      194  |   +1.96  240 |   +0.14 1482 |  +16.13  338 |  Auburn
 472  Chris Loofe               =  +2.10      238  |   +0.69  989 |   +1.41  373 |  +15.11  391 |  Tulsa
 473  Malique Ewin              =  +2.09      249  |   +2.24  163 |   -0.15 1816 |   +9.27  774 |  Oregon
 474  Aaron McGee               =  +2.09      297  |   +1.10  641 |   +0.99  636 |  +10.71  679 |  Arkansas St.
 475  Christian Hammond         =  +2.08      279  |   +1.91  257 |   +0.17 1452 |  +15.73  356 |  NC State
 476  Denzel Aberdeen           =  +2.08      339  |   +2.28  151 |   -0.20 1860 |  +11.32  629 |  Florida
 477  Peyton Law                =  +2.08      223  |   +0.53 1145 |   +1.55  276 |   +6.11 1020 |  South Alabama
 478  Darrion Williams          =  +2.08      254  |   +1.33  514 |   +0.75  830 |  +16.38  324 |  Texas Tech
 479  Austin Rapp               =  +2.08      224  |   +1.26  556 |   +0.81  770 |   +9.03  797 |  Wisconsin
 480  Brandon Lee               =  +2.07      295  |   +2.25  162 |   -0.18 1840 |   +9.19  785 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Trey Parker               =  +2.07      257  |   +0.22 1463 |   +1.85  167 |  +12.45  546 |  Seton Hall
 482  Arminas Vilkas            =  +2.07      246  |   +1.36  487 |   +0.70  871 |   +7.38  932 |  UT Martin
 483  Roko Prkačin              =  +2.06      302  |   +2.15  185 |   -0.08 1745 |   +7.74  904 |  Penn St.
 484  Blake Buchanan            =  +2.06      250  |   -0.32 2027 |   +2.38   63 |  +19.84  196 |  Iowa St.
 485  Aden Holloway             =  +2.06      315  |   +1.71  331 |   +0.35 1250 |   +4.12 1217 |  Alabama
 486  Cole Franklin             =  +2.06      232  |   +1.16  609 |   +0.90  712 |   +7.47  925 |  North Texas
 487  Ayden Evans               =  +2.06      251  |   +0.31 1363 |   +1.75  191 |   +1.10 1471 |  Maine
 488  Curtis Givens III         =  +2.05      151  |   +0.52 1154 |   +1.53  295 |  +14.22  429 |  Ohio St.
 489  Hudson Greer              =  +2.05      226  |   +0.05 1640 |   +2.00  125 |  +10.62  685 |  Creighton
 490  Justin Begg               =  +2.05      256  |   +1.35  500 |   +0.70  883 |   +0.06 1574 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Zvonimir Ivisic           =  +2.05      126  |   +0.45 1224 |   +1.59  259 |  +27.49   38 |  Illinois
 492  Jaden Bailes              =  +2.05      200  |   +0.71  973 |   +1.34  406 |  +15.79  353 |  Seattle U
 493  Anthony Felesi            =  +2.05      322  |   -0.19 1889 |   +2.24   88 |  +15.03  395 |  Oklahoma St.
 494  Aginaldo Neto             =  +2.04      383  |   +1.16  614 |   +0.89  720 |  +11.39  623 |  Boise St.
 495  Karim Rtail               =  +2.04      210  |   +3.18   35 |   -1.14 2770 |   +5.49 1086 |  Campbell
 496  Josh Pascarelli           =  +2.03      398  |   +0.61 1060 |   +1.42  367 |   +3.38 1284 |  Colorado St.
 497  Louie Semona              =  +2.03      159  |   +1.31  526 |   +0.72  856 |  +11.44  618 |  Illinois St.
 498  Layne Taylor              =  +2.03      407  |   +0.88  825 |   +1.15  516 |   +6.94  968 |  Arkansas St.
 499  Sayerr Senghore           =  +2.02       99  |   +1.82  287 |   +0.21 1409 |  +13.54  474 |  Binghamton
 500  Ousmane Ndiaye            =  +2.02      170  |   +1.78  301 |   +0.24 1389 |  +11.21  635 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Alex Zakheim              =  +2.02      163  |   +1.23  575 |   +0.78  804 |  +11.36  625 |  Boston U.
 502  Chris Tadjo               =  +2.02      213  |   +0.69  997 |   +1.33  414 |  +12.21  565 |  Santa Clara
 503  Ege Demir                 =  +2.01      208  |   +0.99  722 |   +1.02  609 |  +13.39  485 |  Duquesne
 504  Kamai Samuels             =  +2.01      251  |   +2.29  149 |   -0.29 1952 |   +8.74  820 |  Tennessee Tech
 505  Nolan Minessale           =  +2.01      210  |   +0.27 1406 |   +1.73  203 |  +19.28  215 |  Marquette
 506  Kevin Overton             =  +2.00      229  |   -0.22 1924 |   +2.23   89 |  +17.47  286 |  Auburn
 507  CJ Shaw                   =  +2.00      246  |   +0.58 1085 |   +1.42  365 |  +15.95  348 |  UC Santa Barbara
 508  Drayton Jones             =  +2.00      286  |   +1.32  519 |   +0.68  907 |  +12.02  581 |  Butler
 509  Jonah Hinton              =  +2.00      301  |   +1.68  343 |   +0.31 1297 |  +13.94  443 |  Rhode Island
 510  Benjamin Ahmed            =  +2.00      139  |   +0.33 1342 |   +1.67  229 |  +21.94  131 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Mason Bendinger           =  +1.99      177  |   +1.86  272 |   +0.13 1494 |  +11.76  598 |  Western Mich.
 512  Zaide Lowery              =  +1.99      222  |   -0.06 1756 |   +2.05  119 |  +10.11  723 |  Dayton
 513  Joe Sterling              =  +1.99      154  |   +1.24  571 |   +0.75  834 |  +24.22   81 |  Texas
 514  Kendyl Sanders            =  +1.98      127  |   +1.38  480 |   +0.60  974 |  +18.21  258 |  Mississippi St.
 515  Brett Decker Jr.          =  +1.98      232  |   +1.69  341 |   +0.29 1322 |  +16.99  301 |  Baylor
 516  Jovan Milicevic           =  +1.98      314  |   +0.72  961 |   +1.27  447 |  +13.60  470 |  Xavier
 517  Daniel Jacobsen           =  +1.98      315  |   +1.78  302 |   +0.19 1423 |   +7.98  885 |  Purdue
 518  Gage Mayfield             =  +1.98       94  |   +0.54 1134 |   +1.44  354 |  +21.83  135 |  Oklahoma
 519  Jimmie Williams           =  +1.97      229  |   +1.50  419 |   +0.48 1118 |  +11.09  645 |  Ohio St.
 520  Dusty Stromer             =  +1.97      349  |   +1.53  406 |   +0.45 1149 |   +9.06  792 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Mike Nwoko                =  +1.97      278  |   +0.54 1130 |   +1.43  358 |  +13.77  462 |  Xavier
 522  Enel St. Bernard          =  +1.97      259  |   +0.99  730 |   +0.99  633 |   +0.37 1547 |  Sam Houston
 523  David Douglas Jr.         =  +1.97      311  |   +2.04  217 |   -0.07 1732 |   +5.98 1036 |  NIU
 524  Mark Mitchell             =  +1.97      242  |   +1.70  335 |   +0.27 1352 |  +16.32  327 |  Missouri
 525  Barrington Hargress       =  +1.96      355  |   +1.63  363 |   +0.34 1270 |   +7.35  935 |  Colorado
 526  Joah Chappelle            =  +1.96      230  |   +0.64 1049 |   +1.32  417 |   +7.85  899 |  Tulane
 527  Xavier Edmonds            =  +1.96      270  |   +1.04  682 |   +0.92  703 |  +14.71  409 |  TCU
 528  Frankquon Sherman         =  +1.96      241  |   +0.48 1182 |   +1.47  326 |  +13.44  482 |  High Point
 529  Jevon Hill                =  +1.96      229  |   +1.98  234 |   -0.02 1683 |  +11.88  590 |  San Diego
 530  Tariq Francis             =  +1.95      304  |   +1.60  377 |   +0.35 1248 |  +10.32  709 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Jacob Lanier              =  +1.95      101  |   +1.02  696 |   +0.93  689 |  +27.45   39 |  Nebraska
 532  Noah Taitz                =  +1.95      153  |   +0.83  864 |   +1.12  534 |   +3.14 1301 |  Lindenwood
 533  C.J. Cox                  =  +1.95      297  |   +2.26  156 |   -0.32 1985 |   +8.16  871 |  Purdue
 534  Brigham Rogers            =  +1.94      316  |   +0.28 1403 |   +1.67  230 |  +19.59  205 |  Murray St.
 535  Naithan George            =  +1.94      427  |   +0.73  952 |   +1.21  469 |  +12.58  536 |  Pittsburgh
 536  Jahari Williamson         =  +1.94      331  |   +0.47 1200 |   +1.47  328 |   +7.22  949 |  Pepperdine
 537  Jax Kerr                  =  +1.94      189  |   +1.88  266 |   +0.05 1589 |  +18.17  260 |  Saint Louis
 538  Caleb Embeya              =  +1.93      195  |   +1.35  495 |   +0.58  997 |  +11.55  612 |  Towson
 539  Josiah Sanders            =  +1.93      117  |   +1.30  528 |   +0.63  948 |   +2.76 1338 |  Montana
 540  Fawaz "Tacko" Ifaola      =  +1.93      196  |   +1.89  263 |   +0.03 1621 |   +6.96  966 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Tajh Ariza                =  +1.92      192  |   +0.56 1106 |   +1.36  394 |   +9.07  791 |  Oregon
 542  Andrew Phillips           =  +1.92      181  |   +1.89  264 |   +0.03 1630 |  +20.97  163 |  George Washington
 543  Reed Bailey               =  +1.91      140  |   +0.80  885 |   +1.11  543 |  +19.47  210 |  St. John's (NY)
 544  Alex Lloyd                =  +1.91      139  |   +2.12  195 |   -0.22 1875 |  +19.60  204 |  Florida
 545  Luca Vincini              =  +1.91      133  |   +0.85  844 |   +1.05  582 |  +17.33  288 |  San Diego St.
 546  Pharaoh Compton           =  +1.91      142  |   +1.59  382 |   +0.31 1295 |  +10.42  698 |  Oregon
 547  Qayden Samuels            =  +1.91      262  |   +2.05  213 |   -0.14 1809 |   +5.93 1041 |  Alabama
 548  Joshua Dent               =  +1.90      449  |   +1.99  228 |   -0.09 1754 |   +8.49  838 |  Saint Mary's (CA)
 549  Acen Jimenez              =  +1.89      154  |   +1.03  692 |   +0.86  738 |   +8.11  874 |  Dartmouth
 550  Brayden Gross             =  +1.89      210  |   +2.11  199 |   -0.23 1884 |   +6.38  998 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Gavin Placide             =  +1.88      357  |   +0.76  915 |   +1.12  530 |  +15.34  380 |  Wake Forest
 552  Jackson Fields            =  +1.88      260  |   +1.71  333 |   +0.17 1449 |   +9.67  751 |  Georgia Tech
 553  Elzie Harrington          =  +1.88      284  |   +1.22  586 |   +0.66  917 |  +12.26  557 |  San Diego St.
 554  Spencer Mahoney           =  +1.88      130  |   +0.98  739 |   +0.90  711 |   +4.66 1161 |  Denver
 555  Imanuel Zorgvol           =  +1.88      201  |   +0.56 1104 |   +1.31  422 |   +1.43 1439 |  Hofstra
 556  Brogan Madson             =  +1.88      225  |   +1.09  654 |   +0.79  797 |   +9.24  780 |  St. Thomas (MN)
 557  Teodor Simic              =  +1.87      185  |   +1.32  516 |   +0.55 1026 |   +4.44 1184 |  UT Arlington
 558  Braden Hausen             =  +1.87      350  |   +0.80  890 |   +1.08  567 |  +11.09  647 |  High Point
 559  Austin Swartz             =  +1.87      323  |   +0.66 1026 |   +1.21  471 |   +9.03  796 |  Creighton
 560  Jaden Brown               =  +1.86      135  |   +0.19 1489 |   +1.67  227 |  +12.72  528 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Chuck Bailey III          =  +1.86      276  |   +1.25  568 |   +0.62  956 |   +8.67  827 |  Delaware
 562  Andrea Holden             =  +1.86      274  |   +1.27  551 |   +0.59  979 |  +12.67  532 |  Wright St.
 563  Martin Kheil              =  +1.86      187  |   +0.11 1575 |   +1.75  192 |   +8.12  873 |  Iona
 564  Bryson Tiller             =  +1.85      324  |   +0.97  749 |   +0.88  723 |  +11.76  597 |  Missouri
 565  DeShawn Harris-Smith      =  +1.85      327  |   +0.38 1294 |   +1.47  329 |   +6.00 1031 |  Delaware
 566  Mekhi Wallace             =  +1.85       95  |   +1.26  561 |   +0.59  978 |   +3.37 1287 |  A&M-Corpus Christi
 567  Adrian Wooley             =  +1.85      359  |   +1.69  338 |   +0.16 1466 |   +7.64  909 |  Louisville
 568  Tre Holloman              =  +1.85      328  |   +1.08  658 |   +0.77  814 |   +8.30  853 |  Grand Canyon
 569  Andrew Meadow             =  +1.85      287  |   +1.82  286 |   +0.03 1625 |   +7.61  911 |  Oregon
 570  Sekou Konneh              =  +1.84      212  |   +1.75  314 |   +0.09 1548 |  +12.94  510 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Jack Benter               =  +1.84      270  |   +1.30  530 |   +0.54 1041 |   +9.00  799 |  Purdue
 572  Corey Stephenson          =  +1.84      292  |   +0.67 1011 |   +1.16  505 |  +18.29  255 |  Ole Miss
 573  Trey McKenney             =  +1.83      401  |   +2.22  167 |   -0.38 2066 |   +6.23 1013 |  Michigan
 574  Kaden Gumbs               =  +1.83      226  |   +1.04  679 |   +0.78  802 |  +19.50  209 |  Texas St.
 575  Trent Perry               =  +1.83      128  |   +2.17  179 |   -0.34 2014 |  +17.57  283 |  Kansas
 576  CJ Worsham                =  +1.83      171  |   +1.37  483 |   +0.45 1138 |   +2.31 1371 |  A&M-Corpus Christi
 577  Ilija Milijasevic         =  +1.82      283  |   +1.25  570 |   +0.58  996 |  +12.14  570 |  Wright St.
 578  Patrick Wessler           =  +1.82      320  |   +1.56  393 |   +0.26 1358 |   +9.25  777 |  UNCW
 579  Jared Turner              =  +1.82      293  |   +1.62  366 |   +0.20 1421 |   +5.41 1089 |  Old Dominion
 580  Alex Steen                =  +1.81      208  |   +2.05  211 |   -0.24 1898 |  +16.13  339 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Jacolb Fredson-Cole       =  +1.81      402  |   +1.95  247 |   -0.14 1802 |   +3.55 1272 |  Georgia St.
 582  Marcus Spears Jr.         =  +1.81      264  |   +0.28 1398 |   +1.53  293 |  +19.45  212 |  Texas
 583  Brant Byers               =  +1.81      254  |   +0.17 1516 |   +1.64  240 |   +8.57  832 |  Penn St.
 584  Austin Parks              =  +1.80      270  |   +0.63 1051 |   +1.17  501 |   +4.60 1168 |  Toledo
 585  Braeden Shrewsberry       =  +1.80      373  |   +2.38  127 |   -0.58 2295 |  +10.68  681 |  Notre Dame
 586  Roman Siulepa             =  +1.80      150  |   -0.15 1843 |   +1.95  141 |  +21.34  155 |  Ole Miss
 587  Keoni Sacco               =  +1.80      102  |   +1.36  489 |   +0.43 1162 |  +19.56  206 |  Saint Joseph's
 588  Dylan Ducommun            =  +1.79      256  |   +1.12  632 |   +0.67  909 |   +0.43 1542 |  Buffalo
 589  Martin Kalu               =  +1.79      266  |   +1.45  439 |   +0.34 1263 |   +5.00 1125 |  Col. of Charleston
 590  Logan Imes                =  +1.79      250  |   +0.75  924 |   +1.04  595 |  +10.71  678 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Zach Bleshoy              =  +1.79      248  |   +1.63  361 |   +0.15 1469 |   +8.23  866 |  Chattanooga
 592  Matthew Willenborg        =  +1.79      257  |   +1.28  544 |   +0.51 1076 |   +5.30 1100 |  Cal St. Fullerton
 593  Ari Fulton                =  +1.79      323  |   +0.72  959 |   +1.07  570 |  +12.21  563 |  St. Bonaventure
 594  Kamden McGilveary         =  +1.78      163  |   +1.27  549 |   +0.51 1078 |   +1.14 1467 |  Ball St.
 595  Trey Green                =  +1.77      347  |   +2.06  207 |   -0.28 1946 |  +11.46  616 |  Saint Louis
 596  Austin Maurer             =  +1.77      252  |   -0.76 2428 |   +2.53   49 |   +9.19  784 |  Stanford
 597  Jonathan Barton           =  +1.77      181  |   -0.49 2177 |   +2.27   81 |  +10.93  661 |  Towson
 598  Jeremiah Anderson         =  +1.77      227  |   +0.80  887 |   +0.97  652 |   +1.28 1452 |  Merrimack
 599  Ben Waller                =  +1.77      189  |   +1.98  235 |   -0.21 1865 |   +4.34 1200 |  UC Riverside
 600  Nordin Kapic              =  +1.77      342  |   +1.73  323 |   +0.04 1616 |   +1.19 1464 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Cooper Bowser             =  +1.77      290  |   +0.27 1405 |   +1.49  313 |  +14.06  437 |  Arkansas
 602  Edwin Suarez Jr.          =  +1.77      121  |   +1.68  347 |   +0.09 1547 |   +8.39  848 |  Temple
 603  Bobby Durkin              =  +1.76      278  |   +1.24  572 |   +0.52 1064 |  +11.19  639 |  Minnesota
 604  Owen Freeman              =  +1.76      161  |   +2.18  175 |   -0.42 2113 |  +16.68  312 |  Auburn
 605  Jason Scott               =  +1.76       98  |   +1.66  353 |   +0.10 1531 |   +2.91 1321 |  Cal Poly
 606  Jakub Szumert             =  +1.76      254  |   +0.29 1385 |   +1.47  331 |  +15.45  374 |  SMU
 607  Tristian Ford             =  +1.76      326  |   +2.49  106 |   -0.73 2422 |   +7.92  888 |  Dayton
 608  Kash Polk                 =  +1.76      181  |   +1.09  650 |   +0.66  916 |   +4.60 1170 |  Jacksonville St.
 609  Adrian Myers              =  +1.75      285  |   +0.69  991 |   +1.06  576 |   +8.58  829 |  James Madison
 610  Zayden High               =  +1.75      322  |   +0.57 1089 |   +1.18  496 |  +11.62  606 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Avantae Parker            =  +1.75      325  |   +0.81  875 |   +0.94  684 |   +0.79 1498 |  Queens (NC)
 612  Justin Pippen             =  +1.75      313  |   +1.84  276 |   -0.09 1753 |   +7.83  901 |  Ohio St.
 613  Maper Maker               =  +1.75      100  |   +2.03  218 |   -0.28 1950 |  +21.81  136 |  Arkansas
 614  Joey Chammaa              =  +1.75      395  |   +0.97  754 |   +0.78  805 |   +6.73  978 |  San Jose St.
 615  BJ Plummer                =  +1.75      227  |   +0.28 1399 |   +1.47  333 |   +1.22 1458 |  North Florida
 616  Kevin Patton Jr.          =  +1.74      221  |   +1.68  342 |   +0.06 1586 |   -4.05 1971 |  Bethune-Cookman
 617  CJ Brown                  =  +1.73      324  |   +1.15  618 |   +0.59  986 |  +12.36  552 |  High Point
 618  Jace Whiting              =  +1.73      218  |   +1.40  466 |   +0.33 1277 |  +10.34  707 |  UTEP
 619  Myles Rigsby              =  +1.73      280  |   -0.28 1982 |   +2.01  124 |  +12.54  540 |  Tulsa
 620  RJ Johnson                =  +1.73      296  |   +0.24 1439 |   +1.49  315 |   +9.87  743 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Brady Dunlap              =  +1.73      194  |   +0.19 1491 |   +1.54  288 |  +13.41  484 |  Georgia
 622  Braden Pierce             =  +1.73      229  |   +0.37 1302 |   +1.36  392 |   +7.23  947 |  Col. of Charleston
 623  Andrew Alekseyenko        =  +1.73      234  |   +0.48 1185 |   +1.25  454 |   +1.22 1459 |  Colgate
 624  Aaron McBride             =  +1.73      275  |   +0.45 1233 |   +1.28  444 |   +5.61 1067 |  LMU (CA)
 625  Cord Stansberry           =  +1.73      107  |   +1.02  702 |   +0.71  867 |  +14.89  403 |  Missouri
 626  Panagiotis Pagonis        =  +1.72      223  |   +0.71  969 |   +1.01  613 |   +3.80 1252 |  Drexel
 627  Brad Longcor III          =  +1.72      313  |   +1.78  304 |   -0.06 1718 |   +8.24  864 |  Santa Clara
 628  Niccolo Moretti           =  +1.72      291  |   +1.35  497 |   +0.36 1237 |  +10.59  690 |  Lamar University
 629  Teagan Moore              =  +1.71      311  |   +0.77  912 |   +0.94  681 |   +5.12 1115 |  Western Ky.
 630  Jake Wahlin               =  +1.71      266  |   +0.73  950 |   +0.98  641 |  +15.19  387 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Bol Agu                   =  +1.71      231  |   +0.25 1427 |   +1.46  342 |   +1.37 1446 |  FDU
 632  Mason Klabo               =  +1.71      277  |   +2.83   57 |   -1.12 2754 |   +5.80 1052 |  Illinois St.
 633  Brooklyn Hicks            =  +1.70      303  |   +0.55 1126 |   +1.16  508 |   +2.39 1367 |  CSUN
 634  Arne Osojnik              =  +1.70      109  |   -0.01 1718 |   +1.72  211 |   +4.80 1143 |  Northwestern St.
 635  Braydon Hawthorne         =  +1.70      161  |   +1.03  688 |   +0.66  915 |  +11.65  605 |  Kentucky
 636  Isaia Howard              =  +1.70      270  |   +1.45  441 |   +0.25 1366 |  +13.62  469 |  Iowa
 637  Evan Sterck               =  +1.69      216  |   +1.02  703 |   +0.68  905 |   -5.59 2110 |  Jacksonville
 638  Paulius Murauskas         =  +1.69      391  |   +1.02  705 |   +0.68  904 |  +11.44  617 |  Arizona St.
 639  Max Vanlaningham          =  +1.69      112  |   +0.17 1513 |   +1.52  300 |   +3.94 1237 |  Long Beach St.
 640  Sader Servilus            =  +1.69      148  |   +0.04 1649 |   +1.64  239 |  +11.38  624 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Tyler Bike                =  +1.69      367  |   +0.32 1345 |   +1.36  387 |   +0.11 1571 |  New Hampshire
 642  Koren Johnson             =  +1.68      144  |   +0.22 1466 |   +1.46  335 |   +9.93  738 |  Portland St.
 643  Tristan Vukotic           =  +1.68      106  |   +1.20  596 |   +0.48 1116 |  +13.53  475 |  Rice
 644  Marcus Millender          =  +1.68      333  |   +1.34  508 |   +0.33 1274 |  +10.80  672 |  Georgia
 645  Finley Bizjack            =  +1.67      250  |   +0.53 1143 |   +1.14  519 |  +15.52  366 |  West Virginia
 646  Max Weisbrod              =  +1.67      340  |   +3.33   26 |   -1.66 3055 |   +4.97 1129 |  NIU
 647  Isaiah Elohim             =  +1.67      259  |   +1.06  663 |   +0.60  973 |  +15.16  389 |  Virginia Tech
 648  Eric Michaels             =  +1.67      238  |   +0.41 1275 |   +1.26  448 |   +4.40 1187 |  American
 649  Jeremiah Jackson          =  +1.67      349  |   +1.85  275 |   -0.18 1843 |   +7.87  893 |  Southern Ill.
 650  Conrad Martinez           =  +1.66      197  |   +0.68  999 |   +0.97  648 |  +14.21  430 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Rikus Schulte             =  +1.66      178  |   +1.09  649 |   +0.56 1015 |  +12.93  512 |  Fordham
 652  Juslin Bodo Bodo          =  +1.65      150  |   +1.15  615 |   +0.50 1085 |  +18.09  264 |  Baylor
 653  Kobi Pearson              =  +1.65      136  |   +0.53 1146 |   +1.12  533 |  +10.83  670 |  SFA
 654  Connor Igoe               =  +1.64      354  |   +0.07 1625 |   +1.57  271 |   +7.92  889 |  Columbia
 655  Zach Halligan             =  +1.64      171  |   +0.05 1639 |   +1.59  261 |  +12.14  571 |  Akron
 656  Anthony Ponga             =  +1.64      250  |   +1.26  560 |   +0.38 1209 |   +4.35 1197 |  Cal St. Fullerton
 657  Jimmy Oladokun Jr.        =  +1.64      246  |   +0.13 1561 |   +1.51  307 |   +7.54  921 |  Rice
 658  Amare Bynum               =  +1.64      382  |   +2.17  176 |   -0.54 2244 |   +7.81  902 |  Ohio St.
 659  Isaiah Sy                 =  +1.64      203  |   -0.11 1802 |   +1.74  194 |  +12.64  533 |  San Diego St.
 660  Shane Kirker              =  +1.63      243  |   +1.73  321 |   -0.10 1762 |   -5.04 2062 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Amani Hansberry           =  +1.63      316  |   +1.64  360 |   -0.01 1663 |  +13.88  449 |  Virginia Tech
 662  Michael Phillips II       =  +1.63      134  |   +0.67 1010 |   +0.95  673 |  +23.10  104 |  Marquette
 663  Rashad King               =  +1.63      418  |   +0.70  980 |   +0.93  692 |   +0.35 1549 |  Northeastern
 664  PJ Haggerty               =  +1.62      323  |   +0.04 1648 |   +1.58  267 |  +10.98  656 |  Texas A&M
 665  Eric Mahaffey             =  +1.62      176  |   +0.55 1121 |   +1.07  569 |  +14.88  404 |  Cincinnati
 666  Dorian Grosber            =  +1.62      420  |   +0.94  776 |   +0.68  898 |   +0.38 1545 |  Northeastern
 667  Harry Bates               =  +1.62      219  |   +0.31 1355 |   +1.30  431 |   +0.45 1538 |  Denver
 668  Jayden Tyler              =  +1.62      160  |   +0.43 1251 |   +1.19  491 |   +0.50 1526 |  Youngstown St.
 669  Courterius Scott          =  +1.62      116  |   -0.53 2211 |   +2.14  102 |  +11.89  588 |  SFA
 670  Gavin Sykes               =  +1.61      254  |   +0.24 1441 |   +1.37  384 |  +12.45  547 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Noah Barnett              =  +1.61      303  |   +2.56   90 |   -0.95 2625 |   +0.78 1503 |  Vermont
 672  Magoon Gwath              =  +1.61      217  |   -0.04 1739 |   +1.65  237 |  +14.20  431 |  DePaul
 673  Efeosa Oliogu-Elabor      =  +1.61      242  |   +0.76  922 |   +0.86  741 |  +15.56  362 |  George Mason
 674  Jake Wilkins              =  +1.61      259  |   +1.21  587 |   +0.40 1195 |   +9.32  768 |  California
 675  Sam Hughes                =  +1.61      325  |   +0.52 1155 |   +1.09  560 |   +4.24 1205 |  Boston U.
 676  Styles Phipps             =  +1.61      316  |   +0.64 1048 |   +0.97  651 |  +10.75  675 |  Nevada
 677  Aleksas Bieliauskas       =  +1.61      261  |   +0.21 1471 |   +1.40  376 |  +11.15  642 |  South Carolina
 678  Justin Nordin             =  +1.60      126  |   +0.12 1565 |   +1.48  320 |   +0.96 1483 |  Navy
 679  Jaxson Thompson           =  +1.60      292  |   +1.49  425 |   +0.12 1513 |   +6.17 1017 |  Rice
 680  AJ Levine                 =  +1.60      127  |   +0.44 1240 |   +1.16  507 |   +8.94  804 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Cooper Campbell           =  +1.60      279  |   +1.41  464 |   +0.19 1427 |   +6.60  983 |  Liberty
 682  Emmanuel Kanga            =  +1.60      189  |   +0.20 1480 |   +1.40  375 |  +16.32  328 |  George Mason
 683  Gabe Oldham               =  +1.60      252  |   +0.41 1266 |   +1.18  493 |   +2.84 1333 |  Drake
 684  Ian Jackson               =  +1.60      315  |   +0.61 1065 |   +0.99  634 |  +15.20  384 |  St. John's (NY)
 685  Jalen Jackson             =  +1.59      336  |   +1.08  657 |   +0.51 1079 |  +10.10  727 |  Butler
 686  CJ O'Hara                 =  +1.58      287  |   +0.90  807 |   +0.68  896 |  +10.95  659 |  Wright St.
 687  Michael Zanoni            =  +1.58      368  |   +1.54  403 |   +0.04 1611 |   +3.90 1244 |  Penn
 688  DeMarcus Surratt          =  +1.58      226  |   +1.32  518 |   +0.26 1361 |   -0.66 1634 |  Bellarmine
 689  Alex Dickeson             =  +1.58      310  |   +1.17  605 |   +0.40 1185 |   +7.99  884 |  Colorado
 690  Andreas Holst             =  +1.58      117  |   +1.95  248 |   -0.37 2049 |   +5.11 1116 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Brewer Carruth            =  +1.58      111  |   -0.16 1861 |   +1.73  200 |   +4.34 1199 |  Southern Miss.
 692  Antonio Chol              =  +1.57       95  |   +0.82  868 |   +0.75  829 |  +21.44  150 |  UC Santa Barbara
 693  Darrel Yepdo              =  +1.57      163  |   +1.07  660 |   +0.49 1096 |   +4.10 1218 |  Vermont
 694  Mekhi Mason               =  +1.56      396  |   +0.88  826 |   +0.68  895 |   +6.94  969 |  San Jose St.
 695  Jaquay Randolph           =  +1.56      321  |   +1.21  590 |   +0.36 1244 |   +0.49 1529 |  Portland St.
 696  Davion Hill               =  +1.56      241  |   +2.01  223 |   -0.45 2144 |  +10.73  677 |  San Diego
 697  Justin Neely              =  +1.56      196  |   +1.98  236 |   -0.42 2108 |   +9.41  761 |  Colorado
 698  Malachi Richmond          =  +1.56      195  |   +1.01  707 |   +0.55 1032 |   -2.74 1842 |  Eastern Wash.
 699  Maxim Logue               =  +1.56      106  |   +0.43 1250 |   +1.13  528 |   +7.06  960 |  Memphis
 700  Cooper Haynes             =  +1.56      117  |   +0.85  847 |   +0.70  875 |  +10.84  669 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Money Williams            =  +1.55      291  |   +1.16  608 |   +0.39 1204 |   +9.85  744 |  Boston College
 702  Yanis Bamba               =  +1.55      169  |   -0.73 2399 |   +2.29   79 |   -0.34 1602 |  Maine
 703  Kajus Kublickas           =  +1.55      268  |   +0.57 1095 |   +0.98  642 |   +1.09 1474 |  South Dakota
 704  Khaafiq Myers             =  +1.55      325  |   +0.60 1067 |   +0.95  677 |   +9.12  789 |  Saint Joseph's
 705  Jojo McIver               =  +1.55      276  |   +0.73  947 |   +0.82  767 |   +4.07 1222 |  Colorado St.
 706  Macon Emory               =  +1.55      192  |   +0.68 1006 |   +0.86  736 |  +14.56  418 |  Tulsa
 707  Renars Sondors            =  +1.54      179  |   +2.08  204 |   -0.53 2239 |  +12.21  564 |  Wyoming
 708  Derin Saran               =  +1.54      381  |   +2.29  148 |   -0.75 2441 |   +5.99 1033 |  Richmond
 709  Taj Manning               =  +1.54      159  |   +0.41 1268 |   +1.13  527 |  +20.83  171 |  Iowa St.
 710  Tanner Davis              =  +1.53      113  |   +1.05  673 |   +0.48 1108 |   +9.31  771 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Zacch Wiggins             =  +1.53      350  |   +1.13  626 |   +0.40 1190 |   +4.17 1213 |  Old Dominion
 712  Makaih Williams           =  +1.53      173  |   +0.85  851 |   +0.68  901 |  +15.89  350 |  Grand Canyon
 713  Filip Petkovski           =  +1.53      281  |   +0.71  963 |   +0.82  768 |   +5.57 1074 |  UT Martin
 714  Jordan Watford            =  +1.53      386  |   +2.27  153 |   -0.75 2436 |   -0.58 1624 |  Queens (NC)
 715  Jadis Jones               =  +1.51      175  |   -0.17 1876 |   +1.68  223 |  +12.08  577 |  Southern California
 716  Xzayvier Brown            =  +1.51      274  |   +0.13 1555 |   +1.38  382 |   +8.87  812 |  Oklahoma
 717  Ian Platteeuw             =  +1.51      317  |   -0.23 1935 |   +1.74  196 |  +12.74  526 |  Davidson
 718  Parker Robinson           =  +1.51      140  |   +1.61  376 |   -0.10 1760 |  +20.11  188 |  Oklahoma St.
 719  Jayden Jones              =  +1.50      187  |   -0.19 1891 |   +1.69  221 |   +1.94 1403 |  Tennessee St.
 720  Tanner Toolson            =  +1.50      294  |   +1.95  243 |   -0.45 2148 |  +13.57  473 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Bryce Slay                =  +1.50      359  |   +0.91  796 |   +0.59  983 |   +7.45  927 |  Marshall
 722  Tristan Beckford          =  +1.50      263  |   +1.54  402 |   -0.04 1699 |   +5.39 1092 |  Bowling Green
 723  DaKari Spear              =  +1.50      157  |   -1.03 2666 |   +2.52   51 |  +23.22  103 |  Texas Tech
 724  Jordan Frison             =  +1.50      275  |   +1.47  431 |   +0.03 1623 |  +11.18  640 |  Wichita St.
 725  Alex Mack                 =  +1.49      206  |   +0.20 1484 |   +1.30  435 |   -7.54 2288 |  Canisius
 726  Isaiah Brown              =  +1.49      153  |   +1.16  613 |   +0.33 1278 |  +13.05  507 |  Florida
 727  Elliot Cadeau             =  +1.49      384  |   +0.36 1312 |   +1.13  525 |   +6.57  985 |  Michigan
 728  Tyrell Ward               =  +1.49      115  |   +1.09  653 |   +0.40 1192 |  +19.12  222 |  VCU
 729  Brian Harris              =  +1.49      117  |   +0.38 1292 |   +1.10  550 |   +4.41 1185 |  South Carolina St.
 730  M.J. Wardlow              =  +1.49      171  |   +1.56  394 |   -0.08 1737 |   +9.12  788 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Arden Conyers             =  +1.48      197  |   +0.92  792 |   +0.56 1011 |  +12.40  550 |  Charlotte
 732  Maxim Klitschko           =  +1.48      163  |   +0.76  914 |   +0.71  861 |   +5.70 1062 |  East Carolina
 733  Malachi Moreno            =  +1.47      281  |   +2.20  172 |   -0.73 2418 |   +6.65  980 |  Kentucky
 734  Caden Wilkins             =  +1.47      233  |   +1.38  478 |   +0.08 1557 |   +7.22  948 |  St. Thomas (MN)
 735  Iyran Francis Jr.         =  +1.46      229  |   +0.94  771 |   +0.52 1058 |   +7.53  922 |  Louisiana Tech
 736  Jermaine Washington       =  +1.46      284  |   +0.37 1305 |   +1.10  553 |   -1.71 1731 |  New Mexico St.
 737  Chase Walker              =  +1.46      209  |   +2.86   53 |   -1.40 2943 |   +6.18 1016 |  Illinois St.
 738  Bruno Alocen              =  +1.46      175  |   +0.37 1306 |   +1.09  554 |   +8.58  828 |  Valparaiso
 739  Dez White                 =  +1.46      181  |   +1.16  611 |   +0.30 1320 |   +5.55 1076 |  Temple
 740  Todd Brogna               =  +1.45      252  |   -0.02 1720 |   +1.47  327 |   -0.97 1662 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Jalen Wilson              =  +1.45      176  |   -0.26 1958 |   +1.71  215 |   -1.99 1759 |  UNI
 742  Dominic Eason             =  +1.45      219  |   +1.09  651 |   +0.36 1241 |   +8.17  869 |  Lamar University
 743  Robert Vaihola            =  +1.45      320  |   +0.28 1401 |   +1.17  497 |   +8.29  856 |  San Jose St.
 744  Diego Trejo-Delgado       =  +1.45      163  |   +0.98  737 |   +0.47 1130 |   +2.09 1388 |  Idaho
 745  Morris Ugusuk             =  +1.45      301  |   +1.90  262 |   -0.45 2147 |   +8.37  849 |  Stony Brook
 746  Koree Cotton              =  +1.44      263  |   -0.01 1713 |   +1.45  345 |  +13.86  453 |  DePaul
 747  Derek Rollins             =  +1.44      127  |   +0.62 1057 |   +0.82  764 |   +1.26 1454 |  Lindenwood
 748  DJ Hudson                 =  +1.44      129  |   +1.37  484 |   +0.07 1571 |  +12.86  517 |  UIC
 749  Davante Hackett           =  +1.44      193  |   +1.20  591 |   +0.24 1390 |   +7.48  924 |  Tennessee Tech
 750  Denton Forsythe           =  +1.44      145  |   +0.52 1159 |   +0.92  696 |  +16.00  344 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Kachi Nzeh                =  +1.44      286  |   +0.25 1436 |   +1.19  484 |   +5.58 1073 |  Delaware
 752  Elias Rapieque            =  +1.44      175  |   -0.94 2593 |   +2.38   64 |   +7.87  894 |  Loyola Chicago
 753  Roor Akhuar               =  +1.44      199  |   +0.32 1352 |   +1.12  540 |  +11.25  632 |  Fordham
 754  Brice Dessert             =  +1.43      229  |   +1.06  664 |   +0.37 1231 |  +16.82  307 |  LSU
 755  Kenyon Giles              =  +1.43      322  |   +1.88  267 |   -0.45 2145 |  +12.16  569 |  Wichita St.
 756  Ishan Sharma              =  +1.43      349  |   +1.76  311 |   -0.33 2005 |  +11.40  622 |  Saint Louis
 757  Dante Censori-Hercules    =  +1.43      177  |   +0.48 1190 |   +0.95  676 |   +1.21 1461 |  Portland
 758  Trey Pearson              =  +1.42      151  |   +0.18 1500 |   +1.25  455 |  +16.90  304 |  High Point
 759  Dominik Robinson          =  +1.42      132  |   +1.33  513 |   +0.09 1546 |   +4.35 1198 |  Washington St.
 760  TJ Drain                  =  +1.42      129  |   +1.43  458 |   -0.01 1674 |  +11.08  648 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Chadlyn Traylor           =  +1.41      254  |   +0.85  855 |   +0.57 1005 |  +12.81  521 |  Wright St.
 762  Jason Crowe Jr            =  +1.41      368  |   +1.23  580 |   +0.18 1435 |  +11.19  638 |  Missouri
 763  Tyler Jackson             =  +1.41      130  |   +0.94  777 |   +0.48 1117 |   -1.23 1689 |  Hampton
 764  Quel'Ron House            =  +1.41      260  |   +1.35  499 |   +0.06 1584 |  +13.36  486 |  Texas St.
 765  Michael Mora              =  +1.41      218  |   +0.58 1083 |   +0.83  759 |  +12.80  523 |  Wyoming
 766  Jalen Haralson            =  +1.41      198  |   +1.80  291 |   -0.39 2079 |   +9.25  778 |  Tennessee
 767  Drew Scharnowski          =  +1.41       92  |   +1.04  681 |   +0.37 1228 |  +18.44  248 |  Duke
 768  Jaland Lowe               =  +1.41      420  |   +1.69  337 |   -0.28 1948 |  +10.82  671 |  Georgetown
 769  Rob Dockery               =  +1.41      236  |   +0.20 1477 |   +1.20  476 |   +4.39 1188 |  La Salle
 770  TJ Nadeau                 =  +1.41      327  |   +0.85  849 |   +0.56 1022 |   +4.05 1225 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Caleb Sanders             =  +1.40      326  |   +2.69   76 |   -1.29 2868 |   +3.61 1266 |  Tennessee Tech
 772  Jamari McDowell           =  +1.40      276  |   +2.01  224 |   -0.60 2314 |  +13.80  460 |  Wake Forest
 773  Ladji Coulibaly           =  +1.40      133  |   +0.44 1241 |   +0.96  664 |  +15.99  345 |  Seattle U
 774  Will Heimbrodt            =  +1.40      330  |   -0.13 1817 |   +1.53  296 |  +12.23  560 |  Seattle U
 775  Davion Hannah             =  +1.40      151  |   -0.56 2246 |   +1.96  137 |  +16.87  306 |  South Carolina
 776  Ernas Valauskas           =  +1.40      114  |   +0.28 1397 |   +1.12  541 |  +10.21  717 |  Dartmouth
 777  Aleksa Milenkovic         =  +1.40      127  |   +0.48 1193 |   +0.92  697 |   +3.44 1279 |  California Baptist
 778  Aziz Olajuwon             =  +1.40      298  |   +1.37  485 |   +0.03 1629 |   +9.04  794 |  Stanford
 779  Jurian Dixon              =  +1.39       96  |   +0.91  797 |   +0.48 1111 |  +23.65   94 |  Virginia
 780  Pearson Carmichael        =  +1.39      248  |   +0.67 1021 |   +0.73  850 |  +11.90  587 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Derrick Green             =  +1.39      193  |   -0.67 2349 |   +2.07  115 |   +2.21 1378 |  Coastal Carolina
 782  Taylor Bol Bowen          =  +1.39      122  |   +0.96  761 |   +0.43 1159 |  +12.55  539 |  Oregon
 783  Garrett Johnson           =  +1.39      318  |   +1.62  365 |   -0.24 1897 |   +9.32  770 |  South Fla.
 784  Riccardo Greppi           =  +1.39      182  |   -0.15 1852 |   +1.54  289 |   -0.03 1584 |  Sam Houston
 785  Grayson Grove             =  +1.38      212  |   +1.61  373 |   -0.23 1883 |  +10.85  666 |  Minnesota
 786  Brayden O'Connor          =  +1.38      324  |   -0.20 1906 |   +1.58  265 |  +13.34  487 |  George Mason
 787  Vincent Neugebauer        =  +1.38      266  |   +0.08 1611 |   +1.30  433 |   +4.79 1144 |  Belmont
 788  Terrence Brown            =  +1.38      332  |   +0.56 1105 |   +0.82  766 |   +5.97 1037 |  North Carolina
 789  Aleks Alston              =  +1.38      221  |   +0.74  933 |   +0.63  944 |   +3.61 1265 |  UAB
 790  Rob Lee Jr.               =  +1.38      225  |   +1.00  717 |   +0.38 1215 |   +7.63  910 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Guillaume Grotzinger      =  +1.38      295  |   -0.09 1792 |   +1.47  330 |   +7.58  915 |  Loyola Chicago
 792  DeShawn Gory              =  +1.37      382  |   +1.06  671 |   +0.32 1293 |  +16.52  320 |  Oregon St.
 793  Benjamin Schuch           =  +1.37       96  |   +1.22  584 |   +0.15 1471 |  +19.66  200 |  New Mexico
 794  Jalin Holland             =  +1.37      264  |   -0.08 1787 |   +1.45  343 |   +7.91  890 |  Colorado
 795  Shane Pendergrass         =  +1.37      153  |   +0.61 1062 |   +0.76  823 |  +17.00  300 |  George Mason
 796  Zach Philipkoski          =  +1.37      350  |   +1.23  582 |   +0.14 1485 |  +10.44  697 |  St. Bonaventure
 797  Ven-Allen Lubin           =  +1.37      351  |   +0.75  931 |   +0.62  952 |  +12.80  522 |  NC State
 798  Elijah Moore              =  +1.36      297  |   +1.30  531 |   +0.06 1580 |   +7.60  912 |  McNeese
 799  Hayden Tibbits            =  +1.36      434  |   +1.96  242 |   -0.59 2307 |   +5.58 1072 |  St. Thomas (MN)
 800  Kobe McDowell-White       =  +1.36      307  |   +1.33  515 |   +0.03 1619 |   +5.93 1043 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Cole Cloer                =  +1.36      243  |   +0.74  934 |   +0.61  959 |   +5.40 1091 |  Alabama
 802  Owen Foxwell              =  +1.35      319  |   +0.51 1171 |   +0.85  744 |   +4.76 1150 |  Wisconsin
 803  Matas Buteliauskas        =  +1.35      114  |   -0.38 2070 |   +1.73  202 |   +5.72 1058 |  Buffalo
 804  Christian Jeffrey         =  +1.35      227  |   -0.92 2564 |   +2.27   80 |   +8.73  821 |  Loyola Chicago
 805  Chris Johnson             =  +1.35      304  |   +1.69  340 |   -0.33 2006 |  +16.39  322 |  Oregon St.
 806  Corneilous Williams       =  +1.35      195  |   +2.12  197 |   -0.77 2460 |   +4.14 1216 |  Memphis
 807  Lino Mark                 =  +1.35      275  |   +1.29  536 |   +0.06 1581 |   +8.24  863 |  Rutgers
 808  Neiko Mundey              =  +1.35       96  |   +0.57 1101 |   +0.79  801 |  +24.38   79 |  Texas A&M
 809  JRob Croy                 =  +1.35      203  |   +1.61  372 |   -0.26 1927 |  +15.60  361 |  Arizona St.
 810  Kavien Jones              =  +1.35      139  |   +0.34 1332 |   +1.01  616 |   +6.08 1022 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Trent Egbiremolen         =  +1.35      472  |   +1.52  410 |   -0.17 1832 |   +6.78  975 |  Siena
 812  Arness Lawson             =  +1.35      178  |   +0.85  854 |   +0.50 1086 |  +10.39  704 |  Duquesne
 813  Rolyns Aligbe             =  +1.34      174  |   -0.25 1947 |   +1.59  260 |  +15.65  358 |  Xavier
 814  Trent Mosquera            =  +1.34      287  |   +1.40  468 |   -0.06 1716 |   +5.14 1112 |  Tennessee Tech
 815  Marcus Johnson            =  +1.34      262  |   +1.03  691 |   +0.31 1303 |   +9.65  753 |  South Carolina
 816  Elmarko Jackson           =  +1.34      387  |   +2.33  137 |   -0.99 2655 |  +10.89  663 |  Georgetown
 817  Kole Williams             =  +1.34      220  |   +0.64 1043 |   +0.70  879 |   -0.88 1651 |  Le Moyne
 818  Dellquan Warren           =  +1.34      266  |   +1.18  604 |   +0.16 1461 |   +8.49  839 |  McNeese
 819  Billy White III           =  +1.34      222  |   +2.16  180 |   -0.82 2502 |  +11.69  601 |  SMU
 820  Malik Reneau              =  +1.34      226  |   +0.87  834 |   +0.47 1127 |  +18.57  243 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Justin Kirby              =  +1.33      254  |   +0.13 1557 |   +1.20  482 |   +7.07  959 |  Miami (OH)
 822  Christian Reeves          =  +1.33      109  |   +1.28  540 |   +0.05 1598 |  +16.64  315 |  Kansas
 823  Griffen Goodbary          =  +1.33      106  |   +0.34 1334 |   +0.99  630 |   +8.40  847 |  Drake
 824  Ryan Jackson, Jr.         =  +1.33      110  |   +0.93  785 |   +0.40 1186 |  +12.70  529 |  UTEP
 825  Lachlan Crate             =  +1.33      231  |   -0.02 1721 |   +1.35  401 |  +18.54  244 |  Murray St.
 826  Kai Rogers                =  +1.33      214  |   +0.04 1650 |   +1.29  440 |  +10.46  696 |  Oklahoma
 827  Davis Fogle               =  +1.33      340  |   +0.29 1381 |   +1.03  596 |   +6.73  977 |  Gonzaga
 828  Caden Powell              =  +1.32      190  |   +0.65 1038 |   +0.67  911 |  +13.05  508 |  Baylor
 829  Kam Craft                 =  +1.31      327  |   +1.27  552 |   +0.05 1600 |   +8.28  857 |  Georgia Tech
 830  Marcus Kell               =  +1.31      265  |   +1.68  346 |   -0.37 2045 |   +8.44  844 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Promis N'Landu            =  +1.31      199  |   +0.90  811 |   +0.42 1173 |  +18.70  238 |  George Washington
 832  Ade Popoola               =  +1.31      272  |   +0.81  879 |   +0.50 1082 |  +11.48  614 |  DePaul
 833  Donovan Criss             =  +1.31      145  |   +0.35 1317 |   +0.95  670 |  +13.78  461 |  UTEP
 834  Okku Federiko             =  +1.31      285  |   +0.82  866 |   +0.48 1106 |   +1.90 1409 |  Northwestern
 835  Reid Cason                =  +1.31      132  |   +0.58 1082 |   +0.72  854 |  +11.83  592 |  UTEP
 836  Parker Friedrichsen       =  +1.31      139  |   +1.02  694 |   +0.28 1335 |   +9.04  795 |  Washington
 837  Roman Domon               =  +1.31      406  |   +0.79  898 |   +0.52 1067 |  +16.60  316 |  Murray St.
 838  KJ Younger                =  +1.31      201  |   +0.34 1336 |   +0.97  653 |  +13.76  463 |  Texas St.
 839  Thomas Bassong            =  +1.30      244  |   +0.68 1001 |   +0.62  955 |  +10.84  668 |  Mississippi St.
 840  Lase Olalere              =  +1.30      234  |   +0.01 1690 |   +1.29  439 |   +2.55 1354 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  AJ Bates                  =  +1.30      133  |   +0.03 1669 |   +1.27  446 |  +22.86  107 |  Utah St.
 842  Johan Munch               =  +1.30      187  |   +0.80  884 |   +0.50 1094 |  +12.04  580 |  SMU
 843  Kai Shinholster           =  +1.30      176  |   +0.06 1633 |   +1.24  457 |   +7.78  903 |  Minnesota
 844  Aiden Argabright          =  +1.29      373  |   +0.61 1064 |   +0.68  902 |   +5.90 1045 |  Richmond
 845  Jaion Pitt                =  +1.29      352  |   +0.66 1025 |   +0.63  946 |   +4.96 1130 |  Pacific
 846  Nathan De Sousa           =  +1.29      169  |   +1.87  269 |   -0.59 2300 |   +8.57  830 |  Gonzaga
 847  Augustinas Kiudulas       =  +1.29      221  |   -0.19 1893 |   +1.48  323 |   +8.52  836 |  Western Mich.
 848  Evan Chatman              =  +1.28      171  |   -0.81 2468 |   +2.09  110 |  +14.58  416 |  Baylor
 849  Marqus Marion             =  +1.28      253  |   +0.75  928 |   +0.53 1057 |   +3.89 1247 |  ETSU
 850  Alex Wilkins              =  +1.27      267  |   +1.29  534 |   -0.02 1678 |   +6.01 1030 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Will Garlock              =  +1.27      172  |   +0.47 1201 |   +0.81  777 |   +5.35 1095 |  Wisconsin
 852  Noah Meeusen              =  +1.27      272  |   +1.20  592 |   +0.07 1569 |  +10.99  655 |  DePaul
 853  Elisee Assui              =  +1.27      261  |   +0.98  741 |   +0.29 1325 |  +12.69  531 |  Florida St.
 854  Brandon Jennings          =  +1.27      266  |   +1.44  450 |   -0.17 1836 |  +10.78  673 |  VCU
 855  Darnell Lloyd IV          =  +1.27      167  |   -0.98 2623 |   +2.24   86 |   +7.56  917 |  Boston U.
 856  Cam Scott                 =  +1.27      318  |   +2.43  119 |   -1.16 2790 |   +1.74 1417 |  Temple
 857  Christian Martin          =  +1.26      109  |   +0.15 1532 |   +1.11  546 |   +7.04  963 |  Massachusetts
 858  Oskar Giltay              =  +1.26      170  |   -0.26 1954 |   +1.52  297 |  +15.50  371 |  UConn
 859  Giannos Xanthopoulos      =  +1.26       99  |   -0.54 2224 |   +1.80  180 |   +3.92 1240 |  New Hampshire
 860  Kyran Tilley              =  +1.26      327  |   -0.08 1779 |   +1.34  408 |   +5.51 1083 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Nils Cooper               =  +1.26      272  |   +0.50 1175 |   +0.76  820 |   +5.36 1094 |  UC Irvine
 862  Torian Lee                =  +1.26      127  |   +0.73  953 |   +0.53 1051 |   +9.20  782 |  UC Irvine
 863  Jack Janicki              =  +1.26      104  |   +0.78  905 |   +0.48 1110 |  +13.47  480 |  Wisconsin
 864  Eric Dibami               =  +1.26      179  |   +0.28 1394 |   +0.97  645 |  +14.71  408 |  UC Santa Barbara
 865  Bilal Abdur-Rahman        =  +1.25      156  |   -0.09 1790 |   +1.34  405 |   +0.78 1501 |  Alabama A&M
 866  Cam Miles                 =  +1.25      326  |   +1.73  325 |   -0.47 2175 |   +1.98 1398 |  UNLV
 867  Amarion Dickerson         =  +1.25      247  |   +1.52  411 |   -0.26 1924 |   +7.56  918 |  Grand Canyon
 868  Isaiah Chappell           =  +1.25      288  |   +0.74  941 |   +0.52 1070 |   +9.78  749 |  UC Davis
 869  Miles Rubin               =  +1.25      256  |   +0.70  981 |   +0.55 1023 |   +9.38  763 |  Tennessee
 870  Kaiden Bailey             =  +1.25      145  |   +0.36 1311 |   +0.89  719 |  +11.67  604 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Brayden Boe               =  +1.25      151  |   +0.76  919 |   +0.49 1104 |  +23.31  100 |  Utah St.
 872  Landen Joseph             =  +1.25      287  |   +0.40 1280 |   +0.85  747 |   +6.26 1007 |  Dayton
 873  Abdramane Siby            =  +1.25      157  |   +0.64 1047 |   +0.61  970 |  +18.14  262 |  Syracuse
 874  Ian Inman                 =  +1.24      243  |   +1.06  668 |   +0.18 1438 |   +7.87  892 |  Colorado
 875  Grant Randall             =  +1.24      335  |   +1.15  617 |   +0.10 1535 |   +6.28 1002 |  Dayton
 876  Mekhi Lowery              =  +1.24      315  |   +0.46 1218 |   +0.79  799 |   +7.28  941 |  UIC
 877  Nolan Groves              =  +1.24      150  |   -1.52 2959 |   +2.76   28 |  +14.50  420 |  Minnesota
 878  Mervedi Miteo             =  +1.24       93  |   +0.75  932 |   +0.50 1093 |  +15.10  392 |  Rutgers
 879  Riley Kugel               =  +1.24      292  |   +1.46  434 |   -0.22 1879 |   +5.68 1063 |  UCF
 880  Decarl Payne              =  +1.24      125  |   +0.28 1395 |   +0.95  669 |  +10.86  665 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Jonas Nichols             =  +1.23      118  |   +1.51  413 |   -0.27 1938 |  +11.41  621 |  Houston Christian
 882  Kendall Campbell          =  +1.23      196  |   +0.40 1282 |   +0.83  756 |   +7.10  958 |  ETSU
 883  Beckett Currie            =  +1.23      313  |   +0.85  846 |   +0.38 1216 |   +0.18 1565 |  Lafayette
 884  London Praytor            =  +1.23      122  |   +0.27 1404 |   +0.95  671 |   +1.98 1397 |  Montana St.
 885  Kaden Johnson             =  +1.22      197  |   +0.06 1631 |   +1.16  503 |   +5.51 1082 |  Eastern Mich.
 886  Braeden Smith             =  +1.22      381  |   +1.78  306 |   -0.55 2260 |  +10.51  693 |  Notre Dame
 887  Nick Townsend             =  +1.22      412  |   +0.51 1167 |   +0.71  859 |   +8.09  878 |  Stanford
 888  Miles Byrd                =  +1.22      342  |   -0.17 1871 |   +1.39  379 |   +8.30  851 |  Providence
 889  Amadou Doumbia            =  +1.22      236  |   +0.14 1548 |   +1.08  564 |   +7.85  898 |  Arkansas St.
 890  Kaleb Banks               =  +1.21      171  |   +0.43 1257 |   +0.79  795 |  +11.98  584 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Keyon Kensie Jr.          =  +1.21      141  |   +0.55 1118 |   +0.66  919 |  +10.63  684 |  Nevada
 892  Ryan Mela                 =  +1.21      214  |   +0.47 1198 |   +0.74  839 |   +5.19 1111 |  Providence
 893  Ty Owens                  =  +1.21      259  |   +1.01  706 |   +0.20 1419 |   +5.01 1124 |  Tennessee Tech
 894  Garret Dutro              =  +1.21      158  |   +0.69  988 |   +0.52 1068 |   -0.55 1622 |  Montana
 895  Anthony Nimani            =  +1.21      246  |   +0.43 1248 |   +0.77  811 |   +5.58 1071 |  Cornell
 896  Gabriel Landeira          =  +1.20      153  |   +0.69  993 |   +0.52 1073 |  +13.64  468 |  Georgetown
 897  Ryan Beasley              =  +1.20      368  |   +0.79  902 |   +0.42 1172 |   +4.72 1152 |  Washington
 898  Eli Shetlar               =  +1.20      239  |   +0.21 1473 |   +1.00  625 |   +3.94 1238 |  Drake
 899  Jameel Brown              =  +1.20      179  |   -0.39 2080 |   +1.60  258 |   +8.05  881 |  Delaware
 900  Justin Román              =  +1.20      214  |   +0.17 1522 |   +1.03  597 |   +4.87 1136 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Braeden Carrington        =  +1.20      310  |   +0.52 1152 |   +0.68  906 |   +4.38 1192 |  Wisconsin
 902  Khalil London             =  +1.20      264  |   +0.70  976 |   +0.49 1102 |  -10.74 2567 |  ULM
 903  Dylan Darling             =  +1.19      361  |   -0.30 2003 |   +1.49  314 |   +8.82  816 |  Grand Canyon
 904  Trevon Lewis              =  +1.19      136  |   +0.23 1447 |   +0.96  665 |  -10.29 2534 |  Texas Southern
 905  Jaden Daughtry            =  +1.19      251  |   +1.13  625 |   +0.05 1591 |   +8.28  858 |  Stony Brook
 906  Davian Williams           =  +1.19      193  |   +0.11 1574 |   +1.08  566 |  -10.80 2577 |  Prairie View
 907  Jamarion Batemon          =  +1.19      263  |   +0.84  858 |   +0.35 1254 |  +15.96  347 |  Iowa St.
 908  Baron Walker              =  +1.18      107  |   +0.65 1034 |   +0.53 1050 |  +12.50  542 |  Butler
 909  Joaquim Boumtje Boumtje   =  +1.18      269  |   +0.26 1420 |   +0.92  695 |  +12.40  549 |  Duke
 910  Drae Vasser               =  +1.18      152  |   +0.38 1300 |   +0.80  778 |   +3.13 1303 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jonovan Wilkinson         =  +1.18      181  |   +0.89  818 |   +0.29 1330 |   +7.17  951 |  St. Thomas (MN)
 912  Brock Mendoza             =  +1.18      152  |   +1.19  601 |   -0.01 1666 |   -0.98 1665 |  Central Mich.
 913  Marcis Ponder             =  +1.18      237  |   +1.03  690 |   +0.14 1481 |  +14.58  415 |  Florida St.
 914  Malik Mack                =  +1.17      368  |   +0.67 1013 |   +0.50 1083 |   +7.16  953 |  Providence
 915  Sam Brown                 =  +1.17      383  |   +0.51 1168 |   +0.67  913 |  +11.50  613 |  Davidson
 916  Sammy Jackson             =  +1.17       95  |   -0.37 2059 |   +1.54  287 |  +20.58  174 |  VCU
 917  Kent Jackson              =  +1.17      340  |   +0.22 1455 |   +0.95  674 |   -1.88 1746 |  North Florida
 918  Darren Buchanan Jr.       =  +1.17      280  |   +0.25 1433 |   +0.92  693 |   +8.41  846 |  Rutgers
 919  Jonathan Sanderson        =  +1.17      186  |   +1.09  652 |   +0.08 1559 |  +10.33  708 |  Notre Dame
 920  King Grace                =  +1.17      222  |   +1.65  356 |   -0.48 2183 |  +10.11  724 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Kobi Williams             =  +1.17      246  |   +1.50  417 |   -0.33 2004 |  +11.56  610 |  Tulsa
 922  Eetu Heinonen             =  +1.17      130  |   -0.03 1733 |   +1.20  479 |  +16.68  313 |  Davidson
 923  RaSheed Jones             =  +1.17      193  |   +0.93  781 |   +0.24 1387 |   +9.63  754 |  Rutgers
 924  Lathan Sommerville        =  +1.17      188  |   +1.39  472 |   -0.23 1885 |   +5.61 1069 |  Washington
 925  Jemai Lake                =  +1.16      167  |   +0.88  832 |   +0.29 1328 |  +18.79  236 |  Oregon St.
 926  Landon Vanderwarker       =  +1.16      161  |   -0.42 2107 |   +1.58  264 |   +5.95 1038 |  Kent St.
 927  Gicarri Harris            =  +1.16      235  |   +1.34  507 |   -0.18 1848 |   +6.79  974 |  Purdue
 928  Arrinten Page             =  +1.16      214  |   +0.64 1050 |   +0.52 1060 |   +8.19  868 |  Providence
 929  Denis Badalau             =  +1.16      112  |   +0.02 1683 |   +1.14  520 |  +10.41  701 |  Towson
 930  Jayson Petty              =  +1.16      261  |   -0.04 1742 |   +1.20  481 |   -3.36 1902 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Cameron Fens              =  +1.15      112  |   +0.31 1358 |   +0.84  752 |   +8.84  815 |  North Carolina
 932  Javan Simmons             =  +1.15      274  |   +1.10  643 |   +0.05 1595 |   +5.22 1107 |  Ohio
 933  David Tubek               =  +1.15      268  |   +0.35 1328 |   +0.81  775 |   -5.23 2078 |  USC Upstate
 934  Goc Malual                =  +1.15       99  |   -1.55 2969 |   +2.70   32 |  +12.32  555 |  Colorado
 935  Jonathan Griman           =  +1.15      125  |   +0.40 1281 |   +0.75  832 |   +8.29  855 |  Arizona St.
 936  Cedric Taylor III         =  +1.15      417  |   -0.64 2321 |   +1.79  185 |   +2.03 1394 |  Howard
 937  Conrad Luczynski          =  +1.14      132  |   +0.88  822 |   +0.26 1360 |   -2.26 1787 |  Central Mich.
 938  Kolton Mitchell           =  +1.14      263  |   +1.50  416 |   -0.36 2039 |   +6.05 1027 |  Ohio
 939  Cameron Lomax             =  +1.14      117  |   +2.03  220 |   -0.88 2564 |  +16.08  341 |  SMU
 940  Jaxson Ford               =  +1.14      174  |   +0.22 1457 |   +0.92  698 |   -2.59 1827 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Kennard Davis Jr.         =  +1.14      315  |   +0.48 1186 |   +0.65  923 |   +9.16  786 |  Missouri
 942  Ben Defty                 =  +1.13      192  |   +0.01 1696 |   +1.12  531 |  +14.24  426 |  Arizona St.
 943  TJ Coulter                =  +1.13      172  |   +0.88  831 |   +0.25 1371 |  +11.48  615 |  Nevada
 944  Anton Bonke               =  +1.13      132  |   -0.08 1786 |   +1.21  472 |  +16.01  343 |  Michigan St.
 945  Ahmere Carson             =  +1.12      282  |   +0.82  869 |   +0.31 1306 |   -1.34 1696 |  Green Bay
 946  Trevor Mullin             =  +1.12      344  |   +0.85  845 |   +0.27 1349 |   -3.31 1896 |  Yale
 947  Diing Maiwen              =  +1.12      121  |   -0.18 1886 |   +1.31  426 |   +3.65 1263 |  FDU
 948  Benicio Leons             =  +1.12      187  |   +0.42 1263 |   +0.70  870 |   -2.99 1866 |  Stonehill
 949  Braden Frager             =  +1.12      354  |   +1.14  623 |   -0.02 1676 |  +15.76  355 |  Nebraska
 950  Cavin Holden              =  +1.12      265  |   +1.23  579 |   -0.11 1772 |   -1.92 1748 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Colin White               =  +1.11      120  |   +0.23 1448 |   +0.88  727 |  +10.64  683 |  Akron
 952  Boubacar Djigo            =  +1.11      134  |   +0.72  960 |   +0.40 1197 |  +10.10  726 |  Marshall
 953  Luka Jovanovic            =  +1.11       91  |   +0.45 1229 |   +0.66  920 |   +3.99 1231 |  Middle Tenn.
 954  Caleb Foster              =  +1.11      244  |   +0.61 1066 |   +0.50 1092 |  +11.76  596 |  Duke
 955  Timothy Bollin            =  +1.11      255  |   -0.09 1788 |   +1.19  483 |   +2.37 1369 |  Brown
 956  Moussa Konare             =  +1.10      159  |   -0.12 1807 |   +1.22  463 |   +4.78 1146 |  Western Ky.
 957  John Carter               =  +1.10      233  |   -0.75 2416 |   +1.84  171 |  +12.33  554 |  Davidson
 958  Ronnie Harrison           =  +1.10      267  |   +0.74  939 |   +0.36 1240 |   +0.98 1482 |  Washington St.
 959  Jaydon Young              =  +1.09      186  |   +0.92  791 |   +0.17 1450 |   +7.34  938 |  North Carolina
 960  Jerrin Samuel             =  +1.09      133  |   +0.16 1526 |   +0.93  691 |  +11.16  641 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Triston Wilson            =  +1.09      316  |   +1.38  481 |   -0.29 1959 |   -3.47 1912 |  Presbyterian
 962  Martay Barnes             =  +1.09      164  |   +0.46 1204 |   +0.62  950 |  +13.12  501 |  Florida St.
 963  Sean Cusano               =  +1.09      134  |   +1.39  476 |   -0.30 1963 |   +8.54  834 |  Chattanooga
 964  Eli Herbert               =  +1.08      253  |   +1.32  523 |   -0.23 1895 |   +5.32 1097 |  Liberty
 965  Shane Cherry              =  +1.08      228  |   +0.92  787 |   +0.16 1465 |   -2.56 1822 |  Mercer
 966  Trevon Carter-Givens      =  +1.08      111  |   -0.37 2062 |   +1.45  347 |  +15.19  386 |  Creighton
 967  Jake DiMichele            =  +1.08      220  |   +0.77  910 |   +0.31 1304 |  +10.03  735 |  Duquesne
 968  Jaxon Prunty              =  +1.08      130  |   +0.79  897 |   +0.29 1327 |   -1.09 1674 |  Western Caro.
 969  Jackson Keith             =  +1.08      239  |   +0.60 1071 |   +0.48 1119 |  +12.06  579 |  Davidson
 970  Tama Isaac                =  +1.08      273  |   +0.20 1475 |   +0.87  731 |   +4.52 1175 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Luke Laczkowski           =  +1.07       94  |   +0.15 1534 |   +0.92  704 |  +16.99  302 |  Saint Louis
 972  Xabi Lopez                =  +1.07       97  |   +1.43  455 |   -0.36 2040 |   +4.76 1148 |  Abilene Christian
 973  Sheek Pearson             =  +1.07      127  |   +0.76  920 |   +0.31 1301 |  +16.74  310 |  Saint Louis
 974  Nino Carter-Smith         =  +1.07      111  |   +0.83  860 |   +0.24 1385 |   +7.92  887 |  NIU
 975  Grant Neal                =  +1.07      169  |   +0.53 1135 |   +0.53 1045 |   -2.75 1845 |  Bellarmine
 976  Mohammad Habhab           =  +1.07      302  |   -0.07 1778 |   +1.14  517 |   +4.37 1194 |  Eastern Mich.
 977  Preston Squire            =  +1.07      254  |   -0.14 1826 |   +1.21  473 |   +4.51 1176 |  Bowling Green
 978  Chaze Harris              =  +1.07      242  |   +1.87  270 |   -0.80 2491 |   +8.23  865 |  Charlotte
 979  Jalen Pitre               =  +1.07      156  |   +0.70  977 |   +0.36 1235 |   +0.44 1540 |  Buffalo
 980  Jeremy Clayville          =  +1.07      131  |   -0.06 1762 |   +1.13  529 |   -0.59 1626 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Beau Billingsley          =  +1.06      134  |   -0.44 2127 |   +1.50  309 |   +0.91 1485 |  A&M-Corpus Christi
 982  Dylan Williamson          =  +1.06      293  |   +0.30 1374 |   +0.76  822 |  +11.89  589 |  Rhode Island
 983  Zoom Diallo               =  +1.06      282  |   +0.26 1425 |   +0.80  780 |   +6.24 1011 |  Kentucky
 984  Devin Vanterpool          =  +1.06      116  |   +0.09 1602 |   +0.96  656 |  +11.41  620 |  Providence
 985  RJ Smith                  =  +1.05      203  |   -0.30 2010 |   +1.36  393 |  +13.24  490 |  UC Santa Barbara
 986  Erik Makke                =  +1.05      245  |   +1.62  371 |   -0.56 2275 |   +3.76 1256 |  SFA
 987  Kameron Foman             =  +1.05      262  |   +0.51 1164 |   +0.54 1035 |   -6.24 2168 |  Chicago St.
 988  Mike James                =  +1.05      361  |   -0.38 2075 |   +1.43  357 |   +8.68  825 |  South Fla.
 989  Ruben Dominguez           =  +1.05      215  |   -0.37 2065 |   +1.42  368 |  +14.36  423 |  Xavier
 990  Quan Lax                  =  +1.05      162  |   +1.27  547 |   -0.23 1886 |   -3.58 1926 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  EJ Horton                 =  +1.04      163  |   -0.91 2556 |   +1.95  140 |   +8.19  867 |  North Texas
 992  Jahmere Tripp             =  +1.04      220  |   +1.16  610 |   -0.12 1786 |  +13.31  488 |  Rhode Island
 993  Kory Mincy                =  +1.04      318  |   +0.02 1682 |   +1.02  607 |   +9.96  737 |  South Carolina
 994  Emmanuel Okorafor         =  +1.04      113  |   +0.85  852 |   +0.19 1428 |  +10.41  699 |  Wichita St.
 995  Amael L'Etang             =  +1.04      294  |   +0.45 1234 |   +0.59  982 |   +6.23 1012 |  Dayton
 996  Dasonte Bowen             =  +1.03      354  |   +1.31  525 |   -0.28 1947 |   +4.84 1139 |  Penn St.
 997  Nedas Raupelis            =  +1.03      183  |   +0.73  954 |   +0.31 1305 |  +10.89  664 |  Rhode Island
 998  Damon Howard Jr           =  +1.03       90  |   -0.42 2109 |   +1.45  344 |  +11.95  586 |  Tennessee St.
 999  Jaylen Smith              =  +1.03      351  |   +1.13  628 |   -0.10 1755 |   +3.04 1311 |  Kansas City
1000  Emmanuel Innocenti        =  +1.03      179  |   +0.71  967 |   +0.32 1294 |   +8.85  814 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Elijah Jones              =  +1.03      216  |   +0.02 1687 |   +1.01  612 |  +13.89  448 |  George Mason
1002  Taj Au-Duke               =  +1.03      360  |   +0.10 1595 |   +0.93  690 |   +9.32  769 |  St. Bonaventure
1003  Michael Marcus Jr.        =  +1.02      101  |   +0.83  865 |   +0.20 1420 |  +18.24  256 |  George Mason
1004  CHRIS.JONES               =  +1.02      215  |   +0.40 1283 |   +0.62  951 |   +4.57 1171 |  Georgia St.
1005  Dontrez Williams          =  +1.01      234  |   +0.26 1417 |   +0.75  831 |   +2.87 1327 |  UNLV
1006  Tylen Riley               =  +1.01      196  |   +0.48 1189 |   +0.53 1046 |  +11.82  593 |  Cincinnati
1007  Tyler Doyle               =  +1.01      364  |   +0.99  726 |   +0.02 1635 |   -4.73 2031 |  Bellarmine
1008  Kruz McClure              =  +1.01      221  |   -1.09 2710 |   +2.10  107 |  +13.93  445 |  DePaul
1009  Ace Buckner               =  +1.01      382  |   +1.49  423 |   -0.48 2180 |   +2.26 1376 |  Clemson
1010  Solomon Ominu             =  +1.01      147  |   +0.23 1450 |   +0.78  807 |   -4.92 2052 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Anthony Thompson          =  +1.01      223  |   +0.44 1238 |   +0.56 1010 |  +10.09  729 |  Ohio St.
1012  Siebe Ledegen             =  +1.00      256  |   +1.19  600 |   -0.18 1845 |   +5.81 1051 |  Ohio
1013  Gregory Dunson Jr         =  +1.00      166  |   +0.92  789 |   +0.08 1556 |   +3.70 1260 |  Colorado St.
1014  Caden Pierce              =  +1.00      255  |   +0.54 1133 |   +0.46 1132 |   +5.37 1093 |  Purdue
1015  Yonatan Levy              =  +1.00      215  |   +0.46 1215 |   +0.54 1033 |   +6.14 1019 |  Chattanooga
1016  LeJuan Watts              =  +1.00      322  |   +1.25  567 |   -0.25 1904 |   +4.22 1208 |  Washington
1017  Bubu Benjamin             =  +1.00      296  |   +0.11 1578 |   +0.89  718 |   +3.52 1274 |  Old Dominion
1018  Rashaud Marshall          =  +1.00      220  |   -0.07 1774 |   +1.07  571 |   -2.37 1804 |  Austin Peay
1019  CJ Luster                 =  +1.00      272  |   +1.86  273 |   -0.86 2542 |   +7.68  907 |  UNCW
1020  Tamiel Green              =  +1.00      174  |   +0.55 1117 |   +0.44 1152 |   -3.61 1932 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Halvine Dzellat           =  +1.00      279  |   +0.05 1638 |   +0.94  680 |  +11.60  608 |  Seattle U
1022  Adriel Nyorha             =  +1.00      394  |   +1.11  639 |   -0.11 1773 |   +4.73 1151 |  Pacific
1023  Uzziah Buntyn             =  +0.99      192  |   +1.05  674 |   -0.06 1717 |   +5.06 1120 |  NIU
1024  Andrew Osasuyi            =  +0.99      110  |   +0.22 1453 |   +0.77  815 |  +12.53  541 |  Georgia
1025  Jaquan Womack             =  +0.99      296  |   +0.65 1041 |   +0.34 1258 |   +7.06  961 |  Towson
1026  Malchiah Marable          =  +0.99      138  |   +0.09 1601 |   +0.89  714 |   -0.55 1623 |  Central Ark.
1027  Jordy Barnes              =  +0.98      310  |   +0.09 1607 |   +0.89  716 |   +1.00 1478 |  Utah Valley
1028  Jalen Vazquez             =  +0.98      228  |   +0.90  810 |   +0.08 1555 |   +3.90 1243 |  Lehigh
1029  D.J. Wagner               =  +0.97      306  |   +0.67 1018 |   +0.31 1308 |   +7.42  930 |  Maryland
1030  Jaylen Benard             =  +0.97      362  |   +1.10  642 |   -0.13 1795 |   -0.21 1597 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Marqui Worthy             =  +0.96      264  |   +1.46  436 |   -0.49 2193 |   +7.86  895 |  San Diego
1032  Abou Magassa              =  +0.96      150  |   +1.14  621 |   -0.18 1838 |   -1.11 1677 |  UNC Asheville
1033  Alex Couto                =  +0.96      122  |   +0.35 1318 |   +0.61  971 |   +2.00 1396 |  Oral Roberts
1034  Massamba Diop             =  +0.96      238  |   +1.32  524 |   -0.36 2027 |   +8.70  822 |  Gonzaga
1035  Dai Dai Ames              =  +0.96      245  |   +0.30 1376 |   +0.66  914 |   +7.35  936 |  Tennessee
1036  Kameron Taylor            =  +0.96      356  |   +1.73  324 |   -0.77 2463 |  +12.39  551 |  Florida St.
1037  Peyton Marshall           =  +0.96      136  |   +0.68 1005 |   +0.28 1343 |  +11.78  594 |  Charlotte
1038  BJ Ranson                 =  +0.96      306  |   -0.07 1766 |   +1.02  604 |   +8.24  862 |  Saint Joseph's
1039  Al Amadou                 =  +0.96      101  |   +1.49  424 |   -0.53 2236 |   -7.32 2270 |  Milwaukee
1040  Matthieu Biembongo        =  +0.95      114  |   -0.90 2545 |   +1.85  168 |   -0.95 1660 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Chris Riddle              =  +0.95       92  |   +0.91  801 |   +0.04 1606 |   +1.18 1465 |  Toledo
1042  Isaiah Williams           =  +0.95      144  |   +0.39 1287 |   +0.56 1016 |  +10.41  700 |  Wright St.
1043  Hayden Jones              =  +0.95      136  |   +0.26 1418 |   +0.69  892 |   +2.67 1346 |  Wisconsin
1044  Nigel James Jr.           =  +0.95      304  |   -1.07 2695 |   +2.02  123 |  +15.41  376 |  Marquette
1045  Tyus Parrish-Tillman      =  +0.95      217  |   -0.16 1862 |   +1.11  547 |   -0.93 1658 |  UC Riverside
1046  Zach Clemence             =  +0.95      225  |   +0.71  972 |   +0.24 1383 |  +11.43  619 |  Texas A&M
1047  Cade Norris               =  +0.94      283  |   +1.33  511 |   -0.38 2069 |   -0.18 1596 |  Samford
1048  Roddy Gayle Jr.           =  +0.94      286  |   +0.15 1537 |   +0.79  791 |   +3.90 1245 |  Michigan
1049  Khoi Thurmon              =  +0.94      169  |   -0.28 1975 |   +1.22  465 |   +4.99 1128 |  Old Dominion
1050  Oliver Junker             =  +0.94      109  |   +0.51 1170 |   +0.43 1161 |   -0.46 1613 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Jason Clarke Jr.          =  +0.94      176  |   +0.46 1212 |   +0.48 1114 |   +1.41 1442 |  IU Indy
1052  Hudson Mayes              =  +0.94      245  |   +1.20  593 |   -0.26 1923 |   +8.46  842 |  New Mexico
1053  Sam Orme                  =  +0.94      231  |   +0.25 1429 |   +0.69  890 |  +13.90  447 |  Nebraska
1054  Lance Waddles             =  +0.94      420  |   +1.95  245 |   -1.01 2672 |   -1.08 1672 |  Campbell
1055  Peyton McCollum           =  +0.94      150  |   +1.75  315 |   -0.81 2494 |  +14.86  405 |  Iowa
1056  Marley Zeller             =  +0.94      133  |   +0.32 1349 |   +0.62  958 |   +3.94 1235 |  Cal St. Fullerton
1057  Roddie Anderson III       =  +0.94      305  |   +0.01 1691 |   +0.92  694 |  +10.12  722 |  Seton Hall
1058  Jackson Holt              =  +0.94      197  |   +0.03 1668 |   +0.91  707 |   -2.31 1795 |  Eastern Ky.
1059  EJ Vernon                 =  +0.93      175  |   -0.63 2307 |   +1.56  273 |   +6.39  996 |  Boston U.
1060  Jaylin Stewart            =  +0.93      113  |   +1.38  477 |   -0.45 2151 |   +6.27 1006 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Alonzo Dodd               =  +0.93      266  |   +0.97  755 |   -0.04 1693 |   -5.14 2070 |  East Texas A&M
1062  Logan Duncomb             =  +0.93      312  |   +1.96  239 |   -1.03 2687 |  +11.36  626 |  Notre Dame
1063  Isaiah Lewis              =  +0.93      148  |   -0.06 1760 |   +0.99  632 |   -0.81 1646 |  A&M-Corpus Christi
1064  Kayde Dotson              =  +0.93      149  |   +0.19 1488 |   +0.73  849 |   -1.13 1679 |  UC San Diego
1065  Khaman Maker              =  +0.92      165  |   -0.01 1715 |   +0.93  688 |   +8.98  801 |  Marshall
1066  Will Shaver               =  +0.92      218  |   +0.14 1542 |   +0.78  810 |   +0.52 1524 |  Samford
1067  Kayvaun Mulready          =  +0.92      398  |   +1.77  308 |   -0.85 2522 |  +10.53  692 |  Georgetown
1068  LA Pratt                  =  +0.91      385  |   +0.90  809 |   +0.02 1640 |   +0.03 1576 |  Northwestern
1069  Samson Aletan             =  +0.91       91  |   -0.53 2218 |   +1.45  351 |  +12.91  514 |  Providence
1070  Kristian Gonzalez         =  +0.91      242  |   +0.59 1079 |   +0.32 1286 |   +0.23 1562 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Isaac Hawkins             =  +0.91      181  |   +1.01  713 |   -0.09 1752 |   +1.25 1455 |  Utah Valley
1072  Yoav Vitlem               =  +0.91      344  |   -0.93 2578 |   +1.84  172 |   +4.87 1137 |  San Francisco
1073  Luke Jack                 =  +0.91      154  |   -0.38 2069 |   +1.29  438 |   -3.28 1892 |  Lipscomb
1074  Jackson Rasmussen         =  +0.91       95  |   +0.41 1274 |   +0.51 1081 |  +19.97  194 |  Oregon St.
1075  Mister Dean               =  +0.91      104  |   +0.92  794 |   -0.01 1665 |   +3.79 1253 |  UCF
1076  Dylan James               =  +0.91      268  |   -0.46 2144 |   +1.37  385 |  +17.94  271 |  George Washington
1077  Vincent Delano            =  +0.91      230  |   +0.91  802 |   +0.00 1658 |   -6.25 2169 |  Northern Colo.
1078  KJ LaMonte                =  +0.91      270  |   +0.57 1102 |   +0.34 1265 |   -4.08 1977 |  Mercer
1079  Jaiden Glover-Toscano     =  +0.90      307  |   +0.00 1701 |   +0.90  710 |   +9.11  790 |  Saint Joseph's
1080  Rene D'Amelio             =  +0.90      181  |   -0.13 1818 |   +1.03  600 |   +0.29 1555 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Scottie Hubbard           =  +0.90      107  |   +0.60 1074 |   +0.31 1312 |   +6.89  970 |  Old Dominion
1082  Dominick Nelson           =  +0.90      318  |   -0.14 1828 |   +1.04  592 |   +0.49 1528 |  Utah Valley
1083  Devin Royal               =  +0.90      341  |   +0.29 1382 |   +0.61  966 |   +7.84  900 |  Villanova
1084  Jacob Dar                 =  +0.90      288  |   +0.38 1297 |   +0.52 1063 |   +3.35 1290 |  Rice
1085  Onyx Nnani                =  +0.90      293  |   -0.32 2028 |   +1.22  464 |   -4.25 1997 |  Bryant
1086  Isaiah Henry              =  +0.90      345  |   +0.74  945 |   +0.16 1462 |   -2.92 1857 |  Queens (NC)
1087  Braylon Wenger            =  +0.90      339  |   -0.16 1870 |   +1.06  578 |   +4.36 1196 |  Louisiana Tech
1088  Gabe Weis                 =  +0.90      129  |   +0.68 1003 |   +0.21 1403 |   +4.45 1183 |  Western Ky.
1089  Milhan Charles            =  +0.89      134  |   +0.57 1091 |   +0.32 1292 |   +5.31 1099 |  Fla. Atlantic
1090  Joshua Dalton             =  +0.89      311  |   +0.79  895 |   +0.10 1532 |   -2.54 1819 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Madden Collins            =  +0.88      356  |   +1.74  318 |   -0.86 2539 |   +0.30 1553 |  American
1092  Kaden House               =  +0.88      244  |   +0.70  982 |   +0.18 1444 |   +5.27 1103 |  Maryland
1093  Rory Hawke                =  +0.88       98  |   +1.33  512 |   -0.45 2152 |  +13.48  479 |  Saint Mary's (CA)
1094  Mookie Cook               =  +0.88      224  |   +0.79  894 |   +0.08 1554 |   +6.01 1029 |  San Jose St.
1095  Chendall Weaver           =  +0.87      191  |   +0.42 1262 |   +0.46 1136 |  +14.43  422 |  Houston
1096  Will Felton               =  +0.87      246  |   +0.01 1689 |   +0.86  739 |   +2.92 1317 |  N.C. A&T
1097  Fabian Flores             =  +0.87      169  |   -0.20 1899 |   +1.07  575 |  +13.46  481 |  DePaul
1098  Julien Gomez              =  +0.87      184  |   +0.43 1245 |   +0.44 1158 |   +7.04  962 |  Western Mich.
1099  Isaiah Johnson-Arigu      =  +0.87      290  |   +1.57  390 |   -0.71 2402 |   -5.12 2069 |  UNI
1100  Julius Thedford           =  +0.86      192  |   +0.75  930 |   +0.12 1511 |   +4.26 1203 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Chansey Willis Jr.        =  +0.86      286  |   +0.71  965 |   +0.15 1472 |   +1.54 1435 |  Kent St.
1102  Orlando Lovejoy           =  +0.86      299  |   +0.18 1506 |   +0.69  889 |   -1.41 1707 |  Green Bay
1103  Kerem Konan               =  +0.86      322  |   +0.72  955 |   +0.14 1489 |   +8.10  877 |  Duquesne
1104  Cam Manyawu               =  +0.86       91  |   -0.15 1845 |   +1.01  615 |  +18.06  265 |  Iowa
1105  HARRY.BEAUCHAMP           =  +0.86       99  |   +0.11 1580 |   +0.75  828 |   -1.52 1714 |  Central Ark.
1106  Donovan Williams Jr.      =  +0.85      125  |   +1.44  446 |   -0.59 2301 |  +15.54  364 |  Georgia
1107  Antione West              =  +0.85      295  |   +0.48 1183 |   +0.37 1227 |   +5.51 1081 |  Purdue
1108  Hank Alvey                =  +0.85      258  |   +0.43 1254 |   +0.42 1167 |   +2.17 1380 |  Lehigh
1109  Cheikh Biteye             =  +0.84       93  |   -0.23 1934 |   +1.07  568 |   -5.21 2076 |  Nicholls
1110  Kaleb Glenn               =  +0.84      156  |   -0.35 2044 |   +1.19  488 |  +13.09  503 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Dax Hall                  =  +0.84      215  |   +1.95  246 |   -1.11 2749 |   +9.58  756 |  New Mexico
1112  Owen Bronston, Jr.        =  +0.84      160  |   +0.17 1521 |   +0.67  910 |   -4.31 2001 |  Cleveland St.
1113  Montana Wheeler           =  +0.83      164  |   +0.90  814 |   -0.06 1726 |   +3.45 1278 |  Kansas St.
1114  Dylan Bordon              =  +0.83      374  |   -0.48 2166 |   +1.31  423 |   +4.60 1169 |  San Francisco
1115  Elijah Mahi               =  +0.82      278  |   +0.90  805 |   -0.08 1738 |   +5.78 1055 |  Santa Clara
1116  Axton Perry               =  +0.82      168  |   +1.02  697 |   -0.20 1857 |   -4.86 2041 |  Southeast Mo. St.
1117  Shawn Simmons II          =  +0.82      110  |   +0.21 1474 |   +0.62  953 |  +12.10  574 |  Houston Christian
1118  RJ Jones                  =  +0.82      151  |   +0.54 1131 |   +0.28 1337 |   +2.40 1365 |  Washington St.
1119  Jonathan Moss             =  +0.82      162  |   +0.28 1400 |   +0.54 1036 |   +4.07 1223 |  App State
1120  Aidan Hadaway             =  +0.82      161  |   -0.73 2396 |   +1.55  279 |   -1.24 1690 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Cole Certa                =  +0.82      372  |   -0.23 1928 |   +1.04  590 |   +2.12 1386 |  Clemson
1122  Billy Smith               =  +0.81      306  |   +1.43  452 |   -0.62 2323 |   +0.84 1492 |  IU Indy
1123  Malick Kordel             =  +0.81      174  |   -0.14 1824 |   +0.95  678 |  +11.03  652 |  Minnesota
1124  LJ Smith                  =  +0.80      194  |   +1.45  442 |   -0.65 2347 |   +9.92  739 |  Ohio St.
1125  Jasen Green               =  +0.80      195  |   +0.79  899 |   +0.01 1645 |   +5.41 1088 |  Creighton
1126  Eternity Eguagie          =  +0.80      221  |   +1.26  558 |   -0.46 2164 |   +6.05 1026 |  Rice
1127  Antoine Lorick III        =  +0.80      247  |   +0.41 1267 |   +0.38 1208 |   -1.37 1703 |  Buffalo
1128  Mouhamed Sylla            =  +0.79      213  |   +0.69  995 |   +0.11 1521 |  +14.24  428 |  West Virginia
1129  Ozgur Cengiz              =  +0.79      196  |   +1.58  386 |   -0.79 2479 |   +5.99 1034 |  Stony Brook
1130  Walter Campbell           =  +0.79      114  |   -0.12 1815 |   +0.92  700 |   -2.46 1811 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Milan Momcilovic          =  +0.79      355  |   +0.72  957 |   +0.07 1574 |   +4.38 1190 |  Kentucky
1132  Jeremy Foumena            =  +0.79      129  |   +0.74  942 |   +0.05 1590 |   +4.18 1211 |  UNLV
1133  Pace Prosser              =  +0.79      495  |   +1.71  332 |   -0.92 2599 |   +5.61 1068 |  Siena
1134  Nate Pickens              =  +0.79      187  |   +0.43 1246 |   +0.35 1247 |  +13.99  438 |  BYU
1135  Kamari Jones              =  +0.79      111  |   +0.25 1426 |   +0.53 1049 |   -3.70 1938 |  LIU
1136  Jelani Hamilton           =  +0.78      262  |   +1.29  533 |   -0.51 2207 |   +1.01 1477 |  Fla. Atlantic
1137  KC Ugwuakazi              =  +0.78      222  |   -0.58 2262 |   +1.36  389 |   -5.77 2134 |  Robert Morris
1138  Devin Williams            =  +0.78      220  |   +0.80  882 |   -0.03 1687 |   +9.26  776 |  Seton Hall
1139  Vaughn Weems              =  +0.78      310  |   +0.65 1033 |   +0.13 1504 |   +8.25  861 |  Nevada
1140  Luke Winkel               =  +0.77      279  |   +0.68 1008 |   +0.10 1534 |   +0.43 1541 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Mekai Johnson             =  +0.77      116  |   -0.41 2094 |   +1.18  494 |   +8.93  806 |  Saint Joseph's
1142  Akai Fleming              =  +0.77       96  |   +0.53 1144 |   +0.25 1374 |  +15.28  382 |  Cincinnati
1143  Aaron Goldstein           =  +0.77      125  |   +1.18  603 |   -0.40 2095 |   +2.46 1363 |  South Alabama
1144  Kris Keinys               =  +0.77      142  |   +0.62 1059 |   +0.16 1467 |   +8.89  810 |  Houston Christian
1145  Jayden Harris             =  +0.77      283  |   +0.42 1260 |   +0.35 1255 |   +0.25 1560 |  UMass Lowell
1146  Kanaan Carlyle            =  +0.77      368  |   +0.75  926 |   +0.02 1641 |   +0.69 1510 |  Fla. Atlantic
1147  Jamari Phillips           =  +0.76      250  |   +0.04 1647 |   +0.72  855 |   +0.86 1490 |  Washington St.
1148  Sir Issac Herron          =  +0.76      108  |   +0.24 1446 |   +0.53 1056 |   +2.72 1340 |  Temple
1149  Kaden Magwood             =  +0.76      141  |   +0.18 1495 |   +0.58  995 |  +12.44  548 |  Murray St.
1150  Tai Turnage               =  +0.76      223  |   +0.85  856 |   -0.09 1746 |   -0.80 1645 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Gavin Gores               =  +0.76      212  |   -0.18 1883 |   +0.93  686 |  +11.09  646 |  Wyoming
1152  Jeremiah Cherry           =  +0.76      248  |   +0.93  783 |   -0.17 1833 |   +9.84  745 |  San Diego St.
1153  Ariik Mawien              =  +0.76      113  |   +0.70  974 |   +0.05 1592 |   -1.92 1750 |  Northern Colo.
1154  Hudson Scroggins          =  +0.76      102  |   +0.72  956 |   +0.03 1620 |   +7.16  952 |  Valparaiso
1155  Elias Obenyah             =  +0.76      162  |   +0.05 1641 |   +0.71  868 |   +7.65  908 |  Stanford
1156  Jorke Aav                 =  +0.76      186  |   +0.02 1676 |   +0.73  847 |   +0.47 1533 |  Longwood
1157  Dhani Miller              =  +0.75      251  |   -0.23 1925 |   +0.98  644 |   +1.76 1416 |  Kent St.
1158  Gerard O'Keefe            =  +0.75      340  |   +0.95  763 |   -0.20 1858 |   +6.28 1001 |  Columbia
1159  Adam Harakow              =  +0.75      237  |   +0.04 1659 |   +0.72  857 |   +6.44  994 |  Western Mich.
1160  Jasai Miles               =  +0.75      343  |   +0.34 1338 |   +0.41 1176 |   +1.95 1401 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Omarr Smith               =  +0.75       95  |   +0.02 1677 |   +0.73  852 |   +0.83 1493 |  New Mexico St.
1162  Zander Carter             =  +0.75      280  |   +1.06  666 |   -0.31 1984 |   +4.70 1154 |  Liberty
1163  Cale Barclay              =  +0.75      210  |   +0.44 1242 |   +0.31 1309 |   -7.97 2329 |  Southern Utah
1164  Nick Petronio             =  +0.75      306  |   +0.71  970 |   +0.04 1614 |   +3.66 1261 |  Delaware
1165  Jon Mekonnen              =  +0.74      280  |   +1.27  550 |   -0.53 2224 |   +5.93 1042 |  South Dakota St.
1166  Sayon Keita               =  +0.74      228  |   +0.35 1322 |   +0.39 1205 |   +5.00 1126 |  North Carolina
1167  Christopher Kirkpatrick   =  +0.74      289  |   +0.94  775 |   -0.20 1856 |   +1.94 1405 |  Princeton
1168  Eoin Dillon               =  +0.74      193  |   -0.24 1943 |   +0.98  639 |   +2.70 1345 |  Belmont
1169  Precious Idiaru           =  +0.74      255  |   +1.44  451 |   -0.70 2390 |   -0.25 1598 |  IU Indy
1170  Elijah Price              =  +0.74      323  |   +1.06  665 |   -0.33 1996 |   +8.42  845 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Luke Gray                 =  +0.74      251  |   +0.20 1476 |   +0.53 1052 |   -3.09 1879 |  Oral Roberts
1172  Michael Belle             =  +0.73      177  |   +0.31 1360 |   +0.42 1168 |   +9.88  742 |  VCU
1173  Max Pikaar                =  +0.73      327  |   +1.55  398 |   -0.82 2500 |   +6.08 1023 |  Southern Ill.
1174  Elijah Duval              =  +0.73      202  |   +0.88  829 |   -0.15 1817 |   +3.21 1296 |  UAB
1175  Luke Rasmussen            =  +0.73      250  |   +0.12 1566 |   +0.61  972 |   +5.13 1113 |  Marshall
1176  Elton James               =  +0.73      150  |   +0.46 1216 |   +0.27 1346 |   +1.56 1432 |  Ga. Southern
1177  Elijah Saunders           =  +0.73      148  |   +0.99  728 |   -0.26 1925 |   +7.55  919 |  Providence
1178  Jevon Porter              =  +0.73      339  |   +1.01  709 |   -0.28 1951 |   +2.14 1383 |  LMU (CA)
1179  Jaylen Harrell            =  +0.73      313  |   +1.63  362 |   -0.91 2584 |   -1.36 1702 |  Washington St.
1180  Ben Bradford              =  +0.72      323  |   -0.06 1765 |   +0.79  800 |   +2.56 1352 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  JaQualon "JQ" Roberts     =  +0.72      156  |   +0.29 1384 |   +0.43 1165 |  +12.20  567 |  Davidson
1182  Julius Price              =  +0.72      414  |   +0.61 1063 |   +0.11 1519 |   +6.95  967 |  Stanford
1183  Josh Goodwin              =  +0.72      102  |   +0.04 1656 |   +0.68  903 |   +3.57 1269 |  Northeastern
1184  Dallis Dillard            =  +0.72      198  |   +0.46 1205 |   +0.25 1364 |   +1.64 1428 |  Temple
1185  Katrelle Harmon           =  +0.71      252  |   +0.77  909 |   -0.06 1719 |   +7.13  954 |  Creighton
1186  Jordan Clayton            =  +0.71      337  |   +0.44 1239 |   +0.27 1350 |   +0.12 1569 |  Massachusetts
1187  Jibbe Sicking             =  +0.71      262  |   -0.88 2528 |   +1.59  263 |   +3.36 1288 |  Kansas City
1188  Chidi Chiakwelu           =  +0.71      227  |   +0.27 1410 |   +0.44 1157 |   -3.09 1878 |  Presbyterian
1189  Kiyan Anthony             =  +0.71      234  |   -0.25 1950 |   +0.96  661 |  +13.15  499 |  Syracuse
1190  Demar Burton              =  +0.71      170  |   +0.56 1116 |   +0.15 1470 |   -9.99 2512 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Josh Bowman               =  +0.71      121  |   +1.10  645 |   -0.39 2081 |   +8.06  879 |  Chattanooga
1192  Fynn Lastring             =  +0.71      202  |   +0.46 1222 |   +0.25 1368 |   +5.09 1117 |  New Mexico
1193  Ryan Blount               =  +0.70      243  |   +0.46 1206 |   +0.24 1380 |   +3.16 1299 |  Tulane
1194  Julen Iturbe              =  +0.70      309  |   +0.46 1210 |   +0.24 1376 |   +1.06 1475 |  American
1195  Cade Bennett              =  +0.70      194  |   +1.12  634 |   -0.42 2109 |   -5.79 2137 |  Northern Ariz.
1196  Reid Ducharme             =  +0.70      363  |   +1.52  408 |   -0.82 2504 |   +5.86 1048 |  Siena
1197  Hunter Harding            =  +0.70      160  |   +0.93  780 |   -0.23 1896 |   -2.07 1772 |  Elon
1198  Buddy Hammer Jr.          =  +0.69      151  |   +0.01 1695 |   +0.68  900 |   +8.98  800 |  Akron
1199  Riley Jacobs              =  +0.69      330  |   -0.05 1749 |   +0.74  840 |   -5.82 2141 |  UMBC
1200  Desmond Kent Jr.          =  +0.69      169  |   +0.67 1019 |   +0.03 1628 |   -4.10 1979 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Ethan Elliott             =  +0.69      193  |   -0.03 1726 |   +0.72  858 |   +2.51 1357 |  Northern Ky.
1202  Luka Savanovic            =  +0.69      114  |   +0.68 1007 |   +0.01 1652 |   +1.90 1408 |  Campbell
1203  Maruan Cicic              =  +0.69      145  |   +1.23  581 |   -0.54 2246 |   -0.99 1666 |  Green Bay
1204  Xander Pintelon           =  +0.68      189  |   -0.16 1857 |   +0.84  751 |  +11.69  602 |  Wake Forest
1205  Will James, Jr.           =  +0.68      289  |   -0.29 1996 |   +0.97  650 |   +0.27 1558 |  Toledo
1206  Brandon Fussell           =  +0.68      137  |   +0.65 1040 |   +0.03 1622 |   +1.72 1420 |  Samford
1207  Kyle Evans                =  +0.68      144  |   -0.30 2002 |   +0.97  647 |  +13.23  492 |  NC State
1208  Shane Blakeney            =  +0.68      129  |   +0.64 1044 |   +0.04 1613 |  +11.04  649 |  South Carolina
1209  Sean Logan                =  +0.68      295  |   -0.80 2464 |   +1.48  317 |   +7.59  914 |  Saint Joseph's
1210  Mason Lee                 =  +0.68      245  |   +0.74  938 |   -0.06 1720 |   +1.31 1449 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Clyde Walters             =  +0.68       92  |   -0.12 1813 |   +0.80  785 |  +12.21  566 |  Providence
1212  Damarien Yates            =  +0.68      132  |   -0.33 2033 |   +1.01  617 |   -4.16 1986 |  North Ala.
1213  Keelan Steele             =  +0.68      117  |   +0.29 1389 |   +0.39 1206 |   +0.77 1504 |  Mercer
1214  Trevian Carson            =  +0.68      119  |   +0.46 1220 |   +0.22 1400 |  +13.95  441 |  Cincinnati
1215  Lee Dort                  =  +0.67      100  |   +0.79  901 |   -0.11 1775 |   +7.60  913 |  California
1216  Oscar Goodman             =  +0.67      110  |   +0.37 1303 |   +0.30 1314 |   +9.89  741 |  Michigan
1217  Joshua Obiora             =  +0.67      339  |   +1.14  620 |   -0.47 2172 |   -1.35 1697 |  Delaware St.
1218  Uriyah Rojas              =  +0.67      276  |   +1.57  391 |   -0.90 2578 |   +9.79  747 |  Wyoming
1219  Jackson Williams          =  +0.66      128  |   -0.09 1795 |   +0.76  821 |  +12.50  543 |  Duquesne
1220  Dallas Washington         =  +0.66      177  |   +0.36 1313 |   +0.30 1315 |   -0.35 1603 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Ryan Burbach              =  +0.66      152  |   -0.17 1875 |   +0.83  757 |   +4.60 1167 |  Cornell
1222  Brett Freeman             =  +0.66      140  |   -0.49 2171 |   +1.15  513 |   -1.66 1726 |  Tarleton St.
1223  Cobi Campbell             =  +0.66      111  |   +1.50  418 |   -0.84 2514 |   +8.05  880 |  Liberty
1224  TJ Power                  =  +0.66      368  |   +0.59 1080 |   +0.07 1572 |   +1.88 1411 |  Penn
1225  K.J. Windham              =  +0.66      292  |   +0.47 1196 |   +0.18 1439 |   +6.00 1032 |  James Madison
1226  Marin Petkov              =  +0.65      117  |   -0.23 1926 |   +0.88  726 |   +4.77 1147 |  Ohio
1227  Brayden Young             =  +0.65      221  |   -0.83 2483 |   +1.48  319 |   +0.20 1563 |  Northeastern
1228  B.B. Knight               =  +0.65       91  |   +0.14 1553 |   +0.52 1066 |   +1.64 1427 |  UTRGV
1229  Saliou Niang              =  +0.65      295  |   +0.56 1110 |   +0.09 1540 |  +15.87  352 |  LSU
1230  Korbin Dixon              =  +0.65      108  |   -0.47 2154 |   +1.12  537 |   +0.74 1508 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jay Rodgers               =  +0.65      100  |   +0.11 1569 |   +0.54 1042 |   +9.33  767 |  Penn St.
1232  Caden Symons              =  +0.65      289  |   +0.82  872 |   -0.17 1829 |   +1.56 1433 |  Evansville
1233  RJ Nance                  =  +0.65      249  |   -0.31 2014 |   +0.95  667 |   -2.27 1789 |  Portland
1234  David Terrell Jr.         =  +0.65      260  |   +0.16 1524 |   +0.48 1107 |  +10.21  715 |  SMU
1235  Foday Sheriff             =  +0.65      195  |   +1.43  454 |   -0.79 2473 |   -6.81 2215 |  Chicago St.
1236  Jaylen Thompson           =  +0.64      226  |   -0.67 2339 |   +1.31  425 |   +3.90 1242 |  Pacific
1237  Jaheem Webber             =  +0.64      226  |   +0.36 1315 |   +0.29 1333 |   +7.37  934 |  Southern Ill.
1238  Emmanuel Stephen          =  +0.64      100  |   +0.86  843 |   -0.21 1873 |   +2.92 1320 |  CSUN
1239  Avery Thomas II           =  +0.64      227  |   -0.29 2001 |   +0.93  687 |   +5.65 1064 |  Kennesaw St.
1240  Antonio Dorn              =  +0.64      108  |   +0.54 1129 |   +0.09 1538 |  +12.84  518 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Dillon Watt               =  +0.64      279  |   +0.56 1107 |   +0.08 1565 |   -0.75 1642 |  Army West Point
1242  Jahki Gupton              =  +0.64      172  |   +3.18   36 |   -2.54 3222 |   -7.80 2317 |  Norfolk St.
1243  Ty Pence                  =  +0.63      218  |   +0.02 1688 |   +0.61  960 |   +7.55  920 |  Akron
1244  Maki Johnson              =  +0.63      260  |   +2.12  196 |   -1.49 2986 |   +4.49 1181 |  ETSU
1245  Brennan Miller            =  +0.62      241  |   +1.01  710 |   -0.39 2072 |   -2.48 1814 |  SIUE
1246  Amon Dörries              =  +0.62      303  |   +1.73  322 |   -1.11 2746 |   +4.51 1178 |  Richmond
1247  Brandon Garrison          =  +0.62      246  |   +1.71  330 |   -1.09 2734 |   +4.07 1224 |  Alabama
1248  Chandler Watts            =  +0.62      152  |   +0.36 1314 |   +0.26 1355 |   -3.16 1884 |  Southern Miss.
1249  Mike Broxton jr           =  +0.62      129  |   +1.39  475 |   -0.76 2456 |   -0.91 1655 |  UTSA
1250  Tianhao (Howie) Wu        =  +0.62      129  |   +0.18 1502 |   +0.44 1151 |  -15.28 2854 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Kris Parker               =  +0.62      158  |   -1.30 2844 |   +1.92  144 |   +8.57  831 |  Kennesaw St.
1252  Ben Shtolzberg            =  +0.62      163  |   +0.67 1020 |   -0.05 1703 |  +15.39  378 |  Murray St.
1253  Jayden Dawson             =  +0.62      262  |   +0.01 1697 |   +0.61  968 |   +5.94 1040 |  Loyola Chicago
1254  Gediminas Alisas          =  +0.62      207  |   +1.48  427 |   -0.86 2543 |   +3.12 1304 |  SFA
1255  Lazar Milosevic           =  +0.62      219  |   +1.83  283 |   -1.21 2820 |   -0.78 1643 |  Longwood
1256  Brandon Rechsteiner       =  +0.62      396  |   +0.42 1264 |   +0.20 1417 |   -0.66 1633 |  Kansas St.
1257  Christian Jones           =  +0.61      234  |   +0.69  984 |   -0.08 1743 |  +14.18  432 |  Murray St.
1258  Tunde Vahlberg Fasasi     =  +0.61      328  |   +0.56 1109 |   +0.05 1593 |   +7.24  946 |  New Mexico
1259  Ndewedo Newbury           =  +0.61      223  |   -0.87 2521 |   +1.48  322 |   +5.88 1046 |  San Francisco
1260  Bryce Heard               =  +0.61      258  |   +0.07 1621 |   +0.54 1043 |   +9.76  750 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Christian Doerr           =  +0.61      215  |   -0.04 1741 |   +0.65  928 |   +8.00  882 |  Towson
1262  Alton Hamilton IV         =  +0.61      301  |   -0.00 1710 |   +0.61  962 |   -7.22 2255 |  Eastern Wash.
1263  Ali Assran                =  +0.61      152  |   -0.35 2049 |   +0.96  660 |   -4.89 2044 |  Cal Poly
1264  Noah Feddersen            =  +0.61      266  |   -0.84 2495 |   +1.44  353 |   +4.67 1159 |  Colorado
1265  Aidan McDowell            =  +0.61      312  |   +0.04 1653 |   +0.57 1008 |   -3.48 1913 |  Sam Houston
1266  Isaac Celiscar            =  +0.61      235  |   -0.15 1841 |   +0.75  827 |  +10.68  682 |  Baylor
1267  Alonzo Clawson-Smith      =  +0.61      207  |   +0.80  883 |   -0.20 1855 |   -8.21 2357 |  Southeast Mo. St.
1268  Nehemiah Pollard          =  +0.61       94  |   +0.62 1058 |   -0.01 1672 |   +3.27 1294 |  Portland St.
1269  Manie Joses               =  +0.61      115  |   -0.72 2392 |   +1.33  412 |   +5.95 1039 |  Hawaii
1270  Boogie Fland              =  +0.61      122  |   +0.18 1496 |   +0.42 1169 |   +3.91 1241 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Tijan Saine Jr.           =  +0.60      339  |   +0.99  725 |   -0.39 2075 |   +1.00 1479 |  FIU
1272  Dwayne Aristode           =  +0.60      172  |   +1.30  529 |   -0.70 2394 |   +5.73 1057 |  Oregon
1273  Josh Irving               =  +0.60      165  |   -0.15 1839 |   +0.74  841 |  +15.54  363 |  Texas A&M
1274  Kareem Thomas             =  +0.59      110  |   -1.30 2846 |   +1.89  149 |  +15.36  379 |  Seton Hall
1275  Augustus Gerhart          =  +0.59      218  |   +0.49 1180 |   +0.10 1527 |   +3.20 1298 |  Penn
1276  Deywilk Tavarez           =  +0.59      128  |   +1.12  637 |   -0.53 2225 |   -3.76 1946 |  Hofstra
1277  Benny Gealer              =  +0.59      303  |   +1.00  716 |   -0.41 2104 |   +5.92 1044 |  UIC
1278  Josiah Cunningham         =  +0.59      246  |   +0.96  757 |   -0.37 2051 |   +7.99  883 |  Columbia
1279  Jaylen Fenner             =  +0.58      354  |   -0.12 1805 |   +0.70  878 |   +3.87 1248 |  Louisiana Tech
1280  Stas Sivka                =  +0.58      192  |   +0.43 1247 |   +0.15 1475 |   +0.11 1570 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Aidan Cammann             =  +0.57      184  |   +0.39 1289 |   +0.18 1434 |   +9.31  772 |  Stanford
1282  Jacob Bascom              =  +0.57      147  |   -0.92 2572 |   +1.50  312 |   -2.18 1777 |  Central Mich.
1283  Jabez Jenkins             =  +0.57      272  |   -0.86 2516 |   +1.43  356 |   +3.39 1283 |  Belmont
1284  Armon Almuttar            =  +0.57       97  |   -0.12 1804 |   +0.69  894 |   -2.86 1851 |  Northwestern St.
1285  Ylan Esso Essis           =  +0.57      274  |   -0.10 1797 |   +0.67  912 |   +6.27 1004 |  UC Davis
1286  Matt Bewley               =  +0.57      124  |   -0.66 2337 |   +1.23  459 |   -7.06 2240 |  LIU
1287  Izan Almansa              =  +0.57      218  |   -0.62 2302 |   +1.19  487 |   +4.96 1131 |  Gonzaga
1288  Mason Fuentes             =  +0.57      120  |   -0.04 1743 |   +0.61  964 |  -14.09 2799 |  Stetson
1289  Jeremiah Johnson          =  +0.57      149  |   +0.54 1127 |   +0.02 1636 |  +12.06  578 |  Tulsa
1290  Langston Redfield         =  +0.57      138  |   +0.38 1295 |   +0.18 1437 |   +4.04 1227 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Tristan Burth             =  +0.56      237  |   -0.61 2290 |   +1.18  495 |   -3.43 1905 |  New Haven
1292  Jonas Boulefaa            =  +0.56      163  |   +0.77  906 |   -0.21 1870 |  +14.73  407 |  Murray St.
1293  Jaylen Alexander          =  +0.56      242  |   -1.41 2897 |   +1.98  132 |   -0.34 1601 |  Kansas St.
1294  Damien Mayo Jr.           =  +0.56      325  |   +0.37 1301 |   +0.19 1429 |   +6.39  997 |  Southern Ill.
1295  Josiah Sanders            =  +0.56      312  |   +0.83  861 |   -0.27 1931 |   +5.51 1084 |  Colorado
1296  Jayden Riley              =  +0.56      114  |   +0.05 1645 |   +0.52 1072 |   -0.70 1636 |  SIUE
1297  Jamarion Davis-Fleming    =  +0.56      104  |   -0.96 2607 |   +1.52  302 |   +5.76 1056 |  Alabama
1298  Adlan Elamin              =  +0.55      123  |   +0.12 1568 |   +0.44 1156 |  +12.08  576 |  Cincinnati
1299  Alliou Fall               =  +0.55      197  |   -0.47 2158 |   +1.03  602 |   +0.81 1496 |  Iona
1300  Obinna Ekezie Jr.         =  +0.55      168  |   +0.28 1396 |   +0.27 1347 |   +6.81  973 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Bryson Lucas              =  +0.55      305  |   +1.92  256 |   -1.37 2921 |   -1.35 1699 |  FGCU
1302  Nolan Winter              =  +0.55      278  |   -0.00 1708 |   +0.55 1025 |   +3.01 1314 |  Wisconsin
1303  Ashton Simmons            =  +0.55      100  |   +0.70  979 |   -0.15 1818 |   +6.51  989 |  SFA
1304  Eli Sancomb               =  +0.55      286  |   +1.41  463 |   -0.86 2545 |   +4.01 1229 |  Liberty
1305  Isaiah Sutherland         =  +0.55      203  |   +0.45 1227 |   +0.10 1533 |   -2.25 1784 |  Green Bay
1306  Darius Adams              =  +0.55      190  |   -0.39 2079 |   +0.94  683 |  +13.05  506 |  NC State
1307  Kai Simpson               =  +0.54      273  |   +0.24 1445 |   +0.30 1313 |   -6.33 2177 |  Northwestern St.
1308  Tristen Guillouette       =  +0.54      104  |   +0.81  874 |   -0.27 1937 |   +5.26 1105 |  FGCU
1309  Isaiah Brown              =  +0.54      152  |   +0.17 1509 |   +0.37 1229 |   +2.89 1324 |  Howard
1310  John Bol                  =  +0.54      271  |   +0.03 1667 |   +0.51 1075 |   +4.07 1221 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Preston Fowler            =  +0.54      329  |   +1.62  368 |   -1.08 2726 |   +5.71 1060 |  James Madison
1312  Nes Emeneke               =  +0.54      161  |   -0.05 1748 |   +0.58  989 |   +4.62 1165 |  UC Irvine
1313  Joe Sayler                =  +0.53      310  |   +1.32  521 |   -0.79 2477 |   +5.22 1106 |  South Dakota St.
1314  Josh Omojafo              =  +0.53      252  |   +1.13  627 |   -0.60 2308 |   +7.25  942 |  South Fla.
1315  Bradley Floyd             =  +0.53      207  |   -0.90 2548 |   +1.43  361 |   -3.96 1966 |  Austin Peay
1316  Arturo Dean               =  +0.52      320  |   +0.60 1070 |   -0.08 1742 |   +2.92 1318 |  UCF
1317  Terry McMorris            =  +0.52      204  |   -0.67 2343 |   +1.19  485 |   +4.69 1156 |  San Diego
1318  Ben Oosterbaan            =  +0.52      195  |   -0.21 1911 |   +0.73  851 |   +8.17  870 |  San Francisco
1319  Cooper Schwieger          =  +0.52      157  |   -0.34 2043 |   +0.86  737 |  +13.83  456 |  Florida St.
1320  Dominykas Daubaris        =  +0.52      146  |   +1.19  599 |   -0.67 2368 |   +8.90  808 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Devon Pryor               =  +0.52      256  |   -0.52 2205 |   +1.04  594 |   -3.12 1883 |  UTRGV
1322  Spencer Ahrens            =  +0.52      343  |   +1.59  384 |   -1.07 2717 |   +8.75  819 |  Boise St.
1323  Ognjen Stankovic          =  +0.52      286  |   +0.14 1551 |   +0.38 1214 |   -2.96 1862 |  Manhattan
1324  Zion Ibekwe               =  +0.51       97  |   +0.57 1096 |   -0.06 1712 |   -1.26 1691 |  Hampton
1325  Chad Cook                 =  +0.51      142  |   -1.17 2765 |   +1.68  225 |   +3.93 1239 |  Richmond
1326  Ryan Kalambay             =  +0.51      144  |   -0.99 2629 |   +1.50  311 |   +7.73  905 |  St. Bonaventure
1327  Johnny Kinziger           =  +0.51      384  |   +1.10  644 |   -0.59 2303 |   +1.65 1426 |  Illinois St.
1328  Isaiah Mbeng              =  +0.51      214  |   +0.17 1514 |   +0.34 1266 |   -2.00 1760 |  Elon
1329  Olivier Rioux             =  +0.51      176  |   +0.30 1373 |   +0.21 1410 |   +3.59 1267 |  UC Irvine
1330  James Brown               =  +0.51      331  |   +0.11 1582 |   +0.40 1189 |   +1.46 1438 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Liutauras Lelevicius      =  +0.51      312  |   +0.52 1148 |   -0.02 1680 |   +2.88 1325 |  Clemson
1332  Mason Ritter              =  +0.51      289  |   +0.99  724 |   -0.49 2186 |   +6.27 1005 |  Columbia
1333  Malick Diallo             =  +0.50      152  |   -0.96 2608 |   +1.46  338 |   +3.86 1249 |  Loyola Chicago
1334  Kevon Vanderhorst         =  +0.50      448  |   -0.66 2338 |   +1.17  502 |   -0.63 1631 |  Iona
1335  Bo Ogden                  =  +0.50      134  |   -0.21 1917 |   +0.71  864 |  +18.86  232 |  Texas
1336  Yoav Berman               =  +0.50      330  |   +0.48 1191 |   +0.02 1638 |   +7.22  950 |  Duquesne
1337  Brock Vice                =  +0.50      287  |   +1.02  704 |   -0.52 2217 |   -1.17 1684 |  Kansas St.
1338  Jack Browder              =  +0.50      193  |   +1.00  719 |   -0.50 2206 |   -0.03 1583 |  Campbell
1339  Trey Harris III           =  +0.49      173  |   +0.17 1523 |   +0.33 1285 |   +0.46 1535 |  Tarleton St.
1340  Myles Walker              =  +0.49      121  |   -0.25 1945 |   +0.74  844 |   +6.59  984 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Brady MacAdams            =  +0.49      100  |   -0.35 2045 |   +0.84  750 |   +2.37 1368 |  Marist
1342  Federico Grani            =  +0.49      123  |   +0.01 1699 |   +0.48 1112 |   +9.47  760 |  New Mexico
1343  Josiah Moore              =  +0.49      302  |   -0.28 1983 |   +0.77  813 |   +3.14 1300 |  Tulane
1344  Jayce Nathaniel           =  +0.49      227  |   +0.40 1277 |   +0.08 1558 |   +4.90 1135 |  UIC
1345  Kaia Isaac                =  +0.48      252  |   -0.85 2505 |   +1.33  409 |   -3.81 1951 |  Portland
1346  Paulius Narvilas          =  +0.48      248  |   +0.77  911 |   -0.29 1953 |   +2.12 1385 |  VMI
1347  Parker Jones              =  +0.48      286  |   +0.97  745 |   -0.49 2192 |   -3.55 1921 |  Colgate
1348  James Morrow              =  +0.48      186  |   +0.00 1707 |   +0.48 1113 |   -8.20 2355 |  Jacksonville
1349  BJ Ward                   =  +0.48      335  |   +0.52 1150 |   -0.04 1698 |   +1.83 1413 |  ETSU
1350  Josh Smith                =  +0.48      250  |   +0.97  751 |   -0.49 2185 |   -4.62 2022 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Isaiah Abraham            =  +0.47      289  |   +0.43 1258 |   +0.05 1597 |   +1.22 1460 |  Kansas St.
1352  Harrison Beauchamp        =  +0.47      100  |   +0.87  837 |   -0.39 2080 |   -5.49 2098 |  Central Ark.
1353  Carter Bjerke             =  +0.47      363  |   +0.74  936 |   -0.27 1934 |   +4.93 1132 |  St. Thomas (MN)
1354  Jeremy Elyzee             =  +0.47      330  |   +1.30  532 |   -0.83 2505 |   +0.49 1530 |  UAB
1355  Howie Keene               =  +0.47      200  |   +0.31 1365 |   +0.16 1464 |   -2.03 1767 |  Montana St.
1356  Je'Shawn Stevenson        =  +0.47      369  |   +0.46 1207 |   +0.00 1655 |   +2.13 1384 |  North Texas
1357  Tajuan Simpkins           =  +0.47      233  |   +1.47  428 |   -1.01 2668 |   +8.30  852 |  Mississippi St.
1358  Chase Martin              =  +0.46      212  |   -0.03 1727 |   +0.49 1103 |   -2.02 1765 |  Oral Roberts
1359  Jayden Pretty             =  +0.46      111  |   +0.11 1570 |   +0.35 1253 |   +0.77 1505 |  South Carolina St.
1360  Nyk Lewis                 =  +0.46      301  |   +0.95  767 |   -0.48 2182 |   +9.27  773 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Kam Burton                =  +0.46      257  |   +1.80  294 |   -1.34 2895 |   -1.03 1668 |  La Salle
1362  Jeff Nwankwo              =  +0.46      315  |   -0.23 1930 |   +0.69  887 |   -3.41 1904 |  Youngstown St.
1363  Owen Larson               =  +0.46      379  |   -0.08 1780 |   +0.53 1047 |   +1.21 1462 |  Drake
1364  Brendan Coyle             =  +0.46      402  |   +0.11 1584 |   +0.35 1249 |   +5.34 1096 |  Siena
1365  TreVaun Clark             =  +0.45      126  |   -0.07 1768 |   +0.52 1062 |   +0.00 1579 |  UT Arlington
1366  Connor Dubsky             =  +0.45      234  |   +1.72  329 |   -1.26 2853 |   -3.97 1967 |  UNC Asheville
1367  Erich Harding             =  +0.45      171  |   -1.43 2907 |   +1.88  158 |   +4.05 1226 |  Marshall
1368  Makhan Diouf              =  +0.45      161  |   -0.24 1942 |   +0.69  884 |   -2.23 1783 |  Lindenwood
1369  Maksim Brnovic            =  +0.45      156  |   +0.94  773 |   -0.49 2191 |  +11.12  644 |  Arizona
1370  JT Pettigrew              =  +0.45      281  |   +0.70  975 |   -0.26 1919 |   +4.25 1204 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Baye Fall                 =  +0.44      122  |   +0.07 1618 |   +0.37 1226 |   +2.71 1341 |  Fresno St.
1372  Ryan Hunt                 =  +0.44      126  |   +0.58 1086 |   -0.14 1801 |  +11.95  585 |  TCU
1373  Christophe Pare           =  +0.44      119  |   -1.07 2694 |   +1.51  304 |  -11.03 2597 |  UIW
1374  Rahmir Barno              =  +0.44      171  |   +1.23  577 |   -0.79 2484 |   -1.99 1758 |  UC San Diego
1375  Jhett Carter              =  +0.44      208  |   +0.73  948 |   -0.29 1958 |   -1.05 1669 |  Wofford
1376  Tyler Harris              =  +0.44      116  |   -0.78 2442 |   +1.21  468 |   +3.12 1305 |  UNLV
1377  Abdullah Ahmed            =  +0.44      183  |   -1.21 2787 |   +1.64  241 |   -0.08 1587 |  Massachusetts
1378  Jalyn Collingwood         =  +0.43       90  |   +0.14 1544 |   +0.29 1326 |   +8.95  802 |  Mississippi St.
1379  Dace Pleasant             =  +0.43      183  |   -0.93 2579 |   +1.36  388 |   -7.38 2275 |  Omaha
1380  Terrance Arceneaux        =  +0.43      150  |   +0.36 1309 |   +0.07 1575 |  +16.25  332 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Lazar Djokovic            =  +0.43      294  |   -0.13 1821 |   +0.56 1013 |   +9.06  793 |  VCU
1382  Tyran Mason               =  +0.43      326  |   +0.11 1581 |   +0.32 1288 |   +2.74 1339 |  ETSU
1383  Trey Williams Jr          =  +0.43      131  |   +0.26 1419 |   +0.17 1458 |   +0.93 1484 |  Missouri St.
1384  Bradyn Hubbard            =  +0.43      243  |   +1.21  588 |   -0.78 2469 |   -2.69 1837 |  Little Rock
1385  Karl Poom                 =  +0.43      165  |   +0.91  803 |   -0.48 2177 |   -5.16 2071 |  North Dakota St.
1386  Andrew Hilman             =  +0.43      276  |   +0.13 1554 |   +0.29 1323 |   +4.09 1220 |  San Francisco
1387  Mikehi Williams           =  +0.43      180  |   +0.92  795 |   -0.49 2188 |   +3.51 1276 |  Cornell
1388  Landon Clark              =  +0.42      273  |   +0.53 1138 |   -0.11 1770 |   +0.67 1513 |  Princeton
1389  Marcus Adams Jr.          =  +0.42      114  |   -1.20 2785 |   +1.62  249 |   +2.86 1328 |  Hawaii
1390  Jaziah Harper             =  +0.42      186  |   +1.79  295 |   -1.37 2917 |   -5.20 2075 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  De'Ante Green             =  +0.42      275  |   +0.64 1042 |   -0.22 1878 |   +4.37 1193 |  Tennessee Tech
1392  Evan Boisdur              =  +0.42      236  |   +0.32 1353 |   +0.11 1522 |   -2.03 1768 |  Abilene Christian
1393  Quintero Barnett          =  +0.42      342  |   -0.15 1850 |   +0.57 1004 |   -1.09 1675 |  Middle Tenn.
1394  Kenyon DeMuynck           =  +0.42      241  |   +0.55 1125 |   -0.13 1789 |   -8.58 2381 |  Idaho St.
1395  Jeremiah Davis            =  +0.42      227  |   +1.59  380 |   -1.17 2797 |   -3.56 1924 |  Montana St.
1396  Dallas Gardner            =  +0.42      435  |   +0.35 1320 |   +0.06 1577 |   -0.89 1652 |  Ga. Southern
1397  Elidjah Savane            =  +0.42      244  |   -0.84 2500 |   +1.26  450 |   -0.15 1593 |  Ga. Southern
1398  Jeremiah Jones            =  +0.42      248  |   +0.52 1149 |   -0.11 1769 |   +7.12  955 |  Lamar University
1399  Armandas Bancevicius      =  +0.41      142  |   +0.21 1467 |   +0.20 1416 |   +2.27 1375 |  UT Martin
1400  Noah Lewis                =  +0.41      155  |   +0.77  907 |   -0.36 2041 |  +10.50  694 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Dayton Forsythe           =  +0.41      157  |   +0.55 1123 |   -0.14 1803 |   +9.91  740 |  Oklahoma
1402  Travis Perry              =  +0.41      141  |   +0.51 1166 |   -0.10 1765 |   +8.30  854 |  Dayton
1403  Dorian Finister           =  +0.40      241  |   -0.59 2272 |   +1.00  623 |   +5.80 1053 |  Charlotte
1404  Papa Amadou Kante         =  +0.40      211  |   +0.79  900 |   -0.39 2071 |   -2.04 1770 |  Little Rock
1405  TJ Burch                  =  +0.40      226  |   -0.03 1729 |   +0.43 1163 |   +3.10 1307 |  Utah
1406  Fallou Diagne             =  +0.40       96  |   +0.51 1162 |   -0.11 1774 |   -2.04 1769 |  Southern Miss.
1407  Dillon Tingler            =  +0.40      196  |   -0.63 2305 |   +1.02  605 |   -0.83 1648 |  Drexel
1408  DUG.MCDANIEL              =  +0.40       93  |   -0.31 2013 |   +0.70  873 |  +10.73  676 |  Pacific
1409  Nic Codie                 =  +0.39      142  |   -0.91 2559 |   +1.31  428 |   +8.16  872 |  SMU
1410  Sam Wright                =  +0.39      245  |   +0.56 1112 |   -0.16 1827 |   -2.74 1843 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Ilia Ermakov              =  +0.39      333  |   +0.53 1136 |   -0.14 1810 |   +8.46  841 |  St. Bonaventure
1412  Joshua Skinner            =  +0.39      205  |   -1.58 2985 |   +1.97  133 |   -8.60 2384 |  LIU
1413  Dayan Nessah              =  +0.39      247  |   -0.10 1799 |   +0.49 1099 |   +6.05 1025 |  Loyola Chicago
1414  Matt Dann                 =  +0.39      120  |   +0.05 1642 |   +0.34 1262 |   -3.86 1955 |  Sam Houston
1415  Ryan Agarwal              =  +0.39      256  |   -0.26 1959 |   +0.65  931 |   +4.38 1191 |  Loyola Chicago
1416  Marcus McDonald           =  +0.38      147  |   +0.05 1637 |   +0.33 1283 |   -8.46 2367 |  LSU New Orleans
1417  Jaden Tengan              =  +0.38      321  |   +1.95  244 |   -1.57 3021 |   -5.78 2135 |  Long Beach St.
1418  Riley Massey              =  +0.38      362  |   +1.25  566 |   -0.87 2557 |   -5.67 2119 |  North Dakota St.
1419  Chace Holley              =  +0.37      183  |   -0.46 2145 |   +0.83  758 |   +4.81 1142 |  San Diego
1420  Oliver Kanden             =  +0.37      139  |   +0.92  786 |   -0.55 2266 |   +2.65 1349 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Gage Lattimore            =  +0.37      153  |   -0.28 1985 |   +0.65  929 |   +2.89 1323 |  James Madison
1422  Trevon Payton             =  +0.37      287  |   -1.00 2635 |   +1.36  386 |   -2.71 1840 |  Bradley
1423  Dallas Thomas             =  +0.37      241  |   -0.47 2155 |   +0.84  753 |   +2.07 1390 |  Clemson
1424  Tayshawn Comer            =  +0.36      253  |   -0.74 2407 |   +1.10  552 |   +3.03 1313 |  Washington
1425  Youssouf Singare          =  +0.36      219  |   -1.54 2968 |   +1.90  148 |  -14.61 2824 |  Wagner
1426  Jaxson Terry              =  +0.36      127  |   +0.62 1056 |   -0.26 1926 |   +3.76 1255 |  Boston U.
1427  Nathan Kirk               =  +0.35      214  |   +0.73  949 |   -0.38 2055 |   -0.38 1605 |  Iona
1428  Jaden Steppe              =  +0.35      195  |   +0.69  985 |   -0.34 2011 |   -2.89 1855 |  Montana St.
1429  Micah Smith               =  +0.35      211  |   +0.10 1587 |   +0.25 1370 |  -10.32 2536 |  West Ga.
1430  Tim Franks                =  +0.35      302  |   +0.29 1380 |   +0.06 1585 |   +3.94 1236 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Nick Allen                =  +0.35      123  |   -0.05 1744 |   +0.39 1198 |   +4.23 1207 |  Illinois St.
1432  Ethan Taylor              =  +0.35      127  |   +0.43 1253 |   -0.08 1744 |  +11.33  628 |  Michigan St.
1433  Maximo Adams              =  +0.35      264  |   -1.17 2770 |   +1.52  298 |   +4.70 1155 |  North Carolina
1434  Zach Kinziger             =  +0.35      134  |   +0.66 1030 |   -0.31 1979 |   +3.89 1246 |  Wisconsin
1435  Izaiah Pasha              =  +0.34      230  |   -0.23 1929 |   +0.57 1003 |   +7.32  939 |  Duquesne
1436  Isaac Davis               =  +0.34      236  |   +0.32 1354 |   +0.03 1631 |   -0.16 1594 |  Utah Valley
1437  Jabri Fitzpatrick         =  +0.34      253  |   +0.24 1444 |   +0.10 1524 |   +3.00 1315 |  Eastern Mich.
1438  Damarion Winston          =  +0.34      122  |   -1.09 2703 |   +1.43  362 |   -4.92 2053 |  A&M-Corpus Christi
1439  Tyler King                =  +0.34      166  |   -1.01 2642 |   +1.35  400 |   +1.23 1457 |  SIUE
1440  Jamie Kaiser, Jr.         =  +0.34      373  |   +0.67 1016 |   -0.33 1998 |   +3.43 1281 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Isaiah Malone             =  +0.34      161  |   +0.69  990 |   -0.35 2023 |   +3.09 1308 |  UCF
1442  Evan Stinson              =  +0.34      194  |   -0.91 2557 |   +1.25  452 |   +4.56 1172 |  Stanford
1443  Ethan Lin                 =  +0.34      197  |   +1.02  698 |   -0.68 2380 |   +2.26 1377 |  Penn
1444  CJ Geathers               =  +0.34      168  |   +2.43  117 |   -2.10 3169 |   +6.72  979 |  Arkansas St.
1445  Josiah Johnson            =  +0.34      211  |   -0.31 2012 |   +0.64  934 |   +3.38 1285 |  UC Irvine
1446  Tristan Hankins           =  +0.33      325  |   +0.74  944 |   -0.40 2094 |   -2.28 1790 |  UT Arlington
1447  Elijah Gertrude           =  +0.33      218  |   -0.23 1927 |   +0.56 1019 |  +13.93  444 |  Virginia
1448  Luke Isaak                =  +0.33       98  |   -0.30 2005 |   +0.63  949 |   +6.48  991 |  UC Irvine
1449  Ashton Reynolds           =  +0.32      174  |   -0.28 1974 |   +0.60  975 |   -7.11 2243 |  Central Conn. St.
1450  Lenny Anigbata            =  +0.32      257  |   +0.31 1359 |   +0.00 1656 |   +3.56 1270 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Caleb Steger              =  +0.31      102  |   +0.69  986 |   -0.38 2056 |  +10.28  711 |  Texas St.
1452  Xavier Amos               =  +0.31      143  |   -0.62 2300 |   +0.94  685 |   +6.45  993 |  Loyola Chicago
1453  Dusan Makitan             =  +0.31      300  |   +1.04  683 |   -0.73 2420 |   +4.00 1230 |  Ohio
1454  DANIEL.JAMES              =  +0.31      162  |   -0.84 2499 |   +1.15  510 |   -1.96 1754 |  Central Conn. St.
1455  Rashawn Tibby             =  +0.31       92  |   -0.12 1808 |   +0.43 1164 |   -1.74 1736 |  Central Conn. St.
1456  Kany Musungay Tchanda     =  +0.31      126  |   +0.57 1093 |   -0.26 1928 |   -3.04 1872 |  Longwood
1457  Timotej Malovec           =  +0.31      232  |   +1.01  711 |   -0.70 2391 |   -2.07 1771 |  Kansas St.
1458  Dominykas Pleta           =  +0.31      191  |   -0.32 2026 |   +0.63  947 |  +12.34  553 |  Iowa St.
1459  Tiefing Diawara           =  +0.31      128  |   +1.65  358 |   -1.34 2900 |   +6.53  986 |  South Fla.
1460  Tony Williams             =  +0.30      294  |   +0.14 1547 |   +0.16 1459 |   +2.05 1393 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Kaleb Popotte             =  +0.30       94  |   -0.74 2411 |   +1.05  587 |   -9.05 2429 |  Chicago St.
1462  Salim London              =  +0.30      382  |   +0.66 1024 |   -0.36 2035 |   -0.33 1600 |  UAB
1463  Kareem Stagg              =  +0.30      243  |   +1.95  249 |   -1.64 3042 |   +7.25  943 |  Georgia
1464  Julian Bowie              =  +0.30      203  |   +1.00  714 |   -0.70 2396 |   +6.53  987 |  Boise St.
1465  Izzy Miles                =  +0.30      124  |   +0.18 1505 |   +0.13 1502 |   -5.79 2136 |  Northwestern St.
1466  Carlos Medlock Jr.        =  +0.30      136  |   +0.66 1023 |   -0.36 2043 |  +10.92  662 |  Michigan St.
1467  Troy Plumtree             =  +0.30      163  |   +2.04  216 |   -1.74 3077 |   -5.45 2094 |  Cal Poly
1468  Timoty van der Knaap      =  +0.30      194  |   -1.00 2639 |   +1.30  434 |   -2.54 1821 |  Bradley
1469  Gasper Kocevar            =  +0.30      106  |   -0.11 1803 |   +0.41 1180 |   +3.74 1257 |  Howard
1470  Aidan Rice                =  +0.30      249  |   +0.50 1173 |   -0.20 1862 |   -1.82 1742 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Frederik Erichsen         =  +0.30      247  |   -0.50 2179 |   +0.79  790 |   -3.72 1943 |  Radford
1472  Jacob Meyer               =  +0.30      464  |   +0.07 1622 |   +0.22 1399 |   +0.99 1481 |  Georgia St.
1473  Bryce Ruglass Dortch      =  +0.29      136  |   -0.15 1847 |   +0.44 1154 |   +9.23  781 |  Notre Dame
1474  Josiah Shackelford        =  +0.29      282  |   +1.35  503 |   -1.05 2703 |   +2.85 1330 |  Bowling Green
1475  Marvin Christie III       =  +0.29      100  |   -0.22 1923 |   +0.51 1077 |   -0.91 1654 |  Jacksonville St.
1476  Jazz Gardner              =  +0.29      149  |   -0.71 2386 |   +1.00  622 |   +7.02  964 |  Saint Mary's (CA)
1477  Tylis Jordan              =  +0.28      365  |   +1.59  381 |   -1.31 2882 |   +4.99 1127 |  Georgia Tech
1478  Dallas Hobbs              =  +0.28      207  |   +0.04 1651 |   +0.24 1382 |   +0.55 1520 |  Rice
1479  Evan Ashe                 =  +0.28      174  |   -0.04 1734 |   +0.31 1300 |   -1.15 1682 |  Binghamton
1480  Sam Walters               =  +0.27      206  |   +0.31 1357 |   -0.04 1697 |   -3.32 1897 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Anton Strelnikov          =  +0.27      172  |   -0.01 1719 |   +0.29 1331 |   +1.39 1443 |  Dartmouth
1482  LaDricus Pittman          =  +0.27      303  |   +0.48 1188 |   -0.21 1867 |   -2.64 1834 |  Drexel
1483  Eren Banks                =  +0.27      179  |   +0.14 1543 |   +0.13 1501 |   +0.00 1580 |  App State
1484  Jamal Sumlin              =  +0.27      250  |   +0.58 1084 |   -0.31 1983 |   +0.55 1521 |  Kent St.
1485  Dean Shepherd             =  +0.27      149  |   +0.02 1686 |   +0.25 1367 |   +0.83 1494 |  Delaware St.
1486  Michael Walz              =  +0.27      232  |   +0.18 1498 |   +0.08 1553 |   +5.63 1065 |  Charlotte
1487  Owen Mackay               =  +0.26      323  |   +0.20 1478 |   +0.06 1582 |   -4.70 2030 |  Utah Tech
1488  Caleb Hollenbeck          =  +0.26      199  |   +0.97  753 |   -0.70 2398 |   +3.84 1251 |  Tennessee Tech
1489  Will McClendon            =  +0.26      270  |   +0.97  742 |   -0.71 2406 |   +4.50 1180 |  Pepperdine
1490  Kaseem Watson             =  +0.26      329  |   +0.10 1592 |   +0.16 1463 |   +0.58 1518 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Ponce James               =  +0.26      257  |   -1.36 2874 |   +1.62  252 |   +1.88 1410 |  N.C. A&T
1492  Troy Henderson            =  +0.26      126  |   +0.51 1165 |   -0.25 1909 |   +8.26  860 |  Tennessee
1493  Yaroslav Nikonov          =  +0.26      316  |   +0.57 1100 |   -0.31 1977 |   -1.94 1752 |  Portland St.
1494  Aaron Ekwere              =  +0.26      289  |   -0.46 2146 |   +0.71  863 |   -3.72 1941 |  The Citadel
1495  Jarne Elouna Eyenga       =  +0.25      136  |   +1.25  564 |   -1.00 2660 |   +0.48 1532 |  Rice
1496  Tristan Thompson          =  +0.25      293  |   -0.90 2547 |   +1.15  509 |   -3.43 1907 |  Coastal Carolina
1497  Martin Giant              =  +0.25      131  |   +0.64 1045 |   -0.39 2073 |   -5.82 2142 |  UNC Greensboro
1498  Chike Ndefo               =  +0.25      117  |   -2.10 3149 |   +2.35   68 |   +7.11  957 |  Towson
1499  Sebastian Mack            =  +0.25      301  |   +0.43 1249 |   -0.18 1844 |   -0.29 1599 |  UNLV
1500  Trap Johnson              =  +0.25      266  |   -0.39 2077 |   +0.64  937 |   +1.32 1448 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Dennis Parker, Jr.        =  +0.25      124  |   +0.86  839 |   -0.62 2320 |   +7.86  897 |  Kansas
1502  RJ.YOUNG                  =  +0.25      108  |   -0.56 2244 |   +0.80  783 |   -2.97 1864 |  Central Ark.
1503  Baboucarr Njie            =  +0.24      166  |   +0.25 1432 |   -0.01 1669 |   +1.11 1469 |  Temple
1504  Uriah Tenette             =  +0.24      339  |   +0.29 1391 |   -0.05 1702 |   +5.52 1080 |  New Mexico
1505  Rytis Petraitis           =  +0.24      136  |   -0.07 1769 |   +0.31 1310 |   +6.35 1000 |  New Mexico
1506  CJ Beaumont               =  +0.24       97  |   -0.09 1796 |   +0.33 1282 |   +6.19 1015 |  Kennesaw St.
1507  Tylon Chatman             =  +0.23      224  |   -0.81 2469 |   +1.04  589 |   -3.34 1901 |  UNC Asheville
1508  Zach Howell               =  +0.23      278  |   +0.75  923 |   -0.53 2223 |   +2.44 1364 |  Bowling Green
1509  Braelon Green             =  +0.23      280  |   -0.69 2366 |   +0.92  701 |   +2.86 1329 |  Eastern Mich.
1510  Bryce Quinet              =  +0.22      366  |   +0.74  937 |   -0.52 2220 |   +0.48 1531 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Eian Elmer                =  +0.22      216  |   -0.32 2030 |   +0.54 1034 |   +3.71 1259 |  Wisconsin
1512  Matt Mayock               =  +0.22      308  |   +0.99  727 |   -0.78 2466 |   -0.14 1592 |  American
1513  Issac Williamson          =  +0.21      204  |   -1.14 2754 |   +1.36  396 |   -1.18 1687 |  UNLV
1514  Eric Parnell              =  +0.21      123  |   +0.68 1000 |   -0.47 2174 |   +3.38 1286 |  Georgia St.
1515  Elijah Garner             =  +0.21      200  |   +0.74  943 |   -0.53 2231 |   -9.36 2458 |  Idaho St.
1516  Will Occomy               =  +0.21       99  |   -1.33 2856 |   +1.53  291 |   -3.43 1908 |  Robert Morris
1517  Josiah Parker             =  +0.21      235  |   +0.81  878 |   -0.60 2312 |   +8.45  843 |  Georgetown
1518  Makhi Leach               =  +0.20      297  |   +1.47  432 |   -1.26 2850 |   +2.71 1342 |  Bowling Green
1519  Jack Graham               =  +0.20      274  |   -0.44 2124 |   +0.64  935 |   -1.61 1723 |  Marist
1520  Dragos Lungu              =  +0.20      325  |   +0.39 1286 |   -0.19 1852 |   +1.36 1447 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Seven Spurlock            =  +0.20      150  |   +0.56 1114 |   -0.36 2029 |   +2.77 1337 |  Oregon
1522  Preston Turner            =  +0.20      139  |   -1.16 2762 |   +1.36  391 |   -1.49 1713 |  UTSA
1523  Devyn Martin              =  +0.20       93  |   -0.33 2034 |   +0.53 1054 |   -1.37 1704 |  Lipscomb
1524  Seydina N'Diaye           =  +0.20      209  |   -0.82 2480 |   +1.02  610 |   +1.11 1470 |  FIU
1525  Bryson Wilson             =  +0.20      133  |   -0.35 2047 |   +0.55 1028 |   -4.81 2035 |  Saint Peter's
1526  Christian Williams        =  +0.20      282  |   +0.47 1197 |   -0.28 1940 |   -0.01 1582 |  Cal St. Fullerton
1527  Gavin Ripp                =  +0.20      336  |   +0.06 1630 |   +0.13 1496 |   +3.76 1254 |  Pacific
1528  Peyton White              =  +0.19      235  |   +0.39 1290 |   -0.19 1854 |   +7.53  923 |  Nevada
1529  Cameron Holmes            =  +0.19      181  |   +0.89  817 |   -0.70 2392 |  +10.16  721 |  Arizona
1530  Kaden Tate                =  +0.19      173  |   -1.64 3013 |   +1.83  175 |   -6.21 2166 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Elijah Parker             =  +0.19      167  |   +0.10 1589 |   +0.09 1550 |   -3.81 1952 |  Central Conn. St.
1532  Justin McBride            =  +0.19      108  |   +0.46 1219 |   -0.27 1932 |   +6.11 1021 |  Kentucky
1533  Edward Onyia              =  +0.19      169  |   -0.28 1989 |   +0.47 1122 |   -1.17 1686 |  Marist
1534  Akbar Waheed III          =  +0.19       98  |   -0.63 2306 |   +0.81  773 |   +6.97  965 |  St. Bonaventure
1535  Jackson Hicke             =  +0.19      369  |   -0.14 1838 |   +0.33 1281 |   +0.01 1578 |  Princeton
1536  Jayden Williams           =  +0.18       97  |   -0.15 1846 |   +0.33 1284 |  -16.83 2934 |  Jackson St.
1537  Jason Fontenet II         =  +0.18      266  |   +0.03 1671 |   +0.16 1468 |   +9.48  759 |  Rhode Island
1538  Tucker Anderson           =  +0.18      163  |   -0.07 1777 |   +0.25 1362 |   -4.02 1969 |  Central Ark.
1539  Ethan Potter              =  +0.18      321  |   +0.10 1596 |   +0.08 1561 |   -5.43 2091 |  Utah Tech
1540  Antoine Hurns             =  +0.18      167  |   -0.16 1854 |   +0.33 1273 |   +2.15 1381 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Cameron Grant             =  +0.18      304  |   +1.11  638 |   -0.94 2616 |   -6.62 2201 |  UNC Greensboro
1542  Marvin McGhee IV          =  +0.17      177  |   +0.97  747 |   -0.80 2488 |  +10.07  733 |  UC Santa Barbara
1543  Frank Oguche              =  +0.17      216  |   +0.57 1088 |   -0.40 2091 |   +4.61 1166 |  Charlotte
1544  Brock McClure             =  +0.17      109  |   +0.86  840 |   -0.69 2383 |   +5.98 1035 |  Southern Ill.
1545  Dontae Russo-Nance        =  +0.17      189  |   -0.66 2331 |   +0.82  760 |   +6.60  982 |  Pepperdine
1546  Daniel Ogunyemi           =  +0.17      267  |   +0.41 1272 |   -0.24 1900 |   -5.16 2072 |  Yale
1547  Hamad Mousa               =  +0.16      287  |   +0.86  838 |   -0.70 2393 |   -8.02 2332 |  Cal Poly
1548  Louis OKeefe              =  +0.16      145  |   -0.78 2445 |   +0.94  679 |   +0.80 1497 |  Princeton
1549  Isaiah Watts              =  +0.16      259  |   -0.07 1771 |   +0.23 1393 |   -3.65 1934 |  UTSA
1550  Victor Valdes             =  +0.16      279  |   +0.47 1195 |   -0.31 1982 |   +1.95 1402 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Grant Best                =  +0.16      346  |   -0.29 1993 |   +0.45 1146 |   +0.78 1500 |  Air Force
1552  Matija Samar              =  +0.16      187  |   +1.20  595 |   -1.04 2693 |   +2.87 1326 |  Kansas City
1553  Jaylon Johnson            =  +0.16       91  |   -0.54 2226 |   +0.70  880 |   -7.17 2250 |  UNC Asheville
1554  Dylan Benner              =  +0.15      180  |   +0.25 1435 |   -0.09 1751 |   -2.29 1792 |  Army West Point
1555  Ty-Laur Johnson           =  +0.15      238  |   -0.81 2473 |   +0.97  654 |   -2.36 1803 |  Tennessee St.
1556  Connor Teasley            =  +0.15      108  |   -0.15 1851 |   +0.30 1317 |  -12.52 2696 |  Bethune-Cookman
1557  Cal Liston                =  +0.15      106  |   +0.21 1468 |   -0.06 1728 |   +1.67 1424 |  VMI
1558  Christian Alston          =  +0.15      168  |   +0.89  819 |   -0.74 2435 |   -1.28 1692 |  Tennessee St.
1559  Madison Durr              =  +0.14      294  |   -0.35 2050 |   +0.50 1090 |   -9.66 2478 |  Monmouth
1560  Charlie Dimmock           =  +0.14       98  |   -0.32 2029 |   +0.47 1129 |   -5.72 2128 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Blake Forrest             =  +0.14      224  |   -0.28 1987 |   +0.43 1166 |   -4.36 2004 |  Colgate
1562  Mari Jordan               =  +0.14      238  |   -0.51 2201 |   +0.65  924 |  -11.82 2651 |  Bethune-Cookman
1563  David Torresani           =  +0.14      107  |   -1.42 2902 |   +1.56  274 |   +9.41  762 |  San Diego St.
1564  Clayton Parker            =  +0.13      305  |   +1.44  444 |   -1.31 2879 |   -7.28 2262 |  Morehead St.
1565  Del Jones                 =  +0.13      103  |   -0.92 2566 |   +1.05  583 |   +8.10  876 |  Seton Hall
1566  Wei Lin                   =  +0.13      167  |   +0.01 1694 |   +0.12 1510 |   +5.26 1104 |  Oregon
1567  Josh Reed                 =  +0.13      305  |   +0.10 1600 |   +0.04 1617 |   +4.01 1228 |  Penn St.
1568  Lazerek Houston           =  +0.13      331  |   +1.26  557 |   -1.13 2763 |   -2.29 1793 |  Washington St.
1569  Darius Ratliff            =  +0.13      229  |   -0.05 1750 |   +0.18 1445 |  +12.93  513 |  Southern California
1570  Victor Okojie             =  +0.13      374  |   +0.12 1567 |   +0.01 1650 |   -0.45 1611 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Jasiah Jervis             =  +0.13      270  |   -0.56 2248 |   +0.69  888 |  +10.21  714 |  Michigan St.
1572  Justin Bolis              =  +0.13      268  |   +0.08 1610 |   +0.05 1602 |   -7.73 2307 |  Omaha
1573  Tre Powell                =  +0.13      142  |   +0.97  746 |   -0.84 2518 |  -13.87 2788 |  Alabama St.
1574  Levi Ball                 =  +0.12      199  |   -0.56 2249 |   +0.69  893 |   +5.42 1087 |  Kennesaw St.
1575  Reese Miller              =  +0.12      246  |   -0.58 2261 |   +0.70  869 |   +5.52 1079 |  UTEP
1576  Elijah Brooks             =  +0.12      195  |   -0.45 2141 |   +0.57 1000 |   -1.99 1757 |  FGCU
1577  Sean Jones                =  +0.12      408  |   +0.29 1388 |   -0.17 1835 |   -1.56 1717 |  Toledo
1578  Tanner Hayhurst           =  +0.12      251  |   -0.93 2583 |   +1.05  581 |   +4.14 1214 |  Western Mich.
1579  Samson Reilly             =  +0.11      262  |   +1.90  261 |   -1.78 3086 |   -3.09 1880 |  Sacred Heart
1580  Douglas Langford          =  +0.11      221  |   +0.17 1510 |   -0.06 1714 |   +5.72 1059 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Anthony Smith lll         =  +0.10      334  |   +2.58   88 |   -2.48 3218 |   -7.24 2257 |  Winthrop
1582  Alex Atkinson             =  +0.10      146  |   -1.35 2865 |   +1.45  349 |   +5.29 1101 |  Towson
1583  Nate Malosa               =  +0.10      250  |   -1.22 2800 |   +1.32  418 |  -11.44 2624 |  Milwaukee
1584  Jayden Harrington         =  +0.10      131  |   -1.02 2657 |   +1.12  538 |   -4.31 2003 |  Colgate
1585  Stefanos Spartalis        =  +0.10      371  |   -0.71 2378 |   +0.80  779 |   -9.06 2431 |  Monmouth
1586  Christian Gibson          =  +0.09      318  |   +1.90  260 |   -1.81 3095 |   -5.04 2061 |  Utah Tech
1587  Cameron Elwer             =  +0.09      224  |   +0.92  788 |   -0.83 2506 |   +6.28 1003 |  Furman
1588  Deke Cooper Jr            =  +0.09      171  |   +0.56 1111 |   -0.47 2170 |   +1.38 1444 |  Army West Point
1589  Amir Taylor               =  +0.09      218  |   -0.21 1909 |   +0.29 1324 |   +3.29 1293 |  Kennesaw St.
1590  Vice Zanki                =  +0.09      105  |   +0.15 1538 |   -0.06 1723 |   -2.72 1841 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Jayden Ndjigue            =  +0.09      110  |   -0.49 2169 |   +0.57 1002 |   -4.40 2007 |  Massachusetts
1592  Mikah Ballew              =  +0.08      271  |   +0.34 1337 |   -0.26 1915 |   -1.54 1715 |  CSUN
1593  Zack Davidson             =  +0.08      196  |   +0.03 1664 |   +0.05 1601 |   +3.52 1275 |  Hawaii
1594  Anthony Isaac Jr.         =  +0.08      237  |   -0.09 1791 |   +0.16 1460 |   -4.22 1994 |  Purdue Fort Wayne
1595  Noah Cleveland            =  +0.08      222  |   -0.76 2430 |   +0.84  754 |   +0.09 1572 |  Illinois St.
1596  Justus McNair             =  +0.07      218  |   +0.38 1299 |   -0.31 1971 |   +2.08 1389 |  Valparaiso
1597  Ali Diouf                 =  +0.07      103  |   +0.99  729 |   -0.92 2593 |   -3.81 1953 |  Quinnipiac
1598  Andy Sigiscar             =  +0.07      188  |   -0.49 2176 |   +0.56 1012 |   +0.85 1491 |  LMU (CA)
1599  Peteris Pinnis            =  +0.07      146  |   +0.53 1141 |   -0.46 2158 |  +12.78  524 |  Oregon St.
1600  Ose Okojie                =  +0.07      131  |   -0.67 2340 |   +0.73  845 |   +1.78 1415 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Darius Bivins             =  +0.07      331  |   +0.53 1142 |   -0.46 2160 |   +5.21 1108 |  Saint Mary's (CA)
1602  Dominic Pangonis          =  +0.06      129  |   +0.38 1296 |   -0.32 1989 |  +10.18  718 |  Wright St.
1603  Abijah Franklin           =  +0.06      246  |   +0.76  913 |   -0.71 2403 |   +5.49 1085 |  Furman
1604  Jaeden Roberts            =  +0.06      212  |   +0.22 1454 |   -0.17 1830 |   -7.62 2298 |  Western Caro.
1605  Josh Hayes                =  +0.06      174  |   -0.98 2620 |   +1.03  598 |   -0.50 1617 |  Tarleton St.
1606  Sasa Ciani                =  +0.06      133  |   -0.28 1988 |   +0.34 1264 |   -7.79 2316 |  Sacramento St.
1607  Dalton Scantlebury        =  +0.05      130  |   +0.10 1588 |   -0.05 1705 |   +0.90 1486 |  Penn
1608  Ashley Sims, II           =  +0.05      282  |   -0.35 2046 |   +0.40 1184 |  -10.79 2574 |  Southeastern La.
1609  Courtland Muldrew         =  +0.05      114  |   -0.28 1981 |   +0.33 1280 |  +10.10  725 |  Georgia Tech
1610  Cauã Pacheco              =  +0.05      250  |   -0.47 2153 |   +0.51 1074 |   -3.00 1869 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Blake Nettles             =  +0.05      147  |   +0.47 1202 |   -0.42 2120 |  -14.36 2814 |  Jackson St.
1612  Tyrin Jones               =  +0.04      357  |   +0.90  812 |   -0.85 2528 |   -1.22 1688 |  UNLV
1613  William Whorton           =  +0.04      121  |   +0.44 1237 |   -0.40 2088 |   +0.68 1512 |  Memphis
1614  Daemar Kelly              =  +0.04       99  |   -0.24 1941 |   +0.29 1332 |   -8.51 2373 |  Mercyhurst
1615  Ethan Croley              =  +0.04      266  |   +1.04  680 |   -1.00 2663 |   -3.60 1930 |  Jacksonville St.
1616  Ne'quan Brown             =  +0.04      230  |   +0.97  750 |   -0.93 2603 |   -2.90 1856 |  Green Bay
1617  Ernest Shelton            =  +0.04      250  |   +0.71  966 |   -0.67 2373 |  +10.95  658 |  Boston College
1618  Victory Onuetu            =  +0.04      107  |   -1.28 2828 |   +1.32  420 |   +3.12 1306 |  Wisconsin
1619  Adrame Diongue            =  +0.04      143  |   -1.06 2690 |   +1.10  548 |   -5.36 2086 |  New Mexico St.
1620  Jack Medalie              =  +0.04      118  |   -0.57 2256 |   +0.61  961 |   -7.41 2277 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Ryan Zan                  =  +0.04      344  |   -0.44 2130 |   +0.48 1109 |   -2.11 1775 |  New Hampshire
1622  Leo Ricketts              =  +0.04      273  |   -0.50 2186 |   +0.54 1040 |   -8.35 2361 |  Loyola Maryland
1623  Jaiun Simon               =  +0.04      113  |   -0.51 2198 |   +0.55 1029 |   +7.11  956 |  Dayton
1624  Gioacchino Panzini        =  +0.03      119  |   -0.45 2132 |   +0.48 1115 |   +3.04 1312 |  Cornell
1625  Tom House                 =  +0.03      294  |   +1.23  583 |   -1.19 2808 |   +5.53 1078 |  Furman
1626  Luke Skaljac              =  +0.02      247  |   +0.88  828 |   -0.85 2533 |   +1.94 1404 |  Miami (OH)
1627  Jamier Jones              =  +0.02      250  |   -0.03 1724 |   +0.05 1599 |   +4.66 1160 |  Missouri
1628  Chance Trujillo           =  +0.02      280  |   -1.05 2684 |   +1.08  565 |   +2.71 1343 |  Hawaii
1629  Tahlan Pettway            =  +0.02      344  |   +1.17  607 |   -1.14 2772 |   +5.08 1118 |  UNCW
1630  Mantas Kocanas            =  +0.02      103  |   +0.14 1550 |   -0.12 1778 |   +5.03 1122 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Jasraj Gill               =  +0.02      281  |   +0.25 1431 |   -0.23 1892 |   -2.34 1799 |  Lafayette
1632  Jaylen Hunter-Coleman     =  +0.02      106  |   -0.03 1725 |   +0.04 1608 |   +2.29 1374 |  San Francisco
1633  Nate Guerengomba          =  +0.02      147  |   +0.75  929 |   -0.73 2421 |   -6.50 2191 |  Quinnipiac
1634  BJ Omot                   =  +0.02      176  |   -0.25 1952 |   +0.27 1348 |   -3.44 1909 |  CSUN
1635  Shaun Wysocki             =  +0.01      387  |   +0.55 1120 |   -0.54 2242 |   -4.85 2039 |  Denver
1636  Wyatt DeGraaf             =  +0.01      106  |   +0.11 1572 |   -0.10 1761 |   -0.44 1610 |  Brown
1637  Austin Williford          =  +0.01      225  |   -0.95 2602 |   +0.96  657 |   +7.45  926 |  Saint Joseph's
1638  Zsombor Maronka           =  +0.01      119  |   +0.98  733 |   -0.97 2644 |  +11.01  654 |  St. John's (NY)
1639  Bradey Henige             =  +0.01      269  |   +0.94  769 |   -0.94 2614 |   +0.38 1544 |  Fresno St.
1640  Cameron Jackson           =  +0.01      179  |   +0.76  921 |   -0.75 2440 |   -3.81 1950 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Josh Lowe                 =  +0.00      235  |   +0.25 1434 |   -0.25 1903 |   -5.68 2124 |  Eastern Ky.
1642  Arterio Morris            =  +0.00      177  |   -0.54 2221 |   +0.54 1038 |   -2.26 1786 |  Tennessee St.
1643  Rickey Ballard            =  +0.00      338  |   +0.17 1511 |   -0.17 1837 |   -3.82 1954 |  Queens (NC)
1644  Elhadji Diallo            =  +0.00      137  |   -1.46 2928 |   +1.46  334 |   -1.08 1673 |  UMass Lowell
1645  Tomas Valentiny           =  -0.00      136  |   -0.55 2239 |   +0.55 1027 |   +7.37  933 |  Stony Brook
1646  Ousmane Ndour             =  -0.00      198  |   -0.37 2063 |   +0.37 1223 |   +0.82 1495 |  North Texas
1647  Diego Garavaglia          =  -0.00      101  |   +0.89  820 |   -0.89 2567 |   +9.96  736 |  Rutgers
1648  Sheridan Sharp            =  -0.01      272  |   -0.76 2434 |   +0.75  825 |  -10.15 2523 |  Nicholls
1649  Dimitri Clerc             =  -0.01       96  |   -0.25 1951 |   +0.24 1375 |   +0.39 1543 |  Massachusetts
1650  Chudi Dioramma            =  -0.01      160  |   +0.09 1603 |   -0.10 1768 |   +2.48 1360 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Charles Johnston          =  -0.01      268  |   +0.92  793 |   -0.93 2604 |   +4.84 1138 |  Furman
1652  Christian King            =  -0.01      197  |   +0.64 1046 |   -0.65 2354 |   -4.24 1995 |  Montana St.
1653  Drew Fuquay               =  -0.02      166  |   -0.97 2618 |   +0.96  663 |   -4.91 2050 |  Coastal Carolina
1654  Taye Moore                =  -0.02      205  |   -0.69 2369 |   +0.68  908 |   -7.62 2295 |  Western Ill.
1655  Bowyn Beatty              =  -0.02      119  |   +0.41 1265 |   -0.43 2133 |   -3.74 1944 |  La Salle
1656  DJ Sandi                  =  -0.02      134  |   -0.76 2426 |   +0.73  846 |   -1.49 1712 |  American
1657  Keshawn Fisher            =  -0.02      388  |   +1.96  238 |   -1.99 3147 |   -8.75 2401 |  Winthrop
1658  Jackson Holcombe          =  -0.03      313  |   -0.54 2223 |   +0.52 1071 |   +2.07 1391 |  Utah
1659  Jeremy Lorenz             =  -0.03      358  |   +0.84  857 |   -0.87 2554 |   +3.48 1277 |  St. Thomas (MN)
1660  Linus Holmstrom           =  -0.03      280  |   +0.15 1535 |   -0.18 1846 |   -4.96 2056 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Takai Simpkins            =  -0.03      304  |   +1.56  396 |   -1.59 3025 |   -8.11 2344 |  Lipscomb
1662  Max Majerle               =  -0.03      144  |   +1.25  563 |   -1.28 2864 |   -9.78 2494 |  Northern Ariz.
1663  Gavin Doty                =  -0.03      189  |   +0.29 1387 |   -0.32 1993 |  +12.22  562 |  Syracuse
1664  Boden Williams            =  -0.03      312  |   +0.13 1559 |   -0.16 1824 |   -5.63 2114 |  Oral Roberts
1665  Jacob McFarland           =  -0.03      113  |   -0.12 1809 |   +0.09 1549 |   +2.15 1382 |  Pacific
1666  Bailey Nunn               =  -0.03      216  |   -0.14 1830 |   +0.11 1523 |   +0.26 1559 |  Cal St. Fullerton
1667  Momo Nkugwa               =  -0.03      276  |   +0.84  859 |   -0.87 2556 |   -4.88 2043 |  Vermont
1668  Ja'Corey Lipkins          =  -0.04      246  |   -0.22 1920 |   +0.18 1443 |   -5.60 2112 |  UNC Asheville
1669  Lucas Toukam              =  -0.04      277  |   +0.22 1461 |   -0.26 1913 |   -8.90 2419 |  Northern Ariz.
1670  Liam McChesney            =  -0.04      217  |   +0.55 1124 |   -0.59 2298 |   -4.06 1975 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Ras Elijah Godbolt        =  -0.04      145  |   -0.68 2355 |   +0.64  938 |   -6.66 2206 |  FDU
1672  Jean Lafleur              =  -0.04      110  |   -0.36 2056 |   +0.32 1289 |  -17.83 2965 |  ULM
1673  Elijah Hulsewe            =  -0.04       90  |   +0.38 1298 |   -0.42 2121 |   +4.51 1179 |  UCF
1674  Darius Washington III     =  -0.04      274  |   -0.25 1946 |   +0.20 1414 |   -4.08 1978 |  Coastal Carolina
1675  LJ Hackman                =  -0.05      236  |   +1.01  712 |   -1.05 2702 |   +0.46 1534 |  Western Ky.
1676  Rashund Washington Jr     =  -0.05      310  |   -0.07 1773 |   +0.03 1632 |   +4.38 1189 |  UIC
1677  Jackson Cooper            =  -0.05      289  |   -0.46 2143 |   +0.41 1182 |   -3.18 1886 |  Indiana St.
1678  Caleb Jones               =  -0.05      381  |   +1.78  303 |   -1.83 3107 |   -5.59 2107 |  Queens (NC)
1679  Alon Michaeli             =  -0.05      145  |   -0.55 2236 |   +0.50 1088 |   +5.71 1061 |  Saint Louis
1680  Felipe Quinones           =  -0.05      352  |   +1.36  492 |   -1.41 2951 |   -0.75 1641 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Chuck Love III            =  -0.05      184  |   -0.04 1737 |   -0.02 1677 |   -6.48 2190 |  Austin Peay
1682  Javion Guy-King           =  -0.06      179  |   -0.70 2375 |   +0.64  936 |   -2.01 1762 |  Ball St.
1683  Assane Diop               =  -0.06      320  |   +1.03  689 |   -1.09 2735 |   +1.95 1400 |  Kansas City
1684  Jake Holmes               =  -0.06      178  |   +0.56 1103 |   -0.62 2327 |   -6.03 2155 |  UC San Diego
1685  Pharrel Payne             =  -0.06      331  |   +0.36 1308 |   -0.42 2122 |   +3.95 1234 |  Maryland
1686  Jaren Curtis              =  -0.06      123  |   +0.51 1163 |   -0.57 2284 |  -13.26 2739 |  Wagner
1687  Hamoudy Mashhour          =  -0.06      172  |   +0.50 1172 |   -0.57 2277 |  -14.00 2794 |  Oakland
1688  Michael Madueme           =  -0.06      174  |   -1.52 2958 |   +1.46  341 |   +4.18 1212 |  Columbia
1689  Tyler Nelson              =  -0.06      267  |   +1.28  541 |   -1.35 2901 |   +5.32 1098 |  UNCW
1690  KiJan Robinson            =  -0.06      158  |   -0.41 2098 |   +0.35 1251 |   -0.08 1586 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Camden Heide              =  -0.06      271  |   +0.40 1284 |   -0.46 2161 |   +6.25 1009 |  South Carolina
1692  Jase Butler               =  -0.07      419  |   +1.28  542 |   -1.35 2903 |   -0.07 1585 |  Colorado St.
1693  Fynn Schott               =  -0.07      113  |   +1.00  718 |   -1.06 2711 |   +0.45 1536 |  Utah
1694  Cooper Noard              =  -0.07      298  |   +0.88  823 |   -0.95 2627 |   -2.34 1800 |  Samford
1695  Dayton Williams           =  -0.07       98  |   +0.29 1390 |   -0.36 2036 |   +4.67 1158 |  Loyola Chicago
1696  Curtis Williams Jr.       =  -0.07      279  |   -0.37 2067 |   +0.30 1316 |   +8.89  811 |  High Point
1697  Oliver Kullamäe           =  -0.07      183  |   +0.29 1378 |   -0.37 2047 |   +4.10 1219 |  San Jose St.
1698  Krisnan-Cole Ioane        =  -0.08      187  |   -0.30 2007 |   +0.23 1398 |  -15.62 2873 |  UIW
1699  Quentin Duncan            =  -0.08      169  |   -0.47 2156 |   +0.39 1203 |   -8.53 2375 |  NJIT
1700  Jack Payne                =  -0.08      313  |   -0.21 1908 |   +0.13 1503 |   -6.31 2176 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Jacobe Whitted            =  -0.08      157  |   +0.22 1462 |   -0.30 1962 |   -7.76 2311 |  North Ala.
1702  Xavier McKinney           =  -0.08      155  |   +1.06  670 |   -1.14 2766 |   -6.26 2170 |  Cleveland St.
1703  Oskar Stumer              =  -0.08      310  |   +0.31 1361 |   -0.39 2083 |   -5.06 2064 |  Denver
1704  Jaidyn Coon               =  -0.09      117  |   -0.16 1864 |   +0.07 1568 |  +11.25  631 |  Iowa
1705  Danny Carbuccia           =  -0.09      287  |   -1.14 2746 |   +1.05  584 |   +0.07 1573 |  Massachusetts
1706  Brycen Blaine             =  -0.09      390  |   -0.78 2444 |   +0.69  885 |   -0.41 1608 |  East Carolina
1707  Alier Maluk               =  -0.10      200  |   +0.96  760 |   -1.05 2701 |   +4.93 1133 |  McNeese
1708  Deng Garang               =  -0.10      121  |   +0.66 1029 |   -0.76 2447 |   +0.75 1506 |  Illinois St.
1709  Kade Sebastian            =  -0.10      146  |   +0.37 1304 |   -0.47 2171 |   -3.01 1871 |  American
1710  Mert Kocagozoglu          =  -0.10      127  |   +0.75  927 |   -0.85 2524 |   -7.78 2313 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Treyson Anderson          =  -0.10      205  |   +0.16 1528 |   -0.26 1922 |   +4.83 1140 |  Butler
1712  Isaiah Howard             =  -0.10      349  |   -0.06 1755 |   -0.05 1701 |   -5.51 2099 |  Grambling
1713  Caden Bell                =  -0.10      237  |   +0.24 1443 |   -0.34 2017 |   -5.18 2073 |  UTRGV
1714  Jordan Pyke               =  -0.11      317  |   +0.44 1243 |   -0.55 2254 |   +5.82 1050 |  Arkansas St.
1715  Mujahiid Burton           =  -0.11       94  |   +0.52 1157 |   -0.63 2330 |   -3.01 1870 |  N.C. A&T
1716  Malik Abdullahi           =  -0.11      216  |   -0.37 2064 |   +0.26 1359 |   -0.61 1629 |  Princeton
1717  Angelo Brizzi             =  -0.11      115  |   +0.19 1490 |   -0.30 1968 |   +2.89 1322 |  North Carolina
1718  Jameel Morris             =  -0.11      209  |   -0.45 2139 |   +0.34 1268 |  -13.24 2738 |  Bethune-Cookman
1719  Caleb McAbee              =  -0.11      115  |   -0.29 1994 |   +0.17 1448 |   -4.92 2054 |  Campbell
1720  Trey Campbell             =  -0.11      374  |   +0.06 1632 |   -0.18 1841 |   +2.02 1395 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Connor Sevilla            =  -0.11      232  |   -0.13 1816 |   +0.01 1644 |   +7.97  886 |  UC Davis
1722  Victor Payne              =  -0.12      181  |   +0.44 1236 |   -0.56 2272 |   -4.90 2046 |  Central Conn. St.
1723  Kanye Clary               =  -0.12      102  |   -0.40 2090 |   +0.28 1334 |   +2.70 1344 |  Oklahoma St.
1724  Perry Smith Jr.           =  -0.12       98  |   -0.15 1842 |   +0.03 1626 |   -2.89 1853 |  Delaware St.
1725  Kevin Paul Jr.            =  -0.12      154  |   +0.46 1214 |   -0.58 2290 |   -4.29 1999 |  Alabama A&M
1726  Josh Ahayere              =  -0.12      277  |   +0.76  918 |   -0.88 2560 |   -4.57 2018 |  Colgate
1727  Quentin Heady             =  -0.12      132  |   +1.25  569 |   -1.37 2919 |   -9.88 2502 |  Bethune-Cookman
1728  Makuei Riek               =  -0.12      289  |   -0.64 2320 |   +0.52 1065 |   +0.88 1488 |  Evansville
1729  Filip Borovicanin         =  -0.13      316  |   -0.11 1801 |   -0.02 1681 |   +8.56  833 |  Xavier
1730  Christian Nitu            =  -0.13      171  |   -0.28 1973 |   +0.15 1477 |   +3.98 1233 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Colt Langdon              =  -0.13      127  |   +0.10 1594 |   -0.23 1887 |   +2.85 1331 |  Marshall
1732  Mason Jones               =  -0.13      259  |   -1.48 2937 |   +1.35  398 |   -5.60 2111 |  Ball St.
1733  Kendrick De Luna          =  -0.13      165  |   -0.60 2283 |   +0.47 1125 |   -0.70 1635 |  Cal St. Fullerton
1734  Heri Bukinga              =  -0.14       92  |   -0.94 2592 |   +0.81  776 |  -10.92 2590 |  Omaha
1735  Owen Kelly                =  -0.14      290  |   -0.28 1971 |   +0.14 1487 |   -2.63 1833 |  Lafayette
1736  Carlos Varela             =  -0.14      247  |   -1.15 2756 |   +1.01  614 |   -7.13 2247 |  UMBC
1737  Dezdrick Lindsay          =  -0.14      162  |   +0.27 1412 |   -0.41 2099 |   -3.79 1949 |  Kansas St.
1738  Kordrick Turner           =  -0.14      208  |   -0.64 2317 |   +0.50 1091 |   -7.28 2263 |  Northwestern St.
1739  Mohamed Sankhe            =  -0.14      139  |   -0.83 2487 |   +0.69  891 |   -3.18 1885 |  Washington St.
1740  Anquan Boldin Jr.         =  -0.14      207  |   +0.21 1469 |   -0.35 2024 |   -8.71 2399 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  KK Robinson               =  -0.14      132  |   -0.23 1936 |   +0.09 1543 |   -7.29 2267 |  New Mexico St.
1742  Kaden Cooper              =  -0.14      212  |   -0.28 1979 |   +0.14 1486 |   +0.74 1507 |  East Carolina
1743  Cam Thrower               =  -0.14      165  |   +0.02 1680 |   -0.16 1823 |   -4.43 2008 |  Elon
1744  Demetrius Lilley          =  -0.14      290  |   +0.19 1492 |   -0.33 2007 |   -0.52 1620 |  Binghamton
1745  Cole Crissman             =  -0.14       95  |   -0.76 2432 |   +0.62  957 |   -2.53 1818 |  Ga. Southern
1746  Zati Loubaki              =  -0.15      109  |   -0.70 2372 |   +0.55 1030 |   +2.92 1319 |  Utah
1747  Khani Rooths              =  -0.15      260  |   -0.93 2580 |   +0.78  803 |   +7.57  916 |  Oklahoma
1748  Carter Evanson            =  -0.15      301  |   +0.03 1666 |   -0.18 1842 |   -1.34 1695 |  North Dakota
1749  Justin Johnson            =  -0.15      293  |   -1.03 2672 |   +0.89  721 |  -10.53 2548 |  LIU
1750  Donavin Young             =  -0.15       93  |   -0.01 1712 |   -0.14 1808 |   +3.14 1302 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Junjie Wang               =  -0.15      284  |   -1.02 2659 |   +0.87  734 |   -1.35 1700 |  Massachusetts
1752  Jeremiah Jenkins          =  -0.15      342  |   -0.16 1866 |   +0.01 1648 |   -1.68 1728 |  Brown
1753  Mitchell Taylor           =  -0.15      233  |   -1.02 2656 |   +0.86  735 |   -4.81 2033 |  South Carolina St.
1754  Kota Suttle Jr.           =  -0.15      118  |   -0.14 1829 |   -0.01 1675 |   -2.30 1794 |  UNLV
1755  Trashaun Combs-Pierce     =  -0.16      109  |   -0.80 2456 |   +0.64  939 |   -4.06 1976 |  Louisiana Tech
1756  Ty'Reek Coleman           =  -0.16      169  |   +0.08 1617 |   -0.23 1894 |  +10.37  705 |  Iowa
1757  Amaree Abram              =  -0.16      311  |   -1.11 2727 |   +0.96  666 |   -3.22 1888 |  Drexel
1758  Jed Miller                =  -0.16      226  |   +0.22 1460 |   -0.38 2064 |   -4.30 2000 |  Montana St.
1759  Keyshawn Mitchell         =  -0.16      336  |   -0.15 1849 |   -0.01 1673 |   -2.51 1815 |  Iona
1760  Anthony Ruffolo           =  -0.16      384  |   +0.22 1464 |   -0.38 2061 |   -1.01 1667 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Jaden Johnson             =  -0.17      256  |   +1.32  517 |   -1.49 2983 |   -2.56 1823 |  La Salle
1762  Jefferson McLamb          =  -0.17      218  |   -0.04 1735 |   -0.13 1798 |   -3.71 1939 |  Charleston So.
1763  James O'Donnell           =  -0.17      179  |   -0.51 2192 |   +0.33 1276 |   -3.56 1923 |  Portland
1764  Cameron Ward              =  -0.17      207  |   +0.34 1335 |   -0.51 2213 |   +8.68  826 |  Michigan St.
1765  Tyler Wagner              =  -0.18      195  |   -0.37 2061 |   +0.19 1422 |   -2.84 1848 |  North Dakota
1766  Will Lovings-Watts        =  -0.18      290  |   +0.81  877 |   -0.99 2653 |   -9.87 2500 |  Chicago St.
1767  Julius Halaifonua         =  -0.18      265  |   +0.68 1004 |   -0.86 2541 |   +9.50  757 |  Oklahoma St.
1768  Declan Wucherpfennig      =  -0.18      288  |   -1.48 2936 |   +1.30  432 |   +3.44 1280 |  Fairfield
1769  Justin Moore              =  -0.18      321  |   -0.30 2008 |   +0.12 1506 |   -6.77 2212 |  Hofstra
1770  Josiah Lawson             =  -0.18      224  |   -0.39 2083 |   +0.21 1404 |   +0.73 1509 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  RJ Greer                  =  -0.18      140  |   +0.71  964 |   -0.90 2573 |   -3.72 1942 |  UNC Greensboro
1772  Jaylen Colon              =  -0.18      326  |   +0.31 1362 |   -0.49 2199 |   -0.47 1615 |  App State
1773  Kelvin Amoako             =  -0.18      246  |   -0.12 1812 |   -0.06 1727 |   -5.73 2130 |  Youngstown St.
1774  Bol Dengdit               =  -0.18      230  |   -0.60 2279 |   +0.41 1174 |   +2.78 1336 |  Hawaii
1775  Jalen Lyn                 =  -0.18      256  |   +1.00  721 |   -1.18 2799 |   -4.31 2002 |  Little Rock
1776  Marcus Jackson            =  -0.19      154  |   -0.55 2233 |   +0.36 1236 |  -10.15 2522 |  Mercyhurst
1777  Julian Adigun             =  -0.19       92  |   -0.18 1884 |   -0.01 1667 |  -10.47 2543 |  Harvard
1778  Luke Susko                =  -0.19      205  |   -0.26 1956 |   +0.07 1576 |   +4.37 1195 |  Southern Ill.
1779  Brenden Moss              =  -0.19      131  |   -0.42 2102 |   +0.23 1397 |   -1.59 1720 |  Kent St.
1780  Youssouf Traore           =  -0.19      167  |   +0.96  758 |   -1.15 2777 |   +4.78 1145 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Sentinel Moore            =  -0.19      234  |   -0.51 2199 |   +0.32 1290 |   -3.76 1947 |  Campbell
1782  Jovan Jester Jr.          =  -0.19      251  |   -0.09 1794 |   -0.10 1758 |   +1.23 1456 |  UC Irvine
1783  Victor Yimga Moukouri     =  -0.19      138  |   +0.17 1517 |   -0.36 2042 |   -4.58 2019 |  Abilene Christian
1784  David Thomas              =  -0.20      414  |   +0.74  940 |   -0.94 2613 |   +0.18 1564 |  Georgia St.
1785  Eli Wilborn               =  -0.20      182  |   -1.61 3005 |   +1.42  369 |   -4.64 2023 |  Merrimack
1786  KC Ibekwe                 =  -0.20      172  |   -0.88 2533 |   +0.68  897 |   -2.57 1824 |  Portland St.
1787  MJ Thomas                 =  -0.20      153  |   +0.03 1665 |   -0.23 1890 |   -2.23 1782 |  UNLV
1788  Brandon Ivery             =  -0.20      113  |   -0.70 2374 |   +0.49 1101 |   -1.71 1734 |  N.C. A&T
1789  Tey Barbour               =  -0.20      265  |   +0.14 1552 |   -0.34 2013 |   -7.75 2308 |  Harvard
1790  Leroy Kelly IV            =  -0.20      273  |   -1.26 2819 |   +1.05  580 |   -2.80 1846 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Terron Garrett            =  -0.21      267  |   +0.24 1442 |   -0.45 2146 |   +3.65 1264 |  Valparaiso
1792  Phat Phat Brooks          =  -0.21      321  |   +0.52 1160 |   -0.72 2415 |   -7.04 2239 |  Central Mich.
1793  EJ Walker                 =  -0.21      210  |   +0.60 1068 |   -0.81 2497 |   +1.69 1423 |  Western Ky.
1794  Josh Jones                =  -0.21      224  |   -0.59 2271 |   +0.38 1211 |   -0.86 1650 |  North Dakota
1795  Amire Robinson            =  -0.21      104  |   +0.02 1684 |   -0.23 1891 |   -7.19 2251 |  Oral Roberts
1796  Jalen Langsy              =  -0.22      340  |   +0.46 1213 |   -0.67 2375 |   -1.40 1706 |  South Alabama
1797  Sash Gavalyugov           =  -0.22      228  |   +0.46 1221 |   -0.67 2374 |   +4.28 1202 |  Santa Clara
1798  Nikola Janicic            =  -0.22      190  |   -0.96 2613 |   +0.75  836 |   +0.65 1515 |  UT Martin
1799  Erwann Bussing            =  -0.22      157  |   -0.61 2293 |   +0.40 1196 |   -5.36 2085 |  UAlbany
1800  Kyle Waltz                =  -0.22      190  |   +0.32 1347 |   -0.55 2252 |   +1.58 1431 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Freddie Dilione V         =  -0.22      228  |   -2.02 3130 |   +1.80  183 |   +7.69  906 |  Georgia
1802  Tyler Lundblade           =  -0.22      218  |   -0.89 2535 |   +0.66  918 |   +6.24 1010 |  Tennessee
1803  Nehemiah Lawrence         =  -0.23      106  |   -0.92 2571 |   +0.70  881 |  -12.77 2709 |  Hampton
1804  Colton Watson             =  -0.23       91  |   -0.36 2057 |   +0.14 1491 |   -3.50 1917 |  Lehigh
1805  Louis Hutchinson          =  -0.23      156  |   -0.38 2071 |   +0.15 1476 |  -14.32 2812 |  West Ga.
1806  Sasha Savkov              =  -0.23      329  |   -0.51 2197 |   +0.28 1342 |   +1.63 1429 |  UT Martin
1807  Mikhail Pocknett          =  -0.23      237  |   +0.30 1370 |   -0.54 2245 |  -13.07 2731 |  Gardner-Webb
1808  Carmelo Adkins            =  -0.24      301  |   -0.15 1844 |   -0.09 1747 |   +1.86 1412 |  Rice
1809  Markus Maxwell-Grimes     =  -0.24      117  |   +0.42 1261 |   -0.66 2359 |  -10.67 2561 |  Mercyhurst
1810  Evan Mahaffey             =  -0.24      237  |   -0.60 2281 |   +0.36 1233 |   +5.08 1119 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Marcus Whitlock           =  -0.24      245  |   +0.67 1015 |   -0.91 2586 |   -2.51 1816 |  Middle Tenn.
1812  Amir Lindsey              =  -0.24      284  |   -0.13 1819 |   -0.11 1771 |   +4.91 1134 |  Fordham
1813  Luka Skoric               =  -0.24      142  |   -0.94 2591 |   +0.70  874 |   +6.50  990 |  San Diego St.
1814  JaVaughn Hannah           =  -0.24      333  |   +0.65 1032 |   -0.89 2570 |   +3.43 1282 |  San Jose St.
1815  Mynor Strong              =  -0.24      416  |   -0.33 2037 |   +0.09 1542 |   -1.97 1755 |  Toledo
1816  Ryan Lafferty             =  -0.25      153  |   -0.50 2181 |   +0.25 1369 |   -3.55 1922 |  Idaho
1817  Hayden Johns              =  -0.25      190  |   -0.53 2207 |   +0.27 1345 |   -5.85 2144 |  Vermont
1818  Jordan Ellerbee           =  -0.25      210  |   -0.74 2409 |   +0.49 1105 |   +5.03 1123 |  Butler
1819  Kyrone Alexander          =  -0.25      376  |   -0.25 1944 |   -0.01 1668 |   +1.10 1472 |  Boston U.
1820  Luka Toews                =  -0.26      204  |   -0.72 2391 |   +0.46 1131 |   +4.45 1182 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Chance Puryear            =  -0.26      233  |   +0.20 1481 |   -0.46 2157 |   -4.11 1981 |  Indiana St.
1822  Mayar Wol                 =  -0.26      111  |   -0.95 2603 |   +0.70  882 |   +7.42  929 |  Seton Hall
1823  Karter Knox               =  -0.26      315  |   +0.34 1331 |   -0.60 2311 |   +1.49 1437 |  Louisville
1824  AJ Abrams                 =  -0.26      246  |   -0.63 2309 |   +0.37 1224 |  -21.11 3075 |  Mississippi Val.
1825  Rodrigo Farias            =  -0.26      127  |   -0.28 1978 |   +0.02 1637 |   -6.93 2232 |  West Florida
1826  Felipe Patino             =  -0.26      195  |   -0.91 2558 |   +0.65  927 |   -8.19 2353 |  Stonehill
1827  Tayeshaun Smith           =  -0.26      143  |   -0.53 2210 |   +0.26 1353 |   -8.87 2415 |  Western Caro.
1828  Ricky Liburd              =  -0.26      224  |   -0.10 1798 |   -0.17 1828 |   +2.96 1316 |  Michigan
1829  Emondrek Erkins-Ford      =  -0.26      190  |   -0.16 1869 |   -0.10 1759 |   -0.09 1588 |  Western Ky.
1830  Cameron Hiatt             =  -0.26      231  |   +0.70  978 |   -0.96 2636 |   -4.66 2026 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Jaiden Martin             =  -0.27      195  |   +0.46 1217 |   -0.72 2416 |   +0.45 1537 |  Eastern Mich.
1832  Greg Jones                =  -0.27      239  |   +0.39 1291 |   -0.65 2353 |   -2.74 1844 |  American
1833  Tan Yildizoglu            =  -0.27      278  |   -0.50 2182 |   +0.23 1396 |   +4.19 1210 |  Siena
1834  Stevie Elam               =  -0.27      245  |   +0.23 1452 |   -0.50 2202 |   +1.27 1453 |  Miami (OH)
1835  Quante Berry              =  -0.27      279  |   +0.57 1099 |   -0.84 2516 |   +4.76 1149 |  Lamar University
1836  Sammie Yeanay             =  -0.28      223  |   -0.53 2217 |   +0.25 1363 |   +6.20 1014 |  California
1837  Chase Cormier             =  -0.28      221  |   -0.65 2326 |   +0.37 1225 |   -5.98 2154 |  The Citadel
1838  Amar Hot                  =  -0.28      102  |   +0.47 1199 |   -0.75 2439 |  -11.47 2626 |  East Texas A&M
1839  Shareef Jackson           =  -0.28      254  |   -0.55 2232 |   +0.26 1357 |   -3.08 1877 |  Lafayette
1840  Colin Hardrick            =  -0.29      189  |   +0.57 1097 |   -0.85 2531 |   -0.39 1606 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Daniel Rouzan             =  -0.29      137  |   +0.69  983 |   -0.98 2647 |  -14.13 2800 |  Bethune-Cookman
1842  MJ Williams               =  -0.29      335  |   +1.12  630 |   -1.41 2950 |   -2.59 1828 |  Longwood
1843  Jaylen Washington         =  -0.29      274  |   -0.86 2511 |   +0.57 1006 |   +3.66 1262 |  Western Mich.
1844  Jacoby Hill               =  -0.29      248  |   -0.74 2415 |   +0.45 1143 |   +3.72 1258 |  Kennesaw St.
1845  Josh Ward                 =  -0.29      309  |   +0.32 1348 |   -0.61 2319 |   -1.48 1711 |  Cal St. Fullerton
1846  Noah Mendy                =  -0.30      250  |   +0.23 1451 |   -0.53 2228 |   -0.11 1589 |  FIU
1847  Jordan Marsh              =  -0.30      180  |   -0.16 1868 |   -0.14 1804 |   -0.71 1638 |  Temple
1848  Jay Tyler                 =  -0.30      224  |   -0.41 2096 |   +0.11 1518 |   +0.54 1522 |  Louisiana Tech
1849  Mikey Williams            =  -0.30      138  |   -1.72 3046 |   +1.41  371 |   -8.89 2418 |  Sacramento St.
1850  Pape N'Diaye              =  -0.31      123  |   -1.01 2649 |   +0.70  876 |   -4.55 2017 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Akir Souare               =  -0.31      145  |   -0.46 2149 |   +0.15 1474 |   +6.41  995 |  Pittsburgh
1852  Larry Johnson             =  -0.31      267  |   +0.79  892 |   -1.10 2744 |   +3.99 1232 |  McNeese
1853  Kenyata Carbon            =  -0.31      169  |   +0.23 1449 |   -0.54 2248 |   -4.81 2034 |  Morehead St.
1854  Alexander Leeth           =  -0.31      140  |   -0.87 2526 |   +0.56 1017 |   -1.38 1705 |  Rice
1855  Kedrick Curtis            =  -0.31      339  |   +1.43  459 |   -1.74 3079 |   -3.44 1910 |  Sacred Heart
1856  Jaylen Jones              =  -0.31      184  |   +1.05  676 |   -1.36 2915 |  -12.18 2676 |  Bethune-Cookman
1857  Ruey Ruey                 =  -0.32      273  |   -0.06 1757 |   -0.26 1920 |   -2.89 1854 |  Niagara
1858  Jayshayne Woodard         =  -0.32      137  |   -0.05 1752 |   -0.27 1930 |   -2.46 1810 |  East Carolina
1859  Jackson Paveletzke        =  -0.32      306  |   +0.26 1424 |   -0.58 2291 |   +2.51 1358 |  Ohio
1860  Myles Blackley            =  -0.32      236  |   -0.69 2365 |   +0.36 1234 |   -4.61 2021 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Chris Mubiru              =  -0.33      255  |   +0.89  816 |   -1.22 2822 |   +3.53 1273 |  Houston Christian
1862  Levi Valdo                =  -0.33      168  |   +0.03 1661 |   -0.36 2038 |   -8.67 2391 |  UNI
1863  Jotham Nweke              =  -0.33      127  |   +0.17 1518 |   -0.49 2198 |   +1.50 1436 |  Old Dominion
1864  Gavin Lowe                =  -0.33      360  |   +0.16 1525 |   -0.49 2197 |  -12.40 2688 |  Weber St.
1865  Trevor Polite             =  -0.33      147  |   +1.51  412 |   -1.84 3113 |   -2.20 1780 |  NIU
1866  Aeneas Alexander          =  -0.33      233  |   -0.46 2148 |   +0.13 1499 |   +1.28 1451 |  North Texas
1867  Aliou Maiga               =  -0.33      108  |   -0.05 1753 |   -0.28 1942 |   +4.41 1186 |  Arkansas St.
1868  Ryan Sabol                =  -0.33       89  |   -0.12 1811 |   -0.21 1871 |   +8.51  837 |  Providence
1869  Mathieu Grujicic          =  -0.33      282  |   -0.43 2117 |   +0.09 1539 |   -5.71 2127 |  Radford
1870  Alex Dupre                =  -0.33      131  |   -0.08 1784 |   -0.25 1908 |   +0.18 1566 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Zack Parks                =  -0.33      260  |   -0.28 1986 |   -0.05 1707 |   -2.02 1766 |  North Dakota
1872  Almar Atlason             =  -0.33      249  |   +0.88  830 |   -1.21 2819 |   +1.73 1419 |  Miami (OH)
1873  Isaiah Wilks              =  -0.34      126  |   -1.10 2718 |   +0.76  818 |   -9.43 2465 |  Louisiana
1874  Tyler Behrend             =  -0.34      172  |   +0.31 1367 |   -0.64 2345 |   +4.68 1157 |  Grand Canyon
1875  Jake Davis                =  -0.34      154  |   -1.30 2843 |   +0.96  662 |   -8.79 2407 |  Cal Poly
1876  Cade Kelderman            =  -0.34      390  |   +0.39 1288 |   -0.73 2419 |   -3.05 1873 |  South Dakota
1877  Simeon Wilcher            =  -0.34      177  |   -0.41 2095 |   +0.07 1570 |   +6.35  999 |  Seton Hall
1878  Roger Fabrega Urpina      =  -0.34      333  |   +0.31 1368 |   -0.64 2346 |   +0.89 1487 |  Fresno St.
1879  Tiernan Stynes            =  -0.34      245  |   +0.99  723 |   -1.33 2892 |   -0.91 1657 |  Cal St. Fullerton
1880  Noah Otshudi              =  -0.34      377  |   -0.71 2383 |   +0.37 1222 |   +3.08 1309 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Trey Miller               =  -0.34      228  |   -0.65 2328 |   +0.31 1302 |  -15.92 2885 |  Alabama St.
1882  JoJo Wallace              =  -0.34      200  |   +0.00 1702 |   -0.34 2018 |   -2.12 1776 |  Sacred Heart
1883  Luca Ace-Nasteski         =  -0.34      142  |   -1.15 2755 |   +0.80  781 |   -8.80 2409 |  Harvard
1884  Lucas Lueth               =  -0.34      306  |   +0.29 1386 |   -0.63 2335 |   -0.45 1612 |  Penn
1885  Ethan Simmon              =  -0.35      199  |   -1.68 3034 |   +1.33  410 |   +4.63 1163 |  Stony Brook
1886  Amar Amkou                =  -0.35      211  |   -1.44 2910 |   +1.09  556 |   +0.24 1561 |  North Texas
1887  Michael Eley              =  -0.35      221  |   -1.00 2636 |   +0.65  933 |  -18.14 2976 |  Prairie View
1888  Musa Sagnia               =  -0.35      123  |   -0.55 2237 |   +0.20 1418 |   +6.52  988 |  Virginia Tech
1889  Anthony Robinson          =  -0.35      262  |   +1.07  659 |   -1.43 2962 |   +2.85 1332 |  Pepperdine
1890  BB.WASHINGTON             =  -0.36      148  |   +0.15 1533 |   -0.51 2208 |   -1.14 1680 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Peyton Smith              =  -0.36      234  |   -0.64 2316 |   +0.28 1341 |   -0.17 1595 |  Fairfield
1892  Emanuel Richards          =  -0.36      238  |   -0.46 2152 |   +0.10 1528 |   +1.18 1466 |  Eastern Mich.
1893  Jake West                 =  -0.36      372  |   +0.65 1031 |   -1.02 2677 |   -3.66 1936 |  Northwestern
1894  Osiris Grady              =  -0.36      204  |   -0.96 2606 |   +0.59  981 |   -9.42 2464 |  Sacramento St.
1895  Erik Taylor               =  -0.37      224  |   +0.09 1606 |   -0.46 2154 |   -5.90 2148 |  Presbyterian
1896  Angelo Ciaravino          =  -0.37      347  |   -0.34 2041 |   -0.02 1684 |   -1.61 1724 |  Northwestern
1897  Michelangelo Oberti       =  -0.37      266  |   +0.99  731 |   -1.35 2908 |   +0.03 1577 |  Boston U.
1898  Alex Harper               =  -0.37      167  |   +0.26 1423 |   -0.63 2331 |   -2.46 1812 |  Charleston So.
1899  Kareem Watson             =  -0.37      231  |   -0.39 2081 |   +0.02 1633 |  -14.89 2838 |  Wagner
1900  Justin Houser             =  -0.37      191  |   -0.61 2292 |   +0.24 1377 |   -3.89 1959 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Quinn Gibson              =  -0.37      208  |   +0.87  836 |   -1.24 2836 |   +0.35 1550 |  Cornell
1902  Joe Hurlburt              =  -0.37      247  |   +0.53 1140 |   -0.90 2581 |   -5.75 2133 |  The Citadel
1903  Zaxton King               =  -0.37      154  |   -1.46 2926 |   +1.09  561 |   -0.01 1581 |  Illinois St.
1904  Ty Robinson               =  -0.38      250  |   -0.18 1882 |   -0.20 1859 |   -6.27 2171 |  Central Ark.
1905  Mathis Courbon            =  -0.38      121  |   -0.59 2268 |   +0.21 1402 |  +10.25  713 |  Murray St.
1906  Brock Felder              =  -0.38      120  |   +1.13  624 |   -1.51 2994 |  -11.58 2632 |  Weber St.
1907  Osmar Garcia-Araujo       =  -0.38      128  |   -0.40 2085 |   +0.02 1639 |   -1.75 1738 |  Liberty
1908  Felipe Minzer             =  -0.38      283  |   -1.29 2840 |   +0.91  705 |   -7.23 2256 |  Austin Peay
1909  CJ Happy                  =  -0.38      122  |   -0.62 2301 |   +0.24 1379 |   -1.70 1730 |  Princeton
1910  Samuel Mbingazo           =  -0.38      132  |   -0.16 1863 |   -0.22 1881 |  -12.77 2711 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Jaden Alexander           =  -0.38      295  |   +0.20 1485 |   -0.58 2292 |   +1.06 1476 |  CSU Bakersfield
1912  AJ Casey                  =  -0.39      127  |   -0.45 2137 |   +0.06 1578 |   +0.36 1548 |  Evansville
1913  Tim Hall Jr.              =  -0.39      114  |   -0.91 2555 |   +0.52 1061 |   -9.42 2463 |  West Florida
1914  Nick Jefferson            =  -0.39      285  |   +0.04 1652 |   -0.43 2128 |   -7.21 2252 |  Hofstra
1915  Gus Yalden                =  -0.39      128  |   +0.13 1558 |   -0.52 2218 |   -2.20 1779 |  Vermont
1916  Cam'Ron Fletcher          =  -0.39      244  |   -0.80 2457 |   +0.41 1181 |   +9.02  798 |  High Point
1917  Carl Daughtery Jr.        =  -0.39      222  |   -0.26 1962 |   -0.13 1791 |   -0.65 1632 |  Kansas City
1918  Collin O'Connor           =  -0.40      123  |   -0.19 1892 |   -0.21 1864 |   +1.70 1422 |  Stony Brook
1919  Binael Basil              =  -0.40      147  |   -0.95 2600 |   +0.56 1021 |   -8.68 2396 |  A&M-Corpus Christi
1920  Andrew Urosevic           =  -0.40       91  |   -0.39 2078 |   -0.01 1664 |   -4.91 2051 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  TJ Robinson               =  -0.40      242  |   -0.06 1764 |   -0.33 2003 |   -2.86 1849 |  Longwood
1922  Cbo Newton                =  -0.40      104  |   -0.36 2055 |   -0.04 1696 |   -7.25 2260 |  Tennessee Tech
1923  Brandon Hall              =  -0.40       99  |   +0.18 1503 |   -0.58 2287 |   +2.54 1356 |  Duquesne
1924  Andrew Ball               =  -0.40      179  |   +0.16 1529 |   -0.56 2276 |   +0.30 1554 |  Richmond
1925  Parker Seithel            =  -0.41      117  |   -0.43 2118 |   +0.02 1634 |   -7.54 2287 |  Lindenwood
1926  Jah Hatchett              =  -0.41      302  |   -0.60 2273 |   +0.19 1432 |   +0.14 1568 |  Fairfield
1927  Myles Mayfield            =  -0.41      329  |   +0.00 1705 |   -0.41 2101 |   -6.93 2233 |  UNC Asheville
1928  Joshua Osayanrhion        =  -0.41      142  |   -0.49 2170 |   +0.08 1563 |   -7.37 2273 |  Queens (NC)
1929  Jack Karasinski           =  -0.41      265  |   +0.28 1393 |   -0.70 2388 |   -2.43 1808 |  Northwestern
1930  Noah Pagotto              =  -0.41      351  |   -0.53 2216 |   +0.12 1509 |   -4.66 2024 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Terrell Wright            =  -0.41      172  |   -0.60 2286 |   +0.19 1431 |   -6.30 2173 |  UTRGV
1932  Kylan Howze               =  -0.42      215  |   -0.79 2451 |   +0.38 1218 |   +1.56 1434 |  Old Dominion
1933  Jaden Winston             =  -0.42      200  |   -0.45 2142 |   +0.04 1618 |   +3.56 1271 |  Pacific
1934  Jackson Kiss              =  -0.42      187  |   -0.91 2560 |   +0.49 1098 |   -2.32 1797 |  UNLV
1935  Trey Patterson            =  -0.42      236  |   -0.04 1740 |   -0.38 2059 |   -6.92 2230 |  Saint Peter's
1936  Jeremiah Evans            =  -0.42      108  |   -0.99 2630 |   +0.57 1007 |   -9.48 2468 |  Louisiana
1937  Danny Delgardo III        =  -0.42      291  |   -0.51 2194 |   +0.08 1552 |   -1.12 1678 |  N.C. A&T
1938  Chiante Tramble           =  -0.42      128  |   +0.73  946 |   -1.16 2782 |   -8.35 2362 |  Northern Colo.
1939  Cheick Sylla              =  -0.43      108  |   -0.33 2031 |   -0.10 1757 |   -3.34 1900 |  Massachusetts
1940  Aiden Derkack             =  -0.43      346  |   -0.55 2231 |   +0.12 1512 |   +3.07 1310 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Jacob Beccles             =  -0.43      210  |   -0.52 2204 |   +0.09 1551 |   +2.11 1387 |  Cornell
1942  Ethan Kizer               =  -0.44      105  |   -0.08 1785 |   -0.36 2032 |   -2.42 1807 |  South Dakota
1943  Ousseynou Sambe           =  -0.44      149  |   -0.62 2298 |   +0.18 1441 |   -2.54 1820 |  UT Martin
1944  Nikas Stuknys             =  -0.44      186  |   +0.34 1330 |   -0.78 2471 |   -1.70 1729 |  UT Martin
1945  Hassan Washington         =  -0.44      175  |   -0.50 2190 |   +0.06 1579 |   -6.56 2193 |  Grambling
1946  Cutter Sisk               =  -0.44      158  |   +0.65 1039 |   -1.09 2731 |   -7.58 2291 |  Wofford
1947  Trent Sisley              =  -0.44      106  |   +0.20 1482 |   -0.64 2344 |  +10.21  716 |  Indiana
1948  Aleksander Pachucki       =  -0.44      398  |   +0.01 1693 |   -0.46 2156 |  -10.77 2571 |  Bucknell
1949  Evan Haywood              =  -0.45      337  |   +0.59 1077 |   -1.04 2691 |   +2.39 1366 |  Pepperdine
1950  Spence Wewe               =  -0.45      138  |   -0.22 1921 |   -0.22 1882 |  -10.26 2533 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Jordan Stiemke            =  -0.45      342  |   +0.10 1590 |   -0.55 2257 |   -4.66 2025 |  Jacksonville St.
1952  Ahmad Henderson II        =  -0.45      217  |   -1.57 2975 |   +1.12  535 |   +3.32 1292 |  UIC
1953  Cameron Williams          =  -0.45      141  |   +0.47 1203 |   -0.92 2594 |   -2.99 1865 |  Kent St.
1954  Isak Homelius             =  -0.45      186  |   +0.65 1036 |   -1.10 2743 |  -10.14 2520 |  Eastern Wash.
1955  Samuel Dada               =  -0.46      156  |   +0.54 1132 |   -1.00 2656 |   -8.99 2425 |  Western Caro.
1956  Max Alexander             =  -0.46      270  |   +0.69  987 |   -1.15 2779 |   +2.81 1335 |  Houston Christian
1957  Louis Bond                =  -0.46      398  |   +1.08  656 |   -1.54 3008 |   -2.95 1860 |  Northeastern
1958  Preston Vandermyde        =  -0.46      159  |   +0.54 1128 |   -1.00 2667 |  -10.23 2531 |  Utah Tech
1959  CADE.TYSON                =  -0.46      116  |   +0.36 1316 |   -0.82 2499 |   -2.32 1796 |  Minnesota
1960  Julian Greer              =  -0.46       97  |   -0.34 2042 |   -0.12 1783 |  -23.70 3132 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Leif Moeller              =  -0.46      225  |   -0.39 2076 |   -0.08 1736 |   +3.21 1297 |  UTEP
1962  Chandler Jackson          =  -0.46      298  |   +0.82  867 |   -1.28 2863 |  -12.51 2695 |  Milwaukee
1963  Isaiah Walter             =  -0.47      313  |   +0.22 1465 |   -0.68 2379 |   -2.10 1774 |  UMass Lowell
1964  Adante’ Holiman           =  -0.47      274  |   +1.02  695 |   -1.49 2982 |   +1.09 1473 |  Old Dominion
1965  Ogbe Uagboe               =  -0.47      167  |   -0.46 2151 |   -0.00 1660 |   -8.07 2339 |  Cleveland St.
1966  Aaron Clark               =  -0.47      315  |   +0.33 1340 |   -0.80 2490 |   -4.77 2032 |  Little Rock
1967  DJ Hubbard                =  -0.47      315  |   -1.10 2719 |   +0.63  943 |   -2.19 1778 |  Charleston So.
1968  Souleymane Sylla          =  -0.47       92  |   -0.67 2346 |   +0.20 1415 |  -23.47 3127 |  UMES
1969  Roberts Blums             =  -0.47      133  |   +0.69  996 |   -1.16 2784 |   -3.87 1957 |  Penn St.
1970  Trey Beamer               =  -0.47      338  |   -0.41 2093 |   -0.06 1730 |   -1.06 1671 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Turk Brown                =  -0.48      248  |   +0.87  835 |   -1.35 2902 |   -3.00 1868 |  FGCU
1972  Trevor Roe                =  -0.48      379  |   -0.27 1967 |   -0.21 1868 |   -8.65 2388 |  Le Moyne
1973  Taj Walters               =  -0.48      208  |   +1.05  677 |   -1.53 3002 |   -6.46 2187 |  Little Rock
1974  Shey Eberwein             =  -0.49      193  |   -0.15 1840 |   -0.34 2015 |   -7.51 2284 |  UTSA
1975  Elliot Tulip              =  -0.49      108  |   -0.04 1736 |   -0.45 2149 |   -3.07 1874 |  Southern Miss.
1976  Amari McCottry            =  -0.49      309  |   -1.25 2817 |   +0.76  819 |   +5.04 1121 |  Saint Louis
1977  Mason Blazer              =  -0.49      191  |   +0.29 1379 |   -0.78 2472 |   -1.16 1683 |  FIU
1978  Jamar Livingston          =  -0.49      125  |   -1.50 2949 |   +1.00  619 |   -7.41 2276 |  Youngstown St.
1979  Samuel Nosakhare          =  -0.49      246  |   +0.13 1556 |   -0.63 2329 |  -12.48 2691 |  Gardner-Webb
1980  Armonii Benjamin          =  -0.50       95  |   -0.61 2289 |   +0.11 1515 |  -22.72 3113 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Abdoulaye Fall            =  -0.50      186  |   -1.51 2954 |   +1.01  611 |   -7.29 2266 |  UAlbany
1982  Matai Baptiste            =  -0.50      191  |   +0.52 1156 |   -1.02 2680 |   -0.52 1619 |  Boston U.
1983  RChaun King               =  -0.50      179  |   +0.36 1307 |   -0.87 2550 |  -19.98 3040 |  Southern U.
1984  Lincoln Goodwin           =  -0.50      313  |   +1.29  539 |   -1.79 3089 |   +1.92 1407 |  Kansas City
1985  Segun Ezekiel Obe         =  -0.51       98  |   +0.71  968 |   -1.22 2823 |  -20.01 3042 |  Rider
1986  Ryan Williams             =  -0.51      116  |   +0.43 1255 |   -0.94 2612 |   -8.18 2352 |  Northeastern
1987  Michael Montano           =  -0.51      112  |   -0.19 1890 |   -0.32 1991 |  -11.92 2661 |  Southern Miss.
1988  Deng Deng                 =  -0.51      117  |   -0.75 2420 |   +0.24 1384 |   -5.45 2095 |  Utah Valley
1989  Darnez Slater             =  -0.51      130  |   -0.96 2609 |   +0.45 1148 |   -8.32 2359 |  Montana St.
1990  Tate McCubbin             =  -0.51      209  |   +0.89  821 |   -1.40 2942 |   -7.52 2285 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Yaniel Rivera             =  -0.51      239  |   -0.54 2227 |   +0.03 1624 |   -5.43 2092 |  Abilene Christian
1992  Jerimiyah Smith           =  -0.51      120  |   -0.45 2140 |   -0.06 1724 |   -5.68 2125 |  UT Arlington
1993  Alexander Daushvili       =  -0.52      216  |   -0.85 2509 |   +0.34 1271 |   -1.56 1716 |  VMI
1994  Melian Martinez           =  -0.52      111  |   -0.66 2334 |   +0.14 1483 |  -17.29 2949 |  Bethune-Cookman
1995  Jarred Hall               =  -0.52      144  |   +0.46 1209 |   -0.98 2649 |   -3.23 1889 |  Middle Tenn.
1996  Sir Mohammed              =  -0.52       90  |   -0.69 2364 |   +0.17 1457 |   -6.68 2207 |  Penn
1997  T'Johnn Brown             =  -0.52      110  |   -0.33 2038 |   -0.19 1849 |   -7.68 2301 |  UTRGV
1998  Chad Moodie               =  -0.52      231  |   +0.00 1704 |   -0.53 2222 |   -2.08 1773 |  App State
1999  Stephen Williams          =  -0.52      271  |   +0.60 1072 |   -1.13 2758 |   -1.61 1722 |  South Alabama
2000  EESHER.SINGH.SARAI        =  -0.53      175  |   +0.52 1158 |   -1.05 2698 |  -13.54 2760 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Keegan Harvey             =  -0.53      302  |   -1.40 2892 |   +0.87  733 |   -7.55 2289 |  Bryant
2002  Ayden Johnson             =  -0.53      325  |   -0.07 1770 |   -0.46 2165 |   -5.81 2138 |  Merrimack
2003  Gabriel Ferreira          =  -0.53      146  |   -1.35 2869 |   +0.82  761 |  -10.19 2528 |  Radford
2004  Colby Duggan              =  -0.53      243  |   -0.83 2486 |   +0.30 1321 |   +6.25 1008 |  Boston College
2005  Isaiah Langham            =  -0.53      200  |   +0.04 1655 |   -0.57 2283 |   -3.59 1927 |  Brown
2006  Gasper Skorjanc           =  -0.54      247  |   -1.67 3026 |   +1.14  521 |   -8.88 2417 |  East Texas A&M
2007  Duce Paschal              =  -0.54      176  |   -0.98 2624 |   +0.44 1150 |   -4.54 2016 |  Indiana St.
2008  Bryce Ford                =  -0.54      116  |   +0.62 1053 |   -1.16 2789 |   +6.47  992 |  Arizona St.
2009  Josiah Dotzler            =  -0.54      312  |   +0.01 1692 |   -0.55 2263 |   -3.54 1920 |  South Dakota
2010  Amari Jedkins             =  -0.54      120  |   -0.44 2126 |   -0.10 1766 |  -10.43 2541 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Jyi Dawkins               =  -0.54      122  |   -0.20 1897 |   -0.35 2021 |   -7.93 2326 |  Wofford
2012  Terry Coner Jr.           =  -0.55      338  |   -0.20 1902 |   -0.35 2022 |   -4.06 1974 |  California Baptist
2013  McCaden Adams             =  -0.55      335  |   +0.25 1430 |   -0.80 2487 |   -6.93 2231 |  Long Beach St.
2014  Lionel Larvadain          =  -0.55      136  |   -1.35 2867 |   +0.80  782 |  -19.75 3032 |  Southern U.
2015  Hudson Franz              =  -0.55      338  |   -0.79 2453 |   +0.24 1378 |   -6.86 2223 |  Maine
2016  Iliam Fevry               =  -0.55      194  |   +0.19 1487 |   -0.74 2434 |   -3.25 1890 |  South Dakota
2017  TJ Crumble                =  -0.55      148  |   -0.95 2595 |   +0.39 1199 |   +0.28 1556 |  North Texas
2018  Will Feagles              =  -0.55      144  |   +0.29 1392 |   -0.84 2513 |   -3.10 1881 |  William & Mary
2019  Quinn Costello            =  -0.55      248  |   +0.61 1061 |   -1.17 2793 |   +1.37 1445 |  Michigan
2020  Jaylin Craine             =  -0.56      115  |   -0.42 2101 |   -0.14 1807 |  -26.74 3181 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Derek Goodman             =  -0.56      297  |   +0.81  876 |   -1.37 2920 |   -9.89 2504 |  Mercer
2022  Dennis Johnson III        =  -0.56      263  |   +0.80  889 |   -1.36 2912 |   -3.87 1956 |  Portland St.
2023  Sawyer Dotson             =  -0.56      163  |   -0.30 2011 |   -0.26 1917 |  -11.05 2600 |  Lipscomb
2024  Seth Joba                 =  -0.56      222  |   +0.81  880 |   -1.37 2916 |   -3.92 1961 |  Idaho
2025  Connor Dow                =  -0.56      182  |   +0.02 1679 |   -0.58 2293 |   -6.63 2203 |  Oral Roberts
2026  Aaron Womack III          =  -0.56      246  |   -0.21 1912 |   -0.36 2026 |  -12.49 2693 |  Milwaukee
2027  Ilja Kurucs               =  -0.56       94  |   -0.03 1732 |   -0.53 2233 |   -3.07 1876 |  Georgia Tech
2028  Trey Lewis                =  -0.57      273  |   +0.15 1536 |   -0.72 2410 |   -7.15 2249 |  Ball St.
2029  Carson Johnson            =  -0.57      418  |   -0.28 1977 |   -0.29 1955 |   -5.59 2108 |  Denver
2030  Bryce Cofield             =  -0.57      247  |   -1.01 2650 |   +0.44 1153 |   +0.37 1546 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Aidan Able                =  -0.57      344  |   -1.39 2890 |   +0.82  763 |   -8.86 2411 |  UMBC
2032  Dean Hogans               =  -0.57      138  |   -0.29 1997 |   -0.28 1945 |   -3.54 1919 |  American
2033  Mier Panoam               =  -0.57      328  |   +0.69  994 |   -1.26 2851 |   -4.26 1998 |  UT Arlington
2034  Neil Summers              =  -0.57       95  |   +0.59 1078 |   -1.17 2791 |   +4.83 1141 |  Wyoming
2035  Trevor Manhertz           =  -0.57      141  |   +0.60 1076 |   -1.17 2794 |  +10.08  731 |  Indiana
2036  Nehemiah Reedus           =  -0.57      107  |   -1.04 2675 |   +0.46 1135 |   -9.71 2483 |  Delaware St.
2037  Fredy-Salam Sylla         =  -0.57      210  |   -0.67 2345 |   +0.10 1536 |   -8.34 2360 |  Southern Ind.
2038  Amir Danforth             =  -0.57       90  |   +0.94  770 |   -1.52 2996 |   -9.71 2484 |  North Dakota St.
2039  Matt Mbole                =  -0.58       99  |   -1.22 2794 |   +0.64  941 |   -2.02 1764 |  UAB
2040  Jordan Pickett            =  -0.58      293  |   -0.75 2418 |   +0.17 1454 |   -6.15 2161 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Tyler McKinley            =  -0.58      146  |   -0.49 2167 |   -0.09 1749 |   +2.56 1351 |  Charlotte
2042  Noah Williams             =  -0.58      176  |   -1.57 2976 |   +0.99  629 |   -6.12 2160 |  Bradley
2043  Landon Williams           =  -0.58      221  |   +0.45 1230 |   -1.03 2683 |   -5.49 2096 |  Dartmouth
2044  Quincy Wadley             =  -0.58      124  |   +0.85  850 |   -1.43 2960 |   +5.13 1114 |  Oklahoma
2045  TJ Johnson                =  -0.58      296  |   -0.26 1960 |   -0.32 1990 |   -0.97 1663 |  VMI
2046  AJ Rodriguez              =  -0.58      167  |   -1.02 2662 |   +0.44 1155 |  -19.41 3019 |  Wagner
2047  Dwayne Pierce             =  -0.58      321  |   +0.22 1456 |   -0.81 2492 |   -7.48 2280 |  Grambling
2048  Ivan Juric                =  -0.58      327  |   +0.18 1499 |   -0.77 2461 |   +0.68 1511 |  Penn St.
2049  Malik Messina-Moore       =  -0.59      300  |   +0.50 1174 |   -1.09 2728 |   -0.85 1649 |  Illinois St.
2050  Japhet Moupadele          =  -0.59      197  |   -0.73 2398 |   +0.15 1478 |   -7.76 2312 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  LoLo Rudolph              =  -0.59      131  |   -0.20 1904 |   -0.39 2077 |  -10.71 2565 |  Montana
2052  Elijah Perkins            =  -0.59      188  |   -0.76 2429 |   +0.17 1455 |   -6.39 2182 |  Saint Peter's
2053  Eric Chatfield Jr         =  -0.59      178  |   +0.11 1577 |   -0.70 2400 |   -9.17 2437 |  Bryant
2054  Josh Harris               =  -0.60      311  |   +0.26 1422 |   -0.85 2532 |   -1.57 1718 |  Fla. Atlantic
2055  Malik Ferguson            =  -0.60      188  |   -0.72 2390 |   +0.12 1508 |  -19.75 3031 |  Southern U.
2056  Austin Goode              =  -0.60      203  |   -0.58 2258 |   -0.02 1686 |  -10.77 2572 |  Cal Poly
2057  Tate Laczkowski           =  -0.60      257  |   -0.93 2575 |   +0.32 1287 |   -4.52 2013 |  Army West Point
2058  Eli Greenberg             =  -0.60      196  |   -1.07 2696 |   +0.47 1126 |  -10.62 2556 |  Stonehill
2059  Quinton Perkins II        =  -0.60      323  |   -0.16 1858 |   -0.44 2140 |   -9.19 2439 |  Mercer
2060  Bryson Cokley             =  -0.60      267  |   +0.51 1161 |   -1.12 2753 |   -5.54 2102 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Kwame Evans Jr.           =  -0.61      227  |   -1.19 2779 |   +0.59  988 |   +2.46 1362 |  Villanova
2062  Isaiah Carroll            =  -0.61      100  |   -0.74 2405 |   +0.13 1497 |   -5.98 2153 |  Penn
2063  Amani Lyles               =  -0.61      116  |   -1.06 2685 |   +0.45 1141 |   +6.86  971 |  Cincinnati
2064  Jayden Williams           =  -0.61      179  |   -0.21 1914 |   -0.40 2087 |   -3.94 1963 |  Ga. Southern
2065  Holden Pierre-Louis       =  -0.61       93  |   -0.99 2634 |   +0.38 1207 |  -10.34 2538 |  Quinnipiac
2066  Robbie Long III           =  -0.61      194  |   -1.06 2689 |   +0.45 1142 |   -7.84 2320 |  Loyola Maryland
2067  Aiden Disu                =  -0.62      293  |   -0.85 2508 |   +0.24 1388 |   -0.82 1647 |  Iona
2068  Tyler Mason               =  -0.62      299  |   -1.36 2872 |   +0.74  842 |  -14.85 2835 |  N.C. Central
2069  Jadin Collins-Roberts     =  -0.62      274  |   -1.39 2886 |   +0.77  812 |   -2.60 1830 |  Marist
2070  Rashawn Inglemon          =  -0.62      416  |   +1.05  678 |   -1.66 3054 |   -3.49 1916 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Liam Koelsch              =  -0.62      133  |   +0.29 1383 |   -0.91 2588 |   -5.81 2139 |  Northeastern
2072  Samuel Hincapie           =  -0.62      317  |   -0.28 1976 |   -0.34 2016 |   -2.96 1861 |  North Dakota
2073  Bryce Adams               =  -0.62       97  |   -0.36 2058 |   -0.26 1916 |  -12.86 2716 |  South Carolina St.
2074  Bryson Wheatfall          =  -0.62       94  |   -0.73 2394 |   +0.10 1525 |  -12.32 2685 |  A&M-Corpus Christi
2075  Samuel Obenjo             =  -0.62      242  |   -0.83 2488 |   +0.20 1412 |  -11.23 2610 |  Robert Morris
2076  Truman Claytor IV         =  -0.63      450  |   -1.02 2664 |   +0.40 1193 |   -2.60 1832 |  Ga. Southern
2077  Ben Brown                 =  -0.63      158  |   -1.21 2790 |   +0.58  992 |   -0.50 1618 |  Dartmouth
2078  Ante Beljan               =  -0.63      142  |   +0.30 1369 |   -0.93 2608 |   -6.35 2179 |  UNC Greensboro
2079  Clen David Jacob Moore    =  -0.63      177  |   +0.55 1122 |   -1.18 2798 |   -6.68 2208 |  Merrimack
2080  Edouard Benoit            =  -0.63      216  |   +0.35 1323 |   -0.98 2650 |   -1.35 1701 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  A'lahn Sumler             =  -0.64      356  |   -0.25 1949 |   -0.39 2074 |   +7.30  940 |  Pittsburgh
2082  Semetri (TT) Carr         =  -0.64      217  |   +0.11 1579 |   -0.75 2438 |   +3.57 1268 |  California
2083  Dylan Godfrey             =  -0.64      272  |   +0.03 1670 |   -0.67 2371 |   -2.60 1829 |  Binghamton
2084  Marshal Destremau         =  -0.65       97  |   -1.00 2640 |   +0.35 1246 |  -16.46 2915 |  West Ga.
2085  Makhai Valentine          =  -0.65      248  |   -0.43 2119 |   -0.22 1874 |   +8.54  835 |  George Mason
2086  Daemon Ely                =  -0.65      129  |   -0.74 2413 |   +0.10 1537 |   -5.26 2080 |  North Dakota
2087  Jahvin Carter             =  -0.65      344  |   -0.29 1999 |   -0.36 2033 |   -2.97 1863 |  Middle Tenn.
2088  Caleb Smith               =  -0.65      109  |   -0.50 2187 |   -0.15 1814 |   -5.12 2068 |  CSUN
2089  Paul Jones III            =  -0.65      226  |   -0.78 2443 |   +0.12 1505 |   +0.78 1502 |  James Madison
2090  Ryan Curry                =  -0.66      361  |   +0.16 1527 |   -0.82 2498 |   -4.17 1988 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  DJ Dudley                 =  -0.66      249  |   -1.45 2914 |   +0.79  796 |   -8.04 2336 |  New Mexico St.
2092  Tyler Kropp               =  -0.66      200  |   -1.47 2933 |   +0.81  771 |   -5.58 2105 |  Washington St.
2093  Kam Sanders               =  -0.66      377  |   +1.13  629 |   -1.79 3087 |   -1.09 1676 |  Air Force
2094  Trent Middleton Jr.       =  -0.66      169  |   -1.00 2641 |   +0.34 1269 |   -5.68 2122 |  Louisiana
2095  Gavin Headings            =  -0.66      127  |   +0.22 1458 |   -0.88 2562 |  -10.12 2517 |  Cleveland St.
2096  Jason Singleton           =  -0.66      207  |   +0.07 1627 |   -0.73 2425 |   -8.56 2378 |  Harvard
2097  Duran Parish              =  -0.67       92  |   -1.63 3010 |   +0.96  659 |  -22.22 3103 |  Southern U.
2098  Jacob Taylor              =  -0.67      340  |   -1.03 2671 |   +0.37 1232 |   -2.47 1813 |  Charleston So.
2099  Eric Acker                =  -0.67      375  |   -0.55 2234 |   -0.12 1782 |   -6.08 2158 |  Northern Ky.
2100  Chris Uwayo Jr            =  -0.67      127  |   -0.87 2522 |   +0.20 1413 |   -5.68 2121 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Luca Soroa Schaller       =  -0.67      385  |   +0.02 1675 |   -0.69 2386 |  -10.92 2589 |  Bucknell
2102  Kevin Gad                 =  -0.67      107  |   +0.57 1092 |   -1.25 2841 |   +0.45 1539 |  Saint Mary's (CA)
2103  Christian Jones           =  -0.67      170  |   -1.13 2737 |   +0.46 1137 |   -7.53 2286 |  Long Beach St.
2104  Jack Collins              =  -0.68      355  |   -1.27 2826 |   +0.60  976 |  -10.48 2544 |  Monmouth
2105  Brian Amuneke             =  -0.68      321  |   +1.17  606 |   -1.85 3115 |   -0.58 1625 |  Fresno St.
2106  Ayuba Bryant Jr.          =  -0.68      257  |   -0.69 2368 |   +0.01 1642 |   -5.51 2100 |  North Florida
2107  Jaden Jackson             =  -0.68      388  |   +0.45 1231 |   -1.12 2757 |   +1.65 1425 |  Georgia St.
2108  Chase DeGraffenried       =  -0.68      209  |   -0.79 2447 |   +0.11 1520 |  -10.95 2592 |  Southern Utah
2109  Timo George               =  -0.68      240  |   -0.45 2134 |   -0.23 1893 |   -7.22 2253 |  Portland
2110  EJ Ryans                  =  -0.68      322  |   +0.40 1276 |   -1.09 2730 |   +2.58 1350 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Steven Reynolds III       =  -0.69      197  |   -1.09 2706 |   +0.40 1188 |   -5.87 2146 |  California Baptist
2112  Jayson Peterson           =  -0.69      201  |   -1.10 2715 |   +0.41 1178 |   -7.14 2248 |  UTSA
2113  Alex Godley               =  -0.69      214  |   +0.40 1278 |   -1.09 2738 |   -7.11 2244 |  West Florida
2114  Novak Manojlovic          =  -0.69      119  |   -0.62 2304 |   -0.07 1731 |   -9.76 2487 |  Manhattan
2115  KJ Martin Jr.             =  -0.69      235  |   -0.05 1747 |   -0.64 2342 |   +1.71 1421 |  San Jose St.
2116  Dom Aekins                =  -0.69      330  |   -0.30 2004 |   -0.40 2084 |   -6.89 2227 |  Youngstown St.
2117  Alex Egbuonu              =  -0.69      102  |   +0.05 1644 |   -0.74 2430 |   +8.90  809 |  Marquette
2118  Caleb Walker              =  -0.69      377  |   +0.32 1346 |   -1.02 2675 |   -0.98 1664 |  Air Force
2119  JR Jacobs                 =  -0.69      304  |   -0.29 1998 |   -0.40 2092 |   -6.96 2234 |  FDU
2120  Yoda Oke                  =  -0.69      249  |   +1.02  693 |   -1.72 3068 |   -7.31 2268 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Romari Robinson           =  -0.70      111  |   -0.32 2024 |   -0.38 2060 |  -11.54 2628 |  Sacramento St.
2122  Brannon Martinsen         =  -0.70      116  |   -1.51 2953 |   +0.81  769 |   +0.65 1514 |  San Diego
2123  Deshaun Jackson Jr.       =  -0.70      297  |   -1.04 2679 |   +0.35 1252 |   -6.60 2198 |  South Carolina St.
2124  Malek Gomma               =  -0.70      140  |   -0.43 2116 |   -0.27 1933 |   -1.43 1708 |  Utah
2125  Cameron Brown             =  -0.70      139  |   -0.14 1832 |   -0.56 2267 |   -8.47 2368 |  Little Rock
2126  Randall Pettus II         =  -0.70      311  |   -0.17 1879 |   -0.53 2234 |   -6.12 2159 |  Elon
2127  Chris Morgan              =  -0.70      179  |   -0.33 2036 |   -0.37 2050 |   -6.57 2194 |  Purdue Fort Wayne
2128  Kole Hanson               =  -0.70      235  |   -0.88 2532 |   +0.18 1446 |  -10.72 2566 |  Holy Cross
2129  Krystian Lewis            =  -0.70      422  |   -0.16 1860 |   -0.55 2253 |   +0.79 1499 |  Tulane
2130  Evan Ramsey               =  -0.71      195  |   -0.30 2006 |   -0.41 2097 |   -7.56 2290 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Max Garcia-Plata          =  -0.71      110  |   -0.67 2347 |   -0.04 1694 |  -18.57 2996 |  UIW
2132  Isaac Dye                 =  -0.71      231  |   +0.91  800 |   -1.62 3031 |   -5.39 2090 |  Abilene Christian
2133  Markus Pastorcic-Straun   =  -0.71      166  |   -0.00 1709 |   -0.71 2401 |   -3.67 1937 |  IU Indy
2134  Peter Kramer              =  -0.71      116  |   +0.36 1310 |   -1.07 2716 |   -3.20 1887 |  Lehigh
2135  Juan Cranford, Jr.        =  -0.71      175  |   +0.05 1636 |   -0.76 2453 |   -2.66 1835 |  Bowling Green
2136  Sebastian Akins           =  -0.71      232  |   -0.91 2552 |   +0.19 1425 |   -4.47 2010 |  Washington St.
2137  Kaidon Rayfield           =  -0.71      163  |   -1.11 2724 |   +0.39 1201 |  -10.57 2549 |  Northern Colo.
2138  Duane Thompson            =  -0.72      252  |   -0.16 1859 |   -0.56 2268 |   -8.10 2342 |  Bryant
2139  Peyton Heiss              =  -0.72      237  |   -0.66 2333 |   -0.06 1711 |   -2.88 1852 |  IU Indy
2140  Franck Emmou              =  -0.72      246  |   -0.32 2025 |   -0.40 2086 |   -0.93 1659 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Izaiah Day                =  -0.72      148  |   +0.45 1225 |   -1.17 2795 |  -12.19 2678 |  Morehead St.
2142  Xavier Booker             =  -0.72      174  |   +0.04 1654 |   -0.76 2450 |   +4.31 1201 |  UCLA
2143  Tyler Rolison             =  -0.72      364  |   +0.21 1470 |   -0.93 2605 |  -11.72 2643 |  Southeastern La.
2144  Edwin Daniel              =  -0.73       99  |   -1.49 2946 |   +0.77  817 |   -1.63 1725 |  SFA
2145  Noah Treadwell            =  -0.73      260  |   -1.11 2725 |   +0.38 1210 |   -7.84 2319 |  South Carolina St.
2146  Jacob Zhu                 =  -0.73      167  |   +0.27 1409 |   -1.00 2659 |   -9.76 2491 |  Western Caro.
2147  Clayton Jewell            =  -0.73       93  |   -0.43 2123 |   -0.29 1961 |  -13.87 2787 |  Southeast Mo. St.
2148  Ethan Griffin             =  -0.73      112  |   -0.86 2513 |   +0.13 1500 |  -23.99 3136 |  Alcorn
2149  Kase Wynott               =  -0.73      308  |   +0.08 1612 |   -0.81 2496 |   -4.16 1987 |  Idaho
2150  Jaquan Johnson            =  -0.73      203  |   -0.18 1887 |   -0.54 2250 |   +8.10  875 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Zyree Collins             =  -0.73      335  |   -1.01 2643 |   +0.28 1340 |   -7.75 2309 |  Austin Peay
2152  Andrew Alia               =  -0.73      300  |   +0.41 1271 |   -1.14 2765 |   -1.35 1698 |  Drake
2153  Maurice Vassel            =  -0.73      132  |   -1.09 2712 |   +0.36 1238 |  -16.11 2900 |  N.C. Central
2154  Adam Oumiddoch            =  -0.73      114  |   +0.34 1339 |   -1.07 2715 |   +3.26 1295 |  Villanova
2155  Jordan Clark              =  -0.74      275  |   -1.32 2854 |   +0.59  985 |  -10.63 2557 |  Montana
2156  Isaiah Kerr               =  -0.74       95  |   +0.35 1319 |   -1.09 2737 |   -4.18 1990 |  Hawaii
2157  Jeremiah Quigley          =  -0.74      366  |   -0.05 1751 |   -0.69 2382 |   -2.25 1785 |  Binghamton
2158  Christian Green           =  -0.74      199  |   -0.35 2051 |   -0.38 2068 |   -1.67 1727 |  SFA
2159  Jerry Guerrero            =  -0.74      137  |   +0.42 1259 |   -1.17 2792 |  -13.86 2784 |  Canisius
2160  Latief Lorenzano-White    =  -0.74      292  |   -0.12 1810 |   -0.62 2325 |   -5.05 2063 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Ross Candelino            =  -0.74      370  |   +0.30 1375 |   -1.05 2695 |   -0.80 1644 |  Fresno St.
2162  KaiMani Murdock           =  -0.74      133  |   -1.52 2961 |   +0.78  809 |   -8.01 2331 |  Lafayette
2163  Dylan Faulkner            =  -0.74      313  |   +0.39 1285 |   -1.14 2767 |   +0.50 1527 |  Clemson
2164  Adrian Shackleton         =  -0.75      198  |   -0.68 2361 |   -0.06 1722 |   -4.83 2036 |  Tarleton St.
2165  Isaiah Manning            =  -0.75      177  |   -1.03 2669 |   +0.28 1339 |   -9.68 2481 |  Western Caro.
2166  Ray Cuevas                =  -0.75      208  |   -2.17 3165 |   +1.42  366 |   -4.91 2048 |  Brown
2167  Josiah LeGree             =  -0.75      160  |   +0.31 1364 |   -1.06 2710 |   -8.49 2371 |  UTSA
2168  Ryder Bradley             =  -0.76      329  |   +0.48 1192 |   -1.24 2833 |  -15.34 2856 |  Oakland
2169  Filip Radaković           =  -0.76      107  |   -0.66 2335 |   -0.10 1763 |   -2.86 1850 |  Lamar University
2170  ND Okafor                 =  -0.76      152  |   -1.23 2807 |   +0.47 1124 |   +4.20 1209 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Cole McCormick            =  -0.76      212  |   +0.30 1372 |   -1.07 2712 |   -7.98 2330 |  Central Ark.
2172  Jaxon Richardson          =  -0.76      161  |   -0.14 1834 |   -0.62 2326 |   -1.82 1741 |  Alabama
2173  Martin Minarovjech        =  -0.77       93  |   -0.60 2284 |   -0.16 1825 |   -3.75 1945 |  Lamar University
2174  Chancellor Perkins        =  -0.77      107  |   -0.45 2135 |   -0.32 1988 |  -11.20 2606 |  Grambling
2175  Benjamin Thornbrue        =  -0.77      210  |   -0.58 2263 |   -0.19 1850 |   -6.47 2188 |  Bradley
2176  Bukky Oboye               =  -0.77      189  |   +0.63 1052 |   -1.40 2939 |   +7.25  944 |  Auburn
2177  Donovan Rakotonanahary    =  -0.77      212  |   -0.40 2084 |   -0.38 2053 |   -6.91 2228 |  Northern Ky.
2178  Josiah Sabino             =  -0.77      368  |   -0.01 1714 |   -0.76 2454 |   -4.88 2042 |  Manhattan
2179  Michael Parrotta          =  -0.77      131  |   -0.88 2534 |   +0.11 1516 |   -7.02 2238 |  Quinnipiac
2180  Bishop Boswell            =  -0.77      218  |   -0.66 2332 |   -0.11 1776 |   -0.71 1637 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Grant Stubblefield        =  -0.77      275  |   -0.72 2389 |   -0.06 1713 |   -9.31 2454 |  Omaha
2182  Etienne Strothers         =  -0.78      251  |   -0.92 2567 |   +0.15 1480 |   -9.24 2445 |  Hampton
2183  Chase Konieczny           =  -0.78      335  |   +0.80  888 |   -1.58 3022 |   -3.31 1895 |  FGCU
2184  Leopold Levillain         =  -0.78       91  |   -0.79 2449 |   +0.01 1649 |   -8.79 2406 |  New Mexico St.
2185  Kellen Hampton            =  -0.78       93  |   +0.02 1685 |   -0.79 2485 |   -2.36 1802 |  Hawaii
2186  JJ Chaikovsky             =  -0.78      125  |   -0.29 1995 |   -0.49 2189 |   -9.21 2443 |  Long Beach St.
2187  Lance Carr                =  -0.78      251  |   -1.66 3021 |   +0.88  725 |  -15.27 2853 |  ULM
2188  Bo Aldridge               =  -0.78      272  |   +0.08 1616 |   -0.86 2536 |  -10.10 2516 |  East Texas A&M
2189  Camaren Sparrow           =  -0.78      322  |   -1.08 2697 |   +0.30 1319 |  -14.92 2839 |  Coppin St.
2190  Vukasin Todorovic         =  -0.78      104  |   -1.16 2763 |   +0.38 1212 |   -6.87 2224 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Cole Scherer              =  -0.78      243  |   -1.12 2730 |   +0.33 1275 |  -11.71 2642 |  Eastern Wash.
2192  Amare Hereford            =  -0.78      357  |   +0.30 1377 |   -1.08 2720 |  -13.10 2735 |  Milwaukee
2193  Isaiah Buckley            =  -0.79      121  |   -0.93 2582 |   +0.15 1479 |  -15.53 2866 |  N.C. Central
2194  Brandon Stores Jr.        =  -0.79      286  |   -1.32 2853 |   +0.53 1048 |  -11.57 2630 |  NJIT
2195  David Bolden              =  -0.79      453  |   -1.34 2862 |   +0.55 1031 |  -10.85 2580 |  NJIT
2196  LJ Wells                  =  -0.79       97  |   -0.08 1783 |   -0.71 2405 |   -2.34 1798 |  Louisville
2197  Hassan Koureissi          =  -0.79      188  |   -1.70 3042 |   +0.91  706 |   +0.61 1516 |  Fordham
2198  Dani Pounds               =  -0.79      171  |   -1.51 2951 |   +0.71  862 |   -9.27 2447 |  Louisiana
2199  Dre Kindell               =  -0.80      365  |   +0.51 1169 |   -1.30 2873 |   -0.75 1639 |  Drake
2200  Thomas Batties II         =  -0.80      289  |   -1.68 3029 |   +0.88  724 |   -9.27 2448 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Vasileious Pourlidas      =  -0.80      196  |   +0.85  848 |   -1.65 3048 |   -2.94 1859 |  N.C. A&T
2202  Mark Brown                =  -0.80      293  |   +0.21 1472 |   -1.01 2670 |   -7.91 2323 |  Utah Tech
2203  Isaiah Sullivan           =  -0.80      284  |   +0.16 1531 |   -0.96 2631 |   -3.92 1960 |  Delaware St.
2204  Mike Williams III         =  -0.80      100  |   -0.94 2588 |   +0.14 1490 |   -0.42 1609 |  Tulsa
2205  George Natsvlishvili      =  -0.80      221  |   +0.28 1402 |   -1.08 2722 |   -9.51 2471 |  Winthrop
2206  Davion Cunningham         =  -0.81      119  |   +0.11 1583 |   -0.91 2590 |  -10.64 2558 |  Morehead St.
2207  Lureon Walker             =  -0.81      102  |   -0.99 2631 |   +0.18 1440 |  -13.73 2775 |  Monmouth
2208  Aaron Gutman              =  -0.81      265  |   -0.68 2354 |   -0.13 1794 |   -2.83 1847 |  Evansville
2209  Anderson Diaz             =  -0.82      172  |   -0.50 2185 |   -0.32 1986 |   -2.60 1831 |  Alabama
2210  Bryson Bahl               =  -0.82       92  |   -0.17 1872 |   -0.65 2351 |   -5.37 2087 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Mateen Rafiq              =  -0.82      219  |   -0.23 1933 |   -0.59 2306 |   -0.63 1630 |  Cornell
2212  De'Vion Lavergne          =  -0.82      257  |   -1.16 2764 |   +0.34 1267 |   -7.62 2296 |  Louisiana
2213  Kilian Brockhoff          =  -0.83      128  |   -0.87 2519 |   +0.04 1612 |   -3.77 1948 |  Eastern Mich.
2214  Shamiere Green            =  -0.83      269  |   -1.38 2884 |   +0.55 1024 |   -6.85 2222 |  Lindenwood
2215  Bennett Basich            =  -0.83      165  |   -1.22 2798 |   +0.39 1202 |   -2.68 1836 |  NIU
2216  Xavier Thomas             =  -0.83      300  |   -1.91 3105 |   +1.08  563 |   -8.67 2392 |  Saint Peter's
2217  Mike Price                =  -0.83      302  |   +0.18 1497 |   -1.01 2671 |  -12.62 2701 |  Chicago St.
2218  Misha Bednostin           =  -0.83      110  |   -0.84 2498 |   +0.01 1651 |   -9.74 2485 |  Lafayette
2219  Mihailo Stijovic          =  -0.83       94  |   -1.39 2888 |   +0.56 1020 |  -19.86 3035 |  Florida A&M
2220  Chace Watley              =  -0.83      314  |   +0.17 1515 |   -1.00 2664 |   -7.33 2272 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Jaden Newell              =  -0.84      116  |   +0.56 1115 |   -1.39 2934 |  -18.11 2975 |  Jacksonville
2222  Justin Burns              =  -0.84      146  |   -0.48 2162 |   -0.36 2034 |   -0.12 1591 |  Drake
2223  Julius Clark              =  -0.84      122  |   -1.29 2835 |   +0.45 1144 |  -12.18 2675 |  North Ala.
2224  Alessandro Perotti        =  -0.84      189  |   -1.14 2745 |   +0.30 1318 |   -8.68 2395 |  USC Upstate
2225  Elijah Hayeems            =  -0.84       92  |   -1.42 2899 |   +0.58  998 |   -8.45 2365 |  Bryant
2226  Kayden Allen              =  -0.84      141  |   +0.34 1333 |   -1.18 2800 |   -1.83 1744 |  Georgia Tech
2227  Nick Coval                =  -0.84      111  |   -1.49 2942 |   +0.65  932 |   +2.55 1355 |  Davidson
2228  KJ Torbert                =  -0.84       97  |   +0.90  806 |   -1.74 3076 |   -6.20 2165 |  Bowling Green
2229  Sherman Weatherspoon IV   =  -0.84      132  |   -1.18 2775 |   +0.34 1272 |   -3.94 1964 |  Utah Valley
2230  CJ Jones                  =  -0.84      372  |   -1.34 2864 |   +0.50 1087 |   +1.29 1450 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Patrick Tivnan Jr.        =  -0.85      147  |   -0.29 1992 |   -0.56 2274 |   -2.69 1838 |  Dartmouth
2232  Deke Thompson             =  -0.85      271  |   -0.57 2254 |   -0.27 1939 |  -10.91 2588 |  Omaha
2233  Tony Duckett              =  -0.85      274  |   -0.07 1775 |   -0.77 2464 |   -4.24 1996 |  UC Riverside
2234  Dalen Davis               =  -0.85      152  |   -1.50 2950 |   +0.65  926 |   -5.54 2103 |  Princeton
2235  Ray Adams                 =  -0.85      118  |   +0.13 1564 |   -0.97 2643 |   +3.84 1250 |  Seattle U
2236  Abdou Toure               =  -0.85      125  |   -0.21 1910 |   -0.64 2341 |   +8.48  840 |  Arkansas
2237  Rickey Bradley            =  -0.85      281  |   -0.80 2458 |   -0.05 1708 |   -1.73 1735 |  VMI
2238  Bobby Crawford Jr         =  -0.85      181  |   -0.38 2074 |   -0.47 2173 |   -6.61 2200 |  UTRGV
2239  Jaylen Robinson           =  -0.86      266  |   +0.18 1504 |   -1.03 2686 |   -3.61 1931 |  Sacred Heart
2240  Vuk Boskovic              =  -0.86      249  |   -1.96 3115 |   +1.10  551 |  -15.25 2850 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Eli Rice                  =  -0.86       94  |   -0.50 2189 |   -0.36 2037 |  -11.83 2653 |  Middle Tenn.
2242  Kelvin Odih               =  -0.86      169  |   -0.53 2215 |   -0.33 2002 |   -0.36 1604 |  Fordham
2243  Gabe Cupps                =  -0.86      252  |   -0.46 2147 |   -0.41 2100 |   +2.06 1392 |  UIC
2244  Mikhail Dulkay            =  -0.87      177  |   -1.36 2877 |   +0.49 1097 |   -9.35 2457 |  Louisiana
2245  Jalen Haynes              =  -0.87      152  |   -0.25 1953 |   -0.62 2321 |   -0.11 1590 |  Dayton
2246  Lucas Hobin               =  -0.87      333  |   +0.35 1324 |   -1.22 2826 |   -1.05 1670 |  Air Force
2247  Drew Harris               =  -0.87      286  |   -0.94 2590 |   +0.07 1573 |   -2.26 1788 |  Howard
2248  Filip Brankovic           =  -0.87      132  |   -1.16 2761 |   +0.29 1329 |   +4.56 1173 |  High Point
2249  Jack Whitbourn            =  -0.87      216  |   +0.10 1585 |   -0.98 2646 |   +1.42 1441 |  Fordham
2250  Deuce Jones               =  -0.87      322  |   +0.02 1674 |   -0.90 2576 |   -2.44 1809 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Oswin Erhunmwunse         =  -0.87      150  |   -0.62 2297 |   -0.26 1914 |   +3.35 1289 |  Creighton
2252  Afan Trnka                =  -0.88      230  |   -1.23 2808 |   +0.36 1242 |   -9.05 2428 |  Southern Ind.
2253  Kole Grandison            =  -0.88       91  |   -0.21 1919 |   -0.66 2365 |   +5.60 1070 |  Texas St.
2254  Christopher Parker        =  -0.88      187  |   -2.29 3185 |   +1.41  372 |   -8.94 2423 |  South Carolina St.
2255  Ian Imegwu                =  -0.88      110  |   -0.41 2099 |   -0.46 2167 |   -3.58 1925 |  Cornell
2256  Kevin de Kovachich        =  -0.88      116  |   -0.68 2362 |   -0.19 1853 |   -6.48 2189 |  Middle Tenn.
2257  Jose Roberto Tanchyn      =  -0.88      201  |   -1.41 2894 |   +0.53 1055 |   +0.60 1517 |  San Diego
2258  Sami Pissis               =  -0.88      258  |   +0.03 1672 |   -0.91 2587 |   -6.41 2184 |  Alabama A&M
2259  Robert Jennings           =  -0.88      132  |   -1.22 2796 |   +0.33 1279 |   +0.28 1557 |  Maryland
2260  Najimi George             =  -0.89      113  |   -0.50 2188 |   -0.38 2067 |   -7.27 2261 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Jaiden Haynes             =  -0.89      356  |   -0.51 2195 |   -0.38 2062 |   -6.69 2209 |  Youngstown St.
2262  Jake Blackburn            =  -0.89      134  |   -0.36 2053 |   -0.53 2229 |   -4.01 1968 |  Binghamton
2263  Jackson Crawford          =  -0.89      312  |   -0.20 1900 |   -0.69 2387 |   -3.43 1906 |  Charleston So.
2264  Jared Taylor              =  -0.89      173  |   -1.84 3080 |   +0.95  675 |  -12.98 2724 |  Nicholls
2265  Deuce Drake               =  -0.89      123  |   +0.49 1181 |   -1.38 2929 |   -5.66 2117 |  Temple
2266  Regimantas Ciunys         =  -0.89      122  |   -1.48 2940 |   +0.59  984 |  -11.85 2655 |  UMBC
2267  Melakih Cunningham        =  -0.89      232  |   -0.06 1763 |   -0.83 2509 |   -9.62 2475 |  Missouri St.
2268  Malachi Johnson           =  -0.90      284  |   -0.59 2267 |   -0.31 1974 |  -11.97 2663 |  Idaho St.
2269  Eze Wali                  =  -0.90      229  |   -0.01 1711 |   -0.89 2566 |   -6.52 2192 |  West Florida
2270  Brady Shoulders           =  -0.90      343  |   -0.24 1940 |   -0.66 2360 |   -9.96 2511 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Demari Williams           =  -0.90      107  |   +0.13 1562 |   -1.03 2685 |   -8.49 2370 |  UTSA
2272  Braden Housley            =  -0.90      242  |   -0.17 1874 |   -0.73 2426 |   -3.62 1933 |  Utah Valley
2273  Sam Donald                =  -0.90      355  |   +0.65 1035 |   -1.55 3013 |   -8.13 2345 |  Bellarmine
2274  ArDarius Grayson          =  -0.91      294  |   +0.60 1069 |   -1.51 2992 |  -14.03 2795 |  Weber St.
2275  Roi Behar                 =  -0.91      274  |   -1.08 2699 |   +0.17 1451 |   -8.77 2403 |  Bryant
2276  Jack Smiley               =  -0.91      294  |   +0.01 1700 |   -0.92 2592 |   -1.98 1756 |  Belmont
2277  David Jevtic              =  -0.91      290  |   +0.45 1228 |   -1.36 2914 |   -7.61 2294 |  FDU
2278  Matthew Zobrist           =  -0.91      175  |   +0.20 1479 |   -1.11 2750 |   -3.32 1898 |  Belmont
2279  Delang Muon               =  -0.91      235  |   -0.65 2324 |   -0.27 1929 |   +2.47 1361 |  Arkansas St.
2280  Hudson Ward               =  -0.92      236  |   +0.56 1108 |   -1.48 2980 |   -5.31 2083 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Donovan Oday              =  -0.92      306  |   +0.95  764 |   -1.87 3119 |   -5.29 2082 |  Troy
2282  Belal El Shakery          =  -0.92      135  |   +0.14 1545 |   -1.06 2707 |  -19.35 3016 |  Oakland
2283  Darius Carr               =  -0.92      122  |   -0.76 2431 |   -0.16 1821 |  -10.15 2524 |  UTRGV
2284  Logan Woods               =  -0.92      378  |   +0.38 1293 |   -1.30 2869 |   -5.06 2065 |  Niagara
2285  Kyler D'Augustino         =  -0.92      129  |   -0.86 2512 |   -0.06 1729 |   -2.57 1825 |  Ohio
2286  Alessio Calamita          =  -0.92      155  |   -0.95 2598 |   +0.03 1627 |   -6.17 2164 |  Indiana St.
2287  Gabrielius Jokubauskas    =  -0.92      162  |   +0.18 1501 |   -1.10 2742 |   -9.67 2479 |  Northern Ky.
2288  Colin Smith               =  -0.93      185  |   -1.24 2810 |   +0.31 1296 |   -5.63 2115 |  Northwestern
2289  Yohandry Ortiz            =  -0.93      147  |   +0.00 1706 |   -0.93 2602 |  -14.63 2826 |  LSU New Orleans
2290  Nehemiah Turner           =  -0.93      139  |   -0.81 2472 |   -0.12 1777 |  -13.51 2756 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Josh Ojianwuna            =  -0.93      114  |   +0.03 1660 |   -0.96 2634 |   +1.20 1463 |  Ohio St.
2292  Ben Tweedy                =  -0.93      227  |   -0.40 2086 |   -0.53 2237 |   -6.73 2211 |  Manhattan
2293  Isaiah Rogers             =  -0.93      143  |   -0.65 2327 |   -0.28 1944 |   +3.33 1291 |  Stanford
2294  Matheo Coffi              =  -0.93      339  |   -0.81 2466 |   -0.12 1787 |  -10.85 2581 |  NJIT
2295  Stefan Marjanovic         =  -0.93      122  |   -1.14 2748 |   +0.21 1408 |  -13.78 2778 |  Monmouth
2296  Luke Flynn                =  -0.93      173  |   -0.07 1772 |   -0.86 2544 |  -12.27 2683 |  Wofford
2297  Pedro Santos              =  -0.93      244  |   -0.51 2196 |   -0.43 2125 |  -10.52 2547 |  UAlbany
2298  Babacar Sane              =  -0.93      135  |   -0.28 1990 |   -0.65 2349 |   +5.40 1090 |  St. John's (NY)
2299  Curtis Stinson Jr.        =  -0.93      262  |   -1.33 2857 |   +0.39 1200 |  -11.04 2598 |  Cleveland St.
2300  Eli DeLaurier             =  -0.94      168  |   -0.06 1759 |   -0.88 2558 |   -4.83 2037 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Delyle Williams           =  -0.94      195  |   -0.15 1848 |   -0.79 2478 |  -18.42 2989 |  Jackson St.
2302  David Simon               =  -0.94      138  |   -0.63 2315 |   -0.30 1969 |  -16.86 2935 |  West Ga.
2303  Darryl Simmons II         =  -0.95       99  |   -0.50 2184 |   -0.44 2142 |   +0.04 1575 |  Villanova
2304  Neo Avdalas               =  -0.95      100  |   -0.19 1895 |   -0.75 2442 |   +2.31 1370 |  North Carolina
2305  Eli Pippins               =  -0.95      296  |   -0.80 2459 |   -0.15 1815 |  -22.42 3108 |  Mississippi Val.
2306  Cam Cole                  =  -0.95      274  |   -1.70 3043 |   +0.75  833 |   -9.50 2469 |  Navy
2307  Kenneth Francis Jr.       =  -0.95      111  |   +0.33 1341 |   -1.29 2865 |   -5.96 2150 |  Brown
2308  TJ.COPE                   =  -0.95      211  |   -1.03 2670 |   +0.08 1566 |   -6.82 2217 |  Tarleton St.
2309  Caden Diggs               =  -0.96      107  |   +0.27 1407 |   -1.23 2829 |  -10.84 2579 |  Troy
2310  Anthony Parker            =  -0.96      334  |   -1.20 2783 |   +0.24 1381 |   -5.70 2126 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Dwayne Wimbley, Jr.       =  -0.96      333  |   -1.49 2943 |   +0.53 1053 |   -2.35 1801 |  Massachusetts
2312  Augusto Cassia            =  -0.96      203  |   -1.86 3091 |   +0.90  709 |   +1.96 1399 |  UTEP
2313  Vernon Collins Jr.        =  -0.96      127  |   -1.58 2981 |   +0.62  954 |  -12.61 2699 |  UNC Greensboro
2314  Kosy Akametu              =  -0.96      124  |   -0.79 2452 |   -0.17 1834 |   -9.37 2459 |  Iona
2315  Mambourou Mara            =  -0.97      197  |   -0.03 1728 |   -0.94 2617 |   +0.86 1489 |  Houston Christian
2316  EJ Mosley                 =  -0.97      270  |   -0.14 1825 |   -0.83 2508 |   -5.68 2123 |  Purdue Fort Wayne
2317  Jaevian Alston            =  -0.97      108  |   -0.36 2052 |   -0.61 2317 |  -10.68 2563 |  Coastal Carolina
2318  Dylan Sanders             =  -0.97      209  |   -0.05 1754 |   -0.92 2597 |  -14.26 2807 |  Southern Utah
2319  Dionjahe Thomas           =  -0.97      116  |   -0.70 2373 |   -0.28 1941 |  -12.77 2712 |  Northwestern St.
2320  Bencao Vungo              =  -0.97      329  |   -0.90 2549 |   -0.07 1734 |  -17.88 2966 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Mekhi Connor              =  -0.97      203  |   -1.30 2841 |   +0.32 1291 |  -15.96 2886 |  UIW
2322  Jordyn Kee                =  -0.98      114  |   -1.28 2829 |   +0.31 1311 |  -10.90 2586 |  Radford
2323  Ore Odutayo               =  -0.98      287  |   -1.28 2830 |   +0.31 1307 |   -1.95 1753 |  Iona
2324  Carson Vis                =  -0.98      348  |   +0.17 1508 |   -1.15 2780 |   -8.78 2404 |  UNI
2325  Isaac Taveras             =  -0.98      310  |   -1.95 3114 |   +0.97  646 |   -6.34 2178 |  Southern Miss.
2326  Jayden Teat               =  -0.98      265  |   -0.54 2225 |   -0.44 2137 |  -10.70 2564 |  Le Moyne
2327  Jordan Brathwaite         =  -0.98      297  |   -0.86 2518 |   -0.12 1784 |   -8.63 2387 |  Yale
2328  Ty Davis                  =  -0.98      241  |   +0.49 1177 |   -1.47 2979 |   -4.91 2049 |  Samford
2329  Jovani Ruff               =  -0.98      140  |   -1.83 3079 |   +0.84  748 |   -1.17 1685 |  California
2330  Mohamed Diakite           =  -0.98      328  |   +0.46 1223 |   -1.44 2968 |   -9.76 2488 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Donovan Hunter            =  -0.98      193  |   +0.14 1549 |   -1.12 2756 |  -12.92 2721 |  Southern Ind.
2332  AT Manyuon                =  -0.99      195  |   -1.14 2749 |   +0.15 1473 |  -21.37 3083 |  Jackson St.
2333  KJ Garris Jr              =  -0.99      237  |   -0.16 1853 |   -0.83 2510 |  -12.81 2714 |  Robert Morris
2334  Jaylan Ouwinga            =  -0.99      377  |   -0.54 2228 |   -0.45 2143 |   -3.59 1929 |  Toledo
2335  Mason Nicholson           =  -0.99      154  |   -0.27 1969 |   -0.72 2411 |   -6.16 2162 |  Georgia St.
2336  Matthew Hampton           =  -0.99      289  |   -0.42 2110 |   -0.57 2281 |   +1.62 1430 |  Chattanooga
2337  Justin Payne              =  -0.99      107  |   -1.12 2731 |   +0.12 1507 |  -16.50 2916 |  Morehead St.
2338  Kerrington Kiel           =  -1.00      297  |   -0.24 1939 |   -0.75 2445 |   -6.30 2175 |  Troy
2339  Cameron Love              =  -1.00      136  |   +0.09 1605 |   -1.09 2732 |   -2.38 1805 |  Kansas City
2340  Casmir Chavis             =  -1.00      335  |   -1.92 3107 |   +0.92  702 |   -0.48 1616 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Jalik Dunkley             =  -1.00      263  |   -0.69 2370 |   -0.31 1975 |  -10.19 2527 |  Robert Morris
2342  Alec Squires              =  -1.00      171  |   -0.30 2009 |   -0.70 2389 |   +1.12 1468 |  South Dakota St.
2343  John Squire               =  -1.00      290  |   -0.60 2285 |   -0.40 2085 |   -5.12 2066 |  New Hampshire
2344  Ethan Connery             =  -1.01      238  |   +0.49 1179 |   -1.50 2987 |   -8.76 2402 |  William & Mary
2345  Peter Da Cruz             =  -1.01      155  |   -1.10 2721 |   +0.10 1530 |  -13.90 2790 |  Hampton
2346  Colby Garland             =  -1.01      308  |   -0.59 2266 |   -0.42 2115 |   -1.94 1751 |  Georgia Tech
2347  Todd Jones Jr.            =  -1.01      113  |   -0.58 2260 |   -0.43 2130 |   -9.19 2440 |  Louisiana
2348  Rickey Paulding III       =  -1.01      105  |   -0.85 2507 |   -0.16 1822 |  -11.04 2599 |  Drexel
2349  James Graham              =  -1.01      267  |   -0.68 2351 |   -0.34 2008 |   -6.88 2226 |  Alabama A&M
2350  Easton Reagan             =  -1.01      222  |   -1.67 3022 |   +0.65  922 |   -5.23 2077 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Bryan Ndjonga             =  -1.01      273  |   -0.98 2621 |   -0.04 1695 |   +2.49 1359 |  Stony Brook
2352  Nasir Mann                =  -1.02      483  |   +1.29  538 |   -2.30 3197 |   -5.49 2097 |  Queens (NC)
2353  Cam Gillus                =  -1.02      398  |   -1.90 3102 |   +0.88  729 |   -1.48 1710 |  Howard
2354  Da'Mori Lytch             =  -1.02      168  |   -0.31 2015 |   -0.72 2409 |   -4.67 2028 |  App State
2355  Dan Mukuna                =  -1.03      221  |   -0.86 2515 |   -0.17 1831 |   -9.64 2477 |  A&M-Corpus Christi
2356  RJ Taylor                 =  -1.03      275  |   +0.10 1599 |   -1.12 2755 |  -16.91 2937 |  Oakland
2357  Jackson Furman            =  -1.03      272  |   -0.54 2222 |   -0.49 2187 |  -12.34 2687 |  Southeastern La.
2358  Isaiah Kalala             =  -1.03      109  |   -1.43 2908 |   +0.40 1187 |   -9.19 2438 |  Longwood
2359  Tristan Gross             =  -1.03      300  |   -1.22 2802 |   +0.19 1426 |   -7.60 2293 |  Radford
2360  Khalon Hudson             =  -1.03      112  |   -0.62 2299 |   -0.41 2105 |  -12.48 2692 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Bobby Cannon              =  -1.04      191  |   -0.90 2550 |   -0.13 1797 |  -24.56 3146 |  Alcorn
2362  Mason Watkins             =  -1.04      279  |   -1.60 3000 |   +0.56 1009 |   -8.45 2366 |  North Florida
2363  Ismail Habib              =  -1.04      334  |   -0.73 2400 |   -0.31 1972 |  -16.07 2893 |  UIW
2364  David Wilson              =  -1.04      185  |   -1.17 2772 |   +0.13 1498 |   -9.31 2453 |  SIUE
2365  Jacob Furphy              =  -1.05      119  |   -0.39 2082 |   -0.65 2352 |   +0.51 1525 |  Boston College
2366  Karon Boyd                =  -1.05      339  |   -0.63 2314 |   -0.41 2107 |   -8.66 2389 |  Mercer
2367  Junseok Yeo               =  -1.05      226  |   -1.84 3084 |   +0.79  789 |   +6.75  976 |  Seattle U
2368  Narit Chotikavanic        =  -1.05      254  |   -0.27 1970 |   -0.78 2467 |   -0.60 1628 |  SFA
2369  Jayden Cooper             =  -1.05      186  |   -1.85 3087 |   +0.80  786 |   -4.52 2012 |  ETSU
2370  Alex Bruskotter           =  -1.05      161  |   -1.13 2741 |   +0.08 1564 |  -14.16 2803 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Jamese Jordan             =  -1.05      149  |   -0.95 2599 |   -0.10 1767 |  -16.08 2895 |  Norfolk St.
2372  Eric Mejia                =  -1.06      126  |   -0.83 2484 |   -0.23 1888 |   -6.97 2235 |  Fairfield
2373  Niko Abusara              =  -1.06      183  |   +0.09 1604 |   -1.15 2778 |   -7.37 2274 |  Dartmouth
2374  DJ Shine                  =  -1.07      275  |   -0.83 2489 |   -0.24 1899 |   -7.12 2245 |  West Florida
2375  Ian Smikle                =  -1.07      151  |   +0.07 1619 |   -1.14 2769 |  -12.16 2671 |  UNI
2376  Jaden Slaughter           =  -1.07      264  |   -0.31 2016 |   -0.76 2451 |   -5.81 2140 |  Sacred Heart
2377  Chris Komin               =  -1.07      312  |   +0.75  925 |   -1.82 3101 |  -10.76 2569 |  Northern Ariz.
2378  Miles Mitchell            =  -1.07      106  |   -1.87 3095 |   +0.80  784 |  -16.62 2922 |  Norfolk St.
2379  Cooper Kesler             =  -1.07      325  |   -0.41 2097 |   -0.66 2363 |   -5.55 2104 |  Lafayette
2380  Raúl Villar               =  -1.07      267  |   +0.07 1623 |   -1.14 2775 |   -7.22 2254 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Mac Wrecke                =  -1.07       90  |   -2.11 3152 |   +1.03  601 |  -14.49 2820 |  Green Bay
2382  TRE.BLASSINGAME           =  -1.08      214  |   -1.07 2692 |   -0.01 1671 |   -8.48 2369 |  William & Mary
2383  Tyler Mrus                =  -1.08      270  |   -0.16 1856 |   -0.92 2598 |   -6.97 2236 |  The Citadel
2384  Anthony Finkley           =  -1.08      267  |   -0.59 2269 |   -0.49 2184 |   -4.85 2038 |  La Salle
2385  Rich Barron               =  -1.08      151  |   -0.84 2496 |   -0.24 1901 |   -9.37 2460 |  Toledo
2386  Drew Steffe               =  -1.08      300  |   -0.42 2113 |   -0.65 2356 |   -6.60 2199 |  Buffalo
2387  Lenni Kunzewitsch         =  -1.08      201  |   +0.92  790 |   -2.00 3153 |   -3.59 1928 |  South Alabama
2388  Chris Walker              =  -1.08      306  |   -1.05 2680 |   -0.04 1692 |  -15.01 2844 |  Norfolk St.
2389  Ryan Bewley               =  -1.08      195  |   -1.09 2705 |   +0.00 1657 |  -14.79 2833 |  LIU
2390  Robert Davis Jr.          =  -1.09      261  |   +0.10 1593 |   -1.18 2801 |   -8.19 2354 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Thomas Allard             =  -1.09      313  |   +0.48 1187 |   -1.57 3017 |   +1.74 1418 |  Penn St.
2392  Declan Ryan               =  -1.09      134  |   -0.27 1963 |   -0.82 2501 |  -15.27 2852 |  Holy Cross
2393  Tarris Bouie              =  -1.09      100  |   -0.88 2531 |   -0.21 1863 |   -2.01 1763 |  Alabama
2394  Travis Torain             =  -1.09      318  |   +0.31 1356 |   -1.40 2944 |   -7.81 2318 |  FDU
2395  Joseph Hunter             =  -1.09      142  |   +0.04 1657 |   -1.13 2761 |  -21.41 3085 |  Southern U.
2396  MJ Russell                =  -1.09      211  |   -0.62 2295 |   -0.48 2176 |   -2.39 1806 |  SFA
2397  Hunter Carter             =  -1.09      149  |   -0.60 2276 |   -0.49 2196 |  -13.61 2764 |  Nicholls
2398  Jack Riley                =  -1.09      311  |   -0.74 2401 |   -0.36 2031 |  -10.57 2551 |  Western Ill.
2399  Noah Shelby               =  -1.09      278  |   +0.53 1137 |   -1.63 3034 |   -5.18 2074 |  UT Arlington
2400  David Simonovic           =  -1.10      202  |   +0.10 1586 |   -1.20 2813 |   -6.21 2167 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Ronald Jessamy            =  -1.10      150  |   -0.71 2381 |   -0.39 2078 |   +5.87 1047 |  Texas St.
2402  Yuto Yamanouchi-Williams  =  -1.10      165  |   -1.41 2895 |   +0.31 1299 |  -11.85 2656 |  Southern Ind.
2403  Stef van Bussel           =  -1.10      212  |   -0.55 2241 |   -0.55 2255 |   -5.96 2151 |  South Dakota
2404  Josh Townley-Thomas       =  -1.10      185  |   -0.53 2212 |   -0.57 2285 |   -6.78 2213 |  South Dakota
2405  Jae'Coby Osborne          =  -1.10      299  |   -0.89 2540 |   -0.21 1869 |   -7.89 2321 |  New Mexico St.
2406  Mathok Majok              =  -1.10      128  |   -0.50 2180 |   -0.61 2316 |   -9.22 2444 |  Charleston So.
2407  Eddrin Bronson            =  -1.11      198  |   -0.75 2422 |   -0.36 2030 |   -5.83 2143 |  The Citadel
2408  Farouk Muntari            =  -1.11       94  |   -2.10 3151 |   +1.00  624 |   -8.68 2394 |  Delaware St.
2409  Phoenix Gill              =  -1.11      214  |   -1.45 2920 |   +0.34 1256 |   -5.03 2060 |  Northwestern
2410  Jaelon Germany            =  -1.11      312  |   -1.09 2714 |   -0.02 1679 |  -10.89 2584 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Vince Dawson III          =  -1.11      281  |   +0.32 1350 |   -1.43 2964 |  -10.22 2530 |  Morehead St.
2412  Charles Barnes            =  -1.12      196  |   -0.53 2214 |   -0.58 2296 |  -10.52 2546 |  UNC Greensboro
2413  Seifeldin Hendawy         =  -1.12      336  |   -0.06 1761 |   -1.06 2705 |  -10.61 2555 |  Winthrop
2414  Tyler Thompson            =  -1.12      264  |   -0.87 2525 |   -0.25 1902 |  -11.69 2641 |  Montana
2415  David Fuchs               =  -1.12      195  |   -0.80 2460 |   -0.32 1994 |   -3.29 1893 |  Clemson
2416  Will Davies               =  -1.12      387  |   +1.04  684 |   -2.16 3180 |   -4.89 2045 |  Vermont
2417  Treyvon Maddox            =  -1.12      129  |   -1.26 2820 |   +0.13 1493 |   -1.91 1747 |  UNCW
2418  Gerlouis Tokody           =  -1.13      105  |   -1.34 2863 |   +0.21 1406 |  -26.08 3175 |  UMES
2419  Dennis Evans              =  -1.13      167  |   -1.23 2804 |   +0.10 1529 |   +8.31  850 |  Oregon St.
2420  Adrian Petkovic           =  -1.13      123  |   -1.01 2644 |   -0.13 1788 |   -6.81 2214 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Shadrak Lasu              =  -1.13      170  |   -1.42 2898 |   +0.28 1336 |  -10.34 2539 |  Eastern Ky.
2422  Drew Haffner              =  -1.14      133  |   -0.38 2073 |   -0.76 2449 |   -8.79 2405 |  Abilene Christian
2423  Caleb Zhu                 =  -1.14      135  |   -1.19 2776 |   +0.04 1605 |   -9.28 2450 |  Elon
2424  Tanner Thomas             =  -1.14      288  |   -0.74 2404 |   -0.41 2098 |   -8.86 2412 |  Hofstra
2425  Thomas Zorbas             =  -1.14      121  |   -0.83 2490 |   -0.31 1978 |  -13.10 2734 |  Oral Roberts
2426  Carter Hopoi              =  -1.14      282  |   -1.05 2682 |   -0.09 1748 |   +1.42 1440 |  Valparaiso
2427  Jasiah Cannady            =  -1.15      291  |   -1.59 2995 |   +0.45 1145 |   -3.71 1940 |  UMass Lowell
2428  Brandin Cummings          =  -1.15      142  |   +0.27 1408 |   -1.42 2956 |   -7.25 2259 |  Memphis
2429  Kellen Robinson           =  -1.15      127  |   -1.01 2651 |   -0.14 1800 |  -10.97 2594 |  Lindenwood
2430  Timeo Pons                =  -1.15      201  |   +0.59 1081 |   -1.74 3075 |   -7.93 2325 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Maleek Arington           =  -1.15      178  |   -0.60 2278 |   -0.55 2262 |   +4.53 1174 |  Seattle U
2432  Makhi Myles               =  -1.15      157  |   +0.78  904 |   -1.93 3135 |  -22.99 3115 |  Stetson
2433  Rashaad Williams          =  -1.16      240  |   -0.60 2282 |   -0.55 2265 |   -3.49 1915 |  Ga. Southern
2434  Aleix Sempere             =  -1.16      188  |   -0.49 2168 |   -0.67 2376 |  -16.67 2927 |  West Ga.
2435  Azmar Abdullah            =  -1.16      309  |   -0.57 2251 |   -0.59 2305 |   -1.78 1740 |  Boston U.
2436  Parrish Edmond, Jr.       =  -1.16      188  |   +0.08 1613 |   -1.24 2839 |   -1.59 1721 |  Siena
2437  Caden Harris              =  -1.16      186  |   -0.37 2066 |   -0.79 2481 |  -15.99 2888 |  North Ala.
2438  Kenyon Goodin             =  -1.16      327  |   -0.86 2517 |   -0.30 1967 |   -8.73 2400 |  Bellarmine
2439  Travelle Bryson           =  -1.16      150  |   -0.42 2111 |   -0.74 2429 |  -12.63 2703 |  Western Caro.
2440  Kaan Onat                 =  -1.17      173  |   -1.03 2668 |   -0.14 1805 |   -4.11 1982 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Cam McDaniels             =  -1.17      186  |   -0.03 1730 |   -1.14 2768 |   +2.55 1353 |  UTEP
2442  Omer Mayer                =  -1.17      150  |   -1.86 3092 |   +0.69  886 |   -3.46 1911 |  Purdue
2443  Ethan Duncan              =  -1.17      222  |   -0.41 2091 |   -0.77 2458 |   -5.91 2149 |  California Baptist
2444  Saxton Simley             =  -1.17      162  |   -0.83 2492 |   -0.34 2009 |   -4.92 2055 |  N.C. A&T
2445  Josh Holloway             =  -1.18      146  |   -0.68 2353 |   -0.50 2200 |   -7.76 2310 |  Memphis
2446  Ralfs Rudusans            =  -1.18      107  |   -1.10 2716 |   -0.08 1741 |   -8.57 2380 |  Lehigh
2447  Harrison Pickett          =  -1.18      121  |   -1.59 2991 |   +0.41 1177 |  -34.93 3228 |  Ark.-Pine Bluff
2448  Alec Anigbata             =  -1.18      311  |   -1.39 2891 |   +0.21 1401 |   -0.60 1627 |  Utah
2449  Lucas Sekasi              =  -1.18      341  |   -0.75 2417 |   -0.43 2132 |   -6.06 2157 |  Quinnipiac
2450  Zion Sensley              =  -1.18      377  |   -0.31 2022 |   -0.87 2548 |   -1.58 1719 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  RJ Smith                  =  -1.18      173  |   -1.58 2983 |   +0.40 1191 |   -7.91 2324 |  La Salle
2452  Deion Ware                =  -1.18      127  |   -0.14 1831 |   -1.04 2694 |  -13.86 2785 |  Louisiana
2453  Max Langenfeld            =  -1.18      264  |   -0.16 1867 |   -1.02 2681 |   -3.30 1894 |  Evansville
2454  Samu Adler                =  -1.19      241  |   -1.13 2740 |   -0.06 1710 |   +2.67 1347 |  Butler
2455  Alijah Curry              =  -1.19       89  |   -2.35 3192 |   +1.16  504 |  -13.79 2779 |  Jacksonville St.
2456  Hunter Te Ratana          =  -1.19      178  |   -1.19 2781 |   +0.00 1654 |  -18.45 2991 |  Mercyhurst
2457  Mateo Esmeraldo           =  -1.19      408  |   +0.22 1459 |   -1.41 2946 |   -9.89 2505 |  Lipscomb
2458  Truman Byrne              =  -1.19      253  |   +0.02 1678 |   -1.21 2817 |  -13.40 2747 |  Lipscomb
2459  Taison Chatman            =  -1.19      260  |   -0.26 1955 |   -0.93 2609 |   -1.31 1694 |  Utah
2460  Alexander Lesburt Jr.     =  -1.19      361  |   -0.88 2529 |   -0.31 1976 |   -5.59 2109 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Quincy Allen              =  -1.19      262  |   +0.00 1703 |   -1.19 2810 |  -13.00 2725 |  Southeastern La.
2462  Mike White                =  -1.19      198  |   +0.19 1486 |   -1.39 2933 |  -17.82 2964 |  ULM
2463  Uchenna Amene             =  -1.20       90  |   -0.94 2589 |   -0.26 1918 |  -13.31 2741 |  Central Mich.
2464  Landyn Colyer             =  -1.20      218  |   -1.45 2913 |   +0.25 1372 |   -6.40 2183 |  Middle Tenn.
2465  Ashton Walker             =  -1.20      309  |   -1.25 2812 |   +0.04 1604 |  -11.78 2648 |  Monmouth
2466  Carson Schwieger          =  -1.20      173  |   -0.83 2485 |   -0.37 2052 |   -1.87 1745 |  Tulane
2467  Manasseh Stackhouse       =  -1.20      220  |   -0.65 2325 |   -0.55 2264 |   -3.96 1965 |  IU Indy
2468  Alex Doyle                =  -1.20      173  |   +0.13 1560 |   -1.33 2891 |  -21.02 3071 |  Stetson
2469  JJ Gray                   =  -1.21      189  |   +0.24 1440 |   -1.45 2971 |  -11.36 2616 |  Long Beach St.
2470  Alex Constanza            =  -1.21      171  |   +0.10 1591 |   -1.31 2880 |   -1.75 1739 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Sidi Gueye                =  -1.21      153  |   +0.49 1176 |   -1.70 3063 |   -1.83 1743 |  Santa Clara
2472  Collin Kuhl               =  -1.21      194  |   +0.57 1090 |   -1.78 3085 |  -21.72 3093 |  Stetson
2473  SAM.SIMMONS               =  -1.21      122  |   -0.21 1915 |   -1.00 2661 |   -6.62 2202 |  Richmond
2474  Kjay Bradley              =  -1.21      263  |   -0.71 2382 |   -0.50 2203 |   -0.91 1656 |  CSU Bakersfield
2475  Gianni Cobb               =  -1.21      282  |   -1.82 3076 |   +0.61  965 |   -7.64 2299 |  SIUE
2476  Gage Howard               =  -1.21      144  |   -0.85 2504 |   -0.36 2044 |  -13.96 2793 |  Loyola Maryland
2477  Antonio Shannon           =  -1.22      220  |   -0.13 1820 |   -1.08 2727 |   -8.62 2385 |  Grambling
2478  Sean Blake                =  -1.22      278  |   -1.35 2868 |   +0.14 1492 |   -8.07 2340 |  Ball St.
2479  Clayton Everett, Jr       =  -1.22      138  |   -1.64 3014 |   +0.42 1170 |  -12.14 2670 |  South Carolina St.
2480  Josh Akpovwa              =  -1.22      126  |   -1.59 2996 |   +0.38 1217 |  -24.81 3149 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Justin Menard             =  -1.22      248  |   -0.38 2072 |   -0.84 2517 |   -2.28 1791 |  Colorado St.
2482  Antoine Almuttar          =  -1.22      240  |   -0.52 2203 |   -0.70 2399 |  -11.14 2604 |  Northwestern St.
2483  Isaiah Campbell-Finch     =  -1.23      137  |   -0.23 1937 |   -1.00 2658 |   -7.58 2292 |  Samford
2484  Kevin Kearney             =  -1.23      133  |   -0.44 2128 |   -0.79 2480 |  -12.88 2717 |  Manhattan
2485  Taj Glover                =  -1.23       98  |   -0.85 2502 |   -0.39 2070 |  -15.57 2867 |  Sacramento St.
2486  Jonny Jordan Jr.          =  -1.23      280  |   -0.58 2264 |   -0.65 2350 |  -11.13 2603 |  Omaha
2487  Kyle Marshall             =  -1.24      119  |   -0.82 2476 |   -0.43 2124 |  -17.38 2951 |  Bucknell
2488  Kheni Briggs              =  -1.25       93  |   -0.67 2341 |   -0.58 2289 |  -14.19 2804 |  New Haven
2489  Carl Parrish              =  -1.25      330  |   -0.05 1746 |   -1.20 2811 |   -8.36 2363 |  Presbyterian
2490  Steele Venters            =  -1.25      252  |   +0.52 1151 |   -1.77 3083 |   -0.40 1607 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Nedas Cholevinskas        =  -1.25       90  |   -0.54 2219 |   -0.71 2407 |  -12.17 2674 |  Quinnipiac
2492  Leo Beath                 =  -1.25      259  |   +0.05 1635 |   -1.31 2876 |   -8.06 2338 |  UC San Diego
2493  Richie Rosa               =  -1.25      149  |   -1.31 2848 |   +0.06 1587 |  -18.45 2992 |  Rider
2494  Xander Wedlow             =  -1.25      146  |   -1.48 2939 |   +0.23 1395 |  -18.91 3008 |  Texas Southern
2495  Johann Pautsch            =  -1.25      173  |   -0.14 1837 |   -1.11 2747 |  -13.58 2762 |  Southern Ind.
2496  JT Rock                   =  -1.25       94  |   -0.67 2344 |   -0.58 2297 |  -10.86 2583 |  Kansas St.
2497  Mykolaus Ivanauskas       =  -1.25      125  |   -0.82 2475 |   -0.44 2136 |   -4.17 1989 |  NIU
2498  Tycen McDaniels           =  -1.26      205  |   -0.74 2410 |   -0.52 2214 |   -7.48 2282 |  UT Arlington
2499  Lyndell Buckingham Jr.    =  -1.26      164  |   -0.18 1881 |   -1.08 2724 |  -17.94 2969 |  Jacksonville
2500  Andre Mills               =  -1.26      228  |   -0.63 2310 |   -0.63 2332 |   +1.93 1406 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Josh Baldwin              =  -1.26      244  |   -0.21 1916 |   -1.05 2697 |   -9.51 2472 |  William & Mary
2502  Treysen Eaglestaff        =  -1.26      200  |   -0.02 1723 |   -1.24 2835 |   -9.44 2466 |  UC San Diego
2503  Jalyke Gaines-Wyatt       =  -1.27      398  |   -0.27 1965 |   -1.00 2657 |   -6.92 2229 |  Southern Miss.
2504  Jaylen Curry              =  -1.27      266  |   -0.81 2474 |   -0.45 2150 |   +4.66 1162 |  Virginia Tech
2505  Hunter Vaughn             =  -1.27      175  |   -1.21 2791 |   -0.06 1721 |   -9.15 2435 |  Western Ill.
2506  Sean Stewart              =  -1.27       95  |   -0.49 2173 |   -0.78 2470 |   -1.30 1693 |  Oregon
2507  Trevion LaBeaux           =  -1.27      183  |   +0.11 1571 |   -1.39 2931 |   -3.51 1918 |  Western Ky.
2508  Kenyon Aguino             =  -1.28      130  |   -1.25 2815 |   -0.03 1688 |  -14.13 2801 |  Montana
2509  Mobi Ikegwuruka           =  -1.28      163  |   -0.31 2021 |   -0.97 2638 |   -9.20 2441 |  Troy
2510  Aidan Braccia             =  -1.28      108  |   -0.77 2437 |   -0.52 2215 |   -4.16 1984 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Kaleb Siler               =  -1.29      206  |   -1.17 2767 |   -0.12 1785 |   -6.03 2156 |  Middle Tenn.
2512  Christian Henry           =  -1.29      195  |   -0.76 2435 |   -0.53 2221 |   -4.98 2057 |  Kent St.
2513  Gavin Griffiths           =  -1.29      323  |   -0.20 1903 |   -1.09 2736 |   -3.48 1914 |  Temple
2514  Lucas Scroggins           =  -1.29      173  |   -1.06 2691 |   -0.23 1889 |   -0.96 1661 |  UIC
2515  Jordan Gabriel            =  -1.30      207  |   -1.02 2665 |   -0.27 1936 |   -5.01 2059 |  Marist
2516  Naas Cunningham           =  -1.30      253  |   -0.51 2200 |   -0.79 2475 |   -7.71 2304 |  Jacksonville St.
2517  Bastien Rieber            =  -1.30      342  |   -0.14 1835 |   -1.16 2785 |   -6.66 2204 |  Niagara
2518  Torrey Brooks Jr          =  -1.30      234  |   -0.43 2121 |   -0.87 2555 |  -11.00 2595 |  Monmouth
2519  Dalman Alexander          =  -1.31      212  |   -1.19 2777 |   -0.12 1779 |  -12.21 2679 |  Morehead St.
2520  Oliver Spence             =  -1.31      127  |   -0.57 2255 |   -0.73 2424 |  -15.45 2861 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Iverson King              =  -1.31      156  |   -0.34 2039 |   -0.97 2642 |  -10.85 2582 |  Presbyterian
2522  Fidel Rotta               =  -1.31      240  |   +0.11 1576 |   -1.43 2959 |   -8.50 2372 |  Niagara
2523  Thomas Duchamp            =  -1.32      239  |   -1.25 2818 |   -0.06 1725 |  -12.11 2668 |  East Texas A&M
2524  Isaiah Brown              =  -1.32      110  |   -0.09 1789 |   -1.23 2830 |  -16.00 2890 |  North Florida
2525  Phillip Tillman           =  -1.32      368  |   -1.19 2780 |   -0.13 1790 |  -16.63 2923 |  ULM
2526  Andrej Shoshkikj          =  -1.32      206  |   -0.33 2035 |   -0.99 2654 |   +2.30 1373 |  South Fla.
2527  Melvin Bell Jr.           =  -1.33      347  |   +0.49 1178 |   -1.82 3102 |   -9.28 2449 |  North Dakota St.
2528  Courtney Wallace          =  -1.33      263  |   -1.47 2931 |   +0.14 1488 |   -7.94 2327 |  Yale
2529  Nasir Muhammad            =  -1.34      301  |   -1.31 2849 |   -0.03 1689 |   -4.38 2006 |  Delaware St.
2530  Cameron Wallace           =  -1.34      262  |   -0.07 1776 |   -1.26 2852 |   -7.89 2322 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Rylan Parsley             =  -1.34      118  |   -0.77 2439 |   -0.57 2278 |   -6.41 2185 |  Fresno St.
2532  Rich Brisco               =  -1.34      291  |   -1.09 2708 |   -0.25 1911 |  -16.09 2897 |  Rider
2533  Chamberlain Burgess       =  -1.34      244  |   -0.81 2465 |   -0.54 2243 |  -14.60 2823 |  Weber St.
2534  Teshaun Steele            =  -1.35      341  |   -1.40 2893 |   +0.06 1588 |   -8.69 2397 |  New Haven
2535  Isaiah Vick               =  -1.35      245  |   -1.69 3037 |   +0.34 1257 |  -10.61 2554 |  Northwestern St.
2536  Rokas Zilys               =  -1.35      185  |   -0.12 1806 |   -1.23 2831 |   -5.12 2067 |  VMI
2537  Sebastian Hartmann        =  -1.35      249  |   -0.89 2537 |   -0.46 2159 |   -3.25 1891 |  Kansas City
2538  Vophcy Prophete           =  -1.35      185  |   -0.27 1966 |   -1.08 2721 |  -11.43 2623 |  FDU
2539  Mazi Mosley               =  -1.35      323  |   -0.90 2543 |   -0.45 2153 |   -1.92 1749 |  LMU (CA)
2540  Rashaan Mbemba            =  -1.35      202  |   -0.55 2240 |   -0.80 2489 |   -5.66 2118 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Erik Oliver-Bush          =  -1.36      264  |   -2.82 3225 |   +1.46  336 |   -6.85 2221 |  New Hampshire
2542  Evan Morton               =  -1.36      234  |   -0.80 2461 |   -0.56 2269 |  -11.79 2649 |  UMBC
2543  SIMMMARTEN.SAADI          =  -1.36      131  |   -0.23 1931 |   -1.13 2759 |  -13.48 2751 |  Central Ark.
2544  Robert Cowherd            =  -1.36      229  |   -0.44 2131 |   -0.92 2595 |  -17.47 2954 |  ULM
2545  Jinup Dobuol              =  -1.36      135  |   -1.83 3078 |   +0.46 1133 |  -15.73 2881 |  Monmouth
2546  Willan Marie-Anais        =  -1.36      185  |   -0.68 2358 |   -0.68 2378 |   -8.04 2334 |  Abilene Christian
2547  Gus Etchison              =  -1.36      265  |   +0.07 1624 |   -1.44 2965 |   -5.37 2088 |  IU Indy
2548  Jamil Miller              =  -1.37      312  |   -0.95 2596 |   -0.42 2117 |  -11.99 2664 |  Eastern Wash.
2549  Larry Hughes II           =  -1.37      222  |   -1.43 2904 |   +0.06 1583 |  -12.45 2690 |  Sacramento St.
2550  Jalen Harper              =  -1.37      104  |   -0.52 2206 |   -0.85 2519 |   +0.31 1552 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Devin Brown               =  -1.37      137  |   -1.58 2979 |   +0.21 1407 |  -13.12 2737 |  Alabama A&M
2552  Joshua Ingram             =  -1.37      244  |   -0.57 2253 |   -0.80 2486 |   -4.03 1970 |  Lehigh
2553  Dylan Anderson            =  -1.37      114  |   -0.74 2403 |   -0.63 2336 |  -20.02 3044 |  Northern Ariz.
2554  Ethan Sage                =  -1.37      212  |   -0.45 2138 |   -0.92 2596 |   -3.07 1875 |  Belmont
2555  Carey Booth               =  -1.37      378  |   +0.07 1626 |   -1.44 2969 |   -1.71 1733 |  Colorado St.
2556  PJ Farmer                 =  -1.37      195  |   +0.27 1411 |   -1.64 3043 |  -12.75 2708 |  Southeast Mo. St.
2557  Kade Speckman             =  -1.38      104  |   -0.71 2377 |   -0.67 2370 |  -13.90 2789 |  Indiana St.
2558  Chip Brunt                =  -1.38      108  |   -1.38 2883 |   -0.00 1659 |  -23.42 3125 |  Jackson St.
2559  Miikka Muurinen           =  -1.38      202  |   -0.17 1880 |   -1.21 2816 |   +5.62 1066 |  Arkansas
2560  Brandon Arnold            =  -1.38      118  |   -1.37 2880 |   -0.01 1670 |   -9.82 2497 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Griffin Barrouk           =  -1.38      353  |   +1.05  675 |   -2.43 3210 |   -5.67 2120 |  Sacred Heart
2562  Nas Hart                  =  -1.39      227  |   -1.43 2905 |   +0.04 1607 |   -6.17 2163 |  Quinnipiac
2563  Derek Edmond              =  -1.39      346  |   -1.79 3063 |   +0.40 1194 |   -9.01 2427 |  USC Upstate
2564  Rashaad Davis             =  -1.39      288  |   +0.24 1438 |   -1.63 3038 |  -14.37 2817 |  Southern Utah
2565  T.J. Caldwell             =  -1.39      246  |   -0.14 1827 |   -1.25 2844 |   -3.88 1958 |  UAB
2566  Eltramon Smith            =  -1.39      385  |   -0.38 2068 |   -1.02 2673 |   -4.49 2011 |  Ga. Southern
2567  DJ Daniel                 =  -1.39      156  |   -0.72 2393 |   -0.67 2367 |  -13.47 2750 |  Gardner-Webb
2568  DeAndre Lewis             =  -1.39      162  |   -0.66 2330 |   -0.74 2428 |   -9.35 2456 |  Purdue Fort Wayne
2569  Abdou Yadd                =  -1.39      208  |   -0.46 2150 |   -0.93 2606 |   -8.86 2414 |  Sacred Heart
2570  Always Wright             =  -1.40      135  |   +0.03 1663 |   -1.43 2961 |  -11.90 2659 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Christian Barnes          =  -1.40      114  |   -0.63 2308 |   -0.77 2462 |  -15.58 2868 |  South Carolina St.
2572  Cam Lowe                  =  -1.40      276  |   +1.45  437 |   -2.85 3236 |   -9.26 2446 |  Wofford
2573  Villiam Garcia Adsten     =  -1.40      153  |   -1.96 3117 |   +0.56 1014 |  -13.36 2744 |  Maine
2574  Max Frazier               =  -1.40      300  |   -1.45 2917 |   +0.05 1596 |  -11.73 2644 |  Hampton
2575  Jermaurhiyun Anderson     =  -1.41      103  |   -1.48 2938 |   +0.08 1567 |  -13.64 2767 |  UNC Asheville
2576  Daivion Traylor           =  -1.41      238  |   -0.37 2060 |   -1.04 2692 |  -13.10 2733 |  Western Ill.
2577  Carson Smith              =  -1.41      111  |   +0.45 1232 |   -1.85 3116 |  -16.33 2908 |  North Dakota St.
2578  Daquan Davis              =  -1.41      395  |   -1.08 2698 |   -0.33 1999 |  -12.70 2705 |  LIU
2579  Tim Walker                =  -1.41      231  |   -1.77 3059 |   +0.36 1239 |   -9.90 2506 |  New Haven
2580  Thiago Sucatzky           =  -1.41      258  |   +0.26 1421 |   -1.67 3058 |  -21.91 3099 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Jordan Blair              =  -1.41      126  |   -1.91 3106 |   +0.50 1084 |  -14.63 2827 |  Missouri St.
2582  Alex Kazanecki            =  -1.42      119  |   -1.00 2637 |   -0.42 2116 |   -7.71 2305 |  Delaware
2583  Sano Rutatika             =  -1.42      210  |   +0.41 1270 |   -1.83 3105 |   -8.86 2413 |  West Florida
2584  Thomas Ndong              =  -1.42      111  |   -0.17 1878 |   -1.25 2842 |   -3.33 1899 |  Saint Mary's (CA)
2585  Jordan Briggs             =  -1.42      185  |   -1.08 2700 |   -0.34 2010 |  -16.67 2928 |  Detroit Mercy
2586  Jean Paul Ndong           =  -1.42      112  |   -0.92 2569 |   -0.50 2204 |  -16.39 2910 |  UMBC
2587  Daniil Glazkov            =  -1.42      113  |   -1.46 2923 |   +0.04 1615 |  -13.92 2791 |  Vermont
2588  Tsvet Sotirov             =  -1.42      100  |   -0.48 2165 |   -0.94 2618 |   -9.59 2473 |  Ga. Southern
2589  Reece Robinson            =  -1.42      166  |   -0.18 1885 |   -1.24 2834 |   -5.64 2116 |  North Texas
2590  Robert Hinton             =  -1.42      284  |   -0.68 2360 |   -0.74 2431 |  -10.83 2578 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Ahmed Nedal Abdelrahman   =  -1.43      185  |   -0.01 1716 |   -1.41 2953 |  -20.50 3059 |  Texas Southern
2592  Noah Collier              =  -1.43      267  |   -0.21 1907 |   -1.22 2825 |   -5.26 2079 |  La Salle
2593  Logan Threatt             =  -1.43      141  |   -0.54 2230 |   -0.88 2561 |  -11.64 2635 |  Denver
2594  Reece Hagy                =  -1.43      100  |   -1.02 2663 |   -0.41 2096 |  -11.65 2637 |  IU Indy
2595  Ethan Greenberg           =  -1.43      195  |   +0.58 1087 |   -2.01 3154 |   -4.86 2040 |  Air Force
2596  Jayden Wright             =  -1.43      232  |   -0.53 2208 |   -0.90 2583 |  -16.56 2920 |  Eastern Ill.
2597  Malik Olafioye            =  -1.43      154  |   -1.05 2683 |   -0.38 2057 |  -14.86 2836 |  Chicago St.
2598  Jaelyn Lee                =  -1.43      161  |   -0.14 1836 |   -1.29 2866 |  -23.13 3119 |  Prairie View
2599  Noah Amenhauser           =  -1.43      216  |   +0.35 1325 |   -1.78 3084 |  -10.65 2559 |  Long Beach St.
2600  Jordan Cain               =  -1.43      111  |   -1.91 3104 |   +0.47 1120 |  -13.84 2783 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Malachi Brown             =  -1.44      213  |   -1.22 2797 |   -0.22 1876 |  -12.27 2682 |  Western Caro.
2602  Clem Edomwonyin           =  -1.44      193  |   -0.97 2616 |   -0.47 2169 |   -9.09 2432 |  Drexel
2603  Elton Smith               =  -1.44      110  |   -0.61 2288 |   -0.83 2507 |   -9.95 2508 |  ETSU
2604  Edir Ortiz                =  -1.44      206  |   -0.28 1972 |   -1.16 2788 |   -9.94 2507 |  Purdue Fort Wayne
2605  Junior Sileu              =  -1.44      105  |   -0.92 2568 |   -0.52 2216 |  -20.29 3050 |  Nicholls
2606  Miles Goodman             =  -1.44      101  |   -0.76 2436 |   -0.68 2377 |  -12.19 2677 |  UT Arlington
2607  Dylan Rowe                =  -1.44      171  |   -0.28 1984 |   -1.16 2783 |  -12.02 2665 |  Missouri St.
2608  Trey Moss                 =  -1.44      201  |   +0.09 1608 |   -1.53 3003 |   -7.28 2264 |  La Salle
2609  Mike Evbagharu            =  -1.44      216  |   +0.33 1344 |   -1.77 3082 |  -16.40 2911 |  North Ala.
2610  Jon Mani                  =  -1.45      272  |   -1.53 2963 |   +0.08 1562 |  -11.14 2605 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Joao Panzo                =  -1.45       95  |   -1.69 3036 |   +0.24 1386 |  -10.09 2515 |  VMI
2612  Miles Klapper             =  -1.46      299  |   +0.07 1629 |   -1.53 3001 |   -5.97 2152 |  Idaho
2613  Zach Matulu               =  -1.46      301  |   -0.44 2129 |   -1.02 2676 |  -10.23 2532 |  UAlbany
2614  Hayden Wood               =  -1.46      241  |   -0.13 1822 |   -1.33 2889 |  -13.35 2743 |  Jacksonville
2615  Ryan Abelman              =  -1.46      294  |   +0.82  871 |   -2.28 3193 |  -11.73 2645 |  Northern Ariz.
2616  Josiah Davis              =  -1.46      298  |   -1.00 2638 |   -0.46 2168 |   -5.74 2131 |  CSUN
2617  Jerry Ashley Jr.          =  -1.46      252  |   -0.93 2576 |   -0.54 2240 |   -9.64 2476 |  Navy
2618  Hugo Tidare               =  -1.47      249  |   -0.07 1767 |   -1.40 2941 |  -12.10 2666 |  Lipscomb
2619  Corey Caulker             =  -1.47      266  |   -0.61 2294 |   -0.85 2529 |   -4.05 1972 |  FIU
2620  Ace Meeks                 =  -1.47      144  |   -1.37 2881 |   -0.09 1750 |   -4.47 2009 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Maguire Mitchell          =  -1.47      302  |   -1.72 3047 |   +0.25 1365 |   -6.36 2180 |  Indiana St.
2622  Desmond Williams          =  -1.47       99  |   -0.94 2585 |   -0.53 2238 |   -9.51 2470 |  South Alabama
2623  Karmani Gregory           =  -1.47      304  |   -1.30 2842 |   -0.18 1839 |   -5.27 2081 |  Indiana St.
2624  Deshawn Jean-Charles      =  -1.47      200  |   -0.45 2136 |   -1.02 2682 |  -15.04 2845 |  LIU
2625  AJ Patterson              =  -1.47      157  |   -0.95 2601 |   -0.52 2219 |   -6.57 2195 |  Air Force
2626  Marcus Banks              =  -1.47      259  |   -0.61 2287 |   -0.86 2546 |   -8.16 2350 |  The Citadel
2627  Spencer Elliott           =  -1.47      130  |   -1.13 2739 |   -0.34 2019 |   -3.65 1935 |  UNCW
2628  N'famara Dabo             =  -1.48      302  |   -1.04 2677 |   -0.43 2129 |   -4.37 2005 |  Brown
2629  D'Aundre Samuels          =  -1.48      213  |   -0.23 1932 |   -1.25 2843 |   -1.15 1681 |  Houston Christian
2630  Magnus Entenmann          =  -1.48      266  |   +0.08 1609 |   -1.56 3016 |  -22.38 3106 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Kayden Fish               =  -1.48      132  |   -0.13 1823 |   -1.35 2905 |   -7.13 2246 |  Belmont
2632  Brandon Hardy             =  -1.48      312  |   -0.26 1957 |   -1.22 2827 |   -8.67 2390 |  Grambling
2633  Cian Medley               =  -1.49      405  |   -1.13 2743 |   -0.36 2028 |   -2.69 1839 |  East Carolina
2634  Matar Diop                =  -1.49       96  |   -1.09 2707 |   -0.40 2090 |  -21.35 3082 |  Lindenwood
2635  Max Green                 =  -1.49      272  |   -0.65 2329 |   -0.84 2512 |   -2.57 1826 |  Col. of Charleston
2636  Darrion Baker             =  -1.49      199  |   -1.44 2911 |   -0.05 1704 |   -9.46 2467 |  SIUE
2637  Davis Kern                =  -1.50      286  |   +0.06 1634 |   -1.56 3014 |   +0.52 1523 |  South Dakota St.
2638  John Broom                =  -1.50      322  |   +1.42  461 |   -2.92 3240 |   -4.70 2029 |  Vermont
2639  Trey Simmons              =  -1.50       92  |   -1.25 2813 |   -0.25 1910 |   -8.56 2379 |  Bowling Green
2640  Ashton Williamson         =  -1.50      135  |   -0.83 2493 |   -0.66 2364 |  -12.93 2722 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Max Iversen               =  -1.50      386  |   +0.94  774 |   -2.44 3212 |   -8.88 2416 |  North Dakota St.
2642  Langston Hackworth        =  -1.50      102  |   -0.63 2312 |   -0.87 2552 |  -16.31 2907 |  Presbyterian
2643  Abdou Khadre Kébé         =  -1.50      391  |   -1.23 2805 |   -0.27 1935 |  -12.58 2697 |  Mount St. Mary's
2644  Darius Kane               =  -1.51      246  |   -1.22 2795 |   -0.29 1954 |  -17.07 2944 |  N.C. Central
2645  Makai Kvamme              =  -1.51      356  |   -0.44 2125 |   -1.07 2714 |  -10.78 2573 |  Western Ill.
2646  Ladji Dembele             =  -1.51      182  |   +0.08 1614 |   -1.59 3026 |   -9.76 2492 |  Washington St.
2647  Assane Mbaye              =  -1.51      156  |   -1.70 3041 |   +0.19 1424 |  -23.61 3131 |  Florida A&M
2648  Marcus Eaves              =  -1.51      184  |   +0.47 1194 |   -1.98 3146 |  -15.25 2851 |  Southeast Mo. St.
2649  Antoine Shannon           =  -1.51      141  |   -1.01 2652 |   -0.50 2201 |  -15.62 2871 |  Grambling
2650  Jalen Kampen              =  -1.51      197  |   -0.31 2018 |   -1.20 2812 |  -10.96 2593 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Jacob Hogarth             =  -1.51      149  |   -0.85 2510 |   -0.66 2362 |   -5.52 2101 |  James Madison
2652  Zion Stanford             =  -1.52      287  |   -0.82 2479 |   -0.70 2395 |   +1.82 1414 |  Towson
2653  Davee Flowers             =  -1.52      166  |   -0.19 1894 |   -1.33 2890 |  -15.64 2874 |  Western Ill.
2654  Mooda Gittens             =  -1.52      147  |   -0.68 2352 |   -0.85 2521 |  -10.59 2552 |  Sacred Heart
2655  Yanis Ndjonga             =  -1.53      279  |   -0.81 2470 |   -0.72 2408 |  -12.34 2686 |  Southeastern La.
2656  Garrett Shoemaker         =  -1.53      264  |   +0.32 1351 |   -1.85 3114 |  -13.75 2776 |  Southeastern La.
2657  Dehrio McCaskill          =  -1.53      224  |   -0.98 2625 |   -0.55 2251 |   -9.15 2436 |  SIUE
2658  Will Mortimore            =  -1.53      150  |   +0.30 1371 |   -1.84 3110 |   -7.79 2314 |  Col. of Charleston
2659  Sean Van Dorn Jr.         =  -1.53      163  |   +0.57 1094 |   -2.10 3173 |  -24.85 3151 |  Southern U.
2660  Alex Cotton               =  -1.54      261  |   -1.63 3007 |   +0.09 1545 |   -4.53 2014 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Leandro Gysel             =  -1.54      283  |   -1.32 2855 |   -0.21 1872 |  -11.32 2613 |  Le Moyne
2662  Jaylen Peterson           =  -1.54      323  |   -0.87 2520 |   -0.67 2372 |   -9.76 2489 |  Presbyterian
2663  Austin Ball               =  -1.54      212  |   -1.20 2784 |   -0.34 2012 |  -10.91 2587 |  Eastern Ky.
2664  Tom Beattie               =  -1.54      183  |   -0.02 1722 |   -1.52 2999 |   -9.78 2493 |  UC San Diego
2665  Parby Kabamba             =  -1.54      109  |   -0.65 2322 |   -0.90 2575 |  -13.66 2768 |  Radford
2666  Carl Thompson III         =  -1.55      172  |   -0.89 2536 |   -0.66 2361 |  -10.05 2513 |  Purdue Fort Wayne
2667  Jaden Schutt              =  -1.55      386  |   -1.10 2720 |   -0.44 2139 |   -4.16 1985 |  Kansas St.
2668  O'Marion Harvey           =  -1.55      141  |   -0.42 2104 |   -1.13 2760 |  -16.22 2905 |  Monmouth
2669  Jon Carroll               =  -1.55      331  |   -1.13 2738 |   -0.42 2112 |   -2.94 1858 |  Drake
2670  Omer Suljanovic           =  -1.55      131  |   -0.21 1918 |   -1.34 2894 |   -2.21 1781 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Josh Dixon                =  -1.55      219  |   +0.40 1279 |   -1.95 3140 |   -5.73 2129 |  Ga. Southern
2672  Sean Griffin              =  -1.55      143  |   -0.79 2454 |   -0.76 2448 |  -13.50 2754 |  Navy
2673  Nelson Lamizana           =  -1.55       90  |   -1.11 2729 |   -0.44 2135 |  -29.35 3206 |  Coppin St.
2674  EJ Smith                  =  -1.56      140  |   -0.01 1717 |   -1.54 3011 |  -14.36 2813 |  Presbyterian
2675  Andrija Radojevic         =  -1.56      113  |   -0.28 1980 |   -1.28 2862 |  -12.29 2684 |  North Dakota
2676  Zoumana Traore            =  -1.56      278  |   -3.01 3233 |   +1.45  346 |   -9.89 2503 |  New Haven
2677  Gabrielius Bubnys         =  -1.56      121  |   -0.81 2467 |   -0.75 2444 |   -8.04 2335 |  UT Martin
2678  Jalyn Patterson           =  -1.56      326  |   -2.27 3182 |   +0.71  865 |   -9.96 2510 |  USC Upstate
2679  Nasir Whitlock            =  -1.57      247  |   -1.11 2726 |   -0.46 2166 |   -1.46 1709 |  Georgia Tech
2680  Kyle Grill                =  -1.58      155  |   -1.89 3099 |   +0.31 1298 |   -8.54 2376 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Trey Pettigrew            =  -1.58      133  |   -1.71 3044 |   +0.13 1495 |  -17.20 2947 |  Morgan St.
2682  Cole Kirouac              =  -1.58      137  |   -1.46 2924 |   -0.12 1781 |   -4.05 1973 |  Georgia Tech
2683  De'Undrae Perteete        =  -1.58      189  |   -0.93 2574 |   -0.65 2355 |   -9.00 2426 |  UC Riverside
2684  Luke Hunger               =  -1.58      200  |   -0.20 1905 |   -1.38 2928 |   +1.00 1480 |  Boston College
2685  Eddie Placer              =  -1.59      253  |   +0.03 1662 |   -1.62 3032 |   -7.96 2328 |  North Florida
2686  Camarion Bead             =  -1.59       94  |   -0.96 2611 |   -0.63 2333 |  -18.29 2980 |  Central Ark.
2687  Ebenezer Ogoh             =  -1.59      108  |   -0.96 2612 |   -0.63 2334 |  -25.81 3171 |  UMES
2688  Stephen Osei              =  -1.59      108  |   -0.92 2573 |   -0.67 2366 |  -21.12 3076 |  Monmouth
2689  Joven Dulay               =  -1.60      140  |   -0.19 1888 |   -1.41 2947 |  -14.95 2841 |  Idaho St.
2690  Marcus Wilson             =  -1.60      222  |   -0.67 2342 |   -0.93 2610 |  -13.00 2726 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Jordan Mathews            =  -1.60      181  |   -1.29 2839 |   -0.31 1980 |  -13.51 2755 |  Saint Peter's
2692  Chris Tshibola            =  -1.61      221  |   -1.58 2986 |   -0.02 1685 |   -4.90 2047 |  Lehigh
2693  Wyatt Triestman           =  -1.61      148  |   -1.65 3018 |   +0.04 1609 |  -13.27 2740 |  Maine
2694  Gavin Welch               =  -1.61      295  |   -0.36 2054 |   -1.25 2846 |  -17.71 2963 |  Eastern Ill.
2695  Sebastian Robinson        =  -1.62      173  |   +0.67 1009 |   -2.29 3194 |  -13.49 2752 |  A&M-Corpus Christi
2696  Isaiah Alexander          =  -1.62      259  |   -0.67 2348 |   -0.94 2621 |   -6.83 2218 |  West Florida
2697  Malik Johnson             =  -1.62       98  |   -0.47 2157 |   -1.15 2776 |  -20.33 3052 |  Idaho St.
2698  Trevor Best               =  -1.62      343  |   -1.02 2661 |   -0.60 2310 |   -3.38 1903 |  East Carolina
2699  Lucius Gibson-Savadel     =  -1.62      276  |   -1.63 3011 |   +0.01 1653 |  -24.91 3153 |  UMES
2700  Jasir Rencher             =  -1.62       97  |   -1.11 2728 |   -0.51 2209 |   -8.10 2341 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Kevin Stubblefield Jr     =  -1.63      232  |   -2.09 3147 |   +0.47 1128 |  -11.58 2631 |  Missouri St.
2702  Kam Martin                =  -1.63      333  |   -0.60 2277 |   -1.03 2684 |   -8.02 2333 |  Denver
2703  Jace Posey                =  -1.63      267  |   +0.17 1519 |   -1.80 3092 |   -8.16 2349 |  UTRGV
2704  Bryce Eaton               =  -1.63      313  |   -1.90 3101 |   +0.26 1356 |   -9.33 2455 |  Saint Peter's
2705  Abdullah Amzil            =  -1.64      171  |   -1.06 2688 |   -0.58 2288 |  -14.46 2819 |  Loyola Maryland
2706  Lohan Stephane Djiya      =  -1.64      147  |   -1.42 2901 |   -0.22 1877 |  -19.06 3011 |  Chicago St.
2707  Josh Scott                =  -1.64      242  |   -0.78 2446 |   -0.86 2540 |  -12.49 2694 |  Lipscomb
2708  Mekhi Fitts               =  -1.64      257  |   -1.31 2850 |   -0.33 2001 |  -12.17 2673 |  Grambling
2709  Jayden Williams           =  -1.64      322  |   -1.54 2967 |   -0.10 1756 |  -13.38 2746 |  Bucknell
2710  Jeremiah Hammond          =  -1.64      211  |   +0.15 1540 |   -1.79 3088 |  -13.53 2759 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Landren Blocker           =  -1.65      147  |   -1.23 2803 |   -0.42 2114 |  -19.37 3017 |  Southeast Mo. St.
2712  Jacob Huggins             =  -1.65      186  |   -0.65 2323 |   -1.00 2662 |   -6.30 2174 |  Princeton
2713  Bobby Montgomery Jr.      =  -1.65      234  |   -2.15 3160 |   +0.50 1089 |   -6.84 2219 |  Binghamton
2714  Veniamin Abosi            =  -1.65      181  |   -2.45 3199 |   +0.80  788 |   -0.91 1653 |  UC Davis
2715  Josh Pickett              =  -1.65      252  |   -1.94 3112 |   +0.28 1338 |  -13.79 2780 |  LIU
2716  Leon Horner               =  -1.65      280  |   +0.77  908 |   -2.43 3208 |   -6.66 2205 |  Jacksonville St.
2717  Martins Kilups            =  -1.66      128  |   -0.08 1782 |   -1.58 3023 |  -15.71 2878 |  Oral Roberts
2718  Ayomi Odetoyinbo          =  -1.66       93  |   -1.80 3068 |   +0.14 1484 |  -18.20 2979 |  Colgate
2719  Zavier Fitch              =  -1.66      197  |   -0.45 2133 |   -1.21 2821 |  -13.77 2777 |  UNC Greensboro
2720  Daye Kaba                 =  -1.66      104  |   -0.16 1855 |   -1.50 2989 |  -19.61 3024 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Ryan Tolliver             =  -1.66      195  |   -0.82 2481 |   -0.84 2515 |  -11.91 2660 |  Northern Ky.
2722  John Awoke                =  -1.66      156  |   +0.01 1698 |   -1.67 3059 |  -11.27 2611 |  Morgan St.
2723  Arius Alijosius           =  -1.66      272  |   -2.04 3132 |   +0.37 1220 |  -11.87 2657 |  Holy Cross
2724  Samuel Shoptaw            =  -1.67      181  |   -1.13 2744 |   -0.53 2235 |   -6.38 2181 |  South Alabama
2725  Clayton Mpiana            =  -1.67      177  |   -0.54 2220 |   -1.13 2764 |  -16.69 2929 |  Montana
2726  Hunter Caldwell           =  -1.67      230  |   -0.50 2183 |   -1.17 2796 |  -12.72 2706 |  Northern Colo.
2727  All Wright                =  -1.67      339  |   -0.74 2412 |   -0.93 2607 |   -2.51 1817 |  LMU (CA)
2728  Xander Alarie             =  -1.68      178  |   -1.09 2709 |   -0.59 2302 |   -8.94 2424 |  Bradley
2729  Mikkel Tyne               =  -1.68      224  |   -0.42 2100 |   -1.26 2854 |   -8.10 2343 |  Buffalo
2730  Ben Ndour                 =  -1.68      247  |   -2.65 3213 |   +0.97  649 |  -20.57 3061 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Jah'Likai King            =  -1.68      350  |   +0.46 1211 |   -2.14 3178 |   -7.49 2283 |  Little Rock
2732  Seth Brown                =  -1.69      264  |   -1.08 2701 |   -0.60 2313 |  -16.28 2906 |  Gardner-Webb
2733  Damarion Bonds            =  -1.69      215  |   -0.90 2542 |   -0.79 2483 |  -21.04 3072 |  Alabama St.
2734  EJ King                   =  -1.69       99  |   -0.43 2120 |   -1.26 2849 |  -18.37 2987 |  North Ala.
2735  Yesan Warren              =  -1.69      157  |   -1.21 2792 |   -0.48 2181 |  -14.77 2832 |  Southern Ind.
2736  D'Andre Harrison          =  -1.69      207  |   -0.91 2562 |   -0.78 2468 |  -15.09 2846 |  Loyola Maryland
2737  Cal Furnish               =  -1.70      260  |   -0.85 2506 |   -0.85 2520 |  -10.06 2514 |  Oral Roberts
2738  Christian Winborne        =  -1.70      199  |   -0.51 2193 |   -1.19 2807 |  -12.42 2689 |  Nicholls
2739  Ty Tabales                =  -1.70      203  |   -0.62 2303 |   -1.08 2718 |  -12.25 2681 |  Bryant
2740  Ollie Engen               =  -1.71      469  |   -1.29 2833 |   -0.43 2126 |   -8.37 2364 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Will Shortt               =  -1.72      171  |   -0.95 2597 |   -0.77 2459 |  -13.33 2742 |  Northern Ky.
2742  Cam Estevez               =  -1.72      252  |   -1.73 3050 |   +0.01 1647 |  -21.46 3088 |  Wagner
2743  Yvens Paul                =  -1.72      174  |   -0.97 2617 |   -0.75 2437 |  -14.62 2825 |  Eastern Ky.
2744  Semaj Carter              =  -1.72      118  |   -1.14 2747 |   -0.59 2299 |  -19.72 3030 |  Montana
2745  Lewis Walker              =  -1.73      146  |   +0.25 1428 |   -1.98 3145 |   -3.12 1882 |  UCF
2746  Sublime Gbiegba           =  -1.73      181  |   -0.31 2020 |   -1.42 2955 |  -11.63 2634 |  Vermont
2747  Andre Ngomabie            =  -1.73      151  |   -1.20 2786 |   -0.53 2226 |  -11.38 2619 |  South Carolina St.
2748  Halon Rawlins             =  -1.73      240  |   -1.29 2838 |   -0.44 2138 |   -3.00 1867 |  Fairfield
2749  David Castillo            =  -1.73      264  |   -0.42 2108 |   -1.31 2884 |   -0.47 1614 |  Santa Clara
2750  James Evans Jr.           =  -1.74       96  |   -1.85 3088 |   +0.12 1514 |  -16.10 2899 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Chris Lockett Jr.         =  -1.74      353  |   -0.43 2122 |   -1.30 2870 |   -6.59 2196 |  Jacksonville St.
2752  Isaac Ondekane            =  -1.74      201  |   -0.33 2032 |   -1.41 2948 |  -15.29 2855 |  Omaha
2753  Niko Bundalo              =  -1.74      170  |   -1.09 2702 |   -0.66 2358 |  -11.83 2652 |  UT Arlington
2754  Fontaine Williams, Jr.    =  -1.75      296  |   -1.05 2681 |   -0.70 2397 |  -14.71 2829 |  Southeast Mo. St.
2755  Chuck Hare                =  -1.75      168  |   -0.89 2538 |   -0.86 2538 |  -16.19 2903 |  Holy Cross
2756  Alex Chaikin              =  -1.75      174  |   +0.87  833 |   -2.62 3228 |  -12.64 2704 |  UC San Diego
2757  Fazl Oshodi               =  -1.75      174  |   -0.71 2385 |   -1.04 2690 |   -4.10 1980 |  Marshall
2758  Jahki Howard              =  -1.76      311  |   +0.43 1252 |   -2.19 3186 |  -13.64 2766 |  LIU
2759  Tyrese Lacey              =  -1.76      222  |   -0.51 2202 |   -1.24 2838 |   -9.11 2433 |  Little Rock
2760  Brady Kennison            =  -1.76       90  |   -0.27 1964 |   -1.49 2985 |  -16.92 2938 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Je'kel Cotton             =  -1.76      111  |   +0.10 1597 |   -1.86 3118 |  -20.79 3066 |  Detroit Mercy
2762  Malek Archie              =  -1.76      107  |   -0.89 2539 |   -0.87 2551 |  -23.11 3118 |  Lindenwood
2763  Samuele Miccoli           =  -1.76      347  |   -0.94 2586 |   -0.82 2503 |   -6.82 2216 |  Niagara
2764  Vinny Sigona              =  -1.76      238  |   -0.60 2280 |   -1.16 2787 |  -18.44 2990 |  Canisius
2765  Ziyade Ndancky            =  -1.77      220  |   -0.55 2242 |   -1.21 2818 |  -18.05 2972 |  ULM
2766  Casey Jones               =  -1.77      130  |   -1.15 2757 |   -0.62 2322 |  -11.60 2633 |  Washington St.
2767  Keon Mitchell             =  -1.77      145  |   -1.37 2878 |   -0.40 2089 |  -21.81 3094 |  Norfolk St.
2768  Ace Talbert               =  -1.77      208  |   -0.91 2563 |   -0.85 2534 |  -16.55 2917 |  Gardner-Webb
2769  Tamaje Izuagbe            =  -1.77      151  |   -0.22 1922 |   -1.55 3012 |   -9.28 2451 |  Purdue Fort Wayne
2770  Elijah Kelly              =  -1.77      202  |   -1.74 3055 |   -0.04 1691 |   -7.79 2315 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Danny Young               =  -1.77      222  |   -1.62 3006 |   -0.16 1819 |  -11.21 2607 |  New Haven
2772  Jalen Calloway            =  -1.78      251  |   -0.50 2191 |   -1.28 2859 |  -16.43 2914 |  Eastern Ill.
2773  Maxime Carrio             =  -1.78      107  |   -1.18 2773 |   -0.60 2315 |  -17.91 2967 |  East Texas A&M
2774  Christian Thompson        =  -1.78      131  |   -1.53 2964 |   -0.25 1907 |  -17.44 2953 |  Missouri St.
2775  Nassim Mashhour           =  -1.78      410  |   +0.27 1415 |   -2.05 3164 |  -18.02 2971 |  Oakland
2776  Dylan Warlick             =  -1.79      386  |   -0.31 2019 |   -1.47 2977 |  -15.78 2882 |  Weber St.
2777  Akira Jacobs              =  -1.79      217  |   -0.48 2160 |   -1.31 2881 |   -1.75 1737 |  Fordham
2778  Jaxon Olvera              =  -1.79      347  |   -0.71 2380 |   -1.08 2723 |   -8.15 2348 |  Portland
2779  Jayden Joseph             =  -1.79      154  |   -1.37 2879 |   -0.42 2118 |  -21.60 3090 |  Florida A&M
2780  Ben Eisendrath            =  -1.79      260  |   -1.15 2759 |   -0.64 2339 |  -11.51 2627 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Isaac Johnson             =  -1.80      153  |   -1.35 2866 |   -0.44 2141 |   -9.37 2461 |  Manhattan
2782  Adam Boyd                 =  -1.80      250  |   -1.13 2736 |   -0.67 2369 |   -4.18 1991 |  Louisiana Tech
2783  Anastasios Rozakeas       =  -1.80      161  |   -2.01 3125 |   +0.21 1411 |  -16.97 2941 |  Mount St. Mary's
2784  Oliver Sassella           =  -1.80       93  |   -1.29 2837 |   -0.51 2211 |  -15.48 2863 |  Iona
2785  Atuka Bakhtadze           =  -1.80      195  |   -0.49 2172 |   -1.31 2883 |   -5.61 2113 |  Kansas City
2786  Xavier Spencer            =  -1.81      267  |   -1.60 2999 |   -0.21 1866 |  -10.66 2560 |  Lindenwood
2787  Dionte Neal               =  -1.81      304  |   -0.42 2114 |   -1.38 2930 |  -10.93 2591 |  UNC Greensboro
2788  Jayden Thomas             =  -1.81      165  |   -0.34 2040 |   -1.47 2976 |  -21.24 3080 |  UIW
2789  Greyson Uelmen            =  -1.81      330  |   +0.07 1620 |   -1.89 3127 |  -10.29 2535 |  UNI
2790  Cam Ryans                 =  -1.82      255  |   -1.25 2814 |   -0.57 2280 |  -10.67 2562 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Bradley Ballinger         =  -1.82       92  |   -0.25 1948 |   -1.57 3018 |  -18.01 2970 |  New Haven
2792  Jahni Summers             =  -1.82      312  |   -0.76 2425 |   -1.06 2709 |   -5.75 2132 |  South Dakota
2793  Greg Grays Jr.            =  -1.83      120  |   -0.88 2530 |   -0.95 2622 |  -21.14 3077 |  Detroit Mercy
2794  Ky Pernell                =  -1.83      112  |   -0.16 1865 |   -1.67 3056 |   -0.75 1640 |  Texas St.
2795  Kingston McKoy            =  -1.83      242  |   -1.42 2900 |   -0.41 2106 |   -9.60 2474 |  Colgate
2796  Collin Tanner             =  -1.83      124  |   -1.20 2782 |   -0.64 2338 |   -8.05 2337 |  Richmond
2797  Ahmad Torrence            =  -1.83      130  |   -1.54 2966 |   -0.29 1957 |  -20.67 3064 |  Norfolk St.
2798  JaJuan Nicholls           =  -1.83      203  |   -1.47 2930 |   -0.37 2046 |  -15.39 2859 |  Southern Utah
2799  Dante Kearse              =  -1.84      226  |   -0.42 2106 |   -1.41 2954 |  -11.85 2654 |  Queens (NC)
2800  William Kassi             =  -1.84      149  |   -0.17 1873 |   -1.67 3057 |  -23.38 3124 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Zion Pipkin               =  -1.84      237  |   -1.46 2922 |   -0.38 2065 |  -10.59 2553 |  Sam Houston
2802  Haki Muhammad II          =  -1.84       91  |   -0.56 2243 |   -1.29 2867 |  -26.93 3186 |  Southeastern La.
2803  Marcus Hall               =  -1.84      385  |   +0.15 1539 |   -1.99 3149 |   -7.11 2242 |  Green Bay
2804  Dan Civello               =  -1.85      142  |   +0.05 1643 |   -1.90 3132 |  -11.66 2638 |  Dartmouth
2805  Isaiah Dorceus            =  -1.85      159  |   -1.30 2847 |   -0.55 2256 |  -18.85 3005 |  Milwaukee
2806  Ace Flagg                 =  -1.85      339  |   -1.55 2971 |   -0.30 1964 |  -10.50 2545 |  Maine
2807  Max Gaspa                 =  -1.85      230  |   -1.36 2875 |   -0.49 2194 |   -8.52 2374 |  Bradley
2808  Trey Perry                =  -1.86      324  |   -1.33 2860 |   -0.53 2227 |   -8.14 2346 |  Coastal Carolina
2809  Cole Edelen               =  -1.86      140  |   -1.85 3089 |   -0.00 1662 |   -4.58 2020 |  Fairfield
2810  Justas Stonkus            =  -1.86      279  |   -0.59 2270 |   -1.27 2855 |   -7.32 2269 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Cameron McNamee           =  -1.86      234  |   +0.57 1098 |   -2.43 3207 |   -7.69 2302 |  Dartmouth
2812  Jaylen Cross              =  -1.86      301  |   -1.14 2751 |   -0.72 2412 |   -7.42 2278 |  Coastal Carolina
2813  Mason Porter-Brown        =  -1.86      186  |   -1.32 2851 |   -0.54 2249 |   -8.17 2351 |  Fla. Atlantic
2814  Sadiku Ibine Ayo          =  -1.86      216  |   -0.75 2423 |   -1.11 2745 |   -8.54 2377 |  Iona
2815  Wyatt Nausadis            =  -1.87      235  |   -1.30 2845 |   -0.57 2279 |   -7.67 2300 |  American
2816  Jasteven Walker           =  -1.87      134  |   -1.71 3045 |   -0.16 1820 |  -24.86 3152 |  Alabama St.
2817  Josh Smith                =  -1.87      137  |   -0.60 2274 |   -1.28 2861 |   -4.22 1993 |  Duquesne
2818  Campbell Blogg            =  -1.88       98  |   -2.35 3190 |   +0.47 1123 |  -21.43 3086 |  Northern Colo.
2819  Xavier Abreu              =  -1.88      242  |   -0.74 2408 |   -1.14 2774 |   -4.67 2027 |  Col. of Charleston
2820  Caleb Crawford            =  -1.88      191  |   -0.49 2174 |   -1.39 2936 |  -11.73 2646 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Kevin McCarthy            =  -1.88      186  |   -0.20 1901 |   -1.69 3061 |  -14.37 2815 |  Army West Point
2822  Wilguens Junior Exacte    =  -1.88      355  |   -0.98 2628 |   -0.90 2580 |  -14.22 2806 |  Mount St. Mary's
2823  Andrew Crawford           =  -1.88      274  |   -1.02 2658 |   -0.87 2549 |  -13.44 2749 |  Northern Colo.
2824  Isaiah Griffin            =  -1.89      287  |   -0.80 2462 |   -1.09 2729 |  -22.99 3116 |  UMES
2825  Chol Machot               =  -1.89      142  |   -1.59 2988 |   -0.30 1966 |   -1.71 1732 |  Georgetown
2826  Aidan Losiewicz           =  -1.89      147  |   -0.32 2023 |   -1.58 3024 |  -14.15 2802 |  New Haven
2827  Ezenwa Nwakamma           =  -1.90      168  |   -0.54 2229 |   -1.36 2910 |  -14.97 2842 |  LSU New Orleans
2828  Luke Soden                =  -1.90      273  |   +0.04 1658 |   -1.94 3137 |  -13.83 2782 |  Bucknell
2829  Jordyn Buchanan           =  -1.91      199  |   -1.65 3017 |   -0.25 1912 |   -7.43 2279 |  East Carolina
2830  Meechie White             =  -1.91      178  |   -1.06 2687 |   -0.85 2526 |   -9.67 2480 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Daylon Dickerson          =  -1.91      225  |   -0.90 2544 |   -1.02 2674 |   -9.69 2482 |  West Florida
2832  Ty Francis                =  -1.92      318  |   -2.10 3150 |   +0.19 1433 |  -11.09 2602 |  Le Moyne
2833  Omer Hamama               =  -1.92      153  |   -0.78 2441 |   -1.14 2771 |  -14.87 2837 |  Eastern Ky.
2834  Justin McCarter           =  -1.93      202  |   -0.27 1968 |   -1.66 3051 |  -11.77 2647 |  Eastern Ky.
2835  Clarence Payia            =  -1.93      109  |   -0.91 2551 |   -1.02 2679 |  -16.55 2918 |  Green Bay
2836  Elijah Crispin            =  -1.93      122  |   -2.11 3155 |   +0.18 1436 |  -20.58 3062 |  Bryant
2837  Trey Simpson              =  -1.93      134  |   -1.60 3002 |   -0.33 1997 |   -9.82 2496 |  Kennesaw St.
2838  Jeremy Nyakundi           =  -1.94      104  |   -1.52 2957 |   -0.42 2110 |  -35.08 3229 |  Ark.-Pine Bluff
2839  Zion Wilburn              =  -1.94      153  |   -0.97 2615 |   -0.97 2639 |   -6.88 2225 |  Georgia St.
2840  K'Jei Parker              =  -1.95      180  |   -1.63 3008 |   -0.32 1992 |   -9.75 2486 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Micah Davis               =  -1.95       99  |   -0.94 2584 |   -1.02 2678 |  -28.31 3196 |  Winthrop
2842  Riley Fox                 =  -1.96      325  |   -1.48 2935 |   -0.48 2178 |   -9.21 2442 |  Yale
2843  David Burnett             =  -1.96      303  |   -1.03 2673 |   -0.92 2601 |  -11.33 2614 |  Navy
2844  Stephaun Walker           =  -1.96      240  |   -1.19 2778 |   -0.77 2465 |   -9.88 2501 |  Alabama A&M
2845  Dywane Chess              =  -1.96      263  |   -0.97 2619 |   -0.99 2652 |   -6.84 2220 |  Marist
2846  Jael Martin               =  -1.97      215  |   -1.02 2660 |   -0.95 2629 |   -8.63 2386 |  CSUN
2847  Andrew Nagy               =  -1.97      257  |   -0.14 1833 |   -1.83 3108 |  -13.12 2736 |  North Dakota St.
2848  Cam Amboree               =  -1.98      199  |   +0.27 1416 |   -2.24 3190 |  -24.49 3144 |  Southern U.
2849  Rocco Lamuno              =  -1.98      322  |   -1.24 2811 |   -0.74 2433 |  -13.71 2773 |  Bucknell
2850  Caleb Cameron             =  -1.99      348  |   -1.02 2654 |   -0.97 2640 |  -24.39 3143 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Isaiah Barganier          =  -1.99      146  |   -1.68 3027 |   -0.31 1981 |  -25.44 3163 |  Alabama St.
2852  Jaden Vance               =  -1.99      135  |   -0.35 2048 |   -1.64 3040 |  -15.73 2880 |  UC San Diego
2853  Christian Matos           =  -1.99      136  |   -0.75 2419 |   -1.24 2837 |   -7.70 2303 |  Chattanooga
2854  Levi Beckwith             =  -2.00      220  |   -1.48 2941 |   -0.51 2212 |  -25.96 3172 |  UMES
2855  Will Fowler               =  -2.00      168  |   -1.82 3075 |   -0.18 1847 |  -18.29 2981 |  Canisius
2856  Kyle Morgan               =  -2.00      250  |   -0.82 2478 |   -1.19 2803 |  -13.94 2792 |  Winthrop
2857  Duor Duor                 =  -2.01      236  |   -1.14 2750 |   -0.87 2553 |  -18.69 3000 |  N.C. Central
2858  Rayzhon Bergersen         =  -2.01      160  |   -1.52 2956 |   -0.49 2195 |   +0.17 1567 |  Boise St.
2859  Brandon McCreesh          =  -2.02      330  |   -1.56 2973 |   -0.46 2155 |  -19.27 3015 |  UIW
2860  Tuscan Onuoha             =  -2.02      106  |   -1.73 3052 |   -0.29 1956 |  -29.08 3204 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Nasir Washington          =  -2.02       90  |   -1.17 2766 |   -0.86 2535 |  -30.24 3216 |  Rider
2862  Cameron Simpson           =  -2.02      148  |   -0.94 2594 |   -1.08 2719 |  -19.94 3039 |  Nicholls
2863  Daniel Michelini-Jackson  =  -2.02      250  |   -0.76 2424 |   -1.27 2857 |  -11.38 2618 |  A&M-Corpus Christi
2864  Jalen StClair             =  -2.03      146  |   -1.60 3001 |   -0.42 2119 |  -11.22 2608 |  Delaware St.
2865  Brock Scholl              =  -2.03      109  |   -1.06 2686 |   -0.97 2641 |  -22.07 3100 |  Omaha
2866  Justin Redmond            =  -2.03      273  |   -0.69 2367 |   -1.34 2898 |  -17.54 2957 |  West Ga.
2867  Daniel Thomas             =  -2.03      313  |   -0.98 2627 |   -1.05 2700 |  -11.01 2596 |  UNC Asheville
2868  DaJohn Craig              =  -2.03      129  |   -1.27 2823 |   -0.77 2457 |  -14.99 2843 |  Coastal Carolina
2869  Qadir Martin              =  -2.04      168  |   -0.68 2359 |   -1.36 2911 |   -8.31 2358 |  Fairfield
2870  Cristian Sanon            =  -2.04      323  |   -1.15 2758 |   -0.89 2565 |  -16.95 2940 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Kaden Brown               =  -2.04      300  |   -1.97 3118 |   -0.07 1735 |  -12.80 2713 |  Southern Ind.
2872  Quaran McPherson          =  -2.04      183  |   -1.14 2752 |   -0.90 2582 |  -18.87 3007 |  ULM
2873  Vasean Allette            =  -2.05      246  |   -1.17 2771 |   -0.88 2559 |  -16.08 2894 |  LIU
2874  Jamie Phillips Jr.        =  -2.06      319  |   +0.35 1326 |   -2.40 3206 |  -15.10 2847 |  Jacksonville
2875  Tameron Ferguson          =  -2.06      361  |   -0.06 1758 |   -2.00 3151 |   +2.17 1379 |  Arkansas St.
2876  Doyel Cockrill III        =  -2.06      311  |   -0.91 2553 |   -1.16 2781 |  -14.28 2808 |  Nicholls
2877  Nathan Amoran             =  -2.06      246  |   -1.78 3061 |   -0.28 1949 |  -15.71 2879 |  Idaho St.
2878  Keith Richard             =  -2.07      298  |   -1.93 3111 |   -0.14 1799 |  -11.94 2662 |  Morgan St.
2879  Jayden Moore              =  -2.07      221  |   -1.66 3019 |   -0.42 2111 |   -8.14 2347 |  North Dakota
2880  Emmett Marquardt          =  -2.07      283  |   -1.50 2948 |   -0.57 2286 |  -14.04 2796 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Sean Morgan               =  -2.07      159  |   -0.63 2313 |   -1.44 2970 |  -27.27 3190 |  Stetson
2882  Cham Okey                 =  -2.08      238  |   -0.68 2350 |   -1.41 2945 |  -13.69 2771 |  LSU New Orleans
2883  Xinyi Li                  =  -2.09      119  |   -1.11 2722 |   -0.98 2648 |  -23.52 3129 |  LIU
2884  Ta'Zir Smith              =  -2.09      276  |   -1.88 3097 |   -0.20 1861 |  -13.06 2730 |  Robert Morris
2885  Kaleb Myers               =  -2.09       96  |   -1.60 2998 |   -0.49 2190 |  -21.14 3078 |  New Hampshire
2886  Redd Thompson Jr.         =  -2.09      402  |   -1.13 2735 |   -0.96 2635 |  -13.63 2765 |  Mount St. Mary's
2887  Gustav Knudsen            =  -2.09      307  |   -1.67 3024 |   -0.42 2123 |   -0.52 1621 |  San Francisco
2888  Diego Roman               =  -2.10      217  |   -1.54 2965 |   -0.56 2271 |   -7.24 2258 |  South Alabama
2889  Emil Skytta               =  -2.10      142  |   -1.80 3066 |   -0.30 1965 |  -12.97 2723 |  Portland St.
2890  Ja'Caiden Cone            =  -2.10      123  |   -0.79 2455 |   -1.31 2878 |  -16.01 2891 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  KJ Tenner                 =  -2.10      344  |   -0.56 2247 |   -1.54 3010 |   -7.33 2271 |  UTSA
2892  Darren Williams           =  -2.11      241  |   -1.58 2980 |   -0.53 2230 |   -8.91 2421 |  FGCU
2893  Damone King               =  -2.11      247  |   -0.72 2388 |   -1.39 2935 |  -11.42 2622 |  Eastern Ky.
2894  Tre Norman                =  -2.11      327  |   -0.71 2384 |   -1.40 2940 |  -16.58 2921 |  Milwaukee
2895  Ja'Corey Robinson         =  -2.11      214  |   -1.98 3123 |   -0.13 1792 |  -13.52 2758 |  Radford
2896  Jordan Wright             =  -2.11      101  |   -1.92 3108 |   -0.19 1851 |  -12.62 2700 |  Eastern Mich.
2897  Caleb Middleton           =  -2.11      168  |   +0.27 1413 |   -2.38 3203 |  -13.73 2774 |  Coastal Carolina
2898  KJ Greene                 =  -2.11      393  |   -0.69 2371 |   -1.42 2957 |   -2.00 1761 |  Tulane
2899  Chris Arias               =  -2.12      251  |   -0.40 2089 |   -1.71 3065 |  -10.17 2525 |  Wofford
2900  Rajan Roberts             =  -2.12      158  |   -0.68 2356 |   -1.44 2967 |   -4.12 1983 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Aaron Bliss               =  -2.12      114  |   -0.48 2159 |   -1.65 3045 |  -20.37 3057 |  Utah Tech
2902  Marquintez Dixon          =  -2.12      148  |   -1.12 2732 |   -1.01 2669 |  -24.82 3150 |  Alabama St.
2903  Mason Blackwood           =  -2.13      162  |   -0.79 2450 |   -1.34 2897 |   -5.35 2084 |  St. Bonaventure
2904  Gio Sanford               =  -2.13      197  |   -2.06 3138 |   -0.07 1733 |  -17.22 2948 |  Southeastern La.
2905  Danilo Jovanovich         =  -2.13      370  |   +0.17 1520 |   -2.30 3196 |  -16.01 2892 |  Milwaukee
2906  Andre Wright Jr.          =  -2.13      399  |   -0.63 2311 |   -1.50 2988 |   -6.73 2210 |  Campbell
2907  Connor Dick               =  -2.13      104  |   -1.63 3012 |   -0.50 2205 |  -24.25 3140 |  Montana
2908  Anthony Igiede            =  -2.13      349  |   -0.17 1877 |   -1.96 3143 |   -8.59 2383 |  Southern Miss.
2909  Amont'e Allen-Johnson     =  -2.14      326  |   -0.40 2088 |   -1.74 3078 |  -10.80 2575 |  USC Upstate
2910  Jaylen Wharton            =  -2.14      127  |   -1.01 2646 |   -1.13 2762 |  -30.07 3212 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Saxby Sunderland          =  -2.15      244  |   -0.96 2610 |   -1.19 2806 |  -26.68 3179 |  Alcorn
2912  Dylan Veillette           =  -2.15      110  |   -1.01 2647 |   -1.14 2773 |  -19.54 3023 |  Merrimack
2913  Jaden Zimmerman           =  -2.15      155  |   -0.61 2291 |   -1.54 3009 |   -3.92 1962 |  Grand Canyon
2914  Dom Clay                  =  -2.16      177  |   -2.21 3173 |   +0.05 1594 |  -14.44 2818 |  Lindenwood
2915  Jess Esso Essis           =  -2.16      274  |   -1.61 3004 |   -0.55 2258 |  -13.38 2745 |  Cal Poly
2916  Raysean Johnson           =  -2.17      143  |   -1.48 2934 |   -0.69 2385 |  -18.64 2998 |  FDU
2917  Kenneth Chime             =  -2.17      271  |   -0.53 2213 |   -1.64 3044 |  -18.79 3002 |  West Ga.
2918  Miles Rose                =  -2.18      187  |   +0.44 1244 |   -2.62 3227 |  -11.89 2658 |  UAlbany
2919  Raphel Laurent            =  -2.18      278  |   -1.32 2852 |   -0.87 2547 |  -11.35 2615 |  Central Conn. St.
2920  Nick Richart              =  -2.18      137  |   -0.85 2501 |   -1.34 2896 |  -12.23 2680 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Aleksa Ristic             =  -2.18      167  |   -0.75 2421 |   -1.44 2966 |  -10.44 2542 |  Belmont
2922  Andrej Acimovic           =  -2.19      219  |   -0.73 2397 |   -1.46 2973 |  -13.70 2772 |  Missouri St.
2923  Roman Miller              =  -2.19      126  |   -0.70 2376 |   -1.49 2981 |  -28.57 3198 |  Stetson
2924  Jacob Wassler             =  -2.19      279  |   -0.29 1991 |   -1.90 3133 |  -11.64 2636 |  Bellarmine
2925  Ty Bevins                 =  -2.19      303  |   -0.29 2000 |   -1.90 3131 |  -17.69 2962 |  Rider
2926  Christian Jones           =  -2.20      370  |   -0.83 2482 |   -1.37 2923 |   -4.54 2015 |  UMass Lowell
2927  Keziah Ekissi             =  -2.20      234  |   -1.01 2645 |   -1.19 2809 |   -7.62 2297 |  CSUN
2928  Isaiah Coleman            =  -2.21      189  |   +0.02 1673 |   -2.23 3188 |  -10.57 2550 |  UTSA
2929  Daeshun Ruffin            =  -2.21      215  |   -2.14 3157 |   -0.08 1739 |  -28.16 3195 |  Jackson St.
2930  Jamari Piercy             =  -2.21      245  |   -1.84 3081 |   -0.38 2054 |  -19.61 3025 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Mark Lavrenov             =  -2.22      241  |   -1.97 3120 |   -0.25 1906 |  -12.12 2669 |  New Mexico St.
2932  Ethan Blackmon            =  -2.22      126  |   -1.74 3056 |   -0.48 2179 |  -13.01 2727 |  Louisiana Tech
2933  Brett Wright              =  -2.22      191  |   -0.40 2087 |   -1.82 3104 |  -13.04 2729 |  Long Beach St.
2934  Myles Parker              =  -2.23      152  |   -2.08 3145 |   -0.14 1812 |  -10.74 2568 |  Marist
2935  Mason Abittan             =  -2.23      294  |   -0.57 2252 |   -1.66 3052 |  -15.53 2865 |  Weber St.
2936  Davis Bynum               =  -2.23      149  |   -1.68 3031 |   -0.55 2259 |  -26.26 3176 |  Prairie View
2937  Warren Marshall IV        =  -2.23      293  |   -0.42 2112 |   -1.81 3096 |  -18.86 3006 |  Oakland
2938  Darius Lopes              =  -2.23      310  |   -1.86 3093 |   -0.37 2048 |  -11.23 2609 |  Maine
2939  Iker Garmendia            =  -2.24      167  |   -1.55 2970 |   -0.69 2381 |  -13.09 2732 |  Elon
2940  Justyn Fernandez          =  -2.24      243  |   -1.51 2952 |   -0.73 2423 |   -5.58 2106 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Cameron Johnson           =  -2.24      281  |   -2.33 3187 |   +0.09 1541 |  -16.08 2896 |  Mercyhurst
2942  Yakhya Diop               =  -2.24      266  |   -1.59 2994 |   -0.65 2348 |  -14.31 2811 |  Mount St. Mary's
2943  Jonas Zilinskas           =  -2.24      137  |   -0.92 2565 |   -1.32 2888 |  -13.87 2786 |  California Baptist
2944  Seth Hubbard              =  -2.24      295  |   -0.94 2587 |   -1.30 2872 |  -13.42 2748 |  Hampton
2945  Kam Wylie                 =  -2.24      144  |   -1.29 2836 |   -0.96 2630 |  -23.21 3120 |  Rider
2946  Jacob Daniels             =  -2.24      283  |   -0.53 2209 |   -1.72 3066 |   -9.38 2462 |  Wofford
2947  Jalen Carruth             =  -2.25      105  |   -0.12 1814 |   -2.13 3174 |  -19.22 3013 |  Alabama A&M
2948  Rocco Awad                =  -2.26      230  |   -2.68 3215 |   +0.42 1171 |  -17.00 2942 |  NJIT
2949  Coen Collier              =  -2.26      180  |   -2.20 3172 |   -0.06 1715 |  -14.72 2830 |  USC Upstate
2950  Jhace Johnson             =  -2.26      234  |   -1.73 3053 |   -0.53 2232 |  -13.68 2770 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Spence Sims               =  -2.26      386  |   -0.09 1793 |   -2.17 3182 |  -11.39 2620 |  Winthrop
2952  Tyler Ringgold            =  -2.26      289  |   -0.21 1913 |   -2.06 3165 |   -4.19 1992 |  Tulane
2953  JJ Starling               =  -2.27      280  |   -1.52 2955 |   -0.76 2452 |   -8.80 2408 |  Buffalo
2954  Macarhy Morris            =  -2.28      332  |   -0.95 2604 |   -1.32 2885 |  -15.42 2860 |  Idaho St.
2955  Jalen Griffith            =  -2.28      161  |   -1.49 2945 |   -0.79 2482 |  -19.71 3028 |  Eastern Wash.
2956  Mike Williams             =  -2.28      295  |   -2.28 3183 |   -0.00 1661 |  -25.07 3158 |  Jackson St.
2957  Daniel Johnson            =  -2.28      258  |   -0.87 2523 |   -1.41 2949 |  -19.53 3022 |  Bethune-Cookman
2958  Marsai Mason              =  -2.28      211  |   -2.49 3201 |   +0.21 1405 |  -13.81 2781 |  Lindenwood
2959  Julius Gizzi              =  -2.28      170  |   -0.91 2561 |   -1.37 2922 |  -17.03 2943 |  Bellarmine
2960  Anthony Breland           =  -2.29      184  |   -1.02 2655 |   -1.27 2856 |  -18.31 2982 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Baasil Saunders           =  -2.29      239  |   -2.26 3180 |   -0.02 1682 |  -19.94 3037 |  Coppin St.
2962  Latif Diouf               =  -2.29      207  |   -0.56 2245 |   -1.73 3071 |   -8.21 2356 |  Kent St.
2963  Brady Loughlin            =  -2.29      292  |   -1.45 2912 |   -0.85 2523 |   -6.44 2186 |  Brown
2964  Taj Bryant                =  -2.29      259  |   -2.83 3226 |   +0.54 1037 |  -21.09 3073 |  Wagner
2965  Sayed Sayed               =  -2.29      142  |   -2.57 3207 |   +0.27 1344 |  -24.55 3145 |  Texas Southern
2966  Jack Sullivan             =  -2.30      259  |   -1.04 2678 |   -1.25 2845 |  -11.67 2639 |  Yale
2967  Jamyron Keller            =  -2.30      239  |   -1.89 3100 |   -0.41 2102 |  -11.37 2617 |  Louisiana
2968  Tanner Cuff               =  -2.30      176  |   -1.21 2788 |   -1.10 2740 |   -4.99 2058 |  Hawaii
2969  Jakai Sanders             =  -2.30      209  |   -1.58 2984 |   -0.72 2414 |  -18.55 2994 |  Monmouth
2970  Terrence Hampton Jr.      =  -2.31      180  |   -1.46 2925 |   -0.85 2525 |  -25.45 3164 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Hunter Adam               =  -2.31      384  |   -1.03 2674 |   -1.28 2860 |   -8.68 2393 |  Portland
2972  Cayden Ward               =  -2.32      180  |   -0.43 2115 |   -1.89 3128 |  -18.75 3001 |  Cal Poly
2973  DJ Davis                  =  -2.33      173  |   -1.12 2734 |   -1.21 2814 |  -27.14 3189 |  Jackson St.
2974  AJ Dixon                  =  -2.33      113  |   -1.03 2667 |   -1.30 2874 |  -16.65 2926 |  Utah Valley
2975  Petar Ivancic             =  -2.34      118  |   -1.73 3051 |   -0.61 2318 |  -10.13 2519 |  CSU Bakersfield
2976  Kyrell Shaw               =  -2.34      143  |   -0.64 2318 |   -1.70 3064 |  -20.20 3049 |  Morehead St.
2977  Brendan Johnson           =  -2.34      403  |   -1.38 2882 |   -0.97 2637 |  -18.47 2993 |  Coppin St.
2978  Jamias Ferere             =  -2.34      190  |   +0.41 1273 |   -2.75 3234 |  -20.00 3041 |  Gardner-Webb
2979  Kameron Tinsley           =  -2.35      289  |   -0.72 2387 |   -1.63 3036 |   -5.90 2147 |  IU Indy
2980  Hussain Williams          =  -2.36      218  |   -0.99 2632 |   -1.37 2925 |  -19.85 3034 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Tybo Bailey               =  -2.37      197  |   -1.28 2831 |   -1.08 2725 |  -16.69 2930 |  Southeastern La.
2982  Elijah Mitchell           =  -2.37      254  |   -1.52 2960 |   -0.85 2530 |  -23.47 3126 |  Prairie View
2983  Jaxson Whitaker           =  -2.38      295  |   +0.02 1681 |   -2.40 3205 |  -12.17 2672 |  Central Mich.
2984  Josh Ibukunoluwa          =  -2.38      141  |   -2.07 3144 |   -0.31 1973 |  -15.70 2876 |  Bradley
2985  Olavi Suutela             =  -2.38      135  |   -0.66 2336 |   -1.72 3070 |  -16.00 2889 |  UC San Diego
2986  Shay Stephens             =  -2.38      254  |   -0.95 2605 |   -1.43 2963 |  -15.36 2858 |  Western Ill.
2987  Jake Lemelman             =  -2.38      408  |   -0.85 2503 |   -1.54 3006 |  -14.51 2821 |  Mercyhurst
2988  Kieran Mullen             =  -2.39      161  |   -2.06 3139 |   -0.32 1995 |  -10.90 2585 |  Fla. Atlantic
2989  Jozohn Price              =  -2.39      129  |   -0.74 2406 |   -1.65 3050 |  -26.75 3183 |  N.C. Central
2990  Alfred Worrell Jr.        =  -2.39      332  |   -1.45 2915 |   -0.94 2619 |  -12.90 2718 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Tyler Jones               =  -2.39      411  |   -2.26 3178 |   -0.13 1796 |  -10.12 2518 |  UAlbany
2992  Damien King               =  -2.40      200  |   -1.99 3124 |   -0.40 2093 |  -17.62 2959 |  Le Moyne
2993  Favour Aire               =  -2.40      108  |   -1.76 3057 |   -0.64 2340 |  -30.71 3217 |  Coppin St.
2994  Miles Webb                =  -2.40      273  |   -0.78 2440 |   -1.62 3033 |  -12.90 2719 |  USC Upstate
2995  Jaylin Payne              =  -2.41      106  |   -1.45 2916 |   -0.96 2632 |  -12.77 2710 |  FIU
2996  Luke Kearney              =  -2.42      147  |   -0.48 2161 |   -1.94 3138 |  -16.64 2924 |  Portland St.
2997  Derrian Ford              =  -2.43      327  |   -0.42 2103 |   -2.01 3156 |   -5.86 2145 |  Temple
2998  Cole Farrell              =  -2.43      231  |   -1.68 3030 |   -0.76 2446 |  -13.66 2769 |  Niagara
2999  Jinwoo Kim                =  -2.44      335  |   -0.91 2554 |   -1.54 3005 |  -11.68 2640 |  Navy
3000  Mike Loughnane            =  -2.45      370  |   -0.73 2395 |   -1.72 3067 |   -6.59 2197 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Justin Page               =  -2.45      225  |   +0.08 1615 |   -2.53 3221 |  -25.67 3167 |  Southern U.
3002  Trey Brown                =  -2.46      288  |   -2.15 3161 |   -0.31 1970 |  -19.71 3029 |  N.C. Central
3003  Justin Jones              =  -2.46      256  |   -2.20 3171 |   -0.26 1921 |  -19.39 3018 |  Norfolk St.
3004  Devon Malcolm             =  -2.46      140  |   -3.33 3242 |   +0.88  728 |  -14.95 2840 |  UC Riverside
3005  Will Gerdes               =  -2.46      128  |   -1.11 2723 |   -1.35 2907 |  -19.91 3036 |  UNI
3006  Jaiden Feroah             =  -2.46      323  |   -1.67 3025 |   -0.79 2476 |  -16.17 2902 |  Southern Utah
3007  Ryan Pettis               =  -2.47      164  |   -2.05 3136 |   -0.41 2103 |  -25.07 3156 |  Wagner
3008  Manning Shareef           =  -2.48      179  |   -1.17 2769 |   -1.30 2875 |  -17.38 2952 |  Northern Colo.
3009  Pearse McGuinn            =  -2.48      106  |   -0.24 1938 |   -2.25 3191 |  -25.72 3169 |  Stonehill
3010  Elijah Hernandez          =  -2.48      125  |   -1.89 3098 |   -0.60 2309 |  -41.25 3242 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Jackson Seastrunk         =  -2.49      116  |   -0.81 2471 |   -1.68 3060 |  -18.35 2984 |  Bradley
3012  Jordan Muller             =  -2.50      314  |   -0.48 2163 |   -2.02 3157 |   -7.72 2306 |  California Baptist
3013  Nick Jones                =  -2.50      218  |   -0.90 2546 |   -1.60 3029 |  -16.12 2901 |  LSU New Orleans
3014  Ayden Carter              =  -2.50      224  |   -0.42 2105 |   -2.08 3167 |  -18.80 3003 |  Detroit Mercy
3015  Camden Thompson           =  -2.50      213  |   -0.98 2626 |   -1.52 2998 |  -22.56 3111 |  Oakland
3016  John St. Germain III      =  -2.50      139  |   -2.07 3143 |   -0.43 2127 |  -20.79 3067 |  Holy Cross
3017  Josiah Coleman            =  -2.50      290  |   -3.63 3245 |   +1.13  526 |   -9.80 2495 |  New Hampshire
3018  Devin Dinkins             =  -2.51      150  |   -1.60 2997 |   -0.91 2591 |  -11.42 2621 |  Delaware
3019  U-Mier Graham             =  -2.52      337  |   -1.93 3109 |   -0.59 2304 |  -12.11 2667 |  UAlbany
3020  Deven Bates               =  -2.52       93  |   -1.21 2789 |   -1.31 2877 |  -18.92 3009 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Geon Hutchins             =  -2.52      193  |   -2.05 3135 |   -0.46 2163 |  -15.36 2857 |  UNI
3022  Michael Collins           =  -2.52      180  |   -0.64 2319 |   -1.88 3126 |   -7.29 2265 |  Lamar University
3023  Aaron Powell              =  -2.52      226  |   -1.81 3070 |   -0.71 2404 |  -18.16 2977 |  Weber St.
3024  Quron Elliott             =  -2.53      283  |   +0.04 1646 |   -2.57 3224 |   -8.70 2398 |  Manhattan
3025  Jamai Felt                =  -2.53      153  |   -1.63 3009 |   -0.90 2574 |  -15.12 2848 |  Little Rock
3026  Shelton Henton            =  -2.53      171  |   -0.97 2614 |   -1.56 3015 |  -11.45 2625 |  Lafayette
3027  Ace Valentine             =  -2.53      244  |   -0.93 2581 |   -1.60 3027 |  -16.76 2932 |  Robert Morris
3028  Tai Hamilton              =  -2.53      109  |   -1.91 3103 |   -0.63 2328 |  -23.98 3135 |  Winthrop
3029  Luke Jungers              =  -2.53      275  |   -1.64 3015 |   -0.89 2568 |   -8.59 2382 |  Iona
3030  Jayden Kelsey             =  -2.54      172  |   -1.18 2774 |   -1.36 2913 |  -11.54 2629 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Guzman Vasilic            =  -2.54      218  |   -0.90 2541 |   -1.64 3041 |  -16.40 2912 |  Cal Poly
3032  Riley Parker              =  -2.54      337  |   -1.59 2993 |   -0.95 2623 |  -10.18 2526 |  Portland
3033  Anton Safin               =  -2.54       97  |   -1.22 2799 |   -1.32 2886 |  -20.62 3063 |  California Baptist
3034  Aaron Hall                =  -2.54      100  |   -2.11 3154 |   -0.43 2131 |  -33.94 3227 |  Southern U.
3035  Justin Hinds              =  -2.55      158  |   -0.74 2414 |   -1.80 3094 |   -8.91 2422 |  Air Force
3036  Trenton Walters           =  -2.55       94  |   -1.81 3072 |   -0.74 2427 |  -26.76 3184 |  Niagara
3037  Cade Orness               =  -2.55      167  |   -2.17 3164 |   -0.38 2058 |  -20.37 3056 |  Mount St. Mary's
3038  Darius Livingston         =  -2.55      322  |   -2.22 3174 |   -0.33 2000 |  -14.80 2834 |  Robert Morris
3039  Adam Tokpah               =  -2.55      186  |   -2.64 3211 |   +0.08 1560 |  -30.83 3219 |  Alcorn
3040  Cahmai Crosby             =  -2.56      256  |   -1.47 2932 |   -1.09 2733 |  -16.80 2933 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Tanner Vogel              =  -2.56      220  |   -0.20 1898 |   -2.36 3199 |  -24.14 3138 |  Eastern Ill.
3042  Keith McKnight            =  -2.56      321  |   -0.68 2357 |   -1.88 3125 |   -9.11 2434 |  Quinnipiac
3043  Jo Van Buggenhout         =  -2.56       92  |   -1.53 2962 |   -1.04 2689 |  -21.61 3091 |  Sacred Heart
3044  DeAndre Williams          =  -2.56      376  |   -0.76 2433 |   -1.80 3093 |  -11.81 2650 |  Maine
3045  Kelcy Phipps              =  -2.57      259  |   -1.45 2918 |   -1.12 2752 |  -12.91 2720 |  UNC Asheville
3046  Matt Anglo                =  -2.58      172  |   -0.84 2497 |   -1.74 3074 |  -29.03 3203 |  Mississippi Val.
3047  Kedrick Osby              =  -2.58      255  |   -1.59 2990 |   -0.99 2651 |  -15.50 2864 |  LSU New Orleans
3048  Chandler Thomas           =  -2.58       99  |   -1.07 2693 |   -1.51 2995 |  -29.85 3211 |  N.C. Central
3049  Jovan Ristic              =  -2.58      278  |   -2.19 3169 |   -0.39 2076 |  -14.37 2816 |  UMBC
3050  Deandre Jones             =  -2.59      169  |   -1.68 3032 |   -0.91 2585 |  -20.97 3070 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Makoi Mabor Makoi         =  -2.59      241  |   -1.69 3038 |   -0.89 2569 |  -15.82 2883 |  Mercer
3052  Dyllan Thompson           =  -2.59      171  |   -0.10 1800 |   -2.48 3219 |  -21.68 3092 |  Weber St.
3053  B.J. Davis-Ray            =  -2.60      367  |   -1.86 3090 |   -0.74 2432 |   -9.06 2430 |  Northern Ky.
3054  Darrae Goodwin            =  -2.60      341  |   -1.67 3023 |   -0.94 2615 |  -20.05 3046 |  UIW
3055  Jason Kimbrough Jr.       =  -2.61      311  |   -0.60 2275 |   -2.01 3155 |  -21.17 3079 |  Texas Southern
3056  JJ Kelly                  =  -2.63      273  |   -1.21 2793 |   -1.41 2952 |  -10.80 2576 |  UTSA
3057  Paul McMillan IV          =  -2.63      270  |   -1.36 2870 |   -1.27 2858 |  -23.37 3123 |  Alabama St.
3058  Cornelius Robinson Jr.    =  -2.64      183  |   -1.69 3035 |   -0.95 2624 |  -19.42 3020 |  Hampton
3059  Andrew Austin             =  -2.64       98  |   -1.79 3065 |   -0.85 2527 |  -29.25 3205 |  Eastern Ill.
3060  Christian Valarezo        =  -2.65      162  |   -0.55 2235 |   -2.10 3170 |  -15.62 2870 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Angel Montas Jr.          =  -2.65      295  |   -0.84 2494 |   -1.82 3099 |   -9.83 2498 |  Toledo
3062  Jordan Pennick            =  -2.65      308  |   -1.14 2753 |   -1.51 2993 |  -10.21 2529 |  Navy
3063  Jeromy Davis              =  -2.65      259  |   -0.76 2427 |   -1.90 3130 |   -8.90 2420 |  Ga. Southern
3064  Jeremiah Kwarteng         =  -2.66      256  |   -1.70 3039 |   -0.96 2633 |  -15.61 2869 |  Morgan St.
3065  Caleb Williams            =  -2.66      253  |   -0.83 2491 |   -1.83 3106 |  -18.37 2986 |  Jacksonville
3066  Titas Sargiunas           =  -2.67      351  |   -0.80 2463 |   -1.87 3122 |  -12.59 2698 |  Lipscomb
3067  Tayeshawn Cunningham-Pemb =  -2.67      248  |   -1.43 2903 |   -1.25 2840 |  -10.39 2540 |  Quinnipiac
3068  Trevor Hennig             =  -2.68      221  |   -1.28 2832 |   -1.40 2938 |   -7.07 2241 |  ETSU
3069  KyeRon Lindsay-Martin     =  -2.69      157  |   -0.03 1731 |   -2.65 3229 |  -13.50 2753 |  UAB
3070  John Roland               =  -2.70      110  |   -1.23 2806 |   -1.46 2975 |  -23.27 3121 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Ewan Steele               =  -2.70      129  |   -2.14 3158 |   -0.56 2270 |  -25.34 3161 |  Stonehill
3072  Alex Montes               =  -2.70      157  |   -0.86 2514 |   -1.84 3112 |  -27.83 3194 |  Florida A&M
3073  Augustine Ekwe            =  -2.70      377  |   -2.01 3126 |   -0.69 2384 |  -16.70 2931 |  Weber St.
3074  Aaron Davis               =  -2.72      177  |   -2.17 3163 |   -0.55 2261 |  -19.19 3012 |  Hampton
3075  Victor Vanderstraeten     =  -2.72      411  |   -1.50 2947 |   -1.23 2828 |  -14.30 2810 |  NJIT
3076  Ibrahima Traore           =  -2.73      253  |   -2.19 3170 |   -0.54 2241 |  -14.05 2797 |  Morgan St.
3077  Roderick Williams Jr      =  -2.73      144  |   -1.22 2801 |   -1.51 2991 |  -15.48 2862 |  South Alabama
3078  Khalil Williams           =  -2.74      298  |   -1.58 2978 |   -1.16 2786 |  -13.03 2728 |  Le Moyne
3079  Daniel Ntambwe            =  -2.74      185  |   -1.80 3069 |   -0.94 2611 |  -20.04 3045 |  Eastern Ill.
3080  Royal Blue Smith          =  -2.74      130  |   -0.92 2570 |   -1.82 3103 |  -10.14 2521 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Dramane Camara            =  -2.75      245  |   -0.88 2527 |   -1.87 3123 |  -20.02 3043 |  Norfolk St.
3082  Antonio Baker Jr.         =  -2.75       96  |   -0.71 2379 |   -2.05 3163 |  -37.43 3234 |  Florida A&M
3083  Eddie Cooke III           =  -2.76      223  |   -3.11 3236 |   +0.36 1243 |  -17.13 2945 |  Robert Morris
3084  Jaden Smith               =  -2.76      163  |   -1.79 3064 |   -0.98 2645 |  -17.37 2950 |  Ball St.
3085  Carlos Lopez              =  -2.78       92  |   -0.79 2448 |   -1.99 3148 |  -25.54 3165 |  Hofstra
3086  Nigel Thomas              =  -2.79      130  |   -1.73 3049 |   -1.06 2708 |  -36.44 3232 |  Alcorn
3087  Max Ortega                =  -2.79      109  |   -1.73 3054 |   -1.06 2704 |  -25.24 3160 |  Loyola Maryland
3088  Jude Haigh                =  -2.79      143  |   -1.44 2909 |   -1.35 2906 |  -22.38 3107 |  Holy Cross
3089  Tyler Weaver              =  -2.79      133  |   -1.68 3028 |   -1.12 2751 |  -16.55 2919 |  Utah Valley
3090  Langston Reynolds         =  -2.80      328  |   -1.10 2717 |   -1.70 3062 |  -13.57 2761 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Armani Mighty             =  -2.81       95  |   -2.23 3175 |   -0.58 2294 |   -8.80 2410 |  Pittsburgh
3092  Jah-Mel Bruce             =  -2.81      185  |   -1.36 2873 |   -1.46 2972 |  -20.31 3051 |  Nicholls
3093  London Maiden             =  -2.82      216  |   -2.25 3176 |   -0.57 2282 |  -20.96 3069 |  Detroit Mercy
3094  Devon Arlington           =  -2.82      227  |   -2.44 3198 |   -0.38 2063 |  -16.21 2904 |  Stonehill
3095  Aris Rodriguez            =  -2.83      215  |   -1.46 2927 |   -1.37 2918 |  -15.62 2872 |  Utah Tech
3096  Kahlil Singleton          =  -2.87      302  |   -1.39 2889 |   -1.47 2978 |  -14.59 2822 |  LSU New Orleans
3097  Joshua DeCady             =  -2.87      285  |   -1.27 2824 |   -1.60 3028 |  -12.75 2707 |  Hofstra
3098  Joel Mokweza              =  -2.88       89  |   -0.62 2296 |   -2.26 3192 |  -40.52 3240 |  Florida A&M
3099  Rontavious Blackshear     =  -2.89      134  |   -1.56 2972 |   -1.34 2893 |  -20.34 3054 |  Niagara
3100  Chris Fields Jr.          =  -2.90      422  |   -0.57 2250 |   -2.33 3198 |  -19.83 3033 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Drey Carter               =  -2.90      204  |   -0.19 1896 |   -2.71 3233 |  -20.68 3065 |  North Ala.
3102  Devin Booker              =  -2.91      239  |   -1.25 2816 |   -1.66 3053 |  -12.62 2702 |  La Salle
3103  Mark Butler               =  -2.92      310  |   -1.27 2825 |   -1.65 3049 |  -20.36 3055 |  Rider
3104  Tyler Spratt              =  -2.93      259  |   -1.59 2987 |   -1.34 2899 |  -20.53 3060 |  Detroit Mercy
3105  Jayden Mott               =  -2.93      167  |   -1.98 3122 |   -0.95 2626 |  -19.68 3027 |  Central Conn. St.
3106  Tayshaun Wells            =  -2.94      214  |   -1.59 2992 |   -1.35 2904 |  -21.34 3081 |  Gardner-Webb
3107  Kendall Blue              =  -2.94      199  |   -0.49 2178 |   -2.45 3215 |   -7.00 2237 |  St. Thomas (MN)
3108  Willie Foster             =  -2.95      223  |   -1.57 2977 |   -1.37 2924 |  -16.09 2898 |  Northern Ky.
3109  Josiah Dunham             =  -2.96      200  |   -1.61 3003 |   -1.36 2909 |  -18.85 3004 |  Southern Ind.
3110  Keenan Garner             =  -2.96      308  |   -0.58 2265 |   -2.38 3201 |  -12.82 2715 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Denver Anglin             =  -2.97      343  |   -0.82 2477 |   -2.15 3179 |   -9.96 2509 |  Merrimack
3112  Zine Eddine Bedri         =  -2.97      156  |   -0.93 2577 |   -2.04 3159 |   -9.30 2452 |  San Jose St.
3113  Joel Cwik                 =  -2.97      198  |   -2.02 3129 |   -0.95 2628 |  -22.69 3112 |  Winthrop
3114  Xavier Istomin-Monroe     =  -2.99      148  |   -0.99 2633 |   -2.00 3150 |  -28.68 3199 |  Detroit Mercy
3115  Jaden Ellis               =  -3.00      132  |   -1.49 2944 |   -1.51 2990 |  -18.67 2999 |  Army West Point
3116  Jacoi Hutchinson          =  -3.00      319  |   -1.76 3058 |   -1.23 2832 |  -11.31 2612 |  Troy
3117  Khayri Dunn               =  -3.01      210  |   -0.58 2259 |   -2.43 3209 |  -17.48 2955 |  UNC Asheville
3118  Tory James Jr.            =  -3.01      220  |   -1.59 2989 |   -1.42 2958 |  -28.93 3202 |  Mississippi Val.
3119  Kehlin Farooq             =  -3.01      253  |   -0.57 2257 |   -2.44 3211 |  -23.90 3133 |  Texas Southern
3120  Jordan Skyers             =  -3.02      379  |   -1.39 2887 |   -1.63 3035 |  -17.59 2958 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Kaden Rickard             =  -3.03      141  |   -1.41 2896 |   -1.61 3030 |   -9.85 2499 |  Kennesaw St.
3122  Ken Walker                =  -3.03      173  |   -1.09 2713 |   -1.94 3136 |  -18.18 2978 |  Saint Peter's
3123  James Dyson-Merwe         =  -3.03       97  |   -1.29 2834 |   -1.74 3080 |  -23.05 3117 |  Evansville
3124  Tymias Williams           =  -3.04      370  |   -1.97 3119 |   -1.07 2713 |  -25.68 3168 |  Mississippi Val.
3125  Julien Smith              =  -3.04      121  |   -3.15 3238 |   +0.11 1517 |  -25.58 3166 |  Mount St. Mary's
3126  Sebastien Emenalo         =  -3.04      217  |   -1.95 3113 |   -1.10 2741 |  -18.08 2974 |  Loyola Maryland
3127  Caden Hawkins             =  -3.05       95  |   -1.24 2809 |   -1.81 3097 |  -18.63 2997 |  Southern Ill.
3128  Ryan Archey               =  -3.05      181  |   -1.26 2822 |   -1.79 3090 |  -23.48 3128 |  N.C. Central
3129  Chase Rawlins             =  -3.05      244  |   -2.16 3162 |   -0.90 2577 |   -5.38 2089 |  UC Davis
3130  Cortez Graham-Howard      =  -3.06      136  |   -1.68 3033 |   -1.38 2927 |  -28.85 3200 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Jayme Mitchell Jr.        =  -3.06      153  |   -2.77 3222 |   -0.29 1960 |  -22.13 3102 |  Hampton
3132  Noah Limol                =  -3.07      143  |   -1.88 3096 |   -1.18 2802 |  -24.08 3137 |  Mount St. Mary's
3133  Arman Madi                =  -3.08      120  |   -2.18 3168 |   -0.90 2579 |  -24.57 3147 |  Sacramento St.
3134  Devin Davenport           =  -3.09      133  |   -1.87 3094 |   -1.22 2824 |  -33.00 3224 |  Eastern Ill.
3135  Kobe Edwards              =  -3.10      117  |   -1.01 2653 |   -2.09 3168 |  -18.07 2973 |  Col. of Charleston
3136  Bobby Gardner             =  -3.11      347  |   -2.06 3140 |   -1.05 2699 |  -25.02 3155 |  UMES
3137  Alphonzo Billups III      =  -3.11      357  |   -1.16 2760 |   -1.95 3141 |   -7.48 2281 |  Longwood
3138  Gabe Pickens              =  -3.11      120  |   -1.46 2929 |   -1.65 3046 |  -22.48 3110 |  New Mexico St.
3139  Christian Richardson      =  -3.12      183  |   -0.98 2622 |   -2.14 3177 |  -37.56 3235 |  Alcorn
3140  Daveyon Lydner            =  -3.12      144  |   -1.80 3067 |   -1.32 2887 |  -26.74 3182 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Tyrell Bowles             =  -3.13      272  |   -2.50 3202 |   -0.63 2337 |  -17.67 2961 |  LIU
3142  Trent Edwards             =  -3.15      324  |   -3.00 3232 |   -0.14 1811 |  -14.65 2828 |  Morgan St.
3143  Rob Diaz III              =  -3.16      303  |   -1.09 2704 |   -2.07 3166 |  -14.20 2805 |  North Dakota St.
3144  Juaquin Dixon             =  -3.16      168  |   -2.33 3186 |   -0.84 2511 |  -24.33 3141 |  West Ga.
3145  Devin Ceaser              =  -3.17      225  |   -2.66 3214 |   -0.51 2210 |  -16.94 2939 |  UMBC
3146  John Kelly                =  -3.18      260  |   -2.62 3208 |   -0.56 2273 |  -18.92 3010 |  NJIT
3147  Calvin Sirmans            =  -3.18      297  |   -1.28 2827 |   -1.91 3134 |  -31.24 3221 |  Alcorn
3148  Godswill Erheriene        =  -3.19      317  |   -1.09 2711 |   -2.10 3171 |  -21.43 3087 |  UIW
3149  Lance Stone               =  -3.20      222  |   -1.56 2974 |   -1.63 3039 |  -22.24 3104 |  Detroit Mercy
3150  Armari Carraway           =  -3.22      139  |   -1.17 2768 |   -2.04 3161 |  -27.04 3188 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Khalil Farmer             =  -3.23      331  |   -1.36 2871 |   -1.87 3124 |  -19.94 3038 |  Rider
3152  Chase Dawson              =  -3.24      337  |   -0.77 2438 |   -2.47 3217 |  -14.06 2798 |  Morehead St.
3153  Zach Kraft                =  -3.25      258  |   -1.04 2676 |   -2.21 3187 |  -10.77 2570 |  North Dakota
3154  Tristen Wilson            =  -3.26      342  |   -2.26 3177 |   -1.00 2666 |  -15.67 2875 |  Holy Cross
3155  Nathan Ojukwu             =  -3.31      130  |   -1.01 2648 |   -2.30 3195 |  -25.99 3173 |  Northwestern St.
3156  Shaedon Simpson           =  -3.31      129  |   -2.11 3153 |   -1.21 2815 |  -23.92 3134 |  Saint Peter's
3157  DeAndre Craig             =  -3.33      307  |   -0.55 2238 |   -2.78 3235 |  -10.34 2537 |  Purdue Fort Wayne
3158  Marko Markovic            =  -3.33      105  |   -2.55 3204 |   -0.79 2474 |  -30.09 3213 |  East Texas A&M
3159  Pavle Stosic              =  -3.34      151  |   -0.74 2402 |   -2.60 3226 |  -23.55 3130 |  FDU
3160  Ralph Martino Jr.         =  -3.35      211  |   -1.45 2919 |   -1.89 3129 |  -28.86 3201 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Clarence Massamba         =  -3.35      250  |   -1.96 3116 |   -1.39 2932 |   -5.44 2093 |  UC Davis
3162  Tajae Jones               =  -3.35      176  |   -2.63 3209 |   -0.73 2417 |  -30.12 3214 |  Wagner
3163  Victor Ezeh               =  -3.37      276  |   -2.72 3217 |   -0.64 2343 |  -25.77 3170 |  UMES
3164  Khalil Badru              =  -3.37      225  |   -0.48 2164 |   -2.89 3237 |  -14.29 2809 |  Vermont
3165  Bahsil Laster             =  -3.38      361  |   -1.66 3020 |   -1.72 3069 |  -18.55 2995 |  Norfolk St.
3166  Jermaine Coleman          =  -3.41      132  |   -1.84 3082 |   -1.57 3019 |  -26.56 3177 |  Youngstown St.
3167  Tafara Gapare             =  -3.42      310  |   -2.52 3203 |   -0.89 2571 |  -20.92 3068 |  Coppin St.
3168  Rex Stirling              =  -3.43      117  |   -1.78 3060 |   -1.65 3047 |  -33.25 3225 |  Jacksonville
3169  Teon Tindal               =  -3.43      158  |   -1.43 2906 |   -2.00 3152 |  -21.47 3089 |  South Carolina St.
3170  Ben Kalonji               =  -3.44      221  |   -2.64 3212 |   -0.81 2493 |  -21.90 3097 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Andre Pasha               =  -3.46      298  |   -2.41 3196 |   -1.05 2696 |  -14.76 2831 |  Bryant
3172  Anthony Arrington, Jr.    =  -3.46      316  |   -1.36 2876 |   -2.10 3172 |  -18.34 2983 |  Mount St. Mary's
3173  Danny Stephens            =  -3.47      239  |   -2.56 3206 |   -0.91 2589 |  -16.42 2913 |  Western Ill.
3174  Gideon Ekukwai            =  -3.47      190  |   -1.33 2861 |   -2.14 3176 |  -15.15 2849 |  Delaware St.
3175  Michael Wilson Jr.        =  -3.50      401  |   -1.97 3121 |   -1.53 3000 |  -16.88 2936 |  Canisius
3176  AJ Dent                   =  -3.50      343  |   -3.15 3237 |   -0.35 2025 |  -15.97 2887 |  Nicholls
3177  Jalen Brown               =  -3.52      200  |   -2.26 3179 |   -1.26 2848 |  -21.86 3096 |  Montana
3178  Tayvion Tangiora          =  -3.52      140  |   -2.34 3189 |   -1.19 2804 |  -24.24 3139 |  Morehead St.
3179  Jacen Holloway            =  -3.52      332  |   -2.76 3221 |   -0.76 2455 |   -9.76 2490 |  Army West Point
3180  Aidan Richard             =  -3.54      344  |   -2.78 3223 |   -0.75 2443 |  -15.70 2877 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Rayvon Griffith           =  -3.54      219  |   +0.19 1493 |   -3.73 3247 |  -21.11 3074 |  Cleveland St.
3182  Daniel Dormu              =  -3.58      251  |   -1.13 2742 |   -2.44 3213 |  -27.63 3192 |  Southern U.
3183  James Jones               =  -3.58      229  |   -2.93 3229 |   -0.65 2357 |  -18.36 2985 |  Central Conn. St.
3184  Deondrea Lindsey          =  -3.59      178  |   -2.55 3205 |   -1.03 2688 |  -18.40 2988 |  Tennessee St.
3185  Ries Naugle               =  -3.59      364  |   -2.06 3141 |   -1.53 3004 |  -13.52 2757 |  USC Upstate
3186  Trenton Ruth              =  -3.62      235  |   -2.13 3156 |   -1.49 2984 |  -19.26 3014 |  Stonehill
3187  Everett Barnes            =  -3.62      177  |   -2.74 3218 |   -0.88 2563 |  -23.32 3122 |  Loyola Maryland
3188  Geoff Sprouse             =  -3.63      348  |   -2.71 3216 |   -0.92 2600 |  -17.94 2968 |  Mercyhurst
3189  Elijah Elliott            =  -3.64      244  |   -1.82 3077 |   -1.82 3100 |  -15.84 2884 |  North Florida
3190  Mike James                =  -3.64      259  |   -1.70 3040 |   -1.94 3139 |  -26.60 3178 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Braylhan Thomas           =  -3.65      184  |   -2.02 3128 |   -1.63 3037 |  -35.40 3231 |  Alcorn
3192  Jahmari Hamilton-Brown    =  -3.70      157  |   -2.18 3167 |   -1.52 2997 |  -45.95 3245 |  Ark.-Pine Bluff
3193  Brandon Weston            =  -3.71      217  |   -1.58 2982 |   -2.13 3175 |  -17.15 2946 |  Southern Miss.
3194  Braylon Johnson           =  -3.71      195  |   -1.33 2859 |   -2.38 3202 |  -41.44 3243 |  Ark.-Pine Bluff
3195  Mario Tatum, Jr.          =  -3.71      369  |   -1.84 3083 |   -1.87 3120 |  -16.36 2909 |  NJIT
3196  Malek Robinson            =  -3.71      297  |   -2.18 3166 |   -1.54 3007 |  -19.46 3021 |  Chicago St.
3197  Davius Loury              =  -3.74      156  |   -2.63 3210 |   -1.11 2748 |  -29.49 3207 |  Chicago St.
3198  Flash Burton              =  -3.75      295  |   -2.28 3184 |   -1.46 2974 |  -17.51 2956 |  UMBC
3199  JR Bartelus               =  -3.75      189  |   -2.80 3224 |   -0.94 2620 |  -21.82 3095 |  North Florida
3200  Jackson Skipper           =  -3.75      181  |   -1.78 3062 |   -1.96 3142 |  -25.23 3159 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Chandler Davis            =  -3.77      200  |   -2.37 3193 |   -1.40 2937 |  -29.81 3210 |  Florida A&M
3202  Grant Whitaker            =  -3.78      141  |   -1.39 2885 |   -2.39 3204 |  -28.35 3197 |  Bellarmine
3203  Nate Fouts                =  -3.78      305  |   -2.05 3133 |   -1.73 3072 |  -20.33 3053 |  Canisius
3204  Nikk Williams             =  -3.78      215  |   -2.92 3228 |   -0.86 2537 |  -31.93 3223 |  Jackson St.
3205  LeBron Thomas             =  -3.80      113  |   -1.93 3110 |   -1.87 3121 |  -26.96 3187 |  Green Bay
3206  Carter Berg-McLean        =  -3.83      305  |   -2.10 3148 |   -1.74 3073 |  -16.64 2925 |  Loyola Maryland
3207  Jesse Mcintosh            =  -3.85      177  |   -0.69 2363 |   -3.16 3244 |  -22.47 3109 |  William & Mary
3208  Luke Mayberry             =  -3.85      141  |   -2.76 3220 |   -1.10 2739 |  -25.07 3157 |  Navy
3209  Nicholas McLean           =  -3.90      181  |   -1.45 2921 |   -2.45 3214 |  -21.38 3084 |  Queens (NC)
3210  Kaden Stuckey             =  -3.91      153  |   -1.72 3048 |   -2.19 3185 |  -29.70 3209 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Juok Riak                 =  -3.94      148  |   -1.26 2821 |   -2.68 3231 |  -29.66 3208 |  Southern Utah
3212  Karris Bilal              =  -3.94      396  |   -2.75 3219 |   -1.19 2805 |  -21.91 3098 |  Texas Southern
3213  Darrion Sutton            =  -3.99      208  |   -1.33 2858 |   -2.66 3230 |  -25.42 3162 |  Southeast Mo. St.
3214  Jahseem Felton            =  -4.01      136  |   -1.85 3085 |   -2.17 3181 |  -40.91 3241 |  Alcorn
3215  Chas Lewless              =  -4.03      292  |   -1.85 3086 |   -2.18 3183 |  -22.29 3105 |  West Ga.
3216  Vince Buzelis             =  -4.05      330  |   -1.81 3074 |   -2.23 3189 |  -11.06 2601 |  South Dakota
3217  Jordan Lowery             =  -4.05      192  |   -2.07 3142 |   -1.97 3144 |  -24.95 3154 |  Cleveland St.
3218  Josh Pratt                =  -4.06      261  |   -2.02 3127 |   -2.04 3160 |   -6.28 2172 |  Columbia
3219  MACALEAB.RICH             =  -4.06      140  |   -2.27 3181 |   -1.79 3091 |  -46.53 3247 |  Ark.-Pine Bluff
3220  Alvin Cole                =  -4.07      254  |   -3.01 3234 |   -1.06 2706 |  -30.23 3215 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Jaden Miller              =  -4.10      172  |   -0.87 2524 |   -3.23 3246 |  -33.54 3226 |  Eastern Ill.
3222  Deraje Agbaosi            =  -4.16      326  |   -2.91 3227 |   -1.26 2847 |  -20.12 3047 |  Mercyhurst
3223  Trey Thomas               =  -4.18      323  |   -2.35 3191 |   -1.83 3109 |  -31.04 3220 |  Alcorn
3224  Kean Webb                 =  -4.23      212  |   -2.39 3195 |   -1.84 3111 |  -24.37 3142 |  UAlbany
3225  Jai’chaunn Hayes          =  -4.23      297  |   -2.05 3134 |   -2.18 3184 |  -39.94 3238 |  Ark.-Pine Bluff
3226  Ben Pearce                =  -4.25      324  |   -2.49 3200 |   -1.76 3081 |  -13.58 2763 |  Manhattan
3227  Gabriel Martinez          =  -4.28      300  |   -1.81 3073 |   -2.46 3216 |  -30.75 3218 |  Mississippi Val.
3228  Drew McKenna              =  -4.29      236  |   -3.29 3240 |   -1.00 2665 |  -17.64 2960 |  New Hampshire
3229  Bryce Baker               =  -4.32      359  |   -1.12 2733 |   -3.20 3245 |  -22.11 3101 |  Rider
3230  CJ Smith                  =  -4.40      282  |   -1.81 3071 |   -2.58 3225 |  -39.67 3237 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Micah Bell                =  -4.45      209  |   -2.42 3197 |   -2.03 3158 |  -31.36 3222 |  Prairie View
3232  Dorian McMillian          =  -4.48      370  |   -3.18 3239 |   -1.30 2871 |  -26.79 3185 |  Jackson St.
3233  Patrick O'Brien           =  -4.54      194  |   -3.73 3247 |   -0.81 2495 |  -25.99 3174 |  Bucknell
3234  Dayjaun Anderson          =  -4.56      431  |   -1.65 3016 |   -2.91 3239 |  -20.42 3058 |  ULM
3235  Treven Raymon             =  -4.70      196  |   -2.14 3159 |   -2.57 3223 |  -22.95 3114 |  South Carolina St.
3236  Josh Powell               =  -4.71      194  |   -2.34 3188 |   -2.38 3200 |  -40.07 3239 |  Alcorn
3237  Killian Gribben           =  -4.77      186  |   -2.96 3230 |   -1.81 3098 |  -26.69 3180 |  Maine
3238  Markus Blackwell          =  -4.92      111  |   -3.35 3243 |   -1.57 3020 |  -45.98 3246 |  Eastern Ill.
3239  Daisean Williford         =  -4.95      333  |   -2.06 3137 |   -2.89 3238 |  -27.60 3191 |  Florida A&M
3240  Marqueas Bell             =  -4.98      240  |   -2.04 3131 |   -2.95 3241 |  -24.58 3148 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Clinton Efinda            =  -5.04      395  |   -2.09 3146 |   -2.95 3242 |  -19.66 3026 |  Canisius
3242  Jaden Kempson             =  -5.10      343  |   -3.72 3246 |   -1.38 2926 |  -27.67 3193 |  Florida A&M
3243  Preist Ryan               =  -5.15      388  |   -3.10 3235 |   -2.05 3162 |  -20.13 3048 |  Canisius
3244  Jalen Tatum               =  -5.18      405  |   -3.33 3241 |   -1.86 3117 |  -38.01 3236 |  Ark.-Pine Bluff
3245  Kalli Johnson             =  -5.43      243  |   -2.37 3194 |   -3.05 3243 |  -43.89 3244 |  Ark.-Pine Bluff
3246  Ma'Kye Taylor             =  -5.67      288  |   -2.98 3231 |   -2.68 3232 |  -37.36 3233 |  Alcorn
3247  Saadiq Moore              =  -6.55      277  |   -4.05 3248 |   -2.51 3220 |  -35.38 3230 |  UMES
3248  Creed Williamson          =  -7.41      323  |   -3.61 3244 |   -3.81 3248 |  -47.98 3248 |  Ark.-Pine Bluff
```
