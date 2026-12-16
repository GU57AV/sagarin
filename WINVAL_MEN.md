# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-15. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 15 Tuesday, 1892 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 89+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.7 points
per 40 minutes; pace = 69.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.66      349  |   +3.03   42 |   +3.64    6 |  +31.31   12 |  Vanderbilt
   2  Motiejus Krivas           =  +6.48      329  |   +4.01    8 |   +2.47   51 |  +24.02   80 |  Arizona
   3  Quentin Coleman           =  +6.34      302  |   +4.77    2 |   +1.57  260 |  +31.29   13 |  Illinois
   4  Quinn Ellis               =  +6.27      409  |   +3.33   25 |   +2.94   20 |  +21.51  140 |  St. John's (NY)
   5  Dedan Thomas Jr.          =  +5.81      365  |   +3.35   22 |   +2.46   53 |  +23.62   89 |  Houston
   6  Austin Goosby             =  +5.76      313  |   +2.05  208 |   +3.72    5 |  +28.80   26 |  Texas
   7  Dallin Hall               =  +5.70      365  |   +4.15    5 |   +1.55  271 |  +28.88   24 |  Utah St.
   8  Pryce Sandfort            =  +5.69      355  |   +4.46    3 |   +1.23  442 |  +21.50  141 |  Nebraska
   9  Andrej Stojakovic         =  +5.61      304  |   +5.01    1 |   +0.60  952 |  +30.64   16 |  Illinois
  10  Mason Falslev             =  +5.59      353  |   +4.14    6 |   +1.45  324 |  +29.30   22 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Brady Koehler             =  +5.47      379  |   +4.22    4 |   +1.26  434 |  +17.67  267 |  Notre Dame
  12  Caleb Holt                =  +5.41      362  |   +3.35   23 |   +2.06  115 |  +20.12  183 |  Arizona
  13  Tounde Yessoufou          =  +5.35      313  |   +1.82  279 |   +3.52    7 |  +23.69   86 |  St. John's (NY)
  14  Robert Wright III         =  +5.24      256  |   +3.89   10 |   +1.35  391 |  +26.23   41 |  BYU
  15  Donovan Dent              =  +5.22      386  |   +2.35  128 |   +2.87   26 |  +22.14  118 |  LSU
  16  Tomislav Ivisic           =  +5.22      266  |   +3.69   14 |   +1.53  283 |  +33.15    7 |  Illinois
  17  Jaeden Mustaf             =  +5.11      317  |   +2.39  121 |   +2.72   32 |  +25.69   53 |  Indiana
  18  Sebastian Williams-Adams  =  +5.09      266  |   +2.84   53 |   +2.24   80 |  +32.51    8 |  Vanderbilt
  19  Zavier Zens               =  +5.06      264  |   +3.46   19 |   +1.60  244 |  +31.07   14 |  Illinois
  20  Cruz Davis                =  +5.02      374  |   +1.04  655 |   +3.97    2 |  +22.80  103 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Peter Bandelj             =  +4.96      262  |   +1.85  267 |   +3.11   14 |  +21.07  157 |  Nevada
  22  Baba Oladotun             =  +4.93      216  |   +2.01  220 |   +2.92   23 |  +21.47  142 |  Maryland
  23  Cayden Boozer             =  +4.92      257  |   +1.83  276 |   +3.08   15 |  +22.43  113 |  Duke
  24  Brayden Shorter           =  +4.91      271  |   +2.34  130 |   +2.57   44 |  +28.32   28 |  Murray St.
  25  Johann Grünloh            =  +4.91      355  |   +1.78  298 |   +3.13   13 |  +23.60   90 |  Virginia
  26  Urban Klavzar             =  +4.91      261  |   +2.99   44 |   +1.92  138 |  +21.55  136 |  Florida
  27  Ethan Brown               =  +4.86      319  |   +3.04   41 |   +1.81  171 |  +29.35   21 |  Illinois
  28  Darren Harris             =  +4.85      326  |   +3.77   12 |   +1.08  546 |  +24.72   65 |  Indiana
  29  Michael Ruzic             =  +4.77      260  |   +2.54   95 |   +2.24   82 |  +27.23   34 |  LSU
  30  Simon Majok               =  +4.76      180  |   +1.60  358 |   +3.15   11 |  +26.84   37 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Royce Parham              =  +4.75      335  |   +2.72   68 |   +2.04  120 |  +21.56  135 |  Marquette
  32  Tre Singleton             =  +4.75      318  |   +1.43  436 |   +3.32   10 |  +22.27  117 |  Iowa St.
  33  Ben Henshall              =  +4.74      267  |   +2.40  120 |   +2.35   66 |  +25.93   48 |  Ole Miss
  34  Dovydas Butka             =  +4.74      329  |   +2.43  115 |   +2.31   73 |  +16.75  303 |  Boise St.
  35  Ace Glass III             =  +4.71      266  |   +2.46  110 |   +2.25   78 |  +31.60   10 |  Vanderbilt
  36  Joseph Tugler             =  +4.70      313  |   +2.87   49 |   +1.83  163 |  +22.12  121 |  Houston
  37  Shelton Henderson         =  +4.70      369  |   +0.87  803 |   +3.83    3 |  +22.68  105 |  Miami (FL)
  38  Jeremy Dent-Smith         =  +4.67      337  |   +3.81   11 |   +0.86  703 |  +13.99  440 |  Saint Mary's (CA)
  39  Tre White                 =  +4.64      329  |   +2.29  143 |   +2.36   64 |  +18.57  238 |  Kansas
  40  Brandon Williams          =  +4.62      188  |   +2.74   65 |   +1.88  146 |  +33.78    4 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Tyran Stokes              =  +4.61      257  |   +2.03  215 |   +2.58   43 |  +20.93  162 |  Kansas
  42  Tamin Lipsey              =  +4.59      327  |   +0.11 1556 |   +4.48    1 |  +22.53  110 |  Iowa St.
  43  Thijs De Ridder           =  +4.55      323  |   +2.73   67 |   +1.82  169 |  +24.34   73 |  Virginia
  44  Asim Djulovic             =  +4.54      307  |   +3.59   16 |   +0.96  630 |  +15.26  376 |  Butler
  45  Kevair Kennedy            =  +4.54      389  |   +3.15   33 |   +1.39  365 |  +19.28  211 |  Wake Forest
  46  Jake Hall                 =  +4.53      321  |   +2.36  125 |   +2.17   91 |  +15.47  365 |  New Mexico
  47  Narcisse Ngoy             =  +4.50      177  |   +1.07  638 |   +3.42    9 |  +30.57   17 |  Auburn
  48  Lincoln Williams          =  +4.50      179  |   +3.37   20 |   +1.13  503 |  +33.72    5 |  Illinois
  49  Ryan Prather Jr.          =  +4.44      325  |   +2.13  185 |   +2.32   70 |  +22.02  123 |  Iowa St.
  50  J.P. Estrella             =  +4.44      337  |   +3.55   17 |   +0.89  683 |  +11.87  568 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Jaylen Petty              =  +4.44      311  |   +2.55   91 |   +1.89  145 |  +22.36  115 |  UCLA
  52  Jeremy Fears Jr.          =  +4.39      321  |   +1.84  274 |   +2.55   47 |  +18.36  242 |  Michigan St.
  53  David Punch               =  +4.37      318  |   +2.73   66 |   +1.64  229 |  +24.50   69 |  Texas
  54  Adrien Stevens            =  +4.37      305  |   +2.58   85 |   +1.79  175 |  +21.54  137 |  Marquette
  55  Eric Dailey Jr.           =  +4.36      309  |   +1.91  250 |   +2.45   55 |  +22.64  106 |  UCLA
  56  Stefan Vaaks              =  +4.34      284  |   +3.27   29 |   +1.07  558 |  +28.98   23 |  Illinois
  57  Brent Bland               =  +4.34      184  |   +2.55   92 |   +1.78  176 |  +30.94   15 |  Miami (FL)
  58  JJ Andrews                =  +4.33      213  |   +2.40  118 |   +1.93  137 |  +24.83   64 |  Arkansas
  59  Amari Allen               =  +4.33      348  |   +2.69   73 |   +1.64  227 |   +9.48  736 |  Alabama
  60  Caleb Gaskins             =  +4.30      248  |   +1.53  386 |   +2.77   30 |  +30.06   19 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Damarion Dennis           =  +4.29      234  |   +1.35  482 |   +2.93   22 |  +28.25   29 |  Texas Tech
  62  John Mobley Jr.           =  +4.28      386  |   +3.29   28 |   +0.99  611 |  +12.49  533 |  Ohio St.
  63  Alijah Arenas             =  +4.28      400  |   +2.14  179 |   +2.14   98 |  +16.37  317 |  Southern California
  64  Sam Lewis                 =  +4.26      332  |   +1.92  247 |   +2.34   67 |  +23.26   94 |  Virginia
  65  Cale Jacobsen             =  +4.26      303  |   +1.23  550 |   +3.02   16 |  +19.33  207 |  Nebraska
  66  Sananda Fru               =  +4.25      273  |   +0.74  922 |   +3.50    8 |  +23.63   88 |  Marquette
  67  Toni Bryant               =  +4.22      289  |   +1.98  231 |   +2.24   81 |  +23.16   96 |  Missouri
  68  Matas Vokietaitis         =  +4.21      294  |   +1.53  388 |   +2.67   35 |  +25.94   47 |  Texas
  69  Jacob Walker              =  +4.19      310  |   +2.70   70 |   +1.49  304 |  +18.96  226 |  Oklahoma St.
  70  Luka Bogavac              =  +4.19      170  |   +2.48  107 |   +1.71  204 |  +26.20   42 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Martin Somerville         =  +4.18      218  |   +2.59   84 |   +1.59  249 |  +25.59   54 |  West Virginia
  72  Chase Foster              =  +4.18      345  |   +2.78   58 |   +1.39  363 |  +17.60  271 |  Pittsburgh
  73  Ben Hammond               =  +4.17      331  |   +2.41  116 |   +1.76  179 |  +19.00  223 |  Virginia Tech
  74  Amadou Seini              =  +4.16      152  |   +1.53  393 |   +2.64   37 |  +31.52   11 |  West Virginia
  75  Jalil Bethea              =  +4.14      239  |   +2.20  161 |   +1.95  132 |  +21.29  148 |  Pittsburgh
  76  Adonis Ratliff            =  +4.14      226  |   +2.49  103 |   +1.65  223 |  +23.84   84 |  Southern California
  77  Jamichael Stillwell       =  +4.14      243  |   +1.25  542 |   +2.89   25 |  +24.15   77 |  Texas Tech
  78  Isaac Asuma               =  +4.14      325  |   +2.09  195 |   +2.05  117 |  +14.71  407 |  Minnesota
  79  Adam Clark                =  +4.13      354  |   +2.23  153 |   +1.90  140 |  +21.20  153 |  Ole Miss
  80  Braylon Mullins           =  +4.13      303  |   +3.10   35 |   +1.03  576 |  +19.62  199 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Josh Clark                =  +4.13      165  |   +2.65   77 |   +1.48  310 |  +29.74   20 |  Marquette
  82  Kael Combs                =  +4.12      203  |   +2.65   76 |   +1.47  313 |  +22.86  100 |  Iowa
  83  Layden Blocker            =  +4.10      310  |   +1.33  494 |   +2.76   31 |  +18.05  255 |  DePaul
  84  Tae Simmons               =  +4.08      224  |   +3.31   26 |   +0.77  793 |  +20.86  163 |  San Diego St.
  85  Jermaine O'Neal Jr.       =  +4.08      143  |   +2.34  129 |   +1.73  191 |  +35.78    2 |  SMU
  86  Moustapha Thiam           =  +4.04      230  |   +2.62   82 |   +1.42  345 |  +15.18  386 |  Michigan
  87  Jayden Ross               =  +4.02      321  |   +1.99  223 |   +2.03  121 |  +19.45  205 |  UConn
  88  Jordan Scott              =  +4.00      266  |   +1.69  327 |   +2.32   71 |  +17.57  274 |  Michigan St.
  89  Chandler Bing             =  +4.00      280  |   +2.91   48 |   +1.09  532 |  +28.85   25 |  Vanderbilt
  90  Ivan Kharchenkov          =  +3.98      351  |   +2.44  114 |   +1.54  277 |  +16.21  329 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Jason Rivera-Torres       =  +3.98      264  |   +1.18  589 |   +2.80   27 |  +21.10  155 |  High Point
  92  Thomas Haugh              =  +3.97      350  |   +3.16   32 |   +0.81  750 |  +14.78  403 |  Florida
  93  Thomas Dowd               =  +3.97      270  |   +0.82  854 |   +3.15   12 |  +21.62  133 |  Auburn
  94  Elijah Perryman           =  +3.97      192  |   +2.60   83 |   +1.37  383 |  +26.13   43 |  Cincinnati
  95  Mihailo Petrovic          =  +3.95      213  |   +0.99  702 |   +2.96   17 |  +18.23  248 |  Seton Hall
  96  Braden Huff               =  +3.95      314  |   +2.20  159 |   +1.75  188 |  +12.82  507 |  Gonzaga
  97  Blake Barkley             =  +3.93      233  |   +2.14  177 |   +1.78  177 |  +19.90  189 |  Grand Canyon
  98  Trevin Jirak              =  +3.92      198  |   +3.08   39 |   +0.84  722 |  +24.28   74 |  Iowa
  99  Paul Djobet               =  +3.91      353  |   +2.28  145 |   +1.63  234 |  +20.45  174 |  Texas St.
 100  Miles Sadler              =  +3.91      296  |   +2.76   62 |   +1.14  495 |  +20.13  182 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Patrick Ngongba           =  +3.86      282  |   +1.31  506 |   +2.55   48 |  +18.01  256 |  Duke
 102  Santiago Trouet           =  +3.86      227  |   +1.44  431 |   +2.42   56 |  +26.07   44 |  Ole Miss
 103  Nojus Indrusaitis         =  +3.82      294  |   +3.07   40 |   +0.75  819 |  +14.45  421 |  California
 104  Jalen Shelley             =  +3.81      280  |   +2.77   61 |   +1.05  568 |  +19.59  200 |  Texas A&M
 105  Abdi Bashir Jr.           =  +3.80      266  |   +2.68   74 |   +1.12  506 |  +25.02   63 |  LSU
 106  Tyler Tejada              =  +3.80      284  |   +2.40  117 |   +1.40  361 |  +20.43  176 |  Cincinnati
 107  Leroy Blyden Jr.          =  +3.80      320  |   +1.19  583 |   +2.60   40 |  +17.59  272 |  Kansas
 108  Isaiah Johnson            =  +3.79      325  |   +1.84  273 |   +1.95  131 |  +21.65  132 |  Texas
 109  Bryce Lindsay             =  +3.79      286  |   +2.87   51 |   +0.92  659 |  +22.37  114 |  Indiana
 110  Kashie Natt               =  +3.78      311  |   +2.57   89 |   +1.22  449 |  +17.73  265 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jackson Shelstad          =  +3.77      359  |   +1.60  359 |   +2.16   92 |   +9.90  715 |  Louisville
 112  Chance Gladden            =  +3.76      271  |   +4.03    7 |   -0.26 1903 |  +17.04  289 |  San Diego St.
 113  Sadiq White Jr.           =  +3.75      248  |   +1.91  253 |   +1.85  161 |  +18.66  236 |  Syracuse
 114  Mason Williams            =  +3.74      267  |   +2.17  171 |   +1.57  259 |  +17.98  257 |  Seattle U
 115  Baye Ndongo               =  +3.73      363  |   +2.14  176 |   +1.58  252 |  +16.00  342 |  Pittsburgh
 116  Zak Smrekar               =  +3.72      367  |   +2.37  124 |   +1.35  390 |  +15.40  368 |  Boston College
 117  Keanu Dawes               =  +3.70      234  |   +1.98  230 |   +1.72  196 |  +20.84  165 |  Kansas
 118  Robert Fields             =  +3.69      292  |   +2.30  138 |   +1.39  369 |  +21.54  138 |  Texas St.
 119  Leon Bond III             =  +3.68      175  |   +1.22  567 |   +2.46   54 |  +25.22   59 |  Iowa St.
 120  Brandon Benjamin          =  +3.67      238  |   +1.62  355 |   +2.05  116 |  +21.22  152 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Silas Demary Jr.          =  +3.67      338  |   +2.35  127 |   +1.32  410 |  +17.29  282 |  UConn
 122  Cooper Koch               =  +3.67      276  |   +2.29  142 |   +1.37  378 |  +18.78  233 |  Iowa
 123  Joe Philon III            =  +3.66      222  |   +2.45  111 |   +1.22  447 |  +25.71   52 |  UCLA
 124  Vincent Iwuchukwu         =  +3.64      272  |   +3.51   18 |   +0.14 1462 |  +17.66  269 |  Georgetown
 125  Coen Carr                 =  +3.64      238  |   +1.72  316 |   +1.92  139 |  +19.65  196 |  Michigan St.
 126  Mike McNair, Jr.          =  +3.64      316  |   +2.50  101 |   +1.14  498 |  +12.56  526 |  Maryland
 127  Leonardo Marangon         =  +3.62      190  |   +1.32  502 |   +2.30   74 |  +18.97  225 |  Providence
 128  Daniel Freitag            =  +3.61      322  |   +3.21   30 |   +0.39 1152 |  +19.12  219 |  Oregon St.
 129  Justin Ray                =  +3.60      316  |   +3.93    9 |   -0.34 1977 |  +19.26  213 |  Wake Forest
 130  Adam Olsen                =  +3.59      255  |   +1.46  420 |   +2.14   99 |  +20.94  160 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Semaj Stampley            =  +3.59      210  |   +3.59   15 |   -0.00 1616 |  +16.33  320 |  South Dakota St.
 132  Nikola Kusturica          =  +3.59      321  |   +1.72  317 |   +1.87  152 |  +19.84  190 |  UCLA
 133  Trey Kaufman-Renn         =  +3.58      289  |   +0.97  725 |   +2.62   39 |  +18.11  253 |  Kansas
 134  Hampton Sanders           =  +3.57      244  |   +2.75   64 |   +0.83  737 |  +15.78  351 |  Columbia
 135  Tim Ibukunoluwa           =  +3.56      470  |   +2.38  123 |   +1.18  471 |  +10.07  702 |  Siena
 136  Sam Alexis                =  +3.55      201  |   +2.63   81 |   +0.92  661 |  +25.22   60 |  Indiana
 137  Davi Remagen              =  +3.55      287  |   +2.24  149 |   +1.31  415 |  +11.12  629 |  UT Martin
 138  Juke Harris               =  +3.54      279  |   +1.20  577 |   +2.34   68 |  +12.76  512 |  Tennessee
 139  Nikos Chitikoudis         =  +3.53      192  |   +0.97  722 |   +2.57   45 |  +22.03  122 |  Xavier
 140  Berke Buyuktuncel         =  +3.53      272  |   +2.51   99 |   +1.02  586 |  +27.09   35 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  JJ Mandaquit              =  +3.53      353  |   +1.82  282 |   +1.71  202 |  +16.20  330 |  Arizona
 142  Kur Teng                  =  +3.52      172  |   +2.64   78 |   +0.87  699 |  +24.10   79 |  Michigan St.
 143  Josh Hubbard              =  +3.51      383  |   +1.82  284 |   +1.70  206 |  +12.13  552 |  Mississippi St.
 144  BJ Davis                  =  +3.51      361  |   +1.12  619 |   +2.39   58 |  +11.56  594 |  Creighton
 145  Gavin Hightower           =  +3.50      225  |   -0.33 1981 |   +3.83    4 |  +18.48  240 |  Providence
 146  Ilias Kamardine           =  +3.48      310  |   +1.14  606 |   +2.34   69 |  +21.43  143 |  Ole Miss
 147  Rodney Rice               =  +3.48      379  |   +1.77  300 |   +1.71  203 |  +15.97  344 |  Southern California
 148  Kingston Tosi             =  +3.47      294  |   +2.32  133 |   +1.15  493 |  +25.96   46 |  Utah St.
 149  Dame Sarr                 =  +3.46      304  |   +1.29  517 |   +2.17   89 |  +17.20  284 |  Duke
 150  Seth Trimble              =  +3.46      246  |   +1.97  232 |   +1.49  307 |  +11.21  622 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Damarius Owens            =  +3.46      183  |   +1.31  509 |   +2.15   95 |  +26.39   39 |  Marquette
 152  Flory Bidunga             =  +3.45      310  |   +2.78   60 |   +0.67  897 |   +9.83  724 |  Louisville
 153  Jayden Leverett           =  +3.45      101  |   +1.46  419 |   +1.99  126 |  +39.04    1 |  Vanderbilt
 154  Xavion Staton             =  +3.43      288  |   +3.09   37 |   +0.34 1217 |  +21.25  151 |  Oregon St.
 155  Jackson McAndrew          =  +3.43      242  |   +3.21   31 |   +0.23 1370 |  +15.78  350 |  Creighton
 156  Jacob Cofie               =  +3.43      262  |   +0.65 1013 |   +2.78   29 |  +19.11  220 |  Southern California
 157  Mercy Miller              =  +3.43      337  |   +2.67   75 |   +0.76  796 |  +20.09  184 |  Houston
 158  Omari Witherspoon         =  +3.43      268  |   +0.48 1173 |   +2.94   19 |  +22.80  102 |  George Washington
 159  Quentin Jones             =  +3.42      379  |   +2.94   46 |   +0.48 1076 |  +14.15  434 |  Saint Louis
 160  Kellen Pickett            =  +3.41      283  |   +2.30  140 |   +1.12  508 |  +14.66  410 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Sonny Wilson              =  +3.41      397  |   +3.09   36 |   +0.32 1241 |  +12.78  511 |  South Fla.
 162  Javan Buchanan            =  +3.41      203  |   +1.65  342 |   +1.76  182 |  +23.53   91 |  West Virginia
 163  Tyshawn Archie            =  +3.41      137  |   +1.24  546 |   +2.17   90 |  +34.14    3 |  Texas A&M
 164  Alex Condon               =  +3.40      313  |   +1.96  238 |   +1.44  337 |  +14.89  400 |  Florida
 165  Damon Wilkinson           =  +3.39      194  |   +1.64  346 |   +1.75  189 |  +22.48  111 |  Nebraska
 166  Will Hornseth             =  +3.38      288  |   +2.48  106 |   +0.90  678 |  +27.65   31 |  Utah St.
 167  Braedan Lue               =  +3.38      165  |   +1.44  430 |   +1.94  134 |  +18.36  241 |  Tennessee
 168  David Iweze               =  +3.36      114  |   +2.18  167 |   +1.18  464 |  +32.18    9 |  Cincinnati
 169  Armelo Boone              =  +3.35      256  |   +0.75  914 |   +2.60   41 |   +8.28  829 |  Western Ky.
 170  Na'jai Hines              =  +3.34      247  |   +2.54   93 |   +0.80  759 |  +19.98  187 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Seydou Traore             =  +3.34      204  |   +2.18  166 |   +1.16  486 |  +22.59  108 |  West Virginia
 172  Lovro Urbiha              =  +3.32      276  |   +1.88  260 |   +1.45  330 |  +21.59  134 |  George Washington
 173  Miles Heide               =  +3.31      198  |   +1.11  627 |   +2.21   86 |  +21.74  131 |  Virginia Tech
 174  Keyshawn Hall             =  +3.30      384  |   +2.47  109 |   +0.83  731 |  +17.62  270 |  St. John's (NY)
 175  Junior County             =  +3.29      185  |   +1.79  294 |   +1.51  292 |  +21.38  145 |  UConn
 176  Brandon Bass Jr.          =  +3.29      196  |   +2.53   97 |   +0.76  804 |  +21.16  154 |  Florida St.
 177  Mo Dioubate               =  +3.27      270  |   +1.86  263 |   +1.41  359 |  +21.37  146 |  LSU
 178  Preston Edmead            =  +3.24      367  |   +3.75   13 |   -0.51 2180 |  +16.57  311 |  NC State
 179  Blake Harper              =  +3.24      310  |   +2.15  172 |   +1.08  543 |  +14.27  427 |  VCU
 180  Solomon Callaghan         =  +3.23      302  |   +2.06  204 |   +1.18  470 |  +25.54   55 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Chauncey Wiggins          =  +3.23      155  |   +2.30  139 |   +0.93  657 |  +16.42  314 |  Gonzaga
 182  Jaylen Crocker-Johnson    =  +3.23      309  |   +2.95   45 |   +0.28 1305 |  +12.19  548 |  Minnesota
 183  Dra Gibbs-Lawhorn         =  +3.23      296  |   +1.06  646 |   +2.16   93 |  +20.94  161 |  Texas Tech
 184  Corey Hadnot II           =  +3.22      209  |   +1.36  475 |   +1.86  155 |  +23.98   82 |  Houston
 185  Abass Bodija              =  +3.22      262  |   +0.83  838 |   +2.38   59 |  +13.86  454 |  Fordham
 186  MJ Collins                =  +3.21      298  |   +1.68  330 |   +1.53  282 |  +18.67  235 |  Cincinnati
 187  William Berg              =  +3.20      270  |   +1.81  285 |   +1.39  371 |  +14.96  397 |  Wichita St.
 188  Luke Almodovar            =  +3.19      254  |   +2.50  102 |   +0.69  874 |   +8.00  851 |  Memphis
 189  Trent Pierce              =  +3.19      270  |   +1.80  289 |   +1.38  373 |  +19.50  201 |  Missouri
 190  Derek Dixon               =  +3.18      361  |   +1.73  314 |   +1.45  326 |  +15.51  362 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Samet Yigitoglu           =  +3.17      235  |   +1.38  459 |   +1.79  174 |  +24.23   75 |  Indiana
 192  Collin Chandler           =  +3.16      268  |   +3.31   27 |   -0.15 1791 |  +19.33  208 |  BYU
 193  DJ Hall                   =  +3.16      335  |   +2.54   96 |   +0.62  939 |  +18.89  229 |  Texas St.
 194  Ben Roseborough           =  +3.16      275  |   +2.12  186 |   +1.04  575 |  +12.94  499 |  Towson
 195  Gustav Winther            =  +3.15      203  |   +2.11  191 |   +1.05  569 |  +10.35  681 |  Evansville
 196  Elijah Williams           =  +3.15      206  |   +2.32  134 |   +0.83  732 |  +20.45  173 |  Baylor
 197  Benjamin Bill             =  +3.14      302  |   +2.23  154 |   +0.91  668 |  +13.18  489 |  St. Bonaventure
 198  Chase McCarty             =  +3.14      198  |   +0.83  845 |   +2.31   72 |  +21.41  144 |  Houston
 199  Ryan Moesch               =  +3.14      282  |   +1.80  287 |   +1.34  402 |  +17.03  291 |  Syracuse
 200  Jamichael Davis           =  +3.13      199  |   +2.54   94 |   +0.59  957 |  +15.07  391 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Chance Westry             =  +3.13      228  |   +1.51  399 |   +1.62  236 |  +19.67  194 |  Xavier
 202  Somto Cyril               =  +3.13      249  |   +1.04  654 |   +2.08  107 |  +24.11   78 |  Miami (FL)
 203  Tyler Betsey              =  +3.12      336  |   +2.17  170 |   +0.95  641 |  +17.24  283 |  BYU
 204  Christian Collins         =  +3.11      191  |   +1.36  476 |   +1.75  184 |  +18.84  232 |  Southern California
 205  Nick Dorn                 =  +3.11      240  |   +1.43  432 |   +1.68  212 |  +22.46  112 |  Miami (FL)
 206  Ryder Frost               =  +3.11      172  |   +1.52  396 |   +1.59  248 |  +26.47   38 |  George Washington
 207  Brooks Bahr               =  +3.11      171  |   +1.57  371 |   +1.54  274 |  +21.07  156 |  BYU
 208  Brock Harding             =  +3.11      372  |   +2.35  126 |   +0.76  810 |  +14.71  409 |  TCU
 209  Dior Johnson              =  +3.10      362  |   +2.23  155 |   +0.88  694 |   +8.65  808 |  UCF
 210  Gavin Walsh               =  +3.09      313  |   +2.84   54 |   +0.25 1338 |  +11.77  576 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Connor May                =  +3.09      161  |   +0.69  971 |   +2.40   57 |   +9.67  728 |  Yale
 212  Michael Gray Jr.          =  +3.09      192  |   +0.98  711 |   +2.11  104 |  +15.93  345 |  Wichita St.
 213  Joel Foxwell              =  +3.09      375  |   +1.37  468 |   +1.72  198 |  +13.72  461 |  Arizona St.
 214  Mason Williams            =  +3.09      201  |   +2.15  173 |   +0.93  653 |  +15.33  372 |  Kentucky
 215  RJ Keene                  =  +3.08      138  |   +1.53  390 |   +1.55  270 |  +24.51   68 |  NC State
 216  Rodney Brown Jr.          =  +3.08      232  |   +0.97  724 |   +2.12  103 |  +16.39  315 |  Seton Hall
 217  Dante Allen               =  +3.08      345  |   +1.60  361 |   +1.48  311 |  +19.73  191 |  Miami (FL)
 218  KJ Lewis                  =  +3.07      303  |   +1.32  504 |   +1.75  185 |  +17.40  277 |  Southern California
 219  Jordan Butler             =  +3.06      157  |   +1.67  339 |   +1.39  368 |  +18.59  237 |  Furman
 220  Tyler Boston              =  +3.05      322  |   +0.11 1557 |   +2.95   18 |  +15.25  378 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Efrem Johnson             =  +3.05      211  |   +2.13  182 |   +0.92  662 |  +18.88  231 |  Virginia Tech
 222  Kimani Hamilton           =  +3.04      278  |   +1.58  369 |   +1.46  319 |  +13.87  453 |  Mississippi St.
 223  Vangelis Zougris          =  +3.03      346  |   +2.87   50 |   +0.16 1432 |  +11.50  598 |  Saint Mary's (CA)
 224  Warren Keel               =  +3.02      258  |   +1.92  245 |   +1.10  528 |   +2.66 1320 |  Radford
 225  Jalen Stokes              =  +3.02      285  |   +1.37  470 |   +1.65  221 |  +11.27  615 |  UC Davis
 226  Kyler Theophile           =  +3.02      247  |   +1.83  278 |   +1.18  466 |  +12.01  559 |  Kennesaw St.
 227  Dylan Mingo               =  +3.01      248  |   +1.36  479 |   +1.66  219 |  +17.87  261 |  Baylor
 228  Isiah Harwell             =  +3.01      285  |   +2.45  112 |   +0.57  991 |  +12.24  542 |  Gonzaga
 229  Isaac Carr                =  +3.01      274  |   +1.28  525 |   +1.73  192 |  +18.15  251 |  Wake Forest
 230  Ahmad Nowell              =  +3.00      229  |   +2.29  141 |   +0.71  863 |  +17.78  264 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Isaac Garrett             =  +3.00      291  |   +2.13  181 |   +0.86  706 |  +18.95  227 |  High Point
 232  Jesse McCulloch           =  +2.99       90  |   +1.75  309 |   +1.25  435 |  +28.63   27 |  Michigan St.
 233  Anthony Robinson II       =  +2.98      230  |   +1.75  308 |   +1.24  439 |  +20.35  178 |  Florida St.
 234  Tomislav Buljan           =  +2.98      261  |   +2.34  131 |   +0.64  922 |  +13.70  462 |  Maryland
 235  London Jemison            =  +2.98      184  |   +2.93   47 |   +0.05 1564 |  +16.32  323 |  Alabama
 236  Jalen Reece               =  +2.97      159  |   +1.22  562 |   +1.75  187 |  +26.24   40 |  Texas A&M
 237  Brenen Lorient            =  +2.96      254  |   +2.14  178 |   +0.82  743 |  +19.62  198 |  West Virginia
 238  Thierry Darlan            =  +2.96      241  |   +3.34   24 |   -0.38 2042 |  +11.14  626 |  Santa Clara
 239  Chance Mallory            =  +2.95      314  |   +2.72   69 |   +0.24 1356 |  +20.35  179 |  Virginia
 240  Arafan Diane              =  +2.95      177  |   +1.13  613 |   +1.82  167 |  +25.20   61 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Armoni Zeigler            =  +2.94      376  |   +1.29  518 |   +1.65  222 |  +13.52  472 |  Boston College
 242  Nasir Meyer               =  +2.93      336  |   +1.38  464 |   +1.56  265 |  +14.25  430 |  Wyoming
 243  Trevan Leonhardt          =  +2.93      190  |   +2.07  200 |   +0.85  712 |  +23.85   83 |  Nebraska
 244  Karson Templin            =  +2.91      252  |   +2.56   90 |   +0.36 1200 |  +25.89   49 |  Utah St.
 245  Churchill Abass           =  +2.91      162  |   +2.25  148 |   +0.66  902 |  +14.06  435 |  UCF
 246  Luke Ertel                =  +2.91      223  |   +2.25  147 |   +0.66  906 |  +11.25  618 |  Purdue
 247  Juan Fernández            =  +2.90      292  |   +1.26  533 |   +1.64  231 |  +13.96  442 |  South Carolina
 248  Nolan Adekunle            =  +2.89      268  |   +1.86  264 |   +1.03  577 |  +22.62  107 |  Virginia
 249  Jack Stanton              =  +2.89      268  |   +2.13  183 |   +0.76  809 |   +7.39  909 |  Princeton
 250  Delrecco Gillespie        =  +2.87      267  |   +1.11  624 |   +1.75  183 |  +18.95  228 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Caden Hinker              =  +2.87      256  |   +2.86   52 |   +0.01 1600 |  +12.83  506 |  Lamar University
 252  Aidan Mahaney             =  +2.87      217  |   +1.85  270 |   +1.02  587 |  +17.37  278 |  UC Santa Barbara
 253  Jonathan Powell           =  +2.87      430  |   +1.12  623 |   +1.75  186 |  +13.57  469 |  Pittsburgh
 254  Kellen Thames             =  +2.85      280  |   +1.05  649 |   +1.80  172 |  +17.07  287 |  Saint Louis
 255  Taj DeGourville           =  +2.84      191  |   +1.42  440 |   +1.42  350 |  +19.47  204 |  Nebraska
 256  DJ Thomas                 =  +2.84      269  |   +0.26 1401 |   +2.58   42 |  +17.29  281 |  TCU
 257  Garrett Sundra            =  +2.83      260  |   +1.53  391 |   +1.30  417 |  +11.58  589 |  James Madison
 258  Jasper Johnson            =  +2.83      159  |   +0.98  710 |   +1.85  160 |  +15.72  354 |  Oregon
 259  Rowan Brumbaugh           =  +2.82      244  |   +1.38  465 |   +1.45  328 |  +15.20  381 |  SMU
 260  Kenny Noland              =  +2.82      145  |   +0.76  906 |   +2.06  113 |  +17.71  266 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Latrell Allmond           =  +2.82      165  |   +1.15  604 |   +1.67  217 |  +22.72  104 |  Oklahoma St.
 262  Sebastian Wilkins         =  +2.82      191  |   +0.94  751 |   +1.88  150 |  +18.23  247 |  Duke
 263  Jarin Stevenson           =  +2.82      298  |   +1.44  428 |   +1.38  376 |   +9.62  730 |  North Carolina
 264  Damari Wheeler-Thomas     =  +2.81      329  |   +2.49  105 |   +0.32 1243 |  +12.63  522 |  Boise St.
 265  John Blackwell            =  +2.81      315  |   +0.81  868 |   +2.00  123 |  +14.98  396 |  Duke
 266  Aiden Sherrell            =  +2.80      323  |   +1.80  288 |   +1.00  602 |  +21.90  126 |  Indiana
 267  Riley Allenspach          =  +2.80      141  |   +2.64   79 |   +0.16 1435 |  +25.37   58 |  Cincinnati
 268  Christian Bliss           =  +2.80      235  |   +1.16  600 |   +1.64  233 |  +15.18  385 |  Stanford
 269  Nick Janowski             =  +2.79      368  |   +1.43  434 |   +1.36  386 |  +14.55  417 |  Davidson
 270  Jakai Newton              =  +2.79      331  |   +0.57 1081 |   +2.22   85 |   +6.16 1003 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Jason Schofield           =  +2.78      214  |   +2.13  180 |   +0.65  914 |  +12.55  528 |  Loyola Chicago
 272  Bruce Branch III          =  +2.78      353  |   +0.16 1506 |   +2.63   38 |  +16.89  298 |  BYU
 273  Rylan Griffen             =  +2.78      267  |   +0.00 1666 |   +2.78   28 |  +14.99  395 |  Texas A&M
 274  Isaiah Denis              =  +2.77      113  |   +1.43  433 |   +1.34  400 |  +21.27  150 |  North Carolina
 275  Chase Thompson            =  +2.77      317  |   +0.83  840 |   +1.93  136 |   +7.86  865 |  Clemson
 276  Ismaila Diagne            =  +2.76      230  |   +0.78  894 |   +1.99  127 |  +11.13  627 |  San Francisco
 277  Billy Richmond III        =  +2.76      344  |   +1.71  318 |   +1.05  567 |  +14.54  418 |  Arkansas
 278  Malik Presley             =  +2.76      143  |   +1.42  442 |   +1.34  398 |  +23.76   85 |  George Mason
 279  Khadim Mboup              =  +2.75      213  |   +0.81  863 |   +1.94  133 |  +19.04  222 |  BYU
 280  Andrija Jelavic           =  +2.75      288  |   +1.67  338 |   +1.08  548 |  +12.18  549 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Kahmare Holmes            =  +2.73      190  |   +2.07  198 |   +0.66  907 |  +20.61  171 |  DePaul
 282  Dimp Pernell              =  +2.73      284  |   +0.60 1060 |   +2.13  100 |  +21.28  149 |  Texas St.
 283  Jeremiah Wilkinson        =  +2.73      212  |   +0.90  783 |   +1.83  166 |  +20.85  164 |  Arkansas
 284  Carmelo Pacheco           =  +2.73      215  |   +3.11   34 |   -0.38 2038 |  +10.68  659 |  UCF
 285  Felix Kossaras            =  +2.70      240  |   +0.98  714 |   +1.73  193 |  +22.99   98 |  George Washington
 286  Brayden Fagbemi           =  +2.70      121  |   +0.23 1421 |   +2.47   52 |  +22.12  120 |  UC Davis
 287  Chris Howell              =  +2.70      194  |   +1.50  401 |   +1.20  454 |  +16.06  337 |  New Mexico
 288  Luigi Suigo               =  +2.70      259  |   +0.74  928 |   +1.96  130 |  +11.73  579 |  Villanova
 289  Cam Hutson                =  +2.70      202  |   +2.24  152 |   +0.46 1099 |  +20.25  180 |  Saint Louis
 290  Trent Perry               =  +2.69      308  |   +0.66 1009 |   +2.04  119 |  +19.64  197 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Isaiah West               =  +2.69      230  |   +0.02 1653 |   +2.67   36 |   +9.36  744 |  Belmont
 292  Braden Hausen             =  +2.69      309  |   +0.85  825 |   +1.84  162 |  +17.04  290 |  High Point
 293  George Kimble III         =  +2.68      198  |   +1.46  423 |   +1.23  444 |  +19.27  212 |  Auburn
 294  Oziyah Sellers            =  +2.68      365  |   +1.00  691 |   +1.68  210 |  +13.09  494 |  SMU
 295  Brian Carter Jr.          =  +2.68      256  |   +1.23  547 |   +1.44  335 |   +4.83 1119 |  William & Mary
 296  Tristan Reed              =  +2.67      222  |   +1.35  481 |   +1.32  408 |  +13.74  460 |  Mississippi St.
 297  Xaivian Lee               =  +2.67      251  |   -0.27 1918 |   +2.93   21 |  +12.58  525 |  Gonzaga
 298  Divine Ugochukwu          =  +2.67      236  |   +0.66 1007 |   +2.01  122 |  +21.94  124 |  LSU
 299  Christian Brown           =  +2.66       94  |   +1.23  551 |   +1.43  342 |  +33.37    6 |  Ole Miss
 300  Isaac Williams            =  +2.66      236  |   +0.93  766 |   +1.73  195 |  +17.82  263 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Zymicah Wilkins           =  +2.65      180  |   +3.08   38 |   -0.43 2085 |  +21.51  139 |  NC State
 302  Marcus Scurry             =  +2.64      199  |   +1.92  246 |   +0.72  854 |  +11.57  590 |  SFA
 303  Taylen Kinney             =  +2.63      299  |   +1.68  333 |   +0.96  631 |  +15.52  361 |  Kansas
 304  Darin Smith, Jr.          =  +2.63      193  |   +2.45  113 |   +0.19 1412 |  +15.11  389 |  Rutgers
 305  Kam Williams              =  +2.62      159  |   +0.25 1408 |   +2.37   61 |  +12.88  504 |  Kentucky
 306  Pavle Nikolic             =  +2.61      152  |   +0.72  950 |   +1.90  143 |  +24.53   67 |  Murray St.
 307  Jordan Ross               =  +2.61      283  |   +2.08  196 |   +0.53 1020 |  +11.35  612 |  California
 308  Acaden Lewis              =  +2.61      394  |   +1.37  467 |   +1.23  441 |  +19.65  195 |  Miami (FL)
 309  Amari Evans               =  +2.61      198  |   +2.07  203 |   +0.54 1014 |  +26.98   36 |  Texas
 310  Alex Samodurov            =  +2.61      123  |   +0.96  728 |   +1.64  226 |  +19.17  216 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jordan Pope               =  +2.60      305  |   +1.91  252 |   +0.69  882 |  +16.19  331 |  Texas A&M
 312  Talis Soulhac             =  +2.57      256  |   +0.68  984 |   +1.89  144 |  +21.92  125 |  Murray St.
 313  Jayden Reid               =  +2.56      386  |   +1.39  454 |   +1.17  473 |   +5.69 1034 |  Memphis
 314  Kayden Mingo              =  +2.56      287  |   +1.60  362 |   +0.97  620 |  +13.94  444 |  Baylor
 315  Myles Colvin              =  +2.56      201  |   +1.54  384 |   +1.02  583 |  +19.20  214 |  Cincinnati
 316  Dillon Battie             =  +2.56      260  |   +2.11  189 |   +0.45 1106 |  +12.66  519 |  Wichita St.
 317  Josiah Lake II            =  +2.56      359  |   +2.25  146 |   +0.31 1263 |  +17.19  285 |  Oregon St.
 318  Gavin Ward                =  +2.56      234  |   +1.79  297 |   +0.77  787 |   +4.98 1109 |  William & Mary
 319  Mackenzie Mgbako          =  +2.56      309  |   +0.96  733 |   +1.60  243 |  +16.79  302 |  Texas A&M
 320  Kristian Payne            =  +2.55      123  |   +0.86  817 |   +1.69  208 |  +14.28  426 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jerrell Colbert           =  +2.55      153  |   +1.01  684 |   +1.54  275 |  +16.80  301 |  McNeese
 322  Robert Miller III         =  +2.54      198  |   +1.56  374 |   +0.98  615 |  +22.85  101 |  Miami (FL)
 323  Elijah Crawford           =  +2.53      325  |   +1.38  461 |   +1.15  494 |  +11.04  636 |  Villanova
 324  Donovan Atwell            =  +2.52      240  |   -0.03 1693 |   +2.55   46 |  +17.66  268 |  Texas Tech
 325  Kamrin Oriol              =  +2.52      141  |   +1.67  337 |   +0.85  713 |  +17.07  288 |  Akron
 326  Josiah Moseley            =  +2.52      167  |   -0.38 2041 |   +2.90   24 |  +25.88   50 |  Texas Tech
 327  Daniel Culberson          =  +2.51      132  |   +0.90  781 |   +1.61  239 |  +12.69  515 |  CSUN
 328  Gabriel Pozzato           =  +2.50      204  |   +1.75  310 |   +0.76  807 |  +19.15  217 |  Xavier
 329  Ethan Roberts             =  +2.50      310  |   +0.96  730 |   +1.54  278 |  +14.76  405 |  Notre Dame
 330  Latrell Davis             =  +2.50      289  |   +2.12  187 |   +0.38 1179 |  +13.22  485 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Paul McNeil, Jr.          =  +2.50      389  |   +1.98  229 |   +0.51 1041 |  +14.56  414 |  NC State
 332  Michael Cooper            =  +2.49      293  |   +1.92  248 |   +0.58  978 |   +9.82  725 |  California
 333  Eemeli Yalaho             =  +2.49      169  |   +2.47  108 |   +0.02 1590 |  +20.21  181 |  NC State
 334  Blue Cain                 =  +2.49      340  |   +1.34  492 |   +1.15  492 |  +10.57  666 |  Georgia
 335  Malique Ewin              =  +2.49      225  |   +2.24  151 |   +0.25 1345 |   +9.84  723 |  Oregon
 336  Tru Washington            =  +2.48      343  |   +0.93  768 |   +1.56  268 |  +13.20  487 |  Xavier
 337  Colin Porter              =  +2.48      137  |   +1.37  469 |   +1.11  516 |  +21.77  130 |  Marquette
 338  Keitenn Bristow           =  +2.48      147  |   +1.04  665 |   +1.44  334 |  +16.91  297 |  Alabama
 339  Fredrick King             =  +2.46      151  |   +2.02  218 |   +0.45 1104 |  +13.24  483 |  Creighton
 340  Parker Gerrits            =  +2.46      281  |   +0.87  813 |   +1.59  247 |  +15.00  393 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Sebastian Rancik          =  +2.46      349  |   +2.78   59 |   -0.33 1968 |  +15.06  392 |  Florida St.
 342  Antwone Woolfolk          =  +2.45      203  |   +0.46 1197 |   +1.99  125 |  +11.43  606 |  Miami (OH)
 343  Jacob Bannarbie           =  +2.45      244  |   +0.88  794 |   +1.57  258 |  +12.61  524 |  Providence
 344  Kyan Evans                =  +2.44      336  |   +1.66  340 |   +0.79  776 |  +10.29  684 |  Minnesota
 345  Tom Koppens               =  +2.44      210  |   +2.22  156 |   +0.22 1384 |   +8.70  803 |  CSU Bakersfield
 346  Elijah Fisher             =  +2.43      311  |   +1.35  484 |   +1.09  539 |  +12.13  551 |  Seton Hall
 347  Rakim Chaney              =  +2.43      306  |   +0.87  800 |   +1.56  269 |   +7.53  889 |  Valparaiso
 348  Kolby King                =  +2.43      203  |   +1.64  347 |   +0.79  774 |  +18.32  244 |  Auburn
 349  Jared Turner              =  +2.43      260  |   +1.55  378 |   +0.88  693 |   +9.04  772 |  Old Dominion
 350  Andrija Grbovic           =  +2.42      133  |   +1.00  688 |   +1.41  354 |  +21.06  158 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  François Wibaut           =  +2.41      193  |   +1.32  503 |   +1.09  533 |  +10.99  639 |  Penn St.
 352  Joson Sanon               =  +2.40      210  |   +1.97  233 |   +0.43 1117 |  +20.63  170 |  West Virginia
 353  Lateef Patrick Jr         =  +2.39      306  |   +3.01   43 |   -0.62 2291 |  +11.30  614 |  Fordham
 354  Torey Alston              =  +2.39      252  |   +2.83   56 |   -0.44 2100 |  +15.07  390 |  VCU
 355  ROBBIE.AVILA              =  +2.38      132  |   +1.53  392 |   +0.86  711 |  +16.11  333 |  TCU
 356  Jacob Patrick             =  +2.38       97  |   +1.38  466 |   +1.01  592 |  +24.42   70 |  SMU
 357  Jaxon Kohler              =  +2.38      289  |   +2.05  206 |   +0.33 1232 |  +17.01  292 |  BYU
 358  Jaylon Dean-Vines         =  +2.37      204  |   +1.47  413 |   +0.90  679 |  +12.49  532 |  McNeese
 359  Patton Pinkins            =  +2.37      282  |   +0.69  972 |   +1.67  216 |  +20.42  177 |  Ole Miss
 360  Rubén Prey                =  +2.36      317  |   +0.81  861 |   +1.55  272 |  +16.29  326 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Caleb Williams            =  +2.36      240  |   +1.97  235 |   +0.40 1150 |  +15.38  369 |  Georgetown
 362  Ben Kopetzki              =  +2.36      308  |   +1.25  540 |   +1.11  520 |   +5.20 1084 |  App State
 363  Jake Fiegen               =  +2.35      347  |   +0.21 1454 |   +2.15   97 |  +10.60  663 |  Villanova
 364  Alvaro Folgueiras         =  +2.34      271  |   +2.07  201 |   +0.27 1321 |   +9.09  765 |  Louisville
 365  Jake Ensminger            =  +2.34      348  |   +0.71  954 |   +1.63  235 |   +8.70  802 |  Santa Clara
 366  Jaden Toombs              =  +2.33      302  |   +1.88  259 |   +0.45 1103 |  +14.61  412 |  SMU
 367  Jan Vide                  =  +2.33      116  |   +0.51 1146 |   +1.82  168 |  +25.54   56 |  Virginia
 368  Willie Burnett III        =  +2.33       94  |   +0.93  758 |   +1.39  364 |  +25.13   62 |  Mississippi St.
 369  Terry Copeland Jr.        =  +2.32      169  |   -0.03 1696 |   +2.35   65 |  +16.82  300 |  Seton Hall
 370  Benjamin Ahmed            =  +2.32      128  |   +0.83  836 |   +1.49  306 |  +23.98   81 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Braden East               =  +2.32      132  |   +1.12  621 |   +1.20  455 |  +25.44   57 |  Houston
 372  Martin Carrere            =  +2.32      119  |   +1.29  516 |   +1.03  582 |  +28.18   30 |  Virginia
 373  Kanon Catchings           =  +2.32      307  |   +0.97  720 |   +1.35  394 |  +10.02  706 |  Georgia
 374  Drew Cooper               =  +2.31      154  |   +1.13  610 |   +1.18  467 |   +2.31 1351 |  Southeast Mo. St.
 375  Rihards Vavers            =  +2.31      330  |   +1.55  376 |   +0.76  802 |   +5.89 1022 |  Memphis
 376  Jacobe Coleman            =  +2.31      307  |   +0.48 1175 |   +1.83  165 |   +0.33 1532 |  Sam Houston
 377  Matas Deniusas            =  +2.31      241  |   +1.21  572 |   +1.10  522 |  +16.24  328 |  Rhode Island
 378  Jakub Nečas               =  +2.31      278  |   +0.80  873 |   +1.51  290 |  +14.99  394 |  South Carolina
 379  Dominick Stewart          =  +2.31      320  |   +1.48  405 |   +0.83  738 |   +8.30  826 |  Richmond
 380  Baraka Okojie             =  +2.31      302  |   +0.43 1236 |   +1.88  148 |  +15.49  364 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Drew Fielder              =  +2.31      247  |   +2.24  150 |   +0.06 1535 |   +7.60  881 |  Alabama
 382  Alex Mack                 =  +2.30      181  |   +0.60 1057 |   +1.70  205 |   -0.21 1574 |  Canisius
 383  Tahaad Pettiford          =  +2.30      255  |   +1.89  257 |   +0.41 1138 |  +16.56  312 |  Auburn
 384  Jonah Butler              =  +2.30      141  |   +1.34  489 |   +0.96  628 |  +15.28  374 |  Stony Brook
 385  Tyler Johnson             =  +2.29      242  |   +0.71  953 |   +1.58  251 |  +15.88  347 |  Virginia Tech
 386  Jordan Burks              =  +2.29      268  |   +2.33  132 |   -0.03 1652 |  +15.54  359 |  Oklahoma St.
 387  Austin Herro              =  +2.29      250  |   +1.79  296 |   +0.50 1044 |   +9.20  760 |  St. Thomas (MN)
 388  Azavier Robinson          =  +2.29      193  |   +2.52   98 |   -0.24 1879 |  +21.85  128 |  UCLA
 389  Jalen Haynes              =  +2.29      325  |   +2.07  197 |   +0.21 1390 |   +8.78  795 |  Southern Ill.
 390  Jean Aranguren            =  +2.29      265  |   +1.71  319 |   +0.57  983 |  +19.98  186 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Derin Saran               =  +2.28      341  |   +2.69   72 |   -0.42 2068 |   +8.08  846 |  Richmond
 392  Mantas Juzenas            =  +2.27      418  |   +2.09  194 |   +0.18 1417 |   +9.00  778 |  Saint Mary's (CA)
 393  Emmanuel Manyuon          =  +2.27      280  |   +0.14 1526 |   +2.13  102 |   +9.41  739 |  Marshall
 394  Trent Lincoln             =  +2.27      145  |   +0.21 1455 |   +2.06  114 |  +22.56  109 |  TCU
 395  Miro Little               =  +2.25      196  |   +0.65 1012 |   +1.60  242 |  +16.62  309 |  UC Santa Barbara
 396  Bryson Tiller             =  +2.25      294  |   +1.09  632 |   +1.16  485 |  +16.61  310 |  Missouri
 397  Gallagher Placide         =  +2.25      250  |   +1.22  565 |   +1.03  579 |  +18.99  224 |  Wake Forest
 398  Kalu Anya                 =  +2.25      160  |   +0.60 1055 |   +1.64  225 |  +22.30  116 |  Virginia
 399  Xzayvier Brown            =  +2.25      274  |   +0.67  998 |   +1.58  253 |   +8.88  788 |  Oklahoma
 400  Alex Steen                =  +2.25      193  |   +2.39  122 |   -0.14 1779 |  +17.90  260 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Keyshuan Tillery          =  +2.24      357  |   +1.98  228 |   +0.25 1331 |  +10.01  708 |  Charlotte
 402  Antwane Daniels           =  +2.23      148  |   +0.15 1508 |   +2.08  108 |  +13.22  486 |  Kennesaw St.
 403  Evan Ipsaro               =  +2.23      241  |   +1.40  450 |   +0.83  736 |   +9.35  745 |  Miami (OH)
 404  Aaron Bradshaw            =  +2.23      193  |   +0.82  859 |   +1.41  357 |   +5.80 1026 |  Tennessee St.
 405  Khaden Bennett            =  +2.23      321  |   +1.80  290 |   +0.43 1125 |  +13.10  492 |  Wyoming
 406  James Scott               =  +2.22      289  |   +1.48  404 |   +0.74  836 |  +10.95  642 |  Georgia
 407  Lefteris Liotopoulos      =  +2.22      192  |   +0.99  705 |   +1.23  440 |  +18.33  243 |  St. John's (NY)
 408  Davion Thompson           =  +2.21      299  |   +2.09  193 |   +0.12 1476 |  +14.93  398 |  Arkansas
 409  Bol Agu                   =  +2.21      207  |   +1.02  678 |   +1.19  461 |   +2.69 1315 |  FDU
 410  Jalen Cox                 =  +2.21      137  |   +0.42 1246 |   +1.79  173 |  +24.23   76 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Luke Moore                =  +2.21      264  |   +0.80  877 |   +1.41  358 |   +0.57 1489 |  Central Ark.
 412  Tahj Staveskie            =  +2.20      215  |   +0.34 1325 |   +1.86  153 |  +11.72  582 |  Akron
 413  Bryson Howard             =  +2.20       94  |   +0.75  916 |   +1.45  329 |  +23.52   92 |  Duke
 414  Zacch Wiggins             =  +2.20      312  |   +1.34  490 |   +0.86  707 |   +7.40  907 |  Old Dominion
 415  Jaden Matingou            =  +2.20      190  |   +0.35 1317 |   +1.85  159 |  +10.76  653 |  Hawaii
 416  Aaron McGee               =  +2.19      271  |   +1.19  582 |   +1.00  599 |  +10.25  686 |  Arkansas St.
 417  Christian Gurdak          =  +2.19      228  |   +2.03  214 |   +0.16 1436 |  +10.67  660 |  Rutgers
 418  Fedor Zugic               =  +2.19      235  |   +0.64 1023 |   +1.55  273 |  +11.24  619 |  Santa Clara
 419  Jahari Williamson         =  +2.18      303  |   +0.30 1357 |   +1.88  147 |   +7.76  872 |  Pepperdine
 420  Shaun Arnold              =  +2.18      206  |   +1.00  699 |   +1.18  463 |  +10.26  685 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Mading Kuany              =  +2.18      112  |   +1.01  683 |   +1.17  479 |  +19.44  206 |  Georgia
 422  Nikola Dzepina            =  +2.18      328  |   +1.44  429 |   +0.74  825 |   +6.61  962 |  Washington
 423  Blake Buchanan            =  +2.17      214  |   +0.10 1561 |   +2.07  111 |  +20.74  167 |  Iowa St.
 424  Dylan Grant               =  +2.17      213  |   +0.46 1200 |   +1.71  200 |  +14.48  420 |  Charlotte
 425  Jahnathan Lamothe         =  +2.17      240  |   +0.49 1160 |   +1.68  211 |  +10.17  690 |  UNCW
 426  Kalek House               =  +2.17      227  |   +0.66 1002 |   +1.50  293 |  +13.59  466 |  Xavier
 427  Cade Phillips             =  +2.17      125  |   +0.49 1166 |   +1.68  215 |  +30.42   18 |  Texas A&M
 428  Matt Able                 =  +2.16      317  |   +2.02  217 |   +0.14 1453 |   +7.90  860 |  North Carolina
 429  Micah Robinson            =  +2.16      365  |   +2.00  222 |   +0.17 1427 |  +12.99  497 |  TCU
 430  Wes Enis                  =  +2.16      386  |   +1.57  370 |   +0.59  970 |   +8.82  793 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Franck Kepnang            =  +2.15       98  |   -0.07 1731 |   +2.22   83 |  +17.91  259 |  Kentucky
 432  Tajh Ariza                =  +2.15      167  |   +0.85  822 |   +1.29  420 |   +9.24  754 |  Oregon
 433  Tyler Perkins             =  +2.14      355  |   +0.06 1601 |   +2.08  109 |   +9.24  753 |  Villanova
 434  Tavari Johnson            =  +2.14      300  |   +1.74  311 |   +0.40 1146 |   +5.15 1088 |  Col. of Charleston
 435  Jaylen Lawal              =  +2.14      268  |   +0.79  880 |   +1.35  392 |  +13.58  467 |  Tulsa
 436  Colben Landrew            =  +2.14      325  |   +1.14  607 |   +1.00  603 |  +13.88  452 |  UConn
 437  Ted Neal                  =  +2.13      178  |   +0.92  775 |   +1.22  448 |   +9.26  750 |  App State
 438  Jalen Jackson             =  +2.13      336  |   +1.23  549 |   +0.89  682 |  +10.10  700 |  Butler
 439  Logan Carey               =  +2.13      167  |   +1.13  609 |   +0.99  609 |  +12.30  539 |  Saint Joseph's
 440  Jordan Smith Jr           =  +2.12      303  |   +2.31  135 |   -0.19 1821 |  +12.62  523 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Kaspar Sepp               =  +2.12      221  |   +1.31  510 |   +0.82  746 |   +8.86  789 |  Cornell
 442  Markus Burton             =  +2.12      310  |   +1.82  281 |   +0.30 1268 |  +19.29  209 |  Indiana
 443  Chris Loofe               =  +2.12      238  |   +0.73  939 |   +1.39  367 |  +15.11  388 |  Tulsa
 444  Brady Dunlap              =  +2.12      185  |   +0.42 1244 |   +1.70  207 |  +14.50  419 |  Georgia
 445  Roko Prkačin              =  +2.12      275  |   +1.99  227 |   +0.13 1469 |   +7.51  890 |  Penn St.
 446  Luke Wilson               =  +2.12      213  |   +1.37  472 |   +0.75  815 |  +15.26  375 |  Syracuse
 447  Fawaz "Tacko" Ifaola      =  +2.11      177  |   +2.00  221 |   +0.11 1493 |  +10.21  689 |  Fla. Atlantic
 448  Shon Abaev                =  +2.11      191  |   +0.87  809 |   +1.24  436 |  +21.85  127 |  Florida St.
 449  Frankquon Sherman         =  +2.11      217  |   +0.62 1034 |   +1.48  309 |  +17.84  262 |  High Point
 450  Darrion Williams          =  +2.10      254  |   +1.34  487 |   +0.76  798 |  +16.38  316 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Joah Chappelle            =  +2.10      200  |   +0.80  875 |   +1.30  416 |   +7.64  875 |  Tulane
 452  Jahari Long               =  +2.10      291  |   +0.47 1194 |   +1.64  232 |  +11.86  569 |  Wichita St.
 453  Caleb Williams            =  +2.10      194  |   +1.96  240 |   +0.14 1452 |  +16.13  332 |  Auburn
 454  Garwey Dual               =  +2.09      157  |   +1.45  424 |   +0.64  924 |  +11.86  570 |  Syracuse
 455  Jaden Henley              =  +2.09      321  |   -0.29 1942 |   +2.38   60 |  +11.72  581 |  Grand Canyon
 456  Evan Sterck               =  +2.09      202  |   +1.36  477 |   +0.73  841 |   -3.76 1913 |  Jacksonville
 457  Gabe Oldham               =  +2.09      228  |   +0.92  773 |   +1.17  477 |   +5.76 1029 |  Drake
 458  Petar Majstorovic         =  +2.09      299  |   +1.55  380 |   +0.54 1010 |   +7.88  861 |  Pepperdine
 459  Anthony Brown Jr          =  +2.09      182  |   +0.67  990 |   +1.42  351 |  +24.34   72 |  Vanderbilt
 460  Jason Crowe Jr            =  +2.09      344  |   +1.33  498 |   +0.76  808 |  +15.81  348 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Dillan Shaw               =  +2.09      380  |   +1.41  445 |   +0.67  894 |  +12.00  560 |  Arizona St.
 462  Fred Payne                =  +2.08      279  |   +2.83   55 |   -0.75 2419 |   +7.49  892 |  Oregon
 463  Arminas Vilkas            =  +2.07      227  |   +1.26  537 |   +0.82  748 |   +9.03  775 |  UT Martin
 464  Tylik Weeks               =  +2.07      336  |   +0.87  807 |   +1.20  456 |   +5.49 1058 |  Memphis
 465  CJ Brown                  =  +2.07      298  |   +0.97  716 |   +1.09  529 |  +16.44  313 |  High Point
 466  Denzel Aberdeen           =  +2.07      302  |   +2.04  209 |   +0.02 1583 |  +12.13  550 |  Florida
 467  Dez White                 =  +2.06      162  |   +1.76  307 |   +0.30 1266 |   +7.46  898 |  Temple
 468  Jojo McIver               =  +2.06      252  |   +0.78  888 |   +1.27  426 |   +6.66  959 |  Colorado St.
 469  Cole Franklin             =  +2.05      232  |   +1.03  668 |   +1.02  584 |   +7.47  897 |  North Texas
 470  Jacob Lanier              =  +2.05      101  |   +1.09  631 |   +0.96  629 |  +27.46   33 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Christian Hammond         =  +2.05      279  |   +1.91  249 |   +0.13 1467 |  +15.73  352 |  NC State
 472  Avantae Parker            =  +2.05      307  |   +0.88  796 |   +1.17  478 |   +0.37 1525 |  Queens (NC)
 473  Trey Parker               =  +2.05      257  |   +0.21 1447 |   +1.83  164 |  +12.45  535 |  Seton Hall
 474  Ege Demir                 =  +2.04      207  |   +1.02  680 |   +1.03  580 |  +13.39  478 |  Duquesne
 475  Austin Rapp               =  +2.03      224  |   +1.26  536 |   +0.77  784 |   +9.03  774 |  Wisconsin
 476  T.O. Barrett              =  +2.03      146  |   -0.14 1809 |   +2.18   88 |  +25.82   51 |  Vanderbilt
 477  Andrea Holden             =  +2.03      241  |   +1.09  634 |   +0.95  643 |  +12.68  516 |  Wright St.
 478  Jonah Hinton              =  +2.03      300  |   +1.71  320 |   +0.32 1238 |  +13.94  445 |  Rhode Island
 479  Mason Bendinger           =  +2.03      177  |   +1.91  251 |   +0.12 1479 |  +11.76  577 |  Western Mich.
 480  Ayden Evans               =  +2.02      251  |   +0.31 1349 |   +1.71  199 |   +1.10 1445 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Curtis Givens III         =  +2.02      151  |   +0.53 1124 |   +1.49  301 |  +14.22  432 |  Ohio St.
 482  Alex Zakheim              =  +2.02      163  |   +1.22  569 |   +0.80  760 |  +11.37  610 |  Boston U.
 483  Rueben Chinyelu           =  +2.02      259  |   +2.57   87 |   -0.55 2215 |  +13.88  450 |  Florida
 484  Zaide Lowery              =  +2.01      222  |   -0.05 1712 |   +2.06  112 |  +10.11  696 |  Dayton
 485  Isaia Howard              =  +2.01      243  |   +1.65  343 |   +0.36 1198 |  +14.30  425 |  Iowa
 486  Eric Dibami               =  +2.01      163  |   +0.77  903 |   +1.24  437 |  +17.15  286 |  UC Santa Barbara
 487  Zvonimir Ivisic           =  +2.01      126  |   +0.48 1181 |   +1.53  280 |  +27.49   32 |  Illinois
 488  Kendyl Sanders            =  +2.01      127  |   +1.40  453 |   +0.61  944 |  +18.22  249 |  Mississippi St.
 489  Jaden Bailes              =  +2.00      200  |   +0.68  981 |   +1.32  406 |  +15.79  349 |  Seattle U
 490  Justin Begg               =  +2.00      256  |   +1.35  483 |   +0.65  911 |   +0.06 1550 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Nolan Minessale           =  +2.00      209  |   +0.28 1377 |   +1.72  197 |  +19.28  210 |  Marquette
 492  Eduardo Klafke            =  +2.00      336  |   +2.63   80 |   -0.63 2294 |   +9.30  748 |  Butler
 493  Kevin Overton             =  +2.00      229  |   -0.20 1860 |   +2.21   87 |  +17.47  275 |  Auburn
 494  Kamai Samuels             =  +2.00      251  |   +2.31  136 |   -0.31 1954 |   +8.74  797 |  Tennessee Tech
 495  Jovan Milicevic           =  +2.00      314  |   +0.72  945 |   +1.28  424 |  +13.61  465 |  Xavier
 496  Chris Tadjo               =  +2.00      213  |   +0.68  979 |   +1.32  411 |  +12.21  546 |  Santa Clara
 497  Zayden High               =  +2.00      289  |   +0.57 1084 |   +1.43  341 |  +13.93  448 |  South Fla.
 498  Hudson Greer              =  +1.99      226  |   +0.03 1641 |   +1.97  128 |  +10.62  662 |  Creighton
 499  Ofri Naveh                =  +1.99      271  |   +0.99  700 |   +1.00  597 |   +2.86 1302 |  Middle Tenn.
 500  David Douglas Jr.         =  +1.99      311  |   +2.05  205 |   -0.06 1688 |   +5.98 1017 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Aleks Alston              =  +1.98      205  |   +0.94  756 |   +1.04  573 |   +6.81  950 |  UAB
 502  Cameron Williams          =  +1.98       92  |   +0.64 1024 |   +1.34  401 |  +26.05   45 |  Duke
 503  Noah Taitz                =  +1.97      153  |   +0.84  830 |   +1.13  500 |   +3.14 1276 |  Lindenwood
 504  Ousmane Ndiaye            =  +1.97      170  |   +1.79  295 |   +0.18 1415 |  +11.21  621 |  Kentucky
 505  Brett Decker Jr.          =  +1.97      232  |   +1.69  326 |   +0.27 1310 |  +17.00  294 |  Baylor
 506  Peyton Law                =  +1.96      195  |   +0.46 1201 |   +1.50  294 |   +9.22  757 |  South Alabama
 507  Mike Nwoko                =  +1.96      278  |   +0.55 1095 |   +1.41  352 |  +13.77  459 |  Xavier
 508  C.J. Cox                  =  +1.96      297  |   +2.30  137 |   -0.34 1986 |   +8.16  839 |  Purdue
 509  Barrington Hargress       =  +1.96      355  |   +1.65  344 |   +0.31 1264 |   +7.35  911 |  Colorado
 510  Tate Sage                 =  +1.96      218  |   +1.22  566 |   +0.74  831 |  +16.36  318 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Dusty Stromer             =  +1.96      349  |   +1.56  373 |   +0.40 1151 |   +9.07  768 |  San Diego
 512  Jevon Hill                =  +1.96      229  |   +1.99  225 |   -0.04 1653 |  +11.88  567 |  San Diego
 513  Sharron Young             =  +1.95      291  |   +0.50 1154 |   +1.46  322 |   +3.40 1256 |  Western Ky.
 514  Andrew Phillips           =  +1.95      181  |   +1.93  244 |   +0.02 1593 |  +20.98  159 |  George Washington
 515  ZZ Clark                  =  +1.95      204  |   +1.13  612 |   +0.82  744 |   +4.39 1161 |  William & Mary
 516  Caleb Embeya              =  +1.95      195  |   +1.37  471 |   +0.58  979 |  +11.55  595 |  Towson
 517  Brandon Lee               =  +1.94      268  |   +2.05  207 |   -0.11 1736 |   +8.91  784 |  James Madison
 518  Andrew Meadow             =  +1.94      262  |   +1.96  236 |   -0.02 1641 |   +6.87  947 |  Oregon
 519  Jax Kerr                  =  +1.94      189  |   +1.88  261 |   +0.06 1544 |  +18.17  250 |  Saint Louis
 520  Quel'Ron House            =  +1.94      236  |   +1.62  356 |   +0.32 1239 |  +16.32  324 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Enel St. Bernard          =  +1.93      259  |   +0.97  719 |   +0.96  626 |   +0.37 1524 |  Sam Houston
 522  Brayden Gross             =  +1.93      210  |   +2.17  169 |   -0.24 1883 |   +6.38  980 |  NIU
 523  Tristan Beckford          =  +1.93      235  |   +1.62  353 |   +0.31 1260 |   +7.48  896 |  Bowling Green
 524  Tre Holloman              =  +1.92      293  |   +0.96  734 |   +0.97  621 |  +10.14  692 |  Grand Canyon
 525  Jackson Fields            =  +1.92      260  |   +1.74  312 |   +0.19 1409 |   +9.67  727 |  Georgia Tech
 526  Daniel Jacobsen           =  +1.92      315  |   +1.76  304 |   +0.16 1440 |   +7.98  853 |  Purdue
 527  Luca Vincini              =  +1.91      133  |   +0.84  831 |   +1.07  553 |  +17.33  279 |  San Diego St.
 528  Brigham Rogers            =  +1.91      297  |   +0.14 1528 |   +1.77  178 |  +19.68  193 |  Murray St.
 529  Brogan Madson             =  +1.91      225  |   +1.10  629 |   +0.81  755 |   +9.24  755 |  St. Thomas (MN)
 530  Xavier Edmonds            =  +1.90      270  |   +1.01  686 |   +0.90  680 |  +14.71  408 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Patrick Wessler           =  +1.90      320  |   +1.64  350 |   +0.27 1315 |   +9.25  752 |  UNCW
 532  Joe Sterling              =  +1.90      145  |   +1.26  535 |   +0.64  925 |  +24.66   66 |  Texas
 533  Dylan Ducommun            =  +1.90      225  |   +0.97  723 |   +0.93  654 |   +2.09 1367 |  Buffalo
 534  Elyjah Freeman            =  +1.90      269  |   +1.05  650 |   +0.85  721 |  +20.84  166 |  Texas
 535  Skyy Clark                =  +1.90      356  |   +1.86  265 |   +0.04 1570 |  +16.72  305 |  LSU
 536  Teodor Simic              =  +1.89      185  |   +1.33  496 |   +0.56  999 |   +4.44 1155 |  UT Arlington
 537  Gavin Placide             =  +1.89      357  |   +0.78  892 |   +1.11  512 |  +15.35  371 |  Wake Forest
 538  Anthony Felesi            =  +1.89      290  |   -0.24 1890 |   +2.13  101 |  +14.35  424 |  Oklahoma St.
 539  Aziz Olajuwon             =  +1.89      280  |   +1.59  364 |   +0.30 1278 |  +10.42  672 |  Stanford
 540  Elzie Harrington          =  +1.89      284  |   +1.20  576 |   +0.69  875 |  +12.26  540 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Jimmie Williams           =  +1.89      229  |   +1.48  406 |   +0.41 1141 |  +11.09  630 |  Ohio St.
 542  Reed Bailey               =  +1.89      140  |   +0.80  870 |   +1.08  544 |  +19.48  203 |  St. John's (NY)
 543  Chuck Bailey III          =  +1.88      276  |   +1.23  552 |   +0.64  921 |   +8.67  806 |  Delaware
 544  Austin Swartz             =  +1.87      323  |   +0.67  999 |   +1.21  452 |   +9.03  773 |  Creighton
 545  Bangot Dak                =  +1.87      167  |   +1.02  676 |   +0.85  717 |  +24.41   71 |  Vanderbilt
 546  Preston Squire            =  +1.87      226  |   +0.27 1383 |   +1.59  245 |   +7.77  871 |  Bowling Green
 547  Chris Davis Jr            =  +1.86      346  |   +1.44  427 |   +0.42 1129 |  +10.88  646 |  South Fla.
 548  Efe Demirel               =  +1.86      264  |   +0.48 1179 |   +1.39  372 |  +11.79  574 |  Grand Canyon
 549  Mekhi Wallace             =  +1.86       95  |   +1.25  539 |   +0.61  945 |   +3.37 1258 |  A&M-Corpus Christi
 550  Spencer Mahoney           =  +1.86      130  |   +0.98  713 |   +0.88  688 |   +4.66 1136 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Boden Kapke               =  +1.85      221  |   +1.46  418 |   +0.39 1161 |  +16.07  336 |  Nebraska
 552  Roman Siulepa             =  +1.85      150  |   -0.11 1776 |   +1.96  129 |  +21.34  147 |  Ole Miss
 553  CJ Worsham                =  +1.84      171  |   +1.38  460 |   +0.46 1089 |   +2.31 1350 |  A&M-Corpus Christi
 554  Matthew Willenborg        =  +1.84      257  |   +1.31  507 |   +0.53 1025 |   +5.31 1076 |  Cal St. Fullerton
 555  DeWayne Brown II          =  +1.84      299  |   +0.17 1497 |   +1.68  213 |   +6.98  941 |  Tennessee
 556  Trey Green                =  +1.84      347  |   +2.11  190 |   -0.27 1912 |  +11.46  602 |  Saint Louis
 557  Jaden Brown               =  +1.84      135  |   +0.19 1469 |   +1.64  224 |  +12.72  513 |  Fairfield
 558  Iyran Francis Jr.         =  +1.83      210  |   +0.98  707 |   +0.85  716 |   +8.93  782 |  Louisiana Tech
 559  Nordin Kapic              =  +1.83      320  |   +1.63  352 |   +0.20 1400 |   +1.27 1434 |  Campbell
 560  Sekou Konneh              =  +1.83      212  |   +1.77  302 |   +0.06 1540 |  +12.94  498 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Corey Stephenson          =  +1.83      292  |   +0.67  997 |   +1.16  488 |  +18.29  245 |  Ole Miss
 562  Elias Rapieque            =  +1.82      165  |   -0.71 2355 |   +2.53   49 |   +8.81  794 |  Loyola Chicago
 563  Imanuel Zorgvol           =  +1.82      201  |   +0.56 1085 |   +1.26  433 |   +1.43 1420 |  Hofstra
 564  Acen Jimenez              =  +1.82      138  |   +1.33  497 |   +0.49 1066 |   +9.97  709 |  Dartmouth
 565  Austin Maurer             =  +1.82      252  |   -0.86 2488 |   +2.68   34 |   +9.20  761 |  Stanford
 566  Ari Fulton                =  +1.81      291  |   +0.93  760 |   +0.88  690 |  +11.49  599 |  St. Bonaventure
 567  Jack Benter               =  +1.81      270  |   +1.32  500 |   +0.49 1059 |   +9.01  777 |  Purdue
 568  Trent Perry               =  +1.81      128  |   +2.14  175 |   -0.33 1974 |  +17.57  273 |  Kansas
 569  Bobby Durkin              =  +1.81      266  |   +1.40  452 |   +0.41 1133 |  +11.08  632 |  Minnesota
 570  Mark Morano               =  +1.81      190  |   +0.70  963 |   +1.11  519 |  +19.72  192 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Ilija Milijasevic         =  +1.80      252  |   +1.23  553 |   +0.57  985 |  +11.57  591 |  Wright St.
 572  Kash Polk                 =  +1.80      181  |   +1.12  617 |   +0.68  893 |   +4.60 1142 |  Jacksonville St.
 573  Martin Kalu               =  +1.80      236  |   +1.26  538 |   +0.54 1011 |   +4.60 1140 |  Col. of Charleston
 574  Braeden Shrewsberry       =  +1.79      373  |   +2.40  119 |   -0.60 2276 |  +10.68  657 |  Notre Dame
 575  Jonathan Barton           =  +1.79      181  |   -0.47 2123 |   +2.26   76 |  +10.93  643 |  Towson
 576  Sader Servilus            =  +1.79      118  |   +0.50 1155 |   +1.29  422 |  +12.80  508 |  Valparaiso
 577  Trey McKenney             =  +1.78      401  |   +2.20  158 |   -0.42 2074 |   +6.23  996 |  Michigan
 578  Myles Rigsby              =  +1.78      280  |   -0.22 1875 |   +2.00  124 |  +12.55  529 |  Tulsa
 579  Conrad Martinez           =  +1.78      176  |   +0.73  933 |   +1.04  570 |  +18.89  230 |  High Point
 580  DeShawn Harris-Smith      =  +1.78      327  |   +0.35 1309 |   +1.42  346 |   +6.01 1015 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Isaiah Elohim             =  +1.77      259  |   +1.12  614 |   +0.65  918 |  +15.17  387 |  Virginia Tech
 582  Aden Holloway             =  +1.77      280  |   +1.58  368 |   +0.19 1406 |   +3.71 1229 |  Alabama
 583  Josh Scovens              =  +1.77      385  |   +1.02  677 |   +0.75  814 |  +12.66  518 |  Davidson
 584  Legend Smiley             =  +1.77      317  |   +2.50  100 |   -0.73 2408 |  +16.09  334 |  Oregon St.
 585  Jason Scott               =  +1.77       98  |   +1.68  328 |   +0.09 1518 |   +2.91 1295 |  Cal Poly
 586  Braden Pierce             =  +1.76      201  |   +0.36 1300 |   +1.40  362 |   +7.19  923 |  Col. of Charleston
 587  RJ Johnson                =  +1.76      296  |   +0.26 1390 |   +1.50  297 |   +9.87  719 |  Mississippi St.
 588  Andrew Alekseyenko        =  +1.76      234  |   +0.49 1165 |   +1.27  428 |   +1.22 1437 |  Colgate
 589  Jeremiah Anderson         =  +1.76      227  |   +0.81  866 |   +0.96  634 |   +1.28 1432 |  Merrimack
 590  Logan Imes                =  +1.76      250  |   +0.73  936 |   +1.03  581 |  +10.72  656 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Tristian Ford             =  +1.76      326  |   +2.49  104 |   -0.74 2411 |   +7.92  856 |  Dayton
 592  Owen Freeman              =  +1.76      161  |   +2.20  163 |   -0.44 2095 |  +16.68  306 |  Auburn
 593  Styles Phipps             =  +1.75      284  |   +0.46 1207 |   +1.29  421 |  +12.24  541 |  Nevada
 594  Maper Maker               =  +1.75      100  |   +2.02  216 |   -0.28 1921 |  +21.82  129 |  Arkansas
 595  Trey Pearson              =  +1.75      139  |   +0.39 1274 |   +1.35  388 |  +22.13  119 |  High Point
 596  Cooper Bowser             =  +1.74      290  |   +0.27 1387 |   +1.47  312 |  +14.06  436 |  Arkansas
 597  Brad Longcor III          =  +1.74      313  |   +1.84  275 |   -0.10 1727 |   +8.24  833 |  Santa Clara
 598  CJ Shaw                   =  +1.73      219  |   +0.24 1412 |   +1.49  299 |  +14.77  404 |  UC Santa Barbara
 599  Jakub Szumert             =  +1.73      254  |   +0.30 1359 |   +1.43  340 |  +15.46  366 |  SMU
 600  Aaron McBride             =  +1.73      275  |   +0.46 1208 |   +1.27  427 |   +5.61 1040 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Niccolo Moretti           =  +1.73      291  |   +1.34  493 |   +0.39 1154 |  +10.59  664 |  Lamar University
 602  Justin Pippen             =  +1.73      313  |   +1.85  268 |   -0.12 1757 |   +7.83  868 |  Ohio St.
 603  Amani Hansberry           =  +1.73      316  |   +1.68  331 |   +0.05 1562 |  +13.88  451 |  Virginia Tech
 604  Marcus Spears Jr.         =  +1.72      240  |   +0.23 1425 |   +1.49  298 |  +20.06  185 |  Texas
 605  Jaxon Johnson             =  +1.72      147  |   +1.02  679 |   +0.70  868 |   +9.38  743 |  Utah
 606  Arne Osojnik              =  +1.72      109  |   -0.02 1689 |   +1.74  190 |   +4.80 1121 |  Northwestern St.
 607  Jace Whiting              =  +1.72      218  |   +1.42  441 |   +0.30 1284 |  +10.34  682 |  UTEP
 608  DeMarcus Surratt          =  +1.71      201  |   +0.97  718 |   +0.74  829 |   +0.01 1553 |  Bellarmine
 609  Joshua Dent               =  +1.71      412  |   +1.81  286 |   -0.10 1724 |   +8.08  847 |  Saint Mary's (CA)
 610  KJ Younger                =  +1.71      182  |   +0.79  882 |   +0.92  665 |  +16.66  307 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Kyle Jorgensen            =  +1.71      321  |   +0.61 1048 |   +1.10  524 |   +5.61 1043 |  Colorado St.
 612  Jake Wahlin               =  +1.71      266  |   +0.74  930 |   +0.97  617 |  +15.19  384 |  BYU
 613  Kaden Gumbs               =  +1.70      226  |   +0.96  732 |   +0.74  820 |  +19.50  202 |  Texas St.
 614  Eric Michaels             =  +1.70      238  |   +0.41 1250 |   +1.29  423 |   +4.40 1159 |  American
 615  Marcus Millender          =  +1.69      302  |   +1.30  512 |   +0.39 1156 |   +9.88  718 |  Georgia
 616  Chaz Watson               =  +1.69      244  |   +1.42  443 |   +0.28 1308 |   +7.73  873 |  Arkansas St.
 617  Qayden Samuels            =  +1.69      232  |   +1.82  283 |   -0.12 1760 |   +6.01 1014 |  Alabama
 618  Tyler Bike                =  +1.69      367  |   +0.33 1331 |   +1.36  387 |   +0.11 1548 |  New Hampshire
 619  Derwin Hodge              =  +1.69      160  |   +0.53 1126 |   +1.16  484 |   +4.31 1175 |  South Carolina St.
 620  Braydon Hawthorne         =  +1.69      161  |   +1.04  659 |   +0.65  917 |  +11.65  587 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Layne Taylor              =  +1.69      383  |   +1.00  692 |   +0.69  881 |   +5.20 1085 |  Arkansas St.
 622  Max Weisbrod              =  +1.69      340  |   +3.35   21 |   -1.66 3016 |   +4.97 1110 |  NIU
 623  Finley Bizjack            =  +1.68      250  |   +0.57 1083 |   +1.11  513 |  +15.52  360 |  West Virginia
 624  Tristan Vukotic           =  +1.68      106  |   +1.20  575 |   +0.48 1073 |  +13.53  471 |  Rice
 625  Arden Conyers             =  +1.68      179  |   +0.94  750 |   +0.74  833 |  +14.22  431 |  Charlotte
 626  Samis Calderon            =  +1.68      242  |   +0.13 1540 |   +1.56  267 |   +9.60  731 |  Butler
 627  Cord Stansberry           =  +1.68       96  |   +1.05  647 |   +0.62  934 |  +19.18  215 |  Missouri
 628  Koren Johnson             =  +1.68      144  |   +0.19 1477 |   +1.49  303 |   +9.93  711 |  Portland St.
 629  Efeosa Oliogu-Elabor      =  +1.67      242  |   +0.83  848 |   +0.85  720 |  +15.56  357 |  George Mason
 630  Brooklyn Hicks            =  +1.67      302  |   +0.55 1091 |   +1.12  507 |   +2.39 1341 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Anthony Ponga             =  +1.67      250  |   +1.28  523 |   +0.39 1168 |   +4.35 1168 |  Cal St. Fullerton
 632  Panagiotis Pagonis        =  +1.67      223  |   +0.67  993 |   +1.00  601 |   +3.80 1221 |  Drexel
 633  Garret Dutro              =  +1.67      131  |   +0.87  805 |   +0.80  761 |   +2.07 1370 |  Montana
 634  Max Vanlaningham          =  +1.66      112  |   +0.17 1493 |   +1.49  300 |   +3.94 1209 |  Long Beach St.
 635  Jimmy Oladokun Jr.        =  +1.66      246  |   +0.14 1527 |   +1.52  284 |   +7.54  887 |  Rice
 636  Connor Igoe               =  +1.66      326  |   -0.10 1762 |   +1.76  181 |   +7.24  919 |  Columbia
 637  Michael Phillips II       =  +1.66      134  |   +0.69  973 |   +0.96  623 |  +23.11   97 |  Marquette
 638  Josh Pascarelli           =  +1.65      365  |   +0.33 1335 |   +1.32  407 |   +3.58 1237 |  Colorado St.
 639  Kobi Pearson              =  +1.65      136  |   +0.52 1136 |   +1.13  504 |  +10.83  649 |  SFA
 640  Jackson Keith             =  +1.65      226  |   +0.91  778 |   +0.74  832 |  +13.45  477 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Isaiah Sy                 =  +1.64      203  |   -0.12 1783 |   +1.76  180 |  +12.64  521 |  San Diego St.
 642  Rikus Schulte             =  +1.64      178  |   +1.07  640 |   +0.57  990 |  +12.93  500 |  Fordham
 643  Jaland Lowe               =  +1.63      384  |   +1.84  272 |   -0.21 1858 |  +10.38  680 |  Georgetown
 644  Filip Petkovski           =  +1.63      250  |   +0.71  951 |   +0.92  666 |   +7.36  910 |  UT Martin
 645  Juslin Bodo Bodo          =  +1.63      150  |   +1.15  605 |   +0.48 1075 |  +18.09  254 |  Baylor
 646  Emmanuel Kanga            =  +1.63      189  |   +0.24 1411 |   +1.38  374 |  +16.32  322 |  George Mason
 647  Eric Mahaffey             =  +1.62      176  |   +0.56 1086 |   +1.06  561 |  +14.88  401 |  Cincinnati
 648  Courterius Scott          =  +1.62      116  |   -0.53 2187 |   +2.15   96 |  +11.89  565 |  SFA
 649  Kyran Tilley              =  +1.62      288  |   +0.21 1453 |   +1.41  353 |   +6.40  976 |  Louisiana Tech
 650  Magoon Gwath              =  +1.62      217  |   -0.04 1703 |   +1.66  218 |  +14.20  433 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  DJ Hudson                 =  +1.62      104  |   +1.25  544 |   +0.37 1190 |  +16.98  296 |  UIC
 652  Mekhi Mason               =  +1.62      364  |   +1.17  595 |   +0.44 1110 |   +8.11  843 |  San Jose St.
 653  Terrence Hill Jr.         =  +1.62      284  |   +0.05 1610 |   +1.56  262 |   +7.61  878 |  Tennessee
 654  Elisee Assui              =  +1.62      239  |   +1.12  616 |   +0.49 1061 |  +13.50  473 |  Florida St.
 655  Zach Bleshoy              =  +1.61      223  |   +1.65  341 |   -0.04 1654 |   +7.54  886 |  Chattanooga
 656  Aiden Argabright          =  +1.61      327  |   +0.87  802 |   +0.74  838 |   +7.28  915 |  Richmond
 657  Jayden Tyler              =  +1.60      160  |   +0.43 1233 |   +1.17  476 |   +0.50 1503 |  Youngstown St.
 658  Brewer Carruth            =  +1.60      111  |   -0.11 1770 |   +1.71  201 |   +4.34 1171 |  Southern Miss.
 659  Harry Bates               =  +1.60      219  |   +0.30 1356 |   +1.30  419 |   +0.45 1513 |  Denver
 660  Money Williams            =  +1.60      291  |   +1.21  573 |   +0.39 1164 |   +9.85  720 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Aleksas Bieliauskas       =  +1.60      261  |   +0.23 1435 |   +1.37  381 |  +11.15  625 |  South Carolina
 662  Noah Barnett              =  +1.59      303  |   +2.57   88 |   -0.97 2623 |   +0.78 1473 |  Vermont
 663  Jaxson Thompson           =  +1.59      292  |   +1.48  409 |   +0.11 1487 |   +6.17 1002 |  Rice
 664  Sam Hughes                =  +1.59      325  |   +0.51 1142 |   +1.08  549 |   +4.25 1178 |  Boston U.
 665  Justin Nordin             =  +1.59      126  |   +0.12 1546 |   +1.47  316 |   +0.96 1453 |  Navy
 666  Jayden Thomas             =  +1.59      159  |   +0.65 1010 |   +0.93  655 |   +3.19 1272 |  North Dakota
 667  Tariq Francis             =  +1.58      272  |   +1.42  444 |   +0.17 1425 |   +8.44  822 |  Rutgers
 668  TJ Nadeau                 =  +1.58      294  |   +1.05  652 |   +0.53 1022 |   +3.79 1223 |  Tulane
 669  Jake Wilkins              =  +1.58      259  |   +1.19  581 |   +0.39 1163 |   +9.32  746 |  California
 670  Matas Buteliauskas        =  +1.58       91  |   -0.29 1947 |   +1.88  149 |  +10.10  699 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Jordan Frison             =  +1.58      254  |   +1.68  332 |   -0.10 1725 |  +10.67  661 |  Wichita St.
 672  Jaquay Randolph           =  +1.58      321  |   +1.21  570 |   +0.36 1195 |   +0.49 1506 |  Portland St.
 673  Dorian Grosber            =  +1.58      420  |   +0.92  772 |   +0.66  909 |   +0.38 1522 |  Northeastern
 674  Rashad King               =  +1.58      418  |   +0.68  986 |   +0.90  676 |   +0.35 1529 |  Northeastern
 675  Deron Rippey Jr.          =  +1.57      128  |   +0.06 1605 |   +1.51  288 |  +18.11  252 |  Duke
 676  Paulius Murauskas         =  +1.57      391  |   +0.99  701 |   +0.58  973 |  +11.44  604 |  Arizona St.
 677  Amare Bynum               =  +1.57      382  |   +2.18  168 |   -0.61 2278 |   +7.81  870 |  Ohio St.
 678  Riley Kugel               =  +1.57      261  |   +1.80  291 |   -0.23 1870 |   +7.39  908 |  UCF
 679  Ian Jackson               =  +1.57      315  |   +0.60 1053 |   +0.96  627 |  +15.20  379 |  St. John's (NY)
 680  Darrel Yepdo              =  +1.56      163  |   +1.07  641 |   +0.49 1056 |   +4.10 1190 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Macon Emory               =  +1.56      192  |   +0.72  949 |   +0.85  718 |  +14.56  415 |  Tulsa
 682  Gavin Sykes               =  +1.56      254  |   +0.23 1429 |   +1.34  404 |  +12.45  536 |  TCU
 683  AJ Levine                 =  +1.56      127  |   +0.42 1241 |   +1.14  499 |   +8.94  781 |  Penn
 684  Malachi Richmond          =  +1.56      195  |   +1.02  675 |   +0.54 1018 |   -2.74 1805 |  Eastern Wash.
 685  Alex Dickeson             =  +1.56      310  |   +1.17  599 |   +0.39 1162 |   +7.99  852 |  Colorado
 686  BJ Plummer                =  +1.55      208  |   -0.01 1684 |   +1.56  263 |   -0.39 1583 |  North Florida
 687  Justin Neely              =  +1.55      196  |   +1.99  226 |   -0.43 2086 |   +9.41  738 |  Colorado
 688  Yanis Bamba               =  +1.55      169  |   -0.73 2375 |   +2.28   75 |   -0.34 1580 |  Maine
 689  Renars Sondors            =  +1.55      179  |   +2.10  192 |   -0.55 2210 |  +12.21  545 |  Wyoming
 690  Davion Hill               =  +1.54      241  |   +2.04  212 |   -0.49 2156 |  +10.74  655 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Chase Walker              =  +1.54      191  |   +2.76   63 |   -1.22 2781 |   +8.62  809 |  Illinois St.
 692  Will Felton               =  +1.54      211  |   +0.40 1269 |   +1.14  497 |   +7.56  884 |  N.C. A&T
 693  Eli Herbert               =  +1.53      228  |   +1.52  394 |   +0.01 1601 |   +4.53 1146 |  Liberty
 694  Bruno Alocen              =  +1.53      163  |   +0.32 1343 |   +1.21  450 |   +9.00  779 |  Valparaiso
 695  Grayson Grove             =  +1.53      207  |   +1.67  335 |   -0.14 1780 |  +11.45  603 |  Minnesota
 696  Josh Gatete               =  +1.53      189  |   +0.95  746 |   +0.58  976 |   +5.65 1035 |  Air Force
 697  Mekhi Lowery              =  +1.53      281  |   +0.66 1006 |   +0.87  701 |   +8.86  790 |  UIC
 698  Jelani Hamilton           =  +1.53      230  |   +2.13  184 |   -0.60 2271 |   +5.29 1078 |  Fla. Atlantic
 699  Mark Mitchell             =  +1.52      242  |   +1.53  389 |   -0.01 1623 |  +16.33  321 |  Missouri
 700  Adrian Myers              =  +1.52      257  |   +0.44 1226 |   +1.08  545 |   +7.98  854 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Christian Jeffrey         =  +1.52      209  |   -0.70 2347 |   +2.22   84 |   +8.88  787 |  Loyola Chicago
 702  RJ Smith                  =  +1.52      183  |   -0.17 1834 |   +1.69  209 |  +14.26  428 |  UC Santa Barbara
 703  Kennard Davis Jr.         =  +1.52      294  |   +0.44 1221 |   +1.07  551 |  +13.39  479 |  Missouri
 704  Isaiah Brown              =  +1.52      138  |   +0.95  740 |   +0.57  995 |  +14.00  439 |  Florida
 705  Naithan George            =  +1.51      391  |   +0.67  988 |   +0.84  728 |  +11.79  575 |  Pittsburgh
 706  Jermaine Washington       =  +1.51      284  |   +0.42 1245 |   +1.09  530 |   -1.71 1715 |  New Mexico St.
 707  DaKari Spear              =  +1.50      157  |   -1.01 2603 |   +2.51   50 |  +23.22   95 |  Texas Tech
 708  Jadis Jones               =  +1.50      175  |   -0.18 1838 |   +1.68  214 |  +12.08  556 |  Southern California
 709  Ishan Sharma              =  +1.50      349  |   +1.85  269 |   -0.35 1996 |  +11.40  609 |  Saint Louis
 710  Makaih Williams           =  +1.50      173  |   +1.03  667 |   +0.47 1085 |  +15.90  346 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Ahmere Carson             =  +1.49      259  |   +1.02  674 |   +0.47 1081 |   -0.09 1566 |  Green Bay
 712  Tyrell Ward               =  +1.49      115  |   +1.11  626 |   +0.38 1177 |  +19.12  218 |  VCU
 713  Parker Robinson           =  +1.49      123  |   +1.23  555 |   +0.26 1324 |  +20.72  168 |  Oklahoma St.
 714  Mason Klabo               =  +1.49      252  |   +2.28  144 |   -0.79 2453 |   +7.43  901 |  Illinois St.
 715  Tanner Toolson            =  +1.49      294  |   +1.96  242 |   -0.46 2128 |  +13.57  468 |  TCU
 716  Amarri Monroe             =  +1.49      211  |   +1.76  303 |   -0.27 1915 |  +14.05  437 |  Syracuse
 717  Jayden Jones              =  +1.49      187  |   -0.16 1822 |   +1.65  220 |   +1.94 1386 |  Tennessee St.
 718  Bubz Alvarez              =  +1.48      187  |   +0.76  910 |   +0.72  846 |   +7.45  899 |  Houston Christian
 719  Edwin Suarez Jr.          =  +1.48       96  |   +1.59  366 |   -0.11 1738 |   +6.18 1001 |  Temple
 720  Koree Cotton              =  +1.48      263  |   +0.01 1662 |   +1.47  314 |  +13.86  455 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Michael Zanoni            =  +1.48      368  |   +1.47  411 |   +0.01 1607 |   +3.90 1214 |  Penn
 722  Brayden O'Connor          =  +1.48      324  |   -0.10 1759 |   +1.57  256 |  +13.35  480 |  George Mason
 723  Jordy Barnes              =  +1.47      287  |   +0.47 1191 |   +1.00  596 |   +3.99 1200 |  Utah Valley
 724  Kajus Kublickas           =  +1.47      268  |   +0.53 1120 |   +0.94  647 |   +1.09 1447 |  South Dakota
 725  David Tubek               =  +1.47      246  |   +0.63 1030 |   +0.84  729 |   -1.97 1737 |  USC Upstate
 726  Malachi Moreno            =  +1.46      281  |   +2.20  160 |   -0.73 2409 |   +6.65  960 |  Kentucky
 727  Caden Wilkins             =  +1.46      233  |   +1.38  463 |   +0.08 1521 |   +7.22  921 |  St. Thomas (MN)
 728  M.J. Wardlow              =  +1.46      171  |   +1.53  387 |   -0.07 1693 |   +9.12  764 |  Lamar University
 729  Maxim Klitschko           =  +1.46      159  |   +0.82  851 |   +0.64  928 |   +6.35  984 |  East Carolina
 730  CJ O'Hara                 =  +1.46      267  |   +0.76  908 |   +0.69  871 |  +10.42  673 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  PJ Haggerty               =  +1.45      323  |   +0.15 1518 |   +1.31  414 |  +10.98  640 |  Texas A&M
 732  Teagan Moore              =  +1.45      279  |   +0.46 1206 |   +0.99  605 |   +3.31 1263 |  Western Ky.
 733  Chadlyn Traylor           =  +1.45      226  |   +0.96  726 |   +0.48 1074 |  +12.46  534 |  Wright St.
 734  Josiah Sanders            =  +1.44       99  |   +1.34  485 |   +0.10 1502 |   -0.00 1559 |  Montana
 735  Elliot Cadeau             =  +1.44      383  |   +0.34 1326 |   +1.10  523 |   +6.57  965 |  Michigan
 736  Elijah Price              =  +1.44      299  |   +1.12  620 |   +0.32 1246 |  +10.56  668 |  Nevada
 737  Denton Forsythe           =  +1.44      145  |   +0.50 1152 |   +0.94  649 |  +16.01  341 |  Tulsa
 738  Davante Hackett           =  +1.43      193  |   +1.23  558 |   +0.21 1397 |   +7.48  895 |  Tennessee Tech
 739  Todd Brogna               =  +1.43      252  |   -0.01 1682 |   +1.44  336 |   -0.97 1633 |  Merrimack
 740  Morris Ugusuk             =  +1.43      274  |   +1.73  313 |   -0.30 1946 |   +6.42  975 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Diego Trejo-Delgado       =  +1.43      163  |   +0.98  709 |   +0.45 1105 |   +2.09 1366 |  Idaho
 742  Dominic Eason             =  +1.42      219  |   +1.08  637 |   +0.34 1216 |   +8.18  837 |  Lamar University
 743  Michael Mora              =  +1.42      218  |   +0.58 1071 |   +0.84  725 |  +12.80  510 |  Wyoming
 744  Brant Byers               =  +1.42      232  |   +0.03 1640 |   +1.39  370 |   +6.96  943 |  Penn St.
 745  Lino Mark                 =  +1.42      275  |   +1.34  488 |   +0.08 1524 |   +8.24  832 |  Rutgers
 746  Rob Lee Jr.               =  +1.41      225  |   +1.05  648 |   +0.36 1202 |   +7.63  877 |  Western Mich.
 747  Rolyns Aligbe             =  +1.41      174  |   -0.21 1865 |   +1.62  238 |  +15.65  355 |  Xavier
 748  Roor Akhuar               =  +1.41      199  |   +0.30 1355 |   +1.10  521 |  +11.25  617 |  Fordham
 749  Tyler Jackson             =  +1.41      130  |   +0.95  744 |   +0.46 1095 |   -1.23 1657 |  Hampton
 750  Pop Isaacs                =  +1.40      297  |   +0.70  964 |   +0.71  865 |   +8.71  800 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Davion Hannah             =  +1.40      151  |   -0.54 2194 |   +1.94  135 |  +16.87  299 |  South Carolina
 752  Kai Shinholster           =  +1.40      151  |   +0.48 1174 |   +0.92  667 |   +6.13 1005 |  Minnesota
 753  Louie Semona              =  +1.40      151  |   +1.16  602 |   +0.24 1353 |  +10.38  679 |  Illinois St.
 754  Derek Rollins             =  +1.40      127  |   +0.61 1049 |   +0.79  772 |   +1.26 1435 |  Lindenwood
 755  Corneilous Williams       =  +1.39      183  |   +2.20  162 |   -0.80 2467 |   +5.32 1072 |  Memphis
 756  Elijah Moore              =  +1.39      296  |   +1.29  521 |   +0.11 1494 |   +7.60  879 |  McNeese
 757  Dominik Robinson          =  +1.39      132  |   +1.29  514 |   +0.09 1506 |   +4.35 1169 |  Washington St.
 758  Hayden Tibbits            =  +1.39      434  |   +1.96  239 |   -0.57 2236 |   +5.59 1045 |  St. Thomas (MN)
 759  Aleksa Milenkovic         =  +1.39      127  |   +0.48 1176 |   +0.91  673 |   +3.44 1254 |  California Baptist
 760  Kachi Nzeh                =  +1.39      286  |   +0.23 1430 |   +1.16  489 |   +5.58 1046 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Taj Manning               =  +1.38      151  |   +0.39 1276 |   +0.99  606 |  +20.69  169 |  Iowa St.
 762  Shane Pendergrass         =  +1.38      153  |   +0.64 1020 |   +0.74  823 |  +17.01  293 |  George Mason
 763  Derrion Reid              =  +1.38      299  |   +0.15 1512 |   +1.23  443 |   +8.93  783 |  Oklahoma
 764  Ladji Coulibaly           =  +1.38      132  |   +0.44 1230 |   +0.94  646 |  +15.99  343 |  Seattle U
 765  Rob Dockery               =  +1.38      236  |   +0.19 1472 |   +1.19  462 |   +4.39 1160 |  La Salle
 766  Jalen Pitre               =  +1.38      141  |   +0.91  776 |   +0.46 1090 |   +3.04 1287 |  Buffalo
 767  Will Heimbrodt            =  +1.38      330  |   -0.13 1798 |   +1.51  289 |  +12.23  543 |  Seattle U
 768  Jurian Dixon              =  +1.37       96  |   +0.90  779 |   +0.47 1084 |  +23.65   87 |  Virginia
 769  Garrett Johnson           =  +1.37      292  |   +1.71  322 |   -0.33 1975 |  +10.39  676 |  South Fla.
 770  Bubu Benjamin             =  +1.37      260  |   +0.27 1385 |   +1.10  526 |   +6.49  971 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Jeremiah Jackson          =  +1.37      319  |   +1.90  255 |   -0.53 2192 |   +6.67  958 |  Southern Ill.
 772  Caleb Sanders             =  +1.37      326  |   +2.70   71 |   -1.33 2848 |   +3.61 1236 |  Tennessee Tech
 773  Joey Chammaa              =  +1.37      366  |   +0.74  926 |   +0.62  935 |   +6.93  946 |  San Jose St.
 774  Augustinas Kiudulas       =  +1.36      221  |   -0.10 1768 |   +1.47  315 |   +8.52  814 |  Western Mich.
 775  Marcus Kell               =  +1.36      265  |   +1.70  323 |   -0.34 1985 |   +8.44  821 |  Furman
 776  Martin Kheil              =  +1.36      172  |   -0.21 1868 |   +1.57  254 |   +7.86  863 |  Iona
 777  Riccardo Greppi           =  +1.36      182  |   -0.16 1820 |   +1.51  287 |   -0.03 1562 |  Sam Houston
 778  Dellquan Warren           =  +1.35      266  |   +1.16  601 |   +0.19 1403 |   +8.49  817 |  McNeese
 779  Jamari McDowell           =  +1.35      276  |   +2.01  219 |   -0.66 2325 |  +13.80  456 |  Wake Forest
 780  Christian Reeves          =  +1.35      109  |   +1.30  513 |   +0.05 1550 |  +16.64  308 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Marcus Johnson            =  +1.35      262  |   +1.05  651 |   +0.30 1280 |   +9.65  729 |  South Carolina
 782  Jalin Holland             =  +1.35      264  |   -0.07 1735 |   +1.42  348 |   +7.91  857 |  Colorado
 783  Trent Egbiremolen         =  +1.34      472  |   +1.51  397 |   -0.17 1809 |   +6.78  953 |  Siena
 784  Alex Lloyd                =  +1.34      117  |   +1.28  526 |   +0.06 1546 |  +19.06  221 |  Florida
 785  Ade Popoola               =  +1.34      272  |   +0.84  833 |   +0.50 1050 |  +11.48  601 |  DePaul
 786  Kam Craft                 =  +1.34      327  |   +1.29  515 |   +0.05 1563 |   +8.28  830 |  Georgia Tech
 787  Taj Au-Duke               =  +1.34      331  |   +0.28 1374 |   +1.06  563 |   +9.14  763 |  St. Bonaventure
 788  Mervedi Miteo             =  +1.34       92  |   +0.93  767 |   +0.41 1137 |  +15.72  353 |  Rutgers
 789  Taylor Bol Bowen          =  +1.34      122  |   +0.95  745 |   +0.39 1166 |  +12.55  527 |  Oregon
 790  Kavien Jones              =  +1.33      139  |   +0.35 1313 |   +0.98  614 |   +6.09 1008 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Trent Mosquera            =  +1.33      287  |   +1.41  447 |   -0.07 1694 |   +5.15 1089 |  Tennessee Tech
 792  Cooper Campbell           =  +1.33      251  |   +1.38  458 |   -0.05 1666 |   +3.96 1204 |  Liberty
 793  Johan Munch               =  +1.32      187  |   +0.82  853 |   +0.50 1053 |  +12.04  558 |  SMU
 794  Ven-Allen Lubin           =  +1.32      351  |   +0.75  913 |   +0.57  987 |  +12.80  509 |  NC State
 795  Billy White III           =  +1.32      222  |   +2.18  165 |   -0.86 2520 |  +11.70  584 |  SMU
 796  Ryan Jackson, Jr.         =  +1.32      110  |   +0.95  741 |   +0.37 1188 |  +12.70  514 |  UTEP
 797  Kolton Mitchell           =  +1.32      228  |   +1.54  381 |   -0.22 1869 |   +6.99  940 |  Ohio
 798  Robert Vaihola            =  +1.32      292  |   +0.37 1297 |   +0.95  638 |   +9.06  769 |  San Jose St.
 799  JRob Croy                 =  +1.32      203  |   +1.61  357 |   -0.29 1929 |  +15.60  356 |  Arizona St.
 800  Kobe McDowell-White       =  +1.32      268  |   +1.46  422 |   -0.14 1770 |   +5.17 1087 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Promis N'Landu            =  +1.32      199  |   +0.92  774 |   +0.40 1147 |  +18.70  234 |  George Washington
 802  Thomas Bassong            =  +1.32      244  |   +0.69  970 |   +0.62  938 |  +10.85  648 |  Mississippi St.
 803  Terrence Brown            =  +1.32      332  |   +0.54 1110 |   +0.77  786 |   +5.97 1018 |  North Carolina
 804  Arness Lawson             =  +1.31      178  |   +0.83  846 |   +0.49 1068 |  +10.39  677 |  Duquesne
 805  Reid Cason                =  +1.31      132  |   +0.60 1062 |   +0.72  855 |  +11.83  571 |  UTEP
 806  Caden Powell              =  +1.31      190  |   +0.65 1015 |   +0.66  905 |  +13.05  496 |  Baylor
 807  Malik Reneau              =  +1.31      207  |   +1.00  687 |   +0.30 1270 |  +16.04  338 |  Miami (FL)
 808  EJ Horton                 =  +1.31      131  |   -0.79 2428 |   +2.10  105 |   +9.31  747 |  North Texas
 809  Parker Friedrichsen       =  +1.31      139  |   +1.01  682 |   +0.29 1288 |   +9.04  771 |  Washington
 810  Donovan Criss             =  +1.31      145  |   +0.37 1296 |   +0.94  651 |  +13.78  458 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Noah Meeusen              =  +1.31      272  |   +1.23  557 |   +0.08 1526 |  +10.99  638 |  DePaul
 812  Nils Cooper               =  +1.30      242  |   +0.29 1371 |   +1.02  589 |   +5.71 1032 |  UC Irvine
 813  Owen Foxwell              =  +1.30      319  |   +0.50 1149 |   +0.80  764 |   +4.76 1127 |  Wisconsin
 814  Kaiden Bailey             =  +1.30      145  |   +0.43 1232 |   +0.86  704 |  +11.67  586 |  Georgia Tech
 815  Eli Shetlar               =  +1.30      218  |   +0.54 1103 |   +0.75  812 |   +5.57 1049 |  Drake
 816  AJ Bates                  =  +1.30      133  |   +0.03 1634 |   +1.26  431 |  +22.86   99 |  Utah St.
 817  Jacolb Fredson-Cole       =  +1.29      337  |   +1.68  329 |   -0.39 2048 |   +5.23 1081 |  Georgia St.
 818  Brandon Jennings          =  +1.29      266  |   +1.44  426 |   -0.15 1794 |  +10.79  651 |  VCU
 819  Pharaoh Compton           =  +1.29      130  |   +1.28  524 |   +0.01 1608 |   +7.12  928 |  Oregon
 820  Nathan De Sousa           =  +1.29      169  |   +1.87  262 |   -0.58 2250 |   +8.58  810 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Tanner Davis              =  +1.29      100  |   +1.18  593 |   +0.11 1490 |  +11.26  616 |  Utah Valley
 822  Marqus Marion             =  +1.28      253  |   +0.75  915 |   +0.53 1023 |   +3.89 1217 |  ETSU
 823  Bilal Abdur-Rahman        =  +1.28      156  |   -0.08 1743 |   +1.36  385 |   +0.78 1472 |  Alabama A&M
 824  Evan Chatman              =  +1.27      171  |   -0.80 2440 |   +2.07  110 |  +14.58  413 |  Baylor
 825  Landen Joseph             =  +1.27      287  |   +0.41 1253 |   +0.86  708 |   +6.26  990 |  Dayton
 826  Oskar Giltay              =  +1.27      170  |   -0.25 1898 |   +1.52  286 |  +15.50  363 |  UConn
 827  Lachlan Crate             =  +1.27      214  |   -0.12 1784 |   +1.39  366 |  +18.50  239 |  Murray St.
 828  Giannos Xanthopoulos      =  +1.27       99  |   -0.54 2202 |   +1.81  170 |   +3.92 1210 |  New Hampshire
 829  Davis Fogle               =  +1.27      340  |   +0.28 1376 |   +0.99  612 |   +6.73  957 |  Gonzaga
 830  Brayden Boe               =  +1.27      151  |   +0.76  907 |   +0.50 1047 |  +23.31   93 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Lase Olalere              =  +1.26      234  |   +0.14 1521 |   +1.12  505 |   +2.55 1325 |  Charleston So.
 832  Christian Martin          =  +1.26      109  |   +0.15 1514 |   +1.11  511 |   +7.04  937 |  Massachusetts
 833  Kendall Campbell          =  +1.26      196  |   +0.43 1234 |   +0.83  734 |   +7.10  933 |  ETSU
 834  London Praytor            =  +1.26      122  |   +0.29 1365 |   +0.97  622 |   +1.98 1377 |  Montana St.
 835  Ben Waller                =  +1.26      147  |   +1.46  414 |   -0.21 1853 |   +1.93 1389 |  UC Riverside
 836  Chris Johnson             =  +1.26      282  |   +1.45  425 |   -0.19 1827 |  +15.20  380 |  Oregon St.
 837  Gabriel Landeira          =  +1.25      143  |   +0.77  901 |   +0.49 1071 |  +13.67  464 |  Georgetown
 838  Decarl Payne              =  +1.25      125  |   +0.29 1368 |   +0.96  624 |  +10.86  647 |  ETSU
 839  Grant Randall             =  +1.25      335  |   +1.16  603 |   +0.09 1511 |   +6.28  986 |  Dayton
 840  Will Garlock              =  +1.25      172  |   +0.48 1183 |   +0.77  788 |   +5.35 1069 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Mike James                =  +1.25      322  |   -0.40 2052 |   +1.64  228 |  +10.57  665 |  South Fla.
 842  Darnell Lloyd IV          =  +1.24      167  |   -1.01 2604 |   +2.26   77 |   +7.56  883 |  Boston U.
 843  Eetu Heinonen             =  +1.24      125  |   +0.07 1598 |   +1.17  475 |  +17.31  280 |  Davidson
 844  Moussa Konare             =  +1.24      153  |   +0.18 1478 |   +1.06  564 |   +5.00 1105 |  Western Ky.
 845  Drayton Jones             =  +1.24      270  |   +0.81  864 |   +0.43 1121 |   +8.71  799 |  Butler
 846  Kaleb Banks               =  +1.24      171  |   +0.46 1199 |   +0.78  782 |  +11.98  561 |  Tulsa
 847  Ian Inman                 =  +1.24      243  |   +1.07  644 |   +0.17 1423 |   +7.87  862 |  Colorado
 848  Alex Wilkins              =  +1.24      267  |   +1.29  520 |   -0.06 1680 |   +6.01 1013 |  Kentucky
 849  Zach Halligan             =  +1.23      148  |   -0.14 1800 |   +1.37  379 |  +10.56  667 |  Akron
 850  Ty Owens                  =  +1.22      259  |   +1.04  662 |   +0.19 1410 |   +5.01 1102 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Luke Gray                 =  +1.22      220  |   +0.49 1161 |   +0.72  845 |   +0.29 1537 |  Oral Roberts
 852  Cam Miles                 =  +1.22      326  |   +1.69  325 |   -0.48 2145 |   +1.98 1379 |  UNLV
 853  King Grace                =  +1.21      222  |   +1.67  334 |   -0.46 2123 |  +10.11  697 |  Mississippi St.
 854  Kevin Patton Jr.          =  +1.21      201  |   +1.22  568 |   -0.01 1621 |   -5.06 2040 |  Bethune-Cookman
 855  Braeden Smith             =  +1.21      381  |   +1.77  299 |   -0.57 2230 |  +10.51  670 |  Notre Dame
 856  Kobi Williams             =  +1.21      246  |   +1.54  382 |   -0.34 1982 |  +11.57  592 |  Tulsa
 857  Jack Janicki              =  +1.21      104  |   +0.78  891 |   +0.43 1123 |  +13.47  475 |  Wisconsin
 858  Landon Vanderwarker       =  +1.21      161  |   -0.38 2037 |   +1.59  250 |   +5.95 1019 |  Kent St.
 859  Kaden Johnson             =  +1.20      197  |   +0.07 1597 |   +1.13  502 |   +5.51 1054 |  Eastern Mich.
 860  Ernas Valauskas           =  +1.20      100  |   +0.44 1227 |   +0.76  803 |  +11.56  593 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Cole Cloer                =  +1.20      233  |   +0.70  961 |   +0.49 1057 |   +5.13 1092 |  Alabama
 862  Tyler Doyle               =  +1.20      328  |   +1.04  658 |   +0.16 1439 |   -4.39 1974 |  Bellarmine
 863  Josh Omojafo              =  +1.20      233  |   +1.17  597 |   +0.03 1578 |  +10.05  704 |  South Fla.
 864  Miles Byrd                =  +1.19      342  |   -0.18 1848 |   +1.38  377 |   +8.31  824 |  Providence
 865  Khoi Thurmon              =  +1.19      153  |   +0.02 1651 |   +1.17  472 |   +7.58  882 |  Old Dominion
 866  Jonovan Wilkinson         =  +1.19      181  |   +0.89  788 |   +0.30 1279 |   +7.17  924 |  St. Thomas (MN)
 867  Adrian Wooley             =  +1.19      325  |   +1.39  457 |   -0.20 1839 |   +5.37 1067 |  Louisville
 868  Jayden Riley              =  +1.19      104  |   +0.24 1410 |   +0.94  645 |   +3.46 1253 |  SIUE
 869  TJ Drain                  =  +1.18      110  |   +1.00  693 |   +0.19 1413 |   +7.90  858 |  Liberty
 870  Lance Waddles             =  +1.18      385  |   +1.86  266 |   -0.67 2339 |   -0.99 1637 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Cam Scott                 =  +1.18      292  |   +2.18  164 |   -1.00 2648 |   +0.55 1495 |  Temple
 872  Ryan Beasley              =  +1.18      368  |   +0.77  898 |   +0.41 1140 |   +4.73 1129 |  Washington
 873  Brock Mendoza             =  +1.18      152  |   +1.20  579 |   -0.02 1632 |   -0.98 1635 |  Central Mich.
 874  Sammy Jackson             =  +1.17       95  |   -0.35 1997 |   +1.52  285 |  +20.58  172 |  VCU
 875  Miles Rubin               =  +1.17      240  |   +0.65 1016 |   +0.52 1032 |   +7.49  893 |  Tennessee
 876  Davian Williams           =  +1.17      193  |   +0.11 1550 |   +1.05  566 |  -10.81 2539 |  Prairie View
 877  Braeden Carrington        =  +1.17      310  |   +0.52 1135 |   +0.65  919 |   +4.38 1163 |  Wisconsin
 878  Roman Domon               =  +1.17      379  |   +0.44 1222 |   +0.72  849 |  +16.34  319 |  Murray St.
 879  Jonathan Sanderson        =  +1.17      186  |   +1.09  630 |   +0.07 1528 |  +10.33  683 |  Notre Dame
 880  Sam Brown                 =  +1.16      348  |   +0.86  816 |   +0.30 1274 |  +11.41  608 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Darren Buchanan Jr.       =  +1.16      259  |   +0.35 1319 |   +0.81  753 |   +7.43  900 |  Rutgers
 882  Arrinten Page             =  +1.16      214  |   +0.63 1031 |   +0.53 1026 |   +8.19  836 |  Providence
 883  Anthony Nimani            =  +1.16      246  |   +0.40 1268 |   +0.76  801 |   +5.59 1044 |  Cornell
 884  Jayson Petty              =  +1.16      261  |   -0.05 1707 |   +1.21  453 |   -3.36 1869 |  Central Mich.
 885  Torian Lee                =  +1.16      111  |   +0.26 1402 |   +0.90  677 |   +9.41  741 |  UC Irvine
 886  Andreas Holst             =  +1.16       98  |   +1.82  280 |   -0.67 2330 |   +4.18 1186 |  FIU
 887  Cameron Lomax             =  +1.15      117  |   +2.04  210 |   -0.89 2546 |  +16.08  335 |  SMU
 888  Bryce Slay                =  +1.15      321  |   +0.66 1003 |   +0.49 1063 |   +6.45  973 |  Marshall
 889  Jameel Brown              =  +1.15      179  |   -0.42 2069 |   +1.57  257 |   +8.05  848 |  Delaware
 890  Anton Bonke               =  +1.15      132  |   -0.07 1732 |   +1.22  445 |  +16.01  340 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Conrad Luczynski          =  +1.15      132  |   +0.87  801 |   +0.28 1307 |   -2.26 1767 |  Central Mich.
 892  Ryan Mela                 =  +1.15      213  |   +0.44 1228 |   +0.71  860 |   +5.19 1086 |  Providence
 893  Goc Malual                =  +1.15       99  |   -1.55 2945 |   +2.69   33 |  +12.32  538 |  Colorado
 894  Dominick Nelson           =  +1.14      292  |   +0.32 1344 |   +0.83  739 |   +2.72 1310 |  Utah Valley
 895  Joaquim Boumtje Boumtje   =  +1.14      248  |   +0.18 1481 |   +0.96  633 |  +11.22  620 |  Duke
 896  Gicarri Harris            =  +1.14      235  |   +1.35  480 |   -0.21 1860 |   +6.79  951 |  Purdue
 897  Isaac Hawkins             =  +1.14      161  |   +1.34  491 |   -0.20 1843 |   +4.51 1149 |  Utah Valley
 898  Denis Badalau             =  +1.14      112  |   +0.02 1646 |   +1.11  514 |  +10.41  675 |  Towson
 899  Jerrin Samuel             =  +1.14      133  |   +0.18 1486 |   +0.96  632 |  +11.16  624 |  Furman
 900  Ian Platteeuw             =  +1.14      292  |   -0.21 1864 |   +1.34  396 |  +11.74  578 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Lathan Sommerville        =  +1.14      188  |   +1.36  473 |   -0.23 1872 |   +5.61 1042 |  Washington
 902  Jake DiMichele            =  +1.13      220  |   +0.81  860 |   +0.32 1248 |  +10.03  705 |  Duquesne
 903  Cavin Holden              =  +1.13      265  |   +1.25  543 |   -0.12 1756 |   -1.92 1729 |  Montana St.
 904  Trevon Lewis              =  +1.13      119  |   +0.40 1264 |   +0.72  852 |   -9.41 2420 |  Texas Southern
 905  Jaxon Prunty              =  +1.12      130  |   +0.83  842 |   +0.29 1292 |   -1.09 1644 |  Western Caro.
 906  Malik Mack                =  +1.12      368  |   +0.65 1018 |   +0.48 1079 |   +7.16  925 |  Providence
 907  Timothy Bollin            =  +1.12      255  |   -0.05 1713 |   +1.17  474 |   +2.37 1343 |  Brown
 908  Kenyon Giles              =  +1.12      294  |   +1.43  437 |   -0.31 1951 |  +10.49  671 |  Wichita St.
 909  Brian Harris              =  +1.12       98  |   +0.41 1252 |   +0.71  861 |   +4.50 1150 |  South Carolina St.
 910  Colin White               =  +1.12      108  |   +0.28 1378 |   +0.84  724 |  +10.75  654 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Khaafiq Myers             =  +1.12      300  |   +0.55 1089 |   +0.56  997 |   +5.86 1024 |  Saint Joseph's
 912  Vincent Delano            =  +1.12      214  |   +0.95  736 |   +0.17 1428 |   -5.21 2057 |  Northern Colo.
 913  Boubacar Djigo            =  +1.12      112  |   +0.35 1308 |   +0.76  797 |  +11.05  634 |  Marshall
 914  Nick Townsend             =  +1.12      381  |   +0.73  940 |   +0.38 1176 |   +8.12  842 |  Stanford
 915  Shane Cherry              =  +1.12      228  |   +0.97  717 |   +0.14 1454 |   -2.56 1795 |  Mercer
 916  Trevor Mullin             =  +1.11      344  |   +0.87  810 |   +0.25 1342 |   -3.31 1867 |  Yale
 917  Justin Román              =  +1.11      202  |   -0.00 1676 |   +1.11  515 |   +4.36 1166 |  FIU
 918  Dylan Williamson          =  +1.11      293  |   +0.34 1324 |   +0.76  799 |  +11.89  566 |  Rhode Island
 919  Jahmere Tripp             =  +1.10      220  |   +1.23  556 |   -0.13 1762 |  +13.32  481 |  Rhode Island
 920  Javan Simmons             =  +1.10      240  |   +0.98  708 |   +0.12 1481 |   +5.34 1070 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Isaiah Henry              =  +1.10      329  |   +0.87  806 |   +0.23 1362 |   -3.56 1890 |  Queens (NC)
 922  Beckett Currie            =  +1.10      313  |   +0.79  887 |   +0.32 1251 |   +0.18 1544 |  Lafayette
 923  Vaughn Weems              =  +1.10      278  |   +0.86  818 |   +0.24 1350 |  +10.05  703 |  Nevada
 924  Beau Billingsley          =  +1.10      134  |   -0.43 2082 |   +1.53  281 |   +0.91 1457 |  A&M-Corpus Christi
 925  Cameron Fens              =  +1.10      112  |   +0.29 1370 |   +0.81  751 |   +8.84  792 |  North Carolina
 926  Kanaan Carlyle            =  +1.10      334  |   +1.08  636 |   +0.02 1595 |   +3.16 1274 |  Fla. Atlantic
 927  Jaxson Ford               =  +1.10      174  |   +0.21 1449 |   +0.88  689 |   -2.59 1798 |  East Texas A&M
 928  Dax Hall                  =  +1.10      196  |   +1.77  301 |   -0.68 2342 |  +11.93  564 |  New Mexico
 929  Benicio Leons             =  +1.09      187  |   +0.44 1229 |   +0.66  908 |   -2.99 1828 |  Stonehill
 930  Peyton McCollum           =  +1.09      139  |   +1.54  383 |   -0.44 2101 |  +16.32  325 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Tamiel Green              =  +1.09      149  |   +0.86  819 |   +0.24 1357 |   -0.47 1594 |  Northern Ariz.
 932  Mouhamed Sylla            =  +1.09      197  |   +0.95  737 |   +0.14 1460 |  +14.79  402 |  West Virginia
 933  Emmanuel Okorafor         =  +1.09      113  |   +0.87  811 |   +0.22 1373 |  +10.41  674 |  Wichita St.
 934  Kameron Foman             =  +1.09      262  |   +0.55 1093 |   +0.54 1015 |   -6.24 2144 |  Chicago St.
 935  Nino Carter-Smith         =  +1.09      111  |   +0.86  815 |   +0.23 1368 |   +7.93  855 |  NIU
 936  Jaylen Alexander          =  +1.09      217  |   -1.16 2715 |   +2.25   79 |   +0.39 1519 |  Kansas St.
 937  Luke Laczkowski           =  +1.09       94  |   +0.16 1500 |   +0.92  658 |  +16.99  295 |  Saint Louis
 938  Trevon Carter-Givens      =  +1.09      111  |   -0.36 2014 |   +1.44  333 |  +15.20  382 |  Creighton
 939  Triston Wilson            =  +1.09      316  |   +1.39  455 |   -0.31 1950 |   -3.47 1880 |  Presbyterian
 940  Ruben Dominguez           =  +1.08      215  |   -0.34 1992 |   +1.42  347 |  +14.36  423 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  RaSheed Jones             =  +1.08      174  |   +0.77  902 |   +0.31 1255 |   +8.41  823 |  Rutgers
 942  Zach Philipkoski          =  +1.08      319  |   +1.09  633 |   -0.01 1624 |   +9.07  767 |  St. Bonaventure
 943  Elijah Jones              =  +1.08      216  |   +0.08 1591 |   +1.00  600 |  +13.89  449 |  George Mason
 944  Jaylen Benard             =  +1.07      323  |   +1.00  689 |   +0.07 1530 |   +0.53 1497 |  Longwood
 945  Ben Defty                 =  +1.07      192  |   -0.00 1677 |   +1.07  555 |  +14.25  429 |  Arizona St.
 946  Jonathan Griman           =  +1.07      125  |   +0.39 1282 |   +0.68  889 |   +8.29  828 |  Arizona St.
 947  Martay Barnes             =  +1.06      164  |   +0.41 1256 |   +0.65  913 |  +13.12  491 |  Florida St.
 948  Damon Howard Jr           =  +1.05       90  |   -0.40 2053 |   +1.45  325 |  +11.95  563 |  Tennessee St.
 949  Karim Rtail               =  +1.05      193  |   +2.57   86 |   -1.52 2954 |   +2.32 1347 |  Campbell
 950  Ronnie Harrison           =  +1.05      267  |   +0.73  934 |   +0.32 1250 |   +0.98 1451 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jamarion Batemon          =  +1.05      247  |   +0.62 1039 |   +0.43 1122 |  +16.03  339 |  Iowa St.
 952  Sheek Pearson             =  +1.05      127  |   +0.77  905 |   +0.28 1300 |  +16.74  304 |  Saint Louis
 953  Nedas Raupelis            =  +1.05      183  |   +0.76  909 |   +0.29 1293 |  +10.89  645 |  Rhode Island
 954  Michael Marcus Jr.        =  +1.05      101  |   +0.86  814 |   +0.19 1414 |  +18.25  246 |  George Mason
 955  Xabi Lopez                =  +1.05       97  |   +1.41  446 |   -0.36 2016 |   +4.77 1125 |  Abilene Christian
 956  Jaydon Young              =  +1.04      186  |   +0.89  787 |   +0.15 1447 |   +7.34  912 |  North Carolina
 957  Austin Parks              =  +1.04      248  |   +0.36 1305 |   +0.68  890 |   +2.26 1352 |  Toledo
 958  Kamden McGilveary         =  +1.04      141  |   +1.18  590 |   -0.14 1777 |   -2.10 1749 |  Ball St.
 959  Arturo Dean               =  +1.04      289  |   +0.78  890 |   +0.26 1327 |   +4.60 1141 |  UCF
 960  Amael L'Etang             =  +1.04      294  |   +0.45 1211 |   +0.59  971 |   +6.23  995 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Erik Makke                =  +1.04      245  |   +1.60  360 |   -0.56 2228 |   +3.76 1225 |  SFA
 962  Zoom Diallo               =  +1.04      282  |   +0.27 1388 |   +0.77  789 |   +6.24  994 |  Kentucky
 963  CJ Luster                 =  +1.03      272  |   +1.89  256 |   -0.86 2522 |   +7.68  874 |  UNCW
 964  Jaylen Smith              =  +1.03      351  |   +1.11  625 |   -0.08 1703 |   +3.04 1286 |  Kansas City
 965  Mohammad Habhab           =  +1.03      302  |   -0.05 1717 |   +1.09  541 |   +4.37 1165 |  Eastern Mich.
 966  Cade Norris               =  +1.03      283  |   +1.38  462 |   -0.35 1995 |   -0.18 1572 |  Samford
 967  Kory Mincy                =  +1.03      318  |   +0.04 1626 |   +0.99  610 |   +9.96  710 |  South Carolina
 968  Marcis Ponder             =  +1.02      216  |   +0.88  791 |   +0.14 1456 |  +13.80  457 |  Florida St.
 969  Jaion Pitt                =  +1.02      331  |   +0.39 1277 |   +0.63  929 |   +4.32 1172 |  Pacific
 970  Nigel James Jr.           =  +1.02      304  |   -1.01 2607 |   +2.04  118 |  +15.42  367 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Kruz McClure              =  +1.02      221  |   -1.08 2658 |   +2.10  106 |  +13.93  447 |  DePaul
 972  Brice Dessert             =  +1.02      206  |   +0.70  962 |   +0.32 1252 |  +14.56  416 |  LSU
 973  Max Pikaar                =  +1.01      302  |   +1.47  410 |   -0.46 2120 |   +6.14 1004 |  Southern Ill.
 974  Quan Lax                  =  +1.01      162  |   +1.28  528 |   -0.27 1907 |   -3.58 1894 |  North Ala.
 975  B.J. Edwards              =  +1.01      303  |   +0.67  994 |   +0.34 1220 |   +7.41  904 |  Oklahoma
 976  Amarion Dickerson         =  +1.01      229  |   +1.19  585 |   -0.18 1813 |   +7.83  869 |  Grand Canyon
 977  Jabez Jenkins             =  +1.01      247  |   -0.53 2190 |   +1.54  276 |   +4.05 1196 |  Belmont
 978  Tylen Riley               =  +1.01      196  |   +0.47 1189 |   +0.54 1017 |  +11.83  572 |  Cincinnati
 979  Andrew Osasuyi            =  +1.00      110  |   +0.24 1419 |   +0.77  791 |  +12.54  530 |  Georgia
 980  Jalen Wilson              =  +1.00      159  |   -0.44 2091 |   +1.44  338 |   -3.20 1855 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Benny Gealer              =  +1.00      276  |   +1.03  669 |   -0.02 1643 |   +7.54  888 |  UIC
 982  Montana Wheeler           =  +1.00      155  |   +1.08  635 |   -0.08 1704 |   +3.91 1211 |  Kansas St.
 983  Jackson Rasmussen         =  +1.00       95  |   +0.47 1186 |   +0.52 1028 |  +19.97  188 |  Oregon St.
 984  Salim London              =  +1.00      351  |   +0.71  956 |   +0.29 1295 |   +1.85 1396 |  UAB
 985  Dallas Gardner            =  +0.99      408  |   +0.54 1113 |   +0.46 1096 |   +0.33 1533 |  Ga. Southern
 986  Dylan Darling             =  +0.99      323  |   -0.87 2493 |   +1.86  154 |  +10.02  707 |  Grand Canyon
 987  Ace Buckner               =  +0.99      381  |   +1.50  400 |   -0.51 2177 |   +2.26 1353 |  Clemson
 988  Kenyon DeMuynck           =  +0.99      215  |   +0.93  762 |   +0.06 1545 |   -5.72 2101 |  Idaho St.
 989  Caden Pierce              =  +0.99      255  |   +0.54 1111 |   +0.45 1102 |   +5.37 1066 |  Purdue
 990  LeJuan Watts              =  +0.99      322  |   +1.24  545 |   -0.26 1899 |   +4.22 1180 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Fynn Lastring             =  +0.99      181  |   +0.34 1329 |   +0.65  912 |   +7.25  917 |  New Mexico
 992  Dontrez Williams          =  +0.99      234  |   +0.25 1409 |   +0.74  826 |   +2.87 1300 |  UNLV
 993  Uzziah Buntyn             =  +0.98      192  |   +1.04  664 |   -0.05 1673 |   +5.06 1097 |  NIU
 994  Jalen Vazquez             =  +0.98      228  |   +0.93  763 |   +0.05 1551 |   +3.90 1213 |  Lehigh
 995  Solomon Ominu             =  +0.98      147  |   +0.21 1448 |   +0.77  792 |   -4.92 2027 |  LSU New Orleans
 996  Tyus Parrish-Tillman      =  +0.98      211  |   -0.08 1748 |   +1.06  560 |   -0.76 1616 |  UC Riverside
 997  Isaiah Johnson-Arigu      =  +0.98      261  |   +1.85  271 |   -0.87 2530 |   -4.13 1943 |  UNI
 998  Kai Rogers                =  +0.98      194  |   -0.26 1913 |   +1.24  438 |   +6.39  979 |  Oklahoma
 999  Will Shaver               =  +0.98      218  |   +0.17 1490 |   +0.80  758 |   +0.52 1499 |  Samford
1000  Malchiah Marable          =  +0.97      138  |   +0.08 1587 |   +0.89  681 |   -0.55 1606 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Anthony Thompson          =  +0.97      223  |   +0.45 1212 |   +0.52 1031 |  +10.09  701 |  Ohio St.
1002  D.J. Wagner               =  +0.97      306  |   +0.67  991 |   +0.30 1277 |   +7.42  903 |  Maryland
1003  Kameron Taylor            =  +0.97      321  |   +1.76  306 |   -0.79 2454 |  +12.09  554 |  Florida St.
1004  Jaquan Womack             =  +0.97      296  |   +0.64 1022 |   +0.33 1229 |   +7.06  935 |  Towson
1005  Halvine Dzellat           =  +0.97      279  |   +0.04 1629 |   +0.93  656 |  +11.60  588 |  Seattle U
1006  Jemai Lake                =  +0.97      151  |   +0.95  748 |   +0.02 1592 |  +17.47  276 |  Oregon St.
1007  Connor Dubsky             =  +0.97      219  |   +2.04  211 |   -1.08 2701 |   -1.79 1722 |  UNC Asheville
1008  Elton James               =  +0.97      137  |   +0.69  974 |   +0.27 1311 |   +3.20 1271 |  Ga. Southern
1009  Tama Isaac                =  +0.97      242  |   +0.25 1407 |   +0.71  858 |   +4.44 1156 |  UC Irvine
1010  Chansey Willis Jr.        =  +0.96      286  |   +0.79  883 |   +0.17 1422 |   +1.54 1415 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Emmanuel Innocenti        =  +0.96      179  |   +0.71  957 |   +0.25 1337 |   +8.86  791 |  Arizona St.
1012  Diing Maiwen              =  +0.96       95  |   +0.32 1339 |   +0.63  930 |   +2.36 1344 |  FDU
1013  Hayden Jones              =  +0.95      136  |   +0.26 1399 |   +0.70  869 |   +2.68 1318 |  Wisconsin
1014  Gregory Dunson Jr         =  +0.95      144  |   +0.82  850 |   +0.13 1471 |   +5.63 1038 |  Colorado St.
1015  Jalen Haralson            =  +0.95      181  |   +1.20  578 |   -0.24 1888 |   +5.03 1100 |  Tennessee
1016  Julien Gomez              =  +0.95      184  |   +0.51 1138 |   +0.44 1114 |   +7.04  936 |  Western Mich.
1017  Rashaud Marshall          =  +0.95      219  |   -0.05 1706 |   +1.00  604 |   -2.37 1782 |  Austin Peay
1018  Shane Kirker              =  +0.95      221  |   +1.23  560 |   -0.28 1923 |   -6.81 2189 |  Mercyhurst
1019  Marqui Worthy             =  +0.95      264  |   +1.48  407 |   -0.53 2197 |   +7.86  864 |  San Diego
1020  Devin Vanterpool          =  +0.95      116  |   +0.04 1620 |   +0.90  675 |  +11.41  607 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Al Amadou                 =  +0.94      101  |   +1.49  402 |   -0.55 2211 |   -7.33 2238 |  Milwaukee
1022  Aidan Cammann             =  +0.93      169  |   +0.61 1047 |   +0.32 1234 |  +11.07  633 |  Stanford
1023  Matthieu Biembongo        =  +0.93      114  |   -0.92 2528 |   +1.85  158 |   -0.95 1632 |  Western Ill.
1024  Isaiah Lewis              =  +0.93      148  |   -0.09 1751 |   +1.02  588 |   -0.81 1622 |  A&M-Corpus Christi
1025  Preston Fowler            =  +0.93      301  |   +1.70  324 |   -0.76 2437 |   +6.36  982 |  James Madison
1026  Oliver Junker             =  +0.93      109  |   +0.48 1180 |   +0.46 1098 |   -0.46 1592 |  North Dakota St.
1027  John Carter               =  +0.93      210  |   -0.63 2284 |   +1.56  266 |  +11.81  573 |  Davidson
1028  KJ LaMonte                =  +0.93      270  |   +0.58 1077 |   +0.35 1208 |   -4.08 1938 |  Mercer
1029  Roddie Anderson III       =  +0.93      304  |   +0.02 1654 |   +0.91  670 |  +10.12  695 |  Seton Hall
1030  Jackson Holt              =  +0.93      171  |   +0.31 1350 |   +0.62  940 |   -2.21 1761 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  LA Pratt                  =  +0.93      345  |   +0.94  752 |   -0.02 1630 |   -1.14 1646 |  Northwestern
1032  Samson Aletan             =  +0.93       91  |   -0.53 2186 |   +1.45  323 |  +12.91  503 |  Providence
1033  Grant Neal                =  +0.93      160  |   +0.47 1192 |   +0.46 1097 |   -3.17 1849 |  Bellarmine
1034  Isaiah Williams           =  +0.93      133  |   +0.33 1333 |   +0.59  958 |  +10.13  693 |  Wright St.
1035  Logan Duncomb             =  +0.92      312  |   +1.96  241 |   -1.03 2676 |  +11.36  611 |  Notre Dame
1036  Marley Zeller             =  +0.92      132  |   +0.32 1341 |   +0.60  953 |   +3.94 1207 |  Cal St. Fullerton
1037  Madden Collins            =  +0.92      356  |   +1.76  305 |   -0.84 2501 |   +0.30 1535 |  American
1038  Obinna Ekezie Jr.         =  +0.92      155  |   +0.42 1238 |   +0.50 1055 |   +7.64  876 |  Louisville
1039  Jaylen Thompson           =  +0.92      204  |   -0.52 2182 |   +1.44  332 |   +4.51 1148 |  Pacific
1040  JaQualon "JQ" Roberts     =  +0.92      148  |   +0.35 1323 |   +0.57  981 |  +13.20  488 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  EJ Vernon                 =  +0.92      175  |   -0.65 2306 |   +1.57  261 |   +6.39  978 |  Boston U.
1042  Massamba Diop             =  +0.92      238  |   +1.31  508 |   -0.39 2051 |   +8.71  801 |  Gonzaga
1043  Kayde Dotson              =  +0.91      149  |   +0.19 1475 |   +0.72  851 |   -1.13 1645 |  UC San Diego
1044  Dallas Washington         =  +0.91      143  |   +0.17 1491 |   +0.74  834 |   -0.23 1576 |  UC Riverside
1045  Anton Strelnikov          =  +0.91      158  |   +0.66 1008 |   +0.25 1332 |   +5.09 1093 |  Dartmouth
1046  Justin Kirby              =  +0.91      228  |   +0.07 1600 |   +0.84  723 |   +6.25  991 |  Miami (OH)
1047  Buddy Hammer Jr.          =  +0.91      133  |   +0.03 1631 |   +0.87  700 |   +9.59  732 |  Akron
1048  Kristian Gonzalez         =  +0.90      242  |   +0.60 1052 |   +0.30 1275 |   +0.23 1542 |  Idaho
1049  Roddy Gayle Jr.           =  +0.90      286  |   +0.14 1524 |   +0.76  800 |   +3.90 1215 |  Michigan
1050  Jason Clarke Jr.          =  +0.90      176  |   +0.43 1237 |   +0.47 1082 |   +1.41 1423 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Dylan James               =  +0.90      268  |   -0.45 2100 |   +1.34  395 |  +17.94  258 |  George Washington
1052  Kris Keinys               =  +0.90      137  |   +0.39 1278 |   +0.51 1043 |   +8.67  805 |  Houston Christian
1053  Adriel Nyorha             =  +0.90      365  |   +0.82  856 |   +0.08 1525 |   +4.35 1170 |  Pacific
1054  Kerem Konan               =  +0.90      322  |   +0.76  912 |   +0.14 1458 |   +8.10  845 |  Duquesne
1055  Jaden Daughtry            =  +0.89      228  |   +0.72  947 |   +0.17 1419 |   +5.58 1047 |  Stony Brook
1056  Fabian Flores             =  +0.89      169  |   -0.18 1840 |   +1.07  557 |  +13.46  476 |  DePaul
1057  Jaylin Stewart            =  +0.89      113  |   +1.39  456 |   -0.50 2163 |   +6.27  989 |  SMU
1058  Ponce James               =  +0.89      221  |   -1.26 2778 |   +2.16   94 |   +6.19  999 |  N.C. A&T
1059  Alonzo Dodd               =  +0.89      266  |   +0.95  743 |   -0.06 1682 |   -5.14 2048 |  East Texas A&M
1060  Onyx Nnani                =  +0.89      293  |   -0.31 1961 |   +1.20  457 |   -4.25 1959 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Khalil London             =  +0.89      240  |   +0.89  790 |   +0.00 1615 |  -12.64 2675 |  ULM
1062  Sam Orme                  =  +0.88      213  |   +0.21 1445 |   +0.66  901 |  +11.71  583 |  Nebraska
1063  Trevon Payton             =  +0.87      254  |   -0.74 2377 |   +1.61  240 |   -0.88 1625 |  Bradley
1064  Dai Dai Ames              =  +0.87      231  |   +0.60 1059 |   +0.27 1312 |   +5.20 1083 |  Tennessee
1065  Lazar Milosevic           =  +0.87      201  |   +2.03  213 |   -1.16 2754 |   +0.54 1496 |  Longwood
1066  Rene D'Amelio             =  +0.87      181  |   -0.14 1803 |   +1.01  593 |   +0.29 1536 |  California Baptist
1067  Josh Bowman               =  +0.86      101  |   +1.22  563 |   -0.36 2010 |   +8.50  816 |  Chattanooga
1068  Isaiah Mbeng              =  +0.86      203  |   +0.64 1027 |   +0.23 1365 |   -1.30 1670 |  Elon
1069  Antoine Lorick III        =  +0.86      214  |   +0.18 1480 |   +0.68  891 |   +0.14 1545 |  Buffalo
1070  Cooper Haynes             =  +0.86      103  |   +0.15 1519 |   +0.72  857 |   +6.95  945 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Hank Alvey                =  +0.86      258  |   +0.46 1195 |   +0.39 1158 |   +2.17 1358 |  Lehigh
1072  Korbin Dixon              =  +0.86       98  |   -0.42 2071 |   +1.28  425 |   +2.06 1371 |  Elon
1073  Griffen Goodbary          =  +0.85       94  |   +0.22 1442 |   +0.64  927 |   +7.29  914 |  Drake
1074  William Whorton           =  +0.85      110  |   +0.99  703 |   -0.14 1774 |   +7.03  938 |  Memphis
1075  Darius Bivins             =  +0.85      312  |   +0.93  765 |   -0.08 1708 |   +6.95  944 |  Saint Mary's (CA)
1076  Bo Ogden                  =  +0.85      131  |   +0.02 1645 |   +0.82  742 |  +20.45  175 |  Texas
1077  Zach Clemence             =  +0.85      225  |   +0.74  923 |   +0.10 1500 |  +11.43  605 |  Texas A&M
1078  RJ Jones                  =  +0.85      151  |   +0.54 1108 |   +0.30 1269 |   +2.40 1340 |  Washington St.
1079  Jordan Watford            =  +0.84      354  |   +1.99  224 |   -1.15 2747 |   -3.22 1858 |  Queens (NC)
1080  Donovan Williams Jr.      =  +0.84      111  |   +1.63  351 |   -0.79 2456 |  +14.75  406 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Elijah Mahi               =  +0.84      278  |   +0.96  731 |   -0.12 1749 |   +5.79 1027 |  Santa Clara
1082  Johnny Kinziger           =  +0.84      346  |   +1.00  694 |   -0.16 1799 |   +4.15 1187 |  Illinois St.
1083  Devin Royal               =  +0.84      341  |   +0.26 1397 |   +0.58  975 |   +7.85  867 |  Villanova
1084  Yonatan Levy              =  +0.84      189  |   +0.59 1066 |   +0.25 1344 |   +4.98 1108 |  Chattanooga
1085  Kaden House               =  +0.84      244  |   +0.67  992 |   +0.17 1426 |   +5.27 1079 |  Maryland
1086  Chaze Harris              =  +0.84      219  |   +1.55  379 |   -0.71 2378 |   +8.24  834 |  Charlotte
1087  Milhan Charles            =  +0.83      131  |   +0.51 1147 |   +0.33 1230 |   +6.31  985 |  Fla. Atlantic
1088  Eternity Eguagie          =  +0.83      221  |   +1.27  530 |   -0.43 2090 |   +6.05 1009 |  Rice
1089  Jacob Dar                 =  +0.83      288  |   +0.35 1314 |   +0.48 1072 |   +3.35 1261 |  Rice
1090  Dusan Makitan             =  +0.83      271  |   +1.48  408 |   -0.64 2310 |   +5.14 1091 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Rory Hawke                =  +0.83       94  |   +1.30  511 |   -0.47 2138 |  +13.55  470 |  Saint Mary's (CA)
1092  Caleb Steger              =  +0.83       97  |   +0.82  857 |   +0.01 1602 |  +14.89  399 |  Texas St.
1093  Drae Vasser               =  +0.83      121  |   +0.45 1213 |   +0.38 1183 |   +2.64 1321 |  Eastern Ky.
1094  Luke Winkel               =  +0.83      264  |   +0.68  982 |   +0.14 1451 |   +0.60 1486 |  North Dakota
1095  Kaleb Glenn               =  +0.82      156  |   -0.37 2030 |   +1.19  460 |  +13.09  493 |  Michigan St.
1096  Chris Riddle              =  +0.82       92  |   +0.93  759 |   -0.11 1739 |   +1.18 1439 |  Toledo
1097  Aginaldo Neto             =  +0.82      351  |   +0.74  927 |   +0.08 1523 |   +8.20  835 |  Boise St.
1098  Chendall Weaver           =  +0.82      191  |   +0.41 1249 |   +0.41 1136 |  +14.44  422 |  Houston
1099  HARRY.BEAUCHAMP           =  +0.82       99  |   +0.08 1589 |   +0.74  822 |   -1.52 1695 |  Central Ark.
1100  Aidan Hadaway             =  +0.82      161  |   -0.63 2287 |   +1.45  327 |   -1.24 1659 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Jonathan Moss             =  +0.82      162  |   +0.30 1362 |   +0.52 1033 |   +4.07 1193 |  App State
1102  Dhani Miller              =  +0.82      251  |   -0.18 1846 |   +1.00  598 |   +1.76 1402 |  Kent St.
1103  Brock McClure             =  +0.82       95  |   +1.20  580 |   -0.38 2034 |   +9.85  721 |  Southern Ill.
1104  Adam Harakow              =  +0.81      237  |   +0.11 1558 |   +0.70  867 |   +6.44  974 |  Western Mich.
1105  Walter Campbell           =  +0.81      114  |   -0.08 1746 |   +0.89  685 |   -2.46 1789 |  LSU New Orleans
1106  Sir Issac Herron          =  +0.81      108  |   +0.24 1415 |   +0.57  989 |   +2.72 1312 |  Temple
1107  Kamari Jones              =  +0.81      111  |   +0.23 1433 |   +0.58  974 |   -3.70 1903 |  LIU
1108  Axton Perry               =  +0.81      168  |   +1.02  673 |   -0.22 1863 |   -4.86 2016 |  Southeast Mo. St.
1109  Hudson Mayes              =  +0.81      245  |   +1.27  529 |   -0.47 2136 |   +8.46  820 |  New Mexico
1110  Orlando Lovejoy           =  +0.80      299  |   +0.28 1375 |   +0.52 1030 |   -1.41 1684 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Cole Certa                =  +0.80      371  |   -0.20 1861 |   +1.01  594 |   +2.12 1363 |  Clemson
1112  Tianhao (Howie) Wu        =  +0.80      124  |   +0.41 1248 |   +0.39 1170 |  -14.56 2781 |  Mississippi Val.
1113  Antione West              =  +0.80      295  |   +0.50 1159 |   +0.30 1272 |   +5.51 1053 |  Purdue
1114  Douglas Langford          =  +0.80      207  |   +0.75  919 |   +0.05 1554 |   +7.28  916 |  Columbia
1115  Chad Cook                 =  +0.79      132  |   -0.93 2544 |   +1.73  194 |   +6.38  981 |  Richmond
1116  Omarr Smith               =  +0.79       95  |   +0.08 1588 |   +0.71  859 |   +0.83 1466 |  New Mexico St.
1117  Pace Prosser              =  +0.79      495  |   +1.71  321 |   -0.92 2584 |   +5.61 1041 |  Siena
1118  Jeremy Foumena            =  +0.79      128  |   +0.73  941 |   +0.06 1549 |   +4.19 1183 |  UNLV
1119  Dasonte Bowen             =  +0.78      324  |   +1.18  587 |   -0.40 2058 |   +3.80 1222 |  Penn St.
1120  Elmarko Jackson           =  +0.78      350  |   +2.12  188 |   -1.33 2850 |   +9.07  766 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Nate Pickens              =  +0.78      187  |   +0.46 1204 |   +0.32 1235 |  +13.99  441 |  BYU
1122  John Bol                  =  +0.78      240  |   +0.36 1307 |   +0.42 1128 |   +5.41 1064 |  UCF
1123  Jasen Green               =  +0.78      195  |   +0.79  886 |   -0.01 1619 |   +5.41 1062 |  Creighton
1124  Youssouf Singare          =  +0.78      198  |   -1.08 2659 |   +1.85  156 |  -14.54 2780 |  Wagner
1125  Akai Fleming              =  +0.78       96  |   +0.53 1123 |   +0.25 1339 |  +15.28  373 |  Cincinnati
1126  Luka Savanovic            =  +0.78      114  |   +0.79  884 |   -0.01 1627 |   +1.90 1392 |  Campbell
1127  LJ Smith                  =  +0.77      194  |   +1.46  421 |   -0.68 2356 |   +9.92  712 |  Ohio St.
1128  Jasai Miles               =  +0.77      343  |   +0.38 1290 |   +0.39 1155 |   +1.95 1384 |  LMU (CA)
1129  Luke Jack                 =  +0.77      143  |   -0.37 2033 |   +1.14  496 |   -3.55 1889 |  Lipscomb
1130  Jayden Harris             =  +0.77      283  |   +0.43 1231 |   +0.33 1224 |   +0.25 1541 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  KC Ugwuakazi              =  +0.77      222  |   -0.60 2259 |   +1.37  380 |   -5.77 2107 |  Robert Morris
1132  Braylon Wenger            =  +0.77      308  |   -0.32 1970 |   +1.09  535 |   +4.01 1198 |  Louisiana Tech
1133  Ben Oosterbaan            =  +0.77      195  |   -0.11 1774 |   +0.88  692 |   +8.17  838 |  San Francisco
1134  Noah Cleveland            =  +0.77      197  |   -0.50 2145 |   +1.26  432 |   +4.31 1173 |  Illinois St.
1135  Rytis Petraitis           =  +0.76      118  |   +0.62 1042 |   +0.15 1445 |  +10.82  650 |  New Mexico
1136  Dante Censori-Hercules    =  +0.76      155  |   +0.02 1656 |   +0.75  816 |   -0.46 1593 |  Portland
1137  Jeremiah Cherry           =  +0.76      248  |   +0.92  771 |   -0.16 1800 |   +9.85  722 |  San Diego St.
1138  Nolan Groves              =  +0.76      141  |   -1.61 2976 |   +2.37   63 |  +12.10  553 |  Minnesota
1139  Gavin Gores               =  +0.76      211  |   -0.18 1847 |   +0.94  644 |  +11.09  631 |  Wyoming
1140  Jon Mekonnen              =  +0.76      256  |   +1.59  363 |   -0.83 2495 |   +5.95 1021 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Cale Barclay              =  +0.76      210  |   +0.46 1198 |   +0.30 1282 |   -7.97 2299 |  Southern Utah
1142  Julius Thedford           =  +0.76      185  |   +0.83  835 |   -0.08 1701 |   +4.41 1158 |  Memphis
1143  Devin Williams            =  +0.76      220  |   +0.80  874 |   -0.04 1663 |   +9.26  751 |  Seton Hall
1144  Vincent Neugebauer        =  +0.75      239  |   -0.33 1977 |   +1.08  550 |   +2.51 1330 |  Belmont
1145  Joshua Obiora             =  +0.75      339  |   +1.21  571 |   -0.47 2131 |   -1.35 1675 |  Delaware St.
1146  Milan Momcilovic          =  +0.75      355  |   +0.72  944 |   +0.03 1580 |   +4.38 1162 |  Kentucky
1147  Tai Turnage               =  +0.75      223  |   +0.85  824 |   -0.10 1730 |   -0.80 1621 |  Quinnipiac
1148  Gage Lattimore            =  +0.75      129  |   -0.00 1675 |   +0.75  813 |   +4.06 1194 |  James Madison
1149  Julen Iturbe              =  +0.74      309  |   +0.48 1182 |   +0.27 1317 |   +1.06 1448 |  American
1150  Michael Belle             =  +0.74      177  |   +0.33 1337 |   +0.41 1135 |   +9.88  717 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Braden Frager             =  +0.74      327  |   +0.92  770 |   -0.19 1819 |  +12.65  520 |  Nebraska
1152  Brandon Fussell           =  +0.74      137  |   +0.69  978 |   +0.05 1559 |   +1.72 1405 |  Samford
1153  Jevon Porter              =  +0.73      339  |   +1.03  670 |   -0.29 1934 |   +2.14 1360 |  LMU (CA)
1154  Siebe Ledegen             =  +0.73      229  |   +1.33  495 |   -0.60 2266 |   +5.32 1074 |  Ohio
1155  Ethan Elliott             =  +0.73      193  |   -0.01 1678 |   +0.74  828 |   +2.51 1329 |  Northern Ky.
1156  Josiah Cunningham         =  +0.73      223  |   +1.07  642 |   -0.34 1979 |   +7.40  906 |  Columbia
1157  Dorian Finister           =  +0.73      221  |   -0.34 1990 |   +1.07  552 |   +7.41  905 |  Charlotte
1158  Elijah Duval              =  +0.73      195  |   +0.82  858 |   -0.09 1712 |   +3.95 1205 |  UAB
1159  Jibbe Sicking             =  +0.73      262  |   -0.87 2498 |   +1.60  241 |   +3.36 1259 |  Kansas City
1160  Jackson Williams          =  +0.73      128  |   -0.05 1710 |   +0.78  779 |  +12.50  531 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Billy Smith               =  +0.73      306  |   +1.43  438 |   -0.69 2366 |   +0.84 1465 |  IU Indy
1162  Jamari Phillips           =  +0.73      250  |   +0.02 1648 |   +0.71  862 |   +0.86 1463 |  Washington St.
1163  Clayton Parker            =  +0.73      282  |   +1.79  293 |   -1.06 2693 |   -3.44 1876 |  Morehead St.
1164  Jaylen Harrell            =  +0.73      313  |   +1.64  348 |   -0.91 2568 |   -1.36 1679 |  Washington St.
1165  Spencer Ahrens            =  +0.73      319  |   +1.90  254 |   -1.17 2759 |   +8.04  849 |  Boise St.
1166  Josh Goodwin              =  +0.72      102  |   +0.05 1608 |   +0.67  899 |   +3.57 1240 |  Northeastern
1167  LJ Hackman                =  +0.72      212  |   +0.88  792 |   -0.16 1805 |   +1.41 1424 |  Western Ky.
1168  Hunter Harding            =  +0.72      147  |   +1.18  586 |   -0.47 2134 |   -3.00 1833 |  Elon
1169  Riley Jacobs              =  +0.72      330  |   -0.03 1697 |   +0.75  817 |   -5.82 2113 |  UMBC
1170  Jeremy Clayville          =  +0.71      118  |   -0.45 2102 |   +1.16  490 |   -3.00 1832 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Sayon Keita               =  +0.71      228  |   +0.34 1328 |   +0.37 1189 |   +5.00 1104 |  North Carolina
1172  Keelan Steele             =  +0.71      117  |   +0.31 1348 |   +0.40 1149 |   +0.77 1474 |  Mercer
1173  Isaiah Sutherland         =  +0.71      172  |   +0.61 1045 |   +0.09 1508 |   -1.26 1661 |  Green Bay
1174  Chidi Chiakwelu           =  +0.71      227  |   +0.27 1382 |   +0.43 1120 |   -3.09 1842 |  Presbyterian
1175  Katrelle Harmon           =  +0.70      252  |   +0.77  897 |   -0.07 1692 |   +7.13  926 |  Creighton
1176  Brett Freeman             =  +0.70      140  |   -0.49 2142 |   +1.20  459 |   -1.66 1708 |  Tarleton St.
1177  Jordan Clayton            =  +0.70      337  |   +0.42 1243 |   +0.28 1301 |   +0.12 1547 |  Massachusetts
1178  Clyde Walters             =  +0.70       92  |   -0.11 1773 |   +0.81  749 |  +12.21  547 |  Providence
1179  Desmond Kent Jr.          =  +0.70      169  |   +0.65 1014 |   +0.05 1561 |   -4.10 1939 |  A&M-Corpus Christi
1180  Lee Dort                  =  +0.70      100  |   +0.79  879 |   -0.10 1726 |   +7.60  880 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Zander Carter             =  +0.70      254  |   +0.75  920 |   -0.05 1671 |   +2.48 1333 |  Liberty
1182  Reid Ducharme             =  +0.70      363  |   +1.52  395 |   -0.82 2484 |   +5.86 1025 |  Siena
1183  Tunde Vahlberg Fasasi     =  +0.70      292  |   +0.49 1168 |   +0.21 1395 |   +8.67  807 |  New Mexico
1184  Nick Petronio             =  +0.69      306  |   +0.70  968 |   -0.00 1618 |   +3.66 1231 |  Delaware
1185  Kole Williams             =  +0.69      191  |   +0.38 1288 |   +0.31 1257 |   -3.74 1910 |  Le Moyne
1186  Guillaume Grotzinger      =  +0.69      269  |   -0.23 1878 |   +0.92  664 |   +5.06 1096 |  Loyola Chicago
1187  Xander Pintelon           =  +0.69      189  |   -0.14 1802 |   +0.83  733 |  +11.69  585 |  Wake Forest
1188  Ryan Blount               =  +0.69      217  |   +0.38 1293 |   +0.31 1254 |   +2.31 1348 |  Tulane
1189  Uriyah Rojas              =  +0.69      276  |   +1.56  372 |   -0.87 2536 |   +9.79  726 |  Wyoming
1190  Evan Stinson              =  +0.69      182  |   -0.73 2374 |   +1.42  349 |   +5.50 1056 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Christopher Kirkpatrick   =  +0.69      289  |   +0.90  782 |   -0.21 1859 |   +1.94 1387 |  Princeton
1192  Gasper Kocevar            =  +0.68      101  |   -0.04 1701 |   +0.73  844 |   +4.72 1131 |  Howard
1193  Langston Redfield         =  +0.68      124  |   +0.52 1134 |   +0.16 1434 |   +4.76 1128 |  UC Irvine
1194  Kyle Evans                =  +0.68      144  |   -0.27 1917 |   +0.95  642 |  +13.23  484 |  NC State
1195  Josiah Shackelford        =  +0.68      244  |   +1.42  439 |   -0.74 2415 |   +4.42 1157 |  Bowling Green
1196  Precious Idiaru           =  +0.68      255  |   +1.43  435 |   -0.75 2418 |   -0.25 1577 |  IU Indy
1197  Demar Burton              =  +0.68      170  |   +0.54 1107 |   +0.14 1463 |   -9.99 2474 |  Eastern Ill.
1198  Trevian Carson            =  +0.68      119  |   +0.46 1196 |   +0.21 1387 |  +13.96  443 |  Cincinnati
1199  Derrick Green             =  +0.68      178  |   -0.88 2508 |   +1.56  264 |   -1.41 1685 |  Coastal Carolina
1200  K.J. Windham              =  +0.67      292  |   +0.62 1037 |   +0.05 1557 |   +6.00 1016 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Malick Kordel             =  +0.67      151  |   -0.06 1722 |   +0.73  842 |   +9.02  776 |  Minnesota
1202  Josh Irving               =  +0.67      147  |   -0.35 2005 |   +1.02  585 |  +15.19  383 |  Texas A&M
1203  Chandler Watts            =  +0.67      152  |   +0.39 1272 |   +0.27 1309 |   -3.16 1848 |  Southern Miss.
1204  Shane Blakeney            =  +0.67      129  |   +0.67  987 |   -0.01 1620 |  +11.05  635 |  South Carolina
1205  Caleb Foster              =  +0.67      225  |   +0.45 1214 |   +0.22 1385 |   +9.39  742 |  Duke
1206  Foday Sheriff             =  +0.67      195  |   +1.46  415 |   -0.80 2463 |   -6.81 2190 |  Chicago St.
1207  Gabe Weis                 =  +0.66      121  |   +0.67  989 |   -0.01 1628 |   +2.41 1339 |  Western Ky.
1208  Jonas Nichols             =  +0.66      100  |   +1.12  615 |   -0.47 2132 |   +6.51  967 |  Houston Christian
1209  B.B. Knight               =  +0.66       91  |   +0.14 1529 |   +0.52 1036 |   +1.64 1411 |  UTRGV
1210  Julian Bowie              =  +0.66      190  |   +1.22  561 |   -0.57 2234 |   +6.78  954 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Armandas Bancevicius      =  +0.66      129  |   -0.07 1736 |   +0.73  843 |   +4.97 1111 |  UT Martin
1212  Noah Lewis                =  +0.66      123  |   +0.31 1351 |   +0.35 1212 |  +10.13  694 |  Wright St.
1213  David Terrell Jr.         =  +0.65      260  |   +0.15 1513 |   +0.50 1045 |  +10.21  688 |  SMU
1214  Khaman Maker              =  +0.65      155  |   -0.09 1752 |   +0.74  824 |   +7.24  920 |  Marshall
1215  Maki Johnson              =  +0.65      260  |   +2.15  174 |   -1.50 2946 |   +4.49 1151 |  ETSU
1216  Caden Symons              =  +0.65      289  |   +0.81  862 |   -0.17 1808 |   +1.56 1414 |  Evansville
1217  Ben Bradford              =  +0.64      298  |   -0.10 1760 |   +0.74  827 |   +1.98 1378 |  Col. of Charleston
1218  Tyler King                =  +0.64      132  |   -0.70 2346 |   +1.34  399 |   +4.59 1143 |  SIUE
1219  Elijah Saunders           =  +0.64      148  |   +0.95  742 |   -0.31 1953 |   +7.55  885 |  Providence
1220  Mike Broxton jr           =  +0.64      129  |   +1.40  448 |   -0.76 2438 |   -0.91 1627 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Oscar Goodman             =  +0.64      110  |   +0.35 1311 |   +0.29 1297 |   +9.90  716 |  Michigan
1222  Ryan Burbach              =  +0.64      152  |   -0.20 1859 |   +0.84  727 |   +4.61 1139 |  Cornell
1223  Abdramane Siby            =  +0.64      140  |   +0.36 1299 |   +0.27 1313 |  +13.26  482 |  Syracuse
1224  Alex Couto                =  +0.63       98  |   +0.16 1498 |   +0.47 1083 |   +4.18 1184 |  Oral Roberts
1225  Nehemiah Pollard          =  +0.63       94  |   +0.62 1035 |   +0.01 1603 |   +3.27 1265 |  Portland St.
1226  Jeremiah Johnson          =  +0.63      149  |   +0.61 1046 |   +0.02 1587 |  +12.07  557 |  Tulsa
1227  Brayden Young             =  +0.63      221  |   -0.84 2467 |   +1.47  317 |   +0.20 1543 |  Northeastern
1228  Will James, Jr.           =  +0.63      258  |   -0.18 1843 |   +0.81  752 |   -0.78 1617 |  Toledo
1229  Ali Assran                =  +0.63      152  |   -0.32 1972 |   +0.95  639 |   -4.89 2020 |  Cal Poly
1230  Bryce Heard               =  +0.62      234  |   -0.08 1750 |   +0.71  864 |   +8.71  798 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Gerard O'Keefe            =  +0.62      319  |   +0.71  955 |   -0.09 1715 |   +5.41 1063 |  Columbia
1232  Gediminas Alisas          =  +0.62      207  |   +1.46  416 |   -0.84 2502 |   +3.12 1278 |  SFA
1233  Cedric Taylor III         =  +0.62      383  |   -0.76 2409 |   +1.38  375 |   -0.40 1586 |  Howard
1234  Chase Martin              =  +0.62      190  |   -0.06 1725 |   +0.68  888 |   +0.27 1539 |  Oral Roberts
1235  Seven Spurlock            =  +0.62      127  |   +0.89  785 |   -0.28 1922 |   +2.55 1324 |  Oregon
1236  Kayvaun Mulready          =  +0.61      359  |   +1.62  354 |   -1.00 2647 |   +9.22  758 |  Georgetown
1237  Abou Magassa              =  +0.61      138  |   +1.07  639 |   -0.46 2125 |   -2.16 1754 |  UNC Asheville
1238  Alton Hamilton IV         =  +0.61      301  |   -0.00 1674 |   +0.61  943 |   -7.22 2225 |  Eastern Wash.
1239  Emmanuel Stephen          =  +0.61      100  |   +0.85  823 |   -0.24 1887 |   +2.92 1294 |  CSUN
1240  Dillon Watt               =  +0.61      279  |   +0.59 1068 |   +0.02 1589 |   -0.75 1615 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Xavier McKinney           =  +0.61      134  |   +1.47  412 |   -0.86 2523 |   -0.22 1575 |  Cleveland St.
1242  Damarien Yates            =  +0.61      132  |   -0.34 1995 |   +0.95  637 |   -4.16 1944 |  North Ala.
1243  Kris Parker               =  +0.61      158  |   -1.29 2801 |   +1.90  142 |   +8.57  811 |  Kennesaw St.
1244  Kareem Thomas             =  +0.60      110  |   -1.29 2806 |   +1.90  141 |  +15.36  370 |  Seton Hall
1245  Antonio Dorn              =  +0.60      108  |   +0.55 1102 |   +0.06 1548 |  +12.84  505 |  Wake Forest
1246  Ben Shtolzberg            =  +0.60      151  |   +0.44 1224 |   +0.16 1438 |  +15.25  377 |  Murray St.
1247  Aaron Goldstein           =  +0.60      125  |   +1.10  628 |   -0.50 2172 |   +2.46 1336 |  South Alabama
1248  Manie Joses               =  +0.60      115  |   -0.73 2372 |   +1.33  405 |   +5.95 1020 |  Hawaii
1249  Kaseem Watson             =  +0.60      298  |   +0.03 1635 |   +0.56  998 |   +1.73 1404 |  East Carolina
1250  Owen Larson               =  +0.60      348  |   +0.33 1336 |   +0.27 1318 |   +2.69 1316 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Avery Thomas II           =  +0.59      227  |   -0.29 1944 |   +0.89  686 |   +5.65 1036 |  Kennesaw St.
1252  Isaac Celiscar            =  +0.59      235  |   -0.14 1807 |   +0.74  839 |  +10.68  658 |  Baylor
1253  Damien Mayo Jr.           =  +0.59      291  |   +0.96  729 |   -0.37 2024 |   +5.73 1031 |  Southern Ill.
1254  Mekai Johnson             =  +0.59      111  |   -0.52 2180 |   +1.11  518 |   +6.05 1010 |  Saint Joseph's
1255  Amadou Doumbia            =  +0.59      214  |   -0.27 1919 |   +0.86  709 |   +4.72 1130 |  Arkansas St.
1256  Noah Feddersen            =  +0.59      266  |   -0.82 2458 |   +1.41  356 |   +4.67 1135 |  Colorado
1257  Joshua Dalton             =  +0.59      280  |   +0.51 1140 |   +0.07 1527 |   -4.25 1960 |  Elon
1258  Isaiah Chappell           =  +0.58      267  |   +0.23 1424 |   +0.35 1206 |   +5.87 1023 |  UC Davis
1259  Bradyn Hubbard            =  +0.58      224  |   +1.56  375 |   -0.98 2628 |   -1.25 1660 |  Little Rock
1260  Christian Doerr           =  +0.58      215  |   -0.08 1740 |   +0.66  910 |   +8.01  850 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Jaiden Glover-Toscano     =  +0.58      284  |   +0.02 1647 |   +0.55 1006 |   +6.05 1011 |  Saint Joseph's
1262  Alonzo Clawson-Smith      =  +0.58      207  |   +0.81  867 |   -0.23 1874 |   -8.22 2322 |  Southeast Mo. St.
1263  Devon Pryor               =  +0.58      256  |   -0.50 2146 |   +1.07  556 |   -3.12 1846 |  UTRGV
1264  Jacob Bascom              =  +0.58      147  |   -0.92 2535 |   +1.50  296 |   -2.18 1756 |  Central Mich.
1265  Jamie Kaiser, Jr.         =  +0.58      339  |   +0.77  899 |   -0.20 1838 |   +4.47 1153 |  Richmond
1266  Deywilk Tavarez           =  +0.57      128  |   +1.12  618 |   -0.55 2213 |   -3.76 1912 |  Hofstra
1267  Jonas Boulefaa            =  +0.57      149  |   +0.72  943 |   -0.15 1792 |  +14.63  411 |  Murray St.
1268  Kai Simpson               =  +0.57      273  |   +0.28 1372 |   +0.28 1298 |   -6.33 2154 |  Northwestern St.
1269  Armon Almuttar            =  +0.57       97  |   -0.10 1763 |   +0.67  898 |   -2.86 1818 |  Northwestern St.
1270  TJ Power                  =  +0.57      368  |   +0.52 1132 |   +0.04 1567 |   +1.88 1394 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Jaidyn Coon               =  +0.57      105  |   +0.09 1577 |   +0.48 1077 |  +15.54  358 |  Iowa
1272  Boogie Fland              =  +0.57      122  |   +0.26 1400 |   +0.31 1262 |   +3.91 1212 |  Florida
1273  Aidan McDowell            =  +0.57      312  |   +0.04 1627 |   +0.53 1027 |   -3.48 1881 |  Sam Houston
1274  Bryson Lucas              =  +0.56      305  |   +1.94  243 |   -1.38 2879 |   -1.35 1676 |  FGCU
1275  Darius Adams              =  +0.56      190  |   -0.38 2035 |   +0.94  652 |  +13.06  495 |  NC State
1276  Yoav Berman               =  +0.56      330  |   +0.52 1133 |   +0.04 1569 |   +7.22  922 |  Duquesne
1277  Zati Loubaki              =  +0.56       91  |   -0.23 1887 |   +0.79  769 |   +7.06  934 |  Utah
1278  Sean Logan                =  +0.56      276  |   -0.85 2478 |   +1.41  355 |   +5.07 1095 |  Saint Joseph's
1279  Amon Dörries              =  +0.56      266  |   +1.83  277 |   -1.28 2815 |   +4.77 1124 |  Richmond
1280  Jazz Gardner              =  +0.55      147  |   -0.49 2136 |   +1.04  572 |   +8.47  819 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Augustus Gerhart          =  +0.55      218  |   +0.46 1205 |   +0.10 1505 |   +3.20 1270 |  Penn
1282  Tristen Guillouette       =  +0.55      104  |   +0.83  849 |   -0.28 1918 |   +5.26 1080 |  FGCU
1283  Ashton Simmons            =  +0.55      100  |   +0.70  967 |   -0.15 1790 |   +6.51  968 |  SFA
1284  Jahki Gupton              =  +0.55      151  |   +2.82   57 |   -2.27 3141 |   -7.46 2250 |  Norfolk St.
1285  Adlan Elamin              =  +0.55      123  |   +0.11 1553 |   +0.44 1115 |  +12.09  555 |  Cincinnati
1286  Curtis Williams Jr.       =  +0.55      256  |   -0.17 1836 |   +0.72  853 |  +13.47  474 |  High Point
1287  Izan Almansa              =  +0.54      218  |   -0.63 2283 |   +1.17  481 |   +4.96 1112 |  Gonzaga
1288  Josiah Sanders            =  +0.54      312  |   +0.84  834 |   -0.30 1938 |   +5.51 1055 |  Colorado
1289  Jamarion Davis-Fleming    =  +0.54      104  |   -0.92 2534 |   +1.46  320 |   +5.76 1028 |  Alabama
1290  Peyton Marshall           =  +0.53      122  |   +0.47 1190 |   +0.06 1539 |  +10.39  678 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Papa Amadou Kante         =  +0.53      189  |   +0.50 1156 |   +0.03 1576 |   -0.54 1605 |  Little Rock
1292  Stas Sivka                =  +0.53      173  |   +0.67  995 |   -0.14 1781 |   -0.05 1563 |  William & Mary
1293  Gavin Ripp                =  +0.53      311  |   -0.29 1941 |   +0.82  747 |   +4.12 1189 |  Pacific
1294  Dwayne Aristode           =  +0.52      150  |   +1.04  657 |   -0.52 2187 |   +4.03 1197 |  Oregon
1295  Jaylen Fenner             =  +0.52      313  |   -0.04 1699 |   +0.56 1004 |   +3.74 1226 |  Louisiana Tech
1296  Zion Ibekwe               =  +0.52       97  |   +0.59 1065 |   -0.08 1696 |   -1.26 1663 |  Hampton
1297  Nick Allen                =  +0.52      113  |   -0.08 1749 |   +0.60  955 |   +6.75  956 |  Illinois St.
1298  Terry McMorris            =  +0.51      204  |   -0.64 2303 |   +1.15  491 |   +4.69 1133 |  San Diego
1299  Okku Federiko             =  +0.51      264  |   +0.50 1150 |   +0.01 1605 |   -1.00 1638 |  Northwestern
1300  Paulius Narvilas          =  +0.51      248  |   +0.80  872 |   -0.29 1936 |   +2.12 1362 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Maruan Cicic              =  +0.51      122  |   +1.00  698 |   -0.49 2155 |   -1.55 1697 |  Green Bay
1302  Nolan Winter              =  +0.51      278  |   -0.01 1679 |   +0.51 1040 |   +3.01 1290 |  Wisconsin
1303  Trey Harris III           =  +0.50      173  |   +0.17 1489 |   +0.33 1225 |   +0.46 1510 |  Tarleton St.
1304  Dayton Forsythe           =  +0.50      138  |   +0.69  976 |   -0.19 1825 |   +7.49  894 |  Oklahoma
1305  Erich Harding             =  +0.50      162  |   -1.09 2666 |   +1.59  246 |   +3.51 1248 |  Marshall
1306  Nes Emeneke               =  +0.50      143  |   -0.28 1929 |   +0.78  780 |   +4.51 1147 |  UC Irvine
1307  Josiah Moore              =  +0.50      275  |   -0.36 2017 |   +0.86  710 |   +2.43 1338 |  Tulane
1308  Carter Bjerke             =  +0.50      363  |   +0.74  929 |   -0.24 1886 |   +4.94 1113 |  St. Thomas (MN)
1309  Jamier Jones              =  +0.49      228  |   +0.22 1436 |   +0.27 1316 |   +9.50  734 |  Missouri
1310  Brady MacAdams            =  +0.49      100  |   -0.36 2009 |   +0.85  719 |   +2.37 1342 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Howie Keene               =  +0.49      200  |   +0.34 1327 |   +0.15 1443 |   -2.03 1741 |  Montana St.
1312  Nyk Lewis                 =  +0.49      301  |   +0.97  721 |   -0.48 2146 |   +9.27  749 |  VCU
1313  Dominykas Daubaris        =  +0.49      146  |   +1.17  596 |   -0.68 2348 |   +8.90  785 |  California
1314  BJ Ward                   =  +0.49      335  |   +0.55 1094 |   -0.06 1687 |   +1.83 1398 |  ETSU
1315  Michael Walz              =  +0.49      211  |   +0.13 1534 |   +0.36 1204 |   +6.98  942 |  Charlotte
1316  Harrison Beauchamp        =  +0.49      100  |   +0.87  804 |   -0.38 2037 |   -5.50 2074 |  Central Ark.
1317  Isaac Davis               =  +0.49      214  |   +0.53 1118 |   -0.05 1669 |   +2.43 1337 |  Utah Valley
1318  Trey Williams Jr          =  +0.48      131  |   +0.16 1499 |   +0.32 1237 |   +0.93 1454 |  Missouri St.
1319  JT Pettigrew              =  +0.48      248  |   +0.73  935 |   -0.25 1898 |   +4.05 1195 |  Valparaiso
1320  Josh Lowe                 =  +0.48      220  |   +0.47 1185 |   +0.00 1610 |   -4.28 1963 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Bradley Floyd             =  +0.48      207  |   -0.89 2513 |   +1.37  382 |   -3.96 1928 |  Austin Peay
1322  Wei Lin                   =  +0.47      142  |   +0.19 1473 |   +0.28 1299 |   +5.32 1073 |  Oregon
1323  TreVaun Clark             =  +0.47      126  |   -0.05 1711 |   +0.52 1029 |   +0.00 1555 |  UT Arlington
1324  Pearson Carmichael        =  +0.47      225  |   +0.41 1251 |   +0.06 1547 |   +8.13  841 |  Boise St.
1325  Liutauras Lelevicius      =  +0.47      312  |   +0.51 1148 |   -0.04 1656 |   +2.88 1298 |  Clemson
1326  Ilia Ermakov              =  +0.47      300  |   +0.70  966 |   -0.23 1878 |   +7.50  891 |  St. Bonaventure
1327  Jayden Pretty             =  +0.47      111  |   +0.10 1562 |   +0.37 1194 |   +0.77 1475 |  South Carolina St.
1328  Lazar Djokovic            =  +0.46      294  |   -0.11 1769 |   +0.57  994 |   +9.06  770 |  VCU
1329  Mookie Cook               =  +0.46      204  |   +0.57 1082 |   -0.11 1743 |   +5.43 1059 |  San Jose St.
1330  Sean Jones                =  +0.46      377  |   +0.10 1565 |   +0.36 1199 |   -1.37 1680 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Cade Bennett              =  +0.46      161  |   +1.18  591 |   -0.72 2392 |   -3.80 1916 |  Northern Ariz.
1332  Kevon Vanderhorst         =  +0.46      412  |   -0.75 2397 |   +1.21  451 |   +0.39 1518 |  Iona
1333  Tyran Mason               =  +0.45      326  |   +0.14 1525 |   +0.31 1256 |   +2.74 1308 |  ETSU
1334  Jeremiah Davis            =  +0.45      227  |   +1.64  349 |   -1.18 2763 |   -3.56 1891 |  Montana St.
1335  Karl Poom                 =  +0.45      165  |   +0.93  761 |   -0.48 2149 |   -5.16 2051 |  North Dakota St.
1336  Kiyan Anthony             =  +0.45      207  |   -0.23 1885 |   +0.69  883 |   +9.43  737 |  Syracuse
1337  Terrance Arceneaux        =  +0.45      150  |   +0.38 1284 |   +0.07 1533 |  +16.26  327 |  George Washington
1338  Tajuan Simpkins           =  +0.45      233  |   +1.46  417 |   -1.01 2656 |   +8.30  825 |  Mississippi St.
1339  Dylan Bordon              =  +0.45      342  |   -0.52 2183 |   +0.97  616 |   +4.10 1192 |  San Francisco
1340  Maksim Brnovic            =  +0.44      156  |   +0.94  757 |   -0.49 2158 |  +11.12  628 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Lenny Anigbata            =  +0.44      230  |   +0.54 1114 |   -0.09 1716 |   +3.10 1281 |  Chattanooga
1342  De'Ante Green             =  +0.44      275  |   +0.68  983 |   -0.24 1880 |   +4.37 1164 |  Tennessee Tech
1343  Brendan Coyle             =  +0.44      402  |   +0.10 1568 |   +0.35 1213 |   +5.34 1071 |  Siena
1344  Jeff Nwankwo              =  +0.44      315  |   -0.24 1895 |   +0.68  886 |   -3.41 1872 |  Youngstown St.
1345  Malick Diallo             =  +0.44      135  |   -0.50 2150 |   +0.94  650 |   +2.77 1307 |  Loyola Chicago
1346  Fallou Diagne             =  +0.44       96  |   +0.55 1099 |   -0.11 1742 |   -2.04 1743 |  Southern Miss.
1347  Federico Grani            =  +0.44      116  |   +0.06 1602 |   +0.37 1185 |   +9.91  714 |  New Mexico
1348  Sam Walters               =  +0.44      185  |   +0.46 1203 |   -0.02 1642 |   -2.78 1810 |  Troy
1349  Kam Burton                =  +0.43      257  |   +1.79  292 |   -1.36 2863 |   -1.03 1639 |  La Salle
1350  Christophe Pare           =  +0.43      119  |   -1.07 2652 |   +1.50  295 |  -11.03 2562 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Sean Cusano               =  +0.43      114  |   +1.04  656 |   -0.61 2283 |   +4.57 1144 |  Chattanooga
1352  Brandon Rechsteiner       =  +0.43      363  |   +0.09 1574 |   +0.34 1219 |   -2.15 1753 |  Kansas St.
1353  Jalyn Collingwood         =  +0.43       90  |   +0.15 1509 |   +0.28 1306 |   +8.95  780 |  Mississippi St.
1354  Dillon Tingler            =  +0.43      196  |   -0.60 2260 |   +1.03  578 |   -0.83 1623 |  Drexel
1355  Travis Perry              =  +0.43      141  |   +0.52 1130 |   -0.10 1722 |   +8.30  827 |  Dayton
1356  Rahmir Barno              =  +0.43      171  |   +1.18  588 |   -0.76 2427 |   -1.99 1739 |  UC San Diego
1357  DeShawn Gory              =  +0.42      347  |   +0.31 1353 |   +0.12 1482 |  +13.68  463 |  Oregon St.
1358  Dace Pleasant             =  +0.42      183  |   -0.93 2540 |   +1.35  389 |   -7.38 2245 |  Omaha
1359  Jay Rodgers               =  +0.42       96  |   -0.01 1685 |   +0.43 1119 |   +6.84  949 |  Penn St.
1360  Baye Fall                 =  +0.42      122  |   +0.04 1617 |   +0.38 1180 |   +2.71 1313 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Tyler Harris              =  +0.42      116  |   -0.78 2415 |   +1.20  458 |   +3.12 1279 |  UNLV
1362  Tre Powell                =  +0.42      117  |   +0.80  878 |   -0.38 2036 |  -12.27 2643 |  Alabama St.
1363  Marcus Adams Jr.          =  +0.41      114  |   -1.20 2738 |   +1.62  237 |   +2.86 1301 |  Hawaii
1364  Parker Jones              =  +0.41      286  |   +0.95  738 |   -0.54 2206 |   -3.55 1887 |  Colgate
1365  Dominic Pangonis          =  +0.41      112  |   +0.62 1043 |   -0.20 1851 |  +11.49  600 |  Wright St.
1366  Makhan Diouf              =  +0.41      161  |   -0.27 1920 |   +0.68  892 |   -2.23 1765 |  Lindenwood
1367  Luke Rasmussen            =  +0.41      230  |   -0.22 1872 |   +0.62  937 |   +3.67 1230 |  Marshall
1368  Jhett Carter              =  +0.41      208  |   +0.71  959 |   -0.30 1943 |   -1.05 1640 |  Wofford
1369  Evan Ashe                 =  +0.40      174  |   +0.13 1533 |   +0.27 1320 |   -1.15 1648 |  Binghamton
1370  Gavin Doty                =  +0.40      189  |   +0.52 1129 |   -0.13 1761 |  +12.22  544 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Marin Petkov              =  +0.40      101  |   -0.32 1967 |   +0.72  856 |   +3.55 1242 |  Ohio
1372  Jeremiah Jones            =  +0.40      248  |   +0.50 1153 |   -0.10 1732 |   +7.12  927 |  Lamar University
1373  Abdullah Ahmed            =  +0.40      183  |   -1.25 2761 |   +1.64  230 |   -0.08 1565 |  Massachusetts
1374  Landon Clark              =  +0.40      273  |   +0.53 1121 |   -0.13 1767 |   +0.67 1480 |  Princeton
1375  Julius Price              =  +0.39      388  |   +0.62 1038 |   -0.23 1871 |   +6.57  963 |  Stanford
1376  Ryan Hunt                 =  +0.39      126  |   +0.58 1076 |   -0.18 1817 |  +11.96  562 |  TCU
1377  Nic Codie                 =  +0.39      142  |   -0.92 2533 |   +1.31  413 |   +8.16  840 |  SMU
1378  Cooper Schwieger          =  +0.39      140  |   -0.37 2028 |   +0.76  806 |  +12.92  502 |  Florida St.
1379  Izaiah Pasha              =  +0.39      230  |   -0.20 1858 |   +0.59  968 |   +7.32  913 |  Duquesne
1380  Eoin Dillon               =  +0.38      165  |   -0.45 2104 |   +0.83  730 |   +0.51 1501 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Jaden Tengan              =  +0.38      321  |   +1.97  234 |   -1.59 2983 |   -5.78 2108 |  Long Beach St.
1382  Evan Boisdur              =  +0.38      236  |   +0.27 1384 |   +0.11 1491 |   -2.03 1742 |  Abilene Christian
1383  Xavier Amos               =  +0.38      131  |   -0.57 2232 |   +0.95  635 |   +6.12 1006 |  Loyola Chicago
1384  Mikehi Williams           =  +0.38      180  |   +0.88  795 |   -0.50 2164 |   +3.51 1249 |  Cornell
1385  Alliou Fall               =  +0.38      180  |   -0.69 2334 |   +1.06  559 |   +1.34 1430 |  Iona
1386  Riley Massey              =  +0.37      362  |   +1.26  532 |   -0.89 2549 |   -5.67 2092 |  North Dakota St.
1387  Matt Dann                 =  +0.37      120  |   +0.05 1614 |   +0.33 1228 |   -3.86 1921 |  Sam Houston
1388  BJ Ranson                 =  +0.37      286  |   -0.26 1906 |   +0.63  931 |   +4.62 1138 |  Saint Joseph's
1389  Dean Shepherd             =  +0.37      149  |   +0.07 1596 |   +0.30 1276 |   +0.83 1467 |  Delaware St.
1390  Kaden Magwood             =  +0.37      125  |   -0.36 2008 |   +0.72  848 |  +10.55  669 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Olivier Rioux             =  +0.37      161  |   +0.33 1334 |   +0.04 1573 |   +2.96 1292 |  UC Irvine
1392  Jayce Nathaniel           =  +0.37      206  |   +0.18 1482 |   +0.18 1416 |   +4.98 1107 |  UIC
1393  Chace Holley              =  +0.37      183  |   -0.44 2095 |   +0.81  756 |   +4.81 1120 |  San Diego
1394  Jorke Aav                 =  +0.36      159  |   -0.51 2168 |   +0.87  697 |   -0.50 1598 |  Longwood
1395  Brock Vice                =  +0.36      259  |   +0.90  784 |   -0.54 2202 |   -2.81 1813 |  Kansas St.
1396  Nikas Stuknys             =  +0.36      172  |   +0.55 1097 |   -0.19 1828 |   +2.52 1328 |  UT Martin
1397  Sam Wright                =  +0.36      245  |   +0.55 1096 |   -0.19 1832 |   -2.74 1806 |  Colgate
1398  Tim Franks                =  +0.36      302  |   +0.29 1366 |   +0.07 1532 |   +3.94 1208 |  St. Thomas (MN)
1399  Jaziah Harper             =  +0.36      186  |   +1.73  315 |   -1.37 2868 |   -5.20 2056 |  North Dakota St.
1400  Tristan Hankins           =  +0.36      325  |   +0.74  921 |   -0.39 2047 |   -2.28 1768 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  CHRIS.JONES               =  +0.36      163  |   +0.00 1668 |   +0.35 1205 |   +6.57  964 |  Georgia St.
1402  DANIEL.JAMES              =  +0.35      162  |   -0.83 2462 |   +1.18  465 |   -1.96 1736 |  Central Conn. St.
1403  Michael Madueme           =  +0.35      165  |   -1.15 2708 |   +1.51  291 |   +5.14 1090 |  Columbia
1404  Mason Jones               =  +0.35      240  |   -0.96 2566 |   +1.32  412 |   -4.70 2005 |  Ball St.
1405  Baboucarr Njie            =  +0.35      166  |   +0.26 1398 |   +0.09 1512 |   +1.11 1443 |  Temple
1406  Dallas Thomas             =  +0.35      241  |   -0.48 2126 |   +0.83  740 |   +2.07 1369 |  Clemson
1407  Elijah Gertrude           =  +0.35      217  |   -0.21 1870 |   +0.56 1003 |  +13.93  446 |  Virginia
1408  Ethan Taylor              =  +0.35      127  |   +0.41 1254 |   -0.06 1690 |  +11.34  613 |  Michigan St.
1409  Izzy Miles                =  +0.35      124  |   +0.26 1396 |   +0.09 1517 |   -5.79 2109 |  Northwestern St.
1410  Marcus McDonald           =  +0.35      147  |   +0.04 1624 |   +0.30 1267 |   -8.46 2334 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Rashawn Tibby             =  +0.34       92  |   -0.11 1772 |   +0.45 1101 |   -1.74 1718 |  Central Conn. St.
1412  Jaden Steppe              =  +0.34      195  |   +0.70  969 |   -0.36 2005 |   -2.89 1821 |  Montana St.
1413  Tylis Jordan              =  +0.34      365  |   +1.65  345 |   -1.31 2831 |   +4.99 1106 |  Georgia Tech
1414  A'lahn Sumler             =  +0.34      344  |   +0.15 1516 |   +0.19 1407 |   +9.52  733 |  Pittsburgh
1415  James O'Donnell           =  +0.34      155  |   -0.06 1721 |   +0.39 1153 |   -0.52 1602 |  Portland
1416  Ethan Lin                 =  +0.34      197  |   +1.02  672 |   -0.69 2357 |   +2.26 1354 |  Penn
1417  Tayshawn Comer            =  +0.34      253  |   -0.74 2376 |   +1.07  554 |   +3.03 1289 |  Washington
1418  Ty Pence                  =  +0.34      185  |   -0.35 2006 |   +0.69  879 |   +6.28  988 |  Akron
1419  Damarion Winston          =  +0.33      122  |   -1.10 2673 |   +1.44  339 |   -4.92 2028 |  A&M-Corpus Christi
1420  Tristan Burth             =  +0.33      213  |   -0.75 2398 |   +1.09  542 |   -1.95 1734 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Tijan Saine Jr.           =  +0.33      308  |   +0.45 1215 |   -0.12 1758 |   +0.36 1528 |  FIU
1422  Kent Jackson              =  +0.33      303  |   -0.24 1896 |   +0.57  988 |   -4.76 2009 |  North Florida
1423  Jaxson Terry              =  +0.32      126  |   +0.60 1051 |   -0.29 1928 |   +3.76 1224 |  Boston U.
1424  Alessandro Perotti        =  +0.32      171  |   -0.85 2472 |   +1.16  483 |   -2.07 1745 |  USC Upstate
1425  Jamal Sumlin              =  +0.32      250  |   +0.62 1040 |   -0.30 1945 |   +0.55 1493 |  Kent St.
1426  Jaheem Webber             =  +0.32      205  |   +0.36 1302 |   -0.04 1661 |   +5.65 1037 |  Southern Ill.
1427  Jabri Fitzpatrick         =  +0.31      253  |   +0.23 1423 |   +0.08 1522 |   +3.00 1291 |  Eastern Mich.
1428  Aaron Ekwere              =  +0.31      288  |   -0.44 2090 |   +0.75  818 |   -3.72 1906 |  The Citadel
1429  Mynor Strong              =  +0.31      379  |   -0.28 1928 |   +0.59  963 |   -1.65 1707 |  Toledo
1430  Zach Kinziger             =  +0.31      134  |   +0.65 1011 |   -0.34 1989 |   +3.90 1216 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Troy Plumtree             =  +0.31      163  |   +2.07  199 |   -1.77 3043 |   -5.45 2073 |  Cal Poly
1432  Je'Shawn Stevenson        =  +0.30      334  |   +0.49 1164 |   -0.19 1823 |   +0.91 1458 |  North Texas
1433  Kaleb Popotte             =  +0.30       94  |   -0.74 2378 |   +1.04  574 |   -9.05 2386 |  Chicago St.
1434  Maximo Adams              =  +0.30      264  |   -1.18 2726 |   +1.48  308 |   +4.70 1132 |  North Carolina
1435  Brandon Garrison          =  +0.29      219  |   +1.58  367 |   -1.29 2822 |   +3.48 1252 |  Alabama
1436  Owen Bronston, Jr.        =  +0.29      135  |   +0.09 1579 |   +0.20 1398 |   -3.27 1862 |  Cleveland St.
1437  Ashton Reynolds           =  +0.29      174  |   -0.31 1958 |   +0.60  956 |   -7.11 2215 |  Central Conn. St.
1438  Kany Musungay Tchanda     =  +0.29      126  |   +0.64 1026 |   -0.35 1991 |   -3.04 1835 |  Longwood
1439  Tony Williams             =  +0.29      294  |   +0.15 1517 |   +0.14 1459 |   +2.05 1372 |  Fairfield
1440  Danny Delgardo III        =  +0.28      254  |   -0.01 1683 |   +0.29 1290 |   +2.66 1319 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Carlos Medlock Jr.        =  +0.28      136  |   +0.63 1028 |   -0.35 1997 |  +10.92  644 |  Michigan St.
1442  James Morrow              =  +0.28      170  |   +0.35 1318 |   -0.07 1691 |   -8.43 2331 |  Jacksonville
1443  Isaiah Brown              =  +0.28      129  |   +0.02 1649 |   +0.26 1328 |   -0.00 1557 |  Howard
1444  Frederik Erichsen         =  +0.28      247  |   -0.52 2178 |   +0.79  766 |   -3.72 1908 |  Radford
1445  Trap Johnson              =  +0.28      266  |   -0.35 2002 |   +0.63  933 |   +1.32 1431 |  VMI
1446  Yaroslav Nikonov          =  +0.28      316  |   +0.57 1080 |   -0.30 1937 |   -1.94 1732 |  Portland St.
1447  Yoav Vitlem               =  +0.28      314  |   -1.22 2745 |   +1.49  302 |   +3.81 1220 |  San Francisco
1448  Bryce Ruglass Dortch      =  +0.27      136  |   -0.16 1824 |   +0.43 1118 |   +9.23  756 |  Notre Dame
1449  Timoty van der Knaap      =  +0.27      175  |   -1.16 2709 |   +1.43  344 |   -2.37 1783 |  Bradley
1450  Eren Banks                =  +0.27      179  |   +0.12 1549 |   +0.15 1442 |   +0.00 1556 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Chike Ndefo               =  +0.27      117  |   -2.11 3106 |   +2.37   62 |   +7.11  930 |  Towson
1452  LaDricus Pittman          =  +0.26      302  |   +0.48 1177 |   -0.22 1862 |   -2.64 1802 |  Drexel
1453  Myles Mayfield            =  +0.26      295  |   +0.50 1157 |   -0.23 1876 |   -4.73 2007 |  UNC Asheville
1454  Marvin Christie III       =  +0.26      100  |   -0.26 1907 |   +0.52 1034 |   -0.91 1626 |  Jacksonville St.
1455  Eric Parnell              =  +0.26      123  |   +0.73  938 |   -0.47 2139 |   +3.38 1257 |  Georgia St.
1456  Jordan Marsh              =  +0.26      160  |   +0.21 1443 |   +0.04 1565 |   +0.45 1514 |  Temple
1457  Dontae Russo-Nance        =  +0.26      169  |   -0.66 2318 |   +0.92  660 |   +7.10  932 |  Pepperdine
1458  Kanye Clary               =  +0.25       90  |   +0.16 1503 |   +0.09 1510 |   +3.48 1251 |  Oklahoma St.
1459  Martin Giant              =  +0.25      130  |   +0.66 1005 |   -0.41 2064 |   -5.82 2114 |  UNC Greensboro
1460  Matt Mayock               =  +0.25      308  |   +1.00  696 |   -0.75 2417 |   -0.14 1569 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Mason Lee                 =  +0.25      209  |   +0.50 1151 |   -0.25 1897 |   -1.31 1671 |  North Florida
1462  Caleb Hollenbeck          =  +0.25      199  |   +0.98  712 |   -0.73 2403 |   +3.84 1219 |  Tennessee Tech
1463  Christian Williams        =  +0.25      282  |   +0.50 1158 |   -0.25 1892 |   -0.01 1560 |  Cal St. Fullerton
1464  Kaden Tate                =  +0.24      173  |   -1.61 2971 |   +1.85  157 |   -6.21 2142 |  North Dakota St.
1465  Mujahiid Burton           =  +0.24       91  |   +0.73  942 |   -0.49 2152 |   +0.91 1456 |  N.C. A&T
1466  Dallis Dillard            =  +0.24      167  |   +0.57 1078 |   -0.33 1976 |   -1.88 1727 |  Temple
1467  TJ Burch                  =  +0.24      203  |   -0.37 2025 |   +0.61  947 |   +1.46 1417 |  Utah
1468  CJ Beaumont               =  +0.24       97  |   -0.09 1756 |   +0.33 1227 |   +6.19 1000 |  Kennesaw St.
1469  Karter Knox               =  +0.23      297  |   +0.53 1116 |   -0.30 1947 |   +1.97 1380 |  Louisville
1470  Tanner Hayhurst           =  +0.23      251  |   -0.83 2465 |   +1.06  562 |   +4.14 1188 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Elias Obenyah             =  +0.23      141  |   +0.19 1474 |   +0.04 1571 |   +4.85 1116 |  Stanford
1472  Connor Teasley            =  +0.23      108  |   -0.07 1738 |   +0.30 1273 |  -12.53 2665 |  Bethune-Cookman
1473  Saliou Niang              =  +0.23      265  |   +0.44 1220 |   -0.22 1864 |  +14.04  438 |  LSU
1474  Bryce Quinet              =  +0.22      366  |   +0.76  911 |   -0.53 2200 |   +0.48 1507 |  Evansville
1475  RJ.YOUNG                  =  +0.22      108  |   -0.57 2227 |   +0.79  770 |   -2.97 1826 |  Central Ark.
1476  Dallas Hobbs              =  +0.22      207  |   -0.00 1673 |   +0.22 1372 |   +0.55 1491 |  Rice
1477  Aeneas Alexander          =  +0.22      208  |   -0.10 1761 |   +0.32 1249 |   +2.04 1374 |  North Texas
1478  Oliver Kanden             =  +0.22      128  |   +1.04  663 |   -0.82 2479 |   +1.60 1412 |  Pepperdine
1479  Jack Graham               =  +0.21      274  |   -0.44 2094 |   +0.65  916 |   -1.61 1702 |  Marist
1480  Josh Reed                 =  +0.21      282  |   +0.19 1471 |   +0.02 1594 |   +3.64 1234 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Braelon Green             =  +0.21      280  |   -0.68 2326 |   +0.89  687 |   +2.86 1303 |  Eastern Mich.
1482  Felipe Quinones           =  +0.21      323  |   +1.32  499 |   -1.12 2733 |   +1.39 1425 |  Fla. Atlantic
1483  Sebastian Mack            =  +0.21      301  |   +0.40 1267 |   -0.19 1830 |   -0.29 1578 |  UNLV
1484  Edward Onyia              =  +0.20      169  |   -0.28 1934 |   +0.49 1067 |   -1.17 1650 |  Marist
1485  Dennis Parker, Jr.        =  +0.20      124  |   +0.83  843 |   -0.63 2292 |   +7.86  866 |  Kansas
1486  Ethan Potter              =  +0.20      282  |   +0.21 1452 |   -0.01 1622 |   -6.26 2146 |  Utah Tech
1487  Jarne Elouna Eyenga       =  +0.20      136  |   +1.23  559 |   -1.03 2667 |   +0.48 1508 |  Rice
1488  Christian Jones           =  +0.20      217  |   +0.26 1395 |   -0.06 1686 |  +12.67  517 |  Murray St.
1489  Jason Fontenet II         =  +0.20      266  |   +0.05 1609 |   +0.14 1450 |   +9.49  735 |  Rhode Island
1490  Cameron Holmes            =  +0.20      181  |   +0.89  786 |   -0.70 2371 |  +10.16  691 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Kaia Isaac                =  +0.20      238  |   -1.02 2611 |   +1.22  446 |   -4.22 1955 |  Portland
1492  Isaiah Watts              =  +0.20      259  |   -0.07 1728 |   +0.26 1325 |   -3.65 1899 |  UTSA
1493  RJ Nance                  =  +0.20      220  |   -0.67 2322 |   +0.87  702 |   -3.10 1844 |  Portland
1494  Elijah Parker             =  +0.19      167  |   +0.09 1578 |   +0.10 1499 |   -3.81 1918 |  Central Conn. St.
1495  Kedrick Curtis            =  +0.19      300  |   +1.67  336 |   -1.48 2939 |   -0.80 1619 |  Sacred Heart
1496  Issac Williamson          =  +0.19      204  |   -1.16 2714 |   +1.35  393 |   -1.18 1651 |  UNLV
1497  Justin McBride            =  +0.19      108  |   +0.46 1202 |   -0.27 1913 |   +6.11 1007 |  Kentucky
1498  Makhi Leach               =  +0.19      262  |   +1.13  611 |   -0.94 2602 |   +3.22 1267 |  Bowling Green
1499  Ozgur Cengiz              =  +0.19      167  |   +0.95  747 |   -0.76 2435 |   +1.28 1433 |  Stony Brook
1500  Eian Elmer                =  +0.18      215  |   -0.33 1979 |   +0.51 1038 |   +3.71 1228 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Micah Smith               =  +0.18      179  |   -0.08 1741 |   +0.26 1326 |   -9.22 2398 |  West Ga.
1502  Cameron Grant             =  +0.18      304  |   +1.14  608 |   -0.96 2611 |   -6.62 2173 |  UNC Greensboro
1503  Hamad Mousa               =  +0.18      287  |   +0.90  780 |   -0.72 2395 |   -8.02 2304 |  Cal Poly
1504  EJ Walker                 =  +0.18      180  |   +0.22 1438 |   -0.05 1667 |   +0.46 1509 |  Western Ky.
1505  Lucas Toukam              =  +0.18      242  |   +0.20 1456 |   -0.03 1649 |   -6.70 2182 |  Northern Ariz.
1506  Jalen Langsy              =  +0.17      308  |   +0.45 1209 |   -0.28 1925 |   +1.59 1413 |  South Alabama
1507  Cal Liston                =  +0.17      106  |   +0.23 1432 |   -0.05 1678 |   +1.67 1408 |  VMI
1508  Will Occomy               =  +0.17       99  |   -1.36 2837 |   +1.53  279 |   -3.44 1874 |  Robert Morris
1509  Victor Valdes             =  +0.17      279  |   +0.53 1115 |   -0.36 2018 |   +1.95 1385 |  Georgia Tech
1510  Jefferson McLamb          =  +0.17      195  |   -0.08 1742 |   +0.25 1343 |   -2.47 1790 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Tucker Anderson           =  +0.16      163  |   -0.08 1739 |   +0.24 1355 |   -4.02 1933 |  Central Ark.
1512  Preston Turner            =  +0.16      139  |   -1.17 2724 |   +1.34  403 |   -1.49 1693 |  UTSA
1513  Matija Samar              =  +0.16      187  |   +1.18  592 |   -1.02 2659 |   +2.88 1299 |  Kansas City
1514  Tiefing Diawara           =  +0.16      117  |   +1.53  385 |   -1.38 2875 |   +6.79  952 |  South Fla.
1515  Dylan Benner              =  +0.16      180  |   +0.28 1379 |   -0.12 1759 |   -2.29 1769 |  Army West Point
1516  Christian Alston          =  +0.16      168  |   +0.93  769 |   -0.77 2441 |   -1.28 1667 |  Tennessee St.
1517  Sasha Savkov              =  +0.15      301  |   -0.45 2107 |   +0.61  951 |   +3.53 1243 |  UT Martin
1518  Devyn Martin              =  +0.15       93  |   -0.25 1905 |   +0.41 1142 |   -1.37 1681 |  Lipscomb
1519  Dayton Williams           =  +0.15       93  |   +0.47 1188 |   -0.32 1962 |   +5.36 1068 |  Loyola Chicago
1520  Ne'quan Brown             =  +0.15      207  |   +0.72  946 |   -0.57 2238 |   -2.14 1752 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Ty-Laur Johnson           =  +0.15      238  |   -0.76 2411 |   +0.91  669 |   -2.36 1781 |  Tennessee St.
1522  Cauã Pacheco              =  +0.15      211  |   -0.34 1989 |   +0.49 1069 |   -2.77 1809 |  Troy
1523  Dominykas Pleta           =  +0.15      191  |   -0.46 2115 |   +0.61  948 |  +12.34  537 |  Iowa St.
1524  Louis OKeefe              =  +0.15      145  |   -0.80 2446 |   +0.95  640 |   +0.80 1469 |  Princeton
1525  Josiah Parker             =  +0.15      207  |   +0.60 1054 |   -0.46 2116 |   +7.10  931 |  Georgetown
1526  Jacob Meyer               =  +0.14      390  |   -0.11 1771 |   +0.25 1333 |   +2.84 1304 |  Georgia St.
1527  Aidan Rice                =  +0.14      211  |   -0.07 1727 |   +0.21 1392 |   -3.07 1838 |  UC Riverside
1528  Jackson Hicke             =  +0.14      369  |   -0.16 1821 |   +0.30 1271 |   +0.01 1554 |  Princeton
1529  Jameel Morris             =  +0.14      196  |   -0.13 1795 |   +0.28 1304 |  -12.07 2627 |  Bethune-Cookman
1530  Del Jones                 =  +0.14      103  |   -0.90 2516 |   +1.04  571 |   +8.10  844 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  David Torresani           =  +0.13      107  |   -1.44 2882 |   +1.57  255 |   +9.41  740 |  San Diego St.
1532  Victor Okojie             =  +0.13      374  |   +0.13 1535 |   +0.00 1614 |   -0.45 1590 |  UMass Lowell
1533  Ty'Reek Coleman           =  +0.13      159  |   +0.40 1266 |   -0.27 1908 |  +11.73  580 |  Iowa
1534  Cameron Elwer             =  +0.13      224  |   +0.96  727 |   -0.83 2491 |   +6.28  987 |  Furman
1535  Lazerek Houston           =  +0.13      331  |   +1.29  519 |   -1.16 2753 |   -2.29 1770 |  Washington St.
1536  Charlie Dimmock           =  +0.13       98  |   -0.31 1963 |   +0.44 1109 |   -5.72 2100 |  Denver
1537  Vasileious Pourlidas      =  +0.13      173  |   +1.23  548 |   -1.11 2724 |   +2.22 1356 |  N.C. A&T
1538  Josh Smith                =  +0.13      206  |   +0.58 1075 |   -0.45 2108 |   -5.68 2096 |  Southern Ind.
1539  Daniel Ogunyemi           =  +0.12      267  |   +0.40 1265 |   -0.28 1920 |   -5.16 2052 |  Yale
1540  Deke Cooper Jr            =  +0.12      171  |   +0.59 1069 |   -0.46 2122 |   +1.38 1426 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Aiden Disu                =  +0.12      275  |   -0.66 2316 |   +0.79  775 |   +1.74 1403 |  Iona
1542  Kyle Waltz                =  +0.12      176  |   +0.78  895 |   -0.66 2321 |   +2.57 1322 |  Miami (OH)
1543  Jasiah Jervis             =  +0.12      270  |   -0.57 2229 |   +0.69  873 |  +10.22  687 |  Michigan St.
1544  Madison Durr              =  +0.12      294  |   -0.37 2034 |   +0.49 1060 |   -9.66 2440 |  Monmouth
1545  Nate Malosa               =  +0.12      250  |   -1.20 2733 |   +1.32  409 |  -11.44 2590 |  Milwaukee
1546  Anthony Isaac Jr.         =  +0.12      237  |   -0.05 1714 |   +0.17 1424 |   -4.22 1957 |  Purdue Fort Wayne
1547  Darius Ratliff            =  +0.12      229  |   -0.05 1716 |   +0.17 1421 |  +12.93  501 |  Southern California
1548  Dragos Lungu              =  +0.12      325  |   +0.38 1283 |   -0.27 1911 |   +1.36 1428 |  Fresno St.
1549  Peteris Pinnis            =  +0.12      134  |   +0.17 1488 |   -0.06 1681 |  +11.51  597 |  Oregon St.
1550  Marvin McGhee IV          =  +0.12      163  |   +0.99  704 |   -0.87 2533 |   +9.21  759 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Reese Miller              =  +0.11      246  |   -0.56 2216 |   +0.67  900 |   +5.52 1052 |  UTEP
1552  Seydina N'Diaye           =  +0.11      194  |   -0.67 2320 |   +0.78  781 |   +0.58 1488 |  FIU
1553  Austin Williford          =  +0.11      210  |   -0.80 2438 |   +0.91  672 |   +5.53 1051 |  Saint Joseph's
1554  Jeremy Elyzee             =  +0.11      310  |   +1.29  522 |   -1.18 2760 |   +0.55 1494 |  UAB
1555  Will McClendon            =  +0.10      245  |   +0.88  798 |   -0.77 2442 |   +3.98 1202 |  Pepperdine
1556  Isaiah Malone             =  +0.10      161  |   +0.62 1036 |   -0.52 2188 |   +3.09 1282 |  UCF
1557  Justin Bolis              =  +0.10      268  |   +0.07 1594 |   +0.02 1584 |   -7.73 2279 |  Omaha
1558  Levi Ball                 =  +0.09      199  |   -0.57 2225 |   +0.66  904 |   +5.42 1061 |  Kennesaw St.
1559  Elijah Brooks             =  +0.09      195  |   -0.46 2113 |   +0.55 1008 |   -1.99 1738 |  FGCU
1560  Jayden Ndjigue            =  +0.09      110  |   -0.50 2151 |   +0.59  967 |   -4.40 1975 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Zack Davidson             =  +0.09      196  |   +0.03 1643 |   +0.06 1534 |   +3.52 1244 |  Hawaii
1562  Isaiah Howard             =  +0.09      317  |   -0.15 1818 |   +0.24 1351 |   -2.80 1812 |  Grambling
1563  Andy Sigiscar             =  +0.09      188  |   -0.48 2128 |   +0.57  992 |   +0.85 1464 |  LMU (CA)
1564  Blake Forrest             =  +0.09      224  |   -0.30 1954 |   +0.39 1165 |   -4.36 1971 |  Colgate
1565  Alex Atkinson             =  +0.09      146  |   -1.36 2836 |   +1.44  331 |   +5.29 1077 |  Towson
1566  Abijah Franklin           =  +0.08      246  |   +0.77  904 |   -0.68 2355 |   +5.49 1057 |  Furman
1567  Tahlan Pettway            =  +0.08      344  |   +1.22  564 |   -1.14 2743 |   +5.08 1094 |  UNCW
1568  Brennan Miller            =  +0.08      219  |   +0.51 1143 |   -0.43 2084 |   -4.20 1952 |  SIUE
1569  Blake Nettles             =  +0.08      124  |   +0.12 1544 |   -0.04 1660 |  -12.88 2689 |  Jackson St.
1570  Ali Diouf                 =  +0.07      103  |   +1.00  695 |   -0.92 2588 |   -3.81 1919 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Stefanos Spartalis        =  +0.07      371  |   -0.72 2365 |   +0.79  767 |   -9.07 2388 |  Monmouth
1572  Josh Hayes                =  +0.07      174  |   -1.01 2602 |   +1.08  547 |   -0.50 1599 |  Tarleton St.
1573  Vice Zanki                =  +0.07      105  |   +0.14 1520 |   -0.07 1695 |   -2.72 1804 |  La Salle
1574  Tom House                 =  +0.07      294  |   +1.25  541 |   -1.19 2766 |   +5.53 1050 |  Furman
1575  Ognjen Stankovic          =  +0.06      263  |   -0.47 2122 |   +0.53 1019 |   -4.41 1976 |  Manhattan
1576  Khani Rooths              =  +0.06      238  |   -1.05 2639 |   +1.12  510 |   +5.73 1030 |  Oklahoma
1577  Kareem Watson             =  +0.06      206  |   -0.61 2265 |   +0.67  896 |  -15.21 2816 |  Wagner
1578  Courtland Muldrew         =  +0.06      114  |   -0.25 1901 |   +0.31 1258 |  +10.10  698 |  Georgia Tech
1579  Ethan Croley              =  +0.05      266  |   +1.07  645 |   -1.01 2658 |   -3.60 1896 |  Jacksonville St.
1580  Jordan Pyke               =  +0.05      302  |   +0.55 1098 |   -0.49 2160 |   +5.21 1082 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Ashley Sims, II           =  +0.05      282  |   -0.32 1968 |   +0.37 1184 |  -10.80 2536 |  Southeastern La.
1582  Mikah Ballew              =  +0.05      271  |   +0.35 1321 |   -0.29 1935 |   -1.54 1696 |  CSUN
1583  Elidjah Savane            =  +0.05      225  |   -1.04 2624 |   +1.09  540 |   -1.06 1642 |  Ga. Southern
1584  Jayden Harrington         =  +0.05      130  |   -1.04 2625 |   +1.09  534 |   -4.31 1969 |  Colgate
1585  Deng Garang               =  +0.05      105  |   +0.83  847 |   -0.78 2447 |   +3.51 1247 |  Illinois St.
1586  Ryan Zan                  =  +0.05      344  |   -0.43 2078 |   +0.47 1080 |   -2.11 1751 |  New Hampshire
1587  Jaiun Simon               =  +0.05      113  |   -0.52 2177 |   +0.56  996 |   +7.11  929 |  Dayton
1588  Amir Taylor               =  +0.05      218  |   -0.20 1857 |   +0.25 1336 |   +3.29 1264 |  Kennesaw St.
1589  Brock Felder              =  +0.05      110  |   +1.32  501 |   -1.27 2813 |   -8.31 2325 |  Weber St.
1590  Adrame Diongue            =  +0.05      143  |   -1.05 2629 |   +1.09  537 |   -5.36 2067 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Luke Skaljac              =  +0.04      212  |   +0.60 1056 |   -0.56 2224 |   +2.09 1365 |  Miami (OH)
1592  Gavin Headings            =  +0.04      115  |   +0.27 1381 |   -0.23 1873 |   -4.82 2010 |  Cleveland St.
1593  Ernest Shelton            =  +0.04      250  |   +0.72  948 |   -0.68 2344 |  +10.96  641 |  Boston College
1594  Sasa Ciani                =  +0.04      133  |   -0.31 1956 |   +0.34 1215 |   -7.79 2286 |  Sacramento St.
1595  Tristan Thompson          =  +0.04      260  |   -1.39 2853 |   +1.43  343 |   -5.15 2050 |  Coastal Carolina
1596  Boden Williams            =  +0.04      282  |   +0.20 1462 |   -0.16 1804 |   -4.26 1961 |  Oral Roberts
1597  Jack Medalie              =  +0.03      118  |   -0.57 2231 |   +0.61  949 |   -7.41 2248 |  Stonehill
1598  Charles Johnston          =  +0.03      268  |   +0.94  753 |   -0.91 2567 |   +4.84 1117 |  Furman
1599  Chance Trujillo           =  +0.03      280  |   -1.06 2647 |   +1.09  538 |   +2.71 1314 |  Hawaii
1600  Jaeden Roberts            =  +0.03      212  |   +0.21 1446 |   -0.19 1820 |   -7.63 2270 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Cooper Noard              =  +0.03      298  |   +0.94  749 |   -0.92 2579 |   -2.34 1778 |  Samford
1602  DJ Sandi                  =  +0.02      134  |   -0.75 2392 |   +0.77  785 |   -1.49 1692 |  American
1603  Linus Holmstrom           =  +0.02      280  |   +0.17 1496 |   -0.14 1785 |   -4.96 2030 |  Youngstown St.
1604  TJ Crumble                =  +0.02      128  |   -0.86 2491 |   +0.89  684 |   +1.91 1391 |  North Texas
1605  Jaren Curtis              =  +0.02      107  |   +0.39 1281 |   -0.36 2017 |  -14.53 2779 |  Wagner
1606  Dalton Scantlebury        =  +0.02      130  |   +0.08 1585 |   -0.06 1684 |   +0.90 1459 |  Penn
1607  TJ Robinson               =  +0.02      226  |   +0.16 1505 |   -0.14 1771 |   -1.43 1687 |  Longwood
1608  Mantas Kocanas            =  +0.01      103  |   +0.14 1532 |   -0.12 1755 |   +5.03 1099 |  California
1609  Victory Onuetu            =  +0.01      107  |   -1.29 2792 |   +1.30  418 |   +3.12 1280 |  Wisconsin
1610  Gioacchino Panzini        =  +0.01      119  |   -0.47 2124 |   +0.49 1070 |   +3.04 1288 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Wyatt DeGraaf             =  +0.01      106  |   +0.13 1539 |   -0.11 1746 |   -0.44 1589 |  Brown
1612  Tyrin Jones               =  +0.01      357  |   +0.88  797 |   -0.86 2527 |   -1.22 1655 |  UNLV
1613  Alon Michaeli             =  +0.01      145  |   -0.51 2160 |   +0.52 1037 |   +5.71 1033 |  Saint Louis
1614  Zsombor Maronka           =  +0.01      119  |   +0.98  706 |   -0.98 2629 |  +11.01  637 |  St. John's (NY)
1615  Elhadji Diallo            =  +0.01      137  |   -1.45 2894 |   +1.46  321 |   -1.08 1643 |  UMass Lowell
1616  Arterio Morris            =  +0.01      177  |   -0.49 2132 |   +0.49 1062 |   -2.26 1766 |  Tennessee St.
1617  Brycen Blaine             =  +0.00      354  |   -0.99 2585 |   +0.99  608 |   +0.34 1531 |  East Carolina
1618  Nate Guerengomba          =  +0.00      147  |   +0.74  924 |   -0.74 2414 |   -6.50 2168 |  Quinnipiac
1619  Freddie Dilione V         =  -0.00      205  |   -1.88 3059 |   +1.87  151 |   +7.01  939 |  Georgia
1620  Quentin Heady             =  -0.00      132  |   +1.34  486 |   -1.34 2857 |   -9.88 2466 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Cameron Jackson           =  -0.00      179  |   +0.75  918 |   -0.75 2421 |   -3.81 1917 |  Radford
1622  Dimitri Clerc             =  -0.00       96  |   -0.25 1903 |   +0.25 1341 |   +0.39 1517 |  Massachusetts
1623  Jacob McFarland           =  -0.01      105  |   +0.15 1510 |   -0.16 1801 |   +1.96 1381 |  Pacific
1624  BJ Omot                   =  -0.01      176  |   -0.23 1886 |   +0.22 1374 |   -3.44 1875 |  CSUN
1625  Oliver Kullamäe           =  -0.01      183  |   +0.23 1427 |   -0.24 1885 |   +4.10 1191 |  San Jose St.
1626  Frank Oguche              =  -0.01      198  |   +0.69  977 |   -0.70 2373 |   +4.35 1167 |  Charlotte
1627  Aaron Clark               =  -0.01      290  |   +0.55 1101 |   -0.56 2225 |   -2.95 1823 |  Little Rock
1628  Justus McNair             =  -0.01      213  |   +0.04 1630 |   -0.05 1672 |   +2.14 1359 |  Valparaiso
1629  Jeremy Lorenz             =  -0.02      358  |   +0.83  841 |   -0.85 2507 |   +3.48 1250 |  St. Thomas (MN)
1630  Christian King            =  -0.02      197  |   +0.65 1017 |   -0.67 2331 |   -4.25 1958 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Chudi Dioramma            =  -0.02      160  |   +0.10 1563 |   -0.12 1752 |   +2.48 1332 |  CSU Bakersfield
1632  Bailey Nunn               =  -0.02      216  |   -0.12 1787 |   +0.10 1498 |   +0.26 1540 |  Cal St. Fullerton
1633  Javion Guy-King           =  -0.02      157  |   -0.58 2237 |   +0.56 1005 |   -2.30 1772 |  Ball St.
1634  Max Majerle               =  -0.02      144  |   +1.27  531 |   -1.29 2820 |   -9.78 2456 |  Northern Ariz.
1635  Tyler Nelson              =  -0.02      267  |   +1.36  478 |   -1.38 2881 |   +5.32 1075 |  UNCW
1636  Bowyn Beatty              =  -0.02      119  |   +0.41 1257 |   -0.43 2089 |   -3.74 1909 |  La Salle
1637  Shaun Wysocki             =  -0.02      387  |   +0.55 1092 |   -0.58 2242 |   -4.85 2015 |  Denver
1638  Diego Garavaglia          =  -0.03       92  |   +0.61 1044 |   -0.64 2308 |   +8.77  796 |  Rutgers
1639  Ryan Agarwal              =  -0.03      235  |   -0.38 2038 |   +0.35 1210 |   +2.05 1373 |  Loyola Chicago
1640  Jackson Cooper            =  -0.03      289  |   -0.42 2072 |   +0.39 1172 |   -3.18 1851 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Mason Ritter              =  -0.04      263  |   +0.39 1280 |   -0.42 2076 |   +3.96 1203 |  Columbia
1642  Josh Jones                =  -0.04      196  |   -0.68 2329 |   +0.65  920 |   -0.80 1618 |  North Dakota
1643  Jayden Dawson             =  -0.04      234  |   -0.26 1911 |   +0.22 1378 |   +3.07 1285 |  Loyola Chicago
1644  James Brown               =  -0.04      304  |   -0.09 1755 |   +0.05 1553 |   -1.31 1672 |  Howard
1645  Mitchell Taylor           =  -0.04      189  |   -0.80 2437 |   +0.75  811 |   -2.33 1774 |  South Carolina St.
1646  Mari Jordan               =  -0.04      212  |   -0.33 1975 |   +0.28 1302 |  -12.09 2628 |  Bethune-Cookman
1647  Uriah Tenette             =  -0.05      305  |   +0.25 1405 |   -0.30 1941 |   +6.04 1012 |  New Mexico
1648  Pharrel Payne             =  -0.05      331  |   +0.38 1287 |   -0.43 2081 |   +3.95 1206 |  Maryland
1649  Bradey Henige             =  -0.05      269  |   +0.94  754 |   -0.99 2637 |   +0.38 1521 |  Fresno St.
1650  Caden Bell                =  -0.05      237  |   +0.26 1394 |   -0.31 1955 |   -5.18 2053 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Assane Diop               =  -0.05      320  |   +1.04  660 |   -1.09 2710 |   +1.95 1383 |  Kansas City
1652  Jean Lafleur              =  -0.05      110  |   -0.41 2059 |   +0.36 1201 |  -18.26 2938 |  ULM
1653  Ndewedo Newbury           =  -0.05      189  |   -1.15 2702 |   +1.10  527 |   +4.80 1122 |  San Francisco
1654  Momo Nkugwa               =  -0.05      276  |   +0.85  821 |   -0.91 2565 |   -4.88 2019 |  Vermont
1655  Kade Sebastian            =  -0.05      146  |   +0.38 1289 |   -0.44 2092 |   -3.01 1834 |  American
1656  Taye Moore                =  -0.06      205  |   -0.70 2351 |   +0.64  923 |   -7.62 2267 |  Western Ill.
1657  Chuck Love III            =  -0.06      184  |   -0.04 1698 |   -0.02 1639 |   -6.48 2166 |  Austin Peay
1658  Christopher Parker        =  -0.06      159  |   -1.23 2751 |   +1.17  482 |   -4.53 1983 |  South Carolina St.
1659  Quentin Duncan            =  -0.06      169  |   -0.45 2105 |   +0.39 1160 |   -8.53 2340 |  NJIT
1660  Krisnan-Cole Ioane        =  -0.06      187  |   -0.29 1940 |   +0.23 1367 |  -15.63 2836 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Liam McChesney            =  -0.06      185  |   +0.35 1315 |   -0.41 2066 |   -4.97 2031 |  Manhattan
1662  Demetrius Lilley          =  -0.06      258  |   +0.03 1633 |   -0.10 1721 |   -1.18 1652 |  Binghamton
1663  Jake Holmes               =  -0.06      178  |   +0.56 1088 |   -0.62 2288 |   -6.03 2131 |  UC San Diego
1664  Eli Sancomb               =  -0.06      259  |   +0.66 1004 |   -0.72 2394 |   +0.38 1520 |  Liberty
1665  Jay Tyler                 =  -0.07      213  |   -0.02 1688 |   -0.05 1676 |   +0.97 1452 |  Louisiana Tech
1666  Camden Heide              =  -0.07      271  |   +0.41 1261 |   -0.48 2144 |   +6.25  993 |  South Carolina
1667  Victor Payne              =  -0.07      181  |   +0.44 1225 |   -0.51 2179 |   -4.90 2022 |  Central Conn. St.
1668  Jasraj Gill               =  -0.07      281  |   +0.20 1457 |   -0.27 1914 |   -2.34 1777 |  Lafayette
1669  Tyler Behrend             =  -0.07      163  |   +0.14 1531 |   -0.21 1855 |   +6.51  969 |  Grand Canyon
1670  Malik Messina-Moore       =  -0.07      271  |   +0.84  829 |   -0.92 2578 |   +1.99 1376 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Cam'Ron Fletcher          =  -0.08      222  |   -0.64 2299 |   +0.56 1000 |  +13.16  490 |  High Point
1672  Kendrick De Luna          =  -0.09      165  |   -0.59 2249 |   +0.50 1049 |   -0.70 1613 |  Cal St. Fullerton
1673  Nikola Janicic            =  -0.09      173  |   -0.79 2425 |   +0.70  870 |   +2.32 1346 |  UT Martin
1674  Will Lovings-Watts        =  -0.09      290  |   +0.84  832 |   -0.93 2591 |   -9.87 2464 |  Chicago St.
1675  Timotej Malovec           =  -0.09      207  |   +0.81  865 |   -0.90 2560 |   -4.84 2013 |  Kansas St.
1676  Cam Thrower               =  -0.09      154  |   +0.06 1604 |   -0.16 1795 |   -5.02 2037 |  Elon
1677  Kevin Paul Jr.            =  -0.09      154  |   +0.48 1178 |   -0.57 2239 |   -4.29 1964 |  Alabama A&M
1678  Danny Carbuccia           =  -0.09      287  |   -1.15 2705 |   +1.05  565 |   +0.07 1549 |  Massachusetts
1679  Jack Payne                =  -0.09      313  |   -0.20 1853 |   +0.10 1497 |   -6.31 2153 |  Long Beach St.
1680  Rickey Ballard            =  -0.10      311  |   +0.32 1342 |   -0.42 2067 |   -5.69 2097 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Zack Parks                =  -0.10      244  |   -0.06 1718 |   -0.04 1657 |   -1.70 1714 |  North Dakota
1682  Akir Souare               =  -0.10      143  |   -0.30 1955 |   +0.21 1393 |   +7.90  859 |  Pittsburgh
1683  Amaree Abram              =  -0.10      311  |   -1.07 2650 |   +0.97  618 |   -3.22 1857 |  Drexel
1684  Alier Maluk               =  -0.10      200  |   +0.94  755 |   -1.04 2678 |   +4.94 1114 |  McNeese
1685  Filip Borovicanin         =  -0.10      316  |   -0.07 1730 |   -0.03 1650 |   +8.56  812 |  Xavier
1686  Bryson Wilson             =  -0.10      124  |   -0.50 2156 |   +0.40 1144 |   -5.82 2115 |  Saint Peter's
1687  Oskar Stumer              =  -0.10      310  |   +0.32 1340 |   -0.42 2078 |   -5.06 2039 |  Denver
1688  Carter Evanson            =  -0.10      276  |   -0.08 1744 |   -0.03 1647 |   -1.62 1705 |  North Dakota
1689  Isaiah Abraham            =  -0.10      262  |   +0.09 1571 |   -0.20 1842 |   -1.29 1669 |  Kansas St.
1690  Mert Kocagozoglu          =  -0.10      127  |   +0.75  917 |   -0.85 2514 |   -7.78 2285 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Trashaun Combs-Pierce     =  -0.10       96  |   -0.59 2253 |   +0.49 1064 |   -4.98 2032 |  Louisiana Tech
1692  Owen Mackay               =  -0.11      286  |   -0.03 1694 |   -0.08 1697 |   -6.28 2149 |  Utah Tech
1693  Kordrick Turner           =  -0.12      208  |   -0.58 2242 |   +0.47 1087 |   -7.28 2230 |  Northwestern St.
1694  Christian Nitu            =  -0.12      171  |   -0.28 1932 |   +0.16 1430 |   +3.98 1201 |  McNeese
1695  Jacobe Whitted            =  -0.12      157  |   +0.22 1437 |   -0.34 1987 |   -7.76 2283 |  North Ala.
1696  Jase Butler               =  -0.12      381  |   +1.21  574 |   -1.33 2846 |   +0.57 1490 |  Colorado St.
1697  Carlos Varela             =  -0.12      247  |   -1.13 2693 |   +1.01  591 |   -7.13 2217 |  UMBC
1698  Trent Middleton Jr.       =  -0.12      139  |   -0.46 2116 |   +0.34 1218 |   -4.87 2018 |  Louisiana
1699  Aliou Maiga               =  -0.12      103  |   +0.18 1483 |   -0.30 1949 |   +5.01 1101 |  Arkansas St.
1700  Ryan Kalambay             =  -0.12      124  |   -1.12 2684 |   +0.99  607 |   +2.25 1355 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Mohamed Sankhe            =  -0.12      139  |   -0.81 2450 |   +0.68  884 |   -3.18 1850 |  Washington St.
1702  Keyon Kensie Jr.          =  -0.13      111  |   -0.17 1833 |   +0.04 1566 |   +3.33 1262 |  Nevada
1703  Anthony Smith lll         =  -0.13      310  |   +2.21  157 |   -2.34 3151 |   -8.21 2320 |  Winthrop
1704  Kareem Stagg              =  -0.13      218  |   +1.51  398 |   -1.64 2999 |   +4.24 1179 |  Georgia
1705  Makuei Riek               =  -0.13      289  |   -0.63 2288 |   +0.49 1058 |   +0.88 1462 |  Evansville
1706  Anthony Ruffolo           =  -0.13      340  |   +0.02 1650 |   -0.16 1798 |   -0.67 1612 |  Charleston So.
1707  Jed Miller                =  -0.14      226  |   +0.23 1422 |   -0.37 2022 |   -4.30 1966 |  Montana St.
1708  Rashund Washington Jr     =  -0.14      281  |   -0.13 1796 |   -0.00 1617 |   +4.68 1134 |  UIC
1709  RJ Greer                  =  -0.14      140  |   +0.74  931 |   -0.87 2534 |   -3.72 1907 |  UNC Greensboro
1710  Heri Bukinga              =  -0.14       92  |   -0.93 2542 |   +0.79  771 |  -10.92 2551 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Malik Abdullahi           =  -0.14      215  |   -0.38 2042 |   +0.24 1349 |   -0.61 1609 |  Princeton
1712  Ylan Esso Essis           =  -0.14      248  |   -0.31 1957 |   +0.17 1429 |   +2.08 1368 |  UC Davis
1713  KK Robinson               =  -0.14      132  |   -0.24 1892 |   +0.09 1507 |   -7.29 2234 |  New Mexico St.
1714  Kota Suttle Jr.           =  -0.15      118  |   -0.13 1797 |   -0.01 1629 |   -2.30 1771 |  UNLV
1715  Dwayne Pierce             =  -0.15      295  |   +0.19 1476 |   -0.34 1981 |   -4.61 1996 |  Grambling
1716  Jalen Lyn                 =  -0.15      220  |   +0.87  799 |   -1.02 2666 |   -3.21 1856 |  Little Rock
1717  Sash Gavalyugov           =  -0.15      228  |   +0.49 1163 |   -0.64 2309 |   +4.28 1176 |  Santa Clara
1718  Andrew Ball               =  -0.15      164  |   +0.41 1259 |   -0.56 2226 |   +1.80 1400 |  Richmond
1719  Jack Browder              =  -0.16      152  |   +0.66 1001 |   -0.82 2483 |   -3.06 1837 |  Campbell
1720  Anquan Boldin Jr.         =  -0.16      207  |   +0.22 1440 |   -0.38 2039 |   -8.71 2356 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Brenden Moss              =  -0.16      131  |   -0.40 2055 |   +0.24 1361 |   -1.59 1700 |  Kent St.
1722  Collin O'Connor           =  -0.16      123  |   -0.02 1690 |   -0.14 1778 |   +1.70 1406 |  Stony Brook
1723  Tyler Lundblade           =  -0.16      207  |   -0.76 2401 |   +0.59  961 |   +5.00 1103 |  Tennessee
1724  Perry Smith Jr.           =  -0.17       98  |   -0.14 1805 |   -0.02 1644 |   -2.89 1820 |  Delaware St.
1725  Mathis Courbon            =  -0.17      115  |   -0.49 2138 |   +0.32 1242 |  +10.78  652 |  Murray St.
1726  Jackson Paveletzke        =  -0.17      269  |   +0.36 1301 |   -0.53 2196 |   +2.68 1317 |  Ohio
1727  Bol Dengdit               =  -0.17      230  |   -0.61 2263 |   +0.44 1113 |   +2.78 1306 |  Hawaii
1728  Junjie Wang               =  -0.17      284  |   -1.04 2626 |   +0.87  698 |   -1.35 1677 |  Massachusetts
1729  Jeremiah Jenkins          =  -0.17      342  |   -0.13 1792 |   -0.04 1658 |   -1.68 1711 |  Brown
1730  Angelo Brizzi             =  -0.17      115  |   +0.15 1511 |   -0.32 1963 |   +2.89 1297 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Drew Steffe               =  -0.18      262  |   -0.26 1915 |   +0.09 1516 |   -4.01 1932 |  Buffalo
1732  KC Ibekwe                 =  -0.18      172  |   -0.86 2489 |   +0.68  887 |   -2.57 1797 |  Portland St.
1733  Osmar Garcia-Araujo       =  -0.18      115  |   -0.30 1948 |   +0.11 1488 |   -3.38 1870 |  Liberty
1734  Jaylen Washington         =  -0.18      274  |   -0.75 2389 |   +0.57  993 |   +3.66 1232 |  Western Mich.
1735  Stephen Williams          =  -0.18      251  |   +0.85  826 |   -1.03 2675 |   +1.16 1441 |  South Alabama
1736  Nehemiah Lawrence         =  -0.19      106  |   -0.91 2525 |   +0.72  850 |  -12.78 2681 |  Hampton
1737  Jaden Johnson             =  -0.19      256  |   +1.32  505 |   -1.50 2948 |   -2.56 1796 |  La Salle
1738  Myles Walker              =  -0.19      109  |   -0.44 2097 |   +0.25 1330 |   +1.85 1397 |  Nevada
1739  Phat Phat Brooks          =  -0.19      321  |   +0.53 1127 |   -0.71 2383 |   -7.04 2209 |  Central Mich.
1740  Kenyata Carbon            =  -0.19      162  |   +0.45 1210 |   -0.64 2307 |   -2.23 1764 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Rashaad Williams          =  -0.19      221  |   +0.20 1464 |   -0.38 2043 |   -0.53 1604 |  Ga. Southern
1742  Jack Karasinski           =  -0.19      230  |   +0.36 1304 |   -0.55 2214 |   -4.03 1935 |  Northwestern
1743  Leroy Kelly IV            =  -0.19      273  |   -1.29 2799 |   +1.10  525 |   -2.80 1811 |  Tarleton St.
1744  CJ Jones                  =  -0.19      335  |   -1.37 2840 |   +1.18  469 |   +1.66 1409 |  Pacific
1745  Antoine Hurns             =  -0.20      140  |   -0.34 1994 |   +0.15 1448 |   +3.15 1275 |  N.C. A&T
1746  Jaylen Colon              =  -0.20      326  |   +0.30 1363 |   -0.50 2161 |   -0.47 1596 |  App State
1747  Anthony Robinson          =  -0.20      241  |   +1.05  653 |   -1.25 2797 |   +3.07 1283 |  Pepperdine
1748  Youssouf Traore           =  -0.20      167  |   +0.95  739 |   -1.15 2751 |   +4.78 1123 |  UTEP
1749  Josh Ahayere              =  -0.20      277  |   +0.73  937 |   -0.93 2595 |   -4.57 1991 |  Colgate
1750  Sheridan Sharp            =  -0.20      272  |   -0.89 2511 |   +0.69  878 |  -10.15 2481 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Colt Langdon              =  -0.20      106  |   +0.08 1586 |   -0.28 1927 |   +1.89 1393 |  Marshall
1752  Julian Adigun             =  -0.21       92  |   -0.18 1845 |   -0.02 1645 |  -10.47 2505 |  Harvard
1753  Victor Yimga Moukouri     =  -0.21      138  |   +0.15 1515 |   -0.36 2007 |   -4.58 1992 |  Abilene Christian
1754  Trevor Manhertz           =  -0.21      129  |   +0.63 1033 |   -0.83 2496 |  +11.52  596 |  Indiana
1755  Colton Watson             =  -0.21       91  |   -0.32 1971 |   +0.12 1486 |   -3.51 1883 |  Lehigh
1756  Declan Wucherpfennig      =  -0.21      288  |   -1.48 2904 |   +1.27  430 |   +3.44 1255 |  Fairfield
1757  Josh Harris               =  -0.21      276  |   +0.71  958 |   -0.92 2577 |   +1.11 1444 |  Fla. Atlantic
1758  Kylan Howze               =  -0.21      201  |   -0.64 2305 |   +0.44 1116 |   +3.65 1233 |  Old Dominion
1759  Stevie Elam               =  -0.21      215  |   +0.37 1298 |   -0.58 2240 |   +1.46 1418 |  Miami (OH)
1760  Leo Ricketts              =  -0.21      246  |   -0.12 1778 |   -0.09 1718 |   -9.27 2404 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Eli Wilborn               =  -0.21      182  |   -1.62 2981 |   +1.41  360 |   -4.64 1999 |  Merrimack
1762  Ja'Corey Lipkins          =  -0.21      225  |   -0.13 1791 |   -0.08 1706 |   -5.41 2070 |  UNC Asheville
1763  Jarred Hall               =  -0.22      140  |   +0.78  893 |   -0.99 2644 |   -2.76 1808 |  Middle Tenn.
1764  Noah Williams             =  -0.22      159  |   -1.33 2827 |   +1.12  509 |   -4.55 1990 |  Bradley
1765  Cameron Ward              =  -0.22      207  |   +0.30 1358 |   -0.52 2189 |   +8.68  804 |  Michigan St.
1766  Tey Barbour               =  -0.22      265  |   +0.16 1502 |   -0.38 2035 |   -7.75 2280 |  Harvard
1767  Malik Ferguson            =  -0.22      169  |   -0.54 2203 |   +0.32 1233 |  -19.80 2987 |  Southern U.
1768  Justin Moore              =  -0.22      321  |   -0.28 1936 |   +0.06 1542 |   -6.77 2184 |  Hofstra
1769  Kelvin Amoako             =  -0.23      246  |   -0.14 1808 |   -0.08 1709 |   -5.73 2102 |  Youngstown St.
1770  MJ Thomas                 =  -0.23      153  |   +0.02 1655 |   -0.24 1889 |   -2.23 1763 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Daniel Rouzan             =  -0.23      137  |   +0.69  975 |   -0.92 2583 |  -14.13 2760 |  Bethune-Cookman
1772  Chase Cormier             =  -0.23      221  |   -0.62 2278 |   +0.39 1159 |   -5.98 2129 |  The Citadel
1773  Luka Skoric               =  -0.23      142  |   -0.96 2558 |   +0.72  847 |   +6.50  970 |  San Diego St.
1774  Joe Sayler                =  -0.23      300  |   +0.68  985 |   -0.91 2569 |   +3.52 1245 |  South Dakota St.
1775  Carmelo Adkins            =  -0.24      301  |   -0.15 1814 |   -0.08 1711 |   +1.86 1395 |  Rice
1776  Erwann Bussing            =  -0.24      157  |   -0.63 2285 |   +0.39 1167 |   -5.36 2066 |  UAlbany
1777  Ryan Lafferty             =  -0.24      153  |   -0.47 2125 |   +0.23 1364 |   -3.55 1888 |  Idaho
1778  Noah Otshudi              =  -0.24      340  |   -0.75 2388 |   +0.50 1048 |   +2.47 1334 |  Marshall
1779  Gavin Lowe                =  -0.24      328  |   +0.25 1403 |   -0.50 2165 |  -11.56 2596 |  Weber St.
1780  AJ Abrams                 =  -0.24      221  |   -0.49 2143 |   +0.25 1334 |  -22.27 3061 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Quintero Barnett          =  -0.24      315  |   -0.79 2427 |   +0.54 1013 |   -3.50 1882 |  Middle Tenn.
1782  Elijah Garner             =  -0.25      200  |   +0.45 1216 |   -0.69 2367 |   -9.36 2414 |  Idaho St.
1783  Matt Bewley               =  -0.25      104  |   -0.54 2200 |   +0.30 1281 |  -10.79 2535 |  LIU
1784  Louis Hutchinson          =  -0.25      139  |   -0.46 2111 |   +0.21 1394 |  -13.51 2722 |  West Ga.
1785  Chance Puryear            =  -0.25      233  |   +0.21 1451 |   -0.46 2119 |   -4.11 1940 |  Indiana St.
1786  Owen Kelly                =  -0.25      290  |   -0.33 1982 |   +0.08 1520 |   -2.63 1801 |  Lafayette
1787  Caleb Jones               =  -0.25      355  |   +1.96  237 |   -2.21 3130 |   -7.54 2259 |  Queens (NC)
1788  Josh Ward                 =  -0.25      308  |   +0.35 1320 |   -0.60 2269 |   -1.48 1690 |  Cal St. Fullerton
1789  Markus Maxwell-Grimes     =  -0.26      117  |   +0.41 1262 |   -0.66 2328 |  -10.67 2524 |  Mercyhurst
1790  Amir Lindsey              =  -0.26      284  |   -0.17 1837 |   -0.08 1707 |   +4.91 1115 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Filip Brankovic           =  -0.26      125  |   -0.95 2553 |   +0.69  872 |   +9.91  713 |  High Point
1792  Brandon Ivery             =  -0.26       95  |   -0.85 2476 |   +0.59  969 |   -0.35 1581 |  N.C. A&T
1793  Ogbe Uagboe               =  -0.26      151  |   -0.30 1950 |   +0.04 1574 |   -5.23 2058 |  Cleveland St.
1794  Hayden Johns              =  -0.26      190  |   -0.51 2172 |   +0.25 1335 |   -5.85 2117 |  Vermont
1795  Mayar Wol                 =  -0.26      111  |   -0.95 2555 |   +0.69  877 |   +7.42  902 |  Seton Hall
1796  Joshua Skinner            =  -0.26      174  |   -1.42 2876 |   +1.16  487 |   -9.65 2439 |  LIU
1797  Josiah Johnson            =  -0.27      192  |   -0.73 2371 |   +0.47 1088 |   +1.24 1436 |  UC Irvine
1798  Tayeshaun Smith           =  -0.27      143  |   -0.51 2169 |   +0.24 1352 |   -8.88 2372 |  Western Caro.
1799  Larry Johnson             =  -0.27      267  |   +0.79  881 |   -1.06 2694 |   +3.99 1199 |  McNeese
1800  Colin Hardrick            =  -0.27      189  |   +0.58 1074 |   -0.85 2515 |   -0.39 1584 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Izaiah Day                =  -0.27      128  |   +1.23  554 |   -1.50 2950 |   -7.62 2266 |  Morehead St.
1802  Pape N'Diaye              =  -0.28      122  |   -1.02 2610 |   +0.74  837 |   -4.61 1994 |  Kansas St.
1803  Patrick Tivnan Jr.        =  -0.28      136  |   +0.17 1494 |   -0.45 2105 |   +0.64 1482 |  Dartmouth
1804  Tan Yildizoglu            =  -0.28      278  |   -0.50 2158 |   +0.22 1371 |   +4.19 1182 |  Siena
1805  Felipe Patino             =  -0.28      195  |   -0.87 2499 |   +0.59  962 |   -8.19 2318 |  Stonehill
1806  TJ Coulter                =  -0.28      145  |   +0.20 1459 |   -0.48 2151 |   +5.58 1048 |  Nevada
1807  Kyrone Alexander          =  -0.28      376  |   -0.27 1922 |   -0.01 1625 |   +1.10 1446 |  Boston U.
1808  Greg Jones                =  -0.28      239  |   +0.39 1279 |   -0.67 2336 |   -2.75 1807 |  American
1809  Jaylen Hunter-Coleman     =  -0.28       97  |   -0.21 1863 |   -0.08 1702 |   +0.49 1505 |  San Francisco
1810  Lionel Larvadain          =  -0.29      120  |   -0.98 2574 |   +0.69  876 |  -20.06 2999 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Luka Toews                =  -0.29      204  |   -0.74 2379 |   +0.45 1100 |   +4.45 1154 |  Furman
1812  Mikhail Pocknett          =  -0.29      237  |   +0.26 1392 |   -0.55 2216 |  -13.07 2703 |  Gardner-Webb
1813  Almar Atlason             =  -0.29      221  |   +0.58 1073 |   -0.87 2529 |   +1.77 1401 |  Miami (OH)
1814  Jaiden Martin             =  -0.29      195  |   +0.49 1167 |   -0.78 2446 |   +0.45 1512 |  Eastern Mich.
1815  Quante Berry              =  -0.29      279  |   +0.54 1109 |   -0.84 2499 |   +4.77 1126 |  Lamar University
1816  Julius Halaifonua         =  -0.30      237  |   +0.28 1373 |   -0.58 2244 |   +8.27  831 |  Oklahoma St.
1817  Trevor Polite             =  -0.30      147  |   +1.55  377 |   -1.85 3065 |   -2.20 1759 |  NIU
1818  Ruey Ruey                 =  -0.30      251  |   -0.35 1998 |   +0.05 1555 |   -2.52 1794 |  Niagara
1819  Musa Sagnia               =  -0.30      123  |   -0.52 2181 |   +0.22 1377 |   +6.53  966 |  Virginia Tech
1820  JaVaughn Hannah           =  -0.30      302  |   +0.61 1050 |   -0.91 2566 |   +4.18 1185 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Nathan Kirk               =  -0.30      183  |   +0.52 1131 |   -0.83 2487 |   -0.43 1588 |  Iona
1822  Mikhail Dulkay            =  -0.30      158  |   -0.94 2548 |   +0.64  926 |   -8.00 2301 |  Louisiana
1823  Tiernan Stynes            =  -0.30      245  |   +1.02  671 |   -1.33 2845 |   -0.91 1629 |  Cal St. Fullerton
1824  Luke Susko                =  -0.30      189  |   +0.24 1416 |   -0.54 2208 |   +3.20 1269 |  Southern Ill.
1825  Myles Blackley            =  -0.30      236  |   -0.67 2321 |   +0.37 1192 |   -4.61 1995 |  New Hampshire
1826  Rodrigo Farias            =  -0.31      127  |   -0.37 2024 |   +0.06 1541 |   -6.93 2202 |  West Florida
1827  Terron Garrett            =  -0.31      226  |   +0.38 1285 |   -0.69 2360 |   +2.73 1309 |  Valparaiso
1828  Ricky Liburd              =  -0.31      224  |   -0.11 1775 |   -0.19 1837 |   +2.96 1293 |  Michigan
1829  Drew Fuquay               =  -0.31      150  |   -1.11 2679 |   +0.80  757 |   -7.60 2265 |  Coastal Carolina
1830  Mathieu Grujicic          =  -0.31      282  |   -0.42 2066 |   +0.10 1495 |   -5.71 2099 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Justin Houser             =  -0.31      191  |   -0.58 2234 |   +0.26 1322 |   -3.89 1924 |  FGCU
1832  David Thomas              =  -0.32      340  |   +0.60 1063 |   -0.91 2570 |   +2.13 1361 |  Georgia St.
1833  Easton Reagan             =  -0.32      209  |   -1.26 2775 |   +0.94  648 |   -3.25 1859 |  UC Riverside
1834  Joe Hurlburt              =  -0.32      247  |   +0.56 1087 |   -0.88 2543 |   -5.75 2106 |  The Citadel
1835  KJ Martin Jr.             =  -0.32      217  |   +0.51 1139 |   -0.84 2500 |   +3.63 1235 |  San Jose St.
1836  Ryan Sabol                =  -0.33       89  |   -0.12 1780 |   -0.21 1856 |   +8.51  815 |  Providence
1837  Chancellor Perkins        =  -0.33      102  |   -0.28 1923 |   -0.05 1674 |   -7.46 2251 |  Grambling
1838  Sammie Yeanay             =  -0.33      223  |   -0.55 2208 |   +0.22 1376 |   +6.20  998 |  California
1839  Alexander Leeth           =  -0.33      140  |   -0.88 2504 |   +0.55 1007 |   -1.38 1682 |  Rice
1840  Tony Duckett              =  -0.33      234  |   -0.05 1708 |   -0.28 1924 |   -4.13 1942 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Angelo Ciaravino          =  -0.33      314  |   -0.18 1849 |   -0.14 1784 |   -2.81 1814 |  Northwestern
1842  Simeon Wilcher            =  -0.33      177  |   -0.40 2057 |   +0.07 1531 |   +6.35  983 |  Seton Hall
1843  Mason Fuentes             =  -0.34       94  |   -0.58 2233 |   +0.24 1358 |  -19.71 2985 |  Stetson
1844  Jacoby Hill               =  -0.34      248  |   -0.75 2396 |   +0.41 1132 |   +3.72 1227 |  Kennesaw St.
1845  Emanuel Richards          =  -0.34      238  |   -0.46 2110 |   +0.12 1485 |   +1.18 1440 |  Eastern Mich.
1846  Tate McCubbin             =  -0.34      178  |   +1.36  474 |   -1.70 3023 |   -6.07 2133 |  UNI
1847  Zaxton King               =  -0.34      141  |   -1.61 2977 |   +1.27  429 |   +1.70 1407 |  Illinois St.
1848  BB.WASHINGTON             =  -0.34      148  |   +0.16 1501 |   -0.51 2175 |   -1.14 1647 |  FGCU
1849  Dayan Nessah              =  -0.34      221  |   -0.35 2001 |   +0.00 1611 |   +2.81 1305 |  Loyola Chicago
1850  Jared Taylor              =  -0.34      161  |   -1.44 2881 |   +1.09  536 |  -10.26 2491 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Trent Sisley              =  -0.34      100  |   +0.30 1360 |   -0.65 2314 |  +11.21  623 |  Indiana
1852  Jake Davis                =  -0.35      154  |   -1.30 2808 |   +0.95  636 |   -8.79 2363 |  Cal Poly
1853  Amar Hot                  =  -0.35      102  |   +0.45 1217 |   -0.80 2462 |  -11.47 2592 |  East Texas A&M
1854  Erik Taylor               =  -0.35      224  |   +0.10 1560 |   -0.45 2112 |   -5.91 2121 |  Presbyterian
1855  Jackson Crawford          =  -0.35      278  |   +0.00 1665 |   -0.35 2004 |   -1.95 1733 |  Charleston So.
1856  Brandon Hall              =  -0.36       99  |   +0.20 1458 |   -0.56 2221 |   +2.54 1327 |  Duquesne
1857  Luca Ace-Nasteski         =  -0.36      142  |   -1.12 2691 |   +0.77  794 |   -8.80 2365 |  Harvard
1858  Krystian Lewis            =  -0.36      385  |   +0.27 1389 |   -0.63 2293 |   +0.45 1511 |  Tulane
1859  Ousseynou Sambe           =  -0.36      143  |   -0.68 2331 |   +0.32 1244 |   -1.27 1664 |  UT Martin
1860  Osiris Grady              =  -0.37      204  |   -0.96 2556 |   +0.59  966 |   -9.42 2422 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Juan Cranford, Jr.        =  -0.37      152  |   +0.30 1364 |   -0.66 2329 |   -1.24 1658 |  Bowling Green
1862  Preston Vandermyde        =  -0.37      145  |   +0.19 1468 |   -0.56 2227 |  -10.76 2531 |  Utah Tech
1863  Noah Treadwell            =  -0.37      218  |   -0.73 2370 |   +0.36 1196 |   -5.14 2049 |  South Carolina St.
1864  Zach Howell               =  -0.37      255  |   +0.68  980 |   -1.05 2687 |   +1.49 1416 |  Bowling Green
1865  Michelangelo Oberti       =  -0.37      266  |   +1.00  690 |   -1.37 2869 |   +0.03 1552 |  Boston U.
1866  Terrell Wright            =  -0.37      172  |   -0.59 2246 |   +0.22 1382 |   -6.30 2151 |  UTRGV
1867  Binael Basil              =  -0.37      147  |   -0.97 2567 |   +0.59  960 |   -8.68 2354 |  A&M-Corpus Christi
1868  Shareef Jackson           =  -0.38      254  |   -0.60 2254 |   +0.22 1380 |   -3.08 1841 |  Lafayette
1869  Troy Henderson            =  -0.38      111  |   +0.08 1581 |   -0.46 2129 |   +2.49 1331 |  Tennessee
1870  Quincy Wadley             =  -0.38      107  |   +0.83  844 |   -1.21 2774 |   +3.51 1246 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Noah Pagotto              =  -0.38      351  |   -0.50 2155 |   +0.12 1478 |   -4.66 2000 |  Northern Ky.
1872  Amire Robinson            =  -0.38       93  |   -0.03 1691 |   -0.36 2008 |   -7.20 2223 |  Oral Roberts
1873  Alex Dupre                =  -0.38       95  |   +0.01 1658 |   -0.40 2055 |   +0.80 1470 |  Utah Tech
1874  Adante’ Holiman           =  -0.38      244  |   +1.03  666 |   -1.42 2905 |   +2.90 1296 |  Old Dominion
1875  Ose Okojie                =  -0.39      105  |   -0.69 2339 |   +0.30 1265 |   -3.09 1843 |  Howard
1876  Mason Blazer              =  -0.39      180  |   +0.41 1255 |   -0.79 2461 |   -1.21 1654 |  FIU
1877  Keyshawn Mitchell         =  -0.39      311  |   -0.37 2031 |   -0.02 1633 |   -2.06 1744 |  Iona
1878  Truman Claytor IV         =  -0.39      415  |   -1.29 2800 |   +0.90  674 |   -2.07 1746 |  Ga. Southern
1879  Amari McCottry            =  -0.39      308  |   -1.16 2711 |   +0.77  790 |   +5.04 1098 |  Saint Louis
1880  Jackson Holcombe          =  -0.39      284  |   -0.51 2171 |   +0.12 1475 |   +0.44 1515 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Andrew Urosevic           =  -0.39       91  |   -0.36 2021 |   -0.03 1646 |   -4.92 2026 |  Lehigh
1882  Carl Daughtery Jr.        =  -0.39      222  |   -0.29 1939 |   -0.10 1729 |   -0.65 1611 |  Kansas City
1883  Jovan Jester Jr.          =  -0.39      220  |   -0.21 1867 |   -0.18 1815 |   +0.50 1502 |  UC Irvine
1884  Michael Eley              =  -0.40      221  |   -1.01 2600 |   +0.61  942 |  -18.14 2933 |  Prairie View
1885  Samuel Mbingazo           =  -0.40      124  |   +0.00 1663 |   -0.40 2057 |  -12.89 2690 |  Jacksonville
1886  Curtis Stinson Jr.        =  -0.40      236  |   -1.30 2809 |   +0.91  671 |   -7.83 2287 |  Cleveland St.
1887  Cameron Williams          =  -0.40      141  |   +0.51 1144 |   -0.90 2562 |   -2.99 1827 |  Kent St.
1888  Peyton Smith              =  -0.40      234  |   -0.64 2300 |   +0.24 1348 |   -0.17 1571 |  Fairfield
1889  CJ Happy                  =  -0.40      122  |   -0.61 2270 |   +0.22 1381 |   -1.70 1713 |  Princeton
1890  Robbie Long III           =  -0.40      159  |   -0.54 2195 |   +0.14 1461 |   -7.53 2257 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Lucas Lueth               =  -0.40      306  |   +0.25 1404 |   -0.65 2318 |   -0.45 1591 |  Penn
1892  Tylon Chatman             =  -0.40      210  |   -1.07 2655 |   +0.67  895 |   -4.74 2008 |  UNC Asheville
1893  Dezdrick Lindsay          =  -0.40      156  |   +0.20 1461 |   -0.60 2267 |   -5.54 2076 |  Kansas St.
1894  Turk Brown                =  -0.40      248  |   +0.93  764 |   -1.33 2851 |   -3.00 1831 |  FGCU
1895  Gus Yalden                =  -0.40      128  |   +0.13 1537 |   -0.53 2201 |   -2.20 1757 |  Vermont
1896  Ty Robinson               =  -0.40      250  |   -0.20 1855 |   -0.20 1849 |   -6.27 2148 |  Central Ark.
1897  Landon Williams           =  -0.41      196  |   +0.47 1187 |   -0.88 2542 |   -4.33 1970 |  Dartmouth
1898  Darius Washington III     =  -0.41      247  |   -0.79 2433 |   +0.39 1173 |   -6.00 2130 |  Coastal Carolina
1899  Tim Hall Jr.              =  -0.41      114  |   -0.98 2576 |   +0.57  984 |   -9.42 2421 |  West Florida
1900  Parker Seithel            =  -0.41      117  |   -0.44 2088 |   +0.03 1581 |   -7.54 2258 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Deshaun Jackson Jr.       =  -0.41      260  |   -0.97 2570 |   +0.56 1001 |   -4.31 1968 |  South Carolina St.
1902  Eli Pippins               =  -0.41      279  |   -0.64 2301 |   +0.23 1369 |  -21.93 3053 |  Mississippi Val.
1903  Jaden Alexander           =  -0.41      295  |   +0.20 1460 |   -0.61 2284 |   +1.06 1449 |  CSU Bakersfield
1904  Jake West                 =  -0.41      372  |   +0.64 1025 |   -1.05 2683 |   -3.66 1901 |  Northwestern
1905  Alex Harper               =  -0.42      158  |   +0.14 1523 |   -0.56 2220 |   -2.85 1816 |  Charleston So.
1906  Trey Lewis                =  -0.42      236  |   +0.41 1247 |   -0.83 2492 |   -7.75 2282 |  Ball St.
1907  Elliot Tulip              =  -0.42      108  |   +0.00 1667 |   -0.42 2072 |   -3.07 1839 |  Southern Miss.
1908  Cheick Sylla              =  -0.42      108  |   -0.32 1973 |   -0.10 1720 |   -3.34 1868 |  Massachusetts
1909  Cade Kelderman            =  -0.42      390  |   +0.37 1295 |   -0.79 2457 |   -3.05 1836 |  South Dakota
1910  Aiden Derkack             =  -0.42      346  |   -0.55 2206 |   +0.13 1474 |   +3.07 1284 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Ahmad Henderson II        =  -0.42      201  |   -1.16 2712 |   +0.74  835 |   +3.58 1238 |  UIC
1912  Max Alexander             =  -0.42      242  |   +1.02  681 |   -1.44 2912 |   +0.79 1471 |  Houston Christian
1913  Grant Best                =  -0.42      315  |   -0.55 2211 |   +0.13 1472 |   -2.59 1799 |  Air Force
1914  Jackson Kiss              =  -0.42      187  |   -0.93 2538 |   +0.50 1051 |   -2.32 1773 |  UNLV
1915  Jaden Jackson             =  -0.43      388  |   +0.58 1072 |   -1.01 2651 |   +1.65 1410 |  Georgia St.
1916  Jordan Stiemke            =  -0.43      342  |   +0.12 1545 |   -0.55 2212 |   -4.66 2001 |  Jacksonville St.
1917  Lenni Kunzewitsch         =  -0.43      183  |   +1.40  449 |   -1.83 3062 |   +0.82 1468 |  South Alabama
1918  Felipe Minzer             =  -0.43      283  |   -1.28 2790 |   +0.85  714 |   -7.23 2226 |  Austin Peay
1919  Jah Hatchett              =  -0.43      302  |   -0.58 2235 |   +0.14 1449 |   +0.14 1546 |  Fairfield
1920  Amari Jedkins             =  -0.43      105  |   -0.50 2147 |   +0.06 1536 |  -10.67 2526 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Mikey Williams            =  -0.43      138  |   -1.78 3023 |   +1.34  397 |   -8.89 2375 |  Sacramento St.
1922  Quinn Gibson              =  -0.43      207  |   +0.83  839 |   -1.27 2809 |   +0.35 1530 |  Cornell
1923  Keshawn Fisher            =  -0.44      364  |   +1.89  258 |   -2.33 3147 |   -9.96 2471 |  Winthrop
1924  Ethan Kizer               =  -0.44      105  |   -0.09 1757 |   -0.35 1992 |   -2.42 1786 |  South Dakota
1925  Leif Moeller              =  -0.44      225  |   -0.37 2022 |   -0.08 1700 |   +3.21 1268 |  UTEP
1926  Cbo Newton                =  -0.45      104  |   -0.36 2012 |   -0.09 1713 |   -7.25 2228 |  Tennessee Tech
1927  AJ Casey                  =  -0.45      127  |   -0.46 2114 |   +0.01 1599 |   +0.36 1527 |  Evansville
1928  Roger Fabrega Urpina      =  -0.45      333  |   +0.29 1367 |   -0.74 2412 |   +0.89 1460 |  Fresno St.
1929  Ousmane Ndour             =  -0.45      184  |   -0.32 1966 |   -0.13 1764 |   -1.76 1720 |  North Texas
1930  Nick Jefferson            =  -0.45      285  |   +0.05 1611 |   -0.50 2168 |   -7.21 2224 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Daemon Ely                =  -0.46      121  |   -0.55 2213 |   +0.10 1504 |   -4.93 2029 |  North Dakota
1932  Aleksander Pachucki       =  -0.46      397  |   +0.04 1628 |   -0.50 2162 |  -10.77 2532 |  Bucknell
1933  Chandler Jackson          =  -0.46      298  |   +0.84  827 |   -1.30 2829 |  -12.52 2663 |  Milwaukee
1934  Jacob Beccles             =  -0.46      210  |   -0.55 2207 |   +0.09 1515 |   +2.11 1364 |  Cornell
1935  Samuel Dada               =  -0.46      156  |   +0.54 1104 |   -1.01 2650 |   -8.99 2383 |  Western Caro.
1936  Isaiah Walter             =  -0.47      313  |   +0.21 1444 |   -0.68 2351 |   -2.10 1748 |  UMass Lowell
1937  Isak Homelius             =  -0.47      186  |   +0.64 1021 |   -1.11 2728 |  -10.14 2480 |  Eastern Wash.
1938  Amar Amkou                =  -0.47      174  |   -1.12 2687 |   +0.65  915 |   -2.50 1792 |  North Texas
1939  Andrew Hilman             =  -0.47      245  |   -0.25 1902 |   -0.22 1868 |   +2.19 1357 |  San Francisco
1940  Colin Smith               =  -0.47      165  |   -1.28 2791 |   +0.81  754 |   -5.34 2064 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Taj Walters               =  -0.48      187  |   +0.77  900 |   -1.24 2795 |   -6.17 2140 |  Little Rock
1942  Samuel Hincapie           =  -0.48      289  |   -0.40 2050 |   -0.08 1705 |   -3.00 1829 |  North Dakota
1943  Kaden Cooper              =  -0.48      187  |   -0.36 2019 |   -0.11 1747 |   -0.00 1558 |  East Carolina
1944  Will Feagles              =  -0.48      132  |   +0.53 1125 |   -1.00 2649 |   -3.42 1873 |  William & Mary
1945  Samson Reilly             =  -0.48      242  |   +1.59  365 |   -2.07 3113 |   -3.82 1920 |  Sacred Heart
1946  Gerlouis Tokody           =  -0.48       91  |   -0.70 2353 |   +0.22 1379 |  -21.55 3038 |  UMES
1947  Shey Eberwein             =  -0.48      193  |   -0.15 1815 |   -0.33 1972 |   -7.51 2255 |  UTSA
1948  Connor Sevilla            =  -0.48      214  |   -0.65 2307 |   +0.16 1433 |   +4.49 1152 |  UC Davis
1949  DJ Hubbard                =  -0.49      280  |   -1.05 2634 |   +0.56 1002 |   -2.17 1755 |  Charleston So.
1950  Louis Bond                =  -0.49      398  |   +1.07  643 |   -1.56 2976 |   -2.95 1824 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Darnez Slater             =  -0.49      130  |   -0.93 2543 |   +0.44 1108 |   -8.33 2327 |  Montana St.
1952  Trey Miller               =  -0.49      175  |   -0.96 2559 |   +0.47 1086 |  -17.77 2927 |  Alabama St.
1953  Jerimiyah Smith           =  -0.49      120  |   -0.44 2098 |   -0.05 1670 |   -5.68 2095 |  UT Arlington
1954  Michael Montano           =  -0.49      112  |   -0.18 1844 |   -0.31 1957 |  -11.92 2623 |  Southern Miss.
1955  Lincoln Goodwin           =  -0.49      313  |   +1.28  527 |   -1.77 3047 |   +1.92 1390 |  Kansas City
1956  Spence Wewe               =  -0.49      138  |   -0.23 1882 |   -0.26 1902 |  -10.26 2492 |  Hofstra
1957  Isaiah Wilks              =  -0.50      126  |   -1.29 2797 |   +0.79  768 |   -9.43 2423 |  Louisiana
1958  Emondrek Erkins-Ford      =  -0.50      169  |   -0.34 1991 |   -0.16 1796 |   -3.13 1847 |  Western Ky.
1959  Cutter Sisk               =  -0.50      158  |   +0.60 1061 |   -1.09 2713 |   -7.58 2262 |  Wofford
1960  Eze Wali                  =  -0.50      212  |   +0.18 1487 |   -0.68 2346 |   -6.10 2136 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Matai Baptiste            =  -0.51      191  |   +0.51 1145 |   -1.02 2664 |   -0.52 1601 |  Boston U.
1962  Ryan Williams             =  -0.51      116  |   +0.42 1239 |   -0.94 2596 |   -8.18 2317 |  Northeastern
1963  T'Johnn Brown             =  -0.51      110  |   -0.33 1976 |   -0.19 1818 |   -7.68 2274 |  UTRGV
1964  Alexander Daushvili       =  -0.51      215  |   -0.83 2464 |   +0.32 1247 |   -1.56 1698 |  VMI
1965  Chad Moodie               =  -0.52      231  |   -0.01 1687 |   -0.50 2174 |   -2.08 1747 |  App State
1966  Colby Duggan              =  -0.52      243  |   -0.83 2460 |   +0.31 1261 |   +6.25  992 |  Boston College
1967  Connor Dow                =  -0.52      152  |   +0.05 1612 |   -0.57 2233 |   -4.54 1986 |  Oral Roberts
1968  Abdoulaye Fall            =  -0.52      186  |   -1.53 2937 |   +1.01  595 |   -7.29 2233 |  UAlbany
1969  Segun Ezekiel Obe         =  -0.53       98  |   +0.71  952 |   -1.24 2787 |  -20.01 2994 |  Rider
1970  Derek Goodman             =  -0.53      297  |   +0.80  876 |   -1.32 2842 |   -9.89 2468 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Isaiah Rogers             =  -0.53      140  |   -0.51 2163 |   -0.02 1635 |   +5.42 1060 |  Stanford
1972  Sawyer Dotson             =  -0.53      145  |   -0.44 2089 |   -0.09 1719 |  -11.01 2560 |  Lipscomb
1973  Samuel Nosakhare          =  -0.53      246  |   +0.11 1555 |   -0.64 2304 |  -12.48 2659 |  Gardner-Webb
1974  Justin Johnson            =  -0.54      270  |   -0.96 2563 |   +0.42 1127 |  -10.98 2557 |  LIU
1975  Isaiah Langham            =  -0.54      200  |   +0.07 1599 |   -0.61 2279 |   -3.59 1895 |  Brown
1976  Carter Hopoi              =  -0.54      264  |   -0.62 2279 |   +0.09 1519 |   +2.72 1311 |  Valparaiso
1977  Cameron Hiatt             =  -0.54      202  |   +0.45 1218 |   -0.99 2636 |   -4.69 2004 |  Dartmouth
1978  Dennis Johnson III        =  -0.54      263  |   +0.80  871 |   -1.34 2855 |   -3.87 1922 |  Portland St.
1979  CJ Geathers               =  -0.54      147  |   +2.07  202 |   -2.61 3173 |   +1.42 1421 |  Arkansas St.
1980  Sir Mohammed              =  -0.54       90  |   -0.69 2341 |   +0.15 1446 |   -6.68 2179 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Tyler Mason               =  -0.54      299  |   -1.34 2830 |   +0.80  763 |  -14.85 2794 |  N.C. Central
1982  Lucas Hobin               =  -0.54      308  |   +0.49 1171 |   -1.03 2671 |   -2.43 1788 |  Air Force
1983  Mier Panoam               =  -0.55      328  |   +0.71  960 |   -1.25 2798 |   -4.26 1962 |  UT Arlington
1984  TJ Johnson                =  -0.55      296  |   -0.22 1874 |   -0.33 1966 |   -0.97 1634 |  VMI
1985  Jamar Livingston          =  -0.55      125  |   -1.51 2925 |   +0.96  625 |   -7.41 2246 |  Youngstown St.
1986  Japhet Moupadele          =  -0.55      197  |   -0.71 2356 |   +0.16 1437 |   -7.76 2284 |  Youngstown St.
1987  Ayden Johnson             =  -0.55      325  |   -0.06 1723 |   -0.49 2153 |   -5.81 2110 |  Merrimack
1988  Gabriel Ferreira          =  -0.55      146  |   -1.37 2842 |   +0.82  741 |  -10.19 2485 |  Radford
1989  Deng Deng                 =  -0.55      104  |   -0.77 2412 |   +0.22 1383 |   -4.21 1954 |  Utah Valley
1990  Keegan Harvey             =  -0.55      302  |   -1.40 2860 |   +0.85  715 |   -7.55 2260 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Tyler McKinley            =  -0.55      131  |   -0.31 1962 |   -0.24 1881 |   +3.18 1273 |  Charlotte
1992  Ilja Kurucs               =  -0.55       94  |   +0.00 1664 |   -0.56 2219 |   -3.07 1840 |  Georgia Tech
1993  Aaron Womack III          =  -0.55      246  |   -0.17 1830 |   -0.38 2040 |  -12.49 2661 |  Milwaukee
1994  Neil Summers              =  -0.55       95  |   +0.60 1058 |   -1.16 2752 |   +4.83 1118 |  Wyoming
1995  Yaniel Rivera             =  -0.55      239  |   -0.59 2244 |   +0.03 1577 |   -5.43 2071 |  Abilene Christian
1996  Takai Simpkins            =  -0.56      266  |   +0.83  837 |   -1.39 2883 |   -8.57 2344 |  Lipscomb
1997  Dean Hogans               =  -0.56      138  |   -0.29 1943 |   -0.26 1905 |   -3.54 1885 |  American
1998  Logan Woods               =  -0.56      345  |   +0.59 1067 |   -1.15 2749 |   -4.16 1946 |  Niagara
1999  Amir Danforth             =  -0.56       90  |   +0.96  735 |   -1.51 2952 |   -9.71 2447 |  North Dakota St.
2000  Duce Paschal              =  -0.56      176  |   -0.98 2581 |   +0.42 1126 |   -4.54 1988 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  McCaden Adams             =  -0.56      335  |   +0.25 1406 |   -0.81 2471 |   -6.93 2201 |  Long Beach St.
2002  JoJo Wallace              =  -0.56      180  |   +0.12 1547 |   -0.68 2347 |   -1.48 1691 |  Sacred Heart
2003  Aidan Able                =  -0.56      344  |   -1.38 2847 |   +0.82  745 |   -8.86 2370 |  UMBC
2004  Bryce Ford                =  -0.56      116  |   +0.62 1041 |   -1.18 2762 |   +6.47  972 |  Arizona St.
2005  Saxton Simley             =  -0.56      147  |   -0.36 2020 |   -0.20 1847 |   -0.51 1600 |  N.C. A&T
2006  Seth Joba                 =  -0.57      222  |   +0.82  855 |   -1.39 2882 |   -3.92 1926 |  Idaho
2007  Jaden Winston             =  -0.57      200  |   -0.23 1888 |   -0.33 1973 |   +3.56 1241 |  Pacific
2008  Marshal Destremau         =  -0.57       92  |   -1.07 2653 |   +0.50 1052 |  -15.49 2828 |  West Ga.
2009  Malek Gomma               =  -0.57      140  |   -0.42 2073 |   -0.15 1787 |   -1.43 1686 |  Utah
2010  Gasper Skorjanc           =  -0.57      247  |   -1.68 3004 |   +1.11  517 |   -8.89 2374 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Jyi Dawkins               =  -0.58      122  |   -0.21 1871 |   -0.36 2013 |   -7.93 2296 |  Wofford
2012  Bryce Cofield             =  -0.58      247  |   -1.01 2598 |   +0.43 1124 |   +0.37 1523 |  CSU Bakersfield
2013  Mambourou Mara            =  -0.58      183  |   -0.05 1709 |   -0.53 2195 |   +0.68 1479 |  Houston Christian
2014  Randall Pettus II         =  -0.58      274  |   -0.28 1935 |   -0.30 1942 |   -7.34 2241 |  Elon
2015  Ryder Bradley             =  -0.58      297  |   +0.31 1352 |   -0.89 2552 |  -16.02 2859 |  Oakland
2016  Quinton Perkins II        =  -0.58      323  |   -0.14 1799 |   -0.45 2103 |   -9.19 2394 |  Mercer
2017  Nehemiah Reedus           =  -0.58      107  |   -1.05 2628 |   +0.46 1092 |   -9.71 2445 |  Delaware St.
2018  Evan Mahaffey             =  -0.58      203  |   -1.16 2717 |   +0.58  977 |   +3.14 1277 |  Akron
2019  Kole Hanson               =  -0.59      216  |   -0.95 2552 |   +0.36 1197 |   -9.43 2424 |  Holy Cross
2020  Makhai Valentine          =  -0.59      248  |   -0.37 2027 |   -0.22 1865 |   +8.54  813 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Melakih Cunningham        =  -0.59      199  |   +0.30 1361 |   -0.89 2551 |   -7.15 2220 |  Missouri St.
2022  Ronald Jessamy            =  -0.59      135  |   -0.40 2056 |   -0.19 1833 |   +9.14  762 |  Texas St.
2023  Terry Coner Jr.           =  -0.59      338  |   -0.21 1866 |   -0.38 2041 |   -4.06 1937 |  California Baptist
2024  Hudson Franz              =  -0.59      338  |   -0.79 2424 |   +0.19 1404 |   -6.86 2195 |  Maine
2025  Austin Goode              =  -0.59      203  |   -0.56 2218 |   -0.03 1651 |  -10.78 2533 |  Cal Poly
2026  MJ Williams               =  -0.59      303  |   +0.88  793 |   -1.47 2934 |   -2.90 1822 |  Longwood
2027  Eric Chatfield Jr         =  -0.60      178  |   +0.12 1543 |   -0.72 2390 |   -9.17 2393 |  Bryant
2028  Josiah Dotzler            =  -0.60      312  |   -0.01 1686 |   -0.58 2251 |   -3.54 1886 |  South Dakota
2029  Amani Lyles               =  -0.60      116  |   -1.05 2635 |   +0.45 1107 |   +6.86  948 |  Cincinnati
2030  Noah Mendy                =  -0.60      225  |   +0.02 1652 |   -0.62 2290 |   -0.99 1636 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Carson Johnson            =  -0.61      418  |   -0.28 1925 |   -0.33 1970 |   -5.59 2083 |  Denver
2032  Samuel Obenjo             =  -0.61      242  |   -0.80 2444 |   +0.20 1402 |  -11.23 2579 |  Robert Morris
2033  Dre Kindell               =  -0.61      336  |   +0.84  828 |   -1.45 2923 |   +0.58 1487 |  Drake
2034  Jadin Collins-Roberts     =  -0.61      274  |   -1.40 2858 |   +0.79  773 |   -2.60 1800 |  Marist
2035  Ante Beljan               =  -0.61      142  |   +0.32 1345 |   -0.93 2590 |   -6.35 2157 |  UNC Greensboro
2036  Holden Pierre-Louis       =  -0.61       93  |   -0.99 2586 |   +0.38 1182 |  -10.34 2498 |  Quinnipiac
2037  Tate Laczkowski           =  -0.62      257  |   -0.90 2522 |   +0.29 1296 |   -4.52 1982 |  Army West Point
2038  DJ Dudley                 =  -0.62      249  |   -1.38 2848 |   +0.76  795 |   -8.04 2307 |  New Mexico St.
2039  Iliam Fevry               =  -0.62      194  |   +0.18 1485 |   -0.80 2465 |   -3.25 1860 |  South Dakota
2040  Quinn Costello            =  -0.62      248  |   +0.59 1064 |   -1.22 2778 |   +1.37 1427 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  EJ Ryans                  =  -0.62      286  |   +0.57 1079 |   -1.20 2767 |   +2.33 1345 |  South Dakota St.
2042  Eric Acker                =  -0.63      375  |   -0.50 2157 |   -0.12 1753 |   -6.08 2134 |  Northern Ky.
2043  Hunter Carter             =  -0.63      116  |   -0.43 2079 |   -0.20 1848 |  -10.65 2522 |  Nicholls
2044  Eli Greenberg             =  -0.63      196  |   -1.04 2623 |   +0.40 1143 |  -10.63 2517 |  Stonehill
2045  Bryson Wheatfall          =  -0.63       94  |   -0.75 2394 |   +0.12 1483 |  -12.32 2649 |  A&M-Corpus Christi
2046  Clen David Jacob Moore    =  -0.64      177  |   +0.55 1100 |   -1.18 2761 |   -6.69 2180 |  Merrimack
2047  Edouard Benoit            =  -0.64      216  |   +0.38 1294 |   -1.01 2657 |   -1.35 1678 |  Lehigh
2048  Kwame Evans Jr.           =  -0.64      227  |   -1.23 2753 |   +0.59  964 |   +2.46 1335 |  Villanova
2049  Ben Brown                 =  -0.64      145  |   -0.96 2560 |   +0.32 1245 |   +0.55 1492 |  Dartmouth
2050  Ivan Juric                =  -0.64      312  |   +0.09 1576 |   -0.73 2402 |   -0.21 1573 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Malachi Johnson           =  -0.64      259  |   -0.45 2101 |   -0.19 1835 |   -9.56 2431 |  Idaho St.
2052  Chris Uwayo Jr            =  -0.64      127  |   -0.86 2482 |   +0.21 1389 |   -5.68 2093 |  UTRGV
2053  George Natsvlishvili      =  -0.64      200  |   +0.63 1032 |   -1.27 2812 |   -9.22 2399 |  Winthrop
2054  Anderson Diaz             =  -0.64      155  |   -0.47 2118 |   -0.18 1814 |   -1.72 1716 |  Alabama
2055  Jacob Taylor              =  -0.65      307  |   -1.26 2772 |   +0.61  941 |   -2.21 1760 |  Charleston So.
2056  Christian Jones           =  -0.65      170  |   -1.12 2690 |   +0.48 1078 |   -7.53 2256 |  Long Beach St.
2057  Christian Gibson          =  -0.65      283  |   +1.19  584 |   -1.84 3063 |   -7.49 2254 |  Utah Tech
2058  Jahvin Carter             =  -0.65      314  |   +0.01 1659 |   -0.66 2326 |   -4.16 1947 |  Middle Tenn.
2059  Paul Jones III            =  -0.65      211  |   -0.51 2164 |   -0.14 1773 |   +0.64 1483 |  James Madison
2060  Liam Koelsch              =  -0.65      133  |   +0.26 1393 |   -0.91 2576 |   -5.81 2111 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Drew Harris               =  -0.66      260  |   -0.85 2473 |   +0.19 1408 |   -3.57 1892 |  Howard
2062  Fynn Schott               =  -0.66       91  |   +0.74  925 |   -1.40 2893 |   -5.65 2090 |  Utah
2063  Isaiah Brown              =  -0.66      104  |   +0.23 1434 |   -0.88 2545 |  -12.22 2640 |  North Florida
2064  Dom Aekins                =  -0.66      330  |   -0.29 1946 |   -0.37 2019 |   -6.89 2197 |  Youngstown St.
2065  Jaden Newell              =  -0.66      101  |   +0.54 1106 |   -1.20 2769 |  -17.22 2911 |  Jacksonville
2066  Elijah Perkins            =  -0.66      142  |   -0.98 2573 |   +0.31 1253 |   -6.73 2183 |  Saint Peter's
2067  Isaiah Carroll            =  -0.66      100  |   -0.78 2418 |   +0.12 1484 |   -5.98 2128 |  Penn
2068  LoLo Rudolph              =  -0.66      131  |   -0.20 1856 |   -0.46 2118 |  -10.71 2528 |  Montana
2069  Tyler Kropp               =  -0.66      200  |   -1.46 2899 |   +0.80  762 |   -5.58 2080 |  Washington St.
2070  Trevor Roe                =  -0.66      347  |   -0.54 2198 |   -0.12 1751 |  -10.26 2493 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Novak Manojlovic          =  -0.66      119  |   -0.53 2191 |   -0.13 1766 |   -9.76 2449 |  Manhattan
2072  Deuce Jones               =  -0.66      292  |   +0.23 1420 |   -0.90 2557 |   -1.28 1668 |  UAB
2073  Romari Robinson           =  -0.67      111  |   -0.32 1969 |   -0.34 1988 |  -11.54 2594 |  Sacramento St.
2074  Semetri (TT) Carr         =  -0.67      217  |   +0.12 1548 |   -0.78 2450 |   +3.57 1239 |  California
2075  Jayson Peterson           =  -0.67      201  |   -1.11 2683 |   +0.44 1112 |   -7.14 2218 |  UTSA
2076  Chase DeGraffenried       =  -0.68      209  |   -0.80 2443 |   +0.13 1473 |  -10.95 2553 |  Southern Utah
2077  Alex Egbuonu              =  -0.68      102  |   +0.06 1607 |   -0.73 2410 |   +8.90  786 |  Marquette
2078  Jason Singleton           =  -0.68      207  |   +0.08 1584 |   -0.76 2431 |   -8.56 2342 |  Harvard
2079  Ryan Curry                =  -0.68      361  |   +0.20 1463 |   -0.88 2538 |   -4.17 1948 |  Army West Point
2080  Evan Ramsey               =  -0.68      195  |   -0.27 1921 |   -0.41 2065 |   -7.56 2261 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Luca Soroa Schaller       =  -0.68      385  |   +0.05 1615 |   -0.73 2405 |  -10.92 2550 |  Bucknell
2082  Chris Morgan              =  -0.69      179  |   -0.32 1965 |   -0.37 2025 |   -6.57 2169 |  Purdue Fort Wayne
2083  Markus Pastorcic-Straun   =  -0.69      166  |   +0.01 1661 |   -0.70 2369 |   -3.67 1902 |  IU Indy
2084  Marcus Jackson            =  -0.69      122  |   -0.85 2480 |   +0.16 1431 |  -12.50 2662 |  Mercyhurst
2085  Peter Kramer              =  -0.69      116  |   +0.39 1275 |   -1.08 2704 |   -3.20 1854 |  Lehigh
2086  Kenyon Aguino             =  -0.69      104  |   -0.94 2545 |   +0.24 1346 |  -13.05 2701 |  Montana
2087  Josiah LeGree             =  -0.69      160  |   +0.32 1347 |   -1.01 2654 |   -8.49 2338 |  UTSA
2088  Caleb Smith               =  -0.69      109  |   -0.51 2170 |   -0.18 1816 |   -5.12 2045 |  CSUN
2089  Peyton Heiss              =  -0.69      237  |   -0.63 2292 |   -0.06 1689 |   -2.88 1819 |  IU Indy
2090  Vuk Boskovic              =  -0.70      222  |   -1.62 2983 |   +0.92  663 |  -14.61 2784 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Hassan Washington         =  -0.70      157  |   -0.75 2387 |   +0.05 1558 |   -5.34 2065 |  Grambling
2092  Abdou Yadd                =  -0.70      175  |   -0.42 2077 |   -0.27 1916 |   -5.13 2047 |  Sacred Heart
2093  Jack Collins              =  -0.70      355  |   -1.29 2805 |   +0.59  965 |  -10.48 2506 |  Monmouth
2094  Jaden Slaughter           =  -0.70      236  |   -0.06 1719 |   -0.65 2315 |   -3.46 1879 |  Sacred Heart
2095  Sebastian Akins           =  -0.70      232  |   -0.90 2520 |   +0.20 1401 |   -4.48 1979 |  Washington St.
2096  Maurice Vassel            =  -0.70      132  |   -1.09 2664 |   +0.38 1178 |  -16.12 2867 |  N.C. Central
2097  Mike White                =  -0.71      179  |   +0.53 1117 |   -1.24 2790 |  -17.70 2923 |  ULM
2098  Brannon Martinsen         =  -0.71      116  |   -1.49 2915 |   +0.78  778 |   +0.65 1481 |  San Diego
2099  Levi Valdo                =  -0.71      161  |   -0.17 1832 |   -0.54 2203 |  -10.30 2495 |  UNI
2100  Vukasin Todorovic         =  -0.71       99  |   -1.17 2721 |   +0.46 1094 |   -6.44 2164 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Fredy-Salam Sylla         =  -0.71      181  |   -0.66 2317 |   -0.05 1665 |   -8.61 2348 |  Southern Ind.
2102  Chase Konieczny           =  -0.71      335  |   +0.86  820 |   -1.57 2978 |   -3.31 1865 |  FGCU
2103  Xavier Booker             =  -0.71      174  |   +0.04 1621 |   -0.75 2426 |   +4.31 1174 |  UCLA
2104  Aleix Sempere             =  -0.71      156  |   -0.52 2174 |   -0.20 1841 |  -13.89 2747 |  West Ga.
2105  Franck Emmou              =  -0.71      246  |   -0.36 2018 |   -0.35 2001 |   -0.93 1630 |  Tarleton St.
2106  KJ Torbert                =  -0.71       94  |   +1.00  697 |   -1.71 3030 |   -5.00 2035 |  Bowling Green
2107  AJ Rodriguez              =  -0.71      160  |   -1.08 2662 |   +0.37 1191 |  -20.49 3007 |  Wagner
2108  Steven Reynolds III       =  -0.71      197  |   -1.09 2665 |   +0.37 1186 |   -5.87 2119 |  California Baptist
2109  Jaylin Craine             =  -0.72       94  |   -0.87 2501 |   +0.15 1441 |  -25.17 3110 |  Alcorn
2110  Bryson Cokley             =  -0.72      234  |   +0.11 1551 |   -0.83 2493 |   -7.37 2243 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Edwin Daniel              =  -0.72       99  |   -1.50 2916 |   +0.78  783 |   -1.63 1706 |  SFA
2112  Peyton White              =  -0.72      227  |   -0.01 1680 |   -0.71 2384 |   +4.26 1177 |  Nevada
2113  Isaiah Sullivan           =  -0.72      284  |   +0.24 1414 |   -0.96 2614 |   -3.92 1925 |  Delaware St.
2114  Yoda Oke                  =  -0.72      249  |   +1.01  685 |   -1.73 3034 |   -7.31 2236 |  Sam Houston
2115  Isaac Dye                 =  -0.73      231  |   +0.89  789 |   -1.61 2991 |   -5.39 2069 |  Abilene Christian
2116  KiJan Robinson            =  -0.73      119  |   -1.11 2680 |   +0.39 1169 |   -4.69 2003 |  Binghamton
2117  Christian Green           =  -0.73      199  |   -0.36 2015 |   -0.37 2027 |   -1.67 1710 |  SFA
2118  Duane Thompson            =  -0.73      252  |   -0.15 1812 |   -0.58 2246 |   -8.10 2310 |  Bryant
2119  Tyler Wagner              =  -0.73      168  |   -0.84 2470 |   +0.11 1489 |   -6.42 2162 |  North Dakota
2120  Adam Oumiddoch            =  -0.73      114  |   +0.36 1306 |   -1.09 2709 |   +3.26 1266 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Jordan Pickett            =  -0.73      260  |   -0.80 2442 |   +0.07 1529 |   -7.06 2212 |  SIUE
2122  Tyler Rolison             =  -0.74      364  |   +0.23 1431 |   -0.96 2616 |  -11.72 2610 |  Southeastern La.
2123  Max Garcia-Plata          =  -0.74      110  |   -0.70 2345 |   -0.04 1662 |  -18.57 2951 |  UIW
2124  Joseph Hunter             =  -0.74      125  |   -0.20 1852 |   -0.54 2209 |  -21.09 3026 |  Southern U.
2125  Clayton Jewell            =  -0.74       93  |   -0.42 2065 |   -0.33 1967 |  -13.87 2746 |  Southeast Mo. St.
2126  Donovan Rakotonanahary    =  -0.74      211  |   -0.36 2013 |   -0.39 2044 |   -6.91 2199 |  Northern Ky.
2127  Pedro Santos              =  -0.74      223  |   -0.54 2201 |   -0.20 1845 |   -9.20 2395 |  UAlbany
2128  Ethan Simmon              =  -0.74      179  |   -1.84 3043 |   +1.09  531 |   +0.92 1455 |  Stony Brook
2129  ND Okafor                 =  -0.74      152  |   -1.21 2740 |   +0.46 1091 |   +4.20 1181 |  Mississippi St.
2130  Isaiah Kerr               =  -0.75       95  |   +0.35 1312 |   -1.10 2716 |   -4.18 1950 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Treyson Anderson          =  -0.75      185  |   -0.16 1823 |   -0.59 2253 |   +0.37 1526 |  Butler
2132  Latief Lorenzano-White    =  -0.75      292  |   -0.12 1781 |   -0.63 2295 |   -5.05 2038 |  Drexel
2133  Trey Campbell             =  -0.75      337  |   -0.12 1777 |   -0.63 2299 |   -0.13 1568 |  Utah
2134  Brian Amuneke             =  -0.75      321  |   +1.17  598 |   -1.92 3093 |   -0.58 1607 |  Fresno St.
2135  Kase Wynott               =  -0.75      308  |   +0.10 1566 |   -0.85 2506 |   -4.16 1945 |  Idaho
2136  T.J. Caldwell             =  -0.76      228  |   +0.14 1530 |   -0.89 2554 |   -1.32 1673 |  UAB
2137  Jacob Zhu                 =  -0.76      167  |   +0.28 1380 |   -1.04 2677 |   -9.77 2453 |  Western Caro.
2138  Marcus Whitlock           =  -0.76      223  |   +0.36 1303 |   -1.12 2734 |   -5.32 2063 |  Middle Tenn.
2139  Jaxon Richardson          =  -0.76      161  |   -0.05 1705 |   -0.71 2381 |   -1.82 1724 |  Alabama
2140  Dylan Faulkner            =  -0.76      313  |   +0.40 1263 |   -1.17 2757 |   +0.50 1504 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Leopold Levillain         =  -0.76       91  |   -0.74 2383 |   -0.02 1638 |   -8.79 2362 |  New Mexico St.
2142  Jordan Ellerbee           =  -0.76      187  |   -1.06 2645 |   +0.29 1286 |   +0.72 1477 |  Butler
2143  Adrian Shackleton         =  -0.77      198  |   -0.71 2360 |   -0.05 1675 |   -4.83 2012 |  Tarleton St.
2144  De'Vion Lavergne          =  -0.77      228  |   -1.03 2621 |   +0.27 1319 |   -8.60 2347 |  Louisiana
2145  Isaiah Buckley            =  -0.77      121  |   -0.90 2517 |   +0.13 1465 |  -15.54 2832 |  N.C. Central
2146  Zyree Collins             =  -0.77      335  |   -1.00 2590 |   +0.22 1375 |   -7.75 2281 |  Austin Peay
2147  Bukky Oboye               =  -0.77      189  |   +0.64 1019 |   -1.41 2899 |   +7.25  918 |  Auburn
2148  Martin Minarovjech        =  -0.77       93  |   -0.61 2262 |   -0.17 1810 |   -3.75 1911 |  Lamar University
2149  Deuce Drake               =  -0.78      122  |   +0.54 1112 |   -1.31 2836 |   -5.66 2091 |  Temple
2150  Amare Hereford            =  -0.78      357  |   +0.32 1346 |   -1.09 2712 |  -13.11 2706 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Ethan Sage                =  -0.78      203  |   +0.03 1632 |   -0.81 2473 |   -1.62 1704 |  Belmont
2152  Jayden Teat               =  -0.78      265  |   -0.38 2040 |   -0.40 2053 |  -10.70 2527 |  Le Moyne
2153  Michael Parrotta          =  -0.78      131  |   -0.88 2507 |   +0.10 1496 |   -7.02 2206 |  Quinnipiac
2154  Kellen Hampton            =  -0.78       93  |   +0.02 1657 |   -0.80 2464 |   -2.36 1780 |  Hawaii
2155  Isaiah Manning            =  -0.78      177  |   -1.02 2613 |   +0.24 1359 |   -9.68 2444 |  Western Caro.
2156  Cole McCormick            =  -0.79      212  |   +0.29 1369 |   -1.07 2698 |   -7.98 2300 |  Central Ark.
2157  Hamoudy Mashhour          =  -0.79      158  |   +0.13 1541 |   -0.91 2575 |  -18.05 2931 |  Oakland
2158  Ray Cuevas                =  -0.79      208  |   -2.16 3117 |   +1.37  384 |   -4.91 2024 |  Brown
2159  Grant Stubblefield        =  -0.80      275  |   -0.72 2362 |   -0.08 1698 |   -9.31 2410 |  Omaha
2160  Brandon Stores Jr.        =  -0.80      286  |   -1.31 2814 |   +0.51 1039 |  -11.57 2597 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Bishop Boswell            =  -0.80      218  |   -0.68 2332 |   -0.11 1745 |   -0.71 1614 |  Maryland
2162  Filip Radaković           =  -0.80      107  |   -0.68 2328 |   -0.12 1750 |   -2.86 1817 |  Lamar University
2163  Aaron Gutman              =  -0.80      265  |   -0.65 2309 |   -0.15 1793 |   -2.83 1815 |  Evansville
2164  Trevion LaBeaux           =  -0.80      161  |   +0.05 1616 |   -0.85 2509 |   -3.76 1914 |  Western Ky.
2165  EESHER.SINGH.SARAI        =  -0.81      158  |   +0.33 1338 |   -1.13 2737 |  -15.68 2840 |  Winthrop
2166  JJ Chaikovsky             =  -0.81      124  |   -0.28 1930 |   -0.52 2191 |   -9.21 2397 |  Long Beach St.
2167  Mike Price                =  -0.81      302  |   +0.21 1450 |   -1.02 2660 |  -12.62 2671 |  Chicago St.
2168  Chris Mubiru              =  -0.81      222  |   +0.82  852 |   -1.63 2994 |   -0.08 1564 |  Houston Christian
2169  David Bolden              =  -0.81      453  |   -1.33 2823 |   +0.52 1035 |  -10.85 2543 |  NJIT
2170  CADE.TYSON                =  -0.81       90  |   +0.22 1439 |   -1.03 2673 |  -10.90 2547 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Kayden Allen              =  -0.81      141  |   +0.39 1270 |   -1.20 2772 |   -1.83 1726 |  Georgia Tech
2172  Rickey Bradley            =  -0.81      281  |   -0.76 2410 |   -0.05 1668 |   -1.73 1717 |  VMI
2173  LJ Wells                  =  -0.81       97  |   -0.14 1801 |   -0.67 2340 |   -2.34 1776 |  Louisville
2174  Phoenix Gill              =  -0.81      185  |   -1.20 2731 |   +0.39 1174 |   -6.26 2147 |  Northwestern
2175  Cole Scherer              =  -0.81      243  |   -1.15 2701 |   +0.33 1226 |  -11.71 2608 |  Eastern Wash.
2176  Kerrington Kiel           =  -0.81      256  |   -0.13 1793 |   -0.68 2353 |   -6.49 2167 |  Troy
2177  Ross Candelino            =  -0.81      369  |   +0.26 1391 |   -1.08 2703 |   -0.80 1620 |  Fresno St.
2178  Jayden Williams           =  -0.82      177  |   -0.17 1831 |   -0.65 2312 |   -4.20 1953 |  Ga. Southern
2179  Bennett Basich            =  -0.82      165  |   -1.20 2734 |   +0.38 1175 |   -2.68 1803 |  NIU
2180  Xavier Thomas             =  -0.82      240  |   -2.00 3089 |   +1.18  468 |   -8.15 2313 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Kole Grandison            =  -0.82       89  |   -0.18 1842 |   -0.64 2303 |   +6.63  961 |  Texas St.
2182  Nick Coval                =  -0.82      111  |   -1.58 2962 |   +0.76  805 |   +2.55 1326 |  Davidson
2183  Etienne Strothers         =  -0.82      251  |   -0.92 2531 |   +0.10 1501 |   -9.24 2402 |  Hampton
2184  Hassan Koureissi          =  -0.82      188  |   -1.70 3006 |   +0.88  691 |   +0.61 1484 |  Fordham
2185  Matt Mbole                =  -0.82       94  |   -1.36 2835 |   +0.53 1021 |   -3.40 1871 |  UAB
2186  Thomas Batties II         =  -0.82      289  |   -1.65 2993 |   +0.83  735 |   -9.28 2405 |  Harvard
2187  Bobby Crawford Jr         =  -0.82      181  |   -0.37 2032 |   -0.45 2109 |   -6.61 2172 |  UTRGV
2188  Sami Pissis               =  -0.83      258  |   +0.06 1606 |   -0.89 2550 |   -6.41 2160 |  Alabama A&M
2189  Kilian Brockhoff          =  -0.83      128  |   -0.85 2479 |   +0.02 1588 |   -3.77 1915 |  Eastern Mich.
2190  Vince Dawson III          =  -0.83      266  |   +0.09 1573 |   -0.92 2587 |   -7.31 2235 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Mihailo Stijovic          =  -0.83       94  |   -1.37 2843 |   +0.54 1012 |  -19.86 2989 |  Florida A&M
2192  Lureon Walker             =  -0.83      102  |   -1.01 2601 |   +0.18 1418 |  -13.73 2733 |  Monmouth
2193  Trevor Best               =  -0.83      313  |   -0.82 2456 |   -0.02 1634 |   -1.41 1683 |  East Carolina
2194  Josiah Sabino             =  -0.83      337  |   -0.23 1884 |   -0.60 2270 |   -5.57 2079 |  Manhattan
2195  Belal El Shakery          =  -0.83      126  |   +0.38 1286 |   -1.22 2779 |  -20.21 3003 |  Oakland
2196  Ethan Griffin             =  -0.84      112  |   -0.89 2509 |   +0.05 1556 |  -23.99 3091 |  Alcorn
2197  Jotham Nweke              =  -0.84      113  |   -0.03 1695 |   -0.81 2469 |   -0.14 1570 |  Old Dominion
2198  Justin Burns              =  -0.84      143  |   -0.53 2185 |   -0.31 1958 |   +0.43 1516 |  Drake
2199  Jake Blackburn            =  -0.84      115  |   -0.44 2096 |   -0.40 2059 |   -5.62 2088 |  Binghamton
2200  Travis Torain             =  -0.84      288  |   +0.49 1169 |   -1.33 2847 |   -8.48 2336 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Afan Trnka                =  -0.84      230  |   -1.03 2618 |   +0.19 1411 |   -9.05 2385 |  Southern Ind.
2202  Bo Aldridge               =  -0.84      272  |   +0.06 1603 |   -0.91 2564 |  -10.10 2477 |  East Texas A&M
2203  Carey Booth               =  -0.85      351  |   +0.23 1426 |   -1.07 2700 |   -0.33 1579 |  Colorado St.
2204  Elijah Hayeems            =  -0.85       92  |   -1.42 2868 |   +0.57  986 |   -8.45 2333 |  Bryant
2205  Ray Adams                 =  -0.85      118  |   +0.14 1522 |   -0.99 2641 |   +3.84 1218 |  Seattle U
2206  Sherman Weatherspoon IV   =  -0.85      128  |   -1.20 2732 |   +0.35 1207 |   -2.50 1791 |  Utah Valley
2207  Najimi George             =  -0.85      113  |   -0.48 2127 |   -0.37 2023 |   -7.27 2229 |  Samford
2208  KaiMani Murdock           =  -0.85      133  |   -1.56 2946 |   +0.70  866 |   -8.01 2303 |  Lafayette
2209  Mike Williams III         =  -0.85      100  |   -0.94 2547 |   +0.09 1513 |   -0.42 1587 |  Tulsa
2210  Deke Thompson             =  -0.85      271  |   -0.58 2236 |   -0.28 1919 |  -10.91 2549 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Justin Menard             =  -0.86      237  |   -0.14 1804 |   -0.71 2386 |   -1.20 1653 |  Colorado St.
2212  Alex Godley               =  -0.86      191  |   +0.78  889 |   -1.64 3001 |   -8.95 2381 |  West Florida
2213  Jalen Haynes              =  -0.86      152  |   -0.25 1897 |   -0.61 2286 |   -0.11 1567 |  Dayton
2214  Jaylen Robinson           =  -0.86      228  |   +0.17 1495 |   -1.03 2672 |   -1.69 1712 |  Sacred Heart
2215  Shamiere Green            =  -0.86      269  |   -1.40 2857 |   +0.54 1016 |   -6.85 2194 |  Lindenwood
2216  Jeremiah Evans            =  -0.87      102  |   -1.06 2644 |   +0.19 1405 |  -12.83 2687 |  Louisiana
2217  Oswin Erhunmwunse         =  -0.87      150  |   -0.62 2273 |   -0.25 1894 |   +3.36 1260 |  Creighton
2218  Jaylen Jones              =  -0.87      163  |   +0.67  996 |   -1.54 2966 |  -14.31 2769 |  Bethune-Cookman
2219  Jaiden Haynes             =  -0.87      356  |   -0.50 2153 |   -0.37 2026 |   -6.69 2181 |  Youngstown St.
2220  Mateen Rafiq              =  -0.87      219  |   -0.26 1912 |   -0.61 2282 |   -0.63 1610 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Casmir Chavis             =  -0.87      298  |   -1.74 3015 |   +0.86  705 |   -1.61 1703 |  North Texas
2222  Brady Shoulders           =  -0.87      343  |   -0.23 1883 |   -0.64 2305 |   -9.96 2473 |  Mercer
2223  Ore Odutayo               =  -0.87      286  |   -1.17 2718 |   +0.29 1291 |   -1.95 1735 |  Iona
2224  Dalen Davis               =  -0.87      152  |   -1.50 2920 |   +0.63  932 |   -5.54 2077 |  Princeton
2225  Robert Jennings           =  -0.88      132  |   -1.20 2737 |   +0.33 1231 |   +0.28 1538 |  Maryland
2226  Misha Bednostin           =  -0.88      110  |   -0.86 2483 |   -0.02 1637 |   -9.74 2448 |  Lafayette
2227  Mateo Esmeraldo           =  -0.88      375  |   +0.11 1552 |   -0.99 2643 |   -8.95 2380 |  Lipscomb
2228  Abdou Toure               =  -0.88      125  |   -0.22 1876 |   -0.66 2322 |   +8.49  818 |  Arkansas
2229  Alec Anigbata             =  -0.88      282  |   -1.23 2757 |   +0.35 1209 |   -0.94 1631 |  Utah
2230  Kelvin Odih               =  -0.88      169  |   -0.55 2209 |   -0.34 1980 |   -0.36 1582 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Regimantas Ciunys         =  -0.89      122  |   -1.49 2912 |   +0.60  954 |  -11.85 2620 |  UMBC
2232  Timo George               =  -0.89      217  |   -0.24 1894 |   -0.65 2313 |   -7.62 2268 |  Portland
2233  Demari Williams           =  -0.89      107  |   +0.13 1536 |   -1.02 2661 |   -8.49 2337 |  UTSA
2234  Julius Clark              =  -0.89      122  |   -1.29 2802 |   +0.40 1145 |  -12.18 2635 |  North Ala.
2235  Alec Squires              =  -0.89      171  |   -0.31 1960 |   -0.58 2243 |   +1.12 1442 |  South Dakota St.
2236  Jack Whitbourn            =  -0.89      216  |   +0.09 1570 |   -0.99 2638 |   +1.42 1422 |  Fordham
2237  David Jevtic              =  -0.90      262  |   +0.44 1223 |   -1.34 2853 |   -8.91 2377 |  FDU
2238  Mason Nicholson           =  -0.90      118  |   -0.29 1938 |   -0.61 2281 |   -3.63 1898 |  Georgia St.
2239  Jose Roberto Tanchyn      =  -0.90      201  |   -1.39 2852 |   +0.49 1065 |   +0.60 1485 |  San Diego
2240  Darius Carr               =  -0.90      122  |   -0.75 2395 |   -0.15 1788 |  -10.15 2482 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Roberts Blums             =  -0.90      102  |   -0.08 1747 |   -0.82 2482 |   -8.92 2379 |  Penn St.
2242  Anthony Parker            =  -0.90      334  |   -1.15 2704 |   +0.25 1340 |   -5.70 2098 |  Delaware St.
2243  Kosy Akametu              =  -0.90      124  |   -0.73 2368 |   -0.18 1812 |   -9.37 2415 |  Iona
2244  Ian Imegwu                =  -0.90      110  |   -0.44 2087 |   -0.47 2135 |   -3.58 1893 |  Cornell
2245  Mason Watkins             =  -0.91      252  |   -1.57 2958 |   +0.66  903 |   -9.36 2413 |  North Florida
2246  Kenneth Francis Jr.       =  -0.91      111  |   +0.35 1316 |   -1.26 2804 |   -5.96 2125 |  Brown
2247  Alessio Calamita          =  -0.91      155  |   -0.93 2536 |   +0.01 1597 |   -6.17 2141 |  Indiana St.
2248  Taison Chatman            =  -0.91      241  |   +0.20 1466 |   -1.11 2723 |   -1.26 1662 |  Utah
2249  Ty Davis                  =  -0.91      241  |   +0.53 1119 |   -1.44 2919 |   -4.91 2025 |  Samford
2250  Hudson Ward               =  -0.91      236  |   +0.58 1070 |   -1.50 2944 |   -5.31 2062 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Roi Behar                 =  -0.92      274  |   -1.07 2651 |   +0.15 1444 |   -8.77 2360 |  Bryant
2252  Isaac Taveras             =  -0.92      310  |   -1.88 3061 |   +0.97  619 |   -6.34 2156 |  Southern Miss.
2253  David Wilson              =  -0.92      165  |   -0.62 2274 |   -0.30 1944 |   -9.64 2436 |  SIUE
2254  Josh Ojianwuna            =  -0.92      114  |   +0.05 1613 |   -0.96 2617 |   +1.20 1438 |  Ohio St.
2255  Jordan Clark              =  -0.92      245  |   -1.43 2880 |   +0.51 1042 |  -11.78 2614 |  Montana
2256  Chace Watley              =  -0.92      314  |   +0.10 1567 |   -1.02 2665 |   -7.33 2240 |  Wofford
2257  AJ Patterson              =  -0.92      145  |   -0.47 2119 |   -0.46 2115 |   -6.63 2176 |  Air Force
2258  EJ Mosley                 =  -0.92      270  |   -0.10 1766 |   -0.82 2486 |   -5.68 2094 |  Purdue Fort Wayne
2259  Isaiah Kalala             =  -0.93      100  |   -1.46 2897 |   +0.53 1024 |   -8.85 2368 |  Longwood
2260  Neo Avdalas               =  -0.93      100  |   -0.17 1828 |   -0.76 2436 |   +2.31 1349 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Luke Flynn                =  -0.93      173  |   -0.06 1720 |   -0.87 2535 |  -12.28 2645 |  Wofford
2262  Brandin Cummings          =  -0.93      132  |   +0.39 1273 |   -1.32 2840 |   -5.58 2081 |  Memphis
2263  Donovan Oday              =  -0.93      306  |   +0.87  808 |   -1.80 3054 |   -5.29 2061 |  Troy
2264  Rickey Paulding III       =  -0.93      105  |   -0.80 2435 |   -0.14 1775 |  -11.04 2564 |  Drexel
2265  Gabrielius Jokubauskas    =  -0.94      162  |   +0.18 1479 |   -1.12 2735 |   -9.67 2441 |  Northern Ky.
2266  Darryl Simmons II         =  -0.94       99  |   -0.48 2130 |   -0.46 2114 |   +0.04 1551 |  Villanova
2267  Dylan Sanders             =  -0.94      209  |   -0.03 1692 |   -0.91 2574 |  -14.26 2766 |  Southern Utah
2268  Kyler D'Augustino         =  -0.94      109  |   -1.22 2748 |   +0.28 1303 |   -3.99 1930 |  Ohio
2269  Yohandry Ortiz            =  -0.94      147  |   -0.00 1669 |   -0.94 2599 |  -14.63 2785 |  LSU New Orleans
2270  Sano Rutatika             =  -0.94      191  |   +0.53 1122 |   -1.47 2931 |   -8.75 2358 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Matheo Coffi              =  -0.94      339  |   -0.80 2439 |   -0.14 1782 |  -10.85 2544 |  NJIT
2272  Babacar Sane              =  -0.95      135  |   -0.26 1910 |   -0.69 2359 |   +5.40 1065 |  St. John's (NY)
2273  Trey Beamer               =  -0.95      306  |   -0.60 2256 |   -0.35 1994 |   -2.20 1758 |  FIU
2274  James Graham              =  -0.95      267  |   -0.64 2297 |   -0.31 1956 |   -6.88 2196 |  Alabama A&M
2275  Stefan Marjanovic         =  -0.95      122  |   -1.16 2710 |   +0.20 1399 |  -13.79 2738 |  Monmouth
2276  Vernon Collins Jr.        =  -0.95      127  |   -1.56 2952 |   +0.61  946 |  -12.61 2668 |  UNC Greensboro
2277  Ras Elijah Godbolt        =  -0.95      129  |   -1.26 2774 |   +0.31 1259 |  -12.45 2657 |  FDU
2278  Jalik Dunkley             =  -0.95      263  |   -0.66 2310 |   -0.30 1940 |  -10.19 2484 |  Robert Morris
2279  Karon Boyd                =  -0.96      339  |   -0.58 2243 |   -0.38 2031 |   -8.66 2352 |  Mercer
2280  KJ Garris Jr              =  -0.96      237  |   -0.15 1811 |   -0.81 2474 |  -12.81 2684 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Dionjahe Thomas           =  -0.96      116  |   -0.67 2324 |   -0.29 1930 |  -12.78 2682 |  Northwestern St.
2282  TJ.COPE                   =  -0.96      211  |   -1.07 2656 |   +0.11 1492 |   -6.82 2191 |  Tarleton St.
2283  Ian Smikle                =  -0.97      132  |   +0.35 1322 |   -1.31 2835 |  -11.61 2601 |  UNI
2284  Rashaan Mbemba            =  -0.97      182  |   -0.40 2049 |   -0.57 2237 |   -3.52 1884 |  Colorado St.
2285  Dwayne Wimbley, Jr.       =  -0.97      333  |   -1.51 2927 |   +0.55 1009 |   -2.35 1779 |  Massachusetts
2286  Caden Diggs               =  -0.97      107  |   +0.24 1413 |   -1.21 2776 |  -10.84 2542 |  Troy
2287  Jaylan Ouwinga            =  -0.97      344  |   -0.78 2422 |   -0.19 1826 |   -4.30 1965 |  Toledo
2288  Augusto Cassia            =  -0.98      203  |   -1.85 3050 |   +0.88  696 |   +1.96 1382 |  UTEP
2289  Cam Cole                  =  -0.98      274  |   -1.71 3009 |   +0.74  840 |   -9.50 2427 |  Navy
2290  Matthew Hampton           =  -0.98      255  |   -0.44 2099 |   -0.53 2199 |   +0.53 1498 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Gabe Cupps                =  -0.98      233  |   -0.24 1889 |   -0.75 2416 |   +2.00 1375 |  UIC
2292  Sentinel Moore            =  -0.98      212  |   -0.80 2434 |   -0.19 1824 |   -6.63 2177 |  Campbell
2293  Lance Carr                =  -0.99      225  |   -1.32 2819 |   +0.34 1222 |  -17.32 2913 |  ULM
2294  Tyler Mrus                =  -0.99      270  |   -0.10 1765 |   -0.89 2547 |   -6.97 2204 |  The Citadel
2295  John Squire               =  -0.99      290  |   -0.58 2240 |   -0.41 2063 |   -5.12 2043 |  New Hampshire
2296  Jovani Ruff               =  -0.99      140  |   -1.83 3041 |   +0.84  726 |   -1.17 1649 |  California
2297  Josh Holloway             =  -1.00      134  |   -0.57 2223 |   -0.43 2080 |   -6.11 2137 |  Memphis
2298  Alex Constanza            =  -1.00      164  |   +0.24 1417 |   -1.23 2785 |   -1.28 1666 |  Pepperdine
2299  Evan Haywood              =  -1.00      311  |   +0.42 1242 |   -1.42 2904 |   +0.89 1461 |  Pepperdine
2300  Jordyn Kee                =  -1.00      114  |   -1.29 2803 |   +0.29 1285 |  -10.91 2548 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Chiante Tramble           =  -1.00      108  |   +0.04 1623 |   -1.04 2680 |  -11.72 2609 |  Northern Colo.
2302  Cian Medley               =  -1.00      373  |   -0.72 2363 |   -0.28 1926 |   -1.51 1694 |  East Carolina
2303  Jamese Jordan             =  -1.00      149  |   -0.81 2451 |   -0.20 1840 |  -16.08 2863 |  Norfolk St.
2304  Cameron Love              =  -1.01      136  |   +0.09 1572 |   -1.10 2717 |   -2.38 1784 |  Kansas City
2305  Tristan Gross             =  -1.01      300  |   -1.22 2747 |   +0.21 1396 |   -7.60 2264 |  Radford
2306  AT Manyuon                =  -1.01      173  |   -1.30 2810 |   +0.29 1289 |  -21.04 3025 |  Jackson St.
2307  Jordan Brathwaite         =  -1.01      296  |   -0.85 2475 |   -0.16 1806 |   -8.63 2351 |  Yale
2308  Justin Payne              =  -1.01       92  |   -0.68 2330 |   -0.33 1971 |  -15.71 2842 |  Morehead St.
2309  Mekhi Connor              =  -1.02      203  |   -1.31 2816 |   +0.30 1283 |  -15.97 2853 |  UIW
2310  Junseok Yeo               =  -1.03      226  |   -1.81 3035 |   +0.79  777 |   +6.75  955 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Peter Da Cruz             =  -1.03      155  |   -1.11 2682 |   +0.09 1514 |  -13.90 2750 |  Hampton
2312  Colby Garland             =  -1.03      308  |   -0.53 2189 |   -0.50 2166 |   -1.94 1731 |  Georgia Tech
2313  Jackson Furman            =  -1.03      272  |   -0.51 2173 |   -0.52 2186 |  -12.35 2651 |  Southeastern La.
2314  Jaquan Johnson            =  -1.03      183  |   -0.09 1754 |   -0.94 2600 |   +6.21  997 |  Iowa St.
2315  Jayden Cooper             =  -1.04      186  |   -1.83 3042 |   +0.80  765 |   -4.52 1981 |  ETSU
2316  Jacob Furphy              =  -1.04      119  |   -0.39 2046 |   -0.65 2317 |   +0.51 1500 |  Boston College
2317  Dan Mukuna                =  -1.04      221  |   -0.88 2502 |   -0.16 1807 |   -9.64 2438 |  A&M-Corpus Christi
2318  Da'Mori Lytch             =  -1.04      168  |   -0.33 1978 |   -0.71 2379 |   -4.67 2002 |  App State
2319  Aidan Braccia             =  -1.04      106  |   -0.69 2333 |   -0.35 2003 |   -3.11 1845 |  San Francisco
2320  Khalon Hudson             =  -1.04      112  |   -0.63 2282 |   -0.42 2069 |  -12.48 2660 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  SAM.SIMMONS               =  -1.04      116  |   -0.12 1786 |   -0.92 2582 |   -5.45 2072 |  Richmond
2322  Andrew Alia               =  -1.04      283  |   +0.19 1470 |   -1.24 2788 |   -1.33 1674 |  Drake
2323  Miles Mitchell            =  -1.05       96  |   -1.93 3074 |   +0.88  695 |  -17.06 2904 |  Norfolk St.
2324  Davion Cunningham         =  -1.05      119  |   -0.00 1670 |   -1.05 2682 |  -10.64 2519 |  Morehead St.
2325  Lucius Gibson-Savadel     =  -1.05      257  |   -1.31 2812 |   +0.25 1329 |  -22.57 3066 |  UMES
2326  Caleb Walker              =  -1.05      346  |   +0.03 1636 |   -1.09 2707 |   -3.71 1904 |  Air Force
2327  Brandon Hardy             =  -1.05      286  |   -0.30 1952 |   -0.76 2428 |   -5.81 2112 |  Grambling
2328  Narit Chotikavanic        =  -1.06      254  |   -0.30 1951 |   -0.76 2430 |   -0.60 1608 |  SFA
2329  Teshaun Steele            =  -1.06      311  |   -1.47 2902 |   +0.41 1134 |   -6.33 2155 |  New Haven
2330  Mohamed Diakite           =  -1.06      328  |   +0.43 1235 |   -1.49 2940 |   -9.76 2450 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Kaidon Rayfield           =  -1.06      146  |   -1.29 2798 |   +0.23 1366 |  -12.29 2648 |  Northern Colo.
2332  Cade Orness               =  -1.06      147  |   -1.80 3030 |   +0.74  830 |  -11.11 2571 |  Mount St. Mary's
2333  Tomas Valentiny           =  -1.06      113  |   -1.31 2813 |   +0.24 1347 |   -1.06 1641 |  Stony Brook
2334  Ismail Habib              =  -1.07      334  |   -0.74 2381 |   -0.32 1965 |  -16.07 2861 |  UIW
2335  Alex Doyle                =  -1.07      152  |   -0.35 2007 |   -0.71 2382 |  -21.14 3028 |  Stetson
2336  Noah Shelby               =  -1.07      278  |   +0.54 1105 |   -1.61 2990 |   -5.18 2054 |  UT Arlington
2337  Jayshayne Woodard         =  -1.07      116  |   -0.40 2058 |   -0.67 2332 |   -6.63 2175 |  East Carolina
2338  Jeremiah Quigley          =  -1.07      326  |   -0.49 2137 |   -0.58 2245 |   -3.98 1929 |  Binghamton
2339  Delyle Williams           =  -1.07      177  |   -0.37 2026 |   -0.70 2375 |  -18.24 2937 |  Jackson St.
2340  Ethan Greenberg           =  -1.07      178  |   +0.39 1271 |   -1.47 2930 |   -5.73 2103 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Sam Donald                =  -1.07      328  |   +0.42 1240 |   -1.49 2943 |   -8.82 2366 |  Bellarmine
2342  Jae'Coby Osborne          =  -1.07      299  |   -0.85 2481 |   -0.22 1866 |   -7.89 2291 |  New Mexico St.
2343  Carson Vis                =  -1.07      317  |   +0.16 1504 |   -1.23 2786 |   -8.71 2355 |  UNI
2344  Cameron Brown             =  -1.08      128  |   -0.52 2176 |   -0.56 2223 |  -10.35 2499 |  Little Rock
2345  Alex Cotton               =  -1.08      261  |   -1.40 2856 |   +0.32 1240 |   -4.53 1984 |  Howard
2346  Eric Mejia                =  -1.08      126  |   -0.84 2468 |   -0.24 1882 |   -6.97 2203 |  Fairfield
2347  Rashawn Inglemon          =  -1.08      383  |   +1.26  534 |   -2.34 3152 |   -4.83 2011 |  Campbell
2348  MJ Russell                =  -1.08      211  |   -0.62 2277 |   -0.46 2124 |   -2.39 1785 |  SFA
2349  JR Jacobs                 =  -1.08      274  |   -0.29 1937 |   -0.79 2460 |   -8.90 2376 |  FDU
2350  Thomas Allard             =  -1.08      294  |   +0.51 1141 |   -1.60 2987 |   +0.74 1476 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Farouk Muntari            =  -1.09       94  |   -2.11 3104 |   +1.01  590 |   -8.68 2353 |  Delaware St.
2352  Clayton Mpiana            =  -1.10      163  |   -0.62 2272 |   -0.48 2147 |  -14.92 2798 |  Montana
2353  Samuel Shoptaw            =  -1.10      153  |   -0.52 2179 |   -0.58 2241 |   -1.79 1723 |  South Alabama
2354  Kaan Onat                 =  -1.10      172  |   -0.96 2561 |   -0.14 1772 |   -3.19 1853 |  UT Martin
2355  Gabrielius Bubnys         =  -1.10       96  |   -0.53 2193 |   -0.57 2232 |   -5.13 2046 |  UT Martin
2356  Josiah Lawson             =  -1.10      206  |   -0.81 2454 |   -0.29 1931 |   -3.87 1923 |  Howard
2357  David Simonovic           =  -1.10      202  |   +0.11 1559 |   -1.21 2775 |   -6.22 2143 |  Drexel
2358  Bencao Vungo              =  -1.11      302  |   -0.78 2423 |   -0.32 1960 |  -17.99 2930 |  Texas Southern
2359  Eddrin Bronson            =  -1.11      198  |   -0.74 2384 |   -0.36 2015 |   -5.83 2116 |  The Citadel
2360  Treyvon Maddox            =  -1.11      129  |   -1.24 2760 |   +0.13 1466 |   -1.91 1728 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Joshua Osayanrhion        =  -1.11      123  |   -0.35 1999 |   -0.76 2433 |  -13.64 2727 |  Queens (NC)
2362  Damarion Bonds            =  -1.11      185  |   -0.86 2485 |   -0.25 1895 |  -20.08 3000 |  Alabama St.
2363  Anthony Finkley           =  -1.11      267  |   -0.61 2264 |   -0.50 2173 |   -4.85 2014 |  La Salle
2364  Carson Schwieger          =  -1.11      171  |   -0.76 2406 |   -0.36 2006 |   -1.67 1709 |  Tulane
2365  Charles Barnes            =  -1.11      196  |   -0.51 2161 |   -0.60 2277 |  -10.52 2510 |  UNC Greensboro
2366  Chris Komin               =  -1.11      275  |   +0.74  932 |   -1.85 3068 |   -9.56 2430 |  Northern Ariz.
2367  Caleb Zhu                 =  -1.11      135  |   -1.10 2668 |   -0.02 1636 |   -9.28 2407 |  Elon
2368  Eli DeLaurier             =  -1.12      160  |   -0.13 1790 |   -0.99 2640 |   -5.06 2041 |  East Carolina
2369  Kevin de Kovachich        =  -1.12       99  |   -1.06 2643 |   -0.06 1685 |   -9.71 2446 |  Middle Tenn.
2370  Trey Patterson            =  -1.12      184  |   -0.69 2336 |   -0.43 2082 |   -9.80 2457 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Adrian Petkovic           =  -1.12      123  |   -1.00 2595 |   -0.12 1748 |   -6.81 2188 |  Drexel
2372  Mathok Majok              =  -1.12      128  |   -0.42 2075 |   -0.69 2368 |   -9.22 2400 |  Charleston So.
2373  Jack Riley                =  -1.12      311  |   -0.76 2407 |   -0.36 2014 |  -10.58 2513 |  Western Ill.
2374  RJ Taylor                 =  -1.12      251  |   -0.06 1726 |   -1.06 2689 |  -18.20 2935 |  Oakland
2375  TRE.BLASSINGAME           =  -1.12      186  |   -0.75 2391 |   -0.37 2029 |   -9.68 2443 |  William & Mary
2376  Chris Walker              =  -1.12      273  |   -1.39 2850 |   +0.26 1323 |  -15.06 2807 |  Norfolk St.
2377  Tarris Bouie              =  -1.12      100  |   -0.87 2492 |   -0.26 1900 |   -2.01 1740 |  Alabama
2378  Andre Wright Jr.          =  -1.12      372  |   -0.37 2029 |   -0.75 2425 |   -5.61 2087 |  Campbell
2379  Josh Townley-Thomas       =  -1.12      185  |   -0.54 2196 |   -0.58 2249 |   -6.78 2186 |  South Dakota
2380  Collin Kuhl               =  -1.13      194  |   +0.78  896 |   -1.90 3088 |  -21.72 3044 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  David Fuchs               =  -1.13      195  |   -0.78 2419 |   -0.35 1993 |   -3.29 1863 |  Clemson
2382  Melian Martinez           =  -1.13       90  |   -0.62 2280 |   -0.51 2178 |  -21.45 3036 |  Bethune-Cookman
2383  Jack Smiley               =  -1.14      263  |   -0.34 1985 |   -0.81 2468 |   -3.44 1877 |  Belmont
2384  DJ Shine                  =  -1.14      247  |   -0.69 2337 |   -0.45 2113 |   -8.73 2357 |  West Florida
2385  Vinny Sigona              =  -1.15      215  |   -0.34 1987 |   -0.81 2472 |  -13.77 2736 |  Canisius
2386  Jasiah Cannady            =  -1.15      291  |   -1.59 2967 |   +0.44 1111 |   -3.72 1905 |  UMass Lowell
2387  Johann Pautsch            =  -1.15      134  |   -0.43 2083 |   -0.72 2389 |  -12.82 2685 |  Southern Ind.
2388  Will Davies               =  -1.15      387  |   +1.04  661 |   -2.19 3128 |   -4.89 2021 |  Vermont
2389  Hunter Te Ratana          =  -1.15      174  |   -1.11 2677 |   -0.04 1664 |  -18.39 2945 |  Mercyhurst
2390  Raúl Villar               =  -1.15      233  |   -0.28 1933 |   -0.87 2531 |   -9.33 2411 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Jalyke Gaines-Wyatt       =  -1.15      398  |   -0.17 1835 |   -0.98 2633 |   -6.92 2200 |  Southern Miss.
2392  Kayden Fish               =  -1.16      124  |   -0.07 1729 |   -1.09 2708 |   -5.96 2124 |  Belmont
2393  Caden Harris              =  -1.16      186  |   -0.36 2011 |   -0.80 2466 |  -15.99 2855 |  North Ala.
2394  Ralfs Rudusans            =  -1.16      107  |   -1.06 2646 |   -0.10 1728 |   -8.57 2345 |  Lehigh
2395  Parrish Edmond, Jr.       =  -1.16      188  |   +0.08 1583 |   -1.24 2793 |   -1.59 1701 |  Siena
2396  Maleek Arington           =  -1.16      178  |   -0.62 2276 |   -0.54 2205 |   +4.53 1145 |  Seattle U
2397  Samuele Miccoli           =  -1.16      307  |   -0.66 2314 |   -0.50 2167 |   -5.60 2085 |  Niagara
2398  Jaevian Alston            =  -1.16      104  |   -0.34 1986 |   -0.83 2489 |  -12.61 2669 |  Coastal Carolina
2399  Dennis Evans              =  -1.17      153  |   -0.94 2549 |   -0.22 1867 |   +6.40  977 |  Oregon St.
2400  Yuto Yamanouchi-Williams  =  -1.17      131  |   -1.18 2727 |   +0.02 1596 |  -12.79 2683 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Jacob Hogarth             =  -1.17      135  |   -0.57 2228 |   -0.60 2264 |   -4.87 2017 |  James Madison
2402  Xander Alarie             =  -1.17      156  |   -1.40 2861 |   +0.23 1363 |   -7.07 2214 |  Bradley
2403  Ben Tweedy                =  -1.17      197  |   -0.81 2447 |   -0.37 2020 |   -8.35 2328 |  Manhattan
2404  Junior Sileu              =  -1.17       97  |   -1.06 2649 |   -0.11 1741 |  -18.91 2962 |  Nicholls
2405  Stef van Bussel           =  -1.17      211  |   -0.57 2226 |   -0.60 2274 |   -5.96 2126 |  South Dakota
2406  Cam McDaniels             =  -1.17      186  |   -0.04 1700 |   -1.13 2742 |   +2.56 1323 |  UTEP
2407  Tim Walker                =  -1.18      210  |   -1.53 2940 |   +0.36 1203 |   -7.64 2271 |  New Haven
2408  Tyler Thompson            =  -1.18      238  |   -0.98 2575 |   -0.20 1846 |  -12.28 2646 |  Montana
2409  Drew Haffner              =  -1.18      132  |   -0.42 2070 |   -0.76 2429 |   -8.79 2361 |  Abilene Christian
2410  Max Langenfeld            =  -1.18      264  |   -0.12 1785 |   -1.06 2688 |   -3.30 1864 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Redd Thompson Jr.         =  -1.18      371  |   -0.81 2448 |   -0.37 2030 |   -9.37 2416 |  Mount St. Mary's
2412  Omer Mayer                =  -1.18      150  |   -1.86 3053 |   +0.68  885 |   -3.46 1878 |  Purdue
2413  Alijah Curry              =  -1.18       89  |   -2.35 3141 |   +1.17  480 |  -13.79 2739 |  Jacksonville St.
2414  Zion Sensley              =  -1.18      377  |   -0.30 1953 |   -0.88 2544 |   -1.58 1699 |  LMU (CA)
2415  Rich Barron               =  -1.19      141  |   -0.98 2580 |   -0.20 1850 |  -10.22 2488 |  Toledo
2416  Timeo Pons                =  -1.19      201  |   +0.55 1090 |   -1.74 3037 |   -7.93 2295 |  Abilene Christian
2417  Oliver Spence             =  -1.19      126  |   -0.49 2144 |   -0.69 2365 |  -15.45 2826 |  Morgan St.
2418  Kellen Robinson           =  -1.19      127  |   -1.05 2633 |   -0.14 1783 |  -10.97 2556 |  Lindenwood
2419  Deion Ware                =  -1.19      112  |   -0.19 1851 |   -1.00 2645 |  -16.06 2860 |  Louisiana
2420  Tanner Thomas             =  -1.19      288  |   -0.73 2369 |   -0.46 2130 |   -8.86 2371 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Azmar Abdullah            =  -1.20      309  |   -0.59 2250 |   -0.60 2273 |   -1.78 1721 |  Boston U.
2422  Bastien Rieber            =  -1.20      318  |   -0.18 1839 |   -1.02 2663 |   -6.41 2159 |  Niagara
2423  Lucas Sekasi              =  -1.20      341  |   -0.74 2385 |   -0.45 2110 |   -6.06 2132 |  Quinnipiac
2424  Quincy Allen              =  -1.20      262  |   +0.03 1642 |   -1.22 2783 |  -13.00 2697 |  Southeastern La.
2425  Travelle Bryson           =  -1.20      150  |   -0.44 2092 |   -0.76 2434 |  -12.63 2673 |  Western Caro.
2426  Camaren Sparrow           =  -1.20      296  |   -1.57 2956 |   +0.37 1187 |  -15.66 2839 |  Coppin St.
2427  Isaac Johnson             =  -1.20      145  |   -0.96 2562 |   -0.24 1884 |   -7.17 2221 |  Manhattan
2428  Uchenna Amene             =  -1.20       90  |   -0.95 2554 |   -0.25 1896 |  -13.32 2710 |  Central Mich.
2429  Seifeldin Hendawy         =  -1.20      313  |   -0.16 1825 |   -1.04 2679 |  -11.28 2582 |  Winthrop
2430  RJ Smith                  =  -1.20      173  |   -1.59 2965 |   +0.39 1171 |   -7.91 2294 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Bobby Cannon              =  -1.21      184  |   -1.04 2622 |   -0.17 1811 |  -23.96 3089 |  Alcorn
2432  RChaun King               =  -1.21      140  |   -1.10 2669 |   -0.11 1740 |  -25.16 3109 |  Southern U.
2433  Antoine Almuttar          =  -1.21      240  |   -0.49 2131 |   -0.72 2393 |  -11.14 2573 |  Northwestern St.
2434  Jordyn Buchanan           =  -1.21      185  |   -1.22 2749 |   +0.01 1598 |   -4.55 1989 |  East Carolina
2435  Kevin Kearney             =  -1.21      133  |   -0.36 2010 |   -0.85 2513 |  -12.88 2688 |  Manhattan
2436  Isaiah Campbell-Finch     =  -1.21      137  |   -0.22 1877 |   -0.99 2639 |   -7.58 2263 |  Samford
2437  JJ Gray                   =  -1.21      189  |   +0.23 1428 |   -1.44 2916 |  -11.36 2586 |  Long Beach St.
2438  Shadrak Lasu              =  -1.21      147  |   -1.48 2908 |   +0.27 1314 |  -11.44 2589 |  Eastern Ky.
2439  Alexander Lesburt Jr.     =  -1.22      361  |   -0.88 2503 |   -0.34 1984 |   -5.59 2084 |  Merrimack
2440  Kjay Bradley              =  -1.22      263  |   -0.70 2354 |   -0.51 2182 |   -0.91 1628 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Harrison Pickett          =  -1.22      121  |   -1.63 2985 |   +0.41 1139 |  -34.93 3174 |  Ark.-Pine Bluff
2442  Donovan Hunter            =  -1.22      155  |   -0.44 2093 |   -0.78 2449 |  -14.20 2762 |  Southern Ind.
2443  Manasseh Stackhouse       =  -1.22      220  |   -0.63 2291 |   -0.59 2256 |   -3.96 1927 |  IU Indy
2444  Davis Kern                =  -1.22      254  |   +0.22 1441 |   -1.44 2917 |   +0.69 1478 |  South Dakota St.
2445  Ashton Walker             =  -1.22      309  |   -1.26 2773 |   +0.04 1572 |  -11.78 2615 |  Monmouth
2446  Landyn Colyer             =  -1.22      208  |   -1.25 2767 |   +0.03 1579 |   -7.25 2227 |  Middle Tenn.
2447  Isaiah Barganier          =  -1.22      124  |   -1.23 2754 |   +0.00 1613 |  -23.49 3081 |  Alabama St.
2448  Cooper Kesler             =  -1.22      325  |   -0.50 2148 |   -0.73 2400 |   -5.55 2078 |  Lafayette
2449  Ethan Duncan              =  -1.22      222  |   -0.43 2084 |   -0.79 2458 |   -5.91 2122 |  California Baptist
2450  Ryan Bewley               =  -1.23      167  |   -0.87 2494 |   -0.36 2009 |  -15.03 2806 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Jaylen Curry              =  -1.23      266  |   -0.79 2430 |   -0.44 2093 |   +4.66 1137 |  Virginia Tech
2452  Niko Abusara              =  -1.23      154  |   +0.07 1593 |   -1.30 2827 |   -7.95 2298 |  Dartmouth
2453  Sidi Gueye                =  -1.23      153  |   +0.52 1137 |   -1.75 3038 |   -1.83 1725 |  Santa Clara
2454  Dylan Rowe                =  -1.23      149  |   -0.13 1788 |   -1.11 2725 |  -10.28 2494 |  Missouri St.
2455  David Simon               =  -1.23      129  |   -0.63 2294 |   -0.60 2268 |  -18.35 2941 |  West Ga.
2456  Hayden Wood               =  -1.24      205  |   +0.11 1554 |   -1.35 2860 |  -12.37 2652 |  Jacksonville
2457  Kyle Marshall             =  -1.24      119  |   -0.80 2436 |   -0.44 2099 |  -17.38 2914 |  Bucknell
2458  Matthew Zobrist           =  -1.24      162  |   -0.39 2044 |   -0.85 2512 |   -5.52 2075 |  Belmont
2459  Christian Henry           =  -1.24      195  |   -0.72 2364 |   -0.52 2190 |   -4.98 2033 |  Kent St.
2460  Andre Ngomabie            =  -1.24      136  |   -0.73 2367 |   -0.52 2185 |   -8.30 2324 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  William Kassi             =  -1.24      138  |   +0.01 1660 |   -1.25 2800 |  -22.02 3055 |  Oakland
2462  Gage Howard               =  -1.24      144  |   -0.90 2515 |   -0.35 1990 |  -13.96 2754 |  Loyola Maryland
2463  Carl Parrish              =  -1.25      330  |   -0.04 1702 |   -1.20 2771 |   -8.36 2329 |  Presbyterian
2464  Mykolaus Ivanauskas       =  -1.25      125  |   -0.81 2452 |   -0.44 2091 |   -4.17 1949 |  NIU
2465  Mark Brown                =  -1.25      263  |   +0.09 1575 |   -1.34 2852 |  -10.24 2490 |  Utah Tech
2466  Taj Glover                =  -1.25       98  |   -0.88 2506 |   -0.37 2021 |  -15.57 2834 |  Sacramento St.
2467  Nehemiah Turner           =  -1.25      125  |   -0.87 2500 |   -0.38 2032 |  -14.80 2793 |  Jacksonville
2468  Tycen McDaniels           =  -1.25      205  |   -0.74 2380 |   -0.51 2176 |   -7.48 2253 |  UT Arlington
2469  Nedas Cholevinskas        =  -1.25       90  |   -0.53 2192 |   -0.72 2391 |  -12.17 2634 |  Quinnipiac
2470  Dylan Godfrey             =  -1.26      243  |   -0.28 1924 |   -0.98 2634 |   -5.19 2055 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Hunter Vaughn             =  -1.26      175  |   -1.20 2735 |   -0.06 1683 |   -9.15 2392 |  Western Ill.
2472  Naas Cunningham           =  -1.26      253  |   -0.49 2134 |   -0.78 2444 |   -7.71 2276 |  Jacksonville St.
2473  Cameron Wallace           =  -1.26      262  |   -0.01 1681 |   -1.26 2802 |   -7.89 2293 |  Southern Miss.
2474  Richie Rosa               =  -1.26      149  |   -1.33 2824 |   +0.06 1538 |  -18.46 2947 |  Rider
2475  Jonny Jordan Jr.          =  -1.27      280  |   -0.60 2258 |   -0.67 2334 |  -11.13 2572 |  Omaha
2476  Kaleb Siler               =  -1.27      191  |   -1.41 2865 |   +0.13 1468 |   -7.11 2216 |  Middle Tenn.
2477  Steele Venters            =  -1.28      252  |   +0.52 1128 |   -1.80 3055 |   -0.40 1585 |  Washington
2478  ArDarius Grayson          =  -1.28      270  |   +0.38 1292 |   -1.65 3009 |  -14.33 2770 |  Weber St.
2479  Jerry Guerrero            =  -1.28      131  |   +0.20 1465 |   -1.47 2933 |  -15.09 2810 |  Canisius
2480  Leo Beath                 =  -1.28      259  |   +0.03 1644 |   -1.31 2830 |   -8.06 2308 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Andre Mills               =  -1.28      228  |   -0.64 2298 |   -0.64 2306 |   +1.93 1388 |  Maryland
2482  Nasir Muhammad            =  -1.28      301  |   -1.23 2755 |   -0.05 1677 |   -4.38 1973 |  Delaware St.
2483  Nasir Mann                =  -1.29      450  |   +1.17  594 |   -2.46 3167 |   -7.48 2252 |  Queens (NC)
2484  Braden Housley            =  -1.29      230  |   -0.37 2023 |   -0.92 2589 |   -3.61 1897 |  Utah Valley
2485  Treysen Eaglestaff        =  -1.29      200  |   -0.05 1715 |   -1.24 2791 |   -9.44 2425 |  UC San Diego
2486  Jordan Gabriel            =  -1.29      207  |   -1.03 2616 |   -0.27 1910 |   -5.02 2036 |  Marist
2487  Robert Davis Jr.          =  -1.30      222  |   +0.08 1592 |   -1.37 2873 |   -9.81 2459 |  Troy
2488  Ja'Caiden Cone            =  -1.30      100  |   -0.64 2302 |   -0.66 2323 |  -11.26 2580 |  South Carolina St.
2489  Josh Scott                =  -1.30      218  |   -0.57 2224 |   -0.73 2407 |  -11.31 2583 |  Lipscomb
2490  Bryan Ndjonga             =  -1.30      248  |   -0.80 2445 |   -0.50 2170 |   -0.48 1597 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Rich Brisco               =  -1.31      290  |   -1.06 2642 |   -0.25 1893 |  -16.09 2864 |  Rider
2492  Iverson King              =  -1.31      156  |   -0.33 1983 |   -0.97 2624 |  -10.85 2545 |  Presbyterian
2493  Kenyon Goodin             =  -1.31      294  |   -1.01 2597 |   -0.31 1952 |   -9.54 2429 |  Bellarmine
2494  Zion Wilburn              =  -1.31      126  |   -0.63 2293 |   -0.68 2350 |   -2.33 1775 |  Georgia St.
2495  Torrey Brooks Jr          =  -1.31      234  |   -0.43 2085 |   -0.88 2541 |  -11.00 2559 |  Monmouth
2496  Isaiah Vick               =  -1.31      245  |   -1.64 2986 |   +0.32 1236 |  -10.61 2516 |  Northwestern St.
2497  Daeshun Ruffin            =  -1.32      186  |   -1.91 3072 |   +0.59  959 |  -24.78 3104 |  Jackson St.
2498  Wilguens Junior Exacte    =  -1.32      329  |   -0.87 2497 |   -0.45 2107 |  -10.48 2507 |  Mount St. Mary's
2499  Chamberlain Burgess       =  -1.32      208  |   -1.44 2885 |   +0.12 1480 |  -14.23 2765 |  Weber St.
2500  Rokas Zilys               =  -1.33      185  |   -0.10 1767 |   -1.22 2782 |   -5.12 2044 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Omer Hamama               =  -1.33      145  |   -0.59 2245 |   -0.74 2413 |  -12.38 2653 |  Eastern Ky.
2502  Zoumana Traore            =  -1.33      253  |   -2.82 3173 |   +1.49  305 |   -7.86 2288 |  New Haven
2503  Fidel Rotta               =  -1.34      217  |   -0.24 1893 |   -1.10 2714 |   -8.85 2367 |  Niagara
2504  Aidan Losiewicz           =  -1.34      132  |   -0.16 1827 |   -1.17 2758 |  -10.23 2489 |  New Haven
2505  Derek Edmond              =  -1.34      323  |   -1.48 2906 |   +0.14 1455 |   -7.05 2210 |  USC Upstate
2506  Erik Oliver-Bush          =  -1.34      264  |   -2.80 3172 |   +1.46  318 |   -6.85 2193 |  New Hampshire
2507  Mazi Mosley               =  -1.34      323  |   -0.89 2510 |   -0.45 2104 |   -1.92 1730 |  LMU (CA)
2508  Cam Lowe                  =  -1.34      276  |   +1.49  403 |   -2.83 3183 |   -9.26 2403 |  Wofford
2509  Kam Sanders               =  -1.35      346  |   +0.48 1172 |   -1.83 3060 |   -4.53 1985 |  Air Force
2510  Clayton Everett, Jr       =  -1.35      102  |   -1.13 2692 |   -0.21 1861 |  -12.20 2638 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Bobby Montgomery Jr.      =  -1.35      213  |   -1.85 3049 |   +0.50 1054 |   -7.15 2219 |  Binghamton
2512  Evan Morton               =  -1.35      234  |   -0.79 2432 |   -0.56 2222 |  -11.79 2616 |  UMBC
2513  Amont'e Allen-Johnson     =  -1.35      307  |   -0.28 1926 |   -1.07 2697 |   -7.41 2247 |  USC Upstate
2514  Courtney Wallace          =  -1.35      263  |   -1.45 2893 |   +0.10 1503 |   -7.94 2297 |  Yale
2515  Sebastian Hartmann        =  -1.35      249  |   -0.91 2527 |   -0.44 2098 |   -3.25 1861 |  Kansas City
2516  DeAndre Lewis             =  -1.35      162  |   -0.63 2290 |   -0.72 2398 |   -9.35 2412 |  Purdue Fort Wayne
2517  Ayuba Bryant Jr.          =  -1.36      225  |   -0.97 2568 |   -0.39 2046 |   -9.49 2426 |  North Florida
2518  Melvin Bell Jr.           =  -1.36      347  |   +0.49 1162 |   -1.85 3069 |   -9.28 2406 |  North Dakota St.
2519  Reece Robinson            =  -1.36      166  |   -0.26 1908 |   -1.10 2720 |   -5.64 2089 |  North Texas
2520  Truman Byrne              =  -1.36      234  |   -0.35 2003 |   -1.01 2655 |  -13.63 2726 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Devin Brown               =  -1.36      137  |   -1.58 2961 |   +0.22 1386 |  -13.13 2708 |  Alabama A&M
2522  Daquan Davis              =  -1.36      395  |   -1.22 2746 |   -0.15 1786 |  -12.70 2678 |  LIU
2523  Rylan Parsley             =  -1.37      118  |   -0.77 2413 |   -0.60 2265 |   -6.41 2161 |  Fresno St.
2524  Brandon Arnold            =  -1.37      118  |   -1.38 2845 |   +0.01 1604 |   -9.83 2462 |  Marist
2525  Always Wright             =  -1.37      135  |   +0.04 1618 |   -1.41 2897 |  -11.90 2621 |  UTRGV
2526  Villiam Garcia Adsten     =  -1.37      153  |   -1.94 3079 |   +0.57  982 |  -13.36 2712 |  Maine
2527  SIMMMARTEN.SAADI          =  -1.37      131  |   -0.24 1891 |   -1.13 2738 |  -13.49 2719 |  Central Ark.
2528  Lucas Scroggins           =  -1.37      162  |   -0.77 2414 |   -0.60 2272 |   -1.28 1665 |  UIC
2529  Jalen Harper              =  -1.37      104  |   -0.51 2166 |   -0.86 2526 |   +0.31 1534 |  Rhode Island
2530  Jamil Miller              =  -1.38      312  |   -0.96 2557 |   -0.42 2079 |  -11.99 2626 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Dani Pounds               =  -1.38      153  |   -1.75 3017 |   +0.37 1193 |  -12.94 2693 |  Louisiana
2532  Justin McCarter           =  -1.38      183  |   +0.03 1639 |   -1.41 2898 |  -10.14 2479 |  Eastern Ky.
2533  Kade Speckman             =  -1.38      104  |   -0.70 2352 |   -0.68 2352 |  -13.90 2748 |  Indiana St.
2534  Jinup Dobuol              =  -1.38      135  |   -1.84 3048 |   +0.46 1093 |  -15.73 2844 |  Monmouth
2535  Gus Etchison              =  -1.38      265  |   +0.07 1595 |   -1.46 2926 |   -5.37 2068 |  IU Indy
2536  Bryce Eaton               =  -1.38      258  |   -1.96 3081 |   +0.58  980 |   -8.50 2339 |  Saint Peter's
2537  PJ Farmer                 =  -1.38      195  |   +0.27 1386 |   -1.65 3010 |  -12.76 2680 |  Southeast Mo. St.
2538  Clem Edomwonyin           =  -1.39      193  |   -0.94 2546 |   -0.45 2111 |   -9.09 2390 |  Drexel
2539  Thomas Duchamp            =  -1.39      239  |   -1.27 2782 |   -0.12 1754 |  -12.11 2630 |  East Texas A&M
2540  Larry Hughes II           =  -1.39      222  |   -1.45 2895 |   +0.06 1537 |  -12.45 2656 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Tyler Weaver              =  -1.39      113  |   -0.72 2361 |   -0.68 2345 |   -8.22 2323 |  Utah Valley
2542  Thomas Ndong              =  -1.40      110  |   -0.25 1899 |   -1.15 2748 |   -2.97 1825 |  Saint Mary's (CA)
2543  Macarhy Morris            =  -1.40      298  |   -0.54 2197 |   -0.86 2518 |  -12.44 2655 |  Idaho St.
2544  Jordan Cain               =  -1.40      111  |   -1.90 3067 |   +0.50 1046 |  -13.84 2744 |  Western Ill.
2545  Thiago Sucatzky           =  -1.40      219  |   -0.00 1672 |   -1.40 2890 |  -22.90 3069 |  Stetson
2546  Max Frazier               =  -1.40      300  |   -1.42 2874 |   +0.02 1586 |  -11.73 2611 |  Hampton
2547  Willan Marie-Anais        =  -1.40      185  |   -0.71 2358 |   -0.69 2361 |   -8.04 2306 |  Abilene Christian
2548  Jordan Briggs             =  -1.40      185  |   -1.05 2636 |   -0.35 1998 |  -16.68 2892 |  Detroit Mercy
2549  Edir Ortiz                =  -1.40      206  |   -0.25 1900 |   -1.15 2750 |   -9.94 2469 |  Purdue Fort Wayne
2550  Rashaad Davis             =  -1.40      288  |   +0.24 1418 |   -1.64 3000 |  -14.37 2774 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Benjamin Thornbrue        =  -1.40      192  |   -1.05 2638 |   -0.35 2002 |   -8.77 2359 |  Bradley
2552  Nas Hart                  =  -1.40      227  |   -1.44 2883 |   +0.03 1575 |   -6.17 2139 |  Quinnipiac
2553  Chip Brunt                =  -1.41      100  |   -1.25 2762 |   -0.16 1802 |  -23.64 3085 |  Jackson St.
2554  Marcus Banks              =  -1.41      259  |   -0.55 2212 |   -0.85 2516 |   -8.17 2316 |  The Citadel
2555  Malik Olafioye            =  -1.41      154  |   -1.05 2631 |   -0.36 2012 |  -14.87 2795 |  Chicago St.
2556  Joshua Ingram             =  -1.41      244  |   -0.56 2219 |   -0.85 2510 |   -4.03 1934 |  Lehigh
2557  Reece Hagy                =  -1.42      100  |   -1.02 2614 |   -0.39 2050 |  -11.65 2605 |  IU Indy
2558  Jean Paul Ndong           =  -1.42      112  |   -0.92 2529 |   -0.50 2169 |  -16.39 2879 |  UMBC
2559  Makhi Myles               =  -1.42      145  |   +0.98  715 |   -2.39 3159 |  -24.75 3103 |  Stetson
2560  Deshawn Jean-Charles      =  -1.42      180  |   -0.55 2210 |   -0.87 2528 |  -14.70 2788 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Daivion Traylor           =  -1.42      238  |   -0.42 2067 |   -1.00 2646 |  -13.10 2705 |  Western Ill.
2562  Jayden Wright             =  -1.42      232  |   -0.50 2149 |   -0.92 2586 |  -16.57 2887 |  Eastern Ill.
2563  Max Green                 =  -1.42      247  |   -0.78 2417 |   -0.64 2311 |   -3.31 1866 |  Col. of Charleston
2564  Isaiah Alexander          =  -1.42      229  |   -0.45 2109 |   -0.97 2621 |   -7.89 2292 |  West Florida
2565  Logan Threatt             =  -1.42      141  |   -0.53 2188 |   -0.89 2555 |  -11.64 2604 |  Denver
2566  Jeremiah Hammond          =  -1.42      193  |   +0.12 1542 |   -1.55 2971 |  -13.07 2704 |  Northern Colo.
2567  Miles Goodman             =  -1.43      101  |   -0.76 2402 |   -0.67 2335 |  -12.19 2636 |  UT Arlington
2568  Spencer Elliott           =  -1.43      130  |   -1.11 2674 |   -0.32 1964 |   -3.65 1900 |  UNCW
2569  DJ Daniel                 =  -1.43      156  |   -0.76 2405 |   -0.68 2341 |  -13.47 2717 |  Gardner-Webb
2570  Joao Panzo                =  -1.43       95  |   -1.67 2999 |   +0.24 1354 |  -10.09 2476 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Daniil Glazkov            =  -1.44      113  |   -1.44 2888 |   +0.01 1606 |  -13.92 2752 |  Vermont
2572  Will Mortimore            =  -1.44      140  |   +0.04 1625 |   -1.48 2937 |   -8.21 2319 |  Col. of Charleston
2573  Ryan Abelman              =  -1.44      259  |   +0.80  869 |   -2.24 3135 |  -10.51 2509 |  Northern Ariz.
2574  Vophcy Prophete           =  -1.44      164  |   -0.49 2141 |   -0.95 2604 |  -13.44 2716 |  FDU
2575  Ahmed Nedal Abdelrahman   =  -1.44      185  |   -0.13 1794 |   -1.31 2833 |  -20.50 3008 |  Texas Southern
2576  Noah Amenhauser           =  -1.44      215  |   +0.35 1310 |   -1.80 3051 |  -10.65 2521 |  Long Beach St.
2577  Leandro Gysel             =  -1.45      256  |   -1.39 2854 |   -0.06 1679 |  -12.65 2676 |  Le Moyne
2578  Jaelyn Lee                =  -1.45      161  |   -0.15 1813 |   -1.30 2826 |  -23.14 3074 |  Prairie View
2579  Elton Smith               =  -1.45      110  |   -0.62 2271 |   -0.83 2494 |   -9.95 2470 |  ETSU
2580  Mikkel Tyne               =  -1.45      199  |   -0.33 1974 |   -1.12 2736 |   -7.03 2208 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Miikka Muurinen           =  -1.45      202  |   -0.21 1862 |   -1.25 2796 |   +5.62 1039 |  Arkansas
2582  Carson Smith              =  -1.45      111  |   +0.41 1260 |   -1.86 3071 |  -16.33 2877 |  North Dakota St.
2583  Jon Mani                  =  -1.45      272  |   -1.51 2928 |   +0.06 1543 |  -11.14 2574 |  UNC Greensboro
2584  Darius Kane               =  -1.46      246  |   -1.17 2719 |   -0.29 1932 |  -17.08 2905 |  N.C. Central
2585  Antonio Shannon           =  -1.46      220  |   -0.06 1724 |   -1.39 2886 |   -8.62 2349 |  Grambling
2586  Robert Hinton             =  -1.46      284  |   -0.66 2315 |   -0.79 2459 |  -10.83 2540 |  Harvard
2587  Zach Matulu               =  -1.46      271  |   -0.51 2162 |   -0.95 2607 |   -9.31 2409 |  UAlbany
2588  Noah Collier              =  -1.46      267  |   -0.22 1873 |   -1.24 2794 |   -5.26 2059 |  La Salle
2589  Miles Klapper             =  -1.46      299  |   +0.10 1564 |   -1.56 2977 |   -5.98 2127 |  Idaho
2590  Vasean Allette            =  -1.46      231  |   -1.03 2619 |   -0.43 2087 |  -14.06 2757 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Josh Akpovwa              =  -1.46      115  |   -1.42 2877 |   -0.04 1655 |  -26.36 3123 |  Texas Southern
2592  Declan Ryan               =  -1.46      105  |   -1.00 2594 |   -0.46 2121 |  -15.54 2833 |  Holy Cross
2593  Jerry Ashley Jr.          =  -1.47      252  |   -0.93 2537 |   -0.54 2207 |   -9.64 2437 |  Navy
2594  Assane Mbaye              =  -1.47      156  |   -1.68 3002 |   +0.21 1391 |  -23.62 3084 |  Florida A&M
2595  Trey Moss                 =  -1.47      201  |   +0.08 1580 |   -1.55 2973 |   -7.28 2231 |  La Salle
2596  N'famara Dabo             =  -1.47      302  |   -1.00 2596 |   -0.46 2127 |   -4.38 1972 |  Brown
2597  Xander Wedlow             =  -1.47      128  |   -1.37 2841 |   -0.10 1723 |  -19.74 2986 |  Texas Southern
2598  Greyson Uelmen            =  -1.47      301  |   +0.45 1219 |   -1.92 3092 |   -9.40 2419 |  UNI
2599  Malachi Brown             =  -1.47      213  |   -1.22 2750 |   -0.25 1891 |  -12.27 2644 |  Western Caro.
2600  Daniel Thomas             =  -1.47      285  |   -0.66 2311 |   -0.82 2476 |   -9.38 2417 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Alex Kazanecki            =  -1.47      119  |   -1.02 2608 |   -0.46 2117 |   -7.71 2277 |  Delaware
2602  Karmani Gregory           =  -1.48      304  |   -1.27 2781 |   -0.21 1857 |   -5.27 2060 |  Indiana St.
2603  Jermaurhiyun Anderson     =  -1.48      103  |   -1.57 2960 |   +0.09 1509 |  -13.64 2728 |  UNC Asheville
2604  Langston Hackworth        =  -1.48      102  |   -0.63 2286 |   -0.85 2517 |  -16.32 2876 |  Presbyterian
2605  Maguire Mitchell          =  -1.49      302  |   -1.72 3013 |   +0.24 1360 |   -6.36 2158 |  Indiana St.
2606  Ladji Dembele             =  -1.49      182  |   +0.08 1582 |   -1.57 2980 |   -9.77 2454 |  Washington St.
2607  Ashton Williamson         =  -1.49      135  |   -0.83 2463 |   -0.66 2327 |  -12.94 2692 |  Purdue Fort Wayne
2608  Caleb McAbee              =  -1.49      100  |   -0.90 2519 |   -0.59 2258 |  -14.92 2799 |  Campbell
2609  Jaelon Germany            =  -1.49      284  |   -1.35 2833 |   -0.15 1789 |  -10.83 2541 |  Holy Cross
2610  Ebenezer Ogoh             =  -1.49       96  |   -0.72 2366 |   -0.77 2440 |  -24.94 3107 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Griffin Barrouk           =  -1.50      320  |   +1.12  622 |   -2.62 3174 |   -4.61 1997 |  Sacred Heart
2612  Alex Bruskotter           =  -1.50      149  |   -1.48 2909 |   -0.02 1631 |  -15.08 2809 |  Cleveland St.
2613  Jalen Kampen              =  -1.50      197  |   -0.32 1964 |   -1.19 2764 |  -10.97 2555 |  Central Mich.
2614  Zion Stanford             =  -1.50      287  |   -0.81 2453 |   -0.69 2362 |   +1.82 1399 |  Towson
2615  Ziyade Ndancky            =  -1.50      210  |   -0.58 2241 |   -0.92 2585 |  -18.09 2932 |  ULM
2616  Cole Kirouac              =  -1.51      137  |   -1.42 2870 |   -0.08 1710 |   -4.05 1936 |  Georgia Tech
2617  Carl Thompson III         =  -1.51      172  |   -0.86 2484 |   -0.65 2316 |  -10.05 2475 |  Purdue Fort Wayne
2618  Corey Caulker             =  -1.51      243  |   -0.76 2404 |   -0.75 2424 |   -4.62 1998 |  FIU
2619  Davee Flowers             =  -1.51      166  |   -0.20 1854 |   -1.31 2832 |  -15.64 2837 |  Western Ill.
2620  Joven Dulay               =  -1.51      128  |   +0.33 1330 |   -1.85 3066 |  -14.23 2764 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Marcus Eaves              =  -1.51      184  |   +0.47 1184 |   -1.99 3101 |  -15.25 2819 |  Southeast Mo. St.
2622  Arius Alijosius           =  -1.51      256  |   -1.94 3078 |   +0.42 1130 |  -11.09 2568 |  Holy Cross
2623  Doyel Cockrill III        =  -1.52      272  |   -0.80 2441 |   -0.72 2388 |  -12.61 2667 |  Nicholls
2624  Dalman Alexander          =  -1.52      197  |   -0.83 2466 |   -0.68 2354 |  -11.10 2570 |  Morehead St.
2625  John Broom                =  -1.52      322  |   +1.40  451 |   -2.92 3186 |   -4.70 2006 |  Vermont
2626  Nasir Whitlock            =  -1.52      247  |   -1.05 2630 |   -0.47 2142 |   -1.46 1688 |  Georgia Tech
2627  Lyndell Buckingham Jr.    =  -1.52      130  |   -0.45 2108 |   -1.07 2696 |  -19.58 2980 |  Jacksonville
2628  Delang Muon               =  -1.52      215  |   -1.10 2672 |   -0.42 2075 |   -1.23 1656 |  Arkansas St.
2629  Jaylen Peterson           =  -1.52      323  |   -0.85 2477 |   -0.67 2337 |   -9.76 2451 |  Presbyterian
2630  Josiah Davis              =  -1.52      298  |   -0.99 2587 |   -0.53 2198 |   -5.74 2104 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Max Iversen               =  -1.53      386  |   +0.91  777 |   -2.44 3164 |   -8.88 2373 |  North Dakota St.
2632  Sean Griffin              =  -1.53      143  |   -0.81 2449 |   -0.72 2397 |  -13.50 2721 |  Navy
2633  EJ Smith                  =  -1.53      140  |   -0.00 1671 |   -1.53 2964 |  -14.36 2771 |  Presbyterian
2634  Matar Diop                =  -1.54       96  |   -1.10 2670 |   -0.44 2097 |  -21.36 3034 |  Lindenwood
2635  Garrett Shoemaker         =  -1.54      264  |   +0.33 1332 |   -1.87 3075 |  -13.75 2735 |  Southeastern La.
2636  Mason Blackwood           =  -1.54      142  |   -0.56 2220 |   -0.98 2627 |   -5.86 2118 |  St. Bonaventure
2637  Levi Beckwith             =  -1.54      198  |   -1.12 2685 |   -0.43 2083 |  -23.85 3087 |  UMES
2638  Yanis Ndjonga             =  -1.54      279  |   -0.79 2431 |   -0.75 2422 |  -12.34 2650 |  Southeastern La.
2639  Parby Kabamba             =  -1.55      109  |   -0.64 2304 |   -0.90 2561 |  -13.66 2729 |  Radford
2640  Makai Kvamme              =  -1.55      356  |   -0.48 2129 |   -1.07 2695 |  -10.79 2534 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Luke Hunger               =  -1.55      200  |   -0.18 1841 |   -1.37 2872 |   +1.00 1450 |  Boston College
2642  Mike Evbagharu            =  -1.55      215  |   +0.30 1354 |   -1.86 3070 |  -16.40 2881 |  North Ala.
2643  Cameron Simpson           =  -1.56      129  |   -0.71 2357 |   -0.85 2505 |  -17.97 2929 |  Nicholls
2644  Mobi Ikegwuruka           =  -1.56      150  |   -0.50 2152 |   -1.06 2690 |  -11.10 2569 |  Troy
2645  O'Marion Harvey           =  -1.56      141  |   -0.43 2081 |   -1.13 2741 |  -16.22 2873 |  Monmouth
2646  Tom Beattie               =  -1.56      183  |   -0.04 1704 |   -1.52 2956 |   -9.78 2455 |  UC San Diego
2647  Camarion Bead             =  -1.57       94  |   -0.95 2551 |   -0.62 2289 |  -18.29 2939 |  Central Ark.
2648  K'Jei Parker              =  -1.57      160  |   -1.61 2980 |   +0.04 1568 |   -9.23 2401 |  Ball St.
2649  Darrion Baker             =  -1.57      180  |   -1.31 2811 |   -0.27 1909 |  -10.45 2503 |  SIUE
2650  John Awoke                =  -1.57      156  |   +0.08 1590 |   -1.65 3008 |  -11.27 2581 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Andrija Radojevic         =  -1.57      110  |   -0.39 2045 |   -1.19 2765 |  -12.94 2694 |  North Dakota
2652  Jace Posey                =  -1.58      267  |   +0.20 1467 |   -1.77 3045 |   -8.16 2315 |  UTRGV
2653  Diego Roman               =  -1.58      192  |   -1.29 2794 |   -0.29 1933 |   -4.00 1931 |  South Alabama
2654  Trey Pettigrew            =  -1.58      133  |   -1.72 3011 |   +0.14 1464 |  -17.20 2910 |  Morgan St.
2655  EJ King                   =  -1.58       99  |   -0.38 2039 |   -1.20 2768 |  -18.38 2944 |  North Ala.
2656  Jamari Piercy             =  -1.59      219  |   -1.87 3056 |   +0.29 1294 |  -17.75 2926 |  Coppin St.
2657  Stephen Osei              =  -1.59      108  |   -0.92 2530 |   -0.67 2333 |  -21.12 3027 |  Monmouth
2658  Trey Simmons              =  -1.60       92  |   -1.27 2783 |   -0.33 1969 |   -8.56 2343 |  Bowling Green
2659  Jasir Rencher             =  -1.61       97  |   -1.11 2678 |   -0.50 2171 |   -8.10 2309 |  Washington
2660  Chuck Hare                =  -1.62      161  |   -0.70 2348 |   -0.92 2580 |  -15.65 2838 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Josh Dixon                =  -1.62      188  |   -0.07 1734 |   -1.54 2970 |   -7.05 2211 |  Ga. Southern
2662  Tyrese Lacey              =  -1.62      206  |   -0.59 2248 |   -1.03 2670 |   -8.42 2330 |  Little Rock
2663  Justin Redmond            =  -1.62      237  |   -0.67 2323 |   -0.95 2605 |  -15.90 2851 |  West Ga.
2664  Christian Barnes          =  -1.62       95  |   -1.13 2697 |   -0.48 2150 |  -16.39 2880 |  South Carolina St.
2665  Gavin Welch               =  -1.62      295  |   -0.35 1996 |   -1.27 2811 |  -17.71 2924 |  Eastern Ill.
2666  Ryan Tolliver             =  -1.62      195  |   -0.78 2421 |   -0.83 2497 |  -11.91 2622 |  Northern Ky.
2667  Kyrell Shaw               =  -1.62      125  |   -0.42 2068 |   -1.20 2770 |  -15.07 2808 |  Morehead St.
2668  Ace Meeks                 =  -1.62      131  |   -1.59 2969 |   -0.03 1648 |   -6.11 2138 |  James Madison
2669  Cam Gillus                =  -1.62      369  |   -2.31 3137 |   +0.69  880 |   -4.20 1951 |  Howard
2670  Marcus Wilson             =  -1.62      222  |   -0.71 2359 |   -0.91 2573 |  -13.00 2698 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Josh Pickett              =  -1.62      252  |   -2.02 3092 |   +0.39 1157 |  -13.79 2740 |  LIU
2672  Wyatt Triestman           =  -1.62      148  |   -1.65 2990 |   +0.02 1585 |  -13.27 2709 |  Maine
2673  Will Fowler               =  -1.63      157  |   -1.62 2982 |   -0.01 1626 |  -14.47 2778 |  Canisius
2674  Lohan Stephane Djiya      =  -1.63      147  |   -1.40 2855 |   -0.23 1877 |  -19.06 2965 |  Chicago St.
2675  Leon Horner               =  -1.63      280  |   +0.79  885 |   -2.42 3163 |   -6.66 2178 |  Jacksonville St.
2676  Kyle Grill                =  -1.63      155  |   -1.76 3021 |   +0.13 1470 |   -8.54 2341 |  Bradley
2677  Yvens Paul                =  -1.64      168  |   -1.07 2657 |   -0.57 2231 |  -14.42 2776 |  Eastern Ky.
2678  Samu Adler                =  -1.64      221  |   -1.38 2846 |   -0.26 1904 |   -1.46 1689 |  Butler
2679  Ben Ndour                 =  -1.64      247  |   -2.63 3159 |   +0.98  613 |  -20.58 3013 |  Florida A&M
2680  Chris Tshibola            =  -1.64      221  |   -1.56 2948 |   -0.09 1714 |   -4.90 2023 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Mooda Gittens             =  -1.65      143  |   -0.60 2255 |   -1.05 2684 |  -10.87 2546 |  Sacred Heart
2682  Mekhi Fitts               =  -1.65      237  |   -1.44 2889 |   -0.21 1852 |  -10.64 2518 |  Grambling
2683  Jon Carroll               =  -1.65      299  |   -0.84 2469 |   -0.81 2470 |   -2.21 1762 |  Drake
2684  Dehrio McCaskill          =  -1.65      216  |   -0.96 2564 |   -0.69 2363 |  -10.21 2486 |  SIUE
2685  Jayden Williams           =  -1.65      322  |   -1.52 2932 |   -0.13 1768 |  -13.39 2714 |  Bucknell
2686  Landren Blocker           =  -1.66      147  |   -1.23 2752 |   -0.43 2088 |  -19.37 2974 |  Southeast Mo. St.
2687  Sebastian Robinson        =  -1.66      173  |   +0.63 1029 |   -2.29 3144 |  -13.49 2720 |  A&M-Corpus Christi
2688  Zavier Fitch              =  -1.66      197  |   -0.43 2086 |   -1.23 2784 |  -13.77 2737 |  UNC Greensboro
2689  Daylon Dickerson          =  -1.66      202  |   -0.34 1988 |   -1.33 2843 |  -10.36 2500 |  West Florida
2690  Jahki Howard              =  -1.67      274  |   +0.70  965 |   -2.37 3155 |  -13.01 2699 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Omer Suljanovic           =  -1.67      118  |   -0.15 1810 |   -1.52 2957 |   -4.45 1978 |  UC Davis
2692  Jacob Huggins             =  -1.67      186  |   -0.66 2313 |   -1.01 2652 |   -6.30 2152 |  Princeton
2693  Jordan Mathews            =  -1.67      143  |   -1.04 2627 |   -0.63 2296 |  -13.95 2753 |  Saint Peter's
2694  Danny Young               =  -1.68      201  |   -1.57 2959 |   -0.10 1733 |   -9.58 2432 |  New Haven
2695  Cameron McNamee           =  -1.68      206  |   +0.66 1000 |   -2.34 3153 |   -6.79 2187 |  Dartmouth
2696  Kam Martin                =  -1.68      333  |   -0.60 2257 |   -1.08 2702 |   -8.02 2305 |  Denver
2697  Antoine Shannon           =  -1.68      130  |   -1.33 2826 |   -0.35 1999 |  -15.33 2821 |  Grambling
2698  Hugo Tidare               =  -1.68      232  |   -0.41 2063 |   -1.27 2810 |  -12.52 2664 |  Lipscomb
2699  Yesan Warren              =  -1.68      118  |   -1.13 2695 |   -0.55 2218 |  -15.19 2815 |  Southern Ind.
2700  Martins Kilups            =  -1.69      123  |   -0.23 1879 |   -1.46 2927 |  -15.70 2841 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Chris Lockett Jr.         =  -1.69      353  |   -0.40 2054 |   -1.29 2823 |   -6.59 2170 |  Jacksonville St.
2702  Cal Furnish               =  -1.69      236  |   -0.76 2400 |   -0.93 2593 |   -9.09 2389 |  Oral Roberts
2703  Robert Cowherd            =  -1.69      196  |   -0.23 1880 |   -1.46 2928 |  -20.78 3019 |  ULM
2704  Ayomi Odetoyinbo          =  -1.70       93  |   -1.82 3037 |   +0.12 1477 |  -18.21 2936 |  Colgate
2705  All Wright                =  -1.70      339  |   -0.74 2386 |   -0.96 2610 |   -2.51 1793 |  LMU (CA)
2706  Collin Tanner             =  -1.70      108  |   -1.25 2771 |   -0.44 2102 |   -8.13 2312 |  Richmond
2707  Ty Tabales                =  -1.70      203  |   -0.62 2281 |   -1.08 2705 |  -12.25 2642 |  Bryant
2708  Gustav Knudsen            =  -1.71      307  |   -1.52 2931 |   -0.19 1822 |   -0.52 1603 |  San Francisco
2709  Will Shortt               =  -1.71      171  |   -0.92 2532 |   -0.79 2455 |  -13.33 2711 |  Northern Ky.
2710  Jaden Schutt              =  -1.71      351  |   -1.20 2729 |   -0.51 2183 |   -5.92 2123 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Campbell Blogg            =  -1.71       96  |   -2.30 3136 |   +0.59  972 |  -20.67 3016 |  Northern Colo.
2712  Ethan Connery             =  -1.71      203  |   +0.10 1569 |   -1.81 3056 |  -12.29 2647 |  William & Mary
2713  Seth Brown                =  -1.71      264  |   -1.11 2675 |   -0.61 2280 |  -16.28 2875 |  Gardner-Webb
2714  Elijah Kelly              =  -1.72      191  |   -1.64 2988 |   -0.08 1699 |   -7.46 2249 |  Longwood
2715  Thomas Zorbas             =  -1.72      106  |   -0.79 2429 |   -0.93 2592 |  -16.00 2856 |  Oral Roberts
2716  Keon Mitchell             =  -1.72      145  |   -1.25 2769 |   -0.47 2137 |  -21.82 3046 |  Norfolk St.
2717  Yakhya Diop               =  -1.72      248  |   -1.39 2851 |   -0.34 1983 |  -10.80 2537 |  Mount St. Mary's
2718  KyeRon Lindsay-Martin     =  -1.73      126  |   +0.15 1507 |   -1.88 3080 |  -10.65 2520 |  UAB
2719  Christian Matos           =  -1.73      125  |   -0.35 2004 |   -1.38 2876 |   -8.10 2311 |  Chattanooga
2720  Jordan Blair              =  -1.73      112  |   -1.60 2970 |   -0.14 1769 |  -16.15 2870 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Casey Jones               =  -1.74      130  |   -1.15 2707 |   -0.59 2254 |  -11.60 2599 |  Washington St.
2722  Niko Bundalo              =  -1.74      170  |   -1.08 2661 |   -0.66 2324 |  -11.83 2618 |  UT Arlington
2723  Sublime Gbiegba           =  -1.74      181  |   -0.30 1949 |   -1.45 2921 |  -11.63 2602 |  Vermont
2724  Jalen Calloway            =  -1.74      251  |   -0.47 2117 |   -1.28 2817 |  -16.44 2884 |  Eastern Ill.
2725  Isaac Ondekane            =  -1.75      201  |   -0.33 1980 |   -1.41 2900 |  -15.30 2820 |  Omaha
2726  Je'kel Cotton             =  -1.75      111  |   +0.13 1538 |   -1.88 3078 |  -20.79 3020 |  Detroit Mercy
2727  Jayden Joseph             =  -1.75      154  |   -1.35 2834 |   -0.41 2061 |  -21.60 3042 |  Florida A&M
2728  Josh Ibukunoluwa          =  -1.76      119  |   -2.05 3098 |   +0.29 1287 |  -13.91 2751 |  Bradley
2729  Jalyn Patterson           =  -1.76      309  |   -2.09 3102 |   +0.34 1223 |   -8.80 2364 |  USC Upstate
2730  David Castillo            =  -1.76      264  |   -0.40 2051 |   -1.36 2865 |   -0.47 1595 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Halon Rawlins             =  -1.76      240  |   -1.29 2804 |   -0.47 2133 |   -3.00 1830 |  Fairfield
2732  Dylan Anderson            =  -1.76      100  |   -1.05 2632 |   -0.71 2380 |  -22.40 3063 |  Northern Ariz.
2733  Tamaje Izuagbe            =  -1.76      151  |   -0.21 1869 |   -1.55 2972 |   -9.28 2408 |  Purdue Fort Wayne
2734  Alex Chaikin              =  -1.77      174  |   +0.87  812 |   -2.64 3175 |  -12.64 2674 |  UC San Diego
2735  Ky Pernell                =  -1.78      110  |   -0.08 1745 |   -1.70 3022 |   -0.01 1561 |  Texas St.
2736  Connor Dick               =  -1.78       99  |   -1.46 2898 |   -0.32 1959 |  -22.69 3068 |  Montana
2737  James Evans Jr.           =  -1.78       96  |   -1.80 3031 |   +0.03 1582 |  -16.11 2866 |  UC Riverside
2738  Jah'Likai King            =  -1.78      315  |   +0.47 1193 |   -2.25 3137 |   -7.18 2222 |  Little Rock
2739  Brady Kennison            =  -1.78       90  |   -0.26 1916 |   -1.52 2955 |  -16.93 2899 |  Idaho
2740  Fontaine Williams, Jr.    =  -1.78      296  |   -1.05 2640 |   -0.73 2404 |  -14.71 2789 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Saxby Sunderland          =  -1.78      227  |   -0.76 2403 |   -1.03 2668 |  -23.81 3086 |  Alcorn
2742  Jasteven Walker           =  -1.79      108  |   -1.08 2660 |   -0.71 2377 |  -27.86 3137 |  Alabama St.
2743  Jaxon Olvera              =  -1.79      314  |   -0.69 2340 |   -1.10 2715 |   -7.88 2290 |  Portland
2744  Andrej Shoshkikj          =  -1.79      192  |   -0.42 2076 |   -1.36 2866 |   +1.43 1419 |  South Fla.
2745  Max Gaspa                 =  -1.79      204  |   -1.43 2879 |   -0.36 2011 |   -8.45 2332 |  Bradley
2746  Ace Talbert               =  -1.79      208  |   -0.93 2541 |   -0.86 2521 |  -16.55 2886 |  Gardner-Webb
2747  Dionte Neal               =  -1.80      304  |   -0.39 2047 |   -1.41 2895 |  -10.93 2552 |  UNC Greensboro
2748  Clarence Payia            =  -1.80      106  |   -0.83 2461 |   -0.97 2622 |  -16.24 2874 |  Green Bay
2749  Andrew Crawford           =  -1.80      240  |   -1.21 2744 |   -0.59 2255 |  -13.56 2724 |  Northern Colo.
2750  D'Andre Harrison          =  -1.80      207  |   -1.11 2676 |   -0.70 2370 |  -15.09 2811 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Dylan Warlick             =  -1.81      351  |   -0.41 2060 |   -1.40 2889 |  -15.46 2827 |  Weber St.
2752  Eltramon Smith            =  -1.81      385  |   -0.39 2048 |   -1.42 2901 |   -4.49 1980 |  Ga. Southern
2753  Ben Eisendrath            =  -1.81      260  |   -1.14 2698 |   -0.67 2338 |  -11.51 2593 |  Harvard
2754  Jayden Thomas             =  -1.81      165  |   -0.31 1959 |   -1.50 2949 |  -21.24 3031 |  UIW
2755  Gianni Cobb               =  -1.81      249  |   -1.82 3036 |   +0.00 1612 |   -9.80 2458 |  SIUE
2756  Tameron Ferguson          =  -1.81      343  |   -0.07 1733 |   -1.74 3036 |   +1.35 1429 |  Arkansas St.
2757  Akira Jacobs              =  -1.81      217  |   -0.49 2133 |   -1.33 2844 |   -1.75 1719 |  Fordham
2758  Aleksa Ristic             =  -1.82      162  |   -0.51 2167 |   -1.30 2828 |   -9.53 2428 |  Belmont
2759  Greg Grays Jr.            =  -1.82      120  |   -0.86 2487 |   -0.96 2612 |  -21.14 3029 |  Detroit Mercy
2760  Atuka Bakhtadze           =  -1.82      195  |   -0.51 2159 |   -1.32 2838 |   -5.61 2086 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Xavier Spencer            =  -1.82      267  |   -1.59 2968 |   -0.23 1875 |  -10.66 2523 |  Lindenwood
2762  Gavin Griffiths           =  -1.83      290  |   -0.12 1782 |   -1.71 3026 |   -6.09 2135 |  Temple
2763  Wyatt Nausadis            =  -1.83      235  |   -1.29 2795 |   -0.54 2204 |   -7.67 2272 |  American
2764  Jaden Zimmerman           =  -1.83      153  |   -0.26 1914 |   -1.57 2979 |   -2.42 1787 |  Grand Canyon
2765  Christian Winborne        =  -1.83      199  |   -0.61 2269 |   -1.22 2780 |  -12.42 2654 |  Nicholls
2766  Marcus Hall               =  -1.83      350  |   -0.07 1737 |   -1.76 3042 |   -7.35 2242 |  Green Bay
2767  D'Aundre Samuels          =  -1.84      189  |   -0.49 2140 |   -1.35 2859 |   -5.11 2042 |  Houston Christian
2768  Cam Ryans                 =  -1.84      255  |   -1.24 2759 |   -0.60 2275 |  -10.67 2525 |  Austin Peay
2769  Haki Muhammad II          =  -1.84       91  |   -0.56 2217 |   -1.29 2819 |  -26.93 3129 |  Southeastern La.
2770  Maxime Carrio             =  -1.84      107  |   -1.21 2739 |   -0.64 2302 |  -17.91 2928 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Isaiah Dorceus            =  -1.85      159  |   -1.28 2788 |   -0.57 2235 |  -18.85 2960 |  Milwaukee
2772  Malek Archie              =  -1.85      107  |   -0.91 2524 |   -0.94 2598 |  -23.12 3072 |  Lindenwood
2773  JaJuan Nicholls           =  -1.85      203  |   -1.44 2887 |   -0.41 2062 |  -15.39 2825 |  Southern Utah
2774  Rajan Roberts             =  -1.85      138  |   -0.57 2230 |   -1.28 2818 |   -4.13 1941 |  Valparaiso
2775  Lewis Walker              =  -1.86      143  |   +0.18 1484 |   -2.04 3107 |   -3.19 1852 |  UCF
2776  Xavier Abreu              =  -1.86      213  |   -0.34 1993 |   -1.52 2958 |   -6.24 2145 |  Col. of Charleston
2777  Jacob Wassler             =  -1.87      245  |   -0.09 1753 |   -1.78 3048 |  -11.76 2613 |  Bellarmine
2778  Cole Edelen               =  -1.87      140  |   -1.85 3051 |   -0.02 1640 |   -4.58 1993 |  Fairfield
2779  Justas Stonkus            =  -1.88      279  |   -0.58 2238 |   -1.30 2825 |   -7.32 2237 |  California Baptist
2780  Meechie White             =  -1.88      178  |   -1.01 2605 |   -0.86 2525 |   -9.67 2442 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  KJ Greene                 =  -1.88      371  |   -0.38 2043 |   -1.49 2942 |   -2.10 1750 |  Tulane
2782  Ezenwa Nwakamma           =  -1.88      168  |   -0.50 2154 |   -1.38 2877 |  -14.98 2803 |  LSU New Orleans
2783  Josh Smith                =  -1.88      137  |   -0.59 2251 |   -1.29 2821 |   -4.22 1956 |  Duquesne
2784  Anastasios Rozakeas       =  -1.88      151  |   -1.93 3075 |   +0.05 1560 |  -15.15 2812 |  Mount St. Mary's
2785  Ollie Engen               =  -1.89      432  |   -1.30 2807 |   -0.59 2261 |   -7.87 2289 |  UAlbany
2786  Jahni Summers             =  -1.89      312  |   -0.78 2416 |   -1.11 2729 |   -5.75 2105 |  South Dakota
2787  Ace Flagg                 =  -1.89      339  |   -1.56 2949 |   -0.34 1978 |  -10.50 2508 |  Maine
2788  Julius Gizzi              =  -1.89      161  |   -0.25 1904 |   -1.64 3002 |  -15.78 2847 |  Bellarmine
2789  Magnus Entenmann          =  -1.90      229  |   -0.42 2074 |   -1.47 2935 |  -24.56 3100 |  Stetson
2790  AJ Dixon                  =  -1.90       98  |   -0.78 2420 |   -1.12 2731 |  -13.48 2718 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Aaron Powell              =  -1.90      212  |   -1.86 3052 |   -0.04 1659 |  -15.87 2850 |  Weber St.
2792  Dan Civello               =  -1.90      126  |   -0.36 2016 |   -1.54 2969 |  -12.21 2639 |  Dartmouth
2793  Ryan Pettis               =  -1.90      151  |   -1.71 3008 |   -0.19 1836 |  -24.53 3098 |  Wagner
2794  Aaron Bliss               =  -1.90      108  |   -0.55 2214 |   -1.35 2861 |  -20.55 3011 |  Utah Tech
2795  Zion Pipkin               =  -1.91      237  |   -1.49 2910 |   -0.42 2073 |  -10.60 2514 |  Sam Houston
2796  Caleb Crawford            =  -1.91      191  |   -0.49 2139 |   -1.42 2902 |  -11.74 2612 |  Maine
2797  Adam Tokpah               =  -1.91      166  |   -2.33 3140 |   +0.42 1131 |  -26.40 3124 |  Alcorn
2798  Jalen StClair             =  -1.91      146  |   -1.53 2935 |   -0.39 2045 |  -11.22 2577 |  Delaware St.
2799  Kingston McKoy            =  -1.92      242  |   -1.45 2890 |   -0.47 2140 |   -9.60 2434 |  Colgate
2800  Stephaun Walker           =  -1.92      240  |   -1.14 2700 |   -0.78 2443 |   -9.88 2465 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Rayzhon Bergersen         =  -1.92      151  |   -1.43 2878 |   -0.49 2157 |   -0.84 1624 |  Boise St.
2802  Quaran McPherson          =  -1.93      183  |   -1.19 2728 |   -0.73 2406 |  -18.87 2961 |  ULM
2803  Iker Garmendia            =  -1.93      139  |   -1.82 3040 |   -0.10 1734 |  -14.97 2802 |  Elon
2804  Luke Soden                =  -1.93      273  |   +0.03 1637 |   -1.97 3098 |  -13.83 2742 |  Bucknell
2805  Phillip Tillman           =  -1.94      335  |   -1.49 2911 |   -0.45 2106 |  -19.22 2967 |  ULM
2806  Kaden Brown               =  -1.94      248  |   -2.32 3139 |   +0.38 1181 |  -11.64 2603 |  Southern Ind.
2807  Hunter Adam               =  -1.94      354  |   -0.54 2199 |   -1.40 2892 |   -7.69 2275 |  Portland
2808  Kevin McCarthy            =  -1.94      186  |   -0.16 1826 |   -1.78 3049 |  -14.37 2772 |  Army West Point
2809  Jeremy Nyakundi           =  -1.94      104  |   -1.52 2933 |   -0.42 2070 |  -35.09 3175 |  Ark.-Pine Bluff
2810  Duor Duor                 =  -1.94      236  |   -1.12 2688 |   -0.82 2485 |  -18.69 2956 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Elijah Crispin            =  -1.95      122  |   -2.12 3110 |   +0.17 1420 |  -20.58 3014 |  Bryant
2812  Cristian Sanon            =  -1.95      323  |   -1.10 2671 |   -0.85 2508 |  -16.96 2901 |  N.C. Central
2813  DaJohn Craig              =  -1.95      126  |   -1.25 2765 |   -0.70 2372 |  -15.37 2824 |  Coastal Carolina
2814  Trey Simpson              =  -1.96      134  |   -1.59 2966 |   -0.37 2028 |   -9.82 2461 |  Kennesaw St.
2815  Eddie Placer              =  -1.96      219  |   -0.47 2120 |   -1.49 2941 |  -10.98 2558 |  North Florida
2816  Dywane Chess              =  -1.96      263  |   -0.98 2583 |   -0.98 2630 |   -6.84 2192 |  Marist
2817  Abdou Khadre Kébé         =  -1.97      369  |   -1.27 2784 |   -0.70 2374 |  -11.04 2565 |  Mount St. Mary's
2818  Riley Fox                 =  -1.98      325  |   -1.46 2900 |   -0.51 2184 |   -9.21 2396 |  Yale
2819  Keith Richard             =  -1.98      298  |   -1.88 3058 |   -0.10 1731 |  -11.94 2624 |  Morgan St.
2820  Rocco Lamuno              =  -1.98      322  |   -1.21 2742 |   -0.77 2439 |  -13.71 2732 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Abdullah Amzil            =  -1.98      150  |   -1.51 2924 |   -0.48 2143 |  -17.65 2920 |  Loyola Maryland
2822  Max Ortega                =  -1.98      101  |   -1.61 2974 |   -0.38 2033 |  -21.76 3045 |  Loyola Maryland
2823  Tuscan Onuoha             =  -1.99      106  |   -1.71 3010 |   -0.27 1917 |  -29.09 3143 |  Florida A&M
2824  David Burnett             =  -1.99      302  |   -1.03 2615 |   -0.97 2619 |  -11.33 2584 |  Navy
2825  Jael Martin               =  -1.99      215  |   -1.01 2599 |   -0.98 2635 |   -8.63 2350 |  CSUN
2826  Brandon McCreesh          =  -2.00      330  |   -1.53 2941 |   -0.46 2126 |  -19.28 2972 |  UIW
2827  Damone King               =  -2.00      217  |   -0.41 2062 |   -1.59 2984 |  -12.10 2629 |  Eastern Ky.
2828  Andrew Nagy               =  -2.00      257  |   -0.14 1806 |   -1.86 3072 |  -13.12 2707 |  North Dakota St.
2829  Miles Webb                =  -2.00      251  |   -0.61 2267 |   -1.39 2885 |  -10.40 2502 |  USC Upstate
2830  Daniel Michelini-Jackson  =  -2.01      250  |   -0.75 2393 |   -1.26 2805 |  -11.38 2587 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Mason Porter-Brown        =  -2.01      165  |   -1.32 2822 |   -0.69 2358 |   -8.01 2302 |  Fla. Atlantic
2832  Jaden Vance               =  -2.01      135  |   -0.35 2000 |   -1.66 3015 |  -15.73 2843 |  UC San Diego
2833  Cam Estevez               =  -2.02      238  |   -1.91 3069 |   -0.11 1737 |  -23.50 3082 |  Wagner
2834  Anthony Igiede            =  -2.02      349  |   -0.09 1758 |   -1.93 3094 |   -8.59 2346 |  Southern Miss.
2835  Jamie Phillips Jr.        =  -2.02      280  |   +0.38 1291 |   -2.40 3161 |  -14.98 2804 |  Jacksonville
2836  Nasir Washington          =  -2.02       90  |   -1.16 2713 |   -0.86 2524 |  -30.24 3156 |  Rider
2837  Brock Scholl              =  -2.03      109  |   -1.05 2641 |   -0.98 2632 |  -22.07 3056 |  Omaha
2838  Jeromy Davis              =  -2.04      233  |   -0.69 2342 |   -1.34 2856 |   -7.67 2273 |  Ga. Southern
2839  Hunter Caldwell           =  -2.04      216  |   -0.56 2221 |   -1.48 2936 |  -14.09 2758 |  Northern Colo.
2840  Angel Montas Jr.          =  -2.04      273  |   -0.61 2268 |   -1.43 2908 |   -8.97 2382 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Mike Williams             =  -2.05      280  |   -2.19 3121 |   +0.14 1457 |  -23.46 3078 |  Jackson St.
2842  Qadir Martin              =  -2.05      168  |   -0.68 2325 |   -1.37 2870 |   -8.31 2326 |  Fairfield
2843  KJ Tenner                 =  -2.05      344  |   -0.54 2204 |   -1.51 2951 |   -7.33 2239 |  UTSA
2844  Marquintez Dixon          =  -2.06      131  |   -1.40 2862 |   -0.65 2319 |  -25.92 3118 |  Alabama St.
2845  Adam Boyd                 =  -2.06      213  |   -1.34 2831 |   -0.71 2385 |   -6.42 2163 |  Louisiana Tech
2846  Caleb Middleton           =  -2.06      146  |   -0.15 1817 |   -1.91 3091 |  -15.24 2818 |  Coastal Carolina
2847  Xinyi Li                  =  -2.07      108  |   -0.99 2584 |   -1.09 2706 |  -23.98 3090 |  LIU
2848  Cham Okey                 =  -2.07      238  |   -0.66 2312 |   -1.41 2896 |  -13.69 2731 |  LSU New Orleans
2849  Veniamin Abosi            =  -2.07      163  |   -2.41 3146 |   +0.34 1221 |   -4.43 1977 |  UC Davis
2850  Kaleb Myers               =  -2.07       96  |   -1.59 2964 |   -0.49 2154 |  -21.14 3030 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Joel Cwik                 =  -2.08      179  |   -1.32 2820 |   -0.75 2423 |  -20.90 3022 |  Winthrop
2852  Roman Miller              =  -2.08       97  |   -0.98 2572 |   -1.10 2722 |  -31.10 3159 |  Stetson
2853  Darren Williams           =  -2.08      241  |   -1.56 2947 |   -0.53 2193 |   -8.91 2378 |  FGCU
2854  Sean Morgan               =  -2.08      137  |   -0.60 2261 |   -1.48 2938 |  -29.09 3144 |  Stetson
2855  Emil Skytta               =  -2.09      142  |   -1.79 3027 |   -0.30 1939 |  -12.97 2695 |  Portland St.
2856  Trey Perry                =  -2.09      287  |   -1.67 2996 |   -0.42 2071 |  -10.31 2496 |  Coastal Carolina
2857  Andrej Acimovic           =  -2.09      195  |   -0.88 2505 |   -1.21 2773 |  -12.68 2677 |  Missouri St.
2858  Ta'Zir Smith              =  -2.09      276  |   -1.89 3062 |   -0.20 1844 |  -13.06 2702 |  Robert Morris
2859  Emmett Marquardt          =  -2.09      283  |   -1.51 2926 |   -0.59 2252 |  -14.05 2755 |  Eastern Wash.
2860  Jordan Wright             =  -2.11      101  |   -1.91 3071 |   -0.19 1834 |  -12.62 2670 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Fazl Oshodi               =  -2.11      162  |   -1.16 2716 |   -0.94 2601 |   -6.63 2174 |  Marshall
2862  Sean Blake                =  -2.11      252  |   -2.11 3107 |   +0.01 1609 |  -10.96 2554 |  Ball St.
2863  Jaylen Cross              =  -2.11      266  |   -1.05 2637 |   -1.06 2691 |   -9.59 2433 |  Coastal Carolina
2864  Ja'Corey Robinson         =  -2.11      213  |   -1.97 3084 |   -0.14 1776 |  -13.52 2723 |  Radford
2865  Riley Parker              =  -2.11      309  |   -1.42 2869 |   -0.69 2364 |   -9.05 2384 |  Portland
2866  Josh Baldwin              =  -2.12      202  |   -0.70 2349 |   -1.42 2903 |  -14.09 2759 |  William & Mary
2867  Miles Rose                =  -2.12      161  |   +0.49 1170 |   -2.61 3172 |  -11.07 2567 |  UAlbany
2868  Tre Norman                =  -2.12      327  |   -0.69 2343 |   -1.43 2909 |  -16.59 2888 |  Milwaukee
2869  Titas Sargiunas           =  -2.13      325  |   -0.76 2399 |   -1.37 2871 |  -11.17 2575 |  Lipscomb
2870  Deandre Jones             =  -2.14      147  |   -1.65 2989 |   -0.49 2159 |  -18.57 2950 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Gio Sanford               =  -2.14      197  |   -2.05 3099 |   -0.09 1717 |  -17.23 2912 |  Southeastern La.
2872  Cameron Johnson           =  -2.15      276  |   -2.04 3095 |   -0.11 1744 |  -15.81 2848 |  Mercyhurst
2873  Danilo Jovanovich         =  -2.15      370  |   +0.17 1492 |   -2.32 3145 |  -16.02 2858 |  Milwaukee
2874  Jess Esso Essis           =  -2.15      274  |   -1.57 2957 |   -0.58 2248 |  -13.38 2713 |  Cal Poly
2875  Jaylen Wharton            =  -2.15      127  |   -1.01 2606 |   -1.14 2744 |  -30.07 3153 |  Prairie View
2876  Dyllan Thompson           =  -2.15      155  |   -0.26 1909 |   -1.89 3083 |  -20.09 3001 |  Weber St.
2877  Nathan Amoran             =  -2.15      224  |   -1.75 3019 |   -0.40 2060 |  -14.89 2796 |  Idaho St.
2878  Chris Arias               =  -2.15      251  |   -0.43 2080 |   -1.73 3032 |  -10.18 2483 |  Wofford
2879  Jamyron Keller            =  -2.16      206  |   -1.44 2886 |   -0.72 2387 |  -12.99 2696 |  Louisiana
2880  Dylan Veillette           =  -2.16      110  |   -0.99 2588 |   -1.16 2756 |  -19.54 2979 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Raphel Laurent            =  -2.16      278  |   -1.34 2828 |   -0.83 2488 |  -11.35 2585 |  Central Conn. St.
2882  Austin Ball               =  -2.16      190  |   -1.25 2766 |   -0.91 2572 |  -13.90 2749 |  Eastern Ky.
2883  Roderick Williams Jr      =  -2.16      123  |   -0.84 2471 |   -1.32 2839 |  -11.95 2625 |  South Alabama
2884  Ahmad Torrence            =  -2.17      114  |   -1.69 3005 |   -0.48 2148 |  -23.24 3076 |  Norfolk St.
2885  Ty Bevins                 =  -2.18      303  |   -0.29 1945 |   -1.88 3081 |  -17.69 2922 |  Rider
2886  Semaj Carter              =  -2.18      103  |   -1.36 2838 |   -0.82 2477 |  -24.85 3105 |  Montana
2887  Christian Thompson        =  -2.18      100  |   -1.71 3007 |   -0.47 2141 |  -19.23 2969 |  Missouri St.
2888  Dom Clay                  =  -2.18      177  |   -2.23 3128 |   +0.05 1552 |  -14.44 2777 |  Lindenwood
2889  Will Gerdes               =  -2.18      124  |   -1.07 2654 |   -1.11 2730 |  -18.67 2954 |  UNI
2890  Caleb Cameron             =  -2.19      324  |   -0.89 2512 |   -1.29 2824 |  -25.72 3115 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Nick Richart              =  -2.19      137  |   -0.85 2474 |   -1.34 2858 |  -12.23 2641 |  California Baptist
2892  Christian Jones           =  -2.20      370  |   -0.82 2455 |   -1.38 2878 |   -4.54 1987 |  UMass Lowell
2893  Damien King               =  -2.20      189  |   -1.50 2919 |   -0.70 2376 |  -17.72 2925 |  Le Moyne
2894  Keziah Ekissi             =  -2.21      234  |   -1.00 2589 |   -1.21 2777 |   -7.62 2269 |  CSUN
2895  Kam Wylie                 =  -2.21      144  |   -1.26 2776 |   -0.95 2606 |  -23.22 3075 |  Rider
2896  Myles Parker              =  -2.22      152  |   -2.09 3101 |   -0.13 1763 |  -10.75 2530 |  Marist
2897  Raysean Johnson           =  -2.22      143  |   -1.54 2943 |   -0.68 2343 |  -18.64 2953 |  FDU
2898  Mark Lavrenov             =  -2.22      241  |   -1.98 3085 |   -0.25 1890 |  -12.12 2631 |  New Mexico St.
2899  Isaiah Coleman            =  -2.23      189  |   +0.04 1622 |   -2.27 3140 |  -10.57 2511 |  UTSA
2900  Latif Diouf               =  -2.24      207  |   -0.53 2184 |   -1.71 3027 |   -8.21 2321 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Davis Bynum               =  -2.24      149  |   -1.68 3001 |   -0.57 2229 |  -26.26 3121 |  Prairie View
2902  Jalen Carruth             =  -2.24      105  |   -0.13 1789 |   -2.11 3121 |  -19.22 2968 |  Alabama A&M
2903  Tyler Ringgold            =  -2.25      280  |   -0.16 1819 |   -2.09 3116 |   -4.31 1967 |  Tulane
2904  Kevin Stubblefield Jr     =  -2.25      204  |   -2.12 3108 |   -0.13 1765 |  -12.56 2666 |  Missouri St.
2905  Brett Wright              =  -2.26      191  |   -0.41 2061 |   -1.84 3064 |  -13.04 2700 |  Long Beach St.
2906  Jacob Daniels             =  -2.26      283  |   -0.56 2215 |   -1.71 3024 |   -9.38 2418 |  Wofford
2907  Josiah Dunham             =  -2.26      177  |   -1.38 2849 |   -0.88 2540 |  -16.70 2893 |  Southern Ind.
2908  Isaiah Griffin            =  -2.26      287  |   -1.12 2686 |   -1.14 2746 |  -22.99 3070 |  UMES
2909  Aris Rodriguez            =  -2.26      197  |   -1.37 2839 |   -0.90 2558 |  -14.94 2800 |  Utah Tech
2910  Rocco Awad                =  -2.27      230  |   -2.66 3165 |   +0.40 1148 |  -17.01 2903 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Seth Hubbard              =  -2.27      295  |   -0.93 2539 |   -1.34 2854 |  -13.43 2715 |  Hampton
2912  Jaden Smith               =  -2.27      145  |   -1.92 3073 |   -0.35 2000 |  -17.11 2906 |  Ball St.
2913  Anthony Breland           =  -2.27      184  |   -1.02 2609 |   -1.26 2803 |  -18.31 2940 |  Southern Utah
2914  Jack Sullivan             =  -2.28      259  |   -1.02 2612 |   -1.25 2801 |  -11.67 2606 |  Yale
2915  Jayden Moore              =  -2.28      194  |   -1.88 3060 |   -0.39 2052 |  -10.73 2529 |  North Dakota
2916  Jhace Johnson             =  -2.28      234  |   -1.75 3018 |   -0.53 2194 |  -13.68 2730 |  Central Conn. St.
2917  Brady Loughlin            =  -2.28      292  |   -1.42 2871 |   -0.86 2519 |   -6.44 2165 |  Brown
2918  Nassim Mashhour           =  -2.28      380  |   -0.10 1764 |   -2.18 3126 |  -19.98 2992 |  Oakland
2919  Marsai Mason              =  -2.29      211  |   -2.50 3152 |   +0.21 1388 |  -13.81 2741 |  Lindenwood
2920  Tanner Cuff               =  -2.29      176  |   -1.21 2743 |   -1.07 2699 |   -4.99 2034 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Mason Abittan             =  -2.29      294  |   -0.46 2112 |   -1.83 3061 |  -15.53 2831 |  Weber St.
2922  Sebastien Emenalo         =  -2.30      185  |   -1.40 2863 |   -0.90 2559 |  -17.52 2918 |  Loyola Maryland
2923  Jonas Zilinskas           =  -2.30      137  |   -0.94 2550 |   -1.36 2862 |  -13.87 2745 |  California Baptist
2924  Daniel Johnson            =  -2.30      230  |   -0.98 2577 |   -1.32 2841 |  -19.86 2988 |  Bethune-Cookman
2925  Darius Lopes              =  -2.30      310  |   -1.87 3055 |   -0.44 2094 |  -11.23 2578 |  Maine
2926  Kelcy Phipps              =  -2.31      239  |   -1.17 2723 |   -1.13 2739 |  -12.14 2632 |  UNC Asheville
2927  Sayed Sayed               =  -2.31      142  |   -2.65 3163 |   +0.34 1214 |  -24.55 3099 |  Texas Southern
2928  Baasil Saunders           =  -2.31      239  |   -2.15 3114 |   -0.16 1803 |  -19.94 2990 |  Coppin St.
2929  Julien Smith              =  -2.31      108  |   -2.93 3180 |   +0.62  936 |  -20.49 3006 |  Mount St. Mary's
2930  Ken Walker                =  -2.31      129  |   -0.86 2490 |   -1.45 2922 |  -16.99 2902 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Jalen Griffith            =  -2.32      161  |   -1.50 2918 |   -0.82 2478 |  -19.71 2983 |  Eastern Wash.
2932  Cayden Ward               =  -2.32      180  |   -0.41 2064 |   -1.90 3089 |  -18.76 2957 |  Cal Poly
2933  Camden Thompson           =  -2.32      213  |   -0.76 2408 |   -1.56 2975 |  -22.56 3065 |  Oakland
2934  Luke Jungers              =  -2.33      250  |   -1.57 2955 |   -0.76 2432 |   -7.37 2244 |  Iona
2935  Alfred Worrell Jr.        =  -2.33      332  |   -1.40 2859 |   -0.93 2594 |  -12.90 2691 |  Morgan St.
2936  Jakai Sanders             =  -2.33      209  |   -1.61 2973 |   -0.73 2399 |  -18.55 2949 |  Monmouth
2937  Dante Kearse              =  -2.34      209  |   -0.28 1927 |   -2.05 3112 |  -15.52 2830 |  Queens (NC)
2938  Jamias Ferere             =  -2.34      190  |   +0.41 1258 |   -2.75 3180 |  -20.00 2993 |  Gardner-Webb
2939  Favour Aire               =  -2.34      108  |   -1.66 2995 |   -0.68 2349 |  -30.71 3158 |  Coppin St.
2940  Petar Ivancic             =  -2.35      118  |   -1.73 3014 |   -0.62 2287 |  -10.13 2478 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  De'Undrae Perteete        =  -2.35      159  |   -1.53 2938 |   -0.82 2480 |  -14.58 2782 |  UC Riverside
2942  Kameron Tinsley           =  -2.35      289  |   -0.69 2338 |   -1.66 3012 |   -5.90 2120 |  IU Indy
2943  Jozohn Price              =  -2.36      128  |   -0.70 2350 |   -1.66 3013 |  -26.75 3127 |  N.C. Central
2944  Jaxson Whitaker           =  -2.36      294  |   +0.03 1638 |   -2.40 3160 |  -12.17 2633 |  Central Mich.
2945  Coen Collier              =  -2.38      165  |   -2.17 3119 |   -0.21 1854 |  -13.83 2743 |  USC Upstate
2946  Christian Valarezo        =  -2.38      149  |   -0.57 2222 |   -1.81 3057 |  -16.14 2869 |  West Florida
2947  Jamai Felt                =  -2.38      139  |   -1.41 2864 |   -0.98 2626 |  -14.67 2787 |  Little Rock
2948  Luke Kearney              =  -2.39      147  |   -0.45 2106 |   -1.94 3096 |  -16.64 2890 |  Portland St.
2949  Tybo Bailey               =  -2.39      197  |   -1.27 2787 |   -1.12 2732 |  -16.70 2894 |  Southeastern La.
2950  Kyle Morgan               =  -2.39      224  |   -0.87 2495 |   -1.52 2959 |  -15.98 2854 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  JJ Starling               =  -2.40      248  |   -1.49 2914 |   -0.91 2563 |   -8.85 2369 |  Buffalo
2952  Olavi Suutela             =  -2.40      135  |   -0.69 2335 |   -1.71 3025 |  -16.00 2857 |  UC San Diego
2953  Elijah Mitchell           =  -2.40      254  |   -1.52 2929 |   -0.89 2548 |  -23.47 3079 |  Prairie View
2954  Trey Brown                =  -2.41      288  |   -2.15 3115 |   -0.26 1901 |  -19.71 2984 |  N.C. Central
2955  Noah Limol                =  -2.41      129  |   -1.80 3028 |   -0.61 2285 |  -18.49 2948 |  Mount St. Mary's
2956  John Roland               =  -2.42      106  |   -0.98 2578 |   -1.44 2915 |  -23.13 3073 |  William & Mary
2957  Shay Stephens             =  -2.42      254  |   -0.98 2582 |   -1.44 2913 |  -15.37 2823 |  Western Ill.
2958  Sean Van Dorn Jr.         =  -2.42      105  |   -0.19 1850 |   -2.24 3134 |  -35.78 3179 |  Southern U.
2959  Spence Sims               =  -2.43      358  |   +0.04 1619 |   -2.48 3168 |  -12.20 2637 |  Winthrop
2960  Chol Machot               =  -2.45      125  |   -1.62 2984 |   -0.83 2490 |   -6.78 2185 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Royal Blue Smith          =  -2.45      122  |   -0.64 2295 |   -1.81 3058 |  -10.45 2504 |  Arkansas St.
2962  Deven Bates               =  -2.45       93  |   -1.17 2722 |   -1.28 2816 |  -18.92 2963 |  Louisiana Tech
2963  Jinwoo Kim                =  -2.45      335  |   -0.91 2526 |   -1.54 2968 |  -11.69 2607 |  Navy
2964  Jaiden Feroah             =  -2.45      323  |   -1.67 2997 |   -0.78 2451 |  -16.17 2871 |  Southern Utah
2965  John St. Germain III      =  -2.46      131  |   -2.27 3132 |   -0.19 1831 |  -20.52 3009 |  Holy Cross
2966  Justin Jones              =  -2.47      231  |   -2.31 3138 |   -0.16 1797 |  -20.06 2998 |  Norfolk St.
2967  Elijah Hernandez          =  -2.47      125  |   -1.84 3044 |   -0.63 2297 |  -41.26 3189 |  Ark.-Pine Bluff
2968  Zine Eddine Bedri         =  -2.48      148  |   -0.59 2247 |   -1.89 3082 |   -7.02 2207 |  San Jose St.
2969  Tyler Jones               =  -2.48      378  |   -2.29 3134 |   -0.19 1829 |   -9.63 2435 |  UAlbany
2970  Josiah Coleman            =  -2.48      290  |   -3.61 3192 |   +1.13  501 |   -9.81 2460 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Pearse McGuinn            =  -2.48      106  |   -0.23 1881 |   -2.25 3136 |  -25.73 3116 |  Stonehill
2972  Chase Dawson              =  -2.48      316  |   -0.55 2205 |   -1.93 3095 |  -10.57 2512 |  Morehead St.
2973  Quron Elliott             =  -2.48      249  |   -0.12 1779 |   -2.36 3154 |   -9.89 2467 |  Manhattan
2974  Jaylin Payne              =  -2.48      104  |   -1.59 2963 |   -0.89 2553 |  -14.15 2761 |  FIU
2975  Justyn Fernandez          =  -2.48      243  |   -1.51 2922 |   -0.98 2625 |   -5.59 2082 |  UAB
2976  U-Mier Graham             =  -2.48      317  |   -1.61 2979 |   -0.87 2532 |  -11.61 2600 |  UAlbany
2977  Ayden Carter              =  -2.49      224  |   -0.38 2036 |   -2.11 3120 |  -18.81 2958 |  Detroit Mercy
2978  Terrence Hampton Jr.      =  -2.50      159  |   -1.53 2939 |   -0.97 2618 |  -27.70 3135 |  Alabama St.
2979  Tai Hamilton              =  -2.50      108  |   -1.91 3068 |   -0.59 2259 |  -24.23 3095 |  Winthrop
2980  Brendan Johnson           =  -2.50      370  |   -1.56 2953 |   -0.94 2597 |  -18.82 2959 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Mike Loughnane            =  -2.50      369  |   -0.75 2390 |   -1.76 3041 |   -6.59 2171 |  Northeastern
2982  Manning Shareef           =  -2.51      179  |   -1.06 2648 |   -1.45 2924 |  -17.38 2915 |  Northern Colo.
2983  Nick Jones                =  -2.51      217  |   -0.86 2486 |   -1.65 3011 |  -16.12 2868 |  LSU New Orleans
2984  Darius Livingston         =  -2.52      322  |   -2.20 3122 |   -0.32 1961 |  -14.80 2792 |  Robert Morris
2985  Guzman Vasilic            =  -2.52      217  |   -0.87 2496 |   -1.65 3006 |  -16.41 2882 |  Cal Poly
2986  Jake Lemelman             =  -2.52      370  |   -0.91 2523 |   -1.61 2989 |  -15.01 2805 |  Mercyhurst
2987  Jackson Seastrunk         =  -2.52      116  |   -0.73 2373 |   -1.79 3050 |  -18.36 2942 |  Bradley
2988  Ace Valentine             =  -2.53      244  |   -0.90 2521 |   -1.62 2992 |  -16.76 2895 |  Robert Morris
2989  Tanner Vogel              =  -2.53      220  |   -0.15 1816 |   -2.37 3158 |  -24.14 3093 |  Eastern Ill.
2990  Cam Amboree               =  -2.53      131  |   -0.90 2518 |   -1.63 2993 |  -32.41 3166 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Jordan Muller             =  -2.53      314  |   -0.49 2135 |   -2.04 3110 |   -7.72 2278 |  California Baptist
2992  Devon Malcolm             =  -2.54      140  |   -3.28 3187 |   +0.74  821 |  -14.95 2801 |  UC Riverside
2993  B.J. Davis-Ray            =  -2.54      367  |   -1.82 3038 |   -0.72 2396 |   -9.06 2387 |  Northern Ky.
2994  Justin Hinds              =  -2.55      144  |   -0.97 2571 |   -1.57 2981 |  -11.59 2598 |  Air Force
2995  Makoi Mabor Makoi         =  -2.55      241  |   -1.68 3003 |   -0.88 2537 |  -15.82 2849 |  Mercer
2996  Devin Dinkins             =  -2.55      150  |   -1.61 2975 |   -0.94 2603 |  -11.43 2588 |  Delaware
2997  Jeremiah Kwarteng         =  -2.56      256  |   -1.65 2991 |   -0.91 2571 |  -15.62 2835 |  Morgan St.
2998  Rontavious Blackshear     =  -2.56      109  |   -1.51 2923 |   -1.05 2686 |  -21.59 3041 |  Niagara
2999  Taj Bryant                =  -2.56      231  |   -3.17 3185 |   +0.61  950 |  -24.39 3097 |  Wagner
3000  Anton Safin               =  -2.56       97  |   -1.23 2756 |   -1.33 2849 |  -20.62 3015 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Jovan Ristic              =  -2.56      278  |   -2.17 3118 |   -0.40 2056 |  -14.37 2773 |  UMBC
3002  Michael Collins           =  -2.57      180  |   -0.67 2319 |   -1.90 3085 |   -7.29 2232 |  Lamar University
3003  Keith McKnight            =  -2.58      321  |   -0.68 2327 |   -1.90 3086 |   -9.11 2391 |  Quinnipiac
3004  DJ Davis                  =  -2.58      173  |   -1.13 2694 |   -1.44 2920 |  -27.14 3131 |  Jackson St.
3005  Jayden Kelsey             =  -2.58      168  |   -1.32 2817 |   -1.26 2807 |  -12.46 2658 |  Binghamton
3006  Kedrick Osby              =  -2.58      255  |   -1.56 2954 |   -1.02 2662 |  -15.50 2829 |  LSU New Orleans
3007  Trenton Walters           =  -2.58       94  |   -1.80 3029 |   -0.79 2452 |  -26.77 3128 |  Niagara
3008  Chandler Thomas           =  -2.59       99  |   -1.11 2681 |   -1.47 2932 |  -29.86 3152 |  N.C. Central
3009  Cahmai Crosby             =  -2.59      256  |   -1.48 2905 |   -1.11 2727 |  -16.80 2896 |  Omaha
3010  Shelton Henton            =  -2.59      171  |   -1.00 2592 |   -1.59 2986 |  -11.45 2591 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Jo Van Buggenhout         =  -2.60       92  |   -1.56 2951 |   -1.04 2681 |  -21.62 3043 |  Sacred Heart
3012  Jacoi Hutchinson          =  -2.60      280  |   -1.44 2884 |   -1.16 2755 |  -11.55 2595 |  Troy
3013  DeAndre Williams          =  -2.60      376  |   -0.74 2382 |   -1.86 3073 |  -11.81 2617 |  Maine
3014  JJ Kelly                  =  -2.61      273  |   -1.21 2741 |   -1.39 2888 |  -10.81 2538 |  UTSA
3015  Shaedon Simpson           =  -2.62      104  |   -1.53 2934 |   -1.10 2718 |  -21.89 3049 |  Saint Peter's
3016  Cornelius Robinson Jr.    =  -2.63      183  |   -1.68 3000 |   -0.95 2609 |  -19.42 2975 |  Hampton
3017  Andrew Austin             =  -2.63       98  |   -1.79 3026 |   -0.84 2503 |  -29.25 3147 |  Eastern Ill.
3018  Kieran Mullen             =  -2.63      149  |   -2.00 3090 |   -0.63 2298 |  -11.02 2561 |  Fla. Atlantic
3019  Darrae Goodwin            =  -2.65      341  |   -1.66 2994 |   -0.99 2642 |  -20.06 2997 |  UIW
3020  Chase Rawlins             =  -2.65      220  |   -1.37 2844 |   -1.27 2814 |   -6.29 2150 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Aaron Hall                =  -2.65       93  |   -2.06 3100 |   -0.59 2260 |  -37.53 3183 |  Southern U.
3022  Kenneth Chime             =  -2.66      238  |   -0.61 2266 |   -2.05 3111 |  -19.67 2981 |  West Ga.
3023  Langston Reynolds         =  -2.66      292  |   -1.42 2873 |   -1.24 2789 |  -13.74 2734 |  Northern Colo.
3024  Derrian Ford              =  -2.66      294  |   -0.62 2275 |   -2.04 3109 |   -8.16 2314 |  Temple
3025  Jordan Pennick            =  -2.66      308  |   -1.13 2696 |   -1.53 2963 |  -10.21 2487 |  Navy
3026  Warren Marshall IV        =  -2.67      261  |   -1.03 2617 |   -1.64 2998 |  -21.51 3037 |  Oakland
3027  Alex Montes               =  -2.67      157  |   -0.83 2459 |   -1.85 3067 |  -27.84 3136 |  Florida A&M
3028  Trevor Hennig             =  -2.67      221  |   -1.25 2770 |   -1.42 2906 |   -7.07 2213 |  ETSU
3029  Tayeshawn Cunningham-Pemb =  -2.69      248  |   -1.42 2872 |   -1.26 2808 |  -10.39 2501 |  Quinnipiac
3030  Antonio Baker Jr.         =  -2.69       96  |   -0.70 2344 |   -2.00 3103 |  -37.44 3182 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Bobby Gardner             =  -2.70      323  |   -1.74 3016 |   -0.96 2613 |  -23.51 3083 |  UMES
3032  Ewan Steele               =  -2.71      128  |   -2.12 3109 |   -0.59 2262 |  -25.34 3112 |  Stonehill
3033  Alphonzo Billups III      =  -2.71      323  |   -1.18 2725 |   -1.53 2965 |   -6.90 2198 |  Longwood
3034  Victor Vanderstraeten     =  -2.72      411  |   -1.48 2907 |   -1.24 2792 |  -14.30 2768 |  NJIT
3035  Sadiku Ibine Ayo          =  -2.73      197  |   -0.98 2579 |   -1.75 3039 |  -11.19 2576 |  Iona
3036  Nigel Thomas              =  -2.73      126  |   -1.47 2903 |   -1.26 2806 |  -35.25 3176 |  Alcorn
3037  Daniel Ntambwe            =  -2.74      185  |   -1.78 3025 |   -0.95 2608 |  -20.04 2996 |  Eastern Ill.
3038  Geon Hutchins             =  -2.74      180  |   -1.89 3063 |   -0.85 2511 |  -16.47 2885 |  UNI
3039  Dramane Camara            =  -2.75      215  |   -1.00 2591 |   -1.75 3040 |  -20.56 3012 |  Norfolk St.
3040  Ty Francis                =  -2.76      293  |   -2.78 3171 |   +0.02 1591 |  -14.38 2775 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Aaron Davis               =  -2.76      177  |   -2.18 3120 |   -0.58 2247 |  -19.20 2966 |  Hampton
3042  Tafara Gapare             =  -2.77      298  |   -1.93 3076 |   -0.84 2498 |  -19.49 2977 |  Coppin St.
3043  Ibrahima Traore           =  -2.77      253  |   -2.22 3125 |   -0.55 2217 |  -14.05 2756 |  Morgan St.
3044  Jude Haigh                =  -2.77      142  |   -1.32 2818 |   -1.45 2925 |  -22.61 3067 |  Holy Cross
3045  Carlos Lopez              =  -2.80       92  |   -0.79 2426 |   -2.01 3105 |  -25.54 3114 |  Hofstra
3046  Elijah Elliott            =  -2.80      218  |   -1.29 2793 |   -1.52 2953 |  -15.16 2814 |  North Florida
3047  Eddie Cooke III           =  -2.81      223  |   -3.15 3184 |   +0.35 1211 |  -17.13 2908 |  Robert Morris
3048  Tyrell Bowles             =  -2.81      257  |   -2.41 3148 |   -0.40 2054 |  -16.63 2889 |  LIU
3049  London Maiden             =  -2.81      215  |   -2.21 3124 |   -0.60 2263 |  -20.96 3023 |  Detroit Mercy
3050  Jason Kimbrough Jr.       =  -2.82      287  |   -0.59 2252 |   -2.23 3132 |  -21.55 3040 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Kahlil Singleton          =  -2.85      302  |   -1.35 2832 |   -1.50 2947 |  -14.59 2783 |  LSU New Orleans
3052  Devon Arlington           =  -2.85      227  |   -2.41 3147 |   -0.44 2096 |  -16.21 2872 |  Stonehill
3053  Hussain Williams          =  -2.88      194  |   -1.42 2867 |   -1.46 2929 |  -22.33 3062 |  Coppin St.
3054  Joel Mokweza              =  -2.88       89  |   -0.63 2289 |   -2.25 3139 |  -40.53 3187 |  Florida A&M
3055  Jordan Lowery             =  -2.88      173  |   -1.15 2703 |   -1.73 3035 |  -20.75 3018 |  Cleveland St.
3056  Drey Carter               =  -2.89      204  |   -0.17 1829 |   -2.72 3178 |  -20.69 3017 |  North Ala.
3057  JR Bartelus               =  -2.89      180  |   -2.59 3156 |   -0.30 1948 |  -19.37 2973 |  North Florida
3058  Khalil Williams           =  -2.90      271  |   -1.50 2917 |   -1.40 2894 |  -15.22 2817 |  Le Moyne
3059  Mark Butler               =  -2.90      310  |   -1.25 2768 |   -1.65 3005 |  -20.36 3005 |  Rider
3060  Joshua DeCady             =  -2.91      285  |   -1.26 2777 |   -1.65 3004 |  -12.75 2679 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Ethan Blackmon            =  -2.91      110  |   -1.93 3077 |   -0.98 2631 |  -19.25 2970 |  Louisiana Tech
3062  Khayri Dunn               =  -2.92      193  |   -0.64 2296 |   -2.28 3142 |  -17.13 2907 |  UNC Asheville
3063  Tyler Spratt              =  -2.92      259  |   -1.54 2942 |   -1.37 2874 |  -20.54 3010 |  Detroit Mercy
3064  Willie Foster             =  -2.92      223  |   -1.52 2930 |   -1.40 2891 |  -16.09 2865 |  Northern Ky.
3065  Calvin Sirmans            =  -2.92      282  |   -1.28 2789 |   -1.64 2997 |  -29.10 3145 |  Alcorn
3066  Augustine Ekwe            =  -2.93      358  |   -1.97 3083 |   -0.97 2620 |  -16.91 2897 |  Weber St.
3067  Tayvion Tangiora          =  -2.94      124  |   -1.81 3032 |   -1.13 2740 |  -20.17 3002 |  Morehead St.
3068  Devin Booker              =  -2.94      239  |   -1.27 2780 |   -1.68 3020 |  -12.62 2672 |  La Salle
3069  Keenan Garner             =  -2.95      308  |   -0.58 2239 |   -2.37 3157 |  -12.83 2686 |  Central Mich.
3070  Jayden Mott               =  -2.95      167  |   -1.99 3088 |   -0.96 2615 |  -19.69 2982 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Christian Richardson      =  -2.96      159  |   -1.25 2764 |   -1.71 3028 |  -36.18 3181 |  Alcorn
3072  Nate Fouts                =  -2.96      279  |   -1.65 2992 |   -1.31 2837 |  -15.91 2852 |  Canisius
3073  Kendall Blue              =  -2.97      199  |   -0.51 2165 |   -2.46 3166 |   -7.00 2205 |  St. Thomas (MN)
3074  Tayshaun Wells            =  -2.97      214  |   -1.61 2972 |   -1.36 2864 |  -21.35 3032 |  Gardner-Webb
3075  Xavier Istomin-Monroe     =  -2.98      148  |   -0.97 2569 |   -2.01 3104 |  -28.68 3139 |  Detroit Mercy
3076  Jah-Mel Bruce             =  -2.98      185  |   -1.45 2892 |   -1.53 2960 |  -20.32 3004 |  Nicholls
3077  Denver Anglin             =  -2.99      343  |   -0.82 2457 |   -2.17 3125 |   -9.96 2472 |  Merrimack
3078  Jaden Ellis               =  -2.99      132  |   -1.46 2901 |   -1.53 2961 |  -18.68 2955 |  Army West Point
3079  Bahsil Laster             =  -3.00      327  |   -1.61 2978 |   -1.38 2880 |  -18.17 2934 |  Norfolk St.
3080  Ryan Archey               =  -3.00      181  |   -1.23 2758 |   -1.77 3044 |  -23.48 3080 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  James Dyson-Merwe         =  -3.01       97  |   -1.27 2786 |   -1.73 3033 |  -23.05 3071 |  Evansville
3082  Jayme Mitchell Jr.        =  -3.01      153  |   -2.75 3168 |   -0.26 1906 |  -22.14 3059 |  Hampton
3083  Kehlin Farooq             =  -3.02      241  |   -0.28 1931 |   -2.74 3179 |  -23.95 3088 |  Texas Southern
3084  Cole Farrell              =  -3.02      211  |   -1.99 3087 |   -1.03 2674 |  -16.07 2862 |  Niagara
3085  Trent Edwards             =  -3.03      324  |   -2.93 3179 |   -0.11 1735 |  -14.65 2786 |  Morgan St.
3086  Kaden Rickard             =  -3.05      141  |   -1.42 2875 |   -1.63 2995 |   -9.86 2463 |  Kennesaw St.
3087  AJ Dent                   =  -3.07      309  |   -2.67 3166 |   -0.39 2049 |  -14.90 2797 |  Nicholls
3088  Kobe Edwards              =  -3.08      100  |   -1.41 2866 |   -1.67 3018 |  -21.91 3051 |  Col. of Charleston
3089  Arman Madi                =  -3.09      120  |   -2.22 3126 |   -0.88 2539 |  -24.57 3101 |  Sacramento St.
3090  Justin Page               =  -3.10      167  |   -0.65 2308 |   -2.45 3165 |  -32.13 3165 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Gabe Pickens              =  -3.10      120  |   -1.45 2891 |   -1.65 3007 |  -22.49 3064 |  New Mexico St.
3092  Teon Tindal               =  -3.13      127  |   -1.15 2706 |   -1.98 3100 |  -20.88 3021 |  South Carolina St.
3093  Devin Davenport           =  -3.13      133  |   -1.87 3057 |   -1.25 2799 |  -33.01 3167 |  Eastern Ill.
3094  Cortez Graham-Howard      =  -3.15      136  |   -1.72 3012 |   -1.43 2910 |  -28.86 3140 |  North Ala.
3095  Armari Carraway           =  -3.16      139  |   -1.17 2720 |   -1.99 3102 |  -27.04 3130 |  Chicago St.
3096  Devin Ceaser              =  -3.16      225  |   -2.65 3162 |   -0.51 2181 |  -16.95 2900 |  UMBC
3097  Lance Stone               =  -3.19      222  |   -1.53 2936 |   -1.66 3014 |  -22.24 3060 |  Detroit Mercy
3098  John Kelly                =  -3.19      260  |   -2.61 3157 |   -0.59 2257 |  -18.92 2964 |  NJIT
3099  Ries Naugle               =  -3.20      337  |   -1.76 3022 |   -1.43 2911 |  -11.04 2563 |  USC Upstate
3100  Godswill Erheriene        =  -3.20      317  |   -1.08 2663 |   -2.12 3122 |  -21.43 3035 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Caleb Williams            =  -3.20      226  |   -1.12 2689 |   -2.08 3114 |  -20.02 2995 |  Jacksonville
3102  Geoff Sprouse             =  -3.20      319  |   -2.47 3151 |   -0.73 2401 |  -17.43 2916 |  Mercyhurst
3103  Khalil Farmer             =  -3.20      331  |   -1.32 2821 |   -1.88 3079 |  -19.94 2991 |  Rider
3104  Rob Diaz III              =  -3.22      303  |   -1.14 2699 |   -2.08 3115 |  -14.20 2763 |  North Dakota St.
3105  Juaquin Dixon             =  -3.24      163  |   -2.10 3103 |   -1.14 2745 |  -24.85 3106 |  West Ga.
3106  Tymias Williams           =  -3.26      333  |   -1.95 3080 |   -1.31 2834 |  -27.69 3134 |  Mississippi Val.
3107  DeAndre Craig             =  -3.28      307  |   -0.52 2175 |   -2.77 3181 |  -10.34 2497 |  Purdue Fort Wayne
3108  Chris Fields Jr.          =  -3.29      385  |   -0.96 2565 |   -2.33 3149 |  -21.92 3052 |  Oakland
3109  Paul McMillan IV          =  -3.29      242  |   -1.27 2785 |   -2.02 3106 |  -26.31 3122 |  Alabama St.
3110  Daveyon Lydner            =  -3.31      124  |   -1.87 3054 |   -1.44 2914 |  -29.45 3148 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Marko Markovic            =  -3.32      105  |   -2.54 3154 |   -0.78 2448 |  -30.09 3154 |  East Texas A&M
3112  Nathan Ojukwu             =  -3.32      130  |   -1.00 2593 |   -2.32 3146 |  -25.99 3119 |  Northwestern St.
3113  Everett Barnes            =  -3.34      163  |   -2.24 3129 |   -1.11 2726 |  -23.27 3077 |  Loyola Maryland
3114  Anthony Arrington, Jr.    =  -3.35      290  |   -1.25 2763 |   -2.11 3119 |  -15.75 2845 |  Mount St. Mary's
3115  Ralph Martino Jr.         =  -3.36      211  |   -1.46 2896 |   -1.90 3087 |  -28.87 3141 |  Florida A&M
3116  Tory James Jr.            =  -3.36      204  |   -1.64 2987 |   -1.72 3031 |  -31.21 3160 |  Mississippi Val.
3117  Khalil Badru              =  -3.39      225  |   -0.47 2121 |   -2.92 3187 |  -14.29 2767 |  Vermont
3118  Ben Kalonji               =  -3.40      221  |   -2.62 3158 |   -0.78 2445 |  -21.91 3050 |  Chicago St.
3119  Tristen Wilson            =  -3.40      308  |   -2.65 3161 |   -0.75 2420 |  -15.36 2822 |  Holy Cross
3120  Matt Anglo                =  -3.42      146  |   -1.20 2736 |   -2.22 3131 |  -35.47 3178 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Zach Kraft                =  -3.43      244  |   -1.20 2730 |   -2.23 3133 |  -11.84 2619 |  North Dakota
3122  Jermaine Coleman          =  -3.43      132  |   -1.84 3045 |   -1.59 2985 |  -26.57 3125 |  Youngstown St.
3123  Jordan Skyers             =  -3.44      348  |   -1.67 2998 |   -1.77 3046 |  -18.59 2952 |  Norfolk St.
3124  Gideon Ekukwai            =  -3.45      190  |   -1.31 2815 |   -2.14 3123 |  -15.16 2813 |  Delaware St.
3125  Danny Stephens            =  -3.46      239  |   -2.54 3153 |   -0.92 2581 |  -16.42 2883 |  Western Ill.
3126  Rex Stirling              =  -3.47      117  |   -1.78 3024 |   -1.68 3021 |  -33.26 3168 |  Jacksonville
3127  Andre Pasha               =  -3.47      298  |   -2.41 3145 |   -1.06 2692 |  -14.76 2791 |  Bryant
3128  Dorian McMillian          =  -3.48      345  |   -2.83 3174 |   -0.65 2320 |  -24.01 3092 |  Jackson St.
3129  Michael Wilson Jr.        =  -3.50      378  |   -1.97 3082 |   -1.53 2962 |  -14.74 2790 |  Canisius
3130  Victor Ezeh               =  -3.50      255  |   -2.45 3150 |   -1.05 2685 |  -25.75 3117 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Jacen Holloway            =  -3.56      332  |   -2.74 3167 |   -0.81 2475 |   -9.77 2452 |  Army West Point
3132  Chas Lewless              =  -3.58      256  |   -1.91 3070 |   -1.67 3017 |  -21.35 3033 |  West Ga.
3133  James Jones               =  -3.59      229  |   -2.95 3182 |   -0.63 2300 |  -18.37 2943 |  Central Conn. St.
3134  Grant Whitaker            =  -3.59      132  |   -1.03 2620 |   -2.56 3170 |  -28.25 3138 |  Bellarmine
3135  Deraje Agbaosi            =  -3.61      295  |   -2.77 3170 |   -0.84 2504 |  -19.51 2978 |  Mercyhurst
3136  Mike James                =  -3.64      198  |   -1.84 3047 |   -1.80 3052 |  -31.33 3161 |  Alabama St.
3137  Trenton Ruth              =  -3.64      235  |   -2.11 3105 |   -1.54 2967 |  -19.27 2971 |  Stonehill
3138  Deondrea Lindsey          =  -3.65      178  |   -2.56 3155 |   -1.09 2711 |  -18.40 2946 |  Tennessee St.
3139  Jahmari Hamilton-Brown    =  -3.65      157  |   -2.15 3116 |   -1.50 2945 |  -45.96 3192 |  Ark.-Pine Bluff
3140  Brandon Weston            =  -3.66      217  |   -1.56 2950 |   -2.10 3117 |  -17.15 2909 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Kaden Stuckey             =  -3.66      146  |   -1.34 2829 |   -2.33 3148 |  -30.15 3155 |  Le Moyne
3142  Carter Berg-McLean        =  -3.67      269  |   -2.04 3096 |   -1.63 2996 |  -17.68 2921 |  Loyola Maryland
3143  Malek Robinson            =  -3.68      296  |   -2.13 3112 |   -1.55 2974 |  -19.46 2976 |  Chicago St.
3144  Braylon Johnson           =  -3.69      195  |   -1.29 2796 |   -2.40 3162 |  -41.45 3190 |  Ark.-Pine Bluff
3145  Nicholas McLean           =  -3.69      181  |   -1.50 2921 |   -2.19 3127 |  -21.01 3024 |  Queens (NC)
3146  Jalen Brown               =  -3.69      200  |   -2.27 3131 |   -1.43 2907 |  -21.86 3048 |  Montana
3147  Jackson Skipper           =  -3.72      181  |   -1.76 3020 |   -1.95 3097 |  -25.23 3111 |  Gardner-Webb
3148  Mario Tatum, Jr.          =  -3.72      369  |   -1.84 3046 |   -1.88 3077 |  -16.37 2878 |  NJIT
3149  Flash Burton              =  -3.72      294  |   -2.28 3133 |   -1.44 2918 |  -17.52 2917 |  UMBC
3150  Aidan Richard             =  -3.73      320  |   -3.30 3189 |   -0.42 2077 |  -15.77 2846 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Davius Loury              =  -3.73      156  |   -2.63 3160 |   -1.10 2721 |  -29.49 3149 |  Chicago St.
3152  Alvin Cole                =  -3.74      235  |   -2.85 3175 |   -0.89 2556 |  -28.99 3142 |  UMES
3153  Braylhan Thomas           =  -3.74      177  |   -2.14 3113 |   -1.60 2988 |  -34.51 3173 |  Alcorn
3154  Nikk Williams             =  -3.75      193  |   -3.12 3183 |   -0.64 2301 |  -31.86 3164 |  Jackson St.
3155  Chandler Davis            =  -3.76      200  |   -2.37 3143 |   -1.39 2887 |  -29.81 3151 |  Florida A&M
3156  Josh Powell               =  -3.76      164  |   -2.12 3111 |   -1.64 3003 |  -35.81 3180 |  Alcorn
3157  Karris Bilal              =  -3.79      357  |   -2.40 3144 |   -1.39 2884 |  -21.83 3047 |  Texas Southern
3158  Luke Mayberry             =  -3.85      141  |   -2.75 3169 |   -1.10 2719 |  -25.08 3108 |  Navy
3159  Jesse Mcintosh            =  -3.87      163  |   -0.45 2103 |   -3.43 3193 |  -24.35 3096 |  William & Mary
3160  Rayvon Griffith           =  -3.90      195  |   -0.34 1984 |   -3.57 3194 |  -21.55 3039 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Tajae Jones               =  -3.94      160  |   -2.91 3178 |   -1.03 2669 |  -35.31 3177 |  Wagner
3162  Juok Riak                 =  -3.94      148  |   -1.26 2779 |   -2.68 3176 |  -29.67 3150 |  Southern Utah
3163  Daniel Dormu              =  -3.98      190  |   -1.81 3034 |   -2.17 3124 |  -33.44 3169 |  Southern U.
3164  Darrion Sutton            =  -4.02      208  |   -1.33 2825 |   -2.69 3177 |  -25.43 3113 |  Southeast Mo. St.
3165  Trey Thomas               =  -4.08      294  |   -1.98 3086 |   -2.10 3118 |  -29.13 3146 |  Alcorn
3166  MACALEAB.RICH             =  -4.09      140  |   -2.29 3135 |   -1.80 3053 |  -46.53 3194 |  Ark.-Pine Bluff
3167  Vince Buzelis             =  -4.11      330  |   -1.82 3039 |   -2.28 3143 |  -11.06 2566 |  South Dakota
3168  Kean Webb                 =  -4.11      187  |   -2.20 3123 |   -1.91 3090 |  -24.15 3094 |  UAlbany
3169  Jaden Miller              =  -4.13      172  |   -0.90 2514 |   -3.23 3192 |  -33.55 3170 |  Eastern Ill.
3170  Josh Pratt                =  -4.14      236  |   -2.25 3130 |   -1.89 3084 |   -8.46 2335 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Ben Pearce                =  -4.20      324  |   -2.23 3127 |   -1.97 3099 |  -13.58 2725 |  Manhattan
3172  Jai’chaunn Hayes          =  -4.21      297  |   -2.02 3091 |   -2.20 3129 |  -39.95 3186 |  Ark.-Pine Bluff
3173  Jahseem Felton            =  -4.23      136  |   -1.90 3066 |   -2.33 3150 |  -40.91 3188 |  Alcorn
3174  Drew McKenna              =  -4.27      236  |   -3.26 3186 |   -1.01 2653 |  -17.64 2919 |  New Hampshire
3175  Clarence Massamba         =  -4.30      227  |   -2.05 3097 |   -2.25 3138 |  -10.60 2515 |  UC Davis
3176  Bryce Baker               =  -4.30      359  |   -1.09 2667 |   -3.21 3191 |  -22.11 3058 |  Rider
3177  Pavle Stosic              =  -4.32      140  |   -1.55 2944 |   -2.78 3182 |  -30.33 3157 |  FDU
3178  Treven Raymon             =  -4.36      162  |   -2.65 3164 |   -1.71 3029 |  -21.96 3054 |  South Carolina St.
3179  Gabriel Martinez          =  -4.37      289  |   -1.90 3065 |   -2.48 3169 |  -31.81 3163 |  Mississippi Val.
3180  CJ Smith                  =  -4.39      282  |   -1.81 3033 |   -2.58 3171 |  -39.68 3185 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Micah Bell                =  -4.47      209  |   -2.42 3149 |   -2.04 3108 |  -31.37 3162 |  Prairie View
3182  Preist Ryan               =  -4.52      360  |   -2.85 3176 |   -1.67 3019 |  -16.67 2891 |  Canisius
3183  Patrick O'Brien           =  -4.53      194  |   -3.71 3195 |   -0.82 2481 |  -25.99 3120 |  Bucknell
3184  Dayjaun Anderson          =  -4.65      398  |   -1.49 2913 |   -3.16 3190 |  -22.09 3057 |  ULM
3185  Ma'Kye Taylor             =  -4.74      252  |   -2.86 3177 |   -1.87 3076 |  -34.00 3171 |  Alcorn
3186  Killian Gribben           =  -4.77      186  |   -2.95 3181 |   -1.82 3059 |  -26.70 3126 |  Maine
3187  Clinton Efinda            =  -4.80      367  |   -1.89 3064 |   -2.91 3185 |  -16.91 2898 |  Canisius
3188  Markus Blackwell          =  -4.89      111  |   -3.32 3190 |   -1.57 2982 |  -45.98 3193 |  Eastern Ill.
3189  Daisean Williford         =  -4.90      333  |   -2.03 3094 |   -2.87 3184 |  -27.60 3132 |  Florida A&M
3190  Marqueas Bell             =  -4.99      240  |   -2.03 3093 |   -2.96 3188 |  -24.58 3102 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Jaden Kempson             =  -5.07      343  |   -3.70 3194 |   -1.37 2867 |  -27.68 3133 |  Florida A&M
3192  Jalen Tatum               =  -5.17      405  |   -3.29 3188 |   -1.87 3074 |  -38.01 3184 |  Ark.-Pine Bluff
3193  Kalli Johnson             =  -5.44      243  |   -2.36 3142 |   -3.08 3189 |  -43.90 3191 |  Ark.-Pine Bluff
3194  Saadiq Moore              =  -5.99      248  |   -3.62 3193 |   -2.37 3156 |  -34.34 3172 |  UMES
3195  Creed Williamson          =  -7.41      323  |   -3.57 3191 |   -3.84 3195 |  -47.99 3195 |  Ark.-Pine Bluff
```
