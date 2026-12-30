# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-29. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 29 Tuesday, 2289 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 105+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.5 points
per 40 minutes; pace = 69.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Motiejus Krivas           =  +7.71      421  |   +4.61    4 |   +3.10   19 |  +26.12   48 |  Arizona
   2  Tyler Tanner              =  +7.37      440  |   +3.32   32 |   +4.05    3 |  +32.88    7 |  Vanderbilt
   3  Pryce Sandfort            =  +6.66      408  |   +5.35    2 |   +1.31  472 |  +26.04   50 |  Nebraska
   4  Quinn Ellis               =  +6.62      485  |   +3.62   21 |   +3.00   23 |  +20.05  182 |  St. John's (NY)
   5  Andrej Stojakovic         =  +6.55      370  |   +5.45    1 |   +1.10  611 |  +29.69   24 |  Illinois
   6  Quentin Coleman           =  +6.48      362  |   +5.04    3 |   +1.44  401 |  +29.08   27 |  Illinois
   7  Austin Goosby             =  +6.37      401  |   +2.70  100 |   +3.66    6 |  +29.97   20 |  Texas
   8  Caleb Holt                =  +6.31      435  |   +3.68   18 |   +2.63   52 |  +23.23  100 |  Arizona
   9  Dedan Thomas Jr.          =  +6.17      429  |   +3.46   26 |   +2.71   45 |  +23.58   93 |  Houston
  10  Narcisse Ngoy             =  +5.94      230  |   +2.38  159 |   +3.56    8 |  +33.62    5 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Jaylen Petty              =  +5.89      405  |   +3.12   43 |   +2.77   39 |  +25.70   54 |  UCLA
  12  Mason Falslev             =  +5.87      422  |   +4.30    6 |   +1.57  323 |  +25.62   56 |  Utah St.
  13  Ben Henshall              =  +5.83      347  |   +2.89   72 |   +2.94   28 |  +27.74   39 |  Ole Miss
  14  Donovan Dent              =  +5.81      488  |   +3.00   57 |   +2.82   35 |  +23.38   96 |  LSU
  15  Brady Koehler             =  +5.68      408  |   +4.19   10 |   +1.49  371 |  +18.22  251 |  Notre Dame
  16  Shelton Henderson         =  +5.63      447  |   +1.84  332 |   +3.80    4 |  +25.24   60 |  Miami (FL)
  17  Dallin Hall               =  +5.63      435  |   +4.23    8 |   +1.40  427 |  +24.81   65 |  Utah St.
  18  Cayden Boozer             =  +5.62      308  |   +2.64  115 |   +2.98   24 |  +22.79  111 |  Duke
  19  Tounde Yessoufou          =  +5.60      386  |   +1.89  316 |   +3.71    5 |  +21.36  138 |  St. John's (NY)
  20  Tre White                 =  +5.56      426  |   +2.87   75 |   +2.69   46 |  +20.50  167 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Adam Clark                =  +5.50      434  |   +3.02   51 |   +2.47   73 |  +24.46   68 |  Ole Miss
  22  Johann Grünloh            =  +5.49      419  |   +2.02  262 |   +3.47    9 |  +22.62  115 |  Virginia
  23  Tomislav Ivisic           =  +5.47      318  |   +3.99   12 |   +1.49  374 |  +31.10   11 |  Illinois
  24  Nikola Kusturica          =  +5.47      416  |   +2.64  114 |   +2.83   34 |  +24.39   69 |  UCLA
  25  Zavier Zens               =  +5.45      292  |   +3.66   19 |   +1.79  222 |  +30.21   18 |  Illinois
  26  Robert Wright III         =  +5.43      316  |   +3.78   16 |   +1.66  280 |  +24.11   76 |  BYU
  27  Coen Carr                 =  +5.35      308  |   +2.89   69 |   +2.46   74 |  +24.37   70 |  Michigan St.
  28  Royce Parham              =  +5.32      398  |   +2.70  101 |   +2.62   56 |  +20.70  162 |  Marquette
  29  Jermaine O'Neal Jr.       =  +5.31      186  |   +2.62  119 |   +2.69   47 |  +35.50    2 |  SMU
  30  Darren Harris             =  +5.20      392  |   +4.24    7 |   +0.97  702 |  +26.27   47 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jaeden Mustaf             =  +5.20      345  |   +2.59  121 |   +2.60   59 |  +27.23   41 |  Indiana
  32  Brayden Shorter           =  +5.17      323  |   +2.48  148 |   +2.69   48 |  +26.85   44 |  Murray St.
  33  Ethan Brown               =  +5.14      374  |   +2.60  120 |   +2.54   63 |  +27.75   38 |  Illinois
  34  Jeremy Fears Jr.          =  +5.00      409  |   +2.65  111 |   +2.35   87 |  +20.36  176 |  Michigan St.
  35  Kashie Natt               =  +5.00      392  |   +3.49   25 |   +1.51  364 |  +20.99  155 |  Oklahoma St.
  36  Urban Klavzar             =  +4.92      315  |   +3.01   53 |   +1.91  179 |  +23.61   91 |  Florida
  37  John Mobley Jr.           =  +4.91      453  |   +3.72   17 |   +1.19  545 |  +12.33  542 |  Ohio St.
  38  Matas Vokietaitis         =  +4.87      379  |   +2.07  243 |   +2.80   37 |  +27.91   37 |  Texas
  39  Samet Yigitoglu           =  +4.86      279  |   +1.98  279 |   +2.88   31 |  +29.72   23 |  Indiana
  40  Josh Clark                =  +4.85      192  |   +3.01   52 |   +1.85  206 |  +29.96   21 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Thomas Haugh              =  +4.84      435  |   +3.91   13 |   +0.94  720 |  +18.89  231 |  Florida
  42  Joseph Tugler             =  +4.82      349  |   +3.06   46 |   +1.76  232 |  +22.45  119 |  Houston
  43  Brent Bland               =  +4.78      230  |   +2.92   66 |   +1.86  201 |  +32.63    8 |  Miami (FL)
  44  Jalil Bethea              =  +4.73      306  |   +2.08  238 |   +2.65   51 |  +23.20  101 |  Pittsburgh
  45  Isaac Asuma               =  +4.73      413  |   +2.35  165 |   +2.38   83 |  +19.15  221 |  Minnesota
  46  Miles Heide               =  +4.72      244  |   +1.56  454 |   +3.16   15 |  +24.34   71 |  Virginia Tech
  47  JJ Andrews                =  +4.72      296  |   +1.94  295 |   +2.77   38 |  +21.79  130 |  Arkansas
  48  Chase Foster              =  +4.70      413  |   +2.95   63 |   +1.74  243 |  +19.84  196 |  Pittsburgh
  49  Kur Teng                  =  +4.69      217  |   +3.49   24 |   +1.20  536 |  +27.96   36 |  Michigan St.
  50  Braylon Mullins           =  +4.67      365  |   +3.46   28 |   +1.21  524 |  +18.24  250 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Asim Djulovic             =  +4.67      391  |   +2.97   62 |   +1.70  263 |  +14.73  418 |  Butler
  52  Cruz Davis                =  +4.67      398  |   +1.07  731 |   +3.59    7 |  +20.30  178 |  Texas Tech
  53  Braden Huff               =  +4.66      346  |   +2.51  141 |   +2.14  121 |  +12.42  536 |  Gonzaga
  54  Tae Simmons               =  +4.64      307  |   +3.26   36 |   +1.38  433 |  +17.44  288 |  San Diego St.
  55  Jake Hall                 =  +4.64      434  |   +2.06  248 |   +2.58   60 |  +12.27  549 |  New Mexico
  56  Caleb Gaskins             =  +4.63      311  |   +1.46  495 |   +3.18   14 |  +30.76   13 |  Miami (FL)
  57  Brandon Williams          =  +4.61      226  |   +2.35  166 |   +2.27  104 |  +33.59    6 |  UCLA
  58  Jamichael Stillwell       =  +4.59      277  |   +1.87  322 |   +2.72   44 |  +24.10   78 |  Texas Tech
  59  Baba Oladotun             =  +4.56      269  |   +1.63  406 |   +2.92   29 |  +18.17  257 |  Maryland
  60  Joe Philon III            =  +4.54      280  |   +2.78   89 |   +1.75  233 |  +28.67   32 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Thijs De Ridder           =  +4.52      387  |   +2.81   82 |   +1.71  260 |  +22.10  121 |  Virginia
  62  Alijah Arenas             =  +4.51      421  |   +2.25  188 |   +2.26  105 |  +17.81  272 |  Southern California
  63  Ilias Kamardine           =  +4.51      395  |   +2.03  261 |   +2.48   72 |  +24.12   75 |  Ole Miss
  64  Lincoln Williams          =  +4.50      231  |   +3.85   15 |   +0.65  948 |  +29.54   26 |  Illinois
  65  Pavle Nikolic             =  +4.48      205  |   +2.20  201 |   +2.28  101 |  +29.01   29 |  Murray St.
  66  Michael Ruzic             =  +4.46      320  |   +2.84   79 |   +1.63  293 |  +25.37   59 |  LSU
  67  Ryan Moesch               =  +4.46      421  |   +2.11  229 |   +2.35   89 |  +20.02  184 |  Syracuse
  68  Tre Singleton             =  +4.45      375  |   +1.31  585 |   +3.14   18 |  +21.21  149 |  Iowa St.
  69  Isaiah Johnson            =  +4.42      415  |   +2.35  163 |   +2.06  140 |  +24.07   79 |  Texas
  70  Jayden Ross               =  +4.41      382  |   +2.16  210 |   +2.25  109 |  +17.83  269 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Adonis Ratliff            =  +4.40      271  |   +2.62  118 |   +1.78  223 |  +24.30   72 |  Southern California
  72  Bryce Lindsay             =  +4.38      335  |   +2.89   73 |   +1.49  370 |  +24.11   77 |  Indiana
  73  Cale Jacobsen             =  +4.37      346  |   +1.07  736 |   +3.31   11 |  +23.04  103 |  Nebraska
  74  Robert Fields             =  +4.35      325  |   +2.78   92 |   +1.57  320 |  +23.39   95 |  Texas St.
  75  Gavin Hightower           =  +4.35      255  |   -0.11 1805 |   +4.46    2 |  +17.68  279 |  Providence
  76  Jalen Cox                 =  +4.34      198  |   +1.30  591 |   +3.04   21 |  +30.49   15 |  Southern California
  77  Ryan Prather Jr.          =  +4.33      380  |   +2.08  242 |   +2.26  107 |  +21.24  147 |  Iowa St.
  78  JJ Mandaquit              =  +4.33      452  |   +1.82  338 |   +2.51   66 |  +18.74  237 |  Arizona
  79  J.P. Estrella             =  +4.32      337  |   +3.41   29 |   +0.91  742 |  +11.85  570 |  Michigan
  80  Chandler Bing             =  +4.30      353  |   +2.54  135 |   +1.77  229 |  +30.25   17 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Amari Allen               =  +4.29      424  |   +2.99   59 |   +1.31  473 |   +7.37  920 |  Alabama
  82  Dovydas Butka             =  +4.27      462  |   +2.10  233 |   +2.17  116 |  +12.84  516 |  Boise St.
  83  Jesse McCulloch           =  +4.26      120  |   +2.51  142 |   +1.75  240 |  +35.14    3 |  Michigan St.
  84  Kevair Kennedy            =  +4.25      461  |   +3.20   40 |   +1.05  638 |  +16.42  326 |  Wake Forest
  85  Elijah Perryman           =  +4.25      252  |   +2.52  140 |   +1.74  245 |  +25.77   52 |  Cincinnati
  86  Peter Bandelj             =  +4.24      340  |   +1.48  489 |   +2.76   40 |  +17.10  299 |  Nevada
  87  Lovro Urbiha              =  +4.24      340  |   +2.35  167 |   +1.89  186 |  +20.30  177 |  George Washington
  88  Trevan Leonhardt          =  +4.23      227  |   +2.63  117 |   +1.60  305 |  +30.99   12 |  Nebraska
  89  Cooper Koch               =  +4.23      358  |   +2.41  154 |   +1.82  215 |  +19.33  214 |  Iowa
  90  Mo Dioubate               =  +4.23      346  |   +2.63  116 |   +1.59  307 |  +23.97   83 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Jacob Walker              =  +4.22      378  |   +2.10  231 |   +2.12  127 |  +19.96  186 |  Oklahoma St.
  92  Jeremy Dent-Smith         =  +4.22      435  |   +3.88   14 |   +0.34 1256 |  +12.59  527 |  Saint Mary's (CA)
  93  Seydou Traore             =  +4.22      280  |   +2.81   84 |   +1.41  413 |  +23.72   89 |  West Virginia
  94  Brandon Benjamin          =  +4.21      284  |   +1.52  470 |   +2.68   49 |  +23.04  104 |  Boston College
  95  Tyran Stokes              =  +4.20      313  |   +1.76  353 |   +2.44   78 |  +19.95  189 |  Kansas
  96  Zak Smrekar               =  +4.18      417  |   +2.55  130 |   +1.63  292 |  +17.21  297 |  Boston College
  97  Tamin Lipsey              =  +4.17      389  |   -0.35 2043 |   +4.52    1 |  +21.25  146 |  Iowa St.
  98  Trevin Jirak              =  +4.16      275  |   +2.65  110 |   +1.51  366 |  +22.98  105 |  Iowa
  99  Paul Djobet               =  +4.15      397  |   +2.26  186 |   +1.89  185 |  +21.21  150 |  Texas St.
 100  Jordan Scott              =  +4.14      341  |   +1.65  396 |   +2.49   70 |  +19.14  222 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Martin Somerville         =  +4.12      300  |   +2.77   93 |   +1.35  448 |  +24.22   74 |  West Virginia
 102  Sananda Fru               =  +4.10      325  |   +0.95  812 |   +3.16   16 |  +21.27  144 |  Marquette
 103  Jalen Shelley             =  +4.10      366  |   +2.70   99 |   +1.40  426 |  +21.88  126 |  Texas A&M
 104  Adrien Stevens            =  +4.10      367  |   +2.68  104 |   +1.41  414 |  +19.23  219 |  Marquette
 105  Nojus Indrusaitis         =  +4.09      356  |   +2.80   85 |   +1.29  479 |  +16.18  336 |  California
 106  Alex Condon               =  +4.08      391  |   +2.11  230 |   +1.98  165 |  +19.33  213 |  Florida
 107  Corey Hadnot II           =  +4.06      257  |   +1.73  364 |   +2.33   93 |  +25.19   61 |  Houston
 108  Blake Barkley             =  +4.05      283  |   +2.17  209 |   +1.88  191 |  +18.91  230 |  Grand Canyon
 109  Tyler Tejada              =  +4.05      370  |   +2.01  265 |   +2.03  149 |  +20.76  161 |  Cincinnati
 110  Chase McCarty             =  +4.05      252  |   +1.32  579 |   +2.73   43 |  +22.81  108 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Sam Lewis                 =  +4.03      395  |   +2.00  269 |   +2.03  150 |  +20.86  159 |  Virginia
 112  Somto Cyril               =  +4.03      315  |   +2.24  194 |   +1.79  220 |  +26.97   43 |  Miami (FL)
 113  Latrell Allmond           =  +4.03      222  |   +1.99  274 |   +2.05  146 |  +26.07   49 |  Oklahoma St.
 114  Kael Combs                =  +4.03      267  |   +2.89   71 |   +1.14  574 |  +21.58  134 |  Iowa
 115  David Punch               =  +4.03      398  |   +3.30   34 |   +0.73  885 |  +25.08   62 |  Texas
 116  Ben Hammond               =  +4.03      381  |   +2.36  161 |   +1.67  276 |  +18.41  247 |  Virginia Tech
 117  Vincent Iwuchukwu         =  +4.03      343  |   +4.20    9 |   -0.17 1814 |  +14.80  411 |  Georgetown
 118  Eric Dailey Jr.           =  +4.01      392  |   +1.85  326 |   +2.16  119 |  +22.97  106 |  UCLA
 119  Layden Blocker            =  +4.00      357  |   +0.81  908 |   +3.19   13 |  +16.60  321 |  DePaul
 120  Chance Mallory            =  +3.98      377  |   +2.93   64 |   +1.06  635 |  +20.46  170 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Tyler Betsey              =  +3.98      391  |   +2.50  145 |   +1.48  377 |  +17.98  262 |  BYU
 122  Jacob Cofie               =  +3.95      310  |   +1.39  533 |   +2.56   62 |  +21.28  143 |  Southern California
 123  Derek Dixon               =  +3.95      466  |   +1.90  309 |   +2.04  147 |  +18.16  258 |  Arizona
 124  Tyshawn Archie            =  +3.94      211  |   +1.60  424 |   +2.34   92 |  +31.71   10 |  Texas A&M
 125  Mike McNair, Jr.          =  +3.93      365  |   +2.23  197 |   +1.70  262 |  +12.42  537 |  Maryland
 126  John Blackwell            =  +3.92      366  |   +2.06  244 |   +1.86  200 |  +17.28  293 |  Duke
 127  Thomas Dowd               =  +3.92      348  |   +0.52 1151 |   +3.40   10 |  +21.27  145 |  Auburn
 128  Keanu Dawes               =  +3.89      307  |   +1.97  284 |   +1.91  177 |  +21.36  139 |  Kansas
 129  Flory Bidunga             =  +3.89      375  |   +2.59  122 |   +1.29  478 |  +11.23  608 |  Louisville
 130  Moustapha Thiam           =  +3.88      230  |   +2.56  128 |   +1.32  465 |  +15.15  384 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Brenen Lorient            =  +3.86      304  |   +2.57  124 |   +1.29  482 |  +20.86  158 |  West Virginia
 132  Damarion Dennis           =  +3.86      271  |   +0.97  795 |   +2.89   30 |  +25.40   58 |  Texas Tech
 133  Sadiq White Jr.           =  +3.85      308  |   +2.00  270 |   +1.85  203 |  +20.53  166 |  Syracuse
 134  Aiden Sherrell            =  +3.85      375  |   +2.34  169 |   +1.51  363 |  +25.57   57 |  Indiana
 135  DeWayne Brown II          =  +3.84      374  |   +1.22  624 |   +2.62   54 |  +14.77  414 |  Tennessee
 136  Arafan Diane              =  +3.84      214  |   +1.94  297 |   +1.90  182 |  +27.54   40 |  Houston
 137  Jamichael Davis           =  +3.84      276  |   +3.03   49 |   +0.80  812 |  +20.41  172 |  Rutgers
 138  Ace Glass III             =  +3.84      343  |   +2.06  246 |   +1.78  224 |  +30.26   16 |  Vanderbilt
 139  Leonardo Marangon         =  +3.84      210  |   +1.98  282 |   +1.86  199 |  +16.42  328 |  Providence
 140  Josh Hubbard              =  +3.83      461  |   +2.26  183 |   +1.57  327 |  +12.45  535 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Leroy Blyden Jr.          =  +3.83      416  |   +1.21  631 |   +2.62   55 |  +18.20  256 |  Kansas
 142  Trey Kaufman-Renn         =  +3.80      378  |   +1.49  485 |   +2.31   96 |  +19.08  227 |  Kansas
 143  Miles Sadler              =  +3.80      388  |   +2.81   83 |   +0.98  688 |  +19.94  190 |  West Virginia
 144  Sebastian Williams-Adams  =  +3.78      334  |   +2.15  215 |   +1.64  288 |  +29.92   22 |  Vanderbilt
 145  Jackson McAndrew          =  +3.78      304  |   +3.29   35 |   +0.49 1103 |  +12.93  509 |  Creighton
 146  Anthony Robinson II       =  +3.78      291  |   +1.71  375 |   +2.06  143 |  +16.78  313 |  Florida St.
 147  Jackson Shelstad          =  +3.77      428  |   +1.25  610 |   +2.52   65 |  +10.19  681 |  Louisville
 148  Junior County             =  +3.76      225  |   +2.12  224 |   +1.64  287 |  +20.97  156 |  UConn
 149  Berke Buyuktuncel         =  +3.75      345  |   +2.31  175 |   +1.45  399 |  +29.03   28 |  Vanderbilt
 150  Chance Gladden            =  +3.74      357  |   +3.46   27 |   +0.28 1329 |  +14.31  436 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Brandon Bass Jr.          =  +3.74      282  |   +2.56  126 |   +1.18  548 |  +18.20  254 |  Florida St.
 152  Luke Almodovar            =  +3.71      324  |   +2.98   61 |   +0.74  871 |   +8.50  816 |  Memphis
 153  Ivan Kharchenkov          =  +3.71      368  |   +2.66  109 |   +1.05  640 |  +18.06  261 |  Arizona
 154  Santiago Trouet           =  +3.68      274  |   +1.64  405 |   +2.04  148 |  +25.73   53 |  Ole Miss
 155  Isaac Garrett             =  +3.66      320  |   +1.95  294 |   +1.71  259 |  +18.51  240 |  High Point
 156  Skyy Clark                =  +3.66      453  |   +2.89   70 |   +0.77  839 |  +20.69  163 |  LSU
 157  Amadou Seini              =  +3.65      191  |   +1.37  545 |   +2.28  100 |  +27.97   35 |  West Virginia
 158  Seth Trimble              =  +3.64      246  |   +2.40  156 |   +1.24  510 |  +11.19  611 |  Louisville
 159  Joel Foxwell              =  +3.64      481  |   +1.69  386 |   +1.95  172 |  +14.88  404 |  Arizona St.
 160  Justin Ray                =  +3.64      384  |   +4.48    5 |   -0.84 2485 |  +16.62  320 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Blake Ellwein             =  +3.63      141  |   +1.67  389 |   +1.97  169 |  +19.85  194 |  South Dakota St.
 162  Isaac Williams            =  +3.62      292  |   +1.51  476 |   +2.11  129 |  +21.38  136 |  Baylor
 163  Juan Fernández            =  +3.62      360  |   +1.55  462 |   +2.07  137 |  +17.07  301 |  South Carolina
 164  Leon Bond III             =  +3.60      229  |   +0.46 1216 |   +3.15   17 |  +23.72   90 |  Iowa St.
 165  Christian Bliss           =  +3.60      294  |   +0.85  881 |   +2.75   41 |  +15.66  360 |  Stanford
 166  Davi Remagen              =  +3.59      333  |   +2.28  180 |   +1.31  471 |   +8.04  850 |  UT Martin
 167  Baye Ndongo               =  +3.58      408  |   +2.29  176 |   +1.29  480 |  +17.09  300 |  Pittsburgh
 168  Blake Harper              =  +3.58      378  |   +2.75   96 |   +0.83  798 |  +14.36  434 |  VCU
 169  Riley Allenspach          =  +3.57      200  |   +2.67  106 |   +0.90  749 |  +26.65   45 |  Cincinnati
 170  Brayden Fagbemi           =  +3.56      174  |   +1.50  482 |   +2.06  142 |  +19.52  205 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Tyler Boston              =  +3.56      424  |   +0.59 1100 |   +2.97   26 |  +12.91  512 |  Seattle U
 172  Javan Buchanan            =  +3.55      241  |   +1.86  324 |   +1.69  268 |  +22.45  118 |  West Virginia
 173  Dame Sarr                 =  +3.55      340  |   +1.15  681 |   +2.40   81 |  +17.87  268 |  Duke
 174  Keyshawn Hall             =  +3.55      455  |   +2.41  155 |   +1.14  581 |  +16.55  322 |  St. John's (NY)
 175  Abass Bodija              =  +3.54      282  |   +1.17  662 |   +2.38   84 |  +14.99  396 |  Fordham
 176  Jason Rivera-Torres       =  +3.54      318  |   +1.17  666 |   +2.37   85 |  +16.35  329 |  High Point
 177  Mason Williams            =  +3.54      346  |   +1.32  575 |   +2.22  112 |  +13.87  464 |  Seattle U
 178  Kayden Mingo              =  +3.50      348  |   +2.08  237 |   +1.42  411 |  +17.47  284 |  Baylor
 179  David Iweze               =  +3.48      143  |   +2.24  195 |   +1.24  507 |  +30.72   14 |  Cincinnati
 180  BJ Davis                  =  +3.48      391  |   +0.99  779 |   +2.48   71 |  +10.16  687 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Mark Morano               =  +3.47      308  |   +1.60  429 |   +1.87  194 |  +23.77   88 |  Syracuse
 182  Simon Majok               =  +3.47      232  |   +1.25  616 |   +2.22  111 |  +19.49  206 |  Nevada
 183  Preston Edmead            =  +3.46      455  |   +4.10   11 |   -0.64 2287 |  +13.99  457 |  NC State
 184  Quentin Jones             =  +3.46      414  |   +2.92   67 |   +0.54 1060 |  +14.83  409 |  Saint Louis
 185  Marcus Scurry             =  +3.45      276  |   +2.82   81 |   +0.63  969 |  +10.61  655 |  SFA
 186  Patrick Ngongba           =  +3.45      282  |   +0.77  942 |   +2.67   50 |  +17.97  263 |  Duke
 187  Benjamin Bill             =  +3.44      303  |   +2.51  144 |   +0.93  725 |  +13.16  496 |  St. Bonaventure
 188  Chauncey Wiggins          =  +3.42      165  |   +2.20  202 |   +1.23  515 |  +15.65  361 |  Gonzaga
 189  Dylan Mingo               =  +3.42      295  |   +1.01  767 |   +2.41   79 |  +20.62  165 |  Baylor
 190  Elijah Williams           =  +3.42      249  |   +2.25  192 |   +1.17  555 |  +22.49  117 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Kyler Theophile           =  +3.40      280  |   +2.25  191 |   +1.16  564 |  +11.73  579 |  Kennesaw St.
 192  Jayden Reid               =  +3.39      452  |   +1.86  325 |   +1.53  349 |   +7.33  928 |  Memphis
 193  DJ Hall                   =  +3.39      387  |   +3.02   50 |   +0.36 1226 |  +19.66  201 |  Texas St.
 194  Gavin Walsh               =  +3.38      340  |   +3.21   39 |   +0.17 1451 |  +13.53  480 |  UNCW
 195  Jordan Pope               =  +3.38      390  |   +2.65  113 |   +0.73  876 |  +19.90  192 |  Texas A&M
 196  Tristan Reed              =  +3.37      282  |   +2.12  226 |   +1.25  499 |  +15.01  393 |  Mississippi St.
 197  Damarius Owens            =  +3.37      232  |   +1.26  604 |   +2.10  133 |  +22.64  113 |  Marquette
 198  William Berg              =  +3.35      270  |   +1.66  393 |   +1.69  265 |  +14.94  401 |  Wichita St.
 199  Nick Dorn                 =  +3.34      292  |   +2.13  222 |   +1.22  522 |  +23.96   84 |  Miami (FL)
 200  Trent Pierce              =  +3.34      345  |   +2.37  160 |   +0.97  697 |  +14.23  440 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Kellen Pickett            =  +3.34      378  |   +2.33  171 |   +1.01  663 |  +11.35  603 |  Wright St.
 202  Tim Ibukunoluwa           =  +3.32      543  |   +1.85  328 |   +1.47  379 |   +7.91  866 |  Siena
 203  Brandon Lee               =  +3.32      348  |   +2.84   78 |   +0.47 1123 |  +13.05  503 |  James Madison
 204  Michael Cooper            =  +3.31      354  |   +2.08  241 |   +1.23  513 |  +13.43  485 |  California
 205  Luka Bogavac              =  +3.30      222  |   +1.33  567 |   +1.97  168 |  +21.23  148 |  Oklahoma St.
 206  Rihards Vavers            =  +3.30      376  |   +1.93  300 |   +1.37  439 |   +8.58  810 |  Memphis
 207  Dior Johnson              =  +3.29      457  |   +2.52  139 |   +0.77  836 |   +8.05  848 |  UCF
 208  Caleb Williams            =  +3.28      249  |   +2.69  103 |   +0.59 1007 |  +20.04  183 |  Auburn
 209  Bryson Howard             =  +3.28      132  |   +1.39  535 |   +1.89  190 |  +27.07   42 |  Duke
 210  Delrecco Gillespie        =  +3.28      317  |   +1.27  600 |   +2.00  157 |  +19.37  211 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Stefan Vaaks              =  +3.26      339  |   +3.36   30 |   -0.10 1737 |  +24.29   73 |  Illinois
 212  Denzel Aberdeen           =  +3.26      388  |   +2.92   65 |   +0.34 1265 |  +17.88  267 |  Florida
 213  Nikola Dzepina            =  +3.24      362  |   +1.91  307 |   +1.33  457 |   +8.57  811 |  Washington
 214  Nikos Chitikoudis         =  +3.24      230  |   +1.11  708 |   +2.13  124 |  +16.73  316 |  Xavier
 215  Adam Olsen                =  +3.23      323  |   +1.17  664 |   +2.07  139 |  +19.72  199 |  Auburn
 216  Jaxon Kohler              =  +3.23      330  |   +2.25  187 |   +0.98  693 |  +18.42  246 |  BYU
 217  Markus Burton             =  +3.23      362  |   +2.33  170 |   +0.90  748 |  +23.39   94 |  Indiana
 218  Taylen Kinney             =  +3.23      389  |   +2.39  157 |   +0.84  787 |  +17.73  275 |  Kansas
 219  Jake Ensminger            =  +3.23      449  |   +1.43  514 |   +1.80  218 |   +7.72  886 |  Santa Clara
 220  Na'jai Hines              =  +3.22      304  |   +2.51  143 |   +0.71  901 |  +17.01  305 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Isiah Harwell             =  +3.22      314  |   +2.75   97 |   +0.47 1128 |  +10.98  627 |  Gonzaga
 222  Elijah Crawford           =  +3.21      397  |   +1.69  384 |   +1.52  356 |   +9.94  705 |  Villanova
 223  Michael Gray Jr.          =  +3.21      227  |   +0.89  859 |   +2.32   95 |  +15.58  363 |  Wichita St.
 224  Daniel Culberson          =  +3.21      161  |   +0.92  839 |   +2.29   99 |  +15.18  383 |  CSUN
 225  Toni Bryant               =  +3.19      360  |   +1.06  738 |   +2.13  126 |  +15.82  353 |  Missouri
 226  Austin Rapp               =  +3.19      259  |   +1.52  472 |   +1.67  275 |  +13.15  497 |  Wisconsin
 227  Abdi Bashir Jr.           =  +3.19      328  |   +2.50  146 |   +0.69  912 |  +22.63  114 |  LSU
 228  Sam Alexis                =  +3.19      235  |   +2.72   98 |   +0.47 1122 |  +23.83   86 |  Indiana
 229  Mason Williams            =  +3.19      265  |   +2.54  133 |   +0.65  951 |  +16.20  335 |  Kentucky
 230  Silas Demary Jr.          =  +3.19      374  |   +2.04  258 |   +1.15  567 |  +14.57  426 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Dante Allen               =  +3.19      427  |   +1.61  418 |   +1.58  319 |  +21.59  133 |  Miami (FL)
 232  Tate Sage                 =  +3.18      289  |   +1.45  502 |   +1.74  244 |  +19.09  226 |  Iowa
 233  Rueben Chinyelu           =  +3.18      343  |   +3.50   23 |   -0.32 1964 |  +19.40  209 |  Florida
 234  Hampton Sanders           =  +3.17      291  |   +2.68  105 |   +0.50 1096 |  +14.01  455 |  Columbia
 235  Damari Wheeler-Thomas     =  +3.17      465  |   +2.56  127 |   +0.61  988 |  +10.93  629 |  Boise St.
 236  Anthony Brown Jr          =  +3.17      244  |   +1.42  516 |   +1.75  236 |  +28.82   31 |  Vanderbilt
 237  Drew Cooper               =  +3.17      171  |   +1.72  372 |   +1.45  396 |   +5.73 1060 |  Southeast Mo. St.
 238  Layne Taylor              =  +3.16      434  |   +1.53  467 |   +1.64  289 |   +9.90  710 |  Arkansas St.
 239  Latrell Davis             =  +3.15      389  |   +2.44  152 |   +0.71  898 |  +11.65  588 |  San Diego St.
 240  Ismaila Diagne            =  +3.15      350  |   +1.19  646 |   +1.95  170 |   +7.42  916 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Isaac Carr                =  +3.15      313  |   +1.59  433 |   +1.55  336 |  +17.07  303 |  Wake Forest
 242  Taj DeGourville           =  +3.14      230  |   +1.59  432 |   +1.55  338 |  +21.90  125 |  Nebraska
 243  Sonny Wilson              =  +3.14      515  |   +3.35   31 |   -0.21 1854 |   +8.87  787 |  South Fla.
 244  Kolby King                =  +3.13      273  |   +1.80  343 |   +1.34  456 |  +21.01  154 |  Auburn
 245  Joson Sanon               =  +3.13      307  |   +2.55  129 |   +0.58 1018 |  +21.45  135 |  West Virginia
 246  Jaden Bailes              =  +3.13      286  |   +1.21  636 |   +1.92  175 |  +15.10  387 |  Seattle U
 247  Rodney Brown Jr.          =  +3.13      286  |   +0.80  916 |   +2.33   94 |  +12.75  519 |  Seton Hall
 248  Karson Templin            =  +3.13      304  |   +2.65  112 |   +0.48 1117 |  +22.70  112 |  Utah St.
 249  Collin Chandler           =  +3.13      269  |   +3.59   22 |   -0.46 2113 |  +19.30  215 |  BYU
 250  Rodney Rice               =  +3.12      380  |   +1.52  474 |   +1.60  301 |  +15.94  348 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Alex Steen                =  +3.12      267  |   +2.29  178 |   +0.83  792 |  +17.25  295 |  Florida St.
 252  Elijah Fisher             =  +3.11      352  |   +1.65  397 |   +1.46  391 |  +11.84  571 |  Seton Hall
 253  Damon Wilkinson           =  +3.11      224  |   +1.39  534 |   +1.72  258 |  +22.90  107 |  Nebraska
 254  Chance Westry             =  +3.10      294  |   +1.37  546 |   +1.73  249 |  +14.16  444 |  Xavier
 255  Jason Schofield           =  +3.10      235  |   +2.31  174 |   +0.79  821 |  +14.15  445 |  Loyola Chicago
 256  Jonathan Powell           =  +3.09      498  |   +1.04  750 |   +2.05  145 |  +15.36  376 |  Pittsburgh
 257  Mercy Miller              =  +3.08      365  |   +2.78   91 |   +0.30 1300 |  +19.93  191 |  Houston
 258  Mihailo Petrovic          =  +3.08      241  |   +0.57 1113 |   +2.51   67 |  +12.76  518 |  Seton Hall
 259  Eemeli Yalaho             =  +3.08      201  |   +3.22   38 |   -0.14 1778 |  +19.68  200 |  NC State
 260  Legend Smiley             =  +3.07      420  |   +3.31   33 |   -0.24 1884 |  +15.95  347 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Sebastian Wilkins         =  +3.06      216  |   +1.17  663 |   +1.89  184 |  +18.78  235 |  Duke
 262  Armelo Boone              =  +3.05      309  |   +0.88  864 |   +2.17  115 |   +8.03  854 |  Western Ky.
 263  Kam Williams              =  +3.05      249  |   +0.66 1043 |   +2.39   82 |  +15.31  377 |  Kentucky
 264  Jayden Leverett           =  +3.03      142  |   +1.89  315 |   +1.15  569 |  +34.85    4 |  Vanderbilt
 265  Myles Colvin              =  +3.03      244  |   +1.16  673 |   +1.87  196 |  +20.25  179 |  Cincinnati
 266  Churchill Abass           =  +3.02      200  |   +2.25  189 |   +0.77  834 |  +13.15  498 |  UCF
 267  Tom Koppens               =  +3.01      273  |   +2.19  203 |   +0.82  803 |   +8.51  814 |  CSU Bakersfield
 268  François Wibaut           =  +3.01      223  |   +1.50  481 |   +1.51  365 |  +13.14  499 |  Penn St.
 269  Davion Thompson           =  +3.01      397  |   +2.25  190 |   +0.75  856 |  +15.00  395 |  Arkansas
 270  Blue Cain                 =  +3.00      394  |   +1.16  676 |   +1.85  205 |  +13.28  489 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Jalen Reece               =  +3.00      187  |   +1.31  581 |   +1.69  269 |  +26.00   51 |  Texas A&M
 272  Jaylen Crocker-Johnson    =  +3.00      387  |   +2.45  151 |   +0.55 1040 |  +15.84  352 |  Minnesota
 273  Armoni Zeigler            =  +3.00      432  |   +1.54  463 |   +1.46  393 |  +14.84  407 |  Boston College
 274  Kellen Thames             =  +2.99      305  |   +1.45  500 |   +1.54  342 |  +17.83  270 |  Saint Louis
 275  Kahmare Holmes            =  +2.99      220  |   +2.04  254 |   +0.95  711 |  +19.78  197 |  DePaul
 276  Christian Gurdak          =  +2.99      299  |   +2.26  184 |   +0.73  882 |  +16.83  311 |  Rutgers
 277  DJ Thomas                 =  +2.99      325  |   +0.42 1262 |   +2.57   61 |  +17.07  302 |  TCU
 278  Efrem Johnson             =  +2.98      212  |   +2.12  225 |   +0.86  765 |  +18.85  234 |  Virginia Tech
 279  Elijah Mahi               =  +2.98      356  |   +2.15  214 |   +0.83  793 |   +8.66  803 |  Santa Clara
 280  Jack Stanton              =  +2.97      334  |   +1.64  401 |   +1.33  463 |   +4.90 1143 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Christian Hammond         =  +2.96      337  |   +3.03   48 |   -0.07 1706 |  +15.39  373 |  NC State
 282  KJ Lewis                  =  +2.96      366  |   +1.16  674 |   +1.80  216 |  +17.79  274 |  Southern California
 283  Brooks Bahr               =  +2.96      195  |   +1.36  550 |   +1.60  304 |  +19.29  216 |  BYU
 284  Acaden Lewis              =  +2.95      483  |   +1.97  285 |   +0.98  692 |  +21.87  127 |  Miami (FL)
 285  Dante Censori-Hercules    =  +2.94      212  |   +1.37  544 |   +1.57  324 |   +6.17 1018 |  Portland
 286  Aaron McGee               =  +2.94      322  |   +1.45  498 |   +1.49  372 |  +13.70  471 |  Arkansas St.
 287  Juke Harris               =  +2.93      327  |   +0.95  811 |   +1.98  166 |  +13.96  460 |  Tennessee
 288  Nolan Adekunle            =  +2.92      314  |   +2.26  182 |   +0.66  936 |  +20.85  160 |  Virginia
 289  Oziyah Sellers            =  +2.92      427  |   +0.83  900 |   +2.10  134 |  +13.24  491 |  SMU
 290  Billy Richmond III        =  +2.92      444  |   +1.59  435 |   +1.33  460 |  +14.05  453 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Donovan Atwell            =  +2.92      296  |   +0.65 1047 |   +2.27  103 |  +17.44  286 |  Texas Tech
 292  Ben Roseborough           =  +2.91      297  |   +2.09  235 |   +0.82  805 |  +10.23  678 |  Towson
 293  Franck Kepnang            =  +2.91      129  |   +0.51 1167 |   +2.40   80 |  +22.02  123 |  Kentucky
 294  Alex Samodurov            =  +2.90      140  |   +1.33  571 |   +1.57  322 |  +19.48  207 |  North Carolina
 295  Ryder Frost               =  +2.90      198  |   +1.32  580 |   +1.58  314 |  +23.24   99 |  George Washington
 296  Daniel Freitag            =  +2.89      416  |   +3.00   56 |   -0.11 1749 |  +15.53  365 |  Oregon St.
 297  Luke Ertel                =  +2.88      239  |   +2.22  198 |   +0.66  943 |  +11.45  600 |  Purdue
 298  ROBBIE.AVILA              =  +2.88      213  |   +1.97  287 |   +0.92  735 |  +18.08  260 |  TCU
 299  Nasir Meyer               =  +2.88      401  |   +1.50  479 |   +1.37  437 |  +12.33  544 |  Wyoming
 300  Jarin Stevenson           =  +2.87      357  |   +1.60  428 |   +1.27  487 |   +8.03  851 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Ben Kopetzki              =  +2.87      374  |   +1.05  745 |   +1.82  214 |   +4.99 1128 |  App State
 302  Garwey Dual               =  +2.87      216  |   +1.43  507 |   +1.43  404 |  +16.05  341 |  Syracuse
 303  Nick Janowski             =  +2.87      437  |   +1.41  523 |   +1.46  385 |  +14.82  410 |  Davidson
 304  George Kimble III         =  +2.87      268  |   +1.44  504 |   +1.42  407 |  +20.02  185 |  Auburn
 305  Eduardo Klafke            =  +2.86      438  |   +2.58  123 |   +0.28 1331 |  +10.71  646 |  Butler
 306  Bangot Dak                =  +2.86      225  |   +1.90  308 |   +0.96  705 |  +29.58   25 |  Vanderbilt
 307  Antwone Woolfolk          =  +2.86      271  |   +0.75  956 |   +2.11  131 |  +12.52  531 |  Miami (OH)
 308  Jalen Stokes              =  +2.86      331  |   +1.66  391 |   +1.20  537 |  +10.79  638 |  UC Davis
 309  Solomon Callaghan         =  +2.86      367  |   +1.74  361 |   +1.11  600 |  +21.06  153 |  Utah St.
 310  Kimani Hamilton           =  +2.85      331  |   +1.25  613 |   +1.60  303 |  +12.99  507 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Aidan Mahaney             =  +2.85      273  |   +1.65  399 |   +1.20  532 |  +14.97  399 |  UC Santa Barbara
 312  Cade Phillips             =  +2.84      184  |   +1.63  410 |   +1.22  520 |  +32.05    9 |  Texas A&M
 313  Terrence Hill Jr.         =  +2.84      359  |   +0.24 1453 |   +2.61   58 |  +13.93  461 |  Tennessee
 314  London Jemison            =  +2.84      261  |   +3.09   45 |   -0.25 1891 |  +11.65  589 |  Alabama
 315  Luke Wilson               =  +2.84      311  |   +1.43  509 |   +1.41  416 |  +17.82  271 |  Syracuse
 316  Xaivian Lee               =  +2.84      274  |   -0.02 1702 |   +2.86   32 |  +11.52  595 |  Gonzaga
 317  Fred Payne                =  +2.83      349  |   +3.01   54 |   -0.17 1813 |   +9.91  709 |  Oregon
 318  Jasper Johnson            =  +2.83      160  |   +1.00  774 |   +1.83  211 |  +15.69  358 |  Oregon
 319  Vangelis Zougris          =  +2.82      429  |   +2.85   77 |   -0.02 1658 |  +10.99  626 |  Saint Mary's (CA)
 320  Jeremiah Anderson         =  +2.82      268  |   +1.47  493 |   +1.35  451 |   +5.13 1119 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Nolan Minessale           =  +2.82      264  |   +0.48 1196 |   +2.34   91 |  +19.39  210 |  Marquette
 322  Sergej Macura             =  +2.82      105  |   +1.09  717 |   +1.73  251 |  +38.38    1 |  UCLA
 323  Zymicah Wilkins           =  +2.81      212  |   +2.91   68 |   -0.10 1736 |  +19.10  225 |  NC State
 324  Terry Copeland Jr.        =  +2.81      214  |   +0.01 1670 |   +2.80   36 |  +14.79  412 |  Seton Hall
 325  Boden Kapke               =  +2.81      260  |   +2.15  216 |   +0.67  935 |  +23.17  102 |  Nebraska
 326  Brian Carter Jr.          =  +2.80      320  |   +1.55  459 |   +1.24  503 |   +5.46 1095 |  William & Mary
 327  Darin Smith, Jr.          =  +2.80      236  |   +2.80   86 |   -0.00 1630 |  +18.89  232 |  Rutgers
 328  Corey Stephenson          =  +2.80      365  |   +1.21  633 |   +1.59  312 |  +21.75  131 |  Ole Miss
 329  Jordan Butler             =  +2.78      189  |   +1.66  392 |   +1.12  595 |  +15.98  343 |  Furman
 330  Brad Longcor III          =  +2.78      390  |   +2.08  240 |   +0.70  910 |   +8.44  819 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Roko Prkačin              =  +2.78      359  |   +2.52  137 |   +0.25 1364 |   +9.01  772 |  Penn St.
 332  Dylan Grant               =  +2.77      254  |   +1.08  726 |   +1.69  266 |  +15.00  394 |  Charlotte
 333  Felix Kossaras            =  +2.77      300  |   +1.09  721 |   +1.68  271 |  +19.46  208 |  George Washington
 334  Anthony Felesi            =  +2.77      363  |   +0.24 1454 |   +2.53   64 |  +17.95  265 |  Oklahoma St.
 335  Azavier Robinson          =  +2.76      254  |   +2.32  172 |   +0.44 1153 |  +24.95   64 |  UCLA
 336  Andrija Jelavic           =  +2.75      332  |   +1.63  409 |   +1.12  591 |  +11.16  613 |  Ohio St.
 337  Luigi Suigo               =  +2.75      320  |   +0.67 1029 |   +2.08  136 |   +9.12  762 |  Villanova
 338  Semaj Stampley            =  +2.75      299  |   +2.76   95 |   -0.01 1638 |   +8.73  795 |  South Dakota St.
 339  Andrija Grbovic           =  +2.74      189  |   +0.74  969 |   +2.00  158 |  +20.93  157 |  Oklahoma St.
 340  Dra Gibbs-Lawhorn         =  +2.74      355  |   +1.63  407 |   +1.11  604 |  +18.37  249 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Thierry Darlan            =  +2.73      284  |   +3.17   41 |   -0.44 2087 |   +8.44  820 |  Santa Clara
 342  Kyle Jorgensen            =  +2.72      385  |   +1.56  457 |   +1.17  557 |   +7.23  935 |  Colorado St.
 343  Gustav Winther            =  +2.72      254  |   +1.58  441 |   +1.14  577 |   +5.76 1057 |  Evansville
 344  Bobby Durkin              =  +2.72      311  |   +2.00  271 |   +0.72  892 |  +16.45  324 |  Minnesota
 345  Arminas Vilkas            =  +2.71      275  |   +1.84  331 |   +0.87  762 |   +6.73  966 |  UT Martin
 346  Marcus Spears Jr.         =  +2.71      308  |   +0.35 1329 |   +2.36   86 |  +24.06   80 |  Texas
 347  Jordan Ross               =  +2.71      330  |   +1.96  289 |   +0.75  861 |  +13.25  490 |  California
 348  Omari Witherspoon         =  +2.71      323  |   +0.25 1435 |   +2.46   75 |  +18.44  245 |  George Washington
 349  Xavion Staton             =  +2.70      358  |   +2.99   58 |   -0.29 1922 |  +17.43  290 |  Oregon St.
 350  Aaron Bradshaw            =  +2.70      228  |   +1.06  744 |   +1.64  286 |   +8.79  793 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Joe Sterling              =  +2.69      187  |   +2.13  220 |   +0.57 1028 |  +28.47   33 |  Texas
 352  Connor May                =  +2.69      175  |   +0.35 1328 |   +2.35   88 |   +6.87  956 |  Yale
 353  Jack Benter               =  +2.69      317  |   +1.85  329 |   +0.84  784 |  +12.39  539 |  Purdue
 354  Rylan Griffen             =  +2.69      354  |   +0.79  930 |   +1.91  181 |  +17.04  304 |  Texas A&M
 355  Kyan Evans                =  +2.69      416  |   +2.14  218 |   +0.55 1048 |  +14.71  419 |  Minnesota
 356  Mantas Juzenas            =  +2.69      534  |   +2.76   94 |   -0.08 1714 |   +9.81  716 |  Saint Mary's (CA)
 357  Jahda Swann               =  +2.69      116  |   +1.14  687 |   +1.55  339 |  +22.06  122 |  UCF
 358  Edwin Suarez Jr.          =  +2.68      180  |   +2.13  221 |   +0.55 1042 |   +9.55  733 |  Temple
 359  Tre Holloman              =  +2.67      360  |   +1.57  449 |   +1.10  610 |  +11.90  564 |  Grand Canyon
 360  Ian Inman                 =  +2.67      311  |   +1.93  298 |   +0.74  872 |  +12.02  560 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Tahj Staveskie            =  +2.66      285  |   +0.66 1040 |   +2.00  159 |  +12.78  517 |  Akron
 362  Kingston Tosi             =  +2.66      344  |   +1.55  461 |   +1.10  607 |  +21.10  151 |  Utah St.
 363  Kaden Gumbs               =  +2.65      245  |   +1.69  383 |   +0.96  704 |  +23.89   85 |  Texas St.
 364  James Scott               =  +2.65      336  |   +1.89  313 |   +0.75  852 |  +13.70  470 |  Georgia
 365  Tahaad Pettiford          =  +2.64      322  |   +2.18  205 |   +0.47 1129 |  +17.71  277 |  Auburn
 366  Jean Aranguren            =  +2.64      331  |   +2.02  264 |   +0.63  975 |  +17.55  283 |  George Washington
 367  C.J. Cox                  =  +2.64      353  |   +3.05   47 |   -0.41 2064 |  +11.18  612 |  Purdue
 368  Juslin Bodo Bodo          =  +2.64      185  |   +1.44  503 |   +1.19  541 |  +23.35   97 |  Baylor
 369  Hayden Jones              =  +2.64      196  |   +0.80  922 |   +1.84  208 |  +10.39  671 |  Wisconsin
 370  Tyler Perkins             =  +2.63      427  |   +0.44 1239 |   +2.20  114 |   +8.07  847 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Daniel Jacobsen           =  +2.63      365  |   +2.48  149 |   +0.15 1474 |  +10.67  648 |  Purdue
 372  Cameron Williams          =  +2.63      137  |   +1.40  529 |   +1.23  514 |  +25.70   55 |  Duke
 373  Christian Collins         =  +2.62      238  |   +1.01  762 |   +1.61  299 |  +18.21  253 |  Southern California
 374  Derrion Reid              =  +2.62      375  |   +1.16  670 |   +1.46  388 |  +11.80  573 |  Oklahoma
 375  Mading Kuany              =  +2.62      129  |   +0.97  797 |   +1.65  282 |  +21.93  124 |  Georgia
 376  Will Hornseth             =  +2.62      340  |   +2.36  162 |   +0.26 1356 |  +22.51  116 |  Utah St.
 377  Josh Pascarelli           =  +2.61      427  |   +0.96  799 |   +1.65  283 |   +5.07 1122 |  Colorado St.
 378  Tariq Francis             =  +2.61      353  |   +1.42  517 |   +1.20  540 |  +14.97  398 |  Rutgers
 379  Wes Enis                  =  +2.61      462  |   +2.03  260 |   +0.57 1021 |   +7.82  879 |  Creighton
 380  Jaden Toombs              =  +2.61      352  |   +1.99  273 |   +0.62  982 |  +14.77  413 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  RJ Keene                  =  +2.61      189  |   +0.74  968 |   +1.86  198 |  +16.16  337 |  NC State
 382  Petar Majstorovic         =  +2.61      353  |   +1.69  382 |   +0.91  738 |  +10.18  682 |  Pepperdine
 383  Torey Alston              =  +2.60      295  |   +3.00   55 |   -0.40 2056 |  +14.40  433 |  VCU
 384  Isaiah Denis              =  +2.60      119  |   +1.15  678 |   +1.45  398 |  +19.62  203 |  North Carolina
 385  Sharron Young             =  +2.60      360  |   +0.84  888 |   +1.76  231 |   +5.84 1051 |  Western Ky.
 386  Tru Washington            =  +2.60      407  |   +0.92  838 |   +1.68  272 |  +10.62  652 |  Xavier
 387  Kai Shinholster           =  +2.60      212  |   +0.47 1208 |   +2.13  125 |  +17.20  298 |  Minnesota
 388  Keitenn Bristow           =  +2.59      147  |   +1.03  753 |   +1.56  332 |  +16.88  309 |  Alabama
 389  Evan Chatman              =  +2.59      216  |   +0.14 1537 |   +2.45   77 |  +19.95  188 |  Baylor
 390  Ousmane Ndiaye            =  +2.59      192  |   +2.15  213 |   +0.43 1162 |  +15.03  391 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Fredrick King             =  +2.59      152  |   +2.09  236 |   +0.49 1097 |  +13.22  492 |  Creighton
 392  Malique Ewin              =  +2.58      280  |   +2.21  199 |   +0.37 1219 |  +10.66  650 |  Oregon
 393  Dimp Pernell              =  +2.58      323  |   +0.31 1365 |   +2.27  102 |  +21.34  142 |  Texas St.
 394  Mackenzie Mgbako          =  +2.58      386  |   +1.88  318 |   +0.70  904 |  +19.03  228 |  Texas A&M
 395  Rubén Prey                =  +2.58      376  |   +1.00  773 |   +1.58  317 |  +15.53  366 |  St. John's (NY)
 396  Ahmad Nowell              =  +2.58      267  |   +1.87  320 |   +0.70  903 |  +16.88  308 |  VCU
 397  Logan Carey               =  +2.57      228  |   +1.03  756 |   +1.54  341 |  +15.09  389 |  Saint Joseph's
 398  Gavin Ward                =  +2.57      298  |   +1.73  363 |   +0.84  786 |   +5.24 1114 |  William & Mary
 399  Kristian Payne            =  +2.57      129  |   +1.01  765 |   +1.56  333 |  +14.58  425 |  CSU Bakersfield
 400  Trey Parker               =  +2.57      302  |   +0.70 1005 |   +1.87  193 |  +11.25  606 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Trent Lincoln             =  +2.57      177  |   +0.83  895 |   +1.73  246 |  +22.80  110 |  TCU
 402  Christian Jones           =  +2.56      278  |   +1.98  283 |   +0.58 1013 |  +19.96  187 |  Murray St.
 403  Jalen Haynes              =  +2.56      428  |   +2.10  232 |   +0.45 1143 |   +6.66  973 |  Southern Ill.
 404  Amari Reed                =  +2.54      110  |   +1.82  335 |   +0.72  888 |  +17.89  266 |  SFA
 405  Matas Deniusas            =  +2.54      290  |   +1.31  587 |   +1.24  508 |  +15.39  372 |  Rhode Island
 406  Braedan Lue               =  +2.53      201  |   +0.70 1003 |   +1.83  210 |  +16.12  339 |  Tennessee
 407  Jared Turner              =  +2.53      351  |   +2.23  196 |   +0.30 1310 |   +8.41  821 |  Old Dominion
 408  Josiah Moseley            =  +2.52      180  |   -0.69 2322 |   +3.21   12 |  +24.02   81 |  Texas Tech
 409  Mason Klabo               =  +2.52      341  |   +2.66  108 |   -0.15 1784 |   +8.28  829 |  Illinois St.
 410  Evan Ipsaro               =  +2.51      327  |   +1.19  645 |   +1.32  466 |  +10.41  668 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Teagan Moore              =  +2.51      340  |   +1.32  574 |   +1.19  542 |   +6.78  962 |  Western Ky.
 412  Barrington Hargress       =  +2.51      433  |   +1.78  346 |   +0.73  878 |   +8.83  791 |  Colorado
 413  Josh Scovens              =  +2.50      455  |   +1.40  528 |   +1.10  606 |  +14.07  451 |  Davidson
 414  Louie Semona              =  +2.50      179  |   +1.50  478 |   +0.99  680 |  +13.70  469 |  Illinois St.
 415  Elyjah Freeman            =  +2.50      350  |   +1.60  422 |   +0.89  752 |  +23.77   87 |  Texas
 416  Miro Little               =  +2.50      252  |   +0.87  868 |   +1.63  294 |  +15.09  388 |  UC Santa Barbara
 417  Isaiah West               =  +2.49      308  |   -0.48 2168 |   +2.98   25 |   +6.74  965 |  Belmont
 418  Aaron McBride             =  +2.49      332  |   +0.90  848 |   +1.59  310 |   +6.24 1013 |  LMU (CA)
 419  Jaden Henley              =  +2.49      378  |   +0.41 1272 |   +2.08  135 |  +12.85  515 |  Grand Canyon
 420  Spencer Mahoney           =  +2.48      162  |   +1.25  609 |   +1.23  517 |   +5.71 1064 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Lateef Patrick Jr         =  +2.48      331  |   +3.10   44 |   -0.62 2274 |  +11.90  565 |  Fordham
 422  Jahari Long               =  +2.48      343  |   +1.41  520 |   +1.06  633 |  +12.60  526 |  Wichita St.
 423  Tanner Toolson            =  +2.47      374  |   +2.79   87 |   -0.31 1955 |  +15.74  355 |  TCU
 424  Justin Pippen             =  +2.47      373  |   +2.18  204 |   +0.29 1319 |   +9.29  748 |  Ohio St.
 425  Keyshuan Tillery          =  +2.47      417  |   +2.12  228 |   +0.35 1239 |  +10.17  684 |  Charlotte
 426  Blake Buchanan            =  +2.46      286  |   -0.39 2084 |   +2.85   33 |  +21.08  152 |  Iowa St.
 427  Kalek House               =  +2.46      243  |   +1.25  607 |   +1.20  531 |  +12.18  554 |  Xavier
 428  Jackson Fields            =  +2.46      309  |   +1.90  311 |   +0.56 1036 |   +9.94  706 |  Georgia Tech
 429  Rowan Brumbaugh           =  +2.45      275  |   +0.78  933 |   +1.67  277 |  +13.46  484 |  SMU
 430  Chris Loofe               =  +2.44      288  |   +0.99  783 |   +1.46  390 |  +14.00  456 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Zoom Diallo               =  +2.44      370  |   +0.98  785 |   +1.46  389 |  +11.77  576 |  Kentucky
 432  Caden Hinker              =  +2.44      345  |   +2.79   88 |   -0.34 1987 |   +7.33  929 |  Lamar University
 433  Paul McNeil, Jr.          =  +2.44      483  |   +1.82  337 |   +0.62  978 |  +12.06  558 |  NC State
 434  Magoon Gwath              =  +2.44      248  |   +0.63 1062 |   +1.80  217 |  +16.15  338 |  DePaul
 435  T.O. Barrett              =  +2.44      196  |   +0.75  965 |   +1.69  270 |  +28.85   30 |  Vanderbilt
 436  JRob Croy                 =  +2.44      263  |   +1.50  483 |   +0.94  718 |  +18.74  236 |  Arizona St.
 437  Braden East               =  +2.43      161  |   +0.90  847 |   +1.52  353 |  +23.99   82 |  Houston
 438  Trey McKenney             =  +2.42      441  |   +2.53  136 |   -0.10 1742 |   +8.59  808 |  Michigan
 439  Parker Gerrits            =  +2.42      322  |   +0.89  857 |   +1.53  347 |  +13.20  493 |  Wyoming
 440  Sam Hughes                =  +2.42      351  |   +1.14  683 |   +1.28  485 |   +7.35  923 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Jacob Bannarbie           =  +2.41      284  |   +0.87  865 |   +1.54  343 |   +8.87  785 |  Providence
 442  Robert Miller III         =  +2.41      198  |   +1.16  671 |   +1.25  501 |  +22.81  109 |  Miami (FL)
 443  Antwane Daniels           =  +2.40      162  |   +0.27 1421 |   +2.14  123 |  +13.03  504 |  Kennesaw St.
 444  Roman Domon               =  +2.40      475  |   +1.64  400 |   +0.75  851 |  +17.64  282 |  Murray St.
 445  Lefteris Liotopoulos      =  +2.40      223  |   +0.72  982 |   +1.67  274 |  +17.23  296 |  St. John's (NY)
 446  Mekhi Mason               =  +2.40      426  |   +1.33  566 |   +1.06  631 |   +9.07  765 |  San Jose St.
 447  Matthew Willenborg        =  +2.39      284  |   +1.57  451 |   +0.82  804 |   +8.32  825 |  Cal St. Fullerton
 448  Aden Holloway             =  +2.39      388  |   +1.73  366 |   +0.66  942 |   +4.58 1168 |  Alabama
 449  Jakub Nečas               =  +2.39      326  |   +1.34  562 |   +1.05  642 |  +17.43  291 |  South Carolina
 450  Jeremiah Wilkinson        =  +2.38      267  |   +0.43 1252 |   +1.95  171 |  +18.94  229 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Eric Mahaffey             =  +2.38      220  |   +1.43  513 |   +0.95  707 |  +18.49  241 |  Cincinnati
 452  Dominick Stewart          =  +2.38      395  |   +1.59  436 |   +0.79  818 |   +8.75  794 |  Richmond
 453  Aleksas Bieliauskas       =  +2.37      326  |   +0.82  904 |   +1.55  337 |  +14.87  405 |  South Carolina
 454  MJ Collins                =  +2.37      378  |   +0.96  810 |   +1.42  410 |  +17.80  273 |  Cincinnati
 455  Joshua Dent               =  +2.37      527  |   +2.39  158 |   -0.02 1646 |   +9.38  743 |  Saint Mary's (CA)
 456  Ofri Naveh                =  +2.37      299  |   +1.59  437 |   +0.78  825 |   +4.53 1175 |  Middle Tenn.
 457  ZZ Clark                  =  +2.37      253  |   +1.45  496 |   +0.92  736 |   +6.17 1017 |  William & Mary
 458  Alex Dickeson             =  +2.37      388  |   +1.77  350 |   +0.60  998 |   +9.85  711 |  Colorado
 459  Derwin Hodge              =  +2.36      229  |   +0.47 1204 |   +1.89  187 |   -0.13 1585 |  South Carolina St.
 460  Bruce Branch III          =  +2.36      401  |   -0.58 2238 |   +2.94   27 |  +15.69  357 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Kanon Catchings           =  +2.36      363  |   +1.15  677 |   +1.20  533 |  +12.03  559 |  Georgia
 462  Austin Herro              =  +2.36      272  |   +1.96  288 |   +0.39 1196 |   +7.56  906 |  St. Thomas (MN)
 463  Nate Pickens              =  +2.35      223  |   +1.14  688 |   +1.22  519 |  +17.66  280 |  BYU
 464  Cord Stansberry           =  +2.34      159  |   +1.72  370 |   +0.63  972 |  +13.10  501 |  Missouri
 465  Justin Begg               =  +2.34      293  |   +1.43  510 |   +0.91  740 |   +1.98 1400 |  Sam Houston
 466  Micah Robinson            =  +2.34      461  |   +2.01  267 |   +0.33 1267 |  +13.57  477 |  TCU
 467  Jax Kerr                  =  +2.33      210  |   +2.35  164 |   -0.02 1651 |  +19.85  195 |  Saint Louis
 468  Elzie Harrington          =  +2.33      350  |   +0.93  831 |   +1.41  419 |  +13.02  505 |  San Diego St.
 469  Promis N'Landu            =  +2.33      239  |   +1.81  340 |   +0.52 1069 |  +19.63  202 |  George Washington
 470  Tyler Johnson             =  +2.33      286  |   +0.74  974 |   +1.59  309 |  +14.84  406 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Kamrin Oriol              =  +2.33      187  |   +2.26  181 |   +0.06 1567 |  +15.25  380 |  Akron
 472  Pietro Iannuzzi           =  +2.32      112  |   +0.50 1177 |   +1.82  212 |  +13.62  475 |  CSU Bakersfield
 473  Jan Vide                  =  +2.32      122  |   +0.71  993 |   +1.60  302 |  +24.51   67 |  Virginia
 474  Jaylen Lawal              =  +2.31      323  |   +0.31 1367 |   +2.00  156 |  +11.99  561 |  Tulsa
 475  Reed Bailey               =  +2.31      163  |   +1.00  775 |   +1.32  470 |  +19.24  217 |  St. John's (NY)
 476  Hudson Greer              =  +2.31      261  |   -0.04 1723 |   +2.35   90 |   +9.80  717 |  Creighton
 477  Khadim Mboup              =  +2.30      251  |   +0.69 1010 |   +1.61  300 |  +16.35  330 |  BYU
 478  Gabriel Pozzato           =  +2.30      232  |   +1.09  723 |   +1.21  528 |  +15.58  364 |  Xavier
 479  Riley Kugel               =  +2.29      352  |   +1.99  276 |   +0.30 1297 |   +8.07  845 |  UCF
 480  Marcus Johnson            =  +2.29      342  |   +1.95  293 |   +0.34 1257 |  +14.21  441 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Efeosa Oliogu-Elabor      =  +2.28      288  |   +1.13  690 |   +1.15  570 |  +16.50  323 |  George Mason
 482  Jonah Butler              =  +2.28      176  |   +1.55  458 |   +0.72  890 |  +14.54  427 |  Stony Brook
 483  Cooper Bowser             =  +2.28      349  |   +0.11 1560 |   +2.16  117 |  +15.68  359 |  Arkansas
 484  Colben Landrew            =  +2.28      388  |   +0.94  816 |   +1.33  461 |  +12.64  525 |  UConn
 485  Alvaro Folgueiras         =  +2.27      333  |   +1.77  349 |   +0.50 1085 |   +9.59  729 |  Louisville
 486  Jacobe Coleman            =  +2.26      336  |   +0.42 1257 |   +1.84  207 |   +1.13 1459 |  Sam Houston
 487  Colin Porter              =  +2.26      153  |   +1.34  564 |   +0.93  727 |  +19.23  218 |  Marquette
 488  PJ Haggerty               =  +2.26      345  |   +0.20 1481 |   +2.06  141 |  +14.31  437 |  Texas A&M
 489  Luca Vincini              =  +2.26      162  |   +0.85  878 |   +1.41  412 |  +17.65  281 |  San Diego St.
 490  Dillon Battie             =  +2.26      317  |   +2.29  177 |   -0.03 1666 |  +11.80  574 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Amani Hansberry           =  +2.26      360  |   +1.77  351 |   +0.49 1099 |  +14.96  400 |  Virginia Tech
 492  Garrett Sundra            =  +2.26      321  |   +1.19  649 |   +1.07  630 |  +11.13  616 |  James Madison
 493  John Carter               =  +2.25      263  |   +0.15 1531 |   +2.11  132 |  +15.99  342 |  Davidson
 494  Drew Fielder              =  +2.25      318  |   +1.91  306 |   +0.34 1255 |   +6.81  960 |  Alabama
 495  Cavin Holden              =  +2.25      290  |   +2.06  245 |   +0.19 1433 |   +3.67 1251 |  Montana St.
 496  Justin Kirby              =  +2.25      308  |   +0.63 1065 |   +1.62  296 |  +10.24  677 |  Miami (OH)
 497  Owen Foxwell              =  +2.24      365  |   +0.47 1200 |   +1.77  226 |   +7.56  907 |  Wisconsin
 498  Brock Harding             =  +2.24      468  |   +1.91  305 |   +0.33 1275 |  +13.54  478 |  TCU
 499  Cooper Campbell           =  +2.24      339  |   +1.87  321 |   +0.37 1223 |  +10.04  695 |  Liberty
 500  Ty Owens                  =  +2.23      316  |   +1.47  492 |   +0.76  844 |   +9.69  724 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Jaylen Benard             =  +2.23      414  |   +2.13  223 |   +0.11 1524 |   +2.80 1325 |  Longwood
 502  Jahari Williamson         =  +2.23      359  |   +0.68 1027 |   +1.55  334 |   +9.01  770 |  Pepperdine
 503  Ethan Roberts             =  +2.23      334  |   +0.99  780 |   +1.24  509 |  +14.44  432 |  Notre Dame
 504  Efe Demirel               =  +2.22      317  |   +1.13  689 |   +1.09  614 |  +12.32  547 |  Grand Canyon
 505  Noah Barnett              =  +2.22      325  |   +2.55  131 |   -0.34 1976 |   +4.02 1224 |  Vermont
 506  Jerrell Colbert           =  +2.21      168  |   +0.70 1004 |   +1.51  358 |  +14.67  420 |  McNeese
 507  Patton Pinkins            =  +2.21      343  |   +0.22 1465 |   +1.99  161 |  +21.34  141 |  Ole Miss
 508  Malik Presley             =  +2.20      165  |   +0.99  777 |   +1.21  526 |  +20.67  164 |  George Mason
 509  Tylik Weeks               =  +2.20      400  |   +1.15  680 |   +1.05  639 |   +5.66 1075 |  Memphis
 510  Luke Moore                =  +2.20      333  |   +0.98  784 |   +1.21  527 |   +1.01 1474 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Amarri Monroe             =  +2.19      328  |   +1.70  379 |   +0.50 1095 |  +16.70  317 |  Syracuse
 512  BJ Plummer                =  +2.19      262  |   +0.28 1400 |   +1.91  178 |   +2.13 1384 |  North Florida
 513  Martin Carrere            =  +2.19      119  |   +1.25  617 |   +0.95  709 |  +28.13   34 |  Virginia
 514  Davion Hannah             =  +2.19      206  |   +0.44 1236 |   +1.75  238 |  +20.45  171 |  South Carolina
 515  Warren Keel               =  +2.18      329  |   +1.73  368 |   +0.46 1138 |   -1.36 1688 |  Radford
 516  Timothy Bollin            =  +2.18      322  |   -0.08 1767 |   +2.26  106 |   +5.95 1039 |  Brown
 517  Patrick Wessler           =  +2.18      342  |   +1.67  388 |   +0.51 1083 |  +11.10  617 |  UNCW
 518  Josh Gatete               =  +2.18      271  |   +1.21  635 |   +0.97  701 |   +8.87  786 |  Air Force
 519  Kenny Noland              =  +2.18      161  |   +0.40 1277 |   +1.77  227 |  +15.15  385 |  Michigan
 520  RJ Johnson                =  +2.18      358  |   +0.47 1197 |   +1.70  264 |  +11.08  618 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Cam Hutson                =  +2.17      218  |   +1.45  497 |   +0.72  891 |  +18.59  238 |  Saint Louis
 522  Gicarri Harris            =  +2.17      281  |   +2.83   80 |   -0.66 2315 |  +11.21  610 |  Purdue
 523  Tomislav Buljan           =  +2.17      302  |   +2.16  212 |   +0.02 1612 |  +10.77  640 |  Maryland
 524  Tristian Ford             =  +2.17      393  |   +2.67  107 |   -0.50 2155 |   +8.28  828 |  Dayton
 525  Braeden Shrewsberry       =  +2.16      401  |   +2.45  150 |   -0.29 1928 |  +11.89  566 |  Notre Dame
 526  Filip Petkovski           =  +2.16      314  |   +1.31  583 |   +0.85  777 |   +4.96 1133 |  UT Martin
 527  Samis Calderon            =  +2.16      322  |   +0.65 1048 |   +1.51  362 |  +10.59  657 |  Butler
 528  Karim Rtail               =  +2.15      210  |   +3.14   42 |   -0.99 2614 |   +5.48 1092 |  Campbell
 529  Gavin Placide             =  +2.15      422  |   +1.12  695 |   +1.02  655 |  +13.89  463 |  Wake Forest
 530  Josiah Lake II            =  +2.14      470  |   +1.78  344 |   +0.36 1231 |  +14.12  447 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Baraka Okojie             =  +2.14      364  |   +0.02 1660 |   +2.12  128 |  +14.75  415 |  George Mason
 532  Kevin Patton Jr.          =  +2.13      301  |   +1.61  421 |   +0.53 1066 |   -4.85 2005 |  Bethune-Cookman
 533  Parker Robinson           =  +2.13      170  |   +1.62  414 |   +0.50 1087 |  +21.83  128 |  Oklahoma St.
 534  Conrad Martinez           =  +2.12      221  |   +0.93  824 |   +1.19  543 |  +16.89  307 |  High Point
 535  KJ LaMonte                =  +2.12      331  |   +1.11  704 |   +1.01  666 |   -1.41 1695 |  Mercer
 536  DaKari Spear              =  +2.10      184  |   -0.51 2188 |   +2.62   57 |  +24.66   66 |  Texas Tech
 537  Anthony Ponga             =  +2.09      282  |   +1.58  443 |   +0.51 1080 |   +6.85  957 |  Cal St. Fullerton
 538  Isaia Howard              =  +2.08      335  |   +1.45  501 |   +0.64  959 |  +14.74  417 |  Iowa
 539  Armon Almuttar            =  +2.08      130  |   +0.52 1159 |   +1.57  329 |   +7.11  942 |  Northwestern St.
 540  Bubz Alvarez              =  +2.08      280  |   +1.38  541 |   +0.70  906 |   +7.16  939 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  DeMarcus Surratt          =  +2.08      246  |   +1.90  310 |   +0.18 1446 |   +1.22 1454 |  Bellarmine
 542  Malachi Richmond          =  +2.08      219  |   +1.30  589 |   +0.77  832 |   -0.97 1654 |  Eastern Wash.
 543  Isaiah Sy                 =  +2.07      269  |   +0.71  992 |   +1.36  443 |  +11.70  582 |  San Diego St.
 544  Brayden O'Connor          =  +2.07      380  |   +0.10 1577 |   +1.97  167 |  +14.51  429 |  George Mason
 545  Jahnathan Lamothe         =  +2.07      262  |   +0.21 1469 |   +1.86  202 |  +10.86  633 |  UNCW
 546  Jordan Watford            =  +2.07      456  |   +2.54  134 |   -0.47 2128 |   +1.02 1472 |  Queens (NC)
 547  Izzy Miles                =  +2.07      206  |   +1.27  599 |   +0.79  820 |   +4.20 1204 |  Northwestern St.
 548  Amari Evans               =  +2.06      239  |   +1.78  345 |   +0.28 1328 |  +26.30   46 |  Texas
 549  Max Vanlaningham          =  +2.06      113  |   +0.45 1229 |   +1.61  297 |   +5.31 1107 |  Long Beach St.
 550  Dillan Shaw               =  +2.06      474  |   +1.64  404 |   +0.42 1169 |  +12.72  521 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Imanuel Zorgvol           =  +2.06      201  |   +0.70 1001 |   +1.36  447 |   +1.43 1441 |  Hofstra
 552  Jaion Pitt                =  +2.04      387  |   +1.17  669 |   +0.88  757 |   +6.27 1011 |  Pacific
 553  Arne Osojnik              =  +2.04      147  |   -0.12 1808 |   +2.16  118 |   +6.82  958 |  Northwestern St.
 554  Paulius Murauskas         =  +2.04      501  |   +1.31  582 |   +0.73  881 |  +13.00  506 |  Arizona St.
 555  Naithan George            =  +2.04      458  |   +0.68 1020 |   +1.36  444 |  +14.52  428 |  Pittsburgh
 556  Bryson Tiller             =  +2.04      377  |   +1.18  658 |   +0.86  764 |  +11.68  584 |  Missouri
 557  Xavier Edmonds            =  +2.03      346  |   +1.36  551 |   +0.68  925 |  +15.13  386 |  TCU
 558  Christian Brown           =  +2.03      105  |   +1.26  603 |   +0.77  833 |  +30.01   19 |  Ole Miss
 559  Shon Abaev                =  +2.02      192  |   +1.09  722 |   +0.94  719 |  +21.81  129 |  Florida St.
 560  Enel St. Bernard          =  +2.02      290  |   +0.98  793 |   +1.05  646 |   +1.46 1439 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Tajh Ariza                =  +2.02      211  |   +0.48 1191 |   +1.54  344 |   +9.39  742 |  Oregon
 562  Niccolo Moretti           =  +2.02      292  |   +1.37  547 |   +0.66  945 |  +10.57  658 |  Lamar University
 563  Ben Waller                =  +2.02      214  |   +1.98  277 |   +0.03 1594 |   +1.53 1431 |  UC Riverside
 564  Emmanuel Manyuon          =  +2.02      339  |   -0.24 1930 |   +2.25  108 |   +8.39  823 |  Marshall
 565  Joey Chammaa              =  +2.02      428  |   +1.12  699 |   +0.90  746 |   +7.89  868 |  San Jose St.
 566  Kalu Anya                 =  +2.02      175  |   +0.23 1459 |   +1.79  221 |  +20.17  180 |  Virginia
 567  Darren Buchanan Jr.       =  +2.01      317  |   +0.61 1079 |   +1.40  423 |  +13.62  474 |  Rutgers
 568  Jamarion Batemon          =  +2.01      284  |   +1.58  442 |   +0.43 1157 |  +18.51  239 |  Iowa St.
 569  Chris Howell              =  +2.01      240  |   +2.04  255 |   -0.03 1668 |  +11.68  585 |  New Mexico
 570  Mason Bendinger           =  +2.01      200  |   +1.62  413 |   +0.39 1202 |   +8.99  773 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Max Weisbrod              =  +2.01      399  |   +3.65   20 |   -1.64 3003 |   +3.57 1256 |  NIU
 572  Noah Taitz                =  +2.01      153  |   +0.86  873 |   +1.15  572 |   +3.14 1296 |  Lindenwood
 573  Zach Halligan             =  +2.00      193  |   +0.57 1119 |   +1.44  402 |  +13.48  483 |  Akron
 574  Deron Rippey Jr.          =  +2.00      146  |   +0.26 1423 |   +1.74  241 |  +20.46  169 |  Duke
 575  Alex Lloyd                =  +2.00      179  |   +1.98  281 |   +0.03 1602 |  +22.43  120 |  Florida
 576  Carmelo Pacheco           =  +2.00      268  |   +2.86   76 |   -0.86 2502 |   +7.89  870 |  UCF
 577  Davante Hackett           =  +2.00      223  |   +1.60  426 |   +0.40 1191 |  +10.93  628 |  Tennessee Tech
 578  Jaden Brown               =  +2.00      172  |   +0.47 1206 |   +1.53  350 |   +9.99  700 |  Fairfield
 579  CJ Shaw                   =  +1.99      278  |   +0.59 1098 |   +1.40  422 |  +13.50  482 |  UC Santa Barbara
 580  Alex Zakheim              =  +1.99      181  |   +0.92  834 |   +1.06  632 |  +11.70  581 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Jalen Haralson            =  +1.97      231  |   +2.02  263 |   -0.04 1680 |  +12.92  511 |  Tennessee
 582  Kamai Samuels             =  +1.97      287  |   +2.57  125 |   -0.60 2252 |   +9.45  740 |  Tennessee Tech
 583  Rob Lee Jr.               =  +1.97      258  |   +1.63  412 |   +0.34 1252 |   +6.03 1032 |  Western Mich.
 584  Jason Clarke Jr.          =  +1.97      214  |   +0.95  814 |   +1.02  658 |   +5.66 1076 |  IU Indy
 585  Roor Akhuar               =  +1.96      219  |   +0.76  948 |   +1.20  535 |  +13.37  487 |  Fordham
 586  Adrian Wooley             =  +1.95      393  |   +1.65  398 |   +0.30 1312 |   +7.79  880 |  Louisville
 587  Xzayvier Brown            =  +1.95      328  |   +0.26 1429 |   +1.69  267 |   +8.02  855 |  Oklahoma
 588  Kaiden Bailey             =  +1.95      185  |   +0.78  935 |   +1.17  556 |  +12.37  541 |  Georgia Tech
 589  Thomas Bassong            =  +1.94      290  |   +1.40  525 |   +0.54 1052 |  +12.67  523 |  Mississippi St.
 590  Kory Mincy                =  +1.94      392  |   +0.68 1022 |   +1.26  492 |  +14.10  449 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Mekhi Wallace             =  +1.94      154  |   +0.88  860 |   +1.06  637 |   +0.49 1536 |  A&M-Corpus Christi
 592  Mike Nwoko                =  +1.94      307  |   +0.05 1625 |   +1.89  189 |  +11.60  591 |  Xavier
 593  Josiah Sanders            =  +1.93      117  |   +1.31  586 |   +0.62  976 |   +2.75 1329 |  Montana
 594  Onyx Nnani                =  +1.92      362  |   +0.66 1044 |   +1.27  489 |   -1.97 1747 |  Bryant
 595  Myles Rigsby              =  +1.92      336  |   -0.09 1776 |   +2.01  154 |  +11.41  602 |  Tulsa
 596  Darrion Williams          =  +1.92      303  |   +0.84  894 |   +1.08  619 |  +15.45  371 |  Texas Tech
 597  Caleb Williams            =  +1.92      286  |   +1.34  561 |   +0.58 1019 |  +11.67  586 |  Georgetown
 598  Kai Rogers                =  +1.91      250  |   +0.39 1288 |   +1.52  354 |   +9.40  741 |  Oklahoma
 599  Malik Reneau              =  +1.91      265  |   +1.44  506 |   +0.47 1124 |  +19.87  193 |  Miami (FL)
 600  Jacolb Fredson-Cole       =  +1.91      403  |   +1.98  278 |   -0.07 1712 |   +3.55 1261 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Trent Mosquera            =  +1.90      358  |   +1.06  739 |   +0.84  785 |   +8.65  804 |  Tennessee Tech
 602  Braydon Hawthorne         =  +1.90      199  |   +0.90  853 |   +1.00  668 |  +13.70  468 |  Kentucky
 603  Shaun Arnold              =  +1.90      261  |   +0.82  906 |   +1.09  617 |  +10.70  647 |  Tennessee Tech
 604  Braden Frager             =  +1.90      382  |   +1.63  411 |   +0.27 1347 |  +18.86  233 |  Nebraska
 605  Jakai Newton              =  +1.90      364  |   +0.25 1436 |   +1.65  284 |   +2.62 1338 |  UMass Lowell
 606  Qayden Samuels            =  +1.90      310  |   +1.61  417 |   +0.29 1324 |   +5.68 1070 |  Alabama
 607  Styles Phipps             =  +1.89      379  |   +0.95  813 |   +0.95  710 |  +11.88  567 |  Nevada
 608  Okku Federiko             =  +1.89      325  |   +1.10  712 |   +0.79  823 |   +2.45 1359 |  Northwestern
 609  Bryce Slay                =  +1.89      388  |   +1.23  622 |   +0.66  941 |   +7.51  910 |  Marshall
 610  Chase Thompson            =  +1.89      388  |   -0.15 1843 |   +2.03  151 |   +3.95 1229 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Zvonimir Ivisic           =  +1.88      161  |   +0.41 1264 |   +1.47  378 |  +23.60   92 |  Illinois
 612  Renars Sondors            =  +1.88      213  |   +1.77  347 |   +0.11 1521 |  +11.76  578 |  Wyoming
 613  Denton Forsythe           =  +1.87      170  |   +0.58 1105 |   +1.29  477 |  +16.27  333 |  Tulsa
 614  Sekou Konneh              =  +1.87      236  |   +1.89  314 |   -0.03 1665 |  +10.41  669 |  San Diego
 615  Andrew Meadow             =  +1.86      288  |   +1.92  301 |   -0.06 1696 |   +7.60  902 |  Oregon
 616  RaSheed Jones             =  +1.86      222  |   +1.18  653 |   +0.68  923 |  +14.93  402 |  Rutgers
 617  Brogan Madson             =  +1.86      243  |   +1.01  764 |   +0.85  776 |   +7.58  905 |  St. Thomas (MN)
 618  Amarion Dickerson         =  +1.86      272  |   +1.76  354 |   +0.11 1523 |  +10.83  635 |  Grand Canyon
 619  Derin Saran               =  +1.86      413  |   +2.55  132 |   -0.69 2349 |   +7.87  871 |  Richmond
 620  Koren Johnson             =  +1.86      189  |   -0.01 1692 |   +1.87  195 |   +6.30 1009 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Kajus Kublickas           =  +1.86      311  |   +0.64 1054 |   +1.22  521 |   +1.32 1445 |  South Dakota
 622  Ryan Beasley              =  +1.86      428  |   +1.07  735 |   +0.79  822 |   +5.91 1045 |  Washington
 623  Anton Bonke               =  +1.86      178  |   -0.21 1904 |   +2.07  138 |  +20.41  173 |  Michigan St.
 624  Fawaz "Tacko" Ifaola      =  +1.85      220  |   +1.84  330 |   +0.01 1620 |   +4.36 1191 |  Fla. Atlantic
 625  Davis Fogle               =  +1.85      371  |   +0.80  921 |   +1.05  645 |   +6.62  978 |  Gonzaga
 626  Jake Fiegen               =  +1.83      422  |   +0.01 1665 |   +1.82  213 |   +7.68  891 |  Villanova
 627  Rikus Schulte             =  +1.83      197  |   +0.64 1061 |   +1.20  539 |  +13.68  472 |  Fordham
 628  Halvine Dzellat           =  +1.83      378  |   +0.50 1168 |   +1.33  464 |  +10.49  662 |  Seattle U
 629  Tristan Vukotic           =  +1.83      129  |   +1.74  359 |   +0.08 1550 |  +11.57  594 |  Rice
 630  Kash Polk                 =  +1.83      198  |   +1.18  656 |   +0.65  952 |   +4.19 1207 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Joah Chappelle            =  +1.82      259  |   +0.42 1256 |   +1.40  424 |   +6.19 1015 |  Tulane
 632  Xabi Lopez                =  +1.82      123  |   +1.61  415 |   +0.21 1407 |   +8.58  809 |  Abilene Christian
 633  Tavari Johnson            =  +1.82      370  |   +2.17  206 |   -0.36 2006 |   +4.17 1209 |  Col. of Charleston
 634  Gallagher Placide         =  +1.81      303  |   +0.99  782 |   +0.83  794 |  +15.77  354 |  Wake Forest
 635  Siebe Ledegen             =  +1.81      310  |   +1.57  444 |   +0.24 1389 |   +8.69  800 |  Ohio
 636  Aziz Olajuwon             =  +1.81      325  |   +1.40  524 |   +0.41 1182 |   +9.99  699 |  Stanford
 637  CJ Worsham                =  +1.80      217  |   +1.30  593 |   +0.50 1088 |   +0.69 1509 |  A&M-Corpus Christi
 638  Mervedi Miteo             =  +1.80      112  |   +1.22  626 |   +0.58 1015 |  +21.36  140 |  Rutgers
 639  Roddy Gayle Jr.           =  +1.80      316  |   +0.27 1413 |   +1.53  352 |   +7.44  914 |  Michigan
 640  Matt Able                 =  +1.80      370  |   +2.28  179 |   -0.48 2135 |   +6.11 1024 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Owen Freeman              =  +1.79      218  |   +2.48  147 |   -0.69 2352 |  +16.65  318 |  Auburn
 642  Marcus Millender          =  +1.79      363  |   +1.23  620 |   +0.56 1033 |  +12.12  555 |  Georgia
 643  Rashad King               =  +1.79      484  |   +0.93  823 |   +0.86  772 |   -0.75 1635 |  Northeastern
 644  Money Williams            =  +1.79      336  |   +1.19  643 |   +0.59 1008 |  +11.88  568 |  Boston College
 645  Trey Green                =  +1.79      384  |   +2.14  217 |   -0.36 2005 |  +12.28  548 |  Saint Louis
 646  Carlos Medlock Jr.        =  +1.79      190  |   +1.57  445 |   +0.21 1401 |  +18.22  252 |  Michigan St.
 647  Trey Pearson              =  +1.78      171  |   +0.58 1110 |   +1.21  529 |  +19.21  220 |  High Point
 648  Justin Román              =  +1.78      227  |   +0.46 1212 |   +1.32  468 |   +7.55  908 |  FIU
 649  Cole Franklin             =  +1.78      252  |   +0.77  943 |   +1.00  669 |   +6.35 1003 |  North Texas
 650  Jayden Jones              =  +1.77      219  |   -0.34 2037 |   +2.11  130 |   +4.58 1169 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Jonathan Griman           =  +1.77      182  |   +0.13 1548 |   +1.64  285 |  +13.20  494 |  Arizona St.
 652  Caleb Sanders             =  +1.77      353  |   +2.88   74 |   -1.11 2703 |   +6.13 1021 |  Tennessee Tech
 653  Jordan Burks              =  +1.77      268  |   +2.14  219 |   -0.37 2028 |  +15.51  367 |  Oklahoma St.
 654  TJ Drain                  =  +1.77      167  |   +1.92  302 |   -0.15 1793 |  +14.10  448 |  Liberty
 655  Jakub Szumert             =  +1.77      293  |   +0.11 1567 |   +1.66  279 |  +15.29  379 |  SMU
 656  Vincent Neugebauer        =  +1.77      313  |   +0.32 1362 |   +1.45  394 |   +4.20 1205 |  Belmont
 657  Nordin Kapic              =  +1.77      362  |   +1.73  365 |   +0.04 1591 |   -0.08 1580 |  Campbell
 658  Andrew Alekseyenko        =  +1.77      235  |   +0.68 1025 |   +1.09  615 |   +2.07 1389 |  Colgate
 659  Trent Perry               =  +1.76      346  |   +0.61 1077 |   +1.15  571 |  +18.20  255 |  UCLA
 660  Robert Vaihola            =  +1.76      341  |   +0.52 1156 |   +1.24  506 |   +9.76  719 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Keelan Steele             =  +1.75      147  |   +0.96  804 |   +0.79  816 |   +5.53 1088 |  Mercer
 662  Will Garlock              =  +1.75      206  |   +0.32 1357 |   +1.44  403 |   +8.18  838 |  Wisconsin
 663  Mark Mitchell             =  +1.75      242  |   +1.59  431 |   +0.16 1472 |  +16.30  331 |  Missouri
 664  Zaide Lowery              =  +1.75      249  |   +0.15 1526 |   +1.59  306 |   +7.89  869 |  Dayton
 665  Jonah Hinton              =  +1.75      301  |   +1.58  440 |   +0.16 1462 |  +13.91  462 |  Rhode Island
 666  Christian Reeves          =  +1.75      123  |   +1.38  539 |   +0.37 1225 |  +19.54  204 |  Kansas
 667  Sebastian Rancik          =  +1.74      456  |   +2.12  227 |   -0.37 2032 |  +11.59  592 |  Florida St.
 668  Jojo McIver               =  +1.74      304  |   +0.73  979 |   +1.01  661 |   +5.47 1094 |  Colorado St.
 669  Divine Ugochukwu          =  +1.74      296  |   +0.63 1063 |   +1.11  603 |  +19.34  212 |  LSU
 670  Goc Malual                =  +1.74      136  |   -1.33 2808 |   +3.07   20 |  +15.01  392 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Chris Davis Jr            =  +1.74      457  |   +1.53  466 |   +0.21 1402 |   +7.48  913 |  South Fla.
 672  Andrew Phillips           =  +1.74      205  |   +1.74  362 |   +0.00 1628 |  +19.11  224 |  George Washington
 673  Khaden Bennett            =  +1.73      376  |   +1.56  455 |   +0.17 1450 |  +10.75  641 |  Wyoming
 674  Braden Pierce             =  +1.73      259  |   +0.44 1241 |   +1.30  475 |   +6.10 1025 |  Col. of Charleston
 675  Sayerr Senghore           =  +1.73      112  |   +1.25  611 |   +0.48 1109 |   +7.99  859 |  Binghamton
 676  Ayden Evans               =  +1.73      278  |   +0.12 1557 |   +1.61  298 |   -0.74 1634 |  Maine
 677  Grant Randall             =  +1.73      394  |   +1.59  438 |   +0.14 1485 |   +6.76  963 |  Dayton
 678  B.J. Edwards              =  +1.73      384  |   +0.88  863 |   +0.85  779 |   +9.18  756 |  Oklahoma
 679  Dylan Darling             =  +1.73      388  |   -0.02 1700 |   +1.75  237 |  +11.49  596 |  Grand Canyon
 680  LeJuan Watts              =  +1.72      393  |   +1.71  376 |   +0.01 1614 |   +5.46 1096 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Jason Crowe Jr            =  +1.72      433  |   +0.92  835 |   +0.80  815 |  +11.00  624 |  Missouri
 682  Jayden Tyler              =  +1.72      160  |   +0.45 1223 |   +1.27  488 |   +0.50 1531 |  Youngstown St.
 683  Sammy Jackson             =  +1.72      117  |   +0.31 1364 |   +1.41  417 |  +23.28   98 |  VCU
 684  Austin Maurer             =  +1.71      252  |   -0.74 2366 |   +2.45   76 |   +9.03  769 |  Stanford
 685  Austin Parks              =  +1.70      271  |   +0.61 1083 |   +1.09  613 |   +4.59 1163 |  Toledo
 686  Michael Phillips II       =  +1.70      158  |   +0.96  802 |   +0.74  867 |  +21.65  132 |  Marquette
 687  M.J. Wardlow              =  +1.70      247  |   +1.75  355 |   -0.06 1693 |   +5.97 1038 |  Lamar University
 688  Kam Craft                 =  +1.70      392  |   +1.38  542 |   +0.32 1283 |   +8.22  834 |  Georgia Tech
 689  Kameron Taylor            =  +1.69      459  |   +1.90  312 |   -0.20 1847 |  +10.57  659 |  Florida St.
 690  Andreas Holst             =  +1.69      138  |   +2.04  256 |   -0.35 1993 |   +6.60  983 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Avantae Parker            =  +1.68      367  |   +0.84  893 |   +0.85  781 |   +1.01 1473 |  Queens (NC)
 692  Rakim Chaney              =  +1.68      407  |   +0.55 1131 |   +1.13  585 |   +5.67 1072 |  Valparaiso
 693  Ahmere Carson             =  +1.68      318  |   +1.14  684 |   +0.54 1054 |   +0.47 1537 |  Green Bay
 694  Maxim Logue               =  +1.68      133  |   +0.38 1297 |   +1.30  474 |  +10.73  642 |  Memphis
 695  Panagiotis Pagonis        =  +1.68      285  |   +0.76  955 |   +0.92  732 |   +4.66 1156 |  Drexel
 696  Dorian Grosber            =  +1.68      474  |   +1.07  730 |   +0.60  997 |   -0.72 1631 |  Northeastern
 697  Jameel Brown              =  +1.67      210  |   +0.16 1522 |   +1.51  361 |   +8.22  835 |  Delaware
 698  Jordan Smith Jr           =  +1.67      374  |   +1.81  341 |   -0.14 1776 |  +10.46  664 |  Arkansas
 699  Brewer Carruth            =  +1.67      111  |   -0.11 1798 |   +1.78  225 |   +4.33 1192 |  Southern Miss.
 700  Kaden Magwood             =  +1.67      180  |   +1.12  694 |   +0.55 1049 |  +15.97  344 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Brant Byers               =  +1.66      305  |   -0.32 2012 |   +1.99  163 |   +8.03  852 |  Penn St.
 702  Drayton Jones             =  +1.66      334  |   +1.52  473 |   +0.14 1487 |   +9.83  714 |  Butler
 703  Amare Bynum               =  +1.64      446  |   +1.95  292 |   -0.31 1948 |   +7.84  875 |  Ohio St.
 704  Taj Manning               =  +1.64      180  |   +0.30 1378 |   +1.34  454 |  +21.37  137 |  Iowa St.
 705  Gabe Oldham               =  +1.64      297  |   +0.53 1145 |   +1.11  605 |   +2.53 1348 |  Drake
 706  TJ Nadeau                 =  +1.64      358  |   +1.11  710 |   +0.53 1063 |   +3.97 1228 |  Tulane
 707  Riccardo Greppi           =  +1.63      203  |   +0.05 1629 |   +1.59  311 |   +1.76 1414 |  Sam Houston
 708  Bruno Alocen              =  +1.63      211  |   +0.74  976 |   +0.90  750 |   +7.82  878 |  Valparaiso
 709  Cole Cloer                =  +1.63      274  |   +0.80  920 |   +0.83  795 |   +5.75 1059 |  Alabama
 710  Jace Whiting              =  +1.63      262  |   +1.55  460 |   +0.08 1556 |   +9.52  736 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Acen Jimenez              =  +1.63      187  |   +1.11  711 |   +0.52 1068 |   +7.58  904 |  Dartmouth
 712  Jake Wahlin               =  +1.63      307  |   +0.38 1302 |   +1.25  500 |  +14.30  438 |  BYU
 713  Chris Tadjo               =  +1.62      261  |   +0.06 1609 |   +1.57  330 |   +9.16  758 |  Santa Clara
 714  Jonas Boulefaa            =  +1.62      186  |   +1.52  471 |   +0.10 1530 |  +19.73  198 |  Murray St.
 715  Jovan Milicevic           =  +1.62      338  |   +0.46 1213 |   +1.16  560 |  +10.88  631 |  Xavier
 716  Chaz Watson               =  +1.62      278  |   +1.18  654 |   +0.44 1156 |   +9.28  750 |  Arkansas St.
 717  Braden Hausen             =  +1.62      375  |   +0.46 1217 |   +1.16  562 |  +11.23  607 |  High Point
 718  Tyler Jackson             =  +1.61      143  |   +0.57 1117 |   +1.05  647 |   +0.84 1496 |  Hampton
 719  Teodor Simic              =  +1.61      196  |   +0.67 1033 |   +0.94  714 |   +2.01 1395 |  UT Arlington
 720  Elijah Moore              =  +1.61      358  |   +1.57  446 |   +0.04 1589 |   +7.26  932 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Bilal Abdur-Rahman        =  +1.61      156  |   +0.19 1495 |   +1.42  409 |   +0.78 1503 |  Alabama A&M
 722  AJ Levine                 =  +1.61      176  |   -0.05 1729 |   +1.66  281 |   +5.72 1062 |  Penn
 723  Justin Nordin             =  +1.61      126  |   +0.20 1479 |   +1.40  421 |   +0.96 1483 |  Navy
 724  Dallis Dillard            =  +1.60      255  |   +0.98  790 |   +0.62  977 |   +4.00 1225 |  Temple
 725  Derrick Green             =  +1.60      225  |   -1.02 2596 |   +2.62   53 |   +2.98 1308 |  Coastal Carolina
 726  Kaspar Sepp               =  +1.60      272  |   +0.93  826 |   +0.67  929 |   +4.83 1146 |  Cornell
 727  Lino Mark                 =  +1.60      325  |   +1.20  638 |   +0.40 1189 |  +12.50  533 |  Rutgers
 728  Kaleb Banks               =  +1.60      207  |   +0.61 1081 |   +0.99  685 |  +11.85  569 |  Tulsa
 729  Trent Perry               =  +1.60      160  |   +2.04  257 |   -0.44 2085 |  +16.76  314 |  Kansas
 730  Malachi Moreno            =  +1.60      369  |   +2.26  185 |   -0.66 2318 |   +9.65  726 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Oskar Giltay              =  +1.59      185  |   -0.13 1823 |   +1.72  256 |  +15.96  346 |  UConn
 732  Griffen Goodbary          =  +1.59      117  |   +0.06 1615 |   +1.53  346 |   +8.91  781 |  Drake
 733  Braeden Smith             =  +1.59      409  |   +1.96  291 |   -0.37 2022 |  +11.69  583 |  Notre Dame
 734  Jaquay Randolph           =  +1.59      321  |   +1.34  565 |   +0.25 1367 |   +0.49 1535 |  Portland St.
 735  Anthony Nimani            =  +1.59      247  |   +0.77  941 |   +0.81  807 |   +5.58 1082 |  Cornell
 736  Isaac Celiscar            =  +1.56      277  |   +0.72  989 |   +0.85  780 |  +15.38  375 |  Baylor
 737  Brigham Rogers            =  +1.56      359  |   -0.10 1790 |   +1.67  278 |  +17.68  278 |  Murray St.
 738  Kenyon Giles              =  +1.56      348  |   +1.75  358 |   -0.18 1825 |  +11.61  590 |  Wichita St.
 739  Darnell Lloyd IV          =  +1.56      183  |   -0.94 2540 |   +2.50   68 |   +9.53  734 |  Boston U.
 740  Andrea Holden             =  +1.56      319  |   +1.04  749 |   +0.52 1077 |   +9.62  727 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Trevor Mullin             =  +1.55      368  |   +1.17  665 |   +0.39 1201 |   -3.07 1837 |  Yale
 742  Connor Igoe               =  +1.55      388  |   +0.23 1460 |   +1.33  462 |   +7.63  899 |  Columbia
 743  Courterius Scott          =  +1.55      175  |   -1.19 2740 |   +2.74   42 |   +7.70  888 |  SFA
 744  Tanner Davis              =  +1.55      113  |   +1.03  754 |   +0.52 1072 |   +9.29  747 |  Utah Valley
 745  Finley Bizjack            =  +1.55      250  |   +0.28 1401 |   +1.27  491 |  +15.50  368 |  West Virginia
 746  Jaxon Johnson             =  +1.54      220  |   +0.77  939 |   +0.76  840 |   +6.61  981 |  Utah
 747  CJ O'Hara                 =  +1.54      315  |   +0.91  843 |   +0.63  967 |   +9.15  759 |  Wright St.
 748  Todd Brogna               =  +1.54      314  |   +0.04 1630 |   +1.49  369 |   +0.76 1504 |  Merrimack
 749  Kachi Nzeh                =  +1.54      310  |   +0.22 1464 |   +1.32  469 |   +4.90 1142 |  Delaware
 750  D.J. Wagner               =  +1.54      367  |   +1.10  714 |   +0.44 1155 |   +8.39  822 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Adrian Myers              =  +1.53      327  |   +0.66 1041 |   +0.87  759 |   +9.53  735 |  James Madison
 752  Walter Campbell           =  +1.53      171  |   -0.05 1732 |   +1.58  316 |   -5.60 2078 |  LSU New Orleans
 753  Tyler Bike                =  +1.53      427  |   +0.45 1227 |   +1.08  618 |   -0.38 1601 |  New Hampshire
 754  Caleb Foster              =  +1.53      261  |   +1.36  549 |   +0.17 1454 |  +12.88  514 |  Duke
 755  Eric Michaels             =  +1.53      252  |   +0.38 1293 |   +1.15  568 |   +3.53 1263 |  American
 756  Akai Fleming              =  +1.53      113  |   +1.18  655 |   +0.35 1245 |  +20.40  174 |  Cincinnati
 757  Felipe Patino             =  +1.53      273  |   -0.41 2107 |   +1.94  173 |   -3.46 1874 |  Stonehill
 758  Malick Kordel             =  +1.52      214  |   +0.76  947 |   +0.76  846 |  +18.14  259 |  Minnesota
 759  Kendyl Sanders            =  +1.52      140  |   +0.96  808 |   +0.56 1034 |  +16.20  334 |  Mississippi St.
 760  Isaiah Henry              =  +1.52      386  |   +1.17  668 |   +0.35 1237 |   -1.09 1669 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Jaylon Dean-Vines         =  +1.52      247  |   +1.25  608 |   +0.26 1354 |   +8.89  783 |  McNeese
 762  Christian Jeffrey         =  +1.52      254  |   -0.53 2206 |   +2.05  144 |   +7.92  864 |  Loyola Chicago
 763  Kobi Williams             =  +1.51      284  |   +1.83  333 |   -0.32 1960 |  +11.14  615 |  Tulsa
 764  Martin Kalu               =  +1.51      297  |   +1.53  465 |   -0.02 1656 |   +3.55 1258 |  Col. of Charleston
 765  Brayden Gross             =  +1.51      244  |   +1.35  556 |   +0.16 1466 |   +3.38 1277 |  NIU
 766  Tama Isaac                =  +1.51      304  |   +0.75  958 |   +0.76  849 |   +5.35 1104 |  UC Irvine
 767  Jaland Lowe               =  +1.51      491  |   +1.65  395 |   -0.15 1785 |   +7.66  895 |  Georgetown
 768  Jermaine Washington       =  +1.50      284  |   +0.36 1318 |   +1.14  579 |   -1.71 1727 |  New Mexico St.
 769  Kruz McClure              =  +1.50      274  |   -0.74 2373 |   +2.24  110 |  +14.17  442 |  DePaul
 770  Gerard O'Keefe            =  +1.49      370  |   +1.16  675 |   +0.34 1260 |   +7.71  887 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Dez White                 =  +1.49      225  |   +0.93  830 |   +0.56 1031 |   +5.36 1101 |  Temple
 772  Maxim Klitschko           =  +1.49      164  |   +0.76  949 |   +0.73  879 |   +5.69 1067 |  East Carolina
 773  Macon Emory               =  +1.49      235  |   +0.36 1314 |   +1.13  588 |  +11.73  580 |  Tulsa
 774  Benjamin Ahmed            =  +1.49      169  |   +0.31 1370 |   +1.17  552 |  +18.49  242 |  Oklahoma St.
 775  Vaughn Weems              =  +1.48      378  |   +1.10  713 |   +0.38 1206 |  +10.33  676 |  Nevada
 776  Elijah Price              =  +1.48      395  |   +1.75  357 |   -0.27 1904 |  +10.47  663 |  Nevada
 777  Maper Maker               =  +1.48      121  |   +2.06  247 |   -0.57 2225 |  +18.41  248 |  Arkansas
 778  Chadlyn Traylor           =  +1.48      310  |   +0.67 1032 |   +0.81  809 |  +10.03  698 |  Wright St.
 779  Cedric Taylor III         =  +1.48      485  |   -0.52 2190 |   +1.99  160 |   +1.99 1398 |  Howard
 780  Ace Buckner               =  +1.47      472  |   +1.88  317 |   -0.40 2058 |   +1.63 1421 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Keoni Sacco               =  +1.47      122  |   +1.40  531 |   +0.07 1559 |  +17.46  285 |  Saint Joseph's
 782  Tylen Riley               =  +1.46      240  |   +0.42 1255 |   +1.04  650 |  +13.82  465 |  Cincinnati
 783  Shane Kirker              =  +1.46      265  |   +1.66  390 |   -0.20 1849 |   -5.55 2072 |  Mercyhurst
 784  Gavin Sykes               =  +1.46      312  |   +0.09 1587 |   +1.37  440 |  +12.33  543 |  TCU
 785  Nils Cooper               =  +1.45      298  |   +0.75  966 |   +0.71  902 |   +5.69 1068 |  UC Irvine
 786  Jadis Jones               =  +1.45      221  |   +0.10 1581 |   +1.35  450 |  +13.62  476 |  Southern California
 787  Kent Jackson              =  +1.45      419  |   +0.52 1155 |   +0.93  724 |   -2.13 1761 |  North Florida
 788  Guillaume Grotzinger      =  +1.45      326  |   -0.28 1969 |   +1.73  252 |   +6.75  964 |  Loyola Chicago
 789  Austin Swartz             =  +1.45      373  |   +0.68 1016 |   +0.76  841 |   +6.95  950 |  Creighton
 790  Michael Zanoni            =  +1.45      466  |   +1.39  537 |   +0.06 1573 |   +2.53 1346 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Dylan Williamson          =  +1.45      359  |   +0.82  905 |   +0.63  973 |  +11.58  593 |  Rhode Island
 792  Bo Ogden                  =  +1.44      163  |   -0.49 2169 |   +1.93  174 |  +25.01   63 |  Texas
 793  Elliot Cadeau             =  +1.44      421  |   +0.51 1166 |   +0.94  717 |   +8.07  846 |  Michigan
 794  Jaziah Harper             =  +1.44      231  |   +2.70  102 |   -1.26 2803 |   -0.20 1592 |  North Dakota St.
 795  Jeremy Clayville          =  +1.44      143  |   +0.38 1299 |   +1.07  627 |   +0.55 1527 |  Le Moyne
 796  CJ Brown                  =  +1.44      346  |   +1.07  734 |   +0.37 1213 |  +12.26  550 |  High Point
 797  Frankquon Sherman         =  +1.44      255  |   +0.26 1425 |   +1.18  547 |  +12.54  529 |  High Point
 798  Kavien Jones              =  +1.44      160  |   +0.27 1415 |   +1.17  554 |   +7.78  882 |  Tennessee St.
 799  Gage Mayfield             =  +1.44      116  |   +0.17 1512 |   +1.27  490 |  +14.49  430 |  Oklahoma
 800  Caleb Embeya              =  +1.44      229  |   +1.29  597 |   +0.15 1480 |   +6.31 1008 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Sam Brown                 =  +1.43      420  |   +1.06  742 |   +0.37 1214 |  +12.39  540 |  Davidson
 802  Nolan Winter              =  +1.43      328  |   +0.18 1499 |   +1.25  502 |   +6.34 1005 |  Wisconsin
 803  Ilija Milijasevic         =  +1.43      345  |   +0.97  796 |   +0.46 1137 |   +8.46  818 |  Wright St.
 804  Cooper Haynes             =  +1.43      125  |   +0.82  902 |   +0.60  999 |   +8.21  836 |  Belmont
 805  Jaden Matingou            =  +1.42      245  |   +0.50 1173 |   +0.92  728 |   +8.01  858 |  Hawaii
 806  Justin Neely              =  +1.42      246  |   +2.08  239 |   -0.66 2320 |   +9.24  751 |  Colorado
 807  Brock Mendoza             =  +1.42      153  |   +1.31  584 |   +0.10 1527 |   -0.98 1657 |  Central Mich.
 808  Logan Imes                =  +1.41      272  |   +0.52 1153 |   +0.89  751 |   +9.84  713 |  Notre Dame
 809  Brian Harris              =  +1.41      118  |   +0.25 1433 |   +1.16  563 |   +4.41 1184 |  South Carolina St.
 810  Antione West              =  +1.41      343  |   +1.11  707 |   +0.30 1306 |   +8.70  796 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Roddie Anderson III       =  +1.41      363  |   -0.04 1720 |   +1.44  400 |   +9.05  768 |  Seton Hall
 812  Trent Egbiremolen         =  +1.41      544  |   +1.48  486 |   -0.08 1716 |   +5.22 1116 |  Siena
 813  Kaden Johnson             =  +1.40      218  |   +0.06 1612 |   +1.34  453 |   +4.61 1161 |  Eastern Mich.
 814  Milan Momcilovic          =  +1.40      461  |   +1.16  672 |   +0.24 1375 |   +8.64  805 |  Kentucky
 815  Shane Cherry              =  +1.40      262  |   +1.09  719 |   +0.31 1291 |   -1.51 1706 |  Mercer
 816  Zach Bleshoy              =  +1.40      305  |   +1.20  639 |   +0.19 1422 |   +5.75 1058 |  Chattanooga
 817  Jordan Frison             =  +1.40      302  |   +1.53  468 |   -0.13 1769 |  +10.45  666 |  Wichita St.
 818  Khalil London             =  +1.39      287  |   +0.74  973 |   +0.66  946 |  -10.30 2509 |  ULM
 819  Brett Decker Jr.          =  +1.39      268  |   +1.07  733 |   +0.32 1280 |  +17.44  287 |  Baylor
 820  Jacob Dar                 =  +1.39      288  |   +0.39 1291 |   +1.00  670 |   +3.34 1281 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Pharaoh Compton           =  +1.39      148  |   +1.35  557 |   +0.04 1584 |   +7.59  903 |  Oregon
 822  Garrett Johnson           =  +1.39      354  |   +1.52  469 |   -0.14 1774 |   +7.89  867 |  South Fla.
 823  Peyton Law                =  +1.39      245  |   +0.21 1471 |   +1.17  553 |   +1.44 1440 |  South Alabama
 824  Tristan Beckford          =  +1.39      290  |   +1.61  420 |   -0.22 1868 |   +3.49 1268 |  Bowling Green
 825  Kyran Tilley              =  +1.38      387  |   -0.60 2256 |   +1.99  162 |   +5.88 1048 |  Louisiana Tech
 826  CADE.TYSON                =  +1.38      170  |   +2.06  250 |   -0.67 2329 |  +15.72  356 |  Minnesota
 827  DeShawn Harris-Smith      =  +1.38      374  |   +0.39 1287 |   +0.99  683 |   +4.06 1222 |  Delaware
 828  Pop Isaacs                =  +1.38      381  |   +0.74  972 |   +0.64  954 |   +9.19  754 |  Oklahoma
 829  Brice Dessert             =  +1.38      276  |   +0.44 1240 |   +0.94  713 |  +17.97  264 |  LSU
 830  Baron Walker              =  +1.38      144  |   +1.32  573 |   +0.06 1574 |  +11.03  622 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Will Heimbrodt            =  +1.38      403  |   -0.08 1775 |   +1.46  383 |  +11.83  572 |  Seattle U
 832  Michael Belle             =  +1.38      233  |   +1.08  724 |   +0.30 1313 |  +11.48  599 |  VCU
 833  Chuck Bailey III          =  +1.38      314  |   +1.33  569 |   +0.05 1583 |   +6.20 1014 |  Delaware
 834  Preston Squire            =  +1.38      272  |   +0.10 1584 |   +1.28  483 |   +4.19 1206 |  Bowling Green
 835  Jonovan Wilkinson         =  +1.37      182  |   +1.06  743 |   +0.31 1287 |   +7.16  938 |  St. Thomas (MN)
 836  Ryan Mela                 =  +1.37      258  |   -0.09 1778 |   +1.46  386 |   +2.49 1354 |  Providence
 837  Martin Kheil              =  +1.37      198  |   -0.06 1742 |   +1.43  405 |   +5.65 1077 |  Iona
 838  Zacch Wiggins             =  +1.37      412  |   +1.19  651 |   +0.18 1437 |   +5.69 1069 |  Old Dominion
 839  Ian Platteeuw             =  +1.37      349  |   -0.08 1769 |   +1.45  397 |  +12.65  524 |  Davidson
 840  Dusty Stromer             =  +1.37      412  |   +1.02  759 |   +0.35 1242 |   +5.31 1108 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Noah Meeusen              =  +1.37      333  |   +0.96  803 |   +0.41 1184 |  +10.44  667 |  DePaul
 842  Gage Lattimore            =  +1.37      195  |   +0.22 1463 |   +1.14  575 |   +9.48  738 |  James Madison
 843  Cam Scott                 =  +1.36      385  |   +2.42  153 |   -1.06 2671 |   +2.36 1370 |  Temple
 844  Brady Dunlap              =  +1.35      207  |   +0.37 1306 |   +0.98  691 |  +12.75  520 |  Georgia
 845  Liutauras Lelevicius      =  +1.35      405  |   +0.96  805 |   +0.39 1194 |   +2.58 1343 |  Clemson
 846  Tyrell Ward               =  +1.35      144  |   +1.05  746 |   +0.30 1309 |  +16.74  315 |  VCU
 847  Avery Thomas II           =  +1.35      265  |   +0.28 1408 |   +1.08  624 |   +6.65  974 |  Kennesaw St.
 848  Abdramane Siby            =  +1.35      195  |   +0.35 1326 |   +1.00  674 |  +18.46  243 |  Syracuse
 849  Jasen Green               =  +1.35      220  |   +1.22  625 |   +0.13 1499 |   +6.48  994 |  Creighton
 850  Mekhi Lowery              =  +1.35      338  |   +0.35 1322 |   +1.00  677 |   +8.56  812 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Julien Gomez              =  +1.35      207  |   +0.46 1219 |   +0.89  754 |   +6.05 1030 |  Western Mich.
 852  Emmanuel Kanga            =  +1.35      189  |   +0.13 1546 |   +1.22  523 |  +16.30  332 |  George Mason
 853  Trevon Lewis              =  +1.34      181  |   +0.67 1036 |   +0.68  924 |  -10.85 2562 |  Texas Southern
 854  Nigel James Jr.           =  +1.34      331  |   -0.87 2486 |   +2.21  113 |  +16.07  340 |  Marquette
 855  Darius Adams              =  +1.34      228  |   +0.08 1595 |   +1.26  493 |  +13.67  473 |  NC State
 856  Evan Sterck               =  +1.34      233  |   +0.48 1193 |   +0.86  768 |   -8.91 2384 |  Jacksonville
 857  Cam Miles                 =  +1.34      378  |   +1.93  299 |   -0.59 2242 |   +2.16 1380 |  UNLV
 858  Kennard Davis Jr.         =  +1.34      357  |   +0.21 1470 |   +1.13  590 |   +9.98  701 |  Missouri
 859  Koree Cotton              =  +1.34      302  |   -0.14 1839 |   +1.48  375 |  +13.52  481 |  DePaul
 860  Isaiah Elohim             =  +1.34      316  |   +0.66 1046 |   +0.68  918 |  +13.98  458 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Elisee Assui              =  +1.34      328  |   +0.66 1037 |   +0.67  928 |  +10.61  654 |  Florida St.
 862  Ari Fulton                =  +1.33      341  |   +0.39 1286 |   +0.94  715 |  +10.54  660 |  St. Bonaventure
 863  Bubu Benjamin             =  +1.33      353  |   +0.50 1172 |   +0.83  791 |   +6.00 1036 |  Old Dominion
 864  Lachlan Crate             =  +1.33      260  |   -0.06 1747 |   +1.39  429 |  +17.42  292 |  Murray St.
 865  Zach Philipkoski          =  +1.33      378  |   +1.38  540 |   -0.05 1685 |   +9.58  731 |  St. Bonaventure
 866  Jimmy Oladokun Jr.        =  +1.33      303  |   -0.04 1726 |   +1.37  436 |   +5.33 1106 |  Rice
 867  Ladji Coulibaly           =  +1.33      158  |   +0.05 1618 |   +1.27  486 |  +13.96  459 |  Seattle U
 868  Troy Plumtree             =  +1.33      189  |   +2.17  208 |   -0.85 2487 |   -1.97 1748 |  Cal Poly
 869  Harry Bates               =  +1.33      247  |   +0.52 1154 |   +0.81  810 |   +0.01 1572 |  Denver
 870  Jaden Steppe              =  +1.32      216  |   +1.30  596 |   +0.02 1603 |   +3.53 1264 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Cameron Holmes            =  +1.32      246  |   +1.18  659 |   +0.14 1482 |  +15.48  370 |  Arizona
 872  Ian Jackson               =  +1.32      346  |   +0.47 1202 |   +0.85  778 |  +14.61  422 |  St. John's (NY)
 873  Diego Trejo-Delgado       =  +1.32      181  |   +0.81  910 |   +0.51 1082 |   -0.10 1583 |  Idaho
 874  Caleb Blackwell           =  +1.32      117  |   +1.12  693 |   +0.19 1419 |   +9.10  763 |  Tarleton St.
 875  Brandon Garrison          =  +1.31      292  |   +1.96  290 |   -0.64 2301 |   +5.72 1061 |  Alabama
 876  Fynn Lastring             =  +1.31      239  |   +0.58 1111 |   +0.74  869 |   +6.98  949 |  New Mexico
 877  Aiden Argabright          =  +1.31      407  |   +0.92  836 |   +0.39 1197 |   +7.27  930 |  Richmond
 878  Madden Collins            =  +1.31      386  |   +1.87  323 |   -0.56 2211 |   +0.39 1542 |  American
 879  Jahki Gupton              =  +1.30      194  |   +3.23   37 |   -1.92 3100 |   -4.99 2022 |  Norfolk St.
 880  Jevon Hill                =  +1.30      263  |   +1.39  536 |   -0.09 1724 |   +7.43  915 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Kobi Pearson              =  +1.30      188  |   +1.12  697 |   +0.18 1439 |   +6.88  954 |  SFA
 882  Conrad Luczynski          =  +1.30      132  |   +0.96  801 |   +0.34 1259 |   -2.25 1775 |  Central Mich.
 883  Yanis Bamba               =  +1.30      181  |   -0.99 2583 |   +2.29   98 |   -2.29 1783 |  Maine
 884  Miles Rubin               =  +1.30      296  |   +0.54 1138 |   +0.76  847 |  +11.22  609 |  Tennessee
 885  Caden Wilkins             =  +1.30      247  |   +1.19  644 |   +0.10 1526 |   +5.36 1103 |  St. Thomas (MN)
 886  DeShawn Gory              =  +1.30      448  |   +1.19  648 |   +0.11 1522 |  +13.79  467 |  Oregon St.
 887  Taylor Bol Bowen          =  +1.30      122  |   +0.92  833 |   +0.37 1212 |  +12.53  530 |  Oregon
 888  Donovan Criss             =  +1.29      173  |   +0.14 1543 |   +1.16  561 |  +12.70  522 |  UTEP
 889  Nedas Raupelis            =  +1.29      217  |   +1.01  766 |   +0.28 1339 |  +11.14  614 |  Rhode Island
 890  David Douglas Jr.         =  +1.28      358  |   +1.30  592 |   -0.02 1655 |   +2.85 1320 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Mikey Williams            =  +1.28      209  |   -0.75 2381 |   +2.03  152 |   -1.31 1686 |  Sacramento St.
 892  Reid Cason                =  +1.28      170  |   +0.51 1162 |   +0.77  835 |  +10.11  691 |  UTEP
 893  Aginaldo Neto             =  +1.28      442  |   +1.09  720 |   +0.19 1426 |   +8.33  824 |  Boise St.
 894  Ted Neal                  =  +1.28      208  |   +0.30 1381 |   +0.98  694 |   +5.03 1125 |  App State
 895  Nolan Groves              =  +1.28      173  |   -1.76 3021 |   +3.03   22 |  +17.26  294 |  Minnesota
 896  Landen Joseph             =  +1.28      316  |   +1.07  732 |   +0.20 1413 |   +5.57 1083 |  Dayton
 897  Jamie Kaiser, Jr.         =  +1.27      404  |   +1.17  660 |   +0.10 1531 |   +6.52  987 |  Richmond
 898  Malchiah Marable          =  +1.27      179  |   +0.37 1304 |   +0.90  747 |   +1.62 1422 |  Central Ark.
 899  Gregory Dunson Jr         =  +1.27      177  |   +1.37  548 |   -0.10 1730 |   +5.50 1091 |  Colorado St.
 900  Josh Bowman               =  +1.27      147  |   +1.08  727 |   +0.19 1432 |   +8.96  778 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Jonathan Sanderson        =  +1.26      204  |   +1.21  629 |   +0.05 1579 |  +10.79  639 |  Notre Dame
 902  Makaih Williams           =  +1.26      173  |   +0.69 1012 |   +0.57 1024 |  +15.87  350 |  Grand Canyon
 903  Eli Herbert               =  +1.26      308  |   +1.60  430 |   -0.34 1979 |   +8.08  843 |  Liberty
 904  Tijan Saine Jr.           =  +1.26      370  |   +1.48  488 |   -0.22 1869 |   +3.50 1267 |  FIU
 905  Darius Ratliff            =  +1.26      271  |   -0.08 1766 |   +1.33  459 |  +17.72  276 |  Southern California
 906  Khaafiq Myers             =  +1.26      381  |   +0.25 1434 |   +1.00  671 |   +8.93  780 |  Saint Joseph's
 907  Kaleb Glenn               =  +1.25      187  |   +0.01 1668 |   +1.24  504 |  +16.43  325 |  Michigan St.
 908  Kevin Overton             =  +1.25      247  |   -0.61 2261 |   +1.87  197 |  +14.44  431 |  Auburn
 909  Marcus Kell               =  +1.25      310  |   +1.30  590 |   -0.05 1687 |   +8.23  833 |  Furman
 910  Eli Sancomb               =  +1.25      345  |   +2.00  268 |   -0.75 2403 |   +7.91  865 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Dominic Eason             =  +1.25      285  |   +0.41 1270 |   +0.84  782 |   +5.67 1074 |  Lamar University
 912  Ven-Allen Lubin           =  +1.25      431  |   +0.62 1069 |   +0.63  971 |  +10.46  665 |  NC State
 913  Corneilous Williams       =  +1.24      196  |   +2.10  234 |   -0.86 2496 |   +4.13 1214 |  Memphis
 914  Peyton McCollum           =  +1.24      171  |   +1.71  377 |   -0.47 2123 |  +16.63  319 |  Iowa
 915  Jayden Harris             =  +1.24      284  |   +0.66 1039 |   +0.57 1022 |   +0.25 1549 |  UMass Lowell
 916  Terrence Brown            =  +1.23      396  |   +0.27 1417 |   +0.96  703 |   +4.72 1153 |  North Carolina
 917  Eli Shetlar               =  +1.23      280  |   +0.22 1462 |   +1.01  665 |   +3.32 1283 |  Drake
 918  Nathan De Sousa           =  +1.23      187  |   +1.71  374 |   -0.48 2139 |   +6.63  977 |  Gonzaga
 919  Benjamin Schuch           =  +1.23      121  |   +1.12  700 |   +0.12 1515 |  +15.60  362 |  New Mexico
 920  Brayden Boe               =  +1.23      170  |   +0.61 1082 |   +0.62  979 |  +20.49  168 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Jalen Wilson              =  +1.23      190  |   -0.23 1923 |   +1.46  392 |   -2.04 1752 |  UNI
 922  Garret Dutro              =  +1.23      159  |   +0.67 1034 |   +0.56 1037 |   -0.55 1618 |  Montana
 923  Jayce Nathaniel           =  +1.23      247  |   +0.55 1133 |   +0.67  926 |   +8.20  837 |  UIC
 924  Shawn Simmons II          =  +1.22      174  |   +0.40 1278 |   +0.82  802 |   +6.00 1035 |  Houston Christian
 925  Iyran Francis Jr.         =  +1.22      263  |   +0.48 1195 |   +0.74  865 |   +6.99  948 |  Louisiana Tech
 926  Stas Sivka                =  +1.22      216  |   +0.70 1002 |   +0.52 1073 |   +2.69 1333 |  William & Mary
 927  Aleksa Milenkovic         =  +1.22      142  |   +0.79  926 |   +0.43 1166 |   -0.28 1597 |  California Baptist
 928  Cole Certa                =  +1.22      454  |   -0.35 2040 |   +1.56  331 |   +1.55 1428 |  Clemson
 929  Ben Defty                 =  +1.21      248  |   +0.52 1150 |   +0.69  915 |  +14.59  424 |  Arizona St.
 930  Johan Munch               =  +1.21      213  |   +0.58 1108 |   +0.63  966 |  +11.65  587 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Aleks Alston              =  +1.21      223  |   +0.73  980 |   +0.48 1111 |   +3.02 1302 |  UAB
 932  Maki Johnson              =  +1.21      312  |   +2.98   60 |   -1.77 3049 |   +5.93 1041 |  ETSU
 933  Julius Halaifonua         =  +1.20      299  |   +1.02  760 |   +0.18 1436 |  +14.83  408 |  Oklahoma St.
 934  Mohammad Habhab           =  +1.20      333  |   +0.04 1645 |   +1.16  558 |   +3.48 1271 |  Eastern Mich.
 935  Jemai Lake                =  +1.20      170  |   +0.87  869 |   +0.33 1269 |  +18.44  244 |  Oregon St.
 936  Rob Dockery               =  +1.20      262  |   +0.13 1547 |   +1.07  628 |   +1.23 1452 |  La Salle
 937  Christophe Pare           =  +1.20      156  |   -0.57 2234 |   +1.77  228 |   -7.61 2267 |  UIW
 938  Kendall Campbell          =  +1.20      228  |   +0.48 1192 |   +0.72  895 |   +6.62  979 |  ETSU
 939  Zach Clemence             =  +1.20      254  |   +0.58 1102 |   +0.61  987 |  +14.26  439 |  Texas A&M
 940  Augustus Gerhart          =  +1.19      290  |   +0.81  909 |   +0.38 1205 |   +3.25 1286 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Nick Townsend             =  +1.19      444  |   +0.43 1251 |   +0.76  843 |   +8.16  839 |  Stanford
 942  Kyle Evans                =  +1.19      198  |   +0.10 1570 |   +1.09  616 |  +11.48  598 |  NC State
 943  Jake DiMichele            =  +1.19      254  |   +0.84  883 |   +0.34 1247 |  +10.10  692 |  Duquesne
 944  Brock Vice                =  +1.19      336  |   +1.19  647 |   -0.01 1636 |   +2.93 1313 |  Kansas St.
 945  Kristian Gonzalez         =  +1.18      267  |   +0.60 1092 |   +0.59 1010 |   -0.55 1617 |  Idaho
 946  Mouhamed Sylla            =  +1.18      258  |   +1.05  748 |   +0.13 1495 |  +15.93  349 |  West Virginia
 947  Nick Allen                =  +1.18      147  |   +0.30 1384 |   +0.88  756 |   +9.22  753 |  Illinois St.
 948  Adriel Nyorha             =  +1.18      435  |   +1.23  623 |   -0.05 1684 |   +5.03 1124 |  Pacific
 949  Pearson Carmichael        =  +1.18      304  |   +0.77  940 |   +0.40 1185 |   +9.13  761 |  Boise St.
 950  Elmarko Jackson           =  +1.18      455  |   +2.05  251 |   -0.88 2518 |   +7.25  933 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  KJ Younger                =  +1.17      215  |   +0.30 1380 |   +0.87  761 |  +14.35  435 |  Texas St.
 952  Jake Wilkins              =  +1.17      317  |   +0.41 1274 |   +0.77  838 |  +10.36  673 |  California
 953  Javan Simmons             =  +1.17      341  |   +1.45  499 |   -0.28 1913 |   +6.60  982 |  Ohio
 954  Jonathan Moss             =  +1.17      216  |   -0.34 2038 |   +1.51  359 |   +3.91 1234 |  App State
 955  Lee Dort                  =  +1.17      143  |   +0.69 1009 |   +0.48 1116 |  +12.98  508 |  California
 956  Jordan Clayton            =  +1.17      367  |   +0.74  977 |   +0.43 1160 |   +2.29 1374 |  Massachusetts
 957  Scottie Hubbard           =  +1.17      135  |   +1.00  772 |   +0.17 1458 |   +9.69  723 |  Old Dominion
 958  Isaiah Chappell           =  +1.16      315  |   +0.75  962 |   +0.41 1177 |   +7.67  892 |  UC Davis
 959  AJ Bates                  =  +1.16      143  |   -0.19 1872 |   +1.35  452 |  +20.15  181 |  Utah St.
 960  Preston Fowler            =  +1.16      384  |   +1.77  352 |   -0.61 2264 |   +8.87  788 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Kolton Mitchell           =  +1.16      319  |   +1.74  360 |   -0.59 2240 |   +7.40  918 |  Ohio
 962  Dax Hall                  =  +1.15      251  |   +2.34  168 |   -1.18 2754 |  +10.03  696 |  New Mexico
 963  Emmanuel Okorafor         =  +1.15      114  |   +0.85  879 |   +0.30 1301 |  +10.40  670 |  Wichita St.
 964  Johnny Kinziger           =  +1.15      448  |   +1.59  434 |   -0.44 2094 |   +4.12 1215 |  Illinois St.
 965  Tyler Doyle               =  +1.14      401  |   +1.10  716 |   +0.04 1585 |   -3.89 1920 |  Bellarmine
 966  CHRIS.JONES               =  +1.14      215  |   +0.47 1198 |   +0.66  939 |   +4.56 1172 |  Georgia St.
 967  Momo Nkugwa               =  +1.14      305  |   +1.25  606 |   -0.12 1760 |   +0.06 1562 |  Vermont
 968  Kiyan Anthony             =  +1.13      298  |   -0.33 2028 |   +1.46  384 |  +15.19  382 |  Syracuse
 969  Ege Demir                 =  +1.13      226  |   +0.49 1181 |   +0.64  958 |  +10.34  675 |  Duquesne
 970  Del Jones                 =  +1.13      141  |   -0.76 2392 |   +1.89  188 |  +10.17  685 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  CJ Luster                 =  +1.13      295  |   +2.32  173 |   -1.19 2759 |   +9.28  749 |  UNCW
 972  Augustinas Kiudulas       =  +1.13      246  |   -0.07 1758 |   +1.20  538 |   +5.53 1089 |  Western Mich.
 973  Isaiah Johnson-Arigu      =  +1.13      350  |   +1.56  456 |   -0.43 2082 |   -2.97 1826 |  UNI
 974  Alex Harper               =  +1.13      205  |   +1.06  741 |   +0.06 1570 |   +1.11 1464 |  Charleston So.
 975  Caden Powell              =  +1.13      230  |   +0.49 1184 |   +0.63  964 |  +14.08  450 |  Baylor
 976  Cade Bennett              =  +1.12      220  |   +1.27  601 |   -0.15 1787 |   -7.08 2205 |  Northern Ariz.
 977  Cade Norris               =  +1.12      382  |   +1.82  336 |   -0.70 2356 |   -1.08 1667 |  Samford
 978  Brooklyn Hicks            =  +1.12      342  |   +0.15 1532 |   +0.97  696 |   +1.99 1399 |  CSUN
 979  Dylan Ducommun            =  +1.12      308  |   +0.60 1085 |   +0.52 1071 |   -2.12 1760 |  Buffalo
 980  Joaquim Boumtje Boumtje   =  +1.12      281  |   -0.07 1752 |   +1.18  546 |  +12.45  534 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Braeden Carrington        =  +1.12      351  |   +0.18 1497 |   +0.93  721 |   +5.80 1053 |  Wisconsin
 982  Darrel Yepdo              =  +1.12      163  |   +0.94  819 |   +0.18 1448 |   +4.10 1219 |  Vermont
 983  RJ Jones                  =  +1.12      192  |   +0.60 1087 |   +0.52 1075 |   +0.46 1538 |  Washington St.
 984  Jeremiah Davis            =  +1.11      251  |   +2.24  193 |   -1.13 2720 |   +1.92 1406 |  Montana St.
 985  London Praytor            =  +1.11      134  |   -0.02 1698 |   +1.13  582 |   +3.30 1284 |  Montana St.
 986  Sean Logan                =  +1.11      352  |   -1.04 2615 |   +2.15  120 |   +9.22  752 |  Saint Joseph's
 987  BJ Ranson                 =  +1.11      372  |   -0.41 2102 |   +1.52  357 |   +9.30  746 |  Saint Joseph's
 988  Keyon Kensie Jr.          =  +1.11      185  |   +0.80  917 |   +0.31 1296 |   +8.99  774 |  Nevada
 989  Hudson Scroggins          =  +1.10      133  |   +1.29  598 |   -0.19 1834 |   +7.93  861 |  Valparaiso
 990  Ade Popoola               =  +1.10      313  |   +0.43 1245 |   +0.67  932 |   +9.08  764 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Trevian Carson            =  +1.10      157  |   +0.35 1324 |   +0.75  854 |  +16.42  327 |  Cincinnati
 992  Aidan Cammann             =  +1.10      209  |   +0.46 1210 |   +0.64  961 |  +11.08  619 |  Stanford
 993  Kris Keinys               =  +1.10      198  |   +0.55 1135 |   +0.55 1041 |   +4.16 1211 |  Houston Christian
 994  Clayton Parker            =  +1.09      335  |   +1.92  303 |   -0.82 2466 |   -2.99 1827 |  Morehead St.
 995  Chaze Harris              =  +1.09      261  |   +2.06  249 |   -0.97 2585 |   +8.99  775 |  Charlotte
 996  Brett Freeman             =  +1.09      140  |   -0.48 2166 |   +1.57  326 |   -1.65 1724 |  Tarleton St.
 997  Mekai Johnson             =  +1.09      153  |   -0.37 2070 |   +1.46  387 |  +10.18  683 |  Saint Joseph's
 998  Hunter Harding            =  +1.09      173  |   +0.94  822 |   +0.15 1479 |   -0.93 1648 |  Elon
 999  Bol Agu                   =  +1.08      277  |   -0.43 2124 |   +1.51  360 |   -5.49 2065 |  FDU
1000  Ethan Elliott             =  +1.08      221  |   +0.16 1520 |   +0.92  730 |   +3.82 1239 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Al Amadou                 =  +1.08      108  |   +1.56  453 |   -0.48 2138 |   -8.29 2326 |  Milwaukee
1002  Dasonte Bowen             =  +1.08      415  |   +1.09  718 |   -0.01 1639 |   +5.25 1112 |  Penn St.
1003  Isaiah Brown              =  +1.08      185  |   +0.75  957 |   +0.33 1273 |  +15.22  381 |  Florida
1004  Aaron Goldstein           =  +1.08      125  |   +1.30  588 |   -0.23 1871 |   +2.45 1357 |  South Alabama
1005  Chendall Weaver           =  +1.08      223  |   +0.56 1120 |   +0.51 1078 |  +15.31  378 |  Houston
1006  Tunde Vahlberg Fasasi     =  +1.08      382  |   +0.36 1312 |   +0.71  897 |   +7.86  872 |  New Mexico
1007  Erik Makke                =  +1.07      305  |   +1.94  296 |   -0.87 2506 |   +2.66 1336 |  SFA
1008  Alex Wilkins              =  +1.07      330  |   +1.34  563 |   -0.27 1902 |   +8.26  830 |  Kentucky
1009  Denis Badalau             =  +1.07      151  |   -0.31 1995 |   +1.38  434 |   +4.57 1171 |  Towson
1010  Talis Soulhac             =  +1.07      307  |   -0.31 1997 |   +1.38  435 |  +16.83  312 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Chase Walker              =  +1.06      252  |   +2.78   90 |   -1.72 3031 |   +5.89 1047 |  Illinois St.
1012  Lance Waddles             =  +1.06      449  |   +2.05  253 |   -0.99 2603 |   -2.27 1778 |  Campbell
1013  Jalin Holland             =  +1.06      325  |   +0.28 1399 |   +0.78  829 |   +7.67  894 |  Colorado
1014  Derek Rollins             =  +1.06      159  |   +0.31 1373 |   +0.75  850 |   -2.25 1774 |  Lindenwood
1015  Hudson Mayes              =  +1.06      299  |   +1.14  685 |   -0.08 1719 |   +8.24  831 |  New Mexico
1016  Matas Buteliauskas        =  +1.06      123  |   -0.51 2187 |   +1.57  328 |   +3.01 1304 |  Buffalo
1017  Tyus Parrish-Tillman      =  +1.06      217  |   -0.08 1771 |   +1.14  580 |   -0.93 1647 |  UC Riverside
1018  Malick Diallo             =  +1.06      182  |   -0.35 2041 |   +1.41  420 |   +4.47 1180 |  Loyola Chicago
1019  Brandon Rechsteiner       =  +1.05      457  |   +0.79  924 |   +0.26 1357 |   +2.37 1369 |  Kansas St.
1020  Rolyns Aligbe             =  +1.05      201  |   -0.42 2121 |   +1.48  376 |  +11.95  562 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Mookie Cook               =  +1.05      250  |   +0.58 1101 |   +0.47 1127 |   +7.41  917 |  San Jose St.
1022  Giannos Xanthopoulos      =  +1.05      128  |   -0.53 2207 |   +1.58  313 |   +2.04 1390 |  New Hampshire
1023  Jurian Dixon              =  +1.05      108  |   +0.43 1247 |   +0.62  983 |  +20.38  175 |  Virginia
1024  Joe Sayler                =  +1.05      311  |   +1.66  394 |   -0.61 2267 |   +5.21 1117 |  South Dakota St.
1025  Jeremiah Jackson          =  +1.04      406  |   +1.57  448 |   -0.53 2179 |   +4.42 1182 |  Southern Ill.
1026  Micah Smith               =  +1.04      235  |   +0.19 1490 |   +0.85  775 |   -5.53 2068 |  West Ga.
1027  Cobi Campbell             =  +1.04      154  |   +2.04  259 |   -1.00 2623 |  +12.55  528 |  Liberty
1028  Braylon Wenger            =  +1.04      390  |   -0.33 2023 |   +1.37  442 |   +5.03 1126 |  Louisiana Tech
1029  Jason Scott               =  +1.04      106  |   +1.72  369 |   -0.68 2339 |   -2.20 1771 |  Cal Poly
1030  Brayden Young             =  +1.04      246  |   -0.76 2388 |   +1.79  219 |   +0.03 1566 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Khoi Thurmon              =  +1.03      199  |   -0.13 1824 |   +1.16  559 |   +6.68  971 |  Old Dominion
1032  Cameron Lomax             =  +1.03      120  |   +2.05  252 |   -1.03 2640 |  +15.86  351 |  SMU
1033  Jaiden Glover-Toscano     =  +1.02      336  |   +0.29 1391 |   +0.73  875 |  +10.72  643 |  Saint Joseph's
1034  Jaydon Young              =  +1.02      226  |   +1.47  491 |   -0.45 2102 |   +6.40  999 |  North Carolina
1035  Jonas Nichols             =  +1.02      172  |   +1.50  484 |   -0.47 2125 |   +4.92 1140 |  Houston Christian
1036  DJ Hudson                 =  +1.02      140  |   +0.83  898 |   +0.19 1421 |  +11.48  597 |  UIC
1037  Christian King            =  +1.02      218  |   +1.11  705 |   -0.09 1727 |   +2.60 1339 |  Montana St.
1038  EJ Horton                 =  +1.02      189  |   -1.28 2788 |   +2.30   97 |   +7.34  926 |  North Texas
1039  Jalen Jackson             =  +1.02      368  |   +0.81  907 |   +0.20 1410 |   +7.67  893 |  Butler
1040  Brandon Jennings          =  +1.01      276  |   +1.23  619 |   -0.22 1863 |   +9.95  702 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Parker Jones              =  +1.01      360  |   +1.05  747 |   -0.04 1676 |   -1.48 1704 |  Colgate
1042  Miles Byrd                =  +1.01      394  |   -0.48 2164 |   +1.49  373 |   +4.97 1130 |  Providence
1043  Grayson Grove             =  +1.01      212  |   +1.30  594 |   -0.29 1932 |  +10.83  634 |  Minnesota
1044  Dai Dai Ames              =  +1.01      274  |   +0.00 1678 |   +1.00  667 |   +9.19  755 |  Tennessee
1045  Jahmere Tripp             =  +1.00      271  |   +0.68 1021 |   +0.32 1279 |  +12.07  557 |  Rhode Island
1046  Mason Ritter              =  +1.00      322  |   +1.43  511 |   -0.43 2080 |   +7.36  921 |  Columbia
1047  Larry Johnson             =  +1.00      320  |   +2.01  266 |   -1.01 2630 |   +6.46  995 |  McNeese
1048  JaQualon "JQ" Roberts     =  +1.00      165  |   +0.54 1139 |   +0.46 1133 |  +14.16  443 |  Davidson
1049  Zayden High               =  +1.00      379  |   +0.61 1078 |   +0.39 1203 |   +8.12  841 |  South Fla.
1050  Boubacar Djigo            =  +1.00      142  |   +0.33 1348 |   +0.67  933 |   +8.68  801 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Sader Servilus            =  +0.99      207  |   -0.15 1841 |   +1.14  578 |   +7.14  940 |  Valparaiso
1052  Zach Kinziger             =  +0.99      183  |   +0.86  875 |   +0.14 1492 |   +7.63  900 |  Wisconsin
1053  Jonathan Barton           =  +0.99      228  |   -0.71 2347 |   +1.71  261 |   +3.97 1227 |  Towson
1054  Moussa Konare             =  +0.99      179  |   +0.02 1664 |   +0.98  695 |   +4.25 1198 |  Western Ky.
1055  Tiefing Diawara           =  +0.99      149  |   +1.97  286 |   -0.98 2594 |   +8.95  779 |  South Fla.
1056  Arden Conyers             =  +0.99      216  |   +0.80  915 |   +0.19 1431 |  +10.92  630 |  Charlotte
1057  Shane Pendergrass         =  +0.99      170  |   +0.69 1013 |   +0.30 1303 |  +15.49  369 |  George Mason
1058  Decarl Payne              =  +0.99      143  |   +0.25 1438 |   +0.74  866 |   +8.89  784 |  ETSU
1059  Triston Wilson            =  +0.99      386  |   +1.23  621 |   -0.24 1880 |   -4.50 1977 |  Presbyterian
1060  Damon Howard Jr           =  +0.99      108  |   -0.40 2096 |   +1.39  432 |  +12.20  552 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Anquan Boldin Jr.         =  +0.99      275  |   +0.43 1250 |   +0.56 1038 |   -5.68 2090 |  Stonehill
1062  Sheek Pearson             =  +0.98      133  |   +0.34 1331 |   +0.64  962 |  +15.96  345 |  Saint Louis
1063  Dhani Miller              =  +0.98      315  |   -0.20 1880 |   +1.17  551 |   +3.17 1295 |  Kent St.
1064  Tamiel Green              =  +0.98      197  |   -0.02 1696 |   +0.99  681 |   -6.18 2123 |  Northern Ariz.
1065  Michael Mora              =  +0.98      253  |   +0.63 1066 |   +0.35 1235 |  +10.03  697 |  Wyoming
1066  Ryan Jackson, Jr.         =  +0.98      132  |   +0.64 1056 |   +0.33 1266 |   +9.94  704 |  UTEP
1067  Trevon Payton             =  +0.97      342  |   -0.60 2254 |   +1.58  318 |   -1.07 1665 |  Bradley
1068  Ndewedo Newbury           =  +0.97      260  |   -0.40 2093 |   +1.37  438 |   +4.30 1194 |  San Francisco
1069  Morris Ugusuk             =  +0.97      344  |   +1.56  452 |   -0.59 2248 |   +6.39 1000 |  Stony Brook
1070  Trevon Carter-Givens      =  +0.97      129  |   -0.39 2083 |   +1.36  445 |  +13.06  502 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Arrinten Page             =  +0.97      261  |   -0.10 1792 |   +1.07  626 |   +4.15 1212 |  Providence
1072  Amon Dörries              =  +0.97      334  |   +2.16  211 |   -1.19 2761 |   +6.82  959 |  Richmond
1073  Michael Marcus Jr.        =  +0.97      121  |   +0.85  880 |   +0.12 1508 |  +16.91  306 |  George Mason
1074  Max Pikaar                =  +0.96      368  |   +1.85  327 |   -0.89 2527 |   +4.58 1166 |  Southern Ill.
1075  Chace Holley              =  +0.96      220  |   -0.29 1986 |   +1.25  497 |   +4.73 1152 |  San Diego
1076  Mike James                =  +0.96      426  |   -0.07 1754 |   +1.03  654 |   +6.87  955 |  South Fla.
1077  Logan Duncomb             =  +0.96      335  |   +1.82  334 |   -0.86 2498 |  +12.32  546 |  Notre Dame
1078  Jamal Sumlin              =  +0.96      302  |   +0.68 1017 |   +0.28 1337 |   +3.00 1306 |  Kent St.
1079  Matthieu Biembongo        =  +0.96      115  |   -0.92 2527 |   +1.88  192 |   -0.95 1650 |  Western Ill.
1080  Terrance Arceneaux        =  +0.96      173  |   +0.44 1242 |   +0.52 1070 |  +16.85  310 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Olivier Rioux             =  +0.96      204  |   +0.56 1124 |   +0.40 1192 |   +5.24 1113 |  UC Irvine
1082  Chansey Willis Jr.        =  +0.95      347  |   +0.30 1379 |   +0.65  949 |   +2.63 1337 |  Kent St.
1083  Malik Mack                =  +0.95      438  |   +0.64 1060 |   +0.31 1288 |   +3.64 1254 |  Providence
1084  Sean Cusano               =  +0.95      167  |   +1.40  527 |   -0.45 2100 |   +6.33 1006 |  Chattanooga
1085  Mason Fuentes             =  +0.95      196  |   +0.03 1647 |   +0.92  737 |   -7.20 2218 |  Stetson
1086  Katrelle Harmon           =  +0.95      305  |   +0.63 1067 |   +0.32 1278 |   +6.38 1001 |  Creighton
1087  John Bol                  =  +0.95      319  |   +0.19 1491 |   +0.76  848 |   +5.54 1086 |  UCF
1088  Ozgur Cengiz              =  +0.94      229  |   +1.72  371 |   -0.77 2427 |   +5.39 1099 |  Stony Brook
1089  Jaylen Smith              =  +0.94      421  |   +1.03  758 |   -0.08 1722 |   +3.48 1270 |  Kansas City
1090  Jordy Barnes              =  +0.94      310  |   +0.03 1646 |   +0.91  743 |   +1.00 1475 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  LA Pratt                  =  +0.93      436  |   +1.20  640 |   -0.27 1907 |   -0.42 1604 |  Northwestern
1092  Ernas Valauskas           =  +0.93      155  |   -0.06 1748 |   +0.99  682 |   +8.02  856 |  Dartmouth
1093  Jeremiah Johnson          =  +0.93      204  |   +0.56 1122 |   +0.37 1221 |   +9.74  721 |  Tulsa
1094  Quel'Ron House            =  +0.93      271  |   +1.18  657 |   -0.25 1889 |  +13.13  500 |  Texas St.
1095  Marqus Marion             =  +0.93      298  |   +0.50 1175 |   +0.43 1163 |   +2.86 1319 |  ETSU
1096  Ben Bradford              =  +0.93      354  |   +0.04 1636 |   +0.89  755 |   +2.43 1361 |  Col. of Charleston
1097  Dontrez Williams          =  +0.92      270  |   +0.46 1220 |   +0.47 1130 |   +1.74 1415 |  UNLV
1098  Jibbe Sicking             =  +0.92      327  |   -1.06 2631 |   +1.98  164 |   +4.65 1159 |  Kansas City
1099  Marley Zeller             =  +0.92      142  |   +0.32 1353 |   +0.59 1006 |   +4.52 1176 |  Cal St. Fullerton
1100  Jules Isebaert            =  +0.91      127  |   -0.03 1708 |   +0.94  716 |   +0.05 1564 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Colin White               =  +0.91      136  |   -0.24 1937 |   +1.15  566 |   +9.67  725 |  Akron
1102  Kanye Clary               =  +0.91      118  |   +0.29 1385 |   +0.62  984 |  +10.51  661 |  Oklahoma St.
1103  Ruben Dominguez           =  +0.91      257  |   -0.43 2122 |   +1.33  458 |  +11.07  621 |  Xavier
1104  Amadou Doumbia            =  +0.91      249  |   +0.08 1593 |   +0.82  800 |   +7.92  863 |  Arkansas St.
1105  Jaylen Fenner             =  +0.91      421  |   -0.72 2351 |   +1.62  295 |   +4.73 1151 |  Louisiana Tech
1106  Grant Neal                =  +0.90      180  |   +0.34 1339 |   +0.56 1030 |   -2.99 1828 |  Bellarmine
1107  Alex Mack                 =  +0.90      214  |   -0.07 1760 |   +0.97  698 |  -10.47 2524 |  Canisius
1108  De'Ante Green             =  +0.90      336  |   +0.86  874 |   +0.04 1586 |   +7.84  877 |  Tennessee Tech
1109  Emmanuel Innocenti        =  +0.90      253  |   +0.84  892 |   +0.06 1568 |  +10.22  679 |  Arizona St.
1110  Jaylin Stewart            =  +0.90      113  |   +1.42  518 |   -0.52 2170 |   +6.26 1012 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Eli Wilborn               =  +0.90      209  |   -1.03 2602 |   +1.92  176 |   +1.14 1458 |  Merrimack
1112  Elias Rapieque            =  +0.90      196  |   -1.25 2771 |   +2.14  122 |   +4.38 1187 |  Loyola Chicago
1113  Vincent Delano            =  +0.90      230  |   +0.93  828 |   -0.03 1671 |   -6.24 2133 |  Northern Colo.
1114  Beau Billingsley          =  +0.89      192  |   -0.21 1898 |   +1.10  609 |   -1.24 1681 |  A&M-Corpus Christi
1115  Billy White III           =  +0.89      249  |   +1.99  272 |   -1.10 2698 |  +10.36  674 |  SMU
1116  Cale Barclay              =  +0.89      238  |   +0.40 1282 |   +0.49 1105 |   -7.69 2271 |  Southern Utah
1117  Jimmie Williams           =  +0.89      261  |   +0.90  846 |   -0.02 1649 |   +8.04  849 |  Ohio St.
1118  Precious Idiaru           =  +0.89      274  |   +1.99  275 |   -1.10 2696 |   +1.05 1470 |  IU Indy
1119  Julius Price              =  +0.88      441  |   +0.47 1201 |   +0.41 1179 |   +7.34  924 |  Stanford
1120  David Tubek               =  +0.88      294  |   +0.90  849 |   -0.02 1659 |   -7.65 2270 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Khaman Maker              =  +0.88      192  |   +0.21 1475 |   +0.67  930 |   +7.94  860 |  Marshall
1122  Kerem Konan               =  +0.88      333  |   +0.66 1038 |   +0.21 1398 |   +7.85  873 |  Duquesne
1123  Saliou Niang              =  +0.88      349  |   +0.98  786 |   -0.11 1747 |  +17.44  289 |  LSU
1124  Jamari McDowell           =  +0.87      320  |   +1.69  385 |   -0.82 2462 |  +10.64  651 |  Wake Forest
1125  Cheikh Biteye             =  +0.87      114  |   -0.21 1907 |   +1.08  621 |   -3.94 1927 |  Nicholls
1126  Joshua Dalton             =  +0.86      342  |   +0.92  840 |   -0.06 1691 |   -3.01 1829 |  Elon
1127  Jaxson Thompson           =  +0.86      353  |   +1.27  602 |   -0.41 2062 |   +3.70 1246 |  Rice
1128  Kai Simpson               =  +0.86      355  |   +0.61 1080 |   +0.25 1371 |   -2.89 1824 |  Northwestern St.
1129  King Grace                =  +0.86      246  |   +1.60  427 |   -0.74 2391 |   +8.81  792 |  Mississippi St.
1130  Aidan McDowell            =  +0.86      342  |   +0.32 1358 |   +0.54 1056 |   -1.90 1736 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Cooper Schwieger          =  +0.86      218  |   -0.19 1873 |   +1.05  641 |  +11.77  575 |  Florida St.
1132  Frank Oguche              =  +0.86      234  |   +1.12  696 |   -0.26 1901 |   +7.69  889 |  Charlotte
1133  Anton Strelnikov          =  +0.86      220  |   +0.32 1360 |   +0.54 1057 |   +5.12 1120 |  Dartmouth
1134  Dominick Nelson           =  +0.85      319  |   -0.19 1876 |   +1.05  644 |   +0.49 1534 |  Utah Valley
1135  EJ Vernon                 =  +0.85      193  |   -0.82 2453 |   +1.67  273 |   +7.26  931 |  Boston U.
1136  Tyran Mason               =  +0.85      392  |   +0.60 1088 |   +0.25 1366 |   +3.74 1243 |  ETSU
1137  Isaac Hawkins             =  +0.85      181  |   +0.96  800 |   -0.11 1750 |   +1.25 1449 |  Utah Valley
1138  Ty Pence                  =  +0.85      254  |   +0.37 1305 |   +0.47 1119 |   +8.70  798 |  Akron
1139  Kole Williams             =  +0.84      247  |   +0.40 1285 |   +0.45 1146 |   -3.86 1915 |  Le Moyne
1140  Cameron Grant             =  +0.84      336  |   +1.42  515 |   -0.58 2230 |   -5.62 2080 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Benny Gealer              =  +0.84      325  |   +1.20  641 |   -0.36 2018 |   +7.49  911 |  UIC
1142  Jerrin Samuel             =  +0.84      147  |   +0.10 1574 |   +0.73  873 |  +10.15  688 |  Furman
1143  Kayde Dotson              =  +0.83      176  |   -0.21 1901 |   +1.04  649 |   -2.55 1800 |  UC San Diego
1144  Jayden Dawson             =  +0.83      297  |   +0.36 1319 |   +0.47 1125 |   +5.38 1100 |  Loyola Chicago
1145  Jalen Pitre               =  +0.83      194  |   +0.37 1303 |   +0.45 1144 |   -1.46 1700 |  Buffalo
1146  Eric Dibami               =  +0.82      202  |   -0.08 1770 |   +0.90  744 |  +10.88  632 |  UC Santa Barbara
1147  Alex Couto                =  +0.82      170  |   +0.83  899 |   -0.00 1632 |   -0.90 1645 |  Oral Roberts
1148  Jackson Holt              =  +0.82      241  |   +0.57 1118 |   +0.25 1368 |   -4.10 1943 |  Eastern Ky.
1149  Dragos Lungu              =  +0.82      380  |   +0.57 1112 |   +0.24 1376 |   +1.57 1427 |  Fresno St.
1150  Devon Pryor               =  +0.82      339  |   -0.18 1869 |   +1.00  676 |   -2.50 1798 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Yoav Vitlem               =  +0.81      423  |   -1.20 2743 |   +2.02  153 |   +3.21 1292 |  San Francisco
1152  TJ Coulter                =  +0.81      199  |   +0.72  984 |   +0.09 1537 |   +9.57  732 |  Nevada
1153  Corey Chest               =  +0.81      129  |   +0.84  884 |   -0.03 1669 |   +4.63 1160 |  McNeese
1154  Adlan Elamin              =  +0.81      169  |   -0.10 1797 |   +0.91  739 |  +14.90  403 |  Cincinnati
1155  Lase Olalere              =  +0.81      286  |   +0.05 1619 |   +0.75  855 |   -0.31 1599 |  Charleston So.
1156  Ishan Sharma              =  +0.81      376  |   +1.23  618 |   -0.43 2077 |  +10.71  645 |  Saint Louis
1157  Roman Siulepa             =  +0.80      184  |   -0.60 2253 |   +1.41  418 |  +19.12  223 |  Ole Miss
1158  Jamier Jones              =  +0.80      294  |   +0.46 1218 |   +0.35 1241 |   +6.15 1019 |  Missouri
1159  Tristen Guillouette       =  +0.80      139  |   +0.79  927 |   +0.01 1615 |   +7.13  941 |  FGCU
1160  Martay Barnes             =  +0.80      205  |   -0.11 1806 |   +0.92  734 |   +9.59  730 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Jayson Petty              =  +0.80      287  |   -0.41 2104 |   +1.21  530 |   -6.54 2162 |  Central Mich.
1162  Landon Vanderwarker       =  +0.80      195  |   -0.74 2367 |   +1.54  345 |   +4.55 1173 |  Kent St.
1163  Sasa Ciani                =  +0.79      194  |   -0.24 1934 |   +1.03  652 |   -3.09 1840 |  Sacramento St.
1164  Dorian Finister           =  +0.79      263  |   -0.22 1920 |   +1.02  659 |   +7.69  890 |  Charlotte
1165  Luka Savanovic            =  +0.79      114  |   +0.67 1031 |   +0.12 1504 |   +1.90 1407 |  Campbell
1166  Hamad Mousa               =  +0.79      322  |   +1.17  667 |   -0.38 2038 |   -6.52 2161 |  Cal Poly
1167  David Terrell Jr.         =  +0.79      319  |   +0.51 1165 |   +0.28 1335 |  +10.71  644 |  SMU
1168  Riley Jacobs              =  +0.79      365  |   +0.05 1620 |   +0.73  877 |   -6.25 2134 |  UMBC
1169  KJ Cochran                =  +0.78      171  |   +1.73  367 |   -0.94 2566 |   +2.42 1362 |  Santa Clara
1170  Davion Hill               =  +0.78      288  |   +1.69  381 |   -0.91 2543 |   +5.54 1087 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Chandler Watts            =  +0.78      163  |   +0.52 1152 |   +0.26 1358 |   -3.86 1914 |  Southern Miss.
1172  Jayden Riley              =  +0.78      122  |   -0.22 1914 |   +1.00  679 |   +0.99 1478 |  SIUE
1173  Solomon Ominu             =  +0.78      170  |   +0.19 1492 |   +0.59 1011 |   -7.31 2231 |  LSU New Orleans
1174  Cameron Fens              =  +0.77      134  |   +0.21 1474 |   +0.56 1035 |   +5.92 1043 |  North Carolina
1175  Kaden House               =  +0.77      250  |   +0.71  994 |   +0.06 1577 |   +4.82 1147 |  Maryland
1176  Andrew Osasuyi            =  +0.77      124  |   +0.15 1525 |   +0.61  985 |  +12.09  556 |  Georgia
1177  Christian Williams        =  +0.77      319  |   +0.69 1015 |   +0.08 1551 |   +3.23 1290 |  Cal St. Fullerton
1178  Foday Sheriff             =  +0.76      247  |   +1.47  494 |   -0.71 2360 |   -8.59 2348 |  Chicago St.
1179  Jamarion Davis-Fleming    =  +0.76      120  |   -0.61 2259 |   +1.37  441 |   +6.65  975 |  Alabama
1180  Rory Hawke                =  +0.76      112  |   +0.87  867 |   -0.11 1756 |  +12.40  538 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Isaiah Sutherland         =  +0.75      239  |   +0.41 1266 |   +0.34 1248 |   -0.74 1632 |  Green Bay
1182  Lathan Sommerville        =  +0.75      239  |   +1.11  706 |   -0.36 2004 |   +3.69 1247 |  Washington
1183  Dimitri Clerc             =  +0.75      112  |   +0.06 1610 |   +0.69  911 |   +6.70  969 |  Massachusetts
1184  Damarion Winston          =  +0.75      172  |   -1.01 2593 |   +1.76  230 |   -3.02 1832 |  A&M-Corpus Christi
1185  Karl Poom                 =  +0.75      170  |   +0.90  851 |   -0.15 1792 |   -4.03 1933 |  North Dakota St.
1186  Jaxon Prunty              =  +0.75      185  |   +0.53 1142 |   +0.21 1400 |   -3.02 1831 |  Western Caro.
1187  Oliver Kanden             =  +0.74      150  |   +1.33  568 |   -0.59 2244 |   +5.76 1056 |  Pepperdine
1188  Elijah Jones              =  +0.74      243  |   +0.14 1542 |   +0.61  991 |  +13.16  495 |  George Mason
1189  Ariik Mawien              =  +0.74      113  |   +0.69 1011 |   +0.05 1580 |   -1.92 1739 |  Northern Colo.
1190  Montana Wheeler           =  +0.74      191  |   +0.65 1051 |   +0.09 1541 |   +4.40 1185 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Michael Walz              =  +0.73      254  |   +0.80  918 |   -0.07 1704 |   +7.84  876 |  Charlotte
1192  Langston Redfield         =  +0.73      161  |   +0.62 1072 |   +0.12 1514 |   +4.97 1131 |  UC Irvine
1193  Marin Petkov              =  +0.73      151  |   -0.07 1764 |   +0.80  813 |   +6.10 1026 |  Ohio
1194  Kaia Isaac                =  +0.73      270  |   -1.11 2672 |   +1.83  209 |   -2.79 1813 |  Portland
1195  Jaquan Womack             =  +0.73      356  |   +0.45 1222 |   +0.27 1349 |   +3.18 1294 |  Towson
1196  Davian Williams           =  +0.72      226  |   +0.21 1476 |   +0.52 1076 |  -18.07 2974 |  Prairie View
1197  Keegan Harvey             =  +0.72      362  |   -0.40 2099 |   +1.13  589 |   -4.42 1970 |  Bryant
1198  Kameron Foman             =  +0.72      278  |   +0.48 1190 |   +0.24 1387 |   -8.17 2321 |  Chicago St.
1199  Bryson Lucas              =  +0.72      359  |   +2.17  207 |   -1.45 2912 |   +0.49 1533 |  FGCU
1200  Elijah Duval              =  +0.72      202  |   +0.90  845 |   -0.19 1829 |   +3.21 1291 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Hayden Tibbits            =  +0.72      465  |   +1.48  490 |   -0.76 2407 |   +3.27 1285 |  St. Thomas (MN)
1202  Caden Pierce              =  +0.72      294  |   +0.58 1107 |   +0.14 1488 |   +6.40  997 |  Purdue
1203  Dominik Robinson          =  +0.72      174  |   +0.52 1160 |   +0.20 1414 |   -1.91 1738 |  Washington St.
1204  Salim London              =  +0.72      415  |   +0.65 1050 |   +0.07 1563 |   +0.95 1484 |  UAB
1205  Reese Miller              =  +0.72      298  |   -0.36 2058 |   +1.08  620 |   +6.72  967 |  UTEP
1206  Nyk Lewis                 =  +0.71      372  |   +1.34  559 |   -0.63 2283 |   +9.84  712 |  VCU
1207  Quan Lax                  =  +0.71      222  |   +0.76  954 |   -0.04 1678 |   -3.71 1904 |  North Ala.
1208  Gasper Kocevar            =  +0.71      128  |   -0.03 1718 |   +0.74  862 |   +4.96 1135 |  Howard
1209  Aidan Hadaway             =  +0.71      162  |   -0.76 2396 |   +1.47  380 |   -1.24 1680 |  Green Bay
1210  Alier Maluk               =  +0.70      252  |   +1.70  378 |   -1.00 2626 |   +6.62  980 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Tom House                 =  +0.70      358  |   +1.72  373 |   -1.02 2635 |   +6.93  951 |  Furman
1212  Jon Mekonnen              =  +0.70      337  |   +0.82  903 |   -0.13 1767 |   +2.93 1314 |  South Dakota St.
1213  Evan Boisdur              =  +0.70      291  |   +0.36 1316 |   +0.34 1264 |   -0.52 1614 |  Abilene Christian
1214  TreVaun Clark             =  +0.70      126  |   +0.05 1628 |   +0.65  950 |   +0.00 1573 |  UT Arlington
1215  Jeremy Elyzee             =  +0.69      358  |   +1.30  595 |   -0.60 2259 |   +1.55 1429 |  UAB
1216  Curtis Givens III         =  +0.69      176  |   -0.56 2224 |   +1.25  498 |   +7.60  901 |  Ohio St.
1217  Josh Hayes                =  +0.69      237  |   -0.70 2335 |   +1.39  428 |   +0.85 1494 |  Tarleton St.
1218  Rytis Petraitis           =  +0.69      172  |   -0.20 1885 |   +0.89  753 |   +7.35  922 |  New Mexico
1219  Jaxson Ford               =  +0.69      216  |   +0.34 1334 |   +0.35 1236 |   -6.70 2178 |  East Texas A&M
1220  Demar Burton              =  +0.69      188  |   +0.32 1356 |   +0.37 1218 |  -10.73 2552 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Jackson Keith             =  +0.69      246  |   +0.12 1559 |   +0.57 1027 |  +11.07  620 |  Davidson
1222  Will James, Jr.           =  +0.68      289  |   -0.29 1983 |   +0.97  699 |   +0.41 1541 |  Toledo
1223  Daemar Kelly              =  +0.68      118  |   -0.25 1946 |   +0.93  723 |   -4.05 1937 |  Mercyhurst
1224  Kordrick Turner           =  +0.68      258  |   -0.38 2075 |   +1.06  636 |   -1.84 1731 |  Northwestern St.
1225  Massamba Diop             =  +0.68      262  |   +1.35  558 |   -0.67 2325 |   +6.55  985 |  Gonzaga
1226  Devin Royal               =  +0.68      406  |   +0.28 1405 |   +0.40 1187 |   +5.91 1046 |  Villanova
1227  Tajuan Simpkins           =  +0.68      287  |   +1.75  356 |   -1.08 2683 |   +9.01  771 |  Mississippi St.
1228  Elton James               =  +0.67      169  |   +0.49 1180 |   +0.18 1442 |   -0.51 1612 |  Ga. Southern
1229  Oscar Goodman             =  +0.67      129  |   +0.71  997 |   -0.04 1675 |  +11.93  563 |  Michigan
1230  Lazar Djokovic            =  +0.67      354  |   +0.09 1590 |   +0.58 1017 |  +10.13  690 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Izaiah Day                =  +0.67      165  |   +1.22  627 |   -0.55 2200 |   -3.52 1883 |  Morehead St.
1232  Brennan Miller            =  +0.67      257  |   +0.85  877 |   -0.18 1824 |   -2.18 1767 |  SIUE
1233  Travis Perry              =  +0.66      185  |   +0.23 1455 |   +0.43 1165 |   +9.48  739 |  Dayton
1234  Kany Musungay Tchanda     =  +0.66      141  |   +0.93  829 |   -0.27 1903 |   +0.14 1557 |  Longwood
1235  Dayan Nessah              =  +0.66      280  |   +0.14 1536 |   +0.52 1074 |   +5.95 1040 |  Loyola Chicago
1236  Kareem Stagg              =  +0.66      268  |   +1.92  304 |   -1.26 2801 |   +9.70  722 |  Georgia
1237  Will Felton               =  +0.66      275  |   +0.36 1317 |   +0.30 1302 |   +0.86 1492 |  N.C. A&T
1238  Arness Lawson             =  +0.66      188  |   +0.57 1116 |   +0.09 1545 |   +7.74  884 |  Duquesne
1239  JT Pettigrew              =  +0.66      346  |   +1.11  701 |   -0.46 2108 |   +4.37 1190 |  Valparaiso
1240  Bol Dengdit               =  +0.66      284  |   +0.18 1507 |   +0.48 1114 |   +5.34 1105 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Akbar Waheed III          =  +0.65      109  |   -0.46 2150 |   +1.12  598 |   +9.95  703 |  St. Bonaventure
1242  Trey Williams Jr          =  +0.65      132  |   +0.36 1315 |   +0.29 1316 |   +0.92 1487 |  Missouri St.
1243  Tucker Anderson           =  +0.65      224  |   +0.50 1170 |   +0.15 1478 |   -0.59 1624 |  Central Ark.
1244  Nic Codie                 =  +0.65      180  |   -0.80 2424 |   +1.45  395 |   +8.91  782 |  SMU
1245  Uriyah Rojas              =  +0.65      330  |   +1.39  532 |   -0.74 2393 |   +8.70  799 |  Wyoming
1246  Rene D'Amelio             =  +0.65      193  |   -0.10 1784 |   +0.75  858 |   -2.37 1790 |  California Baptist
1247  Matt Bewley               =  +0.65      124  |   -0.56 2226 |   +1.21  525 |   -7.05 2202 |  LIU
1248  Milhan Charles            =  +0.65      139  |   +0.55 1136 |   +0.10 1528 |   +2.76 1327 |  Fla. Atlantic
1249  Tim Franks                =  +0.65      328  |   +0.38 1294 |   +0.27 1352 |   +3.18 1293 |  St. Thomas (MN)
1250  Jasiah Jervis             =  +0.65      339  |   -0.08 1768 |   +0.73  887 |  +13.79  466 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  William Whorton           =  +0.65      138  |   +0.85  882 |   -0.20 1845 |   +5.61 1078 |  Memphis
1252  Gus Yalden                =  +0.64      152  |   +0.71  990 |   -0.07 1709 |   +5.59 1080 |  Vermont
1253  Seydina N'Diaye           =  +0.64      226  |   -0.49 2175 |   +1.13  584 |   +3.82 1240 |  FIU
1254  Kris Parker               =  +0.64      181  |   -1.09 2661 |   +1.73  250 |   +7.73  885 |  Kennesaw St.
1255  Ben Oosterbaan            =  +0.63      196  |   -0.20 1886 |   +0.83  789 |   +8.15  840 |  San Francisco
1256  Maruan Cicic              =  +0.63      153  |   +0.93  832 |   -0.29 1929 |   -0.63 1625 |  Green Bay
1257  AJ Storr                  =  +0.63      130  |   +0.47 1203 |   +0.16 1464 |   +1.92 1405 |  UNLV
1258  Caleb Hollenbeck          =  +0.63      233  |   +0.94  820 |   -0.31 1950 |   +6.71  968 |  Tennessee Tech
1259  Maksim Brnovic            =  +0.63      228  |   +0.75  967 |   -0.12 1758 |  +13.54  479 |  Arizona
1260  Kevon Vanderhorst         =  +0.63      481  |   -0.71 2346 |   +1.34  455 |   -0.59 1623 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Jayden Thomas             =  +0.63      217  |   -0.30 1989 |   +0.92  731 |   -4.84 2003 |  North Dakota
1262  Devin Williams            =  +0.62      251  |   +0.84  889 |   -0.22 1861 |   +7.02  945 |  Seton Hall
1263  Owen Bronston, Jr.        =  +0.62      177  |   -0.20 1891 |   +0.83  799 |   -7.71 2279 |  Cleveland St.
1264  Chidi Chiakwelu           =  +0.62      273  |   +0.34 1333 |   +0.28 1333 |   -3.67 1900 |  Presbyterian
1265  Ty-Laur Johnson           =  +0.62      266  |   -0.85 2472 |   +1.47  382 |   +0.59 1522 |  Tennessee St.
1266  Boden Williams            =  +0.62      383  |   +0.79  923 |   -0.18 1816 |   -4.80 1998 |  Oral Roberts
1267  Sam Orme                  =  +0.62      252  |   +0.12 1555 |   +0.49 1098 |  +14.14  446 |  Nebraska
1268  Buddy Hammer Jr.          =  +0.62      170  |   -0.05 1730 |   +0.66  937 |   +9.16  757 |  Akron
1269  Josh Smith                =  +0.61      251  |   +0.94  821 |   -0.33 1969 |   -4.62 1985 |  Southern Ind.
1270  Jaylen Harrell            =  +0.61      396  |   +0.81  911 |   -0.20 1839 |   -4.00 1931 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Baye Fall                 =  +0.61      165  |   +0.31 1374 |   +0.31 1295 |   +1.98 1403 |  Fresno St.
1272  Braelon Green             =  +0.61      317  |   -0.80 2426 |   +1.41  415 |   +2.26 1375 |  Eastern Mich.
1273  Elidjah Savane            =  +0.61      261  |   -0.78 2411 |   +1.39  431 |   -0.75 1636 |  Ga. Southern
1274  LJ Smith                  =  +0.61      227  |   +1.60  423 |   -1.00 2620 |   +9.15  760 |  Ohio St.
1275  Donovan Williams Jr.      =  +0.60      138  |   +1.32  577 |   -0.72 2367 |  +14.74  416 |  Georgia
1276  Torian Lee                =  +0.60      135  |   +0.19 1487 |   +0.41 1183 |   +4.77 1148 |  UC Irvine
1277  Devin Vanterpool          =  +0.60      173  |   -0.66 2302 |   +1.26  495 |   +2.77 1326 |  Providence
1278  Reid Ducharme             =  +0.60      434  |   +1.41  521 |   -0.81 2456 |   +4.22 1202 |  Siena
1279  Jevon Porter              =  +0.59      402  |   +0.95  815 |   -0.35 1994 |   +1.12 1461 |  LMU (CA)
1280  Fedor Zugic               =  +0.59      310  |   -0.48 2167 |   +1.08  623 |   +4.53 1174 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Anthony Thompson          =  +0.59      260  |   +0.10 1576 |   +0.49 1102 |  +10.15  689 |  Ohio St.
1282  Dillon Watt               =  +0.59      304  |   +0.56 1123 |   +0.03 1600 |   -2.68 1805 |  Army West Point
1283  Nate Malosa               =  +0.59      284  |   -1.16 2714 |   +1.75  235 |  -12.30 2655 |  Milwaukee
1284  Luke Rasmussen            =  +0.59      267  |   +0.06 1608 |   +0.53 1065 |   +4.22 1200 |  Marshall
1285  Jackson Hicke             =  +0.59      446  |   +0.09 1589 |   +0.50 1094 |   -0.70 1630 |  Princeton
1286  Dylan James               =  +0.59      318  |   -1.05 2623 |   +1.63  290 |  +14.99  397 |  George Washington
1287  Gabriel Landeira          =  +0.59      163  |   +0.28 1394 |   +0.30 1305 |   +8.86  789 |  Georgetown
1288  Rashaud Marshall          =  +0.58      242  |   -0.40 2097 |   +0.99  687 |   -3.64 1896 |  Austin Peay
1289  Korbin Dixon              =  +0.58      118  |   -0.66 2300 |   +1.24  505 |   +0.01 1570 |  Elon
1290  Isaiah Brown              =  +0.58      190  |   -0.03 1707 |   +0.61  992 |   +2.53 1347 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Yoav Berman               =  +0.58      364  |   +0.65 1053 |   -0.07 1701 |   +7.23  936 |  Duquesne
1292  Antoine Lorick III        =  +0.58      303  |   -0.05 1739 |   +0.63  965 |   -2.81 1817 |  Buffalo
1293  Noah Feddersen            =  +0.58      324  |   -0.64 2277 |   +1.22  518 |   +5.58 1081 |  Colorado
1294  Elijah Gertrude           =  +0.57      245  |   -0.10 1788 |   +0.67  931 |  +14.02  454 |  Virginia
1295  Christopher Kirkpatrick   =  +0.57      357  |   +1.25  614 |   -0.68 2335 |   -0.15 1586 |  Princeton
1296  Frederik Erichsen         =  +0.57      247  |   -0.38 2077 |   +0.95  708 |   -3.72 1905 |  Radford
1297  Eetu Heinonen             =  +0.57      139  |   +0.04 1641 |   +0.53 1061 |  +14.06  452 |  Davidson
1298  DUG.MCDANIEL              =  +0.57      125  |   +0.06 1614 |   +0.51 1081 |   +9.91  708 |  Pacific
1299  Caden Symons              =  +0.57      338  |   +1.01  768 |   -0.44 2092 |   -0.43 1607 |  Evansville
1300  Evan Stinson              =  +0.56      201  |   -0.83 2460 |   +1.40  425 |   +5.00 1127 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  BJ Ward                   =  +0.56      402  |   +0.33 1345 |   +0.23 1392 |   +2.33 1372 |  ETSU
1302  LJ Hackman                =  +0.56      271  |   +1.37  543 |   -0.81 2455 |   +2.45 1358 |  Western Ky.
1303  Kam Burton                =  +0.56      281  |   +1.50  480 |   -0.94 2568 |   -2.84 1820 |  La Salle
1304  Dylan Bordon              =  +0.56      483  |   -0.56 2220 |   +1.12  599 |   +2.48 1355 |  San Francisco
1305  Maximo Adams              =  +0.56      323  |   -1.18 2722 |   +1.73  248 |   +4.58 1164 |  North Carolina
1306  Christian Martin          =  +0.55      128  |   -0.31 1996 |   +0.86  766 |   +4.12 1216 |  Massachusetts
1307  Makhan Diouf              =  +0.55      161  |   -0.13 1826 |   +0.68  920 |   -2.23 1773 |  Lindenwood
1308  Damien Mayo Jr.           =  +0.55      383  |   +0.86  872 |   -0.31 1954 |   +3.78 1242 |  Southern Ill.
1309  Yonatan Levy              =  +0.55      271  |   +0.20 1478 |   +0.34 1249 |   +3.51 1265 |  Chattanooga
1310  Sir Issac Herron          =  +0.55      108  |   +0.11 1561 |   +0.43 1161 |   +2.71 1330 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Zander Carter             =  +0.54      314  |   +1.03  755 |   -0.49 2149 |   +5.48 1093 |  Liberty
1312  Brendan Coyle             =  +0.54      467  |   +0.20 1484 |   +0.34 1250 |   +4.16 1210 |  Siena
1313  Tylis Jordan              =  +0.54      422  |   +1.68  387 |   -1.14 2727 |   +5.20 1118 |  Georgia Tech
1314  Jabez Jenkins             =  +0.54      310  |   -0.72 2352 |   +1.26  496 |   +2.19 1377 |  Belmont
1315  Alton Hamilton IV         =  +0.54      302  |   +0.09 1591 |   +0.45 1142 |   -7.21 2221 |  Eastern Wash.
1316  Cam Manyawu               =  +0.54      115  |   -0.24 1932 |   +0.77  831 |  +15.39  374 |  Iowa
1317  Isaiah Abraham            =  +0.53      324  |   +0.12 1554 |   +0.41 1178 |   +3.40 1275 |  Kansas St.
1318  Taj Au-Duke               =  +0.53      380  |   -0.15 1844 |   +0.68  919 |   +7.77  883 |  St. Bonaventure
1319  Orlando Lovejoy           =  +0.53      299  |   +0.04 1637 |   +0.49 1100 |   -1.41 1694 |  Green Bay
1320  Josh Goodwin              =  +0.53      132  |   +0.23 1461 |   +0.30 1308 |   -0.56 1621 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Justin Houser             =  +0.52      226  |   -0.12 1812 |   +0.64  955 |   +0.60 1520 |  FGCU
1322  Jaden Alexander           =  +0.52      367  |   +0.71  995 |   -0.19 1835 |   +2.83 1322 |  CSU Bakersfield
1323  Jaylen Thompson           =  +0.52      247  |   -0.47 2158 |   +0.99  684 |   +3.56 1257 |  Pacific
1324  Jasraj Gill               =  +0.51      331  |   +0.53 1149 |   -0.01 1642 |   -3.64 1895 |  Lafayette
1325  Marcus Jackson            =  +0.51      181  |   -0.22 1921 |   +0.74  868 |   -6.39 2147 |  Mercyhurst
1326  Uriah Tenette             =  +0.51      394  |   -0.05 1738 |   +0.56 1029 |   +6.00 1034 |  New Mexico
1327  Kamden McGilveary         =  +0.51      181  |   +0.50 1176 |   +0.02 1613 |   -5.66 2086 |  Ball St.
1328  Samson Reilly             =  +0.51      300  |   +2.21  200 |   -1.70 3022 |   -4.06 1938 |  Sacred Heart
1329  Jed Miller                =  +0.51      246  |   +0.62 1076 |   -0.11 1745 |   +0.90 1490 |  Montana St.
1330  Izan Almansa              =  +0.51      238  |   -0.78 2414 |   +1.29  481 |   +3.88 1238 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Dusan Makitan             =  +0.51      365  |   +1.48  487 |   -0.98 2591 |   +5.84 1050 |  Ohio
1332  Jacob Bascom              =  +0.51      173  |   -0.96 2552 |   +1.47  381 |   -5.54 2071 |  Central Mich.
1333  Adante’ Holiman           =  +0.50      327  |   +1.98  280 |   -1.47 2920 |   +5.26 1111 |  Old Dominion
1334  Jake West                 =  +0.50      398  |   +0.89  856 |   -0.39 2045 |   -1.10 1670 |  Northwestern
1335  Jaxson Terry              =  +0.49      140  |   +0.59 1097 |   -0.10 1729 |   +5.72 1063 |  Boston U.
1336  Sage Mateo                =  +0.49      112  |   +0.26 1430 |   +0.24 1384 |   +2.52 1352 |  Cornell
1337  Grant Best                =  +0.49      422  |   +0.57 1114 |   -0.08 1715 |   +2.56 1344 |  Air Force
1338  Rahmir Barno              =  +0.49      171  |   +1.32  578 |   -0.83 2470 |   -1.99 1749 |  UC San Diego
1339  Tre Powell                =  +0.49      166  |   +1.33  570 |   -0.84 2483 |  -12.14 2647 |  Alabama St.
1340  Brandon Fussell           =  +0.49      179  |   +0.20 1485 |   +0.29 1317 |   -0.54 1616 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Luke Isaak                =  +0.49      109  |   -0.02 1695 |   +0.50 1086 |   +6.18 1016 |  UC Irvine
1342  Gabe Weis                 =  +0.49      150  |   +0.31 1372 |   +0.18 1441 |   +2.76 1328 |  Western Ky.
1343  Bryce Heard               =  +0.49      269  |   -0.13 1829 |   +0.62  981 |   +8.96  776 |  Wichita St.
1344  Nino Carter-Smith         =  +0.48      156  |   +0.20 1482 |   +0.28 1327 |   +1.57 1425 |  NIU
1345  Manie Joses               =  +0.48      163  |   -0.84 2466 |   +1.32  467 |   +4.95 1136 |  Hawaii
1346  Xavier Booker             =  +0.48      244  |   +0.40 1276 |   +0.08 1553 |  +12.90  513 |  UCLA
1347  Preston Turner            =  +0.48      139  |   -1.04 2617 |   +1.52  355 |   -1.49 1705 |  UTSA
1348  Deywilk Tavarez           =  +0.48      138  |   +1.07  737 |   -0.59 2241 |   -4.34 1960 |  Hofstra
1349  Jeff Nwankwo              =  +0.48      315  |   -0.24 1941 |   +0.72  889 |   -3.41 1869 |  Youngstown St.
1350  Shaun Wysocki             =  +0.48      456  |   +1.15  679 |   -0.67 2331 |   -3.39 1866 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Josiah Shackelford        =  +0.48      320  |   +1.57  447 |   -1.10 2691 |   +1.48 1436 |  Bowling Green
1352  Alonzo Clawson-Smith      =  +0.48      236  |   +0.72  987 |   -0.24 1885 |   -7.54 2253 |  Southeast Mo. St.
1353  Jorke Aav                 =  +0.47      230  |   +0.11 1562 |   +0.36 1228 |   +0.37 1543 |  Longwood
1354  Dallas Hobbs              =  +0.47      238  |   -0.11 1802 |   +0.58 1014 |   +1.00 1476 |  Rice
1355  Michael Madueme           =  +0.47      177  |   -1.27 2783 |   +1.74  242 |   +6.12 1022 |  Columbia
1356  Xander Pintelon           =  +0.47      206  |   -0.03 1710 |   +0.50 1090 |   +9.75  720 |  Wake Forest
1357  Daniel Ogunyemi           =  +0.47      292  |   +0.53 1147 |   -0.06 1692 |   -5.12 2033 |  Yale
1358  Isaiah Lewis              =  +0.47      178  |   +0.08 1599 |   +0.39 1193 |   -3.59 1890 |  A&M-Corpus Christi
1359  Axton Perry               =  +0.47      178  |   +0.69 1007 |   -0.23 1873 |   -5.22 2040 |  Southeast Mo. St.
1360  Jay Rodgers               =  +0.47      108  |   +0.13 1551 |   +0.34 1261 |   +7.22  937 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Noah Cleveland            =  +0.46      272  |   -1.04 2610 |   +1.50  368 |   +3.00 1305 |  Illinois St.
1362  James Brown               =  +0.46      366  |   -0.12 1817 |   +0.58 1012 |   +1.33 1444 |  Howard
1363  Jeremiah Jones            =  +0.46      336  |   +0.94  817 |   -0.48 2141 |   +3.88 1236 |  Lamar University
1364  Tyler Harris              =  +0.46      191  |   -0.20 1888 |   +0.66  938 |   +2.09 1388 |  UNLV
1365  Mike Broxton jr           =  +0.46      134  |   +1.26  605 |   -0.80 2439 |   -3.50 1881 |  UTSA
1366  Quintero Barnett          =  +0.46      342  |   -0.14 1835 |   +0.60 1003 |   -0.96 1653 |  Middle Tenn.
1367  Julen Iturbe              =  +0.46      341  |   +0.00 1681 |   +0.46 1136 |   -0.10 1582 |  American
1368  Kanaan Carlyle            =  +0.45      406  |   +0.69 1014 |   -0.24 1883 |   -1.55 1713 |  Fla. Atlantic
1369  James Morrow              =  +0.45      213  |   +0.00 1674 |   +0.44 1151 |  -11.09 2577 |  Jacksonville
1370  Sam Wright                =  +0.45      308  |   +0.73  978 |   -0.29 1921 |   -1.81 1730 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Jabri Fitzpatrick         =  +0.45      282  |   +0.11 1565 |   +0.34 1263 |   +2.12 1385 |  Eastern Mich.
1372  Will McClendon            =  +0.44      296  |   +1.21  628 |   -0.77 2425 |   +6.55  986 |  Pepperdine
1373  Gavin Gores               =  +0.44      262  |   -0.37 2065 |   +0.81  811 |   +8.63  806 |  Wyoming
1374  Vice Zanki                =  +0.44      109  |   +0.43 1243 |   +0.00 1626 |   -1.57 1717 |  La Salle
1375  Danny Carbuccia           =  +0.44      319  |   -1.14 2699 |   +1.57  321 |   +2.70 1331 |  Massachusetts
1376  Shane Blakeney            =  +0.43      149  |   +0.28 1397 |   +0.15 1475 |  +12.23  551 |  South Carolina
1377  Boogie Fland              =  +0.43      140  |   -0.29 1987 |   +0.73  884 |   +7.40  919 |  Florida
1378  Dontae Russo-Nance        =  +0.43      213  |   -0.67 2314 |   +1.11  602 |   +8.70  797 |  Pepperdine
1379  Jacob Meyer               =  +0.43      465  |   +0.12 1558 |   +0.31 1290 |   +0.99 1477 |  Georgia St.
1380  Antoine Hurns             =  +0.43      191  |   +0.34 1338 |   +0.09 1542 |   +1.50 1433 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Tyler King                =  +0.43      199  |   -1.58 2944 |   +2.00  155 |   +0.63 1514 |  SIUE
1382  Ryan Agarwal              =  +0.43      270  |   -0.17 1858 |   +0.60 1005 |   +4.31 1193 |  Loyola Chicago
1383  Jaheem Webber             =  +0.42      265  |   +0.45 1232 |   -0.02 1654 |   +4.66 1157 |  Southern Ill.
1384  Julius Thedford           =  +0.42      210  |   +0.34 1342 |   +0.09 1544 |   +3.92 1233 |  Memphis
1385  Charles Johnston          =  +0.42      331  |   +1.60  425 |   -1.18 2752 |   +6.05 1028 |  Furman
1386  Diego Garavaglia          =  +0.42      122  |   +1.10  715 |   -0.68 2333 |  +15.08  390 |  Rutgers
1387  Abdullah Ahmed            =  +0.42      197  |   -1.49 2902 |   +1.91  180 |   +0.98 1479 |  Massachusetts
1388  Paulius Narvilas          =  +0.42      275  |   +0.77  945 |   -0.35 1989 |   -0.43 1606 |  VMI
1389  Xavier Amos               =  +0.42      159  |   -0.27 1965 |   +0.69  913 |   +6.04 1031 |  Loyola Chicago
1390  Uzziah Buntyn             =  +0.42      232  |   +0.27 1410 |   +0.14 1486 |   +2.11 1386 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Dominykas Daubaris        =  +0.41      165  |   +1.40  530 |   -0.98 2596 |  +10.59  656 |  California
1392  Youssouf Singare          =  +0.41      239  |   -2.08 3127 |   +2.50   69 |  -12.77 2686 |  Wagner
1393  Leo Ricketts              =  +0.41      301  |   -0.34 2034 |   +0.75  860 |   -8.49 2340 |  Loyola Maryland
1394  Chris Johnson             =  +0.41      354  |   +1.08  725 |   -0.67 2327 |  +11.77  577 |  Oregon St.
1395  Nick Petronio             =  +0.41      354  |   +0.75  959 |   -0.34 1983 |   +2.13 1382 |  Delaware
1396  CJ Larry                  =  +0.41      107  |   -0.67 2311 |   +1.08  622 |   +0.71 1508 |  Northwestern St.
1397  Jamari Phillips           =  +0.41      336  |   -0.66 2299 |   +1.07  629 |   -3.22 1850 |  Washington St.
1398  Peyton Marshall           =  +0.41      147  |   +0.42 1258 |   -0.01 1644 |   +9.35  745 |  Charlotte
1399  Jordan Marsh              =  +0.41      215  |   +0.07 1601 |   +0.33 1268 |   +2.13 1383 |  Temple
1400  Dwayne Aristode           =  +0.41      210  |   +1.14  682 |   -0.74 2386 |   +5.68 1071 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Max Majerle               =  +0.40      163  |   +1.32  576 |   -0.92 2546 |   -9.88 2473 |  Northern Ariz.
1402  Jeremiah Cherry           =  +0.40      322  |   +0.68 1026 |   -0.28 1910 |   +8.08  844 |  San Diego St.
1403  Timotej Malovec           =  +0.40      284  |   +0.86  870 |   -0.47 2120 |   +1.20 1456 |  Kansas St.
1404  Camden Heide              =  +0.39      335  |   +1.25  615 |   -0.85 2495 |  +10.39  672 |  South Carolina
1405  Papa Amadou Kante         =  +0.39      233  |   +0.74  975 |   -0.34 1986 |   -4.33 1959 |  Little Rock
1406  Marvin Christie III       =  +0.39      121  |   +0.27 1411 |   +0.12 1509 |   -1.46 1701 |  Jacksonville St.
1407  Ayden Johnson             =  +0.39      380  |   +0.71  999 |   -0.31 1956 |   -2.45 1793 |  Merrimack
1408  Jeremy Foumena            =  +0.39      178  |   +0.91  844 |   -0.52 2168 |   +0.51 1530 |  UNLV
1409  Sebastian Mack            =  +0.39      302  |   +0.47 1209 |   -0.08 1718 |   -0.28 1598 |  UNLV
1410  Ognjen Stankovic          =  +0.39      308  |   +0.03 1654 |   +0.36 1229 |   -2.74 1809 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Dallas Gardner            =  +0.39      460  |   +0.40 1279 |   -0.02 1648 |   -1.96 1746 |  Ga. Southern
1412  Hank Alvey                =  +0.38      315  |   -0.04 1728 |   +0.43 1167 |   -2.78 1812 |  Lehigh
1413  Chase Martin              =  +0.38      260  |   +0.39 1289 |   -0.01 1640 |   -3.23 1852 |  Oral Roberts
1414  Chad Cook                 =  +0.38      153  |   -1.35 2816 |   +1.72  254 |   +4.18 1208 |  Richmond
1415  Jayden Pretty             =  +0.38      111  |   +0.00 1677 |   +0.38 1209 |   +0.76 1505 |  South Carolina St.
1416  Timoty van der Knaap      =  +0.38      235  |   -0.98 2566 |   +1.35  449 |   -1.92 1741 |  Bradley
1417  Ashton Reynolds           =  +0.38      193  |   -0.27 1958 |   +0.64  953 |   -7.87 2296 |  Central Conn. St.
1418  Jarne Elouna Eyenga       =  +0.37      157  |   +1.57  450 |   -1.19 2764 |   +0.90 1491 |  Rice
1419  Martin Giant              =  +0.37      149  |   +0.89  858 |   -0.52 2171 |   -5.05 2026 |  UNC Greensboro
1420  Luke Winkel               =  +0.37      317  |   +0.13 1552 |   +0.24 1378 |   -4.06 1939 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Marqui Worthy             =  +0.37      305  |   +1.44  505 |   -1.07 2677 |   +3.93 1231 |  San Diego
1422  Andrew Hilman             =  +0.37      374  |   +0.32 1361 |   +0.05 1581 |   +2.16 1379 |  San Francisco
1423  Ashley Sims, II           =  +0.36      351  |   -0.76 2391 |   +1.12  597 |   -9.81 2466 |  Southeastern La.
1424  Kobe McDowell-White       =  +0.36      380  |   +0.92  841 |   -0.56 2210 |   +2.97 1309 |  Chattanooga
1425  Kayvaun Mulready          =  +0.36      464  |   +1.40  526 |   -1.04 2652 |   +6.64  976 |  Georgetown
1426  Josiah Moore              =  +0.36      337  |   -0.25 1944 |   +0.60  995 |   +2.02 1394 |  Tulane
1427  Brock McClure             =  +0.36      134  |   +0.66 1042 |   -0.30 1941 |   +3.81 1241 |  Southern Ill.
1428  Filip Borovicanin         =  +0.36      387  |   -0.29 1980 |   +0.64  956 |   +6.92  952 |  Xavier
1429  Novak Manojlovic          =  +0.35      134  |   -0.58 2237 |   +0.93  726 |   -3.58 1888 |  Manhattan
1430  Je'Shawn Stevenson        =  +0.35      406  |   +0.42 1260 |   -0.07 1703 |   +1.84 1410 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Ne'quan Brown             =  +0.35      255  |   +1.41  522 |   -1.05 2664 |   -1.02 1660 |  Green Bay
1432  Damarien Yates            =  +0.35      150  |   -0.70 2332 |   +1.05  643 |   -5.28 2044 |  North Ala.
1433  Jovan Jester Jr.          =  +0.35      280  |   +0.44 1235 |   -0.09 1728 |   +2.80 1324 |  UC Irvine
1434  Angelo Brizzi             =  +0.35      146  |   +0.67 1035 |   -0.32 1965 |   +6.36 1002 |  North Carolina
1435  Matai Baptiste            =  +0.34      206  |   +1.21  634 |   -0.86 2503 |   +4.28 1196 |  Boston U.
1436  Tony Williams             =  +0.34      351  |   +0.04 1643 |   +0.30 1299 |   +1.38 1442 |  Fairfield
1437  Yaroslav Nikonov          =  +0.33      335  |   +0.69 1008 |   -0.36 2007 |   -2.33 1788 |  Portland St.
1438  Dominykas Pleta           =  +0.33      192  |   -0.28 1967 |   +0.61  990 |  +12.32  545 |  Iowa St.
1439  Brady MacAdams            =  +0.33      110  |   -0.39 2082 |   +0.72  894 |   -0.44 1608 |  Marist
1440  Rickey Ballard            =  +0.33      392  |   +0.31 1375 |   +0.02 1606 |   -2.20 1770 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Jaden Daughtry            =  +0.32      279  |   +0.79  931 |   -0.46 2115 |   +5.30 1110 |  Stony Brook
1442  Adam Harakow              =  +0.32      258  |   -0.16 1855 |   +0.48 1108 |   +3.43 1274 |  Western Mich.
1443  Romari Robinson           =  +0.32      130  |   +0.29 1392 |   +0.03 1597 |   -4.92 2011 |  Sacramento St.
1444  Elhadji Diallo            =  +0.32      156  |   -1.43 2871 |   +1.75  239 |   -0.64 1627 |  UMass Lowell
1445  Billy Smith               =  +0.32      307  |   +1.12  692 |   -0.81 2451 |   +0.84 1497 |  IU Indy
1446  David Mirkovic            =  +0.31      106  |   +0.52 1158 |   -0.20 1848 |  +13.42  486 |  Illinois
1447  Wyatt DeGraaf             =  +0.31      129  |   -0.03 1711 |   +0.34 1253 |   +3.10 1298 |  Brown
1448  Chuck Love III            =  +0.31      191  |   +0.06 1617 |   +0.26 1361 |   -5.19 2038 |  Austin Peay
1449  Caleb Steger              =  +0.31      117  |   +0.64 1058 |   -0.33 1972 |  +11.28  605 |  Texas St.
1450  Troy Henderson            =  +0.31      154  |   +0.36 1313 |   -0.05 1688 |  +10.61  653 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Rashund Washington Jr     =  +0.31      333  |   +0.32 1354 |   -0.01 1645 |   +6.50  990 |  UIC
1452  Caden Bell                =  +0.31      327  |   +1.08  728 |   -0.77 2422 |   -3.99 1930 |  UTRGV
1453  Jackson Williams          =  +0.30      140  |   -0.14 1834 |   +0.44 1152 |  +10.80  636 |  Duquesne
1454  Issac Williamson          =  +0.30      222  |   -1.29 2793 |   +1.59  308 |   -0.36 1600 |  UNLV
1455  Bradyn Hubbard            =  +0.30      264  |   +1.25  612 |   -0.95 2570 |   -5.41 2060 |  Little Rock
1456  Tahlan Pettway            =  +0.30      368  |   +1.11  709 |   -0.81 2450 |   +7.03  944 |  UNCW
1457  Ylan Esso Essis           =  +0.30      293  |   -0.01 1691 |   +0.31 1289 |   +4.38 1186 |  UC Davis
1458  Amir Taylor               =  +0.30      250  |   +0.18 1502 |   +0.11 1516 |   +3.67 1252 |  Kennesaw St.
1459  Caleb Smith               =  +0.30      131  |   -0.07 1761 |   +0.37 1222 |   +2.48 1356 |  CSUN
1460  MAJOR.FREEMAN             =  +0.29      136  |   -0.56 2228 |   +0.86  770 |  -13.25 2719 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Alonzo Dodd               =  +0.29      337  |   +1.11  703 |   -0.82 2468 |   -8.85 2379 |  East Texas A&M
1462  Isaac Davis               =  +0.29      237  |   +0.27 1419 |   +0.02 1608 |   -0.16 1587 |  Utah Valley
1463  Bradley Floyd             =  +0.28      259  |   -0.75 2380 |   +1.03  651 |   -3.25 1853 |  Austin Peay
1464  Terrance Ford Jr.         =  +0.28      134  |   -0.42 2115 |   +0.70  907 |   +0.32 1547 |  UNLV
1465  Connor Dubsky             =  +0.28      265  |   +1.43  512 |   -1.15 2733 |   -5.28 2046 |  UNC Asheville
1466  Stevie Elam               =  +0.28      290  |   +0.34 1340 |   -0.05 1690 |   +4.37 1188 |  Miami (OH)
1467  Aleksa Dimitrijevic       =  +0.28      113  |   +0.17 1516 |   +0.11 1517 |   +8.54  813 |  Tulsa
1468  Jayden Ndjigue            =  +0.28      132  |   -0.58 2239 |   +0.86  769 |   -0.96 1652 |  Massachusetts
1469  DeMarco Johnson           =  +0.28      106  |   +0.11 1568 |   +0.17 1452 |   +5.79 1054 |  Marshall
1470  Luke Skaljac              =  +0.28      308  |   +1.01  769 |   -0.73 2379 |   +4.61 1162 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Treyson Anderson          =  +0.28      238  |   -0.00 1683 |   +0.28 1344 |   +5.31 1109 |  Butler
1472  Pace Prosser              =  +0.27      582  |   +1.19  652 |   -0.91 2541 |   +3.61 1255 |  Siena
1473  Victor Valdes             =  +0.27      333  |   +0.02 1663 |   +0.25 1373 |   +2.00 1397 |  Georgia Tech
1474  Christian Doerr           =  +0.27      246  |   -0.59 2248 |   +0.86  774 |   +4.22 1201 |  Towson
1475  Malik Messina-Moore       =  +0.26      363  |   +0.84  890 |   -0.58 2229 |   +2.84 1321 |  Illinois St.
1476  Carlos Varela             =  +0.26      252  |   -1.29 2794 |   +1.55  335 |   -7.15 2214 |  UMBC
1477  Jelani Hamilton           =  +0.26      298  |   +1.17  661 |   -0.91 2542 |   -2.28 1782 |  Fla. Atlantic
1478  Jack Browder              =  +0.26      232  |   +1.03  757 |   -0.77 2419 |   -3.73 1906 |  Campbell
1479  Matt Dann                 =  +0.26      138  |   -0.20 1881 |   +0.45 1141 |   -3.10 1842 |  Sam Houston
1480  Lamar Washington          =  +0.25      141  |   -0.75 2378 |   +1.00  672 |   +3.93 1230 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Terry McMorris            =  +0.25      237  |   -0.68 2318 |   +0.93  722 |   +2.03 1392 |  San Diego
1482  Eren Banks                =  +0.25      179  |   +0.35 1327 |   -0.10 1731 |   +0.00 1574 |  App State
1483  CJ Happy                  =  +0.25      152  |   -0.42 2119 |   +0.67  927 |   -0.04 1577 |  Princeton
1484  Kaden Tate                =  +0.25      173  |   -1.47 2894 |   +1.72  257 |   -6.20 2126 |  North Dakota St.
1485  Dennis Parker, Jr.        =  +0.25      124  |   +0.79  925 |   -0.54 2191 |   +7.85  874 |  Kansas
1486  Makhi Leach               =  +0.25      333  |   +1.54  464 |   -1.29 2824 |   +1.20 1455 |  Bowling Green
1487  Jazz Gardner              =  +0.25      153  |   -0.99 2578 |   +1.23  512 |   +6.33 1007 |  Saint Mary's (CA)
1488  Fynn Schott               =  +0.25      185  |   +0.98  791 |   -0.73 2381 |   +1.13 1460 |  Utah
1489  Mason Jones               =  +0.24      284  |   -1.51 2911 |   +1.75  234 |   -5.96 2104 |  Ball St.
1490  Ben Shtolzberg            =  +0.24      188  |   +0.37 1310 |   -0.12 1766 |  +14.62  421 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Lazar Milosevic           =  +0.24      267  |   +1.80  342 |   -1.56 2963 |   -0.56 1619 |  Longwood
1492  Kyrone Alexander          =  +0.24      404  |   +0.04 1634 |   +0.20 1416 |   +3.72 1245 |  Boston U.
1493  Iliam Fevry               =  +0.24      242  |   +0.88  862 |   -0.64 2296 |   -1.46 1698 |  South Dakota
1494  Trey Harris III           =  +0.24      190  |   +0.25 1441 |   -0.01 1641 |   -1.90 1737 |  Tarleton St.
1495  Bryce Cofield             =  +0.23      315  |   -0.38 2074 |   +0.61  989 |   +2.18 1378 |  CSU Bakersfield
1496  Jaeden Roberts            =  +0.23      247  |   +0.40 1284 |   -0.16 1809 |   -6.28 2138 |  Western Caro.
1497  Nathan Kirk               =  +0.23      239  |   +0.59 1093 |   -0.36 2008 |   -0.52 1613 |  Iona
1498  DJ Sandi                  =  +0.23      150  |   -0.80 2423 |   +1.03  653 |   -1.36 1687 |  American
1499  Jhett Carter              =  +0.23      243  |   +0.74  970 |   -0.51 2163 |   -1.86 1733 |  Wofford
1500  Jason Fontenet II         =  +0.23      331  |   +0.24 1450 |   -0.01 1637 |   +9.05  767 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Alliou Fall               =  +0.23      209  |   -0.50 2177 |   +0.73  886 |   -0.58 1622 |  Iona
1502  BRAXTON.STACKER           =  +0.23      113  |   +0.06 1607 |   +0.16 1461 |   -9.15 2399 |  UNC Greensboro
1503  Luca Ace-Nasteski         =  +0.23      159  |   -0.63 2274 |   +0.86  771 |   -7.54 2254 |  Harvard
1504  Dace Pleasant             =  +0.22      248  |   -1.51 2912 |   +1.73  247 |   -7.86 2295 |  Omaha
1505  Jalen Vazquez             =  +0.22      274  |   +0.75  961 |   -0.53 2175 |   -1.92 1740 |  Lehigh
1506  Ricky Liburd              =  +0.22      241  |   +0.31 1366 |   -0.09 1726 |   +5.57 1084 |  Michigan
1507  Elias Obenyah             =  +0.22      169  |   -0.41 2101 |   +0.63  970 |   +5.44 1097 |  Stanford
1508  Erich Harding             =  +0.22      181  |   -1.63 2973 |   +1.85  204 |   +2.69 1334 |  Marshall
1509  Julian Bowie              =  +0.22      263  |   +0.92  837 |   -0.70 2357 |   +4.44 1181 |  Boise St.
1510  Antonio Dorn              =  +0.22      116  |   +0.40 1281 |   -0.18 1823 |   +8.84  790 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Tiernan Stynes            =  +0.22      277  |   +1.38  538 |   -1.17 2745 |   +2.66 1335 |  Cal St. Fullerton
1512  Tyrin Jones               =  +0.21      357  |   +0.93  827 |   -0.72 2369 |   -1.22 1679 |  UNLV
1513  Christian Alston          =  +0.21      185  |   +1.20  637 |   -0.99 2615 |   +0.75 1506 |  Tennessee St.
1514  Cameron Hiatt             =  +0.21      276  |   +0.37 1309 |   -0.16 1810 |   -1.29 1685 |  Dartmouth
1515  Lenny Anigbata            =  +0.20      321  |   +0.42 1259 |   -0.22 1862 |   +2.38 1368 |  Chattanooga
1516  Oskar Stumer              =  +0.20      364  |   +0.62 1070 |   -0.42 2072 |   -3.66 1898 |  Denver
1517  Julian Greer              =  +0.20      113  |   -0.05 1733 |   +0.25 1369 |  -19.32 3013 |  Southern U.
1518  Jasai Miles               =  +0.20      406  |   -0.50 2179 |   +0.70  905 |   +0.57 1526 |  LMU (CA)
1519  Emmanuel Stephen          =  +0.20      118  |   +0.76  951 |   -0.56 2212 |   +1.86 1409 |  CSUN
1520  Eric Parnell              =  +0.20      123  |   +0.68 1019 |   -0.48 2136 |   +3.37 1279 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Jameel Morris             =  +0.20      277  |   +0.12 1556 |   +0.07 1560 |  -12.01 2641 |  Bethune-Cookman
1522  Luka Skoric               =  +0.20      192  |   -0.44 2135 |   +0.63  963 |   +6.46  996 |  San Diego St.
1523  Josh Ward                 =  +0.19      344  |   +0.56 1129 |   -0.36 2013 |   +1.48 1437 |  Cal St. Fullerton
1524  Noah Lewis                =  +0.19      195  |   +0.15 1528 |   +0.04 1588 |   +6.69  970 |  Wright St.
1525  Curtis Williams Jr.       =  +0.19      299  |   -0.44 2131 |   +0.63  968 |  +10.16  686 |  High Point
1526  Javon Perry               =  +0.19      120  |   -0.23 1925 |   +0.42 1175 |   +9.35  744 |  Rhode Island
1527  Josiah Sanders            =  +0.19      369  |   +0.99  781 |   -0.80 2444 |   +5.80 1052 |  Colorado
1528  Jaden Tengan              =  +0.18      334  |   +1.64  403 |   -1.45 2911 |   -6.50 2158 |  Long Beach St.
1529  Josh Reed                 =  +0.18      360  |   +0.05 1621 |   +0.13 1498 |   +4.37 1189 |  Penn St.
1530  Dayton Forsythe           =  +0.18      177  |   +0.52 1157 |   -0.34 1980 |   +7.64  897 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Kaseem Watson             =  +0.18      330  |   -0.03 1709 |   +0.20 1411 |   +0.58 1525 |  East Carolina
1532  Chandler Jackson          =  +0.18      318  |   +1.04  751 |   -0.86 2499 |  -11.82 2627 |  Milwaukee
1533  Quentin Duncan            =  +0.17      196  |   -0.59 2246 |   +0.76  845 |   -6.91 2192 |  NJIT
1534  K.J. Windham              =  +0.17      292  |   +0.19 1488 |   -0.02 1652 |   +5.99 1037 |  James Madison
1535  Isaiah Mbeng              =  +0.17      228  |   -0.37 2066 |   +0.54 1055 |   -3.25 1854 |  Elon
1536  Cameron Elwer             =  +0.17      290  |   +0.84  887 |   -0.67 2326 |   +6.49  991 |  Furman
1537  Cal Liston                =  +0.17      118  |   +0.37 1311 |   -0.20 1842 |   -0.19 1590 |  VMI
1538  Connor Teasley            =  +0.17      108  |   -0.11 1801 |   +0.28 1342 |  -12.50 2671 |  Bethune-Cookman
1539  Jaiun Simon               =  +0.17      142  |   -0.11 1800 |   +0.27 1346 |   +7.10  943 |  Dayton
1540  Marvin McGhee IV          =  +0.17      196  |   +0.72  983 |   -0.56 2204 |   +8.09  842 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Mike Price                =  +0.17      317  |   +0.38 1298 |   -0.21 1857 |  -11.11 2578 |  Chicago St.
1542  Oliver Junker             =  +0.16      136  |   +0.07 1605 |   +0.10 1533 |   -4.10 1945 |  North Dakota St.
1543  Pharrel Payne             =  +0.16      387  |   +0.28 1404 |   -0.12 1757 |   +4.94 1137 |  Maryland
1544  Connor Dow                =  +0.16      248  |   +0.47 1205 |   -0.31 1943 |   -5.23 2043 |  Oral Roberts
1545  Isaiah Malone             =  +0.16      161  |   +0.63 1064 |   -0.47 2118 |   +3.09 1299 |  UCF
1546  Dominic Pangonis          =  +0.16      185  |   +0.38 1301 |   -0.22 1859 |   +6.48  992 |  Wright St.
1547  Federico Grani            =  +0.16      128  |   -0.14 1838 |   +0.30 1298 |   +8.49  817 |  New Mexico
1548  Elijah Garner             =  +0.16      201  |   +0.72  981 |   -0.57 2219 |   -9.35 2420 |  Idaho St.
1549  BB.WASHINGTON             =  +0.15      193  |   +0.01 1669 |   +0.14 1484 |   +2.92 1317 |  FGCU
1550  Jason Asemota             =  +0.15      110  |   -0.15 1842 |   +0.30 1307 |   +6.80  961 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Isaiah Wilks              =  +0.15      179  |   -0.21 1895 |   +0.36 1232 |   -8.52 2344 |  Louisiana
1552  Tayshawn Comer            =  +0.15      290  |   -0.98 2568 |   +1.13  587 |   +3.34 1282 |  Washington
1553  Erwann Bussing            =  +0.15      180  |   -0.45 2144 |   +0.60 1001 |   -4.24 1952 |  UAlbany
1554  MJ Thomas                 =  +0.14      186  |   +0.29 1390 |   -0.15 1786 |   -0.10 1581 |  UNLV
1555  David Torresani           =  +0.14      144  |   -1.59 2951 |   +1.72  253 |   +7.79  881 |  San Diego St.
1556  Owen Larson               =  +0.14      445  |   -0.17 1863 |   +0.31 1293 |   +0.50 1532 |  Drake
1557  Elijah Parker             =  +0.13      198  |   +0.11 1566 |   +0.03 1601 |   -5.68 2089 |  Central Conn. St.
1558  Ryan Blount               =  +0.13      279  |   -0.06 1741 |   +0.19 1428 |   +0.60 1518 |  Tulane
1559  Obinna Ekezie Jr.         =  +0.13      181  |   -0.16 1848 |   +0.29 1322 |   +4.77 1149 |  Louisville
1560  Louis OKeefe              =  +0.13      199  |   -0.44 2136 |   +0.57 1026 |   -1.11 1671 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Darius Washington III     =  +0.13      323  |   +0.31 1369 |   -0.18 1820 |   -3.31 1859 |  Coastal Carolina
1562  Justin Moore              =  +0.13      322  |   -0.11 1799 |   +0.24 1385 |   -6.76 2183 |  Hofstra
1563  Darius Bivins             =  +0.13      392  |   +0.50 1179 |   -0.37 2023 |   +6.05 1029 |  Saint Mary's (CA)
1564  Drew Fuquay               =  +0.12      193  |   -1.05 2625 |   +1.18  550 |   -3.14 1847 |  Coastal Carolina
1565  Bryson Wilson             =  +0.12      133  |   -0.41 2106 |   +0.53 1062 |   -4.80 1999 |  Saint Peter's
1566  Bradey Henige             =  +0.12      290  |   +0.96  807 |   -0.84 2480 |   +0.06 1561 |  Fresno St.
1567  Abijah Franklin           =  +0.12      295  |   +0.76  952 |   -0.64 2289 |   +5.92 1042 |  Furman
1568  Sean Jones                =  +0.12      409  |   +0.28 1395 |   -0.16 1807 |   -1.45 1697 |  Toledo
1569  Elijah Hulsewe            =  +0.12      111  |   +0.41 1273 |   -0.29 1924 |   +5.91 1044 |  UCF
1570  Phat Phat Brooks          =  +0.12      345  |   +0.80  919 |   -0.68 2342 |   -8.07 2316 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Dallas Thomas             =  +0.11      266  |   -1.01 2590 |   +1.12  594 |   +0.63 1512 |  Clemson
1572  Luke Jack                 =  +0.11      164  |   -0.49 2171 |   +0.60 1000 |   -6.20 2125 |  Lipscomb
1573  Tristan Thompson          =  +0.11      347  |   -0.63 2270 |   +0.74  870 |   -3.06 1835 |  Coastal Carolina
1574  Josh Ahayere              =  +0.11      337  |   +0.41 1269 |   -0.30 1939 |   -3.06 1834 |  Colgate
1575  Joshua Obiora             =  +0.10      359  |   +0.78  932 |   -0.68 2340 |   -4.62 1986 |  Delaware St.
1576  Isaiah Howard             =  +0.10      382  |   +0.02 1659 |   +0.08 1552 |   -4.10 1944 |  Grambling
1577  Evan Ashe                 =  +0.10      187  |   -0.15 1840 |   +0.25 1370 |   -3.18 1849 |  Binghamton
1578  Victory Onuetu            =  +0.10      125  |   -1.43 2873 |   +1.53  351 |   +4.92 1141 |  Wisconsin
1579  Elijah Saunders           =  +0.10      173  |   +0.81  913 |   -0.71 2361 |   +2.52 1351 |  Providence
1580  Diing Maiwen              =  +0.10      165  |   -0.56 2229 |   +0.66  940 |   -8.36 2331 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Jacoby Hill               =  +0.10      280  |   -0.40 2095 |   +0.50 1092 |   +4.58 1167 |  Kennesaw St.
1582  Terron Garrett            =  +0.09      315  |   +0.30 1383 |   -0.20 1851 |   +4.25 1199 |  Valparaiso
1583  Sammie Yeanay             =  +0.09      272  |   -0.28 1968 |   +0.37 1217 |   +9.77  718 |  California
1584  Ashton Simmons            =  +0.09      122  |   +0.76  953 |   -0.66 2321 |   +2.93 1315 |  SFA
1585  Josiah Cunningham         =  +0.09      268  |   +0.89  855 |   -0.80 2442 |   +6.29 1010 |  Columbia
1586  Evan Haywood              =  +0.09      365  |   +0.85  876 |   -0.76 2411 |   +4.97 1132 |  Pepperdine
1587  Ose Okojie                =  +0.09      179  |   -0.52 2194 |   +0.60  994 |   +1.73 1416 |  Howard
1588  Bryce Ruglass Dortch      =  +0.08      152  |   -0.11 1807 |   +0.20 1417 |   +8.32  826 |  Notre Dame
1589  Josh Irving               =  +0.08      192  |   -0.74 2370 |   +0.82  801 |  +14.60  423 |  Texas A&M
1590  Colton Watson             =  +0.08      118  |   -0.75 2384 |   +0.83  790 |   -4.41 1969 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Peyton White              =  +0.08      267  |   +0.24 1447 |   -0.16 1808 |   +7.63  898 |  Nevada
1592  Max Garcia-Plata          =  +0.08      158  |   -0.05 1731 |   +0.12 1501 |  -12.17 2650 |  UIW
1593  Brandon Ivery             =  +0.08      124  |   -0.43 2127 |   +0.51 1084 |   -1.63 1721 |  N.C. A&T
1594  Martin Minarovjech        =  +0.08      111  |   -0.17 1856 |   +0.24 1379 |   +1.27 1448 |  Lamar University
1595  Aliou Maiga               =  +0.08      122  |   +0.26 1426 |   -0.18 1821 |   +7.48  912 |  Arkansas St.
1596  Tylon Chatman             =  +0.07      242  |   -0.92 2530 |   +1.00  675 |   -5.08 2028 |  UNC Asheville
1597  Rashawn Tibby             =  +0.07      105  |   -0.05 1736 |   +0.12 1502 |   -4.93 2012 |  Central Conn. St.
1598  Dillon Tingler            =  +0.07      206  |   -0.69 2325 |   +0.76  842 |   -2.13 1762 |  Drexel
1599  Owen Mackay               =  +0.07      358  |   -0.02 1704 |   +0.09 1536 |   -6.59 2167 |  Utah Tech
1600  Heri Bukinga              =  +0.07      146  |   -1.00 2586 |   +1.07  625 |   -8.48 2338 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Austin Williford          =  +0.07      263  |   -1.05 2626 |   +1.12  592 |   +8.67  802 |  Saint Joseph's
1602  Colt Langdon              =  +0.07      149  |   +0.27 1409 |   -0.21 1853 |   +3.24 1287 |  Marshall
1603  Abou Magassa              =  +0.07      168  |   +0.87  866 |   -0.80 2446 |   -6.19 2124 |  UNC Asheville
1604  Aiden Derkack             =  +0.06      397  |   -0.48 2162 |   +0.54 1051 |   +4.48 1179 |  Dayton
1605  Mikehi Williams           =  +0.06      231  |   +0.53 1143 |   -0.47 2130 |   -0.06 1578 |  Cornell
1606  Adrame Diongue            =  +0.06      143  |   -1.04 2619 |   +1.10  608 |   -5.35 2056 |  New Mexico St.
1607  Nes Emeneke               =  +0.06      173  |   -0.23 1928 |   +0.29 1321 |   +1.98 1402 |  UC Irvine
1608  Desmond Kent Jr.          =  +0.06      204  |   +0.57 1115 |   -0.51 2166 |   -7.10 2209 |  A&M-Corpus Christi
1609  Will Shaver               =  +0.05      293  |   -0.13 1825 |   +0.18 1435 |   -3.16 1848 |  Samford
1610  Drae Vasser               =  +0.05      186  |   +0.43 1254 |   -0.37 2031 |   -2.80 1814 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Michelangelo Oberti       =  +0.05      286  |   +1.35  555 |   -1.29 2828 |   +2.98 1307 |  Boston U.
1612  Jacob McFarland           =  +0.05      126  |   +0.02 1662 |   +0.03 1598 |   +2.91 1318 |  Pacific
1613  Tan Yildizoglu            =  +0.05      326  |   -0.70 2337 |   +0.75  853 |   +3.44 1273 |  Siena
1614  Benicio Leons             =  +0.05      235  |   +0.21 1472 |   -0.16 1803 |   -7.15 2213 |  Stonehill
1615  Mitchell Taylor           =  +0.04      275  |   -0.50 2181 |   +0.55 1045 |   -7.42 2240 |  South Carolina St.
1616  Parker Friedrichsen       =  +0.04      171  |   +0.24 1448 |   -0.20 1844 |   +2.92 1316 |  Washington
1617  Jeremy Lorenz             =  +0.04      384  |   +0.58 1109 |   -0.54 2186 |   +2.34 1371 |  St. Thomas (MN)
1618  Mari Jordan               =  +0.04      335  |   -0.29 1984 |   +0.33 1274 |  -11.87 2632 |  Bethune-Cookman
1619  Izaiah Pasha              =  +0.03      241  |   -0.17 1861 |   +0.21 1405 |   +6.13 1020 |  Duquesne
1620  Dwayne Pierce             =  +0.03      351  |   +0.48 1188 |   -0.45 2103 |   -5.15 2035 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Taye Moore                =  +0.03      205  |   -0.70 2343 |   +0.73  874 |   -7.61 2266 |  Western Ill.
1622  Jordan Ellerbee           =  +0.03      230  |   -0.39 2089 |   +0.42 1171 |   +5.76 1055 |  Butler
1623  Tate McCubbin             =  +0.03      261  |   +1.59  439 |   -1.56 2964 |   -4.09 1941 |  UNI
1624  Madison Durr              =  +0.02      314  |   -0.52 2197 |   +0.54 1053 |   -9.80 2465 |  Monmouth
1625  Ruey Ruey                 =  +0.02      301  |   +0.42 1261 |   -0.40 2050 |   -1.94 1743 |  Niagara
1626  Aidan Rice                =  +0.02      284  |   +0.23 1456 |   -0.21 1855 |   -5.53 2069 |  UC Riverside
1627  Parker Seithel            =  +0.02      171  |   +0.13 1550 |   -0.11 1746 |   -7.02 2200 |  Lindenwood
1628  Jackson Cooper            =  +0.02      361  |   +0.27 1412 |   -0.25 1892 |   -5.41 2061 |  Indiana St.
1629  Tyler Behrend             =  +0.02      196  |   +0.16 1524 |   -0.14 1775 |   +8.50  815 |  Grand Canyon
1630  Trap Johnson              =  +0.02      293  |   -0.59 2251 |   +0.61  986 |   -1.55 1712 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Quentin Heady             =  +0.02      132  |   +1.36  552 |   -1.34 2848 |   -9.86 2471 |  Bethune-Cookman
1632  Carter Bjerke             =  +0.01      388  |   +0.33 1351 |   -0.31 1957 |   +2.82 1323 |  St. Thomas (MN)
1633  Bryson Bahl               =  +0.01      123  |   +0.13 1549 |   -0.12 1761 |   +0.42 1539 |  Drake
1634  Kareem Thomas             =  +0.01      129  |   -1.49 2904 |   +1.50  367 |   +9.93  707 |  Seton Hall
1635  LaDricus Pittman          =  +0.01      339  |   +0.39 1292 |   -0.38 2037 |   -2.36 1789 |  Drexel
1636  Ryan Hunt                 =  +0.01      139  |   +0.49 1183 |   -0.48 2143 |  +10.19  680 |  TCU
1637  McCaden Adams             =  +0.01      353  |   +0.99  776 |   -0.99 2607 |   -5.91 2103 |  Long Beach St.
1638  Anthony Smith lll         =  +0.01      334  |   +2.52  138 |   -2.51 3197 |   -7.22 2223 |  Winthrop
1639  Dallas Washington         =  +0.00      208  |   -0.28 1970 |   +0.28 1330 |   -6.27 2136 |  UC Riverside
1640  Jaylen Alexander          =  +0.00      286  |   -1.04 2611 |   +1.04  648 |   +0.37 1544 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Ethan Simmon              =  +0.00      229  |   -0.99 2581 |   +1.00  678 |   +4.90 1144 |  Stony Brook
1642  IJ Ezuma                  =  +0.00      113  |   -1.14 2702 |   +1.14  573 |  -10.99 2574 |  Bethune-Cookman
1643  Tristan Hankins           =  -0.00      366  |   +0.56 1127 |   -0.56 2208 |   -3.86 1917 |  UT Arlington
1644  Paul Jones III            =  -0.00      272  |   -0.39 2080 |   +0.38 1204 |   +4.93 1139 |  James Madison
1645  Ethan Croley              =  -0.00      292  |   +0.90  850 |   -0.90 2538 |   -3.70 1903 |  Jacksonville St.
1646  Lazerek Houston           =  -0.00      422  |   +0.83  896 |   -0.83 2476 |   -5.00 2023 |  Washington St.
1647  Trent Middleton Jr.       =  -0.00      216  |   +0.00 1676 |   -0.00 1633 |   -5.39 2059 |  Louisiana
1648  RJ Greer                  =  -0.00      153  |   +0.78  936 |   -0.78 2433 |   -3.50 1882 |  UNC Greensboro
1649  Alon Michaeli             =  -0.01      146  |   -0.55 2216 |   +0.54 1050 |   +5.70 1066 |  Saint Louis
1650  Eternity Eguagie          =  -0.01      257  |   +0.98  792 |   -0.99 2601 |   +2.41 1364 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Kayden Allen              =  -0.01      167  |   +0.34 1341 |   -0.35 1988 |   +1.57 1426 |  Georgia Tech
1652  JoJo Wallace              =  -0.01      219  |   +0.25 1439 |   -0.26 1898 |   -2.66 1804 |  Sacred Heart
1653  Fabian Flores             =  -0.02      208  |   -1.03 2605 |   +1.01  662 |   +8.24  832 |  DePaul
1654  Cole McCormick            =  -0.02      267  |   +1.42  519 |   -1.43 2899 |   -3.74 1908 |  Central Ark.
1655  RJ Smith                  =  -0.02      235  |   -1.15 2705 |   +1.13  586 |   +8.03  853 |  UC Santa Barbara
1656  Aleix Sempere             =  -0.02      244  |   +0.26 1427 |   -0.28 1911 |   -8.87 2381 |  West Ga.
1657  Alexander Leeth           =  -0.02      180  |   -0.61 2260 |   +0.59 1009 |   +0.97 1481 |  Rice
1658  Justin Johnson            =  -0.02      293  |   -0.81 2439 |   +0.79  824 |  -10.51 2528 |  LIU
1659  Kylan Howze               =  -0.02      246  |   -0.44 2138 |   +0.42 1172 |   +4.48 1178 |  Old Dominion
1660  Zack Davidson             =  -0.02      235  |   +0.01 1666 |   -0.04 1674 |   +4.13 1213 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  BJ Omot                   =  -0.02      180  |   -0.33 2025 |   +0.31 1294 |   -3.80 1910 |  CSUN
1662  Evan Mahaffey             =  -0.03      271  |   -0.50 2178 |   +0.47 1121 |   +6.51  989 |  Akron
1663  Linus Holmstrom           =  -0.03      281  |   +0.08 1600 |   -0.10 1739 |   -4.95 2015 |  Youngstown St.
1664  Zsombor Maronka           =  -0.03      120  |   +0.98  789 |   -1.01 2629 |  +10.99  625 |  St. John's (NY)
1665  Jason Singleton           =  -0.03      261  |   -0.12 1811 |   +0.09 1543 |   -7.71 2277 |  Harvard
1666  Cooper Noard              =  -0.03      395  |   +0.82  901 |   -0.85 2494 |   -3.04 1833 |  Samford
1667  Danny Delgardo III        =  -0.03      322  |   +0.04 1640 |   -0.07 1702 |   -1.63 1720 |  N.C. A&T
1668  Jase Butler               =  -0.03      445  |   +1.61  416 |   -1.64 3005 |   +0.98 1480 |  Colorado St.
1669  Ryan Zan                  =  -0.03      391  |   -0.15 1846 |   +0.12 1505 |   -2.15 1763 |  New Hampshire
1670  Liam McChesney            =  -0.03      243  |   +0.66 1045 |   -0.69 2350 |   -3.46 1877 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Courtland Muldrew         =  -0.04      114  |   -0.30 1992 |   +0.27 1353 |  +10.09  693 |  Georgia Tech
1672  AJ Rodriguez              =  -0.04      191  |   -0.76 2389 |   +0.72  893 |  -14.22 2788 |  Wagner
1673  David Thomas              =  -0.04      414  |   +0.78  937 |   -0.82 2463 |   +0.18 1554 |  Georgia St.
1674  Ayuba Bryant Jr.          =  -0.04      331  |   -0.70 2331 |   +0.65  947 |   -4.55 1981 |  North Florida
1675  Isaac Dye                 =  -0.04      298  |   +1.19  650 |   -1.23 2787 |   -2.26 1777 |  Abilene Christian
1676  Bryson Cokley             =  -0.05      298  |   +0.99  778 |   -1.04 2650 |   -4.29 1956 |  Elon
1677  Jaren Curtis              =  -0.05      142  |   +0.64 1059 |   -0.69 2348 |  -10.55 2533 |  Wagner
1678  Oliver Kullamäe           =  -0.05      186  |   +0.19 1496 |   -0.24 1878 |   +4.69 1154 |  San Jose St.
1679  Justin McBride            =  -0.05      114  |   +0.43 1246 |   -0.48 2137 |   +5.55 1085 |  Kentucky
1680  Gavin Ripp                =  -0.05      353  |   -0.44 2133 |   +0.39 1200 |   +3.48 1269 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  TK Lawson                 =  -0.05      114  |   -0.19 1875 |   +0.14 1491 |  -22.44 3098 |  Jackson St.
1682  Matt Mayock               =  -0.06      343  |   +0.75  964 |   -0.80 2445 |   -1.40 1691 |  American
1683  Esyah Pippa-White         =  -0.06      111  |   +0.97  794 |   -1.03 2643 |   +2.95 1310 |  Houston Christian
1684  Jackson Crawford          =  -0.06      378  |   +0.70 1000 |   -0.76 2413 |   -2.95 1825 |  Charleston So.
1685  Cole Crissman             =  -0.06      106  |   -0.63 2276 |   +0.57 1023 |   -3.02 1830 |  Ga. Southern
1686  Emondrek Erkins-Ford      =  -0.06      215  |   -0.15 1847 |   +0.09 1538 |   +1.22 1453 |  Western Ky.
1687  Ty'Reek Coleman           =  -0.06      199  |   -0.12 1815 |   +0.06 1571 |  +11.44  601 |  Iowa
1688  Jacob Beccles             =  -0.06      265  |   -1.07 2643 |   +1.01  664 |   +1.52 1432 |  Cornell
1689  Robert Jennings           =  -0.06      153  |   -0.75 2383 |   +0.69  914 |   +5.22 1115 |  Maryland
1690  Mason Lee                 =  -0.06      304  |   +0.30 1376 |   -0.37 2027 |   -1.46 1699 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Felipe Minzer             =  -0.07      283  |   -1.27 2782 |   +1.20  534 |   -7.22 2222 |  Austin Peay
1692  Trevor Polite             =  -0.07      147  |   +1.77  348 |   -1.84 3073 |   -2.20 1768 |  NIU
1693  Eian Elmer                =  -0.07      235  |   -0.31 1999 |   +0.24 1377 |   +4.76 1150 |  Wisconsin
1694  Jean Lafleur              =  -0.07      110  |   -0.42 2114 |   +0.35 1244 |  -17.80 2964 |  ULM
1695  Jacob Zhu                 =  -0.07      215  |   +0.48 1194 |   -0.55 2202 |   -6.15 2119 |  Western Caro.
1696  Malik Ferguson            =  -0.07      221  |   -0.52 2193 |   +0.45 1148 |  -18.12 2975 |  Southern U.
1697  Ethan Taylor              =  -0.07      158  |   +0.62 1075 |   -0.69 2347 |  +10.66  649 |  Michigan St.
1698  Declan Wucherpfennig      =  -0.07      357  |   -1.62 2967 |   +1.55  340 |   +2.44 1360 |  Fairfield
1699  Liam Koelsch              =  -0.07      157  |   +0.64 1057 |   -0.72 2366 |   -3.91 1924 |  Northeastern
1700  Kyle Waltz                =  -0.08      224  |   +0.04 1642 |   -0.11 1753 |   +3.68 1250 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Lucas Toukam              =  -0.08      310  |   +0.28 1403 |   -0.36 1999 |  -10.96 2569 |  Northern Ariz.
1702  Isaiah Williams           =  -0.08      162  |   +0.03 1655 |   -0.10 1741 |   +4.06 1221 |  Wright St.
1703  Keyshawn Mitchell         =  -0.08      364  |   -0.32 2009 |   +0.24 1381 |   -2.32 1785 |  Iona
1704  DANIEL.JAMES              =  -0.08      180  |   -0.64 2279 |   +0.56 1032 |   -4.67 1988 |  Central Conn. St.
1705  Brycen Blaine             =  -0.09      390  |   -0.83 2458 |   +0.75  859 |   -0.41 1603 |  East Carolina
1706  Baboucarr Njie            =  -0.09      167  |   +0.08 1596 |   -0.17 1812 |   +1.11 1465 |  Temple
1707  Kam Sanders               =  -0.09      459  |   +1.32  572 |   -1.41 2888 |   +1.31 1446 |  Air Force
1708  Isak Homelius             =  -0.09      217  |   +0.53 1148 |   -0.61 2269 |   -7.70 2276 |  Eastern Wash.
1709  Alex Atkinson             =  -0.09      165  |   -1.62 2969 |   +1.53  348 |   +2.16 1381 |  Towson
1710  Gasper Skorjanc           =  -0.09      247  |   -1.81 3038 |   +1.72  255 |   -8.87 2382 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Ogbe Uagboe               =  -0.09      192  |   -0.58 2240 |   +0.49 1106 |   -9.52 2440 |  Cleveland St.
1712  Blake Forrest             =  -0.09      293  |   -0.50 2180 |   +0.41 1180 |   -3.63 1893 |  Colgate
1713  Peyton Smith              =  -0.09      284  |   -0.32 2008 |   +0.23 1394 |   +0.01 1571 |  Fairfield
1714  Jayden Williams           =  -0.09      135  |   +0.24 1451 |   -0.33 1973 |  -19.80 3035 |  Jackson St.
1715  Sheridan Sharp            =  -0.10      272  |   -0.63 2275 |   +0.54 1059 |  -10.13 2495 |  Nicholls
1716  KK Robinson               =  -0.10      132  |   -0.22 1919 |   +0.13 1500 |   -7.28 2228 |  New Mexico St.
1717  Chad Moodie               =  -0.10      283  |   -0.26 1952 |   +0.16 1460 |   -0.84 1641 |  App State
1718  Jackson Holcombe          =  -0.10      388  |   -0.27 1962 |   +0.17 1449 |   +1.48 1435 |  Utah
1719  Takai Simpkins            =  -0.10      383  |   +1.69  380 |   -1.79 3058 |   -7.44 2243 |  Lipscomb
1720  Trevor Roe                =  -0.10      409  |   -0.12 1820 |   +0.02 1605 |   -8.61 2354 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Bowyn Beatty              =  -0.10      135  |   +0.68 1024 |   -0.78 2431 |   -6.68 2175 |  La Salle
1722  Sawyer Dotson             =  -0.10      192  |   -0.03 1717 |   -0.07 1708 |   -7.74 2282 |  Lipscomb
1723  Jacob Hogarth             =  -0.10      180  |   -0.03 1715 |   -0.07 1710 |   +4.10 1218 |  James Madison
1724  Wei Lin                   =  -0.11      198  |   -0.27 1961 |   +0.17 1459 |   +5.06 1123 |  Oregon
1725  A'lahn Sumler             =  -0.11      374  |   +0.28 1398 |   -0.39 2046 |  +10.06  694 |  Pittsburgh
1726  Tyler McKinley            =  -0.11      158  |   -0.28 1974 |   +0.17 1455 |   +5.67 1073 |  Charlotte
1727  Beckett Currie            =  -0.11      368  |   +0.35 1330 |   -0.46 2106 |   -4.89 2009 |  Lafayette
1728  Seth Joba                 =  -0.11      238  |   +1.51  477 |   -1.62 2995 |   -3.44 1871 |  Idaho
1729  Caleb Jones               =  -0.11      448  |   +1.63  408 |   -1.74 3038 |   -4.47 1974 |  Queens (NC)
1730  Angelo Ciaravino          =  -0.11      386  |   +0.36 1320 |   -0.47 2126 |   -0.82 1640 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Keshawn Fisher            =  -0.12      389  |   +1.87  319 |   -1.99 3113 |   -8.74 2370 |  Winthrop
1732  Amari McCottry            =  -0.12      337  |   -0.80 2431 |   +0.69  916 |   +7.00  947 |  Saint Louis
1733  Justin Bolis              =  -0.12      291  |   +0.29 1389 |   -0.41 2068 |   -8.61 2353 |  Omaha
1734  Bryce Quinet              =  -0.12      435  |   +0.35 1325 |   -0.47 2121 |   -1.62 1719 |  Evansville
1735  Krystian Lewis            =  -0.12      458  |   +0.18 1505 |   -0.30 1940 |   +1.25 1451 |  Tulane
1736  Jovani Ruff               =  -0.13      164  |   -1.52 2915 |   +1.39  430 |   +5.84 1049 |  California
1737  Quinton Perkins II        =  -0.13      394  |   -0.01 1686 |   -0.12 1763 |   -7.92 2302 |  Mercer
1738  CJ Geathers               =  -0.13      187  |   +1.82  339 |   -1.94 3105 |   +6.02 1033 |  Arkansas St.
1739  Howie Keene               =  -0.13      214  |   -0.28 1973 |   +0.15 1477 |   -2.08 1755 |  Montana St.
1740  Kamari Jones              =  -0.13      163  |   -0.34 2032 |   +0.21 1406 |  -14.05 2771 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Sayon Keita               =  -0.13      271  |   -0.10 1796 |   -0.03 1663 |   +1.69 1419 |  North Carolina
1742  Myles Walker              =  -0.13      138  |   -0.51 2184 |   +0.37 1211 |   +3.45 1272 |  Nevada
1743  Nikola Janicic            =  -0.13      197  |   -1.06 2628 |   +0.92  729 |   +0.02 1568 |  UT Martin
1744  Kenyon DeMuynck           =  -0.13      264  |   +0.28 1407 |   -0.41 2069 |  -10.28 2507 |  Idaho St.
1745  Josiah Parker             =  -0.13      280  |   +0.84  885 |   -0.97 2590 |   +4.41 1183 |  Georgetown
1746  Victor Yimga Moukouri     =  -0.14      154  |   +0.38 1296 |   -0.52 2173 |   -3.08 1839 |  Abilene Christian
1747  Sash Gavalyugov           =  -0.14      229  |   +0.51 1163 |   -0.65 2305 |   +4.27 1197 |  Santa Clara
1748  Sam Walters               =  -0.14      222  |   +0.47 1199 |   -0.61 2268 |   -4.97 2017 |  Troy
1749  Lincoln Goodwin           =  -0.14      377  |   +1.64  402 |   -1.78 3050 |   +3.40 1276 |  Kansas City
1750  Chris Uwayo Jr            =  -0.14      190  |   -0.97 2563 |   +0.83  797 |   -2.53 1799 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Jack Payne                =  -0.14      345  |   -0.00 1684 |   -0.14 1780 |   -6.17 2121 |  Long Beach St.
1752  Colby Duggan              =  -0.14      268  |   -0.69 2328 |   +0.55 1046 |   +8.96  777 |  Boston College
1753  Armandas Bancevicius      =  -0.15      158  |   +0.27 1414 |   -0.42 2073 |   -2.08 1756 |  UT Martin
1754  Jaidyn Coon               =  -0.15      130  |   -0.26 1947 |   +0.11 1518 |  +12.51  532 |  Iowa
1755  Kelvin Amoako             =  -0.15      246  |   -0.11 1803 |   -0.04 1672 |   -5.72 2092 |  Youngstown St.
1756  Samuel Nosakhare          =  -0.15      297  |   +0.14 1538 |   -0.29 1926 |  -13.06 2709 |  Gardner-Webb
1757  Samuel Mbingazo           =  -0.15      132  |   -0.06 1750 |   -0.09 1725 |  -12.75 2684 |  Jacksonville
1758  Jordan Stiemke            =  -0.15      379  |   +0.49 1185 |   -0.64 2295 |   -4.10 1946 |  Jacksonville St.
1759  Jeremiah Jenkins          =  -0.15      409  |   -0.34 2033 |   +0.18 1440 |   +0.08 1560 |  Brown
1760  Joshua Osayanrhion        =  -0.16      177  |   -0.24 1935 |   +0.08 1549 |   -4.40 1966 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Isaiah Watts              =  -0.16      290  |   +0.06 1616 |   -0.21 1858 |   -7.28 2229 |  UTSA
1762  Caleb McAbee              =  -0.16      130  |   -0.38 2079 |   +0.22 1396 |   -6.61 2168 |  Campbell
1763  Spencer Ahrens            =  -0.16      444  |   +1.35  554 |   -1.51 2932 |   +5.70 1065 |  Boise St.
1764  Marcus Whitlock           =  -0.16      245  |   +0.79  928 |   -0.95 2575 |   -2.32 1787 |  Middle Tenn.
1765  Youssouf Traore           =  -0.16      205  |   +1.03  752 |   -1.20 2769 |   +4.93 1138 |  UTEP
1766  Ryan Kalambay             =  -0.16      160  |   -1.39 2852 |   +1.23  516 |   +4.97 1129 |  St. Bonaventure
1767  Chase Cormier             =  -0.17      251  |   -0.41 2108 |   +0.25 1374 |   -9.10 2395 |  The Citadel
1768  Jotham Nweke              =  -0.17      146  |   +0.06 1606 |   -0.23 1874 |   +3.50 1266 |  Old Dominion
1769  Ethan Lin                 =  -0.17      223  |   +1.13  691 |   -1.30 2830 |   -0.56 1620 |  Penn
1770  Dellquan Warren           =  -0.17      300  |   +0.14 1539 |   -0.31 1949 |   +4.58 1165 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Amir Lindsey              =  -0.17      314  |   -0.10 1794 |   -0.07 1707 |   +6.11 1023 |  Fordham
1772  Donavin Young             =  -0.18      110  |   -0.17 1859 |   -0.00 1631 |   +3.34 1280 |  Stanford
1773  Charlie Dimmock           =  -0.18      118  |   -0.10 1783 |   -0.08 1720 |   -6.00 2106 |  Denver
1774  MJ Russell                =  -0.18      280  |   +0.04 1638 |   -0.22 1865 |   +0.05 1565 |  SFA
1775  Zion Sensley              =  -0.18      438  |   +0.16 1523 |   -0.34 1981 |   -0.26 1595 |  LMU (CA)
1776  Quinn Costello            =  -0.18      283  |   +1.00  771 |   -1.18 2756 |   +4.69 1155 |  Michigan
1777  Eoin Dillon               =  -0.18      260  |   -1.30 2798 |   +1.11  601 |   -1.68 1725 |  Belmont
1778  Ethan Potter              =  -0.19      360  |   +0.10 1585 |   -0.28 1917 |   -7.63 2268 |  Utah Tech
1779  Dimitrije Pavlovic        =  -0.19      115  |   -0.32 2015 |   +0.14 1493 |   -5.22 2042 |  Bradley
1780  Ousmane Ndour             =  -0.19      216  |   -0.32 2017 |   +0.13 1494 |   +0.03 1567 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Pape N'Diaye              =  -0.19      134  |   -0.99 2575 |   +0.79  817 |   -2.40 1791 |  Kansas St.
1782  Cam Thrower               =  -0.19      180  |   -0.22 1911 |   +0.02 1604 |   -4.97 2018 |  Elon
1783  Jake Davis                =  -0.19      169  |   -1.06 2634 |   +0.87  763 |   -7.77 2286 |  Cal Poly
1784  Mikah Ballew              =  -0.19      301  |   +0.22 1466 |   -0.41 2071 |   -1.56 1715 |  CSUN
1785  Gus Etchison              =  -0.19      294  |   +0.52 1161 |   -0.71 2362 |   -1.14 1675 |  IU Indy
1786  Bailey Nunn               =  -0.20      238  |   -0.31 2000 |   +0.12 1511 |   +1.25 1450 |  Cal St. Fullerton
1787  Josh Townley-Thomas       =  -0.20      221  |   +0.21 1473 |   -0.41 2070 |   -3.10 1844 |  South Dakota
1788  Douglas Langford          =  -0.20      230  |   -0.10 1793 |   -0.10 1734 |   +4.29 1195 |  Columbia
1789  Junjie Wang               =  -0.20      306  |   -0.93 2532 |   +0.73  883 |   +0.05 1563 |  Massachusetts
1790  Peter Kramer              =  -0.20      138  |   +0.33 1343 |   -0.54 2184 |   -3.66 1899 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Mohamed Sankhe            =  -0.20      181  |   -0.95 2545 |   +0.75  857 |   -6.18 2122 |  Washington St.
1792  Jefferson McLamb          =  -0.20      236  |   -0.44 2142 |   +0.24 1380 |   -4.42 1971 |  Charleston So.
1793  Tai Turnage               =  -0.21      278  |   +0.37 1307 |   -0.58 2232 |   -7.56 2259 |  Quinnipiac
1794  Greg Jones                =  -0.21      240  |   +0.61 1084 |   -0.82 2457 |   -2.74 1808 |  American
1795  Luke Gray                 =  -0.21      304  |   -0.03 1712 |   -0.18 1818 |   -6.05 2109 |  Oral Roberts
1796  Landon Williams           =  -0.21      266  |   +0.05 1626 |   -0.26 1894 |   -2.05 1753 |  Dartmouth
1797  Ali Assran                =  -0.22      179  |   -0.52 2192 |   +0.30 1311 |   -8.10 2318 |  Cal Poly
1798  Kaden Cooper              =  -0.22      212  |   -0.32 2016 |   +0.11 1525 |   +0.74 1507 |  East Carolina
1799  Sasha Savkov              =  -0.22      354  |   -0.36 2059 |   +0.14 1483 |   +0.60 1521 |  UT Martin
1800  Cam'Ron Fletcher          =  -0.22      272  |   -0.34 2030 |   +0.12 1510 |  +11.00  623 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Markus Maxwell-Grimes     =  -0.22      117  |   +0.43 1249 |   -0.65 2307 |  -10.65 2544 |  Mercyhurst
1802  Myles Mayfield            =  -0.22      387  |   -0.23 1924 |   +0.01 1621 |   -7.54 2255 |  UNC Asheville
1803  Myles Blackley            =  -0.22      282  |   -0.32 2011 |   +0.10 1532 |   -3.57 1887 |  New Hampshire
1804  Semetri (TT) Carr         =  -0.22      263  |   +0.32 1359 |   -0.54 2185 |   +7.65  896 |  California
1805  Tolu Samuels              =  -0.22      116  |   +0.21 1477 |   -0.43 2078 |   +2.03 1393 |  NIU
1806  Karter Knox               =  -0.22      346  |   -0.18 1867 |   -0.05 1682 |   +1.96 1404 |  Louisville
1807  Manasseh Stackhouse       =  -0.23      247  |   -0.16 1850 |   -0.07 1700 |   +0.31 1548 |  IU Indy
1808  Lucas Lueth               =  -0.23      378  |   +0.26 1424 |   -0.49 2145 |   -0.17 1589 |  Penn
1809  Daniel Rouzan             =  -0.23      138  |   +0.68 1023 |   -0.91 2539 |  -14.11 2775 |  Bethune-Cookman
1810  Mathieu Grujicic          =  -0.23      364  |   +0.08 1597 |   -0.31 1951 |   -6.75 2181 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Alessio Calamita          =  -0.23      213  |   +0.05 1623 |   -0.28 1916 |   -6.04 2108 |  Indiana St.
1812  Kedrick Curtis            =  -0.23      385  |   +1.02  761 |   -1.25 2798 |   -5.84 2099 |  Sacred Heart
1813  Ronnie Harrison           =  -0.23      345  |   -0.10 1786 |   -0.13 1771 |   -4.58 1982 |  Washington St.
1814  TJ Power                  =  -0.23      464  |   -0.21 1906 |   -0.02 1660 |   -0.24 1594 |  Penn
1815  Sami Pissis               =  -0.23      259  |   +0.56 1126 |   -0.79 2435 |   -6.40 2148 |  Alabama A&M
1816  Makuei Riek               =  -0.24      343  |   -0.84 2463 |   +0.60 1004 |   -0.90 1646 |  Evansville
1817  Damarion Vann-Kelly       =  -0.24      106  |   +0.78  938 |   -1.01 2633 |   +3.24 1288 |  Pacific
1818  Nehemiah Lawrence         =  -0.24      107  |   -0.87 2489 |   +0.63  974 |  -12.75 2683 |  Hampton
1819  Trevor Manhertz           =  -0.24      162  |   +0.53 1146 |   -0.77 2423 |  +12.93  510 |  Indiana
1820  Josiah Johnson            =  -0.25      226  |   -1.03 2606 |   +0.78  826 |   +1.06 1469 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Mikhail Dulkay            =  -0.25      215  |   -1.39 2849 |   +1.14  576 |   -7.12 2211 |  Louisiana
1822  Colin Hardrick            =  -0.25      232  |   +0.79  929 |   -1.04 2649 |   -1.03 1663 |  NIU
1823  Trey Beamer               =  -0.25      364  |   -0.26 1953 |   +0.01 1618 |   +0.66 1511 |  FIU
1824  RChaun King               =  -0.25      206  |   +0.76  946 |   -1.02 2637 |  -19.57 3023 |  Southern U.
1825  Amael L'Etang             =  -0.25      337  |   -0.73 2359 |   +0.48 1113 |   +3.64 1253 |  Dayton
1826  Mynor Strong              =  -0.26      417  |   -0.33 2027 |   +0.07 1561 |   -1.87 1734 |  Toledo
1827  Jaylen Curry              =  -0.26      300  |   -0.29 1988 |   +0.03 1595 |   +7.34  925 |  Virginia Tech
1828  Seven Spurlock            =  -0.26      155  |   +0.35 1321 |   -0.62 2271 |   +0.61 1517 |  Oregon
1829  Ahmad Henderson II        =  -0.26      240  |   -1.69 2994 |   +1.42  408 |   +5.36 1102 |  UIC
1830  Dean Shepherd             =  -0.26      156  |   -0.29 1981 |   +0.02 1607 |   -2.81 1816 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Noah Treadwell            =  -0.27      304  |   -0.85 2475 |   +0.58 1016 |   -8.82 2375 |  South Carolina St.
1832  Rodrigo Farias            =  -0.27      128  |   -0.26 1949 |   -0.01 1634 |   -6.92 2193 |  West Florida
1833  Josh Lowe                 =  -0.27      266  |   +0.56 1125 |   -0.83 2471 |   -7.35 2235 |  Eastern Ky.
1834  Jay Tyler                 =  -0.27      225  |   -0.03 1706 |   -0.25 1888 |   +0.54 1529 |  Louisiana Tech
1835  Andrej Shoshkikj          =  -0.27      232  |   +0.60 1086 |   -0.87 2509 |   +4.57 1170 |  South Fla.
1836  Jalen Langsy              =  -0.27      370  |   +0.49 1186 |   -0.76 2410 |   -3.61 1891 |  South Alabama
1837  Spence Wewe               =  -0.28      138  |   -0.10 1791 |   -0.17 1815 |  -10.24 2502 |  Hofstra
1838  Jacobe Whitted            =  -0.28      201  |   +0.46 1214 |   -0.74 2387 |   -6.46 2153 |  North Ala.
1839  Luca Soroa Schaller       =  -0.28      419  |   -0.09 1781 |   -0.19 1830 |   -9.08 2393 |  Bucknell
1840  Dalton Scantlebury        =  -0.28      159  |   -0.24 1939 |   -0.04 1677 |   -1.06 1664 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Jordan Pyke               =  -0.29      337  |   +0.46 1211 |   -0.75 2398 |   +6.66  972 |  Arkansas St.
1842  Kaleb Popotte             =  -0.29      158  |   -0.83 2461 |   +0.55 1043 |  -15.18 2844 |  Chicago St.
1843  Collin O'Connor           =  -0.29      123  |   -0.17 1864 |   -0.11 1752 |   +1.70 1418 |  Stony Brook
1844  Assane Diop               =  -0.29      387  |   +0.60 1091 |   -0.88 2519 |   +2.40 1365 |  Kansas City
1845  Hassan Washington         =  -0.29      198  |   -0.47 2154 |   +0.18 1443 |   -4.80 1997 |  Grambling
1846  Samuel Obenjo             =  -0.29      274  |   -0.32 2013 |   +0.03 1596 |  -11.72 2616 |  Robert Morris
1847  Fallou Diagne             =  -0.29      119  |   -0.07 1759 |   -0.22 1866 |   -8.31 2327 |  Southern Miss.
1848  Tanner Hayhurst           =  -0.29      285  |   -1.11 2677 |   +0.82  806 |   +0.84 1495 |  Western Mich.
1849  Alessandro Perotti        =  -0.30      208  |   -0.80 2428 |   +0.50 1089 |   -8.67 2365 |  USC Upstate
1850  Grant Stubblefield        =  -0.30      301  |   -0.70 2341 |   +0.40 1186 |   -8.23 2323 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Tianhao (Howie) Wu        =  -0.30      159  |   -0.74 2364 |   +0.43 1159 |  -21.89 3089 |  Mississippi Val.
1852  Tyler Lundblade           =  -0.31      240  |   -0.78 2412 |   +0.47 1118 |   +7.33  927 |  Tennessee
1853  Timo George               =  -0.31      276  |   -0.38 2076 |   +0.07 1562 |   -5.67 2088 |  Portland
1854  Patrick Tivnan Jr.        =  -0.31      188  |   +0.04 1632 |   -0.35 1991 |   +2.00 1396 |  Dartmouth
1855  Carson Johnson            =  -0.31      489  |   +0.14 1540 |   -0.45 2097 |   -4.45 1973 |  Denver
1856  Chace Watley              =  -0.31      386  |   +0.43 1248 |   -0.74 2389 |   -5.86 2101 |  Wofford
1857  Jayshayne Woodard         =  -0.32      137  |   -0.03 1716 |   -0.28 1919 |   -2.45 1794 |  East Carolina
1858  Hamoudy Mashhour          =  -0.32      183  |   +0.44 1238 |   -0.76 2406 |  -16.75 2923 |  Oakland
1859  Elijah Brooks             =  -0.32      224  |   -0.43 2125 |   +0.11 1519 |   -1.89 1735 |  FGCU
1860  Jaden Johnson             =  -0.32      279  |   +0.98  788 |   -1.30 2834 |   -4.78 1994 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Khalon Hudson             =  -0.33      153  |   -0.14 1832 |   -0.19 1833 |   -7.71 2278 |  Presbyterian
1862  Peteris Pinnis            =  -0.33      156  |   +0.45 1225 |   -0.78 2430 |   +9.06  766 |  Oregon St.
1863  Sentinel Moore            =  -0.33      260  |   -0.33 2024 |   +0.00 1627 |   -5.56 2073 |  Campbell
1864  Ilia Ermakov              =  -0.33      359  |   +0.28 1406 |   -0.61 2263 |   +6.52  988 |  St. Bonaventure
1865  Preston Vandermyde        =  -0.33      170  |   +0.41 1267 |   -0.74 2388 |  -10.54 2531 |  Utah Tech
1866  HARRY.BEAUCHAMP           =  -0.33      111  |   -0.39 2088 |   +0.06 1569 |   -8.07 2317 |  Central Ark.
1867  Marshal Destremau         =  -0.33      115  |   -0.68 2317 |   +0.35 1243 |  -11.49 2597 |  West Ga.
1868  Carter Evanson            =  -0.34      338  |   +0.00 1675 |   -0.34 1982 |   -4.89 2008 |  North Dakota
1869  Khani Rooths              =  -0.34      284  |   -0.96 2549 |   +0.62  980 |   +5.51 1090 |  Oklahoma
1870  Dan Mukuna                =  -0.34      304  |   -0.10 1785 |   -0.24 1887 |   -6.83 2188 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  KC Ugwuakazi              =  -0.34      266  |   -1.29 2792 |   +0.95  712 |  -10.84 2560 |  Robert Morris
1872  Owen Kelly                =  -0.34      344  |   -0.22 1917 |   -0.12 1765 |   -5.49 2066 |  Lafayette
1873  Demetrius Lilley          =  -0.34      311  |   +0.04 1644 |   -0.38 2039 |   -2.80 1815 |  Binghamton
1874  Lucas Sekasi              =  -0.34      425  |   -0.46 2151 |   +0.12 1507 |   -7.89 2300 |  Quinnipiac
1875  Landon Clark              =  -0.35      319  |   +0.19 1486 |   -0.54 2187 |   -2.11 1759 |  Princeton
1876  Mert Kocagozoglu          =  -0.35      133  |   +0.84  886 |   -1.19 2758 |   -8.02 2309 |  Bucknell
1877  Almar Atlason             =  -0.35      307  |   +0.72  985 |   -1.07 2674 |   +3.72 1244 |  Miami (OH)
1878  Marcus Adams Jr.          =  -0.35      153  |   -1.70 3005 |   +1.36  446 |   -0.20 1593 |  Hawaii
1879  Treyvon Maddox            =  -0.35      150  |   -0.44 2134 |   +0.09 1539 |   +3.88 1237 |  UNCW
1880  Victor Payne              =  -0.35      207  |   +0.10 1579 |   -0.45 2099 |   -6.82 2187 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Aleksander Pachucki       =  -0.35      432  |   +0.05 1622 |   -0.40 2057 |   -9.44 2431 |  Bucknell
1882  Aaron Rowe                =  -0.35      108  |   +0.31 1371 |   -0.66 2317 |   +2.60 1340 |  Missouri
1883  Abdoulaye Fall            =  -0.36      186  |   -1.34 2813 |   +0.98  690 |   -7.28 2227 |  UAlbany
1884  Jaylen Washington         =  -0.36      310  |   -0.81 2434 |   +0.45 1145 |   +1.17 1457 |  Western Mich.
1885  Eric Chatfield Jr         =  -0.36      190  |   +0.24 1446 |   -0.60 2257 |   -7.74 2283 |  Bryant
1886  Filip Brankovic           =  -0.36      149  |   -0.80 2425 |   +0.44 1154 |   +8.61  807 |  High Point
1887  Christian Gibson          =  -0.36      351  |   +1.61  419 |   -1.97 3110 |   -7.42 2241 |  Utah Tech
1888  David Bolden              =  -0.36      481  |   -0.87 2494 |   +0.51 1079 |   -9.73 2456 |  NJIT
1889  Bassala Bagayoko          =  -0.36      108  |   -0.52 2195 |   +0.16 1471 |  +13.36  488 |  Texas Tech
1890  Marcis Ponder             =  -0.36      295  |   -0.30 1993 |   -0.06 1697 |   +7.02  946 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Dylan Benner              =  -0.36      192  |   -0.16 1851 |   -0.20 1852 |   -5.48 2064 |  Army West Point
1892  Taj Walters               =  -0.37      226  |   +1.20  642 |   -1.56 2967 |   -7.53 2251 |  Little Rock
1893  B.B. Knight               =  -0.37      138  |   -1.24 2765 |   +0.87  760 |   -5.79 2096 |  UTRGV
1894  Deke Cooper Jr            =  -0.37      184  |   +0.19 1493 |   -0.56 2203 |   -1.94 1744 |  Army West Point
1895  Zach Howell               =  -0.37      311  |   +0.62 1068 |   -0.99 2606 |   -0.40 1602 |  Bowling Green
1896  Christian Green           =  -0.37      244  |   -0.92 2526 |   +0.55 1047 |   -1.01 1659 |  SFA
1897  Steele Venters            =  -0.37      300  |   +0.90  852 |   -1.27 2811 |   +2.69 1332 |  Washington
1898  Hudson Franz              =  -0.37      397  |   -0.54 2211 |   +0.17 1457 |   -7.16 2215 |  Maine
1899  Ryan Burbach              =  -0.37      185  |   -0.59 2245 |   +0.21 1399 |   -1.40 1692 |  Cornell
1900  Gavin Lowe                =  -0.37      361  |   +0.19 1494 |   -0.56 2213 |  -12.38 2659 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Jackson Kiss              =  -0.38      187  |   -0.87 2493 |   +0.50 1091 |   -2.32 1786 |  UNLV
1902  RJ.YOUNG                  =  -0.38      134  |   -1.12 2682 |   +0.74  864 |   -5.66 2087 |  Central Ark.
1903  Abdou Toure               =  -0.38      180  |   +0.14 1541 |   -0.51 2167 |  +10.80  637 |  Arkansas
1904  Derek Goodman             =  -0.38      366  |   +0.33 1346 |   -0.71 2364 |   -8.88 2383 |  Mercer
1905  Trashaun Combs-Pierce     =  -0.38      137  |   -0.66 2295 |   +0.27 1348 |   -2.64 1803 |  Louisiana Tech
1906  Vernon Collins Jr.        =  -0.39      133  |   -1.52 2914 |   +1.13  583 |   -9.58 2446 |  UNC Greensboro
1907  Dennis Johnson III        =  -0.39      306  |   +0.74  971 |   -1.13 2718 |   -4.25 1953 |  Portland St.
1908  Gabe Cupps                =  -0.39      273  |   -0.24 1929 |   -0.15 1789 |   +4.66 1158 |  UIC
1909  Jaxon Richardson          =  -0.39      176  |   +0.22 1467 |   -0.60 2260 |   +0.24 1550 |  Alabama
1910  Amire Robinson            =  -0.39      106  |   -0.21 1899 |   -0.18 1817 |   -8.61 2356 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Krisnan-Cole Ioane        =  -0.39      271  |   -0.59 2250 |   +0.20 1409 |  -13.86 2753 |  UIW
1912  Sebastian Akins           =  -0.39      233  |   -0.45 2146 |   +0.06 1566 |   -4.47 1975 |  Washington St.
1913  Kwame Evans Jr.           =  -0.39      276  |   -0.69 2321 |   +0.29 1315 |   +2.04 1391 |  Villanova
1914  Ben Tweedy                =  -0.39      259  |   -0.05 1740 |   -0.34 1977 |   -4.37 1962 |  Manhattan
1915  Ilja Kurucs               =  -0.40      122  |   -0.08 1773 |   -0.32 1959 |   -1.61 1718 |  Georgia Tech
1916  Mason Blazer              =  -0.40      207  |   +0.04 1633 |   -0.44 2095 |   +0.16 1556 |  FIU
1917  Yoda Oke                  =  -0.40      277  |   +1.00  770 |   -1.41 2883 |   -5.16 2036 |  Sam Houston
1918  Anderson Diaz             =  -0.40      210  |   -0.41 2111 |   +0.01 1619 |   +0.59 1523 |  Alabama
1919  Tyler Nelson              =  -0.41      283  |   +1.21  632 |   -1.62 2991 |   +5.60 1079 |  UNCW
1920  Josh Harris               =  -0.41      344  |   +0.47 1207 |   -0.87 2513 |   -2.83 1818 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Brannon Martinsen         =  -0.41      138  |   -1.37 2834 |   +0.95  706 |   +1.11 1466 |  San Diego
1922  Mujahiid Burton           =  -0.41      107  |   +0.18 1506 |   -0.59 2247 |   -6.35 2142 |  N.C. A&T
1923  Aaron Gutman              =  -0.41      293  |   -0.60 2255 |   +0.19 1427 |   -3.09 1841 |  Evansville
1924  Trey Campbell             =  -0.41      490  |   -0.12 1816 |   -0.29 1930 |   +0.97 1482 |  Utah
1925  Shareef Jackson           =  -0.42      293  |   -0.11 1804 |   -0.31 1953 |   -5.60 2079 |  Lafayette
1926  Timeo Pons                =  -0.42      270  |   +0.81  912 |   -1.23 2786 |   -4.04 1935 |  Abilene Christian
1927  Chiante Tramble           =  -0.42      128  |   +0.75  960 |   -1.17 2748 |   -8.34 2329 |  Northern Colo.
1928  Freddie Dilione V         =  -0.42      232  |   -2.05 3116 |   +1.63  291 |   +7.23  934 |  Georgia
1929  Trey Miller               =  -0.42      261  |   -0.75 2385 |   +0.33 1270 |  -15.52 2859 |  Alabama St.
1930  Levi Ball                 =  -0.43      209  |   -0.81 2449 |   +0.39 1199 |   +4.03 1223 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Kota Suttle Jr.           =  -0.43      128  |   -0.43 2128 |   +0.00 1625 |   -4.35 1961 |  UNLV
1932  Luka Toews                =  -0.43      206  |   -0.88 2498 |   +0.45 1150 |   +4.21 1203 |  Furman
1933  Roberts Blums             =  -0.43      187  |   +0.03 1656 |   -0.46 2107 |   -0.95 1651 |  Penn St.
1934  Trey Patterson            =  -0.43      237  |   -0.06 1749 |   -0.37 2024 |   -6.91 2191 |  Saint Peter's
1935  Dezdrick Lindsay          =  -0.43      191  |   +0.71  991 |   -1.15 2732 |   -2.16 1765 |  Kansas St.
1936  Brock Felder              =  -0.43      120  |   +1.11  702 |   -1.55 2957 |  -11.56 2602 |  Weber St.
1937  RJ Nance                  =  -0.43      285  |   -0.87 2491 |   +0.43 1158 |   -4.51 1978 |  Portland
1938  Bennett Basich            =  -0.44      195  |   -0.61 2263 |   +0.18 1447 |   -1.52 1709 |  NIU
1939  Eli Greenberg             =  -0.44      267  |   -1.36 2831 |   +0.92  733 |   -9.83 2469 |  Stonehill
1940  KC Ibekwe                 =  -0.44      207  |   -1.41 2862 |   +0.97  700 |   -4.83 2002 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Rickey Bradley            =  -0.44      310  |   -0.52 2198 |   +0.08 1554 |   -2.87 1822 |  VMI
1942  Will Davies               =  -0.45      419  |   +1.34  560 |   -1.79 3055 |   -1.45 1696 |  Vermont
1943  Gavin Doty                =  -0.45      189  |   +0.33 1350 |   -0.77 2426 |  +12.20  553 |  Syracuse
1944  Xavier McKinney           =  -0.45      175  |   +0.90  854 |   -1.34 2852 |  -10.09 2493 |  Cleveland St.
1945  Emanuel Richards          =  -0.45      266  |   -0.94 2538 |   +0.49 1107 |   -0.01 1576 |  Eastern Mich.
1946  Aaron Ekwere              =  -0.45      363  |   -0.76 2394 |   +0.31 1292 |   -9.77 2461 |  The Citadel
1947  Ras Elijah Godbolt        =  -0.45      184  |   -1.15 2707 |   +0.70  909 |  -12.42 2664 |  FDU
1948  Cutter Sisk               =  -0.45      158  |   +0.56 1121 |   -1.02 2636 |   -7.57 2261 |  Wofford
1949  Quincy Wadley             =  -0.46      134  |   +1.12  698 |   -1.57 2972 |   +4.49 1177 |  Oklahoma
1950  Ryan Lafferty             =  -0.46      163  |   -0.81 2436 |   +0.35 1238 |   -5.33 2052 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Josh Omojafo              =  -0.46      300  |   +0.68 1018 |   -1.14 2728 |   +3.92 1232 |  South Fla.
1952  Turk Brown                =  -0.46      309  |   +0.78  934 |   -1.24 2790 |   -0.68 1629 |  FGCU
1953  Josh Jones                =  -0.46      251  |   -0.66 2305 |   +0.20 1412 |   -5.20 2039 |  North Dakota
1954  Latief Lorenzano-White    =  -0.46      362  |   -0.04 1727 |   -0.42 2074 |   -2.08 1754 |  Drexel
1955  Alex Dupre                =  -0.46      154  |   +0.03 1652 |   -0.49 2148 |   -2.71 1807 |  Utah Tech
1956  Jaden Winston             =  -0.46      201  |   -0.62 2269 |   +0.16 1469 |   +3.55 1260 |  Pacific
1957  Tim Hall Jr.              =  -0.46      114  |   -0.95 2548 |   +0.49 1101 |   -9.41 2426 |  West Florida
1958  Melian Martinez           =  -0.47      165  |   -0.47 2155 |   -0.00 1629 |  -14.99 2832 |  Bethune-Cookman
1959  Marcus Overstreet         =  -0.47      109  |   -0.42 2112 |   -0.05 1689 |  -10.62 2540 |  Southern Miss.
1960  Akir Souare               =  -0.47      145  |   -0.51 2183 |   +0.04 1592 |   +6.40  998 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Max Iversen               =  -0.47      450  |   +1.21  630 |   -1.68 3016 |   -6.21 2131 |  North Dakota St.
1962  Christian Henry           =  -0.47      261  |   -0.75 2382 |   +0.28 1336 |   -0.47 1610 |  Kent St.
1963  Dylan Sanders             =  -0.47      226  |   -0.20 1884 |   -0.28 1909 |  -12.47 2669 |  Southern Utah
1964  Kenyata Carbon            =  -0.48      189  |   +0.15 1529 |   -0.63 2280 |   -3.50 1880 |  Morehead St.
1965  Jack Graham               =  -0.48      362  |   -1.02 2599 |   +0.54 1058 |   -6.63 2173 |  Marist
1966  Arterio Morris            =  -0.48      210  |   -0.56 2221 |   +0.08 1555 |   -0.97 1655 |  Tennessee St.
1967  Eric Acker                =  -0.48      406  |   -0.46 2147 |   -0.02 1661 |   -4.93 2013 |  Northern Ky.
1968  Nick Jefferson            =  -0.48      323  |   -0.10 1787 |   -0.38 2041 |   -6.98 2197 |  Hofstra
1969  Makhi Myles               =  -0.48      210  |   +0.96  809 |   -1.44 2904 |  -15.63 2864 |  Stetson
1970  Carson Vis                =  -0.49      399  |   -0.20 1887 |   -0.28 1920 |   -6.14 2117 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  MJ Williams               =  -0.49      390  |   +0.83  897 |   -1.32 2840 |   -1.63 1722 |  Longwood
1972  TJ Crumble                =  -0.49      165  |   -1.30 2796 |   +0.81  808 |   +0.81 1501 |  North Texas
1973  Jackson Paveletzke        =  -0.49      375  |   +0.44 1237 |   -0.93 2555 |   +4.00 1226 |  Ohio
1974  Cameron Jackson           =  -0.49      239  |   +0.20 1483 |   -0.69 2351 |   -7.06 2204 |  Radford
1975  Lance Carr                =  -0.50      266  |   -1.52 2918 |   +1.02  657 |  -14.38 2800 |  ULM
1976  Tyler Rolison             =  -0.50      420  |   +0.60 1089 |   -1.10 2692 |  -10.57 2536 |  Southeastern La.
1977  Ty Robinson               =  -0.50      314  |   +0.10 1578 |   -0.60 2256 |   -4.73 1992 |  Central Ark.
1978  Cade Kelderman            =  -0.50      448  |   +0.16 1521 |   -0.66 2313 |   -3.83 1912 |  South Dakota
1979  Bryson Wheatfall          =  -0.50      149  |   -0.96 2555 |   +0.46 1131 |   -9.67 2451 |  A&M-Corpus Christi
1980  Daemon Ely                =  -0.50      152  |   -0.40 2100 |   -0.10 1732 |   -7.90 2301 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Deion Ware                =  -0.50      177  |   +0.25 1440 |   -0.75 2402 |  -10.42 2522 |  Louisiana
1982  Cheick Sylla              =  -0.51      108  |   -0.37 2067 |   -0.14 1777 |   -3.34 1863 |  Massachusetts
1983  Fredy-Salam Sylla         =  -0.51      210  |   -0.67 2307 |   +0.16 1468 |   -8.32 2328 |  Southern Ind.
1984  Duce Paschal              =  -0.51      230  |   -0.25 1943 |   -0.26 1900 |   -7.13 2212 |  Indiana St.
1985  Alex Doyle                =  -0.51      268  |   +0.96  806 |   -1.47 2915 |  -12.34 2657 |  Stetson
1986  Dylan Godfrey             =  -0.51      295  |   +0.25 1442 |   -0.76 2405 |   -4.27 1955 |  Binghamton
1987  Simeon Wilcher            =  -0.51      177  |   -0.37 2072 |   -0.13 1772 |   +6.34 1004 |  Seton Hall
1988  Osmar Garcia-Araujo       =  -0.51      144  |   -0.27 1960 |   -0.24 1882 |   +0.62 1516 |  Liberty
1989  Austin Goode              =  -0.51      233  |   -0.12 1810 |   -0.39 2049 |   -9.87 2472 |  Cal Poly
1990  Jamar Livingston          =  -0.51      125  |   -1.50 2907 |   +0.99  686 |   -7.39 2238 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Chance Trujillo           =  -0.51      341  |   -1.35 2822 |   +0.84  783 |   +2.58 1342 |  Hawaii
1992  Isaac Taveras             =  -0.51      310  |   -1.75 3019 |   +1.23  511 |   -6.33 2141 |  Southern Miss.
1993  Delang Muon               =  -0.52      251  |   -0.58 2241 |   +0.06 1565 |   +4.85 1145 |  Arkansas St.
1994  Taj Glover                =  -0.52      138  |   +0.10 1575 |   -0.62 2272 |   -7.78 2288 |  Sacramento St.
1995  Deng Deng                 =  -0.52      118  |   -0.78 2407 |   +0.26 1359 |   -5.45 2062 |  Utah Valley
1996  Aeneas Alexander          =  -0.52      259  |   -0.74 2368 |   +0.22 1395 |   +1.03 1471 |  North Texas
1997  Jared Taylor              =  -0.52      210  |   -1.94 3083 |   +1.43  406 |   -9.93 2478 |  Nicholls
1998  Adrian Shackleton         =  -0.52      207  |   -0.36 2051 |   -0.16 1802 |   -5.56 2074 |  Tarleton St.
1999  Jaylin Craine             =  -0.52      144  |   -0.20 1889 |   -0.32 1961 |  -27.98 3176 |  Alcorn
2000  Alec Anigbata             =  -0.52      367  |   -1.40 2856 |   +0.87  758 |   +0.13 1558 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Cbo Newton                =  -0.52      144  |   -0.28 1977 |   -0.24 1879 |   -2.16 1766 |  Tennessee Tech
2002  Hassan Koureissi          =  -0.52      200  |   -1.55 2931 |   +1.02  656 |   +2.39 1366 |  Fordham
2003  DJ Dudley                 =  -0.52      249  |   -1.35 2821 |   +0.83  796 |   -8.03 2313 |  New Mexico St.
2004  Josiah Dotzler            =  -0.52      312  |   +0.23 1457 |   -0.76 2408 |   -3.53 1885 |  South Dakota
2005  Ali Diouf                 =  -0.53      114  |   +0.28 1396 |   -0.81 2452 |  -10.94 2567 |  Quinnipiac
2006  Edward Onyia              =  -0.53      256  |   -1.01 2589 |   +0.48 1115 |   -7.78 2289 |  Marist
2007  Jayden Harrington         =  -0.53      178  |   -0.78 2418 |   +0.26 1362 |   -4.93 2014 |  Colgate
2008  Will Feagles              =  -0.53      155  |   +0.50 1169 |   -1.03 2646 |   -2.10 1757 |  William & Mary
2009  Jordan Gabriel            =  -0.53      278  |   -0.89 2505 |   +0.36 1230 |   -5.17 2037 |  Marist
2010  Tristan Burth             =  -0.53      266  |   -0.98 2573 |   +0.45 1140 |   -9.21 2405 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Dayton Williams           =  -0.53      114  |   -0.02 1705 |   -0.51 2161 |   +0.92 1488 |  Loyola Chicago
2012  Gabriel Ferreira          =  -0.53      193  |   -0.81 2445 |   +0.28 1341 |   -9.96 2482 |  Radford
2013  Quinn Gibson              =  -0.53      255  |   +0.86  871 |   -1.40 2878 |   -1.11 1672 |  Cornell
2014  Arturo Dean               =  -0.54      341  |   -0.13 1827 |   -0.41 2065 |   +1.10 1468 |  UCF
2015  Noah Pagotto              =  -0.55      380  |   -0.60 2252 |   +0.05 1582 |   -4.09 1942 |  Northern Ky.
2016  Jalen Haynes              =  -0.55      180  |   -0.07 1762 |   -0.48 2134 |   +2.52 1349 |  Dayton
2017  Jarred Hall               =  -0.55      144  |   +0.45 1230 |   -1.00 2622 |   -3.23 1851 |  Middle Tenn.
2018  Deng Garang               =  -0.55      159  |   +0.45 1231 |   -1.00 2624 |   +0.63 1513 |  Illinois St.
2019  Andy Sigiscar             =  -0.55      212  |   -1.22 2756 |   +0.67  934 |   -1.53 1710 |  LMU (CA)
2020  James O'Donnell           =  -0.55      232  |   -0.75 2374 |   +0.19 1423 |   -4.32 1958 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Luke Flynn                =  -0.55      192  |   +0.25 1437 |   -0.80 2447 |  -10.65 2543 |  Wofford
2022  Amari Jedkins             =  -0.56      120  |   -0.47 2160 |   -0.08 1723 |  -10.41 2519 |  Montana
2023  Pasha Goodarzi            =  -0.56      109  |   +0.04 1639 |   -0.60 2251 |   +5.09 1121 |  San Jose St.
2024  Malek Gomma               =  -0.56      149  |   -0.27 1963 |   -0.29 1923 |   -1.07 1666 |  Utah
2025  Trent Sisley              =  -0.56      124  |   +0.20 1480 |   -0.76 2417 |  +11.28  604 |  Indiana
2026  Elijah Perkins            =  -0.57      188  |   -0.73 2358 |   +0.16 1467 |   -6.38 2145 |  Saint Peter's
2027  Andy Stefonowicz          =  -0.57      130  |   +0.16 1518 |   -0.73 2384 |   -9.24 2409 |  North Dakota St.
2028  Erik Taylor               =  -0.57      266  |   -0.21 1894 |   -0.37 2019 |   -6.61 2171 |  Presbyterian
2029  Zack Parks                =  -0.57      302  |   -0.71 2345 |   +0.14 1489 |   -6.01 2107 |  North Dakota
2030  Jahvin Carter             =  -0.57      344  |   -0.22 1918 |   -0.35 1990 |   -2.84 1819 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Azmar Abdullah            =  -0.58      332  |   -0.16 1849 |   -0.42 2075 |   +1.35 1443 |  Boston U.
2032  Japhet Moupadele          =  -0.58      197  |   -0.75 2375 |   +0.17 1456 |   -7.75 2284 |  Youngstown St.
2033  Riley Massey              =  -0.58      405  |   +0.62 1073 |   -1.20 2767 |   -6.46 2151 |  North Dakota St.
2034  Chase DeGraffenried       =  -0.58      230  |   -0.65 2292 |   +0.07 1558 |  -10.15 2496 |  Southern Utah
2035  Juan Cranford, Jr.        =  -0.58      201  |   +0.45 1224 |   -1.03 2645 |   -3.53 1884 |  Bowling Green
2036  Bryan Ndjonga             =  -0.58      304  |   -1.00 2588 |   +0.42 1170 |   +3.01 1303 |  Stony Brook
2037  Ethan Sage                =  -0.58      235  |   -0.07 1763 |   -0.51 2164 |   -1.39 1690 |  Belmont
2038  LoLo Rudolph              =  -0.59      132  |   -0.22 1915 |   -0.37 2020 |  -10.69 2547 |  Montana
2039  Donovan Oday              =  -0.59      307  |   +0.84  891 |   -1.43 2894 |   -5.28 2045 |  Troy
2040  Ethan Griffin             =  -0.59      112  |   -0.89 2507 |   +0.30 1304 |  -23.95 3129 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  JaVaughn Hannah           =  -0.60      351  |   +0.60 1090 |   -1.19 2766 |   +3.69 1248 |  San Jose St.
2042  Rylan Parsley             =  -0.60      130  |   -0.44 2139 |   -0.16 1795 |   -2.75 1810 |  Fresno St.
2043  Vuk Boskovic              =  -0.60      340  |   -2.17 3143 |   +1.57  325 |  -13.78 2749 |  Bethune-Cookman
2044  Benjamin Thornbrue        =  -0.60      241  |   -0.61 2262 |   +0.01 1617 |   -5.32 2051 |  Bradley
2045  Jaylen Colon              =  -0.60      390  |   -0.44 2132 |   -0.16 1804 |   -1.27 1683 |  App State
2046  Bryce Ford                =  -0.60      120  |   +0.27 1418 |   -0.87 2510 |   +6.56  984 |  Arizona St.
2047  Gioacchino Panzini        =  -0.60      144  |   -0.96 2550 |   +0.35 1234 |   -2.22 1772 |  Cornell
2048  Tayeshaun Smith           =  -0.61      180  |   -1.10 2668 |   +0.50 1093 |   -9.01 2388 |  Western Caro.
2049  Ryan Williams             =  -0.61      133  |   +0.34 1332 |   -0.95 2573 |   -9.48 2434 |  Northeastern
2050  Jake Holmes               =  -0.61      195  |   -0.03 1714 |   -0.58 2231 |   -8.36 2330 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Mathis Courbon            =  -0.61      142  |   -1.05 2627 |   +0.45 1149 |   +9.61  728 |  Murray St.
2052  Josh Akpovwa              =  -0.61      146  |   -1.18 2726 |   +0.57 1025 |  -20.52 3052 |  Texas Southern
2053  Pedro Santos              =  -0.61      262  |   -0.15 1845 |   -0.46 2112 |   -9.35 2421 |  UAlbany
2054  JR Jacobs                 =  -0.61      362  |   -0.39 2087 |   -0.22 1864 |  -10.73 2550 |  FDU
2055  Thomas Zorbas             =  -0.61      149  |   -0.42 2113 |   -0.20 1841 |   -9.51 2438 |  Oral Roberts
2056  Logan Woods               =  -0.61      418  |   +0.58 1106 |   -1.19 2763 |   -4.18 1948 |  Niagara
2057  Sam Donald                =  -0.62      390  |   +0.59 1095 |   -1.21 2776 |   -6.69 2177 |  Bellarmine
2058  Jah Hatchett              =  -0.62      362  |   -0.91 2523 |   +0.29 1318 |   -0.77 1638 |  Fairfield
2059  Caleb Walker              =  -0.62      457  |   +0.44 1233 |   -1.06 2672 |   +0.81 1502 |  Air Force
2060  Andrew Ball               =  -0.62      192  |   -0.12 1814 |   -0.50 2158 |   +0.55 1528 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Christian Jones           =  -0.62      184  |   -1.04 2618 |   +0.42 1173 |   -7.19 2217 |  Long Beach St.
2062  EESHER.SINGH.SARAI        =  -0.62      175  |   +0.45 1226 |   -1.08 2679 |  -13.52 2733 |  Winthrop
2063  Kenneth Francis Jr.       =  -0.62      145  |   +0.67 1028 |   -1.30 2832 |   -2.58 1802 |  Brown
2064  Darnez Slater             =  -0.63      144  |   -1.23 2761 |   +0.60 1002 |   -6.38 2146 |  Montana St.
2065  Dom Aekins                =  -0.63      330  |   -0.30 1990 |   -0.33 1970 |   -6.88 2190 |  Youngstown St.
2066  Jyi Dawkins               =  -0.63      151  |   -0.07 1753 |   -0.56 2216 |   -8.01 2308 |  Wofford
2067  Jack Whitbourn            =  -0.63      231  |   +0.32 1355 |   -0.95 2577 |   +3.07 1300 |  Fordham
2068  Kase Wynott               =  -0.63      334  |   -0.00 1685 |   -0.63 2284 |   -4.89 2010 |  Idaho
2069  Carl Daughtery Jr.        =  -0.64      238  |   -0.39 2085 |   -0.24 1886 |   -1.48 1703 |  Kansas City
2070  Karmello Branch           =  -0.64      105  |   -0.19 1874 |   -0.45 2096 |  -15.96 2876 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Kelvin Odih               =  -0.64      184  |   -0.64 2278 |   +0.00 1623 |   +1.61 1423 |  Fordham
2072  Connor Sevilla            =  -0.64      268  |   -0.14 1833 |   -0.50 2156 |   +4.07 1220 |  UC Davis
2073  EJ Walker                 =  -0.64      230  |   +0.26 1431 |   -0.90 2535 |   +0.85 1493 |  Western Ky.
2074  Felipe Quinones           =  -0.64      385  |   +1.06  740 |   -1.71 3025 |   -3.34 1864 |  Fla. Atlantic
2075  Mike White                =  -0.64      227  |   +0.48 1189 |   -1.13 2717 |  -16.07 2885 |  ULM
2076  Jaden Jackson             =  -0.64      389  |   +0.40 1280 |   -1.05 2654 |   +1.65 1420 |  Georgia St.
2077  Cauã Pacheco              =  -0.65      283  |   -0.33 2026 |   -0.32 1958 |   -5.15 2034 |  Troy
2078  DJ Shine                  =  -0.65      370  |   -0.32 2018 |   -0.32 1968 |   -6.27 2137 |  West Florida
2079  Bishop Boswell            =  -0.65      261  |   -0.71 2344 |   +0.05 1578 |   +0.63 1515 |  Maryland
2080  Filip Radaković           =  -0.65      157  |   -1.07 2642 |   +0.42 1174 |   -2.26 1776 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Donovan Rakotonanahary    =  -0.65      223  |   -0.32 2007 |   -0.33 1974 |   -5.79 2097 |  Northern Ky.
2082  Luke Susko                =  -0.65      234  |   -0.99 2580 |   +0.34 1262 |   +0.92 1489 |  Southern Ill.
2083  Louis Hutchinson          =  -0.65      204  |   -0.12 1822 |   -0.53 2181 |  -12.55 2676 |  West Ga.
2084  Ponce James               =  -0.65      287  |   -1.57 2937 |   +0.91  741 |   -1.53 1711 |  N.C. A&T
2085  Amar Amkou                =  -0.65      229  |   -1.44 2879 |   +0.78  828 |   -1.03 1662 |  North Texas
2086  Viktor Alao               =  -0.66      121  |   -0.19 1878 |   -0.46 2114 |  -16.84 2927 |  N.C. Central
2087  Chris Mubiru              =  -0.66      341  |   +0.88  861 |   -1.54 2952 |   -0.16 1588 |  Houston Christian
2088  Mier Panoam               =  -0.66      363  |   +0.71  996 |   -1.37 2867 |   -5.35 2054 |  UT Arlington
2089  Max Alexander             =  -0.66      368  |   +0.65 1049 |   -1.31 2836 |   -0.65 1628 |  Houston Christian
2090  Andrew Alia               =  -0.66      356  |   +0.10 1571 |   -0.77 2420 |   -0.80 1639 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Ivan Juric                =  -0.66      327  |   +0.50 1171 |   -1.16 2743 |   +0.68 1510 |  Penn St.
2092  Isaiah Rogers             =  -0.66      160  |   +0.00 1680 |   -0.67 2322 |   +4.96 1134 |  Stanford
2093  Shey Eberwein             =  -0.67      215  |   +0.27 1422 |   -0.93 2560 |  -10.34 2512 |  UTSA
2094  Andrew Nagy               =  -0.67      305  |   +0.70 1006 |   -1.37 2862 |   -7.70 2273 |  North Dakota St.
2095  David Gomez               =  -0.68      120  |   -0.22 1912 |   -0.46 2111 |   +3.23 1289 |  Colorado
2096  Christian Nitu            =  -0.68      199  |   -0.66 2304 |   -0.02 1647 |   +1.78 1412 |  McNeese
2097  Jayden Williams           =  -0.68      194  |   -0.53 2202 |   -0.15 1791 |   -5.09 2031 |  Ga. Southern
2098  Noah Williams             =  -0.68      229  |   -1.32 2803 |   +0.64  960 |   -5.58 2076 |  Bradley
2099  Tate Laczkowski           =  -0.68      276  |   -1.04 2616 |   +0.36 1233 |   -6.10 2111 |  Army West Point
2100  Elliot Tulip              =  -0.68      128  |   -0.24 1942 |   -0.44 2086 |   -6.95 2194 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Chase Konieczny           =  -0.69      397  |   +0.94  818 |   -1.63 3000 |   -1.21 1678 |  FGCU
2102  Carey Booth               =  -0.69      409  |   +0.43 1244 |   -1.12 2709 |   +0.60 1519 |  Colorado St.
2103  Amaree Abram              =  -0.70      369  |   -1.16 2708 |   +0.46 1134 |   -2.48 1797 |  Drexel
2104  Cole Scherer              =  -0.70      268  |   -1.38 2845 |   +0.68  917 |  -10.59 2538 |  Eastern Wash.
2105  Jordan Clark              =  -0.70      276  |   -1.31 2801 |   +0.61  993 |  -10.62 2541 |  Montana
2106  Etienne Strothers         =  -0.70      285  |   -1.04 2622 |   +0.34 1254 |   -6.59 2166 |  Hampton
2107  Jaden Schutt              =  -0.70      440  |   -0.79 2420 |   +0.08 1548 |   -0.20 1591 |  Kansas St.
2108  Zati Loubaki              =  -0.70      152  |   -1.10 2667 |   +0.40 1188 |   -0.27 1596 |  Utah
2109  Anthony Ruffolo           =  -0.71      457  |   +0.03 1651 |   -0.74 2385 |   -3.11 1845 |  Charleston So.
2110  Mason Watkins             =  -0.71      327  |   -1.17 2720 |   +0.46 1132 |   -7.11 2210 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Zaxton King               =  -0.72      183  |   -1.77 3025 |   +1.06  634 |   +0.19 1552 |  Illinois St.
2112  Amani Lyles               =  -0.72      133  |   -0.89 2511 |   +0.18 1444 |   +7.51  909 |  Cincinnati
2113  Yanis Ndjonga             =  -0.72      355  |   -0.62 2266 |   -0.10 1735 |   -9.89 2474 |  Southeastern La.
2114  Jaiden Martin             =  -0.72      208  |   +0.16 1517 |   -0.88 2520 |   -1.51 1707 |  Eastern Mich.
2115  Todd Jones Jr.            =  -0.72      157  |   +0.15 1533 |   -0.87 2504 |   -9.24 2407 |  Louisiana
2116  Gabrielius Jokubauskas    =  -0.72      174  |   +0.43 1253 |   -1.15 2735 |   -7.80 2292 |  Northern Ky.
2117  Dalen Davis               =  -0.72      152  |   -1.43 2876 |   +0.71  900 |   -5.53 2070 |  Princeton
2118  Jeremiah Quigley          =  -0.72      387  |   +0.04 1635 |   -0.76 2414 |   -3.68 1901 |  Binghamton
2119  Vince Dawson III          =  -0.72      310  |   +0.75  963 |   -1.47 2919 |   -6.78 2185 |  Morehead St.
2120  Richie Rosa               =  -0.72      165  |   -1.07 2644 |   +0.35 1240 |  -14.27 2792 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Karmani Gregory           =  -0.72      339  |   -1.12 2684 |   +0.40 1190 |   -3.44 1872 |  Indiana St.
2122  Zyree Collins             =  -0.72      415  |   -0.99 2577 |   +0.26 1355 |   -5.78 2095 |  Austin Peay
2123  Chudi Dioramma            =  -0.73      193  |   -0.35 2042 |   -0.38 2040 |   +0.21 1551 |  CSU Bakersfield
2124  Jeremiah Evans            =  -0.73      128  |   -1.29 2791 |   +0.55 1039 |  -10.85 2561 |  Louisiana
2125  Trey Lewis                =  -0.73      305  |   +0.10 1569 |   -0.84 2482 |   -8.75 2372 |  Ball St.
2126  Mikhail Pocknett          =  -0.74      270  |   -0.28 1979 |   -0.45 2104 |  -15.88 2874 |  Gardner-Webb
2127  Kaidon Rayfield           =  -0.74      163  |   -1.10 2662 |   +0.36 1227 |  -10.55 2532 |  Northern Colo.
2128  Alexander Lesburt Jr.     =  -0.74      420  |   -0.39 2081 |   -0.35 1997 |   -3.07 1836 |  Merrimack
2129  Josiah LeGree             =  -0.74      178  |   +0.01 1673 |   -0.74 2394 |  -10.29 2508 |  UTSA
2130  Jamese Jordan             =  -0.74      169  |   -0.81 2442 |   +0.07 1564 |  -13.96 2763 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Edwin Daniel              =  -0.75      122  |   -1.55 2930 |   +0.80  814 |   -1.65 1723 |  SFA
2132  Noah Mendy                =  -0.75      275  |   -0.58 2244 |   -0.16 1805 |   +0.17 1555 |  FIU
2133  Isaiah Kerr               =  -0.75      129  |   +0.45 1228 |   -1.20 2770 |   -1.13 1674 |  Hawaii
2134  Josiah Lawson             =  -0.76      286  |   -0.56 2223 |   -0.20 1840 |   -0.98 1656 |  Howard
2135  Stefanos Spartalis        =  -0.76      431  |   -1.08 2653 |   +0.33 1271 |   -9.83 2468 |  Monmouth
2136  Rashawn Inglemon          =  -0.76      450  |   +0.93  825 |   -1.69 3019 |   -5.03 2025 |  Campbell
2137  Kellen Robinson           =  -0.76      176  |   -0.28 1972 |   -0.48 2140 |   -9.23 2406 |  Lindenwood
2138  Ashton Walker             =  -0.76      374  |   -1.16 2709 |   +0.39 1195 |   -9.74 2458 |  Monmouth
2139  Lucas Hobin               =  -0.77      407  |   +1.14  686 |   -1.90 3094 |   +0.58 1524 |  Air Force
2140  AT Manyuon                =  -0.77      241  |   -0.84 2468 |   +0.08 1557 |  -21.26 3071 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Mike Williams III         =  -0.77      108  |   -1.08 2651 |   +0.32 1285 |   +1.48 1438 |  Tulsa
2142  Kingston McKoy            =  -0.77      316  |   -0.80 2430 |   +0.04 1593 |   -4.82 2001 |  Colgate
2143  Levi Valdo                =  -0.77      177  |   +0.04 1631 |   -0.81 2454 |   -9.35 2419 |  UNI
2144  Jalen Lyn                 =  -0.77      273  |   +0.72  986 |   -1.49 2925 |   -7.88 2299 |  Little Rock
2145  Hudson Ward               =  -0.77      262  |   +0.50 1178 |   -1.27 2806 |   -6.26 2135 |  Idaho
2146  Dennis Evans              =  -0.77      196  |   -1.61 2963 |   +0.84  788 |   +7.93  862 |  Oregon St.
2147  DJ Hubbard                =  -0.77      379  |   -0.87 2492 |   +0.10 1534 |   -3.91 1923 |  Charleston So.
2148  Isaiah Vick               =  -0.77      320  |   -1.18 2732 |   +0.41 1181 |   -5.35 2055 |  Northwestern St.
2149  Tyler Mason               =  -0.77      319  |   -1.06 2632 |   +0.29 1325 |  -16.19 2890 |  N.C. Central
2150  Terrell Wright            =  -0.77      216  |   -0.97 2561 |   +0.19 1420 |   -7.06 2203 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Aaron Clark               =  -0.78      337  |   +0.30 1377 |   -1.08 2685 |   -7.48 2247 |  Little Rock
2152  Ernest Shelton            =  -0.78      279  |   +0.49 1182 |   -1.27 2810 |   +9.83  715 |  Boston College
2153  Noah Otshudi              =  -0.78      403  |   -1.06 2630 |   +0.28 1338 |   +1.98 1401 |  Marshall
2154  Chike Ndefo               =  -0.78      137  |   -2.68 3196 |   +1.90  183 |   -1.57 1716 |  Towson
2155  Hayden Johns              =  -0.78      195  |   -0.67 2310 |   -0.11 1754 |   -6.52 2160 |  Vermont
2156  Brandon Arnold            =  -0.78      137  |   -1.33 2809 |   +0.55 1044 |   -7.58 2263 |  Marist
2157  Isaiah Sullivan           =  -0.78      300  |   +0.03 1650 |   -0.82 2458 |   -5.97 2105 |  Delaware St.
2158  Adam Oumiddoch            =  -0.79      121  |   +0.03 1648 |   -0.82 2460 |   +2.38 1367 |  Villanova
2159  Demari Williams           =  -0.79      116  |   +0.10 1573 |   -0.89 2529 |   -9.16 2400 |  UTSA
2160  Stefan Marjanovic         =  -0.79      131  |   -0.98 2571 |   +0.19 1430 |  -11.92 2637 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  TJ Johnson                =  -0.80      325  |   -0.51 2189 |   -0.28 1914 |   -3.46 1876 |  VMI
2162  Carl Parrish              =  -0.80      400  |   +0.34 1337 |   -1.14 2724 |   -7.64 2269 |  Presbyterian
2163  CJ Jones                  =  -0.80      401  |   -1.07 2641 |   +0.27 1350 |   +1.70 1417 |  Pacific
2164  RJ Taylor                 =  -0.80      282  |   -0.02 1703 |   -0.78 2432 |  -17.31 2945 |  Oakland
2165  Carter Hopoi              =  -0.80      322  |   -1.40 2858 |   +0.60  996 |   +2.10 1387 |  Valparaiso
2166  Taison Chatman            =  -0.80      357  |   +0.26 1428 |   -1.06 2667 |   -0.07 1579 |  Utah
2167  EJ Ryans                  =  -0.80      385  |   +0.49 1187 |   -1.29 2825 |   +0.34 1546 |  South Dakota St.
2168  Aiden Disu                =  -0.80      310  |   -1.08 2649 |   +0.28 1343 |   -1.16 1677 |  Iona
2169  Ryder Bradley             =  -0.80      355  |   +0.53 1144 |   -1.34 2847 |  -17.33 2946 |  Oakland
2170  Raúl Villar               =  -0.81      299  |   +0.46 1215 |   -1.27 2805 |   -6.63 2172 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  O'Marion Harvey           =  -0.81      194  |   -0.12 1819 |   -0.68 2344 |  -10.34 2513 |  Monmouth
2172  Marcus McDonald           =  -0.81      219  |   -0.20 1892 |   -0.60 2261 |  -14.27 2793 |  LSU New Orleans
2173  Drew Steffe               =  -0.81      371  |   -0.40 2098 |   -0.41 2063 |   -6.29 2139 |  Buffalo
2174  Belal El Shakery          =  -0.81      139  |   -0.06 1745 |   -0.75 2400 |  -19.65 3026 |  Oakland
2175  Sir Mohammed              =  -0.81      134  |   -0.97 2562 |   +0.16 1473 |   -3.87 1918 |  Penn
2176  Isaiah Kalala             =  -0.82      126  |   -1.09 2659 |   +0.28 1340 |   -6.32 2140 |  Longwood
2177  Dean Hogans               =  -0.82      144  |   -0.25 1945 |   -0.57 2217 |   -4.79 1995 |  American
2178  George Natsvlishvili      =  -0.82      222  |   +0.27 1420 |   -1.08 2686 |   -9.50 2436 |  Winthrop
2179  Xavier Thomas             =  -0.82      300  |   -1.91 3073 |   +1.09  612 |   -8.66 2363 |  Saint Peter's
2180  Kole Hanson               =  -0.82      254  |   -1.12 2681 |   +0.30 1314 |  -11.81 2625 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Justus McNair             =  -0.82      245  |   -0.16 1852 |   -0.66 2319 |   -0.77 1637 |  Valparaiso
2182  Alec Squires              =  -0.82      171  |   -0.17 1860 |   -0.65 2310 |   +1.12 1462 |  South Dakota St.
2183  Jordan Pickett            =  -0.82      322  |   -0.99 2576 |   +0.16 1465 |   -6.58 2165 |  SIUE
2184  AJ Casey                  =  -0.83      172  |   -0.64 2281 |   -0.18 1827 |   -3.46 1878 |  Evansville
2185  KiJan Robinson            =  -0.83      180  |   -0.77 2402 |   -0.06 1694 |   -5.63 2082 |  Binghamton
2186  Matthew Zobrist           =  -0.83      198  |   +0.03 1653 |   -0.86 2497 |   -3.33 1862 |  Belmont
2187  Ethan Kizer               =  -0.83      114  |   -0.34 2029 |   -0.50 2154 |   -4.67 1987 |  South Dakota
2188  Josiah Sabino             =  -0.84      401  |   -0.31 1998 |   -0.53 2178 |   -4.39 1965 |  Manhattan
2189  David Fuchs               =  -0.84      248  |   -0.78 2415 |   -0.06 1695 |   -3.07 1838 |  Clemson
2190  Jaevian Alston            =  -0.84      132  |   +0.08 1594 |   -0.93 2554 |   -9.04 2392 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Victor Okojie             =  -0.85      411  |   -0.34 2039 |   -0.50 2157 |   -3.42 1870 |  UMass Lowell
2192  Isaiah Buckley            =  -0.85      145  |   -0.82 2452 |   -0.03 1662 |  -17.09 2934 |  N.C. Central
2193  Isaiah Langham            =  -0.85      221  |   +0.07 1603 |   -0.92 2551 |   -3.59 1889 |  Brown
2194  Sherman Weatherspoon IV   =  -0.85      132  |   -1.17 2719 |   +0.32 1281 |   -3.94 1926 |  Utah Valley
2195  Chancellor Perkins        =  -0.85      108  |   -0.48 2165 |   -0.37 2029 |  -11.18 2582 |  Grambling
2196  EJ Mosley                 =  -0.85      298  |   -0.27 1956 |   -0.58 2239 |   -7.57 2260 |  Purdue Fort Wayne
2197  Dionjahe Thomas           =  -0.85      164  |   -0.41 2109 |   -0.44 2088 |   -7.47 2246 |  Northwestern St.
2198  Vukasin Todorovic         =  -0.85      115  |   -1.09 2655 |   +0.24 1388 |   -6.61 2170 |  Niagara
2199  Julius Clark              =  -0.86      148  |   -1.18 2728 |   +0.32 1277 |   -9.93 2476 |  North Ala.
2200  Cameron Ward              =  -0.86      256  |   +0.10 1583 |   -0.96 2579 |   +9.51  737 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Markus Pastorcic-Straun   =  -0.86      184  |   +0.24 1445 |   -1.10 2695 |   -2.85 1821 |  IU Indy
2202  Anthony Gause             =  -0.86      132  |   +0.15 1535 |   -1.00 2627 |  -28.48 3180 |  Prairie View
2203  Jacob Furphy              =  -0.86      138  |   -0.37 2068 |   -0.49 2150 |   +3.37 1278 |  Boston College
2204  Thomas Allard             =  -0.86      365  |   -0.07 1755 |   -0.80 2437 |   +2.51 1353 |  Penn St.
2205  Shamiere Green            =  -0.86      317  |   -1.61 2962 |   +0.74  863 |   -7.70 2275 |  Lindenwood
2206  Thomas Batties II         =  -0.87      330  |   -1.10 2663 |   +0.23 1391 |  -10.20 2500 |  Harvard
2207  Bobby Crawford Jr         =  -0.87      242  |   -0.22 1916 |   -0.65 2303 |   -6.43 2150 |  UTRGV
2208  Caleb Ourigou             =  -0.87      113  |   +0.05 1624 |   -0.92 2549 |   +3.54 1262 |  Arkansas
2209  Ladji Dembele             =  -0.87      220  |   +0.32 1363 |   -1.18 2757 |   -8.25 2324 |  Washington St.
2210  Alexander Daushvili       =  -0.87      241  |   -1.24 2767 |   +0.37 1220 |   -4.69 1989 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Jerry Guerrero            =  -0.87      153  |   +0.34 1336 |   -1.21 2777 |  -16.24 2895 |  Canisius
2212  Sebastian Hartmann        =  -0.87      306  |   -0.75 2387 |   -0.12 1759 |   -0.13 1584 |  Kansas City
2213  Carl Thompson III         =  -0.87      185  |   -0.41 2105 |   -0.46 2117 |   -8.72 2369 |  Purdue Fort Wayne
2214  Da'Mori Lytch             =  -0.88      202  |   -0.21 1900 |   -0.67 2324 |   -3.45 1873 |  App State
2215  Karon Boyd                =  -0.88      413  |   -0.39 2090 |   -0.49 2144 |   -7.59 2264 |  Mercer
2216  Always Wright             =  -0.88      172  |   +0.23 1458 |   -1.11 2704 |   -9.62 2447 |  UTRGV
2217  Bencao Vungo              =  -0.88      380  |   -0.52 2196 |   -0.36 2014 |  -17.68 2959 |  Texas Southern
2218  Kendrick De Luna          =  -0.89      186  |   -1.05 2624 |   +0.16 1463 |   -1.70 1726 |  Cal St. Fullerton
2219  EJ Smith                  =  -0.89      169  |   +0.56 1128 |   -1.44 2908 |  -10.26 2503 |  Presbyterian
2220  Javion Guy-King           =  -0.89      195  |   -1.03 2604 |   +0.14 1490 |   -6.37 2143 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Braden Housley            =  -0.89      242  |   -0.19 1877 |   -0.70 2355 |   -3.62 1892 |  Utah Valley
2222  Kevin de Kovachich        =  -0.89      117  |   -0.74 2361 |   -0.16 1794 |   -6.47 2155 |  Middle Tenn.
2223  Kheni Briggs              =  -0.89      114  |   -0.36 2060 |   -0.53 2182 |  -12.94 2696 |  New Haven
2224  Jermaurhiyun Anderson     =  -0.89      127  |   -1.21 2747 |   +0.32 1286 |  -10.12 2494 |  UNC Asheville
2225  Mikkel Tyne               =  -0.89      274  |   +0.54 1140 |   -1.43 2900 |   -6.08 2110 |  Buffalo
2226  John Broom                =  -0.90      349  |   +1.52  475 |   -2.41 3180 |   -0.86 1642 |  Vermont
2227  Ty Davis                  =  -0.90      324  |   +0.65 1052 |   -1.54 2953 |   -4.87 2006 |  Samford
2228  Kilian Brockhoff          =  -0.90      136  |   -1.01 2592 |   +0.11 1520 |   -4.40 1967 |  Eastern Mich.
2229  JJ Chaikovsky             =  -0.90      139  |   +0.07 1604 |   -0.97 2586 |   -9.03 2389 |  Long Beach St.
2230  Afan Trnka                =  -0.90      230  |   -1.27 2784 |   +0.37 1216 |   -9.04 2391 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Jack Medalie              =  -0.90      174  |   -1.23 2763 |   +0.33 1272 |  -10.76 2554 |  Stonehill
2232  Nikas Stuknys             =  -0.90      210  |   +0.72  988 |   -1.62 2994 |   -5.08 2030 |  UT Martin
2233  Josh Ojianwuna            =  -0.90      116  |   -0.04 1724 |   -0.86 2501 |   +1.49 1434 |  Ohio St.
2234  Jaylen Hunter-Coleman     =  -0.91      154  |   -0.54 2210 |   -0.37 2025 |   -3.89 1921 |  San Francisco
2235  Clem Edomwonyin           =  -0.91      246  |   -0.89 2504 |   -0.02 1657 |   -3.90 1922 |  Drexel
2236  Dwayne Wimbley, Jr.       =  -0.91      360  |   -1.44 2880 |   +0.53 1064 |   -0.74 1633 |  Massachusetts
2237  Jerimiyah Smith           =  -0.91      139  |   -0.32 2005 |   -0.59 2245 |   -7.46 2245 |  UT Arlington
2238  Jaiden Haynes             =  -0.91      357  |   -0.52 2200 |   -0.39 2042 |   -6.68 2176 |  Youngstown St.
2239  Lionel Larvadain          =  -0.91      157  |   -1.68 2988 |   +0.77  837 |  -21.13 3067 |  Southern U.
2240  Jaylen Jones              =  -0.91      248  |   +0.40 1283 |   -1.31 2837 |  -13.95 2762 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Brian Amuneke             =  -0.91      383  |   +0.98  787 |   -1.89 3089 |   -1.55 1714 |  Fresno St.
2242  Augusto Cassia            =  -0.91      236  |   -2.03 3106 |   +1.12  596 |   +2.52 1350 |  UTEP
2243  Kade Sebastian            =  -0.91      177  |   -0.21 1897 |   -0.71 2358 |   -6.61 2169 |  American
2244  Caden Diggs               =  -0.91      120  |   +0.28 1402 |   -1.19 2762 |  -10.04 2486 |  Troy
2245  Amare Hereford            =  -0.92      400  |   +0.17 1513 |   -1.09 2689 |  -14.66 2816 |  Milwaukee
2246  Caleb Cameron             =  -0.92      415  |   -0.36 2056 |   -0.56 2205 |  -24.15 3131 |  Mississippi Val.
2247  Ronald Jessamy            =  -0.92      164  |   -0.56 2227 |   -0.36 2003 |   +8.29  827 |  Texas St.
2248  D'Aundre Samuels          =  -0.92      286  |   -0.05 1734 |   -0.87 2512 |   -1.80 1729 |  Houston Christian
2249  Isaiah Walter             =  -0.92      350  |   -0.04 1721 |   -0.88 2522 |   -4.05 1936 |  UMass Lowell
2250  Terry Coner Jr.           =  -0.92      371  |   +0.18 1509 |   -1.10 2694 |   -7.01 2199 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Mayar Wol                 =  -0.92      144  |   -1.24 2769 |   +0.32 1284 |   +1.59 1424 |  Seton Hall
2252  De'Vion Lavergne          =  -0.93      289  |   -1.22 2754 |   +0.29 1320 |   -8.59 2350 |  Louisiana
2253  Dalman Alexander          =  -0.93      229  |   -1.39 2847 |   +0.46 1135 |   -8.52 2343 |  Morehead St.
2254  Bastien Rieber            =  -0.93      376  |   +0.03 1649 |   -0.96 2582 |   -5.51 2067 |  Niagara
2255  KJ Martin Jr.             =  -0.93      256  |   -0.26 1948 |   -0.67 2330 |   +2.20 1376 |  San Jose St.
2256  Eli DeLaurier             =  -0.93      168  |   -0.10 1789 |   -0.83 2475 |   -4.82 2000 |  East Carolina
2257  Kevin Gad                 =  -0.93      123  |   +0.17 1511 |   -1.11 2701 |   +0.00 1575 |  Saint Mary's (CA)
2258  Jayden Hastings           =  -0.93      112  |   -0.69 2326 |   -0.24 1881 |   +3.91 1235 |  Cincinnati
2259  Rickey Paulding III       =  -0.94      130  |   -1.03 2608 |   +0.10 1535 |   -7.39 2237 |  Drexel
2260  Nick Coval                =  -0.94      111  |   -1.62 2965 |   +0.68  922 |   +2.54 1345 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Alex Bruskotter           =  -0.94      162  |   -0.99 2582 |   +0.06 1576 |  -14.14 2781 |  Cleveland St.
2262  Dre Kindell               =  -0.94      428  |   +0.33 1344 |   -1.27 2812 |   -1.01 1658 |  Drake
2263  Brandon Hall              =  -0.94      108  |   -0.01 1693 |   -0.93 2553 |   -0.63 1626 |  Duquesne
2264  Lureon Walker             =  -0.94      115  |   -1.18 2729 |   +0.24 1386 |  -13.63 2743 |  Monmouth
2265  Hussain Williams          =  -0.95      309  |   -0.84 2470 |   -0.11 1743 |  -13.87 2755 |  Coppin St.
2266  Joseph Hunter             =  -0.95      142  |   +0.18 1503 |   -1.13 2721 |  -21.38 3073 |  Southern U.
2267  Regimantas Ciunys         =  -0.95      164  |   -1.61 2964 |   +0.66  944 |  -12.99 2703 |  UMBC
2268  Tey Barbour               =  -0.95      320  |   -0.12 1813 |   -0.83 2478 |   -9.94 2481 |  Harvard
2269  Chance Puryear            =  -0.95      319  |   +0.24 1449 |   -1.19 2765 |   -7.76 2285 |  Indiana St.
2270  Chris Komin               =  -0.96      350  |   +0.64 1055 |   -1.60 2979 |  -12.30 2654 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Jordan Briggs             =  -0.96      214  |   -0.65 2289 |   -0.30 1942 |  -15.92 2875 |  Detroit Mercy
2272  Colin Smith               =  -0.96      206  |   -0.81 2448 |   -0.14 1781 |   -6.20 2127 |  Northwestern
2273  Ben Brown                 =  -0.96      190  |   -1.18 2723 |   +0.22 1397 |   +0.42 1540 |  Dartmouth
2274  Kevin Paul Jr.            =  -0.96      203  |   +0.15 1534 |   -1.11 2702 |  -11.55 2601 |  Alabama A&M
2275  Rashaan Mbemba            =  -0.97      217  |   -0.21 1909 |   -0.75 2404 |   -3.32 1861 |  Colorado St.
2276  Kenyon Goodin             =  -0.97      363  |   -0.74 2372 |   -0.23 1870 |   -7.29 2230 |  Bellarmine
2277  Connor Lyons              =  -0.97      120  |   -1.12 2678 |   +0.15 1481 |  -14.02 2769 |  Bryant
2278  Peyton Heiss              =  -0.97      238  |   -0.84 2462 |   -0.13 1773 |   -2.87 1823 |  IU Indy
2279  Kyler D'Augustino         =  -0.97      151  |   -1.09 2658 |   +0.12 1503 |   -1.40 1693 |  Ohio
2280  Osiris Grady              =  -0.97      262  |   -0.62 2267 |   -0.35 1995 |   -8.70 2367 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Brandon Stores Jr.        =  -0.97      300  |   -1.42 2867 |   +0.45 1147 |  -11.71 2615 |  NJIT
2282  Clen David Jacob Moore    =  -0.98      212  |   +0.31 1368 |   -1.29 2821 |   -6.46 2152 |  Merrimack
2283  Jaylan Ouwinga            =  -0.98      377  |   -0.55 2215 |   -0.43 2079 |   -3.48 1879 |  Toledo
2284  Randall Pettus II         =  -0.98      342  |   -0.36 2054 |   -0.62 2273 |   -6.75 2180 |  Elon
2285  Ethan Connery             =  -0.98      261  |   +0.45 1221 |   -1.43 2903 |   -7.82 2294 |  William & Mary
2286  TJ Burch                  =  -0.98      282  |   -1.27 2781 |   +0.29 1323 |   -1.38 1689 |  Utah
2287  Thiago Sucatzky           =  -0.98      355  |   +0.59 1099 |   -1.57 2970 |  -15.49 2855 |  Stetson
2288  Julian Adigun             =  -0.99      108  |   -0.86 2485 |   -0.12 1764 |  -14.52 2810 |  Harvard
2289  Mason Nicholson           =  -0.99      154  |   -0.27 1966 |   -0.71 2365 |   -6.15 2118 |  Georgia St.
2290  Lenni Kunzewitsch         =  -0.99      214  |   +0.91  842 |   -1.90 3092 |   -5.08 2029 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Leon Horner               =  -0.99      314  |   +1.35  553 |   -2.34 3174 |   -5.02 2024 |  Jacksonville St.
2292  Matija Samar              =  -0.99      222  |   +0.17 1514 |   -1.16 2738 |   -0.42 1605 |  Kansas City
2293  John Squire               =  -0.99      331  |   -0.63 2273 |   -0.36 2016 |   -4.98 2020 |  New Hampshire
2294  Anthony Robinson          =  -0.99      286  |   +0.76  950 |   -1.75 3043 |   +3.02 1301 |  Pepperdine
2295  Phillip Tillman           =  -1.00      396  |   -0.89 2508 |   -0.10 1738 |  -16.05 2881 |  ULM
2296  Jordan Brathwaite         =  -1.00      321  |   -1.08 2650 |   +0.09 1547 |   -8.71 2368 |  Yale
2297  Carson Schwieger          =  -1.00      177  |   -0.45 2143 |   -0.55 2199 |   -0.94 1649 |  Tulane
2298  Yuto Yamanouchi-Williams  =  -1.00      166  |   -1.38 2841 |   +0.38 1208 |  -11.83 2630 |  Southern Ind.
2299  Donovan Hunter            =  -1.00      193  |   +0.13 1545 |   -1.13 2722 |  -12.89 2691 |  Southern Ind.
2300  Leif Moeller              =  -1.00      286  |   -0.77 2398 |   -0.23 1877 |   +1.82 1411 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  ArDarius Grayson          =  -1.00      294  |   +0.59 1096 |   -1.59 2978 |  -14.01 2766 |  Weber St.
2302  Oswin Erhunmwunse         =  -1.00      192  |   -0.69 2327 |   -0.31 1947 |   +1.54 1430 |  Creighton
2303  Caleb Zhu                 =  -1.00      136  |   -1.13 2692 |   +0.13 1497 |   -9.27 2415 |  Elon
2304  Perry Smith Jr.           =  -1.01      126  |   -0.96 2554 |   -0.05 1681 |  -12.40 2662 |  Delaware St.
2305  Ace Talbert               =  -1.01      251  |   -0.46 2152 |   -0.54 2193 |  -14.74 2819 |  Gardner-Webb
2306  Jose Roberto Tanchyn      =  -1.01      253  |   -1.80 3034 |   +0.79  819 |   -1.26 1682 |  San Diego
2307  TJ Robinson               =  -1.01      280  |   -0.08 1765 |   -0.93 2557 |   -3.30 1857 |  Longwood
2308  JJ Gray                   =  -1.01      189  |   +0.33 1349 |   -1.34 2846 |  -11.34 2590 |  Long Beach St.
2309  Jack Karasinski           =  -1.01      316  |   -0.02 1699 |   -0.99 2611 |   -3.66 1897 |  Northwestern
2310  Jack Collins              =  -1.01      424  |   -1.48 2896 |   +0.47 1126 |   -9.99 2484 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Alex Kazanecki            =  -1.02      122  |   -0.69 2324 |   -0.33 1971 |   -6.22 2132 |  Delaware
2312  Willan Marie-Anais        =  -1.03      230  |   -0.51 2185 |   -0.52 2169 |   -4.96 2016 |  Abilene Christian
2313  Anthony Isaac Jr.         =  -1.03      260  |   -0.87 2490 |   -0.16 1798 |   -9.41 2427 |  Purdue Fort Wayne
2314  Evan Ramsey               =  -1.03      216  |   -0.35 2048 |   -0.68 2332 |   -7.95 2305 |  Wofford
2315  Gerlouis Tokody           =  -1.03      119  |   -1.81 3035 |   +0.77  830 |  -24.91 3140 |  UMES
2316  Sean Stewart              =  -1.03      125  |   -0.49 2172 |   -0.55 2195 |   +1.89 1408 |  Oregon
2317  Carmelo Adkins            =  -1.03      350  |   -0.13 1830 |   -0.90 2537 |   -0.47 1609 |  Rice
2318  Colby Garland             =  -1.04      308  |   -0.55 2218 |   -0.48 2142 |   -1.94 1742 |  Georgia Tech
2319  Christopher Parker        =  -1.04      208  |   -2.32 3164 |   +1.28  484 |  -10.17 2498 |  South Carolina St.
2320  DeVontes Cobbs            =  -1.04      138  |   -0.40 2094 |   -0.64 2288 |  -14.20 2787 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Mekhi Connor              =  -1.05      276  |   -1.75 3018 |   +0.70  908 |  -15.48 2854 |  UIW
2322  Mathok Majok              =  -1.05      141  |   -0.33 2021 |   -0.72 2371 |   -9.33 2418 |  Charleston So.
2323  Ante Beljan               =  -1.05      150  |   +0.39 1290 |   -1.44 2907 |   -8.44 2335 |  UNC Greensboro
2324  KaiMani Murdock           =  -1.05      173  |   -2.21 3150 |   +1.15  565 |  -11.47 2596 |  Lafayette
2325  Jayden Teat               =  -1.06      265  |   -0.45 2145 |   -0.60 2258 |  -10.68 2545 |  Le Moyne
2326  Kosy Akametu              =  -1.06      138  |   -0.65 2283 |   -0.41 2066 |  -10.42 2521 |  Iona
2327  Jae'Coby Osborne          =  -1.06      299  |   -0.89 2509 |   -0.16 1806 |   -7.87 2297 |  New Mexico St.
2328  Malik Abdullahi           =  -1.06      254  |   -0.74 2365 |   -0.32 1962 |   -4.07 1940 |  Princeton
2329  Ian Smikle                =  -1.06      177  |   +0.10 1572 |   -1.16 2740 |   -9.49 2435 |  UNI
2330  Jonny Jordan Jr.          =  -1.06      387  |   -0.90 2516 |   -0.16 1797 |  -10.03 2485 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Abdou Khadre Kébé         =  -1.06      423  |   -0.98 2574 |   -0.08 1713 |  -10.49 2527 |  Mount St. Mary's
2332  Holden Pierre-Louis       =  -1.06      148  |   -1.12 2685 |   +0.06 1575 |  -15.17 2843 |  Quinnipiac
2333  Deuce Drake               =  -1.06      123  |   +0.35 1323 |   -1.41 2889 |   -5.65 2085 |  Temple
2334  Max Frazier               =  -1.06      321  |   -1.41 2860 |   +0.35 1246 |   -9.47 2433 |  Hampton
2335  Musa Sagnia               =  -1.07      133  |   -0.87 2495 |   -0.19 1836 |   +2.41 1363 |  Virginia Tech
2336  Zavier Fitch              =  -1.07      225  |   -0.49 2174 |   -0.57 2227 |  -11.42 2593 |  UNC Greensboro
2337  Ralfs Rudusans            =  -1.07      126  |   -0.76 2393 |   -0.31 1944 |   -9.80 2463 |  Lehigh
2338  Chuck Hare                =  -1.07      188  |   -0.43 2123 |   -0.64 2297 |  -14.04 2770 |  Holy Cross
2339  Kareem Watson             =  -1.07      252  |   -0.40 2092 |   -0.67 2328 |  -15.06 2838 |  Wagner
2340  Hugo Tidare               =  -1.07      304  |   +0.44 1234 |   -1.51 2937 |   -9.24 2408 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Jack Riley                =  -1.07      312  |   -0.79 2421 |   -0.28 1912 |  -10.56 2534 |  Western Ill.
2342  Robert Davis Jr.          =  -1.07      293  |   +0.54 1141 |   -1.61 2984 |   -8.02 2312 |  Troy
2343  Daylon Dickerson          =  -1.07      278  |   -0.63 2272 |   -0.44 2091 |   -6.96 2196 |  West Florida
2344  Eltramon Smith            =  -1.07      386  |   -0.16 1853 |   -0.91 2540 |   -4.48 1976 |  Ga. Southern
2345  Veniamin Abosi            =  -1.07      197  |   -2.05 3115 |   +0.98  689 |   +0.19 1553 |  UC Davis
2346  Alex Godley               =  -1.07      310  |   +0.01 1667 |   -1.09 2687 |   -7.72 2280 |  West Florida
2347  Will Shortt               =  -1.07      181  |   -0.62 2268 |   -0.45 2105 |   -9.93 2479 |  Northern Ky.
2348  Aaron Womack III          =  -1.08      285  |   -0.70 2339 |   -0.37 2035 |  -15.63 2865 |  Milwaukee
2349  Rich Barron               =  -1.08      151  |   -0.85 2476 |   -0.23 1872 |   -9.35 2422 |  Toledo
2350  Blake Nettles             =  -1.08      202  |   -0.28 1971 |   -0.80 2443 |  -20.56 3054 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Daquan Davis              =  -1.08      395  |   -0.71 2348 |   -0.37 2021 |  -12.68 2680 |  LIU
2352  Isaiah Manning            =  -1.08      222  |   -1.11 2674 |   +0.03 1599 |   -9.55 2443 |  Western Caro.
2353  Brady Shoulders           =  -1.08      410  |   -0.36 2063 |   -0.72 2368 |   -9.58 2445 |  Mercer
2354  Ore Odutayo               =  -1.09      287  |   -1.27 2785 |   +0.18 1438 |   -1.95 1745 |  Iona
2355  Harrison Pickett          =  -1.09      122  |   -1.52 2917 |   +0.43 1164 |  -34.87 3218 |  Ark.-Pine Bluff
2356  Nehemiah Turner           =  -1.09      154  |   -0.72 2354 |   -0.37 2033 |  -16.08 2886 |  Jacksonville
2357  Maxime Carrio             =  -1.09      151  |   -0.63 2271 |   -0.47 2119 |  -13.40 2727 |  East Texas A&M
2358  Davion Cunningham         =  -1.10      119  |   -0.12 1809 |   -0.98 2593 |  -10.62 2542 |  Morehead St.
2359  Jalyke Gaines-Wyatt       =  -1.10      441  |   -0.30 1994 |   -0.79 2436 |   -8.60 2351 |  Southern Miss.
2360  Teshaun Steele            =  -1.10      371  |   -1.30 2799 |   +0.21 1408 |  -10.36 2515 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Jake Blackburn            =  -1.10      149  |   -0.46 2153 |   -0.63 2286 |   -7.33 2234 |  Binghamton
2362  Cameron Williams          =  -1.10      172  |   -0.23 1927 |   -0.87 2511 |   -3.76 1909 |  Kent St.
2363  Louis Bond                =  -1.10      463  |   +0.81  914 |   -1.91 3096 |   -4.76 1993 |  Northeastern
2364  Ryan Curry                =  -1.10      387  |   -0.10 1795 |   -1.00 2625 |   -6.16 2120 |  Army West Point
2365  Jalen Harper              =  -1.11      155  |   -0.09 1780 |   -1.01 2631 |   +2.60 1341 |  Rhode Island
2366  Tony Duckett              =  -1.11      295  |   -0.19 1870 |   -0.92 2548 |   -6.65 2174 |  UC Riverside
2367  Jayson Peterson           =  -1.11      217  |   -1.59 2948 |   +0.48 1112 |  -10.32 2510 |  UTSA
2368  Brenden Moss              =  -1.11      145  |   -0.98 2572 |   -0.13 1768 |   -4.43 1972 |  Kent St.
2369  Noah Amenhauser           =  -1.11      231  |   +0.40 1275 |   -1.51 2936 |   -9.43 2429 |  Long Beach St.
2370  Nate Guerengomba          =  -1.11      226  |   +0.02 1661 |   -1.13 2719 |  -14.31 2797 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Miles Mitchell            =  -1.11      130  |   -1.49 2903 |   +0.38 1207 |  -16.02 2879 |  Norfolk St.
2372  Ross Candelino            =  -1.11      439  |   -0.01 1687 |   -1.10 2700 |   -1.85 1732 |  Fresno St.
2373  Cameron Brown             =  -1.11      162  |   -0.65 2284 |   -0.46 2116 |  -11.69 2611 |  Little Rock
2374  Tyler Thompson            =  -1.11      265  |   -0.85 2479 |   -0.26 1897 |  -11.67 2608 |  Montana
2375  Dani Pounds               =  -1.12      199  |   -1.98 3098 |   +0.86  767 |  -10.99 2573 |  Louisiana
2376  Amar Hot                  =  -1.12      164  |   +0.55 1130 |   -1.68 3013 |  -13.50 2730 |  East Texas A&M
2377  Josh Baldwin              =  -1.12      277  |   -0.10 1782 |   -1.03 2639 |   -7.52 2249 |  William & Mary
2378  Makhai Valentine          =  -1.12      304  |   -1.00 2587 |   -0.12 1762 |   +8.01  857 |  George Mason
2379  Easton Reagan             =  -1.13      246  |   -1.36 2833 |   +0.24 1383 |   -7.96 2306 |  UC Riverside
2380  Thomas Ndong              =  -1.13      134  |   +0.18 1501 |   -1.31 2835 |   +0.02 1569 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Adrian Petkovic           =  -1.13      155  |   -0.77 2401 |   -0.36 2010 |   -3.86 1916 |  Drexel
2382  Truman Claytor IV         =  -1.13      477  |   -1.41 2859 |   +0.28 1345 |   -4.38 1963 |  Ga. Southern
2383  Joshua Skinner            =  -1.13      264  |   -2.43 3175 |   +1.30  476 |  -16.24 2894 |  LIU
2384  Travis Torain             =  -1.13      372  |   +0.42 1263 |   -1.55 2958 |  -11.50 2598 |  FDU
2385  Cameron Love              =  -1.14      142  |   +0.25 1443 |   -1.38 2871 |   -2.76 1811 |  Kansas City
2386  Samuel Hincapie           =  -1.14      352  |   -0.05 1735 |   -1.09 2688 |   -7.09 2206 |  North Dakota
2387  Melakih Cunningham        =  -1.14      253  |   -0.21 1893 |   -0.93 2556 |  -10.92 2566 |  Missouri St.
2388  Leo Beath                 =  -1.15      288  |   +0.15 1527 |   -1.30 2831 |   -7.93 2303 |  UC San Diego
2389  Tyler Kropp               =  -1.15      263  |   -1.88 3057 |   +0.73  880 |   -8.37 2332 |  Washington St.
2390  Miles Goodman             =  -1.15      124  |   -0.21 1902 |   -0.94 2567 |   -9.21 2404 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Ray Adams                 =  -1.16      125  |   -0.24 1933 |   -0.92 2552 |   +2.95 1311 |  Seattle U
2392  Malachi Johnson           =  -1.16      305  |   -0.96 2551 |   -0.20 1846 |  -12.44 2667 |  Idaho St.
2393  Ayomi Odetoyinbo          =  -1.16      112  |   -1.42 2864 |   +0.25 1365 |  -11.82 2628 |  Colgate
2394  ND Okafor                 =  -1.16      162  |   -1.43 2875 |   +0.27 1351 |   +2.94 1312 |  Mississippi St.
2395  Tomas Valentiny           =  -1.16      153  |   -1.69 2992 |   +0.52 1067 |   +1.29 1447 |  Stony Brook
2396  Ousseynou Sambe           =  -1.16      158  |   -0.81 2437 |   -0.36 2000 |   -7.09 2207 |  UT Martin
2397  Kaleb Siler               =  -1.17      206  |   -1.09 2656 |   -0.08 1721 |   -5.83 2098 |  Middle Tenn.
2398  Dylan Faulkner            =  -1.17      369  |   +0.07 1602 |   -1.25 2796 |   -0.90 1644 |  Clemson
2399  Stephen Osei              =  -1.17      125  |   -1.09 2660 |   -0.08 1717 |  -16.64 2918 |  Monmouth
2400  Jaelon Germany            =  -1.17      337  |   -0.86 2483 |   -0.31 1952 |  -11.64 2606 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Landyn Colyer             =  -1.18      218  |   -1.43 2878 |   +0.26 1360 |   -6.21 2128 |  Middle Tenn.
2402  Max Langenfeld            =  -1.18      324  |   -0.16 1854 |   -1.01 2632 |   -4.31 1957 |  Evansville
2403  Seifeldin Hendawy         =  -1.18      337  |   -0.14 1836 |   -1.04 2648 |  -10.59 2539 |  Winthrop
2404  David Wilson              =  -1.18      209  |   -1.36 2825 |   +0.18 1445 |   -9.40 2425 |  SIUE
2405  Justin Burns              =  -1.18      169  |   -1.13 2691 |   -0.05 1686 |   -1.47 1702 |  Drake
2406  Casmir Chavis             =  -1.18      354  |   -1.86 3054 |   +0.68  921 |   -1.02 1661 |  North Texas
2407  Hunter Carter             =  -1.18      187  |   -1.14 2695 |   -0.05 1683 |  -11.31 2586 |  Nicholls
2408  Brandon Hardy             =  -1.19      342  |   -0.23 1926 |   -0.96 2580 |   -6.76 2182 |  Grambling
2409  Mateo Esmeraldo           =  -1.19      491  |   +0.24 1444 |   -1.43 2901 |   -8.80 2374 |  Lipscomb
2410  Franck Emmou              =  -1.19      347  |   -0.19 1879 |   -1.00 2618 |   -2.20 1769 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Miikka Muurinen           =  -1.19      239  |   +0.10 1580 |   -1.29 2827 |   +6.09 1027 |  Arkansas
2412  Kerrington Kiel           =  -1.19      327  |   -0.07 1757 |   -1.13 2714 |   -6.95 2195 |  Troy
2413  Maurice Vassel            =  -1.20      148  |   -1.40 2854 |   +0.19 1424 |  -19.56 3022 |  N.C. Central
2414  Roi Behar                 =  -1.20      333  |   -1.04 2620 |   -0.16 1799 |   -8.65 2361 |  Bryant
2415  Jaden Newell              =  -1.21      138  |   +0.14 1544 |   -1.34 2851 |  -22.38 3097 |  Jacksonville
2416  Lucas Scroggins           =  -1.21      181  |   -0.92 2528 |   -0.29 1925 |   +0.84 1499 |  UIC
2417  Jaylen Peterson           =  -1.21      373  |   -0.66 2303 |   -0.55 2197 |   -9.39 2423 |  Presbyterian
2418  Alex Constanza            =  -1.21      189  |   +0.29 1386 |   -1.50 2931 |   +0.83 1500 |  Pepperdine
2419  Jaylon Johnson            =  -1.21      151  |   -1.36 2832 |   +0.15 1476 |  -12.30 2653 |  UNC Asheville
2420  Lewis Walker              =  -1.21      171  |   +0.62 1074 |   -1.83 3067 |   +0.94 1485 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Omer Mayer                =  -1.21      173  |   -2.07 3120 |   +0.86  773 |   -0.89 1643 |  Purdue
2422  Peter Da Cruz             =  -1.21      180  |   -1.85 3051 |   +0.64  957 |  -10.89 2564 |  Hampton
2423  Jahki Howard              =  -1.21      339  |   +0.62 1071 |   -1.83 3070 |  -14.12 2779 |  LIU
2424  Gage Howard               =  -1.21      144  |   -0.88 2499 |   -0.33 1975 |  -13.94 2760 |  Loyola Maryland
2425  DeAndre Lewis             =  -1.21      171  |   -0.70 2340 |   -0.51 2162 |   -9.57 2444 |  Purdue Fort Wayne
2426  Magnus Entenmann          =  -1.21      368  |   +0.58 1104 |   -1.79 3059 |  -16.34 2900 |  Stetson
2427  Jayden Cooper             =  -1.21      243  |   -1.37 2837 |   +0.16 1470 |   -3.28 1856 |  ETSU
2428  Sebastian Robinson        =  -1.21      226  |   +0.41 1265 |   -1.62 2996 |  -10.40 2518 |  A&M-Corpus Christi
2429  Anthony Finkley           =  -1.22      291  |   -1.02 2601 |   -0.19 1837 |   -7.04 2201 |  La Salle
2430  Hunter Te Ratana          =  -1.22      192  |   -1.08 2646 |   -0.14 1779 |  -18.14 2978 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Kenyon Aguino             =  -1.22      130  |   -1.22 2759 |   +0.00 1624 |  -14.11 2777 |  Montana
2432  Johann Pautsch            =  -1.22      174  |   -0.18 1866 |   -1.05 2657 |  -13.55 2736 |  Southern Ind.
2433  Isaiah Brown              =  -1.22      121  |   +0.18 1498 |   -1.41 2885 |  -14.63 2814 |  North Florida
2434  Ja'Corey Lipkins          =  -1.22      293  |   -1.12 2679 |   -0.11 1748 |   -9.63 2448 |  UNC Asheville
2435  Hayden Wood               =  -1.23      266  |   +0.17 1510 |   -1.40 2880 |  -14.50 2807 |  Jacksonville
2436  Ben Ndour                 =  -1.23      248  |   -2.49 3182 |   +1.26  494 |  -20.54 3053 |  Florida A&M
2437  Treysen Eaglestaff        =  -1.23      201  |   -0.04 1719 |   -1.20 2771 |   -9.42 2428 |  UC San Diego
2438  Carson Smith              =  -1.24      115  |   +0.29 1388 |   -1.53 2944 |  -14.58 2812 |  North Dakota St.
2439  Jaylen Cross              =  -1.24      369  |   -0.19 1871 |   -1.05 2659 |   -5.06 2027 |  Coastal Carolina
2440  Sean Blake                =  -1.24      307  |   -1.33 2807 |   +0.09 1540 |   -9.26 2413 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Ethan Greenberg           =  -1.24      233  |   +0.54 1137 |   -1.79 3054 |   -2.28 1781 |  Air Force
2442  Brandin Cummings          =  -1.24      159  |   -0.02 1697 |   -1.23 2784 |   -5.64 2084 |  Memphis
2443  Gediminas Alisas          =  -1.25      249  |   +0.33 1347 |   -1.58 2973 |   -3.41 1868 |  SFA
2444  Garrett Shoemaker         =  -1.25      310  |   +1.08  729 |   -2.32 3169 |  -12.02 2643 |  Southeastern La.
2445  Casey Jones               =  -1.25      146  |   -0.90 2513 |   -0.35 1996 |   -9.51 2437 |  Washington St.
2446  Samuel Dada               =  -1.25      201  |   +0.18 1500 |   -1.43 2898 |  -10.33 2511 |  Western Caro.
2447  Trey Pettigrew            =  -1.25      170  |   -1.06 2637 |   -0.19 1831 |  -17.85 2965 |  Morgan St.
2448  Jalen Kampen              =  -1.25      214  |   -0.36 2064 |   -0.89 2528 |  -11.34 2589 |  Central Mich.
2449  Deshaun Jackson Jr.       =  -1.26      341  |   -1.19 2739 |   -0.06 1698 |  -10.07 2488 |  South Carolina St.
2450  Jordyn Kee                =  -1.26      172  |   -1.46 2893 |   +0.21 1403 |  -12.12 2646 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Shadrak Lasu              =  -1.26      196  |   -1.37 2838 |   +0.12 1506 |  -11.21 2583 |  Eastern Ky.
2452  JaVar Daniel              =  -1.26      117  |   -0.36 2061 |   -0.89 2532 |  -10.07 2487 |  Tarleton St.
2453  T.J. Caldwell             =  -1.26      257  |   -0.06 1746 |   -1.20 2768 |   -3.12 1846 |  UAB
2454  Hunter Vaughn             =  -1.26      175  |   -1.22 2757 |   -0.04 1673 |   -9.13 2397 |  Western Ill.
2455  Kevin Kearney             =  -1.27      133  |   -0.47 2156 |   -0.80 2438 |  -12.85 2689 |  Manhattan
2456  Kyle Marshall             =  -1.27      120  |   -0.81 2438 |   -0.46 2109 |  -17.35 2947 |  Bucknell
2457  Robert Cowherd            =  -1.27      257  |   -0.54 2212 |   -0.73 2380 |  -17.14 2935 |  ULM
2458  Jael Martin               =  -1.27      242  |   -1.01 2594 |   -0.26 1895 |   -5.37 2057 |  CSUN
2459  Ray Cuevas                =  -1.27      229  |   -2.86 3207 |   +1.58  315 |   -5.28 2047 |  Brown
2460  Chris Morgan              =  -1.27      190  |   -0.78 2409 |   -0.50 2153 |  -10.35 2514 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Gavin Griffiths           =  -1.28      379  |   -0.23 1922 |   -1.05 2660 |   -2.27 1779 |  Temple
2462  Quante Berry              =  -1.28      382  |   +0.58 1103 |   -1.86 3080 |   +0.08 1559 |  Lamar University
2463  Mark Brown                =  -1.28      320  |   -0.01 1689 |   -1.27 2813 |  -10.09 2491 |  Utah Tech
2464  Josh Holloway             =  -1.28      163  |   -0.99 2579 |   -0.29 1931 |   -6.49 2157 |  Memphis
2465  Jace Posey                =  -1.29      361  |   -0.12 1821 |   -1.17 2746 |   -6.50 2159 |  UTRGV
2466  Anthony Parker            =  -1.29      359  |   -1.27 2786 |   -0.02 1653 |   -8.65 2362 |  Delaware St.
2467  Talon Todd                =  -1.29      117  |   +0.29 1387 |   -1.59 2976 |   -9.14 2398 |  Austin Peay
2468  Eric Mejia                =  -1.30      144  |   -0.83 2457 |   -0.47 2124 |   -7.78 2287 |  Fairfield
2469  Mekhi Fitts               =  -1.30      286  |   -1.28 2789 |   -0.02 1650 |   -9.80 2464 |  Grambling
2470  Drew Haffner              =  -1.30      163  |   -0.14 1831 |   -1.16 2742 |   -7.20 2219 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Cameron McNamee           =  -1.30      275  |   +0.38 1295 |   -1.69 3018 |   -3.88 1919 |  Dartmouth
2472  Niko Abusara              =  -1.31      213  |   -0.32 2014 |   -0.99 2599 |   -6.11 2112 |  Dartmouth
2473  Dawson Baker              =  -1.31      110  |   -1.14 2703 |   -0.17 1811 |   +5.41 1098 |  BYU
2474  Daivion Traylor           =  -1.31      239  |   -0.32 2006 |   -0.99 2612 |  -13.08 2710 |  Western Ill.
2475  Omer Suljanovic           =  -1.31      143  |   +0.10 1586 |   -1.41 2882 |   -2.01 1750 |  UC Davis
2476  Arius Alijosius           =  -1.32      295  |   -1.64 2977 |   +0.32 1276 |  -11.65 2607 |  Holy Cross
2477  Kollin Tolbert            =  -1.32      110  |   -0.69 2329 |   -0.63 2276 |  -19.90 3036 |  East Texas A&M
2478  Jinup Dobuol              =  -1.32      144  |   -1.73 3012 |   +0.41 1176 |  -14.40 2802 |  Monmouth
2479  Andre Mills               =  -1.32      252  |   -0.36 2052 |   -0.96 2584 |   +1.10 1467 |  Maryland
2480  Edir Ortiz                =  -1.32      229  |   -0.33 2020 |   -1.00 2621 |  -11.16 2580 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Cooper Kesler             =  -1.33      388  |   -0.29 1985 |   -1.04 2647 |   -8.04 2314 |  Lafayette
2482  Jacob Taylor              =  -1.33      398  |   -1.44 2883 |   +0.12 1513 |   -4.61 1984 |  Charleston So.
2483  Villiam Garcia Adsten     =  -1.33      153  |   -1.82 3041 |   +0.49 1104 |  -13.34 2724 |  Maine
2484  Torrey Brooks Jr          =  -1.33      297  |   -0.67 2313 |   -0.66 2312 |   -9.43 2430 |  Monmouth
2485  RJ Smith                  =  -1.33      180  |   -1.46 2892 |   +0.13 1496 |   -9.64 2449 |  La Salle
2486  Tristan Gross             =  -1.33      349  |   -1.71 3007 |   +0.38 1210 |  -10.08 2490 |  Radford
2487  Binael Basil              =  -1.34      197  |   -1.15 2706 |   -0.19 1832 |  -12.55 2675 |  A&M-Corpus Christi
2488  Duane Thompson            =  -1.34      301  |   -0.70 2336 |   -0.64 2293 |   -9.17 2401 |  Bryant
2489  Cam McDaniels             =  -1.34      241  |   -0.33 2022 |   -1.01 2634 |   +2.31 1373 |  UTEP
2490  Alex Cotton               =  -1.34      262  |   -1.54 2929 |   +0.20 1415 |   -4.52 1979 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Cam Cole                  =  -1.34      306  |   -1.81 3039 |   +0.47 1120 |   -9.92 2475 |  Navy
2492  Babacar Sane              =  -1.35      149  |   -0.14 1837 |   -1.21 2775 |   +3.55 1259 |  St. John's (NY)
2493  Maleek Arington           =  -1.35      242  |   -0.17 1865 |   -1.18 2751 |   +3.69 1249 |  Seattle U
2494  Tanner Cuff               =  -1.35      228  |   -0.70 2338 |   -0.65 2308 |   +0.35 1545 |  Hawaii
2495  PJ Farmer                 =  -1.36      214  |   -0.04 1722 |   -1.32 2843 |  -11.43 2594 |  Southeast Mo. St.
2496  Ebenezer Ogoh             =  -1.36      118  |   -1.04 2613 |   -0.32 1966 |  -24.45 3132 |  UMES
2497  Junseok Yeo               =  -1.36      253  |   -2.08 3125 |   +0.71  896 |   +4.11 1217 |  Seattle U
2498  Dante Kearse              =  -1.37      266  |   -0.00 1682 |   -1.37 2863 |   -8.41 2334 |  Queens (NC)
2499  Chip Brunt                =  -1.37      108  |   -1.36 2824 |   -0.01 1643 |  -23.38 3117 |  Jackson St.
2500  TRE.BLASSINGAME           =  -1.37      239  |   -1.19 2736 |   -0.18 1826 |   -8.02 2310 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Jaquan Johnson            =  -1.37      216  |   -0.88 2501 |   -0.49 2152 |   +6.48  993 |  Iowa St.
2502  Deuce Jones               =  -1.37      351  |   -0.46 2149 |   -0.91 2544 |   -2.48 1796 |  UAB
2503  Justin McCarter           =  -1.39      221  |   -0.49 2176 |   -0.89 2531 |  -10.58 2537 |  Eastern Ky.
2504  Steven Reynolds III       =  -1.39      222  |   -1.14 2697 |   -0.25 1890 |  -10.27 2505 |  California Baptist
2505  SAM.SIMMONS               =  -1.39      134  |   -0.44 2141 |   -0.95 2569 |   -5.59 2077 |  Richmond
2506  Bukky Oboye               =  -1.39      240  |   +0.11 1563 |   -1.50 2930 |   +6.91  953 |  Auburn
2507  Baasil Saunders           =  -1.40      315  |   -1.74 3014 |   +0.34 1251 |  -15.36 2849 |  Coppin St.
2508  Chamberlain Burgess       =  -1.40      244  |   -0.81 2435 |   -0.59 2246 |  -14.58 2813 |  Weber St.
2509  Saxton Simley             =  -1.40      177  |   -1.04 2612 |   -0.36 2017 |   -7.00 2198 |  N.C. A&T
2510  Christian Jones           =  -1.40      371  |   -0.41 2103 |   -1.00 2616 |   -4.53 1980 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Halon Rawlins             =  -1.40      294  |   -0.90 2514 |   -0.51 2159 |   -2.44 1792 |  Fairfield
2512  Kaiden Myers              =  -1.40      136  |   -0.35 2044 |   -1.05 2663 |   -3.96 1928 |  Rice
2513  Zach Matulu               =  -1.40      372  |   -0.34 2035 |   -1.06 2673 |   -9.66 2450 |  UAlbany
2514  Will Lovings-Watts        =  -1.41      358  |   +0.59 1094 |   -2.00 3115 |  -13.97 2764 |  Chicago St.
2515  Samu Adler                =  -1.41      273  |   -1.42 2868 |   +0.01 1616 |   +1.77 1413 |  Butler
2516  Makai Kvamme              =  -1.41      357  |   -0.42 2116 |   -0.99 2613 |  -10.77 2555 |  Western Ill.
2517  Junior Sileu              =  -1.41      106  |   -0.84 2467 |   -0.57 2222 |  -19.66 3027 |  Nicholls
2518  Edouard Benoit            =  -1.41      272  |   -0.24 1936 |   -1.18 2750 |   -7.24 2226 |  Lehigh
2519  Collin Kuhl               =  -1.41      250  |   +0.32 1352 |   -1.74 3037 |  -18.35 2987 |  Stetson
2520  Brock Scholl              =  -1.42      164  |   -1.17 2717 |   -0.26 1893 |  -14.84 2824 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Thomas Duchamp            =  -1.42      245  |   -1.54 2928 |   +0.12 1512 |  -12.94 2695 |  East Texas A&M
2522  Bryce Adams               =  -1.43      132  |   -0.88 2496 |   -0.55 2201 |  -19.53 3021 |  South Carolina St.
2523  Cam Gillus                =  -1.43      460  |   -2.01 3103 |   +0.58 1020 |   -2.15 1764 |  Howard
2524  Jordan Cain               =  -1.43      111  |   -1.91 3071 |   +0.48 1110 |  -13.81 2750 |  Western Ill.
2525  Gabrielius Bubnys         =  -1.43      154  |   -0.03 1713 |   -1.40 2879 |   -8.84 2377 |  UT Martin
2526  Travelle Bryson           =  -1.43      163  |   -0.43 2130 |   -1.00 2617 |  -13.11 2711 |  Western Caro.
2527  N'famara Dabo             =  -1.43      356  |   -1.28 2790 |   -0.15 1790 |   -2.58 1801 |  Brown
2528  Ashton Williamson         =  -1.43      161  |   -1.16 2715 |   -0.27 1908 |  -14.05 2772 |  Purdue Fort Wayne
2529  Kam Martin                =  -1.43      389  |   -0.27 1964 |   -1.16 2737 |   -6.55 2163 |  Denver
2530  Phoenix Gill              =  -1.44      271  |   -1.18 2724 |   -0.26 1896 |   -6.21 2129 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Misha Bednostin           =  -1.44      143  |   -1.62 2970 |   +0.19 1434 |  -14.29 2794 |  Lafayette
2532  Rich Brisco               =  -1.44      326  |   -1.22 2760 |   -0.22 1860 |  -14.94 2829 |  Rider
2533  Mykolaus Ivanauskas       =  -1.45      151  |   -1.16 2716 |   -0.28 1915 |   -5.48 2063 |  NIU
2534  Jamil Miller              =  -1.45      313  |   -0.88 2502 |   -0.57 2224 |  -11.97 2640 |  Eastern Wash.
2535  Yaniel Rivera             =  -1.45      292  |   -1.46 2891 |   +0.01 1622 |   -6.12 2113 |  Abilene Christian
2536  Aidan Braccia             =  -1.46      133  |   -0.89 2510 |   -0.56 2214 |   -5.22 2041 |  San Francisco
2537  Elton Smith               =  -1.46      128  |   -0.81 2446 |   -0.64 2302 |   -8.45 2336 |  ETSU
2538  Jayden Wright             =  -1.46      255  |   -0.74 2363 |   -0.73 2374 |  -16.62 2915 |  Eastern Ill.
2539  Justin Menard             =  -1.47      248  |   -0.66 2301 |   -0.81 2448 |   -2.28 1780 |  Colorado St.
2540  Abdullah Amzil            =  -1.47      199  |   -1.10 2669 |   -0.36 2015 |  -14.45 2804 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Dehrio McCaskill          =  -1.47      241  |   -0.94 2541 |   -0.53 2176 |   -8.49 2339 |  SIUE
2542  Roger Fabrega Urpina      =  -1.47      391  |   +0.00 1679 |   -1.47 2916 |   -1.51 1708 |  Fresno St.
2543  De'Undrae Perteete        =  -1.47      198  |   -1.07 2640 |   -0.40 2055 |   -9.83 2467 |  UC Riverside
2544  Gianni Cobb               =  -1.48      315  |   -1.93 3078 |   +0.45 1139 |   -8.13 2319 |  SIUE
2545  Langston Hackworth        =  -1.48      113  |   -0.65 2293 |   -0.82 2464 |  -15.50 2858 |  Presbyterian
2546  Larry Hughes II           =  -1.48      275  |   -1.67 2984 |   +0.19 1429 |  -10.19 2499 |  Sacramento St.
2547  Ryan Abelman              =  -1.48      331  |   +0.71  998 |   -2.19 3150 |  -13.56 2737 |  Northern Ariz.
2548  Isaiah Campbell-Finch     =  -1.48      206  |   -0.65 2286 |   -0.83 2472 |   -7.72 2281 |  Samford
2549  Chris Lockett Jr.         =  -1.48      384  |   -0.26 1950 |   -1.22 2780 |   -5.86 2102 |  Jacksonville St.
2550  Tom Beattie               =  -1.48      184  |   +0.01 1671 |   -1.49 2926 |   -9.76 2460 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Luke Soden                =  -1.48      304  |   +0.27 1416 |   -1.75 3039 |  -10.95 2568 |  Bucknell
2552  Mohamed Diakite           =  -1.48      421  |   +0.55 1132 |   -2.04 3122 |  -11.69 2610 |  East Texas A&M
2553  Antonio Shannon           =  -1.48      220  |   -0.24 1940 |   -1.24 2792 |   -8.60 2352 |  Grambling
2554  Greyson Uelmen            =  -1.49      385  |   -0.24 1938 |   -1.25 2795 |   -7.60 2265 |  UNI
2555  Trey Perry                =  -1.49      386  |   -0.93 2533 |   -0.56 2207 |   -6.40 2149 |  Coastal Carolina
2556  Rashaad Williams          =  -1.49      275  |   -1.10 2666 |   -0.39 2047 |   -5.38 2058 |  Ga. Southern
2557  Fontaine Williams, Jr.    =  -1.50      332  |   -1.06 2633 |   -0.44 2084 |  -12.72 2682 |  Southeast Mo. St.
2558  Hermann Koffi             =  -1.50      119  |   -0.65 2288 |   -0.85 2486 |   -8.68 2366 |  App State
2559  Iverson King              =  -1.50      179  |   -0.44 2137 |   -1.06 2666 |  -10.71 2549 |  Presbyterian
2560  Xavier Abreu              =  -1.50      276  |   -0.28 1975 |   -1.22 2781 |   -3.41 1867 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Davee Flowers             =  -1.51      166  |   -0.22 1913 |   -1.29 2822 |  -15.61 2863 |  Western Ill.
2562  Malik Johnson             =  -1.51      114  |   -0.48 2163 |   -1.03 2641 |  -17.73 2961 |  Idaho St.
2563  Lyndell Buckingham Jr.    =  -1.51      183  |   -0.28 1976 |   -1.23 2785 |  -20.62 3057 |  Jacksonville
2564  Justin Payne              =  -1.51      109  |   -1.38 2844 |   -0.13 1770 |  -17.95 2968 |  Morehead St.
2565  Reece Robinson            =  -1.51      181  |   +0.01 1672 |   -1.52 2940 |   -5.33 2053 |  North Texas
2566  Leandro Gysel             =  -1.52      308  |   -1.36 2826 |   -0.16 1801 |  -11.81 2626 |  Le Moyne
2567  Cian Medley               =  -1.52      405  |   -1.18 2730 |   -0.34 1978 |   -2.69 1806 |  East Carolina
2568  Yohandry Ortiz            =  -1.52      157  |   -0.28 1978 |   -1.24 2791 |  -19.17 3011 |  LSU New Orleans
2569  Najimi George             =  -1.53      136  |   -0.84 2469 |   -0.68 2341 |  -10.38 2517 |  Samford
2570  Naas Cunningham           =  -1.53      254  |   -0.59 2249 |   -0.94 2562 |   -7.70 2272 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Dylan Anderson            =  -1.53      127  |   -0.75 2386 |   -0.78 2428 |  -21.68 3081 |  Northern Ariz.
2572  Nehemiah Reedus           =  -1.53      136  |   -1.63 2975 |   +0.10 1529 |  -17.99 2970 |  Delaware St.
2573  Kyle Pock                 =  -1.53      110  |   -0.82 2450 |   -0.71 2363 |  -12.29 2652 |  UNI
2574  Brendan Johnson           =  -1.53      506  |   -0.77 2400 |   -0.76 2415 |  -15.44 2852 |  Coppin St.
2575  Jamias Ferere             =  -1.53      220  |   +0.67 1030 |   -2.21 3154 |  -17.18 2937 |  Gardner-Webb
2576  Michael Montano           =  -1.53      148  |   -0.43 2129 |   -1.10 2699 |  -18.28 2983 |  Southern Miss.
2577  Marcus Banks              =  -1.54      312  |   -1.16 2712 |   -0.37 2034 |  -12.01 2642 |  The Citadel
2578  JT Rock                   =  -1.54      112  |   -0.42 2118 |   -1.12 2706 |   -9.20 2403 |  Kansas St.
2579  Mateen Rafiq              =  -1.54      263  |   -0.37 2071 |   -1.16 2744 |   -3.56 1886 |  Cornell
2580  Chris Walker              =  -1.54      329  |   -1.14 2696 |   -0.40 2061 |  -15.05 2837 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Ethan Duncan              =  -1.54      241  |   -0.65 2291 |   -0.89 2530 |   -9.00 2387 |  California Baptist
2582  AJ Abrams                 =  -1.55      292  |   -1.19 2734 |   -0.36 2011 |  -26.03 3158 |  Mississippi Val.
2583  Camaren Sparrow           =  -1.55      409  |   -1.56 2936 |   +0.02 1609 |  -14.85 2825 |  Coppin St.
2584  Mobi Ikegwuruka           =  -1.55      165  |   -0.38 2078 |   -1.17 2747 |  -10.78 2557 |  Troy
2585  Rajan Roberts             =  -1.55      181  |   -0.21 1908 |   -1.34 2849 |   -1.13 1673 |  Valparaiso
2586  Joe Hurlburt              =  -1.56      318  |   -0.01 1690 |   -1.55 2959 |  -12.88 2690 |  The Citadel
2587  Tycen McDaniels           =  -1.56      228  |   -0.77 2404 |   -0.79 2434 |   -9.03 2390 |  UT Arlington
2588  Declan Ryan               =  -1.56      151  |   -0.42 2117 |   -1.14 2730 |  -18.55 2995 |  Holy Cross
2589  Jordan Mathews            =  -1.57      181  |   -1.27 2780 |   -0.30 1936 |  -13.49 2729 |  Saint Peter's
2590  Andre Ngomabie            =  -1.57      162  |   -1.17 2721 |   -0.40 2053 |  -11.90 2634 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Eddie Placer              =  -1.58      306  |   -0.05 1737 |   -1.53 2942 |   -7.58 2262 |  North Florida
2592  Marcus Wilson             =  -1.58      276  |   -0.76 2390 |   -0.82 2467 |  -10.28 2506 |  Sacramento St.
2593  Wyatt Triestman           =  -1.59      154  |   -1.85 3048 |   +0.26 1363 |  -13.25 2718 |  Maine
2594  Antoine Shannon           =  -1.59      152  |   -0.96 2553 |   -0.63 2285 |  -14.44 2803 |  Grambling
2595  Yesan Warren              =  -1.59      157  |   -1.16 2713 |   -0.43 2081 |  -14.75 2820 |  Southern Ind.
2596  Stef van Bussel           =  -1.59      242  |   -1.21 2746 |   -0.39 2043 |   -8.02 2311 |  South Dakota
2597  Gavin Welch               =  -1.59      319  |   -0.55 2213 |   -1.05 2656 |  -17.62 2957 |  Eastern Ill.
2598  Tyrese Lacey              =  -1.59      241  |   -0.36 2049 |   -1.24 2789 |  -10.07 2489 |  Little Rock
2599  Ian Imegwu                =  -1.59      121  |   -0.69 2330 |   -0.90 2536 |   -9.26 2414 |  Cornell
2600  Vasileious Pourlidas      =  -1.60      217  |   +0.77  944 |   -2.36 3175 |   -6.55 2164 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Logan Threatt             =  -1.60      156  |   -0.54 2208 |   -1.06 2668 |  -11.07 2576 |  Denver
2602  Jerry Ashley Jr.          =  -1.60      281  |   -1.23 2762 |   -0.37 2030 |   -9.51 2439 |  Navy
2603  Vinny Sigona              =  -1.60      261  |   -0.68 2316 |   -0.92 2550 |  -18.83 3004 |  Canisius
2604  Noah Collier              =  -1.60      287  |   -0.65 2290 |   -0.95 2571 |   -7.17 2216 |  La Salle
2605  Ryan Tolliver             =  -1.60      206  |   -0.85 2477 |   -0.75 2397 |  -10.69 2548 |  Northern Ky.
2606  Aidan Able                =  -1.60      401  |   -1.37 2836 |   -0.23 1876 |  -11.97 2639 |  UMBC
2607  Bobby Cannon              =  -1.60      214  |   -0.78 2410 |   -0.82 2465 |  -28.20 3178 |  Alcorn
2608  T'Johnn Brown             =  -1.60      149  |   -0.84 2465 |   -0.77 2418 |  -11.91 2636 |  UTRGV
2609  Omer Hamama               =  -1.60      162  |   -0.36 2057 |   -1.24 2794 |  -14.29 2795 |  Eastern Ky.
2610  Christian Barnes          =  -1.61      136  |   -0.84 2471 |   -0.76 2412 |  -18.01 2972 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Isaiah Carroll            =  -1.61      153  |   -1.51 2913 |   -0.10 1733 |   -8.65 2360 |  Penn
2612  Latif Diouf               =  -1.61      255  |   -0.55 2217 |   -1.06 2669 |   -3.63 1894 |  Kent St.
2613  Armonii Benjamin          =  -1.62      106  |   -0.77 2403 |   -0.84 2484 |  -29.84 3192 |  Southern U.
2614  Alfredo Addesa            =  -1.62      109  |   -0.48 2161 |   -1.14 2729 |  -15.60 2861 |  Lehigh
2615  Ryan Bewley               =  -1.62      223  |   -1.11 2673 |   -0.51 2165 |  -17.56 2953 |  LIU
2616  Darryl Simmons II         =  -1.62      111  |   -0.70 2342 |   -0.92 2547 |   -4.97 2019 |  Villanova
2617  Deke Thompson             =  -1.62      356  |   -0.94 2539 |   -0.68 2343 |  -11.69 2609 |  Omaha
2618  Griffin Barrouk           =  -1.62      409  |   +1.01  763 |   -2.64 3207 |   -8.64 2358 |  Sacred Heart
2619  Will Mortimore            =  -1.63      152  |   +0.18 1504 |   -1.81 3061 |   -8.48 2337 |  Col. of Charleston
2620  Rayzhon Bergersen         =  -1.63      172  |   -1.12 2686 |   -0.51 2160 |   +1.12 1463 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Kade Speckman             =  -1.63      139  |   -1.57 2938 |   -0.07 1705 |  -15.82 2872 |  Indiana St.
2622  Rashaad Davis             =  -1.63      295  |   +0.03 1657 |   -1.66 3010 |  -15.09 2840 |  Southern Utah
2623  Clayton Mpiana            =  -1.63      177  |   -0.53 2204 |   -1.10 2697 |  -16.66 2919 |  Montana
2624  Marquintez Dixon          =  -1.64      159  |   -0.90 2519 |   -0.73 2382 |  -21.78 3086 |  Alabama St.
2625  Doyel Cockrill III        =  -1.64      349  |   -1.01 2591 |   -0.63 2281 |  -11.78 2624 |  Nicholls
2626  Joshua Ingram             =  -1.64      304  |   -0.27 1955 |   -1.37 2866 |   -7.82 2293 |  Lehigh
2627  Clarence Payia            =  -1.64      115  |   -0.81 2432 |   -0.83 2474 |  -14.23 2789 |  Green Bay
2628  Yvens Paul                =  -1.64      188  |   -0.66 2297 |   -0.98 2595 |  -14.99 2833 |  Eastern Ky.
2629  Martins Kilups            =  -1.64      150  |   +0.08 1592 |   -1.73 3032 |  -14.39 2801 |  Oral Roberts
2630  Jess Esso Essis           =  -1.65      312  |   -0.82 2454 |   -0.83 2469 |  -11.52 2600 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Daeshun Ruffin            =  -1.65      270  |   -2.04 3108 |   +0.39 1198 |  -25.31 3148 |  Jackson St.
2632  Daniil Glazkov            =  -1.65      113  |   -1.54 2926 |   -0.11 1751 |  -13.90 2756 |  Vermont
2633  Trevor Best               =  -1.65      343  |   -1.08 2652 |   -0.57 2220 |   -3.38 1865 |  East Carolina
2634  Jah'Likai King            =  -1.65      378  |   +0.41 1271 |   -2.06 3128 |   -9.24 2411 |  Little Rock
2635  Sublime Gbiegba           =  -1.65      200  |   -0.20 1882 |   -1.46 2913 |   -8.97 2386 |  Vermont
2636  Brady Kennison            =  -1.65      110  |   -0.35 2046 |   -1.30 2833 |  -16.29 2897 |  Idaho
2637  Damarion Bonds            =  -1.65      215  |   -0.93 2536 |   -0.72 2372 |  -21.00 3065 |  Alabama St.
2638  Darius Carr               =  -1.66      157  |   -1.48 2895 |   -0.18 1819 |  -12.52 2673 |  UTRGV
2639  Amont'e Allen-Johnson     =  -1.66      347  |   -0.26 1954 |   -1.39 2874 |  -10.75 2553 |  USC Upstate
2640  AJ Patterson              =  -1.66      189  |   -0.97 2564 |   -0.69 2346 |   -4.85 2004 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Stephen Williams          =  -1.66      302  |   +0.15 1530 |   -1.81 3062 |   -6.13 2116 |  South Alabama
2642  Mike Evbagharu            =  -1.66      276  |   -0.27 1957 |   -1.40 2877 |  -13.11 2712 |  North Ala.
2643  Jeremiah Hammond          =  -1.66      211  |   +0.16 1519 |   -1.83 3066 |  -13.51 2732 |  Northern Colo.
2644  Jasir Rencher             =  -1.66      118  |   -1.09 2657 |   -0.57 2228 |   -5.63 2083 |  Washington
2645  Kam Wylie                 =  -1.67      164  |   -1.03 2603 |   -0.64 2294 |  -18.18 2980 |  Rider
2646  Zion Stanford             =  -1.67      348  |   -1.14 2700 |   -0.53 2180 |   -1.15 1676 |  Towson
2647  TJ.COPE                   =  -1.67      296  |   -1.46 2890 |   -0.21 1856 |   -7.51 2248 |  Tarleton St.
2648  Charles Barnes            =  -1.67      216  |   -0.72 2356 |   -0.95 2574 |  -11.90 2635 |  UNC Greensboro
2649  Malek Archie              =  -1.67      133  |   -0.99 2584 |   -0.68 2336 |  -20.46 3050 |  Lindenwood
2650  Antoine Almuttar          =  -1.68      311  |   -0.60 2258 |   -1.07 2678 |   -8.59 2349 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Robbie Long III           =  -1.68      218  |   -1.38 2846 |   -0.29 1934 |  -12.32 2656 |  Loyola Maryland
2652  Kyle Grill                =  -1.68      155  |   -2.05 3114 |   +0.37 1215 |   -8.53 2345 |  Bradley
2653  Curtis Stinson Jr.        =  -1.68      282  |   -1.34 2814 |   -0.34 1984 |  -14.51 2809 |  Cleveland St.
2654  Matar Diop                =  -1.69      121  |   -1.04 2614 |   -0.65 2304 |  -20.42 3049 |  Lindenwood
2655  Hunter Caldwell           =  -1.69      230  |   -0.49 2170 |   -1.20 2773 |  -12.70 2681 |  Northern Colo.
2656  Caden Harris              =  -1.69      241  |   -0.83 2459 |   -0.85 2493 |  -13.67 2746 |  North Ala.
2657  Jalik Dunkley             =  -1.69      310  |   -0.88 2503 |   -0.81 2449 |  -13.51 2731 |  Robert Morris
2658  SIMMMARTEN.SAADI          =  -1.69      167  |   -0.06 1744 |   -1.64 3002 |  -11.89 2633 |  Central Ark.
2659  Marcus Eaves              =  -1.70      204  |   +0.55 1134 |   -2.25 3160 |  -14.10 2774 |  Southeast Mo. St.
2660  Spencer Elliott           =  -1.70      149  |   -1.14 2701 |   -0.56 2206 |   -2.04 1751 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Kjay Bradley              =  -1.70      317  |   -1.18 2727 |   -0.52 2172 |   -1.28 1684 |  CSU Bakersfield
2662  Ismail Habib              =  -1.70      438  |   -1.33 2812 |   -0.37 2026 |  -15.81 2871 |  UIW
2663  Bryce Eaton               =  -1.70      313  |   -1.91 3072 |   +0.21 1404 |   -9.31 2417 |  Saint Peter's
2664  D'Andre Harrison          =  -1.70      207  |   -1.02 2597 |   -0.69 2345 |  -15.06 2839 |  Loyola Maryland
2665  Isaiah Alexander          =  -1.71      362  |   -0.74 2362 |   -0.97 2588 |   -6.79 2186 |  West Florida
2666  Parby Kabamba             =  -1.71      143  |   -0.59 2247 |   -1.12 2712 |  -14.11 2778 |  Radford
2667  Justin Redmond            =  -1.71      344  |   -0.53 2203 |   -1.18 2755 |  -12.54 2674 |  West Ga.
2668  Ahmed Nedal Abdelrahman   =  -1.72      194  |   -0.09 1779 |   -1.63 2998 |  -21.88 3088 |  Texas Southern
2669  Malik Olafioye            =  -1.72      162  |   -1.17 2718 |   -0.55 2198 |  -16.35 2901 |  Chicago St.
2670  Nassim Mashhour           =  -1.72      440  |   +0.34 1335 |   -2.06 3126 |  -19.49 3019 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Rokas Zilys               =  -1.72      204  |   -0.29 1982 |   -1.43 2896 |   -7.94 2304 |  VMI
2672  Semaj Carter              =  -1.72      118  |   -1.12 2688 |   -0.60 2254 |  -19.69 3029 |  Montana
2673  Trey Simpson              =  -1.72      151  |   -1.57 2940 |   -0.15 1788 |   -7.97 2307 |  Kennesaw St.
2674  Delyle Williams           =  -1.73      247  |   -0.86 2480 |   -0.87 2508 |  -21.72 3083 |  Jackson St.
2675  Fazl Oshodi               =  -1.73      179  |   -0.65 2285 |   -1.08 2682 |   -4.22 1951 |  Marshall
2676  Miles Klapper             =  -1.73      331  |   +0.05 1627 |   -1.77 3048 |   -7.45 2244 |  Idaho
2677  Robert Hinton             =  -1.73      344  |   -0.70 2334 |   -1.03 2642 |  -11.51 2599 |  Harvard
2678  Cam Estevez               =  -1.73      273  |   -1.70 3004 |   -0.03 1667 |  -19.51 3020 |  Wagner
2679  Joven Dulay               =  -1.73      147  |   -0.44 2140 |   -1.29 2820 |  -15.70 2867 |  Idaho St.
2680  Xander Alarie             =  -1.73      228  |   -1.00 2585 |   -0.73 2377 |   -7.55 2257 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Kaan Onat                 =  -1.73      179  |   -1.26 2776 |   -0.47 2129 |   -7.33 2233 |  UT Martin
2682  Jaden Vance               =  -1.73      161  |   +0.09 1588 |   -1.83 3068 |  -13.61 2742 |  UC San Diego
2683  Camarion Bead             =  -1.74      117  |   -0.97 2565 |   -0.76 2416 |  -16.01 2878 |  Central Ark.
2684  Kyrell Shaw               =  -1.74      161  |   -0.26 1951 |   -1.48 2921 |  -14.14 2782 |  Morehead St.
2685  Tyler Wagner              =  -1.74      233  |   -0.62 2265 |   -1.12 2711 |  -11.83 2629 |  North Dakota
2686  Jalen Calloway            =  -1.74      281  |   -0.43 2126 |   -1.31 2838 |  -16.26 2896 |  Eastern Ill.
2687  Melvin Bell Jr.           =  -1.75      415  |   +0.41 1268 |   -2.16 3148 |   -8.29 2325 |  North Dakota St.
2688  Seth Brown                =  -1.75      315  |   -1.59 2949 |   -0.16 1800 |  -17.56 2954 |  Gardner-Webb
2689  Courtney Wallace          =  -1.75      287  |   -1.35 2819 |   -0.40 2054 |   -9.39 2424 |  Yale
2690  Wilguens Junior Exacte    =  -1.75      386  |   -0.76 2397 |   -0.99 2605 |  -12.45 2668 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Erik Oliver-Bush          =  -1.75      303  |   -2.94 3210 |   +1.19  544 |   -7.54 2252 |  New Hampshire
2692  Jack Smiley               =  -1.76      359  |   -0.47 2157 |   -1.29 2826 |   -4.40 1968 |  Belmont
2693  Kenneth Chime             =  -1.76      344  |   -0.33 2019 |   -1.43 2902 |  -13.59 2740 |  West Ga.
2694  Derek Edmond              =  -1.76      366  |   -1.80 3032 |   +0.04 1590 |  -10.83 2558 |  USC Upstate
2695  Jon Carroll               =  -1.76      382  |   -0.67 2308 |   -1.09 2690 |   -3.10 1843 |  Drake
2696  Redd Thompson Jr.         =  -1.76      436  |   -0.82 2456 |   -0.94 2564 |  -11.74 2620 |  Mount St. Mary's
2697  Trey Moss                 =  -1.77      217  |   +0.24 1452 |   -2.01 3117 |   -9.94 2480 |  La Salle
2698  KHALI.HORTON              =  -1.77      116  |   -0.35 2045 |   -1.42 2892 |  -25.12 3145 |  Morgan St.
2699  Jahni Summers             =  -1.77      355  |   -0.89 2512 |   -0.88 2515 |   -5.62 2081 |  South Dakota
2700  Christian Winborne        =  -1.77      199  |   -0.36 2062 |   -1.41 2887 |  -12.40 2661 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Jordan Blair              =  -1.77      139  |   -2.14 3136 |   +0.37 1224 |  -16.18 2889 |  Missouri St.
2702  Jadin Collins-Roberts     =  -1.78      374  |   -2.06 3118 |   +0.28 1326 |   -8.51 2341 |  Marist
2703  John Awoke                =  -1.78      163  |   -0.30 1991 |   -1.48 2923 |  -13.27 2720 |  Morgan St.
2704  Leroy Kelly IV            =  -1.78      368  |   -1.31 2802 |   -0.47 2127 |   -5.75 2093 |  Tarleton St.
2705  Aidan Losiewicz           =  -1.79      165  |   -0.21 1903 |   -1.58 2974 |  -15.00 2835 |  New Haven
2706  Jaylen Wharton            =  -1.79      140  |   -0.82 2455 |   -0.97 2587 |  -31.05 3198 |  Prairie View
2707  Eli Pippins               =  -1.79      374  |   -1.50 2906 |   -0.29 1933 |  -25.47 3151 |  Mississippi Val.
2708  Jackson Furman            =  -1.79      363  |   -1.06 2635 |   -0.73 2376 |  -12.77 2685 |  Southeastern La.
2709  Chris Tshibola            =  -1.79      281  |   -1.36 2829 |   -0.43 2083 |   -8.57 2347 |  Lehigh
2710  Matthew Hampton           =  -1.79      342  |   -0.98 2569 |   -0.82 2459 |   -0.49 1611 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Nasir Muhammad            =  -1.80      331  |   -1.53 2921 |   -0.27 1905 |   -8.21 2322 |  Delaware St.
2712  Matheo Coffi              =  -1.80      364  |   -1.22 2758 |   -0.58 2233 |  -11.77 2623 |  NJIT
2713  Vasean Allette            =  -1.80      247  |   -0.91 2524 |   -0.89 2533 |  -16.05 2882 |  LIU
2714  Darius Kane               =  -1.81      261  |   -1.26 2777 |   -0.54 2192 |  -19.00 3008 |  N.C. Central
2715  K'Jei Parker              =  -1.81      180  |   -1.52 2916 |   -0.29 1927 |   -9.74 2457 |  Ball St.
2716  Duor Duor                 =  -1.81      236  |   -1.19 2735 |   -0.63 2278 |  -18.65 2998 |  N.C. Central
2717  Sean Griffin              =  -1.82      149  |   -0.75 2376 |   -1.07 2675 |  -14.30 2796 |  Navy
2718  Andrej Acimovic           =  -1.82      219  |   -0.57 2235 |   -1.25 2797 |  -13.68 2747 |  Missouri St.
2719  Max Green                 =  -1.82      296  |   -0.97 2560 |   -0.85 2491 |   -3.73 1907 |  Col. of Charleston
2720  Noah Shelby               =  -1.82      313  |   +0.10 1582 |   -1.92 3098 |   -7.35 2236 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Drew Harris               =  -1.83      319  |   -1.42 2870 |   -0.40 2059 |   -4.27 1954 |  Howard
2722  Andrew Crawford           =  -1.83      275  |   -0.97 2559 |   -0.86 2500 |  -13.42 2728 |  Northern Colo.
2723  Eze Wali                  =  -1.83      286  |   -0.01 1688 |   -1.83 3069 |   -8.85 2378 |  West Florida
2724  Jasteven Walker           =  -1.84      147  |   -2.03 3107 |   +0.19 1418 |  -23.59 3120 |  Alabama St.
2725  Brandon McCreesh          =  -1.84      397  |   -1.69 3000 |   -0.14 1782 |  -17.23 2943 |  UIW
2726  Sadiku Ibine Ayo          =  -1.84      230  |   -0.47 2159 |   -1.37 2865 |   -8.54 2346 |  Iona
2727  Brady Loughlin            =  -1.84      334  |   -1.45 2884 |   -0.40 2051 |   -3.83 1913 |  Brown
2728  Quincy Allen              =  -1.85      347  |   -0.78 2405 |   -1.07 2676 |  -13.38 2726 |  Southeastern La.
2729  Jaden Slaughter           =  -1.85      326  |   -0.57 2233 |   -1.28 2818 |  -10.09 2492 |  Sacred Heart
2730  Taj Bryant                =  -1.85      289  |   -2.97 3211 |   +1.12  593 |  -17.26 2944 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  David Burnett             =  -1.85      321  |   -1.12 2689 |   -0.73 2373 |  -10.83 2559 |  Navy
2732  Zion Wilburn              =  -1.85      153  |   -0.92 2525 |   -0.94 2563 |   -6.87 2189 |  Georgia St.
2733  Fidel Rotta               =  -1.85      260  |   -0.20 1883 |   -1.66 3009 |   -9.25 2412 |  Niagara
2734  Isaiah Dorceus            =  -1.86      180  |   -1.11 2676 |   -0.75 2401 |  -20.02 3039 |  Milwaukee
2735  Ollie Engen               =  -1.86      534  |   -1.30 2797 |   -0.57 2218 |   -8.61 2357 |  UAlbany
2736  Reece Hagy                =  -1.87      105  |   -1.26 2775 |   -0.62 2270 |  -13.03 2705 |  IU Indy
2737  David Simonovic           =  -1.88      226  |   -0.18 1868 |   -1.70 3021 |   -7.53 2250 |  Drexel
2738  Jacob Wassler             =  -1.88      306  |   -0.06 1743 |   -1.82 3064 |   -9.75 2459 |  Bellarmine
2739  Kevin McCarthy            =  -1.88      204  |   -0.01 1694 |   -1.87 3081 |  -15.24 2846 |  Army West Point
2740  Gavin Headings            =  -1.88      144  |   -0.36 2050 |   -1.53 2943 |  -18.34 2986 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Cam Ryans                 =  -1.88      334  |   -1.23 2764 |   -0.65 2309 |   -7.54 2256 |  Austin Peay
2742  Josiah Davis              =  -1.88      325  |   -1.53 2923 |   -0.36 2001 |   -5.78 2094 |  CSUN
2743  Jayden Williams           =  -1.89      349  |   -1.61 2959 |   -0.28 1918 |  -12.59 2678 |  Bucknell
2744  Ben Eisendrath            =  -1.90      308  |   -0.95 2542 |   -0.95 2576 |  -11.70 2612 |  Harvard
2745  Dylan Warlick             =  -1.90      387  |   -0.35 2047 |   -1.54 2954 |  -15.75 2869 |  Weber St.
2746  Finley Sheridan           =  -1.90      112  |   -1.54 2927 |   -0.36 2002 |  -24.63 3137 |  Stetson
2747  Marcus Hall               =  -1.91      421  |   +0.37 1308 |   -2.28 3164 |   -6.12 2114 |  Green Bay
2748  Anastasios Rozakeas       =  -1.91      161  |   -2.10 3132 |   +0.19 1425 |  -16.94 2929 |  Mount St. Mary's
2749  Jordyn Buchanan           =  -1.91      200  |   -1.69 3001 |   -0.22 1867 |   -7.41 2239 |  East Carolina
2750  Dylan Veillette           =  -1.92      118  |   -0.71 2349 |   -1.20 2774 |  -16.47 2909 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Maguire Mitchell          =  -1.92      389  |   -1.81 3037 |   -0.11 1744 |   -8.64 2359 |  Indiana St.
2752  Gio Sanford               =  -1.92      261  |   -1.59 2953 |   -0.32 1963 |  -14.26 2790 |  Southeastern La.
2753  Mason Porter-Brown        =  -1.92      199  |   -1.09 2654 |   -0.83 2473 |   -9.24 2410 |  Fla. Atlantic
2754  Lucius Gibson-Savadel     =  -1.92      323  |   -2.09 3128 |   +0.17 1453 |  -25.27 3146 |  UMES
2755  Devin Brown               =  -1.92      176  |   -2.20 3149 |   +0.28 1332 |  -17.92 2967 |  Alabama A&M
2756  DaJohn Craig              =  -1.92      150  |   -1.19 2738 |   -0.73 2375 |  -12.96 2697 |  Coastal Carolina
2757  Raysean Johnson           =  -1.92      143  |   -1.33 2810 |   -0.59 2243 |  -18.61 2996 |  FDU
2758  Gustav Knudsen            =  -1.92      307  |   -1.69 2998 |   -0.23 1875 |   -0.52 1615 |  San Francisco
2759  Jake Lemelman             =  -1.92      442  |   -0.58 2242 |   -1.34 2850 |  -13.03 2706 |  Mercyhurst
2760  Cam Lowe                  =  -1.92      334  |   +1.43  508 |   -3.36 3232 |   -9.44 2432 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Cole Edelen               =  -1.92      153  |   -1.72 3008 |   -0.20 1850 |   -4.98 2021 |  Fairfield
2762  Cham Okey                 =  -1.92      312  |   -0.13 1828 |   -1.79 3057 |  -14.46 2805 |  LSU New Orleans
2763  Emil Skytta               =  -1.93      155  |   -1.63 2972 |   -0.30 1937 |  -12.10 2645 |  Portland St.
2764  Dan Civello               =  -1.93      170  |   -0.56 2225 |   -1.36 2860 |   -8.93 2385 |  Dartmouth
2765  Ethan Blackmon            =  -1.93      166  |   -1.95 3085 |   +0.02 1610 |   -7.32 2232 |  Louisiana Tech
2766  Cameron Simpson           =  -1.93      165  |   -1.32 2804 |   -0.60 2262 |  -17.41 2949 |  Nicholls
2767  Cameron Wallace           =  -1.93      298  |   -0.21 1910 |   -1.72 3029 |  -11.75 2621 |  Southern Miss.
2768  Ezenwa Nwakamma           =  -1.93      212  |   -0.81 2447 |   -1.12 2705 |  -16.53 2913 |  LSU New Orleans
2769  Aaron Bliss               =  -1.93      124  |   -0.66 2296 |   -1.28 2814 |  -19.70 3031 |  Utah Tech
2770  Cal Furnish               =  -1.94      318  |   -0.81 2444 |   -1.12 2710 |  -10.37 2516 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Ky Pernell                =  -1.95      124  |   -0.40 2091 |   -1.55 2956 |   +0.93 1486 |  Texas St.
2772  Cam Amboree               =  -1.95      219  |   +0.18 1508 |   -2.12 3141 |  -24.96 3142 |  Southern U.
2773  Isaac Ondekane            =  -1.95      262  |   -0.80 2429 |   -1.14 2731 |  -14.48 2806 |  Omaha
2774  Meechie White             =  -1.95      267  |   -0.09 1777 |   -1.86 3078 |  -11.60 2604 |  Indiana St.
2775  Darrion Baker             =  -1.95      219  |   -1.57 2943 |   -0.38 2036 |  -10.77 2556 |  SIUE
2776  Kameron Tinsley           =  -1.95      323  |   -0.60 2257 |   -1.35 2857 |   -3.31 1858 |  IU Indy
2777  Jalyn Patterson           =  -1.95      352  |   -2.19 3145 |   +0.24 1382 |  -12.17 2649 |  USC Upstate
2778  Malachi Brown             =  -1.96      268  |   -1.42 2866 |   -0.54 2183 |  -11.95 2638 |  Western Caro.
2779  James Evans Jr.           =  -1.96      112  |   -2.21 3151 |   +0.25 1372 |  -18.94 3006 |  UC Riverside
2780  Kevin Stubblefield Jr     =  -1.96      251  |   -2.24 3156 |   +0.28 1334 |  -12.92 2693 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  JaJuan Nicholls           =  -1.97      219  |   -1.39 2848 |   -0.58 2235 |  -15.33 2847 |  Southern Utah
2782  David Jevtic              =  -1.97      338  |   -0.21 1905 |   -1.76 3044 |  -13.30 2723 |  FDU
2783  Sidi Gueye                =  -1.97      198  |   -0.12 1818 |   -1.85 3075 |   -4.72 1991 |  Santa Clara
2784  Josh Pickett              =  -1.98      284  |   -2.21 3152 |   +0.23 1390 |  -15.74 2868 |  LIU
2785  Terrence Hampton Jr.      =  -1.98      201  |   -1.06 2636 |   -0.92 2545 |  -22.92 3111 |  Alabama St.
2786  Hunter Adam               =  -1.98      446  |   -0.38 2073 |   -1.60 2982 |   -7.20 2220 |  Portland
2787  Adam Boyd                 =  -1.99      313  |   -1.67 2983 |   -0.32 1967 |   -2.29 1784 |  Louisiana Tech
2788  Dionte Neal               =  -1.99      328  |   -0.36 2055 |   -1.63 3001 |  -11.24 2584 |  UNC Greensboro
2789  Ty Bevins                 =  -1.99      327  |   -0.32 2004 |   -1.68 3014 |  -16.29 2898 |  Rider
2790  Jacob Huggins             =  -1.99      224  |   -0.87 2487 |   -1.13 2715 |   -7.55 2258 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Petar Ivancic             =  -1.99      143  |   -1.50 2908 |   -0.49 2151 |   -6.47 2154 |  CSU Bakersfield
2792  KJ Garris Jr              =  -2.00      278  |   -0.31 2003 |   -1.68 3017 |  -16.82 2926 |  Robert Morris
2793  Kedrick Osby              =  -2.00      336  |   -1.10 2670 |   -0.89 2534 |  -14.80 2823 |  LSU New Orleans
2794  Max Gaspa                 =  -2.00      264  |   -0.87 2488 |   -1.13 2723 |   -7.88 2298 |  Bradley
2795  Isaac Johnson             =  -2.00      163  |   -1.36 2827 |   -0.64 2299 |   -9.55 2442 |  Manhattan
2796  Ace Flagg                 =  -2.00      396  |   -1.62 2966 |   -0.39 2044 |  -10.91 2565 |  Maine
2797  Nathan Amoran             =  -2.00      270  |   -1.61 2961 |   -0.40 2052 |  -15.01 2836 |  Idaho St.
2798  Luke Hunger               =  -2.01      220  |   +0.06 1611 |   -2.06 3130 |   +0.84 1498 |  Boston College
2799  Tanner Thomas             =  -2.01      307  |   -1.41 2861 |   -0.60 2255 |  -10.54 2530 |  Hofstra
2800  U-Mier Graham             =  -2.01      414  |   -1.57 2939 |   -0.44 2090 |  -10.73 2551 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Tsvet Sotirov             =  -2.02      117  |   -0.90 2518 |   -1.12 2707 |  -14.02 2768 |  Ga. Southern
2802  Parrish Edmond, Jr.       =  -2.02      222  |   +0.12 1553 |   -2.14 3144 |   -4.88 2007 |  Siena
2803  Greg Grays Jr.            =  -2.03      133  |   -0.97 2556 |   -1.06 2670 |  -21.75 3085 |  Detroit Mercy
2804  Jaxon Olvera              =  -2.03      414  |   -1.39 2851 |   -0.64 2298 |   -7.43 2242 |  Portland
2805  Andrija Radojevic         =  -2.03      137  |   -0.49 2173 |   -1.54 2955 |  -17.22 2942 |  North Dakota
2806  Keon Mitchell             =  -2.04      172  |   -1.60 2956 |   -0.44 2093 |  -22.32 3096 |  Norfolk St.
2807  Austin Ball               =  -2.04      231  |   -1.68 2990 |   -0.36 2012 |  -12.99 2702 |  Eastern Ky.
2808  Trevion LaBeaux           =  -2.05      199  |   +0.17 1515 |   -2.21 3155 |   -5.69 2091 |  Western Ky.
2809  Xinyi Li                  =  -2.05      153  |   -1.50 2909 |   -0.54 2194 |  -23.78 3123 |  LIU
2810  Tim Walker                =  -2.05      251  |   -1.89 3065 |   -0.16 1796 |  -13.85 2752 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Clayton Everett, Jr       =  -2.05      169  |   -1.90 3069 |   -0.15 1783 |  -17.73 2962 |  South Carolina St.
2812  Mike Loughnane            =  -2.05      418  |   -0.56 2222 |   -1.49 2928 |   -6.38 2144 |  Northeastern
2813  DJ Davis                  =  -2.05      173  |   -0.93 2531 |   -1.13 2713 |  -27.09 3170 |  Jackson St.
2814  All Wright                =  -2.06      350  |   -0.78 2413 |   -1.28 2817 |   -3.46 1875 |  LMU (CA)
2815  Nedas Cholevinskas        =  -2.06      112  |   -1.21 2749 |   -0.85 2488 |  -18.43 2992 |  Quinnipiac
2816  Jaylen Robinson           =  -2.07      335  |   -0.81 2440 |   -1.26 2802 |   -9.19 2402 |  Sacred Heart
2817  Abdou Yadd                =  -2.07      267  |   -0.66 2294 |   -1.41 2890 |  -13.05 2707 |  Sacred Heart
2818  Macarhy Morris            =  -2.07      366  |   -0.85 2478 |   -1.22 2778 |  -14.54 2811 |  Idaho St.
2819  Justin Jones              =  -2.07      299  |   -1.65 2981 |   -0.42 2076 |  -18.30 2984 |  Norfolk St.
2820  Desmond Williams          =  -2.08      114  |   -1.40 2857 |   -0.68 2334 |  -13.57 2739 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Ty Tabales                =  -2.08      269  |   -0.52 2191 |   -1.56 2966 |  -11.33 2587 |  Bryant
2822  Kaden Brown               =  -2.08      300  |   -1.97 3097 |   -0.11 1755 |  -12.78 2687 |  Southern Ind.
2823  Landren Blocker           =  -2.08      165  |   -1.49 2900 |   -0.60 2253 |  -19.69 3030 |  Southeast Mo. St.
2824  Christian Thompson        =  -2.09      161  |   -1.82 3040 |   -0.27 1906 |  -17.19 2938 |  Missouri St.
2825  Tamaje Izuagbe            =  -2.09      165  |   -0.20 1890 |   -1.88 3086 |  -12.41 2663 |  Purdue Fort Wayne
2826  Andre Wright Jr.          =  -2.09      427  |   -0.74 2371 |   -1.35 2855 |   -7.80 2291 |  Campbell
2827  David Simon               =  -2.09      157  |   -1.16 2711 |   -0.94 2561 |  -19.47 3018 |  West Ga.
2828  Kyle Morgan               =  -2.09      250  |   -0.88 2500 |   -1.22 2779 |  -13.92 2757 |  Winthrop
2829  Michael Eley              =  -2.09      300  |   -1.11 2671 |   -0.99 2604 |  -26.91 3168 |  Prairie View
2830  Je'kel Cotton             =  -2.10      126  |   +0.06 1613 |   -2.15 3147 |  -22.74 3105 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Jon Mani                  =  -2.10      286  |   -2.00 3101 |   -0.10 1740 |  -12.43 2665 |  UNC Greensboro
2832  Victor Vanderstraeten     =  -2.10      445  |   -1.13 2690 |   -0.98 2592 |  -12.50 2670 |  NJIT
2833  Diego Roman               =  -2.11      237  |   -1.63 2974 |   -0.48 2133 |   -8.83 2376 |  South Alabama
2834  Truman Byrne              =  -2.11      300  |   -0.72 2353 |   -1.39 2872 |  -14.65 2815 |  Lipscomb
2835  Daniel Johnson            =  -2.11      342  |   -0.50 2182 |   -1.61 2983 |  -17.58 2955 |  Bethune-Cookman
2836  Justin Hinds              =  -2.12      181  |   -1.07 2638 |   -1.06 2665 |   -5.31 2050 |  Air Force
2837  Emmett Marquardt          =  -2.12      309  |   -1.37 2839 |   -0.75 2396 |  -13.12 2714 |  Eastern Wash.
2838  Jasiah Cannady            =  -2.12      327  |   -1.68 2991 |   -0.44 2089 |   -6.74 2179 |  UMass Lowell
2839  Luke Jungers              =  -2.13      299  |   -1.51 2910 |   -0.63 2277 |   -7.10 2208 |  Iona
2840  William Kassi             =  -2.14      176  |   -0.37 2069 |   -1.76 3045 |  -25.74 3154 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Darren Williams           =  -2.14      286  |   -1.69 2995 |   -0.45 2101 |   -6.76 2184 |  FGCU
2842  Derrian Ford              =  -2.14      394  |   -0.08 1772 |   -2.06 3127 |   -3.70 1902 |  Temple
2843  Dom Clay                  =  -2.15      221  |   -1.96 3096 |   -0.18 1822 |  -13.94 2761 |  Lindenwood
2844  Niko Bundalo              =  -2.15      195  |   -0.89 2506 |   -1.26 2800 |  -12.96 2698 |  UT Arlington
2845  Alex Chaikin              =  -2.15      188  |   +0.51 1164 |   -2.65 3209 |  -13.92 2759 |  UC San Diego
2846  Ahmad Torrence            =  -2.15      135  |   -1.61 2960 |   -0.54 2189 |  -21.95 3090 |  Norfolk St.
2847  Ace Meeks                 =  -2.15      191  |   -1.85 3052 |   -0.29 1935 |   -2.11 1758 |  James Madison
2848  Kaden Rickard             =  -2.15      157  |   -1.10 2665 |   -1.05 2662 |   -5.28 2048 |  Kennesaw St.
2849  Cayden Ward               =  -2.15      209  |   +0.22 1468 |   -2.37 3176 |  -17.20 2940 |  Cal Poly
2850  Rontavious Blackshear     =  -2.15      151  |   -1.28 2787 |   -0.88 2516 |  -15.10 2841 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Jacob Daniels             =  -2.16      341  |   -0.70 2333 |   -1.46 2914 |   -8.14 2320 |  Wofford
2852  Mark Lavrenov             =  -2.16      241  |   -1.96 3094 |   -0.19 1838 |  -12.10 2644 |  New Mexico St.
2853  Josh Dixon                =  -2.16      230  |   +0.38 1300 |   -2.54 3201 |   -8.41 2333 |  Ga. Southern
2854  Sayed Sayed               =  -2.16      142  |   -2.59 3192 |   +0.42 1168 |  -24.51 3136 |  Texas Southern
2855  Xander Wedlow             =  -2.16      167  |   -1.58 2947 |   -0.58 2236 |  -23.60 3121 |  Texas Southern
2856  Myles Parker              =  -2.17      177  |   -1.59 2952 |   -0.57 2226 |  -11.71 2614 |  Marist
2857  Collin Tanner             =  -2.17      134  |   -1.18 2731 |   -0.99 2609 |   -7.70 2274 |  Richmond
2858  Quaran McPherson          =  -2.17      182  |   -1.20 2742 |   -0.97 2589 |  -18.90 3005 |  ULM
2859  Wyatt Nausadis            =  -2.17      263  |   -1.69 2997 |   -0.49 2146 |   -8.52 2342 |  American
2860  Dywane Chess              =  -2.18      366  |   -1.43 2877 |   -0.74 2390 |   -9.93 2477 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Isaiah Griffin            =  -2.18      350  |   -1.14 2698 |   -1.05 2655 |  -23.31 3115 |  UMES
2862  Jayden Joseph             =  -2.19      174  |   -1.78 3027 |   -0.41 2067 |  -25.05 3144 |  Florida A&M
2863  Nasir Mann                =  -2.20      549  |   +0.50 1174 |   -2.69 3213 |   -5.85 2100 |  Queens (NC)
2864  Elijah Kelly              =  -2.20      205  |   -2.15 3140 |   -0.04 1679 |   -8.86 2380 |  Longwood
2865  Tyler Mrus                =  -2.20      321  |   -0.69 2323 |   -1.51 2934 |  -13.30 2722 |  The Citadel
2866  Jean Paul Ndong           =  -2.20      141  |   -0.86 2482 |   -1.34 2854 |  -20.36 3048 |  UMBC
2867  Akira Jacobs              =  -2.21      234  |   -0.67 2312 |   -1.54 2949 |   -1.79 1728 |  Fordham
2868  Daye Kaba                 =  -2.21      126  |   -0.80 2427 |   -1.41 2886 |  -18.13 2977 |  Wagner
2869  Danilo Jovanovich         =  -2.21      371  |   +0.29 1393 |   -2.50 3193 |  -15.99 2877 |  Milwaukee
2870  Corey Caulker             =  -2.21      292  |   -0.41 2110 |   -1.80 3060 |   -4.21 1950 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Kayden Fish               =  -2.21      162  |   -0.82 2451 |   -1.39 2873 |  -10.47 2525 |  Belmont
2872  Chandler Thomas           =  -2.22      118  |   -0.64 2280 |   -1.57 2971 |  -26.71 3167 |  N.C. Central
2873  Tre Norman                =  -2.22      356  |   -0.95 2547 |   -1.27 2804 |  -17.45 2950 |  Milwaukee
2874  Miles Rose                =  -2.22      250  |   +0.97  798 |   -3.18 3229 |  -10.96 2571 |  UAlbany
2875  KJ Greene                 =  -2.23      432  |   -0.79 2419 |   -1.44 2906 |   -2.46 1795 |  Tulane
2876  Ziyade Ndancky            =  -2.23      225  |   -0.78 2416 |   -1.45 2909 |  -19.07 3010 |  ULM
2877  Mason Blackwood           =  -2.24      186  |   -0.91 2522 |   -1.33 2844 |   -4.03 1932 |  St. Bonaventure
2878  Darrae Goodwin            =  -2.24      383  |   -1.39 2850 |   -0.85 2490 |  -18.72 2999 |  UIW
2879  Dylan Rowe                =  -2.24      194  |   -0.81 2443 |   -1.43 2895 |  -14.99 2834 |  Missouri St.
2880  Anthony Breland           =  -2.24      212  |   -1.08 2647 |   -1.16 2741 |  -16.99 2931 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Iker Garmendia            =  -2.24      176  |   -1.52 2919 |   -0.72 2370 |  -13.12 2713 |  Elon
2882  Mason Abittan             =  -2.25      295  |   -0.55 2219 |   -1.69 3020 |  -15.50 2857 |  Weber St.
2883  Mike Williams             =  -2.25      389  |   -2.27 3160 |   +0.02 1611 |  -24.77 3139 |  Jackson St.
2884  Zoumana Traore            =  -2.25      303  |   -3.27 3223 |   +1.01  660 |  -13.53 2734 |  New Haven
2885  Atuka Bakhtadze           =  -2.25      206  |   -0.85 2474 |   -1.41 2884 |   -7.23 2225 |  Kansas City
2886  Bo Aldridge               =  -2.26      360  |   +0.25 1432 |   -2.51 3196 |  -13.83 2751 |  East Texas A&M
2887  Cristian Sanon            =  -2.26      359  |   -0.84 2464 |   -1.42 2893 |  -18.40 2989 |  N.C. Central
2888  Qadir Martin              =  -2.26      186  |   -0.64 2282 |   -1.62 2992 |   -8.79 2373 |  Fairfield
2889  Damone King               =  -2.26      271  |   -0.90 2515 |   -1.36 2859 |  -12.39 2660 |  Eastern Ky.
2890  Josh Ibukunoluwa          =  -2.26      163  |   -1.58 2945 |   -0.68 2337 |  -13.06 2708 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Zion Pipkin               =  -2.27      250  |   -1.57 2941 |   -0.69 2353 |  -10.86 2563 |  Sam Houston
2892  JJ Starling               =  -2.27      352  |   -1.82 3042 |   -0.45 2098 |   -8.61 2355 |  Buffalo
2893  Aleksa Ristic             =  -2.27      197  |   -0.72 2350 |   -1.56 2961 |  -10.47 2526 |  Belmont
2894  Justyn Fernandez          =  -2.27      243  |   -1.44 2882 |   -0.83 2477 |   -5.58 2075 |  UAB
2895  Tameron Ferguson          =  -2.27      392  |   -0.06 1751 |   -2.21 3153 |   +3.12 1297 |  Arkansas St.
2896  Deshawn Jean-Charles      =  -2.27      258  |   -1.10 2664 |   -1.17 2749 |  -19.41 3016 |  LIU
2897  Shay Stephens             =  -2.28      255  |   -0.91 2521 |   -1.37 2868 |  -15.34 2848 |  Western Ill.
2898  Coen Collier              =  -2.28      187  |   -2.51 3184 |   +0.23 1393 |  -15.66 2866 |  USC Upstate
2899  Mambourou Mara            =  -2.28      242  |   -0.55 2214 |   -1.74 3035 |   -4.69 1990 |  Houston Christian
2900  Justas Stonkus            =  -2.29      297  |   -0.34 2031 |   -1.95 3107 |   -9.86 2470 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Christian Valarezo        =  -2.29      233  |   -0.53 2205 |   -1.75 3042 |  -11.39 2592 |  West Florida
2902  Jack Sullivan             =  -2.29      278  |   -0.77 2399 |   -1.52 2941 |  -11.87 2631 |  Yale
2903  Logan Rodriguez           =  -2.29      116  |   -3.00 3213 |   +0.71  899 |  -23.26 3114 |  Marist
2904  Tyler Ringgold            =  -2.30      312  |   +0.11 1564 |   -2.40 3179 |   -4.39 1964 |  Tulane
2905  Josh Smith                =  -2.30      165  |   -0.68 2319 |   -1.61 2989 |   -3.82 1911 |  Duquesne
2906  Stephaun Walker           =  -2.30      287  |   -1.36 2828 |   -0.94 2565 |  -13.29 2721 |  Alabama A&M
2907  Will Fowler               =  -2.30      185  |   -1.94 3084 |   -0.35 1998 |  -20.72 3059 |  Canisius
2908  Caleb Crawford            =  -2.30      219  |   -0.78 2417 |   -1.52 2939 |  -12.97 2700 |  Maine
2909  Eddrin Bronson            =  -2.30      266  |   -1.43 2872 |   -0.88 2514 |  -13.35 2725 |  The Citadel
2910  Keith McKnight            =  -2.31      408  |   -0.58 2243 |   -1.73 3033 |  -11.34 2588 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Cameron Johnson           =  -2.31      282  |   -2.35 3172 |   +0.04 1587 |  -16.06 2883 |  Mercyhurst
2912  Raphel Laurent            =  -2.32      306  |   -1.13 2694 |   -1.18 2753 |  -12.15 2648 |  Central Conn. St.
2913  Jalen StClair             =  -2.32      160  |   -1.92 3074 |   -0.40 2060 |  -13.74 2748 |  Delaware St.
2914  Jayden Thomas             =  -2.32      200  |   -0.95 2544 |   -1.37 2869 |  -20.11 3042 |  UIW
2915  Damien King               =  -2.32      219  |   -2.06 3117 |   -0.26 1899 |  -17.15 2936 |  Le Moyne
2916  Marsai Mason              =  -2.32      259  |   -2.32 3166 |   -0.01 1635 |  -13.60 2741 |  Lindenwood
2917  AJ Dixon                  =  -2.33      113  |   -1.04 2621 |   -1.28 2819 |  -16.62 2916 |  Utah Valley
2918  Vophcy Prophete           =  -2.34      233  |   -0.67 2309 |   -1.67 3011 |  -18.00 2971 |  FDU
2919  Sean Van Dorn Jr.         =  -2.34      171  |   +0.08 1598 |   -2.41 3181 |  -28.70 3182 |  Southern U.
2920  Nick Richart              =  -2.34      146  |   -0.73 2360 |   -1.61 2986 |  -14.50 2808 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Jonas Zilinskas           =  -2.34      155  |   -0.51 2186 |   -1.84 3072 |  -16.47 2910 |  California Baptist
2922  Armani Mighty             =  -2.35      110  |   -2.04 3110 |   -0.31 1946 |   -1.08 1668 |  Pittsburgh
2923  Chase Dawson              =  -2.35      371  |   -0.31 2001 |   -2.04 3123 |   -9.52 2441 |  Morehead St.
2924  Isaiah Coleman            =  -2.36      204  |   -0.36 2053 |   -2.00 3116 |  -12.92 2694 |  UTSA
2925  Riley Parker              =  -2.36      392  |   -1.70 3003 |   -0.66 2316 |   -8.67 2364 |  Portland
2926  Andrew Austin             =  -2.36      114  |   -1.76 3024 |   -0.59 2249 |  -26.43 3161 |  Eastern Ill.
2927  Michael Parrotta          =  -2.36      179  |   -1.60 2958 |   -0.76 2409 |  -16.98 2930 |  Quinnipiac
2928  Mazi Mosley               =  -2.36      373  |   -1.48 2898 |   -0.88 2517 |   -3.93 1925 |  LMU (CA)
2929  Michael Collins           =  -2.36      230  |   -0.78 2406 |   -1.59 2975 |   -6.21 2130 |  Lamar University
2930  Drey Carter               =  -2.36      265  |   -0.04 1725 |   -2.32 3168 |  -14.78 2821 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Samuele Miccoli           =  -2.37      381  |   -1.32 2805 |   -1.05 2658 |   -7.23 2224 |  Niagara
2932  Trey Brown                =  -2.37      292  |   -2.43 3176 |   +0.06 1572 |  -20.27 3045 |  N.C. Central
2933  Rocco Lamuno              =  -2.37      351  |   -1.57 2942 |   -0.80 2441 |  -13.00 2704 |  Bucknell
2934  Ty Francis                =  -2.38      343  |   -2.47 3180 |   +0.09 1546 |  -12.37 2658 |  Le Moyne
2935  Jaxson Whitaker           =  -2.38      318  |   +0.19 1489 |   -2.57 3205 |  -13.66 2745 |  Central Mich.
2936  Danny Young               =  -2.38      233  |   -1.92 3076 |   -0.46 2110 |  -14.99 2831 |  New Haven
2937  Nasir Whitlock            =  -2.40      288  |   -0.85 2473 |   -1.55 2960 |   -3.32 1860 |  Georgia Tech
2938  Jordan Skyers             =  -2.40      448  |   -0.66 2306 |   -1.74 3036 |  -16.15 2888 |  Norfolk St.
2939  Khayri Dunn               =  -2.40      229  |   -0.02 1701 |   -2.38 3177 |  -16.06 2884 |  UNC Asheville
2940  Jayden Moore              =  -2.41      260  |   -1.25 2772 |   -1.16 2739 |  -12.43 2666 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Sean Morgan               =  -2.41      218  |   -0.32 2010 |   -2.09 3134 |  -20.87 3063 |  Stetson
2942  Cahmai Crosby             =  -2.42      346  |   -1.48 2897 |   -0.93 2558 |  -14.31 2798 |  Omaha
2943  Bahsil Laster             =  -2.42      427  |   -1.15 2704 |   -1.27 2809 |  -16.37 2903 |  Norfolk St.
2944  Favour Aire               =  -2.42      112  |   -1.89 3064 |   -0.53 2177 |  -29.60 3188 |  Coppin St.
2945  Noah Limol                =  -2.42      158  |   -1.38 2840 |   -1.04 2651 |  -18.74 3000 |  Mount St. Mary's
2946  Bobby Montgomery Jr.      =  -2.42      254  |   -2.74 3202 |   +0.32 1282 |  -10.22 2501 |  Binghamton
2947  Keith Richard             =  -2.42      400  |   -1.95 3086 |   -0.48 2132 |  -16.91 2928 |  Morgan St.
2948  Manning Shareef           =  -2.42      179  |   -1.11 2675 |   -1.31 2839 |  -17.35 2948 |  Northern Colo.
2949  Devon Malcolm             =  -2.43      140  |   -3.33 3227 |   +0.90  745 |  -14.92 2828 |  UC Riverside
2950  Arman Madi                =  -2.43      164  |   -1.89 3062 |   -0.55 2196 |  -15.82 2873 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Evan Morton               =  -2.43      281  |   -0.72 2355 |   -1.71 3027 |  -14.67 2817 |  UMBC
2952  Adam Tokpah               =  -2.43      220  |   -2.24 3155 |   -0.20 1843 |  -31.43 3202 |  Alcorn
2953  Daniel Ntambwe            =  -2.43      201  |   -1.45 2886 |   -0.99 2600 |  -19.01 3009 |  Eastern Ill.
2954  Jaiden Feroah             =  -2.44      359  |   -1.83 3043 |   -0.61 2266 |  -15.57 2860 |  Southern Utah
2955  Warren Marshall IV        =  -2.44      324  |   -0.72 2357 |   -1.72 3030 |  -20.75 3060 |  Oakland
2956  Nas Hart                  =  -2.44      281  |   -1.88 3058 |   -0.56 2215 |  -12.26 2651 |  Quinnipiac
2957  JR Bartelus               =  -2.44      226  |   -2.09 3129 |   -0.35 1992 |  -15.23 2845 |  North Florida
2958  Ja'Caiden Cone            =  -2.45      128  |   -0.95 2543 |   -1.50 2929 |  -18.23 2981 |  South Carolina St.
2959  Devon Arlington           =  -2.46      324  |   -3.24 3220 |   +0.78  827 |  -13.23 2717 |  Stonehill
2960  Tuscan Onuoha             =  -2.46      113  |   -1.84 3044 |   -0.62 2275 |  -32.58 3208 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Luke Kearney              =  -2.46      184  |   -0.56 2231 |   -1.90 3090 |  -15.49 2856 |  Portland St.
2962  Spence Sims               =  -2.47      387  |   -0.21 1896 |   -2.26 3162 |  -11.37 2591 |  Winthrop
2963  Jeromy Davis              =  -2.47      288  |   -0.68 2320 |   -1.78 3052 |   -9.09 2394 |  Ga. Southern
2964  Julius Gizzi              =  -2.47      183  |   -1.18 2725 |   -1.29 2823 |  -16.40 2906 |  Bellarmine
2965  Brett Wright              =  -2.47      210  |   -0.53 2201 |   -1.94 3104 |  -12.97 2701 |  Long Beach St.
2966  Christian Matos           =  -2.47      149  |   -0.93 2534 |   -1.54 2950 |   -9.72 2454 |  Chattanooga
2967  Tybo Bailey               =  -2.47      197  |   -1.35 2818 |   -1.12 2708 |  -16.67 2920 |  Southeastern La.
2968  Elijah Crispin            =  -2.47      132  |   -2.44 3177 |   -0.03 1670 |  -22.56 3102 |  Bryant
2969  Eddie Cooke III           =  -2.48      245  |   -3.49 3232 |   +1.00  673 |  -17.56 2952 |  Robert Morris
2970  Josh Scott                =  -2.49      290  |   -1.60 2957 |   -0.89 2524 |  -12.92 2692 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Elijah Hernandez          =  -2.49      125  |   -1.91 3070 |   -0.58 2234 |  -41.18 3230 |  Ark.-Pine Bluff
2972  Jhace Johnson             =  -2.49      245  |   -1.85 3050 |   -0.64 2292 |  -14.67 2818 |  Central Conn. St.
2973  Rocco Awad                =  -2.50      233  |   -2.84 3206 |   +0.34 1258 |  -17.61 2956 |  NJIT
2974  Oliver Spence             =  -2.51      153  |   -1.02 2595 |   -1.49 2927 |  -23.12 3112 |  Morgan St.
2975  DeAndre Williams          =  -2.51      436  |   -0.90 2520 |   -1.61 2985 |  -11.74 2619 |  Maine
2976  Riley Fox                 =  -2.51      356  |   -1.56 2935 |   -0.95 2578 |  -10.42 2520 |  Yale
2977  Caleb Middleton           =  -2.51      190  |   +0.30 1382 |   -2.81 3219 |  -14.02 2767 |  Coastal Carolina
2978  Ta'Zir Smith              =  -2.52      322  |   -1.89 3067 |   -0.63 2282 |  -15.14 2842 |  Robert Morris
2979  Devin Dinkins             =  -2.52      180  |   -1.65 2980 |   -0.87 2507 |   -9.98 2483 |  Delaware
2980  Levi Beckwith             =  -2.52      267  |   -1.53 2925 |   -0.99 2608 |  -26.34 3160 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Braylon Jackson           =  -2.53      117  |   -1.49 2901 |   -1.04 2653 |  -25.75 3155 |  South Carolina St.
2982  Mooda Gittens             =  -2.54      177  |   -1.21 2752 |   -1.32 2842 |  -16.30 2899 |  Sacred Heart
2983  Jinwoo Kim                =  -2.55      372  |   -1.03 2607 |   -1.51 2935 |  -11.26 2585 |  Navy
2984  Trevor Hennig             =  -2.55      244  |   -1.45 2887 |   -1.10 2693 |   -6.13 2115 |  ETSU
2985  J.C. Riley Jr.            =  -2.55      107  |   -0.54 2209 |   -2.02 3118 |  -29.50 3186 |  Norfolk St.
2986  Jordan Muller             =  -2.56      332  |   -0.62 2264 |   -1.94 3106 |   -9.71 2453 |  California Baptist
2987  Quron Elliott             =  -2.56      317  |   -0.17 1862 |   -2.39 3178 |   -7.79 2290 |  Manhattan
2988  Geon Hutchins             =  -2.56      207  |   -2.20 3148 |   -0.36 2009 |  -13.92 2758 |  UNI
2989  Daniel Michelini-Jackson  =  -2.56      338  |   -1.24 2768 |   -1.32 2841 |  -10.98 2572 |  A&M-Corpus Christi
2990  John Roland               =  -2.56      110  |   -1.22 2755 |   -1.34 2853 |  -23.23 3113 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Jamyron Keller            =  -2.56      290  |   -1.98 3099 |   -0.58 2237 |  -11.73 2618 |  Louisiana
2992  Paul McMillan IV          =  -2.57      271  |   -1.37 2835 |   -1.20 2772 |  -23.34 3116 |  Alabama St.
2993  Saxby Sunderland          =  -2.57      267  |   -1.04 2609 |   -1.53 2946 |  -29.11 3185 |  Alcorn
2994  Assane Mbaye              =  -2.57      179  |   -1.99 3100 |   -0.58 2238 |  -30.14 3194 |  Florida A&M
2995  Aaron Powell              =  -2.57      226  |   -1.84 3047 |   -0.73 2378 |  -18.13 2976 |  Weber St.
2996  Tafara Gapare             =  -2.58      390  |   -2.05 3113 |   -0.53 2174 |  -17.21 2941 |  Coppin St.
2997  Jalen Griffith            =  -2.58      163  |   -1.69 2999 |   -0.89 2523 |  -20.62 3056 |  Eastern Wash.
2998  Nigel Thomas              =  -2.58      130  |   -1.74 3016 |   -0.84 2481 |  -36.38 3221 |  Alcorn
2999  Seth Hubbard              =  -2.58      328  |   -1.46 2889 |   -1.13 2716 |  -11.46 2595 |  Hampton
3000  Angel Montas Jr.          =  -2.58      295  |   -0.80 2422 |   -1.79 3053 |   -9.68 2452 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  B.J. Davis-Ray            =  -2.58      388  |   -1.84 3046 |   -0.74 2392 |   -8.04 2315 |  Northern Ky.
3002  Jackson Seastrunk         =  -2.59      116  |   -0.93 2537 |   -1.65 3007 |  -18.32 2985 |  Bradley
3003  KJ Tenner                 =  -2.59      373  |   -0.75 2379 |   -1.84 3074 |  -10.43 2523 |  UTSA
3004  Clarence Massamba         =  -2.59      271  |   -1.64 2978 |   -0.95 2572 |   -4.13 1947 |  UC Davis
3005  Jakai Sanders             =  -2.60      237  |   -1.96 3095 |   -0.64 2290 |  -18.07 2973 |  Monmouth
3006  Jaden Zimmerman           =  -2.60      162  |   -0.90 2517 |   -1.70 3024 |   -4.19 1949 |  Grand Canyon
3007  Tai Hamilton              =  -2.61      110  |   -1.96 3092 |   -0.65 2306 |  -23.94 3128 |  Winthrop
3008  Guzman Vasilic            =  -2.61      218  |   -1.12 2683 |   -1.49 2924 |  -16.38 2904 |  Cal Poly
3009  Haki Muhammad II          =  -2.61      121  |   -0.95 2546 |   -1.66 3008 |  -27.21 3172 |  Southeastern La.
3010  Miles Webb                =  -2.61      304  |   -0.67 2315 |   -1.93 3102 |  -14.88 2827 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Chol Machot               =  -2.61      156  |   -1.95 3088 |   -0.66 2314 |   -6.47 2156 |  Georgetown
3012  Dyllan Thompson           =  -2.61      171  |   -0.07 1756 |   -2.54 3203 |  -21.64 3080 |  Weber St.
3013  Julien Smith              =  -2.62      136  |   -2.54 3186 |   -0.07 1711 |  -20.49 3051 |  Mount St. Mary's
3014  Cornelius Robinson Jr.    =  -2.62      201  |   -1.34 2815 |   -1.28 2815 |  -16.50 2911 |  Hampton
3015  Caleb Williams            =  -2.62      272  |   -0.74 2369 |   -1.88 3085 |  -20.04 3040 |  Jacksonville
3016  Pearse McGuinn            =  -2.63      106  |   -0.17 1857 |   -2.46 3189 |  -25.68 3152 |  Stonehill
3017  Xavier Spencer            =  -2.63      330  |   -2.14 3137 |   -0.49 2147 |  -12.51 2672 |  Lindenwood
3018  Jaden Smith               =  -2.63      188  |   -1.80 3033 |   -0.84 2479 |  -17.00 2932 |  Ball St.
3019  Isaiah Barganier          =  -2.64      155  |   -2.05 3112 |   -0.60 2250 |  -27.87 3174 |  Alabama St.
3020  Tymias Williams           =  -2.65      427  |   -1.43 2874 |   -1.22 2782 |  -26.65 3165 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Carlos Lopez              =  -2.65      124  |   -0.78 2408 |   -1.88 3084 |  -17.68 2958 |  Hofstra
3022  Sebastien Emenalo         =  -2.67      251  |   -1.67 2985 |   -1.00 2619 |  -17.72 2960 |  Loyola Maryland
3023  Chris Arias               =  -2.67      304  |   -0.39 2086 |   -2.27 3163 |  -10.26 2504 |  Wofford
3024  Tanner Vogel              =  -2.67      233  |   -0.24 1931 |   -2.43 3184 |  -24.46 3133 |  Eastern Ill.
3025  Samuel Shoptaw            =  -2.68      207  |   -1.53 2924 |   -1.15 2734 |  -11.18 2581 |  South Alabama
3026  Darius Livingston         =  -2.68      370  |   -1.90 3068 |   -0.78 2429 |  -16.23 2893 |  Robert Morris
3027  Lohan Stephane Djiya      =  -2.68      212  |   -2.04 3109 |   -0.64 2300 |  -22.01 3092 |  Chicago St.
3028  Kieran Mullen             =  -2.68      173  |   -1.95 3087 |   -0.73 2383 |  -12.97 2699 |  Fla. Atlantic
3029  John St. Germain III      =  -2.68      150  |   -1.87 3055 |   -0.81 2453 |  -21.15 3068 |  Holy Cross
3030  Titas Sargiunas           =  -2.69      426  |   -0.98 2570 |   -1.71 3026 |  -11.03 2575 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Ryan Pettis               =  -2.70      173  |   -1.75 3017 |   -0.96 2581 |  -24.47 3134 |  Wagner
3032  DJ Daniel                 =  -2.71      185  |   -1.24 2766 |   -1.47 2917 |  -19.67 3028 |  Gardner-Webb
3033  Sano Rutatika             =  -2.71      268  |   -0.56 2230 |   -2.14 3145 |  -11.70 2613 |  West Florida
3034  Ja'Corey Robinson         =  -2.71      300  |   -2.32 3165 |   -0.39 2048 |  -13.99 2765 |  Radford
3035  Will Gerdes               =  -2.72      138  |   -1.20 2744 |   -1.51 2938 |  -19.63 3024 |  UNI
3036  Cole Farrell              =  -2.72      231  |   -1.84 3045 |   -0.89 2526 |  -13.64 2744 |  Niagara
3037  Daniel Thomas             =  -2.74      374  |   -1.33 2806 |   -1.41 2891 |  -12.64 2679 |  UNC Asheville
3038  Aris Rodriguez            =  -2.75      236  |   -1.22 2753 |   -1.53 2947 |  -15.76 2870 |  Utah Tech
3039  Jovan Ristic              =  -2.75      299  |   -2.57 3188 |   -0.19 1828 |  -16.57 2914 |  UMBC
3040  Jamie Phillips Jr.        =  -2.76      348  |   +0.02 1658 |   -2.78 3218 |  -18.35 2988 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Tayvion Tangiora          =  -2.76      163  |   -1.78 3026 |   -0.99 2602 |  -16.63 2917 |  Morehead St.
3042  Jaelyn Lee                =  -2.77      206  |   -0.42 2120 |   -2.34 3173 |  -31.48 3203 |  Prairie View
3043  Cole Kirouac              =  -2.77      146  |   -2.11 3134 |   -0.66 2311 |   -9.30 2416 |  Georgia Tech
3044  London Maiden             =  -2.77      234  |   -2.14 3139 |   -0.63 2279 |  -21.38 3074 |  Detroit Mercy
3045  Jalen Carruth             =  -2.77      135  |   -0.65 2287 |   -2.12 3139 |  -22.83 3106 |  Alabama A&M
3046  Jaylin Payne              =  -2.78      110  |   -1.93 3079 |   -0.85 2489 |  -14.15 2783 |  FIU
3047  Anthony Igiede            =  -2.78      405  |   -0.34 2036 |   -2.44 3186 |  -11.72 2617 |  Southern Miss.
3048  Langston Reynolds         =  -2.78      328  |   -1.07 2639 |   -1.71 3028 |  -13.55 2735 |  Northern Colo.
3049  Tyler Weaver              =  -2.79      133  |   -1.71 3006 |   -1.08 2684 |  -16.52 2912 |  Utah Valley
3050  Justin Page               =  -2.79      239  |   -0.27 1959 |   -2.52 3198 |  -27.40 3173 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Augustine Ekwe            =  -2.80      378  |   -2.05 3111 |   -0.75 2399 |  -16.67 2921 |  Weber St.
3052  KyeRon Lindsay-Martin     =  -2.80      180  |   -0.31 2002 |   -2.48 3191 |  -11.12 2579 |  UAB
3053  Jamai Felt                =  -2.80      169  |   -1.72 3010 |   -1.08 2681 |  -17.98 2969 |  Little Rock
3054  Willie Foster             =  -2.80      242  |   -1.53 2922 |   -1.28 2816 |  -14.36 2799 |  Northern Ky.
3055  Keziah Ekissi             =  -2.80      243  |   -1.20 2745 |   -1.60 2980 |   -9.13 2396 |  CSUN
3056  Yakhya Diop               =  -2.83      286  |   -1.94 3081 |   -0.89 2525 |  -14.26 2791 |  Mount St. Mary's
3057  Jason Kimbrough Jr.       =  -2.84      347  |   -0.98 2567 |   -1.86 3079 |  -21.71 3082 |  Texas Southern
3058  Chase Rawlins             =  -2.85      250  |   -2.28 3162 |   -0.57 2221 |   -5.10 2032 |  UC Davis
3059  Jamari Piercy             =  -2.86      270  |   -2.32 3167 |   -0.54 2188 |  -20.14 3043 |  Coppin St.
3060  Narit Chotikavanic        =  -2.87      337  |   -0.97 2558 |   -1.90 3091 |   -4.61 1983 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Davis Kern                =  -2.87      348  |   -0.57 2232 |   -2.30 3166 |   -3.99 1929 |  South Dakota St.
3062  Christian Richardson      =  -2.87      237  |   -1.02 2600 |   -1.85 3076 |  -37.75 3223 |  Alcorn
3063  Ibrahima Traore           =  -2.88      286  |   -1.94 3082 |   -0.93 2559 |  -17.20 2939 |  Morgan St.
3064  Ewan Steele               =  -2.88      129  |   -2.03 3104 |   -0.85 2492 |  -25.30 3147 |  Stonehill
3065  Jayme Mitchell Jr.        =  -2.89      167  |   -2.58 3191 |   -0.31 1945 |  -18.64 2997 |  Hampton
3066  Jayden Mott               =  -2.89      174  |   -2.20 3147 |   -0.70 2354 |  -19.96 3038 |  Central Conn. St.
3067  Tristen Wilson            =  -2.90      371  |   -2.23 3154 |   -0.67 2323 |  -15.41 2851 |  Holy Cross
3068  Jah-Mel Bruce             =  -2.91      185  |   -1.30 2795 |   -1.61 2988 |  -20.28 3047 |  Nicholls
3069  Ryan Archey               =  -2.91      192  |   -1.55 2932 |   -1.35 2858 |  -23.80 3124 |  N.C. Central
3070  James Graham              =  -2.91      338  |   -1.92 3075 |   -0.98 2598 |  -14.11 2776 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Joshua DeCady             =  -2.92      323  |   -1.38 2843 |   -1.54 2948 |  -11.63 2605 |  Hofstra
3072  Josiah Dunham             =  -2.92      200  |   -1.58 2946 |   -1.33 2845 |  -18.82 3003 |  Southern Ind.
3073  Alphonzo Billups III      =  -2.92      412  |   -1.25 2770 |   -1.67 3012 |   -5.30 2049 |  Longwood
3074  Aaron Davis               =  -2.92      200  |   -2.35 3170 |   -0.57 2223 |  -16.67 2922 |  Hampton
3075  Jordan Pennick            =  -2.93      345  |   -1.35 2823 |   -1.57 2969 |  -10.16 2497 |  Navy
3076  Davis Bynum               =  -2.93      200  |   -1.79 3030 |   -1.14 2725 |  -31.26 3200 |  Prairie View
3077  Josiah Coleman            =  -2.93      341  |   -4.11 3236 |   +1.18  549 |   -9.72 2455 |  New Hampshire
3078  Anton Safin               =  -2.94      112  |   -1.67 2986 |   -1.27 2807 |  -23.45 3119 |  California Baptist
3079  Khalil Farmer             =  -2.94      359  |   -1.19 2737 |   -1.75 3040 |  -18.23 2982 |  Rider
3080  Jude Haigh                =  -2.95      149  |   -1.72 3009 |   -1.23 2783 |  -22.55 3101 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Khalil Williams           =  -2.95      326  |   -1.96 3091 |   -0.99 2610 |  -13.86 2754 |  Le Moyne
3082  Bryce James               =  -2.95      108  |   -0.66 2298 |   -2.30 3165 |   -3.27 1855 |  Arizona
3083  Ayden Carter              =  -2.96      243  |   -0.97 2557 |   -1.99 3114 |  -20.87 3062 |  Detroit Mercy
3084  Jackson Skipper           =  -2.96      220  |   -1.36 2830 |   -1.60 2981 |  -21.61 3079 |  Gardner-Webb
3085  Chris Fields Jr.          =  -2.98      458  |   -0.52 2199 |   -2.45 3187 |  -21.46 3075 |  Oakland
3086  Deandre Jones             =  -2.99      198  |   -2.19 3144 |   -0.80 2440 |  -22.91 3110 |  Cleveland St.
3087  Ken Walker                =  -3.00      173  |   -1.07 2645 |   -1.92 3101 |  -18.15 2979 |  Saint Peter's
3088  Camden Thompson           =  -3.00      228  |   -1.08 2648 |   -1.92 3099 |  -25.44 3150 |  Oakland
3089  Aaron Hall                =  -3.00      121  |   -2.37 3173 |   -0.64 2291 |  -34.38 3216 |  Southern U.
3090  Darius Lopes              =  -3.02      364  |   -2.46 3179 |   -0.56 2209 |  -12.85 2688 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Cortez Graham-Howard      =  -3.03      136  |   -1.59 2950 |   -1.44 2905 |  -28.81 3183 |  North Ala.
3092  David Castillo            =  -3.05      316  |   -0.88 2497 |   -2.17 3149 |   -4.03 1934 |  Santa Clara
3093  Joel Cwik                 =  -3.05      199  |   -2.07 3124 |   -0.98 2597 |  -22.66 3104 |  Winthrop
3094  Tyler Jones               =  -3.05      471  |   -2.99 3212 |   -0.06 1699 |  -10.96 2570 |  UAlbany
3095  Jaden Ellis               =  -3.08      143  |   -1.69 2996 |   -1.40 2876 |  -19.47 3017 |  Army West Point
3096  Bobby Gardner             =  -3.09      375  |   -1.94 3080 |   -1.16 2736 |  -25.94 3157 |  UMES
3097  Gabe Pickens              =  -3.09      121  |   -1.48 2899 |   -1.61 2987 |  -22.45 3099 |  New Mexico St.
3098  JJ Kelly                  =  -3.12      304  |   -1.42 2869 |   -1.70 3023 |  -14.17 2785 |  UTSA
3099  Tajae Jones               =  -3.12      196  |   -2.10 3131 |   -1.02 2638 |  -25.76 3156 |  Wagner
3100  Teon Tindal               =  -3.14      201  |   -0.92 2529 |   -2.22 3157 |  -21.73 3084 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Daveyon Lydner            =  -3.16      183  |   -1.63 2971 |   -1.54 2951 |  -22.51 3100 |  Coppin St.
3102  Aidan Richard             =  -3.22      374  |   -2.22 3153 |   -1.01 2628 |  -15.61 2862 |  Holy Cross
3103  Roderick Williams Jr      =  -3.23      164  |   -1.44 2881 |   -1.79 3056 |  -17.51 2951 |  South Alabama
3104  Kendall Blue              =  -3.23      204  |   -0.57 2236 |   -2.66 3210 |   -8.75 2371 |  St. Thomas (MN)
3105  Andre Pasha               =  -3.25      366  |   -1.88 3059 |   -1.37 2861 |  -12.55 2677 |  Bryant
3106  Kahlil Singleton          =  -3.29      390  |   -1.76 3023 |   -1.53 2945 |  -16.36 2902 |  LSU New Orleans
3107  Devin Booker              =  -3.29      259  |   -1.40 2855 |   -1.89 3088 |  -14.87 2826 |  La Salle
3108  Lance Stone               =  -3.29      259  |   -1.53 2920 |   -1.77 3047 |  -22.90 3109 |  Detroit Mercy
3109  Shaedon Simpson           =  -3.30      129  |   -2.07 3123 |   -1.23 2788 |  -23.88 3126 |  Saint Peter's
3110  Michael Wilson Jr.        =  -3.31      438  |   -1.96 3090 |   -1.35 2856 |  -17.74 2963 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Max Ortega                =  -3.32      119  |   -1.88 3061 |   -1.43 2897 |  -27.97 3175 |  Loyola Maryland
3112  Jermaine Coleman          =  -3.32      132  |   -1.76 3022 |   -1.57 2968 |  -26.52 3164 |  Youngstown St.
3113  Jacoi Hutchinson          =  -3.33      353  |   -1.60 2955 |   -1.73 3034 |  -11.59 2603 |  Troy
3114  Alex Montes               =  -3.34      174  |   -1.21 2750 |   -2.12 3140 |  -32.69 3209 |  Florida A&M
3115  Matt Anglo                =  -3.34      225  |   -0.81 2441 |   -2.53 3199 |  -32.06 3207 |  Mississippi Val.
3116  Anthony Arrington, Jr.    =  -3.34      341  |   -1.25 2773 |   -2.09 3135 |  -16.41 2908 |  Mount St. Mary's
3117  Royal Blue Smith          =  -3.35      139  |   -1.26 2779 |   -2.09 3133 |  -11.76 2622 |  Arkansas St.
3118  Makoi Mabor Makoi         =  -3.36      280  |   -2.12 3135 |   -1.24 2793 |  -16.79 2925 |  Mercer
3119  Xavier Istomin-Monroe     =  -3.38      161  |   -1.19 2733 |   -2.19 3151 |  -30.46 3197 |  Detroit Mercy
3120  Jacen Holloway            =  -3.39      356  |   -2.78 3204 |   -0.61 2265 |  -10.56 2535 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Olavi Suutela             =  -3.39      146  |   -0.93 2535 |   -2.46 3188 |  -20.60 3055 |  UC San Diego
3122  Ben Kalonji               =  -3.40      237  |   -2.72 3199 |   -0.68 2338 |  -22.12 3093 |  Chicago St.
3123  Nick Jones                =  -3.41      278  |   -1.35 2820 |   -2.05 3125 |  -18.46 2994 |  LSU New Orleans
3124  Devin Davenport           =  -3.41      144  |   -1.78 3029 |   -1.63 2999 |  -33.59 3212 |  Eastern Ill.
3125  Nathan Ojukwu             =  -3.42      154  |   -1.16 2710 |   -2.26 3161 |  -21.55 3078 |  Northwestern St.
3126  Kobe Edwards              =  -3.42      128  |   -1.64 2976 |   -1.78 3051 |  -18.75 3001 |  Col. of Charleston
3127  Kehlin Farooq             =  -3.43      267  |   -1.12 2687 |   -2.31 3167 |  -25.34 3149 |  Texas Southern
3128  Chas Lewless              =  -3.43      364  |   -1.39 2853 |   -2.04 3121 |  -16.13 2887 |  West Ga.
3129  Braylhan Thomas           =  -3.43      203  |   -1.88 3056 |   -1.56 2962 |  -35.53 3220 |  Alcorn
3130  Danny Stephens            =  -3.45      239  |   -2.58 3189 |   -0.87 2505 |  -16.39 2905 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Zine Eddine Bedri         =  -3.45      160  |   -1.02 2598 |   -2.44 3185 |  -10.53 2529 |  San Jose St.
3132  Tayeshawn Cunningham-Pemb =  -3.46      331  |   -1.56 2933 |   -1.90 3093 |  -14.95 2830 |  Quinnipiac
3133  AJ Dent                   =  -3.46      386  |   -3.44 3230 |   -0.03 1664 |  -14.08 2773 |  Nicholls
3134  Kaden Stuckey             =  -3.48      162  |   -1.33 2811 |   -2.15 3146 |  -27.18 3171 |  Le Moyne
3135  Grant Whitaker            =  -3.48      151  |   -1.06 2629 |   -2.42 3182 |  -24.98 3143 |  Bellarmine
3136  Jeremiah Kwarteng         =  -3.49      323  |   -2.35 3169 |   -1.14 2726 |  -20.78 3061 |  Morgan St.
3137  Tayshaun Wells            =  -3.51      243  |   -2.11 3133 |   -1.40 2875 |  -23.61 3122 |  Gardner-Webb
3138  Jalen Brown               =  -3.51      200  |   -2.24 3157 |   -1.27 2808 |  -21.82 3087 |  Montana
3139  Malek Robinson            =  -3.51      331  |   -2.14 3138 |   -1.37 2864 |  -19.73 3033 |  Chicago St.
3140  Roman Miller              =  -3.51      160  |   -1.42 2863 |   -2.10 3136 |  -29.53 3187 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Mario Tatum, Jr.          =  -3.52      406  |   -1.69 3002 |   -1.83 3071 |  -14.79 2822 |  NJIT
3142  Kelcy Phipps              =  -3.54      288  |   -1.67 2982 |   -1.87 3083 |  -16.19 2891 |  UNC Asheville
3143  Marcos Gonzales           =  -3.54      125  |   -0.86 2484 |   -2.68 3212 |  -28.89 3184 |  The Citadel
3144  Ries Naugle               =  -3.54      382  |   -2.16 3142 |   -1.38 2870 |  -14.13 2780 |  USC Upstate
3145  Ralph Martino Jr.         =  -3.55      239  |   -1.42 2865 |   -2.14 3142 |  -31.65 3205 |  Florida A&M
3146  Rob Diaz III              =  -3.56      354  |   -1.79 3031 |   -1.76 3046 |  -13.18 2715 |  North Dakota St.
3147  Trent Edwards             =  -3.56      400  |   -3.26 3222 |   -0.30 1938 |  -18.41 2990 |  Morgan St.
3148  Keenan Garner             =  -3.57      339  |   -0.86 2481 |   -2.71 3215 |  -15.44 2853 |  Central Mich.
3149  Cade Orness               =  -3.57      175  |   -2.86 3208 |   -0.71 2359 |  -22.87 3107 |  Mount St. Mary's
3150  Elijah Elliott            =  -3.57      301  |   -1.74 3015 |   -1.82 3065 |  -14.16 2784 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  James Dyson-Merwe         =  -3.57      116  |   -1.92 3077 |   -1.65 3006 |  -24.10 3130 |  Evansville
3152  Braylon Johnson           =  -3.59      195  |   -1.26 2774 |   -2.33 3171 |  -41.38 3231 |  Ark.-Pine Bluff
3153  James Jones               =  -3.59      236  |   -3.05 3217 |   -0.54 2190 |  -18.78 3002 |  Central Conn. St.
3154  Calvin Sirmans            =  -3.60      360  |   -1.26 2778 |   -2.34 3172 |  -33.97 3214 |  Alcorn
3155  Shelton Henton            =  -3.61      198  |   -1.38 2842 |   -2.24 3158 |  -16.40 2907 |  Lafayette
3156  Deraje Agbaosi            =  -3.62      357  |   -2.55 3187 |   -1.08 2680 |  -17.91 2966 |  Mercyhurst
3157  Jozohn Price              =  -3.63      143  |   -1.12 2680 |   -2.51 3195 |  -33.01 3211 |  N.C. Central
3158  Dramane Camara            =  -3.65      282  |   -1.69 2993 |   -1.96 3109 |  -21.48 3077 |  Norfolk St.
3159  Caden Hawkins             =  -3.66      106  |   -1.68 2989 |   -1.98 3112 |  -22.90 3108 |  Southern Ill.
3160  Tyler Spratt              =  -3.66      295  |   -1.75 3020 |   -1.91 3097 |  -22.63 3103 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Davius Loury              =  -3.67      192  |   -2.16 3141 |   -1.51 2933 |  -28.18 3177 |  Chicago St.
3162  Mark Butler               =  -3.68      329  |   -1.62 2968 |   -2.06 3129 |  -21.23 3070 |  Rider
3163  Khalil Badru              =  -3.68      232  |   -0.46 2148 |   -3.23 3230 |  -13.20 2716 |  Vermont
3164  Jahmari Hamilton-Brown    =  -3.68      157  |   -2.09 3130 |   -1.59 2977 |  -46.23 3235 |  Ark.-Pine Bluff
3165  Tyrell Bowles             =  -3.69      308  |   -3.22 3219 |   -0.47 2122 |  -20.27 3046 |  LIU
3166  Luke Mayberry             =  -3.69      145  |   -2.80 3205 |   -0.88 2521 |  -23.82 3125 |  Navy
3167  Elijah Mitchell           =  -3.70      304  |   -2.40 3174 |   -1.30 2829 |  -30.14 3195 |  Prairie View
3168  Carter Berg-McLean        =  -3.70      343  |   -2.08 3126 |   -1.62 2993 |  -16.78 2924 |  Loyola Maryland
3169  Ace Valentine             =  -3.71      297  |   -1.21 2748 |   -2.50 3194 |  -19.63 3025 |  Robert Morris
3170  Daniel Dormu              =  -3.71      259  |   -1.50 2905 |   -2.22 3156 |  -28.49 3181 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Jayden Kelsey             =  -3.72      182  |   -1.86 3053 |   -1.86 3077 |  -17.04 2933 |  Binghamton
3172  Deondrea Lindsey          =  -3.72      203  |   -2.67 3194 |   -1.05 2661 |  -15.40 2850 |  Tennessee St.
3173  Nate Fouts                =  -3.73      342  |   -2.25 3158 |   -1.48 2922 |  -21.18 3069 |  Canisius
3174  John Kelly                =  -3.75      280  |   -3.00 3214 |   -0.75 2395 |  -19.41 3015 |  NJIT
3175  Alfred Worrell Jr.        =  -3.78      401  |   -1.21 2751 |   -2.56 3204 |  -19.00 3007 |  Morgan St.
3176  Jordan Lowery             =  -3.78      192  |   -1.81 3036 |   -1.97 3111 |  -24.91 3141 |  Cleveland St.
3177  Karris Bilal              =  -3.79      478  |   -2.76 3203 |   -1.03 2644 |  -20.99 3064 |  Texas Southern
3178  Devin Ceaser              =  -3.81      258  |   -3.33 3226 |   -0.48 2131 |  -19.23 3012 |  UMBC
3179  Mike James                =  -3.81      292  |   -1.78 3028 |   -2.03 3120 |  -25.68 3153 |  Alabama St.
3180  Kean Webb                 =  -3.82      224  |   -2.35 3168 |   -1.47 2918 |  -21.98 3091 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Rayvon Griffith           =  -3.82      251  |   -0.08 1774 |   -3.74 3237 |  -23.38 3118 |  Cleveland St.
3182  Marko Markovic            =  -3.84      130  |   -2.87 3209 |   -0.96 2583 |  -30.35 3196 |  East Texas A&M
3183  Rex Stirling              =  -3.84      128  |   -1.89 3063 |   -1.95 3108 |  -36.62 3222 |  Jacksonville
3184  Darrion Sutton            =  -3.85      237  |   -1.30 2800 |   -2.54 3202 |  -22.31 3095 |  Southeast Mo. St.
3185  Juok Riak                 =  -3.86      148  |   -1.20 2741 |   -2.67 3211 |  -29.62 3190 |  Southern Utah
3186  Nicholas McLean           =  -3.88      181  |   -1.45 2885 |   -2.43 3183 |  -21.34 3072 |  Queens (NC)
3187  Pavle Stosic              =  -3.91      192  |   -0.75 2377 |   -3.16 3228 |  -26.29 3159 |  FDU
3188  Chandler Davis            =  -3.93      223  |   -2.52 3185 |   -1.40 2881 |  -31.72 3206 |  Florida A&M
3189  Juaquin Dixon             =  -3.96      187  |   -2.71 3198 |   -1.25 2799 |  -24.65 3138 |  West Ga.
3190  Jahseem Felton            =  -3.97      136  |   -1.89 3066 |   -2.08 3132 |  -41.65 3232 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Josh Pratt                =  -3.98      290  |   -1.95 3089 |   -2.02 3119 |   -4.80 1996 |  Columbia
3192  Godswill Erheriene        =  -3.99      407  |   -1.85 3049 |   -2.14 3143 |  -20.17 3044 |  UIW
3193  Vince Buzelis             =  -4.02      388  |   -2.27 3161 |   -1.75 3041 |  -10.68 2546 |  South Dakota
3194  Jai’chaunn Hayes          =  -4.03      298  |   -1.96 3093 |   -2.07 3131 |  -39.87 3227 |  Ark.-Pine Bluff
3195  Denver Anglin             =  -4.04      393  |   -1.56 2934 |   -2.49 3192 |   -9.79 2462 |  Merrimack
3196  MACALEAB.RICH             =  -4.06      140  |   -2.25 3159 |   -1.81 3063 |  -46.84 3236 |  Ark.-Pine Bluff
3197  Tory James Jr.            =  -4.10      300  |   -2.20 3146 |   -1.91 3095 |  -31.64 3204 |  Mississippi Val.
3198  Jesse Mcintosh            =  -4.12      189  |   -0.76 2395 |   -3.36 3233 |  -22.21 3094 |  William & Mary
3199  Drew McKenna              =  -4.12      263  |   -3.35 3229 |   -0.77 2424 |  -16.20 2892 |  New Hampshire
3200  Victor Ezeh               =  -4.16      322  |   -3.34 3228 |   -0.82 2461 |  -26.93 3169 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Bryan Akanmu              =  -4.17      114  |   -1.13 2693 |   -3.04 3226 |  -41.01 3229 |  Chicago St.
3202  LeBron Thomas             =  -4.19      121  |   -2.07 3121 |   -2.12 3138 |  -26.45 3163 |  Green Bay
3203  Alvin Cole                =  -4.20      297  |   -2.59 3193 |   -1.62 2990 |  -29.60 3189 |  UMES
3204  Geoff Sprouse             =  -4.23      365  |   -3.04 3216 |   -1.19 2760 |  -18.43 2993 |  Mercyhurst
3205  Zach Kraft                =  -4.24      291  |   -1.60 2954 |   -2.64 3208 |  -16.03 2880 |  North Dakota
3206  Patrick O'Brien           =  -4.25      202  |   -3.48 3231 |   -0.77 2421 |  -23.90 3127 |  Bucknell
3207  Trenton Ruth              =  -4.26      304  |   -2.58 3190 |   -1.68 3015 |  -18.41 2991 |  Stonehill
3208  Nikk Williams             =  -4.31      253  |   -3.97 3235 |   -0.34 1985 |  -32.91 3210 |  Jackson St.
3209  Gabriel Martinez          =  -4.33      367  |   -2.00 3102 |   -2.33 3170 |  -31.35 3201 |  Mississippi Val.
3210  CJ Smith                  =  -4.33      283  |   -1.74 3013 |   -2.59 3206 |  -39.80 3226 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Jaden Miller              =  -4.36      183  |   -0.81 2433 |   -3.56 3235 |  -33.68 3213 |  Eastern Ill.
3212  Ben Pearce                =  -4.38      325  |   -2.49 3181 |   -1.89 3087 |  -13.56 2738 |  Manhattan
3213  DeAndre Craig             =  -4.40      334  |   -1.35 2817 |   -3.05 3227 |  -14.18 2786 |  Purdue Fort Wayne
3214  Brandon Weston            =  -4.42      257  |   -1.88 3060 |   -2.54 3200 |  -19.73 3032 |  Southern Miss.
3215  Dayjaun Anderson          =  -4.44      462  |   -1.67 2987 |   -2.77 3217 |  -19.92 3037 |  ULM
3216  Flash Burton              =  -4.46      357  |   -2.35 3171 |   -2.11 3137 |  -19.39 3014 |  UMBC
3217  Gideon Ekukwai            =  -4.46      220  |   -1.73 3011 |   -2.74 3216 |  -19.79 3034 |  Delaware St.
3218  Marqueas Bell             =  -4.48      274  |   -1.65 2979 |   -2.83 3220 |  -20.69 3058 |  Southeast Mo. St.
3219  Micah Bell                =  -4.61      227  |   -2.67 3195 |   -1.94 3103 |  -34.93 3219 |  Prairie View
3220  Dorian McMillian          =  -4.63      460  |   -3.18 3218 |   -1.45 2910 |  -26.71 3166 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Everett Barnes            =  -4.65      204  |   -3.02 3215 |   -1.63 2997 |  -26.45 3162 |  Loyola Maryland
3222  Trey Thomas               =  -4.75      386  |   -2.50 3183 |   -2.25 3159 |  -34.06 3215 |  Alcorn
3223  Armari Carraway           =  -4.76      204  |   -2.06 3119 |   -2.70 3214 |  -29.71 3191 |  Chicago St.
3224  Bryce Baker               =  -4.80      392  |   -1.45 2888 |   -3.35 3231 |  -21.47 3076 |  Rider
3225  Markus Blackwell          =  -4.81      112  |   -3.25 3221 |   -1.56 2965 |  -45.90 3234 |  Eastern Ill.
3226  Preist Ryan               =  -4.89      388  |   -2.69 3197 |   -2.20 3152 |  -20.10 3041 |  Canisius
3227  Killian Gribben           =  -4.91      228  |   -3.27 3225 |   -1.64 3004 |  -24.51 3135 |  Maine
3228  Josh Powell               =  -4.94      247  |   -2.03 3105 |   -2.91 3221 |  -40.80 3228 |  Alcorn
3229  Daisean Williford         =  -5.05      369  |   -2.07 3122 |   -2.99 3225 |  -29.94 3193 |  Florida A&M
3230  Jalen Tatum               =  -5.14      406  |   -3.27 3224 |   -1.87 3082 |  -38.07 3224 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Kalli Johnson             =  -5.29      243  |   -2.31 3163 |   -2.98 3224 |  -43.82 3233 |  Ark.-Pine Bluff
3232  Clinton Efinda            =  -5.36      431  |   -2.44 3178 |   -2.91 3222 |  -21.07 3066 |  Canisius
3233  Ma'Kye Taylor             =  -5.69      349  |   -2.73 3200 |   -2.96 3223 |  -38.36 3225 |  Alcorn
3234  Jaden Kempson             =  -5.91      375  |   -3.86 3234 |   -2.05 3124 |  -31.05 3199 |  Florida A&M
3235  Treven Raymon             =  -6.25      237  |   -2.73 3201 |   -3.52 3234 |  -28.26 3179 |  South Carolina St.
3236  Saadiq Moore              =  -6.80      323  |   -4.32 3237 |   -2.48 3190 |  -34.53 3217 |  UMES
3237  Creed Williamson          =  -7.25      323  |   -3.52 3233 |   -3.73 3236 |  -48.07 3237 |  Ark.-Pine Bluff
```
