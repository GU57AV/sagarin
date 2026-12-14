# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-13. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 13 Sunday, 1784 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 75+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.8 points
per 40 minutes; pace = 70.0 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.86      316  |   +3.20   28 |   +3.65    5 |  +31.27   16 |  Vanderbilt
   2  Motiejus Krivas           =  +6.40      328  |   +4.00    5 |   +2.40   53 |  +24.04   82 |  Arizona
   3  Quentin Coleman           =  +6.30      302  |   +4.77    2 |   +1.54  270 |  +31.32   14 |  Illinois
   4  Dedan Thomas Jr.          =  +6.19      341  |   +3.54   15 |   +2.66   29 |  +26.94   42 |  Houston
   5  Quinn Ellis               =  +6.17      408  |   +3.27   26 |   +2.89   20 |  +21.53  140 |  St. John's (NY)
   6  Austin Goosby             =  +5.78      312  |   +2.07  190 |   +3.71    4 |  +28.83   29 |  Texas
   7  Pryce Sandfort            =  +5.65      354  |   +4.46    3 |   +1.19  468 |  +21.52  141 |  Nebraska
   8  Andrej Stojakovic         =  +5.56      304  |   +4.99    1 |   +0.57  980 |  +30.67   21 |  Illinois
   9  Brady Koehler             =  +5.42      379  |   +4.19    4 |   +1.22  447 |  +17.69  260 |  Notre Dame
  10  Caleb Holt                =  +5.31      362  |   +3.33   23 |   +1.98  117 |  +20.14  177 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Tounde Yessoufou          =  +5.24      312  |   +1.77  291 |   +3.47    6 |  +23.71   89 |  St. John's (NY)
  12  Tomislav Ivisic           =  +5.19      266  |   +3.68   10 |   +1.51  281 |  +33.18    9 |  Illinois
  13  Joseph Tugler             =  +5.19      284  |   +3.05   36 |   +2.14   82 |  +26.43   46 |  Houston
  14  Zavier Zens               =  +5.04      264  |   +3.46   17 |   +1.58  250 |  +31.10   18 |  Illinois
  15  Jaeden Mustaf             =  +5.04      317  |   +2.36  111 |   +2.67   26 |  +25.72   54 |  Indiana
  16  Cayden Boozer             =  +4.96      232  |   +1.89  238 |   +3.07   15 |  +23.40   92 |  Duke
  17  Eric Dailey Jr.           =  +4.94      291  |   +2.49   93 |   +2.45   47 |  +24.89   62 |  UCLA
  18  Peter Bandelj             =  +4.94      261  |   +1.83  262 |   +3.12   13 |  +21.09  149 |  Nevada
  19  Brayden Shorter           =  +4.91      271  |   +2.32  117 |   +2.59   36 |  +28.35   33 |  Murray St.
  20  Dallin Hall               =  +4.89      334  |   +3.74    9 |   +1.15  491 |  +25.75   53 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Urban Klavzar             =  +4.88      261  |   +2.99   42 |   +1.89  134 |  +21.57  138 |  Florida
  22  Tre Singleton             =  +4.88      289  |   +1.58  352 |   +3.30    9 |  +20.60  164 |  Iowa St.
  23  Thijs De Ridder           =  +4.87      303  |   +3.01   40 |   +1.86  139 |  +24.34   75 |  Virginia
  24  Ethan Brown               =  +4.81      319  |   +3.03   39 |   +1.78  160 |  +29.38   27 |  Illinois
  25  Darren Harris             =  +4.79      325  |   +3.74    8 |   +1.05  574 |  +24.75   65 |  Indiana
  26  Mason Falslev             =  +4.78      322  |   +3.43   18 |   +1.35  372 |  +26.14   50 |  Utah St.
  27  Donovan Dent              =  +4.76      354  |   +2.19  146 |   +2.57   38 |  +22.51  119 |  LSU
  28  Ace Glass III             =  +4.75      245  |   +2.75   63 |   +2.00  111 |  +31.29   15 |  Vanderbilt
  29  Simon Majok               =  +4.74      180  |   +1.58  350 |   +3.15   12 |  +26.87   43 |  Nevada
  30  Narcisse Ngoy             =  +4.70      144  |   +1.36  463 |   +3.34    8 |  +31.73   12 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Shelton Henderson         =  +4.69      368  |   +0.85  818 |   +3.84    2 |  +22.70  112 |  Miami (FL)
  32  Sebastian Williams-Adams  =  +4.68      243  |   +2.75   61 |   +1.93  125 |  +31.26   17 |  Vanderbilt
  33  Jeremy Dent-Smith         =  +4.68      336  |   +3.83    7 |   +0.85  708 |  +14.01  436 |  Saint Mary's (CA)
  34  Jaylen Petty              =  +4.66      280  |   +2.21  144 |   +2.45   46 |  +24.49   72 |  UCLA
  35  Tyran Stokes              =  +4.64      257  |   +2.03  203 |   +2.61   32 |  +20.95  152 |  Kansas
  36  Tre White                 =  +4.60      328  |   +2.29  125 |   +2.31   66 |  +18.59  225 |  Kansas
  37  Asim Djulovic             =  +4.50      307  |   +3.56   14 |   +0.94  643 |  +15.27  374 |  Butler
  38  J.P. Estrella             =  +4.49      311  |   +3.42   20 |   +1.07  562 |  +11.68  592 |  Michigan
  39  Lincoln Williams          =  +4.46      179  |   +3.35   22 |   +1.11  522 |  +33.75    7 |  Illinois
  40  David Punch               =  +4.38      318  |   +2.74   65 |   +1.64  220 |  +24.53   71 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Amari Allen               =  +4.37      348  |   +2.72   67 |   +1.65  210 |   +9.49  747 |  Alabama
  42  Adrien Stevens            =  +4.36      288  |   +2.55   88 |   +1.82  148 |  +21.71  136 |  Marquette
  43  Michael Ruzic             =  +4.36      235  |   +2.43   99 |   +1.93  128 |  +28.29   35 |  LSU
  44  Brent Bland               =  +4.33      184  |   +2.54   89 |   +1.79  157 |  +30.97   19 |  Miami (FL)
  45  Alijah Arenas             =  +4.32      371  |   +1.95  219 |   +2.37   56 |  +17.43  273 |  Southern California
  46  Jason Rivera-Torres       =  +4.32      251  |   +1.44  411 |   +2.88   21 |  +21.82  133 |  High Point
  47  Caleb Gaskins             =  +4.30      247  |   +1.52  373 |   +2.78   24 |  +30.09   23 |  Miami (FL)
  48  Cruz Davis                =  +4.30      307  |   +0.88  791 |   +3.42    7 |  +22.66  114 |  Texas Tech
  49  Stefan Vaaks              =  +4.29      283  |   +3.24   27 |   +1.04  575 |  +29.01   28 |  Illinois
  50  Adam Clark                =  +4.28      324  |   +2.18  150 |   +2.10   88 |  +21.24  145 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Tamin Lipsey              =  +4.26      300  |   -0.06 1750 |   +4.32    1 |  +19.75  190 |  Iowa St.
  52  Dovydas Butka             =  +4.25      303  |   +2.11  172 |   +2.14   81 |  +15.18  385 |  Boise St.
  53  Cale Jacobsen             =  +4.23      303  |   +1.24  538 |   +2.99   17 |  +19.35  203 |  Nebraska
  54  Josh Clark                =  +4.23      150  |   +2.66   71 |   +1.57  254 |  +32.15   11 |  Marquette
  55  Matas Vokietaitis         =  +4.22      294  |   +1.56  356 |   +2.66   28 |  +25.97   52 |  Texas
  56  Jacob Walker              =  +4.19      310  |   +2.70   69 |   +1.50  285 |  +18.98  219 |  Oklahoma St.
  57  Royce Parham              =  +4.19      303  |   +2.50   91 |   +1.69  194 |  +21.36  143 |  Marquette
  58  Luka Bogavac              =  +4.17      170  |   +2.46   96 |   +1.71  186 |  +26.22   48 |  Oklahoma St.
  59  Toni Bryant               =  +4.16      289  |   +1.96  217 |   +2.21   74 |  +23.18   96 |  Missouri
  60  Layden Blocker            =  +4.14      278  |   +1.05  661 |   +3.09   14 |  +20.27  174 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Moustapha Thiam           =  +4.11      229  |   +2.62   77 |   +1.50  287 |  +15.20  383 |  Michigan
  62  Sam Lewis                 =  +4.11      306  |   +1.79  278 |   +2.31   65 |  +22.13  125 |  Virginia
  63  Jeremy Fears Jr.          =  +4.10      292  |   +1.86  251 |   +2.24   69 |  +17.13  290 |  Michigan St.
  64  Isaac Asuma               =  +4.09      324  |   +2.09  181 |   +2.00  107 |  +14.73  401 |  Minnesota
  65  Jermaine O'Neal Jr.       =  +4.09      143  |   +2.34  112 |   +1.74  169 |  +35.82    4 |  SMU
  66  Kevair Kennedy            =  +4.07      359  |   +2.89   47 |   +1.19  469 |  +17.22  284 |  Wake Forest
  67  Damarion Dennis           =  +4.07      183  |   +1.14  603 |   +2.94   18 |  +29.97   24 |  Texas Tech
  68  Ben Henshall              =  +4.06      242  |   +2.06  192 |   +2.00  109 |  +24.16   80 |  Ole Miss
  69  Ben Hammond               =  +4.05      302  |   +2.50   92 |   +1.54  266 |  +18.01  244 |  Virginia Tech
  70  Tae Simmons               =  +4.04      224  |   +3.30   24 |   +0.74  815 |  +20.88  155 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Joe Philon III            =  +4.02      202  |   +2.05  194 |   +1.97  119 |  +28.47   31 |  UCLA
  72  Kael Combs                =  +4.00      187  |   +2.48   95 |   +1.53  274 |  +21.80  134 |  Iowa
  73  Solomon Callaghan         =  +3.99      302  |   +2.75   59 |   +1.24  436 |  +25.57   55 |  Utah St.
  74  Thomas Haugh              =  +3.98      350  |   +3.18   30 |   +0.80  752 |  +14.80  397 |  Florida
  75  Chandler Bing             =  +3.97      256  |   +2.63   75 |   +1.34  375 |  +28.31   34 |  Vanderbilt
  76  Mercy Miller              =  +3.97      309  |   +2.96   43 |   +1.01  597 |  +24.03   83 |  Houston
  77  Jacob Cofie               =  +3.96      252  |   +1.11  620 |   +2.86   22 |  +20.92  153 |  Southern California
  78  Blake Barkley             =  +3.94      233  |   +2.21  145 |   +1.74  173 |  +19.92  185 |  Grand Canyon
  79  Thomas Dowd               =  +3.94      228  |   +0.77  886 |   +3.17   11 |  +20.00  183 |  Auburn
  80  Martin Somerville         =  +3.92      202  |   +2.21  142 |   +1.70  189 |  +23.12   98 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Ivan Kharchenkov          =  +3.91      350  |   +2.43  100 |   +1.48  300 |  +16.23  331 |  Arizona
  82  Braden Huff               =  +3.88      314  |   +2.18  149 |   +1.69  192 |  +12.84  505 |  Gonzaga
  83  Santiago Trouet           =  +3.87      210  |   +1.52  374 |   +2.35   58 |  +26.17   49 |  Ole Miss
  84  Chase Foster              =  +3.85      311  |   +2.60   80 |   +1.25  427 |  +16.08  339 |  Pittsburgh
  85  Nojus Indrusaitis         =  +3.84      294  |   +3.07   34 |   +0.77  782 |  +14.46  416 |  California
  86  Lucas Morillo             =  +3.84       88  |   +2.23  136 |   +1.61  235 |  +48.29    1 |  Illinois
  87  Berke Buyuktuncel         =  +3.84      250  |   +2.70   68 |   +1.13  509 |  +27.17   39 |  Vanderbilt
  88  Miles Sadler              =  +3.83      275  |   +2.40  105 |   +1.43  329 |  +18.37  232 |  West Virginia
  89  Brandon Williams          =  +3.83      174  |   +2.16  160 |   +1.68  200 |  +32.64   10 |  UCLA
  90  Jalen Shelley             =  +3.83      279  |   +2.77   57 |   +1.07  568 |  +19.61  196 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Robert Fields             =  +3.83      267  |   +2.28  129 |   +1.55  260 |  +22.78  109 |  Texas St.
  92  Mason Williams            =  +3.82      241  |   +1.95  223 |   +1.87  136 |  +18.62  223 |  Seattle U
  93  Braylon Mullins           =  +3.81      273  |   +2.64   74 |   +1.17  480 |  +16.98  298 |  UConn
  94  Isaiah Johnson            =  +3.80      324  |   +1.86  250 |   +1.94  123 |  +21.67  137 |  Texas
  95  Leroy Blyden Jr.          =  +3.78      319  |   +1.22  552 |   +2.56   40 |  +17.61  266 |  Kansas
  96  David Iweze               =  +3.78      103  |   +2.32  118 |   +1.46  311 |  +35.80    5 |  Cincinnati
  97  Jordan Scott              =  +3.76      240  |   +1.77  288 |   +1.99  114 |  +16.28  328 |  Michigan St.
  98  Sananda Fru               =  +3.76      254  |   +0.46 1201 |   +3.30   10 |  +22.81  108 |  Marquette
  99  Kashie Natt               =  +3.76      311  |   +2.56   85 |   +1.20  462 |  +17.75  257 |  Oklahoma St.
 100  Elijah Perryman           =  +3.74      167  |   +2.54   90 |   +1.20  458 |  +24.85   63 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Bryce Lindsay             =  +3.74      286  |   +2.85   52 |   +0.89  674 |  +22.39  122 |  Indiana
 102  Jalil Bethea              =  +3.73      206  |   +2.03  202 |   +1.70  190 |  +19.67  193 |  Pittsburgh
 103  John Mobley Jr.           =  +3.71      355  |   +2.81   56 |   +0.91  662 |  +11.26  618 |  Ohio St.
 104  Patrick Ngongba           =  +3.70      275  |   +1.52  377 |   +2.18   79 |  +18.03  242 |  Duke
 105  Jackson Shelstad          =  +3.69      359  |   +1.56  359 |   +2.13   84 |   +9.91  720 |  Louisville
 106  Chance Gladden            =  +3.68      270  |   +3.99    6 |   -0.31 2034 |  +17.06  295 |  San Diego St.
 107  Robert Wright III         =  +3.68      225  |   +3.13   31 |   +0.55 1002 |  +20.83  159 |  BYU
 108  Collin Chandler           =  +3.67      268  |   +3.65   11 |   +0.02 1643 |  +19.35  204 |  BYU
 109  Jamichael Stillwell       =  +3.67      180  |   +1.07  638 |   +2.60   34 |  +25.29   56 |  Texas Tech
 110  Nikos Chitikoudis         =  +3.67      182  |   +1.03  672 |   +2.64   30 |  +22.86  105 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Abdi Bashir Jr.           =  +3.67      252  |   +2.40  107 |   +1.27  419 |  +25.14   59 |  LSU
 112  Damarius Owens            =  +3.67      168  |   +1.50  387 |   +2.17   80 |  +28.37   32 |  Marquette
 113  Jake Hall                 =  +3.67      293  |   +1.93  230 |   +1.74  171 |  +14.10  427 |  New Mexico
 114  Keanu Dawes               =  +3.66      234  |   +1.98  213 |   +1.68  196 |  +20.86  157 |  Kansas
 115  Leonardo Marangon         =  +3.66      190  |   +1.33  479 |   +2.32   64 |  +18.99  216 |  Providence
 116  Trevin Jirak              =  +3.65      171  |   +2.99   41 |   +0.66  889 |  +22.89  103 |  Iowa
 117  Ryder Frost               =  +3.64      160  |   +1.79  276 |   +1.84  142 |  +30.92   20 |  George Washington
 118  Mihailo Petrovic          =  +3.61      194  |   +1.13  607 |   +2.49   45 |  +18.98  218 |  Seton Hall
 119  Vincent Iwuchukwu         =  +3.61      272  |   +3.50   16 |   +0.10 1549 |  +17.67  261 |  Georgetown
 120  Jayden Ross               =  +3.61      288  |   +1.80  272 |   +1.81  150 |  +16.65  307 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Javan Buchanan            =  +3.60      188  |   +1.54  368 |   +2.07   97 |  +22.67  113 |  West Virginia
 122  Ryan Prather Jr.          =  +3.60      296  |   +1.65  329 |   +1.96  122 |  +18.11  240 |  Iowa St.
 123  Semaj Stampley            =  +3.59      210  |   +3.62   13 |   -0.03 1699 |  +16.35  322 |  South Dakota St.
 124  Hampton Sanders           =  +3.58      244  |   +2.75   62 |   +0.83  725 |  +15.80  350 |  Columbia
 125  Trey Kaufman-Renn         =  +3.58      289  |   +0.98  706 |   +2.60   35 |  +18.12  238 |  Kansas
 126  Mo Dioubate               =  +3.56      248  |   +1.89  237 |   +1.67  204 |  +23.22   94 |  LSU
 127  Dra Gibbs-Lawhorn         =  +3.54      242  |   +1.32  490 |   +2.23   71 |  +22.93  102 |  Texas Tech
 128  Gavin Hightower           =  +3.53      224  |   -0.31 2039 |   +3.83    3 |  +18.50  228 |  Providence
 129  Sam Alexis                =  +3.52      201  |   +2.62   76 |   +0.91  663 |  +25.25   57 |  Indiana
 130  Adonis Ratliff            =  +3.52      206  |   +1.76  295 |   +1.75  166 |  +24.01   85 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Warren Keel               =  +3.52      223  |   +2.28  128 |   +1.23  437 |   +7.92  867 |  Radford
 132  Juke Harris               =  +3.50      278  |   +1.18  581 |   +2.33   63 |  +12.78  510 |  Tennessee
 133  Tyshawn Archie            =  +3.47      137  |   +1.26  515 |   +2.21   75 |  +34.17    6 |  Texas A&M
 134  Paul Djobet               =  +3.47      320  |   +2.24  133 |   +1.23  442 |  +20.67  162 |  Texas St.
 135  Daniel Freitag            =  +3.47      288  |   +3.03   38 |   +0.44 1129 |  +20.73  161 |  Oregon St.
 136  Kellen Pickett            =  +3.47      283  |   +2.30  124 |   +1.17  478 |  +14.67  404 |  Wright St.
 137  Quentin Jones             =  +3.46      320  |   +2.39  108 |   +1.07  559 |  +13.87  447 |  Saint Louis
 138  Sonny Wilson              =  +3.46      397  |   +3.18   29 |   +0.28 1326 |  +12.79  508 |  South Fla.
 139  Zak Smrekar               =  +3.46      333  |   +2.22  138 |   +1.24  430 |  +16.61  312 |  Boston College
 140  BJ Davis                  =  +3.46      335  |   +1.12  611 |   +2.34   61 |  +10.19  699 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Leon Bond III             =  +3.46      147  |   +1.37  453 |   +2.09   91 |  +22.55  118 |  Iowa St.
 142  JJ Mandaquit              =  +3.44      353  |   +1.82  264 |   +1.63  226 |  +16.21  332 |  Arizona
 143  Kur Teng                  =  +3.44      155  |   +2.64   73 |   +0.80  759 |  +24.21   79 |  Michigan St.
 144  Baba Oladotun             =  +3.43      192  |   +1.35  474 |   +2.08   92 |  +14.79  398 |  Maryland
 145  Davi Remagen              =  +3.43      256  |   +2.12  168 |   +1.31  399 |  +11.22  622 |  UT Martin
 146  Brandon Benjamin          =  +3.43      222  |   +1.03  674 |   +2.39   54 |  +22.04  127 |  Boston College
 147  Preston Edmead            =  +3.43      327  |   +3.64   12 |   -0.22 1939 |  +18.86  220 |  NC State
 148  Chance Mallory            =  +3.42      314  |   +2.87   50 |   +0.55 1003 |  +20.37  173 |  Virginia
 149  Johann Grünloh            =  +3.42      334  |   +1.21  557 |   +2.20   76 |  +20.00  182 |  Virginia
 150  DJ Hall                   =  +3.42      303  |   +2.56   87 |   +0.86  704 |  +20.40  170 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Alex Condon               =  +3.41      313  |   +1.98  212 |   +1.42  335 |  +14.90  396 |  Florida
 152  Seth Trimble              =  +3.40      246  |   +1.95  220 |   +1.46  313 |  +11.22  620 |  Louisville
 153  Flory Bidunga             =  +3.40      310  |   +2.74   66 |   +0.65  897 |   +9.84  726 |  Louisville
 154  Baye Ndongo               =  +3.38      326  |   +1.77  292 |   +1.61  238 |  +14.35  421 |  Pittsburgh
 155  Jamichael Davis           =  +3.37      180  |   +2.75   60 |   +0.62  937 |  +17.67  262 |  Rutgers
 156  Damon Wilkinson           =  +3.37      194  |   +1.65  330 |   +1.72  178 |  +22.51  120 |  Nebraska
 157  Braedan Lue               =  +3.36      165  |   +1.42  419 |   +1.93  127 |  +18.38  231 |  Tennessee
 158  Dame Sarr                 =  +3.35      273  |   +1.27  514 |   +2.08   94 |  +17.41  274 |  Duke
 159  Xavion Staton             =  +3.35      270  |   +2.76   58 |   +0.58  970 |  +22.24  124 |  Oregon St.
 160  Cooper Koch               =  +3.34      255  |   +2.14  163 |   +1.20  460 |  +17.07  292 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Brandon Bass Jr.          =  +3.33      196  |   +2.58   82 |   +0.76  794 |  +21.18  147 |  Florida St.
 162  Corey Hadnot II           =  +3.33      190  |   +1.29  503 |   +2.04  102 |  +27.87   36 |  Houston
 163  Ahmad Nowell              =  +3.31      212  |   +2.87   51 |   +0.44 1125 |  +17.80  255 |  VCU
 164  Rodney Rice               =  +3.31      342  |   +1.83  260 |   +1.48  299 |  +17.23  283 |  Southern California
 165  Chase McCarty             =  +3.31      182  |   +0.82  847 |   +2.49   44 |  +24.69   67 |  Houston
 166  Amadou Seini              =  +3.30      137  |   +1.21  559 |   +2.08   93 |  +26.54   45 |  West Virginia
 167  Thierry Darlan            =  +3.29      227  |   +3.12   32 |   +0.17 1454 |  +12.87  500 |  Santa Clara
 168  Omari Witherspoon         =  +3.29      238  |   +0.63 1028 |   +2.66   27 |  +24.67   69 |  George Washington
 169  Jonathan Powell           =  +3.29      392  |   +1.23  545 |   +2.06  100 |  +13.16  482 |  Pittsburgh
 170  Armelo Boone              =  +3.28      255  |   +0.72  926 |   +2.56   39 |   +8.29  841 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Brooks Bahr               =  +3.25      171  |   +1.67  320 |   +1.58  248 |  +21.10  148 |  BYU
 172  Arafan Diane              =  +3.23      160  |   +1.26  519 |   +1.97  118 |  +29.73   25 |  Houston
 173  Abass Bodija              =  +3.23      262  |   +0.86  814 |   +2.37   57 |  +13.88  446 |  Fordham
 174  Nasir Meyer               =  +3.22      300  |   +1.56  360 |   +1.67  205 |  +14.93  395 |  Wyoming
 175  William Berg              =  +3.21      269  |   +1.82  267 |   +1.40  351 |  +14.98  394 |  Wichita St.
 176  Chauncey Wiggins          =  +3.21      154  |   +2.30  123 |   +0.91  653 |  +16.43  317 |  Gonzaga
 177  MJ Collins                =  +3.20      267  |   +1.73  303 |   +1.47  301 |  +17.82  254 |  Cincinnati
 178  Andrija Jelavic           =  +3.20      264  |   +1.87  245 |   +1.33  384 |  +13.12  485 |  Ohio St.
 179  Justin Ray                =  +3.20      291  |   +3.42   19 |   -0.23 1949 |  +17.07  293 |  Wake Forest
 180  Jackson McAndrew          =  +3.19      227  |   +2.75   64 |   +0.45 1120 |  +14.01  435 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Jaylen Crocker-Johnson    =  +3.19      308  |   +2.95   44 |   +0.24 1386 |  +12.21  555 |  Minnesota
 182  Keyshawn Hall             =  +3.18      384  |   +2.40  106 |   +0.77  781 |  +17.64  264 |  St. John's (NY)
 183  Sadiq White Jr.           =  +3.17      228  |   +1.57  353 |   +1.59  243 |  +15.09  387 |  Syracuse
 184  Somto Cyril               =  +3.16      248  |   +1.05  655 |   +2.10   87 |  +24.13   81 |  Miami (FL)
 185  Trent Pierce              =  +3.15      270  |   +1.82  265 |   +1.33  381 |  +19.52  198 |  Missouri
 186  Jordan Butler             =  +3.15      142  |   +1.50  384 |   +1.65  214 |  +19.30  207 |  Furman
 187  RJ Keene                  =  +3.15      113  |   +1.91  234 |   +1.24  429 |  +29.60   26 |  NC State
 188  Coen Carr                 =  +3.15      214  |   +1.31  494 |   +1.84  143 |  +17.51  269 |  Michigan St.
 189  Samet Yigitoglu           =  +3.14      235  |   +1.37  456 |   +1.77  162 |  +24.26   77 |  Indiana
 190  Elijah Williams           =  +3.13      206  |   +2.32  119 |   +0.82  742 |  +20.47  168 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Na'jai Hines              =  +3.13      234  |   +2.57   84 |   +0.56  995 |  +17.66  263 |  UConn
 192  Tyler Boston              =  +3.11      293  |   +0.06 1633 |   +3.05   16 |  +15.51  364 |  Seattle U
 193  Luke Almodovar            =  +3.10      254  |   +2.44   98 |   +0.67  880 |   +8.01  860 |  Memphis
 194  Nikola Kusturica          =  +3.10      296  |   +1.75  297 |   +1.35  374 |  +19.77  189 |  UCLA
 195  Gavin Walsh               =  +3.10      312  |   +2.88   48 |   +0.21 1411 |  +11.78  584 |  UNCW
 196  Nick Dorn                 =  +3.10      240  |   +1.42  421 |   +1.68  199 |  +22.48  121 |  Miami (FL)
 197  Derek Dixon               =  +3.09      360  |   +1.73  305 |   +1.36  368 |  +15.52  363 |  Arizona
 198  Michael Gray Jr.          =  +3.09      192  |   +0.97  711 |   +2.12   85 |  +15.95  343 |  Wichita St.
 199  Jesse McCulloch           =  +3.08       90  |   +1.77  289 |   +1.31  396 |  +28.66   30 |  Michigan St.
 200  Dante Allen               =  +3.08      345  |   +1.60  343 |   +1.48  296 |  +19.75  191 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Isaac Garrett             =  +3.08      277  |   +2.29  127 |   +0.79  767 |  +19.04  215 |  High Point
 202  Brock Harding             =  +3.08      372  |   +2.32  115 |   +0.75  800 |  +14.72  403 |  TCU
 203  JJ Andrews                =  +3.08      190  |   +1.92  233 |   +1.16  481 |  +20.52  166 |  Arkansas
 204  Connor May                =  +3.07      161  |   +0.69  961 |   +2.38   55 |   +9.68  734 |  Yale
 205  Kyler Theophile           =  +3.07      246  |   +1.88  241 |   +1.18  474 |  +12.03  564 |  Kennesaw St.
 206  Juan Fernández            =  +3.06      261  |   +1.36  466 |   +1.70  188 |  +15.95  345 |  South Carolina
 207  Mason Williams            =  +3.06      201  |   +2.15  161 |   +0.91  657 |  +15.35  371 |  Kentucky
 208  Silas Demary Jr.          =  +3.06      305  |   +2.02  208 |   +1.04  576 |  +13.89  443 |  UConn
 209  Ilias Kamardine           =  +3.06      280  |   +0.46 1205 |   +2.60   33 |  +20.27  175 |  Ole Miss
 210  Vangelis Zougris          =  +3.06      346  |   +2.91   46 |   +0.14 1492 |  +11.51  602 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Parker Gerrits            =  +3.05      251  |   +1.43  414 |   +1.62  231 |  +16.64  309 |  Wyoming
 212  Josiah Lake II            =  +3.04      332  |   +2.42  103 |   +0.63  924 |  +19.33  205 |  Oregon St.
 213  Dior Johnson              =  +3.04      361  |   +2.22  139 |   +0.82  743 |   +8.66  819 |  UCF
 214  Anthony Robinson II       =  +3.04      230  |   +1.80  273 |   +1.24  435 |  +20.37  172 |  Florida St.
 215  Nick Janowski             =  +3.03      336  |   +1.73  304 |   +1.30  404 |  +15.34  372 |  Davidson
 216  Tyler Tejada              =  +3.01      248  |   +2.18  148 |   +0.83  728 |  +17.74  259 |  Cincinnati
 217  Tristan Reed              =  +3.00      176  |   +1.78  285 |   +1.22  445 |  +17.41  275 |  Mississippi St.
 218  Lovro Urbiha              =  +3.00      247  |   +1.60  342 |   +1.40  349 |  +22.82  106 |  George Washington
 219  Rodney Brown Jr.          =  +3.00      167  |   +0.93  749 |   +2.07   98 |  +19.65  195 |  Seton Hall
 220  Joel Foxwell              =  +3.00      335  |   +1.20  569 |   +1.80  155 |  +15.60  359 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Dylan Mingo               =  +2.99      248  |   +1.35  473 |   +1.65  215 |  +17.89  248 |  Baylor
 222  Dimp Pernell              =  +2.99      265  |   +0.96  728 |   +2.03  103 |  +22.63  115 |  Texas St.
 223  Jalen Reece               =  +2.99      159  |   +1.22  551 |   +1.77  163 |  +26.27   47 |  Texas A&M
 224  Isiah Harwell             =  +2.98      285  |   +2.45   97 |   +0.53 1023 |  +12.25  550 |  Gonzaga
 225  London Jemison            =  +2.97      184  |   +2.94   45 |   +0.04 1630 |  +16.34  325 |  Alabama
 226  Jayden Leverett           =  +2.97       85  |   +1.14  600 |   +1.83  144 |  +36.78    3 |  Vanderbilt
 227  Tim Ibukunoluwa           =  +2.96      405  |   +2.61   78 |   +0.35 1238 |   +7.62  890 |  Siena
 228  Gustav Winther            =  +2.96      189  |   +2.10  177 |   +0.86  705 |  +10.51  677 |  Evansville
 229  Colin Porter              =  +2.94      121  |   +2.02  204 |   +0.92  650 |  +26.07   51 |  Marquette
 230  Jack Stanton              =  +2.93      230  |   +1.85  257 |   +1.09  546 |   +8.46  832 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Delrecco Gillespie        =  +2.92      246  |   +1.11  617 |   +1.81  149 |  +21.55  139 |  Houston
 232  Trevan Leonhardt          =  +2.91      190  |   +2.09  182 |   +0.83  732 |  +23.87   87 |  Nebraska
 233  Miles Heide               =  +2.91      174  |   +0.89  783 |   +2.02  104 |  +20.09  178 |  Virginia Tech
 234  Seydou Traore             =  +2.91      181  |   +1.30  496 |   +1.61  239 |  +19.59  197 |  West Virginia
 235  Marcus Scurry             =  +2.90      186  |   +2.31  121 |   +0.60  956 |  +13.41  464 |  SFA
 236  Aaron McGee               =  +2.89      244  |   +1.51  378 |   +1.38  359 |  +14.64  408 |  Arkansas St.
 237  Luke Ertel                =  +2.88      223  |   +2.22  140 |   +0.66  884 |  +11.26  617 |  Purdue
 238  Kimani Hamilton           =  +2.87      250  |   +1.44  409 |   +1.43  330 |  +13.65  454 |  Mississippi St.
 239  KJ Lewis                  =  +2.87      275  |   +1.24  533 |   +1.63  225 |  +18.46  229 |  Southern California
 240  Garrett Sundra            =  +2.87      260  |   +1.55  363 |   +1.32  388 |  +11.59  595 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Aidan Mahaney             =  +2.86      217  |   +1.85  253 |   +1.01  598 |  +17.39  276 |  UC Santa Barbara
 242  Braden Hausen             =  +2.85      295  |   +1.05  654 |   +1.80  153 |  +17.01  297 |  High Point
 243  Churchill Abass           =  +2.85      162  |   +2.22  137 |   +0.63  927 |  +14.07  428 |  UCF
 244  Caden Hinker              =  +2.85      255  |   +2.88   49 |   -0.04 1709 |  +12.84  504 |  Lamar University
 245  Kenny Noland              =  +2.84      136  |   +0.88  798 |   +1.97  121 |  +18.02  243 |  Michigan
 246  Jason Schofield           =  +2.83      214  |   +2.16  158 |   +0.67  875 |  +12.56  530 |  Loyola Chicago
 247  Latrell Allmond           =  +2.82      165  |   +1.16  591 |   +1.67  206 |  +22.74  111 |  Oklahoma St.
 248  DJ Thomas                 =  +2.82      269  |   +0.24 1438 |   +2.59   37 |  +17.31  280 |  TCU
 249  Benjamin Bill             =  +2.82      273  |   +2.23  135 |   +0.58  968 |  +14.20  426 |  St. Bonaventure
 250  Taj DeGourville           =  +2.81      191  |   +1.42  423 |   +1.39  354 |  +19.49  202 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Malik Presley             =  +2.81      133  |   +1.36  460 |   +1.45  319 |  +24.92   61 |  George Mason
 252  Josh Hubbard              =  +2.80      324  |   +1.72  310 |   +1.09  548 |  +11.52  601 |  Mississippi St.
 253  Jeremiah Wilkinson        =  +2.80      194  |   +0.62 1039 |   +2.18   78 |  +21.19  146 |  Arkansas
 254  Aiden Sherrell            =  +2.79      322  |   +1.80  274 |   +1.00  605 |  +21.92  129 |  Indiana
 255  Efrem Johnson             =  +2.79      186  |   +2.10  175 |   +0.69  863 |  +17.26  282 |  Virginia Tech
 256  Isaiah Denis              =  +2.78      113  |   +1.46  404 |   +1.33  385 |  +21.29  144 |  North Carolina
 257  Rowan Brumbaugh           =  +2.78      244  |   +1.38  447 |   +1.40  345 |  +15.21  381 |  SMU
 258  Jakai Newton              =  +2.78      330  |   +0.56 1088 |   +2.22   73 |   +6.17 1013 |  UMass Lowell
 259  Mike McNair, Jr.          =  +2.78      284  |   +2.27  130 |   +0.51 1041 |   +8.32  837 |  Maryland
 260  Paul McNeil, Jr.          =  +2.77      346  |   +2.08  185 |   +0.70  854 |  +16.65  308 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Jasper Johnson            =  +2.77      159  |   +0.92  761 |   +1.85  141 |  +15.73  354 |  Oregon
 262  Jonah Butler              =  +2.75      119  |   +1.26  523 |   +1.49  289 |  +22.75  110 |  Stony Brook
 263  Kellen Thames             =  +2.75      229  |   +1.01  686 |   +1.73  175 |  +16.90  304 |  Saint Louis
 264  Isaac Carr                =  +2.71      257  |   +1.26  522 |   +1.45  315 |  +16.11  336 |  Wake Forest
 265  George Kimble III         =  +2.71      165  |   +1.51  379 |   +1.20  465 |  +18.54  226 |  Auburn
 266  Rylan Griffen             =  +2.71      267  |   -0.02 1699 |   +2.73   25 |  +15.00  393 |  Texas A&M
 267  Armoni Zeigler            =  +2.70      341  |   +1.07  640 |   +1.63  224 |  +14.66  405 |  Boston College
 268  John Blackwell            =  +2.69      284  |   +0.68  970 |   +2.01  106 |  +15.06  390 |  Duke
 269  Karson Templin            =  +2.69      230  |   +1.87  246 |   +0.81  746 |  +23.22   95 |  Utah St.
 270  Blake Harper              =  +2.68      290  |   +2.07  188 |   +0.61  948 |  +11.90  574 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Jordan Ross               =  +2.68      283  |   +2.16  157 |   +0.52 1034 |  +11.36  611 |  California
 272  Isaiah West               =  +2.68      209  |   +0.28 1392 |   +2.40   52 |   +9.58  741 |  Belmont
 273  Junior County             =  +2.68      166  |   +1.89  239 |   +0.78  774 |  +17.93  245 |  UConn
 274  Martin Carrere            =  +2.67      107  |   +1.54  370 |   +1.14  497 |  +31.43   13 |  Virginia
 275  Christian Bliss           =  +2.67      211  |   +0.56 1092 |   +2.11   86 |  +14.62  410 |  Stanford
 276  Brian Carter Jr.          =  +2.67      256  |   +1.25  530 |   +1.42  336 |   +4.83 1140 |  William & Mary
 277  Carmelo Pacheco           =  +2.66      215  |   +3.09   33 |   -0.43 2159 |  +10.69  659 |  UCF
 278  Sebastian Wilkins         =  +2.66      174  |   +0.95  736 |   +1.71  185 |  +18.18  237 |  Duke
 279  Tomislav Buljan           =  +2.66      232  |   +2.08  186 |   +0.58  969 |  +10.56  673 |  Maryland
 280  Xaivian Lee               =  +2.66      251  |   -0.26 1984 |   +2.92   19 |  +12.59  528 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Gabriel Pozzato           =  +2.65      193  |   +1.93  231 |   +0.73  827 |  +19.92  184 |  Xavier
 282  Isaac Williams            =  +2.65      236  |   +0.93  757 |   +1.72  180 |  +17.84  251 |  Baylor
 283  Alex Samodurov            =  +2.64      123  |   +0.98  701 |   +1.66  208 |  +19.19  210 |  North Carolina
 284  Trent Perry               =  +2.64      275  |   +0.22 1452 |   +2.42   51 |  +20.87  156 |  UCLA
 285  Will Hornseth             =  +2.64      262  |   +2.07  191 |   +0.58  974 |  +23.98   86 |  Utah St.
 286  Kingston Tosi             =  +2.64      263  |   +1.38  446 |   +1.26  424 |  +22.09  126 |  Utah St.
 287  Christian Collins         =  +2.64      162  |   +1.26  518 |   +1.38  361 |  +20.54  165 |  Southern California
 288  Amari Evans               =  +2.63      198  |   +2.09  179 |   +0.54 1014 |  +27.01   41 |  Texas
 289  Oziyah Sellers            =  +2.63      365  |   +0.99  695 |   +1.64  219 |  +13.10  486 |  SMU
 290  Zymicah Wilkins           =  +2.63      163  |   +3.27   25 |   -0.65 2394 |  +23.34   93 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jordan Pope               =  +2.63      304  |   +1.93  228 |   +0.70  851 |  +16.21  333 |  Texas A&M
 292  Acaden Lewis              =  +2.62      393  |   +1.38  443 |   +1.24  432 |  +19.67  194 |  Miami (FL)
 293  Chris Tadjo               =  +2.62      196  |   +0.72  927 |   +1.90  131 |  +15.36  370 |  Santa Clara
 294  Luigi Suigo               =  +2.62      228  |   +0.81  852 |   +1.80  151 |  +11.92  570 |  Villanova
 295  Pavle Nikolic             =  +2.61      152  |   +0.70  947 |   +1.90  130 |  +24.55   70 |  Murray St.
 296  Cole Franklin             =  +2.61      208  |   +1.30  500 |   +1.31  403 |  +10.98  638 |  North Texas
 297  Ismaila Diagne            =  +2.60      205  |   +1.37  451 |   +1.23  439 |  +10.90  642 |  San Francisco
 298  Christian Brown           =  +2.60       88  |   +1.06  649 |   +1.55  264 |  +33.69    8 |  Ole Miss
 299  Wes Enis                  =  +2.60      360  |   +2.17  154 |   +0.43 1132 |   +8.15  853 |  Creighton
 300  Taylen Kinney             =  +2.58      299  |   +1.66  321 |   +0.92  649 |  +15.54  362 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Mackenzie Mgbako          =  +2.58      309  |   +0.96  722 |   +1.62  232 |  +16.80  305 |  Texas A&M
 302  Arden Conyers             =  +2.58      164  |   +1.39  440 |   +1.18  471 |  +17.74  258 |  Charlotte
 303  Riley Allenspach          =  +2.57      121  |   +2.48   94 |   +0.09 1571 |  +23.87   88 |  Cincinnati
 304  Talis Soulhac             =  +2.57      255  |   +0.67  974 |   +1.90  133 |  +21.94  128 |  Murray St.
 305  Adam Olsen                =  +2.56      209  |   +1.26  521 |   +1.31  400 |  +16.06  340 |  Auburn
 306  Kam Williams              =  +2.55      158  |   +0.22 1455 |   +2.33   62 |  +12.90  498 |  Kentucky
 307  Dillon Battie             =  +2.55      260  |   +2.11  173 |   +0.44 1127 |  +12.67  520 |  Wichita St.
 308  Daniel Culberson          =  +2.55      132  |   +0.93  755 |   +1.62  230 |  +12.70  515 |  CSUN
 309  Kolby King                =  +2.55      160  |   +1.69  313 |   +0.86  707 |  +17.86  250 |  Auburn
 310  Blake Ellwein             =  +2.55       88  |   +0.97  716 |   +1.57  251 |  +23.43   91 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Kristian Payne            =  +2.54      123  |   +0.85  826 |   +1.70  191 |  +14.30  423 |  CSU Bakersfield
 312  Robert Miller III         =  +2.54      198  |   +1.56  358 |   +0.98  615 |  +22.87  104 |  Miami (FL)
 313  Kayden Mingo              =  +2.54      287  |   +1.59  349 |   +0.95  628 |  +13.96  438 |  Baylor
 314  Gavin Ward                =  +2.54      234  |   +1.79  282 |   +0.75  809 |   +4.98 1132 |  William & Mary
 315  Fredrick King             =  +2.53      151  |   +2.04  200 |   +0.48 1069 |  +13.26  475 |  Creighton
 316  Jayden Reid               =  +2.53      386  |   +1.37  455 |   +1.16  486 |   +5.70 1058 |  Memphis
 317  Jakub Nečas               =  +2.52      250  |   +1.42  427 |   +1.11  524 |  +17.22  285 |  South Carolina
 318  Damari Wheeler-Thomas     =  +2.52      300  |   +2.11  171 |   +0.40 1168 |  +11.10  627 |  Boise St.
 319  Michael Cooper            =  +2.51      292  |   +1.96  216 |   +0.55 1007 |   +9.83  727 |  California
 320  Sebastian Rancik          =  +2.50      348  |   +2.82   53 |   -0.32 2040 |  +15.08  388 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Eemeli Yalaho             =  +2.50      165  |   +2.39  109 |   +0.11 1531 |  +20.90  154 |  NC State
 322  Tyler Betsey              =  +2.50      309  |   +1.82  266 |   +0.68  870 |  +14.25  425 |  BYU
 323  Kahmare Holmes            =  +2.50      168  |   +1.79  281 |   +0.70  848 |  +22.39  123 |  DePaul
 324  Ethan Roberts             =  +2.49      310  |   +0.94  742 |   +1.55  261 |  +14.77  400 |  Notre Dame
 325  Keitenn Bristow           =  +2.48      147  |   +1.04  664 |   +1.44  322 |  +16.93  303 |  Alabama
 326  Antwone Woolfolk          =  +2.48      203  |   +0.49 1172 |   +1.99  113 |  +11.44  607 |  Miami (OH)
 327  Kamrin Oriol              =  +2.48      140  |   +1.66  322 |   +0.82  741 |  +17.09  291 |  Akron
 328  Malique Ewin              =  +2.48      225  |   +2.25  132 |   +0.22 1402 |   +9.85  725 |  Oregon
 329  Trey Parker               =  +2.46      209  |   +0.47 1187 |   +1.99  115 |  +15.26  376 |  Seton Hall
 330  Jared Turner              =  +2.46      223  |   +1.63  335 |   +0.83  729 |  +11.60  594 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Bruce Branch III          =  +2.46      324  |   +0.11 1579 |   +2.35   59 |  +14.50  414 |  BYU
 332  Jacob Bannarbie           =  +2.44      244  |   +0.91  773 |   +1.54  271 |  +12.63  524 |  Providence
 333  Jacobe Coleman            =  +2.44      273  |   +0.62 1038 |   +1.83  147 |   -0.05 1600 |  Sam Houston
 334  Tom Koppens               =  +2.44      210  |   +2.21  143 |   +0.23 1392 |   +8.71  815 |  CSU Bakersfield
 335  Myles Colvin              =  +2.44      184  |   +1.34  475 |   +1.10  533 |  +18.18  236 |  Cincinnati
 336  Tru Washington            =  +2.43      312  |   +1.09  628 |   +1.34  376 |  +12.95  493 |  Xavier
 337  Darrion Williams          =  +2.43      225  |   +1.47  399 |   +0.96  624 |  +18.66  222 |  Texas Tech
 338  François Wibaut           =  +2.42      193  |   +1.33  487 |   +1.10  532 |  +11.01  636 |  Penn St.
 339  Rakim Chaney              =  +2.42      306  |   +0.86  810 |   +1.55  257 |   +7.54  899 |  Valparaiso
 340  Khadim Mboup              =  +2.42      195  |   +0.65 1000 |   +1.77  164 |  +16.95  301 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Latrell Davis             =  +2.40      289  |   +2.10  176 |   +0.30 1299 |  +13.24  477 |  San Diego St.
 342  Kyan Evans                =  +2.40      336  |   +1.65  326 |   +0.75  802 |  +10.30  691 |  Minnesota
 343  Garwey Dual               =  +2.40      156  |   +1.61  341 |   +0.78  775 |  +11.87  580 |  Syracuse
 344  Darin Smith, Jr.          =  +2.39      169  |   +2.41  104 |   -0.02 1693 |  +16.37  320 |  Rutgers
 345  Andrija Grbovic           =  +2.39      133  |   +0.99  692 |   +1.40  353 |  +21.08  150 |  Oklahoma St.
 346  Lateef Patrick Jr         =  +2.39      305  |   +3.04   37 |   -0.66 2405 |  +11.31  613 |  Fordham
 347  Jacob Patrick             =  +2.38       97  |   +1.38  444 |   +1.00  600 |  +24.44   73 |  SMU
 348  Jaylon Dean-Vines         =  +2.38      163  |   +1.26  524 |   +1.12  515 |  +13.34  469 |  McNeese
 349  Chance Westry             =  +2.37      194  |   +1.37  454 |   +1.00  599 |  +17.88  249 |  Xavier
 350  Divine Ugochukwu          =  +2.37      211  |   +0.58 1073 |   +1.79  156 |  +22.82  107 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Ege Demir                 =  +2.37      188  |   +1.43  417 |   +0.94  638 |  +15.67  355 |  Duquesne
 352  Matas Deniusas            =  +2.37      241  |   +1.24  534 |   +1.13  510 |  +16.26  329 |  Rhode Island
 353  Dylan Grant               =  +2.37      192  |   +0.71  939 |   +1.66  209 |  +15.26  377 |  Charlotte
 354  ROBBIE.AVILA              =  +2.36      132  |   +1.50  385 |   +0.86  703 |  +16.12  334 |  TCU
 355  Ben Roseborough           =  +2.36      243  |   +1.95  222 |   +0.41 1154 |  +10.51  676 |  Towson
 356  DeShawn Harris-Smith      =  +2.36      298  |   +0.94  744 |   +1.42  339 |   +7.65  884 |  Delaware
 357  Kalek House               =  +2.35      219  |   +0.78  876 |   +1.57  252 |  +14.06  432 |  Xavier
 358  Aziz Olajuwon             =  +2.35      254  |   +1.69  315 |   +0.66  883 |  +10.91  641 |  Stanford
 359  Enel St. Bernard          =  +2.34      237  |   +1.21  564 |   +1.14  507 |   +1.08 1490 |  Sam Houston
 360  Davion Thompson           =  +2.34      268  |   +2.17  155 |   +0.17 1456 |  +14.47  415 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Christian Gurdak          =  +2.33      199  |   +2.16  159 |   +0.17 1453 |  +12.73  512 |  Rutgers
 362  Alex Mack                 =  +2.33      181  |   +0.61 1041 |   +1.71  183 |   -0.21 1611 |  Canisius
 363  Quin Gorman               =  +2.33       77  |   +1.38  442 |   +0.95  632 |  +24.42   74 |  Stony Brook
 364  Drew Fielder              =  +2.32      247  |   +2.26  131 |   +0.06 1605 |   +7.61  892 |  Alabama
 365  Felix Kossaras            =  +2.32      210  |   +0.69  959 |   +1.62  228 |  +24.77   64 |  George Washington
 366  Caleb Williams            =  +2.31      240  |   +1.95  218 |   +0.36 1216 |  +15.39  368 |  Georgetown
 367  Jordan Burks              =  +2.31      267  |   +2.33  114 |   -0.02 1687 |  +15.55  360 |  Oklahoma St.
 368  Benjamin Ahmed            =  +2.31      128  |   +0.84  833 |   +1.47  304 |  +24.01   84 |  Oklahoma St.
 369  Matt Able                 =  +2.31      283  |   +1.86  249 |   +0.45 1117 |   +9.44  751 |  North Carolina
 370  Baraka Okojie             =  +2.30      270  |   +0.43 1226 |   +1.87  137 |  +16.46  316 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Jalen Haynes              =  +2.30      294  |   +1.65  327 |   +0.65  899 |   +9.08  782 |  Southern Ill.
 372  Jason Jakstys             =  +2.30       83  |   +1.74  299 |   +0.56  994 |  +37.90    2 |  Illinois
 373  Rubén Prey                =  +2.30      317  |   +0.80  866 |   +1.50  283 |  +16.30  327 |  St. John's (NY)
 374  Elijah Fisher             =  +2.30      267  |   +1.23  542 |   +1.07  569 |  +12.60  526 |  Seton Hall
 375  Alvaro Folgueiras         =  +2.29      271  |   +2.05  198 |   +0.25 1367 |   +9.10  779 |  Louisville
 376  Jalen Cox                 =  +2.29      137  |   +0.44 1213 |   +1.85  140 |  +24.25   78 |  Southern California
 377  Trent Lincoln             =  +2.29      145  |   +0.21 1468 |   +2.08   95 |  +22.58  116 |  TCU
 378  Landen Joseph             =  +2.29      273  |   +0.87  801 |   +1.41  343 |   +8.92  798 |  Dayton
 379  Aaron Bradshaw            =  +2.28      193  |   +0.87  804 |   +1.41  341 |   +5.81 1046 |  Tennessee St.
 380  Dillan Shaw               =  +2.28      341  |   +1.36  457 |   +0.91  651 |  +14.07  431 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Jaden Toombs              =  +2.28      301  |   +1.88  243 |   +0.40 1171 |  +14.63  409 |  SMU
 382  Donovan Atwell            =  +2.28      224  |   +0.09 1595 |   +2.19   77 |  +17.48  272 |  Texas Tech
 383  Kash Polk                 =  +2.27      166  |   +0.83  839 |   +1.44  321 |   +7.00  945 |  Jacksonville St.
 384  Keyshuan Tillery          =  +2.27      324  |   +1.90  235 |   +0.37 1211 |   +9.55  743 |  Charlotte
 385  Alex Steen                =  +2.27      192  |   +2.42  102 |   -0.15 1851 |  +17.91  247 |  Florida St.
 386  Mantas Juzenas            =  +2.27      418  |   +2.13  167 |   +0.14 1501 |   +9.01  789 |  Saint Mary's (CA)
 387  Antwane Daniels           =  +2.26      148  |   +0.17 1514 |   +2.10   89 |  +13.23  478 |  Kennesaw St.
 388  Jaden Matingou            =  +2.26      190  |   +0.38 1272 |   +1.88  135 |  +10.77  651 |  Hawaii
 389  Cade Phillips             =  +2.26      125  |   +0.54 1111 |   +1.72  181 |  +30.45   22 |  Texas A&M
 390  Patton Pinkins            =  +2.26      262  |   +0.72  924 |   +1.54  268 |  +19.87  187 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Jarin Stevenson           =  +2.25      260  |   +0.94  748 |   +1.32  391 |   +9.95  718 |  North Carolina
 392  Harry Bates               =  +2.25      198  |   +0.56 1097 |   +1.69  193 |   +3.79 1238 |  Denver
 393  Miro Little               =  +2.25      196  |   +0.66  991 |   +1.59  247 |  +16.64  310 |  UC Santa Barbara
 394  Bryson Tiller             =  +2.24      294  |   +1.11  616 |   +1.13  513 |  +16.63  311 |  Missouri
 395  Rihards Vavers            =  +2.24      330  |   +1.51  380 |   +0.73  828 |   +5.90 1040 |  Memphis
 396  Ryan Moesch               =  +2.23      249  |   +1.22  555 |   +1.02  594 |  +12.53  531 |  Syracuse
 397  Brenen Lorient            =  +2.23      237  |   +1.81  268 |   +0.42 1146 |  +16.12  335 |  West Virginia
 398  Evan Ipsaro               =  +2.23      241  |   +1.41  434 |   +0.82  736 |   +9.36  756 |  Miami (OH)
 399  Bol Agu                   =  +2.22      206  |   +1.01  685 |   +1.20  459 |   +2.69 1349 |  FDU
 400  Xzayvier Brown            =  +2.21      274  |   +0.67  981 |   +1.55  263 |   +8.88  802 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Braden East               =  +2.21      125  |   +1.04  670 |   +1.17  477 |  +27.15   40 |  Houston
 402  Lefteris Liotopoulos      =  +2.20      192  |   +0.98  704 |   +1.22  449 |  +18.35  234 |  St. John's (NY)
 403  Emmanuel Manyuon          =  +2.20      280  |   +0.13 1560 |   +2.07   96 |   +9.42  752 |  Marshall
 404  Jahnathan Lamothe         =  +2.19      240  |   +0.53 1134 |   +1.67  202 |  +10.18  700 |  UNCW
 405  Shaun Arnold              =  +2.19      206  |   +0.96  723 |   +1.23  441 |  +10.27  692 |  Tennessee Tech
 406  Josh Scovens              =  +2.19      353  |   +1.14  597 |   +1.05  573 |  +13.68  453 |  Davidson
 407  Josiah Moseley            =  +2.19      146  |   -0.44 2185 |   +2.63   31 |  +25.15   58 |  Texas Tech
 408  CJ Worsham                =  +2.17      157  |   +1.67  319 |   +0.50 1053 |   +6.11 1024 |  A&M-Corpus Christi
 409  Roko Prkačin              =  +2.17      275  |   +2.02  206 |   +0.14 1493 |   +7.52  900 |  Penn St.
 410  Marcus Millender          =  +2.17      281  |   +1.84  258 |   +0.32 1264 |   +9.09  780 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Tahj Staveskie            =  +2.17      215  |   +0.34 1320 |   +1.83  145 |  +11.73  588 |  Akron
 412  Layne Taylor              =  +2.16      345  |   +1.11  618 |   +1.06  571 |   +7.86  871 |  Arkansas St.
 413  Mading Kuany              =  +2.16       97  |   +0.75  903 |   +1.42  338 |  +18.67  221 |  Georgia
 414  Elijah Crawford           =  +2.16      295  |   +1.40  436 |   +0.76  790 |  +10.40  683 |  Villanova
 415  Franck Kepnang            =  +2.15       98  |   -0.07 1762 |   +2.22   72 |  +17.93  246 |  Kentucky
 416  Jake Ensminger            =  +2.15      317  |   +0.63 1027 |   +1.52  276 |   +9.20  771 |  Santa Clara
 417  CJ Brown                  =  +2.15      284  |   +1.11  614 |   +1.03  586 |  +16.39  318 |  High Point
 418  Andrew Phillips           =  +2.14      172  |   +1.85  254 |   +0.29 1310 |  +23.18   97 |  George Washington
 419  Ari Fulton                =  +2.14      263  |   +1.11  621 |   +1.04  579 |  +13.64  455 |  St. Bonaventure
 420  Shon Abaev                =  +2.14      191  |   +0.88  799 |   +1.26  422 |  +21.88  131 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Jalen Stokes              =  +2.14      262  |   +0.98  699 |   +1.15  489 |   +7.69  879 |  UC Davis
 422  Cam Hutson                =  +2.13      169  |   +1.85  255 |   +0.28 1322 |  +18.62  224 |  Saint Louis
 423  Gallagher Placide         =  +2.13      225  |   +0.92  768 |   +1.21  451 |  +17.36  278 |  Wake Forest
 424  Micah Robinson            =  +2.12      365  |   +1.97  215 |   +0.15 1483 |  +13.01  489 |  TCU
 425  Jeremiah Anderson         =  +2.12      204  |   +0.97  719 |   +1.16  484 |   +5.36 1089 |  Merrimack
 426  Jahari Williamson         =  +2.12      272  |   +0.82  841 |   +1.30  407 |   +6.98  948 |  Pepperdine
 427  Fawaz "Tacko" Ifaola      =  +2.12      177  |   +1.99  211 |   +0.13 1505 |  +10.22  696 |  Fla. Atlantic
 428  Logan Carey               =  +2.12      167  |   +1.12  612 |   +1.00  601 |  +12.31  545 |  Saint Joseph's
 429  Kaspar Sepp               =  +2.12      220  |   +1.30  497 |   +0.81  748 |   +8.87  803 |  Cornell
 430  Yanis Bamba               =  +2.12      161  |   -0.32 2059 |   +2.44   48 |   +3.13 1308 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Jahari Long               =  +2.11      290  |   +0.47 1188 |   +1.64  217 |  +11.87  579 |  Wichita St.
 432  Joah Chappelle            =  +2.11      200  |   +0.80  861 |   +1.31  398 |   +7.65  885 |  Tulane
 433  Gabe Oldham               =  +2.11      199  |   +0.62 1031 |   +1.48  293 |   +6.22 1005 |  Drake
 434  Jonah Hinton              =  +2.10      300  |   +1.75  296 |   +0.35 1237 |  +13.95  439 |  Rhode Island
 435  Zacch Wiggins             =  +2.10      277  |   +1.01  687 |   +1.09  545 |   +9.00  793 |  Old Dominion
 436  Gavin Placide             =  +2.09      326  |   +0.97  713 |   +1.12  519 |  +14.07  429 |  Wake Forest
 437  Isaiah Elohim             =  +2.09      231  |   +1.60  346 |   +0.49 1059 |  +15.07  389 |  Virginia Tech
 438  Jaden Henley              =  +2.09      320  |   -0.22 1938 |   +2.31   67 |  +11.73  587 |  Grand Canyon
 439  Evan Sterck               =  +2.09      202  |   +1.38  445 |   +0.70  847 |   -3.77 1974 |  Jacksonville
 440  Quel'Ron House            =  +2.09      210  |   +1.36  462 |   +0.73  829 |  +17.37  277 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Jason Crowe Jr            =  +2.08      344  |   +1.36  459 |   +0.72  836 |  +15.83  349 |  Missouri
 442  Tajh Ariza                =  +2.07      167  |   +0.83  834 |   +1.24  431 |   +9.25  762 |  Oregon
 443  Jojo McIver               =  +2.07      252  |   +0.80  864 |   +1.27  418 |   +6.66  967 |  Colorado St.
 444  Andrea Holden             =  +2.07      240  |   +1.09  632 |   +0.98  616 |  +12.69  516 |  Wright St.
 445  Bryson Howard             =  +2.07       78  |   +0.58 1078 |   +1.49  292 |  +24.69   66 |  Duke
 446  Markus Burton             =  +2.07      310  |   +1.79  280 |   +0.27 1337 |  +19.31  206 |  Indiana
 447  Decarl Payne              =  +2.06       89  |   +0.98  708 |   +1.08  552 |  +19.80  188 |  ETSU
 448  Rueben Chinyelu           =  +2.06      259  |   +2.58   81 |   -0.52 2261 |  +13.90  442 |  Florida
 449  Barrington Hargress       =  +2.06      290  |   +0.97  718 |   +1.09  541 |   +7.20  926 |  Colorado
 450  Maper Maker               =  +2.06       94  |   +2.29  126 |   -0.23 1952 |  +24.32   76 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Denzel Aberdeen           =  +2.06      302  |   +2.05  195 |   +0.00 1666 |  +12.15  556 |  Florida
 452  Christian Hammond         =  +2.06      258  |   +1.65  325 |   +0.40 1165 |  +17.06  294 |  NC State
 453  Finley Bizjack            =  +2.05      249  |   +1.02  683 |   +1.04  582 |  +15.54  361 |  West Virginia
 454  Kamai Samuels             =  +2.04      251  |   +2.31  120 |   -0.27 1984 |   +8.75  808 |  Tennessee Tech
 455  Mason Bendinger           =  +2.04      177  |   +1.93  229 |   +0.12 1526 |  +11.77  585 |  Western Mich.
 456  Jalen Jackson             =  +2.04      336  |   +1.19  571 |   +0.85  710 |  +10.11  708 |  Butler
 457  Caleb Williams            =  +2.04      161  |   +1.73  308 |   +0.32 1276 |  +15.06  391 |  Auburn
 458  Jacob Lanier              =  +2.04      101  |   +1.09  626 |   +0.95  629 |  +27.48   38 |  Nebraska
 459  Austin Rapp               =  +2.04      210  |   +1.41  432 |   +0.63  926 |  +10.20  697 |  Wisconsin
 460  Zayden High               =  +2.03      288  |   +0.63 1020 |   +1.40  347 |  +13.94  441 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Jaxon Kohler              =  +2.03      266  |   +1.93  227 |   +0.10 1561 |  +14.38  417 |  BYU
 462  Fred Payne                =  +2.02      279  |   +2.82   54 |   -0.81 2550 |   +7.50  903 |  Oregon
 463  Tylik Weeks               =  +2.01      335  |   +0.85  823 |   +1.16  487 |   +5.50 1077 |  Memphis
 464  Dez White                 =  +2.01      142  |   +1.41  429 |   +0.59  960 |   +7.97  863 |  Temple
 465  Aleksas Bieliauskas       =  +2.00      243  |   +0.36 1290 |   +1.64  216 |  +13.58  457 |  South Carolina
 466  Zvonimir Ivisic           =  +2.00      126  |   +0.47 1191 |   +1.53  273 |  +27.52   37 |  Illinois
 467  Eric Dibami               =  +2.00      162  |   +0.76  889 |   +1.24  433 |  +17.17  287 |  UC Santa Barbara
 468  Owen Foxwell              =  +2.00      293  |   +0.93  750 |   +1.07  563 |   +7.52  901 |  Wisconsin
 469  Aleksa Milenkovic         =  +2.00      109  |   +1.05  658 |   +0.95  630 |   +9.52  744 |  California Baptist
 470  Brandon Lee               =  +1.99      268  |   +2.09  178 |   -0.10 1803 |   +8.92  799 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  David Douglas Jr.         =  +1.99      311  |   +2.06  193 |   -0.07 1749 |   +5.98 1033 |  NIU
 472  Sam Hughes                =  +1.99      308  |   +0.71  941 |   +1.28  416 |   +3.95 1224 |  Boston U.
 473  Peyton Law                =  +1.99      195  |   +0.48 1176 |   +1.50  282 |   +9.23  765 |  South Alabama
 474  Courterius Scott          =  +1.98      107  |   -0.03 1709 |   +2.02  105 |  +15.41  367 |  SFA
 475  Trey Green                =  +1.98      289  |   +2.11  174 |   -0.13 1830 |  +10.74  654 |  Saint Louis
 476  Dusty Stromer             =  +1.98      348  |   +1.62  337 |   +0.35 1230 |   +9.08  784 |  San Diego
 477  Noah Taitz                =  +1.98      153  |   +0.85  820 |   +1.12  514 |   +3.14 1305 |  Lindenwood
 478  Torey Alston              =  +1.97      235  |   +3.05   35 |   -1.07 2781 |  +12.96  491 |  VCU
 479  Hudson Greer              =  +1.97      212  |   +0.25 1423 |   +1.72  179 |   +9.40  755 |  Creighton
 480  Will Heimbrodt            =  +1.97      302  |   +0.14 1540 |   +1.83  146 |  +13.35  467 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Jevon Hill                =  +1.97      228  |   +2.04  201 |   -0.07 1754 |  +11.89  577 |  San Diego
 482  Jean Aranguren            =  +1.96      234  |   +1.31  493 |   +0.65  901 |  +21.07  151 |  George Washington
 483  Tre Holloman              =  +1.96      293  |   +1.05  650 |   +0.90  668 |  +10.15  702 |  Grand Canyon
 484  Ousmane Ndiaye            =  +1.96      170  |   +1.80  270 |   +0.16 1471 |  +11.23  619 |  Kentucky
 485  Imanuel Zorgvol           =  +1.96      172  |   +0.51 1148 |   +1.45  317 |   +2.60 1357 |  Hofstra
 486  Brett Decker Jr.          =  +1.96      232  |   +1.69  312 |   +0.27 1346 |  +17.01  296 |  Baylor
 487  Tristan Beckford          =  +1.96      235  |   +1.64  334 |   +0.32 1272 |   +7.49  907 |  Bowling Green
 488  Arminas Vilkas            =  +1.95      204  |   +1.22  554 |   +0.73  823 |   +8.65  820 |  UT Martin
 489  Brayden Gross             =  +1.95      210  |   +2.17  153 |   -0.22 1942 |   +6.39  984 |  NIU
 490  Austin Maurer             =  +1.94      251  |   -0.59 2341 |   +2.54   43 |   +9.21  770 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Martin Kalu               =  +1.94      206  |   +1.30  501 |   +0.64  912 |   +6.27  998 |  Col. of Charleston
 492  Eric Mahaffey             =  +1.94      166  |   +0.66  988 |   +1.28  413 |  +15.77  353 |  Cincinnati
 493  ZZ Clark                  =  +1.94      204  |   +1.14  602 |   +0.80  754 |   +4.39 1180 |  William & Mary
 494  Azavier Robinson          =  +1.94      178  |   +2.32  116 |   -0.38 2118 |  +21.82  132 |  UCLA
 495  Aleks Alston              =  +1.94      205  |   +0.93  754 |   +1.01  596 |   +6.82  956 |  UAB
 496  Mekhi Wallace             =  +1.94       85  |   +1.04  665 |   +0.89  676 |   +6.50  975 |  A&M-Corpus Christi
 497  Eduardo Klafke            =  +1.94      336  |   +2.60   79 |   -0.67 2419 |   +9.30  758 |  Butler
 498  Joe Sterling              =  +1.92      144  |   +1.28  507 |   +0.64  914 |  +24.68   68 |  Texas
 499  Curtis Givens III         =  +1.92      128  |   +0.49 1175 |   +1.44  324 |  +13.88  445 |  Ohio St.
 500  C.J. Cox                  =  +1.92      297  |   +2.30  122 |   -0.38 2120 |   +8.17  849 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Morris Ugusuk             =  +1.92      236  |   +1.58  351 |   +0.33 1253 |  +11.01  635 |  Stony Brook
 502  Sharron Young             =  +1.92      291  |   +0.53 1130 |   +1.39  355 |   +3.41 1279 |  Western Ky.
 503  Kalu Anya                 =  +1.92      138  |   +0.32 1334 |   +1.59  245 |  +20.66  163 |  Virginia
 504  Justin Neely              =  +1.91      167  |   +2.57   83 |   -0.66 2406 |  +10.66  662 |  Colorado
 505  Lino Mark                 =  +1.91      244  |   +1.77  290 |   +0.14 1498 |  +10.85  648 |  Rutgers
 506  Brigham Rogers            =  +1.91      296  |   +0.13 1557 |   +1.78  159 |  +19.70  192 |  Murray St.
 507  Elyjah Freeman            =  +1.91      269  |   +1.07  641 |   +0.84  716 |  +20.86  158 |  Texas
 508  Chris Davis Jr            =  +1.91      345  |   +1.52  376 |   +0.39 1180 |  +10.89  644 |  South Fla.
 509  Jake Fiegen               =  +1.91      319  |   +0.15 1530 |   +1.75  167 |   +9.80  729 |  Villanova
 510  Patrick Wessler           =  +1.91      319  |   +1.67  318 |   +0.24 1383 |   +9.26  761 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Renars Sondors            =  +1.91      167  |   +2.33  113 |   -0.42 2153 |  +13.88  444 |  Wyoming
 512  Jackson Fields            =  +1.90      260  |   +1.72  309 |   +0.18 1446 |   +9.68  733 |  Georgia Tech
 513  Roman Siulepa             =  +1.90      138  |   +0.16 1525 |   +1.74  172 |  +21.43  142 |  Ole Miss
 514  Colben Landrew            =  +1.90      293  |   +0.94  747 |   +0.96  625 |  +10.89  645 |  UConn
 515  Anthony Felesi            =  +1.89      290  |   -0.24 1964 |   +2.13   83 |  +14.37  419 |  Oklahoma St.
 516  Reed Bailey               =  +1.89      140  |   +0.81  853 |   +1.08  551 |  +19.50  201 |  St. John's (NY)
 517  Preston Squire            =  +1.89      226  |   +0.28 1382 |   +1.60  240 |   +7.78  877 |  Bowling Green
 518  Dylan Ducommun            =  +1.89      225  |   +0.96  725 |   +0.92  648 |   +2.09 1411 |  Buffalo
 519  Jaxon Prunty              =  +1.88      108  |   +1.27  512 |   +0.61  942 |   +8.61  822 |  Western Caro.
 520  Xavier Edmonds            =  +1.88      270  |   +0.99  698 |   +0.90  672 |  +14.72  402 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Khaden Bennett            =  +1.88      294  |   +1.55  362 |   +0.33 1260 |  +12.40  540 |  Wyoming
 522  Billy Richmond III        =  +1.88      313  |   +1.41  430 |   +0.46 1099 |  +11.93  569 |  Arkansas
 523  Luca Vincini              =  +1.87      133  |   +0.83  835 |   +1.04  581 |  +17.35  279 |  San Diego St.
 524  Efe Demirel               =  +1.87      264  |   +0.53 1135 |   +1.34  377 |  +11.80  583 |  Grand Canyon
 525  Legend Smiley             =  +1.86      289  |   +2.43  101 |   -0.56 2310 |  +17.82  253 |  Oregon St.
 526  Andrew Meadow             =  +1.86      261  |   +1.94  224 |   -0.08 1764 |   +6.88  953 |  Oregon
 527  Daniel Jacobsen           =  +1.86      314  |   +1.73  302 |   +0.13 1510 |   +7.99  861 |  Purdue
 528  Ilija Milijasevic         =  +1.86      252  |   +1.24  537 |   +0.63  931 |  +11.58  596 |  Wright St.
 529  Acen Jimenez              =  +1.86      138  |   +1.35  471 |   +0.51 1043 |   +9.98  717 |  Dartmouth
 530  Cameron Williams          =  +1.86       79  |   +0.54 1110 |   +1.32  392 |  +26.67   44 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Braden Pierce             =  +1.85      177  |   +0.47 1193 |   +1.38  358 |   +9.07  785 |  Col. of Charleston
 532  Elias Rapieque            =  +1.83      165  |   -0.71 2451 |   +2.54   41 |   +8.82  806 |  Loyola Chicago
 533  Sekou Konneh              =  +1.83      212  |   +1.80  271 |   +0.03 1632 |  +12.96  492 |  San Diego
 534  Matthew Willenborg        =  +1.83      257  |   +1.30  499 |   +0.53 1025 |   +5.31 1096 |  Cal St. Fullerton
 535  Chase Thompson            =  +1.83      294  |   +0.22 1453 |   +1.61  237 |   +5.88 1042 |  Clemson
 536  Koree Cotton              =  +1.83      245  |   +0.20 1474 |   +1.62  229 |  +15.66  357 |  DePaul
 537  Andrew Alekseyenko        =  +1.83      234  |   +0.51 1146 |   +1.32  394 |   +1.22 1478 |  Colgate
 538  Mekhi Lowery              =  +1.82      249  |   +0.95  733 |   +0.87  695 |   +9.21  769 |  UIC
 539  Blue Cain                 =  +1.82      317  |   +0.95  735 |   +0.87  691 |   +7.43  910 |  Georgia
 540  Boden Kapke               =  +1.82      221  |   +1.46  401 |   +0.36 1229 |  +16.09  338 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Thomas Bassong            =  +1.82      211  |   +0.68  969 |   +1.14  503 |  +12.37  543 |  Mississippi St.
 542  Sader Servilus            =  +1.82      118  |   +0.50 1156 |   +1.32  395 |  +12.82  506 |  Valparaiso
 543  Jaden Bailes              =  +1.82      172  |   +0.74  906 |   +1.07  557 |  +15.36  369 |  Seattle U
 544  Trent Perry               =  +1.81      128  |   +2.18  151 |   -0.36 2103 |  +17.59  267 |  Kansas
 545  Zach Philipkoski          =  +1.81      286  |   +1.51  382 |   +0.31 1289 |  +12.07  561 |  St. Bonaventure
 546  Dominick Stewart          =  +1.81      292  |   +1.03  678 |   +0.78  772 |   +6.34  989 |  Richmond
 547  Justin Pippen             =  +1.81      313  |   +2.14  164 |   -0.33 2052 |   +7.84  873 |  Ohio St.
 548  Nordin Kapic              =  +1.81      294  |   +1.51  381 |   +0.30 1302 |   +2.23 1397 |  Campbell
 549  Amani Hansberry           =  +1.81      292  |   +2.13  166 |   -0.32 2048 |  +12.92  497 |  Virginia Tech
 550  DANIEL.JAMES              =  +1.81      112  |   +0.65 1001 |   +1.16  485 |  +11.10  626 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Derin Saran               =  +1.80      306  |   +2.64   72 |   -0.84 2571 |   +6.24 1004 |  Richmond
 552  Kobi Pearson              =  +1.80      123  |   +0.80  860 |   +1.00  603 |  +13.29  472 |  SFA
 553  Elzie Harrington          =  +1.79      284  |   +1.16  587 |   +0.63  922 |  +12.27  547 |  San Diego St.
 554  KJ Younger                =  +1.79      166  |   +0.39 1264 |   +1.40  350 |  +18.12  239 |  Texas St.
 555  Chris Howell              =  +1.79      166  |   +1.23  540 |   +0.56  999 |  +13.45  463 |  New Mexico
 556  Magoon Gwath              =  +1.79      186  |   -0.14 1835 |   +1.92  129 |  +17.57  268 |  DePaul
 557  Bobby Durkin              =  +1.79      265  |   +1.40  438 |   +0.39 1189 |  +11.09  628 |  Minnesota
 558  Jack Benter               =  +1.79      270  |   +1.33  483 |   +0.45 1108 |   +9.02  788 |  Purdue
 559  Jax Kerr                  =  +1.79      150  |   +1.62  338 |   +0.17 1468 |  +18.37  233 |  Saint Louis
 560  Ofri Naveh                =  +1.78      253  |   +0.95  738 |   +0.84  718 |   +3.70 1244 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Money Williams            =  +1.78      259  |   +1.36  467 |   +0.43 1141 |  +11.87  578 |  Boston College
 562  Aden Holloway             =  +1.78      280  |   +1.59  348 |   +0.19 1439 |   +3.71 1243 |  Alabama
 563  DeWayne Brown II          =  +1.78      298  |   +0.13 1550 |   +1.65  213 |   +6.99  947 |  Tennessee
 564  Teodor Simic              =  +1.78      165  |   +0.88  790 |   +0.90  673 |   +6.50  977 |  UT Arlington
 565  Grant Randall             =  +1.78      316  |   +1.26  520 |   +0.52 1032 |   +7.40  914 |  Dayton
 566  Jonathan Barton           =  +1.78      166  |   -0.65 2397 |   +2.42   50 |  +10.49  679 |  Towson
 567  Jaden Brown               =  +1.77      119  |   +0.16 1518 |   +1.61  233 |  +12.65  523 |  Fairfield
 568  Niccolo Moretti           =  +1.77      291  |   +1.40  435 |   +0.36 1217 |  +10.60  666 |  Lamar University
 569  Denton Forsythe           =  +1.76      117  |   +0.72  928 |   +1.04  577 |  +16.38  319 |  Tulsa
 570  Jace Whiting              =  +1.75      218  |   +1.46  402 |   +0.30 1309 |  +10.35  687 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Ade Popoola               =  +1.75      245  |   +0.84  830 |   +0.91  660 |  +14.07  430 |  DePaul
 572  Brayden Fagbemi           =  +1.75       97  |   +0.20 1485 |   +1.55  258 |  +16.52  315 |  UC Davis
 573  Iyran Francis Jr.         =  +1.75      182  |   +1.09  630 |   +0.66  887 |   +8.99  794 |  Louisiana Tech
 574  Terry Copeland Jr.        =  +1.75      133  |   +0.08 1606 |   +1.66  207 |  +17.21  286 |  Seton Hall
 575  Shane Pendergrass         =  +1.75      150  |   +0.81  856 |   +0.94  641 |  +18.42  230 |  George Mason
 576  Derwin Hodge              =  +1.74      160  |   +0.58 1067 |   +1.16  482 |   +4.31 1192 |  South Carolina St.
 577  Marcus Spears Jr.         =  +1.74      240  |   +0.25 1425 |   +1.49  291 |  +20.08  179 |  Texas
 578  Braeden Shrewsberry       =  +1.73      373  |   +2.36  110 |   -0.63 2382 |  +10.70  657 |  Notre Dame
 579  Zach Bleshoy              =  +1.73      223  |   +1.74  301 |   -0.00 1667 |   +7.55  897 |  Chattanooga
 580  Emmanuel Kanga            =  +1.73      189  |   +0.36 1293 |   +1.37  362 |  +16.34  324 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Ayden Evans               =  +1.73      236  |   +0.13 1554 |   +1.60  241 |   +1.17 1483 |  Maine
 582  Isaiah Henry              =  +1.73      308  |   +1.28  509 |   +0.45 1109 |   -2.55 1848 |  Queens (NC)
 583  Mike Nwoko                =  +1.73      243  |   +0.50 1158 |   +1.23  438 |  +12.99  490 |  Xavier
 584  Styles Phipps             =  +1.73      284  |   +0.43 1236 |   +1.30  406 |  +12.25  549 |  Nevada
 585  Chris Loofe               =  +1.72      194  |   +0.65  996 |   +1.07  561 |  +11.41  609 |  Tulsa
 586  Brooklyn Hicks            =  +1.72      302  |   +0.58 1081 |   +1.14  495 |   +2.39 1376 |  CSUN
 587  CJ Shaw                   =  +1.72      219  |   +0.25 1428 |   +1.47  305 |  +14.78  399 |  UC Santa Barbara
 588  Jaylen Lawal              =  +1.71      233  |   +0.58 1076 |   +1.14  508 |  +10.13  705 |  Tulsa
 589  Promis N'Landu            =  +1.71      186  |   +0.61 1048 |   +1.10  527 |  +21.90  130 |  George Washington
 590  Max Weisbrod              =  +1.71      340  |   +3.38   21 |   -1.67 3120 |   +4.98 1133 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Jakub Szumert             =  +1.71      254  |   +0.29 1372 |   +1.42  337 |  +15.47  366 |  SMU
 592  Peyton McCollum           =  +1.71      128  |   +1.90  236 |   -0.19 1913 |  +19.04  214 |  Iowa
 593  Qayden Samuels            =  +1.70      232  |   +1.83  261 |   -0.12 1827 |   +6.02 1031 |  Alabama
 594  Kyle Jorgensen            =  +1.70      321  |   +0.63 1018 |   +1.07  558 |   +5.62 1065 |  Colorado St.
 595  Nikola Dzepina            =  +1.70      294  |   +1.05  651 |   +0.65  904 |   +7.51  902 |  Washington
 596  Tavari Johnson            =  +1.69      264  |   +1.37  449 |   +0.32 1269 |   +5.41 1082 |  Col. of Charleston
 597  Jayden Tyler              =  +1.69      140  |   +0.54 1116 |   +1.15  490 |   +4.29 1193 |  Youngstown St.
 598  Joshua Dent               =  +1.69      412  |   +1.82  263 |   -0.13 1832 |   +8.08  856 |  Saint Mary's (CA)
 599  Chris Johnson             =  +1.69      257  |   +1.45  407 |   +0.24 1376 |  +17.61  265 |  Oregon St.
 600  Anthony Ponga             =  +1.69      250  |   +1.30  495 |   +0.38 1193 |   +4.36 1186 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Martin Kheil              =  +1.69      166  |   -0.31 2042 |   +2.00  110 |   +9.81  728 |  Iona
 602  Jimmy Oladokun Jr.        =  +1.68      245  |   +0.16 1521 |   +1.53  275 |   +7.55  898 |  Rice
 603  Isaia Howard              =  +1.68      220  |   +1.47  398 |   +0.21 1410 |  +11.99  565 |  Iowa
 604  RJ Johnson                =  +1.68      247  |   +0.26 1409 |   +1.43  332 |  +10.36  686 |  Mississippi St.
 605  Dorian Finister           =  +1.68      204  |   -0.02 1700 |   +1.71  187 |  +10.19  698 |  Charlotte
 606  T.O. Barrett              =  +1.68      130  |   -0.37 2115 |   +2.06  101 |  +23.01  101 |  Vanderbilt
 607  Logan Imes                =  +1.68      250  |   +0.70  953 |   +0.98  614 |  +10.73  656 |  Notre Dame
 608  Tristan Vukotic           =  +1.68      106  |   +1.21  560 |   +0.47 1090 |  +13.54  459 |  Rice
 609  Kanon Catchings           =  +1.68      289  |   +0.39 1258 |   +1.29  412 |   +6.79  959 |  Georgia
 610  Ishan Sharma              =  +1.68      297  |   +1.77  293 |   -0.09 1783 |  +10.86  646 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Max Vanlaningham          =  +1.68      112  |   +0.23 1445 |   +1.45  318 |   +3.95 1223 |  Long Beach St.
 612  DeMarcus Surratt          =  +1.68      201  |   +0.97  717 |   +0.71  844 |   +0.01 1590 |  Bellarmine
 613  Will Felton               =  +1.68      188  |   +0.17 1512 |   +1.51  280 |  +10.06  711 |  N.C. A&T
 614  Braydon Hawthorne         =  +1.68      161  |   +1.04  662 |   +0.63  920 |  +11.66  593 |  Kentucky
 615  James Scott               =  +1.67      275  |   +1.22  549 |   +0.45 1122 |   +8.04  858 |  Georgia
 616  Joey Chammaa              =  +1.67      343  |   +0.81  858 |   +0.86  698 |   +6.72  965 |  San Jose St.
 617  Cord Stansberry           =  +1.67       95  |   +1.05  652 |   +0.61  943 |  +19.20  209 |  Missouri
 618  Ben Kopetzki              =  +1.67      281  |   +0.67  977 |   +1.00  606 |   +2.34 1384 |  App State
 619  Filip Petkovski           =  +1.66      221  |   +0.69  958 |   +0.97  618 |   +7.45  909 |  UT Martin
 620  Skyy Clark                =  +1.66      327  |   +1.73  306 |   -0.07 1748 |  +16.97  299 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Efeosa Oliogu-Elabor      =  +1.66      208  |   +0.64 1012 |   +1.02  590 |  +16.93  302 |  George Mason
 622  Tyler Bike                =  +1.66      366  |   +0.34 1318 |   +1.32  386 |   +0.11 1583 |  New Hampshire
 623  Connor Igoe               =  +1.65      326  |   -0.09 1797 |   +1.74  170 |   +7.25  922 |  Columbia
 624  Jovan Milicevic           =  +1.65      277  |   +0.49 1173 |   +1.16  483 |  +12.69  518 |  Xavier
 625  Nolan Minessale           =  +1.65      184  |   -0.03 1711 |   +1.68  197 |  +19.12  212 |  Marquette
 626  Samis Calderon            =  +1.64      242  |   +0.10 1588 |   +1.54  269 |   +9.61  738 |  Butler
 627  Mekhi Mason               =  +1.64      329  |   +1.17  585 |   +0.47 1094 |   +7.16  932 |  San Jose St.
 628  Kaden Gumbs               =  +1.63      226  |   +0.88  789 |   +0.75  804 |  +19.52  199 |  Texas St.
 629  Josh Pascarelli           =  +1.63      364  |   +0.34 1314 |   +1.29  410 |   +3.59 1256 |  Colorado St.
 630  Elisee Assui              =  +1.63      239  |   +1.14  595 |   +0.48 1070 |  +13.52  460 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Jackson Keith             =  +1.63      216  |   +0.81  855 |   +0.82  744 |  +13.70  451 |  Davidson
 632  Koren Johnson             =  +1.62      144  |   +0.23 1440 |   +1.39  357 |   +9.94  719 |  Portland St.
 633  Justin Nordin             =  +1.62      126  |   +0.21 1469 |   +1.42  340 |   +0.96 1496 |  Navy
 634  Jelani Hamilton           =  +1.62      229  |   +2.13  165 |   -0.51 2256 |   +5.29 1099 |  Fla. Atlantic
 635  Brewer Carruth            =  +1.62      111  |   -0.07 1759 |   +1.69  195 |   +4.34 1188 |  Southern Miss.
 636  Juslin Bodo Bodo          =  +1.62      150  |   +1.14  596 |   +0.47 1084 |  +18.11  241 |  Baylor
 637  Jordy Barnes              =  +1.61      287  |   +0.51 1142 |   +1.10  535 |   +3.99 1215 |  Utah Valley
 638  Jayden Thomas             =  +1.61      159  |   +0.66  987 |   +0.95  631 |   +3.20 1300 |  North Dakota
 639  TJ Nadeau                 =  +1.61      294  |   +1.06  642 |   +0.54 1013 |   +3.80 1237 |  Tulane
 640  Tahaad Pettiford          =  +1.61      212  |   +1.50  386 |   +0.10 1552 |  +12.03  563 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Aiden Argabright          =  +1.60      296  |   +0.77  885 |   +0.83  724 |   +6.30  993 |  Richmond
 642  Jaland Lowe               =  +1.60      383  |   +1.86  248 |   -0.26 1979 |  +10.39  685 |  Georgetown
 643  Terrence Hill Jr.         =  +1.60      284  |   +0.03 1657 |   +1.57  255 |   +7.62  889 |  Tennessee
 644  Ben Defty                 =  +1.60      178  |   +0.33 1326 |   +1.26  423 |  +17.77  256 |  Arizona St.
 645  Jaxson Thompson           =  +1.59      292  |   +1.51  383 |   +0.09 1575 |   +6.17 1012 |  Rice
 646  Jake Wilkins              =  +1.59      259  |   +1.23  543 |   +0.36 1219 |   +9.33  757 |  California
 647  Sam Brown                 =  +1.59      319  |   +0.84  831 |   +0.75  808 |  +12.30  546 |  Davidson
 648  Alex Dickeson             =  +1.59      252  |   +0.96  729 |   +0.63  925 |   +7.76  878 |  Colorado
 649  Isaiah Sy                 =  +1.58      203  |   -0.15 1854 |   +1.73  176 |  +12.65  522 |  San Diego St.
 650  Matas Buteliauskas        =  +1.58       91  |   -0.29 2020 |   +1.87  138 |  +10.11  707 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Nolan Adekunle            =  +1.58      242  |   +1.21  558 |   +0.37 1215 |  +18.30  235 |  Virginia
 652  Christian Jeffrey         =  +1.57      209  |   -0.68 2419 |   +2.25   68 |   +8.89  801 |  Loyola Chicago
 653  Jamari McDowell           =  +1.57      251  |   +2.18  152 |   -0.61 2363 |  +12.79  509 |  Wake Forest
 654  Eetu Heinonen             =  +1.57      108  |   +0.11 1583 |   +1.46  309 |  +20.01  181 |  Davidson
 655  AJ Levine                 =  +1.57      127  |   +0.45 1207 |   +1.12  518 |   +8.95  796 |  Penn
 656  Dorian Grosber            =  +1.56      389  |   +1.03  671 |   +0.53 1027 |   +0.08 1584 |  Northeastern
 657  Zaide Lowery              =  +1.56      198  |   -0.15 1858 |   +1.72  182 |   +8.68  817 |  Dayton
 658  Riccardo Greppi           =  +1.56      169  |   -0.17 1884 |   +1.74  174 |   +0.44 1552 |  Sam Houston
 659  Austin Herro              =  +1.56      198  |   +1.40  437 |   +0.16 1470 |   +5.97 1035 |  St. Thomas (MN)
 660  Fedor Zugic               =  +1.56      213  |   +0.42 1239 |   +1.14  496 |  +10.58  668 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Jordan Frison             =  +1.56      254  |   +1.66  323 |   -0.10 1805 |  +10.68  660 |  Wichita St.
 662  King Grace                =  +1.56      184  |   +1.72  311 |   -0.16 1864 |  +11.74  586 |  Mississippi St.
 663  Rikus Schulte             =  +1.55      178  |   +1.05  656 |   +0.50 1051 |  +12.94  494 |  Fordham
 664  Ruben Dominguez           =  +1.55      191  |   -0.43 2166 |   +1.98  116 |  +15.97  342 |  Xavier
 665  Makaih Williams           =  +1.55      173  |   +1.16  588 |   +0.39 1185 |  +15.91  346 |  Grand Canyon
 666  Cade Norris               =  +1.55      252  |   +1.79  283 |   -0.24 1956 |   +2.38 1377 |  Samford
 667  Elliot Cadeau             =  +1.55      348  |   +0.32 1342 |   +1.23  440 |   +6.33  990 |  Michigan
 668  Davion Hill               =  +1.54      240  |   +2.07  187 |   -0.53 2272 |  +10.75  653 |  San Diego
 669  Gavin Sykes               =  +1.54      253  |   +0.20 1478 |   +1.34  379 |  +12.46  537 |  TCU
 670  Mark Mitchell             =  +1.54      242  |   +1.57  354 |   -0.03 1701 |  +16.34  323 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Jimmie Williams           =  +1.54      202  |   +0.94  745 |   +0.60  950 |   +9.99  716 |  Ohio St.
 672  Jaquay Randolph           =  +1.54      320  |   +1.23  547 |   +0.31 1282 |   +0.49 1542 |  Portland St.
 673  Amare Bynum               =  +1.54      351  |   +1.88  244 |   -0.34 2060 |   +7.26  920 |  Ohio St.
 674  Michael Mora              =  +1.53      202  |   +0.65 1002 |   +0.88  683 |  +13.39  466 |  Wyoming
 675  Josh Gatete               =  +1.53      189  |   +0.98  707 |   +0.55 1001 |   +5.66 1061 |  Air Force
 676  Adrian Myers              =  +1.53      257  |   +0.44 1217 |   +1.09  542 |   +7.98  862 |  James Madison
 677  Tyler Johnson             =  +1.53      224  |   +0.27 1395 |   +1.26  425 |  +12.71  514 |  Virginia Tech
 678  Jayden Jones              =  +1.53      187  |   -0.12 1823 |   +1.65  211 |   +1.95 1424 |  Tennessee St.
 679  JaQualon "JQ" Roberts     =  +1.52      134  |   +0.43 1231 |   +1.09  538 |  +16.58  314 |  Davidson
 680  Bruno Alocen              =  +1.52      163  |   +0.31 1349 |   +1.21  455 |   +9.00  790 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  RJ Smith                  =  +1.52      182  |   -0.15 1852 |   +1.67  201 |  +14.28  424 |  UC Santa Barbara
 682  Eli Herbert               =  +1.52      228  |   +1.56  357 |   -0.04 1713 |   +4.53 1169 |  Liberty
 683  Tyler Perkins             =  +1.52      321  |   -0.12 1818 |   +1.64  221 |   +8.10  855 |  Villanova
 684  Brady Dunlap              =  +1.52      163  |   +0.25 1420 |   +1.27  421 |  +10.57  671 |  Georgia
 685  BJ Plummer                =  +1.51      208  |   +0.03 1651 |   +1.48  298 |   -0.39 1623 |  North Florida
 686  Isaiah Brown              =  +1.51      138  |   +0.96  724 |   +0.54 1010 |  +14.01  434 |  Florida
 687  Rashad King               =  +1.51      386  |   +0.74  904 |   +0.76  788 |   -0.05 1598 |  Northeastern
 688  Brogan Madson             =  +1.51      205  |   +1.25  528 |   +0.26 1354 |   +7.17  930 |  St. Thomas (MN)
 689  Cooper Bowser             =  +1.51      266  |   -0.07 1766 |   +1.58  249 |  +12.61  525 |  Arkansas
 690  Tariq Francis             =  +1.51      240  |   +1.38  448 |   +0.13 1514 |   +9.45  750 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Grayson Grove             =  +1.50      207  |   +1.68  317 |   -0.17 1880 |  +11.47  605 |  Minnesota
 692  Dominic Eason             =  +1.50      219  |   +1.19  576 |   +0.32 1277 |   +8.18  847 |  Lamar University
 693  Davion Hannah             =  +1.50      130  |   -0.23 1949 |   +1.73  177 |  +19.26  208 |  South Carolina
 694  Lathan Sommerville        =  +1.50      164  |   +1.68  316 |   -0.17 1884 |   +9.30  759 |  Washington
 695  Ahmere Carson             =  +1.50      258  |   +1.03  676 |   +0.47 1088 |   -0.09 1604 |  Green Bay
 696  Brant Byers               =  +1.50      232  |   +0.06 1629 |   +1.44  325 |   +6.97  951 |  Penn St.
 697  Parker Robinson           =  +1.50      123  |   +1.24  536 |   +0.26 1352 |  +20.74  160 |  Oklahoma St.
 698  Dominik Robinson          =  +1.49      132  |   +1.33  482 |   +0.16 1472 |   +4.35 1187 |  Washington St.
 699  CJ O'Hara                 =  +1.49      266  |   +0.76  892 |   +0.73  820 |  +10.43  680 |  Wright St.
 700  Corey Stephenson          =  +1.48      264  |   +0.17 1513 |   +1.32  389 |  +16.97  300 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Lamine Niang              =  +1.48       88  |   +0.24 1435 |   +1.24  428 |  +10.85  647 |  CSUN
 702  Bubz Alvarez              =  +1.48      187  |   +0.76  890 |   +0.72  833 |   +7.46  908 |  Houston Christian
 703  Eli Shetlar               =  +1.48      200  |   +0.28 1385 |   +1.20  466 |   +6.15 1016 |  Drake
 704  Luke Wilson               =  +1.48      195  |   +0.92  767 |   +0.56  992 |  +10.94  639 |  Syracuse
 705  Mervedi Miteo             =  +1.48       88  |   +1.09  629 |   +0.39 1187 |  +17.83  252 |  Rutgers
 706  Kennard Davis Jr.         =  +1.48      293  |   +0.44 1211 |   +1.03  585 |  +13.40  465 |  Missouri
 707  Chuck Bailey III          =  +1.48      240  |   +1.04  668 |   +0.44 1131 |   +9.14  774 |  Delaware
 708  PJ Haggerty               =  +1.47      322  |   +0.16 1519 |   +1.31  397 |  +10.99  637 |  Texas A&M
 709  Tyler Jackson             =  +1.47      130  |   +0.99  693 |   +0.48 1080 |   -1.23 1697 |  Hampton
 710  Avantae Parker            =  +1.47      281  |   +0.65 1005 |   +0.82  738 |   -1.22 1695 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Ian Jackson               =  +1.47      314  |   +0.55 1099 |   +0.91  654 |  +15.21  379 |  St. John's (NY)
 712  Jan Vide                  =  +1.46       98  |   +0.08 1601 |   +1.38  360 |  +20.39  171 |  Virginia
 713  Chadlyn Traylor           =  +1.46      226  |   +0.96  731 |   +0.51 1044 |  +12.48  534 |  Wright St.
 714  Josiah Sanders            =  +1.46       99  |   +1.34  476 |   +0.12 1522 |   -0.00 1595 |  Montana
 715  Tanner Toolson            =  +1.46      293  |   +1.94  225 |   -0.47 2208 |  +13.59  456 |  TCU
 716  Kaia Isaac                =  +1.46      219  |   -0.47 2227 |   +1.93  124 |   +0.74 1515 |  Portland
 717  Riley Kugel               =  +1.46      261  |   +1.77  294 |   -0.31 2030 |   +7.40  913 |  UCF
 718  Kobe McDowell-White       =  +1.46      267  |   +1.54  366 |   -0.08 1775 |   +5.18 1107 |  Chattanooga
 719  Michael Zanoni            =  +1.46      367  |   +1.47  400 |   -0.01 1674 |   +3.90 1230 |  Penn
 720  M.J. Wardlow              =  +1.46      171  |   +1.54  371 |   -0.08 1765 |   +9.13  776 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Kory Mincy                =  +1.46      286  |   +0.32 1341 |   +1.14  506 |  +12.22  554 |  South Carolina
 722  Sammy Jackson             =  +1.45       78  |   +0.09 1600 |   +1.37  364 |  +23.06   99 |  VCU
 723  Trey McKenney             =  +1.45      367  |   +2.22  141 |   -0.76 2506 |   +5.10 1112 |  Michigan
 724  Darrel Yepdo              =  +1.45      163  |   +1.09  627 |   +0.36 1226 |   +4.11 1207 |  Vermont
 725  Elijah Price              =  +1.44      299  |   +1.11  619 |   +0.34 1249 |  +10.57  670 |  Nevada
 726  Jachai Cantave            =  +1.43       78  |   -0.12 1820 |   +1.55  259 |  +10.27  693 |  New Mexico St.
 727  Victor Payne              =  +1.43      141  |   +0.88  795 |   +0.56  998 |   +5.30 1097 |  Central Conn. St.
 728  Quan Lax                  =  +1.43      142  |   +1.43  418 |   +0.01 1663 |   -1.80 1768 |  North Ala.
 729  Davante Hackett           =  +1.43      193  |   +1.22  553 |   +0.21 1413 |   +7.49  906 |  Tennessee Tech
 730  Tylen Riley               =  +1.43      176  |   +0.86  812 |   +0.57  982 |  +12.69  519 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Diego Trejo-Delgado       =  +1.43      162  |   +0.98  709 |   +0.45 1121 |   +2.09 1410 |  Idaho
 732  Teagan Moore              =  +1.42      279  |   +0.48 1180 |   +0.94  639 |   +3.31 1287 |  Western Ky.
 733  Rob Dockery               =  +1.42      236  |   +0.24 1437 |   +1.18  473 |   +4.39 1179 |  La Salle
 734  Rob Lee Jr.               =  +1.42      225  |   +1.06  645 |   +0.36 1228 |   +7.64  887 |  Western Mich.
 735  Jermaine Washington       =  +1.42      259  |   +0.65  998 |   +0.77  786 |   -2.35 1825 |  New Mexico St.
 736  Michael Marcus Jr.        =  +1.42       85  |   +0.99  696 |   +0.43 1138 |  +23.05  100 |  George Mason
 737  Roor Akhuar               =  +1.42      199  |   +0.33 1327 |   +1.08  549 |  +11.26  616 |  Fordham
 738  Kajus Kublickas           =  +1.41      268  |   +0.50 1152 |   +0.91  656 |   +1.09 1489 |  South Dakota
 739  Garrett Johnson           =  +1.41      292  |   +1.77  287 |   -0.36 2099 |  +10.40  682 |  South Fla.
 740  DaKari Spear              =  +1.41      127  |   -1.40 2967 |   +2.81   23 |  +23.65   90 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Derek Rollins             =  +1.40      127  |   +0.62 1037 |   +0.78  773 |   +1.26 1475 |  Lindenwood
 742  Pietro Iannuzzi           =  +1.40       77  |   +0.33 1323 |   +1.07  567 |  +12.49  533 |  CSU Bakersfield
 743  Halvine Dzellat           =  +1.40      257  |   +0.11 1580 |   +1.29  409 |  +12.60  527 |  Seattle U
 744  Malachi Moreno            =  +1.40      281  |   +2.19  147 |   -0.79 2534 |   +6.66  968 |  Kentucky
 745  Willie Piggott Jr         =  +1.40       79  |   +0.57 1084 |   +0.82  735 |   +7.17  928 |  Troy
 746  Joson Sanon               =  +1.40      187  |   +1.33  481 |   +0.06 1603 |  +15.14  386 |  West Virginia
 747  Jonovan Wilkinson         =  +1.40      181  |   +1.09  625 |   +0.30 1300 |   +7.18  927 |  St. Thomas (MN)
 748  Fynn Lastring             =  +1.39      166  |   +0.64 1013 |   +0.76  793 |   +8.59  823 |  New Mexico
 749  Kachi Nzeh                =  +1.39      252  |   +0.39 1259 |   +1.00  602 |   +6.51  974 |  Delaware
 750  Pop Isaacs                =  +1.39      297  |   +0.70  955 |   +0.70  853 |   +8.72  812 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Augustinas Kiudulas       =  +1.39      220  |   -0.08 1776 |   +1.47  306 |   +8.53  826 |  Western Mich.
 752  David Tubek               =  +1.38      223  |   +0.53 1125 |   +0.85  709 |   -1.63 1748 |  USC Upstate
 753  Khoi Thurmon              =  +1.38      137  |   +0.06 1628 |   +1.32  387 |  +10.25  694 |  Old Dominion
 754  Elijah Jones              =  +1.38      196  |   +0.31 1348 |   +1.07  566 |  +15.51  365 |  George Mason
 755  Darren Buchanan Jr.       =  +1.38      232  |   +0.79  867 |   +0.59  964 |   +9.13  775 |  Rutgers
 756  Tate Sage                 =  +1.38      196  |   +0.84  829 |   +0.54 1017 |  +13.13  484 |  Iowa
 757  Jalen Pitre               =  +1.38      141  |   +0.91  772 |   +0.47 1095 |   +3.04 1316 |  Buffalo
 758  Derrion Reid              =  +1.38      298  |   +0.16 1528 |   +1.22  446 |   +8.94  797 |  Oklahoma
 759  Kavien Jones              =  +1.38      138  |   +0.40 1255 |   +0.98  617 |   +6.09 1025 |  Tennessee St.
 760  Nils Cooper               =  +1.38      242  |   +0.34 1312 |   +1.04  580 |   +5.72 1054 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Caleb Sanders             =  +1.38      325  |   +2.67   70 |   -1.29 2930 |   +3.61 1252 |  Tennessee Tech
 762  Kai Shinholster           =  +1.37      151  |   +0.48 1183 |   +0.89  675 |   +6.14 1017 |  Minnesota
 763  Ben Bradford              =  +1.37      261  |   +0.66  982 |   +0.71  845 |   +4.72 1154 |  Col. of Charleston
 764  EJ Horton                 =  +1.37      103  |   -1.07 2749 |   +2.44   49 |  +14.37  418 |  North Texas
 765  Troy Plumtree             =  +1.37      117  |   +2.12  169 |   -0.75 2499 |   +0.43 1554 |  Cal Poly
 766  Frankquon Sherman         =  +1.36      198  |   +0.24 1432 |   +1.12  521 |  +14.52  413 |  High Point
 767  Trent Mosquera            =  +1.36      286  |   +1.42  425 |   -0.06 1733 |   +5.15 1108 |  Tennessee Tech
 768  DJ Hudson                 =  +1.35       78  |   +1.18  579 |   +0.17 1458 |  +15.95  344 |  UIC
 769  Donovan Criss             =  +1.35      145  |   +0.37 1285 |   +0.98  613 |  +13.79  450 |  UTEP
 770  Arne Osojnik              =  +1.35      105  |   -0.29 2013 |   +1.64  218 |   +1.93 1426 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Jaxon Johnson             =  +1.35      135  |   +0.71  937 |   +0.64  913 |   +8.23  844 |  Utah
 772  Brad Longcor III          =  +1.35      281  |   +1.50  388 |   -0.15 1848 |   +8.17  850 |  Santa Clara
 773  Kobi Williams             =  +1.35      197  |   +0.94  743 |   +0.41 1159 |   +9.12  778 |  Tulsa
 774  Arness Lawson             =  +1.35      178  |   +0.80  863 |   +0.55 1008 |  +10.40  684 |  Duquesne
 775  Kaleb Banks               =  +1.35      136  |   -0.05 1736 |   +1.40  352 |  +10.32  689 |  Tulsa
 776  Rene D'Amelio             =  +1.35      164  |   +0.25 1419 |   +1.10  536 |   +4.03 1214 |  California Baptist
 777  Drew Cooper               =  +1.35      131  |   +0.86  816 |   +0.49 1063 |   -2.40 1832 |  Southeast Mo. St.
 778  Devin Royal               =  +1.35      315  |   +0.46 1202 |   +0.89  682 |   +8.74  809 |  Villanova
 779  Braeden Carrington        =  +1.35      282  |   +0.90  781 |   +0.45 1115 |   +6.09 1026 |  Wisconsin
 780  Tanner Davis              =  +1.34      100  |   +1.21  562 |   +0.14 1504 |  +11.27  615 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Neiko Mundey              =  +1.34       86  |   +0.72  931 |   +0.63  929 |  +24.94   60 |  Texas A&M
 782  Christian Reeves          =  +1.34      109  |   +1.30  498 |   +0.04 1627 |  +16.66  306 |  Kansas
 783  Cooper Campbell           =  +1.34      250  |   +1.43  415 |   -0.09 1791 |   +3.96 1219 |  Liberty
 784  Corneilous Williams       =  +1.34      183  |   +2.17  156 |   -0.82 2565 |   +5.33 1092 |  Memphis
 785  Mason Klabo               =  +1.34      221  |   +1.74  298 |   -0.40 2134 |   +5.60 1066 |  Illinois St.
 786  Alex Lloyd                =  +1.34      117  |   +1.29  505 |   +0.05 1614 |  +19.08  213 |  Florida
 787  Marcus Johnson            =  +1.33      245  |   +1.17  586 |   +0.17 1466 |  +10.67  661 |  South Carolina
 788  Reid Cason                =  +1.32      132  |   +0.61 1051 |   +0.71  842 |  +11.85  582 |  UTEP
 789  Michael Phillips II       =  +1.32      123  |   +0.67  973 |   +0.65  905 |  +22.58  117 |  Marquette
 790  Ben Waller                =  +1.32      147  |   +1.45  405 |   -0.14 1841 |   +1.93 1425 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Ryan Jackson, Jr.         =  +1.32      109  |   +0.94  746 |   +0.38 1200 |  +12.72  513 |  UTEP
 792  Kolton Mitchell           =  +1.31      228  |   +1.54  364 |   -0.23 1950 |   +7.00  944 |  Ohio
 793  Jacolb Fredson-Cole       =  +1.31      337  |   +1.69  314 |   -0.38 2116 |   +5.24 1104 |  Georgia St.
 794  Kam Craft                 =  +1.31      327  |   +1.29  506 |   +0.03 1637 |   +8.29  842 |  Georgia Tech
 795  Terrence Brown            =  +1.31      296  |   +0.50 1162 |   +0.81  751 |   +7.00  943 |  North Carolina
 796  Taylor Bol Bowen          =  +1.30      122  |   +0.92  763 |   +0.38 1197 |  +12.57  529 |  Oregon
 797  Caden Powell              =  +1.30      190  |   +0.65 1003 |   +0.65  902 |  +13.06  487 |  Baylor
 798  Joaquim Boumtje Boumtje   =  +1.30      231  |   +0.19 1490 |   +1.10  526 |  +11.91  572 |  Duke
 799  Jake Wahlin               =  +1.30      247  |   +0.42 1242 |   +0.88  685 |  +12.47  536 |  BYU
 800  Beau Billingsley          =  +1.30      121  |   -0.32 2047 |   +1.61  236 |   +4.32 1190 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Johan Munch               =  +1.30      186  |   +0.82  848 |   +0.48 1078 |  +12.05  562 |  SMU
 802  Malik Reneau              =  +1.29      207  |   +0.99  697 |   +0.30 1296 |  +16.05  341 |  Miami (FL)
 803  Mike James                =  +1.29      322  |   -0.34 2078 |   +1.62  227 |  +10.59  667 |  South Fla.
 804  Armandas Bancevicius      =  +1.29      120  |   +0.21 1465 |   +1.08  553 |   +9.00  791 |  UT Martin
 805  Gage Mayfield             =  +1.29       75  |   +0.07 1622 |   +1.22  450 |  +15.86  347 |  Oklahoma
 806  Nathan De Sousa           =  +1.28      168  |   +1.88  242 |   -0.60 2360 |   +8.58  824 |  Gonzaga
 807  Caleb Foster              =  +1.28      210  |   +0.53 1132 |   +0.75  798 |  +11.56  598 |  Duke
 808  Aaron McBride             =  +1.28      251  |   +0.34 1307 |   +0.94  642 |   +6.17 1014 |  LMU (CA)
 809  Jevon Porter              =  +1.28      313  |   +1.46  403 |   -0.18 1891 |   +4.78 1148 |  LMU (CA)
 810  Will Shaver               =  +1.28      193  |   +0.62 1032 |   +0.66  895 |   +2.78 1343 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Giannos Xanthopoulos      =  +1.28       99  |   -0.52 2276 |   +1.80  154 |   +3.93 1225 |  New Hampshire
 812  Dominick Nelson           =  +1.27      292  |   +0.35 1301 |   +0.92  647 |   +2.73 1346 |  Utah Valley
 813  Lachlan Crate             =  +1.27      214  |   -0.13 1834 |   +1.40  348 |  +18.51  227 |  Murray St.
 814  Kaiden Bailey             =  +1.27      145  |   +0.43 1227 |   +0.84  720 |  +11.68  591 |  Georgia Tech
 815  Chaz Watson               =  +1.27      223  |   +1.19  575 |   +0.08 1585 |   +7.93  865 |  Arkansas St.
 816  Ilia Ermakov              =  +1.27      272  |   +1.06  646 |   +0.20 1424 |  +10.53  674 |  St. Bonaventure
 817  Brayden O'Connor          =  +1.26      290  |   -0.51 2265 |   +1.77  161 |  +13.48  462 |  George Mason
 818  Christian Martin          =  +1.26      109  |   +0.16 1517 |   +1.10  529 |   +7.05  941 |  Massachusetts
 819  Rolyns Aligbe             =  +1.26      165  |   -0.24 1961 |   +1.50  284 |  +15.05  392 |  Xavier
 820  Mark Morano               =  +1.26      164  |   +0.50 1161 |   +0.76  792 |  +15.60  358 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Evan Chatman              =  +1.26      170  |   -0.81 2526 |   +2.07   99 |  +14.59  412 |  Baylor
 822  Deron Rippey Jr.          =  +1.26      109  |   -0.18 1893 |   +1.44  323 |  +17.27  281 |  Duke
 823  Kayde Dotson              =  +1.25      120  |   +0.23 1447 |   +1.02  588 |   +3.19 1302 |  UC San Diego
 824  AJ Bates                  =  +1.25      114  |   +0.13 1565 |   +1.13  512 |  +21.76  135 |  Utah St.
 825  Ty Owens                  =  +1.25      259  |   +1.04  663 |   +0.21 1420 |   +5.01 1124 |  Tennessee Tech
 826  JRob Croy                 =  +1.25      185  |   +1.63  336 |   -0.38 2117 |  +17.17  288 |  Arizona St.
 827  Tyrell Ward               =  +1.25       98  |   +1.12  610 |   +0.13 1515 |  +17.49  271 |  VCU
 828  Marqus Marion             =  +1.25      207  |   +0.34 1313 |   +0.91  665 |   +3.19 1301 |  ETSU
 829  Damarien Yates            =  +1.24      116  |   -0.04 1718 |   +1.28  415 |   -1.05 1681 |  North Ala.
 830  Shane Kirker              =  +1.24      204  |   +1.20  566 |   +0.04 1624 |   -3.86 1980 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Billy White III           =  +1.24      222  |   +2.15  162 |   -0.90 2642 |  +11.71  590 |  SMU
 832  Jerrell Colbert           =  +1.24      118  |   +0.38 1282 |   +0.86  699 |  +12.25  551 |  McNeese
 833  Anthony Brown Jr          =  +1.24      160  |   +0.03 1658 |   +1.21  456 |  +19.51  200 |  Vanderbilt
 834  Mouhamed Sylla            =  +1.23      180  |   +0.66  989 |   +0.57  977 |  +13.33  471 |  West Virginia
 835  Kyran Tilley              =  +1.23      260  |   +0.03 1652 |   +1.20  464 |   +5.38 1085 |  Louisiana Tech
 836  Moussa Konare             =  +1.23      153  |   +0.21 1471 |   +1.02  589 |   +5.00 1128 |  Western Ky.
 837  London Praytor            =  +1.23      122  |   +0.29 1379 |   +0.94  637 |   +1.98 1419 |  Montana St.
 838  Isaac Hawkins             =  +1.23      161  |   +1.42  424 |   -0.19 1909 |   +4.51 1171 |  Utah Valley
 839  Lase Olalere              =  +1.23      234  |   +0.12 1573 |   +1.11  523 |   +2.55 1361 |  Charleston So.
 840  Pharaoh Compton           =  +1.23      130  |   +1.26  516 |   -0.03 1705 |   +7.12  936 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Landon Vanderwarker       =  +1.23      161  |   -0.37 2113 |   +1.60  242 |   +5.96 1036 |  Kent St.
 842  Cole Cloer                =  +1.22      233  |   +0.73  912 |   +0.49 1062 |   +5.14 1111 |  Alabama
 843  Paulius Murauskas         =  +1.22      354  |   +0.98  702 |   +0.24 1380 |  +12.41  539 |  Arizona St.
 844  Sir Issac Herron          =  +1.22      101  |   +0.50 1155 |   +0.72  839 |   +5.69 1059 |  Temple
 845  Josh Omojafo              =  +1.22      232  |   +1.22  548 |   -0.00 1668 |  +10.06  712 |  South Fla.
 846  Gabriel Landeira          =  +1.22      143  |   +0.77  883 |   +0.45 1111 |  +13.69  452 |  Georgetown
 847  Ted Neal                  =  +1.22      153  |   +0.13 1559 |   +1.09  544 |   +4.23 1199 |  App State
 848  Ven-Allen Lubin           =  +1.22      310  |   +0.68  967 |   +0.54 1018 |  +14.05  433 |  NC State
 849  Desmond Kent Jr.          =  +1.21      148  |   +0.94  739 |   +0.27 1342 |   +0.45 1551 |  A&M-Corpus Christi
 850  Todd Brogna               =  +1.21      252  |   -0.16 1865 |   +1.37  363 |   -0.97 1672 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Alex Wilkins              =  +1.21      267  |   +1.30  502 |   -0.09 1779 |   +6.02 1030 |  Kentucky
 852  Shane Cherry              =  +1.21      208  |   +0.90  777 |   +0.31 1287 |   -1.29 1709 |  Mercer
 853  Caleb Embeya              =  +1.21      176  |   +1.11  615 |   +0.09 1565 |   +8.05  857 |  Towson
 854  Drae Vasser               =  +1.21       80  |   +0.51 1143 |   +0.69  855 |   +3.96 1221 |  Eastern Ky.
 855  Will Garlock              =  +1.21      154  |   +0.58 1082 |   +0.63  923 |   +6.79  961 |  Wisconsin
 856  Myles Rigsby              =  +1.20      229  |   -0.20 1917 |   +1.40  346 |   +8.21  845 |  Tulsa
 857  Kaden Johnson             =  +1.20      196  |   +0.06 1626 |   +1.14  502 |   +5.52 1075 |  Eastern Mich.
 858  Jameel Brown              =  +1.20      167  |   -0.28 1998 |   +1.47  302 |   +8.63  821 |  Delaware
 859  Miles Byrd                =  +1.20      342  |   -0.15 1859 |   +1.35  373 |   +8.31  838 |  Providence
 860  Torian Lee                =  +1.20      111  |   +0.29 1377 |   +0.91  659 |   +9.42  754 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Timothy Bollin            =  +1.20      255  |   -0.04 1727 |   +1.24  434 |   +2.37 1380 |  Brown
 862  Luke Gray                 =  +1.19      220  |   +0.51 1144 |   +0.68  868 |   +0.29 1569 |  Oral Roberts
 863  Noah Barnett              =  +1.19      278  |   +2.24  134 |   -1.05 2763 |   +0.21 1576 |  Vermont
 864  Davis Fogle               =  +1.19      340  |   +0.26 1407 |   +0.93  644 |   +6.74  964 |  Gonzaga
 865  Jayden Riley              =  +1.19      104  |   +0.26 1406 |   +0.93  646 |   +3.47 1277 |  SIUE
 866  Ernas Valauskas           =  +1.19      100  |   +0.44 1219 |   +0.75  799 |  +11.57  597 |  Dartmouth
 867  Zach Halligan             =  +1.19      148  |   -0.14 1841 |   +1.33  383 |  +10.58  669 |  Akron
 868  Maxim Klitschko           =  +1.19      143  |   +0.65  997 |   +0.54 1019 |   +7.60  893 |  East Carolina
 869  Josiah Sanders            =  +1.19      254  |   +0.28 1387 |   +0.91  664 |   +6.38  985 |  Colorado
 870  TJ Drain                  =  +1.18      110  |   +1.03  673 |   +0.15 1484 |   +7.91  868 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Jordan Smith Jr           =  +1.18      275  |   +1.89  240 |   -0.70 2444 |   +9.45  749 |  Arkansas
 872  Devin Williams            =  +1.17      181  |   +0.70  949 |   +0.47 1082 |  +11.27  614 |  Seton Hall
 873  Drayton Jones             =  +1.17      270  |   +0.77  887 |   +0.41 1163 |   +8.72  811 |  Butler
 874  Tunde Vahlberg Fasasi     =  +1.17      256  |   +0.74  905 |   +0.43 1137 |   +9.90  722 |  New Mexico
 875  Bangot Dak                =  +1.17      148  |   +0.43 1235 |   +0.74  813 |  +20.24  176 |  Vanderbilt
 876  Brock Mendoza             =  +1.17      152  |   +1.21  563 |   -0.04 1710 |   -0.98 1675 |  Central Mich.
 877  Tyler Doyle               =  +1.17      328  |   +1.04  666 |   +0.13 1518 |   -4.40 2037 |  Bellarmine
 878  Kendyl Sanders            =  +1.17       97  |   +1.16  589 |   +0.01 1661 |  +15.86  348 |  Mississippi St.
 879  Jaylen Benard             =  +1.17      323  |   +1.06  648 |   +0.11 1535 |   +0.53 1539 |  Longwood
 880  Vincent Neugebauer        =  +1.17      219  |   -0.17 1870 |   +1.33  382 |   +3.65 1249 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Dylan Williamson          =  +1.17      293  |   +0.38 1277 |   +0.79  769 |  +11.90  575 |  Rhode Island
 882  Bubu Benjamin             =  +1.16      225  |   +0.29 1369 |   +0.87  694 |   +8.01  859 |  Old Dominion
 883  Trey Pearson              =  +1.16      111  |   -0.04 1724 |   +1.20  461 |  +18.99  217 |  High Point
 884  Kruz McClure              =  +1.16      221  |   -0.84 2544 |   +2.00  108 |  +13.94  440 |  DePaul
 885  Jahmere Tripp             =  +1.16      220  |   +1.25  525 |   -0.09 1792 |  +13.33  470 |  Rhode Island
 886  Jack Janicki              =  +1.16      104  |   +0.69  960 |   +0.47 1091 |  +13.49  461 |  Wisconsin
 887  Brandon Fussell           =  +1.16      112  |   +1.24  535 |   -0.08 1769 |   +5.59 1068 |  Samford
 888  Cameron Lomax             =  +1.16      117  |   +2.05  196 |   -0.90 2632 |  +16.10  337 |  SMU
 889  Anthony Nimani            =  +1.16      246  |   +0.39 1257 |   +0.76  787 |   +5.59 1067 |  Cornell
 890  Roman Domon               =  +1.16      379  |   +0.43 1229 |   +0.72  831 |  +16.35  321 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Brian Harris              =  +1.15       97  |   +0.46 1200 |   +0.69  861 |   +4.50 1172 |  South Carolina St.
 892  Hayden Tibbits            =  +1.15      375  |   +1.45  406 |   -0.30 2022 |   +3.81 1235 |  St. Thomas (MN)
 893  Brandon Jennings          =  +1.15      245  |   +1.85  252 |   -0.70 2442 |   +8.81  807 |  VCU
 894  Gavin Ripp                =  +1.15      287  |   +0.39 1262 |   +0.76  795 |   +5.97 1034 |  Pacific
 895  Jonathan Sanderson        =  +1.15      186  |   +1.09  623 |   +0.05 1613 |  +10.34  688 |  Notre Dame
 896  Miles Rubin               =  +1.15      240  |   +0.62 1030 |   +0.52 1030 |   +7.50  904 |  Tennessee
 897  Kevin Patton Jr.          =  +1.14      200  |   +1.16  590 |   -0.01 1682 |   -5.07 2100 |  Bethune-Cookman
 898  Jeremiah Jackson          =  +1.14      294  |   +1.37  450 |   -0.23 1951 |   +6.17 1011 |  Southern Ill.
 899  Owen Freeman              =  +1.14      126  |   +2.02  205 |   -0.88 2615 |  +12.51  532 |  Auburn
 900  Conrad Luczynski          =  +1.14      132  |   +0.88  796 |   +0.26 1348 |   -2.26 1813 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Kameron Foman             =  +1.14      261  |   +0.57 1083 |   +0.56  990 |   -6.25 2203 |  Chicago St.
 902  Braeden Smith             =  +1.14      380  |   +1.73  307 |   -0.59 2337 |  +10.52  675 |  Notre Dame
 903  Tamiel Green              =  +1.14      149  |   +0.89  787 |   +0.25 1363 |   -0.47 1632 |  Northern Ariz.
 904  Jayson Petty              =  +1.14      261  |   -0.05 1743 |   +1.19  467 |   -3.36 1928 |  Central Mich.
 905  Adrian Wooley             =  +1.14      324  |   +1.36  464 |   -0.22 1941 |   +5.37 1087 |  Louisville
 906  Xabi Lopez                =  +1.14       80  |   +1.41  428 |   -0.28 1997 |   +7.31  918 |  Abilene Christian
 907  Trevon Lewis              =  +1.14      119  |   +0.40 1253 |   +0.73  819 |   -9.42 2485 |  Texas Southern
 908  Damon Howard Jr           =  +1.13       89  |   -0.33 2073 |   +1.47  307 |  +11.96  567 |  Tennessee St.
 909  RaSheed Jones             =  +1.13      160  |   +0.54 1114 |   +0.59  963 |   +9.65  736 |  Rutgers
 910  Darnell Lloyd IV          =  +1.13      154  |   -0.87 2563 |   +1.99  112 |   +5.63 1064 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Arrinten Page             =  +1.12      214  |   +0.63 1023 |   +0.49 1057 |   +8.20  846 |  Providence
 912  Beckett Currie            =  +1.12      313  |   +0.81  857 |   +0.31 1281 |   +0.18 1578 |  Lafayette
 913  Kenyon Giles              =  +1.12      293  |   +1.42  420 |   -0.31 2027 |  +10.50  678 |  Wichita St.
 914  Rytis Petraitis           =  +1.12       86  |   +0.53 1123 |   +0.58  967 |  +12.87  501 |  New Mexico
 915  Bryce Slay                =  +1.12      321  |   +0.67  979 |   +0.45 1116 |   +6.46  979 |  Marshall
 916  Jasen Green               =  +1.11      184  |   +1.19  578 |   -0.07 1758 |   +5.36 1090 |  Creighton
 917  Luke Laczkowski           =  +1.11       87  |   +0.29 1368 |   +0.81  745 |  +15.66  356 |  Saint Louis
 918  Isaiah Lewis              =  +1.11      132  |   -0.04 1722 |   +1.14  494 |   +1.83 1435 |  A&M-Corpus Christi
 919  Peyton Marshall           =  +1.11      109  |   +0.95  734 |   +0.16 1474 |  +13.17  480 |  Charlotte
 920  Vincent Delano            =  +1.11      190  |   +0.74  909 |   +0.37 1207 |   -3.98 1988 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Oskar Giltay              =  +1.11      145  |   -0.48 2239 |   +1.59  246 |  +12.42  538 |  UConn
 922  Kanaan Carlyle            =  +1.11      334  |   +1.08  636 |   +0.03 1638 |   +3.17 1303 |  Fla. Atlantic
 923  Dax Hall                  =  +1.11      173  |   +1.97  214 |   -0.87 2602 |  +12.34  544 |  New Mexico
 924  Nick Townsend             =  +1.11      351  |   +0.60 1060 |   +0.51 1046 |   +7.34  915 |  Stanford
 925  Malik Mack                =  +1.10      368  |   +0.63 1019 |   +0.47 1083 |   +7.16  931 |  Providence
 926  Davian Williams           =  +1.10      193  |   +0.07 1619 |   +1.03  584 |  -10.82 2607 |  Prairie View
 927  Nino Carter-Smith         =  +1.10      111  |   +0.88  794 |   +0.22 1401 |   +7.93  864 |  NIU
 928  Colin White               =  +1.10      107  |   +0.28 1389 |   +0.82  734 |  +10.76  652 |  Akron
 929  Javan Simmons             =  +1.10      240  |   +0.98  703 |   +0.12 1530 |   +5.35 1091 |  Ohio
 930  Taj Au-Duke               =  +1.10      299  |   +0.30 1366 |   +0.80  756 |  +10.00  715 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Karim Rtail               =  +1.10      178  |   +2.56   86 |   -1.46 3022 |   +3.52 1268 |  Campbell
 932  Boubacar Djigo            =  +1.10      112  |   +0.35 1303 |   +0.75  801 |  +11.06  630 |  Marshall
 933  Rashaud Marshall          =  +1.10      187  |   -0.21 1923 |   +1.30  405 |   +0.22 1575 |  Austin Peay
 934  Cavin Holden              =  +1.10      265  |   +1.25  529 |   -0.15 1850 |   -1.92 1778 |  Montana St.
 935  Ryan Mela                 =  +1.10      213  |   +0.38 1268 |   +0.71  843 |   +5.20 1106 |  Providence
 936  Vaughn Weems              =  +1.10      278  |   +0.85  827 |   +0.25 1364 |  +10.06  710 |  Nevada
 937  Keoni Sacco               =  +1.09       85  |   +1.27  511 |   -0.18 1894 |  +13.28  474 |  Saint Joseph's
 938  Cam Miles                 =  +1.09      302  |   +1.35  469 |   -0.26 1982 |   +2.38 1378 |  UNLV
 939  Gicarri Harris            =  +1.09      235  |   +1.35  470 |   -0.26 1981 |   +6.80  957 |  Purdue
 940  LeJuan Watts              =  +1.09      286  |   +0.92  764 |   +0.17 1467 |   +6.13 1021 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Martay Barnes             =  +1.08      164  |   +0.44 1223 |   +0.65  906 |  +13.13  483 |  Florida St.
 942  Benicio Leons             =  +1.08      186  |   +0.44 1222 |   +0.64  909 |   -3.00 1891 |  Stonehill
 943  Khaafiq Myers             =  +1.08      299  |   +0.49 1169 |   +0.59  962 |   +5.86 1044 |  Saint Joseph's
 944  Trevor Mullin             =  +1.08      343  |   +0.87  807 |   +0.21 1415 |   -3.32 1924 |  Yale
 945  Noah Meeusen              =  +1.08      239  |   +0.92  766 |   +0.16 1476 |  +12.39  541 |  DePaul
 946  Alonzo Dodd               =  +1.07      266  |   +1.13  606 |   -0.06 1734 |   -5.14 2108 |  East Texas A&M
 947  Damien Mayo Jr.           =  +1.07      272  |   +1.17  583 |   -0.09 1798 |   +6.84  955 |  Southern Ill.
 948  Jaylen Harrell            =  +1.07      282  |   +2.07  189 |   -1.00 2723 |   -1.10 1684 |  Washington St.
 949  Mohammad Habhab           =  +1.07      302  |   -0.03 1702 |   +1.10  534 |   +4.38 1183 |  Eastern Mich.
 950  Panagiotis Pagonis        =  +1.07      192  |   +0.69  957 |   +0.38 1202 |   +1.54 1454 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Hunter Harding            =  +1.07      128  |   +1.41  431 |   -0.34 2072 |   +0.36 1564 |  Elon
 952  Emmanuel Okorafor         =  +1.07      113  |   +0.85  822 |   +0.22 1409 |  +10.43  681 |  Wichita St.
 953  Eric Michaels             =  +1.07      215  |   +0.24 1434 |   +0.83  733 |   +0.44 1553 |  American
 954  Luka Savanovic            =  +1.07      105  |   +0.89  786 |   +0.18 1444 |   +5.01 1125 |  Campbell
 955  Nedas Raupelis            =  +1.06      183  |   +0.77  878 |   +0.29 1311 |  +10.90  643 |  Rhode Island
 956  Jaylen Alexander          =  +1.06      217  |   -1.18 2827 |   +2.24   70 |   +0.39 1560 |  Kansas St.
 957  Nick Allen                =  +1.06       98  |   +0.64 1009 |   +0.42 1150 |   +9.02  787 |  Illinois St.
 958  Jake DiMichele            =  +1.06      192  |   +0.91  774 |   +0.15 1481 |  +11.04  633 |  Duquesne
 959  Hayden Jones              =  +1.06      107  |   +0.49 1166 |   +0.57  985 |   +5.70 1057 |  Wisconsin
 960  Caleb Steger              =  +1.06       87  |   +0.79  870 |   +0.28 1332 |  +17.13  289 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Keelan Steele             =  +1.06      108  |   +0.61 1047 |   +0.45 1118 |   +4.14 1204 |  Mercer
 962  Marcis Ponder             =  +1.06      216  |   +0.91  771 |   +0.15 1489 |  +13.81  449 |  Florida St.
 963  Ryan Beasley              =  +1.05      334  |   +0.78  875 |   +0.28 1328 |   +5.89 1041 |  Washington
 964  Kamden McGilveary         =  +1.05      141  |   +1.20  568 |   -0.15 1847 |   -2.10 1799 |  Ball St.
 965  Jerrin Samuel             =  +1.05      113  |   +0.20 1477 |   +0.85  715 |  +10.63  664 |  Furman
 966  Tama Isaac                =  +1.05      242  |   +0.31 1352 |   +0.74  817 |   +4.44 1175 |  UC Irvine
 967  Spencer Mahoney           =  +1.04      113  |   +0.30 1364 |   +0.74  811 |   +1.40 1465 |  Denver
 968  Tyus Parrish-Tillman      =  +1.04      210  |   -0.06 1748 |   +1.10  530 |   -0.76 1659 |  UC Riverside
 969  Austin Parks              =  +1.04      248  |   +0.36 1291 |   +0.68  871 |   +2.26 1392 |  Toledo
 970  Petar Majstorovic         =  +1.04      268  |   +0.96  726 |   +0.08 1588 |   +4.77 1151 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Gasper Kocevar            =  +1.03       91  |   +0.18 1501 |   +0.85  711 |   +9.24  764 |  Howard
 972  Jalen Vazquez             =  +1.03      228  |   +0.95  732 |   +0.08 1584 |   +3.90 1229 |  Lehigh
 973  Reid Ducharme             =  +1.03      304  |   +1.49  391 |   -0.46 2194 |   +4.74 1153 |  Siena
 974  Curtis Williams Jr.       =  +1.03      237  |   +0.29 1376 |   +0.74  814 |  +14.36  420 |  High Point
 975  Jasai Miles               =  +1.03      311  |   +0.63 1022 |   +0.40 1173 |   +4.08 1208 |  LMU (CA)
 976  Kaden House               =  +1.03      231  |   +1.05  660 |   -0.02 1689 |   +4.54 1167 |  Maryland
 977  Louie Semona              =  +1.02      131  |   +0.77  880 |   +0.25 1358 |   +7.69  881 |  Illinois St.
 978  Dellquan Warren           =  +1.02      208  |   +1.25  527 |   -0.23 1944 |   +8.15  852 |  McNeese
 979  Kameron Taylor            =  +1.02      321  |   +1.79  277 |   -0.77 2514 |  +12.10  560 |  Florida St.
 980  Dylan Darling             =  +1.02      323  |   -0.76 2491 |   +1.79  158 |  +10.03  714 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Sage Mateo                =  +1.02       82  |   +0.71  944 |   +0.31 1280 |   +9.71  731 |  Cornell
 982  Amarion Dickerson         =  +1.02      229  |   +1.25  526 |   -0.23 1953 |   +7.84  874 |  Grand Canyon
 983  Zoom Diallo               =  +1.02      282  |   +0.29 1380 |   +0.73  821 |   +6.24 1003 |  Kentucky
 984  CJ Luster                 =  +1.02      271  |   +1.92  232 |   -0.91 2643 |   +7.69  882 |  UNCW
 985  Roddie Anderson III       =  +1.01      243  |   +0.22 1459 |   +0.79  764 |  +11.18  623 |  Seton Hall
 986  Justin Begg               =  +1.01      226  |   +0.66  993 |   +0.36 1225 |   -3.47 1938 |  Sam Houston
 987  Blake Buchanan            =  +1.01      191  |   -0.53 2281 |   +1.53  272 |  +13.97  437 |  Iowa St.
 988  Matthieu Biembongo        =  +1.01      112  |   -0.93 2620 |   +1.93  126 |   -0.22 1612 |  Western Ill.
 989  Salim London              =  +1.00      350  |   +0.71  943 |   +0.30 1307 |   +1.85 1431 |  UAB
 990  Dallas Gardner            =  +1.00      408  |   +0.54 1117 |   +0.46 1097 |   +0.33 1566 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Dallas Washington         =  +1.00      143  |   +0.18 1504 |   +0.82  739 |   -0.23 1614 |  UC Riverside
 992  Justin Román              =  +1.00      182  |   -0.07 1763 |   +1.07  565 |   +5.87 1043 |  FIU
 993  Amael L'Etang             =  +1.00      280  |   +0.61 1054 |   +0.39 1184 |   +6.13 1020 |  Dayton
 994  Preston Fowler            =  +1.00      300  |   +1.74  300 |   -0.75 2495 |   +6.36  987 |  James Madison
 995  Korbin Dixon              =  +0.99       75  |   -0.28 2005 |   +1.27  417 |   +6.43  982 |  Elon
 996  B.J. Edwards              =  +0.99      303  |   +0.67  975 |   +0.32 1266 |   +7.42  911 |  Oklahoma
 997  Julien Gomez              =  +0.99      184  |   +0.55 1101 |   +0.44 1126 |   +7.05  940 |  Western Mich.
 998  Montana Wheeler           =  +0.98      155  |   +1.06  644 |   -0.08 1770 |   +3.91 1227 |  Kansas St.
 999  Austin Swartz             =  +0.98      295  |   -0.07 1757 |   +1.05  572 |   +5.28 1101 |  Creighton
1000  Noah Cleveland            =  +0.98      197  |   -0.28 2008 |   +1.27  420 |   +4.32 1191 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Jalen Wilson              =  +0.98      159  |   -0.45 2194 |   +1.43  331 |   -3.20 1915 |  UNI
1002  Connor Dubsky             =  +0.98      219  |   +2.05  197 |   -1.07 2778 |   -1.79 1766 |  UNC Asheville
1003  Elijah Moore              =  +0.98      232  |   +1.06  647 |   -0.08 1768 |   +6.77  962 |  McNeese
1004  Tristian Ford             =  +0.98      302  |   +2.08  183 |   -1.10 2807 |   +6.18 1010 |  Dayton
1005  Uzziah Buntyn             =  +0.98      192  |   +1.02  681 |   -0.04 1715 |   +5.07 1118 |  NIU
1006  Walter Campbell           =  +0.98       90  |   +0.14 1542 |   +0.84  721 |   -0.90 1665 |  LSU New Orleans
1007  Chansey Willis Jr.        =  +0.97      285  |   +0.82  849 |   +0.16 1477 |   +1.54 1453 |  Kent St.
1008  Ben Oosterbaan            =  +0.97      195  |   -0.20 1908 |   +1.17  479 |   +8.18  848 |  San Francisco
1009  LA Pratt                  =  +0.97      304  |   +1.03  675 |   -0.06 1739 |   +0.67 1522 |  Northwestern
1010  Gregory Dunson Jr         =  +0.97      144  |   +0.86  815 |   +0.11 1532 |   +5.63 1063 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  TreVaun Clark             =  +0.97      117  |   +0.30 1362 |   +0.67  879 |   +4.07 1210 |  UT Arlington
1012  Marqui Worthy             =  +0.97      264  |   +1.54  369 |   -0.57 2318 |   +7.87  869 |  San Diego
1013  Cedric Taylor III         =  +0.97      351  |   -0.33 2064 |   +1.30  408 |   +1.27 1474 |  Howard
1014  Emmanuel Innocenti        =  +0.96      152  |   +0.29 1373 |   +0.67  873 |  +11.09  629 |  Arizona St.
1015  Elton James               =  +0.96      136  |   +0.70  954 |   +0.27 1340 |   +3.20 1299 |  Ga. Southern
1016  Max Pikaar                =  +0.96      272  |   +0.66  990 |   +0.31 1293 |   +6.13 1019 |  Southern Ill.
1017  Lance Waddles             =  +0.96      355  |   +1.84  259 |   -0.88 2608 |   -0.40 1625 |  Campbell
1018  Macon Emory               =  +0.96      162  |   +0.53 1122 |   +0.43 1140 |   +9.64  737 |  Tulsa
1019  Diing Maiwen              =  +0.96       95  |   +0.34 1309 |   +0.62  938 |   +2.37 1381 |  FDU
1020  Isaiah Williams           =  +0.96      133  |   +0.33 1325 |   +0.63  930 |  +10.14  703 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Jemai Lake                =  +0.96      151  |   +0.96  730 |   -0.00 1669 |  +17.49  270 |  Oregon St.
1022  Caden Pierce              =  +0.95      255  |   +0.53 1129 |   +0.42 1148 |   +5.37 1086 |  Purdue
1023  Isaiah Johnson-Arigu      =  +0.95      261  |   +1.86  247 |   -0.91 2651 |   -4.14 2004 |  UNI
1024  Seydina N'Diaye           =  +0.95      172  |   +0.09 1599 |   +0.86  697 |   +5.74 1051 |  FIU
1025  Lazar Milosevic           =  +0.95      201  |   +2.09  180 |   -1.14 2828 |   +0.54 1538 |  Longwood
1026  Isaiah Brown              =  +0.95      113  |   +0.41 1245 |   +0.53 1022 |   +5.29 1098 |  Howard
1027  Arturo Dean               =  +0.95      289  |   +0.73  911 |   +0.21 1414 |   +4.60 1161 |  UCF
1028  Alex Zakheim              =  +0.95      141  |   +0.99  694 |   -0.05 1721 |   +5.77 1048 |  Boston U.
1029  Trevon Payton             =  +0.94      254  |   -0.69 2433 |   +1.63  223 |   -0.88 1664 |  Bradley
1030  Kai Rogers                =  +0.94      194  |   -0.27 1993 |   +1.21  453 |   +6.40  983 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Kenyon DeMuynck           =  +0.94      215  |   +0.93  751 |   +0.01 1658 |   -5.73 2157 |  Idaho St.
1032  Jalen Haralson            =  +0.94      181  |   +1.19  570 |   -0.26 1970 |   +5.03 1122 |  Tennessee
1033  Josh Bowman               =  +0.94      101  |   +1.26  517 |   -0.32 2047 |   +8.51  829 |  Chattanooga
1034  Caden Wilkins             =  +0.94      203  |   +0.93  758 |   +0.01 1659 |   +4.81 1144 |  St. Thomas (MN)
1035  Elijah Parker             =  +0.93      130  |   +0.21 1462 |   +0.72  837 |   +2.79 1340 |  Central Conn. St.
1036  Robert Vaihola            =  +0.93      269  |   +0.28 1388 |   +0.65  898 |   +7.16  933 |  San Jose St.
1037  Devin Vanterpool          =  +0.93      115  |   +0.04 1643 |   +0.89  681 |  +11.42  608 |  Providence
1038  Samson Aletan             =  +0.93       91  |   -0.54 2299 |   +1.47  303 |  +12.92  496 |  Providence
1039  Brayden Boe               =  +0.93      125  |   +0.77  884 |   +0.16 1473 |  +20.49  167 |  Utah St.
1040  Yonatan Levy              =  +0.93      189  |   +0.64 1010 |   +0.28 1321 |   +4.98 1131 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Kristian Gonzalez         =  +0.92      242  |   +0.65 1006 |   +0.28 1327 |   +0.23 1574 |  Idaho
1042  Kris Keinys               =  +0.92      136  |   +0.39 1263 |   +0.53 1026 |   +8.68  818 |  Houston Christian
1043  Ali Assran                =  +0.92      113  |   +0.02 1664 |   +0.90  671 |   -3.05 1898 |  Cal Poly
1044  Justin Kirby              =  +0.92      228  |   +0.09 1596 |   +0.83  727 |   +6.26 1001 |  Miami (OH)
1045  Anton Strelnikov          =  +0.92      158  |   +0.66  984 |   +0.25 1359 |   +5.09 1114 |  Dartmouth
1046  Massamba Diop             =  +0.91      238  |   +1.32  488 |   -0.41 2137 |   +8.71  813 |  Gonzaga
1047  Marley Zeller             =  +0.91      132  |   +0.32 1337 |   +0.59  961 |   +3.95 1222 |  Cal St. Fullerton
1048  Christopher Kirkpatrick   =  +0.91      249  |   +0.97  714 |   -0.06 1741 |   +2.40 1375 |  Princeton
1049  Riley Jacobs              =  +0.91      294  |   +0.24 1433 |   +0.67  876 |   -4.89 2082 |  UMBC
1050  Tayshawn Comer            =  +0.90      246  |   -0.46 2211 |   +1.36  366 |   +5.24 1102 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Kamari Jones              =  +0.90      111  |   +0.32 1336 |   +0.57  976 |   -3.71 1965 |  LIU
1052  Jason Clarke Jr.          =  +0.90      176  |   +0.43 1234 |   +0.47 1093 |   +1.41 1461 |  IU Indy
1053  Khalil London             =  +0.89      239  |   +0.88  797 |   +0.01 1656 |  -12.65 2747 |  ULM
1054  Jackson Rasmussen         =  +0.89       91  |   +0.55 1106 |   +0.34 1244 |  +19.90  186 |  Oregon St.
1055  Grant Neal                =  +0.89      160  |   +0.47 1196 |   +0.42 1149 |   -3.18 1911 |  Bellarmine
1056  Joshua Dalton             =  +0.89      249  |   +0.53 1126 |   +0.35 1233 |   -2.04 1794 |  Elon
1057  Kevin Overton             =  +0.89      183  |   -0.47 2222 |   +1.35  370 |  +10.92  640 |  Auburn
1058  Amadou Doumbia            =  +0.88      199  |   -0.12 1815 |   +1.00  604 |   +7.09  939 |  Arkansas St.
1059  Hank Alvey                =  +0.88      258  |   +0.48 1178 |   +0.40 1177 |   +2.17 1403 |  Lehigh
1060  Danny Delgardo III        =  +0.88      216  |   -0.21 1929 |   +1.09  547 |   +6.29  995 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Buddy Hammer Jr.          =  +0.88      133  |   +0.04 1646 |   +0.84  719 |   +9.60  739 |  Akron
1062  Baron Walker              =  +0.88       87  |   +0.25 1414 |   +0.62  932 |   +8.44  833 |  Butler
1063  Obinna Ekezie Jr.         =  +0.88      155  |   +0.40 1249 |   +0.47 1087 |   +7.64  886 |  Louisville
1064  Onyx Nnani                =  +0.88      293  |   -0.31 2040 |   +1.18  472 |   -4.25 2023 |  Bryant
1065  Adriel Nyorha             =  +0.87      338  |   +0.80  865 |   +0.08 1586 |   +4.81 1145 |  Pacific
1066  Dallas Thomas             =  +0.87      221  |   +0.34 1315 |   +0.53 1024 |   +3.97 1217 |  Clemson
1067  Luke Moore                =  +0.87      193  |   -0.04 1725 |   +0.91  655 |   -4.99 2092 |  Central Ark.
1068  Ian Inman                 =  +0.87      199  |   +0.68  965 |   +0.19 1441 |   +6.26 1000 |  Colorado
1069  Bo Ogden                  =  +0.87      131  |   +0.04 1645 |   +0.83  730 |  +20.47  169 |  Texas
1070  Al Amadou                 =  +0.86       99  |   +1.41  433 |   -0.55 2291 |   -7.51 2319 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Aidan Hadaway             =  +0.86      161  |   -0.60 2351 |   +1.46  308 |   -1.24 1699 |  Green Bay
1072  Jurian Dixon              =  +0.86       83  |   +0.75  899 |   +0.11 1539 |  +20.04  180 |  Virginia
1073  Aginaldo Neto             =  +0.86      321  |   +0.82  842 |   +0.03 1633 |   +6.99  946 |  Boise St.
1074  Gavin Doty                =  +0.86      189  |   +0.75  896 |   +0.11 1546 |  +12.23  552 |  Syracuse
1075  William Whorton           =  +0.86      110  |   +0.99  691 |   -0.14 1839 |   +7.04  942 |  Memphis
1076  John Carter               =  +0.86      184  |   -0.55 2305 |   +1.41  344 |  +11.54  599 |  Davidson
1077  Nikas Stuknys             =  +0.86      165  |   +0.90  779 |   -0.04 1714 |   +5.04 1120 |  UT Martin
1078  Logan Duncomb             =  +0.85      311  |   +1.93  226 |   -1.08 2784 |  +11.37  610 |  Notre Dame
1079  Jacob Dar                 =  +0.85      287  |   +0.38 1281 |   +0.48 1076 |   +3.35 1283 |  Rice
1080  Jaylen Smith              =  +0.85      318  |   +1.22  550 |   -0.37 2106 |   +2.85 1335 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Nigel James Jr.           =  +0.85      273  |   -1.24 2856 |   +2.09   90 |  +15.22  378 |  Marquette
1082  Alier Maluk               =  +0.85      161  |   +0.78  871 |   +0.07 1594 |   +8.71  814 |  McNeese
1083  Gediminas Alisas          =  +0.85      184  |   +1.79  284 |   -0.94 2679 |   +4.78 1149 |  SFA
1084  Dasonte Bowen             =  +0.84      324  |   +1.21  561 |   -0.37 2114 |   +3.80 1236 |  Penn St.
1085  Zach Clemence             =  +0.84      225  |   +0.74  907 |   +0.10 1563 |  +11.45  606 |  Texas A&M
1086  Dhani Miller              =  +0.83      251  |   -0.16 1866 |   +1.00  608 |   +1.76 1441 |  Kent St.
1087  Eternity Eguagie          =  +0.83      221  |   +1.28  508 |   -0.45 2185 |   +6.06 1027 |  Rice
1088  Sam Orme                  =  +0.83      212  |   +0.21 1464 |   +0.62  934 |  +11.72  589 |  Nebraska
1089  Dusan Makitan             =  +0.83      270  |   +1.48  393 |   -0.65 2398 |   +5.15 1110 |  Ohio
1090  Jaxson Bell               =  +0.83       79  |   +0.23 1446 |   +0.60  952 |   +9.21  768 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Adam Harakow              =  +0.83      236  |   +0.13 1563 |   +0.70  850 |   +6.45  980 |  Western Mich.
1092  Jibbe Sicking             =  +0.83      234  |   -0.76 2490 |   +1.59  244 |   +3.78 1239 |  Kansas City
1093  Ladji Coulibaly           =  +0.83      115  |   +0.22 1456 |   +0.61  947 |  +12.88  499 |  Seattle U
1094  Bilal Abdur-Rahman        =  +0.82      156  |   -0.19 1906 |   +1.02  592 |   +0.78 1509 |  Alabama A&M
1095  Maximo Adams              =  +0.82      251  |   -0.82 2533 |   +1.65  212 |   +6.55  971 |  North Carolina
1096  Jaylin Stewart            =  +0.82      113  |   +1.36  465 |   -0.54 2282 |   +6.27  997 |  SMU
1097  Dai Dai Ames              =  +0.82      230  |   +0.58 1075 |   +0.24 1379 |   +5.21 1105 |  Tennessee
1098  Orlando Lovejoy           =  +0.82      298  |   +0.31 1353 |   +0.50 1048 |   -1.41 1723 |  Green Bay
1099  Kaleb Glenn               =  +0.81      144  |   -0.29 2023 |   +1.11  525 |  +12.47  535 |  Michigan St.
1100  Amarri Monroe             =  +0.81      186  |   +1.32  489 |   -0.51 2249 |   +9.08  783 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Antoine Lorick III        =  +0.81      214  |   +0.15 1534 |   +0.66  881 |   +0.14 1581 |  Buffalo
1102  Garret Dutro              =  +0.81      101  |   +0.43 1224 |   +0.37 1204 |   -1.68 1753 |  Montana
1103  Chris Riddle              =  +0.81       92  |   +0.93  753 |   -0.12 1824 |   +1.18 1481 |  Toledo
1104  Rory Hawke                =  +0.81       94  |   +1.31  492 |   -0.50 2242 |  +13.57  458 |  Saint Mary's (CA)
1105  Jaion Pitt                =  +0.81      304  |   +0.32 1338 |   +0.49 1068 |   +4.42 1176 |  Pacific
1106  Darius Bivins             =  +0.80      311  |   +0.93  759 |   -0.13 1828 |   +6.96  952 |  Saint Mary's (CA)
1107  Luke Winkel               =  +0.80      264  |   +0.67  976 |   +0.13 1508 |   +0.60 1531 |  North Dakota
1108  Solomon Ominu             =  +0.80      141  |   +0.08 1612 |   +0.72  830 |   -6.53 2224 |  LSU New Orleans
1109  Noah Feddersen            =  +0.80      243  |   -0.64 2383 |   +1.44  326 |   +4.94 1136 |  Colorado
1110  Aidan Cammann             =  +0.80      154  |   +0.60 1055 |   +0.20 1436 |  +10.05  713 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Cobi Campbell             =  +0.80       88  |   +1.53  372 |   -0.74 2486 |   +6.33  991 |  Liberty
1112  Lazar Djokovic            =  +0.79      276  |   -0.02 1701 |   +0.82  740 |   +8.51  828 |  VCU
1113  Kendall Campbell          =  +0.79      163  |   +0.40 1256 |   +0.40 1176 |   +4.85 1139 |  ETSU
1114  Parker Friedrichsen       =  +0.79      133  |   +0.61 1045 |   +0.18 1443 |   +7.68  883 |  Washington
1115  Abdramane Siby            =  +0.79      125  |   +0.47 1192 |   +0.32 1271 |  +11.92  571 |  Syracuse
1116  IJ Ezuma                  =  +0.79       76  |   -0.02 1698 |   +0.80  753 |   -4.75 2069 |  Bethune-Cookman
1117  Kyler Fox                 =  +0.79       77  |   +0.54 1108 |   +0.24 1371 |  +13.34  468 |  Tennessee Tech
1118  Chase Walker              =  +0.78      170  |   +2.02  207 |   -1.23 2892 |   +4.57 1164 |  Illinois St.
1119  Mister Dean               =  +0.78       89  |   +0.66  986 |   +0.12 1524 |   +3.04 1315 |  UCF
1120  Milhan Charles            =  +0.78      131  |   +0.50 1159 |   +0.28 1324 |   +6.32  992 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Joshua Obiora             =  +0.77      315  |   +0.89  788 |   -0.11 1814 |   +1.45 1458 |  Delaware St.
1122  Douglas Langford          =  +0.77      207  |   +0.73  914 |   +0.04 1625 |   +7.28  919 |  Columbia
1123  D.J. Wagner               =  +0.77      274  |   +0.60 1059 |   +0.17 1461 |   +4.18 1202 |  Maryland
1124  Javon Perry               =  +0.77       87  |   +0.25 1426 |   +0.52 1035 |  +15.19  384 |  Rhode Island
1125  Julius Thedford           =  +0.76      185  |   +0.85  828 |   -0.09 1786 |   +4.41 1178 |  Memphis
1126  Dontrez Williams          =  +0.76      221  |   +0.58 1071 |   +0.18 1451 |   +2.81 1338 |  UNLV
1127  KJ LaMonte                =  +0.76      240  |   +0.30 1365 |   +0.46 1104 |   -3.62 1955 |  Mercer
1128  Ponce James               =  +0.75      221  |   -1.05 2731 |   +1.80  152 |   +6.20 1007 |  N.C. A&T
1129  Antione West              =  +0.75      294  |   +0.49 1164 |   +0.26 1353 |   +5.52 1074 |  Purdue
1130  Jon Mekonnen              =  +0.75      256  |   +1.64  332 |   -0.89 2626 |   +5.95 1038 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Nolan Groves              =  +0.75      141  |   -1.60 3074 |   +2.34   60 |  +12.12  557 |  Minnesota
1132  Jayden Harris             =  +0.75      283  |   +0.43 1233 |   +0.32 1274 |   +0.25 1573 |  UMass Lowell
1133  Gage Lattimore            =  +0.74      129  |   -0.01 1694 |   +0.75  797 |   +4.07 1209 |  James Madison
1134  Guillaume Grotzinger      =  +0.74      268  |   -0.21 1922 |   +0.94  634 |   +5.07 1117 |  Loyola Chicago
1135  Omarr Smith               =  +0.74       76  |   +0.56 1090 |   +0.18 1450 |   +0.07 1585 |  New Mexico St.
1136  Siebe Ledegen             =  +0.74      229  |   +1.34  478 |   -0.60 2355 |   +5.32 1094 |  Ohio
1137  Akai Fleming              =  +0.74       96  |   +0.50 1157 |   +0.24 1384 |  +15.30  373 |  Cincinnati
1138  AJ Clark                  =  +0.74       80  |   +0.27 1399 |   +0.47 1089 |   +3.59 1254 |  VMI
1139  Jackson Williams          =  +0.73      103  |   +0.25 1413 |   +0.48 1077 |  +15.21  380 |  Duquesne
1140  Andy Sigiscar             =  +0.73      170  |   -0.01 1696 |   +0.74  812 |   +4.69 1156 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Jamie Kaiser, Jr.         =  +0.73      308  |   +0.92  762 |   -0.19 1912 |   +3.73 1241 |  Richmond
1142  K.J. Windham              =  +0.73      291  |   +0.65  995 |   +0.07 1590 |   +6.01 1032 |  James Madison
1143  Jadis Jones               =  +0.73      151  |   -0.77 2496 |   +1.50  286 |  +10.82  649 |  Southern California
1144  Isaiah Sutherland         =  +0.73      172  |   +0.62 1036 |   +0.11 1545 |   -1.26 1701 |  Green Bay
1145  Elijah Duval              =  +0.72      195  |   +0.81  854 |   -0.09 1780 |   +3.96 1220 |  UAB
1146  Maxim Logue               =  +0.72       87  |   -0.22 1944 |   +0.94  636 |   +5.00 1127 |  Memphis
1147  Langston Redfield         =  +0.72      124  |   +0.54 1112 |   +0.18 1445 |   +4.76 1152 |  UC Irvine
1148  Jordan Clayton            =  +0.72      336  |   +0.44 1214 |   +0.27 1335 |   +0.12 1582 |  Massachusetts
1149  Ryan Blount               =  +0.71      216  |   +0.39 1266 |   +0.33 1261 |   +2.32 1388 |  Tulane
1150  Johnny Kinziger           =  +0.71      311  |   +1.12  613 |   -0.40 2132 |   +2.30 1391 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Derrick Green             =  +0.71      178  |   -0.85 2546 |   +1.56  256 |   -1.41 1724 |  Coastal Carolina
1152  Naithan George            =  +0.71      357  |   -0.03 1713 |   +0.74  810 |   +9.20  772 |  Pittsburgh
1153  Kerem Konan               =  +0.71      294  |   +0.44 1220 |   +0.27 1339 |   +8.34  836 |  Duquesne
1154  Elmarko Jackson           =  +0.71      349  |   +2.12  170 |   -1.41 2994 |   +9.08  781 |  Georgetown
1155  Isaiah Mbeng              =  +0.71      178  |   +0.58 1072 |   +0.13 1519 |   -0.32 1618 |  Elon
1156  Pearson Carmichael        =  +0.71      210  |   +0.19 1493 |   +0.51 1038 |   +7.85  872 |  Boise St.
1157  Demar Burton              =  +0.71      170  |   +0.54 1115 |   +0.17 1464 |  -10.00 2544 |  Eastern Ill.
1158  Alonzo Clawson-Smith      =  +0.71      207  |   +0.78  873 |   -0.07 1759 |   -8.22 2381 |  Southeast Mo. St.
1159  Kaseem Watson             =  +0.71      291  |   +0.27 1393 |   +0.43 1135 |   +3.15 1304 |  East Carolina
1160  Zander Carter             =  +0.70      254  |   +0.80  859 |   -0.10 1807 |   +2.48 1365 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  LJ Hackman                =  +0.70      212  |   +0.91  770 |   -0.21 1932 |   +1.41 1462 |  Western Ky.
1162  Taj Manning               =  +0.70      140  |   +0.03 1655 |   +0.67  874 |  +15.77  352 |  Iowa St.
1163  Josiah Cunningham         =  +0.70      222  |   +1.05  657 |   -0.35 2080 |   +7.40  912 |  Columbia
1164  Josiah Shackelford        =  +0.70      244  |   +1.44  413 |   -0.73 2482 |   +4.42 1177 |  Bowling Green
1165  John Bol                  =  +0.70      240  |   +0.34 1310 |   +0.36 1223 |   +5.41 1083 |  UCF
1166  Braden Frager             =  +0.70      327  |   +0.93  756 |   -0.23 1948 |  +12.67  521 |  Nebraska
1167  Foday Sheriff             =  +0.70      195  |   +1.48  394 |   -0.78 2525 |   -6.82 2248 |  Chicago St.
1168  Clyde Walters             =  +0.70       92  |   -0.09 1781 |   +0.78  777 |  +12.22  553 |  Providence
1169  Ian Platteeuw             =  +0.70      270  |   -0.14 1840 |   +0.84  722 |  +10.62  665 |  Davidson
1170  Sean Pouedet              =  +0.70       89  |   -0.15 1849 |   +0.84  717 |   +6.79  960 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Oscar Goodman             =  +0.69      109  |   +0.34 1311 |   +0.35 1236 |   +9.91  721 |  Michigan
1172  Malachi Richmond          =  +0.69      171  |   +0.64 1014 |   +0.05 1611 |   -7.59 2329 |  Eastern Wash.
1173  Antonio Dorn              =  +0.69      107  |   +0.61 1046 |   +0.08 1583 |  +12.86  503 |  Wake Forest
1174  Jeremiah Cherry           =  +0.69      248  |   +0.87  803 |   -0.18 1898 |   +9.86  724 |  San Diego St.
1175  Milan Momcilovic          =  +0.69      355  |   +0.71  935 |   -0.02 1695 |   +4.39 1181 |  Kentucky
1176  Conrad Martinez           =  +0.69      151  |   +0.02 1666 |   +0.67  877 |  +13.29  473 |  High Point
1177  Tyler King                =  +0.69      132  |   -0.65 2403 |   +1.34  378 |   +4.59 1163 |  SIUE
1178  Amon Dörries              =  +0.69      249  |   +2.08  184 |   -1.39 2987 |   +4.26 1197 |  Richmond
1179  Jackson Holt              =  +0.69      142  |   -0.05 1730 |   +0.73  822 |   -5.13 2107 |  Eastern Ky.
1180  Noah Lewis                =  +0.69      123  |   +0.31 1355 |   +0.38 1201 |  +10.14  704 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Bradley Floyd             =  +0.68      174  |   -1.00 2686 |   +1.68  198 |   -1.25 1700 |  Austin Peay
1182  Hudson Mayes              =  +0.68      245  |   +1.24  532 |   -0.56 2307 |   +8.47  831 |  New Mexico
1183  Elijah Mahi               =  +0.68      244  |   +0.92  765 |   -0.24 1957 |   +6.26  999 |  Santa Clara
1184  Jeff Nwankwo              =  +0.68      288  |   -0.17 1873 |   +0.85  714 |   -0.96 1671 |  Youngstown St.
1185  Gavin Gores               =  +0.68      193  |   -0.55 2302 |   +1.23  443 |  +10.73  655 |  Wyoming
1186  Trent Egbiremolen         =  +0.68      397  |   +1.20  567 |   -0.53 2267 |   +3.82 1234 |  Siena
1187  Chendall Weaver           =  +0.68      172  |   +0.35 1305 |   +0.33 1258 |  +16.60  313 |  Houston
1188  Xavier McKinney           =  +0.68      134  |   +1.54  367 |   -0.86 2597 |   -0.22 1613 |  Cleveland St.
1189  Lee Dort                  =  +0.67      100  |   +0.79  868 |   -0.12 1819 |   +7.61  891 |  California
1190  Trevon Carter-Givens      =  +0.67       95  |   -0.64 2395 |   +1.32  393 |  +11.04  632 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Malick Kordel             =  +0.67      151  |   -0.05 1740 |   +0.72  834 |   +9.03  786 |  Minnesota
1192  Ryan Burbach              =  +0.67      152  |   -0.18 1887 |   +0.85  713 |   +4.61 1160 |  Cornell
1193  Jeremy Foumena            =  +0.67      128  |   +0.66  992 |   +0.01 1657 |   +4.19 1200 |  UNLV
1194  Chandler Watts            =  +0.67      152  |   +0.42 1240 |   +0.25 1368 |   -3.16 1908 |  Southern Miss.
1195  Jeremy Clayville          =  +0.67      101  |   -0.30 2037 |   +0.97  619 |   -2.76 1867 |  Le Moyne
1196  Jalin Holland             =  +0.67      219  |   -0.64 2391 |   +1.31  402 |   +5.48 1078 |  Colorado
1197  Gabe Weis                 =  +0.66      121  |   +0.69  956 |   -0.03 1704 |   +2.41 1373 |  Western Ky.
1198  Manie Joses               =  +0.66      115  |   -0.73 2463 |   +1.39  356 |   +5.95 1037 |  Hawaii
1199  Billy Smith               =  +0.66      306  |   +1.40  439 |   -0.74 2488 |   +0.84 1505 |  IU Indy
1200  Kris Parker               =  +0.66      158  |   -1.24 2861 |   +1.90  132 |   +8.58  825 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Cam Scott                 =  +0.66      271  |   +1.99  209 |   -1.34 2956 |   -0.93 1670 |  Temple
1202  Dylan James               =  +0.66      238  |   -0.54 2295 |   +1.20  463 |  +19.13  211 |  George Washington
1203  Dillon Watt               =  +0.66      279  |   +0.62 1035 |   +0.04 1631 |   -0.75 1655 |  Army West Point
1204  Jonas Nichols             =  +0.66      100  |   +1.12  608 |   -0.47 2205 |   +6.52  972 |  Houston Christian
1205  Mike Broxton jr           =  +0.66      129  |   +1.43  416 |   -0.77 2512 |   -0.91 1666 |  UTSA
1206  David Terrell Jr.         =  +0.66      260  |   +0.16 1520 |   +0.50 1056 |  +10.22  695 |  SMU
1207  Fabian Flores             =  +0.66      160  |   -0.37 2112 |   +1.03  587 |  +13.03  488 |  DePaul
1208  Ethan Elliott             =  +0.65      159  |   -0.08 1775 |   +0.74  818 |   +5.29 1100 |  Northern Ky.
1209  Josh Irving               =  +0.65      147  |   -0.36 2105 |   +1.02  593 |  +15.21  382 |  Texas A&M
1210  Brett Freeman             =  +0.65      140  |   -0.49 2242 |   +1.14  501 |   -1.66 1751 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Martin Giant              =  +0.65      121  |   +0.81  851 |   -0.16 1867 |   -3.35 1925 |  UNC Greensboro
1212  Khaman Maker              =  +0.64      155  |   -0.08 1774 |   +0.72  835 |   +7.25  923 |  Marshall
1213  Uriyah Rojas              =  +0.64      243  |   +1.33  485 |   -0.69 2428 |   +9.19  773 |  Wyoming
1214  Alex Couto                =  +0.64       97  |   +0.18 1505 |   +0.46 1100 |   +4.19 1201 |  Oral Roberts
1215  Chike Ndefo               =  +0.64      113  |   -1.90 3181 |   +2.54   42 |   +8.38  835 |  Towson
1216  Caden Symons              =  +0.64      255  |   +0.54 1120 |   +0.10 1558 |   +1.77 1440 |  Evansville
1217  Abou Magassa              =  +0.64      138  |   +1.09  633 |   -0.45 2186 |   -2.16 1805 |  UNC Asheville
1218  Avery Thomas II           =  +0.63      226  |   -0.26 1977 |   +0.89  677 |   +5.65 1062 |  Kennesaw St.
1219  Emmanuel Stephen          =  +0.63      100  |   +0.84  832 |   -0.21 1936 |   +2.92 1331 |  CSUN
1220  Bryce Quinet              =  +0.63      329  |   +0.71  936 |   -0.08 1772 |   +1.40 1463 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Gerard O'Keefe            =  +0.63      318  |   +0.72  920 |   -0.09 1795 |   +5.42 1081 |  Columbia
1222  Evan Boisdur              =  +0.63      208  |   +0.15 1536 |   +0.48 1075 |   -1.18 1691 |  Abilene Christian
1223  Griffen Goodbary          =  +0.63       86  |   +0.27 1394 |   +0.35 1234 |   +6.12 1022 |  Drake
1224  Precious Idiaru           =  +0.63      255  |   +1.42  426 |   -0.79 2530 |   -0.25 1615 |  IU Indy
1225  Chase Martin              =  +0.62      190  |   -0.03 1716 |   +0.66  888 |   +0.27 1571 |  Oral Roberts
1226  Anton Bonke               =  +0.62      122  |   -0.17 1882 |   +0.80  761 |  +12.11  558 |  Michigan St.
1227  Jordan Watford            =  +0.62      319  |   +1.80  269 |   -1.18 2854 |   -4.15 2006 |  Queens (NC)
1228  Cameron Fens              =  +0.62       98  |   +0.38 1276 |   +0.24 1374 |   +7.62  888 |  North Carolina
1229  Will James, Jr.           =  +0.62      258  |   -0.18 1886 |   +0.80  763 |   -0.78 1662 |  Toledo
1230  Bryce Heard               =  +0.62      234  |   -0.08 1778 |   +0.70  849 |   +8.72  810 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Nate Pickens              =  +0.62      164  |   +0.46 1203 |   +0.16 1475 |  +11.90  576 |  BYU
1232  Boogie Fland              =  +0.62      121  |   +0.28 1383 |   +0.33 1255 |   +3.91 1228 |  Florida
1233  Jake Holmes               =  +0.62      159  |   +0.97  720 |   -0.35 2088 |   -2.48 1841 |  UC San Diego
1234  Aaron Goldstein           =  +0.61      125  |   +1.10  622 |   -0.48 2218 |   +2.46 1367 |  South Alabama
1235  A'lahn Sumler             =  +0.61      327  |   +0.60 1062 |   +0.02 1652 |   +9.28  760 |  Pittsburgh
1236  Oliver Junker             =  +0.61      103  |   +0.38 1274 |   +0.23 1391 |   -1.16 1687 |  North Dakota St.
1237  Peteris Pinnis            =  +0.61      116  |   -0.05 1731 |   +0.66  892 |  +15.80  351 |  Oregon St.
1238  LJ Smith                  =  +0.61      169  |   +1.08  637 |   -0.47 2206 |   +8.69  816 |  Ohio St.
1239  Elijah Saunders           =  +0.61      148  |   +0.92  769 |   -0.31 2033 |   +7.56  896 |  Providence
1240  Uriah Tenette             =  +0.60      268  |   +0.43 1228 |   +0.17 1455 |   +7.12  937 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Evan Stinson              =  +0.60      175  |   -0.57 2321 |   +1.18  476 |   +4.36 1185 |  Stanford
1242  Trevian Carson            =  +0.60      104  |   +0.33 1330 |   +0.27 1333 |  +12.86  502 |  Cincinnati
1243  Nehemiah Pollard          =  +0.60       94  |   +0.64 1015 |   -0.03 1706 |   +3.27 1291 |  Portland St.
1244  Adlan Elamin              =  +0.60      115  |   +0.22 1454 |   +0.38 1203 |  +11.87  581 |  Cincinnati
1245  Ben Shtolzberg            =  +0.60      150  |   +0.44 1218 |   +0.16 1478 |  +15.27  375 |  Murray St.
1246  Kyle Evans                =  +0.59      144  |   -0.27 1995 |   +0.87  696 |  +13.24  476 |  NC State
1247  Rylie Marshall            =  +0.59       83  |   -0.09 1791 |   +0.69  867 |   -1.93 1779 |  Central Ark.
1248  Triston Wilson            =  +0.59      283  |   +1.16  592 |   -0.57 2314 |   -6.17 2197 |  Presbyterian
1249  Stefanos Spartalis        =  +0.59      304  |   -0.63 2375 |   +1.22  448 |   -8.41 2393 |  Monmouth
1250  Braylon Wenger            =  +0.59      276  |   -0.30 2036 |   +0.89  680 |   +3.48 1276 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Jaydon Young              =  +0.58      154  |   +0.77  888 |   -0.18 1897 |   +7.58  894 |  North Carolina
1252  Kole Williams             =  +0.58      160  |   +0.36 1297 |   +0.23 1397 |   -3.18 1912 |  Le Moyne
1253  Josh Goodwin              =  +0.58       90  |   -0.05 1738 |   +0.63  921 |   +2.23 1398 |  Northeastern
1254  Tai Turnage               =  +0.58      212  |   +0.89  785 |   -0.31 2032 |   -1.99 1788 |  Quinnipiac
1255  Kayvaun Mulready          =  +0.58      358  |   +1.62  340 |   -1.04 2755 |   +9.23  766 |  Georgetown
1256  Camden Heide              =  +0.58      249  |   +0.75  898 |   -0.18 1887 |   +8.85  804 |  South Carolina
1257  Jacob Bascom              =  +0.57      147  |   -0.92 2609 |   +1.49  288 |   -2.18 1808 |  Central Mich.
1258  Jaziah Harper             =  +0.57      161  |   +1.78  286 |   -1.20 2867 |   -2.65 1857 |  North Dakota St.
1259  Isaac Celiscar            =  +0.57      235  |   -0.15 1856 |   +0.72  832 |  +10.69  658 |  Baylor
1260  Tyler Harris              =  +0.57       84  |   -0.89 2583 |   +1.46  312 |   +5.85 1045 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Anthony Parker            =  +0.57      299  |   -0.03 1717 |   +0.60  949 |   +0.72 1518 |  Delaware St.
1262  Jay Tyler                 =  +0.56      196  |   +0.38 1275 |   +0.18 1442 |   +3.06 1314 |  Louisiana Tech
1263  Yoav Berman               =  +0.56      300  |   +0.73  915 |   -0.17 1873 |   +7.81  876 |  Duquesne
1264  Cole Certa                =  +0.56      336  |   -0.13 1825 |   +0.69  864 |   +1.74 1443 |  Clemson
1265  Dominykas Pleta           =  +0.56      175  |   -0.23 1951 |   +0.79  771 |  +11.93  568 |  Iowa St.
1266  Jazz Gardner              =  +0.56      147  |   -0.46 2206 |   +1.02  591 |   +8.47  830 |  Saint Mary's (CA)
1267  Gus Yalden                =  +0.56      101  |   +0.51 1151 |   +0.05 1616 |   +3.75 1240 |  Vermont
1268  Jonas Boulefaa            =  +0.56      149  |   +0.72  929 |   -0.16 1862 |  +14.64  407 |  Murray St.
1269  Bryson Lucas              =  +0.56      274  |   +1.65  328 |   -1.09 2794 |   -2.61 1855 |  FGCU
1270  Kiyan Anthony             =  +0.56      185  |   -0.10 1807 |   +0.66  886 |   +7.33  916 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Ousseynou Sambe           =  +0.56      134  |   -0.26 1985 |   +0.82  737 |   +3.38 1282 |  UT Martin
1272  Matija Samar              =  +0.55      172  |   +1.47  397 |   -0.92 2656 |   +4.82 1142 |  Kansas City
1273  Antoine Hurns             =  +0.55      114  |   -0.65 2404 |   +1.21  457 |   +9.79  730 |  N.C. A&T
1274  Isaac Davis               =  +0.55      214  |   +0.57 1087 |   -0.02 1684 |   +2.43 1369 |  Utah Valley
1275  Tianhao (Howie) Wu        =  +0.55      124  |   +0.29 1375 |   +0.26 1355 |  -14.58 2862 |  Mississippi Val.
1276  Jaidyn Coon               =  +0.55       93  |   +0.38 1280 |   +0.17 1459 |  +14.60  411 |  Iowa
1277  Mekai Johnson             =  +0.54      111  |   -0.57 2324 |   +1.12  520 |   +6.06 1028 |  Saint Joseph's
1278  Dayton Forsythe           =  +0.54      138  |   +0.73  919 |   -0.18 1901 |   +7.49  905 |  Oklahoma
1279  Dwayne Aristode           =  +0.54      150  |   +1.08  634 |   -0.54 2290 |   +4.04 1213 |  Oregon
1280  Hudson Scroggins          =  +0.54       83  |   +0.53 1127 |   +0.01 1660 |   +5.46 1079 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Sean Logan                =  +0.54      276  |   -0.90 2591 |   +1.43  328 |   +5.07 1116 |  Saint Joseph's
1282  Nes Emeneke               =  +0.54      142  |   -0.26 1986 |   +0.80  755 |   +4.52 1170 |  UC Irvine
1283  Jamarion Davis-Fleming    =  +0.54      103  |   -0.92 2610 |   +1.46  314 |   +5.77 1049 |  Alabama
1284  RJ Jones                  =  +0.53      141  |   +0.50 1163 |   +0.04 1629 |   +0.85 1504 |  Washington St.
1285  Terry McMorris            =  +0.53      204  |   -0.62 2370 |   +1.15  488 |   +4.69 1155 |  San Diego
1286  Paulius Narvilas          =  +0.53      248  |   +0.82  845 |   -0.29 2010 |   +2.12 1406 |  VMI
1287  Zion Ibekwe               =  +0.53       97  |   +0.58 1080 |   -0.04 1717 |   -1.26 1702 |  Hampton
1288  Harrison Beauchamp        =  +0.53      100  |   +1.05  653 |   -0.52 2264 |   -5.50 2136 |  Central Ark.
1289  Isaiah Howard             =  +0.53      281  |   -0.09 1783 |   +0.62  939 |   -2.71 1861 |  Grambling
1290  Jahki Gupton              =  +0.53      151  |   +2.82   55 |   -2.29 3250 |   -7.47 2316 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Jaiden Glover-Toscano     =  +0.53      284  |   -0.03 1712 |   +0.56  991 |   +6.05 1029 |  Saint Joseph's
1292  TJ Power                  =  +0.53      367  |   +0.51 1147 |   +0.02 1649 |   +1.88 1429 |  Penn
1293  Lenny Anigbata            =  +0.53      229  |   +0.56 1089 |   -0.04 1712 |   +3.10 1311 |  Chattanooga
1294  Jalyn Collingwood         =  +0.52       90  |   +0.18 1502 |   +0.34 1248 |   +8.96  795 |  Mississippi St.
1295  Seven Spurlock            =  +0.52      127  |   +0.85  821 |   -0.33 2055 |   +2.56 1360 |  Oregon
1296  Chad Cook                 =  +0.52      114  |   -1.24 2857 |   +1.76  165 |   +3.52 1270 |  Richmond
1297  Izan Almansa              =  +0.52      218  |   -0.63 2373 |   +1.15  493 |   +4.97 1134 |  Gonzaga
1298  Sean Cusano               =  +0.52      114  |   +1.09  624 |   -0.58 2326 |   +4.57 1165 |  Chattanooga
1299  Benny Gealer              =  +0.51      243  |   +0.72  922 |   -0.21 1929 |   +5.55 1071 |  UIC
1300  Brady MacAdams            =  +0.51       99  |   -0.35 2089 |   +0.86  701 |   +2.38 1379 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Jayden Pretty             =  +0.51      111  |   +0.16 1516 |   +0.34 1240 |   +0.77 1511 |  South Carolina St.
1302  Deywilk Tavarez           =  +0.50      124  |   +1.09  631 |   -0.58 2329 |   -3.92 1982 |  Hofstra
1303  Evan Ashe                 =  +0.50      174  |   +0.19 1492 |   +0.31 1284 |   -1.15 1686 |  Binghamton
1304  Jamier Jones              =  +0.50      228  |   +0.25 1418 |   +0.25 1362 |   +9.51  745 |  Missouri
1305  Josiah Moore              =  +0.50      275  |   -0.36 2100 |   +0.86  702 |   +2.43 1370 |  Tulane
1306  Kam Burton                =  +0.50      256  |   +1.85  256 |   -1.35 2962 |   -1.03 1678 |  La Salle
1307  Ethan Croley              =  +0.50      252  |   +1.50  389 |   -0.99 2719 |   -2.72 1863 |  Jacksonville St.
1308  Aidan McDowell            =  +0.50      283  |   +0.18 1509 |   +0.33 1262 |   -4.56 2051 |  Sam Houston
1309  Elijah Gertrude           =  +0.50      196  |   -0.05 1733 |   +0.54 1012 |  +13.18  479 |  Virginia
1310  Stas Sivka                =  +0.50      172  |   +0.68  968 |   -0.18 1900 |   -0.05 1599 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Tyrin Jones               =  +0.50      324  |   +1.08  635 |   -0.59 2334 |   +0.16 1579 |  UNLV
1312  Jeremy Lorenz             =  +0.50      312  |   +1.20  565 |   -0.71 2445 |   +3.03 1320 |  St. Thomas (MN)
1313  Shane Blakeney            =  +0.49      129  |   +0.51 1149 |   -0.01 1681 |  +11.06  631 |  South Carolina
1314  Maruan Cicic              =  +0.49      122  |   +1.00  689 |   -0.51 2247 |   -1.55 1739 |  Green Bay
1315  Andrew Osasuyi            =  +0.49       95  |   -0.30 2029 |   +0.79  768 |   +7.23  925 |  Georgia
1316  Jaden Daughtry            =  +0.49      200  |   +0.29 1381 |   +0.21 1422 |   +7.17  929 |  Stony Brook
1317  Oliver Kanden             =  +0.49      109  |   +1.37  452 |   -0.88 2617 |   +1.79 1437 |  Pepperdine
1318  Ace Buckner               =  +0.49      346  |   +1.47  396 |   -0.99 2713 |   +1.34 1470 |  Clemson
1319  JT Pettigrew              =  +0.48      247  |   +0.73  918 |   -0.24 1958 |   +4.06 1212 |  Valparaiso
1320  Ernest Shelton            =  +0.48      240  |   +0.71  938 |   -0.23 1946 |  +12.78  511 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Malick Diallo             =  +0.48      135  |   -0.47 2228 |   +0.96  627 |   +2.77 1344 |  Loyola Chicago
1322  Howie Keene               =  +0.48      200  |   +0.34 1321 |   +0.15 1490 |   -2.03 1793 |  Montana St.
1323  Trey Harris III           =  +0.48      172  |   +0.16 1515 |   +0.32 1275 |   +0.46 1546 |  Tarleton St.
1324  Marcus Kell               =  +0.48      233  |   +0.66  985 |   -0.18 1895 |   +5.51 1076 |  Furman
1325  Alon Michaeli             =  +0.48      131  |   -0.20 1910 |   +0.68  872 |   +7.83  875 |  Saint Louis
1326  Dante Censori-Hercules    =  +0.48      144  |   -0.06 1745 |   +0.54 1015 |   -0.76 1658 |  Portland
1327  Spencer Ahrens            =  +0.48      294  |   +1.79  279 |   -1.31 2940 |   +6.19 1009 |  Boise St.
1328  Tom Stoiber               =  +0.48       78  |   -0.66 2412 |   +1.14  505 |  +10.65  663 |  Davidson
1329  Jamarion Batemon          =  +0.47      230  |   +0.13 1558 |   +0.34 1245 |  +12.38  542 |  Iowa St.
1330  Christophe Pare           =  +0.47      105  |   -0.97 2668 |   +1.45  320 |   -7.99 2364 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Eren Banks                =  +0.47      179  |   +0.32 1335 |   +0.15 1487 |   +0.00 1591 |  App State
1332  Okku Federiko             =  +0.47      250  |   +0.07 1624 |   +0.40 1164 |   -0.14 1606 |  Northwestern
1333  Aiden Disu                =  +0.47      258  |   -0.43 2167 |   +0.90  670 |   +3.57 1259 |  Iona
1334  Augustus Gerhart          =  +0.47      218  |   +0.40 1251 |   +0.07 1599 |   +3.20 1298 |  Penn
1335  Erik Makke                =  +0.47      215  |   +1.23  539 |   -0.77 2508 |   +3.03 1319 |  SFA
1336  Linus Holmstrom           =  +0.47      254  |   +0.26 1403 |   +0.20 1425 |   -1.88 1775 |  Youngstown St.
1337  Ethan Taylor              =  +0.46      118  |   +0.48 1186 |   -0.01 1679 |  +11.49  604 |  Michigan St.
1338  Baye Fall                 =  +0.46      108  |   +0.04 1649 |   +0.43 1142 |   +3.52 1266 |  Fresno St.
1339  De'Ante Green             =  +0.46      275  |   +0.66  994 |   -0.20 1917 |   +4.38 1182 |  Tennessee Tech
1340  Sam Walters               =  +0.46      185  |   +0.48 1182 |   -0.02 1692 |   -2.78 1871 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Maksim Brnovic            =  +0.46      156  |   +0.98  700 |   -0.53 2269 |  +11.13  625 |  Arizona
1342  Cam Thrower               =  +0.45      130  |   +0.36 1295 |   +0.09 1564 |   -0.99 1676 |  Elon
1343  Dominykas Daubaris        =  +0.45      146  |   +1.18  580 |   -0.73 2476 |   +8.91  800 |  California
1344  Erich Harding             =  +0.45      162  |   -1.09 2764 |   +1.54  267 |   +3.51 1271 |  Marshall
1345  Armon Almuttar            =  +0.45       89  |   -0.12 1816 |   +0.57  983 |   -4.00 1992 |  Northwestern St.
1346  LaDricus Pittman          =  +0.45      237  |   +0.70  945 |   -0.26 1968 |   -0.48 1635 |  Drexel
1347  Jordan Pyke               =  +0.45      278  |   +0.93  760 |   -0.48 2214 |   +7.93  866 |  Arkansas St.
1348  Sean Jones                =  +0.45      377  |   +0.10 1587 |   +0.34 1243 |   -1.37 1718 |  Toledo
1349  Cade Bennett              =  +0.44      160  |   +1.17  582 |   -0.73 2473 |   -3.80 1978 |  Northern Ariz.
1350  Fallou Diagne             =  +0.44       96  |   +0.57 1086 |   -0.13 1831 |   -2.04 1795 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Alliou Fall               =  +0.44      160  |   -1.04 2718 |   +1.48  295 |   +3.26 1293 |  Iona
1352  Jhett Carter              =  +0.44      208  |   +0.73  916 |   -0.29 2006 |   -1.05 1680 |  Wofford
1353  Wei Lin                   =  +0.44      142  |   +0.18 1500 |   +0.25 1361 |   +5.32 1093 |  Oregon
1354  Jerimiyah Smith           =  +0.44      103  |   +0.05 1639 |   +0.39 1188 |   +2.36 1382 |  UT Arlington
1355  Nikola Janicic            =  +0.43      160  |   -0.33 2067 |   +0.77  785 |   +4.26 1196 |  UT Martin
1356  Michael Belle             =  +0.43      162  |   +0.23 1443 |   +0.20 1427 |   +7.14  934 |  VCU
1357  Isaiah Chappell           =  +0.43      246  |   +0.24 1439 |   +0.20 1435 |   +3.59 1255 |  UC Davis
1358  Jeremiah Davis            =  +0.43      227  |   +1.62  339 |   -1.19 2857 |   -3.57 1949 |  Montana St.
1359  Jay Rodgers               =  +0.43       96  |   -0.01 1693 |   +0.44 1130 |   +6.84  954 |  Penn St.
1360  Trey Williams Jr          =  +0.43      131  |   +0.19 1488 |   +0.23 1390 |   +0.93 1499 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Perry Smith Jr.           =  +0.42       77  |   +0.36 1294 |   +0.07 1598 |   +8.29  840 |  Delaware St.
1362  Brandon Rechsteiner       =  +0.42      362  |   +0.08 1609 |   +0.34 1241 |   -2.15 1804 |  Kansas St.
1363  Ronnie Harrison           =  +0.42      242  |   +0.33 1328 |   +0.09 1567 |   -1.43 1725 |  Washington St.
1364  Devon Pryor               =  +0.42      226  |   -0.15 1853 |   +0.57  978 |   -2.30 1816 |  UTRGV
1365  Jorke Aav                 =  +0.42      159  |   -0.48 2235 |   +0.90  669 |   -0.50 1636 |  Longwood
1366  Ashton Simmons            =  +0.42       87  |   +0.60 1061 |   -0.18 1889 |   +6.97  950 |  SFA
1367  Matt Dann                 =  +0.42      102  |   +0.28 1390 |   +0.14 1494 |   -5.19 2114 |  Sam Houston
1368  Marcus Adams Jr.          =  +0.42      114  |   -1.19 2837 |   +1.61  234 |   +2.86 1333 |  Hawaii
1369  Olivier Rioux             =  +0.42      161  |   +0.37 1284 |   +0.05 1618 |   +2.97 1325 |  UC Irvine
1370  Kevon Vanderhorst         =  +0.42      379  |   -1.10 2775 |   +1.52  279 |   +1.39 1467 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Jonathan Griman           =  +0.41      102  |   -0.10 1802 |   +0.51 1037 |   +6.71  966 |  Arizona St.
1372  Xavier Amos               =  +0.41      131  |   -0.55 2310 |   +0.97  620 |   +6.13 1018 |  Loyola Chicago
1373  Makhan Diouf              =  +0.41      160  |   -0.25 1967 |   +0.66  890 |   -2.23 1811 |  Lindenwood
1374  Jaeden Roberts            =  +0.41      186  |   +0.29 1367 |   +0.12 1528 |   -2.90 1881 |  Western Caro.
1375  Kai Simpson               =  +0.41      246  |   +0.09 1598 |   +0.32 1265 |   -7.05 2275 |  Northwestern St.
1376  Dominic Pangonis          =  +0.41      111  |   +0.61 1042 |   -0.20 1925 |  +11.50  603 |  Wright St.
1377  Abdullah Ahmed            =  +0.41      183  |   -1.23 2852 |   +1.64  222 |   -0.08 1603 |  Massachusetts
1378  Kevin Paul Jr.            =  +0.40      138  |   +0.47 1195 |   -0.06 1746 |   +0.95 1498 |  Alabama A&M
1379  Landon Clark              =  +0.40      246  |   +0.49 1171 |   -0.09 1793 |   +0.62 1527 |  Princeton
1380  Gavin Lowe                =  +0.40      295  |   +0.75  902 |   -0.35 2082 |   -7.46 2313 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Cooper Schwieger          =  +0.40      140  |   -0.35 2093 |   +0.75  805 |  +12.93  495 |  Florida St.
1382  Mookie Cook               =  +0.39      186  |   +0.56 1091 |   -0.17 1869 |   +4.24 1198 |  San Jose St.
1383  Jaden Tengan              =  +0.39      321  |   +1.99  210 |   -1.60 3097 |   -5.79 2166 |  Long Beach St.
1384  Charles Johnston          =  +0.39      238  |   +1.49  392 |   -1.10 2798 |   +4.83 1141 |  Furman
1385  Jeremiah Jones            =  +0.39      248  |   +0.54 1118 |   -0.15 1845 |   +7.13  935 |  Lamar University
1386  Luke Jack                 =  +0.39      125  |   -0.69 2427 |   +1.08  554 |   -5.71 2155 |  Lipscomb
1387  Nick Petronio             =  +0.39      281  |   +0.50 1154 |   -0.11 1813 |   +3.29 1289 |  Delaware
1388  Terrance Arceneaux        =  +0.39      145  |   +0.18 1503 |   +0.21 1421 |  +16.31  326 |  George Washington
1389  Sayon Keita               =  +0.39      202  |   +0.23 1441 |   +0.15 1480 |   +5.09 1113 |  North Carolina
1390  Caden Bell                =  +0.39      212  |   +0.40 1252 |   -0.02 1683 |   -2.92 1884 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Mikehi Williams           =  +0.39      180  |   +0.88  793 |   -0.50 2231 |   +3.51 1272 |  Cornell
1392  Vasileious Pourlidas      =  +0.38      138  |   +0.83  836 |   -0.45 2184 |   +5.92 1039 |  N.C. A&T
1393  Sebastian Mack            =  +0.38      280  |   +0.45 1208 |   -0.06 1747 |   +0.73 1516 |  UNLV
1394  Ryan Hunt                 =  +0.38      126  |   +0.58 1079 |   -0.19 1915 |  +11.97  566 |  TCU
1395  Marin Petkov              =  +0.38      101  |   -0.33 2072 |   +0.72  840 |   +3.56 1262 |  Ohio
1396  Damarion Winston          =  +0.38      109  |   -1.14 2807 |   +1.52  277 |   -2.99 1889 |  A&M-Corpus Christi
1397  Elias Obenyah             =  +0.37      123  |   -0.01 1685 |   +0.38 1198 |   +3.92 1226 |  Stanford
1398  Parker Jones              =  +0.37      285  |   +0.96  727 |   -0.59 2335 |   -3.55 1947 |  Colgate
1399  Kaden Magwood             =  +0.37      125  |   -0.35 2084 |   +0.72  838 |  +10.56  672 |  Murray St.
1400  Chace Holley              =  +0.37      183  |   -0.41 2151 |   +0.78  778 |   +4.81 1143 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Mason Jones               =  +0.37      240  |   -0.95 2642 |   +1.32  390 |   -4.70 2064 |  Ball St.
1402  Pace Prosser              =  +0.37      417  |   +1.49  390 |   -1.12 2820 |   +3.00 1323 |  Siena
1403  Nic Codie                 =  +0.37      142  |   -0.92 2618 |   +1.29  411 |   +8.17  851 |  SMU
1404  Brycen Blaine             =  +0.36      328  |   -0.99 2682 |   +1.35  371 |   +2.68 1352 |  East Carolina
1405  Owen Bronston, Jr.        =  +0.36      134  |   +0.14 1545 |   +0.22 1398 |   -3.27 1919 |  Cleveland St.
1406  Zach Kinziger             =  +0.36      117  |   +0.77  882 |   -0.41 2138 |   +5.57 1070 |  Wisconsin
1407  Tre Powell                =  +0.36      110  |   +0.91  775 |   -0.55 2294 |  -10.86 2614 |  Alabama St.
1408  Brock Vice                =  +0.36      259  |   +0.90  776 |   -0.55 2292 |   -2.81 1873 |  Kansas St.
1409  Tristan Burth             =  +0.36      213  |   -0.77 2493 |   +1.12  516 |   -1.95 1784 |  New Haven
1410  Tijan Saine Jr.           =  +0.35      268  |   +0.90  778 |   -0.54 2287 |   +2.66 1354 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Jabri Fitzpatrick         =  +0.35      253  |   +0.26 1401 |   +0.09 1573 |   +3.00 1322 |  Eastern Mich.
1412  CHRIS.JONES               =  +0.35      163  |   -0.03 1704 |   +0.37 1206 |   +6.58  970 |  Georgia St.
1413  Darius Ratliff            =  +0.34      213  |   +0.46 1199 |   -0.12 1821 |  +14.64  406 |  Southern California
1414  Ozgur Cengiz              =  +0.34      135  |   +0.43 1230 |   -0.09 1782 |   +5.67 1060 |  Stony Brook
1415  Karl Poom                 =  +0.34      148  |   +1.03  679 |   -0.69 2427 |   -4.40 2039 |  North Dakota St.
1416  Issac Williamson          =  +0.34      188  |   -1.12 2793 |   +1.46  310 |   -0.21 1610 |  UNLV
1417  Trap Johnson              =  +0.34      265  |   -0.32 2049 |   +0.66  894 |   +1.32 1471 |  VMI
1418  Jaden Steppe              =  +0.34      195  |   +0.70  946 |   -0.37 2104 |   -2.89 1880 |  Montana St.
1419  Darius Adams              =  +0.34      187  |   -0.28 2004 |   +0.62  940 |  +12.81  507 |  NC State
1420  Elijah Brooks             =  +0.34      178  |   +0.25 1411 |   +0.08 1581 |   -1.73 1760 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Jamal Sumlin              =  +0.34      250  |   +0.63 1025 |   -0.29 2011 |   +0.55 1536 |  Kent St.
1422  Luke Rasmussen            =  +0.34      229  |   -0.21 1928 |   +0.54 1011 |   +3.67 1247 |  Marshall
1423  Mike Williams III         =  +0.34       83  |   -0.66 2409 |   +0.99  609 |   +3.89 1232 |  Tulsa
1424  Sam Wright                =  +0.34      244  |   +0.55 1100 |   -0.21 1937 |   -2.74 1865 |  Colgate
1425  Federico Grani            =  +0.33      107  |   +0.07 1616 |   +0.26 1351 |   +9.66  735 |  New Mexico
1426  Justin Bolis              =  +0.33      240  |   +0.50 1160 |   -0.17 1871 |   -7.13 2279 |  Omaha
1427  Jaxson Ford               =  +0.33      146  |   -0.33 2074 |   +0.67  878 |   -5.62 2147 |  East Texas A&M
1428  Michael Madueme           =  +0.33      165  |   -1.16 2815 |   +1.49  290 |   +5.15 1109 |  Columbia
1429  Joshua Skinner            =  +0.32      146  |   -1.34 2935 |   +1.67  203 |   -7.96 2360 |  LIU
1430  Cale Barclay              =  +0.32      190  |   +0.41 1247 |   -0.09 1787 |   -9.07 2455 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  BJ Ranson                 =  +0.32      286  |   -0.33 2071 |   +0.65  900 |   +4.62 1159 |  Saint Joseph's
1432  Brandon Garrison          =  +0.32      218  |   +1.60  344 |   -1.28 2924 |   +3.48 1274 |  Alabama
1433  Timoty van der Knaap      =  +0.31      175  |   -1.11 2781 |   +1.43  334 |   -2.38 1830 |  Bradley
1434  Mathieu Grujicic          =  +0.31      253  |   +0.16 1526 |   +0.16 1479 |   -1.94 1780 |  Radford
1435  Dwayne Pierce             =  +0.31      258  |   +0.24 1436 |   +0.07 1592 |   -4.63 2060 |  Grambling
1436  Myles Mayfield            =  +0.31      295  |   +0.53 1133 |   -0.22 1938 |   -4.74 2067 |  UNC Asheville
1437  Saliou Niang              =  +0.31      257  |   +0.47 1197 |   -0.16 1860 |  +13.84  448 |  LSU
1438  Kaleb Popotte             =  +0.31       94  |   -0.73 2462 |   +1.04  583 |   -9.06 2454 |  Chicago St.
1439  Eric Parnell              =  +0.30      123  |   +0.73  917 |   -0.42 2152 |   +3.38 1281 |  Georgia St.
1440  Aaron Ekwere              =  +0.30      288  |   -0.46 2201 |   +0.76  791 |   -3.72 1968 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Tylis Jordan              =  +0.30      364  |   +1.64  333 |   -1.34 2955 |   +5.00 1129 |  Georgia Tech
1442  Mynor Strong              =  +0.30      379  |   -0.28 1999 |   +0.57  979 |   -1.66 1750 |  Toledo
1443  Carlos Varela             =  +0.29      222  |   -0.81 2525 |   +1.10  528 |   -5.78 2165 |  UMBC
1444  Kent Jackson              =  +0.29      303  |   -0.21 1924 |   +0.50 1055 |   -4.76 2070 |  North Florida
1445  Ty Pence                  =  +0.29      184  |   -0.35 2095 |   +0.64  908 |   +6.28  996 |  Akron
1446  Izaiah Pasha              =  +0.29      208  |   -0.17 1881 |   +0.46 1102 |   +7.69  880 |  Duquesne
1447  Malik Shackleford         =  +0.28       83  |   +0.70  948 |   -0.42 2146 |  -12.85 2759 |  Coppin St.
1448  Ose Okojie                =  +0.28       79  |   +0.08 1603 |   +0.20 1431 |   +3.54 1264 |  Howard
1449  Ethan Lin                 =  +0.28      197  |   +0.97  715 |   -0.69 2434 |   +2.26 1393 |  Penn
1450  Nolan Winter              =  +0.28      253  |   +0.03 1650 |   +0.24 1375 |   +3.62 1251 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Dennis Parker, Jr.        =  +0.28      124  |   +0.88  792 |   -0.61 2364 |   +7.87  870 |  Kansas
1452  Tajuan Simpkins           =  +0.27      202  |   +1.45  408 |   -1.17 2845 |   +7.57  895 |  Mississippi St.
1453  Victory Onuetu            =  +0.27       99  |   -1.28 2895 |   +1.55  262 |   +5.80 1047 |  Wisconsin
1454  Brayden Young             =  +0.27      205  |   -1.21 2847 |   +1.48  297 |   -1.17 1689 |  Northeastern
1455  Caleb Hollenbeck          =  +0.27      198  |   +0.97  721 |   -0.70 2438 |   +3.84 1233 |  Tennessee Tech
1456  Jabez Jenkins             =  +0.27      214  |   -0.69 2438 |   +0.96  626 |   +1.50 1455 |  Belmont
1457  Tristan Hankins           =  +0.27      290  |   +0.68  966 |   -0.42 2143 |   -0.68 1649 |  UT Arlington
1458  Jayce Nathaniel           =  +0.26      188  |   -0.01 1691 |   +0.27 1336 |   +3.98 1216 |  UIC
1459  Quentin Duncan            =  +0.26      152  |   -0.13 1830 |   +0.39 1181 |   -6.85 2252 |  NJIT
1460  Tanner Hayhurst           =  +0.26      251  |   -0.80 2522 |   +1.07  564 |   +4.14 1205 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Andrija Vukovic           =  +0.26       77  |   +1.27  513 |   -1.01 2725 |  +16.24  330 |  George Washington
1462  Noah Mendy                =  +0.26      202  |   +0.56 1093 |   -0.30 2021 |   +3.46 1278 |  FIU
1463  Hamad Mousa               =  +0.26      229  |   +0.71  934 |   -0.46 2193 |   -8.27 2383 |  Cal Poly
1464  EJ Vernon                 =  +0.26      155  |   -0.76 2483 |   +1.01  595 |   +2.07 1414 |  Boston U.
1465  Isaiah Watts              =  +0.26      259  |   -0.01 1695 |   +0.27 1344 |   -3.66 1960 |  UTSA
1466  Jason Fontenet II         =  +0.25      266  |   +0.08 1602 |   +0.17 1457 |   +9.49  746 |  Rhode Island
1467  Chandler Jackson          =  +0.25      264  |   +1.13  604 |   -0.88 2609 |  -11.15 2644 |  Milwaukee
1468  Sheek Pearson             =  +0.25      103  |   +0.30 1360 |   -0.05 1727 |   +9.46  748 |  Saint Louis
1469  Donovan Williams Jr.      =  +0.25       92  |   +1.03  677 |   -0.78 2520 |   +9.13  777 |  Georgia
1470  Bryce Ruglass Dortch      =  +0.25      136  |   -0.17 1868 |   +0.41 1157 |   +9.24  763 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Shaun Wysocki             =  +0.25      352  |   +0.53 1136 |   -0.28 2000 |   -3.63 1957 |  Denver
1472  Braelon Green             =  +0.24      280  |   -0.65 2396 |   +0.89  679 |   +2.86 1334 |  Eastern Mich.
1473  Kany Musungay Tchanda     =  +0.24      126  |   +0.65 1007 |   -0.40 2133 |   -3.05 1897 |  Longwood
1474  Jack Graham               =  +0.24      274  |   -0.40 2133 |   +0.64  917 |   -1.61 1745 |  Marist
1475  Jalen Lyn                 =  +0.24      176  |   +0.52 1141 |   -0.28 1998 |   -3.67 1962 |  Little Rock
1476  Aidan Rice                =  +0.24      211  |   -0.05 1741 |   +0.29 1312 |   -3.07 1901 |  UC Riverside
1477  James O'Donnell           =  +0.24      127  |   -0.46 2204 |   +0.70  852 |   -0.00 1594 |  Portland
1478  Oliver Kullamäe           =  +0.24      172  |   +0.42 1244 |   -0.18 1890 |   +4.64 1157 |  San Jose St.
1479  Yaroslav Nikonov          =  +0.24      316  |   +0.58 1069 |   -0.35 2076 |   -1.94 1782 |  Portland St.
1480  Jaylen Fenner             =  +0.24      287  |   -0.20 1918 |   +0.44 1128 |   +2.95 1327 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Erwann Bussing            =  +0.24      146  |   -0.64 2388 |   +0.88  688 |   -2.18 1807 |  UAlbany
1482  Felipe Quinones           =  +0.24      323  |   +1.33  486 |   -1.09 2790 |   +1.40 1466 |  Fla. Atlantic
1483  CJ Beaumont               =  +0.23       97  |   -0.10 1799 |   +0.33 1257 |   +6.19 1008 |  Kennesaw St.
1484  Rahmir Barno              =  +0.23      171  |   +1.14  601 |   -0.90 2638 |   -1.99 1789 |  UC San Diego
1485  Malchiah Marable          =  +0.23      101  |   -0.73 2464 |   +0.96  623 |   -6.35 2208 |  Central Ark.
1486  Brock Felder              =  +0.23      106  |   +1.44  410 |   -1.21 2872 |   -6.09 2192 |  Weber St.
1487  Angelo Ciaravino          =  +0.23      277  |   +0.27 1398 |   -0.04 1707 |   -0.16 1607 |  Northwestern
1488  Dallas Hobbs              =  +0.23      206  |   +0.02 1663 |   +0.21 1418 |   +0.56 1534 |  Rice
1489  Filip Malesevic           =  +0.23       82  |   +0.57 1085 |   -0.35 2079 |  +14.31  422 |  Arizona St.
1490  Jackson Hicke             =  +0.22      334  |   -0.26 1981 |   +0.49 1066 |   +0.01 1589 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Tristen Guillouette       =  +0.22       81  |   +0.49 1168 |   -0.27 1991 |   -0.45 1631 |  FGCU
1492  Josh Reed                 =  +0.22      282  |   +0.20 1482 |   +0.02 1647 |   +3.64 1250 |  Penn St.
1493  Edward Onyia              =  +0.22      169  |   -0.26 1979 |   +0.48 1071 |   -1.17 1690 |  Marist
1494  Kanye Clary               =  +0.22       89  |   +0.15 1535 |   +0.07 1593 |   +3.48 1273 |  Oklahoma St.
1495  Christian Williams        =  +0.22      282  |   +0.49 1167 |   -0.27 1996 |   -0.01 1597 |  Cal St. Fullerton
1496  Jalen Langsy              =  +0.22      308  |   +0.49 1170 |   -0.27 1994 |   +1.59 1452 |  South Alabama
1497  James Morrow              =  +0.22      170  |   +0.31 1354 |   -0.09 1794 |   -8.44 2395 |  Jacksonville
1498  CJ Jones                  =  +0.22      302  |   -0.90 2596 |   +1.12  517 |   +2.91 1332 |  Pacific
1499  Carlos Medlock Jr.        =  +0.22      118  |   +0.54 1119 |   -0.32 2044 |   +9.58  742 |  Michigan St.
1500  Cal Liston                =  +0.21      106  |   +0.24 1431 |   -0.03 1703 |   +1.67 1449 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Krisnan-Cole Ioane        =  +0.21      156  |   -0.14 1837 |   +0.35 1239 |  -10.98 2623 |  UIW
1502  Elijah Flowers            =  +0.21       80  |   -0.20 1913 |   +0.41 1162 |   -5.55 2140 |  Holy Cross
1503  Dragos Lungu              =  +0.21      292  |   +0.87  805 |   -0.66 2408 |   +2.33 1387 |  Fresno St.
1504  Cameron Holmes            =  +0.21      180  |   +0.94  741 |   -0.73 2484 |  +10.17  701 |  Arizona
1505  Ognjen Stankovic          =  +0.21      263  |   -0.43 2171 |   +0.64  916 |   -4.42 2040 |  Manhattan
1506  Mason Lee                 =  +0.20      209  |   +0.55 1103 |   -0.34 2071 |   -1.31 1711 |  North Florida
1507  Makhi Leach               =  +0.20      262  |   +1.14  599 |   -0.93 2675 |   +3.23 1295 |  Bowling Green
1508  Jackson Kiss              =  +0.20      176  |   -0.40 2132 |   +0.60  954 |   +0.48 1543 |  UNLV
1509  Kylan Howze               =  +0.20      192  |   -0.16 1864 |   +0.36 1220 |   +5.70 1056 |  Old Dominion
1510  Jarne Elouna Eyenga       =  +0.20      136  |   +1.24  531 |   -1.04 2759 |   +0.48 1544 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Connor Teasley            =  +0.20      108  |   -0.11 1810 |   +0.31 1292 |  -12.54 2739 |  Bethune-Cookman
1512  Oskar Stumer              =  +0.20      288  |   +0.13 1549 |   +0.07 1596 |   -3.47 1939 |  Denver
1513  Christian Alston          =  +0.20      168  |   +0.98  705 |   -0.78 2524 |   -1.28 1706 |  Tennessee St.
1514  Lucas Toukam              =  +0.20      242  |   +0.23 1448 |   -0.03 1698 |   -6.70 2233 |  Northern Ariz.
1515  Ty-Laur Johnson           =  +0.20      237  |   -0.71 2450 |   +0.91  666 |   -2.36 1829 |  Tennessee St.
1516  Zack Davidson             =  +0.20      196  |   +0.09 1594 |   +0.11 1542 |   +3.52 1265 |  Hawaii
1517  Jacob McFarland           =  +0.20       90  |   +0.28 1386 |   -0.08 1773 |   +3.69 1246 |  Pacific
1518  Alex Atkinson             =  +0.19      129  |   -1.35 2938 |   +1.55  265 |   +5.05 1119 |  Towson
1519  Marcus McDonald           =  +0.19      139  |   -0.06 1754 |   +0.26 1357 |   -9.88 2533 |  LSU New Orleans
1520  Jacob Meyer               =  +0.19      390  |   -0.10 1801 |   +0.29 1314 |   +2.84 1336 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Justin McBride            =  +0.19      108  |   +0.46 1204 |   -0.27 1992 |   +6.11 1023 |  Kentucky
1522  Deke Cooper Jr            =  +0.19      171  |   +0.62 1040 |   -0.43 2157 |   +1.38 1468 |  Army West Point
1523  Christian Jones           =  +0.19      217  |   +0.26 1410 |   -0.07 1750 |  +12.69  517 |  Murray St.
1524  Matt Mayock               =  +0.19      283  |   +1.06  643 |   -0.88 2607 |   -2.56 1849 |  American
1525  Preston Turner            =  +0.19      138  |   -1.17 2822 |   +1.36  369 |   -1.49 1735 |  UTSA
1526  Blake Nettles             =  +0.19      111  |   +0.23 1442 |   -0.05 1726 |  -11.85 2685 |  Jackson St.
1527  Chance Puryear            =  +0.18      204  |   +0.48 1184 |   -0.29 2017 |   -1.76 1763 |  Indiana St.
1528  Karter Knox               =  +0.18      297  |   +0.50 1153 |   -0.32 2043 |   +1.97 1420 |  Louisville
1529  Owen Larson               =  +0.18      315  |   -0.06 1752 |   +0.24 1372 |   +1.82 1436 |  Drake
1530  Dayton Williams           =  +0.18       93  |   +0.49 1174 |   -0.31 2026 |   +5.36 1088 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Cauã Pacheco              =  +0.18      210  |   -0.31 2043 |   +0.49 1060 |   -2.78 1870 |  Troy
1532  Dylan Benner              =  +0.18      180  |   +0.28 1384 |   -0.11 1811 |   -2.29 1815 |  Army West Point
1533  Isaiah Miranda            =  +0.17       83  |   -0.13 1832 |   +0.30 1304 |  -10.94 2620 |  Grambling
1534  Josh Smith                =  +0.17      206  |   +0.61 1050 |   -0.44 2173 |   -5.69 2153 |  Southern Ind.
1535  Cooper Haynes             =  +0.17       85  |   -0.01 1692 |   +0.18 1449 |   +1.83 1434 |  Belmont
1536  Tiefing Diawara           =  +0.17      117  |   +1.55  361 |   -1.39 2985 |   +6.80  958 |  South Fla.
1537  Makuei Riek               =  +0.16      254  |   -0.53 2285 |   +0.69  858 |   +1.77 1438 |  Evansville
1538  Jefferson McLamb          =  +0.16      195  |   -0.07 1765 |   +0.23 1389 |   -2.48 1840 |  Charleston So.
1539  Nyk Lewis                 =  +0.16      280  |   +0.76  893 |   -0.59 2344 |   +7.25  921 |  VCU
1540  Reese Miller              =  +0.16      246  |   -0.55 2300 |   +0.70  846 |   +5.53 1073 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Julius Price              =  +0.16      357  |   +0.44 1221 |   -0.28 2001 |   +5.24 1103 |  Stanford
1542  Victor Okojie             =  +0.16      373  |   +0.13 1552 |   +0.03 1640 |   -0.45 1629 |  UMass Lowell
1543  Jayden Fort               =  +0.15       80  |   +1.52  375 |   -1.37 2976 |   +2.66 1353 |  Charlotte
1544  Chance Trujillo           =  +0.15      279  |   -0.99 2681 |   +1.14  498 |   +2.72 1348 |  Hawaii
1545  Freddie Dilione V         =  +0.15      195  |   -1.81 3151 |   +1.97  120 |   +5.73 1052 |  Georgia
1546  Jordan Marsh              =  +0.15      149  |   +0.36 1292 |   -0.21 1935 |   -0.10 1605 |  Temple
1547  Luke Isaak                =  +0.14       84  |   -0.49 2248 |   +0.64  915 |   +5.71 1055 |  UC Irvine
1548  Madison Durr              =  +0.14      249  |   -0.21 1931 |   +0.35 1231 |   -9.95 2542 |  Monmouth
1549  Mikah Ballew              =  +0.14      270  |   +0.40 1254 |   -0.26 1971 |   -1.54 1738 |  CSUN
1550  Jake Davis                =  +0.14      120  |   -1.09 2763 |   +1.22  444 |   -6.00 2181 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Victor Valdes             =  +0.13      279  |   +0.52 1138 |   -0.39 2126 |   +1.95 1423 |  Georgia Tech
1552  Del Jones                 =  +0.13       98  |   -0.94 2627 |   +1.07  560 |   +9.00  792 |  Seton Hall
1553  Daniel Ogunyemi           =  +0.13      267  |   +0.41 1246 |   -0.28 1999 |   -5.17 2113 |  Yale
1554  Cooper Noard              =  +0.13      264  |   +1.23  541 |   -1.10 2803 |   -1.12 1685 |  Samford
1555  Ali Diouf                 =  +0.13      103  |   +1.04  667 |   -0.91 2646 |   -3.82 1979 |  Quinnipiac
1556  Jaen Chatman              =  +0.13       83  |   +0.64 1008 |   -0.51 2252 |  +10.06  709 |  Rhode Island
1557  Roddy Gayle Jr.           =  +0.13      256  |   -0.00 1683 |   +0.13 1506 |   +1.07 1491 |  Michigan
1558  Levi Ball                 =  +0.13      199  |   -0.53 2290 |   +0.66  882 |   +5.43 1080 |  Kennesaw St.
1559  EJ Walker                 =  +0.13      180  |   +0.20 1476 |   -0.08 1762 |   +0.46 1545 |  Western Ky.
1560  Dontae Russo-Nance        =  +0.13      144  |   -0.52 2275 |   +0.65  903 |   +6.17 1015 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Chris Uwayo Jr            =  +0.13      108  |   -0.49 2250 |   +0.62  933 |   +0.00 1592 |  UTRGV
1562  Jaylen Thompson           =  +0.13      193  |   -0.86 2559 |   +0.99  612 |   +2.07 1413 |  Pacific
1563  Eli Pippins               =  +0.12      253  |   -0.39 2126 |   +0.51 1039 |  -19.48 3060 |  Mississippi Val.
1564  Jackson Cooper            =  +0.12      257  |   -0.60 2354 |   +0.73  824 |   -1.87 1774 |  Indiana St.
1565  Chidi Chiakwelu           =  +0.12      204  |   -0.01 1690 |   +0.13 1513 |   -6.75 2237 |  Presbyterian
1566  Ethan Sabec               =  +0.12       85  |   -0.35 2087 |   +0.47 1092 |   +0.92 1500 |  Princeton
1567  Devyn Martin              =  +0.12       93  |   -0.21 1934 |   +0.33 1254 |   -1.38 1719 |  Lipscomb
1568  Samuel Dada               =  +0.12      132  |   +0.89  782 |   -0.78 2519 |   -2.51 1844 |  Western Caro.
1569  TJ Robinson               =  +0.12      226  |   +0.21 1466 |   -0.09 1796 |   -1.43 1726 |  Longwood
1570  Madden Collins            =  +0.12      332  |   +1.60  345 |   -1.48 3042 |   -3.28 1920 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Riley Massey              =  +0.11      331  |   +1.00  690 |   -0.88 2618 |   -5.05 2098 |  North Dakota St.
1572  Gavin Headings            =  +0.11      115  |   +0.34 1319 |   -0.22 1943 |   -4.83 2074 |  Cleveland St.
1573  Kyle Waltz                =  +0.11      176  |   +0.78  877 |   -0.66 2413 |   +2.57 1358 |  Miami (OH)
1574  Isaiah Malone             =  +0.11      160  |   +0.64 1016 |   -0.53 2268 |   +3.09 1312 |  UCF
1575  Didier Maleng             =  +0.11       78  |   -0.22 1940 |   +0.33 1259 |   -5.12 2103 |  Southern Ind.
1576  David Torresani           =  +0.11      107  |   -1.46 3001 |   +1.57  253 |   +9.42  753 |  San Diego St.
1577  Jeremy Elyzee             =  +0.11      310  |   +1.29  504 |   -1.18 2848 |   +0.55 1537 |  UAB
1578  Tony Williams             =  +0.11      266  |   -0.03 1710 |   +0.14 1497 |   +0.46 1548 |  Fairfield
1579  Akir Souare               =  +0.11      139  |   -0.20 1916 |   +0.31 1286 |   +8.42  834 |  Pittsburgh
1580  Ne'quan Brown             =  +0.11      207  |   +0.70  950 |   -0.59 2339 |   -2.15 1803 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Izzy Miles                =  +0.11       94  |   +0.02 1665 |   +0.09 1576 |   -6.78 2241 |  Northwestern St.
1582  Josiah Parker             =  +0.11      207  |   +0.61 1049 |   -0.50 2244 |   +7.11  938 |  Georgetown
1583  Anthony Isaac Jr.         =  +0.11      237  |   -0.07 1764 |   +0.18 1447 |   -4.22 2021 |  Purdue Fort Wayne
1584  CJ Happy                  =  +0.10      117  |   -0.59 2340 |   +0.69  856 |   +0.99 1494 |  Princeton
1585  AJ Abrams                 =  +0.10      193  |   -0.33 2070 |   +0.43 1134 |  -19.70 3064 |  Mississippi Val.
1586  Amir Taylor               =  +0.10      218  |   -0.17 1871 |   +0.26 1349 |   +3.29 1290 |  Kennesaw St.
1587  Lincoln Goodwin           =  +0.10      290  |   +1.59  347 |   -1.50 3050 |   +3.32 1285 |  Kansas City
1588  Dallis Dillard            =  +0.10      147  |   +0.25 1422 |   -0.15 1856 |   -2.69 1860 |  Temple
1589  Bradyn Hubbard            =  +0.09      175  |   +1.19  577 |   -1.09 2795 |   -4.16 2007 |  Little Rock
1590  Vice Zanki                =  +0.09      105  |   +0.17 1510 |   -0.08 1771 |   -2.73 1864 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  B.B. Knight               =  +0.09       83  |   -0.22 1947 |   +0.31 1279 |   -1.51 1737 |  UTRGV
1592  Ty'Reek Coleman           =  +0.09      141  |   +0.60 1057 |   -0.51 2254 |  +10.31  690 |  Iowa
1593  Justin Houser             =  +0.09      173  |   -0.19 1897 |   +0.28 1330 |   -3.63 1956 |  FGCU
1594  Tristan Thompson          =  +0.09      260  |   -1.35 2937 |   +1.43  327 |   -5.16 2111 |  Coastal Carolina
1595  Brennan Miller            =  +0.08      219  |   +0.53 1131 |   -0.44 2179 |   -4.20 2017 |  SIUE
1596  Shawn Simmons II          =  +0.08       83  |   +0.14 1539 |   -0.06 1742 |   +4.90 1138 |  Houston Christian
1597  Mantas Kocanas            =  +0.08      103  |   +0.16 1522 |   -0.08 1761 |   +5.04 1121 |  California
1598  Tyran Mason               =  +0.08      266  |   -0.32 2057 |   +0.40 1166 |   +0.77 1510 |  ETSU
1599  Khani Rooths              =  +0.08      238  |   -1.05 2727 |   +1.13  511 |   +5.73 1053 |  Oklahoma
1600  Jaheem Webber             =  +0.08      190  |   -0.03 1706 |   +0.11 1538 |   +4.95 1135 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Brandon Hall              =  +0.08       86  |   +0.43 1225 |   -0.35 2093 |   +6.26 1002 |  Duquesne
1602  Marvin McGhee IV          =  +0.08      163  |   +0.98  710 |   -0.90 2633 |   +9.22  767 |  UC Santa Barbara
1603  Xander Pintelon           =  +0.08      168  |   -0.39 2121 |   +0.46 1101 |   +6.97  949 |  Wake Forest
1604  Jonathan Moss             =  +0.07      128  |   -0.62 2367 |   +0.69  859 |   -1.58 1741 |  App State
1605  Austin Williford          =  +0.07      210  |   -0.84 2543 |   +0.91  652 |   +5.53 1072 |  Saint Joseph's
1606  Luke Skaljac              =  +0.07      212  |   +0.64 1017 |   -0.56 2305 |   +2.10 1408 |  Miami (OH)
1607  Assane Diop               =  +0.07      293  |   +1.35  472 |   -1.28 2917 |   +2.24 1396 |  Kansas City
1608  Alton Hamilton IV         =  +0.07      267  |   -0.44 2177 |   +0.51 1045 |  -10.98 2625 |  Eastern Wash.
1609  Jayden Ndjigue            =  +0.07      110  |   -0.51 2259 |   +0.58  975 |   -4.40 2038 |  Massachusetts
1610  Jackson Holcombe          =  +0.07      244  |   -0.55 2306 |   +0.62  935 |   +1.65 1451 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Greg Jones                =  +0.07      239  |   +0.37 1287 |   -0.30 2019 |   -2.75 1866 |  American
1612  Kaden Tate                =  +0.07      173  |   -1.65 3096 |   +1.71  184 |   -6.22 2201 |  North Dakota St.
1613  Quintero Barnett          =  +0.06      284  |   -0.44 2182 |   +0.50 1052 |   -1.48 1732 |  Middle Tenn.
1614  Arterio Morris            =  +0.06      177  |   -0.44 2189 |   +0.50 1049 |   -2.26 1812 |  Tennessee St.
1615  Elidjah Savane            =  +0.06      224  |   -1.04 2722 |   +1.10  531 |   -1.06 1682 |  Ga. Southern
1616  Jameel Morris             =  +0.06      196  |   -0.19 1904 |   +0.25 1365 |  -12.08 2703 |  Bethune-Cookman
1617  EESHER.SINGH.SARAI        =  +0.06      126  |   +0.47 1194 |   -0.41 2140 |   -8.52 2406 |  Winthrop
1618  Tyler Kropp               =  +0.05      183  |   -0.94 2630 |   +1.00  607 |   -3.92 1983 |  Washington St.
1619  Dalton Scantlebury        =  +0.05      130  |   +0.10 1589 |   -0.05 1725 |   +0.90 1501 |  Penn
1620  Blake Forrest             =  +0.05      224  |   -0.29 2016 |   +0.34 1242 |   -4.37 2034 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Tahlan Pettway            =  +0.05      343  |   +1.23  544 |   -1.18 2846 |   +5.09 1115 |  UNCW
1622  Gioacchino Panzini        =  +0.05      119  |   -0.45 2200 |   +0.51 1047 |   +3.04 1317 |  Cornell
1623  Elijah Hulsewe            =  +0.05       83  |   +0.28 1391 |   -0.23 1945 |   +6.36  986 |  UCF
1624  RJ Greer                  =  +0.05      140  |   +0.85  824 |   -0.80 2542 |   -3.73 1969 |  UNC Greensboro
1625  Denis Badalau             =  +0.05       85  |   -0.44 2179 |   +0.49 1065 |   +3.30 1288 |  Towson
1626  Louis Hutchinson          =  +0.05      125  |   -0.24 1962 |   +0.29 1316 |   -9.26 2469 |  West Ga.
1627  Mitchell Taylor           =  +0.05      189  |   -0.70 2446 |   +0.75  803 |   -2.33 1819 |  South Carolina St.
1628  Isaiah Manning            =  +0.05      158  |   -0.42 2159 |   +0.46 1096 |   -3.00 1892 |  Western Caro.
1629  Jayden Harrington         =  +0.04      130  |   -1.05 2728 |   +1.09  543 |   -4.31 2032 |  Colgate
1630  Courtland Muldrew         =  +0.04      114  |   -0.27 1990 |   +0.31 1290 |  +10.11  706 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Jack Medalie              =  +0.04      118  |   -0.57 2319 |   +0.61  944 |   -7.42 2309 |  Stonehill
1632  Diego Garavaglia          =  +0.04       89  |   +0.56 1095 |   -0.52 2260 |   +9.90  723 |  Rutgers
1633  Elhadji Diallo            =  +0.04      137  |   -1.45 2992 |   +1.48  294 |   -1.08 1683 |  UMass Lowell
1634  Max Majerle               =  +0.04      144  |   +1.33  484 |   -1.30 2933 |   -9.80 2521 |  Northern Ariz.
1635  Brendan Coyle             =  +0.03      348  |   -0.13 1829 |   +0.16 1469 |   +2.33 1386 |  Siena
1636  Noah Pagotto              =  +0.03      321  |   -0.32 2060 |   +0.36 1224 |   -2.87 1877 |  Northern Ky.
1637  Will McClendon            =  +0.03      220  |   +0.82  844 |   -0.79 2532 |   +2.78 1341 |  Pepperdine
1638  Chaze Harris              =  +0.02      194  |   +0.89  784 |   -0.87 2600 |   +4.16 1203 |  Charlotte
1639  Mikhail Pocknett          =  +0.02      213  |   +0.20 1484 |   -0.18 1886 |  -10.04 2547 |  Gardner-Webb
1640  Brandon Ivery             =  +0.02       81  |   -0.83 2535 |   +0.85  712 |   +3.14 1307 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Baboucarr Njie            =  +0.02      153  |   -0.09 1782 |   +0.11 1543 |   -0.65 1647 |  Temple
1642  Jayden Dawson             =  +0.02      234  |   -0.22 1945 |   +0.24 1373 |   +3.07 1313 |  Loyola Chicago
1643  Josh Hayes                =  +0.02      174  |   -1.02 2703 |   +1.04  578 |   -0.50 1637 |  Tarleton St.
1644  Dylan Bordon              =  +0.02      304  |   -0.34 2080 |   +0.36 1222 |   +3.01 1321 |  San Francisco
1645  Wyatt DeGraaf             =  +0.02      106  |   +0.12 1574 |   -0.10 1804 |   -0.44 1628 |  Brown
1646  Tom House                 =  +0.02      267  |   +0.73  913 |   -0.72 2458 |   +4.63 1158 |  Furman
1647  Markus Maxwell-Grimes     =  +0.01      105  |   +0.44 1216 |   -0.43 2156 |   -7.28 2292 |  Mercyhurst
1648  Ryan Zan                  =  +0.01      343  |   -0.44 2180 |   +0.45 1112 |   -2.11 1802 |  New Hampshire
1649  Zsombor Maronka           =  +0.01      119  |   +1.01  688 |   -0.99 2720 |  +11.02  634 |  St. John's (NY)
1650  Chudi Dioramma            =  +0.01      160  |   +0.13 1566 |   -0.11 1816 |   +2.48 1364 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Aeneas Alexander          =  +0.01      184  |   -0.57 2325 |   +0.58  965 |   +3.22 1296 |  North Texas
1652  Liam McChesney            =  +0.01      184  |   +0.36 1296 |   -0.35 2081 |   -4.98 2090 |  Manhattan
1653  Ryan Agarwal              =  +0.01      235  |   -0.36 2099 |   +0.37 1212 |   +2.05 1415 |  Loyola Chicago
1654  BJ Omot                   =  +0.01      176  |   -0.21 1930 |   +0.22 1405 |   -3.44 1935 |  CSUN
1655  Deng Garang               =  +0.01       84  |   +0.75  897 |   -0.74 2494 |   +1.05 1493 |  Illinois St.
1656  Javion Guy-King           =  +0.01      157  |   -0.55 2307 |   +0.56  997 |   -2.31 1817 |  Ball St.
1657  Hudson Franz              =  +0.00      309  |   -0.42 2158 |   +0.42 1151 |   -4.78 2071 |  Maine
1658  Ashley Sims, II           =  +0.00      281  |   -0.30 2028 |   +0.30 1305 |  -10.81 2605 |  Southeastern La.
1659  Bowyn Beatty              =  +0.00      119  |   +0.42 1238 |   -0.42 2149 |   -3.75 1971 |  La Salle
1660  Charlie Dimmock           =  -0.00       97  |   -0.29 2015 |   +0.29 1319 |   -5.72 2156 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Cian Medley               =  -0.00      350  |   -0.64 2386 |   +0.63  918 |   +1.71 1445 |  East Carolina
1662  Anthony Thompson          =  -0.00      199  |   -0.09 1787 |   +0.08 1578 |   +6.29  994 |  Ohio St.
1663  Je'Shawn Stevenson        =  -0.00      295  |   +0.26 1402 |   -0.27 1986 |   +1.84 1433 |  North Texas
1664  Dimitri Clerc             =  -0.00       96  |   -0.25 1971 |   +0.25 1369 |   +0.39 1559 |  Massachusetts
1665  Bradey Henige             =  -0.01      246  |   +1.15  594 |   -1.15 2834 |   +1.29 1472 |  Fresno St.
1666  Youssouf Singare          =  -0.01      170  |   -1.06 2748 |   +1.06  570 |  -21.51 3116 |  Wagner
1667  Tayeshaun Smith           =  -0.01      123  |   -0.61 2360 |   +0.60  953 |   -4.17 2012 |  Western Caro.
1668  Christopher Parker        =  -0.01      159  |   -1.19 2839 |   +1.18  475 |   -4.53 2045 |  South Carolina St.
1669  TJ Burch                  =  -0.02      187  |   -0.44 2187 |   +0.43 1144 |   +0.90 1502 |  Utah
1670  Tiger Cuff                =  -0.02       88  |   -0.41 2147 |   +0.39 1190 |   +2.68 1351 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Cole Crissman             =  -0.02       88  |   -0.89 2586 |   +0.87  692 |   -1.85 1772 |  Ga. Southern
1672  Katrelle Harmon           =  -0.02      230  |   +0.09 1597 |   -0.11 1812 |   +3.25 1294 |  Creighton
1673  Tolu Samuels              =  -0.02       82  |   -0.05 1732 |   +0.02 1644 |   +4.80 1146 |  NIU
1674  Demetrius Lilley          =  -0.03      258  |   +0.06 1630 |   -0.09 1781 |   -1.19 1692 |  Binghamton
1675  Quentin Heady             =  -0.03      132  |   +1.31  491 |   -1.34 2959 |   -9.89 2537 |  Bethune-Cookman
1676  Maki Johnson              =  -0.03      200  |   +1.42  422 |   -1.45 3018 |   +1.68 1448 |  ETSU
1677  Brice Dessert             =  -0.03      182  |   +0.05 1640 |   -0.08 1766 |  +12.26  548 |  LSU
1678  Bol Dengdit               =  -0.03      230  |   -0.52 2278 |   +0.49 1058 |   +2.78 1342 |  Hawaii
1679  Dillon Tingler            =  -0.03      161  |   -0.26 1983 |   +0.23 1388 |   -1.47 1730 |  Drexel
1680  Justus McNair             =  -0.03      212  |   +0.02 1662 |   -0.06 1736 |   +2.15 1404 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Jarred Hall               =  -0.03      135  |   +0.69  962 |   -0.72 2465 |   -1.46 1727 |  Middle Tenn.
1682  Eian Elmer                =  -0.04      206  |   -0.46 2207 |   +0.42 1147 |   +3.90 1231 |  Wisconsin
1683  Luka Toews                =  -0.04      204  |   -0.40 2136 |   +0.36 1221 |   +4.46 1174 |  Furman
1684  Bailey Nunn               =  -0.04      216  |   -0.14 1842 |   +0.11 1544 |   +0.26 1572 |  Cal St. Fullerton
1685  Terry Coner Jr.           =  -0.04      314  |   +0.32 1339 |   -0.36 2095 |   -1.69 1755 |  California Baptist
1686  Nate Guerengomba          =  -0.04      117  |   +0.46 1206 |   -0.50 2233 |   -7.83 2347 |  Quinnipiac
1687  Josh Jones                =  -0.04      196  |   -0.68 2425 |   +0.64  910 |   -0.80 1663 |  North Dakota
1688  Jasraj Gill               =  -0.04      281  |   +0.23 1450 |   -0.27 1990 |   -2.34 1823 |  Lafayette
1689  Sasha Savkov              =  -0.04      270  |   -0.41 2149 |   +0.36 1218 |   +2.63 1355 |  UT Martin
1690  Sasa Ciani                =  -0.05      111  |   -0.09 1794 |   +0.05 1617 |   -7.93 2356 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Mason Ritter              =  -0.05      263  |   +0.38 1271 |   -0.43 2160 |   +3.97 1218 |  Columbia
1692  Danny Carbuccia           =  -0.05      287  |   -1.13 2796 |   +1.08  556 |   +0.07 1586 |  Massachusetts
1693  Boden Williams            =  -0.05      282  |   +0.19 1489 |   -0.25 1961 |   -4.26 2027 |  Oral Roberts
1694  Tyler Nelson              =  -0.05      267  |   +1.36  461 |   -1.41 2998 |   +5.32 1095 |  UNCW
1695  Latief Lorenzano-White    =  -0.06      236  |   -0.10 1798 |   +0.04 1628 |   -1.98 1787 |  Drexel
1696  Julian Bowie              =  -0.06      170  |   +1.19  572 |   -1.25 2899 |   +2.43 1371 |  Boise St.
1697  Will Lovings-Watts        =  -0.06      290  |   +0.88  800 |   -0.93 2672 |   -9.88 2536 |  Chicago St.
1698  Christian King            =  -0.06      196  |   +0.64 1011 |   -0.70 2437 |   -4.25 2022 |  Montana St.
1699  Jack Payne                =  -0.06      312  |   -0.15 1857 |   +0.09 1568 |   -6.32 2205 |  Long Beach St.
1700  Bryson Wilson             =  -0.06      124  |   -0.46 2208 |   +0.40 1175 |   -5.83 2167 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Tyler Behrend             =  -0.06      163  |   +0.20 1486 |   -0.26 1972 |   +6.51  973 |  Grand Canyon
1702  Clayton Parker            =  -0.06      249  |   +1.64  331 |   -1.71 3134 |   -7.31 2298 |  Morehead St.
1703  Mayar Wol                 =  -0.06       81  |   -0.78 2502 |   +0.72  841 |   +9.60  740 |  Seton Hall
1704  Kedrick Curtis            =  -0.07      263  |   +1.54  365 |   -1.61 3101 |   -1.96 1786 |  Sacred Heart
1705  Micah Smith               =  -0.07      154  |   -0.20 1915 |   +0.13 1511 |   -5.24 2118 |  West Ga.
1706  Takai Simpkins            =  -0.07      223  |   +0.85  825 |   -0.92 2659 |   -8.03 2368 |  Lipscomb
1707  Camden Cerese             =  -0.07       78  |   -0.31 2041 |   +0.24 1385 |   -5.04 2097 |  Southern Miss.
1708  Carson Johnson            =  -0.07      385  |   -0.17 1878 |   +0.10 1560 |   -4.07 2000 |  Denver
1709  Eli Sancomb               =  -0.07      259  |   +0.72  930 |   -0.79 2531 |   +0.38 1561 |  Liberty
1710  Mier Panoam               =  -0.08      294  |   +0.72  925 |   -0.80 2541 |   -1.64 1749 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Ashton Reynolds           =  -0.08      142  |   -0.34 2077 |   +0.25 1360 |   -6.96 2265 |  Central Conn. St.
1712  Ramel Bethea              =  -0.09       85  |   -0.50 2255 |   +0.42 1152 |   -5.24 2119 |  The Citadel
1713  Michael Walz              =  -0.09      187  |   -0.67 2415 |   +0.58  972 |   +4.37 1184 |  Charlotte
1714  Chuck Love III            =  -0.09      180  |   -0.06 1747 |   -0.03 1702 |   -6.20 2200 |  Austin Peay
1715  Roger Fabrega Urpina      =  -0.09      294  |   +0.79  869 |   -0.88 2614 |   +2.46 1368 |  Fresno St.
1716  Timotej Malovec           =  -0.09      206  |   +0.80  862 |   -0.89 2627 |   -4.84 2076 |  Kansas St.
1717  Jaquan Womack             =  -0.09      264  |   +0.34 1317 |   -0.43 2165 |   +3.39 1280 |  Towson
1718  Kareem Thomas             =  -0.10       78  |   -1.85 3166 |   +1.75  168 |  +11.91  573 |  Seton Hall
1719  Kendrick De Luna          =  -0.10      165  |   -0.57 2322 |   +0.48 1081 |   -0.70 1651 |  Cal St. Fullerton
1720  Jean Lafleur              =  -0.10      109  |   -0.41 2154 |   +0.31 1278 |  -18.28 3023 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Jerry Easter II           =  -0.10       77  |   +0.25 1417 |   -0.35 2086 |   -2.35 1826 |  Oregon
1722  KK Robinson               =  -0.10      132  |   -0.32 2050 |   +0.22 1407 |   -7.30 2296 |  New Mexico St.
1723  Zack Parks                =  -0.10      244  |   -0.05 1744 |   -0.05 1723 |   -1.70 1756 |  North Dakota
1724  Mert Kocagozoglu          =  -0.11      127  |   +0.75  900 |   -0.85 2583 |   -7.79 2346 |  Bucknell
1725  Elías Pálsson             =  -0.11       82  |   +0.21 1472 |   -0.31 2035 |  -10.99 2628 |  Detroit Mercy
1726  Papa Amadou Kante         =  -0.11      145  |   +0.19 1495 |   -0.30 2020 |   -4.86 2077 |  Little Rock
1727  Eric Acker                =  -0.11      339  |   -0.22 1939 |   +0.11 1536 |   -4.26 2024 |  Northern Ky.
1728  Abdou Toure               =  -0.11      111  |   +0.07 1620 |   -0.18 1892 |  +12.11  559 |  Arkansas
1729  BJ Ward                   =  -0.11      274  |   +0.32 1340 |   -0.43 2161 |   -0.98 1674 |  ETSU
1730  Jeremiah Jenkins          =  -0.11      342  |   -0.13 1826 |   +0.02 1654 |   -1.68 1754 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Keyon Kensie Jr.          =  -0.11      111  |   -0.17 1874 |   +0.06 1607 |   +3.33 1284 |  Nevada
1732  Carter Bjerke             =  -0.11      311  |   +0.25 1412 |   -0.37 2105 |   +2.08 1412 |  St. Thomas (MN)
1733  James Graham              =  -0.11      241  |   -0.40 2141 |   +0.29 1317 |   -2.00 1791 |  Alabama A&M
1734  Ricky Liburd              =  -0.12      200  |   +0.05 1638 |   -0.17 1870 |   +2.93 1330 |  Michigan
1735  Sebastian Akins           =  -0.12      228  |   -0.50 2256 |   +0.38 1194 |   -3.16 1909 |  Washington St.
1736  Isaiah Abraham            =  -0.13      262  |   +0.08 1611 |   -0.20 1923 |   -1.29 1708 |  Kansas St.
1737  Mikey Williams            =  -0.13       99  |   -1.41 2971 |   +1.28  414 |   -7.58 2328 |  Sacramento St.
1738  Cameron Jackson           =  -0.13      157  |   +1.15  593 |   -1.28 2920 |   -1.78 1765 |  Radford
1739  Jaden Slaughter           =  -0.13      212  |   +0.12 1572 |   -0.25 1962 |   -2.55 1846 |  Sacred Heart
1740  Sami Pissis               =  -0.13      228  |   +0.26 1404 |   -0.39 2130 |   -1.49 1734 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Samuel Nosakhare          =  -0.13      223  |   +0.31 1351 |   -0.45 2182 |   -9.43 2487 |  Gardner-Webb
1742  Eoin Dillon               =  -0.14      142  |   -0.38 2118 |   +0.24 1378 |   -2.55 1847 |  Belmont
1743  Carter Evanson            =  -0.14      275  |   -0.09 1795 |   -0.04 1719 |   -1.62 1746 |  North Dakota
1744  Louis OKeefe              =  -0.14      120  |   -1.28 2892 |   +1.14  504 |   -1.23 1696 |  Princeton
1745  Jaden Johnson             =  -0.14      256  |   +1.36  458 |   -1.50 3052 |   -2.57 1851 |  La Salle
1746  Anthony Ruffolo           =  -0.15      339  |   +0.02 1669 |   -0.16 1868 |   -0.67 1648 |  Charleston So.
1747  Noah Williams             =  -0.15      159  |   -1.30 2903 |   +1.15  492 |   -4.56 2053 |  Bradley
1748  Mari Jordan               =  -0.15      212  |   -0.39 2123 |   +0.23 1387 |  -12.10 2704 |  Bethune-Cookman
1749  Jaylen Washington         =  -0.15      273  |   -0.72 2458 |   +0.57  981 |   +3.66 1248 |  Western Mich.
1750  Youssouf Traore           =  -0.15      167  |   +0.97  712 |   -1.12 2821 |   +4.79 1147 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Jase Butler               =  -0.15      381  |   +1.19  574 |   -1.34 2960 |   +0.57 1533 |  Colorado St.
1752  Francis Chukwudebelu      =  -0.16       86  |   -0.46 2203 |   +0.30 1298 |   +1.90 1427 |  Santa Clara
1753  Jah Hatchett              =  -0.16      282  |   -0.46 2210 |   +0.30 1297 |   -0.28 1616 |  Fairfield
1754  Trent Middleton Jr.       =  -0.16      139  |   -0.48 2230 |   +0.32 1267 |   -4.88 2081 |  Louisiana
1755  Justin Moore              =  -0.16      290  |   -0.41 2155 |   +0.26 1356 |   -6.80 2246 |  Hofstra
1756  Zaxton King               =  -0.16      124  |   -1.47 3005 |   +1.31  401 |   +0.97 1495 |  Illinois St.
1757  Brenden Moss              =  -0.16      131  |   -0.40 2139 |   +0.24 1381 |   -1.59 1743 |  Kent St.
1758  Marshal Destremau         =  -0.16       80  |   -0.97 2667 |   +0.81  749 |   -8.74 2425 |  West Ga.
1759  Ja'Corey Lipkins          =  -0.16      225  |   -0.09 1790 |   -0.07 1752 |   -5.41 2133 |  UNC Asheville
1760  Cameron Elwer             =  -0.16      192  |   +0.94  740 |   -1.11 2808 |   +4.53 1168 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Junjie Wang               =  -0.17      284  |   -1.04 2716 |   +0.87  693 |   -1.35 1714 |  Massachusetts
1762  Tyler Lundblade           =  -0.17      207  |   -0.77 2497 |   +0.61  946 |   +5.01 1126 |  Tennessee
1763  Jed Miller                =  -0.17      226  |   +0.22 1451 |   -0.39 2127 |   -4.30 2029 |  Montana St.
1764  Aliou Maiga               =  -0.17      103  |   +0.25 1427 |   -0.42 2142 |   +5.02 1123 |  Arkansas St.
1765  Ty Robinson               =  -0.17      179  |   -0.35 2086 |   +0.18 1448 |   -9.16 2461 |  Central Ark.
1766  Stephen Williams          =  -0.17      251  |   +0.87  808 |   -1.04 2752 |   +1.16 1485 |  South Alabama
1767  Anthony Robinson          =  -0.17      216  |   +1.19  573 |   -1.36 2975 |   +2.20 1400 |  Pepperdine
1768  Tyler Mason               =  -0.17      240  |   -0.94 2631 |   +0.77  783 |   -9.35 2476 |  N.C. Central
1769  Jackson Paveletzke        =  -0.17      269  |   +0.36 1289 |   -0.54 2281 |   +2.68 1350 |  Ohio
1770  Sawyer Dotson             =  -0.18      121  |   -0.58 2332 |   +0.40 1169 |  -11.01 2630 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Sash Gavalyugov           =  -0.18      228  |   +0.49 1165 |   -0.67 2420 |   +4.28 1194 |  Santa Clara
1772  Amaree Abram              =  -0.18      247  |   -0.93 2623 |   +0.75  796 |   -2.41 1833 |  Drexel
1773  Japhet Moupadele          =  -0.18      184  |   -0.40 2142 |   +0.22 1404 |   -5.07 2101 |  Youngstown St.
1774  Jaylen Colon              =  -0.18      294  |   +0.25 1415 |   -0.43 2166 |   -2.28 1814 |  App State
1775  Nate Malosa               =  -0.18      229  |   -1.52 3025 |   +1.34  380 |  -12.45 2730 |  Milwaukee
1776  George Natsvlishvili      =  -0.18      152  |   +0.51 1150 |   -0.69 2429 |   -3.17 1910 |  Winthrop
1777  Phat Phat Brooks          =  -0.18      320  |   +0.55 1107 |   -0.73 2474 |   -7.05 2273 |  Central Mich.
1778  Jaxson Terry              =  -0.18      111  |   +0.69  963 |   -0.87 2601 |   -1.19 1693 |  Boston U.
1779  Mathis Courbon            =  -0.18      115  |   -0.49 2246 |   +0.31 1288 |  +10.79  650 |  Murray St.
1780  Eli Wilborn               =  -0.19      168  |   -1.64 3090 |   +1.45  316 |   -2.88 1879 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Terrell Wright            =  -0.19      155  |   -0.49 2247 |   +0.30 1303 |   -4.69 2061 |  UTRGV
1782  Gabriel Ferreira          =  -0.19      131  |   -1.27 2886 |   +1.08  555 |   -6.17 2198 |  Radford
1783  Rashaad Williams          =  -0.19      220  |   +0.20 1481 |   -0.39 2128 |   -0.53 1639 |  Ga. Southern
1784  Jayshayne Woodard         =  -0.19       95  |   -0.33 2063 |   +0.14 1500 |   +0.43 1555 |  East Carolina
1785  Sheridan Sharp            =  -0.19      272  |   -0.88 2575 |   +0.69  865 |  -10.16 2556 |  Nicholls
1786  Anquan Boldin Jr.         =  -0.19      206  |   +0.22 1457 |   -0.41 2136 |   -8.72 2423 |  Stonehill
1787  KC Ugwuakazi              =  -0.19      201  |   -0.79 2508 |   +0.59  957 |  -11.15 2645 |  Robert Morris
1788  Jasiah Jervis             =  -0.20      246  |   -0.66 2408 |   +0.46 1103 |   +8.12  854 |  Michigan St.
1789  Josiah Lawson             =  -0.20      189  |   -0.30 2038 |   +0.11 1540 |   +0.42 1556 |  Howard
1790  Hayden Johns              =  -0.20      183  |   -0.47 2221 |   +0.27 1341 |   -5.64 2149 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Marcus Jackson            =  -0.20      106  |   -0.77 2495 |   +0.56  989 |   -7.31 2297 |  Mercyhurst
1792  Declan Wucherpfennig      =  -0.20      255  |   -1.62 3082 |   +1.41  342 |   +2.30 1390 |  Fairfield
1793  Colton Watson             =  -0.20       91  |   -0.32 2058 |   +0.12 1525 |   -3.51 1942 |  Lehigh
1794  Ryan Kalambay             =  -0.20      124  |   -1.17 2824 |   +0.97  621 |   +2.25 1395 |  St. Bonaventure
1795  KC Ibekwe                 =  -0.20      172  |   -0.86 2562 |   +0.66  885 |   -2.57 1852 |  Portland St.
1796  Carmelo Adkins            =  -0.21      301  |   -0.12 1819 |   -0.09 1784 |   +1.86 1430 |  Rice
1797  Kareem Stagg              =  -0.21      200  |   +1.34  477 |   -1.55 3070 |   +2.03 1416 |  Georgia
1798  Zamoku Weluche-Ume        =  -0.21       88  |   -0.29 2018 |   +0.08 1582 |   +0.42 1557 |  Old Dominion
1799  Leroy Kelly IV            =  -0.21      272  |   -1.29 2900 |   +1.08  550 |   -2.80 1872 |  Tarleton St.
1800  Stevie Elam               =  -0.21      214  |   +0.37 1283 |   -0.58 2330 |   +1.46 1457 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Josiah Johnson            =  -0.21      192  |   -0.69 2435 |   +0.48 1072 |   +1.24 1476 |  UC Irvine
1802  KJ Martin Jr.             =  -0.21      197  |   +0.65 1004 |   -0.86 2593 |   +2.83 1337 |  San Jose St.
1803  Myles Walker              =  -0.21      109  |   -0.44 2186 |   +0.23 1394 |   +1.85 1432 |  Nevada
1804  Marcus Overstreet         =  -0.22       82  |   -0.10 1805 |   -0.11 1817 |   -7.21 2286 |  Southern Miss.
1805  Drew Steffe               =  -0.22      262  |   -0.28 2011 |   +0.07 1597 |   -4.02 1993 |  Buffalo
1806  Tony Duckett              =  -0.22      234  |   -0.05 1735 |   -0.17 1875 |   -4.13 2003 |  UC Riverside
1807  Colt Langdon              =  -0.22      106  |   +0.07 1615 |   -0.29 2012 |   +1.89 1428 |  Marshall
1808  Ruey Ruey                 =  -0.22      250  |   -0.29 2025 |   +0.08 1589 |   -2.53 1845 |  Niagara
1809  Josh Harris               =  -0.22      276  |   +0.68  971 |   -0.90 2630 |   +1.11 1487 |  Fla. Atlantic
1810  Dace Pleasant             =  -0.22      152  |   -1.40 2966 |   +1.18  470 |  -10.50 2584 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  DeShawn Gory              =  -0.22      324  |   +0.29 1371 |   -0.51 2255 |  +13.16  481 |  Oregon St.
1812  Lazerek Houston           =  -0.22      294  |   +1.13  605 |   -1.36 2969 |   -3.94 1985 |  Washington St.
1813  Trevor Manhertz           =  -0.23      129  |   +0.62 1033 |   -0.85 2579 |  +11.53  600 |  Indiana
1814  Dean Shepherd             =  -0.23      134  |   -0.09 1796 |   -0.13 1838 |   +0.61 1529 |  Delaware St.
1815  Ogbe Uagboe               =  -0.23      151  |   -0.26 1974 |   +0.03 1636 |   -5.24 2117 |  Cleveland St.
1816  Ndewedo Newbury           =  -0.23      164  |   -0.97 2661 |   +0.74  816 |   +4.11 1206 |  San Francisco
1817  Kheni Briggs              =  -0.23       76  |   -0.33 2069 |   +0.11 1548 |   -4.73 2066 |  New Haven
1818  Jack Daugherty            =  -0.23       84  |   -0.18 1891 |   -0.05 1728 |   -2.06 1796 |  NIU
1819  Nehemiah Lawrence         =  -0.23      106  |   -0.89 2584 |   +0.66  893 |  -12.79 2751 |  Hampton
1820  Julian Adigun             =  -0.24       92  |   -0.19 1895 |   -0.05 1729 |  -10.48 2582 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Osmar Garcia-Araujo       =  -0.24      115  |   -0.29 2022 |   +0.06 1609 |   -3.39 1929 |  Liberty
1822  Ayden Johnson             =  -0.24      294  |   -0.05 1739 |   -0.19 1903 |   -3.01 1895 |  Merrimack
1823  Ryan Lafferty             =  -0.24      153  |   -0.45 2192 |   +0.21 1416 |   -3.55 1948 |  Idaho
1824  Joe Sayler                =  -0.24      299  |   +0.71  942 |   -0.94 2681 |   +3.52 1267 |  South Dakota St.
1825  Ousmane Ndour             =  -0.24      169  |   -0.13 1833 |   -0.11 1810 |   +0.21 1577 |  North Texas
1826  Easton Reagan             =  -0.24      209  |   -1.23 2853 |   +0.99  610 |   -3.25 1917 |  UC Riverside
1827  Todd Jones Jr.            =  -0.24       87  |   +0.05 1635 |   -0.30 2018 |   -6.84 2250 |  Louisiana
1828  Malik Ferguson            =  -0.24      169  |   -0.58 2330 |   +0.33 1256 |  -19.82 3068 |  Southern U.
1829  Nick Jefferson            =  -0.24      268  |   +0.33 1324 |   -0.58 2327 |   -6.77 2238 |  Hofstra
1830  Julen Iturbe              =  -0.25      285  |   +0.07 1623 |   -0.31 2036 |   -3.47 1940 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Trashaun Combs-Pierce     =  -0.25       87  |   -0.45 2199 |   +0.21 1423 |   -6.43 2218 |  Louisiana Tech
1832  Aleks Szymczyk            =  -0.25       76  |   -0.32 2054 |   +0.07 1591 |   -1.04 1679 |  UC Davis
1833  Yoav Vitlem               =  -0.26      283  |   -1.25 2868 |   +0.99  611 |   +2.25 1394 |  San Francisco
1834  Alessandro Perotti        =  -0.26      152  |   -0.95 2649 |   +0.69  857 |   -4.18 2015 |  USC Upstate
1835  Amar Hot                  =  -0.26      101  |   +0.54 1113 |   -0.80 2540 |  -11.48 2655 |  East Texas A&M
1836  Jack Browder              =  -0.26      121  |   +0.58 1068 |   -0.84 2577 |   -0.77 1661 |  Campbell
1837  Caleb Jones               =  -0.26      320  |   +2.05  199 |   -2.31 3254 |   -8.42 2394 |  Queens (NC)
1838  Owen Kelly                =  -0.26      290  |   -0.33 2061 |   +0.07 1600 |   -2.63 1856 |  Lafayette
1839  Josh Ahayere              =  -0.26      277  |   +0.72  921 |   -0.98 2712 |   -4.57 2054 |  Colgate
1840  Chase Cormier             =  -0.26      221  |   -0.66 2406 |   +0.39 1183 |   -5.98 2180 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Tristan Gross             =  -0.26      264  |   -0.63 2380 |   +0.37 1210 |   -3.64 1958 |  Radford
1842  Patrick Tivnan Jr.        =  -0.27      136  |   +0.19 1498 |   -0.45 2189 |   +0.64 1524 |  Dartmouth
1843  Malek Gomma               =  -0.27      125  |   -0.53 2287 |   +0.26 1350 |   +0.64 1525 |  Utah
1844  Anthony Gause             =  -0.27       88  |   -0.15 1845 |   -0.12 1825 |  -23.29 3163 |  Prairie View
1845  Almar Atlason             =  -0.27      221  |   +0.60 1063 |   -0.86 2596 |   +1.77 1439 |  Miami (OH)
1846  Frederik Erichsen         =  -0.27      247  |   -0.91 2603 |   +0.64  911 |   -3.73 1970 |  Radford
1847  Aaron Gutman              =  -0.27      242  |   -0.50 2252 |   +0.23 1393 |   -1.30 1710 |  Evansville
1848  Colin Hardrick            =  -0.27      189  |   +0.59 1065 |   -0.86 2590 |   -0.39 1624 |  NIU
1849  Luka Skoric               =  -0.27      142  |   -0.96 2653 |   +0.69  866 |   +6.50  976 |  San Diego St.
1850  Aaron Womack III          =  -0.27      214  |   +0.24 1430 |   -0.52 2258 |  -12.08 2702 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Adante’ Holiman           =  -0.27      216  |   +0.72  923 |   -0.99 2717 |   +4.49 1173 |  Old Dominion
1852  Cole McCormick            =  -0.28      160  |   -0.20 1912 |   -0.08 1774 |   -9.66 2506 |  Central Ark.
1853  Daniel Rouzan             =  -0.28      137  |   +0.63 1021 |   -0.91 2644 |  -14.15 2837 |  Bethune-Cookman
1854  Tylon Chatman             =  -0.28      210  |   -1.03 2710 |   +0.75  806 |   -4.75 2068 |  UNC Asheville
1855  Collin O'Connor           =  -0.28      123  |   +0.08 1610 |   -0.36 2096 |   +1.70 1446 |  Stony Brook
1856  Quante Berry              =  -0.29      279  |   +0.58 1074 |   -0.87 2599 |   +4.77 1150 |  Lamar University
1857  Turk Brown                =  -0.29      210  |   +0.77  879 |   -1.06 2770 |   -5.68 2151 |  FGCU
1858  RJ Nance                  =  -0.29      199  |   -1.18 2830 |   +0.89  678 |   -4.02 1995 |  Portland
1859  Drew Fuquay               =  -0.29      150  |   -1.09 2767 |   +0.80  760 |   -7.61 2333 |  Coastal Carolina
1860  Jacoby Hill               =  -0.29      247  |   -0.70 2445 |   +0.41 1160 |   +3.72 1242 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Curtis Stinson Jr.        =  -0.29      235  |   -1.20 2843 |   +0.91  661 |   -7.83 2348 |  Cleveland St.
1862  Jaiden Martin             =  -0.29      195  |   +0.48 1181 |   -0.77 2517 |   +0.45 1550 |  Eastern Mich.
1863  Souleymane Sylla          =  -0.29       80  |   -0.60 2350 |   +0.31 1295 |  -21.44 3113 |  UMES
1864  EJ King                   =  -0.29       82  |   +0.66  983 |   -0.96 2690 |  -10.44 2577 |  North Ala.
1865  Tiernan Stynes            =  -0.29      244  |   +1.04  669 |   -1.33 2950 |   -0.92 1668 |  Cal St. Fullerton
1866  Momo Nkugwa               =  -0.29      247  |   +0.67  978 |   -0.96 2692 |   -5.75 2160 |  Vermont
1867  Marvin Christie III       =  -0.30       82  |   -0.89 2587 |   +0.59  958 |   -5.86 2169 |  Jacksonville St.
1868  Felipe Patino             =  -0.30      194  |   -0.88 2579 |   +0.58  966 |   -8.20 2379 |  Stonehill
1869  Terron Garrett            =  -0.30      226  |   +0.38 1279 |   -0.67 2423 |   +2.74 1345 |  Valparaiso
1870  Saxton Simley             =  -0.30      127  |   +0.19 1497 |   -0.49 2223 |   +1.99 1417 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Pape N'Diaye              =  -0.30      122  |   -1.03 2708 |   +0.73  825 |   -4.61 2057 |  Kansas St.
1872  Amir Lindsey              =  -0.30      283  |   -0.17 1876 |   -0.13 1836 |   +4.92 1137 |  Fordham
1873  Ryan Sabol                =  -0.30       89  |   -0.10 1804 |   -0.20 1921 |   +8.52  827 |  Providence
1874  Tey Barbour               =  -0.30      265  |   +0.16 1523 |   -0.46 2198 |   -7.76 2344 |  Harvard
1875  David Thomas              =  -0.30      339  |   +0.61 1044 |   -0.92 2654 |   +2.14 1405 |  Georgia St.
1876  Julius Halaifonua         =  -0.30      237  |   +0.26 1400 |   -0.57 2316 |   +8.28  843 |  Oklahoma St.
1877  Myles Blackley            =  -0.31      235  |   -0.65 2398 |   +0.34 1246 |   -4.62 2059 |  New Hampshire
1878  Dayan Nessah              =  -0.31      220  |   -0.32 2056 |   +0.02 1650 |   +2.81 1339 |  Loyola Chicago
1879  AJ Casey                  =  -0.31      106  |   -0.17 1879 |   -0.14 1840 |   +0.86 1503 |  Evansville
1880  Noah Otshudi              =  -0.31      339  |   -0.74 2471 |   +0.43 1136 |   +2.47 1366 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Dean Hogans               =  -0.31      122  |   +0.02 1670 |   -0.33 2050 |   -4.93 2087 |  American
1882  Josh Ward                 =  -0.31      308  |   +0.33 1329 |   -0.64 2387 |   -1.48 1733 |  Cal St. Fullerton
1883  Sammie Yeanay             =  -0.31      223  |   -0.53 2280 |   +0.21 1412 |   +6.21 1006 |  California
1884  Makhai Valentine          =  -0.31      215  |   -0.21 1932 |   -0.10 1808 |   +9.70  732 |  George Mason
1885  Filip Borovicanin         =  -0.31      280  |   -0.22 1946 |   -0.09 1789 |   +7.23  924 |  Xavier
1886  Alex Egbuonu              =  -0.31       98  |   +0.15 1537 |   -0.46 2196 |  +11.33  612 |  Marquette
1887  Emanuel Richards          =  -0.31      238  |   -0.43 2165 |   +0.12 1529 |   +1.18 1482 |  Eastern Mich.
1888  TJ Coulter                =  -0.31      145  |   +0.17 1511 |   -0.48 2219 |   +5.58 1069 |  Nevada
1889  Janis Jünemann            =  -0.31       82  |   +0.35 1302 |   -0.66 2411 |   +1.74 1442 |  Western Mich.
1890  Elijah Garner             =  -0.31      200  |   +0.44 1212 |   -0.76 2504 |   -9.37 2481 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Cameron Ward              =  -0.32      190  |   +0.14 1541 |   -0.46 2191 |   +7.32  917 |  Michigan St.
1892  Jack Karasinski           =  -0.32      196  |   +0.20 1487 |   -0.51 2251 |   -2.91 1883 |  Northwestern
1893  Trevor Polite             =  -0.32      146  |   +1.57  355 |   -1.89 3185 |   -2.21 1809 |  NIU
1894  Jovan Jester Jr.          =  -0.32      220  |   -0.17 1872 |   -0.15 1853 |   +0.50 1541 |  UC Irvine
1895  Gerlouis Tokody           =  -0.32       81  |   -0.46 2216 |   +0.14 1496 |  -19.86 3070 |  UMES
1896  Joe Hurlburt              =  -0.32      247  |   +0.55 1098 |   -0.88 2606 |   -5.76 2162 |  The Citadel
1897  Noah Treadwell            =  -0.32      218  |   -0.69 2431 |   +0.37 1214 |   -5.14 2110 |  South Carolina St.
1898  Jared Taylor              =  -0.33      161  |   -1.42 2982 |   +1.09  539 |  -10.27 2565 |  Nicholls
1899  Alexander Leeth           =  -0.33      140  |   -0.88 2576 |   +0.55 1006 |   -1.38 1721 |  Rice
1900  JaVar Daniel              =  -0.33       89  |   -0.49 2241 |   +0.15 1482 |   -3.59 1952 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Aiden Derkack             =  -0.33      326  |   -0.42 2156 |   +0.08 1579 |   +3.13 1309 |  Dayton
1902  Lucius Gibson-Savadel     =  -0.34      233  |   -0.66 2405 |   +0.32 1268 |  -20.23 3084 |  UMES
1903  Zach Howell               =  -0.34      254  |   +0.71  940 |   -1.05 2762 |   +1.49 1456 |  Bowling Green
1904  Matai Baptiste            =  -0.34      182  |   +0.35 1300 |   -0.69 2432 |   -1.02 1677 |  Boston U.
1905  Kota Suttle Jr.           =  -0.34      115  |   -0.49 2240 |   +0.15 1488 |   -3.06 1900 |  UNLV
1906  Jeremiah Johnson          =  -0.34       99  |   -0.28 2000 |   -0.06 1744 |   +1.23 1477 |  Tulsa
1907  Darius Washington III     =  -0.34      246  |   -0.74 2475 |   +0.40 1178 |   -6.00 2182 |  Coastal Carolina
1908  Trent Sisley              =  -0.35      100  |   +0.30 1358 |   -0.65 2400 |  +11.22  621 |  Indiana
1909  Angelo Brizzi             =  -0.35       95  |   +0.04 1647 |   -0.39 2121 |   +2.95 1328 |  North Carolina
1910  Amire Robinson            =  -0.35       93  |   -0.00 1684 |   -0.35 2078 |   -7.21 2287 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Simeon Wilcher            =  -0.35      176  |   -0.46 2214 |   +0.11 1534 |   +6.36  988 |  Seton Hall
1912  Krystian Lewis            =  -0.35      385  |   +0.27 1396 |   -0.62 2377 |   +0.45 1549 |  Tulane
1913  Deshaun Jackson Jr.       =  -0.36      260  |   -0.91 2601 |   +0.55 1000 |   -4.31 2031 |  South Carolina St.
1914  Isak Homelius             =  -0.36      168  |   +0.83  838 |   -1.19 2859 |  -12.38 2723 |  Eastern Wash.
1915  Malik Abdullahi           =  -0.36      196  |   -0.53 2288 |   +0.17 1460 |   -1.51 1736 |  Princeton
1916  Edwin Daniel              =  -0.36       96  |   -1.27 2889 |   +0.91  658 |   +0.81 1507 |  SFA
1917  Juan Cranford, Jr.        =  -0.36      152  |   +0.30 1359 |   -0.66 2412 |   -1.24 1698 |  Bowling Green
1918  Andrew Urosevic           =  -0.37       91  |   -0.34 2079 |   -0.03 1696 |   -4.92 2086 |  Lehigh
1919  Mikhail Dulkay            =  -0.37      158  |   -0.97 2669 |   +0.61  945 |   -8.01 2365 |  Louisiana
1920  Luca Ace-Nasteski         =  -0.37      142  |   -1.11 2784 |   +0.75  807 |   -8.81 2433 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Jackson Crawford          =  -0.37      277  |   -0.00 1682 |   -0.36 2100 |   -1.95 1783 |  Charleston So.
1922  Cameron Grant             =  -0.37      274  |   +0.74  908 |   -1.11 2811 |   -7.43 2310 |  UNC Greensboro
1923  Leif Moeller              =  -0.37      225  |   -0.33 2062 |   -0.04 1716 |   +3.21 1297 |  UTEP
1924  Tate McCubbin             =  -0.37      178  |   +1.35  468 |   -1.73 3139 |   -6.08 2187 |  UNI
1925  Jules Isebaert            =  -0.37       75  |   -0.91 2599 |   +0.54 1021 |  -10.63 2588 |  UNI
1926  Quincy Wadley             =  -0.37      107  |   +0.83  837 |   -1.21 2869 |   +3.52 1269 |  Oklahoma
1927  Aidan Able                =  -0.38      314  |   -1.03 2712 |   +0.65  896 |   -8.17 2377 |  UMBC
1928  Axton Perry               =  -0.38      148  |   +0.77  881 |   -1.15 2831 |  -11.06 2636 |  Southeast Mo. St.
1929  Troy Henderson            =  -0.38      111  |   +0.08 1608 |   -0.46 2190 |   +2.49 1363 |  Tennessee
1930  Aaron Clark               =  -0.38      234  |   -0.01 1686 |   -0.37 2111 |   -5.54 2138 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Keshawn Fisher            =  -0.38      304  |   +1.65  324 |   -2.03 3214 |   -6.92 2259 |  Winthrop
1932  AJ Rodriguez              =  -0.38      151  |   -0.79 2513 |   +0.41 1156 |  -20.85 3103 |  Wagner
1933  Landon Williams           =  -0.38      196  |   +0.48 1177 |   -0.86 2591 |   -4.34 2033 |  Dartmouth
1934  Kosy Akametu              =  -0.38      111  |   -0.60 2353 |   +0.22 1399 |   -6.13 2196 |  Iona
1935  Shareef Jackson           =  -0.38      254  |   -0.59 2336 |   +0.21 1417 |   -3.08 1904 |  Lafayette
1936  Cam'Ron Fletcher          =  -0.38      198  |   -0.95 2639 |   +0.57  988 |  +11.14  624 |  High Point
1937  Cameron Williams          =  -0.38      141  |   +0.52 1140 |   -0.90 2640 |   -2.99 1890 |  Kent St.
1938  Lionel Larvadain          =  -0.38      119  |   -1.02 2696 |   +0.63  919 |  -20.08 3082 |  Southern U.
1939  Lenni Kunzewitsch         =  -0.38      182  |   +1.44  412 |   -1.82 3167 |   +0.82 1506 |  South Alabama
1940  JaVaughn Hannah           =  -0.38      274  |   +0.63 1024 |   -1.01 2730 |   +2.42 1372 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Musa Sagnia               =  -0.38      113  |   -0.35 2085 |   -0.04 1711 |   +4.60 1162 |  Virginia Tech
1942  Jaden Jackson             =  -0.39      388  |   +0.59 1064 |   -0.98 2705 |   +1.66 1450 |  Georgia St.
1943  Trey Lewis                =  -0.39      236  |   +0.44 1215 |   -0.83 2567 |   -7.76 2345 |  Ball St.
1944  James Brown               =  -0.39      288  |   -0.44 2178 |   +0.04 1621 |   -1.38 1720 |  Howard
1945  Kordrick Turner           =  -0.39      177  |   -0.62 2369 |   +0.23 1396 |   -8.57 2412 |  Northwestern St.
1946  Truman Claytor IV         =  -0.39      415  |   -1.30 2904 |   +0.90  667 |   -2.07 1797 |  Ga. Southern
1947  Rodrigo Farias            =  -0.39      127  |   -0.32 2052 |   -0.08 1760 |   -6.94 2262 |  West Florida
1948  Grant Best                =  -0.40      314  |   -0.52 2271 |   +0.12 1523 |   -2.59 1853 |  Air Force
1949  Jaden Alexander           =  -0.40      294  |   +0.20 1483 |   -0.60 2353 |   +1.06 1492 |  CSU Bakersfield
1950  Elliot Tulip              =  -0.40      108  |   +0.01 1675 |   -0.41 2135 |   -3.07 1902 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Rashund Washington Jr     =  -0.40      250  |   -0.20 1921 |   -0.20 1919 |   +3.03 1318 |  UIC
1952  Samson Reilly             =  -0.40      232  |   +1.79  275 |   -2.20 3235 |   -4.02 1994 |  Sacred Heart
1953  Jacob Zhu                 =  -0.41      143  |   +0.62 1034 |   -1.03 2746 |   -5.35 2127 |  Western Caro.
1954  Bryson Bahl               =  -0.41       78  |   +0.39 1267 |   -0.79 2535 |   -2.47 1839 |  Drake
1955  Vernon Collins Jr.        =  -0.41      117  |   -1.04 2713 |   +0.63  928 |   -9.91 2539 |  UNC Greensboro
1956  Cheick Sylla              =  -0.41      107  |   -0.32 2048 |   -0.09 1801 |   -3.35 1926 |  Massachusetts
1957  Tsvet Sotirov             =  -0.41       81  |   +0.08 1605 |   -0.49 2229 |   -3.47 1941 |  Ga. Southern
1958  Dezdrick Lindsay          =  -0.41      156  |   +0.19 1494 |   -0.60 2361 |   -5.55 2139 |  Kansas St.
1959  Lucas Lueth               =  -0.41      306  |   +0.25 1429 |   -0.66 2404 |   -0.45 1630 |  Penn
1960  Kelvin Amoako             =  -0.41      221  |   -0.52 2269 |   +0.10 1551 |   -4.26 2025 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Oliver Spence             =  -0.41      110  |   +0.18 1507 |   -0.59 2336 |   -8.93 2444 |  Morgan St.
1962  Miikka Muurinen           =  -0.42      187  |   +0.05 1636 |   -0.47 2203 |   +8.30  839 |  Arkansas
1963  Parker Seithel            =  -0.42      117  |   -0.43 2173 |   +0.02 1651 |   -7.55 2325 |  Lindenwood
1964  Christian Green           =  -0.42      184  |   -0.46 2217 |   +0.04 1623 |   -0.53 1640 |  SFA
1965  Samuel Mbingazo           =  -0.43      124  |   +0.02 1671 |   -0.44 2176 |  -12.91 2762 |  Jacksonville
1966  Gasper Skorjanc           =  -0.43      246  |   -1.52 3024 |   +1.09  540 |   -8.90 2438 |  East Texas A&M
1967  Romari Robinson           =  -0.43      102  |   +0.05 1641 |   -0.48 2211 |   -9.77 2518 |  Sacramento St.
1968  Jacob Beccles             =  -0.44      210  |   -0.54 2292 |   +0.10 1555 |   +2.11 1407 |  Cornell
1969  Ross Candelino            =  -0.44      331  |   +0.78  872 |   -1.22 2880 |   +0.41 1558 |  Fresno St.
1970  Ethan Kizer               =  -0.44      105  |   -0.09 1785 |   -0.35 2083 |   -2.42 1835 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Alec Anigbata             =  -0.44      251  |   -1.29 2902 |   +0.86  706 |   +0.16 1580 |  Utah
1972  Max Alexander             =  -0.44      242  |   +1.02  680 |   -1.46 3029 |   +0.79 1508 |  Houston Christian
1973  Jerry Ashley Jr.          =  -0.44      238  |   -0.36 2097 |   -0.08 1777 |   -7.34 2303 |  Navy
1974  Andrew Ball               =  -0.44      151  |   +0.29 1374 |   -0.73 2479 |   -0.69 1650 |  Richmond
1975  Colin Smith               =  -0.44      138  |   -0.82 2532 |   +0.38 1196 |   -4.06 1999 |  Northwestern
1976  Jake West                 =  -0.44      329  |   +0.72  932 |   -1.16 2837 |   -2.44 1838 |  Northwestern
1977  Isaiah Walter             =  -0.44      312  |   +0.23 1444 |   -0.67 2422 |   -2.10 1798 |  UMass Lowell
1978  Tim Hall Jr.              =  -0.44      114  |   -0.92 2615 |   +0.48 1073 |   -9.43 2486 |  West Florida
1979  Jacob Furphy              =  -0.44      112  |   -0.30 2033 |   -0.14 1844 |   +4.55 1166 |  Boston College
1980  Julius Clark              =  -0.45      113  |   -0.97 2664 |   +0.52 1031 |  -10.69 2596 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Logan Woods               =  -0.45      344  |   +0.67  980 |   -1.11 2813 |   -4.17 2009 |  Niagara
1982  Ethan Potter              =  -0.45      250  |   -0.19 1900 |   -0.26 1976 |   -9.97 2543 |  Utah Tech
1983  Quinn Gibson              =  -0.45      207  |   +0.82  843 |   -1.27 2913 |   +0.35 1565 |  Cornell
1984  Chancellor Perkins        =  -0.45      101  |   -0.28 2002 |   -0.18 1888 |   -7.90 2354 |  Grambling
1985  Amari McCottry            =  -0.46      270  |   -1.26 2875 |   +0.80  757 |   +3.69 1245 |  Saint Louis
1986  Desmond Bellot Jr         =  -0.46       88  |   -1.26 2880 |   +0.80  758 |   -0.77 1660 |  Fordham
1987  Abijah Franklin           =  -0.46      220  |   +0.01 1674 |   -0.47 2210 |   +2.96 1326 |  Furman
1988  Christian Doerr           =  -0.46      193  |   -0.36 2104 |   -0.10 1809 |   +3.55 1263 |  Towson
1989  Derek Goodman             =  -0.46      270  |   +0.58 1077 |   -1.04 2754 |   -9.37 2479 |  Mercer
1990  Tan Yildizoglu            =  -0.46      245  |   -0.48 2231 |   +0.02 1653 |   +1.99 1418 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Alex Charlotin            =  -0.46       87  |   -0.66 2413 |   +0.20 1429 |   -5.04 2096 |  Marshall
1992  Daemon Ely                =  -0.47      121  |   -0.56 2314 |   +0.10 1562 |   -4.93 2088 |  North Dakota
1993  Drew Harris               =  -0.47      236  |   -0.74 2478 |   +0.28 1331 |   -2.39 1831 |  Howard
1994  MJ Thomas                 =  -0.47      140  |   +0.13 1551 |   -0.60 2356 |   -3.30 1921 |  UNLV
1995  Cade Kelderman            =  -0.47      390  |   +0.34 1316 |   -0.81 2552 |   -3.05 1899 |  South Dakota
1996  Felipe Minzer             =  -0.47      260  |   -1.04 2717 |   +0.57  987 |   -6.47 2221 |  Austin Peay
1997  Kyrone Alexander          =  -0.47      350  |   -0.59 2334 |   +0.12 1527 |   -0.76 1657 |  Boston U.
1998  Deng Deng                 =  -0.47      104  |   -0.76 2484 |   +0.28 1323 |   -4.21 2019 |  Utah Valley
1999  Najimi George             =  -0.47      100  |   -0.43 2161 |   -0.05 1724 |   -4.56 2052 |  Samford
2000  Alex Harper               =  -0.47      158  |   +0.11 1576 |   -0.58 2332 |   -2.85 1875 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  DJ Hubbard                =  -0.48      280  |   -1.04 2725 |   +0.57  984 |   -2.17 1806 |  Charleston So.
2002  Shey Eberwein             =  -0.48      193  |   -0.15 1848 |   -0.33 2056 |   -7.52 2320 |  UTSA
2003  Robbie Long III           =  -0.48      141  |   -0.80 2521 |   +0.32 1263 |  -10.19 2558 |  Loyola Maryland
2004  Liutauras Lelevicius      =  -0.48      281  |   -0.17 1880 |   -0.31 2028 |   +0.76 1513 |  Clemson
2005  Randall Pettus II         =  -0.48      245  |   -0.28 2003 |   -0.20 1926 |   -6.08 2188 |  Elon
2006  Anthony Smith lll         =  -0.48      283  |   +1.95  221 |   -2.43 3268 |   -7.48 2317 |  Winthrop
2007  Jahvin Carter             =  -0.48      284  |   -0.04 1726 |   -0.44 2171 |   -2.51 1843 |  Middle Tenn.
2008  Hassan Washington         =  -0.48      131  |   -0.89 2588 |   +0.41 1161 |   -6.41 2213 |  Grambling
2009  Jordan Clark              =  -0.49      222  |   -1.07 2750 |   +0.58  971 |  -11.01 2629 |  Montana
2010  MJ Williams               =  -0.49      303  |   +0.95  737 |   -1.43 3011 |   -2.90 1882 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  TJ Crumble                =  -0.49      105  |   -1.32 2921 |   +0.84  723 |   +1.19 1480 |  North Texas
2012  Josh Lowe                 =  -0.49      188  |   -0.10 1800 |   -0.39 2125 |   -9.45 2490 |  Eastern Ky.
2013  Clen David Jacob Moore    =  -0.49      158  |   +0.74  910 |   -1.23 2885 |   -4.04 1997 |  Merrimack
2014  Samuel Hincapie           =  -0.49      288  |   -0.40 2138 |   -0.09 1797 |   -3.00 1893 |  North Dakota
2015  Bo Aldridge               =  -0.49      232  |   +0.14 1538 |   -0.64 2385 |   -9.70 2510 |  East Texas A&M
2016  Taye Moore                =  -0.49      187  |   -1.32 2918 |   +0.83  731 |   -7.93 2357 |  Western Ill.
2017  Cbo Newton                =  -0.49      103  |   -0.37 2114 |   -0.12 1822 |   -7.26 2290 |  Tennessee Tech
2018  Justin Redmond            =  -0.49      200  |   -0.07 1770 |   -0.42 2145 |   -8.65 2421 |  West Ga.
2019  Cutter Sisk               =  -0.49      158  |   +0.60 1058 |   -1.10 2797 |   -7.59 2330 |  Wofford
2020  Ante Beljan               =  -0.50      142  |   +0.43 1232 |   -0.92 2665 |   -6.36 2209 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Heri Bukinga              =  -0.50       86  |   -0.98 2678 |   +0.49 1064 |  -13.90 2821 |  Omaha
2022  Adrame Diongue            =  -0.50      128  |   -0.92 2614 |   +0.43 1143 |   -8.74 2426 |  New Mexico St.
2023  Jamari Phillips           =  -0.50      226  |   -0.55 2304 |   +0.05 1615 |   -3.31 1922 |  Washington St.
2024  Alexander Daushvili       =  -0.50      215  |   -0.82 2530 |   +0.32 1273 |   -1.56 1740 |  VMI
2025  Bishop Boswell            =  -0.50      218  |   -0.64 2382 |   +0.14 1502 |   -0.71 1652 |  Maryland
2026  Will Feagles              =  -0.50      132  |   +0.53 1128 |   -1.03 2748 |   -3.43 1931 |  William & Mary
2027  Darius Carr               =  -0.50      102  |   -0.63 2374 |   +0.13 1517 |   -7.40 2307 |  UTRGV
2028  Preston Vandermyde        =  -0.50      134  |   +0.05 1634 |   -0.56 2301 |  -13.29 2788 |  Utah Tech
2029  TJ Johnson                =  -0.51      295  |   -0.19 1905 |   -0.32 2038 |   -0.97 1673 |  VMI
2030  Sir Mohammed              =  -0.51       90  |   -0.64 2393 |   +0.14 1503 |   -6.68 2232 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Michael Eley              =  -0.51      221  |   -1.07 2752 |   +0.56  993 |  -18.16 3019 |  Prairie View
2032  Ethan Simmon              =  -0.51      158  |   -1.87 3172 |   +1.36  367 |   +4.07 1211 |  Stony Brook
2033  Lucas Hobin               =  -0.51      307  |   +0.54 1121 |   -1.05 2761 |   -2.43 1837 |  Air Force
2034  Cameron Hiatt             =  -0.51      202  |   +0.47 1198 |   -0.97 2701 |   -4.70 2063 |  Dartmouth
2035  Rickey Ballard            =  -0.52      279  |   +0.03 1656 |   -0.55 2296 |   -7.54 2323 |  Queens (NC)
2036  Deke Thompson             =  -0.52      239  |   -0.35 2090 |   -0.17 1878 |  -10.36 2574 |  Omaha
2037  DJ Sandi                  =  -0.52      114  |   -1.08 2759 |   +0.56  996 |   -7.70 2341 |  American
2038  McCaden Adams             =  -0.52      335  |   +0.31 1347 |   -0.84 2570 |   -6.94 2261 |  Long Beach St.
2039  Darnez Slater             =  -0.52      130  |   -0.95 2646 |   +0.43 1145 |   -8.33 2388 |  Montana St.
2040  Christian Nitu            =  -0.52      120  |   -0.25 1972 |   -0.27 1993 |   +1.36 1469 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Karon Boyd                =  -0.53      305  |   -0.37 2108 |   -0.16 1859 |   -7.15 2282 |  Mercer
2042  Luke Susko                =  -0.53      173  |   +0.33 1322 |   -0.86 2592 |   +2.22 1399 |  Southern Ill.
2043  Binael Basil              =  -0.53      131  |   -1.03 2706 |   +0.50 1054 |   -7.96 2362 |  A&M-Corpus Christi
2044  Eze Wali                  =  -0.53      183  |   -0.22 1936 |   -0.31 2037 |   -7.52 2321 |  West Florida
2045  Stefan Marjanovic         =  -0.53      115  |   -1.00 2690 |   +0.47 1085 |  -11.04 2634 |  Monmouth
2046  Brian Amuneke             =  -0.53      295  |   +1.14  598 |   -1.67 3123 |   +0.57 1532 |  Fresno St.
2047  Ty Davis                  =  -0.53      218  |   +1.23  546 |   -1.76 3150 |   -3.01 1896 |  Samford
2048  Seth Joba                 =  -0.54      221  |   +0.86  813 |   -1.40 2989 |   -3.92 1984 |  Idaho
2049  Carter Hopoi              =  -0.54      264  |   -0.63 2379 |   +0.09 1570 |   +2.73 1347 |  Valparaiso
2050  Seth Amunrud              =  -0.54       75  |   -0.91 2604 |   +0.37 1208 |   -5.29 2122 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Mike Evbagharu            =  -0.54      198  |   +1.07  639 |   -1.61 3103 |  -13.00 2770 |  North Ala.
2052  Segun Ezekiel Obe         =  -0.54       97  |   +0.70  951 |   -1.24 2896 |  -20.03 3077 |  Rider
2053  Kwame Evans Jr.           =  -0.54      203  |   -0.85 2553 |   +0.31 1294 |   +2.18 1402 |  Villanova
2054  Kaden Cooper              =  -0.55      170  |   -0.11 1812 |   -0.43 2164 |   +1.40 1464 |  East Carolina
2055  Isaiah Wilks              =  -0.55      126  |   -1.33 2927 |   +0.78  776 |   -9.44 2488 |  Louisiana
2056  Kareem Watson             =  -0.55      179  |   -0.66 2407 |   +0.11 1547 |  -21.22 3110 |  Wagner
2057  Eric Chatfield Jr         =  -0.55      178  |   +0.15 1533 |   -0.70 2440 |   -9.18 2462 |  Bryant
2058  Kole Hanson               =  -0.55      216  |   -0.92 2616 |   +0.37 1209 |   -9.44 2489 |  Holy Cross
2059  Emondrek Erkins-Ford      =  -0.56      169  |   -0.36 2098 |   -0.20 1920 |   -3.13 1907 |  Western Ky.
2060  Dennis Johnson III        =  -0.56      262  |   +0.81  850 |   -1.37 2977 |   -3.87 1981 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Hunter Carter             =  -0.56      116  |   -0.40 2146 |   -0.16 1857 |  -10.66 2594 |  Nicholls
2062  Tate Laczkowski           =  -0.56      256  |   -0.87 2570 |   +0.31 1283 |   -4.53 2044 |  Army West Point
2063  Isaac Dye                 =  -0.56      189  |   +0.38 1273 |   -0.94 2680 |   -5.38 2129 |  Abilene Christian
2064  Davide Poser              =  -0.56       79  |   -1.22 2849 |   +0.66  891 |  -11.03 2632 |  New Hampshire
2065  Isaiah Langham            =  -0.56      200  |   +0.04 1648 |   -0.60 2354 |   -3.59 1951 |  Brown
2066  Gabe Hornberger           =  -0.56       80  |   +0.60 1056 |   -1.17 2843 |   +0.77 1512 |  Columbia
2067  Ilja Kurucs               =  -0.56       94  |   +0.01 1678 |   -0.57 2317 |   -3.08 1903 |  Georgia Tech
2068  Michael Montano           =  -0.56      112  |   -0.19 1898 |   -0.38 2115 |  -11.93 2689 |  Southern Miss.
2069  Mason Blazer              =  -0.57      167  |   +0.21 1470 |   -0.77 2516 |   -0.75 1654 |  FIU
2070  Justin Burns              =  -0.57      140  |   -0.23 1955 |   -0.34 2057 |   +1.29 1473 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Aleksander Pachucki       =  -0.57      397  |   -0.03 1708 |   -0.54 2283 |  -10.79 2603 |  Bucknell
2072  Isaiah Sullivan           =  -0.57      258  |   -0.01 1688 |   -0.56 2306 |   -0.60 1645 |  Delaware St.
2073  Chase Konieczny           =  -0.57      292  |   +0.85  819 |   -1.42 3002 |   -5.06 2099 |  FGCU
2074  Jyi Dawkins               =  -0.57      121  |   -0.20 1914 |   -0.37 2110 |   -7.94 2358 |  Wofford
2075  David Simon               =  -0.57      119  |   -0.23 1952 |   -0.34 2068 |  -13.48 2801 |  West Ga.
2076  Bryce Ford                =  -0.57      115  |   +0.65  999 |   -1.22 2882 |   +6.48  978 |  Arizona St.
2077  Jadin Collins-Roberts     =  -0.57      274  |   -1.36 2950 |   +0.79  766 |   -2.60 1854 |  Marist
2078  Filip Brankovic           =  -0.57      111  |   -1.02 2701 |   +0.45 1119 |   +5.77 1050 |  High Point
2079  Will Occomy               =  -0.58       81  |   -1.79 3137 |   +1.21  454 |  -12.05 2699 |  Robert Morris
2080  Bryce Cofield             =  -0.58      247  |   -1.02 2702 |   +0.44 1124 |   +0.37 1562 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Regimantas Ciunys         =  -0.58      112  |   -1.52 3022 |   +0.93  645 |  -10.35 2573 |  UMBC
2082  Travis Perry              =  -0.58      120  |   -0.04 1729 |   -0.54 2284 |   +2.09 1409 |  Dayton
2083  Tim Franks                =  -0.58      253  |   -0.32 2053 |   -0.26 1980 |   -0.38 1622 |  St. Thomas (MN)
2084  Keegan Harvey             =  -0.58      301  |   -1.41 2975 |   +0.83  726 |   -7.56 2326 |  Bryant
2085  Spence Wewe               =  -0.58      138  |   -0.24 1963 |   -0.34 2069 |  -10.27 2566 |  Hofstra
2086  Amari Owens               =  -0.59       77  |   -0.60 2343 |   +0.01 1662 |  -13.61 2808 |  Eastern Ky.
2087  Ryder Bradley             =  -0.59      297  |   +0.33 1331 |   -0.92 2660 |  -16.04 2922 |  Oakland
2088  Mambourou Mara            =  -0.59      183  |   -0.04 1728 |   -0.55 2293 |   +0.68 1520 |  Houston Christian
2089  Jinup Dobuol              =  -0.60      110  |   -1.85 3168 |   +1.26  426 |  -13.12 2782 |  Monmouth
2090  Amir Danforth             =  -0.60       79  |   +0.93  752 |   -1.53 3067 |   -9.52 2494 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Ben Brown                 =  -0.61      144  |   -0.96 2655 |   +0.35 1235 |   +0.55 1535 |  Dartmouth
2092  Holden Pierre-Louis       =  -0.61       83  |   -0.97 2670 |   +0.37 1213 |  -12.06 2700 |  Quinnipiac
2093  Jaden Winston             =  -0.61      200  |   -0.40 2144 |   -0.21 1930 |   +3.56 1261 |  Pacific
2094  Edouard Benoit            =  -0.61      216  |   +0.39 1261 |   -1.01 2727 |   -1.36 1715 |  Lehigh
2095  Zion Stanford             =  -0.61      267  |   -0.53 2282 |   -0.09 1785 |   +2.40 1374 |  Towson
2096  Jayson Peterson           =  -0.62      201  |   -1.07 2753 |   +0.45 1110 |   -7.14 2280 |  UTSA
2097  Novak Manojlovic          =  -0.62      119  |   -0.55 2309 |   -0.06 1743 |   -9.77 2517 |  Manhattan
2098  Jordyn Kee                =  -0.62      101  |   -1.14 2808 |   +0.52 1029 |   -6.78 2240 |  Radford
2099  EJ Ryans                  =  -0.62      286  |   +0.61 1043 |   -1.23 2889 |   +2.34 1385 |  South Dakota St.
2100  Owen Mackay               =  -0.62      258  |   -0.28 2012 |   -0.34 2059 |   -9.53 2495 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Ivan Juric                =  -0.62      312  |   +0.10 1591 |   -0.72 2459 |   -0.21 1609 |  Penn St.
2102  Carl Daughtery Jr.        =  -0.62      208  |   -0.21 1925 |   -0.42 2141 |   -1.28 1704 |  Kansas City
2103  Neil Summers              =  -0.63       85  |   +0.61 1052 |   -1.23 2891 |   +3.48 1275 |  Wyoming
2104  Connor Dow                =  -0.63      152  |   +0.00 1679 |   -0.63 2384 |   -4.54 2049 |  Oral Roberts
2105  Maurice Vassel            =  -0.63      120  |   -1.04 2721 |   +0.41 1158 |  -13.07 2778 |  N.C. Central
2106  Anderson Diaz             =  -0.63      155  |   -0.45 2191 |   -0.18 1896 |   -1.73 1758 |  Alabama
2107  Darryl Simmons II         =  -0.63       93  |   -0.37 2109 |   -0.26 1977 |   +1.74 1444 |  Villanova
2108  Jaylen Robinson           =  -0.63      195  |   +0.11 1577 |   -0.74 2489 |   -1.77 1764 |  Sacred Heart
2109  Paul Jones III            =  -0.63      210  |   -0.50 2258 |   -0.13 1833 |   +0.64 1526 |  James Madison
2110  Elijah Perkins            =  -0.63      142  |   -0.99 2683 |   +0.36 1227 |   -6.73 2235 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Miguel Allen              =  -0.64       77  |   -0.30 2030 |   -0.34 2064 |   -2.77 1869 |  Charlotte
2112  Gabe Cupps                =  -0.64      213  |   -0.11 1809 |   -0.53 2275 |   +2.20 1401 |  UIC
2113  Melakih Cunningham        =  -0.64      199  |   +0.32 1344 |   -0.96 2691 |   -7.16 2283 |  Missouri St.
2114  Amar Amkou                =  -0.64      147  |   -1.18 2829 |   +0.54 1016 |   -1.58 1742 |  North Texas
2115  Akbar Waheed III          =  -0.64       85  |   -0.98 2676 |   +0.34 1247 |   -0.48 1633 |  St. Bonaventure
2116  Evan Mahaffey             =  -0.64      202  |   -1.17 2817 |   +0.53 1028 |   +3.14 1306 |  Akron
2117  Ryan Curry                =  -0.64      361  |   +0.22 1460 |   -0.86 2588 |   -4.17 2011 |  Army West Point
2118  Pedro Santos              =  -0.64      200  |   -0.48 2233 |   -0.16 1863 |   -7.65 2337 |  UAlbany
2119  Justin Johnson            =  -0.64      247  |   -1.42 2978 |   +0.78  779 |  -12.00 2695 |  LIU
2120  Isaiah Brown              =  -0.64      104  |   +0.26 1405 |   -0.90 2641 |  -12.23 2713 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Caleb Shaw                =  -0.64       77  |   +0.61 1053 |   -1.25 2902 |   -0.48 1634 |  Grand Canyon
2122  Dan Mukuna                =  -0.65      202  |   -0.53 2284 |   -0.12 1820 |   -6.99 2268 |  A&M-Corpus Christi
2123  Christian Jones           =  -0.65      170  |   -1.10 2772 |   +0.45 1113 |   -7.54 2322 |  Long Beach St.
2124  Jacob Taylor              =  -0.65      307  |   -1.25 2866 |   +0.60  955 |   -2.21 1810 |  Charleston So.
2125  Vukasin Todorovic         =  -0.65       99  |   -1.13 2800 |   +0.48 1074 |   -6.45 2219 |  Niagara
2126  Josiah Dotzler            =  -0.65      311  |   -0.04 1721 |   -0.62 2374 |   -3.54 1946 |  South Dakota
2127  Semetri (TT) Carr         =  -0.66      216  |   +0.16 1529 |   -0.81 2557 |   +3.58 1257 |  California
2128  Jamar Livingston          =  -0.66      122  |   -1.53 3030 |   +0.87  690 |   -7.23 2288 |  Youngstown St.
2129  Iliam Fevry               =  -0.66      194  |   +0.11 1585 |   -0.76 2505 |   -3.25 1918 |  South Dakota
2130  Eli Greenberg             =  -0.66      196  |   -1.05 2730 |   +0.38 1192 |  -10.64 2589 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Matheo Coffi              =  -0.66      323  |   -0.74 2474 |   +0.08 1587 |  -10.03 2546 |  NJIT
2132  Damarion Bonds            =  -0.67      166  |   -0.51 2263 |   -0.16 1861 |  -16.71 2961 |  Alabama St.
2133  Trey Miller               =  -0.67      151  |   -0.87 2565 |   +0.20 1433 |  -16.36 2942 |  Alabama St.
2134  Xavier Booker             =  -0.67      148  |   -0.08 1772 |   -0.60 2348 |   +4.34 1189 |  UCLA
2135  Isaiah Carroll            =  -0.67      100  |   -0.78 2505 |   +0.11 1541 |   -5.98 2179 |  Penn
2136  Yvens Paul                =  -0.67      149  |   -0.69 2436 |   +0.02 1648 |  -11.75 2678 |  Eastern Ky.
2137  KiJan Robinson            =  -0.68      119  |   -1.08 2757 |   +0.40 1172 |   -4.69 2062 |  Binghamton
2138  Peter Kramer              =  -0.68      116  |   +0.42 1243 |   -1.09 2796 |   -3.20 1914 |  Lehigh
2139  Jaden Newell              =  -0.68      101  |   +0.55 1105 |   -1.22 2884 |  -17.24 2983 |  Jacksonville
2140  Evan Ramsey               =  -0.68      195  |   -0.25 1973 |   -0.42 2151 |   -7.57 2327 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Parrish Edmond, Jr.       =  -0.68      169  |   +0.32 1346 |   -1.00 2722 |   -1.47 1731 |  Siena
2142  Chad Moodie               =  -0.68      215  |   -0.20 1907 |   -0.48 2220 |   -4.26 2026 |  App State
2143  Louis Bond                =  -0.68      367  |   +0.86  817 |   -1.54 3068 |   -3.76 1973 |  Northeastern
2144  Clayton Jewell            =  -0.68       93  |   -0.44 2184 |   -0.24 1959 |  -13.89 2819 |  Southeast Mo. St.
2145  Trey Boyd III             =  -0.68       81  |   -0.61 2357 |   -0.08 1763 |  -12.40 2725 |  Hofstra
2146  Connor Lyons              =  -0.68       88  |   -1.30 2909 |   +0.62  936 |  -13.10 2780 |  Bryant
2147  Jaiden Haynes             =  -0.69      329  |   -0.51 2267 |   -0.17 1883 |   -4.82 2072 |  Youngstown St.
2148  KJ Torbert                =  -0.69       94  |   +1.02  682 |   -1.71 3132 |   -5.00 2094 |  Bowling Green
2149  Armonii Benjamin          =  -0.69       87  |   -0.60 2345 |   -0.09 1788 |  -25.61 3197 |  Southern U.
2150  Willan Marie-Anais        =  -0.69      169  |   +0.06 1632 |   -0.75 2497 |   -5.69 2154 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Josiah LeGree             =  -0.69      160  |   +0.33 1333 |   -1.02 2735 |   -8.50 2402 |  UTSA
2152  Niko Bundalo              =  -0.70      147  |   -0.52 2274 |   -0.17 1882 |   -6.09 2191 |  UT Arlington
2153  Brannon Martinsen         =  -0.70      116  |   -1.46 3003 |   +0.77  784 |   +0.65 1523 |  San Diego
2154  Fredy-Salam Sylla         =  -0.70      181  |   -0.66 2410 |   -0.04 1708 |   -8.62 2418 |  Southern Ind.
2155  Tyler Wagner              =  -0.70      168  |   -0.83 2537 |   +0.13 1509 |   -6.42 2216 |  North Dakota
2156  Markus Pastorcic-Straun   =  -0.70      166  |   +0.02 1672 |   -0.71 2457 |   -3.67 1963 |  IU Indy
2157  Caleb Smith               =  -0.70      109  |   -0.53 2283 |   -0.17 1879 |   -5.13 2106 |  CSUN
2158  Kenyata Carbon            =  -0.70      136  |   +0.31 1350 |   -1.01 2731 |   -6.43 2217 |  Morehead St.
2159  Malachi Johnson           =  -0.70      259  |   -0.45 2190 |   -0.25 1966 |   -9.57 2500 |  Idaho St.
2160  Steven Reynolds III       =  -0.70      179  |   -0.89 2589 |   +0.19 1438 |   -5.36 2128 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Bryson Wheatfall          =  -0.70       81  |   -0.99 2685 |   +0.29 1313 |  -12.44 2728 |  A&M-Corpus Christi
2162  Deuce Jones               =  -0.70      292  |   +0.22 1461 |   -0.92 2658 |   -1.29 1707 |  UAB
2163  Ethan Griffin             =  -0.70      111  |   -0.79 2515 |   +0.09 1572 |  -24.02 3171 |  Alcorn
2164  Raúl Villar               =  -0.70      213  |   -0.09 1786 |   -0.62 2370 |   -7.00 2270 |  Elon
2165  Jacobe Whitted            =  -0.71      139  |   -0.21 1926 |   -0.50 2238 |  -11.10 2641 |  North Ala.
2166  Chris Morgan              =  -0.71      178  |   -0.34 2075 |   -0.37 2113 |   -6.57 2226 |  Purdue Fort Wayne
2167  Mike White                =  -0.71      178  |   +0.55 1102 |   -1.26 2905 |  -17.71 3000 |  ULM
2168  Jordan Pickett            =  -0.71      260  |   -0.77 2494 |   +0.06 1606 |   -7.07 2277 |  SIUE
2169  Alex Godley               =  -0.71      171  |   +0.59 1066 |   -1.30 2934 |   -9.84 2529 |  West Florida
2170  Peyton White              =  -0.71      226  |   -0.01 1687 |   -0.70 2443 |   +4.26 1195 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  JoJo Wallace              =  -0.71      154  |   -0.16 1862 |   -0.56 2302 |   -2.99 1888 |  Sacred Heart
2172  Dylan Faulkner            =  -0.71      286  |   +0.75  895 |   -1.47 3030 |   +0.27 1570 |  Clemson
2173  Duane Thompson            =  -0.72      252  |   -0.13 1831 |   -0.59 2333 |   -8.10 2372 |  Bryant
2174  Deuce Drake               =  -0.72      115  |   +0.56 1096 |   -1.28 2914 |   -6.10 2193 |  Temple
2175  Peyton Heiss              =  -0.72      237  |   -0.65 2399 |   -0.07 1751 |   -2.88 1878 |  IU Indy
2176  KJ Garris Jr              =  -0.72      218  |   -0.12 1824 |   -0.60 2346 |  -14.48 2857 |  Robert Morris
2177  Will Davies               =  -0.72      358  |   +1.33  480 |   -2.05 3217 |   -4.17 2013 |  Vermont
2178  Marcus Eaves              =  -0.72      170  |   +0.75  894 |   -1.47 3036 |  -13.23 2784 |  Southeast Mo. St.
2179  Levi Valdo                =  -0.72      161  |   -0.16 1863 |   -0.56 2309 |  -10.31 2569 |  UNI
2180  Adam Oumiddoch            =  -0.72      113  |   +0.33 1332 |   -1.05 2765 |   +3.27 1292 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Liam Koelsch              =  -0.72      118  |   +0.27 1397 |   -0.99 2716 |   -7.23 2289 |  Northeastern
2182  Ethan Sage                =  -0.72      182  |   -0.06 1755 |   -0.66 2407 |   -2.11 1801 |  Belmont
2183  Trey Campbell             =  -0.73      298  |   -0.55 2308 |   -0.18 1885 |   -0.01 1596 |  Utah
2184  Luca Soroa Schaller       =  -0.73      385  |   +0.03 1660 |   -0.75 2502 |  -10.93 2619 |  Bucknell
2185  Franck Emmou              =  -0.73      246  |   -0.38 2120 |   -0.35 2085 |   -0.93 1669 |  Tarleton St.
2186  DJ Shine                  =  -0.73      232  |   -0.41 2152 |   -0.32 2039 |   -8.05 2369 |  West Florida
2187  Jaylen Hunter-Coleman     =  -0.73       75  |   -0.24 1960 |   -0.49 2225 |   -3.53 1945 |  San Francisco
2188  PHOENIX.WOODSON           =  -0.73       82  |   -0.18 1890 |   -0.55 2295 |   -7.39 2306 |  New Mexico St.
2189  Zion Sensley              =  -0.73      355  |   -0.18 1889 |   -0.55 2299 |   +0.46 1547 |  LMU (CA)
2190  Peyton Smith              =  -0.73      204  |   -0.98 2672 |   +0.24 1370 |   -2.95 1886 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Zyree Collins             =  -0.73      297  |   -1.01 2695 |   +0.28 1325 |   -6.73 2234 |  Austin Peay
2192  Larry Johnson             =  -0.74      206  |   +0.45 1209 |   -1.18 2851 |   +1.70 1447 |  McNeese
2193  Abdou Yadd                =  -0.74      141  |   -0.54 2298 |   -0.20 1916 |   -6.67 2231 |  Sacred Heart
2194  Jason Singleton           =  -0.74      206  |   +0.07 1621 |   -0.81 2553 |   -8.57 2410 |  Harvard
2195  Matthew Zobrist           =  -0.74      151  |   -0.35 2094 |   -0.39 2122 |   -3.77 1976 |  Belmont
2196  AT Manyuon                =  -0.74      163  |   -1.24 2865 |   +0.50 1050 |  -19.91 3073 |  Jackson St.
2197  Kase Wynott               =  -0.74      308  |   +0.13 1553 |   -0.87 2604 |   -4.17 2008 |  Idaho
2198  Sano Rutatika             =  -0.74      171  |   +0.38 1269 |   -1.13 2823 |   -9.31 2474 |  West Florida
2199  Rylan Parsley             =  -0.74      107  |   -0.22 1941 |   -0.52 2265 |   -2.71 1862 |  Fresno St.
2200  Amani Lyles               =  -0.74      100  |   -0.74 2472 |   -0.01 1672 |   +3.57 1258 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Christian Gibson          =  -0.75      252  |   +0.87  809 |   -1.61 3102 |  -10.02 2545 |  Utah Tech
2202  Marcus Whitlock           =  -0.75      200  |   +0.37 1286 |   -1.11 2814 |   -4.17 2010 |  Middle Tenn.
2203  Jaxon Richardson          =  -0.75      161  |   -0.04 1720 |   -0.71 2454 |   -1.82 1770 |  Alabama
2204  Fynn Schott               =  -0.75       79  |   +0.78  874 |   -1.53 3062 |   -7.86 2349 |  Utah
2205  Isaiah Barganier          =  -0.75      111  |   -1.04 2715 |   +0.29 1318 |  -19.82 3069 |  Alabama St.
2206  Trevor Roe                =  -0.75      312  |   -0.68 2422 |   -0.07 1753 |  -10.24 2561 |  Le Moyne
2207  David Fuchs               =  -0.75      177  |   -0.63 2377 |   -0.12 1826 |   -2.32 1818 |  Clemson
2208  Joshua Osayanrhion        =  -0.76      112  |   -0.03 1715 |   -0.72 2463 |  -12.77 2750 |  Queens (NC)
2209  Alex Constanza            =  -0.76      164  |   +0.29 1378 |   -1.04 2760 |   -1.28 1705 |  Pepperdine
2210  Ronald Jessamy            =  -0.76      122  |   -0.73 2466 |   -0.03 1697 |   +8.84  805 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Osiris Grady              =  -0.76      170  |   -0.95 2645 |   +0.19 1440 |  -10.86 2613 |  Sacramento St.
2212  Sherman Weatherspoon IV   =  -0.76      128  |   -1.18 2828 |   +0.41 1155 |   -2.50 1842 |  Utah Valley
2213  Xavier Thomas             =  -0.76      239  |   -1.97 3195 |   +1.21  452 |   -8.16 2374 |  Saint Peter's
2214  Mike Price                =  -0.76      302  |   +0.23 1449 |   -0.99 2714 |  -12.63 2745 |  Chicago St.
2215  Isaiah Kerr               =  -0.76       95  |   +0.32 1343 |   -1.08 2787 |   -4.18 2016 |  Hawaii
2216  Michael Parrotta          =  -0.77      120  |   -0.51 2264 |   -0.26 1967 |   -7.61 2332 |  Quinnipiac
2217  Treyson Anderson          =  -0.77      184  |   -0.15 1850 |   -0.62 2372 |   +0.37 1563 |  Butler
2218  Jayden Cooper             =  -0.77      156  |   -1.71 3114 |   +0.94  635 |   -5.88 2170 |  ETSU
2219  Frank Oguche              =  -0.77      176  |   +0.03 1653 |   -0.80 2543 |   -0.06 1601 |  Charlotte
2220  David Bolden              =  -0.77      415  |   -0.92 2612 |   +0.15 1485 |  -10.90 2616 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  T.J. Caldwell             =  -0.77      227  |   +0.14 1543 |   -0.91 2647 |   -1.32 1712 |  UAB
2222  Jaren Curtis              =  -0.77       91  |   -0.04 1723 |   -0.73 2485 |  -24.12 3175 |  Wagner
2223  BB.WASHINGTON             =  -0.77      122  |   +0.19 1491 |   -0.97 2697 |   -6.99 2267 |  FGCU
2224  Tyler Rolison             =  -0.77      364  |   +0.25 1424 |   -1.02 2742 |  -11.73 2675 |  Southeastern La.
2225  Aleix Sempere             =  -0.77      128  |   -0.72 2459 |   -0.05 1731 |   -9.06 2452 |  West Ga.
2226  Joseph Hunter             =  -0.78      125  |   -0.22 1948 |   -0.55 2298 |  -21.11 3106 |  Southern U.
2227  Taj Walters               =  -0.78      146  |   +0.11 1582 |   -0.89 2620 |   -9.55 2497 |  Little Rock
2228  Nathan Kirk               =  -0.78      157  |   +0.19 1496 |   -0.97 2696 |   -0.75 1656 |  Iona
2229  Tomas Valentiny           =  -0.78      102  |   -0.81 2528 |   +0.03 1635 |   +2.36 1383 |  Stony Brook
2230  Kellen Hampton            =  -0.78       93  |   +0.03 1654 |   -0.81 2555 |   -2.36 1828 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Kenneth Francis Jr.       =  -0.78      111  |   +0.36 1298 |   -1.14 2827 |   -5.96 2174 |  Brown
2232  Nehemiah Reedus           =  -0.78      107  |   -1.11 2785 |   +0.33 1252 |   -9.72 2512 |  Delaware St.
2233  Adrian Shackleton         =  -0.78      198  |   -0.72 2455 |   -0.06 1745 |   -4.83 2075 |  Tarleton St.
2234  Rickey Bradley            =  -0.78      281  |   -0.74 2473 |   -0.04 1718 |   -1.73 1759 |  VMI
2235  Sentinel Moore            =  -0.79      197  |   -0.63 2378 |   -0.15 1855 |   -5.31 2124 |  Campbell
2236  JJ Chaikovsky             =  -0.79      124  |   -0.28 2006 |   -0.50 2245 |   -9.22 2465 |  Long Beach St.
2237  De'Vion Lavergne          =  -0.79      228  |   -1.06 2739 |   +0.27 1338 |   -8.61 2417 |  Louisiana
2238  Kaan Onat                 =  -0.79      169  |   -0.85 2547 |   +0.06 1610 |   -1.35 1713 |  UT Martin
2239  Vuk Boskovic              =  -0.79      222  |   -1.67 3103 |   +0.88  686 |  -14.63 2867 |  Bethune-Cookman
2240  Hamoudy Mashhour          =  -0.79      158  |   +0.14 1547 |   -0.93 2668 |  -18.06 3016 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Martin Minarovjech        =  -0.79       93  |   -0.60 2348 |   -0.19 1911 |   -3.75 1972 |  Lamar University
2242  Jordan Ellerbee           =  -0.79      186  |   -1.08 2756 |   +0.28 1320 |   +0.72 1517 |  Butler
2243  Samuel Obenjo             =  -0.79      223  |   -1.27 2887 |   +0.47 1086 |  -13.81 2815 |  Robert Morris
2244  Michelangelo Oberti       =  -0.80      245  |   +0.68  964 |   -1.48 3041 |   -2.41 1834 |  Boston U.
2245  Bennett Basich            =  -0.80      165  |   -1.18 2834 |   +0.38 1191 |   -2.69 1859 |  NIU
2246  Pharrel Payne             =  -0.80      298  |   +0.00 1681 |   -0.80 2547 |   -0.71 1653 |  Maryland
2247  Malik Messina-Moore       =  -0.80      244  |   +0.47 1190 |   -1.28 2915 |   -1.72 1757 |  Illinois St.
2248  Kole Grandison            =  -0.80       89  |   -0.14 1836 |   -0.67 2415 |   +6.64  969 |  Texas St.
2249  Matt Bewley               =  -0.81       76  |   -0.91 2597 |   +0.10 1550 |  -18.32 3027 |  LIU
2250  Afan Trnka                =  -0.81      230  |   -1.01 2693 |   +0.20 1426 |   -9.06 2453 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Neo Avdalas               =  -0.81      100  |   -0.05 1742 |   -0.76 2503 |   +2.31 1389 |  North Carolina
2252  Chris Mubiru              =  -0.81      222  |   +0.83  840 |   -1.64 3109 |   -0.08 1602 |  Houston Christian
2253  Izaiah Day                =  -0.81      111  |   +0.86  811 |   -1.67 3124 |  -13.25 2785 |  Morehead St.
2254  Quinton Perkins II        =  -0.81      299  |   -0.09 1788 |   -0.72 2467 |   -9.36 2478 |  Mercer
2255  Colby Duggan              =  -0.81      212  |   -1.27 2888 |   +0.46 1105 |   +6.43  981 |  Boston College
2256  DaCory Porter             =  -0.81       78  |   +0.11 1584 |   -0.92 2655 |   -4.87 2079 |  Eastern Mich.
2257  Hassan Koureissi          =  -0.81      188  |   -1.69 3108 |   +0.88  687 |   +0.61 1528 |  Fordham
2258  Trevion LaBeaux           =  -0.81      161  |   +0.08 1613 |   -0.89 2621 |   -3.77 1975 |  Western Ky.
2259  Mohamed Sankhe            =  -0.82      118  |   -1.11 2783 |   +0.30 1308 |   -8.17 2375 |  Washington St.
2260  Jae'Coby Osborne          =  -0.82      273  |   -0.76 2489 |   -0.06 1737 |   -8.18 2378 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Larry Hughes II           =  -0.82      184  |   -1.02 2698 |   +0.20 1430 |  -11.09 2639 |  Sacramento St.
2262  Jayden Williams           =  -0.82      177  |   -0.18 1888 |   -0.64 2389 |   -4.20 2018 |  Ga. Southern
2263  Keyshawn Mitchell         =  -0.82      280  |   -0.92 2611 |   +0.10 1554 |   -2.00 1790 |  Iona
2264  Matt Mbole                =  -0.82       93  |   -1.33 2928 |   +0.52 1036 |   -3.41 1930 |  UAB
2265  Filip Radaković           =  -0.82      107  |   -0.69 2428 |   -0.13 1837 |   -2.87 1876 |  Lamar University
2266  Josiah Sabino             =  -0.82      337  |   -0.24 1965 |   -0.58 2325 |   -5.57 2143 |  Manhattan
2267  Yohandry Ortiz            =  -0.82      147  |   +0.12 1567 |   -0.95 2682 |  -14.65 2869 |  LSU New Orleans
2268  Etienne Strothers         =  -0.82      251  |   -0.92 2619 |   +0.10 1557 |   -9.25 2468 |  Hampton
2269  Kerrington Kiel           =  -0.83      256  |   -0.10 1803 |   -0.72 2472 |   -6.49 2223 |  Troy
2270  Erik Taylor               =  -0.83      196  |   -0.07 1768 |   -0.75 2501 |   -9.61 2504 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Derek Edmond              =  -0.83      299  |   -1.42 2977 |   +0.59  959 |   -6.01 2183 |  USC Upstate
2272  Kilian Brockhoff          =  -0.83      128  |   -0.85 2555 |   +0.02 1645 |   -3.77 1977 |  Eastern Mich.
2273  Kayden Allen              =  -0.83      141  |   +0.36 1299 |   -1.19 2856 |   -1.84 1771 |  Georgia Tech
2274  Trevor Best               =  -0.83      291  |   -1.05 2737 |   +0.22 1403 |   +0.00 1593 |  East Carolina
2275  Timo George               =  -0.83      202  |   -0.26 1978 |   -0.57 2319 |   -6.60 2227 |  Portland
2276  Jake Blackburn            =  -0.83      115  |   -0.44 2183 |   -0.39 2129 |   -5.62 2148 |  Binghamton
2277  Ray Cuevas                =  -0.83      208  |   -2.20 3226 |   +1.37  365 |   -4.91 2085 |  Brown
2278  LJ Wells                  =  -0.83       97  |   -0.14 1843 |   -0.69 2431 |   -2.34 1822 |  Louisville
2279  Matthew Hampton           =  -0.84      255  |   -0.38 2117 |   -0.46 2197 |   +0.53 1540 |  Chattanooga
2280  Jaylin Craine             =  -0.84       85  |   -1.30 2907 |   +0.46 1098 |  -26.68 3216 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Josh Ojianwuna            =  -0.84      114  |   +0.20 1475 |   -1.04 2757 |   +1.20 1479 |  Ohio St.
2282  Ray Adams                 =  -0.84      117  |   +0.06 1627 |   -0.90 2636 |   +3.56 1260 |  Seattle U
2283  Torrey Brooks Jr          =  -0.84      163  |   -0.59 2342 |   -0.25 1963 |  -11.06 2637 |  Monmouth
2284  Austin Goode              =  -0.84      161  |   -1.06 2745 |   +0.22 1408 |  -12.87 2760 |  Cal Poly
2285  Jasir Rencher             =  -0.85       84  |   -0.86 2560 |   +0.01 1655 |   -2.33 1820 |  Washington
2286  Travis Torain             =  -0.85      288  |   +0.48 1185 |   -1.32 2945 |   -8.48 2400 |  FDU
2287  Dom Aekins                =  -0.85      296  |   -0.66 2411 |   -0.19 1907 |   -5.38 2132 |  Youngstown St.
2288  Isaiah Rogers             =  -0.85      133  |   -0.85 2551 |   +0.00 1665 |   +3.61 1253 |  Stanford
2289  Jack Smiley               =  -0.85      237  |   -0.23 1953 |   -0.62 2376 |   -3.35 1927 |  Belmont
2290  Jack Riley                =  -0.85      290  |   -0.55 2301 |   -0.31 2029 |   -9.04 2451 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Demari Williams           =  -0.86      107  |   +0.16 1524 |   -1.01 2733 |   -8.50 2401 |  UTSA
2292  Jeremiah Evans            =  -0.86      102  |   -1.06 2747 |   +0.21 1419 |  -12.84 2758 |  Louisiana
2293  CADE.TYSON                =  -0.86       90  |   +0.19 1499 |   -1.04 2758 |  -10.92 2618 |  Minnesota
2294  Jack Whitbourn            =  -0.86      216  |   +0.12 1569 |   -0.98 2708 |   +1.42 1460 |  Fordham
2295  Belal El Shakery          =  -0.86      126  |   +0.39 1265 |   -1.25 2900 |  -20.23 3085 |  Oakland
2296  Bryan Ndjonga             =  -0.86      218  |   -0.71 2454 |   -0.15 1846 |   +2.94 1329 |  Stony Brook
2297  Ore Odutayo               =  -0.86      286  |   -0.96 2656 |   +0.10 1553 |   -1.95 1785 |  Iona
2298  Chiante Tramble           =  -0.86       90  |   -0.27 1988 |   -0.60 2347 |   -9.93 2540 |  Northern Colo.
2299  Misha Bednostin           =  -0.86      110  |   -0.85 2554 |   -0.01 1678 |   -9.75 2515 |  Lafayette
2300  Mateen Rafiq              =  -0.86      219  |   -0.27 1992 |   -0.60 2345 |   -0.63 1646 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Chamberlain Burgess       =  -0.86      178  |   -1.09 2768 |   +0.23 1395 |  -10.15 2555 |  Weber St.
2302  Roberts Blums             =  -0.86      102  |   -0.07 1760 |   -0.80 2539 |   -8.93 2445 |  Penn St.
2303  Mason Nicholson           =  -0.87      118  |   -0.29 2026 |   -0.57 2320 |   -3.64 1959 |  Georgia St.
2304  Shamiere Green            =  -0.87      268  |   -1.39 2958 |   +0.52 1033 |   -6.86 2255 |  Lindenwood
2305  Mihailo Stijovic          =  -0.87       94  |   -1.35 2942 |   +0.49 1067 |  -19.88 3072 |  Florida A&M
2306  Duce Paschal              =  -0.87      156  |   -1.07 2751 |   +0.20 1434 |   -5.14 2109 |  Indiana St.
2307  Chase DeGraffenried       =  -0.87      182  |   -0.81 2527 |   -0.06 1740 |  -11.52 2657 |  Southern Utah
2308  Max Garcia-Plata          =  -0.87      104  |   -0.57 2316 |   -0.30 2024 |  -18.05 3015 |  UIW
2309  KaiMani Murdock           =  -0.87      133  |   -1.57 3056 |   +0.69  860 |   -8.02 2367 |  Lafayette
2310  Jordan Stiemke            =  -0.87      309  |   -0.15 1846 |   -0.73 2478 |   -6.04 2185 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Grant Stubblefield        =  -0.88      274  |   -0.80 2516 |   -0.08 1776 |   -9.32 2475 |  Omaha
2312  Rashaad Davis             =  -0.88      260  |   +0.55 1104 |   -1.43 3007 |  -13.02 2775 |  Southern Utah
2313  Justin Menard             =  -0.88      237  |   -0.15 1860 |   -0.73 2475 |   -1.20 1694 |  Colorado St.
2314  Carey Booth               =  -0.88      350  |   +0.21 1473 |   -1.09 2789 |   -0.33 1619 |  Colorado St.
2315  Quinn Costello            =  -0.88      222  |   +0.18 1506 |   -1.06 2771 |   -0.36 1621 |  Michigan
2316  Elijah Hayeems            =  -0.89       92  |   -1.42 2981 |   +0.54 1020 |   -8.46 2397 |  Bryant
2317  Kelvin Odih               =  -0.89      169  |   -0.54 2293 |   -0.35 2084 |   -0.36 1620 |  Fordham
2318  Leo Beath                 =  -0.89      238  |   -0.11 1811 |   -0.78 2521 |   -6.42 2215 |  UC San Diego
2319  Isaiah Kalala             =  -0.89      100  |   -1.44 2990 |   +0.55 1004 |   -8.86 2436 |  Longwood
2320  Jose Roberto Tanchyn      =  -0.89      200  |   -1.35 2936 |   +0.46 1107 |   +0.60 1530 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Hudson Ward               =  -0.89      236  |   +0.62 1029 |   -1.51 3056 |   -5.32 2125 |  Idaho
2322  David Jevtic              =  -0.89      262  |   +0.45 1210 |   -1.34 2952 |   -8.92 2443 |  FDU
2323  Isaac Taveras             =  -0.89      310  |   -1.83 3157 |   +0.94  640 |   -6.35 2207 |  Southern Miss.
2324  Justin Payne              =  -0.89       92  |   -0.62 2372 |   -0.27 1987 |  -15.72 2905 |  Morehead St.
2325  Casmir Chavis             =  -0.89      271  |   -1.46 3000 |   +0.57  986 |   -0.59 1644 |  North Texas
2326  Nick Coval                =  -0.90      111  |   -1.62 3084 |   +0.73  826 |   +2.55 1362 |  Davidson
2327  Thomas Batties II         =  -0.90      288  |   -1.68 3106 |   +0.79  770 |   -9.29 2471 |  Harvard
2328  Logan Rodriguez           =  -0.90       80  |   -1.84 3163 |   +0.94  633 |  -12.03 2698 |  Marist
2329  AJ McPeters               =  -0.90       81  |   +0.53 1137 |   -1.42 3003 |  -17.88 3008 |  Nicholls
2330  Charles Barnes            =  -0.90      184  |   -0.46 2205 |   -0.44 2170 |   -9.88 2534 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Kevin Gad                 =  -0.90       89  |   +0.20 1479 |   -1.10 2805 |   -3.52 1943 |  Saint Mary's (CA)
2332  Davion Cunningham         =  -0.90      119  |   +0.03 1659 |   -0.93 2670 |  -10.65 2590 |  Morehead St.
2333  Ian Imegwu                =  -0.90      110  |   -0.43 2164 |   -0.47 2209 |   -3.58 1950 |  Cornell
2334  Da'Mori Lytch             =  -0.91      150  |   +0.11 1575 |   -1.02 2739 |   -6.08 2189 |  App State
2335  Zach Matulu               =  -0.91      241  |   +0.01 1677 |   -0.92 2657 |   -5.97 2175 |  UAlbany
2336  Roi Behar                 =  -0.91      274  |   -1.06 2738 |   +0.14 1495 |   -8.78 2430 |  Bryant
2337  Chace Watley              =  -0.91      314  |   +0.12 1570 |   -1.03 2750 |   -7.34 2302 |  Wofford
2338  Donovan Oday              =  -0.91      306  |   +0.90  780 |   -1.81 3162 |   -5.30 2123 |  Troy
2339  Victor Yimga Moukouri     =  -0.92      125  |   -0.31 2045 |   -0.60 2359 |   -8.47 2398 |  Abilene Christian
2340  Alec Squires              =  -0.92      170  |   -0.27 1994 |   -0.65 2397 |   +1.12 1486 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Mason Watkins             =  -0.92      252  |   -1.53 3036 |   +0.62  941 |   -9.37 2480 |  North Florida
2342  Jaylen Jones              =  -0.92      162  |   +0.63 1026 |   -1.55 3071 |  -14.33 2847 |  Bethune-Cookman
2343  Stephaun Walker           =  -0.92      219  |   -0.79 2512 |   -0.13 1835 |   -4.60 2056 |  Alabama A&M
2344  Andre Mills               =  -0.93      212  |   -0.37 2107 |   -0.56 2303 |   +1.17 1484 |  Maryland
2345  Augusto Cassia            =  -0.93      203  |   -1.81 3150 |   +0.88  684 |   +1.96 1422 |  UTEP
2346  Cameron Love              =  -0.93      132  |   +0.13 1555 |   -1.06 2768 |   -1.86 1773 |  Kansas City
2347  David Wilson              =  -0.93      165  |   -0.61 2358 |   -0.32 2041 |   -9.65 2505 |  SIUE
2348  Patrick McDonough         =  -0.93       87  |   -0.59 2338 |   -0.34 2058 |   -7.38 2305 |  Army West Point
2349  EJ Mosley                 =  -0.93      270  |   -0.11 1813 |   -0.82 2559 |   -5.69 2152 |  Purdue Fort Wayne
2350  Ahmad Henderson II        =  -0.93      175  |   -1.42 2979 |   +0.49 1061 |   +0.68 1521 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Dre Kindell               =  -0.93      303  |   +0.40 1250 |   -1.34 2954 |   -0.42 1626 |  Drake
2352  Clem Edomwonyin           =  -0.93      147  |   -0.59 2335 |   -0.34 2074 |   -6.81 2247 |  Drexel
2353  Justas Stonkus            =  -0.94      257  |   -0.01 1689 |   -0.93 2669 |   -3.59 1953 |  California Baptist
2354  Ryan Tolliver             =  -0.94      172  |   -0.58 2333 |   -0.35 2090 |   -9.09 2458 |  Northern Ky.
2355  Bobby Crawford Jr         =  -0.94      167  |   -0.34 2082 |   -0.59 2341 |   -6.39 2210 |  UTRGV
2356  AJ Patterson              =  -0.94      145  |   -0.46 2202 |   -0.48 2222 |   -6.64 2229 |  Air Force
2357  Yoda Oke                  =  -0.94      222  |   +0.87  802 |   -1.81 3165 |   -9.29 2472 |  Sam Houston
2358  Caden Diggs               =  -0.94      107  |   +0.25 1416 |   -1.19 2864 |  -10.85 2612 |  Troy
2359  Mac Wrecke                =  -0.95       82  |   -1.91 3186 |   +0.96  622 |  -14.27 2845 |  Green Bay
2360  Dwayne Wimbley, Jr.       =  -0.95      332  |   -1.50 3013 |   +0.55 1005 |   -2.36 1827 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Brandin Cummings          =  -0.95      132  |   +0.40 1248 |   -1.35 2964 |   -5.59 2144 |  Memphis
2362  Ismail Habib              =  -0.95      302  |   -0.52 2272 |   -0.43 2162 |  -13.25 2786 |  UIW
2363  Dalen Davis               =  -0.95      152  |   -1.43 2984 |   +0.48 1079 |   -5.55 2141 |  Princeton
2364  Xavier Shegog             =  -0.95       76  |   -1.38 2955 |   +0.43 1139 |  -17.14 2978 |  West Ga.
2365  Taison Chatman            =  -0.95      206  |   -0.23 1954 |   -0.72 2469 |   -1.81 1769 |  Utah
2366  Kyler D'Augustino         =  -0.96      109  |   -1.22 2850 |   +0.27 1345 |   -4.00 1990 |  Ohio
2367  Rashaan Mbemba            =  -0.96      182  |   -0.41 2148 |   -0.56 2300 |   -3.52 1944 |  Colorado St.
2368  LoLo Rudolph              =  -0.96      113  |   -0.39 2124 |   -0.58 2324 |  -13.93 2824 |  Montana
2369  Jaiun Simon               =  -0.96       97  |   -0.87 2571 |   -0.09 1790 |   +0.04 1588 |  Dayton
2370  Jack Collins              =  -0.96      288  |   -1.14 2804 |   +0.17 1452 |  -11.79 2680 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Kaidon Rayfield           =  -0.96      142  |   -1.24 2858 |   +0.28 1329 |  -11.54 2659 |  Northern Colo.
2372  Devin Brown               =  -0.97      112  |   -0.95 2643 |   -0.02 1685 |   -8.90 2440 |  Alabama A&M
2373  Ian Smikle                =  -0.97      132  |   +0.37 1288 |   -1.33 2948 |  -11.63 2666 |  UNI
2374  Ras Elijah Godbolt        =  -0.97      129  |   -1.27 2884 |   +0.30 1306 |  -12.46 2733 |  FDU
2375  Luke Flynn                =  -0.97      173  |   -0.07 1769 |   -0.90 2631 |  -12.29 2717 |  Wofford
2376  Lance Carr                =  -0.97      225  |   -1.33 2923 |   +0.35 1232 |  -17.34 2989 |  ULM
2377  Robert Jennings           =  -0.97      119  |   -1.12 2790 |   +0.15 1491 |   -2.76 1868 |  Maryland
2378  Desmond Williams          =  -0.98       84  |   -0.61 2356 |   -0.37 2112 |   -4.54 2048 |  South Alabama
2379  Gage Howard               =  -0.98      144  |   -0.79 2510 |   -0.19 1905 |  -13.97 2830 |  Loyola Maryland
2380  Brandon Stores Jr.        =  -0.98      262  |   -1.15 2813 |   +0.17 1463 |  -12.22 2711 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Veniamin Abosi            =  -0.98      151  |   -1.85 3167 |   +0.87  689 |   -1.61 1744 |  UC Davis
2382  O'Marion Harvey           =  -0.98      112  |   -0.16 1867 |   -0.82 2562 |  -14.62 2866 |  Monmouth
2383  Jeremiah Quigley          =  -0.98      326  |   -0.44 2181 |   -0.54 2286 |   -3.99 1989 |  Binghamton
2384  Andrew Hilman             =  -0.98      210  |   -0.30 2031 |   -0.68 2426 |   +0.32 1567 |  San Francisco
2385  Jamese Jordan             =  -0.99      149  |   -0.78 2506 |   -0.20 1924 |  -16.10 2927 |  Norfolk St.
2386  Jovani Ruff               =  -0.99      140  |   -1.80 3144 |   +0.81  750 |   -1.17 1688 |  California
2387  Junseok Yeo               =  -0.99      225  |   -1.75 3122 |   +0.76  789 |   +6.76  963 |  Seattle U
2388  Babacar Sane              =  -0.99      134  |   -0.29 2019 |   -0.70 2436 |   +5.41 1084 |  St. John's (NY)
2389  Ben Ndour                 =  -0.99      223  |   -2.13 3218 |   +1.14  500 |  -17.49 2993 |  Florida A&M
2390  Jayden Teat               =  -0.99      265  |   -0.39 2129 |   -0.60 2351 |  -10.71 2598 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Ashton Walker             =  -0.99      252  |   -0.94 2629 |   -0.05 1732 |  -12.08 2701 |  Monmouth
2392  Jaylan Ouwinga            =  -1.00      343  |   -0.79 2507 |   -0.21 1931 |   -4.30 2028 |  Toledo
2393  Tyler Mrus                =  -1.00      270  |   -0.12 1821 |   -0.88 2610 |   -6.98 2266 |  The Citadel
2394  Caleb Walker              =  -1.00      345  |   +0.10 1590 |   -1.10 2799 |   -3.72 1966 |  Air Force
2395  TJ.COPE                   =  -1.00      211  |   -1.09 2765 |   +0.09 1577 |   -6.83 2249 |  Tarleton St.
2396  Abdoulaye Fall            =  -1.00      186  |   -1.80 3145 |   +0.80  762 |   -7.30 2295 |  UAlbany
2397  Jotham Nweke              =  -1.01      108  |   -0.19 1899 |   -0.82 2558 |   -0.58 1641 |  Old Dominion
2398  John Squire               =  -1.01      290  |   -0.57 2323 |   -0.43 2167 |   -5.12 2104 |  New Hampshire
2399  Tanner Thomas             =  -1.01      265  |   -0.51 2266 |   -0.50 2232 |   -8.73 2424 |  Hofstra
2400  Farouk Muntari            =  -1.01       88  |   -1.79 3139 |   +0.78  780 |   -6.48 2222 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Teshaun Steele            =  -1.02      311  |   -1.48 3008 |   +0.46 1106 |   -6.34 2206 |  New Haven
2402  Eli DeLaurier             =  -1.02      153  |   -0.35 2092 |   -0.67 2418 |   -3.44 1933 |  East Carolina
2403  Jordan Brathwaite         =  -1.02      296  |   -0.85 2550 |   -0.17 1881 |   -8.64 2420 |  Yale
2404  Caden Harris              =  -1.02      156  |   -0.33 2068 |   -0.69 2430 |  -16.43 2944 |  North Ala.
2405  Kenyon Aguino             =  -1.02       83  |   -0.76 2485 |   -0.27 1988 |  -17.22 2982 |  Montana
2406  Peter Da Cruz             =  -1.03      155  |   -1.09 2769 |   +0.07 1601 |  -13.92 2822 |  Hampton
2407  Yakhya Diop               =  -1.03      225  |   -1.08 2761 |   +0.06 1608 |   -6.41 2212 |  Mount St. Mary's
2408  Nasir Muhammad            =  -1.03      271  |   -0.88 2574 |   -0.15 1852 |   -0.58 1643 |  Delaware St.
2409  Gavin Edwards             =  -1.03       76  |   -0.31 2044 |   -0.72 2460 |  -24.83 3186 |  Wagner
2410  Kade Sebastian            =  -1.03      125  |   -0.12 1822 |   -0.91 2652 |  -11.44 2651 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Redd Thompson Jr.         =  -1.04      337  |   -0.68 2424 |   -0.35 2089 |   -6.89 2257 |  Mount St. Mary's
2412  Colby Garland             =  -1.04      307  |   -0.53 2289 |   -0.50 2243 |   -1.94 1781 |  Georgia Tech
2413  Malachi Brown             =  -1.04      187  |   -0.85 2552 |   -0.19 1906 |   -7.98 2363 |  Western Caro.
2414  Evan Morton               =  -1.04      210  |   -0.43 2162 |   -0.62 2368 |  -10.84 2608 |  UMBC
2415  Jackson Furman            =  -1.04      272  |   -0.47 2220 |   -0.57 2321 |  -12.36 2722 |  Southeastern La.
2416  Gabrielius Jokubauskas    =  -1.04      144  |   +0.18 1508 |   -1.22 2878 |   -9.71 2511 |  Northern Ky.
2417  Jacob Hudson              =  -1.04       76  |   -1.26 2878 |   +0.22 1406 |  -28.47 3233 |  Gardner-Webb
2418  Thomas Allard             =  -1.04      293  |   +0.52 1139 |   -1.56 3082 |   +0.74 1514 |  Penn St.
2419  Miles Mitchell            =  -1.05       96  |   -1.91 3185 |   +0.86  700 |  -17.07 2974 |  Norfolk St.
2420  Mohamed Diakite           =  -1.05      289  |   +0.12 1571 |   -1.17 2842 |  -10.28 2567 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Antoine Almuttar          =  -1.05      215  |   -0.28 2007 |   -0.77 2507 |  -11.33 2648 |  Northwestern St.
2422  Jordan Cain               =  -1.06       98  |   -1.46 2998 |   +0.40 1170 |  -10.78 2602 |  Western Ill.
2423  Daylon Dickerson          =  -1.06      175  |   -0.43 2160 |   -0.63 2383 |  -10.14 2553 |  West Florida
2424  Anthony Finkley           =  -1.06      267  |   -0.54 2296 |   -0.52 2257 |   -4.86 2078 |  La Salle
2425  Amari Jedkins             =  -1.06       83  |   -0.52 2270 |   -0.54 2285 |  -17.38 2990 |  Montana
2426  Abdou Khadre Kébé         =  -1.06      335  |   -0.89 2585 |   -0.17 1877 |   -7.17 2284 |  Mount St. Mary's
2427  Josh Holloway             =  -1.06      134  |   -0.60 2355 |   -0.46 2192 |   -6.11 2194 |  Memphis
2428  Ethan Greenberg           =  -1.06      178  |   +0.43 1237 |   -1.49 3043 |   -5.74 2158 |  Air Force
2429  Tyler Thompson            =  -1.06      216  |   -1.05 2735 |   -0.01 1675 |  -12.45 2731 |  Montana
2430  Lureon Walker             =  -1.06       87  |   -1.05 2732 |   -0.01 1680 |  -16.14 2933 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  DeVontes Cobbs            =  -1.07       80  |   -0.17 1885 |   -0.89 2623 |   -7.42 2308 |  Alabama A&M
2432  JR Jacobs                 =  -1.07      274  |   -0.29 2014 |   -0.78 2528 |   -8.91 2441 |  FDU
2433  Yaniel Rivera             =  -1.07      210  |   -1.62 3083 |   +0.55 1009 |   -7.45 2311 |  Abilene Christian
2434  Tucker Anderson           =  -1.07      113  |   -0.75 2481 |   -0.33 2049 |  -13.93 2825 |  Central Ark.
2435  Hunter Adam               =  -1.08      318  |   -0.47 2219 |   -0.61 2366 |   -5.42 2134 |  Portland
2436  Samuele Miccoli           =  -1.08      307  |   -0.61 2362 |   -0.47 2201 |   -5.60 2146 |  Niagara
2437  Leo Ricketts              =  -1.08      220  |   -0.56 2311 |   -0.52 2262 |  -14.31 2846 |  Loyola Maryland
2438  T'Johnn Brown             =  -1.08       95  |   -0.50 2254 |   -0.58 2328 |  -11.02 2631 |  UTRGV
2439  Dusan Eric                =  -1.08       82  |   -1.13 2798 |   +0.05 1619 |  -12.01 2697 |  Manhattan
2440  SIMMMARTEN.SAADI          =  -1.08       93  |   +0.08 1607 |   -1.16 2840 |  -17.81 3006 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Bukky Oboye               =  -1.08      152  |   +0.56 1094 |   -1.64 3110 |   +2.63 1356 |  Auburn
2442  Narit Chotikavanic        =  -1.08      223  |   -0.24 1959 |   -0.85 2578 |   -0.29 1617 |  SFA
2443  Chris Walker              =  -1.08      273  |   -1.36 2943 |   +0.27 1334 |  -15.08 2882 |  Norfolk St.
2444  Melvin Bell Jr.           =  -1.08      318  |   +0.38 1278 |   -1.46 3025 |   -7.64 2335 |  North Dakota St.
2445  Samuel Shoptaw            =  -1.08      153  |   -0.49 2245 |   -0.59 2342 |   -1.79 1767 |  South Alabama
2446  Trey Patterson            =  -1.09      184  |   -0.70 2440 |   -0.39 2124 |   -9.81 2522 |  Saint Peter's
2447  Carson Schwieger          =  -1.09      171  |   -0.74 2476 |   -0.35 2077 |   -1.67 1752 |  Tulane
2448  Eddrin Bronson            =  -1.09      198  |   -0.75 2480 |   -0.34 2061 |   -5.84 2168 |  The Citadel
2449  Bryson Cokley             =  -1.09      219  |   +0.03 1661 |   -1.12 2817 |   -7.49 2318 |  Elon
2450  Kade Speckman             =  -1.09       88  |   -0.35 2088 |   -0.74 2493 |  -12.25 2714 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Chris Komin               =  -1.10      274  |   +0.76  891 |   -1.85 3176 |   -9.57 2499 |  Northern Ariz.
2452  Darius Kane               =  -1.10      211  |   -0.91 2602 |   -0.19 1902 |  -12.53 2736 |  N.C. Central
2453  Phoenix Gill              =  -1.10      180  |   -1.36 2951 |   +0.27 1343 |   -6.67 2230 |  Northwestern
2454  Andre Wright Jr.          =  -1.10      341  |   -0.19 1903 |   -0.91 2645 |   -4.82 2073 |  Campbell
2455  Mooda Gittens             =  -1.10      132  |   -0.39 2127 |   -0.71 2455 |   -9.08 2457 |  Sacred Heart
2456  Kam Martin                =  -1.10      302  |   -0.40 2140 |   -0.70 2441 |   -6.29 2204 |  Denver
2457  Collin Kuhl               =  -1.10      194  |   +0.75  901 |   -1.85 3175 |  -21.74 3124 |  Stetson
2458  All Wright                =  -1.10      313  |   -0.45 2196 |   -0.65 2401 |   -0.16 1608 |  LMU (CA)
2459  TRE.BLASSINGAME           =  -1.11      186  |   -0.74 2477 |   -0.36 2102 |   -9.69 2508 |  William & Mary
2460  Taj Glover                =  -1.11       81  |   -0.47 2225 |   -0.64 2386 |  -15.77 2906 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Aidan Braccia             =  -1.11       95  |   -0.48 2238 |   -0.63 2379 |   -4.39 2036 |  San Francisco
2462  Nasir Mann                =  -1.11      415  |   +1.22  556 |   -2.33 3255 |   -7.90 2353 |  Queens (NC)
2463  Tarris Bouie              =  -1.11      100  |   -0.86 2557 |   -0.25 1965 |   -2.01 1792 |  Alabama
2464  Josh Scott                =  -1.11      182  |   -0.80 2519 |   -0.31 2031 |  -11.84 2682 |  Lipscomb
2465  Vinny Sigona              =  -1.11      214  |   -0.32 2055 |   -0.79 2533 |  -13.78 2814 |  Canisius
2466  Cameron Brown             =  -1.11      105  |   -0.33 2066 |   -0.78 2526 |  -13.38 2794 |  Little Rock
2467  Sam Donald                =  -1.11      328  |   +0.42 1241 |   -1.53 3066 |   -8.83 2434 |  Bellarmine
2468  Yuto Yamanouchi-Williams  =  -1.12      131  |   -1.14 2805 |   +0.02 1641 |  -12.81 2754 |  Southern Ind.
2469  Hunter Te Ratana          =  -1.12      156  |   -1.18 2831 |   +0.06 1604 |  -16.88 2966 |  Mercyhurst
2470  Isaiah Buckley            =  -1.12      106  |   -1.11 2782 |   -0.01 1673 |  -15.89 2912 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Makhi Myles               =  -1.12      126  |   +1.05  659 |   -2.17 3232 |  -22.75 3151 |  Stetson
2472  Malik Johnson             =  -1.12       86  |   -0.14 1839 |   -0.98 2709 |  -15.63 2901 |  Idaho St.
2473  Carson Vis                =  -1.13      317  |   +0.16 1527 |   -1.28 2922 |   -8.72 2422 |  UNI
2474  Jaevian Alston            =  -1.13      104  |   -0.30 2027 |   -0.83 2568 |  -12.63 2743 |  Coastal Carolina
2475  Gregory Lawson            =  -1.13       81  |   -1.20 2841 |   +0.07 1602 |   -8.60 2415 |  Eastern Mich.
2476  David Simonovic           =  -1.13      202  |   -0.06 1746 |   -1.07 2780 |   -6.22 2202 |  Drexel
2477  Bencao Vungo              =  -1.13      302  |   -0.78 2500 |   -0.36 2094 |  -18.01 3013 |  Texas Southern
2478  Treyvon Maddox            =  -1.13      129  |   -1.24 2864 |   +0.11 1533 |   -1.92 1777 |  UNCW
2479  Kaiden Myers              =  -1.13       89  |   -0.39 2130 |   -0.74 2491 |   -6.39 2211 |  Rice
2480  Trey Pettigrew            =  -1.13      108  |   -1.12 2787 |   -0.02 1686 |  -12.59 2741 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Ralfs Rudusans            =  -1.14      107  |   -1.04 2724 |   -0.09 1800 |   -8.58 2413 |  Lehigh
2482  Vince Dawson III          =  -1.14      238  |   +0.09 1593 |   -1.23 2887 |  -10.27 2564 |  Morehead St.
2483  MJ Russell                =  -1.14      189  |   -0.40 2145 |   -0.73 2481 |   -2.57 1850 |  SFA
2484  ND Okafor                 =  -1.14      141  |   -1.28 2891 |   +0.14 1499 |   +1.11 1488 |  Mississippi St.
2485  Mathok Majok              =  -1.14      128  |   -0.43 2163 |   -0.71 2453 |   -9.23 2466 |  Charleston So.
2486  Kevin de Kovachich        =  -1.14       82  |   -1.13 2799 |   -0.01 1676 |   -8.75 2427 |  Middle Tenn.
2487  Jalen Haynes              =  -1.14      131  |   -0.47 2218 |   -0.67 2421 |   -2.93 1885 |  Dayton
2488  Tim Walker                =  -1.14      210  |   -1.53 3034 |   +0.40 1179 |   -7.64 2336 |  New Haven
2489  Daeshun Ruffin            =  -1.14      159  |   -1.82 3152 |   +0.68  869 |  -24.99 3188 |  Jackson St.
2490  Xander Alarie             =  -1.14      156  |   -1.36 2948 |   +0.22 1400 |   -7.08 2278 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Johann Pautsch            =  -1.14      134  |   -0.43 2170 |   -0.71 2452 |  -12.83 2755 |  Southern Ind.
2492  Jalyke Gaines-Wyatt       =  -1.14      398  |   -0.12 1817 |   -1.03 2745 |   -6.92 2260 |  Southern Miss.
2493  Jamari Piercy             =  -1.15      200  |   -1.72 3117 |   +0.58  973 |  -14.36 2849 |  Coppin St.
2494  Rashawn Inglemon          =  -1.15      350  |   +1.27  510 |   -2.42 3267 |   -4.22 2020 |  Campbell
2495  Alexander Lesburt Jr.     =  -1.15      349  |   -0.68 2421 |   -0.47 2207 |   -4.42 2041 |  Merrimack
2496  Jasiah Cannady            =  -1.15      290  |   -1.60 3076 |   +0.45 1114 |   -3.72 1967 |  UMass Lowell
2497  Cam McDaniels             =  -1.15      186  |   -0.04 1719 |   -1.11 2815 |   +2.56 1359 |  UTEP
2498  Josh Townley-Thomas       =  -1.15      185  |   -0.57 2320 |   -0.58 2331 |   -6.79 2243 |  South Dakota
2499  Shia Francis              =  -1.16       79  |   +0.13 1564 |   -1.28 2925 |  -30.14 3248 |  Eastern Ill.
2500  Jeremiah Hammond          =  -1.16      169  |   +0.15 1532 |   -1.31 2936 |  -11.62 2665 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Max Iversen               =  -1.16      360  |   +1.38  441 |   -2.54 3272 |   -7.32 2300 |  North Dakota St.
2502  Jacob Hogarth             =  -1.16      135  |   -0.56 2312 |   -0.60 2357 |   -4.88 2080 |  James Madison
2503  Caleb Zhu                 =  -1.16      132  |   -1.14 2806 |   -0.02 1688 |   -8.91 2442 |  Elon
2504  Bastien Rieber            =  -1.16      317  |   -0.15 1851 |   -1.01 2732 |   -6.41 2214 |  Niagara
2505  JJ Gray                   =  -1.16      189  |   +0.32 1345 |   -1.48 3039 |  -11.38 2649 |  Long Beach St.
2506  Eric Mejia                =  -1.16      111  |   -0.84 2540 |   -0.33 2053 |  -10.05 2548 |  Fairfield
2507  Kevin Kearney             =  -1.16      133  |   -0.34 2081 |   -0.82 2563 |  -12.89 2761 |  Manhattan
2508  Hunter Vaughn             =  -1.17      174  |   -1.12 2789 |   -0.05 1730 |   -8.76 2428 |  Western Ill.
2509  RJ Taylor                 =  -1.17      251  |   -0.07 1758 |   -1.10 2806 |  -18.22 3021 |  Oakland
2510  Donovan Rakotonanahary    =  -1.17      195  |   -0.46 2215 |   -0.71 2448 |   -7.70 2342 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Junior Sileu              =  -1.17       97  |   -1.06 2740 |   -0.12 1818 |  -18.93 3047 |  Nicholls
2512  Isaac Johnson             =  -1.17      144  |   -0.95 2638 |   -0.23 1947 |   -7.17 2285 |  Manhattan
2513  Andre Ngomabie            =  -1.18      136  |   -0.65 2401 |   -0.53 2270 |   -8.31 2386 |  South Carolina St.
2514  Alessio Calamita          =  -1.18      144  |   -1.08 2760 |   -0.10 1806 |   -6.96 2263 |  Indiana St.
2515  Raphel Laurent            =  -1.18      224  |   -0.45 2198 |   -0.73 2477 |   -7.45 2312 |  Central Conn. St.
2516  Nedas Cholevinskas        =  -1.18       90  |   -0.46 2213 |   -0.72 2462 |  -12.19 2708 |  Quinnipiac
2517  Kai McGrew                =  -1.18       80  |   -0.76 2492 |   -0.42 2147 |  -14.04 2831 |  Ball St.
2518  RJ Smith                  =  -1.19      173  |   -1.59 3070 |   +0.40 1174 |   -7.92 2355 |  La Salle
2519  Kjay Bradley              =  -1.19      263  |   -0.70 2441 |   -0.49 2228 |   -0.91 1667 |  CSU Bakersfield
2520  Clayton Mpiana            =  -1.19      144  |   -0.67 2416 |   -0.52 2263 |  -16.08 2923 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Rollie Castineyra         =  -1.19       83  |   -1.51 3019 |   +0.32 1270 |   -8.90 2439 |  Massachusetts
2522  Rich Barron               =  -1.20      141  |   -0.99 2684 |   -0.20 1928 |  -10.23 2560 |  Toledo
2523  Kellen Robinson           =  -1.20      127  |   -1.04 2726 |   -0.15 1854 |  -10.98 2626 |  Lindenwood
2524  Melian Martinez           =  -1.20       89  |   -0.66 2414 |   -0.53 2276 |  -21.47 3115 |  Bethune-Cookman
2525  Niko Abusara              =  -1.20      154  |   +0.08 1604 |   -1.29 2927 |   -7.96 2361 |  Dartmouth
2526  Ladji Dembele             =  -1.20      165  |   +0.26 1408 |   -1.46 3024 |   -9.75 2514 |  Washington St.
2527  Uchenna Amene             =  -1.21       90  |   -0.95 2637 |   -0.26 1978 |  -13.33 2790 |  Central Mich.
2528  Donovan Hunter            =  -1.21      155  |   -0.43 2174 |   -0.77 2515 |  -14.22 2841 |  Southern Ind.
2529  DJ Dudley                 =  -1.21      221  |   -1.54 3041 |   +0.34 1250 |  -11.06 2635 |  New Mexico St.
2530  Drew Haffner              =  -1.21      120  |   -0.28 2009 |   -0.92 2664 |   -9.72 2513 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Isaiah Alexander          =  -1.21      196  |   -0.71 2452 |   -0.50 2230 |   -8.80 2432 |  West Florida
2532  Harrison Pickett          =  -1.21      121  |   -1.59 3068 |   +0.38 1199 |  -34.97 3274 |  Ark.-Pine Bluff
2533  Braden Housley            =  -1.21      230  |   -0.36 2096 |   -0.85 2584 |   -3.62 1954 |  Utah Valley
2534  Dylan Godfrey             =  -1.21      243  |   -0.25 1968 |   -0.96 2693 |   -5.20 2115 |  Binghamton
2535  Ben Tweedy                =  -1.21      197  |   -0.79 2514 |   -0.42 2144 |   -8.36 2389 |  Manhattan
2536  Max Green                 =  -1.21      228  |   -0.98 2674 |   -0.24 1955 |   -2.34 1824 |  Col. of Charleston
2537  Cooper Kesler             =  -1.21      324  |   -0.48 2236 |   -0.73 2480 |   -5.55 2142 |  Lafayette
2538  Quincy Allen              =  -1.22      262  |   +0.06 1631 |   -1.27 2912 |  -13.01 2774 |  Southeastern La.
2539  Langston Hackworth        =  -1.22       94  |   -0.65 2400 |   -0.56 2311 |  -16.54 2949 |  Presbyterian
2540  Stef van Bussel           =  -1.22      211  |   -0.60 2344 |   -0.62 2371 |   -5.97 2176 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Austin Ball               =  -1.22      153  |   -0.84 2541 |   -0.38 2119 |  -13.89 2818 |  Eastern Ky.
2542  U-Mier Graham             =  -1.22      284  |   -0.80 2517 |   -0.42 2150 |   -7.31 2299 |  UAlbany
2543  Deion Ware                =  -1.22      112  |   -0.23 1950 |   -0.99 2721 |  -16.08 2924 |  Louisiana
2544  Davis Kern                =  -1.23      253  |   +0.25 1421 |   -1.48 3038 |   +0.69 1519 |  South Dakota St.
2545  Jaquan Johnson            =  -1.23      169  |   -0.33 2065 |   -0.89 2629 |   +3.13 1310 |  Iowa St.
2546  Jacob Huggins             =  -1.23      169  |   -0.30 2035 |   -0.93 2667 |   -5.53 2137 |  Princeton
2547  Isaiah Campbell-Finch     =  -1.23      119  |   -0.27 1997 |   -0.95 2687 |   -7.67 2338 |  Samford
2548  Christian Henry           =  -1.23      195  |   -0.70 2443 |   -0.53 2274 |   -4.99 2091 |  Kent St.
2549  Jayden Hastings           =  -1.24       79  |   -0.80 2518 |   -0.44 2172 |   -3.09 1905 |  Cincinnati
2550  Chandler Thomas           =  -1.24       80  |   -0.28 2010 |   -0.95 2689 |  -17.89 3009 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Jean Paul Ndong           =  -1.24      109  |   -0.87 2569 |   -0.37 2108 |  -15.04 2881 |  UMBC
2552  Ja'Caiden Cone            =  -1.24      100  |   -0.60 2346 |   -0.64 2390 |  -11.27 2646 |  South Carolina St.
2553  Omer Mayer                =  -1.24      150  |   -1.89 3177 |   +0.65  907 |   -3.46 1937 |  Purdue
2554  Jerry Guerrero            =  -1.25      131  |   +0.22 1458 |   -1.46 3028 |  -15.10 2886 |  Canisius
2555  Shadrak Lasu              =  -1.25      147  |   -1.34 2931 |   +0.09 1569 |  -11.45 2652 |  Eastern Ky.
2556  Mykolaus Ivanauskas       =  -1.25      125  |   -0.81 2524 |   -0.44 2174 |   -4.17 2014 |  NIU
2557  Jace Posey                =  -1.25      242  |   +0.39 1260 |   -1.64 3111 |   -6.86 2254 |  UTRGV
2558  Nehemiah Turner           =  -1.25      125  |   -0.88 2580 |   -0.37 2109 |  -14.82 2873 |  Jacksonville
2559  Dionjahe Thomas           =  -1.26      109  |   -0.92 2607 |   -0.34 2062 |  -15.38 2893 |  Northwestern St.
2560  Julian Greer              =  -1.26       77  |   -0.51 2262 |   -0.75 2498 |  -32.73 3265 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Josh Pickett              =  -1.26      244  |   -1.64 3093 |   +0.38 1195 |  -13.08 2779 |  LIU
2562  Alex Cotton               =  -1.26      261  |   -1.55 3043 |   +0.29 1315 |   -4.53 2046 |  Howard
2563  Naas Cunningham           =  -1.26      253  |   -0.44 2188 |   -0.82 2561 |   -7.72 2343 |  Jacksonville St.
2564  Kaleb Siler               =  -1.26      173  |   -1.39 2961 |   +0.13 1516 |   -6.02 2184 |  Middle Tenn.
2565  Casey Jones               =  -1.26      123  |   -0.97 2663 |   -0.29 2016 |  -10.26 2563 |  Washington St.
2566  Manasseh Stackhouse       =  -1.26      220  |   -0.64 2381 |   -0.63 2380 |   -3.96 1987 |  IU Indy
2567  Jalik Dunkley             =  -1.27      237  |   -0.87 2567 |   -0.40 2131 |  -13.47 2799 |  Robert Morris
2568  Jordan Gabriel            =  -1.27      207  |   -1.00 2691 |   -0.27 1983 |   -5.02 2095 |  Marist
2569  Cameron Wallace           =  -1.27      262  |   +0.02 1667 |   -1.29 2931 |   -7.90 2352 |  Southern Miss.
2570  Delyle Williams           =  -1.27      163  |   -0.40 2135 |   -0.88 2605 |  -19.10 3051 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Thiago Sucatzky           =  -1.28      191  |   +0.04 1644 |   -1.32 2943 |  -22.03 3132 |  Stetson
2572  Dylan Rowe                =  -1.28      149  |   -0.09 1780 |   -1.19 2862 |  -10.29 2568 |  Missouri St.
2573  RChaun King               =  -1.28      140  |   -1.12 2788 |   -0.16 1865 |  -25.19 3191 |  Southern U.
2574  William Kassi             =  -1.28      138  |   +0.01 1676 |   -1.29 2928 |  -22.05 3133 |  Oakland
2575  Alijah Curry              =  -1.28       78  |   -2.42 3252 |   +1.14  499 |  -16.83 2965 |  Jacksonville St.
2576  Fidel Rotta               =  -1.29      216  |   -0.21 1927 |   -1.08 2786 |   -8.86 2435 |  Niagara
2577  Amare Hereford            =  -1.29      326  |   +0.30 1361 |   -1.59 3094 |  -14.34 2848 |  Milwaukee
2578  Will Mortimore            =  -1.29      127  |   +0.07 1617 |   -1.36 2974 |   -7.54 2324 |  Col. of Charleston
2579  Oswin Erhunmwunse         =  -1.29      136  |   -1.00 2689 |   -0.29 2005 |   -1.36 1716 |  Creighton
2580  Zoumana Traore            =  -1.29      253  |   -2.81 3278 |   +1.52  278 |   -7.87 2350 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Robert Davis Jr.          =  -1.30      222  |   +0.09 1592 |   -1.39 2986 |   -9.82 2524 |  Troy
2582  Hayden Wood               =  -1.30      204  |   +0.13 1548 |   -1.43 3010 |  -12.38 2724 |  Jacksonville
2583  Jaxon Olvera              =  -1.30      283  |   -0.27 1987 |   -1.03 2751 |   -6.07 2186 |  Portland
2584  Jordyn Buchanan           =  -1.30      172  |   -1.05 2729 |   -0.26 1973 |   -3.94 1986 |  East Carolina
2585  Kam Sanders               =  -1.31      346  |   +0.53 1124 |   -1.84 3171 |   -4.53 2047 |  Air Force
2586  Isaac Ondekane            =  -1.31      183  |   +0.15 1531 |   -1.46 3023 |  -14.21 2840 |  Omaha
2587  Tarik Fadel Mula          =  -1.31       76  |   -1.12 2794 |   -0.18 1899 |   -9.53 2496 |  IU Indy
2588  Brady Shoulders           =  -1.31      311  |   -0.10 1806 |   -1.21 2871 |  -10.47 2581 |  Mercer
2589  Clayton Everett, Jr       =  -1.31      101  |   -1.11 2779 |   -0.20 1927 |  -12.22 2710 |  South Carolina St.
2590  Tyler Weaver              =  -1.31      113  |   -0.69 2434 |   -0.62 2375 |   -8.22 2382 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Jonny Jordan Jr.          =  -1.31      244  |   -0.89 2581 |   -0.43 2155 |  -11.95 2691 |  Omaha
2592  Rich Brisco               =  -1.32      290  |   -1.06 2741 |   -0.26 1974 |  -16.11 2929 |  Rider
2593  Seifeldin Hendawy         =  -1.32      260  |   -0.31 2046 |   -1.01 2728 |   -8.95 2446 |  Winthrop
2594  Zion Wilburn              =  -1.32      126  |   -0.64 2385 |   -0.68 2425 |   -2.33 1821 |  Georgia St.
2595  Lucas Scroggins           =  -1.32      149  |   -0.76 2486 |   -0.56 2308 |   -1.91 1776 |  UIC
2596  Brandon Hardy             =  -1.32      254  |   -0.24 1966 |   -1.08 2783 |   -7.60 2331 |  Grambling
2597  Camaren Sparrow           =  -1.32      288  |   -1.59 3065 |   +0.26 1347 |  -14.58 2863 |  Coppin St.
2598  Bobby Montgomery Jr.      =  -1.32      212  |   -1.83 3159 |   +0.51 1042 |   -7.15 2281 |  Binghamton
2599  Gustav Knudsen            =  -1.33      306  |   -1.66 3099 |   +0.33 1251 |   -0.52 1638 |  San Francisco
2600  Mateo Esmeraldo           =  -1.33      329  |   -0.21 1933 |   -1.12 2818 |  -10.80 2604 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Aidan Losiewicz           =  -1.33      132  |   -0.19 1894 |   -1.14 2829 |  -10.24 2562 |  New Haven
2602  Makai Kvamme              =  -1.33      326  |   -0.30 2034 |   -1.03 2749 |   -9.20 2463 |  Western Ill.
2603  Kyle Marshall             =  -1.33      119  |   -0.85 2548 |   -0.48 2221 |  -17.40 2992 |  Bucknell
2604  Rokas Zilys               =  -1.33      184  |   -0.09 1789 |   -1.24 2897 |   -5.12 2105 |  VMI
2605  Zion Pipkin               =  -1.33      220  |   -1.26 2877 |   -0.07 1756 |   -9.82 2526 |  Sam Houston
2606  Kenyon Goodin             =  -1.33      294  |   -1.00 2692 |   -0.33 2054 |   -9.55 2498 |  Bellarmine
2607  Benjamin Thornbrue        =  -1.34      192  |   -1.00 2688 |   -0.34 2063 |   -8.78 2429 |  Bradley
2608  Stephen Osei              =  -1.34       98  |   -0.64 2389 |   -0.70 2439 |  -20.42 3090 |  Monmouth
2609  Bryce Eaton               =  -1.34      257  |   -1.94 3192 |   +0.60  951 |   -8.51 2405 |  Saint Peter's
2610  Richie Rosa               =  -1.34      149  |   -1.38 2953 |   +0.03 1634 |  -18.48 3032 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Cam Lowe                  =  -1.34      275  |   +1.48  395 |   -2.82 3285 |   -9.27 2470 |  Wofford
2612  Malik Olafioye            =  -1.34      154  |   -1.04 2719 |   -0.30 2025 |  -14.88 2875 |  Chicago St.
2613  Brandon Arnold            =  -1.35      118  |   -1.37 2952 |   +0.02 1646 |   -9.84 2528 |  Marist
2614  Davee Flowers             =  -1.35      160  |   -0.03 1714 |   -1.31 2942 |  -14.25 2844 |  Western Ill.
2615  David Castillo            =  -1.35      253  |   -0.45 2195 |   -0.90 2635 |   +0.95 1497 |  Santa Clara
2616  Evan Haywood              =  -1.36      272  |   +0.30 1363 |   -1.65 3116 |   -1.36 1717 |  Pepperdine
2617  Maguire Mitchell          =  -1.36      268  |   -1.52 3026 |   +0.17 1462 |   -5.38 2131 |  Indiana St.
2618  Jalen Harper              =  -1.36      103  |   -0.51 2260 |   -0.85 2582 |   +0.31 1568 |  Rhode Island
2619  DeAndre Lewis             =  -1.36      162  |   -0.64 2384 |   -0.72 2466 |   -9.36 2477 |  Purdue Fort Wayne
2620  Dylan Sanders             =  -1.36      192  |   -0.09 1792 |   -1.27 2909 |  -16.11 2931 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  SAM.SIMMONS               =  -1.36      104  |   -0.18 1892 |   -1.18 2852 |   -9.15 2460 |  Richmond
2622  Cole Scherer              =  -1.36      216  |   -1.76 3128 |   +0.39 1182 |  -16.14 2934 |  Eastern Wash.
2623  Mekhi Fitts               =  -1.37      222  |   -1.52 3023 |   +0.15 1486 |  -10.45 2578 |  Grambling
2624  Tyler McKinley            =  -1.37      117  |   -1.08 2758 |   -0.29 2013 |   -2.66 1858 |  Charlotte
2625  Erik Oliver-Bush          =  -1.37      264  |   -2.80 3276 |   +1.43  333 |   -6.86 2253 |  New Hampshire
2626  Ylan Esso Essis           =  -1.37      224  |   -0.75 2479 |   -0.62 2378 |   -3.43 1932 |  UC Davis
2627  Wilguens Junior Exacte    =  -1.37      301  |   -0.87 2566 |   -0.51 2246 |   -8.52 2407 |  Mount St. Mary's
2628  Trey Brown                =  -1.38      235  |   -1.58 3061 |   +0.20 1432 |  -13.46 2798 |  N.C. Central
2629  Reece Hagy                =  -1.38      100  |   -1.02 2697 |   -0.36 2101 |  -11.66 2670 |  IU Indy
2630  Cristian Sanon            =  -1.38      261  |   -0.95 2650 |   -0.43 2158 |  -12.11 2705 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Duor Duor                 =  -1.39      173  |   -0.68 2420 |   -0.71 2451 |  -12.99 2769 |  N.C. Central
2632  Courtney Wallace          =  -1.39      262  |   -1.45 2994 |   +0.07 1595 |   -7.95 2359 |  Yale
2633  Marcos Gonzales           =  -1.39       87  |   -0.03 1707 |   -1.36 2972 |  -16.69 2958 |  The Citadel
2634  Max Langenfeld            =  -1.40      264  |   -0.08 1779 |   -1.31 2941 |   -3.31 1923 |  Evansville
2635  Isaiah Vick               =  -1.40      216  |   -1.70 3113 |   +0.30 1301 |  -11.66 2668 |  Northwestern St.
2636  Naceiar Kirksey           =  -1.40       80  |   +0.48 1179 |   -1.88 3184 |  -10.56 2586 |  CSUN
2637  Ayuba Bryant Jr.          =  -1.40      225  |   -0.95 2651 |   -0.45 2183 |   -9.50 2492 |  North Florida
2638  Sebastian Robinson        =  -1.40      147  |   +0.72  933 |   -2.12 3225 |  -11.59 2662 |  A&M-Corpus Christi
2639  Joshua Ingram             =  -1.40      244  |   -0.55 2303 |   -0.85 2586 |   -4.03 1996 |  Lehigh
2640  Treysen Eaglestaff        =  -1.40      200  |   -0.07 1771 |   -1.33 2947 |   -9.45 2491 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Edir Ortiz                =  -1.41      206  |   -0.25 1969 |   -1.16 2836 |   -9.95 2541 |  Purdue Fort Wayne
2642  Parby Kabamba             =  -1.41       98  |   -0.60 2352 |   -0.81 2551 |  -11.51 2656 |  Radford
2643  Dani Pounds               =  -1.41      153  |   -1.79 3135 |   +0.37 1205 |  -12.95 2766 |  Louisiana
2644  Corey Caulker             =  -1.41      218  |   -0.73 2468 |   -0.68 2424 |   -3.11 1906 |  FIU
2645  Alex Doyle                =  -1.41      138  |   -0.43 2175 |   -0.98 2707 |  -22.61 3147 |  Stetson
2646  Marcus Banks              =  -1.41      258  |   -0.58 2327 |   -0.84 2572 |   -8.17 2376 |  The Citadel
2647  Joao Panzo                =  -1.42       95  |   -1.66 3101 |   +0.25 1366 |  -10.10 2552 |  VMI
2648  Jermaurhiyun Anderson     =  -1.42      103  |   -1.54 3040 |   +0.12 1520 |  -13.66 2810 |  UNC Asheville
2649  Riley Parker              =  -1.42      282  |   -0.62 2371 |   -0.79 2537 |   -6.80 2244 |  Portland
2650  Vasean Allette            =  -1.42      230  |   -0.90 2592 |   -0.52 2259 |  -14.07 2832 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Trey Beamer               =  -1.42      267  |   -0.95 2647 |   -0.47 2200 |   -1.63 1747 |  FIU
2652  Jayden Thomas             =  -1.42      155  |   -0.08 1777 |   -1.34 2951 |  -17.72 3001 |  UIW
2653  Alex Bruskotter           =  -1.42      148  |   -1.40 2965 |   -0.02 1691 |  -15.09 2885 |  Cleveland St.
2654  Anastasios Rozakeas       =  -1.42      140  |   -1.83 3155 |   +0.40 1167 |  -11.74 2677 |  Mount St. Mary's
2655  Jordan Briggs             =  -1.42      185  |   -1.07 2754 |   -0.35 2087 |  -16.69 2960 |  Detroit Mercy
2656  Noah Amenhauser           =  -1.43      215  |   +0.35 1306 |   -1.77 3154 |  -10.66 2593 |  Long Beach St.
2657  Mekhi Connor              =  -1.43      203  |   -1.56 3045 |   +0.13 1512 |  -15.98 2919 |  UIW
2658  Reece Robinson            =  -1.43      166  |   -0.27 1991 |   -1.16 2841 |   -5.64 2150 |  North Texas
2659  Ryan Abelman              =  -1.43      258  |   +0.82  846 |   -2.25 3245 |  -10.52 2585 |  Northern Ariz.
2660  Gus Etchison              =  -1.43      265  |   +0.07 1618 |   -1.50 3053 |   -5.38 2130 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Thomas Ndong              =  -1.43      110  |   -0.26 1982 |   -1.17 2844 |   -2.97 1887 |  Saint Mary's (CA)
2662  Always Wright             =  -1.44      135  |   -0.01 1697 |   -1.43 3006 |  -11.91 2687 |  UTRGV
2663  Luke Hunger               =  -1.44      181  |   +0.01 1673 |   -1.45 3021 |   +1.97 1421 |  Boston College
2664  Mason Blackwood           =  -1.44      134  |   -0.56 2313 |   -0.88 2613 |   -4.71 2065 |  St. Bonaventure
2665  Jaylen Curry              =  -1.44      252  |   -0.96 2659 |   -0.48 2213 |   +3.00 1324 |  Virginia Tech
2666  Noah Shelby               =  -1.44      254  |   +0.13 1556 |   -1.57 3085 |   -4.89 2083 |  UT Arlington
2667  Vophcy Prophete           =  -1.44      164  |   -0.50 2251 |   -0.95 2683 |  -13.45 2797 |  FDU
2668  Max Frazier               =  -1.45      300  |   -1.42 2980 |   -0.02 1694 |  -11.74 2676 |  Hampton
2669  Connor Sevilla            =  -1.45      187  |   -0.90 2593 |   -0.55 2297 |   -1.27 1703 |  UC Davis
2670  Spencer Elliott           =  -1.45      130  |   -1.10 2776 |   -0.35 2075 |   -3.66 1961 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Jayden Wright             =  -1.45      232  |   -0.52 2268 |   -0.93 2674 |  -16.58 2953 |  Eastern Ill.
2672  Ethan Duncan              =  -1.45      201  |   -0.47 2223 |   -0.98 2710 |   -5.96 2173 |  California Baptist
2673  Miles Klapper             =  -1.45      299  |   +0.14 1544 |   -1.59 3093 |   -5.98 2178 |  Idaho
2674  Daniil Glazkov            =  -1.45      113  |   -1.41 2968 |   -0.05 1722 |  -13.94 2826 |  Vermont
2675  Noah Collier              =  -1.45      267  |   -0.20 1911 |   -1.26 2904 |   -5.27 2120 |  La Salle
2676  Sean Stewart              =  -1.45       87  |   -0.43 2172 |   -1.02 2740 |   -4.14 2005 |  Oregon
2677  Chip Brunt                =  -1.46      100  |   -1.25 2867 |   -0.21 1933 |  -23.67 3166 |  Jackson St.
2678  Iverson King              =  -1.46      145  |   -0.11 1814 |   -1.35 2961 |  -13.01 2773 |  Presbyterian
2679  Ahmed Nedal Abdelrahman   =  -1.46      185  |   -0.13 1827 |   -1.33 2949 |  -20.53 3091 |  Texas Southern
2680  Trey Moss                 =  -1.46      201  |   +0.12 1568 |   -1.58 3092 |   -7.29 2293 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  N'famara Dabo             =  -1.46      302  |   -1.02 2699 |   -0.45 2180 |   -4.38 2035 |  Brown
2682  Antonio Shannon           =  -1.47      196  |   -0.06 1756 |   -1.40 2991 |  -10.09 2551 |  Grambling
2683  Josiah Davis              =  -1.47      298  |   -0.98 2675 |   -0.49 2224 |   -5.74 2159 |  CSUN
2684  Ace Talbert               =  -1.47      185  |   -0.72 2457 |   -0.75 2496 |  -14.08 2833 |  Gardner-Webb
2685  Greyson Uelmen            =  -1.47      301  |   +0.47 1189 |   -1.94 3198 |   -9.41 2484 |  UNI
2686  Grant Chamberlain         =  -1.47       77  |   -0.26 1975 |   -1.21 2877 |  -28.59 3235 |  ULM
2687  Daniel Thomas             =  -1.47      285  |   -0.63 2376 |   -0.84 2573 |   -9.38 2482 |  UNC Asheville
2688  DJ Daniel                 =  -1.47      148  |   -0.68 2426 |   -0.79 2529 |  -12.27 2716 |  Gardner-Webb
2689  Jaelon Germany            =  -1.47      284  |   -1.33 2926 |   -0.14 1842 |  -10.85 2611 |  Holy Cross
2690  Macarhy Morris            =  -1.47      298  |   -0.54 2294 |   -0.94 2677 |  -12.45 2729 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Xander Wedlow             =  -1.48      128  |   -1.36 2949 |   -0.11 1815 |  -19.76 3067 |  Texas Southern
2692  Mikkel Tyne               =  -1.48      199  |   -0.35 2091 |   -1.13 2825 |   -7.04 2272 |  Buffalo
2693  Declan Ryan               =  -1.48      105  |   -1.01 2694 |   -0.47 2204 |  -15.55 2898 |  Holy Cross
2694  Ebenezer Ogoh             =  -1.48       87  |   -0.71 2449 |   -0.78 2518 |  -25.85 3201 |  UMES
2695  JT Rock                   =  -1.48       85  |   -0.69 2429 |   -0.79 2538 |  -14.42 2853 |  Kansas St.
2696  Hugo Tidare               =  -1.49      231  |   -0.17 1875 |   -1.32 2944 |  -12.54 2737 |  Lipscomb
2697  Jalen Kampen              =  -1.49      196  |   -0.29 2017 |   -1.20 2868 |  -10.98 2624 |  Central Mich.
2698  Marcus Wilson             =  -1.49      198  |   -0.89 2590 |   -0.60 2352 |  -12.54 2738 |  Sacramento St.
2699  Alex Kazanecki            =  -1.49      111  |   -0.93 2621 |   -0.57 2313 |   -8.30 2385 |  Delaware
2700  Travelle Bryson           =  -1.49      134  |   -0.56 2315 |   -0.93 2673 |  -11.66 2669 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Dalman Alexander          =  -1.50      187  |   -1.19 2840 |   -0.30 2023 |  -12.80 2752 |  Morehead St.
2702  Brandon McCreesh          =  -1.50      297  |   -1.33 2925 |   -0.17 1872 |  -15.91 2914 |  UIW
2703  Jaylen Peterson           =  -1.50      294  |   -0.48 2234 |   -1.02 2736 |  -11.68 2672 |  Presbyterian
2704  Arius Alijosius           =  -1.50      256  |   -1.91 3187 |   +0.42 1153 |  -11.10 2640 |  Holy Cross
2705  Ashton Williamson         =  -1.50      135  |   -0.84 2545 |   -0.66 2403 |  -12.95 2765 |  Purdue Fort Wayne
2706  EJ Smith                  =  -1.51      128  |   +0.29 1370 |   -1.80 3159 |  -16.10 2928 |  Presbyterian
2707  Ace Flagg                 =  -1.51      310  |   -1.31 2912 |   -0.20 1918 |   -9.02 2450 |  Maine
2708  Josh Akpovwa              =  -1.51      115  |   -1.46 2996 |   -0.06 1735 |  -26.39 3210 |  Texas Southern
2709  Ziyade Ndancky            =  -1.51      210  |   -0.59 2337 |   -0.92 2663 |  -18.11 3017 |  ULM
2710  Carl Thompson III         =  -1.51      172  |   -0.87 2568 |   -0.64 2391 |  -10.06 2550 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Joven Dulay               =  -1.52      128  |   +0.34 1308 |   -1.86 3177 |  -14.25 2843 |  Idaho St.
2712  Nasir Whitlock            =  -1.52      246  |   -1.04 2720 |   -0.48 2216 |   -1.46 1728 |  Georgia Tech
2713  Yanis Ndjonga             =  -1.52      278  |   -0.74 2470 |   -0.78 2527 |  -12.35 2720 |  Southeastern La.
2714  Lucas Sekasi              =  -1.52      310  |   -0.88 2573 |   -0.64 2392 |   -7.69 2340 |  Quinnipiac
2715  Doyel Cockrill III        =  -1.52      272  |   -0.80 2520 |   -0.72 2464 |  -12.62 2742 |  Nicholls
2716  Andrew Alia               =  -1.53      258  |   +0.05 1637 |   -1.58 3088 |   -3.00 1894 |  Drake
2717  Jaelyn Lee                =  -1.53      161  |   -0.19 1901 |   -1.34 2958 |  -23.16 3158 |  Prairie View
2718  Robert Hinton             =  -1.53      284  |   -0.68 2423 |   -0.85 2581 |  -10.84 2609 |  Harvard
2719  K'Jei Parker              =  -1.54      160  |   -1.58 3063 |   +0.04 1622 |   -9.24 2467 |  Ball St.
2720  Matar Diop                =  -1.54       95  |   -1.10 2770 |   -0.44 2175 |  -21.38 3112 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Lyndell Buckingham Jr.    =  -1.54      130  |   -0.45 2197 |   -1.09 2793 |  -19.60 3063 |  Jacksonville
2722  Jahki Howard              =  -1.54      235  |   +0.58 1070 |   -2.13 3227 |  -14.47 2856 |  LIU
2723  Adam Tokpah               =  -1.55      148  |   -1.64 3095 |   +0.10 1559 |  -26.48 3211 |  Alcorn
2724  Karmani Gregory           =  -1.55      304  |   -1.28 2893 |   -0.27 1985 |   -5.28 2121 |  Indiana St.
2725  Horace Simmons Jr.        =  -1.55       76  |   -1.12 2791 |   -0.42 2154 |  -23.18 3159 |  Rider
2726  Mark Brown                =  -1.55      236  |   -0.14 1838 |   -1.41 2996 |  -13.47 2800 |  Utah Tech
2727  Cole Kirouac              =  -1.55      137  |   -1.46 2997 |   -0.09 1799 |   -4.06 1998 |  Georgia Tech
2728  Sublime Gbiegba           =  -1.55      165  |   -0.07 1767 |   -1.48 3040 |  -11.59 2661 |  Vermont
2729  Cameron Simpson           =  -1.55      129  |   -0.70 2447 |   -0.85 2580 |  -17.99 3010 |  Nicholls
2730  Mobi Ikegwuruka           =  -1.56      150  |   -0.49 2244 |   -1.07 2776 |  -11.11 2642 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Garrett Shoemaker         =  -1.56      264  |   +0.35 1304 |   -1.91 3189 |  -13.77 2813 |  Southeastern La.
2732  Diego Roman               =  -1.56      192  |   -1.27 2885 |   -0.29 2014 |   -4.00 1991 |  South Alabama
2733  Darrion Baker             =  -1.56      180  |   -1.27 2890 |   -0.29 2007 |  -10.46 2579 |  SIUE
2734  Dennis Evans              =  -1.57      132  |   -0.94 2626 |   -0.63 2381 |   +4.99 1130 |  Oregon St.
2735  Levi Beckwith             =  -1.57      178  |   -1.13 2797 |   -0.44 2178 |  -24.20 3178 |  UMES
2736  Darren Williams           =  -1.57      222  |   -1.25 2869 |   -0.32 2046 |   -8.39 2392 |  FGCU
2737  Jeremiah Kwarteng         =  -1.57      227  |   -1.06 2744 |   -0.51 2250 |  -10.76 2601 |  Morgan St.
2738  Jaden Vance               =  -1.57      121  |   -0.22 1942 |   -1.35 2965 |  -13.60 2807 |  UC San Diego
2739  Tameron Ferguson          =  -1.57      307  |   -0.39 2128 |   -1.18 2853 |   +3.31 1286 |  Arkansas St.
2740  Landyn Colyer             =  -1.58      192  |   -1.33 2924 |   -0.25 1964 |   -7.46 2314 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Cam Gillus                =  -1.58      344  |   -2.27 3237 |   +0.69  862 |   -3.45 1936 |  Howard
2742  Andrija Radojevic         =  -1.59      110  |   -0.40 2134 |   -1.19 2860 |  -12.96 2767 |  North Dakota
2743  Miles Goodman             =  -1.59       93  |   -0.68 2418 |   -0.91 2649 |  -12.80 2753 |  UT Arlington
2744  Iker Garmendia            =  -1.59      129  |   -1.57 3058 |   -0.02 1690 |  -13.03 2776 |  Elon
2745  Trey Simmons              =  -1.59       92  |   -1.26 2882 |   -0.33 2051 |   -8.57 2411 |  Bowling Green
2746  Jake Lemelman             =  -1.60      342  |   -0.57 2326 |   -1.02 2741 |  -11.67 2671 |  Mercyhurst
2747  Kyle Grill                =  -1.60      155  |   -1.73 3119 |   +0.13 1507 |   -8.55 2409 |  Bradley
2748  Daivion Traylor           =  -1.60      210  |   -0.49 2249 |   -1.10 2804 |  -12.36 2721 |  Western Ill.
2749  Isaiah Dorceus            =  -1.60      141  |   -0.96 2652 |   -0.65 2399 |  -18.77 3040 |  Milwaukee
2750  Cam Cole                  =  -1.61      247  |   -2.12 3216 |   +0.51 1040 |  -12.29 2718 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Chuck Hare                =  -1.61      161  |   -0.69 2432 |   -0.92 2662 |  -15.66 2902 |  Holy Cross
2752  Elton Smith               =  -1.61       79  |   -0.40 2143 |   -1.21 2874 |  -16.98 2970 |  ETSU
2753  Josh Dixon                =  -1.61      188  |   -0.06 1753 |   -1.55 3074 |   -7.06 2276 |  Ga. Southern
2754  Daniel Michelini-Jackson  =  -1.62      229  |   -0.41 2150 |   -1.21 2873 |   -8.97 2448 |  A&M-Corpus Christi
2755  Will Fowler               =  -1.62      157  |   -1.61 3079 |   -0.01 1671 |  -14.48 2858 |  Canisius
2756  Ace Meeks                 =  -1.62      131  |   -1.59 3069 |   -0.03 1700 |   -6.12 2195 |  James Madison
2757  David Burnett             =  -1.62      291  |   -0.85 2549 |   -0.77 2513 |  -11.12 2643 |  Navy
2758  Caleb Cameron             =  -1.62      293  |   -0.62 2366 |   -1.00 2724 |  -23.68 3167 |  Mississippi Val.
2759  Sidi Gueye                =  -1.63      131  |   +0.30 1357 |   -1.93 3196 |   -4.08 2001 |  Santa Clara
2760  ArDarius Grayson          =  -1.63      248  |   +0.13 1562 |   -1.76 3148 |  -13.54 2804 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Damien King               =  -1.63      177  |   -1.44 2988 |   -0.19 1908 |  -15.62 2899 |  Le Moyne
2762  Mazi Mosley               =  -1.63      300  |   -1.03 2711 |   -0.60 2350 |   -1.41 1722 |  LMU (CA)
2763  Dylan Warlick             =  -1.63      325  |   -0.44 2176 |   -1.19 2863 |  -13.00 2771 |  Weber St.
2764  Gavin Griffiths           =  -1.63      264  |   -0.03 1705 |   -1.60 3100 |   -6.08 2190 |  Temple
2765  Lohan Stephane Djiya      =  -1.63      146  |   -1.39 2957 |   -0.25 1960 |  -19.08 3050 |  Chicago St.
2766  Christian Barnes          =  -1.63       95  |   -1.14 2809 |   -0.49 2226 |  -16.41 2943 |  South Carolina St.
2767  Danny Young               =  -1.64      201  |   -1.57 3057 |   -0.07 1755 |   -9.59 2501 |  New Haven
2768  Jordan Mathews            =  -1.64      143  |   -1.03 2705 |   -0.62 2369 |  -13.96 2829 |  Saint Peter's
2769  Griffin Barrouk           =  -1.64      285  |   +1.12  609 |   -2.77 3282 |   -5.77 2164 |  Sacred Heart
2770  Kayden Fish               =  -1.64      102  |   -0.40 2137 |   -1.25 2898 |  -11.47 2654 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Yesan Warren              =  -1.64      118  |   -1.10 2774 |   -0.54 2288 |  -15.21 2889 |  Southern Ind.
2772  Villiam Garcia Adsten     =  -1.65      152  |   -2.09 3212 |   +0.44 1123 |  -13.37 2793 |  Maine
2773  Tuscan Onuoha             =  -1.65       92  |   -1.36 2946 |   -0.29 2008 |  -26.14 3206 |  Florida A&M
2774  Tycen McDaniels           =  -1.65      172  |   -0.81 2523 |   -0.84 2575 |   -7.28 2291 |  UT Arlington
2775  Chris Lockett Jr.         =  -1.65      324  |   -0.19 1902 |   -1.46 3026 |   -7.05 2274 |  Jacksonville St.
2776  Cam Ryans                 =  -1.65      227  |   -1.15 2814 |   -0.50 2237 |   -9.51 2493 |  Austin Peay
2777  Gavin Welch               =  -1.65      294  |   -0.37 2110 |   -1.28 2921 |  -17.73 3002 |  Eastern Ill.
2778  Bobby Cannon              =  -1.65      155  |   -1.31 2913 |   -0.34 2070 |  -27.68 3229 |  Alcorn
2779  Dehrio McCaskill          =  -1.65      216  |   -0.94 2635 |   -0.71 2446 |  -10.22 2559 |  SIUE
2780  Elijah Kelly              =  -1.66      190  |   -1.61 3080 |   -0.05 1720 |   -7.47 2315 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Cameron McNamee           =  -1.66      206  |   +0.67  972 |   -2.33 3257 |   -6.80 2245 |  Dartmouth
2782  Landren Blocker           =  -1.66      125  |   -0.76 2488 |   -0.90 2634 |  -22.57 3145 |  Southeast Mo. St.
2783  Jah'Likai King            =  -1.66      260  |   -0.08 1773 |   -1.58 3090 |   -8.78 2431 |  Little Rock
2784  Seth Brown                =  -1.66      236  |   -1.31 2914 |   -0.35 2091 |  -14.51 2859 |  Gardner-Webb
2785  John Broom                =  -1.67      303  |   +1.17  584 |   -2.83 3286 |   -4.97 2089 |  Vermont
2786  Danilo Jovanovich         =  -1.67      354  |   +0.20 1480 |   -1.87 3181 |  -15.15 2887 |  Milwaukee
2787  Jalyn Patterson           =  -1.67      278  |   -1.76 3130 |   +0.09 1574 |   -8.36 2390 |  USC Upstate
2788  Chris Tshibola            =  -1.67      221  |   -1.59 3067 |   -0.08 1778 |   -4.91 2084 |  Lehigh
2789  Christian Matos           =  -1.67      125  |   -0.32 2051 |   -1.36 2968 |   -8.11 2373 |  Chattanooga
2790  EJ McQuillan              =  -1.68       79  |   -1.33 2929 |   -0.34 2067 |  -15.09 2884 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Chase Rawlins             =  -1.68      203  |   -0.94 2625 |   -0.74 2492 |   -4.61 2058 |  UC Davis
2792  Carl Parrish              =  -1.68      295  |   -0.03 1703 |   -1.65 3113 |  -11.42 2650 |  Presbyterian
2793  Tom Beattie               =  -1.69      183  |   -0.06 1749 |   -1.63 3107 |   -9.79 2520 |  UC San Diego
2794  KyeRon Lindsay-Martin     =  -1.69      126  |   +0.11 1578 |   -1.80 3161 |  -10.66 2592 |  UAB
2795  Caleb Crawford            =  -1.69      181  |   -0.34 2076 |   -1.36 2967 |  -10.42 2575 |  Maine
2796  Samu Adler                =  -1.69      220  |   -1.41 2974 |   -0.28 2002 |   -1.46 1729 |  Butler
2797  Carson Smith              =  -1.70      109  |   +0.06 1625 |   -1.77 3152 |  -17.34 2987 |  North Dakota St.
2798  Ibrahim Olajuwon          =  -1.70       75  |   -1.14 2803 |   -0.57 2315 |  -32.37 3262 |  Southern U.
2799  Alfredo Addesa            =  -1.70       86  |   -0.73 2461 |   -0.98 2706 |  -15.08 2883 |  Lehigh
2800  Or Ashkenazi              =  -1.71       79  |   -0.26 1980 |   -1.44 3016 |  -26.71 3217 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Ayomi Odetoyinbo          =  -1.71       93  |   -1.82 3153 |   +0.11 1537 |  -18.23 3022 |  Colgate
2802  Meechie White             =  -1.71      146  |   -0.83 2539 |   -0.88 2611 |   -8.51 2404 |  Indiana St.
2803  Zion Walker               =  -1.71       76  |   -0.60 2347 |   -1.11 2816 |  -20.19 3083 |  Radford
2804  Wyatt Nausadis            =  -1.71      216  |   -1.26 2881 |   -0.45 2187 |   -9.88 2535 |  American
2805  PJ Farmer                 =  -1.72      171  |   +0.30 1356 |   -2.02 3210 |  -16.16 2935 |  Southeast Mo. St.
2806  Ryan Williams             =  -1.72       99  |   -0.36 2106 |   -1.36 2966 |  -17.58 2994 |  Northeastern
2807  Timeo Pons                =  -1.72      167  |   -0.07 1761 |   -1.65 3115 |  -10.91 2617 |  Abilene Christian
2808  Jaden Schutt              =  -1.72      350  |   -1.21 2846 |   -0.51 2253 |   -5.93 2172 |  Kansas St.
2809  Omer Suljanovic           =  -1.73      109  |   -0.15 1861 |   -1.57 3087 |   -6.96 2264 |  UC Davis
2810  Jayden Williams           =  -1.73      322  |   -1.56 3049 |   -0.17 1874 |  -13.40 2795 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Cal Furnish               =  -1.73      236  |   -0.76 2487 |   -0.97 2700 |   -9.10 2459 |  Oral Roberts
2812  CJ Geathers               =  -1.73      130  |   +1.01  684 |   -2.74 3279 |   -3.70 1964 |  Arkansas St.
2813  Ethan Connery             =  -1.73      203  |   +0.11 1581 |   -1.84 3172 |  -12.31 2719 |  William & Mary
2814  Amont'e Allen-Johnson     =  -1.74      282  |   -0.49 2243 |   -1.25 2903 |   -8.50 2403 |  USC Upstate
2815  Luke Jungers              =  -1.74      224  |   -1.17 2820 |   -0.58 2323 |   -5.16 2112 |  Iona
2816  Atuka Bakhtadze           =  -1.74      177  |   -0.54 2297 |   -1.20 2866 |   -5.76 2163 |  Kansas City
2817  Robert Cowherd            =  -1.74      196  |   -0.23 1956 |   -1.51 3054 |  -20.80 3101 |  ULM
2818  John Awoke                =  -1.74      156  |   -0.09 1793 |   -1.65 3114 |  -11.28 2647 |  Morgan St.
2819  Nas Hart                  =  -1.74      205  |   -1.60 3077 |   -0.14 1843 |   -8.59 2414 |  Quinnipiac
2820  Damone King               =  -1.75      180  |   -0.94 2632 |   -0.80 2544 |  -14.16 2838 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Antoine Shannon           =  -1.75      128  |   -1.43 2983 |   -0.32 2045 |  -15.62 2900 |  Grambling
2822  Thomas Zorbas             =  -1.75      106  |   -0.78 2501 |   -0.97 2699 |  -16.01 2920 |  Oral Roberts
2823  Jon Mani                  =  -1.75      240  |   -1.59 3064 |   -0.16 1866 |  -11.92 2688 |  UNC Greensboro
2824  Martins Kilups            =  -1.75      123  |   -0.23 1957 |   -1.52 3057 |  -15.71 2904 |  Oral Roberts
2825  Keon Mitchell             =  -1.75      145  |   -1.26 2873 |   -0.50 2235 |  -21.84 3126 |  Norfolk St.
2826  Max Gaspa                 =  -1.75      204  |   -1.41 2972 |   -0.34 2073 |   -8.46 2396 |  Bradley
2827  James Evans Jr.           =  -1.75       96  |   -1.78 3132 |   +0.02 1642 |  -16.12 2932 |  UC Riverside
2828  Sean Morgan               =  -1.75      114  |   -0.52 2279 |   -1.23 2888 |  -27.48 3226 |  Stetson
2829  Nick Richart              =  -1.75      128  |   -0.69 2437 |   -1.06 2772 |   -9.68 2507 |  California Baptist
2830  Tamaje Izuagbe            =  -1.76      151  |   -0.21 1935 |   -1.54 3069 |   -9.29 2473 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Tyrese Lacey              =  -1.76      155  |   -0.70 2444 |   -1.06 2767 |  -12.93 2764 |  Little Rock
2832  Omer Hamama               =  -1.76      124  |   -0.51 2261 |   -1.25 2901 |  -17.02 2973 |  Eastern Ky.
2833  Joel Cwik                 =  -1.76      129  |   -1.30 2911 |   -0.45 2188 |  -18.47 3031 |  Winthrop
2834  Je'kel Cotton             =  -1.76      111  |   +0.14 1546 |   -1.89 3186 |  -20.82 3102 |  Detroit Mercy
2835  Ty Tabales                =  -1.76      203  |   -0.65 2402 |   -1.11 2810 |  -12.26 2715 |  Bryant
2836  Ryan Pettis               =  -1.76      134  |   -1.58 3062 |   -0.18 1893 |  -27.58 3227 |  Wagner
2837  Xinyi Li                  =  -1.76      105  |   -0.74 2469 |   -1.02 2743 |  -22.84 3153 |  LIU
2838  Bradley Ballinger         =  -1.76       85  |   -0.29 2021 |   -1.47 3032 |  -16.59 2954 |  New Haven
2839  Jalen Calloway            =  -1.76      251  |   -0.48 2237 |   -1.28 2919 |  -16.45 2945 |  Eastern Ill.
2840  Clarence Payia            =  -1.76      106  |   -0.79 2509 |   -0.98 2702 |  -16.26 2940 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Khalon Hudson             =  -1.77       93  |   -0.58 2329 |   -1.19 2858 |  -20.61 3097 |  Presbyterian
2842  Josh Ibukunoluwa          =  -1.77      119  |   -2.07 3206 |   +0.31 1291 |  -13.92 2823 |  Bradley
2843  Mason Abittan             =  -1.77      273  |   -0.27 1996 |   -1.50 3048 |  -12.21 2709 |  Weber St.
2844  Jordan Blair              =  -1.77      111  |   -1.56 3048 |   -0.21 1934 |  -16.16 2936 |  Missouri St.
2845  Mark Lavrenov             =  -1.77      229  |   -1.64 3092 |   -0.13 1834 |  -11.70 2674 |  New Mexico St.
2846  Andrej Shoshkikj          =  -1.77      192  |   -0.39 2125 |   -1.39 2983 |   +1.44 1459 |  South Fla.
2847  Adrian Petkovic           =  -1.78       95  |   -0.95 2644 |   -0.83 2566 |  -11.85 2684 |  Drexel
2848  Spence Sims               =  -1.78      299  |   +0.21 1463 |   -2.00 3208 |   -8.06 2370 |  Winthrop
2849  Sebastian Hartmann        =  -1.78      220  |   -0.84 2542 |   -0.95 2684 |   -5.34 2126 |  Kansas City
2850  Gianni Cobb               =  -1.79      249  |   -1.78 3133 |   -0.01 1677 |   -9.81 2523 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Brady Kennison            =  -1.79       90  |   -0.27 1989 |   -1.53 3061 |  -16.94 2969 |  Idaho
2852  Miles Rose                =  -1.79      156  |   +0.54 1109 |   -2.34 3258 |   -9.07 2456 |  UAlbany
2853  Jaden Zimmerman           =  -1.80      152  |   -0.20 1909 |   -1.60 3098 |   -2.43 1836 |  Grand Canyon
2854  Akira Jacobs              =  -1.80      216  |   -0.47 2224 |   -1.33 2946 |   -1.75 1761 |  Fordham
2855  Caleb McAbee              =  -1.80       90  |   -1.26 2879 |   -0.54 2277 |  -17.38 2991 |  Campbell
2856  Ja'Corey Robinson         =  -1.80      194  |   -2.04 3204 |   +0.24 1377 |  -10.96 2621 |  Radford
2857  Steele Venters            =  -1.80      222  |   -0.22 1937 |   -1.58 3091 |   -0.58 1642 |  Washington
2858  Christian Winborne        =  -1.80      199  |   -0.61 2361 |   -1.19 2861 |  -12.43 2727 |  Nicholls
2859  Qadir Martin              =  -1.80      159  |   -0.50 2253 |   -1.31 2935 |   -8.54 2408 |  Fairfield
2860  Eltramon Smith            =  -1.81      385  |   -0.40 2131 |   -1.41 2995 |   -4.49 2043 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Dylan Anderson            =  -1.81       99  |   -1.10 2773 |   -0.71 2449 |  -22.42 3142 |  Northern Ariz.
2862  Cade Orness               =  -1.81      139  |   -1.89 3180 |   +0.08 1580 |  -13.54 2805 |  Mount St. Mary's
2863  Collin Tanner             =  -1.81       92  |   -1.14 2811 |   -0.67 2416 |  -11.79 2681 |  Richmond
2864  Leandro Gysel             =  -1.81      226  |   -1.59 3071 |   -0.22 1940 |  -13.96 2828 |  Le Moyne
2865  Cayden Ward               =  -1.81      154  |   -0.72 2460 |   -1.09 2788 |  -16.90 2967 |  Cal Poly
2866  Ky Pernell                =  -1.81      105  |   -0.06 1751 |   -1.75 3146 |   -0.44 1627 |  Texas St.
2867  Marcus Hall               =  -1.82      350  |   -0.05 1734 |   -1.77 3153 |   -7.36 2304 |  Green Bay
2868  Jayden Joseph             =  -1.82      154  |   -1.31 2916 |   -0.50 2241 |  -21.62 3122 |  Florida A&M
2869  Tyler Jones               =  -1.82      337  |   -1.92 3189 |   +0.10 1556 |   -6.77 2239 |  UAlbany
2870  Jon Carroll               =  -1.82      267  |   -0.94 2634 |   -0.87 2603 |   -3.24 1916 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Xavier Spencer            =  -1.82      267  |   -1.56 3054 |   -0.26 1969 |  -10.67 2595 |  Lindenwood
2872  Azmar Abdullah            =  -1.83      286  |   -0.94 2633 |   -0.88 2616 |   -4.59 2055 |  Boston U.
2873  Alex Chaikin              =  -1.83      153  |   +0.87  806 |   -2.70 3276 |  -12.69 2749 |  UC San Diego
2874  JaJuan Nicholls           =  -1.83      203  |   -1.51 3016 |   -0.32 2042 |  -15.41 2895 |  Southern Utah
2875  Greg Grays Jr.            =  -1.83      119  |   -0.86 2558 |   -0.97 2695 |  -21.16 3107 |  Detroit Mercy
2876  Malek Archie              =  -1.83      107  |   -0.88 2578 |   -0.95 2685 |  -23.14 3156 |  Lindenwood
2877  Wyatt Triestman           =  -1.83      148  |   -1.75 3126 |   -0.08 1767 |  -13.29 2787 |  Maine
2878  Logan Threatt             =  -1.83      130  |   -0.92 2617 |   -0.91 2648 |  -14.11 2836 |  Denver
2879  Leon Horner               =  -1.84      246  |   +0.51 1145 |   -2.35 3260 |   -8.07 2371 |  Jacksonville St.
2880  Hunter Caldwell           =  -1.84      201  |   -0.53 2286 |   -1.31 2938 |  -13.35 2792 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Aaron Bliss               =  -1.84      107  |   -0.43 2169 |   -1.41 2993 |  -21.17 3109 |  Utah Tech
2882  Rajan Roberts             =  -1.84      138  |   -0.58 2331 |   -1.26 2907 |   -4.13 2002 |  Valparaiso
2883  Lewis Walker              =  -1.84      142  |   +0.21 1467 |   -2.05 3218 |   -3.19 1913 |  UCF
2884  KJ Greene                 =  -1.85      370  |   -0.36 2102 |   -1.49 3044 |   -2.10 1800 |  Tulane
2885  Oliver Sassella           =  -1.85       81  |   -1.56 3051 |   -0.29 2003 |  -15.80 2910 |  Iona
2886  Josh Smith                =  -1.85      128  |   -0.75 2482 |   -1.10 2800 |   -4.46 2042 |  Duquesne
2887  Isaac Palmer              =  -1.85       82  |   -0.94 2628 |   -0.92 2653 |  -25.24 3192 |  Idaho St.
2888  D'Aundre Samuels          =  -1.86      188  |   -0.48 2232 |   -1.37 2978 |   -5.12 2102 |  Houston Christian
2889  Darius Lopes              =  -1.86      279  |   -1.56 3052 |   -0.29 2015 |   -9.76 2516 |  Maine
2890  Stephen Olowoniyi         =  -1.86       82  |   -1.09 2762 |   -0.77 2510 |   -5.46 2135 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Cameron Johnson           =  -1.86      264  |   -2.02 3199 |   +0.17 1465 |  -13.51 2803 |  Mercyhurst
2892  Connor Dick               =  -1.86       99  |   -1.52 3021 |   -0.34 2065 |  -22.71 3149 |  Montana
2893  Ben Eisendrath            =  -1.86      260  |   -1.13 2801 |   -0.72 2471 |  -11.53 2658 |  Harvard
2894  Haki Muhammad II          =  -1.86       91  |   -0.57 2318 |   -1.29 2929 |  -26.96 3221 |  Southeastern La.
2895  Delang Muon               =  -1.86      202  |   -0.97 2666 |   -0.89 2625 |   -1.75 1762 |  Arkansas St.
2896  Ollie Engen               =  -1.87      394  |   -1.34 2930 |   -0.53 2271 |   -6.19 2199 |  UAlbany
2897  Dan Civello               =  -1.87      126  |   -0.34 2083 |   -1.52 3060 |  -12.23 2712 |  Dartmouth
2898  Ezenwa Nwakamma           =  -1.87      138  |   -0.64 2390 |   -1.23 2886 |  -17.14 2977 |  LSU New Orleans
2899  AJ Dixon                  =  -1.87       98  |   -0.79 2511 |   -1.08 2785 |  -13.49 2802 |  Utah Valley
2900  Halon Rawlins             =  -1.87      216  |   -1.53 3031 |   -0.34 2066 |   -5.22 2116 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Andrew Nagy               =  -1.88      240  |   -0.15 1855 |   -1.73 3140 |  -11.94 2690 |  North Dakota St.
2902  Kobe Butler               =  -1.88       81  |   -0.78 2504 |   -1.10 2802 |  -29.56 3243 |  Jackson St.
2903  Jacob Wassler             =  -1.89      244  |   -0.09 1784 |   -1.80 3160 |  -11.78 2679 |  Bellarmine
2904  Ryan Bewley               =  -1.89      144  |   -1.29 2899 |   -0.60 2349 |  -19.94 3074 |  LIU
2905  Kaden Brown               =  -1.89      248  |   -2.28 3239 |   +0.39 1186 |  -11.65 2667 |  Southern Ind.
2906  Quaran McPherson          =  -1.90      182  |   -1.19 2835 |   -0.71 2456 |  -18.89 3044 |  ULM
2907  Marquintez Dixon          =  -1.90      126  |   -1.44 2987 |   -0.47 2202 |  -24.20 3179 |  Alabama St.
2908  Darius Livingston         =  -1.91      321  |   -1.84 3161 |   -0.07 1757 |  -14.82 2872 |  Robert Morris
2909  Elijah Crispin            =  -1.91      121  |   -2.11 3215 |   +0.20 1428 |  -20.60 3096 |  Bryant
2910  Jahni Summers             =  -1.92      311  |   -0.83 2534 |   -1.09 2792 |   -5.75 2161 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Jamai Felt                =  -1.92      111  |   -1.38 2956 |   -0.54 2280 |  -16.10 2926 |  Little Rock
2912  Magnus Entenmann          =  -1.92      196  |   -0.36 2103 |   -1.56 3079 |  -24.57 3183 |  Stetson
2913  Julius Gizzi              =  -1.92      161  |   -0.26 1976 |   -1.67 3121 |  -15.80 2909 |  Bellarmine
2914  Trey Simpson              =  -1.93      134  |   -1.56 3055 |   -0.36 2097 |   -9.83 2527 |  Kennesaw St.
2915  Aleksa Ristic             =  -1.93      142  |   -0.77 2498 |   -1.16 2838 |  -11.62 2664 |  Belmont
2916  Dywane Chess              =  -1.94      263  |   -0.96 2654 |   -0.98 2703 |   -6.85 2251 |  Marist
2917  Jamias Ferere             =  -1.94      169  |   +0.70  952 |   -2.64 3275 |  -17.34 2988 |  Gardner-Webb
2918  Cam Estevez               =  -1.94      214  |   -1.78 3134 |   -0.16 1858 |  -27.11 3223 |  Wagner
2919  Darrae Goodwin            =  -1.94      314  |   -1.40 2963 |   -0.54 2289 |  -16.47 2946 |  UIW
2920  Jael Martin               =  -1.95      214  |   -0.96 2657 |   -0.98 2711 |   -8.64 2419 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Assane Mbaye              =  -1.95      123  |   -1.72 3116 |   -0.23 1954 |  -25.03 3189 |  Florida A&M
2922  DaJohn Craig              =  -1.96      126  |   -1.25 2870 |   -0.71 2447 |  -15.39 2894 |  Coastal Carolina
2923  Tafara Gapare             =  -1.96      276  |   -2.08 3209 |   +0.12 1521 |  -15.82 2911 |  Coppin St.
2924  Jalen Griffith            =  -1.96      160  |   -1.18 2833 |   -0.78 2522 |  -19.73 3065 |  Eastern Wash.
2925  Eddie Placer              =  -1.96      219  |   -0.43 2168 |   -1.53 3065 |  -10.99 2627 |  North Florida
2926  Jeremy Nyakundi           =  -1.97      104  |   -1.53 3027 |   -0.44 2169 |  -35.13 3275 |  Ark.-Pine Bluff
2927  KJ Tenner                 =  -1.97      344  |   -0.48 2229 |   -1.50 3049 |   -7.34 2301 |  UTSA
2928  Will Shortt               =  -1.98      160  |   -1.00 2687 |   -0.98 2704 |  -14.24 2842 |  Northern Ky.
2929  Kingston McKoy            =  -1.98      242  |   -1.45 2995 |   -0.53 2266 |   -9.61 2503 |  Colgate
2930  Luke Soden                =  -1.98      272  |   +0.00 1680 |   -1.99 3207 |  -13.85 2817 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Guzman Vasilic            =  -1.99      196  |   -0.23 1958 |   -1.75 3145 |  -15.96 2917 |  Cal Poly
2932  Phillip Tillman           =  -1.99      334  |   -1.49 3011 |   -0.50 2236 |  -19.24 3053 |  ULM
2933  Kevin McCarthy            =  -2.00      186  |   -0.17 1869 |   -1.83 3169 |  -14.38 2851 |  Army West Point
2934  Jamil Miller              =  -2.00      279  |   -1.40 2964 |   -0.60 2358 |  -16.30 2941 |  Eastern Wash.
2935  Riley Fox                 =  -2.00      325  |   -1.47 3006 |   -0.54 2279 |   -9.22 2464 |  Yale
2936  Cole Edelen               =  -2.01      126  |   -1.86 3170 |   -0.15 1849 |   -7.00 2269 |  Fairfield
2937  Anthony Igiede            =  -2.01      349  |   -0.05 1737 |   -1.96 3202 |   -8.60 2416 |  Southern Miss.
2938  Mason Porter-Brown        =  -2.02      165  |   -1.32 2919 |   -0.70 2435 |   -8.02 2366 |  Fla. Atlantic
2939  Nasir Washington          =  -2.02       90  |   -1.17 2818 |   -0.86 2587 |  -30.27 3249 |  Rider
2940  Xavier Abreu              =  -2.02      182  |   -0.17 1883 |   -1.85 3174 |   -6.88 2256 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Truman Byrne              =  -2.03      191  |   -0.58 2328 |   -1.45 3019 |  -18.29 3024 |  Lipscomb
2942  Jaylen Cross              =  -2.03      266  |   -0.96 2658 |   -1.07 2775 |   -9.60 2502 |  Coastal Carolina
2943  Maleek Arington           =  -2.03      162  |   -0.98 2671 |   -1.06 2769 |   +0.06 1587 |  Seattle U
2944  Jeromy Davis              =  -2.03      232  |   -0.70 2442 |   -1.34 2953 |   -7.68 2339 |  Ga. Southern
2945  Yoro Diallo               =  -2.04       83  |   -1.59 3073 |   -0.44 2177 |  -10.49 2583 |  Notre Dame
2946  Keith Richard             =  -2.04      260  |   -1.46 3004 |   -0.57 2322 |   -9.69 2509 |  Morgan St.
2947  Miles Webb                =  -2.04      230  |   -0.86 2561 |   -1.18 2850 |  -10.65 2591 |  USC Upstate
2948  Trey Perry                =  -2.05      287  |   -1.63 3086 |   -0.42 2148 |  -10.32 2571 |  Coastal Carolina
2949  Coen Collier              =  -2.05      154  |   -1.88 3173 |   -0.17 1876 |  -12.47 2734 |  USC Upstate
2950  Dylan Veillette           =  -2.05       85  |   -0.82 2529 |   -1.24 2894 |  -17.66 2995 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Angel Montas Jr.          =  -2.06      273  |   -0.61 2363 |   -1.44 3015 |   -8.98 2449 |  Toledo
2952  Caleb Middleton           =  -2.06      146  |   -0.15 1844 |   -1.91 3190 |  -15.26 2890 |  Coastal Carolina
2953  Dyllan Thompson           =  -2.06      137  |   +0.13 1561 |   -2.19 3234 |  -18.44 3030 |  Weber St.
2954  Maxime Carrio             =  -2.07       91  |   -1.29 2898 |   -0.78 2523 |  -21.46 3114 |  East Texas A&M
2955  Max Ortega                =  -2.07       85  |   -1.41 2969 |   -0.67 2417 |  -26.92 3219 |  Loyola Maryland
2956  Jamie Phillips Jr.        =  -2.08      280  |   +0.38 1270 |   -2.46 3270 |  -15.00 2879 |  Jacksonville
2957  Emil Skytta               =  -2.08      142  |   -1.79 3138 |   -0.29 2009 |  -12.98 2768 |  Portland St.
2958  Zine Eddine Bedri         =  -2.08      135  |   -0.37 2111 |   -1.71 3135 |   -6.74 2236 |  San Jose St.
2959  Justin McCarter           =  -2.08      147  |   -0.62 2365 |   -1.46 3027 |  -16.99 2971 |  Eastern Ky.
2960  Rocco Lamuno              =  -2.08      321  |   -1.28 2894 |   -0.80 2548 |  -13.72 2812 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Sean Blake                =  -2.08      251  |   -2.09 3211 |   +0.00 1664 |  -10.98 2622 |  Ball St.
2962  Miles Newton              =  -2.10       85  |   -1.36 2945 |   -0.74 2490 |  -15.02 2880 |  Northeastern
2963  Jordan Wright             =  -2.10      101  |   -1.91 3184 |   -0.19 1910 |  -12.63 2744 |  Eastern Mich.
2964  Zavier Fitch              =  -2.10      167  |   -0.88 2577 |   -1.22 2879 |  -15.53 2897 |  UNC Greensboro
2965  Jalen Carruth             =  -2.10       87  |   +0.02 1668 |   -2.12 3224 |  -17.33 2986 |  Alabama A&M
2966  Bryce James               =  -2.10       75  |   +0.10 1586 |   -2.21 3237 |   -3.44 1934 |  Arizona
2967  Deandre Jones             =  -2.10      147  |   -1.61 3078 |   -0.49 2227 |  -18.59 3035 |  Cleveland St.
2968  Alfred Worrell Jr.        =  -2.10      295  |   -1.18 2832 |   -0.92 2661 |  -10.31 2570 |  Morgan St.
2969  Deshawn Jean-Charles      =  -2.12      156  |   -1.12 2795 |   -0.99 2715 |  -19.52 3062 |  LIU
2970  Jalen StClair             =  -2.12      131  |   -1.64 3091 |   -0.48 2217 |  -10.70 2597 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Rayzhon Bergersen         =  -2.12      144  |   -1.53 3028 |   -0.59 2340 |   -2.85 1874 |  Boise St.
2972  Bobby Gardner             =  -2.12      293  |   -1.39 2959 |   -0.74 2487 |  -22.23 3139 |  UMES
2973  Kaleb Myers               =  -2.13       96  |   -1.63 3085 |   -0.50 2240 |  -21.17 3108 |  New Hampshire
2974  Josh Baldwin              =  -2.13      202  |   -0.69 2430 |   -1.44 3013 |  -14.10 2835 |  William & Mary
2975  Jasteven Walker           =  -2.13       95  |   -1.02 2700 |   -1.11 2809 |  -29.69 3245 |  Alabama St.
2976  Jaiden Feroah             =  -2.13      286  |   -1.36 2947 |   -0.77 2509 |  -15.77 2907 |  Southern Utah
2977  Baasil Saunders           =  -2.13      229  |   -2.22 3228 |   +0.09 1566 |  -18.00 3012 |  Coppin St.
2978  Roderick Williams Jr      =  -2.13      123  |   -0.82 2531 |   -1.31 2937 |  -11.96 2692 |  South Alabama
2979  Adam Boyd                 =  -2.13      183  |   -1.19 2838 |   -0.94 2678 |   -8.38 2391 |  Louisiana Tech
2980  Keziah Ekissi             =  -2.13      234  |   -0.95 2648 |   -1.18 2849 |   -7.63 2334 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Abdullah Amzil            =  -2.13      140  |   -1.64 3089 |   -0.50 2234 |  -20.57 3094 |  Loyola Maryland
2982  Fazl Oshodi               =  -2.14      162  |   -1.14 2812 |   -0.99 2718 |   -6.63 2228 |  Marshall
2983  Andrej Acimovic           =  -2.14      195  |   -0.85 2556 |   -1.28 2923 |  -12.69 2748 |  Missouri St.
2984  Daquan Davis              =  -2.14      379  |   -1.50 3012 |   -0.65 2395 |  -14.60 2865 |  LIU
2985  Gio Sanford               =  -2.15      197  |   -2.03 3200 |   -0.12 1823 |  -17.24 2984 |  Southeastern La.
2986  Chris Arias               =  -2.15      251  |   -0.41 2153 |   -1.74 3143 |  -10.19 2557 |  Wofford
2987  Tayeshawn Cunningham-Pemb =  -2.16      220  |   -1.25 2872 |   -0.90 2637 |  -10.42 2576 |  Quinnipiac
2988  Olavi Suutela             =  -2.16      112  |   -0.60 2349 |   -1.56 3080 |  -15.36 2891 |  UC San Diego
2989  Ahmad Torrence            =  -2.16      113  |   -1.67 3102 |   -0.50 2239 |  -23.26 3162 |  Norfolk St.
2990  Hussain Williams          =  -2.17      170  |   -1.51 3020 |   -0.66 2402 |  -17.67 2997 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Jayden Mott               =  -2.18      145  |   -1.53 3029 |   -0.65 2396 |  -15.51 2896 |  Central Conn. St.
2992  Mike Williams             =  -2.18      280  |   -2.17 3224 |   -0.01 1670 |  -23.49 3164 |  Jackson St.
2993  Shay Stephens             =  -2.18      230  |   -0.89 2582 |   -1.29 2932 |  -13.70 2811 |  Western Ill.
2994  Jordan Muller             =  -2.18      297  |   -0.22 1943 |   -1.96 3203 |   -5.97 2177 |  California Baptist
2995  Dom Clay                  =  -2.18      177  |   -2.23 3230 |   +0.05 1620 |  -14.45 2855 |  Lindenwood
2996  Kyrell Shaw               =  -2.19      105  |   -0.87 2572 |   -1.31 2939 |  -22.41 3141 |  Morehead St.
2997  Jamyron Keller            =  -2.19      206  |   -1.47 3007 |   -0.72 2461 |  -13.00 2772 |  Louisiana
2998  Will Gerdes               =  -2.19      124  |   -1.06 2743 |   -1.13 2824 |  -18.68 3038 |  UNI
2999  Julien Smith              =  -2.20      100  |   -3.01 3282 |   +0.81  747 |  -18.93 3046 |  Mount St. Mary's
3000  Myles Parker              =  -2.20      152  |   -2.08 3207 |   -0.13 1829 |  -10.76 2600 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Isaiah Coleman            =  -2.21      189  |   +0.07 1614 |   -2.28 3249 |  -10.58 2587 |  UTSA
3002  Josiah Dunham             =  -2.21      177  |   -1.35 2940 |   -0.85 2585 |  -16.71 2962 |  Southern Ind.
3003  Campbell Blogg            =  -2.21       89  |   -2.64 3267 |   +0.43 1133 |  -24.48 3182 |  Northern Colo.
3004  Alan Gballou              =  -2.21       77  |   -1.20 2844 |   -1.01 2729 |  -28.48 3234 |  Eastern Wash.
3005  Jaylen Wharton            =  -2.21      127  |   -1.04 2714 |   -1.18 2847 |  -30.11 3247 |  Prairie View
3006  Tanner Cuff               =  -2.21      176  |   -1.17 2825 |   -1.04 2756 |   -4.99 2093 |  Hawaii
3007  Ty Bevins                 =  -2.22      303  |   -0.30 2032 |   -1.92 3193 |  -17.71 2999 |  Rider
3008  Manning Shareef           =  -2.22      167  |   -1.09 2766 |   -1.13 2822 |  -16.02 2921 |  Northern Colo.
3009  Raysean Johnson           =  -2.22      142  |   -1.55 3044 |   -0.66 2410 |  -18.66 3037 |  FDU
3010  Nathan Amoran             =  -2.22      223  |   -1.76 3129 |   -0.46 2195 |  -14.90 2876 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Christian Jones           =  -2.22      370  |   -0.83 2538 |   -1.39 2984 |   -4.54 2050 |  UMass Lowell
3012  Latif Diouf               =  -2.22      207  |   -0.50 2257 |   -1.72 3136 |   -8.22 2380 |  Kent St.
3013  Christian Thompson        =  -2.22      100  |   -1.69 3109 |   -0.53 2273 |  -19.25 3056 |  Missouri St.
3014  Dionte Neal               =  -2.23      269  |   -0.64 2394 |   -1.58 3089 |  -12.00 2696 |  UNC Greensboro
3015  Tyler Ringgold            =  -2.23      280  |   -0.15 1847 |   -2.08 3221 |   -4.31 2030 |  Tulane
3016  Semaj Carter              =  -2.23      100  |   -1.34 2933 |   -0.89 2624 |  -25.57 3196 |  Montana
3017  Brett Wright              =  -2.23      191  |   -0.39 2122 |   -1.85 3173 |  -13.05 2777 |  Long Beach St.
3018  Andrew Crawford           =  -2.23      209  |   -1.35 2941 |   -0.88 2612 |  -14.54 2861 |  Northern Colo.
3019  Kam Wylie                 =  -2.23      144  |   -1.28 2896 |   -0.95 2686 |  -23.24 3161 |  Rider
3020  Alex Montes               =  -2.24      104  |   -1.30 2906 |   -0.94 2676 |  -24.60 3185 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Brock Scholl              =  -2.25       97  |   -1.39 2960 |   -0.86 2595 |  -25.53 3195 |  Omaha
3022  Jacob Daniels             =  -2.25      282  |   -0.53 2291 |   -1.72 3138 |   -9.39 2483 |  Wofford
3023  Mike Loughnane            =  -2.25      354  |   -0.78 2503 |   -1.47 3035 |   -6.54 2225 |  Northeastern
3024  Trevor Hennig             =  -2.26      199  |   -0.98 2673 |   -1.28 2916 |   -7.04 2271 |  ETSU
3025  D'Andre Harrison          =  -2.26      180  |   -1.19 2836 |   -1.06 2774 |  -20.24 3086 |  Loyola Maryland
3026  Jaden Smith               =  -2.26      145  |   -1.90 3182 |   -0.35 2092 |  -17.13 2976 |  Ball St.
3027  Seth Hubbard              =  -2.26      295  |   -0.92 2613 |   -1.34 2957 |  -13.44 2796 |  Hampton
3028  Fontaine Williams, Jr.    =  -2.27      261  |   -1.03 2707 |   -1.24 2893 |  -17.78 3004 |  Southeast Mo. St.
3029  Khalil Williams           =  -2.27      245  |   -1.38 2954 |   -0.89 2628 |  -13.89 2820 |  Le Moyne
3030  Jayden Moore              =  -2.27      194  |   -1.88 3174 |   -0.39 2123 |  -10.74 2599 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Anthony Breland           =  -2.28      159  |   -1.06 2742 |   -1.22 2881 |  -18.93 3045 |  Southern Utah
3032  Kevin Stubblefield Jr     =  -2.28      204  |   -2.08 3208 |   -0.20 1922 |  -12.58 2740 |  Missouri St.
3033  Camden Thompson           =  -2.28      212  |   -0.73 2465 |   -1.55 3076 |  -22.58 3146 |  Oakland
3034  Davis Bynum               =  -2.28      149  |   -1.69 3110 |   -0.59 2338 |  -26.29 3209 |  Prairie View
3035  Ty Francis                =  -2.28      271  |   -2.52 3259 |   +0.24 1382 |  -13.34 2791 |  Le Moyne
3036  Emmett Marquardt          =  -2.29      260  |   -1.56 3053 |   -0.72 2468 |  -17.25 2985 |  Eastern Wash.
3037  Marsai Mason              =  -2.29      211  |   -2.48 3257 |   +0.19 1437 |  -13.82 2816 |  Lindenwood
3038  Jaylin Payne              =  -2.29       96  |   -1.28 2897 |   -1.01 2726 |  -12.84 2757 |  FIU
3039  Ken Walker                =  -2.29      129  |   -0.87 2564 |   -1.42 3004 |  -17.00 2972 |  Saint Peter's
3040  Jack Sullivan             =  -2.30      259  |   -1.03 2709 |   -1.27 2908 |  -11.68 2673 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Brady Loughlin            =  -2.30      291  |   -1.44 2989 |   -0.86 2594 |   -6.45 2220 |  Brown
3042  Brendan Johnson           =  -2.31      343  |   -1.83 3158 |   -0.48 2215 |  -16.57 2951 |  Coppin St.
3043  De'Undrae Perteete        =  -2.31      159  |   -1.51 3017 |   -0.80 2545 |  -14.59 2864 |  UC Riverside
3044  Kelcy Phipps              =  -2.31      238  |   -1.17 2819 |   -1.15 2832 |  -12.16 2706 |  UNC Asheville
3045  Marko Markovic            =  -2.32       95  |   -1.91 3183 |   -0.41 2139 |  -25.64 3198 |  East Texas A&M
3046  Nassim Mashhour           =  -2.33      380  |   -0.10 1808 |   -2.22 3240 |  -20.00 3076 |  Oakland
3047  Thomas Duchamp            =  -2.33      206  |   -1.71 3115 |   -0.62 2373 |  -16.20 2937 |  East Texas A&M
3048  Keith McKnight            =  -2.33      293  |   -0.91 2598 |   -1.43 3005 |   -9.85 2530 |  Quinnipiac
3049  Terrence Hampton Jr.      =  -2.34      138  |   -1.26 2883 |   -1.07 2777 |  -26.17 3207 |  Alabama St.
3050  Petar Ivancic             =  -2.34      118  |   -1.73 3120 |   -0.61 2365 |  -10.14 2554 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Dante Kearse              =  -2.34      195  |   -0.20 1920 |   -2.14 3230 |  -16.54 2950 |  Queens (NC)
3052  Sayed Sayed               =  -2.34      142  |   -2.65 3269 |   +0.31 1285 |  -24.58 3184 |  Texas Southern
3053  Favour Aire               =  -2.35       96  |   -1.75 3124 |   -0.59 2343 |  -29.53 3242 |  Coppin St.
3054  Titas Sargiunas           =  -2.35      284  |   -1.12 2786 |   -1.23 2890 |  -12.93 2763 |  Lipscomb
3055  Jess Esso Essis           =  -2.35      213  |   -1.89 3175 |   -0.47 2199 |  -15.97 2918 |  Cal Poly
3056  Jaxson Whitaker           =  -2.36      294  |   +0.05 1642 |   -2.41 3264 |  -12.18 2707 |  Central Mich.
3057  Ryan Archey               =  -2.37      150  |   -1.32 2920 |   -1.05 2764 |  -19.02 3049 |  N.C. Central
3058  Luke Kearney              =  -2.38      146  |   -0.46 2212 |   -1.92 3194 |  -16.66 2957 |  Portland St.
3059  Tybo Bailey               =  -2.39      196  |   -1.24 2862 |   -1.14 2830 |  -16.71 2963 |  Southeastern La.
3060  Kameron Tinsley           =  -2.39      289  |   -0.70 2448 |   -1.69 3130 |   -5.91 2171 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Kendall Blue              =  -2.40      171  |   -0.64 2392 |   -1.76 3147 |   -7.89 2351 |  St. Thomas (MN)
3062  Kyle Morgan               =  -2.40      191  |   -0.91 2606 |   -1.49 3046 |  -14.82 2874 |  Winthrop
3063  Saxby Sunderland          =  -2.41      195  |   -1.21 2848 |   -1.20 2865 |  -27.89 3231 |  Alcorn
3064  Augustine Ekwe            =  -2.41      334  |   -1.60 3075 |   -0.81 2554 |  -13.94 2827 |  Weber St.
3065  Sean Van Dorn Jr.         =  -2.41      105  |   -0.20 1919 |   -2.21 3238 |  -35.82 3277 |  Southern U.
3066  JJ Starling               =  -2.41      248  |   -1.50 3014 |   -0.91 2650 |   -8.86 2437 |  Buffalo
3067  Tre Norman                =  -2.42      295  |   -0.61 2359 |   -1.81 3164 |  -18.00 3011 |  Milwaukee
3068  DeAndre Williams          =  -2.43      354  |   -0.83 2536 |   -1.60 3099 |  -10.84 2610 |  Maine
3069  Daniel Johnson            =  -2.43      230  |   -1.05 2734 |   -1.38 2982 |  -19.88 3071 |  Bethune-Cookman
3070  Aris Rodriguez            =  -2.43      177  |   -1.72 3118 |   -0.71 2450 |  -18.13 3018 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  John Roland               =  -2.43      106  |   -0.98 2677 |   -1.45 3020 |  -23.16 3157 |  William & Mary
3072  Jovan Ristic              =  -2.44      249  |   -1.74 3121 |   -0.69 2433 |  -14.45 2854 |  UMBC
3073  Kobe Edwards              =  -2.44       93  |   -0.91 2605 |   -1.53 3063 |  -18.50 3033 |  Col. of Charleston
3074  Arman Madi                =  -2.45      106  |   -1.80 3147 |   -0.65 2393 |  -22.22 3138 |  Sacramento St.
3075  Justin Jones              =  -2.45      231  |   -2.26 3234 |   -0.19 1904 |  -20.08 3081 |  Norfolk St.
3076  John St. Germain III      =  -2.45      131  |   -2.26 3233 |   -0.19 1914 |  -20.54 3092 |  Holy Cross
3077  Kenneth Chime             =  -2.47      207  |   -0.52 2277 |   -1.94 3199 |  -16.49 2948 |  West Ga.
3078  Jonas Zilinskas           =  -2.47      126  |   -0.73 2467 |   -1.74 3142 |  -14.20 2839 |  California Baptist
3079  Ethan Blackmon            =  -2.47       98  |   -1.67 3104 |   -0.80 2546 |  -18.32 3026 |  Louisiana Tech
3080  B.J. Davis-Ray            =  -2.47      342  |   -1.66 3100 |   -0.81 2556 |   -8.32 2387 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Devon Malcolm             =  -2.48      140  |   -3.27 3286 |   +0.79  765 |  -14.96 2878 |  UC Riverside
3082  Elijah Mitchell           =  -2.48      254  |   -1.56 3046 |   -0.93 2666 |  -23.50 3165 |  Prairie View
3083  Chol Machot               =  -2.48      125  |   -1.64 3088 |   -0.84 2576 |   -6.78 2242 |  Georgetown
3084  Sean Griffin              =  -2.49      120  |   -1.75 3125 |   -0.73 2483 |  -21.31 3111 |  Navy
3085  Paul McMillan IV          =  -2.49      213  |   -0.94 2624 |   -1.55 3077 |  -22.80 3152 |  Alabama St.
3086  Christian Valarezo        =  -2.49      131  |   -0.47 2226 |   -2.02 3209 |  -19.25 3054 |  West Florida
3087  Ayden Carter              =  -2.49      224  |   -0.36 2101 |   -2.13 3229 |  -18.83 3043 |  Detroit Mercy
3088  Elijah Hernandez          =  -2.49      125  |   -1.83 3156 |   -0.67 2414 |  -41.30 3289 |  Ark.-Pine Bluff
3089  Royal Blue Smith          =  -2.49      122  |   -0.62 2364 |   -1.88 3182 |  -10.46 2580 |  Arkansas St.
3090  Justyn Fernandez          =  -2.51      243  |   -1.54 3037 |   -0.97 2698 |   -5.59 2145 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Quron Elliott             =  -2.51      249  |   -0.13 1828 |   -2.38 3263 |   -9.90 2538 |  Manhattan
3092  Jordan Pennick            =  -2.51      282  |   -1.36 2944 |   -1.15 2835 |  -10.88 2615 |  Navy
3093  Jackson Seastrunk         =  -2.51      116  |   -0.72 2456 |   -1.79 3156 |  -18.37 3028 |  Bradley
3094  Deven Bates               =  -2.51       93  |   -1.24 2859 |   -1.27 2911 |  -18.94 3048 |  Louisiana Tech
3095  J.C. Riley Jr.            =  -2.51       79  |   -0.46 2209 |   -2.05 3219 |  -31.74 3258 |  Norfolk St.
3096  Chase Dawson              =  -2.52      282  |   -0.42 2157 |   -2.10 3223 |  -13.21 2783 |  Morehead St.
3097  Pearse McGuinn            =  -2.52      106  |   -0.25 1970 |   -2.27 3246 |  -25.75 3200 |  Stonehill
3098  Cortez Graham-Howard      =  -2.52      122  |   -1.16 2816 |   -1.36 2970 |  -26.60 3214 |  North Ala.
3099  Josiah Coleman            =  -2.53      289  |   -3.63 3294 |   +1.10  537 |   -9.82 2525 |  New Hampshire
3100  Shelton Henton            =  -2.54      171  |   -0.97 2662 |   -1.57 3086 |  -11.46 2653 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Cam Amboree               =  -2.54      131  |   -0.93 2622 |   -1.61 3104 |  -32.44 3263 |  Southern U.
3102  Jayden Kelsey             =  -2.54      168  |   -1.30 2910 |   -1.24 2895 |  -12.47 2735 |  Binghamton
3103  Jo Van Buggenhout         =  -2.55       92  |   -1.53 3035 |   -1.02 2734 |  -21.64 3123 |  Sacred Heart
3104  Rontavious Blackshear     =  -2.55      109  |   -1.50 3015 |   -1.05 2766 |  -21.61 3121 |  Niagara
3105  JJ Kelly                  =  -2.55      272  |   -1.17 2826 |   -1.38 2981 |  -10.82 2606 |  UTSA
3106  Justin Hinds              =  -2.56      144  |   -0.97 2665 |   -1.59 3096 |  -11.60 2663 |  Air Force
3107  Joshua DeCady             =  -2.57      260  |   -1.21 2845 |   -1.36 2973 |  -12.45 2732 |  Hofstra
3108  Aaron Powell              =  -2.57      198  |   -2.31 3240 |   -0.26 1975 |  -16.57 2952 |  Weber St.
3109  Michael Collins           =  -2.57      180  |   -0.62 2368 |   -1.95 3201 |   -7.29 2294 |  Lamar University
3110  Roman Miller              =  -2.57       77  |   -0.90 2594 |   -1.67 3122 |  -37.64 3283 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Jacoi Hutchinson          =  -2.57      280  |   -1.41 2970 |   -1.16 2839 |  -11.56 2660 |  Troy
3112  Rocco Awad                =  -2.58      212  |   -2.64 3266 |   +0.05 1612 |  -18.82 3041 |  NJIT
3113  Jozohn Price              =  -2.59      104  |   -0.78 2499 |   -1.81 3163 |  -27.72 3230 |  N.C. Central
3114  Tanner Vogel              =  -2.59      220  |   -0.17 1877 |   -2.42 3266 |  -24.17 3177 |  Eastern Ill.
3115  Papa Kounta               =  -2.59       87  |   -1.07 2755 |   -1.52 3058 |  -22.51 3144 |  UAlbany
3116  Tyrell Bowles             =  -2.59      238  |   -2.50 3258 |   -0.10 1802 |  -17.12 2975 |  LIU
3117  Jakai Sanders             =  -2.60      209  |   -1.76 3131 |   -0.83 2569 |  -18.57 3034 |  Monmouth
3118  Trenton Walters           =  -2.60       94  |   -1.80 3142 |   -0.81 2549 |  -26.79 3218 |  Niagara
3119  Alphonzo Billups III      =  -2.60      323  |   -1.11 2778 |   -1.50 3047 |   -6.91 2258 |  Longwood
3120  Cham Okey                 =  -2.60      213  |   -1.20 2842 |   -1.40 2992 |  -16.61 2955 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Shaedon Simpson           =  -2.61      104  |   -1.49 3009 |   -1.12 2819 |  -21.92 3128 |  Saint Peter's
3122  Victor Vanderstraeten     =  -2.62      379  |   -1.24 2860 |   -1.38 2979 |  -14.36 2850 |  NJIT
3123  Cornelius Robinson Jr.    =  -2.62      183  |   -1.66 3098 |   -0.97 2694 |  -19.44 3059 |  Hampton
3124  Andrew Austin             =  -2.63       98  |   -1.80 3148 |   -0.82 2564 |  -29.29 3238 |  Eastern Ill.
3125  Nick Jones                =  -2.63      190  |   -0.95 2640 |   -1.68 3127 |  -18.30 3025 |  LSU New Orleans
3126  Tayshaun Wells            =  -2.63      194  |   -1.43 2985 |   -1.21 2870 |  -19.25 3055 |  Gardner-Webb
3127  Chandler Davis            =  -2.64      150  |   -1.91 3188 |   -0.72 2470 |  -25.68 3199 |  Florida A&M
3128  Ibrahima Traore           =  -2.64      229  |   -2.28 3238 |   -0.36 2098 |  -12.00 2694 |  Morgan St.
3129  DJ Davis                  =  -2.64      172  |   -1.14 2810 |   -1.50 3051 |  -27.17 3224 |  Jackson St.
3130  Kieran Mullen             =  -2.64      149  |   -2.00 3197 |   -0.64 2388 |  -11.03 2633 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Makoi Mabor Makoi         =  -2.66      224  |   -1.54 3042 |   -1.11 2812 |  -16.24 2939 |  Mercer
3132  Gideon Ekukwai            =  -2.67      170  |   -1.03 2704 |   -1.64 3112 |   -9.86 2531 |  Delaware St.
3133  Nigel Thomas              =  -2.69      126  |   -1.46 3002 |   -1.22 2883 |  -35.28 3276 |  Alcorn
3134  Victor Ezeh               =  -2.71      228  |   -1.84 3164 |   -0.86 2598 |  -24.05 3174 |  UMES
3135  Jhace Johnson             =  -2.71      196  |   -1.69 3107 |   -1.02 2744 |  -14.10 2834 |  Central Conn. St.
3136  Derrian Ford              =  -2.72      263  |   -0.37 2116 |   -2.34 3259 |   -8.95 2447 |  Temple
3137  Trent Edwards             =  -2.72      284  |   -2.74 3275 |   +0.03 1639 |  -11.90 2686 |  Morgan St.
3138  Warren Marshall IV        =  -2.73      260  |   -1.05 2736 |   -1.67 3126 |  -21.53 3117 |  Oakland
3139  Aaron Davis               =  -2.73      177  |   -2.17 3222 |   -0.57 2312 |  -19.22 3052 |  Hampton
3140  Ewan Steele               =  -2.74      128  |   -2.13 3219 |   -0.60 2362 |  -25.37 3194 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Antonio Baker Jr.         =  -2.74       96  |   -0.70 2439 |   -2.04 3216 |  -37.48 3280 |  Florida A&M
3142  Dramane Camara            =  -2.74      214  |   -0.95 2641 |   -1.80 3157 |  -20.58 3095 |  Norfolk St.
3143  Aaron Hall                =  -2.75       93  |   -2.08 3210 |   -0.66 2409 |  -37.57 3281 |  Southern U.
3144  Daniel Ntambwe            =  -2.76      185  |   -1.80 3146 |   -0.95 2688 |  -20.06 3080 |  Eastern Ill.
3145  Langston Reynolds         =  -2.76      254  |   -1.85 3169 |   -0.90 2639 |  -13.64 2809 |  Northern Colo.
3146  Isaiah Griffin            =  -2.76      287  |   -1.41 2973 |   -1.35 2963 |  -23.01 3155 |  UMES
3147  Geon Hutchins             =  -2.77      180  |   -1.89 3176 |   -0.88 2619 |  -16.49 2947 |  UNI
3148  Devin Dinkins             =  -2.77      124  |   -1.67 3105 |   -1.10 2801 |  -14.51 2860 |  Delaware
3149  Kedrick Osby              =  -2.77      219  |   -1.76 3127 |   -1.02 2738 |  -17.87 3007 |  LSU New Orleans
3150  Anton Safin               =  -2.79       86  |   -1.35 2939 |   -1.43 3012 |  -23.21 3160 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Jude Haigh                =  -2.80      142  |   -1.33 2922 |   -1.47 3034 |  -22.63 3148 |  Holy Cross
3152  Elijah Elliott            =  -2.81      218  |   -1.24 2863 |   -1.56 3081 |  -15.18 2888 |  North Florida
3153  Noah Limol                =  -2.82      117  |   -2.00 3198 |   -0.82 2560 |  -20.05 3079 |  Mount St. Mary's
3154  Ta'Zir Smith              =  -2.82      250  |   -2.32 3242 |   -0.51 2248 |  -17.79 3005 |  Robert Morris
3155  London Maiden             =  -2.83      215  |   -2.21 3227 |   -0.61 2367 |  -20.98 3105 |  Detroit Mercy
3156  Tayvion Tangiora          =  -2.83       96  |   -1.64 3094 |   -1.18 2855 |  -26.54 3212 |  Morehead St.
3157  Sebastien Emenalo         =  -2.83      156  |   -1.70 3111 |   -1.13 2826 |  -24.14 3176 |  Loyola Maryland
3158  Carlos Lopez              =  -2.83       76  |   -0.90 2595 |   -1.93 3197 |  -30.32 3250 |  Hofstra
3159  Jordan Lowery             =  -2.85      173  |   -1.11 2780 |   -1.74 3144 |  -20.78 3100 |  Cleveland St.
3160  Nate Fouts                =  -2.86      279  |   -1.59 3072 |   -1.27 2910 |  -15.92 2915 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Caden Hawkins             =  -2.87       82  |   -1.04 2723 |   -1.83 3168 |  -20.67 3099 |  Southern Ill.
3162  Jason Kimbrough Jr.       =  -2.87      286  |   -0.59 2339 |   -2.28 3247 |  -21.57 3119 |  Texas Southern
3163  JR Bartelus               =  -2.88      180  |   -2.61 3263 |   -0.27 1989 |  -19.39 3058 |  North Florida
3164  Devin Booker              =  -2.89      239  |   -1.23 2851 |   -1.66 3119 |  -12.64 2746 |  La Salle
3165  Godswill Erheriene        =  -2.89      296  |   -0.97 2660 |   -1.93 3195 |  -18.83 3042 |  UIW
3166  Devon Arlington           =  -2.90      227  |   -2.43 3253 |   -0.48 2212 |  -16.23 2938 |  Stonehill
3167  Chris Eagan               =  -2.91       80  |   -1.53 3032 |   -1.38 2980 |  -26.92 3220 |  American
3168  Khayri Dunn               =  -2.92      193  |   -0.64 2387 |   -2.28 3248 |  -17.15 2979 |  UNC Asheville
3169  Mark Butler               =  -2.92      309  |   -1.26 2876 |   -1.66 3118 |  -20.38 3089 |  Rider
3170  Sadiku Ibine Ayo          =  -2.92      180  |   -1.25 2871 |   -1.67 3125 |  -11.97 2693 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Denver Anglin             =  -2.93      311  |   -0.71 2453 |   -2.21 3239 |   -8.28 2384 |  Merrimack
3172  Keenan Garner             =  -2.94      307  |   -0.57 2317 |   -2.37 3262 |  -12.84 2756 |  Central Mich.
3173  Tyler Spratt              =  -2.94      258  |   -1.54 3038 |   -1.40 2990 |  -20.56 3093 |  Detroit Mercy
3174  Daveyon Lydner            =  -2.94      116  |   -1.53 3033 |   -1.41 2997 |  -26.61 3215 |  Coppin St.
3175  Drey Carter               =  -2.95      178  |   -0.19 1896 |   -2.76 3280 |  -22.08 3134 |  North Ala.
3176  Tai Hamilton              =  -2.96      102  |   -1.75 3123 |   -1.21 2876 |  -27.23 3225 |  Winthrop
3177  Jah-Mel Bruce             =  -2.97      184  |   -1.44 2991 |   -1.53 3064 |  -20.34 3088 |  Nicholls
3178  Bahsil Laster             =  -2.98      327  |   -1.56 3050 |   -1.41 2999 |  -18.19 3020 |  Norfolk St.
3179  Ace Valentine             =  -2.98      214  |   -1.06 2746 |   -1.92 3191 |  -21.59 3120 |  Robert Morris
3180  Jaden Ellis               =  -2.98      132  |   -1.46 2999 |   -1.52 3059 |  -18.69 3039 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  James Dyson-Merwe         =  -3.01       89  |   -1.45 2993 |   -1.56 3078 |  -24.37 3181 |  Evansville
3182  Steven Huan               =  -3.01       81  |   -2.45 3255 |   -0.56 2304 |  -33.14 3268 |  UMBC
3183  Xavier Istomin-Monroe     =  -3.01      148  |   -0.99 2680 |   -2.03 3212 |  -28.71 3236 |  Detroit Mercy
3184  Tymias Williams           =  -3.02      314  |   -1.66 3097 |   -1.36 2971 |  -26.19 3208 |  Mississippi Val.
3185  Kahlil Singleton          =  -3.02      264  |   -1.59 3066 |   -1.43 3009 |  -16.65 2956 |  LSU New Orleans
3186  Cole Farrell              =  -3.02      211  |   -1.95 3194 |   -1.06 2773 |  -16.09 2925 |  Niagara
3187  Jayme Mitchell Jr.        =  -3.03      153  |   -2.74 3274 |   -0.29 2004 |  -22.16 3137 |  Hampton
3188  Kaden Rickard             =  -3.03      141  |   -1.40 2962 |   -1.64 3108 |   -9.87 2532 |  Kennesaw St.
3189  AJ Dent                   =  -3.04      308  |   -2.67 3270 |   -0.37 2107 |  -14.91 2877 |  Nicholls
3190  Anthony Arrington, Jr.    =  -3.05      263  |   -1.34 2932 |   -1.71 3133 |  -13.11 2781 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Christian Richardson      =  -3.05      147  |   -1.26 2874 |   -1.79 3155 |  -38.68 3285 |  Alcorn
3192  Kehlin Farooq             =  -3.07      240  |   -0.29 2024 |   -2.78 3283 |  -23.98 3170 |  Texas Southern
3193  Khalil Badru              =  -3.08      203  |   -0.38 2119 |   -2.70 3277 |  -14.39 2852 |  Vermont
3194  Matt Anglo                =  -3.08      132  |   -0.98 2679 |   -2.10 3222 |  -34.26 3272 |  Mississippi Val.
3195  Willie Foster             =  -3.09      223  |   -1.61 3081 |   -1.48 3037 |  -16.11 2930 |  Northern Ky.
3196  Deraje Agbaosi            =  -3.10      269  |   -2.56 3261 |   -0.54 2278 |  -16.82 2964 |  Mercyhurst
3197  Jermaine Coleman          =  -3.10      114  |   -1.82 3154 |   -1.28 2926 |  -25.15 3190 |  Youngstown St.
3198  Justin Page               =  -3.12      167  |   -0.67 2417 |   -2.45 3269 |  -32.16 3260 |  Southern U.
3199  Teon Tindal               =  -3.12      127  |   -1.14 2802 |   -1.98 3206 |  -20.91 3104 |  South Carolina St.
3200  Rob Diaz III              =  -3.13      293  |   -1.17 2821 |   -1.96 3204 |  -13.32 2789 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Armari Carraway           =  -3.15      139  |   -1.17 2823 |   -1.98 3205 |  -27.07 3222 |  Chicago St.
3202  Devin Ceaser              =  -3.15      210  |   -2.71 3272 |   -0.45 2181 |  -17.21 2981 |  UMBC
3203  Devin Davenport           =  -3.17      133  |   -1.89 3179 |   -1.28 2918 |  -33.04 3267 |  Eastern Ill.
3204  Khalil Farmer             =  -3.19      330  |   -1.31 2917 |   -1.88 3183 |  -19.96 3075 |  Rider
3205  Dorian McMillian          =  -3.20      310  |   -2.92 3280 |   -0.27 1995 |  -24.04 3173 |  Jackson St.
3206  Geoff Sprouse             =  -3.20      294  |   -1.94 3191 |   -1.26 2906 |  -15.94 2916 |  Mercyhurst
3207  Lance Stone               =  -3.20      222  |   -1.51 3018 |   -1.69 3131 |  -22.27 3140 |  Detroit Mercy
3208  Mike James                =  -3.22      169  |   -1.42 2976 |   -1.80 3158 |  -29.58 3244 |  Alabama St.
3209  Gabe Pickens              =  -3.22      107  |   -1.30 2908 |   -1.92 3192 |  -26.14 3205 |  New Mexico St.
3210  Caleb Williams            =  -3.23      226  |   -1.10 2777 |   -2.13 3226 |  -20.04 3078 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Luke Mayberry             =  -3.23      138  |   -2.38 3248 |   -0.86 2589 |  -22.91 3154 |  Navy
3212  Cahmai Crosby             =  -3.24      228  |   -2.03 3202 |   -1.21 2875 |  -19.76 3066 |  Omaha
3213  Nathan Ojukwu             =  -3.24      130  |   -0.92 2608 |   -2.33 3256 |  -26.02 3203 |  Northwestern St.
3214  Jinwoo Kim                =  -3.26      303  |   -1.57 3060 |   -1.68 3128 |  -14.64 2868 |  Navy
3215  Mario Tatum, Jr.          =  -3.26      344  |   -1.43 2986 |   -1.83 3170 |  -15.70 2903 |  NJIT
3216  Taj Bryant                =  -3.28      200  |   -3.32 3288 |   +0.04 1626 |  -31.25 3253 |  Wagner
3217  DeAndre Craig             =  -3.28      306  |   -0.52 2273 |   -2.76 3281 |  -10.35 2572 |  Purdue Fort Wayne
3218  Chris Fields Jr.          =  -3.31      385  |   -0.95 2636 |   -2.37 3261 |  -21.94 3130 |  Oakland
3219  Chas Lewless              =  -3.35      220  |   -1.95 3193 |   -1.40 2988 |  -18.03 3014 |  West Ga.
3220  John Kelly                =  -3.36      234  |   -2.34 3244 |   -1.02 2737 |  -20.64 3098 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Kaden Stuckey             =  -3.36      139  |   -1.30 2905 |   -2.06 3220 |  -29.00 3237 |  Le Moyne
3222  Ben Kalonji               =  -3.38      221  |   -2.62 3264 |   -0.75 2500 |  -21.93 3129 |  Chicago St.
3223  Danny Stephens            =  -3.38      226  |   -2.35 3245 |   -1.03 2747 |  -15.89 2913 |  Western Ill.
3224  Michael Wilson Jr.        =  -3.41      378  |   -1.92 3190 |   -1.49 3045 |  -14.76 2870 |  Canisius
3225  Tristen Wilson            =  -3.41      308  |   -2.64 3268 |   -0.77 2511 |  -15.37 2892 |  Holy Cross
3226  Juaquin Dixon             =  -3.42      150  |   -2.27 3236 |   -1.15 2833 |  -24.03 3172 |  West Ga.
3227  Darrion Sutton            =  -3.43      190  |   -1.12 2792 |   -2.30 3252 |  -25.29 3193 |  Southeast Mo. St.
3228  Clarence Massamba         =  -3.43      208  |   -1.56 3047 |   -1.87 3179 |  -10.05 2549 |  UC Davis
3229  Calvin Sirmans            =  -3.43      248  |   -1.23 2854 |   -2.20 3236 |  -32.56 3264 |  Alcorn
3230  Jordan Skyers             =  -3.44      348  |   -1.63 3087 |   -1.82 3166 |  -18.61 3036 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Rex Stirling              =  -3.45      117  |   -1.79 3141 |   -1.66 3117 |  -33.29 3269 |  Jacksonville
3232  Nicholas McLean           =  -3.47      178  |   -1.34 2934 |   -2.13 3228 |  -20.24 3087 |  Queens (NC)
3233  Zach Kraft                =  -3.48      244  |   -1.23 2855 |   -2.24 3243 |  -11.85 2683 |  North Dakota
3234  Andre Pasha               =  -3.48      298  |   -2.41 3251 |   -1.08 2782 |  -14.78 2871 |  Bryant
3235  Jalen Brown               =  -3.49      188  |   -2.03 3201 |   -1.47 3031 |  -21.82 3125 |  Montana
3236  Jacen Holloway            =  -3.51      332  |   -2.71 3273 |   -0.79 2536 |   -9.78 2519 |  Army West Point
3237  Josh Powell               =  -3.52      148  |   -1.79 3136 |   -1.73 3141 |  -36.78 3278 |  Alcorn
3238  Eddie Cooke III           =  -3.55      203  |   -3.49 3292 |   -0.06 1738 |  -22.50 3143 |  Robert Morris
3239  Tajae Jones               =  -3.56      148  |   -2.67 3271 |   -0.89 2622 |  -37.16 3279 |  Wagner
3240  LeBron Thomas             =  -3.58       89  |   -2.04 3203 |   -1.55 3073 |  -31.42 3256 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Nikk Williams             =  -3.58      175  |   -3.15 3283 |   -0.43 2168 |  -32.14 3259 |  Jackson St.
3242  Juok Riak                 =  -3.62      132  |   -1.31 2915 |   -2.31 3253 |  -29.44 3239 |  Southern Utah
3243  Deondrea Lindsey          =  -3.62      178  |   -2.55 3260 |   -1.07 2779 |  -18.42 3029 |  Tennessee St.
3244  Grant Whitaker            =  -3.64      132  |   -1.05 2733 |   -2.59 3273 |  -28.28 3232 |  Bellarmine
3245  James Jones               =  -3.66      194  |   -2.24 3231 |   -1.42 3000 |  -17.78 3003 |  Central Conn. St.
3246  Malek Robinson            =  -3.66      296  |   -2.11 3213 |   -1.55 3075 |  -19.48 3061 |  Chicago St.
3247  Tory James Jr.            =  -3.67      204  |   -1.80 3143 |   -1.87 3180 |  -31.24 3252 |  Mississippi Val.
3248  Trenton Ruth              =  -3.69      234  |   -2.12 3217 |   -1.57 3083 |  -19.29 3057 |  Stonehill
3249  Jahmari Hamilton-Brown    =  -3.70      157  |   -2.15 3221 |   -1.55 3072 |  -46.01 3292 |  Ark.-Pine Bluff
3250  Braylon Johnson           =  -3.70      194  |   -1.29 2901 |   -2.41 3265 |  -41.49 3290 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Brandon Weston            =  -3.71      217  |   -1.57 3059 |   -2.14 3231 |  -17.17 2980 |  Southern Miss.
3252  Braylhan Thomas           =  -3.72      177  |   -2.15 3220 |   -1.57 3084 |  -34.54 3273 |  Alcorn
3253  Davius Loury              =  -3.72      156  |   -2.63 3265 |   -1.09 2791 |  -29.52 3241 |  Chicago St.
3254  Jackson Skipper           =  -3.73      165  |   -1.70 3112 |   -2.03 3213 |  -24.89 3187 |  Gardner-Webb
3255  Aidan Richard             =  -3.73      320  |   -3.30 3287 |   -0.43 2163 |  -15.79 2908 |  Holy Cross
3256  Ries Naugle               =  -3.74      309  |   -2.23 3229 |   -1.51 3055 |  -12.42 2726 |  USC Upstate
3257  Flash Burton              =  -3.76      276  |   -2.34 3243 |   -1.42 3001 |  -17.69 2998 |  UMBC
3258  Everett Barnes            =  -3.81      144  |   -2.38 3249 |   -1.43 3008 |  -30.02 3246 |  Loyola Maryland
3259  Kean Webb                 =  -3.81      160  |   -2.04 3205 |   -1.76 3151 |  -23.70 3168 |  UAlbany
3260  Karris Bilal              =  -3.84      357  |   -2.39 3250 |   -1.45 3017 |  -21.85 3127 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Rayvon Griffith           =  -3.85      194  |   -0.28 2001 |   -3.58 3294 |  -21.57 3118 |  Cleveland St.
3262  Killian Gribben           =  -3.88      170  |   -2.44 3254 |   -1.44 3014 |  -23.83 3169 |  Maine
3263  Jesse Mcintosh            =  -3.90      163  |   -0.45 2193 |   -3.46 3293 |  -24.37 3180 |  William & Mary
3264  Alvin Cole                =  -3.90      220  |   -2.97 3281 |   -0.93 2671 |  -29.44 3240 |  UMES
3265  Ralph Martino Jr.         =  -3.94      151  |   -2.31 3241 |   -1.63 3106 |  -31.54 3257 |  Florida A&M
3266  MACALEAB.RICH             =  -4.02      140  |   -2.27 3235 |   -1.76 3149 |  -46.58 3294 |  Ark.-Pine Bluff
3267  Ben Pearce                =  -4.05      324  |   -2.19 3225 |   -1.86 3178 |  -13.59 2806 |  Manhattan
3268  Jahseem Felton            =  -4.07      136  |   -1.84 3160 |   -2.23 3241 |  -40.96 3288 |  Alcorn
3269  Daniel Dormu              =  -4.09      190  |   -1.85 3165 |   -2.24 3244 |  -33.48 3270 |  Southern U.
3270  Carter Berg-McLean        =  -4.12      236  |   -2.17 3223 |   -1.94 3200 |  -22.73 3150 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3271  Josh Pratt                =  -4.14      236  |   -2.24 3232 |   -1.90 3188 |   -8.47 2399 |  Columbia
3272  Vince Buzelis             =  -4.16      330  |   -1.86 3171 |   -2.30 3251 |  -11.08 2638 |  South Dakota
3273  Jaden Miller              =  -4.16      172  |   -0.91 2600 |   -3.25 3292 |  -33.58 3271 |  Eastern Ill.
3274  Jai’chaunn Hayes          =  -4.23      297  |   -1.99 3196 |   -2.24 3242 |  -39.99 3287 |  Ark.-Pine Bluff
3275  Drew McKenna              =  -4.30      236  |   -3.26 3285 |   -1.04 2753 |  -17.66 2996 |  New Hampshire
3276  Trey Thomas               =  -4.30      254  |   -2.11 3214 |   -2.19 3233 |  -32.32 3261 |  Alcorn
3277  Treven Raymon             =  -4.31      162  |   -2.59 3262 |   -1.72 3137 |  -21.99 3131 |  South Carolina St.
3278  Pavle Stosic              =  -4.32      140  |   -1.54 3039 |   -2.78 3284 |  -30.36 3251 |  FDU
3279  Bryce Baker               =  -4.33      359  |   -1.10 2771 |   -3.23 3291 |  -22.13 3136 |  Rider
3280  Gabriel Martinez          =  -4.36      264  |   -1.89 3178 |   -2.47 3271 |  -31.30 3254 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3281  Preist Ryan               =  -4.42      360  |   -2.80 3277 |   -1.62 3105 |  -16.69 2959 |  Canisius
3282  CJ Smith                  =  -4.43      282  |   -1.81 3149 |   -2.62 3274 |  -39.72 3286 |  Ark.-Pine Bluff
3283  Micah Bell                =  -4.51      209  |   -2.47 3256 |   -2.04 3215 |  -31.40 3255 |  Prairie View
3284  Patrick O'Brien           =  -4.58      194  |   -3.74 3295 |   -0.84 2574 |  -26.02 3204 |  Bucknell
3285  Marqueas Bell             =  -4.63      217  |   -1.79 3140 |   -2.84 3287 |  -25.87 3202 |  Southeast Mo. St.
3286  Dayjaun Anderson          =  -4.69      398  |   -1.49 3010 |   -3.19 3290 |  -22.11 3135 |  ULM
3287  Clinton Efinda            =  -4.70      366  |   -1.84 3162 |   -2.87 3288 |  -16.93 2968 |  Canisius
3288  Saadiq Moore              =  -4.84      215  |   -2.82 3279 |   -2.03 3211 |  -32.78 3266 |  UMES
3289  Jaden Kempson             =  -4.87      287  |   -3.40 3291 |   -1.47 3033 |  -26.60 3213 |  Florida A&M
3290  Markus Blackwell          =  -4.92      111  |   -3.33 3289 |   -1.59 3095 |  -46.03 3293 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3291  Ma'Kye Taylor             =  -5.02      222  |   -3.34 3290 |   -1.69 3129 |  -37.59 3282 |  Alcorn
3292  Daisean Williford         =  -5.10      268  |   -2.37 3247 |   -2.73 3278 |  -27.67 3228 |  Florida A&M
3293  Jalen Tatum               =  -5.15      405  |   -3.25 3284 |   -1.90 3187 |  -38.05 3284 |  Ark.-Pine Bluff
3294  Kalli Johnson             =  -5.46      243  |   -2.36 3246 |   -3.10 3289 |  -43.94 3291 |  Ark.-Pine Bluff
3295  Creed Williamson          =  -7.39      323  |   -3.53 3293 |   -3.86 3295 |  -48.03 3295 |  Ark.-Pine Bluff
```
