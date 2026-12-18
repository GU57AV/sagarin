# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-17. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 17 Thursday, 1950 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 89+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 69.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.63      349  |   +2.98   47 |   +3.65    5 |  +31.30   13 |  Vanderbilt
   2  Motiejus Krivas           =  +6.50      329  |   +4.01    8 |   +2.48   52 |  +24.01   86 |  Arizona
   3  Pryce Sandfort            =  +6.46      378  |   +5.15    1 |   +1.31  420 |  +24.49   72 |  Nebraska
   4  Quentin Coleman           =  +6.41      303  |   +4.78    3 |   +1.63  241 |  +31.28   14 |  Illinois
   5  Quinn Ellis               =  +6.35      409  |   +3.35   24 |   +3.00   17 |  +21.50  148 |  St. John's (NY)
   6  Dedan Thomas Jr.          =  +5.84      365  |   +3.35   22 |   +2.49   51 |  +23.61   94 |  Houston
   7  Dallin Hall               =  +5.67      365  |   +4.14    6 |   +1.53  290 |  +28.88   24 |  Utah St.
   8  Andrej Stojakovic         =  +5.64      304  |   +5.02    2 |   +0.62  944 |  +30.63   16 |  Illinois
   9  Mason Falslev             =  +5.60      353  |   +4.15    5 |   +1.45  339 |  +29.29   22 |  Utah St.
  10  Brady Koehler             =  +5.50      380  |   +4.23    4 |   +1.27  439 |  +17.67  279 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Caleb Holt                =  +5.42      362  |   +3.35   23 |   +2.06  118 |  +20.12  189 |  Arizona
  12  Austin Goosby             =  +5.41      349  |   +1.99  229 |   +3.43    9 |  +26.50   41 |  Texas
  13  Tounde Yessoufou          =  +5.41      313  |   +1.83  274 |   +3.58    6 |  +23.68   90 |  St. John's (NY)
  14  Robert Wright III         =  +5.27      256  |   +3.91   10 |   +1.36  393 |  +26.23   45 |  BYU
  15  Donovan Dent              =  +5.27      386  |   +2.40  122 |   +2.87   26 |  +22.13  123 |  LSU
  16  Shelton Henderson         =  +5.26      397  |   +1.00  709 |   +4.26    2 |  +25.47   58 |  Miami (FL)
  17  Tomislav Ivisic           =  +5.24      266  |   +3.70   14 |   +1.54  284 |  +33.14    7 |  Illinois
  18  Jaeden Mustaf             =  +5.12      317  |   +2.40  121 |   +2.72   32 |  +25.68   55 |  Indiana
  19  Zavier Zens               =  +5.10      264  |   +3.45   18 |   +1.65  231 |  +31.06   15 |  Illinois
  20  Sebastian Williams-Adams  =  +5.07      266  |   +2.81   60 |   +2.26   78 |  +32.51   10 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Cruz Davis                =  +5.00      374  |   +1.04  678 |   +3.96    3 |  +22.79  107 |  Texas Tech
  22  Peter Bandelj             =  +4.97      262  |   +1.86  264 |   +3.10   15 |  +21.06  163 |  Nevada
  23  Brayden Shorter           =  +4.93      291  |   +2.29  146 |   +2.64   37 |  +27.68   32 |  Murray St.
  24  Urban Klavzar             =  +4.91      261  |   +2.97   48 |   +1.94  142 |  +21.54  144 |  Florida
  25  Baba Oladotun             =  +4.91      216  |   +2.00  224 |   +2.91   23 |  +21.46  149 |  Maryland
  26  Ethan Brown               =  +4.91      319  |   +3.04   42 |   +1.88  160 |  +29.34   21 |  Illinois
  27  Johann Grünloh            =  +4.91      356  |   +1.78  301 |   +3.13   14 |  +23.60   95 |  Virginia
  28  Brent Bland               =  +4.90      206  |   +2.99   46 |   +1.92  147 |  +33.98    3 |  Miami (FL)
  29  Darren Harris             =  +4.85      326  |   +3.77   12 |   +1.08  562 |  +24.72   70 |  Indiana
  30  Cayden Boozer             =  +4.82      281  |   +2.17  171 |   +2.64   38 |  +22.32  118 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Michael Ruzic             =  +4.81      260  |   +2.58   87 |   +2.23   84 |  +27.23   36 |  LSU
  32  Caleb Gaskins             =  +4.79      267  |   +1.58  383 |   +3.21   11 |  +32.72    9 |  Miami (FL)
  33  Tre Singleton             =  +4.77      318  |   +1.44  441 |   +3.33   10 |  +22.26  120 |  Iowa St.
  34  Simon Majok               =  +4.77      180  |   +1.61  367 |   +3.15   13 |  +26.83   39 |  Nevada
  35  Royce Parham              =  +4.75      335  |   +2.70   72 |   +2.04  123 |  +21.55  143 |  Marquette
  36  Ben Henshall              =  +4.73      267  |   +2.39  125 |   +2.33   72 |  +25.93   50 |  Ole Miss
  37  Joseph Tugler             =  +4.73      313  |   +2.87   53 |   +1.86  165 |  +22.11  125 |  Houston
  38  Ace Glass III             =  +4.69      266  |   +2.43  117 |   +2.26   79 |  +31.59   12 |  Vanderbilt
  39  Jeremy Dent-Smith         =  +4.68      337  |   +3.80   11 |   +0.88  727 |  +13.99  447 |  Saint Mary's (CA)
  40  Tre White                 =  +4.66      329  |   +2.29  144 |   +2.37   62 |  +18.57  246 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Dovydas Butka             =  +4.65      359  |   +2.24  156 |   +2.42   57 |  +17.16  297 |  Boise St.
  42  Tyran Stokes              =  +4.64      257  |   +2.04  216 |   +2.60   43 |  +20.93  168 |  Kansas
  43  Brandon Williams          =  +4.63      188  |   +2.74   68 |   +1.89  155 |  +33.77    4 |  UCLA
  44  Tamin Lipsey              =  +4.60      327  |   +0.12 1564 |   +4.49    1 |  +22.53  114 |  Iowa St.
  45  Asim Djulovic             =  +4.58      333  |   +3.38   20 |   +1.20  471 |  +16.72  314 |  Butler
  46  Jake Hall                 =  +4.54      321  |   +2.37  129 |   +2.18   95 |  +15.47  376 |  New Mexico
  47  Thijs De Ridder           =  +4.54      323  |   +2.73   70 |   +1.81  176 |  +24.34   78 |  Virginia
  48  Narcisse Ngoy             =  +4.53      177  |   +1.08  650 |   +3.45    8 |  +30.56   18 |  Auburn
  49  Lincoln Williams          =  +4.53      179  |   +3.37   21 |   +1.15  504 |  +33.71    5 |  Illinois
  50  Amari Allen               =  +4.51      390  |   +3.13   36 |   +1.38  384 |   +8.94  805 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Kevair Kennedy            =  +4.51      389  |   +3.13   37 |   +1.38  380 |  +19.28  217 |  Wake Forest
  52  J.P. Estrella             =  +4.48      337  |   +3.57   16 |   +0.91  700 |  +11.86  591 |  Michigan
  53  Ryan Prather Jr.          =  +4.46      325  |   +2.14  189 |   +2.32   73 |  +22.02  127 |  Iowa St.
  54  Jaylen Petty              =  +4.45      311  |   +2.55   94 |   +1.90  151 |  +22.35  117 |  UCLA
  55  Jeremy Fears Jr.          =  +4.41      321  |   +1.83  276 |   +2.58   45 |  +18.35  253 |  Michigan St.
  56  Sadiq White Jr.           =  +4.41      273  |   +2.47  110 |   +1.94  143 |  +22.70  108 |  Syracuse
  57  Eric Dailey Jr.           =  +4.38      309  |   +1.91  254 |   +2.48   53 |  +22.63  109 |  UCLA
  58  Adrien Stevens            =  +4.36      305  |   +2.56   91 |   +1.79  182 |  +21.53  145 |  Marquette
  59  Stefan Vaaks              =  +4.36      284  |   +3.26   31 |   +1.09  549 |  +28.97   23 |  Illinois
  60  JJ Andrews                =  +4.34      213  |   +2.40  124 |   +1.95  141 |  +24.82   68 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  John Mobley Jr.           =  +4.33      386  |   +3.29   29 |   +1.04  592 |  +12.48  549 |  Ohio St.
  62  David Punch               =  +4.32      347  |   +2.78   63 |   +1.54  285 |  +23.53   97 |  Texas
  63  Isaiah Johnson            =  +4.30      362  |   +2.09  202 |   +2.21   92 |  +21.62  140 |  Texas
  64  Damarion Dennis           =  +4.27      234  |   +1.34  498 |   +2.93   22 |  +28.24   27 |  Texas Tech
  65  Alijah Arenas             =  +4.27      400  |   +2.13  193 |   +2.14  103 |  +16.37  331 |  Southern California
  66  Sam Lewis                 =  +4.26      332  |   +1.92  248 |   +2.34   69 |  +23.25   99 |  Virginia
  67  Sananda Fru               =  +4.23      273  |   +0.72  954 |   +3.51    7 |  +23.62   93 |  Marquette
  68  Toni Bryant               =  +4.21      289  |   +1.97  238 |   +2.24   82 |  +23.15  101 |  Missouri
  69  Chase Foster              =  +4.21      345  |   +2.78   62 |   +1.42  357 |  +17.59  282 |  Pittsburgh
  70  Jalil Bethea              =  +4.19      239  |   +2.21  163 |   +1.98  131 |  +21.28  156 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jamichael Stillwell       =  +4.17      243  |   +1.28  539 |   +2.89   24 |  +24.14   83 |  Texas Tech
  72  Braylon Mullins           =  +4.15      303  |   +3.10   39 |   +1.05  584 |  +19.61  204 |  UConn
  73  Cale Jacobsen             =  +4.15      326  |   +1.05  669 |   +3.09   16 |  +21.06  164 |  Nebraska
  74  Kashie Natt               =  +4.14      342  |   +2.83   58 |   +1.31  416 |  +18.32  255 |  Oklahoma St.
  75  Josh Clark                =  +4.13      165  |   +2.65   80 |   +1.49  317 |  +29.73   20 |  Marquette
  76  Adonis Ratliff            =  +4.13      226  |   +2.49  103 |   +1.64  237 |  +23.84   88 |  Southern California
  77  Adam Clark                =  +4.12      354  |   +2.22  161 |   +1.90  149 |  +21.20  160 |  Ole Miss
  78  Martin Somerville         =  +4.12      244  |   +2.61   83 |   +1.51  306 |  +25.01   67 |  West Virginia
  79  Layden Blocker            =  +4.10      310  |   +1.35  491 |   +2.75   30 |  +18.05  268 |  DePaul
  80  Isaac Asuma               =  +4.10      357  |   +1.93  247 |   +2.17   97 |  +15.04  399 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Tae Simmons               =  +4.09      224  |   +3.33   26 |   +0.76  821 |  +20.85  170 |  San Diego St.
  82  Ben Hammond               =  +4.09      331  |   +2.36  130 |   +1.72  205 |  +18.99  230 |  Virginia Tech
  83  Matas Vokietaitis         =  +4.08      327  |   +1.41  456 |   +2.67   36 |  +24.44   73 |  Texas
  84  Amadou Seini              =  +4.07      163  |   +1.58  382 |   +2.49   50 |  +30.61   17 |  West Virginia
  85  Jermaine O'Neal Jr.       =  +4.06      143  |   +2.34  134 |   +1.72  204 |  +35.77    2 |  SMU
  86  Jayden Ross               =  +4.04      321  |   +1.98  233 |   +2.06  120 |  +19.45  212 |  UConn
  87  Jordan Scott              =  +4.02      266  |   +1.69  335 |   +2.33   70 |  +17.56  285 |  Michigan St.
  88  Moustapha Thiam           =  +4.02      230  |   +2.64   82 |   +1.38  379 |  +15.18  393 |  Michigan
  89  Thomas Dowd               =  +4.01      270  |   +0.82  867 |   +3.19   12 |  +21.61  141 |  Auburn
  90  Thomas Haugh              =  +4.00      350  |   +3.17   35 |   +0.83  763 |  +14.78  411 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Ivan Kharchenkov          =  +4.00      351  |   +2.45  115 |   +1.55  274 |  +16.21  339 |  Arizona
  92  Mihailo Petrovic          =  +3.99      213  |   +1.00  712 |   +2.99   18 |  +18.22  259 |  Seton Hall
  93  Elijah Perryman           =  +3.99      192  |   +2.59   86 |   +1.40  369 |  +26.12   47 |  Cincinnati
  94  Chandler Bing             =  +3.99      280  |   +2.88   52 |   +1.11  535 |  +28.85   25 |  Vanderbilt
  95  Jacob Walker              =  +3.97      333  |   +2.26  153 |   +1.71  208 |  +18.42  252 |  Oklahoma St.
  96  Cooper Koch               =  +3.96      305  |   +2.26  152 |   +1.71  215 |  +19.11  225 |  Iowa
  97  Braden Huff               =  +3.96      314  |   +2.20  165 |   +1.76  191 |  +12.82  522 |  Gonzaga
  98  Jason Rivera-Torres       =  +3.96      264  |   +1.17  601 |   +2.79   28 |  +21.09  161 |  High Point
  99  Blake Barkley             =  +3.95      233  |   +2.17  172 |   +1.78  189 |  +19.90  198 |  Grand Canyon
 100  Kael Combs                =  +3.93      225  |   +2.67   78 |   +1.27  438 |  +21.86  133 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Miles Sadler              =  +3.92      328  |   +2.75   66 |   +1.17  488 |  +20.26  186 |  West Virginia
 102  Brandon Bass Jr.          =  +3.90      222  |   +2.78   64 |   +1.12  523 |  +22.48  115 |  Florida St.
 103  Abdi Bashir Jr.           =  +3.84      266  |   +2.73   69 |   +1.11  529 |  +25.01   66 |  LSU
 104  Santiago Trouet           =  +3.84      227  |   +1.42  450 |   +2.42   56 |  +26.06   48 |  Ole Miss
 105  Nojus Indrusaitis         =  +3.83      294  |   +3.08   40 |   +0.75  842 |  +14.44  429 |  California
 106  Robert Fields             =  +3.82      307  |   +2.51  100 |   +1.31  421 |  +20.74  173 |  Texas St.
 107  Patrick Ngongba           =  +3.82      282  |   +0.99  722 |   +2.83   27 |  +18.00  270 |  Duke
 108  Tyler Tejada              =  +3.82      284  |   +2.39  126 |   +1.43  352 |  +20.43  182 |  Cincinnati
 109  Leroy Blyden Jr.          =  +3.81      320  |   +1.20  587 |   +2.61   41 |  +17.59  283 |  Kansas
 110  Bryce Lindsay             =  +3.78      286  |   +2.85   56 |   +0.93  687 |  +22.37  116 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Chance Gladden            =  +3.77      271  |   +4.03    7 |   -0.26 1913 |  +17.03  301 |  San Diego St.
 112  Baye Ndongo               =  +3.76      363  |   +2.15  180 |   +1.61  249 |  +15.99  350 |  Pittsburgh
 113  Jalen Shelley             =  +3.76      309  |   +2.77   65 |   +0.99  632 |  +19.66  201 |  Texas A&M
 114  Hampton Sanders           =  +3.76      268  |   +2.96   49 |   +0.79  791 |  +16.31  335 |  Columbia
 115  Ryan Moesch               =  +3.74      312  |   +2.14  188 |   +1.60  253 |  +20.90  169 |  Syracuse
 116  Mason Williams            =  +3.74      267  |   +2.16  178 |   +1.58  264 |  +17.98  271 |  Seattle U
 117  Keanu Dawes               =  +3.73      234  |   +1.99  228 |   +1.74  195 |  +20.83  172 |  Kansas
 118  Daniel Freitag            =  +3.71      355  |   +3.27   30 |   +0.44 1133 |  +20.07  193 |  Oregon St.
 119  Leonardo Marangon         =  +3.71      190  |   +1.36  487 |   +2.36   64 |  +18.96  232 |  Providence
 120  Zak Smrekar               =  +3.70      367  |   +2.35  132 |   +1.35  394 |  +15.39  380 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Luka Bogavac              =  +3.70      183  |   +1.73  320 |   +1.97  134 |  +23.57   96 |  Oklahoma St.
 122  Silas Demary Jr.          =  +3.69      338  |   +2.34  133 |   +1.35  397 |  +17.29  293 |  UConn
 123  Joe Philon III            =  +3.67      222  |   +2.44  116 |   +1.23  451 |  +25.70   54 |  UCLA
 124  Mike McNair, Jr.          =  +3.66      316  |   +2.52   97 |   +1.14  514 |  +12.56  541 |  Maryland
 125  Brandon Benjamin          =  +3.66      238  |   +1.61  370 |   +2.05  122 |  +21.21  159 |  Boston College
 126  Coen Carr                 =  +3.65      238  |   +1.73  318 |   +1.92  145 |  +19.64  202 |  Michigan St.
 127  Leon Bond III             =  +3.64      175  |   +1.20  586 |   +2.44   55 |  +25.22   62 |  Iowa St.
 128  Adam Olsen                =  +3.63      255  |   +1.46  426 |   +2.17   98 |  +20.93  166 |  Auburn
 129  Davi Remagen              =  +3.62      315  |   +2.46  111 |   +1.16  497 |   +9.36  768 |  UT Martin
 130  Javan Buchanan            =  +3.61      224  |   +1.83  270 |   +1.78  188 |  +24.03   85 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Trey Kaufman-Renn         =  +3.61      289  |   +0.97  736 |   +2.64   39 |  +18.10  265 |  Kansas
 132  Nikola Kusturica          =  +3.60      321  |   +1.72  323 |   +1.88  159 |  +19.83  199 |  UCLA
 133  Semaj Stampley            =  +3.58      210  |   +3.59   15 |   -0.01 1650 |  +16.33  332 |  South Dakota St.
 134  Justin Ray                =  +3.57      316  |   +3.92    9 |   -0.35 2010 |  +19.25  219 |  Wake Forest
 135  Brayden Fagbemi           =  +3.57      140  |   +0.96  741 |   +2.60   42 |  +26.84   38 |  UC Davis
 136  Jackson Shelstad          =  +3.56      392  |   +1.31  520 |   +2.25   81 |  +10.09  729 |  Louisville
 137  Trevan Leonhardt          =  +3.56      206  |   +2.48  105 |   +1.08  560 |  +27.75   31 |  Nebraska
 138  Tim Ibukunoluwa           =  +3.55      471  |   +2.38  127 |   +1.17  492 |  +10.07  733 |  Siena
 139  Gavin Hightower           =  +3.55      225  |   -0.31 1991 |   +3.86    4 |  +18.48  250 |  Providence
 140  Trevin Jirak              =  +3.54      227  |   +2.69   74 |   +0.85  745 |  +22.24  121 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  JJ Mandaquit              =  +3.54      353  |   +1.83  279 |   +1.71  209 |  +16.19  340 |  Arizona
 142  Kur Teng                  =  +3.52      172  |   +2.66   79 |   +0.86  740 |  +24.09   84 |  Michigan St.
 143  BJ Davis                  =  +3.52      361  |   +1.13  624 |   +2.39   59 |  +11.55  615 |  Creighton
 144  Berke Buyuktuncel         =  +3.51      273  |   +2.48  106 |   +1.03  594 |  +27.08   37 |  Vanderbilt
 145  Sam Alexis                =  +3.50      201  |   +2.60   84 |   +0.91  705 |  +25.22   63 |  Indiana
 146  Paul Djobet               =  +3.50      373  |   +1.99  227 |   +1.51  305 |  +18.51  249 |  Texas St.
 147  Jackson McAndrew          =  +3.49      242  |   +3.23   32 |   +0.26 1340 |  +15.78  358 |  Creighton
 148  Nikos Chitikoudis         =  +3.49      192  |   +0.95  758 |   +2.55   46 |  +22.03  126 |  Xavier
 149  Seth Trimble              =  +3.49      246  |   +2.16  179 |   +1.33  411 |  +11.21  639 |  Louisville
 150  Josh Hubbard              =  +3.49      384  |   +1.79  292 |   +1.69  219 |  +12.13  573 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Rodney Rice               =  +3.48      379  |   +1.77  304 |   +1.71  213 |  +15.97  352 |  Southern California
 152  Ilias Kamardine           =  +3.47      310  |   +1.14  615 |   +2.33   71 |  +21.42  151 |  Ole Miss
 153  Kellen Pickett            =  +3.47      310  |   +2.28  149 |   +1.20  472 |  +14.95  406 |  Wright St.
 154  Vincent Iwuchukwu         =  +3.47      295  |   +3.56   17 |   -0.09 1737 |  +17.50  286 |  Georgetown
 155  Tyshawn Archie            =  +3.47      160  |   +1.55  391 |   +1.92  146 |  +32.79    8 |  Texas A&M
 156  Kingston Tosi             =  +3.46      295  |   +2.33  137 |   +1.13  518 |  +25.96   49 |  Utah St.
 157  Damarius Owens            =  +3.46      183  |   +1.30  524 |   +2.15  100 |  +26.38   44 |  Marquette
 158  Mercy Miller              =  +3.45      337  |   +2.67   77 |   +0.78  799 |  +20.08  192 |  Houston
 159  Jayden Leverett           =  +3.45      101  |   +1.46  425 |   +1.99  128 |  +39.03    1 |  Vanderbilt
 160  Jacob Cofie               =  +3.44      262  |   +0.66 1019 |   +2.78   29 |  +19.10  226 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Alex Condon               =  +3.42      313  |   +1.97  237 |   +1.44  342 |  +14.88  408 |  Florida
 162  Quentin Jones             =  +3.40      379  |   +2.91   50 |   +0.49 1082 |  +14.14  442 |  Saint Louis
 163  Omari Witherspoon         =  +3.40      269  |   +0.45 1226 |   +2.96   19 |  +22.80  106 |  George Washington
 164  Seydou Traore             =  +3.39      223  |   +2.23  158 |   +1.16  496 |  +22.60  111 |  West Virginia
 165  Na'jai Hines              =  +3.37      247  |   +2.54   95 |   +0.83  764 |  +19.98  195 |  UConn
 166  David Iweze               =  +3.37      114  |   +2.17  176 |   +1.20  464 |  +32.17   11 |  Cincinnati
 167  Nick Dorn                 =  +3.37      254  |   +1.79  291 |   +1.58  268 |  +24.77   69 |  Miami (FL)
 168  Keyshawn Hall             =  +3.37      384  |   +2.47  109 |   +0.90  713 |  +17.61  281 |  St. John's (NY)
 169  Latrell Allmond           =  +3.36      187  |   +1.63  359 |   +1.73  202 |  +23.67   91 |  Oklahoma St.
 170  Will Hornseth             =  +3.36      289  |   +2.48  104 |   +0.88  725 |  +27.64   33 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Braedan Lue               =  +3.33      179  |   +1.25  560 |   +2.08  112 |  +18.72  242 |  Tennessee
 172  Somto Cyril               =  +3.32      267  |   +1.36  483 |   +1.96  136 |  +26.48   42 |  Miami (FL)
 173  Junior County             =  +3.30      185  |   +1.78  295 |   +1.52  298 |  +21.37  153 |  UConn
 174  Lovro Urbiha              =  +3.30      276  |   +1.83  272 |   +1.47  322 |  +21.58  142 |  George Washington
 175  Mo Dioubate               =  +3.29      270  |   +1.89  256 |   +1.40  368 |  +21.36  154 |  LSU
 176  John Blackwell            =  +3.29      339  |   +1.61  374 |   +1.69  220 |  +16.53  324 |  Duke
 177  Preston Edmead            =  +3.29      367  |   +3.76   13 |   -0.46 2146 |  +16.56  322 |  NC State
 178  Dante Allen               =  +3.29      372  |   +1.66  350 |   +1.63  240 |  +22.18  122 |  Miami (FL)
 179  Miles Heide               =  +3.29      198  |   +1.09  648 |   +2.20   93 |  +21.73  139 |  Virginia Tech
 180  Pavle Nikolic             =  +3.26      168  |   +0.91  788 |   +2.34   68 |  +26.22   46 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Armelo Boone              =  +3.25      281  |   +0.94  763 |   +2.31   74 |   +8.93  807 |  Western Ky.
 182  Dame Sarr                 =  +3.24      325  |   +1.28  535 |   +1.97  135 |  +17.22  295 |  Duke
 183  Blake Harper              =  +3.24      310  |   +2.15  181 |   +1.10  547 |  +14.26  433 |  VCU
 184  Taj DeGourville           =  +3.24      209  |   +1.62  363 |   +1.62  248 |  +21.97  129 |  Nebraska
 185  Flory Bidunga             =  +3.24      345  |   +2.34  135 |   +0.90  709 |  +10.07  732 |  Louisville
 186  Chauncey Wiggins          =  +3.23      155  |   +2.30  143 |   +0.94  677 |  +16.41  327 |  Gonzaga
 187  London Jemison            =  +3.23      216  |   +3.40   19 |   -0.17 1826 |  +14.98  403 |  Alabama
 188  Abass Bodija              =  +3.23      262  |   +0.84  848 |   +2.39   60 |  +13.86  461 |  Fordham
 189  Corey Hadnot II           =  +3.22      209  |   +1.35  489 |   +1.87  161 |  +23.98   87 |  Houston
 190  Solomon Callaghan         =  +3.21      303  |   +2.02  221 |   +1.19  473 |  +25.53   56 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  William Berg              =  +3.21      270  |   +1.82  281 |   +1.39  376 |  +14.96  405 |  Wichita St.
 192  Dra Gibbs-Lawhorn         =  +3.21      296  |   +1.06  667 |   +2.15  101 |  +20.93  167 |  Texas Tech
 193  MJ Collins                =  +3.21      298  |   +1.66  349 |   +1.54  282 |  +18.66  244 |  Cincinnati
 194  Samet Yigitoglu           =  +3.20      235  |   +1.40  463 |   +1.80  179 |  +24.22   79 |  Indiana
 195  Collin Chandler           =  +3.20      268  |   +3.33   25 |   -0.14 1797 |  +19.33  214 |  BYU
 196  Derek Dixon               =  +3.19      361  |   +1.73  317 |   +1.46  328 |  +15.50  372 |  Arizona
 197  Joel Foxwell              =  +3.19      375  |   +1.40  461 |   +1.78  187 |  +13.71  470 |  Arizona St.
 198  Trent Pierce              =  +3.18      270  |   +1.80  290 |   +1.39  375 |  +19.50  209 |  Missouri
 199  Jaylen Crocker-Johnson    =  +3.17      345  |   +2.74   67 |   +0.43 1145 |  +12.77  528 |  Minnesota
 200  Gustav Winther            =  +3.17      203  |   +2.09  203 |   +1.09  552 |  +10.34  706 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Ben Roseborough           =  +3.17      275  |   +2.12  196 |   +1.05  581 |  +12.93  514 |  Towson
 202  Brock Harding             =  +3.16      372  |   +2.40  123 |   +0.77  813 |  +14.70  416 |  TCU
 203  Chase McCarty             =  +3.16      198  |   +0.81  878 |   +2.35   65 |  +21.40  152 |  Houston
 204  Elijah Williams           =  +3.16      206  |   +2.31  140 |   +0.85  746 |  +20.45  180 |  Baylor
 205  Benjamin Bill             =  +3.15      302  |   +2.31  138 |   +0.84  757 |  +13.18  502 |  St. Bonaventure
 206  Jamichael Davis           =  +3.14      226  |   +2.54   96 |   +0.60  967 |  +15.61  363 |  Rutgers
 207  Tyler Betsey              =  +3.14      336  |   +2.18  170 |   +0.96  653 |  +17.23  294 |  BYU
 208  Chance Westry             =  +3.13      228  |   +1.50  405 |   +1.63  243 |  +19.66  200 |  Xavier
 209  Jalen Stokes              =  +3.13      305  |   +1.51  403 |   +1.62  247 |  +13.42  487 |  UC Davis
 210  Damon Wilkinson           =  +3.13      210  |   +1.24  566 |   +1.89  156 |  +22.53  113 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jalen Reece               =  +3.12      163  |   +1.42  452 |   +1.70  216 |  +26.63   40 |  Texas A&M
 212  Brooks Bahr               =  +3.12      171  |   +1.57  386 |   +1.55  277 |  +21.07  162 |  BYU
 213  RJ Keene                  =  +3.11      138  |   +1.54  393 |   +1.57  270 |  +24.51   71 |  NC State
 214  Rodney Brown Jr.          =  +3.11      232  |   +0.97  737 |   +2.14  104 |  +16.39  329 |  Seton Hall
 215  Connor May                =  +3.10      161  |   +0.70  980 |   +2.41   58 |   +9.66  755 |  Yale
 216  Juke Harris               =  +3.10      294  |   +0.98  724 |   +2.11  105 |  +13.19  501 |  Tennessee
 217  Brenen Lorient            =  +3.10      278  |   +2.21  164 |   +0.89  717 |  +19.97  197 |  West Virginia
 218  Michael Gray Jr.          =  +3.09      192  |   +0.99  720 |   +2.11  106 |  +15.93  353 |  Wichita St.
 219  Mason Williams            =  +3.09      202  |   +2.14  186 |   +0.95  668 |  +15.33  384 |  Kentucky
 220  Ryder Frost               =  +3.09      172  |   +1.49  413 |   +1.60  255 |  +26.46   43 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Christian Collins         =  +3.08      192  |   +1.35  493 |   +1.74  196 |  +18.83  238 |  Southern California
 222  Sonny Wilson              =  +3.07      438  |   +3.21   33 |   -0.14 1794 |  +10.68  680 |  South Fla.
 223  Gavin Walsh               =  +3.06      313  |   +2.81   61 |   +0.25 1352 |  +11.77  598 |  UNCW
 224  KJ Lewis                  =  +3.05      303  |   +1.32  516 |   +1.74  198 |  +17.39  288 |  Southern California
 225  Efrem Johnson             =  +3.05      211  |   +2.14  184 |   +0.90  708 |  +18.88  236 |  Virginia Tech
 226  Bryson Howard             =  +3.05      118  |   +1.44  445 |   +1.61  250 |  +28.10   29 |  Duke
 227  Kyler Theophile           =  +3.05      247  |   +1.83  271 |   +1.21  458 |  +12.01  581 |  Kennesaw St.
 228  Warren Keel               =  +3.05      258  |   +1.95  243 |   +1.10  545 |   +2.66 1333 |  Radford
 229  Dylan Mingo               =  +3.04      248  |   +1.36  481 |   +1.68  222 |  +17.87  274 |  Baylor
 230  Vangelis Zougris          =  +3.04      346  |   +2.87   54 |   +0.17 1440 |  +11.50  618 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Luke Ertel                =  +3.03      223  |   +2.31  139 |   +0.73  855 |  +11.24  636 |  Purdue
 232  Tyler Boston              =  +3.03      322  |   +0.08 1603 |   +2.95   20 |  +15.24  387 |  Seattle U
 233  Anthony Robinson II       =  +3.03      230  |   +1.87  262 |   +1.16  494 |  +20.35  184 |  Florida St.
 234  Jordan Butler             =  +3.03      157  |   +1.65  353 |   +1.38  382 |  +18.58  245 |  Furman
 235  Isiah Harwell             =  +3.03      285  |   +2.45  114 |   +0.58  988 |  +12.23  560 |  Gonzaga
 236  Jesse McCulloch           =  +3.02       90  |   +1.74  314 |   +1.28  433 |  +28.62   26 |  Michigan St.
 237  Churchill Abass           =  +3.01      172  |   +2.30  142 |   +0.71  875 |  +13.23  495 |  UCF
 238  Kimani Hamilton           =  +3.01      278  |   +1.55  390 |   +1.46  330 |  +13.87  460 |  Mississippi St.
 239  Tomislav Buljan           =  +3.01      261  |   +2.35  131 |   +0.66  917 |  +13.70  471 |  Maryland
 240  Ahmad Nowell              =  +3.00      229  |   +2.29  145 |   +0.71  874 |  +17.77  277 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Isaac Carr                =  +3.00      274  |   +1.27  546 |   +1.73  200 |  +18.15  263 |  Wake Forest
 242  Isaac Garrett             =  +2.99      291  |   +2.12  197 |   +0.87  732 |  +18.95  233 |  High Point
 243  Arafan Diane              =  +2.95      177  |   +1.12  631 |   +1.83  173 |  +25.19   64 |  Houston
 244  DJ Hall                   =  +2.95      361  |   +2.41  119 |   +0.53 1035 |  +17.20  296 |  Texas St.
 245  Chance Mallory            =  +2.94      314  |   +2.71   71 |   +0.24 1372 |  +20.34  185 |  Virginia
 246  Thierry Darlan            =  +2.94      241  |   +3.32   27 |   -0.38 2051 |  +11.13  645 |  Santa Clara
 247  Jonathan Powell           =  +2.93      431  |   +1.13  625 |   +1.80  178 |  +13.56  479 |  Pittsburgh
 248  Nasir Meyer               =  +2.92      336  |   +1.39  469 |   +1.54  287 |  +14.24  436 |  Wyoming
 249  Jack Stanton              =  +2.92      269  |   +2.16  177 |   +0.76  828 |   +7.39  929 |  Princeton
 250  Damari Wheeler-Thomas     =  +2.92      361  |   +2.56   92 |   +0.37 1216 |  +13.64  472 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Garrett Sundra            =  +2.92      281  |   +1.61  373 |   +1.31  417 |  +11.71  603 |  James Madison
 252  DeWayne Brown II          =  +2.91      322  |   +0.72  952 |   +2.19   94 |  +11.20  641 |  Tennessee
 253  Armoni Zeigler            =  +2.91      376  |   +1.27  549 |   +1.65  233 |  +13.51  482 |  Boston College
 254  Delrecco Gillespie        =  +2.91      267  |   +1.13  618 |   +1.78  190 |  +18.95  234 |  Houston
 255  Juan Fernández            =  +2.91      292  |   +1.25  564 |   +1.66  228 |  +13.95  449 |  South Carolina
 256  Ismaila Diagne            =  +2.91      256  |   +0.70  976 |   +2.21   91 |  +10.32  710 |  San Francisco
 257  Derrion Reid              =  +2.91      325  |   +1.12  627 |   +1.78  186 |  +14.60  419 |  Oklahoma
 258  Jasper Johnson            =  +2.90      159  |   +1.00  711 |   +1.90  150 |  +15.71  361 |  Oregon
 259  Karson Templin            =  +2.90      252  |   +2.55   93 |   +0.34 1242 |  +25.88   51 |  Utah St.
 260  Caden Hinker              =  +2.89      256  |   +2.88   51 |   +0.01 1626 |  +12.82  521 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Nolan Adekunle            =  +2.88      268  |   +1.86  266 |   +1.03  599 |  +22.61  110 |  Virginia
 262  Aidan Mahaney             =  +2.88      218  |   +1.84  269 |   +1.04  588 |  +17.36  289 |  UC Santa Barbara
 263  Jarin Stevenson           =  +2.87      299  |   +1.46  427 |   +1.41  363 |   +9.61  758 |  North Carolina
 264  DJ Thomas                 =  +2.86      269  |   +0.27 1398 |   +2.59   44 |  +17.29  292 |  TCU
 265  François Wibaut           =  +2.86      203  |   +1.68  340 |   +1.17  487 |  +13.06  509 |  Penn St.
 266  Kellen Thames             =  +2.84      281  |   +1.05  673 |   +1.80  180 |  +17.07  300 |  Saint Louis
 267  Kenny Noland              =  +2.84      145  |   +0.77  905 |   +2.07  116 |  +17.71  278 |  Michigan
 268  Luke Almodovar            =  +2.84      293  |   +2.47  108 |   +0.36 1217 |   +4.63 1155 |  Memphis
 269  Christian Bliss           =  +2.81      235  |   +1.15  612 |   +1.66  226 |  +15.18  392 |  Stanford
 270  Riley Allenspach          =  +2.81      141  |   +2.64   81 |   +0.17 1445 |  +25.37   60 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Rowan Brumbaugh           =  +2.81      244  |   +1.38  474 |   +1.43  354 |  +15.19  389 |  SMU
 272  Bruce Branch III          =  +2.80      354  |   +0.17 1508 |   +2.64   40 |  +16.89  309 |  BYU
 273  Jason Schofield           =  +2.80      214  |   +2.14  185 |   +0.66  918 |  +12.54  543 |  Loyola Chicago
 274  Jayden Reid               =  +2.79      422  |   +1.48  416 |   +1.31  422 |   +4.72 1147 |  Memphis
 275  Billy Richmond III        =  +2.79      344  |   +1.71  324 |   +1.07  566 |  +14.54  426 |  Arkansas
 276  Legend Smiley             =  +2.78      347  |   +3.03   44 |   -0.25 1895 |  +19.10  227 |  Oregon St.
 277  Chase Thompson            =  +2.78      317  |   +0.82  865 |   +1.96  137 |   +7.86  894 |  Clemson
 278  Andrija Jelavic           =  +2.78      288  |   +1.67  348 |   +1.11  526 |  +12.18  568 |  Ohio St.
 279  Nick Janowski             =  +2.78      368  |   +1.44  439 |   +1.34  406 |  +14.54  425 |  Davidson
 280  Isaiah Denis              =  +2.77      113  |   +1.42  455 |   +1.35  398 |  +21.26  157 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Tahj Staveskie            =  +2.76      251  |   +0.67 1010 |   +2.09  108 |  +12.90  518 |  Akron
 282  Jakai Newton              =  +2.76      331  |   +0.55 1105 |   +2.21   90 |   +6.16 1013 |  UMass Lowell
 283  Aiden Sherrell            =  +2.76      323  |   +1.78  299 |   +0.98  634 |  +21.90  132 |  Indiana
 284  Acaden Lewis              =  +2.76      426  |   +1.49  414 |   +1.27  436 |  +22.01  128 |  Miami (FL)
 285  Khadim Mboup              =  +2.76      213  |   +0.81  873 |   +1.95  140 |  +19.04  229 |  BYU
 286  Darin Smith, Jr.          =  +2.76      206  |   +2.52   98 |   +0.23 1373 |  +16.03  347 |  Rutgers
 287  Malik Presley             =  +2.75      143  |   +1.40  460 |   +1.34  402 |  +23.76   89 |  George Mason
 288  Jeremiah Wilkinson        =  +2.73      212  |   +0.91  792 |   +1.83  174 |  +20.84  171 |  Arkansas
 289  Luigi Suigo               =  +2.73      259  |   +0.74  933 |   +1.98  129 |  +11.73  602 |  Villanova
 290  Trent Perry               =  +2.71      309  |   +0.65 1022 |   +2.05  121 |  +19.64  203 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Chris Howell              =  +2.71      194  |   +1.50  409 |   +1.21  462 |  +16.05  345 |  New Mexico
 292  George Kimble III         =  +2.71      198  |   +1.46  429 |   +1.25  448 |  +19.26  218 |  Auburn
 293  Felix Kossaras            =  +2.69      240  |   +0.96  745 |   +1.74  199 |  +22.99  103 |  George Washington
 294  Cam Hutson                =  +2.69      202  |   +2.23  157 |   +0.46 1117 |  +20.24  187 |  Saint Louis
 295  Divine Ugochukwu          =  +2.69      236  |   +0.69  988 |   +2.00  127 |  +21.94  131 |  LSU
 296  Zymicah Wilkins           =  +2.69      180  |   +3.08   41 |   -0.39 2063 |  +21.50  147 |  NC State
 297  Kahmare Holmes            =  +2.69      190  |   +2.05  212 |   +0.64  929 |  +20.61  176 |  DePaul
 298  Oziyah Sellers            =  +2.68      366  |   +1.01  701 |   +1.67  225 |  +13.08  508 |  SMU
 299  Xaivian Lee               =  +2.68      251  |   -0.26 1941 |   +2.94   21 |  +12.57  540 |  Gonzaga
 300  Dimp Pernell              =  +2.67      311  |   +0.45 1218 |   +2.22   89 |  +19.56  207 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Braden Hausen             =  +2.67      309  |   +0.83  858 |   +1.84  169 |  +17.03  302 |  High Point
 302  Isaac Williams            =  +2.67      236  |   +0.93  776 |   +1.74  194 |  +17.81  276 |  Baylor
 303  Isaiah West               =  +2.66      230  |   -0.03 1715 |   +2.69   35 |   +9.36  767 |  Belmont
 304  Christian Brown           =  +2.66       94  |   +1.23  570 |   +1.43  353 |  +33.36    6 |  Ole Miss
 305  Taylen Kinney             =  +2.66      299  |   +1.68  341 |   +0.97  638 |  +15.51  371 |  Kansas
 306  Tristan Reed              =  +2.65      222  |   +1.34  497 |   +1.31  418 |  +13.74  469 |  Mississippi St.
 307  Brian Carter Jr.          =  +2.64      256  |   +1.21  584 |   +1.43  346 |   +4.83 1135 |  William & Mary
 308  Alvaro Folgueiras         =  +2.64      302  |   +2.05  210 |   +0.59  971 |  +10.57  689 |  Louisville
 309  Alex Samodurov            =  +2.64      123  |   +0.98  732 |   +1.66  229 |  +19.17  222 |  North Carolina
 310  Marcus Scurry             =  +2.64      200  |   +1.93  246 |   +0.70  883 |  +11.57  613 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jordan Ross               =  +2.63      283  |   +2.11  198 |   +0.52 1052 |  +11.35  631 |  California
 312  Kam Williams              =  +2.62      159  |   +0.26 1402 |   +2.36   63 |  +12.88  519 |  Kentucky
 313  Tate Sage                 =  +2.62      239  |   +1.17  603 |   +1.45  337 |  +18.19  261 |  Iowa
 314  Eduardo Klafke            =  +2.62      364  |   +2.69   73 |   -0.08 1729 |  +12.22  562 |  Butler
 315  Pop Isaacs                =  +2.61      325  |   +1.43  446 |   +1.18  482 |  +13.84  463 |  Oklahoma
 316  Sharron Young             =  +2.61      318  |   +0.75  928 |   +1.87  162 |   +5.85 1037 |  Western Ky.
 317  Xavion Staton             =  +2.61      310  |   +2.51  101 |   +0.10 1526 |  +20.11  191 |  Oregon St.
 318  Kayden Mingo              =  +2.59      287  |   +1.59  378 |   +1.00  622 |  +13.94  451 |  Baylor
 319  Dillon Battie             =  +2.58      260  |   +2.13  190 |   +0.45 1124 |  +12.65  536 |  Wichita St.
 320  Rylan Griffen             =  +2.58      291  |   +0.14 1540 |   +2.44   54 |  +15.13  395 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Elijah Crawford           =  +2.58      325  |   +1.41  458 |   +1.17  490 |  +11.04  653 |  Villanova
 322  Myles Colvin              =  +2.57      202  |   +1.53  399 |   +1.04  586 |  +19.19  220 |  Cincinnati
 323  Boden Kapke               =  +2.57      238  |   +2.07  206 |   +0.50 1074 |  +20.57  179 |  Nebraska
 324  Dior Johnson              =  +2.56      394  |   +2.17  173 |   +0.39 1185 |   +6.84  966 |  UCF
 325  Kristian Payne            =  +2.56      123  |   +0.86  834 |   +1.70  217 |  +14.28  432 |  CSU Bakersfield
 326  Rihards Vavers            =  +2.55      352  |   +1.67  347 |   +0.88  719 |   +5.53 1071 |  Memphis
 327  Paul McNeil, Jr.          =  +2.55      389  |   +1.98  232 |   +0.57 1000 |  +14.56  422 |  NC State
 328  Mading Kuany              =  +2.54      120  |   +0.93  768 |   +1.61  252 |  +21.52  146 |  Georgia
 329  Blue Cain                 =  +2.53      368  |   +1.34  502 |   +1.20  469 |  +11.61  611 |  Georgia
 330  Jerrell Colbert           =  +2.53      153  |   +1.02  692 |   +1.51  308 |  +16.79  312 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Michael Cooper            =  +2.52      293  |   +1.96  240 |   +0.56 1007 |   +9.82  751 |  California
 332  Josiah Lake II            =  +2.52      389  |   +2.18  169 |   +0.34 1245 |  +18.03  269 |  Oregon St.
 333  Gavin Ward                =  +2.52      234  |   +1.75  310 |   +0.77  814 |   +4.97 1121 |  William & Mary
 334  Ethan Roberts             =  +2.51      310  |   +0.97  734 |   +1.54  283 |  +14.76  413 |  Notre Dame
 335  Latrell Davis             =  +2.51      289  |   +2.13  192 |   +0.38 1198 |  +13.22  497 |  San Diego St.
 336  Fredrick King             =  +2.51      151  |   +2.04  215 |   +0.47 1112 |  +13.24  494 |  Creighton
 337  Daniel Culberson          =  +2.50      133  |   +0.89  807 |   +1.61  251 |  +12.69  532 |  CSUN
 338  Jacob Bannarbie           =  +2.50      244  |   +0.90  802 |   +1.60  254 |  +12.61  539 |  Providence
 339  Donovan Atwell            =  +2.50      240  |   -0.04 1732 |   +2.54   47 |  +17.65  280 |  Texas Tech
 340  Josiah Moseley            =  +2.49      167  |   -0.40 2062 |   +2.89   25 |  +25.87   52 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Eemeli Yalaho             =  +2.48      169  |   +2.47  107 |   +0.01 1630 |  +20.21  188 |  NC State
 342  Gabriel Pozzato           =  +2.48      204  |   +1.76  309 |   +0.73  856 |  +19.15  223 |  Xavier
 343  Colin Porter              =  +2.48      137  |   +1.36  480 |   +1.12  525 |  +21.76  138 |  Marquette
 344  Keitenn Bristow           =  +2.48      147  |   +0.95  754 |   +1.53  293 |  +16.90  308 |  Alabama
 345  Mark Morano               =  +2.48      218  |   +1.22  578 |   +1.26  445 |  +24.15   82 |  Syracuse
 346  Emmanuel Manyuon          =  +2.47      303  |   +0.16 1518 |   +2.31   75 |  +10.17  720 |  Marshall
 347  Evan Ipsaro               =  +2.47      270  |   +1.71  330 |   +0.76  822 |   +9.33  769 |  Miami (OH)
 348  Kolby King                =  +2.47      203  |   +1.65  351 |   +0.81  777 |  +18.31  256 |  Auburn
 349  Talis Soulhac             =  +2.46      275  |   +0.68 1004 |   +1.79  184 |  +21.26  158 |  Murray St.
 350  Elijah Fisher             =  +2.46      311  |   +1.35  494 |   +1.11  532 |  +12.13  572 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Parker Gerrits            =  +2.45      281  |   +0.88  822 |   +1.57  269 |  +14.99  401 |  Wyoming
 352  Tom Koppens               =  +2.45      210  |   +2.23  159 |   +0.22 1393 |   +8.70  826 |  CSU Bakersfield
 353  Tru Washington            =  +2.45      343  |   +0.90  799 |   +1.55  278 |  +13.20  499 |  Xavier
 354  Chaz Watson               =  +2.44      255  |   +1.83  278 |   +0.61  952 |  +10.85  669 |  Arkansas St.
 355  Fred Payne                =  +2.43      309  |   +3.03   43 |   -0.60 2294 |   +9.13  788 |  Oregon
 356  Kyan Evans                =  +2.43      367  |   +1.45  431 |   +0.98  636 |  +10.97  659 |  Minnesota
 357  Antwone Woolfolk          =  +2.43      232  |   +0.42 1251 |   +2.00  126 |  +10.39  702 |  Miami (OH)
 358  Rubén Prey                =  +2.42      317  |   +0.83  855 |   +1.59  259 |  +16.28  336 |  St. John's (NY)
 359  Luke Wilson               =  +2.41      232  |   +1.44  443 |   +0.97  639 |  +18.81  240 |  Syracuse
 360  Lateef Patrick Jr         =  +2.41      306  |   +3.03   45 |   -0.62 2305 |  +11.29  633 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  ROBBIE.AVILA              =  +2.41      132  |   +1.53  398 |   +0.88  721 |  +16.10  343 |  TCU
 362  Drew Fielder              =  +2.40      274  |   +2.45  112 |   -0.05 1695 |   +7.24  941 |  Alabama
 363  Jaxon Kohler              =  +2.40      289  |   +2.06  207 |   +0.33 1252 |  +17.00  303 |  BYU
 364  Torey Alston              =  +2.39      252  |   +2.83   59 |   -0.44 2117 |  +15.07  398 |  VCU
 365  Rakim Chaney              =  +2.39      307  |   +0.84  851 |   +1.54  280 |   +7.53  921 |  Valparaiso
 366  Ben Kopetzki              =  +2.37      308  |   +1.26  553 |   +1.11  528 |   +5.20 1101 |  App State
 367  Jake Fiegen               =  +2.37      347  |   +0.20 1472 |   +2.17   99 |  +10.60  687 |  Villanova
 368  Garwey Dual               =  +2.37      175  |   +1.37  476 |   +0.99  625 |  +14.97  404 |  Syracuse
 369  Mackenzie Mgbako          =  +2.36      333  |   +1.28  533 |   +1.08  561 |  +16.66  317 |  Texas A&M
 370  Joson Sanon               =  +2.36      240  |   +1.78  298 |   +0.58  990 |  +20.43  181 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Cameron Williams          =  +2.36      115  |   +1.36  484 |   +1.00  620 |  +27.95   30 |  Duke
 372  Jacob Patrick             =  +2.36       97  |   +1.35  490 |   +1.01  617 |  +24.41   74 |  SMU
 373  Patton Pinkins            =  +2.35      282  |   +0.68  997 |   +1.67  223 |  +20.42  183 |  Ole Miss
 374  Sebastian Wilkins         =  +2.35      199  |   +0.64 1042 |   +1.71  211 |  +17.10  299 |  Duke
 375  Jacobe Coleman            =  +2.35      307  |   +0.49 1171 |   +1.85  167 |   +0.33 1549 |  Sam Houston
 376  Jaylon Dean-Vines         =  +2.34      204  |   +1.47  422 |   +0.87  729 |  +12.48  548 |  McNeese
 377  Jan Vide                  =  +2.34      116  |   +0.52 1138 |   +1.82  175 |  +25.53   57 |  Virginia
 378  Kamrin Oriol              =  +2.34      162  |   +1.75  311 |   +0.59  972 |  +15.50  373 |  Akron
 379  Tahaad Pettiford          =  +2.34      255  |   +1.90  255 |   +0.44 1138 |  +16.55  323 |  Auburn
 380  Jaden Toombs              =  +2.33      302  |   +1.88  258 |   +0.45 1130 |  +14.61  418 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Jake Ensminger            =  +2.33      348  |   +0.70  977 |   +1.63  242 |   +8.70  825 |  Santa Clara
 382  Braden East               =  +2.33      132  |   +1.12  629 |   +1.21  461 |  +25.44   59 |  Houston
 383  Willie Burnett III        =  +2.32       94  |   +0.93  777 |   +1.39  371 |  +25.12   65 |  Mississippi St.
 384  Martin Carrere            =  +2.32      119  |   +1.29  529 |   +1.03  598 |  +28.17   28 |  Virginia
 385  Terry Copeland Jr.        =  +2.31      169  |   -0.03 1720 |   +2.35   67 |  +16.82  311 |  Seton Hall
 386  Jakub Nečas               =  +2.31      278  |   +0.77  906 |   +1.54  281 |  +14.99  402 |  South Carolina
 387  Dominick Stewart          =  +2.31      320  |   +1.46  428 |   +0.85  744 |   +8.30  852 |  Richmond
 388  Trent Lincoln             =  +2.31      145  |   +0.23 1439 |   +2.08  114 |  +22.55  112 |  TCU
 389  Jordan Burks              =  +2.31      268  |   +2.37  128 |   -0.06 1709 |  +15.53  369 |  Oklahoma St.
 390  Amari Evans               =  +2.31      208  |   +1.80  288 |   +0.51 1063 |  +25.30   61 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Robert Miller III         =  +2.30      198  |   +1.37  477 |   +0.93  678 |  +22.84  105 |  Miami (FL)
 392  Jalen Haynes              =  +2.30      325  |   +2.05  211 |   +0.26 1351 |   +8.77  820 |  Southern Ill.
 393  Drew Cooper               =  +2.30      154  |   +1.11  639 |   +1.19  476 |   +2.31 1358 |  Southeast Mo. St.
 394  Azavier Robinson          =  +2.29      193  |   +2.51   99 |   -0.22 1870 |  +21.84  135 |  UCLA
 395  Matas Deniusas            =  +2.29      241  |   +1.19  589 |   +1.10  544 |  +16.24  338 |  Rhode Island
 396  Jonah Butler              =  +2.29      141  |   +1.33  505 |   +0.95  665 |  +15.27  386 |  Stony Brook
 397  Cade Phillips             =  +2.29      143  |   +0.82  866 |   +1.46  327 |  +30.09   19 |  Texas A&M
 398  Ofri Naveh                =  +2.29      299  |   +1.47  421 |   +0.81  773 |   +4.23 1195 |  Middle Tenn.
 399  Austin Herro              =  +2.28      250  |   +1.81  286 |   +0.47 1104 |   +9.20  785 |  St. Thomas (MN)
 400  James Scott               =  +2.28      318  |   +1.70  332 |   +0.58  985 |  +12.09  575 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Mantas Juzenas            =  +2.27      419  |   +2.08  204 |   +0.19 1424 |   +8.99  800 |  Saint Mary's (CA)
 402  Miro Little               =  +2.27      196  |   +0.65 1027 |   +1.62  246 |  +16.62  319 |  UC Santa Barbara
 403  Chris Davis Jr            =  +2.27      384  |   +1.74  315 |   +0.52 1047 |  +10.09  731 |  South Fla.
 404  Jean Aranguren            =  +2.26      265  |   +1.68  344 |   +0.58  982 |  +19.98  194 |  George Washington
 405  Baraka Okojie             =  +2.26      302  |   +0.37 1295 |   +1.89  154 |  +15.48  375 |  George Mason
 406  Kalu Anya                 =  +2.26      160  |   +0.62 1053 |   +1.64  235 |  +22.30  119 |  Virginia
 407  Tylik Weeks               =  +2.26      376  |   +1.10  642 |   +1.15  506 |   +4.14 1205 |  Memphis
 408  Derin Saran               =  +2.25      341  |   +2.67   76 |   -0.42 2088 |   +8.07  874 |  Richmond
 409  Caleb Williams            =  +2.25      255  |   +1.68  343 |   +0.57  994 |  +15.41  378 |  Georgetown
 410  Keyshuan Tillery          =  +2.25      357  |   +1.98  231 |   +0.27 1337 |  +10.01  737 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Bryson Tiller             =  +2.25      295  |   +1.08  651 |   +1.17  489 |  +16.61  320 |  Missouri
 412  Luke Moore                =  +2.25      264  |   +0.83  862 |   +1.42  358 |   +0.57 1511 |  Central Ark.
 413  Samis Calderon            =  +2.24      264  |   +0.31 1356 |   +1.94  144 |  +12.73  529 |  Butler
 414  Davion Thompson           =  +2.24      299  |   +2.09  200 |   +0.15 1465 |  +14.93  407 |  Arkansas
 415  Bol Agu                   =  +2.24      207  |   +1.02  688 |   +1.22  454 |   +2.69 1329 |  FDU
 416  Gallagher Placide         =  +2.24      250  |   +1.21  581 |   +1.03  596 |  +18.98  231 |  Wake Forest
 417  Matt Able                 =  +2.24      317  |   +2.06  209 |   +0.18 1435 |   +7.89  889 |  North Carolina
 418  Lefteris Liotopoulos      =  +2.23      192  |   +0.97  735 |   +1.26  443 |  +18.33  254 |  St. John's (NY)
 419  Tyler Johnson             =  +2.23      242  |   +0.69  993 |   +1.55  279 |  +15.87  355 |  Virginia Tech
 420  Jayden Thomas             =  +2.23      177  |   +0.89  814 |   +1.34  403 |   +6.02 1023 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Antwane Daniels           =  +2.23      148  |   +0.15 1532 |   +2.08  111 |  +13.21  498 |  Kennesaw St.
 422  Sebastian Rancik          =  +2.23      380  |   +2.28  147 |   -0.06 1705 |  +14.69  417 |  Florida St.
 423  Kanon Catchings           =  +2.23      337  |   +1.12  626 |   +1.10  543 |  +10.93  662 |  Georgia
 424  Christian Gurdak          =  +2.22      253  |   +2.13  191 |   +0.09 1537 |  +11.68  607 |  Rutgers
 425  Amarri Monroe             =  +2.22      230  |   +2.25  154 |   -0.03 1674 |  +18.82  239 |  Syracuse
 426  Carmelo Pacheco           =  +2.22      240  |   +3.12   38 |   -0.90 2566 |   +8.26  856 |  UCF
 427  Micah Robinson            =  +2.22      366  |   +2.03  219 |   +0.19 1430 |  +12.99  512 |  TCU
 428  Aaron Bradshaw            =  +2.21      193  |   +0.76  914 |   +1.45  341 |   +5.80 1041 |  Tennessee St.
 429  Jaden Matingou            =  +2.21      190  |   +0.34 1321 |   +1.86  163 |  +10.75  676 |  Hawaii
 430  Khaden Bennett            =  +2.21      321  |   +1.80  289 |   +0.41 1161 |  +13.10  506 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Nikola Dzepina            =  +2.20      328  |   +1.43  447 |   +0.76  818 |   +6.61  976 |  Washington
 432  Jalen Cox                 =  +2.20      137  |   +0.41 1262 |   +1.78  185 |  +24.22   81 |  Southern California
 433  Tyler Perkins             =  +2.19      355  |   +0.09 1596 |   +2.10  107 |   +9.24  781 |  Villanova
 434  Jordan Pope               =  +2.19      329  |   +1.80  287 |   +0.39 1192 |  +15.60  364 |  Texas A&M
 435  Jahari Williamson         =  +2.19      303  |   +0.30 1359 |   +1.88  157 |   +7.76  902 |  Pepperdine
 436  Andrija Grbovic           =  +2.19      145  |   +0.83  861 |   +1.36  391 |  +19.53  208 |  Oklahoma St.
 437  Wes Enis                  =  +2.19      386  |   +1.57  387 |   +0.62  945 |   +8.82  818 |  Creighton
 438  Jahnathan Lamothe         =  +2.18      240  |   +0.47 1188 |   +1.71  210 |  +10.17  719 |  UNCW
 439  Dylan Grant               =  +2.18      214  |   +0.47 1204 |   +1.72  206 |  +14.47  428 |  Charlotte
 440  B.J. Edwards              =  +2.18      331  |   +1.44  444 |   +0.74  844 |  +12.31  557 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Dillan Shaw               =  +2.18      380  |   +1.45  435 |   +0.73  854 |  +12.00  582 |  Arizona St.
 442  Blake Buchanan            =  +2.18      214  |   +0.10 1587 |   +2.08  113 |  +20.74  174 |  Iowa St.
 443  Deron Rippey Jr.          =  +2.17      142  |   +0.32 1341 |   +1.85  168 |  +21.45  150 |  Duke
 444  Bubz Alvarez              =  +2.17      221  |   +1.06  663 |   +1.11  533 |  +11.04  652 |  Houston Christian
 445  Fedor Zugic               =  +2.17      235  |   +0.62 1048 |   +1.55  276 |  +11.24  637 |  Santa Clara
 446  Shaun Arnold              =  +2.17      206  |   +0.98  728 |   +1.19  478 |  +10.26  712 |  Tennessee Tech
 447  Tavari Johnson            =  +2.17      300  |   +1.77  307 |   +0.40 1174 |   +5.15 1103 |  Col. of Charleston
 448  Colben Landrew            =  +2.16      325  |   +1.15  613 |   +1.02  606 |  +13.88  459 |  UConn
 449  Kaspar Sepp               =  +2.16      221  |   +1.34  504 |   +0.82  767 |   +8.86  814 |  Cornell
 450  Franck Kepnang            =  +2.15       98  |   -0.07 1761 |   +2.23   85 |  +17.90  273 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Jordan Smith Jr           =  +2.15      303  |   +2.30  141 |   -0.15 1811 |  +12.62  538 |  Arkansas
 452  Jaylen Lawal              =  +2.14      268  |   +0.76  915 |   +1.38  378 |  +13.58  477 |  Tulsa
 453  Terrence Hill Jr.         =  +2.14      305  |   +0.07 1616 |   +2.07  115 |  +10.61  686 |  Tennessee
 454  Markus Burton             =  +2.14      310  |   +1.82  282 |   +0.31 1278 |  +19.28  215 |  Indiana
 455  Fawaz "Tacko" Ifaola      =  +2.13      177  |   +2.01  223 |   +0.13 1494 |  +10.21  716 |  Fla. Atlantic
 456  Elyjah Freeman            =  +2.13      302  |   +1.28  531 |   +0.85  751 |  +20.57  178 |  Texas
 457  Shon Abaev                =  +2.13      191  |   +0.93  779 |   +1.20  466 |  +21.85  134 |  Florida St.
 458  Ted Neal                  =  +2.13      178  |   +0.90  801 |   +1.23  452 |   +9.26  777 |  App State
 459  Kalek House               =  +2.12      227  |   +0.65 1028 |   +1.48  320 |  +13.59  476 |  Xavier
 460  Jahari Long               =  +2.12      291  |   +0.48 1183 |   +1.64  234 |  +11.86  592 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Logan Carey               =  +2.12      183  |   +1.06  664 |   +1.06  576 |  +14.08  443 |  Saint Joseph's
 462  Roko Prkačin              =  +2.12      302  |   +2.19  167 |   -0.06 1713 |   +7.74  903 |  Penn St.
 463  Caleb Williams            =  +2.12      194  |   +1.96  239 |   +0.16 1461 |  +16.12  341 |  Auburn
 464  Jaden Henley              =  +2.12      321  |   -0.26 1942 |   +2.38   61 |  +11.71  604 |  Grand Canyon
 465  Aaron McGee               =  +2.11      297  |   +1.11  641 |   +1.00  619 |  +10.71  679 |  Arkansas St.
 466  Frankquon Sherman         =  +2.10      218  |   +0.61 1058 |   +1.49  312 |  +17.83  275 |  High Point
 467  Jaxon Johnson             =  +2.10      161  |   +1.11  638 |   +0.99  628 |  +11.03  655 |  Utah
 468  Anthony Brown Jr          =  +2.10      182  |   +0.66 1016 |   +1.44  345 |  +24.34   77 |  Vanderbilt
 469  Gabe Oldham               =  +2.10      228  |   +0.94  760 |   +1.16  503 |   +5.76 1044 |  Drake
 470  Petar Majstorovic         =  +2.09      299  |   +1.54  394 |   +0.55 1019 |   +7.88  890 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Jason Crowe Jr            =  +2.09      344  |   +1.32  512 |   +0.77  811 |  +15.81  356 |  Missouri
 472  Arminas Vilkas            =  +2.09      246  |   +1.36  486 |   +0.73  851 |   +7.38  930 |  UT Martin
 473  Jojo McIver               =  +2.09      252  |   +0.80  880 |   +1.28  432 |   +6.65  974 |  Colorado St.
 474  Chris Loofe               =  +2.09      238  |   +0.68 1003 |   +1.41  366 |  +15.10  396 |  Tulsa
 475  Denzel Aberdeen           =  +2.08      303  |   +2.04  214 |   +0.04 1589 |  +12.13  571 |  Florida
 476  Peyton Law                =  +2.08      223  |   +0.53 1132 |   +1.55  275 |   +6.11 1017 |  South Alabama
 477  Darrion Williams          =  +2.08      254  |   +1.33  509 |   +0.75  834 |  +16.38  330 |  Texas Tech
 478  Christian Hammond         =  +2.07      279  |   +1.91  253 |   +0.16 1449 |  +15.72  360 |  NC State
 479  Austin Rapp               =  +2.07      224  |   +1.26  552 |   +0.81  776 |   +9.03  798 |  Wisconsin
 480  Trey Parker               =  +2.07      257  |   +0.22 1455 |   +1.85  166 |  +12.45  550 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Cole Franklin             =  +2.07      232  |   +1.15  611 |   +0.92  693 |   +7.47  923 |  North Texas
 482  Anthony Felesi            =  +2.06      322  |   -0.16 1846 |   +2.22   88 |  +15.03  400 |  Oklahoma St.
 483  Malique Ewin              =  +2.05      249  |   +2.24  155 |   -0.19 1848 |   +9.27  776 |  Oregon
 484  Joah Chappelle            =  +2.05      200  |   +0.75  921 |   +1.30  424 |   +7.64  908 |  Tulane
 485  Aden Holloway             =  +2.05      315  |   +1.71  329 |   +0.34 1244 |   +4.12 1207 |  Alabama
 486  Rueben Chinyelu           =  +2.04      259  |   +2.57   88 |   -0.53 2215 |  +13.88  457 |  Florida
 487  CJ Brown                  =  +2.04      298  |   +0.96  748 |   +1.09  550 |  +16.43  326 |  High Point
 488  Kevin Overton             =  +2.04      229  |   -0.19 1876 |   +2.23   86 |  +17.47  287 |  Auburn
 489  Layne Taylor              =  +2.04      407  |   +0.89  812 |   +1.15  508 |   +6.94  962 |  Arkansas St.
 490  Brandon Lee               =  +2.04      295  |   +2.23  160 |   -0.19 1844 |   +9.18  787 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Zvonimir Ivisic           =  +2.04      126  |   +0.45 1225 |   +1.59  258 |  +27.48   34 |  Illinois
 492  Louie Semona              =  +2.04      159  |   +1.32  517 |   +0.72  863 |  +11.44  622 |  Illinois St.
 493  Aginaldo Neto             =  +2.03      383  |   +1.14  614 |   +0.90  714 |  +11.39  628 |  Boise St.
 494  Justin Begg               =  +2.03      256  |   +1.36  482 |   +0.67  910 |   +0.06 1568 |  Sam Houston
 495  Ayden Evans               =  +2.03      251  |   +0.31 1347 |   +1.72  207 |   +1.10 1466 |  Maine
 496  Ege Demir                 =  +2.03      208  |   +1.02  698 |   +1.01  609 |  +13.39  489 |  Duquesne
 497  Derwin Hodge              =  +2.02      185  |   +0.57 1082 |   +1.45  333 |   +3.91 1232 |  South Carolina St.
 498  Eric Dibami               =  +2.02      163  |   +0.76  910 |   +1.26  444 |  +17.15  298 |  UC Santa Barbara
 499  Hudson Greer              =  +2.02      226  |   +0.04 1635 |   +1.98  130 |  +10.62  685 |  Creighton
 500  Chris Tadjo               =  +2.02      213  |   +0.70  967 |   +1.32  414 |  +12.21  566 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Curtis Givens III         =  +2.01      151  |   +0.51 1151 |   +1.50  310 |  +14.22  439 |  Ohio St.
 502  Joe Sterling              =  +2.01      154  |   +1.27  548 |   +0.75  841 |  +24.22   80 |  Texas
 503  Jaden Bailes              =  +2.01      200  |   +0.68 1002 |   +1.33  410 |  +15.79  357 |  Seattle U
 504  T.O. Barrett              =  +2.01      146  |   -0.17 1857 |   +2.18   96 |  +25.81   53 |  Vanderbilt
 505  Alex Zakheim              =  +2.01      163  |   +1.23  573 |   +0.78  804 |  +11.36  629 |  Boston U.
 506  Jonah Hinton              =  +2.01      301  |   +1.68  345 |   +0.33 1261 |  +13.93  452 |  Rhode Island
 507  Nolan Minessale           =  +2.00      210  |   +0.28 1387 |   +1.73  203 |  +19.28  216 |  Marquette
 508  Gage Mayfield             =  +2.00       94  |   +0.55 1101 |   +1.45  336 |  +21.83  136 |  Oklahoma
 509  Zaide Lowery              =  +2.00      222  |   -0.06 1745 |   +2.06  119 |  +10.11  724 |  Dayton
 510  Benjamin Ahmed            =  +2.00      139  |   +0.35 1313 |   +1.65  232 |  +21.94  130 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Drayton Jones             =  +2.00      286  |   +1.32  513 |   +0.68  905 |  +12.01  580 |  Butler
 512  Kendyl Sanders            =  +1.99      127  |   +1.38  473 |   +0.61  958 |  +18.21  260 |  Mississippi St.
 513  Daniel Jacobsen           =  +1.99      315  |   +1.78  302 |   +0.21 1406 |   +7.98  882 |  Purdue
 514  Kamai Samuels             =  +1.99      251  |   +2.27  150 |   -0.29 1942 |   +8.74  822 |  Tennessee Tech
 515  Jovan Milicevic           =  +1.99      314  |   +0.72  947 |   +1.27  440 |  +13.60  475 |  Xavier
 516  Noah Taitz                =  +1.98      153  |   +0.84  849 |   +1.14  512 |   +3.14 1284 |  Lindenwood
 517  Brett Decker Jr.          =  +1.98      232  |   +1.68  339 |   +0.30 1305 |  +16.99  305 |  Baylor
 518  Mason Bendinger           =  +1.98      177  |   +1.86  265 |   +0.12 1498 |  +11.76  600 |  Western Mich.
 519  Mike Nwoko                =  +1.98      279  |   +0.55 1113 |   +1.43  349 |  +13.76  467 |  Xavier
 520  Ousmane Ndiaye            =  +1.98      170  |   +1.77  305 |   +0.21 1407 |  +11.21  638 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Barrington Hargress       =  +1.97      356  |   +1.65  352 |   +0.32 1276 |   +7.35  931 |  Colorado
 522  Enel St. Bernard          =  +1.97      259  |   +0.99  721 |   +0.98  635 |   +0.37 1544 |  Sam Houston
 523  Tariq Francis             =  +1.96      304  |   +1.61  369 |   +0.35 1233 |  +10.32  709 |  Rutgers
 524  Dusty Stromer             =  +1.96      349  |   +1.56  389 |   +0.41 1165 |   +9.06  793 |  San Diego
 525  Xavier Edmonds            =  +1.96      270  |   +1.05  668 |   +0.91  704 |  +14.71  415 |  TCU
 526  Jevon Hill                =  +1.96      229  |   +1.99  230 |   -0.03 1670 |  +11.88  590 |  San Diego
 527  C.J. Cox                  =  +1.96      297  |   +2.26  151 |   -0.31 1965 |   +8.16  867 |  Purdue
 528  David Douglas Jr.         =  +1.95      311  |   +2.01  222 |   -0.07 1715 |   +5.97 1027 |  NIU
 529  Brigham Rogers            =  +1.94      316  |   +0.28 1389 |   +1.67  224 |  +19.59  205 |  Murray St.
 530  Tre Holloman              =  +1.94      293  |   +0.98  726 |   +0.96  651 |  +10.13  722 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Skyy Clark                =  +1.94      356  |   +1.92  249 |   +0.02 1614 |  +16.71  315 |  LSU
 532  Jimmie Williams           =  +1.94      229  |   +1.49  411 |   +0.45 1127 |  +11.09  647 |  Ohio St.
 533  Jacob Lanier              =  +1.94      101  |   +1.03  686 |   +0.91  703 |  +27.45   35 |  Nebraska
 534  Jax Kerr                  =  +1.94      189  |   +1.88  260 |   +0.06 1565 |  +18.17  262 |  Saint Louis
 535  ZZ Clark                  =  +1.93      204  |   +1.11  634 |   +0.82  770 |   +4.39 1178 |  William & Mary
 536  Caleb Embeya              =  +1.93      195  |   +1.35  492 |   +0.58  983 |  +11.55  616 |  Towson
 537  Andrew Phillips           =  +1.92      181  |   +1.89  257 |   +0.03 1609 |  +20.97  165 |  George Washington
 538  Luca Vincini              =  +1.92      133  |   +0.85  841 |   +1.07  574 |  +17.32  290 |  San Diego St.
 539  Tajh Ariza                =  +1.91      192  |   +0.55 1103 |   +1.36  392 |   +9.06  792 |  Oregon
 540  Pharaoh Compton           =  +1.91      142  |   +1.58  381 |   +0.33 1262 |  +10.42  698 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Reed Bailey               =  +1.90      140  |   +0.80  885 |   +1.11  541 |  +19.47  211 |  St. John's (NY)
 542  Brayden Gross             =  +1.90      210  |   +2.13  194 |   -0.23 1881 |   +6.38  990 |  NIU
 543  Aziz Olajuwon             =  +1.90      281  |   +1.59  376 |   +0.30 1295 |  +10.42  697 |  Stanford
 544  Elzie Harrington          =  +1.90      284  |   +1.21  580 |   +0.69  897 |  +12.26  558 |  San Diego St.
 545  Qayden Samuels            =  +1.89      262  |   +2.05  213 |   -0.15 1808 |   +5.93 1032 |  Alabama
 546  Teodor Simic              =  +1.88      185  |   +1.34  501 |   +0.55 1024 |   +4.44 1173 |  UT Arlington
 547  Acen Jimenez              =  +1.88      154  |   +1.01  703 |   +0.87  730 |   +8.11  870 |  Dartmouth
 548  Brogan Madson             =  +1.88      225  |   +1.09  646 |   +0.79  797 |   +9.24  782 |  St. Thomas (MN)
 549  Jackson Fields            =  +1.88      260  |   +1.69  336 |   +0.19 1426 |   +9.67  754 |  Georgia Tech
 550  Nordin Kapic              =  +1.88      320  |   +1.61  372 |   +0.27 1338 |   +1.27 1451 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Chuck Bailey III          =  +1.87      276  |   +1.23  572 |   +0.64  927 |   +8.66  829 |  Delaware
 552  Efe Demirel               =  +1.87      264  |   +0.49 1170 |   +1.38  381 |  +11.79  596 |  Grand Canyon
 553  Gavin Placide             =  +1.87      357  |   +0.76  913 |   +1.11  536 |  +15.34  383 |  Wake Forest
 554  Patrick Wessler           =  +1.87      320  |   +1.58  380 |   +0.28 1323 |   +9.25  779 |  UNCW
 555  Andrea Holden             =  +1.86      274  |   +1.26  551 |   +0.60  968 |  +12.67  534 |  Wright St.
 556  Spencer Mahoney           =  +1.86      130  |   +0.98  733 |   +0.88  718 |   +4.66 1153 |  Denver
 557  Bangot Dak                =  +1.85      167  |   +1.00  707 |   +0.85  748 |  +24.41   75 |  Vanderbilt
 558  Jaden Brown               =  +1.85      135  |   +0.19 1487 |   +1.66  227 |  +12.71  530 |  Fairfield
 559  Austin Swartz             =  +1.85      323  |   +0.65 1023 |   +1.20  470 |   +9.03  797 |  Creighton
 560  Adrian Wooley             =  +1.85      359  |   +1.69  334 |   +0.16 1462 |   +7.64  907 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Jack Benter               =  +1.85      271  |   +1.30  523 |   +0.54 1028 |   +9.00  799 |  Purdue
 562  Mekhi Wallace             =  +1.84       95  |   +1.25  558 |   +0.59  975 |   +3.37 1270 |  A&M-Corpus Christi
 563  Imanuel Zorgvol           =  +1.84      201  |   +0.55 1110 |   +1.29  426 |   +1.43 1435 |  Hofstra
 564  Trey Green                =  +1.84      348  |   +2.11  199 |   -0.27 1923 |  +11.46  620 |  Saint Louis
 565  Martin Kalu               =  +1.84      236  |   +1.27  543 |   +0.57 1001 |   +4.60 1157 |  Col. of Charleston
 566  Sekou Konneh              =  +1.84      212  |   +1.77  306 |   +0.07 1557 |  +12.94  513 |  San Diego
 567  Elias Rapieque            =  +1.83      165  |   -0.70 2369 |   +2.54   48 |   +8.80  819 |  Loyola Chicago
 568  Austin Maurer             =  +1.83      252  |   -0.87 2514 |   +2.70   33 |   +9.19  786 |  Stanford
 569  Jared Turner              =  +1.83      293  |   +1.63  361 |   +0.20 1417 |   +5.41 1084 |  Old Dominion
 570  Marcus Spears Jr.         =  +1.83      264  |   +0.30 1357 |   +1.52  297 |  +19.45  213 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Kaden Gumbs               =  +1.82      226  |   +1.04  676 |   +0.78  801 |  +19.50  210 |  Texas St.
 572  Trey McKenney             =  +1.82      401  |   +2.21  162 |   -0.39 2062 |   +6.23 1007 |  Michigan
 573  Ilija Milijasevic         =  +1.82      283  |   +1.25  561 |   +0.57  995 |  +12.14  569 |  Wright St.
 574  Alex Steen                =  +1.82      208  |   +2.06  208 |   -0.24 1889 |  +16.12  342 |  Florida St.
 575  Trent Perry               =  +1.82      128  |   +2.15  182 |   -0.33 1983 |  +17.57  284 |  Kansas
 576  Corey Stephenson          =  +1.82      292  |   +0.66 1018 |   +1.16  502 |  +18.29  257 |  Ole Miss
 577  Roman Siulepa             =  +1.82      150  |   -0.14 1809 |   +1.95  139 |  +21.33  155 |  Ole Miss
 578  CJ Worsham                =  +1.81      171  |   +1.37  475 |   +0.44 1140 |   +2.31 1357 |  A&M-Corpus Christi
 579  Andrew Meadow             =  +1.81      287  |   +1.85  268 |   -0.04 1680 |   +7.61  910 |  Oregon
 580  Braeden Shrewsberry       =  +1.81      373  |   +2.41  120 |   -0.60 2295 |  +10.68  681 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Sader Servilus            =  +1.80      119  |   +0.51 1157 |   +1.29  429 |  +12.80  524 |  Valparaiso
 582  Dylan Ducommun            =  +1.80      256  |   +1.13  623 |   +0.68  904 |   +0.43 1537 |  Buffalo
 583  Brant Byers               =  +1.80      254  |   +0.16 1510 |   +1.64  236 |   +8.57  834 |  Penn St.
 584  Braden Pierce             =  +1.80      201  |   +0.39 1282 |   +1.41  364 |   +7.19  944 |  Col. of Charleston
 585  Austin Parks              =  +1.80      270  |   +0.63 1045 |   +1.17  491 |   +4.60 1158 |  Toledo
 586  Zach Bleshoy              =  +1.80      248  |   +1.64  357 |   +0.16 1458 |   +8.23  862 |  Chattanooga
 587  Keoni Sacco               =  +1.80      102  |   +1.36  479 |   +0.43 1144 |  +19.56  206 |  Saint Joseph's
 588  Matthew Willenborg        =  +1.80      257  |   +1.30  528 |   +0.50 1070 |   +5.30 1094 |  Cal St. Fullerton
 589  Ari Fulton                =  +1.79      323  |   +0.72  953 |   +1.07  568 |  +12.21  564 |  St. Bonaventure
 590  Kamden McGilveary         =  +1.78      163  |   +1.28  537 |   +0.51 1064 |   +1.14 1461 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Owen Freeman              =  +1.78      161  |   +2.20  166 |   -0.42 2089 |  +16.68  316 |  Auburn
 592  Justin Pippen             =  +1.78      313  |   +1.85  267 |   -0.07 1724 |   +7.83  898 |  Ohio St.
 593  Logan Imes                =  +1.78      250  |   +0.75  920 |   +1.02  601 |  +10.71  678 |  Notre Dame
 594  DeShawn Harris-Smith      =  +1.78      327  |   +0.35 1312 |   +1.42  356 |   +6.00 1025 |  Delaware
 595  Kash Polk                 =  +1.77      181  |   +1.11  640 |   +0.67  912 |   +4.60 1160 |  Jacksonville St.
 596  Jonathan Barton           =  +1.77      181  |   -0.49 2162 |   +2.26   77 |  +10.93  663 |  Towson
 597  Jason Scott               =  +1.77       98  |   +1.68  342 |   +0.09 1536 |   +2.91 1305 |  Cal Poly
 598  Jeremiah Anderson         =  +1.77      227  |   +0.81  874 |   +0.96  655 |   +1.28 1448 |  Merrimack
 599  Josh Scovens              =  +1.76      385  |   +1.03  683 |   +0.73  853 |  +12.66  535 |  Davidson
 600  Conrad Martinez           =  +1.76      176  |   +0.72  946 |   +1.04  590 |  +18.88  235 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Edwin Suarez Jr.          =  +1.76      121  |   +1.68  338 |   +0.08 1547 |   +8.39  848 |  Temple
 602  Tristian Ford             =  +1.76      326  |   +2.50  102 |   -0.74 2410 |   +7.92  885 |  Dayton
 603  BJ Plummer                =  +1.76      227  |   +0.29 1375 |   +1.47  324 |   +1.22 1455 |  North Florida
 604  Zayden High               =  +1.76      322  |   +0.58 1078 |   +1.18  480 |  +11.62  610 |  South Fla.
 605  Cooper Bowser             =  +1.76      290  |   +0.27 1396 |   +1.49  315 |  +14.06  444 |  Arkansas
 606  Avantae Parker            =  +1.76      325  |   +0.83  853 |   +0.92  690 |   +0.79 1493 |  Queens (NC)
 607  Maper Maker               =  +1.75      100  |   +2.03  220 |   -0.28 1933 |  +21.81  137 |  Arkansas
 608  Trey Pearson              =  +1.75      139  |   +0.38 1291 |   +1.38  383 |  +22.12  124 |  High Point
 609  CJ Shaw                   =  +1.75      219  |   +0.23 1434 |   +1.52  302 |  +14.76  412 |  UC Santa Barbara
 610  Kevin Patton Jr.          =  +1.75      221  |   +1.71  327 |   +0.04 1598 |   -4.05 1954 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Bobby Durkin              =  +1.75      278  |   +1.26  554 |   +0.49 1085 |  +11.18  642 |  Minnesota
 612  Styles Phipps             =  +1.74      284  |   +0.47 1203 |   +1.28  434 |  +12.23  559 |  Nevada
 613  Kyle Jorgensen            =  +1.74      321  |   +0.63 1044 |   +1.11  539 |   +5.61 1061 |  Colorado St.
 614  Jakub Szumert             =  +1.74      254  |   +0.31 1354 |   +1.43  351 |  +15.45  377 |  SMU
 615  Jace Whiting              =  +1.74      218  |   +1.42  454 |   +0.32 1273 |  +10.34  707 |  UTEP
 616  Brad Longcor III          =  +1.74      313  |   +1.83  277 |   -0.09 1744 |   +8.24  860 |  Santa Clara
 617  RJ Johnson                =  +1.73      296  |   +0.24 1423 |   +1.49  314 |   +9.87  747 |  Mississippi St.
 618  Brady Dunlap              =  +1.73      194  |   +0.19 1484 |   +1.54  288 |  +13.41  488 |  Georgia
 619  Myles Rigsby              =  +1.73      281  |   -0.29 1969 |   +2.02  125 |  +12.54  544 |  Tulsa
 620  Adrian Myers              =  +1.73      285  |   +0.67 1006 |   +1.05  583 |   +8.58  831 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Aaron McBride             =  +1.73      275  |   +0.46 1215 |   +1.27  437 |   +5.61 1058 |  LMU (CA)
 622  Andrew Alekseyenko        =  +1.72      234  |   +0.48 1186 |   +1.25  449 |   +1.22 1456 |  Colgate
 623  Panagiotis Pagonis        =  +1.72      223  |   +0.71  964 |   +1.01  611 |   +3.80 1241 |  Drexel
 624  Teagan Moore              =  +1.72      311  |   +0.79  892 |   +0.93  680 |   +5.12 1107 |  Western Ky.
 625  Mason Klabo               =  +1.72      277  |   +2.84   57 |   -1.12 2747 |   +5.80 1040 |  Illinois St.
 626  Niccolo Moretti           =  +1.71      291  |   +1.36  485 |   +0.36 1226 |  +10.59  688 |  Lamar University
 627  Cord Stansberry           =  +1.71       96  |   +1.05  672 |   +0.66  915 |  +19.17  221 |  Missouri
 628  Jake Wahlin               =  +1.71      266  |   +0.74  937 |   +0.97  640 |  +15.18  391 |  BYU
 629  Joshua Dent               =  +1.70      412  |   +1.78  297 |   -0.08 1730 |   +8.07  875 |  Saint Mary's (CA)
 630  Arne Osojnik              =  +1.70      109  |   -0.01 1696 |   +1.71  212 |   +4.80 1137 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Max Vanlaningham          =  +1.70      112  |   +0.18 1492 |   +1.51  303 |   +3.94 1228 |  Long Beach St.
 632  Tyler Bike                =  +1.69      367  |   +0.33 1335 |   +1.36  390 |   +0.11 1565 |  New Hampshire
 633  Brooklyn Hicks            =  +1.69      303  |   +0.55 1111 |   +1.14  513 |   +2.39 1349 |  CSUN
 634  Finley Bizjack            =  +1.69      250  |   +0.57 1092 |   +1.12  521 |  +15.52  370 |  West Virginia
 635  Arden Conyers             =  +1.69      179  |   +0.95  755 |   +0.74  848 |  +14.22  438 |  Charlotte
 636  Isaiah Elohim             =  +1.68      259  |   +1.07  657 |   +0.61  951 |  +15.16  394 |  Virginia Tech
 637  Braydon Hawthorne         =  +1.68      161  |   +1.03  684 |   +0.65  922 |  +11.64  609 |  Kentucky
 638  Marcus Millender          =  +1.68      333  |   +1.34  495 |   +0.34 1249 |  +10.80  674 |  Georgia
 639  Isaia Howard              =  +1.68      270  |   +1.43  449 |   +0.25 1358 |  +13.62  474 |  Iowa
 640  Connor Igoe               =  +1.67      354  |   +0.09 1594 |   +1.58  263 |   +7.92  886 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Josh Pascarelli           =  +1.67      365  |   +0.34 1325 |   +1.33  412 |   +3.58 1254 |  Colorado St.
 642  Koren Johnson             =  +1.67      144  |   +0.18 1491 |   +1.49  316 |   +9.93  740 |  Portland St.
 643  Garret Dutro              =  +1.67      131  |   +0.86  832 |   +0.81  780 |   +2.07 1377 |  Montana
 644  Tristan Vukotic           =  +1.67      106  |   +1.19  593 |   +0.48 1090 |  +13.52  481 |  Rice
 645  Eric Michaels             =  +1.67      238  |   +0.41 1267 |   +1.26  441 |   +4.40 1176 |  American
 646  Paulius Murauskas         =  +1.66      391  |   +1.02  691 |   +0.63  933 |  +11.44  621 |  Arizona St.
 647  Michael Phillips II       =  +1.66      134  |   +0.69  991 |   +0.97  644 |  +23.10  102 |  Marquette
 648  Juslin Bodo Bodo          =  +1.65      150  |   +1.15  609 |   +0.50 1068 |  +18.08  266 |  Baylor
 649  Amani Hansberry           =  +1.65      316  |   +1.64  356 |   +0.01 1632 |  +13.88  458 |  Virginia Tech
 650  Evan Sterck               =  +1.65      216  |   +1.01  704 |   +0.64  926 |   -5.59 2096 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Rikus Schulte             =  +1.65      178  |   +1.09  647 |   +0.56 1004 |  +12.93  515 |  Fordham
 652  Jackson Keith             =  +1.65      226  |   +0.91  789 |   +0.74  850 |  +13.44  486 |  Davidson
 653  Isaiah Sy                 =  +1.65      203  |   -0.11 1785 |   +1.76  192 |  +12.63  537 |  San Diego St.
 654  Kobi Pearson              =  +1.64      136  |   +0.52 1137 |   +1.12  524 |  +10.83  671 |  SFA
 655  Zach Halligan             =  +1.64      171  |   +0.06 1625 |   +1.59  261 |  +12.13  570 |  Akron
 656  PJ Haggerty               =  +1.64      323  |   +0.05 1628 |   +1.60  256 |  +10.98  658 |  Texas A&M
 657  Jimmy Oladokun Jr.        =  +1.64      246  |   +0.13 1555 |   +1.52  301 |   +7.54  918 |  Rice
 658  Anthony Ponga             =  +1.64      250  |   +1.27  547 |   +0.37 1207 |   +4.35 1185 |  Cal St. Fullerton
 659  Jacolb Fredson-Cole       =  +1.64      366  |   +1.91  252 |   -0.27 1928 |   +4.94 1124 |  Georgia St.
 660  Max Weisbrod              =  +1.64      340  |   +3.30   28 |   -1.67 3037 |   +4.97 1122 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Emmanuel Kanga            =  +1.64      189  |   +0.25 1422 |   +1.39  373 |  +16.32  334 |  George Mason
 662  Cooper Campbell           =  +1.63      279  |   +1.40  462 |   +0.23 1379 |   +6.60  977 |  Liberty
 663  Shane Kirker              =  +1.63      243  |   +1.73  319 |   -0.10 1752 |   -5.04 2046 |  Mercyhurst
 664  Efeosa Oliogu-Elabor      =  +1.63      242  |   +0.78  897 |   +0.85  749 |  +15.55  366 |  George Mason
 665  Jake Wilkins              =  +1.62      259  |   +1.24  567 |   +0.38 1201 |   +9.32  771 |  California
 666  Eric Mahaffey             =  +1.62      176  |   +0.55 1107 |   +1.07  567 |  +14.87  409 |  Cincinnati
 667  Mekhi Mason               =  +1.62      364  |   +1.19  594 |   +0.44 1142 |   +8.11  871 |  San Jose St.
 668  Rashad King               =  +1.62      418  |   +0.69  983 |   +0.92  689 |   +0.35 1546 |  Northeastern
 669  Magoon Gwath              =  +1.62      217  |   -0.04 1724 |   +1.66  230 |  +14.20  440 |  DePaul
 670  Gavin Sykes               =  +1.61      254  |   +0.26 1403 |   +1.35  399 |  +12.44  551 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Dorian Grosber            =  +1.61      420  |   +0.93  774 |   +0.68  901 |   +0.38 1542 |  Northeastern
 672  Aleksas Bieliauskas       =  +1.61      261  |   +0.21 1463 |   +1.40  370 |  +11.15  644 |  South Carolina
 673  Courterius Scott          =  +1.61      116  |   -0.53 2208 |   +2.14  102 |  +11.89  588 |  SFA
 674  Jaxson Thompson           =  +1.61      292  |   +1.48  417 |   +0.13 1489 |   +6.16 1012 |  Rice
 675  Sam Hughes                =  +1.60      325  |   +0.52 1144 |   +1.08  556 |   +4.24 1194 |  Boston U.
 676  Amare Bynum               =  +1.60      382  |   +2.17  174 |   -0.57 2257 |   +7.80  900 |  Ohio St.
 677  Noah Barnett              =  +1.60      303  |   +2.57   89 |   -0.97 2626 |   +0.78 1496 |  Vermont
 678  Justin Nordin             =  +1.60      126  |   +0.13 1553 |   +1.48  321 |   +0.96 1476 |  Navy
 679  Jaquay Randolph           =  +1.60      321  |   +1.23  576 |   +0.38 1205 |   +0.49 1523 |  Portland St.
 680  Ian Jackson               =  +1.60      315  |   +0.60 1063 |   +1.00  623 |  +15.20  388 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Jayden Tyler              =  +1.60      160  |   +0.42 1252 |   +1.18  484 |   +0.50 1520 |  Youngstown St.
 682  Jordan Frison             =  +1.60      254  |   +1.70  331 |   -0.10 1756 |  +10.67  683 |  Wichita St.
 683  AJ Levine                 =  +1.60      127  |   +0.44 1232 |   +1.16  501 |   +8.94  806 |  Penn
 684  Aiden Argabright          =  +1.59      327  |   +0.85  840 |   +0.74  845 |   +7.28  936 |  Richmond
 685  Harry Bates               =  +1.59      219  |   +0.30 1366 |   +1.29  427 |   +0.45 1533 |  Denver
 686  DJ Hudson                 =  +1.59      104  |   +1.24  569 |   +0.35 1232 |  +16.97  307 |  UIC
 687  Andreas Holst             =  +1.58      117  |   +1.95  244 |   -0.37 2033 |   +5.11 1108 |  FIU
 688  Alex Dickeson             =  +1.58      310  |   +1.18  599 |   +0.40 1170 |   +7.99  881 |  Colorado
 689  CJ O'Hara                 =  +1.57      287  |   +0.90  798 |   +0.67  908 |  +10.95  661 |  Wright St.
 690  Justin Neely              =  +1.57      196  |   +2.00  226 |   -0.42 2091 |   +9.41  763 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Michael Zanoni            =  +1.57      368  |   +1.54  396 |   +0.04 1602 |   +3.90 1234 |  Penn
 692  Maxim Logue               =  +1.57      106  |   +0.42 1248 |   +1.15  510 |   +7.06  954 |  Memphis
 693  Jalen Jackson             =  +1.57      336  |   +1.07  656 |   +0.50 1071 |  +10.09  728 |  Butler
 694  Brewer Carruth            =  +1.57      111  |   -0.16 1842 |   +1.73  201 |   +4.34 1188 |  Southern Miss.
 695  DeMarcus Surratt          =  +1.56      226  |   +1.32  511 |   +0.24 1368 |   -0.66 1623 |  Bellarmine
 696  Jelani Hamilton           =  +1.56      230  |   +2.15  183 |   -0.58 2279 |   +5.28 1096 |  Fla. Atlantic
 697  Darrel Yepdo              =  +1.56      163  |   +1.07  660 |   +0.49 1080 |   +4.10 1209 |  Vermont
 698  Tanner Davis              =  +1.56      113  |   +1.07  659 |   +0.49 1083 |   +9.31  774 |  Utah Valley
 699  Zacch Wiggins             =  +1.55      350  |   +1.14  616 |   +0.42 1155 |   +4.17 1203 |  Old Dominion
 700  Khaafiq Myers             =  +1.55      325  |   +0.61 1060 |   +0.94  673 |   +9.12  790 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Money Williams            =  +1.55      291  |   +1.16  606 |   +0.39 1194 |   +9.85  748 |  Boston College
 702  Yanis Bamba               =  +1.55      169  |   -0.73 2391 |   +2.28   76 |   -0.34 1596 |  Maine
 703  Malachi Richmond          =  +1.55      196  |   +1.02  690 |   +0.53 1043 |   -2.74 1821 |  Eastern Wash.
 704  Davion Hill               =  +1.55      241  |   +2.03  218 |   -0.48 2167 |  +10.73  677 |  San Diego
 705  Makaih Williams           =  +1.55      173  |   +1.06  665 |   +0.49 1086 |  +15.89  354 |  Grand Canyon
 706  Macon Emory               =  +1.55      192  |   +0.68  995 |   +0.86  736 |  +14.56  423 |  Tulsa
 707  Renars Sondors            =  +1.55      179  |   +2.09  201 |   -0.54 2230 |  +12.21  565 |  Wyoming
 708  Kajus Kublickas           =  +1.54      268  |   +0.55 1109 |   +1.00  624 |   +1.09 1469 |  South Dakota
 709  Naithan George            =  +1.54      391  |   +0.68  998 |   +0.86  739 |  +11.79  597 |  Pittsburgh
 710  TJ Nadeau                 =  +1.54      295  |   +1.00  708 |   +0.54 1030 |   +3.79 1243 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Filip Petkovski           =  +1.53      281  |   +0.69  989 |   +0.84  752 |   +5.56 1069 |  UT Martin
 712  Christian Jeffrey         =  +1.53      209  |   -0.69 2358 |   +2.22   87 |   +8.88  812 |  Loyola Chicago
 713  Isaiah Brown              =  +1.53      138  |   +0.96  746 |   +0.58  993 |  +13.99  446 |  Florida
 714  RJ Smith                  =  +1.53      183  |   -0.18 1862 |   +1.71  214 |  +14.26  434 |  UC Santa Barbara
 715  Bruno Alocen              =  +1.53      163  |   +0.33 1339 |   +1.20  465 |   +8.99  801 |  Valparaiso
 716  Josh Gatete               =  +1.52      189  |   +0.95  757 |   +0.58  992 |   +5.65 1053 |  Air Force
 717  Mark Mitchell             =  +1.51      242  |   +1.51  401 |   +0.00 1643 |  +16.32  333 |  Missouri
 718  Tanner Toolson            =  +1.51      294  |   +1.98  234 |   -0.46 2148 |  +13.57  478 |  TCU
 719  Parker Robinson           =  +1.51      140  |   +1.62  366 |   -0.11 1757 |  +20.11  190 |  Oklahoma St.
 720  Jadis Jones               =  +1.51      175  |   -0.18 1860 |   +1.68  221 |  +12.07  577 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Bryce Slay                =  +1.51      359  |   +0.92  784 |   +0.59  976 |   +7.45  925 |  Marshall
 722  Jayden Jones              =  +1.51      187  |   -0.19 1877 |   +1.69  218 |   +1.94 1393 |  Tennessee St.
 723  Kennard Davis Jr.         =  +1.50      294  |   +0.43 1239 |   +1.07  565 |  +13.39  490 |  Missouri
 724  Alex Mack                 =  +1.50      206  |   +0.20 1479 |   +1.30  423 |   -7.54 2278 |  Canisius
 725  Jordan Watford            =  +1.50      386  |   +2.28  148 |   -0.78 2455 |   -0.58 1616 |  Queens (NC)
 726  DaKari Spear              =  +1.50      157  |   -1.02 2644 |   +2.52   49 |  +23.21  100 |  Texas Tech
 727  Jermaine Washington       =  +1.50      284  |   +0.41 1263 |   +1.09  551 |   -1.71 1721 |  New Mexico St.
 728  Mekhi Lowery              =  +1.50      281  |   +0.64 1041 |   +0.86  742 |   +8.85  815 |  UIC
 729  Tyrell Ward               =  +1.50      115  |   +1.10  644 |   +0.40 1179 |  +19.12  224 |  VCU
 730  Xzayvier Brown            =  +1.50      274  |   +0.11 1570 |   +1.38  377 |   +8.87  813 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Ishan Sharma              =  +1.49      349  |   +1.83  275 |   -0.34 1999 |  +11.40  627 |  Saint Louis
 732  M.J. Wardlow              =  +1.49      171  |   +1.56  388 |   -0.07 1725 |   +9.12  789 |  Lamar University
 733  Dez White                 =  +1.47      181  |   +1.17  604 |   +0.30 1302 |   +5.54 1070 |  Temple
 734  Chase Walker              =  +1.47      209  |   +2.87   55 |   -1.40 2922 |   +6.18 1011 |  Illinois St.
 735  Elliot Cadeau             =  +1.47      384  |   +0.34 1327 |   +1.13  520 |   +6.57  979 |  Michigan
 736  Caden Wilkins             =  +1.47      233  |   +1.39  470 |   +0.08 1545 |   +7.22  942 |  St. Thomas (MN)
 737  Iyran Francis Jr.         =  +1.46      229  |   +0.94  766 |   +0.53 1042 |   +7.53  920 |  Louisiana Tech
 738  Tristan Beckford          =  +1.46      263  |   +1.53  397 |   -0.07 1723 |   +5.39 1087 |  Bowling Green
 739  Malachi Moreno            =  +1.45      281  |   +2.18  168 |   -0.73 2407 |   +6.65  975 |  Kentucky
 740  Maxim Klitschko           =  +1.45      159  |   +0.83  863 |   +0.63  939 |   +6.35  993 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Koree Cotton              =  +1.45      263  |   -0.01 1698 |   +1.45  332 |  +13.86  462 |  DePaul
 742  Dominic Eason             =  +1.44      219  |   +1.10  645 |   +0.35 1239 |   +8.17  865 |  Lamar University
 743  Elijah Price              =  +1.44      299  |   +1.13  621 |   +0.31 1281 |  +10.55  690 |  Nevada
 744  Josiah Sanders            =  +1.44       99  |   +1.33  506 |   +0.11 1507 |   -0.00 1576 |  Montana
 745  Todd Brogna               =  +1.44      252  |   -0.00 1691 |   +1.44  343 |   -0.97 1646 |  Merrimack
 746  Diego Trejo-Delgado       =  +1.43      163  |   +0.98  731 |   +0.45 1122 |   +2.09 1375 |  Idaho
 747  Derek Rollins             =  +1.43      127  |   +0.62 1055 |   +0.81  774 |   +1.26 1452 |  Lindenwood
 748  Jaland Lowe               =  +1.43      420  |   +1.69  333 |   -0.27 1919 |  +10.82  672 |  Georgetown
 749  Dante Censori-Hercules    =  +1.43      177  |   +0.48 1181 |   +0.95  669 |   +1.21 1457 |  Portland
 750  Roor Akhuar               =  +1.42      200  |   +0.31 1353 |   +1.11  527 |  +11.25  635 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Davante Hackett           =  +1.42      193  |   +1.19  588 |   +0.23 1381 |   +7.48  922 |  Tennessee Tech
 752  Jalen Haralson            =  +1.42      198  |   +1.81  285 |   -0.38 2053 |   +9.24  780 |  Tennessee
 753  Aleksa Milenkovic         =  +1.42      127  |   +0.51 1163 |   +0.91  698 |   +3.44 1267 |  California Baptist
 754  Denton Forsythe           =  +1.41      145  |   +0.48 1177 |   +0.93  686 |  +16.00  349 |  Tulsa
 755  Morris Ugusuk             =  +1.41      274  |   +1.73  321 |   -0.31 1971 |   +6.42  988 |  Stony Brook
 756  Brayden O'Connor          =  +1.41      324  |   -0.17 1849 |   +1.58  267 |  +13.34  492 |  George Mason
 757  Quel'Ron House            =  +1.41      260  |   +1.35  488 |   +0.06 1572 |  +13.36  491 |  Texas St.
 758  Derrick Green             =  +1.41      193  |   -0.66 2320 |   +2.07  117 |   +2.21 1364 |  Coastal Carolina
 759  Dominik Robinson          =  +1.41      132  |   +1.29  530 |   +0.12 1496 |   +4.35 1186 |  Washington St.
 760  Michael Mora              =  +1.41      218  |   +0.58 1077 |   +0.83  762 |  +12.79  526 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Tyler Jackson             =  +1.41      130  |   +0.93  770 |   +0.47 1103 |   -1.23 1672 |  Hampton
 762  TJ Drain                  =  +1.41      129  |   +1.41  459 |   +0.00 1640 |  +11.08  649 |  Liberty
 763  Davion Hannah             =  +1.40      151  |   -0.56 2232 |   +1.96  138 |  +16.87  310 |  South Carolina
 764  Chadlyn Traylor           =  +1.40      254  |   +0.85  843 |   +0.56 1010 |  +12.81  523 |  Wright St.
 765  Jurian Dixon              =  +1.40       96  |   +0.92  783 |   +0.48 1097 |  +23.64   92 |  Virginia
 766  Ernas Valauskas           =  +1.40      114  |   +0.29 1376 |   +1.11  538 |  +10.21  717 |  Dartmouth
 767  Garrett Johnson           =  +1.40      318  |   +1.63  362 |   -0.23 1880 |   +9.32  773 |  South Fla.
 768  Zach Philipkoski          =  +1.40      350  |   +1.23  575 |   +0.17 1444 |  +10.44  696 |  St. Bonaventure
 769  Pearson Carmichael        =  +1.39      248  |   +0.67 1007 |   +0.72  867 |  +11.89  587 |  Boise St.
 770  Grayson Grove             =  +1.39      212  |   +1.62  365 |   -0.23 1883 |  +10.85  668 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Shane Pendergrass         =  +1.39      153  |   +0.63 1043 |   +0.75  830 |  +17.00  304 |  George Mason
 772  Kobe McDowell-White       =  +1.39      307  |   +1.34  499 |   +0.05 1580 |   +5.93 1033 |  Chattanooga
 773  Aleks Alston              =  +1.39      221  |   +0.76  918 |   +0.63  936 |   +3.61 1252 |  UAB
 774  Rob Dockery               =  +1.38      236  |   +0.20 1473 |   +1.18  479 |   +4.39 1177 |  La Salle
 775  Taylor Bol Bowen          =  +1.38      122  |   +0.94  767 |   +0.45 1125 |  +12.55  542 |  Oregon
 776  Jeremiah Jackson          =  +1.38      319  |   +1.87  263 |   -0.48 2165 |   +6.67  973 |  Southern Ill.
 777  Ladji Coulibaly           =  +1.38      133  |   +0.43 1237 |   +0.95  663 |  +15.99  351 |  Seattle U
 778  Caleb Sanders             =  +1.38      326  |   +2.68   75 |   -1.30 2859 |   +3.61 1253 |  Tennessee Tech
 779  Taj Manning               =  +1.38      151  |   +0.38 1287 |   +1.00  618 |  +20.68  175 |  Iowa St.
 780  Terrence Brown            =  +1.38      332  |   +0.56 1093 |   +0.82  772 |   +5.97 1028 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Ven-Allen Lubin           =  +1.38      351  |   +0.76  916 |   +0.62  946 |  +12.80  525 |  NC State
 782  Kachi Nzeh                =  +1.38      286  |   +0.22 1452 |   +1.15  505 |   +5.58 1065 |  Delaware
 783  Drew Scharnowski          =  +1.37       92  |   +1.02  689 |   +0.35 1234 |  +18.44  251 |  Duke
 784  DeShawn Gory              =  +1.37      382  |   +1.06  666 |   +0.31 1279 |  +16.52  325 |  Oregon St.
 785  Riccardo Greppi           =  +1.37      182  |   -0.15 1832 |   +1.52  296 |   -0.03 1579 |  Sam Houston
 786  Jalin Holland             =  +1.37      264  |   -0.06 1750 |   +1.43  348 |   +7.91  887 |  Colorado
 787  Martin Kheil              =  +1.37      172  |   -0.21 1899 |   +1.58  265 |   +7.86  892 |  Iona
 788  Elijah Moore              =  +1.37      297  |   +1.30  525 |   +0.06 1560 |   +7.60  911 |  McNeese
 789  Matas Buteliauskas        =  +1.36      114  |   -0.37 2037 |   +1.74  197 |   +5.72 1047 |  Buffalo
 790  Hayden Tibbits            =  +1.36      435  |   +1.96  241 |   -0.60 2289 |   +5.58 1064 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Arness Lawson             =  +1.36      178  |   +0.86  831 |   +0.50 1073 |  +10.39  703 |  Duquesne
 792  Will Heimbrodt            =  +1.36      330  |   -0.16 1835 |   +1.52  300 |  +12.23  561 |  Seattle U
 793  Joey Chammaa              =  +1.36      366  |   +0.75  925 |   +0.61  957 |   +6.93  963 |  San Jose St.
 794  Corneilous Williams       =  +1.36      196  |   +2.14  187 |   -0.78 2461 |   +4.14 1206 |  Memphis
 795  Christian Reeves          =  +1.36      109  |   +1.30  527 |   +0.06 1571 |  +16.64  318 |  Kansas
 796  Elmarko Jackson           =  +1.36      387  |   +2.33  136 |   -0.97 2637 |  +10.89  665 |  Georgetown
 797  Justin Kirby              =  +1.36      254  |   +0.14 1543 |   +1.22  456 |   +7.06  953 |  Miami (OH)
 798  Rob Lee Jr.               =  +1.35      225  |   +0.99  714 |   +0.36 1223 |   +7.63  909 |  Western Mich.
 799  Owen Foxwell              =  +1.35      319  |   +0.50 1164 |   +0.85  750 |   +4.76 1144 |  Wisconsin
 800  JRob Croy                 =  +1.35      203  |   +1.62  364 |   -0.27 1921 |  +15.60  365 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Chris Johnson             =  +1.35      304  |   +1.69  337 |   -0.34 1996 |  +16.39  328 |  Oregon St.
 802  Neiko Mundey              =  +1.35       96  |   +0.56 1097 |   +0.79  790 |  +24.37   76 |  Texas A&M
 803  Cole Cloer                =  +1.35      243  |   +0.74  931 |   +0.60  963 |   +5.40 1086 |  Alabama
 804  Kavien Jones              =  +1.35      139  |   +0.34 1324 |   +1.01  616 |   +6.08 1019 |  Tennessee St.
 805  Rolyns Aligbe             =  +1.35      174  |   -0.24 1925 |   +1.59  257 |  +15.65  362 |  Xavier
 806  Jamari McDowell           =  +1.35      276  |   +2.00  225 |   -0.65 2335 |  +13.80  465 |  Wake Forest
 807  Marcus Johnson            =  +1.34      262  |   +1.04  680 |   +0.31 1287 |   +9.65  756 |  South Carolina
 808  Trent Egbiremolen         =  +1.34      472  |   +1.51  402 |   -0.17 1823 |   +6.78  969 |  Siena
 809  Kai Rogers                =  +1.34      214  |   +0.06 1623 |   +1.28  431 |  +10.46  695 |  Oklahoma
 810  Dellquan Warren           =  +1.34      267  |   +1.17  600 |   +0.17 1448 |   +8.49  840 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Robert Vaihola            =  +1.34      292  |   +0.39 1283 |   +0.95  659 |   +9.06  794 |  San Jose St.
 812  Brian Harris              =  +1.34      113  |   +0.57 1081 |   +0.76  817 |   +4.56 1163 |  South Carolina St.
 813  Alex Lloyd                =  +1.34      117  |   +1.28  536 |   +0.06 1570 |  +19.05  228 |  Florida
 814  Trent Mosquera            =  +1.34      287  |   +1.39  467 |   -0.06 1704 |   +5.14 1104 |  Tennessee Tech
 815  Ryan Jackson, Jr.         =  +1.34      110  |   +0.95  752 |   +0.39 1193 |  +12.70  531 |  UTEP
 816  Malik Reneau              =  +1.33      226  |   +0.88  820 |   +0.45 1119 |  +18.56  247 |  Miami (FL)
 817  Lachlan Crate             =  +1.33      231  |   -0.02 1705 |   +1.35  400 |  +18.54  248 |  Murray St.
 818  Ade Popoola               =  +1.33      272  |   +0.82  870 |   +0.51 1061 |  +11.48  619 |  DePaul
 819  Lino Mark                 =  +1.32      275  |   +1.27  545 |   +0.05 1577 |   +8.24  859 |  Rutgers
 820  Promis N'Landu            =  +1.32      199  |   +0.90  803 |   +0.42 1152 |  +18.69  243 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Marcus Kell               =  +1.32      265  |   +1.67  346 |   -0.35 2022 |   +8.44  846 |  Furman
 822  Caden Powell              =  +1.32      190  |   +0.64 1033 |   +0.67  909 |  +13.05  511 |  Baylor
 823  Donovan Criss             =  +1.31      145  |   +0.37 1294 |   +0.94  672 |  +13.78  466 |  UTEP
 824  Reid Cason                =  +1.31      132  |   +0.60 1069 |   +0.72  869 |  +11.83  593 |  UTEP
 825  Roman Domon               =  +1.31      406  |   +0.79  890 |   +0.52 1051 |  +16.59  321 |  Murray St.
 826  Kam Craft                 =  +1.31      327  |   +1.24  565 |   +0.07 1556 |   +8.28  855 |  Georgia Tech
 827  KJ Younger                =  +1.31      201  |   +0.34 1323 |   +0.97  647 |  +13.76  468 |  Texas St.
 828  Eli Shetlar               =  +1.31      218  |   +0.56 1099 |   +0.75  833 |   +5.57 1068 |  Drake
 829  Nils Cooper               =  +1.31      242  |   +0.29 1381 |   +1.02  605 |   +5.71 1049 |  UC Irvine
 830  Thomas Bassong            =  +1.30      244  |   +0.68  994 |   +0.62  943 |  +10.84  670 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Parker Friedrichsen       =  +1.30      139  |   +1.02  695 |   +0.28 1324 |   +9.04  796 |  Washington
 832  Okku Federiko             =  +1.30      285  |   +0.83  864 |   +0.47 1105 |   +1.90 1400 |  Northwestern
 833  Kai Shinholster           =  +1.30      176  |   +0.05 1629 |   +1.25  446 |   +7.78  901 |  Minnesota
 834  Lase Olalere              =  +1.30      234  |   +0.02 1667 |   +1.28  435 |   +2.55 1336 |  Charleston So.
 835  Billy White III           =  +1.30      222  |   +2.17  175 |   -0.87 2543 |  +11.69  605 |  SMU
 836  Nathan De Sousa           =  +1.30      169  |   +1.87  261 |   -0.58 2268 |   +8.57  832 |  Gonzaga
 837  Augustinas Kiudulas       =  +1.30      221  |   -0.17 1852 |   +1.46  326 |   +8.52  838 |  Western Mich.
 838  Johan Munch               =  +1.29      187  |   +0.81  876 |   +0.48 1092 |  +12.04  579 |  SMU
 839  Noah Meeusen              =  +1.29      272  |   +1.21  583 |   +0.08 1544 |  +10.99  657 |  DePaul
 840  Brandon Jennings          =  +1.29      266  |   +1.44  440 |   -0.15 1806 |  +10.78  675 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Isaiah Chappell           =  +1.29      288  |   +0.78  895 |   +0.50 1067 |   +9.78  753 |  UC Davis
 842  AJ Bates                  =  +1.29      133  |   +0.04 1639 |   +1.25  447 |  +22.86  104 |  Utah St.
 843  Davis Fogle               =  +1.28      340  |   +0.29 1382 |   +1.00  621 |   +6.73  971 |  Gonzaga
 844  Evan Chatman              =  +1.28      171  |   -0.81 2461 |   +2.09  110 |  +14.58  421 |  Baylor
 845  Kyran Tilley              =  +1.28      327  |   -0.07 1762 |   +1.35  395 |   +5.51 1076 |  Louisiana Tech
 846  Elisee Assui              =  +1.28      261  |   +0.99  718 |   +0.29 1321 |  +12.69  533 |  Florida St.
 847  Will Garlock              =  +1.28      172  |   +0.47 1191 |   +0.81  781 |   +5.35 1090 |  Wisconsin
 848  Cam Scott                 =  +1.28      318  |   +2.45  113 |   -1.17 2779 |   +1.74 1410 |  Temple
 849  Marqus Marion             =  +1.27      253  |   +0.75  926 |   +0.52 1046 |   +3.89 1237 |  ETSU
 850  Oskar Giltay              =  +1.27      170  |   -0.26 1937 |   +1.53  294 |  +15.50  374 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Giannos Xanthopoulos      =  +1.27       99  |   -0.54 2216 |   +1.81  177 |   +3.92 1229 |  New Hampshire
 852  Brayden Boe               =  +1.27      151  |   +0.78  899 |   +0.49 1087 |  +23.30   98 |  Utah St.
 853  Ben Waller                =  +1.26      147  |   +1.46  424 |   -0.20 1855 |   +1.93 1397 |  UC Riverside
 854  Miles Rubin               =  +1.26      256  |   +0.70  978 |   +0.56 1003 |   +9.38  766 |  Tennessee
 855  Darnell Lloyd IV          =  +1.26      167  |   -0.98 2610 |   +2.24   83 |   +7.56  915 |  Boston U.
 856  London Praytor            =  +1.26      122  |   +0.29 1374 |   +0.97  646 |   +1.98 1385 |  Montana St.
 857  Landen Joseph             =  +1.26      287  |   +0.40 1270 |   +0.86  743 |   +6.26 1001 |  Dayton
 858  Kaiden Bailey             =  +1.26      145  |   +0.39 1280 |   +0.87  731 |  +11.66  608 |  Georgia Tech
 859  Bilal Abdur-Rahman        =  +1.26      156  |   -0.08 1771 |   +1.34  404 |   +0.78 1494 |  Alabama A&M
 860  Christian Martin          =  +1.26      109  |   +0.15 1530 |   +1.11  531 |   +7.04  957 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jack Janicki              =  +1.26      104  |   +0.77  904 |   +0.48 1094 |  +13.47  484 |  Wisconsin
 862  Grant Randall             =  +1.26      335  |   +1.15  610 |   +0.11 1508 |   +6.28  996 |  Dayton
 863  Cam Miles                 =  +1.25      326  |   +1.71  325 |   -0.46 2141 |   +1.98 1387 |  UNLV
 864  Eetu Heinonen             =  +1.25      125  |   +0.09 1600 |   +1.16  493 |  +17.31  291 |  Davidson
 865  Ian Inman                 =  +1.25      243  |   +1.07  654 |   +0.18 1437 |   +7.87  891 |  Colorado
 866  Abdramane Siby            =  +1.24      157  |   +0.64 1036 |   +0.60  966 |  +18.14  264 |  Syracuse
 867  Mervedi Miteo             =  +1.24       93  |   +0.75  922 |   +0.49 1081 |  +15.09  397 |  Rutgers
 868  Jonas Nichols             =  +1.24      119  |   +1.51  404 |   -0.27 1930 |  +11.41  625 |  Houston Christian
 869  Alex Wilkins              =  +1.23      267  |   +1.27  544 |   -0.04 1679 |   +6.01 1024 |  Kentucky
 870  Nolan Groves              =  +1.23      150  |   -1.50 2936 |   +2.74   31 |  +14.50  427 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Decarl Payne              =  +1.23      125  |   +0.28 1386 |   +0.95  662 |  +10.85  667 |  ETSU
 872  Kendall Campbell          =  +1.23      196  |   +0.40 1273 |   +0.83  761 |   +7.09  952 |  ETSU
 873  Justin Román              =  +1.23      214  |   +0.17 1504 |   +1.06  577 |   +4.87 1128 |  FIU
 874  Miles Byrd                =  +1.23      342  |   -0.17 1850 |   +1.39  374 |   +8.30  850 |  Providence
 875  Amadou Doumbia            =  +1.23      236  |   +0.14 1539 |   +1.08  554 |   +7.85  896 |  Arkansas St.
 876  Kaden Johnson             =  +1.23      197  |   +0.06 1618 |   +1.16  495 |   +5.51 1075 |  Eastern Mich.
 877  Braeden Smith             =  +1.22      381  |   +1.78  296 |   -0.56 2249 |  +10.51  692 |  Notre Dame
 878  Ryan Mela                 =  +1.22      214  |   +0.47 1194 |   +0.75  839 |   +5.19 1102 |  Providence
 879  Gabriel Landeira          =  +1.21      153  |   +0.69  990 |   +0.53 1041 |  +13.64  473 |  Georgetown
 880  Kaleb Banks               =  +1.21      171  |   +0.42 1254 |   +0.79  798 |  +11.97  583 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Beckett Currie            =  +1.21      313  |   +0.85  842 |   +0.36 1225 |   +0.18 1561 |  Lafayette
 882  Khalil London             =  +1.20      264  |   +0.71  961 |   +0.48 1091 |  -10.74 2551 |  ULM
 883  Lance Waddles             =  +1.20      385  |   +1.82  283 |   -0.62 2308 |   -0.99 1650 |  Campbell
 884  Braeden Carrington        =  +1.20      310  |   +0.52 1142 |   +0.67  906 |   +4.38 1180 |  Wisconsin
 885  Ty Owens                  =  +1.19      259  |   +1.01  706 |   +0.19 1429 |   +5.01 1116 |  Tennessee Tech
 886  Riley Kugel               =  +1.19      292  |   +1.44  442 |   -0.25 1896 |   +5.68 1052 |  UCF
 887  Jayden Riley              =  +1.19      104  |   +0.23 1440 |   +0.96  654 |   +3.46 1266 |  SIUE
 888  Kent Jackson              =  +1.19      340  |   +0.24 1431 |   +0.95  661 |   -1.88 1732 |  North Florida
 889  Anthony Nimani            =  +1.19      246  |   +0.43 1240 |   +0.76  819 |   +5.58 1063 |  Cornell
 890  Brock Mendoza             =  +1.19      152  |   +1.19  590 |   -0.00 1647 |   -0.98 1648 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Ryan Beasley              =  +1.19      368  |   +0.78  902 |   +0.41 1160 |   +4.72 1146 |  Washington
 892  Malik Mack                =  +1.18      368  |   +0.68 1005 |   +0.51 1065 |   +7.15  946 |  Providence
 893  Joaquim Boumtje Boumtje   =  +1.18      269  |   +0.26 1406 |   +0.92  694 |  +12.40  553 |  Duke
 894  Marcis Ponder             =  +1.18      237  |   +1.04  675 |   +0.14 1478 |  +14.58  420 |  Florida St.
 895  Jonathan Sanderson        =  +1.18      186  |   +1.11  635 |   +0.07 1555 |  +10.33  708 |  Notre Dame
 896  Sammy Jackson             =  +1.18       95  |   -0.35 2018 |   +1.53  291 |  +20.57  177 |  VCU
 897  Jemai Lake                =  +1.18      167  |   +0.88  818 |   +0.29 1311 |  +18.79  241 |  Oregon St.
 898  Trevon Lewis              =  +1.18      136  |   +0.23 1445 |   +0.95  667 |  -10.29 2517 |  Texas Southern
 899  Jonovan Wilkinson         =  +1.17      181  |   +0.89  811 |   +0.29 1320 |   +7.17  945 |  St. Thomas (MN)
 900  Baron Walker              =  +1.17      107  |   +0.64 1038 |   +0.53 1038 |  +12.50  546 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  RaSheed Jones             =  +1.17      193  |   +0.94  765 |   +0.23 1377 |   +9.63  757 |  Rutgers
 902  Gicarri Harris            =  +1.17      235  |   +1.34  503 |   -0.17 1820 |   +6.79  968 |  Purdue
 903  Davian Williams           =  +1.17      193  |   +0.11 1571 |   +1.06  578 |  -10.80 2562 |  Prairie View
 904  King Grace                =  +1.17      222  |   +1.65  355 |   -0.48 2164 |  +10.11  725 |  Mississippi St.
 905  Arrinten Page             =  +1.16      214  |   +0.64 1040 |   +0.52 1045 |   +8.19  864 |  Providence
 906  Landon Vanderwarker       =  +1.16      161  |   -0.42 2092 |   +1.58  262 |   +5.95 1029 |  Kent St.
 907  Torian Lee                =  +1.16      111  |   +0.26 1414 |   +0.90  710 |   +9.41  765 |  UC Irvine
 908  Javan Simmons             =  +1.16      274  |   +1.10  643 |   +0.05 1579 |   +5.22 1100 |  Ohio
 909  Jayson Petty              =  +1.16      261  |   -0.04 1730 |   +1.20  467 |   -3.36 1886 |  Central Mich.
 910  Conrad Luczynski          =  +1.16      132  |   +0.89  816 |   +0.27 1336 |   -2.26 1772 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Cameron Fens              =  +1.15      112  |   +0.31 1349 |   +0.84  755 |   +8.84  817 |  North Carolina
 912  Kobi Williams             =  +1.15      246  |   +1.48  418 |   -0.33 1982 |  +11.56  614 |  Tulsa
 913  Denis Badalau             =  +1.15      112  |   +0.02 1666 |   +1.13  519 |  +10.41  701 |  Towson
 914  Darren Buchanan Jr.       =  +1.15      281  |   +0.24 1430 |   +0.91  699 |   +8.41  847 |  Rutgers
 915  Kenyon Giles              =  +1.15      294  |   +1.45  433 |   -0.30 1960 |  +10.49  694 |  Wichita St.
 916  David Tubek               =  +1.15      268  |   +0.34 1328 |   +0.81  779 |   -5.23 2062 |  USC Upstate
 917  Sam Brown                 =  +1.15      348  |   +0.87  826 |   +0.28 1326 |  +11.41  626 |  Davidson
 918  Goc Malual                =  +1.15       99  |   -1.55 2963 |   +2.70   34 |  +12.31  556 |  Colorado
 919  Jameel Brown              =  +1.15      179  |   -0.42 2088 |   +1.57  271 |   +8.04  878 |  Delaware
 920  Cameron Lomax             =  +1.15      117  |   +2.03  217 |   -0.89 2552 |  +16.08  344 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Kolton Mitchell           =  +1.14      263  |   +1.50  408 |   -0.36 2026 |   +6.05 1021 |  Ohio
 922  Lathan Sommerville        =  +1.14      188  |   +1.38  472 |   -0.24 1890 |   +5.61 1060 |  Washington
 923  Cavin Holden              =  +1.14      265  |   +1.25  557 |   -0.12 1774 |   -1.92 1734 |  Montana St.
 924  Ahmere Carson             =  +1.14      283  |   +0.82  868 |   +0.32 1277 |   -1.34 1684 |  Green Bay
 925  Anton Bonke               =  +1.14      132  |   -0.08 1773 |   +1.22  455 |  +16.01  348 |  Michigan St.
 926  Ian Platteeuw             =  +1.13      292  |   -0.20 1885 |   +1.33  409 |  +11.73  601 |  Davidson
 927  Braden Frager             =  +1.13      354  |   +1.16  608 |   -0.02 1668 |  +15.75  359 |  Nebraska
 928  Jaxson Ford               =  +1.13      174  |   +0.22 1459 |   +0.91  702 |   -2.59 1809 |  East Texas A&M
 929  Vincent Delano            =  +1.12      214  |   +0.96  747 |   +0.17 1446 |   -5.21 2060 |  Northern Colo.
 930  Benicio Leons             =  +1.12      187  |   +0.42 1257 |   +0.70  882 |   -2.99 1846 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Karim Rtail               =  +1.12      194  |   +2.56   90 |   -1.44 2946 |   +2.32 1354 |  Campbell
 932  Ben Defty                 =  +1.12      192  |   +0.02 1672 |   +1.11  542 |  +14.24  435 |  Arizona St.
 933  Eli Herbert               =  +1.12      253  |   +1.33  507 |   -0.21 1863 |   +5.32 1092 |  Liberty
 934  Nick Townsend             =  +1.12      381  |   +0.71  966 |   +0.41 1158 |   +8.12  869 |  Stanford
 935  Cedric Taylor III         =  +1.12      417  |   -0.68 2341 |   +1.79  183 |   +2.03 1381 |  Howard
 936  Trevor Mullin             =  +1.12      344  |   +0.86  835 |   +0.26 1349 |   -3.31 1882 |  Yale
 937  Boubacar Djigo            =  +1.12      134  |   +0.72  949 |   +0.40 1177 |  +10.10  727 |  Marshall
 938  Jonathan Griman           =  +1.11      125  |   +0.39 1279 |   +0.72  857 |   +8.29  854 |  Arizona St.
 939  Luka Jovanovic            =  +1.11       91  |   +0.43 1238 |   +0.68  900 |   +3.99 1221 |  Middle Tenn.
 940  Colin White               =  +1.11      121  |   +0.23 1437 |   +0.88  728 |  +10.63  684 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Sean Cusano               =  +1.11      134  |   +1.39  466 |   -0.29 1944 |   +8.54  836 |  Chattanooga
 942  Kanaan Carlyle            =  +1.10      334  |   +1.06  662 |   +0.04 1590 |   +3.16 1283 |  Fla. Atlantic
 943  Dax Hall                  =  +1.10      196  |   +1.77  303 |   -0.67 2354 |  +11.92  586 |  New Mexico
 944  Timothy Bollin            =  +1.10      255  |   -0.09 1776 |   +1.19  475 |   +2.37 1351 |  Brown
 945  Emmanuel Okorafor         =  +1.10      113  |   +0.88  821 |   +0.23 1387 |  +10.41  699 |  Wichita St.
 946  Moussa Konare             =  +1.10      159  |   -0.11 1787 |   +1.21  459 |   +4.78 1139 |  Western Ky.
 947  Vaughn Weems              =  +1.10      278  |   +0.87  825 |   +0.23 1380 |  +10.05  734 |  Nevada
 948  Shane Cherry              =  +1.10      228  |   +0.94  762 |   +0.16 1459 |   -2.56 1805 |  Mercer
 949  Jaylen Alexander          =  +1.10      217  |   -1.16 2741 |   +2.26   80 |   +0.39 1540 |  Kansas St.
 950  Martay Barnes             =  +1.09      164  |   +0.47 1202 |   +0.63  937 |  +13.12  505 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jaydon Young              =  +1.09      186  |   +0.92  782 |   +0.17 1442 |   +7.34  933 |  North Carolina
 952  Triston Wilson            =  +1.09      316  |   +1.39  471 |   -0.30 1954 |   -3.47 1896 |  Presbyterian
 953  Ronnie Harrison           =  +1.09      267  |   +0.73  940 |   +0.35 1230 |   +0.98 1475 |  Washington St.
 954  Jamarion Batemon          =  +1.09      247  |   +0.63 1047 |   +0.46 1118 |  +16.03  346 |  Iowa St.
 955  Jerrin Samuel             =  +1.09      133  |   +0.16 1522 |   +0.93  684 |  +11.15  643 |  Furman
 956  Kameron Foman             =  +1.09      262  |   +0.53 1125 |   +0.55 1017 |   -6.24 2157 |  Chicago St.
 957  Caleb Foster              =  +1.08      244  |   +0.60 1064 |   +0.48 1096 |  +11.76  599 |  Duke
 958  Luke Laczkowski           =  +1.08       94  |   +0.16 1514 |   +0.92  692 |  +16.98  306 |  Saint Louis
 959  Jake DiMichele            =  +1.08      220  |   +0.78  894 |   +0.30 1303 |  +10.03  735 |  Duquesne
 960  Jaxon Prunty              =  +1.08      130  |   +0.79  888 |   +0.29 1319 |   -1.09 1657 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Jalen Pitre               =  +1.08      156  |   +0.71  963 |   +0.37 1212 |   +0.44 1534 |  Buffalo
 962  Nino Carter-Smith         =  +1.08      111  |   +0.84  850 |   +0.24 1371 |   +7.92  884 |  NIU
 963  Dylan Williamson          =  +1.07      293  |   +0.30 1364 |   +0.77  809 |  +11.89  589 |  Rhode Island
 964  Mohammad Habhab           =  +1.07      302  |   -0.08 1767 |   +1.14  511 |   +4.37 1182 |  Eastern Mich.
 965  EJ Horton                 =  +1.06      163  |   -0.91 2548 |   +1.97  132 |   +8.19  863 |  North Texas
 966  Trevon Carter-Givens      =  +1.06      111  |   -0.37 2038 |   +1.43  350 |  +15.19  390 |  Creighton
 967  Beau Billingsley          =  +1.06      134  |   -0.44 2114 |   +1.50  311 |   +0.91 1479 |  A&M-Corpus Christi
 968  Devin Vanterpool          =  +1.05      116  |   +0.09 1593 |   +0.96  652 |  +11.41  624 |  Providence
 969  Xabi Lopez                =  +1.05       97  |   +1.42  453 |   -0.36 2031 |   +4.76 1142 |  Abilene Christian
 970  Dasonte Bowen             =  +1.05      354  |   +1.33  510 |   -0.27 1929 |   +4.84 1132 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Sheek Pearson             =  +1.05      127  |   +0.76  911 |   +0.29 1315 |  +16.73  313 |  Saint Louis
 972  Mike James                =  +1.05      361  |   -0.38 2049 |   +1.43  347 |   +8.68  827 |  South Fla.
 973  Ruben Dominguez           =  +1.05      215  |   -0.37 2030 |   +1.42  359 |  +14.36  431 |  Xavier
 974  Erik Makke                =  +1.05      245  |   +1.61  368 |   -0.56 2250 |   +3.75 1245 |  SFA
 975  Jahmere Tripp             =  +1.05      220  |   +1.16  607 |   -0.11 1764 |  +13.31  493 |  Rhode Island
 976  Grant Neal                =  +1.05      169  |   +0.52 1135 |   +0.52 1048 |   -2.75 1824 |  Bellarmine
 977  Preston Squire            =  +1.05      254  |   -0.14 1815 |   +1.19  477 |   +4.51 1165 |  Bowling Green
 978  Elijah Jones              =  +1.05      216  |   +0.04 1645 |   +1.01  612 |  +13.89  456 |  George Mason
 979  CJ Luster                 =  +1.04      272  |   +1.88  259 |   -0.84 2504 |   +7.68  906 |  UNCW
 980  Nedas Raupelis            =  +1.04      183  |   +0.73  944 |   +0.31 1282 |  +10.88  666 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Amael L'Etang             =  +1.04      294  |   +0.45 1220 |   +0.59  974 |   +6.23 1006 |  Dayton
 982  Kory Mincy                =  +1.04      318  |   +0.02 1664 |   +1.02  607 |   +9.96  739 |  South Carolina
 983  Quan Lax                  =  +1.04      162  |   +1.26  550 |   -0.23 1875 |   -3.58 1910 |  North Ala.
 984  Taj Au-Duke               =  +1.04      360  |   +0.10 1585 |   +0.94  676 |   +9.32  772 |  St. Bonaventure
 985  Brice Dessert             =  +1.03      206  |   +0.72  948 |   +0.31 1280 |  +14.55  424 |  LSU
 986  Jordy Barnes              =  +1.03      310  |   +0.15 1526 |   +0.88  722 |   +1.00 1472 |  Utah Valley
 987  Zoom Diallo               =  +1.03      282  |   +0.25 1417 |   +0.78  803 |   +6.24 1005 |  Kentucky
 988  Amarion Dickerson         =  +1.03      229  |   +1.22  579 |   -0.19 1840 |   +7.83  899 |  Grand Canyon
 989  Jaylen Smith              =  +1.03      351  |   +1.12  628 |   -0.09 1743 |   +3.04 1294 |  Kansas City
 990  Max Pikaar                =  +1.03      302  |   +1.45  430 |   -0.43 2104 |   +6.14 1014 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Damon Howard Jr           =  +1.03       90  |   -0.42 2097 |   +1.45  335 |  +11.95  585 |  Tennessee St.
 992  Michael Marcus Jr.        =  +1.03      101  |   +0.83  854 |   +0.20 1422 |  +18.24  258 |  George Mason
 993  Bubu Benjamin             =  +1.02      296  |   +0.12 1562 |   +0.91  706 |   +3.52 1261 |  Old Dominion
 994  Jalen Wilson              =  +1.02      159  |   -0.43 2104 |   +1.45  334 |   -3.20 1870 |  UNI
 995  Jaion Pitt                =  +1.02      331  |   +0.41 1268 |   +0.61  956 |   +4.32 1189 |  Pacific
 996  Emmanuel Innocenti        =  +1.02      179  |   +0.72  955 |   +0.30 1297 |   +8.85  816 |  Arizona St.
 997  Tylen Riley               =  +1.01      196  |   +0.48 1182 |   +0.54 1034 |  +11.82  594 |  Cincinnati
 998  Caden Pierce              =  +1.01      255  |   +0.54 1122 |   +0.48 1099 |   +5.36 1088 |  Purdue
 999  Siebe Ledegen             =  +1.01      256  |   +1.19  592 |   -0.18 1838 |   +5.81 1039 |  Ohio
1000  Yonatan Levy              =  +1.01      215  |   +0.46 1208 |   +0.55 1020 |   +6.14 1015 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Dontrez Williams          =  +1.01      234  |   +0.25 1415 |   +0.76  829 |   +2.87 1311 |  UNLV
1002  Dylan Darling             =  +1.01      323  |   -0.83 2483 |   +1.84  170 |  +10.02  736 |  Grand Canyon
1003  Tamiel Green              =  +1.01      174  |   +0.57 1088 |   +0.44 1135 |   -3.61 1916 |  Northern Ariz.
1004  Montana Wheeler           =  +1.01      155  |   +1.08  649 |   -0.08 1728 |   +3.91 1230 |  Kansas St.
1005  Ace Buckner               =  +1.01      382  |   +1.50  406 |   -0.50 2179 |   +2.26 1362 |  Clemson
1006  Nigel James Jr.           =  +1.00      304  |   -1.04 2656 |   +2.04  124 |  +15.41  379 |  Marquette
1007  Kruz McClure              =  +1.00      221  |   -1.09 2695 |   +2.09  109 |  +13.93  454 |  DePaul
1008  LeJuan Watts              =  +1.00      322  |   +1.25  563 |   -0.25 1897 |   +4.22 1197 |  Washington
1009  Andrew Osasuyi            =  +0.99      110  |   +0.23 1448 |   +0.77  812 |  +12.53  545 |  Georgia
1010  Tyler Doyle               =  +0.99      364  |   +0.99  719 |   +0.01 1635 |   -4.73 2020 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Fynn Lastring             =  +0.99      181  |   +0.33 1330 |   +0.65  919 |   +7.25  938 |  New Mexico
1012  Isaiah Johnson-Arigu      =  +0.99      261  |   +1.83  273 |   -0.85 2515 |   -4.13 1969 |  UNI
1013  Tyus Parrish-Tillman      =  +0.99      211  |   -0.08 1772 |   +1.07  570 |   -0.76 1629 |  UC Riverside
1014  Malchiah Marable          =  +0.99      138  |   +0.09 1595 |   +0.89  716 |   -0.55 1615 |  Central Ark.
1015  Jaquan Womack             =  +0.98      296  |   +0.64 1039 |   +0.35 1241 |   +7.06  955 |  Towson
1016  D.J. Wagner               =  +0.98      306  |   +0.68 1001 |   +0.31 1290 |   +7.42  927 |  Maryland
1017  Solomon Ominu             =  +0.98      147  |   +0.22 1450 |   +0.76  825 |   -4.91 2038 |  LSU New Orleans
1018  Dai Dai Ames              =  +0.98      245  |   +0.30 1372 |   +0.69  894 |   +7.35  932 |  Tennessee
1019  Jabez Jenkins             =  +0.98      247  |   -0.60 2277 |   +1.58  266 |   +4.05 1216 |  Belmont
1020  Benny Gealer              =  +0.98      276  |   +1.01  705 |   -0.03 1675 |   +7.53  919 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Anthony Thompson          =  +0.98      223  |   +0.43 1234 |   +0.54 1031 |  +10.09  730 |  Ohio St.
1022  Jaylen Benard             =  +0.97      362  |   +1.11  637 |   -0.14 1796 |   -0.21 1590 |  Longwood
1023  Uzziah Buntyn             =  +0.97      192  |   +1.03  687 |   -0.06 1702 |   +5.06 1112 |  NIU
1024  Diing Maiwen              =  +0.97       95  |   +0.33 1337 |   +0.64  928 |   +2.36 1352 |  FDU
1025  Tama Isaac                =  +0.97      242  |   +0.25 1420 |   +0.72  866 |   +4.43 1174 |  UC Irvine
1026  Sam Orme                  =  +0.97      231  |   +0.28 1388 |   +0.69  890 |  +13.90  455 |  Nebraska
1027  Matthieu Biembongo        =  +0.97      115  |   -0.90 2538 |   +1.86  164 |   -0.95 1645 |  Western Ill.
1028  Kameron Taylor            =  +0.97      356  |   +1.75  313 |   -0.78 2464 |  +12.39  554 |  Florida St.
1029  Gregory Dunson Jr         =  +0.96      144  |   +0.83  857 |   +0.13 1484 |   +5.62 1056 |  Colorado St.
1030  Abou Magassa              =  +0.96      150  |   +1.14  617 |   -0.17 1828 |   -1.11 1659 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Alex Couto                =  +0.96      122  |   +0.35 1309 |   +0.61  961 |   +2.00 1384 |  Oral Roberts
1032  BJ Ranson                 =  +0.96      306  |   -0.06 1751 |   +1.02  602 |   +8.24  858 |  Saint Joseph's
1033  Halvine Dzellat           =  +0.96      279  |   +0.02 1663 |   +0.93  679 |  +11.59  612 |  Seattle U
1034  Dominick Nelson           =  +0.95      318  |   -0.06 1747 |   +1.02  608 |   +0.49 1522 |  Utah Valley
1035  Hayden Jones              =  +0.95      136  |   +0.27 1399 |   +0.69  896 |   +2.67 1331 |  Wisconsin
1036  Aidan Cammann             =  +0.95      169  |   +0.60 1061 |   +0.35 1236 |  +11.06  650 |  Stanford
1037  Chris Riddle              =  +0.95       92  |   +0.91  787 |   +0.04 1600 |   +1.18 1459 |  Toledo
1038  Jalen Vazquez             =  +0.95      228  |   +0.90  795 |   +0.05 1581 |   +3.90 1233 |  Lehigh
1039  Marqui Worthy             =  +0.95      264  |   +1.47  420 |   -0.52 2212 |   +7.86  893 |  San Diego
1040  Khoi Thurmon              =  +0.95      169  |   -0.28 1954 |   +1.22  453 |   +4.99 1119 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Zach Clemence             =  +0.95      225  |   +0.70  968 |   +0.25 1360 |  +11.43  623 |  Texas A&M
1042  Al Amadou                 =  +0.95      101  |   +1.49  412 |   -0.54 2228 |   -7.32 2259 |  Milwaukee
1043  Oliver Junker             =  +0.95      109  |   +0.50 1167 |   +0.44 1131 |   -0.46 1605 |  North Dakota St.
1044  Roddy Gayle Jr.           =  +0.94      286  |   +0.15 1525 |   +0.79  793 |   +3.90 1235 |  Michigan
1045  Cade Norris               =  +0.94      283  |   +1.33  508 |   -0.39 2059 |   -0.18 1589 |  Samford
1046  Marley Zeller             =  +0.94      133  |   +0.33 1336 |   +0.61  954 |   +3.94 1226 |  Cal St. Fullerton
1047  Isaiah Williams           =  +0.94      144  |   +0.39 1276 |   +0.55 1021 |  +10.41  700 |  Wright St.
1048  Logan Duncomb             =  +0.94      312  |   +1.97  236 |   -1.03 2679 |  +11.35  630 |  Notre Dame
1049  Roddie Anderson III       =  +0.94      305  |   +0.02 1668 |   +0.92  696 |  +10.12  723 |  Seton Hall
1050  KJ LaMonte                =  +0.93      270  |   +0.57 1087 |   +0.36 1218 |   -4.08 1961 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  EJ Vernon                 =  +0.93      175  |   -0.63 2305 |   +1.56  273 |   +6.39  989 |  Boston U.
1052  Peyton McCollum           =  +0.93      150  |   +1.75  312 |   -0.82 2487 |  +14.86  410 |  Iowa
1053  Massamba Diop             =  +0.93      238  |   +1.31  518 |   -0.38 2054 |   +8.70  824 |  Gonzaga
1054  Yoav Vitlem               =  +0.93      344  |   -0.91 2545 |   +1.84  172 |   +4.87 1129 |  San Francisco
1055  Rashaud Marshall          =  +0.93      220  |   -0.06 1748 |   +0.99  630 |   -2.37 1787 |  Austin Peay
1056  Isaiah Lewis              =  +0.93      148  |   -0.06 1752 |   +0.99  627 |   -0.81 1633 |  A&M-Corpus Christi
1057  Khaman Maker              =  +0.92      165  |   -0.01 1699 |   +0.93  682 |   +8.98  803 |  Marshall
1058  Kayvaun Mulready          =  +0.92      398  |   +1.77  308 |   -0.84 2507 |  +10.52  691 |  Georgetown
1059  Isaac Hawkins             =  +0.92      181  |   +1.02  697 |   -0.10 1749 |   +1.25 1453 |  Utah Valley
1060  Kayde Dotson              =  +0.92      149  |   +0.18 1494 |   +0.74  849 |   -1.13 1661 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Joshua Dalton             =  +0.92      311  |   +0.80  881 |   +0.12 1500 |   -2.54 1803 |  Elon
1062  Dallas Washington         =  +0.92      143  |   +0.17 1505 |   +0.75  840 |   -0.23 1591 |  UC Riverside
1063  Alonzo Dodd               =  +0.92      266  |   +0.96  744 |   -0.04 1681 |   -5.14 2053 |  East Texas A&M
1064  Will Shaver               =  +0.92      218  |   +0.15 1534 |   +0.77  810 |   +0.52 1516 |  Samford
1065  Samson Aletan             =  +0.92       91  |   -0.53 2206 |   +1.45  340 |  +12.91  517 |  Providence
1066  Dylan James               =  +0.91      268  |   -0.45 2129 |   +1.37  387 |  +17.93  272 |  George Washington
1067  Luke Jack                 =  +0.91      154  |   -0.38 2044 |   +1.29  428 |   -3.28 1877 |  Lipscomb
1068  Rene D'Amelio             =  +0.91      181  |   -0.12 1791 |   +1.03  597 |   +0.29 1552 |  California Baptist
1069  Jaylen Thompson           =  +0.91      204  |   -0.53 2200 |   +1.44  344 |   +4.51 1167 |  Pacific
1070  Scottie Hubbard           =  +0.91      107  |   +0.60 1067 |   +0.31 1285 |   +6.89  964 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Kristian Gonzalez         =  +0.91      242  |   +0.60 1062 |   +0.31 1292 |   +0.23 1559 |  Idaho
1072  Mister Dean               =  +0.91      104  |   +0.92  781 |   -0.01 1660 |   +3.79 1242 |  UCF
1073  JaQualon "JQ" Roberts     =  +0.91      148  |   +0.35 1315 |   +0.56 1009 |  +13.20  500 |  Davidson
1074  Jacob Dar                 =  +0.91      288  |   +0.38 1286 |   +0.52 1049 |   +3.35 1273 |  Rice
1075  John Carter               =  +0.90      210  |   -0.63 2301 |   +1.53  292 |  +11.81  595 |  Davidson
1076  Braylon Wenger            =  +0.90      339  |   -0.16 1843 |   +1.06  575 |   +4.36 1183 |  Louisiana Tech
1077  Jaiden Glover-Toscano     =  +0.90      307  |   +0.00 1685 |   +0.90  711 |   +9.11  791 |  Saint Joseph's
1078  LA Pratt                  =  +0.90      385  |   +0.90  804 |   +0.00 1644 |   +0.03 1570 |  Northwestern
1079  Jackson Holt              =  +0.90      171  |   +0.27 1393 |   +0.62  940 |   -2.21 1765 |  Eastern Ky.
1080  Onyx Nnani                =  +0.90      293  |   -0.31 1992 |   +1.21  460 |   -4.25 1982 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Devin Royal               =  +0.89      341  |   +0.28 1383 |   +0.61  955 |   +7.84  897 |  Villanova
1082  Jackson Rasmussen         =  +0.89       95  |   +0.40 1274 |   +0.50 1072 |  +19.97  196 |  Oregon St.
1083  Will Felton               =  +0.89      246  |   +0.03 1656 |   +0.86  735 |   +2.92 1301 |  N.C. A&T
1084  Gabe Weis                 =  +0.89      129  |   +0.70  979 |   +0.20 1419 |   +4.45 1172 |  Western Ky.
1085  Adriel Nyorha             =  +0.89      366  |   +0.83  860 |   +0.06 1568 |   +4.35 1187 |  Pacific
1086  Kerem Konan               =  +0.88      322  |   +0.75  924 |   +0.13 1486 |   +8.10  873 |  Duquesne
1087  Madden Collins            =  +0.88      356  |   +1.74  316 |   -0.86 2528 |   +0.30 1551 |  American
1088  Kaden House               =  +0.88      244  |   +0.70  973 |   +0.18 1436 |   +5.27 1097 |  Maryland
1089  Jaden Daughtry            =  +0.88      228  |   +0.71  960 |   +0.17 1447 |   +5.58 1066 |  Stony Brook
1090  Isaiah Henry              =  +0.88      345  |   +0.73  942 |   +0.15 1469 |   -2.92 1836 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Orlando Lovejoy           =  +0.88      299  |   +0.18 1490 |   +0.69  888 |   -1.41 1695 |  Green Bay
1092  Fabian Flores             =  +0.88      169  |   -0.19 1880 |   +1.07  571 |  +13.46  485 |  DePaul
1093  Julien Gomez              =  +0.87      184  |   +0.45 1224 |   +0.43 1150 |   +7.04  956 |  Western Mich.
1094  Chansey Willis Jr.        =  +0.87      286  |   +0.71  958 |   +0.16 1457 |   +1.54 1431 |  Kent St.
1095  Trevon Payton             =  +0.87      254  |   -0.75 2414 |   +1.63  244 |   -0.88 1637 |  Bradley
1096  Jaylin Stewart            =  +0.87      113  |   +1.37  478 |   -0.50 2185 |   +6.27 1000 |  SMU
1097  Cam Manyawu               =  +0.87       91  |   -0.16 1841 |   +1.03  600 |  +18.06  267 |  Iowa
1098  Antione West              =  +0.86      295  |   +0.49 1176 |   +0.38 1206 |   +5.51 1074 |  Purdue
1099  Griffen Goodbary          =  +0.86       94  |   +0.22 1458 |   +0.64  925 |   +7.29  935 |  Drake
1100  Jason Clarke Jr.          =  +0.86      176  |   +0.42 1256 |   +0.44 1137 |   +1.41 1437 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Chendall Weaver           =  +0.86      192  |   +0.43 1242 |   +0.43 1147 |  +14.43  430 |  Houston
1102  HARRY.BEAUCHAMP           =  +0.86       99  |   +0.10 1582 |   +0.76  826 |   -1.52 1703 |  Central Ark.
1103  Julius Thedford           =  +0.86      192  |   +0.76  912 |   +0.10 1531 |   +4.26 1193 |  Memphis
1104  Donovan Williams Jr.      =  +0.85      125  |   +1.44  437 |   -0.59 2284 |  +15.54  368 |  Georgia
1105  Darius Bivins             =  +0.85      312  |   +0.93  775 |   -0.08 1733 |   +6.95  960 |  Saint Mary's (CA)
1106  RJ Jones                  =  +0.85      151  |   +0.54 1119 |   +0.31 1288 |   +2.40 1348 |  Washington St.
1107  Milhan Charles            =  +0.85      131  |   +0.51 1159 |   +0.34 1250 |   +6.31  994 |  Fla. Atlantic
1108  Cheikh Biteye             =  +0.84       93  |   -0.23 1914 |   +1.08  564 |   -5.21 2061 |  Nicholls
1109  Chaze Harris              =  +0.84      219  |   +1.55  392 |   -0.71 2386 |   +8.24  861 |  Charlotte
1110  Dylan Bordon              =  +0.84      374  |   -0.47 2142 |   +1.31  419 |   +4.60 1159 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Tianhao (Howie) Wu        =  +0.84      125  |   +0.43 1236 |   +0.41 1167 |  -14.56 2806 |  Mississippi Val.
1112  Elijah Mahi               =  +0.84      278  |   +0.93  769 |   -0.10 1747 |   +5.78 1042 |  Santa Clara
1113  Kaleb Glenn               =  +0.84      156  |   -0.36 2027 |   +1.20  468 |  +13.09  507 |  Michigan St.
1114  Owen Bronston, Jr.        =  +0.83      160  |   +0.17 1507 |   +0.67  913 |   -4.30 1988 |  Cleveland St.
1115  Hank Alvey                =  +0.83      258  |   +0.44 1229 |   +0.39 1189 |   +2.17 1366 |  Lehigh
1116  Mouhamed Sylla            =  +0.83      213  |   +0.72  945 |   +0.10 1513 |  +14.24  437 |  West Virginia
1117  Jonathan Moss             =  +0.83      162  |   +0.30 1371 |   +0.53 1039 |   +4.07 1213 |  App State
1118  Axton Perry               =  +0.83      168  |   +1.02  699 |   -0.19 1850 |   -4.86 2027 |  Southeast Mo. St.
1119  Aidan Hadaway             =  +0.82      161  |   -0.69 2356 |   +1.51  304 |   -1.24 1673 |  Green Bay
1120  Shawn Simmons II          =  +0.82      110  |   +0.21 1466 |   +0.62  948 |  +12.09  574 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Cole Certa                =  +0.82      372  |   -0.21 1897 |   +1.03  595 |   +2.12 1373 |  Clemson
1122  Hudson Mayes              =  +0.82      245  |   +1.27  541 |   -0.46 2136 |   +8.46  844 |  New Mexico
1123  Kamari Jones              =  +0.81      111  |   +0.26 1410 |   +0.56 1012 |   -3.70 1922 |  LIU
1124  Rory Hawke                =  +0.81       94  |   +1.28  540 |   -0.46 2142 |  +13.55  480 |  Saint Mary's (CA)
1125  Cooper Haynes             =  +0.81      103  |   +0.10 1584 |   +0.71  877 |   +6.94  961 |  Belmont
1126  Brock McClure             =  +0.81       95  |   +1.19  591 |   -0.39 2057 |   +9.85  749 |  Southern Ill.
1127  Nate Pickens              =  +0.80      187  |   +0.47 1192 |   +0.33 1254 |  +13.99  448 |  BYU
1128  Eternity Eguagie          =  +0.80      221  |   +1.25  559 |   -0.45 2131 |   +6.05 1020 |  Rice
1129  Antoine Lorick III        =  +0.80      247  |   +0.41 1261 |   +0.38 1196 |   -1.37 1690 |  Buffalo
1130  Zander Carter             =  +0.80      280  |   +1.08  653 |   -0.28 1935 |   +4.70 1148 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Drae Vasser               =  +0.80      121  |   +0.38 1288 |   +0.42 1153 |   +2.64 1334 |  Eastern Ky.
1132  Chad Cook                 =  +0.80      132  |   -0.95 2589 |   +1.74  193 |   +6.38  991 |  Richmond
1133  Omarr Smith               =  +0.79       95  |   +0.08 1609 |   +0.72  872 |   +0.83 1488 |  New Mexico St.
1134  Jeremy Foumena            =  +0.79      129  |   +0.73  943 |   +0.06 1566 |   +4.18 1200 |  UNLV
1135  Malick Kordel             =  +0.79      174  |   -0.13 1808 |   +0.92  691 |  +11.03  654 |  Minnesota
1136  Jasen Green               =  +0.79      196  |   +0.79  893 |   +0.00 1638 |   +5.41 1083 |  Creighton
1137  Pace Prosser              =  +0.79      495  |   +1.71  328 |   -0.92 2590 |   +5.61 1059 |  Siena
1138  Walter Campbell           =  +0.78      114  |   -0.13 1805 |   +0.91  701 |   -2.46 1796 |  LSU New Orleans
1139  Devin Williams            =  +0.78      220  |   +0.80  883 |   -0.03 1669 |   +9.26  778 |  Seton Hall
1140  Mekai Johnson             =  +0.78      116  |   -0.41 2070 |   +1.18  481 |   +8.93  808 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Gerard O'Keefe            =  +0.78      340  |   +0.97  740 |   -0.19 1849 |   +6.28  995 |  Columbia
1142  Jeremiah Cherry           =  +0.77      248  |   +0.93  778 |   -0.15 1809 |   +9.84  750 |  San Diego St.
1143  Cale Barclay              =  +0.77      210  |   +0.46 1210 |   +0.31 1283 |   -7.97 2315 |  Southern Utah
1144  Akai Fleming              =  +0.77       96  |   +0.53 1131 |   +0.24 1362 |  +15.28  385 |  Cincinnati
1145  Aaron Goldstein           =  +0.77      125  |   +1.17  602 |   -0.40 2072 |   +2.46 1345 |  South Alabama
1146  Kris Keinys               =  +0.77      142  |   +0.62 1056 |   +0.15 1466 |   +8.89  811 |  Houston Christian
1147  KC Ugwuakazi              =  +0.77      222  |   -0.60 2279 |   +1.37  386 |   -5.77 2122 |  Robert Morris
1148  Kaden Magwood             =  +0.77      141  |   +0.18 1489 |   +0.58  986 |  +12.44  552 |  Murray St.
1149  Rytis Petraitis           =  +0.77      118  |   +0.62 1054 |   +0.15 1468 |  +10.81  673 |  New Mexico
1150  Sir Issac Herron          =  +0.76      108  |   +0.24 1428 |   +0.53 1044 |   +2.72 1324 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Jayden Harris             =  +0.76      283  |   +0.42 1249 |   +0.34 1243 |   +0.25 1557 |  UMass Lowell
1152  Jamari Phillips           =  +0.76      250  |   +0.02 1665 |   +0.74  847 |   +0.86 1485 |  Washington St.
1153  LJ Smith                  =  +0.76      194  |   +1.45  434 |   -0.68 2369 |   +9.92  741 |  Ohio St.
1154  Dhani Miller              =  +0.76      251  |   -0.23 1909 |   +0.99  633 |   +1.76 1409 |  Kent St.
1155  Jon Mekonnen              =  +0.76      256  |   +1.59  377 |   -0.83 2498 |   +5.94 1031 |  South Dakota St.
1156  Luke Winkel               =  +0.76      279  |   +0.66 1017 |   +0.10 1524 |   +0.43 1535 |  North Dakota
1157  Michael Belle             =  +0.76      177  |   +0.33 1338 |   +0.43 1149 |   +9.88  746 |  VCU
1158  Gavin Gores               =  +0.75      212  |   -0.18 1864 |   +0.93  681 |  +11.09  648 |  Wyoming
1159  Tai Turnage               =  +0.75      223  |   +0.84  845 |   -0.09 1745 |   -0.80 1632 |  Quinnipiac
1160  Luka Savanovic            =  +0.75      114  |   +0.75  919 |   -0.00 1646 |   +1.90 1399 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Dallis Dillard            =  +0.75      198  |   +0.48 1184 |   +0.27 1333 |   +1.64 1423 |  Temple
1162  Adam Harakow              =  +0.75      237  |   +0.05 1627 |   +0.70  884 |   +6.44  987 |  Western Mich.
1163  Milan Momcilovic          =  +0.75      355  |   +0.71  962 |   +0.03 1606 |   +4.38 1179 |  Kentucky
1164  Jaylen Harrell            =  +0.74      313  |   +1.63  360 |   -0.89 2550 |   -1.36 1689 |  Washington St.
1165  Sayon Keita               =  +0.74      228  |   +0.35 1311 |   +0.39 1188 |   +5.00 1117 |  North Carolina
1166  Dorian Finister           =  +0.74      221  |   -0.34 2013 |   +1.08  558 |   +7.41  928 |  Charlotte
1167  Elijah Duval              =  +0.74      202  |   +0.89  813 |   -0.15 1804 |   +3.21 1278 |  UAB
1168  Jorke Aav                 =  +0.74      186  |   +0.02 1670 |   +0.72  865 |   +0.47 1527 |  Longwood
1169  Luke Gray                 =  +0.73      251  |   +0.20 1478 |   +0.53 1036 |   -3.09 1861 |  Oral Roberts
1170  Billy Smith               =  +0.73      306  |   +1.40  465 |   -0.67 2350 |   +0.84 1487 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Jasai Miles               =  +0.73      343  |   +0.35 1314 |   +0.38 1203 |   +1.95 1391 |  LMU (CA)
1172  Josh Bowman               =  +0.73      121  |   +1.11  636 |   -0.38 2052 |   +8.06  876 |  Chattanooga
1173  Elijah Saunders           =  +0.73      148  |   +0.99  717 |   -0.26 1910 |   +7.55  916 |  Providence
1174  Christopher Kirkpatrick   =  +0.73      289  |   +0.94  764 |   -0.21 1862 |   +1.94 1395 |  Princeton
1175  Elton James               =  +0.73      150  |   +0.46 1213 |   +0.27 1334 |   +1.56 1428 |  Ga. Southern
1176  Luke Rasmussen            =  +0.72      250  |   +0.12 1561 |   +0.60  964 |   +5.13 1105 |  Marshall
1177  Vincent Neugebauer        =  +0.72      239  |   -0.39 2051 |   +1.11  540 |   +2.51 1341 |  Belmont
1178  Guillaume Grotzinger      =  +0.72      269  |   -0.21 1900 |   +0.93  683 |   +5.06 1111 |  Loyola Chicago
1179  Cade Bennett              =  +0.72      194  |   +1.13  622 |   -0.41 2081 |   -5.79 2125 |  Northern Ariz.
1180  Josh Goodwin              =  +0.72      102  |   +0.04 1641 |   +0.68  902 |   +3.57 1257 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Hunter Harding            =  +0.71      160  |   +0.93  771 |   -0.22 1871 |   -2.07 1754 |  Elon
1182  Jevon Porter              =  +0.71      339  |   +1.02  700 |   -0.30 1959 |   +2.14 1369 |  LMU (CA)
1183  Jibbe Sicking             =  +0.71      262  |   -0.88 2521 |   +1.59  260 |   +3.36 1271 |  Kansas City
1184  Chidi Chiakwelu           =  +0.71      227  |   +0.28 1390 |   +0.43 1143 |   -3.09 1860 |  Presbyterian
1185  Jeremy Clayville          =  +0.71      118  |   -0.45 2126 |   +1.16  500 |   -3.00 1850 |  Le Moyne
1186  Tunde Vahlberg Fasasi     =  +0.71      293  |   +0.49 1174 |   +0.22 1398 |   +8.66  830 |  New Mexico
1187  Ethan Elliott             =  +0.71      193  |   -0.01 1704 |   +0.72  864 |   +2.51 1339 |  Northern Ky.
1188  Keelan Steele             =  +0.71      117  |   +0.30 1367 |   +0.41 1162 |   +0.77 1497 |  Mercer
1189  Brett Freeman             =  +0.70      140  |   -0.48 2157 |   +1.19  474 |   -1.66 1715 |  Tarleton St.
1190  Julen Iturbe              =  +0.70      309  |   +0.46 1207 |   +0.24 1365 |   +1.06 1470 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Katrelle Harmon           =  +0.70      252  |   +0.77  908 |   -0.07 1721 |   +7.12  947 |  Creighton
1192  Ryan Blount               =  +0.70      217  |   +0.40 1272 |   +0.30 1294 |   +2.31 1355 |  Tulane
1193  Buddy Hammer Jr.          =  +0.70      151  |   +0.02 1673 |   +0.68  899 |   +8.98  802 |  Akron
1194  Mason Lee                 =  +0.70      245  |   +0.76  917 |   -0.06 1707 |   +1.31 1446 |  North Florida
1195  Jay Rodgers               =  +0.70      100  |   +0.15 1533 |   +0.55 1018 |   +9.33  770 |  Penn St.
1196  Kiyan Anthony             =  +0.69      234  |   -0.26 1936 |   +0.95  666 |  +13.14  504 |  Syracuse
1197  Riley Jacobs              =  +0.69      330  |   -0.05 1735 |   +0.74  846 |   -5.81 2129 |  UMBC
1198  Maruan Cicic              =  +0.69      145  |   +1.23  571 |   -0.54 2226 |   -0.99 1649 |  Green Bay
1199  Reid Ducharme             =  +0.69      363  |   +1.52  400 |   -0.83 2491 |   +5.85 1036 |  Siena
1200  Nick Petronio             =  +0.69      306  |   +0.69  982 |   -0.00 1645 |   +3.66 1249 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Joshua Obiora             =  +0.69      339  |   +1.18  596 |   -0.49 2174 |   -1.35 1685 |  Delaware St.
1202  Lee Dort                  =  +0.69      100  |   +0.80  882 |   -0.12 1772 |   +7.60  912 |  California
1203  Shane Blakeney            =  +0.69      129  |   +0.65 1030 |   +0.04 1594 |  +11.04  651 |  South Carolina
1204  Will James, Jr.           =  +0.68      289  |   -0.29 1965 |   +0.97  641 |   +0.27 1555 |  Toledo
1205  Jordan Clayton            =  +0.68      337  |   +0.42 1258 |   +0.27 1339 |   +0.12 1564 |  Massachusetts
1206  Clyde Walters             =  +0.68       92  |   -0.12 1795 |   +0.80  782 |  +12.21  567 |  Providence
1207  Langston Redfield         =  +0.68      124  |   +0.52 1147 |   +0.16 1451 |   +4.76 1145 |  UC Irvine
1208  Desmond Kent Jr.          =  +0.68      169  |   +0.67 1013 |   +0.01 1624 |   -4.10 1963 |  A&M-Corpus Christi
1209  Korbin Dixon              =  +0.68      108  |   -0.46 2132 |   +1.14  515 |   +0.74 1500 |  Elon
1210  Jackson Williams          =  +0.68      128  |   -0.07 1758 |   +0.75  835 |  +12.50  547 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Sean Logan                =  +0.68      295  |   -0.80 2453 |   +1.48  318 |   +7.59  913 |  Saint Joseph's
1212  Caden Symons              =  +0.68      289  |   +0.81  872 |   -0.14 1795 |   +1.56 1429 |  Evansville
1213  Trevian Carson            =  +0.68      119  |   +0.46 1216 |   +0.22 1397 |  +13.95  450 |  Cincinnati
1214  Brandon Fussell           =  +0.68      137  |   +0.64 1035 |   +0.03 1605 |   +1.72 1415 |  Samford
1215  Kyle Evans                =  +0.68      144  |   -0.29 1972 |   +0.97  645 |  +13.23  496 |  NC State
1216  Kole Williams             =  +0.68      191  |   +0.38 1289 |   +0.30 1304 |   -3.74 1930 |  Le Moyne
1217  Damarien Yates            =  +0.67      132  |   -0.34 2009 |   +1.01  613 |   -4.16 1971 |  North Ala.
1218  Uriyah Rojas              =  +0.67      276  |   +1.57  384 |   -0.90 2571 |   +9.79  752 |  Wyoming
1219  Precious Idiaru           =  +0.67      255  |   +1.41  457 |   -0.74 2409 |   -0.25 1592 |  IU Indy
1220  Cobi Campbell             =  +0.67      111  |   +1.50  410 |   -0.83 2493 |   +8.05  877 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Ben Bradford              =  +0.67      298  |   -0.07 1760 |   +0.74  843 |   +1.98 1386 |  Col. of Charleston
1222  Xander Pintelon           =  +0.67      189  |   -0.15 1831 |   +0.82  768 |  +11.69  606 |  Wake Forest
1223  Evan Stinson              =  +0.67      182  |   -0.76 2418 |   +1.42  355 |   +5.50 1078 |  Stanford
1224  Demar Burton              =  +0.67      170  |   +0.53 1128 |   +0.13 1482 |   -9.99 2489 |  Eastern Ill.
1225  Foday Sheriff             =  +0.66      195  |   +1.44  438 |   -0.78 2456 |   -6.81 2205 |  Chicago St.
1226  Oscar Goodman             =  +0.66      110  |   +0.36 1306 |   +0.31 1289 |   +9.89  745 |  Michigan
1227  K.J. Windham              =  +0.66      292  |   +0.47 1187 |   +0.18 1432 |   +6.00 1026 |  James Madison
1228  Marin Petkov              =  +0.66      117  |   -0.22 1908 |   +0.88  724 |   +4.77 1140 |  Ohio
1229  B.B. Knight               =  +0.65       91  |   +0.14 1544 |   +0.52 1053 |   +1.64 1422 |  UTRGV
1230  Ryan Burbach              =  +0.65      152  |   -0.18 1858 |   +0.83  765 |   +4.60 1156 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  TJ Power                  =  +0.65      368  |   +0.59 1073 |   +0.06 1562 |   +1.88 1402 |  Penn
1232  Brayden Young             =  +0.65      221  |   -0.83 2480 |   +1.48  319 |   +0.20 1560 |  Northeastern
1233  Tyler King                =  +0.65      132  |   -0.69 2352 |   +1.34  408 |   +4.59 1161 |  SIUE
1234  David Terrell Jr.         =  +0.65      260  |   +0.17 1503 |   +0.48 1098 |  +10.21  715 |  SMU
1235  Bryce Heard               =  +0.64      234  |   -0.07 1756 |   +0.71  876 |   +8.71  823 |  Wichita St.
1236  Tijan Saine Jr.           =  +0.64      339  |   +1.00  710 |   -0.36 2024 |   +1.00 1473 |  FIU
1237  Chandler Watts            =  +0.64      152  |   +0.36 1304 |   +0.28 1327 |   -3.16 1865 |  Southern Miss.
1238  Jahki Gupton              =  +0.64      172  |   +3.19   34 |   -2.55 3204 |   -7.80 2305 |  Norfolk St.
1239  RJ Nance                  =  +0.64      249  |   -0.33 2003 |   +0.96  650 |   -2.27 1774 |  Portland
1240  Ty Pence                  =  +0.63      218  |   +0.01 1676 |   +0.62  942 |   +7.55  917 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Owen Larson               =  +0.63      348  |   +0.36 1305 |   +0.27 1332 |   +2.69 1330 |  Drake
1242  Emmanuel Stephen          =  +0.63      100  |   +0.85  837 |   -0.22 1874 |   +2.92 1304 |  CSUN
1243  Ali Assran                =  +0.63      152  |   -0.32 1999 |   +0.95  658 |   -4.89 2030 |  Cal Poly
1244  Nehemiah Pollard          =  +0.63       94  |   +0.62 1051 |   +0.01 1631 |   +3.27 1276 |  Portland St.
1245  Avery Thomas II           =  +0.63      227  |   -0.30 1977 |   +0.92  688 |   +5.65 1054 |  Kennesaw St.
1246  Bradyn Hubbard            =  +0.62      224  |   +1.59  379 |   -0.96 2624 |   -1.25 1674 |  Little Rock
1247  Maki Johnson              =  +0.62      260  |   +2.12  195 |   -1.50 2969 |   +4.49 1169 |  ETSU
1248  Ben Shtolzberg            =  +0.62      163  |   +0.67 1012 |   -0.05 1686 |  +15.39  381 |  Murray St.
1249  Kris Parker               =  +0.62      158  |   -1.28 2811 |   +1.91  148 |   +8.57  833 |  Kennesaw St.
1250  Christian Jones           =  +0.62      234  |   +0.69  984 |   -0.08 1727 |  +14.18  441 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Damien Mayo Jr.           =  +0.62      291  |   +0.95  749 |   -0.33 1993 |   +5.73 1046 |  Southern Ill.
1252  Gediminas Alisas          =  +0.62      207  |   +1.48  419 |   -0.86 2529 |   +3.12 1285 |  SFA
1253  Josiah Cunningham         =  +0.61      246  |   +0.98  729 |   -0.37 2037 |   +7.99  880 |  Columbia
1254  Mike Broxton jr           =  +0.61      129  |   +1.39  468 |   -0.78 2459 |   -0.91 1641 |  UTSA
1255  Dillon Watt               =  +0.61      279  |   +0.57 1083 |   +0.04 1592 |   -0.75 1628 |  Army West Point
1256  Lazar Milosevic           =  +0.61      219  |   +1.83  280 |   -1.22 2801 |   -0.78 1630 |  Longwood
1257  Isaac Celiscar            =  +0.61      235  |   -0.15 1825 |   +0.76  827 |  +10.68  682 |  Baylor
1258  Christian Doerr           =  +0.61      215  |   -0.05 1737 |   +0.66  916 |   +8.00  879 |  Towson
1259  Ndewedo Newbury           =  +0.61      223  |   -0.86 2505 |   +1.47  323 |   +5.88 1034 |  San Francisco
1260  Brandon Garrison          =  +0.61      246  |   +1.71  326 |   -1.11 2742 |   +4.07 1214 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Ylan Esso Essis           =  +0.60      274  |   -0.04 1733 |   +0.65  923 |   +6.27  998 |  UC Davis
1262  Antonio Dorn              =  +0.60      108  |   +0.54 1124 |   +0.07 1558 |  +12.84  520 |  Wake Forest
1263  Boogie Fland              =  +0.60      122  |   +0.30 1360 |   +0.30 1298 |   +3.91 1231 |  Florida
1264  Noah Feddersen            =  +0.60      266  |   -0.81 2467 |   +1.42  362 |   +4.67 1152 |  Colorado
1265  Josh Irving               =  +0.60      165  |   -0.15 1820 |   +0.75  837 |  +15.54  367 |  Texas A&M
1266  Kareem Thomas             =  +0.60      110  |   -1.30 2823 |   +1.90  153 |  +15.35  382 |  Seton Hall
1267  Manie Joses               =  +0.60      115  |   -0.73 2392 |   +1.34  407 |   +5.95 1030 |  Hawaii
1268  Alton Hamilton IV         =  +0.60      301  |   -0.00 1693 |   +0.60  965 |   -7.22 2244 |  Eastern Wash.
1269  Eli Sancomb               =  +0.60      286  |   +1.42  451 |   -0.82 2489 |   +4.01 1219 |  Liberty
1270  Alonzo Clawson-Smith      =  +0.59      207  |   +0.79  891 |   -0.20 1857 |   -8.21 2345 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Augustus Gerhart          =  +0.59      218  |   +0.49 1173 |   +0.10 1516 |   +3.20 1281 |  Penn
1272  Aidan McDowell            =  +0.59      312  |   +0.04 1631 |   +0.54 1026 |   -3.47 1897 |  Sam Houston
1273  Deywilk Tavarez           =  +0.58      128  |   +1.12  630 |   -0.54 2223 |   -3.76 1932 |  Hofstra
1274  Matt Bewley               =  +0.57      124  |   -0.66 2332 |   +1.24  450 |   -7.06 2226 |  LIU
1275  Jaylen Fenner             =  +0.57      354  |   -0.12 1793 |   +0.69  889 |   +3.87 1238 |  Louisiana Tech
1276  Armon Almuttar            =  +0.57       97  |   -0.11 1788 |   +0.68  898 |   -2.86 1831 |  Northwestern St.
1277  Jonas Boulefaa            =  +0.57      163  |   +0.78  901 |   -0.21 1861 |  +14.73  414 |  Murray St.
1278  Dwayne Aristode           =  +0.57      172  |   +1.31  519 |   -0.74 2422 |   +5.73 1045 |  Oregon
1279  Jacob Bascom              =  +0.57      147  |   -0.93 2567 |   +1.49  313 |   -2.18 1761 |  Central Mich.
1280  Mason Fuentes             =  +0.56      120  |   -0.04 1734 |   +0.61  960 |  -14.09 2783 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Jeremiah Johnson          =  +0.56      149  |   +0.54 1115 |   +0.02 1618 |  +12.06  578 |  Tulsa
1282  Josiah Sanders            =  +0.56      312  |   +0.85  844 |   -0.28 1939 |   +5.51 1077 |  Colorado
1283  Kai Simpson               =  +0.56      273  |   +0.27 1400 |   +0.29 1309 |   -6.33 2169 |  Northwestern St.
1284  Izan Almansa              =  +0.56      218  |   -0.62 2290 |   +1.18  485 |   +4.96 1123 |  Gonzaga
1285  Bryson Lucas              =  +0.56      305  |   +1.91  251 |   -1.36 2898 |   -1.35 1686 |  FGCU
1286  Adlan Elamin              =  +0.55      123  |   +0.12 1563 |   +0.44 1139 |  +12.08  576 |  Cincinnati
1287  Jazz Gardner              =  +0.55      147  |   -0.50 2174 |   +1.05  582 |   +8.46  842 |  Saint Mary's (CA)
1288  Obinna Ekezie Jr.         =  +0.55      168  |   +0.28 1384 |   +0.27 1335 |   +6.80  967 |  Louisville
1289  Papa Amadou Kante         =  +0.55      190  |   +0.52 1150 |   +0.04 1603 |   -0.54 1614 |  Little Rock
1290  Nolan Winter              =  +0.55      278  |   -0.00 1692 |   +0.55 1016 |   +3.01 1297 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Ashton Simmons            =  +0.55      100  |   +0.70  975 |   -0.15 1805 |   +6.51  983 |  SFA
1292  Isaiah Sutherland         =  +0.55      203  |   +0.47 1197 |   +0.08 1543 |   -2.25 1770 |  Green Bay
1293  Amon Dörries              =  +0.55      266  |   +1.82  284 |   -1.27 2840 |   +4.77 1141 |  Richmond
1294  Darius Adams              =  +0.55      190  |   -0.38 2048 |   +0.93  685 |  +13.05  510 |  NC State
1295  Jamarion Davis-Fleming    =  +0.55      104  |   -0.96 2595 |   +1.50  309 |   +5.76 1043 |  Alabama
1296  Josh Omojafo              =  +0.54      252  |   +1.13  620 |   -0.59 2285 |   +7.25  937 |  South Fla.
1297  Jamie Kaiser, Jr.         =  +0.54      339  |   +0.74  938 |   -0.19 1853 |   +4.47 1170 |  Richmond
1298  Ryan Kalambay             =  +0.54      144  |   -0.99 2613 |   +1.52  295 |   +7.73  904 |  St. Bonaventure
1299  Peyton Marshall           =  +0.54      123  |   +0.47 1189 |   +0.06 1563 |  +10.39  704 |  Charlotte
1300  Isaiah Mbeng              =  +0.54      214  |   +0.18 1495 |   +0.35 1229 |   -2.00 1744 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Mason Ritter              =  +0.53      289  |   +1.02  696 |   -0.48 2166 |   +6.27  999 |  Columbia
1302  Ben Oosterbaan            =  +0.53      196  |   -0.18 1861 |   +0.71  878 |   +8.17  866 |  San Francisco
1303  Isaiah Brown              =  +0.53      152  |   +0.16 1517 |   +0.37 1208 |   +2.89 1308 |  Howard
1304  Gavin Ripp                =  +0.53      311  |   -0.26 1943 |   +0.79  792 |   +4.12 1208 |  Pacific
1305  Johnny Kinziger           =  +0.53      384  |   +1.12  633 |   -0.59 2282 |   +1.65 1421 |  Illinois St.
1306  Bo Ogden                  =  +0.53      134  |   -0.18 1866 |   +0.71  879 |  +18.86  237 |  Texas
1307  Jamier Jones              =  +0.53      228  |   +0.24 1425 |   +0.29 1322 |   +9.50  761 |  Missouri
1308  Yoav Berman               =  +0.53      330  |   +0.51 1162 |   +0.02 1619 |   +7.22  943 |  Duquesne
1309  Cooper Schwieger          =  +0.52      157  |   -0.34 2012 |   +0.86  737 |  +13.83  464 |  Florida St.
1310  Curtis Williams Jr.       =  +0.52      256  |   -0.20 1889 |   +0.72  859 |  +13.47  483 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Dominykas Daubaris        =  +0.52      146  |   +1.21  582 |   -0.69 2375 |   +8.90  809 |  California
1312  Tristen Guillouette       =  +0.52      104  |   +0.81  877 |   -0.29 1946 |   +5.25 1099 |  FGCU
1313  Terry McMorris            =  +0.52      204  |   -0.64 2315 |   +1.16  498 |   +4.69 1150 |  San Diego
1314  Zion Ibekwe               =  +0.51       97  |   +0.57 1084 |   -0.05 1697 |   -1.26 1675 |  Hampton
1315  Spencer Ahrens            =  +0.51      344  |   +1.57  385 |   -1.06 2701 |   +8.75  821 |  Boise St.
1316  Ognjen Stankovic          =  +0.51      286  |   +0.14 1537 |   +0.37 1214 |   -2.96 1841 |  Manhattan
1317  Devon Pryor               =  +0.51      256  |   -0.53 2203 |   +1.04  593 |   -3.12 1864 |  UTRGV
1318  John Bol                  =  +0.51      271  |   +0.01 1674 |   +0.49 1078 |   +4.07 1212 |  UCF
1319  Nyk Lewis                 =  +0.50      301  |   +0.97  739 |   -0.46 2140 |   +9.27  775 |  VCU
1320  Howie Keene               =  +0.50      200  |   +0.34 1320 |   +0.16 1456 |   -2.03 1750 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Preston Fowler            =  +0.50      329  |   +1.60  375 |   -1.10 2734 |   +5.71 1050 |  James Madison
1322  Nes Emeneke               =  +0.50      143  |   -0.28 1962 |   +0.78  802 |   +4.51 1166 |  UC Irvine
1323  Stas Sivka                =  +0.50      173  |   +0.64 1032 |   -0.15 1802 |   -0.05 1580 |  William & Mary
1324  Trey Harris III           =  +0.50      173  |   +0.17 1498 |   +0.32 1269 |   +0.46 1529 |  Tarleton St.
1325  Je'Shawn Stevenson        =  +0.50      369  |   +0.46 1206 |   +0.03 1607 |   +2.13 1371 |  North Texas
1326  Michael Walz              =  +0.49      211  |   +0.13 1548 |   +0.36 1222 |   +6.98  958 |  Charlotte
1327  Arturo Dean               =  +0.49      320  |   +0.59 1071 |   -0.10 1755 |   +2.92 1302 |  UCF
1328  Paulius Narvilas          =  +0.49      248  |   +0.78  900 |   -0.29 1941 |   +2.12 1372 |  VMI
1329  Liutauras Lelevicius      =  +0.49      312  |   +0.50 1166 |   -0.01 1662 |   +2.88 1309 |  Clemson
1330  Kaia Isaac                =  +0.49      252  |   -0.87 2511 |   +1.35  396 |   -3.81 1935 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Josiah Moore              =  +0.48      275  |   -0.35 2015 |   +0.83  766 |   +2.43 1347 |  Tulane
1332  BJ Ward                   =  +0.48      335  |   +0.53 1133 |   -0.04 1683 |   +1.83 1405 |  ETSU
1333  Brady MacAdams            =  +0.48      100  |   -0.36 2023 |   +0.84  754 |   +2.37 1350 |  Marist
1334  Trey Williams Jr          =  +0.48      131  |   +0.16 1520 |   +0.32 1271 |   +0.93 1477 |  Missouri St.
1335  James Morrow              =  +0.48      186  |   +0.00 1686 |   +0.47 1102 |   -8.20 2342 |  Jacksonville
1336  Lazar Djokovic            =  +0.48      294  |   -0.11 1784 |   +0.58  980 |   +9.06  795 |  VCU
1337  James Brown               =  +0.48      331  |   +0.08 1607 |   +0.40 1176 |   +1.46 1434 |  Howard
1338  Carter Bjerke             =  +0.47      363  |   +0.75  930 |   -0.27 1927 |   +4.93 1125 |  St. Thomas (MN)
1339  Bradley Floyd             =  +0.47      207  |   -0.90 2539 |   +1.37  385 |   -3.96 1949 |  Austin Peay
1340  Connor Dubsky             =  +0.47      234  |   +1.72  322 |   -1.25 2829 |   -3.97 1950 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Kevon Vanderhorst         =  +0.47      412  |   -0.75 2406 |   +1.22  457 |   +0.39 1539 |  Iona
1342  Harrison Beauchamp        =  +0.47      100  |   +0.86  830 |   -0.40 2071 |   -5.49 2082 |  Central Ark.
1343  Parker Jones              =  +0.47      286  |   +0.97  738 |   -0.50 2189 |   -3.55 1905 |  Colgate
1344  Jeremy Elyzee             =  +0.47      330  |   +1.30  522 |   -0.84 2500 |   +0.49 1524 |  UAB
1345  TreVaun Clark             =  +0.46      126  |   -0.05 1740 |   +0.52 1055 |   +0.00 1573 |  UT Arlington
1346  Chase Martin              =  +0.46      212  |   -0.03 1719 |   +0.50 1076 |   -2.02 1748 |  Oral Roberts
1347  Tajuan Simpkins           =  +0.46      233  |   +1.47  423 |   -1.01 2660 |   +8.30  851 |  Mississippi St.
1348  Jeremiah Davis            =  +0.46      227  |   +1.64  358 |   -1.18 2781 |   -3.56 1908 |  Montana St.
1349  JT Pettigrew              =  +0.46      248  |   +0.72  951 |   -0.26 1911 |   +4.05 1215 |  Valparaiso
1350  Brandon Rechsteiner       =  +0.46      363  |   +0.09 1592 |   +0.36 1221 |   -2.15 1760 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Brendan Coyle             =  +0.45      402  |   +0.10 1577 |   +0.35 1235 |   +5.34 1091 |  Siena
1352  Erich Harding             =  +0.45      171  |   -1.43 2887 |   +1.88  158 |   +4.05 1217 |  Marshall
1353  Baye Fall                 =  +0.45      122  |   +0.07 1615 |   +0.38 1200 |   +2.71 1325 |  Fresno St.
1354  Mookie Cook               =  +0.45      204  |   +0.57 1091 |   -0.11 1769 |   +5.43 1080 |  San Jose St.
1355  Maksim Brnovic            =  +0.45      156  |   +0.94  761 |   -0.49 2173 |  +11.12  646 |  Arizona
1356  Malick Diallo             =  +0.45      135  |   -0.50 2175 |   +0.95  670 |   +2.77 1319 |  Loyola Chicago
1357  Federico Grani            =  +0.44      116  |   +0.06 1619 |   +0.38 1199 |   +9.91  744 |  New Mexico
1358  Josh Lowe                 =  +0.44      220  |   +0.43 1246 |   +0.02 1620 |   -4.28 1984 |  Eastern Ky.
1359  Tyler Harris              =  +0.44      117  |   -0.76 2426 |   +1.21  463 |   +3.12 1286 |  UNLV
1360  Karl Poom                 =  +0.44      165  |   +0.92  785 |   -0.47 2157 |   -5.15 2054 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  De'Ante Green             =  +0.44      275  |   +0.66 1021 |   -0.22 1868 |   +4.37 1181 |  Tennessee Tech
1362  Christophe Pare           =  +0.44      119  |   -1.07 2675 |   +1.51  307 |  -11.03 2580 |  UIW
1363  Jhett Carter              =  +0.44      208  |   +0.73  941 |   -0.29 1950 |   -1.05 1653 |  Wofford
1364  Kaseem Watson             =  +0.44      298  |   -0.03 1716 |   +0.47 1113 |   +1.73 1413 |  East Carolina
1365  Jalyn Collingwood         =  +0.44       90  |   +0.15 1529 |   +0.29 1313 |   +8.95  804 |  Mississippi St.
1366  Makhan Diouf              =  +0.44      161  |   -0.26 1940 |   +0.70  887 |   -2.23 1769 |  Lindenwood
1367  Tyran Mason               =  +0.44      326  |   +0.11 1569 |   +0.32 1270 |   +2.74 1321 |  ETSU
1368  Kam Burton                =  +0.44      257  |   +1.79  293 |   -1.36 2897 |   -1.03 1652 |  La Salle
1369  Rahmir Barno              =  +0.43      171  |   +1.20  585 |   -0.77 2448 |   -1.99 1743 |  UC San Diego
1370  Dace Pleasant             =  +0.43      183  |   -0.93 2571 |   +1.36  388 |   -7.38 2266 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Jaziah Harper             =  +0.43      186  |   +1.78  300 |   -1.35 2888 |   -5.20 2059 |  North Dakota St.
1372  Terrance Arceneaux        =  +0.43      150  |   +0.36 1299 |   +0.07 1554 |  +16.25  337 |  George Washington
1373  Ryan Hunt                 =  +0.43      126  |   +0.60 1065 |   -0.17 1830 |  +11.95  584 |  TCU
1374  Dallas Gardner            =  +0.42      435  |   +0.36 1300 |   +0.06 1564 |   -0.89 1638 |  Ga. Southern
1375  Jeff Nwankwo              =  +0.42      315  |   -0.25 1930 |   +0.67  907 |   -3.41 1887 |  Youngstown St.
1376  Quintero Barnett          =  +0.42      342  |   -0.16 1844 |   +0.58  981 |   -1.09 1658 |  Middle Tenn.
1377  Elidjah Savane            =  +0.42      244  |   -0.84 2491 |   +1.26  442 |   -0.15 1586 |  Ga. Southern
1378  Dayton Forsythe           =  +0.42      157  |   +0.55 1108 |   -0.13 1789 |   +9.91  743 |  Oklahoma
1379  Tre Powell                =  +0.42      117  |   +0.85  838 |   -0.43 2113 |  -12.27 2661 |  Alabama St.
1380  Julius Price              =  +0.42      388  |   +0.61 1059 |   -0.19 1845 |   +6.57  978 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Marcus Adams Jr.          =  +0.42      115  |   -1.21 2766 |   +1.62  245 |   +2.86 1312 |  Hawaii
1382  Andrew Hilman             =  +0.42      277  |   +0.13 1554 |   +0.29 1314 |   +4.09 1211 |  San Francisco
1383  Jeremiah Jones            =  +0.42      248  |   +0.52 1134 |   -0.11 1759 |   +7.12  948 |  Lamar University
1384  Landon Clark              =  +0.42      273  |   +0.54 1123 |   -0.12 1782 |   +0.67 1505 |  Princeton
1385  Armandas Bancevicius      =  +0.41      142  |   +0.20 1476 |   +0.21 1404 |   +2.27 1361 |  UT Martin
1386  Eoin Dillon               =  +0.41      165  |   -0.46 2136 |   +0.87  733 |   +0.51 1518 |  Belmont
1387  Mikehi Williams           =  +0.41      180  |   +0.91  794 |   -0.50 2177 |   +3.51 1264 |  Cornell
1388  A'lahn Sumler             =  +0.41      344  |   +0.16 1521 |   +0.25 1353 |   +9.52  759 |  Pittsburgh
1389  Jayden Pretty             =  +0.41      111  |   +0.11 1574 |   +0.30 1300 |   +0.76 1498 |  South Carolina St.
1390  Travis Perry              =  +0.41      141  |   +0.52 1149 |   -0.11 1760 |   +8.29  853 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  TJ Burch                  =  +0.40      226  |   -0.03 1714 |   +0.43 1146 |   +3.10 1288 |  Utah
1392  Noah Lewis                =  +0.40      155  |   +0.78  896 |   -0.38 2048 |  +10.50  693 |  Wright St.
1393  Ilia Ermakov              =  +0.40      333  |   +0.54 1117 |   -0.14 1799 |   +8.46  843 |  St. Bonaventure
1394  Evan Ashe                 =  +0.40      174  |   +0.14 1542 |   +0.26 1343 |   -1.15 1664 |  Binghamton
1395  Dillon Tingler            =  +0.40      196  |   -0.62 2298 |   +1.02  603 |   -0.83 1634 |  Drexel
1396  Fallou Diagne             =  +0.40       96  |   +0.51 1154 |   -0.12 1775 |   -2.04 1752 |  Southern Miss.
1397  Riley Massey              =  +0.39      362  |   +1.26  556 |   -0.86 2531 |   -5.67 2107 |  North Dakota St.
1398  CHRIS.JONES               =  +0.39      191  |   +0.00 1687 |   +0.39 1187 |   +4.58 1162 |  Georgia St.
1399  Abdullah Ahmed            =  +0.39      183  |   -1.24 2789 |   +1.64  238 |   -0.08 1581 |  Massachusetts
1400  Alliou Fall               =  +0.39      180  |   -0.68 2347 |   +1.07  569 |   +1.34 1444 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Jaden Tengan              =  +0.39      321  |   +1.96  242 |   -1.57 3003 |   -5.78 2123 |  Long Beach St.
1402  Evan Boisdur              =  +0.38      236  |   +0.27 1391 |   +0.11 1504 |   -2.03 1751 |  Abilene Christian
1403  Nic Codie                 =  +0.38      142  |   -0.91 2551 |   +1.30  425 |   +8.16  868 |  SMU
1404  Brock Vice                =  +0.38      259  |   +0.90  800 |   -0.52 2201 |   -2.80 1826 |  Kansas St.
1405  Joshua Skinner            =  +0.38      205  |   -1.59 2986 |   +1.97  133 |   -8.60 2368 |  LIU
1406  Matt Dann                 =  +0.38      120  |   +0.06 1624 |   +0.32 1267 |   -3.86 1939 |  Sam Houston
1407  Sam Wright                =  +0.38      245  |   +0.55 1104 |   -0.17 1831 |   -2.74 1822 |  Colgate
1408  Izaiah Pasha              =  +0.38      230  |   -0.20 1890 |   +0.58  991 |   +7.32  934 |  Duquesne
1409  Kenyon DeMuynck           =  +0.37      241  |   +0.53 1129 |   -0.16 1812 |   -8.58 2366 |  Idaho St.
1410  Xavier Amos               =  +0.37      131  |   -0.58 2259 |   +0.95  664 |   +6.12 1016 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Chace Holley              =  +0.37      183  |   -0.44 2116 |   +0.81  778 |   +4.81 1136 |  San Diego
1412  Youssouf Singare          =  +0.37      219  |   -1.53 2954 |   +1.90  152 |  -14.61 2809 |  Wagner
1413  Olivier Rioux             =  +0.37      161  |   +0.33 1332 |   +0.04 1596 |   +2.96 1299 |  UC Irvine
1414  Dallas Thomas             =  +0.37      241  |   -0.47 2147 |   +0.84  753 |   +2.07 1376 |  Clemson
1415  Micah Smith               =  +0.37      211  |   +0.12 1560 |   +0.24 1363 |  -10.31 2519 |  West Ga.
1416  Tristan Burth             =  +0.36      213  |   -0.75 2407 |   +1.11  530 |   -1.95 1738 |  New Haven
1417  Jaxson Terry              =  +0.36      127  |   +0.62 1052 |   -0.26 1908 |   +3.76 1244 |  Boston U.
1418  Tim Franks                =  +0.36      302  |   +0.30 1370 |   +0.06 1569 |   +3.94 1227 |  St. Thomas (MN)
1419  Tayshawn Comer            =  +0.35      253  |   -0.74 2398 |   +1.09  548 |   +3.03 1296 |  Washington
1420  Gage Lattimore            =  +0.35      153  |   -0.29 1971 |   +0.64  924 |   +2.89 1307 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Jaden Steppe              =  +0.35      196  |   +0.70  974 |   -0.35 2012 |   -2.89 1834 |  Montana St.
1422  Isaiah Malone             =  +0.35      161  |   +0.70  972 |   -0.35 2016 |   +3.09 1289 |  UCF
1423  Nick Allen                =  +0.35      123  |   -0.04 1726 |   +0.39 1182 |   +4.22 1196 |  Illinois St.
1424  Ethan Taylor              =  +0.35      127  |   +0.42 1260 |   -0.07 1720 |  +11.33  632 |  Michigan St.
1425  Maximo Adams              =  +0.35      264  |   -1.17 2746 |   +1.52  299 |   +4.70 1149 |  North Carolina
1426  Jayce Nathaniel           =  +0.35      206  |   +0.17 1499 |   +0.17 1441 |   +4.98 1120 |  UIC
1427  Jaheem Webber             =  +0.35      206  |   +0.36 1307 |   -0.01 1655 |   +5.65 1055 |  Southern Ill.
1428  Marcus McDonald           =  +0.35      147  |   +0.04 1634 |   +0.30 1299 |   -8.45 2356 |  LSU New Orleans
1429  Zach Kinziger             =  +0.34      134  |   +0.66 1020 |   -0.31 1969 |   +3.89 1236 |  Wisconsin
1430  Elijah Gertrude           =  +0.34      218  |   -0.22 1906 |   +0.56 1006 |  +13.93  453 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Jabri Fitzpatrick         =  +0.34      253  |   +0.23 1438 |   +0.10 1510 |   +3.00 1298 |  Eastern Mich.
1432  Dean Shepherd             =  +0.33      149  |   +0.06 1622 |   +0.28 1331 |   +0.83 1489 |  Delaware St.
1433  Lenny Anigbata            =  +0.33      257  |   +0.32 1344 |   +0.01 1623 |   +3.56 1258 |  Chattanooga
1434  Ethan Lin                 =  +0.33      197  |   +1.02  693 |   -0.69 2372 |   +2.26 1363 |  Penn
1435  Damarion Winston          =  +0.33      122  |   -1.09 2688 |   +1.42  360 |   -4.92 2039 |  A&M-Corpus Christi
1436  Ashton Reynolds           =  +0.33      174  |   -0.28 1953 |   +0.61  962 |   -7.11 2230 |  Central Conn. St.
1437  Tristan Hankins           =  +0.33      325  |   +0.74  934 |   -0.41 2084 |   -2.28 1775 |  UT Arlington
1438  DANIEL.JAMES              =  +0.33      162  |   -0.84 2493 |   +1.17  486 |   -1.96 1740 |  Central Conn. St.
1439  CJ Geathers               =  +0.33      168  |   +2.43  118 |   -2.10 3154 |   +6.71  972 |  Arkansas St.
1440  Rashawn Tibby             =  +0.32       92  |   -0.12 1792 |   +0.44 1132 |   -1.74 1725 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Isaac Davis               =  +0.32      236  |   +0.30 1362 |   +0.02 1615 |   -0.16 1587 |  Utah Valley
1442  Izzy Miles                =  +0.32      124  |   +0.22 1449 |   +0.10 1527 |   -5.79 2124 |  Northwestern St.
1443  Kaleb Popotte             =  +0.32       94  |   -0.74 2396 |   +1.06  579 |   -9.05 2407 |  Chicago St.
1444  Dusan Makitan             =  +0.32      300  |   +1.04  674 |   -0.73 2405 |   +4.00 1220 |  Ohio
1445  Kany Musungay Tchanda     =  +0.32      126  |   +0.57 1079 |   -0.26 1907 |   -3.04 1853 |  Longwood
1446  Caleb Steger              =  +0.31      102  |   +0.69  985 |   -0.38 2047 |  +10.28  711 |  Texas St.
1447  Troy Plumtree             =  +0.31      163  |   +2.07  205 |   -1.76 3063 |   -5.45 2078 |  Cal Poly
1448  Tiefing Diawara           =  +0.31      128  |   +1.65  354 |   -1.34 2885 |   +6.53  980 |  South Fla.
1449  Gasper Kocevar            =  +0.30      106  |   -0.10 1783 |   +0.40 1168 |   +3.74 1246 |  Howard
1450  Frederik Erichsen         =  +0.30      247  |   -0.49 2165 |   +0.80  787 |   -3.72 1928 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Julian Bowie              =  +0.30      203  |   +0.98  730 |   -0.68 2363 |   +6.53  981 |  Boise St.
1452  Tylis Jordan              =  +0.30      365  |   +1.61  371 |   -1.31 2868 |   +4.99 1118 |  Georgia Tech
1453  Kareem Stagg              =  +0.30      243  |   +1.94  245 |   -1.64 3023 |   +7.25  939 |  Georgia
1454  Ponce James               =  +0.30      257  |   -1.34 2842 |   +1.63  239 |   +1.88 1401 |  N.C. A&T
1455  Salim London              =  +0.29      382  |   +0.67 1009 |   -0.38 2043 |   -0.33 1595 |  UAB
1456  Carlos Medlock Jr.        =  +0.29      136  |   +0.65 1029 |   -0.35 2018 |  +10.92  664 |  Michigan St.
1457  Yaroslav Nikonov          =  +0.29      316  |   +0.58 1075 |   -0.29 1940 |   -1.94 1737 |  Portland St.
1458  Tony Williams             =  +0.29      294  |   +0.13 1547 |   +0.15 1464 |   +2.05 1379 |  Fairfield
1459  Bryson Wilson             =  +0.28      128  |   -0.23 1917 |   +0.52 1056 |   -4.08 1960 |  Saint Peter's
1460  Marvin Christie III       =  +0.28      100  |   -0.23 1918 |   +0.51 1060 |   -0.91 1640 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Josiah Shackelford        =  +0.28      283  |   +1.34  496 |   -1.07 2706 |   +2.85 1314 |  Bowling Green
1462  Dallas Hobbs              =  +0.28      207  |   +0.03 1657 |   +0.25 1356 |   +0.55 1513 |  Rice
1463  Bryce Ruglass Dortch      =  +0.28      136  |   -0.14 1816 |   +0.42 1151 |   +9.23  783 |  Notre Dame
1464  Sam Walters               =  +0.28      206  |   +0.31 1352 |   -0.03 1677 |   -3.32 1883 |  Troy
1465  Baboucarr Njie            =  +0.27      166  |   +0.27 1397 |   +0.00 1636 |   +1.11 1463 |  Temple
1466  Aaron Ekwere              =  +0.27      289  |   -0.45 2125 |   +0.72  862 |   -3.72 1926 |  The Citadel
1467  Anton Strelnikov          =  +0.27      172  |   -0.03 1712 |   +0.30 1306 |   +1.39 1440 |  Dartmouth
1468  Eren Banks                =  +0.27      179  |   +0.13 1551 |   +0.14 1474 |   +0.00 1574 |  App State
1469  Troy Henderson            =  +0.27      126  |   +0.51 1152 |   -0.25 1892 |   +8.26  857 |  Tennessee
1470  Jamal Sumlin              =  +0.27      250  |   +0.58 1076 |   -0.31 1970 |   +0.55 1514 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Tristan Thompson          =  +0.27      293  |   -0.88 2528 |   +1.15  509 |   -3.43 1890 |  Coastal Carolina
1472  LaDricus Pittman          =  +0.26      303  |   +0.47 1190 |   -0.21 1865 |   -2.64 1816 |  Drexel
1473  Saliou Niang              =  +0.26      265  |   +0.49 1175 |   -0.23 1878 |  +14.03  445 |  LSU
1474  Bryce Quinet              =  +0.26      366  |   +0.74  936 |   -0.48 2161 |   +0.48 1525 |  Evansville
1475  Chike Ndefo               =  +0.26      117  |   -2.10 3134 |   +2.35   66 |   +7.11  950 |  Towson
1476  Jarne Elouna Eyenga       =  +0.25      136  |   +1.25  562 |   -0.99 2647 |   +0.48 1526 |  Rice
1477  Dontae Russo-Nance        =  +0.25      169  |   -0.67 2334 |   +0.92  695 |   +7.10  951 |  Pepperdine
1478  Sebastian Mack            =  +0.25      301  |   +0.42 1259 |   -0.17 1824 |   -0.29 1593 |  UNLV
1479  Timoty van der Knaap      =  +0.25      175  |   -1.17 2748 |   +1.42  361 |   -2.37 1788 |  Bradley
1480  Trap Johnson              =  +0.25      266  |   -0.39 2055 |   +0.64  931 |   +1.32 1445 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Eric Parnell              =  +0.25      123  |   +0.67 1008 |   -0.43 2102 |   +3.38 1269 |  Georgia St.
1482  RJ.YOUNG                  =  +0.24      108  |   -0.56 2241 |   +0.80  785 |   -2.97 1844 |  Central Ark.
1483  CJ Beaumont               =  +0.24       97  |   -0.09 1779 |   +0.34 1251 |   +6.19 1010 |  Kennesaw St.
1484  Tylon Chatman             =  +0.24      224  |   -0.81 2457 |   +1.05  585 |   -3.34 1885 |  UNC Asheville
1485  Martin Giant              =  +0.24      131  |   +0.66 1015 |   -0.42 2098 |   -5.82 2130 |  UNC Greensboro
1486  Elias Obenyah             =  +0.23      141  |   +0.19 1486 |   +0.04 1591 |   +4.85 1130 |  Stanford
1487  Oliver Kanden             =  +0.23      128  |   +1.04  681 |   -0.81 2482 |   +1.60 1426 |  Pepperdine
1488  Caleb Hollenbeck          =  +0.23      199  |   +0.95  750 |   -0.73 2404 |   +3.84 1240 |  Tennessee Tech
1489  Braelon Green             =  +0.22      280  |   -0.69 2359 |   +0.92  697 |   +2.86 1313 |  Eastern Mich.
1490  Dennis Parker, Jr.        =  +0.22      124  |   +0.84  852 |   -0.62 2302 |   +7.86  895 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Josiah Parker             =  +0.22      235  |   +0.81  879 |   -0.59 2280 |   +8.44  845 |  Georgetown
1492  Matt Mayock               =  +0.21      308  |   +0.99  716 |   -0.78 2453 |   -0.14 1585 |  American
1493  Eian Elmer                =  +0.21      216  |   -0.33 2001 |   +0.54 1032 |   +3.71 1248 |  Wisconsin
1494  Felipe Quinones           =  +0.21      323  |   +1.31  521 |   -1.09 2729 |   +1.39 1439 |  Fla. Atlantic
1495  Issac Williamson          =  +0.21      204  |   -1.15 2733 |   +1.36  389 |   -1.18 1668 |  UNLV
1496  Makhi Leach               =  +0.21      297  |   +1.49  415 |   -1.27 2845 |   +2.71 1326 |  Bowling Green
1497  Ozgur Cengiz              =  +0.21      167  |   +0.95  751 |   -0.74 2419 |   +1.28 1449 |  Stony Brook
1498  Jacob Meyer               =  +0.21      425  |   +0.03 1652 |   +0.18 1439 |   +2.14 1370 |  Georgia St.
1499  Kaden Tate                =  +0.20      173  |   -1.64 3000 |   +1.84  171 |   -6.21 2155 |  North Dakota St.
1500  Seydina N'Diaye           =  +0.20      209  |   -0.82 2471 |   +1.02  604 |   +1.11 1465 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Cameron Holmes            =  +0.20      181  |   +0.90  805 |   -0.69 2379 |  +10.16  721 |  Arizona
1502  Elijah Parker             =  +0.20      167  |   +0.10 1583 |   +0.10 1520 |   -3.81 1936 |  Central Conn. St.
1503  Christian Williams        =  +0.20      283  |   +0.48 1180 |   -0.28 1936 |   -0.01 1578 |  Cal St. Fullerton
1504  Edward Onyia              =  +0.19      169  |   -0.28 1959 |   +0.48 1100 |   -1.17 1667 |  Marist
1505  Jack Graham               =  +0.19      274  |   -0.44 2109 |   +0.63  935 |   -1.61 1711 |  Marist
1506  Justin McBride            =  +0.19      108  |   +0.46 1211 |   -0.27 1922 |   +6.10 1018 |  Kentucky
1507  Josh Reed                 =  +0.19      305  |   +0.13 1546 |   +0.06 1573 |   +4.01 1218 |  Penn St.
1508  Akbar Waheed III          =  +0.19       98  |   -0.62 2297 |   +0.81  775 |   +6.97  959 |  St. Bonaventure
1509  Seven Spurlock            =  +0.19      150  |   +0.56 1100 |   -0.37 2035 |   +2.77 1320 |  Oregon
1510  Jason Fontenet II         =  +0.19      266  |   +0.02 1660 |   +0.16 1453 |   +9.48  762 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Zach Howell               =  +0.19      279  |   +0.74  935 |   -0.56 2240 |   +2.44 1346 |  Bowling Green
1512  Hamad Mousa               =  +0.18      287  |   +0.90  796 |   -0.72 2395 |   -8.02 2320 |  Cal Poly
1513  Victor Valdes             =  +0.18      279  |   +0.51 1156 |   -0.33 1987 |   +1.95 1392 |  Georgia Tech
1514  Dragos Lungu              =  +0.18      325  |   +0.42 1250 |   -0.25 1893 |   +1.36 1443 |  Fresno St.
1515  Tucker Anderson           =  +0.18      163  |   -0.08 1766 |   +0.25 1355 |   -4.02 1952 |  Central Ark.
1516  Jayden Williams           =  +0.18       97  |   -0.15 1824 |   +0.32 1263 |  -16.83 2915 |  Jackson St.
1517  Ethan Potter              =  +0.18      282  |   +0.20 1481 |   -0.02 1666 |   -6.25 2159 |  Utah Tech
1518  Will Occomy               =  +0.18       99  |   -1.36 2855 |   +1.53  289 |   -3.43 1891 |  Robert Morris
1519  Devyn Martin              =  +0.17       93  |   -0.34 2014 |   +0.52 1054 |   -1.37 1691 |  Lipscomb
1520  Antoine Hurns             =  +0.17      167  |   -0.16 1847 |   +0.34 1248 |   +2.15 1367 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Mari Jordan               =  +0.17      238  |   -0.50 2176 |   +0.67  911 |  -11.82 2632 |  Bethune-Cookman
1522  Cal Liston                =  +0.17      106  |   +0.23 1443 |   -0.06 1706 |   +1.67 1418 |  VMI
1523  Preston Turner            =  +0.17      139  |   -1.17 2747 |   +1.34  405 |   -1.49 1701 |  UTSA
1524  Louis OKeefe              =  +0.17      145  |   -0.78 2434 |   +0.95  671 |   +0.80 1491 |  Princeton
1525  Jackson Hicke             =  +0.16      369  |   -0.15 1818 |   +0.31 1286 |   +0.01 1572 |  Princeton
1526  Elijah Garner             =  +0.16      200  |   +0.72  950 |   -0.56 2242 |   -9.36 2433 |  Idaho St.
1527  Dominykas Pleta           =  +0.16      192  |   -0.45 2131 |   +0.62  949 |  +12.34  555 |  Iowa St.
1528  Cameron Grant             =  +0.16      304  |   +1.12  632 |   -0.96 2621 |   -6.62 2191 |  UNC Greensboro
1529  Lazerek Houston           =  +0.16      331  |   +1.28  534 |   -1.12 2751 |   -2.29 1777 |  Washington St.
1530  Aidan Rice                =  +0.16      211  |   -0.07 1754 |   +0.22 1390 |   -3.06 1856 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Matija Samar              =  +0.15      187  |   +1.18  597 |   -1.03 2676 |   +2.87 1310 |  Kansas City
1532  Ty-Laur Johnson           =  +0.15      238  |   -0.81 2465 |   +0.96  649 |   -2.36 1786 |  Tennessee St.
1533  Daniel Ogunyemi           =  +0.15      267  |   +0.41 1265 |   -0.26 1912 |   -5.16 2055 |  Yale
1534  Dayton Williams           =  +0.14       93  |   +0.47 1199 |   -0.32 1979 |   +5.36 1089 |  Loyola Chicago
1535  Christian Alston          =  +0.14      168  |   +0.89  808 |   -0.75 2431 |   -1.28 1678 |  Tennessee St.
1536  Dylan Benner              =  +0.14      180  |   +0.26 1408 |   -0.12 1773 |   -2.29 1776 |  Army West Point
1537  Jaylon Johnson            =  +0.14       91  |   -0.55 2222 |   +0.69  892 |   -7.17 2238 |  UNC Asheville
1538  Del Jones                 =  +0.14      103  |   -0.91 2549 |   +1.05  580 |   +8.10  872 |  Seton Hall
1539  Justin Bolis              =  +0.14      268  |   +0.10 1586 |   +0.04 1593 |   -7.73 2296 |  Omaha
1540  Jasiah Jervis             =  +0.14      270  |   -0.58 2255 |   +0.72  871 |  +10.21  714 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Samson Reilly             =  +0.14      262  |   +1.91  250 |   -1.78 3066 |   -3.09 1862 |  Sacred Heart
1542  David Torresani           =  +0.14      107  |   -1.42 2885 |   +1.56  272 |   +9.41  764 |  San Diego St.
1543  Connor Teasley            =  +0.14      108  |   -0.13 1804 |   +0.26 1341 |  -12.52 2681 |  Bethune-Cookman
1544  Isaiah Watts              =  +0.14      259  |   -0.09 1778 |   +0.23 1382 |   -3.65 1918 |  UTSA
1545  Madison Durr              =  +0.13      294  |   -0.36 2024 |   +0.50 1077 |   -9.65 2455 |  Monmouth
1546  Wei Lin                   =  +0.13      167  |   +0.02 1671 |   +0.12 1499 |   +5.26 1098 |  Oregon
1547  Clayton Parker            =  +0.13      305  |   +1.44  436 |   -1.31 2866 |   -7.28 2251 |  Morehead St.
1548  Aiden Disu                =  +0.13      275  |   -0.66 2329 |   +0.80  789 |   +1.74 1411 |  Iona
1549  Reese Miller              =  +0.13      246  |   -0.56 2234 |   +0.69  893 |   +5.52 1073 |  UTEP
1550  Victor Okojie             =  +0.13      374  |   +0.13 1557 |   +0.01 1634 |   -0.45 1603 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Levi Ball                 =  +0.13      200  |   -0.55 2225 |   +0.68  903 |   +5.42 1082 |  Kennesaw St.
1552  Elijah Brooks             =  +0.13      195  |   -0.45 2130 |   +0.58  984 |   -1.99 1742 |  FGCU
1553  Charlie Dimmock           =  +0.13       98  |   -0.32 1994 |   +0.44 1134 |   -5.72 2115 |  Denver
1554  Sean Jones                =  +0.13      408  |   +0.29 1378 |   -0.16 1817 |   -1.56 1706 |  Toledo
1555  Douglas Langford          =  +0.13      221  |   +0.18 1493 |   -0.06 1699 |   +5.72 1048 |  Columbia
1556  Darius Ratliff            =  +0.12      229  |   -0.04 1731 |   +0.17 1443 |  +12.93  516 |  Southern California
1557  Blake Forrest             =  +0.12      224  |   -0.29 1968 |   +0.41 1156 |   -4.36 1990 |  Colgate
1558  Marvin McGhee IV          =  +0.12      163  |   +0.98  725 |   -0.86 2532 |   +9.21  784 |  UC Santa Barbara
1559  Nate Malosa               =  +0.11      250  |   -1.21 2768 |   +1.32  413 |  -11.44 2604 |  Milwaukee
1560  Anthony Smith lll         =  +0.11      334  |   +2.59   85 |   -2.48 3200 |   -7.23 2246 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Tanner Hayhurst           =  +0.11      251  |   -0.94 2575 |   +1.04  589 |   +4.14 1204 |  Western Mich.
1562  Will McClendon            =  +0.11      245  |   +0.87  823 |   -0.77 2447 |   +3.98 1224 |  Pepperdine
1563  Alex Atkinson             =  +0.10      146  |   -1.35 2849 |   +1.45  338 |   +5.29 1095 |  Towson
1564  Deke Cooper Jr            =  +0.09      171  |   +0.57 1085 |   -0.47 2156 |   +1.38 1441 |  Army West Point
1565  Trey Miller               =  +0.09      197  |   -0.81 2462 |   +0.90  707 |  -14.63 2811 |  Alabama St.
1566  Brennan Miller            =  +0.09      219  |   +0.48 1178 |   -0.39 2064 |   -4.20 1978 |  SIUE
1567  Stefanos Spartalis        =  +0.09      371  |   -0.71 2374 |   +0.80  786 |   -9.06 2409 |  Monmouth
1568  Vice Zanki                =  +0.08      105  |   +0.15 1527 |   -0.07 1717 |   -2.72 1820 |  La Salle
1569  Andy Sigiscar             =  +0.08      188  |   -0.48 2153 |   +0.56 1005 |   +0.85 1486 |  LMU (CA)
1570  Amir Taylor               =  +0.08      218  |   -0.20 1888 |   +0.28 1328 |   +3.29 1275 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Cameron Elwer             =  +0.08      224  |   +0.92  780 |   -0.84 2508 |   +6.28  997 |  Furman
1572  Noah Cleveland            =  +0.08      222  |   -0.75 2415 |   +0.83  758 |   +0.09 1566 |  Illinois St.
1573  Anthony Isaac Jr.         =  +0.08      237  |   -0.08 1770 |   +0.16 1455 |   -4.22 1980 |  Purdue Fort Wayne
1574  Jayden Harrington         =  +0.08      131  |   -1.03 2649 |   +1.11  537 |   -4.31 1989 |  Colgate
1575  Zack Davidson             =  +0.08      196  |   +0.03 1651 |   +0.05 1583 |   +3.52 1262 |  Hawaii
1576  Jayden Ndjigue            =  +0.08      110  |   -0.50 2179 |   +0.58  989 |   -4.40 1993 |  Massachusetts
1577  Ali Diouf                 =  +0.07      103  |   +0.99  713 |   -0.92 2583 |   -3.81 1937 |  Quinnipiac
1578  Peteris Pinnis            =  +0.07      146  |   +0.53 1130 |   -0.46 2137 |  +12.78  527 |  Oregon St.
1579  Luke Skaljac              =  +0.07      247  |   +0.91  793 |   -0.84 2501 |   +1.94 1394 |  Miami (OH)
1580  Ashley Sims, II           =  +0.06      282  |   -0.34 2010 |   +0.40 1169 |  -10.79 2559 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Mikah Ballew              =  +0.06      271  |   +0.34 1319 |   -0.28 1938 |   -1.54 1704 |  CSUN
1582  Abijah Franklin           =  +0.06      246  |   +0.75  929 |   -0.68 2370 |   +5.49 1079 |  Furman
1583  Josh Hayes                =  +0.06      174  |   -1.01 2636 |   +1.07  573 |   -0.50 1610 |  Tarleton St.
1584  Ethan Croley              =  +0.06      266  |   +1.06  661 |   -1.01 2664 |   -3.60 1914 |  Jacksonville St.
1585  Courtland Muldrew         =  +0.05      114  |   -0.28 1958 |   +0.33 1253 |  +10.10  726 |  Georgia Tech
1586  Adrame Diongue            =  +0.05      143  |   -1.05 2661 |   +1.10  546 |   -5.36 2071 |  New Mexico St.
1587  Dalton Scantlebury        =  +0.05      130  |   +0.10 1579 |   -0.05 1693 |   +0.90 1480 |  Penn
1588  Cauã Pacheco              =  +0.05      250  |   -0.46 2139 |   +0.51 1062 |   -3.00 1849 |  Troy
1589  Sasa Ciani                =  +0.05      133  |   -0.30 1976 |   +0.35 1240 |   -7.79 2304 |  Sacramento St.
1590  Ryan Zan                  =  +0.05      344  |   -0.43 2106 |   +0.48 1093 |   -2.11 1758 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Ose Okojie                =  +0.05      131  |   -0.67 2333 |   +0.71  873 |   +1.78 1408 |  Howard
1592  Brock Felder              =  +0.05      110  |   +1.32  515 |   -1.27 2844 |   -8.30 2347 |  Weber St.
1593  Ne'quan Brown             =  +0.04      230  |   +0.96  742 |   -0.91 2580 |   -2.90 1835 |  Green Bay
1594  Jaeden Roberts            =  +0.04      212  |   +0.22 1456 |   -0.17 1829 |   -7.62 2287 |  Western Caro.
1595  Dominic Pangonis          =  +0.04      129  |   +0.39 1285 |   -0.34 2002 |  +10.18  718 |  Wright St.
1596  Blake Nettles             =  +0.04      147  |   +0.47 1195 |   -0.43 2100 |  -14.36 2797 |  Jackson St.
1597  Ernest Shelton            =  +0.04      250  |   +0.71  957 |   -0.67 2355 |  +10.95  660 |  Boston College
1598  Daemar Kelly              =  +0.04       99  |   -0.25 1926 |   +0.29 1318 |   -8.51 2360 |  Mercyhurst
1599  Jaiun Simon               =  +0.04      113  |   -0.51 2188 |   +0.56 1013 |   +7.11  949 |  Dayton
1600  Tahlan Pettway            =  +0.04      344  |   +1.17  605 |   -1.12 2752 |   +5.08 1109 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Tyrin Jones               =  +0.04      357  |   +0.89  810 |   -0.85 2512 |   -1.22 1671 |  UNLV
1602  Tom House                 =  +0.04      294  |   +1.22  577 |   -1.18 2782 |   +5.53 1072 |  Furman
1603  Jack Medalie              =  +0.04      118  |   -0.57 2248 |   +0.61  953 |   -7.41 2268 |  Stonehill
1604  Diego Garavaglia          =  +0.04      101  |   +0.91  790 |   -0.87 2544 |   +9.96  738 |  Rutgers
1605  Victory Onuetu            =  +0.04      107  |   -1.28 2810 |   +1.32  415 |   +3.12 1287 |  Wisconsin
1606  William Whorton           =  +0.03      121  |   +0.45 1221 |   -0.41 2085 |   +0.68 1504 |  Memphis
1607  Mantas Kocanas            =  +0.03      103  |   +0.14 1538 |   -0.11 1763 |   +5.03 1114 |  California
1608  Gioacchino Panzini        =  +0.03      119  |   -0.45 2124 |   +0.48 1101 |   +3.04 1295 |  Cornell
1609  Cameron Jackson           =  +0.03      179  |   +0.77  903 |   -0.75 2430 |   -3.81 1934 |  Radford
1610  Lionel Larvadain          =  +0.02      133  |   -0.81 2468 |   +0.84  756 |  -17.81 2949 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Aaron Clark               =  +0.02      291  |   +0.57 1090 |   -0.54 2227 |   -2.95 1838 |  Little Rock
1612  Ousmane Ndour             =  +0.02      198  |   -0.37 2029 |   +0.39 1191 |   +0.82 1490 |  North Texas
1613  Chance Trujillo           =  +0.02      280  |   -1.06 2664 |   +1.08  563 |   +2.71 1327 |  Hawaii
1614  Jaylen Hunter-Coleman     =  +0.01      106  |   -0.03 1718 |   +0.05 1585 |   +2.29 1360 |  San Francisco
1615  Austin Williford          =  +0.01      225  |   -0.95 2591 |   +0.96  648 |   +7.45  924 |  Saint Joseph's
1616  Charles Johnston          =  +0.00      268  |   +0.91  791 |   -0.91 2574 |   +4.84 1131 |  Furman
1617  Drew Fuquay               =  +0.00      166  |   -0.96 2598 |   +0.97  643 |   -4.91 2036 |  Coastal Carolina
1618  Nate Guerengomba          =  +0.00      147  |   +0.75  927 |   -0.74 2423 |   -6.49 2183 |  Quinnipiac
1619  Alon Michaeli             =  +0.00      145  |   -0.51 2190 |   +0.52 1058 |   +5.71 1051 |  Saint Louis
1620  Elhadji Diallo            =  +0.00      137  |   -1.46 2910 |   +1.46  329 |   -1.08 1656 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Arterio Morris            =  -0.00      177  |   -0.54 2214 |   +0.54 1033 |   -2.26 1771 |  Tennessee St.
1622  Sheridan Sharp            =  -0.00      272  |   -0.76 2424 |   +0.76  820 |  -10.15 2501 |  Nicholls
1623  Jasraj Gill               =  -0.00      281  |   +0.25 1418 |   -0.25 1899 |   -2.34 1782 |  Lafayette
1624  Brycen Blaine             =  -0.00      354  |   -0.99 2621 |   +0.99  629 |   +0.34 1548 |  East Carolina
1625  Ryan Agarwal              =  -0.00      235  |   -0.37 2034 |   +0.37 1215 |   +2.05 1380 |  Loyola Chicago
1626  Jacob McFarland           =  -0.00      105  |   +0.16 1511 |   -0.17 1819 |   +1.96 1388 |  Pacific
1627  Wyatt DeGraaf             =  -0.00      106  |   +0.11 1568 |   -0.12 1779 |   -0.44 1602 |  Brown
1628  Zsombor Maronka           =  -0.00      119  |   +0.98  727 |   -0.99 2645 |  +11.01  656 |  St. John's (NY)
1629  Frank Oguche              =  -0.01      198  |   +0.69  992 |   -0.69 2377 |   +4.35 1184 |  Charlotte
1630  Dimitri Clerc             =  -0.01       96  |   -0.25 1931 |   +0.24 1361 |   +0.39 1538 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Chudi Dioramma            =  -0.01      160  |   +0.10 1578 |   -0.12 1770 |   +2.48 1342 |  CSU Bakersfield
1632  Rickey Ballard            =  -0.01      338  |   +0.18 1496 |   -0.19 1852 |   -3.82 1938 |  Queens (NC)
1633  Oliver Kullamäe           =  -0.01      183  |   +0.24 1427 |   -0.26 1906 |   +4.10 1210 |  San Jose St.
1634  Christian King            =  -0.02      197  |   +0.64 1034 |   -0.66 2344 |   -4.24 1981 |  Montana St.
1635  Keshawn Fisher            =  -0.02      388  |   +1.97  235 |   -1.99 3134 |   -8.75 2382 |  Winthrop
1636  Bradey Henige             =  -0.02      269  |   +0.95  753 |   -0.97 2628 |   +0.38 1541 |  Fresno St.
1637  Jackson Holcombe          =  -0.02      313  |   -0.53 2212 |   +0.52 1057 |   +2.07 1378 |  Utah
1638  Jayden Dawson             =  -0.02      234  |   -0.25 1932 |   +0.23 1376 |   +3.07 1293 |  Loyola Chicago
1639  Lucas Toukam              =  -0.02      277  |   +0.23 1436 |   -0.26 1905 |   -8.90 2400 |  Northern Ariz.
1640  DJ Sandi                  =  -0.02      134  |   -0.76 2419 |   +0.73  852 |   -1.49 1700 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  BJ Omot                   =  -0.02      176  |   -0.24 1921 |   +0.21 1401 |   -3.44 1892 |  CSUN
1642  Bowyn Beatty              =  -0.02      119  |   +0.41 1264 |   -0.44 2116 |   -3.74 1929 |  La Salle
1643  Liam McChesney            =  -0.02      217  |   +0.56 1095 |   -0.58 2273 |   -4.06 1958 |  Manhattan
1644  Jeremy Lorenz             =  -0.02      358  |   +0.84  846 |   -0.87 2538 |   +3.48 1265 |  St. Thomas (MN)
1645  Ja'Corey Lipkins          =  -0.03      246  |   -0.21 1903 |   +0.19 1428 |   -5.60 2099 |  UNC Asheville
1646  Bailey Nunn               =  -0.03      216  |   -0.13 1806 |   +0.10 1515 |   +0.26 1556 |  Cal St. Fullerton
1647  Justus McNair             =  -0.03      213  |   +0.03 1655 |   -0.06 1700 |   +2.14 1368 |  Valparaiso
1648  Shaun Wysocki             =  -0.03      387  |   +0.55 1114 |   -0.58 2269 |   -4.85 2026 |  Denver
1649  Max Majerle               =  -0.03      144  |   +1.26  555 |   -1.29 2858 |   -9.78 2472 |  Northern Ariz.
1650  Jaren Curtis              =  -0.04      123  |   +0.53 1126 |   -0.57 2259 |  -13.26 2725 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Uriah Tenette             =  -0.04      305  |   +0.25 1416 |   -0.29 1947 |   +6.03 1022 |  New Mexico
1652  Jackson Cooper            =  -0.04      289  |   -0.45 2121 |   +0.41 1163 |   -3.18 1868 |  Indiana St.
1653  Takai Simpkins            =  -0.04      304  |   +1.54  395 |   -1.58 3005 |   -8.11 2331 |  Lipscomb
1654  Darius Washington III     =  -0.04      274  |   -0.23 1913 |   +0.19 1425 |   -4.08 1962 |  Coastal Carolina
1655  Linus Holmstrom           =  -0.04      281  |   +0.15 1528 |   -0.19 1847 |   -4.96 2041 |  Youngstown St.
1656  Boden Williams            =  -0.04      312  |   +0.12 1565 |   -0.16 1813 |   -5.63 2103 |  Oral Roberts
1657  Gavin Doty                =  -0.04      189  |   +0.29 1377 |   -0.33 1991 |  +12.22  563 |  Syracuse
1658  Tyler Behrend             =  -0.05      163  |   +0.17 1501 |   -0.22 1869 |   +6.50  984 |  Grand Canyon
1659  Momo Nkugwa               =  -0.05      276  |   +0.85  836 |   -0.90 2573 |   -4.88 2029 |  Vermont
1660  Javion Guy-King           =  -0.05      179  |   -0.68 2349 |   +0.64  932 |   -2.01 1745 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Tyler Nelson              =  -0.05      267  |   +1.30  526 |   -1.35 2890 |   +5.31 1093 |  UNCW
1662  Quentin Duncan            =  -0.05      169  |   -0.45 2128 |   +0.40 1172 |   -8.53 2361 |  NJIT
1663  Elijah Hulsewe            =  -0.05       90  |   +0.38 1290 |   -0.43 2111 |   +4.51 1168 |  UCF
1664  LJ Hackman                =  -0.06      236  |   +1.02  694 |   -1.07 2711 |   +0.46 1528 |  Western Ky.
1665  Pharrel Payne             =  -0.06      331  |   +0.37 1292 |   -0.43 2107 |   +3.95 1225 |  Maryland
1666  Michael Madueme           =  -0.06      174  |   -1.51 2943 |   +1.46  331 |   +4.18 1202 |  Columbia
1667  Caleb Jones               =  -0.06      381  |   +1.79  294 |   -1.85 3096 |   -5.59 2093 |  Queens (NC)
1668  Demetrius Lilley          =  -0.06      258  |   +0.03 1647 |   -0.09 1740 |   -1.18 1669 |  Binghamton
1669  Taye Moore                =  -0.06      205  |   -0.71 2377 |   +0.65  920 |   -7.62 2284 |  Western Ill.
1670  Chuck Love III            =  -0.06      184  |   -0.04 1722 |   -0.02 1664 |   -6.48 2182 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Assane Diop               =  -0.06      320  |   +1.03  682 |   -1.09 2728 |   +1.95 1390 |  Kansas City
1672  Jack Payne                =  -0.06      313  |   -0.18 1869 |   +0.12 1497 |   -6.31 2168 |  Long Beach St.
1673  Jake Holmes               =  -0.06      178  |   +0.55 1112 |   -0.61 2301 |   -6.02 2145 |  UC San Diego
1674  Timotej Malovec           =  -0.07      207  |   +0.81  871 |   -0.88 2548 |   -4.84 2024 |  Kansas St.
1675  Fynn Schott               =  -0.07      113  |   +0.99  715 |   -1.06 2702 |   +0.45 1530 |  Utah
1676  Camden Heide              =  -0.07      271  |   +0.39 1277 |   -0.46 2145 |   +6.25 1003 |  South Carolina
1677  Cooper Noard              =  -0.07      298  |   +0.88  819 |   -0.96 2619 |   -2.34 1783 |  Samford
1678  Jean Lafleur              =  -0.07      110  |   -0.38 2041 |   +0.30 1296 |  -17.83 2951 |  ULM
1679  Hamoudy Mashhour          =  -0.08      172  |   +0.50 1168 |   -0.57 2263 |  -13.99 2777 |  Oakland
1680  Isaiah Abraham            =  -0.08      262  |   +0.10 1588 |   -0.18 1835 |   -1.29 1679 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Akir Souare               =  -0.08      143  |   -0.30 1980 |   +0.22 1395 |   +7.90  888 |  Pittsburgh
1682  Jacobe Whitted            =  -0.08      157  |   +0.22 1460 |   -0.30 1958 |   -7.76 2300 |  North Ala.
1683  Mujahiid Burton           =  -0.08       94  |   +0.54 1120 |   -0.62 2311 |   -3.01 1851 |  N.C. A&T
1684  Krisnan-Cole Ioane        =  -0.09      187  |   -0.30 1981 |   +0.22 1399 |  -15.62 2856 |  UIW
1685  Jase Butler               =  -0.09      381  |   +1.23  574 |   -1.32 2871 |   +0.56 1512 |  Colorado St.
1686  Xavier McKinney           =  -0.09      155  |   +1.05  670 |   -1.14 2759 |   -6.26 2160 |  Cleveland St.
1687  Deng Garang               =  -0.09      121  |   +0.67 1014 |   -0.76 2439 |   +0.75 1499 |  Illinois St.
1688  Alier Maluk               =  -0.09      200  |   +0.96  743 |   -1.05 2696 |   +4.93 1126 |  McNeese
1689  Jordan Pyke               =  -0.09      317  |   +0.44 1230 |   -0.53 2218 |   +5.81 1038 |  Arkansas St.
1690  Connor Sevilla            =  -0.09      232  |   -0.10 1780 |   +0.00 1641 |   +7.97  883 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Kade Sebastian            =  -0.10      146  |   +0.37 1296 |   -0.47 2152 |   -3.01 1852 |  American
1692  Josh Smith                =  -0.10      232  |   +0.73  939 |   -0.84 2499 |   -5.34 2068 |  Southern Ind.
1693  Jaidyn Coon               =  -0.11      117  |   -0.17 1853 |   +0.06 1561 |  +11.25  634 |  Iowa
1694  Cam'Ron Fletcher          =  -0.11      222  |   -0.66 2327 |   +0.56 1011 |  +13.16  503 |  High Point
1695  Trey Campbell             =  -0.11      374  |   +0.07 1610 |   -0.18 1839 |   +2.02 1382 |  Utah
1696  Mert Kocagozoglu          =  -0.11      127  |   +0.74  932 |   -0.85 2520 |   -7.78 2302 |  Bucknell
1697  Angelo Brizzi             =  -0.11      115  |   +0.19 1483 |   -0.30 1961 |   +2.89 1306 |  North Carolina
1698  Danny Carbuccia           =  -0.11      287  |   -1.15 2732 |   +1.04  587 |   +0.07 1567 |  Massachusetts
1699  Oskar Stumer              =  -0.11      310  |   +0.32 1345 |   -0.43 2101 |   -5.06 2048 |  Denver
1700  Isaiah Howard             =  -0.11      349  |   -0.06 1742 |   -0.06 1698 |   -5.51 2083 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Quentin Heady             =  -0.11      132  |   +1.28  538 |   -1.39 2916 |   -9.88 2481 |  Bethune-Cookman
1702  Victor Payne              =  -0.11      181  |   +0.44 1228 |   -0.56 2237 |   -4.90 2032 |  Central Conn. St.
1703  Treyson Anderson          =  -0.11      205  |   +0.16 1519 |   -0.27 1920 |   +4.83 1133 |  Butler
1704  Makuei Riek               =  -0.11      289  |   -0.66 2324 |   +0.55 1025 |   +0.88 1483 |  Evansville
1705  Cam Thrower               =  -0.11      165  |   +0.03 1653 |   -0.14 1801 |   -4.43 1994 |  Elon
1706  Mohamed Sankhe            =  -0.11      139  |   -0.81 2460 |   +0.70  886 |   -3.17 1866 |  Washington St.
1707  Jameel Morris             =  -0.11      209  |   -0.44 2113 |   +0.32 1264 |  -13.24 2724 |  Bethune-Cookman
1708  Caden Bell                =  -0.12      237  |   +0.23 1442 |   -0.35 2007 |   -5.18 2056 |  UTRGV
1709  Jalen Lyn                 =  -0.12      220  |   +0.89  815 |   -1.00 2657 |   -3.21 1871 |  Little Rock
1710  Filip Borovicanin         =  -0.12      316  |   -0.10 1782 |   -0.02 1663 |   +8.56  835 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Kevin Paul Jr.            =  -0.12      154  |   +0.46 1209 |   -0.58 2270 |   -4.29 1985 |  Alabama A&M
1712  Jed Miller                =  -0.12      226  |   +0.24 1429 |   -0.36 2028 |   -4.30 1986 |  Montana St.
1713  Heri Bukinga              =  -0.12       92  |   -0.93 2568 |   +0.80  783 |  -10.92 2572 |  Omaha
1714  Will Lovings-Watts        =  -0.12      290  |   +0.83  856 |   -0.95 2616 |   -9.87 2479 |  Chicago St.
1715  Kanye Clary               =  -0.12      102  |   -0.41 2079 |   +0.29 1317 |   +2.70 1328 |  Oklahoma St.
1716  Colt Langdon              =  -0.13      127  |   +0.10 1581 |   -0.23 1877 |   +2.85 1315 |  Marshall
1717  Christian Nitu            =  -0.13      171  |   -0.28 1957 |   +0.15 1467 |   +3.98 1223 |  McNeese
1718  Malik Abdullahi           =  -0.13      216  |   -0.37 2039 |   +0.25 1359 |   -0.61 1620 |  Princeton
1719  Kendrick De Luna          =  -0.13      165  |   -0.60 2274 |   +0.47 1108 |   -0.70 1624 |  Cal St. Fullerton
1720  Owen Mackay               =  -0.13      286  |   -0.04 1729 |   -0.09 1736 |   -6.28 2164 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Mason Jones               =  -0.13      259  |   -1.48 2924 |   +1.34  401 |   -5.60 2098 |  Ball St.
1722  Mitchell Taylor           =  -0.13      214  |   -1.11 2706 |   +0.98  637 |   -3.18 1867 |  South Carolina St.
1723  Andrew Ball               =  -0.14      164  |   +0.41 1266 |   -0.54 2229 |   +1.80 1407 |  Richmond
1724  Kordrick Turner           =  -0.14      208  |   -0.61 2283 |   +0.47 1106 |   -7.28 2252 |  Northwestern St.
1725  Anquan Boldin Jr.         =  -0.14      207  |   +0.21 1464 |   -0.35 2019 |   -8.71 2380 |  Stonehill
1726  Khani Rooths              =  -0.14      260  |   -0.92 2554 |   +0.77  806 |   +7.57  914 |  Oklahoma
1727  KK Robinson               =  -0.14      132  |   -0.24 1924 |   +0.10 1523 |   -7.29 2256 |  New Mexico St.
1728  Cole Crissman             =  -0.14       95  |   -0.76 2421 |   +0.61  950 |   -2.53 1802 |  Ga. Southern
1729  Josh Ahayere              =  -0.14      277  |   +0.75  923 |   -0.90 2563 |   -4.57 2007 |  Colgate
1730  Kota Suttle Jr.           =  -0.15      118  |   -0.14 1813 |   -0.01 1652 |   -2.30 1778 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Carlos Varela             =  -0.15      247  |   -1.15 2735 |   +1.01  615 |   -7.13 2233 |  UMBC
1732  Keyon Kensie Jr.          =  -0.15      111  |   -0.18 1863 |   +0.03 1608 |   +3.33 1274 |  Nevada
1733  Zati Loubaki              =  -0.15      109  |   -0.70 2361 |   +0.55 1022 |   +2.92 1303 |  Utah
1734  Anthony Ruffolo           =  -0.15      384  |   +0.23 1446 |   -0.38 2049 |   -1.01 1651 |  Charleston So.
1735  Justin Johnson            =  -0.15      293  |   -1.04 2651 |   +0.88  720 |  -10.53 2532 |  LIU
1736  Owen Kelly                =  -0.15      290  |   -0.28 1961 |   +0.13 1491 |   -2.63 1815 |  Lafayette
1737  Ty'Reek Coleman           =  -0.16      169  |   +0.08 1608 |   -0.23 1885 |  +10.36  705 |  Iowa
1738  Rashund Washington Jr     =  -0.16      281  |   -0.15 1822 |   -0.01 1658 |   +4.68 1151 |  UIC
1739  Jack Browder              =  -0.16      152  |   +0.59 1072 |   -0.75 2435 |   -3.06 1855 |  Campbell
1740  Amaree Abram              =  -0.16      311  |   -1.11 2709 |   +0.95  656 |   -3.22 1872 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Collin O'Connor           =  -0.16      123  |   -0.03 1711 |   -0.13 1791 |   +1.70 1416 |  Stony Brook
1742  Perry Smith Jr.           =  -0.16       98  |   -0.16 1837 |   -0.00 1648 |   -2.89 1833 |  Delaware St.
1743  Julius Halaifonua         =  -0.16      265  |   +0.70  971 |   -0.86 2534 |   +9.50  760 |  Oklahoma St.
1744  Sash Gavalyugov           =  -0.16      228  |   +0.48 1179 |   -0.65 2331 |   +4.28 1191 |  Santa Clara
1745  Trashaun Combs-Pierce     =  -0.17      109  |   -0.79 2442 |   +0.63  938 |   -4.06 1959 |  Louisiana Tech
1746  Carter Evanson            =  -0.17      301  |   +0.01 1679 |   -0.18 1837 |   -1.34 1683 |  North Dakota
1747  KC Ibekwe                 =  -0.17      172  |   -0.86 2504 |   +0.69  895 |   -2.57 1807 |  Portland St.
1748  RJ Greer                  =  -0.17      140  |   +0.70  970 |   -0.88 2546 |   -3.72 1927 |  UNC Greensboro
1749  James O'Donnell           =  -0.17      179  |   -0.50 2172 |   +0.32 1268 |   -3.56 1907 |  Portland
1750  Kyle Waltz                =  -0.18      190  |   +0.35 1316 |   -0.53 2214 |   +1.58 1427 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Tyler Wagner              =  -0.18      196  |   -0.38 2047 |   +0.20 1414 |   -2.84 1828 |  North Dakota
1752  Junjie Wang               =  -0.18      284  |   -1.04 2659 |   +0.86  738 |   -1.35 1687 |  Massachusetts
1753  Jaylen Colon              =  -0.18      326  |   +0.31 1351 |   -0.49 2176 |   -0.47 1607 |  App State
1754  Jaden Johnson             =  -0.18      256  |   +1.32  514 |   -1.50 2974 |   -2.56 1806 |  La Salle
1755  Cameron Ward              =  -0.18      207  |   +0.32 1346 |   -0.50 2181 |   +8.68  828 |  Michigan St.
1756  Bol Dengdit               =  -0.18      230  |   -0.60 2276 |   +0.42 1154 |   +2.78 1318 |  Hawaii
1757  Jefferson McLamb          =  -0.19      218  |   -0.04 1727 |   -0.14 1800 |   -3.71 1923 |  Charleston So.
1758  Marcus Jackson            =  -0.19      154  |   -0.55 2226 |   +0.36 1224 |  -10.15 2500 |  Mercyhurst
1759  Brenden Moss              =  -0.19      131  |   -0.42 2084 |   +0.23 1384 |   -1.59 1708 |  Kent St.
1760  Julian Adigun             =  -0.19       92  |   -0.18 1865 |   -0.01 1656 |  -10.47 2527 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  EJ Walker                 =  -0.19      210  |   +0.61 1057 |   -0.80 2476 |   +1.69 1417 |  Western Ky.
1762  Youssouf Traore           =  -0.19      167  |   +0.94  759 |   -1.13 2756 |   +4.78 1138 |  UTEP
1763  MJ Thomas                 =  -0.19      153  |   +0.03 1646 |   -0.23 1876 |   -2.23 1768 |  UNLV
1764  Myles Walker              =  -0.19      109  |   -0.43 2103 |   +0.24 1366 |   +1.85 1404 |  Nevada
1765  Josiah Lawson             =  -0.19      224  |   -0.41 2073 |   +0.21 1403 |   +0.73 1501 |  Howard
1766  Leroy Kelly IV            =  -0.20      273  |   -1.28 2808 |   +1.08  557 |   -2.80 1825 |  Tarleton St.
1767  Phat Phat Brooks          =  -0.20      321  |   +0.52 1139 |   -0.72 2396 |   -7.04 2224 |  Central Mich.
1768  CJ Jones                  =  -0.20      335  |   -1.35 2848 |   +1.15  507 |   +1.66 1419 |  Pacific
1769  Anthony Robinson          =  -0.20      241  |   +1.05  671 |   -1.25 2824 |   +3.07 1291 |  Pepperdine
1770  AJ Abrams                 =  -0.20      221  |   -0.48 2151 |   +0.28 1325 |  -22.26 3085 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Jeremiah Jenkins          =  -0.20      342  |   -0.17 1848 |   -0.03 1676 |   -1.68 1718 |  Brown
1772  Declan Wucherpfennig      =  -0.20      288  |   -1.49 2930 |   +1.29  430 |   +3.44 1268 |  Fairfield
1773  Josh Harris               =  -0.20      276  |   +0.71  965 |   -0.91 2576 |   +1.11 1464 |  Fla. Atlantic
1774  Brandon Ivery             =  -0.20      113  |   -0.69 2357 |   +0.49 1084 |   -1.71 1723 |  N.C. A&T
1775  Eli Wilborn               =  -0.20      182  |   -1.61 2996 |   +1.41  367 |   -4.64 2012 |  Merrimack
1776  Justin Moore              =  -0.21      321  |   -0.31 1986 |   +0.10 1521 |   -6.77 2202 |  Hofstra
1777  Tey Barbour               =  -0.21      265  |   +0.14 1541 |   -0.34 2004 |   -7.75 2297 |  Harvard
1778  Trevor Manhertz           =  -0.21      129  |   +0.62 1050 |   -0.83 2494 |  +11.51  617 |  Indiana
1779  Victor Yimga Moukouri     =  -0.21      138  |   +0.15 1535 |   -0.35 2023 |   -4.58 2008 |  Abilene Christian
1780  Sasha Savkov              =  -0.21      329  |   -0.53 2210 |   +0.32 1275 |   +1.63 1424 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Kelvin Amoako             =  -0.21      246  |   -0.14 1812 |   -0.07 1726 |   -5.73 2117 |  Youngstown St.
1782  Tyler Lundblade           =  -0.22      218  |   -0.88 2525 |   +0.67  914 |   +6.24 1004 |  Tennessee
1783  Nikola Janicic            =  -0.22      190  |   -0.97 2601 |   +0.75  831 |   +0.65 1507 |  UT Martin
1784  Jalen Langsy              =  -0.22      340  |   +0.46 1217 |   -0.67 2357 |   -1.40 1693 |  South Alabama
1785  Erwann Bussing            =  -0.22      157  |   -0.61 2286 |   +0.40 1178 |   -5.36 2070 |  UAlbany
1786  Amire Robinson            =  -0.22      104  |   +0.01 1682 |   -0.23 1882 |   -7.19 2240 |  Oral Roberts
1787  Noah Williams             =  -0.22      159  |   -1.35 2847 |   +1.12  522 |   -4.55 2005 |  Bradley
1788  Josh Jones                =  -0.22      224  |   -0.61 2282 |   +0.39 1195 |   -0.86 1636 |  North Dakota
1789  Evan Mahaffey             =  -0.22      237  |   -0.60 2269 |   +0.37 1210 |   +5.08 1110 |  Akron
1790  Nehemiah Lawrence         =  -0.23      106  |   -0.92 2565 |   +0.70  885 |  -12.77 2696 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Freddie Dilione V         =  -0.23      228  |   -2.02 3113 |   +1.80  181 |   +7.69  905 |  Georgia
1792  Luka Skoric               =  -0.23      142  |   -0.94 2587 |   +0.72  868 |   +6.49  985 |  San Diego St.
1793  Amir Lindsey              =  -0.23      284  |   -0.14 1817 |   -0.09 1738 |   +4.91 1127 |  Fordham
1794  Carmelo Adkins            =  -0.23      301  |   -0.15 1830 |   -0.08 1735 |   +1.86 1403 |  Rice
1795  Mynor Strong              =  -0.24      416  |   -0.33 2007 |   +0.10 1525 |   -1.97 1741 |  Toledo
1796  Markus Maxwell-Grimes     =  -0.24      117  |   +0.42 1253 |   -0.66 2341 |  -10.67 2544 |  Mercyhurst
1797  Ryan Lafferty             =  -0.24      153  |   -0.47 2148 |   +0.24 1370 |   -3.55 1906 |  Idaho
1798  Gavin Lowe                =  -0.24      328  |   +0.26 1404 |   -0.50 2191 |  -11.56 2609 |  Weber St.
1799  Leo Ricketts              =  -0.24      246  |   -0.15 1826 |   -0.09 1746 |   -9.26 2424 |  Loyola Maryland
1800  Stevie Elam               =  -0.24      245  |   +0.24 1426 |   -0.49 2168 |   +1.27 1450 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Marcus Whitlock           =  -0.24      245  |   +0.69  986 |   -0.94 2595 |   -2.51 1799 |  Middle Tenn.
1802  Luka Toews                =  -0.24      204  |   -0.74 2394 |   +0.49 1079 |   +4.45 1171 |  Furman
1803  Chase Cormier             =  -0.24      221  |   -0.63 2299 |   +0.38 1202 |   -5.98 2144 |  The Citadel
1804  Colton Watson             =  -0.25       91  |   -0.35 2017 |   +0.10 1514 |   -3.50 1900 |  Lehigh
1805  Emondrek Erkins-Ford      =  -0.25      190  |   -0.16 1838 |   -0.09 1742 |   -0.09 1582 |  Western Ky.
1806  Mayar Wol                 =  -0.25      111  |   -0.95 2592 |   +0.70  880 |   +7.42  926 |  Seton Hall
1807  Joe Sayler                =  -0.25      300  |   +0.67 1011 |   -0.92 2584 |   +3.52 1263 |  South Dakota St.
1808  Daniel Rouzan             =  -0.25      137  |   +0.71  959 |   -0.97 2629 |  -14.13 2784 |  Bethune-Cookman
1809  Hayden Johns              =  -0.25      190  |   -0.51 2185 |   +0.26 1350 |   -5.84 2132 |  Vermont
1810  Felipe Patino             =  -0.26      195  |   -0.91 2546 |   +0.65  921 |   -8.19 2340 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Noah Mendy                =  -0.26      250  |   +0.24 1433 |   -0.49 2175 |   -0.11 1583 |  FIU
1812  Chance Puryear            =  -0.26      233  |   +0.19 1488 |   -0.45 2129 |   -4.11 1965 |  Indiana St.
1813  Kyrone Alexander          =  -0.26      376  |   -0.25 1928 |   -0.01 1659 |   +1.10 1467 |  Boston U.
1814  Mikhail Pocknett          =  -0.26      237  |   +0.29 1373 |   -0.55 2236 |  -13.06 2715 |  Gardner-Webb
1815  Karter Knox               =  -0.26      315  |   +0.34 1322 |   -0.60 2296 |   +1.49 1433 |  Louisville
1816  Josiah Johnson            =  -0.26      192  |   -0.73 2389 |   +0.47 1111 |   +1.24 1454 |  UC Irvine
1817  Louis Hutchinson          =  -0.26      156  |   -0.41 2072 |   +0.14 1471 |  -14.32 2794 |  West Ga.
1818  Jordan Ellerbee           =  -0.26      210  |   -0.75 2404 |   +0.48 1095 |   +5.03 1115 |  Butler
1819  Filip Brankovic           =  -0.27      125  |   -0.96 2594 |   +0.69  891 |   +9.91  742 |  High Point
1820  Jaiden Martin             =  -0.27      195  |   +0.46 1214 |   -0.72 2399 |   +0.45 1532 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Tayeshaun Smith           =  -0.27      143  |   -0.52 2197 |   +0.26 1347 |   -8.87 2395 |  Western Caro.
1822  Rodrigo Farias            =  -0.27      127  |   -0.29 1967 |   +0.02 1616 |   -6.93 2217 |  West Florida
1823  TJ Coulter                =  -0.27      145  |   +0.21 1465 |   -0.48 2158 |   +5.58 1067 |  Nevada
1824  Pape N'Diaye              =  -0.27      122  |   -1.02 2642 |   +0.75  832 |   -4.61 2010 |  Kansas St.
1825  Greg Jones                =  -0.27      239  |   +0.39 1284 |   -0.65 2340 |   -2.74 1823 |  American
1826  Cameron Hiatt             =  -0.27      231  |   +0.68 1000 |   -0.95 2608 |   -4.66 2016 |  Dartmouth
1827  Malik Ferguson            =  -0.27      181  |   -0.43 2100 |   +0.16 1460 |  -19.61 3009 |  Southern U.
1828  Amar Hot                  =  -0.28      102  |   +0.47 1200 |   -0.74 2418 |  -11.46 2606 |  East Texas A&M
1829  Quante Berry              =  -0.28      279  |   +0.57 1086 |   -0.84 2509 |   +4.76 1143 |  Lamar University
1830  Jordan Marsh              =  -0.28      180  |   -0.15 1827 |   -0.13 1787 |   -0.71 1626 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Tan Yildizoglu            =  -0.28      278  |   -0.50 2180 |   +0.23 1386 |   +4.18 1199 |  Siena
1832  MJ Williams               =  -0.29      335  |   +1.13  619 |   -1.42 2935 |   -2.59 1811 |  Longwood
1833  Josh Ward                 =  -0.29      309  |   +0.33 1331 |   -0.62 2306 |   -1.48 1699 |  Cal St. Fullerton
1834  David Thomas              =  -0.29      374  |   +0.69  981 |   -0.99 2644 |   +1.40 1438 |  Georgia St.
1835  Sammie Yeanay             =  -0.29      223  |   -0.51 2189 |   +0.22 1389 |   +6.20 1009 |  California
1836  Jaylen Washington         =  -0.29      274  |   -0.85 2494 |   +0.55 1014 |   +3.66 1250 |  Western Mich.
1837  Jaylen Jones              =  -0.29      184  |   +1.07  655 |   -1.36 2902 |  -12.18 2655 |  Bethune-Cookman
1838  Ricky Liburd              =  -0.29      224  |   -0.12 1790 |   -0.18 1836 |   +2.96 1300 |  Michigan
1839  Shareef Jackson           =  -0.30      254  |   -0.55 2227 |   +0.25 1357 |   -3.07 1859 |  Lafayette
1840  Nathan Kirk               =  -0.30      183  |   +0.52 1140 |   -0.82 2490 |   -0.43 1601 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Luke Susko                =  -0.30      190  |   +0.22 1451 |   -0.52 2210 |   +3.20 1280 |  Southern Ill.
1842  Colin Hardrick            =  -0.30      189  |   +0.55 1102 |   -0.85 2523 |   -0.39 1598 |  NIU
1843  Almar Atlason             =  -0.30      249  |   +0.90  806 |   -1.20 2789 |   +1.73 1414 |  Miami (OH)
1844  JaVaughn Hannah           =  -0.30      302  |   +0.62 1049 |   -0.93 2591 |   +4.18 1201 |  San Jose St.
1845  Kedrick Curtis            =  -0.30      339  |   +1.43  448 |   -1.74 3058 |   -3.44 1894 |  Sacred Heart
1846  Jacoby Hill               =  -0.31      248  |   -0.76 2416 |   +0.45 1123 |   +3.72 1247 |  Kennesaw St.
1847  Mathieu Grujicic          =  -0.31      282  |   -0.41 2071 |   +0.10 1522 |   -5.71 2114 |  Radford
1848  Tony Duckett              =  -0.31      234  |   -0.05 1736 |   -0.26 1909 |   -4.13 1968 |  UC Riverside
1849  Larry Johnson             =  -0.31      267  |   +0.79  889 |   -1.10 2740 |   +3.99 1222 |  McNeese
1850  Easton Reagan             =  -0.31      209  |   -1.27 2801 |   +0.95  657 |   -3.25 1874 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Myles Blackley            =  -0.32      236  |   -0.68 2343 |   +0.36 1220 |   -4.61 2011 |  New Hampshire
1852  Kenyata Carbon            =  -0.32      169  |   +0.23 1444 |   -0.55 2231 |   -4.81 2021 |  Morehead St.
1853  Alexander Leeth           =  -0.32      140  |   -0.89 2531 |   +0.57  999 |   -1.38 1692 |  Rice
1854  Jotham Nweke              =  -0.32      127  |   +0.17 1502 |   -0.49 2172 |   +1.50 1432 |  Old Dominion
1855  Jay Tyler                 =  -0.32      224  |   -0.41 2083 |   +0.10 1530 |   +0.54 1515 |  Louisiana Tech
1856  Jackson Paveletzke        =  -0.32      306  |   +0.26 1405 |   -0.58 2271 |   +2.51 1340 |  Ohio
1857  Aeneas Alexander          =  -0.32      233  |   -0.47 2149 |   +0.15 1463 |   +1.28 1447 |  North Texas
1858  Cade Kelderman            =  -0.32      390  |   +0.39 1278 |   -0.71 2390 |   -3.05 1854 |  South Dakota
1859  Tate McCubbin             =  -0.33      178  |   +1.34  500 |   -1.66 3036 |   -6.07 2148 |  UNI
1860  Aliou Maiga               =  -0.33      108  |   -0.05 1738 |   -0.27 1931 |   +4.41 1175 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Ruey Ruey                 =  -0.33      251  |   -0.37 2031 |   +0.04 1586 |   -2.52 1801 |  Niagara
1862  Amar Amkou                =  -0.33      211  |   -1.44 2893 |   +1.11  534 |   +0.24 1558 |  North Texas
1863  Chris Mubiru              =  -0.33      255  |   +0.89  809 |   -1.22 2803 |   +3.53 1260 |  Houston Christian
1864  KJ Martin Jr.             =  -0.33      217  |   +0.52 1145 |   -0.85 2518 |   +3.63 1251 |  San Jose St.
1865  Simeon Wilcher            =  -0.33      177  |   -0.41 2075 |   +0.08 1546 |   +6.35  992 |  Seton Hall
1866  Mikey Williams            =  -0.33      138  |   -1.74 3036 |   +1.41  365 |   -8.89 2398 |  Sacramento St.
1867  Deshaun Jackson Jr.       =  -0.33      280  |   -0.82 2469 |   +0.48 1089 |   -4.56 2006 |  South Carolina St.
1868  Dayan Nessah              =  -0.33      221  |   -0.34 2011 |   +0.01 1629 |   +2.80 1317 |  Loyola Chicago
1869  Tiernan Stynes            =  -0.33      245  |   +1.01  702 |   -1.34 2886 |   -0.91 1643 |  Cal St. Fullerton
1870  Ryan Sabol                =  -0.33       89  |   -0.12 1794 |   -0.21 1864 |   +8.51  839 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Noah Otshudi              =  -0.34      377  |   -0.71 2376 |   +0.37 1209 |   +3.08 1290 |  Marshall
1872  Isaiah Wilks              =  -0.34      126  |   -1.10 2698 |   +0.76  823 |   -9.43 2442 |  Louisiana
1873  Terron Garrett            =  -0.34      226  |   +0.35 1308 |   -0.69 2380 |   +2.73 1322 |  Valparaiso
1874  Trevor Polite             =  -0.34      147  |   +1.50  407 |   -1.84 3094 |   -2.20 1764 |  NIU
1875  Luca Ace-Nasteski         =  -0.34      142  |   -1.14 2726 |   +0.80  784 |   -8.80 2389 |  Harvard
1876  Trent Sisley              =  -0.34      100  |   +0.30 1358 |   -0.65 2330 |  +11.21  640 |  Indiana
1877  Kareem Watson             =  -0.34      231  |   -0.37 2035 |   +0.03 1610 |  -14.89 2822 |  Wagner
1878  Jake Davis                =  -0.35      154  |   -1.30 2825 |   +0.95  660 |   -8.79 2387 |  Cal Poly
1879  Lucas Lueth               =  -0.35      306  |   +0.29 1379 |   -0.64 2318 |   -0.45 1604 |  Penn
1880  Musa Sagnia               =  -0.35      123  |   -0.55 2224 |   +0.20 1418 |   +6.52  982 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Osmar Garcia-Araujo       =  -0.35      128  |   -0.39 2053 |   +0.04 1597 |   -1.75 1727 |  Liberty
1882  JoJo Wallace              =  -0.35      200  |   -0.01 1697 |   -0.35 2009 |   -2.12 1759 |  Sacred Heart
1883  Justin Houser             =  -0.36      191  |   -0.62 2287 |   +0.26 1344 |   -3.89 1943 |  FGCU
1884  Preston Vandermyde        =  -0.36      145  |   +0.20 1480 |   -0.56 2239 |  -10.76 2553 |  Utah Tech
1885  Roger Fabrega Urpina      =  -0.36      333  |   +0.33 1334 |   -0.69 2373 |   +0.89 1481 |  Fresno St.
1886  BB.WASHINGTON             =  -0.36      148  |   +0.14 1536 |   -0.50 2187 |   -1.14 1662 |  FGCU
1887  Zack Parks                =  -0.36      260  |   -0.30 1985 |   -0.06 1703 |   -2.02 1749 |  North Dakota
1888  Alex Harper               =  -0.36      167  |   +0.27 1401 |   -0.63 2315 |   -2.46 1797 |  Charleston So.
1889  Osiris Grady              =  -0.36      204  |   -0.96 2596 |   +0.59  970 |   -9.42 2441 |  Sacramento St.
1890  Emanuel Richards          =  -0.37      238  |   -0.47 2143 |   +0.10 1519 |   +1.18 1460 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Erik Taylor               =  -0.37      224  |   +0.09 1597 |   -0.46 2135 |   -5.90 2136 |  Presbyterian
1892  Michelangelo Oberti       =  -0.37      266  |   +0.98  723 |   -1.35 2893 |   +0.03 1571 |  Boston U.
1893  Joe Hurlburt              =  -0.37      247  |   +0.52 1136 |   -0.89 2557 |   -5.75 2121 |  The Citadel
1894  Zaxton King               =  -0.37      154  |   -1.46 2908 |   +1.08  555 |   -0.01 1577 |  Illinois St.
1895  Mathis Courbon            =  -0.37      121  |   -0.59 2265 |   +0.22 1400 |  +10.24  713 |  Murray St.
1896  Brandon Hall              =  -0.38       99  |   +0.20 1482 |   -0.57 2265 |   +2.54 1338 |  Duquesne
1897  Keyshawn Mitchell         =  -0.38      311  |   -0.37 2032 |   -0.01 1653 |   -2.06 1753 |  Iona
1898  Michael Eley              =  -0.38      221  |   -1.00 2625 |   +0.62  947 |  -18.14 2959 |  Prairie View
1899  Ty Robinson               =  -0.38      250  |   -0.18 1867 |   -0.20 1859 |   -6.27 2162 |  Central Ark.
1900  Trey Patterson            =  -0.38      202  |   -0.07 1759 |   -0.31 1968 |   -7.91 2310 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Peyton Smith              =  -0.38      234  |   -0.65 2316 |   +0.26 1342 |   -0.17 1588 |  Fairfield
1902  Quinn Gibson              =  -0.39      208  |   +0.86  829 |   -1.25 2826 |   +0.35 1547 |  Cornell
1903  Jack Karasinski           =  -0.39      265  |   +0.30 1365 |   -0.69 2371 |   -2.43 1794 |  Northwestern
1904  Jovan Jester Jr.          =  -0.39      220  |   -0.21 1902 |   -0.18 1834 |   +0.50 1519 |  UC Irvine
1905  Dezdrick Lindsay          =  -0.39      156  |   +0.20 1477 |   -0.59 2281 |   -5.54 2088 |  Kansas St.
1906  Kylan Howze               =  -0.39      215  |   -0.78 2436 |   +0.39 1184 |   +1.56 1430 |  Old Dominion
1907  Parker Seithel            =  -0.39      117  |   -0.43 2099 |   +0.04 1601 |   -7.54 2277 |  Lindenwood
1908  Armonii Benjamin          =  -0.39       95  |   -0.46 2134 |   +0.07 1559 |  -22.71 3093 |  Southern U.
1909  Tim Hall Jr.              =  -0.39      114  |   -0.92 2555 |   +0.52 1050 |   -9.42 2440 |  West Florida
1910  Danny Delgardo III        =  -0.40      291  |   -0.49 2161 |   +0.09 1532 |   -1.11 1660 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Carl Daughtery Jr.        =  -0.40      222  |   -0.29 1966 |   -0.11 1758 |   -0.65 1622 |  Kansas City
1912  Binael Basil              =  -0.40      147  |   -0.95 2593 |   +0.56 1008 |   -8.68 2377 |  A&M-Corpus Christi
1913  Jake West                 =  -0.40      372  |   +0.65 1024 |   -1.05 2692 |   -3.66 1920 |  Northwestern
1914  Gus Yalden                =  -0.40      128  |   +0.13 1550 |   -0.53 2216 |   -2.20 1763 |  Vermont
1915  Amari McCottry            =  -0.40      309  |   -1.18 2750 |   +0.78  805 |   +5.04 1113 |  Saint Louis
1916  Noah Pagotto              =  -0.40      351  |   -0.53 2199 |   +0.13 1490 |   -4.66 2014 |  Northern Ky.
1917  CJ Happy                  =  -0.40      122  |   -0.63 2302 |   +0.23 1385 |   -1.70 1720 |  Princeton
1918  Jaden Alexander           =  -0.40      295  |   +0.20 1469 |   -0.60 2297 |   +1.06 1471 |  CSU Bakersfield
1919  Angelo Ciaravino          =  -0.40      348  |   -0.35 2016 |   -0.06 1701 |   -1.61 1712 |  Northwestern
1920  Samuel Mbingazo           =  -0.40      132  |   -0.15 1829 |   -0.25 1902 |  -12.77 2698 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Eli Pippins               =  -0.41      279  |   -0.63 2304 |   +0.22 1396 |  -21.92 3080 |  Mississippi Val.
1922  Andrew Urosevic           =  -0.41       91  |   -0.38 2042 |   -0.03 1678 |   -4.91 2037 |  Lehigh
1923  TJ Robinson               =  -0.41      242  |   -0.07 1753 |   -0.35 2008 |   -2.86 1829 |  Longwood
1924  Jah Hatchett              =  -0.41      302  |   -0.59 2267 |   +0.18 1434 |   +0.14 1563 |  Fairfield
1925  AJ Casey                  =  -0.41      127  |   -0.46 2137 |   +0.05 1582 |   +0.36 1545 |  Evansville
1926  Myles Mayfield            =  -0.41      329  |   -0.00 1695 |   -0.41 2083 |   -6.93 2218 |  UNC Asheville
1927  Nikas Stuknys             =  -0.42      186  |   +0.35 1317 |   -0.76 2443 |   -1.70 1719 |  UT Martin
1928  Nick Jefferson            =  -0.42      285  |   +0.03 1649 |   -0.45 2132 |   -7.21 2241 |  Hofstra
1929  Jeremiah Evans            =  -0.42      108  |   -0.99 2618 |   +0.57  997 |   -9.48 2444 |  Louisiana
1930  Amari Jedkins             =  -0.42      105  |   -0.49 2171 |   +0.07 1549 |  -10.67 2546 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Aiden Derkack             =  -0.42      346  |   -0.55 2221 |   +0.13 1493 |   +3.07 1292 |  Dayton
1932  Cheick Sylla              =  -0.42      108  |   -0.33 2002 |   -0.10 1748 |   -3.34 1884 |  Massachusetts
1933  Terrell Wright            =  -0.42      172  |   -0.61 2284 |   +0.19 1427 |   -6.30 2165 |  UTRGV
1934  Jackson Kiss              =  -0.42      187  |   -0.93 2570 |   +0.50 1066 |   -2.32 1780 |  UNLV
1935  Krystian Lewis            =  -0.43      386  |   +0.22 1457 |   -0.64 2328 |   +0.45 1531 |  Tulane
1936  Alex Dupre                =  -0.43       95  |   -0.00 1694 |   -0.43 2103 |   +0.80 1492 |  Utah Tech
1937  Joshua Osayanrhion        =  -0.43      142  |   -0.48 2155 |   +0.05 1574 |   -7.37 2264 |  Queens (NC)
1938  Robbie Long III           =  -0.43      159  |   -0.56 2243 |   +0.13 1485 |   -7.53 2276 |  Loyola Maryland
1939  Ethan Kizer               =  -0.43      105  |   -0.09 1777 |   -0.35 2006 |   -2.42 1791 |  South Dakota
1940  Felipe Minzer             =  -0.43      283  |   -1.29 2816 |   +0.85  747 |   -7.23 2245 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Ousseynou Sambe           =  -0.43      149  |   -0.64 2313 |   +0.21 1412 |   -2.54 1804 |  UT Martin
1942  Ahmad Henderson II        =  -0.44      201  |   -1.16 2743 |   +0.72  858 |   +3.58 1255 |  UIC
1943  Cutter Sisk               =  -0.44      158  |   +0.65 1031 |   -1.09 2720 |   -7.58 2281 |  Wofford
1944  Jordan Stiemke            =  -0.44      342  |   +0.12 1567 |   -0.56 2241 |   -4.66 2015 |  Jacksonville St.
1945  Chandler Jackson          =  -0.44      298  |   +0.84  847 |   -1.29 2855 |  -12.51 2680 |  Milwaukee
1946  Ogbe Uagboe               =  -0.44      167  |   -0.45 2122 |   +0.00 1639 |   -8.07 2326 |  Cleveland St.
1947  Aleksander Pachucki       =  -0.45      398  |   +0.01 1675 |   -0.46 2138 |  -10.77 2556 |  Bucknell
1948  Hassan Washington         =  -0.45      175  |   -0.51 2182 |   +0.06 1567 |   -6.56 2185 |  Grambling
1949  Cameron Williams          =  -0.45      141  |   +0.47 1201 |   -0.91 2581 |   -2.99 1845 |  Kent St.
1950  Souleymane Sylla          =  -0.45       92  |   -0.66 2321 |   +0.21 1411 |  -23.47 3106 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Trey Beamer               =  -0.45      338  |   -0.40 2068 |   -0.05 1687 |   -1.06 1655 |  FIU
1952  Leif Moeller              =  -0.45      225  |   -0.36 2025 |   -0.09 1739 |   +3.21 1279 |  UTEP
1953  Adante’ Holiman           =  -0.45      274  |   +1.03  685 |   -1.48 2963 |   +1.09 1468 |  Old Dominion
1954  Cbo Newton                =  -0.45      104  |   -0.39 2050 |   -0.07 1719 |   -7.25 2249 |  Tennessee Tech
1955  DJ Hubbard                =  -0.45      315  |   -1.09 2694 |   +0.64  930 |   -2.19 1762 |  Charleston So.
1956  Jacob Beccles             =  -0.46      210  |   -0.53 2201 |   +0.07 1550 |   +2.11 1374 |  Cornell
1957  Samuel Dada               =  -0.46      156  |   +0.54 1118 |   -1.00 2652 |   -8.99 2404 |  Western Caro.
1958  Taj Walters               =  -0.46      187  |   +0.77  907 |   -1.23 2809 |   -6.17 2152 |  Little Rock
1959  Max Alexander             =  -0.46      271  |   +0.69  987 |   -1.15 2765 |   +2.81 1316 |  Houston Christian
1960  Isaiah Walter             =  -0.46      313  |   +0.22 1453 |   -0.68 2368 |   -2.10 1756 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Louis Bond                =  -0.46      398  |   +1.08  652 |   -1.54 2988 |   -2.95 1839 |  Northeastern
1962  CADE.TYSON                =  -0.47      116  |   +0.35 1318 |   -0.81 2484 |   -2.32 1779 |  Minnesota
1963  Isak Homelius             =  -0.47      186  |   +0.64 1037 |   -1.11 2745 |  -10.14 2498 |  Eastern Wash.
1964  Grant Best                =  -0.47      315  |   -0.58 2258 |   +0.11 1503 |   -2.59 1810 |  Air Force
1965  Elliot Tulip              =  -0.48      108  |   -0.04 1721 |   -0.44 2126 |   -3.07 1857 |  Southern Miss.
1966  Turk Brown                =  -0.48      248  |   +0.87  827 |   -1.35 2889 |   -3.00 1848 |  FGCU
1967  Mason Blazer              =  -0.48      191  |   +0.30 1369 |   -0.78 2458 |   -1.16 1665 |  FIU
1968  Spence Wewe               =  -0.48      138  |   -0.23 1916 |   -0.25 1901 |  -10.26 2514 |  Hofstra
1969  Darnez Slater             =  -0.49      130  |   -0.93 2574 |   +0.45 1129 |   -8.32 2349 |  Montana St.
1970  Roberts Blums             =  -0.49      133  |   +0.68  999 |   -1.17 2773 |   -3.87 1941 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Deng Deng                 =  -0.49      117  |   -0.71 2371 |   +0.21 1402 |   -5.45 2079 |  Utah Valley
1972  Will Feagles              =  -0.49      132  |   +0.51 1160 |   -1.00 2655 |   -3.42 1888 |  William & Mary
1973  Jaden Jackson             =  -0.50      388  |   +0.47 1193 |   -0.97 2627 |   +1.65 1420 |  Georgia St.
1974  Jerimiyah Smith           =  -0.50      120  |   -0.44 2110 |   -0.06 1708 |   -5.68 2112 |  UT Arlington
1975  Abdoulaye Fall            =  -0.50      186  |   -1.51 2942 |   +1.01  610 |   -7.29 2255 |  UAlbany
1976  Isaiah Rogers             =  -0.50      140  |   -0.52 2192 |   +0.01 1625 |   +5.42 1081 |  Stanford
1977  Lincoln Goodwin           =  -0.51      313  |   +1.27  542 |   -1.78 3067 |   +1.92 1398 |  Kansas City
1978  Matai Baptiste            =  -0.51      191  |   +0.52 1146 |   -1.03 2674 |   -0.52 1612 |  Boston U.
1979  Segun Ezekiel Obe         =  -0.51       98  |   +0.72  956 |   -1.22 2804 |  -20.01 3022 |  Rider
1980  Ryan Williams             =  -0.51      116  |   +0.43 1241 |   -0.94 2596 |   -8.18 2339 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Michael Montano           =  -0.51      112  |   -0.20 1892 |   -0.31 1964 |  -11.92 2641 |  Southern Miss.
1982  Elijah Perkins            =  -0.52      158  |   -0.74 2397 |   +0.22 1391 |   -7.35 2262 |  Saint Peter's
1983  Chad Moodie               =  -0.52      231  |   -0.00 1690 |   -0.52 2202 |   -2.08 1755 |  App State
1984  Derek Goodman             =  -0.52      297  |   +0.79  887 |   -1.31 2869 |   -9.89 2482 |  Mercer
1985  Jamar Livingston          =  -0.52      125  |   -1.51 2940 |   +0.99  626 |   -7.41 2267 |  Youngstown St.
1986  Jaden Winston             =  -0.52      200  |   -0.21 1895 |   -0.31 1967 |   +3.56 1259 |  Pacific
1987  EESHER.SINGH.SARAI        =  -0.52      175  |   +0.53 1127 |   -1.05 2697 |  -13.54 2744 |  Winthrop
1988  Melian Martinez           =  -0.52      111  |   -0.66 2330 |   +0.14 1470 |  -17.29 2931 |  Bethune-Cookman
1989  Terry Coner Jr.           =  -0.52      338  |   -0.17 1851 |   -0.35 2020 |   -4.06 1957 |  California Baptist
1990  Samuel Nosakhare          =  -0.52      246  |   +0.13 1556 |   -0.65 2333 |  -12.48 2676 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  T'Johnn Brown             =  -0.52      110  |   -0.33 2008 |   -0.19 1843 |   -7.68 2290 |  UTRGV
1992  Dennis Johnson III        =  -0.52      263  |   +0.81  875 |   -1.33 2880 |   -3.86 1940 |  Portland St.
1993  Stephen Williams          =  -0.53      271  |   +0.60 1068 |   -1.12 2753 |   -1.61 1710 |  South Alabama
1994  Sir Mohammed              =  -0.53       90  |   -0.69 2355 |   +0.16 1452 |   -6.68 2198 |  Penn
1995  Jarred Hall               =  -0.53      144  |   +0.48 1185 |   -1.00 2656 |   -3.23 1873 |  Middle Tenn.
1996  Shey Eberwein             =  -0.53      194  |   -0.17 1854 |   -0.36 2029 |   -7.51 2274 |  UTSA
1997  Colby Duggan              =  -0.53      243  |   -0.83 2478 |   +0.30 1307 |   +6.25 1002 |  Boston College
1998  Iliam Fevry               =  -0.53      194  |   +0.21 1468 |   -0.74 2414 |   -3.25 1875 |  South Dakota
1999  Josiah Dotzler            =  -0.53      312  |   +0.00 1684 |   -0.54 2224 |   -3.54 1904 |  South Dakota
2000  Alexander Daushvili       =  -0.54      216  |   -0.86 2506 |   +0.32 1266 |   -1.56 1705 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  McCaden Adams             =  -0.54      335  |   +0.26 1409 |   -0.80 2471 |   -6.93 2216 |  Long Beach St.
2002  Keegan Harvey             =  -0.54      302  |   -1.40 2877 |   +0.86  741 |   -7.55 2279 |  Bryant
2003  Jyi Dawkins               =  -0.54      122  |   -0.19 1878 |   -0.35 2014 |   -7.93 2312 |  Wofford
2004  Gabriel Ferreira          =  -0.54      146  |   -1.36 2856 |   +0.82  769 |  -10.19 2506 |  Radford
2005  Ayden Johnson             =  -0.54      325  |   -0.06 1744 |   -0.48 2163 |   -5.81 2126 |  Merrimack
2006  Jaylin Craine             =  -0.54      115  |   -0.42 2094 |   -0.12 1777 |  -26.73 3155 |  Alcorn
2007  Gasper Skorjanc           =  -0.54      247  |   -1.68 3014 |   +1.14  517 |   -8.88 2397 |  East Texas A&M
2008  Tyler McKinley            =  -0.54      131  |   -0.31 1990 |   -0.23 1884 |   +3.18 1282 |  Charlotte
2009  TJ Crumble                =  -0.54      148  |   -0.95 2590 |   +0.41 1166 |   +0.28 1553 |  North Texas
2010  Yaniel Rivera             =  -0.55      239  |   -0.58 2257 |   +0.03 1604 |   -5.43 2075 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Kaden Cooper              =  -0.55      187  |   -0.39 2059 |   -0.15 1810 |   -0.00 1575 |  East Carolina
2012  Ivan Juric                =  -0.55      327  |   +0.20 1470 |   -0.75 2438 |   +0.68 1503 |  Penn St.
2013  Aaron Womack III          =  -0.55      246  |   -0.18 1872 |   -0.37 2036 |  -12.49 2678 |  Milwaukee
2014  Sawyer Dotson             =  -0.55      163  |   -0.31 1987 |   -0.25 1894 |  -11.05 2583 |  Lipscomb
2015  Ilja Kurucs               =  -0.56       94  |   -0.02 1710 |   -0.53 2221 |   -3.07 1858 |  Georgia Tech
2016  Seth Joba                 =  -0.56      222  |   +0.82  869 |   -1.38 2910 |   -3.92 1945 |  Idaho
2017  Bryce Ford                =  -0.56      116  |   +0.63 1046 |   -1.19 2786 |   +6.47  986 |  Arizona St.
2018  Connor Dow                =  -0.56      182  |   +0.01 1678 |   -0.57 2264 |   -6.63 2192 |  Oral Roberts
2019  Duce Paschal              =  -0.56      176  |   -1.00 2627 |   +0.44 1141 |   -4.54 2003 |  Indiana St.
2020  Nehemiah Reedus           =  -0.56      107  |   -1.03 2650 |   +0.47 1107 |   -9.71 2461 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Quincy Wadley             =  -0.56      124  |   +0.86  828 |   -1.43 2939 |   +5.13 1106 |  Oklahoma
2022  Amir Danforth             =  -0.57       90  |   +0.93  772 |   -1.50 2975 |   -9.71 2462 |  North Dakota St.
2023  Tyler Mason               =  -0.57      299  |   -1.36 2854 |   +0.79  794 |  -14.85 2820 |  N.C. Central
2024  Isaiah Langham            =  -0.57      200  |   +0.04 1643 |   -0.61 2298 |   -3.59 1911 |  Brown
2025  Neil Summers              =  -0.57       95  |   +0.60 1066 |   -1.17 2776 |   +4.83 1134 |  Wyoming
2026  Bryce Cofield             =  -0.57      247  |   -1.00 2630 |   +0.43 1148 |   +0.37 1543 |  CSU Bakersfield
2027  Dean Hogans               =  -0.57      138  |   -0.29 1970 |   -0.28 1937 |   -3.54 1903 |  American
2028  TJ Johnson                =  -0.57      296  |   -0.25 1933 |   -0.32 1973 |   -0.97 1647 |  VMI
2029  Trey Lewis                =  -0.57      273  |   +0.15 1523 |   -0.73 2403 |   -7.15 2236 |  Ball St.
2030  Mier Panoam               =  -0.57      328  |   +0.70  969 |   -1.28 2847 |   -4.26 1983 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Carter Hopoi              =  -0.58      264  |   -0.65 2318 |   +0.08 1548 |   +2.72 1323 |  Valparaiso
2032  Quinn Costello            =  -0.58      248  |   +0.59 1070 |   -1.17 2774 |   +1.37 1442 |  Michigan
2033  Malik Messina-Moore       =  -0.58      300  |   +0.51 1161 |   -1.09 2718 |   -0.85 1635 |  Illinois St.
2034  Matt Mbole                =  -0.58       99  |   -1.21 2772 |   +0.63  934 |   -2.01 1747 |  UAB
2035  Melakih Cunningham        =  -0.58      200  |   +0.31 1348 |   -0.89 2555 |   -7.15 2237 |  Missouri St.
2036  Lucas Hobin               =  -0.58      308  |   +0.47 1198 |   -1.05 2691 |   -2.43 1793 |  Air Force
2037  AJ Rodriguez              =  -0.58      167  |   -1.02 2641 |   +0.44 1136 |  -19.41 3002 |  Wagner
2038  Aidan Able                =  -0.58      344  |   -1.40 2875 |   +0.82  771 |   -8.86 2391 |  UMBC
2039  Japhet Moupadele          =  -0.59      197  |   -0.73 2387 |   +0.14 1472 |   -7.76 2301 |  Youngstown St.
2040  Dre Kindell               =  -0.59      336  |   +0.85  839 |   -1.44 2945 |   +0.58 1510 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Austin Goode              =  -0.59      203  |   -0.56 2238 |   -0.03 1673 |  -10.77 2557 |  Cal Poly
2042  Landon Williams           =  -0.59      221  |   +0.43 1243 |   -1.02 2671 |   -5.49 2080 |  Dartmouth
2043  Hudson Franz              =  -0.59      338  |   -0.79 2440 |   +0.20 1421 |   -6.86 2211 |  Maine
2044  Dwayne Pierce             =  -0.59      321  |   +0.22 1454 |   -0.81 2486 |   -7.48 2270 |  Grambling
2045  Quinton Perkins II        =  -0.60      323  |   -0.17 1856 |   -0.43 2105 |   -9.19 2415 |  Mercer
2046  Eli Greenberg             =  -0.60      196  |   -1.07 2676 |   +0.47 1110 |  -10.62 2540 |  Stonehill
2047  Bryson Cokley             =  -0.60      267  |   +0.52 1148 |   -1.12 2748 |   -5.54 2087 |  Elon
2048  Logan Woods               =  -0.61      345  |   +0.56 1098 |   -1.16 2769 |   -4.16 1973 |  Niagara
2049  Amani Lyles               =  -0.61      117  |   -1.06 2670 |   +0.45 1120 |   +6.86  965 |  Cincinnati
2050  Kwame Evans Jr.           =  -0.61      227  |   -1.19 2761 |   +0.59  979 |   +2.46 1344 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Eric Chatfield Jr         =  -0.61      178  |   +0.11 1573 |   -0.72 2394 |   -9.17 2413 |  Bryant
2052  Tate Laczkowski           =  -0.61      257  |   -0.92 2561 |   +0.31 1284 |   -4.52 1999 |  Army West Point
2053  Isaiah Carroll            =  -0.61      100  |   -0.74 2399 |   +0.13 1488 |   -5.98 2143 |  Penn
2054  Jayden Williams           =  -0.61      179  |   -0.21 1898 |   -0.40 2074 |   -3.94 1946 |  Ga. Southern
2055  Holden Pierre-Louis       =  -0.61       93  |   -0.99 2619 |   +0.38 1204 |  -10.34 2522 |  Quinnipiac
2056  Carson Johnson            =  -0.61      418  |   -0.28 1963 |   -0.33 1986 |   -5.59 2094 |  Denver
2057  Trevor Roe                =  -0.61      347  |   -0.53 2209 |   -0.08 1734 |  -10.26 2515 |  Le Moyne
2058  DJ Dudley                 =  -0.62      249  |   -1.39 2868 |   +0.77  807 |   -8.04 2324 |  New Mexico St.
2059  Bryson Wheatfall          =  -0.62       94  |   -0.72 2384 |   +0.10 1509 |  -12.32 2668 |  A&M-Corpus Christi
2060  Truman Claytor IV         =  -0.62      450  |   -1.02 2643 |   +0.40 1175 |   -2.60 1814 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Liam Koelsch              =  -0.62      133  |   +0.29 1380 |   -0.91 2577 |   -5.81 2127 |  Northeastern
2062  Julian Greer              =  -0.63       92  |   -0.06 1749 |   -0.56 2251 |  -25.95 3146 |  Southern U.
2063  Clen David Jacob Moore    =  -0.63      177  |   +0.55 1106 |   -1.18 2783 |   -6.68 2199 |  Merrimack
2064  Ben Brown                 =  -0.63      158  |   -1.22 2775 |   +0.59  978 |   -0.50 1611 |  Dartmouth
2065  Jadin Collins-Roberts     =  -0.63      274  |   -1.39 2873 |   +0.76  824 |   -2.60 1812 |  Marist
2066  Samuel Obenjo             =  -0.63      242  |   -0.84 2486 |   +0.20 1415 |  -11.23 2593 |  Robert Morris
2067  LoLo Rudolph              =  -0.63      131  |   -0.20 1887 |   -0.43 2114 |  -10.71 2549 |  Montana
2068  Makhai Valentine          =  -0.63      248  |   -0.42 2093 |   -0.21 1867 |   +8.54  837 |  George Mason
2069  Semetri (TT) Carr         =  -0.64      217  |   +0.15 1531 |   -0.78 2462 |   +3.57 1256 |  California
2070  Ante Beljan               =  -0.64      142  |   +0.31 1350 |   -0.95 2609 |   -6.35 2172 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Samuel Hincapie           =  -0.64      317  |   -0.30 1978 |   -0.34 2000 |   -2.96 1840 |  North Dakota
2072  Tyler Kropp               =  -0.64      200  |   -1.47 2918 |   +0.83  760 |   -5.58 2091 |  Washington St.
2073  Gavin Headings            =  -0.64      127  |   +0.23 1441 |   -0.87 2540 |  -10.12 2494 |  Cleveland St.
2074  EJ Ryans                  =  -0.64      286  |   +0.56 1094 |   -1.20 2793 |   +2.33 1353 |  South Dakota St.
2075  Eric Acker                =  -0.65      375  |   -0.54 2215 |   -0.11 1761 |   -6.08 2149 |  Northern Ky.
2076  Trent Middleton Jr.       =  -0.65      169  |   -1.00 2632 |   +0.36 1227 |   -5.68 2110 |  Louisiana
2077  Edouard Benoit            =  -0.65      216  |   +0.36 1298 |   -1.01 2666 |   -1.35 1688 |  Lehigh
2078  Jahvin Carter             =  -0.65      344  |   -0.26 1944 |   -0.39 2061 |   -2.97 1842 |  Middle Tenn.
2079  Chase DeGraffenried       =  -0.65      209  |   -0.79 2441 |   +0.14 1475 |  -10.95 2574 |  Southern Utah
2080  Christian Jones           =  -0.65      170  |   -1.12 2710 |   +0.46 1115 |   -7.53 2275 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Jacob Taylor              =  -0.66      340  |   -1.02 2645 |   +0.37 1213 |   -2.47 1798 |  Charleston So.
2082  Marshal Destremau         =  -0.66       97  |   -1.01 2633 |   +0.35 1237 |  -16.45 2898 |  West Ga.
2083  Daemon Ely                =  -0.66      129  |   -0.75 2411 |   +0.09 1535 |   -5.26 2064 |  North Dakota
2084  Ayuba Bryant Jr.          =  -0.66      257  |   -0.68 2346 |   +0.02 1617 |   -5.51 2084 |  North Florida
2085  Steven Reynolds III       =  -0.66      198  |   -1.06 2673 |   +0.40 1171 |   -5.87 2134 |  California Baptist
2086  Alex Godley               =  -0.66      214  |   +0.44 1233 |   -1.10 2735 |   -7.11 2231 |  West Florida
2087  Christian Gibson          =  -0.67      283  |   +1.18  598 |   -1.84 3091 |   -7.49 2273 |  Utah Tech
2088  Jason Singleton           =  -0.67      207  |   +0.07 1614 |   -0.74 2411 |   -8.55 2363 |  Harvard
2089  Chris Uwayo Jr            =  -0.67      127  |   -0.87 2519 |   +0.20 1416 |   -5.68 2109 |  UTRGV
2090  Luca Soroa Schaller       =  -0.67      385  |   +0.02 1662 |   -0.70 2383 |  -10.92 2571 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Caleb Smith               =  -0.67      109  |   -0.51 2186 |   -0.17 1818 |   -5.12 2052 |  CSUN
2092  Alex Egbuonu              =  -0.68      102  |   +0.06 1621 |   -0.74 2413 |   +8.89  810 |  Marquette
2093  Timo George               =  -0.68      240  |   -0.46 2135 |   -0.22 1872 |   -7.21 2242 |  Portland
2094  Randall Pettus II         =  -0.68      311  |   -0.16 1845 |   -0.52 2203 |   -6.12 2150 |  Elon
2095  Kenyon Aguino             =  -0.68      104  |   -0.92 2562 |   +0.24 1367 |  -13.04 2713 |  Montana
2096  Jack Collins              =  -0.68      355  |   -1.28 2807 |   +0.59  969 |  -10.48 2528 |  Monmouth
2097  Noah Treadwell            =  -0.69      236  |   -0.99 2615 |   +0.30 1301 |   -6.27 2161 |  South Carolina St.
2098  Paul Jones III            =  -0.69      226  |   -0.79 2445 |   +0.11 1506 |   +0.78 1495 |  James Madison
2099  Malek Gomma               =  -0.69      140  |   -0.42 2089 |   -0.27 1924 |   -1.43 1696 |  Utah
2100  Ryan Curry                =  -0.69      361  |   +0.17 1506 |   -0.86 2525 |   -4.17 1974 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Romari Robinson           =  -0.69      111  |   -0.32 1995 |   -0.38 2046 |  -11.54 2608 |  Sacramento St.
2102  Novak Manojlovic          =  -0.70      119  |   -0.63 2306 |   -0.07 1722 |   -9.76 2465 |  Manhattan
2103  Sebastian Akins           =  -0.70      232  |   -0.91 2544 |   +0.21 1409 |   -4.47 1996 |  Washington St.
2104  Evan Ramsey               =  -0.70      195  |   -0.30 1975 |   -0.41 2078 |   -7.56 2280 |  Wofford
2105  Levi Valdo                =  -0.70      161  |   -0.18 1871 |   -0.52 2205 |  -10.29 2518 |  UNI
2106  Chris Morgan              =  -0.70      179  |   -0.33 2004 |   -0.37 2040 |   -6.56 2186 |  Purdue Fort Wayne
2107  Max Garcia-Plata          =  -0.70      110  |   -0.67 2340 |   -0.03 1671 |  -18.56 2977 |  UIW
2108  Brian Amuneke             =  -0.70      321  |   +1.18  595 |   -1.89 3108 |   -0.58 1617 |  Fresno St.
2109  Dom Aekins                =  -0.70      330  |   -0.30 1984 |   -0.40 2073 |   -6.89 2213 |  Youngstown St.
2110  Yoda Oke                  =  -0.70      249  |   +1.04  679 |   -1.74 3060 |   -7.31 2257 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Brannon Martinsen         =  -0.70      116  |   -1.49 2932 |   +0.79  796 |   +0.65 1506 |  San Diego
2112  Kole Hanson               =  -0.70      235  |   -0.88 2524 |   +0.18 1438 |  -10.72 2550 |  Holy Cross
2113  Tyler Rolison             =  -0.71      364  |   +0.23 1447 |   -0.93 2593 |  -11.72 2623 |  Southeastern La.
2114  Xavier Booker             =  -0.71      174  |   +0.04 1632 |   -0.76 2441 |   +4.31 1190 |  UCLA
2115  Ethan Griffin             =  -0.71      112  |   -0.85 2496 |   +0.14 1479 |  -23.98 3114 |  Alcorn
2116  Isaac Dye                 =  -0.72      231  |   +0.90  797 |   -1.62 3013 |   -5.39 2074 |  Abilene Christian
2117  Peter Kramer              =  -0.72      116  |   +0.37 1297 |   -1.09 2719 |   -3.20 1869 |  Lehigh
2118  Izaiah Day                =  -0.72      148  |   +0.45 1219 |   -1.17 2777 |  -12.19 2657 |  Morehead St.
2119  Duane Thompson            =  -0.72      252  |   -0.16 1834 |   -0.57 2256 |   -8.09 2329 |  Bryant
2120  KiJan Robinson            =  -0.72      119  |   -1.11 2702 |   +0.38 1197 |   -4.69 2018 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Jayson Peterson           =  -0.72      202  |   -1.13 2718 |   +0.41 1159 |   -7.14 2234 |  UTSA
2122  Clayton Jewell            =  -0.72       93  |   -0.43 2098 |   -0.30 1956 |  -13.87 2769 |  Southeast Mo. St.
2123  Edwin Daniel              =  -0.72       99  |   -1.49 2931 |   +0.77  815 |   -1.63 1714 |  SFA
2124  Jayden Teat               =  -0.73      265  |   -0.37 2033 |   -0.36 2027 |  -10.69 2548 |  Le Moyne
2125  Peyton Heiss              =  -0.73      237  |   -0.66 2331 |   -0.07 1716 |   -2.88 1832 |  IU Indy
2126  Jacob Zhu                 =  -0.73      167  |   +0.27 1392 |   -1.00 2658 |   -9.76 2469 |  Western Caro.
2127  Markus Pastorcic-Straun   =  -0.74      166  |   -0.01 1703 |   -0.72 2398 |   -3.67 1921 |  IU Indy
2128  Fredy-Salam Sylla         =  -0.74      199  |   -0.57 2245 |   -0.17 1825 |   -7.99 2317 |  Southern Ind.
2129  Franck Emmou              =  -0.74      246  |   -0.36 2026 |   -0.38 2042 |   -0.93 1644 |  Tarleton St.
2130  Isaiah Kerr               =  -0.74       95  |   +0.35 1310 |   -1.09 2722 |   -4.18 1976 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Vukasin Todorovic         =  -0.74       99  |   -1.19 2755 |   +0.45 1126 |   -6.44 2179 |  Niagara
2132  Jerry Guerrero            =  -0.74      137  |   +0.42 1247 |   -1.16 2771 |  -13.86 2766 |  Canisius
2133  Maurice Vassel            =  -0.74      132  |   -1.10 2700 |   +0.36 1219 |  -16.11 2881 |  N.C. Central
2134  Afan Trnka                =  -0.74      230  |   -1.07 2677 |   +0.33 1260 |   -9.05 2406 |  Southern Ind.
2135  Christian Green           =  -0.74      200  |   -0.36 2020 |   -0.38 2055 |   -1.67 1717 |  SFA
2136  Peyton White              =  -0.74      227  |   -0.00 1689 |   -0.74 2417 |   +4.26 1192 |  Nevada
2137  Kase Wynott               =  -0.74      308  |   +0.10 1590 |   -0.84 2502 |   -4.16 1972 |  Idaho
2138  Juan Cranford, Jr.        =  -0.74      175  |   +0.04 1644 |   -0.78 2454 |   -2.66 1817 |  Bowling Green
2139  Jordan Pickett            =  -0.74      260  |   -0.86 2499 |   +0.11 1502 |   -7.06 2225 |  SIUE
2140  Bukky Oboye               =  -0.74      190  |   +0.65 1025 |   -1.39 2919 |   +7.24  940 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Ross Candelino            =  -0.74      370  |   +0.30 1361 |   -1.05 2693 |   -0.80 1631 |  Fresno St.
2142  Adam Oumiddoch            =  -0.75      114  |   +0.33 1340 |   -1.07 2710 |   +3.26 1277 |  Villanova
2143  Dylan Faulkner            =  -0.75      313  |   +0.40 1275 |   -1.14 2761 |   +0.50 1521 |  Clemson
2144  Grant Stubblefield        =  -0.75      275  |   -0.69 2354 |   -0.06 1711 |   -9.31 2430 |  Omaha
2145  Latief Lorenzano-White    =  -0.75      292  |   -0.13 1799 |   -0.63 2312 |   -5.05 2047 |  Drexel
2146  Josiah LeGree             =  -0.75      160  |   +0.30 1368 |   -1.05 2695 |   -8.48 2359 |  UTSA
2147  Josiah Sabino             =  -0.75      368  |   -0.01 1701 |   -0.75 2428 |   -4.88 2028 |  Manhattan
2148  Travis Torain             =  -0.76      288  |   +0.52 1141 |   -1.28 2848 |   -8.47 2357 |  FDU
2149  KaiMani Murdock           =  -0.76      133  |   -1.51 2941 |   +0.75  836 |   -8.01 2319 |  Lafayette
2150  Isaiah Manning            =  -0.76      177  |   -1.04 2654 |   +0.28 1330 |   -9.68 2459 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Filip Radaković           =  -0.76      107  |   -0.66 2326 |   -0.10 1753 |   -2.86 1830 |  Lamar University
2152  Amare Hereford            =  -0.76      357  |   +0.31 1355 |   -1.07 2708 |  -13.10 2720 |  Milwaukee
2153  Adrian Shackleton         =  -0.76      198  |   -0.70 2366 |   -0.06 1712 |   -4.83 2023 |  Tarleton St.
2154  Ethan Simmon              =  -0.76      179  |   -1.85 3067 |   +1.08  559 |   +0.92 1478 |  Stony Brook
2155  Chancellor Perkins        =  -0.76      107  |   -0.44 2115 |   -0.32 1977 |  -11.20 2590 |  Grambling
2156  Donovan Rakotonanahary    =  -0.77      212  |   -0.39 2058 |   -0.37 2039 |   -6.91 2214 |  Northern Ky.
2157  Isaiah Sullivan           =  -0.77      284  |   +0.21 1467 |   -0.97 2635 |   -3.92 1944 |  Delaware St.
2158  Leopold Levillain         =  -0.77       91  |   -0.75 2412 |   -0.01 1661 |   -8.79 2386 |  New Mexico St.
2159  Camaren Sparrow           =  -0.77      322  |   -1.06 2665 |   +0.29 1312 |  -14.92 2825 |  Coppin St.
2160  ND Okafor                 =  -0.77      152  |   -1.24 2783 |   +0.47 1109 |   +4.20 1198 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Chase Konieczny           =  -0.77      335  |   +0.80  886 |   -1.56 2999 |   -3.31 1880 |  FGCU
2162  Martin Minarovjech        =  -0.77       93  |   -0.60 2275 |   -0.17 1821 |   -3.74 1931 |  Lamar University
2163  Cole McCormick            =  -0.77      212  |   +0.30 1363 |   -1.07 2707 |   -7.98 2316 |  Central Ark.
2164  Kellen Hampton            =  -0.77       93  |   +0.02 1661 |   -0.80 2473 |   -2.36 1785 |  Hawaii
2165  Bishop Boswell            =  -0.77      218  |   -0.66 2322 |   -0.12 1776 |   -0.71 1625 |  Maryland
2166  JJ Chaikovsky             =  -0.78      125  |   -0.27 1952 |   -0.50 2188 |   -9.21 2419 |  Long Beach St.
2167  Michael Parrotta          =  -0.78      131  |   -0.88 2526 |   +0.10 1511 |   -7.01 2222 |  Quinnipiac
2168  Lance Carr                =  -0.78      251  |   -1.64 3004 |   +0.87  734 |  -15.27 2840 |  ULM
2169  Etienne Strothers         =  -0.78      251  |   -0.92 2558 |   +0.14 1473 |   -9.24 2421 |  Hampton
2170  Ryder Bradley             =  -0.78      329  |   +0.45 1223 |   -1.23 2813 |  -15.34 2842 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Brandon Stores Jr.        =  -0.78      286  |   -1.32 2834 |   +0.53 1037 |  -11.57 2610 |  NJIT
2172  Vasileious Pourlidas      =  -0.78      196  |   +0.86  833 |   -1.64 3024 |   -2.94 1837 |  N.C. A&T
2173  Aaron Gutman              =  -0.78      265  |   -0.67 2335 |   -0.11 1768 |   -2.83 1827 |  Evansville
2174  Zyree Collins             =  -0.78      335  |   -1.00 2631 |   +0.22 1394 |   -7.75 2298 |  Austin Peay
2175  David Bolden              =  -0.78      453  |   -1.33 2839 |   +0.54 1027 |  -10.85 2565 |  NJIT
2176  Jaxon Richardson          =  -0.79      161  |   -0.15 1821 |   -0.64 2321 |   -1.82 1729 |  Alabama
2177  Ray Cuevas                =  -0.79      208  |   -2.18 3145 |   +1.39  372 |   -4.91 2034 |  Brown
2178  Isaiah Buckley            =  -0.79      121  |   -0.91 2552 |   +0.13 1492 |  -15.53 2851 |  N.C. Central
2179  Donovan Hunter            =  -0.79      174  |   -0.35 2019 |   -0.43 2115 |  -10.59 2535 |  Southern Ind.
2180  Dani Pounds               =  -0.79      171  |   -1.51 2939 |   +0.72  861 |   -9.27 2425 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  LJ Wells                  =  -0.79       97  |   -0.08 1769 |   -0.71 2389 |   -2.33 1781 |  Louisville
2182  Mike Williams III         =  -0.80      100  |   -0.93 2572 |   +0.14 1480 |   -0.42 1600 |  Tulsa
2183  Bo Aldridge               =  -0.80      272  |   +0.07 1617 |   -0.86 2533 |  -10.10 2493 |  East Texas A&M
2184  Cole Scherer              =  -0.80      243  |   -1.13 2717 |   +0.33 1255 |  -11.71 2621 |  Eastern Wash.
2185  George Natsvlishvili      =  -0.80      221  |   +0.28 1385 |   -1.08 2715 |   -9.51 2447 |  Winthrop
2186  Thomas Batties II         =  -0.80      289  |   -1.68 3016 |   +0.88  723 |   -9.27 2426 |  Harvard
2187  Davion Cunningham         =  -0.80      119  |   +0.11 1575 |   -0.91 2578 |  -10.63 2541 |  Morehead St.
2188  Ethan Sage                =  -0.80      203  |   -0.02 1707 |   -0.79 2465 |   -1.62 1713 |  Belmont
2189  Hassan Koureissi          =  -0.81      188  |   -1.70 3024 |   +0.90  712 |   +0.61 1508 |  Fordham
2190  Lureon Walker             =  -0.81      102  |   -0.99 2616 |   +0.18 1433 |  -13.73 2756 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Nick Coval                =  -0.81      111  |   -1.57 2973 |   +0.76  816 |   +2.55 1337 |  Davidson
2192  Mike Price                =  -0.81      302  |   +0.19 1485 |   -1.00 2653 |  -12.62 2687 |  Chicago St.
2193  De'Vion Lavergne          =  -0.81      257  |   -1.17 2744 |   +0.35 1228 |   -7.62 2285 |  Louisiana
2194  Justin Burns              =  -0.81      143  |   -0.51 2191 |   -0.30 1957 |   +0.43 1536 |  Drake
2195  Misha Bednostin           =  -0.82      110  |   -0.82 2473 |   +0.00 1642 |   -9.74 2463 |  Lafayette
2196  Carey Booth               =  -0.82      351  |   +0.25 1421 |   -1.06 2704 |   -0.33 1594 |  Colorado St.
2197  Shamiere Green            =  -0.82      269  |   -1.38 2865 |   +0.56 1002 |   -6.85 2210 |  Lindenwood
2198  Xavier Thomas             =  -0.82      272  |   -2.00 3108 |   +1.18  483 |   -9.26 2422 |  Saint Peter's
2199  Kilian Brockhoff          =  -0.83      128  |   -0.87 2512 |   +0.04 1595 |   -3.77 1933 |  Eastern Mich.
2200  Sherman Weatherspoon IV   =  -0.83      132  |   -1.15 2731 |   +0.32 1274 |   -3.94 1947 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Mateen Rafiq              =  -0.83      219  |   -0.23 1915 |   -0.60 2290 |   -0.63 1621 |  Cornell
2202  Anderson Diaz             =  -0.83      172  |   -0.50 2181 |   -0.33 1985 |   -2.60 1813 |  Alabama
2203  Chace Watley              =  -0.83      314  |   +0.17 1500 |   -1.00 2659 |   -7.33 2261 |  Wofford
2204  David Jevtic              =  -0.83      262  |   +0.47 1196 |   -1.30 2862 |   -8.90 2402 |  FDU
2205  Julius Clark              =  -0.84      122  |   -1.29 2817 |   +0.45 1121 |  -12.18 2654 |  North Ala.
2206  Mihailo Stijovic          =  -0.84       94  |   -1.39 2872 |   +0.55 1015 |  -19.86 3017 |  Florida A&M
2207  Rickey Bradley            =  -0.84      281  |   -0.79 2443 |   -0.05 1688 |   -1.73 1724 |  VMI
2208  Kayden Allen              =  -0.84      141  |   +0.36 1301 |   -1.20 2792 |   -1.83 1731 |  Georgia Tech
2209  Jake Blackburn            =  -0.84      115  |   -0.45 2127 |   -0.39 2066 |   -5.62 2102 |  Binghamton
2210  Bennett Basich            =  -0.84      165  |   -1.23 2781 |   +0.39 1190 |   -2.68 1818 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Ray Adams                 =  -0.84      118  |   +0.13 1545 |   -0.98 2639 |   +3.84 1239 |  Seattle U
2212  Elijah Hayeems            =  -0.84       92  |   -1.42 2881 |   +0.57  996 |   -8.45 2354 |  Bryant
2213  Justin Menard             =  -0.85      237  |   -0.14 1814 |   -0.71 2387 |   -1.20 1670 |  Colorado St.
2214  Deke Thompson             =  -0.85      271  |   -0.58 2251 |   -0.27 1925 |  -10.91 2570 |  Omaha
2215  Joseph Hunter             =  -0.85      134  |   -0.06 1746 |   -0.79 2467 |  -21.13 3056 |  Southern U.
2216  Patrick Tivnan Jr.        =  -0.85      147  |   -0.30 1983 |   -0.55 2232 |   -2.69 1819 |  Dartmouth
2217  Vuk Boskovic              =  -0.85      249  |   -1.94 3096 |   +1.09  553 |  -15.24 2837 |  Bethune-Cookman
2218  Alessandro Perotti        =  -0.85      189  |   -1.16 2737 |   +0.30 1293 |   -8.68 2376 |  USC Upstate
2219  Eli Rice                  =  -0.86       94  |   -0.52 2194 |   -0.34 1994 |  -11.83 2634 |  Middle Tenn.
2220  Kelvin Odih               =  -0.86      169  |   -0.53 2202 |   -0.33 1988 |   -0.36 1597 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Bobby Crawford Jr         =  -0.86      181  |   -0.39 2052 |   -0.47 2155 |   -6.61 2190 |  UTRGV
2222  Ore Odutayo               =  -0.86      287  |   -1.16 2738 |   +0.30 1308 |   -1.95 1739 |  Iona
2223  Mikhail Dulkay            =  -0.86      177  |   -1.37 2858 |   +0.50 1069 |   -9.35 2432 |  Louisiana
2224  Abdou Toure               =  -0.86      125  |   -0.22 1907 |   -0.64 2325 |   +8.48  841 |  Arkansas
2225  Jalen Haynes              =  -0.87      152  |   -0.25 1929 |   -0.62 2307 |   -0.11 1584 |  Dayton
2226  Jaden Newell              =  -0.87      116  |   +0.54 1121 |   -1.41 2927 |  -18.10 2958 |  Jacksonville
2227  KJ Torbert                =  -0.87       97  |   +0.89  817 |   -1.76 3062 |   -6.20 2154 |  Bowling Green
2228  Deuce Drake               =  -0.87      123  |   +0.51 1155 |   -1.38 2914 |   -5.66 2106 |  Temple
2229  Jaylen Robinson           =  -0.87      266  |   +0.16 1512 |   -1.04 2684 |   -3.61 1915 |  Sacred Heart
2230  Drew Harris               =  -0.87      286  |   -0.95 2588 |   +0.07 1551 |   -2.26 1773 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Kevin de Kovachich        =  -0.88      117  |   -0.70 2365 |   -0.18 1833 |   -6.48 2181 |  Middle Tenn.
2232  Kole Grandison            =  -0.88       91  |   -0.21 1901 |   -0.66 2349 |   +5.60 1062 |  Texas St.
2233  Sami Pissis               =  -0.88      258  |   +0.03 1654 |   -0.91 2575 |   -6.41 2177 |  Alabama A&M
2234  Trevor Best               =  -0.88      313  |   -0.83 2477 |   -0.05 1694 |   -1.41 1694 |  East Carolina
2235  Jack Whitbourn            =  -0.88      216  |   +0.10 1580 |   -0.98 2641 |   +1.42 1436 |  Fordham
2236  Deuce Jones               =  -0.88      322  |   +0.03 1650 |   -0.91 2579 |   -2.44 1795 |  UAB
2237  Brady Shoulders           =  -0.88      344  |   -0.26 1939 |   -0.62 2309 |   -9.96 2488 |  Mercer
2238  Robert Jennings           =  -0.88      132  |   -1.21 2773 |   +0.33 1256 |   +0.28 1554 |  Maryland
2239  Ian Imegwu                =  -0.89      110  |   -0.42 2085 |   -0.47 2153 |   -3.58 1909 |  Cornell
2240  Eze Wali                  =  -0.89      229  |   +0.01 1683 |   -0.89 2556 |   -6.52 2184 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Oswin Erhunmwunse         =  -0.89      150  |   -0.62 2296 |   -0.27 1915 |   +3.35 1272 |  Creighton
2242  Najimi George             =  -0.89      113  |   -0.50 2178 |   -0.39 2056 |   -7.27 2250 |  Samford
2243  Dalen Davis               =  -0.89      152  |   -1.51 2944 |   +0.62  941 |   -5.54 2089 |  Princeton
2244  Jackson Crawford          =  -0.89      312  |   -0.20 1884 |   -0.70 2384 |   -3.43 1889 |  Charleston So.
2245  Jose Roberto Tanchyn      =  -0.89      201  |   -1.39 2870 |   +0.50 1075 |   +0.60 1509 |  San Diego
2246  Regimantas Ciunys         =  -0.89      122  |   -1.49 2926 |   +0.59  973 |  -11.85 2636 |  UMBC
2247  Kosy Akametu              =  -0.89      124  |   -0.72 2383 |   -0.17 1827 |   -9.36 2434 |  Iona
2248  Jared Taylor              =  -0.89      173  |   -1.84 3065 |   +0.94  674 |  -12.97 2708 |  Nicholls
2249  Jordan Clark              =  -0.89      245  |   -1.44 2896 |   +0.55 1023 |  -11.77 2628 |  Montana
2250  Braden Housley            =  -0.90      242  |   -0.14 1810 |   -0.76 2444 |   -3.62 1917 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Hudson Ward               =  -0.91      236  |   +0.58 1074 |   -1.49 2967 |   -5.31 2067 |  Idaho
2252  Jaiden Haynes             =  -0.91      356  |   -0.52 2195 |   -0.39 2060 |   -6.69 2200 |  Youngstown St.
2253  Nehemiah Turner           =  -0.91      139  |   -0.80 2447 |   -0.11 1766 |  -13.51 2741 |  Jacksonville
2254  Delang Muon               =  -0.91      235  |   -0.64 2314 |   -0.27 1917 |   +2.47 1343 |  Arkansas St.
2255  Roi Behar                 =  -0.91      274  |   -1.07 2682 |   +0.16 1454 |   -8.77 2384 |  Bryant
2256  Donovan Oday              =  -0.91      306  |   +0.95  756 |   -1.86 3099 |   -5.29 2066 |  Troy
2257  Demari Williams           =  -0.91      107  |   +0.12 1566 |   -1.03 2678 |   -8.48 2358 |  UTSA
2258  Josh Ojianwuna            =  -0.92      114  |   +0.04 1637 |   -0.96 2617 |   +1.20 1458 |  Ohio St.
2259  Alessio Calamita          =  -0.92      155  |   -0.94 2585 |   +0.03 1613 |   -6.17 2153 |  Indiana St.
2260  Dylan Sanders             =  -0.92      209  |   -0.02 1706 |   -0.90 2572 |  -14.25 2789 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Alec Squires              =  -0.92      171  |   -0.32 2000 |   -0.59 2288 |   +1.12 1462 |  South Dakota St.
2262  Kyler D'Augustino         =  -0.92      129  |   -0.85 2498 |   -0.07 1714 |   -2.57 1808 |  Ohio
2263  Christopher Parker        =  -0.92      175  |   -1.99 3107 |   +1.07  572 |   -8.22 2346 |  South Carolina St.
2264  Sam Donald                =  -0.92      356  |   +0.65 1026 |   -1.57 3002 |   -8.13 2332 |  Bellarmine
2265  Ras Elijah Godbolt        =  -0.92      129  |   -1.25 2792 |   +0.33 1257 |  -12.45 2674 |  FDU
2266  Belal El Shakery          =  -0.93      135  |   +0.13 1549 |   -1.06 2700 |  -19.35 2998 |  Oakland
2267  Darius Carr               =  -0.93      122  |   -0.77 2429 |   -0.16 1816 |  -10.15 2502 |  UTRGV
2268  Gabrielius Jokubauskas    =  -0.93      162  |   +0.18 1497 |   -1.10 2741 |   -9.67 2456 |  Northern Ky.
2269  Delyle Williams           =  -0.93      195  |   -0.15 1828 |   -0.78 2452 |  -18.42 2970 |  Jackson St.
2270  Babacar Sane              =  -0.93      135  |   -0.28 1960 |   -0.65 2329 |   +5.40 1085 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Matheo Coffi              =  -0.93      339  |   -0.80 2449 |   -0.13 1790 |  -10.85 2566 |  NJIT
2272  Anthony Parker            =  -0.93      334  |   -1.16 2739 |   +0.23 1383 |   -5.70 2113 |  Delaware St.
2273  Curtis Stinson Jr.        =  -0.93      262  |   -1.32 2838 |   +0.39 1183 |  -11.04 2581 |  Cleveland St.
2274  Luke Flynn                =  -0.93      173  |   -0.07 1755 |   -0.87 2535 |  -12.27 2663 |  Wofford
2275  Pedro Santos              =  -0.93      244  |   -0.51 2183 |   -0.43 2106 |  -10.52 2531 |  UAlbany
2276  Darryl Simmons II         =  -0.94       99  |   -0.50 2173 |   -0.44 2124 |   +0.04 1569 |  Villanova
2277  Stefan Marjanovic         =  -0.94      122  |   -1.15 2727 |   +0.21 1410 |  -13.78 2760 |  Monmouth
2278  Kenneth Francis Jr.       =  -0.94      111  |   +0.34 1329 |   -1.28 2849 |   -5.96 2140 |  Brown
2279  Yohandry Ortiz            =  -0.94      147  |   +0.00 1688 |   -0.94 2599 |  -14.63 2810 |  LSU New Orleans
2280  David Wilson              =  -0.94      165  |   -0.67 2339 |   -0.27 1926 |   -9.64 2452 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Neo Avdalas               =  -0.94      100  |   -0.19 1881 |   -0.75 2436 |   +2.31 1356 |  North Carolina
2282  Malachi Johnson           =  -0.95      284  |   -0.60 2278 |   -0.34 2005 |  -11.97 2643 |  Idaho St.
2283  Sentinel Moore            =  -0.95      212  |   -0.80 2450 |   -0.15 1807 |   -6.63 2195 |  Campbell
2284  Colin Smith               =  -0.95      185  |   -1.24 2786 |   +0.29 1310 |   -5.63 2104 |  Northwestern
2285  TJ.COPE                   =  -0.95      211  |   -1.06 2669 |   +0.11 1505 |   -6.82 2206 |  Tarleton St.
2286  AJ Patterson              =  -0.95      145  |   -0.49 2163 |   -0.46 2143 |   -6.63 2194 |  Air Force
2287  Ben Tweedy                =  -0.96      227  |   -0.42 2096 |   -0.53 2219 |   -6.73 2201 |  Manhattan
2288  Rashaan Mbemba            =  -0.96      182  |   -0.39 2056 |   -0.56 2253 |   -3.52 1902 |  Colorado St.
2289  Augusto Cassia            =  -0.96      203  |   -1.85 3070 |   +0.89  715 |   +1.96 1389 |  UTEP
2290  Caden Diggs               =  -0.96      107  |   +0.27 1395 |   -1.23 2814 |  -10.84 2564 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  EJ Mosley                 =  -0.96      270  |   -0.13 1803 |   -0.83 2497 |   -5.68 2111 |  Purdue Fort Wayne
2292  Dionjahe Thomas           =  -0.96      116  |   -0.69 2351 |   -0.28 1932 |  -12.77 2699 |  Northwestern St.
2293  Isaac Taveras             =  -0.96      310  |   -1.95 3098 |   +0.99  631 |   -6.34 2171 |  Southern Miss.
2294  Vernon Collins Jr.        =  -0.97      127  |   -1.57 2974 |   +0.61  959 |  -12.61 2685 |  UNC Greensboro
2295  Mekhi Connor              =  -0.97      203  |   -1.29 2818 |   +0.32 1272 |  -15.96 2867 |  UIW
2296  Mambourou Mara            =  -0.97      197  |   -0.03 1713 |   -0.94 2601 |   +0.86 1484 |  Houston Christian
2297  Ian Smikle                =  -0.97      132  |   +0.34 1326 |   -1.31 2867 |  -11.61 2613 |  UNI
2298  Jordyn Kee                =  -0.97      114  |   -1.28 2809 |   +0.31 1291 |  -10.90 2569 |  Radford
2299  Matthew Hampton           =  -0.97      289  |   -0.41 2081 |   -0.56 2246 |   +1.62 1425 |  Chattanooga
2300  Cam Cole                  =  -0.97      274  |   -1.69 3022 |   +0.72  860 |   -9.50 2445 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Jaevian Alston            =  -0.97      108  |   -0.36 2021 |   -0.62 2304 |  -10.68 2547 |  Coastal Carolina
2302  Jalik Dunkley             =  -0.97      263  |   -0.68 2348 |   -0.29 1948 |  -10.19 2505 |  Robert Morris
2303  Casmir Chavis             =  -0.97      335  |   -1.92 3088 |   +0.94  675 |   -0.48 1609 |  North Texas
2304  David Simon               =  -0.98      138  |   -0.66 2325 |   -0.32 1975 |  -16.85 2916 |  West Ga.
2305  Karon Boyd                =  -0.98      339  |   -0.62 2292 |   -0.36 2025 |   -8.66 2372 |  Mercer
2306  AT Manyuon                =  -0.98      195  |   -1.14 2725 |   +0.16 1450 |  -21.37 3063 |  Jackson St.
2307  KJ Garris Jr              =  -0.98      237  |   -0.18 1859 |   -0.81 2480 |  -12.81 2700 |  Robert Morris
2308  Jovani Ruff               =  -0.98      140  |   -1.82 3057 |   +0.83  759 |   -1.17 1666 |  California
2309  Jaylan Ouwinga            =  -0.98      377  |   -0.54 2218 |   -0.44 2125 |   -3.59 1913 |  Toledo
2310  Kerrington Kiel           =  -0.98      297  |   -0.24 1922 |   -0.75 2429 |   -6.30 2167 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Ty Davis                  =  -0.98      241  |   +0.49 1172 |   -1.48 2961 |   -4.91 2035 |  Samford
2312  Dwayne Wimbley, Jr.       =  -0.99      333  |   -1.52 2946 |   +0.53 1040 |   -2.35 1784 |  Massachusetts
2313  Evan Haywood              =  -0.99      311  |   +0.42 1255 |   -1.41 2928 |   +0.89 1482 |  Pepperdine
2314  John Squire               =  -0.99      290  |   -0.59 2268 |   -0.40 2070 |   -5.12 2050 |  New Hampshire
2315  Alex Constanza            =  -0.99      164  |   +0.24 1432 |   -1.23 2811 |   -1.28 1677 |  Pepperdine
2316  Justin Payne              =  -0.99      107  |   -1.12 2712 |   +0.12 1495 |  -16.49 2900 |  Morehead St.
2317  Chiante Tramble           =  -0.99      108  |   +0.04 1636 |   -1.04 2681 |  -11.72 2622 |  Northern Colo.
2318  Mohamed Diakite           =  -1.00      328  |   +0.45 1222 |   -1.44 2951 |   -9.76 2466 |  East Texas A&M
2319  Colby Garland             =  -1.00      308  |   -0.56 2233 |   -0.44 2123 |   -1.94 1736 |  Georgia Tech
2320  Gabe Cupps                =  -1.00      233  |   -0.25 1934 |   -0.74 2421 |   +2.00 1383 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  JR Jacobs                 =  -1.00      274  |   -0.26 1938 |   -0.74 2416 |   -8.89 2399 |  FDU
2322  Bencao Vungo              =  -1.00      329  |   -0.89 2532 |   -0.11 1767 |  -17.87 2952 |  Texas Southern
2323  Todd Jones Jr.            =  -1.00      113  |   -0.58 2260 |   -0.42 2090 |   -9.19 2416 |  Louisiana
2324  Teshaun Steele            =  -1.00      311  |   -1.47 2915 |   +0.46 1114 |   -6.33 2170 |  New Haven
2325  Cameron Love              =  -1.00      136  |   +0.09 1598 |   -1.09 2727 |   -2.38 1789 |  Kansas City
2326  James Graham              =  -1.01      267  |   -0.67 2338 |   -0.34 1998 |   -6.88 2212 |  Alabama A&M
2327  Tristan Gross             =  -1.01      300  |   -1.21 2765 |   +0.20 1420 |   -7.60 2283 |  Radford
2328  Johann Pautsch            =  -1.01      153  |   -0.07 1757 |   -0.94 2603 |  -10.36 2524 |  Southern Ind.
2329  Peter Da Cruz             =  -1.01      155  |   -1.11 2701 |   +0.09 1533 |  -13.90 2772 |  Hampton
2330  Da'Mori Lytch             =  -1.01      168  |   -0.30 1979 |   -0.72 2392 |   -4.67 2017 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Jordan Brathwaite         =  -1.02      297  |   -0.86 2500 |   -0.16 1814 |   -8.63 2371 |  Yale
2332  Rickey Paulding III       =  -1.02      105  |   -0.86 2501 |   -0.16 1815 |  -11.04 2582 |  Drexel
2333  Jaquan Johnson            =  -1.02      183  |   -0.10 1781 |   -0.92 2586 |   +6.21 1008 |  Iowa St.
2334  Mason Watkins             =  -1.02      279  |   -1.59 2985 |   +0.57  998 |   -8.45 2355 |  North Florida
2335  Bobby Cannon              =  -1.02      191  |   -0.90 2540 |   -0.12 1783 |  -24.56 3123 |  Alcorn
2336  Jackson Furman            =  -1.02      272  |   -0.52 2198 |   -0.50 2178 |  -12.34 2670 |  Southeastern La.
2337  Tyler Mrus                =  -1.03      270  |   -0.13 1797 |   -0.90 2568 |   -6.97 2220 |  The Citadel
2338  Andrew Alia               =  -1.03      283  |   +0.21 1462 |   -1.24 2822 |   -1.33 1682 |  Drake
2339  Alex Bruskotter           =  -1.03      161  |   -1.12 2713 |   +0.08 1540 |  -14.16 2785 |  Cleveland St.
2340  RJ Taylor                 =  -1.03      275  |   +0.09 1599 |   -1.12 2749 |  -16.91 2919 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Khalon Hudson             =  -1.04      112  |   -0.62 2294 |   -0.42 2086 |  -12.48 2677 |  Presbyterian
2342  DJ Shine                  =  -1.04      275  |   -0.80 2448 |   -0.24 1888 |   -7.11 2232 |  West Florida
2343  Isaiah Kalala             =  -1.04      109  |   -1.43 2888 |   +0.39 1181 |   -9.18 2414 |  Longwood
2344  Nasir Mann                =  -1.04      483  |   +1.28  532 |   -2.32 3181 |   -5.49 2081 |  Queens (NC)
2345  Thomas Allard             =  -1.04      313  |   +0.51 1158 |   -1.55 2994 |   +1.74 1412 |  Penn St.
2346  Ismail Habib              =  -1.04      334  |   -0.73 2393 |   -0.31 1963 |  -16.06 2873 |  UIW
2347  SAM.SIMMONS               =  -1.04      116  |   -0.16 1839 |   -0.89 2551 |   -5.45 2077 |  Richmond
2348  Jaden Slaughter           =  -1.05      264  |   -0.29 1973 |   -0.75 2437 |   -5.81 2128 |  Sacred Heart
2349  Jacob Furphy              =  -1.05      119  |   -0.39 2060 |   -0.65 2337 |   +0.51 1517 |  Boston College
2350  Narit Chotikavanic        =  -1.05      254  |   -0.27 1948 |   -0.78 2457 |   -0.60 1619 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Dan Mukuna                =  -1.05      221  |   -0.85 2497 |   -0.20 1854 |   -9.64 2454 |  A&M-Corpus Christi
2352  Cam Gillus                =  -1.05      398  |   -1.93 3092 |   +0.88  726 |   -1.48 1698 |  Howard
2353  Junseok Yeo               =  -1.05      226  |   -1.82 3060 |   +0.77  808 |   +6.75  970 |  Seattle U
2354  Chris Komin               =  -1.05      312  |   +0.77  909 |   -1.82 3083 |  -10.76 2554 |  Northern Ariz.
2355  Carson Vis                =  -1.05      317  |   +0.15 1524 |   -1.21 2794 |   -8.71 2379 |  UNI
2356  Jayden Cooper             =  -1.05      186  |   -1.85 3069 |   +0.80  788 |   -4.52 1998 |  ETSU
2357  Kaidon Rayfield           =  -1.05      146  |   -1.29 2814 |   +0.23 1378 |  -12.29 2667 |  Northern Colo.
2358  Jamese Jordan             =  -1.06      149  |   -0.94 2583 |   -0.11 1765 |  -16.08 2876 |  Norfolk St.
2359  Drew Steffe               =  -1.06      300  |   -0.41 2076 |   -0.65 2332 |   -6.60 2189 |  Buffalo
2360  Niko Abusara              =  -1.06      183  |   +0.09 1602 |   -1.15 2762 |   -7.37 2265 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Jeremiah Quigley          =  -1.06      326  |   -0.49 2168 |   -0.57 2258 |   -3.98 1951 |  Binghamton
2362  Jayshayne Woodard         =  -1.06      116  |   -0.40 2066 |   -0.66 2343 |   -6.63 2193 |  East Carolina
2363  Cian Medley               =  -1.06      373  |   -0.74 2401 |   -0.32 1980 |   -1.51 1702 |  East Carolina
2364  Raúl Villar               =  -1.07      267  |   +0.07 1612 |   -1.14 2758 |   -7.22 2243 |  Elon
2365  Rashawn Inglemon          =  -1.07      383  |   +1.24  568 |   -2.30 3179 |   -4.83 2022 |  Campbell
2366  Andre Wright Jr.          =  -1.07      372  |   -0.40 2064 |   -0.67 2353 |   -5.61 2101 |  Campbell
2367  Eric Mejia                =  -1.07      126  |   -0.83 2484 |   -0.24 1886 |   -6.97 2219 |  Fairfield
2368  Tomas Valentiny           =  -1.07      113  |   -1.31 2828 |   +0.23 1375 |   -1.06 1654 |  Stony Brook
2369  Yesan Warren              =  -1.07      137  |   -1.16 2736 |   +0.08 1541 |   -9.37 2437 |  Southern Ind.
2370  Miles Mitchell            =  -1.08      106  |   -1.86 3075 |   +0.79  795 |  -16.62 2906 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Mac Wrecke                =  -1.08       90  |   -2.11 3136 |   +1.04  591 |  -14.49 2804 |  Green Bay
2372  Robert Davis Jr.          =  -1.08      261  |   +0.10 1591 |   -1.17 2775 |   -8.19 2341 |  Troy
2373  Ryan Bewley               =  -1.08      195  |   -1.09 2691 |   +0.01 1627 |  -14.78 2817 |  LIU
2374  Clayton Mpiana            =  -1.08      163  |   -0.62 2289 |   -0.46 2139 |  -14.91 2823 |  Montana
2375  Rich Barron               =  -1.08      151  |   -0.84 2489 |   -0.24 1891 |   -9.37 2435 |  Toledo
2376  Josh Townley-Thomas       =  -1.08      185  |   -0.53 2204 |   -0.55 2233 |   -6.78 2203 |  South Dakota
2377  Tarris Bouie              =  -1.08      100  |   -0.88 2523 |   -0.20 1856 |   -2.01 1746 |  Alabama
2378  Jae'Coby Osborne          =  -1.08      299  |   -0.86 2502 |   -0.22 1873 |   -7.89 2307 |  New Mexico St.
2379  Caleb Walker              =  -1.08      346  |   +0.01 1681 |   -1.09 2725 |   -3.71 1924 |  Air Force
2380  Cameron Brown             =  -1.08      128  |   -0.52 2193 |   -0.56 2252 |  -10.35 2523 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Lenni Kunzewitsch         =  -1.08      201  |   +0.92  786 |   -2.00 3136 |   -3.59 1912 |  South Alabama
2382  Declan Ryan               =  -1.08      134  |   -0.26 1946 |   -0.82 2488 |  -15.26 2839 |  Holy Cross
2383  Ethan Greenberg           =  -1.09      178  |   +0.37 1293 |   -1.46 2956 |   -5.73 2118 |  Air Force
2384  Noah Shelby               =  -1.09      278  |   +0.54 1116 |   -1.63 3019 |   -5.18 2057 |  UT Arlington
2385  Farouk Muntari            =  -1.09       94  |   -2.10 3133 |   +1.01  614 |   -8.68 2375 |  Delaware St.
2386  Gerlouis Tokody           =  -1.09      105  |   -1.31 2833 |   +0.22 1388 |  -26.07 3150 |  UMES
2387  Mathok Majok              =  -1.09      128  |   -0.49 2164 |   -0.60 2293 |   -9.22 2420 |  Charleston So.
2388  MJ Russell                =  -1.10      211  |   -0.62 2291 |   -0.48 2159 |   -2.39 1790 |  SFA
2389  Cooper Kesler             =  -1.10      325  |   -0.42 2086 |   -0.68 2361 |   -5.55 2090 |  Lafayette
2390  Ronald Jessamy            =  -1.10      150  |   -0.70 2370 |   -0.39 2067 |   +5.87 1035 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Chris Walker              =  -1.10      306  |   -1.05 2662 |   -0.05 1690 |  -15.00 2831 |  Norfolk St.
2392  Anthony Finkley           =  -1.10      267  |   -0.60 2270 |   -0.50 2186 |   -4.85 2025 |  La Salle
2393  Hunter Carter             =  -1.10      149  |   -0.60 2271 |   -0.50 2183 |  -13.61 2747 |  Nicholls
2394  David Simonovic           =  -1.10      202  |   +0.10 1576 |   -1.21 2800 |   -6.21 2156 |  Drexel
2395  Stef van Bussel           =  -1.11      212  |   -0.55 2229 |   -0.56 2244 |   -5.96 2141 |  South Dakota
2396  David Fuchs               =  -1.11      196  |   -0.78 2433 |   -0.33 1989 |   -3.29 1878 |  Clemson
2397  Seifeldin Hendawy         =  -1.11      336  |   -0.05 1739 |   -1.06 2703 |  -10.60 2539 |  Winthrop
2398  Jack Riley                =  -1.11      311  |   -0.76 2422 |   -0.35 2017 |  -10.57 2534 |  Western Ill.
2399  Jaelon Germany            =  -1.11      312  |   -1.09 2693 |   -0.02 1665 |  -10.89 2568 |  Holy Cross
2400  Vince Dawson III          =  -1.12      281  |   +0.32 1343 |   -1.44 2944 |  -10.22 2509 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Phoenix Gill              =  -1.12      214  |   -1.46 2907 |   +0.34 1247 |   -5.03 2045 |  Northwestern
2402  Jack Smiley               =  -1.12      263  |   -0.38 2046 |   -0.74 2420 |   -3.44 1893 |  Belmont
2403  RChaun King               =  -1.12      150  |   -0.81 2456 |   -0.32 1974 |  -24.33 3119 |  Southern U.
2404  Adrian Petkovic           =  -1.13      123  |   -1.01 2635 |   -0.12 1784 |   -6.80 2204 |  Drexel
2405  Eli DeLaurier             =  -1.13      160  |   -0.14 1811 |   -0.99 2648 |   -5.06 2049 |  East Carolina
2406  Dennis Evans              =  -1.13      167  |   -1.24 2784 |   +0.10 1512 |   +8.31  849 |  Oregon St.
2407  Treyvon Maddox            =  -1.13      129  |   -1.27 2804 |   +0.13 1481 |   -1.91 1733 |  UNCW
2408  Charles Barnes            =  -1.14      196  |   -0.51 2187 |   -0.63 2313 |  -10.52 2530 |  UNC Greensboro
2409  Jasiah Cannady            =  -1.14      291  |   -1.59 2988 |   +0.45 1128 |   -3.71 1925 |  UMass Lowell
2410  Tim Walker                =  -1.14      210  |   -1.53 2957 |   +0.39 1186 |   -7.63 2288 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Will Davies               =  -1.14      387  |   +1.04  677 |   -2.18 3165 |   -4.89 2031 |  Vermont
2412  TRE.BLASSINGAME           =  -1.15      186  |   -0.78 2431 |   -0.37 2038 |   -9.67 2458 |  William & Mary
2413  Thomas Zorbas             =  -1.15      121  |   -0.84 2492 |   -0.31 1966 |  -13.10 2719 |  Oral Roberts
2414  Saxton Simley             =  -1.15      162  |   -0.82 2470 |   -0.33 1990 |   -4.92 2040 |  N.C. A&T
2415  Kayden Fish               =  -1.15      124  |   -0.08 1774 |   -1.07 2705 |   -5.95 2139 |  Belmont
2416  Caleb Zhu                 =  -1.15      135  |   -1.19 2756 |   +0.04 1599 |   -9.28 2428 |  Elon
2417  Rashaad Williams          =  -1.15      240  |   -0.60 2273 |   -0.55 2234 |   -3.49 1899 |  Ga. Southern
2418  Eddrin Bronson            =  -1.15      198  |   -0.79 2439 |   -0.37 2032 |   -5.83 2131 |  The Citadel
2419  Tyler Thompson            =  -1.15      238  |   -0.99 2614 |   -0.17 1822 |  -12.27 2664 |  Montana
2420  Kaan Onat                 =  -1.16      173  |   -1.06 2666 |   -0.10 1750 |   -4.11 1966 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Makhi Myles               =  -1.16      157  |   +0.78  898 |   -1.94 3123 |  -22.98 3094 |  Stetson
2422  Omer Mayer                =  -1.16      150  |   -1.86 3074 |   +0.70  881 |   -3.46 1895 |  Purdue
2423  Brandin Cummings          =  -1.16      142  |   +0.27 1394 |   -1.43 2941 |   -7.25 2248 |  Memphis
2424  Max Langenfeld            =  -1.16      264  |   -0.13 1798 |   -1.04 2685 |   -3.30 1879 |  Evansville
2425  Aleix Sempere             =  -1.17      188  |   -0.48 2156 |   -0.68 2365 |  -16.66 2910 |  West Ga.
2426  Cam McDaniels             =  -1.17      186  |   -0.04 1728 |   -1.12 2750 |   +2.55 1335 |  UTEP
2427  Parrish Edmond, Jr.       =  -1.17      188  |   +0.08 1606 |   -1.24 2823 |   -1.59 1709 |  Siena
2428  Azmar Abdullah            =  -1.17      309  |   -0.57 2250 |   -0.59 2286 |   -1.78 1728 |  Boston U.
2429  Deion Ware                =  -1.17      127  |   -0.15 1819 |   -1.02 2673 |  -13.86 2767 |  Louisiana
2430  Josh Holloway             =  -1.17      146  |   -0.67 2336 |   -0.50 2180 |   -7.75 2299 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Caden Harris              =  -1.17      186  |   -0.38 2043 |   -0.79 2469 |  -15.98 2869 |  North Ala.
2432  Xander Alarie             =  -1.17      156  |   -1.41 2880 |   +0.24 1364 |   -7.07 2228 |  Bradley
2433  Tanner Thomas             =  -1.17      288  |   -0.75 2405 |   -0.42 2099 |   -8.86 2392 |  Hofstra
2434  Mike White                =  -1.17      198  |   +0.20 1475 |   -1.37 2906 |  -17.82 2950 |  ULM
2435  Timeo Pons                =  -1.17      201  |   +0.57 1089 |   -1.74 3059 |   -7.93 2311 |  Abilene Christian
2436  Drew Haffner              =  -1.17      133  |   -0.42 2095 |   -0.75 2434 |   -8.79 2385 |  Abilene Christian
2437  Kellen Robinson           =  -1.17      127  |   -1.04 2655 |   -0.14 1793 |  -10.97 2576 |  Lindenwood
2438  Alec Anigbata             =  -1.17      311  |   -1.38 2864 |   +0.21 1408 |   -0.60 1618 |  Utah
2439  Ethan Duncan              =  -1.18      222  |   -0.41 2074 |   -0.77 2449 |   -5.91 2137 |  California Baptist
2440  Maleek Arington           =  -1.18      178  |   -0.63 2300 |   -0.55 2235 |   +4.53 1164 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Quincy Allen              =  -1.18      262  |   +0.02 1669 |   -1.20 2791 |  -13.00 2709 |  Southeastern La.
2442  Travelle Bryson           =  -1.18      150  |   -0.43 2102 |   -0.75 2432 |  -12.62 2689 |  Western Caro.
2443  RJ Smith                  =  -1.18      173  |   -1.58 2977 |   +0.39 1180 |   -7.91 2309 |  La Salle
2444  Taison Chatman            =  -1.19      260  |   -0.25 1927 |   -0.94 2598 |   -1.31 1681 |  Utah
2445  Hunter Te Ratana          =  -1.19      178  |   -1.19 2760 |   +0.00 1637 |  -18.45 2972 |  Mercyhurst
2446  Lucas Sekasi              =  -1.19      341  |   -0.75 2403 |   -0.45 2128 |   -6.06 2147 |  Quinnipiac
2447  Uchenna Amene             =  -1.19       90  |   -0.94 2577 |   -0.25 1903 |  -13.31 2727 |  Central Mich.
2448  Jordyn Buchanan           =  -1.19      185  |   -1.21 2769 |   +0.02 1622 |   -4.55 2004 |  East Carolina
2449  Truman Byrne              =  -1.20      253  |   +0.01 1680 |   -1.21 2796 |  -13.40 2733 |  Lipscomb
2450  Harrison Pickett          =  -1.20      121  |   -1.60 2993 |   +0.40 1173 |  -34.93 3207 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Ralfs Rudusans            =  -1.20      107  |   -1.09 2692 |   -0.11 1762 |   -8.57 2365 |  Lehigh
2452  Kenyon Goodin             =  -1.20      327  |   -0.87 2520 |   -0.33 1981 |   -8.73 2381 |  Bellarmine
2453  Mateo Esmeraldo           =  -1.20      408  |   +0.20 1471 |   -1.40 2924 |   -9.89 2483 |  Lipscomb
2454  Samu Adler                =  -1.20      241  |   -1.14 2723 |   -0.06 1710 |   +2.67 1332 |  Butler
2455  Alijah Curry              =  -1.20       89  |   -2.36 3170 |   +1.16  499 |  -13.78 2761 |  Jacksonville St.
2456  Zion Sensley              =  -1.20      377  |   -0.31 1988 |   -0.90 2562 |   -1.58 1707 |  LMU (CA)
2457  Alexander Lesburt Jr.     =  -1.20      361  |   -0.87 2515 |   -0.34 1995 |   -5.59 2095 |  Merrimack
2458  Landyn Colyer             =  -1.21      218  |   -1.47 2914 |   +0.26 1345 |   -6.40 2175 |  Middle Tenn.
2459  JJ Gray                   =  -1.21      189  |   +0.23 1435 |   -1.44 2947 |  -11.36 2598 |  Long Beach St.
2460  Ashton Walker             =  -1.21      309  |   -1.25 2790 |   +0.04 1588 |  -11.78 2629 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Kjay Bradley              =  -1.21      263  |   -0.70 2364 |   -0.51 2194 |   -0.91 1642 |  CSU Bakersfield
2462  Alex Doyle                =  -1.21      173  |   +0.13 1552 |   -1.34 2881 |  -21.02 3052 |  Stetson
2463  Shadrak Lasu              =  -1.21      147  |   -1.47 2916 |   +0.26 1346 |  -11.43 2603 |  Eastern Ky.
2464  Collin Kuhl               =  -1.21      194  |   +0.57 1080 |   -1.78 3070 |  -21.72 3071 |  Stetson
2465  Antoine Almuttar          =  -1.21      240  |   -0.50 2177 |   -0.71 2388 |  -11.14 2586 |  Northwestern St.
2466  Samuele Miccoli           =  -1.21      307  |   -0.70 2362 |   -0.51 2200 |   -5.59 2097 |  Niagara
2467  Dylan Rowe                =  -1.21      149  |   -0.11 1789 |   -1.10 2736 |  -10.27 2516 |  Missouri St.
2468  Carson Schwieger          =  -1.21      171  |   -0.84 2490 |   -0.37 2041 |   -1.67 1716 |  Tulane
2469  Sean Blake                =  -1.21      278  |   -1.34 2846 |   +0.13 1487 |   -8.07 2327 |  Ball St.
2470  Matthew Zobrist           =  -1.22      162  |   -0.41 2077 |   -0.80 2478 |   -5.52 2086 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Jonny Jordan Jr.          =  -1.22      280  |   -0.57 2246 |   -0.65 2336 |  -11.13 2585 |  Omaha
2472  Antonio Shannon           =  -1.22      220  |   -0.13 1807 |   -1.09 2726 |   -8.62 2369 |  Grambling
2473  Kevin Kearney             =  -1.22      133  |   -0.43 2108 |   -0.79 2468 |  -12.87 2702 |  Manhattan
2474  Yuto Yamanouchi-Williams  =  -1.22      147  |   -1.55 2965 |   +0.33 1258 |  -11.15 2588 |  Southern Ind.
2475  Sidi Gueye                =  -1.22      153  |   +0.51 1153 |   -1.74 3056 |   -1.83 1730 |  Santa Clara
2476  Richie Rosa               =  -1.22      149  |   -1.32 2835 |   +0.09 1534 |  -18.45 2973 |  Rider
2477  Manasseh Stackhouse       =  -1.23      220  |   -0.66 2323 |   -0.57 2262 |   -3.96 1948 |  IU Indy
2478  Davis Kern                =  -1.23      254  |   +0.21 1461 |   -1.45 2953 |   +0.69 1502 |  South Dakota St.
2479  Isaiah Campbell-Finch     =  -1.23      137  |   -0.23 1912 |   -1.00 2654 |   -7.58 2282 |  Samford
2480  Kyle Marshall             =  -1.24      119  |   -0.81 2464 |   -0.42 2095 |  -17.37 2934 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Bastien Rieber            =  -1.24      318  |   -0.21 1896 |   -1.03 2677 |   -6.40 2176 |  Niagara
2482  Xander Wedlow             =  -1.24      146  |   -1.47 2921 |   +0.23 1374 |  -18.91 2989 |  Texas Southern
2483  Taj Glover                =  -1.24       98  |   -0.86 2509 |   -0.38 2045 |  -15.57 2852 |  Sacramento St.
2484  Jalyke Gaines-Wyatt       =  -1.24      398  |   -0.27 1950 |   -0.97 2630 |   -6.91 2215 |  Southern Miss.
2485  Jaylen Curry              =  -1.24      266  |   -0.80 2455 |   -0.44 2120 |   +4.66 1154 |  Virginia Tech
2486  Mykolaus Ivanauskas       =  -1.24      125  |   -0.80 2454 |   -0.44 2122 |   -4.17 1975 |  NIU
2487  Carl Parrish              =  -1.25      330  |   -0.04 1725 |   -1.21 2795 |   -8.36 2350 |  Presbyterian
2488  Hunter Vaughn             =  -1.25      175  |   -1.21 2767 |   -0.04 1682 |   -9.15 2412 |  Western Ill.
2489  Andre Mills               =  -1.25      228  |   -0.62 2295 |   -0.63 2314 |   +1.93 1396 |  Maryland
2490  Nedas Cholevinskas        =  -1.25       90  |   -0.54 2213 |   -0.72 2393 |  -12.17 2653 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Tycen McDaniels           =  -1.26      205  |   -0.73 2390 |   -0.52 2213 |   -7.48 2272 |  UT Arlington
2492  Dylan Godfrey             =  -1.26      243  |   -0.28 1964 |   -0.97 2636 |   -5.19 2058 |  Binghamton
2493  Mark Brown                =  -1.26      263  |   +0.08 1605 |   -1.34 2882 |  -10.24 2512 |  Utah Tech
2494  Josh Akpovwa              =  -1.26      126  |   -1.59 2989 |   +0.33 1259 |  -24.80 3126 |  Texas Southern
2495  Leo Beath                 =  -1.27      259  |   +0.04 1640 |   -1.30 2863 |   -8.06 2325 |  UC San Diego
2496  ArDarius Grayson          =  -1.27      271  |   +0.39 1281 |   -1.65 3031 |  -14.33 2795 |  Weber St.
2497  Trevion LaBeaux           =  -1.27      183  |   +0.12 1559 |   -1.39 2917 |   -3.51 1901 |  Western Ky.
2498  Steele Venters            =  -1.27      252  |   +0.52 1143 |   -1.79 3072 |   -0.40 1599 |  Washington
2499  Aidan Braccia             =  -1.27      108  |   -0.76 2423 |   -0.51 2198 |   -4.16 1970 |  San Francisco
2500  Treysen Eaglestaff        =  -1.28      200  |   -0.04 1723 |   -1.24 2820 |   -9.44 2443 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Gavin Griffiths           =  -1.28      323  |   -0.18 1868 |   -1.10 2732 |   -3.48 1898 |  Temple
2502  Gage Howard               =  -1.28      144  |   -0.93 2569 |   -0.35 2015 |  -13.96 2776 |  Loyola Maryland
2503  Mobi Ikegwuruka           =  -1.28      163  |   -0.31 1993 |   -0.96 2625 |   -9.20 2417 |  Troy
2504  Naas Cunningham           =  -1.28      253  |   -0.49 2158 |   -0.80 2474 |   -7.71 2293 |  Jacksonville St.
2505  Kaleb Siler               =  -1.28      206  |   -1.17 2745 |   -0.12 1771 |   -6.03 2146 |  Middle Tenn.
2506  Zoumana Traore            =  -1.28      253  |   -2.82 3207 |   +1.54  286 |   -7.86 2306 |  New Haven
2507  Christian Henry           =  -1.29      195  |   -0.76 2427 |   -0.52 2207 |   -4.98 2042 |  Kent St.
2508  Oliver Spence             =  -1.29      127  |   -0.55 2228 |   -0.74 2415 |  -15.44 2846 |  Morgan St.
2509  Sean Stewart              =  -1.29       95  |   -0.49 2167 |   -0.80 2470 |   -1.30 1680 |  Oregon
2510  Lyndell Buckingham Jr.    =  -1.30      164  |   -0.19 1874 |   -1.11 2746 |  -17.94 2955 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Jordan Gabriel            =  -1.30      207  |   -1.03 2648 |   -0.28 1934 |   -5.01 2044 |  Marist
2512  Torrey Brooks Jr          =  -1.30      234  |   -0.43 2101 |   -0.87 2545 |  -11.00 2577 |  Monmouth
2513  Iverson King              =  -1.31      156  |   -0.33 2006 |   -0.97 2634 |  -10.85 2567 |  Presbyterian
2514  Isaiah Brown              =  -1.31      110  |   -0.08 1765 |   -1.23 2817 |  -16.00 2871 |  North Florida
2515  Bryan Ndjonga             =  -1.31      248  |   -0.80 2452 |   -0.51 2193 |   -0.48 1608 |  Stony Brook
2516  Dalman Alexander          =  -1.31      212  |   -1.19 2759 |   -0.12 1780 |  -12.21 2658 |  Morehead St.
2517  Damarion Bonds            =  -1.31      202  |   -1.22 2776 |   -0.09 1741 |  -19.66 3011 |  Alabama St.
2518  Thomas Duchamp            =  -1.31      239  |   -1.26 2796 |   -0.05 1692 |  -12.11 2649 |  East Texas A&M
2519  Aidan Losiewicz           =  -1.32      133  |   -0.16 1836 |   -1.16 2767 |  -10.23 2510 |  New Haven
2520  Nasir Muhammad            =  -1.32      301  |   -1.26 2797 |   -0.05 1696 |   -4.38 1992 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Melvin Bell Jr.           =  -1.32      347  |   +0.50 1165 |   -1.82 3082 |   -9.28 2427 |  North Dakota St.
2522  Andrej Shoshkikj          =  -1.32      206  |   -0.33 2005 |   -0.99 2646 |   +2.30 1359 |  South Fla.
2523  Cameron Wallace           =  -1.32      262  |   -0.08 1764 |   -1.25 2825 |   -7.89 2308 |  Southern Miss.
2524  Rich Brisco               =  -1.33      291  |   -1.07 2680 |   -0.25 1904 |  -16.09 2878 |  Rider
2525  Bobby Montgomery Jr.      =  -1.33      213  |   -1.84 3066 |   +0.51 1059 |   -7.14 2235 |  Binghamton
2526  Rylan Parsley             =  -1.33      119  |   -0.75 2413 |   -0.58 2272 |   -6.41 2178 |  Fresno St.
2527  Isaiah Vick               =  -1.33      245  |   -1.66 3008 |   +0.32 1265 |  -10.60 2538 |  Northwestern St.
2528  Rokas Zilys               =  -1.34      185  |   -0.11 1786 |   -1.23 2808 |   -5.12 2051 |  VMI
2529  Chamberlain Burgess       =  -1.34      208  |   -1.44 2895 |   +0.10 1517 |  -14.23 2788 |  Weber St.
2530  Omer Hamama               =  -1.34      145  |   -0.62 2293 |   -0.72 2397 |  -12.38 2671 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Erik Oliver-Bush          =  -1.34      264  |   -2.81 3204 |   +1.47  325 |   -6.85 2209 |  New Hampshire
2532  Mazi Mosley               =  -1.35      323  |   -0.89 2535 |   -0.46 2144 |   -1.92 1735 |  LMU (CA)
2533  Dylan Anderson            =  -1.36      114  |   -0.72 2382 |   -0.64 2319 |  -20.02 3024 |  Northern Ariz.
2534  Sebastian Hartmann        =  -1.36      249  |   -0.91 2547 |   -0.45 2130 |   -3.25 1876 |  Kansas City
2535  Griffin Barrouk           =  -1.36      353  |   +1.07  658 |   -2.42 3194 |   -5.67 2108 |  Sacred Heart
2536  Derek Edmond              =  -1.36      346  |   -1.77 3040 |   +0.41 1157 |   -9.01 2405 |  USC Upstate
2537  Abdou Yadd                =  -1.36      208  |   -0.44 2111 |   -0.92 2588 |   -8.86 2394 |  Sacred Heart
2538  SIMMMARTEN.SAADI          =  -1.36      131  |   -0.23 1920 |   -1.13 2754 |  -13.48 2737 |  Central Ark.
2539  Jamil Miller              =  -1.36      312  |   -0.94 2578 |   -0.42 2096 |  -11.99 2644 |  Eastern Wash.
2540  Courtney Wallace          =  -1.36      263  |   -1.47 2913 |   +0.10 1518 |   -7.94 2313 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Jinup Dobuol              =  -1.37      135  |   -1.83 3061 |   +0.46 1116 |  -15.72 2863 |  Monmouth
2542  Fidel Rotta               =  -1.37      217  |   -0.27 1947 |   -1.10 2739 |   -8.85 2390 |  Niagara
2543  Jalen Harper              =  -1.37      104  |   -0.52 2196 |   -0.85 2513 |   +0.31 1550 |  Rhode Island
2544  Devin Brown               =  -1.37      137  |   -1.57 2975 |   +0.21 1413 |  -13.12 2723 |  Alabama A&M
2545  Phillip Tillman           =  -1.37      368  |   -1.18 2753 |   -0.19 1841 |  -16.63 2907 |  ULM
2546  Vophcy Prophete           =  -1.37      164  |   -0.47 2146 |   -0.90 2567 |  -13.44 2735 |  FDU
2547  Evan Morton               =  -1.37      234  |   -0.81 2459 |   -0.56 2254 |  -11.79 2630 |  UMBC
2548  Kade Speckman             =  -1.38      104  |   -0.71 2375 |   -0.67 2351 |  -13.90 2770 |  Indiana St.
2549  PJ Farmer                 =  -1.38      195  |   +0.26 1412 |   -1.63 3020 |  -12.75 2695 |  Southeast Mo. St.
2550  Kam Sanders               =  -1.38      346  |   +0.46 1212 |   -1.84 3087 |   -4.53 2001 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Brandon Arnold            =  -1.38      119  |   -1.37 2862 |   -0.01 1651 |   -9.82 2476 |  Marist
2552  Lucas Scroggins           =  -1.38      162  |   -0.78 2432 |   -0.60 2292 |   -1.28 1676 |  UIC
2553  Villiam Garcia Adsten     =  -1.38      153  |   -1.96 3100 |   +0.58  987 |  -13.36 2730 |  Maine
2554  Rashaad Davis             =  -1.38      288  |   +0.24 1424 |   -1.62 3016 |  -14.37 2800 |  Southern Utah
2555  Chip Brunt                =  -1.38      108  |   -1.37 2861 |   -0.01 1654 |  -23.41 3104 |  Jackson St.
2556  Larry Hughes II           =  -1.38      222  |   -1.45 2903 |   +0.07 1553 |  -12.44 2673 |  Sacramento St.
2557  Clayton Everett, Jr       =  -1.38      118  |   -1.72 3029 |   +0.34 1246 |  -12.10 2647 |  South Carolina St.
2558  Jermaurhiyun Anderson     =  -1.39      103  |   -1.48 2923 |   +0.09 1538 |  -13.64 2750 |  UNC Asheville
2559  DeAndre Lewis             =  -1.39      162  |   -0.65 2319 |   -0.73 2408 |   -9.35 2431 |  Purdue Fort Wayne
2560  T.J. Caldwell             =  -1.39      246  |   -0.13 1801 |   -1.26 2837 |   -3.88 1942 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Eltramon Smith            =  -1.39      385  |   -0.37 2036 |   -1.02 2672 |   -4.49 1997 |  Ga. Southern
2562  Daquan Davis              =  -1.39      395  |   -1.07 2678 |   -0.32 1976 |  -12.70 2693 |  LIU
2563  Willan Marie-Anais        =  -1.39      185  |   -0.72 2381 |   -0.68 2360 |   -8.04 2322 |  Abilene Christian
2564  Nas Hart                  =  -1.40      227  |   -1.44 2892 |   +0.04 1587 |   -6.17 2151 |  Quinnipiac
2565  Carson Smith              =  -1.40      111  |   +0.44 1227 |   -1.84 3095 |  -16.33 2890 |  North Dakota St.
2566  Cam Lowe                  =  -1.40      276  |   +1.45  432 |   -2.85 3216 |   -9.26 2423 |  Wofford
2567  Robert Cowherd            =  -1.40      229  |   -0.44 2118 |   -0.96 2620 |  -17.47 2936 |  ULM
2568  Joshua Ingram             =  -1.40      244  |   -0.56 2239 |   -0.84 2506 |   -4.03 1953 |  Lehigh
2569  Always Wright             =  -1.40      135  |   +0.03 1658 |   -1.43 2942 |  -11.90 2639 |  UTRGV
2570  Justin McCarter           =  -1.40      183  |   -0.02 1709 |   -1.38 2911 |  -10.14 2497 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Sano Rutatika             =  -1.40      210  |   +0.43 1245 |   -1.83 3086 |   -8.86 2393 |  West Florida
2572  Hayden Wood               =  -1.41      241  |   -0.08 1768 |   -1.33 2878 |  -13.35 2729 |  Jacksonville
2573  DJ Daniel                 =  -1.41      156  |   -0.73 2385 |   -0.68 2364 |  -13.47 2736 |  Gardner-Webb
2574  Max Frazier               =  -1.41      300  |   -1.45 2906 |   +0.05 1584 |  -11.72 2624 |  Hampton
2575  Max Green                 =  -1.41      247  |   -0.76 2425 |   -0.65 2334 |   -3.31 1881 |  Col. of Charleston
2576  Gus Etchison              =  -1.41      265  |   +0.06 1626 |   -1.47 2959 |   -5.37 2072 |  IU Indy
2577  Benjamin Thornbrue        =  -1.41      192  |   -1.07 2679 |   -0.34 2001 |   -8.77 2383 |  Bradley
2578  Reece Robinson            =  -1.41      166  |   -0.15 1833 |   -1.26 2835 |   -5.64 2105 |  North Texas
2579  Thiago Sucatzky           =  -1.42      258  |   +0.26 1411 |   -1.67 3042 |  -21.91 3079 |  Stetson
2580  Mason Nicholson           =  -1.42      129  |   -0.37 2040 |   -1.04 2689 |   -6.64 2196 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Tsvet Sotirov             =  -1.42      100  |   -0.48 2152 |   -0.94 2597 |   -9.59 2450 |  Ga. Southern
2582  Daivion Traylor           =  -1.42      238  |   -0.38 2045 |   -1.04 2683 |  -13.10 2718 |  Western Ill.
2583  Jordan Cain               =  -1.42      111  |   -1.91 3086 |   +0.49 1088 |  -13.83 2765 |  Western Ill.
2584  Jordan Briggs             =  -1.42      185  |   -1.07 2681 |   -0.35 2011 |  -16.67 2911 |  Detroit Mercy
2585  Leandro Gysel             =  -1.42      256  |   -1.39 2871 |   -0.03 1672 |  -12.65 2691 |  Le Moyne
2586  Thomas Ndong              =  -1.42      110  |   -0.28 1955 |   -1.14 2760 |   -2.97 1843 |  Saint Mary's (CA)
2587  Noah Amenhauser           =  -1.42      216  |   +0.36 1303 |   -1.78 3068 |  -10.64 2542 |  Long Beach St.
2588  Jean Paul Ndong           =  -1.42      112  |   -0.92 2556 |   -0.50 2190 |  -16.38 2892 |  UMBC
2589  Logan Threatt             =  -1.42      141  |   -0.53 2205 |   -0.89 2559 |  -11.64 2615 |  Denver
2590  Jeremiah Hammond          =  -1.42      193  |   +0.12 1558 |   -1.55 2992 |  -13.07 2716 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Miikka Muurinen           =  -1.43      202  |   -0.20 1893 |   -1.22 2805 |   +5.62 1057 |  Arkansas
2592  Robert Hinton             =  -1.43      284  |   -0.68 2350 |   -0.74 2425 |  -10.82 2563 |  Harvard
2593  Malik Olafioye            =  -1.43      154  |   -1.06 2672 |   -0.37 2034 |  -14.86 2821 |  Chicago St.
2594  Edir Ortiz                =  -1.43      206  |   -0.27 1949 |   -1.16 2766 |   -9.94 2484 |  Purdue Fort Wayne
2595  Elton Smith               =  -1.43      110  |   -0.61 2280 |   -0.83 2492 |   -9.95 2485 |  ETSU
2596  Clem Edomwonyin           =  -1.43      194  |   -0.97 2599 |   -0.47 2149 |   -9.09 2410 |  Drexel
2597  Will Mortimore            =  -1.43      140  |   +0.04 1633 |   -1.48 2962 |   -8.20 2343 |  Col. of Charleston
2598  Miles Goodman             =  -1.44      101  |   -0.76 2420 |   -0.68 2362 |  -12.19 2656 |  UT Arlington
2599  Daniil Glazkov            =  -1.44      113  |   -1.44 2899 |   +0.01 1633 |  -13.92 2774 |  Vermont
2600  Junior Sileu              =  -1.44      105  |   -0.92 2560 |   -0.52 2204 |  -20.28 3031 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Corey Caulker             =  -1.44      266  |   -0.61 2285 |   -0.83 2496 |   -4.05 1955 |  FIU
2602  Ryan Abelman              =  -1.44      294  |   +0.83  859 |   -2.27 3175 |  -11.73 2625 |  Northern Ariz.
2603  Marcus Banks              =  -1.44      259  |   -0.59 2266 |   -0.85 2521 |   -8.16 2338 |  The Citadel
2604  Joao Panzo                =  -1.45       95  |   -1.68 3018 |   +0.24 1369 |  -10.09 2492 |  VMI
2605  Noah Collier              =  -1.45      267  |   -0.21 1894 |   -1.24 2821 |   -5.26 2063 |  La Salle
2606  Deshawn Jean-Charles      =  -1.45      200  |   -0.45 2123 |   -1.00 2651 |  -15.04 2832 |  LIU
2607  Reece Hagy                =  -1.45      100  |   -1.04 2653 |   -0.41 2082 |  -11.65 2617 |  IU Indy
2608  Jaelyn Lee                =  -1.45      161  |   -0.15 1823 |   -1.30 2861 |  -23.13 3099 |  Prairie View
2609  Mike Evbagharu            =  -1.45      216  |   +0.32 1342 |   -1.77 3064 |  -16.40 2894 |  North Ala.
2610  Malachi Brown             =  -1.45      213  |   -1.22 2778 |   -0.23 1879 |  -12.27 2662 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Ahmed Nedal Abdelrahman   =  -1.45      185  |   -0.01 1700 |   -1.44 2950 |  -20.50 3038 |  Texas Southern
2612  Miles Klapper             =  -1.45      299  |   +0.10 1589 |   -1.55 2993 |   -5.97 2142 |  Idaho
2613  Jayden Wright             =  -1.46      232  |   -0.53 2211 |   -0.92 2587 |  -16.56 2904 |  Eastern Ill.
2614  Trey Moss                 =  -1.46      201  |   +0.09 1601 |   -1.54 2989 |   -7.28 2253 |  La Salle
2615  Zach Matulu               =  -1.46      301  |   -0.44 2120 |   -1.01 2667 |  -10.23 2511 |  UAlbany
2616  Jerry Ashley Jr.          =  -1.46      252  |   -0.92 2566 |   -0.54 2225 |   -9.64 2453 |  Navy
2617  Greyson Uelmen            =  -1.47      301  |   +0.43 1244 |   -1.89 3114 |   -9.40 2439 |  UNI
2618  Spencer Elliott           =  -1.47      130  |   -1.14 2722 |   -0.33 1984 |   -3.65 1919 |  UNCW
2619  Caleb McAbee              =  -1.47      100  |   -0.89 2534 |   -0.58 2267 |  -14.92 2824 |  Campbell
2620  Alex Kazanecki            =  -1.47      119  |   -1.01 2640 |   -0.46 2134 |   -7.71 2294 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Maguire Mitchell          =  -1.47      302  |   -1.72 3030 |   +0.25 1354 |   -6.36 2173 |  Indiana St.
2622  Jon Mani                  =  -1.47      272  |   -1.52 2949 |   +0.05 1575 |  -11.14 2587 |  UNC Greensboro
2623  Desmond Williams          =  -1.47       99  |   -0.94 2576 |   -0.53 2222 |   -9.50 2446 |  South Alabama
2624  Hugo Tidare               =  -1.48      249  |   -0.05 1741 |   -1.42 2936 |  -12.09 2646 |  Lipscomb
2625  D'Aundre Samuels          =  -1.48      213  |   -0.23 1911 |   -1.25 2827 |   -1.15 1663 |  Houston Christian
2626  Ladji Dembele             =  -1.48      182  |   +0.07 1611 |   -1.55 2995 |   -9.76 2470 |  Washington St.
2627  Magnus Entenmann          =  -1.48      266  |   +0.08 1604 |   -1.56 3000 |  -22.37 3087 |  Stetson
2628  Karmani Gregory           =  -1.49      304  |   -1.30 2822 |   -0.19 1846 |   -5.27 2065 |  Indiana St.
2629  Max Iversen               =  -1.49      386  |   +0.93  773 |   -2.42 3191 |   -8.88 2396 |  North Dakota St.
2630  Abdou Khadre Kébé         =  -1.49      391  |   -1.22 2777 |   -0.27 1916 |  -12.57 2683 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Brandon Hardy             =  -1.49      312  |   -0.26 1935 |   -1.23 2815 |   -8.67 2373 |  Grambling
2632  Matar Diop                =  -1.49       96  |   -1.09 2690 |   -0.40 2075 |  -21.35 3062 |  Lindenwood
2633  Ace Meeks                 =  -1.49      144  |   -1.39 2869 |   -0.10 1751 |   -4.47 1995 |  James Madison
2634  Ashton Williamson         =  -1.50      135  |   -0.84 2488 |   -0.66 2346 |  -12.93 2706 |  Purdue Fort Wayne
2635  Darius Kane               =  -1.50      246  |   -1.20 2764 |   -0.29 1951 |  -17.07 2926 |  N.C. Central
2636  Jalen Kampen              =  -1.50      197  |   -0.30 1982 |   -1.20 2788 |  -10.96 2575 |  Central Mich.
2637  Langston Hackworth        =  -1.50      102  |   -0.63 2307 |   -0.87 2539 |  -16.31 2889 |  Presbyterian
2638  Josiah Davis              =  -1.50      298  |   -0.99 2622 |   -0.51 2195 |   -5.74 2119 |  CSUN
2639  Mooda Gittens             =  -1.50      147  |   -0.66 2328 |   -0.84 2505 |  -10.59 2536 |  Sacred Heart
2640  Assane Mbaye              =  -1.51      156  |   -1.70 3023 |   +0.19 1423 |  -23.61 3109 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  N'famara Dabo             =  -1.51      302  |   -1.05 2660 |   -0.47 2150 |   -4.37 1991 |  Brown
2642  Antoine Shannon           =  -1.51      141  |   -1.01 2639 |   -0.50 2182 |  -15.62 2855 |  Grambling
2643  John Broom                =  -1.51      322  |   +1.40  464 |   -2.91 3218 |   -4.70 2019 |  Vermont
2644  Marcus Eaves              =  -1.51      184  |   +0.46 1205 |   -1.98 3130 |  -15.25 2838 |  Southeast Mo. St.
2645  Garrett Shoemaker         =  -1.52      264  |   +0.33 1333 |   -1.85 3097 |  -13.75 2758 |  Southeastern La.
2646  Zion Stanford             =  -1.52      287  |   -0.83 2479 |   -0.69 2378 |   +1.82 1406 |  Towson
2647  Yanis Ndjonga             =  -1.52      279  |   -0.79 2446 |   -0.73 2402 |  -12.34 2669 |  Southeastern La.
2648  Trey Simmons              =  -1.52       92  |   -1.26 2795 |   -0.26 1914 |   -8.56 2364 |  Bowling Green
2649  Davee Flowers             =  -1.52      166  |   -0.20 1883 |   -1.33 2879 |  -15.64 2857 |  Western Ill.
2650  Jacob Hogarth             =  -1.53      149  |   -0.86 2508 |   -0.66 2348 |   -5.51 2085 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Makai Kvamme              =  -1.53      356  |   -0.46 2133 |   -1.07 2709 |  -10.78 2558 |  Western Ill.
2652  Omer Suljanovic           =  -1.53      131  |   -0.19 1879 |   -1.34 2887 |   -2.21 1766 |  UC Davis
2653  Parby Kabamba             =  -1.54      109  |   -0.64 2311 |   -0.90 2564 |  -13.65 2751 |  Radford
2654  Sean Griffin              =  -1.54      143  |   -0.79 2444 |   -0.74 2426 |  -13.50 2740 |  Navy
2655  Jaylen Peterson           =  -1.54      323  |   -0.86 2510 |   -0.68 2359 |   -9.76 2467 |  Presbyterian
2656  Carl Thompson III         =  -1.54      172  |   -0.88 2530 |   -0.66 2345 |  -10.04 2490 |  Purdue Fort Wayne
2657  Gabrielius Bubnys         =  -1.55      121  |   -0.80 2451 |   -0.74 2424 |   -8.04 2323 |  UT Martin
2658  Josh Dixon                =  -1.55      219  |   +0.40 1269 |   -1.95 3125 |   -5.73 2116 |  Ga. Southern
2659  O'Marion Harvey           =  -1.55      141  |   -0.42 2087 |   -1.13 2755 |  -16.22 2887 |  Monmouth
2660  Andrija Radojevic         =  -1.55      113  |   -0.28 1956 |   -1.28 2846 |  -12.29 2665 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Nelson Lamizana           =  -1.55       90  |   -1.11 2708 |   -0.44 2119 |  -29.34 3179 |  Coppin St.
2662  EJ Smith                  =  -1.56      140  |   -0.01 1702 |   -1.55 2990 |  -14.36 2796 |  Presbyterian
2663  Cole Kirouac              =  -1.56      137  |   -1.44 2891 |   -0.12 1778 |   -4.05 1956 |  Georgia Tech
2664  Tom Beattie               =  -1.56      183  |   -0.03 1717 |   -1.53 2983 |   -9.78 2471 |  UC San Diego
2665  Nasir Whitlock            =  -1.57      247  |   -1.09 2689 |   -0.48 2162 |   -1.46 1697 |  Georgia Tech
2666  Alex Cotton               =  -1.58      261  |   -1.67 3013 |   +0.10 1528 |   -4.53 2000 |  Howard
2667  Darrion Baker             =  -1.58      180  |   -1.34 2844 |   -0.24 1887 |  -10.44 2526 |  SIUE
2668  Jalyn Patterson           =  -1.58      326  |   -2.30 3163 |   +0.72  870 |   -9.96 2487 |  USC Upstate
2669  Eddie Placer              =  -1.58      253  |   +0.05 1630 |   -1.63 3017 |   -7.96 2314 |  North Florida
2670  Trey Pettigrew            =  -1.58      133  |   -1.72 3028 |   +0.14 1476 |  -17.20 2929 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Luke Hunger               =  -1.58      200  |   -0.20 1891 |   -1.38 2913 |   +1.00 1474 |  Boston College
2672  Isaiah Alexander          =  -1.58      259  |   -0.64 2312 |   -0.95 2605 |   -6.83 2207 |  West Florida
2673  Camarion Bead             =  -1.59       94  |   -0.96 2597 |   -0.63 2317 |  -18.29 2961 |  Central Ark.
2674  Stephen Osei              =  -1.59      108  |   -0.92 2563 |   -0.67 2352 |  -21.12 3055 |  Monmouth
2675  Tyrese Lacey              =  -1.60      206  |   -0.58 2256 |   -1.02 2670 |   -8.41 2352 |  Little Rock
2676  Marcus Wilson             =  -1.60      222  |   -0.69 2353 |   -0.92 2582 |  -13.00 2710 |  Sacramento St.
2677  Jasir Rencher             =  -1.61       97  |   -1.11 2703 |   -0.51 2192 |   -8.09 2328 |  Washington
2678  Ebenezer Ogoh             =  -1.61      108  |   -0.97 2603 |   -0.64 2327 |  -25.81 3144 |  UMES
2679  Malik Johnson             =  -1.61       98  |   -0.47 2140 |   -1.15 2763 |  -20.33 3033 |  Idaho St.
2680  Joven Dulay               =  -1.62      140  |   -0.19 1875 |   -1.43 2943 |  -14.95 2828 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Josh Scott                =  -1.62      242  |   -0.78 2435 |   -0.84 2503 |  -12.49 2679 |  Lipscomb
2682  Christian Barnes          =  -1.62       95  |   -1.10 2699 |   -0.52 2209 |  -16.39 2893 |  South Carolina St.
2683  Wyatt Triestman           =  -1.62      148  |   -1.65 3006 |   +0.03 1611 |  -13.27 2726 |  Maine
2684  Daye Kaba                 =  -1.62      104  |   -0.13 1800 |   -1.50 2970 |  -19.61 3007 |  Wagner
2685  Lohan Stephane Djiya      =  -1.62      147  |   -1.41 2879 |   -0.21 1866 |  -19.06 2992 |  Chicago St.
2686  Jon Carroll               =  -1.63      299  |   -0.82 2476 |   -0.80 2479 |   -2.21 1767 |  Drake
2687  Danny Young               =  -1.63      202  |   -1.56 2967 |   -0.07 1718 |   -9.58 2449 |  New Haven
2688  Lucius Gibson-Savadel     =  -1.63      276  |   -1.63 2999 |   -0.01 1649 |  -24.91 3128 |  UMES
2689  Veniamin Abosi            =  -1.63      181  |   -2.41 3176 |   +0.78  800 |   -0.91 1639 |  UC Davis
2690  Leon Horner               =  -1.63      280  |   +0.80  884 |   -2.43 3195 |   -6.66 2197 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Sebastian Robinson        =  -1.63      173  |   +0.68  996 |   -2.31 3180 |  -13.48 2738 |  A&M-Corpus Christi
2692  Andre Ngomabie            =  -1.63      147  |   -1.20 2763 |   -0.43 2109 |  -10.34 2520 |  South Carolina St.
2693  Gavin Welch               =  -1.63      295  |   -0.36 2028 |   -1.27 2842 |  -17.70 2947 |  Eastern Ill.
2694  Kyle Grill                =  -1.64      155  |   -1.77 3041 |   +0.13 1483 |   -8.54 2362 |  Bradley
2695  Jace Posey                =  -1.64      267  |   +0.16 1513 |   -1.80 3075 |   -8.16 2337 |  UTRGV
2696  Ryan Tolliver             =  -1.64      195  |   -0.81 2458 |   -0.83 2495 |  -11.91 2640 |  Northern Ky.
2697  Jayden Williams           =  -1.64      322  |   -1.54 2958 |   -0.10 1754 |  -13.38 2732 |  Bucknell
2698  Mekhi Fitts               =  -1.64      257  |   -1.31 2829 |   -0.34 1997 |  -12.17 2652 |  Grambling
2699  Chris Tshibola            =  -1.65      221  |   -1.57 2969 |   -0.08 1732 |   -4.90 2033 |  Lehigh
2700  Landren Blocker           =  -1.65      147  |   -1.24 2787 |   -0.41 2077 |  -19.36 2999 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Josh Pickett              =  -1.65      252  |   -1.93 3093 |   +0.28 1329 |  -13.79 2762 |  LIU
2702  Yvens Paul                =  -1.65      168  |   -1.09 2696 |   -0.56 2247 |  -14.41 2802 |  Eastern Ky.
2703  Jacob Huggins             =  -1.66      186  |   -0.65 2317 |   -1.01 2665 |   -6.30 2166 |  Princeton
2704  Dehrio McCaskill          =  -1.66      216  |   -1.01 2634 |   -0.65 2338 |  -10.20 2507 |  SIUE
2705  John Awoke                =  -1.66      156  |   +0.01 1677 |   -1.67 3041 |  -11.27 2594 |  Morgan St.
2706  Arius Alijosius           =  -1.67      273  |   -2.04 3117 |   +0.37 1211 |  -11.87 2637 |  Holy Cross
2707  Martins Kilups            =  -1.67      128  |   -0.09 1775 |   -1.58 3006 |  -15.70 2860 |  Oral Roberts
2708  Samuel Shoptaw            =  -1.67      181  |   -1.13 2719 |   -0.53 2220 |   -6.38 2174 |  South Alabama
2709  Ayomi Odetoyinbo          =  -1.67       93  |   -1.81 3053 |   +0.14 1477 |  -18.20 2960 |  Colgate
2710  Zavier Fitch              =  -1.67      198  |   -0.44 2112 |   -1.23 2816 |  -13.77 2759 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Ja'Caiden Cone            =  -1.68      120  |   -0.58 2254 |   -1.10 2737 |  -13.12 2721 |  South Carolina St.
2712  Mikkel Tyne               =  -1.68      224  |   -0.41 2080 |   -1.27 2839 |   -8.10 2330 |  Buffalo
2713  Jaden Schutt              =  -1.68      351  |   -1.19 2758 |   -0.49 2169 |   -5.92 2138 |  Kansas St.
2714  Christian Winborne        =  -1.68      199  |   -0.51 2184 |   -1.17 2778 |  -12.41 2672 |  Nicholls
2715  Kam Martin                =  -1.69      333  |   -0.61 2281 |   -1.08 2713 |   -8.02 2321 |  Denver
2716  Ben Ndour                 =  -1.69      247  |   -2.66 3194 |   +0.97  642 |  -20.57 3041 |  Florida A&M
2717  Seth Brown                =  -1.69      264  |   -1.08 2686 |   -0.61 2299 |  -16.28 2888 |  Gardner-Webb
2718  Cam Estevez               =  -1.69      252  |   -1.71 3026 |   +0.02 1621 |  -21.45 3066 |  Wagner
2719  All Wright                =  -1.70      339  |   -0.74 2395 |   -0.96 2622 |   -2.51 1800 |  LMU (CA)
2720  Zion Wilburn              =  -1.70      136  |   -0.49 2160 |   -1.21 2797 |   -4.64 2013 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  EJ King                   =  -1.70       99  |   -0.43 2107 |   -1.26 2836 |  -18.37 2968 |  North Ala.
2722  Ty Tabales                =  -1.70      203  |   -0.63 2303 |   -1.08 2714 |  -12.25 2660 |  Bryant
2723  Cal Furnish               =  -1.71      260  |   -0.86 2507 |   -0.84 2510 |  -10.06 2491 |  Oral Roberts
2724  Campbell Blogg            =  -1.71       96  |   -2.30 3164 |   +0.59  977 |  -20.67 3045 |  Northern Colo.
2725  Jordan Blair              =  -1.71      112  |   -1.58 2983 |   -0.13 1786 |  -16.14 2883 |  Missouri St.
2726  Will Shortt               =  -1.71      171  |   -0.94 2584 |   -0.77 2446 |  -13.33 2728 |  Northern Ky.
2727  Collin Tanner             =  -1.71      108  |   -1.27 2803 |   -0.44 2127 |   -8.13 2333 |  Richmond
2728  Jah'Likai King            =  -1.72      315  |   +0.50 1169 |   -2.21 3169 |   -7.18 2239 |  Little Rock
2729  Ollie Engen               =  -1.72      469  |   -1.29 2815 |   -0.44 2118 |   -8.37 2351 |  UAlbany
2730  Chris Lockett Jr.         =  -1.72      353  |   -0.41 2082 |   -1.31 2865 |   -6.58 2187 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Isaac Ondekane            =  -1.73      201  |   -0.32 1998 |   -1.41 2929 |  -15.29 2841 |  Omaha
2732  Sublime Gbiegba           =  -1.74      181  |   -0.29 1974 |   -1.44 2949 |  -11.63 2614 |  Vermont
2733  Lewis Walker              =  -1.74      146  |   +0.25 1419 |   -1.99 3133 |   -3.12 1863 |  UCF
2734  Jordan Mathews            =  -1.74      168  |   -1.06 2668 |   -0.68 2367 |  -14.79 2818 |  Saint Peter's
2735  Ethan Connery             =  -1.74      203  |   +0.07 1613 |   -1.81 3079 |  -12.29 2666 |  William & Mary
2736  Casey Jones               =  -1.74      130  |   -1.16 2740 |   -0.58 2277 |  -11.59 2612 |  Washington St.
2737  Niko Bundalo              =  -1.74      170  |   -1.08 2687 |   -0.66 2347 |  -11.83 2633 |  UT Arlington
2738  Halon Rawlins             =  -1.75      240  |   -1.30 2821 |   -0.45 2133 |   -3.00 1847 |  Fairfield
2739  David Castillo            =  -1.75      264  |   -0.39 2054 |   -1.36 2899 |   -0.47 1606 |  Santa Clara
2740  Fazl Oshodi               =  -1.75      174  |   -0.71 2378 |   -1.04 2686 |   -4.10 1964 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Chuck Hare                =  -1.75      168  |   -0.89 2536 |   -0.86 2530 |  -16.19 2885 |  Holy Cross
2742  Je'kel Cotton             =  -1.76      111  |   +0.11 1572 |   -1.87 3104 |  -20.79 3047 |  Detroit Mercy
2743  Josh Ibukunoluwa          =  -1.76      119  |   -2.05 3118 |   +0.29 1316 |  -13.91 2773 |  Bradley
2744  Jahki Howard              =  -1.76      311  |   +0.43 1235 |   -2.19 3166 |  -13.64 2749 |  LIU
2745  Fontaine Williams, Jr.    =  -1.76      296  |   -1.06 2674 |   -0.70 2382 |  -14.71 2814 |  Southeast Mo. St.
2746  Vinny Sigona              =  -1.76      238  |   -0.60 2272 |   -1.16 2770 |  -18.44 2971 |  Canisius
2747  Isaiah Barganier          =  -1.77      131  |   -1.56 2968 |   -0.20 1860 |  -25.43 3138 |  Alabama St.
2748  Alex Chaikin              =  -1.77      174  |   +0.87  824 |   -2.64 3207 |  -12.64 2690 |  UC San Diego
2749  Tamaje Izuagbe            =  -1.77      151  |   -0.22 1905 |   -1.55 2991 |   -9.28 2429 |  Purdue Fort Wayne
2750  Keon Mitchell             =  -1.77      145  |   -1.38 2863 |   -0.40 2069 |  -21.81 3073 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Jalen Calloway            =  -1.77      251  |   -0.49 2169 |   -1.28 2852 |  -16.43 2897 |  Eastern Ill.
2752  Brady Kennison            =  -1.78       90  |   -0.26 1945 |   -1.51 2978 |  -16.92 2920 |  Idaho
2753  Maxime Carrio             =  -1.78      107  |   -1.19 2757 |   -0.59 2283 |  -17.90 2953 |  East Texas A&M
2754  Xavier Spencer            =  -1.78      267  |   -1.58 2979 |   -0.20 1858 |  -10.66 2543 |  Lindenwood
2755  James Evans Jr.           =  -1.78       96  |   -1.81 3054 |   +0.03 1612 |  -16.10 2880 |  UC Riverside
2756  Elijah Kelly              =  -1.78      202  |   -1.73 3034 |   -0.05 1689 |   -7.79 2303 |  Longwood
2757  Malek Archie              =  -1.78      107  |   -0.89 2537 |   -0.89 2554 |  -23.11 3097 |  Lindenwood
2758  Bryce Eaton               =  -1.78      284  |   -2.14 3139 |   +0.35 1231 |  -10.25 2513 |  Saint Peter's
2759  Connor Dick               =  -1.78       99  |   -1.49 2929 |   -0.30 1953 |  -22.68 3091 |  Montana
2760  Jaxon Olvera              =  -1.78      348  |   -0.71 2373 |   -1.08 2712 |   -8.15 2336 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Ziyade Ndancky            =  -1.79      220  |   -0.56 2237 |   -1.23 2810 |  -18.05 2957 |  ULM
2762  Ace Talbert               =  -1.79      208  |   -0.92 2557 |   -0.87 2537 |  -16.55 2901 |  Gardner-Webb
2763  Max Gaspa                 =  -1.79      204  |   -1.44 2890 |   -0.35 2021 |   -8.45 2353 |  Bradley
2764  Dylan Warlick             =  -1.79      351  |   -0.41 2069 |   -1.39 2915 |  -15.45 2847 |  Weber St.
2765  Andrew Crawford           =  -1.79      240  |   -1.21 2770 |   -0.58 2275 |  -13.55 2745 |  Northern Colo.
2766  Jayden Joseph             =  -1.79      154  |   -1.37 2859 |   -0.42 2097 |  -21.60 3069 |  Florida A&M
2767  Anastasios Rozakeas       =  -1.79      161  |   -2.01 3110 |   +0.21 1405 |  -16.96 2923 |  Mount St. Mary's
2768  Ben Eisendrath            =  -1.79      260  |   -1.15 2734 |   -0.64 2323 |  -11.51 2607 |  Harvard
2769  Nassim Mashhour           =  -1.80      410  |   +0.26 1413 |   -2.05 3146 |  -18.01 2956 |  Oakland
2770  Jahni Summers             =  -1.80      312  |   -0.75 2408 |   -1.05 2694 |   -5.74 2120 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Akira Jacobs              =  -1.80      217  |   -0.48 2150 |   -1.32 2873 |   -1.75 1726 |  Fordham
2772  Isaac Johnson             =  -1.80      153  |   -1.36 2857 |   -0.44 2121 |   -9.37 2436 |  Manhattan
2773  Gianni Cobb               =  -1.80      249  |   -1.86 3072 |   +0.05 1578 |   -9.80 2473 |  SIUE
2774  Jasteven Walker           =  -1.81      118  |   -1.13 2720 |   -0.67 2356 |  -25.91 3145 |  Alabama St.
2775  Jayden Thomas             =  -1.81      165  |   -0.32 1997 |   -1.49 2965 |  -21.23 3060 |  UIW
2776  Adam Boyd                 =  -1.81      250  |   -1.13 2716 |   -0.68 2366 |   -4.18 1977 |  Louisiana Tech
2777  D'Andre Harrison          =  -1.81      207  |   -1.12 2711 |   -0.69 2381 |  -15.09 2833 |  Loyola Maryland
2778  Aleksa Ristic             =  -1.81      162  |   -0.55 2223 |   -1.26 2838 |   -9.53 2448 |  Belmont
2779  Jaden Zimmerman           =  -1.82      153  |   -0.23 1910 |   -1.59 3009 |   -2.42 1792 |  Grand Canyon
2780  Atuka Bakhtadze           =  -1.82      195  |   -0.49 2170 |   -1.32 2874 |   -5.61 2100 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Dionte Neal               =  -1.82      304  |   -0.41 2078 |   -1.41 2926 |  -10.93 2573 |  UNC Greensboro
2782  Xavier Abreu              =  -1.82      214  |   -0.32 1996 |   -1.50 2972 |   -6.24 2158 |  Col. of Charleston
2783  Sean Van Dorn Jr.         =  -1.82      133  |   +0.16 1509 |   -1.98 3132 |  -29.72 3182 |  Southern U.
2784  Ky Pernell                =  -1.83      112  |   -0.16 1840 |   -1.67 3039 |   -0.75 1627 |  Texas St.
2785  Justas Stonkus            =  -1.83      279  |   -0.56 2235 |   -1.27 2843 |   -7.32 2258 |  California Baptist
2786  Greg Grays Jr.            =  -1.83      120  |   -0.88 2522 |   -0.95 2611 |  -21.14 3057 |  Detroit Mercy
2787  JaJuan Nicholls           =  -1.83      203  |   -1.44 2900 |   -0.39 2065 |  -15.39 2844 |  Southern Utah
2788  Marcus Hall               =  -1.83      385  |   +0.16 1516 |   -2.00 3135 |   -7.11 2229 |  Green Bay
2789  Jaylen Cross              =  -1.84      301  |   -1.12 2715 |   -0.72 2391 |   -7.42 2269 |  Coastal Carolina
2790  William Kassi             =  -1.84      149  |   -0.18 1870 |   -1.65 3032 |  -23.38 3103 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Trey Perry                =  -1.84      324  |   -1.31 2831 |   -0.53 2217 |   -8.14 2334 |  Coastal Carolina
2792  Dante Kearse              =  -1.84      226  |   -0.42 2091 |   -1.42 2934 |  -11.84 2635 |  Queens (NC)
2793  Isaiah Dorceus            =  -1.85      159  |   -1.29 2813 |   -0.56 2248 |  -18.85 2986 |  Milwaukee
2794  Ahmad Torrence            =  -1.85      130  |   -1.55 2964 |   -0.30 1955 |  -20.66 3044 |  Norfolk St.
2795  Haki Muhammad II          =  -1.85       91  |   -0.56 2244 |   -1.29 2854 |  -26.92 3160 |  Southeastern La.
2796  Cam Ryans                 =  -1.85      255  |   -1.24 2788 |   -0.61 2300 |  -10.67 2545 |  Austin Peay
2797  Josh Smith                =  -1.85      137  |   -0.57 2247 |   -1.28 2851 |   -4.22 1979 |  Duquesne
2798  Kingston McKoy            =  -1.85      242  |   -1.43 2886 |   -0.43 2108 |   -9.60 2451 |  Colgate
2799  Dan Civello               =  -1.85      142  |   +0.04 1638 |   -1.89 3116 |  -11.66 2618 |  Dartmouth
2800  Cameron McNamee           =  -1.86      234  |   +0.56 1096 |   -2.42 3192 |   -7.69 2291 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Zion Pipkin               =  -1.87      237  |   -1.46 2911 |   -0.40 2076 |  -10.59 2537 |  Sam Houston
2802  Wyatt Nausadis            =  -1.87      235  |   -1.30 2824 |   -0.57 2260 |   -7.67 2289 |  American
2803  Cole Edelen               =  -1.87      140  |   -1.86 3071 |   -0.01 1657 |   -4.58 2009 |  Fairfield
2804  Wilguens Junior Exacte    =  -1.87      355  |   -0.97 2602 |   -0.90 2569 |  -14.22 2787 |  Mount St. Mary's
2805  Rajan Roberts             =  -1.87      138  |   -0.59 2264 |   -1.28 2853 |   -4.13 1967 |  Valparaiso
2806  Chol Machot               =  -1.89      142  |   -1.58 2982 |   -0.30 1962 |   -1.71 1722 |  Georgetown
2807  Daylon Dickerson          =  -1.89      225  |   -0.87 2518 |   -1.02 2668 |   -9.69 2460 |  West Florida
2808  Marquintez Dixon          =  -1.89      141  |   -1.31 2827 |   -0.58 2276 |  -23.84 3110 |  Alabama St.
2809  Meechie White             =  -1.89      178  |   -1.04 2652 |   -0.85 2524 |   -9.67 2457 |  Indiana St.
2810  Ace Flagg                 =  -1.89      339  |   -1.56 2966 |   -0.33 1992 |  -10.49 2529 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Aaron Bliss               =  -1.89      108  |   -0.55 2230 |   -1.34 2884 |  -20.55 3040 |  Utah Tech
2812  Caleb Crawford            =  -1.90      191  |   -0.49 2159 |   -1.42 2933 |  -11.73 2626 |  Maine
2813  Aaron Powell              =  -1.90      212  |   -1.86 3073 |   -0.04 1684 |  -15.86 2866 |  Weber St.
2814  Ezenwa Nwakamma           =  -1.91      168  |   -0.54 2219 |   -1.36 2901 |  -14.97 2829 |  LSU New Orleans
2815  Luke Soden                =  -1.91      273  |   +0.03 1648 |   -1.94 3124 |  -13.83 2764 |  Bucknell
2816  Isaiah Griffin            =  -1.92      287  |   -0.81 2463 |   -1.11 2743 |  -22.98 3095 |  UMES
2817  Kevin McCarthy            =  -1.92      186  |   -0.19 1873 |   -1.74 3057 |  -14.36 2798 |  Army West Point
2818  Elijah Crispin            =  -1.93      122  |   -2.11 3135 |   +0.18 1431 |  -20.57 3042 |  Bryant
2819  Clarence Payia            =  -1.93      109  |   -0.92 2564 |   -1.01 2661 |  -16.55 2902 |  Green Bay
2820  K'Jei Parker              =  -1.94      180  |   -1.62 2998 |   -0.32 1978 |   -9.75 2464 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Trey Simpson              =  -1.94      134  |   -1.59 2990 |   -0.35 2013 |   -9.82 2475 |  Kennesaw St.
2822  KJ Greene                 =  -1.94      371  |   -0.44 2119 |   -1.50 2971 |   -2.10 1757 |  Tulane
2823  Jeremy Nyakundi           =  -1.95      104  |   -1.53 2952 |   -0.42 2093 |  -35.08 3208 |  Ark.-Pine Bluff
2824  Jalen StClair             =  -1.96      146  |   -1.55 2962 |   -0.41 2079 |  -11.22 2591 |  Delaware St.
2825  Micah Davis               =  -1.96       99  |   -0.94 2579 |   -1.02 2669 |  -28.31 3171 |  Winthrop
2826  Stephaun Walker           =  -1.96      240  |   -1.18 2754 |   -0.78 2451 |   -9.88 2480 |  Alabama A&M
2827  Duor Duor                 =  -1.96      236  |   -1.15 2730 |   -0.81 2485 |  -18.68 2981 |  N.C. Central
2828  Andrew Nagy               =  -1.96      257  |   -0.13 1802 |   -1.84 3088 |  -13.12 2722 |  North Dakota St.
2829  Dywane Chess              =  -1.98      263  |   -0.98 2609 |   -1.00 2649 |   -6.84 2208 |  Marist
2830  Christian Matos           =  -1.98      136  |   -0.75 2402 |   -1.24 2819 |   -7.70 2292 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Riley Fox                 =  -1.98      325  |   -1.47 2919 |   -0.51 2196 |   -9.21 2418 |  Yale
2832  Rocco Lamuno              =  -1.99      322  |   -1.24 2785 |   -0.75 2427 |  -13.70 2754 |  Bucknell
2833  Cristian Sanon            =  -1.99      323  |   -1.14 2724 |   -0.85 2516 |  -16.95 2922 |  N.C. Central
2834  David Burnett             =  -1.99      303  |   -1.03 2647 |   -0.96 2623 |  -11.33 2596 |  Navy
2835  Levi Beckwith             =  -1.99      220  |   -1.47 2917 |   -0.52 2206 |  -25.95 3147 |  UMES
2836  Jael Martin               =  -1.99      215  |   -1.01 2638 |   -0.98 2642 |   -8.62 2370 |  CSUN
2837  Will Fowler               =  -1.99      168  |   -1.82 3059 |   -0.18 1832 |  -18.29 2962 |  Canisius
2838  Kyle Morgan               =  -2.00      250  |   -0.82 2472 |   -1.18 2784 |  -13.94 2775 |  Winthrop
2839  Rayzhon Bergersen         =  -2.00      160  |   -1.52 2945 |   -0.49 2171 |   +0.17 1562 |  Boise St.
2840  Quaran McPherson          =  -2.01      183  |   -1.15 2729 |   -0.86 2526 |  -18.86 2988 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Abdullah Amzil            =  -2.01      150  |   -1.53 2951 |   -0.48 2160 |  -17.64 2943 |  Loyola Maryland
2842  Jaden Vance               =  -2.01      135  |   -0.36 2022 |   -1.65 3029 |  -15.72 2862 |  UC San Diego
2843  Brandon McCreesh          =  -2.01      330  |   -1.55 2960 |   -0.47 2151 |  -19.27 2997 |  UIW
2844  Nasir Washington          =  -2.01       90  |   -1.16 2742 |   -0.85 2522 |  -30.23 3191 |  Rider
2845  Daniel Thomas             =  -2.02      313  |   -0.98 2608 |   -1.04 2688 |  -11.00 2578 |  UNC Asheville
2846  Tuscan Onuoha             =  -2.02      106  |   -1.73 3035 |   -0.29 1943 |  -29.08 3177 |  Florida A&M
2847  Cameron Simpson           =  -2.03      148  |   -0.94 2582 |   -1.08 2716 |  -19.94 3020 |  Nicholls
2848  Max Ortega                =  -2.03      101  |   -1.64 3001 |   -0.39 2058 |  -21.76 3072 |  Loyola Maryland
2849  Brock Scholl              =  -2.03      109  |   -1.06 2663 |   -0.97 2633 |  -22.07 3081 |  Omaha
2850  Mason Porter-Brown        =  -2.03      165  |   -1.34 2843 |   -0.69 2376 |   -8.01 2318 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Hunter Caldwell           =  -2.03      216  |   -0.56 2242 |   -1.47 2960 |  -14.08 2781 |  Northern Colo.
2852  Tameron Ferguson          =  -2.04      362  |   -0.06 1743 |   -1.98 3131 |   +2.17 1365 |  Arkansas St.
2853  Damone King               =  -2.04      217  |   -0.48 2154 |   -1.56 2997 |  -12.09 2645 |  Eastern Ky.
2854  Qadir Martin              =  -2.04      168  |   -0.68 2342 |   -1.36 2900 |   -8.31 2348 |  Fairfield
2855  DaJohn Craig              =  -2.04      129  |   -1.26 2799 |   -0.78 2460 |  -14.99 2830 |  Coastal Carolina
2856  Keith Richard             =  -2.05      298  |   -1.92 3089 |   -0.13 1788 |  -11.94 2642 |  Morgan St.
2857  Vasean Allette            =  -2.05      246  |   -1.17 2749 |   -0.87 2541 |  -16.08 2875 |  LIU
2858  Daniel Michelini-Jackson  =  -2.05      250  |   -0.75 2410 |   -1.30 2860 |  -11.38 2600 |  A&M-Corpus Christi
2859  Justin Redmond            =  -2.05      273  |   -0.70 2367 |   -1.35 2891 |  -17.54 2940 |  West Ga.
2860  Doyel Cockrill III        =  -2.06      311  |   -0.91 2542 |   -1.15 2764 |  -14.28 2790 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Jamie Phillips Jr.        =  -2.06      319  |   +0.36 1302 |   -2.42 3193 |  -15.10 2834 |  Jacksonville
2862  Andrej Acimovic           =  -2.06      196  |   -0.87 2513 |   -1.20 2787 |  -12.67 2692 |  Missouri St.
2863  Redd Thompson Jr.         =  -2.06      402  |   -1.11 2707 |   -0.95 2610 |  -13.62 2748 |  Mount St. Mary's
2864  Gustav Knudsen            =  -2.07      307  |   -1.64 3002 |   -0.43 2112 |   -0.52 1613 |  San Francisco
2865  Emmett Marquardt          =  -2.07      283  |   -1.49 2933 |   -0.58 2274 |  -14.04 2778 |  Eastern Wash.
2866  Kaleb Myers               =  -2.08       96  |   -1.59 2987 |   -0.49 2170 |  -21.14 3058 |  New Hampshire
2867  Sean Morgan               =  -2.08      159  |   -0.63 2308 |   -1.44 2948 |  -27.26 3164 |  Stetson
2868  Darren Williams           =  -2.08      241  |   -1.58 2978 |   -0.50 2184 |   -8.90 2403 |  FGCU
2869  Emil Skytta               =  -2.08      142  |   -1.79 3045 |   -0.29 1949 |  -12.97 2707 |  Portland St.
2870  Nathan Amoran             =  -2.08      246  |   -1.79 3044 |   -0.30 1952 |  -15.71 2861 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Jayden Moore              =  -2.09      221  |   -1.67 3012 |   -0.42 2087 |   -8.14 2335 |  North Dakota
2872  Ja'Corey Robinson         =  -2.09      214  |   -1.97 3102 |   -0.12 1785 |  -13.52 2743 |  Radford
2873  Diego Roman               =  -2.09      217  |   -1.53 2955 |   -0.56 2243 |   -7.24 2247 |  South Alabama
2874  Xinyi Li                  =  -2.09      119  |   -1.11 2705 |   -0.98 2643 |  -23.51 3108 |  LIU
2875  Ta'Zir Smith              =  -2.09      276  |   -1.90 3085 |   -0.19 1851 |  -13.06 2714 |  Robert Morris
2876  Cham Okey                 =  -2.10      238  |   -0.68 2345 |   -1.41 2931 |  -13.69 2753 |  LSU New Orleans
2877  Mason Blackwood           =  -2.10      162  |   -0.78 2437 |   -1.32 2870 |   -5.35 2069 |  St. Bonaventure
2878  Anthony Igiede            =  -2.10      349  |   -0.17 1855 |   -1.93 3122 |   -8.59 2367 |  Southern Miss.
2879  Tre Norman                =  -2.11      327  |   -0.69 2360 |   -1.41 2930 |  -16.58 2905 |  Milwaukee
2880  Jordan Wright             =  -2.11      101  |   -1.92 3091 |   -0.19 1842 |  -12.61 2686 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Chris Arias               =  -2.12      251  |   -0.40 2065 |   -1.71 3047 |  -10.17 2503 |  Wofford
2882  Caleb Middleton           =  -2.13      168  |   +0.26 1407 |   -2.39 3187 |  -13.73 2755 |  Coastal Carolina
2883  Dyllan Thompson           =  -2.13      155  |   -0.24 1923 |   -1.89 3113 |  -20.08 3027 |  Weber St.
2884  KJ Tenner                 =  -2.13      344  |   -0.58 2253 |   -1.56 2996 |   -7.33 2260 |  UTSA
2885  Gio Sanford               =  -2.14      197  |   -2.06 3123 |   -0.08 1731 |  -17.22 2930 |  Southeastern La.
2886  Amont'e Allen-Johnson     =  -2.14      326  |   -0.40 2067 |   -1.73 3055 |  -10.80 2560 |  USC Upstate
2887  Danilo Jovanovich         =  -2.14      370  |   +0.16 1515 |   -2.30 3177 |  -16.01 2872 |  Milwaukee
2888  Josh Baldwin              =  -2.14      202  |   -0.71 2380 |   -1.43 2938 |  -14.08 2782 |  William & Mary
2889  Saxby Sunderland          =  -2.14      244  |   -0.94 2586 |   -1.20 2790 |  -26.68 3153 |  Alcorn
2890  Jess Esso Essis           =  -2.14      275  |   -1.57 2972 |   -0.57 2266 |  -13.38 2731 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Damien King               =  -2.14      190  |   -1.49 2927 |   -0.66 2342 |  -17.72 2948 |  Le Moyne
2892  Raysean Johnson           =  -2.15      143  |   -1.50 2938 |   -0.64 2326 |  -18.63 2978 |  FDU
2893  Jaylen Wharton            =  -2.15      127  |   -1.01 2637 |   -1.14 2757 |  -30.07 3186 |  Prairie View
2894  Dom Clay                  =  -2.15      177  |   -2.23 3153 |   +0.07 1552 |  -14.43 2803 |  Lindenwood
2895  Semaj Carter              =  -2.16      103  |   -1.36 2853 |   -0.80 2475 |  -24.84 3127 |  Montana
2896  Dylan Veillette           =  -2.16      110  |   -1.00 2624 |   -1.16 2768 |  -19.54 3006 |  Merrimack
2897  Caleb Cameron             =  -2.17      324  |   -0.89 2533 |   -1.28 2850 |  -25.71 3141 |  Mississippi Val.
2898  Raphel Laurent            =  -2.17      278  |   -1.32 2837 |   -0.85 2511 |  -11.35 2597 |  Central Conn. St.
2899  Terrence Hampton Jr.      =  -2.17      169  |   -1.47 2920 |   -0.70 2385 |  -25.08 3134 |  Alabama St.
2900  Christian Thompson        =  -2.17      100  |   -1.70 3025 |   -0.46 2147 |  -19.23 2995 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Will Gerdes               =  -2.17      124  |   -1.08 2683 |   -1.10 2731 |  -18.66 2979 |  UNI
2902  Nick Richart              =  -2.17      137  |   -0.84 2487 |   -1.34 2883 |  -12.23 2659 |  California Baptist
2903  Jacob Wassler             =  -2.18      279  |   -0.27 1951 |   -1.91 3120 |  -11.64 2616 |  Bellarmine
2904  Austin Ball               =  -2.18      190  |   -1.30 2826 |   -0.88 2547 |  -13.90 2771 |  Eastern Ky.
2905  Miles Rose                =  -2.18      187  |   +0.44 1231 |   -2.62 3206 |  -11.89 2638 |  UAlbany
2906  Roman Miller              =  -2.19      126  |   -0.70 2368 |   -1.49 2964 |  -28.56 3173 |  Stetson
2907  Daeshun Ruffin            =  -2.19      215  |   -2.14 3140 |   -0.05 1691 |  -28.16 3170 |  Jackson St.
2908  Christian Jones           =  -2.20      370  |   -0.82 2475 |   -1.37 2907 |   -4.54 2002 |  UMass Lowell
2909  Ty Bevins                 =  -2.20      303  |   -0.31 1989 |   -1.89 3110 |  -17.69 2946 |  Rider
2910  Jamari Piercy             =  -2.20      245  |   -1.82 3058 |   -0.38 2050 |  -19.61 3008 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Keziah Ekissi             =  -2.21      234  |   -1.00 2628 |   -1.21 2799 |   -7.62 2286 |  CSUN
2912  Kevin Stubblefield Jr     =  -2.21      204  |   -2.09 3131 |   -0.12 1781 |  -12.56 2682 |  Missouri St.
2913  Brett Wright              =  -2.21      192  |   -0.40 2063 |   -1.81 3078 |  -13.03 2712 |  Long Beach St.
2914  Yakhya Diop               =  -2.22      266  |   -1.58 2980 |   -0.64 2324 |  -14.31 2793 |  Mount St. Mary's
2915  Kam Wylie                 =  -2.22      144  |   -1.26 2800 |   -0.96 2618 |  -23.21 3100 |  Rider
2916  Mark Lavrenov             =  -2.23      241  |   -1.97 3104 |   -0.25 1900 |  -12.11 2650 |  New Mexico St.
2917  Kenneth Chime             =  -2.23      271  |   -0.56 2240 |   -1.67 3038 |  -18.78 2983 |  West Ga.
2918  Isaiah Coleman            =  -2.23      190  |   +0.04 1642 |   -2.27 3174 |  -10.57 2533 |  UTSA
2919  Iker Garmendia            =  -2.23      167  |   -1.54 2959 |   -0.69 2374 |  -13.09 2717 |  Elon
2920  Cameron Johnson           =  -2.23      281  |   -2.33 3165 |   +0.10 1529 |  -16.08 2877 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Coen Collier              =  -2.24      180  |   -2.19 3148 |   -0.05 1685 |  -14.72 2815 |  USC Upstate
2922  Myles Parker              =  -2.24      152  |   -2.08 3130 |   -0.15 1803 |  -10.74 2552 |  Marist
2923  Justyn Fernandez          =  -2.24      243  |   -1.50 2937 |   -0.74 2412 |   -5.58 2092 |  UAB
2924  Warren Marshall IV        =  -2.24      293  |   -0.43 2105 |   -1.81 3076 |  -18.86 2987 |  Oakland
2925  Jonas Zilinskas           =  -2.25      137  |   -0.92 2559 |   -1.32 2877 |  -13.87 2768 |  California Baptist
2926  Davis Bynum               =  -2.25      149  |   -1.68 3017 |   -0.57 2255 |  -26.25 3151 |  Prairie View
2927  Jalen Carruth             =  -2.25      105  |   -0.12 1796 |   -2.12 3158 |  -19.22 2994 |  Alabama A&M
2928  Spence Sims               =  -2.25      386  |   -0.07 1763 |   -2.17 3164 |  -11.39 2601 |  Winthrop
2929  Seth Hubbard              =  -2.25      295  |   -0.94 2580 |   -1.31 2864 |  -13.42 2734 |  Hampton
2930  JJ Starling               =  -2.25      281  |   -1.50 2934 |   -0.75 2433 |   -8.80 2388 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Jacob Daniels             =  -2.25      283  |   -0.53 2207 |   -1.72 3048 |   -9.38 2438 |  Wofford
2932  Jhace Johnson             =  -2.25      234  |   -1.73 3033 |   -0.52 2211 |  -13.68 2752 |  Central Conn. St.
2933  Ethan Blackmon            =  -2.25      126  |   -1.74 3037 |   -0.51 2197 |  -13.01 2711 |  Louisiana Tech
2934  Rocco Awad                =  -2.26      230  |   -2.67 3195 |   +0.41 1164 |  -17.00 2924 |  NJIT
2935  Mike Williams             =  -2.27      295  |   -2.28 3161 |   +0.01 1628 |  -25.07 3133 |  Jackson St.
2936  Daniel Johnson            =  -2.27      258  |   -0.87 2516 |   -1.40 2923 |  -19.53 3005 |  Bethune-Cookman
2937  Aris Rodriguez            =  -2.27      197  |   -1.37 2860 |   -0.90 2570 |  -14.94 2826 |  Utah Tech
2938  Marsai Mason              =  -2.27      211  |   -2.49 3181 |   +0.22 1392 |  -13.81 2763 |  Lindenwood
2939  Taj Bryant                =  -2.28      259  |   -2.82 3206 |   +0.54 1029 |  -21.09 3053 |  Wagner
2940  Anthony Breland           =  -2.28      184  |   -1.02 2646 |   -1.25 2832 |  -18.31 2963 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jalen Griffith            =  -2.28      161  |   -1.49 2928 |   -0.80 2472 |  -19.70 3013 |  Eastern Wash.
2942  Julius Gizzi              =  -2.28      170  |   -0.91 2543 |   -1.38 2909 |  -17.03 2925 |  Bellarmine
2943  Latif Diouf               =  -2.28      207  |   -0.56 2236 |   -1.72 3051 |   -8.21 2344 |  Kent St.
2944  Darius Lopes              =  -2.29      310  |   -1.87 3077 |   -0.42 2092 |  -11.22 2592 |  Maine
2945  Baasil Saunders           =  -2.29      239  |   -2.27 3160 |   -0.02 1667 |  -19.93 3018 |  Coppin St.
2946  Jack Sullivan             =  -2.29      259  |   -1.04 2658 |   -1.25 2831 |  -11.67 2619 |  Yale
2947  Tanner Cuff               =  -2.30      176  |   -1.20 2762 |   -1.10 2738 |   -4.99 2043 |  Hawaii
2948  Kaden Brown               =  -2.30      265  |   -2.39 3174 |   +0.09 1539 |  -11.77 2627 |  Southern Ind.
2949  Sayed Sayed               =  -2.31      142  |   -2.56 3187 |   +0.26 1348 |  -24.55 3122 |  Texas Southern
2950  Hunter Adam               =  -2.31      384  |   -1.04 2657 |   -1.27 2841 |   -8.67 2374 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Jakai Sanders             =  -2.31      209  |   -1.59 2984 |   -0.73 2400 |  -18.55 2975 |  Monmouth
2952  Tyler Ringgold            =  -2.31      281  |   -0.22 1904 |   -2.10 3150 |   -4.30 1987 |  Tulane
2953  Jamyron Keller            =  -2.31      239  |   -1.89 3082 |   -0.42 2094 |  -11.37 2599 |  Louisiana
2954  Cayden Ward               =  -2.31      180  |   -0.42 2090 |   -1.90 3119 |  -18.75 2982 |  Cal Poly
2955  Brady Loughlin            =  -2.32      292  |   -1.44 2898 |   -0.87 2542 |   -6.44 2180 |  Brown
2956  AJ Dixon                  =  -2.32      113  |   -1.00 2623 |   -1.32 2875 |  -16.65 2909 |  Utah Valley
2957  Mason Abittan             =  -2.32      294  |   -0.46 2138 |   -1.86 3101 |  -15.52 2850 |  Weber St.
2958  Brendan Johnson           =  -2.33      403  |   -1.35 2852 |   -0.97 2632 |  -18.47 2974 |  Coppin St.
2959  DJ Davis                  =  -2.33      173  |   -1.12 2714 |   -1.21 2798 |  -27.13 3163 |  Jackson St.
2960  Luke Jungers              =  -2.33      250  |   -1.57 2970 |   -0.76 2442 |   -7.36 2263 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Petar Ivancic             =  -2.34      119  |   -1.72 3032 |   -0.62 2303 |  -10.13 2496 |  CSU Bakersfield
2962  Macarhy Morris            =  -2.34      332  |   -0.97 2600 |   -1.37 2904 |  -15.42 2845 |  Idaho St.
2963  Kyrell Shaw               =  -2.34      143  |   -0.64 2309 |   -1.71 3046 |  -20.20 3030 |  Morehead St.
2964  Sebastien Emenalo         =  -2.34      185  |   -1.45 2902 |   -0.89 2560 |  -17.51 2939 |  Loyola Maryland
2965  De'Undrae Perteete        =  -2.34      159  |   -1.53 2956 |   -0.81 2483 |  -14.57 2807 |  UC Riverside
2966  Hussain Williams          =  -2.35      218  |   -0.98 2611 |   -1.37 2905 |  -19.85 3016 |  Coppin St.
2967  Jamias Ferere             =  -2.36      190  |   +0.40 1271 |   -2.75 3214 |  -19.99 3021 |  Gardner-Webb
2968  Jozohn Price              =  -2.36      129  |   -0.71 2379 |   -1.65 3025 |  -26.74 3157 |  N.C. Central
2969  Tybo Bailey               =  -2.36      197  |   -1.27 2805 |   -1.09 2724 |  -16.69 2912 |  Southeastern La.
2970  Jaxson Whitaker           =  -2.37      295  |   +0.03 1659 |   -2.39 3188 |  -12.17 2651 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Jamai Felt                =  -2.37      139  |   -1.40 2874 |   -0.97 2631 |  -14.66 2813 |  Little Rock
2972  Luke Kearney              =  -2.37      147  |   -0.44 2117 |   -1.93 3121 |  -16.64 2908 |  Portland St.
2973  Alfred Worrell Jr.        =  -2.38      332  |   -1.43 2889 |   -0.94 2604 |  -12.90 2703 |  Morgan St.
2974  Jaylin Payne              =  -2.38      106  |   -1.45 2901 |   -0.93 2592 |  -12.77 2697 |  FIU
2975  Miles Webb                =  -2.38      273  |   -0.77 2428 |   -1.62 3014 |  -12.90 2704 |  USC Upstate
2976  Jake Lemelman             =  -2.38      408  |   -0.85 2495 |   -1.54 2986 |  -14.51 2805 |  Mercyhurst
2977  Kameron Tinsley           =  -2.39      289  |   -0.73 2388 |   -1.65 3033 |   -5.90 2135 |  IU Indy
2978  Tyler Jones               =  -2.39      411  |   -2.25 3157 |   -0.14 1792 |  -10.12 2495 |  UAlbany
2979  Favour Aire               =  -2.39      108  |   -1.75 3038 |   -0.64 2322 |  -30.71 3193 |  Coppin St.
2980  Olavi Suutela             =  -2.39      135  |   -0.67 2337 |   -1.72 3049 |  -16.00 2870 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Elijah Mitchell           =  -2.41      254  |   -1.52 2950 |   -0.88 2549 |  -23.47 3105 |  Prairie View
2982  Derrian Ford              =  -2.41      327  |   -0.39 2057 |   -2.01 3140 |   -5.86 2133 |  Temple
2983  Aaron Hall                =  -2.42      100  |   -1.95 3097 |   -0.47 2154 |  -33.94 3206 |  Southern U.
2984  John Roland               =  -2.42      106  |   -1.00 2626 |   -1.42 2937 |  -23.13 3098 |  William & Mary
2985  Shay Stephens             =  -2.43      254  |   -0.97 2604 |   -1.45 2954 |  -15.36 2843 |  Western Ill.
2986  Jaiden Feroah             =  -2.43      323  |   -1.66 3010 |   -0.77 2445 |  -16.17 2884 |  Southern Utah
2987  Trey Brown                =  -2.43      288  |   -2.18 3146 |   -0.25 1898 |  -19.71 3014 |  N.C. Central
2988  Mike Loughnane            =  -2.45      370  |   -0.73 2386 |   -1.72 3050 |   -6.59 2188 |  Northeastern
2989  Ryan Pettis               =  -2.46      164  |   -2.05 3119 |   -0.41 2080 |  -25.07 3131 |  Wagner
2990  Quron Elliott             =  -2.46      283  |   +0.06 1620 |   -2.52 3203 |   -8.70 2378 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Jinwoo Kim                =  -2.46      335  |   -0.90 2541 |   -1.56 2998 |  -11.68 2620 |  Navy
2992  Ken Walker                =  -2.47      156  |   -0.93 2573 |   -1.53 2985 |  -17.37 2933 |  Saint Peter's
2993  Josiah Coleman            =  -2.47      290  |   -3.61 3225 |   +1.14  516 |   -9.80 2474 |  New Hampshire
2994  Pearse McGuinn            =  -2.48      106  |   -0.23 1919 |   -2.25 3172 |  -25.72 3142 |  Stonehill
2995  Justin Jones              =  -2.48      256  |   -2.21 3151 |   -0.27 1918 |  -19.39 3001 |  Norfolk St.
2996  Zine Eddine Bedri         =  -2.48      148  |   -0.59 2263 |   -1.90 3118 |   -7.02 2223 |  San Jose St.
2997  Jordan Muller             =  -2.49      314  |   -0.47 2144 |   -2.02 3141 |   -7.72 2295 |  California Baptist
2998  Camden Thompson           =  -2.49      213  |   -0.99 2620 |   -1.50 2976 |  -22.55 3090 |  Oakland
2999  Elijah Hernandez          =  -2.50      125  |   -1.89 3084 |   -0.60 2291 |  -41.24 3222 |  Ark.-Pine Bluff
3000  Ayden Carter              =  -2.50      224  |   -0.40 2061 |   -2.10 3151 |  -18.80 2984 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  John St. Germain III      =  -2.50      139  |   -2.07 3126 |   -0.43 2110 |  -20.79 3048 |  Holy Cross
3002  Manning Shareef           =  -2.50      179  |   -1.06 2671 |   -1.45 2952 |  -17.37 2935 |  Northern Colo.
3003  U-Mier Graham             =  -2.51      337  |   -1.92 3090 |   -0.59 2287 |  -12.11 2648 |  UAlbany
3004  Guzman Vasilic            =  -2.52      218  |   -0.87 2517 |   -1.65 3026 |  -16.40 2895 |  Cal Poly
3005  Michael Collins           =  -2.53      180  |   -0.64 2310 |   -1.89 3109 |   -7.29 2254 |  Lamar University
3006  Devon Malcolm             =  -2.53      140  |   -3.28 3221 |   +0.75  838 |  -14.94 2827 |  UC Riverside
3007  Cade Orness               =  -2.53      167  |   -2.17 3144 |   -0.36 2030 |  -20.36 3036 |  Mount St. Mary's
3008  Tai Hamilton              =  -2.54      109  |   -1.91 3087 |   -0.63 2316 |  -23.98 3113 |  Winthrop
3009  Kelcy Phipps              =  -2.54      259  |   -1.44 2897 |   -1.09 2730 |  -12.91 2705 |  UNC Asheville
3010  Jackson Seastrunk         =  -2.54      116  |   -0.74 2400 |   -1.80 3074 |  -18.35 2965 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Anton Safin               =  -2.54       97  |   -1.22 2774 |   -1.32 2872 |  -20.62 3043 |  California Baptist
3012  Riley Parker              =  -2.54      337  |   -1.61 2994 |   -0.93 2594 |  -10.18 2504 |  Portland
3013  Nick Jones                =  -2.54      218  |   -0.91 2550 |   -1.63 3018 |  -16.12 2882 |  LSU New Orleans
3014  Darius Livingston         =  -2.54      322  |   -2.22 3152 |   -0.32 1972 |  -14.80 2819 |  Robert Morris
3015  Ace Valentine             =  -2.55      244  |   -0.94 2581 |   -1.60 3010 |  -16.76 2913 |  Robert Morris
3016  Adam Tokpah               =  -2.55      186  |   -2.63 3190 |   +0.08 1542 |  -30.83 3195 |  Alcorn
3017  Cahmai Crosby             =  -2.55      256  |   -1.46 2909 |   -1.09 2723 |  -16.80 2914 |  Omaha
3018  Deandre Jones             =  -2.55      169  |   -1.66 3009 |   -0.89 2558 |  -20.97 3051 |  Cleveland St.
3019  Devin Dinkins             =  -2.56      150  |   -1.61 2997 |   -0.94 2602 |  -11.42 2602 |  Delaware
3020  Shelton Henton            =  -2.56      171  |   -0.98 2607 |   -1.58 3007 |  -11.45 2605 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Deven Bates               =  -2.56       93  |   -1.21 2771 |   -1.35 2892 |  -18.92 2990 |  Louisiana Tech
3022  Tanner Vogel              =  -2.57      220  |   -0.19 1882 |   -2.37 3186 |  -24.14 3116 |  Eastern Ill.
3023  Keith McKnight            =  -2.57      321  |   -0.68 2344 |   -1.89 3112 |   -9.11 2411 |  Quinnipiac
3024  Jo Van Buggenhout         =  -2.57       92  |   -1.53 2953 |   -1.04 2687 |  -21.61 3070 |  Sacred Heart
3025  Chandler Thomas           =  -2.57       99  |   -1.11 2704 |   -1.46 2958 |  -29.85 3184 |  N.C. Central
3026  Justin Hinds              =  -2.58      144  |   -0.99 2617 |   -1.59 3008 |  -11.59 2611 |  Air Force
3027  Trenton Walters           =  -2.58       94  |   -1.79 3046 |   -0.78 2463 |  -26.76 3158 |  Niagara
3028  B.J. Davis-Ray            =  -2.58      367  |   -1.85 3068 |   -0.73 2406 |   -9.06 2408 |  Northern Ky.
3029  Rontavious Blackshear     =  -2.58      109  |   -1.52 2948 |   -1.06 2698 |  -21.58 3068 |  Niagara
3030  Jayden Kelsey             =  -2.58      168  |   -1.33 2840 |   -1.25 2828 |  -12.46 2675 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Makoi Mabor Makoi         =  -2.59      241  |   -1.72 3027 |   -0.87 2536 |  -15.82 2864 |  Mercer
3032  Jovan Ristic              =  -2.59      278  |   -2.19 3147 |   -0.40 2068 |  -14.36 2799 |  UMBC
3033  Darrae Goodwin            =  -2.60      341  |   -1.65 3007 |   -0.95 2615 |  -20.05 3026 |  UIW
3034  Kedrick Osby              =  -2.61      255  |   -1.60 2992 |   -1.01 2663 |  -15.49 2849 |  LSU New Orleans
3035  DeAndre Williams          =  -2.61      376  |   -0.76 2417 |   -1.85 3098 |  -11.81 2631 |  Maine
3036  Kieran Mullen             =  -2.63      149  |   -1.99 3106 |   -0.64 2320 |  -11.02 2579 |  Fla. Atlantic
3037  Christian Valarezo        =  -2.64      162  |   -0.54 2217 |   -2.10 3152 |  -15.61 2854 |  West Florida
3038  Jeremiah Kwarteng         =  -2.64      256  |   -1.69 3021 |   -0.95 2607 |  -15.61 2853 |  Morgan St.
3039  Cornelius Robinson Jr.    =  -2.64      183  |   -1.69 3020 |   -0.95 2612 |  -19.42 3003 |  Hampton
3040  Jeromy Davis              =  -2.65      259  |   -0.75 2409 |   -1.89 3117 |   -8.90 2401 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jason Kimbrough Jr.       =  -2.65      311  |   -0.58 2261 |   -2.06 3148 |  -21.16 3059 |  Texas Southern
3042  Angel Montas Jr.          =  -2.65      295  |   -0.83 2482 |   -1.82 3081 |   -9.83 2477 |  Toledo
3043  Langston Reynolds         =  -2.65      293  |   -1.42 2883 |   -1.23 2818 |  -13.73 2757 |  Northern Colo.
3044  Andrew Austin             =  -2.66       98  |   -1.80 3050 |   -0.86 2527 |  -29.25 3178 |  Eastern Ill.
3045  JJ Kelly                  =  -2.66      273  |   -1.23 2782 |   -1.43 2940 |  -10.80 2561 |  UTSA
3046  Jordan Pennick            =  -2.67      308  |   -1.14 2721 |   -1.54 2987 |  -10.21 2508 |  Navy
3047  Tayeshawn Cunningham-Pemb =  -2.68      248  |   -1.42 2884 |   -1.26 2834 |  -10.39 2525 |  Quinnipiac
3048  Ewan Steele               =  -2.69      129  |   -2.14 3138 |   -0.56 2245 |  -25.34 3136 |  Stonehill
3049  Trevor Hennig             =  -2.69      221  |   -1.29 2819 |   -1.40 2925 |   -7.06 2227 |  ETSU
3050  Titas Sargiunas           =  -2.70      352  |   -0.83 2481 |   -1.86 3103 |  -12.59 2684 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Caleb Williams            =  -2.70      253  |   -0.83 2485 |   -1.86 3102 |  -18.36 2967 |  Jacksonville
3052  KyeRon Lindsay-Martin     =  -2.70      157  |   -0.02 1708 |   -2.68 3211 |  -13.49 2739 |  UAB
3053  Alex Montes               =  -2.70      157  |   -0.86 2503 |   -1.84 3093 |  -27.83 3169 |  Florida A&M
3054  Victor Vanderstraeten     =  -2.71      411  |   -1.48 2925 |   -1.23 2807 |  -14.30 2792 |  NJIT
3055  Sadiku Ibine Ayo          =  -2.72      197  |   -0.98 2605 |   -1.74 3061 |  -11.19 2589 |  Iona
3056  Aaron Davis               =  -2.72      177  |   -2.17 3143 |   -0.56 2238 |  -19.19 2993 |  Hampton
3057  Ty Francis                =  -2.73      293  |   -2.78 3203 |   +0.05 1576 |  -14.37 2801 |  Le Moyne
3058  Ibrahima Traore           =  -2.73      253  |   -2.21 3150 |   -0.52 2208 |  -14.05 2779 |  Morgan St.
3059  Roderick Williams Jr      =  -2.74      144  |   -1.23 2780 |   -1.51 2977 |  -15.47 2848 |  South Alabama
3060  Geon Hutchins             =  -2.74      180  |   -1.89 3083 |   -0.85 2517 |  -16.47 2899 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Royal Blue Smith          =  -2.74      130  |   -0.91 2553 |   -1.83 3085 |  -10.14 2499 |  Arkansas St.
3062  Dramane Camara            =  -2.75      245  |   -0.88 2529 |   -1.87 3105 |  -20.02 3023 |  Norfolk St.
3063  Antonio Baker Jr.         =  -2.75       96  |   -0.71 2372 |   -2.05 3145 |  -37.43 3214 |  Florida A&M
3064  Jaden Smith               =  -2.76      163  |   -1.78 3043 |   -0.98 2640 |  -17.37 2932 |  Ball St.
3065  Daniel Ntambwe            =  -2.76      185  |   -1.82 3056 |   -0.95 2606 |  -20.03 3025 |  Eastern Ill.
3066  Nigel Thomas              =  -2.77      130  |   -1.72 3031 |   -1.05 2690 |  -36.44 3212 |  Alcorn
3067  Jude Haigh                =  -2.79      143  |   -1.44 2894 |   -1.35 2894 |  -22.38 3088 |  Holy Cross
3068  Carlos Lopez              =  -2.80       92  |   -0.79 2438 |   -2.01 3139 |  -25.53 3139 |  Hofstra
3069  Cam Amboree               =  -2.80      165  |   -0.82 2474 |   -1.98 3129 |  -30.71 3194 |  Southern U.
3070  Eddie Cooke III           =  -2.81      223  |   -3.16 3218 |   +0.35 1238 |  -17.13 2927 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Tyler Weaver              =  -2.81      133  |   -1.65 3005 |   -1.16 2772 |  -16.55 2903 |  Utah Valley
3072  Jah-Mel Bruce             =  -2.81      185  |   -1.35 2851 |   -1.46 2957 |  -20.31 3032 |  Nicholls
3073  Devon Arlington           =  -2.82      227  |   -2.44 3178 |   -0.38 2044 |  -16.21 2886 |  Stonehill
3074  London Maiden             =  -2.82      216  |   -2.23 3154 |   -0.58 2278 |  -20.95 3050 |  Detroit Mercy
3075  Joel Mokweza              =  -2.88       89  |   -0.62 2288 |   -2.26 3173 |  -40.52 3220 |  Florida A&M
3076  Kahlil Singleton          =  -2.89      302  |   -1.40 2876 |   -1.49 2966 |  -14.58 2808 |  LSU New Orleans
3077  Joshua DeCady             =  -2.89      285  |   -1.27 2806 |   -1.62 3015 |  -12.74 2694 |  Hofstra
3078  Drey Carter               =  -2.91      204  |   -0.20 1886 |   -2.71 3212 |  -20.68 3046 |  North Ala.
3079  Chris Fields Jr.          =  -2.91      422  |   -0.59 2262 |   -2.33 3182 |  -19.83 3015 |  Oakland
3080  Mark Butler               =  -2.91      310  |   -1.26 2794 |   -1.66 3035 |  -20.36 3035 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Khalil Williams           =  -2.92      271  |   -1.50 2935 |   -1.42 2932 |  -15.22 2836 |  Le Moyne
3082  Tyler Spratt              =  -2.92      259  |   -1.57 2971 |   -1.35 2895 |  -20.53 3039 |  Detroit Mercy
3083  Devin Booker              =  -2.92      239  |   -1.25 2793 |   -1.67 3040 |  -12.62 2688 |  La Salle
3084  Jayden Mott               =  -2.94      167  |   -1.98 3105 |   -0.95 2614 |  -19.68 3012 |  Central Conn. St.
3085  Augustine Ekwe            =  -2.94      358  |   -1.96 3101 |   -0.98 2638 |  -16.90 2918 |  Weber St.
3086  Kendall Blue              =  -2.94      199  |   -0.49 2166 |   -2.45 3196 |   -7.00 2221 |  St. Thomas (MN)
3087  Justin Page               =  -2.94      194  |   -0.70 2363 |   -2.24 3171 |  -29.95 3185 |  Southern U.
3088  Willie Foster             =  -2.94      223  |   -1.57 2976 |   -1.37 2903 |  -16.09 2879 |  Northern Ky.
3089  Keenan Garner             =  -2.94      308  |   -0.57 2249 |   -2.37 3185 |  -12.82 2701 |  Central Mich.
3090  Tayshaun Wells            =  -2.95      214  |   -1.59 2991 |   -1.36 2896 |  -21.34 3061 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Joel Cwik                 =  -2.97      198  |   -2.01 3112 |   -0.95 2613 |  -22.69 3092 |  Winthrop
3092  Denver Anglin             =  -2.98      344  |   -0.81 2466 |   -2.17 3161 |   -9.96 2486 |  Merrimack
3093  Xavier Istomin-Monroe     =  -2.99      148  |   -0.99 2612 |   -2.00 3137 |  -28.67 3174 |  Detroit Mercy
3094  Jacoi Hutchinson          =  -2.99      319  |   -1.76 3039 |   -1.22 2806 |  -11.31 2595 |  Troy
3095  Khayri Dunn               =  -2.99      210  |   -0.58 2252 |   -2.41 3190 |  -17.48 2937 |  UNC Asheville
3096  Paul McMillan IV          =  -3.00      271  |   -1.31 2830 |   -1.69 3044 |  -23.37 3102 |  Alabama St.
3097  Jaden Ellis               =  -3.00      132  |   -1.47 2922 |   -1.53 2982 |  -18.67 2980 |  Army West Point
3098  James Dyson-Merwe         =  -3.01       97  |   -1.28 2812 |   -1.73 3052 |  -23.05 3096 |  Evansville
3099  Teon Tindal               =  -3.01      138  |   -1.23 2779 |   -1.79 3071 |  -19.37 3000 |  South Carolina St.
3100  Chase Rawlins             =  -3.02      244  |   -2.10 3132 |   -0.92 2585 |   -5.38 2073 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Ryan Archey               =  -3.02      181  |   -1.25 2791 |   -1.77 3065 |  -23.48 3107 |  N.C. Central
3102  Kaden Rickard             =  -3.03      141  |   -1.42 2882 |   -1.61 3011 |   -9.85 2478 |  Kennesaw St.
3103  Jordan Skyers             =  -3.04      379  |   -1.39 2866 |   -1.65 3028 |  -17.59 2941 |  Norfolk St.
3104  Julien Smith              =  -3.04      121  |   -3.15 3216 |   +0.11 1501 |  -25.58 3140 |  Mount St. Mary's
3105  Cole Farrell              =  -3.04      212  |   -2.00 3109 |   -1.04 2682 |  -16.07 2874 |  Niagara
3106  Kehlin Farooq             =  -3.05      253  |   -0.55 2231 |   -2.50 3201 |  -23.90 3111 |  Texas Southern
3107  Bobby Gardner             =  -3.05      347  |   -2.03 3114 |   -1.03 2675 |  -25.02 3130 |  UMES
3108  Jayme Mitchell Jr.        =  -3.06      153  |   -2.77 3201 |   -0.29 1945 |  -22.13 3083 |  Hampton
3109  Noah Limol                =  -3.06      143  |   -1.88 3080 |   -1.18 2780 |  -24.08 3115 |  Mount St. Mary's
3110  Cortez Graham-Howard      =  -3.06      136  |   -1.68 3019 |   -1.38 2912 |  -28.85 3175 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Kobe Edwards              =  -3.06      100  |   -1.41 2878 |   -1.66 3034 |  -21.91 3077 |  Col. of Charleston
3112  Arman Madi                =  -3.09      120  |   -2.20 3149 |   -0.89 2553 |  -24.57 3124 |  Sacramento St.
3113  Shaedon Simpson           =  -3.09      120  |   -1.87 3076 |   -1.23 2812 |  -23.95 3112 |  Saint Peter's
3114  Alphonzo Billups III      =  -3.10      358  |   -1.15 2728 |   -1.95 3126 |   -7.48 2271 |  Longwood
3115  Christian Richardson      =  -3.10      183  |   -0.98 2606 |   -2.12 3157 |  -37.55 3215 |  Alcorn
3116  Gabe Pickens              =  -3.10      121  |   -1.45 2904 |   -1.65 3030 |  -22.48 3089 |  New Mexico St.
3117  Daveyon Lydner            =  -3.12      144  |   -1.79 3047 |   -1.32 2876 |  -26.73 3156 |  Coppin St.
3118  Trent Edwards             =  -3.12      324  |   -2.98 3213 |   -0.14 1798 |  -14.65 2812 |  Morgan St.
3119  Tyrell Bowles             =  -3.12      272  |   -2.50 3182 |   -0.62 2310 |  -17.67 2944 |  LIU
3120  Devin Davenport           =  -3.13      133  |   -1.88 3079 |   -1.25 2830 |  -33.00 3203 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Rob Diaz III              =  -3.14      303  |   -1.08 2685 |   -2.06 3147 |  -14.20 2786 |  North Dakota St.
3122  Calvin Sirmans            =  -3.16      297  |   -1.27 2802 |   -1.89 3115 |  -31.24 3198 |  Alcorn
3123  Devin Ceaser              =  -3.17      225  |   -2.66 3193 |   -0.51 2199 |  -16.94 2921 |  UMBC
3124  Godswill Erheriene        =  -3.19      317  |   -1.08 2684 |   -2.11 3156 |  -21.43 3065 |  UIW
3125  John Kelly                =  -3.19      260  |   -2.62 3188 |   -0.57 2261 |  -18.92 2991 |  NJIT
3126  Armari Carraway           =  -3.19      139  |   -1.18 2751 |   -2.01 3138 |  -27.03 3162 |  Chicago St.
3127  Juaquin Dixon             =  -3.19      168  |   -2.35 3169 |   -0.85 2514 |  -24.32 3118 |  West Ga.
3128  Lance Stone               =  -3.19      222  |   -1.55 2961 |   -1.65 3027 |  -22.24 3084 |  Detroit Mercy
3129  Josiah Dunham             =  -3.20      189  |   -1.68 3015 |   -1.52 2980 |  -18.84 2985 |  Southern Ind.
3130  Khalil Farmer             =  -3.22      331  |   -1.33 2841 |   -1.89 3107 |  -19.93 3019 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Tymias Williams           =  -3.23      333  |   -1.94 3095 |   -1.29 2857 |  -27.68 3168 |  Mississippi Val.
3132  Chase Dawson              =  -3.24      337  |   -0.77 2430 |   -2.47 3199 |  -14.06 2780 |  Morehead St.
3133  Tristen Wilson            =  -3.26      342  |   -2.25 3155 |   -1.01 2662 |  -15.67 2858 |  Holy Cross
3134  Zach Kraft                =  -3.27      258  |   -1.06 2667 |   -2.21 3167 |  -10.76 2555 |  North Dakota
3135  Tory James Jr.            =  -3.29      204  |   -1.61 2995 |   -1.68 3043 |  -31.20 3197 |  Mississippi Val.
3136  Nathan Ojukwu             =  -3.30      130  |   -1.00 2629 |   -2.30 3178 |  -25.98 3148 |  Northwestern St.
3137  DeAndre Craig             =  -3.32      307  |   -0.54 2220 |   -2.78 3215 |  -10.34 2521 |  Purdue Fort Wayne
3138  Marko Markovic            =  -3.33      105  |   -2.55 3184 |   -0.79 2466 |  -30.08 3187 |  East Texas A&M
3139  Matt Anglo                =  -3.33      146  |   -1.18 2752 |   -2.15 3160 |  -35.46 3211 |  Mississippi Val.
3140  Clarence Massamba         =  -3.34      250  |   -1.95 3099 |   -1.39 2918 |   -5.44 2076 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Tajae Jones               =  -3.34      176  |   -2.62 3189 |   -0.73 2401 |  -30.11 3188 |  Wagner
3142  Ralph Martino Jr.         =  -3.34      211  |   -1.45 2905 |   -1.89 3111 |  -28.86 3176 |  Florida A&M
3143  Everett Barnes            =  -3.36      163  |   -2.25 3156 |   -1.11 2744 |  -23.26 3101 |  Loyola Maryland
3144  Khalil Badru              =  -3.38      225  |   -0.47 2145 |   -2.91 3219 |  -14.29 2791 |  Vermont
3145  Jermaine Coleman          =  -3.40      132  |   -1.83 3063 |   -1.57 3001 |  -26.56 3152 |  Youngstown St.
3146  Tafara Gapare             =  -3.40      310  |   -2.51 3183 |   -0.90 2561 |  -20.92 3049 |  Coppin St.
3147  Bahsil Laster             =  -3.40      362  |   -1.67 3011 |   -1.73 3054 |  -18.55 2976 |  Norfolk St.
3148  Victor Ezeh               =  -3.41      276  |   -2.74 3197 |   -0.68 2358 |  -25.77 3143 |  UMES
3149  Ben Kalonji               =  -3.42      221  |   -2.64 3192 |   -0.77 2450 |  -21.90 3076 |  Chicago St.
3150  Gideon Ekukwai            =  -3.44      190  |   -1.30 2820 |   -2.14 3159 |  -15.15 2835 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Mike James                =  -3.44      225  |   -1.80 3051 |   -1.64 3022 |  -27.62 3166 |  Alabama St.
3152  Danny Stephens            =  -3.45      239  |   -2.55 3186 |   -0.90 2565 |  -16.42 2896 |  Western Ill.
3153  Anthony Arrington, Jr.    =  -3.45      316  |   -1.35 2850 |   -2.10 3155 |  -18.34 2964 |  Mount St. Mary's
3154  Andre Pasha               =  -3.47      298  |   -2.41 3175 |   -1.06 2699 |  -14.76 2816 |  Bryant
3155  Rex Stirling              =  -3.49      117  |   -1.80 3048 |   -1.69 3045 |  -33.25 3204 |  Jacksonville
3156  Michael Wilson Jr.        =  -3.49      401  |   -1.97 3103 |   -1.52 2979 |  -16.88 2917 |  Canisius
3157  AJ Dent                   =  -3.49      343  |   -3.15 3217 |   -0.34 2003 |  -15.97 2868 |  Nicholls
3158  Rayvon Griffith           =  -3.52      219  |   +0.20 1474 |   -3.72 3227 |  -21.10 3054 |  Cleveland St.
3159  Tayvion Tangiora          =  -3.53      140  |   -2.34 3167 |   -1.19 2785 |  -24.24 3117 |  Morehead St.
3160  Aidan Richard             =  -3.54      344  |   -2.78 3202 |   -0.76 2440 |  -15.70 2859 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Jacen Holloway            =  -3.56      332  |   -2.75 3199 |   -0.80 2477 |   -9.76 2468 |  Army West Point
3162  James Jones               =  -3.58      229  |   -2.93 3210 |   -0.65 2339 |  -18.36 2966 |  Central Conn. St.
3163  Deondrea Lindsey          =  -3.58      178  |   -2.55 3185 |   -1.03 2680 |  -18.40 2969 |  Tennessee St.
3164  Ries Naugle               =  -3.60      364  |   -2.07 3127 |   -1.53 2984 |  -13.52 2742 |  USC Upstate
3165  Trenton Ruth              =  -3.62      235  |   -2.13 3137 |   -1.49 2968 |  -19.26 2996 |  Stonehill
3166  Kaden Stuckey             =  -3.62      146  |   -1.32 2836 |   -2.30 3176 |  -30.14 3189 |  Le Moyne
3167  Elijah Elliott            =  -3.63      244  |   -1.81 3055 |   -1.82 3084 |  -15.84 2865 |  North Florida
3168  Geoff Sprouse             =  -3.63      348  |   -2.71 3196 |   -0.92 2589 |  -17.93 2954 |  Mercyhurst
3169  Braylhan Thomas           =  -3.64      184  |   -2.03 3115 |   -1.62 3012 |  -35.39 3210 |  Alcorn
3170  Jalen Brown               =  -3.65      200  |   -2.26 3158 |   -1.39 2920 |  -21.86 3075 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Jahmari Hamilton-Brown    =  -3.65      157  |   -2.15 3141 |   -1.50 2973 |  -45.95 3225 |  Ark.-Pine Bluff
3172  Braylon Johnson           =  -3.68      195  |   -1.31 2832 |   -2.37 3184 |  -41.44 3223 |  Ark.-Pine Bluff
3173  Malek Robinson            =  -3.68      297  |   -2.16 3142 |   -1.52 2981 |  -19.46 3004 |  Chicago St.
3174  Brandon Weston            =  -3.68      217  |   -1.58 2981 |   -2.10 3153 |  -17.14 2928 |  Southern Miss.
3175  Mario Tatum, Jr.          =  -3.69      369  |   -1.83 3064 |   -1.86 3100 |  -16.36 2891 |  NJIT
3176  Carter Berg-McLean        =  -3.72      269  |   -2.08 3128 |   -1.64 3021 |  -17.68 2945 |  Loyola Maryland
3177  Davius Loury              =  -3.73      156  |   -2.64 3191 |   -1.09 2721 |  -29.49 3180 |  Chicago St.
3178  Jackson Skipper           =  -3.74      181  |   -1.78 3042 |   -1.96 3127 |  -25.23 3135 |  Gardner-Webb
3179  Flash Burton              =  -3.74      295  |   -2.28 3162 |   -1.46 2955 |  -17.51 2938 |  UMBC
3180  JR Bartelus               =  -3.75      189  |   -2.81 3205 |   -0.94 2600 |  -21.81 3074 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Chandler Davis            =  -3.77      200  |   -2.37 3171 |   -1.40 2921 |  -29.80 3183 |  Florida A&M
3182  Nikk Williams             =  -3.77      215  |   -2.92 3209 |   -0.85 2519 |  -31.92 3201 |  Jackson St.
3183  Nate Fouts                =  -3.78      305  |   -2.05 3120 |   -1.73 3053 |  -20.33 3034 |  Canisius
3184  Grant Whitaker            =  -3.80      141  |   -1.39 2867 |   -2.41 3189 |  -28.34 3172 |  Bellarmine
3185  LeBron Thomas             =  -3.81      113  |   -1.93 3094 |   -1.88 3106 |  -26.95 3161 |  Green Bay
3186  Luke Mayberry             =  -3.85      141  |   -2.75 3200 |   -1.10 2733 |  -25.07 3132 |  Navy
3187  Jesse Mcintosh            =  -3.88      163  |   -0.47 2141 |   -3.42 3226 |  -24.34 3120 |  William & Mary
3188  Nicholas McLean           =  -3.92      181  |   -1.46 2912 |   -2.46 3198 |  -21.38 3064 |  Queens (NC)
3189  Juok Riak                 =  -3.93      148  |   -1.26 2798 |   -2.67 3210 |  -29.66 3181 |  Southern Utah
3190  Karris Bilal              =  -3.97      396  |   -2.75 3198 |   -1.22 2802 |  -21.91 3078 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Jahseem Felton            =  -4.00      136  |   -1.83 3062 |   -2.17 3163 |  -40.90 3221 |  Alcorn
3192  Darrion Sutton            =  -4.00      208  |   -1.34 2845 |   -2.66 3209 |  -25.42 3137 |  Southeast Mo. St.
3193  Jordan Lowery             =  -4.01      192  |   -2.05 3122 |   -1.96 3128 |  -24.95 3129 |  Cleveland St.
3194  Vince Buzelis             =  -4.04      330  |   -1.80 3052 |   -2.24 3170 |  -11.06 2584 |  South Dakota
3195  Josh Pratt                =  -4.04      261  |   -2.01 3111 |   -2.03 3142 |   -6.28 2163 |  Columbia
3196  MACALEAB.RICH             =  -4.06      140  |   -2.27 3159 |   -1.80 3073 |  -46.52 3227 |  Ark.-Pine Bluff
3197  Chas Lewless              =  -4.08      292  |   -1.87 3078 |   -2.21 3168 |  -22.29 3086 |  West Ga.
3198  Alvin Cole                =  -4.11      254  |   -3.02 3214 |   -1.09 2717 |  -30.22 3190 |  UMES
3199  Jaden Miller              =  -4.13      172  |   -0.88 2527 |   -3.25 3225 |  -33.54 3205 |  Eastern Ill.
3200  Trey Thomas               =  -4.15      323  |   -2.34 3166 |   -1.82 3080 |  -31.04 3196 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Daniel Dormu              =  -4.16      217  |   -2.06 3125 |   -2.09 3149 |  -32.18 3202 |  Southern U.
3202  Deraje Agbaosi            =  -4.17      326  |   -2.91 3208 |   -1.26 2833 |  -20.12 3028 |  Mercyhurst
3203  Jai’chaunn Hayes          =  -4.20      297  |   -2.03 3116 |   -2.17 3162 |  -39.93 3218 |  Ark.-Pine Bluff
3204  Kean Webb                 =  -4.23      212  |   -2.39 3173 |   -1.84 3089 |  -24.37 3121 |  UAlbany
3205  Pavle Stosic              =  -4.26      140  |   -1.52 2947 |   -2.74 3213 |  -30.32 3192 |  FDU
3206  Ben Pearce                =  -4.26      324  |   -2.48 3180 |   -1.78 3069 |  -13.58 2746 |  Manhattan
3207  Drew McKenna              =  -4.27      236  |   -3.27 3220 |   -1.00 2650 |  -17.64 2942 |  New Hampshire
3208  Treven Raymon             =  -4.30      167  |   -2.46 3179 |   -1.84 3092 |  -21.57 3067 |  South Carolina St.
3209  Bryce Baker               =  -4.30      359  |   -1.10 2697 |   -3.20 3224 |  -22.10 3082 |  Rider
3210  Gabriel Martinez          =  -4.34      289  |   -1.88 3081 |   -2.45 3197 |  -31.80 3200 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  CJ Smith                  =  -4.38      283  |   -1.80 3049 |   -2.58 3205 |  -39.67 3217 |  Ark.-Pine Bluff
3212  Micah Bell                =  -4.46      209  |   -2.42 3177 |   -2.04 3144 |  -31.36 3199 |  Prairie View
3213  Dorian McMillian          =  -4.47      370  |   -3.18 3219 |   -1.29 2856 |  -26.78 3159 |  Jackson St.
3214  Patrick O'Brien           =  -4.54      194  |   -3.73 3227 |   -0.81 2481 |  -25.98 3149 |  Bucknell
3215  Dayjaun Anderson          =  -4.59      431  |   -1.64 3003 |   -2.95 3221 |  -20.41 3037 |  ULM
3216  Josh Powell               =  -4.70      194  |   -2.34 3168 |   -2.36 3183 |  -40.07 3219 |  Alcorn
3217  Killian Gribben           =  -4.77      186  |   -2.96 3211 |   -1.81 3077 |  -26.69 3154 |  Maine
3218  Markus Blackwell          =  -4.93      111  |   -3.36 3223 |   -1.57 3004 |  -45.97 3226 |  Eastern Ill.
3219  Daisean Williford         =  -4.96      333  |   -2.06 3124 |   -2.90 3217 |  -27.59 3165 |  Florida A&M
3220  Marqueas Bell             =  -5.00      240  |   -2.05 3121 |   -2.95 3220 |  -24.58 3125 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Clinton Efinda            =  -5.03      395  |   -2.08 3129 |   -2.95 3222 |  -19.66 3010 |  Canisius
3222  Jaden Kempson             =  -5.10      343  |   -3.73 3226 |   -1.38 2908 |  -27.67 3167 |  Florida A&M
3223  Preist Ryan               =  -5.14      388  |   -3.10 3215 |   -2.04 3143 |  -20.13 3029 |  Canisius
3224  Jalen Tatum               =  -5.14      405  |   -3.30 3222 |   -1.84 3090 |  -38.00 3216 |  Ark.-Pine Bluff
3225  Kalli Johnson             =  -5.42      243  |   -2.37 3172 |   -3.05 3223 |  -43.89 3224 |  Ark.-Pine Bluff
3226  Ma'Kye Taylor             =  -5.64      288  |   -2.98 3212 |   -2.66 3208 |  -37.35 3213 |  Alcorn
3227  Saadiq Moore              =  -6.56      277  |   -4.04 3228 |   -2.52 3202 |  -35.38 3209 |  UMES
3228  Creed Williamson          =  -7.38      323  |   -3.59 3224 |   -3.79 3228 |  -47.97 3228 |  Ark.-Pine Bluff
```
