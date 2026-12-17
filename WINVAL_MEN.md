# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-16. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 16 Wednesday, 1936 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 89+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 69.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.63      349  |   +2.98   49 |   +3.65    5 |  +31.31   13 |  Vanderbilt
   2  Motiejus Krivas           =  +6.50      329  |   +4.02    8 |   +2.48   52 |  +24.01   82 |  Arizona
   3  Quentin Coleman           =  +6.38      302  |   +4.78    2 |   +1.60  249 |  +31.28   14 |  Illinois
   4  Quinn Ellis               =  +6.35      409  |   +3.36   22 |   +2.99   19 |  +21.51  145 |  St. John's (NY)
   5  Dedan Thomas Jr.          =  +5.84      365  |   +3.36   23 |   +2.48   51 |  +23.62   91 |  Houston
   6  Pryce Sandfort            =  +5.77      355  |   +4.50    3 |   +1.27  432 |  +21.50  146 |  Nebraska
   7  Dallin Hall               =  +5.71      365  |   +4.16    5 |   +1.55  276 |  +28.88   24 |  Utah St.
   8  Andrej Stojakovic         =  +5.62      304  |   +5.03    1 |   +0.59  970 |  +30.64   16 |  Illinois
   9  Mason Falslev             =  +5.60      353  |   +4.16    6 |   +1.45  333 |  +29.30   22 |  Utah St.
  10  Brady Koehler             =  +5.50      379  |   +4.24    4 |   +1.27  434 |  +17.67  271 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Austin Goosby             =  +5.45      349  |   +2.02  221 |   +3.43    9 |  +26.51   36 |  Texas
  12  Caleb Holt                =  +5.42      362  |   +3.35   24 |   +2.07  120 |  +20.12  184 |  Arizona
  13  Tounde Yessoufou          =  +5.41      313  |   +1.84  273 |   +3.57    6 |  +23.69   87 |  St. John's (NY)
  14  Robert Wright III         =  +5.28      256  |   +3.92   10 |   +1.36  389 |  +26.23   41 |  BYU
  15  Donovan Dent              =  +5.27      386  |   +2.40  122 |   +2.86   27 |  +22.14  121 |  LSU
  16  Tomislav Ivisic           =  +5.25      266  |   +3.70   14 |   +1.55  275 |  +33.15    8 |  Illinois
  17  Shelton Henderson         =  +5.25      397  |   +1.01  695 |   +4.24    2 |  +25.47   54 |  Miami (FL)
  18  Jaeden Mustaf             =  +5.13      317  |   +2.41  120 |   +2.73   33 |  +25.69   51 |  Indiana
  19  Zavier Zens               =  +5.08      264  |   +3.46   18 |   +1.62  241 |  +31.07   15 |  Illinois
  20  Sebastian Williams-Adams  =  +5.07      266  |   +2.81   59 |   +2.26   78 |  +32.51   10 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Cruz Davis                =  +5.03      374  |   +1.05  657 |   +3.97    3 |  +22.80  106 |  Texas Tech
  22  Peter Bandelj             =  +4.97      262  |   +1.87  264 |   +3.10   16 |  +21.07  160 |  Nevada
  23  Cayden Boozer             =  +4.95      257  |   +1.83  279 |   +3.12   15 |  +22.43  115 |  Duke
  24  Baba Oladotun             =  +4.92      216  |   +2.00  225 |   +2.92   24 |  +21.46  147 |  Maryland
  25  Urban Klavzar             =  +4.92      261  |   +3.00   48 |   +1.92  144 |  +21.55  141 |  Florida
  26  Brayden Shorter           =  +4.91      271  |   +2.35  131 |   +2.56   45 |  +28.32   27 |  Murray St.
  27  Brent Bland               =  +4.91      206  |   +3.00   47 |   +1.91  148 |  +33.99    4 |  Miami (FL)
  28  Johann Grünloh            =  +4.91      355  |   +1.78  305 |   +3.13   14 |  +23.60   92 |  Virginia
  29  Ethan Brown               =  +4.89      319  |   +3.04   44 |   +1.85  167 |  +29.34   21 |  Illinois
  30  Darren Harris             =  +4.85      326  |   +3.77   13 |   +1.08  551 |  +24.72   66 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Michael Ruzic             =  +4.81      260  |   +2.58   88 |   +2.23   83 |  +27.23   33 |  LSU
  32  Tre Singleton             =  +4.78      318  |   +1.44  438 |   +3.34   10 |  +22.27  119 |  Iowa St.
  33  Simon Majok               =  +4.77      180  |   +1.62  368 |   +3.15   13 |  +26.84   35 |  Nevada
  34  Caleb Gaskins             =  +4.76      266  |   +1.59  377 |   +3.18   11 |  +32.73    9 |  Miami (FL)
  35  Royce Parham              =  +4.76      335  |   +2.72   71 |   +2.04  124 |  +21.56  140 |  Marquette
  36  Ben Henshall              =  +4.74      267  |   +2.40  121 |   +2.34   69 |  +25.93   46 |  Ole Miss
  37  Joseph Tugler             =  +4.73      313  |   +2.87   53 |   +1.85  166 |  +22.11  124 |  Houston
  38  Ace Glass III             =  +4.69      266  |   +2.44  115 |   +2.26   76 |  +31.60   12 |  Vanderbilt
  39  Jeremy Dent-Smith         =  +4.69      337  |   +3.81   11 |   +0.88  718 |  +13.99  441 |  Saint Mary's (CA)
  40  Dovydas Butka             =  +4.66      359  |   +2.25  154 |   +2.42   57 |  +17.17  291 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Tre White                 =  +4.66      329  |   +2.29  145 |   +2.36   62 |  +18.57  240 |  Kansas
  42  Brandon Williams          =  +4.64      188  |   +2.75   67 |   +1.89  154 |  +33.77    5 |  UCLA
  43  Tyran Stokes              =  +4.62      257  |   +2.03  218 |   +2.59   41 |  +20.93  164 |  Kansas
  44  Tamin Lipsey              =  +4.61      327  |   +0.11 1563 |   +4.50    1 |  +22.53  112 |  Iowa St.
  45  Asim Djulovic             =  +4.55      333  |   +3.37   20 |   +1.18  477 |  +16.72  308 |  Butler
  46  Jake Hall                 =  +4.55      321  |   +2.37  128 |   +2.18   96 |  +15.47  369 |  New Mexico
  47  Thijs De Ridder           =  +4.55      323  |   +2.73   70 |   +1.82  177 |  +24.34   73 |  Virginia
  48  Lincoln Williams          =  +4.53      179  |   +3.37   21 |   +1.16  497 |  +33.72    6 |  Illinois
  49  Kevair Kennedy            =  +4.51      389  |   +3.14   37 |   +1.38  378 |  +19.28  212 |  Wake Forest
  50  Amari Allen               =  +4.51      389  |   +3.14   36 |   +1.38  379 |   +8.95  791 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Narcisse Ngoy             =  +4.51      177  |   +1.08  644 |   +3.43    8 |  +30.57   18 |  Auburn
  52  J.P. Estrella             =  +4.49      337  |   +3.57   16 |   +0.91  696 |  +11.87  579 |  Michigan
  53  Ryan Prather Jr.          =  +4.47      325  |   +2.14  189 |   +2.33   71 |  +22.02  126 |  Iowa St.
  54  Jaylen Petty              =  +4.46      311  |   +2.56   91 |   +1.90  151 |  +22.36  117 |  UCLA
  55  Jeremy Fears Jr.          =  +4.41      321  |   +1.85  268 |   +2.56   44 |  +18.35  246 |  Michigan St.
  56  Eric Dailey Jr.           =  +4.39      309  |   +1.91  254 |   +2.48   53 |  +22.64  108 |  UCLA
  57  Adrien Stevens            =  +4.38      305  |   +2.59   87 |   +1.79  182 |  +21.54  142 |  Marquette
  58  Sadiq White Jr.           =  +4.37      273  |   +2.46  107 |   +1.91  147 |  +22.70  107 |  Syracuse
  59  Stefan Vaaks              =  +4.36      284  |   +3.27   30 |   +1.09  546 |  +28.98   23 |  Illinois
  60  David Punch               =  +4.35      347  |   +2.81   61 |   +1.54  281 |  +23.54   94 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  JJ Andrews                =  +4.34      213  |   +2.40  125 |   +1.94  141 |  +24.83   64 |  Arkansas
  62  Cale Jacobsen             =  +4.33      303  |   +1.28  536 |   +3.05   17 |  +19.33  208 |  Nebraska
  63  Isaiah Johnson            =  +4.32      362  |   +2.12  195 |   +2.21   89 |  +21.62  137 |  Texas
  64  John Mobley Jr.           =  +4.30      386  |   +3.29   29 |   +1.01  604 |  +12.49  541 |  Ohio St.
  65  Damarion Dennis           =  +4.28      234  |   +1.36  480 |   +2.93   23 |  +28.25   28 |  Texas Tech
  66  Sam Lewis                 =  +4.27      332  |   +1.92  247 |   +2.35   67 |  +23.25   97 |  Virginia
  67  Alijah Arenas             =  +4.27      400  |   +2.13  191 |   +2.13  105 |  +16.37  320 |  Southern California
  68  Sananda Fru               =  +4.25      273  |   +0.74  926 |   +3.50    7 |  +23.63   90 |  Marquette
  69  Toni Bryant               =  +4.20      289  |   +1.97  238 |   +2.24   82 |  +23.16   99 |  Missouri
  70  Chase Foster              =  +4.20      345  |   +2.79   63 |   +1.41  359 |  +17.60  274 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jalil Bethea              =  +4.18      239  |   +2.21  165 |   +1.97  134 |  +21.29  153 |  Pittsburgh
  72  Braylon Mullins           =  +4.15      303  |   +3.11   39 |   +1.04  586 |  +19.62  197 |  UConn
  73  Josh Clark                =  +4.14      165  |   +2.65   78 |   +1.49  311 |  +29.74   20 |  Marquette
  74  Adam Clark                =  +4.14      354  |   +2.23  160 |   +1.91  149 |  +21.20  157 |  Ole Miss
  75  Kael Combs                =  +4.13      203  |   +2.64   80 |   +1.49  310 |  +22.86  103 |  Iowa
  76  Jamichael Stillwell       =  +4.13      243  |   +1.25  549 |   +2.88   26 |  +24.15   79 |  Texas Tech
  77  Matas Vokietaitis         =  +4.13      327  |   +1.45  432 |   +2.68   37 |  +24.45   69 |  Texas
  78  Kashie Natt               =  +4.13      342  |   +2.85   57 |   +1.28  428 |  +18.33  248 |  Oklahoma St.
  79  Adonis Ratliff            =  +4.13      226  |   +2.49  103 |   +1.63  235 |  +23.84   85 |  Southern California
  80  Ben Hammond               =  +4.12      331  |   +2.40  123 |   +1.73  203 |  +19.00  224 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Martin Somerville         =  +4.12      244  |   +2.62   83 |   +1.50  303 |  +25.02   63 |  West Virginia
  82  Layden Blocker            =  +4.10      310  |   +1.35  491 |   +2.75   31 |  +18.05  261 |  DePaul
  83  Isaac Asuma               =  +4.10      357  |   +1.93  246 |   +2.16   97 |  +15.04  393 |  Minnesota
  84  Tae Simmons               =  +4.09      224  |   +3.33   27 |   +0.76  808 |  +20.86  166 |  San Diego St.
  85  Amadou Seini              =  +4.08      163  |   +1.59  376 |   +2.48   50 |  +30.62   17 |  West Virginia
  86  Jermaine O'Neal Jr.       =  +4.07      143  |   +2.34  134 |   +1.72  204 |  +35.78    2 |  SMU
  87  Jayden Ross               =  +4.04      321  |   +2.01  223 |   +2.04  126 |  +19.45  206 |  UConn
  88  Moustapha Thiam           =  +4.02      230  |   +2.64   81 |   +1.38  374 |  +15.18  388 |  Michigan
  89  Jordan Scott              =  +4.01      266  |   +1.70  333 |   +2.31   73 |  +17.57  277 |  Michigan St.
  90  Thomas Haugh              =  +4.01      350  |   +3.19   34 |   +0.82  764 |  +14.78  406 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Ivan Kharchenkov          =  +3.99      351  |   +2.45  113 |   +1.55  273 |  +16.21  331 |  Arizona
  92  Thomas Dowd               =  +3.99      270  |   +0.82  855 |   +3.17   12 |  +21.62  138 |  Auburn
  93  Mihailo Petrovic          =  +3.99      213  |   +1.00  700 |   +2.99   18 |  +18.23  253 |  Seton Hall
  94  Elijah Perryman           =  +3.99      192  |   +2.59   85 |   +1.40  364 |  +26.13   42 |  Cincinnati
  95  Chandler Bing             =  +3.99      280  |   +2.88   52 |   +1.11  534 |  +28.85   25 |  Vanderbilt
  96  Jason Rivera-Torres       =  +3.98      264  |   +1.19  587 |   +2.79   28 |  +21.10  158 |  High Point
  97  Jacob Walker              =  +3.96      333  |   +2.28  150 |   +1.68  218 |  +18.42  245 |  Oklahoma St.
  98  Braden Huff               =  +3.96      314  |   +2.21  166 |   +1.76  191 |  +12.82  513 |  Gonzaga
  99  Blake Barkley             =  +3.94      233  |   +2.17  175 |   +1.78  188 |  +19.90  191 |  Grand Canyon
 100  Trevin Jirak              =  +3.93      198  |   +3.07   43 |   +0.86  731 |  +24.28   74 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Miles Sadler              =  +3.93      328  |   +2.76   66 |   +1.17  485 |  +20.26  181 |  West Virginia
 102  Brandon Bass Jr.          =  +3.92      222  |   +2.81   62 |   +1.12  521 |  +22.49  113 |  Florida St.
 103  Patrick Ngongba           =  +3.89      282  |   +1.31  515 |   +2.58   42 |  +18.00  262 |  Duke
 104  Santiago Trouet           =  +3.86      227  |   +1.43  443 |   +2.43   56 |  +26.07   43 |  Ole Miss
 105  Abdi Bashir Jr.           =  +3.84      266  |   +2.73   69 |   +1.11  526 |  +25.02   62 |  LSU
 106  Robert Fields             =  +3.83      307  |   +2.52   98 |   +1.31  417 |  +20.74  169 |  Texas St.
 107  Jalen Shelley             =  +3.83      280  |   +2.78   64 |   +1.05  582 |  +19.59  198 |  Texas A&M
 108  Tyler Tejada              =  +3.83      284  |   +2.40  124 |   +1.43  345 |  +20.43  177 |  Cincinnati
 109  Nojus Indrusaitis         =  +3.82      294  |   +3.08   42 |   +0.74  831 |  +14.45  423 |  California
 110  Leroy Blyden Jr.          =  +3.81      320  |   +1.20  583 |   +2.61   40 |  +17.59  275 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Bryce Lindsay             =  +3.79      286  |   +2.86   56 |   +0.93  677 |  +22.37  116 |  Indiana
 112  Chance Gladden            =  +3.78      271  |   +4.04    7 |   -0.26 1916 |  +17.04  294 |  San Diego St.
 113  Hampton Sanders           =  +3.76      268  |   +2.97   50 |   +0.79  785 |  +16.31  327 |  Columbia
 114  Mason Williams            =  +3.74      267  |   +2.16  177 |   +1.58  257 |  +17.98  263 |  Seattle U
 115  Baye Ndongo               =  +3.74      363  |   +2.14  184 |   +1.60  248 |  +16.00  345 |  Pittsburgh
 116  Ryan Moesch               =  +3.73      312  |   +2.14  185 |   +1.59  252 |  +20.90  165 |  Syracuse
 117  Keanu Dawes               =  +3.72      234  |   +1.99  233 |   +1.73  202 |  +20.84  168 |  Kansas
 118  Zak Smrekar               =  +3.70      367  |   +2.35  133 |   +1.35  394 |  +15.40  373 |  Boston College
 119  Silas Demary Jr.          =  +3.69      338  |   +2.36  130 |   +1.32  410 |  +17.29  286 |  UConn
 120  Luka Bogavac              =  +3.69      183  |   +1.74  315 |   +1.94  142 |  +23.58   93 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Leonardo Marangon         =  +3.68      190  |   +1.35  489 |   +2.33   70 |  +18.97  226 |  Providence
 122  Joe Philon III            =  +3.68      222  |   +2.44  114 |   +1.23  451 |  +25.71   50 |  UCLA
 123  Cooper Koch               =  +3.68      276  |   +2.28  149 |   +1.39  367 |  +18.78  235 |  Iowa
 124  Brandon Benjamin          =  +3.67      238  |   +1.62  366 |   +2.05  123 |  +21.22  156 |  Boston College
 125  Mike McNair, Jr.          =  +3.66      316  |   +2.53   96 |   +1.14  513 |  +12.56  533 |  Maryland
 126  Coen Carr                 =  +3.65      238  |   +1.74  317 |   +1.91  146 |  +19.65  195 |  Michigan St.
 127  Leon Bond III             =  +3.64      175  |   +1.19  588 |   +2.45   55 |  +25.22   58 |  Iowa St.
 128  Javan Buchanan            =  +3.62      224  |   +1.84  274 |   +1.78  187 |  +24.03   81 |  West Virginia
 129  Adam Olsen                =  +3.61      255  |   +1.46  426 |   +2.15  101 |  +20.94  162 |  Auburn
 130  Davi Remagen              =  +3.61      315  |   +2.45  109 |   +1.15  501 |   +9.36  754 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Daniel Freitag            =  +3.61      322  |   +3.21   33 |   +0.40 1160 |  +19.12  220 |  Oregon St.
 132  Nikola Kusturica          =  +3.61      321  |   +1.73  320 |   +1.88  161 |  +19.84  192 |  UCLA
 133  Trey Kaufman-Renn         =  +3.60      289  |   +0.97  727 |   +2.63   39 |  +18.11  259 |  Kansas
 134  Semaj Stampley            =  +3.60      210  |   +3.59   15 |   +0.00 1627 |  +16.33  323 |  South Dakota St.
 135  Justin Ray                =  +3.58      316  |   +3.93    9 |   -0.35 2007 |  +19.26  214 |  Wake Forest
 136  Jackson Shelstad          =  +3.57      392  |   +1.31  509 |   +2.25   79 |  +10.10  716 |  Louisville
 137  Tim Ibukunoluwa           =  +3.55      470  |   +2.39  126 |   +1.16  490 |  +10.07  720 |  Siena
 138  JJ Mandaquit              =  +3.54      353  |   +1.83  282 |   +1.71  208 |  +16.20  332 |  Arizona
 139  Nikos Chitikoudis         =  +3.54      192  |   +0.98  721 |   +2.56   46 |  +22.03  125 |  Xavier
 140  Gavin Hightower           =  +3.53      225  |   -0.32 1979 |   +3.84    4 |  +18.48  244 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  BJ Davis                  =  +3.53      361  |   +1.14  610 |   +2.39   59 |  +11.56  604 |  Creighton
 142  Kur Teng                  =  +3.52      172  |   +2.66   77 |   +0.86  732 |  +24.10   80 |  Michigan St.
 143  Paul Djobet               =  +3.52      373  |   +2.00  224 |   +1.51  300 |  +18.52  242 |  Texas St.
 144  Sam Alexis                =  +3.51      201  |   +2.60   84 |   +0.91  695 |  +25.22   59 |  Indiana
 145  Berke Buyuktuncel         =  +3.51      272  |   +2.48  105 |   +1.03  591 |  +27.09   34 |  Vanderbilt
 146  Josh Hubbard              =  +3.51      383  |   +1.81  287 |   +1.70  213 |  +12.13  562 |  Mississippi St.
 147  Seth Trimble              =  +3.50      246  |   +2.16  176 |   +1.34  401 |  +11.21  628 |  Louisville
 148  Vincent Iwuchukwu         =  +3.49      295  |   +3.57   17 |   -0.08 1725 |  +17.50  278 |  Georgetown
 149  Dame Sarr                 =  +3.48      305  |   +1.29  525 |   +2.19   93 |  +17.20  289 |  Duke
 150  Ilias Kamardine           =  +3.48      310  |   +1.14  605 |   +2.34   68 |  +21.43  148 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Kingston Tosi             =  +3.48      294  |   +2.34  136 |   +1.14  509 |  +25.96   45 |  Utah St.
 152  Rodney Rice               =  +3.48      379  |   +1.78  304 |   +1.70  212 |  +15.97  347 |  Southern California
 153  Kellen Pickett            =  +3.47      310  |   +2.28  146 |   +1.18  474 |  +14.96  402 |  Wright St.
 154  Damarius Owens            =  +3.47      183  |   +1.31  513 |   +2.15  100 |  +26.39   39 |  Marquette
 155  Damon Wilkinson           =  +3.46      194  |   +1.68  342 |   +1.78  185 |  +22.48  114 |  Nebraska
 156  Mercy Miller              =  +3.46      337  |   +2.68   75 |   +0.78  793 |  +20.09  186 |  Houston
 157  Jackson McAndrew          =  +3.45      242  |   +3.22   32 |   +0.23 1364 |  +15.78  353 |  Creighton
 158  Jayden Leverett           =  +3.45      101  |   +1.46  422 |   +1.99  131 |  +39.04    1 |  Vanderbilt
 159  Xavion Staton             =  +3.44      288  |   +3.09   40 |   +0.35 1218 |  +21.25  155 |  Oregon St.
 160  Jacob Cofie               =  +3.44      262  |   +0.66 1016 |   +2.78   29 |  +19.10  221 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Omari Witherspoon         =  +3.43      268  |   +0.46 1192 |   +2.97   20 |  +22.80  105 |  George Washington
 162  Tyshawn Archie            =  +3.42      137  |   +1.27  539 |   +2.16   99 |  +34.14    3 |  Texas A&M
 163  Alex Condon               =  +3.42      313  |   +1.99  232 |   +1.43  344 |  +14.89  404 |  Florida
 164  Quentin Jones             =  +3.41      379  |   +2.92   51 |   +0.49 1074 |  +14.15  436 |  Saint Louis
 165  Seydou Traore             =  +3.40      223  |   +2.24  156 |   +1.16  500 |  +22.61  110 |  West Virginia
 166  Will Hornseth             =  +3.39      288  |   +2.50  102 |   +0.89  709 |  +27.65   30 |  Utah St.
 167  Nick Dorn                 =  +3.38      254  |   +1.81  286 |   +1.57  264 |  +24.78   65 |  Miami (FL)
 168  David Iweze               =  +3.38      114  |   +2.18  170 |   +1.20  469 |  +32.18   11 |  Cincinnati
 169  Keyshawn Hall             =  +3.38      384  |   +2.49  104 |   +0.89  712 |  +17.62  273 |  St. John's (NY)
 170  Na'jai Hines              =  +3.36      247  |   +2.55   93 |   +0.81  771 |  +19.98  188 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Lovro Urbiha              =  +3.33      276  |   +1.86  266 |   +1.48  317 |  +21.59  139 |  George Washington
 172  Braedan Lue               =  +3.33      179  |   +1.25  553 |   +2.08  114 |  +18.72  236 |  Tennessee
 173  Latrell Allmond           =  +3.33      187  |   +1.64  356 |   +1.69  216 |  +23.67   88 |  Oklahoma St.
 174  Somto Cyril               =  +3.31      267  |   +1.36  478 |   +1.95  140 |  +26.49   37 |  Miami (FL)
 175  Junior County             =  +3.31      185  |   +1.80  295 |   +1.51  302 |  +21.38  150 |  UConn
 176  Mo Dioubate               =  +3.30      270  |   +1.89  256 |   +1.40  363 |  +21.37  151 |  LSU
 177  Dante Allen               =  +3.29      372  |   +1.67  347 |   +1.63  238 |  +22.18  120 |  Miami (FL)
 178  Miles Heide               =  +3.29      198  |   +1.10  637 |   +2.20   91 |  +21.74  136 |  Virginia Tech
 179  Preston Edmead            =  +3.28      367  |   +3.77   12 |   -0.48 2163 |  +16.57  314 |  NC State
 180  Armelo Boone              =  +3.26      281  |   +0.95  744 |   +2.31   72 |   +8.93  793 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Blake Harper              =  +3.25      310  |   +2.15  180 |   +1.09  542 |  +14.27  428 |  VCU
 182  Solomon Callaghan         =  +3.25      302  |   +2.04  213 |   +1.20  466 |  +25.54   52 |  Utah St.
 183  Flory Bidunga             =  +3.24      345  |   +2.34  135 |   +0.90  701 |  +10.08  719 |  Louisville
 184  London Jemison            =  +3.24      216  |   +3.41   19 |   -0.17 1820 |  +14.98  398 |  Alabama
 185  Chauncey Wiggins          =  +3.23      155  |   +2.30  142 |   +0.94  675 |  +16.42  317 |  Gonzaga
 186  Dra Gibbs-Lawhorn         =  +3.22      296  |   +1.07  651 |   +2.16   98 |  +20.94  163 |  Texas Tech
 187  Abass Bodija              =  +3.22      262  |   +0.85  828 |   +2.37   61 |  +13.86  454 |  Fordham
 188  Corey Hadnot II           =  +3.22      209  |   +1.36  481 |   +1.86  164 |  +23.98   83 |  Houston
 189  MJ Collins                =  +3.22      298  |   +1.68  344 |   +1.54  283 |  +18.66  238 |  Cincinnati
 190  William Berg              =  +3.21      270  |   +1.83  283 |   +1.38  373 |  +14.96  401 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Samet Yigitoglu           =  +3.20      235  |   +1.40  453 |   +1.80  180 |  +24.23   75 |  Indiana
 192  Derek Dixon               =  +3.19      361  |   +1.73  318 |   +1.46  324 |  +15.51  365 |  Arizona
 193  Collin Chandler           =  +3.19      268  |   +3.33   26 |   -0.15 1797 |  +19.33  209 |  BYU
 194  Trent Pierce              =  +3.18      270  |   +1.80  294 |   +1.38  375 |  +19.50  202 |  Missouri
 195  Chance Westry             =  +3.18      228  |   +1.53  395 |   +1.64  230 |  +19.67  194 |  Xavier
 196  Elijah Williams           =  +3.18      206  |   +2.33  137 |   +0.85  740 |  +20.45  175 |  Baylor
 197  Jaylen Crocker-Johnson    =  +3.17      345  |   +2.75   68 |   +0.43 1140 |  +12.77  518 |  Minnesota
 198  Brock Harding             =  +3.17      372  |   +2.41  119 |   +0.76  811 |  +14.71  410 |  TCU
 199  Chase McCarty             =  +3.16      198  |   +0.81  869 |   +2.35   65 |  +21.41  149 |  Houston
 200  Gustav Winther            =  +3.16      203  |   +2.09  203 |   +1.07  562 |  +10.35  694 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Benjamin Bill             =  +3.15      302  |   +2.31  139 |   +0.84  752 |  +13.18  493 |  St. Bonaventure
 202  Jamichael Davis           =  +3.14      226  |   +2.55   95 |   +0.59  957 |  +15.61  357 |  Rutgers
 203  Tyler Betsey              =  +3.14      336  |   +2.18  169 |   +0.96  645 |  +17.23  287 |  BYU
 204  Ben Roseborough           =  +3.13      275  |   +2.10  199 |   +1.04  588 |  +12.94  505 |  Towson
 205  Joel Foxwell              =  +3.13      375  |   +1.39  459 |   +1.74  198 |  +13.72  462 |  Arizona St.
 206  RJ Keene                  =  +3.12      138  |   +1.54  390 |   +1.58  263 |  +24.51   68 |  NC State
 207  Brooks Bahr               =  +3.12      171  |   +1.58  382 |   +1.54  277 |  +21.07  159 |  BYU
 208  Rodney Brown Jr.          =  +3.11      232  |   +0.97  729 |   +2.14  104 |  +16.39  318 |  Seton Hall
 209  Brenen Lorient            =  +3.10      278  |   +2.21  163 |   +0.89  711 |  +19.97  190 |  West Virginia
 210  Ryder Frost               =  +3.10      172  |   +1.50  408 |   +1.60  247 |  +26.47   38 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Juke Harris               =  +3.10      294  |   +0.98  712 |   +2.12  106 |  +13.19  492 |  Tennessee
 212  Mason Williams            =  +3.10      201  |   +2.16  178 |   +0.94  667 |  +15.33  376 |  Kentucky
 213  Connor May                =  +3.10      161  |   +0.70  983 |   +2.40   58 |   +9.66  740 |  Yale
 214  Michael Gray Jr.          =  +3.09      192  |   +0.99  707 |   +2.10  108 |  +15.93  348 |  Wichita St.
 215  Christian Collins         =  +3.09      191  |   +1.35  488 |   +1.74  196 |  +18.84  232 |  Southern California
 216  Sonny Wilson              =  +3.08      438  |   +3.22   31 |   -0.14 1788 |  +10.69  668 |  South Fla.
 217  Gavin Walsh               =  +3.06      313  |   +2.81   60 |   +0.25 1342 |  +11.77  586 |  UNCW
 218  Dylan Mingo               =  +3.06      248  |   +1.37  468 |   +1.68  219 |  +17.87  266 |  Baylor
 219  Tyler Boston              =  +3.06      322  |   +0.10 1580 |   +2.96   21 |  +15.25  380 |  Seattle U
 220  Jordan Butler             =  +3.05      157  |   +1.66  348 |   +1.39  369 |  +18.59  239 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  KJ Lewis                  =  +3.05      303  |   +1.32  506 |   +1.73  201 |  +17.40  281 |  Southern California
 222  Kyler Theophile           =  +3.05      247  |   +1.84  275 |   +1.21  460 |  +12.01  569 |  Kennesaw St.
 223  Warren Keel               =  +3.05      258  |   +1.95  242 |   +1.10  541 |   +2.66 1326 |  Radford
 224  Vangelis Zougris          =  +3.05      346  |   +2.87   54 |   +0.17 1433 |  +11.50  608 |  Saint Mary's (CA)
 225  Anthony Robinson II       =  +3.04      230  |   +1.87  262 |   +1.17  486 |  +20.35  179 |  Florida St.
 226  Isiah Harwell             =  +3.03      285  |   +2.45  110 |   +0.58  980 |  +12.24  549 |  Gonzaga
 227  Kimani Hamilton           =  +3.03      278  |   +1.57  384 |   +1.46  325 |  +13.87  453 |  Mississippi St.
 228  Efrem Johnson             =  +3.03      211  |   +2.13  192 |   +0.89  707 |  +18.88  230 |  Virginia Tech
 229  Tomislav Buljan           =  +3.02      261  |   +2.37  129 |   +0.65  911 |  +13.70  463 |  Maryland
 230  Jalen Stokes              =  +3.02      285  |   +1.38  464 |   +1.64  234 |  +11.27  622 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Churchill Abass           =  +3.01      172  |   +2.30  141 |   +0.71  864 |  +13.23  486 |  UCF
 232  Jesse McCulloch           =  +3.01       90  |   +1.75  310 |   +1.26  442 |  +28.63   26 |  Michigan St.
 233  Isaac Carr                =  +3.01      274  |   +1.28  535 |   +1.73  200 |  +18.15  256 |  Wake Forest
 234  Ahmad Nowell              =  +3.01      229  |   +2.29  143 |   +0.71  862 |  +17.78  269 |  VCU
 235  Isaac Garrett             =  +2.99      291  |   +2.13  193 |   +0.85  738 |  +18.95  227 |  High Point
 236  Trevan Leonhardt          =  +2.98      190  |   +2.10  200 |   +0.88  714 |  +23.85   84 |  Nebraska
 237  Luke Ertel                =  +2.98      223  |   +2.29  144 |   +0.69  886 |  +11.25  624 |  Purdue
 238  Jalen Reece               =  +2.97      159  |   +1.23  563 |   +1.74  193 |  +26.24   40 |  Texas A&M
 239  DJ Hall                   =  +2.96      361  |   +2.43  117 |   +0.54 1023 |  +17.21  288 |  Texas St.
 240  Thierry Darlan            =  +2.96      241  |   +3.35   25 |   -0.39 2058 |  +11.14  634 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Garrett Sundra            =  +2.95      281  |   +1.63  362 |   +1.33  408 |  +11.72  591 |  James Madison
 242  Arafan Diane              =  +2.95      177  |   +1.12  622 |   +1.83  174 |  +25.20   60 |  Houston
 243  Chance Mallory            =  +2.95      314  |   +2.71   72 |   +0.24 1350 |  +20.35  180 |  Virginia
 244  Nasir Meyer               =  +2.94      336  |   +1.40  456 |   +1.55  272 |  +14.25  431 |  Wyoming
 245  DeWayne Brown II          =  +2.92      322  |   +0.72  947 |   +2.19   94 |  +11.21  630 |  Tennessee
 246  Karson Templin            =  +2.92      252  |   +2.56   90 |   +0.35 1220 |  +25.89   47 |  Utah St.
 247  Armoni Zeigler            =  +2.91      376  |   +1.27  537 |   +1.64  232 |  +13.52  474 |  Boston College
 248  Damari Wheeler-Thomas     =  +2.91      361  |   +2.56   92 |   +0.36 1214 |  +13.65  465 |  Boise St.
 249  Delrecco Gillespie        =  +2.91      267  |   +1.14  609 |   +1.77  189 |  +18.95  228 |  Houston
 250  Jack Stanton              =  +2.91      268  |   +2.17  173 |   +0.74  835 |   +7.39  920 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Juan Fernández            =  +2.91      292  |   +1.25  555 |   +1.66  223 |  +13.96  443 |  South Carolina
 252  Jonathan Powell           =  +2.90      430  |   +1.12  620 |   +1.78  186 |  +13.57  471 |  Pittsburgh
 253  Ismaila Diagne            =  +2.89      256  |   +0.70  982 |   +2.19   92 |  +10.32  698 |  San Francisco
 254  Nolan Adekunle            =  +2.89      268  |   +1.86  265 |   +1.03  590 |  +22.62  109 |  Virginia
 255  Taj DeGourville           =  +2.88      191  |   +1.45  433 |   +1.43  342 |  +19.47  205 |  Nebraska
 256  Aidan Mahaney             =  +2.88      218  |   +1.84  271 |   +1.04  587 |  +17.37  282 |  UC Santa Barbara
 257  Jarin Stevenson           =  +2.88      298  |   +1.46  421 |   +1.41  356 |   +9.62  743 |  North Carolina
 258  Jasper Johnson            =  +2.87      159  |   +0.99  711 |   +1.89  157 |  +15.72  355 |  Oregon
 259  Caden Hinker              =  +2.87      256  |   +2.87   55 |   -0.01 1640 |  +12.83  512 |  Lamar University
 260  DJ Thomas                 =  +2.85      269  |   +0.27 1394 |   +2.58   43 |  +17.29  285 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  François Wibaut           =  +2.85      203  |   +1.68  343 |   +1.17  488 |  +13.07  500 |  Penn St.
 262  Kellen Thames             =  +2.85      280  |   +1.05  663 |   +1.80  181 |  +17.07  293 |  Saint Louis
 263  Kenny Noland              =  +2.84      145  |   +0.77  895 |   +2.07  119 |  +17.71  270 |  Michigan
 264  Sebastian Wilkins         =  +2.84      191  |   +0.94  760 |   +1.90  153 |  +18.23  252 |  Duke
 265  John Blackwell            =  +2.83      315  |   +0.81  862 |   +2.02  127 |  +14.98  399 |  Duke
 266  Jayden Reid               =  +2.82      422  |   +1.52  401 |   +1.31  418 |   +4.72 1139 |  Memphis
 267  Christian Bliss           =  +2.82      235  |   +1.16  601 |   +1.66  224 |  +15.18  387 |  Stanford
 268  Riley Allenspach          =  +2.81      141  |   +2.65   79 |   +0.17 1436 |  +25.37   56 |  Cincinnati
 269  Luke Almodovar            =  +2.81      293  |   +2.45  112 |   +0.36 1204 |   +4.63 1147 |  Memphis
 270  Rowan Brumbaugh           =  +2.81      244  |   +1.38  463 |   +1.42  352 |  +15.20  383 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Bruce Branch III          =  +2.81      353  |   +0.17 1499 |   +2.63   38 |  +16.89  302 |  BYU
 272  Chase Thompson            =  +2.79      317  |   +0.84  842 |   +1.95  139 |   +7.86  881 |  Clemson
 273  Rylan Griffen             =  +2.78      267  |   +0.02 1661 |   +2.77   30 |  +14.99  397 |  Texas A&M
 274  Billy Richmond III        =  +2.78      344  |   +1.72  323 |   +1.07  571 |  +14.54  420 |  Arkansas
 275  Jason Schofield           =  +2.78      214  |   +2.14  188 |   +0.65  915 |  +12.55  535 |  Loyola Chicago
 276  Aiden Sherrell            =  +2.78      323  |   +1.79  298 |   +0.99  623 |  +21.90  131 |  Indiana
 277  Isaiah Denis              =  +2.77      113  |   +1.42  448 |   +1.35  392 |  +21.26  154 |  North Carolina
 278  Tahj Staveskie            =  +2.77      251  |   +0.67 1005 |   +2.09  110 |  +12.91  509 |  Akron
 279  Khadim Mboup              =  +2.76      213  |   +0.82  858 |   +1.94  143 |  +19.04  223 |  BYU
 280  Jakai Newton              =  +2.76      331  |   +0.55 1099 |   +2.21   90 |   +6.16 1007 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Darin Smith, Jr.          =  +2.76      206  |   +2.53   97 |   +0.23 1368 |  +16.03  342 |  Rutgers
 282  Andrija Jelavic           =  +2.76      288  |   +1.66  349 |   +1.09  544 |  +12.18  557 |  Ohio St.
 283  Malik Presley             =  +2.75      143  |   +1.40  450 |   +1.35  395 |  +23.76   86 |  George Mason
 284  Nick Janowski             =  +2.75      368  |   +1.42  444 |   +1.32  411 |  +14.55  419 |  Davidson
 285  Acaden Lewis              =  +2.74      426  |   +1.49  409 |   +1.25  445 |  +22.02  127 |  Miami (FL)
 286  Luigi Suigo               =  +2.73      259  |   +0.77  898 |   +1.96  136 |  +11.73  589 |  Villanova
 287  Jeremiah Wilkinson        =  +2.73      212  |   +0.90  791 |   +1.82  176 |  +20.84  167 |  Arkansas
 288  Trent Perry               =  +2.71      309  |   +0.66 1014 |   +2.05  122 |  +19.64  196 |  UCLA
 289  Chris Howell              =  +2.71      194  |   +1.50  407 |   +1.21  463 |  +16.06  340 |  New Mexico
 290  George Kimble III         =  +2.70      198  |   +1.46  425 |   +1.24  449 |  +19.27  213 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Isaiah West               =  +2.69      230  |   +0.01 1676 |   +2.69   35 |   +9.36  753 |  Belmont
 292  Felix Kossaras            =  +2.69      240  |   +0.96  735 |   +1.73  199 |  +22.99  101 |  George Washington
 293  Brayden Fagbemi           =  +2.69      121  |   +0.22 1453 |   +2.47   54 |  +22.12  123 |  UC Davis
 294  Cam Hutson                =  +2.69      202  |   +2.23  158 |   +0.46 1106 |  +20.25  182 |  Saint Louis
 295  Divine Ugochukwu          =  +2.69      236  |   +0.69  987 |   +2.00  130 |  +21.94  129 |  LSU
 296  Kahmare Holmes            =  +2.69      190  |   +2.05  211 |   +0.64  921 |  +20.61  172 |  DePaul
 297  Zymicah Wilkins           =  +2.69      180  |   +3.09   41 |   -0.40 2068 |  +21.51  144 |  NC State
 298  Isaac Williams            =  +2.69      236  |   +0.95  751 |   +1.74  194 |  +17.82  268 |  Baylor
 299  Oziyah Sellers            =  +2.68      365  |   +1.02  680 |   +1.66  221 |  +13.09  499 |  SMU
 300  Dimp Pernell              =  +2.68      311  |   +0.46 1205 |   +2.22   85 |  +19.56  200 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Xaivian Lee               =  +2.68      251  |   -0.26 1924 |   +2.94   22 |  +12.58  532 |  Gonzaga
 302  Braden Hausen             =  +2.68      309  |   +0.84  835 |   +1.83  173 |  +17.04  295 |  High Point
 303  Tristan Reed              =  +2.67      222  |   +1.35  490 |   +1.32  413 |  +13.74  461 |  Mississippi St.
 304  Christian Brown           =  +2.66       94  |   +1.24  559 |   +1.43  351 |  +33.37    7 |  Ole Miss
 305  Brian Carter Jr.          =  +2.65      256  |   +1.21  574 |   +1.43  343 |   +4.83 1127 |  William & Mary
 306  Alvaro Folgueiras         =  +2.65      302  |   +2.05  210 |   +0.59  963 |  +10.57  677 |  Louisville
 307  Taylen Kinney             =  +2.64      299  |   +1.68  345 |   +0.97  637 |  +15.52  364 |  Kansas
 308  Alex Samodurov            =  +2.64      123  |   +0.98  715 |   +1.66  225 |  +19.17  217 |  North Carolina
 309  Marcus Scurry             =  +2.63      199  |   +1.93  245 |   +0.70  877 |  +11.57  602 |  SFA
 310  Sharron Young             =  +2.63      318  |   +0.76  912 |   +1.87  162 |   +5.85 1031 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jordan Ross               =  +2.63      283  |   +2.11  196 |   +0.51 1053 |  +11.35  619 |  California
 312  Kam Williams              =  +2.63      159  |   +0.27 1393 |   +2.36   64 |  +12.88  510 |  Kentucky
 313  Jordan Pope               =  +2.62      305  |   +1.94  244 |   +0.68  893 |  +16.19  333 |  Texas A&M
 314  Pavle Nikolic             =  +2.61      152  |   +0.72  955 |   +1.89  155 |  +24.52   67 |  Murray St.
 315  Kayden Mingo              =  +2.61      287  |   +1.60  371 |   +1.00  614 |  +13.94  445 |  Baylor
 316  Eduardo Klafke            =  +2.60      364  |   +2.69   73 |   -0.09 1733 |  +12.23  551 |  Butler
 317  Dillon Battie             =  +2.58      260  |   +2.14  186 |   +0.45 1118 |  +12.66  527 |  Wichita St.
 318  Elijah Crawford           =  +2.58      325  |   +1.42  446 |   +1.16  493 |  +11.04  640 |  Villanova
 319  Josiah Lake II            =  +2.58      359  |   +2.26  153 |   +0.32 1250 |  +17.19  290 |  Oregon St.
 320  Myles Colvin              =  +2.58      201  |   +1.54  392 |   +1.04  585 |  +19.20  215 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Rihards Vavers            =  +2.58      352  |   +1.70  338 |   +0.88  716 |   +5.53 1065 |  Memphis
 322  Talis Soulhac             =  +2.57      256  |   +0.69  990 |   +1.88  158 |  +21.92  130 |  Murray St.
 323  Mackenzie Mgbako          =  +2.56      309  |   +0.97  730 |   +1.59  251 |  +16.78  306 |  Texas A&M
 324  Dior Johnson              =  +2.56      394  |   +2.18  171 |   +0.39 1181 |   +6.84  957 |  UCF
 325  Kristian Payne            =  +2.56      123  |   +0.86  817 |   +1.69  215 |  +14.28  427 |  CSU Bakersfield
 326  Mading Kuany              =  +2.55      120  |   +0.94  764 |   +1.61  246 |  +21.52  143 |  Georgia
 327  Jerrell Colbert           =  +2.55      153  |   +1.03  671 |   +1.52  299 |  +16.80  305 |  McNeese
 328  Paul McNeil, Jr.          =  +2.55      389  |   +2.00  227 |   +0.55 1011 |  +14.56  416 |  NC State
 329  Donovan Atwell            =  +2.53      240  |   -0.02 1703 |   +2.55   47 |  +17.66  272 |  Texas Tech
 330  Josiah Moseley            =  +2.53      167  |   -0.38 2035 |   +2.90   25 |  +25.88   48 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Gavin Ward                =  +2.52      234  |   +1.76  308 |   +0.76  804 |   +4.98 1113 |  William & Mary
 332  Blue Cain                 =  +2.52      368  |   +1.35  485 |   +1.17  483 |  +11.61  600 |  Georgia
 333  Michael Cooper            =  +2.52      293  |   +1.96  240 |   +0.56 1000 |   +9.82  737 |  California
 334  Ethan Roberts             =  +2.52      310  |   +0.98  724 |   +1.54  279 |  +14.76  408 |  Notre Dame
 335  Latrell Davis             =  +2.52      289  |   +2.14  190 |   +0.38 1182 |  +13.22  488 |  San Diego St.
 336  Gabriel Pozzato           =  +2.51      204  |   +1.76  307 |   +0.75  826 |  +19.15  218 |  Xavier
 337  Daniel Culberson          =  +2.51      133  |   +0.90  798 |   +1.61  245 |  +12.69  522 |  CSUN
 338  Tru Washington            =  +2.50      343  |   +0.94  761 |   +1.56  269 |  +13.20  490 |  Xavier
 339  Colin Porter              =  +2.49      137  |   +1.38  466 |   +1.11  523 |  +21.77  135 |  Marquette
 340  Jacob Bannarbie           =  +2.48      244  |   +0.90  802 |   +1.59  253 |  +12.61  531 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Eemeli Yalaho             =  +2.48      169  |   +2.48  106 |   +0.00 1630 |  +20.21  183 |  NC State
 342  Keitenn Bristow           =  +2.48      147  |   +0.95  742 |   +1.53  286 |  +16.91  301 |  Alabama
 343  Fredrick King             =  +2.48      151  |   +2.03  220 |   +0.45 1113 |  +13.24  485 |  Creighton
 344  Evan Ipsaro               =  +2.47      270  |   +1.71  326 |   +0.76  812 |   +9.33  755 |  Miami (OH)
 345  Parker Gerrits            =  +2.46      281  |   +0.88  806 |   +1.58  260 |  +15.00  395 |  Wyoming
 346  Elijah Fisher             =  +2.45      311  |   +1.35  492 |   +1.11  533 |  +12.13  561 |  Seton Hall
 347  Emmanuel Manyuon          =  +2.45      303  |   +0.15 1522 |   +2.30   74 |  +10.17  707 |  Marshall
 348  Chaz Watson               =  +2.45      255  |   +1.83  277 |   +0.61  941 |  +10.85  656 |  Arkansas St.
 349  Kolby King                =  +2.44      203  |   +1.65  354 |   +0.79  778 |  +18.32  249 |  Auburn
 350  Tom Koppens               =  +2.44      210  |   +2.23  161 |   +0.22 1389 |   +8.70  813 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Mark Morano               =  +2.43      218  |   +1.21  581 |   +1.23  453 |  +24.16   78 |  Syracuse
 352  Kyan Evans                =  +2.43      367  |   +1.46  424 |   +0.97  633 |  +10.97  646 |  Minnesota
 353  Antwone Woolfolk          =  +2.43      232  |   +0.43 1232 |   +2.00  129 |  +10.39  690 |  Miami (OH)
 354  ROBBIE.AVILA              =  +2.42      132  |   +1.55  389 |   +0.88  723 |  +16.11  336 |  TCU
 355  Rubén Prey                =  +2.42      317  |   +0.84  841 |   +1.58  258 |  +16.29  328 |  St. John's (NY)
 356  Fred Payne                =  +2.42      309  |   +3.03   46 |   -0.62 2296 |   +9.13  774 |  Oregon
 357  Jaxon Kohler              =  +2.40      289  |   +2.07  206 |   +0.33 1238 |  +17.01  296 |  BYU
 358  Luke Wilson               =  +2.40      232  |   +1.44  440 |   +0.96  644 |  +18.81  234 |  Syracuse
 359  Lateef Patrick Jr         =  +2.40      306  |   +3.04   45 |   -0.64 2316 |  +11.30  621 |  Fordham
 360  Drew Fielder              =  +2.40      274  |   +2.45  108 |   -0.06 1688 |   +7.24  932 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Torey Alston              =  +2.39      252  |   +2.83   58 |   -0.44 2112 |  +15.07  392 |  VCU
 362  Rakim Chaney              =  +2.39      307  |   +0.84  836 |   +1.55  274 |   +7.53  908 |  Valparaiso
 363  Jake Fiegen               =  +2.38      347  |   +0.23 1436 |   +2.15  102 |  +10.60  675 |  Villanova
 364  Ben Kopetzki              =  +2.37      308  |   +1.26  541 |   +1.11  529 |   +5.20 1094 |  App State
 365  Joson Sanon               =  +2.37      240  |   +1.80  293 |   +0.57  985 |  +20.44  176 |  West Virginia
 366  Patton Pinkins            =  +2.37      282  |   +0.69  993 |   +1.68  220 |  +20.42  178 |  Ole Miss
 367  Jacob Patrick             =  +2.36       97  |   +1.36  482 |   +1.00  611 |  +24.42   70 |  SMU
 368  Jake Ensminger            =  +2.35      348  |   +0.73  943 |   +1.62  240 |   +8.70  812 |  Santa Clara
 369  Jan Vide                  =  +2.35      116  |   +0.52 1132 |   +1.83  175 |  +25.53   53 |  Virginia
 370  Kamrin Oriol              =  +2.35      162  |   +1.75  309 |   +0.59  967 |  +15.50  366 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Jacobe Coleman            =  +2.34      307  |   +0.50 1156 |   +1.84  171 |   +0.33 1543 |  Sam Houston
 372  Amari Evans               =  +2.34      208  |   +1.83  276 |   +0.50 1066 |  +25.31   57 |  Texas
 373  Jaylon Dean-Vines         =  +2.34      204  |   +1.47  417 |   +0.87  726 |  +12.49  540 |  McNeese
 374  Willie Burnett III        =  +2.33       94  |   +0.94  768 |   +1.39  366 |  +25.13   61 |  Mississippi St.
 375  Jaden Toombs              =  +2.33      302  |   +1.89  258 |   +0.44 1125 |  +14.61  413 |  SMU
 376  Braden East               =  +2.33      132  |   +1.12  621 |   +1.21  462 |  +25.44   55 |  Houston
 377  Garwey Dual               =  +2.33      175  |   +1.36  474 |   +0.97  640 |  +14.98  400 |  Syracuse
 378  Tahaad Pettiford          =  +2.32      255  |   +1.90  255 |   +0.42 1145 |  +16.55  315 |  Auburn
 379  Martin Carrere            =  +2.32      119  |   +1.29  524 |   +1.03  595 |  +28.18   29 |  Virginia
 380  Xzayvier Brown            =  +2.31      274  |   +0.70  976 |   +1.61  244 |   +8.87  799 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Terry Copeland Jr.        =  +2.31      169  |   -0.03 1715 |   +2.35   66 |  +16.82  304 |  Seton Hall
 382  Jakub Nečas               =  +2.31      278  |   +0.77  896 |   +1.54  282 |  +14.99  396 |  South Carolina
 383  Matas Deniusas            =  +2.30      241  |   +1.21  575 |   +1.09  545 |  +16.24  330 |  Rhode Island
 384  Drew Cooper               =  +2.30      154  |   +1.11  631 |   +1.19  473 |   +2.31 1352 |  Southeast Mo. St.
 385  Robert Miller III         =  +2.30      198  |   +1.38  467 |   +0.92  685 |  +22.85  104 |  Miami (FL)
 386  Trent Lincoln             =  +2.30      145  |   +0.23 1444 |   +2.07  116 |  +22.56  111 |  TCU
 387  Azavier Robinson          =  +2.30      193  |   +2.52  100 |   -0.22 1869 |  +21.85  133 |  UCLA
 388  Jordan Burks              =  +2.29      268  |   +2.38  127 |   -0.09 1731 |  +15.54  362 |  Oklahoma St.
 389  Jean Aranguren            =  +2.29      265  |   +1.70  334 |   +0.59  969 |  +19.98  187 |  George Washington
 390  Mantas Juzenas            =  +2.29      418  |   +2.10  198 |   +0.19 1420 |   +9.00  786 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Dominick Stewart          =  +2.28      320  |   +1.46  429 |   +0.83  757 |   +8.30  840 |  Richmond
 392  Tylik Weeks               =  +2.28      375  |   +1.13  616 |   +1.15  502 |   +4.14 1199 |  Memphis
 393  Jonah Butler              =  +2.28      141  |   +1.33  499 |   +0.95  656 |  +15.28  378 |  Stony Brook
 394  Caleb Williams            =  +2.28      255  |   +1.70  335 |   +0.58  979 |  +15.42  371 |  Georgetown
 395  James Scott               =  +2.27      318  |   +1.71  331 |   +0.57  987 |  +12.09  563 |  Georgia
 396  Chris Davis Jr            =  +2.27      384  |   +1.75  312 |   +0.52 1044 |  +10.09  718 |  South Fla.
 397  Austin Herro              =  +2.27      250  |   +1.81  290 |   +0.46 1103 |   +9.20  771 |  St. Thomas (MN)
 398  Baraka Okojie             =  +2.27      302  |   +0.38 1278 |   +1.89  156 |  +15.49  368 |  George Mason
 399  Miro Little               =  +2.27      196  |   +0.65 1023 |   +1.62  242 |  +16.62  312 |  UC Santa Barbara
 400  Jalen Haynes              =  +2.27      325  |   +2.06  209 |   +0.21 1396 |   +8.78  806 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Kalu Anya                 =  +2.26      160  |   +0.61 1055 |   +1.65  229 |  +22.30  118 |  Virginia
 402  Derin Saran               =  +2.25      341  |   +2.67   76 |   -0.41 2075 |   +8.08  862 |  Richmond
 403  Sebastian Rancik          =  +2.25      380  |   +2.32  138 |   -0.07 1705 |  +14.69  411 |  Florida St.
 404  Gallagher Placide         =  +2.25      250  |   +1.22  571 |   +1.03  594 |  +18.99  225 |  Wake Forest
 405  Keyshuan Tillery          =  +2.24      357  |   +1.99  234 |   +0.26 1336 |  +10.01  724 |  Charlotte
 406  Tyler Johnson             =  +2.24      242  |   +0.70  975 |   +1.54  278 |  +15.88  350 |  Virginia Tech
 407  Bryson Tiller             =  +2.24      294  |   +1.08  641 |   +1.16  496 |  +16.61  313 |  Missouri
 408  Luke Moore                =  +2.24      264  |   +0.83  852 |   +1.42  354 |   +0.57 1505 |  Central Ark.
 409  Davion Thompson           =  +2.24      299  |   +2.09  202 |   +0.15 1457 |  +14.93  403 |  Arkansas
 410  Matt Able                 =  +2.24      317  |   +2.06  208 |   +0.18 1429 |   +7.89  876 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Lefteris Liotopoulos      =  +2.23      192  |   +0.98  722 |   +1.25  444 |  +18.33  247 |  St. John's (NY)
 412  Khaden Bennett            =  +2.23      321  |   +1.81  289 |   +0.42 1143 |  +13.10  497 |  Wyoming
 413  Antwane Daniels           =  +2.23      148  |   +0.15 1530 |   +2.08  115 |  +13.21  489 |  Kennesaw St.
 414  Christian Gurdak          =  +2.22      253  |   +2.14  187 |   +0.09 1531 |  +11.69  596 |  Rutgers
 415  Micah Robinson            =  +2.22      365  |   +2.04  214 |   +0.18 1427 |  +12.99  503 |  TCU
 416  Carmelo Pacheco           =  +2.22      240  |   +3.12   38 |   -0.90 2563 |   +8.26  844 |  UCF
 417  Samis Calderon            =  +2.22      264  |   +0.30 1361 |   +1.92  145 |  +12.74  519 |  Butler
 418  Kanon Catchings           =  +2.22      337  |   +1.13  614 |   +1.09  547 |  +10.93  649 |  Georgia
 419  Aaron Bradshaw            =  +2.21      193  |   +0.80  876 |   +1.42  355 |   +5.80 1034 |  Tennessee St.
 420  Jaden Matingou            =  +2.20      190  |   +0.34 1315 |   +1.86  165 |  +10.75  664 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Bol Agu                   =  +2.20      207  |   +1.01  691 |   +1.19  471 |   +2.69 1321 |  FDU
 422  Bryson Howard             =  +2.20       94  |   +0.74  923 |   +1.46  327 |  +23.52   95 |  Duke
 423  Nikola Dzepina            =  +2.20      328  |   +1.44  439 |   +0.76  810 |   +6.61  969 |  Washington
 424  Andrija Grbovic           =  +2.20      145  |   +0.84  837 |   +1.36  388 |  +19.53  201 |  Oklahoma St.
 425  Jalen Cox                 =  +2.19      137  |   +0.41 1249 |   +1.78  184 |  +24.22   77 |  Southern California
 426  Tyler Perkins             =  +2.19      355  |   +0.11 1573 |   +2.09  112 |   +9.24  767 |  Villanova
 427  Fedor Zugic               =  +2.19      235  |   +0.65 1024 |   +1.54  280 |  +11.24  625 |  Santa Clara
 428  Blake Buchanan            =  +2.19      214  |   +0.10 1577 |   +2.09  113 |  +20.74  170 |  Iowa St.
 429  Jahari Williamson         =  +2.19      303  |   +0.31 1353 |   +1.88  160 |   +7.76  889 |  Pepperdine
 430  Wes Enis                  =  +2.18      386  |   +1.58  380 |   +0.59  962 |   +8.82  804 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Jahnathan Lamothe         =  +2.18      240  |   +0.48 1169 |   +1.69  214 |  +10.17  706 |  UNCW
 432  Cade Phillips             =  +2.17      125  |   +0.51 1138 |   +1.66  226 |  +30.42   19 |  Texas A&M
 433  Dylan Grant               =  +2.17      213  |   +0.46 1200 |   +1.71  209 |  +14.48  422 |  Charlotte
 434  Kalek House               =  +2.16      227  |   +0.68 1001 |   +1.48  312 |  +13.59  468 |  Xavier
 435  Elyjah Freeman            =  +2.16      302  |   +1.31  510 |   +0.85  745 |  +20.58  174 |  Texas
 436  Kaspar Sepp               =  +2.16      221  |   +1.34  495 |   +0.82  761 |   +8.86  800 |  Cornell
 437  Franck Kepnang            =  +2.16       98  |   -0.07 1749 |   +2.23   84 |  +17.91  265 |  Kentucky
 438  Colben Landrew            =  +2.16      325  |   +1.16  603 |   +1.00  612 |  +13.88  452 |  UConn
 439  Shaun Arnold              =  +2.16      206  |   +0.98  718 |   +1.18  479 |  +10.26  700 |  Tennessee Tech
 440  Jordan Smith Jr           =  +2.16      303  |   +2.31  140 |   -0.16 1809 |  +12.62  530 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Markus Burton             =  +2.15      310  |   +1.83  280 |   +0.32 1254 |  +19.29  210 |  Indiana
 442  Amarri Monroe             =  +2.15      230  |   +2.23  159 |   -0.08 1721 |  +18.82  233 |  Syracuse
 443  Jaylen Lawal              =  +2.14      268  |   +0.78  892 |   +1.37  382 |  +13.58  469 |  Tulsa
 444  Shon Abaev                =  +2.14      191  |   +0.94  766 |   +1.20  464 |  +21.85  132 |  Florida St.
 445  Terrence Hill Jr.         =  +2.14      305  |   +0.07 1609 |   +2.07  117 |  +10.62  674 |  Tennessee
 446  Tavari Johnson            =  +2.14      300  |   +1.75  311 |   +0.39 1176 |   +5.15 1096 |  Col. of Charleston
 447  Logan Carey               =  +2.13      183  |   +1.07  646 |   +1.06  573 |  +14.08  437 |  Saint Joseph's
 448  Roko Prkačin              =  +2.13      302  |   +2.19  168 |   -0.06 1691 |   +7.74  890 |  Penn St.
 449  Fawaz "Tacko" Ifaola      =  +2.13      177  |   +2.01  222 |   +0.12 1489 |  +10.21  703 |  Fla. Atlantic
 450  Chris Loofe               =  +2.13      238  |   +0.72  946 |   +1.41  361 |  +15.11  390 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Ted Neal                  =  +2.13      178  |   +0.90  794 |   +1.23  452 |   +9.26  763 |  App State
 452  Dillan Shaw               =  +2.13      380  |   +1.43  442 |   +0.69  880 |  +12.00  570 |  Arizona St.
 453  Jahari Long               =  +2.12      291  |   +0.48 1173 |   +1.64  233 |  +11.86  580 |  Wichita St.
 454  Darrion Williams          =  +2.12      254  |   +1.35  487 |   +0.77  803 |  +16.38  319 |  Texas Tech
 455  Caleb Williams            =  +2.11      194  |   +1.96  239 |   +0.15 1462 |  +16.13  334 |  Auburn
 456  Jaden Henley              =  +2.11      321  |   -0.26 1931 |   +2.37   60 |  +11.72  592 |  Grand Canyon
 457  Aaron McGee               =  +2.11      296  |   +1.11  635 |   +1.00  616 |  +10.71  667 |  Arkansas St.
 458  Frankquon Sherman         =  +2.10      218  |   +0.63 1043 |   +1.47  318 |  +17.84  267 |  High Point
 459  Anthony Brown Jr          =  +2.10      182  |   +0.66 1013 |   +1.44  340 |  +24.34   72 |  Vanderbilt
 460  Jaxon Johnson             =  +2.10      161  |   +1.11  633 |   +0.99  625 |  +11.03  642 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Anthony Felesi            =  +2.10      322  |   -0.12 1793 |   +2.22   86 |  +15.03  394 |  Oklahoma St.
 462  Gabe Oldham               =  +2.09      228  |   +0.94  755 |   +1.15  503 |   +5.76 1037 |  Drake
 463  Arminas Vilkas            =  +2.09      246  |   +1.36  477 |   +0.73  836 |   +7.38  921 |  UT Martin
 464  Denzel Aberdeen           =  +2.09      302  |   +2.07  207 |   +0.03 1597 |  +12.13  560 |  Florida
 465  Petar Majstorovic         =  +2.09      299  |   +1.55  388 |   +0.54 1015 |   +7.88  877 |  Pepperdine
 466  Jojo McIver               =  +2.09      252  |   +0.81  866 |   +1.28  429 |   +6.66  967 |  Colorado St.
 467  Jason Crowe Jr            =  +2.08      344  |   +1.33  500 |   +0.75  820 |  +15.81  351 |  Missouri
 468  Peyton Law                =  +2.08      223  |   +0.53 1116 |   +1.55  271 |   +6.11 1011 |  South Alabama
 469  Jacob Lanier              =  +2.08      101  |   +1.11  634 |   +0.97  630 |  +27.45   32 |  Nebraska
 470  Trey Parker               =  +2.07      257  |   +0.22 1450 |   +1.85  168 |  +12.45  542 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Joah Chappelle            =  +2.07      200  |   +0.77  904 |   +1.30  419 |   +7.64  895 |  Tulane
 472  Brandon Lee               =  +2.07      294  |   +2.25  155 |   -0.17 1827 |   +9.19  773 |  James Madison
 473  Cole Franklin             =  +2.07      232  |   +1.15  604 |   +0.92  692 |   +7.47  911 |  North Texas
 474  Christian Hammond         =  +2.06      279  |   +1.92  248 |   +0.14 1469 |  +15.73  354 |  NC State
 475  Austin Rapp               =  +2.05      224  |   +1.26  545 |   +0.79  777 |   +9.03  784 |  Wisconsin
 476  CJ Brown                  =  +2.05      298  |   +0.97  726 |   +1.08  558 |  +16.44  316 |  High Point
 477  Derwin Hodge              =  +2.05      185  |   +0.58 1073 |   +1.46  322 |   +3.91 1226 |  South Carolina St.
 478  Aden Holloway             =  +2.05      315  |   +1.71  328 |   +0.34 1231 |   +4.12 1201 |  Alabama
 479  Rueben Chinyelu           =  +2.04      259  |   +2.59   86 |   -0.54 2226 |  +13.88  450 |  Florida
 480  Layne Taylor              =  +2.04      407  |   +0.89  803 |   +1.15  507 |   +6.94  953 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Joe Sterling              =  +2.04      154  |   +1.30  520 |   +0.74  834 |  +24.23   76 |  Texas
 482  Malique Ewin              =  +2.03      249  |   +2.24  157 |   -0.21 1860 |   +9.27  762 |  Oregon
 483  Ayden Evans               =  +2.03      251  |   +0.32 1340 |   +1.72  207 |   +1.10 1459 |  Maine
 484  Jovan Milicevic           =  +2.03      314  |   +0.74  929 |   +1.29  423 |  +13.61  467 |  Xavier
 485  Aginaldo Neto             =  +2.03      383  |   +1.14  606 |   +0.89  710 |  +11.39  616 |  Boise St.
 486  Jonah Hinton              =  +2.03      300  |   +1.71  329 |   +0.32 1259 |  +13.94  446 |  Rhode Island
 487  Ege Demir                 =  +2.02      207  |   +1.01  686 |   +1.01  606 |  +13.39  480 |  Duquesne
 488  Justin Begg               =  +2.02      256  |   +1.36  479 |   +0.66  902 |   +0.06 1561 |  Sam Houston
 489  Eric Dibami               =  +2.02      163  |   +0.77  905 |   +1.26  440 |  +17.15  292 |  UC Santa Barbara
 490  Isaia Howard              =  +2.02      243  |   +1.66  350 |   +0.36 1207 |  +14.30  426 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Curtis Givens III         =  +2.02      151  |   +0.52 1133 |   +1.50  306 |  +14.22  434 |  Ohio St.
 492  Kevin Overton             =  +2.02      229  |   -0.19 1872 |   +2.21   88 |  +17.47  279 |  Auburn
 493  Zvonimir Ivisic           =  +2.02      126  |   +0.46 1206 |   +1.56  268 |  +27.49   31 |  Illinois
 494  Chris Tadjo               =  +2.02      213  |   +0.71  967 |   +1.31  414 |  +12.21  555 |  Santa Clara
 495  Benjamin Ahmed            =  +2.02      139  |   +0.36 1294 |   +1.66  227 |  +21.95  128 |  Oklahoma St.
 496  T.O. Barrett              =  +2.01      146  |   -0.17 1844 |   +2.18   95 |  +25.82   49 |  Vanderbilt
 497  Zaide Lowery              =  +2.01      222  |   -0.05 1735 |   +2.07  118 |  +10.11  711 |  Dayton
 498  Nolan Minessale           =  +2.01      209  |   +0.29 1375 |   +1.72  205 |  +19.28  211 |  Marquette
 499  Jaden Bailes              =  +2.01      200  |   +0.68 1000 |   +1.33  405 |  +15.79  352 |  Seattle U
 500  Kendyl Sanders            =  +2.01      127  |   +1.40  457 |   +0.61  940 |  +18.21  254 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Hudson Greer              =  +2.01      226  |   +0.03 1643 |   +1.97  133 |  +10.62  673 |  Creighton
 502  Mike Nwoko                =  +2.01      278  |   +0.57 1081 |   +1.44  341 |  +13.77  459 |  Xavier
 503  Alex Zakheim              =  +2.00      163  |   +1.23  566 |   +0.78  797 |  +11.36  617 |  Boston U.
 504  Brett Decker Jr.          =  +2.00      232  |   +1.71  330 |   +0.30 1291 |  +17.00  298 |  Baylor
 505  Aleks Alston              =  +2.00      205  |   +0.92  779 |   +1.08  555 |   +6.81  958 |  UAB
 506  Mason Bendinger           =  +1.99      177  |   +1.87  263 |   +0.12 1494 |  +11.76  587 |  Western Mich.
 507  Cameron Williams          =  +1.99       92  |   +0.65 1030 |   +1.35  396 |  +26.05   44 |  Duke
 508  Kamai Samuels             =  +1.99      251  |   +2.27  152 |   -0.29 1942 |   +8.74  808 |  Tennessee Tech
 509  Ofri Naveh                =  +1.98      271  |   +0.99  708 |   +1.00  618 |   +2.86 1305 |  Middle Tenn.
 510  Ousmane Ndiaye            =  +1.98      170  |   +1.79  297 |   +0.20 1412 |  +11.21  627 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Noah Taitz                =  +1.98      153  |   +0.84  834 |   +1.14  511 |   +3.14 1278 |  Lindenwood
 512  Drayton Jones             =  +1.98      286  |   +1.32  507 |   +0.66  907 |  +12.02  568 |  Butler
 513  Barrington Hargress       =  +1.97      355  |   +1.66  351 |   +0.31 1271 |   +7.35  922 |  Colorado
 514  Daniel Jacobsen           =  +1.97      315  |   +1.78  302 |   +0.18 1422 |   +7.98  869 |  Purdue
 515  Tate Sage                 =  +1.97      218  |   +1.21  577 |   +0.76  816 |  +16.36  321 |  Iowa
 516  Tariq Francis             =  +1.97      304  |   +1.62  367 |   +0.35 1224 |  +10.33  697 |  Rutgers
 517  Enel St. Bernard          =  +1.96      259  |   +0.99  709 |   +0.98  628 |   +0.37 1538 |  Sam Houston
 518  Dusty Stromer             =  +1.96      349  |   +1.56  385 |   +0.40 1161 |   +9.07  779 |  San Diego
 519  Xavier Edmonds            =  +1.96      270  |   +1.06  654 |   +0.90  700 |  +14.71  409 |  TCU
 520  David Douglas Jr.         =  +1.96      311  |   +2.04  217 |   -0.07 1713 |   +5.98 1020 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  C.J. Cox                  =  +1.96      297  |   +2.28  147 |   -0.32 1975 |   +8.16  855 |  Purdue
 522  Jevon Hill                =  +1.96      229  |   +1.99  231 |   -0.03 1662 |  +11.88  578 |  San Diego
 523  Andrew Phillips           =  +1.95      181  |   +1.92  250 |   +0.03 1585 |  +20.98  161 |  George Washington
 524  Skyy Clark                =  +1.94      356  |   +1.92  249 |   +0.02 1603 |  +16.72  309 |  LSU
 525  Jax Kerr                  =  +1.94      189  |   +1.88  260 |   +0.06 1550 |  +18.17  255 |  Saint Louis
 526  Tre Holloman              =  +1.94      293  |   +0.98  719 |   +0.96  648 |  +10.14  709 |  Grand Canyon
 527  ZZ Clark                  =  +1.94      204  |   +1.12  625 |   +0.82  765 |   +4.39 1172 |  William & Mary
 528  Luca Vincini              =  +1.92      133  |   +0.85  824 |   +1.07  565 |  +17.33  283 |  San Diego St.
 529  Caleb Embeya              =  +1.91      195  |   +1.34  497 |   +0.58  978 |  +11.55  605 |  Towson
 530  Jimmie Williams           =  +1.91      229  |   +1.49  411 |   +0.42 1144 |  +11.09  636 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Brayden Gross             =  +1.91      210  |   +2.15  183 |   -0.24 1889 |   +6.38  985 |  NIU
 532  Pharaoh Compton           =  +1.91      142  |   +1.58  378 |   +0.32 1251 |  +10.42  686 |  Oregon
 533  Elzie Harrington          =  +1.90      284  |   +1.22  572 |   +0.69  882 |  +12.26  547 |  San Diego St.
 534  Reed Bailey               =  +1.90      140  |   +0.80  873 |   +1.10  540 |  +19.48  204 |  St. John's (NY)
 535  Brigham Rogers            =  +1.90      297  |   +0.15 1529 |   +1.75  192 |  +19.68  193 |  Murray St.
 536  Tajh Ariza                =  +1.90      192  |   +0.55 1104 |   +1.35  393 |   +9.07  778 |  Oregon
 537  Aziz Olajuwon             =  +1.89      280  |   +1.60  374 |   +0.30 1290 |  +10.42  685 |  Stanford
 538  Qayden Samuels            =  +1.89      262  |   +2.05  212 |   -0.16 1808 |   +5.94 1025 |  Alabama
 539  Boden Kapke               =  +1.89      221  |   +1.48  414 |   +0.41 1149 |  +16.07  339 |  Nebraska
 540  Austin Swartz             =  +1.89      323  |   +0.67 1004 |   +1.21  459 |   +9.03  783 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Teodor Simic              =  +1.88      185  |   +1.34  494 |   +0.54 1020 |   +4.44 1167 |  UT Arlington
 542  Gavin Placide             =  +1.88      357  |   +0.77  900 |   +1.11  532 |  +15.35  375 |  Wake Forest
 543  Chuck Bailey III          =  +1.88      276  |   +1.24  561 |   +0.64  920 |   +8.67  817 |  Delaware
 544  Efe Demirel               =  +1.88      264  |   +0.49 1160 |   +1.38  376 |  +11.79  584 |  Grand Canyon
 545  Jackson Fields            =  +1.87      260  |   +1.69  339 |   +0.18 1428 |   +9.67  739 |  Georgia Tech
 546  Acen Jimenez              =  +1.87      154  |   +1.02  684 |   +0.85  741 |   +8.12  858 |  Dartmouth
 547  Brogan Madson             =  +1.86      225  |   +1.09  638 |   +0.77  800 |   +9.24  768 |  St. Thomas (MN)
 548  Patrick Wessler           =  +1.86      320  |   +1.59  375 |   +0.27 1326 |   +9.25  765 |  UNCW
 549  Spencer Mahoney           =  +1.86      130  |   +0.98  723 |   +0.88  715 |   +4.66 1145 |  Denver
 550  Adrian Wooley             =  +1.86      359  |   +1.70  337 |   +0.16 1446 |   +7.64  894 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Bangot Dak                =  +1.86      167  |   +1.01  694 |   +0.85  743 |  +24.41   71 |  Vanderbilt
 552  Mekhi Wallace             =  +1.85       95  |   +1.26  543 |   +0.60  956 |   +3.37 1263 |  A&M-Corpus Christi
 553  Andrea Holden             =  +1.85      274  |   +1.27  538 |   +0.58  974 |  +12.67  525 |  Wright St.
 554  Marcus Spears Jr.         =  +1.85      264  |   +0.33 1327 |   +1.52  294 |  +19.45  207 |  Texas
 555  Matthew Willenborg        =  +1.85      257  |   +1.31  511 |   +0.54 1025 |   +5.31 1087 |  Cal St. Fullerton
 556  Jack Benter               =  +1.84      270  |   +1.32  504 |   +0.52 1042 |   +9.01  785 |  Purdue
 557  Trey Green                =  +1.84      347  |   +2.11  197 |   -0.27 1923 |  +11.46  610 |  Saint Louis
 558  Jaden Brown               =  +1.84      135  |   +0.20 1476 |   +1.64  231 |  +12.72  520 |  Fairfield
 559  Sekou Konneh              =  +1.84      212  |   +1.77  306 |   +0.07 1549 |  +12.94  504 |  San Diego
 560  Roman Siulepa             =  +1.84      150  |   -0.13 1801 |   +1.96  137 |  +21.34  152 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Alex Steen                =  +1.83      208  |   +2.08  204 |   -0.25 1897 |  +16.13  335 |  Florida St.
 562  Imanuel Zorgvol           =  +1.83      201  |   +0.55 1102 |   +1.28  427 |   +1.43 1428 |  Hofstra
 563  Corey Stephenson          =  +1.83      292  |   +0.67 1010 |   +1.16  491 |  +18.29  250 |  Ole Miss
 564  Kaden Gumbs               =  +1.83      226  |   +1.05  661 |   +0.78  790 |  +19.50  203 |  Texas St.
 565  Austin Maurer             =  +1.83      252  |   -0.86 2495 |   +2.69   36 |   +9.20  772 |  Stanford
 566  Jared Turner              =  +1.83      293  |   +1.63  359 |   +0.20 1410 |   +5.41 1078 |  Old Dominion
 567  Elias Rapieque            =  +1.83      165  |   -0.71 2350 |   +2.53   48 |   +8.81  805 |  Loyola Chicago
 568  CJ Worsham                =  +1.83      171  |   +1.38  465 |   +0.45 1120 |   +2.31 1351 |  A&M-Corpus Christi
 569  Trey McKenney             =  +1.82      401  |   +2.21  162 |   -0.39 2059 |   +6.23 1001 |  Michigan
 570  Nordin Kapic              =  +1.82      320  |   +1.60  372 |   +0.22 1386 |   +1.27 1444 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Trent Perry               =  +1.82      128  |   +2.15  182 |   -0.33 1985 |  +17.57  276 |  Kansas
 572  Ilija Milijasevic         =  +1.82      283  |   +1.26  544 |   +0.56  999 |  +12.14  558 |  Wright St.
 573  Braeden Shrewsberry       =  +1.81      373  |   +2.41  118 |   -0.60 2287 |  +10.68  669 |  Notre Dame
 574  Legend Smiley             =  +1.81      317  |   +2.52   99 |   -0.71 2388 |  +16.09  337 |  Oregon St.
 575  Austin Parks              =  +1.81      270  |   +0.64 1036 |   +1.17  487 |   +4.60 1150 |  Toledo
 576  Zach Bleshoy              =  +1.81      248  |   +1.65  355 |   +0.16 1444 |   +8.23  850 |  Chattanooga
 577  Andrew Meadow             =  +1.81      287  |   +1.85  267 |   -0.05 1670 |   +7.61  897 |  Oregon
 578  Martin Kalu               =  +1.81      236  |   +1.26  547 |   +0.55 1007 |   +4.60 1149 |  Col. of Charleston
 579  Dylan Ducommun            =  +1.80      256  |   +1.13  615 |   +0.67  896 |   +0.43 1530 |  Buffalo
 580  Keoni Sacco               =  +1.80      102  |   +1.37  472 |   +0.43 1135 |  +19.57  199 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Kash Polk                 =  +1.80      181  |   +1.12  624 |   +0.68  892 |   +4.60 1152 |  Jacksonville St.
 582  Sader Servilus            =  +1.80      118  |   +0.51 1144 |   +1.29  425 |  +12.80  515 |  Valparaiso
 583  Brant Byers               =  +1.80      254  |   +0.16 1508 |   +1.63  237 |   +8.57  823 |  Penn St.
 584  Ari Fulton                =  +1.79      323  |   +0.72  950 |   +1.07  564 |  +12.21  553 |  St. Bonaventure
 585  Kamden McGilveary         =  +1.79      163  |   +1.28  530 |   +0.51 1061 |   +1.14 1454 |  Ball St.
 586  Myles Rigsby              =  +1.79      280  |   -0.23 1897 |   +2.01  128 |  +12.55  536 |  Tulsa
 587  Logan Imes                =  +1.78      250  |   +0.75  915 |   +1.02  598 |  +10.71  666 |  Notre Dame
 588  DeShawn Harris-Smith      =  +1.77      327  |   +0.35 1298 |   +1.42  353 |   +6.01 1018 |  Delaware
 589  Tristian Ford             =  +1.77      326  |   +2.50  101 |   -0.73 2411 |   +7.92  871 |  Dayton
 590  Jason Scott               =  +1.77       98  |   +1.68  341 |   +0.09 1530 |   +2.91 1298 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Edwin Suarez Jr.          =  +1.77      121  |   +1.69  340 |   +0.08 1536 |   +8.39  837 |  Temple
 592  Jeremiah Anderson         =  +1.77      227  |   +0.81  865 |   +0.96  647 |   +1.28 1441 |  Merrimack
 593  Conrad Martinez           =  +1.77      176  |   +0.74  937 |   +1.03  592 |  +18.88  229 |  High Point
 594  Braden Pierce             =  +1.76      201  |   +0.37 1289 |   +1.40  365 |   +7.19  935 |  Col. of Charleston
 595  Zayden High               =  +1.76      322  |   +0.59 1071 |   +1.18  478 |  +11.63  599 |  South Fla.
 596  Jonathan Barton           =  +1.76      181  |   -0.49 2158 |   +2.26   77 |  +10.93  650 |  Towson
 597  Owen Freeman              =  +1.76      161  |   +2.20  167 |   -0.44 2108 |  +16.68  310 |  Auburn
 598  Avantae Parker            =  +1.76      325  |   +0.84  843 |   +0.92  687 |   +0.79 1487 |  Queens (NC)
 599  BJ Plummer                =  +1.76      227  |   +0.29 1369 |   +1.46  323 |   +1.22 1448 |  North Florida
 600  Cooper Bowser             =  +1.75      290  |   +0.27 1392 |   +1.48  314 |  +14.06  438 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Maper Maker               =  +1.75      100  |   +2.03  219 |   -0.28 1932 |  +21.82  134 |  Arkansas
 602  CJ Shaw                   =  +1.75      219  |   +0.24 1428 |   +1.51  301 |  +14.77  407 |  UC Santa Barbara
 603  RJ Johnson                =  +1.75      296  |   +0.25 1409 |   +1.49  308 |   +9.87  733 |  Mississippi St.
 604  Trey Pearson              =  +1.75      139  |   +0.40 1260 |   +1.35  391 |  +22.12  122 |  High Point
 605  Isaiah Elohim             =  +1.74      259  |   +1.11  630 |   +0.63  927 |  +15.17  389 |  Virginia Tech
 606  Brad Longcor III          =  +1.74      313  |   +1.85  269 |   -0.10 1746 |   +8.24  848 |  Santa Clara
 607  Justin Pippen             =  +1.74      313  |   +1.85  270 |   -0.10 1745 |   +7.83  885 |  Ohio St.
 608  Teagan Moore              =  +1.74      311  |   +0.80  872 |   +0.94  669 |   +5.12 1099 |  Western Ky.
 609  Styles Phipps             =  +1.74      284  |   +0.47 1185 |   +1.27  431 |  +12.24  548 |  Nevada
 610  Bobby Durkin              =  +1.74      278  |   +1.26  542 |   +0.48 1088 |  +11.19  631 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Kyle Jorgensen            =  +1.74      321  |   +0.64 1038 |   +1.10  536 |   +5.61 1055 |  Colorado St.
 612  Jakub Szumert             =  +1.74      254  |   +0.31 1347 |   +1.43  350 |  +15.46  370 |  SMU
 613  Adrian Myers              =  +1.73      285  |   +0.68  997 |   +1.05  577 |   +8.58  820 |  James Madison
 614  Josh Scovens              =  +1.73      385  |   +1.01  687 |   +0.72  850 |  +12.66  526 |  Davidson
 615  Panagiotis Pagonis        =  +1.73      223  |   +0.72  952 |   +1.01  603 |   +3.80 1235 |  Drexel
 616  Joshua Dent               =  +1.73      412  |   +1.81  285 |   -0.08 1727 |   +8.08  863 |  Saint Mary's (CA)
 617  Aaron McBride             =  +1.72      275  |   +0.46 1203 |   +1.26  437 |   +5.61 1052 |  LMU (CA)
 618  Brady Dunlap              =  +1.72      194  |   +0.20 1472 |   +1.52  289 |  +13.41  479 |  Georgia
 619  Andrew Alekseyenko        =  +1.72      234  |   +0.48 1178 |   +1.25  447 |   +1.22 1449 |  Colgate
 620  Niccolo Moretti           =  +1.72      291  |   +1.36  476 |   +0.36 1209 |  +10.59  676 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Jace Whiting              =  +1.72      218  |   +1.42  445 |   +0.29 1295 |  +10.34  695 |  UTEP
 622  Jake Wahlin               =  +1.72      266  |   +0.74  924 |   +0.97  632 |  +15.19  386 |  BYU
 623  Arne Osojnik              =  +1.71      109  |   -0.01 1692 |   +1.72  206 |   +4.80 1129 |  Northwestern St.
 624  Braydon Hawthorne         =  +1.69      161  |   +1.05  659 |   +0.64  917 |  +11.65  598 |  Kentucky
 625  Amani Hansberry           =  +1.69      316  |   +1.67  346 |   +0.02 1612 |  +13.88  451 |  Virginia Tech
 626  Max Vanlaningham          =  +1.69      112  |   +0.19 1483 |   +1.50  305 |   +3.94 1222 |  Long Beach St.
 627  Tristan Vukotic           =  +1.69      106  |   +1.20  582 |   +0.49 1078 |  +13.53  473 |  Rice
 628  Finley Bizjack            =  +1.69      250  |   +0.56 1091 |   +1.13  516 |  +15.52  363 |  West Virginia
 629  Arden Conyers             =  +1.68      179  |   +0.95  753 |   +0.73  838 |  +14.22  433 |  Charlotte
 630  Brooklyn Hicks            =  +1.68      302  |   +0.55 1097 |   +1.12  518 |   +2.39 1343 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Cord Stansberry           =  +1.68       96  |   +1.05  662 |   +0.63  928 |  +19.18  216 |  Missouri
 632  Marcus Millender          =  +1.68      333  |   +1.36  473 |   +0.31 1273 |  +10.81  661 |  Georgia
 633  Anthony Ponga             =  +1.68      250  |   +1.28  528 |   +0.39 1168 |   +4.35 1179 |  Cal St. Fullerton
 634  Garret Dutro              =  +1.68      131  |   +0.87  811 |   +0.80  773 |   +2.07 1372 |  Montana
 635  Josh Pascarelli           =  +1.67      365  |   +0.35 1312 |   +1.33  407 |   +3.58 1246 |  Colorado St.
 636  Tyler Bike                =  +1.67      367  |   +0.34 1324 |   +1.34  403 |   +0.11 1559 |  New Hampshire
 637  Connor Igoe               =  +1.67      354  |   +0.09 1588 |   +1.58  262 |   +7.92  872 |  Columbia
 638  Eric Michaels             =  +1.67      238  |   +0.41 1250 |   +1.26  438 |   +4.40 1170 |  American
 639  Juslin Bodo Bodo          =  +1.66      150  |   +1.16  600 |   +0.51 1063 |  +18.09  260 |  Baylor
 640  Koren Johnson             =  +1.66      144  |   +0.18 1494 |   +1.48  313 |   +9.93  727 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Michael Phillips II       =  +1.66      134  |   +0.69  986 |   +0.97  638 |  +23.11  100 |  Marquette
 642  Jimmy Oladokun Jr.        =  +1.66      246  |   +0.14 1537 |   +1.52  295 |   +7.54  905 |  Rice
 643  Evan Sterck               =  +1.66      215  |   +1.01  685 |   +0.64  919 |   -5.59 2090 |  Jacksonville
 644  Max Weisbrod              =  +1.65      340  |   +3.33   28 |   -1.68 3023 |   +4.97 1114 |  NIU
 645  Isaiah Sy                 =  +1.65      203  |   -0.11 1781 |   +1.76  190 |  +12.64  529 |  San Diego St.
 646  Jackson Keith             =  +1.65      226  |   +0.92  780 |   +0.73  837 |  +13.45  478 |  Davidson
 647  Rikus Schulte             =  +1.65      178  |   +1.08  642 |   +0.57  990 |  +12.93  506 |  Fordham
 648  Zach Halligan             =  +1.65      171  |   +0.06 1617 |   +1.59  255 |  +12.14  559 |  Akron
 649  Emmanuel Kanga            =  +1.64      189  |   +0.25 1411 |   +1.39  370 |  +16.32  325 |  George Mason
 650  Kobi Pearson              =  +1.64      136  |   +0.52 1127 |   +1.12  520 |  +10.83  658 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Efeosa Oliogu-Elabor      =  +1.64      242  |   +0.79  882 |   +0.85  744 |  +15.56  359 |  George Mason
 652  Jacolb Fredson-Cole       =  +1.64      365  |   +1.91  253 |   -0.28 1931 |   +4.94 1116 |  Georgia St.
 653  Eric Mahaffey             =  +1.63      176  |   +0.57 1088 |   +1.07  568 |  +14.88  405 |  Cincinnati
 654  Shane Kirker              =  +1.63      243  |   +1.74  316 |   -0.11 1751 |   -5.04 2039 |  Mercyhurst
 655  Jake Wilkins              =  +1.62      259  |   +1.24  556 |   +0.38 1190 |   +9.32  757 |  California
 656  Jaxson Thompson           =  +1.62      292  |   +1.49  410 |   +0.13 1481 |   +6.17 1006 |  Rice
 657  Mekhi Mason               =  +1.62      364  |   +1.19  590 |   +0.43 1132 |   +8.11  859 |  San Jose St.
 658  Gavin Sykes               =  +1.62      254  |   +0.28 1387 |   +1.34  397 |  +12.45  543 |  TCU
 659  Paulius Murauskas         =  +1.61      391  |   +1.01  688 |   +0.60  953 |  +11.44  611 |  Arizona St.
 660  Magoon Gwath              =  +1.61      217  |   -0.04 1723 |   +1.65  228 |  +14.20  435 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Aleksas Bieliauskas       =  +1.61      261  |   +0.21 1460 |   +1.39  368 |  +11.15  633 |  South Carolina
 662  Courterius Scott          =  +1.61      116  |   -0.53 2203 |   +2.14  103 |  +11.89  576 |  SFA
 663  Rashad King               =  +1.60      418  |   +0.70  981 |   +0.91  699 |   +0.35 1540 |  Northeastern
 664  Justin Nordin             =  +1.60      126  |   +0.13 1549 |   +1.47  319 |   +0.96 1469 |  Navy
 665  Ian Jackson               =  +1.60      315  |   +0.62 1049 |   +0.98  626 |  +15.20  381 |  St. John's (NY)
 666  Jordan Frison             =  +1.60      254  |   +1.70  332 |   -0.10 1748 |  +10.67  671 |  Wichita St.
 667  Noah Barnett              =  +1.60      303  |   +2.57   89 |   -0.97 2622 |   +0.78 1490 |  Vermont
 668  Sam Hughes                =  +1.60      325  |   +0.52 1134 |   +1.08  554 |   +4.25 1189 |  Boston U.
 669  Jaquay Randolph           =  +1.60      321  |   +1.23  567 |   +0.37 1199 |   +0.49 1518 |  Portland St.
 670  Dorian Grosber            =  +1.60      420  |   +0.93  771 |   +0.66  906 |   +0.38 1536 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Deron Rippey Jr.          =  +1.59      128  |   +0.07 1610 |   +1.52  288 |  +18.11  258 |  Duke
 672  Jayden Tyler              =  +1.59      160  |   +0.42 1236 |   +1.17  484 |   +0.50 1515 |  Youngstown St.
 673  Brewer Carruth            =  +1.59      111  |   -0.11 1784 |   +1.70  211 |   +4.34 1182 |  Southern Miss.
 674  Harry Bates               =  +1.59      219  |   +0.30 1362 |   +1.29  424 |   +0.45 1527 |  Denver
 675  DJ Hudson                 =  +1.59      104  |   +1.24  560 |   +0.35 1221 |  +16.98  300 |  UIC
 676  Amare Bynum               =  +1.59      382  |   +2.17  174 |   -0.58 2268 |   +7.81  887 |  Ohio St.
 677  TJ Nadeau                 =  +1.59      294  |   +1.04  668 |   +0.55 1006 |   +3.79 1237 |  Tulane
 678  Andreas Holst             =  +1.58      117  |   +1.95  243 |   -0.36 2023 |   +5.11 1100 |  FIU
 679  Alex Dickeson             =  +1.58      310  |   +1.18  594 |   +0.40 1163 |   +7.99  868 |  Colorado
 680  Jayden Thomas             =  +1.57      159  |   +0.66 1020 |   +0.92  689 |   +3.19 1274 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  CJ O'Hara                 =  +1.57      286  |   +0.91  787 |   +0.66  904 |  +10.95  648 |  Wright St.
 682  Aiden Argabright          =  +1.57      327  |   +0.86  821 |   +0.72  853 |   +7.28  927 |  Richmond
 683  Justin Neely              =  +1.57      196  |   +2.00  229 |   -0.43 2093 |   +9.41  748 |  Colorado
 684  Macon Emory               =  +1.57      192  |   +0.71  962 |   +0.86  737 |  +14.56  417 |  Tulsa
 685  Maxim Logue               =  +1.57      106  |   +0.42 1247 |   +1.15  506 |   +7.06  945 |  Memphis
 686  Jelani Hamilton           =  +1.56      230  |   +2.15  181 |   -0.59 2275 |   +5.29 1089 |  Fla. Atlantic
 687  DeMarcus Surratt          =  +1.56      226  |   +1.33  501 |   +0.23 1366 |   -0.66 1621 |  Bellarmine
 688  Money Williams            =  +1.56      291  |   +1.18  593 |   +0.38 1192 |   +9.85  734 |  Boston College
 689  Tanner Davis              =  +1.56      113  |   +1.07  649 |   +0.49 1081 |   +9.31  760 |  Utah Valley
 690  Khaafiq Myers             =  +1.56      325  |   +0.62 1053 |   +0.94  665 |   +9.12  776 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  AJ Levine                 =  +1.56      127  |   +0.42 1241 |   +1.14  512 |   +8.94  792 |  Penn
 692  Renars Sondors            =  +1.55      179  |   +2.09  201 |   -0.54 2223 |  +12.21  554 |  Wyoming
 693  Zacch Wiggins             =  +1.55      350  |   +1.14  607 |   +0.41 1150 |   +4.17 1196 |  Old Dominion
 694  Darrel Yepdo              =  +1.55      163  |   +1.06  652 |   +0.49 1082 |   +4.10 1203 |  Vermont
 695  Davion Hill               =  +1.55      241  |   +2.04  216 |   -0.49 2165 |  +10.74  665 |  San Diego
 696  Yanis Bamba               =  +1.55      169  |   -0.73 2376 |   +2.28   75 |   -0.34 1591 |  Maine
 697  Jalen Jackson             =  +1.54      336  |   +1.06  653 |   +0.48 1086 |  +10.10  715 |  Butler
 698  Chase Walker              =  +1.54      191  |   +2.76   65 |   -1.22 2786 |   +8.62  819 |  Illinois St.
 699  Malachi Richmond          =  +1.54      195  |   +1.02  675 |   +0.52 1051 |   -2.74 1809 |  Eastern Wash.
 700  Michael Zanoni            =  +1.53      368  |   +1.52  399 |   +0.01 1619 |   +3.90 1228 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  RJ Smith                  =  +1.53      183  |   -0.17 1847 |   +1.70  210 |  +14.26  429 |  UC Santa Barbara
 702  Isaiah Brown              =  +1.53      138  |   +0.96  737 |   +0.57  983 |  +14.00  440 |  Florida
 703  Bruno Alocen              =  +1.53      163  |   +0.33 1334 |   +1.20  467 |   +9.00  787 |  Valparaiso
 704  Josh Gatete               =  +1.53      189  |   +0.95  745 |   +0.58  977 |   +5.65 1047 |  Air Force
 705  Filip Petkovski           =  +1.52      281  |   +0.69  994 |   +0.84  750 |   +5.57 1063 |  UT Martin
 706  Naithan George            =  +1.52      391  |   +0.68 1002 |   +0.85  746 |  +11.79  585 |  Pittsburgh
 707  Alex Mack                 =  +1.52      206  |   +0.22 1458 |   +1.31  415 |   -7.54 2273 |  Canisius
 708  Makaih Williams           =  +1.52      173  |   +1.05  660 |   +0.47 1094 |  +15.90  349 |  Grand Canyon
 709  Eli Herbert               =  +1.52      228  |   +1.51  406 |   +0.01 1624 |   +4.53 1157 |  Liberty
 710  Tanner Toolson            =  +1.52      294  |   +1.99  230 |   -0.47 2150 |  +13.57  470 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Parker Robinson           =  +1.51      140  |   +1.63  360 |   -0.12 1764 |  +20.11  185 |  Oklahoma St.
 712  Christian Jeffrey         =  +1.51      209  |   -0.70 2345 |   +2.21   87 |   +8.88  798 |  Loyola Chicago
 713  Jadis Jones               =  +1.51      175  |   -0.17 1849 |   +1.68  217 |  +12.08  565 |  Southern California
 714  DaKari Spear              =  +1.51      157  |   -1.01 2623 |   +2.52   49 |  +23.22   98 |  Texas Tech
 715  Kennard Davis Jr.         =  +1.51      294  |   +0.44 1219 |   +1.07  563 |  +13.39  481 |  Missouri
 716  Mark Mitchell             =  +1.51      242  |   +1.52  398 |   -0.01 1651 |  +16.33  324 |  Missouri
 717  Will Felton               =  +1.51      211  |   +0.40 1259 |   +1.11  528 |   +7.56  902 |  N.C. A&T
 718  Jordan Watford            =  +1.50      385  |   +2.28  148 |   -0.78 2451 |   -0.58 1614 |  Queens (NC)
 719  Jermaine Washington       =  +1.50      284  |   +0.42 1244 |   +1.08  550 |   -1.71 1717 |  New Mexico St.
 720  Mekhi Lowery              =  +1.50      281  |   +0.64 1034 |   +0.86  735 |   +8.86  801 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Bryce Slay                =  +1.50      359  |   +0.91  782 |   +0.59  972 |   +7.45  914 |  Marshall
 722  Tyrell Ward               =  +1.50      115  |   +1.11  636 |   +0.39 1173 |  +19.12  219 |  VCU
 723  Kajus Kublickas           =  +1.50      268  |   +0.54 1114 |   +0.96  646 |   +1.09 1462 |  South Dakota
 724  Mason Klabo               =  +1.49      252  |   +2.28  151 |   -0.78 2458 |   +7.42  915 |  Illinois St.
 725  Jayden Jones              =  +1.49      187  |   -0.17 1843 |   +1.66  222 |   +1.94 1388 |  Tennessee St.
 726  Ahmere Carson             =  +1.49      259  |   +1.02  674 |   +0.47 1100 |   -0.09 1577 |  Green Bay
 727  Ishan Sharma              =  +1.49      349  |   +1.83  278 |   -0.34 1996 |  +11.40  615 |  Saint Louis
 728  Tristan Beckford          =  +1.47      263  |   +1.54  391 |   -0.07 1708 |   +5.39 1081 |  Bowling Green
 729  Iyran Francis Jr.         =  +1.47      229  |   +0.94  756 |   +0.53 1038 |   +7.53  907 |  Louisiana Tech
 730  PJ Haggerty               =  +1.47      323  |   +0.17 1501 |   +1.30  420 |  +10.98  645 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Malachi Moreno            =  +1.47      281  |   +2.21  164 |   -0.75 2422 |   +6.65  968 |  Kentucky
 732  Elliot Cadeau             =  +1.47      383  |   +0.34 1319 |   +1.12  517 |   +6.57  971 |  Michigan
 733  Dez White                 =  +1.47      181  |   +1.17  597 |   +0.30 1294 |   +5.55 1064 |  Temple
 734  Pop Isaacs                =  +1.46      297  |   +0.74  931 |   +0.72  846 |   +8.71  810 |  Oklahoma
 735  M.J. Wardlow              =  +1.46      171  |   +1.56  386 |   -0.09 1732 |   +9.12  775 |  Lamar University
 736  Jaland Lowe               =  +1.46      420  |   +1.72  321 |   -0.27 1920 |  +10.82  659 |  Georgetown
 737  Caden Wilkins             =  +1.46      233  |   +1.39  460 |   +0.07 1548 |   +7.22  933 |  St. Thomas (MN)
 738  Bubz Alvarez              =  +1.46      187  |   +0.75  919 |   +0.71  867 |   +7.45  913 |  Houston Christian
 739  Derrion Reid              =  +1.45      299  |   +0.19 1481 |   +1.26  439 |   +8.93  794 |  Oklahoma
 740  Maxim Klitschko           =  +1.45      159  |   +0.83  851 |   +0.62  932 |   +6.35  988 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Koree Cotton              =  +1.44      263  |   -0.01 1693 |   +1.45  330 |  +13.86  455 |  DePaul
 742  Elijah Price              =  +1.44      299  |   +1.13  613 |   +0.31 1275 |  +10.56  678 |  Nevada
 743  Josiah Sanders            =  +1.44       99  |   +1.34  496 |   +0.10 1508 |   -0.00 1570 |  Montana
 744  Todd Brogna               =  +1.43      252  |   -0.00 1686 |   +1.44  339 |   -0.97 1642 |  Merrimack
 745  Denton Forsythe           =  +1.43      145  |   +0.50 1153 |   +0.93  682 |  +16.01  344 |  Tulsa
 746  Michael Mora              =  +1.43      218  |   +0.59 1070 |   +0.84  748 |  +12.80  517 |  Wyoming
 747  Diego Trejo-Delgado       =  +1.43      163  |   +0.98  720 |   +0.45 1117 |   +2.09 1369 |  Idaho
 748  Brayden O'Connor          =  +1.43      324  |   -0.15 1828 |   +1.58  259 |  +13.35  483 |  George Mason
 749  Jalen Haralson            =  +1.43      198  |   +1.81  291 |   -0.38 2044 |   +9.25  766 |  Tennessee
 750  Quel'Ron House            =  +1.42      260  |   +1.36  475 |   +0.06 1553 |  +13.36  482 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Roor Akhuar               =  +1.42      199  |   +0.32 1343 |   +1.10  539 |  +11.25  623 |  Fordham
 752  Rolyns Aligbe             =  +1.42      174  |   -0.20 1875 |   +1.61  243 |  +15.65  356 |  Xavier
 753  Morris Ugusuk             =  +1.41      274  |   +1.73  319 |   -0.32 1970 |   +6.42  981 |  Stony Brook
 754  Derrick Green             =  +1.41      193  |   -0.65 2310 |   +2.06  121 |   +2.21 1359 |  Coastal Carolina
 755  Davante Hackett           =  +1.41      193  |   +1.20  584 |   +0.21 1395 |   +7.48  910 |  Tennessee Tech
 756  Dominic Eason             =  +1.41      219  |   +1.09  639 |   +0.32 1257 |   +8.18  853 |  Lamar University
 757  Louie Semona              =  +1.41      151  |   +1.16  599 |   +0.25 1346 |  +10.38  693 |  Illinois St.
 758  Chadlyn Traylor           =  +1.40      254  |   +0.86  820 |   +0.55 1009 |  +12.82  514 |  Wright St.
 759  Davion Hannah             =  +1.40      151  |   -0.55 2220 |   +1.96  138 |  +16.87  303 |  South Carolina
 760  Garrett Johnson           =  +1.40      318  |   +1.63  361 |   -0.23 1871 |   +9.32  759 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Derek Rollins             =  +1.40      127  |   +0.61 1057 |   +0.79  783 |   +1.26 1445 |  Lindenwood
 762  Zach Philipkoski          =  +1.40      350  |   +1.23  565 |   +0.17 1438 |  +10.45  684 |  St. Bonaventure
 763  Dante Censori-Hercules    =  +1.40      177  |   +0.46 1194 |   +0.93  680 |   +1.21 1450 |  Portland
 764  Kobe McDowell-White       =  +1.39      307  |   +1.34  493 |   +0.05 1566 |   +5.93 1026 |  Chattanooga
 765  Shane Pendergrass         =  +1.39      153  |   +0.64 1037 |   +0.75  818 |  +17.00  297 |  George Mason
 766  Dominik Robinson          =  +1.39      132  |   +1.30  521 |   +0.10 1521 |   +4.35 1180 |  Washington St.
 767  Jurian Dixon              =  +1.39       96  |   +0.92  781 |   +0.47 1093 |  +23.65   89 |  Virginia
 768  Ladji Coulibaly           =  +1.39      133  |   +0.43 1224 |   +0.95  650 |  +15.99  346 |  Seattle U
 769  Ernas Valauskas           =  +1.39      114  |   +0.30 1354 |   +1.08  552 |  +10.21  704 |  Dartmouth
 770  Grayson Grove             =  +1.39      211  |   +1.62  364 |   -0.23 1883 |  +10.85  655 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Taj Manning               =  +1.38      151  |   +0.38 1281 |   +1.01  608 |  +20.69  171 |  Iowa St.
 772  Terrence Brown            =  +1.38      332  |   +0.57 1085 |   +0.81  766 |   +5.97 1021 |  North Carolina
 773  Pearson Carmichael        =  +1.38      248  |   +0.67 1006 |   +0.71  865 |  +11.90  575 |  Boise St.
 774  Rob Dockery               =  +1.38      236  |   +0.21 1465 |   +1.17  481 |   +4.39 1171 |  La Salle
 775  Will Heimbrodt            =  +1.38      330  |   -0.14 1817 |   +1.52  292 |  +12.23  550 |  Seattle U
 776  Taylor Bol Bowen          =  +1.38      122  |   +0.94  767 |   +0.44 1127 |  +12.55  534 |  Oregon
 777  Corneilous Williams       =  +1.38      195  |   +2.16  179 |   -0.78 2453 |   +4.14 1200 |  Memphis
 778  Aleksa Milenkovic         =  +1.38      127  |   +0.49 1163 |   +0.88  713 |   +3.44 1260 |  California Baptist
 779  Brian Harris              =  +1.38      113  |   +0.59 1068 |   +0.78  792 |   +4.57 1155 |  South Carolina St.
 780  Elmarko Jackson           =  +1.38      387  |   +2.35  132 |   -0.98 2627 |  +10.89  652 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Kachi Nzeh                =  +1.38      286  |   +0.22 1447 |   +1.15  504 |   +5.58 1059 |  Delaware
 782  Ven-Allen Lubin           =  +1.37      351  |   +0.77  906 |   +0.61  945 |  +12.80  516 |  NC State
 783  Tyler Jackson             =  +1.37      130  |   +0.91  785 |   +0.46 1108 |   -1.23 1664 |  Hampton
 784  Martin Kheil              =  +1.37      172  |   -0.21 1886 |   +1.58  261 |   +7.86  879 |  Iona
 785  Matas Buteliauskas        =  +1.37      114  |   -0.37 2025 |   +1.74  195 |   +5.72 1041 |  Buffalo
 786  Jalin Holland             =  +1.37      264  |   -0.06 1742 |   +1.43  347 |   +7.91  873 |  Colorado
 787  Riccardo Greppi           =  +1.37      182  |   -0.15 1831 |   +1.52  293 |   -0.03 1572 |  Sam Houston
 788  Marcus Kell               =  +1.36      265  |   +1.70  336 |   -0.34 1993 |   +8.44  835 |  Furman
 789  Joey Chammaa              =  +1.36      366  |   +0.75  917 |   +0.61  943 |   +6.93  954 |  San Jose St.
 790  Justin Kirby              =  +1.36      254  |   +0.14 1539 |   +1.22  455 |   +7.07  944 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Caleb Sanders             =  +1.36      326  |   +2.68   74 |   -1.32 2854 |   +3.61 1245 |  Tennessee Tech
 792  Hayden Tibbits            =  +1.35      434  |   +1.97  236 |   -0.62 2298 |   +5.58 1058 |  St. Thomas (MN)
 793  Christian Reeves          =  +1.35      109  |   +1.30  519 |   +0.06 1559 |  +16.64  311 |  Kansas
 794  Elijah Moore              =  +1.35      296  |   +1.29  522 |   +0.06 1555 |   +7.60  898 |  McNeese
 795  Jeremiah Jackson          =  +1.35      319  |   +1.88  259 |   -0.53 2210 |   +6.67  966 |  Southern Ill.
 796  Cole Cloer                =  +1.35      243  |   +0.75  918 |   +0.60  951 |   +5.40 1080 |  Alabama
 797  Jamari McDowell           =  +1.35      276  |   +2.00  226 |   -0.65 2328 |  +13.80  457 |  Wake Forest
 798  Rob Lee Jr.               =  +1.35      225  |   +0.99  706 |   +0.36 1211 |   +7.63  896 |  Western Mich.
 799  Marcus Johnson            =  +1.34      262  |   +1.04  667 |   +0.31 1280 |   +9.65  741 |  South Carolina
 800  Trent Egbiremolen         =  +1.34      472  |   +1.52  402 |   -0.17 1824 |   +6.78  961 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Owen Foxwell              =  +1.34      319  |   +0.51 1149 |   +0.83  753 |   +4.76 1136 |  Wisconsin
 802  JRob Croy                 =  +1.34      203  |   +1.62  363 |   -0.28 1935 |  +15.60  358 |  Arizona St.
 803  Alex Lloyd                =  +1.34      117  |   +1.28  531 |   +0.06 1551 |  +19.06  222 |  Florida
 804  Robert Vaihola            =  +1.34      292  |   +0.39 1270 |   +0.95  653 |   +9.06  780 |  San Jose St.
 805  Arness Lawson             =  +1.34      178  |   +0.85  829 |   +0.49 1084 |  +10.39  691 |  Duquesne
 806  Kavien Jones              =  +1.33      139  |   +0.35 1303 |   +0.98  627 |   +6.08 1013 |  Tennessee St.
 807  Lino Mark                 =  +1.33      275  |   +1.28  532 |   +0.05 1567 |   +8.24  847 |  Rutgers
 808  Thomas Bassong            =  +1.33      244  |   +0.70  978 |   +0.63  931 |  +10.84  657 |  Mississippi St.
 809  Ade Popoola               =  +1.33      272  |   +0.82  857 |   +0.51 1058 |  +11.48  609 |  DePaul
 810  Caden Powell              =  +1.33      190  |   +0.66 1018 |   +0.67  899 |  +13.05  502 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Ryan Jackson, Jr.         =  +1.32      110  |   +0.95  746 |   +0.37 1197 |  +12.70  521 |  UTEP
 812  Dellquan Warren           =  +1.32      266  |   +1.17  598 |   +0.16 1451 |   +8.49  829 |  McNeese
 813  Malik Reneau              =  +1.32      226  |   +0.87  810 |   +0.45 1119 |  +18.57  241 |  Miami (FL)
 814  Cooper Campbell           =  +1.32      251  |   +1.37  470 |   -0.05 1682 |   +3.96 1217 |  Liberty
 815  Promis N'Landu            =  +1.32      199  |   +0.90  797 |   +0.42 1147 |  +18.70  237 |  George Washington
 816  Trent Mosquera            =  +1.31      287  |   +1.40  455 |   -0.08 1724 |   +5.15 1097 |  Tennessee Tech
 817  Reid Cason                =  +1.31      132  |   +0.60 1063 |   +0.72  856 |  +11.83  581 |  UTEP
 818  KJ Younger                =  +1.31      201  |   +0.34 1316 |   +0.97  636 |  +13.77  460 |  Texas St.
 819  Augustinas Kiudulas       =  +1.31      221  |   -0.16 1837 |   +1.47  321 |   +8.52  827 |  Western Mich.
 820  Nils Cooper               =  +1.31      242  |   +0.29 1373 |   +1.02  601 |   +5.71 1043 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Donovan Criss             =  +1.31      145  |   +0.37 1288 |   +0.93  678 |  +13.78  458 |  UTEP
 822  AJ Bates                  =  +1.30      133  |   +0.05 1629 |   +1.26  441 |  +22.86  102 |  Utah St.
 823  Kyran Tilley              =  +1.30      327  |   -0.06 1741 |   +1.36  386 |   +5.51 1070 |  Louisiana Tech
 824  Eli Shetlar               =  +1.30      218  |   +0.55 1096 |   +0.75  825 |   +5.57 1062 |  Drake
 825  Okku Federiko             =  +1.30      285  |   +0.83  849 |   +0.47 1096 |   +1.90 1395 |  Northwestern
 826  Billy White III           =  +1.30      222  |   +2.18  172 |   -0.88 2535 |  +11.70  594 |  SMU
 827  Lase Olalere              =  +1.30      234  |   +0.02 1655 |   +1.27  430 |   +2.55 1329 |  Charleston So.
 828  Kai Shinholster           =  +1.30      176  |   +0.05 1623 |   +1.25  446 |   +7.78  888 |  Minnesota
 829  Parker Friedrichsen       =  +1.30      139  |   +1.02  682 |   +0.28 1313 |   +9.04  782 |  Washington
 830  Brandon Jennings          =  +1.30      266  |   +1.45  435 |   -0.15 1799 |  +10.79  662 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Johan Munch               =  +1.30      187  |   +0.81  860 |   +0.48 1087 |  +12.04  567 |  SMU
 832  Nathan De Sousa           =  +1.29      169  |   +1.88  261 |   -0.58 2266 |   +8.58  821 |  Gonzaga
 833  Evan Chatman              =  +1.29      171  |   -0.80 2445 |   +2.09  111 |  +14.58  415 |  Baylor
 834  Kam Craft                 =  +1.29      327  |   +1.25  550 |   +0.04 1582 |   +8.28  843 |  Georgia Tech
 835  Elisee Assui              =  +1.29      261  |   +1.01  690 |   +0.27 1318 |  +12.69  523 |  Florida St.
 836  Noah Meeusen              =  +1.28      272  |   +1.21  576 |   +0.07 1543 |  +10.99  644 |  DePaul
 837  Davis Fogle               =  +1.28      340  |   +0.29 1374 |   +1.00  619 |   +6.73  964 |  Gonzaga
 838  Oskar Giltay              =  +1.28      170  |   -0.24 1909 |   +1.52  291 |  +15.50  367 |  UConn
 839  Brayden Boe               =  +1.28      151  |   +0.78  887 |   +0.50 1068 |  +23.31   96 |  Utah St.
 840  Bilal Abdur-Rahman        =  +1.27      156  |   -0.07 1747 |   +1.34  399 |   +0.78 1488 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Chris Johnson             =  +1.27      282  |   +1.45  431 |   -0.18 1833 |  +15.20  382 |  Oregon St.
 842  Landen Joseph             =  +1.27      287  |   +0.41 1253 |   +0.86  728 |   +6.26  995 |  Dayton
 843  Giannos Xanthopoulos      =  +1.27       99  |   -0.54 2211 |   +1.81  179 |   +3.92 1223 |  New Hampshire
 844  Grant Randall             =  +1.27      335  |   +1.16  602 |   +0.11 1501 |   +6.28  991 |  Dayton
 845  Miles Rubin               =  +1.26      256  |   +0.70  977 |   +0.56  994 |   +9.38  752 |  Tennessee
 846  Will Garlock              =  +1.26      172  |   +0.47 1179 |   +0.79  788 |   +5.35 1084 |  Wisconsin
 847  Kevin Patton Jr.          =  +1.26      201  |   +1.23  562 |   +0.03 1594 |   -5.06 2042 |  Bethune-Cookman
 848  Ben Waller                =  +1.26      147  |   +1.46  420 |   -0.20 1856 |   +1.93 1392 |  UC Riverside
 849  Christian Martin          =  +1.26      109  |   +0.15 1526 |   +1.11  527 |   +7.04  948 |  Massachusetts
 850  Marqus Marion             =  +1.26      253  |   +0.74  927 |   +0.52 1048 |   +3.89 1231 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  London Praytor            =  +1.26      122  |   +0.29 1371 |   +0.97  639 |   +1.98 1380 |  Montana St.
 852  Darnell Lloyd IV          =  +1.26      167  |   -0.98 2601 |   +2.24   81 |   +7.56  901 |  Boston U.
 853  Lachlan Crate             =  +1.26      214  |   -0.12 1797 |   +1.38  377 |  +18.49  243 |  Murray St.
 854  Kaiden Bailey             =  +1.25      145  |   +0.39 1266 |   +0.86  734 |  +11.67  597 |  Georgia Tech
 855  Cam Miles                 =  +1.25      326  |   +1.71  325 |   -0.47 2137 |   +1.98 1382 |  UNLV
 856  Cam Scott                 =  +1.25      318  |   +2.45  111 |   -1.20 2779 |   +1.74 1404 |  Temple
 857  Ian Inman                 =  +1.25      243  |   +1.07  645 |   +0.17 1430 |   +7.87  878 |  Colorado
 858  Alex Wilkins              =  +1.25      267  |   +1.30  518 |   -0.05 1681 |   +6.01 1017 |  Kentucky
 859  Jack Janicki              =  +1.25      104  |   +0.78  894 |   +0.47 1098 |  +13.47  476 |  Wisconsin
 860  Mervedi Miteo             =  +1.24       93  |   +0.76  914 |   +0.49 1080 |  +15.10  391 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Justin Román              =  +1.24      213  |   +0.18 1486 |   +1.06  575 |   +4.87 1120 |  FIU
 862  Kaleb Banks               =  +1.24      171  |   +0.46 1197 |   +0.78  796 |  +11.98  571 |  Tulsa
 863  Decarl Payne              =  +1.23      125  |   +0.28 1380 |   +0.95  657 |  +10.86  654 |  ETSU
 864  Kaden Johnson             =  +1.23      197  |   +0.07 1612 |   +1.16  492 |   +5.51 1069 |  Eastern Mich.
 865  Gabriel Landeira          =  +1.23      153  |   +0.70  974 |   +0.53 1036 |  +13.64  466 |  Georgetown
 866  Amadou Doumbia            =  +1.23      236  |   +0.14 1533 |   +1.08  549 |   +7.85  883 |  Arkansas St.
 867  Kendall Campbell          =  +1.23      196  |   +0.40 1258 |   +0.83  756 |   +7.10  943 |  ETSU
 868  Nolan Groves              =  +1.23      150  |   -1.50 2929 |   +2.73   32 |  +14.51  421 |  Minnesota
 869  Braeden Smith             =  +1.22      381  |   +1.79  300 |   -0.56 2241 |  +10.51  681 |  Notre Dame
 870  Miles Byrd                =  +1.22      342  |   -0.17 1842 |   +1.39  371 |   +8.31  838 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Eetu Heinonen             =  +1.21      125  |   +0.07 1614 |   +1.15  505 |  +17.31  284 |  Davidson
 872  Kobi Williams             =  +1.21      246  |   +1.53  397 |   -0.32 1973 |  +11.57  603 |  Tulsa
 873  Beckett Currie            =  +1.20      313  |   +0.85  833 |   +0.35 1217 |   +0.18 1555 |  Lafayette
 874  Braeden Carrington        =  +1.20      310  |   +0.53 1120 |   +0.67  897 |   +4.38 1174 |  Wisconsin
 875  Ryan Mela                 =  +1.19      213  |   +0.46 1199 |   +0.73  841 |   +5.19 1095 |  Providence
 876  Riley Kugel               =  +1.19      292  |   +1.44  436 |   -0.25 1899 |   +5.68 1046 |  UCF
 877  Anthony Nimani            =  +1.19      246  |   +0.43 1225 |   +0.76  813 |   +5.58 1057 |  Cornell
 878  Abdramane Siby            =  +1.19      157  |   +0.63 1042 |   +0.56  993 |  +18.14  257 |  Syracuse
 879  Brock Mendoza             =  +1.19      152  |   +1.20  585 |   -0.00 1639 |   -0.98 1644 |  Central Mich.
 880  Marcis Ponder             =  +1.19      237  |   +1.06  656 |   +0.13 1475 |  +14.58  414 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Khalil London             =  +1.19      264  |   +0.72  954 |   +0.47 1097 |  -10.74 2552 |  ULM
 882  Ryan Beasley              =  +1.18      368  |   +0.78  889 |   +0.40 1159 |   +4.72 1138 |  Washington
 883  Arrinten Page             =  +1.18      214  |   +0.64 1032 |   +0.54 1019 |   +8.19  852 |  Providence
 884  Jonathan Sanderson        =  +1.18      186  |   +1.11  632 |   +0.07 1545 |  +10.33  696 |  Notre Dame
 885  Kent Jackson              =  +1.18      340  |   +0.24 1432 |   +0.94  661 |   -1.88 1726 |  North Florida
 886  TJ Drain                  =  +1.18      110  |   +1.00  699 |   +0.18 1423 |   +7.90  874 |  Liberty
 887  Jayden Riley              =  +1.18      104  |   +0.24 1434 |   +0.94  663 |   +3.46 1259 |  SIUE
 888  Ty Owens                  =  +1.18      259  |   +1.01  693 |   +0.17 1437 |   +5.01 1108 |  Tennessee Tech
 889  Javan Simmons             =  +1.18      274  |   +1.12  626 |   +0.06 1552 |   +5.22 1093 |  Ohio
 890  Landon Vanderwarker       =  +1.18      161  |   -0.41 2073 |   +1.58  256 |   +5.95 1022 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Baron Walker              =  +1.17      107  |   +0.64 1035 |   +0.53 1033 |  +12.50  538 |  Butler
 892  King Grace                =  +1.17      222  |   +1.65  352 |   -0.48 2160 |  +10.11  712 |  Mississippi St.
 893  Davian Williams           =  +1.17      193  |   +0.11 1561 |   +1.06  576 |  -10.81 2563 |  Prairie View
 894  RaSheed Jones             =  +1.17      193  |   +0.94  762 |   +0.23 1371 |   +9.63  742 |  Rutgers
 895  Jonovan Wilkinson         =  +1.17      181  |   +0.90  800 |   +0.27 1319 |   +7.17  936 |  St. Thomas (MN)
 896  Sammy Jackson             =  +1.17       95  |   -0.35 2005 |   +1.52  297 |  +20.58  173 |  VCU
 897  Joaquim Boumtje Boumtje   =  +1.17      248  |   +0.19 1480 |   +0.98  629 |  +11.22  626 |  Duke
 898  Trevon Lewis              =  +1.17      136  |   +0.23 1438 |   +0.93  676 |  -10.29 2513 |  Texas Southern
 899  Roman Domon               =  +1.16      379  |   +0.45 1210 |   +0.71  863 |  +16.34  322 |  Murray St.
 900  Kolton Mitchell           =  +1.16      263  |   +1.51  405 |   -0.35 2010 |   +6.05 1015 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Jayson Petty              =  +1.16      261  |   -0.04 1719 |   +1.20  468 |   -3.36 1871 |  Central Mich.
 902  Torian Lee                =  +1.16      111  |   +0.26 1403 |   +0.90  703 |   +9.41  750 |  UC Irvine
 903  Malik Mack                =  +1.16      368  |   +0.67 1011 |   +0.49 1075 |   +7.16  937 |  Providence
 904  Cameron Fens              =  +1.15      112  |   +0.32 1345 |   +0.84  751 |   +8.84  803 |  North Carolina
 905  Darren Buchanan Jr.       =  +1.15      280  |   +0.24 1424 |   +0.91  698 |   +8.41  836 |  Rutgers
 906  Kenyon Giles              =  +1.15      294  |   +1.46  428 |   -0.30 1962 |  +10.49  683 |  Wichita St.
 907  Goc Malual                =  +1.15       99  |   -1.55 2951 |   +2.70   34 |  +12.32  546 |  Colorado
 908  Gicarri Harris            =  +1.15      235  |   +1.34  498 |   -0.19 1841 |   +6.79  960 |  Purdue
 909  Lance Waddles             =  +1.15      385  |   +1.82  284 |   -0.67 2346 |   -0.99 1645 |  Campbell
 910  Cameron Lomax             =  +1.15      117  |   +2.04  215 |   -0.89 2549 |  +16.08  338 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jameel Brown              =  +1.15      179  |   -0.42 2078 |   +1.56  266 |   +8.05  865 |  Delaware
 912  Conrad Luczynski          =  +1.15      132  |   +0.88  807 |   +0.26 1330 |   -2.26 1763 |  Central Mich.
 913  Lathan Sommerville        =  +1.14      188  |   +1.39  461 |   -0.24 1891 |   +5.61 1054 |  Washington
 914  Anton Bonke               =  +1.14      132  |   -0.07 1759 |   +1.21  458 |  +16.01  343 |  Michigan St.
 915  David Tubek               =  +1.14      268  |   +0.33 1325 |   +0.80  772 |   -5.23 2057 |  USC Upstate
 916  Cavin Holden              =  +1.13      265  |   +1.26  548 |   -0.12 1773 |   -1.92 1728 |  Montana St.
 917  Sam Brown                 =  +1.13      348  |   +0.86  819 |   +0.27 1320 |  +11.41  614 |  Davidson
 918  Jerrin Samuel             =  +1.13      133  |   +0.18 1493 |   +0.95  660 |  +11.16  632 |  Furman
 919  Nick Townsend             =  +1.12      381  |   +0.73  945 |   +0.40 1164 |   +8.12  857 |  Stanford
 920  Ian Platteeuw             =  +1.12      292  |   -0.20 1881 |   +1.33  409 |  +11.74  588 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Vincent Delano            =  +1.12      214  |   +0.95  740 |   +0.16 1440 |   -5.21 2055 |  Northern Colo.
 922  Sean Cusano               =  +1.11      134  |   +1.40  452 |   -0.29 1940 |   +8.54  825 |  Chattanooga
 923  Moussa Konare             =  +1.11      159  |   -0.10 1777 |   +1.22  456 |   +4.78 1131 |  Western Ky.
 924  Colin White               =  +1.11      120  |   +0.24 1433 |   +0.88  721 |  +10.64  672 |  Akron
 925  Martay Barnes             =  +1.11      164  |   +0.50 1158 |   +0.61  939 |  +13.12  496 |  Florida St.
 926  Dax Hall                  =  +1.11      196  |   +1.78  303 |   -0.67 2348 |  +11.93  574 |  New Mexico
 927  Kanaan Carlyle            =  +1.11      334  |   +1.07  648 |   +0.04 1579 |   +3.16 1276 |  Fla. Atlantic
 928  Dylan Williamson          =  +1.10      293  |   +0.35 1311 |   +0.76  815 |  +11.89  577 |  Rhode Island
 929  Jaxson Ford               =  +1.10      174  |   +0.21 1464 |   +0.89  706 |   -2.59 1797 |  East Texas A&M
 930  Ruben Dominguez           =  +1.10      215  |   -0.33 1987 |   +1.43  349 |  +14.36  425 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Emmanuel Okorafor         =  +1.10      113  |   +0.88  809 |   +0.22 1377 |  +10.41  687 |  Wichita St.
 932  Boubacar Djigo            =  +1.10      134  |   +0.71  957 |   +0.39 1177 |  +10.10  714 |  Marshall
 933  Denis Badalau             =  +1.10      112  |   -0.01 1694 |   +1.11  531 |  +10.41  689 |  Towson
 934  Peyton McCollum           =  +1.10      139  |   +1.53  396 |   -0.43 2100 |  +16.32  326 |  Iowa
 935  Vaughn Weems              =  +1.10      278  |   +0.87  812 |   +0.23 1372 |  +10.05  721 |  Nevada
 936  Benicio Leons             =  +1.10      187  |   +0.44 1217 |   +0.65  910 |   -2.99 1830 |  Stonehill
 937  Jamarion Batemon          =  +1.10      247  |   +0.63 1041 |   +0.46 1104 |  +16.03  341 |  Iowa St.
 938  Jaylen Alexander          =  +1.09      217  |   -1.16 2723 |   +2.25   80 |   +0.39 1533 |  Kansas St.
 939  Trevor Mullin             =  +1.09      344  |   +0.85  823 |   +0.24 1354 |   -3.31 1867 |  Yale
 940  Jaydon Young              =  +1.09      186  |   +0.92  777 |   +0.17 1435 |   +7.34  924 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Timothy Bollin            =  +1.09      255  |   -0.07 1754 |   +1.16  495 |   +2.37 1345 |  Brown
 942  Ben Defty                 =  +1.09      192  |   +0.01 1674 |   +1.08  553 |  +14.25  430 |  Arizona St.
 943  Shane Cherry              =  +1.09      228  |   +0.94  765 |   +0.15 1456 |   -2.56 1793 |  Mercer
 944  Luke Laczkowski           =  +1.09       94  |   +0.16 1507 |   +0.92  683 |  +16.99  299 |  Saint Louis
 945  Beau Billingsley          =  +1.09      134  |   -0.43 2096 |   +1.52  296 |   +0.91 1473 |  A&M-Corpus Christi
 946  Trevon Carter-Givens      =  +1.09      111  |   -0.36 2015 |   +1.44  335 |  +15.20  384 |  Creighton
 947  Nino Carter-Smith         =  +1.08      111  |   +0.86  818 |   +0.22 1378 |   +7.93  870 |  NIU
 948  Jahmere Tripp             =  +1.08      220  |   +1.23  568 |   -0.14 1791 |  +13.32  484 |  Rhode Island
 949  Triston Wilson            =  +1.08      316  |   +1.38  462 |   -0.30 1956 |   -3.47 1883 |  Presbyterian
 950  Jake DiMichele            =  +1.08      220  |   +0.79  884 |   +0.30 1292 |  +10.03  722 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Preston Squire            =  +1.08      254  |   -0.11 1782 |   +1.19  472 |   +4.51 1158 |  Bowling Green
 952  Jaxon Prunty              =  +1.08      130  |   +0.80  875 |   +0.28 1311 |   -1.09 1652 |  Western Caro.
 953  Jalen Pitre               =  +1.08      156  |   +0.71  958 |   +0.37 1203 |   +0.44 1528 |  Buffalo
 954  Jonathan Griman           =  +1.08      125  |   +0.38 1280 |   +0.70  879 |   +8.29  842 |  Arizona St.
 955  Kameron Foman             =  +1.07      262  |   +0.55 1101 |   +0.52 1041 |   -6.24 2152 |  Chicago St.
 956  Mohammad Habhab           =  +1.07      302  |   -0.07 1758 |   +1.14  510 |   +4.37 1176 |  Eastern Mich.
 957  B.J. Edwards              =  +1.07      303  |   +0.71  964 |   +0.36 1210 |   +7.41  918 |  Oklahoma
 958  Grant Neal                =  +1.06      169  |   +0.54 1110 |   +0.52 1045 |   -2.75 1812 |  Bellarmine
 959  EJ Horton                 =  +1.06      163  |   -0.91 2543 |   +1.97  132 |   +8.19  851 |  North Texas
 960  Ronnie Harrison           =  +1.06      267  |   +0.74  935 |   +0.32 1253 |   +0.98 1468 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Karim Rtail               =  +1.06      193  |   +2.55   94 |   -1.49 2945 |   +2.32 1348 |  Campbell
 962  Mike James                =  +1.06      361  |   -0.37 2029 |   +1.43  348 |   +8.68  814 |  South Fla.
 963  Nedas Raupelis            =  +1.06      183  |   +0.76  910 |   +0.29 1301 |  +10.89  653 |  Rhode Island
 964  Xabi Lopez                =  +1.06       97  |   +1.42  447 |   -0.37 2027 |   +4.77 1134 |  Abilene Christian
 965  Siebe Ledegen             =  +1.05      256  |   +1.21  573 |   -0.16 1813 |   +5.81 1033 |  Ohio
 966  Sheek Pearson             =  +1.05      127  |   +0.76  909 |   +0.29 1306 |  +16.74  307 |  Saint Louis
 967  Elijah Jones              =  +1.05      216  |   +0.04 1636 |   +1.01  607 |  +13.89  449 |  George Mason
 968  Damon Howard Jr           =  +1.05       90  |   -0.40 2056 |   +1.45  334 |  +11.95  573 |  Tennessee St.
 969  Amael L'Etang             =  +1.05      294  |   +0.45 1209 |   +0.59  958 |   +6.23 1000 |  Dayton
 970  Erik Makke                =  +1.05      245  |   +1.61  369 |   -0.57 2248 |   +3.76 1239 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Zoom Diallo               =  +1.04      282  |   +0.28 1378 |   +0.76  809 |   +6.24  999 |  Kentucky
 972  Taj Au-Duke               =  +1.04      360  |   +0.10 1575 |   +0.94  670 |   +9.32  758 |  St. Bonaventure
 973  Kai Rogers                =  +1.04      194  |   -0.23 1895 |   +1.26  435 |   +6.39  984 |  Oklahoma
 974  Brice Dessert             =  +1.04      206  |   +0.72  948 |   +0.32 1267 |  +14.56  418 |  LSU
 975  Kory Mincy                =  +1.04      318  |   +0.02 1657 |   +1.01  602 |   +9.96  726 |  South Carolina
 976  Dasonte Bowen             =  +1.03      354  |   +1.33  502 |   -0.29 1946 |   +4.84 1124 |  Penn St.
 977  CJ Luster                 =  +1.03      272  |   +1.89  257 |   -0.86 2516 |   +7.68  893 |  UNCW
 978  Jaylen Smith              =  +1.03      351  |   +1.13  618 |   -0.09 1735 |   +3.04 1288 |  Kansas City
 979  Jordy Barnes              =  +1.03      310  |   +0.15 1517 |   +0.88  722 |   +1.00 1465 |  Utah Valley
 980  Michael Marcus Jr.        =  +1.03      101  |   +0.83  844 |   +0.19 1416 |  +18.24  251 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Caden Pierce              =  +1.02      255  |   +0.55 1105 |   +0.48 1089 |   +5.37 1082 |  Purdue
 982  Bubu Benjamin             =  +1.02      296  |   +0.12 1556 |   +0.90  702 |   +3.52 1252 |  Old Dominion
 983  Nigel James Jr.           =  +1.02      304  |   -1.02 2628 |   +2.04  125 |  +15.42  372 |  Marquette
 984  Tylen Riley               =  +1.02      196  |   +0.48 1170 |   +0.53 1026 |  +11.83  582 |  Cincinnati
 985  Devin Vanterpool          =  +1.02      116  |   +0.08 1596 |   +0.94  674 |  +11.41  613 |  Providence
 986  Amarion Dickerson         =  +1.02      229  |   +1.21  579 |   -0.19 1846 |   +7.83  886 |  Grand Canyon
 987  Yonatan Levy              =  +1.02      215  |   +0.47 1191 |   +0.55 1005 |   +6.14 1009 |  Chattanooga
 988  Jalen Wilson              =  +1.01      159  |   -0.44 2106 |   +1.45  331 |   -3.20 1855 |  UNI
 989  Jabez Jenkins             =  +1.01      247  |   -0.56 2226 |   +1.57  265 |   +4.05 1210 |  Belmont
 990  Ace Buckner               =  +1.01      381  |   +1.51  404 |   -0.51 2188 |   +2.26 1356 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Jackson Rasmussen         =  +1.01       95  |   +0.48 1176 |   +0.53 1037 |  +19.97  189 |  Oregon St.
 992  Dontrez Williams          =  +1.01      234  |   +0.26 1406 |   +0.75  822 |   +2.87 1303 |  UNLV
 993  Tamiel Green              =  +1.01      174  |   +0.57 1083 |   +0.44 1128 |   -3.61 1905 |  Northern Ariz.
 994  Montana Wheeler           =  +1.01      155  |   +1.09  640 |   -0.08 1718 |   +3.91 1224 |  Kansas St.
 995  Dylan Darling             =  +1.01      323  |   -0.84 2477 |   +1.84  172 |  +10.02  723 |  Grand Canyon
 996  Max Pikaar                =  +1.00      302  |   +1.46  423 |   -0.46 2130 |   +6.14 1008 |  Southern Ill.
 997  Tyler Doyle               =  +1.00      364  |   +1.00  696 |   -0.00 1638 |   -4.73 2012 |  Bellarmine
 998  Salim London              =  +1.00      351  |   +0.69  989 |   +0.31 1276 |   +1.85 1398 |  UAB
 999  Kruz McClure              =  +1.00      221  |   -1.09 2682 |   +2.09  109 |  +13.93  448 |  DePaul
1000  Andrew Osasuyi            =  +1.00      110  |   +0.23 1442 |   +0.77  798 |  +12.54  537 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  D.J. Wagner               =  +1.00      306  |   +0.69  984 |   +0.30 1285 |   +7.42  917 |  Maryland
1002  LeJuan Watts              =  +1.00      322  |   +1.25  552 |   -0.26 1907 |   +4.22 1190 |  Washington
1003  Kenyon DeMuynck           =  +0.99      215  |   +0.94  769 |   +0.06 1558 |   -5.72 2110 |  Idaho St.
1004  Jemai Lake                =  +0.99      151  |   +0.96  734 |   +0.03 1590 |  +17.47  280 |  Oregon St.
1005  Jaion Pitt                =  +0.99      331  |   +0.38 1274 |   +0.61  942 |   +4.32 1183 |  Pacific
1006  Fynn Lastring             =  +0.99      181  |   +0.34 1323 |   +0.65  912 |   +7.25  929 |  New Mexico
1007  Kameron Taylor            =  +0.99      356  |   +1.79  299 |   -0.79 2468 |  +12.39  544 |  Florida St.
1008  Jalen Vazquez             =  +0.99      228  |   +0.93  774 |   +0.06 1560 |   +3.90 1227 |  Lehigh
1009  Tyus Parrish-Tillman      =  +0.99      211  |   -0.08 1765 |   +1.06  572 |   -0.76 1627 |  UC Riverside
1010  Isaiah Johnson-Arigu      =  +0.99      261  |   +1.84  272 |   -0.86 2517 |   -4.13 1956 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Solomon Ominu             =  +0.98      147  |   +0.23 1440 |   +0.75  819 |   -4.92 2030 |  LSU New Orleans
1012  Dai Dai Ames              =  +0.98      245  |   +0.30 1366 |   +0.69  885 |   +7.35  923 |  Tennessee
1013  Malchiah Marable          =  +0.98      138  |   +0.09 1589 |   +0.89  708 |   -0.55 1613 |  Central Ark.
1014  Benny Gealer              =  +0.98      276  |   +1.01  689 |   -0.03 1663 |   +7.54  906 |  UIC
1015  Anthony Thompson          =  +0.98      223  |   +0.44 1218 |   +0.54 1024 |  +10.09  717 |  Ohio St.
1016  Diing Maiwen              =  +0.98       95  |   +0.33 1330 |   +0.64  916 |   +2.36 1346 |  FDU
1017  Jaylen Benard             =  +0.98      362  |   +1.11  629 |   -0.14 1786 |   -0.21 1585 |  Longwood
1018  Quan Lax                  =  +0.97      162  |   +1.25  554 |   -0.27 1929 |   -3.58 1899 |  North Ala.
1019  BJ Ranson                 =  +0.97      306  |   -0.05 1725 |   +1.02  599 |   +8.24  846 |  Saint Joseph's
1020  Tama Isaac                =  +0.97      242  |   +0.25 1410 |   +0.72  857 |   +4.44 1168 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Halvine Dzellat           =  +0.97      279  |   +0.03 1650 |   +0.94  671 |  +11.60  601 |  Seattle U
1022  Uzziah Buntyn             =  +0.97      192  |   +1.02  677 |   -0.06 1690 |   +5.06 1104 |  NIU
1023  Cade Norris               =  +0.96      283  |   +1.35  484 |   -0.39 2056 |   -0.18 1584 |  Samford
1024  Gregory Dunson Jr         =  +0.96      144  |   +0.83  846 |   +0.13 1479 |   +5.63 1050 |  Colorado St.
1025  Emmanuel Innocenti        =  +0.96      179  |   +0.71  966 |   +0.26 1338 |   +8.86  802 |  Arizona St.
1026  Abou Magassa              =  +0.96      150  |   +1.14  611 |   -0.18 1828 |   -1.11 1653 |  UNC Asheville
1027  Alex Couto                =  +0.96      122  |   +0.35 1299 |   +0.61  946 |   +2.00 1378 |  Oral Roberts
1028  Hayden Jones              =  +0.96      136  |   +0.27 1398 |   +0.69  881 |   +2.67 1323 |  Wisconsin
1029  Sam Orme                  =  +0.95      213  |   +0.25 1415 |   +0.70  875 |  +11.71  593 |  Nebraska
1030  Jaquan Womack             =  +0.95      296  |   +0.62 1047 |   +0.33 1241 |   +7.06  946 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Aidan Cammann             =  +0.95      169  |   +0.61 1056 |   +0.34 1226 |  +11.07  638 |  Stanford
1032  Khoi Thurmon              =  +0.95      169  |   -0.27 1936 |   +1.22  454 |   +4.99 1111 |  Old Dominion
1033  Marqui Worthy             =  +0.95      264  |   +1.48  413 |   -0.53 2212 |   +7.86  880 |  San Diego
1034  Dominick Nelson           =  +0.95      318  |   -0.06 1739 |   +1.01  605 |   +0.49 1517 |  Utah Valley
1035  Isaiah Lewis              =  +0.95      148  |   -0.06 1736 |   +1.00  610 |   -0.81 1632 |  A&M-Corpus Christi
1036  Chris Riddle              =  +0.95       92  |   +0.91  784 |   +0.03 1584 |   +1.18 1452 |  Toledo
1037  Roddy Gayle Jr.           =  +0.95      286  |   +0.15 1519 |   +0.79  781 |   +3.90 1229 |  Michigan
1038  Kayvaun Mulready          =  +0.94      398  |   +1.78  301 |   -0.84 2501 |  +10.53  680 |  Georgetown
1039  Matthieu Biembongo        =  +0.94      114  |   -0.91 2535 |   +1.85  170 |   -0.95 1641 |  Western Ill.
1040  Logan Duncomb             =  +0.94      312  |   +1.97  237 |   -1.03 2672 |  +11.36  618 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Isaiah Williams           =  +0.94      144  |   +0.40 1261 |   +0.54 1013 |  +10.41  688 |  Wright St.
1042  Al Amadou                 =  +0.94      101  |   +1.49  412 |   -0.55 2228 |   -7.33 2253 |  Milwaukee
1043  Roddie Anderson III       =  +0.94      305  |   +0.02 1658 |   +0.92  693 |  +10.12  710 |  Seton Hall
1044  Rashaud Marshall          =  +0.94      220  |   -0.05 1734 |   +0.99  622 |   -2.37 1777 |  Austin Peay
1045  Braylon Wenger            =  +0.93      339  |   -0.15 1821 |   +1.08  556 |   +4.37 1177 |  Louisiana Tech
1046  Oliver Junker             =  +0.93      109  |   +0.49 1166 |   +0.44 1123 |   -0.46 1602 |  North Dakota St.
1047  Massamba Diop             =  +0.93      238  |   +1.32  508 |   -0.39 2055 |   +8.71  811 |  Gonzaga
1048  EJ Vernon                 =  +0.93      175  |   -0.63 2292 |   +1.56  270 |   +6.39  983 |  Boston U.
1049  KJ LaMonte                =  +0.93      270  |   +0.57 1086 |   +0.36 1208 |   -4.08 1948 |  Mercer
1050  Samson Aletan             =  +0.93       91  |   -0.53 2197 |   +1.45  328 |  +12.91  508 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Marley Zeller             =  +0.92      133  |   +0.32 1337 |   +0.60  952 |   +3.94 1220 |  Cal St. Fullerton
1052  Will Shaver               =  +0.92      218  |   +0.16 1516 |   +0.77  801 |   +0.52 1511 |  Samford
1053  Isaac Hawkins             =  +0.92      181  |   +1.02  678 |   -0.10 1741 |   +1.25 1446 |  Utah Valley
1054  Joshua Dalton             =  +0.92      311  |   +0.81  868 |   +0.11 1498 |   -2.54 1791 |  Elon
1055  Khaman Maker              =  +0.92      165  |   -0.01 1698 |   +0.93  679 |   +8.98  789 |  Marshall
1056  Jaylen Thompson           =  +0.92      204  |   -0.52 2194 |   +1.44  338 |   +4.51 1160 |  Pacific
1057  Mister Dean               =  +0.91      104  |   +0.93  776 |   -0.01 1646 |   +3.79 1236 |  UCF
1058  Luke Jack                 =  +0.91      154  |   -0.38 2039 |   +1.29  422 |   -3.28 1862 |  Lipscomb
1059  Kayde Dotson              =  +0.91      149  |   +0.18 1491 |   +0.73  839 |   -1.13 1654 |  UC San Diego
1060  Scottie Hubbard           =  +0.91      107  |   +0.60 1062 |   +0.31 1278 |   +6.89  955 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jaiden Glover-Toscano     =  +0.91      307  |   +0.02 1670 |   +0.90  705 |   +9.11  777 |  Saint Joseph's
1062  Dallas Washington         =  +0.91      143  |   +0.17 1505 |   +0.74  832 |   -0.23 1587 |  UC Riverside
1063  Dylan James               =  +0.91      268  |   -0.46 2118 |   +1.36  384 |  +17.94  264 |  George Washington
1064  Julien Gomez              =  +0.91      184  |   +0.47 1184 |   +0.44 1129 |   +7.04  947 |  Western Mich.
1065  Kristian Gonzalez         =  +0.91      242  |   +0.60 1061 |   +0.30 1286 |   +0.23 1553 |  Idaho
1066  Chansey Willis Jr.        =  +0.91      286  |   +0.74  928 |   +0.16 1441 |   +1.54 1425 |  Kent St.
1067  LA Pratt                  =  +0.90      385  |   +0.90  793 |   -0.00 1636 |   +0.03 1563 |  Northwestern
1068  Devin Royal               =  +0.90      341  |   +0.31 1352 |   +0.59  965 |   +7.84  884 |  Villanova
1069  Yoav Vitlem               =  +0.90      344  |   -0.92 2548 |   +1.81  178 |   +4.87 1121 |  San Francisco
1070  Jackson Holt              =  +0.89      171  |   +0.27 1390 |   +0.62  934 |   -2.21 1758 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Onyx Nnani                =  +0.89      293  |   -0.31 1977 |   +1.21  461 |   -4.25 1971 |  Bryant
1072  JaQualon "JQ" Roberts     =  +0.89      148  |   +0.34 1320 |   +0.55 1010 |  +13.20  491 |  Davidson
1073  Kris Keinys               =  +0.89      137  |   +0.39 1262 |   +0.49 1071 |   +8.67  816 |  Houston Christian
1074  John Carter               =  +0.89      210  |   -0.63 2294 |   +1.52  290 |  +11.81  583 |  Davidson
1075  Julius Thedford           =  +0.88      192  |   +0.79  880 |   +0.09 1524 |   +4.26 1188 |  Memphis
1076  Gabe Weis                 =  +0.88      129  |   +0.69  991 |   +0.19 1415 |   +4.45 1166 |  Western Ky.
1077  Jacob Dar                 =  +0.88      288  |   +0.37 1285 |   +0.51 1056 |   +3.35 1266 |  Rice
1078  Kaden House               =  +0.88      244  |   +0.71  961 |   +0.17 1431 |   +5.27 1090 |  Maryland
1079  Isaiah Henry              =  +0.88      345  |   +0.73  940 |   +0.15 1460 |   -2.92 1824 |  Queens (NC)
1080  Madden Collins            =  +0.88      356  |   +1.74  314 |   -0.86 2525 |   +0.30 1545 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Fabian Flores             =  +0.88      169  |   -0.19 1869 |   +1.07  570 |  +13.46  477 |  DePaul
1082  Jaden Daughtry            =  +0.88      228  |   +0.71  959 |   +0.16 1443 |   +5.58 1060 |  Stony Brook
1083  Alonzo Dodd               =  +0.87      266  |   +0.95  752 |   -0.07 1711 |   -5.14 2048 |  East Texas A&M
1084  Cooper Haynes             =  +0.87      103  |   +0.15 1518 |   +0.72  848 |   +6.95  952 |  Belmont
1085  Adriel Nyorha             =  +0.87      365  |   +0.82  859 |   +0.06 1556 |   +4.35 1181 |  Pacific
1086  Rene D'Amelio             =  +0.87      181  |   -0.13 1799 |   +1.00  617 |   +0.29 1546 |  California Baptist
1087  Jaylin Stewart            =  +0.87      113  |   +1.37  471 |   -0.50 2182 |   +6.27  994 |  SMU
1088  Kerem Konan               =  +0.87      322  |   +0.74  922 |   +0.12 1490 |   +8.10  861 |  Duquesne
1089  Zach Clemence             =  +0.87      225  |   +0.77  903 |   +0.10 1516 |  +11.43  612 |  Texas A&M
1090  Trevon Payton             =  +0.86      254  |   -0.73 2378 |   +1.59  250 |   -0.88 1634 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Hank Alvey                =  +0.86      258  |   +0.47 1189 |   +0.39 1165 |   +2.17 1361 |  Lehigh
1092  Donovan Williams Jr.      =  +0.86      125  |   +1.44  437 |   -0.58 2267 |  +15.54  360 |  Georgia
1093  Chendall Weaver           =  +0.86      191  |   +0.43 1228 |   +0.43 1136 |  +14.44  424 |  Houston
1094  Darius Bivins             =  +0.86      312  |   +0.94  763 |   -0.08 1719 |   +6.95  951 |  Saint Mary's (CA)
1095  Griffen Goodbary          =  +0.86       94  |   +0.22 1459 |   +0.64  918 |   +7.29  926 |  Drake
1096  HARRY.BEAUCHAMP           =  +0.86       99  |   +0.10 1574 |   +0.75  821 |   -1.52 1696 |  Central Ark.
1097  Jason Clarke Jr.          =  +0.86      176  |   +0.42 1239 |   +0.43 1130 |   +1.41 1430 |  IU Indy
1098  Ponce James               =  +0.86      221  |   -1.26 2780 |   +2.11  107 |   +6.19 1004 |  N.C. A&T
1099  Milhan Charles            =  +0.85      131  |   +0.51 1139 |   +0.33 1235 |   +6.31  989 |  Fla. Atlantic
1100  Elijah Mahi               =  +0.85      278  |   +0.95  748 |   -0.10 1744 |   +5.78 1035 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  RJ Jones                  =  +0.85      151  |   +0.54 1112 |   +0.31 1281 |   +2.40 1342 |  Washington St.
1102  Johnny Kinziger           =  +0.84      346  |   +1.00  698 |   -0.15 1807 |   +4.15 1197 |  Illinois St.
1103  Kaleb Glenn               =  +0.84      156  |   -0.36 2018 |   +1.20  470 |  +13.09  498 |  Michigan St.
1104  Chaze Harris              =  +0.83      219  |   +1.55  387 |   -0.71 2389 |   +8.24  849 |  Charlotte
1105  Rory Hawke                =  +0.83       94  |   +1.30  516 |   -0.47 2147 |  +13.55  472 |  Saint Mary's (CA)
1106  Mouhamed Sylla            =  +0.83      213  |   +0.73  942 |   +0.10 1517 |  +14.24  432 |  West Virginia
1107  Luke Winkel               =  +0.83      264  |   +0.69  985 |   +0.14 1470 |   +0.60 1503 |  North Dakota
1108  Antione West              =  +0.83      295  |   +0.49 1165 |   +0.34 1230 |   +5.51 1068 |  Purdue
1109  Jonathan Moss             =  +0.83      162  |   +0.30 1367 |   +0.53 1031 |   +4.07 1207 |  App State
1110  Cole Certa                =  +0.83      371  |   -0.20 1876 |   +1.02  597 |   +2.12 1367 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Hudson Mayes              =  +0.82      245  |   +1.28  533 |   -0.46 2127 |   +8.46  833 |  New Mexico
1112  Eternity Eguagie          =  +0.82      221  |   +1.26  540 |   -0.44 2119 |   +6.05 1014 |  Rice
1113  Youssouf Singare          =  +0.82      198  |   -1.05 2652 |   +1.87  163 |  -14.54 2798 |  Wagner
1114  Brock McClure             =  +0.81       95  |   +1.19  586 |   -0.38 2042 |   +9.85  735 |  Southern Ill.
1115  Kamari Jones              =  +0.81      111  |   +0.26 1404 |   +0.55 1002 |   -3.70 1911 |  LIU
1116  Dylan Bordon              =  +0.81      374  |   -0.47 2131 |   +1.29  426 |   +4.60 1151 |  San Francisco
1117  Walter Campbell           =  +0.81      114  |   -0.09 1771 |   +0.90  704 |   -2.46 1785 |  LSU New Orleans
1118  Axton Perry               =  +0.81      168  |   +1.01  692 |   -0.20 1859 |   -4.86 2020 |  Southeast Mo. St.
1119  Nate Pickens              =  +0.80      187  |   +0.47 1180 |   +0.33 1244 |  +13.99  442 |  BYU
1120  Drae Vasser               =  +0.80      121  |   +0.38 1273 |   +0.42 1146 |   +2.64 1327 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Aidan Hadaway             =  +0.80      161  |   -0.64 2304 |   +1.45  332 |   -1.24 1665 |  Green Bay
1122  Braden Frager             =  +0.80      327  |   +0.95  741 |   -0.15 1803 |  +12.65  528 |  Nebraska
1123  Antoine Lorick III        =  +0.80      247  |   +0.42 1243 |   +0.38 1187 |   -1.37 1684 |  Buffalo
1124  Tianhao (Howie) Wu        =  +0.80      124  |   +0.42 1240 |   +0.38 1193 |  -14.56 2799 |  Mississippi Val.
1125  Jasen Green               =  +0.79      195  |   +0.80  878 |   -0.00 1637 |   +5.41 1077 |  Creighton
1126  Chad Cook                 =  +0.79      132  |   -0.94 2571 |   +1.74  197 |   +6.38  986 |  Richmond
1127  Jeremy Foumena            =  +0.79      128  |   +0.73  941 |   +0.06 1554 |   +4.19 1193 |  UNLV
1128  Omarr Smith               =  +0.79       95  |   +0.08 1600 |   +0.71  859 |   +0.83 1481 |  New Mexico St.
1129  Cale Barclay              =  +0.79      210  |   +0.47 1186 |   +0.32 1252 |   -7.97 2311 |  Southern Utah
1130  Dhani Miller              =  +0.79      251  |   -0.20 1880 |   +0.99  624 |   +1.76 1403 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Malick Kordel             =  +0.79      174  |   -0.13 1806 |   +0.92  691 |  +11.03  641 |  Minnesota
1132  Mekai Johnson             =  +0.78      116  |   -0.40 2055 |   +1.18  476 |   +8.93  795 |  Saint Joseph's
1133  Pace Prosser              =  +0.78      495  |   +1.71  327 |   -0.93 2586 |   +5.61 1053 |  Siena
1134  Jeremiah Cherry           =  +0.78      248  |   +0.93  775 |   -0.15 1806 |   +9.84  736 |  San Diego St.
1135  Orlando Lovejoy           =  +0.78      299  |   +0.26 1401 |   +0.52 1050 |   -1.41 1689 |  Green Bay
1136  Devin Williams            =  +0.78      220  |   +0.81  870 |   -0.03 1661 |   +9.26  764 |  Seton Hall
1137  LJ Smith                  =  +0.78      194  |   +1.45  430 |   -0.68 2353 |   +9.92  728 |  Ohio St.
1138  Aaron Goldstein           =  +0.77      125  |   +1.18  595 |   -0.40 2071 |   +2.46 1339 |  South Alabama
1139  Gerard O'Keefe            =  +0.77      340  |   +0.97  732 |   -0.19 1847 |   +6.28  990 |  Columbia
1140  Adam Harakow              =  +0.77      237  |   +0.07 1613 |   +0.71  870 |   +6.44  980 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Akai Fleming              =  +0.77       96  |   +0.53 1117 |   +0.24 1349 |  +15.28  377 |  Cincinnati
1142  Luka Savanovic            =  +0.77      114  |   +0.77  907 |   +0.00 1632 |   +1.90 1394 |  Campbell
1143  Jon Mekonnen              =  +0.77      256  |   +1.60  373 |   -0.83 2496 |   +5.95 1024 |  South Dakota St.
1144  Gavin Gores               =  +0.77      211  |   -0.17 1853 |   +0.94  666 |  +11.09  637 |  Wyoming
1145  Rytis Petraitis           =  +0.76      118  |   +0.62 1052 |   +0.15 1458 |  +10.82  660 |  New Mexico
1146  KC Ugwuakazi              =  +0.76      222  |   -0.60 2262 |   +1.36  383 |   -5.77 2117 |  Robert Morris
1147  Jayden Harris             =  +0.76      283  |   +0.43 1231 |   +0.33 1236 |   +0.25 1551 |  UMass Lowell
1148  Milan Momcilovic          =  +0.76      355  |   +0.74  930 |   +0.02 1610 |   +4.38 1173 |  Kentucky
1149  Noah Cleveland            =  +0.76      197  |   -0.50 2162 |   +1.26  443 |   +4.31 1184 |  Illinois St.
1150  Joshua Obiora             =  +0.75      339  |   +1.22  570 |   -0.47 2138 |   -1.35 1679 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Michael Belle             =  +0.75      177  |   +0.33 1329 |   +0.42 1141 |   +9.88  732 |  VCU
1152  Tai Turnage               =  +0.75      223  |   +0.85  832 |   -0.10 1742 |   -0.80 1631 |  Quinnipiac
1153  Sir Issac Herron          =  +0.75      108  |   +0.24 1427 |   +0.51 1057 |   +2.72 1316 |  Temple
1154  Vincent Neugebauer        =  +0.75      239  |   -0.36 2011 |   +1.10  538 |   +2.51 1334 |  Belmont
1155  Sayon Keita               =  +0.74      228  |   +0.36 1297 |   +0.39 1174 |   +5.00 1109 |  North Carolina
1156  Dallis Dillard            =  +0.74      198  |   +0.48 1177 |   +0.26 1332 |   +1.64 1417 |  Temple
1157  Elijah Duval              =  +0.74      195  |   +0.81  867 |   -0.07 1712 |   +3.95 1218 |  UAB
1158  Josh Bowman               =  +0.74      121  |   +1.12  628 |   -0.38 2043 |   +8.06  864 |  Chattanooga
1159  Jamari Phillips           =  +0.74      250  |   +0.02 1656 |   +0.71  861 |   +0.86 1478 |  Washington St.
1160  Dorian Finister           =  +0.73      221  |   -0.34 2001 |   +1.08  559 |   +7.41  919 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Jorke Aav                 =  +0.73      186  |   +0.02 1662 |   +0.72  854 |   +0.47 1521 |  Longwood
1162  Luke Gray                 =  +0.73      251  |   +0.20 1469 |   +0.53 1032 |   -3.09 1845 |  Oral Roberts
1163  Billy Smith               =  +0.73      306  |   +1.40  451 |   -0.67 2349 |   +0.84 1480 |  IU Indy
1164  Jasai Miles               =  +0.73      343  |   +0.35 1304 |   +0.38 1194 |   +1.95 1386 |  LMU (CA)
1165  Jaylen Harrell            =  +0.73      313  |   +1.63  358 |   -0.91 2571 |   -1.36 1683 |  Washington St.
1166  Jibbe Sicking             =  +0.72      262  |   -0.87 2509 |   +1.59  254 |   +3.36 1264 |  Kansas City
1167  Cade Bennett              =  +0.72      194  |   +1.13  617 |   -0.41 2078 |   -5.79 2120 |  Northern Ariz.
1168  Katrelle Harmon           =  +0.72      252  |   +0.78  886 |   -0.07 1704 |   +7.13  938 |  Creighton
1169  Riley Jacobs              =  +0.71      330  |   -0.03 1710 |   +0.74  833 |   -5.82 2125 |  UMBC
1170  Elton James               =  +0.71      150  |   +0.45 1213 |   +0.26 1331 |   +1.56 1422 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Hunter Harding            =  +0.71      160  |   +0.93  770 |   -0.22 1870 |   -2.07 1746 |  Elon
1172  Tunde Vahlberg Fasasi     =  +0.71      292  |   +0.49 1161 |   +0.22 1388 |   +8.67  818 |  New Mexico
1173  Christopher Kirkpatrick   =  +0.71      289  |   +0.94  757 |   -0.23 1882 |   +1.94 1390 |  Princeton
1174  Josh Goodwin              =  +0.71      102  |   +0.05 1627 |   +0.66  903 |   +3.57 1249 |  Northeastern
1175  Jeremy Clayville          =  +0.71      118  |   -0.45 2112 |   +1.16  499 |   -3.00 1835 |  Le Moyne
1176  Jevon Porter              =  +0.71      339  |   +1.02  683 |   -0.31 1965 |   +2.14 1363 |  LMU (CA)
1177  Ethan Elliott             =  +0.71      193  |   -0.02 1707 |   +0.73  844 |   +2.51 1332 |  Northern Ky.
1178  Chidi Chiakwelu           =  +0.70      227  |   +0.27 1389 |   +0.43 1134 |   -3.09 1844 |  Presbyterian
1179  Keelan Steele             =  +0.70      117  |   +0.30 1364 |   +0.41 1156 |   +0.77 1491 |  Mercer
1180  Brandon Fussell           =  +0.70      137  |   +0.67 1009 |   +0.03 1586 |   +1.72 1409 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Luke Rasmussen            =  +0.70      250  |   +0.11 1571 |   +0.60  955 |   +5.13 1098 |  Marshall
1182  Julen Iturbe              =  +0.70      309  |   +0.46 1198 |   +0.24 1357 |   +1.06 1463 |  American
1183  Elijah Saunders           =  +0.70      148  |   +0.98  717 |   -0.28 1936 |   +7.55  903 |  Providence
1184  Buddy Hammer Jr.          =  +0.70      151  |   +0.02 1663 |   +0.68  891 |   +8.99  788 |  Akron
1185  Jay Rodgers               =  +0.70      100  |   +0.15 1528 |   +0.55 1008 |   +9.33  756 |  Penn St.
1186  Isaiah Sutherland         =  +0.70      172  |   +0.61 1058 |   +0.09 1529 |   -1.26 1667 |  Green Bay
1187  Kole Williams             =  +0.69      191  |   +0.38 1279 |   +0.31 1274 |   -3.74 1919 |  Le Moyne
1188  Mason Lee                 =  +0.69      245  |   +0.76  911 |   -0.07 1701 |   +1.31 1439 |  North Florida
1189  Brett Freeman             =  +0.69      140  |   -0.49 2155 |   +1.18  475 |   -1.66 1710 |  Tarleton St.
1190  Clyde Walters             =  +0.69       92  |   -0.11 1788 |   +0.81  770 |  +12.21  556 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Jordan Clayton            =  +0.69      337  |   +0.43 1234 |   +0.27 1329 |   +0.12 1558 |  Massachusetts
1192  K.J. Windham              =  +0.69      292  |   +0.49 1162 |   +0.20 1409 |   +6.00 1019 |  James Madison
1193  Uriyah Rojas              =  +0.69      276  |   +1.58  381 |   -0.89 2551 |   +9.79  738 |  Wyoming
1194  Desmond Kent Jr.          =  +0.69      169  |   +0.67 1008 |   +0.02 1609 |   -4.10 1950 |  A&M-Corpus Christi
1195  Reid Ducharme             =  +0.69      363  |   +1.52  400 |   -0.83 2492 |   +5.86 1030 |  Siena
1196  Nick Petronio             =  +0.69      306  |   +0.70  979 |   -0.01 1644 |   +3.66 1242 |  Delaware
1197  Will James, Jr.           =  +0.69      289  |   -0.28 1946 |   +0.97  634 |   +0.27 1549 |  Toledo
1198  Lee Dort                  =  +0.69      100  |   +0.80  874 |   -0.12 1765 |   +7.60  899 |  California
1199  Jackson Williams          =  +0.69      128  |   -0.07 1746 |   +0.75  823 |  +12.50  539 |  Duquesne
1200  Trevian Carson            =  +0.68      119  |   +0.47 1190 |   +0.22 1387 |  +13.95  444 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Kiyan Anthony             =  +0.68      234  |   -0.26 1923 |   +0.94  668 |  +13.15  495 |  Syracuse
1202  Langston Redfield         =  +0.68      124  |   +0.52 1130 |   +0.16 1442 |   +4.76 1137 |  UC Irvine
1203  Zander Carter             =  +0.68      254  |   +0.74  934 |   -0.06 1685 |   +2.48 1336 |  Liberty
1204  Sean Logan                =  +0.68      295  |   -0.80 2441 |   +1.48  315 |   +7.59  900 |  Saint Joseph's
1205  Korbin Dixon              =  +0.68      108  |   -0.45 2116 |   +1.14  514 |   +0.74 1493 |  Elon
1206  Guillaume Grotzinger      =  +0.68      269  |   -0.23 1899 |   +0.91  697 |   +5.06 1103 |  Loyola Chicago
1207  Shane Blakeney            =  +0.68      129  |   +0.64 1031 |   +0.04 1580 |  +11.05  639 |  South Carolina
1208  Caleb Foster              =  +0.68      225  |   +0.45 1212 |   +0.23 1369 |   +9.39  751 |  Duke
1209  Evan Stinson              =  +0.68      182  |   -0.73 2372 |   +1.41  360 |   +5.50 1072 |  Stanford
1210  Josh Irving               =  +0.68      147  |   -0.34 1999 |   +1.02  600 |  +15.19  385 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Ryan Blount               =  +0.67      217  |   +0.37 1286 |   +0.30 1288 |   +2.31 1349 |  Tulane
1212  Precious Idiaru           =  +0.67      255  |   +1.41  449 |   -0.74 2414 |   -0.25 1588 |  IU Indy
1213  Tijan Saine Jr.           =  +0.67      339  |   +1.02  679 |   -0.35 2006 |   +1.00 1466 |  FIU
1214  Xander Pintelon           =  +0.67      189  |   -0.15 1826 |   +0.82  763 |  +11.69  595 |  Wake Forest
1215  Demar Burton              =  +0.66      170  |   +0.52 1128 |   +0.14 1466 |   -9.99 2485 |  Eastern Ill.
1216  Kyle Evans                =  +0.66      144  |   -0.28 1947 |   +0.94  662 |  +13.23  487 |  NC State
1217  Foday Sheriff             =  +0.66      195  |   +1.47  419 |   -0.81 2477 |   -6.81 2197 |  Chicago St.
1218  Marin Petkov              =  +0.66      117  |   -0.22 1889 |   +0.88  719 |   +4.77 1132 |  Ohio
1219  Oscar Goodman             =  +0.66      110  |   +0.36 1295 |   +0.30 1282 |   +9.89  731 |  Michigan
1220  Jonas Nichols             =  +0.66      100  |   +1.13  619 |   -0.47 2142 |   +6.51  975 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Caden Symons              =  +0.66      289  |   +0.81  864 |   -0.15 1805 |   +1.56 1423 |  Evansville
1222  Ryan Burbach              =  +0.66      152  |   -0.17 1848 |   +0.83  758 |   +4.60 1148 |  Cornell
1223  Gasper Kocevar            =  +0.65      101  |   -0.06 1743 |   +0.71  860 |   +4.72 1140 |  Howard
1224  David Terrell Jr.         =  +0.65      260  |   +0.18 1496 |   +0.47 1095 |  +10.21  702 |  SMU
1225  B.B. Knight               =  +0.65       91  |   +0.14 1543 |   +0.51 1054 |   +1.64 1416 |  UTRGV
1226  Brayden Young             =  +0.64      221  |   -0.83 2465 |   +1.47  320 |   +0.20 1554 |  Northeastern
1227  Bryce Heard               =  +0.64      234  |   -0.06 1745 |   +0.71  868 |   +8.71  809 |  Wichita St.
1228  Ben Bradford              =  +0.64      298  |   -0.09 1769 |   +0.73  842 |   +1.98 1381 |  Col. of Charleston
1229  Tyler King                =  +0.64      132  |   -0.69 2339 |   +1.33  406 |   +4.59 1153 |  SIUE
1230  Ty Pence                  =  +0.64      218  |   +0.02 1664 |   +0.62  933 |   +7.55  904 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Chandler Watts            =  +0.64      152  |   +0.38 1277 |   +0.25 1341 |   -3.16 1850 |  Southern Miss.
1232  Jeremiah Johnson          =  +0.63      149  |   +0.61 1054 |   +0.02 1611 |  +12.06  566 |  Tulsa
1233  Avery Thomas II           =  +0.63      227  |   -0.29 1958 |   +0.92  684 |   +5.65 1048 |  Kennesaw St.
1234  Nehemiah Pollard          =  +0.63       94  |   +0.62 1048 |   +0.01 1622 |   +3.27 1269 |  Portland St.
1235  Ali Assran                =  +0.63      152  |   -0.32 1981 |   +0.95  655 |   -4.89 2022 |  Cal Poly
1236  Jahki Gupton              =  +0.63      172  |   +3.18   35 |   -2.55 3190 |   -7.80 2300 |  Norfolk St.
1237  Kris Parker               =  +0.62      158  |   -1.28 2797 |   +1.90  150 |   +8.57  822 |  Kennesaw St.
1238  Owen Larson               =  +0.62      348  |   +0.36 1296 |   +0.27 1327 |   +2.69 1322 |  Drake
1239  Isaac Celiscar            =  +0.62      235  |   -0.13 1809 |   +0.76  817 |  +10.68  670 |  Baylor
1240  Ndewedo Newbury           =  +0.62      223  |   -0.86 2497 |   +1.48  316 |   +5.88 1027 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Maki Johnson              =  +0.62      260  |   +2.12  194 |   -1.50 2948 |   +4.49 1162 |  ETSU
1242  Bradyn Hubbard            =  +0.62      224  |   +1.58  379 |   -0.96 2620 |   -1.25 1666 |  Little Rock
1243  TJ Power                  =  +0.62      368  |   +0.58 1077 |   +0.04 1571 |   +1.88 1396 |  Penn
1244  RJ Nance                  =  +0.61      249  |   -0.34 1997 |   +0.95  651 |   -2.27 1764 |  Portland
1245  Mike Broxton jr           =  +0.61      129  |   +1.39  458 |   -0.78 2456 |   -0.91 1637 |  UTSA
1246  Gediminas Alisas          =  +0.61      207  |   +1.48  415 |   -0.86 2523 |   +3.12 1279 |  SFA
1247  Emmanuel Stephen          =  +0.61      100  |   +0.85  825 |   -0.24 1890 |   +2.92 1297 |  CSUN
1248  Lazar Milosevic           =  +0.61      219  |   +1.83  281 |   -1.22 2787 |   -0.78 1628 |  Longwood
1249  Josiah Cunningham         =  +0.61      246  |   +0.98  716 |   -0.37 2035 |   +7.99  867 |  Columbia
1250  Antonio Dorn              =  +0.61      108  |   +0.54 1113 |   +0.07 1547 |  +12.84  511 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Brandon Garrison          =  +0.61      246  |   +1.72  324 |   -1.11 2732 |   +4.07 1208 |  Alabama
1252  Kareem Thomas             =  +0.60      110  |   -1.30 2805 |   +1.90  152 |  +15.36  374 |  Seton Hall
1253  Boogie Fland              =  +0.60      122  |   +0.29 1372 |   +0.31 1277 |   +3.91 1225 |  Florida
1254  Cedric Taylor III         =  +0.60      383  |   -0.78 2428 |   +1.38  372 |   -0.40 1596 |  Howard
1255  Noah Feddersen            =  +0.60      266  |   -0.81 2457 |   +1.41  358 |   +4.67 1144 |  Colorado
1256  Jaylen Fenner             =  +0.60      354  |   -0.11 1779 |   +0.70  876 |   +3.87 1232 |  Louisiana Tech
1257  Manie Joses               =  +0.60      115  |   -0.74 2383 |   +1.33  404 |   +5.95 1023 |  Hawaii
1258  Damarien Yates            =  +0.59      132  |   -0.36 2017 |   +0.95  652 |   -4.16 1958 |  North Ala.
1259  Christian Doerr           =  +0.59      215  |   -0.06 1738 |   +0.65  913 |   +8.01  866 |  Towson
1260  Dillon Watt               =  +0.59      279  |   +0.57 1084 |   +0.02 1607 |   -0.75 1626 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Ben Shtolzberg            =  +0.59      151  |   +0.44 1221 |   +0.15 1453 |  +15.25  379 |  Murray St.
1262  Augustus Gerhart          =  +0.59      218  |   +0.49 1164 |   +0.10 1515 |   +3.20 1273 |  Penn
1263  Xavier McKinney           =  +0.59      134  |   +1.47  418 |   -0.88 2541 |   -0.22 1586 |  Cleveland St.
1264  Damien Mayo Jr.           =  +0.59      291  |   +0.96  736 |   -0.37 2032 |   +5.73 1040 |  Southern Ill.
1265  Alton Hamilton IV         =  +0.59      301  |   -0.00 1687 |   +0.59  968 |   -7.22 2237 |  Eastern Wash.
1266  Isaiah Chappell           =  +0.59      267  |   +0.25 1418 |   +0.34 1232 |   +5.87 1028 |  UC Davis
1267  Aidan McDowell            =  +0.58      312  |   +0.04 1631 |   +0.54 1022 |   -3.48 1884 |  Sam Houston
1268  Deywilk Tavarez           =  +0.58      128  |   +1.12  627 |   -0.54 2220 |   -3.76 1921 |  Hofstra
1269  Matt Bewley               =  +0.57      124  |   -0.66 2321 |   +1.23  450 |   -7.07 2218 |  LIU
1270  Jaidyn Coon               =  +0.57      105  |   +0.08 1604 |   +0.49 1070 |  +15.54  361 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Jacob Bascom              =  +0.57      147  |   -0.92 2551 |   +1.49  309 |   -2.18 1754 |  Central Mich.
1272  Jonas Boulefaa            =  +0.57      149  |   +0.73  944 |   -0.16 1810 |  +14.63  412 |  Murray St.
1273  Ben Oosterbaan            =  +0.56      195  |   -0.16 1839 |   +0.73  845 |   +8.17  854 |  San Francisco
1274  Alonzo Clawson-Smith      =  +0.56      207  |   +0.79  883 |   -0.23 1872 |   -8.21 2339 |  Southeast Mo. St.
1275  Bo Ogden                  =  +0.56      134  |   -0.14 1820 |   +0.71  869 |  +18.86  231 |  Texas
1276  Jazz Gardner              =  +0.56      147  |   -0.49 2148 |   +1.05  581 |   +8.47  831 |  Saint Mary's (CA)
1277  Adlan Elamin              =  +0.56      123  |   +0.13 1551 |   +0.43 1131 |  +12.09  564 |  Cincinnati
1278  Josiah Sanders            =  +0.56      312  |   +0.85  831 |   -0.29 1943 |   +5.51 1071 |  Colorado
1279  Bryson Lucas              =  +0.56      305  |   +1.92  251 |   -1.36 2879 |   -1.35 1680 |  FGCU
1280  Armon Almuttar            =  +0.56       97  |   -0.11 1780 |   +0.66  905 |   -2.86 1820 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Izan Almansa              =  +0.56      218  |   -0.62 2278 |   +1.17  482 |   +4.96 1115 |  Gonzaga
1282  Obinna Ekezie Jr.         =  +0.55      168  |   +0.28 1376 |   +0.27 1324 |   +6.81  959 |  Louisville
1283  Mason Fuentes             =  +0.55      120  |   -0.05 1728 |   +0.60  949 |  -14.09 2778 |  Stetson
1284  Nolan Winter              =  +0.55      278  |   +0.00 1679 |   +0.55 1012 |   +3.01 1291 |  Wisconsin
1285  Ashton Simmons            =  +0.55      100  |   +0.70  973 |   -0.15 1804 |   +6.51  976 |  SFA
1286  Kai Simpson               =  +0.55      273  |   +0.28 1385 |   +0.27 1321 |   -6.33 2164 |  Northwestern St.
1287  Jamarion Davis-Fleming    =  +0.55      104  |   -0.96 2583 |   +1.50  304 |   +5.76 1036 |  Alabama
1288  Papa Amadou Kante         =  +0.55      189  |   +0.51 1141 |   +0.03 1587 |   -0.54 1612 |  Little Rock
1289  Dwayne Aristode           =  +0.54      172  |   +1.30  517 |   -0.76 2437 |   +5.73 1038 |  Oregon
1290  Josh Omojafo              =  +0.54      252  |   +1.14  608 |   -0.60 2283 |   +7.25  928 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Darius Adams              =  +0.54      190  |   -0.38 2042 |   +0.92  686 |  +13.06  501 |  NC State
1292  Ryan Kalambay             =  +0.54      144  |   -0.98 2602 |   +1.53  287 |   +7.73  891 |  St. Bonaventure
1293  Preston Fowler            =  +0.54      329  |   +1.62  365 |   -1.08 2707 |   +5.71 1044 |  James Madison
1294  Devon Pryor               =  +0.54      256  |   -0.51 2180 |   +1.05  579 |   -3.12 1849 |  UTRGV
1295  Isaiah Mbeng              =  +0.54      214  |   +0.18 1485 |   +0.35 1219 |   -2.00 1738 |  Elon
1296  Mason Ritter              =  +0.53      289  |   +1.02  681 |   -0.49 2167 |   +6.27  993 |  Columbia
1297  Cooper Schwieger          =  +0.53      157  |   -0.33 1991 |   +0.86  733 |  +13.83  456 |  Florida St.
1298  Jamie Kaiser, Jr.         =  +0.53      339  |   +0.74  933 |   -0.21 1863 |   +4.47 1164 |  Richmond
1299  Peyton Marshall           =  +0.53      122  |   +0.47 1182 |   +0.06 1557 |  +10.39  692 |  Charlotte
1300  Curtis Williams Jr.       =  +0.52      256  |   -0.18 1862 |   +0.70  872 |  +13.47  475 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Zion Ibekwe               =  +0.52       97  |   +0.58 1078 |   -0.05 1684 |   -1.26 1668 |  Hampton
1302  Amon Dörries              =  +0.52      266  |   +1.81  288 |   -1.29 2838 |   +4.77 1133 |  Richmond
1303  Terry McMorris            =  +0.52      204  |   -0.64 2302 |   +1.16  498 |   +4.69 1142 |  San Diego
1304  Tristen Guillouette       =  +0.52      104  |   +0.81  871 |   -0.29 1944 |   +5.26 1092 |  FGCU
1305  Nick Allen                =  +0.51      113  |   -0.08 1767 |   +0.60  954 |   +6.75  963 |  Illinois St.
1306  Dominykas Daubaris        =  +0.51      146  |   +1.21  580 |   -0.69 2371 |   +8.90  796 |  California
1307  Yoav Berman               =  +0.51      330  |   +0.50 1154 |   +0.01 1620 |   +7.22  934 |  Duquesne
1308  Nyk Lewis                 =  +0.51      301  |   +0.97  725 |   -0.46 2132 |   +9.27  761 |  VCU
1309  John Bol                  =  +0.51      271  |   +0.02 1667 |   +0.49 1076 |   +4.07 1206 |  UCF
1310  Dayton Forsythe           =  +0.51      138  |   +0.69  988 |   -0.18 1840 |   +7.49  909 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jamier Jones              =  +0.51      228  |   +0.24 1429 |   +0.27 1323 |   +9.50  746 |  Missouri
1312  Kaseem Watson             =  +0.50      298  |   +0.00 1680 |   +0.50 1067 |   +1.73 1407 |  East Carolina
1313  Spencer Ahrens            =  +0.50      343  |   +1.57  383 |   -1.07 2702 |   +8.75  807 |  Boise St.
1314  Maruan Cicic              =  +0.50      122  |   +0.99  702 |   -0.49 2172 |   -1.55 1698 |  Green Bay
1315  Stas Sivka                =  +0.50      173  |   +0.65 1025 |   -0.15 1798 |   -0.05 1573 |  William & Mary
1316  Nes Emeneke               =  +0.50      143  |   -0.28 1942 |   +0.78  794 |   +4.51 1159 |  UC Irvine
1317  Howie Keene               =  +0.50      200  |   +0.34 1317 |   +0.16 1450 |   -2.03 1742 |  Montana St.
1318  Josiah Moore              =  +0.50      275  |   -0.35 2002 |   +0.84  747 |   +2.43 1341 |  Tulane
1319  Gavin Ripp                =  +0.50      311  |   -0.29 1956 |   +0.79  787 |   +4.12 1202 |  Pacific
1320  Michael Walz              =  +0.49      211  |   +0.14 1540 |   +0.36 1213 |   +6.98  949 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Je'Shawn Stevenson        =  +0.49      369  |   +0.46 1196 |   +0.03 1592 |   +2.13 1365 |  North Texas
1322  Arturo Dean               =  +0.49      320  |   +0.60 1064 |   -0.10 1747 |   +2.92 1295 |  UCF
1323  Trey Harris III           =  +0.49      173  |   +0.17 1502 |   +0.32 1261 |   +0.46 1523 |  Tarleton St.
1324  Paulius Narvilas          =  +0.49      248  |   +0.78  890 |   -0.29 1950 |   +2.12 1366 |  VMI
1325  Liutauras Lelevicius      =  +0.49      312  |   +0.51 1145 |   -0.02 1654 |   +2.88 1301 |  Clemson
1326  Brady MacAdams            =  +0.48      100  |   -0.36 2012 |   +0.84  749 |   +2.37 1344 |  Marist
1327  James Morrow              =  +0.48      186  |   +0.00 1677 |   +0.47 1092 |   -8.21 2336 |  Jacksonville
1328  Bradley Floyd             =  +0.48      207  |   -0.89 2525 |   +1.37  381 |   -3.96 1938 |  Austin Peay
1329  Lazar Djokovic            =  +0.48      294  |   -0.10 1776 |   +0.58  975 |   +9.06  781 |  VCU
1330  Karl Poom                 =  +0.48      165  |   +0.96  738 |   -0.48 2156 |   -5.16 2049 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Trey Williams Jr          =  +0.47      131  |   +0.16 1512 |   +0.32 1265 |   +0.93 1470 |  Missouri St.
1332  BJ Ward                   =  +0.47      335  |   +0.52 1125 |   -0.05 1675 |   +1.83 1400 |  ETSU
1333  Terrance Arceneaux        =  +0.47      150  |   +0.39 1264 |   +0.08 1538 |  +16.26  329 |  George Washington
1334  Tajuan Simpkins           =  +0.47      233  |   +1.47  416 |   -1.00 2648 |   +8.30  839 |  Mississippi St.
1335  Harrison Beauchamp        =  +0.47      100  |   +0.87  814 |   -0.40 2065 |   -5.50 2076 |  Central Ark.
1336  Carter Bjerke             =  +0.47      363  |   +0.76  913 |   -0.29 1947 |   +4.94 1117 |  St. Thomas (MN)
1337  TreVaun Clark             =  +0.47      126  |   -0.05 1730 |   +0.52 1049 |   +0.00 1566 |  UT Arlington
1338  Connor Dubsky             =  +0.47      234  |   +1.72  322 |   -1.26 2818 |   -3.97 1939 |  UNC Asheville
1339  Kevon Vanderhorst         =  +0.46      412  |   -0.75 2397 |   +1.21  457 |   +0.39 1532 |  Iona
1340  Chase Martin              =  +0.46      212  |   -0.03 1711 |   +0.49 1073 |   -2.02 1741 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  JT Pettigrew              =  +0.46      248  |   +0.72  951 |   -0.26 1912 |   +4.05 1209 |  Valparaiso
1342  Parker Jones              =  +0.46      286  |   +0.97  731 |   -0.51 2190 |   -3.55 1893 |  Colgate
1343  Mookie Cook               =  +0.46      204  |   +0.57 1080 |   -0.12 1762 |   +5.43 1074 |  San Jose St.
1344  Brandon Rechsteiner       =  +0.45      363  |   +0.10 1584 |   +0.36 1212 |   -2.15 1753 |  Kansas St.
1345  Jeremiah Davis            =  +0.45      227  |   +1.64  357 |   -1.18 2769 |   -3.56 1896 |  Montana St.
1346  Maksim Brnovic            =  +0.45      156  |   +0.94  758 |   -0.49 2170 |  +11.12  635 |  Arizona
1347  Erich Harding             =  +0.45      171  |   -1.43 2880 |   +1.88  159 |   +4.05 1211 |  Marshall
1348  Baye Fall                 =  +0.45      122  |   +0.07 1611 |   +0.38 1186 |   +2.71 1317 |  Fresno St.
1349  Brendan Coyle             =  +0.45      402  |   +0.11 1572 |   +0.34 1227 |   +5.34 1085 |  Siena
1350  DeShawn Gory              =  +0.45      347  |   +0.32 1344 |   +0.13 1476 |  +13.68  464 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Federico Grani            =  +0.45      116  |   +0.06 1615 |   +0.38 1184 |   +9.91  730 |  New Mexico
1352  Jalyn Collingwood         =  +0.45       90  |   +0.16 1509 |   +0.28 1309 |   +8.95  790 |  Mississippi St.
1353  Jayden Pretty             =  +0.44      111  |   +0.13 1550 |   +0.32 1260 |   +0.77 1492 |  South Carolina St.
1354  Josh Lowe                 =  +0.44      220  |   +0.43 1230 |   +0.02 1616 |   -4.28 1973 |  Eastern Ky.
1355  Kam Burton                =  +0.44      257  |   +1.80  292 |   -1.36 2880 |   -1.03 1647 |  La Salle
1356  Rahmir Barno              =  +0.44      171  |   +1.21  578 |   -0.77 2443 |   -1.99 1737 |  UC San Diego
1357  Jhett Carter              =  +0.44      208  |   +0.73  939 |   -0.29 1953 |   -1.05 1648 |  Wofford
1358  Tyler Harris              =  +0.44      116  |   -0.77 2410 |   +1.20  465 |   +3.12 1280 |  UNLV
1359  Tyran Mason               =  +0.43      326  |   +0.11 1560 |   +0.32 1264 |   +2.74 1313 |  ETSU
1360  Jeff Nwankwo              =  +0.43      315  |   -0.24 1906 |   +0.67  900 |   -3.41 1874 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Malick Diallo             =  +0.43      135  |   -0.51 2174 |   +0.94  673 |   +2.77 1311 |  Loyola Chicago
1362  Dillon Tingler            =  +0.43      196  |   -0.60 2265 |   +1.03  593 |   -0.83 1633 |  Drexel
1363  Kaia Isaac                =  +0.43      252  |   -0.91 2539 |   +1.34  402 |   -3.81 1924 |  Portland
1364  Dace Pleasant             =  +0.43      183  |   -0.93 2556 |   +1.35  390 |   -7.38 2261 |  Omaha
1365  De'Ante Green             =  +0.42      275  |   +0.66 1015 |   -0.24 1887 |   +4.37 1175 |  Tennessee Tech
1366  Marcus Adams Jr.          =  +0.42      114  |   -1.20 2749 |   +1.62  239 |   +2.86 1304 |  Hawaii
1367  Julius Price              =  +0.42      388  |   +0.62 1046 |   -0.20 1857 |   +6.57  970 |  Stanford
1368  Ryan Hunt                 =  +0.42      126  |   +0.59 1067 |   -0.18 1829 |  +11.96  572 |  TCU
1369  Fallou Diagne             =  +0.42       96  |   +0.53 1115 |   -0.12 1768 |   -2.04 1744 |  Southern Miss.
1370  Christophe Pare           =  +0.42      119  |   -1.08 2671 |   +1.49  307 |  -11.03 2581 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Travis Perry              =  +0.41      141  |   +0.52 1131 |   -0.11 1753 |   +8.30  841 |  Dayton
1372  Mikehi Williams           =  +0.41      180  |   +0.91  789 |   -0.50 2176 |   +3.51 1257 |  Cornell
1373  Makhan Diouf              =  +0.41      161  |   -0.27 1933 |   +0.67  895 |   -2.23 1761 |  Lindenwood
1374  Armandas Bancevicius      =  +0.41      142  |   +0.20 1477 |   +0.21 1397 |   +2.27 1355 |  UT Martin
1375  Landon Clark              =  +0.40      273  |   +0.54 1108 |   -0.14 1789 |   +0.67 1498 |  Princeton
1376  Ilia Ermakov              =  +0.40      333  |   +0.54 1107 |   -0.14 1790 |   +8.46  832 |  St. Bonaventure
1377  TJ Burch                  =  +0.40      226  |   -0.03 1708 |   +0.43 1138 |   +3.10 1282 |  Utah
1378  Eoin Dillon               =  +0.40      165  |   -0.47 2126 |   +0.87  727 |   +0.51 1513 |  Belmont
1379  Noah Lewis                =  +0.40      155  |   +0.78  885 |   -0.39 2053 |  +10.51  682 |  Wright St.
1380  Evan Ashe                 =  +0.40      174  |   +0.14 1541 |   +0.26 1335 |   -1.15 1656 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Jaden Tengan              =  +0.39      321  |   +1.98  235 |   -1.59 2991 |   -5.78 2118 |  Long Beach St.
1382  Elidjah Savane            =  +0.39      244  |   -0.85 2485 |   +1.24  448 |   -0.15 1581 |  Ga. Southern
1383  Abdullah Ahmed            =  +0.39      183  |   -1.24 2772 |   +1.63  236 |   -0.08 1575 |  Massachusetts
1384  Jeremiah Jones            =  +0.39      248  |   +0.52 1135 |   -0.13 1778 |   +7.12  939 |  Lamar University
1385  CHRIS.JONES               =  +0.39      191  |   +0.00 1682 |   +0.39 1179 |   +4.58 1154 |  Georgia St.
1386  Riley Massey              =  +0.39      362  |   +1.28  534 |   -0.89 2550 |   -5.67 2101 |  North Dakota St.
1387  Dallas Gardner            =  +0.39      435  |   +0.35 1302 |   +0.03 1588 |   -0.89 1635 |  Ga. Southern
1388  Evan Boisdur              =  +0.39      236  |   +0.28 1383 |   +0.11 1505 |   -2.03 1743 |  Abilene Christian
1389  Nic Codie                 =  +0.39      142  |   -0.91 2537 |   +1.29  421 |   +8.16  856 |  SMU
1390  Alliou Fall               =  +0.38      180  |   -0.68 2336 |   +1.07  569 |   +1.34 1437 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Brock Vice                =  +0.38      259  |   +0.90  795 |   -0.52 2204 |   -2.80 1816 |  Kansas St.
1392  Kaden Magwood             =  +0.38      125  |   -0.34 1996 |   +0.72  851 |  +10.55  679 |  Murray St.
1393  Joshua Skinner            =  +0.38      205  |   -1.59 2978 |   +1.97  135 |   -8.61 2362 |  LIU
1394  Andrew Hilman             =  +0.38      276  |   +0.11 1564 |   +0.27 1328 |   +4.10 1205 |  San Francisco
1395  Dean Shepherd             =  +0.38      149  |   +0.09 1595 |   +0.29 1302 |   +0.83 1482 |  Delaware St.
1396  Sam Wright                =  +0.38      245  |   +0.56 1095 |   -0.18 1831 |   -2.74 1810 |  Colgate
1397  Matt Dann                 =  +0.38      120  |   +0.06 1621 |   +0.32 1258 |   -3.86 1928 |  Sam Houston
1398  Jaziah Harper             =  +0.37      186  |   +1.75  313 |   -1.37 2884 |   -5.20 2054 |  North Dakota St.
1399  Tre Powell                =  +0.37      117  |   +0.83  850 |   -0.46 2126 |  -12.27 2660 |  Alabama St.
1400  Chace Holley              =  +0.37      183  |   -0.44 2107 |   +0.81  768 |   +4.81 1128 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Xavier Amos               =  +0.37      131  |   -0.58 2246 |   +0.95  654 |   +6.12 1010 |  Loyola Chicago
1402  Olivier Rioux             =  +0.37      161  |   +0.33 1328 |   +0.04 1576 |   +2.96 1293 |  UC Irvine
1403  Gage Lattimore            =  +0.37      153  |   -0.28 1945 |   +0.65  914 |   +2.89 1300 |  James Madison
1404  Izaiah Pasha              =  +0.37      230  |   -0.20 1882 |   +0.57  984 |   +7.32  925 |  Duquesne
1405  A'lahn Sumler             =  +0.37      344  |   +0.15 1524 |   +0.22 1391 |   +9.52  744 |  Pittsburgh
1406  Micah Smith               =  +0.36      211  |   +0.12 1554 |   +0.24 1356 |  -10.32 2515 |  West Ga.
1407  Dusan Makitan             =  +0.36      300  |   +1.07  647 |   -0.71 2384 |   +4.00 1213 |  Ohio
1408  Tristan Burth             =  +0.36      213  |   -0.75 2398 |   +1.11  530 |   -1.95 1732 |  New Haven
1409  Jaxson Terry              =  +0.36      126  |   +0.62 1051 |   -0.26 1914 |   +3.76 1238 |  Boston U.
1410  Dallas Thomas             =  +0.36      241  |   -0.48 2135 |   +0.83  754 |   +2.07 1371 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Maximo Adams              =  +0.35      264  |   -1.16 2729 |   +1.52  298 |   +4.70 1141 |  North Carolina
1412  Jayce Nathaniel           =  +0.35      206  |   +0.18 1495 |   +0.17 1432 |   +4.98 1112 |  UIC
1413  Jaden Steppe              =  +0.35      195  |   +0.70  972 |   -0.35 2008 |   -2.89 1823 |  Montana St.
1414  Tayshawn Comer            =  +0.35      253  |   -0.74 2384 |   +1.09  548 |   +3.03 1290 |  Washington
1415  Ethan Taylor              =  +0.35      127  |   +0.42 1242 |   -0.07 1707 |  +11.34  620 |  Michigan St.
1416  Damarion Winston          =  +0.35      122  |   -1.08 2673 |   +1.43  346 |   -4.92 2031 |  A&M-Corpus Christi
1417  Isaiah Malone             =  +0.35      161  |   +0.70  971 |   -0.36 2014 |   +3.09 1283 |  UCF
1418  Tim Franks                =  +0.35      302  |   +0.31 1350 |   +0.04 1575 |   +3.94 1221 |  St. Thomas (MN)
1419  Marcus McDonald           =  +0.34      147  |   +0.05 1624 |   +0.29 1296 |   -8.46 2351 |  LSU New Orleans
1420  Elijah Gertrude           =  +0.34      218  |   -0.22 1890 |   +0.56  996 |  +13.93  447 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Ethan Lin                 =  +0.34      197  |   +1.03  673 |   -0.69 2364 |   +2.26 1357 |  Penn
1422  Lenny Anigbata            =  +0.34      257  |   +0.32 1335 |   +0.02 1617 |   +3.56 1250 |  Chattanooga
1423  Jabri Fitzpatrick         =  +0.34      253  |   +0.24 1430 |   +0.10 1507 |   +3.00 1292 |  Eastern Mich.
1424  Zach Kinziger             =  +0.34      134  |   +0.66 1019 |   -0.32 1972 |   +3.90 1230 |  Wisconsin
1425  DANIEL.JAMES              =  +0.33      162  |   -0.84 2484 |   +1.18  480 |   -1.96 1734 |  Central Conn. St.
1426  CJ Geathers               =  +0.33      168  |   +2.43  116 |   -2.10 3136 |   +6.72  965 |  Arkansas St.
1427  Tristan Hankins           =  +0.33      325  |   +0.75  920 |   -0.42 2080 |   -2.28 1765 |  UT Arlington
1428  Rashawn Tibby             =  +0.33       92  |   -0.12 1795 |   +0.45 1121 |   -1.74 1720 |  Central Conn. St.
1429  Ashton Reynolds           =  +0.32      174  |   -0.28 1943 |   +0.60  950 |   -7.11 2221 |  Central Conn. St.
1430  Isaac Davis               =  +0.32      236  |   +0.30 1355 |   +0.02 1608 |   -0.16 1582 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Caleb Steger              =  +0.32      102  |   +0.70  980 |   -0.38 2039 |  +10.28  699 |  Texas St.
1432  Izzy Miles                =  +0.32      124  |   +0.22 1454 |   +0.10 1518 |   -5.79 2119 |  Northwestern St.
1433  Kany Musungay Tchanda     =  +0.31      126  |   +0.58 1076 |   -0.26 1917 |   -3.04 1837 |  Longwood
1434  Jaheem Webber             =  +0.31      205  |   +0.35 1300 |   -0.04 1669 |   +5.65 1049 |  Southern Ill.
1435  Josiah Shackelford        =  +0.31      282  |   +1.37  469 |   -1.06 2695 |   +2.86 1307 |  Bowling Green
1436  Troy Plumtree             =  +0.31      163  |   +2.08  205 |   -1.77 3047 |   -5.45 2072 |  Cal Poly
1437  Tiefing Diawara           =  +0.31      128  |   +1.65  353 |   -1.34 2870 |   +6.53  972 |  South Fla.
1438  Sam Walters               =  +0.30      206  |   +0.33 1332 |   -0.03 1660 |   -3.32 1868 |  Troy
1439  Tylis Jordan              =  +0.30      365  |   +1.61  370 |   -1.31 2847 |   +4.99 1110 |  Georgia Tech
1440  Frederik Erichsen         =  +0.30      247  |   -0.49 2152 |   +0.79  786 |   -3.72 1917 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Kareem Stagg              =  +0.30      243  |   +1.95  241 |   -1.66 3009 |   +7.25  930 |  Georgia
1442  Kaleb Popotte             =  +0.29       94  |   -0.74 2387 |   +1.04  589 |   -9.05 2399 |  Chicago St.
1443  Jamal Sumlin              =  +0.29      250  |   +0.60 1065 |   -0.31 1964 |   +0.55 1508 |  Kent St.
1444  Yaroslav Nikonov          =  +0.29      316  |   +0.58 1074 |   -0.29 1949 |   -1.94 1731 |  Portland St.
1445  Carlos Medlock Jr.        =  +0.29      136  |   +0.65 1029 |   -0.36 2018 |  +10.92  651 |  Michigan St.
1446  Isaiah Brown              =  +0.29      129  |   +0.03 1652 |   +0.26 1334 |   -0.00 1568 |  Howard
1447  Tony Williams             =  +0.28      294  |   +0.15 1531 |   +0.14 1471 |   +2.05 1374 |  Fairfield
1448  Owen Bronston, Jr.        =  +0.28      135  |   +0.08 1605 |   +0.21 1402 |   -3.27 1861 |  Cleveland St.
1449  Bryce Ruglass Dortch      =  +0.28      136  |   -0.14 1815 |   +0.42 1142 |   +9.23  769 |  Notre Dame
1450  Bryson Wilson             =  +0.28      128  |   -0.22 1894 |   +0.50 1064 |   -4.08 1947 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Marvin Christie III       =  +0.27      100  |   -0.25 1916 |   +0.52 1046 |   -0.91 1636 |  Jacksonville St.
1452  Troy Henderson            =  +0.27      126  |   +0.52 1137 |   -0.25 1896 |   +8.26  845 |  Tennessee
1453  LaDricus Pittman          =  +0.27      302  |   +0.48 1175 |   -0.21 1866 |   -2.64 1804 |  Drexel
1454  Aaron Ekwere              =  +0.27      288  |   -0.45 2114 |   +0.72  855 |   -3.72 1915 |  The Citadel
1455  Chike Ndefo               =  +0.27      117  |   -2.09 3120 |   +2.36   63 |   +7.11  941 |  Towson
1456  Dallas Hobbs              =  +0.26      207  |   +0.02 1660 |   +0.24 1352 |   +0.55 1507 |  Rice
1457  Baboucarr Njie            =  +0.26      166  |   +0.27 1391 |   -0.01 1642 |   +1.11 1456 |  Temple
1458  Eren Banks                =  +0.26      179  |   +0.13 1548 |   +0.13 1477 |   +0.00 1567 |  App State
1459  Julian Bowie              =  +0.26      203  |   +0.97  728 |   -0.71 2385 |   +6.53  973 |  Boise St.
1460  Anton Strelnikov          =  +0.26      172  |   -0.02 1705 |   +0.28 1314 |   +1.39 1433 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Danny Delgardo III        =  +0.26      254  |   -0.01 1695 |   +0.27 1325 |   +2.66 1325 |  N.C. A&T
1462  Tristan Thompson          =  +0.26      292  |   -0.87 2512 |   +1.13  515 |   -3.43 1877 |  Coastal Carolina
1463  Saliou Niang              =  +0.26      265  |   +0.49 1167 |   -0.23 1873 |  +14.04  439 |  LSU
1464  Kaden Tate                =  +0.26      173  |   -1.59 2981 |   +1.85  169 |   -6.21 2150 |  North Dakota St.
1465  Jarne Elouna Eyenga       =  +0.26      136  |   +1.25  551 |   -1.00 2642 |   +0.48 1520 |  Rice
1466  Timoty van der Knaap      =  +0.25      175  |   -1.16 2722 |   +1.41  357 |   -2.37 1778 |  Bradley
1467  Christian Williams        =  +0.25      282  |   +0.50 1155 |   -0.24 1893 |   -0.01 1571 |  Cal St. Fullerton
1468  Dontae Russo-Nance        =  +0.25      169  |   -0.67 2324 |   +0.92  690 |   +7.10  942 |  Pepperdine
1469  Eric Parnell              =  +0.25      123  |   +0.68 1003 |   -0.43 2097 |   +3.38 1262 |  Georgia St.
1470  Trap Johnson              =  +0.25      266  |   -0.39 2047 |   +0.63  925 |   +1.32 1438 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Sebastian Mack            =  +0.24      301  |   +0.42 1245 |   -0.17 1826 |   -0.29 1589 |  UNLV
1472  Makhi Leach               =  +0.24      297  |   +1.52  403 |   -1.27 2828 |   +2.71 1318 |  Bowling Green
1473  CJ Beaumont               =  +0.24       97  |   -0.09 1773 |   +0.33 1237 |   +6.19 1005 |  Kennesaw St.
1474  Martin Giant              =  +0.24      131  |   +0.66 1012 |   -0.43 2095 |   -5.82 2126 |  UNC Greensboro
1475  Tylon Chatman             =  +0.24      224  |   -0.81 2449 |   +1.04  583 |   -3.35 1870 |  UNC Asheville
1476  RJ.YOUNG                  =  +0.24      108  |   -0.56 2231 |   +0.80  774 |   -2.97 1828 |  Central Ark.
1477  Josiah Parker             =  +0.23      235  |   +0.82  856 |   -0.58 2272 |   +8.45  834 |  Georgetown
1478  Bryce Quinet              =  +0.23      366  |   +0.73  938 |   -0.50 2179 |   +0.48 1519 |  Evansville
1479  Mujahiid Burton           =  +0.23       91  |   +0.72  953 |   -0.49 2169 |   +0.91 1472 |  N.C. A&T
1480  Caleb Hollenbeck          =  +0.23      199  |   +0.95  743 |   -0.72 2400 |   +3.84 1234 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Braelon Green             =  +0.23      280  |   -0.69 2338 |   +0.92  694 |   +2.86 1306 |  Eastern Mich.
1482  Elias Obenyah             =  +0.23      141  |   +0.20 1474 |   +0.03 1595 |   +4.85 1122 |  Stanford
1483  Seydina N'Diaye           =  +0.23      209  |   -0.80 2443 |   +1.02  596 |   +1.11 1458 |  FIU
1484  Connor Teasley            =  +0.22      108  |   -0.09 1770 |   +0.31 1272 |  -12.53 2680 |  Bethune-Cookman
1485  Oliver Kanden             =  +0.22      128  |   +1.04  669 |   -0.81 2483 |   +1.60 1420 |  Pepperdine
1486  Felipe Quinones           =  +0.21      323  |   +1.31  512 |   -1.10 2723 |   +1.39 1432 |  Fla. Atlantic
1487  Dennis Parker, Jr.        =  +0.21      124  |   +0.83  845 |   -0.62 2299 |   +7.86  882 |  Kansas
1488  Matt Mayock               =  +0.21      308  |   +0.99  703 |   -0.78 2454 |   -0.14 1580 |  American
1489  Ethan Potter              =  +0.21      282  |   +0.21 1463 |   -0.00 1633 |   -6.26 2154 |  Utah Tech
1490  Issac Williamson          =  +0.21      204  |   -1.15 2719 |   +1.36  387 |   -1.18 1660 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Jacob Meyer               =  +0.21      424  |   +0.04 1641 |   +0.17 1434 |   +2.14 1364 |  Georgia St.
1492  Zach Howell               =  +0.21      278  |   +0.77  902 |   -0.56 2239 |   +2.44 1340 |  Bowling Green
1493  Eian Elmer                =  +0.21      215  |   -0.33 1988 |   +0.53 1030 |   +3.71 1241 |  Wisconsin
1494  Cameron Holmes            =  +0.21      181  |   +0.90  799 |   -0.69 2369 |  +10.16  708 |  Arizona
1495  Jason Fontenet II         =  +0.20      266  |   +0.06 1620 |   +0.14 1464 |   +9.48  747 |  Rhode Island
1496  Ozgur Cengiz              =  +0.20      167  |   +0.95  750 |   -0.75 2423 |   +1.28 1442 |  Stony Brook
1497  Elijah Parker             =  +0.20      167  |   +0.10 1581 |   +0.10 1514 |   -3.81 1925 |  Central Conn. St.
1498  Edward Onyia              =  +0.19      169  |   -0.28 1944 |   +0.47 1091 |   -1.17 1659 |  Marist
1499  Jack Graham               =  +0.19      274  |   -0.44 2101 |   +0.63  929 |   -1.61 1705 |  Marist
1500  Justin McBride            =  +0.19      108  |   +0.46 1202 |   -0.27 1924 |   +6.11 1012 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Seven Spurlock            =  +0.19      150  |   +0.56 1093 |   -0.36 2026 |   +2.77 1312 |  Oregon
1502  Akbar Waheed III          =  +0.19       98  |   -0.62 2285 |   +0.81  767 |   +6.97  950 |  St. Bonaventure
1503  Devyn Martin              =  +0.18       93  |   -0.35 2006 |   +0.53 1034 |   -1.37 1685 |  Lipscomb
1504  Christian Jones           =  +0.18      218  |   +0.26 1405 |   -0.08 1716 |  +12.67  524 |  Murray St.
1505  Hamad Mousa               =  +0.18      287  |   +0.91  790 |   -0.73 2402 |   -8.02 2316 |  Cal Poly
1506  Will Occomy               =  +0.18       99  |   -1.36 2843 |   +1.53  285 |   -3.44 1878 |  Robert Morris
1507  Preston Turner            =  +0.17      139  |   -1.17 2730 |   +1.34  400 |   -1.49 1694 |  UTSA
1508  Dragos Lungu              =  +0.17      325  |   +0.42 1238 |   -0.25 1900 |   +1.36 1436 |  Fresno St.
1509  Tucker Anderson           =  +0.17      163  |   -0.08 1763 |   +0.25 1343 |   -4.02 1941 |  Central Ark.
1510  Jameel Morris             =  +0.17      196  |   -0.12 1796 |   +0.29 1305 |  -12.07 2644 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Cal Liston                =  +0.17      106  |   +0.23 1439 |   -0.06 1698 |   +1.67 1413 |  VMI
1512  Christian Alston          =  +0.17      168  |   +0.93  773 |   -0.77 2441 |   -1.28 1671 |  Tennessee St.
1513  Victor Valdes             =  +0.16      279  |   +0.53 1122 |   -0.36 2019 |   +1.95 1387 |  Georgia Tech
1514  Josh Reed                 =  +0.16      305  |   +0.13 1546 |   +0.03 1591 |   +4.01 1212 |  Penn St.
1515  Louis OKeefe              =  +0.16      145  |   -0.77 2418 |   +0.94  672 |   +0.80 1484 |  Princeton
1516  Dominykas Pleta           =  +0.16      191  |   -0.46 2120 |   +0.62  936 |  +12.34  545 |  Iowa St.
1517  Cameron Grant             =  +0.16      304  |   +1.12  623 |   -0.96 2618 |   -6.62 2184 |  UNC Greensboro
1518  Matija Samar              =  +0.16      187  |   +1.19  591 |   -1.03 2668 |   +2.88 1302 |  Kansas City
1519  Ne'quan Brown             =  +0.16      207  |   +0.71  963 |   -0.55 2232 |   -2.14 1752 |  Green Bay
1520  Jackson Hicke             =  +0.15      369  |   -0.14 1814 |   +0.29 1298 |   +0.01 1565 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Ty-Laur Johnson           =  +0.15      238  |   -0.77 2414 |   +0.92  688 |   -2.36 1776 |  Tennessee St.
1522  Aidan Rice                =  +0.15      211  |   -0.07 1750 |   +0.21 1392 |   -3.07 1840 |  UC Riverside
1523  Dylan Benner              =  +0.14      180  |   +0.26 1400 |   -0.12 1770 |   -2.29 1766 |  Army West Point
1524  Del Jones                 =  +0.14      103  |   -0.91 2542 |   +1.05  578 |   +8.10  860 |  Seton Hall
1525  David Torresani           =  +0.14      107  |   -1.42 2874 |   +1.56  267 |   +9.41  749 |  San Diego St.
1526  Isaiah Watts              =  +0.14      259  |   -0.09 1768 |   +0.23 1374 |   -3.65 1907 |  UTSA
1527  Jaylon Johnson            =  +0.14       91  |   -0.55 2215 |   +0.69  884 |   -7.17 2231 |  UNC Asheville
1528  Dayton Williams           =  +0.14       93  |   +0.47 1187 |   -0.33 1982 |   +5.36 1083 |  Loyola Chicago
1529  Ty'Reek Coleman           =  +0.14      159  |   +0.39 1267 |   -0.25 1903 |  +11.73  590 |  Iowa
1530  Madison Durr              =  +0.14      294  |   -0.36 2014 |   +0.49 1069 |   -9.66 2449 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Lazerek Houston           =  +0.13      331  |   +1.29  523 |   -1.16 2756 |   -2.29 1767 |  Washington St.
1532  Samson Reilly             =  +0.13      262  |   +1.91  252 |   -1.78 3050 |   -3.10 1847 |  Sacred Heart
1533  Aiden Disu                =  +0.13      275  |   -0.66 2318 |   +0.79  780 |   +1.74 1405 |  Iona
1534  Peteris Pinnis            =  +0.13      134  |   +0.18 1484 |   -0.05 1677 |  +11.51  607 |  Oregon St.
1535  Tanner Hayhurst           =  +0.13      251  |   -0.92 2549 |   +1.05  580 |   +4.14 1198 |  Western Mich.
1536  Jasiah Jervis             =  +0.13      270  |   -0.57 2234 |   +0.70  878 |  +10.22  701 |  Michigan St.
1537  Sean Jones                =  +0.13      408  |   +0.29 1368 |   -0.16 1815 |   -1.56 1700 |  Toledo
1538  Charlie Dimmock           =  +0.13       98  |   -0.31 1976 |   +0.44 1126 |   -5.72 2109 |  Denver
1539  Levi Ball                 =  +0.13      199  |   -0.55 2216 |   +0.68  894 |   +5.42 1076 |  Kennesaw St.
1540  Clayton Parker            =  +0.13      305  |   +1.45  434 |   -1.32 2851 |   -7.28 2245 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Elijah Brooks             =  +0.13      195  |   -0.45 2117 |   +0.58  973 |   -1.99 1736 |  FGCU
1542  Victor Okojie             =  +0.13      374  |   +0.13 1552 |   +0.00 1631 |   -0.45 1600 |  UMass Lowell
1543  Anthony Smith lll         =  +0.13      334  |   +2.62   82 |   -2.49 3187 |   -7.24 2239 |  Winthrop
1544  Cameron Elwer             =  +0.13      224  |   +0.96  739 |   -0.83 2494 |   +6.28  992 |  Furman
1545  Darius Ratliff            =  +0.13      229  |   -0.04 1722 |   +0.17 1439 |  +12.93  507 |  Southern California
1546  Wei Lin                   =  +0.12      167  |   +0.02 1669 |   +0.11 1504 |   +5.27 1091 |  Oregon
1547  Douglas Langford          =  +0.12      221  |   +0.18 1487 |   -0.06 1692 |   +5.72 1042 |  Columbia
1548  Daniel Ogunyemi           =  +0.12      267  |   +0.40 1255 |   -0.28 1933 |   -5.16 2050 |  Yale
1549  Marvin McGhee IV          =  +0.12      163  |   +0.99  710 |   -0.87 2528 |   +9.21  770 |  UC Santa Barbara
1550  Jeremy Elyzee             =  +0.12      310  |   +1.28  529 |   -1.16 2760 |   +0.55 1509 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Blake Forrest             =  +0.12      224  |   -0.29 1952 |   +0.41 1155 |   -4.36 1978 |  Colgate
1552  Nate Malosa               =  +0.11      250  |   -1.20 2751 |   +1.32  412 |  -11.44 2606 |  Milwaukee
1553  Reese Miller              =  +0.11      246  |   -0.55 2221 |   +0.66  901 |   +5.52 1067 |  UTEP
1554  Will McClendon            =  +0.11      245  |   +0.88  808 |   -0.77 2447 |   +3.98 1216 |  Pepperdine
1555  Vasileious Pourlidas      =  +0.10      173  |   +1.22  569 |   -1.12 2737 |   +2.22 1358 |  N.C. A&T
1556  Deke Cooper Jr            =  +0.10      171  |   +0.57 1087 |   -0.46 2133 |   +1.38 1434 |  Army West Point
1557  Justin Bolis              =  +0.10      268  |   +0.07 1608 |   +0.03 1598 |   -7.73 2291 |  Omaha
1558  Khani Rooths              =  +0.10      238  |   -1.02 2633 |   +1.12  519 |   +5.73 1039 |  Oklahoma
1559  Kareem Watson             =  +0.10      206  |   -0.59 2260 |   +0.69  883 |  -15.21 2830 |  Wagner
1560  Anthony Isaac Jr.         =  +0.09      237  |   -0.07 1752 |   +0.16 1445 |   -4.22 1969 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Blake Nettles             =  +0.09      124  |   +0.14 1536 |   -0.05 1672 |  -12.88 2702 |  Jackson St.
1562  Stefanos Spartalis        =  +0.09      371  |   -0.71 2351 |   +0.80  776 |   -9.07 2401 |  Monmouth
1563  Abijah Franklin           =  +0.08      246  |   +0.77  908 |   -0.68 2357 |   +5.49 1073 |  Furman
1564  Alex Atkinson             =  +0.08      146  |   -1.36 2841 |   +1.44  337 |   +5.29 1088 |  Towson
1565  Brennan Miller            =  +0.08      219  |   +0.50 1152 |   -0.42 2088 |   -4.20 1967 |  SIUE
1566  Amir Taylor               =  +0.08      218  |   -0.20 1874 |   +0.28 1317 |   +3.29 1268 |  Kennesaw St.
1567  Ognjen Stankovic          =  +0.08      263  |   -0.46 2122 |   +0.54 1021 |   -4.41 1982 |  Manhattan
1568  Jayden Ndjigue            =  +0.08      110  |   -0.50 2163 |   +0.58  976 |   -4.40 1981 |  Massachusetts
1569  Andy Sigiscar             =  +0.08      188  |   -0.48 2140 |   +0.56  998 |   +0.85 1479 |  LMU (CA)
1570  Vice Zanki                =  +0.08      105  |   +0.15 1521 |   -0.07 1715 |   -2.72 1808 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Jayden Harrington         =  +0.07      131  |   -1.03 2636 |   +1.11  535 |   -4.31 1977 |  Colgate
1572  Isaiah Howard             =  +0.07      317  |   -0.16 1838 |   +0.23 1363 |   -2.80 1815 |  Grambling
1573  Ali Diouf                 =  +0.07      103  |   +1.00  701 |   -0.92 2581 |   -3.81 1926 |  Quinnipiac
1574  Zack Davidson             =  +0.07      196  |   +0.03 1648 |   +0.04 1573 |   +3.52 1253 |  Hawaii
1575  Luke Skaljac              =  +0.07      247  |   +0.91  788 |   -0.84 2499 |   +1.94 1389 |  Miami (OH)
1576  Tom House                 =  +0.06      294  |   +1.24  557 |   -1.18 2767 |   +5.53 1066 |  Furman
1577  Jaren Curtis              =  +0.06      107  |   +0.40 1256 |   -0.34 1997 |  -14.53 2797 |  Wagner
1578  Cauã Pacheco              =  +0.06      250  |   -0.46 2119 |   +0.52 1052 |   -3.00 1834 |  Troy
1579  Deng Garang               =  +0.06      105  |   +0.83  848 |   -0.77 2448 |   +3.51 1256 |  Illinois St.
1580  William Whorton           =  +0.06      121  |   +0.47 1183 |   -0.42 2081 |   +0.68 1497 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Mikah Ballew              =  +0.05      271  |   +0.35 1309 |   -0.29 1951 |   -1.54 1697 |  CSUN
1582  Dominic Pangonis          =  +0.05      129  |   +0.39 1268 |   -0.34 1992 |  +10.18  705 |  Wright St.
1583  Ashley Sims, II           =  +0.05      282  |   -0.32 1985 |   +0.37 1196 |  -10.80 2559 |  Southeastern La.
1584  Josh Hayes                =  +0.05      174  |   -1.01 2625 |   +1.06  574 |   -0.50 1607 |  Tarleton St.
1585  Adrame Diongue            =  +0.05      143  |   -1.05 2645 |   +1.09  543 |   -5.36 2067 |  New Mexico St.
1586  Jaiun Simon               =  +0.05      113  |   -0.51 2175 |   +0.56 1001 |   +7.11  940 |  Dayton
1587  Ethan Croley              =  +0.04      266  |   +1.06  655 |   -1.01 2658 |   -3.60 1903 |  Jacksonville St.
1588  Courtland Muldrew         =  +0.04      114  |   -0.28 1938 |   +0.32 1256 |  +10.10  713 |  Georgia Tech
1589  Daemar Kelly              =  +0.04       99  |   -0.23 1904 |   +0.28 1315 |   -8.52 2355 |  Mercyhurst
1590  Ernest Shelton            =  +0.04      250  |   +0.72  949 |   -0.68 2359 |  +10.95  647 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Jaeden Roberts            =  +0.04      212  |   +0.22 1452 |   -0.18 1837 |   -7.63 2282 |  Western Caro.
1592  Brock Felder              =  +0.04      110  |   +1.32  505 |   -1.28 2832 |   -8.31 2341 |  Weber St.
1593  Jack Medalie              =  +0.04      118  |   -0.58 2243 |   +0.62  938 |   -7.41 2263 |  Stonehill
1594  Diego Garavaglia          =  +0.04      101  |   +0.91  783 |   -0.88 2536 |   +9.96  725 |  Rutgers
1595  Tyrin Jones               =  +0.04      357  |   +0.89  804 |   -0.85 2510 |   -1.22 1663 |  UNLV
1596  Dalton Scantlebury        =  +0.04      130  |   +0.10 1586 |   -0.06 1697 |   +0.90 1474 |  Penn
1597  Sasa Ciani                =  +0.03      133  |   -0.30 1965 |   +0.33 1239 |   -7.79 2299 |  Sacramento St.
1598  Charles Johnston          =  +0.03      268  |   +0.93  772 |   -0.90 2562 |   +4.84 1123 |  Furman
1599  Victory Onuetu            =  +0.03      107  |   -1.28 2795 |   +1.31  416 |   +3.12 1281 |  Wisconsin
1600  Gioacchino Panzini        =  +0.03      119  |   -0.44 2111 |   +0.47 1090 |   +3.04 1289 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Tahlan Pettway            =  +0.03      344  |   +1.18  596 |   -1.15 2749 |   +5.08 1101 |  UNCW
1602  Ryan Zan                  =  +0.03      344  |   -0.42 2089 |   +0.45 1112 |   -2.11 1750 |  New Hampshire
1603  Mantas Kocanas            =  +0.03      103  |   +0.14 1534 |   -0.11 1756 |   +5.03 1106 |  California
1604  Cameron Jackson           =  +0.03      179  |   +0.78  891 |   -0.75 2426 |   -3.81 1923 |  Radford
1605  Ousmane Ndour             =  +0.02      198  |   -0.37 2023 |   +0.39 1178 |   +0.82 1483 |  North Texas
1606  Austin Williford          =  +0.02      225  |   -0.94 2562 |   +0.96  649 |   +7.46  912 |  Saint Joseph's
1607  Brycen Blaine             =  +0.02      354  |   -0.98 2597 |   +1.00  615 |   +0.34 1542 |  East Carolina
1608  Aaron Clark               =  +0.02      290  |   +0.57 1089 |   -0.55 2229 |   -2.95 1825 |  Little Rock
1609  Gavin Headings            =  +0.02      115  |   +0.27 1399 |   -0.25 1898 |   -4.82 2014 |  Cleveland St.
1610  Quentin Heady             =  +0.02      132  |   +1.35  486 |   -1.33 2865 |   -9.88 2476 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Chance Trujillo           =  +0.01      280  |   -1.06 2655 |   +1.07  566 |   +2.71 1319 |  Hawaii
1612  Lionel Larvadain          =  +0.01      133  |   -0.81 2459 |   +0.83  759 |  -17.81 2940 |  Southern U.
1613  Drew Fuquay               =  +0.01      166  |   -0.96 2584 |   +0.96  643 |   -4.91 2028 |  Coastal Carolina
1614  Arterio Morris            =  +0.00      177  |   -0.50 2171 |   +0.51 1059 |   -2.26 1762 |  Tennessee St.
1615  Alon Michaeli             =  +0.00      145  |   -0.51 2183 |   +0.52 1047 |   +5.71 1045 |  Saint Louis
1616  Wyatt DeGraaf             =  +0.00      106  |   +0.12 1559 |   -0.12 1769 |   -0.44 1599 |  Brown
1617  Keshawn Fisher            =  -0.00      388  |   +2.00  228 |   -2.00 3118 |   -8.75 2374 |  Winthrop
1618  Elhadji Diallo            =  -0.00      137  |   -1.46 2897 |   +1.46  326 |   -1.08 1651 |  UMass Lowell
1619  Nate Guerengomba          =  -0.00      147  |   +0.74  921 |   -0.75 2421 |   -6.50 2177 |  Quinnipiac
1620  Zsombor Maronka           =  -0.00      119  |   +0.98  714 |   -0.98 2634 |  +11.01  643 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Dimitri Clerc             =  -0.00       96  |   -0.25 1917 |   +0.24 1347 |   +0.39 1531 |  Massachusetts
1622  Jasraj Gill               =  -0.01      281  |   +0.25 1416 |   -0.26 1908 |   -2.34 1772 |  Lafayette
1623  Trey Miller               =  -0.01      197  |   -0.87 2513 |   +0.86  729 |  -14.64 2804 |  Alabama St.
1624  Jaylen Hunter-Coleman     =  -0.01      106  |   -0.04 1718 |   +0.03 1599 |   +2.29 1354 |  San Francisco
1625  Gavin Doty                =  -0.01      189  |   +0.30 1356 |   -0.31 1968 |  +12.22  552 |  Syracuse
1626  Frank Oguche              =  -0.01      198  |   +0.69  992 |   -0.70 2378 |   +4.35 1178 |  Charlotte
1627  Linus Holmstrom           =  -0.01      280  |   +0.17 1504 |   -0.18 1838 |   -4.96 2033 |  Youngstown St.
1628  Christian King            =  -0.01      197  |   +0.65 1027 |   -0.66 2338 |   -4.24 1970 |  Montana St.
1629  Rickey Ballard            =  -0.02      338  |   +0.18 1488 |   -0.20 1850 |   -3.82 1927 |  Queens (NC)
1630  Oliver Kullamäe           =  -0.02      183  |   +0.24 1425 |   -0.26 1911 |   +4.10 1204 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  BJ Omot                   =  -0.02      176  |   -0.24 1905 |   +0.22 1381 |   -3.44 1879 |  CSUN
1632  Jacob McFarland           =  -0.02      105  |   +0.15 1523 |   -0.17 1817 |   +1.96 1383 |  Pacific
1633  Chudi Dioramma            =  -0.02      160  |   +0.10 1578 |   -0.12 1767 |   +2.48 1335 |  CSU Bakersfield
1634  Bailey Nunn               =  -0.02      216  |   -0.13 1800 |   +0.11 1503 |   +0.26 1550 |  Cal St. Fullerton
1635  Mari Jordan               =  -0.02      212  |   -0.32 1978 |   +0.30 1293 |  -12.09 2645 |  Bethune-Cookman
1636  Bradey Henige             =  -0.02      269  |   +0.95  749 |   -0.97 2624 |   +0.38 1535 |  Fresno St.
1637  DJ Sandi                  =  -0.02      134  |   -0.76 2402 |   +0.73  840 |   -1.49 1693 |  American
1638  Bowyn Beatty              =  -0.02      119  |   +0.42 1248 |   -0.44 2111 |   -3.74 1918 |  La Salle
1639  Jackson Holcombe          =  -0.02      313  |   -0.53 2206 |   +0.51 1055 |   +2.07 1373 |  Utah
1640  Justus McNair             =  -0.02      213  |   +0.03 1651 |   -0.05 1679 |   +2.14 1362 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Lucas Toukam              =  -0.03      277  |   +0.24 1435 |   -0.26 1913 |   -8.90 2392 |  Northern Ariz.
1642  Ja'Corey Lipkins          =  -0.03      246  |   -0.22 1888 |   +0.18 1424 |   -5.60 2093 |  UNC Asheville
1643  Uriah Tenette             =  -0.03      305  |   +0.26 1402 |   -0.29 1948 |   +6.04 1016 |  New Mexico
1644  Takai Simpkins            =  -0.03      304  |   +1.54  393 |   -1.57 2984 |   -8.11 2326 |  Lipscomb
1645  Jeremy Lorenz             =  -0.03      358  |   +0.85  826 |   -0.89 2546 |   +3.48 1258 |  St. Thomas (MN)
1646  Shaun Wysocki             =  -0.04      387  |   +0.55 1103 |   -0.59 2273 |   -4.85 2019 |  Denver
1647  Josh Jones                =  -0.04      196  |   -0.67 2326 |   +0.63  923 |   -0.80 1629 |  North Dakota
1648  Ryan Agarwal              =  -0.04      235  |   -0.39 2044 |   +0.35 1222 |   +2.05 1375 |  Loyola Chicago
1649  Max Majerle               =  -0.04      144  |   +1.26  546 |   -1.30 2841 |   -9.78 2467 |  Northern Ariz.
1650  Boden Williams            =  -0.04      312  |   +0.12 1557 |   -0.16 1812 |   -5.63 2097 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  LJ Hackman                =  -0.04      236  |   +1.03  672 |   -1.07 2701 |   +0.46 1522 |  Western Ky.
1652  Jayden Dawson             =  -0.04      234  |   -0.26 1928 |   +0.22 1384 |   +3.07 1287 |  Loyola Chicago
1653  Cooper Noard              =  -0.05      298  |   +0.91  786 |   -0.96 2610 |   -2.34 1773 |  Samford
1654  Darius Washington III     =  -0.05      274  |   -0.23 1902 |   +0.19 1421 |   -4.09 1949 |  Coastal Carolina
1655  Javion Guy-King           =  -0.05      179  |   -0.68 2335 |   +0.63  926 |   -2.01 1739 |  Ball St.
1656  Pharrel Payne             =  -0.05      331  |   +0.38 1275 |   -0.43 2103 |   +3.95 1219 |  Maryland
1657  Quentin Duncan            =  -0.05      169  |   -0.44 2109 |   +0.39 1169 |   -8.53 2356 |  NJIT
1658  Jackson Cooper            =  -0.05      289  |   -0.44 2110 |   +0.39 1170 |   -3.18 1853 |  Indiana St.
1659  Momo Nkugwa               =  -0.05      276  |   +0.85  822 |   -0.91 2569 |   -4.88 2021 |  Vermont
1660  Assane Diop               =  -0.05      320  |   +1.04  664 |   -1.10 2719 |   +1.95 1385 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Elijah Hulsewe            =  -0.05       90  |   +0.38 1282 |   -0.43 2101 |   +4.51 1161 |  UCF
1662  Chuck Love III            =  -0.06      184  |   -0.03 1714 |   -0.02 1655 |   -6.48 2176 |  Austin Peay
1663  Tyler Behrend             =  -0.06      163  |   +0.17 1503 |   -0.23 1874 |   +6.51  977 |  Grand Canyon
1664  Michael Madueme           =  -0.06      174  |   -1.51 2934 |   +1.45  329 |   +4.18 1195 |  Columbia
1665  Caleb Jones               =  -0.06      381  |   +1.79  296 |   -1.85 3078 |   -5.59 2087 |  Queens (NC)
1666  Demetrius Lilley          =  -0.06      258  |   +0.03 1646 |   -0.09 1734 |   -1.18 1661 |  Binghamton
1667  Jack Payne                =  -0.06      313  |   -0.17 1846 |   +0.11 1502 |   -6.31 2163 |  Long Beach St.
1668  Jake Holmes               =  -0.06      178  |   +0.55 1098 |   -0.62 2295 |   -6.03 2141 |  UC San Diego
1669  Taye Moore                =  -0.06      205  |   -0.72 2366 |   +0.66  909 |   -7.62 2279 |  Western Ill.
1670  Tyler Nelson              =  -0.07      267  |   +1.31  514 |   -1.38 2886 |   +5.32 1086 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Filip Borovicanin         =  -0.07      316  |   -0.05 1733 |   -0.01 1649 |   +8.56  824 |  Xavier
1672  James Brown               =  -0.07      304  |   -0.11 1790 |   +0.05 1570 |   -1.31 1676 |  Howard
1673  Liam McChesney            =  -0.07      185  |   +0.34 1322 |   -0.41 2072 |   -4.97 2034 |  Manhattan
1674  Timotej Malovec           =  -0.07      207  |   +0.81  861 |   -0.88 2544 |   -4.84 2017 |  Kansas St.
1675  Fynn Schott               =  -0.07      113  |   +0.99  704 |   -1.06 2694 |   +0.45 1524 |  Utah
1676  Krisnan-Cole Ioane        =  -0.07      187  |   -0.30 1964 |   +0.23 1375 |  -15.62 2850 |  UIW
1677  Eli Sancomb               =  -0.08      259  |   +0.65 1022 |   -0.73 2403 |   +0.38 1534 |  Liberty
1678  Camden Heide              =  -0.08      271  |   +0.39 1263 |   -0.47 2145 |   +6.25  997 |  South Carolina
1679  Isaiah Abraham            =  -0.08      262  |   +0.10 1579 |   -0.18 1830 |   -1.29 1673 |  Kansas St.
1680  Jean Lafleur              =  -0.08      110  |   -0.37 2033 |   +0.29 1299 |  -17.84 2942 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Malik Messina-Moore       =  -0.08      271  |   +0.84  839 |   -0.92 2579 |   +1.99 1379 |  Illinois St.
1682  Hamoudy Mashhour          =  -0.08      172  |   +0.50 1157 |   -0.58 2262 |  -14.00 2772 |  Oakland
1683  Caden Bell                =  -0.09      237  |   +0.24 1423 |   -0.33 1984 |   -5.18 2051 |  UTRGV
1684  Kendrick De Luna          =  -0.09      165  |   -0.59 2258 |   +0.51 1062 |   -0.70 1622 |  Cal St. Fullerton
1685  Carter Evanson            =  -0.09      276  |   -0.05 1732 |   -0.03 1664 |   -1.62 1708 |  North Dakota
1686  Akir Souare               =  -0.09      143  |   -0.30 1969 |   +0.22 1390 |   +7.90  875 |  Pittsburgh
1687  Jordan Pyke               =  -0.09      317  |   +0.44 1216 |   -0.53 2215 |   +5.82 1032 |  Arkansas St.
1688  Jase Butler               =  -0.09      381  |   +1.23  564 |   -1.32 2858 |   +0.57 1506 |  Colorado St.
1689  Zack Parks                =  -0.09      244  |   -0.04 1716 |   -0.05 1680 |   -1.70 1716 |  North Dakota
1690  Mitchell Taylor           =  -0.09      213  |   -1.09 2679 |   +1.00  620 |   -3.18 1852 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Owen Mackay               =  -0.10      286  |   -0.03 1713 |   -0.07 1703 |   -6.28 2158 |  Utah Tech
1692  Kade Sebastian            =  -0.10      146  |   +0.37 1287 |   -0.47 2148 |   -3.01 1836 |  American
1693  Josh Smith                =  -0.10      232  |   +0.74  936 |   -0.84 2498 |   -5.34 2063 |  Southern Ind.
1694  Kevin Paul Jr.            =  -0.10      154  |   +0.48 1172 |   -0.58 2271 |   -4.29 1974 |  Alabama A&M
1695  Danny Carbuccia           =  -0.10      287  |   -1.15 2715 |   +1.04  584 |   +0.07 1560 |  Massachusetts
1696  Will Lovings-Watts        =  -0.11      290  |   +0.84  838 |   -0.94 2600 |   -9.87 2474 |  Chicago St.
1697  Kanye Clary               =  -0.11      102  |   -0.39 2052 |   +0.29 1307 |   +2.70 1320 |  Oklahoma St.
1698  Cam'Ron Fletcher          =  -0.11      222  |   -0.64 2303 |   +0.53 1028 |  +13.16  494 |  High Point
1699  Angelo Brizzi             =  -0.11      115  |   +0.19 1479 |   -0.31 1963 |   +2.89 1299 |  North Carolina
1700  Mert Kocagozoglu          =  -0.11      127  |   +0.74  925 |   -0.86 2515 |   -7.78 2297 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Oskar Stumer              =  -0.11      310  |   +0.32 1339 |   -0.43 2099 |   -5.06 2041 |  Denver
1702  Trey Campbell             =  -0.11      374  |   +0.08 1602 |   -0.19 1843 |   +2.02 1376 |  Utah
1703  Victor Payne              =  -0.11      181  |   +0.44 1215 |   -0.56 2234 |   -4.90 2024 |  Central Conn. St.
1704  Makuei Riek               =  -0.11      289  |   -0.65 2316 |   +0.54 1018 |   +0.88 1477 |  Evansville
1705  Cam Thrower               =  -0.11      165  |   +0.03 1647 |   -0.15 1794 |   -4.43 1984 |  Elon
1706  Treyson Anderson          =  -0.11      205  |   +0.16 1515 |   -0.27 1926 |   +4.84 1125 |  Butler
1707  Alier Maluk               =  -0.11      200  |   +0.94  754 |   -1.06 2690 |   +4.94 1118 |  McNeese
1708  Amaree Abram              =  -0.12      311  |   -1.08 2674 |   +0.97  641 |   -3.22 1857 |  Drexel
1709  Jalen Lyn                 =  -0.12      220  |   +0.89  805 |   -1.01 2655 |   -3.21 1856 |  Little Rock
1710  Julius Halaifonua         =  -0.13      265  |   +0.74  932 |   -0.87 2527 |   +9.50  745 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Jed Miller                =  -0.13      226  |   +0.24 1431 |   -0.36 2022 |   -4.30 1975 |  Montana St.
1712  Mohamed Sankhe            =  -0.13      139  |   -0.81 2456 |   +0.68  887 |   -3.18 1851 |  Washington St.
1713  Carlos Varela             =  -0.13      247  |   -1.13 2700 |   +1.00  613 |   -7.13 2225 |  UMBC
1714  Colt Langdon              =  -0.13      127  |   +0.10 1576 |   -0.23 1879 |   +2.85 1308 |  Marshall
1715  Ylan Esso Essis           =  -0.13      248  |   -0.29 1953 |   +0.16 1447 |   +2.08 1370 |  UC Davis
1716  Christian Nitu            =  -0.13      171  |   -0.28 1939 |   +0.15 1461 |   +3.98 1215 |  McNeese
1717  Malik Abdullahi           =  -0.14      215  |   -0.37 2030 |   +0.24 1359 |   -0.61 1618 |  Princeton
1718  Mason Jones               =  -0.14      259  |   -1.48 2912 |   +1.34  398 |   -5.60 2092 |  Ball St.
1719  KK Robinson               =  -0.14      132  |   -0.24 1910 |   +0.10 1513 |   -7.29 2250 |  New Mexico St.
1720  Sash Gavalyugov           =  -0.14      228  |   +0.51 1146 |   -0.65 2327 |   +4.28 1186 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Heri Bukinga              =  -0.14       92  |   -0.94 2564 |   +0.79  782 |  -10.92 2573 |  Omaha
1722  Kota Suttle Jr.           =  -0.15      118  |   -0.14 1812 |   -0.01 1645 |   -2.30 1768 |  UNLV
1723  Keyon Kensie Jr.          =  -0.15      111  |   -0.18 1856 |   +0.03 1596 |   +3.33 1267 |  Nevada
1724  Anquan Boldin Jr.         =  -0.15      207  |   +0.22 1456 |   -0.37 2029 |   -8.71 2372 |  Stonehill
1725  Jacobe Whitted            =  -0.15      157  |   +0.20 1475 |   -0.35 2002 |   -7.76 2295 |  North Ala.
1726  Josh Ahayere              =  -0.15      277  |   +0.75  916 |   -0.90 2566 |   -4.57 1998 |  Colgate
1727  Andrew Ball               =  -0.15      164  |   +0.40 1254 |   -0.55 2233 |   +1.80 1402 |  Richmond
1728  Zati Loubaki              =  -0.15      109  |   -0.70 2341 |   +0.54 1014 |   +2.92 1296 |  Utah
1729  Kordrick Turner           =  -0.15      208  |   -0.60 2263 |   +0.45 1115 |   -7.28 2246 |  Northwestern St.
1730  James O'Donnell           =  -0.15      179  |   -0.48 2136 |   +0.32 1249 |   -3.56 1895 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Anthony Ruffolo           =  -0.15      384  |   +0.23 1437 |   -0.39 2049 |   -1.01 1646 |  Charleston So.
1732  Dwayne Pierce             =  -0.16      295  |   +0.18 1492 |   -0.34 1990 |   -4.61 2003 |  Grambling
1733  Rashund Washington Jr     =  -0.16      281  |   -0.14 1818 |   -0.01 1647 |   +4.68 1143 |  UIC
1734  Justin Johnson            =  -0.16      292  |   -1.04 2639 |   +0.88  720 |  -10.53 2529 |  LIU
1735  Trashaun Combs-Pierce     =  -0.16      109  |   -0.78 2427 |   +0.63  930 |   -4.06 1946 |  Louisiana Tech
1736  EJ Walker                 =  -0.16      210  |   +0.63 1040 |   -0.79 2466 |   +1.69 1412 |  Western Ky.
1737  Jack Browder              =  -0.16      152  |   +0.63 1044 |   -0.79 2461 |   -3.06 1839 |  Campbell
1738  Owen Kelly                =  -0.16      290  |   -0.28 1948 |   +0.12 1493 |   -2.63 1803 |  Lafayette
1739  Brenden Moss              =  -0.17      131  |   -0.40 2065 |   +0.24 1360 |   -1.59 1702 |  Kent St.
1740  Collin O'Connor           =  -0.17      123  |   -0.03 1712 |   -0.14 1785 |   +1.70 1410 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Cole Crissman             =  -0.17       95  |   -0.77 2409 |   +0.59  960 |   -2.53 1790 |  Ga. Southern
1742  KC Ibekwe                 =  -0.17      172  |   -0.86 2498 |   +0.68  888 |   -2.57 1795 |  Portland St.
1743  RJ Greer                  =  -0.18      140  |   +0.71  968 |   -0.88 2542 |   -3.72 1916 |  UNC Greensboro
1744  Kyle Waltz                =  -0.18      190  |   +0.35 1305 |   -0.53 2207 |   +1.58 1421 |  Miami (OH)
1745  Junjie Wang               =  -0.18      284  |   -1.04 2643 |   +0.86  730 |   -1.35 1681 |  Massachusetts
1746  Marcus Jackson            =  -0.18      154  |   -0.53 2201 |   +0.35 1216 |  -10.15 2495 |  Mercyhurst
1747  Perry Smith Jr.           =  -0.18       98  |   -0.17 1841 |   -0.01 1648 |   -2.89 1822 |  Delaware St.
1748  Jaden Johnson             =  -0.18      256  |   +1.33  503 |   -1.51 2952 |   -2.56 1794 |  La Salle
1749  Jaylen Colon              =  -0.18      326  |   +0.31 1349 |   -0.50 2175 |   -0.47 1604 |  App State
1750  Jefferson McLamb          =  -0.19      218  |   -0.04 1720 |   -0.15 1795 |   -3.71 1912 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Osmar Garcia-Araujo       =  -0.19      115  |   -0.30 1966 |   +0.11 1500 |   -3.38 1872 |  Liberty
1752  Cameron Ward              =  -0.19      207  |   +0.32 1338 |   -0.51 2194 |   +8.68  815 |  Michigan St.
1753  Mathis Courbon            =  -0.19      115  |   -0.50 2166 |   +0.31 1279 |  +10.78  663 |  Murray St.
1754  Phat Phat Brooks          =  -0.19      321  |   +0.53 1118 |   -0.72 2396 |   -7.04 2216 |  Central Mich.
1755  Myles Walker              =  -0.19      109  |   -0.43 2097 |   +0.24 1355 |   +1.85 1399 |  Nevada
1756  Bol Dengdit               =  -0.19      230  |   -0.60 2261 |   +0.41 1152 |   +2.78 1310 |  Hawaii
1757  MJ Thomas                 =  -0.19      153  |   +0.04 1642 |   -0.23 1878 |   -2.23 1760 |  UNLV
1758  Anthony Robinson          =  -0.20      241  |   +1.05  658 |   -1.25 2814 |   +3.07 1285 |  Pepperdine
1759  Josh Harris               =  -0.20      276  |   +0.71  960 |   -0.91 2575 |   +1.11 1457 |  Fla. Atlantic
1760  Jeremiah Jenkins          =  -0.20      342  |   -0.15 1825 |   -0.06 1686 |   -1.68 1713 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Julian Adigun             =  -0.20       92  |   -0.18 1858 |   -0.02 1657 |  -10.47 2523 |  Harvard
1762  Youssouf Traore           =  -0.21      167  |   +0.95  747 |   -1.15 2755 |   +4.78 1130 |  UTEP
1763  Victor Yimga Moukouri     =  -0.21      138  |   +0.15 1525 |   -0.36 2015 |   -4.58 1999 |  Abilene Christian
1764  Trevor Manhertz           =  -0.21      129  |   +0.62 1050 |   -0.83 2489 |  +11.51  606 |  Indiana
1765  Leroy Kelly IV            =  -0.21      273  |   -1.28 2799 |   +1.08  560 |   -2.80 1814 |  Tarleton St.
1766  Carmelo Adkins            =  -0.21      301  |   -0.13 1803 |   -0.08 1717 |   +1.86 1397 |  Rice
1767  Eli Wilborn               =  -0.21      182  |   -1.61 2988 |   +1.41  362 |   -4.64 2004 |  Merrimack
1768  Daniel Rouzan             =  -0.21      137  |   +0.71  965 |   -0.92 2576 |  -14.13 2779 |  Bethune-Cookman
1769  Antoine Hurns             =  -0.21      140  |   -0.34 1998 |   +0.13 1482 |   +3.15 1277 |  N.C. A&T
1770  Leo Ricketts              =  -0.21      246  |   -0.11 1787 |   -0.10 1739 |   -9.27 2416 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Colton Watson             =  -0.21       91  |   -0.32 1982 |   +0.11 1499 |   -3.51 1888 |  Lehigh
1772  Nehemiah Lawrence         =  -0.21      106  |   -0.91 2546 |   +0.70  874 |  -12.77 2695 |  Hampton
1773  Elijah Garner             =  -0.21      200  |   +0.48 1174 |   -0.69 2373 |   -9.36 2425 |  Idaho St.
1774  Declan Wucherpfennig      =  -0.21      288  |   -1.48 2911 |   +1.26  436 |   +3.44 1261 |  Fairfield
1775  Jalen Langsy              =  -0.21      340  |   +0.46 1193 |   -0.68 2352 |   -1.40 1687 |  South Alabama
1776  Tyler Lundblade           =  -0.21      218  |   -0.88 2519 |   +0.67  898 |   +6.24  998 |  Tennessee
1777  Justin Moore              =  -0.22      321  |   -0.29 1957 |   +0.08 1540 |   -6.77 2194 |  Hofstra
1778  Amire Robinson            =  -0.22      104  |   +0.01 1672 |   -0.23 1876 |   -7.19 2233 |  Oral Roberts
1779  Kelvin Amoako             =  -0.22      246  |   -0.14 1810 |   -0.08 1723 |   -5.73 2112 |  Youngstown St.
1780  Erwann Bussing            =  -0.22      157  |   -0.61 2274 |   +0.39 1167 |   -5.36 2066 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Jarred Hall               =  -0.22      140  |   +0.78  893 |   -1.00 2643 |   -2.76 1813 |  Middle Tenn.
1782  Sasha Savkov              =  -0.22      329  |   -0.54 2210 |   +0.31 1268 |   +1.63 1418 |  UT Martin
1783  CJ Jones                  =  -0.22      335  |   -1.37 2846 |   +1.15  508 |   +1.66 1414 |  Pacific
1784  Evan Mahaffey             =  -0.22      237  |   -0.59 2259 |   +0.37 1200 |   +5.08 1102 |  Akron
1785  Tey Barbour               =  -0.22      265  |   +0.16 1513 |   -0.38 2046 |   -7.75 2292 |  Harvard
1786  Noah Williams             =  -0.22      159  |   -1.34 2833 |   +1.12  522 |   -4.55 1996 |  Bradley
1787  Joe Sayler                =  -0.22      300  |   +0.68  996 |   -0.91 2568 |   +3.52 1254 |  South Dakota St.
1788  Luka Skoric               =  -0.22      142  |   -0.94 2569 |   +0.72  852 |   +6.50  978 |  San Diego St.
1789  Nikola Janicic            =  -0.23      190  |   -0.97 2592 |   +0.74  829 |   +0.65 1500 |  UT Martin
1790  Mynor Strong              =  -0.23      416  |   -0.33 1990 |   +0.09 1523 |   -1.97 1735 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Freddie Dilione V         =  -0.23      228  |   -2.02 3106 |   +1.79  183 |   +7.69  892 |  Georgia
1792  Emondrek Erkins-Ford      =  -0.24      190  |   -0.15 1822 |   -0.09 1729 |   -0.09 1576 |  Western Ky.
1793  Amir Lindsey              =  -0.24      284  |   -0.15 1829 |   -0.09 1728 |   +4.91 1119 |  Fordham
1794  Ryan Lafferty             =  -0.24      153  |   -0.47 2132 |   +0.23 1362 |   -3.55 1894 |  Idaho
1795  Stevie Elam               =  -0.24      245  |   +0.25 1421 |   -0.49 2168 |   +1.27 1443 |  Miami (OH)
1796  Sheridan Sharp            =  -0.24      272  |   -0.90 2532 |   +0.66  908 |  -10.15 2496 |  Nicholls
1797  Markus Maxwell-Grimes     =  -0.25      117  |   +0.42 1246 |   -0.66 2339 |  -10.67 2545 |  Mercyhurst
1798  Quintero Barnett          =  -0.25      315  |   -0.79 2431 |   +0.54 1017 |   -3.50 1887 |  Middle Tenn.
1799  Josh Ward                 =  -0.25      309  |   +0.35 1308 |   -0.59 2281 |   -1.48 1692 |  Cal St. Fullerton
1800  Chase Cormier             =  -0.25      221  |   -0.63 2290 |   +0.38 1188 |   -5.98 2140 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Mayar Wol                 =  -0.25      111  |   -0.95 2580 |   +0.70  873 |   +7.42  916 |  Seton Hall
1802  Noah Mendy                =  -0.25      250  |   +0.24 1422 |   -0.49 2173 |   -0.11 1578 |  FIU
1803  Rodrigo Farias            =  -0.25      127  |   -0.27 1937 |   +0.02 1605 |   -6.93 2209 |  West Florida
1804  Gavin Lowe                =  -0.25      328  |   +0.27 1397 |   -0.52 2197 |  -11.56 2611 |  Weber St.
1805  AJ Abrams                 =  -0.25      221  |   -0.49 2159 |   +0.24 1353 |  -22.27 3072 |  Mississippi Val.
1806  Karter Knox               =  -0.25      315  |   +0.35 1310 |   -0.60 2285 |   +1.49 1427 |  Louisville
1807  Hayden Johns              =  -0.26      190  |   -0.51 2177 |   +0.25 1339 |   -5.85 2128 |  Vermont
1808  Josiah Johnson            =  -0.26      192  |   -0.73 2375 |   +0.47 1101 |   +1.24 1447 |  UC Irvine
1809  Jordan Ellerbee           =  -0.26      209  |   -0.74 2389 |   +0.48 1085 |   +5.03 1107 |  Butler
1810  Mikhail Pocknett          =  -0.26      237  |   +0.29 1370 |   -0.56 2236 |  -13.07 2715 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Pape N'Diaye              =  -0.26      122  |   -1.02 2627 |   +0.75  824 |   -4.61 2001 |  Kansas St.
1812  Jaiden Martin             =  -0.26      195  |   +0.46 1204 |   -0.73 2401 |   +0.45 1526 |  Eastern Mich.
1813  Filip Brankovic           =  -0.27      125  |   -0.95 2575 |   +0.68  890 |   +9.91  729 |  High Point
1814  Chance Puryear            =  -0.27      233  |   +0.19 1482 |   -0.45 2124 |   -4.11 1952 |  Indiana St.
1815  Kyrone Alexander          =  -0.27      376  |   -0.25 1922 |   -0.01 1652 |   +1.10 1460 |  Boston U.
1816  TJ Coulter                =  -0.27      145  |   +0.21 1462 |   -0.48 2158 |   +5.58 1061 |  Nevada
1817  Tayeshaun Smith           =  -0.27      143  |   -0.52 2190 |   +0.25 1340 |   -8.88 2387 |  Western Caro.
1818  Jaylen Washington         =  -0.27      274  |   -0.83 2472 |   +0.56  995 |   +3.66 1243 |  Western Mich.
1819  Louis Hutchinson          =  -0.27      156  |   -0.41 2072 |   +0.14 1467 |  -14.32 2787 |  West Ga.
1820  Greg Jones                =  -0.27      239  |   +0.38 1276 |   -0.66 2331 |   -2.75 1811 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Tan Yildizoglu            =  -0.28      278  |   -0.50 2169 |   +0.22 1376 |   +4.19 1192 |  Siena
1822  Ogbe Uagboe               =  -0.28      151  |   -0.30 1968 |   +0.02 1604 |   -5.23 2056 |  Cleveland St.
1823  Felipe Patino             =  -0.28      195  |   -0.88 2521 |   +0.60  948 |   -8.19 2334 |  Stonehill
1824  Jackson Paveletzke        =  -0.28      306  |   +0.28 1377 |   -0.57 2246 |   +2.51 1333 |  Ohio
1825  David Thomas              =  -0.28      374  |   +0.70  970 |   -0.99 2635 |   +1.40 1431 |  Georgia St.
1826  Cameron Hiatt             =  -0.28      231  |   +0.68  999 |   -0.96 2615 |   -4.66 2008 |  Dartmouth
1827  Colin Hardrick            =  -0.29      189  |   +0.57 1079 |   -0.86 2521 |   -0.39 1594 |  NIU
1828  Luka Toews                =  -0.29      204  |   -0.74 2391 |   +0.46 1110 |   +4.45 1165 |  Furman
1829  MJ Williams               =  -0.29      335  |   +1.13  612 |   -1.42 2911 |   -2.60 1799 |  Longwood
1830  Ruey Ruey                 =  -0.29      251  |   -0.35 2003 |   +0.05 1561 |   -2.52 1789 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Jordan Marsh              =  -0.30      180  |   -0.15 1827 |   -0.15 1792 |   -0.71 1624 |  Temple
1832  Ricky Liburd              =  -0.30      224  |   -0.12 1792 |   -0.18 1836 |   +2.96 1294 |  Michigan
1833  Almar Atlason             =  -0.30      249  |   +0.90  796 |   -1.20 2776 |   +1.73 1408 |  Miami (OH)
1834  Sammie Yeanay             =  -0.30      223  |   -0.52 2185 |   +0.22 1385 |   +6.20 1003 |  California
1835  Jay Tyler                 =  -0.30      224  |   -0.40 2066 |   +0.10 1506 |   +0.54 1510 |  Louisiana Tech
1836  Brandon Ivery             =  -0.30       95  |   -0.85 2489 |   +0.55 1004 |   -0.35 1592 |  N.C. A&T
1837  Tiernan Stynes            =  -0.30      245  |   +1.02  676 |   -1.32 2857 |   -0.91 1639 |  Cal St. Fullerton
1838  Nathan Kirk               =  -0.30      183  |   +0.52 1123 |   -0.82 2488 |   -0.43 1598 |  Iona
1839  Quante Berry              =  -0.30      279  |   +0.56 1092 |   -0.86 2520 |   +4.77 1135 |  Lamar University
1840  Jacoby Hill               =  -0.30      248  |   -0.75 2399 |   +0.45 1114 |   +3.72 1240 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Mathieu Grujicic          =  -0.30      282  |   -0.40 2059 |   +0.10 1519 |   -5.71 2108 |  Radford
1842  Shareef Jackson           =  -0.30      254  |   -0.55 2218 |   +0.25 1345 |   -3.08 1843 |  Lafayette
1843  Kedrick Curtis            =  -0.30      339  |   +1.44  441 |   -1.74 3039 |   -3.44 1881 |  Sacred Heart
1844  Alexander Leeth           =  -0.30      140  |   -0.88 2515 |   +0.57  982 |   -1.38 1686 |  Rice
1845  Malik Ferguson            =  -0.31      181  |   -0.44 2104 |   +0.13 1478 |  -19.62 3000 |  Southern U.
1846  JaVaughn Hannah           =  -0.31      302  |   +0.62 1045 |   -0.93 2590 |   +4.18 1194 |  San Jose St.
1847  Luke Susko                =  -0.32      189  |   +0.23 1445 |   -0.54 2222 |   +3.20 1272 |  Southern Ill.
1848  Trevor Polite             =  -0.32      147  |   +1.54  394 |   -1.85 3079 |   -2.20 1757 |  NIU
1849  Tony Duckett              =  -0.32      234  |   -0.05 1726 |   -0.27 1921 |   -4.13 1955 |  UC Riverside
1850  Easton Reagan             =  -0.32      209  |   -1.27 2787 |   +0.95  659 |   -3.25 1858 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Deshaun Jackson Jr.       =  -0.32      280  |   -0.81 2451 |   +0.49 1079 |   -4.57 1997 |  South Carolina St.
1852  Larry Johnson             =  -0.32      267  |   +0.79  881 |   -1.11 2730 |   +3.99 1214 |  McNeese
1853  Aeneas Alexander          =  -0.32      233  |   -0.47 2130 |   +0.15 1452 |   +1.28 1440 |  North Texas
1854  Tate McCubbin             =  -0.32      178  |   +1.35  483 |   -1.67 3020 |   -6.07 2143 |  UNI
1855  Myles Blackley            =  -0.32      236  |   -0.67 2329 |   +0.35 1215 |   -4.61 2002 |  New Hampshire
1856  Jotham Nweke              =  -0.32      127  |   +0.17 1500 |   -0.49 2174 |   +1.50 1426 |  Old Dominion
1857  Kenyata Carbon            =  -0.32      169  |   +0.23 1443 |   -0.55 2230 |   -4.81 2013 |  Morehead St.
1858  Aliou Maiga               =  -0.32      108  |   -0.05 1727 |   -0.27 1930 |   +4.41 1169 |  Arkansas St.
1859  Amar Amkou                =  -0.33      211  |   -1.44 2885 |   +1.11  525 |   +0.24 1552 |  North Texas
1860  Ryan Sabol                =  -0.33       89  |   -0.12 1794 |   -0.21 1864 |   +8.51  828 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  KJ Martin Jr.             =  -0.33      217  |   +0.52 1129 |   -0.85 2513 |   +3.63 1244 |  San Jose St.
1862  Simeon Wilcher            =  -0.33      177  |   -0.41 2074 |   +0.08 1542 |   +6.35  987 |  Seton Hall
1863  Musa Sagnia               =  -0.33      123  |   -0.53 2202 |   +0.20 1407 |   +6.53  974 |  Virginia Tech
1864  Chancellor Perkins        =  -0.33      102  |   -0.28 1940 |   -0.06 1689 |   -7.46 2265 |  Grambling
1865  Terron Garrett            =  -0.34      226  |   +0.35 1301 |   -0.69 2368 |   +2.73 1314 |  Valparaiso
1866  Trent Sisley              =  -0.34      100  |   +0.31 1351 |   -0.65 2322 |  +11.21  629 |  Indiana
1867  Zaxton King               =  -0.34      141  |   -1.61 2985 |   +1.27  433 |   +1.70 1411 |  Illinois St.
1868  Noah Otshudi              =  -0.35      377  |   -0.71 2363 |   +0.37 1201 |   +3.08 1284 |  Marshall
1869  Quincy Wadley             =  -0.35      107  |   +0.85  827 |   -1.20 2775 |   +3.51 1255 |  Oklahoma
1870  Amar Hot                  =  -0.35      102  |   +0.45 1208 |   -0.80 2474 |  -11.47 2608 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Dayan Nessah              =  -0.35      221  |   -0.35 2007 |   -0.00 1635 |   +2.81 1309 |  Loyola Chicago
1872  Jake Davis                =  -0.35      154  |   -1.30 2810 |   +0.95  658 |   -8.79 2379 |  Cal Poly
1873  Cade Kelderman            =  -0.35      390  |   +0.39 1271 |   -0.74 2415 |   -3.05 1838 |  South Dakota
1874  JoJo Wallace              =  -0.35      200  |   -0.01 1689 |   -0.35 2004 |   -2.12 1751 |  Sacred Heart
1875  Justin Houser             =  -0.36      191  |   -0.61 2276 |   +0.26 1337 |   -3.89 1932 |  FGCU
1876  Emanuel Richards          =  -0.36      238  |   -0.46 2123 |   +0.10 1512 |   +1.18 1453 |  Eastern Mich.
1877  Alex Harper               =  -0.36      167  |   +0.27 1395 |   -0.63 2303 |   -2.46 1786 |  Charleston So.
1878  Luca Ace-Nasteski         =  -0.36      142  |   -1.13 2698 |   +0.76  806 |   -8.80 2381 |  Harvard
1879  BB.WASHINGTON             =  -0.36      148  |   +0.14 1535 |   -0.50 2186 |   -1.14 1655 |  FGCU
1880  Preston Vandermyde        =  -0.37      145  |   +0.20 1478 |   -0.56 2240 |  -10.76 2554 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Roger Fabrega Urpina      =  -0.37      333  |   +0.33 1333 |   -0.70 2374 |   +0.89 1475 |  Fresno St.
1882  Erik Taylor               =  -0.37      224  |   +0.09 1591 |   -0.46 2131 |   -5.90 2132 |  Presbyterian
1883  Joe Hurlburt              =  -0.37      247  |   +0.52 1124 |   -0.90 2557 |   -5.75 2116 |  The Citadel
1884  Michelangelo Oberti       =  -0.37      266  |   +0.98  713 |   -1.36 2875 |   +0.03 1564 |  Boston U.
1885  Brandon Hall              =  -0.37       99  |   +0.20 1473 |   -0.57 2258 |   +2.54 1331 |  Duquesne
1886  Jared Taylor              =  -0.38      161  |   -1.44 2891 |   +1.07  567 |  -10.26 2509 |  Nicholls
1887  Alex Dupre                =  -0.38       95  |   +0.01 1671 |   -0.39 2061 |   +0.80 1485 |  Utah Tech
1888  Lucas Lueth               =  -0.38      306  |   +0.28 1388 |   -0.65 2325 |   -0.45 1601 |  Penn
1889  Ose Okojie                =  -0.38      105  |   -0.68 2332 |   +0.30 1287 |   -3.09 1846 |  Howard
1890  Binael Basil              =  -0.38      147  |   -0.95 2576 |   +0.57  988 |   -8.68 2370 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Keyshawn Mitchell         =  -0.38      311  |   -0.37 2024 |   -0.01 1650 |   -2.06 1745 |  Iona
1892  Osiris Grady              =  -0.38      204  |   -0.95 2579 |   +0.57  986 |   -9.42 2433 |  Sacramento St.
1893  Krystian Lewis            =  -0.38      385  |   +0.25 1417 |   -0.63 2310 |   +0.45 1525 |  Tulane
1894  Tim Hall Jr.              =  -0.39      114  |   -0.91 2540 |   +0.53 1040 |   -9.42 2432 |  West Florida
1895  Jack Karasinski           =  -0.39      265  |   +0.30 1360 |   -0.69 2365 |   -2.43 1784 |  Northwestern
1896  Quinn Gibson              =  -0.39      207  |   +0.87  815 |   -1.25 2816 |   +0.35 1541 |  Cornell
1897  Kylan Howze               =  -0.39      215  |   -0.78 2420 |   +0.39 1171 |   +1.56 1424 |  Old Dominion
1898  Jovan Jester Jr.          =  -0.39      220  |   -0.21 1885 |   -0.18 1832 |   +0.50 1514 |  UC Irvine
1899  Michael Eley              =  -0.39      221  |   -1.01 2621 |   +0.62  937 |  -18.14 2951 |  Prairie View
1900  Ty Robinson               =  -0.39      250  |   -0.18 1860 |   -0.21 1862 |   -6.27 2156 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Dezdrick Lindsay          =  -0.39      156  |   +0.20 1470 |   -0.59 2279 |   -5.54 2081 |  Kansas St.
1902  Isaiah Wilks              =  -0.39      126  |   -1.13 2704 |   +0.74  830 |   -9.43 2434 |  Louisiana
1903  Robbie Long III           =  -0.39      159  |   -0.53 2199 |   +0.14 1468 |   -7.53 2271 |  Loyola Maryland
1904  Andrew Urosevic           =  -0.39       91  |   -0.37 2022 |   -0.03 1658 |   -4.92 2029 |  Lehigh
1905  Peyton Smith              =  -0.39      234  |   -0.64 2300 |   +0.25 1344 |   -0.17 1583 |  Fairfield
1906  Trey Patterson            =  -0.39      202  |   -0.07 1751 |   -0.33 1980 |   -7.91 2306 |  Saint Peter's
1907  Carl Daughtery Jr.        =  -0.40      222  |   -0.28 1949 |   -0.11 1755 |   -0.65 1620 |  Kansas City
1908  Amari McCottry            =  -0.40      309  |   -1.17 2735 |   +0.78  795 |   +5.04 1105 |  Saint Louis
1909  Jake West                 =  -0.40      372  |   +0.66 1021 |   -1.05 2686 |   -3.66 1909 |  Northwestern
1910  Gus Yalden                =  -0.40      128  |   +0.13 1547 |   -0.53 2213 |   -2.20 1756 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Angelo Ciaravino          =  -0.40      347  |   -0.34 2000 |   -0.06 1693 |   -1.61 1706 |  Northwestern
1912  Samuel Mbingazo           =  -0.40      132  |   -0.15 1824 |   -0.25 1905 |  -12.77 2697 |  Jacksonville
1913  CJ Happy                  =  -0.40      122  |   -0.62 2288 |   +0.22 1383 |   -1.70 1715 |  Princeton
1914  Noah Pagotto              =  -0.41      351  |   -0.52 2191 |   +0.12 1496 |   -4.66 2006 |  Northern Ky.
1915  Parker Seithel            =  -0.41      117  |   -0.43 2098 |   +0.03 1600 |   -7.54 2272 |  Lindenwood
1916  Jaden Alexander           =  -0.41      295  |   +0.20 1467 |   -0.61 2291 |   +1.06 1464 |  CSU Bakersfield
1917  Terrell Wright            =  -0.41      172  |   -0.60 2267 |   +0.20 1411 |   -6.30 2160 |  UTRGV
1918  TJ Robinson               =  -0.41      242  |   -0.06 1744 |   -0.35 2001 |   -2.86 1818 |  Longwood
1919  Armonii Benjamin          =  -0.41       95  |   -0.46 2121 |   +0.05 1564 |  -22.72 3081 |  Southern U.
1920  Aiden Derkack             =  -0.41      346  |   -0.54 2212 |   +0.13 1483 |   +3.07 1286 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Mikey Williams            =  -0.41      138  |   -1.78 3033 |   +1.36  385 |   -8.89 2390 |  Sacramento St.
1922  Trey Beamer               =  -0.42      338  |   -0.38 2041 |   -0.04 1667 |   -1.06 1650 |  FIU
1923  Eli Pippins               =  -0.42      279  |   -0.63 2291 |   +0.21 1400 |  -21.92 3067 |  Mississippi Val.
1924  Amari Jedkins             =  -0.42      105  |   -0.49 2150 |   +0.07 1546 |  -10.67 2547 |  Montana
1925  Cheick Sylla              =  -0.42      108  |   -0.32 1983 |   -0.10 1740 |   -3.34 1869 |  Massachusetts
1926  Myles Mayfield            =  -0.42      329  |   -0.00 1688 |   -0.42 2082 |   -6.93 2210 |  UNC Asheville
1927  Nikas Stuknys             =  -0.42      186  |   +0.34 1314 |   -0.77 2442 |   -1.70 1714 |  UT Martin
1928  Jeremiah Evans            =  -0.42      108  |   -0.99 2609 |   +0.57  989 |   -9.48 2437 |  Louisiana
1929  Elliot Tulip              =  -0.42      108  |   +0.00 1684 |   -0.42 2089 |   -3.07 1841 |  Southern Miss.
1930  Jackson Kiss              =  -0.42      187  |   -0.93 2554 |   +0.50 1065 |   -2.32 1770 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Cameron Williams          =  -0.42      141  |   +0.48 1168 |   -0.91 2572 |   -2.99 1829 |  Kent St.
1932  Felipe Minzer             =  -0.43      283  |   -1.28 2796 |   +0.85  742 |   -7.23 2238 |  Austin Peay
1933  Jah Hatchett              =  -0.43      302  |   -0.57 2239 |   +0.14 1465 |   +0.14 1557 |  Fairfield
1934  Grant Best                =  -0.43      315  |   -0.57 2235 |   +0.13 1474 |   -2.59 1798 |  Air Force
1935  Joshua Osayanrhion        =  -0.43      142  |   -0.48 2142 |   +0.05 1565 |   -7.37 2259 |  Queens (NC)
1936  Cbo Newton                =  -0.44      104  |   -0.38 2040 |   -0.06 1694 |   -7.25 2243 |  Tennessee Tech
1937  Nick Jefferson            =  -0.44      285  |   +0.04 1632 |   -0.48 2161 |   -7.21 2234 |  Hofstra
1938  Curtis Stinson Jr.        =  -0.44      236  |   -1.32 2822 |   +0.88  717 |   -7.83 2301 |  Cleveland St.
1939  Cutter Sisk               =  -0.44      158  |   +0.65 1026 |   -1.09 2713 |   -7.58 2276 |  Wofford
1940  Ahmad Henderson II        =  -0.44      201  |   -1.16 2726 |   +0.72  847 |   +3.58 1247 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Souleymane Sylla          =  -0.44       92  |   -0.65 2313 |   +0.21 1399 |  -23.48 3094 |  UMES
1942  Ousseynou Sambe           =  -0.44      149  |   -0.65 2305 |   +0.20 1405 |   -2.54 1792 |  UT Martin
1943  Leif Moeller              =  -0.45      225  |   -0.36 2020 |   -0.08 1722 |   +3.21 1271 |  UTEP
1944  Ethan Kizer               =  -0.45      105  |   -0.09 1774 |   -0.35 2012 |   -2.42 1781 |  South Dakota
1945  Aleksander Pachucki       =  -0.45      398  |   +0.02 1668 |   -0.46 2135 |  -10.77 2556 |  Bucknell
1946  Jacob Beccles             =  -0.45      210  |   -0.52 2192 |   +0.07 1544 |   +2.11 1368 |  Cornell
1947  Adante’ Holiman           =  -0.45      274  |   +1.03  670 |   -1.49 2944 |   +1.09 1461 |  Old Dominion
1948  DJ Hubbard                =  -0.46      315  |   -1.09 2678 |   +0.63  924 |   -2.19 1755 |  Charleston So.
1949  AJ Casey                  =  -0.46      127  |   -0.46 2125 |   +0.01 1623 |   +0.36 1539 |  Evansville
1950  Samuel Hincapie           =  -0.46      289  |   -0.38 2034 |   -0.08 1726 |   -3.00 1831 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Mason Blazer              =  -0.46      191  |   +0.31 1348 |   -0.77 2449 |   -1.16 1657 |  FIU
1952  Samuel Dada               =  -0.46      156  |   +0.54 1109 |   -1.01 2651 |   -8.99 2396 |  Western Caro.
1953  Daemon Ely                =  -0.46      121  |   -0.56 2224 |   +0.09 1525 |   -4.93 2032 |  North Dakota
1954  Connor Sevilla            =  -0.46      214  |   -0.62 2287 |   +0.16 1448 |   +4.49 1163 |  UC Davis
1955  Chandler Jackson          =  -0.46      298  |   +0.84  840 |   -1.30 2842 |  -12.52 2679 |  Milwaukee
1956  Taj Walters               =  -0.46      187  |   +0.77  901 |   -1.23 2798 |   -6.17 2147 |  Little Rock
1957  Isaiah Walter             =  -0.47      313  |   +0.22 1455 |   -0.68 2361 |   -2.10 1748 |  UMass Lowell
1958  Max Alexander             =  -0.47      242  |   +1.00  697 |   -1.47 2939 |   +0.79 1486 |  Houston Christian
1959  CADE.TYSON                =  -0.47      116  |   +0.34 1318 |   -0.81 2478 |   -2.32 1769 |  Minnesota
1960  Jordan Stiemke            =  -0.47      342  |   +0.10 1585 |   -0.57 2249 |   -4.66 2007 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Louis Bond                =  -0.48      398  |   +1.08  643 |   -1.56 2976 |   -2.95 1826 |  Northeastern
1962  Isak Homelius             =  -0.48      186  |   +0.64 1033 |   -1.12 2741 |  -10.14 2493 |  Eastern Wash.
1963  Turk Brown                =  -0.49      248  |   +0.86  816 |   -1.35 2873 |   -3.00 1833 |  FGCU
1964  Spence Wewe               =  -0.49      138  |   -0.23 1896 |   -0.26 1918 |  -10.26 2510 |  Hofstra
1965  Darnez Slater             =  -0.49      130  |   -0.93 2560 |   +0.44 1122 |   -8.32 2343 |  Montana St.
1966  Will Feagles              =  -0.49      132  |   +0.51 1143 |   -1.01 2650 |   -3.42 1875 |  William & Mary
1967  Deng Deng                 =  -0.50      117  |   -0.70 2348 |   +0.21 1398 |   -5.46 2073 |  Utah Valley
1968  Lincoln Goodwin           =  -0.50      313  |   +1.29  526 |   -1.78 3052 |   +1.92 1393 |  Kansas City
1969  Jaden Jackson             =  -0.50      388  |   +0.47 1181 |   -0.97 2623 |   +1.65 1415 |  Georgia St.
1970  Jerimiyah Smith           =  -0.50      120  |   -0.44 2100 |   -0.07 1700 |   -5.68 2106 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Segun Ezekiel Obe         =  -0.51       98  |   +0.72  956 |   -1.22 2792 |  -20.01 3012 |  Rider
1972  Isaiah Rogers             =  -0.51      140  |   -0.51 2178 |   +0.00 1629 |   +5.42 1075 |  Stanford
1973  Matai Baptiste            =  -0.51      191  |   +0.52 1136 |   -1.03 2666 |   -0.52 1610 |  Boston U.
1974  Ryan Williams             =  -0.51      116  |   +0.43 1233 |   -0.94 2594 |   -8.18 2333 |  Northeastern
1975  Abdoulaye Fall            =  -0.51      186  |   -1.49 2918 |   +0.97  631 |   -7.29 2249 |  UAlbany
1976  Jamar Livingston          =  -0.52      125  |   -1.51 2931 |   +0.99  621 |   -7.41 2262 |  Youngstown St.
1977  Kaden Cooper              =  -0.52      187  |   -0.38 2036 |   -0.14 1787 |   -0.00 1569 |  East Carolina
1978  T'Johnn Brown             =  -0.52      110  |   -0.33 1992 |   -0.19 1842 |   -7.68 2285 |  UTRGV
1979  Chad Moodie               =  -0.52      231  |   -0.00 1685 |   -0.52 2203 |   -2.08 1747 |  App State
1980  Stephen Williams          =  -0.52      271  |   +0.61 1060 |   -1.13 2742 |   -1.61 1704 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Michael Montano           =  -0.52      112  |   -0.19 1870 |   -0.33 1988 |  -11.92 2641 |  Southern Miss.
1982  Samuel Nosakhare          =  -0.53      246  |   +0.12 1555 |   -0.65 2324 |  -12.48 2675 |  Gardner-Webb
1983  Dennis Johnson III        =  -0.53      263  |   +0.81  863 |   -1.34 2867 |   -3.87 1929 |  Portland St.
1984  EESHER.SINGH.SARAI        =  -0.53      175  |   +0.53 1119 |   -1.05 2689 |  -13.55 2741 |  Winthrop
1985  Derek Goodman             =  -0.53      297  |   +0.79  879 |   -1.32 2855 |   -9.89 2478 |  Mercer
1986  Elijah Perkins            =  -0.53      158  |   -0.72 2368 |   +0.19 1419 |   -7.35 2257 |  Saint Peter's
1987  Shey Eberwein             =  -0.53      193  |   -0.17 1845 |   -0.36 2021 |   -7.51 2269 |  UTSA
1988  Colby Duggan              =  -0.53      243  |   -0.83 2469 |   +0.30 1289 |   +6.25  996 |  Boston College
1989  McCaden Adams             =  -0.53      335  |   +0.28 1382 |   -0.81 2482 |   -6.93 2208 |  Long Beach St.
1990  Alexander Daushvili       =  -0.54      215  |   -0.86 2496 |   +0.32 1255 |   -1.56 1699 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Jyi Dawkins               =  -0.54      122  |   -0.19 1867 |   -0.35 2005 |   -7.93 2308 |  Wofford
1992  Gabriel Ferreira          =  -0.54      146  |   -1.36 2844 |   +0.82  762 |  -10.19 2501 |  Radford
1993  Keegan Harvey             =  -0.54      302  |   -1.40 2867 |   +0.86  736 |   -7.55 2274 |  Bryant
1994  Ayden Johnson             =  -0.54      325  |   -0.06 1737 |   -0.49 2164 |   -5.81 2121 |  Merrimack
1995  Yaniel Rivera             =  -0.54      239  |   -0.58 2240 |   +0.03 1593 |   -5.43 2070 |  Abilene Christian
1996  TJ Crumble                =  -0.55      148  |   -0.95 2577 |   +0.41 1157 |   +0.28 1547 |  North Texas
1997  Bryce Ford                =  -0.55      116  |   +0.64 1039 |   -1.18 2768 |   +6.47  979 |  Arizona St.
1998  Tyler McKinley            =  -0.55      131  |   -0.31 1975 |   -0.24 1884 |   +3.18 1275 |  Charlotte
1999  Amir Danforth             =  -0.55       90  |   +0.96  733 |   -1.51 2954 |   -9.71 2457 |  North Dakota St.
2000  Lucas Hobin               =  -0.55      308  |   +0.48 1171 |   -1.03 2669 |   -2.43 1783 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Jaylin Craine             =  -0.55      115  |   -0.42 2080 |   -0.13 1781 |  -26.74 3144 |  Alcorn
2002  Jaden Winston             =  -0.55      200  |   -0.24 1907 |   -0.31 1967 |   +3.56 1251 |  Pacific
2003  Josiah Dotzler            =  -0.55      312  |   +0.00 1683 |   -0.55 2231 |   -3.54 1892 |  South Dakota
2004  Iliam Fevry               =  -0.55      194  |   +0.20 1468 |   -0.76 2432 |   -3.25 1859 |  South Dakota
2005  Sawyer Dotson             =  -0.56      163  |   -0.31 1972 |   -0.25 1901 |  -11.05 2584 |  Lipscomb
2006  Neil Summers              =  -0.56       95  |   +0.61 1059 |   -1.16 2761 |   +4.83 1126 |  Wyoming
2007  Logan Woods               =  -0.56      345  |   +0.59 1069 |   -1.15 2751 |   -4.16 1960 |  Niagara
2008  Aaron Womack III          =  -0.56      246  |   -0.18 1859 |   -0.38 2040 |  -12.49 2677 |  Milwaukee
2009  Connor Dow                =  -0.56      182  |   +0.01 1673 |   -0.57 2252 |   -6.63 2185 |  Oral Roberts
2010  Roberts Blums             =  -0.56      133  |   +0.66 1017 |   -1.22 2791 |   -3.87 1931 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Japhet Moupadele          =  -0.56      197  |   -0.71 2362 |   +0.15 1455 |   -7.76 2296 |  Youngstown St.
2012  Terry Coner Jr.           =  -0.56      338  |   -0.18 1857 |   -0.38 2048 |   -4.06 1945 |  California Baptist
2013  Seth Joba                 =  -0.56      222  |   +0.82  853 |   -1.38 2891 |   -3.92 1934 |  Idaho
2014  Sir Mohammed              =  -0.56       90  |   -0.71 2353 |   +0.14 1463 |   -6.68 2191 |  Penn
2015  Carter Hopoi              =  -0.57      264  |   -0.65 2306 |   +0.08 1537 |   +2.72 1315 |  Valparaiso
2016  Ivan Juric                =  -0.57      327  |   +0.20 1466 |   -0.77 2444 |   +0.68 1496 |  Penn St.
2017  Mambourou Mara            =  -0.57      183  |   -0.07 1757 |   -0.50 2177 |   +0.68 1495 |  Houston Christian
2018  Aidan Able                =  -0.57      344  |   -1.38 2849 |   +0.81  769 |   -8.86 2383 |  UMBC
2019  Duce Paschal              =  -0.57      176  |   -1.00 2618 |   +0.43 1133 |   -4.54 1994 |  Indiana St.
2020  Trey Lewis                =  -0.57      273  |   +0.16 1514 |   -0.73 2405 |   -7.15 2228 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Kole Hanson               =  -0.57      216  |   -0.94 2572 |   +0.37 1198 |   -9.43 2435 |  Holy Cross
2022  Nehemiah Reedus           =  -0.57      107  |   -1.04 2642 |   +0.47 1102 |   -9.71 2455 |  Delaware St.
2023  Dean Hogans               =  -0.57      138  |   -0.29 1954 |   -0.28 1938 |   -3.54 1891 |  American
2024  TJ Johnson                =  -0.57      296  |   -0.25 1918 |   -0.32 1977 |   -0.97 1643 |  VMI
2025  Quinn Costello            =  -0.57      248  |   +0.60 1066 |   -1.17 2764 |   +1.37 1435 |  Michigan
2026  Mier Panoam               =  -0.58      328  |   +0.71  969 |   -1.28 2831 |   -4.26 1972 |  UT Arlington
2027  Ilja Kurucs               =  -0.58       94  |   -0.02 1701 |   -0.56 2238 |   -3.07 1842 |  Georgia Tech
2028  Bryce Cofield             =  -0.58      247  |   -1.00 2619 |   +0.43 1137 |   +0.37 1537 |  CSU Bakersfield
2029  Isaiah Langham            =  -0.58      200  |   +0.05 1625 |   -0.62 2301 |   -3.59 1900 |  Brown
2030  Gasper Skorjanc           =  -0.58      247  |   -1.68 3010 |   +1.10  537 |   -8.89 2389 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Melakih Cunningham        =  -0.58      199  |   +0.32 1342 |   -0.90 2553 |   -7.15 2229 |  Missouri St.
2032  Saxton Simley             =  -0.58      147  |   -0.37 2026 |   -0.21 1865 |   -0.51 1609 |  N.C. A&T
2033  Tyler Mason               =  -0.59      299  |   -1.35 2839 |   +0.77  802 |  -14.85 2813 |  N.C. Central
2034  Austin Goode              =  -0.59      203  |   -0.56 2227 |   -0.04 1665 |  -10.77 2557 |  Cal Poly
2035  Hudson Franz              =  -0.59      338  |   -0.78 2429 |   +0.19 1417 |   -6.86 2203 |  Maine
2036  Dre Kindell               =  -0.60      336  |   +0.85  830 |   -1.45 2930 |   +0.58 1504 |  Drake
2037  Bryson Cokley             =  -0.60      267  |   +0.52 1126 |   -1.12 2740 |   -5.54 2080 |  Elon
2038  Kwame Evans Jr.           =  -0.60      227  |   -1.19 2742 |   +0.59  964 |   +2.46 1338 |  Villanova
2039  Amani Lyles               =  -0.60      116  |   -1.05 2647 |   +0.45 1116 |   +6.86  956 |  Cincinnati
2040  Malachi Johnson           =  -0.60      259  |   -0.41 2068 |   -0.20 1848 |   -9.56 2442 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Landon Williams           =  -0.60      221  |   +0.43 1226 |   -1.04 2674 |   -5.49 2074 |  Dartmouth
2042  Quinton Perkins II        =  -0.61      323  |   -0.17 1850 |   -0.43 2106 |   -9.19 2407 |  Mercer
2043  Eric Chatfield Jr         =  -0.61      178  |   +0.11 1569 |   -0.72 2393 |   -9.17 2405 |  Bryant
2044  Holden Pierre-Louis       =  -0.61       93  |   -0.99 2608 |   +0.38 1191 |  -10.34 2518 |  Quinnipiac
2045  Isaiah Carroll            =  -0.61      100  |   -0.74 2386 |   +0.13 1486 |   -5.98 2139 |  Penn
2046  EJ Ryans                  =  -0.61      286  |   +0.58 1075 |   -1.19 2773 |   +2.33 1347 |  South Dakota St.
2047  Carson Johnson            =  -0.62      418  |   -0.28 1941 |   -0.34 1991 |   -5.59 2088 |  Denver
2048  DJ Dudley                 =  -0.62      249  |   -1.39 2854 |   +0.77  799 |   -8.04 2320 |  New Mexico St.
2049  Eli Greenberg             =  -0.62      196  |   -1.05 2648 |   +0.43 1139 |  -10.63 2538 |  Stonehill
2050  Liam Koelsch              =  -0.63      133  |   +0.28 1379 |   -0.91 2570 |   -5.81 2122 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Tate Laczkowski           =  -0.63      257  |   -0.91 2538 |   +0.28 1310 |   -4.52 1990 |  Army West Point
2052  Hunter Carter             =  -0.63      116  |   -0.43 2092 |   -0.20 1853 |  -10.65 2543 |  Nicholls
2053  Bryson Wheatfall          =  -0.63       94  |   -0.73 2373 |   +0.10 1520 |  -12.32 2666 |  A&M-Corpus Christi
2054  Novak Manojlovic          =  -0.63      119  |   -0.51 2182 |   -0.12 1766 |   -9.76 2460 |  Manhattan
2055  Jadin Collins-Roberts     =  -0.63      274  |   -1.39 2859 |   +0.76  814 |   -2.60 1800 |  Marist
2056  Clen David Jacob Moore    =  -0.63      177  |   +0.55 1100 |   -1.18 2770 |   -6.69 2192 |  Merrimack
2057  Edouard Benoit            =  -0.63      216  |   +0.38 1283 |   -1.01 2653 |   -1.35 1682 |  Lehigh
2058  Ante Beljan               =  -0.63      142  |   +0.32 1341 |   -0.95 2605 |   -6.35 2167 |  UNC Greensboro
2059  Samuel Obenjo             =  -0.63      242  |   -0.83 2475 |   +0.20 1408 |  -11.23 2595 |  Robert Morris
2060  Makhai Valentine          =  -0.64      248  |   -0.42 2087 |   -0.21 1868 |   +8.54  826 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  LoLo Rudolph              =  -0.64      131  |   -0.19 1873 |   -0.44 2116 |  -10.71 2550 |  Montana
2062  Christian Gibson          =  -0.64      283  |   +1.19  589 |   -1.83 3065 |   -7.49 2268 |  Utah Tech
2063  Semetri (TT) Carr         =  -0.64      217  |   +0.15 1532 |   -0.79 2462 |   +3.57 1248 |  California
2064  Chase DeGraffenried       =  -0.65      209  |   -0.79 2434 |   +0.15 1459 |  -10.95 2575 |  Southern Utah
2065  Eric Acker                =  -0.65      375  |   -0.52 2188 |   -0.13 1777 |   -6.08 2144 |  Northern Ky.
2066  Ben Brown                 =  -0.65      158  |   -1.21 2757 |   +0.56  992 |   -0.50 1608 |  Dartmouth
2067  Chris Uwayo Jr            =  -0.65      127  |   -0.86 2501 |   +0.21 1394 |   -5.68 2103 |  UTRGV
2068  Deuce Jones               =  -0.65      292  |   +0.23 1446 |   -0.88 2537 |   -1.28 1672 |  UAB
2069  Julian Greer              =  -0.65       92  |   -0.07 1756 |   -0.58 2264 |  -25.95 3135 |  Southern U.
2070  Trevor Roe                =  -0.65      347  |   -0.54 2208 |   -0.12 1760 |  -10.26 2511 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Noah Treadwell            =  -0.65      236  |   -0.97 2589 |   +0.31 1269 |   -6.27 2155 |  South Carolina St.
2072  Christian Jones           =  -0.65      170  |   -1.11 2692 |   +0.45 1111 |   -7.53 2270 |  Long Beach St.
2073  Jahvin Carter             =  -0.65      314  |   +0.01 1675 |   -0.66 2334 |   -4.16 1961 |  Middle Tenn.
2074  Jacob Taylor              =  -0.66      340  |   -1.02 2631 |   +0.36 1206 |   -2.47 1787 |  Charleston So.
2075  Marshal Destremau         =  -0.66       97  |   -1.00 2620 |   +0.34 1228 |  -16.46 2892 |  West Ga.
2076  Drew Harris               =  -0.66      260  |   -0.86 2494 |   +0.19 1418 |   -3.57 1897 |  Howard
2077  Jayden Williams           =  -0.67      179  |   -0.23 1900 |   -0.43 2102 |   -3.94 1935 |  Ga. Southern
2078  Alex Godley               =  -0.67      214  |   +0.43 1227 |   -1.10 2718 |   -7.11 2222 |  West Florida
2079  Tyler Kropp               =  -0.67      200  |   -1.47 2900 |   +0.80  775 |   -5.58 2085 |  Washington St.
2080  Paul Jones III            =  -0.67      226  |   -0.78 2423 |   +0.11 1497 |   +0.78 1489 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Ayuba Bryant Jr.          =  -0.67      257  |   -0.68 2337 |   +0.01 1618 |   -5.51 2077 |  North Florida
2082  Truman Claytor IV         =  -0.67      450  |   -1.04 2641 |   +0.37 1202 |   -2.60 1802 |  Ga. Southern
2083  Trent Middleton Jr.       =  -0.67      169  |   -1.02 2630 |   +0.35 1223 |   -5.68 2104 |  Louisiana
2084  AJ Rodriguez              =  -0.67      160  |   -1.05 2651 |   +0.38 1189 |  -20.49 3026 |  Wagner
2085  Alex Egbuonu              =  -0.68      102  |   +0.06 1618 |   -0.74 2412 |   +8.90  797 |  Marquette
2086  Luca Soroa Schaller       =  -0.68      385  |   +0.02 1654 |   -0.70 2379 |  -10.92 2572 |  Bucknell
2087  Randall Pettus II         =  -0.68      311  |   -0.16 1836 |   -0.52 2202 |   -6.12 2145 |  Elon
2088  Jason Singleton           =  -0.68      207  |   +0.08 1598 |   -0.76 2434 |   -8.56 2358 |  Harvard
2089  Dom Aekins                =  -0.68      330  |   -0.29 1951 |   -0.39 2064 |   -6.89 2205 |  Youngstown St.
2090  Jack Collins              =  -0.68      355  |   -1.28 2793 |   +0.59  966 |  -10.48 2524 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Malek Gomma               =  -0.69      140  |   -0.42 2083 |   -0.27 1925 |   -1.43 1690 |  Utah
2092  Vuk Boskovic              =  -0.69      222  |   -1.62 2990 |   +0.93  681 |  -14.61 2802 |  Bethune-Cookman
2093  Caleb Smith               =  -0.69      109  |   -0.51 2176 |   -0.18 1834 |   -5.12 2047 |  CSUN
2094  Kenyon Aguino             =  -0.69      104  |   -0.93 2557 |   +0.24 1358 |  -13.05 2713 |  Montana
2095  Romari Robinson           =  -0.69      111  |   -0.32 1980 |   -0.37 2036 |  -11.54 2610 |  Sacramento St.
2096  Peter Kramer              =  -0.69      116  |   +0.39 1269 |   -1.08 2705 |   -3.20 1854 |  Lehigh
2097  Hassan Washington         =  -0.70      157  |   -0.75 2394 |   +0.05 1563 |   -5.34 2064 |  Grambling
2098  Ryan Curry                =  -0.70      361  |   +0.18 1490 |   -0.88 2538 |   -4.17 1962 |  Army West Point
2099  Chris Morgan              =  -0.70      179  |   -0.33 1989 |   -0.37 2034 |   -6.57 2179 |  Purdue Fort Wayne
2100  Levi Valdo                =  -0.70      161  |   -0.17 1852 |   -0.53 2208 |  -10.30 2514 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Steven Reynolds III       =  -0.70      197  |   -1.09 2681 |   +0.39 1172 |   -5.87 2130 |  California Baptist
2102  Brannon Martinsen         =  -0.70      116  |   -1.49 2920 |   +0.79  789 |   +0.65 1499 |  San Diego
2103  Evan Ramsey               =  -0.70      195  |   -0.30 1960 |   -0.41 2073 |   -7.56 2275 |  Wofford
2104  Brian Amuneke             =  -0.71      321  |   +1.19  592 |   -1.89 3096 |   -0.58 1615 |  Fresno St.
2105  Vukasin Todorovic         =  -0.71       99  |   -1.17 2731 |   +0.46 1109 |   -6.44 2174 |  Niagara
2106  Yoda Oke                  =  -0.71      249  |   +1.04  666 |   -1.75 3045 |   -7.31 2251 |  Sam Houston
2107  Sebastian Akins           =  -0.71      232  |   -0.91 2541 |   +0.20 1406 |   -4.48 1987 |  Washington St.
2108  Xavier Booker             =  -0.71      174  |   +0.05 1626 |   -0.76 2438 |   +4.31 1185 |  UCLA
2109  Isaac Dye                 =  -0.72      231  |   +0.90  792 |   -1.62 2998 |   -5.39 2069 |  Abilene Christian
2110  Timo George               =  -0.72      240  |   -0.49 2153 |   -0.23 1880 |   -7.22 2235 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Izaiah Day                =  -0.72      148  |   +0.45 1207 |   -1.18 2766 |  -12.19 2656 |  Morehead St.
2112  Jayson Peterson           =  -0.72      201  |   -1.13 2703 |   +0.41 1153 |   -7.14 2226 |  UTSA
2113  Duane Thompson            =  -0.73      252  |   -0.15 1833 |   -0.57 2257 |   -8.10 2324 |  Bryant
2114  Edwin Daniel              =  -0.73       99  |   -1.49 2921 |   +0.76  807 |   -1.63 1709 |  SFA
2115  KiJan Robinson            =  -0.73      119  |   -1.11 2694 |   +0.38 1183 |   -4.69 2010 |  Binghamton
2116  Isaiah Sullivan           =  -0.73      284  |   +0.23 1441 |   -0.96 2611 |   -3.92 1933 |  Delaware St.
2117  Ethan Griffin             =  -0.73      112  |   -0.85 2490 |   +0.12 1488 |  -23.99 3104 |  Alcorn
2118  Peyton Heiss              =  -0.73      237  |   -0.66 2319 |   -0.07 1710 |   -2.88 1821 |  IU Indy
2119  Markus Pastorcic-Straun   =  -0.73      166  |   -0.01 1696 |   -0.72 2398 |   -3.67 1910 |  IU Indy
2120  Fredy-Salam Sylla         =  -0.73      199  |   -0.56 2233 |   -0.17 1821 |   -8.00 2313 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Jacob Zhu                 =  -0.73      167  |   +0.28 1386 |   -1.01 2656 |   -9.77 2464 |  Western Caro.
2122  Adam Oumiddoch            =  -0.74      114  |   +0.35 1307 |   -1.09 2712 |   +3.26 1270 |  Villanova
2123  Peyton White              =  -0.74      227  |   +0.00 1681 |   -0.74 2418 |   +4.26 1187 |  Nevada
2124  Tyler Rolison             =  -0.74      364  |   +0.22 1449 |   -0.96 2621 |  -11.72 2625 |  Southeastern La.
2125  Maurice Vassel            =  -0.74      132  |   -1.10 2687 |   +0.36 1205 |  -16.12 2875 |  N.C. Central
2126  Dylan Faulkner            =  -0.74      313  |   +0.41 1252 |   -1.15 2752 |   +0.50 1516 |  Clemson
2127  Juan Cranford, Jr.        =  -0.74      175  |   +0.04 1640 |   -0.78 2452 |   -2.66 1805 |  Bowling Green
2128  Christian Green           =  -0.74      199  |   -0.35 2009 |   -0.39 2051 |   -1.67 1712 |  SFA
2129  Isaiah Kerr               =  -0.74       95  |   +0.35 1306 |   -1.09 2715 |   -4.18 1964 |  Hawaii
2130  Franck Emmou              =  -0.74      246  |   -0.36 2019 |   -0.38 2045 |   -0.93 1640 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  ND Okafor                 =  -0.75      152  |   -1.21 2759 |   +0.47 1099 |   +4.20 1191 |  Mississippi St.
2132  Kase Wynott               =  -0.75      308  |   +0.10 1583 |   -0.84 2505 |   -4.16 1959 |  Idaho
2133  Afan Trnka                =  -0.75      230  |   -1.07 2667 |   +0.32 1248 |   -9.05 2398 |  Southern Ind.
2134  Jordan Pickett            =  -0.75      260  |   -0.83 2466 |   +0.08 1539 |   -7.06 2217 |  SIUE
2135  T.J. Caldwell             =  -0.75      228  |   +0.14 1538 |   -0.89 2548 |   -1.32 1677 |  UAB
2136  Clayton Jewell            =  -0.75       93  |   -0.43 2093 |   -0.32 1971 |  -13.87 2764 |  Southeast Mo. St.
2137  Max Garcia-Plata          =  -0.75      110  |   -0.70 2343 |   -0.05 1674 |  -18.57 2969 |  UIW
2138  Ross Candelino            =  -0.75      369  |   +0.30 1359 |   -1.05 2688 |   -0.80 1630 |  Fresno St.
2139  Josiah LeGree             =  -0.75      160  |   +0.30 1365 |   -1.05 2683 |   -8.49 2354 |  UTSA
2140  Tyler Wagner              =  -0.76      168  |   -0.85 2488 |   +0.09 1526 |   -6.42 2173 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Marcus Whitlock           =  -0.76      223  |   +0.36 1293 |   -1.12 2738 |   -5.32 2062 |  Middle Tenn.
2142  Latief Lorenzano-White    =  -0.76      292  |   -0.13 1802 |   -0.63 2306 |   -5.05 2040 |  Drexel
2143  KaiMani Murdock           =  -0.76      133  |   -1.51 2933 |   +0.75  827 |   -8.01 2315 |  Lafayette
2144  Bukky Oboye               =  -0.76      189  |   +0.65 1028 |   -1.41 2907 |   +7.25  931 |  Auburn
2145  Leopold Levillain         =  -0.76       91  |   -0.75 2396 |   -0.02 1653 |   -8.79 2378 |  New Mexico St.
2146  Isaiah Manning            =  -0.76      177  |   -1.03 2638 |   +0.27 1322 |   -9.68 2453 |  Western Caro.
2147  Jerry Guerrero            =  -0.77      137  |   +0.41 1251 |   -1.17 2765 |  -13.86 2761 |  Canisius
2148  Donovan Rakotonanahary    =  -0.77      211  |   -0.38 2038 |   -0.39 2054 |   -6.91 2206 |  Northern Ky.
2149  Ethan Simmon              =  -0.77      179  |   -1.85 3057 |   +1.08  557 |   +0.92 1471 |  Stony Brook
2150  Jayden Teat               =  -0.77      265  |   -0.37 2032 |   -0.39 2062 |  -10.70 2549 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  JJ Chaikovsky             =  -0.77      124  |   -0.26 1930 |   -0.50 2184 |   -9.21 2411 |  Long Beach St.
2152  Chase Konieczny           =  -0.77      335  |   +0.80  877 |   -1.57 2981 |   -3.31 1865 |  FGCU
2153  George Natsvlishvili      =  -0.77      221  |   +0.32 1346 |   -1.09 2711 |   -9.51 2440 |  Winthrop
2154  Ethan Sage                =  -0.77      203  |   +0.02 1665 |   -0.79 2464 |   -1.62 1707 |  Belmont
2155  Adrian Shackleton         =  -0.77      198  |   -0.70 2346 |   -0.07 1709 |   -4.83 2016 |  Tarleton St.
2156  Zyree Collins             =  -0.77      335  |   -0.99 2611 |   +0.22 1382 |   -7.75 2293 |  Austin Peay
2157  Cole McCormick            =  -0.77      212  |   +0.30 1363 |   -1.07 2703 |   -7.98 2312 |  Central Ark.
2158  Martin Minarovjech        =  -0.77       93  |   -0.60 2264 |   -0.17 1823 |   -3.75 1920 |  Lamar University
2159  Kellen Hampton            =  -0.78       93  |   +0.02 1659 |   -0.80 2470 |   -2.36 1775 |  Hawaii
2160  Bishop Boswell            =  -0.78      218  |   -0.65 2312 |   -0.13 1775 |   -0.71 1623 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Michael Parrotta          =  -0.78      131  |   -0.88 2518 |   +0.10 1509 |   -7.02 2214 |  Quinnipiac
2162  Amare Hereford            =  -0.78      357  |   +0.30 1358 |   -1.08 2709 |  -13.11 2720 |  Milwaukee
2163  Aaron Gutman              =  -0.78      265  |   -0.67 2325 |   -0.12 1761 |   -2.83 1817 |  Evansville
2164  Dani Pounds               =  -0.79      171  |   -1.50 2927 |   +0.72  858 |   -9.28 2417 |  Louisiana
2165  LJ Wells                  =  -0.79       97  |   -0.08 1760 |   -0.71 2387 |   -2.34 1771 |  Louisville
2166  Jaxon Richardson          =  -0.79      161  |   -0.14 1819 |   -0.64 2319 |   -1.82 1723 |  Alabama
2167  Donovan Hunter            =  -0.79      174  |   -0.35 2008 |   -0.43 2104 |  -10.59 2532 |  Southern Ind.
2168  Ryder Bradley             =  -0.79      329  |   +0.45 1214 |   -1.23 2799 |  -15.34 2836 |  Oakland
2169  Isaiah Buckley            =  -0.79      121  |   -0.91 2545 |   +0.13 1485 |  -15.54 2845 |  N.C. Central
2170  Brandon Stores Jr.        =  -0.79      286  |   -1.32 2819 |   +0.53 1039 |  -11.57 2612 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Ray Cuevas                =  -0.79      208  |   -2.16 3129 |   +1.37  380 |   -4.91 2026 |  Brown
2172  David Bolden              =  -0.79      453  |   -1.32 2821 |   +0.52 1043 |  -10.85 2567 |  NJIT
2173  Filip Radaković           =  -0.80      107  |   -0.67 2322 |   -0.13 1779 |   -2.86 1819 |  Lamar University
2174  Grant Stubblefield        =  -0.80      275  |   -0.73 2371 |   -0.07 1714 |   -9.31 2422 |  Omaha
2175  Travis Torain             =  -0.80      288  |   +0.51 1148 |   -1.31 2844 |   -8.48 2352 |  FDU
2176  Davion Cunningham         =  -0.80      119  |   +0.11 1566 |   -0.91 2573 |  -10.64 2540 |  Morehead St.
2177  Lance Carr                =  -0.80      251  |   -1.65 2997 |   +0.85  739 |  -15.27 2833 |  ULM
2178  Lureon Walker             =  -0.80      102  |   -0.99 2603 |   +0.18 1425 |  -13.73 2751 |  Monmouth
2179  Matt Mbole                =  -0.81       94  |   -1.35 2837 |   +0.54 1016 |   -3.40 1873 |  UAB
2180  Nick Coval                =  -0.81      111  |   -1.57 2968 |   +0.76  805 |   +2.55 1330 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Mike Price                =  -0.81      302  |   +0.21 1461 |   -1.03 2667 |  -12.62 2686 |  Chicago St.
2182  Carey Booth               =  -0.82      351  |   +0.25 1413 |   -1.07 2698 |   -0.33 1590 |  Colorado St.
2183  Misha Bednostin           =  -0.82      110  |   -0.82 2460 |   -0.00 1634 |   -9.74 2458 |  Lafayette
2184  Justin Burns              =  -0.82      143  |   -0.52 2187 |   -0.30 1957 |   +0.43 1529 |  Drake
2185  Etienne Strothers         =  -0.82      251  |   -0.94 2568 |   +0.12 1491 |   -9.24 2413 |  Hampton
2186  Cole Scherer              =  -0.82      243  |   -1.14 2709 |   +0.32 1266 |  -11.71 2623 |  Eastern Wash.
2187  Hassan Koureissi          =  -0.82      188  |   -1.70 3015 |   +0.88  724 |   +0.61 1501 |  Fordham
2188  Trevor Best               =  -0.82      313  |   -0.80 2440 |   -0.03 1659 |   -1.41 1688 |  East Carolina
2189  Josiah Sabino             =  -0.82      337  |   -0.23 1903 |   -0.59 2278 |   -5.57 2084 |  Manhattan
2190  Kilian Brockhoff          =  -0.83      128  |   -0.86 2505 |   +0.04 1574 |   -3.77 1922 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Bennett Basich            =  -0.83      165  |   -1.21 2752 |   +0.38 1185 |   -2.68 1806 |  NIU
2192  Thomas Batties II         =  -0.83      289  |   -1.65 3000 |   +0.83  760 |   -9.28 2418 |  Harvard
2193  Sherman Weatherspoon IV   =  -0.83      132  |   -1.15 2717 |   +0.32 1262 |   -3.94 1936 |  Utah Valley
2194  Mihailo Stijovic          =  -0.83       94  |   -1.38 2853 |   +0.55 1003 |  -19.86 3008 |  Florida A&M
2195  Xavier Thomas             =  -0.83      272  |   -2.00 3101 |   +1.17  489 |   -9.26 2414 |  Saint Peter's
2196  Mateen Rafiq              =  -0.83      219  |   -0.23 1898 |   -0.60 2286 |   -0.63 1619 |  Cornell
2197  Chace Watley              =  -0.83      314  |   +0.18 1497 |   -1.01 2652 |   -7.33 2255 |  Wofford
2198  De'Vion Lavergne          =  -0.83      257  |   -1.18 2738 |   +0.35 1225 |   -7.62 2280 |  Louisiana
2199  Anderson Diaz             =  -0.83      172  |   -0.50 2170 |   -0.33 1987 |   -2.60 1801 |  Alabama
2200  Kayden Allen              =  -0.84      141  |   +0.36 1292 |   -1.20 2780 |   -1.83 1725 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Rickey Bradley            =  -0.84      281  |   -0.79 2433 |   -0.05 1676 |   -1.73 1719 |  VMI
2202  Bo Aldridge               =  -0.84      272  |   +0.06 1616 |   -0.90 2564 |  -10.10 2489 |  East Texas A&M
2203  Jake Blackburn            =  -0.84      115  |   -0.45 2113 |   -0.39 2063 |   -5.62 2096 |  Binghamton
2204  Elijah Hayeems            =  -0.84       92  |   -1.41 2870 |   +0.57  981 |   -8.45 2349 |  Bryant
2205  Bobby Crawford Jr         =  -0.84      181  |   -0.38 2037 |   -0.47 2140 |   -6.61 2183 |  UTRGV
2206  Chris Mubiru              =  -0.84      222  |   +0.82  854 |   -1.66 3017 |   -0.08 1574 |  Houston Christian
2207  Mike Williams III         =  -0.85      100  |   -0.95 2574 |   +0.10 1510 |   -0.42 1597 |  Tulsa
2208  Ray Adams                 =  -0.85      118  |   +0.14 1542 |   -0.98 2632 |   +3.84 1233 |  Seattle U
2209  Justin Menard             =  -0.85      237  |   -0.14 1813 |   -0.71 2386 |   -1.20 1662 |  Colorado St.
2210  Donovan Oday              =  -0.85      306  |   +0.99  705 |   -1.84 3073 |   -5.29 2060 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Deke Thompson             =  -0.85      271  |   -0.58 2247 |   -0.27 1927 |  -10.91 2571 |  Omaha
2212  Jaylen Jones              =  -0.85      163  |   +0.68  998 |   -1.53 2962 |  -14.31 2786 |  Bethune-Cookman
2213  Alessandro Perotti        =  -0.85      189  |   -1.16 2721 |   +0.30 1283 |   -8.68 2369 |  USC Upstate
2214  David Jevtic              =  -0.85      262  |   +0.47 1188 |   -1.32 2853 |   -8.91 2394 |  FDU
2215  Eze Wali                  =  -0.86      229  |   +0.04 1633 |   -0.90 2559 |   -6.53 2178 |  West Florida
2216  KJ Torbert                =  -0.86       97  |   +0.90  801 |   -1.75 3046 |   -6.20 2149 |  Bowling Green
2217  Jalen Haynes              =  -0.86      152  |   -0.24 1914 |   -0.62 2294 |   -0.11 1579 |  Dayton
2218  Shamiere Green            =  -0.86      269  |   -1.39 2862 |   +0.53 1027 |   -6.85 2202 |  Lindenwood
2219  Sami Pissis               =  -0.86      258  |   +0.05 1622 |   -0.91 2574 |   -6.41 2171 |  Alabama A&M
2220  Joseph Hunter             =  -0.86      134  |   -0.06 1740 |   -0.80 2473 |  -21.13 3043 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Kelvin Odih               =  -0.86      169  |   -0.53 2196 |   -0.34 1998 |   -0.36 1593 |  Fordham
2222  Patrick Tivnan Jr.        =  -0.87      147  |   -0.29 1959 |   -0.57 2251 |   -2.69 1807 |  Dartmouth
2223  Oswin Erhunmwunse         =  -0.87      150  |   -0.61 2273 |   -0.25 1902 |   +3.36 1265 |  Creighton
2224  Ore Odutayo               =  -0.87      286  |   -1.16 2725 |   +0.29 1297 |   -1.95 1733 |  Iona
2225  Abdou Toure               =  -0.87      125  |   -0.22 1893 |   -0.64 2321 |   +8.49  830 |  Arkansas
2226  Jaden Newell              =  -0.87      116  |   +0.54 1111 |   -1.41 2905 |  -18.11 2950 |  Jacksonville
2227  Deuce Drake               =  -0.87      122  |   +0.51 1140 |   -1.38 2890 |   -5.66 2100 |  Temple
2228  Jaylen Robinson           =  -0.87      266  |   +0.17 1506 |   -1.04 2677 |   -3.61 1904 |  Sacred Heart
2229  Kole Grandison            =  -0.88       91  |   -0.21 1887 |   -0.66 2340 |   +5.60 1056 |  Texas St.
2230  Robert Jennings           =  -0.88      132  |   -1.21 2755 |   +0.33 1240 |   +0.28 1548 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Ian Imegwu                =  -0.88      110  |   -0.41 2076 |   -0.47 2149 |   -3.58 1898 |  Cornell
2232  Dalen Davis               =  -0.89      152  |   -1.52 2939 |   +0.63  922 |   -5.54 2082 |  Princeton
2233  Najimi George             =  -0.89      113  |   -0.50 2164 |   -0.39 2050 |   -7.27 2244 |  Samford
2234  Jaiden Haynes             =  -0.89      356  |   -0.50 2167 |   -0.39 2052 |   -6.69 2193 |  Youngstown St.
2235  Julius Clark              =  -0.89      122  |   -1.30 2813 |   +0.41 1148 |  -12.18 2654 |  North Ala.
2236  Alec Squires              =  -0.89      171  |   -0.31 1974 |   -0.58 2261 |   +1.12 1455 |  South Dakota St.
2237  Regimantas Ciunys         =  -0.89      122  |   -1.48 2916 |   +0.59  961 |  -11.85 2637 |  UMBC
2238  Jack Whitbourn            =  -0.89      216  |   +0.11 1570 |   -1.00 2646 |   +1.42 1429 |  Fordham
2239  Jackson Crawford          =  -0.89      312  |   -0.19 1871 |   -0.70 2380 |   -3.43 1876 |  Charleston So.
2240  Jose Roberto Tanchyn      =  -0.89      201  |   -1.39 2855 |   +0.49 1072 |   +0.60 1502 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Brady Shoulders           =  -0.89      343  |   -0.26 1927 |   -0.63 2309 |   -9.96 2484 |  Mercer
2242  Jordan Clark              =  -0.90      245  |   -1.43 2881 |   +0.53 1029 |  -11.78 2630 |  Montana
2243  Christopher Parker        =  -0.90      175  |   -1.97 3097 |   +1.08  561 |   -8.22 2340 |  South Carolina St.
2244  Kosy Akametu              =  -0.90      124  |   -0.73 2369 |   -0.17 1825 |   -9.37 2426 |  Iona
2245  Anthony Parker            =  -0.90      334  |   -1.14 2711 |   +0.24 1351 |   -5.70 2107 |  Delaware St.
2246  Mikhail Dulkay            =  -0.90      177  |   -1.39 2858 |   +0.49 1083 |   -9.35 2424 |  Louisiana
2247  Kyler D'Augustino         =  -0.91      129  |   -0.85 2486 |   -0.06 1695 |   -2.57 1796 |  Ohio
2248  Braden Housley            =  -0.91      242  |   -0.14 1811 |   -0.77 2445 |   -3.62 1906 |  Utah Valley
2249  Nehemiah Turner           =  -0.91      139  |   -0.79 2436 |   -0.11 1757 |  -13.51 2738 |  Jacksonville
2250  Josh Ojianwuna            =  -0.91      114  |   +0.04 1635 |   -0.95 2607 |   +1.20 1451 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Delang Muon               =  -0.91      235  |   -0.64 2301 |   -0.27 1922 |   +2.47 1337 |  Arkansas St.
2252  Sam Donald                =  -0.91      355  |   +0.67 1007 |   -1.58 2989 |   -8.13 2327 |  Bellarmine
2253  Hudson Ward               =  -0.91      236  |   +0.58 1072 |   -1.50 2946 |   -5.31 2061 |  Idaho
2254  Demari Williams           =  -0.91      107  |   +0.12 1558 |   -1.03 2670 |   -8.49 2353 |  UTSA
2255  Dylan Sanders             =  -0.91      209  |   -0.02 1702 |   -0.90 2555 |  -14.26 2783 |  Southern Utah
2256  Roi Behar                 =  -0.91      274  |   -1.07 2668 |   +0.16 1449 |   -8.77 2376 |  Bryant
2257  Isaac Taveras             =  -0.92      310  |   -1.89 3075 |   +0.97  635 |   -6.34 2166 |  Southern Miss.
2258  Babacar Sane              =  -0.92      135  |   -0.26 1926 |   -0.66 2337 |   +5.40 1079 |  St. John's (NY)
2259  Alessio Calamita          =  -0.92      155  |   -0.94 2567 |   +0.02 1614 |   -6.17 2148 |  Indiana St.
2260  Darius Carr               =  -0.92      122  |   -0.76 2406 |   -0.16 1811 |  -10.15 2497 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Belal El Shakery          =  -0.93      135  |   +0.13 1545 |   -1.06 2691 |  -19.35 2992 |  Oakland
2262  Gabrielius Jokubauskas    =  -0.93      162  |   +0.18 1489 |   -1.11 2734 |   -9.67 2450 |  Northern Ky.
2263  David Wilson              =  -0.93      165  |   -0.65 2309 |   -0.28 1937 |   -9.64 2446 |  SIUE
2264  Matheo Coffi              =  -0.93      339  |   -0.80 2444 |   -0.13 1783 |  -10.85 2568 |  NJIT
2265  Kenneth Francis Jr.       =  -0.94      111  |   +0.33 1326 |   -1.27 2827 |   -5.96 2136 |  Brown
2266  Stefan Marjanovic         =  -0.94      122  |   -1.14 2714 |   +0.21 1401 |  -13.79 2755 |  Monmouth
2267  AJ Patterson              =  -0.94      145  |   -0.48 2144 |   -0.45 2123 |   -6.63 2187 |  Air Force
2268  Kerrington Kiel           =  -0.94      297  |   -0.21 1884 |   -0.73 2409 |   -6.30 2162 |  Troy
2269  Ras Elijah Godbolt        =  -0.94      129  |   -1.26 2779 |   +0.32 1263 |  -12.45 2673 |  FDU
2270  Darryl Simmons II         =  -0.94       99  |   -0.48 2139 |   -0.46 2129 |   +0.04 1562 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Pedro Santos              =  -0.94      244  |   -0.52 2184 |   -0.43 2094 |  -10.52 2528 |  UAlbany
2272  EJ Mosley                 =  -0.94      270  |   -0.11 1785 |   -0.83 2495 |   -5.68 2105 |  Purdue Fort Wayne
2273  Luke Flynn                =  -0.94      173  |   -0.07 1748 |   -0.87 2533 |  -12.28 2662 |  Wofford
2274  Neo Avdalas               =  -0.94      100  |   -0.19 1868 |   -0.75 2429 |   +2.31 1350 |  North Carolina
2275  Yohandry Ortiz            =  -0.94      147  |   -0.01 1690 |   -0.94 2595 |  -14.63 2803 |  LSU New Orleans
2276  Colin Smith               =  -0.95      185  |   -1.24 2768 |   +0.29 1304 |   -5.63 2098 |  Northwestern
2277  Caden Diggs               =  -0.95      107  |   +0.28 1384 |   -1.23 2797 |  -10.84 2566 |  Troy
2278  Rashaan Mbemba            =  -0.96      182  |   -0.39 2048 |   -0.57 2245 |   -3.52 1890 |  Colorado St.
2279  TJ.COPE                   =  -0.96      211  |   -1.06 2660 |   +0.10 1511 |   -6.82 2198 |  Tarleton St.
2280  Ty Davis                  =  -0.96      241  |   +0.51 1142 |   -1.48 2941 |   -4.91 2027 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Matthew Hampton           =  -0.96      289  |   -0.41 2067 |   -0.56 2235 |   +1.62 1419 |  Chattanooga
2282  Vernon Collins Jr.        =  -0.97      127  |   -1.57 2967 |   +0.61  944 |  -12.61 2684 |  UNC Greensboro
2283  Dionjahe Thomas           =  -0.97      116  |   -0.68 2330 |   -0.29 1945 |  -12.78 2698 |  Northwestern St.
2284  Cam Cole                  =  -0.97      274  |   -1.69 3012 |   +0.72  849 |   -9.50 2438 |  Navy
2285  Ian Smikle                =  -0.97      132  |   +0.35 1313 |   -1.32 2850 |  -11.61 2615 |  UNI
2286  Casmir Chavis             =  -0.97      335  |   -1.92 3083 |   +0.94  664 |   -0.48 1606 |  North Texas
2287  Jordyn Kee                =  -0.97      114  |   -1.28 2794 |   +0.30 1284 |  -10.91 2570 |  Radford
2288  Augusto Cassia            =  -0.97      203  |   -1.85 3059 |   +0.87  725 |   +1.96 1384 |  UTEP
2289  Jalik Dunkley             =  -0.97      263  |   -0.68 2334 |   -0.30 1954 |  -10.19 2500 |  Robert Morris
2290  Rickey Paulding III       =  -0.98      105  |   -0.83 2471 |   -0.15 1796 |  -11.04 2582 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Dwayne Wimbley, Jr.       =  -0.98      333  |   -1.51 2932 |   +0.53 1035 |   -2.35 1774 |  Massachusetts
2292  Karon Boyd                =  -0.98      339  |   -0.62 2277 |   -0.36 2024 |   -8.66 2366 |  Mercer
2293  Jaylan Ouwinga            =  -0.98      377  |   -0.54 2209 |   -0.44 2118 |   -3.59 1902 |  Toledo
2294  David Simon               =  -0.98      138  |   -0.66 2317 |   -0.33 1978 |  -16.86 2908 |  West Ga.
2295  Jovani Ruff               =  -0.99      140  |   -1.82 3049 |   +0.83  755 |   -1.17 1658 |  California
2296  KJ Garris Jr              =  -0.99      237  |   -0.18 1855 |   -0.81 2481 |  -12.81 2699 |  Robert Morris
2297  Jaevian Alston            =  -0.99      108  |   -0.35 2004 |   -0.64 2320 |  -10.68 2548 |  Coastal Carolina
2298  Alex Constanza            =  -0.99      164  |   +0.24 1426 |   -1.23 2795 |   -1.28 1670 |  Pepperdine
2299  James Graham              =  -0.99      267  |   -0.65 2314 |   -0.34 1995 |   -6.88 2204 |  Alabama A&M
2300  Justin Payne              =  -0.99      107  |   -1.11 2695 |   +0.12 1492 |  -16.50 2894 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Evan Haywood              =  -0.99      311  |   +0.42 1237 |   -1.42 2910 |   +0.89 1476 |  Pepperdine
2302  Gabe Cupps                =  -0.99      233  |   -0.25 1919 |   -0.74 2417 |   +2.00 1377 |  UIC
2303  Chiante Tramble           =  -1.00      108  |   +0.04 1634 |   -1.04 2676 |  -11.72 2624 |  Northern Colo.
2304  John Squire               =  -1.00      290  |   -0.58 2249 |   -0.42 2084 |   -5.12 2045 |  New Hampshire
2305  Tristan Gross             =  -1.01      300  |   -1.20 2747 |   +0.19 1414 |   -7.60 2278 |  Radford
2306  Cameron Love              =  -1.01      136  |   +0.09 1590 |   -1.10 2721 |   -2.38 1779 |  Kansas City
2307  Sentinel Moore            =  -1.01      212  |   -0.81 2453 |   -0.20 1851 |   -6.63 2188 |  Campbell
2308  Teshaun Steele            =  -1.01      311  |   -1.47 2905 |   +0.46 1107 |   -6.33 2165 |  New Haven
2309  Johann Pautsch            =  -1.01      153  |   -0.07 1753 |   -0.94 2596 |  -10.36 2520 |  Southern Ind.
2310  DJ Shine                  =  -1.01      275  |   -0.77 2411 |   -0.24 1892 |   -7.12 2224 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Jaquan Johnson            =  -1.01      183  |   -0.09 1775 |   -0.92 2578 |   +6.21 1002 |  Iowa St.
2312  Da'Mori Lytch             =  -1.01      168  |   -0.30 1962 |   -0.72 2392 |   -4.67 2009 |  App State
2313  Bencao Vungo              =  -1.01      329  |   -0.88 2517 |   -0.14 1784 |  -17.88 2943 |  Texas Southern
2314  Colby Garland             =  -1.02      308  |   -0.54 2214 |   -0.47 2152 |   -1.94 1730 |  Georgia Tech
2315  AT Manyuon                =  -1.02      173  |   -1.31 2817 |   +0.29 1308 |  -21.04 3041 |  Jackson St.
2316  Junseok Yeo               =  -1.02      226  |   -1.81 3047 |   +0.79  784 |   +6.75  962 |  Seattle U
2317  Cian Medley               =  -1.02      373  |   -0.72 2367 |   -0.30 1959 |   -1.51 1695 |  East Carolina
2318  Mekhi Connor              =  -1.02      203  |   -1.31 2818 |   +0.29 1303 |  -15.96 2862 |  UIW
2319  Bobby Cannon              =  -1.03      191  |   -0.89 2529 |   -0.13 1782 |  -24.56 3115 |  Alcorn
2320  Tyler Mrus                =  -1.03      270  |   -0.13 1798 |   -0.90 2565 |   -6.97 2212 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Mason Watkins             =  -1.03      279  |   -1.59 2980 |   +0.56  997 |   -8.45 2350 |  North Florida
2322  Andrew Alia               =  -1.03      283  |   +0.22 1457 |   -1.25 2812 |   -1.33 1678 |  Drake
2323  Todd Jones Jr.            =  -1.03      113  |   -0.61 2269 |   -0.43 2096 |   -9.19 2408 |  Louisiana
2324  Jackson Furman            =  -1.04      272  |   -0.52 2186 |   -0.52 2199 |  -12.35 2668 |  Southeastern La.
2325  Jordan Brathwaite         =  -1.04      296  |   -0.86 2506 |   -0.17 1819 |   -8.63 2365 |  Yale
2326  Khalon Hudson             =  -1.04      112  |   -0.62 2283 |   -0.42 2083 |  -12.48 2676 |  Presbyterian
2327  Isaiah Kalala             =  -1.04      109  |   -1.43 2878 |   +0.39 1166 |   -9.19 2406 |  Longwood
2328  Dan Mukuna                =  -1.04      221  |   -0.85 2487 |   -0.19 1844 |   -9.64 2448 |  A&M-Corpus Christi
2329  RJ Taylor                 =  -1.04      275  |   +0.09 1592 |   -1.13 2743 |  -16.91 2911 |  Oakland
2330  Nasir Mann                =  -1.04      483  |   +1.29  527 |   -2.33 3164 |   -5.49 2075 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  JR Jacobs                 =  -1.04      274  |   -0.27 1934 |   -0.77 2446 |   -8.90 2391 |  FDU
2332  Peter Da Cruz             =  -1.04      155  |   -1.12 2697 |   +0.08 1541 |  -13.90 2767 |  Hampton
2333  Jaden Slaughter           =  -1.05      264  |   -0.29 1955 |   -0.76 2433 |   -5.81 2123 |  Sacred Heart
2334  Jayshayne Woodard         =  -1.05      116  |   -0.39 2053 |   -0.65 2329 |   -6.63 2186 |  East Carolina
2335  Jacob Furphy              =  -1.05      119  |   -0.40 2063 |   -0.65 2323 |   +0.51 1512 |  Boston College
2336  SAM.SIMMONS               =  -1.05      116  |   -0.16 1834 |   -0.90 2554 |   -5.45 2071 |  Richmond
2337  Robert Davis Jr.          =  -1.05      261  |   +0.11 1562 |   -1.17 2762 |   -8.19 2335 |  Troy
2338  Chris Komin               =  -1.06      312  |   +0.77  897 |   -1.83 3064 |  -10.76 2555 |  Northern Ariz.
2339  Narit Chotikavanic        =  -1.06      254  |   -0.27 1935 |   -0.78 2459 |   -0.60 1617 |  SFA
2340  Carson Vis                =  -1.06      317  |   +0.16 1510 |   -1.22 2788 |   -8.71 2371 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Thomas Allard             =  -1.06      313  |   +0.51 1150 |   -1.57 2982 |   +1.74 1406 |  Penn St.
2342  Jamese Jordan             =  -1.06      149  |   -0.95 2573 |   -0.11 1758 |  -16.08 2870 |  Norfolk St.
2343  Drew Steffe               =  -1.06      300  |   -0.41 2071 |   -0.65 2326 |   -6.60 2182 |  Buffalo
2344  Kaidon Rayfield           =  -1.06      146  |   -1.29 2802 |   +0.23 1373 |  -12.29 2665 |  Northern Colo.
2345  Jayden Cooper             =  -1.06      186  |   -1.85 3065 |   +0.79  779 |   -4.52 1989 |  ETSU
2346  Raúl Villar               =  -1.06      267  |   +0.08 1601 |   -1.14 2747 |   -7.22 2236 |  Elon
2347  Brandon Hardy             =  -1.06      286  |   -0.30 1971 |   -0.76 2436 |   -5.81 2124 |  Grambling
2348  Caleb Walker              =  -1.07      346  |   +0.02 1666 |   -1.08 2710 |   -3.71 1913 |  Air Force
2349  Mohamed Diakite           =  -1.07      328  |   +0.43 1223 |   -1.50 2949 |   -9.76 2461 |  East Texas A&M
2350  Jeremiah Quigley          =  -1.07      326  |   -0.49 2160 |   -0.57 2259 |   -3.98 1940 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Gerlouis Tokody           =  -1.07      105  |   -1.30 2812 |   +0.23 1370 |  -26.08 3139 |  UMES
2352  Yesan Warren              =  -1.07      137  |   -1.16 2720 |   +0.08 1534 |   -9.38 2429 |  Southern Ind.
2353  Tomas Valentiny           =  -1.07      113  |   -1.30 2815 |   +0.23 1367 |   -1.06 1649 |  Stony Brook
2354  Eric Mejia                =  -1.07      126  |   -0.84 2480 |   -0.24 1885 |   -6.97 2211 |  Fairfield
2355  Niko Abusara              =  -1.07      183  |   +0.09 1593 |   -1.16 2757 |   -7.37 2260 |  Dartmouth
2356  Rich Barron               =  -1.08      151  |   -0.84 2478 |   -0.24 1895 |   -9.37 2427 |  Toledo
2357  Tarris Bouie              =  -1.08      100  |   -0.88 2516 |   -0.20 1855 |   -2.01 1740 |  Alabama
2358  Jae'Coby Osborne          =  -1.08      299  |   -0.85 2491 |   -0.23 1875 |   -7.89 2303 |  New Mexico St.
2359  Ismail Habib              =  -1.08      334  |   -0.75 2400 |   -0.33 1983 |  -16.07 2867 |  UIW
2360  Ryan Bewley               =  -1.08      195  |   -1.09 2677 |   +0.01 1626 |  -14.79 2810 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Lenni Kunzewitsch         =  -1.08      201  |   +0.92  778 |   -2.00 3122 |   -3.59 1901 |  South Alabama
2362  Clayton Mpiana            =  -1.08      163  |   -0.61 2275 |   -0.47 2146 |  -14.92 2817 |  Montana
2363  Miles Mitchell            =  -1.08      106  |   -1.87 3069 |   +0.78  791 |  -16.62 2899 |  Norfolk St.
2364  Seifeldin Hendawy         =  -1.08      336  |   -0.01 1700 |   -1.07 2700 |  -10.61 2537 |  Winthrop
2365  Delyle Williams           =  -1.09      177  |   -0.37 2028 |   -0.72 2391 |  -18.24 2953 |  Jackson St.
2366  Cameron Brown             =  -1.09      128  |   -0.52 2189 |   -0.57 2244 |  -10.35 2519 |  Little Rock
2367  Ethan Greenberg           =  -1.09      178  |   +0.38 1284 |   -1.46 2936 |   -5.73 2113 |  Air Force
2368  Noah Shelby               =  -1.09      278  |   +0.55 1106 |   -1.63 3000 |   -5.18 2052 |  UT Arlington
2369  Cade Orness               =  -1.09      147  |   -1.82 3048 |   +0.73  843 |  -11.11 2587 |  Mount St. Mary's
2370  Farouk Muntari            =  -1.09       94  |   -2.10 3121 |   +1.00  609 |   -8.68 2368 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Alex Cotton               =  -1.09      261  |   -1.42 2875 |   +0.33 1242 |   -4.53 1991 |  Howard
2372  Mathok Majok              =  -1.09      128  |   -0.49 2154 |   -0.60 2288 |   -9.22 2412 |  Charleston So.
2373  David Simonovic           =  -1.10      202  |   +0.11 1567 |   -1.21 2782 |   -6.21 2151 |  Drexel
2374  MJ Russell                =  -1.10      211  |   -0.62 2279 |   -0.48 2157 |   -2.39 1780 |  SFA
2375  Ronald Jessamy            =  -1.10      150  |   -0.71 2354 |   -0.39 2060 |   +5.87 1029 |  Texas St.
2376  Anthony Finkley           =  -1.10      267  |   -0.59 2256 |   -0.51 2191 |   -4.85 2018 |  La Salle
2377  Josh Townley-Thomas       =  -1.10      185  |   -0.53 2205 |   -0.57 2247 |   -6.78 2195 |  South Dakota
2378  Cooper Kesler             =  -1.11      325  |   -0.42 2086 |   -0.68 2363 |   -5.55 2083 |  Lafayette
2379  Adrian Petkovic           =  -1.11      123  |   -0.99 2610 |   -0.12 1763 |   -6.81 2196 |  Drexel
2380  Andre Wright Jr.          =  -1.11      372  |   -0.39 2051 |   -0.72 2390 |   -5.61 2095 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Chris Walker              =  -1.11      306  |   -1.05 2653 |   -0.06 1687 |  -15.01 2823 |  Norfolk St.
2382  Vince Dawson III          =  -1.12      281  |   +0.32 1336 |   -1.44 2925 |  -10.23 2504 |  Morehead St.
2383  Phoenix Gill              =  -1.12      214  |   -1.45 2896 |   +0.34 1233 |   -5.04 2038 |  Northwestern
2384  Rashawn Inglemon          =  -1.12      383  |   +1.24  558 |   -2.36 3169 |   -4.83 2015 |  Campbell
2385  Melian Martinez           =  -1.12       90  |   -0.62 2281 |   -0.50 2178 |  -21.45 3052 |  Bethune-Cookman
2386  Eli DeLaurier             =  -1.12      160  |   -0.13 1805 |   -0.99 2638 |   -5.06 2043 |  East Carolina
2387  Rashaad Williams          =  -1.12      240  |   -0.59 2253 |   -0.53 2217 |   -3.49 1886 |  Ga. Southern
2388  David Fuchs               =  -1.12      195  |   -0.78 2426 |   -0.34 1994 |   -3.29 1863 |  Clemson
2389  Stef van Bussel           =  -1.12      211  |   -0.55 2219 |   -0.57 2254 |   -5.96 2137 |  South Dakota
2390  Kevin de Kovachich        =  -1.13       99  |   -1.06 2663 |   -0.06 1699 |   -9.71 2456 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  RChaun King               =  -1.13      150  |   -0.80 2447 |   -0.32 1976 |  -24.33 3109 |  Southern U.
2392  Brandin Cummings          =  -1.13      142  |   +0.30 1357 |   -1.43 2916 |   -7.25 2241 |  Memphis
2393  Josiah Lawson             =  -1.13      206  |   -0.83 2476 |   -0.30 1955 |   -3.87 1930 |  Howard
2394  Carson Schwieger          =  -1.13      171  |   -0.77 2413 |   -0.36 2020 |   -1.67 1711 |  Tulane
2395  Treyvon Maddox            =  -1.14      129  |   -1.27 2789 |   +0.13 1480 |   -1.91 1727 |  UNCW
2396  Charles Barnes            =  -1.14      196  |   -0.51 2173 |   -0.63 2304 |  -10.52 2527 |  UNC Greensboro
2397  Kayden Fish               =  -1.14      124  |   -0.08 1762 |   -1.07 2696 |   -5.96 2135 |  Belmont
2398  Jack Smiley               =  -1.14      263  |   -0.40 2057 |   -0.75 2420 |   -3.44 1880 |  Belmont
2399  Jasiah Cannady            =  -1.14      291  |   -1.59 2979 |   +0.44 1124 |   -3.72 1914 |  UMass Lowell
2400  TRE.BLASSINGAME           =  -1.15      186  |   -0.77 2416 |   -0.37 2037 |   -9.68 2452 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Tim Walker                =  -1.15      210  |   -1.53 2947 |   +0.39 1175 |   -7.64 2283 |  New Haven
2402  Thomas Zorbas             =  -1.15      121  |   -0.84 2481 |   -0.31 1966 |  -13.10 2719 |  Oral Roberts
2403  Dennis Evans              =  -1.15      153  |   -0.94 2563 |   -0.21 1867 |   +6.40  982 |  Oregon St.
2404  Will Davies               =  -1.15      387  |   +1.04  665 |   -2.19 3147 |   -4.89 2023 |  Vermont
2405  Kaan Onat                 =  -1.15      173  |   -1.06 2656 |   -0.10 1738 |   -4.11 1953 |  UT Martin
2406  Ben Tweedy                =  -1.15      197  |   -0.79 2435 |   -0.36 2017 |   -8.35 2344 |  Manhattan
2407  Jack Riley                =  -1.15      311  |   -0.78 2419 |   -0.37 2038 |  -10.58 2531 |  Western Ill.
2408  Caleb Zhu                 =  -1.15      135  |   -1.19 2740 |   +0.04 1583 |   -9.28 2420 |  Elon
2409  Josh Holloway             =  -1.15      146  |   -0.65 2308 |   -0.50 2181 |   -7.76 2294 |  Memphis
2410  Eddrin Bronson            =  -1.16      198  |   -0.78 2424 |   -0.37 2033 |   -5.83 2127 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Tyler Thompson            =  -1.16      238  |   -0.98 2594 |   -0.18 1835 |  -12.28 2663 |  Montana
2412  Omer Mayer                =  -1.16      150  |   -1.86 3067 |   +0.71  871 |   -3.46 1882 |  Purdue
2413  Ralfs Rudusans            =  -1.16      107  |   -1.06 2658 |   -0.10 1743 |   -8.57 2360 |  Lehigh
2414  Maleek Arington           =  -1.16      178  |   -0.62 2280 |   -0.54 2224 |   +4.53 1156 |  Seattle U
2415  Deion Ware                =  -1.16      127  |   -0.14 1816 |   -1.02 2662 |  -13.86 2762 |  Louisiana
2416  Mike White                =  -1.17      198  |   +0.22 1451 |   -1.39 2893 |  -17.82 2941 |  ULM
2417  Parrish Edmond, Jr.       =  -1.17      188  |   +0.08 1597 |   -1.25 2813 |   -1.59 1703 |  Siena
2418  Aleix Sempere             =  -1.17      188  |   -0.48 2145 |   -0.68 2362 |  -16.67 2903 |  West Ga.
2419  Drew Haffner              =  -1.17      133  |   -0.42 2082 |   -0.75 2428 |   -8.79 2377 |  Abilene Christian
2420  Xander Alarie             =  -1.17      156  |   -1.39 2861 |   +0.22 1379 |   -7.07 2220 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Azmar Abdullah            =  -1.17      309  |   -0.58 2242 |   -0.60 2282 |   -1.78 1722 |  Boston U.
2422  Timeo Pons                =  -1.17      201  |   +0.57 1082 |   -1.74 3043 |   -7.93 2307 |  Abilene Christian
2423  Cam McDaniels             =  -1.18      186  |   -0.04 1721 |   -1.14 2746 |   +2.56 1328 |  UTEP
2424  Alec Anigbata             =  -1.18      311  |   -1.38 2851 |   +0.20 1403 |   -0.60 1616 |  Utah
2425  Jalyke Gaines-Wyatt       =  -1.18      398  |   -0.18 1861 |   -1.00 2641 |   -6.92 2207 |  Southern Miss.
2426  Makhi Myles               =  -1.18      157  |   +0.77  899 |   -1.95 3109 |  -22.99 3082 |  Stetson
2427  Samuele Miccoli           =  -1.18      307  |   -0.68 2331 |   -0.50 2180 |   -5.60 2091 |  Niagara
2428  Tanner Thomas             =  -1.18      288  |   -0.74 2385 |   -0.45 2120 |   -8.86 2384 |  Hofstra
2429  Travelle Bryson           =  -1.19      150  |   -0.43 2095 |   -0.75 2431 |  -12.63 2688 |  Western Caro.
2430  RJ Smith                  =  -1.19      173  |   -1.57 2969 |   +0.39 1180 |   -7.91 2305 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Taison Chatman            =  -1.19      260  |   -0.25 1915 |   -0.94 2599 |   -1.31 1675 |  Utah
2432  Hunter Te Ratana          =  -1.19      178  |   -1.20 2745 |   +0.01 1625 |  -18.45 2963 |  Mercyhurst
2433  Kellen Robinson           =  -1.19      127  |   -1.05 2644 |   -0.15 1793 |  -10.97 2577 |  Lindenwood
2434  Junior Sileu              =  -1.19       97  |   -1.07 2665 |   -0.13 1776 |  -18.91 2983 |  Nicholls
2435  Camaren Sparrow           =  -1.19      296  |   -1.57 2964 |   +0.37 1195 |  -15.66 2853 |  Coppin St.
2436  Uchenna Amene             =  -1.19       90  |   -0.94 2565 |   -0.26 1909 |  -13.32 2725 |  Central Mich.
2437  Lucas Sekasi              =  -1.20      341  |   -0.74 2390 |   -0.45 2122 |   -6.06 2142 |  Quinnipiac
2438  Alijah Curry              =  -1.20       89  |   -2.36 3156 |   +1.16  494 |  -13.79 2756 |  Jacksonville St.
2439  Kenyon Goodin             =  -1.20      327  |   -0.86 2502 |   -0.33 1989 |   -8.73 2373 |  Bellarmine
2440  Mateo Esmeraldo           =  -1.20      408  |   +0.20 1471 |   -1.40 2900 |   -9.89 2479 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Isaac Johnson             =  -1.20      145  |   -0.96 2585 |   -0.24 1888 |   -7.17 2230 |  Manhattan
2442  Harrison Pickett          =  -1.20      121  |   -1.61 2984 |   +0.41 1151 |  -34.93 3191 |  Ark.-Pine Bluff
2443  Truman Byrne              =  -1.20      253  |   +0.00 1678 |   -1.20 2781 |  -13.40 2731 |  Lipscomb
2444  JJ Gray                   =  -1.20      189  |   +0.25 1419 |   -1.45 2928 |  -11.36 2600 |  Long Beach St.
2445  Jordyn Buchanan           =  -1.20      185  |   -1.21 2754 |   +0.01 1621 |   -4.55 1995 |  East Carolina
2446  Quincy Allen              =  -1.20      262  |   +0.03 1653 |   -1.22 2793 |  -13.00 2709 |  Southeastern La.
2447  Max Langenfeld            =  -1.20      264  |   -0.13 1807 |   -1.07 2699 |   -3.30 1864 |  Evansville
2448  Kevin Kearney             =  -1.20      133  |   -0.36 2016 |   -0.84 2503 |  -12.88 2701 |  Manhattan
2449  Samu Adler                =  -1.20      241  |   -1.14 2710 |   -0.07 1702 |   +2.67 1324 |  Butler
2450  Oliver Spence             =  -1.20      126  |   -0.50 2168 |   -0.70 2382 |  -15.45 2840 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Zion Sensley              =  -1.20      377  |   -0.30 1970 |   -0.90 2561 |   -1.58 1701 |  LMU (CA)
2452  Bastien Rieber            =  -1.20      318  |   -0.19 1866 |   -1.02 2661 |   -6.41 2170 |  Niagara
2453  Ashton Walker             =  -1.21      309  |   -1.25 2774 |   +0.04 1572 |  -11.78 2631 |  Monmouth
2454  Shadrak Lasu              =  -1.21      147  |   -1.47 2906 |   +0.26 1333 |  -11.43 2605 |  Eastern Ky.
2455  Alexander Lesburt Jr.     =  -1.21      361  |   -0.87 2508 |   -0.34 1999 |   -5.59 2089 |  Merrimack
2456  Davis Kern                =  -1.21      254  |   +0.22 1448 |   -1.44 2922 |   +0.69 1494 |  South Dakota St.
2457  Dylan Rowe                =  -1.21      149  |   -0.11 1786 |   -1.10 2725 |  -10.28 2512 |  Missouri St.
2458  Ethan Duncan              =  -1.21      222  |   -0.43 2090 |   -0.79 2463 |   -5.91 2133 |  California Baptist
2459  Sean Blake                =  -1.22      278  |   -1.34 2835 |   +0.13 1484 |   -8.07 2322 |  Ball St.
2460  Kjay Bradley              =  -1.22      263  |   -0.70 2344 |   -0.51 2195 |   -0.91 1638 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Landyn Colyer             =  -1.22      208  |   -1.23 2765 |   +0.02 1615 |   -7.25 2242 |  Middle Tenn.
2462  Richie Rosa               =  -1.22      149  |   -1.32 2820 |   +0.10 1522 |  -18.46 2964 |  Rider
2463  Antoine Almuttar          =  -1.22      240  |   -0.49 2149 |   -0.74 2413 |  -11.14 2589 |  Northwestern St.
2464  Matthew Zobrist           =  -1.23      162  |   -0.40 2062 |   -0.82 2486 |   -5.52 2079 |  Belmont
2465  Yuto Yamanouchi-Williams  =  -1.23      147  |   -1.55 2957 |   +0.33 1245 |  -11.15 2591 |  Southern Ind.
2466  Manasseh Stackhouse       =  -1.23      220  |   -0.65 2315 |   -0.57 2256 |   -3.96 1937 |  IU Indy
2467  Redd Thompson Jr.         =  -1.23      371  |   -0.83 2470 |   -0.40 2067 |   -9.37 2428 |  Mount St. Mary's
2468  Sidi Gueye                =  -1.23      153  |   +0.51 1147 |   -1.74 3040 |   -1.83 1724 |  Santa Clara
2469  Kyle Marshall             =  -1.23      119  |   -0.81 2454 |   -0.43 2091 |  -17.38 2924 |  Bucknell
2470  Jaylen Curry              =  -1.24      266  |   -0.80 2442 |   -0.44 2117 |   +4.66 1146 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Caden Harris              =  -1.24      186  |   -0.41 2069 |   -0.83 2497 |  -15.99 2863 |  North Ala.
2472  Andre Mills               =  -1.24      228  |   -0.61 2270 |   -0.64 2315 |   +1.93 1391 |  Maryland
2473  Mark Brown                =  -1.24      263  |   +0.09 1594 |   -1.33 2863 |  -10.24 2507 |  Utah Tech
2474  Gage Howard               =  -1.25      144  |   -0.89 2530 |   -0.35 2009 |  -13.96 2771 |  Loyola Maryland
2475  Collin Kuhl               =  -1.25      194  |   +0.56 1094 |   -1.80 3058 |  -21.72 3058 |  Stetson
2476  Alex Doyle                =  -1.25      173  |   +0.11 1568 |   -1.36 2876 |  -21.02 3040 |  Stetson
2477  Mykolaus Ivanauskas       =  -1.25      125  |   -0.81 2455 |   -0.44 2114 |   -4.17 1963 |  NIU
2478  Xander Wedlow             =  -1.25      146  |   -1.47 2908 |   +0.22 1380 |  -18.91 2982 |  Texas Southern
2479  Isaiah Campbell-Finch     =  -1.25      137  |   -0.24 1912 |   -1.01 2654 |   -7.58 2277 |  Samford
2480  Nedas Cholevinskas        =  -1.25       90  |   -0.53 2207 |   -0.72 2394 |  -12.17 2653 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Trevion LaBeaux           =  -1.26      183  |   +0.13 1544 |   -1.39 2895 |   -3.51 1889 |  Western Ky.
2482  Carl Parrish              =  -1.26      330  |   -0.04 1724 |   -1.21 2784 |   -8.36 2345 |  Presbyterian
2483  Mobi Ikegwuruka           =  -1.26      163  |   -0.30 1963 |   -0.96 2613 |   -9.20 2409 |  Troy
2484  Tycen McDaniels           =  -1.26      205  |   -0.73 2379 |   -0.53 2206 |   -7.48 2267 |  UT Arlington
2485  Josh Akpovwa              =  -1.26      126  |   -1.58 2974 |   +0.33 1247 |  -24.81 3119 |  Texas Southern
2486  Kaleb Siler               =  -1.26      191  |   -1.39 2856 |   +0.12 1487 |   -7.11 2223 |  Middle Tenn.
2487  Dylan Godfrey             =  -1.27      243  |   -0.29 1950 |   -0.98 2631 |   -5.19 2053 |  Binghamton
2488  Steele Venters            =  -1.27      252  |   +0.53 1121 |   -1.79 3057 |   -0.40 1595 |  Washington
2489  Leo Beath                 =  -1.27      259  |   +0.04 1639 |   -1.31 2845 |   -8.06 2321 |  UC San Diego
2490  Hunter Vaughn             =  -1.27      175  |   -1.21 2753 |   -0.06 1696 |   -9.15 2404 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Taj Glover                =  -1.27       98  |   -0.89 2523 |   -0.38 2047 |  -15.57 2847 |  Sacramento St.
2492  Christian Henry           =  -1.27      195  |   -0.75 2401 |   -0.52 2198 |   -4.98 2035 |  Kent St.
2493  Jonny Jordan Jr.          =  -1.27      280  |   -0.61 2268 |   -0.67 2343 |  -11.13 2588 |  Omaha
2494  Treysen Eaglestaff        =  -1.28      200  |   -0.04 1717 |   -1.24 2809 |   -9.44 2436 |  UC San Diego
2495  Cameron Wallace           =  -1.28      262  |   -0.01 1699 |   -1.27 2824 |   -7.89 2304 |  Southern Miss.
2496  Zoumana Traore            =  -1.29      253  |   -2.82 3191 |   +1.54  284 |   -7.86 2302 |  New Haven
2497  Nasir Muhammad            =  -1.29      301  |   -1.25 2773 |   -0.04 1668 |   -4.38 1980 |  Delaware St.
2498  ArDarius Grayson          =  -1.29      270  |   +0.39 1272 |   -1.68 3022 |  -14.33 2788 |  Weber St.
2499  Sean Stewart              =  -1.29       95  |   -0.49 2157 |   -0.80 2469 |   -1.30 1674 |  Oregon
2500  Naas Cunningham           =  -1.29      253  |   -0.49 2156 |   -0.80 2472 |   -7.71 2288 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Lyndell Buckingham Jr.    =  -1.30      164  |   -0.18 1863 |   -1.11 2735 |  -17.94 2946 |  Jacksonville
2502  Aidan Braccia             =  -1.30      108  |   -0.76 2408 |   -0.53 2216 |   -4.16 1957 |  San Francisco
2503  Jordan Gabriel            =  -1.30      207  |   -1.03 2634 |   -0.28 1934 |   -5.02 2037 |  Marist
2504  Gavin Griffiths           =  -1.31      323  |   -0.18 1865 |   -1.12 2739 |   -3.48 1885 |  Temple
2505  Dalman Alexander          =  -1.31      212  |   -1.19 2739 |   -0.12 1771 |  -12.21 2657 |  Morehead St.
2506  Torrey Brooks Jr          =  -1.31      234  |   -0.43 2091 |   -0.88 2539 |  -11.00 2578 |  Monmouth
2507  Iverson King              =  -1.31      156  |   -0.33 1993 |   -0.98 2628 |  -10.85 2569 |  Presbyterian
2508  Isaiah Brown              =  -1.31      110  |   -0.08 1761 |   -1.24 2802 |  -16.01 2865 |  North Florida
2509  Bryan Ndjonga             =  -1.31      248  |   -0.80 2448 |   -0.51 2193 |   -0.48 1605 |  Stony Brook
2510  Andrej Shoshkikj          =  -1.32      206  |   -0.32 1986 |   -0.99 2639 |   +2.30 1353 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Aidan Losiewicz           =  -1.32      133  |   -0.16 1835 |   -1.16 2759 |  -10.23 2505 |  New Haven
2512  Rich Brisco               =  -1.33      290  |   -1.07 2669 |   -0.25 1904 |  -16.09 2872 |  Rider
2513  Daeshun Ruffin            =  -1.33      186  |   -1.92 3084 |   +0.59  959 |  -24.78 3118 |  Jackson St.
2514  Rokas Zilys               =  -1.34      185  |   -0.11 1783 |   -1.23 2796 |   -5.12 2046 |  VMI
2515  Bobby Montgomery Jr.      =  -1.34      213  |   -1.85 3058 |   +0.51 1060 |   -7.15 2227 |  Binghamton
2516  Isaiah Vick               =  -1.34      245  |   -1.65 2999 |   +0.31 1270 |  -10.61 2536 |  Northwestern St.
2517  Rylan Parsley             =  -1.34      118  |   -0.76 2403 |   -0.58 2270 |   -6.41 2172 |  Fresno St.
2518  Omer Hamama               =  -1.34      145  |   -0.62 2282 |   -0.72 2397 |  -12.38 2669 |  Eastern Ky.
2519  Fidel Rotta               =  -1.35      217  |   -0.25 1921 |   -1.09 2717 |   -8.85 2382 |  Niagara
2520  Chamberlain Burgess       =  -1.35      208  |   -1.44 2886 |   +0.09 1528 |  -14.23 2782 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Melvin Bell Jr.           =  -1.35      347  |   +0.51 1151 |   -1.86 3081 |   -9.28 2419 |  North Dakota St.
2522  Mazi Mosley               =  -1.35      323  |   -0.89 2522 |   -0.47 2141 |   -1.92 1729 |  LMU (CA)
2523  Evan Morton               =  -1.35      234  |   -0.79 2432 |   -0.56 2242 |  -11.79 2632 |  UMBC
2524  Erik Oliver-Bush          =  -1.36      264  |   -2.80 3188 |   +1.44  336 |   -6.85 2201 |  New Hampshire
2525  Dylan Anderson            =  -1.36      114  |   -0.72 2365 |   -0.64 2317 |  -20.02 3014 |  Northern Ariz.
2526  Sebastian Hartmann        =  -1.36      249  |   -0.91 2534 |   -0.45 2121 |   -3.25 1860 |  Kansas City
2527  Rashaad Davis             =  -1.36      288  |   +0.25 1414 |   -1.61 2994 |  -14.37 2792 |  Southern Utah
2528  Griffin Barrouk           =  -1.36      353  |   +1.07  650 |   -2.43 3179 |   -5.67 2102 |  Sacred Heart
2529  Abdou Yadd                =  -1.36      208  |   -0.44 2102 |   -0.92 2583 |   -8.86 2386 |  Sacred Heart
2530  Derek Edmond              =  -1.36      346  |   -1.77 3032 |   +0.41 1154 |   -9.01 2397 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Jinup Dobuol              =  -1.36      135  |   -1.82 3051 |   +0.46 1105 |  -15.73 2856 |  Monmouth
2532  Kam Sanders               =  -1.37      346  |   +0.46 1195 |   -1.83 3069 |   -4.53 1992 |  Air Force
2533  Wilguens Junior Exacte    =  -1.37      329  |   -0.89 2526 |   -0.48 2153 |  -10.48 2525 |  Mount St. Mary's
2534  DeAndre Lewis             =  -1.37      162  |   -0.64 2297 |   -0.73 2406 |   -9.35 2423 |  Purdue Fort Wayne
2535  Devin Brown               =  -1.37      137  |   -1.57 2966 |   +0.20 1404 |  -13.13 2723 |  Alabama A&M
2536  SIMMMARTEN.SAADI          =  -1.37      131  |   -0.24 1908 |   -1.13 2744 |  -13.49 2735 |  Central Ark.
2537  Macarhy Morris            =  -1.37      298  |   -0.51 2181 |   -0.86 2519 |  -12.44 2671 |  Idaho St.
2538  Lucas Scroggins           =  -1.38      162  |   -0.77 2417 |   -0.60 2284 |   -1.28 1669 |  UIC
2539  Thomas Duchamp            =  -1.38      239  |   -1.27 2791 |   -0.11 1750 |  -12.11 2650 |  East Texas A&M
2540  Jalen Harper              =  -1.38      104  |   -0.51 2172 |   -0.87 2529 |   +0.31 1544 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Brandon Arnold            =  -1.38      118  |   -1.37 2847 |   -0.01 1641 |   -9.83 2471 |  Marist
2542  Villiam Garcia Adsten     =  -1.38      153  |   -1.94 3092 |   +0.56  991 |  -13.36 2728 |  Maine
2543  Courtney Wallace          =  -1.38      263  |   -1.47 2907 |   +0.09 1527 |   -7.94 2309 |  Yale
2544  Sano Rutatika             =  -1.38      210  |   +0.45 1211 |   -1.83 3070 |   -8.86 2385 |  West Florida
2545  Phillip Tillman           =  -1.38      367  |   -1.18 2737 |   -0.21 1861 |  -16.63 2900 |  ULM
2546  Always Wright             =  -1.39      135  |   +0.03 1644 |   -1.42 2913 |  -11.90 2639 |  UTRGV
2547  PJ Farmer                 =  -1.39      195  |   +0.26 1407 |   -1.65 3004 |  -12.76 2694 |  Southeast Mo. St.
2548  Jamil Miller              =  -1.39      312  |   -0.95 2578 |   -0.44 2115 |  -11.99 2643 |  Eastern Wash.
2549  Jermaurhiyun Anderson     =  -1.39      103  |   -1.48 2913 |   +0.09 1533 |  -13.64 2745 |  UNC Asheville
2550  Kade Speckman             =  -1.39      104  |   -0.71 2361 |   -0.68 2355 |  -13.90 2765 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Willan Marie-Anais        =  -1.39      185  |   -0.71 2360 |   -0.68 2358 |   -8.04 2318 |  Abilene Christian
2552  Clayton Everett, Jr       =  -1.40      118  |   -1.73 3023 |   +0.33 1243 |  -12.10 2648 |  South Carolina St.
2553  Daquan Davis              =  -1.40      395  |   -1.07 2666 |   -0.33 1981 |  -12.70 2692 |  LIU
2554  Thomas Ndong              =  -1.40      110  |   -0.25 1920 |   -1.15 2750 |   -2.97 1827 |  Saint Mary's (CA)
2555  Nas Hart                  =  -1.40      227  |   -1.44 2883 |   +0.04 1577 |   -6.17 2146 |  Quinnipiac
2556  Clem Edomwonyin           =  -1.40      193  |   -0.94 2570 |   -0.46 2125 |   -9.09 2402 |  Drexel
2557  Joshua Ingram             =  -1.40      244  |   -0.56 2225 |   -0.85 2506 |   -4.03 1942 |  Lehigh
2558  Hayden Wood               =  -1.40      241  |   -0.08 1764 |   -1.33 2860 |  -13.35 2727 |  Jacksonville
2559  Justin McCarter           =  -1.41      183  |   -0.02 1706 |   -1.38 2889 |  -10.14 2492 |  Eastern Ky.
2560  Robert Cowherd            =  -1.41      229  |   -0.44 2099 |   -0.97 2625 |  -17.47 2926 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Tsvet Sotirov             =  -1.41      100  |   -0.47 2133 |   -0.93 2592 |   -9.59 2444 |  Ga. Southern
2562  Chip Brunt                =  -1.41      100  |   -1.24 2771 |   -0.17 1816 |  -23.64 3099 |  Jackson St.
2563  Cam Lowe                  =  -1.41      276  |   +1.46  427 |   -2.86 3201 |   -9.26 2415 |  Wofford
2564  DJ Daniel                 =  -1.41      156  |   -0.73 2377 |   -0.68 2354 |  -13.47 2734 |  Gardner-Webb
2565  Gus Etchison              =  -1.41      265  |   +0.06 1619 |   -1.47 2938 |   -5.37 2068 |  IU Indy
2566  Damarion Bonds            =  -1.41      201  |   -1.26 2781 |   -0.15 1801 |  -19.66 3002 |  Alabama St.
2567  Jordan Briggs             =  -1.41      185  |   -1.06 2662 |   -0.35 2003 |  -16.68 2904 |  Detroit Mercy
2568  Reece Robinson            =  -1.41      166  |   -0.15 1830 |   -1.26 2821 |   -5.64 2099 |  North Texas
2569  Larry Hughes II           =  -1.41      222  |   -1.45 2895 |   +0.04 1578 |  -12.45 2672 |  Sacramento St.
2570  Corey Caulker             =  -1.42      266  |   -0.59 2255 |   -0.83 2491 |   -4.05 1943 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Edir Ortiz                =  -1.42      206  |   -0.27 1932 |   -1.15 2753 |   -9.94 2480 |  Purdue Fort Wayne
2572  Malik Olafioye            =  -1.42      154  |   -1.05 2650 |   -0.37 2028 |  -14.87 2814 |  Chicago St.
2573  Mason Nicholson           =  -1.42      129  |   -0.37 2031 |   -1.04 2680 |   -6.64 2189 |  Georgia St.
2574  Vophcy Prophete           =  -1.42      164  |   -0.48 2143 |   -0.93 2593 |  -13.44 2733 |  FDU
2575  Jordan Cain               =  -1.42      111  |   -1.91 3082 |   +0.49 1077 |  -13.84 2760 |  Western Ill.
2576  Noah Amenhauser           =  -1.42      215  |   +0.37 1290 |   -1.79 3053 |  -10.65 2542 |  Long Beach St.
2577  Jean Paul Ndong           =  -1.42      112  |   -0.92 2547 |   -0.51 2187 |  -16.39 2886 |  UMBC
2578  Daivion Traylor           =  -1.42      238  |   -0.39 2050 |   -1.03 2671 |  -13.10 2718 |  Western Ill.
2579  Logan Threatt             =  -1.42      141  |   -0.53 2198 |   -0.90 2556 |  -11.64 2617 |  Denver
2580  Benjamin Thornbrue        =  -1.42      192  |   -1.06 2657 |   -0.37 2031 |   -8.77 2375 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Jeremiah Hammond          =  -1.42      193  |   +0.13 1553 |   -1.55 2972 |  -13.07 2716 |  Northern Colo.
2582  Carson Smith              =  -1.43      111  |   +0.42 1235 |   -1.85 3077 |  -16.33 2884 |  North Dakota St.
2583  Miikka Muurinen           =  -1.43      202  |   -0.20 1879 |   -1.23 2794 |   +5.62 1051 |  Arkansas
2584  Max Green                 =  -1.43      247  |   -0.77 2415 |   -0.66 2333 |   -3.31 1866 |  Col. of Charleston
2585  Miles Goodman             =  -1.43      101  |   -0.76 2404 |   -0.68 2351 |  -12.19 2655 |  UT Arlington
2586  Jayden Wright             =  -1.43      232  |   -0.51 2179 |   -0.92 2580 |  -16.57 2897 |  Eastern Ill.
2587  Max Frazier               =  -1.44      300  |   -1.47 2903 |   +0.03 1589 |  -11.73 2626 |  Hampton
2588  Eltramon Smith            =  -1.44      385  |   -0.39 2045 |   -1.05 2684 |   -4.49 1988 |  Ga. Southern
2589  Will Mortimore            =  -1.44      140  |   +0.04 1637 |   -1.48 2942 |   -8.21 2337 |  Col. of Charleston
2590  Elton Smith               =  -1.44      110  |   -0.61 2271 |   -0.83 2493 |   -9.95 2481 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Jaelyn Lee                =  -1.44      161  |   -0.15 1823 |   -1.29 2840 |  -23.13 3087 |  Prairie View
2592  Thiago Sucatzky           =  -1.44      258  |   +0.25 1420 |   -1.69 3025 |  -21.92 3066 |  Stetson
2593  Daniil Glazkov            =  -1.44      113  |   -1.44 2890 |   +0.00 1628 |  -13.92 2769 |  Vermont
2594  Leandro Gysel             =  -1.44      256  |   -1.39 2857 |   -0.05 1683 |  -12.65 2690 |  Le Moyne
2595  Noah Collier              =  -1.44      267  |   -0.20 1878 |   -1.24 2811 |   -5.26 2058 |  La Salle
2596  Deshawn Jean-Charles      =  -1.44      200  |   -0.44 2108 |   -1.00 2647 |  -15.04 2824 |  LIU
2597  Ryan Abelman              =  -1.45      294  |   +0.83  847 |   -2.28 3161 |  -11.73 2627 |  Northern Ariz.
2598  Joao Panzo                =  -1.45       95  |   -1.68 3011 |   +0.24 1361 |  -10.09 2488 |  VMI
2599  Reece Hagy                =  -1.45      100  |   -1.04 2640 |   -0.41 2076 |  -11.65 2619 |  IU Indy
2600  Marcus Banks              =  -1.45      259  |   -0.59 2257 |   -0.86 2518 |   -8.17 2332 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Ahmed Nedal Abdelrahman   =  -1.45      185  |   -0.01 1691 |   -1.44 2926 |  -20.50 3027 |  Texas Southern
2602  Malachi Brown             =  -1.46      213  |   -1.22 2760 |   -0.24 1886 |  -12.27 2661 |  Western Caro.
2603  Trey Moss                 =  -1.46      201  |   +0.09 1587 |   -1.55 2971 |   -7.28 2247 |  La Salle
2604  Miles Klapper             =  -1.46      299  |   +0.10 1582 |   -1.56 2975 |   -5.98 2138 |  Idaho
2605  Robert Hinton             =  -1.46      284  |   -0.67 2323 |   -0.79 2467 |  -10.83 2564 |  Harvard
2606  Antonio Shannon           =  -1.46      220  |   -0.07 1755 |   -1.39 2897 |   -8.62 2363 |  Grambling
2607  Desmond Williams          =  -1.47       99  |   -0.93 2559 |   -0.53 2218 |   -9.51 2439 |  South Alabama
2608  Spencer Elliott           =  -1.47      130  |   -1.14 2707 |   -0.33 1986 |   -3.65 1908 |  UNCW
2609  Jerry Ashley Jr.          =  -1.47      252  |   -0.92 2552 |   -0.54 2225 |   -9.64 2447 |  Navy
2610  Greyson Uelmen            =  -1.47      301  |   +0.44 1220 |   -1.91 3101 |   -9.40 2431 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Zach Matulu               =  -1.47      301  |   -0.42 2088 |   -1.05 2682 |  -10.23 2506 |  UAlbany
2612  Alex Kazanecki            =  -1.47      119  |   -1.01 2624 |   -0.46 2128 |   -7.71 2289 |  Delaware
2613  Jon Mani                  =  -1.47      272  |   -1.52 2940 |   +0.05 1569 |  -11.14 2590 |  UNC Greensboro
2614  Hugo Tidare               =  -1.47      249  |   -0.05 1731 |   -1.42 2912 |  -12.10 2647 |  Lipscomb
2615  Ace Meeks                 =  -1.48      144  |   -1.38 2852 |   -0.09 1736 |   -4.47 1986 |  James Madison
2616  Declan Ryan               =  -1.48      105  |   -1.00 2617 |   -0.48 2159 |  -15.54 2846 |  Holy Cross
2617  Maguire Mitchell          =  -1.49      302  |   -1.72 3021 |   +0.23 1365 |   -6.36 2168 |  Indiana St.
2618  Ladji Dembele             =  -1.49      182  |   +0.08 1599 |   -1.57 2985 |   -9.77 2465 |  Washington St.
2619  Assane Mbaye              =  -1.50      156  |   -1.69 3013 |   +0.19 1413 |  -23.62 3098 |  Florida A&M
2620  Jalen Kampen              =  -1.50      197  |   -0.30 1967 |   -1.20 2778 |  -10.96 2576 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Magnus Entenmann          =  -1.50      266  |   +0.07 1607 |   -1.57 2987 |  -22.38 3075 |  Stetson
2622  Karmani Gregory           =  -1.50      304  |   -1.30 2808 |   -0.20 1854 |   -5.27 2059 |  Indiana St.
2623  Langston Hackworth        =  -1.50      102  |   -0.63 2293 |   -0.87 2532 |  -16.32 2883 |  Presbyterian
2624  Jaelon Germany            =  -1.50      284  |   -1.34 2834 |   -0.16 1814 |  -10.83 2565 |  Holy Cross
2625  Max Iversen               =  -1.50      386  |   +0.94  759 |   -2.45 3181 |   -8.88 2388 |  North Dakota St.
2626  Mooda Gittens             =  -1.50      147  |   -0.66 2320 |   -0.84 2502 |  -10.60 2533 |  Sacred Heart
2627  Joven Dulay               =  -1.51      128  |   +0.34 1321 |   -1.85 3076 |  -14.23 2781 |  Idaho St.
2628  Ashton Williamson         =  -1.51      135  |   -0.84 2482 |   -0.67 2342 |  -12.93 2706 |  Purdue Fort Wayne
2629  Caleb McAbee              =  -1.51      100  |   -0.90 2533 |   -0.61 2292 |  -14.92 2818 |  Campbell
2630  Darius Kane               =  -1.51      246  |   -1.19 2743 |   -0.32 1969 |  -17.08 2917 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Trey Simmons              =  -1.51       92  |   -1.25 2777 |   -0.26 1915 |   -8.56 2359 |  Bowling Green
2632  Josiah Davis              =  -1.52      298  |   -0.99 2607 |   -0.53 2209 |   -5.74 2114 |  CSUN
2633  N'famara Dabo             =  -1.52      302  |   -1.03 2635 |   -0.49 2166 |   -4.38 1979 |  Brown
2634  Jacob Hogarth             =  -1.52      149  |   -0.86 2499 |   -0.66 2336 |   -5.52 2078 |  James Madison
2635  John Broom                =  -1.52      322  |   +1.40  454 |   -2.92 3204 |   -4.70 2011 |  Vermont
2636  Alex Bruskotter           =  -1.52      149  |   -1.49 2919 |   -0.04 1666 |  -15.08 2825 |  Cleveland St.
2637  Carl Thompson III         =  -1.52      172  |   -0.87 2510 |   -0.65 2330 |  -10.05 2486 |  Purdue Fort Wayne
2638  Zion Stanford             =  -1.52      287  |   -0.83 2464 |   -0.70 2375 |   +1.82 1401 |  Towson
2639  Arius Alijosius           =  -1.53      256  |   -1.93 3087 |   +0.40 1158 |  -11.09 2586 |  Holy Cross
2640  Marcus Eaves              =  -1.53      184  |   +0.46 1201 |   -1.99 3116 |  -15.25 2832 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Doyel Cockrill III        =  -1.53      272  |   -0.80 2446 |   -0.73 2407 |  -12.61 2683 |  Nicholls
2642  Matar Diop                =  -1.53       96  |   -1.10 2684 |   -0.44 2109 |  -21.36 3049 |  Lindenwood
2643  Parby Kabamba             =  -1.54      109  |   -0.64 2299 |   -0.90 2560 |  -13.66 2746 |  Radford
2644  Sean Griffin              =  -1.54      143  |   -0.79 2437 |   -0.75 2419 |  -13.50 2737 |  Navy
2645  Garrett Shoemaker         =  -1.54      264  |   +0.33 1331 |   -1.87 3088 |  -13.75 2753 |  Southeastern La.
2646  Yanis Ndjonga             =  -1.55      279  |   -0.80 2439 |   -0.75 2427 |  -12.34 2667 |  Southeastern La.
2647  O'Marion Harvey           =  -1.55      141  |   -0.42 2081 |   -1.13 2745 |  -16.22 2880 |  Monmouth
2648  Cole Kirouac              =  -1.55      137  |   -1.44 2884 |   -0.11 1759 |   -4.05 1944 |  Georgia Tech
2649  Jaylen Peterson           =  -1.55      323  |   -0.87 2511 |   -0.68 2360 |   -9.76 2462 |  Presbyterian
2650  Gabrielius Bubnys         =  -1.56      121  |   -0.81 2452 |   -0.75 2425 |   -8.04 2319 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Makai Kvamme              =  -1.56      356  |   -0.48 2137 |   -1.08 2704 |  -10.79 2558 |  Western Ill.
2652  EJ Smith                  =  -1.56      140  |   -0.01 1697 |   -1.55 2970 |  -14.36 2789 |  Presbyterian
2653  Tom Beattie               =  -1.56      183  |   -0.03 1709 |   -1.53 2961 |   -9.78 2466 |  UC San Diego
2654  Isaiah Alexander          =  -1.56      259  |   -0.61 2272 |   -0.95 2606 |   -6.83 2199 |  West Florida
2655  Andrija Radojevic         =  -1.56      110  |   -0.37 2027 |   -1.19 2772 |  -12.94 2707 |  North Dakota
2656  Jamari Piercy             =  -1.56      219  |   -1.85 3062 |   +0.29 1300 |  -17.75 2939 |  Coppin St.
2657  Davee Flowers             =  -1.56      166  |   -0.21 1883 |   -1.36 2874 |  -15.64 2851 |  Western Ill.
2658  Mike Evbagharu            =  -1.57      215  |   +0.28 1381 |   -1.85 3075 |  -16.40 2888 |  North Ala.
2659  Josh Dixon                =  -1.57      219  |   +0.39 1265 |   -1.96 3113 |   -5.73 2111 |  Ga. Southern
2660  Nasir Whitlock            =  -1.57      247  |   -1.09 2676 |   -0.48 2162 |   -1.46 1691 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  John Awoke                =  -1.57      156  |   +0.07 1606 |   -1.65 3005 |  -11.27 2596 |  Morgan St.
2662  Cameron Simpson           =  -1.58      129  |   -0.71 2364 |   -0.86 2522 |  -17.97 2947 |  Nicholls
2663  Trey Pettigrew            =  -1.58      133  |   -1.72 3018 |   +0.13 1473 |  -17.20 2920 |  Morgan St.
2664  Darrion Baker             =  -1.58      180  |   -1.33 2826 |   -0.26 1910 |  -10.45 2522 |  SIUE
2665  Eddie Placer              =  -1.59      253  |   +0.04 1630 |   -1.63 2999 |   -7.97 2310 |  North Florida
2666  Luke Hunger               =  -1.59      200  |   -0.20 1877 |   -1.39 2894 |   +1.00 1467 |  Boston College
2667  Jalyn Patterson           =  -1.59      326  |   -2.30 3149 |   +0.71  866 |   -9.96 2483 |  USC Upstate
2668  Ebenezer Ogoh             =  -1.59      108  |   -0.95 2582 |   -0.64 2313 |  -25.81 3133 |  UMES
2669  Stephen Osei              =  -1.59      108  |   -0.93 2553 |   -0.67 2344 |  -21.12 3042 |  Monmouth
2670  Camarion Bead             =  -1.59       94  |   -0.96 2587 |   -0.63 2305 |  -18.29 2954 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Tyrese Lacey              =  -1.60      206  |   -0.58 2248 |   -1.02 2663 |   -8.42 2347 |  Little Rock
2672  Jasir Rencher             =  -1.61       97  |   -1.11 2690 |   -0.51 2189 |   -8.10 2323 |  Washington
2673  Jace Posey                =  -1.62      267  |   +0.18 1498 |   -1.79 3056 |   -8.16 2331 |  UTRGV
2674  Wyatt Triestman           =  -1.62      148  |   -1.64 2994 |   +0.02 1602 |  -13.27 2724 |  Maine
2675  Andre Ngomabie            =  -1.62      147  |   -1.20 2744 |   -0.43 2090 |  -10.34 2516 |  South Carolina St.
2676  Josh Scott                =  -1.62      242  |   -0.78 2421 |   -0.84 2500 |  -12.50 2678 |  Lipscomb
2677  Chuck Hare                =  -1.62      161  |   -0.69 2340 |   -0.93 2585 |  -15.64 2852 |  Holy Cross
2678  Sebastian Robinson        =  -1.62      173  |   +0.68  995 |   -2.31 3162 |  -13.49 2736 |  A&M-Corpus Christi
2679  Gavin Welch               =  -1.63      295  |   -0.36 2010 |   -1.27 2829 |  -17.71 2937 |  Eastern Ill.
2680  Lohan Stephane Djiya      =  -1.63      147  |   -1.40 2868 |   -0.23 1877 |  -19.06 2986 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Ryan Tolliver             =  -1.63      195  |   -0.78 2422 |   -0.85 2509 |  -11.91 2640 |  Northern Ky.
2682  Chris Tshibola            =  -1.63      221  |   -1.55 2955 |   -0.08 1720 |   -4.90 2025 |  Lehigh
2683  Danny Young               =  -1.64      201  |   -1.57 2962 |   -0.07 1706 |   -9.58 2443 |  New Haven
2684  Lucius Gibson-Savadel     =  -1.64      276  |   -1.63 2991 |   -0.01 1643 |  -24.91 3121 |  UMES
2685  Christian Barnes          =  -1.64       95  |   -1.11 2691 |   -0.53 2214 |  -16.39 2887 |  South Carolina St.
2686  Jon Carroll               =  -1.64      299  |   -0.83 2463 |   -0.81 2479 |   -2.21 1759 |  Drake
2687  Jayden Williams           =  -1.64      322  |   -1.54 2949 |   -0.11 1749 |  -13.39 2730 |  Bucknell
2688  Kyle Grill                =  -1.65      155  |   -1.77 3031 |   +0.12 1495 |   -8.54 2357 |  Bradley
2689  Marcus Wilson             =  -1.65      222  |   -0.70 2349 |   -0.94 2598 |  -13.00 2710 |  Sacramento St.
2690  Cam Gillus                =  -1.65      369  |   -2.33 3151 |   +0.68  889 |   -4.20 1966 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Leon Horner               =  -1.65      280  |   +0.78  888 |   -2.43 3180 |   -6.66 2190 |  Jacksonville St.
2692  EJ King                   =  -1.65       99  |   -0.42 2079 |   -1.24 2803 |  -18.38 2960 |  North Ala.
2693  Mekhi Fitts               =  -1.65      237  |   -1.45 2892 |   -0.20 1858 |  -10.63 2539 |  Grambling
2694  Josh Pickett              =  -1.66      252  |   -1.93 3088 |   +0.28 1316 |  -13.79 2757 |  LIU
2695  Yvens Paul                =  -1.66      168  |   -1.10 2685 |   -0.56 2243 |  -14.42 2794 |  Eastern Ky.
2696  Jacob Huggins             =  -1.66      186  |   -0.65 2307 |   -1.01 2657 |   -6.30 2161 |  Princeton
2697  Landren Blocker           =  -1.66      147  |   -1.24 2770 |   -0.42 2086 |  -19.37 2993 |  Southeast Mo. St.
2698  Martins Kilups            =  -1.66      128  |   -0.08 1766 |   -1.58 2990 |  -15.71 2854 |  Oral Roberts
2699  Samuel Shoptaw            =  -1.66      181  |   -1.13 2701 |   -0.54 2219 |   -6.38 2169 |  South Alabama
2700  Omer Suljanovic           =  -1.67      118  |   -0.13 1808 |   -1.53 2963 |   -4.45 1985 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Dehrio McCaskill          =  -1.67      216  |   -0.99 2605 |   -0.68 2356 |  -10.21 2502 |  SIUE
2702  Ayomi Odetoyinbo          =  -1.67       93  |   -1.81 3044 |   +0.14 1472 |  -18.21 2952 |  Colgate
2703  Zavier Fitch              =  -1.68      197  |   -0.44 2103 |   -1.24 2804 |  -13.77 2754 |  UNC Greensboro
2704  Mikkel Tyne               =  -1.68      224  |   -0.41 2075 |   -1.27 2825 |   -8.11 2325 |  Buffalo
2705  Ja'Caiden Cone            =  -1.68      120  |   -0.58 2241 |   -1.10 2728 |  -13.12 2721 |  South Carolina St.
2706  Jaden Schutt              =  -1.68      351  |   -1.19 2741 |   -0.49 2171 |   -5.92 2134 |  Kansas St.
2707  Kam Martin                =  -1.68      333  |   -0.60 2266 |   -1.08 2706 |   -8.02 2317 |  Denver
2708  Antoine Shannon           =  -1.69      131  |   -1.33 2828 |   -0.35 2013 |  -15.33 2835 |  Grambling
2709  Seth Brown                =  -1.69      264  |   -1.08 2672 |   -0.61 2290 |  -16.28 2882 |  Gardner-Webb
2710  Zion Wilburn              =  -1.70      136  |   -0.49 2147 |   -1.21 2783 |   -4.64 2005 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Ben Ndour                 =  -1.70      247  |   -2.66 3178 |   +0.96  642 |  -20.57 3031 |  Florida A&M
2712  All Wright                =  -1.70      339  |   -0.73 2380 |   -0.96 2619 |   -2.51 1788 |  LMU (CA)
2713  Cal Furnish               =  -1.70      260  |   -0.86 2500 |   -0.84 2504 |  -10.06 2487 |  Oral Roberts
2714  Will Shortt               =  -1.70      171  |   -0.93 2555 |   -0.78 2450 |  -13.33 2726 |  Northern Ky.
2715  Collin Tanner             =  -1.71      108  |   -1.27 2788 |   -0.44 2113 |   -8.13 2328 |  Richmond
2716  Jordan Blair              =  -1.71      112  |   -1.58 2973 |   -0.12 1774 |  -16.15 2877 |  Missouri St.
2717  Ty Tabales                =  -1.71      203  |   -0.63 2289 |   -1.08 2708 |  -12.25 2659 |  Bryant
2718  Campbell Blogg            =  -1.71       96  |   -2.30 3148 |   +0.59  971 |  -20.67 3035 |  Northern Colo.
2719  Vinny Sigona              =  -1.72      238  |   -0.57 2236 |   -1.15 2754 |  -18.45 2962 |  Canisius
2720  Jah'Likai King            =  -1.73      315  |   +0.50 1159 |   -2.22 3153 |   -7.18 2232 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Chris Lockett Jr.         =  -1.73      353  |   -0.42 2077 |   -1.31 2848 |   -6.59 2180 |  Jacksonville St.
2722  Ollie Engen               =  -1.73      468  |   -1.26 2784 |   -0.47 2144 |   -8.37 2346 |  UAlbany
2723  KyeRon Lindsay-Martin     =  -1.74      126  |   +0.15 1520 |   -1.89 3093 |  -10.65 2541 |  UAB
2724  Ethan Connery             =  -1.74      203  |   +0.08 1603 |   -1.82 3061 |  -12.29 2664 |  William & Mary
2725  Sublime Gbiegba           =  -1.74      181  |   -0.30 1961 |   -1.44 2927 |  -11.63 2616 |  Vermont
2726  Lewis Walker              =  -1.74      146  |   +0.25 1412 |   -1.99 3117 |   -3.12 1848 |  UCF
2727  Jordan Mathews            =  -1.75      168  |   -1.05 2649 |   -0.70 2376 |  -14.79 2811 |  Saint Peter's
2728  Casey Jones               =  -1.75      130  |   -1.16 2724 |   -0.59 2276 |  -11.60 2614 |  Washington St.
2729  David Castillo            =  -1.75      264  |   -0.39 2043 |   -1.36 2881 |   -0.47 1603 |  Santa Clara
2730  Niko Bundalo              =  -1.75      170  |   -1.09 2675 |   -0.66 2341 |  -11.83 2634 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Isaac Ondekane            =  -1.75      201  |   -0.34 1994 |   -1.41 2908 |  -15.30 2834 |  Omaha
2732  Fazl Oshodi               =  -1.75      174  |   -0.71 2355 |   -1.04 2679 |   -4.10 1951 |  Marshall
2733  Halon Rawlins             =  -1.75      240  |   -1.29 2801 |   -0.47 2139 |   -3.00 1832 |  Fairfield
2734  Jalen Calloway            =  -1.75      251  |   -0.47 2128 |   -1.28 2834 |  -16.44 2891 |  Eastern Ill.
2735  Yakhya Diop               =  -1.75      248  |   -1.40 2865 |   -0.36 2016 |  -10.80 2560 |  Mount St. Mary's
2736  Jahki Howard              =  -1.76      311  |   +0.44 1222 |   -2.19 3148 |  -13.64 2744 |  LIU
2737  Je'kel Cotton             =  -1.76      111  |   +0.11 1565 |   -1.87 3087 |  -20.79 3038 |  Detroit Mercy
2738  Josh Ibukunoluwa          =  -1.77      119  |   -2.05 3111 |   +0.28 1312 |  -13.91 2768 |  Bradley
2739  Alex Chaikin              =  -1.77      174  |   +0.87  813 |   -2.64 3193 |  -12.64 2689 |  UC San Diego
2740  Keon Mitchell             =  -1.77      145  |   -1.37 2848 |   -0.40 2066 |  -21.82 3060 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Jayden Joseph             =  -1.77      154  |   -1.35 2840 |   -0.42 2085 |  -21.60 3056 |  Florida A&M
2742  Tamaje Izuagbe            =  -1.77      151  |   -0.22 1891 |   -1.56 2974 |   -9.28 2421 |  Purdue Fort Wayne
2743  James Evans Jr.           =  -1.78       96  |   -1.80 3042 |   +0.02 1601 |  -16.11 2874 |  UC Riverside
2744  Connor Dick               =  -1.78       99  |   -1.48 2914 |   -0.30 1960 |  -22.69 3079 |  Montana
2745  Elijah Kelly              =  -1.78      202  |   -1.73 3026 |   -0.05 1673 |   -7.79 2298 |  Longwood
2746  Brady Kennison            =  -1.78       90  |   -0.26 1929 |   -1.52 2958 |  -16.93 2912 |  Idaho
2747  Fontaine Williams, Jr.    =  -1.78      296  |   -1.07 2664 |   -0.72 2395 |  -14.71 2807 |  Southeast Mo. St.
2748  Ziyade Ndancky            =  -1.79      220  |   -0.55 2222 |   -1.24 2801 |  -18.05 2949 |  ULM
2749  Ace Talbert               =  -1.79      208  |   -0.92 2550 |   -0.87 2531 |  -16.55 2895 |  Gardner-Webb
2750  Max Gaspa                 =  -1.79      204  |   -1.43 2877 |   -0.37 2030 |   -8.45 2348 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Bryce Eaton               =  -1.80      284  |   -2.12 3124 |   +0.33 1246 |  -10.26 2508 |  Saint Peter's
2752  Andrew Crawford           =  -1.80      240  |   -1.21 2758 |   -0.59 2274 |  -13.56 2742 |  Northern Colo.
2753  JaJuan Nicholls           =  -1.80      203  |   -1.44 2882 |   -0.36 2025 |  -15.39 2839 |  Southern Utah
2754  Jahni Summers             =  -1.80      312  |   -0.75 2395 |   -1.05 2687 |   -5.75 2115 |  South Dakota
2755  Dylan Warlick             =  -1.80      351  |   -0.40 2058 |   -1.40 2901 |  -15.46 2841 |  Weber St.
2756  D'Andre Harrison          =  -1.80      207  |   -1.10 2688 |   -0.70 2377 |  -15.09 2826 |  Loyola Maryland
2757  Isaiah Barganier          =  -1.81      131  |   -1.56 2960 |   -0.24 1894 |  -25.43 3128 |  Alabama St.
2758  Nassim Mashhour           =  -1.81      410  |   +0.25 1408 |   -2.06 3131 |  -18.02 2948 |  Oakland
2759  Akira Jacobs              =  -1.81      217  |   -0.47 2129 |   -1.34 2866 |   -1.75 1721 |  Fordham
2760  Ben Eisendrath            =  -1.81      260  |   -1.14 2708 |   -0.67 2350 |  -11.51 2609 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Aleksa Ristic             =  -1.81      162  |   -0.54 2213 |   -1.27 2826 |   -9.53 2441 |  Belmont
2762  Xavier Spencer            =  -1.82      267  |   -1.59 2976 |   -0.23 1881 |  -10.66 2544 |  Lindenwood
2763  Dionte Neal               =  -1.82      304  |   -0.41 2070 |   -1.41 2906 |  -10.93 2574 |  UNC Greensboro
2764  Gianni Cobb               =  -1.82      249  |   -1.84 3056 |   +0.02 1613 |   -9.80 2468 |  SIUE
2765  Adam Boyd                 =  -1.82      250  |   -1.13 2699 |   -0.69 2370 |   -4.18 1965 |  Louisiana Tech
2766  Clarence Payia            =  -1.82      106  |   -0.82 2461 |   -1.00 2649 |  -16.24 2881 |  Green Bay
2767  Ky Pernell                =  -1.82      112  |   -0.15 1832 |   -1.67 3019 |   -0.75 1625 |  Texas St.
2768  Atuka Bakhtadze           =  -1.82      195  |   -0.50 2161 |   -1.33 2861 |   -5.61 2094 |  Kansas City
2769  Jaden Zimmerman           =  -1.82      153  |   -0.23 1901 |   -1.59 2993 |   -2.42 1782 |  Grand Canyon
2770  Jaxon Olvera              =  -1.83      347  |   -0.73 2381 |   -1.09 2716 |   -8.15 2330 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Greg Grays Jr.            =  -1.83      120  |   -0.87 2514 |   -0.96 2609 |  -21.14 3044 |  Detroit Mercy
2772  Maxime Carrio             =  -1.83      107  |   -1.20 2748 |   -0.63 2308 |  -17.91 2944 |  East Texas A&M
2773  Jasteven Walker           =  -1.83      118  |   -1.13 2702 |   -0.70 2383 |  -25.91 3134 |  Alabama St.
2774  Malek Archie              =  -1.84      107  |   -0.91 2536 |   -0.93 2591 |  -23.12 3085 |  Lindenwood
2775  Cam Ryans                 =  -1.84      255  |   -1.23 2764 |   -0.61 2289 |  -10.67 2546 |  Austin Peay
2776  Jayden Thomas             =  -1.84      165  |   -0.32 1984 |   -1.52 2959 |  -21.24 3047 |  UIW
2777  William Kassi             =  -1.84      149  |   -0.18 1864 |   -1.66 3014 |  -23.39 3091 |  Oakland
2778  Dante Kearse              =  -1.84      226  |   -0.42 2085 |   -1.42 2914 |  -11.85 2636 |  Queens (NC)
2779  Jaylen Cross              =  -1.85      301  |   -1.12 2696 |   -0.73 2404 |   -7.42 2264 |  Coastal Carolina
2780  Haki Muhammad II          =  -1.85       91  |   -0.56 2229 |   -1.29 2836 |  -26.93 3147 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Trey Perry                =  -1.85      324  |   -1.30 2816 |   -0.55 2227 |   -8.14 2329 |  Coastal Carolina
2782  Ryan Pettis               =  -1.85      151  |   -1.68 3008 |   -0.17 1822 |  -24.53 3113 |  Wagner
2783  Xavier Abreu              =  -1.85      213  |   -0.34 1995 |   -1.52 2957 |   -6.24 2153 |  Col. of Charleston
2784  Ahmad Torrence            =  -1.85      130  |   -1.55 2956 |   -0.30 1958 |  -20.67 3034 |  Norfolk St.
2785  Isaiah Dorceus            =  -1.86      159  |   -1.29 2800 |   -0.57 2250 |  -18.85 2979 |  Milwaukee
2786  Marcus Hall               =  -1.86      350  |   -0.09 1772 |   -1.77 3048 |   -7.35 2256 |  Green Bay
2787  Kingston McKoy            =  -1.86      242  |   -1.43 2876 |   -0.43 2105 |   -9.60 2445 |  Colgate
2788  Christian Winborne        =  -1.86      199  |   -0.62 2286 |   -1.24 2808 |  -12.42 2670 |  Nicholls
2789  Rajan Roberts             =  -1.87      138  |   -0.59 2254 |   -1.28 2830 |   -4.13 1954 |  Valparaiso
2790  Dan Civello               =  -1.87      142  |   +0.05 1628 |   -1.92 3105 |  -11.66 2620 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Wyatt Nausadis            =  -1.87      235  |   -1.30 2807 |   -0.57 2255 |   -7.67 2284 |  American
2792  Daylon Dickerson          =  -1.87      225  |   -0.86 2493 |   -1.02 2660 |   -9.69 2454 |  West Florida
2793  Zion Pipkin               =  -1.87      237  |   -1.46 2899 |   -0.41 2074 |  -10.60 2534 |  Sam Houston
2794  Justas Stonkus            =  -1.87      279  |   -0.56 2230 |   -1.31 2846 |   -7.32 2252 |  California Baptist
2795  Josh Smith                =  -1.88      137  |   -0.59 2250 |   -1.29 2839 |   -4.22 1968 |  Duquesne
2796  D'Aundre Samuels          =  -1.88      189  |   -0.49 2146 |   -1.39 2896 |   -5.11 2044 |  Houston Christian
2797  Cole Edelen               =  -1.88      140  |   -1.85 3061 |   -0.02 1656 |   -4.58 2000 |  Fairfield
2798  Sean Van Dorn Jr.         =  -1.88      133  |   +0.15 1527 |   -2.03 3124 |  -29.73 3167 |  Southern U.
2799  Chol Machot               =  -1.88      142  |   -1.58 2971 |   -0.30 1961 |   -1.71 1718 |  Georgetown
2800  Cameron McNamee           =  -1.88      234  |   +0.57 1090 |   -2.45 3182 |   -7.69 2286 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Ezenwa Nwakamma           =  -1.88      168  |   -0.50 2165 |   -1.38 2892 |  -14.98 2821 |  LSU New Orleans
2802  KJ Greene                 =  -1.89      371  |   -0.40 2061 |   -1.49 2943 |   -2.10 1749 |  Tulane
2803  Isaiah Griffin            =  -1.89      287  |   -0.79 2438 |   -1.10 2720 |  -22.99 3083 |  UMES
2804  Ace Flagg                 =  -1.90      339  |   -1.56 2958 |   -0.34 2000 |  -10.50 2526 |  Maine
2805  Meechie White             =  -1.90      178  |   -1.03 2637 |   -0.86 2526 |   -9.67 2451 |  Indiana St.
2806  Caleb Crawford            =  -1.90      191  |   -0.48 2141 |   -1.42 2909 |  -11.74 2628 |  Maine
2807  Aaron Bliss               =  -1.90      108  |   -0.56 2223 |   -1.35 2871 |  -20.55 3030 |  Utah Tech
2808  Aaron Powell              =  -1.91      212  |   -1.85 3063 |   -0.05 1678 |  -15.87 2861 |  Weber St.
2809  Anastasios Rozakeas       =  -1.91      151  |   -1.94 3091 |   +0.04 1581 |  -15.15 2828 |  Mount St. Mary's
2810  Jalen StClair             =  -1.91      146  |   -1.52 2941 |   -0.39 2057 |  -11.22 2593 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Luke Soden                =  -1.91      273  |   +0.03 1645 |   -1.95 3110 |  -13.83 2759 |  Bucknell
2812  Elijah Crispin            =  -1.94      122  |   -2.12 3123 |   +0.18 1426 |  -20.58 3032 |  Bryant
2813  K'Jei Parker              =  -1.94      180  |   -1.62 2989 |   -0.33 1979 |   -9.75 2459 |  Ball St.
2814  Stephaun Walker           =  -1.94      240  |   -1.16 2728 |   -0.78 2455 |   -9.88 2475 |  Alabama A&M
2815  Trey Simpson              =  -1.94      134  |   -1.59 2982 |   -0.35 2011 |   -9.82 2470 |  Kennesaw St.
2816  Kevin McCarthy            =  -1.95      186  |   -0.17 1851 |   -1.78 3049 |  -14.37 2790 |  Army West Point
2817  Jeremy Nyakundi           =  -1.95      104  |   -1.52 2942 |   -0.43 2092 |  -35.09 3192 |  Ark.-Pine Bluff
2818  Marquintez Dixon          =  -1.96      141  |   -1.32 2824 |   -0.63 2312 |  -23.85 3100 |  Alabama St.
2819  Duor Duor                 =  -1.97      236  |   -1.15 2718 |   -0.82 2485 |  -18.69 2973 |  N.C. Central
2820  Rayzhon Bergersen         =  -1.97      160  |   -1.50 2928 |   -0.46 2134 |   +0.17 1556 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Micah Davis               =  -1.97       99  |   -0.95 2581 |   -1.02 2659 |  -28.31 3156 |  Winthrop
2822  Cam Estevez               =  -1.97      238  |   -1.88 3074 |   -0.10 1737 |  -23.50 3096 |  Wagner
2823  Dywane Chess              =  -1.98      263  |   -0.98 2596 |   -1.00 2645 |   -6.84 2200 |  Marist
2824  Christian Matos           =  -1.98      136  |   -0.74 2388 |   -1.24 2800 |   -7.70 2287 |  Chattanooga
2825  David Burnett             =  -1.98      302  |   -1.02 2632 |   -0.96 2616 |  -11.33 2598 |  Navy
2826  Abdullah Amzil            =  -1.98      150  |   -1.51 2930 |   -0.48 2155 |  -17.64 2933 |  Loyola Maryland
2827  Keith Richard             =  -1.98      298  |   -1.87 3072 |   -0.11 1754 |  -11.94 2642 |  Morgan St.
2828  Levi Beckwith             =  -1.98      220  |   -1.47 2904 |   -0.52 2196 |  -25.96 3136 |  UMES
2829  Rocco Lamuno              =  -1.98      322  |   -1.24 2766 |   -0.75 2424 |  -13.71 2749 |  Bucknell
2830  Andrew Nagy               =  -1.99      257  |   -0.13 1804 |   -1.86 3083 |  -13.12 2722 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Jael Martin               =  -1.99      215  |   -1.01 2622 |   -0.98 2633 |   -8.63 2364 |  CSUN
2832  Max Ortega                =  -1.99      101  |   -1.61 2986 |   -0.38 2041 |  -21.76 3059 |  Loyola Maryland
2833  Kyle Morgan               =  -2.00      250  |   -0.81 2450 |   -1.19 2771 |  -13.94 2770 |  Winthrop
2834  Cristian Sanon            =  -2.00      323  |   -1.13 2706 |   -0.86 2524 |  -16.96 2914 |  N.C. Central
2835  Riley Fox                 =  -2.00      325  |   -1.48 2910 |   -0.52 2205 |   -9.21 2410 |  Yale
2836  Will Fowler               =  -2.01      168  |   -1.82 3050 |   -0.18 1839 |  -18.30 2955 |  Canisius
2837  Jaden Vance               =  -2.01      135  |   -0.36 2013 |   -1.66 3010 |  -15.73 2855 |  UC San Diego
2838  Nasir Washington          =  -2.02       90  |   -1.16 2727 |   -0.85 2514 |  -30.24 3175 |  Rider
2839  Tuscan Onuoha             =  -2.02      106  |   -1.73 3025 |   -0.29 1941 |  -29.09 3162 |  Florida A&M
2840  Brandon McCreesh          =  -2.02      330  |   -1.55 2953 |   -0.48 2154 |  -19.28 2991 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Daniel Thomas             =  -2.03      313  |   -0.98 2600 |   -1.05 2681 |  -11.01 2579 |  UNC Asheville
2842  Quaran McPherson          =  -2.03      183  |   -1.14 2712 |   -0.89 2547 |  -18.87 2981 |  ULM
2843  Mason Porter-Brown        =  -2.03      165  |   -1.34 2832 |   -0.69 2372 |   -8.01 2314 |  Fla. Atlantic
2844  Abdou Khadre Kébé         =  -2.03      369  |   -1.30 2809 |   -0.73 2408 |  -11.04 2583 |  Mount St. Mary's
2845  Mike Williams             =  -2.03      280  |   -2.18 3132 |   +0.15 1454 |  -23.46 3092 |  Jackson St.
2846  Daniel Michelini-Jackson  =  -2.03      250  |   -0.74 2393 |   -1.29 2835 |  -11.38 2602 |  A&M-Corpus Christi
2847  Brock Scholl              =  -2.03      109  |   -1.05 2654 |   -0.98 2629 |  -22.07 3068 |  Omaha
2848  Tameron Ferguson          =  -2.03      361  |   -0.05 1729 |   -1.98 3115 |   +2.17 1360 |  Arkansas St.
2849  Hunter Caldwell           =  -2.04      216  |   -0.56 2232 |   -1.48 2940 |  -14.09 2776 |  Northern Colo.
2850  Damone King               =  -2.04      217  |   -0.48 2138 |   -1.56 2979 |  -12.10 2646 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Anthony Igiede            =  -2.04      349  |   -0.10 1778 |   -1.94 3108 |   -8.59 2361 |  Southern Miss.
2852  Qadir Martin              =  -2.05      168  |   -0.67 2328 |   -1.38 2885 |   -8.31 2342 |  Fairfield
2853  Vasean Allette            =  -2.06      246  |   -1.18 2736 |   -0.88 2540 |  -16.08 2869 |  LIU
2854  Jamie Phillips Jr.        =  -2.06      319  |   +0.36 1291 |   -2.42 3178 |  -15.10 2827 |  Jacksonville
2855  Justin Redmond            =  -2.06      273  |   -0.70 2347 |   -1.36 2878 |  -17.54 2930 |  West Ga.
2856  DaJohn Craig              =  -2.06      129  |   -1.26 2783 |   -0.80 2471 |  -15.00 2822 |  Coastal Carolina
2857  Andrej Acimovic           =  -2.06      195  |   -0.86 2504 |   -1.20 2777 |  -12.68 2691 |  Missouri St.
2858  Veniamin Abosi            =  -2.06      163  |   -2.40 3160 |   +0.33 1234 |   -4.43 1983 |  UC Davis
2859  Cham Okey                 =  -2.08      238  |   -0.64 2296 |   -1.44 2923 |  -13.69 2748 |  LSU New Orleans
2860  Emil Skytta               =  -2.08      142  |   -1.78 3037 |   -0.29 1952 |  -12.97 2708 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Darren Williams           =  -2.08      241  |   -1.58 2970 |   -0.50 2183 |   -8.91 2395 |  FGCU
2862  Sean Morgan               =  -2.08      159  |   -0.63 2295 |   -1.45 2929 |  -27.27 3150 |  Stetson
2863  Diego Roman               =  -2.09      217  |   -1.53 2943 |   -0.56 2237 |   -7.24 2240 |  South Alabama
2864  Kaleb Myers               =  -2.09       96  |   -1.58 2975 |   -0.50 2185 |  -21.14 3045 |  New Hampshire
2865  Emmett Marquardt          =  -2.09      283  |   -1.50 2926 |   -0.59 2280 |  -14.05 2773 |  Eastern Wash.
2866  Xinyi Li                  =  -2.09      119  |   -1.11 2689 |   -0.99 2636 |  -23.52 3097 |  LIU
2867  Ta'Zir Smith              =  -2.10      276  |   -1.90 3079 |   -0.20 1849 |  -13.06 2714 |  Robert Morris
2868  Ja'Corey Robinson         =  -2.10      213  |   -1.96 3095 |   -0.13 1780 |  -13.52 2740 |  Radford
2869  Mason Blackwood           =  -2.10      162  |   -0.78 2425 |   -1.32 2852 |   -5.35 2065 |  St. Bonaventure
2870  Jordan Wright             =  -2.11      101  |   -1.92 3085 |   -0.19 1845 |  -12.62 2685 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Chris Arias               =  -2.12      251  |   -0.40 2060 |   -1.71 3029 |  -10.18 2498 |  Wofford
2872  Nathan Amoran             =  -2.12      224  |   -1.72 3020 |   -0.40 2069 |  -14.89 2815 |  Idaho St.
2873  Tre Norman                =  -2.13      327  |   -0.70 2342 |   -1.43 2919 |  -16.59 2898 |  Milwaukee
2874  Gustav Knudsen            =  -2.13      307  |   -1.66 3003 |   -0.47 2151 |   -0.52 1611 |  San Francisco
2875  KJ Tenner                 =  -2.13      344  |   -0.57 2238 |   -1.56 2977 |   -7.33 2254 |  UTSA
2876  Caleb Middleton           =  -2.14      168  |   +0.27 1396 |   -2.41 3175 |  -13.73 2750 |  Coastal Carolina
2877  Josh Baldwin              =  -2.14      202  |   -0.71 2358 |   -1.43 2918 |  -14.09 2777 |  William & Mary
2878  Amont'e Allen-Johnson     =  -2.14      326  |   -0.40 2064 |   -1.74 3036 |  -10.80 2561 |  USC Upstate
2879  Gio Sanford               =  -2.15      197  |   -2.05 3114 |   -0.09 1730 |  -17.23 2921 |  Southeastern La.
2880  Dyllan Thompson           =  -2.15      155  |   -0.24 1911 |   -1.91 3102 |  -20.09 3017 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Jess Esso Essis           =  -2.15      274  |   -1.57 2965 |   -0.58 2265 |  -13.38 2729 |  Cal Poly
2882  Jaylen Wharton            =  -2.15      127  |   -1.01 2626 |   -1.14 2748 |  -30.07 3171 |  Prairie View
2883  Danilo Jovanovich         =  -2.16      370  |   +0.16 1511 |   -2.32 3163 |  -16.02 2866 |  Milwaukee
2884  Dylan Veillette           =  -2.16      110  |   -1.00 2616 |   -1.16 2758 |  -19.54 2999 |  Merrimack
2885  Semaj Carter              =  -2.16      103  |   -1.36 2842 |   -0.80 2475 |  -24.85 3120 |  Montana
2886  Deandre Jones             =  -2.17      147  |   -1.66 3001 |   -0.51 2192 |  -18.57 2968 |  Cleveland St.
2887  Christian Thompson        =  -2.17      100  |   -1.70 3016 |   -0.47 2136 |  -19.23 2989 |  Missouri St.
2888  Raphel Laurent            =  -2.17      278  |   -1.32 2825 |   -0.85 2508 |  -11.35 2599 |  Central Conn. St.
2889  Jacob Wassler             =  -2.17      279  |   -0.26 1925 |   -1.91 3103 |  -11.65 2618 |  Bellarmine
2890  Will Gerdes               =  -2.18      124  |   -1.08 2670 |   -1.10 2722 |  -18.66 2971 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Miles Rose                =  -2.18      187  |   +0.43 1229 |   -2.61 3192 |  -11.90 2638 |  UAlbany
2892  Dom Clay                  =  -2.18      177  |   -2.23 3141 |   +0.05 1562 |  -14.44 2795 |  Lindenwood
2893  Saxby Sunderland          =  -2.18      244  |   -0.96 2586 |   -1.22 2789 |  -26.69 3142 |  Alcorn
2894  Nick Richart              =  -2.18      137  |   -0.84 2483 |   -1.34 2868 |  -12.23 2658 |  California Baptist
2895  Austin Ball               =  -2.18      190  |   -1.30 2811 |   -0.88 2543 |  -13.90 2766 |  Eastern Ky.
2896  Raysean Johnson           =  -2.19      143  |   -1.52 2937 |   -0.67 2345 |  -18.64 2970 |  FDU
2897  Damien King               =  -2.20      189  |   -1.49 2923 |   -0.70 2381 |  -17.72 2938 |  Le Moyne
2898  Ty Bevins                 =  -2.20      303  |   -0.31 1973 |   -1.89 3095 |  -17.69 2936 |  Rider
2899  Christian Jones           =  -2.20      370  |   -0.82 2462 |   -1.38 2887 |   -4.54 1993 |  UMass Lowell
2900  Caleb Cameron             =  -2.20      324  |   -0.89 2527 |   -1.31 2843 |  -25.72 3130 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Spence Sims               =  -2.21      386  |   -0.02 1704 |   -2.19 3146 |  -11.39 2603 |  Winthrop
2902  Roman Miller              =  -2.21      126  |   -0.71 2359 |   -1.50 2947 |  -28.57 3158 |  Stetson
2903  Keziah Ekissi             =  -2.21      234  |   -1.00 2614 |   -1.21 2785 |   -7.62 2281 |  CSUN
2904  Kevin Stubblefield Jr     =  -2.21      204  |   -2.09 3119 |   -0.12 1772 |  -12.56 2681 |  Missouri St.
2905  Brett Wright              =  -2.21      191  |   -0.39 2046 |   -1.83 3067 |  -13.04 2712 |  Long Beach St.
2906  Terrence Hampton Jr.      =  -2.22      169  |   -1.48 2917 |   -0.73 2410 |  -25.09 3124 |  Alabama St.
2907  Kam Wylie                 =  -2.22      144  |   -1.26 2785 |   -0.95 2608 |  -23.21 3088 |  Rider
2908  Iker Garmendia            =  -2.23      167  |   -1.54 2948 |   -0.69 2367 |  -13.09 2717 |  Elon
2909  Mark Lavrenov             =  -2.23      241  |   -1.97 3096 |   -0.25 1906 |  -12.12 2651 |  New Mexico St.
2910  Isaiah Coleman            =  -2.23      189  |   +0.04 1638 |   -2.27 3159 |  -10.57 2530 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Kenneth Chime             =  -2.23      271  |   -0.56 2228 |   -1.67 3021 |  -18.79 2975 |  West Ga.
2912  Coen Collier              =  -2.24      180  |   -2.19 3133 |   -0.05 1671 |  -14.72 2808 |  USC Upstate
2913  Myles Parker              =  -2.24      152  |   -2.09 3118 |   -0.15 1802 |  -10.75 2553 |  Marist
2914  Cameron Johnson           =  -2.24      281  |   -2.33 3150 |   +0.09 1532 |  -16.09 2871 |  Mercyhurst
2915  Warren Marshall IV        =  -2.24      293  |   -0.43 2094 |   -1.81 3060 |  -18.86 2980 |  Oakland
2916  Jalen Carruth             =  -2.24      105  |   -0.11 1789 |   -2.13 3142 |  -19.22 2988 |  Alabama A&M
2917  Jacob Daniels             =  -2.25      283  |   -0.53 2200 |   -1.72 3032 |   -9.38 2430 |  Wofford
2918  Latif Diouf               =  -2.25      207  |   -0.53 2204 |   -1.72 3030 |   -8.21 2338 |  Kent St.
2919  JJ Starling               =  -2.25      280  |   -1.50 2925 |   -0.75 2430 |   -8.80 2380 |  Buffalo
2920  Davis Bynum               =  -2.25      149  |   -1.68 3007 |   -0.57 2260 |  -26.26 3140 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Aris Rodriguez            =  -2.26      197  |   -1.37 2845 |   -0.89 2552 |  -14.94 2819 |  Utah Tech
2922  Jhace Johnson             =  -2.26      234  |   -1.73 3027 |   -0.53 2211 |  -13.68 2747 |  Central Conn. St.
2923  Anthony Breland           =  -2.26      184  |   -1.02 2629 |   -1.24 2810 |  -18.31 2956 |  Southern Utah
2924  Ethan Blackmon            =  -2.26      126  |   -1.74 3029 |   -0.52 2201 |  -13.01 2711 |  Louisiana Tech
2925  Tyler Ringgold            =  -2.27      280  |   -0.18 1854 |   -2.09 3133 |   -4.30 1976 |  Tulane
2926  Rocco Awad                =  -2.27      230  |   -2.67 3179 |   +0.40 1162 |  -17.01 2915 |  NJIT
2927  Julius Gizzi              =  -2.28      170  |   -0.89 2528 |   -1.38 2888 |  -17.03 2916 |  Bellarmine
2928  Jayden Moore              =  -2.28      194  |   -1.86 3068 |   -0.41 2079 |  -10.73 2551 |  North Dakota
2929  Jonas Zilinskas           =  -2.28      137  |   -0.93 2558 |   -1.35 2872 |  -13.87 2763 |  California Baptist
2930  Marsai Mason              =  -2.28      211  |   -2.50 3166 |   +0.21 1393 |  -13.81 2758 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Daniel Johnson            =  -2.29      230  |   -0.97 2591 |   -1.31 2849 |  -19.86 3007 |  Bethune-Cookman
2932  Darius Lopes              =  -2.29      310  |   -1.86 3066 |   -0.43 2098 |  -11.23 2594 |  Maine
2933  Seth Hubbard              =  -2.30      295  |   -0.96 2588 |   -1.33 2864 |  -13.43 2732 |  Hampton
2934  Baasil Saunders           =  -2.30      239  |   -2.15 3127 |   -0.15 1800 |  -19.94 3009 |  Coppin St.
2935  Sebastien Emenalo         =  -2.30      185  |   -1.40 2866 |   -0.90 2558 |  -17.52 2929 |  Loyola Maryland
2936  Jalen Griffith            =  -2.30      161  |   -1.49 2922 |   -0.81 2476 |  -19.71 3004 |  Eastern Wash.
2937  Mason Abittan             =  -2.30      294  |   -0.45 2115 |   -1.85 3080 |  -15.53 2844 |  Weber St.
2938  Kaden Brown               =  -2.31      265  |   -2.39 3159 |   +0.08 1535 |  -11.77 2629 |  Southern Ind.
2939  Tanner Cuff               =  -2.31      176  |   -1.20 2750 |   -1.11 2729 |   -4.99 2036 |  Hawaii
2940  Jakai Sanders             =  -2.31      209  |   -1.59 2977 |   -0.72 2399 |  -18.55 2966 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jack Sullivan             =  -2.31      259  |   -1.05 2646 |   -1.26 2823 |  -11.67 2621 |  Yale
2942  Brady Loughlin            =  -2.31      292  |   -1.44 2887 |   -0.87 2530 |   -6.44 2175 |  Brown
2943  Sayed Sayed               =  -2.32      142  |   -2.56 3171 |   +0.24 1348 |  -24.55 3114 |  Texas Southern
2944  Cayden Ward               =  -2.32      180  |   -0.42 2084 |   -1.90 3099 |  -18.75 2974 |  Cal Poly
2945  AJ Dixon                  =  -2.32      113  |   -1.00 2612 |   -1.33 2862 |  -16.65 2902 |  Utah Valley
2946  Alfred Worrell Jr.        =  -2.33      332  |   -1.40 2864 |   -0.93 2587 |  -12.90 2703 |  Morgan St.
2947  Luke Jungers              =  -2.33      250  |   -1.57 2963 |   -0.76 2440 |   -7.37 2258 |  Iona
2948  Jamyron Keller            =  -2.34      239  |   -1.90 3080 |   -0.44 2107 |  -11.37 2601 |  Louisiana
2949  Hunter Adam               =  -2.34      383  |   -1.06 2659 |   -1.28 2833 |   -8.68 2367 |  Portland
2950  Petar Ivancic             =  -2.34      118  |   -1.73 3022 |   -0.62 2297 |  -10.13 2491 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  De'Undrae Perteete        =  -2.35      159  |   -1.53 2944 |   -0.82 2484 |  -14.58 2800 |  UC Riverside
2952  Kyrell Shaw               =  -2.35      143  |   -0.64 2298 |   -1.71 3028 |  -20.20 3020 |  Morehead St.
2953  Julien Smith              =  -2.35      108  |   -2.95 3197 |   +0.60  947 |  -20.49 3025 |  Mount St. Mary's
2954  Jamias Ferere             =  -2.36      190  |   +0.40 1257 |   -2.75 3198 |  -20.00 3011 |  Gardner-Webb
2955  Favour Aire               =  -2.36      108  |   -1.67 3006 |   -0.69 2366 |  -30.71 3177 |  Coppin St.
2956  Jaxson Whitaker           =  -2.36      294  |   +0.03 1649 |   -2.39 3173 |  -12.17 2652 |  Central Mich.
2957  Luke Kearney              =  -2.37      147  |   -0.44 2105 |   -1.93 3107 |  -16.64 2901 |  Portland St.
2958  Jamai Felt                =  -2.37      139  |   -1.40 2863 |   -0.97 2626 |  -14.67 2806 |  Little Rock
2959  Jozohn Price              =  -2.37      128  |   -0.71 2357 |   -1.66 3016 |  -26.75 3145 |  N.C. Central
2960  Jaylin Payne              =  -2.38      106  |   -1.44 2888 |   -0.93 2588 |  -12.77 2696 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Jake Lemelman             =  -2.38      408  |   -0.83 2473 |   -1.55 2973 |  -14.51 2796 |  Mercyhurst
2962  Kameron Tinsley           =  -2.39      289  |   -0.73 2374 |   -1.66 3015 |   -5.90 2131 |  IU Indy
2963  Miles Webb                =  -2.39      273  |   -0.76 2407 |   -1.62 2997 |  -12.91 2704 |  USC Upstate
2964  Tybo Bailey               =  -2.39      197  |   -1.27 2792 |   -1.12 2736 |  -16.70 2905 |  Southeastern La.
2965  Olavi Suutela             =  -2.40      135  |   -0.67 2327 |   -1.72 3034 |  -16.00 2864 |  UC San Diego
2966  Tyler Jones               =  -2.40      411  |   -2.23 3142 |   -0.17 1818 |  -10.13 2490 |  UAlbany
2967  Elijah Mitchell           =  -2.41      254  |   -1.52 2938 |   -0.89 2545 |  -23.47 3093 |  Prairie View
2968  Aaron Hall                =  -2.41      100  |   -1.94 3090 |   -0.47 2143 |  -33.94 3190 |  Southern U.
2969  Jaiden Feroah             =  -2.42      323  |   -1.66 3002 |   -0.76 2439 |  -16.17 2878 |  Southern Utah
2970  John Roland               =  -2.42      106  |   -1.00 2615 |   -1.43 2915 |  -23.13 3086 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Shay Stephens             =  -2.43      254  |   -0.99 2604 |   -1.44 2924 |  -15.37 2838 |  Western Ill.
2972  Noah Limol                =  -2.43      129  |   -1.81 3046 |   -0.62 2300 |  -18.49 2965 |  Mount St. Mary's
2973  Derrian Ford              =  -2.44      327  |   -0.40 2054 |   -2.04 3128 |   -5.86 2129 |  Temple
2974  Trey Brown                =  -2.44      288  |   -2.18 3131 |   -0.26 1919 |  -19.71 3005 |  N.C. Central
2975  Quron Elliott             =  -2.45      249  |   -0.12 1791 |   -2.33 3167 |   -9.88 2477 |  Manhattan
2976  Jinwoo Kim                =  -2.46      335  |   -0.90 2531 |   -1.56 2980 |  -11.69 2622 |  Navy
2977  John St. Germain III      =  -2.46      131  |   -2.26 3145 |   -0.20 1852 |  -20.52 3028 |  Holy Cross
2978  Mike Loughnane            =  -2.47      369  |   -0.73 2370 |   -1.74 3042 |   -6.59 2181 |  Northeastern
2979  Ken Walker                =  -2.47      156  |   -0.93 2561 |   -1.53 2965 |  -17.38 2923 |  Saint Peter's
2980  Pearse McGuinn            =  -2.48      106  |   -0.24 1913 |   -2.23 3154 |  -25.73 3131 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Zine Eddine Bedri         =  -2.48      148  |   -0.59 2251 |   -1.90 3098 |   -7.02 2215 |  San Jose St.
2982  Justin Jones              =  -2.49      256  |   -2.21 3136 |   -0.27 1928 |  -19.39 2995 |  Norfolk St.
2983  Elijah Hernandez          =  -2.49      125  |   -1.85 3060 |   -0.63 2311 |  -41.25 3207 |  Ark.-Pine Bluff
2984  Justyn Fernandez          =  -2.49      243  |   -1.55 2952 |   -0.94 2597 |   -5.58 2086 |  UAB
2985  Josiah Coleman            =  -2.49      290  |   -3.60 3210 |   +1.11  524 |   -9.81 2469 |  New Hampshire
2986  Ayden Carter              =  -2.49      224  |   -0.39 2049 |   -2.10 3138 |  -18.81 2976 |  Detroit Mercy
2987  Camden Thompson           =  -2.50      213  |   -1.00 2613 |   -1.51 2951 |  -22.56 3077 |  Oakland
2988  Brendan Johnson           =  -2.51      370  |   -1.58 2972 |   -0.93 2589 |  -18.82 2977 |  Coppin St.
2989  Nick Jones                =  -2.51      218  |   -0.85 2492 |   -1.66 3008 |  -16.12 2876 |  LSU New Orleans
2990  Manning Shareef           =  -2.51      179  |   -1.06 2661 |   -1.45 2931 |  -17.38 2925 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Taj Bryant                =  -2.51      231  |   -3.13 3202 |   +0.62  935 |  -24.39 3112 |  Wagner
2992  Guzman Vasilic            =  -2.52      218  |   -0.87 2507 |   -1.65 3006 |  -16.41 2889 |  Cal Poly
2993  U-Mier Graham             =  -2.52      337  |   -1.91 3081 |   -0.62 2293 |  -12.11 2649 |  UAlbany
2994  Jordan Muller             =  -2.53      314  |   -0.48 2134 |   -2.05 3130 |   -7.72 2290 |  California Baptist
2995  Tai Hamilton              =  -2.53      109  |   -1.90 3078 |   -0.64 2314 |  -23.98 3103 |  Winthrop
2996  Devon Malcolm             =  -2.54      140  |   -3.28 3205 |   +0.75  828 |  -14.95 2820 |  UC Riverside
2997  Tanner Vogel              =  -2.54      220  |   -0.16 1840 |   -2.37 3172 |  -24.14 3106 |  Eastern Ill.
2998  Deven Bates               =  -2.54       93  |   -1.20 2746 |   -1.34 2869 |  -18.92 2984 |  Louisiana Tech
2999  Jackson Seastrunk         =  -2.54      116  |   -0.74 2382 |   -1.81 3059 |  -18.35 2957 |  Bradley
3000  Kelcy Phipps              =  -2.54      259  |   -1.44 2889 |   -1.10 2724 |  -12.91 2705 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Darius Livingston         =  -2.55      322  |   -2.22 3138 |   -0.32 1974 |  -14.80 2812 |  Robert Morris
3002  Justin Hinds              =  -2.55      144  |   -0.98 2593 |   -1.57 2983 |  -11.59 2613 |  Air Force
3003  Ace Valentine             =  -2.55      244  |   -0.94 2566 |   -1.61 2995 |  -16.76 2906 |  Robert Morris
3004  Anton Safin               =  -2.56       97  |   -1.24 2767 |   -1.32 2856 |  -20.62 3033 |  California Baptist
3005  Devin Dinkins             =  -2.56      150  |   -1.61 2987 |   -0.95 2601 |  -11.43 2604 |  Delaware
3006  Michael Collins           =  -2.56      180  |   -0.65 2311 |   -1.91 3104 |   -7.29 2248 |  Lamar University
3007  Rontavious Blackshear     =  -2.57      109  |   -1.51 2935 |   -1.05 2685 |  -21.59 3055 |  Niagara
3008  Jovan Ristic              =  -2.57      278  |   -2.16 3130 |   -0.40 2070 |  -14.37 2791 |  UMBC
3009  Shelton Henton            =  -2.57      171  |   -0.98 2599 |   -1.59 2992 |  -11.45 2607 |  Lafayette
3010  Jeremiah Kwarteng         =  -2.57      256  |   -1.65 2998 |   -0.92 2577 |  -15.62 2848 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Jo Van Buggenhout         =  -2.57       92  |   -1.53 2945 |   -1.04 2678 |  -21.61 3057 |  Sacred Heart
3012  Chandler Thomas           =  -2.58       99  |   -1.11 2693 |   -1.47 2937 |  -29.86 3169 |  N.C. Central
3013  Keith McKnight            =  -2.58      321  |   -0.68 2333 |   -1.90 3097 |   -9.11 2403 |  Quinnipiac
3014  B.J. Davis-Ray            =  -2.58      367  |   -1.84 3054 |   -0.74 2416 |   -9.06 2400 |  Northern Ky.
3015  Kedrick Osby              =  -2.58      255  |   -1.54 2950 |   -1.04 2675 |  -15.50 2843 |  LSU New Orleans
3016  Trenton Walters           =  -2.58       94  |   -1.80 3041 |   -0.78 2460 |  -26.77 3146 |  Niagara
3017  Cahmai Crosby             =  -2.58      256  |   -1.48 2915 |   -1.10 2727 |  -16.80 2907 |  Omaha
3018  Jayden Kelsey             =  -2.58      168  |   -1.33 2827 |   -1.26 2819 |  -12.46 2674 |  Binghamton
3019  Riley Parker              =  -2.59      337  |   -1.64 2993 |   -0.95 2604 |  -10.18 2499 |  Portland
3020  Adam Tokpah               =  -2.59      186  |   -2.64 3176 |   +0.05 1568 |  -30.84 3179 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  DJ Davis                  =  -2.60      173  |   -1.15 2716 |   -1.45 2932 |  -27.14 3149 |  Jackson St.
3022  Makoi Mabor Makoi         =  -2.60      241  |   -1.72 3019 |   -0.88 2534 |  -15.82 2859 |  Mercer
3023  DeAndre Williams          =  -2.61      376  |   -0.74 2392 |   -1.87 3085 |  -11.81 2633 |  Maine
3024  Christian Valarezo        =  -2.62      162  |   -0.52 2193 |   -2.10 3135 |  -15.62 2849 |  West Florida
3025  Kieran Mullen             =  -2.62      149  |   -1.98 3098 |   -0.64 2318 |  -11.02 2580 |  Fla. Atlantic
3026  Andrew Austin             =  -2.63       98  |   -1.78 3038 |   -0.85 2507 |  -29.25 3163 |  Eastern Ill.
3027  Chase Rawlins             =  -2.64      220  |   -1.35 2838 |   -1.29 2837 |   -6.29 2159 |  UC Davis
3028  Angel Montas Jr.          =  -2.65      294  |   -0.83 2467 |   -1.82 3062 |   -9.83 2472 |  Toledo
3029  Cornelius Robinson Jr.    =  -2.66      183  |   -1.69 3014 |   -0.96 2617 |  -19.42 2996 |  Hampton
3030  Langston Reynolds         =  -2.66      292  |   -1.42 2873 |   -1.24 2805 |  -13.74 2752 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Jeromy Davis              =  -2.66      259  |   -0.76 2405 |   -1.90 3100 |   -8.91 2393 |  Ga. Southern
3032  JJ Kelly                  =  -2.66      273  |   -1.23 2763 |   -1.43 2920 |  -10.81 2562 |  UTSA
3033  Darrae Goodwin            =  -2.67      341  |   -1.67 3004 |   -0.99 2640 |  -20.06 3016 |  UIW
3034  Jason Kimbrough Jr.       =  -2.67      311  |   -0.58 2245 |   -2.09 3134 |  -21.17 3046 |  Texas Southern
3035  Jordan Pennick            =  -2.68      308  |   -1.13 2705 |   -1.54 2969 |  -10.21 2503 |  Navy
3036  Tayeshawn Cunningham-Pemb =  -2.68      248  |   -1.42 2872 |   -1.26 2820 |  -10.39 2521 |  Quinnipiac
3037  Caleb Williams            =  -2.70      253  |   -0.83 2474 |   -1.86 3084 |  -18.37 2959 |  Jacksonville
3038  Trevor Hennig             =  -2.70      221  |   -1.30 2804 |   -1.41 2904 |   -7.07 2219 |  ETSU
3039  Ewan Steele               =  -2.70      128  |   -2.13 3126 |   -0.57 2253 |  -25.34 3126 |  Stonehill
3040  Titas Sargiunas           =  -2.71      351  |   -0.84 2479 |   -1.87 3086 |  -12.60 2682 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Alex Montes               =  -2.71      157  |   -0.86 2503 |   -1.85 3074 |  -27.84 3155 |  Florida A&M
3042  Victor Vanderstraeten     =  -2.71      411  |   -1.47 2909 |   -1.24 2806 |  -14.30 2785 |  NJIT
3043  Sadiku Ibine Ayo          =  -2.72      197  |   -0.98 2595 |   -1.75 3044 |  -11.19 2592 |  Iona
3044  Daniel Ntambwe            =  -2.73      185  |   -1.78 3035 |   -0.95 2603 |  -20.04 3015 |  Eastern Ill.
3045  Roderick Williams Jr      =  -2.74      144  |   -1.22 2762 |   -1.51 2955 |  -15.48 2842 |  South Alabama
3046  Royal Blue Smith          =  -2.74      130  |   -0.91 2544 |   -1.83 3066 |  -10.14 2494 |  Arkansas St.
3047  Geon Hutchins             =  -2.75      180  |   -1.89 3076 |   -0.85 2511 |  -16.47 2893 |  UNI
3048  Ibrahima Traore           =  -2.75      253  |   -2.21 3135 |   -0.54 2221 |  -14.05 2774 |  Morgan St.
3049  Ty Francis                =  -2.75      293  |   -2.78 3187 |   +0.02 1606 |  -14.38 2793 |  Le Moyne
3050  Tafara Gapare             =  -2.75      298  |   -1.93 3086 |   -0.83 2490 |  -19.49 2998 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Antonio Baker Jr.         =  -2.76       96  |   -0.71 2352 |   -2.05 3129 |  -37.44 3199 |  Florida A&M
3052  Dramane Camara            =  -2.76      245  |   -0.88 2520 |   -1.87 3091 |  -20.02 3013 |  Norfolk St.
3053  Jaden Smith               =  -2.76      163  |   -1.78 3036 |   -0.98 2630 |  -17.37 2922 |  Ball St.
3054  Jude Haigh                =  -2.78      142  |   -1.32 2823 |   -1.46 2934 |  -22.61 3078 |  Holy Cross
3055  Aaron Davis               =  -2.78      177  |   -2.20 3134 |   -0.58 2263 |  -19.20 2987 |  Hampton
3056  Nigel Thomas              =  -2.79      130  |   -1.73 3024 |   -1.06 2693 |  -36.45 3197 |  Alcorn
3057  Carlos Lopez              =  -2.79       92  |   -0.79 2430 |   -2.01 3123 |  -25.54 3129 |  Hofstra
3058  Eddie Cooke III           =  -2.81      223  |   -3.16 3203 |   +0.34 1229 |  -17.13 2918 |  Robert Morris
3059  London Maiden             =  -2.81      215  |   -2.22 3139 |   -0.59 2277 |  -20.96 3039 |  Detroit Mercy
3060  Tyler Weaver              =  -2.82      133  |   -1.65 2996 |   -1.17 2763 |  -16.55 2896 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Cam Amboree               =  -2.83      165  |   -0.83 2468 |   -2.00 3119 |  -30.72 3178 |  Southern U.
3062  Devon Arlington           =  -2.84      227  |   -2.42 3164 |   -0.42 2087 |  -16.21 2879 |  Stonehill
3063  Kahlil Singleton          =  -2.85      302  |   -1.33 2830 |   -1.52 2956 |  -14.59 2801 |  LSU New Orleans
3064  Joel Mokweza              =  -2.88       89  |   -0.62 2284 |   -2.26 3156 |  -40.53 3205 |  Florida A&M
3065  Hussain Williams          =  -2.89      194  |   -1.43 2879 |   -1.46 2935 |  -22.33 3074 |  Coppin St.
3066  Khalil Williams           =  -2.90      271  |   -1.50 2924 |   -1.40 2903 |  -15.22 2831 |  Le Moyne
3067  Joshua DeCady             =  -2.90      285  |   -1.27 2786 |   -1.63 3001 |  -12.75 2693 |  Hofstra
3068  Jordan Lowery             =  -2.91      173  |   -1.17 2732 |   -1.74 3041 |  -20.75 3037 |  Cleveland St.
3069  Mark Butler               =  -2.91      310  |   -1.26 2778 |   -1.66 3013 |  -20.36 3023 |  Rider
3070  Chris Fields Jr.          =  -2.92      422  |   -0.59 2252 |   -2.33 3168 |  -19.83 3006 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Tyler Spratt              =  -2.92      259  |   -1.56 2959 |   -1.37 2882 |  -20.53 3029 |  Detroit Mercy
3072  Devin Booker              =  -2.93      239  |   -1.25 2776 |   -1.68 3024 |  -12.62 2687 |  La Salle
3073  Keenan Garner             =  -2.94      308  |   -0.57 2237 |   -2.37 3171 |  -12.83 2700 |  Central Mich.
3074  Augustine Ekwe            =  -2.94      358  |   -1.95 3094 |   -0.99 2637 |  -16.91 2910 |  Weber St.
3075  Jayden Mott               =  -2.94      167  |   -1.99 3099 |   -0.96 2612 |  -19.68 3003 |  Central Conn. St.
3076  Willie Foster             =  -2.95      223  |   -1.55 2954 |   -1.39 2899 |  -16.09 2873 |  Northern Ky.
3077  Kendall Blue              =  -2.95      199  |   -0.49 2151 |   -2.46 3183 |   -7.00 2213 |  St. Thomas (MN)
3078  Tayshaun Wells            =  -2.95      214  |   -1.59 2983 |   -1.36 2877 |  -21.34 3048 |  Gardner-Webb
3079  Joel Cwik                 =  -2.96      198  |   -2.00 3102 |   -0.96 2614 |  -22.70 3080 |  Winthrop
3080  Jacoi Hutchinson          =  -2.96      319  |   -1.74 3028 |   -1.22 2790 |  -11.31 2597 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Drey Carter               =  -2.97      204  |   -0.22 1892 |   -2.74 3197 |  -20.69 3036 |  North Ala.
3082  Justin Page               =  -2.98      194  |   -0.71 2356 |   -2.27 3160 |  -29.96 3170 |  Southern U.
3083  Xavier Istomin-Monroe     =  -2.98      148  |   -0.98 2598 |   -2.00 3121 |  -28.68 3159 |  Detroit Mercy
3084  Denver Anglin             =  -2.98      343  |   -0.81 2458 |   -2.17 3145 |   -9.96 2482 |  Merrimack
3085  Jah-Mel Bruce             =  -2.99      185  |   -1.46 2898 |   -1.53 2966 |  -20.32 3021 |  Nicholls
3086  Khayri Dunn               =  -2.99      209  |   -0.58 2244 |   -2.42 3177 |  -17.48 2927 |  UNC Asheville
3087  James Dyson-Merwe         =  -3.00       97  |   -1.28 2798 |   -1.72 3031 |  -23.05 3084 |  Evansville
3088  Jaden Ellis               =  -3.00      132  |   -1.47 2901 |   -1.53 2967 |  -18.67 2972 |  Army West Point
3089  Teon Tindal               =  -3.01      138  |   -1.22 2761 |   -1.78 3051 |  -19.37 2994 |  South Carolina St.
3090  Cole Farrell              =  -3.02      211  |   -1.99 3100 |   -1.03 2673 |  -16.07 2868 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Kaden Rickard             =  -3.03      141  |   -1.41 2871 |   -1.61 2996 |   -9.86 2473 |  Kennesaw St.
3092  Ryan Archey               =  -3.03      181  |   -1.24 2769 |   -1.79 3055 |  -23.48 3095 |  N.C. Central
3093  Trent Edwards             =  -3.03      324  |   -2.92 3194 |   -0.11 1752 |  -14.65 2805 |  Morgan St.
3094  Bobby Gardner             =  -3.04      347  |   -2.02 3105 |   -1.02 2664 |  -25.02 3122 |  UMES
3095  Paul McMillan IV          =  -3.04      270  |   -1.30 2814 |   -1.74 3038 |  -23.38 3090 |  Alabama St.
3096  Jayme Mitchell Jr.        =  -3.04      153  |   -2.76 3186 |   -0.29 1939 |  -22.14 3070 |  Hampton
3097  Kehlin Farooq             =  -3.05      253  |   -0.55 2217 |   -2.50 3188 |  -23.90 3101 |  Texas Southern
3098  Jordan Skyers             =  -3.05      379  |   -1.39 2860 |   -1.66 3011 |  -17.59 2931 |  Norfolk St.
3099  Kobe Edwards              =  -3.08      100  |   -1.41 2869 |   -1.67 3018 |  -21.91 3064 |  Col. of Charleston
3100  AJ Dent                   =  -3.09      309  |   -2.68 3180 |   -0.41 2077 |  -14.90 2816 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Alphonzo Billups III      =  -3.10      357  |   -1.14 2713 |   -1.96 3112 |   -7.48 2266 |  Longwood
3102  Christian Richardson      =  -3.10      183  |   -0.97 2590 |   -2.13 3143 |  -37.56 3200 |  Alcorn
3103  Shaedon Simpson           =  -3.10      120  |   -1.85 3064 |   -1.25 2815 |  -23.96 3102 |  Saint Peter's
3104  Gabe Pickens              =  -3.10      120  |   -1.45 2893 |   -1.66 3007 |  -22.49 3076 |  New Mexico St.
3105  Arman Madi                =  -3.12      120  |   -2.22 3137 |   -0.90 2567 |  -24.57 3116 |  Sacramento St.
3106  Devin Davenport           =  -3.13      133  |   -1.87 3071 |   -1.26 2817 |  -33.00 3187 |  Eastern Ill.
3107  Tyrell Bowles             =  -3.13      272  |   -2.50 3167 |   -0.63 2302 |  -17.67 2934 |  LIU
3108  Cortez Graham-Howard      =  -3.15      136  |   -1.72 3017 |   -1.43 2917 |  -28.86 3160 |  North Ala.
3109  Devin Ceaser              =  -3.17      225  |   -2.65 3177 |   -0.52 2200 |  -16.95 2913 |  UMBC
3110  Rob Diaz III              =  -3.17      303  |   -1.09 2683 |   -2.08 3132 |  -14.20 2780 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Armari Carraway           =  -3.17      139  |   -1.17 2733 |   -2.00 3120 |  -27.04 3148 |  Chicago St.
3112  Calvin Sirmans            =  -3.18      297  |   -1.27 2790 |   -1.92 3106 |  -31.24 3182 |  Alcorn
3113  Lance Stone               =  -3.19      222  |   -1.53 2946 |   -1.66 3012 |  -22.24 3071 |  Detroit Mercy
3114  John Kelly                =  -3.19      260  |   -2.61 3172 |   -0.58 2269 |  -18.92 2985 |  NJIT
3115  Juaquin Dixon             =  -3.20      168  |   -2.35 3154 |   -0.85 2512 |  -24.33 3108 |  West Ga.
3116  Josiah Dunham             =  -3.20      189  |   -1.68 3009 |   -1.52 2960 |  -18.85 2978 |  Southern Ind.
3117  Khalil Farmer             =  -3.22      331  |   -1.33 2829 |   -1.89 3092 |  -19.94 3010 |  Rider
3118  Godswill Erheriene        =  -3.22      317  |   -1.09 2680 |   -2.13 3141 |  -21.43 3051 |  UIW
3119  Chase Dawson              =  -3.24      337  |   -0.77 2412 |   -2.47 3185 |  -14.06 2775 |  Morehead St.
3120  Tymias Williams           =  -3.27      333  |   -1.95 3093 |   -1.33 2859 |  -27.69 3154 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  DeAndre Craig             =  -3.30      307  |   -0.53 2195 |   -2.77 3200 |  -10.34 2517 |  Purdue Fort Wayne
3122  Daveyon Lydner            =  -3.31      124  |   -1.88 3073 |   -1.43 2921 |  -29.45 3164 |  Coppin St.
3123  Nathan Ojukwu             =  -3.32      130  |   -0.99 2606 |   -2.33 3165 |  -25.99 3137 |  Northwestern St.
3124  Marko Markovic            =  -3.33      105  |   -2.55 3169 |   -0.78 2457 |  -30.09 3172 |  East Texas A&M
3125  Ralph Martino Jr.         =  -3.34      211  |   -1.45 2894 |   -1.89 3094 |  -28.87 3161 |  Florida A&M
3126  Everett Barnes            =  -3.34      163  |   -2.23 3143 |   -1.11 2731 |  -23.27 3089 |  Loyola Maryland
3127  Tory James Jr.            =  -3.35      204  |   -1.63 2992 |   -1.72 3033 |  -31.21 3181 |  Mississippi Val.
3128  Anthony Arrington, Jr.    =  -3.36      290  |   -1.25 2775 |   -2.11 3139 |  -15.74 2857 |  Mount St. Mary's
3129  Khalil Badru              =  -3.39      225  |   -0.47 2127 |   -2.92 3203 |  -14.29 2784 |  Vermont
3130  Victor Ezeh               =  -3.40      276  |   -2.72 3182 |   -0.67 2347 |  -25.77 3132 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Tristen Wilson            =  -3.40      308  |   -2.64 3175 |   -0.76 2435 |  -15.36 2837 |  Holy Cross
3132  Jermaine Coleman          =  -3.41      132  |   -1.84 3055 |   -1.57 2986 |  -26.56 3141 |  Youngstown St.
3133  Bahsil Laster             =  -3.41      361  |   -1.67 3005 |   -1.74 3037 |  -18.56 2967 |  Norfolk St.
3134  Ben Kalonji               =  -3.42      221  |   -2.63 3173 |   -0.79 2465 |  -21.91 3063 |  Chicago St.
3135  Zach Kraft                =  -3.42      244  |   -1.17 2734 |   -2.25 3155 |  -11.83 2635 |  North Dakota
3136  Matt Anglo                =  -3.43      146  |   -1.21 2756 |   -2.22 3151 |  -35.47 3196 |  Mississippi Val.
3137  Gideon Ekukwai            =  -3.44      190  |   -1.30 2806 |   -2.14 3144 |  -15.16 2829 |  Delaware St.
3138  Michael Wilson Jr.        =  -3.45      401  |   -1.94 3089 |   -1.51 2953 |  -16.88 2909 |  Canisius
3139  Mike James                =  -3.46      225  |   -1.76 3030 |   -1.69 3026 |  -27.62 3152 |  Alabama St.
3140  Andre Pasha               =  -3.47      298  |   -2.41 3162 |   -1.06 2692 |  -14.76 2809 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Dorian McMillian          =  -3.48      345  |   -2.82 3190 |   -0.66 2335 |  -24.01 3105 |  Jackson St.
3142  Danny Stephens            =  -3.48      239  |   -2.56 3170 |   -0.92 2582 |  -16.42 2890 |  Western Ill.
3143  Rex Stirling              =  -3.49      117  |   -1.80 3040 |   -1.69 3027 |  -33.26 3188 |  Jacksonville
3144  Tayvion Tangiora          =  -3.53      140  |   -2.34 3153 |   -1.19 2774 |  -24.24 3107 |  Morehead St.
3145  Jacen Holloway            =  -3.57      332  |   -2.75 3184 |   -0.82 2487 |   -9.77 2463 |  Army West Point
3146  James Jones               =  -3.59      229  |   -2.93 3195 |   -0.66 2332 |  -18.36 2958 |  Central Conn. St.
3147  Deondrea Lindsey          =  -3.61      178  |   -2.54 3168 |   -1.07 2697 |  -18.40 2961 |  Tennessee St.
3148  Ries Naugle               =  -3.61      364  |   -2.08 3117 |   -1.54 2968 |  -13.52 2739 |  USC Upstate
3149  Geoff Sprouse             =  -3.63      348  |   -2.70 3181 |   -0.93 2584 |  -17.94 2945 |  Mercyhurst
3150  Elijah Elliott            =  -3.64      244  |   -1.81 3045 |   -1.83 3068 |  -15.84 2860 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Trenton Ruth              =  -3.64      235  |   -2.11 3122 |   -1.53 2964 |  -19.27 2990 |  Stonehill
3152  Jahmari Hamilton-Brown    =  -3.65      157  |   -2.15 3128 |   -1.50 2950 |  -45.96 3210 |  Ark.-Pine Bluff
3153  Jalen Brown               =  -3.66      200  |   -2.26 3144 |   -1.40 2902 |  -21.86 3062 |  Montana
3154  Kaden Stuckey             =  -3.66      146  |   -1.34 2831 |   -2.33 3166 |  -30.15 3173 |  Le Moyne
3155  Brandon Weston            =  -3.67      217  |   -1.56 2961 |   -2.10 3137 |  -17.15 2919 |  Southern Miss.
3156  Braylhan Thomas           =  -3.67      184  |   -2.03 3107 |   -1.64 3003 |  -35.40 3195 |  Alcorn
3157  Carter Berg-McLean        =  -3.68      269  |   -2.04 3108 |   -1.63 3002 |  -17.68 2935 |  Loyola Maryland
3158  Malek Robinson            =  -3.69      296  |   -2.13 3125 |   -1.56 2978 |  -19.46 2997 |  Chicago St.
3159  Braylon Johnson           =  -3.70      195  |   -1.29 2803 |   -2.41 3174 |  -41.45 3208 |  Ark.-Pine Bluff
3160  Mario Tatum, Jr.          =  -3.70      369  |   -1.83 3052 |   -1.87 3090 |  -16.36 2885 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Flash Burton              =  -3.73      294  |   -2.28 3146 |   -1.45 2933 |  -17.51 2928 |  UMBC
3162  Aidan Richard             =  -3.74      320  |   -3.30 3207 |   -0.44 2110 |  -15.77 2858 |  Holy Cross
3163  Jackson Skipper           =  -3.74      181  |   -1.78 3034 |   -1.96 3114 |  -25.23 3125 |  Gardner-Webb
3164  Davius Loury              =  -3.74      156  |   -2.63 3174 |   -1.11 2733 |  -29.49 3165 |  Chicago St.
3165  Nikk Williams             =  -3.74      193  |   -3.11 3201 |   -0.63 2307 |  -31.85 3185 |  Jackson St.
3166  Chandler Davis            =  -3.76      200  |   -2.36 3158 |   -1.39 2898 |  -29.81 3168 |  Florida A&M
3167  JR Bartelus               =  -3.76      189  |   -2.81 3189 |   -0.95 2602 |  -21.82 3061 |  North Florida
3168  Nate Fouts                =  -3.77      305  |   -2.04 3110 |   -1.73 3035 |  -20.34 3022 |  Canisius
3169  Grant Whitaker            =  -3.79      141  |   -1.38 2850 |   -2.41 3176 |  -28.35 3157 |  Bellarmine
3170  Luke Mayberry             =  -3.86      141  |   -2.75 3185 |   -1.10 2726 |  -25.08 3123 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Jesse Mcintosh            =  -3.88      163  |   -0.46 2124 |   -3.42 3211 |  -24.35 3110 |  William & Mary
3172  Tajae Jones               =  -3.88      160  |   -2.89 3192 |   -1.00 2644 |  -35.31 3193 |  Wagner
3173  Juok Riak                 =  -3.92      148  |   -1.26 2782 |   -2.66 3194 |  -29.67 3166 |  Southern Utah
3174  Nicholas McLean           =  -3.93      181  |   -1.47 2902 |   -2.46 3184 |  -21.38 3050 |  Queens (NC)
3175  Rayvon Griffith           =  -3.95      195  |   -0.36 2021 |   -3.58 3212 |  -21.55 3053 |  Cleveland St.
3176  Karris Bilal              =  -3.98      396  |   -2.74 3183 |   -1.24 2807 |  -21.91 3065 |  Texas Southern
3177  Darrion Sutton            =  -4.03      208  |   -1.35 2836 |   -2.68 3196 |  -25.42 3127 |  Southeast Mo. St.
3178  Jahseem Felton            =  -4.03      136  |   -1.84 3053 |   -2.20 3149 |  -40.91 3206 |  Alcorn
3179  Josh Pratt                =  -4.04      261  |   -2.01 3103 |   -2.04 3127 |   -6.28 2157 |  Columbia
3180  MACALEAB.RICH             =  -4.07      140  |   -2.28 3147 |   -1.79 3054 |  -46.53 3212 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Vince Buzelis             =  -4.07      330  |   -1.81 3043 |   -2.26 3158 |  -11.06 2585 |  South Dakota
3182  Chas Lewless              =  -4.09      292  |   -1.87 3070 |   -2.22 3152 |  -22.30 3073 |  West Ga.
3183  Alvin Cole                =  -4.11      254  |   -3.02 3199 |   -1.09 2714 |  -30.23 3174 |  UMES
3184  Jaden Miller              =  -4.13      172  |   -0.89 2524 |   -3.24 3210 |  -33.54 3189 |  Eastern Ill.
3185  Deraje Agbaosi            =  -4.16      326  |   -2.90 3193 |   -1.26 2822 |  -20.12 3018 |  Mercyhurst
3186  Ben Pearce                =  -4.18      324  |   -2.23 3140 |   -1.95 3111 |  -13.58 2743 |  Manhattan
3187  Daniel Dormu              =  -4.18      217  |   -2.07 3116 |   -2.11 3140 |  -32.19 3186 |  Southern U.
3188  Trey Thomas               =  -4.21      323  |   -2.35 3155 |   -1.86 3082 |  -31.05 3180 |  Alcorn
3189  Jai’chaunn Hayes          =  -4.22      297  |   -2.01 3104 |   -2.20 3150 |  -39.94 3203 |  Ark.-Pine Bluff
3190  Kean Webb                 =  -4.24      212  |   -2.40 3161 |   -1.83 3071 |  -24.38 3111 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Pavle Stosic              =  -4.27      140  |   -1.52 2936 |   -2.76 3199 |  -30.33 3176 |  FDU
3192  Treven Raymon             =  -4.28      167  |   -2.45 3165 |   -1.84 3072 |  -21.58 3054 |  South Carolina St.
3193  Drew McKenna              =  -4.29      236  |   -3.27 3204 |   -1.03 2665 |  -17.64 2932 |  New Hampshire
3194  Clarence Massamba         =  -4.30      227  |   -2.04 3109 |   -2.26 3157 |  -10.60 2535 |  UC Davis
3195  Bryce Baker               =  -4.30      359  |   -1.10 2686 |   -3.20 3209 |  -22.11 3069 |  Rider
3196  Gabriel Martinez          =  -4.38      289  |   -1.89 3077 |   -2.48 3186 |  -31.81 3184 |  Mississippi Val.
3197  CJ Smith                  =  -4.38      282  |   -1.79 3039 |   -2.59 3191 |  -39.68 3202 |  Ark.-Pine Bluff
3198  Micah Bell                =  -4.45      209  |   -2.42 3163 |   -2.03 3126 |  -31.37 3183 |  Prairie View
3199  Patrick O'Brien           =  -4.54      194  |   -3.73 3212 |   -0.81 2480 |  -25.99 3138 |  Bucknell
3200  Dayjaun Anderson          =  -4.62      431  |   -1.65 2995 |   -2.97 3207 |  -20.42 3024 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Josh Powell               =  -4.70      194  |   -2.34 3152 |   -2.36 3170 |  -40.07 3204 |  Alcorn
3202  Killian Gribben           =  -4.78      186  |   -2.95 3196 |   -1.83 3063 |  -26.70 3143 |  Maine
3203  Markus Blackwell          =  -4.90      111  |   -3.32 3208 |   -1.57 2988 |  -45.98 3211 |  Eastern Ill.
3204  Daisean Williford         =  -4.94      333  |   -2.05 3112 |   -2.89 3202 |  -27.60 3151 |  Florida A&M
3205  Marqueas Bell             =  -5.00      240  |   -2.05 3113 |   -2.95 3206 |  -24.58 3117 |  Southeast Mo. St.
3206  Clinton Efinda            =  -5.01      395  |   -2.06 3115 |   -2.95 3205 |  -19.66 3001 |  Canisius
3207  Jaden Kempson             =  -5.09      343  |   -3.72 3211 |   -1.37 2883 |  -27.68 3153 |  Florida A&M
3208  Preist Ryan               =  -5.11      387  |   -3.08 3200 |   -2.03 3125 |  -20.14 3019 |  Canisius
3209  Jalen Tatum               =  -5.16      405  |   -3.28 3206 |   -1.87 3089 |  -38.01 3201 |  Ark.-Pine Bluff
3210  Kalli Johnson             =  -5.44      243  |   -2.36 3157 |   -3.08 3208 |  -43.90 3209 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Ma'Kye Taylor             =  -5.66      288  |   -2.98 3198 |   -2.67 3195 |  -37.36 3198 |  Alcorn
3212  Saadiq Moore              =  -6.55      277  |   -4.03 3213 |   -2.52 3189 |  -35.39 3194 |  UMES
3213  Creed Williamson          =  -7.40      323  |   -3.56 3209 |   -3.83 3213 |  -47.98 3213 |  Ark.-Pine Bluff
```
