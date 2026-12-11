# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-09. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 09 Wednesday, 1699 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 75+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 70.0 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.85      316  |   +3.26   24 |   +3.59    5 |  +31.29   14 |  Vanderbilt
   2  Quinn Ellis               =  +6.55      372  |   +3.53   14 |   +3.02   15 |  +24.95   76 |  St. John's (NY)
   3  Dedan Thomas Jr.          =  +6.21      341  |   +3.60   12 |   +2.60   34 |  +26.97   50 |  Houston
   4  Andrej Stojakovic         =  +6.16      304  |   +5.42    1 |   +0.74  798 |  +30.69   20 |  Illinois
   5  Quentin Coleman           =  +5.81      273  |   +4.43    2 |   +1.38  337 |  +29.60   25 |  Illinois
   6  Motiejus Krivas           =  +5.73      295  |   +3.32   20 |   +2.41   52 |  +22.21  135 |  Arizona
   7  Austin Goosby             =  +5.47      275  |   +1.62  341 |   +3.85    2 |  +31.27   16 |  Texas
   8  Brady Koehler             =  +5.36      347  |   +3.97    4 |   +1.39  334 |  +18.73  234 |  Notre Dame
   9  Pryce Sandfort            =  +5.30      316  |   +4.24    3 |   +1.07  524 |  +22.54  129 |  Nebraska
  10  Tounde Yessoufou          =  +5.26      289  |   +1.70  300 |   +3.55    6 |  +26.32   58 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Joseph Tugler             =  +5.17      284  |   +3.10   26 |   +2.07   90 |  +26.45   56 |  Houston
  12  Tre Singleton             =  +5.16      269  |   +1.91  221 |   +3.25   10 |  +22.00  140 |  Iowa St.
  13  Tre White                 =  +5.15      290  |   +2.35  111 |   +2.80   25 |  +22.71  123 |  Kansas
  14  Jaeden Mustaf             =  +5.08      288  |   +2.21  143 |   +2.86   23 |  +27.50   42 |  Indiana
  15  Asim Djulovic             =  +5.00      279  |   +3.71    8 |   +1.29  383 |  +19.84  200 |  Butler
  16  Cayden Boozer             =  +4.96      232  |   +1.93  215 |   +3.03   14 |  +23.42  106 |  Duke
  17  Eric Dailey Jr.           =  +4.95      290  |   +2.51   90 |   +2.44   49 |  +24.91   78 |  UCLA
  18  Zavier Zens               =  +4.95      244  |   +3.31   22 |   +1.64  223 |  +30.48   22 |  Illinois
  19  Thijs De Ridder           =  +4.90      303  |   +3.01   30 |   +1.89  139 |  +24.36   87 |  Virginia
  20  Brayden Shorter           =  +4.89      271  |   +2.29  128 |   +2.60   35 |  +28.37   33 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Dallin Hall               =  +4.85      334  |   +3.70    9 |   +1.15  474 |  +25.77   64 |  Utah St.
  22  Darren Harris             =  +4.83      293  |   +3.92    5 |   +0.91  641 |  +26.52   55 |  Indiana
  23  Tyran Stokes              =  +4.83      224  |   +1.93  213 |   +2.90   21 |  +24.98   75 |  Kansas
  24  Donovan Dent              =  +4.80      354  |   +2.22  141 |   +2.58   36 |  +22.53  130 |  LSU
  25  Caleb Holt                =  +4.78      327  |   +2.74   55 |   +2.04   98 |  +18.50  247 |  Arizona
  26  Mason Falslev             =  +4.74      321  |   +3.41   17 |   +1.34  359 |  +26.16   60 |  Utah St.
  27  Ace Glass III             =  +4.74      245  |   +2.79   45 |   +1.95  123 |  +31.32   13 |  Vanderbilt
  28  Narcisse Ngoy             =  +4.71      144  |   +1.36  468 |   +3.35    8 |  +31.76   10 |  Auburn
  29  Urban Klavzar             =  +4.70      237  |   +2.80   42 |   +1.90  132 |  +21.25  155 |  Florida
  30  Jeremy Dent-Smith         =  +4.70      299  |   +3.61   11 |   +1.09  509 |  +15.80  364 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Sebastian Williams-Adams  =  +4.68      243  |   +2.79   44 |   +1.89  138 |  +31.28   15 |  Vanderbilt
  32  Shelton Henderson         =  +4.67      327  |   +1.01  688 |   +3.66    3 |  +26.17   59 |  Miami (FL)
  33  Jaylen Petty              =  +4.66      279  |   +2.22  142 |   +2.44   48 |  +24.51   85 |  UCLA
  34  Simon Majok               =  +4.64      156  |   +1.64  332 |   +3.00   16 |  +28.72   28 |  Nevada
  35  Amari Allen               =  +4.61      310  |   +2.58   79 |   +2.03   99 |  +10.93  657 |  Alabama
  36  David Punch               =  +4.58      277  |   +2.71   58 |   +1.88  141 |  +27.86   38 |  Texas
  37  Toni Bryant               =  +4.57      266  |   +2.20  146 |   +2.38   58 |  +26.84   51 |  Missouri
  38  Peter Bandelj             =  +4.53      237  |   +1.63  338 |   +2.90   20 |  +20.72  169 |  Nevada
  39  Ben Henshall              =  +4.49      223  |   +2.30  123 |   +2.19   70 |  +25.06   74 |  Ole Miss
  40  J.P. Estrella             =  +4.49      311  |   +3.42   16 |   +1.07  523 |  +11.68  610 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Adrien Stevens            =  +4.43      288  |   +2.58   78 |   +1.85  147 |  +21.72  148 |  Marquette
  42  Tomislav Ivisic           =  +4.43      242  |   +3.24   25 |   +1.19  448 |  +30.71   19 |  Illinois
  43  Lincoln Williams          =  +4.39      157  |   +3.36   18 |   +1.03  554 |  +33.59    7 |  Illinois
  44  Michael Ruzic             =  +4.37      235  |   +2.44   98 |   +1.93  125 |  +28.31   35 |  LSU
  45  Jacob Walker              =  +4.32      273  |   +2.89   37 |   +1.43  304 |  +21.82  146 |  Oklahoma St.
  46  Dovydas Butka             =  +4.31      302  |   +2.14  159 |   +2.17   73 |  +15.19  399 |  Boise St.
  47  Alijah Arenas             =  +4.31      371  |   +1.98  199 |   +2.32   62 |  +17.45  298 |  Southern California
  48  Isaac Asuma               =  +4.29      306  |   +2.23  138 |   +2.06   91 |  +16.00  356 |  Minnesota
  49  Ethan Brown               =  +4.26      290  |   +2.74   56 |   +1.53  255 |  +27.60   40 |  Illinois
  50  Royce Parham              =  +4.26      302  |   +2.55   82 |   +1.71  191 |  +21.38  153 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Josh Clark                =  +4.26      150  |   +2.68   62 |   +1.58  240 |  +32.17    9 |  Marquette
  52  Collin Chandler           =  +4.24      268  |   +3.66   10 |   +0.57  973 |  +19.37  216 |  BYU
  53  Cruz Davis                =  +4.22      307  |   +0.85  812 |   +3.37    7 |  +22.68  125 |  Texas Tech
  54  Adam Clark                =  +4.20      292  |   +1.85  237 |   +2.36   59 |  +20.65  173 |  Ole Miss
  55  Jermaine O'Neal Jr.       =  +4.19      143  |   +2.47   93 |   +1.72  189 |  +35.85    4 |  SMU
  56  Jalen Shelley             =  +4.19      246  |   +2.75   53 |   +1.44  298 |  +22.57  128 |  Texas A&M
  57  Kael Combs                =  +4.17      161  |   +2.53   88 |   +1.64  217 |  +26.36   57 |  Iowa
  58  Sam Lewis                 =  +4.14      305  |   +1.82  251 |   +2.32   63 |  +22.15  136 |  Virginia
  59  Kashie Natt               =  +4.11      272  |   +2.75   51 |   +1.36  348 |  +21.00  163 |  Oklahoma St.
  60  Layden Blocker            =  +4.11      278  |   +1.07  637 |   +3.04   13 |  +20.29  187 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Vincent Iwuchukwu         =  +4.10      245  |   +3.91    6 |   +0.20 1395 |  +21.41  152 |  Georgetown
  62  Moustapha Thiam           =  +4.10      229  |   +2.59   75 |   +1.51  264 |  +15.21  398 |  Michigan
  63  Jeremy Fears Jr.          =  +4.10      292  |   +1.91  222 |   +2.19   69 |  +17.14  316 |  Michigan St.
  64  Kevair Kennedy            =  +4.10      359  |   +2.90   36 |   +1.20  434 |  +17.23  311 |  Wake Forest
  65  Luka Bogavac              =  +4.09      147  |   +2.33  114 |   +1.76  175 |  +29.01   27 |  Oklahoma St.
  66  Juke Harris               =  +4.09      250  |   +1.13  598 |   +2.96   17 |  +17.61  294 |  Tennessee
  67  Jake Hall                 =  +4.08      254  |   +2.03  186 |   +2.05   95 |  +17.03  323 |  New Mexico
  68  Joe Philon III            =  +4.05      201  |   +2.04  185 |   +2.01  108 |  +28.49   30 |  UCLA
  69  Damarion Dennis           =  +4.04      183  |   +1.12  604 |   +2.91   18 |  +29.99   23 |  Texas Tech
  70  Cale Jacobsen             =  +4.00      274  |   +1.23  534 |   +2.77   28 |  +20.12  190 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Chandler Bing             =  +3.99      256  |   +2.68   63 |   +1.31  374 |  +28.33   34 |  Vanderbilt
  72  Solomon Callaghan         =  +3.98      302  |   +2.74   54 |   +1.24  412 |  +25.59   66 |  Utah St.
  73  Bryce Lindsay             =  +3.98      261  |   +2.79   43 |   +1.18  449 |  +24.23   90 |  Indiana
  74  Brent Bland               =  +3.97      178  |   +2.45   97 |   +1.53  258 |  +30.69   21 |  Miami (FL)
  75  Mercy Miller              =  +3.97      308  |   +3.01   31 |   +0.96  598 |  +24.05   93 |  Houston
  76  Martin Somerville         =  +3.96      202  |   +2.26  132 |   +1.70  193 |  +23.14  112 |  West Virginia
  77  Thomas Dowd               =  +3.94      228  |   +0.78  870 |   +3.16   11 |  +20.01  194 |  Auburn
  78  Caleb Gaskins             =  +3.93      231  |   +1.40  444 |   +2.53   39 |  +31.57   11 |  Miami (FL)
  79  Jacob Cofie               =  +3.93      252  |   +1.12  600 |   +2.80   24 |  +20.94  164 |  Southern California
  80  Jayden Ross               =  +3.92      261  |   +1.74  289 |   +2.18   72 |  +19.01  224 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Matas Vokietaitis         =  +3.87      263  |   +1.15  584 |   +2.72   29 |  +27.39   44 |  Texas
  82  Thomas Haugh              =  +3.86      316  |   +2.90   35 |   +0.96  602 |  +14.07  457 |  Florida
  83  Chase Foster              =  +3.86      310  |   +2.59   77 |   +1.27  395 |  +16.09  354 |  Pittsburgh
  84  Robert Fields             =  +3.85      267  |   +2.30  122 |   +1.54  249 |  +22.80  120 |  Texas St.
  85  Berke Buyuktuncel         =  +3.83      250  |   +2.75   52 |   +1.08  511 |  +27.19   48 |  Vanderbilt
  86  Brandon Williams          =  +3.83      174  |   +2.13  161 |   +1.70  192 |  +32.66    8 |  UCLA
  87  Keanu Dawes               =  +3.83      216  |   +2.01  197 |   +1.82  152 |  +23.48  105 |  Kansas
  88  Miles Sadler              =  +3.82      275  |   +2.42  103 |   +1.41  318 |  +18.38  251 |  West Virginia
  89  Trey Kaufman-Renn         =  +3.82      261  |   +0.94  745 |   +2.88   22 |  +21.11  158 |  Kansas
  90  Sananda Fru               =  +3.82      254  |   +0.50 1125 |   +3.32    9 |  +22.83  119 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  David Iweze               =  +3.81      103  |   +2.35  110 |   +1.47  284 |  +35.83    5 |  Cincinnati
  92  Tae Simmons               =  +3.81      206  |   +2.70   59 |   +1.11  492 |  +20.37  185 |  San Diego St.
  93  Jason Rivera-Torres       =  +3.79      217  |   +1.38  457 |   +2.41   53 |  +21.07  162 |  High Point
  94  Mason Williams            =  +3.78      241  |   +1.90  225 |   +1.88  140 |  +18.64  239 |  Seattle U
  95  Jalil Bethea              =  +3.77      205  |   +2.04  183 |   +1.73  185 |  +19.68  207 |  Pittsburgh
  96  Jordan Scott              =  +3.75      240  |   +1.82  249 |   +1.93  127 |  +16.29  350 |  Michigan St.
  97  Elijah Perryman           =  +3.75      167  |   +2.54   83 |   +1.21  430 |  +24.87   79 |  Cincinnati
  98  Damon Wilkinson           =  +3.73      177  |   +1.82  255 |   +1.92  130 |  +25.31   70 |  Nebraska
  99  Damarius Owens            =  +3.71      168  |   +1.54  377 |   +2.17   74 |  +28.40   31 |  Marquette
 100  Sam Alexis                =  +3.69      177  |   +2.33  117 |   +1.37  345 |  +27.93   36 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Trevin Jirak              =  +3.69      147  |   +3.09   27 |   +0.60  940 |  +27.41   43 |  Iowa
 102  Abdi Bashir Jr.           =  +3.69      252  |   +2.42  102 |   +1.27  396 |  +25.16   72 |  LSU
 103  Ivan Kharchenkov          =  +3.68      323  |   +2.23  136 |   +1.45  294 |  +14.74  417 |  Arizona
 104  Hampton Sanders           =  +3.68      218  |   +2.76   49 |   +0.92  635 |  +16.57  339 |  Columbia
 105  Patrick Ngongba           =  +3.67      275  |   +1.55  366 |   +2.12   81 |  +18.05  269 |  Duke
 106  Nikos Chitikoudis         =  +3.67      182  |   +1.01  687 |   +2.67   30 |  +22.88  116 |  Xavier
 107  Isaiah Johnson            =  +3.67      282  |   +1.80  262 |   +1.87  143 |  +23.93   98 |  Texas
 108  Ryder Frost               =  +3.65      160  |   +1.81  260 |   +1.84  149 |  +30.94   17 |  George Washington
 109  Tamin Lipsey              =  +3.64      269  |   -0.36 2085 |   +4.01    1 |  +19.80  202 |  Iowa St.
 110  Na'jai Hines              =  +3.64      212  |   +2.60   74 |   +1.04  549 |  +21.13  157 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  John Mobley Jr.           =  +3.62      322  |   +2.61   71 |   +1.01  565 |  +12.75  529 |  Ohio St.
 112  Javan Buchanan            =  +3.62      188  |   +1.56  363 |   +2.06   92 |  +22.69  124 |  West Virginia
 113  Braylon Mullins           =  +3.61      240  |   +2.61   73 |   +1.00  574 |  +18.84  230 |  UConn
 114  Cooper Koch               =  +3.61      223  |   +2.19  147 |   +1.41  312 |  +20.92  165 |  Iowa
 115  Jamichael Stillwell       =  +3.60      180  |   +1.04  660 |   +2.56   37 |  +25.31   69 |  Texas Tech
 116  Mo Dioubate               =  +3.58      248  |   +1.91  218 |   +1.67  202 |  +23.24  108 |  LSU
 117  Mihailo Petrovic          =  +3.57      194  |   +1.12  603 |   +2.44   46 |  +19.00  225 |  Seton Hall
 118  Blake Barkley             =  +3.55      213  |   +2.18  150 |   +1.37  347 |  +19.94  198 |  Grand Canyon
 119  Warren Keel               =  +3.54      223  |   +2.33  115 |   +1.21  428 |   +7.93  869 |  Radford
 120  Seth Trimble              =  +3.54      245  |   +1.91  219 |   +1.63  224 |  +11.23  633 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Adonis Ratliff            =  +3.52      206  |   +1.75  286 |   +1.77  168 |  +24.03   94 |  Southern California
 122  Paul Djobet               =  +3.51      320  |   +2.30  126 |   +1.21  422 |  +20.69  170 |  Texas St.
 123  Nasir Meyer               =  +3.51      265  |   +1.51  390 |   +2.00  109 |  +18.26  260 |  Wyoming
 124  Dra Gibbs-Lawhorn         =  +3.50      242  |   +1.30  501 |   +2.20   68 |  +22.95  115 |  Texas Tech
 125  Robert Wright III         =  +3.48      191  |   +3.28   23 |   +0.21 1385 |  +20.01  195 |  BYU
 126  Kellen Pickett            =  +3.47      283  |   +2.28  129 |   +1.19  440 |  +14.68  421 |  Wright St.
 127  Zak Smrekar               =  +3.47      332  |   +2.27  131 |   +1.20  439 |  +16.63  335 |  Boston College
 128  Brandon Benjamin          =  +3.45      221  |   +1.06  644 |   +2.39   57 |  +22.06  138 |  Boston College
 129  DJ Hall                   =  +3.45      303  |   +2.61   72 |   +0.84  711 |  +20.42  180 |  Texas St.
 130  Chance Mallory            =  +3.45      313  |   +2.88   39 |   +0.57  980 |  +20.39  183 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Johann Grünloh            =  +3.45      333  |   +1.22  541 |   +2.23   66 |  +20.02  193 |  Virginia
 132  Leroy Blyden Jr.          =  +3.45      290  |   +0.98  710 |   +2.47   44 |  +19.10  221 |  Kansas
 133  Kur Teng                  =  +3.44      155  |   +2.68   61 |   +0.76  781 |  +24.23   91 |  Michigan St.
 134  Baba Oladotun             =  +3.44      192  |   +1.35  470 |   +2.08   88 |  +14.80  416 |  Maryland
 135  Quentin Jones             =  +3.43      320  |   +2.37  107 |   +1.06  533 |  +13.88  469 |  Saint Louis
 136  Brian Carter Jr.          =  +3.43      228  |   +1.65  323 |   +1.78  164 |   +8.80  813 |  William & Mary
 137  Sonny Wilson              =  +3.43      358  |   +2.88   38 |   +0.54 1008 |  +14.09  451 |  South Fla.
 138  Davi Remagen              =  +3.42      256  |   +2.10  168 |   +1.32  366 |  +11.23  635 |  UT Martin
 139  Ben Hammond               =  +3.41      272  |   +2.30  124 |   +1.11  488 |  +15.00  412 |  Virginia Tech
 140  Keyshawn Hall             =  +3.41      345  |   +2.24  135 |   +1.17  463 |  +20.66  172 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jamichael Davis           =  +3.41      179  |   +2.80   41 |   +0.61  932 |  +17.68  291 |  Rutgers
 142  Baye Ndongo               =  +3.40      326  |   +1.75  285 |   +1.65  216 |  +14.37  441 |  Pittsburgh
 143  Alex Condon               =  +3.38      286  |   +1.84  243 |   +1.55  248 |  +14.35  442 |  Florida
 144  Corey Hadnot II           =  +3.35      189  |   +1.33  493 |   +2.02  102 |  +27.89   37 |  Houston
 145  Dame Sarr                 =  +3.33      273  |   +1.30  506 |   +2.04   97 |  +17.42  302 |  Duke
 146  Chase McCarty             =  +3.33      181  |   +0.87  803 |   +2.47   43 |  +24.71   82 |  Houston
 147  Amadou Seini              =  +3.33      137  |   +1.24  529 |   +2.09   86 |  +26.56   54 |  West Virginia
 148  Jackson Shelstad          =  +3.33      332  |   +1.69  303 |   +1.64  220 |   +9.88  734 |  Louisville
 149  Rodney Rice               =  +3.32      342  |   +1.84  244 |   +1.49  273 |  +17.25  310 |  Southern California
 150  Stefan Vaaks              =  +3.31      259  |   +2.63   68 |   +0.68  857 |  +25.92   62 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Omari Witherspoon         =  +3.31      238  |   +0.64  984 |   +2.67   31 |  +24.69   83 |  George Washington
 152  Jonathan Powell           =  +3.30      392  |   +1.21  550 |   +2.08   87 |  +13.17  506 |  Pittsburgh
 153  DJ Thomas                 =  +3.29      248  |   +0.39 1229 |   +2.90   19 |  +18.74  233 |  TCU
 154  Andrija Jelavic           =  +3.28      241  |   +2.03  191 |   +1.26  404 |  +15.08  406 |  Ohio St.
 155  Acaden Lewis              =  +3.28      360  |   +1.39  446 |   +1.89  137 |  +23.26  107 |  Miami (FL)
 156  William Berg              =  +3.27      255  |   +1.77  282 |   +1.51  266 |  +16.49  341 |  Wichita St.
 157  Arafan Diane              =  +3.27      160  |   +1.28  514 |   +1.99  110 |  +29.76   24 |  Houston
 158  Michael Gray Jr.          =  +3.27      171  |   +1.11  612 |   +2.16   76 |  +18.32  258 |  Wichita St.
 159  Ryan Prather Jr.          =  +3.26      270  |   +1.41  440 |   +1.85  144 |  +18.35  255 |  Iowa St.
 160  Santiago Trouet           =  +3.26      190  |   +1.20  555 |   +2.05   94 |  +24.02   96 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  MJ Collins                =  +3.25      267  |   +1.77  276 |   +1.48  281 |  +17.83  282 |  Cincinnati
 162  Sadiq White Jr.           =  +3.25      228  |   +1.60  347 |   +1.65  215 |  +15.10  404 |  Syracuse
 163  Thierry Darlan            =  +3.25      227  |   +3.09   28 |   +0.16 1452 |  +12.88  520 |  Santa Clara
 164  Jordan Burks              =  +3.24      236  |   +2.77   46 |   +0.46 1083 |  +20.22  189 |  Oklahoma St.
 165  Somto Cyril               =  +3.23      224  |   +0.90  784 |   +2.34   61 |  +27.67   39 |  Miami (FL)
 166  Braden Huff               =  +3.22      281  |   +2.31  121 |   +0.92  633 |  +13.21  501 |  Gonzaga
 167  Justin Ray                =  +3.21      291  |   +3.44   15 |   -0.23 1921 |  +17.08  320 |  Wake Forest
 168  Luke Almodovar            =  +3.21      217  |   +2.64   67 |   +0.57  972 |   +9.36  773 |  Memphis
 169  Flory Bidunga             =  +3.21      279  |   +2.76   48 |   +0.44 1110 |  +10.51  694 |  Louisville
 170  Ethan Roberts             =  +3.21      289  |   +1.22  544 |   +1.99  111 |  +17.11  318 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Daniel Freitag            =  +3.19      253  |   +2.71   57 |   +0.48 1062 |  +20.30  186 |  Oregon St.
 172  Churchill Abass           =  +3.19      141  |   +2.69   60 |   +0.50 1046 |  +18.90  229 |  UCF
 173  Samet Yigitoglu           =  +3.19      218  |   +1.55  367 |   +1.64  221 |  +25.76   65 |  Indiana
 174  Lucas Morillo             =  +3.18       81  |   +1.77  281 |   +1.41  314 |  +44.73    1 |  Illinois
 175  Rylan Griffen             =  +3.17      238  |   +0.38 1238 |   +2.79   27 |  +17.85  279 |  Texas A&M
 176  Elijah Williams           =  +3.16      206  |   +2.29  127 |   +0.87  681 |  +20.49  178 |  Baylor
 177  Jordan Butler             =  +3.16      141  |   +1.49  400 |   +1.67  201 |  +19.32  217 |  Furman
 178  Coen Carr                 =  +3.15      214  |   +1.39  447 |   +1.76  173 |  +17.52  296 |  Michigan St.
 179  Ahmad Nowell              =  +3.15      189  |   +2.76   47 |   +0.39 1168 |  +18.34  256 |  VCU
 180  JJ Andrews                =  +3.15      190  |   +1.94  205 |   +1.21  426 |  +20.54  175 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  JJ Mandaquit              =  +3.14      322  |   +1.36  466 |   +1.78  162 |  +14.52  433 |  Arizona
 182  Tyler Boston              =  +3.14      293  |   +0.07 1578 |   +3.08   12 |  +15.52  380 |  Seattle U
 183  Nojus Indrusaitis         =  +3.14      237  |   +2.17  153 |   +0.97  595 |  +11.75  607 |  California
 184  Trent Pierce              =  +3.14      249  |   +1.83  245 |   +1.31  376 |  +22.03  139 |  Missouri
 185  Oziyah Sellers            =  +3.13      332  |   +1.18  567 |   +1.95  121 |  +15.15  402 |  SMU
 186  Isiah Harwell             =  +3.12      255  |   +2.47   94 |   +0.65  880 |  +14.48  435 |  Gonzaga
 187  Amari Evans               =  +3.12      193  |   +2.63   69 |   +0.49 1059 |  +29.34   26 |  Texas
 188  BJ Davis                  =  +3.12      302  |   +0.98  711 |   +2.14   79 |   +9.98  727 |  Creighton
 189  Armelo Boone              =  +3.11      229  |   +0.64  992 |   +2.47   42 |   +6.63  964 |  Western Ky.
 190  Jesse McCulloch           =  +3.11       90  |   +1.79  265 |   +1.31  372 |  +28.68   29 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Antwone Woolfolk          =  +3.10      186  |   +0.93  752 |   +2.17   75 |  +16.79  332 |  Miami (OH)
 192  Rihards Vavers            =  +3.09      305  |   +2.02  192 |   +1.06  531 |   +8.23  847 |  Memphis
 193  Jaylen Crocker-Johnson    =  +3.09      272  |   +2.54   85 |   +0.55  999 |  +13.71  473 |  Minnesota
 194  Brock Harding             =  +3.08      340  |   +2.19  149 |   +0.90  661 |  +14.47  436 |  TCU
 195  Dante Allen               =  +3.08      306  |   +1.58  355 |   +1.51  267 |  +22.80  121 |  Miami (FL)
 196  Trevan Leonhardt          =  +3.07      189  |   +2.17  154 |   +0.90  650 |  +23.89   99 |  Nebraska
 197  Anthony Robinson II       =  +3.06      229  |   +1.94  206 |   +1.12  485 |  +20.39  182 |  Florida St.
 198  Nikola Kusturica          =  +3.06      295  |   +1.74  287 |   +1.32  371 |  +19.79  204 |  UCLA
 199  Braedan Lue               =  +3.06      155  |   +1.07  639 |   +1.99  112 |  +19.60  211 |  Tennessee
 200  Kyler Theophile           =  +3.05      246  |   +1.82  252 |   +1.24  416 |  +12.04  586 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Tyler Tejada              =  +3.05      248  |   +2.22  140 |   +0.83  717 |  +17.75  289 |  Cincinnati
 202  François Wibaut           =  +3.04      175  |   +1.46  411 |   +1.58  238 |  +17.92  274 |  Penn St.
 203  Nick Janowski             =  +3.03      336  |   +1.78  273 |   +1.25  407 |  +15.35  389 |  Davidson
 204  Tristan Reed              =  +3.03      175  |   +1.81  256 |   +1.21  424 |  +17.42  303 |  Mississippi St.
 205  Derek Dixon               =  +3.02      328  |   +1.67  313 |   +1.36  351 |  +14.37  440 |  Arizona
 206  Brandon Bass Jr.          =  +3.02      167  |   +2.34  112 |   +0.68  862 |  +23.76  102 |  Florida St.
 207  Dimp Pernell              =  +3.02      265  |   +1.00  693 |   +2.01  106 |  +22.65  126 |  Texas St.
 208  Isaac Garrett             =  +3.02      250  |   +2.14  160 |   +0.88  675 |  +18.53  245 |  High Point
 209  Lovro Urbiha              =  +3.01      247  |   +1.61  343 |   +1.40  323 |  +22.84  117 |  George Washington
 210  Rowan Brumbaugh           =  +3.01      213  |   +1.43  429 |   +1.58  239 |  +18.01  272 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Preston Edmead            =  +3.00      298  |   +3.36   19 |   -0.36 2063 |  +16.66  334 |  NC State
 212  Chauncey Wiggins          =  +3.00      133  |   +2.16  156 |   +0.84  712 |  +18.78  231 |  Gonzaga
 213  Dylan Mingo               =  +2.99      247  |   +1.33  489 |   +1.67  204 |  +17.91  275 |  Baylor
 214  Tim Ibukunoluwa           =  +2.99      405  |   +2.66   65 |   +0.32 1253 |   +7.62  889 |  Siena
 215  Jayden Leverett           =  +2.98       85  |   +1.16  580 |   +1.82  151 |  +36.81    2 |  Vanderbilt
 216  Joel Foxwell              =  +2.98      335  |   +1.19  565 |   +1.79  158 |  +15.61  376 |  Arizona St.
 217  Gustav Winther            =  +2.97      189  |   +2.10  167 |   +0.87  680 |  +10.52  693 |  Evansville
 218  Colin Porter              =  +2.96      121  |   +2.03  187 |   +0.93  621 |  +26.09   61 |  Marquette
 219  Delrecco Gillespie        =  +2.94      246  |   +1.17  578 |   +1.77  167 |  +21.57  150 |  Houston
 220  Gavin Hightower           =  +2.94      209  |   -0.65 2374 |   +3.59    4 |  +16.00  357 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Dillon Battie             =  +2.94      229  |   +2.42  104 |   +0.52 1026 |  +15.09  405 |  Wichita St.
 222  Tyshawn Archie            =  +2.93      123  |   +1.28  517 |   +1.65  211 |  +34.49    6 |  Texas A&M
 223  Juan Fernández            =  +2.93      229  |   +1.23  535 |   +1.70  194 |  +16.40  343 |  South Carolina
 224  Rodney Brown Jr.          =  +2.92      167  |   +0.90  781 |   +2.02  101 |  +19.67  209 |  Seton Hall
 225  Kimani Hamilton           =  +2.92      250  |   +1.53  379 |   +1.39  330 |  +13.66  476 |  Mississippi St.
 226  Markus Burton             =  +2.92      283  |   +2.08  175 |   +0.84  709 |  +22.33  133 |  Indiana
 227  Seydou Traore             =  +2.91      181  |   +1.32  494 |   +1.59  235 |  +19.60  210 |  West Virginia
 228  Aaron McGee               =  +2.91      244  |   +1.52  386 |   +1.39  331 |  +14.65  427 |  Arkansas St.
 229  Marcus Scurry             =  +2.90      186  |   +2.32  119 |   +0.58  963 |  +13.42  487 |  SFA
 230  Jack Stanton              =  +2.90      230  |   +1.84  242 |   +1.06  534 |   +8.47  833 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Garrett Sundra            =  +2.89      260  |   +1.57  356 |   +1.32  367 |  +11.60  615 |  James Madison
 232  Latrell Davis             =  +2.89      268  |   +2.43  100 |   +0.46 1090 |  +14.11  450 |  San Diego St.
 233  Isaiah Denis              =  +2.87      113  |   +1.47  409 |   +1.40  324 |  +21.31  154 |  North Carolina
 234  Josh Hubbard              =  +2.86      324  |   +1.82  253 |   +1.04  546 |  +11.53  622 |  Mississippi St.
 235  Jakai Newton              =  +2.85      298  |   +0.67  967 |   +2.18   71 |   +6.85  944 |  UMass Lowell
 236  KJ Lewis                  =  +2.85      275  |   +1.25  523 |   +1.60  229 |  +18.47  248 |  Southern California
 237  Aiden Sherrell            =  +2.85      289  |   +1.87  232 |   +0.98  585 |  +23.49  104 |  Indiana
 238  Jason Crowe Jr            =  +2.85      314  |   +1.94  204 |   +0.91  648 |  +19.58  212 |  Missouri
 239  Evan Ipsaro               =  +2.85      210  |   +1.76  283 |   +1.09  506 |  +15.12  403 |  Miami (OH)
 240  Dior Johnson              =  +2.84      328  |   +1.94  208 |   +0.91  647 |   +9.82  736 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Kenny Noland              =  +2.84      136  |   +0.87  798 |   +1.97  114 |  +18.03  270 |  Michigan
 242  Jasper Johnson            =  +2.84      159  |   +1.01  691 |   +1.83  150 |  +15.75  366 |  Oregon
 243  Jeremiah Wilkinson        =  +2.84      194  |   +0.62 1018 |   +2.22   67 |  +21.21  156 |  Arkansas
 244  Lateef Patrick Jr         =  +2.83      283  |   +3.04   29 |   -0.21 1899 |  +11.85  600 |  Fordham
 245  Malik Presley             =  +2.82      133  |   +1.39  448 |   +1.44  301 |  +24.94   77 |  George Mason
 246  Mason Williams            =  +2.81      191  |   +2.11  166 |   +0.70  840 |  +14.67  423 |  Kentucky
 247  Mike McNair, Jr.          =  +2.81      284  |   +2.31  120 |   +0.49 1054 |   +8.32  839 |  Maryland
 248  Benjamin Bill             =  +2.81      273  |   +2.23  137 |   +0.57  974 |  +14.21  448 |  St. Bonaventure
 249  Silas Demary Jr.          =  +2.79      268  |   +1.77  277 |   +1.01  564 |  +15.23  397 |  UConn
 250  Latrell Allmond           =  +2.77      138  |   +1.25  525 |   +1.51  263 |  +25.51   67 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Robert Miller III         =  +2.76      183  |   +1.59  351 |   +1.18  457 |  +25.86   63 |  Miami (FL)
 252  Aidan Mahaney             =  +2.75      184  |   +2.09  171 |   +0.66  877 |  +18.30  259 |  UC Santa Barbara
 253  Isaac Carr                =  +2.75      257  |   +1.26  520 |   +1.49  276 |  +16.13  353 |  Wake Forest
 254  Shaun Arnold              =  +2.74      186  |   +1.08  633 |   +1.67  203 |  +15.02  411 |  Tennessee Tech
 255  Kellen Thames             =  +2.74      229  |   +1.02  679 |   +1.72  188 |  +16.91  328 |  Saint Louis
 256  Connor May                =  +2.73      141  |   +0.86  811 |   +1.87  142 |  +10.82  664 |  Yale
 257  George Kimble III         =  +2.73      165  |   +1.53  380 |   +1.20  433 |  +18.56  242 |  Auburn
 258  Gavin Walsh               =  +2.73      282  |   +2.67   64 |   +0.06 1572 |  +11.68  611 |  UNCW
 259  Ilias Kamardine           =  +2.72      249  |   +0.09 1553 |   +2.63   32 |  +18.76  232 |  Ole Miss
 260  Armoni Zeigler            =  +2.72      341  |   +1.13  599 |   +1.60  230 |  +14.68  422 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Jacobe Coleman            =  +2.70      245  |   +0.69  945 |   +2.02  105 |   +2.39 1337 |  Sam Houston
 262  Daniel Culberson          =  +2.70      123  |   +1.44  420 |   +1.26  403 |  +13.45  485 |  CSUN
 263  Taj DeGourville           =  +2.70      171  |   +1.38  458 |   +1.32  369 |  +20.79  168 |  Nebraska
 264  Tomislav Buljan           =  +2.70      232  |   +2.12  164 |   +0.58  970 |  +10.57  688 |  Maryland
 265  Isaiah West               =  +2.69      209  |   +0.28 1345 |   +2.42   51 |   +9.59  754 |  Belmont
 266  Martin Carrere            =  +2.68      107  |   +1.54  370 |   +1.14  476 |  +31.45   12 |  Virginia
 267  Xaivian Lee               =  +2.68      224  |   +0.16 1475 |   +2.52   40 |  +14.65  428 |  Gonzaga
 268  Gabriel Pozzato           =  +2.68      193  |   +1.93  211 |   +0.75  787 |  +19.94  197 |  Xavier
 269  Taylen Kinney             =  +2.68      263  |   +1.47  406 |   +1.21  429 |  +18.45  249 |  Kansas
 270  Luigi Suigo               =  +2.67      228  |   +0.87  806 |   +1.81  155 |  +11.93  589 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Karson Templin            =  +2.67      230  |   +1.88  228 |   +0.79  748 |  +23.24  109 |  Utah St.
 272  Christian Bliss           =  +2.66      211  |   +0.56 1074 |   +2.10   84 |  +14.63  430 |  Stanford
 273  Anthony Felesi            =  +2.66      268  |   +0.31 1314 |   +2.35   60 |  +17.75  288 |  Oklahoma St.
 274  Isaac Williams            =  +2.66      236  |   +0.90  780 |   +1.76  176 |  +17.85  280 |  Baylor
 275  John Blackwell            =  +2.65      284  |   +0.69  941 |   +1.96  118 |  +15.07  407 |  Duke
 276  Chance Gladden            =  +2.65      243  |   +3.56   13 |   -0.91 2601 |  +14.45  437 |  San Diego St.
 277  Matas Deniusas            =  +2.64      217  |   +1.73  293 |   +0.92  631 |  +19.79  203 |  Rhode Island
 278  Keitenn Bristow           =  +2.64      147  |   +1.22  542 |   +1.42  308 |  +16.94  327 |  Alabama
 279  Wes Enis                  =  +2.64      326  |   +2.18  151 |   +0.46 1091 |   +8.62  827 |  Creighton
 280  Sebastian Wilkins         =  +2.64      174  |   +0.97  718 |   +1.67  205 |  +18.19  263 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Brooks Bahr               =  +2.64      150  |   +1.65  330 |   +0.99  581 |  +18.54  243 |  BYU
 282  Kamai Samuels             =  +2.63      220  |   +2.02  193 |   +0.61  924 |  +13.96  463 |  Tennessee Tech
 283  Eduardo Klafke            =  +2.63      301  |   +2.76   50 |   -0.13 1813 |  +13.98  461 |  Butler
 284  Kingston Tosi             =  +2.63      263  |   +1.36  465 |   +1.27  398 |  +22.11  137 |  Utah St.
 285  Alex Samodurov            =  +2.63      109  |   +1.15  586 |   +1.47  283 |  +21.70  149 |  North Carolina
 286  Will Hornseth             =  +2.62      262  |   +2.04  184 |   +0.58  965 |  +24.00   97 |  Utah St.
 287  Chris Tadjo               =  +2.62      195  |   +0.72  913 |   +1.89  135 |  +15.37  388 |  Santa Clara
 288  Pavle Nikolic             =  +2.61      151  |   +0.69  950 |   +1.93  126 |  +24.57   84 |  Murray St.
 289  Leon Bond III             =  +2.61      117  |   +0.84  824 |   +1.77  169 |  +24.03   95 |  Iowa St.
 290  Trent Perry               =  +2.60      275  |   +0.16 1476 |   +2.44   47 |  +20.89  167 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Carmelo Pacheco           =  +2.60      198  |   +2.96   34 |   -0.37 2073 |  +12.08  580 |  UCF
 292  Elias Rapieque            =  +2.59      133  |   +0.13 1506 |   +2.47   45 |  +12.54  548 |  Loyola Chicago
 293  Ismaila Diagne            =  +2.59      205  |   +1.38  454 |   +1.21  431 |  +10.91  660 |  San Francisco
 294  Riley Allenspach          =  +2.59      121  |   +2.50   91 |   +0.09 1531 |  +23.89  100 |  Cincinnati
 295  Ege Demir                 =  +2.59      173  |   +1.23  531 |   +1.35  353 |  +15.64  372 |  Duquesne
 296  Cole Franklin             =  +2.58      208  |   +1.30  503 |   +1.28  391 |  +10.99  653 |  North Texas
 297  Arden Conyers             =  +2.58      163  |   +1.42  434 |   +1.16  464 |  +17.76  287 |  Charlotte
 298  Christian Collins         =  +2.58      162  |   +1.22  540 |   +1.36  349 |  +20.56  174 |  Southern California
 299  Adam Olsen                =  +2.58      209  |   +1.28  515 |   +1.30  377 |  +16.07  355 |  Auburn
 300  Benjamin Ahmed            =  +2.58      122  |   +0.97  716 |   +1.60  227 |  +27.27   46 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Jackson McAndrew          =  +2.57      193  |   +2.63   70 |   -0.06 1714 |  +13.33  492 |  Creighton
 302  Jordan Pope               =  +2.56      272  |   +1.69  302 |   +0.87  679 |  +17.76  286 |  Texas A&M
 303  Semaj Stampley            =  +2.56      176  |   +2.98   33 |   -0.42 2122 |  +13.96  464 |  South Dakota St.
 304  Damari Wheeler-Thomas     =  +2.56      300  |   +2.11  165 |   +0.45 1107 |  +11.11  642 |  Boise St.
 305  Fredrick King             =  +2.56      128  |   +1.95  200 |   +0.61  931 |  +14.91  413 |  Creighton
 306  Jayden Reid               =  +2.56      347  |   +1.52  384 |   +1.03  551 |   +6.23 1002 |  Memphis
 307  Talis Soulhac             =  +2.55      255  |   +0.64  987 |   +1.91  131 |  +21.96  141 |  Murray St.
 308  Kayden Mingo              =  +2.55      287  |   +1.57  357 |   +0.98  588 |  +13.97  462 |  Baylor
 309  Kolby King                =  +2.55      160  |   +1.70  299 |   +0.84  708 |  +17.87  278 |  Auburn
 310  Rubén Prey                =  +2.53      290  |   +1.01  690 |   +1.53  256 |  +19.06  223 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Blake Harper              =  +2.53      266  |   +1.93  214 |   +0.60  935 |  +11.67  612 |  VCU
 312  London Jemison            =  +2.53      158  |   +2.59   76 |   -0.06 1718 |  +17.28  309 |  Alabama
 313  Kahmare Holmes            =  +2.53      167  |   +1.82  254 |   +0.71  828 |  +22.41  132 |  DePaul
 314  Kristian Payne            =  +2.52      123  |   +0.80  850 |   +1.71  190 |  +14.31  445 |  CSU Bakersfield
 315  Jahari Long               =  +2.50      257  |   +0.72  914 |   +1.78  163 |  +14.07  459 |  Wichita St.
 316  Paul McNeil, Jr.          =  +2.50      316  |   +2.16  155 |   +0.34 1226 |  +14.73  418 |  NC State
 317  DeWayne Brown II          =  +2.49      274  |   +0.42 1199 |   +2.07   89 |  +11.41  628 |  Tennessee
 318  Tru Washington            =  +2.49      312  |   +1.11  613 |   +1.38  338 |  +12.96  516 |  Xavier
 319  Torey Alston              =  +2.48      216  |   +3.31   21 |   -0.83 2546 |  +14.64  429 |  VCU
 320  Jake Wilkins              =  +2.48      216  |   +1.79  267 |   +0.69  846 |  +10.26  707 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jared Turner              =  +2.47      223  |   +1.66  317 |   +0.81  734 |  +11.61  613 |  Old Dominion
 322  Eemeli Yalaho             =  +2.47      157  |   +2.28  130 |   +0.19 1400 |  +19.77  205 |  NC State
 323  Caden Hinker              =  +2.47      196  |   +2.53   86 |   -0.07 1732 |  +17.73  290 |  Lamar University
 324  Landen Joseph             =  +2.46      238  |   +1.01  682 |   +1.45  293 |  +10.50  695 |  Dayton
 325  Vangelis Zougris          =  +2.46      308  |   +2.55   81 |   -0.09 1764 |  +11.61  614 |  Saint Mary's (CA)
 326  Tom Koppens               =  +2.46      209  |   +2.22  139 |   +0.24 1347 |   +8.71  820 |  CSU Bakersfield
 327  Jalen Reece               =  +2.45      147  |   +1.10  618 |   +1.36  352 |  +25.34   68 |  Texas A&M
 328  Kamrin Oriol              =  +2.45      140  |   +1.65  327 |   +0.80  737 |  +17.10  319 |  Akron
 329  Myles Colvin              =  +2.45      184  |   +1.36  462 |   +1.09  507 |  +18.20  262 |  Cincinnati
 330  Parker Gerrits            =  +2.45      229  |   +1.35  478 |   +1.10  500 |  +17.03  321 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Jordan Ross               =  +2.44      235  |   +1.66  322 |   +0.79  747 |   +9.40  771 |  California
 332  Joe Sterling              =  +2.43      137  |   +1.58  353 |   +0.85  704 |  +28.38   32 |  Texas
 333  Nick Dorn                 =  +2.42      209  |   +1.16  583 |   +1.26  399 |  +23.84  101 |  Miami (FL)
 334  Garwey Dual               =  +2.42      156  |   +1.64  333 |   +0.78  760 |  +11.88  596 |  Syracuse
 335  Chris Johnson             =  +2.41      241  |   +1.89  226 |   +0.52 1029 |  +19.29  218 |  Oregon St.
 336  Renars Sondors            =  +2.41      138  |   +2.35  109 |   +0.06 1561 |  +19.93  199 |  Wyoming
 337  Jacob Patrick             =  +2.41       97  |   +1.49  399 |   +0.92  630 |  +24.46   86 |  SMU
 338  Darin Smith, Jr.          =  +2.41      169  |   +2.43   99 |   -0.02 1663 |  +16.38  345 |  Rutgers
 339  Trey Parker               =  +2.41      209  |   +0.45 1160 |   +1.95  120 |  +15.27  393 |  Seton Hall
 340  Jonah Hinton              =  +2.40      266  |   +1.72  294 |   +0.68  856 |  +17.29  307 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Chance Westry             =  +2.40      194  |   +1.36  463 |   +1.04  548 |  +17.90  276 |  Xavier
 342  Darrion Williams          =  +2.39      225  |   +1.46  412 |   +0.94  619 |  +18.68  236 |  Texas Tech
 343  DeShawn Harris-Smith      =  +2.39      262  |   +1.09  619 |   +1.30  380 |   +6.88  943 |  Delaware
 344  Mason Bendinger           =  +2.39      155  |   +2.08  176 |   +0.31 1259 |  +13.18  504 |  Western Mich.
 345  Dylan Grant               =  +2.39      192  |   +0.74  905 |   +1.65  212 |  +15.27  394 |  Charlotte
 346  Mackenzie Mgbako          =  +2.38      277  |   +0.54 1086 |   +1.84  148 |  +17.76  285 |  Texas A&M
 347  Kalek House               =  +2.38      219  |   +0.80  851 |   +1.57  241 |  +14.07  458 |  Xavier
 348  Christian Gurdak          =  +2.37      199  |   +2.19  148 |   +0.18 1414 |  +12.74  531 |  Rutgers
 349  Divine Ugochukwu          =  +2.36      211  |   +0.59 1047 |   +1.78  165 |  +22.83  118 |  LSU
 350  Ryan Moesch               =  +2.36      249  |   +1.27  519 |   +1.09  505 |  +12.54  547 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Kyan Evans                =  +2.34      299  |   +1.48  403 |   +0.87  685 |  +11.54  621 |  Minnesota
 352  Felix Kossaras            =  +2.34      210  |   +0.70  933 |   +1.64  219 |  +24.79   80 |  George Washington
 353  Gavin Sykes               =  +2.34      234  |   +0.91  772 |   +1.43  306 |  +14.35  443 |  TCU
 354  Davion Thompson           =  +2.34      268  |   +2.15  158 |   +0.19 1401 |  +14.48  434 |  Arkansas
 355  Josiah Lake II            =  +2.34      302  |   +1.66  316 |   +0.68  865 |  +17.44  299 |  Oregon St.
 356  Ben Roseborough           =  +2.34      243  |   +1.93  212 |   +0.41 1151 |  +10.52  692 |  Towson
 357  Andrija Grbovic           =  +2.33      133  |   +0.95  743 |   +1.39  332 |  +21.10  159 |  Oklahoma St.
 358  Ousmane Ndiaye            =  +2.33      162  |   +1.82  250 |   +0.51 1040 |  +13.28  496 |  Kentucky
 359  Alvaro Folgueiras         =  +2.33      256  |   +2.09  170 |   +0.24 1353 |   +9.44  769 |  Louisville
 360  Baraka Okojie             =  +2.31      270  |   +0.46 1155 |   +1.85  145 |  +16.47  342 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Jalen Haynes              =  +2.31      293  |   +1.66  319 |   +0.65  892 |   +9.09  792 |  Southern Ill.
 362  Jalen Cox                 =  +2.30      137  |   +0.41 1201 |   +1.89  136 |  +24.27   89 |  Southern California
 363  Keyshuan Tillery          =  +2.30      323  |   +1.94  203 |   +0.36 1205 |   +9.56  757 |  Charlotte
 364  Aziz Olajuwon             =  +2.30      253  |   +1.67  314 |   +0.64  898 |  +10.92  658 |  Stanford
 365  Franck Kepnang            =  +2.30       91  |   -0.10 1767 |   +2.40   56 |  +19.47  215 |  Kentucky
 366  Kam Williams              =  +2.30      129  |   +0.40 1214 |   +1.90  133 |  +13.09  507 |  Kentucky
 367  Blake Ellwein             =  +2.30       85  |   +0.87  801 |   +1.43  303 |  +21.94  142 |  South Dakota St.
 368  Kash Polk                 =  +2.30      166  |   +0.85  821 |   +1.45  292 |   +7.00  931 |  Jacksonville St.
 369  Xavion Staton             =  +2.29      246  |   +2.08  173 |   +0.22 1371 |  +19.07  222 |  Oregon St.
 370  Roko Prkačin              =  +2.29      247  |   +1.64  336 |   +0.66  878 |  +12.58  543 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Isaia Howard              =  +2.28      189  |   +1.65  328 |   +0.63  908 |  +16.61  337 |  Iowa
 372  Dillan Shaw               =  +2.27      341  |   +1.36  467 |   +0.92  636 |  +14.08  456 |  Arizona St.
 373  Trent Lincoln             =  +2.27      140  |   +0.52 1109 |   +1.75  179 |  +23.15  111 |  TCU
 374  Antwane Daniels           =  +2.27      147  |   +0.13 1497 |   +2.13   80 |  +13.24  500 |  Kennesaw St.
 375  Abass Bodija              =  +2.26      239  |   +0.36 1251 |   +1.90  134 |  +10.67  673 |  Fordham
 376  Jaylon Dean-Vines         =  +2.25      138  |   +1.35  479 |   +0.91  646 |  +12.31  566 |  McNeese
 377  Brayden Gross             =  +2.24      187  |   +2.51   89 |   -0.27 1968 |   +7.93  868 |  NIU
 378  RJ Keene                  =  +2.23       91  |   +1.35  477 |   +0.88  672 |  +24.13   92 |  NC State
 379  Nordin Kapic              =  +2.23      271  |   +1.46  410 |   +0.77  769 |   +3.27 1267 |  Campbell
 380  Zymicah Wilkins           =  +2.23      146  |   +2.98   32 |   -0.75 2470 |  +20.54  176 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Elijah Fisher             =  +2.23      267  |   +1.20  559 |   +1.03  555 |  +12.61  541 |  Seton Hall
 382  RJ Smith                  =  +2.23      164  |   +0.38 1237 |   +1.85  146 |  +17.63  293 |  UC Santa Barbara
 383  Jason Schofield           =  +2.22      171  |   +1.56  365 |   +0.67  871 |  +11.01  652 |  Loyola Chicago
 384  Donovan Atwell            =  +2.22      224  |   +0.06 1581 |   +2.16   77 |  +17.49  297 |  Texas Tech
 385  Braden East               =  +2.22      125  |   +1.05  651 |   +1.16  465 |  +27.18   49 |  Houston
 386  Drew Fielder              =  +2.22      215  |   +2.21  144 |   +0.01 1626 |   +8.22  849 |  Alabama
 387  Elijah Crawford           =  +2.20      295  |   +1.44  422 |   +0.76  776 |  +10.41  700 |  Villanova
 388  Tyler Betsey              =  +2.20      283  |   +2.03  189 |   +0.18 1427 |  +12.31  565 |  BYU
 389  Brenen Lorient            =  +2.20      237  |   +1.80  263 |   +0.40 1159 |  +16.13  352 |  West Virginia
 390  Mantas Juzenas            =  +2.20      378  |   +2.01  196 |   +0.19 1406 |   +9.90  733 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Jahnathan Lamothe         =  +2.20      220  |   +0.75  893 |   +1.45  295 |  +10.76  667 |  UNCW
 392  Josh Scovens              =  +2.20      353  |   +1.19  562 |   +1.01  568 |  +13.70  475 |  Davidson
 393  Marcus Millender          =  +2.20      281  |   +1.85  235 |   +0.34 1221 |   +9.10  791 |  Georgia
 394  Sebastian Rancik          =  +2.19      305  |   +2.54   84 |   -0.35 2058 |  +16.86  330 |  Florida St.
 395  Khaden Bennett            =  +2.19      260  |   +1.54  374 |   +0.65  887 |  +15.47  383 |  Wyoming
 396  Christian Brown           =  +2.18       80  |   +1.18  570 |   +1.00  572 |  +30.87   18 |  Ole Miss
 397  Aleksas Bieliauskas       =  +2.18      217  |   +0.42 1191 |   +1.76  177 |  +14.69  420 |  South Carolina
 398  Josiah Moseley            =  +2.17      145  |   -0.44 2164 |   +2.61   33 |  +25.17   71 |  Texas Tech
 399  Jaden Henley              =  +2.17      285  |   +0.02 1629 |   +2.16   78 |  +13.18  505 |  Grand Canyon
 400  Zayden High               =  +2.17      270  |   +0.88  796 |   +1.29  384 |  +15.19  400 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Emmanuel Manyuon          =  +2.16      280  |   +0.12 1519 |   +2.04   96 |   +9.43  770 |  Marshall
 402  Andrew Phillips           =  +2.16      172  |   +1.87  231 |   +0.29 1287 |  +23.20  110 |  George Washington
 403  Kaspar Sepp               =  +2.16      220  |   +1.32  499 |   +0.84  705 |   +8.88  810 |  Cornell
 404  Bryson Tiller             =  +2.16      273  |   +1.06  650 |   +1.10  498 |  +18.37  254 |  Missouri
 405  Mading Kuany              =  +2.16       97  |   +0.75  885 |   +1.40  321 |  +18.69  235 |  Georgia
 406  Braden Hausen             =  +2.16      255  |   +0.66  976 |   +1.49  271 |  +15.29  391 |  High Point
 407  Layne Taylor              =  +2.15      345  |   +1.12  602 |   +1.03  556 |   +7.86  875 |  Arkansas St.
 408  Jahari Williamson         =  +2.15      272  |   +0.83  833 |   +1.32  368 |   +6.98  935 |  Pepperdine
 409  Ari Fulton                =  +2.15      263  |   +1.12  609 |   +1.03  553 |  +13.65  477 |  St. Bonaventure
 410  CJ Worsham                =  +2.14      157  |   +1.65  329 |   +0.50 1050 |   +6.11 1017 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Tyler Johnson             =  +2.14      206  |   +0.50 1127 |   +1.64  218 |  +13.61  478 |  Virginia Tech
 412  Logan Carey               =  +2.14      167  |   +1.13  593 |   +1.00  571 |  +12.32  563 |  Saint Joseph's
 413  Marcus Spears Jr.         =  +2.14      222  |   +0.63 1002 |   +1.50  268 |  +22.78  122 |  Texas
 414  Gallagher Placide         =  +2.13      225  |   +0.92  760 |   +1.21  425 |  +17.38  305 |  Wake Forest
 415  Shon Abaev                =  +2.13      191  |   +0.93  751 |   +1.20  435 |  +21.89  144 |  Florida St.
 416  Cam Hutson                =  +2.13      169  |   +1.85  238 |   +0.28 1302 |  +18.64  240 |  Saint Louis
 417  Jordan Frison             =  +2.13      231  |   +1.89  227 |   +0.24 1349 |  +13.28  497 |  Wichita St.
 418  Caleb Williams            =  +2.13      219  |   +1.95  201 |   +0.18 1415 |  +16.81  331 |  Georgetown
 419  Leonardo Marangon         =  +2.13      165  |   +0.53 1096 |   +1.60  232 |  +13.09  508 |  Providence
 420  Noah Taitz                =  +2.12      153  |   +0.78  864 |   +1.33  362 |   +3.15 1279 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Enel St. Bernard          =  +2.12      225  |   +1.33  490 |   +0.79  749 |   +1.68 1408 |  Sam Houston
 422  Quel'Ron House            =  +2.11      210  |   +1.39  450 |   +0.72  816 |  +17.38  304 |  Texas St.
 423  Jalen Stokes              =  +2.11      262  |   +0.97  717 |   +1.13  482 |   +7.70  886 |  UC Davis
 424  Zacch Wiggins             =  +2.11      277  |   +1.05  653 |   +1.05  541 |   +9.01  802 |  Old Dominion
 425  Gavin Placide             =  +2.10      326  |   +0.97  719 |   +1.13  481 |  +14.08  452 |  Wake Forest
 426  Bol Agu                   =  +2.10      206  |   +0.95  737 |   +1.15  471 |   +2.69 1305 |  FDU
 427  Jason Jakstys             =  +2.10       79  |   +1.55  368 |   +0.55  997 |  +36.29    3 |  Illinois
 428  Tahj Staveskie            =  +2.10      215  |   +0.30 1325 |   +1.80  157 |  +11.74  608 |  Akron
 429  Evan Sterck               =  +2.10      202  |   +1.41  443 |   +0.69  848 |   -3.77 1953 |  Jacksonville
 430  Andrea Holden             =  +2.09      240  |   +1.09  624 |   +1.01  566 |  +12.70  533 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Ian Jackson               =  +2.09      291  |   +0.96  731 |   +1.14  480 |  +18.63  241 |  St. John's (NY)
 432  Jakub Nečas               =  +2.09      219  |   +1.24  530 |   +0.85  694 |  +16.87  329 |  South Carolina
 433  Jake Ensminger            =  +2.09      316  |   +0.60 1031 |   +1.49  275 |   +9.21  784 |  Santa Clara
 434  Yanis Bamba               =  +2.09      161  |   -0.34 2050 |   +2.42   50 |   +3.13 1282 |  Maine
 435  Eric Dibami               =  +2.08      142  |   +1.03  668 |   +1.05  542 |  +18.15  265 |  UC Santa Barbara
 436  Decarl Payne              =  +2.08       89  |   +0.98  707 |   +1.10  502 |  +19.81  201 |  ETSU
 437  Zaide Lowery              =  +2.07      165  |   -0.17 1857 |   +2.25   65 |  +12.38  558 |  Dayton
 438  Bryson Howard             =  +2.06       78  |   +0.58 1057 |   +1.48  280 |  +24.71   81 |  Duke
 439  Maper Maker               =  +2.05       94  |   +2.26  133 |   -0.20 1894 |  +24.34   88 |  Arkansas
 440  Finley Bizjack            =  +2.04      249  |   +1.02  677 |   +1.01  563 |  +15.55  379 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Christian Hammond         =  +2.04      234  |   +2.12  162 |   -0.09 1762 |  +15.87  361 |  NC State
 442  Derwin Hodge              =  +2.03      136  |   +0.90  783 |   +1.14  479 |   +7.20  921 |  South Carolina St.
 443  Isaiah Brown              =  +2.03      121  |   +1.33  487 |   +0.70  837 |  +17.02  324 |  Florida
 444  Jacob Lanier              =  +2.03      101  |   +1.07  635 |   +0.96  604 |  +27.51   41 |  Nebraska
 445  Caleb Williams            =  +2.03      161  |   +1.73  291 |   +0.30 1280 |  +15.07  408 |  Auburn
 446  Dez White                 =  +2.02      142  |   +1.43  432 |   +0.60  941 |   +7.98  864 |  Temple
 447  Zvonimir Ivisic           =  +2.02      115  |   +0.36 1246 |   +1.66  209 |  +27.26   47 |  Illinois
 448  Peyton Law                =  +2.02      195  |   +0.53 1094 |   +1.49  274 |   +9.24  779 |  South Alabama
 449  David Douglas Jr.         =  +2.02      281  |   +2.47   96 |   -0.45 2163 |   +6.66  962 |  NIU
 450  Dominic Eason             =  +2.02      146  |   +1.29  507 |   +0.73  814 |  +17.43  301 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Alex Lloyd                =  +2.01       95  |   +1.48  401 |   +0.53 1017 |  +25.12   73 |  Florida
 452  Brandon Lee               =  +2.01      268  |   +2.12  163 |   -0.11 1777 |   +8.92  807 |  James Madison
 453  Courterius Scott          =  +2.01      107  |   -0.01 1654 |   +2.02  103 |  +15.43  384 |  SFA
 454  Tate Sage                 =  +2.00      162  |   +1.03  663 |   +0.97  593 |  +18.98  226 |  Iowa
 455  Tristan Beckford          =  +2.00      235  |   +1.67  311 |   +0.33 1240 |   +7.50  901 |  Bowling Green
 456  Austin Rapp               =  +1.99      210  |   +1.44  424 |   +0.56  992 |  +10.21  711 |  Wisconsin
 457  Will Heimbrodt            =  +1.99      302  |   +0.17 1457 |   +1.82  154 |  +13.36  490 |  Seattle U
 458  Jean Aranguren            =  +1.98      234  |   +1.33  486 |   +0.65  884 |  +21.09  160 |  George Washington
 459  Aleksa Milenkovic         =  +1.98      109  |   +1.07  641 |   +0.91  638 |   +9.53  762 |  California Baptist
 460  ROBBIE.AVILA              =  +1.98      109  |   +1.65  324 |   +0.32 1248 |  +13.90  467 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Trey Green                =  +1.97      288  |   +2.09  169 |   -0.12 1794 |  +10.75  668 |  Saint Louis
 462  Azavier Robinson          =  +1.97      177  |   +2.36  108 |   -0.38 2094 |  +21.83  145 |  UCLA
 463  Brett Decker Jr.          =  +1.97      231  |   +1.68  306 |   +0.29 1296 |  +17.03  322 |  Baylor
 464  Martin Kalu               =  +1.97      206  |   +1.32  496 |   +0.65  886 |   +6.28  993 |  Col. of Charleston
 465  Eric Mahaffey             =  +1.97      166  |   +0.69  942 |   +1.28  392 |  +15.78  365 |  Cincinnati
 466  Christian Jeffrey         =  +1.96      165  |   -0.05 1703 |   +2.02  104 |  +10.47  697 |  Loyola Chicago
 467  Legend Smiley             =  +1.96      261  |   +2.53   87 |   -0.57 2297 |  +17.87  277 |  Oregon St.
 468  Mekhi Wallace             =  +1.96       85  |   +1.06  645 |   +0.90  657 |   +6.51  968 |  A&M-Corpus Christi
 469  Barrington Hargress       =  +1.96      290  |   +0.94  746 |   +1.02  561 |   +7.20  920 |  Colorado
 470  Jake Fiegen               =  +1.96      318  |   +0.20 1426 |   +1.76  178 |   +9.80  737 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Sekou Konneh              =  +1.95      189  |   +1.88  229 |   +0.08 1542 |  +12.13  576 |  San Diego
 472  Lino Mark                 =  +1.95      244  |   +1.81  258 |   +0.14 1470 |  +10.86  662 |  Rutgers
 473  Jayden Thomas             =  +1.95      129  |   +1.03  665 |   +0.92  628 |   +6.47  974 |  North Dakota
 474  Imanuel Zorgvol           =  +1.95      172  |   +0.53 1095 |   +1.42  310 |   +2.60 1313 |  Hofstra
 475  Caleb Sanders             =  +1.95      288  |   +2.30  125 |   -0.35 2057 |   +8.09  857 |  Tennessee Tech
 476  Roman Siulepa             =  +1.94      138  |   +0.26 1365 |   +1.69  197 |  +21.45  151 |  Ole Miss
 477  Sam Hughes                =  +1.94      307  |   +0.76  882 |   +1.18  452 |   +3.95 1200 |  Boston U.
 478  Jackson Fields            =  +1.94      260  |   +1.85  239 |   +0.09 1523 |   +9.69  746 |  Georgia Tech
 479  Rikus Schulte             =  +1.94      160  |   +1.18  569 |   +0.76  780 |  +14.08  454 |  Fordham
 480  PJ Haggerty               =  +1.94      291  |   +0.24 1381 |   +1.69  195 |  +13.03  512 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Rueben Chinyelu           =  +1.93      234  |   +2.48   92 |   -0.55 2279 |  +12.91  518 |  Florida
 482  Preston Squire            =  +1.93      225  |   +0.32 1295 |   +1.60  228 |   +7.79  881 |  Bowling Green
 483  Kalu Anya                 =  +1.93      137  |   +0.34 1273 |   +1.58  237 |  +20.67  171 |  Virginia
 484  Arminas Vilkas            =  +1.92      204  |   +1.20  558 |   +0.73  812 |   +8.66  825 |  UT Martin
 485  Miles Heide               =  +1.92      156  |   +0.44 1175 |   +1.48  279 |  +14.43  438 |  Virginia Tech
 486  C.J. Cox                  =  +1.92      282  |   +2.33  116 |   -0.41 2119 |   +6.76  956 |  Purdue
 487  Austin Maurer             =  +1.92      251  |   -0.61 2333 |   +2.52   41 |   +9.21  783 |  Stanford
 488  Gavin Ward                =  +1.91      209  |   +1.29  511 |   +0.62  919 |   +4.91 1111 |  William & Mary
 489  Tylik Weeks               =  +1.91      306  |   +0.91  775 |   +1.01  567 |   +5.76 1048 |  Memphis
 490  Bobby Durkin              =  +1.91      251  |   +1.06  649 |   +0.86  691 |  +12.04  584 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Owen Foxwell              =  +1.91      292  |   +0.95  739 |   +0.96  605 |   +7.52  898 |  Wisconsin
 492  Miles Byrd                =  +1.91      320  |   +0.18 1456 |   +1.73  186 |   +9.00  803 |  Providence
 493  Max Weisbrod              =  +1.90      303  |   +3.76    7 |   -1.86 3135 |   +5.82 1042 |  NIU
 494  Brigham Rogers            =  +1.90      296  |   +0.11 1537 |   +1.79  159 |  +19.72  206 |  Murray St.
 495  Justin Neely              =  +1.90      167  |   +2.57   80 |   -0.67 2401 |  +10.67  672 |  Colorado
 496  Jayden Jones              =  +1.89      169  |   -0.08 1748 |   +1.97  113 |   +2.15 1362 |  Tennessee St.
 497  Amani Hansberry           =  +1.89      266  |   +2.37  106 |   -0.48 2208 |  +11.23  636 |  Virginia Tech
 498  Jarin Stevenson           =  +1.88      231  |   +0.61 1022 |   +1.27  394 |   +8.80  814 |  North Carolina
 499  Jaxon Kohler              =  +1.88      242  |   +2.24  134 |   -0.36 2064 |  +12.69  537 |  BYU
 500  Reed Bailey               =  +1.88      123  |   +0.34 1270 |   +1.54  253 |  +22.51  131 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Braden Pierce             =  +1.88      177  |   +0.49 1131 |   +1.39  333 |   +9.08  794 |  Col. of Charleston
 502  Ilija Milijasevic         =  +1.87      252  |   +1.23  533 |   +0.64  901 |  +11.59  617 |  Wright St.
 503  Denzel Aberdeen           =  +1.87      271  |   +1.86  233 |   +0.01 1625 |  +10.91  659 |  Florida
 504  Justin Pippen             =  +1.87      278  |   +1.92  217 |   -0.05 1699 |   +9.59  755 |  Ohio St.
 505  Billy Richmond III        =  +1.87      313  |   +1.38  452 |   +0.48 1064 |  +11.94  588 |  Arkansas
 506  Jaden Bailes              =  +1.86      172  |   +0.80  848 |   +1.06  536 |  +15.38  387 |  Seattle U
 507  Cameron Williams          =  +1.86       79  |   +0.55 1082 |   +1.31  375 |  +26.69   52 |  Duke
 508  ZZ Clark                  =  +1.86      179  |   +1.09  622 |   +0.77  770 |   +6.37  979 |  William & Mary
 509  Thomas Bassong            =  +1.86      211  |   +0.74  896 |   +1.11  489 |  +12.38  559 |  Mississippi St.
 510  Junior County             =  +1.86      150  |   +1.42  433 |   +0.43 1124 |  +15.72  368 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Styles Phipps             =  +1.85      251  |   +0.33 1291 |   +1.52  262 |  +12.55  546 |  Nevada
 512  Jaden Toombs              =  +1.85      273  |   +1.57  358 |   +0.28 1308 |  +14.83  415 |  SMU
 513  Fred Payne                =  +1.84      248  |   +2.84   40 |   -1.00 2682 |   +5.72 1052 |  Oregon
 514  Aaron Bradshaw            =  +1.84      167  |   +0.42 1196 |   +1.42  309 |   +3.11 1284 |  Tennessee St.
 515  Jaxon Prunty              =  +1.83      108  |   +1.23  536 |   +0.60  937 |   +8.61  828 |  Western Caro.
 516  Koree Cotton              =  +1.82      245  |   +0.24 1385 |   +1.59  236 |  +15.67  370 |  DePaul
 517  Chris Howell              =  +1.82      161  |   +1.33  492 |   +0.50 1049 |  +13.72  472 |  New Mexico
 518  Tajh Ariza                =  +1.82      149  |   +0.68  955 |   +1.14  477 |   +7.13  926 |  Oregon
 519  Kobi Pearson              =  +1.82      123  |   +0.84  828 |   +0.98  584 |  +13.30  493 |  SFA
 520  Chris Davis Jr            =  +1.82      314  |   +1.78  270 |   +0.04 1591 |  +11.74  609 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Zach Philipkoski          =  +1.82      286  |   +1.52  385 |   +0.30 1277 |  +12.08  581 |  St. Bonaventure
 522  DANIEL.JAMES              =  +1.82      112  |   +0.64  995 |   +1.18  453 |  +11.11  641 |  Central Conn. St.
 523  Khadim Mboup              =  +1.82      173  |   +0.25 1371 |   +1.57  242 |  +14.01  460 |  BYU
 524  Ofri Naveh                =  +1.82      253  |   +0.98  713 |   +0.84  710 |   +3.70 1222 |  Middle Tenn.
 525  Hudson Greer              =  +1.82      192  |   +0.27 1347 |   +1.54  251 |   +9.74  741 |  Creighton
 526  Rakim Chaney              =  +1.81      276  |   +0.87  804 |   +0.95  610 |   +4.45 1158 |  Valparaiso
 527  Dominick Stewart          =  +1.81      292  |   +1.03  671 |   +0.78  754 |   +6.34  984 |  Richmond
 528  Curtis Givens III         =  +1.81      103  |   +0.53 1100 |   +1.28  387 |  +18.13  267 |  Ohio St.
 529  Blue Cain                 =  +1.81      316  |   +0.97  723 |   +0.84  706 |   +7.44  907 |  Georgia
 530  Magoon Gwath              =  +1.80      186  |   -0.12 1790 |   +1.92  129 |  +17.59  295 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Patton Pinkins            =  +1.80      236  |   +0.52 1108 |   +1.29  386 |  +17.94  273 |  Ole Miss
 532  Jasen Green               =  +1.80      170  |   +1.60  348 |   +0.20 1389 |   +8.40  836 |  Creighton
 533  KJ Younger                =  +1.80      165  |   +0.41 1203 |   +1.39  329 |  +18.13  266 |  Texas St.
 534  Trent Perry               =  +1.80      126  |   +2.32  118 |   -0.52 2252 |  +18.15  264 |  Kansas
 535  Jahmere Tripp             =  +1.80      196  |   +1.64  331 |   +0.16 1453 |  +17.80  283 |  Rhode Island
 536  Denton Forsythe           =  +1.80      117  |   +0.70  935 |   +1.10  501 |  +16.40  344 |  Tulsa
 537  Jax Kerr                  =  +1.80      150  |   +1.63  337 |   +0.17 1437 |  +18.38  252 |  Saint Louis
 538  Fawaz "Tacko" Ifaola      =  +1.80      159  |   +1.91  220 |   -0.11 1786 |  +10.60  680 |  Fla. Atlantic
 539  Jaland Lowe               =  +1.79      343  |   +2.07  177 |   -0.28 1972 |  +12.54  549 |  Georgetown
 540  Terrence Hill Jr.         =  +1.79      263  |   -0.03 1677 |   +1.82  153 |  +10.64  676 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Connor Igoe               =  +1.79      293  |   -0.24 1943 |   +2.03  100 |   +7.50  900 |  Columbia
 542  Patrick Wessler           =  +1.78      283  |   +1.81  261 |   -0.02 1665 |   +9.66  748 |  UNCW
 543  CJ Shaw                   =  +1.78      185  |   +0.63 1003 |   +1.15  467 |  +15.72  367 |  UC Santa Barbara
 544  Terry Copeland Jr.        =  +1.78      133  |   +0.11 1527 |   +1.67  200 |  +17.23  312 |  Seton Hall
 545  Derin Saran               =  +1.78      306  |   +2.64   66 |   -0.86 2566 |   +6.25  999 |  Richmond
 546  Mike Nwoko                =  +1.78      243  |   +0.51 1115 |   +1.27  397 |  +13.00  513 |  Xavier
 547  Alex Steen                =  +1.78      165  |   +2.33  113 |   -0.56 2282 |  +18.97  227 |  Florida St.
 548  Money Williams            =  +1.77      259  |   +1.35  471 |   +0.42 1132 |  +11.88  595 |  Boston College
 549  Jaden Brown               =  +1.77      119  |   +0.15 1480 |   +1.62  226 |  +12.66  538 |  Fairfield
 550  Jace Whiting              =  +1.77      218  |   +1.43  425 |   +0.33 1239 |  +10.36  703 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Brayden Fagbemi           =  +1.76       97  |   +0.22 1402 |   +1.54  254 |  +16.54  340 |  UC Davis
 552  Shane Pendergrass         =  +1.76      150  |   +0.83  832 |   +0.93  626 |  +18.43  250 |  George Mason
 553  Grayson Grove             =  +1.75      200  |   +1.83  248 |   -0.07 1741 |  +12.86  523 |  Minnesota
 554  Elzie Harrington          =  +1.75      257  |   +1.23  532 |   +0.52 1031 |  +11.85  599 |  San Diego St.
 555  Jeremiah Anderson         =  +1.75      179  |   +0.62 1014 |   +1.12  486 |   +4.94 1109 |  Merrimack
 556  Zach Bleshoy              =  +1.75      223  |   +1.75  284 |   -0.01 1643 |   +7.55  893 |  Chattanooga
 557  Teodor Simic              =  +1.75      165  |   +0.85  816 |   +0.89  664 |   +6.50  969 |  UT Arlington
 558  Brant Byers               =  +1.74      221  |   +0.36 1248 |   +1.38  339 |  +10.21  710 |  Penn St.
 559  Nate Pickens              =  +1.74      155  |   +0.71  929 |   +1.03  552 |  +15.63  373 |  BYU
 560  Tre Holloman              =  +1.74      259  |   +1.15  585 |   +0.59  958 |  +11.17  639 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Braydon Hawthorne         =  +1.74      147  |   +1.15  589 |   +0.59  950 |  +12.26  569 |  Kentucky
 562  Jonathan Barton           =  +1.73      165  |   -0.68 2396 |   +2.41   55 |  +10.49  696 |  Towson
 563  Pharaoh Compton           =  +1.73      123  |   +1.69  305 |   +0.04 1588 |   +9.55  758 |  Oregon
 564  Marcus Johnson            =  +1.73      219  |   +1.54  376 |   +0.19 1398 |  +12.15  574 |  South Carolina
 565  Ben Waller                =  +1.73      137  |   +1.60  349 |   +0.13 1481 |   +5.34 1078 |  UC Riverside
 566  Iyran Francis Jr.         =  +1.73      182  |   +1.08  629 |   +0.64  893 |   +9.00  804 |  Louisiana Tech
 567  Malique Ewin              =  +1.73      199  |   +1.77  280 |   -0.04 1692 |   +6.26  997 |  Oregon
 568  Promis N'Landu            =  +1.72      186  |   +0.61 1021 |   +1.11  490 |  +21.92  143 |  George Washington
 569  Chris Loofe               =  +1.72      193  |   +0.64  983 |   +1.08  516 |  +11.42  627 |  Tulsa
 570  Nikola Dzepina            =  +1.72      294  |   +1.04  658 |   +0.68  860 |   +7.51  899 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Isaiah Henry              =  +1.72      308  |   +1.26  521 |   +0.46 1087 |   -2.55 1836 |  Queens (NC)
 572  Elisee Assui              =  +1.72      214  |   +1.37  460 |   +0.35 1213 |  +15.62  374 |  Florida St.
 573  Ade Popoola               =  +1.72      245  |   +0.87  800 |   +0.85  701 |  +14.08  455 |  DePaul
 574  Emmanuel Kanga            =  +1.72      189  |   +0.37 1242 |   +1.35  356 |  +16.35  347 |  George Mason
 575  Corey Stephenson          =  +1.71      237  |   -0.06 1712 |   +1.77  170 |  +16.69  333 |  Ole Miss
 576  Jacolb Fredson-Cole       =  +1.71      300  |   +1.78  274 |   -0.06 1730 |   +5.92 1031 |  Georgia St.
 577  Gregory Dunson Jr         =  +1.71      131  |   +1.28  518 |   +0.44 1122 |   +9.54  761 |  Colorado St.
 578  Dusty Stromer             =  +1.71      322  |   +1.21  548 |   +0.50 1051 |   +7.26  916 |  San Diego
 579  Luke Ertel                =  +1.71      195  |   +1.29  510 |   +0.42 1136 |   +6.78  954 |  Purdue
 580  Joey Chammaa              =  +1.71      342  |   +0.86  810 |   +0.85  702 |   +6.73  957 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Lefteris Liotopoulos      =  +1.71      177  |   +0.43 1182 |   +1.28  393 |  +18.26  261 |  St. John's (NY)
 582  Johan Munch               =  +1.71      177  |   +0.85  813 |   +0.85  697 |  +14.30  446 |  SMU
 583  Ayden Evans               =  +1.71      235  |   +0.11 1528 |   +1.60  231 |   +1.17 1441 |  Maine
 584  Dorian Finister           =  +1.71      204  |   +0.02 1630 |   +1.69  198 |  +10.20  712 |  Charlotte
 585  Lamine Niang              =  +1.71       81  |   +0.47 1143 |   +1.23  417 |  +12.75  530 |  CSUN
 586  Tavari Johnson            =  +1.70      264  |   +1.40  445 |   +0.31 1269 |   +5.42 1074 |  Col. of Charleston
 587  Makaih Williams           =  +1.70      173  |   +1.12  608 |   +0.58  959 |  +15.93  360 |  Grand Canyon
 588  T.O. Barrett              =  +1.70      130  |   -0.36 2074 |   +2.06   93 |  +23.03  114 |  Vanderbilt
 589  Jaylen Lawal              =  +1.70      233  |   +0.55 1083 |   +1.15  470 |  +10.14  716 |  Tulsa
 590  Efrem Johnson             =  +1.70      163  |   +1.67  310 |   +0.02 1606 |  +11.37  630 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  RJ Johnson                =  +1.70      247  |   +0.32 1299 |   +1.37  343 |  +10.37  702 |  Mississippi St.
 592  Aleks Alston              =  +1.70      182  |   +0.77  874 |   +0.93  625 |   +8.34  838 |  UAB
 593  DeMarcus Surratt          =  +1.70      201  |   +0.96  729 |   +0.74  796 |   +0.01 1552 |  Bellarmine
 594  Jovan Milicevic           =  +1.69      277  |   +0.51 1117 |   +1.19  447 |  +12.70  535 |  Xavier
 595  Dai Dai Ames              =  +1.69      213  |   +0.98  708 |   +0.71  830 |  +10.18  713 |  Tennessee
 596  Skyy Clark                =  +1.69      326  |   +1.74  288 |   -0.05 1703 |  +16.99  325 |  LSU
 597  Micah Robinson            =  +1.69      335  |   +1.72  295 |   -0.03 1673 |  +11.80  603 |  TCU
 598  Nolan Minessale           =  +1.68      184  |   -0.01 1659 |   +1.69  196 |  +19.14  220 |  Marquette
 599  Chase Thompson            =  +1.68      267  |   +0.61 1023 |   +1.06  532 |   +7.52  897 |  Clemson
 600  Will Felton               =  +1.68      187  |   +0.19 1444 |   +1.49  277 |  +10.07  721 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Ty Owens                  =  +1.67      237  |   +1.42  437 |   +0.26 1331 |   +9.02  796 |  Tennessee Tech
 602  Kameron Taylor            =  +1.67      286  |   +1.71  298 |   -0.04 1680 |  +15.58  377 |  Florida St.
 603  Mekhi Mason               =  +1.67      329  |   +1.21  553 |   +0.46 1082 |   +7.17  923 |  San Jose St.
 604  Miro Little               =  +1.67      167  |   +0.64  986 |   +1.03  558 |  +15.40  386 |  UC Santa Barbara
 605  Ben Kopetzki              =  +1.66      281  |   +0.72  919 |   +0.95  609 |   +2.34 1342 |  App State
 606  Filip Petkovski           =  +1.66      221  |   +0.67  973 |   +1.00  576 |   +7.46  905 |  UT Martin
 607  James Scott               =  +1.66      275  |   +1.22  539 |   +0.44 1115 |   +8.04  860 |  Georgia
 608  Efeosa Oliogu-Elabor      =  +1.66      208  |   +0.66  977 |   +1.00  573 |  +16.95  326 |  George Mason
 609  Ishan Sharma              =  +1.66      297  |   +1.73  290 |   -0.07 1742 |  +10.87  661 |  Saint Louis
 610  Sharron Young             =  +1.66      262  |   +0.46 1150 |   +1.19  443 |   +1.05 1454 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Kaden Gumbs               =  +1.65      226  |   +0.92  763 |   +0.73  807 |  +19.54  213 |  Texas St.
 612  Jakub Szumert             =  +1.64      233  |   +0.10 1548 |   +1.55  247 |  +16.31  349 |  SMU
 613  Kanon Catchings           =  +1.64      289  |   +0.40 1220 |   +1.24  409 |   +6.80  950 |  Georgia
 614  Braeden Smith             =  +1.64      354  |   +1.94  207 |   -0.30 2001 |  +11.82  602 |  Notre Dame
 615  Anthony Ponga             =  +1.64      203  |   +1.92  216 |   -0.28 1982 |   +5.94 1029 |  Cal St. Fullerton
 616  Justin Nordin             =  +1.63      126  |   +0.21 1419 |   +1.43  307 |   +0.96 1458 |  Navy
 617  Massamba Diop             =  +1.63      222  |   +1.51  392 |   +0.12 1488 |  +11.84  601 |  Gonzaga
 618  Darius Bivins             =  +1.63      287  |   +1.16  581 |   +0.47 1071 |   +9.75  740 |  Saint Mary's (CA)
 619  Giannos Xanthopoulos      =  +1.63       96  |   -0.49 2230 |   +2.12   82 |   +7.07  928 |  New Hampshire
 620  Koren Johnson             =  +1.63      144  |   +0.24 1386 |   +1.39  327 |   +9.95  728 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Cade Norris               =  +1.62      251  |   +1.91  223 |   -0.28 1981 |   +2.39 1335 |  Samford
 622  Dominick Nelson           =  +1.62      259  |   +0.83  834 |   +0.79  750 |   +5.22 1086 |  Utah Valley
 623  Juslin Bodo Bodo          =  +1.62      150  |   +1.14  591 |   +0.48 1067 |  +18.12  268 |  Baylor
 624  Jackson Keith             =  +1.61      216  |   +0.83  831 |   +0.78  766 |  +13.71  474 |  Davidson
 625  Mark Mitchell             =  +1.61      222  |   +1.53  378 |   +0.07 1549 |  +18.91  228 |  Missouri
 626  Darrel Yepdo              =  +1.60      163  |   +1.30  505 |   +0.30 1273 |   +4.11 1187 |  Vermont
 627  Nolan Adekunle            =  +1.60      242  |   +1.22  545 |   +0.38 1176 |  +18.32  257 |  Virginia
 628  Eetu Heinonen             =  +1.60      108  |   +0.14 1490 |   +1.46  289 |  +20.02  192 |  Davidson
 629  Jalen Jackson             =  +1.60      332  |   +1.08  626 |   +0.51 1035 |  +10.58  684 |  Butler
 630  Matt Able                 =  +1.59      250  |   +1.72  296 |   -0.12 1802 |   +7.44  906 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Aiden Argabright          =  +1.59      295  |   +0.76  878 |   +0.83  721 |   +6.31  987 |  Richmond
 632  Jelani Hamilton           =  +1.59      202  |   +1.87  230 |   -0.28 1973 |   +6.98  937 |  Fla. Atlantic
 633  Tahaad Pettiford          =  +1.59      212  |   +1.51  389 |   +0.07 1548 |  +12.04  585 |  Auburn
 634  Ben Defty                 =  +1.59      178  |   +0.33 1285 |   +1.26  405 |  +17.79  284 |  Arizona St.
 635  M.J. Wardlow              =  +1.59      131  |   +0.78  865 |   +0.80  736 |  +15.42  385 |  Lamar University
 636  Andrew Meadow             =  +1.59      230  |   +1.47  408 |   +0.11 1504 |   +4.68 1132 |  Oregon
 637  BJ Plummer                =  +1.59      191  |   +0.06 1587 |   +1.53  257 |   -0.84 1638 |  North Florida
 638  Niccolo Moretti           =  +1.59      243  |   +1.58  354 |   +0.00 1632 |  +13.28  495 |  Lamar University
 639  Adrian Myers              =  +1.58      257  |   +0.49 1130 |   +1.09  508 |   +7.99  863 |  James Madison
 640  Sam Brown                 =  +1.58      319  |   +0.86  809 |   +0.72  821 |  +12.31  567 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Tyler Perkins             =  +1.57      321  |   -0.06 1718 |   +1.64  222 |   +8.10  856 |  Villanova
 642  Ahmere Carson             =  +1.57      258  |   +1.07  642 |   +0.50 1043 |   -0.09 1566 |  Green Bay
 643  Luke Wilson               =  +1.57      195  |   +0.96  733 |   +0.62  922 |  +10.95  655 |  Syracuse
 644  Davante Hackett           =  +1.57      167  |   +0.72  918 |   +0.85  693 |  +12.32  564 |  Tennessee Tech
 645  Alex Mack                 =  +1.57      163  |   +0.01 1638 |   +1.56  245 |   -1.50 1722 |  Canisius
 646  CJ Brown                  =  +1.56      247  |   +0.62 1015 |   +0.94  616 |  +14.67  424 |  High Point
 647  Ruben Dominguez           =  +1.56      191  |   -0.45 2186 |   +2.01  107 |  +15.99  358 |  Xavier
 648  Jamari McDowell           =  +1.56      251  |   +2.18  152 |   -0.62 2349 |  +12.80  527 |  Wake Forest
 649  AJ Levine                 =  +1.56      127  |   +0.45 1168 |   +1.11  496 |   +8.96  806 |  Penn
 650  Dorian Grosber            =  +1.55      389  |   +1.02  676 |   +0.53 1013 |   +0.08 1544 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Amare Bynum               =  +1.55      318  |   +1.84  240 |   -0.29 1990 |   +8.82  812 |  Ohio St.
 652  Xavier Edmonds            =  +1.55      244  |   +1.12  601 |   +0.43 1127 |  +13.48  484 |  TCU
 653  Drayton Jones             =  +1.55      241  |   +0.82  839 |   +0.73  804 |  +12.81  526 |  Butler
 654  Grant Randall             =  +1.55      282  |   +1.17  573 |   +0.38 1187 |   +7.68  887 |  Dayton
 655  Colben Landrew            =  +1.55      256  |   +0.45 1163 |   +1.10  503 |  +11.50  625 |  UConn
 656  Michael Cooper            =  +1.55      243  |   +1.10  616 |   +0.45 1105 |   +6.03 1025 |  California
 657  Cavin Holden              =  +1.55      236  |   +1.66  320 |   -0.11 1782 |   +1.46 1425 |  Montana St.
 658  Elyjah Freeman            =  +1.55      232  |   +0.71  921 |   +0.83  714 |  +22.30  134 |  Texas
 659  Tariq Francis             =  +1.54      240  |   +1.42  435 |   +0.13 1483 |   +9.46  767 |  Rutgers
 660  Elliot Cadeau             =  +1.54      347  |   +0.31 1316 |   +1.24  415 |   +6.33  985 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Tyler Bike                =  +1.54      336  |   -0.12 1801 |   +1.66  206 |   +0.71 1485 |  New Hampshire
 662  Eli Herbert               =  +1.54      228  |   +1.56  364 |   -0.02 1657 |   +4.53 1150 |  Liberty
 663  King Grace                =  +1.54      184  |   +1.77  279 |   -0.23 1927 |  +11.75  606 |  Mississippi St.
 664  Davion Hill               =  +1.53      219  |   +1.67  312 |   -0.13 1816 |   +9.29  776 |  San Diego
 665  Jevon Hill                =  +1.53      209  |   +1.48  404 |   +0.06 1577 |   +9.22  781 |  San Diego
 666  Kory Mincy                =  +1.53      256  |   +0.52 1102 |   +1.01  569 |  +12.65  539 |  South Carolina
 667  Joshua Dent               =  +1.53      374  |   +1.91  224 |   -0.38 2087 |   +8.73  818 |  Saint Mary's (CA)
 668  Brewer Carruth            =  +1.53      102  |   -0.13 1809 |   +1.66  210 |   +5.53 1065 |  Southern Miss.
 669  Fedor Zugic               =  +1.53      213  |   +0.42 1194 |   +1.11  493 |  +10.59  681 |  Santa Clara
 670  Neiko Mundey              =  +1.52       83  |   +0.62 1019 |   +0.90  654 |  +26.67   53 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  JaQualon "JQ" Roberts     =  +1.52      133  |   +0.45 1170 |   +1.07  522 |  +16.59  338 |  Davidson
 672  Marcis Ponder             =  +1.52      200  |   +0.97  724 |   +0.55 1005 |  +17.11  317 |  Florida St.
 673  Alex Dickeson             =  +1.51      252  |   +0.94  744 |   +0.57  979 |   +7.76  882 |  Colorado
 674  Rashad King               =  +1.51      386  |   +0.74  901 |   +0.77  772 |   -0.05 1560 |  Northeastern
 675  Bubz Alvarez              =  +1.51      187  |   +0.75  890 |   +0.76  784 |   +7.46  904 |  Houston Christian
 676  Josh Gatete               =  +1.50      168  |   +1.19  563 |   +0.32 1257 |   +7.06  929 |  Air Force
 677  CJ Luster                 =  +1.50      256  |   +1.78  275 |   -0.28 1970 |   +9.01  799 |  UNCW
 678  CJ O'Hara                 =  +1.50      266  |   +0.75  888 |   +0.75  788 |  +10.44  699 |  Wright St.
 679  Chadlyn Traylor           =  +1.50      225  |   +0.94  748 |   +0.56  983 |  +12.49  552 |  Wright St.
 680  Brady Dunlap              =  +1.50      163  |   +0.26 1357 |   +1.23  418 |  +10.57  686 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Jordy Barnes              =  +1.49      259  |   +0.68  957 |   +0.81  732 |   +5.16 1090 |  Utah Valley
 682  Michael Zanoni            =  +1.49      367  |   +1.50  398 |   -0.00 1636 |   +3.91 1207 |  Penn
 683  Mervedi Miteo             =  +1.49       88  |   +1.10  615 |   +0.39 1173 |  +17.85  281 |  Rutgers
 684  Gabe Oldham               =  +1.49      175  |   +0.04 1597 |   +1.45  296 |   +2.53 1321 |  Drake
 685  Cooper Bowser             =  +1.49      266  |   -0.10 1776 |   +1.59  233 |  +12.62  540 |  Arkansas
 686  Jaydon Young              =  +1.49      140  |   +0.96  732 |   +0.53 1014 |  +12.04  583 |  North Carolina
 687  Jaxson Thompson           =  +1.49      265  |   +1.64  335 |   -0.15 1839 |   +3.75 1217 |  Rice
 688  Kobe McDowell-White       =  +1.49      267  |   +1.57  359 |   -0.08 1748 |   +5.18 1089 |  Chattanooga
 689  Mekhi Lowery              =  +1.48      219  |   +0.51 1112 |   +0.97  594 |   +8.63  826 |  UIC
 690  Jaquay Randolph           =  +1.48      320  |   +1.23  538 |   +0.26 1332 |   +0.49 1505 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Harry Bates               =  +1.48      173  |   -0.47 2206 |   +1.95  119 |   +0.55 1501 |  Denver
 692  Max Vanlaningham          =  +1.48      100  |   +0.19 1447 |   +1.30  382 |   +4.82 1120 |  Long Beach St.
 693  Lathan Sommerville        =  +1.48      163  |   +1.61  346 |   -0.13 1806 |   +9.30  774 |  Washington
 694  Jacob Dar                 =  +1.48      287  |   +0.77  876 |   +0.71  824 |   +3.35 1259 |  Rice
 695  Mike James                =  +1.48      288  |   -0.32 2031 |   +1.80  156 |  +12.23  571 |  South Fla.
 696  Tylen Riley               =  +1.48      176  |   +0.91  768 |   +0.56  982 |  +12.70  536 |  Cincinnati
 697  Dominik Robinson          =  +1.48      131  |   +1.32  495 |   +0.16 1458 |   +4.36 1165 |  Washington St.
 698  Jan Vide                  =  +1.48       98  |   +0.09 1549 |   +1.38  336 |  +20.41  181 |  Virginia
 699  Arness Lawson             =  +1.48      178  |   +1.03  667 |   +0.45 1104 |  +10.41  701 |  Duquesne
 700  Torian Lee                =  +1.47       93  |   +0.13 1498 |   +1.34  358 |  +10.73  669 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Chuck Bailey III          =  +1.47      202  |   +0.92  757 |   +0.55 1002 |   +8.26  845 |  Delaware
 702  Gicarri Harris            =  +1.47      223  |   +1.54  371 |   -0.07 1740 |   +6.81  948 |  Purdue
 703  Davion Hannah             =  +1.46      116  |   -0.03 1680 |   +1.49  272 |  +19.99  196 |  South Carolina
 704  Josiah Sanders            =  +1.46       99  |   +1.34  483 |   +0.12 1495 |   -0.00 1558 |  Montana
 705  Michael Marcus Jr.        =  +1.45       85  |   +1.03  672 |   +0.42 1131 |  +23.07  113 |  George Mason
 706  Tristian Ford             =  +1.44      284  |   +1.93  209 |   -0.49 2216 |   +7.55  894 |  Dayton
 707  Garrett Johnson           =  +1.43      262  |   +1.84  241 |   -0.41 2113 |  +11.77  605 |  South Fla.
 708  Pop Isaacs                =  +1.43      271  |   +0.33 1293 |   +1.11  491 |   +9.74  742 |  Oklahoma
 709  Jachai Cantave            =  +1.43       78  |   -0.09 1754 |   +1.52  260 |  +10.27  706 |  New Mexico St.
 710  Boden Kapke               =  +1.43      195  |   +1.35  469 |   +0.08 1546 |  +15.96  359 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  LJ Smith                  =  +1.43      159  |   +1.28  513 |   +0.15 1466 |  +12.96  517 |  Ohio St.
 712  Trey McKenney             =  +1.43      367  |   +2.20  145 |   -0.77 2490 |   +5.10 1095 |  Michigan
 713  Frankquon Sherman         =  +1.43      181  |   +0.50 1124 |   +0.92  627 |  +14.83  414 |  High Point
 714  Matthew Willenborg        =  +1.43      201  |   +1.51  393 |   -0.08 1747 |   +6.22 1003 |  Cal St. Fullerton
 715  Xzayvier Brown            =  +1.42      241  |   +0.19 1438 |   +1.23  419 |   +8.27  844 |  Oklahoma
 716  Marley Zeller             =  +1.42      113  |   +0.69  939 |   +0.73  808 |   +9.27  778 |  Cal St. Fullerton
 717  Darren Buchanan Jr.       =  +1.42      232  |   +0.83  835 |   +0.59  949 |   +9.14  787 |  Rutgers
 718  Avantae Parker            =  +1.42      281  |   +0.63 1005 |   +0.79  743 |   -1.22 1687 |  Queens (NC)
 719  Jaden Matingou            =  +1.41      157  |   +0.24 1382 |   +1.17  459 |   +6.35  983 |  Hawaii
 720  Halvine Dzellat           =  +1.41      257  |   +0.13 1508 |   +1.28  389 |  +12.61  542 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Victor Payne              =  +1.41      141  |   +0.88  795 |   +0.53 1019 |   +5.31 1082 |  Central Conn. St.
 722  Ernas Valauskas           =  +1.40      100  |   +0.63  998 |   +0.77  768 |  +11.58  618 |  Dartmouth
 723  Quan Lax                  =  +1.40      142  |   +1.42  436 |   -0.01 1650 |   -1.80 1764 |  North Ala.
 724  Salim London              =  +1.40      319  |   +0.77  875 |   +0.63  911 |   +4.43 1159 |  UAB
 725  David Tubek               =  +1.40      223  |   +0.54 1090 |   +0.86  688 |   -1.63 1740 |  USC Upstate
 726  Alex Wilkins              =  +1.40      247  |   +1.38  456 |   +0.02 1620 |   +6.81  949 |  Kentucky
 727  Uzziah Buntyn             =  +1.40      170  |   +1.65  325 |   -0.25 1949 |   +7.48  903 |  NIU
 728  Joson Sanon               =  +1.40      187  |   +1.34  481 |   +0.05 1580 |  +15.16  401 |  West Virginia
 729  DaKari Spear              =  +1.40      127  |   -1.40 2942 |   +2.80   26 |  +23.67  103 |  Texas Tech
 730  Jonovan Wilkinson         =  +1.40      176  |   +1.17  576 |   +0.23 1360 |   +7.16  925 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Martin Kheil              =  +1.40      153  |   -0.38 2099 |   +1.77  166 |   +7.75  883 |  Iona
 732  Michael Mora              =  +1.39      191  |   +0.76  884 |   +0.64  900 |  +14.26  447 |  Wyoming
 733  Brogan Madson             =  +1.39      181  |   +1.41  439 |   -0.02 1658 |   +6.61  965 |  St. Thomas (MN)
 734  Amarion Dickerson         =  +1.39      207  |   +1.41  442 |   -0.02 1654 |  +10.53  691 |  Grand Canyon
 735  Jermaine Washington       =  +1.39      259  |   +0.69  943 |   +0.70  841 |   -2.35 1816 |  New Mexico St.
 736  B.J. Edwards              =  +1.39      278  |   +1.37  459 |   +0.01 1623 |   +8.91  808 |  Oklahoma
 737  Amael L'Etang             =  +1.39      251  |   +0.80  852 |   +0.59  957 |   +7.74  884 |  Dayton
 738  Gus Yalden                =  +1.39       78  |   +0.28 1339 |   +1.10  499 |  +12.33  562 |  Vermont
 739  Nils Cooper               =  +1.38      211  |   +0.10 1540 |   +1.28  388 |   +5.31 1081 |  UC Irvine
 740  Elijah Jones              =  +1.38      196  |   +0.33 1287 |   +1.06  537 |  +15.52  381 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Devin Royal               =  +1.38      314  |   +0.49 1128 |   +0.89  668 |   +8.75  817 |  Villanova
 742  Pietro Iannuzzi           =  +1.38       77  |   +0.31 1311 |   +1.07  525 |  +12.50  551 |  CSU Bakersfield
 743  Jojo McIver               =  +1.38      219  |   +0.30 1324 |   +1.08  518 |   +5.11 1094 |  Colorado St.
 744  Khoi Thurmon              =  +1.37      137  |   +0.08 1573 |   +1.30  379 |  +10.25  709 |  Old Dominion
 745  Kam Craft                 =  +1.37      326  |   +1.43  427 |   -0.06 1719 |   +8.29  842 |  Georgia Tech
 746  Malik Reneau              =  +1.37      190  |   +1.20  557 |   +0.17 1428 |  +18.54  244 |  Miami (FL)
 747  Arne Osojnik              =  +1.37      105  |   -0.28 1981 |   +1.65  214 |   +1.93 1378 |  Northwestern St.
 748  Tunde Vahlberg Fasasi     =  +1.37      219  |   +0.69  946 |   +0.68  852 |  +11.94  587 |  New Mexico
 749  Ben Bradford              =  +1.37      261  |   +0.69  947 |   +0.68  850 |   +4.73 1129 |  Col. of Charleston
 750  Drew Cooper               =  +1.37      131  |   +0.86  808 |   +0.51 1039 |   -2.40 1820 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Braeden Shrewsberry       =  +1.37      337  |   +2.05  182 |   -0.68 2409 |  +10.58  683 |  Notre Dame
 752  Isaiah Elohim             =  +1.37      204  |   +1.14  590 |   +0.22 1364 |  +10.98  654 |  Virginia Tech
 753  Hayden Tibbits            =  +1.37      341  |   +1.29  509 |   +0.07 1553 |   +3.78 1214 |  St. Thomas (MN)
 754  Cooper Campbell           =  +1.36      250  |   +1.44  423 |   -0.07 1738 |   +3.97 1197 |  Liberty
 755  Jaxon Johnson             =  +1.36      135  |   +0.75  889 |   +0.61  925 |   +8.23  848 |  Utah
 756  Tanner Davis              =  +1.36       93  |   +1.09  625 |   +0.28 1307 |  +12.97  515 |  Utah Valley
 757  Willie Piggott Jr         =  +1.36       79  |   +0.55 1084 |   +0.81  728 |   +7.18  922 |  Troy
 758  Taylor Bol Bowen          =  +1.36      122  |   +0.99  699 |   +0.37 1197 |  +12.58  545 |  Oregon
 759  Rob Dockery               =  +1.36      216  |   +0.20 1434 |   +1.16  466 |   +6.13 1013 |  La Salle
 760  Efe Demirel               =  +1.36      231  |   +0.49 1137 |   +0.87  677 |  +11.78  604 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Austin Parks              =  +1.36      225  |   +0.36 1253 |   +1.00  577 |   +4.45 1157 |  Toledo
 762  Caden Wilkins             =  +1.35      187  |   +1.48  402 |   -0.13 1814 |   +5.88 1033 |  St. Thomas (MN)
 763  Donovan Criss             =  +1.35      145  |   +0.35 1263 |   +1.00  570 |  +13.80  471 |  UTEP
 764  Michael Phillips II       =  +1.35      123  |   +0.68  951 |   +0.67  870 |  +22.60  127 |  Marquette
 765  London Praytor            =  +1.35      111  |   +0.11 1531 |   +1.24  411 |   +4.71 1130 |  Montana St.
 766  Christian Reeves          =  +1.35      103  |   +1.57  360 |   -0.22 1905 |  +18.01  271 |  Kansas
 767  Jimmie Williams           =  +1.35      198  |   +0.91  776 |   +0.45 1108 |   +9.99  725 |  Ohio St.
 768  Trey Pearson              =  +1.35      107  |   -0.06 1716 |   +1.41  316 |  +20.37  184 |  High Point
 769  Kavien Jones              =  +1.35      114  |   +0.79  858 |   +0.56  987 |   +5.19 1087 |  Tennessee St.
 770  EJ Horton                 =  +1.35      103  |   -1.06 2709 |   +2.41   54 |  +14.38  439 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Riccardo Greppi           =  +1.35      153  |   -0.22 1910 |   +1.56  243 |   +1.02 1455 |  Sam Houston
 772  Gavin Gores               =  +1.34      179  |   -0.19 1878 |   +1.54  252 |  +14.70  419 |  Wyoming
 773  Troy Plumtree             =  +1.34      117  |   +2.08  172 |   -0.74 2460 |   +0.43 1519 |  Cal Poly
 774  Kennard Davis Jr.         =  +1.34      275  |   +0.42 1188 |   +0.92  634 |  +14.59  432 |  Missouri
 775  Jacob Bannarbie           =  +1.34      224  |   +0.45 1162 |   +0.89  670 |   +8.75  816 |  Providence
 776  Malachi Moreno            =  +1.34      251  |   +2.41  105 |   -1.07 2741 |   +7.00  932 |  Kentucky
 777  Ryan Jackson, Jr.         =  +1.33      109  |   +0.93  753 |   +0.40 1157 |  +12.73  532 |  UTEP
 778  Uriyah Rojas              =  +1.33      214  |   +1.37  461 |   -0.03 1678 |  +13.45  486 |  Wyoming
 779  Kobi Williams             =  +1.33      197  |   +0.92  767 |   +0.41 1142 |   +9.13  789 |  Tulsa
 780  Nathan De Sousa           =  +1.33      146  |   +1.83  247 |   -0.50 2230 |  +11.07  648 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Bruno Alocen              =  +1.33      141  |   +0.22 1403 |   +1.10  497 |   +5.83 1038 |  Valparaiso
 782  Beau Billingsley          =  +1.33      121  |   -0.30 2000 |   +1.62  225 |   +4.33 1168 |  A&M-Corpus Christi
 783  Will Shaver               =  +1.33      193  |   +0.71  926 |   +0.62  921 |   +2.78 1304 |  Samford
 784  Jonah Butler              =  +1.32       95  |   +0.36 1250 |   +0.96  596 |  +15.25  395 |  Stony Brook
 785  Kaleb Banks               =  +1.32      136  |   -0.08 1749 |   +1.41  317 |  +10.32  704 |  Tulsa
 786  Christian Martin          =  +1.32       97  |   +0.51 1119 |   +0.81  731 |   +8.32  840 |  Massachusetts
 787  Elijah Price              =  +1.32      271  |   +1.00  694 |   +0.31 1265 |   +9.98  726 |  Nevada
 788  Montana Wheeler           =  +1.31      147  |   +1.10  614 |   +0.21 1380 |   +5.13 1093 |  Kansas St.
 789  Rene D'Amelio             =  +1.31      163  |   +0.25 1372 |   +1.06  528 |   +4.03 1193 |  California Baptist
 790  Caden Powell              =  +1.31      190  |   +0.64  996 |   +0.67  866 |  +13.08  509 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Josh Irving               =  +1.31      141  |   -0.07 1732 |   +1.38  341 |  +18.66  238 |  Texas A&M
 792  Brad Longcor III          =  +1.30      281  |   +1.47  405 |   -0.17 1863 |   +8.17  852 |  Santa Clara
 793  Gabriel Landeira          =  +1.30      134  |   +0.96  728 |   +0.34 1233 |  +15.57  378 |  Georgetown
 794  Reid Cason                =  +1.29      132  |   +0.57 1068 |   +0.73  810 |  +11.86  598 |  UTEP
 795  Rolyns Aligbe             =  +1.29      165  |   -0.23 1927 |   +1.52  259 |  +15.06  410 |  Xavier
 796  Stas Sivka                =  +1.29      155  |   +1.05  655 |   +0.24 1344 |   +4.61 1139 |  William & Mary
 797  AJ Bates                  =  +1.29      114  |   +0.17 1463 |   +1.12  484 |  +21.78  147 |  Utah St.
 798  Chaz Watson               =  +1.29      223  |   +1.21  551 |   +0.07 1552 |   +7.93  866 |  Arkansas St.
 799  Eli Shetlar               =  +1.29      177  |   +0.11 1525 |   +1.17  461 |   +4.04 1192 |  Drake
 800  Kolton Mitchell           =  +1.28      228  |   +1.52  387 |   -0.24 1933 |   +7.00  930 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Rashaud Marshall          =  +1.28      144  |   +0.19 1436 |   +1.08  512 |   -0.84 1639 |  Austin Peay
 802  JRob Croy                 =  +1.28      185  |   +1.66  321 |   -0.38 2088 |  +17.18  313 |  Arizona St.
 803  Parker Robinson           =  +1.28      115  |   +1.12  610 |   +0.16 1450 |  +21.09  161 |  Oklahoma St.
 804  Jevon Porter              =  +1.27      312  |   +1.45  419 |   -0.17 1862 |   +4.79 1122 |  LMU (CA)
 805  Logan Imes                =  +1.27      227  |   +0.33 1292 |   +0.95  611 |   +9.93  729 |  Notre Dame
 806  Dallas Washington         =  +1.27      117  |   -0.16 1846 |   +1.43  305 |   +4.36 1163 |  UC Riverside
 807  Aaron McBride             =  +1.27      251  |   +0.33 1290 |   +0.94  617 |   +6.17 1008 |  LMU (CA)
 808  Justin Kirby              =  +1.27      205  |   +0.39 1221 |   +0.87  678 |  +10.30  705 |  Miami (OH)
 809  Brayden O'Connor          =  +1.26      290  |   -0.48 2212 |   +1.74  181 |  +13.49  483 |  George Mason
 810  Kaia Isaac                =  +1.26      178  |   -0.47 2205 |   +1.74  184 |   +0.48 1508 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Evan Chatman              =  +1.26      170  |   -0.83 2522 |   +2.09   85 |  +14.61  431 |  Baylor
 812  Braeden Carrington        =  +1.26      281  |   +0.91  771 |   +0.35 1211 |   +6.09 1019 |  Wisconsin
 813  Joaquim Boumtje Boumtje   =  +1.26      231  |   +0.20 1431 |   +1.06  527 |  +11.92  591 |  Duke
 814  Armandas Bancevicius      =  +1.26      120  |   +0.18 1449 |   +1.08  514 |   +9.01  798 |  UT Martin
 815  Shane Kirker              =  +1.26      203  |   +1.22  543 |   +0.04 1589 |   -3.86 1959 |  Mercyhurst
 816  Andrew Alekseyenko        =  +1.26      234  |   +0.11 1533 |   +1.15  469 |   +1.22 1436 |  Colgate
 817  Caleb Foster              =  +1.26      210  |   +0.54 1089 |   +0.72  819 |  +11.57  619 |  Duke
 818  Ilia Ermakov              =  +1.26      272  |   +1.06  646 |   +0.20 1391 |  +10.53  690 |  St. Bonaventure
 819  Qayden Samuels            =  +1.26      203  |   +1.29  508 |   -0.04 1683 |   +5.48 1070 |  Alabama
 820  Dylan Ducommun            =  +1.26      204  |   +0.63  999 |   +0.62  918 |   -2.39 1819 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Mark Morano               =  +1.26      163  |   +0.47 1142 |   +0.78  756 |  +15.61  375 |  Syracuse
 822  Jayden Tyler              =  +1.26      120  |   +0.22 1409 |   +1.04  547 |   +4.32 1169 |  Youngstown St.
 823  Samis Calderon            =  +1.25      242  |   +0.01 1644 |   +1.25  406 |   +9.62  750 |  Butler
 824  Joah Chappelle            =  +1.25      163  |   +0.52 1103 |   +0.73  805 |   +4.73 1128 |  Tulane
 825  Kayde Dotson              =  +1.25      120  |   +0.24 1388 |   +1.02  562 |   +3.19 1275 |  UC San Diego
 826  Deron Rippey Jr.          =  +1.25      109  |   -0.16 1843 |   +1.41  315 |  +17.29  308 |  Duke
 827  Lachlan Crate             =  +1.25      214  |   -0.17 1850 |   +1.42  311 |  +18.53  246 |  Murray St.
 828  Peteris Pinnis            =  +1.25      105  |   +0.26 1358 |   +0.98  586 |  +19.68  208 |  Oregon St.
 829  Justin Begg               =  +1.24      202  |   +0.84  829 |   +0.41 1148 |   -1.30 1699 |  Sam Houston
 830  Noah Barnett              =  +1.24      257  |   +2.06  180 |   -0.82 2531 |   -0.51 1606 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Fynn Lastring             =  +1.24      137  |   +0.71  924 |   +0.53 1018 |   +9.28  777 |  New Mexico
 832  Vaughn Weems              =  +1.24      253  |   +0.96  726 |   +0.27 1313 |  +10.07  720 |  Nevada
 833  Ted Neal                  =  +1.23      153  |   +0.16 1473 |   +1.07  519 |   +4.23 1177 |  App State
 834  Anthony Brown Jr          =  +1.23      160  |   +0.04 1607 |   +1.19  442 |  +19.53  214 |  Vanderbilt
 835  Marqus Marion             =  +1.23      207  |   +0.32 1303 |   +0.91  639 |   +3.20 1274 |  ETSU
 836  Kyran Tilley              =  +1.23      260  |   +0.04 1602 |   +1.19  444 |   +5.39 1076 |  Louisiana Tech
 837  Sir Issac Herron          =  +1.23      101  |   +0.50 1123 |   +0.73  811 |   +5.69 1056 |  Temple
 838  Luca Vincini              =  +1.23      120  |   +0.06 1590 |   +1.17  460 |  +13.39  489 |  San Diego St.
 839  Mouhamed Sylla            =  +1.23      180  |   +0.67  965 |   +0.56  993 |  +13.34  491 |  West Virginia
 840  Austin Herro              =  +1.23      175  |   +1.07  638 |   +0.16 1454 |   +4.22 1179 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Lase Olalere              =  +1.22      234  |   +0.12 1520 |   +1.11  494 |   +2.56 1318 |  Charleston So.
 842  Drae Vasser               =  +1.22       80  |   +0.52 1101 |   +0.69  842 |   +3.96 1198 |  Eastern Ky.
 843  Paulius Murauskas         =  +1.21      354  |   +0.97  715 |   +0.24 1345 |  +12.42  556 |  Arizona St.
 844  Adrian Wooley             =  +1.21      289  |   +1.54  373 |   -0.33 2039 |   +6.29  989 |  Louisville
 845  Jayden Riley              =  +1.21      104  |   +0.30 1323 |   +0.91  642 |   +3.47 1249 |  SIUE
 846  Brandon Fussell           =  +1.21      112  |   +1.30  500 |   -0.09 1767 |   +5.60 1061 |  Samford
 847  Damarien Yates            =  +1.21      116  |   -0.05 1706 |   +1.26  402 |   -1.05 1666 |  North Ala.
 848  Seven Spurlock            =  +1.21      117  |   +1.35  480 |   -0.14 1824 |   +5.50 1068 |  Oregon
 849  William Whorton           =  +1.21      101  |   +1.10  617 |   +0.11 1509 |   +9.61  753 |  Memphis
 850  Shane Cherry              =  +1.21      208  |   +0.88  793 |   +0.32 1250 |   -1.29 1697 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Kayvaun Mulready          =  +1.20      321  |   +2.16  157 |   -0.95 2650 |  +12.07  582 |  Georgetown
 852  Jalen Haralson            =  +1.20      167  |   +1.45  417 |   -0.25 1945 |   +8.56  830 |  Tennessee
 853  Corneilous Williams       =  +1.20      157  |   +2.43  101 |   -1.23 2861 |   +5.18 1088 |  Memphis
 854  Maxim Klitschko           =  +1.20      143  |   +0.65  979 |   +0.55 1004 |   +7.61  890 |  East Carolina
 855  Kyle Jorgensen            =  +1.20      290  |   +0.30 1327 |   +0.90  652 |   +4.14 1185 |  Colorado St.
 856  Miles Rubin               =  +1.20      223  |   +0.35 1266 |   +0.85  696 |   +9.85  735 |  Tennessee
 857  Timothy Bollin            =  +1.20      255  |   -0.02 1664 |   +1.21  421 |   +2.38 1339 |  Brown
 858  TJ Drain                  =  +1.20      110  |   +1.01  684 |   +0.18 1409 |   +7.92  871 |  Liberty
 859  Isaiah Johnson-Arigu      =  +1.20      236  |   +1.69  304 |   -0.49 2223 |   -2.98 1878 |  UNI
 860  Peyton McCollum           =  +1.20      126  |   +1.68  307 |   -0.48 2210 |  +17.32  306 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jaidyn Coon               =  +1.19       88  |   +0.75  886 |   +0.44 1116 |  +20.48  179 |  Iowa
 862  Jordan Smith Jr           =  +1.19      275  |   +1.86  234 |   -0.67 2393 |   +9.46  766 |  Arkansas
 863  Anthony Nimani            =  +1.19      246  |   +0.41 1207 |   +0.78  755 |   +5.60 1060 |  Cornell
 864  Malik Mack                =  +1.19      340  |   +0.70  936 |   +0.49 1060 |   +6.45  975 |  Providence
 865  Myles Rigsby              =  +1.19      229  |   -0.23 1926 |   +1.41  313 |   +8.21  850 |  Tulsa
 866  Kendyl Sanders            =  +1.19       97  |   +1.17  575 |   +0.02 1616 |  +15.87  362 |  Mississippi St.
 867  Will Garlock              =  +1.18      154  |   +0.57 1067 |   +0.62  923 |   +6.79  952 |  Wisconsin
 868  Desmond Kent Jr.          =  +1.18      148  |   +0.92  759 |   +0.26 1328 |   +0.45 1514 |  A&M-Corpus Christi
 869  Bubu Benjamin             =  +1.18      225  |   +0.32 1305 |   +0.86  689 |   +8.02  861 |  Old Dominion
 870  Tyler Doyle               =  +1.17      328  |   +1.01  686 |   +0.16 1446 |   -4.40 2009 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Tanner Toolson            =  +1.17      269  |   +2.01  195 |   -0.84 2556 |  +12.58  544 |  TCU
 872  Vincent Neugebauer        =  +1.17      219  |   -0.16 1847 |   +1.33  363 |   +3.66 1225 |  Belmont
 873  Blake Buchanan            =  +1.17      171  |   -0.59 2324 |   +1.76  174 |  +15.82  363 |  Iowa St.
 874  Bangot Dak                =  +1.17      148  |   +0.44 1171 |   +0.72  817 |  +20.25  188 |  Vanderbilt
 875  Jack Janicki              =  +1.17      104  |   +0.71  920 |   +0.45 1099 |  +13.50  482 |  Wisconsin
 876  Caleb Embeya              =  +1.16      176  |   +1.08  630 |   +0.08 1534 |   +8.06  859 |  Towson
 877  Ven-Allen Lubin           =  +1.16      285  |   +0.97  721 |   +0.19 1399 |  +12.34  561 |  NC State
 878  Xabi Lopez                =  +1.16       80  |   +1.44  421 |   -0.28 1975 |   +7.32  914 |  Abilene Christian
 879  RaSheed Jones             =  +1.16      160  |   +0.56 1071 |   +0.60  944 |   +9.66  747 |  Rutgers
 880  Kruz McClure              =  +1.16      221  |   -0.81 2510 |   +1.97  115 |  +13.96  465 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Jalen Pitre               =  +1.16      123  |   +0.89  790 |   +0.27 1312 |   -0.77 1636 |  Buffalo
 882  Zach Halligan             =  +1.15      148  |   -0.16 1848 |   +1.31  373 |  +10.58  682 |  Akron
 883  Jaylen Benard             =  +1.15      290  |   +0.79  854 |   +0.36 1208 |   +1.49 1424 |  Longwood
 884  Kevin Patton Jr.          =  +1.15      200  |   +1.15  587 |   -0.00 1640 |   -5.07 2067 |  Bethune-Cookman
 885  Jeremiah Jackson          =  +1.14      294  |   +1.39  449 |   -0.24 1940 |   +6.18 1007 |  Southern Ill.
 886  Riley Kugel               =  +1.14      228  |   +1.55  369 |   -0.40 2105 |   +8.69  822 |  UCF
 887  Landon Vanderwarker       =  +1.14      140  |   -0.65 2370 |   +1.79  160 |   +5.45 1071 |  Kent St.
 888  Tamiel Green              =  +1.14      149  |   +0.89  788 |   +0.25 1336 |   -0.47 1602 |  Northern Ariz.
 889  Nick Allen                =  +1.14       87  |   +0.58 1058 |   +0.56  984 |   +8.69  821 |  Illinois St.
 890  Trent Mosquera            =  +1.14      251  |   +0.51 1116 |   +0.63  913 |   +8.17  853 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Beckett Currie            =  +1.14      313  |   +0.82  837 |   +0.32 1258 |   +0.18 1538 |  Lafayette
 892  Isaiah Brown              =  +1.14      101  |   +0.72  916 |   +0.42 1137 |   +7.93  870 |  Howard
 893  Arrinten Page             =  +1.14      194  |   +0.29 1335 |   +0.85  703 |   +7.90  872 |  Providence
 894  Brian Harris              =  +1.14       97  |   +0.47 1144 |   +0.66  876 |   +4.51 1153 |  South Carolina St.
 895  Augustinas Kiudulas       =  +1.13      195  |   -0.61 2339 |   +1.74  180 |   +7.37  908 |  Western Mich.
 896  Teagan Moore              =  +1.13      247  |   +0.19 1440 |   +0.94  614 |   +0.66 1492 |  Western Ky.
 897  Samson Aletan             =  +1.13       86  |   -0.25 1957 |   +1.38  335 |  +13.59  479 |  Providence
 898  Darnell Lloyd IV          =  +1.13      153  |   -0.84 2527 |   +1.97  117 |   +5.64 1058 |  Boston U.
 899  Obinna Ekezie Jr.         =  +1.13      141  |   +0.49 1129 |   +0.64  905 |   +9.54  760 |  Louisville
 900  Owen Freeman              =  +1.12      126  |   +2.03  190 |   -0.90 2599 |  +12.52  550 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Luke Laczkowski           =  +1.12       87  |   +0.31 1318 |   +0.82  726 |  +15.67  369 |  Saint Louis
 902  Kenyon Giles              =  +1.12      259  |   +1.35  473 |   -0.23 1925 |  +11.59  616 |  Wichita St.
 903  Isaac Hawkins             =  +1.12      161  |   +1.25  527 |   -0.13 1810 |   +4.52 1152 |  Utah Valley
 904  Kachi Nzeh                =  +1.11      220  |   +0.29 1336 |   +0.83  720 |   +4.53 1149 |  Delaware
 905  Peyton Marshall           =  +1.11      109  |   +0.96  730 |   +0.15 1459 |  +13.18  503 |  Charlotte
 906  Aden Holloway             =  +1.11      241  |   +1.02  678 |   +0.09 1524 |   +2.51 1322 |  Alabama
 907  Roman Domon               =  +1.11      378  |   +0.37 1240 |   +0.74  794 |  +16.37  346 |  Murray St.
 908  Kenyon DeMuynck           =  +1.11      200  |   +1.15  588 |   -0.04 1690 |   -3.97 1970 |  Idaho St.
 909  Josiah Sanders            =  +1.11      253  |   +0.26 1364 |   +0.85  700 |   +6.38  978 |  Colorado
 910  Khaafiq Myers             =  +1.11      299  |   +0.52 1105 |   +0.59  956 |   +5.87 1036 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Panagiotis Pagonis        =  +1.11      192  |   +0.70  931 |   +0.40 1158 |   +1.54 1420 |  Drexel
 912  Austin Swartz             =  +1.11      278  |   +0.35 1267 |   +0.76  778 |   +5.44 1072 |  Creighton
 913  Zach Clemence             =  +1.10      208  |   +1.22  546 |   -0.11 1784 |  +13.27  498 |  Texas A&M
 914  Devin Williams            =  +1.10      181  |   +0.65  981 |   +0.46 1092 |  +11.28  632 |  Seton Hall
 915  Petar Majstorovic         =  +1.10      267  |   +0.99  703 |   +0.11 1502 |   +4.77 1124 |  Pepperdine
 916  Jack Benter               =  +1.10      243  |   +0.81  842 |   +0.29 1298 |   +6.07 1020 |  Purdue
 917  Keoni Sacco               =  +1.10       85  |   +1.28  512 |   -0.19 1878 |  +13.29  494 |  Saint Joseph's
 918  Taj Au-Duke               =  +1.10      298  |   +0.31 1315 |   +0.79  746 |  +10.00  724 |  St. Bonaventure
 919  Isaiah Lewis              =  +1.10      132  |   -0.05 1704 |   +1.15  472 |   +1.83 1389 |  A&M-Corpus Christi
 920  Jeremiah Cherry           =  +1.09      225  |   +1.43  428 |   -0.34 2044 |  +10.66  674 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Luke Winkel               =  +1.09      241  |   +0.95  735 |   +0.14 1471 |   +2.31 1346 |  North Dakota
 922  Sader Servilus            =  +1.09       92  |   +0.33 1288 |   +0.77  775 |   +6.47  972 |  Valparaiso
 923  LeJuan Watts              =  +1.09      285  |   +0.92  764 |   +0.18 1424 |   +6.13 1015 |  Washington
 924  Kaden Johnson             =  +1.09      168  |   +0.20 1422 |   +0.89  669 |   +3.57 1235 |  Eastern Mich.
 925  Cam Miles                 =  +1.09      302  |   +1.36  464 |   -0.27 1964 |   +2.39 1336 |  UNLV
 926  Morris Ugusuk             =  +1.09      204  |   +1.23  537 |   -0.14 1825 |   +7.59  891 |  Stony Brook
 927  Boubacar Djigo            =  +1.08      112  |   +0.32 1297 |   +0.76  783 |  +11.07  645 |  Marshall
 928  Mason Klabo               =  +1.08      195  |   +1.50  395 |   -0.42 2126 |   +3.39 1255 |  Illinois St.
 929  Keelan Steele             =  +1.08      108  |   +0.64  997 |   +0.45 1109 |   +4.15 1184 |  Mercer
 930  Damien Mayo Jr.           =  +1.08      272  |   +1.18  571 |   -0.10 1770 |   +6.84  945 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Colin White               =  +1.08      107  |   +0.27 1350 |   +0.81  733 |  +10.77  666 |  Akron
 932  Daniel Jacobsen           =  +1.08      287  |   +1.01  689 |   +0.07 1556 |   +4.76 1126 |  Purdue
 933  Dylan Williamson          =  +1.08      259  |   +0.40 1217 |   +0.68  861 |  +14.08  453 |  Rhode Island
 934  Bryce Slay                =  +1.08      321  |   +0.65  982 |   +0.43 1128 |   +6.47  973 |  Marshall
 935  Acen Jimenez              =  +1.08      118  |   +0.90  778 |   +0.17 1432 |   +6.16 1010 |  Dartmouth
 936  Jemai Lake                =  +1.07      129  |   +0.88  792 |   +0.19 1402 |  +18.66  237 |  Oregon St.
 937  Caleb Steger              =  +1.07       87  |   +0.80  849 |   +0.27 1319 |  +17.14  315 |  Texas St.
 938  Eric Michaels             =  +1.07      215  |   +0.25 1378 |   +0.82  722 |   +0.44 1516 |  American
 939  Jerrin Samuel             =  +1.07      113  |   +0.16 1467 |   +0.90  653 |  +10.64  677 |  Furman
 940  Chansey Willis Jr.        =  +1.07      253  |   +0.74  904 |   +0.33 1242 |   +1.44 1426 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Hunter Harding            =  +1.07      128  |   +1.41  438 |   -0.35 2055 |   +0.36 1527 |  Elon
 942  Vincent Delano            =  +1.06      190  |   +0.73  907 |   +0.33 1247 |   -3.99 1971 |  Northern Colo.
 943  Brock Mendoza             =  +1.06      152  |   +0.95  741 |   +0.11 1503 |   -0.99 1658 |  Central Mich.
 944  Nick Townsend             =  +1.06      350  |   +0.60 1039 |   +0.46 1081 |   +7.35  909 |  Stanford
 945  Dax Hall                  =  +1.06      153  |   +1.78  271 |   -0.72 2443 |  +13.59  480 |  New Mexico
 946  Ryan Beasley              =  +1.06      334  |   +0.74  895 |   +0.31 1260 |   +5.90 1032 |  Washington
 947  Xavier Amos               =  +1.06      109  |   -0.24 1941 |   +1.30  381 |   +9.13  790 |  Loyola Chicago
 948  Javan Simmons             =  +1.06      240  |   +0.98  714 |   +0.08 1540 |   +5.35 1077 |  Ohio
 949  Kaden House               =  +1.05      231  |   +1.08  631 |   -0.03 1667 |   +4.54 1146 |  Maryland
 950  Zoom Diallo               =  +1.05      251  |   +0.42 1197 |   +0.64  904 |   +6.72  959 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Rob Lee Jr.               =  +1.05      196  |   +0.69  940 |   +0.36 1206 |   +6.11 1018 |  Western Mich.
 952  Jaden Daughtry            =  +1.05      180  |   +0.72  915 |   +0.33 1243 |   +7.96  865 |  Stony Brook
 953  Gavin Ripp                =  +1.05      253  |   +0.64  988 |   +0.41 1147 |   +4.84 1118 |  Pacific
 954  Kanaan Carlyle            =  +1.05      303  |   +0.96  725 |   +0.08 1535 |   +4.29 1170 |  Fla. Atlantic
 955  Jalen Vazquez             =  +1.05      228  |   +0.95  738 |   +0.10 1519 |   +3.91 1206 |  Lehigh
 956  Parker Jones              =  +1.05      257  |   +1.62  340 |   -0.57 2306 |   -0.33 1589 |  Colgate
 957  Trevon Carter-Givens      =  +1.04       92  |   -0.36 2086 |   +1.40  319 |  +13.96  466 |  Creighton
 958  Noah Meeusen              =  +1.04      239  |   +0.93  749 |   +0.11 1508 |  +12.40  557 |  DePaul
 959  Justin Román              =  +1.04      182  |   -0.04 1686 |   +1.08  517 |   +5.88 1034 |  FIU
 960  Sage Mateo                =  +1.04       82  |   +0.71  925 |   +0.33 1245 |   +9.72  743 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Jayson Petty              =  +1.04      233  |   +0.28 1342 |   +0.76  782 |   -2.24 1805 |  Central Mich.
 962  Reid Ducharme             =  +1.03      304  |   +1.52  388 |   -0.48 2209 |   +4.74 1127 |  Siena
 963  Jaylen Harrell            =  +1.03      282  |   +2.07  178 |   -1.04 2717 |   -1.10 1670 |  Washington St.
 964  Preston Fowler            =  +1.03      300  |   +1.79  268 |   -0.76 2479 |   +6.37  980 |  James Madison
 965  Kamden McGilveary         =  +1.03      141  |   +1.17  574 |   -0.15 1833 |   -2.10 1791 |  Ball St.
 966  Korbin Dixon              =  +1.02       75  |   -0.27 1973 |   +1.29  385 |   +6.43  977 |  Elon
 967  Luka Savanovic            =  +1.01       97  |   +0.57 1062 |   +0.44 1112 |   +4.56 1143 |  Campbell
 968  Trevor Mullin             =  +1.01      314  |   +1.13  595 |   -0.12 1798 |   -2.73 1852 |  Yale
 969  Billy White III           =  +1.01      204  |   +1.73  292 |   -0.72 2437 |  +11.92  592 |  SMU
 970  Camden Heide              =  +1.01      227  |   +1.00  696 |   +0.01 1624 |  +10.26  708 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Alonzo Dodd               =  +1.01      266  |   +1.13  597 |   -0.12 1801 |   -5.15 2075 |  East Texas A&M
 972  Cedric Taylor III         =  +1.01      314  |   -0.33 2043 |   +1.34  360 |   +2.81 1300 |  Howard
 973  Conrad Luczynski          =  +1.01      131  |   +0.64  985 |   +0.36 1200 |   -2.26 1807 |  Central Mich.
 974  Jeremiah Jones            =  +1.00      191  |   +1.03  661 |   -0.03 1670 |  +13.41  488 |  Lamar University
 975  Jasai Miles               =  +1.00      311  |   +0.61 1026 |   +0.39 1169 |   +4.08 1188 |  LMU (CA)
 976  Walter Campbell           =  +0.99       90  |   +0.18 1455 |   +0.81  729 |   -0.90 1646 |  LSU New Orleans
 977  Onyx Nnani                =  +0.99      271  |   -0.38 2101 |   +1.37  346 |   -2.54 1833 |  Bryant
 978  Taj Manning               =  +0.98      131  |   +0.13 1503 |   +0.85  695 |  +17.43  300 |  Iowa St.
 979  Seydina N'Diaye           =  +0.98      171  |   +0.11 1526 |   +0.87  683 |   +5.74 1050 |  FIU
 980  Roddie Anderson III       =  +0.98      243  |   +0.20 1429 |   +0.78  761 |  +11.19  638 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Foday Sheriff             =  +0.98      189  |   +1.62  339 |   -0.65 2377 |   -5.06 2063 |  Chicago St.
 982  Tama Isaac                =  +0.98      222  |   -0.09 1753 |   +1.06  530 |   +3.95 1199 |  UC Irvine
 983  Elton James               =  +0.98      131  |   +1.06  643 |   -0.09 1760 |   +3.60 1230 |  Ga. Southern
 984  Spencer Mahoney           =  +0.97      108  |   +0.29 1329 |   +0.68  854 |   +0.36 1526 |  Denver
 985  Isaiah Williams           =  +0.97      133  |   +0.34 1280 |   +0.64  899 |  +10.15  714 |  Wright St.
 986  Gabe Weis                 =  +0.97      120  |   +0.85  818 |   +0.12 1490 |   +3.43 1252 |  Western Ky.
 987  Kris Keinys               =  +0.97      136  |   +0.41 1204 |   +0.56  985 |   +8.69  823 |  Houston Christian
 988  Nino Carter-Smith         =  +0.97       89  |   +0.89  786 |   +0.08 1539 |   +7.53  895 |  NIU
 989  Max Pikaar                =  +0.97      271  |   +0.67  972 |   +0.30 1275 |   +6.13 1014 |  Southern Ill.
 990  Robert Vaihola            =  +0.97      269  |   +0.33 1284 |   +0.64  903 |   +7.17  924 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Milan Momcilovic          =  +0.96      320  |   +1.19  564 |   -0.23 1916 |   +4.85 1116 |  Kentucky
 992  Hayden Jones              =  +0.96      107  |   +0.48 1138 |   +0.47 1070 |   +5.71 1055 |  Wisconsin
 993  Macon Emory               =  +0.95      162  |   +0.51 1121 |   +0.45 1106 |   +9.65  749 |  Tulsa
 994  Diego Trejo-Delgado       =  +0.95      129  |   +0.55 1080 |   +0.40 1162 |   +2.12 1365 |  Idaho
 995  Ben Oosterbaan            =  +0.95      195  |   -0.24 1939 |   +1.18  451 |   +8.18  851 |  San Francisco
 996  Isaiah Sy                 =  +0.95      185  |   -0.82 2515 |   +1.77  171 |   +9.93  730 |  San Diego St.
 997  Yonatan Levy              =  +0.95      189  |   +0.66  978 |   +0.29 1294 |   +4.99 1103 |  Chattanooga
 998  Lazar Milosevic           =  +0.95      176  |   +1.70  301 |   -0.76 2476 |   +1.73 1402 |  Longwood
 999  Jeremiah Davis            =  +0.94      204  |   +1.93  210 |   -0.99 2679 |   +0.16 1539 |  Montana St.
1000  Aginaldo Neto             =  +0.94      320  |   +0.87  802 |   +0.07 1554 |   +7.00  933 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Aidan McDowell            =  +0.94      252  |   +0.47 1149 |   +0.47 1076 |   -2.09 1790 |  Sam Houston
1002  Emmanuel Innocenti        =  +0.93      152  |   +0.26 1355 |   +0.67  872 |  +11.10  644 |  Arizona St.
1003  Diing Maiwen              =  +0.93       95  |   +0.34 1277 |   +0.59  948 |   +2.37 1340 |  FDU
1004  Derek Rollins             =  +0.93      110  |   +0.60 1032 |   +0.33 1246 |   -1.08 1668 |  Lindenwood
1005  Matthieu Biembongo        =  +0.93      112  |   -1.00 2661 |   +1.93  124 |   -0.22 1579 |  Western Ill.
1006  TreVaun Clark             =  +0.93      117  |   +0.29 1338 |   +0.64  896 |   +4.07 1191 |  UT Arlington
1007  Trevon Payton             =  +0.92      253  |   -0.73 2443 |   +1.65  213 |   -0.89 1644 |  Bradley
1008  Josh Bowman               =  +0.92      101  |   +1.26  522 |   -0.34 2043 |   +8.51  831 |  Chattanooga
1009  Brayden Boe               =  +0.92      125  |   +0.75  892 |   +0.17 1430 |  +20.51  177 |  Utah St.
1010  Alex Zakheim              =  +0.92      141  |   +1.03  669 |   -0.11 1776 |   +5.78 1045 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Elijah Parker             =  +0.92      129  |   +0.22 1406 |   +0.70  832 |   +2.79 1302 |  Central Conn. St.
1012  Langston Redfield         =  +0.92      111  |   +0.56 1078 |   +0.37 1199 |   +5.72 1053 |  UC Irvine
1013  Elijah Duval              =  +0.92      182  |   +1.03  662 |   -0.11 1785 |   +5.78 1044 |  UAB
1014  Izan Almansa              =  +0.92      193  |   +0.00 1648 |   +0.92  632 |   +7.52  896 |  Gonzaga
1015  Kamari Jones              =  +0.92      111  |   +0.30 1319 |   +0.61  928 |   -3.71 1945 |  LIU
1016  Nigel James Jr.           =  +0.92      273  |   -1.20 2809 |   +2.11   83 |  +15.23  396 |  Marquette
1017  Tyus Parrish-Tillman      =  +0.92      210  |   +0.18 1450 |   +0.73  800 |   -0.76 1633 |  UC Riverside
1018  Joshua Dalton             =  +0.92      249  |   +0.54 1087 |   +0.37 1189 |   -2.04 1786 |  Elon
1019  Adam Harakow              =  +0.91      209  |   +0.01 1639 |   +0.90  655 |   +6.14 1012 |  Western Mich.
1020  Cade Phillips             =  +0.91      102  |   -0.29 1990 |   +1.20  437 |  +27.32   45 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  LA Pratt                  =  +0.91      304  |   +0.99  702 |   -0.08 1750 |   +0.67 1489 |  Northwestern
1022  Josh Ward                 =  +0.91      241  |   +1.05  656 |   -0.14 1829 |   +2.59 1314 |  Cal St. Fullerton
1023  Cooper Schwieger          =  +0.91      129  |   +0.43 1185 |   +0.48 1066 |  +17.17  314 |  Florida St.
1024  Gavin Doty                =  +0.90      189  |   +0.79  857 |   +0.12 1500 |  +12.24  570 |  Syracuse
1025  Ali Assran                =  +0.90      113  |   +0.00 1650 |   +0.90  658 |   -3.05 1885 |  Cal Poly
1026  Tayshawn Comer            =  +0.90      245  |   -0.48 2218 |   +1.38  340 |   +5.24 1083 |  Washington
1027  Amadou Doumbia            =  +0.89      199  |   -0.09 1755 |   +0.98  587 |   +7.09  927 |  Arkansas St.
1028  Hank Alvey                =  +0.89      258  |   +0.47 1148 |   +0.42 1133 |   +2.17 1359 |  Lehigh
1029  Grant Neal                =  +0.89      160  |   +0.45 1165 |   +0.44 1118 |   -3.18 1900 |  Bellarmine
1030  Trevon Lewis              =  +0.89       91  |   +0.15 1479 |   +0.73  801 |  -11.36 2610 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Todd Brogna               =  +0.89      251  |   -0.05 1705 |   +0.94  618 |   -0.97 1653 |  Merrimack
1032  Aidan Hadaway             =  +0.89      161  |   -0.62 2355 |   +1.51  265 |   -1.24 1690 |  Green Bay
1033  Tyrell Ward               =  +0.88       92  |   +0.84  827 |   +0.05 1586 |  +15.65  371 |  VCU
1034  Ashley Sims, II           =  +0.88      230  |   +0.27 1351 |   +0.61  926 |   -7.12 2245 |  Southeastern La.
1035  Dhani Miller              =  +0.88      223  |   -0.32 2026 |   +1.20  436 |   +1.65 1414 |  Kent St.
1036  Josh Omojafo              =  +0.88      217  |   +0.79  862 |   +0.09 1526 |   +9.52  763 |  South Fla.
1037  Danny Delgardo III        =  +0.87      216  |   -0.19 1870 |   +1.06  529 |   +6.29  990 |  N.C. A&T
1038  CHRIS.JONES               =  +0.87      143  |   +0.06 1585 |   +0.82  727 |   +8.68  824 |  Georgia St.
1039  Kevin Overton             =  +0.87      183  |   -0.46 2198 |   +1.33  361 |  +10.93  656 |  Auburn
1040  Davis Fogle               =  +0.87      301  |   +0.24 1380 |   +0.63  914 |   +7.49  902 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Christopher Kirkpatrick   =  +0.87      249  |   +0.95  736 |   -0.08 1755 |   +2.40 1334 |  Princeton
1042  Sam Wright                =  +0.87      221  |   +1.01  685 |   -0.14 1828 |   +0.43 1518 |  Colgate
1043  Julien Gomez              =  +0.87      168  |   +0.45 1161 |   +0.42 1141 |   +6.25  998 |  Western Mich.
1044  Conrad Martinez           =  +0.87      141  |   +0.24 1384 |   +0.63  916 |  +14.16  449 |  High Point
1045  Jurian Dixon              =  +0.87       83  |   +0.76  880 |   +0.10 1511 |  +20.06  191 |  Virginia
1046  Braden Frager             =  +0.86      290  |   +1.03  673 |   -0.16 1848 |  +13.89  468 |  Nebraska
1047  Moussa Konare             =  +0.86      137  |   -0.22 1913 |   +1.08  513 |   +1.76 1399 |  Western Ky.
1048  Gediminas Alisas          =  +0.86      184  |   +1.80  264 |   -0.94 2632 |   +4.79 1123 |  SFA
1049  Elijah Moore              =  +0.86      200  |   +1.00  698 |   -0.13 1819 |   +4.86 1114 |  McNeese
1050  Luke Moore                =  +0.86      193  |   -0.04 1684 |   +0.90  662 |   -5.00 2056 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Buddy Hammer Jr.          =  +0.86      133  |   +0.03 1614 |   +0.83  719 |   +9.61  751 |  Akron
1052  Riley Jacobs              =  +0.86      294  |   +0.25 1369 |   +0.61  934 |   -4.89 2046 |  UMBC
1053  Ladji Coulibaly           =  +0.85      115  |   +0.22 1404 |   +0.63  912 |  +12.89  519 |  Seattle U
1054  Cameron Lomax             =  +0.85      111  |   +1.67  308 |   -0.83 2539 |  +15.07  409 |  SMU
1055  Abou Magassa              =  +0.85      127  |   +0.98  706 |   -0.14 1822 |   -0.76 1631 |  UNC Asheville
1056  Bo Ogden                  =  +0.85      126  |   +0.12 1521 |   +0.73  806 |  +20.91  166 |  Texas
1057  Orlando Lovejoy           =  +0.84      298  |   +0.34 1274 |   +0.50 1045 |   -1.41 1708 |  Green Bay
1058  John Carter               =  +0.84      183  |   -0.55 2273 |   +1.39  326 |  +11.55  620 |  Davidson
1059  Jaen Chatman              =  +0.84       77  |   +1.00  697 |   -0.15 1845 |  +17.63  292 |  Rhode Island
1060  Amarri Monroe             =  +0.84      185  |   +1.32  497 |   -0.48 2205 |   +9.08  793 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Devin Vanterpool          =  +0.84       91  |   -0.31 2015 |   +1.15  473 |  +10.45  698 |  Providence
1062  Kaleb Glenn               =  +0.83      144  |   -0.24 1944 |   +1.08  515 |  +12.48  553 |  Michigan St.
1063  Karim Rtail               =  +0.83      158  |   +2.06  179 |   -1.23 2864 |   +2.57 1316 |  Campbell
1064  Curtis Williams Jr.       =  +0.83      216  |   +0.16 1472 |   +0.67  867 |  +12.97  514 |  High Point
1065  Josh Pascarelli           =  +0.83      331  |   +0.09 1559 |   +0.74  791 |   +1.64 1415 |  Colorado St.
1066  Bilal Abdur-Rahman        =  +0.83      155  |   -0.20 1885 |   +1.03  559 |   +0.78 1477 |  Alabama A&M
1067  Bruce Branch III          =  +0.83      288  |   -0.08 1751 |   +0.91  643 |   +9.45  768 |  BYU
1068  Nikas Stuknys             =  +0.82      165  |   +0.88  794 |   -0.06 1712 |   +5.05 1099 |  UT Martin
1069  Garret Dutro              =  +0.82      101  |   +0.44 1173 |   +0.38 1179 |   -1.68 1745 |  Montana
1070  Jerrell Colbert           =  +0.82       95  |   +0.02 1626 |   +0.80  741 |   +8.90  809 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Cobi Campbell             =  +0.82       88  |   +1.52  382 |   -0.70 2424 |   +6.33  986 |  Liberty
1072  Jacob Bascom              =  +0.82      123  |   -0.25 1954 |   +1.07  526 |   +0.99 1456 |  Central Mich.
1073  D.J. Wagner               =  +0.82      274  |   +0.64  991 |   +0.18 1421 |   +4.18 1181 |  Maryland
1074  Jaylen Smith              =  +0.82      317  |   +1.20  556 |   -0.38 2093 |   +2.85 1296 |  Kansas City
1075  Jayce Nathaniel           =  +0.82      171  |   +0.44 1177 |   +0.38 1188 |   +6.03 1023 |  UIC
1076  Brandon Garrison          =  +0.81      198  |   +1.78  272 |   -0.97 2658 |   +5.39 1075 |  Alabama
1077  Jaxson Bell               =  +0.81       79  |   +0.21 1414 |   +0.60  939 |   +9.22  782 |  Furman
1078  Dellquan Warren           =  +0.81      176  |   +1.01  683 |   -0.20 1891 |   +5.95 1028 |  McNeese
1079  Kendall Campbell          =  +0.81      163  |   +0.41 1206 |   +0.40 1161 |   +4.85 1115 |  ETSU
1080  Luke Gray                 =  +0.81      186  |   +0.43 1186 |   +0.38 1181 |   -1.58 1732 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Jaylin Stewart            =  +0.80      113  |   +1.43  430 |   -0.62 2358 |   +6.28  992 |  SMU
1082  Emmanuel Okorafor         =  +0.80       99  |   +0.63 1008 |   +0.18 1425 |   +9.79  739 |  Wichita St.
1083  Parker Friedrichsen       =  +0.80      133  |   +0.60 1029 |   +0.20 1392 |   +7.68  888 |  Washington
1084  Clyde Walters             =  +0.80       92  |   -0.01 1657 |   +0.81  735 |  +12.23  572 |  Providence
1085  Jibbe Sicking             =  +0.79      234  |   -0.80 2498 |   +1.59  234 |   +3.79 1213 |  Kansas City
1086  Nolan Groves              =  +0.79      141  |   -1.49 2985 |   +2.28   64 |  +12.13  577 |  Minnesota
1087  Ian Inman                 =  +0.79      199  |   +0.67  971 |   +0.12 1496 |   +6.27  996 |  Colorado
1088  Martay Barnes             =  +0.78      133  |   +0.52 1110 |   +0.27 1317 |  +15.51  382 |  Florida St.
1089  Rory Hawke                =  +0.78       94  |   +1.33  488 |   -0.55 2273 |  +13.58  481 |  Saint Mary's (CA)
1090  Aidan Rice                =  +0.78      182  |   +0.04 1604 |   +0.74  792 |   +0.66 1494 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Aidan Cammann             =  +0.78      154  |   +0.60 1036 |   +0.18 1408 |  +10.05  722 |  Stanford
1092  Jalen Wilson              =  +0.78      150  |   -0.39 2113 |   +1.17  462 |   -3.69 1942 |  UNI
1093  Chris Riddle              =  +0.78       92  |   +0.92  758 |   -0.14 1827 |   +1.18 1440 |  Toledo
1094  Chandler Jackson          =  +0.78      240  |   +1.35  472 |   -0.57 2300 |   -9.90 2502 |  Milwaukee
1095  Abdramane Siby            =  +0.78      125  |   +0.46 1158 |   +0.32 1249 |  +11.93  590 |  Syracuse
1096  Dusan Makitan             =  +0.78      270  |   +1.45  415 |   -0.67 2403 |   +5.15 1092 |  Ohio
1097  Terrence Brown            =  +0.78      261  |   +0.44 1179 |   +0.34 1225 |   +5.32 1080 |  North Carolina
1098  Roor Akhuar               =  +0.77      174  |   -0.12 1791 |   +0.89  667 |   +7.83  879 |  Fordham
1099  KJ LaMonte                =  +0.77      240  |   +0.31 1308 |   +0.46 1096 |   -3.63 1934 |  Mercer
1100  Josiah Cunningham         =  +0.77      198  |   +1.00  695 |   -0.23 1932 |   +7.32  913 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  K.J. Windham              =  +0.77      291  |   +0.70  934 |   +0.07 1558 |   +6.01 1026 |  James Madison
1102  Dontrez Williams          =  +0.77      221  |   +0.59 1046 |   +0.18 1422 |   +2.82 1299 |  UNLV
1103  Tyler King                =  +0.77      132  |   -0.53 2257 |   +1.30  378 |   +4.60 1140 |  SIUE
1104  Akai Fleming              =  +0.76       96  |   +0.51 1113 |   +0.24 1341 |  +15.31  390 |  Cincinnati
1105  Dante Censori-Hercules    =  +0.76      135  |   -0.11 1783 |   +0.87  682 |   +0.34 1531 |  Portland
1106  Kyle Evans                =  +0.76      144  |   -0.30 2001 |   +1.05  539 |  +13.26  499 |  NC State
1107  IJ Ezuma                  =  +0.76       76  |   -0.03 1675 |   +0.78  759 |   -4.75 2037 |  Bethune-Cookman
1108  Josiah Shackelford        =  +0.75      244  |   +1.47  407 |   -0.72 2436 |   +4.43 1160 |  Bowling Green
1109  TJ Nadeau                 =  +0.75      264  |   +0.35 1257 |   +0.40 1164 |   +1.09 1447 |  Tulane
1110  Benicio Leons             =  +0.75      157  |   +0.11 1535 |   +0.64  897 |   -4.11 1984 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Ponce James               =  +0.74      221  |   -1.02 2675 |   +1.77  172 |   +6.20 1004 |  N.C. A&T
1112  Gage Lattimore            =  +0.74      129  |   +0.01 1641 |   +0.73  802 |   +4.07 1190 |  James Madison
1113  Jackson Holt              =  +0.74      142  |   +0.04 1608 |   +0.70  836 |   -5.14 2074 |  Eastern Ky.
1114  Isaiah Sutherland         =  +0.74      171  |   +0.64  989 |   +0.10 1515 |   -1.26 1691 |  Green Bay
1115  Quante Berry              =  +0.74      213  |   +0.99  701 |   -0.25 1950 |  +11.46  626 |  Lamar University
1116  Elmarko Jackson           =  +0.74      314  |   +1.99  198 |   -1.25 2880 |  +10.72  670 |  Georgetown
1117  Sam Orme                  =  +0.73      177  |   +0.46 1154 |   +0.27 1310 |  +12.46  554 |  Nebraska
1118  Solomon Ominu             =  +0.73      141  |   +0.08 1565 |   +0.65  885 |   -6.54 2197 |  LSU New Orleans
1119  Omarr Smith               =  +0.73       76  |   +0.58 1050 |   +0.15 1463 |   +0.07 1545 |  New Mexico St.
1120  Siebe Ledegen             =  +0.73      229  |   +1.33  491 |   -0.60 2332 |   +5.33 1079 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Dasonte Bowen             =  +0.73      292  |   +1.01  681 |   -0.29 1985 |   +7.74  885 |  Penn St.
1122  Pearson Carmichael        =  +0.73      209  |   +0.19 1441 |   +0.54 1012 |   +7.86  876 |  Boise St.
1123  Zander Carter             =  +0.72      254  |   +0.81  844 |   -0.09 1763 |   +2.48 1326 |  Liberty
1124  Jake DiMichele            =  +0.72      163  |   +0.79  863 |   -0.06 1725 |   +7.87  874 |  Duquesne
1125  Alonzo Clawson-Smith      =  +0.72      207  |   +0.79  860 |   -0.06 1729 |   -8.23 2347 |  Southeast Mo. St.
1126  Al Amadou                 =  +0.72       99  |   +1.39  451 |   -0.66 2390 |   -7.51 2284 |  Milwaukee
1127  Jimmy Oladokun Jr.        =  +0.72      221  |   -0.46 2192 |   +1.18  455 |   +2.20 1357 |  Rice
1128  Isaiah Mbeng              =  +0.72      178  |   +0.59 1048 |   +0.13 1475 |   -0.32 1588 |  Elon
1129  Sean Jones                =  +0.72      346  |   +0.22 1407 |   +0.51 1042 |   -0.10 1567 |  Toledo
1130  AJ Clark                  =  +0.72       80  |   +0.26 1353 |   +0.46 1093 |   +3.59 1231 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Brooklyn Hicks            =  +0.72      261  |   +0.23 1396 |   +0.49 1057 |   -0.93 1649 |  CSUN
1132  Andy Sigiscar             =  +0.72      170  |   -0.03 1681 |   +0.75  786 |   +4.70 1131 |  LMU (CA)
1133  Oscar Goodman             =  +0.72      109  |   +0.36 1256 |   +0.36 1204 |   +9.91  731 |  Michigan
1134  Dallas Thomas             =  +0.72      208  |   +0.16 1478 |   +0.56  989 |   +4.77 1125 |  Clemson
1135  Jason Clarke Jr.          =  +0.71      151  |   +0.19 1446 |   +0.53 1021 |   +2.17 1360 |  IU Indy
1136  Olivier Rioux             =  +0.71      141  |   +0.45 1164 |   +0.26 1327 |   +3.77 1216 |  UC Irvine
1137  Will James, Jr.           =  +0.71      226  |   -0.28 1978 |   +0.99  582 |   +1.06 1451 |  Toledo
1138  Jayden Dawson             =  +0.71      183  |   +0.04 1609 |   +0.68  863 |   +3.92 1203 |  Loyola Chicago
1139  Kaseem Watson             =  +0.71      291  |   +0.26 1360 |   +0.45 1100 |   +3.16 1278 |  East Carolina
1140  Jamie Kaiser, Jr.         =  +0.71      308  |   +0.91  770 |   -0.20 1889 |   +3.74 1219 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Derrick Green             =  +0.71      177  |   -0.85 2536 |   +1.56  244 |   -1.41 1709 |  Coastal Carolina
1142  Ryan Zan                  =  +0.71      315  |   -0.34 2059 |   +1.05  540 |   -0.17 1573 |  New Hampshire
1143  Antonio Dorn              =  +0.71      107  |   +0.62 1012 |   +0.08 1533 |  +12.87  522 |  Wake Forest
1144  Naithan George            =  +0.71      357  |   -0.07 1736 |   +0.78  757 |   +9.21  785 |  Pittsburgh
1145  Xavier McKinney           =  +0.71      133  |   +1.56  361 |   -0.86 2564 |   -0.22 1581 |  Cleveland St.
1146  Ryan Burbach              =  +0.70      152  |   -0.17 1852 |   +0.87  676 |   +4.61 1138 |  Cornell
1147  Noah Lewis                =  +0.70      123  |   +0.32 1302 |   +0.38 1174 |  +10.15  715 |  Wright St.
1148  Jadis Jones               =  +0.70      151  |   -0.74 2448 |   +1.44  300 |  +10.83  663 |  Southern California
1149  Cam Scott                 =  +0.69      271  |   +2.01  194 |   -1.32 2910 |   -0.93 1650 |  Temple
1150  Kai Shinholster           =  +0.69      121  |   -0.01 1656 |   +0.70  839 |   +4.36 1164 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Boogie Fland              =  +0.69      121  |   +0.41 1205 |   +0.28 1303 |   +3.92 1205 |  Florida
1152  Noah Feddersen            =  +0.69      243  |   -0.69 2404 |   +1.38  342 |   +4.94 1107 |  Colorado
1153  Trent Egbiremolen         =  +0.69      396  |   +1.25  524 |   -0.57 2293 |   +3.82 1212 |  Siena
1154  Kris Parker               =  +0.68      158  |   -1.24 2832 |   +1.93  128 |   +8.59  829 |  Kennesaw St.
1155  Ian Platteeuw             =  +0.68      270  |   -0.12 1789 |   +0.80  740 |  +10.63  678 |  Davidson
1156  Dallas Gardner            =  +0.68      375  |   +0.69  944 |   -0.01 1644 |   +0.15 1542 |  Ga. Southern
1157  Jonas Nichols             =  +0.68      100  |   +1.14  592 |   -0.45 2176 |   +6.52  967 |  Houston Christian
1158  Evan Boisdur              =  +0.68      208  |   +0.20 1427 |   +0.48 1069 |   -1.19 1680 |  Abilene Christian
1159  Bryce Quinet              =  +0.68      329  |   +0.73  910 |   -0.06 1709 |   +1.40 1429 |  Evansville
1160  Gasper Kocevar            =  +0.68       84  |   -0.02 1673 |   +0.70  838 |   +8.07  858 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Dylan James               =  +0.67      238  |   -0.53 2258 |   +1.21  432 |  +19.14  219 |  George Washington
1162  Amon Dörries              =  +0.67      249  |   +2.08  174 |   -1.41 2964 |   +4.27 1174 |  Richmond
1163  Maxim Logue               =  +0.67       87  |   -0.29 1992 |   +0.96  601 |   +5.01 1102 |  Memphis
1164  Jeremy Clayville          =  +0.67      101  |   -0.31 2013 |   +0.98  589 |   -2.76 1854 |  Le Moyne
1165  Matt Dann                 =  +0.67       80  |   +0.32 1300 |   +0.35 1217 |   -1.22 1685 |  Sam Houston
1166  Jeremy Foumena            =  +0.67      128  |   +0.66  975 |   +0.01 1627 |   +4.19 1180 |  UNLV
1167  Ace Buckner               =  +0.66      311  |   +1.61  344 |   -0.95 2645 |   +3.54 1241 |  Clemson
1168  Brett Freeman             =  +0.66      140  |   -0.54 2263 |   +1.20  438 |   -1.66 1742 |  Tarleton St.
1169  Sean Pouedet              =  +0.66       89  |   -0.20 1887 |   +0.86  690 |   +6.79  951 |  CSU Bakersfield
1170  Jamarion Davis-Fleming    =  +0.66      103  |   -0.80 2496 |   +1.45  291 |   +5.77 1047 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Lance Waddles             =  +0.66      326  |   +1.66  315 |   -1.01 2687 |   -1.18 1679 |  Campbell
1172  Malachi Richmond          =  +0.65      171  |   +0.62 1013 |   +0.03 1601 |   -7.59 2292 |  Eastern Wash.
1173  Caden Symons              =  +0.65      255  |   +0.55 1085 |   +0.11 1510 |   +1.77 1396 |  Evansville
1174  Lazar Djokovic            =  +0.65      245  |   -0.25 1952 |   +0.90  659 |   +7.99  862 |  VCU
1175  Jaden Tengan              =  +0.65      290  |   +2.05  181 |   -1.40 2963 |   -3.90 1963 |  Long Beach St.
1176  Khalil London             =  +0.65      239  |   +0.79  855 |   -0.15 1832 |  -12.67 2703 |  ULM
1177  Elijah Mahi               =  +0.65      244  |   +0.91  773 |   -0.27 1959 |   +6.27  995 |  Santa Clara
1178  Tylis Jordan              =  +0.65      340  |   +1.85  236 |   -1.20 2846 |   +6.99  934 |  Georgia Tech
1179  Trevian Carson            =  +0.64      104  |   +0.36 1254 |   +0.29 1299 |  +12.87  521 |  Cincinnati
1180  Chendall Weaver           =  +0.64      171  |   +0.35 1259 |   +0.29 1293 |  +16.62  336 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Jorke Aav                 =  +0.64      147  |   -0.43 2158 |   +1.07  521 |   +1.09 1448 |  Longwood
1182  De'Ante Green             =  +0.64      249  |   +0.34 1271 |   +0.30 1281 |   +7.79  880 |  Tennessee Tech
1183  Chike Ndefo               =  +0.63      113  |   -1.91 3143 |   +2.54   38 |   +8.39  837 |  Towson
1184  Tyler Jackson             =  +0.63      109  |   +0.67  964 |   -0.04 1685 |   -9.17 2431 |  Hampton
1185  Adriel Nyorha             =  +0.63      306  |   +0.77  873 |   -0.14 1823 |   +3.36 1258 |  Pacific
1186  Fabian Flores             =  +0.63      159  |   -0.36 2084 |   +0.99  580 |  +13.04  511 |  DePaul
1187  Julius Thedford           =  +0.63      173  |   +0.87  797 |   -0.24 1942 |   +4.07 1189 |  Memphis
1188  Kaleb Popotte             =  +0.63       83  |   -0.56 2290 |   +1.18  450 |   -5.53 2104 |  Chicago St.
1189  Triston Wilson            =  +0.62      283  |   +1.21  549 |   -0.59 2323 |   -6.17 2169 |  Presbyterian
1190  Jalin Holland             =  +0.62      219  |   -0.66 2381 |   +1.28  390 |   +5.48 1069 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Khaman Maker              =  +0.62      155  |   -0.09 1758 |   +0.71  825 |   +7.26  915 |  Marshall
1192  Jake Holmes               =  +0.62      159  |   +0.98  709 |   -0.36 2066 |   -2.48 1828 |  UC San Diego
1193  A'lahn Sumler             =  +0.62      327  |   +0.58 1052 |   +0.04 1592 |   +9.29  775 |  Pittsburgh
1194  Bryce Heard               =  +0.62      218  |   +0.04 1603 |   +0.58  971 |   +9.71  744 |  Wichita St.
1195  Dominykas Daubaris        =  +0.62      119  |   +0.91  774 |   -0.29 1991 |   +8.14  854 |  California
1196  Kerem Konan               =  +0.62      270  |   +0.16 1466 |   +0.45 1101 |   +6.84  947 |  Duquesne
1197  Anton Bonke               =  +0.62      122  |   -0.15 1828 |   +0.77  773 |  +12.12  578 |  Michigan St.
1198  Cole Certa                =  +0.61      304  |   +0.21 1417 |   +0.41 1153 |   +3.63 1227 |  Clemson
1199  Adlan Elamin              =  +0.61      115  |   +0.24 1387 |   +0.38 1183 |  +11.88  597 |  Cincinnati
1200  Stefanos Spartalis        =  +0.61      304  |   -0.63 2358 |   +1.24  410 |   -8.42 2360 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Boden Williams            =  +0.61      249  |   +0.73  908 |   -0.12 1797 |   -3.39 1917 |  Oral Roberts
1202  Avery Thomas II           =  +0.61      226  |   -0.28 1985 |   +0.89  666 |   +5.66 1057 |  Kennesaw St.
1203  Noah Cleveland            =  +0.61      181  |   -0.38 2102 |   +0.99  583 |   +1.80 1390 |  Illinois St.
1204  Blake Forrest             =  +0.61      199  |   +0.11 1522 |   +0.49 1055 |   -1.26 1692 |  Colgate
1205  Kameron Foman             =  +0.61      250  |   +0.58 1056 |   +0.03 1605 |   -6.84 2219 |  Chicago St.
1206  Braylon Wenger            =  +0.60      275  |   -0.28 1984 |   +0.88  673 |   +3.48 1248 |  Louisiana Tech
1207  Jake Wahlin               =  +0.60      220  |   +0.30 1320 |   +0.30 1278 |   +8.73  819 |  BYU
1208  Jeff Nwankwo              =  +0.60      254  |   -0.13 1813 |   +0.73  803 |   +0.02 1549 |  Youngstown St.
1209  Nic Codie                 =  +0.59      124  |   -0.91 2581 |   +1.50  269 |  +10.62  679 |  SMU
1210  Jahki Gupton              =  +0.59      121  |   +2.47   95 |   -1.88 3140 |   -6.80 2216 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Jordan Watford            =  +0.59      319  |   +1.79  269 |   -1.19 2835 |   -4.15 1987 |  Queens (NC)
1212  Nehemiah Pollard          =  +0.59       94  |   +0.62 1011 |   -0.03 1676 |   +3.28 1266 |  Portland St.
1213  Jackson Williams          =  +0.59       81  |   +0.13 1510 |   +0.47 1079 |  +12.38  560 |  Duquesne
1214  Aaron Goldstein           =  +0.59      125  |   +1.09  623 |   -0.50 2229 |   +2.46 1328 |  South Alabama
1215  Jazz Gardner              =  +0.59      147  |   -0.39 2109 |   +0.98  590 |   +8.48  832 |  Saint Mary's (CA)
1216  Jarne Elouna Eyenga       =  +0.59      130  |   +1.35  475 |   -0.76 2477 |   +1.73 1401 |  Rice
1217  Ryan Hunt                 =  +0.59      122  |   +0.71  930 |   -0.12 1791 |  +13.05  510 |  TCU
1218  Ben Shtolzberg            =  +0.59      150  |   +0.42 1193 |   +0.17 1438 |  +15.28  392 |  Murray St.
1219  Kiyan Anthony             =  +0.59      185  |   -0.08 1744 |   +0.66  875 |   +7.34  910 |  Syracuse
1220  Oliver Junker             =  +0.58      103  |   +0.39 1227 |   +0.20 1397 |   -1.16 1675 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Jackson Rasmussen         =  +0.58       77  |   +0.21 1411 |   +0.37 1193 |  +18.37  253 |  Oregon St.
1222  Rylie Marshall            =  +0.58       83  |   -0.10 1770 |   +0.68  859 |   -1.93 1771 |  Central Ark.
1223  Arturo Dean               =  +0.58      260  |   +0.38 1234 |   +0.20 1393 |   +4.95 1106 |  UCF
1224  Jaziah Harper             =  +0.58      161  |   +1.81  259 |   -1.23 2866 |   -2.65 1845 |  North Dakota St.
1225  Kole Williams             =  +0.58      160  |   +0.34 1278 |   +0.24 1352 |   -3.19 1901 |  Le Moyne
1226  Linus Holmstrom           =  +0.58      216  |   +0.63 1006 |   -0.05 1705 |   +0.03 1548 |  Youngstown St.
1227  Dylan Darling             =  +0.57      291  |   -0.75 2458 |   +1.33  364 |  +10.03  723 |  Grand Canyon
1228  Jay Tyler                 =  +0.57      196  |   +0.40 1218 |   +0.18 1423 |   +3.07 1288 |  Louisiana Tech
1229  Sayon Keita               =  +0.57      189  |   +0.69  949 |   -0.11 1783 |   +4.52 1151 |  North Carolina
1230  Josh Goodwin              =  +0.57       90  |   -0.05 1709 |   +0.63  915 |   +2.23 1354 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Evan Stinson              =  +0.57      175  |   -0.57 2292 |   +1.14  478 |   +4.36 1162 |  Stanford
1232  Bryce Ruglass Dortch      =  +0.57      127  |   -0.21 1903 |   +0.78  758 |  +11.14  640 |  Notre Dame
1233  Malachi Johnson           =  +0.57      230  |   +0.36 1249 |   +0.21 1379 |   -5.34 2090 |  Idaho St.
1234  Jalyn Collingwood         =  +0.57       90  |   +0.23 1397 |   +0.34 1223 |   +8.97  805 |  Mississippi St.
1235  Jaiden Glover-Toscano     =  +0.57      284  |   -0.01 1663 |   +0.58  968 |   +6.06 1022 |  Saint Joseph's
1236  Josiah Parker             =  +0.57      187  |   +0.85  815 |   -0.28 1983 |  +10.07  719 |  Georgetown
1237  Matija Samar              =  +0.57      171  |   +1.45  418 |   -0.88 2584 |   +4.83 1119 |  Kansas City
1238  Sean Logan                =  +0.57      276  |   -0.87 2554 |   +1.44  297 |   +5.08 1096 |  Saint Joseph's
1239  Kajus Kublickas           =  +0.57      239  |   -0.22 1919 |   +0.79  752 |   -0.81 1637 |  South Dakota
1240  Paulius Narvilas          =  +0.56      248  |   +0.89  791 |   -0.32 2032 |   +2.12 1364 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Harrison Beauchamp        =  +0.56      100  |   +1.07  636 |   -0.51 2240 |   -5.51 2102 |  Central Ark.
1242  Ousseynou Sambe           =  +0.56      134  |   -0.28 1983 |   +0.84  707 |   +3.38 1257 |  UT Martin
1243  Kaiden Bailey             =  +0.56      127  |   +0.04 1600 |   +0.52 1027 |  +11.38  629 |  Georgia Tech
1244  Milhan Charles            =  +0.56      124  |   +0.49 1136 |   +0.08 1545 |   +6.11 1016 |  Fla. Atlantic
1245  Bryson Lucas              =  +0.56      274  |   +1.67  309 |   -1.11 2778 |   -2.62 1843 |  FGCU
1246  Isaac Celiscar            =  +0.56      235  |   -0.18 1863 |   +0.74  790 |  +10.70  671 |  Baylor
1247  Lenny Anigbata            =  +0.56      229  |   +0.60 1034 |   -0.04 1687 |   +3.10 1285 |  Chattanooga
1248  Jonathan Sanderson        =  +0.56      170  |   +0.66  974 |   -0.11 1774 |   +8.46  834 |  Notre Dame
1249  Derrion Reid              =  +0.56      264  |   -0.10 1764 |   +0.65  882 |   +8.28  843 |  Oklahoma
1250  Mekai Johnson             =  +0.55      111  |   -0.57 2293 |   +1.12  487 |   +6.06 1021 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Jonas Boulefaa            =  +0.55      149  |   +0.69  948 |   -0.14 1820 |  +14.65  426 |  Murray St.
1252  Antoine Hurns             =  +0.55      114  |   -0.63 2357 |   +1.18  456 |   +9.80  738 |  N.C. A&T
1253  Chase Martin              =  +0.55      162  |   -0.14 1823 |   +0.69  844 |   -0.66 1619 |  Oral Roberts
1254  Jay Rodgers               =  +0.55       93  |   +0.21 1416 |   +0.34 1236 |  +10.54  689 |  Penn St.
1255  Chandler Watts            =  +0.55      143  |   +0.30 1326 |   +0.25 1339 |   -2.80 1860 |  Southern Miss.
1256  Ayden Johnson             =  +0.54      267  |   -0.05 1699 |   +0.59  954 |   -0.69 1623 |  Merrimack
1257  Isaiah Howard             =  +0.54      281  |   -0.10 1777 |   +0.65  890 |   -2.71 1849 |  Grambling
1258  Felipe Quinones           =  +0.54      290  |   +1.56  362 |   -1.02 2701 |   +3.18 1277 |  Fla. Atlantic
1259  Mitchell Taylor           =  +0.54      154  |   -0.54 2271 |   +1.08  510 |   +0.26 1536 |  South Carolina St.
1260  Tyler Harris              =  +0.54       84  |   -0.90 2576 |   +1.44  299 |   +5.85 1037 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Tai Turnage               =  +0.54      211  |   +0.87  799 |   -0.33 2042 |   -1.99 1779 |  Quinnipiac
1262  Precious Idiaru           =  +0.54      231  |   +0.96  734 |   -0.42 2125 |   +0.29 1535 |  IU Indy
1263  Jason Fontenet II         =  +0.53      241  |   +0.40 1219 |   +0.13 1480 |  +12.14  575 |  Rhode Island
1264  Zack Davidson             =  +0.53      178  |   +0.10 1543 |   +0.43 1129 |   +3.19 1276 |  Hawaii
1265  Jon Mekonnen              =  +0.53      227  |   +1.45  414 |   -0.93 2625 |   +5.23 1085 |  South Dakota St.
1266  Jameel Brown              =  +0.53      139  |   -0.88 2560 |   +1.40  320 |   +4.55 1145 |  Delaware
1267  Douglas Langford          =  +0.52      180  |   +0.31 1310 |   +0.21 1373 |   +5.96 1027 |  Columbia
1268  TJ Power                  =  +0.52      367  |   +0.52 1104 |   +0.00 1631 |   +1.88 1384 |  Penn
1269  Ernest Shelton            =  +0.52      239  |   +0.77  872 |   -0.25 1947 |  +12.79  528 |  Boston College
1270  Maruan Cicic              =  +0.52      122  |   +1.05  657 |   -0.53 2255 |   -1.55 1727 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Makhan Diouf              =  +0.52      160  |   -0.31 2018 |   +0.83  713 |   -2.23 1804 |  Lindenwood
1272  Martin Giant              =  +0.52      103  |   +0.98  712 |   -0.46 2184 |   -0.67 1620 |  UNC Greensboro
1273  Darius Adams              =  +0.52      175  |   -0.06 1721 |   +0.58  960 |  +12.46  555 |  NC State
1274  Ryan Lafferty             =  +0.52      139  |   -0.06 1719 |   +0.58  964 |   +0.35 1529 |  Idaho
1275  Kai Rogers                =  +0.52      166  |   -0.30 1999 |   +0.81  730 |   +6.47  971 |  Oklahoma
1276  RJ Jones                  =  +0.52      141  |   +0.49 1132 |   +0.03 1602 |   +0.85 1468 |  Washington St.
1277  Ethan Croley              =  +0.52      251  |   +1.50  394 |   -0.99 2677 |   -2.73 1851 |  Jacksonville St.
1278  Eren Banks                =  +0.51      179  |   +0.33 1289 |   +0.19 1407 |   +0.00 1553 |  App State
1279  Elijah Gertrude           =  +0.51      196  |   -0.05 1698 |   +0.56  990 |  +13.19  502 |  Virginia
1280  Cameron Fens              =  +0.51       75  |   +0.25 1374 |   +0.26 1323 |   +9.02  797 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Spencer Ahrens            =  +0.51      294  |   +1.81  257 |   -1.30 2904 |   +6.19 1006 |  Boise St.
1282  Mohammad Habhab           =  +0.51      267  |   +0.16 1469 |   +0.35 1219 |   +1.35 1431 |  Eastern Mich.
1283  Marcus Kell               =  +0.51      233  |   +0.64  994 |   -0.13 1817 |   +5.52 1066 |  Furman
1284  Jhett Carter              =  +0.51      207  |   +0.76  881 |   -0.26 1951 |   -1.05 1665 |  Wofford
1285  Deywilk Tavarez           =  +0.51      124  |   +1.12  605 |   -0.62 2350 |   -3.93 1964 |  Hofstra
1286  Jayden Pretty             =  +0.50      111  |   +0.16 1468 |   +0.34 1230 |   +0.77 1480 |  South Carolina St.
1287  Sean Cusano               =  +0.50      114  |   +1.09  621 |   -0.59 2318 |   +4.57 1142 |  Chattanooga
1288  Jaylen Alexander          =  +0.50      190  |   -1.47 2975 |   +1.97  116 |   -1.03 1663 |  Kansas St.
1289  Brandon Jennings          =  +0.50      221  |   +1.45  413 |   -0.95 2649 |   +6.84  946 |  VCU
1290  Oskar Giltay              =  +0.50      134  |   -0.45 2182 |   +0.95  608 |   +9.55  759 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Gerard O'Keefe            =  +0.50      292  |   +0.20 1435 |   +0.31 1271 |   +4.94 1108 |  Columbia
1292  Tianhao (Howie) Wu        =  +0.50      124  |   +0.26 1359 |   +0.24 1350 |  -14.59 2810 |  Mississippi Val.
1293  Chad Cook                 =  +0.50      114  |   -1.24 2836 |   +1.74  182 |   +3.52 1244 |  Richmond
1294  Brady MacAdams            =  +0.50       99  |   -0.32 2034 |   +0.82  724 |   +2.38 1338 |  Marist
1295  Tyrin Jones               =  +0.50      324  |   +1.09  620 |   -0.60 2335 |   +0.16 1540 |  UNLV
1296  LaDricus Pittman          =  +0.49      237  |   +0.72  917 |   -0.23 1918 |   -0.48 1604 |  Drexel
1297  David Terrell Jr.         =  +0.49      226  |   -0.10 1765 |   +0.59  953 |  +11.02  651 |  SMU
1298  Andrew Osasuyi            =  +0.49       95  |   -0.28 1980 |   +0.77  774 |   +7.23  919 |  Georgia
1299  Oliver Kanden             =  +0.48      109  |   +1.33  485 |   -0.85 2560 |   +1.79 1392 |  Pepperdine
1300  Ethan Elliott             =  +0.48      116  |   -0.17 1854 |   +0.65  883 |   +4.46 1155 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Tom Stoiber               =  +0.48       78  |   -0.65 2372 |   +1.13  483 |  +10.65  675 |  Davidson
1302  Dillon Watt               =  +0.48      247  |   +0.20 1423 |   +0.27 1309 |   -0.33 1590 |  Army West Point
1303  Jayden Ndjigue            =  +0.48       82  |   -0.23 1925 |   +0.70  834 |   -1.08 1667 |  Massachusetts
1304  Alon Michaeli             =  +0.48      131  |   -0.19 1873 |   +0.67  873 |   +7.84  877 |  Saint Louis
1305  Augustus Gerhart          =  +0.48      218  |   +0.41 1202 |   +0.06 1560 |   +3.21 1272 |  Penn
1306  Jamier Jones              =  +0.48      207  |   +0.25 1375 |   +0.23 1361 |  +11.05  649 |  Missouri
1307  Louie Semona              =  +0.47      104  |   +0.79  853 |   -0.32 2031 |   +2.85 1297 |  Illinois St.
1308  Marqui Worthy             =  +0.47      243  |   +1.12  607 |   -0.65 2376 |   +4.97 1104 |  San Diego
1309  Wei Lin                   =  +0.47      130  |   +0.71  927 |   -0.23 1931 |   +4.63 1136 |  Oregon
1310  Jayden Harrington         =  +0.47      111  |   -0.79 2492 |   +1.26  401 |   -1.12 1673 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Cam Thrower               =  +0.47      130  |   +0.38 1232 |   +0.09 1527 |   -0.99 1659 |  Elon
1312  Dominic Pangonis          =  +0.47      111  |   +0.64  993 |   -0.17 1853 |  +11.51  623 |  Wright St.
1313  Dallas Hobbs              =  +0.47      206  |   +0.18 1448 |   +0.28 1300 |   +0.56 1500 |  Rice
1314  Connor Dubsky             =  +0.46      198  |   +1.43  426 |   -0.97 2659 |   -3.09 1891 |  UNC Asheville
1315  Devon Pryor               =  +0.46      225  |   -0.16 1834 |   +0.61  927 |   -2.30 1810 |  UTRGV
1316  Cade Bennett              =  +0.46      160  |   +1.18  566 |   -0.73 2446 |   -3.81 1955 |  Northern Ariz.
1317  Ethan Taylor              =  +0.46      118  |   +0.51 1122 |   -0.05 1702 |  +11.50  624 |  Michigan St.
1318  Jordan Pyke               =  +0.46      278  |   +0.93  750 |   -0.48 2202 |   +7.93  867 |  Arkansas St.
1319  Christophe Pare           =  +0.46      105  |   -1.00 2660 |   +1.46  288 |   -8.00 2332 |  UIW
1320  Baye Fall                 =  +0.45      108  |   +0.04 1605 |   +0.41 1143 |   +3.53 1242 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Armon Almuttar            =  +0.45       89  |   -0.11 1779 |   +0.56  991 |   -4.01 1976 |  Northwestern St.
1322  Angelo Brizzi             =  +0.45       85  |   +0.38 1235 |   +0.07 1551 |   +9.01  801 |  North Carolina
1323  Malick Kordel             =  +0.45      131  |   +0.11 1536 |   +0.34 1222 |   +9.17  786 |  Minnesota
1324  Jerimiyah Smith           =  +0.45      103  |   +0.03 1617 |   +0.42 1135 |   +2.36 1341 |  UT Arlington
1325  Terry McMorris            =  +0.45      192  |   -0.34 2056 |   +0.79  745 |   +3.55 1240 |  San Diego
1326  Sam Walters               =  +0.45      185  |   +0.48 1139 |   -0.03 1677 |   -2.78 1858 |  Troy
1327  Erik Makke                =  +0.44      215  |   +1.25  526 |   -0.80 2513 |   +3.03 1290 |  SFA
1328  Evan Ashe                 =  +0.44      174  |   +0.23 1393 |   +0.21 1375 |   -1.15 1674 |  Binghamton
1329  Logan Duncomb             =  +0.44      281  |   +1.71  297 |   -1.27 2884 |  +11.11  643 |  Notre Dame
1330  Mike Broxton jr           =  +0.44      118  |   +0.68  958 |   -0.24 1937 |   -1.83 1766 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Mikehi Williams           =  +0.44      179  |   +0.90  782 |   -0.46 2182 |   +3.51 1246 |  Cornell
1332  Nikola Janicic            =  +0.44      159  |   -0.35 2064 |   +0.79  744 |   +4.27 1173 |  UT Martin
1333  Tristan Vukotic           =  +0.44       87  |   +0.47 1145 |   -0.03 1674 |   +3.09 1287 |  Rice
1334  Shane Blakeney            =  +0.44      129  |   +0.44 1180 |   +0.00 1634 |  +11.07  646 |  South Carolina
1335  LJ Hackman                =  +0.44      189  |   +0.73  906 |   -0.30 2002 |   -1.22 1686 |  Western Ky.
1336  Okku Federiko             =  +0.43      250  |   +0.03 1622 |   +0.41 1152 |   -0.14 1570 |  Northwestern
1337  Mookie Cook               =  +0.43      185  |   +0.62 1017 |   -0.19 1881 |   +4.24 1176 |  San Jose St.
1338  Hudson Mayes              =  +0.43      214  |   +1.13  594 |   -0.71 2426 |   +8.77  815 |  New Mexico
1339  Jeremy Elyzee             =  +0.43      288  |   +1.41  441 |   -0.98 2671 |   +2.80 1301 |  UAB
1340  Chace Holley              =  +0.42      169  |   -0.63 2356 |   +1.05  544 |   +3.97 1196 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Jean Lafleur              =  +0.42       91  |   -0.13 1810 |   +0.56  994 |  -13.21 2732 |  ULM
1342  Izaiah Pasha              =  +0.42      193  |   -0.26 1971 |   +0.69  847 |   +7.24  918 |  Duquesne
1343  Luke Skaljac              =  +0.42      182  |   +0.30 1328 |   +0.13 1484 |   +6.36  982 |  Miami (OH)
1344  Charles Johnston          =  +0.42      238  |   +1.50  396 |   -1.08 2753 |   +4.84 1117 |  Furman
1345  Marcus Adams Jr.          =  +0.42       99  |   -0.79 2491 |   +1.21  427 |   +0.43 1517 |  Hawaii
1346  Tyler Behrend             =  +0.42      155  |   +0.39 1228 |   +0.03 1597 |   +9.40  772 |  Grand Canyon
1347  Jaeden Roberts            =  +0.42      185  |   +0.30 1321 |   +0.12 1501 |   -2.90 1871 |  Western Caro.
1348  Yoav Berman               =  +0.42      269  |   +0.53 1093 |   -0.12 1790 |   +5.87 1035 |  Duquesne
1349  Terrance Arceneaux        =  +0.42      145  |   +0.21 1418 |   +0.21 1383 |  +16.33  348 |  George Washington
1350  Ashton Simmons            =  +0.41       87  |   +0.61 1027 |   -0.19 1884 |   +6.98  938 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Kevin Paul Jr.            =  +0.41      137  |   +0.47 1147 |   -0.06 1717 |   +0.95 1460 |  Alabama A&M
1352  Bradley Floyd             =  +0.41      140  |   -0.99 2654 |   +1.40  322 |   -4.69 2030 |  Austin Peay
1353  Kai Simpson               =  +0.41      245  |   +0.09 1554 |   +0.32 1256 |   -7.06 2240 |  Northwestern St.
1354  Erich Harding             =  +0.41      162  |   -1.11 2746 |   +1.52  261 |   +3.51 1245 |  Marshall
1355  Jonathan Griman           =  +0.40      102  |   -0.11 1787 |   +0.51 1034 |   +6.72  960 |  Arizona St.
1356  Tijan Saine Jr.           =  +0.40      267  |   +0.94  747 |   -0.54 2266 |   +2.66 1309 |  FIU
1357  Sebastian Mack            =  +0.40      280  |   +0.45 1169 |   -0.05 1707 |   +0.73 1484 |  UNLV
1358  Trap Johnson              =  +0.40      265  |   -0.23 1933 |   +0.63  917 |   +1.32 1432 |  VMI
1359  Isaiah Chappell           =  +0.39      246  |   +0.21 1410 |   +0.18 1416 |   +3.59 1232 |  UC Davis
1360  Owen Bronston, Jr.        =  +0.39      134  |   +0.16 1464 |   +0.23 1359 |   -3.28 1906 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Kristian Gonzalez         =  +0.39      216  |   +0.54 1088 |   -0.15 1835 |   -0.72 1628 |  Idaho
1362  Christian King            =  +0.39      172  |   +0.96  727 |   -0.57 2304 |   -0.36 1592 |  Montana St.
1363  Victor Okojie             =  +0.39      347  |   +0.08 1569 |   +0.31 1270 |   +0.10 1543 |  UMass Lowell
1364  Vasileious Pourlidas      =  +0.39      137  |   +0.85  819 |   -0.46 2185 |   +5.93 1030 |  N.C. A&T
1365  Kevon Vanderhorst         =  +0.39      356  |   -0.93 2602 |   +1.32  370 |   +0.02 1550 |  Iona
1366  Luke Jack                 =  +0.39      125  |   -0.67 2387 |   +1.05  543 |   -5.71 2126 |  Lipscomb
1367  Caden Bell                =  +0.38      212  |   +0.37 1244 |   +0.02 1617 |   -2.93 1874 |  UTRGV
1368  Ronnie Harrison           =  +0.38      242  |   +0.32 1296 |   +0.06 1567 |   -1.43 1711 |  Washington St.
1369  Mason Jones               =  +0.38      239  |   -0.96 2630 |   +1.34  357 |   -4.71 2033 |  Ball St.
1370  Brycen Blaine             =  +0.37      328  |   -1.00 2658 |   +1.37  344 |   +2.68 1307 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Daemon Ely                =  +0.37      103  |   -0.14 1815 |   +0.51 1037 |   +0.86 1467 |  North Dakota
1372  Federico Grani            =  +0.37       97  |   -0.02 1667 |   +0.39 1172 |  +11.07  647 |  New Mexico
1373  Michael Belle             =  +0.37      144  |   +0.37 1241 |   -0.00 1638 |   +6.89  941 |  VCU
1374  Darius Ratliff            =  +0.37      213  |   +0.44 1174 |   -0.07 1743 |  +14.66  425 |  Southern California
1375  Marin Petkov              =  +0.36      101  |   -0.35 2071 |   +0.72  820 |   +3.56 1238 |  Ohio
1376  Elias Obenyah             =  +0.36      123  |   -0.02 1669 |   +0.38 1177 |   +3.92 1204 |  Stanford
1377  Tajuan Simpkins           =  +0.36      202  |   +1.54  375 |   -1.17 2820 |   +7.57  892 |  Mississippi St.
1378  Cole Cloer                =  +0.36      219  |   +0.12 1514 |   +0.24 1354 |   +2.58 1315 |  Alabama
1379  Damarion Winston          =  +0.36      109  |   -1.14 2773 |   +1.50  270 |   -2.99 1880 |  A&M-Corpus Christi
1380  Kaden Magwood             =  +0.36      125  |   -0.37 2094 |   +0.73  813 |  +10.57  687 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Timoty van der Knaap      =  +0.36      175  |   -1.10 2736 |   +1.46  290 |   -2.38 1818 |  Bradley
1382  Nedas Raupelis            =  +0.36      165  |   +0.63 1009 |   -0.27 1963 |  +10.09  718 |  Rhode Island
1383  Landon Clark              =  +0.36      246  |   +0.46 1153 |   -0.11 1775 |   +0.62 1497 |  Princeton
1384  Elijah Brooks             =  +0.35      177  |   +0.26 1361 |   +0.09 1522 |   -1.73 1754 |  FGCU
1385  Trey Williams Jr          =  +0.35      131  |   +0.06 1582 |   +0.29 1295 |   +0.93 1462 |  Missouri St.
1386  Zach Kinziger             =  +0.35      117  |   +0.78  869 |   -0.42 2132 |   +5.57 1062 |  Wisconsin
1387  Gavin Lowe                =  +0.35      295  |   +0.68  956 |   -0.33 2041 |   -7.47 2280 |  Weber St.
1388  JT Pettigrew              =  +0.35      230  |   +0.43 1183 |   -0.08 1752 |   +1.92 1380 |  Valparaiso
1389  Tre Powell                =  +0.35      110  |   +0.92  761 |   -0.57 2296 |  -10.87 2573 |  Alabama St.
1390  Pace Prosser              =  +0.35      417  |   +1.52  383 |   -1.18 2822 |   +3.00 1292 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Joshua Skinner            =  +0.35      146  |   -1.32 2897 |   +1.67  199 |   -7.96 2328 |  LIU
1392  Issac Williamson          =  +0.35      188  |   -1.12 2751 |   +1.46  286 |   -0.21 1578 |  UNLV
1393  John Bol                  =  +0.35      209  |   -0.08 1745 |   +0.42 1130 |   +6.27  994 |  UCF
1394  CJ Jones                  =  +0.34      267  |   -0.54 2268 |   +0.88  674 |   +1.96 1374 |  Pacific
1395  Jaxson Ford               =  +0.34      146  |   -0.30 2006 |   +0.65  888 |   -5.63 2118 |  East Texas A&M
1396  Dominykas Pleta           =  +0.34      161  |   -0.16 1849 |   +0.51 1041 |  +11.22  637 |  Iowa St.
1397  BJ Ranson                 =  +0.34      285  |   -0.31 2021 |   +0.65  879 |   +4.62 1137 |  Saint Joseph's
1398  Benny Gealer              =  +0.34      211  |   +0.29 1330 |   +0.04 1587 |   +5.06 1097 |  UIC
1399  Preston Turner            =  +0.33      134  |   -1.13 2762 |   +1.46  287 |   -0.39 1595 |  UTSA
1400  Josiah Moore              =  +0.33      243  |   +0.11 1534 |   +0.22 1368 |   +1.27 1434 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Luke Rasmussen            =  +0.32      229  |   -0.20 1896 |   +0.53 1022 |   +3.67 1224 |  Marshall
1402  Manie Joses               =  +0.32       94  |   -0.57 2302 |   +0.89  663 |   +1.68 1406 |  Hawaii
1403  Tristan Burth             =  +0.32      213  |   -0.74 2447 |   +1.06  535 |   -1.95 1775 |  New Haven
1404  Saliou Niang              =  +0.32      257  |   +0.47 1146 |   -0.15 1844 |  +13.85  470 |  LSU
1405  Jordan Clayton            =  +0.32      303  |   +0.10 1538 |   +0.21 1377 |   -0.39 1594 |  Massachusetts
1406  Dwayne Pierce             =  +0.32      258  |   +0.23 1394 |   +0.09 1529 |   -4.63 2027 |  Grambling
1407  Anton Strelnikov          =  +0.32      135  |   +0.19 1443 |   +0.13 1485 |   +1.77 1398 |  Dartmouth
1408  Bailey Nunn               =  +0.31      167  |   +0.35 1260 |   -0.04 1681 |   +3.75 1218 |  Cal St. Fullerton
1409  Vice Zanki                =  +0.31       99  |   +0.18 1451 |   +0.13 1476 |   -0.06 1562 |  La Salle
1410  Jayden Harris             =  +0.31      278  |   +0.23 1392 |   +0.08 1532 |   -0.31 1587 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Cale Barclay              =  +0.31      190  |   +0.42 1187 |   -0.11 1787 |   -9.07 2421 |  Southern Utah
1412  Mathieu Grujicic          =  +0.31      253  |   +0.19 1442 |   +0.12 1494 |   -1.94 1772 |  Radford
1413  Ryan Mela                 =  +0.31      191  |   -0.25 1951 |   +0.56  995 |   +1.65 1413 |  Providence
1414  Karl Poom                 =  +0.31      148  |   +1.03  670 |   -0.72 2440 |   -4.41 2010 |  North Dakota St.
1415  Kam Burton                =  +0.31      237  |   +1.79  266 |   -1.49 3006 |   -0.21 1577 |  La Salle
1416  Anthony Isaac Jr.         =  +0.31      215  |   +0.11 1529 |   +0.20 1396 |   -1.86 1768 |  Purdue Fort Wayne
1417  Jacob McFarland           =  +0.30       79  |   +0.60 1037 |   -0.29 1994 |   +3.84 1211 |  Pacific
1418  Alier Maluk               =  +0.30      130  |   +0.61 1020 |   -0.31 2016 |   +4.54 1148 |  McNeese
1419  Isaiah Malone             =  +0.30      160  |   +0.78  866 |   -0.48 2203 |   +3.10 1286 |  UCF
1420  Terron Garrett            =  +0.30      197  |   +0.73  912 |   -0.42 2135 |   +2.13 1363 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Noah Mendy                =  +0.30      202  |   +0.60 1035 |   -0.30 1999 |   +3.46 1250 |  FIU
1422  Ethan Simmon              =  +0.30      147  |   -1.18 2801 |   +1.48  278 |   +6.30  988 |  Stony Brook
1423  Mike Williams III         =  +0.30       83  |   -0.66 2383 |   +0.96  597 |   +3.89 1209 |  Tulsa
1424  Michael Madueme           =  +0.30      165  |   -1.05 2697 |   +1.35  354 |   +5.15 1091 |  Columbia
1425  Ethan Lin                 =  +0.29      197  |   +0.99  705 |   -0.70 2419 |   +2.26 1349 |  Penn
1426  Kyle Waltz                =  +0.29      145  |   +1.07  640 |   -0.78 2497 |   +6.67  961 |  Miami (OH)
1427  Jabez Jenkins             =  +0.28      213  |   -0.69 2405 |   +0.97  592 |   +1.50 1421 |  Belmont
1428  Joshua Obiora             =  +0.28      279  |   +0.60 1033 |   -0.32 2027 |   -0.97 1656 |  Delaware St.
1429  Oliver Kullamäe           =  +0.28      172  |   +0.46 1152 |   -0.18 1868 |   +4.65 1134 |  San Jose St.
1430  Victory Onuetu            =  +0.28       99  |   -1.27 2856 |   +1.55  246 |   +5.80 1043 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Quentin Duncan            =  +0.28      152  |   -0.11 1782 |   +0.39 1170 |   -6.86 2222 |  NJIT
1432  Alexander Leeth           =  +0.28      122  |   -0.44 2167 |   +0.71  823 |   -0.25 1582 |  Rice
1433  Malik Shackleford         =  +0.27       83  |   +0.70  932 |   -0.43 2143 |  -12.86 2715 |  Coppin St.
1434  Brayden Young             =  +0.27      205  |   -1.20 2818 |   +1.48  282 |   -1.17 1677 |  Northeastern
1435  Jaden Steppe              =  +0.27      172  |   +0.76  883 |   -0.49 2214 |   -0.90 1645 |  Montana St.
1436  Sheek Pearson             =  +0.26      103  |   +0.28 1344 |   -0.01 1653 |   +9.47  764 |  Saint Louis
1437  Justin Bolis              =  +0.26      240  |   +0.43 1184 |   -0.17 1856 |   -7.13 2249 |  Omaha
1438  CJ Beaumont               =  +0.26       97  |   -0.11 1781 |   +0.37 1190 |   +6.20 1005 |  Kennesaw St.
1439  Carlos Varela             =  +0.26      222  |   -0.81 2506 |   +1.07  520 |   -5.79 2133 |  UMBC
1440  Japhet Moupadele          =  +0.26      162  |   -0.28 1986 |   +0.54 1009 |   -2.26 1806 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Chase Walker              =  +0.26      148  |   +1.77  278 |   -1.51 3016 |   +0.81 1471 |  Illinois St.
1442  Donovan Williams Jr.      =  +0.26       92  |   +1.06  647 |   -0.80 2507 |   +9.13  788 |  Georgia
1443  EJ Vernon                 =  +0.26      155  |   -0.73 2445 |   +0.99  579 |   +2.07 1367 |  Boston U.
1444  Ty'Reek Coleman           =  +0.26      131  |   +0.73  909 |   -0.48 2199 |  +12.85  524 |  Iowa
1445  Andrija Vukovic           =  +0.26       77  |   +1.28  516 |   -1.02 2702 |  +16.25  351 |  George Washington
1446  Makhi Leach               =  +0.26      262  |   +1.18  568 |   -0.92 2620 |   +3.23 1269 |  Bowling Green
1447  Jamarion Batemon          =  +0.25      210  |   -0.04 1691 |   +0.29 1286 |  +12.19  573 |  Iowa St.
1448  Caden Pierce              =  +0.25      232  |   -0.10 1772 |   +0.35 1214 |   +1.99 1372 |  Purdue
1449  Uriah Tenette             =  +0.25      232  |   -0.04 1694 |   +0.29 1291 |   +6.96  939 |  New Mexico
1450  Jaylen Fenner             =  +0.25      287  |   -0.18 1866 |   +0.43 1125 |   +2.96 1294 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Nes Emeneke               =  +0.25      123  |   -0.60 2330 |   +0.85  698 |   +1.78 1393 |  UC Irvine
1452  Elijah Flowers            =  +0.24       80  |   -0.17 1860 |   +0.41 1145 |   -5.55 2108 |  Holy Cross
1453  Filip Malesevic           =  +0.24       82  |   +0.58 1051 |   -0.35 2053 |  +14.32  444 |  Arizona St.
1454  Will Feagles              =  +0.24      119  |   +0.73  911 |   -0.49 2222 |   +1.70 1405 |  William & Mary
1455  Christopher Parker        =  +0.24      132  |   -1.15 2782 |   +1.39  325 |   -3.33 1911 |  South Carolina St.
1456  Jalen Langsy              =  +0.24      307  |   +0.55 1081 |   -0.32 2021 |   +1.59 1417 |  South Alabama
1457  Ty-Laur Johnson           =  +0.23      208  |   -0.32 2029 |   +0.55 1001 |   -4.23 1996 |  Tennessee St.
1458  Jaylen Thompson           =  +0.23      178  |   -0.68 2399 |   +0.91  640 |   +1.58 1418 |  Pacific
1459  Johnny Kinziger           =  +0.23      283  |   +0.60 1040 |   -0.36 2071 |   -0.27 1583 |  Illinois St.
1460  Brenden Moss              =  +0.23      114  |   -0.25 1948 |   +0.48 1068 |   -0.06 1561 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Abdullah Ahmed            =  +0.23      171  |   -1.43 2952 |   +1.66  208 |   -0.70 1625 |  Massachusetts
1462  Justin McBride            =  +0.23      106  |   +0.22 1408 |   +0.01 1622 |   +6.23 1001 |  Kentucky
1463  Aaron Ekwere              =  +0.23      288  |   -0.48 2219 |   +0.71  827 |   -3.72 1946 |  The Citadel
1464  Erwann Bussing            =  +0.23      146  |   -0.59 2316 |   +0.82  725 |   -2.18 1798 |  UAlbany
1465  Edward Onyia              =  +0.23      169  |   -0.21 1901 |   +0.44 1119 |   -1.18 1678 |  Marist
1466  Brock Felder              =  +0.23      106  |   +1.43  431 |   -1.20 2844 |   -6.10 2162 |  Weber St.
1467  Rahmir Barno              =  +0.22      171  |   +1.13  596 |   -0.91 2604 |   -1.99 1781 |  UC San Diego
1468  Tristen Guillouette       =  +0.22       81  |   +0.49 1135 |   -0.27 1961 |   -0.45 1600 |  FGCU
1469  Carlos Medlock Jr.        =  +0.22      118  |   +0.57 1065 |   -0.35 2056 |   +9.58  756 |  Michigan St.
1470  Demar Burton              =  +0.22      148  |   +0.71  922 |   -0.49 2224 |  -16.74 2916 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Malchiah Marable          =  +0.22      101  |   -0.72 2434 |   +0.94  620 |   -6.36 2179 |  Central Ark.
1472  Isaac Davis               =  +0.21      208  |   +0.36 1252 |   -0.15 1834 |   +1.92 1379 |  Utah Valley
1473  James Morrow              =  +0.21      170  |   +0.32 1301 |   -0.11 1781 |   -8.44 2363 |  Jacksonville
1474  Jackson Kiss              =  +0.21      176  |   -0.39 2117 |   +0.60  938 |   +0.48 1506 |  UNLV
1475  Jack Graham               =  +0.21      273  |   -0.36 2081 |   +0.57  976 |   -1.61 1737 |  Marist
1476  Kendrick De Luna          =  +0.21      118  |   +0.39 1223 |   -0.18 1872 |   +2.45 1330 |  Cal St. Fullerton
1477  Jack Payne                =  +0.21      296  |   -0.31 2019 |   +0.52 1024 |   -4.79 2040 |  Long Beach St.
1478  Tristan Hankins           =  +0.21      289  |   +0.63 1004 |   -0.42 2124 |   -0.68 1622 |  UT Arlington
1479  Cooper Haynes             =  +0.21       85  |   +0.02 1625 |   +0.18 1412 |   +1.83 1388 |  Belmont
1480  Dragos Lungu              =  +0.21      291  |   +0.90  779 |   -0.69 2418 |   +2.33 1344 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Cal Liston                =  +0.21      106  |   +0.28 1346 |   -0.07 1735 |   +1.68 1410 |  VMI
1482  Jalen Lyn                 =  +0.21      176  |   +0.53 1098 |   -0.32 2034 |   -3.67 1940 |  Little Rock
1483  Ty Pence                  =  +0.21      184  |   -0.40 2127 |   +0.61  933 |   +6.29  991 |  Akron
1484  Dennis Parker, Jr.        =  +0.20      123  |   +0.92  766 |   -0.71 2429 |   +7.88  873 |  Kansas
1485  Krisnan-Cole Ioane        =  +0.20      156  |   -0.17 1851 |   +0.37 1192 |  -10.98 2583 |  UIW
1486  Jack Browder              =  +0.20       94  |   +0.83  836 |   -0.63 2360 |   +0.70 1486 |  Campbell
1487  Yaroslav Nikonov          =  +0.20      315  |   +0.57 1060 |   -0.38 2085 |   -1.95 1773 |  Portland St.
1488  Hamad Mousa               =  +0.20      229  |   +0.70  938 |   -0.50 2232 |   -8.28 2349 |  Cal Poly
1489  Matt Mayock               =  +0.20      283  |   +1.08  628 |   -0.89 2586 |   -2.56 1837 |  American
1490  Kylan Howze               =  +0.20      192  |   -0.14 1819 |   +0.34 1232 |   +5.71 1054 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Charlie Dimmock           =  +0.19       94  |   +0.04 1612 |   +0.16 1449 |   -4.65 2029 |  Denver
1492  Cooper Noard              =  +0.19      263  |   +1.35  474 |   -1.15 2811 |   -1.12 1672 |  Samford
1493  Alex Atkinson             =  +0.19      129  |   -1.35 2917 |   +1.54  250 |   +5.06 1098 |  Towson
1494  Danny Carbuccia           =  +0.19      255  |   -1.15 2780 |   +1.35  355 |   +1.06 1452 |  Massachusetts
1495  Ognjen Stankovic          =  +0.19      263  |   -0.44 2176 |   +0.64  902 |   -4.42 2012 |  Manhattan
1496  Karter Knox               =  +0.19      263  |   +0.47 1141 |   -0.28 1977 |   +2.50 1323 |  Louisville
1497  Angelo Ciaravino          =  +0.19      277  |   +0.25 1377 |   -0.06 1708 |   -0.16 1571 |  Northwestern
1498  Lucas Toukam              =  +0.19      242  |   +0.25 1373 |   -0.06 1721 |   -6.71 2206 |  Northern Ariz.
1499  Dontae Russo-Nance        =  +0.19      144  |   -0.48 2221 |   +0.67  869 |   +6.17 1009 |  Pepperdine
1500  Nolan Winter              =  +0.18      253  |   +0.06 1588 |   +0.13 1486 |   +3.62 1228 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Anthony Parker            =  +0.18      261  |   -0.53 2252 |   +0.71  826 |   -1.67 1744 |  Delaware St.
1502  Devyn Martin              =  +0.18       93  |   -0.19 1871 |   +0.37 1196 |   -1.38 1706 |  Lipscomb
1503  Christian Jones           =  +0.18      217  |   +0.22 1405 |   -0.04 1694 |  +12.70  534 |  Murray St.
1504  Eric Parnell              =  +0.18      123  |   +0.68  953 |   -0.51 2237 |   +3.38 1256 |  Georgia St.
1505  Cameron Holmes            =  +0.18      157  |   +0.42 1198 |   -0.24 1938 |   +9.47  765 |  Arizona
1506  Connor Teasley            =  +0.18      108  |   -0.12 1800 |   +0.30 1276 |  -12.55 2697 |  Bethune-Cookman
1507  Blake Nettles             =  +0.18      111  |   +0.23 1389 |   -0.06 1716 |  -11.86 2649 |  Jackson St.
1508  Makuei Riek               =  +0.17      254  |   -0.51 2239 |   +0.69  849 |   +1.77 1395 |  Evansville
1509  Isaiah Miranda            =  +0.17       83  |   -0.14 1816 |   +0.31 1261 |  -10.95 2579 |  Grambling
1510  Cauã Pacheco              =  +0.17      210  |   -0.32 2025 |   +0.49 1058 |   -2.78 1857 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Ne'quan Brown             =  +0.17      207  |   +0.74  897 |   -0.57 2301 |   -2.15 1795 |  Green Bay
1512  Jackson Hicke             =  +0.17      334  |   -0.29 1991 |   +0.46 1089 |   +0.01 1551 |  Princeton
1513  Josh Smith                =  +0.17      206  |   +0.63 1010 |   -0.46 2179 |   -5.70 2122 |  Southern Ind.
1514  Chris Uwayo Jr            =  +0.17      108  |   -0.48 2210 |   +0.65  891 |   +0.00 1554 |  UTRGV
1515  Jordan Marsh              =  +0.17      149  |   +0.36 1247 |   -0.19 1885 |   -0.10 1568 |  Temple
1516  Tanner Hayhurst           =  +0.17      225  |   -0.73 2439 |   +0.89  665 |   +3.20 1273 |  Western Mich.
1517  Kanye Clary               =  +0.16       89  |   +0.13 1500 |   +0.03 1598 |   +3.49 1247 |  Oklahoma St.
1518  Freddie Dilione V         =  +0.16      195  |   -1.79 3111 |   +1.95  122 |   +5.74 1051 |  Georgia
1519  Elidjah Savane            =  +0.16      211  |   -1.06 2704 |   +1.22  420 |   -0.57 1611 |  Ga. Southern
1520  Mantas Kocanas            =  +0.16      103  |   +0.33 1282 |   -0.18 1866 |   +5.04 1100 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Reese Miller              =  +0.15      246  |   -0.58 2310 |   +0.74  797 |   +5.53 1064 |  UTEP
1522  Chidi Chiakwelu           =  +0.15      203  |   +0.05 1593 |   +0.10 1513 |   -6.76 2210 |  Presbyterian
1523  Musa Sagnia               =  +0.15      100  |   -0.22 1911 |   +0.37 1194 |   +6.03 1024 |  Virginia Tech
1524  Anthony Pacciarelli       =  +0.15       75  |   +0.21 1412 |   -0.06 1722 |   +0.50 1504 |  Manhattan
1525  Marcus McDonald           =  +0.15      139  |   -0.05 1707 |   +0.20 1386 |   -9.88 2499 |  LSU New Orleans
1526  Ryan Blount               =  +0.15      194  |   +0.15 1483 |   -0.00 1637 |   -0.28 1584 |  Tulane
1527  Jayden Fort               =  +0.15       80  |   +1.53  381 |   -1.38 2943 |   +2.67 1308 |  Charlotte
1528  Del Jones                 =  +0.15       98  |   -0.90 2579 |   +1.05  545 |   +9.01  800 |  Seton Hall
1529  David Torresani           =  +0.15       97  |   -1.58 3024 |   +1.72  187 |   +9.06  795 |  San Diego St.
1530  Roddy Gayle Jr.           =  +0.15      256  |   +0.01 1646 |   +0.14 1468 |   +1.07 1449 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Jefferson McLamb          =  +0.15      195  |   -0.07 1731 |   +0.22 1370 |   -2.48 1827 |  Charleston So.
1532  Brennan Miller            =  +0.14      219  |   +0.57 1066 |   -0.42 2133 |   -4.20 1994 |  SIUE
1533  Brock Vice                =  +0.14      230  |   +0.95  742 |   -0.80 2514 |   -3.65 1938 |  Kansas St.
1534  Kany Musungay Tchanda     =  +0.14      125  |   +0.68  960 |   -0.53 2261 |   -3.05 1884 |  Longwood
1535  Katrelle Harmon           =  +0.14      205  |   +0.18 1452 |   -0.04 1691 |   +4.01 1194 |  Creighton
1536  James Brown               =  +0.14      259  |   -0.04 1685 |   +0.17 1429 |   +1.22 1437 |  Howard
1537  Madison Durr              =  +0.14      249  |   -0.20 1897 |   +0.34 1224 |   -9.96 2506 |  Monmouth
1538  Isaiah Watts              =  +0.13      236  |   -0.50 2231 |   +0.63  909 |   -3.55 1928 |  UTSA
1539  Ali Diouf                 =  +0.13      103  |   +1.05  652 |   -0.92 2619 |   -3.82 1956 |  Quinnipiac
1540  Akir Souare               =  +0.13      139  |   -0.21 1906 |   +0.34 1229 |   +8.42  835 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Joe Sayler                =  +0.13      263  |   +0.54 1092 |   -0.41 2112 |   +3.94 1202 |  South Dakota St.
1542  Jackson Cooper            =  +0.13      228  |   -0.32 2033 |   +0.45 1103 |   +0.00 1555 |  Indiana St.
1543  Deke Cooper Jr            =  +0.13      146  |   +0.24 1379 |   -0.12 1792 |   +2.48 1325 |  Army West Point
1544  Samuel Dada               =  +0.12      131  |   +0.90  777 |   -0.78 2499 |   -2.51 1830 |  Western Caro.
1545  Josh Hayes                =  +0.12      149  |   -0.93 2604 |   +1.05  538 |   -1.92 1770 |  Tarleton St.
1546  Jed Miller                =  +0.12      203  |   +0.29 1332 |   -0.17 1859 |   -1.62 1738 |  Montana St.
1547  Levi Ball                 =  +0.12      199  |   -0.57 2299 |   +0.69  845 |   +5.43 1073 |  Kennesaw St.
1548  Oskar Stumer              =  +0.12      261  |   -0.32 2023 |   +0.43 1123 |   -4.60 2024 |  Denver
1549  Jake Davis                =  +0.12      120  |   -1.10 2733 |   +1.21  423 |   -6.00 2152 |  Cal Poly
1550  B.B. Knight               =  +0.12       83  |   -0.20 1881 |   +0.31 1263 |   -1.51 1725 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Madden Collins            =  +0.12      332  |   +1.61  345 |   -1.49 3009 |   -3.28 1907 |  American
1552  Gavin Headings            =  +0.11      115  |   +0.34 1272 |   -0.23 1919 |   -4.83 2041 |  Cleveland St.
1553  Dallis Dillard            =  +0.11      147  |   +0.26 1352 |   -0.15 1841 |   -2.70 1848 |  Temple
1554  Didier Maleng             =  +0.11       78  |   -0.22 1921 |   +0.33 1238 |   -5.13 2072 |  Southern Ind.
1555  Tony Williams             =  +0.11      265  |   +0.02 1627 |   +0.09 1525 |   +0.46 1513 |  Fairfield
1556  Quintero Barnett          =  +0.11      284  |   -0.38 2098 |   +0.49 1061 |   -1.48 1719 |  Middle Tenn.
1557  Tylon Chatman             =  +0.11      206  |   -0.62 2346 |   +0.73  809 |   -3.67 1941 |  UNC Asheville
1558  Malick Diallo             =  +0.11      115  |   -0.61 2340 |   +0.72  818 |   +0.80 1474 |  Loyola Chicago
1559  Izzy Miles                =  +0.11       94  |   +0.01 1642 |   +0.10 1512 |   -6.79 2215 |  Northwestern St.
1560  Ethan Sabec               =  +0.11       85  |   -0.37 2096 |   +0.48 1065 |   +0.92 1463 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Bradyn Hubbard            =  +0.10      175  |   +1.21  554 |   -1.10 2772 |   -4.16 1988 |  Little Rock
1562  MJ Williams               =  +0.10      267  |   +1.12  606 |   -1.02 2696 |   -0.87 1641 |  Longwood
1563  Austin Williford          =  +0.10      209  |   -0.80 2503 |   +0.91  649 |   +5.54 1063 |  Saint Joseph's
1564  Billy Smith               =  +0.10      277  |   +1.07  634 |   -0.97 2663 |   +0.47 1510 |  IU Indy
1565  Antoine Lorick III        =  +0.10      193  |   -0.20 1883 |   +0.30 1284 |   -5.02 2059 |  Buffalo
1566  Julius Price              =  +0.10      356  |   +0.42 1200 |   -0.32 2024 |   +5.24 1084 |  Stanford
1567  Fallou Diagne             =  +0.10       84  |   +0.52 1106 |   -0.42 2129 |   -2.81 1861 |  Southern Miss.
1568  Ja'Corey Lipkins          =  +0.10      200  |   +0.07 1577 |   +0.02 1607 |   -4.29 2002 |  UNC Asheville
1569  Shawn Simmons II          =  +0.10       83  |   +0.13 1507 |   -0.03 1671 |   +4.91 1110 |  Houston Christian
1570  Elhadji Diallo            =  +0.09      133  |   -1.70 3074 |   +1.79  161 |   +0.07 1546 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Jackson Holcombe          =  +0.09      244  |   -0.51 2236 |   +0.60  943 |   +1.65 1411 |  Utah
1572  Justin Houser             =  +0.09      173  |   -0.16 1837 |   +0.25 1337 |   -3.63 1936 |  FGCU
1573  Chance Trujillo           =  +0.09      255  |   -0.74 2449 |   +0.83  716 |   +0.78 1478 |  Hawaii
1574  Xander Pintelon           =  +0.09      168  |   -0.38 2105 |   +0.47 1077 |   +6.98  936 |  Wake Forest
1575  Dalton Scantlebury        =  +0.08      129  |   +0.12 1516 |   -0.04 1682 |   +0.90 1464 |  Penn
1576  Jaheem Webber             =  +0.08      190  |   -0.03 1674 |   +0.11 1506 |   +4.95 1105 |  Southern Ill.
1577  Jacob Meyer               =  +0.08      349  |   -0.10 1773 |   +0.18 1419 |   +2.27 1348 |  Georgia St.
1578  Will McClendon            =  +0.08      220  |   +0.84  825 |   -0.76 2480 |   +2.79 1303 |  Pepperdine
1579  Tyler Nelson              =  +0.08      235  |   +1.66  318 |   -1.58 3042 |   +5.83 1039 |  UNCW
1580  Colin Hardrick            =  +0.08      171  |   +0.47 1140 |   -0.40 2100 |   +1.20 1438 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Tyran Mason               =  +0.08      266  |   -0.34 2049 |   +0.41 1146 |   +0.77 1479 |  ETSU
1582  Greg Jones                =  +0.08      239  |   +0.37 1243 |   -0.29 1997 |   -2.75 1853 |  American
1583  Kent Jackson              =  +0.08      266  |   -0.48 2208 |   +0.55  996 |   -6.47 2192 |  North Florida
1584  Tim Franks                =  +0.08      236  |   -0.07 1730 |   +0.15 1464 |   +0.79 1475 |  St. Thomas (MN)
1585  Hunter Carter             =  +0.08       90  |   -0.06 1711 |   +0.13 1479 |   -4.85 2042 |  Nicholls
1586  Tristan Thompson          =  +0.07      259  |   -1.36 2921 |   +1.43  302 |   -5.16 2077 |  Coastal Carolina
1587  Nyk Lewis                 =  +0.07      251  |   +0.67  966 |   -0.60 2331 |   +6.89  942 |  VCU
1588  Lincoln Goodwin           =  +0.07      290  |   +1.62  342 |   -1.55 3028 |   +3.32 1261 |  Kansas City
1589  Eli Pippins               =  +0.07      253  |   -0.38 2104 |   +0.45 1102 |  -19.50 3006 |  Mississippi Val.
1590  Josh Reed                 =  +0.07      270  |   +0.31 1309 |   -0.24 1939 |   +5.75 1049 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  BJ Omot                   =  +0.07      175  |   -0.24 1945 |   +0.31 1264 |   -3.44 1921 |  CSUN
1592  Courtland Muldrew         =  +0.07      114  |   -0.20 1882 |   +0.26 1322 |  +10.12  717 |  Georgia Tech
1593  Myles Blackley            =  +0.07      217  |   -0.83 2524 |   +0.90  660 |   -3.23 1904 |  New Hampshire
1594  Josh Harris               =  +0.06      241  |   +0.68  954 |   -0.62 2353 |   +3.29 1265 |  Fla. Atlantic
1595  Elijah Hulsewe            =  +0.06       77  |   +0.30 1322 |   -0.24 1934 |   +7.84  878 |  UCF
1596  Gioacchino Panzini        =  +0.06      119  |   -0.45 2187 |   +0.51 1036 |   +3.04 1289 |  Cornell
1597  Jabri Fitzpatrick         =  +0.06      226  |   +0.57 1070 |   -0.50 2236 |   +0.34 1532 |  Eastern Mich.
1598  Shaun Wysocki             =  +0.06      319  |   -0.04 1689 |   +0.10 1517 |   -5.00 2057 |  Denver
1599  Ivan Juric                =  +0.05      277  |   +0.10 1544 |   -0.04 1696 |   +5.63 1059 |  Penn St.
1600  CJ Happy                  =  +0.05      117  |   -0.61 2343 |   +0.67  874 |   +0.99 1457 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Thomas Allard             =  +0.05      271  |   +1.08  632 |   -1.03 2705 |   +6.79  953 |  Penn St.
1602  Cameron Grant             =  +0.05      253  |   +0.97  722 |   -0.92 2612 |   -3.96 1969 |  UNC Greensboro
1603  Baboucarr Njie            =  +0.05      153  |   -0.07 1735 |   +0.12 1492 |   -0.65 1618 |  Temple
1604  Rashaad Williams          =  +0.05      194  |   +0.34 1281 |   -0.29 1988 |   +0.81 1472 |  Ga. Southern
1605  Khani Rooths              =  +0.04      213  |   -0.69 2407 |   +0.73  799 |   +6.59  966 |  Oklahoma
1606  Wyatt DeGraaf             =  +0.04      106  |   +0.12 1517 |   -0.08 1745 |   -0.45 1598 |  Brown
1607  Diego Garavaglia          =  +0.04       89  |   +0.57 1064 |   -0.53 2254 |   +9.91  732 |  Rutgers
1608  Tom House                 =  +0.04      267  |   +0.75  894 |   -0.70 2425 |   +4.64 1135 |  Furman
1609  Brendan Coyle             =  +0.04      348  |   -0.08 1740 |   +0.12 1498 |   +2.34 1343 |  Siena
1610  Brandon Ivery             =  +0.04       81  |   -0.83 2521 |   +0.86  687 |   +3.14 1281 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Amir Taylor               =  +0.03      218  |   -0.25 1950 |   +0.28 1304 |   +3.29 1264 |  Kennesaw St.
1612  Assane Diop               =  +0.03      293  |   +1.35  476 |   -1.31 2909 |   +2.24 1352 |  Kansas City
1613  Louis Hutchinson          =  +0.03      125  |   -0.22 1915 |   +0.25 1340 |   -9.27 2435 |  West Ga.
1614  Jonathan Moss             =  +0.03      128  |   -0.61 2342 |   +0.64  894 |   -1.58 1730 |  App State
1615  Riley Massey              =  +0.03      331  |   +0.99  704 |   -0.96 2656 |   -5.06 2064 |  North Dakota St.
1616  Brandon Hall              =  +0.03       75  |   +0.25 1376 |   -0.22 1909 |   +4.33 1167 |  Duquesne
1617  Bowyn Beatty              =  +0.02      112  |   +0.51 1114 |   -0.49 2212 |   -2.18 1799 |  La Salle
1618  AJ Abrams                 =  +0.02      193  |   -0.32 2032 |   +0.34 1228 |  -19.72 3011 |  Mississippi Val.
1619  Tyler Wagner              =  +0.02      146  |   -0.50 2235 |   +0.52 1025 |   -2.98 1877 |  North Dakota
1620  Will Lovings-Watts        =  +0.02      255  |   +0.97  720 |   -0.95 2646 |   -8.51 2372 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Davian Williams           =  +0.02      167  |   -0.36 2082 |   +0.38 1186 |  -14.11 2791 |  Prairie View
1622  Isaiah Manning            =  +0.02      158  |   -0.44 2169 |   +0.46 1095 |   -3.00 1881 |  Western Caro.
1623  Chaze Harris              =  +0.02      194  |   +0.90  785 |   -0.88 2580 |   +4.17 1182 |  Charlotte
1624  Mister Dean               =  +0.02       78  |   -0.16 1835 |   +0.17 1433 |   -1.58 1731 |  UCF
1625  Mikah Ballew              =  +0.02      247  |   +0.58 1053 |   -0.57 2295 |   -3.16 1897 |  CSUN
1626  EESHER.SINGH.SARAI        =  +0.01      126  |   +0.46 1157 |   -0.44 2162 |   -8.52 2375 |  Winthrop
1627  Jameel Morris             =  +0.01      195  |   -0.21 1904 |   +0.22 1365 |  -12.09 2664 |  Bethune-Cookman
1628  Tiger Cuff                =  +0.01       83  |   -0.57 2296 |   +0.58  967 |   +1.88 1386 |  Hawaii
1629  Jaiden Martin             =  +0.01      178  |   +0.61 1025 |   -0.60 2333 |   -0.18 1575 |  Eastern Mich.
1630  Cian Medley               =  +0.01      349  |   -0.63 2361 |   +0.64  895 |   +1.71 1403 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Denis Badalau             =  +0.01       85  |   -0.46 2199 |   +0.47 1072 |   +3.30 1263 |  Towson
1632  Alton Hamilton IV         =  +0.01      267  |   -0.46 2197 |   +0.47 1078 |  -10.99 2584 |  Eastern Wash.
1633  Markus Maxwell-Grimes     =  +0.00      105  |   +0.44 1178 |   -0.43 2150 |   -7.29 2258 |  Mercyhurst
1634  Guillaume Grotzinger      =  +0.00      203  |   -0.23 1924 |   +0.23 1358 |   +1.56 1419 |  Loyola Chicago
1635  Ethan Kizer               =  +0.00      101  |   +0.13 1502 |   -0.13 1808 |   +0.67 1490 |  South Dakota
1636  Jovan Jester Jr.          =  +0.00      198  |   +0.29 1331 |   -0.29 1993 |   +0.76 1481 |  UC Irvine
1637  Maki Johnson              =  +0.00      200  |   +1.45  416 |   -1.45 2980 |   +1.68 1407 |  ETSU
1638  Latief Lorenzano-White    =  -0.00      236  |   -0.08 1746 |   +0.08 1543 |   -1.98 1778 |  Drexel
1639  Dillon Tingler            =  -0.00      161  |   -0.26 1961 |   +0.25 1334 |   -1.47 1716 |  Drexel
1640  TJ Burch                  =  -0.00      187  |   -0.41 2134 |   +0.40 1155 |   +0.90 1465 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Liam McChesney            =  -0.00      184  |   +0.35 1261 |   -0.35 2061 |   -4.98 2055 |  Manhattan
1642  Bradey Henige             =  -0.00      246  |   +1.17  572 |   -1.18 2824 |   +1.29 1433 |  Fresno St.
1643  Tyler Kropp               =  -0.01      183  |   -0.96 2625 |   +0.95  606 |   -3.93 1965 |  Washington St.
1644  Brice Dessert             =  -0.01      181  |   +0.06 1589 |   -0.06 1727 |  +12.27  568 |  LSU
1645  Kaden Tate                =  -0.01      173  |   -1.67 3065 |   +1.66  207 |   -6.22 2173 |  North Dakota St.
1646  Dylan Bordon              =  -0.01      303  |   -0.33 2046 |   +0.32 1251 |   +3.01 1291 |  San Francisco
1647  Javion Guy-King           =  -0.01      157  |   -0.60 2325 |   +0.58  961 |   -2.31 1812 |  Ball St.
1648  Phat Phat Brooks          =  -0.01      292  |   +1.01  692 |   -1.02 2693 |   -5.78 2131 |  Central Mich.
1649  Howie Keene               =  -0.01      186  |   -0.07 1734 |   +0.06 1569 |   -2.43 1825 |  Montana St.
1650  Jarred Hall               =  -0.01      135  |   +0.71  928 |   -0.72 2441 |   -1.46 1715 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Dylan Benner              =  -0.01      155  |   -0.36 2083 |   +0.35 1218 |   -2.27 1808 |  Army West Point
1652  Samuel Hincapie           =  -0.02      263  |   -0.20 1889 |   +0.18 1410 |   -1.28 1695 |  North Dakota
1653  Ante Beljan               =  -0.02      131  |   +0.65  980 |   -0.66 2392 |   -1.75 1757 |  UNC Greensboro
1654  Maximo Adams              =  -0.02      217  |   -0.96 2629 |   +0.95  613 |   +4.26 1175 |  North Carolina
1655  Isaiah Walter             =  -0.02      279  |   +0.20 1424 |   -0.22 1912 |   -1.77 1760 |  UMass Lowell
1656  Myles Mayfield            =  -0.02      261  |   +0.29 1337 |   -0.31 2013 |   -5.18 2079 |  UNC Asheville
1657  Micah Smith               =  -0.02      154  |   -0.14 1818 |   +0.12 1493 |   -5.24 2084 |  West Ga.
1658  Jaden Johnson             =  -0.02      239  |   +1.54  372 |   -1.56 3035 |   -1.02 1661 |  La Salle
1659  Aeneas Alexander          =  -0.02      184  |   -0.57 2297 |   +0.55 1003 |   +3.22 1270 |  North Texas
1660  Tayeshaun Smith           =  -0.02      123  |   -0.62 2348 |   +0.60  945 |   -4.18 1992 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Cole Crissman             =  -0.03       88  |   -0.94 2606 |   +0.91  645 |   -1.85 1767 |  Ga. Southern
1662  Youssouf Singare          =  -0.03      170  |   -1.06 2701 |   +1.02  560 |  -21.53 3065 |  Wagner
1663  Cam'Ron Fletcher          =  -0.04      185  |   -0.99 2655 |   +0.96  603 |  +11.91  594 |  High Point
1664  Kedrick Curtis            =  -0.04      263  |   +1.59  352 |   -1.62 3059 |   -1.96 1776 |  Sacred Heart
1665  Max Majerle               =  -0.04      144  |   +1.34  482 |   -1.38 2946 |   -9.80 2488 |  Northern Ariz.
1666  Chudi Dioramma            =  -0.04      160  |   +0.05 1592 |   -0.09 1765 |   +2.48 1324 |  CSU Bakersfield
1667  Jasraj Gill               =  -0.04      281  |   +0.23 1390 |   -0.27 1967 |   -2.34 1814 |  Lafayette
1668  Je'Shawn Stevenson        =  -0.04      295  |   +0.26 1363 |   -0.30 2006 |   +1.84 1387 |  North Texas
1669  Carter Bjerke             =  -0.04      279  |   +0.35 1265 |   -0.39 2097 |   +1.61 1416 |  St. Thomas (MN)
1670  TJ Robinson               =  -0.05      195  |   -0.12 1796 |   +0.08 1544 |   -1.20 1683 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Quentin Heady             =  -0.05      132  |   +1.30  504 |   -1.35 2924 |   -9.90 2501 |  Bethune-Cookman
1672  Trevor Manhertz           =  -0.05      124  |   +0.59 1043 |   -0.64 2369 |  +12.82  525 |  Indiana
1673  Liutauras Lelevicius      =  -0.05      257  |   +0.25 1366 |   -0.30 2007 |   +3.12 1283 |  Clemson
1674  Jaion Pitt                =  -0.05      272  |   -0.13 1807 |   +0.08 1536 |   +1.41 1427 |  Pacific
1675  Eli Sancomb               =  -0.05      259  |   +0.74  899 |   -0.79 2502 |   +0.38 1524 |  Liberty
1676  Demetrius Lilley          =  -0.05      258  |   +0.07 1575 |   -0.13 1811 |   -1.19 1681 |  Binghamton
1677  Adrian Shackleton         =  -0.05      182  |   -0.22 1918 |   +0.16 1443 |   -3.48 1923 |  Tarleton St.
1678  Sasha Savkov              =  -0.06      270  |   -0.43 2160 |   +0.38 1184 |   +2.63 1311 |  UT Martin
1679  Hudson Franz              =  -0.06      309  |   -0.45 2179 |   +0.39 1171 |   -4.79 2039 |  Maine
1680  Caleb Hollenbeck          =  -0.06      198  |   +1.16  582 |   -1.21 2854 |   +3.84 1210 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Truman Claytor IV         =  -0.06      379  |   -0.80 2499 |   +0.74  795 |   -1.32 1701 |  Ga. Southern
1682  Sasa Ciani                =  -0.06      111  |   -0.12 1798 |   +0.06 1563 |   -7.93 2324 |  Sacramento St.
1683  Zsombor Maronka           =  -0.06      119  |   +1.02  675 |   -1.08 2756 |  +11.03  650 |  St. John's (NY)
1684  Mayar Wol                 =  -0.06       81  |   -0.77 2471 |   +0.71  831 |   +9.61  752 |  Seton Hall
1685  Luka Toews                =  -0.07      203  |   -0.39 2108 |   +0.32 1255 |   +4.46 1156 |  Furman
1686  Julian Bowie              =  -0.07      170  |   +1.22  547 |   -1.28 2890 |   +2.43 1331 |  Boise St.
1687  Abdou Toure               =  -0.07      111  |   +0.08 1570 |   -0.15 1840 |  +12.12  579 |  Arkansas
1688  Tyler Rolison             =  -0.07      314  |   +0.85  814 |   -0.92 2618 |   -9.14 2427 |  Southeastern La.
1689  Takai Simpkins            =  -0.07      223  |   +0.86  807 |   -0.94 2631 |   -8.04 2335 |  Lipscomb
1690  Clayton Parker            =  -0.07      249  |   +1.64  334 |   -1.71 3097 |   -7.31 2263 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Michael Walz              =  -0.08      187  |   -0.65 2367 |   +0.57  977 |   +4.38 1161 |  Charlotte
1692  Kareem Thomas             =  -0.08       78  |   -1.82 3118 |   +1.74  183 |  +11.92  593 |  Seton Hall
1693  Jeremiah Jenkins          =  -0.08      341  |   -0.09 1759 |   +0.01 1621 |   -1.68 1746 |  Brown
1694  Eian Elmer                =  -0.08      205  |   -0.44 2173 |   +0.36 1203 |   +3.90 1208 |  Wisconsin
1695  Chuck Love III            =  -0.08      171  |   -0.25 1953 |   +0.17 1435 |   -7.23 2254 |  Austin Peay
1696  Victor Valdes             =  -0.08      246  |   +0.17 1460 |   -0.26 1952 |   +3.64 1226 |  Georgia Tech
1697  Bryson Wilson             =  -0.08      124  |   -0.46 2200 |   +0.38 1178 |   -5.84 2136 |  Saint Peter's
1698  Roger Fabrega Urpina      =  -0.08      294  |   +0.82  841 |   -0.90 2593 |   +2.46 1329 |  Fresno St.
1699  Ryan Sabol                =  -0.08       87  |   +0.14 1489 |   -0.23 1922 |   +9.23  780 |  Providence
1700  Mert Kocagozoglu          =  -0.09      127  |   +0.76  877 |   -0.85 2563 |   -7.79 2311 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  James O'Donnell           =  -0.09      100  |   -0.20 1880 |   +0.11 1507 |   -1.99 1780 |  Portland
1702  Nate Guerengomba          =  -0.09      117  |   +0.38 1236 |   -0.47 2194 |   -7.84 2313 |  Quinnipiac
1703  Dean Shepherd             =  -0.09      130  |   -0.02 1670 |   -0.07 1736 |   +0.62 1498 |  Delaware St.
1704  Cameron Jackson           =  -0.10      157  |   +1.19  560 |   -1.29 2896 |   -1.78 1762 |  Radford
1705  Terry Coner Jr.           =  -0.10      314  |   +0.33 1283 |   -0.43 2144 |   -1.69 1748 |  California Baptist
1706  Papa Amadou Kante         =  -0.10      145  |   +0.21 1421 |   -0.31 2012 |   -4.86 2043 |  Little Rock
1707  Ramel Bethea              =  -0.10       85  |   -0.51 2237 |   +0.40 1156 |   -5.25 2085 |  The Citadel
1708  Collin O'Connor           =  -0.10      123  |   +0.13 1501 |   -0.23 1930 |   +1.71 1404 |  Stony Brook
1709  Jaden Slaughter           =  -0.11      211  |   +0.15 1481 |   -0.26 1955 |   -2.55 1834 |  Sacred Heart
1710  Cameron Elwer             =  -0.11      191  |   +0.93  755 |   -1.03 2711 |   +4.54 1147 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  BJ Ward                   =  -0.11      273  |   +0.32 1304 |   -0.43 2148 |   -0.99 1657 |  ETSU
1712  James Graham              =  -0.11      241  |   -0.41 2136 |   +0.29 1289 |   -2.00 1783 |  Alabama A&M
1713  Ashton Reynolds           =  -0.12      141  |   -0.31 2022 |   +0.20 1390 |   -6.97 2231 |  Central Conn. St.
1714  Tyler Mason               =  -0.12      211  |   -0.98 2638 |   +0.86  692 |   -8.52 2373 |  N.C. Central
1715  Trey Harris III           =  -0.12      154  |   +0.16 1474 |   -0.28 1976 |   -3.39 1915 |  Tarleton St.
1716  Elías Pálsson             =  -0.12       82  |   +0.20 1430 |   -0.32 2028 |  -11.00 2585 |  Detroit Mercy
1717  Mason Ritter              =  -0.12      263  |   +0.58 1059 |   -0.70 2422 |   +3.97 1195 |  Columbia
1718  Camden Cerese             =  -0.12       78  |   -0.33 2039 |   +0.20 1388 |   -5.05 2062 |  Southern Miss.
1719  Tiefing Diawara           =  -0.13       97  |   +1.03  674 |   -1.15 2809 |   +6.24 1000 |  South Fla.
1720  Youssouf Traore           =  -0.13      167  |   +0.99  700 |   -1.12 2788 |   +4.79 1121 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  KK Robinson               =  -0.13      132  |   -0.31 2010 |   +0.18 1418 |   -7.31 2261 |  New Mexico St.
1722  Jaquan Womack             =  -0.13      263  |   +0.32 1306 |   -0.44 2160 |   +3.39 1254 |  Towson
1723  Alliou Fall               =  -0.13      144  |   -1.37 2925 |   +1.24  414 |   -0.22 1580 |  Iona
1724  Tahlan Pettway            =  -0.13      303  |   +1.59  350 |   -1.72 3100 |   +4.89 1112 |  UNCW
1725  Mier Panoam               =  -0.13      294  |   +0.67  969 |   -0.80 2509 |   -1.64 1741 |  UT Arlington
1726  Cade Kelderman            =  -0.13      351  |   +0.24 1383 |   -0.37 2080 |   -2.18 1797 |  South Dakota
1727  Jaxson Terry              =  -0.13      111  |   +0.74  898 |   -0.88 2579 |   -1.19 1682 |  Boston U.
1728  Ricky Liburd              =  -0.13      200  |   +0.03 1615 |   -0.17 1850 |   +2.94 1295 |  Michigan
1729  Sami Pissis               =  -0.13      227  |   +0.26 1362 |   -0.39 2099 |   -1.49 1721 |  Alabama A&M
1730  Louis OKeefe              =  -0.14      120  |   -1.29 2876 |   +1.15  468 |   -1.23 1688 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Anthony Robinson          =  -0.14      216  |   +1.21  552 |   -1.35 2923 |   +2.21 1356 |  Pepperdine
1732  Antione West              =  -0.14      270  |   -0.27 1975 |   +0.13 1478 |   +1.89 1382 |  Purdue
1733  Anthony Ruffolo           =  -0.15      339  |   +0.03 1616 |   -0.18 1865 |   -0.68 1621 |  Charleston So.
1734  RJ Nance                  =  -0.15      177  |   -1.07 2716 |   +0.93  624 |   -4.07 1982 |  Portland
1735  Amaree Abram              =  -0.15      247  |   -0.92 2595 |   +0.78  762 |   -2.41 1821 |  Drexel
1736  Noah Williams             =  -0.15      159  |   -1.32 2899 |   +1.18  458 |   -4.56 2021 |  Bradley
1737  Jack Medalie              =  -0.15      102  |   -0.61 2332 |   +0.46 1097 |   -9.76 2478 |  Stonehill
1738  Roi Behar                 =  -0.15      263  |   -0.43 2162 |   +0.28 1301 |   -5.80 2134 |  Bryant
1739  Mikey Williams            =  -0.15       99  |   -1.39 2939 |   +1.24  413 |   -7.59 2291 |  Sacramento St.
1740  Stephen Williams          =  -0.16      251  |   +0.92  765 |   -1.08 2747 |   +1.16 1443 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Francis Chukwudebelu      =  -0.16       86  |   -0.45 2184 |   +0.29 1297 |   +1.90 1381 |  Santa Clara
1742  Ogbe Uagboe               =  -0.16      151  |   -0.22 1914 |   +0.05 1578 |   -5.24 2083 |  Cleveland St.
1743  Aliou Maiga               =  -0.16      103  |   +0.25 1370 |   -0.41 2120 |   +5.02 1101 |  Arkansas St.
1744  Jamal Sumlin              =  -0.17      217  |   +0.45 1166 |   -0.62 2351 |   -1.58 1729 |  Kent St.
1745  Sebastian Akins           =  -0.17      227  |   -0.52 2242 |   +0.35 1215 |   -3.17 1898 |  Washington St.
1746  Jah Hatchett              =  -0.17      282  |   -0.41 2139 |   +0.24 1343 |   -0.28 1585 |  Fairfield
1747  Grant Best                =  -0.17      285  |   -0.34 2048 |   +0.16 1442 |   -1.60 1735 |  Air Force
1748  Emmanuel Stephen          =  -0.17       75  |   +0.37 1245 |   -0.54 2265 |   -5.17 2078 |  CSUN
1749  Justin Moore              =  -0.17      289  |   -0.39 2111 |   +0.21 1374 |   -6.81 2217 |  Hofstra
1750  Dwayne Aristode           =  -0.18      122  |   +0.82  838 |   -1.00 2681 |   -2.30 1811 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Vernon Collins Jr.        =  -0.18       99  |   -0.69 2411 |   +0.52 1032 |   -5.70 2125 |  UNC Greensboro
1752  George Natsvlishvili      =  -0.18      152  |   +0.51 1111 |   -0.69 2416 |   -3.18 1899 |  Winthrop
1753  Ty Robinson               =  -0.18      179  |   -0.34 2051 |   +0.16 1448 |   -9.17 2430 |  Central Ark.
1754  Terrell Wright            =  -0.18      155  |   -0.51 2241 |   +0.33 1237 |   -4.70 2031 |  UTRGV
1755  Jaylen Colon              =  -0.18      294  |   +0.27 1349 |   -0.45 2169 |   -2.28 1809 |  App State
1756  Marcus Jackson            =  -0.18      106  |   -0.75 2456 |   +0.57  978 |   -7.31 2262 |  Mercyhurst
1757  Brandon Rechsteiner       =  -0.18      330  |   -0.20 1888 |   +0.02 1614 |   -3.59 1931 |  Kansas St.
1758  Mathis Courbon            =  -0.18      115  |   -0.52 2244 |   +0.34 1235 |  +10.80  665 |  Murray St.
1759  EJ Walker                 =  -0.18      148  |   -0.06 1714 |   -0.12 1803 |   -3.75 1950 |  Western Ky.
1760  Alec Squires              =  -0.18      148  |   +0.19 1445 |   -0.37 2078 |   +3.45 1251 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Nehemiah Lawrence         =  -0.18      106  |   -0.80 2501 |   +0.62  920 |  -12.80 2709 |  Hampton
1762  Eric Acker                =  -0.18      300  |   -0.17 1855 |   -0.01 1652 |   -5.87 2140 |  Northern Ky.
1763  Marshal Destremau         =  -0.19       80  |   -0.99 2651 |   +0.80  739 |   -8.75 2392 |  West Ga.
1764  Mari Jordan               =  -0.19      212  |   -0.41 2135 |   +0.22 1369 |  -12.11 2665 |  Bethune-Cookman
1765  Eoin Dillon               =  -0.19      141  |   -0.42 2151 |   +0.23 1357 |   -2.55 1835 |  Belmont
1766  Mynor Strong              =  -0.19      352  |   -0.30 2005 |   +0.11 1505 |   -1.78 1761 |  Toledo
1767  Ryan Kalambay             =  -0.19      123  |   -1.15 2777 |   +0.96  600 |   +2.26 1351 |  St. Bonaventure
1768  Jasiah Jervis             =  -0.19      246  |   -0.61 2341 |   +0.42 1134 |   +8.12  855 |  Michigan St.
1769  Timotej Malovec           =  -0.19      179  |   +0.84  823 |   -1.03 2710 |   -5.59 2115 |  Kansas St.
1770  Zamoku Weluche-Ume        =  -0.19       88  |   -0.26 1965 |   +0.07 1555 |   +0.42 1521 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Isaiah Abraham            =  -0.19      234  |   +0.08 1566 |   -0.28 1969 |   -1.45 1713 |  Kansas St.
1772  Jaden Jackson             =  -0.20      356  |   +0.50 1126 |   -0.70 2420 |   +1.77 1397 |  Georgia St.
1773  Jayshayne Woodard         =  -0.20       95  |   -0.33 2047 |   +0.14 1473 |   +0.43 1520 |  East Carolina
1774  Josh Ahayere              =  -0.20      246  |   +0.92  762 |   -1.11 2783 |   -3.02 1882 |  Colgate
1775  Maksim Brnovic            =  -0.20      135  |   +0.40 1215 |   -0.60 2336 |   +6.92  940 |  Arizona
1776  Aiden Disu                =  -0.20      234  |   -0.76 2465 |   +0.56  981 |   +0.34 1530 |  Iona
1777  Larry Johnson             =  -0.20      179  |   +0.42 1189 |   -0.63 2359 |   +1.49 1422 |  McNeese
1778  Jaylen Washington         =  -0.20      241  |   -0.61 2335 |   +0.41 1154 |   +2.65 1310 |  Western Mich.
1779  Sawyer Dotson             =  -0.20      121  |   -0.57 2305 |   +0.37 1191 |  -11.02 2587 |  Lipscomb
1780  Gabriel Ferreira          =  -0.20      131  |   -1.24 2827 |   +1.03  550 |   -6.18 2170 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Hudson Ward               =  -0.20      215  |   +1.08  627 |   -1.29 2893 |   -3.08 1890 |  Idaho
1782  KJ Martin Jr.             =  -0.21      197  |   +0.67  968 |   -0.87 2577 |   +2.83 1298 |  San Jose St.
1783  Ndewedo Newbury           =  -0.21      164  |   -0.95 2611 |   +0.74  793 |   +4.12 1186 |  San Francisco
1784  Colton Watson             =  -0.21       91  |   -0.35 2063 |   +0.14 1469 |   -3.51 1924 |  Lehigh
1785  Nate Malosa               =  -0.21      200  |   -1.45 2963 |   +1.24  408 |  -13.42 2750 |  Milwaukee
1786  Dezdrick Lindsay          =  -0.21      156  |   +0.28 1341 |   -0.49 2218 |   -5.55 2107 |  Kansas St.
1787  Almar Atlason             =  -0.21      194  |   +0.28 1343 |   -0.49 2220 |   +4.66 1133 |  Miami (OH)
1788  Jayson Peterson           =  -0.22      180  |   -0.90 2575 |   +0.68  855 |   -5.56 2111 |  UTSA
1789  Jackson Paveletzke        =  -0.22      269  |   +0.34 1275 |   -0.56 2287 |   +2.68 1306 |  Ohio
1790  Sash Gavalyugov           =  -0.22      228  |   +0.51 1118 |   -0.73 2449 |   +4.29 1171 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  RJ Greer                  =  -0.22      140  |   +0.68  959 |   -0.90 2594 |   -3.73 1947 |  UNC Greensboro
1792  KC Ugwuakazi              =  -0.22      201  |   -0.76 2464 |   +0.54 1010 |  -11.16 2602 |  Robert Morris
1793  Declan Wucherpfennig      =  -0.22      255  |   -1.61 3040 |   +1.39  328 |   +2.30 1347 |  Fairfield
1794  Aaron Gutman              =  -0.22      241  |   -0.48 2220 |   +0.26 1333 |   -1.30 1698 |  Evansville
1795  Trashaun Combs-Pierce     =  -0.23       87  |   -0.44 2175 |   +0.21 1372 |   -6.43 2186 |  Louisiana Tech
1796  Ruey Ruey                 =  -0.23      250  |   -0.29 1996 |   +0.06 1571 |   -2.53 1831 |  Niagara
1797  Carson Johnson            =  -0.24      352  |   -0.67 2393 |   +0.44 1121 |   -5.34 2091 |  Denver
1798  Braelon Green             =  -0.24      243  |   -0.40 2129 |   +0.16 1440 |   -0.49 1605 |  Eastern Mich.
1799  Alessandro Perotti        =  -0.24      152  |   -0.95 2614 |   +0.71  829 |   -4.19 1993 |  USC Upstate
1800  Malek Gomma               =  -0.24      125  |   -0.51 2238 |   +0.27 1314 |   +0.64 1495 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Jasiah Cannady            =  -0.24      270  |   -0.82 2514 |   +0.58  969 |   -1.48 1720 |  UMass Lowell
1802  Julian Adigun             =  -0.24       92  |   -0.19 1868 |   -0.06 1711 |  -10.49 2546 |  Harvard
1803  LJ Wells                  =  -0.24       92  |   +0.10 1545 |   -0.34 2048 |   +1.99 1371 |  Louisville
1804  AJ Casey                  =  -0.24      106  |   -0.12 1799 |   -0.12 1795 |   +0.86 1466 |  Evansville
1805  JJ Gray                   =  -0.25      173  |   +0.87  805 |   -1.11 2777 |   -7.15 2250 |  Long Beach St.
1806  Curtis Stinson Jr.        =  -0.25      235  |   -1.16 2785 |   +0.91  637 |   -7.84 2314 |  Cleveland St.
1807  Kheni Briggs              =  -0.25       76  |   -0.33 2040 |   +0.08 1541 |   -4.74 2035 |  New Haven
1808  Colt Langdon              =  -0.25      106  |   +0.07 1579 |   -0.31 2018 |   +1.89 1383 |  Marshall
1809  Julen Iturbe              =  -0.25      285  |   +0.08 1572 |   -0.33 2038 |   -3.47 1922 |  American
1810  KC Ibekwe                 =  -0.25      172  |   -0.88 2563 |   +0.64  906 |   -2.57 1839 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Marvin McGhee IV          =  -0.25      140  |   +0.77  871 |   -1.02 2704 |   +7.33  911 |  UC Santa Barbara
1812  Aleks Szymczyk            =  -0.25       76  |   -0.31 2017 |   +0.06 1562 |   -1.04 1664 |  UC Davis
1813  Osmar Garcia-Araujo       =  -0.25      115  |   -0.31 2008 |   +0.05 1579 |   -3.39 1916 |  Liberty
1814  Kareem Stagg              =  -0.26      200  |   +1.32  498 |   -1.57 3038 |   +2.03 1368 |  Georgia
1815  Tristan Gross             =  -0.26      263  |   -0.58 2307 |   +0.32 1252 |   -3.64 1937 |  Radford
1816  Nick Jefferson            =  -0.26      268  |   +0.35 1258 |   -0.61 2347 |   -6.77 2211 |  Hofstra
1817  Mikhail Dulkay            =  -0.26      137  |   -0.89 2571 |   +0.63  907 |   -7.76 2308 |  Louisiana
1818  Eternity Eguagie          =  -0.26      199  |   +0.53 1097 |   -0.79 2503 |   -0.12 1569 |  Rice
1819  Owen Kelly                =  -0.26      290  |   -0.32 2027 |   +0.06 1574 |   -2.64 1844 |  Lafayette
1820  Filip Borovicanin         =  -0.26      280  |   -0.21 1899 |   -0.06 1715 |   +7.24  917 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Adante’ Holiman           =  -0.27      216  |   +0.75  891 |   -1.02 2697 |   +4.49 1154 |  Old Dominion
1822  Ousmane Ndour             =  -0.27      169  |   -0.14 1814 |   -0.13 1818 |   +0.21 1537 |  North Texas
1823  Sheridan Sharp            =  -0.27      246  |   -0.87 2552 |   +0.60  942 |   -9.10 2425 |  Nicholls
1824  Mikhail Pocknett          =  -0.27      185  |   -0.10 1778 |   -0.17 1854 |  -12.42 2686 |  Gardner-Webb
1825  Marvin Christie III       =  -0.27       82  |   -0.87 2550 |   +0.59  947 |   -5.87 2139 |  Jacksonville St.
1826  Frederik Erichsen         =  -0.27      247  |   -0.88 2559 |   +0.60  936 |   -3.73 1948 |  Radford
1827  Kosy Akametu              =  -0.28      111  |   -0.54 2272 |   +0.27 1316 |   -6.13 2167 |  Iona
1828  Dimitri Clerc             =  -0.28       83  |   -0.25 1959 |   -0.02 1662 |   -0.97 1655 |  Massachusetts
1829  Luka Skoric               =  -0.28      124  |   -0.57 2304 |   +0.30 1282 |   +5.51 1067 |  San Diego St.
1830  EJ King                   =  -0.28       82  |   +0.67  962 |   -0.95 2647 |  -10.45 2541 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Quincy Wadley             =  -0.28      107  |   +0.84  822 |   -1.12 2789 |   +3.52 1243 |  Oklahoma
1832  Malik Ferguson            =  -0.28      169  |   -0.56 2291 |   +0.28 1305 |  -19.84 3016 |  Southern U.
1833  Yoav Vitlem               =  -0.28      283  |   -1.23 2822 |   +0.95  612 |   +2.26 1350 |  San Francisco
1834  Noah Pagotto              =  -0.28      285  |   -0.33 2045 |   +0.05 1584 |   -4.93 2054 |  Northern Ky.
1835  Drew Fuquay               =  -0.28      149  |   -1.08 2722 |   +0.80  738 |   -7.62 2297 |  Coastal Carolina
1836  Maurice Vassel            =  -0.28      114  |   -0.96 2624 |   +0.68  864 |  -10.65 2552 |  N.C. Central
1837  Dace Pleasant             =  -0.28      152  |   -1.46 2973 |   +1.18  454 |  -10.50 2547 |  Omaha
1838  Saxton Simley             =  -0.29      127  |   +0.20 1433 |   -0.49 2213 |   +2.00 1369 |  N.C. A&T
1839  Alex Egbuonu              =  -0.29       98  |   +0.16 1470 |   -0.45 2175 |  +11.34  631 |  Marquette
1840  Cole McCormick            =  -0.29      160  |   -0.19 1869 |   -0.11 1773 |   -9.66 2471 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Deng Deng                 =  -0.30       86  |   -0.53 2255 |   +0.24 1355 |   -1.42 1710 |  Utah Valley
1842  Levi Valdo                =  -0.30      148  |   +0.15 1484 |   -0.45 2165 |   -8.43 2362 |  UNI
1843  Stevie Elam               =  -0.30      183  |   +0.34 1279 |   -0.63 2367 |   +4.16 1183 |  Miami (OH)
1844  Zach Howell               =  -0.30      254  |   +0.76  879 |   -1.06 2729 |   +1.49 1423 |  Bowling Green
1845  Jack Daugherty            =  -0.30       84  |   -0.30 2002 |   +0.00 1633 |   -2.06 1788 |  NIU
1846  Cameron Ward              =  -0.30      190  |   +0.18 1453 |   -0.48 2200 |   +7.32  912 |  Michigan St.
1847  Makhai Valentine          =  -0.30      215  |   -0.20 1886 |   -0.10 1771 |   +9.71  745 |  George Mason
1848  Nick Petronio             =  -0.30      258  |   -0.14 1821 |   -0.16 1846 |   +0.46 1512 |  Delaware
1849  Christian Alston          =  -0.30      145  |   +0.53 1099 |   -0.83 2544 |   -5.61 2116 |  Tennessee St.
1850  Dean Hogans               =  -0.30      122  |   +0.01 1635 |   -0.32 2025 |   -4.93 2053 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Caleb Jones               =  -0.30      320  |   +2.03  188 |   -2.33 3216 |   -8.43 2361 |  Queens (NC)
1852  Lazerek Houston           =  -0.30      294  |   +1.11  611 |   -1.42 2970 |   -3.94 1967 |  Washington St.
1853  Jacoby Hill               =  -0.31      247  |   -0.74 2450 |   +0.44 1120 |   +3.73 1220 |  Kennesaw St.
1854  Samuel Nosakhare          =  -0.31      192  |   +0.10 1542 |   -0.41 2116 |  -11.39 2612 |  Gardner-Webb
1855  Turk Brown                =  -0.31      209  |   +0.79  859 |   -1.10 2762 |   -5.69 2121 |  FGCU
1856  Tony Duckett              =  -0.31      201  |   -0.61 2334 |   +0.30 1285 |   -2.60 1841 |  UC Riverside
1857  Tey Barbour               =  -0.31      265  |   +0.16 1471 |   -0.47 2198 |   -7.76 2309 |  Harvard
1858  Simeon Wilcher            =  -0.31      176  |   -0.41 2137 |   +0.10 1518 |   +6.37  981 |  Seton Hall
1859  Michael Eley              =  -0.31      193  |   -1.11 2738 |   +0.79  742 |  -17.21 2934 |  Prairie View
1860  Kota Suttle Jr.           =  -0.32      115  |   -0.47 2204 |   +0.16 1457 |   -3.06 1886 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Anthony Gause             =  -0.32       86  |   +0.03 1624 |   -0.34 2051 |  -22.89 3105 |  Prairie View
1862  Daniel Rouzan             =  -0.32      137  |   +0.59 1042 |   -0.91 2610 |  -14.16 2793 |  Bethune-Cookman
1863  Pape N'Diaye              =  -0.32      114  |   -1.28 2868 |   +0.95  607 |   -5.40 2098 |  Kansas St.
1864  Sammie Yeanay             =  -0.33      182  |   -0.70 2418 |   +0.38 1185 |   +3.71 1221 |  California
1865  Martin Minarovjech        =  -0.33       77  |   -0.11 1786 |   -0.21 1903 |   +1.78 1394 |  Lamar University
1866  Krystian Lewis            =  -0.33      348  |   +0.18 1454 |   -0.51 2238 |   -0.52 1607 |  Tulane
1867  Juan Cranford, Jr.        =  -0.33      152  |   +0.35 1269 |   -0.68 2405 |   -1.24 1689 |  Bowling Green
1868  Jase Butler               =  -0.33      353  |   +0.91  769 |   -1.24 2873 |   -0.41 1596 |  Colorado St.
1869  Jack Karasinski           =  -0.33      196  |   +0.20 1432 |   -0.53 2259 |   -2.91 1873 |  Northwestern
1870  Chase Cormier             =  -0.34      221  |   -0.68 2403 |   +0.35 1220 |   -5.99 2151 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Junjie Wang               =  -0.34      263  |   -1.17 2790 |   +0.83  718 |   -1.74 1756 |  Massachusetts
1872  David Thomas              =  -0.34      303  |   +0.60 1030 |   -0.94 2639 |   +1.65 1412 |  Georgia St.
1873  Eli Wilborn               =  -0.34      157  |   -1.34 2909 |   +1.00  575 |   -3.07 1887 |  Merrimack
1874  Jeremy Lorenz             =  -0.35      287  |   +0.71  923 |   -1.06 2731 |   +0.51 1503 |  St. Thomas (MN)
1875  Lenni Kunzewitsch         =  -0.35      182  |   +1.50  397 |   -1.85 3134 |   +0.82 1469 |  South Alabama
1876  Andrew Urosevic           =  -0.35       91  |   -0.34 2055 |   -0.01 1649 |   -4.92 2051 |  Lehigh
1877  Josiah Dotzler            =  -0.35      294  |   +0.09 1557 |   -0.44 2159 |   -2.14 1794 |  South Dakota
1878  Chance Puryear            =  -0.36      181  |   -0.05 1696 |   -0.31 2019 |   -2.00 1782 |  Indiana St.
1879  Eric Chatfield Jr         =  -0.36      145  |   +0.04 1598 |   -0.40 2107 |   -6.62 2201 |  Bryant
1880  Matai Baptiste            =  -0.36      181  |   +0.39 1226 |   -0.75 2467 |   -1.02 1660 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Axton Perry               =  -0.36      148  |   +0.78  867 |   -1.14 2799 |  -11.07 2592 |  Southeast Mo. St.
1882  Darius Washington III     =  -0.36      246  |   -0.76 2467 |   +0.40 1160 |   -6.01 2153 |  Coastal Carolina
1883  Anquan Boldin Jr.         =  -0.36      178  |   +0.06 1584 |   -0.43 2140 |  -10.12 2517 |  Stonehill
1884  Connor Dow                =  -0.37      116  |   +0.11 1530 |   -0.48 2201 |   -5.86 2138 |  Oral Roberts
1885  Filip Brankovic           =  -0.37      101  |   -0.90 2577 |   +0.53 1015 |   +6.72  958 |  High Point
1886  Jackson Crawford          =  -0.37      277  |   +0.01 1643 |   -0.38 2083 |   -1.95 1774 |  Charleston So.
1887  Drew Steffe               =  -0.37      241  |   +0.07 1580 |   -0.43 2151 |   -7.39 2272 |  Buffalo
1888  Hayden Johns              =  -0.37      173  |   -0.58 2309 |   +0.21 1376 |   -7.88 2318 |  Vermont
1889  Zack Parks                =  -0.37      217  |   -0.14 1817 |   -0.23 1924 |   -2.06 1789 |  North Dakota
1890  Edwin Daniel              =  -0.37       96  |   -1.27 2866 |   +0.90  651 |   +0.81 1473 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Jeremiah Johnson          =  -0.37       99  |   -0.30 2004 |   -0.07 1737 |   +1.23 1435 |  Tulsa
1892  Noah Otshudi              =  -0.37      339  |   -0.79 2487 |   +0.41 1144 |   +2.47 1327 |  Marshall
1893  Samson Reilly             =  -0.37      232  |   +1.83  246 |   -2.20 3201 |   -4.02 1978 |  Sacred Heart
1894  Taye Moore                =  -0.38      161  |   -1.15 2781 |   +0.78  763 |   -7.43 2277 |  Western Ill.
1895  Luca Ace-Nasteski         =  -0.38      142  |   -1.10 2737 |   +0.72  815 |   -8.82 2401 |  Harvard
1896  Shareef Jackson           =  -0.38      254  |   -0.59 2313 |   +0.21 1382 |   -3.08 1889 |  Lafayette
1897  Jovani Ruff               =  -0.38      126  |   -1.14 2768 |   +0.76  779 |   +0.30 1534 |  California
1898  Kelvin Odih               =  -0.38      162  |   -0.39 2107 |   +0.00 1630 |   +1.10 1446 |  Fordham
1899  Isak Homelius             =  -0.38      168  |   +0.82  840 |   -1.20 2847 |  -12.39 2681 |  Eastern Wash.
1900  Mike Price                =  -0.38      291  |   +0.56 1073 |   -0.95 2643 |  -11.16 2603 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Jaden Winston             =  -0.39      200  |   -0.45 2191 |   +0.07 1557 |   +3.56 1237 |  Pacific
1902  Malik Abdullahi           =  -0.39      196  |   -0.55 2275 |   +0.16 1447 |   -1.51 1724 |  Princeton
1903  Ethan Potter              =  -0.39      250  |   -0.12 1792 |   -0.27 1966 |   -9.98 2508 |  Utah Tech
1904  Romari Robinson           =  -0.39      102  |   -0.01 1660 |   -0.38 2086 |   -9.78 2485 |  Sacramento St.
1905  Mason Lee                 =  -0.39      189  |   +0.19 1437 |   -0.59 2316 |   -4.12 1985 |  North Florida
1906  Dayton Williams           =  -0.39       77  |   -0.45 2185 |   +0.06 1576 |   -0.53 1609 |  Loyola Chicago
1907  Amar Hot                  =  -0.39      101  |   +0.49 1134 |   -0.88 2585 |  -11.49 2621 |  East Texas A&M
1908  Rodrigo Farias            =  -0.39      127  |   -0.31 2016 |   -0.08 1754 |   -6.94 2228 |  West Florida
1909  Tate McCubbin             =  -0.40      154  |   +1.24  528 |   -1.64 3068 |   -5.48 2101 |  UNI
1910  Kordrick Turner           =  -0.40      177  |   -0.62 2353 |   +0.23 1363 |   -8.58 2382 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  AJ Rodriguez              =  -0.40      151  |   -0.79 2489 |   +0.39 1167 |  -20.87 3050 |  Wagner
1912  Max Alexander             =  -0.40      242  |   +1.03  664 |   -1.43 2975 |   +0.79 1476 |  Houston Christian
1913  Christian Jones           =  -0.40      155  |   -0.45 2188 |   +0.05 1581 |   -5.42 2099 |  Long Beach St.
1914  Treyson Anderson          =  -0.40      169  |   +0.41 1210 |   -0.81 2519 |   +3.95 1201 |  Butler
1915  Jacob Beccles             =  -0.40      209  |   -0.53 2250 |   +0.13 1487 |   +2.11 1366 |  Cornell
1916  Trey Lewis                =  -0.40      236  |   +0.43 1181 |   -0.84 2552 |   -7.77 2310 |  Ball St.
1917  Aaron Clark               =  -0.40      233  |   +0.00 1647 |   -0.41 2115 |   -5.54 2106 |  Little Rock
1918  Jacob Zhu                 =  -0.40      143  |   +0.63 1001 |   -1.03 2712 |   -5.35 2094 |  Western Caro.
1919  Joe Hurlburt              =  -0.41      247  |   +0.54 1091 |   -0.94 2638 |   -5.76 2128 |  The Citadel
1920  Elliot Tulip              =  -0.41      108  |   +0.02 1631 |   -0.42 2130 |   -3.07 1888 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  JaVaughn Hannah           =  -0.41      274  |   +0.64  990 |   -1.04 2722 |   +2.42 1332 |  San Jose St.
1922  Miikka Muurinen           =  -0.41      187  |   +0.04 1599 |   -0.45 2171 |   +8.30  841 |  Arkansas
1923  Emondrek Erkins-Ford      =  -0.41      153  |   -0.05 1700 |   -0.36 2068 |   -4.76 2038 |  Western Ky.
1924  Shey Eberwein             =  -0.41      181  |   +0.03 1620 |   -0.44 2153 |   -7.13 2248 |  UTSA
1925  Alec Anigbata             =  -0.41      251  |   -1.24 2833 |   +0.83  715 |   +0.16 1541 |  Utah
1926  Samuel Mbingazo           =  -0.41      124  |   +0.03 1613 |   -0.45 2168 |  -12.92 2718 |  Jacksonville
1927  Jahvin Carter             =  -0.42      284  |   +0.04 1596 |   -0.46 2187 |   -2.51 1829 |  Middle Tenn.
1928  Abijah Franklin           =  -0.42      219  |   +0.04 1611 |   -0.46 2180 |   +2.96 1293 |  Furman
1929  Lucas Lueth               =  -0.42      306  |   +0.25 1367 |   -0.67 2402 |   -0.45 1599 |  Penn
1930  Josh Lowe                 =  -0.42      188  |   -0.00 1652 |   -0.42 2123 |   -9.46 2453 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Oliver Spence             =  -0.42      110  |   +0.17 1462 |   -0.59 2322 |   -8.94 2411 |  Morgan St.
1932  Tate Laczkowski           =  -0.42      239  |   -0.35 2072 |   -0.07 1734 |   -3.85 1958 |  Army West Point
1933  Keshawn Fisher            =  -0.42      304  |   +1.65  326 |   -2.07 3180 |   -6.92 2227 |  Winthrop
1934  Alexander Daushvili       =  -0.42      215  |   -0.73 2444 |   +0.31 1268 |   -1.56 1728 |  VMI
1935  Jacob Furphy              =  -0.43      112  |   -0.25 1947 |   -0.18 1867 |   +4.55 1144 |  Boston College
1936  Semetri (TT) Carr         =  -0.43      176  |   -0.08 1738 |   -0.35 2060 |   +1.93 1377 |  California
1937  Leif Moeller              =  -0.43      225  |   -0.37 2090 |   -0.06 1726 |   +3.22 1271 |  UTEP
1938  Keegan Harvey             =  -0.43      281  |   -1.61 3044 |   +1.19  446 |   -6.10 2163 |  Bryant
1939  Trent Sisley              =  -0.43      100  |   +0.35 1262 |   -0.78 2496 |  +11.23  634 |  Indiana
1940  Lionel Larvadain          =  -0.43      119  |   -1.02 2671 |   +0.58  962 |  -20.10 3026 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Trevor Polite             =  -0.43      146  |   +1.38  453 |   -1.82 3121 |   -2.21 1802 |  NIU
1942  Jaylen Curry              =  -0.44      244  |   -0.59 2320 |   +0.16 1456 |   +4.59 1141 |  Virginia Tech
1943  Patrick Tivnan Jr.        =  -0.44      117  |   -0.30 2007 |   -0.13 1815 |   -1.68 1747 |  Dartmouth
1944  Quinn Gibson              =  -0.44      207  |   +0.83  830 |   -1.27 2887 |   +0.35 1528 |  Cornell
1945  Chancellor Perkins        =  -0.44      101  |   -0.27 1976 |   -0.17 1855 |   -7.91 2321 |  Grambling
1946  Anthony Thompson          =  -0.44      183  |   -0.68 2397 |   +0.24 1346 |   +5.83 1040 |  Ohio St.
1947  Isaiah Wilks              =  -0.44      126  |   -1.32 2895 |   +0.88  671 |   -9.45 2450 |  Louisiana
1948  Aidan Able                =  -0.44      314  |   -1.03 2681 |   +0.59  951 |   -8.18 2345 |  UMBC
1949  Jerry Ashley Jr.          =  -0.44      238  |   -0.36 2073 |   -0.09 1759 |   -7.34 2268 |  Navy
1950  Ross Candelino            =  -0.45      331  |   +0.81  847 |   -1.25 2878 |   +0.41 1523 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  TJ Johnson                =  -0.45      295  |   -0.10 1771 |   -0.35 2052 |   -0.97 1654 |  VMI
1952  David Fuchs               =  -0.45      159  |   -0.57 2300 |   +0.12 1491 |   +0.69 1487 |  Clemson
1953  Duce Paschal              =  -0.45      140  |   -1.12 2754 |   +0.67  868 |   -1.73 1753 |  Indiana St.
1954  Tim Hall Jr.              =  -0.45      114  |   -0.91 2591 |   +0.46 1085 |   -9.44 2449 |  West Florida
1955  Christian Doerr           =  -0.45      193  |   -0.36 2077 |   -0.09 1768 |   +3.56 1239 |  Towson
1956  Deshaun Jackson Jr.       =  -0.45      228  |   -0.92 2594 |   +0.47 1075 |   -4.56 2019 |  South Carolina St.
1957  Tyler Lundblade           =  -0.45      195  |   -1.24 2830 |   +0.79  751 |   +5.78 1046 |  Tennessee
1958  Jaden Alexander           =  -0.45      294  |   +0.12 1512 |   -0.58 2313 |   +1.06 1450 |  CSU Bakersfield
1959  Elijah Saunders           =  -0.46      126  |   +0.42 1195 |   -0.88 2578 |   +0.93 1461 |  Providence
1960  Najimi George             =  -0.46      100  |   -0.38 2100 |   -0.08 1753 |   -4.56 2020 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Michael Montano           =  -0.46       98  |   -0.01 1655 |   -0.46 2178 |  -10.71 2557 |  Southern Miss.
1962  Christian Green           =  -0.46      183  |   -0.49 2225 |   +0.02 1608 |   -0.53 1610 |  SFA
1963  Bishop Boswell            =  -0.46      218  |   -0.60 2328 |   +0.14 1472 |   -0.71 1626 |  Maryland
1964  MJ Thomas                 =  -0.46      140  |   +0.14 1494 |   -0.60 2339 |   -3.30 1908 |  UNLV
1965  Tan Yildizoglu            =  -0.46      245  |   -0.44 2177 |   -0.02 1656 |   +1.99 1370 |  Siena
1966  Justin Redmond            =  -0.46      200  |   -0.01 1653 |   -0.46 2183 |   -8.65 2388 |  West Ga.
1967  T.J. Caldwell             =  -0.46      215  |   +0.40 1211 |   -0.87 2571 |   +0.48 1509 |  UAB
1968  TJ Coulter                =  -0.46      125  |   +0.21 1420 |   -0.67 2399 |   +4.22 1178 |  Nevada
1969  Ty Davis                  =  -0.47      218  |   +1.33  484 |   -1.80 3119 |   -3.02 1883 |  Samford
1970  Andrew Ball               =  -0.47      151  |   +0.29 1334 |   -0.76 2474 |   -0.69 1624 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Cutter Sisk               =  -0.47      157  |   +0.63 1000 |   -1.10 2768 |   -7.59 2293 |  Wofford
1972  Derek Goodman             =  -0.47      270  |   +0.59 1049 |   -1.06 2726 |   -9.38 2443 |  Mercer
1973  Julius Clark              =  -0.47      113  |   -0.97 2635 |   +0.50 1044 |  -10.70 2556 |  North Ala.
1974  Lucius Gibson-Savadel     =  -0.47      207  |   -0.78 2477 |   +0.31 1272 |  -19.76 3014 |  UMES
1975  Gabe Cupps                =  -0.47      194  |   -0.04 1693 |   -0.43 2145 |   +2.24 1353 |  UIC
1976  Brannon Martinsen         =  -0.47      102  |   -1.18 2796 |   +0.70  833 |   +0.74 1483 |  San Diego
1977  Robbie Long III           =  -0.48      141  |   -0.82 2513 |   +0.34 1227 |  -10.20 2523 |  Loyola Maryland
1978  DJ Hubbard                =  -0.48      279  |   -1.03 2677 |   +0.55 1000 |   -2.17 1796 |  Charleston So.
1979  Emanuel Richards          =  -0.48      213  |   -0.40 2123 |   -0.08 1749 |   -1.31 1700 |  Eastern Mich.
1980  Malik Messina-Moore       =  -0.48      243  |   +0.62 1016 |   -1.10 2769 |   -1.72 1749 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Alex Harper               =  -0.48      157  |   +0.11 1523 |   -0.60 2326 |   -2.86 1864 |  Charleston So.
1982  Colin Smith               =  -0.48      138  |   -0.85 2538 |   +0.37 1198 |   -4.07 1981 |  Northwestern
1983  Leroy Kelly IV            =  -0.48      242  |   -1.24 2837 |   +0.76  777 |   -5.12 2071 |  Tarleton St.
1984  Logan Woods               =  -0.49      344  |   +0.67  963 |   -1.16 2813 |   -4.17 1989 |  Niagara
1985  Alex Charlotin            =  -0.49       87  |   -0.67 2392 |   +0.18 1411 |   -5.04 2061 |  Marshall
1986  Kyrone Alexander          =  -0.49      350  |   -0.52 2247 |   +0.03 1596 |   -0.76 1630 |  Boston U.
1987  Randall Pettus II         =  -0.49      245  |   -0.29 1989 |   -0.20 1895 |   -6.09 2158 |  Elon
1988  Preston Vandermyde        =  -0.49      133  |   +0.09 1556 |   -0.58 2315 |  -13.30 2740 |  Utah Tech
1989  Zion Ibekwe               =  -0.49       75  |   -0.09 1762 |   -0.40 2102 |  -13.84 2770 |  Hampton
1990  Davide Poser              =  -0.49       76  |   -1.17 2792 |   +0.68  858 |  -10.38 2538 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  TJ Crumble                =  -0.49      105  |   -1.31 2891 |   +0.82  723 |   +1.19 1439 |  North Texas
1992  Dayton Forsythe           =  -0.50      121  |   -0.19 1876 |   -0.30 2009 |   +3.58 1233 |  Oklahoma
1993  Karon Boyd                =  -0.50      304  |   -0.35 2068 |   -0.15 1837 |   -7.16 2252 |  Mercer
1994  Bol Dengdit               =  -0.50      208  |   -0.42 2154 |   -0.08 1744 |   -0.61 1615 |  Hawaii
1995  Melakih Cunningham        =  -0.50      169  |   +0.52 1107 |   -1.02 2694 |   -5.57 2113 |  Missouri St.
1996  Deuce Jones               =  -0.50      268  |   -0.04 1683 |   -0.46 2189 |   +0.66 1491 |  UAB
1997  Hassan Washington         =  -0.50      131  |   -0.91 2584 |   +0.41 1149 |   -6.42 2182 |  Grambling
1998  Darius Carr               =  -0.50      102  |   -0.65 2375 |   +0.15 1460 |   -7.41 2275 |  UTRGV
1999  Anthony Smith lll         =  -0.50      283  |   +1.95  202 |   -2.45 3222 |   -7.49 2282 |  Winthrop
2000  Amari Owens               =  -0.50       77  |   -0.50 2232 |   -0.01 1641 |  -13.62 2764 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Kevin Gad                 =  -0.51       75  |   +0.21 1413 |   -0.72 2435 |   -0.18 1574 |  Saint Mary's (CA)
2002  Gasper Skorjanc           =  -0.51      246  |   -1.53 3009 |   +1.03  557 |   -8.90 2406 |  East Texas A&M
2003  Amari McCottry            =  -0.51      270  |   -1.29 2873 |   +0.78  764 |   +3.69 1223 |  Saint Louis
2004  Kole Hanson               =  -0.51      215  |   -0.93 2598 |   +0.42 1138 |   -9.45 2451 |  Holy Cross
2005  Jaiden Haynes             =  -0.51      302  |   -0.57 2295 |   +0.06 1568 |   -3.93 1966 |  Youngstown St.
2006  Jordan Clark              =  -0.51      222  |   -1.07 2713 |   +0.56  988 |  -11.01 2586 |  Montana
2007  Travis Perry              =  -0.51      117  |   -0.15 1826 |   -0.36 2070 |   +2.53 1320 |  Dayton
2008  Adrame Diongue            =  -0.51      128  |   -0.91 2582 |   +0.40 1165 |   -8.75 2393 |  New Mexico St.
2009  Alex Cotton               =  -0.51      236  |   -1.12 2758 |   +0.61  930 |   -1.48 1718 |  Howard
2010  Christian Williams        =  -0.51      212  |   +0.56 1077 |   -1.07 2743 |   -1.21 1684 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Ethan Greenberg           =  -0.52      158  |   +0.61 1024 |   -1.13 2792 |   -3.10 1894 |  Air Force
2012  Jamari Phillips           =  -0.52      226  |   -0.55 2280 |   +0.04 1594 |   -3.31 1909 |  Washington St.
2013  Drew Harris               =  -0.52      221  |   -0.69 2406 |   +0.17 1431 |   -1.46 1714 |  Howard
2014  Jake West                 =  -0.52      329  |   +0.68  961 |   -1.19 2838 |   -2.44 1826 |  Northwestern
2015  Cheick Sylla              =  -0.52       95  |   -0.54 2262 |   +0.02 1618 |   -3.76 1951 |  Massachusetts
2016  Samu Adler                =  -0.52      188  |   -1.30 2884 |   +0.78  765 |   +4.88 1113 |  Butler
2017  Luke Susko                =  -0.52      173  |   +0.35 1268 |   -0.87 2572 |   +2.22 1355 |  Southern Ill.
2018  Isaac Dye                 =  -0.52      189  |   +0.42 1190 |   -0.95 2644 |   -5.38 2096 |  Abilene Christian
2019  Eze Wali                  =  -0.52      183  |   -0.21 1900 |   -0.32 2022 |   -7.53 2286 |  West Florida
2020  Justin Menard             =  -0.53      231  |   +0.09 1551 |   -0.62 2354 |   -0.94 1652 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Noah Treadwell            =  -0.53      197  |   -0.82 2512 |   +0.29 1290 |   -5.70 2124 |  South Carolina St.
2022  Kwame Evans Jr.           =  -0.53      203  |   -0.82 2518 |   +0.30 1279 |   +2.18 1358 |  Villanova
2023  DJ Sandi                  =  -0.53      114  |   -1.07 2712 |   +0.54 1007 |   -7.70 2305 |  American
2024  Anderson Diaz             =  -0.53      155  |   -0.33 2041 |   -0.20 1893 |   -1.73 1751 |  Alabama
2025  Heri Bukinga              =  -0.54       86  |   -1.03 2679 |   +0.49 1053 |  -13.91 2778 |  Omaha
2026  Mambourou Mara            =  -0.54      183  |   -0.02 1671 |   -0.52 2244 |   +0.68 1488 |  Houston Christian
2027  Brian Amuneke             =  -0.54      294  |   +1.17  579 |   -1.71 3094 |   +0.57 1499 |  Fresno St.
2028  Arterio Morris            =  -0.54      153  |   -0.86 2544 |   +0.32 1254 |   -6.77 2212 |  Tennessee St.
2029  Kaden Cooper              =  -0.55      170  |   -0.09 1761 |   -0.45 2173 |   +1.40 1430 |  East Carolina
2030  Bryce Ford                =  -0.55      115  |   +0.67  970 |   -1.21 2855 |   +6.48  970 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Mason Blazer              =  -0.55      167  |   +0.22 1401 |   -0.77 2489 |   -0.75 1629 |  FIU
2032  Markus Pastorcic-Straun   =  -0.55      157  |   +0.31 1313 |   -0.86 2565 |   -2.86 1866 |  IU Indy
2033  Segun Ezekiel Obe         =  -0.55       97  |   +0.68  952 |   -1.23 2865 |  -20.05 3024 |  Rider
2034  Stefan Marjanovic         =  -0.55      115  |   -1.02 2673 |   +0.47 1074 |  -11.04 2590 |  Monmouth
2035  Jinup Dobuol              =  -0.56      110  |   -1.82 3119 |   +1.26  400 |  -13.13 2730 |  Monmouth
2036  Neo Avdalas               =  -0.56      100  |   +0.00 1649 |   -0.56 2288 |   +2.31 1345 |  North Carolina
2037  Omer Mayer                =  -0.56      143  |   -1.65 3057 |   +1.09  504 |   -1.45 1712 |  Purdue
2038  Binael Basil              =  -0.56      131  |   -1.05 2698 |   +0.49 1052 |   -7.97 2329 |  A&M-Corpus Christi
2039  Jared Taylor              =  -0.56      161  |   -1.49 2987 |   +0.93  622 |  -10.28 2531 |  Nicholls
2040  Daniel Ogunyemi           =  -0.56      246  |   +0.06 1586 |   -0.62 2356 |   -6.58 2200 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Justin Burns              =  -0.56      133  |   -0.45 2181 |   -0.12 1788 |   -0.09 1565 |  Drake
2042  Jyi Dawkins               =  -0.56      121  |   -0.19 1879 |   -0.37 2077 |   -7.95 2325 |  Wofford
2043  Sir Mohammed              =  -0.57       90  |   -0.66 2380 |   +0.09 1520 |   -6.69 2205 |  Penn
2044  Deke Thompson             =  -0.57      239  |   -0.40 2133 |   -0.16 1847 |  -10.37 2537 |  Omaha
2045  Myles Walker              =  -0.57      101  |   -0.42 2156 |   -0.14 1830 |   -1.16 1676 |  Nevada
2046  Chase Konieczny           =  -0.57      292  |   +0.89  787 |   -1.46 2988 |   -5.07 2066 |  FGCU
2047  Christian Nitu            =  -0.57      103  |   -0.14 1822 |   -0.42 2134 |   -0.77 1634 |  McNeese
2048  Matt Mbole                =  -0.57       90  |   -1.16 2784 |   +0.59  952 |   -0.88 1642 |  UAB
2049  Desmond Bellot Jr         =  -0.57       80  |   -1.50 2990 |   +0.93  623 |   -2.95 1875 |  Fordham
2050  Regimantas Ciunys         =  -0.57      112  |   -1.47 2978 |   +0.90  656 |  -10.36 2536 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Mason Nicholson           =  -0.58      111  |   -0.06 1713 |   -0.52 2245 |   -2.42 1824 |  Georgia St.
2052  Aleksander Pachucki       =  -0.58      397  |   -0.02 1665 |   -0.56 2285 |  -10.79 2562 |  Bucknell
2053  Bo Aldridge               =  -0.58      232  |   +0.15 1487 |   -0.73 2445 |   -9.71 2474 |  East Texas A&M
2054  Nehemiah Reedus           =  -0.58      107  |   -0.94 2609 |   +0.36 1201 |   -9.73 2475 |  Delaware St.
2055  Peyton Heiss              =  -0.58      219  |   -0.55 2274 |   -0.03 1675 |   -2.01 1784 |  IU Indy
2056  Clen David Jacob Moore    =  -0.58      142  |   +0.23 1391 |   -0.82 2527 |   -4.39 2006 |  Merrimack
2057  Owen Mackay               =  -0.58      258  |   -0.22 1922 |   -0.36 2069 |   -9.53 2457 |  Utah Tech
2058  Rickey Ballard            =  -0.59      279  |   -0.01 1662 |   -0.57 2302 |   -7.55 2288 |  Queens (NC)
2059  David Simon               =  -0.59      119  |   -0.22 1917 |   -0.37 2075 |  -13.49 2756 |  West Ga.
2060  Cameron Williams          =  -0.59      129  |   +0.45 1167 |   -1.04 2718 |   -4.56 2018 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  JaVar Daniel              =  -0.59       78  |   -0.41 2141 |   -0.18 1864 |   -7.74 2307 |  Tarleton St.
2062  Keyon Kensie Jr.          =  -0.59       96  |   -0.37 2095 |   -0.22 1904 |   -0.76 1632 |  Nevada
2063  Jordyn Kee                =  -0.59      101  |   -1.09 2724 |   +0.50 1047 |   -6.78 2214 |  Radford
2064  Will Occomy               =  -0.59       81  |   -1.79 3109 |   +1.19  441 |  -12.06 2661 |  Robert Morris
2065  Isaiah Langham            =  -0.59      200  |   +0.01 1640 |   -0.60 2342 |   -3.59 1932 |  Brown
2066  Kareem Watson             =  -0.59      179  |   -0.67 2390 |   +0.07 1550 |  -21.24 3056 |  Wagner
2067  Carter Evanson            =  -0.60      249  |   -0.28 1987 |   -0.31 2020 |   -2.42 1823 |  North Dakota
2068  Bryce Cofield             =  -0.60      247  |   -1.04 2689 |   +0.44 1117 |   +0.37 1525 |  CSU Bakersfield
2069  Josiah Johnson            =  -0.60      167  |   -1.14 2766 |   +0.54 1011 |   -1.67 1743 |  UC Irvine
2070  Dennis Johnson III        =  -0.60      262  |   +0.79  856 |   -1.39 2958 |   -3.87 1960 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Amir Danforth             =  -0.60       79  |   +0.95  740 |   -1.55 3031 |   -9.53 2456 |  North Dakota St.
2072  Darryl Simmons II         =  -0.60       93  |   -0.35 2060 |   -0.26 1954 |   +1.74 1400 |  Villanova
2073  Mike Evbagharu            =  -0.60      198  |   +1.04  659 |   -1.65 3071 |  -13.01 2723 |  North Ala.
2074  Edouard Benoit            =  -0.60      216  |   +0.39 1225 |   -1.00 2680 |   -1.36 1704 |  Lehigh
2075  Paul Jones III            =  -0.60      210  |   -0.48 2214 |   -0.13 1807 |   +0.64 1496 |  James Madison
2076  Pedro Santos              =  -0.61      200  |   -0.44 2168 |   -0.17 1851 |   -7.66 2301 |  UAlbany
2077  Peyton White              =  -0.61      205  |   -0.07 1722 |   -0.54 2268 |   +3.77 1215 |  Nevada
2078  Novak Manojlovic          =  -0.62      119  |   -0.56 2286 |   -0.06 1720 |   -9.78 2484 |  Manhattan
2079  Connor Lyons              =  -0.62       85  |   -1.09 2725 |   +0.47 1073 |  -12.23 2673 |  Bryant
2080  Carl Daughtery Jr.        =  -0.62      208  |   -0.22 1920 |   -0.40 2104 |   -1.28 1694 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Rashund Washington Jr     =  -0.62      222  |   -0.20 1892 |   -0.42 2127 |   +2.15 1361 |  UIC
2082  Jadin Collins-Roberts     =  -0.62      273  |   -1.34 2906 |   +0.71  822 |   -2.60 1842 |  Marist
2083  Timo George               =  -0.62      187  |   -0.34 2053 |   -0.29 1984 |   -6.48 2193 |  Portland
2084  Miguel Allen              =  -0.63       77  |   -0.29 1994 |   -0.34 2046 |   -2.77 1856 |  Charlotte
2085  Evan Ramsey               =  -0.63      195  |   -0.23 1935 |   -0.40 2103 |   -7.58 2290 |  Wofford
2086  Justin Johnson            =  -0.63      247  |   -1.41 2946 |   +0.77  767 |  -12.01 2658 |  LIU
2087  Jaylen Robinson           =  -0.63      195  |   +0.14 1492 |   -0.77 2491 |   -1.77 1759 |  Sacred Heart
2088  Ryan Agarwal              =  -0.63      193  |   -0.66 2377 |   +0.02 1611 |   -1.03 1662 |  Loyola Chicago
2089  Holden Pierre-Louis       =  -0.64       83  |   -0.99 2650 |   +0.35 1212 |  -12.07 2662 |  Quinnipiac
2090  Spence Wewe               =  -0.64      138  |   -0.26 1966 |   -0.38 2082 |  -10.28 2532 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Amire Robinson            =  -0.64       90  |   -0.09 1757 |   -0.55 2274 |   -8.76 2396 |  Oral Roberts
2092  Yvens Paul                =  -0.64      149  |   -0.61 2345 |   -0.02 1664 |  -11.76 2640 |  Eastern Ky.
2093  Elijah Perkins            =  -0.64      142  |   -1.01 2664 |   +0.37 1195 |   -6.74 2208 |  Saint Peter's
2094  Alexander Lesburt Jr.     =  -0.64      314  |   -0.67 2391 |   +0.03 1600 |   -3.36 1914 |  Merrimack
2095  Felipe Minzer             =  -0.64      220  |   -0.97 2632 |   +0.33 1244 |   -9.46 2452 |  Austin Peay
2096  Jacob Taylor              =  -0.64      307  |   -1.24 2828 |   +0.60  946 |   -2.21 1803 |  Charleston So.
2097  Carl Thompson III         =  -0.64      160  |   -0.03 1679 |   -0.61 2346 |   -5.06 2065 |  Purdue Fort Wayne
2098  Jamar Livingston          =  -0.64      118  |   -1.20 2812 |   +0.55  998 |   -7.12 2246 |  Youngstown St.
2099  Rashaan Mbemba            =  -0.65      167  |   -0.39 2121 |   -0.25 1948 |   -2.69 1847 |  Colorado St.
2100  Akbar Waheed III          =  -0.65       85  |   -0.98 2647 |   +0.34 1234 |   -0.48 1603 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Dan Mukuna                =  -0.65      202  |   -0.54 2269 |   -0.11 1780 |   -7.00 2234 |  A&M-Corpus Christi
2102  Willan Marie-Anais        =  -0.65      169  |   +0.10 1541 |   -0.75 2466 |   -5.70 2123 |  Abilene Christian
2103  Zion Stanford             =  -0.65      267  |   -0.56 2283 |   -0.10 1769 |   +2.41 1333 |  Towson
2104  Cbo Newton                =  -0.66      103  |   -0.20 1893 |   -0.45 2177 |   -7.27 2256 |  Tennessee Tech
2105  Clayton Jewell            =  -0.66       93  |   -0.43 2163 |   -0.22 1913 |  -13.90 2775 |  Southeast Mo. St.
2106  Amar Amkou                =  -0.66      147  |   -1.18 2798 |   +0.52 1030 |   -1.59 1734 |  North Texas
2107  Landon Williams           =  -0.66      175  |   -0.07 1727 |   -0.60 2329 |   -6.20 2172 |  Dartmouth
2108  Jon Mani                  =  -0.67      215  |   -0.91 2585 |   +0.24 1342 |   -6.43 2187 |  UNC Greensboro
2109  Carter Hopoi              =  -0.67      236  |   -0.65 2371 |   -0.02 1661 |   -0.18 1576 |  Valparaiso
2110  Caleb Walker              =  -0.67      303  |   +0.55 1079 |   -1.22 2859 |   -2.53 1832 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Brandin Cummings          =  -0.67      128  |   +0.58 1054 |   -1.25 2879 |   -4.25 1997 |  Memphis
2112  Ryder Bradley             =  -0.67      296  |   +0.31 1312 |   -0.98 2668 |  -16.05 2873 |  Oakland
2113  Vukasin Todorovic         =  -0.67       99  |   -1.12 2760 |   +0.45 1098 |   -6.45 2188 |  Niagara
2114  Jordan Pickett            =  -0.67      260  |   -0.73 2440 |   +0.05 1582 |   -7.07 2241 |  SIUE
2115  Jaden Newell              =  -0.68      101  |   +0.56 1075 |   -1.24 2868 |  -17.25 2938 |  Jacksonville
2116  Peter Kramer              =  -0.68      116  |   +0.41 1208 |   -1.08 2757 |   -3.21 1902 |  Lehigh
2117  Josiah Lawson             =  -0.68      171  |   -0.62 2347 |   -0.06 1723 |   -0.47 1601 |  Howard
2118  Marcus Eaves              =  -0.68      170  |   +0.78  868 |   -1.46 2987 |  -13.24 2735 |  Southeast Mo. St.
2119  KJ Torbert                =  -0.68       94  |   +1.05  654 |   -1.73 3102 |   -5.01 2058 |  Bowling Green
2120  Raúl Villar               =  -0.68      213  |   -0.08 1747 |   -0.60 2338 |   -7.01 2236 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Xavier Booker             =  -0.68      147  |   -0.08 1750 |   -0.60 2330 |   +4.34 1166 |  UCLA
2122  Isaiah Carroll            =  -0.68      100  |   -0.78 2481 |   +0.10 1516 |   -5.99 2150 |  Penn
2123  Sherman Weatherspoon IV   =  -0.68      112  |   -0.75 2455 |   +0.07 1559 |   -1.10 1671 |  Utah Valley
2124  Kenyata Carbon            =  -0.68      136  |   +0.32 1294 |   -1.01 2685 |   -6.43 2185 |  Morehead St.
2125  McCaden Adams             =  -0.68      306  |   +0.22 1400 |   -0.91 2603 |   -6.15 2168 |  Long Beach St.
2126  Adam Oumiddoch            =  -0.69      113  |   +0.35 1264 |   -1.04 2715 |   +3.27 1268 |  Villanova
2127  Trey Miller               =  -0.69      151  |   -0.89 2568 |   +0.20 1394 |  -16.37 2894 |  Alabama St.
2128  Owen Larson               =  -0.69      289  |   -0.84 2526 |   +0.14 1467 |   -1.72 1750 |  Drake
2129  Chad Moodie               =  -0.69      215  |   -0.21 1907 |   -0.48 2207 |   -4.27 1998 |  App State
2130  Trey Boyd III             =  -0.70       81  |   -0.63 2359 |   -0.07 1731 |  -12.41 2685 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Louis Bond                =  -0.70      367  |   +0.84  826 |   -1.53 3025 |   -3.77 1952 |  Northeastern
2132  Parrish Edmond, Jr.       =  -0.70      169  |   +0.33 1286 |   -1.03 2706 |   -1.47 1717 |  Siena
2133  Matheo Coffi              =  -0.70      323  |   -0.75 2459 |   +0.06 1575 |  -10.04 2511 |  NJIT
2134  Troy Henderson            =  -0.70      105  |   -0.20 1891 |   -0.50 2234 |   +1.88 1385 |  Tennessee
2135  Trey Campbell             =  -0.70      298  |   -0.48 2215 |   -0.22 1910 |   -0.01 1559 |  Utah
2136  Damarion Bonds            =  -0.70      165  |   -0.54 2261 |   -0.17 1852 |  -16.72 2914 |  Alabama St.
2137  Jalen Harper              =  -0.70       97  |   +0.13 1511 |   -0.83 2543 |   +5.82 1041 |  Rhode Island
2138  Liam Koelsch              =  -0.70      118  |   +0.27 1348 |   -0.98 2666 |   -7.24 2255 |  Northeastern
2139  Evan Mahaffey             =  -0.71      202  |   -1.20 2814 |   +0.49 1056 |   +3.15 1280 |  Akron
2140  KiJan Robinson            =  -0.71      119  |   -1.05 2699 |   +0.35 1216 |   -4.70 2032 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  JoJo Wallace              =  -0.71      153  |   -0.13 1802 |   -0.58 2314 |   -2.99 1879 |  Sacred Heart
2142  Marcus Whitlock           =  -0.71      200  |   +0.44 1176 |   -1.15 2804 |   -4.17 1991 |  Middle Tenn.
2143  Parker Seithel            =  -0.71       97  |   -0.43 2159 |   -0.28 1974 |  -10.28 2530 |  Lindenwood
2144  Zaxton King               =  -0.71      105  |   -0.98 2637 |   +0.27 1321 |   -4.57 2022 |  Illinois St.
2145  Chris Morgan              =  -0.71      165  |   -0.42 2155 |   -0.29 1992 |   -5.15 2076 |  Purdue Fort Wayne
2146  Ethan Sage                =  -0.71      182  |   -0.05 1710 |   -0.66 2385 |   -2.11 1793 |  Belmont
2147  KJ Garris Jr              =  -0.72      217  |   -0.08 1742 |   -0.64 2370 |  -14.49 2807 |  Robert Morris
2148  Fredy-Salam Sylla         =  -0.72      181  |   -0.66 2384 |   -0.05 1706 |   -8.63 2387 |  Southern Ind.
2149  Armonii Benjamin          =  -0.72       87  |   -0.61 2336 |   -0.11 1778 |  -25.63 3149 |  Southern U.
2150  DaCory Porter             =  -0.72       78  |   +0.08 1568 |   -0.80 2505 |   -4.87 2044 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Caleb Smith               =  -0.72       85  |   -0.15 1824 |   -0.57 2299 |   -8.54 2376 |  CSUN
2152  Alex Godley               =  -0.72      171  |   +0.59 1045 |   -1.31 2907 |   -9.85 2494 |  West Florida
2153  Christian Gibson          =  -0.72      252  |   +0.93  756 |   -1.65 3072 |  -10.03 2510 |  Utah Tech
2154  DJ Shine                  =  -0.72      232  |   -0.40 2130 |   -0.32 2033 |   -8.05 2336 |  West Florida
2155  Josh Jones                =  -0.72      178  |   -0.95 2610 |   +0.22 1367 |   -2.90 1870 |  North Dakota
2156  Deuce Drake               =  -0.73      115  |   +0.56 1076 |   -1.29 2892 |   -6.10 2164 |  Temple
2157  Ethan Griffin             =  -0.73      111  |   -0.82 2517 |   +0.09 1521 |  -24.04 3122 |  Alcorn
2158  Steven Reynolds III       =  -0.73      179  |   -0.87 2549 |   +0.14 1474 |   -5.37 2095 |  California Baptist
2159  Luca Soroa Schaller       =  -0.73      384  |   +0.04 1601 |   -0.77 2488 |  -10.94 2578 |  Bucknell
2160  Jaylen Hunter-Coleman     =  -0.73       75  |   -0.22 1923 |   -0.51 2239 |   -3.53 1927 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Christian Henry           =  -0.73      171  |   -0.44 2171 |   -0.29 1998 |   -4.29 2001 |  Kent St.
2162  Alex Constanza            =  -0.74      163  |   +0.28 1340 |   -1.02 2698 |   -1.28 1696 |  Pepperdine
2163  Abdou Yadd                =  -0.74      141  |   -0.53 2256 |   -0.21 1896 |   -6.68 2204 |  Sacred Heart
2164  Rickey Bradley            =  -0.74      281  |   -0.65 2373 |   -0.09 1758 |   -1.73 1752 |  VMI
2165  Matthew Zobrist           =  -0.74      151  |   -0.36 2078 |   -0.38 2089 |   -3.78 1954 |  Belmont
2166  Amani Lyles               =  -0.74      100  |   -0.73 2442 |   -0.01 1648 |   +3.57 1234 |  Cincinnati
2167  Jason Singleton           =  -0.74      206  |   +0.07 1576 |   -0.81 2525 |   -8.57 2380 |  Harvard
2168  Ronald Jessamy            =  -0.74      122  |   -0.70 2413 |   -0.04 1693 |   +8.84  811 |  Texas St.
2169  Jacobe Whitted            =  -0.74      139  |   -0.23 1928 |   -0.52 2243 |  -11.11 2598 |  North Ala.
2170  Ben Brown                 =  -0.75      126  |   -0.96 2620 |   +0.21 1378 |   -1.59 1733 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  BB.WASHINGTON             =  -0.75      122  |   +0.21 1415 |   -0.96 2653 |   -7.00 2233 |  FGCU
2172  Maguire Mitchell          =  -0.75      250  |   -1.16 2787 |   +0.42 1139 |   -2.88 1868 |  Indiana St.
2173  Julius Halaifonua         =  -0.75      218  |   +0.03 1621 |   -0.78 2493 |   +8.24  846 |  Oklahoma St.
2174  Rylan Parsley             =  -0.75      107  |   -0.22 1916 |   -0.53 2257 |   -2.72 1850 |  Fresno St.
2175  Osiris Grady              =  -0.75      169  |   -1.02 2672 |   +0.27 1320 |  -10.87 2572 |  Sacramento St.
2176  Patrick McDonough         =  -0.75       84  |   -0.49 2224 |   -0.26 1957 |   -5.73 2127 |  Army West Point
2177  EJ Ryans                  =  -0.75      249  |   +0.40 1212 |   -1.15 2810 |   +1.40 1428 |  South Dakota St.
2178  Frank Oguche              =  -0.75      176  |   +0.05 1594 |   -0.80 2511 |   -0.06 1563 |  Charlotte
2179  Sano Rutatika             =  -0.75      171  |   +0.39 1222 |   -1.15 2803 |   -9.32 2439 |  West Florida
2180  Josh Ojianwuna            =  -0.75      112  |   +0.17 1458 |   -0.93 2623 |   +1.95 1376 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Peyton Smith              =  -0.75      204  |   -0.93 2603 |   +0.18 1413 |   -2.96 1876 |  Fairfield
2182  PHOENIX.WOODSON           =  -0.75       82  |   -0.19 1872 |   -0.56 2291 |   -7.40 2273 |  New Mexico St.
2183  Aleix Sempere             =  -0.75      128  |   -0.69 2412 |   -0.06 1713 |   -9.06 2419 |  West Ga.
2184  Fynn Schott               =  -0.75       79  |   +0.81  843 |   -1.57 3036 |   -7.87 2316 |  Utah
2185  Elijah Garner             =  -0.76      200  |   +0.08 1564 |   -0.84 2555 |   -9.38 2444 |  Idaho St.
2186  Malik Olafioye            =  -0.76      137  |   -0.60 2331 |   -0.15 1842 |  -11.47 2617 |  Chicago St.
2187  Filip Radaković           =  -0.76       79  |   -0.66 2376 |   -0.10 1772 |   +1.10 1445 |  Lamar University
2188  Kayden Allen              =  -0.76      125  |   -0.13 1811 |   -0.63 2361 |   +0.41 1522 |  Georgia Tech
2189  AT Manyuon                =  -0.76      163  |   -1.26 2853 |   +0.50 1048 |  -19.92 3020 |  Jackson St.
2190  Niko Bundalo              =  -0.76      147  |   -0.56 2287 |   -0.21 1898 |   -6.10 2161 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Zion Sensley              =  -0.77      354  |   -0.19 1875 |   -0.57 2305 |   +0.46 1511 |  LMU (CA)
2192  Kenneth Francis Jr.       =  -0.77      111  |   +0.38 1231 |   -1.15 2807 |   -5.97 2146 |  Brown
2193  Jordan Ellerbee           =  -0.77      161  |   -1.28 2869 |   +0.51 1038 |   +3.41 1253 |  Butler
2194  Isaiah Barganier          =  -0.77      111  |   -1.02 2676 |   +0.25 1335 |  -19.84 3017 |  Alabama St.
2195  Trevor Roe                =  -0.77      312  |   -0.73 2438 |   -0.05 1700 |  -10.25 2525 |  Le Moyne
2196  Joshua Osayanrhion        =  -0.77      112  |   -0.03 1678 |   -0.74 2462 |  -12.78 2707 |  Queens (NC)
2197  Pharrel Payne             =  -0.77      297  |   +0.02 1634 |   -0.79 2501 |   -0.71 1627 |  Maryland
2198  Bryson Wheatfall          =  -0.78       81  |   -1.04 2690 |   +0.26 1326 |  -12.45 2689 |  A&M-Corpus Christi
2199  Jayden Cooper             =  -0.78      156  |   -1.72 3080 |   +0.94  615 |   -5.89 2142 |  ETSU
2200  De'Vion Lavergne          =  -0.78      198  |   -0.81 2504 |   +0.03 1604 |   -9.11 2426 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Ethan Marten-Coney        =  -0.78       75  |   -0.63 2362 |   -0.15 1836 |  -15.34 2838 |  Bucknell
2202  Donovan Rakotonanahary    =  -0.78      185  |   -0.35 2066 |   -0.43 2146 |   -7.51 2285 |  Northern Ky.
2203  JJ Chaikovsky             =  -0.78      117  |   -0.35 2067 |   -0.43 2147 |   -8.45 2364 |  Long Beach St.
2204  Chris Mubiru              =  -0.78      222  |   +0.81  845 |   -1.59 3046 |   -0.08 1564 |  Houston Christian
2205  Isaiah Sullivan           =  -0.79      220  |   -0.39 2114 |   -0.40 2106 |   -2.91 1872 |  Delaware St.
2206  Xavier Thomas             =  -0.79      239  |   -1.98 3154 |   +1.19  445 |   -8.17 2342 |  Saint Peter's
2207  Gabrielius Jokubauskas    =  -0.79      138  |   +0.13 1496 |   -0.93 2624 |   -9.49 2455 |  Northern Ky.
2208  Josiah LeGree             =  -0.80      159  |   +0.49 1133 |   -1.29 2891 |   -8.50 2370 |  UTSA
2209  Jaren Curtis              =  -0.80       91  |   -0.05 1702 |   -0.75 2464 |  -24.14 3126 |  Wagner
2210  Michael Parrotta          =  -0.80      120  |   -0.53 2260 |   -0.27 1960 |   -7.61 2296 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  John Squire               =  -0.80      268  |   -0.83 2520 |   +0.03 1603 |   -4.40 2008 |  New Hampshire
2212  Jaelyn Lee                =  -0.80      129  |   -0.16 1838 |   -0.64 2372 |  -20.77 3046 |  Prairie View
2213  Yakhya Diop               =  -0.80      204  |   -1.18 2806 |   +0.38 1175 |   -5.89 2143 |  Mount St. Mary's
2214  Kole Grandison            =  -0.80       89  |   -0.13 1808 |   -0.67 2400 |   +6.64  963 |  Texas St.
2215  Mykolaus Ivanauskas       =  -0.80      112  |   -0.45 2189 |   -0.35 2059 |   -2.20 1800 |  NIU
2216  Joseph Hunter             =  -0.80      125  |   -0.21 1898 |   -0.60 2328 |  -21.12 3053 |  Southern U.
2217  Matt Bewley               =  -0.80       76  |   -0.88 2562 |   +0.08 1537 |  -18.33 2980 |  LIU
2218  Rollie Castineyra         =  -0.80       82  |   -1.38 2935 |   +0.58  966 |   -6.08 2157 |  Massachusetts
2219  Derek Edmond              =  -0.80      299  |   -1.42 2948 |   +0.61  929 |   -6.01 2154 |  USC Upstate
2220  Trevor Best               =  -0.80      291  |   -1.07 2710 |   +0.26 1329 |   +0.00 1556 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  RJ Smith                  =  -0.81      165  |   -1.44 2955 |   +0.63  910 |   -5.10 2069 |  La Salle
2222  Colby Duggan              =  -0.81      211  |   -1.25 2842 |   +0.44 1113 |   +6.44  976 |  Boston College
2223  Hamoudy Mashhour          =  -0.81      157  |   +0.13 1504 |   -0.94 2633 |  -18.08 2970 |  Oakland
2224  Erik Taylor               =  -0.81      195  |   -0.04 1688 |   -0.77 2485 |   -9.62 2467 |  Presbyterian
2225  Mason Watkins             =  -0.81      223  |   -1.73 3081 |   +0.92  629 |  -10.58 2549 |  North Florida
2226  Kaan Onat                 =  -0.81      169  |   -0.88 2556 |   +0.06 1564 |   -1.35 1703 |  UT Martin
2227  Samuel Obenjo             =  -0.81      223  |   -1.27 2863 |   +0.46 1088 |  -13.82 2769 |  Robert Morris
2228  Kerrington Kiel           =  -0.81      256  |   -0.10 1768 |   -0.71 2430 |   -6.50 2196 |  Troy
2229  Justus McNair             =  -0.81      200  |   -0.16 1840 |   -0.65 2382 |   -1.98 1777 |  Valparaiso
2230  Quinton Perkins II        =  -0.81      299  |   -0.10 1766 |   -0.72 2434 |   -9.37 2441 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Michelangelo Oberti       =  -0.82      245  |   +0.74  902 |   -1.55 3034 |   -2.42 1822 |  Boston U.
2232  Larry Hughes II           =  -0.82      184  |   -1.08 2720 |   +0.26 1325 |  -11.10 2595 |  Sacramento St.
2233  David Bolden              =  -0.82      414  |   -0.95 2616 |   +0.13 1477 |  -10.91 2575 |  NJIT
2234  Stef van Bussel           =  -0.82      196  |   -0.40 2128 |   -0.42 2121 |   -4.38 2004 |  South Dakota
2235  Taj Walters               =  -0.82      146  |   +0.11 1524 |   -0.93 2629 |   -9.56 2459 |  Little Rock
2236  Afan Trnka                =  -0.82      229  |   -1.01 2663 |   +0.19 1405 |   -9.07 2420 |  Southern Ind.
2237  Jayden Williams           =  -0.82      177  |   -0.28 1982 |   -0.54 2271 |   -4.21 1995 |  Ga. Southern
2238  Izaiah Day                =  -0.82      111  |   +0.85  820 |   -1.67 3083 |  -13.26 2736 |  Morehead St.
2239  Matthew Hampton           =  -0.82      255  |   -0.36 2076 |   -0.47 2192 |   +0.53 1502 |  Chattanooga
2240  Ray Adams                 =  -0.82      117  |   +0.09 1561 |   -0.91 2607 |   +3.56 1236 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Clayton Everett, Jr       =  -0.82       87  |   -0.79 2488 |   -0.04 1684 |   -9.61 2466 |  South Carolina St.
2242  Torrey Brooks Jr          =  -0.83      163  |   -0.60 2327 |   -0.23 1915 |  -11.07 2593 |  Monmouth
2243  Jack Riley                =  -0.83      278  |   -0.34 2052 |   -0.49 2215 |   -8.55 2377 |  Western Ill.
2244  Iliam Fevry               =  -0.83      172  |   +0.02 1633 |   -0.85 2558 |   -4.17 1990 |  South Dakota
2245  Mateen Rafiq              =  -0.83      219  |   -0.26 1960 |   -0.58 2312 |   -0.63 1616 |  Cornell
2246  Vuk Boskovic              =  -0.84      221  |   -1.70 3075 |   +0.87  684 |  -14.64 2813 |  Bethune-Cookman
2247  Chase DeGraffenried       =  -0.84      181  |   -0.79 2495 |   -0.04 1695 |  -11.53 2623 |  Southern Utah
2248  Anthony Finkley           =  -0.84      243  |   -0.37 2093 |   -0.47 2196 |   -2.79 1859 |  La Salle
2249  Junior Sileu              =  -0.84       81  |   -1.01 2668 |   +0.17 1434 |  -16.36 2893 |  Nicholls
2250  Mihailo Stijovic          =  -0.84       94  |   -1.32 2894 |   +0.48 1063 |  -19.90 3019 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Bencao Vungo              =  -0.84      278  |   -0.56 2289 |   -0.28 1979 |  -18.31 2977 |  Texas Southern
2252  Misha Bednostin           =  -0.84      110  |   -0.83 2525 |   -0.01 1646 |   -9.76 2480 |  Lafayette
2253  Josiah Sabino             =  -0.84      336  |   -0.24 1940 |   -0.61 2343 |   -5.58 2114 |  Manhattan
2254  Jake Blackburn            =  -0.84      115  |   -0.44 2170 |   -0.41 2111 |   -5.63 2119 |  Binghamton
2255  Mohamed Sankhe            =  -0.84      118  |   -1.11 2750 |   +0.27 1315 |   -8.18 2343 |  Washington St.
2256  Max Garcia-Plata          =  -0.85      104  |   -0.56 2284 |   -0.29 1996 |  -18.06 2969 |  UIW
2257  Redd Thompson Jr.         =  -0.85      302  |   -0.46 2195 |   -0.39 2096 |   -6.89 2226 |  Mount St. Mary's
2258  Jasir Rencher             =  -0.85       84  |   -0.84 2535 |   -0.00 1639 |   -2.34 1813 |  Washington
2259  Jamari Piercy             =  -0.85      182  |   -1.50 2994 |   +0.65  881 |  -15.38 2842 |  Coppin St.
2260  Keyshawn Mitchell         =  -0.85      261  |   -0.68 2395 |   -0.17 1861 |   -3.53 1926 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Jae'Coby Osborne          =  -0.86      273  |   -0.73 2446 |   -0.12 1800 |   -8.19 2346 |  New Mexico St.
2262  Rashaad Davis             =  -0.86      260  |   +0.57 1063 |   -1.43 2976 |  -13.03 2727 |  Southern Utah
2263  Darius Kane               =  -0.86      204  |   -0.67 2389 |   -0.19 1883 |  -11.17 2604 |  N.C. Central
2264  Chiante Tramble           =  -0.86       90  |   -0.23 1930 |   -0.63 2362 |   -9.94 2505 |  Northern Colo.
2265  Isaiah Kalala             =  -0.86       87  |   -1.32 2893 |   +0.46 1094 |   -8.80 2399 |  Longwood
2266  Jaylan Ouwinga            =  -0.86      311  |   -0.98 2641 |   +0.12 1499 |   -3.34 1912 |  Toledo
2267  Quinn Costello            =  -0.86      221  |   +0.20 1425 |   -1.07 2742 |   -0.36 1593 |  Michigan
2268  Yohandry Ortiz            =  -0.87      147  |   +0.16 1465 |   -1.03 2707 |  -14.66 2815 |  LSU New Orleans
2269  Tomas Valentiny           =  -0.87       90  |   -0.83 2523 |   -0.04 1689 |   +0.00 1557 |  Stony Brook
2270  Andre Mills               =  -0.87      211  |   -0.31 2011 |   -0.56 2286 |   +1.17 1442 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  KaiMani Murdock           =  -0.87      133  |   -1.56 3017 |   +0.69  843 |   -8.03 2334 |  Lafayette
2272  Belal El Shakery          =  -0.87      125  |   +0.38 1233 |   -1.25 2876 |  -20.25 3029 |  Oakland
2273  Jordan Stiemke            =  -0.87      309  |   -0.14 1820 |   -0.73 2447 |   -6.05 2156 |  Jacksonville St.
2274  Donovan Oday              =  -0.87      306  |   +0.93  754 |   -1.80 3118 |   -5.30 2087 |  Troy
2275  Isaiah Rogers             =  -0.87      133  |   -0.85 2539 |   -0.02 1660 |   +3.61 1229 |  Stanford
2276  Ray Cuevas                =  -0.87      208  |   -2.23 3194 |   +1.36  350 |   -4.92 2050 |  Brown
2277  Jaylin Craine             =  -0.87       85  |   -1.31 2890 |   +0.44 1114 |  -26.70 3169 |  Alcorn
2278  Cameron Hiatt             =  -0.87      177  |   -0.06 1715 |   -0.82 2528 |   -7.11 2243 |  Dartmouth
2279  David Wilson              =  -0.88      165  |   -0.61 2344 |   -0.26 1956 |   -9.66 2470 |  SIUE
2280  DJ Daniel                 =  -0.88      123  |   -0.15 1831 |   -0.73 2444 |  -11.20 2605 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Zyree Collins             =  -0.88      256  |   -0.91 2589 |   +0.03 1595 |   -9.37 2442 |  Austin Peay
2282  Isaac Taveras             =  -0.88      282  |   -1.74 3082 |   +0.85  699 |   -5.26 2086 |  Southern Miss.
2283  Trent Middleton Jr.       =  -0.88      110  |   -0.70 2415 |   -0.18 1875 |   -8.72 2390 |  Louisiana
2284  Joven Dulay               =  -0.89      104  |   +0.81  846 |   -1.69 3089 |  -11.80 2643 |  Idaho St.
2285  Doyel Cockrill III        =  -0.89      243  |   -0.70 2420 |   -0.18 1870 |   -9.87 2497 |  Nicholls
2286  Chace Watley              =  -0.89      314  |   +0.17 1461 |   -1.06 2730 |   -7.34 2267 |  Wofford
2287  Ian Imegwu                =  -0.89      110  |   -0.42 2153 |   -0.47 2193 |   -3.59 1930 |  Cornell
2288  Zach Matulu               =  -0.89      241  |   +0.09 1560 |   -0.98 2667 |   -5.97 2147 |  UAlbany
2289  Jaiun Simon               =  -0.89       96  |   -0.90 2574 |   +0.00 1628 |   +0.44 1515 |  Dayton
2290  Austin Goode              =  -0.90      161  |   -1.10 2735 |   +0.20 1387 |  -12.88 2716 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Dom Aekins                =  -0.90      260  |   -0.81 2508 |   -0.08 1756 |   -4.74 2036 |  Youngstown St.
2292  Andrew Alia               =  -0.90      235  |   +0.19 1439 |   -1.09 2760 |   -3.15 1896 |  Drake
2293  AJ Patterson              =  -0.90      132  |   -0.33 2038 |   -0.57 2307 |   -6.38 2180 |  Air Force
2294  Davion Cunningham         =  -0.90      119  |   +0.04 1610 |   -0.94 2635 |  -10.66 2553 |  Morehead St.
2295  Trey Moss                 =  -0.90      186  |   +0.39 1230 |   -1.29 2895 |   -3.99 1973 |  La Salle
2296  Travis Torain             =  -0.90      287  |   +0.46 1156 |   -1.36 2933 |   -8.49 2368 |  FDU
2297  Leo Beath                 =  -0.90      237  |   -0.10 1769 |   -0.80 2515 |   -6.42 2184 |  UC San Diego
2298  Clem Edomwonyin           =  -0.90      147  |   -0.59 2314 |   -0.32 2026 |   -6.81 2218 |  Drexel
2299  Logan Rodriguez           =  -0.91       80  |   -1.86 3130 |   +0.96  599 |  -12.04 2660 |  Marist
2300  Jack Smiley               =  -0.91      237  |   -0.26 1968 |   -0.64 2374 |   -3.36 1913 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Lucas Hobin               =  -0.91      272  |   +0.74  903 |   -1.64 3070 |   -2.87 1867 |  Air Force
2302  Nick Coval                =  -0.91      111  |   -1.61 3042 |   +0.70  835 |   +2.55 1319 |  Davidson
2303  Bobby Crawford Jr         =  -0.92      167  |   -0.34 2058 |   -0.57 2303 |   -6.39 2181 |  UTRGV
2304  Rashawn Inglemon          =  -0.92      320  |   +1.30  502 |   -2.22 3203 |   -4.28 2000 |  Campbell
2305  Justin Payne              =  -0.92       92  |   -0.63 2360 |   -0.29 1987 |  -15.73 2857 |  Morehead St.
2306  Chamberlain Burgess       =  -0.92      177  |   -1.14 2771 |   +0.23 1362 |  -10.16 2521 |  Weber St.
2307  Ilja Kurucs               =  -0.92       83  |   -0.01 1658 |   -0.91 2608 |   -4.43 2014 |  Georgia Tech
2308  Thomas Batties II         =  -0.92      288  |   -1.67 3064 |   +0.75  785 |   -9.29 2437 |  Harvard
2309  Kelvin Amoako             =  -0.92      201  |   -0.59 2319 |   -0.33 2040 |   -5.46 2100 |  Youngstown St.
2310  Casmir Chavis             =  -0.92      271  |   -1.45 2964 |   +0.53 1016 |   -0.59 1614 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Junseok Yeo               =  -0.92      225  |   -1.69 3071 |   +0.77  771 |   +6.77  955 |  Seattle U
2312  Mac Wrecke                =  -0.92       82  |   -1.90 3142 |   +0.97  591 |  -14.28 2799 |  Green Bay
2313  Augusto Cassia            =  -0.92      203  |   -1.83 3124 |   +0.91  644 |   +1.96 1375 |  UTEP
2314  Victor Yimga Moukouri     =  -0.93      125  |   -0.28 1988 |   -0.64 2371 |   -8.47 2367 |  Abilene Christian
2315  Stephaun Walker           =  -0.93      219  |   -0.80 2500 |   -0.13 1812 |   -4.61 2025 |  Alabama A&M
2316  Farouk Muntari            =  -0.93       88  |   -1.67 3063 |   +0.74  789 |   -6.49 2195 |  Delaware St.
2317  Justas Stonkus            =  -0.93      257  |   +0.02 1632 |   -0.95 2642 |   -3.60 1933 |  California Baptist
2318  Josh Townley-Thomas       =  -0.93      164  |   -0.44 2166 |   -0.50 2226 |   -6.46 2190 |  South Dakota
2319  Felipe Patino             =  -0.93      167  |   -1.08 2721 |   +0.15 1462 |  -11.73 2639 |  Stonehill
2320  Ryan Curry                =  -0.94      324  |   -0.27 1977 |   -0.67 2396 |   -4.28 1999 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Carson Schwieger          =  -0.94      166  |   -0.64 2364 |   -0.30 2003 |   -2.20 1801 |  Tulane
2322  Uchenna Amene             =  -0.94       81  |   -0.78 2478 |   -0.16 1849 |  -11.04 2589 |  Central Mich.
2323  Da'Mori Lytch             =  -0.94      150  |   +0.12 1515 |   -1.06 2734 |   -6.09 2159 |  App State
2324  Grant Stubblefield        =  -0.94      274  |   -0.87 2551 |   -0.07 1739 |   -9.33 2440 |  Omaha
2325  Caden Diggs               =  -0.94      107  |   +0.26 1354 |   -1.21 2850 |  -10.86 2570 |  Troy
2326  Jaylen Jones              =  -0.95      162  |   +0.60 1028 |   -1.55 3032 |  -14.34 2801 |  Bethune-Cookman
2327  Aaron Womack III          =  -0.95      194  |   -0.09 1752 |   -0.86 2570 |  -15.24 2834 |  Milwaukee
2328  Tamaje Izuagbe            =  -0.95      137  |   -0.13 1804 |   -0.83 2536 |   -3.90 1962 |  Purdue Fort Wayne
2329  Taison Chatman            =  -0.95      206  |   -0.18 1864 |   -0.77 2484 |   -1.81 1765 |  Utah
2330  Luke Flynn                =  -0.95      173  |   -0.07 1737 |   -0.88 2582 |  -12.30 2676 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Cameron Love              =  -0.96      132  |   +0.15 1486 |   -1.10 2767 |   -1.87 1769 |  Kansas City
2332  Davis Kern                =  -0.96      214  |   +0.15 1485 |   -1.10 2770 |   +0.48 1507 |  South Dakota St.
2333  David Jevtic              =  -0.96      262  |   +0.42 1192 |   -1.38 2948 |   -8.92 2410 |  FDU
2334  Bryan Ndjonga             =  -0.96      193  |   -0.71 2426 |   -0.24 1941 |   +0.81 1470 |  Stony Brook
2335  O'Marion Harvey           =  -0.96      112  |   -0.15 1825 |   -0.81 2523 |  -14.63 2812 |  Monmouth
2336  Mike White                =  -0.96      148  |   +0.20 1428 |   -1.16 2812 |  -17.84 2962 |  ULM
2337  Isaiah Brown              =  -0.96       90  |   +0.12 1513 |   -1.09 2758 |  -16.49 2901 |  North Florida
2338  Kyler D'Augustino         =  -0.96      109  |   -1.22 2821 |   +0.26 1330 |   -4.00 1974 |  Ohio
2339  AJ Dixon                  =  -0.96       82  |   -0.58 2308 |   -0.38 2090 |   -6.85 2220 |  Utah Valley
2340  Desmond Williams          =  -0.96       84  |   -0.57 2298 |   -0.39 2098 |   -4.54 2017 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Xavier Shegog             =  -0.97       76  |   -1.36 2922 |   +0.39 1166 |  -17.16 2933 |  West Ga.
2342  Hassan Koureissi          =  -0.97      176  |   -1.56 3013 |   +0.59  955 |   -0.92 1648 |  Fordham
2343  Duane Thompson            =  -0.97      236  |   -0.12 1795 |   -0.85 2559 |   -7.81 2312 |  Bryant
2344  Gage Howard               =  -0.97      143  |   -0.78 2486 |   -0.18 1873 |  -13.99 2786 |  Loyola Maryland
2345  Jack Collins              =  -0.97      288  |   -1.13 2765 |   +0.16 1441 |  -11.80 2642 |  Monmouth
2346  Devin Brown               =  -0.97      112  |   -0.95 2619 |   -0.02 1655 |   -8.91 2407 |  Alabama A&M
2347  Elijah Hayeems            =  -0.97       92  |   -1.44 2954 |   +0.46 1084 |   -8.47 2366 |  Bryant
2348  Robert Jennings           =  -0.97      119  |   -1.12 2759 |   +0.15 1461 |   -2.76 1855 |  Maryland
2349  DeShawn Gory              =  -0.97      291  |   -0.23 1937 |   -0.74 2457 |  +10.58  685 |  Oregon St.
2350  Kaidon Rayfield           =  -0.98      142  |   -1.25 2841 |   +0.27 1311 |  -11.55 2625 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Will Davies               =  -0.98      324  |   +1.03  666 |   -2.01 3173 |   -5.80 2135 |  Vermont
2352  Jordan Brathwaite         =  -0.98      267  |   -0.75 2452 |   -0.23 1929 |   -8.38 2356 |  Yale
2353  Andrew Hilman             =  -0.98      210  |   -0.26 1969 |   -0.71 2433 |   +0.32 1533 |  San Francisco
2354  Easton Reagan             =  -0.98      190  |   -1.63 3049 |   +0.65  889 |   -4.41 2011 |  UC Riverside
2355  Dwayne Wimbley, Jr.       =  -0.98      293  |   -1.50 2993 |   +0.52 1028 |   -2.36 1817 |  Massachusetts
2356  Ashton Walker             =  -0.98      251  |   -0.93 2601 |   -0.05 1701 |  -12.09 2663 |  Monmouth
2357  Ismail Habib              =  -0.98      302  |   -0.59 2315 |   -0.40 2101 |  -13.26 2737 |  UIW
2358  LoLo Rudolph              =  -0.98      113  |   -0.39 2119 |   -0.59 2325 |  -13.95 2780 |  Montana
2359  Bennett Basich            =  -0.99      146  |   -1.17 2788 |   +0.18 1417 |   -3.83 1957 |  NIU
2360  Dalen Davis               =  -0.99      151  |   -1.45 2965 |   +0.47 1080 |   -5.55 2109 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Ben Ndour                 =  -0.99      223  |   -2.09 3169 |   +1.11  495 |  -17.50 2948 |  Florida A&M
2362  Robert Cowherd            =  -0.99      166  |   +0.23 1398 |   -1.22 2856 |  -17.32 2940 |  ULM
2363  Kenyon Aguino             =  -0.99       83  |   -0.72 2435 |   -0.27 1962 |  -17.23 2937 |  Montana
2364  Cristian Sanon            =  -0.99      232  |   -1.05 2694 |   +0.06 1573 |  -10.68 2555 |  N.C. Central
2365  Abdoulaye Fall            =  -0.99      185  |   -1.78 3106 |   +0.79  753 |   -7.31 2260 |  UAlbany
2366  Jotham Nweke              =  -1.00      108  |   -0.16 1841 |   -0.84 2553 |   -0.58 1612 |  Old Dominion
2367  Ian Smikle                =  -1.00      116  |   +0.08 1571 |   -1.08 2752 |  -12.24 2674 |  UNI
2368  Veniamin Abosi            =  -1.00      151  |   -1.86 3129 |   +0.86  686 |   -1.61 1736 |  UC Davis
2369  Babacar Sane              =  -1.00      119  |   -0.31 2009 |   -0.69 2417 |   +6.15 1011 |  St. John's (NY)
2370  Kase Wynott               =  -1.00      269  |   -0.11 1788 |   -0.89 2587 |   -4.42 2013 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Brandon Stores Jr.        =  -1.00      262  |   -1.16 2783 |   +0.16 1455 |  -12.23 2672 |  NJIT
2372  Eli DeLaurier             =  -1.01      153  |   -0.36 2089 |   -0.64 2373 |   -3.44 1919 |  East Carolina
2373  Dylan Faulkner            =  -1.01      260  |   +0.63 1007 |   -1.63 3064 |   +1.05 1453 |  Clemson
2374  Tarris Bouie              =  -1.01      100  |   -0.77 2470 |   -0.24 1935 |   -2.01 1785 |  Alabama
2375  Carey Booth               =  -1.01      321  |   +0.15 1482 |   -1.16 2814 |   -1.34 1702 |  Colorado St.
2376  Lureon Walker             =  -1.01       87  |   -1.03 2683 |   +0.02 1613 |  -16.15 2883 |  Monmouth
2377  Teshaun Steele            =  -1.02      311  |   -1.41 2947 |   +0.40 1163 |   -6.34 2178 |  New Haven
2378  Charles Barnes            =  -1.02      161  |   -0.26 1967 |   -0.76 2475 |   -8.27 2348 |  UNC Greensboro
2379  Jacob Hudson              =  -1.03       76  |   -1.24 2826 |   +0.21 1381 |  -28.50 3191 |  Gardner-Webb
2380  Jayden Teat               =  -1.03      265  |   -0.42 2152 |   -0.61 2345 |  -10.72 2559 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Ras Elijah Godbolt        =  -1.03      129  |   -1.29 2878 |   +0.26 1324 |  -12.47 2692 |  FDU
2382  Jaxon Richardson          =  -1.03      156  |   -0.02 1672 |   -1.01 2686 |   -3.44 1920 |  Alabama
2383  Kam Martin                =  -1.03      276  |   -0.37 2091 |   -0.67 2395 |   -7.30 2259 |  Denver
2384  Kade Sebastian            =  -1.03      125  |   -0.12 1797 |   -0.91 2609 |  -11.45 2614 |  American
2385  Jalen Haynes              =  -1.04      117  |   -0.80 2502 |   -0.23 1928 |   -2.82 1862 |  Dayton
2386  Ore Odutayo               =  -1.04      271  |   -0.99 2648 |   -0.05 1704 |   -3.70 1943 |  Iona
2387  Malachi Brown             =  -1.04      187  |   -0.85 2540 |   -0.19 1880 |   -7.98 2330 |  Western Caro.
2388  Yaniel Rivera             =  -1.04      210  |   -1.56 3016 |   +0.52 1033 |   -7.46 2278 |  Abilene Christian
2389  Jeremiah Quigley          =  -1.04      326  |   -0.40 2132 |   -0.64 2368 |   -3.99 1972 |  Binghamton
2390  TJ.COPE                   =  -1.04      183  |   -0.96 2628 |   -0.08 1746 |   -9.40 2445 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Braden Housley            =  -1.04      204  |   -0.12 1793 |   -0.92 2617 |   -2.10 1792 |  Utah Valley
2392  Elijah Kelly              =  -1.04      177  |   -1.34 2912 |   +0.30 1274 |   -4.93 2052 |  Longwood
2393  Tyler Mrus                =  -1.04      269  |   -0.13 1803 |   -0.92 2614 |   -6.99 2232 |  The Citadel
2394  Aiden Derkack             =  -1.05      297  |   -0.62 2351 |   -0.43 2138 |   +1.80 1391 |  Dayton
2395  Tanner Thomas             =  -1.05      265  |   -0.52 2243 |   -0.53 2258 |   -8.73 2391 |  Hofstra
2396  Samuel Shoptaw            =  -1.05      153  |   -0.45 2180 |   -0.60 2340 |   -1.80 1763 |  South Alabama
2397  Alessio Calamita          =  -1.05      135  |   -0.81 2505 |   -0.24 1944 |   -5.33 2089 |  Indiana St.
2398  Abdou Khadre Kébé         =  -1.05      299  |   -0.84 2534 |   -0.21 1897 |   -7.62 2298 |  Mount St. Mary's
2399  Caden Harris              =  -1.05      156  |   -0.34 2054 |   -0.71 2432 |  -16.45 2897 |  North Ala.
2400  Antoine Almuttar          =  -1.06      215  |   -0.28 1979 |   -0.78 2495 |  -11.34 2609 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Gregory Lawson            =  -1.06       81  |   -1.25 2840 |   +0.19 1403 |   -8.60 2385 |  Eastern Mich.
2402  Bukky Oboye               =  -1.06      152  |   +0.56 1072 |   -1.62 3055 |   +2.63 1312 |  Auburn
2403  Gavin Edwards             =  -1.06       76  |   -0.33 2037 |   -0.74 2452 |  -24.85 3139 |  Wagner
2404  Manasseh Stackhouse       =  -1.06      208  |   -0.47 2203 |   -0.59 2319 |   -3.21 1903 |  IU Indy
2405  Amir Lindsey              =  -1.06      256  |   -0.53 2259 |   -0.53 2256 |   +1.68 1409 |  Fordham
2406  Thomas Zorbas             =  -1.06       99  |   -0.33 2036 |   -0.74 2455 |  -12.40 2684 |  Oral Roberts
2407  Shia Francis              =  -1.06       79  |   +0.10 1539 |   -1.17 2817 |  -30.16 3204 |  Eastern Ill.
2408  Hunter Te Ratana          =  -1.07      156  |   -1.12 2752 |   +0.05 1583 |  -16.90 2921 |  Mercyhurst
2409  Daylon Dickerson          =  -1.07      175  |   -0.41 2143 |   -0.65 2379 |  -10.15 2519 |  West Florida
2410  Makai Kvamme              =  -1.07      292  |   +0.01 1645 |   -1.08 2748 |   -8.62 2386 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Jalyke Gaines-Wyatt       =  -1.07      365  |   -0.17 1853 |   -0.90 2597 |   -5.78 2132 |  Southern Miss.
2412  Quincy Allen              =  -1.07      217  |   +0.16 1477 |   -1.23 2862 |  -12.20 2669 |  Southeastern La.
2413  Leo Ricketts              =  -1.07      220  |   -0.55 2278 |   -0.52 2251 |  -14.32 2800 |  Loyola Maryland
2414  DeVontes Cobbs            =  -1.07       80  |   -0.18 1865 |   -0.89 2589 |   -7.43 2276 |  Alabama A&M
2415  Bryson Cokley             =  -1.08      219  |   +0.03 1619 |   -1.11 2773 |   -7.50 2283 |  Elon
2416  Mooda Gittens             =  -1.08      132  |   -0.39 2110 |   -0.69 2415 |   -9.09 2424 |  Sacred Heart
2417  Kingston McKoy            =  -1.08      210  |   -0.87 2553 |   -0.21 1901 |   -6.28 2177 |  Colgate
2418  Kellen Hampton            =  -1.08       81  |   -0.53 2249 |   -0.56 2281 |   -7.32 2265 |  Hawaii
2419  Deion Ware                =  -1.08       87  |   -0.16 1844 |   -0.92 2616 |  -17.50 2949 |  Louisiana
2420  Tyler Thompson            =  -1.08      216  |   -1.05 2696 |   -0.03 1679 |  -12.46 2690 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Dusan Eric                =  -1.08       82  |   -1.12 2755 |   +0.04 1593 |  -12.02 2659 |  Manhattan
2422  Amari Jedkins             =  -1.09       83  |   -0.54 2265 |   -0.55 2276 |  -17.39 2945 |  Montana
2423  Makhi Myles               =  -1.09      126  |   +1.06  648 |   -2.15 3195 |  -22.77 3102 |  Stetson
2424  T'Johnn Brown             =  -1.09       95  |   -0.50 2234 |   -0.59 2321 |  -11.03 2588 |  UTRGV
2425  Courtney Wallace          =  -1.10      238  |   -0.85 2537 |   -0.25 1946 |   -6.95 2229 |  Yale
2426  Trey Patterson            =  -1.10      183  |   -0.69 2408 |   -0.41 2110 |   -9.82 2489 |  Saint Peter's
2427  Evan Morton               =  -1.10      210  |   -0.40 2125 |   -0.70 2421 |  -10.85 2566 |  UMBC
2428  Tucker Anderson           =  -1.10      113  |   -0.76 2461 |   -0.34 2047 |  -13.95 2781 |  Central Ark.
2429  JT Rock                   =  -1.10       82  |   -0.60 2329 |   -0.50 2227 |  -12.37 2680 |  Kansas St.
2430  David Simonovic           =  -1.10      202  |   -0.05 1697 |   -1.05 2724 |   -6.23 2174 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  SIMMMARTEN.SAADI          =  -1.10       93  |   +0.08 1563 |   -1.18 2827 |  -17.82 2961 |  Central Ark.
2432  Sam Donald                =  -1.10      328  |   +0.41 1209 |   -1.51 3015 |   -8.84 2403 |  Bellarmine
2433  Cameron Simpson           =  -1.10      106  |   -0.67 2394 |   -0.43 2141 |  -15.48 2848 |  Nicholls
2434  Collin Kuhl               =  -1.10      194  |   +0.74  900 |   -1.84 3131 |  -21.76 3075 |  Stetson
2435  Davee Flowers             =  -1.10      145  |   -0.07 1733 |   -1.03 2708 |  -13.46 2752 |  Western Ill.
2436  Alex Kazanecki            =  -1.10       99  |   -0.58 2311 |   -0.52 2246 |   -7.69 2303 |  Delaware
2437  Jordan Cain               =  -1.11       95  |   -1.46 2971 |   +0.35 1210 |  -11.11 2597 |  Western Ill.
2438  Ashton Williamson         =  -1.11      117  |   -0.56 2285 |   -0.55 2277 |  -10.07 2514 |  Purdue Fort Wayne
2439  Narit Chotikavanic        =  -1.11      223  |   -0.26 1963 |   -0.85 2562 |   -0.29 1586 |  SFA
2440  Aidan Braccia             =  -1.11       95  |   -0.48 2217 |   -0.63 2364 |   -4.39 2007 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Cam Gillus                =  -1.11      311  |   -2.11 3171 |   +0.99  578 |   -1.51 1723 |  Howard
2442  Jeremiah Evans            =  -1.11       88  |   -1.29 2879 |   +0.18 1420 |  -16.14 2882 |  Louisiana
2443  Dayan Nessah              =  -1.11      172  |   -1.00 2657 |   -0.12 1793 |   -2.06 1787 |  Loyola Chicago
2444  Kevin de Kovachich        =  -1.11       82  |   -1.11 2741 |   -0.01 1642 |   -8.76 2394 |  Middle Tenn.
2445  Chris Komin               =  -1.12      274  |   +0.79  861 |   -1.90 3149 |   -9.58 2462 |  Northern Ariz.
2446  Yuto Yamanouchi-Williams  =  -1.12      131  |   -1.14 2770 |   +0.02 1609 |  -12.82 2712 |  Southern Ind.
2447  All Wright                =  -1.12      313  |   -0.44 2165 |   -0.68 2412 |   -0.16 1572 |  LMU (CA)
2448  Samuele Miccoli           =  -1.12      307  |   -0.61 2338 |   -0.51 2242 |   -5.61 2117 |  Niagara
2449  Ralfs Rudusans            =  -1.12      107  |   -1.05 2700 |   -0.07 1733 |   -8.59 2383 |  Lehigh
2450  Jaevian Alston            =  -1.12      104  |   -0.29 1993 |   -0.83 2550 |  -12.64 2701 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  ND Okafor                 =  -1.13      141  |   -1.25 2846 |   +0.13 1482 |   +1.11 1444 |  Mississippi St.
2452  Tim Walker                =  -1.13      210  |   -1.48 2981 |   +0.36 1209 |   -7.65 2300 |  New Haven
2453  Josh Scott                =  -1.13      182  |   -0.78 2484 |   -0.34 2050 |  -11.85 2647 |  Lipscomb
2454  Taj Glover                =  -1.13       81  |   -0.48 2211 |   -0.65 2378 |  -15.78 2858 |  Sacramento St.
2455  Cam McDaniels             =  -1.13      186  |   -0.02 1668 |   -1.11 2780 |   +2.56 1317 |  UTEP
2456  Cameron Brown             =  -1.13      105  |   -0.32 2035 |   -0.81 2520 |  -13.39 2748 |  Little Rock
2457  Eddrin Bronson            =  -1.13      198  |   -0.77 2472 |   -0.36 2067 |   -5.84 2137 |  The Citadel
2458  Trey Pettigrew            =  -1.13      108  |   -1.11 2748 |   -0.02 1659 |  -12.60 2700 |  Morgan St.
2459  Mathok Majok              =  -1.14      127  |   -0.42 2149 |   -0.72 2439 |   -9.24 2433 |  Charleston So.
2460  Shadrak Lasu              =  -1.14      147  |   -1.20 2813 |   +0.06 1566 |  -11.46 2615 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Momo Nkugwa               =  -1.14      220  |   +0.14 1493 |   -1.28 2889 |   -9.77 2482 |  Vermont
2462  JR Jacobs                 =  -1.14      273  |   -0.32 2028 |   -0.82 2535 |   -8.91 2408 |  FDU
2463  Melvin Bell Jr.           =  -1.14      317  |   +0.37 1239 |   -1.52 3019 |   -7.65 2299 |  North Dakota St.
2464  Tyler Weaver              =  -1.14       99  |   -0.38 2097 |   -0.77 2482 |   -6.71 2207 |  Utah Valley
2465  Jacob Hogarth             =  -1.14      135  |   -0.52 2248 |   -0.62 2355 |   -4.88 2045 |  James Madison
2466  Jose Roberto Tanchyn      =  -1.15      185  |   -1.31 2888 |   +0.16 1444 |   -1.73 1755 |  San Diego
2467  Lance Carr                =  -1.15      225  |   -1.42 2950 |   +0.28 1306 |  -17.36 2944 |  ULM
2468  Nasir Mann                =  -1.15      415  |   +1.19  561 |   -2.34 3218 |   -7.91 2320 |  Queens (NC)
2469  Sean Stewart              =  -1.15       83  |   -0.35 2061 |   -0.80 2517 |   -2.90 1869 |  Oregon
2470  Franck Emmou              =  -1.15      213  |   -0.48 2216 |   -0.67 2398 |   -3.89 1961 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  U-Mier Graham             =  -1.15      284  |   -0.71 2422 |   -0.44 2154 |   -7.32 2264 |  UAlbany
2472  Johann Pautsch            =  -1.15      134  |   -0.41 2145 |   -0.74 2453 |  -12.84 2713 |  Southern Ind.
2473  Eric Mejia                =  -1.15      111  |   -0.78 2485 |   -0.37 2074 |  -10.05 2512 |  Fairfield
2474  Vince Dawson III          =  -1.16      237  |   +0.09 1558 |   -1.24 2874 |  -10.28 2529 |  Morehead St.
2475  Kilian Brockhoff          =  -1.16      119  |   -0.78 2479 |   -0.38 2092 |   -7.40 2274 |  Eastern Mich.
2476  MJ Russell                =  -1.16      189  |   -0.40 2126 |   -0.76 2478 |   -2.57 1838 |  SFA
2477  Carmelo Adkins            =  -1.16      271  |   -0.72 2428 |   -0.44 2161 |   -3.10 1893 |  Rice
2478  Jaquan Johnson            =  -1.16      157  |   -0.33 2044 |   -0.83 2545 |   +3.35 1260 |  Iowa St.
2479  Xander Alarie             =  -1.16      155  |   -1.38 2932 |   +0.22 1366 |   -7.09 2242 |  Bradley
2480  Cal Furnish               =  -1.16      214  |   -0.20 1894 |   -0.96 2655 |   -8.13 2341 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Mohamed Diakite           =  -1.16      288  |   +0.09 1555 |   -1.25 2882 |  -10.28 2533 |  East Texas A&M
2482  Phoenix Gill              =  -1.17      180  |   -1.40 2944 |   +0.23 1356 |   -6.67 2203 |  Northwestern
2483  Darnez Slater             =  -1.17      114  |   -1.46 2972 |   +0.29 1288 |  -10.86 2571 |  Montana St.
2484  Daeshun Ruffin            =  -1.17      159  |   -1.85 3128 |   +0.68  853 |  -25.01 3140 |  Jackson St.
2485  Isaac Johnson             =  -1.17      144  |   -0.94 2608 |   -0.23 1920 |   -7.18 2253 |  Manhattan
2486  Caleb Zhu                 =  -1.17      132  |   -1.15 2775 |   -0.02 1666 |   -8.91 2409 |  Elon
2487  Amare Hereford            =  -1.17      296  |   +0.34 1276 |   -1.51 3018 |  -14.53 2808 |  Milwaukee
2488  Austin Ball               =  -1.17      153  |   -0.76 2463 |   -0.41 2117 |  -13.90 2774 |  Eastern Ky.
2489  Bastien Rieber            =  -1.18      317  |   -0.15 1830 |   -1.02 2703 |   -6.42 2183 |  Niagara
2490  Thomas Ndong              =  -1.18       95  |   -0.44 2174 |   -0.73 2451 |   -0.35 1591 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Kai McGrew                =  -1.18       80  |   -0.77 2474 |   -0.41 2109 |  -14.05 2789 |  Ball St.
2492  Kevin Kearney             =  -1.18      133  |   -0.35 2062 |   -0.83 2548 |  -12.90 2717 |  Manhattan
2493  Vinny Sigona              =  -1.18      184  |   -0.62 2354 |   -0.56 2284 |  -12.78 2708 |  Canisius
2494  Jayden Wright             =  -1.18      211  |   -0.04 1692 |   -1.14 2795 |  -19.30 3005 |  Eastern Ill.
2495  Ahmad Henderson II        =  -1.18      156  |   -1.49 2988 |   +0.31 1262 |   -0.77 1635 |  UIC
2496  RJ Taylor                 =  -1.18      251  |   -0.07 1729 |   -1.12 2784 |  -18.24 2974 |  Oakland
2497  Cole Kirouac              =  -1.19      123  |   -1.46 2970 |   +0.27 1318 |   -0.65 1617 |  Georgia Tech
2498  Cameron Wallace           =  -1.19      235  |   -0.13 1805 |   -1.06 2736 |   -6.57 2199 |  Southern Miss.
2499  Drew Haffner              =  -1.19      120  |   -0.25 1956 |   -0.94 2636 |   -9.73 2476 |  Abilene Christian
2500  Cooper Kesler             =  -1.19      324  |   -0.46 2193 |   -0.74 2454 |   -5.56 2110 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Colby Garland             =  -1.19      276  |   -0.74 2451 |   -0.45 2167 |   -0.85 1640 |  Georgia Tech
2502  Seth Joba                 =  -1.20      195  |   +0.13 1499 |   -1.33 2913 |   -5.94 2144 |  Idaho
2503  Isaiah Alexander          =  -1.20      195  |   -0.70 2421 |   -0.49 2221 |   -8.80 2400 |  West Florida
2504  Nedas Cholevinskas        =  -1.20       90  |   -0.48 2213 |   -0.72 2438 |  -12.20 2670 |  Quinnipiac
2505  Donovan Hunter            =  -1.20      155  |   -0.41 2144 |   -0.78 2500 |  -14.23 2798 |  Southern Ind.
2506  Melian Martinez           =  -1.20       89  |   -0.67 2385 |   -0.54 2264 |  -21.49 3063 |  Bethune-Cookman
2507  Jeremiah Hammond          =  -1.20      169  |   +0.14 1495 |   -1.34 2919 |  -11.63 2631 |  Northern Colo.
2508  Jack Whitbourn            =  -1.21      197  |   -0.13 1812 |   -1.07 2745 |   -1.09 1669 |  Fordham
2509  Clayton Mpiana            =  -1.21      144  |   -0.67 2388 |   -0.54 2269 |  -16.09 2875 |  Montana
2510  Raphel Laurent            =  -1.21      224  |   -0.44 2172 |   -0.77 2487 |   -7.46 2279 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Isaiah Campbell-Finch     =  -1.21      119  |   -0.25 1958 |   -0.96 2652 |   -7.68 2302 |  Samford
2512  Dre Kindell               =  -1.21      278  |   +0.22 1399 |   -1.44 2978 |   -2.86 1865 |  Drake
2513  Shamiere Green            =  -1.21      235  |   -1.27 2865 |   +0.06 1565 |   -8.35 2352 |  Lindenwood
2514  Isaiah Buckley            =  -1.22      106  |   -1.04 2691 |   -0.17 1860 |  -15.91 2865 |  N.C. Central
2515  Max Green                 =  -1.22      227  |   -0.96 2626 |   -0.26 1953 |   -2.35 1815 |  Col. of Charleston
2516  Kaleb Siler               =  -1.22      173  |   -1.31 2886 |   +0.09 1528 |   -6.02 2155 |  Middle Tenn.
2517  Ben Tweedy                =  -1.22      197  |   -0.79 2494 |   -0.43 2139 |   -8.37 2353 |  Manhattan
2518  Kjay Bradley              =  -1.22      263  |   -0.73 2437 |   -0.50 2231 |   -0.91 1647 |  CSU Bakersfield
2519  Jayden Hastings           =  -1.23       79  |   -0.80 2497 |   -0.43 2149 |   -3.10 1892 |  Cincinnati
2520  Jace Posey                =  -1.23      242  |   +0.40 1216 |   -1.63 3061 |   -6.87 2223 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Peter Da Cruz             =  -1.23      147  |   -1.11 2739 |   -0.12 1799 |  -16.83 2918 |  Hampton
2522  Demari Williams           =  -1.23       97  |   -0.38 2103 |   -0.85 2561 |  -11.61 2629 |  UTSA
2523  Ladji Dembele             =  -1.23      165  |   +0.25 1368 |   -1.48 3004 |   -9.75 2477 |  Washington St.
2524  Kellen Robinson           =  -1.23      104  |   -0.91 2590 |   -0.32 2029 |  -12.67 2704 |  Lindenwood
2525  Jacob Huggins             =  -1.24      169  |   -0.31 2012 |   -0.93 2626 |   -5.53 2105 |  Princeton
2526  DJ Dudley                 =  -1.24      221  |   -1.53 3007 |   +0.29 1292 |  -11.06 2591 |  New Mexico St.
2527  Max Iversen               =  -1.24      360  |   +1.38  455 |   -2.62 3233 |   -7.33 2266 |  North Dakota St.
2528  Dylan Rowe                =  -1.24      133  |   +0.01 1636 |   -1.25 2881 |   -9.62 2468 |  Missouri St.
2529  Dylan Godfrey             =  -1.24      243  |   -0.23 1932 |   -1.01 2689 |   -5.20 2080 |  Binghamton
2530  Ozgur Cengiz              =  -1.25      111  |   -0.59 2323 |   -0.65 2380 |   -5.39 2097 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Langston Hackworth        =  -1.25       94  |   -0.68 2402 |   -0.57 2292 |  -16.55 2905 |  Presbyterian
2532  Andre Wright Jr.          =  -1.25      320  |   +0.10 1547 |   -1.35 2925 |   -5.52 2103 |  Campbell
2533  Yoda Oke                  =  -1.25      189  |   +0.58 1055 |   -1.83 3128 |   -9.77 2483 |  Sam Houston
2534  Dionjahe Thomas           =  -1.25      109  |   -0.91 2587 |   -0.34 2049 |  -15.39 2845 |  Northwestern St.
2535  Dylan Veillette           =  -1.25       75  |   -0.42 2147 |   -0.84 2554 |  -12.64 2702 |  Merrimack
2536  Jean Paul Ndong           =  -1.26      109  |   -0.89 2566 |   -0.37 2079 |  -15.05 2825 |  UMBC
2537  Macarhy Morris            =  -1.26      271  |   -0.21 1908 |   -1.04 2719 |  -11.32 2608 |  Idaho St.
2538  Nehemiah Turner           =  -1.26      125  |   -0.87 2555 |   -0.38 2095 |  -14.83 2818 |  Jacksonville
2539  Thiago Sucatzky           =  -1.26      191  |   +0.03 1618 |   -1.29 2898 |  -22.05 3080 |  Stetson
2540  Delyle Williams           =  -1.26      163  |   -0.39 2115 |   -0.87 2574 |  -19.12 3002 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Karmani Gregory           =  -1.27      271  |   -1.18 2795 |   -0.09 1761 |   -3.25 1905 |  Indiana St.
2542  Julian Greer              =  -1.27       77  |   -0.51 2240 |   -0.75 2469 |  -32.76 3222 |  Southern U.
2543  Daivion Traylor           =  -1.27      186  |   -0.35 2070 |   -0.92 2611 |  -11.60 2627 |  Western Ill.
2544  Chris Walker              =  -1.27      244  |   -1.52 3003 |   +0.25 1338 |  -15.89 2863 |  Norfolk St.
2545  Zoumana Traore            =  -1.27      253  |   -2.74 3232 |   +1.46  285 |   -7.88 2317 |  New Haven
2546  Josh Pickett              =  -1.27      244  |   -1.65 3060 |   +0.38 1182 |  -13.09 2729 |  LIU
2547  Jerry Guerrero            =  -1.28      126  |   +0.44 1172 |   -1.72 3099 |  -15.12 2832 |  Canisius
2548  Rokas Zilys               =  -1.28      184  |   -0.04 1687 |   -1.24 2870 |   -5.13 2073 |  VMI
2549  Jalik Dunkley             =  -1.28      237  |   -0.84 2529 |   -0.44 2152 |  -13.48 2754 |  Robert Morris
2550  Naas Cunningham           =  -1.28      253  |   -0.46 2194 |   -0.82 2532 |   -7.72 2306 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  EJ Mosley                 =  -1.28      246  |   -0.20 1895 |   -1.08 2749 |   -5.10 2068 |  Purdue Fort Wayne
2552  Alijah Curry              =  -1.28       78  |   -2.42 3214 |   +1.14  475 |  -16.84 2919 |  Jacksonville St.
2553  Cam Lowe                  =  -1.28      275  |   +1.51  391 |   -2.79 3241 |   -9.28 2436 |  Wofford
2554  Jordan Gabriel            =  -1.28      207  |   -0.98 2640 |   -0.30 2010 |   -5.02 2060 |  Marist
2555  Harrison Pickett          =  -1.28      121  |   -1.69 3072 |   +0.41 1150 |  -35.00 3229 |  Ark.-Pine Bluff
2556  Jordyn Buchanan           =  -1.28      172  |   -1.06 2706 |   -0.22 1914 |   -3.95 1968 |  East Carolina
2557  Spencer Elliott           =  -1.28      111  |   -0.88 2557 |   -0.41 2114 |   -3.63 1935 |  UNCW
2558  Andre Ngomabie            =  -1.29      116  |   -0.84 2528 |   -0.45 2170 |   -9.30 2438 |  South Carolina St.
2559  Sentinel Moore            =  -1.29      178  |   -0.66 2379 |   -0.63 2363 |   -7.93 2323 |  Campbell
2560  Tarik Fadel Mula          =  -1.29       75  |   -1.07 2711 |   -0.22 1907 |  -10.12 2518 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Daniil Glazkov            =  -1.29      113  |   -1.29 2874 |   -0.00 1635 |  -13.95 2782 |  Vermont
2562  Hunter Vaughn             =  -1.29      173  |   -1.24 2835 |   -0.05 1698 |   -8.76 2395 |  Western Ill.
2563  DeAndre Lewis             =  -1.29      151  |   -0.39 2120 |   -0.90 2595 |   -7.87 2315 |  Purdue Fort Wayne
2564  Aidan Losiewicz           =  -1.30      132  |   -0.16 1833 |   -1.14 2796 |  -10.25 2526 |  New Haven
2565  Noah Collier              =  -1.30      246  |   -0.07 1725 |   -1.23 2867 |   -3.55 1929 |  La Salle
2566  Casey Jones               =  -1.30      123  |   -0.98 2639 |   -0.32 2035 |  -10.27 2528 |  Washington St.
2567  Robert Davis Jr.          =  -1.30      221  |   +0.09 1552 |   -1.40 2961 |   -9.82 2491 |  Troy
2568  Brady Shoulders           =  -1.30      311  |   -0.11 1780 |   -1.20 2842 |  -10.48 2545 |  Mercer
2569  Will Mortimore            =  -1.31      127  |   +0.08 1574 |   -1.38 2949 |   -7.55 2289 |  Col. of Charleston
2570  Brandon Hardy             =  -1.31      253  |   -0.23 1934 |   -1.08 2751 |   -7.61 2295 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Max Langenfeld            =  -1.31      264  |   -0.06 1720 |   -1.25 2875 |   -3.31 1910 |  Evansville
2572  Zion Wilburn              =  -1.31      107  |   -0.34 2057 |   -0.97 2660 |   -3.74 1949 |  Georgia St.
2573  Lucas Scroggins           =  -1.32      141  |   -0.55 2281 |   -0.76 2481 |   -2.57 1840 |  UIC
2574  William Kassi             =  -1.32      138  |   -0.00 1651 |   -1.31 2908 |  -22.06 3081 |  Oakland
2575  Stephen Osei              =  -1.32       98  |   -0.64 2366 |   -0.68 2408 |  -20.44 3035 |  Monmouth
2576  Evan Haywood              =  -1.32      271  |   +0.31 1317 |   -1.62 3057 |   -1.36 1705 |  Pepperdine
2577  Lohan Stephane Djiya      =  -1.32      137  |   -1.33 2903 |   +0.02 1619 |  -17.45 2947 |  Chicago St.
2578  Rich Brisco               =  -1.32      290  |   -1.00 2662 |   -0.32 2023 |  -16.12 2879 |  Rider
2579  Hayden Wood               =  -1.32      204  |   +0.13 1509 |   -1.44 2979 |  -12.39 2682 |  Jacksonville
2580  Fidel Rotta               =  -1.32      216  |   -0.21 1905 |   -1.11 2775 |   -8.87 2405 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  RChaun King               =  -1.32      140  |   -1.09 2732 |   -0.23 1917 |  -25.21 3142 |  Southern U.
2582  Kyle Marshall             =  -1.32      119  |   -0.84 2530 |   -0.48 2206 |  -17.41 2946 |  Bucknell
2583  Ayuba Bryant Jr.          =  -1.33      199  |   -1.13 2763 |   -0.20 1888 |  -11.10 2594 |  North Florida
2584  Seifeldin Hendawy         =  -1.33      259  |   -0.31 2020 |   -1.02 2699 |   -8.95 2412 |  Winthrop
2585  Kenyon Goodin             =  -1.34      293  |   -1.04 2686 |   -0.30 2008 |   -9.56 2460 |  Bellarmine
2586  Akira Jacobs              =  -1.34      206  |   -0.32 2030 |   -1.02 2700 |   -0.88 1643 |  Fordham
2587  Ryan Tolliver             =  -1.34      136  |   -0.75 2460 |   -0.59 2317 |  -14.45 2804 |  Northern Ky.
2588  Richie Rosa               =  -1.34      149  |   -1.36 2920 |   +0.02 1615 |  -18.49 2986 |  Rider
2589  Josh Akpovwa              =  -1.34      107  |   -1.17 2793 |   -0.17 1858 |  -27.02 3176 |  Texas Southern
2590  Bobby Montgomery Jr.      =  -1.35      212  |   -1.81 3117 |   +0.46 1086 |   -7.16 2251 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Tyler McKinley            =  -1.35      117  |   -1.06 2702 |   -0.29 1995 |   -2.66 1846 |  Charlotte
2592  Brandon Arnold            =  -1.35      118  |   -1.34 2910 |   -0.01 1645 |   -9.84 2493 |  Marist
2593  Benjamin Thornbrue        =  -1.35      192  |   -1.03 2678 |   -0.32 2036 |   -8.78 2397 |  Bradley
2594  Mekhi Fitts               =  -1.35      222  |   -1.52 3005 |   +0.17 1436 |  -10.46 2542 |  Grambling
2595  Will Fowler               =  -1.36      148  |   -1.52 3002 |   +0.16 1445 |  -13.23 2734 |  Canisius
2596  Trey Beamer               =  -1.36      267  |   -0.90 2578 |   -0.46 2181 |   -1.63 1739 |  FIU
2597  David Castillo            =  -1.36      253  |   -0.45 2190 |   -0.91 2602 |   +0.95 1459 |  Santa Clara
2598  Isaac Ondekane            =  -1.36      183  |   +0.11 1532 |   -1.47 2996 |  -14.22 2796 |  Omaha
2599  Mateo Esmeraldo           =  -1.37      328  |   -0.18 1862 |   -1.19 2829 |  -10.81 2563 |  Lipscomb
2600  Dennis Evans              =  -1.37      119  |   -0.82 2519 |   -0.55 2272 |   +4.28 1172 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Corey Caulker             =  -1.37      217  |   -0.70 2417 |   -0.67 2397 |   -3.11 1895 |  FIU
2602  Bryce Eaton               =  -1.37      257  |   -1.94 3148 |   +0.57  975 |   -8.52 2374 |  Saint Peter's
2603  Jonny Jordan Jr.          =  -1.37      244  |   -0.93 2600 |   -0.44 2155 |  -11.96 2654 |  Omaha
2604  Etienne Strothers         =  -1.37      212  |   -1.34 2904 |   -0.04 1686 |  -14.89 2820 |  Hampton
2605  Mekhi Connor              =  -1.38      203  |   -1.57 3021 |   +0.19 1404 |  -15.99 2871 |  UIW
2606  Duor Duor                 =  -1.38      139  |   -1.20 2810 |   -0.18 1871 |  -13.50 2757 |  N.C. Central
2607  Carson Vis                =  -1.38      285  |   -0.32 2024 |   -1.06 2732 |   -9.15 2428 |  UNI
2608  Dylan Sanders             =  -1.38      192  |   -0.08 1743 |   -1.30 2903 |  -16.13 2881 |  Southern Utah
2609  Gustav Knudsen            =  -1.38      306  |   -1.69 3070 |   +0.31 1267 |   -0.52 1608 |  San Francisco
2610  Joao Panzo                =  -1.38       95  |   -1.62 3045 |   +0.24 1351 |  -10.11 2516 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Joshua Ingram             =  -1.39      244  |   -0.55 2279 |   -0.83 2551 |   -4.04 1980 |  Lehigh
2612  SAM.SIMMONS               =  -1.39      104  |   -0.19 1874 |   -1.20 2843 |   -9.15 2429 |  Richmond
2613  Jackson Furman            =  -1.39      225  |   -0.62 2352 |   -0.77 2483 |  -12.59 2699 |  Southeastern La.
2614  Trevion LaBeaux           =  -1.39      144  |   -0.21 1909 |   -1.17 2821 |   -8.71 2389 |  Western Ky.
2615  Alex Bruskotter           =  -1.39      148  |   -1.38 2931 |   -0.01 1647 |  -15.10 2831 |  Cleveland St.
2616  Anastasios Rozakeas       =  -1.40      131  |   -1.92 3146 |   +0.52 1023 |  -12.33 2679 |  Mount St. Mary's
2617  Jordan Briggs             =  -1.40      185  |   -1.07 2718 |   -0.33 2037 |  -16.71 2913 |  Detroit Mercy
2618  Sebastian Robinson        =  -1.40      147  |   +0.70  937 |   -2.10 3184 |  -11.60 2628 |  A&M-Corpus Christi
2619  Cole Scherer              =  -1.40      215  |   -1.76 3102 |   +0.36 1202 |  -16.16 2884 |  Eastern Wash.
2620  Ylan Esso Essis           =  -1.41      224  |   -0.78 2480 |   -0.63 2365 |   -3.43 1918 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Alex Doyle                =  -1.41      138  |   -0.46 2196 |   -0.95 2648 |  -22.63 3096 |  Stetson
2622  Vasean Allette            =  -1.41      230  |   -0.89 2567 |   -0.53 2253 |  -14.08 2790 |  LIU
2623  Isaiah Vick               =  -1.41      216  |   -1.71 3077 |   +0.30 1283 |  -11.67 2634 |  Northwestern St.
2624  Kam Sanders               =  -1.42      307  |   +0.75  887 |   -2.17 3197 |   -4.43 2015 |  Air Force
2625  Jamese Jordan             =  -1.42      144  |   -1.01 2666 |   -0.41 2118 |  -18.01 2966 |  Norfolk St.
2626  Reece Robinson            =  -1.42      165  |   -0.27 1974 |   -1.15 2808 |   -5.65 2120 |  North Texas
2627  Treysen Eaglestaff        =  -1.42      200  |   -0.07 1728 |   -1.35 2927 |   -9.46 2454 |  UC San Diego
2628  Parby Kabamba             =  -1.42       98  |   -0.59 2318 |   -0.83 2547 |  -11.52 2622 |  Radford
2629  Jermaurhiyun Anderson     =  -1.42      103  |   -1.50 2989 |   +0.08 1547 |  -13.67 2767 |  UNC Asheville
2630  Jordan Blair              =  -1.43       90  |   -1.23 2823 |   -0.20 1887 |  -14.71 2816 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Garrett Shoemaker         =  -1.43      217  |   +0.59 1044 |   -2.02 3174 |  -12.25 2675 |  Southeastern La.
2632  Luke Hunger               =  -1.43      181  |   +0.05 1595 |   -1.48 3003 |   +1.97 1373 |  Boston College
2633  N'famara Dabo             =  -1.44      301  |   -0.98 2645 |   -0.45 2174 |   -4.38 2005 |  Brown
2634  Mason Blackwood           =  -1.44      134  |   -0.56 2288 |   -0.88 2583 |   -4.72 2034 |  St. Bonaventure
2635  Tiernan Stynes            =  -1.44      195  |   +0.46 1159 |   -1.90 3146 |   -4.15 1986 |  Cal St. Fullerton
2636  Always Wright             =  -1.44      135  |   -0.03 1676 |   -1.42 2969 |  -11.92 2652 |  UTRGV
2637  Miles Klapper             =  -1.44      263  |   -0.07 1723 |   -1.38 2947 |   -5.89 2141 |  Idaho
2638  Ryan Abelman              =  -1.45      258  |   +0.85  817 |   -2.30 3212 |  -10.53 2548 |  Northern Ariz.
2639  Chip Brunt                =  -1.45      100  |   -1.24 2831 |   -0.21 1902 |  -23.69 3117 |  Jackson St.
2640  Gus Etchison              =  -1.45      252  |   +0.46 1151 |   -1.92 3153 |   -5.35 2093 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Noah Shelby               =  -1.45      254  |   +0.09 1550 |   -1.55 3029 |   -4.90 2047 |  UT Arlington
2642  Iverson King              =  -1.46      145  |   -0.10 1763 |   -1.36 2932 |  -13.02 2726 |  Presbyterian
2643  Trey Brown                =  -1.46      205  |   -1.89 3136 |   +0.43 1126 |  -13.86 2772 |  N.C. Central
2644  Gio Sanford               =  -1.46      159  |   -1.33 2902 |   -0.12 1805 |  -13.91 2777 |  Southeastern La.
2645  Connor Sevilla            =  -1.46      187  |   -0.88 2561 |   -0.58 2309 |   -1.27 1693 |  UC Davis
2646  Josh Smith                =  -1.46      122  |   -0.68 2401 |   -0.78 2494 |   -4.03 1979 |  Duquesne
2647  Antonio Shannon           =  -1.46      196  |   -0.07 1724 |   -1.39 2959 |  -10.10 2515 |  Grambling
2648  Jeremy Nyakundi           =  -1.46       85  |   -0.84 2532 |   -0.62 2348 |  -35.60 3231 |  Ark.-Pine Bluff
2649  Marcos Gonzales           =  -1.46       87  |   -0.05 1701 |   -1.41 2967 |  -16.70 2912 |  The Citadel
2650  Andrija Radojevic         =  -1.46      105  |   -0.23 1938 |   -1.23 2863 |  -12.13 2668 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Travelle Bryson           =  -1.47      134  |   -0.55 2276 |   -0.92 2622 |  -11.67 2635 |  Western Caro.
2652  Erik Oliver-Bush          =  -1.47      246  |   -2.80 3235 |   +1.33  365 |   -6.88 2224 |  New Hampshire
2653  Jaylen Peterson           =  -1.48      294  |   -0.41 2138 |   -1.07 2740 |  -11.69 2637 |  Presbyterian
2654  Lewis Walker              =  -1.48      139  |   +0.39 1224 |   -1.87 3139 |   -1.54 1726 |  UCF
2655  Nasir Whitlock            =  -1.48      217  |   -1.26 2852 |   -0.22 1908 |   +0.74 1482 |  Georgia Tech
2656  Marcus Wilson             =  -1.48      198  |   -0.96 2627 |   -0.52 2249 |  -12.55 2696 |  Sacramento St.
2657  Jayden Thomas             =  -1.48      155  |   -0.15 1832 |   -1.33 2914 |  -17.74 2956 |  UIW
2658  Noah Amenhauser           =  -1.48      204  |   +0.36 1255 |   -1.84 3132 |   -9.94 2504 |  Long Beach St.
2659  Riley Parker              =  -1.50      246  |   -0.33 2042 |   -1.17 2818 |   -7.96 2326 |  Portland
2660  Jaelon Germany            =  -1.50      284  |   -1.29 2875 |   -0.21 1900 |  -10.85 2569 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Marcus Banks              =  -1.50      258  |   -0.59 2322 |   -0.91 2605 |   -8.18 2344 |  The Citadel
2662  Ethan Duncan              =  -1.50      201  |   -0.49 2227 |   -1.02 2692 |   -5.97 2145 |  California Baptist
2663  Cam Ryans                 =  -1.50      191  |   -0.39 2118 |   -1.11 2781 |  -12.13 2667 |  Austin Peay
2664  EJ Smith                  =  -1.50      128  |   +0.32 1298 |   -1.83 3125 |  -16.11 2878 |  Presbyterian
2665  Vophcy Prophete           =  -1.51      163  |   -0.52 2245 |   -0.99 2676 |  -13.46 2753 |  FDU
2666  Ahmed Nedal Abdelrahman   =  -1.51      181  |   -0.21 1902 |   -1.30 2905 |  -21.39 3058 |  Texas Southern
2667  Danilo Jovanovich         =  -1.51      320  |   +0.14 1488 |   -1.66 3076 |  -15.54 2850 |  Milwaukee
2668  Nathan Kirk               =  -1.52      134  |   -0.18 1861 |   -1.34 2916 |   -6.26 2176 |  Iona
2669  Jaden Zimmerman           =  -1.52      145  |   -0.10 1775 |   -1.41 2968 |   -0.93 1651 |  Grand Canyon
2670  Dalman Alexander          =  -1.52      187  |   -1.21 2819 |   -0.31 2017 |  -12.81 2710 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  K'Jei Parker              =  -1.52      159  |   -1.61 3038 |   +0.09 1530 |   -9.25 2434 |  Ball St.
2672  Lyndell Buckingham Jr.    =  -1.53      129  |   -0.41 2142 |   -1.11 2779 |  -19.61 3010 |  Jacksonville
2673  Cameron McNamee           =  -1.53      179  |   +0.08 1567 |   -1.61 3051 |   -8.07 2338 |  Dartmouth
2674  Brandon McCreesh          =  -1.54      296  |   -1.38 2933 |   -0.15 1843 |  -15.92 2867 |  UIW
2675  Landyn Colyer             =  -1.54      192  |   -1.28 2867 |   -0.26 1958 |   -7.47 2281 |  Middle Tenn.
2676  Darrion Baker             =  -1.54      180  |   -1.26 2848 |   -0.28 1980 |  -10.47 2543 |  SIUE
2677  Ace Talbert               =  -1.54      164  |   -1.06 2707 |   -0.48 2204 |  -15.90 2864 |  Gardner-Webb
2678  Mobi Ikegwuruka           =  -1.54      150  |   -0.48 2207 |   -1.06 2738 |  -11.12 2599 |  Troy
2679  Mark Brown                =  -1.54      236  |   -0.09 1756 |   -1.45 2985 |  -13.48 2755 |  Utah Tech
2680  Adam Tokpah               =  -1.55      148  |   -1.64 3054 |   +0.10 1514 |  -26.50 3164 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Jalen Kampen              =  -1.55      184  |   -0.08 1741 |   -1.47 2992 |  -10.71 2558 |  Central Mich.
2682  Arius Alijosius           =  -1.55      255  |   -1.88 3134 |   +0.33 1241 |  -11.11 2596 |  Holy Cross
2683  Hugo Tidare               =  -1.55      231  |   -0.16 1845 |   -1.38 2950 |  -12.55 2695 |  Lipscomb
2684  Robert Hinton             =  -1.55      284  |   -0.68 2398 |   -0.87 2573 |  -10.85 2567 |  Harvard
2685  Ace Flagg                 =  -1.55      310  |   -1.33 2900 |   -0.22 1911 |   -9.03 2417 |  Maine
2686  Declan Ryan               =  -1.55      105  |   -0.98 2644 |   -0.57 2298 |  -15.57 2851 |  Holy Cross
2687  Jake Lemelman             =  -1.55      342  |   -0.54 2267 |   -1.02 2691 |  -11.68 2636 |  Mercyhurst
2688  Horace Simmons Jr.        =  -1.56       76  |   -1.11 2747 |   -0.44 2158 |  -23.20 3111 |  Rider
2689  Lucas Sekasi              =  -1.56      310  |   -0.89 2569 |   -0.66 2391 |   -7.69 2304 |  Quinnipiac
2690  Hunter Adam               =  -1.56      276  |   -0.59 2312 |   -0.97 2662 |   -7.38 2271 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Tameron Ferguson          =  -1.56      307  |   -0.39 2122 |   -1.16 2816 |   +3.32 1262 |  Arkansas St.
2692  Ebenezer Ogoh             =  -1.56       87  |   -0.75 2453 |   -0.81 2524 |  -25.87 3155 |  UMES
2693  Mason Porter-Brown        =  -1.56      152  |   -1.09 2726 |   -0.47 2195 |   -5.56 2112 |  Fla. Atlantic
2694  Gavin Welch               =  -1.56      267  |   -0.03 1682 |   -1.53 3021 |  -21.58 3067 |  Eastern Ill.
2695  Trey Simmons              =  -1.56       92  |   -1.26 2847 |   -0.31 2011 |   -8.58 2381 |  Bowling Green
2696  Tre Norman                =  -1.56      277  |   -0.15 1827 |   -1.41 2965 |  -16.31 2891 |  Milwaukee
2697  Nasir Muhammad            =  -1.56      239  |   -1.61 3043 |   +0.05 1585 |   -3.51 1925 |  Delaware St.
2698  Jaden Vance               =  -1.57      121  |   -0.20 1890 |   -1.37 2937 |  -13.62 2763 |  UC San Diego
2699  Diego Roman               =  -1.57      192  |   -1.27 2860 |   -0.30 2004 |   -4.00 1975 |  South Alabama
2700  Zion Pipkin               =  -1.57      191  |   -1.14 2767 |   -0.43 2142 |  -10.25 2527 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Jeremiah Kwarteng         =  -1.57      227  |   -1.06 2705 |   -0.51 2241 |  -10.77 2561 |  Morgan St.
2702  Jahki Howard              =  -1.58      235  |   +0.57 1069 |   -2.14 3193 |  -14.48 2806 |  LIU
2703  Darren Williams           =  -1.58      222  |   -1.23 2825 |   -0.35 2054 |   -8.40 2358 |  FGCU
2704  Eli Greenberg             =  -1.58      178  |   -1.79 3110 |   +0.21 1384 |  -15.08 2828 |  Stonehill
2705  Rich Barron               =  -1.58      127  |   -1.55 3012 |   -0.03 1672 |  -11.98 2656 |  Toledo
2706  Kyle Grill                =  -1.58      155  |   -1.74 3087 |   +0.16 1451 |   -8.56 2379 |  Bradley
2707  Baasil Saunders           =  -1.59      207  |   -1.94 3149 |   +0.36 1207 |  -18.73 2994 |  Coppin St.
2708  Malek Archie              =  -1.59      102  |   -0.66 2378 |   -0.93 2627 |  -22.77 3101 |  Lindenwood
2709  Will Shortt               =  -1.59      151  |   -0.97 2633 |   -0.62 2352 |  -14.01 2788 |  Northern Ky.
2710  Cam Cole                  =  -1.59      247  |   -2.12 3177 |   +0.53 1020 |  -12.30 2677 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Josiah Davis              =  -1.60      259  |   -1.19 2807 |   -0.40 2108 |   -7.88 2319 |  CSUN
2712  Gavin Griffiths           =  -1.60      264  |   -0.02 1666 |   -1.58 3041 |   -6.09 2160 |  Temple
2713  Ace Meeks                 =  -1.60      131  |   -1.56 3018 |   -0.04 1688 |   -6.12 2166 |  James Madison
2714  Iker Garmendia            =  -1.60      129  |   -1.57 3023 |   -0.03 1668 |  -13.04 2728 |  Elon
2715  Grant Chamberlain         =  -1.60       77  |   -0.31 2014 |   -1.29 2902 |  -28.62 3193 |  ULM
2716  Mikkel Tyne               =  -1.60      180  |   -0.48 2209 |   -1.13 2791 |  -10.83 2565 |  Buffalo
2717  Jaxson Whitaker           =  -1.61      266  |   +0.59 1041 |   -2.20 3200 |   -9.80 2486 |  Central Mich.
2718  Dehrio McCaskill          =  -1.61      216  |   -0.93 2599 |   -0.68 2411 |  -10.23 2524 |  SIUE
2719  Nathan Amoran             =  -1.61      197  |   -1.09 2727 |   -0.52 2247 |  -12.95 2721 |  Idaho St.
2720  Greyson Uelmen            =  -1.61      269  |   +0.05 1591 |   -1.66 3081 |   -9.64 2469 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Daniel Michelini-Jackson  =  -1.61      229  |   -0.42 2150 |   -1.19 2837 |   -8.98 2415 |  A&M-Corpus Christi
2722  Daniel Thomas             =  -1.61      256  |   -0.55 2277 |   -1.06 2735 |  -10.00 2509 |  UNC Asheville
2723  David Burnett             =  -1.61      290  |   -0.86 2546 |   -0.75 2468 |  -11.13 2600 |  Navy
2724  Miles Goodman             =  -1.62       93  |   -0.70 2414 |   -0.92 2613 |  -12.81 2711 |  UT Arlington
2725  Griffin Barrouk           =  -1.62      285  |   +1.17  577 |   -2.78 3239 |   -5.78 2130 |  Sacred Heart
2726  Ethan Connery             =  -1.62      184  |   -0.12 1794 |   -1.50 3012 |  -12.12 2666 |  William & Mary
2727  Chuck Hare                =  -1.62      161  |   -0.69 2409 |   -0.92 2621 |  -15.67 2855 |  Holy Cross
2728  Niko Abusara              =  -1.62      137  |   -0.30 1998 |   -1.33 2912 |  -10.98 2581 |  Dartmouth
2729  Oliver Sassella           =  -1.62       79  |   -1.24 2834 |   -0.38 2091 |  -15.27 2835 |  Iona
2730  Elton Smith               =  -1.62       79  |   -0.42 2148 |   -1.21 2848 |  -16.99 2926 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Tycen McDaniels           =  -1.62      172  |   -0.81 2507 |   -0.81 2526 |   -7.28 2257 |  UT Arlington
2732  Chris Lockett Jr.         =  -1.62      324  |   -0.17 1858 |   -1.45 2983 |   -7.06 2239 |  Jacksonville St.
2733  Danny Young               =  -1.63      201  |   -1.50 2996 |   -0.13 1809 |   -9.60 2464 |  New Haven
2734  Ziyade Ndancky            =  -1.63      210  |   -0.65 2368 |   -0.98 2672 |  -18.12 2971 |  ULM
2735  Tuscan Onuoha             =  -1.63       92  |   -1.34 2911 |   -0.29 1986 |  -26.16 3161 |  Florida A&M
2736  Jalyn Patterson           =  -1.63      277  |   -1.75 3092 |   +0.12 1497 |   -8.37 2355 |  USC Upstate
2737  Carl Parrish              =  -1.64      294  |   +0.06 1583 |   -1.70 3090 |  -11.43 2613 |  Presbyterian
2738  Latif Diouf               =  -1.64      188  |   -0.30 2003 |   -1.34 2917 |   -7.11 2244 |  Kent St.
2739  Sidi Gueye                =  -1.64      131  |   +0.29 1333 |   -1.93 3159 |   -4.08 1983 |  Santa Clara
2740  Villiam Garcia Adsten     =  -1.64      152  |   -2.08 3167 |   +0.44 1111 |  -13.38 2747 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Yesan Warren              =  -1.64      118  |   -1.09 2728 |   -0.55 2275 |  -15.22 2833 |  Southern Ind.
2742  Davis Bynum               =  -1.64      133  |   -1.14 2774 |   -0.50 2225 |  -23.81 3120 |  Prairie View
2743  Damien King               =  -1.64      177  |   -1.46 2967 |   -0.19 1879 |  -15.63 2853 |  Le Moyne
2744  Edir Ortiz                =  -1.65      189  |   -0.36 2079 |   -1.29 2899 |   -9.56 2461 |  Purdue Fort Wayne
2745  Jalen StClair             =  -1.65      123  |   -1.11 2749 |   -0.54 2267 |   -9.76 2479 |  Delaware St.
2746  Chris Tshibola            =  -1.66      221  |   -1.59 3035 |   -0.06 1724 |   -4.91 2049 |  Lehigh
2747  Jael Martin               =  -1.66      201  |   -0.65 2369 |   -1.01 2688 |   -8.84 2402 |  CSUN
2748  Kayden Fish               =  -1.66      102  |   -0.41 2140 |   -1.25 2877 |  -11.48 2619 |  Belmont
2749  ArDarius Grayson          =  -1.66      248  |   +0.10 1546 |   -1.76 3112 |  -13.55 2759 |  Weber St.
2750  Christian Matos           =  -1.66      125  |   -0.29 1995 |   -1.37 2938 |   -8.12 2340 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Mazi Mosley               =  -1.66      299  |   -1.07 2714 |   -0.59 2324 |   -1.41 1707 |  LMU (CA)
2752  Jordan Mathews            =  -1.66      143  |   -1.02 2674 |   -0.64 2375 |  -13.97 2785 |  Saint Peter's
2753  Landren Blocker           =  -1.67      125  |   -0.77 2469 |   -0.90 2598 |  -22.59 3094 |  Southeast Mo. St.
2754  Christian Barnes          =  -1.67       95  |   -1.15 2778 |   -0.52 2248 |  -16.42 2896 |  South Carolina St.
2755  De'Undrae Perteete        =  -1.67      130  |   -1.64 3055 |   -0.03 1669 |  -11.81 2646 |  UC Riverside
2756  TRE.BLASSINGAME           =  -1.67      167  |   -1.01 2670 |   -0.66 2384 |  -11.47 2616 |  William & Mary
2757  Damone King               =  -1.68      180  |   -0.85 2541 |   -0.83 2540 |  -14.17 2794 |  Eastern Ky.
2758  PJ Farmer                 =  -1.69      171  |   +0.31 1307 |   -2.00 3170 |  -16.17 2885 |  Southeast Mo. St.
2759  Bobby Cannon              =  -1.69      155  |   -1.32 2892 |   -0.37 2076 |  -27.70 3183 |  Alcorn
2760  Camaren Sparrow           =  -1.69      255  |   -1.83 3123 |   +0.15 1465 |  -17.89 2965 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Caleb Cameron             =  -1.69      292  |   -0.62 2349 |   -1.07 2744 |  -23.70 3118 |  Mississippi Val.
2762  Jah'Likai King            =  -1.69      259  |   -0.07 1726 |   -1.62 3056 |   -8.79 2398 |  Little Rock
2763  Treyvon Maddox            =  -1.69      109  |   -0.98 2636 |   -0.71 2431 |   -5.97 2148 |  UNCW
2764  Alfredo Addesa            =  -1.69       86  |   -0.72 2436 |   -0.97 2661 |  -15.09 2829 |  Lehigh
2765  Timeo Pons                =  -1.70      167  |   -0.04 1690 |   -1.66 3075 |  -10.92 2576 |  Abilene Christian
2766  Josh Dixon                =  -1.70      176  |   -0.08 1739 |   -1.62 3058 |   -7.54 2287 |  Ga. Southern
2767  Josh Holloway             =  -1.70      117  |   -0.71 2423 |   -0.99 2675 |  -11.14 2601 |  Memphis
2768  EJ McQuillan              =  -1.70       79  |   -1.35 2916 |   -0.35 2062 |  -15.10 2830 |  Indiana St.
2769  Carson Smith              =  -1.70      109  |   +0.09 1562 |   -1.79 3117 |  -17.35 2943 |  North Dakota St.
2770  CJ Geathers               =  -1.71      130  |   +1.02  680 |   -2.72 3236 |   -3.70 1944 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Tom Beattie               =  -1.71      183  |   -0.04 1695 |   -1.66 3079 |   -9.80 2487 |  UC San Diego
2772  Wyatt Nausadis            =  -1.71      215  |   -1.26 2850 |   -0.45 2166 |   -9.88 2500 |  American
2773  Miles Rose                =  -1.71      155  |   +0.60 1038 |   -2.30 3213 |   -9.07 2422 |  UAlbany
2774  Chase Rawlins             =  -1.71      203  |   -0.96 2621 |   -0.75 2472 |   -4.62 2026 |  UC Davis
2775  Amont'e Allen-Johnson     =  -1.71      282  |   -0.47 2202 |   -1.24 2872 |   -8.51 2371 |  USC Upstate
2776  Ibrahim Olajuwon          =  -1.71       75  |   -1.13 2761 |   -0.59 2320 |  -32.39 3219 |  Southern U.
2777  Zion Walker               =  -1.72       76  |   -0.57 2303 |   -1.14 2798 |  -20.20 3028 |  Radford
2778  Dylan Warlick             =  -1.72      325  |   -0.53 2253 |   -1.19 2830 |  -13.01 2724 |  Weber St.
2779  Phillip Tillman           =  -1.72      304  |   -1.30 2885 |   -0.42 2128 |  -17.87 2963 |  ULM
2780  Riley Fox                 =  -1.72      294  |   -1.15 2776 |   -0.58 2310 |   -8.40 2359 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Bradley Ballinger         =  -1.73       85  |   -0.26 1964 |   -1.47 2991 |  -16.61 2908 |  New Haven
2782  Jayden Williams           =  -1.73      322  |   -1.56 3015 |   -0.17 1857 |  -13.41 2749 |  Bucknell
2783  Ryan Williams             =  -1.73       99  |   -0.37 2092 |   -1.36 2931 |  -17.60 2951 |  Northeastern
2784  Nas Hart                  =  -1.73      205  |   -1.59 3031 |   -0.14 1831 |   -8.60 2384 |  Quinnipiac
2785  Wilguens Junior Exacte    =  -1.73      273  |   -0.90 2572 |   -0.83 2549 |   -9.87 2496 |  Mount St. Mary's
2786  Khalon Hudson             =  -1.73       93  |   -0.52 2246 |   -1.21 2853 |  -20.62 3042 |  Presbyterian
2787  Omer Suljanovic           =  -1.73      109  |   -0.16 1836 |   -1.58 3039 |   -6.97 2230 |  UC Davis
2788  Omer Hamama               =  -1.74      124  |   -0.44 2178 |   -1.29 2900 |  -17.03 2929 |  Eastern Ky.
2789  Or Ashkenazi              =  -1.74       79  |   -0.26 1970 |   -1.47 2995 |  -26.73 3170 |  Lipscomb
2790  Adrian Petkovic           =  -1.74       95  |   -0.94 2605 |   -0.80 2518 |  -11.86 2648 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Antoine Shannon           =  -1.74      128  |   -1.45 2959 |   -0.30 2000 |  -15.63 2854 |  Grambling
2792  Sean Morgan               =  -1.75      114  |   -0.54 2264 |   -1.21 2851 |  -27.51 3180 |  Stetson
2793  John Awoke                =  -1.75      156  |   -0.09 1760 |   -1.65 3073 |  -11.29 2607 |  Morgan St.
2794  Caleb Crawford            =  -1.75      181  |   -0.36 2088 |   -1.38 2951 |  -10.42 2539 |  Maine
2795  Gianni Cobb               =  -1.75      249  |   -1.75 3095 |   +0.00 1629 |   -9.82 2490 |  SIUE
2796  Je'kel Cotton             =  -1.75      111  |   +0.14 1491 |   -1.89 3145 |  -20.83 3048 |  Detroit Mercy
2797  Xinyi Li                  =  -1.75      105  |   -0.72 2430 |   -1.04 2716 |  -22.86 3104 |  LIU
2798  Spence Sims               =  -1.76      298  |   +0.23 1395 |   -1.98 3168 |   -8.07 2337 |  Winthrop
2799  Max Gaspa                 =  -1.76      204  |   -1.44 2956 |   -0.32 2030 |   -8.47 2365 |  Bradley
2800  Rajan Roberts             =  -1.76      124  |   -0.57 2294 |   -1.19 2839 |   -6.23 2175 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Dan Civello               =  -1.76      111  |   -0.67 2386 |   -1.10 2765 |  -13.34 2742 |  Dartmouth
2802  Martins Kilups            =  -1.76      113  |   -0.17 1856 |   -1.59 3047 |  -16.88 2920 |  Oral Roberts
2803  Mason Abittan             =  -1.77      273  |   -0.35 2065 |   -1.42 2971 |  -12.22 2671 |  Weber St.
2804  Marcus Hall               =  -1.77      349  |   -0.01 1661 |   -1.75 3109 |   -7.37 2270 |  Green Bay
2805  Nick Richart              =  -1.77      128  |   -0.68 2400 |   -1.09 2759 |   -9.69 2472 |  California Baptist
2806  Tyler Jones               =  -1.77      336  |   -1.83 3120 |   +0.06 1570 |   -6.78 2213 |  UAlbany
2807  Clarence Payia            =  -1.77      106  |   -0.79 2490 |   -0.98 2673 |  -16.27 2889 |  Green Bay
2808  Tyrese Lacey              =  -1.77      155  |   -0.69 2410 |   -1.08 2754 |  -12.94 2720 |  Little Rock
2809  Atuka Bakhtadze           =  -1.77      177  |   -0.58 2306 |   -1.20 2840 |   -5.77 2129 |  Kansas City
2810  Brady Kennison            =  -1.78       80  |   -0.59 2317 |   -1.19 2832 |  -17.76 2957 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Tyler Ringgold            =  -1.78      280  |   +0.04 1606 |   -1.82 3123 |   -4.31 2003 |  Tulane
2812  JJ Kelly                  =  -1.78      248  |   -0.98 2643 |   -0.80 2516 |   -9.00 2416 |  UTSA
2813  JaJuan Nicholls           =  -1.79      203  |   -1.48 2980 |   -0.31 2014 |  -15.42 2847 |  Southern Utah
2814  Josh Ibukunoluwa          =  -1.79      119  |   -2.10 3170 |   +0.31 1266 |  -13.94 2779 |  Bradley
2815  Ryan Pettis               =  -1.79      134  |   -1.59 3034 |   -0.20 1890 |  -27.60 3181 |  Wagner
2816  Ayomi Odetoyinbo          =  -1.79       85  |   -1.74 3084 |   -0.06 1710 |  -18.88 2998 |  Colgate
2817  Will Gerdes               =  -1.80      107  |   -0.82 2516 |   -0.97 2664 |  -17.58 2950 |  UNI
2818  Levi Beckwith             =  -1.80      159  |   -1.14 2772 |   -0.66 2386 |  -24.62 3136 |  UMES
2819  Ky Pernell                =  -1.81      105  |   -0.05 1708 |   -1.75 3107 |   -0.44 1597 |  Texas St.
2820  Leandro Gysel             =  -1.81      226  |   -1.61 3037 |   -0.20 1892 |  -13.97 2784 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Oswin Erhunmwunse         =  -1.81      124  |   -0.99 2652 |   -0.82 2533 |   -4.45 2016 |  Creighton
2822  Greg Grays Jr.            =  -1.81      119  |   -0.86 2548 |   -0.95 2641 |  -21.18 3054 |  Detroit Mercy
2823  Cameron Johnson           =  -1.81      263  |   -1.98 3153 |   +0.17 1439 |  -13.52 2758 |  Mercyhurst
2824  Dylan Anderson            =  -1.81       99  |   -1.07 2715 |   -0.74 2461 |  -22.44 3090 |  Northern Ariz.
2825  KyeRon Lindsay-Martin     =  -1.81      113  |   +0.13 1505 |   -1.94 3163 |  -10.65 2551 |  UAB
2826  Ja'Corey Robinson         =  -1.82      194  |   -1.99 3156 |   +0.18 1426 |  -10.97 2580 |  Radford
2827  Joel Cwik                 =  -1.82      129  |   -1.32 2898 |   -0.49 2219 |  -18.49 2984 |  Winthrop
2828  Jayden Joseph             =  -1.82      153  |   -1.28 2872 |   -0.54 2262 |  -21.64 3071 |  Florida A&M
2829  Steele Venters            =  -1.82      222  |   -0.25 1949 |   -1.57 3037 |   -0.58 1613 |  Washington
2830  Shay Stephens             =  -1.82      197  |   -0.64 2365 |   -1.18 2823 |  -13.37 2746 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Jordan Wright             =  -1.82       96  |   -1.77 3105 |   -0.05 1697 |  -12.40 2683 |  Eastern Mich.
2832  Mark Lavrenov             =  -1.82      229  |   -1.64 3051 |   -0.18 1874 |  -11.71 2638 |  New Mexico St.
2833  Cornelius Robinson Jr.    =  -1.82      173  |   -1.27 2859 |   -0.55 2278 |  -18.26 2975 |  Hampton
2834  Jaxon Olvera              =  -1.82      239  |   -0.48 2223 |   -1.34 2918 |   -8.50 2369 |  Portland
2835  KJ Tenner                 =  -1.83      313  |   -1.00 2659 |   -0.83 2537 |   -7.04 2237 |  UTSA
2836  Qadir Martin              =  -1.83      159  |   -0.49 2228 |   -1.34 2921 |   -8.55 2378 |  Fairfield
2837  Ryan Archey               =  -1.83      141  |   -0.84 2531 |   -0.99 2678 |  -16.22 2887 |  N.C. Central
2838  Sebastian Hartmann        =  -1.84      220  |   -0.86 2543 |   -0.98 2669 |   -5.35 2092 |  Kansas City
2839  Collin Tanner             =  -1.84       92  |   -1.15 2779 |   -0.69 2414 |  -11.80 2644 |  Richmond
2840  Azmar Abdullah            =  -1.84      286  |   -0.90 2573 |   -0.95 2640 |   -4.59 2023 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Leon Horner               =  -1.84      246  |   +0.51 1120 |   -2.35 3219 |   -8.08 2339 |  Jacksonville St.
2842  Alex Chaikin              =  -1.84      153  |   +0.89  789 |   -2.73 3237 |  -12.70 2705 |  UC San Diego
2843  Cayden Ward               =  -1.85      154  |   -0.70 2416 |   -1.15 2806 |  -16.92 2922 |  Cal Poly
2844  D'Aundre Samuels          =  -1.85      188  |   -0.49 2226 |   -1.36 2934 |   -5.12 2070 |  Houston Christian
2845  Delang Muon               =  -1.85      202  |   -0.96 2622 |   -0.89 2590 |   -1.75 1758 |  Arkansas St.
2846  Matar Diop                =  -1.86       77  |   -1.13 2764 |   -0.72 2442 |  -27.90 3184 |  Lindenwood
2847  Wyatt Triestman           =  -1.86      147  |   -1.76 3101 |   -0.09 1766 |  -13.30 2739 |  Maine
2848  Ezenwa Nwakamma           =  -1.86      137  |   -0.62 2350 |   -1.24 2869 |  -17.15 2932 |  LSU New Orleans
2849  Halon Rawlins             =  -1.86      215  |   -1.48 2982 |   -0.38 2084 |   -5.23 2081 |  Fairfield
2850  Seth Brown                =  -1.86      215  |   -1.39 2940 |   -0.47 2190 |  -16.49 2900 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Ben Eisendrath            =  -1.86      260  |   -1.12 2756 |   -0.74 2459 |  -11.54 2624 |  Harvard
2852  James Evans Jr.           =  -1.86       92  |   -1.74 3085 |   -0.12 1804 |  -16.49 2899 |  UC Riverside
2853  Ja'Caiden Cone            =  -1.86       82  |   -0.77 2473 |   -1.09 2761 |  -17.66 2952 |  South Carolina St.
2854  Reece Hagy                =  -1.87       88  |   -1.11 2743 |   -0.76 2473 |  -15.57 2852 |  IU Indy
2855  Keon Mitchell             =  -1.87      145  |   -1.26 2855 |   -0.61 2344 |  -21.86 3077 |  Norfolk St.
2856  Darius Lopes              =  -1.87      279  |   -1.56 3019 |   -0.31 2015 |   -9.77 2481 |  Maine
2857  Caleb McAbee              =  -1.88       88  |   -1.25 2839 |   -0.63 2366 |  -18.22 2973 |  Campbell
2858  Aaron Bliss               =  -1.88      107  |   -0.40 2131 |   -1.48 3001 |  -21.19 3055 |  Utah Tech
2859  Hunter Caldwell           =  -1.88      201  |   -0.53 2254 |   -1.35 2928 |  -13.36 2745 |  Northern Colo.
2860  Tafara Gapare             =  -1.89      241  |   -2.01 3159 |   +0.12 1489 |  -18.45 2982 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Kobe Butler               =  -1.89       81  |   -0.78 2482 |   -1.11 2774 |  -29.58 3199 |  Jackson St.
2862  Jacob Wassler             =  -1.89      244  |   -0.11 1785 |   -1.78 3115 |  -11.79 2641 |  Bellarmine
2863  Ollie Engen               =  -1.89      394  |   -1.30 2882 |   -0.60 2334 |   -6.20 2171 |  UAlbany
2864  Max Frazier               =  -1.90      259  |   -1.76 3096 |   -0.14 1826 |  -16.51 2904 |  Hampton
2865  Ryan Bewley               =  -1.90      144  |   -1.28 2870 |   -0.62 2357 |  -19.96 3021 |  LIU
2866  Julius Gizzi              =  -1.90      161  |   -0.25 1955 |   -1.65 3074 |  -15.81 2861 |  Bellarmine
2867  Kaden Brown               =  -1.90      247  |   -2.29 3199 |   +0.38 1180 |  -11.66 2633 |  Southern Ind.
2868  Connor Dick               =  -1.91       99  |   -1.54 3011 |   -0.38 2081 |  -22.73 3099 |  Montana
2869  Anthony Igiede            =  -1.92      325  |   +0.03 1623 |   -1.94 3164 |   -7.60 2294 |  Southern Miss.
2870  Isaiah Coleman            =  -1.92      187  |   +0.17 1459 |   -2.10 3183 |   -9.41 2447 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Jamai Felt                =  -1.92      111  |   -1.39 2936 |   -0.54 2263 |  -16.11 2877 |  Little Rock
2872  Andrew Nagy               =  -1.93      240  |   -0.16 1842 |   -1.76 3113 |  -11.95 2653 |  North Dakota St.
2873  Dionte Neal               =  -1.93      246  |   -0.64 2363 |   -1.29 2897 |   -9.08 2423 |  UNC Greensboro
2874  Darius Livingston         =  -1.93      321  |   -1.81 3115 |   -0.12 1796 |  -14.83 2817 |  Robert Morris
2875  Magnus Entenmann          =  -1.93      196  |   -0.39 2116 |   -1.54 3026 |  -24.59 3134 |  Stetson
2876  Cam Estevez               =  -1.95      214  |   -1.77 3103 |   -0.18 1876 |  -27.14 3177 |  Wagner
2877  Marquintez Dixon          =  -1.95      125  |   -1.46 2968 |   -0.50 2228 |  -24.22 3129 |  Alabama St.
2878  Andrej Shoshkikj          =  -1.96      184  |   -0.76 2466 |   -1.19 2834 |   +0.66 1493 |  South Fla.
2879  Aleksa Ristic             =  -1.96      142  |   -0.79 2493 |   -1.16 2815 |  -11.63 2630 |  Belmont
2880  Assane Mbaye              =  -1.96      123  |   -1.71 3078 |   -0.24 1943 |  -25.05 3141 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  John Roland               =  -1.96       97  |   -0.76 2462 |   -1.20 2845 |  -20.72 3045 |  William & Mary
2882  Jeromy Davis              =  -1.97      200  |   -0.57 2301 |   -1.39 2960 |   -7.96 2327 |  Ga. Southern
2883  Trey Simpson              =  -1.97      134  |   -1.61 3041 |   -0.36 2065 |   -9.84 2492 |  Kennesaw St.
2884  Kevin Stubblefield Jr     =  -1.97      171  |   -1.75 3093 |   -0.22 1906 |  -11.24 2606 |  Missouri St.
2885  Darrae Goodwin            =  -1.97      313  |   -1.45 2966 |   -0.52 2250 |  -16.48 2898 |  UIW
2886  Isaac Palmer              =  -1.98       82  |   -1.07 2717 |   -0.90 2596 |  -25.26 3143 |  Idaho St.
2887  DaJohn Craig              =  -1.98      125  |   -1.27 2857 |   -0.71 2428 |  -15.40 2846 |  Coastal Carolina
2888  Jon Carroll               =  -1.98      240  |   -0.89 2570 |   -1.08 2755 |   -6.12 2165 |  Drake
2889  Keziah Ekissi             =  -1.98      213  |   -0.86 2545 |   -1.12 2786 |   -8.37 2354 |  CSUN
2890  Dywane Chess              =  -1.98      263  |   -0.92 2596 |   -1.06 2727 |   -6.86 2221 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Jaylen Wharton            =  -1.99      120  |   -0.94 2607 |   -1.04 2721 |  -28.45 3190 |  Prairie View
2892  Luke Soden                =  -1.99      272  |   +0.01 1637 |   -2.00 3172 |  -13.86 2771 |  Bucknell
2893  Jalen Griffith            =  -1.99      160  |   -1.19 2808 |   -0.80 2508 |  -19.75 3013 |  Eastern Wash.
2894  Brett Wright              =  -2.00      166  |   -0.17 1859 |   -1.82 3122 |  -11.91 2651 |  Long Beach St.
2895  Bobby Gardner             =  -2.00      270  |   -1.25 2838 |   -0.75 2471 |  -21.45 3061 |  UMES
2896  Meechie White             =  -2.00      136  |   -1.06 2703 |   -0.94 2637 |   -9.41 2448 |  Indiana St.
2897  Logan Threatt             =  -2.01      124  |   -1.36 2919 |   -0.65 2381 |  -16.42 2895 |  Denver
2898  Xander Wedlow             =  -2.01      103  |   -1.51 3000 |   -0.50 2233 |  -25.69 3152 |  Texas Southern
2899  Xavier Abreu              =  -2.01      182  |   -0.15 1829 |   -1.86 3137 |   -6.88 2225 |  Col. of Charleston
2900  Coen Collier              =  -2.02      154  |   -1.87 3132 |   -0.15 1838 |  -12.48 2693 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Jaylen Cross              =  -2.02      266  |   -0.95 2617 |   -1.06 2733 |   -9.61 2465 |  Coastal Carolina
2902  KJ Greene                 =  -2.02      333  |   -0.36 2075 |   -1.66 3080 |   -3.67 1939 |  Tulane
2903  Miles Webb                =  -2.02      230  |   -0.88 2558 |   -1.15 2802 |  -10.66 2554 |  USC Upstate
2904  Kaleb Myers               =  -2.03       83  |   -1.60 3036 |   -0.42 2131 |  -23.02 3108 |  New Hampshire
2905  Cole Edelen               =  -2.03      125  |   -1.85 3127 |   -0.18 1869 |   -7.00 2235 |  Fairfield
2906  Justin McCarter           =  -2.03      147  |   -0.54 2266 |   -1.50 3011 |  -17.00 2927 |  Eastern Ky.
2907  Maleek Arington           =  -2.04      162  |   -0.98 2642 |   -1.06 2728 |   +0.06 1547 |  Seattle U
2908  Eltramon Smith            =  -2.04      361  |   -0.48 2222 |   -1.55 3033 |   -4.91 2048 |  Ga. Southern
2909  Elijah Crispin            =  -2.04      121  |   -2.12 3176 |   +0.08 1538 |  -20.62 3041 |  Bryant
2910  Cade Orness               =  -2.04      133  |   -1.76 3099 |   -0.28 1971 |  -15.36 2840 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Quaran McPherson          =  -2.05      182  |   -1.27 2858 |   -0.78 2498 |  -18.91 2999 |  ULM
2912  Nasir Washington          =  -2.05       90  |   -1.17 2791 |   -0.88 2581 |  -30.30 3205 |  Rider
2913  Deandre Jones             =  -2.05      147  |   -1.58 3026 |   -0.47 2197 |  -18.60 2992 |  Cleveland St.
2914  Guzman Vasilic            =  -2.05      196  |   -0.25 1946 |   -1.81 3120 |  -15.97 2869 |  Cal Poly
2915  Yoro Diallo               =  -2.05       79  |   -1.59 3033 |   -0.46 2188 |  -11.64 2632 |  Notre Dame
2916  Keith Richard             =  -2.05      260  |   -1.48 2979 |   -0.57 2308 |   -9.70 2473 |  Morgan St.
2917  Zine Eddine Bedri         =  -2.05      135  |   -0.35 2069 |   -1.70 3093 |   -6.75 2209 |  San Jose St.
2918  Trey Perry                =  -2.06      287  |   -1.63 3050 |   -0.43 2137 |  -10.33 2535 |  Coastal Carolina
2919  Rayzhon Bergersen         =  -2.06      143  |   -1.50 2997 |   -0.56 2283 |   -2.85 1863 |  Boise St.
2920  Jamil Miller              =  -2.06      279  |   -1.40 2945 |   -0.66 2387 |  -16.32 2892 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Kevin McCarthy            =  -2.07      161  |   -0.72 2429 |   -1.36 2929 |  -15.08 2827 |  Army West Point
2922  Max Ortega                =  -2.08       85  |   -1.40 2943 |   -0.67 2404 |  -26.94 3173 |  Loyola Maryland
2923  Truman Byrne              =  -2.08      191  |   -0.55 2282 |   -1.52 3020 |  -18.31 2976 |  Lipscomb
2924  Maxime Carrio             =  -2.08       91  |   -1.28 2871 |   -0.80 2506 |  -21.48 3062 |  East Texas A&M
2925  Rocco Lamuno              =  -2.08      321  |   -1.26 2854 |   -0.82 2530 |  -13.73 2768 |  Bucknell
2926  Caleb Middleton           =  -2.08      145  |   -0.16 1839 |   -1.92 3154 |  -15.27 2836 |  Coastal Carolina
2927  Angel Montas Jr.          =  -2.09      249  |   -0.61 2337 |   -1.48 3002 |   -8.85 2404 |  Toledo
2928  Dyllan Thompson           =  -2.09      137  |   +0.12 1518 |   -2.21 3202 |  -18.46 2983 |  Weber St.
2929  Christian Winborne        =  -2.09      199  |   -0.72 2427 |   -1.38 2944 |  -12.44 2688 |  Nicholls
2930  Chris Arias               =  -2.09      251  |   -0.38 2106 |   -1.71 3096 |  -10.20 2522 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Sean Blake                =  -2.10      251  |   -2.12 3174 |   +0.02 1610 |  -10.98 2582 |  Ball St.
2932  Jamie Phillips Jr.        =  -2.10      280  |   +0.40 1213 |   -2.50 3225 |  -15.01 2823 |  Jacksonville
2933  Jalen Carruth             =  -2.10       87  |   +0.02 1628 |   -2.12 3187 |  -17.34 2941 |  Alabama A&M
2934  Deshawn Jean-Charles      =  -2.10      156  |   -1.11 2745 |   -0.99 2674 |  -19.54 3009 |  LIU
2935  Jahni Summers             =  -2.10      276  |   -1.09 2730 |   -1.01 2684 |   -6.48 2194 |  South Dakota
2936  Alfred Worrell Jr.        =  -2.10      295  |   -1.18 2803 |   -0.92 2615 |  -10.32 2534 |  Morgan St.
2937  Miles Newton              =  -2.10       85  |   -1.37 2923 |   -0.74 2456 |  -15.03 2824 |  Northeastern
2938  Emil Skytta               =  -2.11      141  |   -1.84 3126 |   -0.27 1965 |  -12.99 2722 |  Portland St.
2939  Devin Booker              =  -2.12      223  |   -0.91 2583 |   -1.21 2849 |   -9.22 2432 |  La Salle
2940  Josh Baldwin              =  -2.12      181  |   -0.50 2233 |   -1.62 3054 |  -14.37 2802 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Adam Boyd                 =  -2.12      183  |   -1.18 2805 |   -0.93 2630 |   -8.39 2357 |  Louisiana Tech
2942  Abdullah Amzil            =  -2.13      140  |   -1.62 3047 |   -0.50 2235 |  -20.59 3040 |  Loyola Maryland
2943  Roderick Williams Jr      =  -2.13      123  |   -0.78 2483 |   -1.34 2920 |  -11.97 2655 |  South Alabama
2944  Christian Thompson        =  -2.13       76  |   -1.89 3138 |   -0.24 1936 |  -20.53 3036 |  Missouri St.
2945  Kieran Mullen             =  -2.14      130  |   -1.91 3144 |   -0.23 1926 |   -8.30 2351 |  Fla. Atlantic
2946  Jaiden Feroah             =  -2.14      286  |   -1.34 2907 |   -0.80 2510 |  -15.78 2859 |  Southern Utah
2947  Andrej Acimovic           =  -2.14      162  |   -0.77 2468 |   -1.38 2942 |  -12.58 2698 |  Missouri St.
2948  Daquan Davis              =  -2.15      378  |   -1.49 2983 |   -0.66 2388 |  -14.62 2811 |  LIU
2949  Sublime Gbiegba           =  -2.15      155  |   -0.22 1912 |   -1.94 3161 |  -16.09 2874 |  Vermont
2950  Luke Jungers              =  -2.16      203  |   -1.47 2977 |   -0.68 2410 |   -8.28 2350 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Khayri Dunn               =  -2.16      171  |   -0.06 1717 |   -2.09 3182 |  -15.38 2843 |  UNC Asheville
2952  Elijah Hernandez          =  -2.16       94  |   -1.18 2802 |   -0.97 2665 |  -47.44 3250 |  Ark.-Pine Bluff
2953  Jasteven Walker           =  -2.16       95  |   -1.04 2685 |   -1.12 2790 |  -29.72 3201 |  Alabama St.
2954  Eddie Placer              =  -2.16      190  |   -0.81 2509 |   -1.35 2922 |  -13.63 2765 |  North Florida
2955  Fazl Oshodi               =  -2.18      162  |   -1.16 2786 |   -1.02 2695 |   -6.64 2202 |  Marshall
2956  Justin Jones              =  -2.18      213  |   -2.12 3175 |   -0.06 1728 |  -19.73 3012 |  Norfolk St.
2957  Mike Williams             =  -2.18      279  |   -2.17 3182 |   -0.01 1651 |  -23.51 3115 |  Jackson St.
2958  Olavi Suutela             =  -2.19      112  |   -0.60 2326 |   -1.59 3044 |  -15.37 2841 |  UC San Diego
2959  Yanis Ndjonga             =  -2.20      235  |   -1.10 2734 |   -1.10 2764 |  -13.34 2743 |  Southeastern La.
2960  Tayeshawn Cunningham-Pemb =  -2.20      220  |   -1.24 2829 |   -0.96 2657 |  -10.43 2540 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Josiah Dunham             =  -2.21      177  |   -1.35 2913 |   -0.86 2567 |  -16.73 2915 |  Southern Ind.
2962  Kyrell Shaw               =  -2.21      105  |   -0.88 2565 |   -1.32 2911 |  -22.43 3089 |  Morehead St.
2963  Jayden Mott               =  -2.21      145  |   -1.50 2991 |   -0.71 2427 |  -15.52 2849 |  Central Conn. St.
2964  Kameron Tinsley           =  -2.21      267  |   -0.53 2251 |   -1.68 3087 |   -5.32 2088 |  IU Indy
2965  Ty Bevins                 =  -2.21      303  |   -0.24 1942 |   -1.97 3167 |  -17.73 2954 |  Rider
2966  Alan Gballou              =  -2.22       77  |   -1.20 2816 |   -1.01 2690 |  -28.51 3192 |  Eastern Wash.
2967  Jordan Muller             =  -2.23      297  |   -0.23 1931 |   -1.99 3169 |   -5.98 2149 |  California Baptist
2968  Kam Wylie                 =  -2.23      144  |   -1.27 2861 |   -0.95 2651 |  -23.26 3114 |  Rider
2969  John Broom                =  -2.23      274  |   +0.57 1061 |   -2.80 3243 |   -7.36 2269 |  Vermont
2970  Alex Montes               =  -2.23      104  |   -1.27 2862 |   -0.96 2654 |  -24.62 3137 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Fontaine Williams, Jr.    =  -2.23      261  |   -1.01 2667 |   -1.22 2858 |  -17.80 2959 |  Southeast Mo. St.
2972  Jacob Daniels             =  -2.23      282  |   -0.54 2270 |   -1.69 3088 |   -9.40 2446 |  Wofford
2973  Manning Shareef           =  -2.23      167  |   -1.12 2757 |   -1.11 2782 |  -16.04 2872 |  Northern Colo.
2974  Andrew Austin             =  -2.24       88  |   -1.77 3104 |   -0.47 2191 |  -32.16 3215 |  Eastern Ill.
2975  Mike Loughnane            =  -2.24      354  |   -0.78 2476 |   -1.46 2990 |   -6.54 2198 |  Northeastern
2976  Myles Parker              =  -2.24      152  |   -2.06 3164 |   -0.19 1877 |  -10.77 2560 |  Marist
2977  Anthony Breland           =  -2.24      159  |   -1.05 2693 |   -1.20 2841 |  -18.94 3000 |  Southern Utah
2978  Elijah Mitchell           =  -2.24      226  |   -1.58 3029 |   -0.66 2389 |  -23.05 3109 |  Prairie View
2979  Semaj Carter              =  -2.24      100  |   -1.34 2908 |   -0.91 2600 |  -25.60 3148 |  Montana
2980  D'Andre Harrison          =  -2.25      180  |   -1.18 2804 |   -1.07 2739 |  -20.26 3030 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Jack Sullivan             =  -2.25      241  |   -1.11 2740 |   -1.14 2797 |  -11.36 2611 |  Yale
2982  Ty Tabales                =  -2.25      180  |   -1.20 2817 |   -1.05 2723 |  -13.56 2760 |  Bryant
2983  Brady Loughlin            =  -2.25      291  |   -1.38 2929 |   -0.87 2575 |   -6.46 2189 |  Brown
2984  Sayed Sayed               =  -2.25      141  |   -2.59 3225 |   +0.34 1231 |  -24.60 3135 |  Texas Southern
2985  Brock Scholl              =  -2.26       97  |   -1.39 2938 |   -0.86 2569 |  -25.55 3147 |  Omaha
2986  Andrew Crawford           =  -2.26      209  |   -1.37 2927 |   -0.89 2588 |  -14.55 2809 |  Northern Colo.
2987  Jaylin Payne              =  -2.26       96  |   -1.26 2851 |   -1.00 2683 |  -12.85 2714 |  FIU
2988  Raysean Johnson           =  -2.26      142  |   -1.58 3025 |   -0.69 2413 |  -18.67 2993 |  FDU
2989  Khalil Williams           =  -2.26      245  |   -1.39 2937 |   -0.87 2576 |  -13.91 2776 |  Le Moyne
2990  Dani Pounds               =  -2.27      133  |   -2.16 3181 |   -0.11 1779 |  -18.49 2985 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Trevor Hennig             =  -2.27      199  |   -0.99 2656 |   -1.28 2888 |   -7.04 2238 |  ETSU
2992  Marsai Mason              =  -2.27      186  |   -2.16 3179 |   -0.12 1789 |  -15.07 2826 |  Lindenwood
2993  Campbell Blogg            =  -2.27       89  |   -2.69 3230 |   +0.42 1140 |  -24.50 3132 |  Northern Colo.
2994  Seth Hubbard              =  -2.27      258  |   -0.98 2646 |   -1.29 2901 |  -17.22 2935 |  Hampton
2995  Ken Walker                =  -2.29      129  |   -0.86 2547 |   -1.43 2974 |  -17.02 2928 |  Saint Peter's
2996  Jaden Smith               =  -2.30      145  |   -1.96 3151 |   -0.34 2045 |  -17.14 2931 |  Ball St.
2997  Christian Jones           =  -2.30      336  |   -0.97 2631 |   -1.33 2915 |   -5.24 2082 |  UMass Lowell
2998  Ty Francis                =  -2.30      271  |   -2.54 3222 |   +0.24 1348 |  -13.35 2744 |  Le Moyne
2999  Jamias Ferere             =  -2.31      154  |   +0.26 1356 |   -2.57 3229 |  -20.56 3038 |  Gardner-Webb
3000  Marko Markovic            =  -2.33       95  |   -1.89 3137 |   -0.44 2156 |  -25.66 3151 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Dante Kearse              =  -2.33      195  |   -0.20 1884 |   -2.14 3192 |  -16.56 2906 |  Queens (NC)
3002  Michael Collins           =  -2.33      127  |   -0.73 2441 |   -1.61 3050 |   -4.64 2028 |  Lamar University
3003  Tybo Bailey               =  -2.34      182  |   -1.11 2744 |   -1.22 2860 |  -15.36 2839 |  Southeastern La.
3004  Emmett Marquardt          =  -2.34      260  |   -1.57 3022 |   -0.77 2486 |  -17.26 2939 |  Eastern Wash.
3005  Jayden Moore              =  -2.34      169  |   -1.78 3107 |   -0.56 2290 |  -11.81 2645 |  North Dakota
3006  Petar Ivancic             =  -2.35      118  |   -1.74 3088 |   -0.60 2341 |  -10.15 2520 |  CSU Bakersfield
3007  Zavier Fitch              =  -2.35      145  |   -0.72 2433 |   -1.63 3062 |  -15.32 2837 |  UNC Greensboro
3008  Camden Thompson           =  -2.36      212  |   -0.72 2432 |   -1.64 3067 |  -22.60 3095 |  Oakland
3009  Xavier Spencer            =  -2.36      232  |   -1.68 3068 |   -0.68 2406 |  -13.27 2738 |  Lindenwood
3010  Aaron Davis               =  -2.36      157  |   -2.17 3184 |   -0.19 1882 |  -21.43 3059 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Terrence Hampton Jr.      =  -2.37      138  |   -1.27 2864 |   -1.10 2763 |  -26.19 3162 |  Alabama St.
3012  Pearse McGuinn            =  -2.37      106  |   -0.10 1774 |   -2.27 3207 |  -25.78 3154 |  Stonehill
3013  Keith McKnight            =  -2.38      293  |   -0.93 2597 |   -1.46 2986 |   -9.86 2495 |  Quinnipiac
3014  Titas Sargiunas           =  -2.38      283  |   -1.09 2729 |   -1.29 2894 |  -12.94 2719 |  Lipscomb
3015  Luke Kearney              =  -2.39      146  |   -0.49 2229 |   -1.90 3147 |  -16.67 2911 |  Portland St.
3016  DeAndre Craig             =  -2.39      283  |   -0.29 1997 |   -2.09 3181 |   -7.13 2247 |  Purdue Fort Wayne
3017  Saxby Sunderland          =  -2.39      195  |   -1.20 2815 |   -1.19 2831 |  -27.91 3185 |  Alcorn
3018  Jess Esso Essis           =  -2.39      213  |   -1.93 3147 |   -0.46 2186 |  -15.98 2870 |  Cal Poly
3019  Nassim Mashhour           =  -2.40      379  |   -0.11 1784 |   -2.29 3210 |  -20.02 3023 |  Oakland
3020  Aris Rodriguez            =  -2.41      177  |   -1.68 3067 |   -0.73 2448 |  -18.14 2972 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Sean Van Dorn Jr.         =  -2.42      105  |   -0.23 1936 |   -2.18 3198 |  -35.85 3232 |  Southern U.
3022  Thomas Duchamp            =  -2.42      205  |   -1.75 3091 |   -0.67 2394 |  -16.21 2886 |  East Texas A&M
3023  Tayshaun Wells            =  -2.42      176  |   -1.03 2680 |   -1.39 2955 |  -20.33 3032 |  Gardner-Webb
3024  John St. Germain III      =  -2.42      131  |   -2.23 3193 |   -0.20 1886 |  -20.56 3037 |  Holy Cross
3025  Favour Aire               =  -2.43       85  |   -1.65 3058 |   -0.78 2492 |  -34.43 3227 |  Coppin St.
3026  Jalen Calloway            =  -2.43      217  |   -0.26 1962 |   -2.17 3196 |  -23.65 3116 |  Eastern Ill.
3027  Kyle Morgan               =  -2.43      191  |   -0.92 2593 |   -1.51 3017 |  -14.84 2819 |  Winthrop
3028  Justin Hinds              =  -2.44      143  |   -0.99 2649 |   -1.45 2982 |  -10.92 2577 |  Air Force
3029  Jaden Schutt              =  -2.44      319  |   -1.37 2924 |   -1.08 2750 |   -8.01 2333 |  Kansas St.
3030  Arman Madi                =  -2.45      106  |   -1.87 3131 |   -0.58 2311 |  -22.24 3087 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  AJ Dent                   =  -2.45      280  |   -2.31 3202 |   -0.14 1821 |  -12.73 2706 |  Nicholls
3032  Kenneth Chime             =  -2.45      207  |   -0.45 2183 |   -2.00 3171 |  -16.51 2903 |  West Ga.
3033  DeAndre Williams          =  -2.45      354  |   -0.84 2533 |   -1.61 3053 |  -10.85 2568 |  Maine
3034  Kobe Edwards              =  -2.46       93  |   -0.91 2588 |   -1.54 3027 |  -18.51 2989 |  Col. of Charleston
3035  Jozohn Price              =  -2.46       99  |   -0.71 2425 |   -1.74 3105 |  -27.00 3175 |  N.C. Central
3036  Ethan Blackmon            =  -2.46       98  |   -1.65 3059 |   -0.81 2521 |  -18.33 2979 |  Louisiana Tech
3037  Justyn Fernandez          =  -2.47      210  |   -1.56 3014 |   -0.91 2606 |   -4.02 1977 |  UAB
3038  Ahmad Torrence            =  -2.47      103  |   -1.91 3145 |   -0.56 2280 |  -26.77 3171 |  Norfolk St.
3039  Augustine Ekwe            =  -2.47      334  |   -1.67 3066 |   -0.80 2504 |  -13.96 2783 |  Weber St.
3040  Ayden Carter              =  -2.48      224  |   -0.36 2087 |   -2.11 3185 |  -18.84 2997 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Nate Fouts                =  -2.48      253  |   -1.50 2992 |   -0.98 2670 |  -14.22 2797 |  Canisius
3042  Victor Ezeh               =  -2.48      199  |   -1.81 3116 |   -0.68 2407 |  -22.97 3107 |  UMES
3043  Deven Bates               =  -2.48       93  |   -1.22 2820 |   -1.27 2885 |  -18.96 3001 |  Louisiana Tech
3044  Sean Griffin              =  -2.49      120  |   -1.75 3089 |   -0.74 2458 |  -21.33 3057 |  Navy
3045  Daveyon Lydner            =  -2.49      107  |   -1.14 2769 |   -1.35 2926 |  -26.68 3168 |  Coppin St.
3046  Jovan Ristic              =  -2.49      249  |   -1.76 3098 |   -0.73 2450 |  -14.46 2805 |  UMBC
3047  Kendall Blue              =  -2.49      158  |   -0.70 2419 |   -1.79 3116 |   -9.54 2458 |  St. Thomas (MN)
3048  Alphonzo Billups III      =  -2.49      295  |   -0.82 2511 |   -1.68 3085 |   -6.46 2191 |  Longwood
3049  Royal Blue Smith          =  -2.49      122  |   -0.59 2321 |   -1.90 3148 |  -10.47 2544 |  Arkansas St.
3050  Christian Valarezo        =  -2.49      131  |   -0.47 2201 |   -2.03 3175 |  -19.26 3004 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Jackson Seastrunk         =  -2.50      116  |   -0.72 2431 |   -1.78 3114 |  -18.39 2981 |  Bradley
3052  Daniel Johnson            =  -2.50      230  |   -1.08 2719 |   -1.42 2973 |  -19.90 3018 |  Bethune-Cookman
3053  Jonas Zilinskas           =  -2.51      126  |   -0.75 2454 |   -1.76 3111 |  -14.21 2795 |  California Baptist
3054  Julien Smith              =  -2.51       93  |   -3.06 3240 |   +0.55 1006 |  -22.48 3091 |  Mount St. Mary's
3055  Jordan Pennick            =  -2.51      282  |   -1.37 2926 |   -1.15 2805 |  -10.89 2574 |  Navy
3056  Quron Elliott             =  -2.52      249  |   -0.13 1806 |   -2.39 3221 |   -9.90 2503 |  Manhattan
3057  Kelcy Phipps              =  -2.52      223  |   -1.38 2930 |   -1.14 2794 |  -13.01 2725 |  UNC Asheville
3058  Isaiah Dorceus            =  -2.53      129  |   -1.43 2951 |   -1.10 2766 |  -24.58 3133 |  Milwaukee
3059  Shelton Henton            =  -2.53      171  |   -0.96 2623 |   -1.58 3040 |  -11.47 2618 |  Lafayette
3060  J.C. Riley Jr.            =  -2.54       79  |   -0.42 2146 |   -2.12 3188 |  -31.77 3214 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Ewan Steele               =  -2.54      121  |   -2.24 3195 |   -0.30 2005 |  -25.64 3150 |  Stonehill
3062  Denver Anglin             =  -2.54      279  |   -0.88 2564 |   -1.66 3077 |   -7.93 2322 |  Merrimack
3063  Rontavious Blackshear     =  -2.55      109  |   -1.50 2995 |   -1.04 2720 |  -21.63 3070 |  Niagara
3064  Paul McMillan IV          =  -2.55      213  |   -0.95 2612 |   -1.60 3049 |  -22.82 3103 |  Alabama St.
3065  Chase Dawson              =  -2.56      281  |   -0.43 2161 |   -2.12 3191 |  -13.22 2733 |  Morehead St.
3066  Cortez Graham-Howard      =  -2.56      122  |   -1.18 2800 |   -1.38 2945 |  -26.63 3167 |  North Ala.
3067  Tyrell Bowles             =  -2.56      238  |   -2.47 3217 |   -0.09 1757 |  -17.13 2930 |  LIU
3068  Jakai Sanders             =  -2.56      209  |   -1.74 3083 |   -0.83 2538 |  -18.59 2991 |  Monmouth
3069  Hussain Williams          =  -2.56      143  |   -1.74 3086 |   -0.82 2534 |  -23.17 3110 |  Coppin St.
3070  Joshua DeCady             =  -2.56      260  |   -1.18 2794 |   -1.39 2956 |  -12.46 2691 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Jayden Kelsey             =  -2.57      168  |   -1.30 2881 |   -1.27 2886 |  -12.48 2694 |  Binghamton
3072  Jo Van Buggenhout         =  -2.57       92  |   -1.51 2999 |   -1.05 2725 |  -21.66 3072 |  Sacred Heart
3073  Papa Kounta               =  -2.57       87  |   -1.04 2688 |   -1.53 3024 |  -22.53 3093 |  UAlbany
3074  Devon Malcolm             =  -2.57      140  |   -3.13 3241 |   +0.56  986 |  -14.98 2822 |  UC Riverside
3075  Cam Amboree               =  -2.58      131  |   -0.95 2615 |   -1.63 3060 |  -32.47 3220 |  Southern U.
3076  Roman Miller              =  -2.58       77  |   -0.92 2592 |   -1.66 3078 |  -37.68 3238 |  Stetson
3077  Rocco Awad                =  -2.60      212  |   -2.64 3228 |   +0.04 1590 |  -18.84 2995 |  NJIT
3078  Dom Clay                  =  -2.60      158  |   -2.18 3185 |   -0.43 2136 |  -17.73 2955 |  Lindenwood
3079  DJ Davis                  =  -2.61      172  |   -1.12 2753 |   -1.49 3008 |  -27.19 3178 |  Jackson St.
3080  Aaron Powell              =  -2.61      198  |   -2.38 3212 |   -0.23 1923 |  -16.58 2907 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Chandler Davis            =  -2.62      149  |   -1.87 3133 |   -0.75 2465 |  -25.70 3153 |  Florida A&M
3082  Trenton Walters           =  -2.62       94  |   -1.80 3114 |   -0.83 2542 |  -26.82 3172 |  Niagara
3083  Jacoi Hutchinson          =  -2.63      280  |   -1.45 2961 |   -1.18 2825 |  -11.57 2626 |  Troy
3084  Bahsil Laster             =  -2.63      291  |   -1.52 3001 |   -1.12 2787 |  -18.05 2968 |  Norfolk St.
3085  Shaedon Simpson           =  -2.63      104  |   -1.49 2984 |   -1.15 2801 |  -21.94 3078 |  Saint Peter's
3086  Isaiah Griffin            =  -2.64      279  |   -1.49 2986 |   -1.14 2800 |  -22.19 3086 |  UMES
3087  Ibrahima Traore           =  -2.64      229  |   -2.27 3196 |   -0.36 2072 |  -12.01 2657 |  Morgan St.
3088  Victor Vanderstraeten     =  -2.64      378  |   -1.26 2849 |   -1.39 2954 |  -14.38 2803 |  NJIT
3089  Jamyron Keller            =  -2.64      170  |   -1.61 3039 |   -1.04 2713 |  -16.50 2902 |  Louisiana
3090  Chol Machot               =  -2.65      111  |   -1.76 3097 |   -0.89 2591 |   -7.99 2331 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Devon Arlington           =  -2.66      208  |   -2.11 3173 |   -0.54 2270 |  -16.93 2923 |  Stonehill
3092  Nick Jones                =  -2.66      190  |   -0.91 2586 |   -1.75 3106 |  -18.31 2978 |  LSU New Orleans
3093  Cham Okey                 =  -2.67      213  |   -1.20 2811 |   -1.47 2994 |  -16.62 2909 |  LSU New Orleans
3094  Josiah Coleman            =  -2.68      273  |   -3.36 3247 |   +0.68  851 |   -9.97 2507 |  New Hampshire
3095  Derrian Ford              =  -2.68      263  |   -0.36 2080 |   -2.32 3215 |   -8.96 2413 |  Temple
3096  Makoi Mabor Makoi         =  -2.68      224  |   -1.58 3027 |   -1.10 2771 |  -16.25 2888 |  Mercer
3097  Nigel Thomas              =  -2.70      126  |   -1.46 2969 |   -1.24 2871 |  -35.31 3230 |  Alcorn
3098  Trent Edwards             =  -2.71      284  |   -2.74 3233 |   +0.03 1599 |  -11.91 2650 |  Morgan St.
3099  Jhace Johnson             =  -2.74      196  |   -1.66 3062 |   -1.08 2746 |  -14.11 2792 |  Central Conn. St.
3100  Anthony Arrington, Jr.    =  -2.75      233  |   -1.38 2934 |   -1.37 2936 |  -13.42 2751 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Antonio Baker Jr.         =  -2.75       96  |   -0.71 2424 |   -2.04 3178 |  -37.51 3235 |  Florida A&M
3102  Braylon Jackson           =  -2.75       75  |   -1.64 3052 |   -1.11 2776 |  -28.24 3188 |  South Carolina St.
3103  Devin Dinkins             =  -2.75      100  |   -1.72 3079 |   -1.03 2709 |  -19.13 3003 |  Delaware
3104  Daniel Ntambwe            =  -2.75      163  |   -1.36 2918 |   -1.40 2962 |  -25.49 3146 |  Eastern Ill.
3105  Brendan Johnson           =  -2.75      311  |   -2.01 3158 |   -0.74 2463 |  -19.53 3008 |  Coppin St.
3106  Warren Marshall IV        =  -2.75      260  |   -1.05 2695 |   -1.71 3095 |  -21.55 3066 |  Oakland
3107  Dramane Camara            =  -2.78      194  |   -1.18 2797 |   -1.60 3048 |  -21.51 3064 |  Norfolk St.
3108  Jude Haigh                =  -2.78      141  |   -1.31 2887 |   -1.47 2993 |  -22.65 3097 |  Holy Cross
3109  Carlos Lopez              =  -2.78       76  |   -0.86 2542 |   -1.92 3157 |  -30.35 3206 |  Hofstra
3110  Aaron Hall                =  -2.79       93  |   -2.09 3168 |   -0.70 2423 |  -37.60 3236 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Geon Hutchins             =  -2.79      165  |   -1.99 3155 |   -0.80 2512 |  -16.96 2924 |  UNI
3112  Sebastien Emenalo         =  -2.81      156  |   -1.69 3073 |   -1.12 2785 |  -24.16 3128 |  Loyola Maryland
3113  JJ Starling               =  -2.81      222  |   -1.63 3048 |   -1.18 2826 |  -13.87 2773 |  Buffalo
3114  Kedrick Osby              =  -2.81      219  |   -1.75 3090 |   -1.06 2737 |  -17.89 2964 |  LSU New Orleans
3115  Jordan Lowery             =  -2.82      173  |   -1.09 2731 |   -1.72 3101 |  -20.79 3047 |  Cleveland St.
3116  Langston Reynolds         =  -2.82      254  |   -1.89 3139 |   -0.93 2628 |  -13.65 2766 |  Northern Colo.
3117  Jermaine Coleman          =  -2.82      109  |   -1.45 2962 |   -1.37 2940 |  -24.16 3127 |  Youngstown St.
3118  London Maiden             =  -2.82      215  |   -2.22 3192 |   -0.60 2337 |  -21.00 3051 |  Detroit Mercy
3119  Ta'Zir Smith              =  -2.83      249  |   -2.27 3197 |   -0.56 2289 |  -17.81 2960 |  Robert Morris
3120  Anton Safin               =  -2.83       86  |   -1.35 2915 |   -1.49 3005 |  -23.23 3113 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Tayvion Tangiora          =  -2.84       96  |   -1.65 3056 |   -1.19 2833 |  -26.56 3165 |  Morehead St.
3122  Keenan Garner             =  -2.84      276  |   -0.18 1867 |   -2.66 3234 |  -12.31 2678 |  Central Mich.
3123  Jah-Mel Bruce             =  -2.85      166  |   -1.32 2896 |   -1.53 3022 |  -19.51 3007 |  Nicholls
3124  Caden Hawkins             =  -2.86       82  |   -1.04 2687 |   -1.83 3126 |  -20.68 3044 |  Southern Ill.
3125  Jayme Mitchell Jr.        =  -2.88      153  |   -2.60 3226 |   -0.28 1978 |  -22.18 3085 |  Hampton
3126  Armari Carraway           =  -2.89      108  |   -0.97 2634 |   -1.91 3150 |  -28.13 3187 |  Chicago St.
3127  Jaden Ellis               =  -2.89      125  |   -1.42 2949 |   -1.47 2998 |  -18.51 2987 |  Army West Point
3128  Michael Wilson Jr.        =  -2.89      353  |   -1.71 3076 |   -1.18 2828 |  -13.15 2731 |  Canisius
3129  Godswill Erheriene        =  -2.90      295  |   -1.01 2665 |   -1.89 3144 |  -18.84 2996 |  UIW
3130  Tanner Cuff               =  -2.90      154  |   -1.40 2941 |   -1.50 3014 |  -10.61 2550 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Mark Butler               =  -2.91      309  |   -1.23 2824 |   -1.68 3086 |  -20.40 3033 |  Rider
3132  Tanner Vogel              =  -2.92      203  |   -0.39 2112 |   -2.53 3226 |  -28.87 3195 |  Eastern Ill.
3133  Chris Eagan               =  -2.92       80  |   -1.53 3006 |   -1.39 2957 |  -26.94 3174 |  American
3134  Willie Foster             =  -2.94      223  |   -1.53 3008 |   -1.41 2966 |  -16.12 2880 |  Northern Ky.
3135  Gideon Ekukwai            =  -2.94      153  |   -1.06 2708 |   -1.88 3141 |  -13.60 2761 |  Delaware St.
3136  Tyler Spratt              =  -2.95      258  |   -1.56 3020 |   -1.39 2953 |  -20.57 3039 |  Detroit Mercy
3137  JR Bartelus               =  -2.96      168  |   -2.48 3218 |   -0.49 2211 |  -21.45 3060 |  North Florida
3138  Ace Valentine             =  -2.97      213  |   -1.05 2692 |   -1.92 3156 |  -21.61 3069 |  Robert Morris
3139  Tai Hamilton              =  -2.97      102  |   -1.75 3094 |   -1.22 2857 |  -27.25 3179 |  Winthrop
3140  Drey Carter               =  -2.98      178  |   -0.19 1877 |   -2.78 3240 |  -22.10 3082 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  B.J. Davis-Ray            =  -2.98      300  |   -2.05 3162 |   -0.94 2634 |  -11.49 2620 |  Northern Ky.
3142  Noah Limol                =  -2.99      101  |   -1.68 3069 |   -1.31 2906 |  -24.06 3125 |  Mount St. Mary's
3143  Steven Huan               =  -3.01       81  |   -2.44 3215 |   -0.57 2294 |  -33.17 3223 |  UMBC
3144  Xavier Istomin-Monroe     =  -3.02      148  |   -0.99 2653 |   -2.03 3177 |  -28.73 3194 |  Detroit Mercy
3145  James Dyson-Merwe         =  -3.02       89  |   -1.47 2976 |   -1.55 3030 |  -24.39 3131 |  Evansville
3146  Khalil Badru              =  -3.02      182  |   -0.43 2157 |   -2.59 3231 |  -16.29 2890 |  Vermont
3147  Kaden Rickard             =  -3.04      141  |   -1.45 2960 |   -1.59 3045 |   -9.87 2498 |  Kennesaw St.
3148  Jordan Skyers             =  -3.06      310  |   -1.47 2974 |   -1.59 3043 |  -18.51 2988 |  Norfolk St.
3149  Kahlil Singleton          =  -3.06      264  |   -1.59 3032 |   -1.47 2999 |  -16.66 2910 |  LSU New Orleans
3150  Christian Richardson      =  -3.08      147  |   -1.25 2843 |   -1.83 3124 |  -38.72 3239 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Deraje Agbaosi            =  -3.08      269  |   -2.55 3223 |   -0.53 2260 |  -16.83 2917 |  Mercyhurst
3152  Cole Farrell              =  -3.08      211  |   -1.95 3150 |   -1.13 2793 |  -16.10 2876 |  Niagara
3153  Jason Kimbrough Jr.       =  -3.08      267  |   -0.77 2475 |   -2.31 3214 |  -23.21 3112 |  Texas Southern
3154  Tymias Williams           =  -3.09      313  |   -1.65 3061 |   -1.43 2977 |  -26.21 3163 |  Mississippi Val.
3155  Jacen Holloway            =  -3.10      312  |   -2.50 3220 |   -0.60 2327 |   -8.96 2414 |  Army West Point
3156  Sadiku Ibine Ayo          =  -3.11      164  |   -1.37 2928 |   -1.74 3104 |  -14.91 2821 |  Iona
3157  Teon Tindal               =  -3.13      116  |   -1.29 2880 |   -1.83 3129 |  -22.12 3083 |  South Carolina St.
3158  Matt Anglo                =  -3.14      132  |   -1.01 2669 |   -2.12 3190 |  -34.29 3226 |  Mississippi Val.
3159  Justin Page               =  -3.14      167  |   -0.66 2382 |   -2.48 3224 |  -32.19 3217 |  Southern U.
3160  Geoff Sprouse             =  -3.16      294  |   -1.89 3141 |   -1.26 2883 |  -15.96 2868 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Devin Ceaser              =  -3.17      209  |   -2.72 3231 |   -0.45 2164 |  -17.23 2936 |  UMBC
3162  Khalil Farmer             =  -3.17      330  |   -1.25 2845 |   -1.92 3152 |  -19.98 3022 |  Rider
3163  Rob Diaz III              =  -3.19      292  |   -1.17 2789 |   -2.03 3176 |  -13.34 2741 |  North Dakota St.
3164  Kehlin Farooq             =  -3.20      231  |   -0.40 2124 |   -2.80 3244 |  -25.39 3145 |  Texas Southern
3165  Ben Kalonji               =  -3.20      192  |   -2.38 3210 |   -0.83 2541 |  -21.67 3073 |  Chicago St.
3166  Zach Kraft                =  -3.21      234  |   -0.95 2618 |   -2.25 3206 |  -10.81 2564 |  North Dakota
3167  Lance Stone               =  -3.21      221  |   -1.51 2998 |   -1.70 3091 |  -22.28 3088 |  Detroit Mercy
3168  Dorian McMillian          =  -3.22      310  |   -2.93 3238 |   -0.29 1989 |  -24.06 3124 |  Jackson St.
3169  Caleb Williams            =  -3.23      226  |   -1.08 2723 |   -2.14 3194 |  -20.06 3025 |  Jacksonville
3170  Nathan Ojukwu             =  -3.24      130  |   -0.90 2580 |   -2.34 3217 |  -26.04 3158 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Gabe Pickens              =  -3.24      107  |   -1.29 2877 |   -1.95 3166 |  -26.16 3160 |  New Mexico St.
3172  Luke Mayberry             =  -3.25      138  |   -2.39 3213 |   -0.86 2568 |  -22.93 3106 |  Navy
3173  Jinwoo Kim                =  -3.26      302  |   -1.58 3030 |   -1.67 3084 |  -14.66 2814 |  Navy
3174  Vince Buzelis             =  -3.27      310  |   -1.44 2958 |   -1.83 3127 |   -9.06 2418 |  South Dakota
3175  Taj Bryant                =  -3.28      200  |   -3.30 3244 |   +0.02 1612 |  -31.27 3209 |  Wagner
3176  Mario Tatum, Jr.          =  -3.29      343  |   -1.44 2957 |   -1.84 3133 |  -15.71 2856 |  NJIT
3177  Cahmai Crosby             =  -3.29      228  |   -2.08 3166 |   -1.21 2852 |  -19.77 3015 |  Omaha
3178  Jackson Skipper           =  -3.30      157  |   -1.35 2914 |   -1.95 3165 |  -24.38 3130 |  Gardner-Webb
3179  Mike James                =  -3.30      169  |   -1.44 2953 |   -1.87 3138 |  -29.60 3200 |  Alabama St.
3180  Chas Lewless              =  -3.34      220  |   -1.88 3135 |   -1.45 2984 |  -18.05 2967 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Braylon Johnson           =  -3.36      174  |   -0.75 2457 |   -2.61 3232 |  -43.00 3246 |  Ark.-Pine Bluff
3182  Kaden Stuckey             =  -3.38      139  |   -1.33 2901 |   -2.05 3179 |  -29.03 3196 |  Le Moyne
3183  Brandon Weston            =  -3.38      192  |   -1.52 3004 |   -1.86 3136 |  -15.85 2862 |  Southern Miss.
3184  Andre Pasha               =  -3.39      266  |   -2.57 3224 |   -0.81 2522 |  -13.99 2787 |  Bryant
3185  John Kelly                =  -3.39      234  |   -2.35 3207 |   -1.04 2714 |  -20.66 3043 |  NJIT
3186  Chris Fields Jr.          =  -3.40      384  |   -0.95 2613 |   -2.45 3223 |  -21.96 3079 |  Oakland
3187  Darrion Sutton            =  -3.40      190  |   -1.11 2742 |   -2.29 3208 |  -25.31 3144 |  Southeast Mo. St.
3188  Deondrea Lindsey          =  -3.42      159  |   -2.06 3163 |   -1.36 2935 |  -21.08 3052 |  Tennessee St.
3189  Tristen Wilson            =  -3.42      307  |   -2.61 3227 |   -0.82 2529 |  -15.39 2844 |  Holy Cross
3190  Rex Stirling              =  -3.43      117  |   -1.76 3100 |   -1.67 3082 |  -33.32 3224 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Nicholas McLean           =  -3.45      177  |   -1.34 2905 |   -2.11 3186 |  -20.26 3031 |  Queens (NC)
3192  Juaquin Dixon             =  -3.45      150  |   -2.28 3198 |   -1.17 2819 |  -24.05 3123 |  West Ga.
3193  Clarence Massamba         =  -3.47      207  |   -1.58 3028 |   -1.88 3142 |  -10.05 2513 |  UC Davis
3194  Calvin Sirmans            =  -3.48      248  |   -1.25 2844 |   -2.23 3204 |  -32.59 3221 |  Alcorn
3195  Jalen Brown               =  -3.52      187  |   -2.02 3160 |   -1.50 3013 |  -21.84 3076 |  Montana
3196  Tajae Jones               =  -3.54      148  |   -2.64 3229 |   -0.89 2592 |  -37.19 3234 |  Wagner
3197  Elijah Elliott            =  -3.54      190  |   -1.62 3046 |   -1.92 3151 |  -20.12 3027 |  North Florida
3198  Davius Loury              =  -3.54      137  |   -2.35 3206 |   -1.19 2836 |  -29.82 3202 |  Chicago St.
3199  Devin Davenport           =  -3.54      119  |   -2.19 3186 |   -1.36 2930 |  -40.58 3241 |  Eastern Ill.
3200  Josh Powell               =  -3.55      148  |   -1.79 3113 |   -1.75 3108 |  -36.81 3233 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  LeBron Thomas             =  -3.56       89  |   -2.03 3161 |   -1.53 3023 |  -31.44 3212 |  Green Bay
3202  Nikk Williams             =  -3.59      175  |   -3.15 3242 |   -0.44 2157 |  -32.17 3216 |  Jackson St.
3203  Eddie Cooke III           =  -3.59      203  |   -3.51 3249 |   -0.08 1751 |  -22.51 3092 |  Robert Morris
3204  Grant Whitaker            =  -3.60      132  |   -1.03 2682 |   -2.57 3228 |  -28.30 3189 |  Bellarmine
3205  Juok Riak                 =  -3.61      131  |   -1.31 2889 |   -2.30 3211 |  -29.46 3198 |  Southern Utah
3206  Alvin Cole                =  -3.62      213  |   -2.97 3239 |   -0.66 2383 |  -28.12 3186 |  UMES
3207  Jahmari Hamilton-Brown    =  -3.69      143  |   -1.98 3152 |   -1.71 3098 |  -48.87 3252 |  Ark.-Pine Bluff
3208  James Jones               =  -3.69      194  |   -2.22 3190 |   -1.47 2997 |  -17.79 2958 |  Central Conn. St.
3209  Ries Naugle               =  -3.70      309  |   -2.21 3188 |   -1.49 3007 |  -12.43 2687 |  USC Upstate
3210  Tory James Jr.            =  -3.71      204  |   -1.79 3112 |   -1.92 3158 |  -31.27 3208 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Micah Bell                =  -3.72      188  |   -2.33 3205 |   -1.38 2952 |  -29.38 3197 |  Prairie View
3212  Aidan Richard             =  -3.74      320  |   -3.25 3243 |   -0.49 2217 |  -15.80 2860 |  Holy Cross
3213  Danny Stephens            =  -3.75      212  |   -2.38 3209 |   -1.38 2941 |  -17.34 2942 |  Western Ill.
3214  Kean Webb                 =  -3.76      160  |   -2.01 3157 |   -1.76 3110 |  -23.72 3119 |  UAlbany
3215  Flash Burton              =  -3.77      276  |   -2.32 3203 |   -1.45 2981 |  -17.70 2953 |  UMBC
3216  Braylhan Thomas           =  -3.78      177  |   -2.17 3183 |   -1.61 3052 |  -34.57 3228 |  Alcorn
3217  Everett Barnes            =  -3.80      144  |   -2.38 3211 |   -1.42 2972 |  -30.04 3203 |  Loyola Maryland
3218  Rayvon Griffith           =  -3.84      194  |   -0.27 1972 |   -3.57 3250 |  -21.59 3068 |  Cleveland St.
3219  Trenton Ruth              =  -3.85      210  |   -2.22 3189 |   -1.63 3063 |  -21.72 3074 |  Stonehill
3220  Killian Gribben           =  -3.91      169  |   -2.45 3216 |   -1.46 2989 |  -23.85 3121 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Ralph Martino Jr.         =  -3.93      151  |   -2.29 3200 |   -1.64 3065 |  -31.57 3213 |  Florida A&M
3222  Jesse Mcintosh            =  -4.01      145  |   -0.23 1929 |   -3.79 3252 |  -25.95 3157 |  William & Mary
3223  Dayjaun Anderson          =  -4.02      368  |   -1.30 2883 |   -2.72 3235 |  -20.43 3034 |  ULM
3224  MACALEAB.RICH             =  -4.07      140  |   -2.33 3204 |   -1.74 3103 |  -46.62 3248 |  Ark.-Pine Bluff
3225  Ben Pearce                =  -4.08      324  |   -2.19 3187 |   -1.89 3143 |  -13.61 2762 |  Manhattan
3226  Jahseem Felton            =  -4.08      136  |   -1.84 3125 |   -2.24 3205 |  -40.99 3244 |  Alcorn
3227  Carter Berg-McLean        =  -4.10      235  |   -2.16 3180 |   -1.94 3162 |  -22.75 3100 |  Loyola Maryland
3228  Daniel Dormu              =  -4.12      190  |   -1.83 3122 |   -2.29 3209 |  -33.51 3225 |  Southern U.
3229  Josh Pratt                =  -4.14      217  |   -2.22 3191 |   -1.92 3155 |   -9.60 2463 |  Columbia
3230  Treven Raymon             =  -4.15      148  |   -2.51 3221 |   -1.64 3069 |  -22.69 3098 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  CJ Smith                  =  -4.22      257  |   -1.64 3053 |   -2.57 3230 |  -41.35 3245 |  Ark.-Pine Bluff
3232  Drew McKenna              =  -4.23      215  |   -3.78 3251 |   -0.45 2172 |  -18.52 2990 |  New Hampshire
3233  Preist Ryan               =  -4.27      329  |   -2.90 3237 |   -1.37 2939 |  -15.92 2866 |  Canisius
3234  Saadiq Moore              =  -4.29      189  |   -2.35 3208 |   -1.93 3160 |  -31.34 3211 |  UMES
3235  Trey Thomas               =  -4.30      253  |   -2.11 3172 |   -2.19 3199 |  -32.35 3218 |  Alcorn
3236  Bryce Baker               =  -4.31      358  |   -1.04 2684 |   -3.27 3248 |  -22.15 3084 |  Rider
3237  Pavle Stosic              =  -4.33      140  |   -1.53 3010 |   -2.80 3242 |  -30.39 3207 |  FDU
3238  Malek Robinson            =  -4.34      281  |   -2.50 3219 |   -1.84 3130 |  -20.87 3049 |  Chicago St.
3239  Karris Bilal              =  -4.42      316  |   -2.78 3234 |   -1.64 3066 |  -24.77 3138 |  Texas Southern
3240  Jaden Miller              =  -4.42      154  |   -1.18 2799 |   -3.24 3247 |  -40.96 3243 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Jai’chaunn Hayes          =  -4.44      288  |   -2.08 3165 |   -2.36 3220 |  -40.84 3242 |  Ark.-Pine Bluff
3242  Gabriel Martinez          =  -4.44      264  |   -1.89 3140 |   -2.55 3227 |  -31.32 3210 |  Mississippi Val.
3243  Patrick O'Brien           =  -4.58      193  |   -3.73 3250 |   -0.85 2557 |  -26.04 3159 |  Bucknell
3244  Marqueas Bell             =  -4.62      217  |   -1.78 3108 |   -2.84 3245 |  -25.89 3156 |  Southeast Mo. St.
3245  Jaden Kempson             =  -4.83      287  |   -3.33 3245 |   -1.50 3010 |  -26.62 3166 |  Florida A&M
3246  Markus Blackwell          =  -4.87      111  |   -3.39 3248 |   -1.48 3000 |  -46.07 3247 |  Eastern Ill.
3247  Jalen Tatum               =  -4.93      370  |   -2.81 3236 |   -2.12 3189 |  -39.61 3240 |  Ark.-Pine Bluff
3248  Clinton Efinda            =  -4.99      335  |   -2.13 3178 |   -2.86 3246 |  -16.98 2925 |  Canisius
3249  Ma'Kye Taylor             =  -5.04      222  |   -3.34 3246 |   -1.70 3092 |  -37.62 3237 |  Alcorn
3250  Daisean Williford         =  -5.08      267  |   -2.30 3201 |   -2.77 3238 |  -27.69 3182 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Kalli Johnson             =  -5.16      211  |   -1.83 3121 |   -3.33 3249 |  -46.82 3249 |  Ark.-Pine Bluff
3252  Creed Williamson          =  -7.59      322  |   -3.84 3252 |   -3.74 3251 |  -48.07 3251 |  Ark.-Pine Bluff
```
