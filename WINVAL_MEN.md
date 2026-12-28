# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-23. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 23 Wednesday, 2231 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 99+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 69.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Motiejus Krivas           =  +7.41      396  |   +4.47    4 |   +2.94   25 |  +24.44   72 |  Arizona
   2  Tyler Tanner              =  +7.30      414  |   +3.27   33 |   +4.03    4 |  +31.85   10 |  Vanderbilt
   3  Pryce Sandfort            =  +6.66      408  |   +5.37    1 |   +1.30  474 |  +26.04   52 |  Nebraska
   4  Quinn Ellis               =  +6.58      484  |   +3.59   19 |   +3.00   22 |  +20.06  177 |  St. John's (NY)
   5  Austin Goosby             =  +6.43      376  |   +2.64  102 |   +3.79    5 |  +30.12   18 |  Texas
   6  Dedan Thomas Jr.          =  +6.24      405  |   +3.32   30 |   +2.91   27 |  +22.91  105 |  Houston
   7  Quentin Coleman           =  +6.17      329  |   +4.92    3 |   +1.25  497 |  +29.04   24 |  Illinois
   8  Andrej Stojakovic         =  +5.97      339  |   +5.27    2 |   +0.70  912 |  +29.04   25 |  Illinois
   9  Mason Falslev             =  +5.87      422  |   +4.29    6 |   +1.57  320 |  +25.62   59 |  Utah St.
  10  Caleb Holt                =  +5.81      406  |   +3.37   27 |   +2.44   70 |  +21.17  147 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Shelton Henderson         =  +5.78      417  |   +1.66  388 |   +4.12    3 |  +26.57   47 |  Miami (FL)
  12  Ben Henshall              =  +5.69      324  |   +2.91   66 |   +2.78   36 |  +26.57   48 |  Ole Miss
  13  Jaylen Petty              =  +5.62      368  |   +2.94   61 |   +2.68   47 |  +27.11   39 |  UCLA
  14  Dallin Hall               =  +5.62      435  |   +4.22    7 |   +1.40  408 |  +24.81   68 |  Utah St.
  15  Brady Koehler             =  +5.60      408  |   +4.14   10 |   +1.47  374 |  +18.23  234 |  Notre Dame
  16  Tounde Yessoufou          =  +5.59      386  |   +1.86  316 |   +3.72    6 |  +21.37  137 |  St. John's (NY)
  17  Cayden Boozer             =  +5.56      308  |   +2.63  103 |   +2.93   26 |  +22.79  108 |  Duke
  18  Donovan Dent              =  +5.53      458  |   +3.20   37 |   +2.34   85 |  +23.02  102 |  LSU
  19  Robert Wright III         =  +5.47      316  |   +3.82   15 |   +1.65  265 |  +24.11   78 |  BYU
  20  Tomislav Ivisic           =  +5.45      290  |   +3.95   12 |   +1.50  359 |  +31.88    9 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Narcisse Ngoy             =  +5.38      210  |   +1.90  300 |   +3.48    8 |  +30.68   15 |  Auburn
  22  Jermaine O'Neal Jr.       =  +5.36      186  |   +2.65   98 |   +2.71   43 |  +35.51    3 |  SMU
  23  Royce Parham              =  +5.29      398  |   +2.71   92 |   +2.58   55 |  +20.70  161 |  Marquette
  24  Johann Grünloh            =  +5.28      388  |   +1.78  337 |   +3.50    7 |  +22.97  103 |  Virginia
  25  Darren Harris             =  +5.18      392  |   +4.20    9 |   +0.98  699 |  +26.28   51 |  Indiana
  26  Jaeden Mustaf             =  +5.17      345  |   +2.56  119 |   +2.61   54 |  +27.23   38 |  Indiana
  27  Adam Clark                =  +5.14      409  |   +2.75   86 |   +2.39   76 |  +22.77  110 |  Ole Miss
  28  Brayden Shorter           =  +5.13      323  |   +2.46  144 |   +2.68   49 |  +26.86   42 |  Murray St.
  29  Cruz Davis                =  +4.98      398  |   +1.54  449 |   +3.44    9 |  +20.30  173 |  Texas Tech
  30  Brent Bland               =  +4.97      225  |   +3.04   46 |   +1.93  164 |  +33.66    6 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Zavier Zens               =  +4.94      277  |   +3.47   21 |   +1.47  376 |  +29.31   23 |  Illinois
  32  Tre White                 =  +4.94      400  |   +2.68   96 |   +2.26  103 |  +18.75  218 |  Kansas
  33  John Mobley Jr.           =  +4.92      453  |   +3.73   16 |   +1.19  540 |  +12.33  536 |  Ohio St.
  34  Ryan Moesch               =  +4.91      389  |   +2.45  146 |   +2.46   68 |  +23.15   97 |  Syracuse
  35  Nikola Kusturica          =  +4.91      380  |   +2.42  150 |   +2.49   62 |  +25.09   65 |  UCLA
  36  Lincoln Williams          =  +4.88      207  |   +3.84   13 |   +1.05  639 |  +31.72   11 |  Illinois
  37  JJ Andrews                =  +4.85      268  |   +2.15  210 |   +2.70   44 |  +22.63  113 |  Arkansas
  38  Josh Clark                =  +4.85      192  |   +3.01   49 |   +1.84  192 |  +29.96   19 |  Marquette
  39  Samet Yigitoglu           =  +4.83      279  |   +1.94  278 |   +2.89   30 |  +29.73   21 |  Indiana
  40  Urban Klavzar             =  +4.79      300  |   +2.82   78 |   +1.97  158 |  +22.20  121 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Coen Carr                 =  +4.77      283  |   +2.50  136 |   +2.28   99 |  +22.13  122 |  Michigan St.
  42  Thijs De Ridder           =  +4.75      355  |   +2.96   57 |   +1.79  206 |  +23.33   92 |  Virginia
  43  Ethan Brown               =  +4.74      345  |   +2.56  118 |   +2.17  118 |  +27.37   37 |  Illinois
  44  Jalil Bethea              =  +4.73      306  |   +2.08  228 |   +2.65   51 |  +23.21   95 |  Pittsburgh
  45  Michael Ruzic             =  +4.73      302  |   +2.88   70 |   +1.85  189 |  +26.60   46 |  LSU
  46  Chase Foster              =  +4.70      413  |   +2.96   58 |   +1.75  222 |  +19.84  183 |  Pittsburgh
  47  Miles Heide               =  +4.70      244  |   +1.55  446 |   +3.15   16 |  +24.34   73 |  Virginia Tech
  48  Braylon Mullins           =  +4.68      365  |   +3.45   23 |   +1.22  511 |  +18.24  232 |  UConn
  49  Asim Djulovic             =  +4.67      391  |   +2.97   56 |   +1.70  250 |  +14.73  405 |  Butler
  50  Jake Hall                 =  +4.65      434  |   +2.10  220 |   +2.55   56 |  +12.28  543 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Eric Dailey Jr.           =  +4.59      360  |   +1.90  298 |   +2.69   45 |  +25.44   63 |  UCLA
  52  Joseph Tugler             =  +4.58      330  |   +2.85   74 |   +1.73  230 |  +21.11  150 |  Houston
  53  Braden Huff               =  +4.58      346  |   +2.47  142 |   +2.10  132 |  +12.42  532 |  Gonzaga
  54  Brandon Williams          =  +4.57      226  |   +2.38  156 |   +2.19  117 |  +33.59    7 |  UCLA
  55  Joe Philon III            =  +4.54      267  |   +2.83   77 |   +1.72  240 |  +29.72   22 |  UCLA
  56  David Punch               =  +4.53      369  |   +3.42   24 |   +1.11  602 |  +25.84   56 |  Texas
  57  Thomas Haugh              =  +4.51      411  |   +3.82   14 |   +0.69  920 |  +17.02  290 |  Florida
  58  Alijah Arenas             =  +4.46      421  |   +2.24  189 |   +2.22  112 |  +17.82  251 |  Southern California
  59  Caleb Gaskins             =  +4.45      294  |   +1.15  665 |   +3.31   13 |  +31.42   12 |  Miami (FL)
  60  Pavle Nikolic             =  +4.45      205  |   +2.19  198 |   +2.26  106 |  +29.02   26 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Tre Singleton             =  +4.44      375  |   +1.31  578 |   +3.13   19 |  +21.22  145 |  Iowa St.
  62  Matas Vokietaitis         =  +4.44      351  |   +1.64  399 |   +2.80   34 |  +27.02   41 |  Texas
  63  Jeremy Dent-Smith         =  +4.43      396  |   +3.62   18 |   +0.82  816 |  +13.23  483 |  Saint Mary's (CA)
  64  Jayden Ross               =  +4.42      382  |   +2.16  205 |   +2.26  105 |  +17.84  249 |  UConn
  65  Adonis Ratliff            =  +4.40      271  |   +2.63  104 |   +1.77  209 |  +24.30   74 |  Southern California
  66  Baba Oladotun             =  +4.39      239  |   +1.50  477 |   +2.89   29 |  +17.58  266 |  Maryland
  67  Amari Allen               =  +4.38      424  |   +2.89   69 |   +1.50  364 |   +7.37  933 |  Alabama
  68  Cale Jacobsen             =  +4.38      346  |   +1.09  700 |   +3.29   14 |  +23.05  100 |  Nebraska
  69  Jeremy Fears Jr.          =  +4.38      381  |   +2.07  235 |   +2.31   92 |  +18.06  240 |  Michigan St.
  70  Gavin Hightower           =  +4.37      255  |   -0.11 1826 |   +4.48    2 |  +17.68  260 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Robert Fields             =  +4.36      325  |   +2.78   83 |   +1.58  319 |  +23.39   90 |  Texas St.
  72  Bryce Lindsay             =  +4.36      335  |   +2.86   73 |   +1.50  360 |  +24.11   79 |  Indiana
  73  Jalen Cox                 =  +4.32      198  |   +1.29  592 |   +3.03   21 |  +30.50   16 |  Southern California
  74  Isaiah Johnson            =  +4.31      386  |   +2.27  181 |   +2.04  142 |  +23.68   88 |  Texas
  75  Jamichael Stillwell       =  +4.31      256  |   +1.36  539 |   +2.94   24 |  +22.45  116 |  Texas Tech
  76  Ryan Prather Jr.          =  +4.31      380  |   +2.07  233 |   +2.24  110 |  +21.24  143 |  Iowa St.
  77  Isaac Asuma               =  +4.29      382  |   +2.02  251 |   +2.27  102 |  +17.52  268 |  Minnesota
  78  J.P. Estrella             =  +4.29      337  |   +3.41   25 |   +0.87  766 |  +11.85  565 |  Michigan
  79  Kashie Natt               =  +4.27      371  |   +3.23   36 |   +1.04  643 |  +18.50  223 |  Oklahoma St.
  80  Trevan Leonhardt          =  +4.24      227  |   +2.65   99 |   +1.59  304 |  +30.99   14 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Lovro Urbiha              =  +4.23      340  |   +2.35  163 |   +1.89  175 |  +20.30  172 |  George Washington
  82  Sam Lewis                 =  +4.23      363  |   +1.88  307 |   +2.34   84 |  +21.90  126 |  Virginia
  83  Kevair Kennedy            =  +4.23      461  |   +3.19   38 |   +1.03  648 |  +16.42  319 |  Wake Forest
  84  Tae Simmons               =  +4.22      272  |   +3.11   41 |   +1.12  598 |  +19.69  190 |  San Diego St.
  85  Sebastian Williams-Adams  =  +4.22      312  |   +2.40  155 |   +1.82  198 |  +29.74   20 |  Vanderbilt
  86  Chandler Bing             =  +4.21      330  |   +2.56  117 |   +1.65  269 |  +28.85   28 |  Vanderbilt
  87  Elijah Perryman           =  +4.18      236  |   +2.57  113 |   +1.61  296 |  +25.45   62 |  Cincinnati
  88  Seydou Traore             =  +4.18      280  |   +2.82   79 |   +1.37  427 |  +23.73   86 |  West Virginia
  89  Brandon Benjamin          =  +4.18      283  |   +1.49  482 |   +2.69   46 |  +23.04  101 |  Boston College
  90  Leroy Blyden Jr.          =  +4.17      392  |   +1.38  530 |   +2.79   35 |  +18.08  239 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Zak Smrekar               =  +4.16      416  |   +2.53  124 |   +1.63  286 |  +17.22  279 |  Boston College
  92  Tyran Stokes              =  +4.16      286  |   +1.87  310 |   +2.29   96 |  +18.80  215 |  Kansas
  93  Paul Djobet               =  +4.16      397  |   +2.26  184 |   +1.90  170 |  +21.21  146 |  Texas St.
  94  Tamin Lipsey              =  +4.15      389  |   -0.35 2074 |   +4.50    1 |  +21.25  142 |  Iowa St.
  95  Dovydas Butka             =  +4.13      423  |   +1.65  391 |   +2.47   66 |  +12.72  518 |  Boise St.
  96  Jordan Scott              =  +4.13      321  |   +1.69  377 |   +2.44   71 |  +17.74  256 |  Michigan St.
  97  Martin Somerville         =  +4.12      300  |   +2.79   82 |   +1.33  448 |  +24.22   75 |  West Virginia
  98  Mo Dioubate               =  +4.09      322  |   +2.57  115 |   +1.52  350 |  +23.74   84 |  LSU
  99  Sananda Fru               =  +4.07      325  |   +0.95  816 |   +3.12   20 |  +21.28  140 |  Marquette
 100  Adrien Stevens            =  +4.06      367  |   +2.69   94 |   +1.38  420 |  +19.23  206 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Nojus Indrusaitis         =  +4.05      356  |   +2.79   81 |   +1.26  493 |  +16.18  332 |  California
 102  Tyler Tejada              =  +4.05      351  |   +1.92  290 |   +2.13  125 |  +20.19  175 |  Cincinnati
 103  Vincent Iwuchukwu         =  +4.05      343  |   +4.22    8 |   -0.17 1830 |  +14.80  400 |  Georgetown
 104  Trevin Jirak              =  +4.02      255  |   +2.89   68 |   +1.13  578 |  +21.84  129 |  Iowa
 105  Blake Barkley             =  +4.02      283  |   +2.14  212 |   +1.88  178 |  +18.91  211 |  Grand Canyon
 106  Ben Hammond               =  +3.99      381  |   +2.34  164 |   +1.65  270 |  +18.42  229 |  Virginia Tech
 107  Peter Bandelj             =  +3.99      316  |   +1.49  486 |   +2.50   61 |  +15.53  364 |  Nevada
 108  Layden Blocker            =  +3.98      357  |   +0.79  929 |   +3.19   15 |  +16.60  312 |  DePaul
 109  Kur Teng                  =  +3.97      196  |   +3.07   43 |   +0.90  745 |  +25.82   57 |  Michigan St.
 110  JJ Mandaquit              =  +3.96      429  |   +1.61  413 |   +2.35   83 |  +16.87  299 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Cooper Koch               =  +3.96      339  |   +2.28  177 |   +1.67  254 |  +17.91  246 |  Iowa
 112  Moustapha Thiam           =  +3.94      230  |   +2.59  109 |   +1.36  434 |  +15.16  380 |  Michigan
 113  Jacob Cofie               =  +3.93      310  |   +1.39  523 |   +2.54   57 |  +21.28  139 |  Southern California
 114  Juan Fernández            =  +3.93      339  |   +1.57  435 |   +2.36   81 |  +16.74  304 |  South Carolina
 115  Stefan Vaaks              =  +3.92      312  |   +3.45   22 |   +0.47 1127 |  +26.01   53 |  Illinois
 116  Tyler Betsey              =  +3.92      391  |   +2.48  139 |   +1.44  396 |  +17.99  243 |  BYU
 117  Tyshawn Archie            =  +3.88      191  |   +1.58  432 |   +2.30   93 |  +32.01    8 |  Texas A&M
 118  Flory Bidunga             =  +3.88      375  |   +2.59  108 |   +1.28  483 |  +11.23  603 |  Louisville
 119  Damarion Dennis           =  +3.87      249  |   +1.20  638 |   +2.68   48 |  +24.61   70 |  Texas Tech
 120  Mason Williams            =  +3.86      247  |   +2.93   63 |   +0.94  725 |  +18.05  241 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  John Blackwell            =  +3.86      365  |   +2.05  239 |   +1.81  202 |  +17.29  277 |  Duke
 122  Trey Kaufman-Renn         =  +3.85      353  |   +1.44  501 |   +2.41   74 |  +18.31  230 |  Kansas
 123  Jesse McCulloch           =  +3.85      103  |   +2.14  214 |   +1.71  249 |  +33.97    4 |  Michigan St.
 124  Santiago Trouet           =  +3.84      254  |   +1.60  420 |   +2.24  108 |  +25.08   66 |  Ole Miss
 125  Leonardo Marangon         =  +3.83      210  |   +1.94  279 |   +1.89  173 |  +16.42  321 |  Providence
 126  Somto Cyril               =  +3.83      288  |   +1.96  274 |   +1.87  182 |  +28.03   34 |  Miami (FL)
 127  Simon Majok               =  +3.82      213  |   +1.36  541 |   +2.46   67 |  +20.26  174 |  Nevada
 128  Mark Morano               =  +3.80      287  |   +2.00  259 |   +1.80  204 |  +26.75   43 |  Syracuse
 129  Aiden Sherrell            =  +3.80      375  |   +2.30  172 |   +1.49  367 |  +25.57   60 |  Indiana
 130  Junior County             =  +3.79      225  |   +2.14  215 |   +1.65  263 |  +20.97  156 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Brenen Lorient            =  +3.79      304  |   +2.53  127 |   +1.26  494 |  +20.87  158 |  West Virginia
 132  Tyler Boston              =  +3.78      385  |   +0.45 1220 |   +3.33   10 |  +16.74  303 |  Seattle U
 133  Jackson McAndrew          =  +3.77      304  |   +3.29   31 |   +0.48 1116 |  +12.93  503 |  Creighton
 134  Miles Sadler              =  +3.76      388  |   +2.81   80 |   +0.95  713 |  +19.94  181 |  West Virginia
 135  Kael Combs                =  +3.76      251  |   +2.68   95 |   +1.08  624 |  +19.97  179 |  Iowa
 136  Derek Dixon               =  +3.75      433  |   +1.93  284 |   +1.82  194 |  +16.43  318 |  Arizona
 137  Hampton Sanders           =  +3.75      268  |   +2.95   60 |   +0.81  826 |  +16.28  327 |  Columbia
 138  Jackson Shelstad          =  +3.74      428  |   +1.24  614 |   +2.51   59 |  +10.20  686 |  Louisville
 139  Jacob Walker              =  +3.72      359  |   +2.00  258 |   +1.72  243 |  +17.69  258 |  Oklahoma St.
 140  Jayden Leverett           =  +3.71      129  |   +2.01  255 |   +1.70  251 |  +38.72    1 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Chance Mallory            =  +3.70      346  |   +2.98   55 |   +0.72  893 |  +20.56  166 |  Virginia
 142  Mike McNair, Jr.          =  +3.69      341  |   +2.31  170 |   +1.38  418 |  +11.29  598 |  Maryland
 143  Luke Almodovar            =  +3.66      324  |   +2.95   59 |   +0.71  904 |   +8.50  829 |  Memphis
 144  Jalen Shelley             =  +3.66      340  |   +2.57  116 |   +1.09  617 |  +19.57  195 |  Texas A&M
 145  Isaac Garrett             =  +3.66      320  |   +1.95  276 |   +1.71  248 |  +18.52  222 |  High Point
 146  Ilias Kamardine           =  +3.63      363  |   +1.72  362 |   +1.91  167 |  +21.24  144 |  Ole Miss
 147  Ace Glass III             =  +3.63      315  |   +2.05  241 |   +1.58  316 |  +28.43   31 |  Vanderbilt
 148  Amadou Seini              =  +3.63      191  |   +1.37  535 |   +2.25  107 |  +27.97   35 |  West Virginia
 149  Alex Condon               =  +3.62      365  |   +1.91  293 |   +1.71  244 |  +17.01  293 |  Florida
 150  Seth Trimble              =  +3.62      246  |   +2.41  152 |   +1.20  526 |  +11.19  606 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Keanu Dawes               =  +3.61      285  |   +1.98  265 |   +1.63  290 |  +20.37  171 |  Kansas
 152  Justin Ray                =  +3.60      384  |   +4.45    5 |   -0.85 2528 |  +16.62  310 |  Wake Forest
 153  Preston Edmead            =  +3.60      423  |   +3.97   11 |   -0.37 2046 |  +16.19  330 |  NC State
 154  Mason Williams            =  +3.59      312  |   +1.86  313 |   +1.73  231 |  +17.67  261 |  Seattle U
 155  Josh Hubbard              =  +3.59      426  |   +2.09  223 |   +1.50  361 |  +11.38  595 |  Mississippi St.
 156  Brayden Fagbemi           =  +3.59      174  |   +1.51  467 |   +2.08  136 |  +19.53  196 |  UC Davis
 157  Baye Ndongo               =  +3.58      408  |   +2.29  175 |   +1.29  475 |  +17.09  283 |  Pittsburgh
 158  Davi Remagen              =  +3.58      333  |   +2.28  178 |   +1.30  472 |   +8.04  864 |  UT Martin
 159  Kam Williams              =  +3.58      219  |   +0.81  915 |   +2.77   38 |  +16.61  311 |  Kentucky
 160  Christian Bliss           =  +3.58      294  |   +0.83  894 |   +2.74   40 |  +15.67  354 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Leon Bond III             =  +3.57      229  |   +0.44 1234 |   +3.13   18 |  +23.72   87 |  Iowa St.
 162  Blake Harper              =  +3.57      378  |   +2.76   85 |   +0.81  822 |  +14.37  425 |  VCU
 163  Blake Ellwein             =  +3.56      129  |   +1.75  348 |   +1.81  201 |  +22.88  106 |  South Dakota St.
 164  Abass Bodija              =  +3.54      282  |   +1.16  656 |   +2.38   79 |  +14.99  388 |  Fordham
 165  Elijah Williams           =  +3.54      221  |   +2.50  133 |   +1.04  642 |  +20.53  167 |  Baylor
 166  Chance Gladden            =  +3.54      329  |   +3.27   34 |   +0.27 1354 |  +15.63  357 |  San Diego St.
 167  Jason Rivera-Torres       =  +3.53      318  |   +1.15  667 |   +2.38   77 |  +16.35  323 |  High Point
 168  DeWayne Brown II          =  +3.52      343  |   +1.09  704 |   +2.44   72 |  +13.41  477 |  Tennessee
 169  Chase McCarty             =  +3.52      232  |   +0.87  863 |   +2.65   52 |  +20.84  159 |  Houston
 170  Sadiq White Jr.           =  +3.52      285  |   +1.88  308 |   +1.63  284 |  +21.83  130 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Keyshawn Hall             =  +3.51      455  |   +2.36  159 |   +1.15  571 |  +16.55  314 |  St. John's (NY)
 172  Joel Foxwell              =  +3.51      444  |   +1.59  427 |   +1.92  165 |  +14.71  407 |  Arizona St.
 173  Dame Sarr                 =  +3.50      340  |   +1.14  676 |   +2.37   80 |  +17.88  248 |  Duke
 174  DJ Thomas                 =  +3.50      306  |   +0.54 1146 |   +2.96   23 |  +18.76  217 |  TCU
 175  Ivan Kharchenkov          =  +3.50      351  |   +2.48  138 |   +1.01  665 |  +16.19  331 |  Arizona
 176  David Iweze               =  +3.48      132  |   +2.42  149 |   +1.06  633 |  +31.17   13 |  Cincinnati
 177  Abdi Bashir Jr.           =  +3.47      308  |   +2.61  105 |   +0.86  777 |  +23.76   83 |  LSU
 178  Benjamin Bill             =  +3.47      303  |   +2.50  134 |   +0.97  704 |  +13.16  487 |  St. Bonaventure
 179  Thomas Dowd               =  +3.47      325  |   +0.15 1530 |   +3.31   12 |  +18.44  225 |  Auburn
 180  Javan Buchanan            =  +3.47      241  |   +1.80  331 |   +1.66  259 |  +22.46  115 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  BJ Davis                  =  +3.46      391  |   +0.98  786 |   +2.48   65 |  +10.16  693 |  Creighton
 182  Quentin Jones             =  +3.45      414  |   +2.92   64 |   +0.53 1060 |  +14.83  397 |  Saint Louis
 183  Tim Ibukunoluwa           =  +3.44      502  |   +2.03  246 |   +1.41  404 |   +8.25  841 |  Siena
 184  Gavin Walsh               =  +3.42      340  |   +3.23   35 |   +0.18 1448 |  +13.53  466 |  UNCW
 185  Riley Allenspach          =  +3.42      186  |   +2.53  125 |   +0.89  762 |  +25.92   55 |  Cincinnati
 186  DJ Hall                   =  +3.41      387  |   +3.04   47 |   +0.37 1224 |  +19.66  191 |  Texas St.
 187  Delrecco Gillespie        =  +3.40      298  |   +1.26  601 |   +2.14  122 |  +19.13  208 |  Houston
 188  Luka Bogavac              =  +3.39      198  |   +1.35  550 |   +2.04  141 |  +21.84  128 |  Oklahoma St.
 189  Isaac Williams            =  +3.39      266  |   +1.47  490 |   +1.92  166 |  +18.20  236 |  Baylor
 190  Kyler Theophile           =  +3.38      280  |   +2.23  191 |   +1.15  570 |  +11.74  572 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Chauncey Wiggins          =  +3.38      165  |   +2.18  201 |   +1.21  525 |  +15.65  355 |  Gonzaga
 192  Patrick Ngongba           =  +3.38      282  |   +0.72  994 |   +2.66   50 |  +17.98  244 |  Duke
 193  Berke Buyuktuncel         =  +3.38      320  |   +2.09  226 |   +1.29  478 |  +26.72   44 |  Vanderbilt
 194  Kellen Pickett            =  +3.36      378  |   +2.35  162 |   +1.01  668 |  +11.35  596 |  Wright St.
 195  Trent Pierce              =  +3.36      345  |   +2.37  158 |   +0.99  689 |  +14.23  430 |  Missouri
 196  Jayden Reid               =  +3.36      451  |   +1.85  319 |   +1.51  354 |   +7.33  941 |  Memphis
 197  Damarius Owens            =  +3.34      232  |   +1.25  607 |   +2.09  135 |  +22.64  112 |  Marquette
 198  William Berg              =  +3.33      270  |   +1.66  387 |   +1.67  257 |  +14.94  393 |  Wichita St.
 199  Latrell Allmond           =  +3.31      205  |   +1.73  354 |   +1.58  315 |  +23.38   91 |  Oklahoma St.
 200  Jamichael Davis           =  +3.31      253  |   +2.40  153 |   +0.91  741 |  +17.09  284 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Brandon Lee               =  +3.30      348  |   +2.85   75 |   +0.45 1150 |  +13.05  498 |  James Madison
 202  Damari Wheeler-Thomas     =  +3.28      429  |   +2.36  160 |   +0.92  734 |  +10.99  624 |  Boise St.
 203  Michael Cooper            =  +3.28      354  |   +2.08  230 |   +1.20  527 |  +13.44  476 |  California
 204  Bryson Howard             =  +3.27      132  |   +1.40  520 |   +1.88  176 |  +27.07   40 |  Duke
 205  Dior Johnson              =  +3.27      457  |   +2.52  128 |   +0.75  863 |   +8.05  862 |  UCF
 206  Rihards Vavers            =  +3.25      376  |   +1.89  303 |   +1.36  431 |   +8.58  824 |  Memphis
 207  Mercy Miller              =  +3.23      343  |   +2.71   90 |   +0.52 1074 |  +19.46  199 |  Houston
 208  Michael Gray Jr.          =  +3.23      227  |   +0.91  847 |   +2.32   89 |  +15.59  359 |  Wichita St.
 209  Anthony Brown Jr          =  +3.23      223  |   +1.21  630 |   +2.01  147 |  +28.55   30 |  Vanderbilt
 210  Na'jai Hines              =  +3.22      304  |   +2.52  131 |   +0.70  909 |  +17.02  292 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Taylen Kinney             =  +3.22      364  |   +2.29  173 |   +0.92  732 |  +16.65  308 |  Kansas
 212  Nikos Chitikoudis         =  +3.21      230  |   +1.10  694 |   +2.11  131 |  +16.73  305 |  Xavier
 213  Daniel Culberson          =  +3.21      161  |   +0.92  841 |   +2.29   95 |  +15.18  379 |  CSUN
 214  Markus Burton             =  +3.20      361  |   +2.29  174 |   +0.90  743 |  +23.39   89 |  Indiana
 215  Elijah Crawford           =  +3.19      397  |   +1.68  380 |   +1.52  351 |   +9.94  715 |  Villanova
 216  Jake Ensminger            =  +3.19      449  |   +1.42  509 |   +1.77  213 |   +7.72  902 |  Santa Clara
 217  Silas Demary Jr.          =  +3.19      374  |   +2.03  245 |   +1.15  564 |  +14.57  414 |  UConn
 218  Jaxon Kohler              =  +3.19      330  |   +2.24  188 |   +0.95  717 |  +18.42  228 |  BYU
 219  Toni Bryant               =  +3.19      360  |   +1.06  716 |   +2.12  127 |  +15.82  349 |  Missouri
 220  Billy Richmond III        =  +3.18      405  |   +1.86  315 |   +1.32  460 |  +14.13  437 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Sam Alexis                =  +3.17      235  |   +2.71   91 |   +0.47 1133 |  +23.83   82 |  Indiana
 222  Skyy Clark                =  +3.17      419  |   +2.57  112 |   +0.60  996 |  +19.78  185 |  LSU
 223  Corey Hadnot II           =  +3.17      240  |   +1.31  581 |   +1.86  184 |  +22.02  124 |  Houston
 224  Austin Rapp               =  +3.16      259  |   +1.51  469 |   +1.65  266 |  +13.15  488 |  Wisconsin
 225  Luke Wilson               =  +3.16      277  |   +1.87  311 |   +1.29  479 |  +21.26  141 |  Syracuse
 226  Nick Dorn                 =  +3.15      278  |   +1.57  439 |   +1.58  312 |  +24.13   77 |  Miami (FL)
 227  Layne Taylor              =  +3.15      434  |   +1.51  470 |   +1.64  278 |   +9.90  720 |  Arkansas St.
 228  Isiah Harwell             =  +3.15      314  |   +2.72   89 |   +0.43 1163 |  +10.98  626 |  Gonzaga
 229  Taj DeGourville           =  +3.15      230  |   +1.62  410 |   +1.53  346 |  +21.90  127 |  Nebraska
 230  Drew Cooper               =  +3.14      171  |   +1.71  367 |   +1.43  400 |   +5.73 1080 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  RJ Keene                  =  +3.13      175  |   +1.26  604 |   +1.87  180 |  +20.75  160 |  NC State
 232  Isaac Carr                =  +3.13      313  |   +1.60  423 |   +1.53  345 |  +17.07  286 |  Wake Forest
 233  Joson Sanon               =  +3.13      307  |   +2.58  111 |   +0.55 1044 |  +21.45  134 |  West Virginia
 234  Karson Templin            =  +3.12      304  |   +2.64  101 |   +0.48 1112 |  +22.70  111 |  Utah St.
 235  Damon Wilkinson           =  +3.11      224  |   +1.40  515 |   +1.71  247 |  +22.91  104 |  Nebraska
 236  Jason Schofield           =  +3.11      235  |   +2.31  171 |   +0.80  831 |  +14.15  434 |  Loyola Chicago
 237  Jonathan Powell           =  +3.10      498  |   +1.04  736 |   +2.06  139 |  +15.36  374 |  Pittsburgh
 238  Arafan Diane              =  +3.10      191  |   +1.16  661 |   +1.94  160 |  +24.52   71 |  Houston
 239  Chance Westry             =  +3.09      294  |   +1.36  540 |   +1.73  234 |  +14.16  433 |  Xavier
 240  Sonny Wilson              =  +3.08      515  |   +3.32   29 |   -0.24 1897 |   +8.87  800 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Rylan Griffen             =  +3.08      329  |   +0.58 1120 |   +2.50   60 |  +16.63  309 |  Texas A&M
 242  Legend Smiley             =  +3.07      420  |   +3.34   28 |   -0.26 1919 |  +15.95  343 |  Oregon St.
 243  Elijah Fisher             =  +3.07      352  |   +1.63  405 |   +1.45  388 |  +11.85  566 |  Seton Hall
 244  Armelo Boone              =  +3.07      309  |   +0.88  860 |   +2.20  115 |   +8.03  868 |  Western Ky.
 245  Brandon Bass Jr.          =  +3.07      262  |   +2.57  114 |   +0.50 1092 |  +17.04  287 |  Florida St.
 246  Dante Allen               =  +3.07      396  |   +1.60  418 |   +1.46  378 |  +22.24  120 |  Miami (FL)
 247  Rodney Brown Jr.          =  +3.07      285  |   +0.78  936 |   +2.29   97 |  +12.75  514 |  Seton Hall
 248  Juke Harris               =  +3.06      310  |   +0.80  918 |   +2.26  104 |  +13.95  446 |  Tennessee
 249  Rodney Rice               =  +3.05      380  |   +1.50  474 |   +1.55  332 |  +15.94  344 |  Southern California
 250  Connor May                =  +3.04      162  |   +0.66 1046 |   +2.38   78 |   +9.65  741 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Mihailo Petrovic          =  +3.04      241  |   +0.55 1139 |   +2.49   64 |  +12.77  513 |  Seton Hall
 252  Kimani Hamilton           =  +3.03      309  |   +1.37  538 |   +1.67  258 |  +12.74  516 |  Mississippi St.
 253  Braedan Lue               =  +3.03      189  |   +1.01  762 |   +2.02  146 |  +17.95  245 |  Tennessee
 254  Collin Chandler           =  +3.03      269  |   +3.53   20 |   -0.50 2177 |  +19.30  201 |  BYU
 255  Churchill Abass           =  +3.02      200  |   +2.26  183 |   +0.76  854 |  +13.15  489 |  UCF
 256  Tom Koppens               =  +3.02      273  |   +2.19  199 |   +0.83  808 |   +8.51  827 |  CSU Bakersfield
 257  Jaden Bailes              =  +3.02      264  |   +0.98  779 |   +2.03  143 |  +17.75  255 |  Seattle U
 258  Sebastian Wilkins         =  +3.01      216  |   +1.15  664 |   +1.86  185 |  +18.79  216 |  Duke
 259  Adam Olsen                =  +3.01      300  |   +1.28  596 |   +1.73  233 |  +17.40  274 |  Auburn
 260  Garwey Dual               =  +3.01      210  |   +1.72  359 |   +1.28  482 |  +17.50  269 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  François Wibaut           =  +3.01      223  |   +1.50  472 |   +1.50  358 |  +13.14  490 |  Penn St.
 262  Latrell Davis             =  +3.01      348  |   +2.25  185 |   +0.76  857 |  +13.71  455 |  San Diego St.
 263  Jalen Reece               =  +3.00      167  |   +1.35  545 |   +1.65  267 |  +25.99   54 |  Texas A&M
 264  Anthony Robinson II       =  +2.99      261  |   +1.62  407 |   +1.37  425 |  +16.10  334 |  Florida St.
 265  Kellen Thames             =  +2.99      305  |   +1.45  494 |   +1.53  340 |  +17.84  250 |  Saint Louis
 266  Kahmare Holmes            =  +2.98      220  |   +2.03  244 |   +0.94  719 |  +19.79  184 |  DePaul
 267  Blue Cain                 =  +2.97      394  |   +1.14  672 |   +1.83  193 |  +13.29  480 |  Georgia
 268  Ben Roseborough           =  +2.97      297  |   +2.13  217 |   +0.84  795 |  +10.23  685 |  Towson
 269  Tate Sage                 =  +2.97      272  |   +1.32  570 |   +1.64  276 |  +17.63  264 |  Iowa
 270  Dante Censori-Hercules    =  +2.96      212  |   +1.38  533 |   +1.58  313 |   +6.17 1037 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Efrem Johnson             =  +2.96      212  |   +2.11  218 |   +0.85  793 |  +18.85  214 |  Virginia Tech
 272  Armoni Zeigler            =  +2.95      432  |   +1.51  468 |   +1.44  392 |  +14.84  395 |  Boston College
 273  Tomislav Buljan           =  +2.95      285  |   +2.48  140 |   +0.47 1120 |  +11.94  557 |  Maryland
 274  Elijah Mahi               =  +2.95      356  |   +2.15  208 |   +0.80  833 |   +8.66  816 |  Santa Clara
 275  Ismaila Diagne            =  +2.94      319  |   +0.96  798 |   +1.98  154 |   +6.39 1013 |  San Francisco
 276  Zymicah Wilkins           =  +2.94      207  |   +2.89   67 |   +0.04 1612 |  +20.61  164 |  NC State
 277  Aaron McGee               =  +2.93      322  |   +1.45  495 |   +1.48  369 |  +13.70  457 |  Arkansas St.
 278  Oziyah Sellers            =  +2.93      427  |   +0.83  899 |   +2.10  134 |  +13.24  482 |  SMU
 279  Derrion Reid              =  +2.92      350  |   +1.38  532 |   +1.54  334 |  +12.28  542 |  Oklahoma
 280  Brooks Bahr               =  +2.92      195  |   +1.34  558 |   +1.58  314 |  +19.29  202 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  KJ Lewis                  =  +2.92      366  |   +1.14  669 |   +1.77  210 |  +17.79  253 |  Southern California
 282  Ryder Frost               =  +2.91      198  |   +1.33  564 |   +1.58  310 |  +23.25   94 |  George Washington
 283  Daniel Freitag            =  +2.91      416  |   +3.03   48 |   -0.12 1781 |  +15.53  363 |  Oregon St.
 284  Semaj Stampley            =  +2.91      270  |   +2.92   65 |   -0.01 1669 |  +11.89  562 |  South Dakota St.
 285  Tristan Reed              =  +2.90      255  |   +1.60  419 |   +1.30  471 |  +13.13  492 |  Mississippi St.
 286  Jaylen Crocker-Johnson    =  +2.90      365  |   +2.56  121 |   +0.34 1265 |  +14.48  418 |  Minnesota
 287  Nolan Adekunle            =  +2.90      296  |   +1.89  306 |   +1.01  666 |  +21.17  148 |  Virginia
 288  Eemeli Yalaho             =  +2.90      188  |   +2.69   93 |   +0.20 1425 |  +21.13  149 |  NC State
 289  Kayden Mingo              =  +2.90      323  |   +1.79  333 |   +1.11  607 |  +13.60  463 |  Baylor
 290  Alex Samodurov            =  +2.89      140  |   +1.31  576 |   +1.58  318 |  +19.48  197 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Ben Kopetzki              =  +2.89      374  |   +1.04  740 |   +1.85  188 |   +4.99 1147 |  App State
 292  Dylan Mingo               =  +2.89      263  |   +0.95  810 |   +1.94  161 |  +16.71  306 |  Baylor
 293  Jarin Stevenson           =  +2.88      357  |   +1.60  422 |   +1.28  486 |   +8.03  865 |  North Carolina
 294  Antwone Woolfolk          =  +2.88      271  |   +0.75  965 |   +2.12  128 |  +12.52  529 |  Miami (OH)
 295  Nasir Meyer               =  +2.88      401  |   +1.50  478 |   +1.38  422 |  +12.33  537 |  Wyoming
 296  Caleb Williams            =  +2.87      231  |   +2.11  219 |   +0.77  850 |  +17.42  273 |  Auburn
 297  Nick Janowski             =  +2.87      437  |   +1.40  516 |   +1.47  371 |  +14.82  399 |  Davidson
 298  Eduardo Klafke            =  +2.86      438  |   +2.60  107 |   +0.26 1362 |  +10.71  649 |  Butler
 299  Jalen Stokes              =  +2.86      331  |   +1.65  394 |   +1.21  518 |  +10.79  639 |  UC Davis
 300  Mackenzie Mgbako          =  +2.86      363  |   +1.85  317 |   +1.01  671 |  +18.15  238 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Luke Ertel                =  +2.86      239  |   +2.21  195 |   +0.65  946 |  +11.45  593 |  Purdue
 302  Solomon Callaghan         =  +2.85      367  |   +1.74  353 |   +1.11  601 |  +21.07  153 |  Utah St.
 303  Kolby King                =  +2.85      250  |   +1.71  366 |   +1.14  574 |  +18.00  242 |  Auburn
 304  Aidan Mahaney             =  +2.83      273  |   +1.64  398 |   +1.19  537 |  +14.97  391 |  UC Santa Barbara
 305  Elyjah Freeman            =  +2.83      325  |   +1.67  385 |   +1.16  558 |  +24.16   76 |  Texas
 306  Kyan Evans                =  +2.83      393  |   +1.93  283 |   +0.90  755 |  +13.91  449 |  Minnesota
 307  Jeremiah Anderson         =  +2.82      249  |   +1.51  465 |   +1.31  463 |   +5.03 1143 |  Merrimack
 308  Vangelis Zougris          =  +2.82      400  |   +2.99   52 |   -0.17 1829 |  +11.00  620 |  Saint Mary's (CA)
 309  Boden Kapke               =  +2.82      260  |   +2.17  204 |   +0.65  945 |  +23.18   96 |  Nebraska
 310  Dra Gibbs-Lawhorn         =  +2.81      326  |   +1.15  662 |   +1.66  261 |  +17.03  289 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Azavier Robinson          =  +2.81      239  |   +2.52  129 |   +0.28 1337 |  +26.29   50 |  UCLA
 312  Nolan Minessale           =  +2.80      264  |   +0.48 1194 |   +2.32   87 |  +19.39  200 |  Marquette
 313  MJ Collins                =  +2.80      362  |   +1.25  609 |   +1.55  333 |  +17.81  252 |  Cincinnati
 314  Acaden Lewis              =  +2.80      452  |   +1.80  330 |   +0.99  684 |  +22.41  117 |  Miami (FL)
 315  Gustav Winther            =  +2.80      238  |   +1.77  341 |   +1.03  656 |   +7.12  955 |  Evansville
 316  Fred Payne                =  +2.80      349  |   +3.00   50 |   -0.21 1859 |   +9.91  719 |  Oregon
 317  Jack Stanton              =  +2.79      302  |   +1.97  270 |   +0.82  811 |   +6.08 1051 |  Princeton
 318  Jasper Johnson            =  +2.79      160  |   +1.00  767 |   +1.79  205 |  +15.69  353 |  Oregon
 319  Christian Hammond         =  +2.79      320  |   +2.55  122 |   +0.25 1384 |  +16.42  320 |  NC State
 320  Isaiah West               =  +2.79      278  |   +0.04 1638 |   +2.75   39 |   +8.47  831 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Xaivian Lee               =  +2.79      274  |   -0.04 1746 |   +2.83   32 |  +11.52  588 |  Gonzaga
 322  Terry Copeland Jr.        =  +2.79      214  |   +0.01 1672 |   +2.77   37 |  +14.79  401 |  Seton Hall
 323  Brian Carter Jr.          =  +2.78      320  |   +1.54  453 |   +1.25  499 |   +5.46 1112 |  William & Mary
 324  Ian Inman                 =  +2.78      288  |   +2.15  211 |   +0.64  957 |  +12.72  517 |  Colorado
 325  Roko Prkačin              =  +2.78      359  |   +2.52  130 |   +0.26 1373 |   +9.01  785 |  Penn St.
 326  Jordan Butler             =  +2.77      189  |   +1.64  397 |   +1.13  583 |  +15.98  339 |  Furman
 327  Warren Keel               =  +2.77      314  |   +2.40  154 |   +0.37 1228 |   +0.97 1509 |  Radford
 328  Marcus Scurry             =  +2.76      253  |   +2.33  166 |   +0.43 1167 |   +9.26  767 |  SFA
 329  Dylan Grant               =  +2.76      254  |   +1.06  720 |   +1.70  253 |  +15.01  387 |  Charlotte
 330  Felix Kossaras            =  +2.76      300  |   +1.09  705 |   +1.67  256 |  +19.46  198 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Andrija Grbovic           =  +2.76      166  |   +0.99  774 |   +1.77  214 |  +21.41  135 |  Oklahoma St.
 332  Brad Longcor III          =  +2.75      390  |   +2.07  234 |   +0.68  928 |   +8.44  833 |  Santa Clara
 333  Barrington Hargress       =  +2.75      403  |   +1.89  304 |   +0.86  782 |   +9.47  754 |  Colorado
 334  Andrija Jelavic           =  +2.74      332  |   +1.62  409 |   +1.12  591 |  +11.16  609 |  Ohio St.
 335  ROBBIE.AVILA              =  +2.74      188  |   +1.93  282 |   +0.81  820 |  +17.90  247 |  TCU
 336  Luigi Suigo               =  +2.73      320  |   +0.66 1045 |   +2.06  138 |   +9.12  777 |  Villanova
 337  Denzel Aberdeen           =  +2.72      369  |   +2.61  106 |   +0.11 1532 |  +15.44  372 |  Florida
 338  Kyle Jorgensen            =  +2.71      385  |   +1.56  443 |   +1.15  568 |   +7.23  948 |  Colorado St.
 339  Edwin Suarez Jr.          =  +2.71      180  |   +2.14  213 |   +0.57 1020 |   +9.56  747 |  Temple
 340  Omari Witherspoon         =  +2.71      323  |   +0.26 1419 |   +2.45   69 |  +18.44  226 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  London Jemison            =  +2.71      247  |   +3.04   45 |   -0.33 1990 |  +10.99  625 |  Alabama
 342  Arminas Vilkas            =  +2.70      275  |   +1.85  318 |   +0.85  784 |   +6.73  977 |  UT Martin
 343  Jordan Ross               =  +2.69      330  |   +1.97  271 |   +0.72  891 |  +13.25  481 |  California
 344  Tahj Staveskie            =  +2.69      285  |   +0.67 1033 |   +2.02  145 |  +12.78  512 |  Akron
 345  Jahda Swann               =  +2.69      116  |   +1.14  677 |   +1.55  331 |  +22.06  123 |  UCF
 346  Xavion Staton             =  +2.69      358  |   +3.00   51 |   -0.31 1969 |  +17.43  271 |  Oregon St.
 347  T.O. Barrett              =  +2.68      179  |   +0.56 1131 |   +2.13  126 |  +28.73   29 |  Vanderbilt
 348  Rueben Chinyelu           =  +2.68      318  |   +3.41   26 |   -0.73 2401 |  +16.91  294 |  Florida
 349  Thierry Darlan            =  +2.68      283  |   +3.13   40 |   -0.44 2118 |   +8.44  834 |  Santa Clara
 350  Kaden Gumbs               =  +2.68      245  |   +1.69  375 |   +0.98  692 |  +23.90   81 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Jack Benter               =  +2.68      317  |   +1.84  320 |   +0.83  801 |  +12.39  533 |  Purdue
 352  Aaron Bradshaw            =  +2.67      228  |   +1.04  739 |   +1.63  287 |   +8.79  806 |  Tennessee St.
 353  Jordan Pope               =  +2.65      367  |   +2.08  229 |   +0.58 1017 |  +17.04  288 |  Texas A&M
 354  Petar Majstorovic         =  +2.65      353  |   +1.71  368 |   +0.94  721 |  +10.18  688 |  Pepperdine
 355  Bangot Dak                =  +2.65      205  |   +1.63  400 |   +1.02  663 |  +28.12   33 |  Vanderbilt
 356  Kingston Tosi             =  +2.65      344  |   +1.54  448 |   +1.10  608 |  +21.10  151 |  Utah St.
 357  Tre Holloman              =  +2.65      359  |   +1.54  451 |   +1.10  611 |  +11.90  559 |  Grand Canyon
 358  James Scott               =  +2.64      336  |   +1.89  305 |   +0.75  858 |  +13.70  456 |  Georgia
 359  Sharron Young             =  +2.63      359  |   +0.84  893 |   +1.80  203 |   +5.84 1072 |  Western Ky.
 360  Cameron Williams          =  +2.63      137  |   +1.41  512 |   +1.22  514 |  +25.70   58 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Jean Aranguren            =  +2.63      331  |   +2.01  253 |   +0.62  975 |  +17.56  267 |  George Washington
 362  Christian Brown           =  +2.63       99  |   +1.24  613 |   +1.39  415 |  +33.73    5 |  Ole Miss
 363  C.J. Cox                  =  +2.62      353  |   +3.05   44 |   -0.42 2102 |  +11.18  608 |  Purdue
 364  Tyler Perkins             =  +2.62      427  |   +0.43 1254 |   +2.19  116 |   +8.07  861 |  Villanova
 365  Will Hornseth             =  +2.62      340  |   +2.36  161 |   +0.26 1364 |  +22.51  114 |  Utah St.
 366  Daniel Jacobsen           =  +2.62      365  |   +2.48  141 |   +0.14 1498 |  +10.67  652 |  Purdue
 367  Jaden Toombs              =  +2.61      352  |   +2.00  260 |   +0.61  987 |  +14.78  402 |  SMU
 368  Dimp Pernell              =  +2.60      322  |   +0.33 1348 |   +2.28   98 |  +21.34  138 |  Texas St.
 369  Mading Kuany              =  +2.60      129  |   +0.97  795 |   +1.64  281 |  +21.94  125 |  Georgia
 370  Keitenn Bristow           =  +2.60      147  |   +1.04  741 |   +1.56  325 |  +16.88  298 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Tariq Francis             =  +2.60      332  |   +1.79  335 |   +0.81  823 |  +13.06  496 |  Rutgers
 372  Christian Collins         =  +2.59      238  |   +1.01  766 |   +1.59  305 |  +18.22  235 |  Southern California
 373  Isaiah Denis              =  +2.59      119  |   +1.14  670 |   +1.44  391 |  +19.62  193 |  North Carolina
 374  Sergej Macura             =  +2.58      101  |   +0.98  783 |   +1.60  300 |  +37.84    2 |  UCLA
 375  Fredrick King             =  +2.58      152  |   +2.08  227 |   +0.50 1095 |  +13.22  484 |  Creighton
 376  Josh Pascarelli           =  +2.58      427  |   +0.95  808 |   +1.63  289 |   +5.07 1140 |  Colorado St.
 377  Ahmad Nowell              =  +2.57      267  |   +1.88  309 |   +0.70  917 |  +16.88  297 |  VCU
 378  Derwin Hodge              =  +2.57      215  |   +0.64 1065 |   +1.93  162 |   +2.63 1351 |  South Carolina St.
 379  Kristian Payne            =  +2.57      129  |   +1.01  758 |   +1.56  328 |  +14.59  413 |  CSU Bakersfield
 380  Logan Carey               =  +2.57      228  |   +1.04  735 |   +1.53  344 |  +15.09  385 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Hayden Jones              =  +2.57      196  |   +0.78  934 |   +1.79  207 |  +10.39  677 |  Wisconsin
 382  Wes Enis                  =  +2.57      462  |   +2.00  257 |   +0.57 1031 |   +7.82  896 |  Creighton
 383  Teagan Moore              =  +2.57      340  |   +1.32  572 |   +1.25  498 |   +6.79  972 |  Western Ky.
 384  Malique Ewin              =  +2.56      280  |   +2.24  190 |   +0.33 1278 |  +10.66  654 |  Oregon
 385  Torey Alston              =  +2.56      295  |   +2.99   53 |   -0.43 2111 |  +14.40  423 |  VCU
 386  Nikola Dzepina            =  +2.56      356  |   +1.50  473 |   +1.06  634 |   +6.12 1045 |  Washington
 387  Darin Smith, Jr.          =  +2.56      223  |   +2.42  151 |   +0.14 1492 |  +16.56  313 |  Rutgers
 388  Gavin Ward                =  +2.55      298  |   +1.72  361 |   +0.83  802 |   +5.24 1131 |  William & Mary
 389  Rubén Prey                =  +2.55      376  |   +0.97  792 |   +1.59  306 |  +15.53  366 |  St. John's (NY)
 390  Mantas Juzenas            =  +2.54      492  |   +2.47  143 |   +0.08 1580 |   +9.66  740 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Matas Deniusas            =  +2.54      290  |   +1.30  584 |   +1.24  506 |  +15.40  373 |  Rhode Island
 392  Myles Colvin              =  +2.54      224  |   +0.91  843 |   +1.63  288 |  +18.31  231 |  Cincinnati
 393  Josiah Moseley            =  +2.54      176  |   -0.59 2286 |   +3.13   17 |  +23.73   85 |  Texas Tech
 394  Justin Pippen             =  +2.53      373  |   +2.22  192 |   +0.31 1294 |   +9.29  764 |  Ohio St.
 395  Alex Lloyd                =  +2.53      162  |   +2.49  137 |   +0.03 1623 |  +24.68   69 |  Florida
 396  Tru Washington            =  +2.52      407  |   +0.89  854 |   +1.63  283 |  +10.62  657 |  Xavier
 397  Evan Ipsaro               =  +2.52      327  |   +1.19  645 |   +1.33  450 |  +10.41  674 |  Miami (OH)
 398  Christian Jones           =  +2.52      278  |   +1.98  269 |   +0.54 1048 |  +19.96  180 |  Murray St.
 399  Trey Parker               =  +2.52      302  |   +0.67 1039 |   +1.85  190 |  +11.25  601 |  Seton Hall
 400  Christian Gurdak          =  +2.51      275  |   +2.15  209 |   +0.36 1235 |  +13.78  453 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Caden Hinker              =  +2.51      314  |   +2.65   97 |   -0.14 1801 |   +9.39  757 |  Lamar University
 402  Josh Scovens              =  +2.51      455  |   +1.39  524 |   +1.12  597 |  +14.07  440 |  Davidson
 403  Mekhi Wallace             =  +2.49      134  |   +1.06  718 |   +1.43  398 |   +6.83  969 |  A&M-Corpus Christi
 404  Aaron McBride             =  +2.49      332  |   +0.91  845 |   +1.58  311 |   +6.24 1032 |  LMU (CA)
 405  James Nnaji               =  +2.49       99  |   +0.25 1440 |   +2.24  109 |  +26.62   45 |  George Mason
 406  Miro Little               =  +2.48      252  |   +0.87  867 |   +1.62  295 |  +15.09  384 |  UC Santa Barbara
 407  Jahari Long               =  +2.48      343  |   +1.44  503 |   +1.05  640 |  +12.60  524 |  Wichita St.
 408  Marcus Spears Jr.         =  +2.47      288  |   +0.48 1198 |   +2.00  149 |  +23.13   99 |  Texas
 409  Jaden Henley              =  +2.47      378  |   +0.39 1290 |   +2.08  137 |  +12.85  509 |  Grand Canyon
 410  Amarri Monroe             =  +2.47      294  |   +2.09  224 |   +0.38 1216 |  +19.97  178 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Lateef Patrick Jr         =  +2.46      331  |   +3.08   42 |   -0.62 2295 |  +11.90  560 |  Fordham
 412  Rowan Brumbaugh           =  +2.46      275  |   +0.81  914 |   +1.65  271 |  +13.46  474 |  SMU
 413  Jackson Fields            =  +2.46      309  |   +1.91  295 |   +0.55 1041 |   +9.94  716 |  Georgia Tech
 414  Blake Buchanan            =  +2.45      286  |   -0.39 2114 |   +2.85   31 |  +21.09  152 |  Iowa St.
 415  Alex Steen                =  +2.44      239  |   +2.29  176 |   +0.16 1479 |  +16.66  307 |  Florida St.
 416  Keyshuan Tillery          =  +2.44      417  |   +2.10  222 |   +0.34 1263 |  +10.18  690 |  Charlotte
 417  Magoon Gwath              =  +2.44      248  |   +0.62 1074 |   +1.81  200 |  +16.16  333 |  DePaul
 418  Chris Loofe               =  +2.43      288  |   +0.98  785 |   +1.46  381 |  +14.00  442 |  Tulsa
 419  Divine Ugochukwu          =  +2.43      274  |   +0.83  900 |   +1.60  299 |  +21.46  133 |  LSU
 420  Brock Harding             =  +2.43      435  |   +2.04  242 |   +0.38 1208 |  +13.93  447 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Dominick Stewart          =  +2.42      395  |   +1.63  404 |   +0.79  837 |   +8.76  807 |  Richmond
 422  Paul McNeil, Jr.          =  +2.42      452  |   +1.58  434 |   +0.84  797 |  +13.65  459 |  NC State
 423  Davion Thompson           =  +2.41      373  |   +1.94  280 |   +0.47 1122 |  +13.80  451 |  Arkansas
 424  Parker Gerrits            =  +2.41      322  |   +0.88  858 |   +1.53  342 |  +13.21  485 |  Wyoming
 425  Jacob Bannarbie           =  +2.41      284  |   +0.86  876 |   +1.56  327 |   +8.87  799 |  Providence
 426  Anthony Felesi            =  +2.41      349  |   +0.26 1423 |   +2.15  120 |  +15.93  346 |  Oklahoma St.
 427  Patton Pinkins            =  +2.41      322  |   +0.64 1066 |   +1.77  211 |  +20.61  165 |  Ole Miss
 428  Sam Hughes                =  +2.41      351  |   +1.12  687 |   +1.29  480 |   +7.35  935 |  Boston U.
 429  Ofri Naveh                =  +2.41      299  |   +1.61  414 |   +0.80  834 |   +4.53 1196 |  Middle Tenn.
 430  Luca Vincini              =  +2.41      151  |   +1.19  643 |   +1.21  516 |  +19.74  188 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Elzie Harrington          =  +2.40      350  |   +1.10  697 |   +1.31  468 |  +13.02  500 |  San Diego St.
 432  Mekhi Mason               =  +2.40      426  |   +1.33  562 |   +1.07  628 |   +9.07  779 |  San Jose St.
 433  Matthew Willenborg        =  +2.40      284  |   +1.57  436 |   +0.83  807 |   +8.32  836 |  Cal St. Fullerton
 434  Antwane Daniels           =  +2.40      162  |   +0.26 1417 |   +2.14  123 |  +13.03  499 |  Kennesaw St.
 435  Robert Miller III         =  +2.39      198  |   +1.27  600 |   +1.13  584 |  +22.81  107 |  Miami (FL)
 436  Donovan Atwell            =  +2.39      267  |   +0.06 1619 |   +2.33   86 |  +14.38  424 |  Texas Tech
 437  Kalek House               =  +2.38      243  |   +1.23  622 |   +1.15  566 |  +12.18  549 |  Xavier
 438  AJ Levine                 =  +2.38      158  |   +0.09 1593 |   +2.29   94 |  +12.92  506 |  Penn
 439  Ousmane Ndiaye            =  +2.38      189  |   +2.08  231 |   +0.30 1306 |  +14.26  429 |  Kentucky
 440  Bubz Alvarez              =  +2.38      261  |   +1.61  412 |   +0.77  852 |  +10.89  630 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Lefteris Liotopoulos      =  +2.38      223  |   +0.70 1002 |   +1.67  255 |  +17.24  278 |  St. John's (NY)
 442  Jalen Haynes              =  +2.38      394  |   +1.94  281 |   +0.44 1162 |   +8.14  854 |  Southern Ill.
 443  ZZ Clark                  =  +2.37      253  |   +1.45  499 |   +0.92  736 |   +6.17 1036 |  William & Mary
 444  Justin Begg               =  +2.36      293  |   +1.43  504 |   +0.93  730 |   +1.98 1419 |  Sam Houston
 445  Kamrin Oriol              =  +2.36      187  |   +2.27  180 |   +0.09 1570 |  +15.25  377 |  Akron
 446  Cord Stansberry           =  +2.36      159  |   +1.75  350 |   +0.61  983 |  +13.10  493 |  Missouri
 447  Trey McKenney             =  +2.36      441  |   +2.50  132 |   -0.15 1806 |   +8.59  822 |  Michigan
 448  Malachi Moreno            =  +2.35      342  |   +2.76   84 |   -0.41 2089 |  +10.55  665 |  Kentucky
 449  Jeremiah Wilkinson        =  +2.35      246  |   +0.58 1108 |   +1.77  215 |  +19.10  210 |  Arkansas
 450  Austin Herro              =  +2.35      272  |   +1.96  273 |   +0.39 1206 |   +7.56  919 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Roman Domon               =  +2.34      475  |   +1.63  403 |   +0.71  898 |  +17.65  263 |  Murray St.
 452  Promis N'Landu            =  +2.34      239  |   +1.83  323 |   +0.51 1079 |  +19.64  192 |  George Washington
 453  Isaiah Sy                 =  +2.33      241  |   +0.45 1233 |   +1.89  174 |  +14.82  398 |  San Diego St.
 454  Kanon Catchings           =  +2.33      363  |   +1.14  671 |   +1.19  544 |  +12.03  553 |  Georgia
 455  Jax Kerr                  =  +2.32      210  |   +2.34  165 |   -0.02 1685 |  +19.85  182 |  Saint Louis
 456  Pietro Iannuzzi           =  +2.32      112  |   +0.50 1177 |   +1.82  196 |  +13.62  461 |  CSU Bakersfield
 457  Corey Stephenson          =  +2.32      340  |   +0.97  791 |   +1.35  441 |  +19.24  204 |  Ole Miss
 458  Kevin Patton Jr.          =  +2.32      285  |   +1.87  312 |   +0.45 1146 |   -2.85 1858 |  Bethune-Cookman
 459  Jan Vide                  =  +2.32      117  |   +0.59 1099 |   +1.72  235 |  +25.31   64 |  Virginia
 460  Chase Thompson            =  +2.32      369  |   -0.08 1794 |   +2.40   75 |   +5.66 1092 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Trent Lincoln             =  +2.31      172  |   +0.71  998 |   +1.60  298 |  +22.33  118 |  TCU
 462  Hudson Greer              =  +2.31      261  |   -0.04 1741 |   +2.35   82 |   +9.80  729 |  Creighton
 463  Nate Pickens              =  +2.31      223  |   +1.12  686 |   +1.19  535 |  +17.66  262 |  BYU
 464  Bruce Branch III          =  +2.31      401  |   -0.60 2292 |   +2.91   28 |  +15.69  352 |  BYU
 465  Tyler Johnson             =  +2.31      286  |   +0.74  975 |   +1.56  323 |  +14.84  394 |  Virginia Tech
 466  Bobby Durkin              =  +2.30      294  |   +1.68  379 |   +0.62  972 |  +14.63  409 |  Minnesota
 467  Reed Bailey               =  +2.30      163  |   +0.99  776 |   +1.32  459 |  +19.24  203 |  St. John's (NY)
 468  JRob Croy                 =  +2.30      245  |   +1.73  355 |   +0.57 1027 |  +18.53  220 |  Arizona St.
 469  Efeosa Oliogu-Elabor      =  +2.30      288  |   +1.17  651 |   +1.13  587 |  +16.51  316 |  George Mason
 470  Franck Kepnang            =  +2.30      121  |   +0.07 1610 |   +2.22  111 |  +18.89  212 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Jordan Burks              =  +2.29      268  |   +2.28  179 |   +0.01 1647 |  +15.51  367 |  Oklahoma St.
 472  Jaylen Benard             =  +2.29      414  |   +2.16  206 |   +0.13 1512 |   +2.80 1334 |  Longwood
 473  George Kimble III         =  +2.28      247  |   +1.15  663 |   +1.13  580 |  +16.44  317 |  Auburn
 474  Jaylen Lawal              =  +2.28      323  |   +0.30 1387 |   +1.99  152 |  +11.99  555 |  Tulsa
 475  Juslin Bodo Bodo          =  +2.28      165  |   +1.54  450 |   +0.74  875 |  +19.58  194 |  Baylor
 476  John Carter               =  +2.28      263  |   +0.17 1509 |   +2.11  130 |  +15.99  338 |  Davidson
 477  Jonah Butler              =  +2.28      176  |   +1.52  459 |   +0.76  856 |  +14.55  415 |  Stony Brook
 478  Dillon Battie             =  +2.28      317  |   +2.33  167 |   -0.05 1705 |  +11.80  567 |  Wichita St.
 479  Gabriel Pozzato           =  +2.28      232  |   +1.08  711 |   +1.20  530 |  +15.58  360 |  Xavier
 480  Colben Landrew            =  +2.27      388  |   +0.95  819 |   +1.33  451 |  +12.64  523 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Riley Kugel               =  +2.27      352  |   +1.98  262 |   +0.29 1329 |   +8.07  859 |  UCF
 482  Rakim Chaney              =  +2.27      375  |   +0.66 1042 |   +1.60  297 |   +7.22  950 |  Valparaiso
 483  Justin Kirby              =  +2.26      308  |   +0.63 1072 |   +1.64  282 |  +10.24  683 |  Miami (OH)
 484  Cavin Holden              =  +2.26      290  |   +2.06  236 |   +0.20 1432 |   +3.67 1264 |  Montana St.
 485  Alvaro Folgueiras         =  +2.26      333  |   +1.77  343 |   +0.49 1101 |   +9.60  744 |  Louisville
 486  Luke Moore                =  +2.26      300  |   +1.08  713 |   +1.18  546 |   +0.73 1537 |  Central Ark.
 487  Khadim Mboup              =  +2.25      251  |   +0.67 1038 |   +1.59  309 |  +16.35  324 |  BYU
 488  Garrett Sundra            =  +2.25      321  |   +1.19  644 |   +1.06  630 |  +11.13  613 |  James Madison
 489  Jahari Williamson         =  +2.25      359  |   +0.68 1022 |   +1.57  322 |   +9.01  784 |  Pepperdine
 490  B.J. Edwards              =  +2.24      361  |   +1.35  549 |   +0.89  760 |   +9.86  723 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Cooper Campbell           =  +2.24      339  |   +1.89  302 |   +0.35 1251 |  +10.05  703 |  Liberty
 492  Jacobe Coleman            =  +2.23      336  |   +0.41 1271 |   +1.82  197 |   +1.13 1484 |  Sam Houston
 493  Colin Porter              =  +2.23      153  |   +1.33  565 |   +0.90  742 |  +19.23  205 |  Marquette
 494  Dillan Shaw               =  +2.23      442  |   +1.66  386 |   +0.57 1029 |  +12.83  511 |  Arizona St.
 495  Jacob Patrick             =  +2.23      104  |   +1.26  605 |   +0.97  703 |  +23.14   98 |  SMU
 496  Malik Presley             =  +2.22      165  |   +1.02  757 |   +1.21  523 |  +20.67  162 |  George Mason
 497  Ty Owens                  =  +2.22      316  |   +1.47  491 |   +0.75  861 |   +9.69  737 |  Tennessee Tech
 498  BJ Plummer                =  +2.22      262  |   +0.31 1365 |   +1.91  168 |   +2.13 1397 |  North Florida
 499  Cade Phillips             =  +2.22      169  |   +1.01  761 |   +1.21  520 |  +28.93   27 |  Texas A&M
 500  Shon Abaev                =  +2.22      191  |   +1.05  732 |   +1.17  554 |  +21.82  131 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Qayden Samuels            =  +2.22      284  |   +2.00  261 |   +0.22 1406 |   +5.61 1093 |  Alabama
 502  Jerrell Colbert           =  +2.22      168  |   +0.70 1004 |   +1.52  348 |  +14.67  408 |  McNeese
 503  Braden East               =  +2.22      151  |   +0.89  856 |   +1.33  449 |  +22.78  109 |  Houston
 504  Tahaad Pettiford          =  +2.21      297  |   +1.91  292 |   +0.30 1308 |  +15.15  382 |  Auburn
 505  Patrick Wessler           =  +2.21      342  |   +1.69  374 |   +0.52 1078 |  +11.10  615 |  UNCW
 506  Jared Turner              =  +2.21      317  |   +1.96  272 |   +0.25 1382 |   +7.92  879 |  Old Dominion
 507  Martin Carrere            =  +2.21      119  |   +1.25  606 |   +0.95  714 |  +28.13   32 |  Virginia
 508  Joe Sterling              =  +2.21      173  |   +1.60  424 |   +0.61  984 |  +26.36   49 |  Texas
 509  Parker Robinson           =  +2.20      157  |   +1.77  340 |   +0.43 1169 |  +22.30  119 |  Oklahoma St.
 510  Louie Semona              =  +2.20      165  |   +1.45  496 |   +0.75  866 |  +12.18  548 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Tylik Weeks               =  +2.19      400  |   +1.14  673 |   +1.05  635 |   +5.66 1090 |  Memphis
 512  Joshua Dent               =  +2.19      486  |   +2.25  186 |   -0.06 1719 |   +9.18  771 |  Saint Mary's (CA)
 513  Amani Hansberry           =  +2.18      360  |   +1.73  357 |   +0.46 1144 |  +14.96  392 |  Virginia Tech
 514  Tanner Toolson            =  +2.18      341  |   +2.44  147 |   -0.26 1912 |  +15.31  375 |  TCU
 515  Gicarri Harris            =  +2.18      281  |   +2.84   76 |   -0.66 2355 |  +11.21  604 |  Purdue
 516  Kenny Noland              =  +2.18      161  |   +0.42 1265 |   +1.76  216 |  +15.16  381 |  Michigan
 517  Owen Foxwell              =  +2.18      365  |   +0.45 1230 |   +1.73  229 |   +7.56  920 |  Wisconsin
 518  RJ Johnson                =  +2.18      327  |   +0.68 1027 |   +1.50  362 |  +10.14  696 |  Mississippi St.
 519  Noah Barnett              =  +2.18      325  |   +2.53  126 |   -0.36 2022 |   +4.02 1237 |  Vermont
 520  Efe Demirel               =  +2.18      317  |   +1.09  699 |   +1.08  623 |  +12.32  540 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Ethan Roberts             =  +2.17      334  |   +0.94  825 |   +1.23  509 |  +14.44  421 |  Notre Dame
 522  Cam Hutson                =  +2.16      218  |   +1.45  498 |   +0.71  897 |  +18.59  219 |  Saint Louis
 523  Braydon Hawthorne         =  +2.16      188  |   +0.99  777 |   +1.18  550 |  +14.71  406 |  Kentucky
 524  Samis Calderon            =  +2.16      322  |   +0.66 1047 |   +1.50  363 |  +10.59  660 |  Butler
 525  Josiah Lake II            =  +2.16      470  |   +1.80  329 |   +0.36 1239 |  +14.12  438 |  Oregon St.
 526  Filip Petkovski           =  +2.16      314  |   +1.32  569 |   +0.83  799 |   +4.96 1152 |  UT Martin
 527  Terrence Hill Jr.         =  +2.15      325  |   -0.12 1844 |   +2.27  100 |  +11.58  585 |  Tennessee
 528  Baraka Okojie             =  +2.14      363  |   +0.04 1637 |   +2.10  133 |  +14.75  403 |  George Mason
 529  Braeden Shrewsberry       =  +2.13      401  |   +2.45  145 |   -0.32 1986 |  +11.89  561 |  Notre Dame
 530  Tristian Ford             =  +2.13      393  |   +2.64  100 |   -0.52 2192 |   +8.28  839 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Mason Klabo               =  +2.12      307  |   +2.72   88 |   -0.60 2272 |   +6.74  975 |  Illinois St.
 532  Conrad Martinez           =  +2.12      221  |   +0.92  835 |   +1.19  539 |  +16.90  296 |  High Point
 533  Kalu Anya                 =  +2.11      168  |   +0.47 1203 |   +1.64  279 |  +21.00  154 |  Virginia
 534  Gavin Placide             =  +2.11      422  |   +1.12  689 |   +0.99  686 |  +13.90  450 |  Wake Forest
 535  KJ LaMonte                =  +2.11      331  |   +1.11  690 |   +0.99  685 |   -1.41 1717 |  Mercer
 536  Brayden O'Connor          =  +2.10      380  |   +0.14 1546 |   +1.96  159 |  +14.51  417 |  George Mason
 537  Jahnathan Lamothe         =  +2.10      262  |   +0.25 1441 |   +1.85  187 |  +10.86  633 |  UNCW
 538  Malachi Richmond          =  +2.10      219  |   +1.30  587 |   +0.80  832 |   -0.97 1684 |  Eastern Wash.
 539  Sebastian Rancik          =  +2.09      456  |   +2.01  254 |   +0.08 1573 |  +11.60  583 |  Florida St.
 540  Anthony Ponga             =  +2.09      281  |   +1.58  428 |   +0.51 1086 |   +6.85  968 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Isaia Howard              =  +2.08      307  |   +1.52  461 |   +0.56 1032 |  +13.46  473 |  Iowa
 542  Goc Malual                =  +2.08      124  |   -1.24 2795 |   +3.33   11 |  +17.75  254 |  Colorado
 543  DeMarcus Surratt          =  +2.07      246  |   +1.91  296 |   +0.17 1470 |   +1.22 1478 |  Bellarmine
 544  Emmanuel Manyuon          =  +2.07      339  |   -0.20 1924 |   +2.27  101 |   +8.39  835 |  Marshall
 545  Karim Rtail               =  +2.07      210  |   +3.15   39 |   -1.09 2719 |   +5.48 1108 |  Campbell
 546  Max Vanlaningham          =  +2.06      113  |   +0.45 1232 |   +1.62  294 |   +5.31 1124 |  Long Beach St.
 547  Jordan Watford            =  +2.05      456  |   +2.50  135 |   -0.45 2124 |   +1.02 1500 |  Queens (NC)
 548  Jaxon Johnson             =  +2.05      202  |   +0.85  880 |   +1.19  538 |   +9.19  770 |  Utah
 549  Zoom Diallo               =  +2.05      344  |   +0.78  938 |   +1.27  487 |  +10.56  663 |  Kentucky
 550  Naithan George            =  +2.04      458  |   +0.68 1026 |   +1.37  426 |  +14.52  416 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Filip Jovic               =  +2.04       99  |   +1.98  268 |   +0.07 1588 |  +30.27   17 |  UCLA
 552  Bryson Tiller             =  +2.04      377  |   +1.19  640 |   +0.85  786 |  +11.68  576 |  Missouri
 553  Aden Holloway             =  +2.04      352  |   +1.70  372 |   +0.35 1259 |   +2.85 1329 |  Alabama
 554  Zach Halligan             =  +2.03      193  |   +0.58 1115 |   +1.45  383 |  +13.48  470 |  Akron
 555  Timothy Bollin            =  +2.03      291  |   +0.26 1425 |   +1.77  212 |   +4.56 1193 |  Brown
 556  Joey Chammaa              =  +2.02      428  |   +1.12  685 |   +0.90  744 |   +7.89  885 |  San Jose St.
 557  Jakub Nečas               =  +2.02      304  |   +0.83  901 |   +1.19  536 |  +15.57  361 |  South Carolina
 558  Tajh Ariza                =  +2.02      211  |   +0.48 1191 |   +1.54  337 |   +9.39  758 |  Oregon
 559  Jaion Pitt                =  +2.02      387  |   +1.16  658 |   +0.85  783 |   +6.27 1028 |  Pacific
 560  Ben Waller                =  +2.01      214  |   +1.98  264 |   +0.03 1629 |   +1.53 1456 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Mason Bendinger           =  +2.01      200  |   +1.63  401 |   +0.38 1213 |   +8.99  786 |  Western Mich.
 562  Imanuel Zorgvol           =  +2.01      201  |   +0.68 1021 |   +1.33  452 |   +1.43 1466 |  Hofstra
 563  Jamarion Batemon          =  +2.01      283  |   +1.58  431 |   +0.43 1170 |  +18.52  221 |  Iowa St.
 564  Aleksas Bieliauskas       =  +2.01      306  |   +0.71 1000 |   +1.30  473 |  +12.97  502 |  South Carolina
 565  Chris Howell              =  +2.00      240  |   +2.02  249 |   -0.02 1684 |  +11.68  577 |  New Mexico
 566  Enel St. Bernard          =  +2.00      290  |   +0.98  780 |   +1.02  662 |   +1.46 1463 |  Sam Houston
 567  Noah Taitz                =  +2.00      153  |   +0.85  878 |   +1.14  572 |   +3.14 1307 |  Lindenwood
 568  Deron Rippey Jr.          =  +1.99      146  |   +0.26 1424 |   +1.74  226 |  +20.47  169 |  Duke
 569  Alex Zakheim              =  +1.99      181  |   +0.90  852 |   +1.10  613 |  +11.70  574 |  Boston U.
 570  Gavin Sykes               =  +1.99      298  |   +0.37 1311 |   +1.62  292 |  +13.97  445 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Carmelo Pacheco           =  +1.99      268  |   +2.86   72 |   -0.87 2537 |   +7.89  887 |  UCF
 572  Drew Fielder              =  +1.99      290  |   +2.13  216 |   -0.14 1800 |   +5.22 1133 |  Alabama
 573  Rob Lee Jr.               =  +1.99      258  |   +1.65  395 |   +0.34 1269 |   +6.03 1056 |  Western Mich.
 574  Max Weisbrod              =  +1.99      399  |   +3.64   17 |   -1.65 3046 |   +3.57 1269 |  NIU
 575  Jaden Brown               =  +1.98      149  |   +0.61 1087 |   +1.37  423 |  +11.78  568 |  Fairfield
 576  CJ Shaw                   =  +1.98      278  |   +0.58 1104 |   +1.39  411 |  +13.50  469 |  UC Santa Barbara
 577  Davante Hackett           =  +1.98      223  |   +1.58  429 |   +0.39 1200 |  +10.93  628 |  Tennessee Tech
 578  Pop Isaacs                =  +1.97      354  |   +1.02  755 |   +0.95  715 |  +10.00  707 |  Oklahoma
 579  Kamai Samuels             =  +1.97      287  |   +2.56  120 |   -0.60 2273 |   +9.46  755 |  Tennessee Tech
 580  CJ Worsham                =  +1.96      205  |   +1.43  505 |   +0.53 1066 |   +3.27 1296 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Kendyl Sanders            =  +1.96      127  |   +1.34  555 |   +0.62  979 |  +18.19  237 |  Mississippi St.
 582  Roor Akhuar               =  +1.95      219  |   +0.76  962 |   +1.19  534 |  +13.38  479 |  Fordham
 583  Adrian Wooley             =  +1.95      393  |   +1.65  393 |   +0.30 1316 |   +7.79  897 |  Louisville
 584  Michael Zanoni            =  +1.95      440  |   +1.44  502 |   +0.51 1085 |   +5.85 1068 |  Penn
 585  Micah Robinson            =  +1.95      429  |   +2.10  221 |   -0.15 1812 |  +13.07  494 |  TCU
 586  Kai Shinholster           =  +1.94      194  |   +0.44 1238 |   +1.50  357 |  +13.63  460 |  Minnesota
 587  Jalen Haralson            =  +1.94      219  |   +1.92  287 |   +0.02 1638 |  +12.21  545 |  Tennessee
 588  Jason Clarke Jr.          =  +1.94      214  |   +0.95  806 |   +0.99  691 |   +5.66 1091 |  IU Indy
 589  Alex Dickeson             =  +1.94      362  |   +1.52  460 |   +0.42 1181 |   +9.36  759 |  Colorado
 590  Bryce Slay                =  +1.94      388  |   +1.27  597 |   +0.66  941 |   +7.51  923 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Caleb Williams            =  +1.93      286  |   +1.35  553 |   +0.59 1007 |  +11.68  578 |  Georgetown
 592  Josiah Sanders            =  +1.93      117  |   +1.31  577 |   +0.62  974 |   +2.75 1340 |  Montana
 593  Kaiden Bailey             =  +1.93      185  |   +0.76  954 |   +1.16  559 |  +12.38  535 |  Georgia Tech
 594  Shaun Arnold              =  +1.92      261  |   +0.82  909 |   +1.10  612 |  +10.70  650 |  Tennessee Tech
 595  Niccolo Moretti           =  +1.92      292  |   +1.65  392 |   +0.26 1361 |  +10.57  662 |  Lamar University
 596  Bubu Benjamin             =  +1.92      320  |   +0.57 1122 |   +1.34  443 |   +7.24  946 |  Old Dominion
 597  Kaspar Sepp               =  +1.92      249  |   +1.05  731 |   +0.86  776 |   +7.34  938 |  Cornell
 598  Josh Gatete               =  +1.91      244  |   +1.43  506 |   +0.48 1108 |   +9.13  776 |  Air Force
 599  Zvonimir Ivisic           =  +1.91      145  |   +0.44 1236 |   +1.47  373 |  +23.96   80 |  Illinois
 600  Onyx Nnani                =  +1.91      362  |   +0.62 1077 |   +1.29  477 |   -1.97 1783 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Paulius Murauskas         =  +1.91      461  |   +1.21  633 |   +0.69  919 |  +12.67  521 |  Arizona St.
 602  Braden Frager             =  +1.90      382  |   +1.64  396 |   +0.26 1367 |  +18.87  213 |  Nebraska
 603  Jacolb Fredson-Cole       =  +1.90      403  |   +1.98  267 |   -0.08 1741 |   +3.55 1275 |  Georgia St.
 604  Derin Saran               =  +1.90      413  |   +2.59  110 |   -0.69 2382 |   +7.87  889 |  Richmond
 605  Sekou Konneh              =  +1.90      236  |   +1.92  286 |   -0.02 1686 |  +10.41  675 |  San Diego
 606  Ayden Evans               =  +1.89      265  |   +0.22 1458 |   +1.66  260 |   +0.15 1589 |  Maine
 607  Malik Reneau              =  +1.89      242  |   +1.38  528 |   +0.50 1089 |  +20.95  157 |  Miami (FL)
 608  Trent Mosquera            =  +1.88      358  |   +1.05  728 |   +0.83  805 |   +8.65  817 |  Tennessee Tech
 609  Joah Chappelle            =  +1.88      259  |   +0.48 1195 |   +1.41  405 |   +6.20 1034 |  Tulane
 610  Myles Rigsby              =  +1.88      336  |   -0.10 1822 |   +1.99  151 |  +11.42  594 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Jakai Newton              =  +1.88      364  |   +0.24 1448 |   +1.64  274 |   +2.62 1352 |  UMass Lowell
 612  Brogan Madson             =  +1.88      243  |   +1.03  746 |   +0.85  791 |   +7.58  918 |  St. Thomas (MN)
 613  Evan Chatman              =  +1.88      201  |   -0.44 2149 |   +2.31   90 |  +15.14  383 |  Baylor
 614  Renars Sondors            =  +1.87      213  |   +1.77  342 |   +0.10 1549 |  +11.76  571 |  Wyoming
 615  Koren Johnson             =  +1.87      189  |   -0.00 1692 |   +1.88  179 |   +6.30 1026 |  Portland St.
 616  Amarion Dickerson         =  +1.87      272  |   +1.75  349 |   +0.12 1523 |  +10.83  636 |  Grand Canyon
 617  Kory Mincy                =  +1.87      369  |   +0.55 1138 |   +1.32  458 |  +12.84  510 |  South Carolina
 618  Trent Perry               =  +1.87      309  |   +0.43 1256 |   +1.44  397 |  +19.77  186 |  UCLA
 619  Jacob Lanier              =  +1.86      101  |   +0.97  793 |   +0.90  756 |  +27.41   36 |  Nebraska
 620  Amari Evans               =  +1.86      224  |   +1.79  336 |   +0.08 1581 |  +25.50   61 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Mike Nwoko                =  +1.86      307  |   +0.02 1656 |   +1.84  191 |  +11.60  582 |  Xavier
 622  Martin Kheil              =  +1.86      187  |   +0.14 1544 |   +1.72  242 |   +8.10  856 |  Iona
 623  Tavari Johnson            =  +1.86      370  |   +2.20  197 |   -0.34 2004 |   +4.17 1225 |  Col. of Charleston
 624  Fawaz "Tacko" Ifaola      =  +1.86      220  |   +1.84  321 |   +0.01 1645 |   +4.36 1206 |  Fla. Atlantic
 625  Darrion Williams          =  +1.85      275  |   +0.82  910 |   +1.03  654 |  +13.38  478 |  Texas Tech
 626  Cole Franklin             =  +1.84      252  |   +0.82  906 |   +1.02  657 |   +6.35 1019 |  North Texas
 627  Sader Servilus            =  +1.84      176  |   -0.03 1727 |   +1.87  181 |  +11.14  611 |  Valparaiso
 628  Marcus Johnson            =  +1.83      316  |   +1.69  378 |   +0.15 1486 |  +12.01  554 |  South Carolina
 629  Denton Forsythe           =  +1.83      170  |   +0.55 1133 |   +1.28  484 |  +16.28  328 |  Tulsa
 630  Xabi Lopez                =  +1.83      123  |   +1.63  402 |   +0.20 1430 |   +8.58  823 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Kajus Kublickas           =  +1.83      295  |   +0.56 1127 |   +1.27  489 |   +2.74 1342 |  South Dakota
 632  Tristan Vukotic           =  +1.83      129  |   +1.75  347 |   +0.07 1585 |  +11.57  586 |  Rice
 633  Nordin Kapic              =  +1.83      343  |   +1.72  360 |   +0.10 1547 |   +1.19 1480 |  Campbell
 634  Cooper Bowser             =  +1.83      322  |   +0.08 1605 |   +1.75  220 |  +14.44  422 |  Arkansas
 635  Kash Polk                 =  +1.83      198  |   +1.18  650 |   +0.65  949 |   +4.19 1222 |  Jacksonville St.
 636  Jake Fiegen               =  +1.82      422  |   +0.01 1676 |   +1.81  199 |   +7.68  909 |  Villanova
 637  Jordan Smith Jr           =  +1.82      340  |   +1.90  299 |   -0.08 1749 |  +10.23  684 |  Arkansas
 638  Siebe Ledegen             =  +1.81      310  |   +1.57  437 |   +0.24 1392 |   +8.69  812 |  Ohio
 639  Courterius Scott          =  +1.81      163  |   -0.90 2539 |   +2.71   42 |   +8.95  792 |  SFA
 640  Rikus Schulte             =  +1.81      197  |   +0.61 1085 |   +1.20  531 |  +13.69  458 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Andrew Meadow             =  +1.80      288  |   +1.91  291 |   -0.11 1776 |   +7.60  916 |  Oregon
 642  Gallagher Placide         =  +1.80      303  |   +0.98  781 |   +0.82  813 |  +15.78  350 |  Wake Forest
 643  Maper Maker               =  +1.80      117  |   +2.21  194 |   -0.41 2081 |  +20.40  170 |  Arkansas
 644  Matt Able                 =  +1.80      369  |   +2.27  182 |   -0.47 2146 |   +6.11 1048 |  North Carolina
 645  Sayerr Senghore           =  +1.79      112  |   +1.27  599 |   +0.52 1070 |   +7.99  872 |  Binghamton
 646  Trey Pearson              =  +1.79      171  |   +0.58 1110 |   +1.21  517 |  +19.22  207 |  High Point
 647  Aziz Olajuwon             =  +1.79      325  |   +1.39  521 |   +0.40 1199 |  +10.00  708 |  Stanford
 648  Trey Green                =  +1.79      384  |   +2.16  207 |   -0.37 2039 |  +12.29  541 |  Saint Louis
 649  Acen Jimenez              =  +1.78      173  |   +1.12  683 |   +0.66  940 |   +8.64  818 |  Dartmouth
 650  Jakub Szumert             =  +1.78      293  |   +0.13 1560 |   +1.65  264 |  +15.29  376 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Davis Fogle               =  +1.77      371  |   +0.77  951 |   +1.00  676 |   +6.62  987 |  Gonzaga
 652  TJ Drain                  =  +1.77      167  |   +1.93  285 |   -0.16 1817 |  +14.11  439 |  Liberty
 653  Robert Vaihola            =  +1.77      341  |   +0.53 1152 |   +1.24  505 |   +9.76  731 |  San Jose St.
 654  Justin Román              =  +1.77      227  |   +0.45 1219 |   +1.31  462 |   +7.56  921 |  FIU
 655  Braden Pierce             =  +1.77      259  |   +0.45 1222 |   +1.31  461 |   +6.10 1049 |  Col. of Charleston
 656  Alex Couto                =  +1.76      150  |   +1.35  546 |   +0.41 1183 |   +5.15 1137 |  Oral Roberts
 657  Caleb Sanders             =  +1.76      353  |   +2.88   71 |   -1.12 2739 |   +6.13 1042 |  Tennessee Tech
 658  Jonah Hinton              =  +1.75      301  |   +1.58  433 |   +0.17 1462 |  +13.92  448 |  Rhode Island
 659  Andrew Phillips           =  +1.75      205  |   +1.74  351 |   +0.00 1658 |  +19.12  209 |  George Washington
 660  Keelan Steele             =  +1.74      147  |   +0.96  803 |   +0.78  839 |   +5.54 1104 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Rashad King               =  +1.74      484  |   +0.92  837 |   +0.82  812 |   -0.75 1665 |  Northeastern
 662  Marcus Millender          =  +1.74      363  |   +1.21  629 |   +0.53 1067 |  +12.12  550 |  Georgia
 663  Zaide Lowery              =  +1.74      249  |   +0.14 1547 |   +1.60  302 |   +7.89  886 |  Dayton
 664  Mark Mitchell             =  +1.74      242  |   +1.57  442 |   +0.17 1467 |  +16.30  325 |  Missouri
 665  Jason Crowe Jr            =  +1.74      433  |   +0.93  827 |   +0.80  830 |  +11.00  622 |  Missouri
 666  Jayden Jones              =  +1.74      219  |   -0.37 2093 |   +2.11  129 |   +4.58 1188 |  Tennessee St.
 667  Spencer Mahoney           =  +1.74      141  |   +0.84  891 |   +0.89  757 |   +3.98 1240 |  Denver
 668  Jojo McIver               =  +1.73      304  |   +0.73  985 |   +1.01  673 |   +5.47 1111 |  Colorado St.
 669  Khaden Bennett            =  +1.73      376  |   +1.56  445 |   +0.18 1458 |  +10.75  643 |  Wyoming
 670  Austin Parks              =  +1.73      271  |   +0.62 1081 |   +1.11  603 |   +4.59 1184 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Will Garlock              =  +1.73      206  |   +0.30 1381 |   +1.43  402 |   +8.18  850 |  Wisconsin
 672  Money Williams            =  +1.73      336  |   +1.14  668 |   +0.58 1015 |  +11.88  563 |  Boston College
 673  Sammy Jackson             =  +1.73      117  |   +0.33 1350 |   +1.40  407 |  +23.29   93 |  VCU
 674  Roddy Gayle Jr.           =  +1.72      316  |   +0.24 1445 |   +1.47  370 |   +7.44  928 |  Michigan
 675  Xavier Edmonds            =  +1.71      320  |   +1.36  542 |   +0.36 1238 |  +14.47  419 |  TCU
 676  TJ Nadeau                 =  +1.70      358  |   +1.16  657 |   +0.54 1049 |   +3.97 1242 |  Tulane
 677  Chris Davis Jr            =  +1.70      457  |   +1.51  471 |   +0.20 1435 |   +7.48  926 |  South Fla.
 678  Andrew Alekseyenko        =  +1.70      235  |   +0.65 1053 |   +1.05  637 |   +2.07 1403 |  Colgate
 679  Harry Bates               =  +1.70      235  |   +0.57 1123 |   +1.13  582 |   +1.05 1497 |  Denver
 680  Kam Craft                 =  +1.70      392  |   +1.38  527 |   +0.32 1287 |   +8.23  845 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Michael Phillips II       =  +1.70      158  |   +0.96  797 |   +0.73  882 |  +21.65  132 |  Marquette
 682  Vincent Neugebauer        =  +1.69      293  |   +0.23 1450 |   +1.46  380 |   +4.76 1168 |  Belmont
 683  Panagiotis Pagonis        =  +1.69      285  |   +0.76  957 |   +0.93  729 |   +4.66 1178 |  Drexel
 684  Maxim Logue               =  +1.69      133  |   +0.39 1295 |   +1.30  470 |  +10.73  644 |  Memphis
 685  Dylan Darling             =  +1.69      388  |   -0.05 1755 |   +1.73  227 |  +11.50  589 |  Grand Canyon
 686  Brewer Carruth            =  +1.68      111  |   -0.10 1819 |   +1.79  208 |   +4.33 1208 |  Southern Miss.
 687  Andreas Holst             =  +1.68      138  |   +2.04  243 |   -0.35 2017 |   +6.60  993 |  FIU
 688  Amare Bynum               =  +1.68      446  |   +1.98  263 |   -0.30 1960 |   +7.85  893 |  Ohio St.
 689  Austin Maurer             =  +1.68      252  |   -0.75 2408 |   +2.43   73 |   +9.03  783 |  Stanford
 690  Eric Mahaffey             =  +1.68      202  |   +0.87  868 |   +0.81  819 |  +15.73  351 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Connor Igoe               =  +1.68      355  |   +0.09 1590 |   +1.59  307 |   +7.91  883 |  Columbia
 692  Owen Freeman              =  +1.68      201  |   +2.32  169 |   -0.64 2331 |  +14.83  396 |  Auburn
 693  Grant Randall             =  +1.67      394  |   +1.54  452 |   +0.13 1505 |   +6.76  973 |  Dayton
 694  Izzy Miles                =  +1.67      183  |   +1.13  681 |   +0.55 1047 |   +3.61 1268 |  Northwestern St.
 695  Jameel Brown              =  +1.67      210  |   +0.16 1518 |   +1.50  356 |   +8.22  846 |  Delaware
 696  Brant Byers               =  +1.66      305  |   -0.32 2040 |   +1.98  153 |   +8.03  866 |  Penn St.
 697  Jayden Tyler              =  +1.66      160  |   +0.44 1249 |   +1.22  512 |   +0.50 1561 |  Youngstown St.
 698  Drayton Jones             =  +1.66      334  |   +1.53  458 |   +0.13 1509 |   +9.83  727 |  Butler
 699  Carlos Medlock Jr.        =  +1.66      173  |   +1.49  483 |   +0.17 1472 |  +17.30  276 |  Michigan St.
 700  Ahmere Carson             =  +1.65      318  |   +1.10  695 |   +0.55 1045 |   +0.47 1566 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Kaden Magwood             =  +1.65      180  |   +1.11  691 |   +0.53 1059 |  +15.97  340 |  Murray St.
 702  Elijah Moore              =  +1.64      358  |   +1.59  425 |   +0.05 1601 |   +7.26  944 |  McNeese
 703  Jonas Nichols             =  +1.64      157  |   +1.69  376 |   -0.05 1706 |  +10.34  681 |  Houston Christian
 704  Taj Manning               =  +1.64      180  |   +0.30 1384 |   +1.34  444 |  +21.37  136 |  Iowa St.
 705  Will Heimbrodt            =  +1.64      389  |   +0.11 1571 |   +1.53  347 |  +13.48  471 |  Seattle U
 706  Jace Whiting              =  +1.64      262  |   +1.56  444 |   +0.08 1577 |   +9.52  750 |  UTEP
 707  Justin Nordin             =  +1.63      126  |   +0.21 1473 |   +1.43  401 |   +0.96 1511 |  Navy
 708  Miles Rubin               =  +1.63      273  |   +0.62 1076 |   +1.01  672 |  +11.30  597 |  Tennessee
 709  Dorian Grosber            =  +1.63      474  |   +1.06  721 |   +0.57 1023 |   -0.72 1662 |  Northeastern
 710  Avantae Parker            =  +1.62      367  |   +0.80  919 |   +0.82  809 |   +1.01 1501 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Chris Tadjo               =  +1.62      261  |   +0.07 1611 |   +1.55  330 |   +9.16  773 |  Santa Clara
 712  Teodor Simic              =  +1.62      196  |   +0.66 1049 |   +0.96  712 |   +2.01 1414 |  UT Arlington
 713  Derrick Green             =  +1.62      225  |   -1.01 2614 |   +2.63   53 |   +2.98 1319 |  Coastal Carolina
 714  Riccardo Greppi           =  +1.61      203  |   +0.04 1645 |   +1.58  317 |   +1.76 1439 |  Sam Houston
 715  Tyler Jackson             =  +1.61      143  |   +0.58 1107 |   +1.03  652 |   +0.84 1523 |  Hampton
 716  Dallis Dillard            =  +1.61      255  |   +0.96  802 |   +0.65  950 |   +4.00 1238 |  Temple
 717  Oskar Giltay              =  +1.61      185  |   -0.13 1856 |   +1.74  225 |  +15.97  342 |  UConn
 718  Jonas Boulefaa            =  +1.61      186  |   +1.53  457 |   +0.07 1583 |  +19.74  187 |  Murray St.
 719  Ben Defty                 =  +1.60      233  |   +0.42 1262 |   +1.18  545 |  +16.03  337 |  Arizona St.
 720  Chaz Watson               =  +1.60      277  |   +1.16  659 |   +0.44 1158 |   +9.28  766 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Bilal Abdur-Rahman        =  +1.60      156  |   +0.19 1488 |   +1.42  403 |   +0.78 1531 |  Alabama A&M
 722  Cameron Holmes            =  +1.60      220  |   +1.50  479 |   +0.10 1555 |  +15.55  362 |  Arizona
 723  Braden Hausen             =  +1.59      375  |   +0.44 1243 |   +1.15  567 |  +11.23  602 |  High Point
 724  Kevin Overton             =  +1.59      247  |   -0.38 2100 |   +1.97  157 |  +14.45  420 |  Auburn
 725  Jaquay Randolph           =  +1.59      321  |   +1.35  544 |   +0.23 1395 |   +0.49 1565 |  Portland St.
 726  Yanis Bamba               =  +1.59      169  |   -0.74 2395 |   +2.32   88 |   -0.34 1630 |  Maine
 727  Arne Osojnik              =  +1.59      130  |   -0.28 2003 |   +1.86  183 |   +5.85 1069 |  Northwestern St.
 728  Kenyon Giles              =  +1.58      348  |   +1.79  332 |   -0.21 1867 |  +11.61  581 |  Wichita St.
 729  Keyon Kensie Jr.          =  +1.58      170  |   +0.92  842 |   +0.66  939 |  +10.44  670 |  Nevada
 730  Halvine Dzellat           =  +1.58      339  |   +0.31 1368 |   +1.26  491 |  +13.47  472 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  PJ Haggerty               =  +1.58      323  |   -0.01 1701 |   +1.59  308 |  +10.96  627 |  Texas A&M
 732  Jovan Milicevic           =  +1.57      338  |   +0.43 1251 |   +1.13  577 |  +10.88  631 |  Xavier
 733  Jalin Holland             =  +1.56      304  |   +0.33 1344 |   +1.24  507 |   +8.98  788 |  Colorado
 734  Darnell Lloyd IV          =  +1.56      183  |   -0.95 2577 |   +2.51   58 |   +9.53  748 |  Boston U.
 735  Kaleb Banks               =  +1.56      207  |   +0.59 1100 |   +0.97  706 |  +11.85  564 |  Tulsa
 736  Andrea Holden             =  +1.56      319  |   +1.05  725 |   +0.50 1090 |   +9.62  742 |  Wright St.
 737  Tanner Davis              =  +1.55      113  |   +1.05  733 |   +0.50 1087 |   +9.29  763 |  Utah Valley
 738  Jake Wahlin               =  +1.55      307  |   +0.32 1352 |   +1.23  510 |  +14.30  428 |  BYU
 739  Walter Campbell           =  +1.55      136  |   +0.31 1370 |   +1.24  503 |   -0.27 1627 |  LSU New Orleans
 740  Davion Hannah             =  +1.54      184  |   -0.18 1895 |   +1.72  241 |  +17.21  280 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  CJ O'Hara                 =  +1.54      315  |   +0.92  839 |   +0.62  970 |   +9.15  774 |  Wright St.
 742  Kachi Nzeh                =  +1.54      310  |   +0.23 1455 |   +1.31  464 |   +4.90 1161 |  Delaware
 743  Jaylon Dean-Vines         =  +1.54      247  |   +1.26  603 |   +0.28 1342 |   +8.90  797 |  McNeese
 744  Brigham Rogers            =  +1.53      359  |   -0.12 1843 |   +1.65  268 |  +17.68  259 |  Murray St.
 745  Anthony Pacciarelli       =  +1.53       99  |   +0.47 1204 |   +1.06  632 |   +9.25  768 |  Manhattan
 746  Tyler Bike                =  +1.53      427  |   +0.41 1277 |   +1.12  595 |   -0.38 1636 |  New Hampshire
 747  Jaland Lowe               =  +1.52      491  |   +1.67  384 |   -0.14 1802 |   +7.66  912 |  Georgetown
 748  Braeden Smith             =  +1.52      409  |   +1.90  297 |   -0.38 2062 |  +11.69  575 |  Notre Dame
 749  Martin Kalu               =  +1.52      297  |   +1.53  456 |   -0.01 1676 |   +3.56 1272 |  Col. of Charleston
 750  Eric Michaels             =  +1.52      252  |   +0.37 1314 |   +1.15  569 |   +3.53 1276 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Elisee Assui              =  +1.52      305  |   +0.93  830 |   +0.59 1008 |  +11.53  587 |  Florida St.
 752  Adrian Myers              =  +1.51      327  |   +0.66 1052 |   +0.85  789 |   +9.53  749 |  James Madison
 753  Justin Neely              =  +1.51      228  |   +2.21  193 |   -0.70 2392 |   +9.84  726 |  Colorado
 754  Dez White                 =  +1.50      225  |   +0.94  822 |   +0.56 1034 |   +5.36 1117 |  Temple
 755  Tama Isaac                =  +1.50      304  |   +0.74  978 |   +0.76  855 |   +5.35 1121 |  UC Irvine
 756  Cedric Taylor III         =  +1.50      485  |   -0.50 2199 |   +2.00  148 |   +1.99 1417 |  Howard
 757  Christian Jeffrey         =  +1.50      254  |   -0.55 2236 |   +2.04  140 |   +7.92  880 |  Loyola Chicago
 758  Jermaine Washington       =  +1.50      284  |   +0.37 1308 |   +1.12  594 |   -1.71 1755 |  New Mexico St.
 759  Todd Brogna               =  +1.50      279  |   -0.00 1690 |   +1.50  365 |   +0.13 1591 |  Merrimack
 760  Maxim Klitschko           =  +1.49      164  |   +0.76  959 |   +0.73  885 |   +5.69 1084 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Caleb Foster              =  +1.49      261  |   +1.34  554 |   +0.15 1487 |  +12.88  508 |  Duke
 762  Xzayvier Brown            =  +1.49      299  |   +0.09 1586 |   +1.39  413 |   +6.40 1012 |  Oklahoma
 763  Darren Buchanan Jr.       =  +1.49      295  |   +0.31 1366 |   +1.17  553 |  +10.43  672 |  Rutgers
 764  Brayden Gross             =  +1.48      244  |   +1.34  556 |   +0.14 1490 |   +3.38 1289 |  NIU
 765  Chadlyn Traylor           =  +1.48      310  |   +0.69 1009 |   +0.79  836 |  +10.03  706 |  Wright St.
 766  Kobi Williams             =  +1.48      284  |   +1.81  328 |   -0.33 1988 |  +11.14  612 |  Tulsa
 767  Shane Kirker              =  +1.48      265  |   +1.70  373 |   -0.22 1872 |   -5.55 2108 |  Mercyhurst
 768  Christian Reeves          =  +1.48      116  |   +1.22  624 |   +0.25 1380 |  +17.61  265 |  Kansas
 769  Okku Federiko             =  +1.48      308  |   +0.81  917 |   +0.67  933 |   +0.21 1582 |  Northwestern
 770  Kruz McClure              =  +1.47      274  |   -0.75 2413 |   +2.22  113 |  +14.17  431 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Griffen Goodbary          =  +1.47      117  |   +0.00 1683 |   +1.47  377 |   +8.91  795 |  Drake
 772  Jaziah Harper             =  +1.47      231  |   +2.73   87 |   -1.26 2835 |   -0.20 1619 |  North Dakota St.
 773  Ladji Coulibaly           =  +1.46      151  |   +0.17 1511 |   +1.29  476 |  +16.40  322 |  Seattle U
 774  Keoni Sacco               =  +1.46      122  |   +1.40  518 |   +0.06 1592 |  +17.46  270 |  Saint Joseph's
 775  Finley Bizjack            =  +1.46      250  |   +0.22 1460 |   +1.24  504 |  +15.50  369 |  West Virginia
 776  Isaiah Henry              =  +1.46      386  |   +1.13  678 |   +0.33 1276 |   -1.09 1696 |  Queens (NC)
 777  Macon Emory               =  +1.46      235  |   +0.34 1335 |   +1.12  596 |  +11.73  573 |  Tulsa
 778  Caleb Embeya              =  +1.46      229  |   +1.30  588 |   +0.16 1475 |   +6.31 1025 |  Towson
 779  Jeremy Clayville          =  +1.46      143  |   +0.36 1315 |   +1.09  616 |   +0.55 1556 |  Le Moyne
 780  Malick Kordel             =  +1.45      193  |   +0.50 1170 |   +0.94  718 |  +16.55  315 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Dylan Williamson          =  +1.44      359  |   +0.81  911 |   +0.63  965 |  +11.58  584 |  Rhode Island
 782  Kent Jackson              =  +1.44      419  |   +0.55 1136 |   +0.89  759 |   -2.13 1798 |  North Florida
 783  Sam Brown                 =  +1.44      420  |   +1.08  707 |   +0.36 1236 |  +12.39  534 |  Davidson
 784  Zacch Wiggins             =  +1.44      376  |   +1.14  674 |   +0.30 1311 |   +5.81 1073 |  Old Dominion
 785  Jadis Jones               =  +1.44      221  |   +0.09 1595 |   +1.35  442 |  +13.62  462 |  Southern California
 786  Ilija Milijasevic         =  +1.44      345  |   +0.98  787 |   +0.46 1138 |   +8.46  832 |  Wright St.
 787  Peyton Law                =  +1.44      245  |   +0.25 1439 |   +1.19  543 |   +1.44 1464 |  South Alabama
 788  Frankquon Sherman         =  +1.44      255  |   +0.26 1428 |   +1.18  547 |  +12.54  527 |  High Point
 789  Bo Ogden                  =  +1.43      148  |   -0.01 1708 |   +1.45  390 |  +24.94   67 |  Texas
 790  CJ Brown                  =  +1.43      346  |   +1.06  723 |   +0.38 1219 |  +12.27  544 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Jacob Dar                 =  +1.43      288  |   +0.44 1244 |   +0.99  682 |   +3.34 1293 |  Rice
 792  Kavien Jones              =  +1.43      160  |   +0.26 1420 |   +1.17  555 |   +7.78  898 |  Tennessee St.
 793  Nils Cooper               =  +1.42      298  |   +0.72  992 |   +0.71  908 |   +5.69 1085 |  UC Irvine
 794  Guillaume Grotzinger      =  +1.42      326  |   -0.29 2014 |   +1.71  246 |   +6.76  974 |  Loyola Chicago
 795  Zach Bleshoy              =  +1.42      305  |   +1.21  631 |   +0.21 1417 |   +5.76 1078 |  Chattanooga
 796  Jordan Frison             =  +1.42      302  |   +1.57  440 |   -0.15 1810 |  +10.46  669 |  Wichita St.
 797  Jalen Wilson              =  +1.42      181  |   -0.30 2025 |   +1.72  238 |   -1.72 1756 |  UNI
 798  Elliot Cadeau             =  +1.42      421  |   +0.50 1172 |   +0.92  737 |   +8.07  860 |  Michigan
 799  Styles Phipps             =  +1.42      350  |   +0.78  939 |   +0.64  954 |   +9.58  746 |  Nevada
 800  Austin Swartz             =  +1.41      373  |   +0.67 1034 |   +0.74  871 |   +6.95  964 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Jaden Matingou            =  +1.41      245  |   +0.49 1184 |   +0.93  731 |   +8.01  870 |  Hawaii
 802  Trent Egbiremolen         =  +1.41      518  |   +1.50  476 |   -0.09 1750 |   +5.11 1138 |  Siena
 803  Brock Mendoza             =  +1.41      152  |   +1.31  575 |   +0.10 1563 |   -0.98 1689 |  Central Mich.
 804  Lino Mark                 =  +1.41      303  |   +1.49  484 |   -0.08 1746 |   +9.96  711 |  Rutgers
 805  Gage Mayfield             =  +1.40      105  |   +0.13 1559 |   +1.28  485 |  +14.15  435 |  Oklahoma
 806  Anton Bonke               =  +1.40      166  |   -0.36 2084 |   +1.76  217 |  +17.39  275 |  Michigan St.
 807  Kai Rogers                =  +1.40      237  |   +0.01 1668 |   +1.39  417 |   +7.91  882 |  Oklahoma
 808  Pharaoh Compton           =  +1.40      148  |   +1.35  547 |   +0.04 1611 |   +7.59  917 |  Oregon
 809  Trent Perry               =  +1.40      144  |   +2.03  247 |   -0.63 2315 |  +15.64  356 |  Kansas
 810  Ryan Beasley              =  +1.40      401  |   +0.95  813 |   +0.45 1152 |   +3.92 1245 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Dusty Stromer             =  +1.39      412  |   +1.05  729 |   +0.34 1261 |   +5.31 1125 |  San Diego
 812  Isaiah Brown              =  +1.39      169  |   +1.13  679 |   +0.26 1368 |  +15.53  365 |  Florida
 813  Kaden Johnson             =  +1.39      218  |   +0.05 1627 |   +1.34  445 |   +4.61 1182 |  Eastern Mich.
 814  Tristan Beckford          =  +1.39      290  |   +1.61  415 |   -0.22 1871 |   +3.49 1280 |  Bowling Green
 815  Kyran Tilley              =  +1.39      387  |   -0.60 2290 |   +1.99  150 |   +5.88 1067 |  Louisiana Tech
 816  Shane Cherry              =  +1.39      262  |   +1.09  701 |   +0.30 1309 |   -1.51 1729 |  Mercer
 817  Abdramane Siby            =  +1.39      191  |   +0.39 1294 |   +1.00  679 |  +19.69  189 |  Syracuse
 818  Cam Scott                 =  +1.39      385  |   +2.44  148 |   -1.05 2689 |   +2.36 1381 |  Temple
 819  Benjamin Ahmed            =  +1.38      151  |   +0.14 1548 |   +1.24  502 |  +18.24  233 |  Oklahoma St.
 820  Ari Fulton                =  +1.38      341  |   +0.42 1264 |   +0.97  708 |  +10.54  666 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  DeShawn Harris-Smith      =  +1.38      374  |   +0.41 1278 |   +0.98  696 |   +4.06 1235 |  Delaware
 822  Preston Squire            =  +1.38      272  |   +0.10 1585 |   +1.29  481 |   +4.19 1221 |  Bowling Green
 823  Aginaldo Neto             =  +1.38      415  |   +1.06  717 |   +0.32 1288 |   +8.28  840 |  Boise St.
 824  Cade Norris               =  +1.38      353  |   +1.79  334 |   -0.41 2084 |   +0.76 1533 |  Samford
 825  Nolan Groves              =  +1.38      160  |   -1.43 2919 |   +2.81   33 |  +17.12  281 |  Minnesota
 826  Baron Walker              =  +1.38      144  |   +1.32  571 |   +0.05 1599 |  +11.03  619 |  Butler
 827  Ernas Valauskas           =  +1.37      133  |   +0.47 1200 |   +0.90  746 |  +10.56  664 |  Dartmouth
 828  Chase Walker              =  +1.37      234  |   +2.94   62 |   -1.57 3008 |   +5.90 1066 |  Illinois St.
 829  Roddie Anderson III       =  +1.37      363  |   -0.06 1767 |   +1.43  399 |   +9.05  782 |  Seton Hall
 830  Chuck Bailey III          =  +1.37      314  |   +1.33  566 |   +0.05 1607 |   +6.20 1033 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Ian Platteeuw             =  +1.37      349  |   -0.08 1793 |   +1.45  384 |  +12.66  522 |  Davidson
 832  Antione West              =  +1.37      343  |   +1.08  710 |   +0.29 1320 |   +8.70  808 |  Purdue
 833  Jonovan Wilkinson         =  +1.37      182  |   +1.05  724 |   +0.31 1292 |   +7.16  953 |  St. Thomas (MN)
 834  Thomas Bassong            =  +1.37      266  |   +0.87  865 |   +0.50 1094 |  +10.42  673 |  Mississippi St.
 835  Gabe Oldham               =  +1.37      281  |   +0.25 1435 |   +1.12  599 |   +2.68 1348 |  Drake
 836  Nolan Winter              =  +1.37      328  |   +0.16 1524 |   +1.21  519 |   +6.34 1022 |  Wisconsin
 837  Ryan Mela                 =  +1.36      258  |   -0.14 1861 |   +1.49  368 |   +2.49 1367 |  Providence
 838  Garrett Johnson           =  +1.36      354  |   +1.51  464 |   -0.16 1816 |   +7.90  884 |  South Fla.
 839  Jahki Gupton              =  +1.36      194  |   +3.28   32 |   -1.93 3131 |   -4.99 2055 |  Norfolk St.
 840  Noah Meeusen              =  +1.36      333  |   +0.95  818 |   +0.41 1185 |  +10.44  671 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Zach Philipkoski          =  +1.36      378  |   +1.39  526 |   -0.03 1695 |   +9.58  745 |  St. Bonaventure
 842  Logan Imes                =  +1.35      272  |   +0.49 1185 |   +0.87  774 |   +9.84  725 |  Notre Dame
 843  Augustus Gerhart          =  +1.35      269  |   +0.58 1114 |   +0.78  846 |   +6.60  991 |  Penn
 844  Mekhi Lowery              =  +1.35      338  |   +0.37 1310 |   +0.98  698 |   +8.56  825 |  UIC
 845  Michael Belle             =  +1.35      233  |   +1.08  708 |   +0.27 1358 |  +11.48  592 |  VCU
 846  Jasen Green               =  +1.34      220  |   +1.21  635 |   +0.14 1499 |   +6.48 1006 |  Creighton
 847  Jevon Hill                =  +1.34      263  |   +1.42  508 |   -0.08 1742 |   +7.43  929 |  San Diego
 848  Jimmy Oladokun Jr.        =  +1.34      303  |   -0.01 1704 |   +1.35  436 |   +5.33 1123 |  Rice
 849  Shawn Simmons II          =  +1.34      152  |   +0.74  982 |   +0.61  991 |  +10.59  659 |  Houston Christian
 850  Tyrell Ward               =  +1.34      144  |   +1.06  722 |   +0.28 1338 |  +16.74  302 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Brian Harris              =  +1.34      118  |   +0.28 1406 |   +1.06  629 |   +4.41 1201 |  South Carolina St.
 852  Troy Plumtree             =  +1.34      189  |   +2.18  202 |   -0.84 2514 |   -1.97 1784 |  Cal Poly
 853  Eli Shetlar               =  +1.34      262  |   +0.40 1283 |   +0.94  722 |   +4.34 1207 |  Drake
 854  DeShawn Gory              =  +1.33      448  |   +1.24  615 |   +0.10 1559 |  +13.79  452 |  Oregon St.
 855  Kiyan Anthony             =  +1.33      285  |   -0.20 1932 |   +1.54  338 |  +17.11  282 |  Syracuse
 856  Aiden Argabright          =  +1.33      406  |   +0.95  817 |   +0.39 1205 |   +7.27  942 |  Richmond
 857  Cam Miles                 =  +1.33      378  |   +1.92  289 |   -0.59 2264 |   +2.16 1392 |  UNLV
 858  Makaih Williams           =  +1.33      173  |   +0.73  986 |   +0.61  992 |  +15.87  347 |  Grand Canyon
 859  Emmanuel Kanga            =  +1.33      189  |   +0.12 1567 |   +1.21  515 |  +16.30  326 |  George Mason
 860  Kennard Davis Jr.         =  +1.33      357  |   +0.22 1462 |   +1.11  605 |   +9.98  709 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jaden Steppe              =  +1.33      216  |   +1.30  586 |   +0.03 1631 |   +3.53 1277 |  Montana St.
 862  Trevon Lewis              =  +1.33      181  |   +0.66 1048 |   +0.67  934 |  -10.85 2596 |  Texas Southern
 863  Julien Gomez              =  +1.33      207  |   +0.46 1215 |   +0.87  771 |   +6.05 1054 |  Western Mich.
 864  Avery Thomas II           =  +1.33      265  |   +0.25 1431 |   +1.07  627 |   +6.65  983 |  Kennesaw St.
 865  Jeremiah Jackson          =  +1.33      383  |   +1.70  370 |   -0.37 2047 |   +6.12 1046 |  Southern Ill.
 866  Gage Lattimore            =  +1.32      195  |   +0.22 1465 |   +1.10  609 |   +9.48  752 |  James Madison
 867  Brady Dunlap              =  +1.32      207  |   +0.36 1317 |   +0.96  709 |  +12.75  515 |  Georgia
 868  DaKari Spear              =  +1.32      163  |   -1.41 2906 |   +2.74   41 |  +20.62  163 |  Texas Tech
 869  Koree Cotton              =  +1.32      302  |   -0.15 1870 |   +1.46  379 |  +13.52  467 |  DePaul
 870  Diego Trejo-Delgado       =  +1.32      181  |   +0.80  920 |   +0.52 1076 |   -0.10 1612 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Evan Sterck               =  +1.32      233  |   +0.47 1207 |   +0.85  788 |   -8.91 2419 |  Jacksonville
 872  Jamie Kaiser, Jr.         =  +1.31      404  |   +1.22  627 |   +0.09 1565 |   +6.52  997 |  Richmond
 873  Ian Jackson               =  +1.31      346  |   +0.45 1229 |   +0.86  778 |  +14.62  412 |  St. John's (NY)
 874  Madden Collins            =  +1.30      386  |   +1.86  314 |   -0.56 2237 |   +0.39 1573 |  American
 875  Josh Bowman               =  +1.30      147  |   +1.10  696 |   +0.20 1424 |   +8.96  791 |  Chattanooga
 876  Fynn Lastring             =  +1.30      238  |   +0.59 1097 |   +0.71  903 |   +6.98  962 |  New Mexico
 877  Anthony Nimani            =  +1.30      247  |   +0.58 1118 |   +0.73  888 |   +5.58 1098 |  Cornell
 878  Isaiah Elohim             =  +1.30      316  |   +0.64 1061 |   +0.66  943 |  +13.98  443 |  Virginia Tech
 879  Bruno Alocen              =  +1.30      190  |   +0.32 1359 |   +0.98  695 |   +7.47  927 |  Valparaiso
 880  Nigel James Jr.           =  +1.30      331  |   -0.86 2508 |   +2.16  119 |  +16.07  335 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Conrad Luczynski          =  +1.29      132  |   +0.97  794 |   +0.33 1274 |   -2.25 1811 |  Central Mich.
 882  Caden Wilkins             =  +1.29      247  |   +1.19  639 |   +0.10 1561 |   +5.36 1119 |  St. Thomas (MN)
 883  Ted Neal                  =  +1.29      208  |   +0.30 1388 |   +0.99  683 |   +5.03 1144 |  App State
 884  Nedas Raupelis            =  +1.29      217  |   +1.01  760 |   +0.28 1346 |  +11.14  610 |  Rhode Island
 885  Khaafiq Myers             =  +1.29      381  |   +0.27 1412 |   +1.02  661 |   +8.93  794 |  Saint Joseph's
 886  Taylor Bol Bowen          =  +1.29      122  |   +0.94  824 |   +0.35 1247 |  +12.53  528 |  Oregon
 887  Lachlan Crate             =  +1.29      260  |   -0.07 1785 |   +1.36  432 |  +17.42  272 |  Murray St.
 888  Reid Cason                =  +1.29      170  |   +0.52 1162 |   +0.77  851 |  +10.11  698 |  UTEP
 889  Cooper Haynes             =  +1.28      125  |   +0.71  995 |   +0.57 1022 |   +8.21  847 |  Belmont
 890  Brice Dessert             =  +1.28      248  |   +0.69 1015 |   +0.60 1001 |  +17.02  291 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Donovan Criss             =  +1.28      173  |   +0.13 1562 |   +1.15  565 |  +12.71  519 |  UTEP
 892  Marcus Kell               =  +1.28      310  |   +1.31  579 |   -0.03 1699 |   +8.23  844 |  Furman
 893  Drew Scharnowski          =  +1.28      100  |   +1.17  652 |   +0.10 1550 |  +17.08  285 |  Duke
 894  Mikey Williams            =  +1.27      209  |   -0.76 2415 |   +2.03  144 |   -1.31 1710 |  Sacramento St.
 895  Gregory Dunson Jr         =  +1.27      177  |   +1.37  537 |   -0.10 1763 |   +5.50 1107 |  Colorado St.
 896  TJ Coulter                =  +1.27      187  |   +0.96  805 |   +0.31 1298 |  +11.19  607 |  Nevada
 897  David Douglas Jr.         =  +1.26      358  |   +1.29  594 |   -0.03 1697 |   +2.85 1330 |  NIU
 898  Johan Munch               =  +1.26      213  |   +0.61 1084 |   +0.65  951 |  +11.66  579 |  SMU
 899  Ace Buckner               =  +1.25      443  |   +1.35  552 |   -0.09 1760 |   +2.30 1386 |  Clemson
 900  Eli Herbert               =  +1.25      308  |   +1.61  417 |   -0.35 2019 |   +8.08  858 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Eli Sancomb               =  +1.25      345  |   +2.02  252 |   -0.77 2450 |   +7.91  881 |  Liberty
 902  Landen Joseph             =  +1.25      316  |   +1.03  750 |   +0.22 1407 |   +5.57 1099 |  Dayton
 903  Damarion Winston          =  +1.25      159  |   -0.69 2357 |   +1.93  163 |   +1.26 1472 |  A&M-Corpus Christi
 904  Terrence Brown            =  +1.24      396  |   +0.27 1410 |   +0.97  702 |   +4.72 1172 |  North Carolina
 905  Darius Ratliff            =  +1.24      271  |   -0.06 1774 |   +1.31  466 |  +17.72  257 |  Southern California
 906  Tijan Saine Jr.           =  +1.24      370  |   +1.47  489 |   -0.23 1891 |   +3.50 1279 |  FIU
 907  Jemai Lake                =  +1.24      170  |   +0.92  838 |   +0.32 1284 |  +18.45  224 |  Oregon St.
 908  Benjamin Schuch           =  +1.24      121  |   +1.13  682 |   +0.11 1538 |  +15.60  358 |  New Mexico
 909  Jayden Harris             =  +1.23      283  |   +0.69 1013 |   +0.54 1050 |   +0.25 1581 |  UMass Lowell
 910  LA Pratt                  =  +1.23      414  |   +1.03  748 |   +0.20 1427 |   -1.32 1711 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jonathan Sanderson        =  +1.23      204  |   +1.18  648 |   +0.05 1603 |  +10.79  640 |  Notre Dame
 912  Rob Dockery               =  +1.23      262  |   +0.14 1552 |   +1.09  618 |   +1.23 1476 |  La Salle
 913  Garret Dutro              =  +1.22      159  |   +0.67 1036 |   +0.56 1036 |   -0.55 1651 |  Montana
 914  Brayden Boe               =  +1.22      170  |   +0.60 1091 |   +0.62  971 |  +20.49  168 |  Utah St.
 915  Corneilous Williams       =  +1.22      196  |   +2.09  225 |   -0.86 2535 |   +4.13 1228 |  Memphis
 916  Aleksa Milenkovic         =  +1.22      142  |   +0.79  926 |   +0.43 1175 |   -0.28 1628 |  California Baptist
 917  Dominic Eason             =  +1.22      285  |   +0.73  983 |   +0.49 1105 |   +5.67 1089 |  Lamar University
 918  Iyran Francis Jr.         =  +1.22      263  |   +0.48 1192 |   +0.74  878 |   +6.99  961 |  Louisiana Tech
 919  Khoi Thurmon              =  +1.21      185  |   -0.25 1976 |   +1.47  375 |   +7.35  936 |  Old Dominion
 920  Jayce Nathaniel           =  +1.21      247  |   +0.55 1135 |   +0.66  942 |   +8.20  848 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Cole Cloer                =  +1.21      261  |   +0.58 1119 |   +0.63  959 |   +4.07 1233 |  Alabama
 922  Khalil London             =  +1.21      264  |   +0.74  976 |   +0.46 1134 |  -10.75 2586 |  ULM
 923  Jonathan Moss             =  +1.21      216  |   -0.35 2075 |   +1.56  324 |   +3.91 1248 |  App State
 924  Aleks Alston              =  +1.21      223  |   +0.73  984 |   +0.48 1114 |   +3.02 1312 |  UAB
 925  Stas Sivka                =  +1.20      216  |   +0.69 1011 |   +0.51 1081 |   +2.69 1345 |  William & Mary
 926  Maki Johnson              =  +1.20      312  |   +2.98   54 |   -1.78 3084 |   +5.93 1061 |  ETSU
 927  Kristian Gonzalez         =  +1.19      267  |   +0.60 1093 |   +0.60  999 |   -0.55 1650 |  Idaho
 928  Jake DiMichele            =  +1.19      254  |   +0.85  883 |   +0.34 1267 |  +10.10  699 |  Duquesne
 929  Mohammad Habhab           =  +1.19      333  |   +0.03 1646 |   +1.15  563 |   +3.48 1283 |  Eastern Mich.
 930  Nathan De Sousa           =  +1.18      187  |   +1.70  371 |   -0.52 2190 |   +6.63  986 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Brandon Rechsteiner       =  +1.18      427  |   +0.77  947 |   +0.41 1182 |   +1.89 1429 |  Kansas St.
 932  KJ Younger                =  +1.18      215  |   +0.31 1371 |   +0.87  772 |  +14.35  426 |  Texas St.
 933  Dax Hall                  =  +1.18      251  |   +2.37  157 |   -1.20 2797 |  +10.04  704 |  New Mexico
 934  Kendall Campbell          =  +1.17      228  |   +0.49 1186 |   +0.69  922 |   +6.62  988 |  ETSU
 935  Javan Simmons             =  +1.17      341  |   +1.45  500 |   -0.28 1936 |   +6.60  992 |  Ohio
 936  LeJuan Watts              =  +1.17      360  |   +1.49  485 |   -0.32 1973 |   +3.24 1301 |  Washington
 937  Kolton Mitchell           =  +1.16      319  |   +1.74  352 |   -0.58 2263 |   +7.40  932 |  Ohio
 938  Lee Dort                  =  +1.16      143  |   +0.68 1024 |   +0.48 1113 |  +12.98  501 |  California
 939  Isaiah Chappell           =  +1.16      315  |   +0.74  981 |   +0.42 1180 |   +7.68  910 |  UC Davis
 940  AJ Bates                  =  +1.16      143  |   -0.19 1919 |   +1.35  440 |  +20.15  176 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Elmarko Jackson           =  +1.16      455  |   +2.06  238 |   -0.90 2564 |   +7.26  945 |  Georgetown
 942  Nick Townsend             =  +1.15      444  |   +0.42 1259 |   +0.73  884 |   +8.16  851 |  Stanford
 943  Jake Wilkins              =  +1.15      317  |   +0.41 1272 |   +0.74  874 |  +10.36  678 |  California
 944  CJ Luster                 =  +1.15      295  |   +2.33  168 |   -1.17 2780 |   +9.28  765 |  UNCW
 945  Kris Keinys               =  +1.15      175  |   +1.02  756 |   +0.13 1507 |   +7.88  888 |  Houston Christian
 946  Ege Demir                 =  +1.15      226  |   +0.51 1166 |   +0.64  955 |  +10.34  680 |  Duquesne
 947  Mouhamed Sylla            =  +1.15      258  |   +1.04  737 |   +0.11 1545 |  +15.93  345 |  West Virginia
 948  Darius Adams              =  +1.15      210  |   -0.18 1899 |   +1.32  455 |  +15.02  386 |  NC State
 949  Emmanuel Okorafor         =  +1.14      114  |   +0.85  887 |   +0.30 1314 |  +10.40  676 |  Wichita St.
 950  Jordan Clayton            =  +1.14      367  |   +0.70 1007 |   +0.44 1155 |   +2.29 1387 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Adriel Nyorha             =  +1.14      435  |   +1.23  619 |   -0.09 1754 |   +5.03 1142 |  Pacific
 952  Milan Momcilovic          =  +1.14      430  |   +1.05  730 |   +0.08 1574 |   +7.70  904 |  Kentucky
 953  Mervedi Miteo             =  +1.14      100  |   +0.81  912 |   +0.32 1283 |  +15.24  378 |  Rutgers
 954  Preston Fowler            =  +1.13      384  |   +1.77  344 |   -0.63 2319 |   +8.87  801 |  James Madison
 955  Dylan Ducommun            =  +1.13      308  |   +0.61 1086 |   +0.53 1068 |   -2.12 1797 |  Buffalo
 956  Cade Bennett              =  +1.13      220  |   +1.27  598 |   -0.14 1795 |   -7.08 2238 |  Northern Ariz.
 957  Augustinas Kiudulas       =  +1.13      246  |   -0.06 1766 |   +1.19  541 |   +5.53 1105 |  Western Mich.
 958  Sean Logan                =  +1.13      352  |   -1.02 2627 |   +2.15  121 |   +9.22  769 |  Saint Joseph's
 959  Ven-Allen Lubin           =  +1.13      406  |   +0.82  908 |   +0.31 1305 |  +11.77  570 |  NC State
 960  BJ Ranson                 =  +1.13      371  |   -0.39 2110 |   +1.51  352 |   +9.30  762 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  CHRIS.JONES               =  +1.13      215  |   +0.47 1206 |   +0.66  944 |   +4.57 1192 |  Georgia St.
 962  Momo Nkugwa               =  +1.13      305  |   +1.25  612 |   -0.12 1782 |   +0.06 1594 |  Vermont
 963  Kobi Pearson              =  +1.12      160  |   +0.76  956 |   +0.36 1232 |   +6.34 1021 |  SFA
 964  Darrel Yepdo              =  +1.12      163  |   +0.92  836 |   +0.20 1433 |   +4.10 1231 |  Vermont
 965  Tyler Doyle               =  +1.12      401  |   +1.08  709 |   +0.04 1617 |   -3.89 1957 |  Bellarmine
 966  Brooklyn Hicks            =  +1.12      342  |   +0.14 1543 |   +0.97  700 |   +1.99 1418 |  CSUN
 967  Jon Mekonnen              =  +1.12      304  |   +1.34  559 |   -0.22 1874 |   +6.12 1044 |  South Dakota St.
 968  London Praytor            =  +1.12      134  |   -0.02 1713 |   +1.14  576 |   +3.30 1294 |  Montana St.
 969  Caden Symons              =  +1.11      313  |   +1.35  548 |   -0.24 1895 |   +1.85 1432 |  Evansville
 970  Del Jones                 =  +1.11      141  |   -0.77 2427 |   +1.88  177 |  +10.17  691 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Peyton McCollum           =  +1.11      155  |   +1.76  346 |   -0.65 2333 |  +15.51  368 |  Iowa
 972  Grayson Grove             =  +1.11      212  |   +1.41  513 |   -0.30 1958 |  +10.84  635 |  Minnesota
 973  Ndewedo Newbury           =  +1.11      260  |   -0.25 1971 |   +1.35  435 |   +4.30 1211 |  San Francisco
 974  Jeremiah Davis            =  +1.11      251  |   +2.25  187 |   -1.14 2753 |   +1.92 1427 |  Montana St.
 975  Ethan Elliott             =  +1.10      221  |   +0.18 1491 |   +0.92  735 |   +3.82 1254 |  Northern Ky.
 976  Denis Badalau             =  +1.10      151  |   -0.28 2010 |   +1.38  419 |   +4.57 1190 |  Towson
 977  EJ Horton                 =  +1.10      189  |   -1.21 2781 |   +2.31   91 |   +7.34  940 |  North Texas
 978  Bol Agu                   =  +1.09      277  |   -0.42 2138 |   +1.52  349 |   -5.49 2100 |  FDU
 979  Tunde Vahlberg Fasasi     =  +1.09      382  |   +0.39 1291 |   +0.70  918 |   +7.86  890 |  New Mexico
 980  Mekai Johnson             =  +1.09      152  |   -0.37 2090 |   +1.46  382 |  +10.18  689 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Cole Certa                =  +1.09      430  |   -0.01 1699 |   +1.10  615 |   +2.10 1400 |  Clemson
 982  Aidan Cammann             =  +1.09      209  |   +0.46 1216 |   +0.63  964 |  +11.08  616 |  Stanford
 983  Jonathan Griman           =  +1.09      157  |   +0.05 1634 |   +1.04  644 |   +9.71  735 |  Arizona St.
 984  Kaleb Glenn               =  +1.08      171  |   -0.25 1975 |   +1.34  447 |  +14.99  390 |  Michigan St.
 985  Hudson Mayes              =  +1.08      299  |   +1.19  646 |   -0.10 1766 |   +8.24  842 |  New Mexico
 986  Hunter Harding            =  +1.08      173  |   +0.95  809 |   +0.13 1510 |   -0.93 1678 |  Elon
 987  Chaze Harris              =  +1.08      261  |   +2.05  240 |   -0.97 2618 |   +8.99  787 |  Charlotte
 988  Ade Popoola               =  +1.08      313  |   +0.43 1255 |   +0.65  947 |   +9.08  778 |  DePaul
 989  Dasonte Bowen             =  +1.08      415  |   +1.09  702 |   -0.01 1671 |   +5.25 1129 |  Penn St.
 990  Clayton Parker            =  +1.08      335  |   +1.92  288 |   -0.84 2517 |   -2.99 1864 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Malchiah Marable          =  +1.08      156  |   +0.18 1503 |   +0.90  752 |   +0.05 1596 |  Central Ark.
 992  Kameron Taylor            =  +1.07      425  |   +1.81  327 |   -0.74 2412 |   +9.89  721 |  Florida St.
 993  Joaquim Boumtje Boumtje   =  +1.07      281  |   -0.09 1810 |   +1.17  556 |  +12.46  531 |  Duke
 994  Sean Pouedet              =  +1.07      102  |   +0.06 1620 |   +1.01  675 |   +8.68  813 |  CSU Bakersfield
 995  Jason Scott               =  +1.06      105  |   +1.72  358 |   -0.66 2354 |   -2.20 1806 |  Cal Poly
 996  Braeden Carrington        =  +1.06      351  |   +0.17 1515 |   +0.90  753 |   +5.80 1074 |  Wisconsin
 997  D.J. Wagner               =  +1.06      337  |   +0.95  812 |   +0.11 1535 |   +6.38 1017 |  Maryland
 998  Riley Jacobs              =  +1.06      330  |   +0.12 1564 |   +0.94  723 |   -5.81 2132 |  UMBC
 999  Matas Buteliauskas        =  +1.06      123  |   -0.51 2206 |   +1.57  321 |   +3.01 1315 |  Buffalo
1000  Jaiden Glover-Toscano     =  +1.06      336  |   +0.32 1357 |   +0.74  879 |  +10.72  645 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  M.J. Wardlow              =  +1.06      217  |   +1.03  744 |   +0.02 1636 |   +6.13 1041 |  Lamar University
1002  Samson Aletan             =  +1.06      103  |   -0.66 2330 |   +1.72  239 |  +11.48  591 |  Providence
1003  Derek Rollins             =  +1.06      159  |   +0.30 1380 |   +0.75  860 |   -2.25 1810 |  Lindenwood
1004  Al Amadou                 =  +1.06      108  |   +1.55  447 |   -0.49 2163 |   -8.30 2362 |  Milwaukee
1005  Trevor Mullin             =  +1.05      344  |   +0.85  886 |   +0.21 1421 |   -3.31 1889 |  Yale
1006  Aaron Goldstein           =  +1.05      125  |   +1.28  595 |   -0.23 1888 |   +2.45 1370 |  South Alabama
1007  Brett Freeman             =  +1.05      140  |   -0.48 2183 |   +1.53  343 |   -1.65 1752 |  Tarleton St.
1008  Braylon Wenger            =  +1.05      390  |   -0.32 2043 |   +1.37  424 |   +5.03 1145 |  Louisiana Tech
1009  Jaydon Young              =  +1.05      226  |   +1.49  480 |   -0.45 2122 |   +6.40 1011 |  North Carolina
1010  Mookie Cook               =  +1.05      250  |   +0.58 1117 |   +0.47 1124 |   +7.41  930 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Cameron Lomax             =  +1.05      120  |   +2.07  232 |   -1.02 2669 |  +15.86  348 |  SMU
1012  Talis Soulhac             =  +1.04      307  |   -0.31 2036 |   +1.36  433 |  +16.83  301 |  Murray St.
1013  Giannos Xanthopoulos      =  +1.04      128  |   -0.56 2251 |   +1.60  301 |   +2.04 1408 |  New Hampshire
1014  Jack Janicki              =  +1.04      104  |   +0.72  989 |   +0.32 1282 |  +13.45  475 |  Wisconsin
1015  Tyus Parrish-Tillman      =  +1.04      217  |   -0.09 1800 |   +1.13  586 |   -0.93 1677 |  UC Riverside
1016  Martay Barnes             =  +1.04      195  |   +0.00 1685 |   +1.04  646 |  +10.71  647 |  Florida St.
1017  Kanye Clary               =  +1.03      118  |   +0.32 1355 |   +0.71  902 |  +10.51  667 |  Oklahoma St.
1018  Jonathan Barton           =  +1.03      228  |   -0.69 2359 |   +1.72  237 |   +3.97 1241 |  Towson
1019  King Grace                =  +1.03      246  |   +1.76  345 |   -0.73 2404 |   +8.82  805 |  Mississippi St.
1020  Larry Johnson             =  +1.03      320  |   +2.02  250 |   -0.99 2643 |   +6.46 1007 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Micah Smith               =  +1.03      234  |   +0.20 1479 |   +0.83  806 |   -5.53 2104 |  West Ga.
1022  Malick Diallo             =  +1.03      182  |   -0.36 2086 |   +1.39  414 |   +4.47 1199 |  Loyola Chicago
1023  Solomon Ominu             =  +1.03      168  |   +0.26 1422 |   +0.77  849 |   -5.72 2127 |  LSU New Orleans
1024  Parker Jones              =  +1.03      360  |   +1.04  738 |   -0.01 1675 |   -1.48 1726 |  Colgate
1025  Boubacar Djigo            =  +1.02      142  |   +0.36 1320 |   +0.67  937 |   +8.68  814 |  Marshall
1026  Cobi Campbell             =  +1.02      154  |   +2.03  248 |   -1.01 2655 |  +12.55  526 |  Liberty
1027  Jahmere Tripp             =  +1.02      271  |   +0.66 1043 |   +0.35 1243 |  +12.08  552 |  Rhode Island
1028  Lance Waddles             =  +1.02      420  |   +1.94  277 |   -0.93 2584 |   -1.07 1694 |  Campbell
1029  Moussa Konare             =  +1.02      179  |   +0.02 1662 |   +1.00  678 |   +4.26 1214 |  Western Ky.
1030  Jalen Jackson             =  +1.01      368  |   +0.83  895 |   +0.18 1454 |   +7.67  911 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Rolyns Aligbe             =  +1.01      201  |   -0.44 2146 |   +1.45  385 |  +11.95  556 |  Xavier
1032  Q.WILLIAMS                =  +1.01      102  |   -0.19 1912 |   +1.20  529 |   +4.70 1173 |  Coastal Carolina
1033  Amon Dörries              =  +1.01      334  |   +2.20  196 |   -1.19 2791 |   +6.82  970 |  Richmond
1034  Brayden Young             =  +1.01      246  |   -0.75 2410 |   +1.76  218 |   +0.03 1598 |  Northeastern
1035  DJ Hudson                 =  +1.00      140  |   +0.83  897 |   +0.17 1466 |  +11.49  590 |  UIC
1036  JaQualon "JQ" Roberts     =  +1.00      165  |   +0.53 1150 |   +0.47 1123 |  +14.17  432 |  Davidson
1037  Miles Byrd                =  +0.99      394  |   -0.52 2212 |   +1.51  353 |   +4.97 1149 |  Providence
1038  Matthieu Biembongo        =  +0.99      115  |   -0.90 2543 |   +1.90  172 |   -0.95 1680 |  Western Ill.
1039  Ben Bradford              =  +0.99      354  |   +0.07 1608 |   +0.92  738 |   +2.43 1372 |  Col. of Charleston
1040  Sean Cusano               =  +0.99      167  |   +1.42  511 |   -0.43 2106 |   +6.33 1023 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Christian King            =  +0.99      218  |   +1.11  693 |   -0.12 1780 |   +2.60 1353 |  Montana St.
1042  Decarl Payne              =  +0.99      143  |   +0.24 1444 |   +0.74  870 |   +8.89  798 |  ETSU
1043  Triston Wilson            =  +0.99      386  |   +1.23  618 |   -0.25 1902 |   -4.50 2014 |  Presbyterian
1044  Ryan Jackson, Jr.         =  +0.99      132  |   +0.65 1058 |   +0.34 1270 |   +9.94  714 |  UTEP
1045  RaSheed Jones             =  +0.98      203  |   +0.77  949 |   +0.21 1413 |   +9.75  733 |  Rutgers
1046  Terrance Arceneaux        =  +0.98      173  |   +0.46 1217 |   +0.52 1071 |  +16.85  300 |  George Washington
1047  Tamiel Green              =  +0.98      197  |   -0.02 1711 |   +0.99  681 |   -6.19 2159 |  Northern Ariz.
1048  Dhani Miller              =  +0.98      315  |   -0.20 1926 |   +1.18  549 |   +3.18 1306 |  Kent St.
1049  Arden Conyers             =  +0.98      216  |   +0.78  933 |   +0.19 1437 |  +10.92  629 |  Charlotte
1050  Hudson Scroggins          =  +0.98      112  |   +0.67 1035 |   +0.31 1303 |   +7.92  878 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Sheek Pearson             =  +0.97      133  |   +0.34 1329 |   +0.63  966 |  +15.97  341 |  Saint Louis
1052  Michael Marcus Jr.        =  +0.97      121  |   +0.86  873 |   +0.11 1534 |  +16.91  295 |  George Mason
1053  Liutauras Lelevicius      =  +0.97      373  |   +0.66 1050 |   +0.31 1296 |   +3.26 1298 |  Clemson
1054  Arrinten Page             =  +0.97      261  |   -0.11 1831 |   +1.08  621 |   +4.15 1226 |  Providence
1055  Brock Vice                =  +0.97      313  |   +1.15  666 |   -0.18 1840 |   +1.84 1433 |  Kansas St.
1056  Chace Holley              =  +0.97      220  |   -0.28 2007 |   +1.25  496 |   +4.73 1170 |  San Diego
1057  Michael Mora              =  +0.97      253  |   +0.62 1078 |   +0.35 1257 |  +10.03  705 |  Wyoming
1058  Jamal Sumlin              =  +0.97      302  |   +0.69 1012 |   +0.28 1348 |   +3.00 1316 |  Kent St.
1059  Erik Makke                =  +0.96      273  |   +1.73  356 |   -0.76 2448 |   +2.48 1369 |  SFA
1060  Kaden House               =  +0.96      250  |   +0.74  977 |   +0.22 1409 |   +4.82 1164 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Tiefing Diawara           =  +0.96      149  |   +1.96  275 |   -0.99 2646 |   +8.95  793 |  South Fla.
1062  Shane Pendergrass         =  +0.96      170  |   +0.67 1032 |   +0.29 1325 |  +15.49  370 |  George Mason
1063  Trevon Carter-Givens      =  +0.96      129  |   -0.39 2113 |   +1.35  438 |  +13.06  497 |  Creighton
1064  Morris Ugusuk             =  +0.96      344  |   +1.54  455 |   -0.58 2254 |   +6.39 1014 |  Stony Brook
1065  Jimmie Williams           =  +0.96      261  |   +0.95  814 |   +0.01 1651 |   +8.05  863 |  Ohio St.
1066  Dominik Robinson          =  +0.96      163  |   +0.53 1154 |   +0.43 1168 |   +0.41 1571 |  Washington St.
1067  Logan Duncomb             =  +0.96      335  |   +1.81  326 |   -0.86 2530 |  +12.32  539 |  Notre Dame
1068  Jordy Barnes              =  +0.95      310  |   +0.05 1628 |   +0.90  747 |   +1.00 1502 |  Utah Valley
1069  Felipe Patino             =  +0.95      246  |   -0.36 2077 |   +1.31  465 |   -5.34 2084 |  Stonehill
1070  Damon Howard Jr           =  +0.95      107  |   -0.43 2139 |   +1.38  421 |  +12.21  546 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Alex Wilkins              =  +0.95      306  |   +1.34  557 |   -0.39 2066 |   +7.20  952 |  Kentucky
1072  Brett Decker Jr.          =  +0.95      244  |   +0.94  821 |   +0.01 1653 |  +13.54  465 |  Baylor
1073  Zach Kinziger             =  +0.95      183  |   +0.84  892 |   +0.11 1537 |   +7.63  914 |  Wisconsin
1074  Chansey Willis Jr.        =  +0.95      347  |   +0.30 1382 |   +0.65  948 |   +2.63 1350 |  Kent St.
1075  Neiko Mundey              =  +0.95      103  |   +0.22 1468 |   +0.73  886 |  +20.99  155 |  Texas A&M
1076  Damien Mayo Jr.           =  +0.94      356  |   +0.94  823 |   +0.00 1657 |   +6.06 1052 |  Southern Ill.
1077  Olivier Rioux             =  +0.94      204  |   +0.55 1142 |   +0.39 1201 |   +5.24 1130 |  UC Irvine
1078  Malik Mack                =  +0.94      438  |   +0.59 1096 |   +0.34 1262 |   +3.64 1267 |  Providence
1079  Jeremiah Johnson          =  +0.94      204  |   +0.58 1109 |   +0.36 1241 |   +9.74  734 |  Tulsa
1080  Katrelle Harmon           =  +0.93      305  |   +0.62 1080 |   +0.32 1286 |   +6.38 1016 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Zayden High               =  +0.93      379  |   +0.59 1103 |   +0.35 1256 |   +8.12  855 |  South Fla.
1082  Brandon Garrison          =  +0.93      269  |   +2.06  237 |   -1.12 2745 |   +3.83 1252 |  Alabama
1083  Marley Zeller             =  +0.93      142  |   +0.33 1342 |   +0.60  998 |   +4.52 1197 |  Cal St. Fullerton
1084  Kyle Evans                =  +0.93      174  |   -0.07 1786 |   +1.01  674 |  +13.54  464 |  NC State
1085  Marqus Marion             =  +0.93      298  |   +0.52 1160 |   +0.41 1186 |   +2.86 1327 |  ETSU
1086  Troy Henderson            =  +0.93      138  |   +0.82  905 |   +0.11 1544 |  +12.50  530 |  Tennessee
1087  Cheikh Biteye             =  +0.93      114  |   -0.19 1918 |   +1.12  593 |   -3.94 1963 |  Nicholls
1088  Colin White               =  +0.93      136  |   -0.24 1958 |   +1.17  557 |   +9.67  739 |  Akron
1089  John Bol                  =  +0.93      318  |   +0.18 1494 |   +0.75  869 |   +5.55 1102 |  UCF
1090  Jaylen Smith              =  +0.93      421  |   +1.02  754 |   -0.09 1756 |   +3.48 1282 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Jeremiah Jones            =  +0.92      305  |   +0.66 1041 |   +0.26 1371 |   +6.61  990 |  Lamar University
1092  Brandon Jennings          =  +0.92      276  |   +1.18  647 |   -0.26 1911 |   +9.95  712 |  VCU
1093  Ozgur Cengiz              =  +0.92      229  |   +1.72  365 |   -0.79 2467 |   +5.39 1115 |  Stony Brook
1094  Quel'Ron House            =  +0.92      271  |   +1.19  642 |   -0.27 1928 |  +13.13  491 |  Texas St.
1095  Timotej Malovec           =  +0.92      260  |   +1.22  625 |   -0.30 1957 |   +1.78 1436 |  Kansas St.
1096  Johnny Kinziger           =  +0.91      420  |   +1.46  492 |   -0.55 2226 |   +2.56 1360 |  Illinois St.
1097  Mike James                =  +0.91      426  |   -0.09 1802 |   +1.00  680 |   +6.88  967 |  South Fla.
1098  Alex Mack                 =  +0.91      214  |   -0.08 1796 |   +0.99  687 |  -10.47 2555 |  Canisius
1099  Khaman Maker              =  +0.91      192  |   +0.22 1461 |   +0.69  924 |   +7.94  875 |  Marshall
1100  Jibbe Sicking             =  +0.91      327  |   -1.07 2661 |   +1.98  155 |   +4.65 1180 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Jaylen Fenner             =  +0.90      421  |   -0.72 2380 |   +1.62  293 |   +4.73 1169 |  Louisiana Tech
1102  Roman Siulepa             =  +0.90      169  |   -0.55 2237 |   +1.45  386 |  +18.42  227 |  Ole Miss
1103  Billy White III           =  +0.90      249  |   +2.01  256 |   -1.11 2729 |  +10.36  679 |  SMU
1104  David Tubek               =  +0.90      294  |   +0.93  831 |   -0.03 1689 |   -7.65 2303 |  USC Upstate
1105  Jeremiah Cherry           =  +0.90      303  |   +0.78  932 |   +0.12 1528 |  +10.18  687 |  San Diego St.
1106  Yoav Vitlem               =  +0.90      398  |   -1.30 2836 |   +2.20  114 |   +2.59 1356 |  San Francisco
1107  Amadou Doumbia            =  +0.90      249  |   +0.06 1621 |   +0.83  800 |   +7.93  877 |  Arkansas St.
1108  Elias Rapieque            =  +0.90      196  |   -1.24 2793 |   +2.13  124 |   +4.38 1203 |  Loyola Chicago
1109  De'Ante Green             =  +0.89      336  |   +0.85  879 |   +0.04 1616 |   +7.84  895 |  Tennessee Tech
1110  Ruben Dominguez           =  +0.89      257  |   -0.43 2142 |   +1.33  453 |  +11.07  618 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Cale Barclay              =  +0.89      238  |   +0.41 1273 |   +0.48 1109 |   -7.69 2305 |  Southern Utah
1112  Caden Powell              =  +0.89      215  |   +0.34 1339 |   +0.56 1037 |  +10.58  661 |  Baylor
1113  Vincent Delano            =  +0.89      230  |   +0.93  833 |   -0.03 1698 |   -6.24 2168 |  Northern Colo.
1114  Adlan Elamin              =  +0.89      161  |   -0.01 1707 |   +0.90  750 |  +13.98  444 |  Cincinnati
1115  Kerem Konan               =  +0.89      333  |   +0.67 1040 |   +0.22 1411 |   +7.85  891 |  Duquesne
1116  Dontrez Williams          =  +0.88      270  |   +0.44 1241 |   +0.44 1156 |   +1.74 1440 |  UNLV
1117  Grant Neal                =  +0.88      180  |   +0.32 1354 |   +0.55 1042 |   -2.99 1865 |  Bellarmine
1118  Armon Almuttar            =  +0.87      116  |   -0.11 1830 |   +0.98  693 |   +1.05 1496 |  Northwestern St.
1119  Jaxson Thompson           =  +0.87      353  |   +1.29  593 |   -0.42 2100 |   +3.70 1260 |  Rice
1120  EJ Vernon                 =  +0.87      193  |   -0.83 2486 |   +1.70  252 |   +7.26  943 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Precious Idiaru           =  +0.87      274  |   +1.98  266 |   -1.12 2737 |   +1.05 1498 |  IU Indy
1122  Pearson Carmichael        =  +0.86      277  |   +0.26 1427 |   +0.61  985 |   +8.20  849 |  Boise St.
1123  Ty Pence                  =  +0.86      254  |   +0.38 1301 |   +0.48 1107 |   +8.70  810 |  Akron
1124  Jaylin Stewart            =  +0.86      113  |   +1.38  534 |   -0.51 2187 |   +6.26 1030 |  SMU
1125  Joshua Dalton             =  +0.86      342  |   +0.93  834 |   -0.06 1722 |   -3.01 1867 |  Elon
1126  HARRY.BEAUCHAMP           =  +0.86       99  |   -0.08 1789 |   +0.93  727 |   -1.52 1734 |  Central Ark.
1127  Nick Allen                =  +0.86      131  |   +0.28 1405 |   +0.58 1016 |   +6.98  963 |  Illinois St.
1128  Dominick Nelson           =  +0.86      318  |   -0.18 1896 |   +1.03  650 |   +0.49 1564 |  Utah Valley
1129  Isaiah Johnson-Arigu      =  +0.85      321  |   +1.66  390 |   -0.80 2480 |   -4.14 1982 |  UNI
1130  Cameron Grant             =  +0.85      336  |   +1.42  510 |   -0.57 2246 |   -5.62 2115 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Tyran Mason               =  +0.85      392  |   +0.62 1079 |   +0.23 1397 |   +3.74 1257 |  ETSU
1132  Frank Oguche              =  +0.85      234  |   +1.12  684 |   -0.27 1931 |   +7.70  905 |  Charlotte
1133  Kole Williams             =  +0.85      247  |   +0.38 1303 |   +0.47 1128 |   -3.86 1953 |  Le Moyne
1134  Isaac Hawkins             =  +0.85      181  |   +0.97  790 |   -0.12 1787 |   +1.25 1473 |  Utah Valley
1135  Jamari McDowell           =  +0.84      320  |   +1.68  381 |   -0.83 2507 |  +10.64  656 |  Wake Forest
1136  Julius Price              =  +0.84      441  |   +0.46 1212 |   +0.38 1211 |   +7.34  937 |  Stanford
1137  Aidan McDowell            =  +0.84      342  |   +0.30 1386 |   +0.54 1052 |   -1.90 1772 |  Sam Houston
1138  Devon Pryor               =  +0.84      314  |   -0.01 1697 |   +0.84  794 |   -1.42 1718 |  UTRGV
1139  JT Pettigrew              =  +0.83      313  |   +0.87  864 |   -0.04 1700 |   +5.22 1132 |  Valparaiso
1140  Jerrin Samuel             =  +0.83      147  |   +0.09 1587 |   +0.74  876 |  +10.15  694 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Benny Gealer              =  +0.83      325  |   +1.21  628 |   -0.38 2059 |   +7.49  924 |  UIC
1142  Mister Dean               =  +0.83      104  |   +0.90  849 |   -0.07 1736 |   +3.79 1256 |  UCF
1143  Jalen Pitre               =  +0.83      193  |   +0.38 1300 |   +0.45 1147 |   -1.46 1722 |  Buffalo
1144  Kayde Dotson              =  +0.83      176  |   -0.21 1939 |   +1.04  645 |   -2.55 1834 |  UC San Diego
1145  Dai Dai Ames              =  +0.82      256  |   +0.01 1678 |   +0.82  815 |   +7.96  874 |  Tennessee
1146  Jamier Jones              =  +0.82      294  |   +0.46 1214 |   +0.37 1229 |   +6.15 1039 |  Missouri
1147  Maksim Brnovic            =  +0.82      205  |   +1.00  769 |   -0.18 1841 |  +12.91  507 |  Arizona
1148  Sin'Cere Jones            =  +0.81      101  |   -0.07 1777 |   +0.88  765 |  +16.27  329 |  Virginia Tech
1149  Davion Hill               =  +0.81      288  |   +1.72  364 |   -0.91 2566 |   +5.55 1103 |  San Diego
1150  Jackson Holt              =  +0.81      240  |   +0.58 1105 |   +0.23 1402 |   -4.10 1977 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Dragos Lungu              =  +0.81      380  |   +0.57 1121 |   +0.23 1396 |   +1.57 1452 |  Fresno St.
1152  Joe Sayler                =  +0.80      311  |   +1.50  475 |   -0.70 2390 |   +5.21 1134 |  South Dakota St.
1153  Ishan Sharma              =  +0.80      375  |   +1.24  616 |   -0.43 2112 |  +10.71  648 |  Saint Louis
1154  Tristen Guillouette       =  +0.80      139  |   +0.79  924 |   +0.01 1649 |   +7.13  954 |  FGCU
1155  Eric Dibami               =  +0.80      202  |   -0.09 1809 |   +0.89  758 |  +10.88  632 |  UC Santa Barbara
1156  Trevian Carson            =  +0.80      140  |   +0.18 1493 |   +0.62  978 |  +14.32  427 |  Cincinnati
1157  Jayden Dawson             =  +0.80      297  |   +0.34 1334 |   +0.46 1139 |   +5.38 1116 |  Loyola Chicago
1158  KJ Cochran                =  +0.80      171  |   +1.77  339 |   -0.98 2628 |   +2.42 1374 |  Santa Clara
1159  Beau Billingsley          =  +0.80      182  |   -0.28 2009 |   +1.08  625 |   +0.44 1568 |  A&M-Corpus Christi
1160  Landon Vanderwarker       =  +0.80      195  |   -0.74 2397 |   +1.54  339 |   +4.55 1194 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  David Terrell Jr.         =  +0.79      319  |   +0.54 1147 |   +0.26 1374 |  +10.71  646 |  SMU
1162  Vaughn Weems              =  +0.79      349  |   +0.79  925 |   +0.00 1663 |   +7.54  922 |  Nevada
1163  Sasa Ciani                =  +0.79      194  |   -0.24 1965 |   +1.03  649 |   -3.09 1874 |  Sacramento St.
1164  Chandler Watts            =  +0.79      163  |   +0.53 1153 |   +0.26 1366 |   -3.86 1952 |  Southern Miss.
1165  Gerard O'Keefe            =  +0.79      340  |   +0.96  799 |   -0.17 1831 |   +6.28 1027 |  Columbia
1166  Jayson Petty              =  +0.79      287  |   -0.42 2137 |   +1.21  524 |   -6.54 2196 |  Central Mich.
1167  Hamad Mousa               =  +0.79      322  |   +1.16  660 |   -0.37 2048 |   -6.53 2193 |  Cal Poly
1168  Cameron Fens              =  +0.79      134  |   +0.22 1467 |   +0.57 1026 |   +5.92 1063 |  North Carolina
1169  Corey Chest               =  +0.78      129  |   +0.85  884 |   -0.07 1728 |   +4.63 1181 |  McNeese
1170  Dorian Finister           =  +0.78      263  |   -0.24 1959 |   +1.01  664 |   +7.69  906 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Anton Strelnikov          =  +0.78      195  |   +0.31 1373 |   +0.47 1131 |   +4.93 1158 |  Dartmouth
1172  Christian Williams        =  +0.77      318  |   +0.69 1017 |   +0.09 1571 |   +3.23 1302 |  Cal St. Fullerton
1173  Christophe Pare           =  +0.77      136  |   -0.79 2448 |   +1.56  326 |   -7.61 2300 |  UIW
1174  Jayden Riley              =  +0.77      122  |   -0.21 1943 |   +0.98  694 |   +0.99 1505 |  SIUE
1175  Elijah Jones              =  +0.77      243  |   +0.17 1508 |   +0.59 1004 |  +13.16  486 |  George Mason
1176  Ansar Osman               =  +0.76      102  |   +0.20 1481 |   +0.57 1030 |   -1.83 1765 |  North Ala.
1177  Isaiah Sutherland         =  +0.76      238  |   +0.41 1270 |   +0.35 1245 |   -0.74 1663 |  Green Bay
1178  Jaquan Womack             =  +0.76      356  |   +0.48 1197 |   +0.29 1328 |   +3.18 1305 |  Towson
1179  Ariik Mawien              =  +0.76      113  |   +0.70 1006 |   +0.06 1598 |   -1.92 1774 |  Northern Colo.
1180  Jaxon Prunty              =  +0.75      185  |   +0.54 1144 |   +0.21 1415 |   -3.02 1869 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Tylen Riley               =  +0.75      222  |   +0.12 1565 |   +0.63  969 |  +10.83  637 |  Cincinnati
1182  Oliver Kanden             =  +0.74      150  |   +1.33  563 |   -0.59 2265 |   +5.76 1077 |  Pepperdine
1183  Dimitri Clerc             =  +0.74      112  |   +0.04 1640 |   +0.70  910 |   +6.70  980 |  Massachusetts
1184  Evan Boisdur              =  +0.74      291  |   +0.40 1286 |   +0.35 1254 |   -0.52 1648 |  Abilene Christian
1185  Kaia Isaac                =  +0.74      270  |   -1.08 2674 |   +1.82  195 |   -2.79 1850 |  Portland
1186  Luka Savanovic            =  +0.74      114  |   +0.68 1020 |   +0.05 1600 |   +1.90 1428 |  Campbell
1187  Alier Maluk               =  +0.73      252  |   +1.72  363 |   -0.98 2632 |   +6.62  989 |  McNeese
1188  Langston Redfield         =  +0.73      161  |   +0.61 1088 |   +0.12 1519 |   +4.97 1150 |  UC Irvine
1189  Gasper Kocevar            =  +0.73      128  |   -0.01 1709 |   +0.74  872 |   +4.96 1155 |  Howard
1190  Marin Petkov              =  +0.73      150  |   -0.08 1788 |   +0.81  825 |   +6.10 1050 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Elijah Duval              =  +0.73      202  |   +0.91  844 |   -0.18 1843 |   +3.21 1303 |  UAB
1192  Karl Poom                 =  +0.73      170  |   +0.91  848 |   -0.18 1839 |   -4.03 1968 |  North Dakota St.
1193  Salim London              =  +0.73      415  |   +0.65 1056 |   +0.08 1579 |   +0.95 1512 |  UAB
1194  Elijah Price              =  +0.72      363  |   +1.38  531 |   -0.65 2341 |   +7.68  908 |  Nevada
1195  Michael Walz              =  +0.72      254  |   +0.79  927 |   -0.07 1727 |   +7.84  894 |  Charlotte
1196  Andrew Osasuyi            =  +0.72      124  |   +0.14 1550 |   +0.58 1013 |  +12.09  551 |  Georgia
1197  Bryson Lucas              =  +0.72      359  |   +2.17  203 |   -1.45 2954 |   +0.49 1562 |  FGCU
1198  Reese Miller              =  +0.72      298  |   -0.36 2085 |   +1.08  622 |   +6.72  978 |  UTEP
1199  Hayden Tibbits            =  +0.72      465  |   +1.48  487 |   -0.77 2451 |   +3.27 1297 |  St. Thomas (MN)
1200  Parker Friedrichsen       =  +0.72      150  |   +0.51 1167 |   +0.21 1418 |   +5.20 1135 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  TreVaun Clark             =  +0.71      126  |   +0.05 1632 |   +0.67  936 |   +0.00 1604 |  UT Arlington
1202  Will Felton               =  +0.71      275  |   +0.39 1287 |   +0.32 1290 |   +0.86 1520 |  N.C. A&T
1203  Jeremy Elyzee             =  +0.71      358  |   +1.30  583 |   -0.60 2278 |   +1.55 1454 |  UAB
1204  Tom House                 =  +0.71      358  |   +1.71  369 |   -1.00 2653 |   +6.93  965 |  Furman
1205  Elijah Gertrude           =  +0.71      232  |   -0.12 1841 |   +0.82  810 |  +14.62  411 |  Virginia
1206  Curtis Givens III         =  +0.70      176  |   -0.55 2244 |   +1.25  495 |   +7.60  915 |  Ohio St.
1207  Rytis Petraitis           =  +0.70      172  |   -0.17 1891 |   +0.87  770 |   +7.35  934 |  New Mexico
1208  Daemar Kelly              =  +0.70      118  |   -0.22 1945 |   +0.92  739 |   -4.06 1972 |  Mercyhurst
1209  Quan Lax                  =  +0.70      222  |   +0.76  958 |   -0.06 1726 |   -3.71 1945 |  North Ala.
1210  Caden Pierce              =  +0.69      294  |   +0.58 1112 |   +0.11 1533 |   +6.41 1009 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Cam Manyawu               =  +0.69      103  |   -0.40 2120 |   +1.09  619 |  +15.49  371 |  Iowa
1212  Keegan Harvey             =  +0.69      362  |   -0.45 2161 |   +1.14  573 |   -4.42 2008 |  Bryant
1213  Max Pikaar                =  +0.69      347  |   +1.60  421 |   -0.91 2573 |   +5.27 1128 |  Southern Ill.
1214  Demar Burton              =  +0.69      188  |   +0.32 1353 |   +0.36 1231 |  -10.73 2585 |  Eastern Ill.
1215  Elton James               =  +0.69      169  |   +0.50 1174 |   +0.19 1443 |   -0.51 1647 |  Ga. Southern
1216  Jamari Phillips           =  +0.69      306  |   -0.29 2013 |   +0.97  701 |   -0.67 1660 |  Washington St.
1217  Eoin Dillon               =  +0.68      226  |   -0.56 2252 |   +1.24  500 |   +1.07 1493 |  Belmont
1218  Arness Lawson             =  +0.68      188  |   +0.58 1113 |   +0.10 1551 |   +7.74  900 |  Duquesne
1219  Jaxson Ford               =  +0.68      198  |   +0.15 1534 |   +0.53 1062 |   -5.29 2080 |  East Texas A&M
1220  Oscar Goodman             =  +0.68      129  |   +0.70 1005 |   -0.02 1683 |  +11.93  558 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Kany Musungay Tchanda     =  +0.68      141  |   +0.95  807 |   -0.28 1934 |   +0.14 1590 |  Longwood
1222  Devin Royal               =  +0.68      406  |   +0.28 1404 |   +0.40 1198 |   +5.91 1065 |  Villanova
1223  Luke Gray                 =  +0.68      281  |   +0.35 1328 |   +0.33 1275 |   -3.38 1900 |  Oral Roberts
1224  Mason Fuentes             =  +0.68      178  |   -0.05 1756 |   +0.73  887 |   -8.40 2369 |  Stetson
1225  Milhan Charles            =  +0.68      139  |   +0.55 1137 |   +0.13 1516 |   +2.76 1338 |  Fla. Atlantic
1226  Mari Jordan               =  +0.67      305  |   -0.39 2107 |   +1.06  631 |   -8.68 2403 |  Bethune-Cookman
1227  Anthony Thompson          =  +0.67      260  |   +0.16 1522 |   +0.51 1083 |  +10.15  695 |  Ohio St.
1228  Jaheem Webber             =  +0.67      250  |   +0.30 1389 |   +0.38 1217 |   +6.50 1000 |  Southern Ill.
1229  Nyk Lewis                 =  +0.67      371  |   +1.33  560 |   -0.66 2357 |   +9.84  724 |  VCU
1230  Devin Vanterpool          =  +0.67      173  |   -0.65 2317 |   +1.32  457 |   +2.77 1337 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  LJ Smith                  =  +0.67      227  |   +1.66  389 |   -0.99 2636 |   +9.15  775 |  Ohio St.
1232  Will James, Jr.           =  +0.67      289  |   -0.29 2015 |   +0.96  710 |   +0.41 1570 |  Toledo
1233  Akbar Waheed III          =  +0.67      109  |   -0.45 2163 |   +1.12  592 |   +9.95  713 |  St. Bonaventure
1234  Lazar Djokovic            =  +0.67      354  |   +0.10 1582 |   +0.57 1025 |  +10.13  697 |  VCU
1235  Jackson Keith             =  +0.66      246  |   +0.10 1583 |   +0.57 1028 |  +11.08  617 |  Davidson
1236  Aidan Hadaway             =  +0.66      162  |   -0.78 2443 |   +1.45  389 |   -1.24 1705 |  Green Bay
1237  Bol Dengdit               =  +0.66      283  |   +0.16 1519 |   +0.50 1093 |   +5.34 1122 |  Hawaii
1238  Rene D'Amelio             =  +0.66      193  |   -0.09 1806 |   +0.75  862 |   -2.38 1825 |  California Baptist
1239  Izaiah Day                =  +0.66      165  |   +1.22  626 |   -0.56 2235 |   -3.52 1919 |  Morehead St.
1240  Lathan Sommerville        =  +0.66      214  |   +1.30  589 |   -0.64 2322 |   +2.15 1394 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Alex Harper               =  +0.66      183  |   +0.89  853 |   -0.24 1892 |   -0.08 1608 |  Charleston So.
1242  Jamarion Davis-Fleming    =  +0.66      104  |   -0.88 2526 |   +1.54  336 |   +5.75 1079 |  Alabama
1243  Trevon Payton             =  +0.66      316  |   -0.99 2602 |   +1.64  275 |   -2.05 1791 |  Bradley
1244  Chendall Weaver           =  +0.65      209  |   +0.18 1489 |   +0.47 1129 |  +13.06  495 |  Houston
1245  Trey Williams Jr          =  +0.65      132  |   +0.36 1319 |   +0.29 1322 |   +0.92 1515 |  Missouri St.
1246  Uriyah Rojas              =  +0.65      330  |   +1.39  522 |   -0.74 2420 |   +8.70  811 |  Wyoming
1247  CADE.TYSON                =  +0.65      144  |   +1.25  608 |   -0.61 2287 |  +10.09  700 |  Minnesota
1248  Gus Yalden                =  +0.65      152  |   +0.71  999 |   -0.06 1723 |   +5.59 1096 |  Vermont
1249  Brennan Miller            =  +0.65      257  |   +0.85  877 |   -0.21 1861 |   -2.18 1803 |  SIUE
1250  Mike Broxton jr           =  +0.65      129  |   +1.40  519 |   -0.75 2427 |   -0.91 1675 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  William Whorton           =  +0.64      138  |   +0.85  882 |   -0.21 1864 |   +5.61 1094 |  Memphis
1252  Travis Perry              =  +0.64      185  |   +0.22 1464 |   +0.42 1177 |   +9.48  753 |  Dayton
1253  Caleb Hollenbeck          =  +0.64      233  |   +0.96  801 |   -0.32 1976 |   +6.71  979 |  Tennessee Tech
1254  Luke Rasmussen            =  +0.64      267  |   +0.10 1578 |   +0.54 1053 |   +4.22 1217 |  Marshall
1255  Ben Oosterbaan            =  +0.64      196  |   -0.16 1884 |   +0.80  828 |   +8.16  852 |  San Francisco
1256  AJ Storr                  =  +0.64      130  |   +0.48 1193 |   +0.16 1473 |   +1.92 1426 |  UNLV
1257  Matt Bewley               =  +0.64      124  |   -0.58 2269 |   +1.22  513 |   -7.05 2236 |  LIU
1258  Kareem Stagg              =  +0.64      268  |   +1.91  294 |   -1.27 2849 |   +9.70  736 |  Georgia
1259  Tim Franks                =  +0.64      328  |   +0.38 1299 |   +0.26 1378 |   +3.18 1304 |  St. Thomas (MN)
1260  Kris Parker               =  +0.64      181  |   -1.09 2685 |   +1.73  232 |   +7.73  901 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Dayan Nessah              =  +0.64      280  |   +0.12 1563 |   +0.51 1082 |   +5.95 1060 |  Loyola Chicago
1262  Massamba Diop             =  +0.63      262  |   +1.33  568 |   -0.69 2386 |   +6.55  994 |  Gonzaga
1263  Seydina N'Diaye           =  +0.63      226  |   -0.49 2193 |   +1.12  589 |   +3.82 1255 |  FIU
1264  Foday Sheriff             =  +0.63      229  |   +1.35  543 |   -0.72 2397 |   -8.48 2378 |  Chicago St.
1265  Josiah Cunningham         =  +0.63      247  |   +0.96  796 |   -0.33 1995 |   +7.98  873 |  Columbia
1266  Scottie Hubbard           =  +0.63      119  |   +0.51 1165 |   +0.12 1525 |   +6.64  985 |  Old Dominion
1267  Dillon Watt               =  +0.63      304  |   +0.59 1094 |   +0.03 1625 |   -2.68 1841 |  Army West Point
1268  Buddy Hammer Jr.          =  +0.63      170  |   -0.04 1750 |   +0.67  932 |   +9.16  772 |  Akron
1269  Chidi Chiakwelu           =  +0.63      273  |   +0.34 1330 |   +0.29 1332 |   -3.67 1938 |  Presbyterian
1270  Jayden Thomas             =  +0.62      217  |   -0.30 2020 |   +0.92  733 |   -4.84 2036 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Sam Orme                  =  +0.62      252  |   +0.15 1541 |   +0.48 1117 |  +14.14  436 |  Nebraska
1272  Adante’ Holiman           =  +0.62      296  |   +1.82  324 |   -1.20 2798 |   +5.47 1110 |  Old Dominion
1273  Nic Codie                 =  +0.62      180  |   -0.82 2474 |   +1.44  394 |   +8.91  796 |  SMU
1274  Owen Bronston, Jr.        =  +0.62      177  |   -0.21 1938 |   +0.83  804 |   -7.72 2314 |  Cleveland St.
1275  Lase Olalere              =  +0.62      261  |   -0.16 1876 |   +0.78  842 |   -0.61 1654 |  Charleston So.
1276  Isaiah Lewis              =  +0.62      163  |   -0.10 1814 |   +0.72  894 |   -0.98 1688 |  A&M-Corpus Christi
1277  Elidjah Savane            =  +0.62      261  |   -0.78 2442 |   +1.40  409 |   -0.75 1666 |  Ga. Southern
1278  Jameel Morris             =  +0.61      250  |   -0.11 1833 |   +0.72  890 |   -9.13 2435 |  Bethune-Cookman
1279  Baye Fall                 =  +0.60      165  |   +0.30 1377 |   +0.30 1310 |   +1.98 1422 |  Fresno St.
1280  Korbin Dixon              =  +0.60      118  |   -0.66 2329 |   +1.26  490 |   +0.01 1603 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Dylan James               =  +0.60      318  |   -1.03 2634 |   +1.63  285 |  +14.99  389 |  George Washington
1282  Kameron Foman             =  +0.60      278  |   +0.50 1173 |   +0.10 1558 |   -8.17 2359 |  Chicago St.
1283  Rashaud Marshall          =  +0.59      242  |   -0.40 2118 |   +0.99  688 |   -3.64 1934 |  Austin Peay
1284  Antoine Lorick III        =  +0.59      303  |   -0.05 1754 |   +0.64  956 |   -2.81 1854 |  Buffalo
1285  Yoav Berman               =  +0.59      363  |   +0.65 1055 |   -0.06 1720 |   +7.23  949 |  Duquesne
1286  Braelon Green             =  +0.59      317  |   -0.81 2463 |   +1.39  410 |   +2.27 1388 |  Eastern Mich.
1287  Julian Bowie              =  +0.59      244  |   +1.20  637 |   -0.61 2293 |   +4.96 1154 |  Boise St.
1288  Devin Williams            =  +0.59      251  |   +0.81  916 |   -0.22 1877 |   +7.03  958 |  Seton Hall
1289  Jevon Porter              =  +0.59      402  |   +0.95  811 |   -0.36 2031 |   +1.12 1485 |  LMU (CA)
1290  Gabriel Landeira          =  +0.59      163  |   +0.28 1401 |   +0.30 1307 |   +8.86  802 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  DUG.MCDANIEL              =  +0.59      125  |   +0.06 1624 |   +0.53 1063 |   +9.91  718 |  Pacific
1292  Torian Lee                =  +0.59      135  |   +0.18 1500 |   +0.41 1190 |   +4.77 1165 |  UC Irvine
1293  Eetu Heinonen             =  +0.59      139  |   +0.03 1647 |   +0.55 1043 |  +14.06  441 |  Davidson
1294  Mason Ritter              =  +0.58      289  |   +1.03  747 |   -0.44 2117 |   +6.26 1029 |  Columbia
1295  Maruan Cicic              =  +0.58      153  |   +0.89  855 |   -0.31 1965 |   -0.63 1656 |  Green Bay
1296  Donovan Williams Jr.      =  +0.58      138  |   +1.31  582 |   -0.73 2402 |  +14.75  404 |  Georgia
1297  Josh Smith                =  +0.58      251  |   +0.95  815 |   -0.37 2041 |   -4.62 2022 |  Southern Ind.
1298  LJ Hackman                =  +0.58      271  |   +1.37  536 |   -0.79 2465 |   +2.45 1371 |  Western Ky.
1299  Yonatan Levy              =  +0.58      271  |   +0.22 1463 |   +0.36 1240 |   +3.51 1278 |  Chattanooga
1300  Montana Wheeler           =  +0.58      178  |   +0.82  904 |   -0.25 1905 |   +3.42 1287 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Rory Hawke                =  +0.57      108  |   +1.07  715 |   -0.50 2169 |  +11.65  580 |  Saint Mary's (CA)
1302  Taj Au-Duke               =  +0.57      380  |   -0.14 1867 |   +0.71  899 |   +7.77  899 |  St. Bonaventure
1303  Caden Bell                =  +0.57      300  |   +1.10  698 |   -0.53 2201 |   -2.22 1807 |  UTRGV
1304  Sir Issac Herron          =  +0.57      108  |   +0.14 1551 |   +0.43 1166 |   +2.71 1343 |  Temple
1305  Ty-Laur Johnson           =  +0.57      266  |   -0.88 2524 |   +1.45  387 |   +0.59 1552 |  Tennessee St.
1306  Isaiah Brown              =  +0.56      190  |   -0.04 1748 |   +0.61  993 |   +2.53 1362 |  Howard
1307  Kai Simpson               =  +0.56      325  |   +0.52 1157 |   +0.04 1615 |   -3.36 1897 |  Northwestern St.
1308  Maximo Adams              =  +0.56      323  |   -1.19 2763 |   +1.75  219 |   +4.59 1185 |  North Carolina
1309  Fedor Zugic               =  +0.56      310  |   -0.49 2191 |   +1.05  636 |   +4.53 1195 |  Santa Clara
1310  Nate Malosa               =  +0.56      283  |   -1.18 2760 |   +1.74  223 |  -12.31 2691 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Tianhao (Howie) Wu        =  +0.56      130  |   +0.15 1529 |   +0.40 1193 |  -15.13 2870 |  Mississippi Val.
1312  Jasraj Gill               =  +0.55      331  |   +0.53 1151 |   +0.02 1637 |   -3.64 1933 |  Lafayette
1313  BJ Ward                   =  +0.55      402  |   +0.35 1323 |   +0.20 1431 |   +2.33 1383 |  ETSU
1314  Alliou Fall               =  +0.55      197  |   -0.47 2176 |   +1.02  660 |   +0.81 1529 |  Iona
1315  IJ Ezuma                  =  +0.55      104  |   -0.58 2264 |   +1.12  590 |   -6.13 2152 |  Bethune-Cookman
1316  Kam Burton                =  +0.55      281  |   +1.52  463 |   -0.97 2620 |   -2.84 1857 |  La Salle
1317  Jackson Holcombe          =  +0.55      358  |   -0.20 1930 |   +0.75  867 |   +2.92 1324 |  Utah
1318  Kamden McGilveary         =  +0.54      181  |   +0.50 1175 |   +0.04 1610 |   -5.66 2120 |  Ball St.
1319  Emmanuel Innocenti        =  +0.54      220  |   +0.34 1332 |   +0.20 1423 |   +8.63  819 |  Arizona St.
1320  Jack Browder              =  +0.54      193  |   +1.01  764 |   -0.47 2143 |   -0.03 1607 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  RJ Jones                  =  +0.54      176  |   +0.04 1641 |   +0.50 1091 |   -0.18 1617 |  Washington St.
1322  Zander Carter             =  +0.54      314  |   +1.05  734 |   -0.50 2179 |   +5.48 1109 |  Liberty
1323  Anquan Boldin Jr.         =  +0.54      247  |   +0.54 1145 |   -0.00 1666 |   -7.31 2263 |  Stonehill
1324  Isaac Celiscar            =  +0.54      258  |   -0.04 1736 |   +0.58 1018 |   +9.87  722 |  Baylor
1325  Tylis Jordan              =  +0.54      422  |   +1.68  382 |   -1.14 2752 |   +5.20 1136 |  Georgia Tech
1326  Evan Stinson              =  +0.54      201  |   -0.83 2480 |   +1.36  430 |   +5.00 1146 |  Stanford
1327  Christian Martin          =  +0.54      128  |   -0.35 2064 |   +0.88  764 |   +4.12 1229 |  Massachusetts
1328  Jed Miller                =  +0.53      246  |   +0.62 1075 |   -0.09 1755 |   +0.90 1518 |  Montana St.
1329  Alton Hamilton IV         =  +0.53      302  |   +0.08 1598 |   +0.45 1149 |   -7.21 2253 |  Eastern Wash.
1330  Justin Houser             =  +0.53      226  |   -0.11 1834 |   +0.64  952 |   +0.60 1550 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Bryce Heard               =  +0.53      269  |   -0.09 1799 |   +0.61  980 |   +8.96  789 |  Wichita St.
1332  Joshua Obiora             =  +0.53      340  |   +1.03  742 |   -0.51 2182 |   -1.34 1712 |  Delaware St.
1333  Trey Harris III           =  +0.52      185  |   +0.38 1305 |   +0.15 1485 |   -0.87 1672 |  Tarleton St.
1334  Jaden Alexander           =  +0.52      367  |   +0.71  996 |   -0.19 1848 |   +2.83 1331 |  CSU Bakersfield
1335  Marcus Jackson            =  +0.52      181  |   -0.19 1907 |   +0.71  905 |   -6.39 2182 |  Mercyhurst
1336  Jabez Jenkins             =  +0.52      288  |   -0.78 2445 |   +1.31  467 |   +2.78 1335 |  Belmont
1337  Jorke Aav                 =  +0.52      230  |   +0.15 1537 |   +0.37 1223 |   +0.37 1574 |  Longwood
1338  Tajuan Simpkins           =  +0.52      262  |   +1.49  481 |   -0.97 2622 |   +7.69  907 |  Mississippi St.
1339  Tyler Harris              =  +0.52      191  |   -0.19 1916 |   +0.71  901 |   +2.10 1401 |  UNLV
1340  Gabe Weis                 =  +0.52      150  |   +0.31 1375 |   +0.21 1414 |   +2.76 1339 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Will Occomy               =  +0.52       99  |   -1.22 2782 |   +1.73  228 |   -3.43 1908 |  Robert Morris
1342  Samson Reilly             =  +0.51      300  |   +2.19  200 |   -1.68 3055 |   -4.06 1974 |  Sacred Heart
1343  Myles Walker              =  +0.51      131  |   -0.20 1929 |   +0.71  900 |   +6.41 1008 |  Nevada
1344  Uriah Tenette             =  +0.51      394  |   -0.03 1721 |   +0.54 1054 |   +6.00 1058 |  New Mexico
1345  Jaxson Terry              =  +0.51      140  |   +0.61 1083 |   -0.10 1765 |   +5.72 1081 |  Boston U.
1346  Josh Goodwin              =  +0.51      132  |   +0.24 1447 |   +0.27 1355 |   -0.56 1653 |  Northeastern
1347  Jayden Johnson            =  +0.51      100  |   +1.25  610 |   -0.74 2418 |   +1.68 1445 |  Bowling Green
1348  Dusan Makitan             =  +0.51      365  |   +1.48  488 |   -0.97 2625 |   +5.84 1071 |  Ohio
1349  David Torresani           =  +0.50      124  |   -1.14 2727 |   +1.64  277 |  +12.59  525 |  San Diego St.
1350  Makhan Diouf              =  +0.50      161  |   -0.18 1901 |   +0.68  929 |   -2.23 1808 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Ronnie Harrison           =  +0.50      320  |   +0.47 1205 |   +0.03 1627 |   -1.55 1739 |  Washington St.
1352  Jacob Bascom              =  +0.50      173  |   -0.97 2590 |   +1.47  372 |   -5.54 2107 |  Central Mich.
1353  Saliou Niang              =  +0.50      318  |   +0.83  898 |   -0.33 1997 |  +16.05  336 |  LSU
1354  Rahmir Barno              =  +0.50      171  |   +1.32  573 |   -0.82 2501 |   -1.99 1785 |  UC San Diego
1355  Tre Powell                =  +0.49      166  |   +1.33  567 |   -0.84 2511 |  -12.14 2684 |  Alabama St.
1356  Jaylen Thompson           =  +0.49      247  |   -0.48 2186 |   +0.97  707 |   +3.56 1271 |  Pacific
1357  Manie Joses               =  +0.48      163  |   -0.84 2491 |   +1.33  454 |   +4.95 1156 |  Hawaii
1358  Deywilk Tavarez           =  +0.48      138  |   +1.08  712 |   -0.60 2280 |   -4.34 1997 |  Hofstra
1359  Antoine Hurns             =  +0.47      191  |   +0.38 1307 |   +0.10 1557 |   +1.50 1458 |  N.C. A&T
1360  Julen Iturbe              =  +0.47      341  |   +0.02 1667 |   +0.46 1143 |   -0.10 1610 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Alonzo Clawson-Smith      =  +0.47      236  |   +0.72  987 |   -0.25 1903 |   -7.54 2291 |  Southeast Mo. St.
1362  Will McClendon            =  +0.47      296  |   +1.22  623 |   -0.75 2438 |   +6.55  995 |  Pepperdine
1363  Josiah Shackelford        =  +0.47      320  |   +1.57  438 |   -1.10 2728 |   +1.48 1460 |  Bowling Green
1364  Quintero Barnett          =  +0.47      342  |   -0.13 1853 |   +0.60 1002 |   -0.96 1683 |  Middle Tenn.
1365  Luke Isaak                =  +0.46      109  |   -0.03 1731 |   +0.50 1097 |   +6.18 1035 |  UC Irvine
1366  Axton Perry               =  +0.46      178  |   +0.69 1010 |   -0.23 1884 |   -5.22 2072 |  Southeast Mo. St.
1367  Izan Almansa              =  +0.46      238  |   -0.80 2457 |   +1.26  492 |   +3.88 1251 |  Gonzaga
1368  Kevon Vanderhorst         =  +0.46      449  |   -0.67 2342 |   +1.13  579 |   -0.63 1657 |  Iona
1369  James Brown               =  +0.46      365  |   -0.12 1840 |   +0.58 1019 |   +1.33 1469 |  Howard
1370  Dallas Hobbs              =  +0.46      238  |   -0.10 1813 |   +0.55 1039 |   +1.00 1503 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Noah Feddersen            =  +0.46      307  |   -0.75 2406 |   +1.21  522 |   +5.36 1120 |  Colorado
1372  Kanaan Carlyle            =  +0.46      406  |   +0.69 1016 |   -0.23 1887 |   -1.55 1741 |  Fla. Atlantic
1373  Xander Pintelon           =  +0.46      206  |   -0.03 1734 |   +0.49 1103 |   +9.75  732 |  Wake Forest
1374  Jay Rodgers               =  +0.45      107  |   +0.13 1555 |   +0.33 1280 |   +7.22  951 |  Penn St.
1375  Nino Carter-Smith         =  +0.45      156  |   +0.18 1496 |   +0.27 1352 |   +1.57 1450 |  NIU
1376  Charles Johnston          =  +0.45      331  |   +1.61  416 |   -1.16 2769 |   +6.05 1053 |  Furman
1377  James Morrow              =  +0.45      213  |   +0.00 1684 |   +0.45 1148 |  -11.10 2607 |  Jacksonville
1378  Orlando Lovejoy           =  +0.45      299  |   +0.00 1681 |   +0.45 1153 |   -1.41 1716 |  Green Bay
1379  Tyler King                =  +0.45      199  |   -1.53 2961 |   +1.97  156 |   +0.63 1543 |  SIUE
1380  Jeff Nwankwo              =  +0.45      315  |   -0.25 1973 |   +0.70  916 |   -3.41 1906 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Leo Ricketts              =  +0.44      301  |   -0.30 2022 |   +0.74  873 |   -8.49 2380 |  Loyola Maryland
1382  Vice Zanki                =  +0.44      109  |   +0.45 1225 |   -0.01 1670 |   -1.57 1745 |  La Salle
1383  Julius Thedford           =  +0.44      210  |   +0.34 1333 |   +0.10 1554 |   +3.92 1247 |  Memphis
1384  Jordan Marsh              =  +0.44      215  |   +0.09 1592 |   +0.35 1252 |   +2.13 1396 |  Temple
1385  Gavin Gores               =  +0.44      262  |   -0.37 2092 |   +0.81  824 |   +8.63  820 |  Wyoming
1386  Youssouf Singare          =  +0.43      239  |   -2.06 3149 |   +2.49   63 |  -12.77 2725 |  Wagner
1387  Ryan Agarwal              =  +0.43      270  |   -0.17 1886 |   +0.60  997 |   +4.31 1210 |  Loyola Chicago
1388  Jabri Fitzpatrick         =  +0.43      282  |   +0.11 1576 |   +0.32 1281 |   +2.12 1398 |  Eastern Mich.
1389  Dontae Russo-Nance        =  +0.43      213  |   -0.68 2347 |   +1.10  610 |   +8.70  809 |  Pepperdine
1390  Harrison Beauchamp        =  +0.43      100  |   +0.66 1051 |   -0.23 1890 |   -5.49 2099 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Dwayne Aristode           =  +0.43      210  |   +1.17  653 |   -0.74 2421 |   +5.68 1086 |  Oregon
1392  Owen Larson               =  +0.43      413  |   -0.19 1908 |   +0.61  981 |   +1.61 1448 |  Drake
1393  Sam Wright                =  +0.42      308  |   +0.71 1001 |   -0.29 1945 |   -1.81 1761 |  Colgate
1394  Je'Shawn Stevenson        =  +0.42      406  |   +0.49 1180 |   -0.08 1738 |   +1.84 1434 |  North Texas
1395  Jacob Meyer               =  +0.42      465  |   +0.11 1574 |   +0.31 1304 |   +0.99 1504 |  Georgia St.
1396  Ashton Reynolds           =  +0.42      193  |   -0.30 2023 |   +0.72  895 |   -7.87 2329 |  Central Conn. St.
1397  Dallas Gardner            =  +0.41      460  |   +0.40 1280 |   +0.01 1648 |   -1.96 1782 |  Ga. Southern
1398  Danny Carbuccia           =  +0.41      319  |   -1.18 2759 |   +1.59  303 |   +2.70 1344 |  Massachusetts
1399  Brandon Fussell           =  +0.41      164  |   +0.15 1540 |   +0.27 1357 |   +0.60 1548 |  Samford
1400  Nick Petronio             =  +0.41      354  |   +0.77  952 |   -0.35 2018 |   +2.13 1395 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Ognjen Stankovic          =  +0.41      308  |   +0.04 1643 |   +0.37 1220 |   -2.74 1846 |  Manhattan
1402  Paulius Narvilas          =  +0.41      275  |   +0.75  970 |   -0.34 2002 |   -0.43 1642 |  VMI
1403  Chris Johnson             =  +0.41      354  |   +1.09  703 |   -0.68 2370 |  +11.77  569 |  Oregon St.
1404  Xavier Amos               =  +0.41      159  |   -0.28 2000 |   +0.69  923 |   +6.05 1055 |  Loyola Chicago
1405  Peyton Marshall           =  +0.40      147  |   +0.42 1267 |   -0.01 1673 |   +9.35  761 |  Charlotte
1406  Dominykas Daubaris        =  +0.40      165  |   +1.40  517 |   -0.99 2645 |  +10.59  658 |  California
1407  Frederik Erichsen         =  +0.40      247  |   -0.50 2196 |   +0.90  748 |   -3.72 1946 |  Radford
1408  Uzziah Buntyn             =  +0.40      232  |   +0.26 1418 |   +0.14 1495 |   +2.11 1399 |  NIU
1409  Abdullah Ahmed            =  +0.40      197  |   -1.51 2955 |   +1.91  169 |   +0.98 1506 |  Massachusetts
1410  Kobe McDowell-White       =  +0.40      380  |   +0.94  826 |   -0.54 2216 |   +2.97 1320 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Josiah Moore              =  +0.39      337  |   -0.21 1940 |   +0.61  990 |   +2.02 1413 |  Tulane
1412  Hank Alvey                =  +0.39      315  |   -0.04 1747 |   +0.43 1165 |   -2.78 1849 |  Lehigh
1413  Chad Cook                 =  +0.39      153  |   -1.33 2848 |   +1.72  236 |   +4.18 1223 |  Richmond
1414  Boogie Fland              =  +0.39      122  |   +0.06 1617 |   +0.33 1279 |   +3.90 1249 |  Florida
1415  Papa Amadou Kante         =  +0.39      233  |   +0.74  979 |   -0.35 2012 |   -4.33 1996 |  Little Rock
1416  Xavier Booker             =  +0.39      209  |   +0.14 1545 |   +0.25 1385 |  +13.51  468 |  UCLA
1417  Marqui Worthy             =  +0.39      305  |   +1.46  493 |   -1.07 2710 |   +3.93 1243 |  San Diego
1418  Marvin Christie III       =  +0.39      121  |   +0.27 1409 |   +0.11 1536 |   -1.46 1723 |  Jacksonville St.
1419  Martin Giant              =  +0.38      148  |   +0.91  846 |   -0.53 2200 |   -5.05 2058 |  UNC Greensboro
1420  Tony Williams             =  +0.38      320  |   +0.09 1589 |   +0.29 1327 |   +2.01 1415 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Max Majerle               =  +0.38      163  |   +1.30  585 |   -0.92 2579 |   -9.88 2512 |  Northern Ariz.
1422  Kayvaun Mulready          =  +0.38      464  |   +1.41  514 |   -1.03 2675 |   +6.64  984 |  Georgetown
1423  Kordrick Turner           =  +0.38      230  |   -0.43 2140 |   +0.80  829 |   -2.57 1835 |  Northwestern St.
1424  Luke Winkel               =  +0.37      317  |   +0.13 1554 |   +0.24 1389 |   -4.07 1975 |  North Dakota
1425  Tayshawn Comer            =  +0.37      267  |   -0.80 2459 |   +1.18  551 |   +2.58 1358 |  Washington
1426  Jarne Elouna Eyenga       =  +0.37      157  |   +1.57  441 |   -1.20 2805 |   +0.90 1519 |  Rice
1427  Jayden Williams           =  +0.36      123  |   +0.29 1395 |   +0.07 1584 |  -15.23 2873 |  Jackson St.
1428  Novak Manojlovic          =  +0.36      134  |   -0.54 2230 |   +0.90  749 |   -3.58 1924 |  Manhattan
1429  Shane Blakeney            =  +0.36      140  |   +0.21 1471 |   +0.15 1484 |  +10.76  642 |  South Carolina
1430  Cooper Schwieger          =  +0.36      192  |   -0.28 1999 |   +0.63  960 |  +10.86  634 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Angelo Brizzi             =  +0.35      146  |   +0.68 1023 |   -0.33 1987 |   +6.36 1018 |  North Carolina
1432  Lazerek Houston           =  +0.35      390  |   +1.17  655 |   -0.82 2487 |   -2.96 1863 |  Washington St.
1433  Jaylen Alexander          =  +0.35      263  |   -1.09 2681 |   +1.44  395 |   +0.56 1555 |  Kansas St.
1434  Damarien Yates            =  +0.35      150  |   -0.69 2356 |   +1.03  651 |   -5.28 2076 |  North Ala.
1435  Jeremy Foumena            =  +0.35      178  |   +0.88  859 |   -0.54 2211 |   +0.51 1560 |  UNLV
1436  Jovan Jester Jr.          =  +0.34      280  |   +0.43 1252 |   -0.09 1752 |   +2.80 1333 |  UC Irvine
1437  Will Shaver               =  +0.34      265  |   -0.13 1854 |   +0.47 1119 |   -0.92 1676 |  Samford
1438  Josiah Sanders            =  +0.34      351  |   +0.96  800 |   -0.63 2310 |   +6.25 1031 |  Colorado
1439  Kamari Jones              =  +0.34      144  |   -0.03 1729 |   +0.37 1227 |  -10.06 2526 |  LIU
1440  Yaroslav Nikonov          =  +0.34      335  |   +0.71  997 |   -0.38 2053 |   -2.33 1820 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Tahlan Pettway            =  +0.33      368  |   +1.14  675 |   -0.81 2483 |   +7.03  957 |  UNCW
1442  Matai Baptiste            =  +0.33      206  |   +1.18  649 |   -0.85 2524 |   +4.28 1212 |  Boston U.
1443  Ne'quan Brown             =  +0.33      255  |   +1.38  529 |   -1.05 2693 |   -1.02 1690 |  Green Bay
1444  Jackson Williams          =  +0.33      140  |   -0.11 1838 |   +0.44 1157 |  +10.80  638 |  Duquesne
1445  Romari Robinson           =  +0.33      130  |   +0.29 1397 |   +0.04 1620 |   -4.92 2043 |  Sacramento St.
1446  Ashley Sims, II           =  +0.32      351  |   -0.77 2432 |   +1.10  614 |   -9.81 2505 |  Southeastern La.
1447  Dominykas Pleta           =  +0.32      192  |   -0.27 1996 |   +0.60 1000 |  +12.32  538 |  Iowa St.
1448  DeMarco Johnson           =  +0.32      106  |   +0.14 1549 |   +0.18 1450 |   +5.79 1075 |  Marshall
1449  Jaden Daughtry            =  +0.32      279  |   +0.78  941 |   -0.46 2134 |   +5.30 1127 |  Stony Brook
1450  Billy Smith               =  +0.32      307  |   +1.11  692 |   -0.79 2464 |   +0.84 1524 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Jules Isebaert            =  +0.32      108  |   -0.58 2266 |   +0.90  754 |   -3.70 1941 |  UNI
1452  Chuck Love III            =  +0.32      191  |   +0.04 1639 |   +0.28 1344 |   -5.19 2070 |  Austin Peay
1453  Adam Harakow              =  +0.31      258  |   -0.15 1875 |   +0.47 1132 |   +3.43 1285 |  Western Mich.
1454  Mikehi Williams           =  +0.31      208  |   +0.64 1068 |   -0.32 1980 |   +2.42 1373 |  Cornell
1455  Elhadji Diallo            =  +0.31      156  |   -1.43 2917 |   +1.74  224 |   -0.64 1659 |  UMass Lowell
1456  Rashund Washington Jr     =  +0.31      333  |   +0.34 1331 |   -0.03 1692 |   +6.50 1001 |  UIC
1457  Caleb Steger              =  +0.31      117  |   +0.64 1062 |   -0.33 1994 |  +11.28  600 |  Texas St.
1458  Lazar Milosevic           =  +0.30      267  |   +1.84  322 |   -1.54 2990 |   -0.56 1652 |  Longwood
1459  Sebastian Mack            =  +0.30      302  |   +0.41 1279 |   -0.10 1771 |   -0.28 1629 |  UNLV
1460  Rickey Ballard            =  +0.30      392  |   +0.29 1393 |   +0.01 1650 |   -2.20 1805 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Brendan Coyle             =  +0.30      429  |   +0.25 1429 |   +0.05 1609 |   +3.69 1262 |  Siena
1462  Isaac Davis               =  +0.30      236  |   +0.29 1394 |   +0.01 1652 |   -0.16 1616 |  Utah Valley
1463  Christopher Kirkpatrick   =  +0.30      319  |   +0.75  971 |   -0.45 2131 |   +0.39 1572 |  Princeton
1464  Stevie Elam               =  +0.29      290  |   +0.34 1337 |   -0.04 1703 |   +4.38 1204 |  Miami (OH)
1465  Cameron Hiatt             =  +0.29      253  |   +0.79  928 |   -0.50 2170 |   -1.13 1698 |  Dartmouth
1466  Jayden Pretty             =  +0.29      111  |   -0.00 1691 |   +0.29 1318 |   +0.76 1532 |  South Carolina St.
1467  Ylan Esso Essis           =  +0.29      293  |   -0.02 1715 |   +0.31 1300 |   +4.38 1202 |  UC Davis
1468  Caleb Smith               =  +0.29      131  |   -0.08 1790 |   +0.37 1225 |   +2.48 1368 |  CSUN
1469  Luke Skaljac              =  +0.29      308  |   +1.01  765 |   -0.72 2394 |   +4.61 1183 |  Miami (OH)
1470  Connor Dubsky             =  +0.29      265  |   +1.43  507 |   -1.14 2754 |   -5.28 2078 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Amir Taylor               =  +0.29      250  |   +0.17 1507 |   +0.11 1530 |   +3.67 1265 |  Kennesaw St.
1472  Kylan Howze               =  +0.29      234  |   -0.20 1927 |   +0.49 1106 |   +5.59 1097 |  Old Dominion
1473  Bradyn Hubbard            =  +0.29      264  |   +1.25  611 |   -0.96 2615 |   -5.41 2094 |  Little Rock
1474  Terrance Ford Jr.         =  +0.29      134  |   -0.41 2133 |   +0.70  914 |   +0.32 1578 |  UNLV
1475  Filip Borovicanin         =  +0.28      387  |   -0.31 2034 |   +0.60 1003 |   +6.92  966 |  Xavier
1476  Christian Doerr           =  +0.28      246  |   -0.58 2263 |   +0.86  779 |   +4.22 1218 |  Towson
1477  Jaen Chatman              =  +0.28       99  |   +0.44 1245 |   -0.16 1815 |  +10.49  668 |  Rhode Island
1478  Camden Heide              =  +0.28      313  |   +1.05  726 |   -0.77 2455 |   +8.82  804 |  South Carolina
1479  Bradley Floyd             =  +0.28      259  |   -0.74 2396 |   +1.02  659 |   -3.25 1883 |  Austin Peay
1480  Treyson Anderson          =  +0.28      238  |   +0.02 1657 |   +0.26 1372 |   +5.31 1126 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Aleksa Dimitrijevic       =  +0.27      113  |   +0.16 1516 |   +0.10 1552 |   +8.54  826 |  Tulsa
1482  Preston Turner            =  +0.27      139  |   -1.12 2710 |   +1.39  416 |   -1.49 1727 |  UTSA
1483  Davian Williams           =  +0.26      226  |   +0.01 1671 |   +0.25 1383 |  -18.08 3010 |  Prairie View
1484  Eli Wilborn               =  +0.26      194  |   -1.40 2896 |   +1.66  262 |   -1.87 1768 |  Merrimack
1485  MAJOR.FREEMAN             =  +0.26      136  |   -0.57 2262 |   +0.83  803 |  -13.25 2756 |  Texas Southern
1486  Matt Dann                 =  +0.25      138  |   -0.19 1914 |   +0.45 1154 |   -3.10 1876 |  Sam Houston
1487  Iliam Fevry               =  +0.25      218  |   +0.93  828 |   -0.68 2367 |   +0.98 1508 |  South Dakota
1488  Terry McMorris            =  +0.25      237  |   -0.68 2349 |   +0.93  728 |   +2.03 1411 |  San Diego
1489  Benicio Leons             =  +0.25      235  |   +0.05 1630 |   +0.20 1429 |   -7.15 2245 |  Stonehill
1490  Julius Halaifonua         =  +0.25      280  |   +0.68 1018 |   -0.43 2113 |  +11.13  614 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Jayden Ndjigue            =  +0.25      132  |   -0.62 2299 |   +0.87  773 |   -0.96 1682 |  Massachusetts
1492  Lenny Anigbata            =  +0.25      321  |   +0.44 1240 |   -0.19 1850 |   +2.38 1380 |  Chattanooga
1493  DJ Sandi                  =  +0.25      150  |   -0.79 2450 |   +1.04  647 |   -1.36 1713 |  American
1494  Tucker Anderson           =  +0.25      195  |   +0.31 1372 |   -0.06 1725 |   -3.25 1882 |  Central Ark.
1495  Dennis Parker, Jr.        =  +0.24      124  |   +0.78  935 |   -0.54 2213 |   +7.85  892 |  Kansas
1496  Jaeden Roberts            =  +0.24      247  |   +0.41 1275 |   -0.17 1824 |   -6.28 2173 |  Western Caro.
1497  Erich Harding             =  +0.24      181  |   -1.62 2996 |   +1.86  186 |   +2.69 1346 |  Marshall
1498  Makhi Leach               =  +0.24      333  |   +1.54  454 |   -1.30 2869 |   +1.20 1479 |  Bowling Green
1499  Landon Clark              =  +0.24      294  |   +0.17 1506 |   +0.06 1593 |   -0.22 1622 |  Princeton
1500  Jelani Hamilton           =  +0.24      298  |   +1.17  654 |   -0.93 2592 |   -2.28 1815 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Bryce Cofield             =  +0.24      315  |   -0.37 2096 |   +0.61  982 |   +2.18 1391 |  CSU Bakersfield
1502  Kaden Tate                =  +0.23      173  |   -1.48 2940 |   +1.71  245 |   -6.20 2164 |  North Dakota St.
1503  Kaseem Watson             =  +0.23      330  |   +0.01 1677 |   +0.23 1403 |   +0.58 1553 |  East Carolina
1504  Jason Fontenet II         =  +0.23      331  |   +0.23 1451 |   +0.00 1662 |   +9.05  781 |  Rhode Island
1505  Nathan Kirk               =  +0.23      214  |   +0.65 1060 |   -0.41 2092 |   -0.38 1637 |  Iona
1506  Mason Jones               =  +0.23      284  |   -1.52 2956 |   +1.75  221 |   -5.96 2139 |  Ball St.
1507  Pace Prosser              =  +0.23      538  |   +1.26  602 |   -1.03 2672 |   +3.47 1284 |  Siena
1508  Oskar Stumer              =  +0.23      339  |   +0.68 1025 |   -0.45 2123 |   -3.68 1940 |  Denver
1509  Jalen Vazquez             =  +0.23      274  |   +0.76  964 |   -0.52 2198 |   -1.92 1775 |  Lehigh
1510  BRAXTON.STACKER           =  +0.23      113  |   +0.07 1612 |   +0.16 1478 |   -9.16 2438 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Victor Valdes             =  +0.23      333  |   -0.01 1706 |   +0.24 1390 |   +2.00 1416 |  Georgia Tech
1512  Jhett Carter              =  +0.23      243  |   +0.74  980 |   -0.51 2186 |   -1.86 1767 |  Wofford
1513  Kyrone Alexander          =  +0.23      404  |   +0.02 1665 |   +0.21 1416 |   +3.72 1259 |  Boston U.
1514  Dylan Bordon              =  +0.22      449  |   -0.79 2449 |   +1.01  667 |   +1.16 1482 |  San Francisco
1515  Luca Ace-Nasteski         =  +0.22      159  |   -0.62 2304 |   +0.85  792 |   -7.54 2292 |  Harvard
1516  Ben Shtolzberg            =  +0.22      188  |   +0.37 1313 |   -0.15 1803 |  +14.62  410 |  Murray St.
1517  Issac Williamson          =  +0.22      222  |   -1.34 2849 |   +1.56  329 |   -0.36 1632 |  UNLV
1518  Owen Verna                =  +0.22       99  |   -0.04 1740 |   +0.26 1377 |   +9.68  738 |  Saint Joseph's
1519  Timoty van der Knaap      =  +0.22      219  |   -0.92 2557 |   +1.14  575 |   -2.80 1852 |  Bradley
1520  Eric Parnell              =  +0.22      123  |   +0.68 1019 |   -0.47 2141 |   +3.37 1291 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Julian Greer              =  +0.22      113  |   -0.04 1749 |   +0.26 1376 |  -19.32 3050 |  Southern U.
1522  Zach Clemence             =  +0.21      234  |   +0.08 1602 |   +0.14 1501 |   +9.48  751 |  Texas A&M
1523  Tiernan Stynes            =  +0.21      277  |   +1.39  525 |   -1.18 2782 |   +2.66 1349 |  Cal St. Fullerton
1524  Isaiah Abraham            =  +0.21      303  |   +0.09 1596 |   +0.13 1515 |   +1.93 1425 |  Kansas St.
1525  Christian Alston          =  +0.21      185  |   +1.21  632 |   -1.00 2652 |   +0.75 1535 |  Tennessee St.
1526  Jaylen Harrell            =  +0.21      366  |   +0.87  869 |   -0.66 2347 |   -3.36 1898 |  Washington St.
1527  Josh Ward                 =  +0.21      344  |   +0.57 1125 |   -0.36 2026 |   +1.48 1461 |  Cal St. Fullerton
1528  Jazz Gardner              =  +0.21      152  |   -0.95 2573 |   +1.16  562 |   +6.33 1024 |  Saint Mary's (CA)
1529  Jackson Hicke             =  +0.21      406  |   -0.27 1994 |   +0.48 1115 |   -0.37 1633 |  Princeton
1530  K.J. Windham              =  +0.20      292  |   +0.20 1480 |   +0.00 1660 |   +5.99 1059 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Antonio Dorn              =  +0.20      116  |   +0.39 1292 |   -0.19 1849 |   +8.85  803 |  Wake Forest
1532  Emmanuel Stephen          =  +0.20      118  |   +0.76  960 |   -0.56 2236 |   +1.86 1431 |  CSUN
1533  Eren Banks                =  +0.20      179  |   +0.35 1322 |   -0.16 1813 |   +0.00 1605 |  App State
1534  Oliver Junker             =  +0.20      136  |   +0.08 1599 |   +0.11 1531 |   -4.10 1979 |  North Dakota St.
1535  Jasai Miles               =  +0.20      406  |   -0.50 2201 |   +0.70  913 |   +0.57 1554 |  LMU (CA)
1536  Elias Obenyah             =  +0.19      169  |   -0.41 2132 |   +0.61  986 |   +5.44 1113 |  Stanford
1537  Noah Lewis                =  +0.19      195  |   +0.15 1535 |   +0.04 1613 |   +6.69  981 |  Wright St.
1538  Ricky Liburd              =  +0.19      240  |   +0.31 1367 |   -0.13 1788 |   +5.57 1100 |  Michigan
1539  Isaiah Wilks              =  +0.19      179  |   -0.20 1921 |   +0.38 1209 |   -8.52 2384 |  Louisiana
1540  Bryce Quinet              =  +0.18      402  |   +0.68 1029 |   -0.49 2165 |   -0.15 1614 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Javon Perry               =  +0.18      120  |   -0.24 1964 |   +0.42 1178 |   +9.35  760 |  Rhode Island
1542  Isaiah Mbeng              =  +0.18      228  |   -0.35 2073 |   +0.53 1058 |   -3.25 1885 |  Elon
1543  Elijah Garner             =  +0.18      201  |   +0.77  943 |   -0.59 2271 |   -9.35 2461 |  Idaho St.
1544  Andrew Hilman             =  +0.18      341  |   +0.01 1673 |   +0.17 1471 |   +0.61 1545 |  San Francisco
1545  Reid Ducharme             =  +0.18      397  |   +1.23  620 |   -1.05 2697 |   +3.42 1286 |  Siena
1546  Federico Grani            =  +0.18      128  |   -0.13 1860 |   +0.31 1293 |   +8.49  830 |  New Mexico
1547  Josh Reed                 =  +0.18      359  |   +0.05 1631 |   +0.13 1518 |   +4.37 1205 |  Penn St.
1548  Curtis Williams Jr.       =  +0.17      299  |   -0.46 2167 |   +0.63  963 |  +10.17  692 |  High Point
1549  Cameron Elwer             =  +0.17      290  |   +0.84  889 |   -0.67 2362 |   +6.49 1002 |  Furman
1550  Ethan Taylor              =  +0.17      158  |   +0.82  907 |   -0.65 2342 |  +10.67  653 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Jaden Tengan              =  +0.16      334  |   +1.62  408 |   -1.46 2956 |   -6.50 2191 |  Long Beach St.
1552  Ryan Blount               =  +0.16      279  |   -0.02 1714 |   +0.18 1455 |   +0.60 1547 |  Tulane
1553  Cal Liston                =  +0.16      118  |   +0.36 1321 |   -0.19 1852 |   -0.19 1618 |  VMI
1554  Wyatt DeGraaf             =  +0.16      114  |   +0.05 1629 |   +0.11 1540 |   +0.66 1540 |  Brown
1555  Quentin Duncan            =  +0.16      196  |   -0.59 2274 |   +0.75  865 |   -6.92 2226 |  NJIT
1556  Jaiun Simon               =  +0.16      142  |   -0.11 1835 |   +0.27 1351 |   +7.10  956 |  Dayton
1557  Chandler Jackson          =  +0.16      318  |   +1.02  751 |   -0.86 2534 |  -11.82 2664 |  Milwaukee
1558  Isaiah Watts              =  +0.16      260  |   -0.11 1824 |   +0.27 1356 |   -3.65 1935 |  UTSA
1559  Daniel Ogunyemi           =  +0.16      268  |   +0.41 1274 |   -0.25 1904 |   -5.15 2066 |  Yale
1560  Dean Shepherd             =  +0.16      149  |   -0.06 1772 |   +0.22 1408 |   +0.83 1527 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Dominic Pangonis          =  +0.16      185  |   +0.39 1298 |   -0.23 1882 |   +6.48 1003 |  Wright St.
1562  BB.WASHINGTON             =  +0.16      193  |   +0.02 1663 |   +0.14 1496 |   +2.93 1323 |  FGCU
1563  Martin Minarovjech        =  +0.15      103  |   -0.22 1950 |   +0.38 1214 |   +2.86 1328 |  Lamar University
1564  Isaiah Malone             =  +0.15      161  |   +0.64 1067 |   -0.48 2155 |   +3.09 1309 |  UCF
1565  Evan Ashe                 =  +0.15      187  |   -0.12 1846 |   +0.27 1353 |   -3.18 1879 |  Binghamton
1566  Jason Asemota             =  +0.15      110  |   -0.15 1871 |   +0.30 1313 |   +6.80  971 |  UCF
1567  Darius Washington III     =  +0.15      322  |   +0.32 1358 |   -0.17 1827 |   -3.31 1891 |  Coastal Carolina
1568  Marvin McGhee IV          =  +0.15      196  |   +0.72  991 |   -0.57 2248 |   +8.09  857 |  UC Santa Barbara
1569  Belal Sohaib              =  +0.15      100  |   -1.06 2655 |   +1.21  521 |   -1.93 1776 |  SIUE
1570  Elijah Parker             =  +0.15      198  |   +0.09 1594 |   +0.06 1597 |   -5.68 2122 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Heri Bukinga              =  +0.15      126  |   -1.16 2744 |   +1.30  469 |   -7.98 2342 |  Omaha
1572  RJ.YOUNG                  =  +0.14      122  |   -0.67 2345 |   +0.81  817 |   -3.63 1932 |  Central Ark.
1573  Josh Irving               =  +0.14      177  |   -0.71 2377 |   +0.85  787 |  +13.77  454 |  Texas A&M
1574  Tyler Lundblade           =  +0.14      226  |   -0.59 2281 |   +0.73  883 |   +8.14  853 |  Tennessee
1575  Douglas Langford          =  +0.13      222  |   +0.18 1497 |   -0.05 1710 |   +5.71 1082 |  Columbia
1576  Jasiah Jervis             =  +0.13      314  |   -0.55 2246 |   +0.69  925 |  +11.20  605 |  Michigan St.
1577  Josh Ahayere              =  +0.13      337  |   +0.40 1281 |   -0.27 1927 |   -3.06 1870 |  Colgate
1578  Tyrin Jones               =  +0.13      357  |   +0.88  861 |   -0.75 2423 |   -1.22 1704 |  UNLV
1579  Brady MacAdams            =  +0.13      108  |   -0.49 2189 |   +0.62  977 |   -1.54 1738 |  Marist
1580  Obinna Ekezie Jr.         =  +0.13      181  |   -0.16 1885 |   +0.29 1323 |   +4.77 1166 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Zion Ibekwe               =  +0.13      104  |   +0.52 1161 |   -0.39 2069 |   -2.72 1844 |  Hampton
1582  Drew Fuquay               =  +0.12      193  |   -1.05 2648 |   +1.17  552 |   -3.14 1878 |  Coastal Carolina
1583  Abijah Franklin           =  +0.12      295  |   +0.75  969 |   -0.63 2311 |   +5.92 1062 |  Furman
1584  Elijah Hulsewe            =  +0.12      111  |   +0.42 1266 |   -0.30 1952 |   +5.92 1064 |  UCF
1585  Bradey Henige             =  +0.12      290  |   +0.96  804 |   -0.84 2508 |   +0.06 1593 |  Fresno St.
1586  Diing Maiwen              =  +0.12      165  |   -0.56 2249 |   +0.68  930 |   -8.37 2368 |  FDU
1587  Bryson Wilson             =  +0.12      133  |   -0.40 2122 |   +0.52 1077 |   -4.81 2032 |  Saint Peter's
1588  Evan Haywood              =  +0.12      365  |   +0.86  874 |   -0.74 2419 |   +4.97 1151 |  Pepperdine
1589  Tristan Thompson          =  +0.12      347  |   -0.62 2301 |   +0.74  877 |   -3.07 1871 |  Coastal Carolina
1590  TJ Power                  =  +0.12      438  |   +0.08 1604 |   +0.04 1619 |   +2.75 1341 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Sean Jones                =  +0.11      408  |   +0.29 1392 |   -0.18 1838 |   -1.45 1720 |  Toledo
1592  Mohamed Sankhe            =  +0.11      160  |   -0.53 2229 |   +0.64  953 |   -3.00 1866 |  Washington St.
1593  Phat Phat Brooks          =  +0.11      345  |   +0.79  922 |   -0.69 2377 |   -8.07 2354 |  Central Mich.
1594  MJ Thomas                 =  +0.11      186  |   +0.27 1408 |   -0.16 1820 |   -0.10 1609 |  UNLV
1595  Abdou Toure               =  +0.11      169  |   +0.36 1316 |   -0.26 1908 |  +12.68  520 |  Arkansas
1596  Isaiah Howard             =  +0.10      382  |   -0.00 1689 |   +0.10 1548 |   -4.10 1978 |  Grambling
1597  Ayden Johnson             =  +0.10      353  |   +0.33 1351 |   -0.22 1878 |   -3.55 1922 |  Merrimack
1598  Luke Jack                 =  +0.10      164  |   -0.49 2192 |   +0.59 1006 |   -6.20 2163 |  Lipscomb
1599  Terron Garrett            =  +0.10      302  |   +0.39 1288 |   -0.30 1951 |   +4.70 1174 |  Valparaiso
1600  Justin Moore              =  +0.10      322  |   -0.11 1825 |   +0.21 1420 |   -6.76 2214 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Ashton Simmons            =  +0.10      122  |   +0.77  945 |   -0.68 2366 |   +2.93 1322 |  SFA
1602  Drae Vasser               =  +0.09      186  |   +0.45 1227 |   -0.35 2020 |   -2.80 1851 |  Eastern Ky.
1603  Grant Best                =  +0.09      385  |   -0.08 1795 |   +0.18 1460 |   +2.10 1402 |  Air Force
1604  Victory Onuetu            =  +0.09      125  |   -1.44 2921 |   +1.53  341 |   +4.92 1160 |  Wisconsin
1605  Ose Okojie                =  +0.09      179  |   -0.53 2222 |   +0.62  973 |   +1.73 1441 |  Howard
1606  Dillon Tingler            =  +0.09      206  |   -0.68 2352 |   +0.77  848 |   -2.13 1799 |  Drexel
1607  Darius Bivins             =  +0.09      360  |   +0.42 1257 |   -0.33 1992 |   +5.67 1088 |  Saint Mary's (CA)
1608  Chris Mubiru              =  +0.09      320  |   +1.32  574 |   -1.23 2821 |   +3.83 1253 |  Houston Christian
1609  Elijah Saunders           =  +0.09      173  |   +0.77  946 |   -0.68 2375 |   +2.52 1365 |  Providence
1610  Tylon Chatman             =  +0.09      242  |   -0.92 2559 |   +1.01  669 |   -5.08 2061 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Carlos Varela             =  +0.09      252  |   -1.31 2837 |   +1.39  412 |   -7.15 2246 |  UMBC
1612  Cooper Noard              =  +0.08      363  |   +1.03  749 |   -0.94 2602 |   -1.51 1731 |  Samford
1613  Jacoby Hill               =  +0.08      280  |   -0.42 2135 |   +0.50 1096 |   +4.58 1187 |  Kennesaw St.
1614  Lamar Washington          =  +0.08      120  |   -1.28 2821 |   +1.36  429 |   +2.05 1407 |  Boise St.
1615  Colt Langdon              =  +0.08      149  |   +0.29 1391 |   -0.21 1869 |   +3.24 1299 |  Marshall
1616  Fynn Schott               =  +0.08      158  |   +0.99  773 |   -0.91 2576 |   +0.70 1538 |  Utah
1617  Ramel Bethea              =  +0.07       99  |   -0.61 2293 |   +0.68  926 |   -7.71 2313 |  The Citadel
1618  Sammie Yeanay             =  +0.07      272  |   -0.28 2005 |   +0.35 1244 |   +9.77  730 |  California
1619  LaDricus Pittman          =  +0.07      339  |   +0.43 1253 |   -0.36 2025 |   -2.36 1823 |  Drexel
1620  Austin Williford          =  +0.07      263  |   -1.04 2643 |   +1.12  600 |   +8.67  815 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Aliou Maiga               =  +0.07      122  |   +0.26 1426 |   -0.19 1847 |   +7.48  925 |  Arkansas St.
1622  Rashawn Tibby             =  +0.07      105  |   -0.06 1765 |   +0.13 1517 |   -4.93 2045 |  Central Conn. St.
1623  Ruey Ruey                 =  +0.07      301  |   +0.44 1248 |   -0.37 2040 |   -1.94 1778 |  Niagara
1624  Brandon Ivery             =  +0.07      124  |   -0.44 2152 |   +0.50 1088 |   -1.63 1749 |  N.C. A&T
1625  Dalton Scantlebury        =  +0.06      152  |   +0.03 1653 |   +0.03 1630 |   +2.58 1359 |  Penn
1626  Colton Watson             =  +0.06      118  |   -0.76 2416 |   +0.81  818 |   -4.41 2007 |  Lehigh
1627  Jake West                 =  +0.05      372  |   +0.81  913 |   -0.76 2443 |   -3.65 1936 |  Northwestern
1628  Connor Teasley            =  +0.05      108  |   -0.14 1863 |   +0.19 1442 |  -12.51 2707 |  Bethune-Cookman
1629  Alonzo Dodd               =  +0.05      310  |   +0.85  881 |   -0.80 2477 |   -7.93 2334 |  East Texas A&M
1630  Owen Mackay               =  +0.05      358  |   -0.04 1752 |   +0.09 1564 |   -6.59 2200 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Bryce Ruglass Dortch      =  +0.05      152  |   -0.14 1866 |   +0.19 1440 |   +8.32  837 |  Notre Dame
1632  Abou Magassa              =  +0.05      168  |   +0.85  885 |   -0.80 2474 |   -6.19 2161 |  UNC Asheville
1633  Jacob McFarland           =  +0.05      126  |   +0.03 1655 |   +0.02 1640 |   +2.91 1325 |  Pacific
1634  Ryan Burbach              =  +0.05      169  |   -0.31 2028 |   +0.35 1242 |   +1.56 1453 |  Cornell
1635  Nes Emeneke               =  +0.04      173  |   -0.24 1968 |   +0.29 1326 |   +1.98 1421 |  UC Irvine
1636  Taye Moore                =  +0.04      205  |   -0.71 2375 |   +0.75  859 |   -7.61 2299 |  Western Ill.
1637  Izaiah Pasha              =  +0.04      241  |   -0.16 1882 |   +0.20 1426 |   +6.13 1040 |  Duquesne
1638  Dwayne Pierce             =  +0.04      351  |   +0.47 1202 |   -0.43 2110 |   -5.16 2068 |  Grambling
1639  Michelangelo Oberti       =  +0.04      286  |   +1.33  561 |   -1.29 2864 |   +2.98 1318 |  Boston U.
1640  Tyler Behrend             =  +0.04      195  |   +0.16 1523 |   -0.12 1783 |   +8.50  828 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Adrame Diongue            =  +0.04      143  |   -1.05 2644 |   +1.08  620 |   -5.35 2087 |  New Mexico St.
1642  Spencer Ahrens            =  +0.04      410  |   +1.09  706 |   -1.05 2691 |   +5.51 1106 |  Boise St.
1643  Jeremy Lorenz             =  +0.03      384  |   +0.58 1106 |   -0.55 2225 |   +2.34 1382 |  St. Thomas (MN)
1644  Michael Madueme           =  +0.03      174  |   -1.48 2935 |   +1.50  355 |   +4.17 1224 |  Columbia
1645  Trap Johnson              =  +0.03      293  |   -0.60 2289 |   +0.63  968 |   -1.55 1740 |  VMI
1646  Jordan Ellerbee           =  +0.03      230  |   -0.38 2099 |   +0.40 1194 |   +5.76 1076 |  Butler
1647  Mike Price                =  +0.03      317  |   +0.44 1246 |   -0.41 2085 |  -11.11 2608 |  Chicago St.
1648  Danny Delgardo III        =  +0.03      322  |   +0.07 1607 |   -0.05 1712 |   -1.63 1748 |  N.C. A&T
1649  Parker Seithel            =  +0.02      171  |   +0.13 1558 |   -0.11 1775 |   -7.02 2234 |  Lindenwood
1650  Anthony Smith lll         =  +0.01      334  |   +2.53  123 |   -2.52 3229 |   -7.23 2255 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Aidan Rice                =  +0.01      284  |   +0.23 1449 |   -0.22 1876 |   -5.53 2105 |  UC Riverside
1652  Dallas Washington         =  +0.01      208  |   -0.27 1995 |   +0.29 1331 |   -6.27 2172 |  UC Riverside
1653  Lucas Lueth               =  +0.01      365  |   +0.50 1176 |   -0.49 2160 |   +2.23 1389 |  Penn
1654  AJ Abrams                 =  +0.01      266  |   -0.68 2348 |   +0.69  921 |  -20.47 3083 |  Mississippi Val.
1655  Aiden Derkack             =  +0.01      397  |   -0.53 2223 |   +0.54 1056 |   +4.48 1198 |  Dayton
1656  Carter Bjerke             =  +0.01      388  |   +0.33 1343 |   -0.32 1984 |   +2.82 1332 |  St. Thomas (MN)
1657  Eternity Eguagie          =  +0.00      257  |   +1.00  771 |   -0.99 2644 |   +2.41 1376 |  Rice
1658  Kareem Thomas             =  +0.00      129  |   -1.50 2949 |   +1.50  366 |   +9.93  717 |  Seton Hall
1659  Shaun Wysocki             =  -0.00      423  |   +0.83  896 |   -0.84 2510 |   -4.15 1983 |  Denver
1660  Ty'Reek Coleman           =  -0.00      183  |   +0.07 1609 |   -0.08 1740 |  +10.70  651 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Isaac Dye                 =  -0.00      298  |   +1.23  621 |   -1.23 2824 |   -2.26 1812 |  Abilene Christian
1662  Madison Durr              =  -0.01      314  |   -0.52 2220 |   +0.52 1075 |   -9.80 2504 |  Monmouth
1663  Ethan Simmon              =  -0.01      229  |   -1.03 2632 |   +1.02  658 |   +4.90 1162 |  Stony Brook
1664  Evan Mahaffey             =  -0.01      271  |   -0.49 2190 |   +0.48 1111 |   +6.51  999 |  Akron
1665  McCaden Adams             =  -0.01      353  |   +0.98  784 |   -0.99 2637 |   -5.91 2138 |  Long Beach St.
1666  Christian Green           =  -0.01      233  |   -0.55 2238 |   +0.53 1057 |   +0.32 1577 |  SFA
1667  Trent Middleton Jr.       =  -0.01      216  |   -0.03 1730 |   +0.02 1644 |   -5.39 2093 |  Louisiana
1668  Paul Jones III            =  -0.02      272  |   -0.38 2104 |   +0.37 1226 |   +4.93 1159 |  James Madison
1669  Jotham Nweke              =  -0.02      138  |   +0.06 1623 |   -0.08 1739 |   +4.24 1216 |  Old Dominion
1670  Zack Davidson             =  -0.02      234  |   -0.00 1687 |   -0.02 1677 |   +4.13 1227 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Ethan Croley              =  -0.02      292  |   +0.90  851 |   -0.92 2577 |   -3.70 1943 |  Jacksonville St.
1672  Alon Michaeli             =  -0.02      146  |   -0.55 2241 |   +0.53 1065 |   +5.70 1083 |  Saint Louis
1673  Zsombor Maronka           =  -0.02      120  |   +0.99  772 |   -1.02 2666 |  +10.99  623 |  St. John's (NY)
1674  Kayden Allen              =  -0.02      167  |   +0.32 1356 |   -0.34 2007 |   +1.57 1451 |  Georgia Tech
1675  JoJo Wallace              =  -0.02      219  |   +0.24 1442 |   -0.27 1923 |   -2.66 1840 |  Sacred Heart
1676  Jean Lafleur              =  -0.02      110  |   -0.41 2128 |   +0.39 1207 |  -17.81 2997 |  ULM
1677  RJ Greer                  =  -0.02      153  |   +0.75  966 |   -0.78 2456 |   -3.50 1918 |  UNC Greensboro
1678  Liam McChesney            =  -0.02      242  |   +0.66 1044 |   -0.69 2379 |   -3.46 1914 |  Manhattan
1679  Tristan Hankins           =  -0.02      365  |   +0.53 1149 |   -0.55 2231 |   -3.86 1955 |  UT Arlington
1680  RJ Smith                  =  -0.03      235  |   -1.15 2738 |   +1.13  585 |   +8.03  867 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Alexander Leeth           =  -0.03      180  |   -0.59 2275 |   +0.56 1033 |   +0.97 1510 |  Rice
1682  Fabian Flores             =  -0.03      208  |   -1.04 2637 |   +1.01  670 |   +8.24  843 |  DePaul
1683  Justin Bolis              =  -0.03      276  |   +0.19 1485 |   -0.22 1879 |   -8.06 2353 |  Omaha
1684  Gasper Skorjanc           =  -0.03      247  |   -1.68 3023 |   +1.65  273 |   -8.87 2417 |  East Texas A&M
1685  BJ Omot                   =  -0.03      180  |   -0.34 2058 |   +0.31 1302 |   -3.80 1950 |  CSUN
1686  Dayton Forsythe           =  -0.03      165  |   +0.31 1369 |   -0.34 2005 |   +6.54  996 |  Oklahoma
1687  Jefferson McLamb          =  -0.03      236  |   -0.19 1911 |   +0.16 1481 |   -4.42 2009 |  Charleston So.
1688  Aleix Sempere             =  -0.03      244  |   +0.25 1436 |   -0.28 1941 |   -8.87 2416 |  West Ga.
1689  Brycen Blaine             =  -0.03      390  |   -0.80 2456 |   +0.77  853 |   -0.41 1640 |  East Carolina
1690  Ryan Zan                  =  -0.04      391  |   -0.19 1910 |   +0.15 1483 |   -2.15 1800 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Courtland Muldrew         =  -0.04      114  |   -0.30 2026 |   +0.27 1360 |  +10.09  701 |  Georgia Tech
1692  Ryan Hunt                 =  -0.04      137  |   +0.35 1324 |   -0.39 2068 |  +10.25  682 |  TCU
1693  Matt Mayock               =  -0.04      343  |   +0.76  961 |   -0.80 2470 |   -1.40 1714 |  American
1694  Luka Skoric               =  -0.04      171  |   -0.83 2485 |   +0.79  835 |   +7.70  903 |  San Diego St.
1695  Landon Williams           =  -0.04      243  |   +0.55 1143 |   -0.59 2267 |   -1.75 1758 |  Dartmouth
1696  Jaren Curtis              =  -0.04      142  |   +0.65 1054 |   -0.69 2389 |  -10.55 2562 |  Wagner
1697  Bryson Cokley             =  -0.04      298  |   +1.00  768 |   -1.04 2683 |   -4.29 1994 |  Elon
1698  Louis OKeefe              =  -0.04      171  |   -0.93 2561 |   +0.89  763 |   -0.26 1625 |  Princeton
1699  Jason Singleton           =  -0.04      261  |   -0.11 1827 |   +0.07 1590 |   -7.71 2311 |  Harvard
1700  Tan Yildizoglu            =  -0.04      303  |   -0.57 2260 |   +0.53 1061 |   +3.30 1295 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  David Thomas              =  -0.04      414  |   +0.78  937 |   -0.82 2494 |   +0.18 1585 |  Georgia St.
1702  Justin Johnson            =  -0.05      293  |   -0.89 2536 |   +0.85  790 |  -10.52 2557 |  LIU
1703  Cole Crissman             =  -0.05      105  |   -0.63 2307 |   +0.58 1011 |   -3.02 1868 |  Ga. Southern
1704  Krisnan-Cole Ioane        =  -0.05      249  |   -0.59 2284 |   +0.55 1046 |  -11.11 2609 |  UIW
1705  Beckett Currie            =  -0.05      368  |   +0.37 1312 |   -0.42 2095 |   -4.89 2040 |  Lafayette
1706  AJ Rodriguez              =  -0.05      191  |   -0.75 2411 |   +0.70  911 |  -14.22 2822 |  Wagner
1707  Emondrek Erkins-Ford      =  -0.05      215  |   -0.16 1879 |   +0.11 1543 |   +1.22 1477 |  Western Ky.
1708  Ethan Lin                 =  -0.05      211  |   +1.23  617 |   -1.29 2859 |   +2.06 1405 |  Penn
1709  Oliver Kullamäe           =  -0.05      186  |   +0.18 1505 |   -0.23 1889 |   +4.69 1175 |  San Jose St.
1710  Kaleb Popotte             =  -0.06      127  |   -1.17 2746 |   +1.11  604 |  -13.94 2798 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Baboucarr Njie            =  -0.06      167  |   +0.11 1572 |   -0.17 1825 |   +1.11 1487 |  Temple
1712  Alex Atkinson             =  -0.06      165  |   -1.60 2992 |   +1.54  335 |   +2.16 1393 |  Towson
1713  Frederik Jellum           =  -0.06      104  |   +0.76  955 |   -0.82 2497 |   +4.67 1177 |  Duquesne
1714  Peyton Smith              =  -0.06      261  |   -0.34 2062 |   +0.29 1333 |   +0.47 1567 |  Fairfield
1715  Ayuba Bryant Jr.          =  -0.06      331  |   -0.66 2335 |   +0.61  989 |   -4.55 2019 |  North Florida
1716  Malik Ferguson            =  -0.06      221  |   -0.52 2217 |   +0.46 1141 |  -18.12 3012 |  Southern U.
1717  Trevor Polite             =  -0.06      147  |   +1.78  338 |   -1.84 3109 |   -2.20 1804 |  NIU
1718  Linus Holmstrom           =  -0.06      281  |   +0.07 1606 |   -0.14 1794 |   -4.95 2048 |  Youngstown St.
1719  Krystian Lewis            =  -0.06      458  |   +0.23 1452 |   -0.29 1950 |   +1.25 1475 |  Tulane
1720  Felipe Minzer             =  -0.06      283  |   -1.26 2807 |   +1.20  532 |   -7.22 2254 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Isak Homelius             =  -0.06      217  |   +0.53 1155 |   -0.59 2268 |   -7.70 2310 |  Eastern Wash.
1722  Marcis Ponder             =  -0.06      277  |   +0.16 1520 |   -0.23 1883 |   +7.99  871 |  Florida St.
1723  Isaiah Williams           =  -0.07      162  |   +0.03 1652 |   -0.10 1762 |   +4.06 1234 |  Wright St.
1724  Jacob Zhu                 =  -0.07      215  |   +0.49 1188 |   -0.55 2230 |   -6.15 2155 |  Western Caro.
1725  Kyle Waltz                =  -0.07      224  |   +0.03 1648 |   -0.10 1769 |   +3.68 1263 |  Miami (OH)
1726  Diego Garavaglia          =  -0.07      108  |   +0.86  872 |   -0.93 2591 |   +9.97  710 |  Rutgers
1727  Chris Uwayo Jr            =  -0.07      175  |   -0.81 2464 |   +0.74  881 |   -1.14 1701 |  UTRGV
1728  Mason Lee                 =  -0.07      304  |   +0.32 1363 |   -0.39 2065 |   -1.46 1721 |  North Florida
1729  Cameron Jackson           =  -0.07      221  |   +0.46 1208 |   -0.54 2215 |   -4.35 1998 |  Radford
1730  Peyton White              =  -0.07      247  |   +0.22 1469 |   -0.29 1946 |   +6.48 1005 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Bryson Bahl               =  -0.08      101  |   -0.09 1808 |   +0.01 1646 |   +0.27 1580 |  Drake
1732  Jase Butler               =  -0.08      445  |   +1.59  426 |   -1.67 3052 |   +0.98 1507 |  Colorado St.
1733  Wei Lin                   =  -0.08      198  |   -0.26 1983 |   +0.18 1456 |   +5.06 1141 |  Oregon
1734  Eian Elmer                =  -0.09      235  |   -0.32 2046 |   +0.24 1393 |   +4.76 1167 |  Wisconsin
1735  Lucas Toukam              =  -0.09      310  |   +0.27 1415 |   -0.35 2015 |  -10.96 2602 |  Northern Ariz.
1736  Gavin Ripp                =  -0.09      353  |   -0.44 2145 |   +0.35 1249 |   +3.49 1281 |  Pacific
1737  Keshawn Fisher            =  -0.09      389  |   +1.90  301 |   -1.99 3149 |   -8.74 2406 |  Winthrop
1738  Caleb McAbee              =  -0.09      115  |   -0.29 2011 |   +0.20 1436 |   -4.92 2042 |  Campbell
1739  Victor Yimga Moukouri     =  -0.09      154  |   +0.40 1284 |   -0.49 2162 |   -3.08 1873 |  Abilene Christian
1740  Liam Koelsch              =  -0.09      157  |   +0.63 1070 |   -0.72 2399 |   -3.91 1959 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Chad Moodie               =  -0.09      283  |   -0.26 1986 |   +0.17 1469 |   -0.84 1670 |  App State
1742  Jackson Cooper            =  -0.09      342  |   +0.17 1512 |   -0.27 1922 |   -6.54 2195 |  Indiana St.
1743  Trevor Roe                =  -0.10      409  |   -0.13 1858 |   +0.03 1624 |   -8.61 2393 |  Le Moyne
1744  Ogbe Uagboe               =  -0.10      192  |   -0.58 2270 |   +0.48 1110 |   -9.52 2478 |  Cleveland St.
1745  A'lahn Sumler             =  -0.10      374  |   +0.28 1402 |   -0.39 2064 |  +10.06  702 |  Pittsburgh
1746  DANIEL.JAMES              =  -0.10      180  |   -0.66 2333 |   +0.56 1035 |   -4.67 2023 |  Central Conn. St.
1747  Seth Joba                 =  -0.10      238  |   +1.51  466 |   -1.61 3027 |   -3.44 1909 |  Idaho
1748  Blake Forrest             =  -0.11      293  |   -0.53 2227 |   +0.42 1176 |   -3.63 1930 |  Colgate
1749  Howie Keene               =  -0.11      214  |   -0.28 2006 |   +0.17 1463 |   -2.08 1793 |  Montana St.
1750  KK Robinson               =  -0.11      132  |   -0.22 1948 |   +0.11 1541 |   -7.28 2261 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Max Garcia-Plata          =  -0.12      138  |   -0.26 1981 |   +0.14 1488 |  -11.34 2627 |  UIW
1752  Sawyer Dotson             =  -0.12      192  |   -0.04 1743 |   -0.08 1743 |   -7.74 2315 |  Lipscomb
1753  Amari McCottry            =  -0.12      337  |   -0.79 2452 |   +0.68  931 |   +7.00  959 |  Saint Louis
1754  Jacob Hogarth             =  -0.12      180  |   -0.03 1724 |   -0.09 1759 |   +4.10 1230 |  James Madison
1755  Tyler McKinley            =  -0.12      158  |   -0.28 2008 |   +0.16 1476 |   +5.67 1087 |  Charlotte
1756  Dellquan Warren           =  -0.12      300  |   +0.15 1536 |   -0.27 1930 |   +4.59 1186 |  McNeese
1757  Ty Robinson               =  -0.12      281  |   +0.49 1182 |   -0.61 2292 |   -4.86 2038 |  Central Ark.
1758  CJ Geathers               =  -0.12      187  |   +1.82  325 |   -1.94 3139 |   +6.02 1057 |  Arkansas St.
1759  Bowyn Beatty              =  -0.13      135  |   +0.67 1031 |   -0.80 2472 |   -6.68 2206 |  La Salle
1760  Sayon Keita               =  -0.13      271  |   -0.11 1828 |   -0.02 1678 |   +1.69 1444 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Kenyon DeMuynck           =  -0.13      264  |   +0.29 1398 |   -0.41 2088 |  -10.28 2546 |  Idaho St.
1762  Armandas Bancevicius      =  -0.13      158  |   +0.27 1407 |   -0.40 2076 |   -2.08 1794 |  UT Martin
1763  Amire Robinson            =  -0.13      105  |   -0.07 1784 |   -0.05 1718 |   -7.18 2248 |  Oral Roberts
1764  Desmond Kent Jr.          =  -0.13      190  |   +0.20 1475 |   -0.33 1993 |   -5.97 2141 |  A&M-Corpus Christi
1765  Samuel Mbingazo           =  -0.13      132  |   -0.06 1764 |   -0.07 1735 |  -12.75 2722 |  Jacksonville
1766  Takai Simpkins            =  -0.13      383  |   +1.67  383 |   -1.80 3094 |   -7.44 2278 |  Lipscomb
1767  David Gomez               =  -0.14      108  |   +0.18 1504 |   -0.31 1967 |   +6.16 1038 |  Colorado
1768  Josh Hayes                =  -0.14      212  |   -1.30 2835 |   +1.16  560 |   -2.85 1860 |  Tarleton St.
1769  Mitchell Taylor           =  -0.14      254  |   -1.00 2605 |   +0.86  781 |   -6.14 2153 |  South Carolina St.
1770  Sheridan Sharp            =  -0.14      272  |   -0.65 2320 |   +0.51 1080 |  -10.13 2534 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Declan Wucherpfennig      =  -0.14      316  |   -1.34 2851 |   +1.20  533 |   +3.02 1313 |  Fairfield
1772  Josiah Parker             =  -0.14      280  |   +0.84  888 |   -0.98 2631 |   +4.41 1200 |  Georgetown
1773  Erwann Bussing            =  -0.14      158  |   -0.49 2195 |   +0.35 1246 |   -5.35 2086 |  UAlbany
1774  Caleb Jones               =  -0.15      448  |   +1.62  411 |   -1.77 3078 |   -4.47 2011 |  Queens (NC)
1775  Justin McBride            =  -0.15      114  |   +0.37 1309 |   -0.52 2196 |   +5.55 1101 |  Kentucky
1776  Nikola Janicic            =  -0.15      197  |   -1.05 2653 |   +0.91  740 |   +0.02 1602 |  UT Martin
1777  Quinton Perkins II        =  -0.15      394  |   -0.01 1698 |   -0.14 1798 |   -7.92 2333 |  Mercer
1778  Sam Walters               =  -0.15      222  |   +0.47 1199 |   -0.63 2307 |   -4.97 2050 |  Troy
1779  Marcus Whitlock           =  -0.15      245  |   +0.77  944 |   -0.93 2583 |   -2.32 1819 |  Middle Tenn.
1780  Ryan Kalambay             =  -0.15      160  |   -1.39 2890 |   +1.23  508 |   +4.98 1148 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Keyshawn Mitchell         =  -0.15      337  |   -0.15 1873 |   -0.00 1665 |   -2.50 1832 |  Iona
1782  Jovani Ruff               =  -0.15      164  |   -1.52 2957 |   +1.37  428 |   +5.84 1070 |  California
1783  Youssouf Traore           =  -0.15      205  |   +1.03  745 |   -1.19 2788 |   +4.93 1157 |  UTEP
1784  Max Alexander             =  -0.16      337  |   +0.93  832 |   -1.08 2718 |   +2.88 1326 |  Houston Christian
1785  Jack Payne                =  -0.16      345  |   -0.01 1700 |   -0.15 1805 |   -6.17 2157 |  Long Beach St.
1786  Ousmane Ndour             =  -0.16      216  |   -0.29 2012 |   +0.13 1513 |   +0.03 1599 |  North Texas
1787  Jordan Stiemke            =  -0.16      379  |   +0.49 1187 |   -0.65 2335 |   -4.10 1980 |  Jacksonville St.
1788  Quentin Heady             =  -0.16      132  |   +1.29  590 |   -1.46 2957 |   -9.86 2510 |  Bethune-Cookman
1789  Lincoln Goodwin           =  -0.17      377  |   +1.62  406 |   -1.79 3087 |   +3.40 1288 |  Kansas City
1790  Kaden Cooper              =  -0.17      212  |   -0.29 2018 |   +0.13 1514 |   +0.74 1536 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Sentinel Moore            =  -0.17      234  |   -0.53 2226 |   +0.36 1237 |   -3.76 1948 |  Campbell
1792  Kelvin Amoako             =  -0.18      246  |   -0.13 1849 |   -0.05 1713 |   -5.72 2128 |  Youngstown St.
1793  Colby Duggan              =  -0.18      268  |   -0.70 2367 |   +0.52 1069 |   +8.96  790 |  Boston College
1794  Cade Kelderman            =  -0.18      420  |   +0.45 1226 |   -0.63 2312 |   -1.68 1753 |  South Dakota
1795  Donavin Young             =  -0.18      110  |   -0.17 1889 |   -0.01 1674 |   +3.35 1292 |  Stanford
1796  Chase Cormier             =  -0.18      251  |   -0.41 2130 |   +0.23 1398 |   -9.11 2433 |  The Citadel
1797  Jake Davis                =  -0.18      169  |   -1.05 2650 |   +0.87  769 |   -7.77 2318 |  Cal Poly
1798  Joshua Osayanrhion        =  -0.18      177  |   -0.24 1966 |   +0.06 1594 |   -4.40 2005 |  Queens (NC)
1799  Peter Kramer              =  -0.18      138  |   +0.35 1327 |   -0.53 2209 |   -3.66 1937 |  Lehigh
1800  Melian Martinez           =  -0.18      148  |   -0.53 2228 |   +0.35 1248 |  -11.91 2672 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Cam Thrower               =  -0.19      180  |   -0.21 1937 |   +0.02 1639 |   -4.97 2051 |  Elon
1802  Noah Cleveland            =  -0.19      244  |   -1.26 2805 |   +1.07  626 |   -0.10 1611 |  Illinois St.
1803  Bailey Nunn               =  -0.19      238  |   -0.30 2024 |   +0.11 1539 |   +1.25 1474 |  Cal St. Fullerton
1804  Quinn Costello            =  -0.19      283  |   +1.01  759 |   -1.21 2807 |   +4.69 1176 |  Michigan
1805  Luca Soroa Schaller       =  -0.20      418  |   -0.03 1722 |   -0.17 1822 |   -9.08 2431 |  Bucknell
1806  Zion Sensley              =  -0.20      438  |   +0.15 1539 |   -0.35 2011 |   -0.26 1624 |  LMU (CA)
1807  Sash Gavalyugov           =  -0.20      229  |   +0.44 1235 |   -0.64 2332 |   +4.27 1213 |  Santa Clara
1808  Mikah Ballew              =  -0.20      301  |   +0.21 1470 |   -0.41 2087 |   -1.56 1743 |  CSUN
1809  Markus Maxwell-Grimes     =  -0.20      117  |   +0.44 1247 |   -0.64 2326 |  -10.66 2576 |  Mercyhurst
1810  Brock McClure             =  -0.20      118  |   +0.49 1183 |   -0.69 2385 |   +2.99 1317 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Amir Lindsey              =  -0.20      314  |   -0.14 1862 |   -0.07 1734 |   +6.11 1047 |  Fordham
1812  Boden Williams            =  -0.21      352  |   +0.48 1196 |   -0.68 2376 |   -5.68 2123 |  Oral Roberts
1813  Rodrigo Farias            =  -0.21      128  |   -0.24 1962 |   +0.03 1628 |   -6.92 2227 |  West Florida
1814  Jaidyn Coon               =  -0.21      118  |   -0.18 1897 |   -0.03 1694 |  +10.79  641 |  Iowa
1815  Gus Etchison              =  -0.21      294  |   +0.52 1164 |   -0.73 2408 |   -1.14 1700 |  IU Indy
1816  Alex Charlotin            =  -0.22      100  |   -0.51 2211 |   +0.30 1312 |   -1.99 1786 |  Marshall
1817  Bryson Wheatfall          =  -0.22      134  |   -0.74 2393 |   +0.52 1073 |   -5.65 2118 |  A&M-Corpus Christi
1818  Junjie Wang               =  -0.22      306  |   -0.95 2576 |   +0.74  880 |   +0.05 1595 |  Massachusetts
1819  Ethan Potter              =  -0.22      359  |   +0.06 1618 |   -0.28 1943 |   -7.63 2301 |  Utah Tech
1820  Myles Mayfield            =  -0.22      387  |   -0.24 1961 |   +0.02 1643 |   -7.54 2293 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Jacob Beccles             =  -0.22      239  |   -0.81 2465 |   +0.59 1009 |   +2.68 1347 |  Cornell
1822  Marcus McDonald           =  -0.22      188  |   -0.07 1783 |   -0.15 1808 |  -10.66 2577 |  LSU New Orleans
1823  Myles Blackley            =  -0.22      281  |   -0.36 2081 |   +0.14 1497 |   -3.57 1923 |  New Hampshire
1824  Dezdrick Lindsay          =  -0.22      175  |   +0.64 1064 |   -0.86 2532 |   -2.36 1824 |  Kansas St.
1825  Ali Assran                =  -0.22      179  |   -0.52 2213 |   +0.29 1324 |   -8.10 2355 |  Cal Poly
1826  Nehemiah Lawrence         =  -0.23      107  |   -0.86 2504 |   +0.63  962 |  -12.75 2721 |  Hampton
1827  Sasha Savkov              =  -0.23      354  |   -0.36 2076 |   +0.13 1511 |   +0.60 1551 |  UT Martin
1828  Trey Campbell             =  -0.23      444  |   -0.03 1726 |   -0.20 1855 |   +1.51 1457 |  Utah
1829  Damarion Vann-Kelly       =  -0.23      105  |   +0.79  930 |   -1.01 2663 |   +3.24 1300 |  Pacific
1830  Pharrel Payne             =  -0.23      357  |   +0.28 1403 |   -0.51 2183 |   +2.78 1336 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Cam'Ron Fletcher          =  -0.23      272  |   -0.35 2071 |   +0.12 1526 |  +11.00  621 |  High Point
1832  Dace Pleasant             =  -0.23      225  |   -1.57 2978 |   +1.34  446 |   -9.04 2429 |  Omaha
1833  Tolu Samuels              =  -0.23      116  |   +0.19 1483 |   -0.43 2108 |   +2.03 1412 |  NIU
1834  Edwin Daniel              =  -0.24      120  |   -1.28 2818 |   +1.05  638 |   +1.33 1468 |  SFA
1835  Jalen Langsy              =  -0.24      369  |   +0.52 1163 |   -0.75 2435 |   -3.61 1926 |  South Alabama
1836  Karter Knox               =  -0.24      346  |   -0.17 1892 |   -0.07 1730 |   +1.96 1424 |  Louisville
1837  Chase Martin              =  -0.24      237  |   -0.21 1936 |   -0.03 1696 |   -4.19 1986 |  Oral Roberts
1838  Makuei Riek               =  -0.24      319  |   -1.02 2623 |   +0.77  847 |   +0.03 1601 |  Evansville
1839  RChaun King               =  -0.24      206  |   +0.77  948 |   -1.01 2660 |  -19.58 3059 |  Southern U.
1840  Trevor Manhertz           =  -0.24      162  |   +0.52 1156 |   -0.77 2449 |  +12.93  504 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Sami Pissis               =  -0.25      259  |   +0.55 1141 |   -0.80 2471 |   -6.40 2183 |  Alabama A&M
1842  Manasseh Stackhouse       =  -0.25      247  |   -0.16 1880 |   -0.09 1753 |   +0.31 1579 |  IU Indy
1843  Mikhail Dulkay            =  -0.25      215  |   -1.41 2903 |   +1.16  561 |   -7.12 2243 |  Louisiana
1844  Semetri (TT) Carr         =  -0.25      263  |   +0.30 1383 |   -0.55 2228 |   +7.65  913 |  California
1845  Maf Ndiaye                =  -0.25      101  |   -0.52 2218 |   +0.27 1359 |   -5.99 2142 |  North Ala.
1846  Patrick Tivnan Jr.        =  -0.26      170  |   +0.04 1642 |   -0.30 1954 |   +1.97 1423 |  Dartmouth
1847  Samuel Nosakhare          =  -0.26      271  |   +0.11 1573 |   -0.37 2043 |  -12.83 2727 |  Gardner-Webb
1848  Ahmad Henderson II        =  -0.26      240  |   -1.66 3016 |   +1.40  406 |   +5.36 1118 |  UIC
1849  Colin Hardrick            =  -0.26      232  |   +0.78  940 |   -1.04 2681 |   -1.03 1693 |  NIU
1850  Mantas Kocanas            =  -0.26      104  |   +0.10 1577 |   -0.37 2036 |   +4.24 1215 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Trey Beamer               =  -0.26      364  |   -0.27 1988 |   +0.00 1661 |   +0.66 1541 |  FIU
1852  Charlie Dimmock           =  -0.27      114  |   -0.15 1872 |   -0.12 1778 |   -6.96 2230 |  Denver
1853  Owen Kelly                =  -0.27      344  |   -0.19 1909 |   -0.08 1748 |   -5.49 2101 |  Lafayette
1854  Spence Wewe               =  -0.27      138  |   -0.10 1816 |   -0.17 1826 |  -10.25 2541 |  Hofstra
1855  Josiah Johnson            =  -0.27      226  |   -1.05 2646 |   +0.78  845 |   +1.06 1495 |  UC Irvine
1856  Kedrick Curtis            =  -0.28      385  |   +1.00  770 |   -1.27 2852 |   -5.84 2134 |  Sacred Heart
1857  Jayshayne Woodard         =  -0.28      137  |   -0.01 1696 |   -0.27 1929 |   -2.45 1826 |  East Carolina
1858  Hassan Washington         =  -0.28      198  |   -0.47 2177 |   +0.19 1439 |   -4.80 2031 |  Grambling
1859  Greg Jones                =  -0.28      240  |   +0.56 1132 |   -0.83 2506 |   -2.74 1845 |  American
1860  Jay Tyler                 =  -0.28      225  |   -0.02 1719 |   -0.26 1910 |   +0.54 1558 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Malik Messina-Moore       =  -0.28      332  |   +0.55 1134 |   -0.83 2505 |   +0.43 1569 |  Illinois St.
1862  Tanner Hayhurst           =  -0.28      285  |   -1.09 2680 |   +0.81  827 |   +0.84 1522 |  Western Mich.
1863  Mynor Strong              =  -0.28      416  |   -0.33 2051 |   +0.05 1604 |   -1.87 1769 |  Toledo
1864  Jacobe Whitted            =  -0.28      201  |   +0.47 1201 |   -0.75 2437 |   -6.46 2186 |  North Ala.
1865  Caleb Walker              =  -0.29      420  |   +0.64 1063 |   -0.93 2586 |   +1.28 1471 |  Air Force
1866  Josh Lowe                 =  -0.29      266  |   +0.56 1129 |   -0.85 2521 |   -7.35 2270 |  Eastern Ky.
1867  Cole McCormick            =  -0.29      241  |   +1.03  743 |   -1.32 2881 |   -5.46 2096 |  Central Ark.
1868  Alessandro Perotti        =  -0.29      208  |   -0.78 2436 |   +0.49 1104 |   -8.68 2401 |  USC Upstate
1869  Seven Spurlock            =  -0.29      154  |   +0.35 1326 |   -0.64 2328 |   +0.61 1546 |  Oregon
1870  Fallou Diagne             =  -0.29      119  |   -0.07 1781 |   -0.22 1875 |   -8.31 2363 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Edward Onyia              =  -0.29      223  |   -1.01 2621 |   +0.72  892 |   -7.65 2304 |  Marist
1872  Ilia Ermakov              =  -0.29      359  |   +0.29 1399 |   -0.58 2258 |   +6.52  998 |  St. Bonaventure
1873  Jordan Pyke               =  -0.30      337  |   +0.45 1223 |   -0.75 2428 |   +6.66  982 |  Arkansas St.
1874  Samuel Obenjo             =  -0.30      274  |   -0.34 2056 |   +0.04 1618 |  -11.72 2655 |  Robert Morris
1875  Assane Diop               =  -0.30      387  |   +0.59 1101 |   -0.89 2555 |   +2.41 1377 |  Kansas City
1876  Amael L'Etang             =  -0.30      337  |   -0.76 2423 |   +0.46 1137 |   +3.64 1266 |  Dayton
1877  Benjamin Thornbrue        =  -0.30      236  |   -0.38 2103 |   +0.08 1576 |   -4.74 2026 |  Bradley
1878  Elijah Brooks             =  -0.30      224  |   -0.42 2136 |   +0.12 1529 |   -1.89 1771 |  FGCU
1879  Aleksander Pachucki       =  -0.30      432  |   +0.08 1601 |   -0.38 2060 |   -9.44 2472 |  Bucknell
1880  Gioacchino Panzini        =  -0.30      133  |   -0.68 2355 |   +0.38 1210 |   +0.90 1517 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Deke Cooper Jr            =  -0.31      184  |   +0.22 1459 |   -0.53 2203 |   -1.94 1779 |  Army West Point
1882  Tyrone Riley IV           =  -0.31      102  |   +1.13  680 |   -1.44 2943 |  +12.93  505 |  Oregon
1883  Chace Watley              =  -0.31      386  |   +0.44 1237 |   -0.75 2429 |   -5.86 2136 |  Wofford
1884  Timo George               =  -0.31      276  |   -0.37 2095 |   +0.06 1595 |   -5.67 2121 |  Portland
1885  B.B. Knight               =  -0.31      116  |   -1.04 2638 |   +0.73  889 |   -3.45 1911 |  UTRGV
1886  MJ Russell                =  -0.31      259  |   +0.11 1570 |   -0.43 2109 |   -0.38 1634 |  SFA
1887  Khalon Hudson             =  -0.31      152  |   -0.13 1859 |   -0.18 1842 |   -7.71 2312 |  Presbyterian
1888  CJ Happy                  =  -0.32      134  |   -0.87 2519 |   +0.55 1038 |   -1.51 1728 |  Princeton
1889  Demetrius Lilley          =  -0.32      311  |   +0.05 1635 |   -0.36 2029 |   -2.80 1853 |  Binghamton
1890  Andrej Shoshkikj          =  -0.32      232  |   +0.59 1098 |   -0.91 2568 |   +4.57 1189 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Quinn Gibson              =  -0.32      233  |   +0.87  862 |   -1.19 2790 |   +0.65 1542 |  Cornell
1892  Dylan Benner              =  -0.32      192  |   -0.14 1864 |   -0.18 1844 |   -5.48 2098 |  Army West Point
1893  Collin O'Connor           =  -0.32      123  |   -0.14 1869 |   -0.18 1835 |   +1.70 1443 |  Stony Brook
1894  Mert Kocagozoglu          =  -0.33      133  |   +0.86  875 |   -1.18 2785 |   -8.02 2345 |  Bucknell
1895  Marshal Destremau         =  -0.33      115  |   -0.67 2344 |   +0.34 1266 |  -11.49 2636 |  West Ga.
1896  Malik Abdullahi           =  -0.33      238  |   -0.31 2029 |   -0.03 1687 |   -1.53 1736 |  Princeton
1897  Almar Atlason             =  -0.34      307  |   +0.72  988 |   -1.06 2701 |   +3.72 1258 |  Miami (OH)
1898  Jaden Johnson             =  -0.34      279  |   +0.98  778 |   -1.32 2880 |   -4.78 2028 |  La Salle
1899  Treyvon Maddox            =  -0.34      150  |   -0.44 2144 |   +0.09 1566 |   +3.88 1250 |  UNCW
1900  Preston Vandermyde        =  -0.34      170  |   +0.40 1285 |   -0.74 2414 |  -10.54 2560 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Eli Greenberg             =  -0.35      247  |   -1.20 2771 |   +0.86  780 |  -10.36 2551 |  Stonehill
1902  Esyah Pippa-White         =  -0.35      101  |   +0.86  870 |   -1.21 2810 |   +3.92 1244 |  Houston Christian
1903  Jaylen Washington         =  -0.35      310  |   -0.79 2447 |   +0.44 1160 |   +1.17 1481 |  Western Mich.
1904  Amir Danforth             =  -0.35      100  |   +0.92  840 |   -1.27 2846 |   -7.47 2281 |  North Dakota St.
1905  Carter Evanson            =  -0.35      338  |   -0.00 1694 |   -0.34 2008 |   -4.89 2039 |  North Dakota
1906  Marcus Adams Jr.          =  -0.35      153  |   -1.70 3037 |   +1.35  439 |   -0.20 1621 |  Hawaii
1907  Jaylen Curry              =  -0.35      300  |   -0.33 2053 |   -0.02 1682 |   +7.34  939 |  Virginia Tech
1908  Peteris Pinnis            =  -0.35      156  |   +0.45 1224 |   -0.81 2482 |   +9.07  780 |  Oregon St.
1909  Eric Chatfield Jr         =  -0.36      190  |   +0.25 1433 |   -0.61 2290 |   -7.74 2316 |  Bryant
1910  Victor Payne              =  -0.36      207  |   +0.08 1600 |   -0.44 2115 |   -6.82 2219 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Hamoudy Mashhour          =  -0.36      183  |   +0.41 1268 |   -0.77 2454 |  -16.75 2952 |  Oakland
1912  Trashaun Combs-Pierce     =  -0.36      137  |   -0.64 2309 |   +0.28 1345 |   -2.64 1838 |  Louisiana Tech
1913  Kole Grandison            =  -0.36      100  |   +0.20 1477 |   -0.57 2243 |  +10.66  655 |  Texas St.
1914  Aaron Rowe                =  -0.36      108  |   +0.32 1360 |   -0.68 2372 |   +2.60 1354 |  Missouri
1915  Taj Walters               =  -0.37      226  |   +1.19  641 |   -1.56 3005 |   -7.53 2289 |  Little Rock
1916  KC Ugwuakazi              =  -0.37      266  |   -1.30 2834 |   +0.93  726 |  -10.84 2594 |  Robert Morris
1917  Filip Brankovic           =  -0.37      149  |   -0.81 2467 |   +0.44 1159 |   +8.61  821 |  High Point
1918  Shareef Jackson           =  -0.37      293  |   -0.09 1811 |   -0.28 1935 |   -5.60 2113 |  Lafayette
1919  Gavin Lowe                =  -0.37      361  |   +0.18 1499 |   -0.55 2229 |  -12.38 2696 |  Weber St.
1920  Naceiar Kirksey           =  -0.37      103  |   +0.90  850 |   -1.27 2851 |   +0.36 1575 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Vernon Collins Jr.        =  -0.37      133  |   -1.50 2952 |   +1.13  581 |   -9.58 2485 |  UNC Greensboro
1922  Zach Howell               =  -0.37      311  |   +0.61 1082 |   -0.99 2635 |   -0.40 1639 |  Bowling Green
1923  Dennis Johnson III        =  -0.38      306  |   +0.76  953 |   -1.14 2758 |   -4.25 1991 |  Portland St.
1924  Abdoulaye Fall            =  -0.38      186  |   -1.34 2854 |   +0.96  711 |   -7.28 2260 |  UAlbany
1925  Gabe Cupps                =  -0.38      273  |   -0.22 1947 |   -0.16 1819 |   +4.66 1179 |  UIC
1926  Sebastian Akins           =  -0.38      233  |   -0.51 2205 |   +0.12 1520 |   -4.47 2012 |  Washington St.
1927  David Bolden              =  -0.39      481  |   -0.90 2537 |   +0.51 1084 |   -9.73 2495 |  NJIT
1928  Ben Tweedy                =  -0.39      259  |   -0.08 1791 |   -0.31 1970 |   -4.37 2000 |  Manhattan
1929  Grant Stubblefield        =  -0.39      301  |   -0.71 2376 |   +0.32 1285 |   -8.23 2360 |  Omaha
1930  Christian Gibson          =  -0.39      351  |   +1.58  430 |   -1.97 3144 |   -7.42 2276 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Tim Hall Jr.              =  -0.39      114  |   -0.92 2558 |   +0.53 1064 |   -9.41 2467 |  West Florida
1932  Derek Goodman             =  -0.39      366  |   +0.33 1341 |   -0.73 2406 |   -8.88 2418 |  Mercer
1933  Connor Dow                =  -0.40      213  |   +0.42 1261 |   -0.82 2495 |   -5.50 2102 |  Oral Roberts
1934  Jackson Kiss              =  -0.40      187  |   -0.89 2532 |   +0.49 1102 |   -2.32 1818 |  UNLV
1935  Tyler Nelson              =  -0.40      283  |   +1.20  636 |   -1.60 3021 |   +5.60 1095 |  UNCW
1936  Zati Loubaki              =  -0.40      139  |   -0.78 2440 |   +0.38 1215 |   +1.44 1465 |  Utah
1937  Mujahiid Burton           =  -0.40      107  |   +0.19 1484 |   -0.60 2274 |   -6.35 2177 |  N.C. A&T
1938  Mason Blazer              =  -0.40      207  |   +0.04 1636 |   -0.45 2125 |   +0.16 1588 |  FIU
1939  Brannon Martinsen         =  -0.40      138  |   -1.36 2866 |   +0.95  716 |   +1.11 1488 |  San Diego
1940  Josh Harris               =  -0.41      344  |   +0.46 1210 |   -0.87 2539 |   -2.83 1855 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Jordan Gabriel            =  -0.41      246  |   -0.73 2383 |   +0.32 1291 |   -5.02 2057 |  Marist
1942  Yoda Oke                  =  -0.41      277  |   +1.02  753 |   -1.43 2938 |   -5.16 2069 |  Sam Houston
1943  Tate McCubbin             =  -0.41      234  |   +1.29  591 |   -1.71 3065 |   -6.08 2144 |  UNI
1944  Quincy Wadley             =  -0.41      129  |   +0.97  789 |   -1.38 2907 |   +4.32 1209 |  Oklahoma
1945  MJ Williams               =  -0.41      390  |   +0.87  866 |   -1.28 2858 |   -1.63 1750 |  Longwood
1946  Chiante Tramble           =  -0.41      128  |   +0.75  967 |   -1.17 2775 |   -8.34 2366 |  Northern Colo.
1947  Kwame Evans Jr.           =  -0.42      275  |   -0.70 2370 |   +0.29 1330 |   +2.04 1410 |  Villanova
1948  Roberts Blums             =  -0.42      187  |   +0.03 1650 |   -0.45 2127 |   -0.95 1681 |  Penn St.
1949  Joshua Skinner            =  -0.42      239  |   -2.06 3146 |   +1.64  280 |  -12.77 2724 |  LIU
1950  Trey Miller               =  -0.42      261  |   -0.75 2404 |   +0.33 1273 |  -15.53 2888 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Ilja Kurucs               =  -0.42      122  |   -0.09 1804 |   -0.33 1989 |   -1.61 1747 |  Georgia Tech
1952  Luka Toews                =  -0.42      206  |   -0.88 2527 |   +0.46 1135 |   +4.21 1219 |  Furman
1953  Timeo Pons                =  -0.42      270  |   +0.82  903 |   -1.24 2829 |   -4.04 1970 |  Abilene Christian
1954  Latief Lorenzano-White    =  -0.43      361  |   -0.02 1716 |   -0.41 2080 |   -2.08 1792 |  Drexel
1955  RJ Nance                  =  -0.43      285  |   -0.85 2500 |   +0.43 1171 |   -4.51 2015 |  Portland
1956  Dallas Thomas             =  -0.43      255  |   -1.00 2607 |   +0.57 1021 |   -0.27 1626 |  Clemson
1957  Brock Felder              =  -0.43      120  |   +1.12  688 |   -1.55 2993 |  -11.56 2644 |  Weber St.
1958  Levi Ball                 =  -0.43      209  |   -0.82 2477 |   +0.39 1203 |   +4.03 1236 |  Kennesaw St.
1959  Rickey Bradley            =  -0.43      310  |   -0.53 2224 |   +0.10 1562 |   -2.87 1861 |  VMI
1960  Clen David Jacob Moore    =  -0.44      197  |   +0.75  973 |   -1.18 2786 |   -4.98 2054 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Freddie Dilione V         =  -0.44      232  |   -2.06 3150 |   +1.62  291 |   +7.23  947 |  Georgia
1962  Daniel Rouzan             =  -0.44      138  |   +0.68 1030 |   -1.11 2735 |  -14.11 2811 |  Bethune-Cookman
1963  Ras Elijah Godbolt        =  -0.44      184  |   -1.14 2735 |   +0.71  907 |  -12.42 2701 |  FDU
1964  TJ Crumble                =  -0.44      165  |   -1.25 2800 |   +0.81  821 |   +0.81 1530 |  North Texas
1965  Bennett Basich            =  -0.44      195  |   -0.62 2300 |   +0.18 1461 |   -1.52 1733 |  NIU
1966  Eyal Harel                =  -0.45      104  |   +0.02 1659 |   -0.46 2137 |  -13.18 2753 |  Idaho St.
1967  Jaylin Craine             =  -0.45      127  |   -0.36 2087 |   -0.08 1745 |  -27.21 3203 |  Alcorn
1968  Josh Townley-Thomas       =  -0.45      206  |   +0.00 1679 |   -0.45 2130 |   -2.58 1836 |  South Dakota
1969  KC Ibekwe                 =  -0.45      207  |   -1.42 2910 |   +0.97  705 |   -4.83 2035 |  Portland St.
1970  Ethan Kizer               =  -0.45      110  |   -0.09 1807 |   -0.36 2027 |   -1.91 1773 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Aaron Ekwere              =  -0.45      363  |   -0.76 2425 |   +0.31 1299 |   -9.77 2501 |  The Citadel
1972  Trey Patterson            =  -0.46      237  |   -0.06 1768 |   -0.40 2073 |   -6.91 2224 |  Saint Peter's
1973  AT Manyuon                =  -0.46      232  |   -0.72 2381 |   +0.25 1379 |  -19.32 3049 |  Jackson St.
1974  Alex Dupre                =  -0.47      154  |   +0.03 1649 |   -0.50 2171 |   -2.71 1843 |  Utah Tech
1975  Dylan Godfrey             =  -0.47      295  |   +0.26 1421 |   -0.73 2400 |   -4.27 1993 |  Binghamton
1976  Dylan Sanders             =  -0.47      226  |   -0.18 1906 |   -0.28 1942 |  -12.48 2705 |  Southern Utah
1977  Xavier McKinney           =  -0.47      175  |   +0.89  857 |   -1.35 2892 |  -10.10 2530 |  Cleveland St.
1978  Dimitrije Pavlovic        =  -0.47      103  |   -0.46 2174 |   -0.00 1667 |   -7.41 2274 |  Bradley
1979  Josh Jones                =  -0.47      251  |   -0.67 2337 |   +0.20 1434 |   -5.20 2071 |  North Dakota
1980  Jeremiah Jenkins          =  -0.47      380  |   -0.41 2129 |   -0.06 1721 |   -1.72 1757 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Akir Souare               =  -0.47      145  |   -0.51 2208 |   +0.04 1614 |   +6.40 1010 |  Pittsburgh
1982  Turk Brown                =  -0.47      309  |   +0.77  942 |   -1.24 2828 |   -0.69 1661 |  FGCU
1983  Deng Garang               =  -0.47      143  |   +0.46 1213 |   -0.93 2590 |   -0.47 1644 |  Illinois St.
1984  Aeneas Alexander          =  -0.47      259  |   -0.70 2368 |   +0.23 1399 |   +1.03 1499 |  North Texas
1985  Eric Acker                =  -0.47      406  |   -0.44 2155 |   -0.03 1691 |   -4.94 2046 |  Northern Ky.
1986  Ryan Lafferty             =  -0.47      163  |   -0.82 2475 |   +0.35 1255 |   -5.33 2082 |  Idaho
1987  Emanuel Richards          =  -0.47      266  |   -0.94 2568 |   +0.47 1126 |   -0.01 1606 |  Eastern Mich.
1988  Christian Henry           =  -0.47      261  |   -0.76 2418 |   +0.28 1340 |   -0.47 1645 |  Kent St.
1989  Alessio Calamita          =  -0.48      196  |   -0.11 1823 |   -0.37 2042 |   -8.00 2343 |  Indiana St.
1990  Jackson Crawford          =  -0.48      343  |   +0.15 1532 |   -0.63 2314 |   -3.59 1925 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Lucas Hobin               =  -0.48      368  |   +0.97  788 |   -1.45 2952 |   +1.10 1490 |  Air Force
1992  Isaac Taveras             =  -0.48      310  |   -1.72 3041 |   +1.24  501 |   -6.33 2176 |  Southern Miss.
1993  Mikhail Pocknett          =  -0.48      252  |   +0.15 1531 |   -0.63 2320 |  -14.78 2852 |  Gardner-Webb
1994  Cutter Sisk               =  -0.48      158  |   +0.57 1124 |   -1.05 2694 |   -7.57 2296 |  Wofford
1995  Marcus Overstreet         =  -0.48      109  |   -0.42 2134 |   -0.07 1732 |  -10.62 2572 |  Southern Miss.
1996  Will Davies               =  -0.48      419  |   +1.31  580 |   -1.79 3088 |   -1.45 1719 |  Vermont
1997  Jayden Harrington         =  -0.48      178  |   -0.76 2420 |   +0.28 1350 |   -4.94 2047 |  Colgate
1998  Kenyata Carbon            =  -0.48      189  |   +0.15 1538 |   -0.63 2318 |   -3.50 1917 |  Morehead St.
1999  Angelo Ciaravino          =  -0.49      361  |   -0.06 1771 |   -0.43 2104 |   -3.10 1875 |  Northwestern
2000  Jackson Paveletzke        =  -0.49      375  |   +0.44 1242 |   -0.93 2587 |   +4.00 1239 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Jaden Winston             =  -0.49      201  |   -0.59 2278 |   +0.10 1553 |   +3.55 1274 |  Pacific
2002  Chance Trujillo           =  -0.49      341  |   -1.36 2874 |   +0.87  767 |   +2.58 1357 |  Hawaii
2003  Max Iversen               =  -0.49      450  |   +1.21  634 |   -1.70 3062 |   -6.21 2166 |  North Dakota St.
2004  Kota Suttle Jr.           =  -0.49      128  |   -0.48 2179 |   -0.02 1681 |   -4.35 1999 |  UNLV
2005  Carson Johnson            =  -0.49      454  |   +0.02 1666 |   -0.51 2184 |   -4.80 2030 |  Denver
2006  Duce Paschal              =  -0.49      224  |   -0.17 1894 |   -0.32 1978 |   -7.87 2328 |  Indiana St.
2007  Jared Taylor              =  -0.50      210  |   -1.94 3109 |   +1.44  393 |   -9.94 2516 |  Nicholls
2008  Cheick Sylla              =  -0.50      108  |   -0.36 2082 |   -0.14 1793 |   -3.34 1895 |  Massachusetts
2009  Arterio Morris            =  -0.50      210  |   -0.57 2257 |   +0.07 1587 |   -0.97 1685 |  Tennessee St.
2010  Ali Diouf                 =  -0.50      112  |   +0.38 1306 |   -0.87 2545 |  -11.16 2612 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Andrew Alia               =  -0.50      332  |   +0.27 1411 |   -0.77 2452 |   +0.10 1592 |  Drake
2012  Nick Jefferson            =  -0.50      323  |   -0.08 1798 |   -0.42 2094 |   -6.98 2231 |  Hofstra
2013  Josh Omojafo              =  -0.50      300  |   +0.67 1037 |   -1.17 2776 |   +3.92 1246 |  South Fla.
2014  Shey Eberwein             =  -0.50      194  |   -0.13 1850 |   -0.38 2057 |   -7.50 2284 |  UTSA
2015  Daemon Ely                =  -0.50      152  |   -0.41 2126 |   -0.10 1764 |   -7.90 2332 |  North Dakota
2016  Blake Nettles             =  -0.51      178  |   -0.14 1868 |   -0.37 2033 |  -16.38 2929 |  Jackson St.
2017  Austin Goode              =  -0.51      233  |   -0.11 1837 |   -0.39 2072 |   -9.87 2511 |  Cal Poly
2018  Fredy-Salam Sylla         =  -0.52      210  |   -0.67 2341 |   +0.15 1482 |   -8.32 2365 |  Southern Ind.
2019  Tristan Burth             =  -0.52      266  |   -0.97 2587 |   +0.45 1145 |   -9.21 2444 |  New Haven
2020  Jack Graham               =  -0.52      334  |   -1.04 2639 |   +0.52 1072 |   -6.71 2209 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Deion Ware                =  -0.52      177  |   +0.23 1456 |   -0.75 2425 |  -10.43 2553 |  Louisiana
2022  Osmar Garcia-Araujo       =  -0.52      144  |   -0.26 1985 |   -0.26 1913 |   +0.62 1544 |  Liberty
2023  Tai Turnage               =  -0.52      262  |   +0.31 1376 |   -0.83 2502 |   -9.29 2457 |  Quinnipiac
2024  Anderson Diaz             =  -0.52      181  |   -0.39 2109 |   -0.13 1792 |   -1.80 1760 |  Alabama
2025  Taj Glover                =  -0.52      138  |   +0.10 1581 |   -0.62 2300 |   -7.78 2319 |  Sacramento St.
2026  Hassan Koureissi          =  -0.52      200  |   -1.55 2972 |   +1.03  655 |   +2.39 1378 |  Fordham
2027  Simeon Wilcher            =  -0.52      177  |   -0.40 2124 |   -0.12 1779 |   +6.34 1020 |  Seton Hall
2028  Delang Muon               =  -0.52      251  |   -0.59 2283 |   +0.07 1589 |   +4.86 1163 |  Arkansas St.
2029  Noah Pagotto              =  -0.53      380  |   -0.58 2272 |   +0.06 1596 |   -4.09 1976 |  Northern Ky.
2030  DJ Dudley                 =  -0.53      249  |   -1.34 2859 |   +0.82  814 |   -8.03 2348 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Deng Deng                 =  -0.53      118  |   -0.77 2430 |   +0.24 1386 |   -5.45 2095 |  Utah Valley
2032  Jamar Livingston          =  -0.53      125  |   -1.51 2953 |   +0.98  697 |   -7.40 2273 |  Youngstown St.
2033  Tyler Rolison             =  -0.53      420  |   +0.59 1102 |   -1.12 2743 |  -10.57 2566 |  Southeastern La.
2034  Cbo Newton                =  -0.53      144  |   -0.28 2002 |   -0.25 1907 |   -2.16 1802 |  Tennessee Tech
2035  Gavin Doty                =  -0.53      189  |   +0.16 1528 |   -0.69 2378 |  +12.20  547 |  Syracuse
2036  Aaron Gutman              =  -0.53      282  |   -0.48 2181 |   -0.05 1717 |   -2.49 1831 |  Evansville
2037  Jarred Hall               =  -0.53      144  |   +0.45 1231 |   -0.98 2629 |   -3.23 1880 |  Middle Tenn.
2038  Will Feagles              =  -0.54      155  |   +0.50 1179 |   -1.03 2677 |   -2.10 1795 |  William & Mary
2039  Luke Flynn                =  -0.54      191  |   +0.27 1414 |   -0.80 2479 |  -10.65 2575 |  Wofford
2040  Bobby Crawford Jr         =  -0.54      218  |   +0.10 1579 |   -0.64 2329 |   -4.19 1988 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Isaiah Vick               =  -0.54      296  |   -1.14 2726 |   +0.59 1005 |   -4.84 2037 |  Northwestern St.
2042  Noah Treadwell            =  -0.54      282  |   -0.89 2530 |   +0.35 1253 |   -7.94 2338 |  South Carolina St.
2043  Deshaun Jackson Jr.       =  -0.54      321  |   -0.95 2571 |   +0.40 1192 |   -7.10 2241 |  South Carolina St.
2044  Dayton Williams           =  -0.54      114  |   -0.03 1723 |   -0.51 2188 |   +0.92 1516 |  Loyola Chicago
2045  Mathieu Grujicic          =  -0.54      338  |   -0.27 1990 |   -0.27 1933 |   -6.19 2162 |  Radford
2046  Rashawn Inglemon          =  -0.54      416  |   +1.02  752 |   -1.56 3006 |   -3.49 1916 |  Campbell
2047  James O'Donnell           =  -0.54      232  |   -0.73 2387 |   +0.19 1446 |   -4.33 1995 |  Portland
2048  Logan Woods               =  -0.54      418  |   +0.60 1089 |   -1.15 2760 |   -4.18 1985 |  Niagara
2049  Vuk Boskovic              =  -0.55      309  |   -2.20 3181 |   +1.65  272 |  -12.05 2679 |  Bethune-Cookman
2050  Arturo Dean               =  -0.55      341  |   -0.13 1851 |   -0.43 2105 |   +1.10 1492 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Jalen Haynes              =  -0.55      180  |   -0.09 1803 |   -0.47 2139 |   +2.52 1363 |  Dayton
2052  Dan Mukuna                =  -0.56      288  |   -0.29 2019 |   -0.26 1918 |   -5.56 2109 |  A&M-Corpus Christi
2053  Trent Sisley              =  -0.56      124  |   +0.20 1478 |   -0.76 2442 |  +11.28  599 |  Indiana
2054  Amari Jedkins             =  -0.56      120  |   -0.47 2175 |   -0.09 1758 |  -10.41 2552 |  Montana
2055  Andy Sigiscar             =  -0.56      212  |   -1.22 2786 |   +0.66  938 |   -1.53 1735 |  LMU (CA)
2056  Chase DeGraffenried       =  -0.56      230  |   -0.65 2314 |   +0.08 1572 |  -10.15 2535 |  Southern Utah
2057  Erik Taylor               =  -0.57      266  |   -0.21 1933 |   -0.36 2028 |   -6.61 2203 |  Presbyterian
2058  Adrian Shackleton         =  -0.57      207  |   -0.35 2072 |   -0.22 1873 |   -5.57 2110 |  Tarleton St.
2059  AJ Casey                  =  -0.57      144  |   -0.50 2198 |   -0.07 1733 |   -1.63 1751 |  Evansville
2060  Pape N'Diaye              =  -0.57      127  |   -1.18 2758 |   +0.61  988 |   -5.06 2059 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Matt Mbole                =  -0.57       99  |   -1.21 2774 |   +0.63  961 |   -2.01 1789 |  UAB
2062  Ethan Griffin             =  -0.57      112  |   -0.87 2516 |   +0.29 1319 |  -23.95 3161 |  Alcorn
2063  Kenneth Francis Jr.       =  -0.58      145  |   +0.58 1111 |   -1.16 2766 |   -2.58 1837 |  Brown
2064  Pasha Goodarzi            =  -0.58      109  |   +0.03 1654 |   -0.60 2285 |   +5.09 1139 |  San Jose St.
2065  Mekhi Connor              =  -0.58      236  |   -1.29 2827 |   +0.71  906 |  -12.35 2693 |  UIW
2066  Ponce James               =  -0.58      287  |   -1.52 2958 |   +0.94  724 |   -1.53 1737 |  N.C. A&T
2067  Zack Parks                =  -0.58      302  |   -0.72 2378 |   +0.13 1506 |   -6.01 2143 |  North Dakota
2068  Elijah Perkins            =  -0.58      188  |   -0.73 2385 |   +0.14 1491 |   -6.38 2180 |  Saint Peter's
2069  Jaylen Colon              =  -0.59      390  |   -0.44 2147 |   -0.15 1809 |   -1.27 1708 |  App State
2070  Juan Cranford, Jr.        =  -0.59      201  |   +0.45 1221 |   -1.04 2680 |   -3.53 1920 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Riley Massey              =  -0.59      405  |   +0.59 1095 |   -1.18 2783 |   -6.46 2185 |  North Dakota St.
2072  Azmar Abdullah            =  -0.59      332  |   -0.18 1903 |   -0.41 2082 |   +1.36 1467 |  Boston U.
2073  Justus McNair             =  -0.59      233  |   +0.06 1625 |   -0.65 2336 |   +0.04 1597 |  Valparaiso
2074  LoLo Rudolph              =  -0.59      132  |   -0.22 1944 |   -0.38 2051 |  -10.70 2581 |  Montana
2075  Pedro Santos              =  -0.59      262  |   -0.12 1848 |   -0.47 2140 |   -9.35 2462 |  UAlbany
2076  Andy Stefonowicz          =  -0.59      130  |   +0.15 1533 |   -0.75 2424 |   -9.25 2449 |  North Dakota St.
2077  JaVaughn Hannah           =  -0.59      351  |   +0.60 1090 |   -1.20 2799 |   +3.69 1261 |  San Jose St.
2078  Nehemiah Reedus           =  -0.60      107  |   -1.00 2610 |   +0.41 1187 |   -9.69 2491 |  Delaware St.
2079  Donovan Oday              =  -0.60      307  |   +0.84  890 |   -1.44 2945 |   -5.28 2077 |  Troy
2080  Tayeshaun Smith           =  -0.60      180  |   -1.09 2687 |   +0.49 1098 |   -9.01 2424 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Jahvin Carter             =  -0.60      344  |   -0.25 1974 |   -0.35 2010 |   -2.84 1856 |  Middle Tenn.
2082  Luke Susko                =  -0.60      224  |   -1.01 2612 |   +0.40 1191 |   +2.04 1409 |  Southern Ill.
2083  JR Jacobs                 =  -0.60      361  |   -0.39 2115 |   -0.21 1865 |  -10.73 2584 |  FDU
2084  Bryan Ndjonga             =  -0.60      304  |   -1.01 2613 |   +0.41 1188 |   +3.02 1314 |  Stony Brook
2085  Rylan Parsley             =  -0.60      130  |   -0.44 2154 |   -0.16 1818 |   -2.75 1847 |  Fresno St.
2086  Jyi Dawkins               =  -0.60      150  |   -0.06 1775 |   -0.54 2220 |   -8.01 2344 |  Wofford
2087  Andrew Ball               =  -0.60      191  |   -0.10 1818 |   -0.50 2174 |   +0.55 1557 |  Richmond
2088  Jaylen Jones              =  -0.61      223  |   +0.75  968 |   -1.36 2894 |  -11.86 2668 |  Bethune-Cookman
2089  Ryan Williams             =  -0.61      133  |   +0.33 1346 |   -0.93 2594 |   -9.48 2475 |  Northeastern
2090  EESHER.SINGH.SARAI        =  -0.61      175  |   +0.46 1209 |   -1.07 2711 |  -13.52 2768 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Jake Holmes               =  -0.61      195  |   -0.03 1725 |   -0.58 2262 |   -8.37 2367 |  UC San Diego
2092  Amar Amkou                =  -0.61      229  |   -1.39 2891 |   +0.78  844 |   -1.03 1692 |  North Texas
2093  Japhet Moupadele          =  -0.62      197  |   -0.75 2409 |   +0.14 1500 |   -7.75 2317 |  Youngstown St.
2094  Khani Rooths              =  -0.62      272  |   -1.33 2847 |   +0.71  896 |   +4.72 1171 |  Oklahoma
2095  Carl Daughtery Jr.        =  -0.62      238  |   -0.38 2101 |   -0.24 1900 |   -1.48 1725 |  Kansas City
2096  Bryce Ford                =  -0.62      118  |   +0.34 1336 |   -0.96 2616 |   +6.38 1015 |  Arizona St.
2097  Connor Sevilla            =  -0.63      268  |   -0.13 1857 |   -0.49 2166 |   +4.08 1232 |  UC Davis
2098  Josh Akpovwa              =  -0.63      146  |   -1.19 2766 |   +0.57 1024 |  -20.52 3084 |  Texas Southern
2099  Christian Jones           =  -0.63      184  |   -1.05 2652 |   +0.43 1173 |   -7.19 2249 |  Long Beach St.
2100  Levi Valdo                =  -0.63      177  |   +0.07 1616 |   -0.69 2387 |   -9.35 2460 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Jayden Williams           =  -0.63      193  |   -0.52 2215 |   -0.11 1777 |   -5.09 2064 |  Ga. Southern
2102  Felipe Quinones           =  -0.63      385  |   +1.06  719 |   -1.70 3061 |   -3.34 1896 |  Fla. Atlantic
2103  Kase Wynott               =  -0.63      334  |   -0.01 1703 |   -0.62 2305 |   -4.89 2041 |  Idaho
2104  Colin Smith               =  -0.63      201  |   -0.81 2462 |   +0.17 1465 |   -5.96 2140 |  Northwestern
2105  Ethan Sage                =  -0.64      224  |   -0.18 1900 |   -0.46 2136 |   -1.10 1697 |  Belmont
2106  Jack Whitbourn            =  -0.64      231  |   +0.32 1364 |   -0.95 2608 |   +3.07 1310 |  Fordham
2107  Sam Donald                =  -0.64      390  |   +0.58 1116 |   -1.22 2817 |   -6.69 2208 |  Bellarmine
2108  Donovan Rakotonanahary    =  -0.64      223  |   -0.32 2038 |   -0.32 1985 |   -5.79 2131 |  Northern Ky.
2109  Mathis Courbon            =  -0.64      142  |   -1.04 2641 |   +0.40 1197 |   +9.61  743 |  Murray St.
2110  TJ Burch                  =  -0.64      269  |   -0.82 2478 |   +0.18 1451 |   -0.38 1635 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  JaVar Daniel              =  -0.64      110  |   +0.02 1660 |   -0.66 2350 |   -7.06 2237 |  Tarleton St.
2112  Darnez Slater             =  -0.64      144  |   -1.23 2790 |   +0.58 1010 |   -6.39 2181 |  Montana St.
2113  Kam Sanders               =  -0.64      416  |   +1.01  763 |   -1.66 3048 |   +0.49 1563 |  Air Force
2114  EJ Walker                 =  -0.65      230  |   +0.25 1438 |   -0.90 2561 |   +0.85 1521 |  Western Ky.
2115  Jeremiah Quigley          =  -0.65      387  |   +0.07 1613 |   -0.72 2395 |   -3.68 1939 |  Binghamton
2116  Kelvin Odih               =  -0.65      184  |   -0.66 2326 |   +0.01 1654 |   +1.61 1447 |  Fordham
2117  Tate Laczkowski           =  -0.65      276  |   -1.00 2609 |   +0.35 1250 |   -6.10 2147 |  Army West Point
2118  Deke Thompson             =  -0.65      335  |   -0.46 2170 |   -0.20 1854 |   -9.56 2482 |  Omaha
2119  Jaden Jackson             =  -0.66      389  |   +0.39 1289 |   -1.05 2688 |   +1.65 1446 |  Georgia St.
2120  Cauã Pacheco              =  -0.66      283  |   -0.32 2048 |   -0.33 1996 |   -5.15 2067 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Dre Kindell               =  -0.66      398  |   +0.50 1169 |   -1.16 2771 |   +0.03 1600 |  Drake
2122  Louis Hutchinson          =  -0.66      204  |   -0.12 1845 |   -0.54 2217 |  -12.55 2710 |  West Ga.
2123  Amaree Abram              =  -0.66      369  |   -1.12 2714 |   +0.46 1140 |   -2.48 1830 |  Drexel
2124  Zaxton King               =  -0.66      167  |   -1.53 2963 |   +0.87  768 |   -0.98 1686 |  Illinois St.
2125  Jaxon Richardson          =  -0.67      162  |   -0.07 1779 |   -0.60 2279 |   -1.81 1762 |  Alabama
2126  Christian Nitu            =  -0.67      199  |   -0.66 2327 |   -0.01 1668 |   +1.78 1437 |  McNeese
2127  Isaiah Rogers             =  -0.67      160  |   -0.00 1688 |   -0.67 2361 |   +4.96 1153 |  Stanford
2128  Mier Panoam               =  -0.67      363  |   +0.69 1014 |   -1.36 2896 |   -5.35 2085 |  UT Arlington
2129  Ivan Juric                =  -0.68      327  |   +0.50 1178 |   -1.17 2778 |   +0.68 1539 |  Penn St.
2130  KJ Torbert                =  -0.68      100  |   +0.86  871 |   -1.54 2991 |   -5.61 2114 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Aiden Disu                =  -0.68      294  |   -0.87 2513 |   +0.19 1444 |   -0.82 1668 |  Iona
2132  Dom Aekins                =  -0.68      330  |   -0.31 2031 |   -0.37 2044 |   -6.88 2222 |  Youngstown St.
2133  Alex Doyle                =  -0.69      236  |   +0.76  963 |   -1.44 2946 |  -13.70 2787 |  Stetson
2134  Hudson Franz              =  -0.69      367  |   -0.58 2268 |   -0.11 1773 |   -7.20 2252 |  Maine
2135  Chase Konieczny           =  -0.69      397  |   +0.94  820 |   -1.63 3040 |   -1.21 1703 |  FGCU
2136  Jordan Clark              =  -0.69      275  |   -1.29 2829 |   +0.60  995 |  -10.62 2573 |  Montana
2137  Cole Scherer              =  -0.69      268  |   -1.39 2892 |   +0.70  915 |  -10.59 2568 |  Eastern Wash.
2138  Alex Egbuonu              =  -0.69      105  |   -0.04 1737 |   -0.66 2344 |   +9.42  756 |  Marquette
2139  Andrew Nagy               =  -0.69      305  |   +0.68 1028 |   -1.37 2900 |   -7.70 2307 |  North Dakota St.
2140  Jah Hatchett              =  -0.70      323  |   -0.70 2365 |   +0.00 1659 |   -0.61 1655 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Noah Williams             =  -0.70      201  |   -1.56 2976 |   +0.87  775 |   -6.18 2158 |  Bradley
2142  Elliot Tulip              =  -0.70      128  |   -0.25 1970 |   -0.45 2128 |   -6.95 2228 |  Southern Miss.
2143  Viktor Alao               =  -0.70      121  |   -0.20 1928 |   -0.50 2175 |  -16.84 2957 |  N.C. Central
2144  Regimantas Ciunys         =  -0.70      148  |   -1.48 2941 |   +0.78  841 |  -13.09 2748 |  UMBC
2145  Mason Watkins             =  -0.71      327  |   -1.14 2732 |   +0.43 1164 |   -7.11 2242 |  North Florida
2146  Ben Brown                 =  -0.71      176  |   -1.09 2678 |   +0.38 1218 |   +1.14 1483 |  Dartmouth
2147  Yanis Ndjonga             =  -0.71      355  |   -0.62 2298 |   -0.09 1757 |   -9.89 2513 |  Southeastern La.
2148  Etienne Strothers         =  -0.71      285  |   -1.05 2647 |   +0.34 1271 |   -6.59 2199 |  Hampton
2149  Gediminas Alisas          =  -0.71      237  |   +0.75  974 |   -1.46 2958 |   -1.83 1764 |  SFA
2150  Carey Booth               =  -0.72      408  |   +0.42 1260 |   -1.14 2755 |   +0.60 1549 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Zyree Collins             =  -0.72      414  |   -0.98 2598 |   +0.26 1365 |   -5.78 2130 |  Austin Peay
2152  Eli Pippins               =  -0.72      324  |   -0.85 2501 |   +0.13 1504 |  -21.74 3117 |  Mississippi Val.
2153  Jaiden Martin             =  -0.72      208  |   +0.16 1517 |   -0.89 2553 |   -1.51 1730 |  Eastern Mich.
2154  Trey Lewis                =  -0.72      305  |   +0.10 1580 |   -0.82 2498 |   -8.75 2408 |  Ball St.
2155  Jeremiah Evans            =  -0.72      128  |   -1.28 2816 |   +0.55 1040 |  -10.85 2595 |  Louisiana
2156  Gabrielius Jokubauskas    =  -0.73      174  |   +0.42 1263 |   -1.15 2759 |   -7.80 2321 |  Northern Ky.
2157  Binael Basil              =  -0.73      174  |   -1.17 2754 |   +0.45 1151 |   -8.05 2351 |  A&M-Corpus Christi
2158  Todd Jones Jr.            =  -0.73      157  |   +0.12 1566 |   -0.85 2520 |   -9.24 2447 |  Louisiana
2159  Kevin Gad                 =  -0.73      120  |   +0.28 1400 |   -1.01 2662 |   +1.06 1494 |  Saint Mary's (CA)
2160  Josiah Lawson             =  -0.73      285  |   -0.54 2232 |   -0.19 1851 |   -0.98 1687 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Josiah Dotzler            =  -0.73      312  |   +0.00 1680 |   -0.74 2413 |   -3.54 1921 |  South Dakota
2162  Dalen Davis               =  -0.73      152  |   -1.36 2873 |   +0.63  967 |   -5.54 2106 |  Princeton
2163  Noah Otshudi              =  -0.73      403  |   -1.02 2626 |   +0.29 1335 |   +1.98 1420 |  Marshall
2164  Kaidon Rayfield           =  -0.74      163  |   -1.10 2694 |   +0.36 1234 |  -10.55 2561 |  Northern Colo.
2165  Chudi Dioramma            =  -0.74      193  |   -0.35 2069 |   -0.38 2063 |   +0.21 1583 |  CSU Bakersfield
2166  Mateen Rafiq              =  -0.74      245  |   -0.08 1787 |   -0.66 2352 |   -0.24 1623 |  Cornell
2167  Isaiah Kerr               =  -0.74      129  |   +0.45 1228 |   -1.19 2787 |   -1.13 1699 |  Hawaii
2168  Kingston McKoy            =  -0.74      316  |   -0.81 2468 |   +0.08 1582 |   -4.82 2034 |  Colgate
2169  Ashton Walker             =  -0.74      373  |   -1.14 2734 |   +0.40 1196 |   -9.75 2497 |  Monmouth
2170  Vince Dawson III          =  -0.74      310  |   +0.75  972 |   -1.49 2970 |   -6.78 2217 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Amani Lyles               =  -0.75      118  |   -0.97 2589 |   +0.23 1405 |   +6.12 1043 |  Cincinnati
2172  Dennis Evans              =  -0.75      196  |   -1.58 2987 |   +0.84  798 |   +7.93  876 |  Oregon St.
2173  Clayton Jewell            =  -0.75      101  |   -0.59 2280 |   -0.16 1814 |  -12.87 2729 |  Southeast Mo. St.
2174  Jayson Peterson           =  -0.75      202  |   -1.13 2721 |   +0.38 1212 |   -7.13 2244 |  UTSA
2175  Lance Carr                =  -0.75      251  |   -1.69 3030 |   +0.94  720 |  -15.25 2875 |  ULM
2176  Filip Radaković           =  -0.75      142  |   -1.12 2715 |   +0.37 1222 |   -1.95 1781 |  Lamar University
2177  Stefanos Spartalis        =  -0.76      431  |   -1.08 2670 |   +0.33 1277 |   -9.84 2508 |  Monmouth
2178  Robert Jennings           =  -0.76      139  |   -0.99 2601 |   +0.23 1404 |   +0.52 1559 |  Maryland
2179  Chike Ndefo               =  -0.76      137  |   -2.66 3229 |   +1.90  171 |   -1.57 1744 |  Towson
2180  O'Marion Harvey           =  -0.76      193  |   -0.10 1821 |   -0.66 2351 |  -10.34 2548 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Noah Mendy                =  -0.77      275  |   -0.59 2285 |   -0.18 1834 |   +0.17 1587 |  FIU
2182  Jalen Lyn                 =  -0.77      273  |   +0.72  993 |   -1.49 2967 |   -7.88 2331 |  Little Rock
2183  KiJan Robinson            =  -0.77      180  |   -0.76 2421 |   -0.01 1672 |   -5.63 2116 |  Binghamton
2184  Tyler Mason               =  -0.77      319  |   -1.06 2654 |   +0.28 1339 |  -16.19 2919 |  N.C. Central
2185  Isaiah Kalala             =  -0.78      126  |   -1.07 2660 |   +0.29 1321 |   -6.32 2175 |  Longwood
2186  George Natsvlishvili      =  -0.78      222  |   +0.29 1396 |   -1.07 2709 |   -9.50 2476 |  Winthrop
2187  Lucas Sekasi              =  -0.78      392  |   -0.59 2273 |   -0.20 1853 |   -9.75 2498 |  Quinnipiac
2188  Kellen Hampton            =  -0.78      102  |   +0.13 1556 |   -0.91 2572 |   -0.89 1673 |  Hawaii
2189  Kellen Robinson           =  -0.78      176  |   -0.30 2021 |   -0.49 2159 |   -9.23 2446 |  Lindenwood
2190  Ernest Shelton            =  -0.79      279  |   +0.49 1181 |   -1.28 2856 |   +9.83  728 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Mike Williams III         =  -0.79      108  |   -1.10 2690 |   +0.31 1297 |   +1.48 1462 |  Tulsa
2192  TJ Johnson                =  -0.79      324  |   -0.51 2210 |   -0.27 1932 |   -3.46 1913 |  VMI
2193  Aaron Clark               =  -0.79      337  |   +0.30 1385 |   -1.09 2720 |   -7.48 2283 |  Little Rock
2194  Josiah LeGree             =  -0.79      160  |   +0.33 1347 |   -1.12 2740 |   -8.47 2376 |  UTSA
2195  Jamese Jordan             =  -0.79      165  |   -0.84 2492 |   +0.05 1602 |  -14.05 2807 |  Norfolk St.
2196  Drew Steffe               =  -0.79      371  |   -0.39 2116 |   -0.40 2074 |   -6.29 2174 |  Buffalo
2197  Carl Parrish              =  -0.79      400  |   +0.34 1338 |   -1.13 2749 |   -7.64 2302 |  Presbyterian
2198  Will Lovings-Watts        =  -0.79      335  |   +0.70 1003 |   -1.50 2973 |  -12.38 2697 |  Chicago St.
2199  Neo Avdalas               =  -0.80      100  |   -0.14 1865 |   -0.66 2345 |   +2.31 1385 |  North Carolina
2200  Stefan Marjanovic         =  -0.80      131  |   -0.98 2594 |   +0.18 1453 |  -11.92 2673 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  EJ Ryans                  =  -0.80      356  |   +0.41 1269 |   -1.21 2816 |   +2.05 1406 |  South Dakota St.
2202  Bryce Adams               =  -0.80      114  |   -0.59 2279 |   -0.21 1866 |  -15.12 2868 |  South Carolina St.
2203  Raúl Villar               =  -0.80      299  |   +0.46 1211 |   -1.27 2845 |   -6.63 2204 |  Elon
2204  Hudson Ward               =  -0.81      262  |   +0.48 1190 |   -1.29 2860 |   -6.26 2170 |  Idaho
2205  Adam Oumiddoch            =  -0.81      121  |   +0.01 1669 |   -0.82 2500 |   +2.38 1379 |  Villanova
2206  Dionjahe Thomas           =  -0.81      153  |   -0.51 2207 |   -0.30 1955 |   -7.52 2286 |  Northwestern St.
2207  RJ Taylor                 =  -0.81      282  |   -0.02 1718 |   -0.79 2463 |  -17.31 2973 |  Oakland
2208  Jordan Pickett            =  -0.81      322  |   -0.95 2572 |   +0.13 1508 |   -6.58 2198 |  SIUE
2209  Tito Deng                 =  -0.81       99  |   -0.12 1842 |   -0.70 2391 |   -6.54 2194 |  Charleston So.
2210  Sherman Weatherspoon IV   =  -0.82      132  |   -1.16 2745 |   +0.34 1268 |   -3.94 1962 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Eric Mejia                =  -0.82      134  |   -0.58 2271 |   -0.24 1894 |   -5.69 2124 |  Fairfield
2212  Vukasin Todorovic         =  -0.82      115  |   -1.08 2665 |   +0.26 1375 |   -6.61 2202 |  Niagara
2213  CJ Jones                  =  -0.82      401  |   -1.08 2677 |   +0.26 1369 |   +1.70 1442 |  Pacific
2214  Kosy Akametu              =  -0.82      124  |   -0.72 2382 |   -0.10 1772 |   -9.35 2463 |  Iona
2215  Josiah Sabino             =  -0.82      401  |   -0.30 2027 |   -0.52 2195 |   -4.39 2004 |  Manhattan
2216  Dean Hogans               =  -0.83      144  |   -0.26 1987 |   -0.57 2242 |   -4.79 2029 |  American
2217  Isaiah Sullivan           =  -0.84      284  |   +0.11 1575 |   -0.94 2600 |   -3.91 1960 |  Delaware St.
2218  Belal El Shakery          =  -0.84      139  |   -0.07 1782 |   -0.76 2447 |  -19.66 3061 |  Oakland
2219  Jaevian Alston            =  -0.84      132  |   +0.08 1597 |   -0.92 2578 |   -9.04 2428 |  Coastal Carolina
2220  Hayden Johns              =  -0.84      195  |   -0.72 2379 |   -0.12 1786 |   -6.52 2192 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Alex Godley               =  -0.84      280  |   +0.27 1413 |   -1.11 2732 |   -7.25 2259 |  West Florida
2222  Afan Trnka                =  -0.85      230  |   -1.26 2803 |   +0.41 1184 |   -9.04 2427 |  Southern Ind.
2223  Alexander Daushvili       =  -0.85      241  |   -1.23 2792 |   +0.39 1204 |   -4.69 2024 |  VMI
2224  Kheni Briggs              =  -0.85      114  |   -0.33 2049 |   -0.52 2191 |  -12.94 2735 |  New Haven
2225  Gabriel Ferreira          =  -0.85      179  |   -0.87 2520 |   +0.03 1633 |  -10.50 2556 |  Radford
2226  Malek Gomma               =  -0.85      144  |   -0.54 2235 |   -0.31 1963 |   -2.24 1809 |  Utah
2227  Ryder Bradley             =  -0.85      355  |   +0.52 1158 |   -1.37 2901 |  -17.33 2974 |  Oakland
2228  Chancellor Perkins        =  -0.85      107  |   -0.48 2180 |   -0.38 2055 |  -11.18 2617 |  Grambling
2229  Victor Okojie             =  -0.85      411  |   -0.35 2068 |   -0.50 2176 |   -3.42 1907 |  UMass Lowell
2230  Jerry Guerrero            =  -0.86      153  |   +0.35 1325 |   -1.21 2808 |  -16.25 2923 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  DJ Hubbard                =  -0.86      350  |   -1.15 2741 |   +0.30 1317 |   -4.01 1966 |  Charleston So.
2232  Julius Clark              =  -0.86      148  |   -1.17 2749 |   +0.31 1295 |   -9.93 2515 |  North Ala.
2233  EJ Mosley                 =  -0.86      298  |   -0.27 1989 |   -0.60 2276 |   -7.57 2295 |  Purdue Fort Wayne
2234  Da'Mori Lytch             =  -0.86      202  |   -0.22 1951 |   -0.64 2327 |   -3.45 1910 |  App State
2235  Kole Hanson               =  -0.87      254  |   -1.13 2723 |   +0.26 1363 |  -11.81 2662 |  Holy Cross
2236  Markus Pastorcic-Straun   =  -0.87      184  |   +0.24 1446 |   -1.11 2734 |   -2.85 1859 |  IU Indy
2237  Javion Guy-King           =  -0.87      195  |   -1.02 2624 |   +0.14 1489 |   -6.37 2178 |  Ball St.
2238  Kade Sebastian            =  -0.87      177  |   -0.18 1905 |   -0.69 2383 |   -6.61 2201 |  American
2239  Karon Boyd                =  -0.87      412  |   -0.38 2106 |   -0.49 2161 |   -7.59 2298 |  Mercer
2240  Thomas Allard             =  -0.87      365  |   -0.07 1776 |   -0.81 2484 |   +2.51 1366 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Lionel Larvadain          =  -0.87      157  |   -1.66 3013 |   +0.78  840 |  -21.13 3104 |  Southern U.
2242  Terrell Wright            =  -0.88      201  |   -1.06 2656 |   +0.19 1447 |   -6.78 2216 |  UTRGV
2243  Thomas Batties II         =  -0.88      330  |   -1.10 2691 |   +0.22 1410 |  -10.20 2539 |  Harvard
2244  Carl Thompson III         =  -0.88      185  |   -0.41 2125 |   -0.47 2144 |   -8.73 2405 |  Purdue Fort Wayne
2245  ND Okafor                 =  -0.88      156  |   -1.22 2785 |   +0.34 1260 |   +3.56 1270 |  Mississippi St.
2246  Maleek Arington           =  -0.88      223  |   -0.13 1852 |   -0.75 2432 |   +7.41  931 |  Seattle U
2247  Mikkel Tyne               =  -0.88      274  |   +0.55 1140 |   -1.43 2935 |   -6.09 2145 |  Buffalo
2248  Xavier Thomas             =  -0.88      300  |   -1.93 3104 |   +1.04  641 |   -8.66 2398 |  Saint Peter's
2249  Sebastian Hartmann        =  -0.88      306  |   -0.75 2412 |   -0.13 1791 |   -0.13 1613 |  Kansas City
2250  Isaiah Langham            =  -0.88      210  |   -0.13 1855 |   -0.75 2434 |   -4.57 2020 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Ian Imegwu                =  -0.88      115  |   -0.35 2067 |   -0.53 2207 |   -4.16 1984 |  Cornell
2252  Braden Housley            =  -0.88      242  |   -0.20 1923 |   -0.69 2381 |   -3.62 1927 |  Utah Valley
2253  EJ Smith                  =  -0.89      169  |   +0.56 1128 |   -1.45 2951 |  -10.26 2542 |  Presbyterian
2254  Josh Ojianwuna            =  -0.89      116  |   -0.04 1739 |   -0.85 2526 |   +1.49 1459 |  Ohio St.
2255  Ty Davis                  =  -0.89      300  |   +0.79  923 |   -1.68 3057 |   -3.63 1929 |  Samford
2256  Jermaurhiyun Anderson     =  -0.89      127  |   -1.21 2773 |   +0.32 1289 |  -10.12 2533 |  UNC Asheville
2257  Jacob Furphy              =  -0.89      138  |   -0.38 2105 |   -0.51 2181 |   +3.37 1290 |  Boston College
2258  Alec Squires              =  -0.89      171  |   -0.20 1931 |   -0.69 2380 |   +1.12 1486 |  South Dakota St.
2259  John Broom                =  -0.89      349  |   +1.52  462 |   -2.41 3215 |   -0.86 1671 |  Vermont
2260  Isaiah Buckley            =  -0.89      145  |   -0.83 2483 |   -0.06 1724 |  -17.09 2965 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Kendrick De Luna          =  -0.89      186  |   -1.05 2649 |   +0.16 1480 |   -1.70 1754 |  Cal St. Fullerton
2262  Matthew Zobrist           =  -0.89      183  |   +0.14 1553 |   -1.03 2674 |   -3.40 1902 |  Belmont
2263  Bencao Vungo              =  -0.90      380  |   -0.53 2221 |   -0.38 2052 |  -17.68 2990 |  Texas Southern
2264  Kilian Brockhoff          =  -0.90      136  |   -1.01 2616 |   +0.11 1546 |   -4.40 2006 |  Eastern Mich.
2265  Shamiere Green            =  -0.91      317  |   -1.65 3010 |   +0.75  868 |   -7.70 2309 |  Lindenwood
2266  JJ Chaikovsky             =  -0.91      139  |   +0.07 1615 |   -0.97 2624 |   -9.03 2425 |  Long Beach St.
2267  Bastien Rieber            =  -0.91      376  |   +0.04 1644 |   -0.95 2605 |   -5.51 2103 |  Niagara
2268  Terry Coner Jr.           =  -0.91      371  |   +0.18 1498 |   -1.09 2722 |   -7.02 2233 |  California Baptist
2269  Augusto Cassia            =  -0.91      236  |   -2.03 3140 |   +1.12  588 |   +2.52 1364 |  UTEP
2270  Demari Williams           =  -0.91      107  |   +0.12 1569 |   -1.03 2670 |   -8.47 2375 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Clem Edomwonyin           =  -0.91      246  |   -0.87 2512 |   -0.04 1704 |   -3.90 1958 |  Drexel
2272  Nikas Stuknys             =  -0.91      210  |   +0.72  990 |   -1.63 3036 |   -5.08 2063 |  UT Martin
2273  Brian Amuneke             =  -0.91      383  |   +0.98  782 |   -1.89 3124 |   -1.55 1742 |  Fresno St.
2274  Alexander Lesburt Jr.     =  -0.92      388  |   -0.44 2148 |   -0.48 2152 |   -4.06 1973 |  Merrimack
2275  Niko Abusara              =  -0.92      197  |   +0.13 1561 |   -1.05 2686 |   -4.93 2044 |  Dartmouth
2276  Dalman Alexander          =  -0.92      229  |   -1.39 2889 |   +0.46 1136 |   -8.52 2383 |  Morehead St.
2277  Dwayne Wimbley, Jr.       =  -0.92      360  |   -1.46 2930 |   +0.54 1055 |   -0.74 1664 |  Massachusetts
2278  KJ Martin Jr.             =  -0.93      256  |   -0.26 1980 |   -0.67 2360 |   +2.20 1390 |  San Jose St.
2279  Brandon Hall              =  -0.93      107  |   -0.00 1686 |   -0.92 2582 |   -0.63 1658 |  Duquesne
2280  Ronald Jessamy            =  -0.93      164  |   -0.56 2254 |   -0.36 2030 |   +8.29  838 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Carson Vis                =  -0.93      371  |   -0.17 1887 |   -0.76 2440 |   -7.80 2322 |  UNI
2282  De'Vion Lavergne          =  -0.93      289  |   -1.21 2778 |   +0.28 1336 |   -8.59 2390 |  Louisiana
2283  Amare Hereford            =  -0.93      400  |   +0.17 1514 |   -1.09 2725 |  -14.66 2848 |  Milwaukee
2284  Lureon Walker             =  -0.93      115  |   -1.17 2750 |   +0.24 1388 |  -13.63 2782 |  Monmouth
2285  Joseph Hunter             =  -0.93      142  |   +0.19 1487 |   -1.12 2742 |  -21.38 3109 |  Southern U.
2286  Eli DeLaurier             =  -0.93      168  |   -0.09 1812 |   -0.84 2512 |   -4.82 2033 |  East Carolina
2287  Jerimiyah Smith           =  -0.93      139  |   -0.34 2055 |   -0.59 2270 |   -7.47 2280 |  UT Arlington
2288  Taison Chatman            =  -0.93      317  |   -0.18 1902 |   -0.75 2436 |   -0.20 1620 |  Utah
2289  Anthony Ruffolo           =  -0.93      420  |   -0.24 1963 |   -0.69 2388 |   -3.41 1905 |  Charleston So.
2290  David Fuchs               =  -0.93      228  |   -0.97 2585 |   +0.04 1621 |   -2.48 1828 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Rickey Paulding III       =  -0.94      130  |   -1.01 2622 |   +0.08 1575 |   -7.39 2272 |  Drexel
2292  Kevin de Kovachich        =  -0.94      117  |   -0.73 2388 |   -0.20 1858 |   -6.47 2188 |  Middle Tenn.
2293  TJ Robinson               =  -0.94      280  |   -0.04 1742 |   -0.90 2563 |   -3.30 1888 |  Longwood
2294  Caden Diggs               =  -0.94      120  |   +0.25 1432 |   -1.19 2793 |  -10.04 2525 |  Troy
2295  Mathok Majok              =  -0.95      128  |   -0.45 2164 |   -0.49 2167 |   -9.21 2445 |  Charleston So.
2296  Connor Lyons              =  -0.95      120  |   -1.11 2703 |   +0.16 1477 |  -14.03 2805 |  Bryant
2297  Nick Coval                =  -0.95      111  |   -1.63 3006 |   +0.68  927 |   +2.54 1361 |  Davidson
2298  Jaylen Hunter-Coleman     =  -0.95      142  |   -0.38 2102 |   -0.57 2249 |   -5.37 2088 |  San Francisco
2299  Max Langenfeld            =  -0.95      299  |   -0.05 1758 |   -0.90 2562 |   -3.07 1872 |  Evansville
2300  Isaiah Walter             =  -0.95      350  |   -0.07 1778 |   -0.88 2552 |   -4.06 1971 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Alex Bruskotter           =  -0.95      162  |   -1.00 2606 |   +0.05 1606 |  -14.14 2815 |  Cleveland St.
2302  Jaiden Haynes             =  -0.95      357  |   -0.54 2233 |   -0.41 2093 |   -6.68 2207 |  Youngstown St.
2303  Mayar Wol                 =  -0.96      144  |   -1.26 2802 |   +0.30 1315 |   +1.59 1449 |  Seton Hall
2304  DJ Shine                  =  -0.96      334  |   -0.64 2311 |   -0.32 1982 |   -6.83 2220 |  West Florida
2305  Donovan Hunter            =  -0.96      193  |   +0.15 1542 |   -1.11 2731 |  -12.90 2731 |  Southern Ind.
2306  Jordyn Kee                =  -0.96      151  |   -1.20 2772 |   +0.24 1387 |   -9.81 2506 |  Radford
2307  Chris Komin               =  -0.96      350  |   +0.63 1071 |   -1.59 3015 |  -12.30 2690 |  Northern Ariz.
2308  Kevin Paul Jr.            =  -0.96      203  |   +0.16 1521 |   -1.13 2747 |  -11.55 2643 |  Alabama A&M
2309  Tey Barbour               =  -0.96      320  |   -0.11 1836 |   -0.85 2525 |   -9.95 2519 |  Harvard
2310  Yuto Yamanouchi-Williams  =  -0.97      166  |   -1.37 2878 |   +0.40 1195 |  -11.83 2667 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Lenni Kunzewitsch         =  -0.97      214  |   +0.93  829 |   -1.90 3125 |   -5.08 2062 |  South Alabama
2312  Peyton Heiss              =  -0.97      238  |   -0.85 2496 |   -0.12 1784 |   -2.87 1862 |  IU Indy
2313  Kyler D'Augustino         =  -0.97      150  |   -1.10 2689 |   +0.12 1521 |   -1.40 1715 |  Ohio
2314  Isaiah Carroll            =  -0.97      136  |   -1.45 2924 |   +0.48 1118 |   -3.25 1884 |  Penn
2315  Osiris Grady              =  -0.97      262  |   -0.62 2303 |   -0.35 2016 |   -8.70 2404 |  Sacramento St.
2316  Anthony Robinson          =  -0.97      286  |   +0.77  950 |   -1.74 3073 |   +3.03 1311 |  Pepperdine
2317  Kenyon Goodin             =  -0.98      363  |   -0.75 2405 |   -0.23 1886 |   -7.30 2262 |  Bellarmine
2318  Willan Marie-Anais        =  -0.98      230  |   -0.48 2182 |   -0.50 2172 |   -4.96 2049 |  Abilene Christian
2319  Jack Riley                =  -0.98      312  |   -0.75 2407 |   -0.23 1885 |  -10.56 2564 |  Western Ill.
2320  Randall Pettus II         =  -0.98      342  |   -0.35 2066 |   -0.63 2317 |   -6.75 2212 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Leif Moeller              =  -0.98      286  |   -0.76 2419 |   -0.22 1880 |   +1.82 1435 |  UTEP
2322  Leon Horner               =  -0.98      314  |   +1.35  551 |   -2.33 3204 |   -5.02 2056 |  Jacksonville St.
2323  Mason Nicholson           =  -0.98      154  |   -0.27 1997 |   -0.71 2393 |   -6.15 2154 |  Georgia St.
2324  Jack Collins              =  -0.99      424  |   -1.46 2928 |   +0.47 1125 |  -10.00 2522 |  Monmouth
2325  Sean Stewart              =  -0.99      125  |   -0.46 2171 |   -0.53 2202 |   +1.89 1430 |  Oregon
2326  Julian Adigun             =  -0.99      107  |   -0.87 2517 |   -0.12 1785 |  -14.52 2841 |  Harvard
2327  ArDarius Grayson          =  -0.99      294  |   +0.60 1092 |   -1.59 3013 |  -14.01 2802 |  Weber St.
2328  Matija Samar              =  -0.99      222  |   +0.17 1510 |   -1.17 2774 |   -0.42 1641 |  Kansas City
2329  Brandon Stores Jr.        =  -0.99      300  |   -1.45 2926 |   +0.46 1142 |  -11.72 2654 |  NJIT
2330  Carson Schwieger          =  -0.99      177  |   -0.46 2169 |   -0.54 2210 |   -0.94 1679 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Aidan Able                =  -1.00      368  |   -1.36 2871 |   +0.36 1233 |  -11.44 2633 |  UMBC
2332  Ethan Connery             =  -1.00      261  |   +0.44 1239 |   -1.44 2942 |   -7.82 2324 |  William & Mary
2333  Carter Hopoi              =  -1.00      308  |   -1.28 2819 |   +0.29 1334 |   +2.07 1404 |  Valparaiso
2334  Rashaan Mbemba            =  -1.00      217  |   -0.23 1956 |   -0.76 2445 |   -3.33 1894 |  Colorado St.
2335  John Squire               =  -1.00      330  |   -0.66 2334 |   -0.33 1998 |   -4.98 2053 |  New Hampshire
2336  Jose Roberto Tanchyn      =  -1.00      253  |   -1.79 3058 |   +0.79  838 |   -1.26 1707 |  San Diego
2337  Jaylan Ouwinga            =  -1.00      377  |   -0.56 2247 |   -0.44 2119 |   -3.48 1915 |  Toledo
2338  Chance Puryear            =  -1.01      289  |   +0.19 1482 |   -1.20 2804 |   -9.25 2453 |  Indiana St.
2339  Jordan Briggs             =  -1.01      214  |   -0.67 2336 |   -0.35 2009 |  -15.93 2905 |  Detroit Mercy
2340  Alex Kazanecki            =  -1.01      122  |   -0.68 2350 |   -0.33 1991 |   -6.23 2167 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  JJ Gray                   =  -1.01      189  |   +0.33 1345 |   -1.34 2885 |  -11.35 2629 |  Long Beach St.
2342  Jayden Teat               =  -1.01      265  |   -0.45 2159 |   -0.56 2240 |  -10.68 2580 |  Le Moyne
2343  AJ Patterson              =  -1.01      179  |   -0.74 2401 |   -0.27 1926 |   -2.65 1839 |  Air Force
2344  Thomas Zorbas             =  -1.02      134  |   -0.60 2287 |   -0.42 2099 |  -11.51 2639 |  Oral Roberts
2345  Carmelo Adkins            =  -1.02      350  |   -0.10 1817 |   -0.91 2575 |   -0.47 1643 |  Rice
2346  Oswin Erhunmwunse         =  -1.02      192  |   -0.70 2364 |   -0.32 1977 |   +1.54 1455 |  Creighton
2347  Caleb Zhu                 =  -1.03      136  |   -1.12 2709 |   +0.09 1567 |   -9.27 2456 |  Elon
2348  Evan Ramsey               =  -1.03      216  |   -0.35 2065 |   -0.68 2371 |   -7.95 2339 |  Wofford
2349  Gerlouis Tokody           =  -1.03      119  |   -1.81 3065 |   +0.78  843 |  -24.91 3170 |  UMES
2350  KaiMani Murdock           =  -1.03      173  |   -2.21 3184 |   +1.18  548 |  -11.47 2635 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Ryan Curry                =  -1.03      387  |   -0.05 1753 |   -0.99 2633 |   -6.16 2156 |  Army West Point
2352  Deuce Drake               =  -1.04      123  |   +0.38 1304 |   -1.42 2926 |   -5.65 2119 |  Temple
2353  Anthony Isaac Jr.         =  -1.04      260  |   -0.87 2521 |   -0.17 1821 |   -9.41 2468 |  Purdue Fort Wayne
2354  Ethan Greenberg           =  -1.04      216  |   +1.05  727 |   -2.09 3169 |   -1.82 1763 |  Air Force
2355  Tarris Bouie              =  -1.04      101  |   -0.86 2502 |   -0.19 1846 |   -2.01 1788 |  Alabama
2356  Eltramon Smith            =  -1.04      386  |   -0.16 1877 |   -0.88 2551 |   -4.48 2013 |  Ga. Southern
2357  Jadin Collins-Roberts     =  -1.05      342  |   -1.93 3106 |   +0.89  761 |   -7.32 2267 |  Marist
2358  Colby Garland             =  -1.05      308  |   -0.57 2259 |   -0.48 2151 |   -1.94 1777 |  Georgia Tech
2359  DeVontes Cobbs            =  -1.05      138  |   -0.39 2112 |   -0.66 2346 |  -14.21 2821 |  Alabama A&M
2360  Thiago Sucatzky           =  -1.05      324  |   +0.57 1126 |   -1.62 3029 |  -16.72 2948 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Chuck Hare                =  -1.05      188  |   -0.45 2157 |   -0.60 2281 |  -14.04 2806 |  Holy Cross
2362  Max Frazier               =  -1.05      321  |   -1.40 2895 |   +0.35 1258 |   -9.47 2474 |  Hampton
2363  Kareem Watson             =  -1.06      252  |   -0.39 2111 |   -0.67 2358 |  -15.06 2864 |  Wagner
2364  Ante Beljan               =  -1.06      150  |   +0.39 1297 |   -1.44 2947 |   -8.44 2373 |  UNC Greensboro
2365  Veniamin Abosi            =  -1.07      197  |   -2.06 3148 |   +0.99  690 |   +0.19 1584 |  UC Davis
2366  Michael Eley              =  -1.07      255  |   -0.86 2507 |   -0.21 1862 |  -23.36 3148 |  Prairie View
2367  Jae'Coby Osborne          =  -1.07      299  |   -0.89 2535 |   -0.17 1833 |   -7.88 2330 |  New Mexico St.
2368  Aaron Womack III          =  -1.07      285  |   -0.69 2360 |   -0.37 2049 |  -15.63 2895 |  Milwaukee
2369  Musa Sagnia               =  -1.07      133  |   -0.87 2514 |   -0.20 1857 |   +2.41 1375 |  Virginia Tech
2370  Hunter Carter             =  -1.07      187  |   -1.10 2696 |   +0.03 1632 |  -11.31 2625 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Thomas Ndong              =  -1.07      120  |   -0.04 1744 |   -1.04 2679 |   -0.40 1638 |  Saint Mary's (CA)
2372  Zavier Fitch              =  -1.08      225  |   -0.49 2188 |   -0.59 2266 |  -11.42 2631 |  UNC Greensboro
2373  Ralfs Rudusans            =  -1.08      126  |   -0.76 2417 |   -0.32 1983 |   -9.80 2502 |  Lehigh
2374  Isaiah Manning            =  -1.08      222  |   -1.10 2700 |   +0.02 1634 |   -9.56 2481 |  Western Caro.
2375  Hugo Tidare               =  -1.08      304  |   +0.44 1250 |   -1.52 2977 |   -9.24 2448 |  Lipscomb
2376  Robert Davis Jr.          =  -1.08      293  |   +0.52 1159 |   -1.60 3022 |   -8.03 2347 |  Troy
2377  Ore Odutayo               =  -1.08      287  |   -1.30 2832 |   +0.21 1412 |   -1.95 1780 |  Iona
2378  Cameron Ward              =  -1.08      233  |   -0.05 1761 |   -1.03 2676 |   +7.00  960 |  Michigan St.
2379  Jake Blackburn            =  -1.09      149  |   -0.46 2168 |   -0.63 2309 |   -7.34 2269 |  Binghamton
2380  Jalyke Gaines-Wyatt       =  -1.09      441  |   -0.29 2016 |   -0.79 2466 |   -8.60 2391 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Jaden Schutt              =  -1.09      416  |   -0.96 2579 |   -0.13 1790 |   -1.46 1724 |  Kansas St.
2382  Anthony Parker            =  -1.09      335  |   -1.27 2811 |   +0.18 1452 |   -5.69 2126 |  Delaware St.
2383  Truman Claytor IV         =  -1.09      477  |   -1.40 2898 |   +0.31 1301 |   -4.38 2002 |  Ga. Southern
2384  Teshaun Steele            =  -1.09      371  |   -1.30 2833 |   +0.20 1422 |  -10.36 2550 |  New Haven
2385  Makhai Valentine          =  -1.10      304  |   -0.96 2578 |   -0.14 1797 |   +8.02  869 |  George Mason
2386  Rich Barron               =  -1.10      151  |   -0.85 2497 |   -0.25 1901 |   -9.36 2464 |  Toledo
2387  Cameron Williams          =  -1.10      172  |   -0.23 1954 |   -0.87 2540 |   -3.76 1949 |  Kent St.
2388  Bishop Boswell            =  -1.10      236  |   -0.67 2343 |   -0.43 2107 |   -2.53 1833 |  Maryland
2389  Brady Shoulders           =  -1.10      410  |   -0.37 2091 |   -0.73 2411 |   -9.58 2484 |  Mercer
2390  Will Shortt               =  -1.10      181  |   -0.63 2306 |   -0.47 2147 |   -9.94 2517 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Karmani Gregory           =  -1.11      305  |   -1.58 2985 |   +0.47 1121 |   -5.26 2075 |  Indiana St.
2392  Jalen Harper              =  -1.11      155  |   -0.09 1805 |   -1.01 2665 |   +2.60 1355 |  Rhode Island
2393  Nehemiah Turner           =  -1.11      154  |   -0.73 2389 |   -0.38 2056 |  -16.08 2916 |  Jacksonville
2394  Brenden Moss              =  -1.11      145  |   -0.98 2596 |   -0.13 1789 |   -4.43 2010 |  Kent St.
2395  Tyler Thompson            =  -1.11      265  |   -0.85 2499 |   -0.26 1914 |  -11.67 2651 |  Montana
2396  Davion Cunningham         =  -1.11      119  |   -0.12 1839 |   -1.00 2649 |  -10.62 2574 |  Morehead St.
2397  Sir Mohammed              =  -1.11      134  |   -1.06 2657 |   -0.05 1716 |   -3.87 1956 |  Penn
2398  Tony Duckett              =  -1.12      295  |   -0.19 1917 |   -0.92 2581 |   -6.66 2205 |  UC Riverside
2399  Noah Amenhauser           =  -1.12      231  |   +0.40 1282 |   -1.52 2979 |   -9.43 2470 |  Long Beach St.
2400  Daquan Davis              =  -1.12      395  |   -0.86 2506 |   -0.26 1917 |  -12.68 2717 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Dylan Faulkner            =  -1.12      353  |   +0.18 1490 |   -1.30 2872 |   -0.34 1631 |  Clemson
2402  Jordan Brathwaite         =  -1.12      297  |   -0.92 2553 |   -0.21 1860 |   -8.62 2395 |  Yale
2403  Ross Candelino            =  -1.12      439  |   -0.01 1702 |   -1.11 2736 |   -1.85 1766 |  Fresno St.
2404  Dani Pounds               =  -1.13      199  |   -1.98 3127 |   +0.85  785 |  -10.99 2605 |  Louisiana
2405  Harrison Pickett          =  -1.13      122  |   -1.55 2971 |   +0.42 1179 |  -34.88 3248 |  Ark.-Pine Bluff
2406  Christopher Parker        =  -1.13      187  |   -2.45 3214 |   +1.32  456 |   -8.92 2420 |  South Carolina St.
2407  Josh Baldwin              =  -1.13      277  |   -0.10 1815 |   -1.03 2671 |   -7.53 2287 |  William & Mary
2408  Cameron Brown             =  -1.13      162  |   -0.66 2328 |   -0.47 2142 |  -11.69 2652 |  Little Rock
2409  Ayomi Odetoyinbo          =  -1.13      112  |   -1.41 2901 |   +0.28 1343 |  -11.82 2665 |  Colgate
2410  Holden Pierre-Louis       =  -1.13      132  |   -1.10 2699 |   -0.03 1690 |  -17.86 2998 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Easton Reagan             =  -1.13      246  |   -1.36 2872 |   +0.23 1400 |   -7.96 2340 |  UC Riverside
2412  Travis Torain             =  -1.13      372  |   +0.42 1258 |   -1.56 3002 |  -11.50 2637 |  FDU
2413  Justin Burns              =  -1.13      160  |   -0.77 2429 |   -0.36 2032 |   -0.81 1667 |  Drake
2414  David Wilson              =  -1.14      209  |   -1.33 2846 |   +0.19 1438 |   -9.40 2466 |  SIUE
2415  Louis Bond                =  -1.14      463  |   +0.80  921 |   -1.93 3136 |   -4.76 2027 |  Northeastern
2416  Steele Venters            =  -1.14      278  |   +0.63 1069 |   -1.77 3081 |   -0.83 1669 |  Washington
2417  Mike White                =  -1.14      198  |   +0.23 1457 |   -1.37 2899 |  -17.79 2996 |  ULM
2418  Seifeldin Hendawy         =  -1.14      337  |   -0.11 1832 |   -1.03 2673 |  -10.59 2569 |  Winthrop
2419  Leo Beath                 =  -1.14      288  |   +0.16 1525 |   -1.30 2870 |   -7.93 2335 |  UC San Diego
2420  Samuel Hincapie           =  -1.14      352  |   -0.05 1759 |   -1.09 2723 |   -7.09 2239 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Stephen Osei              =  -1.15      125  |   -1.08 2668 |   -0.07 1729 |  -16.65 2943 |  Monmouth
2422  Adrian Petkovic           =  -1.15      155  |   -0.78 2444 |   -0.37 2038 |   -3.86 1954 |  Drexel
2423  Miles Goodman             =  -1.15      124  |   -0.21 1942 |   -0.94 2597 |   -9.21 2443 |  UT Arlington
2424  Casmir Chavis             =  -1.16      354  |   -1.82 3073 |   +0.67  935 |   -1.02 1691 |  North Texas
2425  Malachi Johnson           =  -1.16      305  |   -0.92 2556 |   -0.24 1893 |  -12.44 2704 |  Idaho St.
2426  Melakih Cunningham        =  -1.16      253  |   -0.21 1941 |   -0.94 2601 |  -10.92 2599 |  Missouri St.
2427  Cameron Love              =  -1.16      142  |   +0.24 1443 |   -1.40 2916 |   -2.76 1848 |  Kansas City
2428  Landyn Colyer             =  -1.16      218  |   -1.42 2912 |   +0.26 1370 |   -6.21 2165 |  Middle Tenn.
2429  Tomas Valentiny           =  -1.17      153  |   -1.71 3039 |   +0.54 1051 |   +1.29 1470 |  Stony Brook
2430  Alex Constanza            =  -1.17      189  |   +0.31 1374 |   -1.48 2962 |   +0.83 1528 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Ray Adams                 =  -1.17      125  |   -0.24 1967 |   -0.93 2588 |   +2.95 1321 |  Seattle U
2432  Kaleb Siler               =  -1.17      206  |   -1.09 2684 |   -0.08 1747 |   -5.83 2133 |  Middle Tenn.
2433  Ian Smikle                =  -1.17      167  |   +0.02 1658 |   -1.19 2794 |  -10.97 2604 |  UNI
2434  Trey Pettigrew            =  -1.18      161  |   -1.13 2722 |   -0.05 1708 |  -16.89 2958 |  Morgan St.
2435  Brandon Hardy             =  -1.18      342  |   -0.24 1960 |   -0.94 2598 |   -6.76 2213 |  Grambling
2436  Ousseynou Sambe           =  -1.18      158  |   -0.80 2458 |   -0.38 2050 |   -7.10 2240 |  UT Martin
2437  JT Rock                   =  -1.18      105  |   -0.32 2037 |   -0.87 2538 |   -7.83 2326 |  Kansas St.
2438  Phillip Tillman           =  -1.18      367  |   -1.16 2742 |   -0.03 1688 |  -16.63 2940 |  ULM
2439  Kerrington Kiel           =  -1.18      327  |   -0.03 1732 |   -1.15 2763 |   -6.95 2229 |  Troy
2440  Antoine Almuttar          =  -1.19      286  |   -0.55 2240 |   -0.64 2324 |   -7.51 2285 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Yohandry Ortiz            =  -1.19      150  |   -0.23 1953 |   -0.96 2612 |  -16.73 2949 |  LSU New Orleans
2442  Jace Posey                =  -1.19      330  |   +0.16 1526 |   -1.34 2889 |   -5.39 2092 |  UTRGV
2443  Martins Kilups            =  -1.19      143  |   +0.25 1434 |   -1.44 2949 |  -12.36 2694 |  Oral Roberts
2444  Jaelon Germany            =  -1.19      337  |   -0.90 2542 |   -0.29 1947 |  -11.64 2648 |  Holy Cross
2445  Sebastian Robinson        =  -1.19      215  |   +0.48 1189 |   -1.68 3056 |   -8.67 2400 |  A&M-Corpus Christi
2446  Magnus Entenmann          =  -1.20      333  |   +0.33 1340 |   -1.53 2985 |  -17.46 2980 |  Stetson
2447  Lucas Scroggins           =  -1.20      181  |   -0.91 2548 |   -0.29 1948 |   +0.84 1526 |  UIC
2448  Gage Howard               =  -1.20      144  |   -0.86 2510 |   -0.34 1999 |  -13.94 2797 |  Loyola Maryland
2449  Hunter Te Ratana          =  -1.20      192  |   -1.10 2688 |   -0.10 1770 |  -18.14 3015 |  Mercyhurst
2450  Ben Ndour                 =  -1.20      248  |   -2.47 3217 |   +1.27  488 |  -20.54 3086 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Mateo Esmeraldo           =  -1.20      491  |   +0.23 1453 |   -1.43 2937 |   -8.80 2410 |  Lipscomb
2452  Lewis Walker              =  -1.20      171  |   +0.63 1073 |   -1.83 3107 |   +0.94 1513 |  UCF
2453  Peter Da Cruz             =  -1.21      180  |   -1.84 3078 |   +0.64  958 |  -10.89 2598 |  Hampton
2454  Gavin Griffiths           =  -1.21      379  |   -0.19 1915 |   -1.02 2667 |   -2.27 1813 |  Temple
2455  Kenyon Aguino             =  -1.21      130  |   -1.21 2779 |   +0.01 1655 |  -14.11 2813 |  Montana
2456  Hunter Vaughn             =  -1.21      175  |   -1.19 2764 |   -0.02 1680 |   -9.13 2436 |  Western Ill.
2457  Isaiah Brown              =  -1.21      121  |   +0.21 1472 |   -1.42 2928 |  -14.63 2846 |  North Florida
2458  Jaylon Johnson            =  -1.21      150  |   -1.35 2865 |   +0.14 1493 |  -12.30 2689 |  UNC Asheville
2459  Shadrak Lasu              =  -1.21      196  |   -1.35 2862 |   +0.14 1502 |  -11.22 2619 |  Eastern Ky.
2460  Ja'Corey Lipkins          =  -1.22      293  |   -1.11 2706 |   -0.10 1767 |   -9.63 2487 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  SIMMMARTEN.SAADI          =  -1.22      150  |   +0.21 1474 |   -1.42 2931 |  -11.27 2623 |  Central Ark.
2462  Jaylen Peterson           =  -1.22      373  |   -0.65 2318 |   -0.56 2241 |   -9.39 2465 |  Presbyterian
2463  Jayden Cooper             =  -1.22      242  |   -1.35 2864 |   +0.13 1503 |   -3.28 1886 |  ETSU
2464  DeAndre Lewis             =  -1.22      171  |   -0.70 2369 |   -0.51 2189 |   -9.57 2483 |  Purdue Fort Wayne
2465  Anthony Finkley           =  -1.22      291  |   -1.01 2617 |   -0.21 1863 |   -7.04 2235 |  La Salle
2466  Brandin Cummings          =  -1.23      159  |   -0.00 1693 |   -1.22 2819 |   -5.64 2117 |  Memphis
2467  Jaden Newell              =  -1.23      138  |   +0.12 1568 |   -1.34 2888 |  -22.39 3128 |  Jacksonville
2468  Andre Mills               =  -1.23      252  |   -0.36 2080 |   -0.87 2536 |   +1.10 1491 |  Maryland
2469  Jack Medalie              =  -1.23      150  |   -1.09 2682 |   -0.14 1796 |  -13.53 2770 |  Stonehill
2470  Maurice Vassel            =  -1.23      148  |   -1.40 2897 |   +0.17 1468 |  -19.56 3058 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Johann Pautsch            =  -1.23      174  |   -0.17 1888 |   -1.06 2704 |  -13.56 2772 |  Southern Ind.
2472  Tristan Gross             =  -1.23      320  |   -1.67 3018 |   +0.44 1161 |   -8.86 2414 |  Radford
2473  Carson Smith              =  -1.23      115  |   +0.30 1379 |   -1.53 2988 |  -14.58 2844 |  North Dakota St.
2474  Treysen Eaglestaff        =  -1.23      201  |   -0.03 1733 |   -1.20 2800 |   -9.43 2469 |  UC San Diego
2475  Omer Mayer                =  -1.23      173  |   -2.07 3153 |   +0.84  796 |   -0.89 1674 |  Purdue
2476  Jaylen Cross              =  -1.23      369  |   -0.18 1904 |   -1.05 2696 |   -5.06 2060 |  Coastal Carolina
2477  Aidan Braccia             =  -1.24      124  |   -0.83 2479 |   -0.41 2083 |   -5.24 2074 |  San Francisco
2478  Garrett Shoemaker         =  -1.24      310  |   +1.07  714 |   -2.31 3201 |  -12.02 2678 |  Southeastern La.
2479  Roi Behar                 =  -1.24      333  |   -1.09 2679 |   -0.15 1811 |   -8.65 2397 |  Bryant
2480  Sean Blake                =  -1.24      307  |   -1.34 2853 |   +0.10 1556 |   -9.26 2454 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Jonny Jordan Jr.          =  -1.24      353  |   -0.91 2547 |   -0.34 2003 |  -10.19 2537 |  Omaha
2482  Samuel Dada               =  -1.25      201  |   +0.19 1486 |   -1.44 2944 |  -10.33 2547 |  Western Caro.
2483  Kevin Kearney             =  -1.25      133  |   -0.45 2160 |   -0.80 2469 |  -12.86 2728 |  Manhattan
2484  Amar Hot                  =  -1.25      149  |   +0.39 1293 |   -1.64 3045 |  -12.61 2715 |  East Texas A&M
2485  Franck Emmou              =  -1.25      311  |   -0.34 2057 |   -0.91 2571 |   -3.39 1901 |  Tarleton St.
2486  Jalen Kampen              =  -1.25      214  |   -0.37 2089 |   -0.89 2554 |  -11.35 2628 |  Central Mich.
2487  T.J. Caldwell             =  -1.26      257  |   -0.06 1770 |   -1.19 2792 |   -3.12 1877 |  UAB
2488  Stef van Bussel           =  -1.26      226  |   -0.89 2531 |   -0.37 2037 |   -5.38 2091 |  South Dakota
2489  Mambourou Mara            =  -1.27      226  |   +0.01 1675 |   -1.27 2853 |   +0.76 1534 |  Houston Christian
2490  D'Aundre Samuels          =  -1.27      259  |   -0.06 1763 |   -1.21 2812 |   -0.15 1615 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Hayden Wood               =  -1.27      266  |   +0.13 1557 |   -1.40 2913 |  -14.50 2838 |  Jacksonville
2492  Jahni Summers             =  -1.27      337  |   -0.67 2338 |   -0.61 2289 |   -3.29 1887 |  South Dakota
2493  Cooper Kesler             =  -1.27      388  |   -0.28 2001 |   -1.00 2648 |   -8.04 2349 |  Lafayette
2494  Jacob Taylor              =  -1.28      363  |   -1.48 2936 |   +0.20 1428 |   -4.51 2016 |  Charleston So.
2495  Drew Haffner              =  -1.28      163  |   -0.12 1847 |   -1.15 2762 |   -7.20 2250 |  Abilene Christian
2496  Cam Cole                  =  -1.28      306  |   -1.77 3053 |   +0.49 1100 |   -9.92 2514 |  Navy
2497  Chris Morgan              =  -1.28      190  |   -0.78 2439 |   -0.50 2173 |  -10.35 2549 |  Purdue Fort Wayne
2498  Casey Jones               =  -1.28      141  |   -1.02 2629 |   -0.26 1915 |   -9.27 2455 |  Washington St.
2499  Robert Cowherd            =  -1.28      229  |   -0.43 2143 |   -0.85 2523 |  -17.44 2978 |  ULM
2500  Torrey Brooks Jr          =  -1.28      297  |   -0.66 2322 |   -0.62 2306 |   -9.44 2471 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Jael Martin               =  -1.28      242  |   -1.02 2631 |   -0.26 1916 |   -5.38 2089 |  CSUN
2502  Ray Cuevas                =  -1.29      219  |   -2.64 3227 |   +1.35  437 |   -6.10 2146 |  Brown
2503  Mark Brown                =  -1.29      320  |   -0.02 1712 |   -1.27 2848 |  -10.09 2528 |  Utah Tech
2504  Mekhi Fitts               =  -1.29      286  |   -1.27 2812 |   -0.02 1679 |   -9.80 2503 |  Grambling
2505  Maxime Carrio             =  -1.29      133  |   -0.53 2225 |   -0.76 2441 |  -13.06 2746 |  East Texas A&M
2506  Talon Todd                =  -1.29      117  |   +0.29 1390 |   -1.59 3011 |   -9.14 2437 |  Austin Peay
2507  Kyle Marshall             =  -1.29      120  |   -0.83 2482 |   -0.46 2138 |  -17.35 2975 |  Bucknell
2508  Richie Rosa               =  -1.29      150  |   -1.34 2855 |   +0.05 1605 |  -18.43 3025 |  Rider
2509  Jack Karasinski           =  -1.30      295  |   -0.26 1978 |   -1.04 2682 |   -6.24 2169 |  Northwestern
2510  Josh Holloway             =  -1.30      163  |   -0.98 2599 |   -0.31 1971 |   -6.50 2190 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Daivion Traylor           =  -1.30      238  |   -0.31 2033 |   -0.99 2640 |  -13.08 2747 |  Western Ill.
2512  Dawson Baker              =  -1.30      110  |   -1.13 2725 |   -0.17 1823 |   +5.41 1114 |  BYU
2513  N'famara Dabo             =  -1.31      338  |   -0.90 2540 |   -0.41 2079 |   -3.32 1892 |  Brown
2514  Omer Suljanovic           =  -1.31      143  |   +0.10 1584 |   -1.41 2918 |   -2.01 1787 |  UC Davis
2515  Jack Smiley               =  -1.31      328  |   -0.20 1925 |   -1.11 2733 |   -3.23 1881 |  Belmont
2516  Always Wright             =  -1.31      147  |   -0.05 1757 |   -1.26 2837 |  -10.10 2531 |  UTRGV
2517  Christian Barnes          =  -1.31      126  |   -0.71 2373 |   -0.61 2288 |  -15.62 2894 |  South Carolina St.
2518  Arius Alijosius           =  -1.32      295  |   -1.69 3027 |   +0.37 1221 |  -11.65 2649 |  Holy Cross
2519  Jon Carroll               =  -1.32      349  |   -0.59 2277 |   -0.72 2398 |   -1.88 1770 |  Drake
2520  Courtney Wallace          =  -1.32      263  |   -1.41 2904 |   +0.10 1560 |   -7.93 2336 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  RJ Smith                  =  -1.32      180  |   -1.44 2923 |   +0.12 1522 |   -9.65 2489 |  La Salle
2522  Edir Ortiz                =  -1.33      229  |   -0.32 2045 |   -1.01 2657 |  -11.16 2614 |  Purdue Fort Wayne
2523  Michael Collins           =  -1.33      214  |   -0.26 1979 |   -1.08 2714 |   -2.35 1822 |  Lamar University
2524  Cam McDaniels             =  -1.34      241  |   -0.33 2050 |   -1.01 2656 |   +2.31 1384 |  UTEP
2525  Jinup Dobuol              =  -1.34      144  |   -1.74 3047 |   +0.41 1189 |  -14.40 2833 |  Monmouth
2526  Cameron McNamee           =  -1.34      256  |   +0.65 1059 |   -1.98 3147 |   -3.97 1965 |  Dartmouth
2527  Alec Anigbata             =  -1.34      341  |   -1.46 2929 |   +0.12 1524 |   -1.25 1706 |  Utah
2528  Tanner Cuff               =  -1.34      228  |   -0.71 2374 |   -0.63 2313 |   +0.35 1576 |  Hawaii
2529  Najimi George             =  -1.34      125  |   -0.66 2332 |   -0.68 2374 |   -8.52 2382 |  Samford
2530  SAM.SIMMONS               =  -1.35      134  |   -0.41 2127 |   -0.95 2604 |   -5.60 2112 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Makai Kvamme              =  -1.35      357  |   -0.40 2123 |   -0.95 2609 |  -10.77 2588 |  Western Ill.
2532  Thomas Duchamp            =  -1.36      245  |   -1.47 2931 |   +0.11 1542 |  -12.94 2734 |  East Texas A&M
2533  Brock Scholl              =  -1.36      145  |   -0.98 2593 |   -0.38 2058 |  -15.20 2872 |  Omaha
2534  Alex Cotton               =  -1.36      262  |   -1.54 2969 |   +0.18 1449 |   -4.52 2017 |  Howard
2535  Rich Brisco               =  -1.36      291  |   -1.10 2692 |   -0.26 1920 |  -16.07 2914 |  Rider
2536  Ebenezer Ogoh             =  -1.36      118  |   -1.04 2636 |   -0.32 1981 |  -24.45 3164 |  UMES
2537  TRE.BLASSINGAME           =  -1.37      239  |   -1.19 2762 |   -0.18 1836 |   -8.02 2346 |  William & Mary
2538  Deuce Jones               =  -1.37      351  |   -0.46 2166 |   -0.91 2570 |   -2.48 1829 |  UAB
2539  Saxton Simley             =  -1.37      177  |   -1.02 2628 |   -0.34 2006 |   -7.00 2232 |  N.C. A&T
2540  Villiam Garcia Adsten     =  -1.37      153  |   -1.97 3124 |   +0.60  994 |  -13.34 2761 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Steven Reynolds III       =  -1.37      222  |   -1.13 2724 |   -0.24 1896 |  -10.27 2544 |  California Baptist
2542  Babacar Sane              =  -1.37      148  |   -0.16 1881 |   -1.21 2814 |   +3.55 1273 |  St. John's (NY)
2543  Nasir Muhammad            =  -1.38      301  |   -1.34 2857 |   -0.03 1693 |   -4.37 2001 |  Delaware St.
2544  PJ Farmer                 =  -1.38      214  |   -0.03 1735 |   -1.34 2886 |  -11.43 2632 |  Southeast Mo. St.
2545  Leroy Kelly IV            =  -1.38      335  |   -1.13 2720 |   -0.25 1906 |   -6.19 2160 |  Tarleton St.
2546  Chamberlain Burgess       =  -1.39      244  |   -0.80 2460 |   -0.58 2261 |  -14.58 2845 |  Weber St.
2547  Chris Walker              =  -1.39      329  |   -1.01 2618 |   -0.38 2054 |  -15.05 2863 |  Norfolk St.
2548  Duane Thompson            =  -1.39      301  |   -0.74 2394 |   -0.65 2340 |   -9.17 2440 |  Bryant
2549  Clayton Everett, Jr       =  -1.39      153  |   -1.86 3086 |   +0.47 1130 |  -13.59 2777 |  South Carolina St.
2550  Ollie Engen               =  -1.40      511  |   -1.20 2769 |   -0.20 1856 |   -8.06 2352 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Symon Ghai                =  -1.40      102  |   -0.73 2384 |   -0.67 2364 |  -15.86 2903 |  Northwestern
2552  Luke Soden                =  -1.40      304  |   +0.32 1362 |   -1.72 3068 |  -10.95 2600 |  Bucknell
2553  Cam Gillus                =  -1.40      460  |   -1.99 3129 |   +0.58 1014 |   -2.15 1801 |  Howard
2554  Jaquan Johnson            =  -1.40      216  |   -0.88 2525 |   -0.52 2197 |   +6.48 1004 |  Iowa St.
2555  Yaniel Rivera             =  -1.40      292  |   -1.43 2913 |   +0.02 1641 |   -6.12 2148 |  Abilene Christian
2556  Kaiden Myers              =  -1.41      136  |   -0.34 2054 |   -1.07 2713 |   -3.96 1964 |  Rice
2557  Dante Kearse              =  -1.41      266  |   -0.01 1705 |   -1.40 2914 |   -8.41 2371 |  Queens (NC)
2558  Misha Bednostin           =  -1.41      143  |   -1.62 2998 |   +0.21 1419 |  -14.29 2827 |  Lafayette
2559  Jordan Cain               =  -1.41      111  |   -1.91 3097 |   +0.49 1099 |  -13.81 2791 |  Western Ill.
2560  Justin McCarter           =  -1.41      221  |   -0.51 2202 |   -0.91 2567 |  -10.58 2567 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Junior Sileu              =  -1.41      106  |   -0.85 2495 |   -0.57 2245 |  -19.66 3062 |  Nicholls
2562  Samu Adler                =  -1.41      273  |   -1.42 2909 |   +0.00 1656 |   +1.77 1438 |  Butler
2563  Travelle Bryson           =  -1.43      163  |   -0.43 2141 |   -1.00 2650 |  -13.11 2749 |  Western Caro.
2564  Edouard Benoit            =  -1.43      272  |   -0.25 1972 |   -1.18 2784 |   -7.24 2258 |  Lehigh
2565  Ashton Williamson         =  -1.43      161  |   -1.17 2751 |   -0.26 1921 |  -14.05 2808 |  Purdue Fort Wayne
2566  Jahki Howard              =  -1.43      311  |   +0.65 1057 |   -2.08 3166 |  -13.62 2781 |  LIU
2567  Christian Jones           =  -1.44      371  |   -0.44 2153 |   -1.00 2647 |   -4.53 2018 |  UMass Lowell
2568  Cian Medley               =  -1.44      405  |   -1.15 2736 |   -0.30 1953 |   -2.69 1842 |  East Carolina
2569  Brandon Arnold            =  -1.44      132  |   -1.54 2966 |   +0.09 1568 |  -11.18 2615 |  Marist
2570  Tyler Kropp               =  -1.45      242  |   -2.19 3180 |   +0.75  864 |   -8.11 2356 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Davee Flowers             =  -1.45      166  |   -0.20 1920 |   -1.25 2832 |  -15.62 2893 |  Western Ill.
2572  Abdullah Amzil            =  -1.45      199  |   -1.08 2671 |   -0.37 2035 |  -14.45 2836 |  Loyola Maryland
2573  Jamil Miller              =  -1.45      313  |   -0.88 2523 |   -0.57 2253 |  -11.97 2675 |  Eastern Wash.
2574  Ace Talbert               =  -1.45      232  |   -0.98 2595 |   -0.47 2145 |  -16.04 2910 |  Gardner-Webb
2575  Hermann Koffi             =  -1.46      119  |   -0.64 2313 |   -0.81 2486 |   -8.68 2402 |  App State
2576  Gabrielius Bubnys         =  -1.46      154  |   -0.04 1738 |   -1.42 2930 |   -8.84 2413 |  UT Martin
2577  Elton Smith               =  -1.46      128  |   -0.80 2461 |   -0.65 2339 |   -8.45 2374 |  ETSU
2578  Andrew Urosevic           =  -1.46      102  |   -0.90 2538 |   -0.56 2233 |  -13.81 2790 |  Lehigh
2579  Halon Rawlins             =  -1.46      271  |   -0.84 2487 |   -0.62 2302 |   -2.35 1821 |  Fairfield
2580  Junseok Yeo               =  -1.46      226  |   -2.08 3154 |   +0.62  976 |   +6.74  976 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Antonio Shannon           =  -1.47      220  |   -0.26 1977 |   -1.21 2811 |   -8.60 2392 |  Grambling
2582  Gianni Cobb               =  -1.47      315  |   -1.89 3095 |   +0.43 1174 |   -8.13 2357 |  SIUE
2583  Mykolaus Ivanauskas       =  -1.47      150  |   -1.17 2753 |   -0.30 1956 |   -5.48 2097 |  NIU
2584  Xavier Abreu              =  -1.47      275  |   -0.27 1992 |   -1.20 2801 |   -3.41 1904 |  Col. of Charleston
2585  Quante Berry              =  -1.47      344  |   -0.19 1913 |   -1.28 2857 |   +1.10 1489 |  Lamar University
2586  Trey Perry                =  -1.47      386  |   -0.92 2554 |   -0.56 2234 |   -6.40 2184 |  Coastal Carolina
2587  Jayden Wright             =  -1.48      255  |   -0.75 2402 |   -0.73 2407 |  -16.62 2938 |  Eastern Ill.
2588  Justin Menard             =  -1.48      248  |   -0.66 2331 |   -0.82 2488 |   -2.28 1814 |  Colorado St.
2589  Roger Fabrega Urpina      =  -1.48      391  |   +0.00 1682 |   -1.48 2963 |   -1.51 1732 |  Fresno St.
2590  Larry Hughes II           =  -1.48      275  |   -1.67 3017 |   +0.19 1441 |  -10.19 2538 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Tom Beattie               =  -1.48      184  |   +0.01 1674 |   -1.49 2969 |   -9.77 2500 |  UC San Diego
2592  Langston Hackworth        =  -1.48      113  |   -0.64 2312 |   -0.84 2513 |  -15.51 2887 |  Presbyterian
2593  Ryan Abelman              =  -1.49      331  |   +0.69 1008 |   -2.18 3185 |  -13.56 2773 |  Northern Ariz.
2594  Kam Martin                =  -1.49      359  |   -0.32 2047 |   -1.16 2772 |   -6.89 2223 |  Denver
2595  Dehrio McCaskill          =  -1.49      241  |   -0.96 2580 |   -0.53 2204 |   -8.49 2379 |  SIUE
2596  De'Undrae Perteete        =  -1.49      198  |   -1.08 2664 |   -0.41 2086 |   -9.83 2507 |  UC Riverside
2597  Ladji Dembele             =  -1.50      209  |   -0.17 1893 |   -1.32 2882 |   -9.62 2486 |  Washington St.
2598  Chris Lockett Jr.         =  -1.50      384  |   -0.27 1991 |   -1.23 2822 |   -5.86 2137 |  Jacksonville St.
2599  Leandro Gysel             =  -1.50      308  |   -1.36 2870 |   -0.14 1799 |  -11.81 2663 |  Le Moyne
2600  Iverson King              =  -1.50      179  |   -0.44 2151 |   -1.06 2703 |  -10.71 2583 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Chip Brunt                =  -1.50      108  |   -1.43 2915 |   -0.07 1737 |  -23.38 3149 |  Jackson St.
2602  John Awoke                =  -1.50      156  |   -0.07 1780 |   -1.43 2936 |  -11.25 2621 |  Morgan St.
2603  Fontaine Williams, Jr.    =  -1.50      332  |   -1.05 2645 |   -0.45 2129 |  -12.73 2720 |  Southeast Mo. St.
2604  Malik Johnson             =  -1.50      114  |   -0.47 2178 |   -1.03 2678 |  -17.73 2993 |  Idaho St.
2605  Rashaad Williams          =  -1.51      275  |   -1.10 2697 |   -0.41 2090 |   -5.38 2090 |  Ga. Southern
2606  Justin Payne              =  -1.52      109  |   -1.37 2883 |   -0.15 1807 |  -17.96 3003 |  Morehead St.
2607  Lyndell Buckingham Jr.    =  -1.53      183  |   -0.31 2032 |   -1.21 2815 |  -20.63 3089 |  Jacksonville
2608  Abdou Khadre Kébé         =  -1.53      392  |   -1.21 2777 |   -0.32 1974 |  -12.56 2712 |  Mount St. Mary's
2609  Ethan Duncan              =  -1.53      240  |   -0.65 2316 |   -0.88 2548 |   -9.00 2423 |  California Baptist
2610  Isaiah Campbell-Finch     =  -1.53      180  |   -0.62 2302 |   -0.91 2569 |   -6.78 2218 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Miles Mitchell            =  -1.53      117  |   -1.69 3035 |   +0.16 1474 |  -18.09 3011 |  Norfolk St.
2612  Reece Robinson            =  -1.53      181  |   +0.02 1661 |   -1.55 2998 |   -5.33 2083 |  North Texas
2613  Dylan Anderson            =  -1.54      127  |   -0.77 2431 |   -0.77 2453 |  -21.69 3115 |  Northern Ariz.
2614  Jerry Ashley Jr.          =  -1.54      281  |   -1.19 2768 |   -0.35 2013 |   -9.52 2477 |  Navy
2615  Marcus Banks              =  -1.55      312  |   -1.16 2743 |   -0.39 2071 |  -12.02 2677 |  The Citadel
2616  Camarion Bead             =  -1.55      111  |   -1.01 2615 |   -0.54 2219 |  -15.87 2904 |  Central Ark.
2617  Vasileious Pourlidas      =  -1.55      217  |   +0.79  931 |   -2.34 3208 |   -6.55 2197 |  N.C. A&T
2618  Naas Cunningham           =  -1.55      254  |   -0.60 2288 |   -0.96 2613 |   -7.70 2306 |  Jacksonville St.
2619  Michael Montano           =  -1.56      148  |   -0.45 2162 |   -1.10 2727 |  -18.28 3018 |  Southern Miss.
2620  Noah Collier              =  -1.56      287  |   -0.63 2305 |   -0.93 2589 |   -7.17 2247 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Nate Guerengomba          =  -1.56      206  |   -0.03 1720 |   -1.53 2984 |  -17.65 2987 |  Quinnipiac
2622  Mobi Ikegwuruka           =  -1.56      165  |   -0.39 2117 |   -1.16 2773 |  -10.78 2590 |  Troy
2623  Bukky Oboye               =  -1.56      221  |   -0.05 1760 |   -1.51 2975 |   +4.20 1220 |  Auburn
2624  Bobby Cannon              =  -1.57      214  |   -0.74 2400 |   -0.83 2503 |  -28.20 3210 |  Alcorn
2625  Miikka Muurinen           =  -1.57      229  |   -0.15 1874 |   -1.42 2929 |   +4.57 1191 |  Arkansas
2626  Doyel Cockrill III        =  -1.58      349  |   -1.00 2608 |   -0.58 2255 |  -11.78 2661 |  Nicholls
2627  Joe Hurlburt              =  -1.58      318  |   -0.01 1695 |   -1.57 3009 |  -12.88 2730 |  The Citadel
2628  Parrish Edmond, Jr.       =  -1.58      210  |   +0.23 1454 |   -1.81 3096 |   -3.63 1928 |  Siena
2629  Delyle Williams           =  -1.58      227  |   -0.67 2340 |   -0.91 2574 |  -19.85 3069 |  Jackson St.
2630  Marcus Wilson             =  -1.58      276  |   -0.76 2422 |   -0.82 2499 |  -10.28 2545 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Eddie Placer              =  -1.58      306  |   -0.02 1717 |   -1.56 3007 |   -7.58 2297 |  North Florida
2632  Antoine Shannon           =  -1.59      152  |   -0.95 2574 |   -0.64 2330 |  -14.44 2835 |  Grambling
2633  Yesan Warren              =  -1.60      157  |   -1.17 2748 |   -0.43 2103 |  -14.75 2850 |  Southern Ind.
2634  Will Mortimore            =  -1.60      152  |   +0.20 1476 |   -1.80 3093 |   -8.48 2377 |  Col. of Charleston
2635  Dan Civello               =  -1.61      158  |   +0.02 1664 |   -1.62 3032 |   -7.84 2327 |  Dartmouth
2636  Tyrese Lacey              =  -1.61      241  |   -0.36 2079 |   -1.25 2831 |  -10.08 2527 |  Little Rock
2637  Vinny Sigona              =  -1.61      261  |   -0.71 2372 |   -0.90 2565 |  -18.84 3036 |  Canisius
2638  Parby Kabamba             =  -1.61      133  |   -0.46 2165 |   -1.15 2761 |  -13.02 2742 |  Radford
2639  Armonii Benjamin          =  -1.61      105  |   -0.77 2433 |   -0.84 2509 |  -29.85 3226 |  Southern U.
2640  Tycen McDaniels           =  -1.61      228  |   -0.81 2466 |   -0.80 2476 |   -9.04 2426 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Declan Ryan               =  -1.61      151  |   -0.48 2184 |   -1.13 2751 |  -18.56 3029 |  Holy Cross
2642  Latif Diouf               =  -1.61      255  |   -0.56 2248 |   -1.06 2702 |   -3.63 1931 |  Kent St.
2643  Ryan Tolliver             =  -1.62      206  |   -0.83 2484 |   -0.79 2459 |  -10.70 2582 |  Northern Ky.
2644  Trevor Best               =  -1.63      343  |   -1.07 2658 |   -0.56 2238 |   -3.38 1899 |  East Carolina
2645  Clayton Mpiana            =  -1.63      177  |   -0.52 2219 |   -1.11 2730 |  -16.66 2944 |  Montana
2646  Stephen Williams          =  -1.63      302  |   +0.18 1492 |   -1.81 3097 |   -6.13 2151 |  South Alabama
2647  Jordan Mathews            =  -1.63      181  |   -1.29 2826 |   -0.34 2000 |  -13.49 2765 |  Saint Peter's
2648  Darryl Simmons II         =  -1.63      111  |   -0.70 2371 |   -0.92 2580 |   -4.97 2052 |  Villanova
2649  Kyle Grill                =  -1.63      155  |   -1.91 3099 |   +0.28 1341 |   -8.53 2385 |  Bradley
2650  Amont'e Allen-Johnson     =  -1.63      347  |   -0.23 1955 |   -1.40 2912 |  -10.75 2587 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Zion Stanford             =  -1.63      348  |   -1.12 2713 |   -0.51 2185 |   -1.15 1702 |  Towson
2652  Daniil Glazkov            =  -1.63      113  |   -1.52 2960 |   -0.11 1774 |  -13.90 2794 |  Vermont
2653  Gavin Welch               =  -1.63      318  |   -0.57 2255 |   -1.07 2708 |  -17.63 2986 |  Eastern Ill.
2654  Collin Kuhl               =  -1.64      220  |   +0.53 1148 |   -2.17 3183 |  -20.65 3091 |  Stetson
2655  Omer Hamama               =  -1.64      162  |   -0.38 2098 |   -1.26 2841 |  -14.30 2828 |  Eastern Ky.
2656  EJ King                   =  -1.64       99  |   -0.34 2059 |   -1.30 2868 |  -18.35 3022 |  North Ala.
2657  Alfredo Addesa            =  -1.64      109  |   -0.48 2185 |   -1.16 2770 |  -15.60 2891 |  Lehigh
2658  Wyatt Triestman           =  -1.64      150  |   -1.73 3042 |   +0.09 1569 |  -13.33 2760 |  Maine
2659  Jess Esso Essis           =  -1.64      312  |   -0.81 2470 |   -0.83 2504 |  -11.52 2641 |  Cal Poly
2660  Robbie Long III           =  -1.65      218  |   -1.37 2875 |   -0.28 1939 |  -12.32 2692 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  TJ.COPE                   =  -1.65      272  |   -1.41 2899 |   -0.24 1898 |   -8.78 2409 |  Tarleton St.
2662  Marquintez Dixon          =  -1.65      159  |   -0.90 2545 |   -0.75 2430 |  -21.78 3119 |  Alabama St.
2663  Griffin Barrouk           =  -1.66      409  |   +0.99  775 |   -2.64 3238 |   -8.64 2396 |  Sacred Heart
2664  Jah'Likai King            =  -1.66      378  |   +0.41 1276 |   -2.06 3163 |   -9.25 2451 |  Little Rock
2665  Eze Wali                  =  -1.66      266  |   -0.11 1829 |   -1.55 2996 |   -8.59 2389 |  West Florida
2666  Greyson Uelmen            =  -1.66      359  |   -0.25 1969 |   -1.41 2923 |   -8.83 2411 |  UNI
2667  D'Andre Harrison          =  -1.66      207  |   -0.97 2584 |   -0.69 2384 |  -15.07 2865 |  Loyola Maryland
2668  Joshua Ingram             =  -1.66      304  |   -0.28 2004 |   -1.38 2906 |   -7.82 2323 |  Lehigh
2669  Rashaad Davis             =  -1.66      295  |   +0.01 1670 |   -1.68 3054 |  -15.09 2866 |  Southern Utah
2670  Camaren Sparrow           =  -1.66      379  |   -1.49 2947 |   -0.17 1828 |  -16.80 2955 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Malek Archie              =  -1.66      133  |   -0.99 2600 |   -0.68 2369 |  -20.46 3082 |  Lindenwood
2672  Zach Matulu               =  -1.66      334  |   -0.62 2297 |   -1.05 2687 |  -10.43 2554 |  UAlbany
2673  Jayden Hastings           =  -1.66      104  |   -1.28 2813 |   -0.39 2067 |   -2.29 1816 |  Cincinnati
2674  Charles Barnes            =  -1.67      216  |   -0.70 2366 |   -0.97 2617 |  -11.91 2671 |  UNC Greensboro
2675  Jeremiah Hammond          =  -1.67      211  |   +0.16 1527 |   -1.82 3104 |  -13.51 2767 |  Northern Colo.
2676  Kade Speckman             =  -1.67      127  |   -1.31 2841 |   -0.36 2023 |  -17.90 2999 |  Indiana St.
2677  Mike Evbagharu            =  -1.67      275  |   -0.26 1984 |   -1.41 2924 |  -13.11 2750 |  North Ala.
2678  Daniel Johnson            =  -1.68      310  |   -0.37 2094 |   -1.31 2875 |  -15.38 2881 |  Bethune-Cookman
2679  Spencer Elliott           =  -1.68      149  |   -1.12 2711 |   -0.56 2239 |   -2.04 1790 |  UNCW
2680  Logan Threatt             =  -1.68      151  |   -0.58 2267 |   -1.10 2726 |  -11.98 2676 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Matar Diop                =  -1.68      121  |   -1.03 2635 |   -0.65 2337 |  -20.43 3081 |  Lindenwood
2682  Brady Kennison            =  -1.68      110  |   -0.37 2097 |   -1.31 2873 |  -16.29 2925 |  Idaho
2683  Hunter Caldwell           =  -1.68      230  |   -0.49 2187 |   -1.20 2795 |  -12.70 2719 |  Northern Colo.
2684  Sublime Gbiegba           =  -1.68      200  |   -0.22 1949 |   -1.46 2959 |   -8.98 2422 |  Vermont
2685  Yvens Paul                =  -1.69      188  |   -0.68 2346 |   -1.01 2661 |  -14.99 2859 |  Eastern Ky.
2686  Damarion Bonds            =  -1.69      215  |   -0.94 2566 |   -0.75 2431 |  -21.01 3101 |  Alabama St.
2687  Clarence Payia            =  -1.70      115  |   -0.84 2490 |   -0.85 2529 |  -14.23 2823 |  Green Bay
2688  Kjay Bradley              =  -1.70      316  |   -1.18 2756 |   -0.52 2193 |   -1.28 1709 |  CSU Bakersfield
2689  Caden Harris              =  -1.70      241  |   -0.83 2481 |   -0.87 2541 |  -13.67 2785 |  North Ala.
2690  Curtis Stinson Jr.        =  -1.70      282  |   -1.35 2863 |   -0.35 2021 |  -14.52 2840 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Nelson Lamizana           =  -1.71      101  |   -1.07 2662 |   -0.63 2316 |  -28.70 3214 |  Coppin St.
2692  Marcus Eaves              =  -1.71      204  |   +0.56 1130 |   -2.26 3197 |  -14.11 2810 |  Southeast Mo. St.
2693  Ahmed Nedal Abdelrahman   =  -1.71      194  |   -0.08 1797 |   -1.63 3035 |  -21.88 3122 |  Texas Southern
2694  Isaiah Alexander          =  -1.71      332  |   -0.54 2231 |   -1.18 2781 |   -6.91 2225 |  West Florida
2695  Justin Redmond            =  -1.71      344  |   -0.52 2216 |   -1.20 2796 |  -12.55 2709 |  West Ga.
2696  Rokas Zilys               =  -1.72      204  |   -0.29 2017 |   -1.42 2932 |   -7.94 2337 |  VMI
2697  Fazl Oshodi               =  -1.72      179  |   -0.66 2321 |   -1.06 2707 |   -4.22 1990 |  Marshall
2698  Ryan Bewley               =  -1.72      223  |   -1.18 2757 |   -0.54 2224 |  -17.56 2984 |  LIU
2699  Ismail Habib              =  -1.72      398  |   -1.22 2784 |   -0.50 2180 |  -14.48 2837 |  UIW
2700  Trey Simpson              =  -1.73      150  |   -1.58 2984 |   -0.15 1804 |   -7.97 2341 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Kaan Onat                 =  -1.73      179  |   -1.25 2798 |   -0.48 2150 |   -7.33 2268 |  UT Martin
2702  Jaden Vance               =  -1.73      161  |   +0.09 1591 |   -1.82 3102 |  -13.61 2780 |  UC San Diego
2703  Semaj Carter              =  -1.73      118  |   -1.12 2718 |   -0.60 2286 |  -19.70 3063 |  Montana
2704  Derek Edmond              =  -1.73      366  |   -1.76 3051 |   +0.03 1622 |  -10.83 2592 |  USC Upstate
2705  Jalik Dunkley             =  -1.73      310  |   -0.91 2550 |   -0.82 2493 |  -13.51 2766 |  Robert Morris
2706  Darius Carr               =  -1.73      143  |   -1.43 2918 |   -0.30 1959 |  -12.56 2713 |  UTRGV
2707  Bryce Eaton               =  -1.73      313  |   -1.92 3102 |   +0.19 1445 |   -9.31 2459 |  Saint Peter's
2708  Joven Dulay               =  -1.73      147  |   -0.44 2150 |   -1.30 2867 |  -15.70 2898 |  Idaho St.
2709  Cam Estevez               =  -1.74      273  |   -1.69 3026 |   -0.05 1707 |  -19.51 3057 |  Wagner
2710  Jaylen Wharton            =  -1.74      127  |   -0.89 2533 |   -0.85 2519 |  -30.03 3228 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Robert Hinton             =  -1.74      344  |   -0.69 2361 |   -1.04 2684 |  -11.51 2638 |  Harvard
2712  Tyler Wagner              =  -1.74      233  |   -0.61 2295 |   -1.13 2748 |  -11.83 2666 |  North Dakota
2713  Matthew Hampton           =  -1.74      342  |   -0.95 2575 |   -0.79 2461 |   -0.49 1646 |  Chattanooga
2714  Miles Klapper             =  -1.75      330  |   +0.03 1651 |   -1.78 3083 |   -7.45 2279 |  Idaho
2715  Caleb Cameron             =  -1.75      370  |   -0.80 2455 |   -0.95 2607 |  -23.77 3154 |  Mississippi Val.
2716  Andre Ngomabie            =  -1.75      162  |   -1.15 2737 |   -0.60 2283 |  -11.90 2670 |  South Carolina St.
2717  Kyrell Shaw               =  -1.75      161  |   -0.26 1982 |   -1.49 2971 |  -14.15 2816 |  Morehead St.
2718  Bo Aldridge               =  -1.76      329  |   +0.36 1318 |   -2.11 3173 |  -11.52 2640 |  East Texas A&M
2719  Erik Oliver-Bush          =  -1.76      303  |   -2.96 3243 |   +1.20  528 |   -7.54 2290 |  New Hampshire
2720  Michael Parrotta          =  -1.76      166  |   -1.31 2838 |   -0.45 2132 |  -16.05 2911 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Kayden Fish               =  -1.76      144  |   -0.32 2041 |   -1.45 2950 |   -8.93 2421 |  Belmont
2722  Jalen Calloway            =  -1.76      281  |   -0.45 2158 |   -1.31 2877 |  -16.27 2924 |  Eastern Ill.
2723  Jayden Thomas             =  -1.77      195  |   -0.61 2294 |   -1.15 2764 |  -17.93 3002 |  UIW
2724  David Burnett             =  -1.77      320  |   -1.09 2686 |   -0.67 2365 |  -10.83 2593 |  Navy
2725  Ziyade Ndancky            =  -1.77      220  |   -0.51 2209 |   -1.25 2834 |  -18.07 3008 |  ULM
2726  T'Johnn Brown             =  -1.77      136  |   -0.91 2546 |   -0.86 2533 |  -12.10 2683 |  UTRGV
2727  Kenneth Chime             =  -1.77      344  |   -0.32 2039 |   -1.45 2955 |  -13.59 2776 |  West Ga.
2728  Hussain Williams          =  -1.77      278  |   -1.48 2937 |   -0.29 1949 |  -18.00 3006 |  Coppin St.
2729  Trey Moss                 =  -1.77      217  |   +0.25 1430 |   -2.02 3155 |   -9.94 2518 |  La Salle
2730  Rayzhon Bergersen         =  -1.77      161  |   -1.25 2799 |   -0.52 2194 |   +0.17 1586 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Duor Duor                 =  -1.77      236  |   -1.17 2747 |   -0.60 2284 |  -18.66 3032 |  N.C. Central
2732  Christian Winborne        =  -1.77      199  |   -0.36 2078 |   -1.42 2925 |  -12.40 2699 |  Nicholls
2733  Makhi Myles               =  -1.78      188  |   +0.26 1416 |   -2.04 3159 |  -21.55 3113 |  Stetson
2734  Drew Harris               =  -1.78      319  |   -1.39 2894 |   -0.38 2061 |   -4.27 1992 |  Howard
2735  Melvin Bell Jr.           =  -1.78      415  |   +0.39 1296 |   -2.17 3180 |   -8.29 2361 |  North Dakota St.
2736  Jaden Slaughter           =  -1.78      326  |   -0.55 2239 |   -1.23 2823 |  -10.09 2529 |  Sacred Heart
2737  Malik Olafioye            =  -1.78      162  |   -1.14 2733 |   -0.64 2325 |  -16.35 2927 |  Chicago St.
2738  Jordan Blair              =  -1.78      139  |   -2.15 3173 |   +0.37 1230 |  -16.18 2918 |  Missouri St.
2739  Nassim Mashhour           =  -1.79      440  |   +0.32 1361 |   -2.11 3171 |  -19.50 3056 |  Oakland
2740  Max Green                 =  -1.79      296  |   -0.95 2570 |   -0.85 2522 |   -3.73 1947 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Sean Griffin              =  -1.80      149  |   -0.74 2398 |   -1.06 2700 |  -14.30 2829 |  Navy
2742  Chris Tshibola            =  -1.80      281  |   -1.37 2876 |   -0.44 2114 |   -8.57 2387 |  Lehigh
2743  Darius Kane               =  -1.81      261  |   -1.27 2809 |   -0.54 2218 |  -19.00 3043 |  N.C. Central
2744  Mohamed Diakite           =  -1.81      389  |   +0.18 1501 |   -1.99 3148 |  -10.97 2603 |  East Texas A&M
2745  Evan Morton               =  -1.81      251  |   -0.93 2564 |   -0.88 2547 |  -14.34 2830 |  UMBC
2746  Gustav Knudsen            =  -1.81      307  |   -1.56 2973 |   -0.26 1909 |   -0.52 1649 |  San Francisco
2747  K'Jei Parker              =  -1.81      180  |   -1.53 2962 |   -0.28 1944 |   -9.74 2496 |  Ball St.
2748  Sadiku Ibine Ayo          =  -1.81      216  |   -0.74 2392 |   -1.08 2715 |   -8.53 2386 |  Iona
2749  Fidel Rotta               =  -1.82      260  |   -0.18 1898 |   -1.64 3043 |   -9.25 2452 |  Niagara
2750  Matheo Coffi              =  -1.82      364  |   -1.24 2796 |   -0.58 2259 |  -11.77 2660 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Aidan Losiewicz           =  -1.82      165  |   -0.23 1952 |   -1.60 3018 |  -15.01 2861 |  New Haven
2752  Uchenna Amene             =  -1.83      104  |   -1.28 2820 |   -0.54 2223 |  -18.91 3041 |  Central Mich.
2753  Anastasios Rozakeas       =  -1.83      161  |   -2.01 3133 |   +0.18 1457 |  -16.94 2960 |  Mount St. Mary's
2754  Brady Loughlin            =  -1.83      321  |   -1.48 2939 |   -0.35 2014 |   -4.61 2021 |  Brown
2755  Jackson Furman            =  -1.83      363  |   -1.08 2666 |   -0.75 2426 |  -12.77 2723 |  Southeastern La.
2756  Andrew Crawford           =  -1.83      275  |   -0.97 2588 |   -0.86 2531 |  -13.42 2764 |  Northern Colo.
2757  Andrej Acimovic           =  -1.84      219  |   -0.58 2265 |   -1.26 2836 |  -13.68 2786 |  Missouri St.
2758  David Simonovic           =  -1.84      226  |   -0.17 1890 |   -1.67 3053 |   -7.53 2288 |  Drexel
2759  Taj Bryant                =  -1.84      289  |   -2.95 3242 |   +1.11  606 |  -17.27 2971 |  Wagner
2760  Jayden Williams           =  -1.86      349  |   -1.59 2989 |   -0.27 1924 |  -12.59 2714 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Jasteven Walker           =  -1.86      147  |   -2.03 3139 |   +0.18 1459 |  -23.59 3152 |  Alabama St.
2762  Noah Shelby               =  -1.86      313  |   +0.07 1614 |   -1.92 3129 |   -7.35 2271 |  UT Arlington
2763  Zion Wilburn              =  -1.86      153  |   -0.92 2560 |   -0.94 2595 |   -6.87 2221 |  Georgia St.
2764  Qadir Martin              =  -1.86      176  |   -0.52 2214 |   -1.34 2887 |   -7.48 2282 |  Fairfield
2765  Reece Hagy                =  -1.87      105  |   -1.26 2804 |   -0.61 2294 |  -13.03 2743 |  IU Indy
2766  Isaiah Dorceus            =  -1.87      180  |   -1.11 2702 |   -0.76 2446 |  -20.02 3073 |  Milwaukee
2767  Jeremy Nyakundi           =  -1.87      104  |   -1.47 2932 |   -0.41 2078 |  -35.03 3249 |  Ark.-Pine Bluff
2768  Dylan Warlick             =  -1.88      387  |   -0.35 2070 |   -1.53 2983 |  -15.75 2899 |  Weber St.
2769  Phoenix Gill              =  -1.88      253  |   -1.42 2911 |   -0.46 2135 |   -9.16 2439 |  Northwestern
2770  Cameron Simpson           =  -1.88      165  |   -1.31 2840 |   -0.57 2250 |  -17.41 2977 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Jordyn Buchanan           =  -1.89      200  |   -1.67 3019 |   -0.22 1870 |   -7.42 2275 |  East Carolina
2772  Jacob Wassler             =  -1.89      306  |   -0.06 1773 |   -1.82 3103 |   -9.76 2499 |  Bellarmine
2773  Ahmad Torrence            =  -1.89      130  |   -1.61 2994 |   -0.28 1938 |  -20.63 3090 |  Norfolk St.
2774  Cam Ryans                 =  -1.89      334  |   -1.23 2788 |   -0.66 2356 |   -7.55 2294 |  Austin Peay
2775  Quincy Allen              =  -1.89      347  |   -0.80 2454 |   -1.09 2724 |  -13.38 2763 |  Southeastern La.
2776  Gavin Headings            =  -1.90      144  |   -0.36 2083 |   -1.54 2989 |  -18.34 3021 |  Cleveland St.
2777  Josiah Davis              =  -1.90      324  |   -1.54 2968 |   -0.36 2024 |   -5.78 2129 |  CSUN
2778  Vasean Allette            =  -1.90      247  |   -1.03 2633 |   -0.87 2543 |  -16.06 2912 |  LIU
2779  Mason Porter-Brown        =  -1.90      199  |   -1.08 2676 |   -0.82 2491 |   -9.25 2450 |  Fla. Atlantic
2780  Keith Richard             =  -1.90      367  |   -1.85 3084 |   -0.05 1709 |  -13.96 2801 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Ben Eisendrath            =  -1.90      308  |   -0.94 2569 |   -0.96 2614 |  -11.70 2653 |  Harvard
2782  Wilguens Junior Exacte    =  -1.90      355  |   -0.97 2586 |   -0.94 2596 |  -14.20 2820 |  Mount St. Mary's
2783  Brendan Johnson           =  -1.91      470  |   -1.11 2701 |   -0.80 2478 |  -17.71 2991 |  Coppin St.
2784  Gio Sanford               =  -1.91      261  |   -1.59 2991 |   -0.32 1972 |  -14.26 2824 |  Southeastern La.
2785  Jake Lemelman             =  -1.91      442  |   -0.54 2234 |   -1.37 2902 |  -13.03 2744 |  Mercyhurst
2786  DJ Daniel                 =  -1.91      175  |   -1.10 2693 |   -0.82 2490 |  -16.62 2937 |  Gardner-Webb
2787  Max Gaspa                 =  -1.92      245  |   -1.12 2708 |   -0.80 2475 |   -8.32 2364 |  Bradley
2788  Lucius Gibson-Savadel     =  -1.92      323  |   -2.09 3158 |   +0.17 1464 |  -25.28 3176 |  UMES
2789  Ethan Blackmon            =  -1.92      166  |   -1.94 3114 |   +0.02 1642 |   -7.32 2266 |  Louisiana Tech
2790  DaJohn Craig              =  -1.93      150  |   -1.19 2765 |   -0.73 2410 |  -12.96 2736 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Kevin McCarthy            =  -1.93      204  |   -0.03 1728 |   -1.90 3126 |  -15.25 2876 |  Army West Point
2792  Cam Lowe                  =  -1.93      334  |   +1.45  497 |   -3.38 3265 |   -9.44 2473 |  Wofford
2793  Emil Skytta               =  -1.93      155  |   -1.63 3003 |   -0.31 1961 |  -12.10 2682 |  Portland St.
2794  Ezenwa Nwakamma           =  -1.93      197  |   -0.57 2261 |   -1.36 2895 |  -15.58 2890 |  LSU New Orleans
2795  Daeshun Ruffin            =  -1.94      270  |   -2.22 3185 |   +0.28 1347 |  -25.31 3178 |  Jackson St.
2796  Cameron Wallace           =  -1.94      298  |   -0.22 1946 |   -1.72 3069 |  -11.75 2658 |  Southern Miss.
2797  Brandon McCreesh          =  -1.94      382  |   -1.63 3005 |   -0.31 1968 |  -16.65 2942 |  UIW
2798  Cam Amboree               =  -1.94      219  |   +0.18 1502 |   -2.12 3174 |  -24.96 3172 |  Southern U.
2799  Jalyn Patterson           =  -1.95      352  |   -2.17 3177 |   +0.23 1401 |  -12.17 2686 |  USC Upstate
2800  Raysean Johnson           =  -1.95      143  |   -1.35 2860 |   -0.60 2282 |  -18.61 3030 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  JaJuan Nicholls           =  -1.95      219  |   -1.37 2881 |   -0.58 2256 |  -15.33 2878 |  Southern Utah
2802  Baasil Saunders           =  -1.95      289  |   -2.34 3204 |   +0.39 1202 |  -18.52 3028 |  Coppin St.
2803  Devin Brown               =  -1.95      176  |   -2.20 3182 |   +0.25 1381 |  -17.93 3001 |  Alabama A&M
2804  Malachi Brown             =  -1.95      268  |   -1.41 2905 |   -0.54 2214 |  -11.96 2674 |  Western Caro.
2805  Ky Pernell                =  -1.95      124  |   -0.40 2121 |   -1.56 3003 |   +0.93 1514 |  Texas St.
2806  Aaron Bliss               =  -1.96      124  |   -0.68 2351 |   -1.28 2855 |  -19.70 3065 |  Utah Tech
2807  Maguire Mitchell          =  -1.96      357  |   -1.89 3094 |   -0.07 1731 |  -10.10 2532 |  Indiana St.
2808  Darrion Baker             =  -1.96      219  |   -1.56 2975 |   -0.40 2077 |  -10.78 2589 |  SIUE
2809  Hunter Adam               =  -1.96      445  |   -0.34 2061 |   -1.62 3031 |   -7.20 2251 |  Portland
2810  Marcus Hall               =  -1.97      420  |   +0.33 1349 |   -2.29 3200 |   -6.12 2149 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  David Jevtic              =  -1.97      338  |   -0.21 1934 |   -1.76 3076 |  -13.30 2759 |  FDU
2812  Kevin Stubblefield Jr     =  -1.97      251  |   -2.24 3189 |   +0.28 1349 |  -12.92 2733 |  Missouri St.
2813  Dywane Chess              =  -1.97      330  |   -1.49 2945 |   -0.48 2153 |  -10.02 2523 |  Marist
2814  James Evans Jr.           =  -1.97      112  |   -2.21 3183 |   +0.24 1391 |  -18.94 3042 |  UC Riverside
2815  Sidi Gueye                =  -1.97      198  |   -0.10 1820 |   -1.87 3117 |   -4.72 2025 |  Santa Clara
2816  Adam Boyd                 =  -1.98      313  |   -1.66 3014 |   -0.32 1975 |   -2.29 1817 |  Louisiana Tech
2817  Micah Davis               =  -1.98       99  |   -0.97 2583 |   -1.01 2658 |  -28.27 3211 |  Winthrop
2818  Kameron Tinsley           =  -1.98      323  |   -0.60 2291 |   -1.38 2905 |   -3.31 1890 |  IU Indy
2819  Cole Edelen               =  -1.98      145  |   -1.90 3096 |   -0.08 1744 |   -5.24 2073 |  Fairfield
2820  Jaylen Robinson           =  -1.98      335  |   -0.79 2451 |   -1.19 2789 |   -9.19 2441 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Seth Brown                =  -1.98      286  |   -1.50 2950 |   -0.48 2154 |  -17.78 2995 |  Gardner-Webb
2822  Daylon Dickerson          =  -1.99      255  |   -0.99 2604 |   -0.99 2641 |   -9.64 2488 |  West Florida
2823  Isaac Johnson             =  -1.99      163  |   -1.37 2879 |   -0.62 2298 |   -9.55 2480 |  Manhattan
2824  Kaden Brown               =  -1.99      300  |   -1.93 3108 |   -0.05 1715 |  -12.78 2726 |  Southern Ind.
2825  Finley Sheridan           =  -1.99      106  |   -1.42 2908 |   -0.57 2252 |  -26.27 3190 |  Stetson
2826  Ace Flagg                 =  -1.99      366  |   -1.58 2982 |   -0.42 2096 |  -10.60 2571 |  Maine
2827  Nathan Amoran             =  -1.99      270  |   -1.57 2980 |   -0.42 2097 |  -15.01 2862 |  Idaho St.
2828  Riley Fox                 =  -1.99      326  |   -1.46 2927 |   -0.54 2212 |   -9.20 2442 |  Yale
2829  Petar Ivancic             =  -2.00      143  |   -1.50 2951 |   -0.49 2168 |   -6.47 2187 |  CSU Bakersfield
2830  Dionte Neal               =  -2.00      328  |   -0.37 2088 |   -1.63 3039 |  -11.24 2620 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Nedas Cholevinskas        =  -2.01      106  |   -1.11 2704 |   -0.89 2560 |  -19.42 3052 |  Quinnipiac
2832  Terrence Hampton Jr.      =  -2.01      201  |   -1.08 2675 |   -0.93 2585 |  -22.93 3140 |  Alabama St.
2833  Kedrick Osby              =  -2.01      310  |   -0.86 2503 |   -1.15 2765 |  -13.77 2789 |  LSU New Orleans
2834  Myles Parker              =  -2.01      169  |   -1.79 3061 |   -0.22 1881 |  -11.27 2624 |  Marist
2835  Caleb Crawford            =  -2.01      206  |   -0.50 2197 |   -1.51 2976 |  -11.88 2669 |  Maine
2836  Andre Wright Jr.          =  -2.02      399  |   -0.64 2308 |   -1.38 2908 |   -6.72 2210 |  Campbell
2837  Tsvet Sotirov             =  -2.02      117  |   -0.90 2541 |   -1.12 2741 |  -14.02 2804 |  Ga. Southern
2838  Jaxon Olvera              =  -2.03      414  |   -1.37 2880 |   -0.66 2349 |   -7.43 2277 |  Portland
2839  Luke Hunger               =  -2.03      220  |   +0.05 1626 |   -2.08 3167 |   +0.84 1525 |  Boston College
2840  Trevion LaBeaux           =  -2.03      199  |   +0.17 1513 |   -2.20 3189 |   -5.69 2125 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Tanner Thomas             =  -2.03      307  |   -1.41 2902 |   -0.62 2303 |  -10.54 2559 |  Hofstra
2842  Greg Grays Jr.            =  -2.04      133  |   -0.98 2591 |   -1.06 2705 |  -21.75 3118 |  Detroit Mercy
2843  Andrija Radojevic         =  -2.04      137  |   -0.49 2194 |   -1.55 2994 |  -17.22 2970 |  North Dakota
2844  Kaleb Myers               =  -2.04       99  |   -1.62 3001 |   -0.42 2098 |  -21.33 3107 |  New Hampshire
2845  KJ Garris Jr              =  -2.05      278  |   -0.34 2060 |   -1.70 3063 |  -16.82 2956 |  Robert Morris
2846  Jacob Huggins             =  -2.05      209  |   -0.89 2529 |   -1.16 2768 |   -7.32 2264 |  Princeton
2847  Ty Tabales                =  -2.06      269  |   -0.51 2204 |   -1.55 2997 |  -11.33 2626 |  Bryant
2848  Desmond Williams          =  -2.06      114  |   -1.38 2885 |   -0.68 2373 |  -13.57 2775 |  South Alabama
2849  Macarhy Morris            =  -2.06      366  |   -0.82 2473 |   -1.24 2826 |  -14.55 2842 |  Idaho St.
2850  Austin Ball               =  -2.06      231  |   -1.69 3029 |   -0.37 2045 |  -12.99 2740 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Tim Walker                =  -2.07      251  |   -1.89 3093 |   -0.17 1832 |  -13.85 2792 |  New Haven
2852  All Wright                =  -2.07      350  |   -0.78 2441 |   -1.29 2862 |   -3.46 1912 |  LMU (CA)
2853  Abdou Yadd                =  -2.07      267  |   -0.66 2325 |   -1.41 2922 |  -13.05 2745 |  Sacred Heart
2854  Kyle Morgan               =  -2.07      250  |   -0.86 2511 |   -1.21 2813 |  -13.92 2795 |  Winthrop
2855  Mike Loughnane            =  -2.08      418  |   -0.56 2253 |   -1.52 2978 |   -6.38 2179 |  Northeastern
2856  Derrian Ford              =  -2.08      394  |   -0.05 1762 |   -2.02 3154 |   -3.70 1942 |  Temple
2857  Jalen StClair             =  -2.08      146  |   -1.66 3012 |   -0.42 2101 |  -11.20 2618 |  Delaware St.
2858  David Simon               =  -2.08      157  |   -1.14 2730 |   -0.94 2599 |  -19.48 3055 |  West Ga.
2859  Christian Thompson        =  -2.09      161  |   -1.82 3070 |   -0.27 1925 |  -17.19 2967 |  Missouri St.
2860  Deshawn Jean-Charles      =  -2.09      232  |   -0.88 2522 |   -1.22 2818 |  -17.98 3004 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Dylan Veillette           =  -2.09      116  |   -0.85 2494 |   -1.25 2830 |  -17.49 2981 |  Merrimack
2862  Isaac Ondekane            =  -2.09      245  |   -0.69 2358 |   -1.41 2921 |  -14.87 2854 |  Omaha
2863  Tamaje Izuagbe            =  -2.10      165  |   -0.21 1935 |   -1.89 3122 |  -12.41 2700 |  Purdue Fort Wayne
2864  Landren Blocker           =  -2.10      165  |   -1.47 2934 |   -0.62 2304 |  -19.70 3064 |  Southeast Mo. St.
2865  Jon Mani                  =  -2.10      285  |   -1.99 3130 |   -0.10 1768 |  -12.43 2702 |  UNC Greensboro
2866  Redd Thompson Jr.         =  -2.10      403  |   -1.11 2705 |   -0.99 2634 |  -13.61 2779 |  Mount St. Mary's
2867  Emmett Marquardt          =  -2.10      309  |   -1.38 2884 |   -0.73 2403 |  -13.12 2752 |  Eastern Wash.
2868  Diego Roman               =  -2.11      237  |   -1.62 3002 |   -0.49 2158 |   -8.83 2412 |  South Alabama
2869  Quaran McPherson          =  -2.11      182  |   -1.14 2729 |   -0.97 2623 |  -18.90 3040 |  ULM
2870  Jean Paul Ndong           =  -2.11      132  |   -1.02 2630 |   -1.09 2721 |  -20.89 3099 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Truman Byrne              =  -2.12      300  |   -0.73 2386 |   -1.39 2910 |  -14.65 2847 |  Lipscomb
2872  Mike Williams             =  -2.12      359  |   -2.02 3138 |   -0.10 1761 |  -23.19 3143 |  Jackson St.
2873  Keon Mitchell             =  -2.12      156  |   -1.59 2988 |   -0.53 2208 |  -22.60 3132 |  Norfolk St.
2874  Rajan Roberts             =  -2.12      170  |   -0.81 2472 |   -1.31 2874 |   -3.40 1903 |  Valparaiso
2875  Je'kel Cotton             =  -2.12      126  |   +0.05 1633 |   -2.17 3184 |  -22.74 3135 |  Detroit Mercy
2876  Jordan Wright             =  -2.13      101  |   -1.82 3071 |   -0.31 1962 |  -12.26 2688 |  Eastern Mich.
2877  Victor Vanderstraeten     =  -2.13      445  |   -1.15 2739 |   -0.98 2627 |  -12.50 2706 |  NJIT
2878  Cal Furnish               =  -2.13      289  |   -0.78 2434 |   -1.36 2893 |  -10.59 2570 |  Oral Roberts
2879  Darren Williams           =  -2.13      286  |   -1.69 3025 |   -0.45 2121 |   -6.77 2215 |  FGCU
2880  KJ Tenner                 =  -2.13      345  |   -0.59 2276 |   -1.54 2992 |   -7.32 2265 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Daniel Michelini-Jackson  =  -2.14      317  |   -1.09 2683 |   -1.05 2690 |   -8.43 2372 |  A&M-Corpus Christi
2882  Connor Dick               =  -2.14      104  |   -1.62 3000 |   -0.52 2199 |  -24.21 3163 |  Montana
2883  Niko Bundalo              =  -2.15      195  |   -0.89 2534 |   -1.25 2833 |  -12.97 2737 |  UT Arlington
2884  Jasiah Cannady            =  -2.15      326  |   -1.70 3036 |   -0.45 2126 |   -6.75 2211 |  UMass Lowell
2885  Miles Rose                =  -2.15      217  |   +0.83  902 |   -2.97 3257 |  -11.16 2613 |  UAlbany
2886  Alex Chaikin              =  -2.15      188  |   +0.50 1171 |   -2.65 3239 |  -13.92 2796 |  UC San Diego
2887  Cayden Ward               =  -2.15      209  |   +0.22 1466 |   -2.37 3210 |  -17.20 2968 |  Cal Poly
2888  Jayden Joseph             =  -2.15      174  |   -1.76 3050 |   -0.39 2070 |  -25.06 3174 |  Florida A&M
2889  Sayed Sayed               =  -2.15      142  |   -2.58 3224 |   +0.43 1172 |  -24.51 3167 |  Texas Southern
2890  Wyatt Nausadis            =  -2.15      263  |   -1.68 3020 |   -0.48 2149 |   -8.52 2381 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Josh Dixon                =  -2.15      230  |   +0.38 1302 |   -2.53 3233 |   -8.41 2370 |  Ga. Southern
2892  Ace Meeks                 =  -2.16      191  |   -1.85 3082 |   -0.31 1966 |   -2.11 1796 |  James Madison
2893  Kaden Rickard             =  -2.16      157  |   -1.10 2698 |   -1.05 2699 |   -5.28 2079 |  Kennesaw St.
2894  Rontavious Blackshear     =  -2.16      151  |   -1.28 2817 |   -0.88 2549 |  -15.11 2867 |  Niagara
2895  Isaiah Coleman            =  -2.16      190  |   +0.06 1622 |   -2.22 3193 |  -10.55 2563 |  UTSA
2896  Jacob Daniels             =  -2.16      341  |   -0.70 2362 |   -1.47 2961 |   -8.14 2358 |  Wofford
2897  Xander Wedlow             =  -2.17      167  |   -1.58 2983 |   -0.59 2269 |  -23.60 3153 |  Texas Southern
2898  Aleksa Ristic             =  -2.17      187  |   -0.77 2428 |   -1.40 2917 |   -9.95 2520 |  Belmont
2899  Mark Lavrenov             =  -2.17      241  |   -1.96 3120 |   -0.21 1868 |  -12.10 2681 |  New Mexico St.
2900  Jamias Ferere             =  -2.17      201  |   +0.51 1168 |   -2.68 3243 |  -19.47 3053 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Collin Tanner             =  -2.18      134  |   -1.19 2761 |   -0.99 2639 |   -7.70 2308 |  Richmond
2902  Daye Kaba                 =  -2.18      126  |   -0.78 2438 |   -1.40 2915 |  -18.14 3014 |  Wagner
2903  Isaiah Griffin            =  -2.18      350  |   -1.14 2728 |   -1.05 2685 |  -23.31 3146 |  UMES
2904  Dom Clay                  =  -2.19      221  |   -2.01 3135 |   -0.18 1837 |  -13.95 2799 |  Lindenwood
2905  Elijah Kelly              =  -2.19      205  |   -2.14 3170 |   -0.05 1711 |   -8.86 2415 |  Longwood
2906  William Kassi             =  -2.20      176  |   -0.40 2119 |   -1.80 3092 |  -25.74 3185 |  Oakland
2907  Ja'Corey Robinson         =  -2.20      275  |   -2.11 3165 |   -0.09 1751 |  -12.08 2680 |  Radford
2908  Lohan Stephane Djiya      =  -2.20      189  |   -2.27 3193 |   +0.07 1591 |  -20.77 3095 |  Chicago St.
2909  Tyler Mrus                =  -2.21      321  |   -0.68 2354 |   -1.53 2982 |  -13.30 2758 |  The Citadel
2910  KJ Greene                 =  -2.22      432  |   -0.78 2446 |   -1.43 2939 |   -2.46 1827 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Akira Jacobs              =  -2.22      234  |   -0.70 2363 |   -1.52 2980 |   -1.79 1759 |  Fordham
2912  Corey Caulker             =  -2.22      292  |   -0.41 2131 |   -1.81 3095 |   -4.21 1989 |  FIU
2913  Mason Blackwood           =  -2.23      186  |   -0.91 2549 |   -1.32 2879 |   -4.03 1967 |  St. Bonaventure
2914  Zoumana Traore            =  -2.23      303  |   -3.26 3254 |   +1.03  653 |  -13.53 2769 |  New Haven
2915  Keith McKnight            =  -2.23      373  |   -0.59 2282 |   -1.64 3041 |  -12.69 2718 |  Quinnipiac
2916  Chandler Thomas           =  -2.23      118  |   -0.64 2310 |   -1.60 3017 |  -26.71 3198 |  N.C. Central
2917  Mason Abittan             =  -2.24      295  |   -0.55 2245 |   -1.69 3058 |  -15.50 2886 |  Weber St.
2918  Tre Norman                =  -2.24      356  |   -0.97 2582 |   -1.27 2854 |  -17.45 2979 |  Milwaukee
2919  Josh Pickett              =  -2.24      267  |   -2.38 3210 |   +0.14 1494 |  -16.00 2908 |  LIU
2920  Ty Bevins                 =  -2.24      304  |   -0.31 2030 |   -1.93 3135 |  -17.66 2988 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Justyn Fernandez          =  -2.24      243  |   -1.43 2916 |   -0.82 2492 |   -5.58 2111 |  UAB
2922  Davis Bynum               =  -2.25      169  |   -1.51 2954 |   -0.74 2416 |  -28.49 3212 |  Prairie View
2923  Anthony Breland           =  -2.25      212  |   -1.07 2663 |   -1.17 2777 |  -16.99 2961 |  Southern Utah
2924  Bradley Ballinger         =  -2.25      103  |   -0.32 2044 |   -1.93 3133 |  -21.80 3120 |  New Haven
2925  Danilo Jovanovich         =  -2.25      371  |   +0.25 1437 |   -2.50 3225 |  -15.99 2907 |  Milwaukee
2926  Nasir Mann                =  -2.25      549  |   +0.46 1218 |   -2.71 3246 |   -5.85 2135 |  Queens (NC)
2927  Atuka Bakhtadze           =  -2.25      206  |   -0.85 2493 |   -1.41 2919 |   -7.23 2257 |  Kansas City
2928  Sean Morgan               =  -2.25      218  |   -0.20 1922 |   -2.06 3162 |  -20.87 3098 |  Stetson
2929  Kam Wylie                 =  -2.25      144  |   -1.30 2830 |   -0.96 2611 |  -23.18 3142 |  Rider
2930  Iker Garmendia            =  -2.25      176  |   -1.52 2959 |   -0.73 2409 |  -13.12 2751 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  JJ Starling               =  -2.26      352  |   -1.81 3066 |   -0.44 2116 |   -8.61 2394 |  Buffalo
2932  Dylan Rowe                =  -2.26      194  |   -0.82 2476 |   -1.43 2940 |  -15.00 2860 |  Missouri St.
2933  Jack Sullivan             =  -2.27      260  |   -1.00 2611 |   -1.26 2839 |  -11.65 2650 |  Yale
2934  Damone King               =  -2.27      271  |   -0.90 2544 |   -1.36 2898 |  -12.39 2698 |  Eastern Ky.
2935  Coen Collier              =  -2.27      187  |   -2.51 3219 |   +0.24 1394 |  -15.66 2896 |  USC Upstate
2936  Tameron Ferguson          =  -2.27      392  |   -0.06 1769 |   -2.21 3191 |   +3.12 1308 |  Arkansas St.
2937  Yakhya Diop               =  -2.27      266  |   -1.62 2999 |   -0.65 2343 |  -14.29 2826 |  Mount St. Mary's
2938  Will Fowler               =  -2.28      185  |   -1.94 3110 |   -0.34 2001 |  -20.72 3093 |  Canisius
2939  Josh Smith                =  -2.28      165  |   -0.67 2339 |   -1.61 3025 |   -3.82 1951 |  Duquesne
2940  Justas Stonkus            =  -2.28      297  |   -0.33 2052 |   -1.95 3140 |   -9.86 2509 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jamari Piercy             =  -2.28      264  |   -1.82 3075 |   -0.45 2133 |  -19.72 3066 |  Coppin St.
2942  Cham Okey                 =  -2.29      291  |   -0.65 2315 |   -1.64 3044 |  -14.41 2834 |  LSU New Orleans
2943  Shay Stephens             =  -2.29      255  |   -0.91 2551 |   -1.37 2904 |  -15.34 2879 |  Western Ill.
2944  Cristian Sanon            =  -2.29      359  |   -0.84 2488 |   -1.45 2953 |  -18.40 3024 |  N.C. Central
2945  U-Mier Graham             =  -2.29      377  |   -1.79 3060 |   -0.50 2178 |  -11.58 2645 |  UAlbany
2946  Damien King               =  -2.29      219  |   -2.05 3144 |   -0.24 1899 |  -17.15 2966 |  Le Moyne
2947  Raphel Laurent            =  -2.30      306  |   -1.17 2752 |   -1.13 2746 |  -12.16 2685 |  Central Conn. St.
2948  Tyler Ringgold            =  -2.30      312  |   +0.09 1588 |   -2.39 3212 |   -4.39 2003 |  Tulane
2949  Stephaun Walker           =  -2.30      287  |   -1.36 2867 |   -0.94 2603 |  -13.29 2757 |  Alabama A&M
2950  Samuele Miccoli           =  -2.30      381  |   -1.29 2823 |   -1.01 2659 |   -7.23 2256 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Sano Rutatika             =  -2.30      246  |   -0.50 2200 |   -1.80 3089 |  -10.95 2601 |  West Florida
2952  DJ Davis                  =  -2.30      173  |   -1.08 2669 |   -1.22 2820 |  -27.10 3201 |  Jackson St.
2953  Eddrin Bronson            =  -2.31      266  |   -1.43 2914 |   -0.89 2556 |  -13.36 2762 |  The Citadel
2954  Cameron Johnson           =  -2.32      281  |   -2.35 3207 |   +0.03 1626 |  -16.06 2913 |  Mercyhurst
2955  Meechie White             =  -2.32      243  |   -0.46 2172 |   -1.85 3110 |  -14.26 2825 |  Indiana St.
2956  Xander Alarie             =  -2.32      199  |   -1.33 2845 |   -0.99 2638 |  -10.67 2578 |  Bradley
2957  Zion Pipkin               =  -2.32      250  |   -1.58 2986 |   -0.74 2415 |  -10.86 2597 |  Sam Houston
2958  Vophcy Prophete           =  -2.32      233  |   -0.66 2324 |   -1.66 3049 |  -18.01 3007 |  FDU
2959  Favour Aire               =  -2.32      112  |   -1.79 3059 |   -0.53 2206 |  -29.60 3223 |  Coppin St.
2960  Nick Richart              =  -2.33      146  |   -0.73 2390 |   -1.60 3020 |  -14.50 2839 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Jonas Zilinskas           =  -2.34      155  |   -0.51 2203 |   -1.83 3106 |  -16.47 2934 |  California Baptist
2962  Narit Chotikavanic        =  -2.34      313  |   -0.85 2498 |   -1.49 2966 |   -3.71 1944 |  SFA
2963  Sean Van Dorn Jr.         =  -2.34      171  |   +0.08 1603 |   -2.41 3216 |  -28.70 3215 |  Southern U.
2964  Marsai Mason              =  -2.34      259  |   -2.34 3202 |   -0.00 1664 |  -13.60 2778 |  Lindenwood
2965  AJ Dixon                  =  -2.34      113  |   -1.04 2640 |   -1.30 2871 |  -16.63 2939 |  Utah Valley
2966  Riley Parker              =  -2.34      392  |   -1.68 3022 |   -0.67 2359 |   -8.67 2399 |  Portland
2967  Trey Brown                =  -2.34      292  |   -2.42 3211 |   +0.08 1578 |  -20.27 3076 |  N.C. Central
2968  Armani Mighty             =  -2.35      109  |   -2.04 3142 |   -0.31 1964 |   -1.08 1695 |  Pittsburgh
2969  Rocco Lamuno              =  -2.36      351  |   -1.57 2977 |   -0.79 2462 |  -13.00 2741 |  Bucknell
2970  Ty Francis                =  -2.36      343  |   -2.48 3218 |   +0.12 1527 |  -12.37 2695 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Danny Young               =  -2.38      232  |   -1.93 3105 |   -0.45 2120 |  -14.99 2858 |  New Haven
2972  Drey Carter               =  -2.38      265  |   -0.04 1745 |   -2.34 3207 |  -14.78 2851 |  North Ala.
2973  Chase Dawson              =  -2.38      371  |   -0.31 2035 |   -2.07 3164 |   -9.53 2479 |  Morehead St.
2974  Mazi Mosley               =  -2.38      373  |   -1.49 2946 |   -0.89 2559 |   -3.93 1961 |  LMU (CA)
2975  Bobby Montgomery Jr.      =  -2.39      254  |   -2.73 3234 |   +0.34 1264 |  -10.23 2540 |  Binghamton
2976  Xinyi Li                  =  -2.39      134  |   -1.34 2850 |   -1.05 2695 |  -25.58 3182 |  LIU
2977  Logan Rodriguez           =  -2.39      116  |   -2.98 3244 |   +0.58 1012 |  -23.26 3145 |  Marist
2978  Jaxson Whitaker           =  -2.39      318  |   +0.18 1495 |   -2.58 3236 |  -13.66 2784 |  Central Mich.
2979  Andrew Austin             =  -2.39      114  |   -1.80 3063 |   -0.60 2275 |  -26.43 3194 |  Eastern Ill.
2980  Josh Ibukunoluwa          =  -2.40      141  |   -2.13 3166 |   -0.28 1937 |  -15.67 2897 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Spence Sims               =  -2.41      387  |   -0.16 1883 |   -2.25 3196 |  -11.37 2630 |  Winthrop
2982  Ja'Caiden Cone            =  -2.41      126  |   -0.86 2505 |   -1.55 3000 |  -17.21 2969 |  South Carolina St.
2983  Khayri Dunn               =  -2.41      229  |   -0.04 1751 |   -2.37 3211 |  -16.07 2915 |  UNC Asheville
2984  Tybo Bailey               =  -2.42      197  |   -1.34 2858 |   -1.07 2712 |  -16.67 2945 |  Southeastern La.
2985  Nasir Whitlock            =  -2.43      287  |   -0.87 2518 |   -1.56 3004 |   -3.33 1893 |  Georgia Tech
2986  Arman Madi                =  -2.43      164  |   -1.89 3092 |   -0.54 2222 |  -15.82 2901 |  Sacramento St.
2987  Jayden Moore              =  -2.43      260  |   -1.26 2806 |   -1.17 2779 |  -12.44 2703 |  North Dakota
2988  Manning Shareef           =  -2.43      179  |   -1.12 2712 |   -1.31 2878 |  -17.35 2976 |  Northern Colo.
2989  Devon Malcolm             =  -2.44      140  |   -3.34 3258 |   +0.90  751 |  -14.92 2857 |  UC Riverside
2990  Jeromy Davis              =  -2.44      288  |   -0.68 2353 |   -1.76 3075 |   -9.09 2432 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  JR Bartelus               =  -2.45      226  |   -2.08 3155 |   -0.37 2034 |  -15.23 2874 |  North Florida
2992  Christian Matos           =  -2.45      149  |   -0.92 2552 |   -1.53 2987 |   -9.72 2493 |  Chattanooga
2993  Luke Kearney              =  -2.46      184  |   -0.55 2243 |   -1.90 3128 |  -15.49 2885 |  Portland St.
2994  Jhace Johnson             =  -2.46      245  |   -1.88 3090 |   -0.57 2251 |  -14.68 2849 |  Central Conn. St.
2995  Jaiden Feroah             =  -2.46      359  |   -1.84 3077 |   -0.63 2308 |  -15.57 2889 |  Southern Utah
2996  Julius Gizzi              =  -2.46      183  |   -1.17 2755 |   -1.29 2861 |  -16.40 2931 |  Bellarmine
2997  Ibrahima Traore           =  -2.47      269  |   -2.15 3172 |   -0.32 1979 |  -14.37 2832 |  Morgan St.
2998  Tuscan Onuoha             =  -2.47      113  |   -1.85 3085 |   -0.62 2297 |  -32.58 3236 |  Florida A&M
2999  Warren Marshall IV        =  -2.47      324  |   -0.73 2391 |   -1.74 3072 |  -20.76 3094 |  Oakland
3000  Eddie Cooke III           =  -2.48      245  |   -3.48 3263 |   +1.00  677 |  -17.56 2983 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Saxby Sunderland          =  -2.48      267  |   -0.93 2562 |   -1.55 3001 |  -29.11 3218 |  Alcorn
3002  Brett Wright              =  -2.48      210  |   -0.55 2242 |   -1.93 3134 |  -12.98 2739 |  Long Beach St.
3003  Davis Kern                =  -2.48      317  |   -0.45 2156 |   -2.04 3158 |   -1.60 1746 |  South Dakota St.
3004  Geon Hutchins             =  -2.49      198  |   -2.01 3136 |   -0.48 2148 |  -14.55 2843 |  UNI
3005  Daniel Ntambwe            =  -2.49      201  |   -1.48 2942 |   -1.00 2651 |  -19.02 3044 |  Eastern Ill.
3006  Josh Scott                =  -2.49      290  |   -1.60 2993 |   -0.89 2557 |  -12.92 2732 |  Lipscomb
3007  Nas Hart                  =  -2.49      262  |   -1.94 3113 |   -0.55 2232 |  -13.74 2788 |  Quinnipiac
3008  Jinwoo Kim                =  -2.50      372  |   -1.01 2619 |   -1.48 2965 |  -11.26 2622 |  Navy
3009  Tory James Jr.            =  -2.50      241  |   -1.30 2831 |   -1.20 2802 |  -26.79 3199 |  Mississippi Val.
3010  Jordan Skyers             =  -2.51      413  |   -0.94 2565 |   -1.57 3010 |  -15.95 2906 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Caleb Middleton           =  -2.51      190  |   +0.30 1378 |   -2.81 3250 |  -14.02 2803 |  Coastal Carolina
3012  Elijah Crispin            =  -2.51      132  |   -2.47 3216 |   -0.04 1702 |  -22.56 3131 |  Bryant
3013  Nigel Thomas              =  -2.51      130  |   -1.69 3034 |   -0.82 2496 |  -36.39 3251 |  Alcorn
3014  Devin Dinkins             =  -2.52      180  |   -1.65 3008 |   -0.87 2542 |   -9.98 2521 |  Delaware
3015  Rocco Awad                =  -2.52      233  |   -2.85 3239 |   +0.33 1272 |  -17.62 2985 |  NJIT
3016  Elijah Hernandez          =  -2.52      125  |   -1.91 3098 |   -0.61 2291 |  -41.19 3259 |  Ark.-Pine Bluff
3017  DeAndre Williams          =  -2.52      406  |   -0.77 2426 |   -1.75 3074 |  -11.54 2642 |  Maine
3018  Levi Beckwith             =  -2.53      267  |   -1.54 2964 |   -0.99 2642 |  -26.35 3192 |  UMES
3019  Luke Jungers              =  -2.54      275  |   -1.66 3015 |   -0.87 2544 |   -8.58 2388 |  Iona
3020  Jackson Seastrunk         =  -2.54      116  |   -0.84 2489 |   -1.70 3060 |  -18.33 3020 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Ta'Zir Smith              =  -2.55      322  |   -1.91 3101 |   -0.64 2323 |  -15.15 2871 |  Robert Morris
3022  Jordan Muller             =  -2.55      332  |   -0.62 2296 |   -1.94 3137 |   -9.72 2492 |  California Baptist
3023  Justin Hinds              =  -2.55      162  |   -0.81 2471 |   -1.74 3071 |   -7.82 2325 |  Air Force
3024  Quron Elliott             =  -2.56      317  |   -0.16 1878 |   -2.40 3214 |   -7.79 2320 |  Manhattan
3025  Aaron Powell              =  -2.56      226  |   -1.83 3076 |   -0.73 2405 |  -18.13 3013 |  Weber St.
3026  Jamyron Keller            =  -2.56      290  |   -1.98 3128 |   -0.58 2257 |  -11.73 2657 |  Louisiana
3027  Pearse McGuinn            =  -2.56      106  |   -0.24 1957 |   -2.33 3203 |  -25.69 3183 |  Stonehill
3028  B.J. Davis-Ray            =  -2.56      388  |   -1.82 3069 |   -0.74 2422 |   -8.05 2350 |  Northern Ky.
3029  Seth Hubbard              =  -2.57      328  |   -1.44 2922 |   -1.12 2744 |  -11.46 2634 |  Hampton
3030  Cade Orness               =  -2.57      167  |   -2.17 3176 |   -0.40 2075 |  -20.34 3079 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Trevor Hennig             =  -2.57      244  |   -1.43 2920 |   -1.14 2757 |   -6.13 2150 |  ETSU
3032  Jalen Griffith            =  -2.57      163  |   -1.69 3031 |   -0.88 2550 |  -20.62 3088 |  Eastern Wash.
3033  Assane Mbaye              =  -2.58      179  |   -2.00 3131 |   -0.58 2260 |  -30.14 3229 |  Florida A&M
3034  John Roland               =  -2.58      110  |   -1.23 2789 |   -1.35 2891 |  -23.24 3144 |  William & Mary
3035  Justin Jones              =  -2.58      272  |   -2.04 3141 |   -0.54 2221 |  -19.24 3048 |  Norfolk St.
3036  Mooda Gittens             =  -2.58      177  |   -1.25 2797 |   -1.33 2883 |  -16.31 2926 |  Sacred Heart
3037  Cornelius Robinson Jr.    =  -2.59      201  |   -1.33 2844 |   -1.26 2842 |  -16.50 2935 |  Hampton
3038  Clarence Massamba         =  -2.60      271  |   -1.65 3009 |   -0.95 2606 |   -4.13 1981 |  UC Davis
3039  Miles Webb                =  -2.60      304  |   -0.66 2323 |   -1.95 3141 |  -14.89 2856 |  USC Upstate
3040  Jakai Sanders             =  -2.61      237  |   -1.96 3122 |   -0.65 2334 |  -18.07 3009 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jaden Smith               =  -2.61      188  |   -1.80 3064 |   -0.80 2481 |  -17.00 2962 |  Ball St.
3042  Joel Mokweza              =  -2.61      103  |   -0.76 2414 |   -1.86 3112 |  -39.53 3256 |  Florida A&M
3043  Tai Hamilton              =  -2.61      109  |   -1.96 3121 |   -0.65 2338 |  -23.94 3160 |  Winthrop
3044  Angel Montas Jr.          =  -2.62      295  |   -0.79 2453 |   -1.83 3105 |   -9.68 2490 |  Toledo
3045  Dyllan Thompson           =  -2.62      171  |   -0.08 1792 |   -2.54 3234 |  -21.65 3114 |  Weber St.
3046  Jaden Zimmerman           =  -2.62      162  |   -0.92 2555 |   -1.70 3064 |   -4.19 1987 |  Grand Canyon
3047  Haki Muhammad II          =  -2.63      121  |   -0.97 2581 |   -1.66 3050 |  -27.21 3204 |  Southeastern La.
3048  Xavier Spencer            =  -2.63      330  |   -2.14 3171 |   -0.48 2156 |  -12.51 2708 |  Lindenwood
3049  Samuel Shoptaw            =  -2.63      207  |   -1.49 2943 |   -1.14 2756 |  -11.18 2616 |  South Alabama
3050  Chol Machot               =  -2.63      156  |   -1.97 3123 |   -0.66 2348 |   -6.47 2189 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Guzman Vasilic            =  -2.64      218  |   -1.14 2731 |   -1.50 2974 |  -16.38 2928 |  Cal Poly
3052  Tafara Gapare             =  -2.64      369  |   -2.23 3186 |   -0.41 2091 |  -18.87 3038 |  Coppin St.
3053  Caleb Williams            =  -2.65      272  |   -0.76 2424 |   -1.88 3119 |  -20.04 3074 |  Jacksonville
3054  Carlos Lopez              =  -2.65      124  |   -0.78 2435 |   -1.88 3118 |  -17.68 2989 |  Hofstra
3055  JJ Kelly                  =  -2.66      273  |   -1.23 2791 |   -1.43 2933 |  -10.79 2591 |  UTSA
3056  John St. Germain III      =  -2.66      150  |   -1.86 3087 |   -0.79 2468 |  -21.16 3105 |  Holy Cross
3057  Cole Farrell              =  -2.66      231  |   -1.82 3074 |   -0.84 2515 |  -13.64 2783 |  Niagara
3058  Kieran Mullen             =  -2.67      173  |   -1.95 3117 |   -0.72 2396 |  -12.97 2738 |  Fla. Atlantic
3059  Oliver Spence             =  -2.67      153  |   -1.08 2667 |   -1.59 3014 |  -23.13 3141 |  Morgan St.
3060  Isaiah Barganier          =  -2.68      155  |   -2.06 3147 |   -0.62 2301 |  -27.87 3208 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Paul McMillan IV          =  -2.68      271  |   -1.41 2900 |   -1.27 2847 |  -23.34 3147 |  Alabama St.
3062  Chris Arias               =  -2.68      304  |   -0.39 2108 |   -2.29 3199 |  -10.26 2543 |  Wofford
3063  Titas Sargiunas           =  -2.69      426  |   -0.98 2597 |   -1.71 3066 |  -11.03 2606 |  Lipscomb
3064  Will Gerdes               =  -2.69      130  |   -1.26 2808 |   -1.43 2934 |  -20.86 3096 |  UNI
3065  Ryan Pettis               =  -2.70      173  |   -1.74 3046 |   -0.97 2619 |  -24.47 3166 |  Wagner
3066  Sebastien Emenalo         =  -2.70      251  |   -1.69 3028 |   -1.01 2664 |  -17.73 2992 |  Loyola Maryland
3067  Darius Livingston         =  -2.72      369  |   -1.93 3107 |   -0.79 2460 |  -16.24 2922 |  Robert Morris
3068  Tanner Vogel              =  -2.72      233  |   -0.27 1993 |   -2.45 3220 |  -24.46 3165 |  Eastern Ill.
3069  Tyler Jones               =  -2.74      438  |   -2.79 3237 |   +0.05 1608 |  -10.68 2579 |  UAlbany
3070  Aris Rodriguez            =  -2.74      236  |   -1.22 2783 |   -1.52 2981 |  -15.76 2900 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Daniel Thomas             =  -2.75      374  |   -1.35 2861 |   -1.41 2920 |  -12.65 2716 |  UNC Asheville
3072  Darrae Goodwin            =  -2.76      370  |   -1.49 2948 |   -1.27 2844 |  -19.14 3046 |  UIW
3073  Tayvion Tangiora          =  -2.76      163  |   -1.78 3055 |   -0.98 2630 |  -16.63 2941 |  Morehead St.
3074  Jaelyn Lee                =  -2.77      193  |   -0.56 2250 |   -2.21 3190 |  -30.36 3230 |  Prairie View
3075  Darius Lopes              =  -2.78      337  |   -2.02 3137 |   -0.76 2444 |  -12.23 2687 |  Maine
3076  KyeRon Lindsay-Martin     =  -2.78      180  |   -0.32 2042 |   -2.46 3223 |  -11.13 2610 |  UAB
3077  Langston Reynolds         =  -2.78      328  |   -1.07 2659 |   -1.71 3067 |  -13.55 2771 |  Northern Colo.
3078  Ewan Steele               =  -2.78      129  |   -2.11 3163 |   -0.68 2368 |  -25.30 3177 |  Stonehill
3079  Augustine Ekwe            =  -2.78      378  |   -2.05 3143 |   -0.74 2417 |  -16.67 2946 |  Weber St.
3080  London Maiden             =  -2.79      234  |   -2.15 3174 |   -0.64 2321 |  -21.38 3110 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Jalen Carruth             =  -2.79      135  |   -0.65 2319 |   -2.14 3178 |  -22.83 3136 |  Alabama A&M
3082  Jamie Phillips Jr.        =  -2.79      348  |   -0.01 1710 |   -2.78 3249 |  -18.36 3023 |  Jacksonville
3083  Jaylin Payne              =  -2.79      110  |   -1.94 3111 |   -0.85 2527 |  -14.15 2817 |  FIU
3084  Justin Page               =  -2.80      239  |   -0.28 1998 |   -2.52 3231 |  -27.40 3205 |  Southern U.
3085  Cahmai Crosby             =  -2.80      317  |   -1.79 3062 |   -1.01 2654 |  -15.37 2880 |  Omaha
3086  Anthony Igiede            =  -2.80      405  |   -0.35 2063 |   -2.45 3221 |  -11.73 2656 |  Southern Miss.
3087  Cole Kirouac              =  -2.80      146  |   -2.13 3168 |   -0.67 2363 |   -9.30 2458 |  Georgia Tech
3088  Keziah Ekissi             =  -2.81      243  |   -1.21 2775 |   -1.60 3019 |   -9.13 2434 |  CSUN
3089  Jamai Felt                =  -2.81      169  |   -1.73 3044 |   -1.08 2717 |  -17.98 3005 |  Little Rock
3090  Tyler Weaver              =  -2.82      133  |   -1.70 3038 |   -1.12 2738 |  -16.53 2936 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Willie Foster             =  -2.83      242  |   -1.54 2965 |   -1.29 2865 |  -14.36 2831 |  Northern Ky.
3092  Jayme Mitchell Jr.        =  -2.84      167  |   -2.56 3222 |   -0.28 1940 |  -18.64 3031 |  Hampton
3093  Chase Rawlins             =  -2.85      250  |   -2.28 3195 |   -0.57 2244 |   -5.10 2065 |  UC Davis
3094  Jordan Pennick            =  -2.85      345  |   -1.32 2843 |   -1.53 2986 |  -10.17 2536 |  Navy
3095  Jason Kimbrough Jr.       =  -2.85      347  |   -0.99 2603 |   -1.86 3115 |  -21.71 3116 |  Texas Southern
3096  Dramane Camara            =  -2.86      265  |   -1.04 2642 |   -1.81 3098 |  -19.23 3047 |  Norfolk St.
3097  Jayden Mott               =  -2.86      174  |   -2.24 3188 |   -0.62 2296 |  -19.96 3071 |  Central Conn. St.
3098  Bahsil Laster             =  -2.86      396  |   -1.25 2801 |   -1.61 3023 |  -16.75 2951 |  Norfolk St.
3099  Alphonzo Billups III      =  -2.86      412  |   -1.21 2776 |   -1.65 3047 |   -5.30 2081 |  Longwood
3100  Christian Valarezo        =  -2.86      208  |   -0.94 2567 |   -1.93 3132 |  -13.96 2800 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Matt Anglo                =  -2.87      189  |   -1.08 2672 |   -1.79 3085 |  -29.47 3221 |  Mississippi Val.
3102  Jovan Ristic              =  -2.88      292  |   -2.35 3206 |   -0.53 2205 |  -16.42 2933 |  UMBC
3103  Josiah Dunham             =  -2.89      200  |   -1.59 2990 |   -1.30 2866 |  -18.82 3035 |  Southern Ind.
3104  Adam Tokpah               =  -2.90      201  |   -2.86 3240 |   -0.04 1701 |  -33.31 3242 |  Alcorn
3105  Aaron Davis               =  -2.91      200  |   -2.34 3203 |   -0.57 2247 |  -16.67 2947 |  Hampton
3106  Khalil Williams           =  -2.91      326  |   -1.96 3119 |   -0.95 2610 |  -13.86 2793 |  Le Moyne
3107  Tristen Wilson            =  -2.92      371  |   -2.26 3192 |   -0.66 2353 |  -15.42 2883 |  Holy Cross
3108  Ryan Archey               =  -2.92      192  |   -1.56 2974 |   -1.36 2897 |  -23.80 3155 |  N.C. Central
3109  Roman Miller              =  -2.93      141  |   -1.15 2740 |   -1.77 3080 |  -29.32 3220 |  Stetson
3110  Joshua DeCady             =  -2.93      323  |   -1.38 2886 |   -1.55 2995 |  -11.63 2647 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Mark Butler               =  -2.93      310  |   -1.27 2810 |   -1.67 3051 |  -20.33 3078 |  Rider
3112  James Graham              =  -2.94      338  |   -1.92 3103 |   -1.02 2668 |  -14.11 2812 |  Alabama A&M
3113  Jah-Mel Bruce             =  -2.94      185  |   -1.31 2839 |   -1.63 3034 |  -20.28 3077 |  Nicholls
3114  Jude Haigh                =  -2.94      149  |   -1.73 3045 |   -1.21 2809 |  -22.55 3130 |  Holy Cross
3115  Jalen Reed                =  -2.94      101  |   -2.16 3175 |   -0.78 2458 |  -11.15 2611 |  Michigan
3116  Anton Safin               =  -2.95      112  |   -1.68 3024 |   -1.26 2840 |  -23.46 3151 |  California Baptist
3117  Josiah Coleman            =  -2.96      341  |   -4.14 3267 |   +1.19  542 |   -9.73 2494 |  New Hampshire
3118  James Dyson-Merwe         =  -2.96      104  |   -1.24 2794 |   -1.72 3070 |  -21.43 3111 |  Evansville
3119  Aaron Hall                =  -2.97      121  |   -2.35 3205 |   -0.62 2299 |  -34.39 3245 |  Southern U.
3120  Deandre Jones             =  -2.98      198  |   -2.19 3178 |   -0.80 2473 |  -22.92 3139 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Ayden Carter              =  -2.99      242  |   -0.98 2592 |   -2.01 3152 |  -20.87 3097 |  Detroit Mercy
3122  Cortez Graham-Howard      =  -3.02      136  |   -1.57 2981 |   -1.44 2948 |  -28.81 3216 |  North Ala.
3123  Devon Arlington           =  -3.03      291  |   -2.98 3245 |   -0.05 1714 |  -15.83 2902 |  Stonehill
3124  Joel Cwik                 =  -3.03      199  |   -2.06 3151 |   -0.97 2621 |  -22.66 3134 |  Winthrop
3125  Noah Limol                =  -3.05      143  |   -1.85 3080 |   -1.21 2806 |  -24.05 3162 |  Mount St. Mary's
3126  Ken Walker                =  -3.06      173  |   -1.10 2695 |   -1.96 3142 |  -18.15 3016 |  Saint Peter's
3127  Teon Tindal               =  -3.06      183  |   -1.29 2824 |   -1.77 3079 |  -20.54 3085 |  South Carolina St.
3128  Jaden Ellis               =  -3.06      143  |   -1.68 3021 |   -1.39 2911 |  -19.47 3054 |  Army West Point
3129  Julien Smith              =  -3.07      121  |   -3.14 3252 |   +0.07 1586 |  -25.54 3181 |  Mount St. Mary's
3130  David Castillo            =  -3.07      316  |   -0.88 2528 |   -2.19 3186 |   -4.03 1969 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Chris Fields Jr.          =  -3.08      458  |   -0.57 2256 |   -2.51 3228 |  -21.47 3112 |  Oakland
3132  Camden Thompson           =  -3.08      228  |   -1.08 2673 |   -2.00 3150 |  -25.45 3180 |  Oakland
3133  Christian Richardson      =  -3.08      206  |   -0.74 2399 |   -2.34 3209 |  -38.25 3254 |  Alcorn
3134  Elijah Mitchell           =  -3.09      289  |   -1.85 3083 |   -1.24 2825 |  -27.55 3206 |  Prairie View
3135  Bobby Gardner             =  -3.10      375  |   -1.94 3115 |   -1.16 2767 |  -25.94 3188 |  UMES
3136  Nick Jones                =  -3.10      266  |   -1.12 2716 |   -1.98 3146 |  -17.06 2964 |  LSU New Orleans
3137  Gabe Pickens              =  -3.10      121  |   -1.49 2944 |   -1.61 3026 |  -22.45 3129 |  New Mexico St.
3138  Tajae Jones               =  -3.15      196  |   -2.10 3161 |   -1.05 2692 |  -25.77 3186 |  Wagner
3139  Tyrell Bowles             =  -3.19      283  |   -2.64 3228 |   -0.55 2227 |  -18.20 3017 |  LIU
3140  Roderick Williams Jr      =  -3.20      164  |   -1.42 2907 |   -1.79 3086 |  -17.51 2982 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Nathan Ojukwu             =  -3.23      151  |   -1.01 2620 |   -2.21 3192 |  -21.03 3102 |  Northwestern St.
3142  Davius Loury              =  -3.23      170  |   -2.35 3208 |   -0.87 2546 |  -27.77 3207 |  Chicago St.
3143  Tayshaun Wells            =  -3.23      226  |   -1.75 3048 |   -1.48 2964 |  -22.85 3137 |  Gardner-Webb
3144  Kahlil Singleton          =  -3.23      355  |   -1.54 2970 |   -1.69 3059 |  -15.29 2877 |  LSU New Orleans
3145  Kendall Blue              =  -3.24      204  |   -0.57 2258 |   -2.67 3242 |   -8.75 2407 |  St. Thomas (MN)
3146  Aidan Richard             =  -3.25      374  |   -2.27 3194 |   -0.98 2626 |  -15.62 2892 |  Holy Cross
3147  Khalil Farmer             =  -3.26      331  |   -1.37 2882 |   -1.88 3120 |  -19.91 3070 |  Rider
3148  Andre Pasha               =  -3.26      366  |   -1.91 3100 |   -1.35 2890 |  -12.56 2711 |  Bryant
3149  Michael Wilson Jr.        =  -3.29      438  |   -1.95 3118 |   -1.34 2884 |  -17.75 2994 |  Canisius
3150  Devin Booker              =  -3.31      259  |   -1.39 2888 |   -1.92 3130 |  -14.87 2855 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Max Ortega                =  -3.31      119  |   -1.88 3088 |   -1.44 2941 |  -27.98 3209 |  Loyola Maryland
3152  Jeremiah Kwarteng         =  -3.32      303  |   -2.01 3134 |   -1.31 2876 |  -18.86 3037 |  Morgan St.
3153  Shaedon Simpson           =  -3.33      129  |   -2.08 3156 |   -1.24 2827 |  -23.89 3158 |  Saint Peter's
3154  Jacoi Hutchinson          =  -3.34      353  |   -1.57 2979 |   -1.76 3077 |  -11.59 2646 |  Troy
3155  Jacen Holloway            =  -3.34      356  |   -2.74 3235 |   -0.60 2277 |  -10.57 2565 |  Army West Point
3156  Lance Stone               =  -3.34      259  |   -1.54 2967 |   -1.80 3091 |  -22.90 3138 |  Detroit Mercy
3157  Alex Montes               =  -3.35      174  |   -1.21 2780 |   -2.14 3179 |  -32.70 3238 |  Florida A&M
3158  Jermaine Coleman          =  -3.37      132  |   -1.78 3057 |   -1.59 3012 |  -26.52 3197 |  Youngstown St.
3159  Royal Blue Smith          =  -3.37      139  |   -1.29 2822 |   -2.09 3168 |  -11.76 2659 |  Arkansas St.
3160  Makoi Mabor Makoi         =  -3.37      279  |   -2.11 3164 |   -1.26 2838 |  -16.79 2954 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Olavi Suutela             =  -3.38      146  |   -0.93 2563 |   -2.45 3222 |  -20.60 3087 |  UC San Diego
3162  Braylhan Thomas           =  -3.39      184  |   -1.97 3125 |   -1.42 2927 |  -35.62 3250 |  Alcorn
3163  AJ Dent                   =  -3.39      386  |   -3.42 3261 |   +0.02 1635 |  -14.08 2809 |  Nicholls
3164  Danny Stephens            =  -3.40      239  |   -2.56 3223 |   -0.84 2516 |  -16.39 2930 |  Western Ill.
3165  Kobe Edwards              =  -3.40      128  |   -1.63 3004 |   -1.77 3082 |  -18.76 3033 |  Col. of Charleston
3166  Devin Davenport           =  -3.42      144  |   -1.78 3056 |   -1.64 3042 |  -33.59 3243 |  Eastern Ill.
3167  Xavier Istomin-Monroe     =  -3.43      161  |   -1.20 2770 |   -2.22 3194 |  -30.47 3231 |  Detroit Mercy
3168  Daveyon Lydner            =  -3.43      167  |   -1.94 3112 |   -1.49 2968 |  -26.38 3193 |  Coppin St.
3169  Kehlin Farooq             =  -3.44      267  |   -1.13 2719 |   -2.32 3202 |  -25.34 3179 |  Texas Southern
3170  Chas Lewless              =  -3.44      364  |   -1.39 2893 |   -2.05 3161 |  -16.14 2917 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Jackson Skipper           =  -3.45      202  |   -1.82 3072 |   -1.62 3033 |  -23.83 3157 |  Gardner-Webb
3172  Anthony Arrington, Jr.    =  -3.45      316  |   -1.34 2856 |   -2.11 3172 |  -18.32 3019 |  Mount St. Mary's
3173  Trent Edwards             =  -3.45      381  |   -3.27 3255 |   -0.18 1845 |  -16.89 2959 |  Morgan St.
3174  Zine Eddine Bedri         =  -3.45      160  |   -1.02 2625 |   -2.44 3219 |  -10.53 2558 |  San Jose St.
3175  Tymias Williams           =  -3.46      401  |   -2.33 3201 |   -1.13 2750 |  -26.06 3189 |  Mississippi Val.
3176  Kaden Stuckey             =  -3.47      162  |   -1.34 2852 |   -2.13 3176 |  -27.19 3202 |  Le Moyne
3177  Godswill Erheriene        =  -3.47      379  |   -1.65 3011 |   -1.82 3100 |  -18.46 3027 |  UIW
3178  Grant Whitaker            =  -3.48      151  |   -1.05 2651 |   -2.43 3218 |  -24.98 3173 |  Bellarmine
3179  Ben Kalonji               =  -3.49      237  |   -2.67 3230 |   -0.82 2489 |  -22.12 3125 |  Chicago St.
3180  Jalen Brown               =  -3.50      200  |   -2.23 3187 |   -1.26 2843 |  -21.83 3121 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Mario Tatum, Jr.          =  -3.51      406  |   -1.69 3032 |   -1.82 3101 |  -14.79 2853 |  NJIT
3182  Ries Naugle               =  -3.51      382  |   -2.14 3169 |   -1.37 2903 |  -14.14 2814 |  USC Upstate
3183  Tayeshawn Cunningham-Pemb =  -3.53      305  |   -1.72 3040 |   -1.82 3099 |  -16.74 2950 |  Quinnipiac
3184  Marko Markovic            =  -3.55      118  |   -2.26 3191 |   -1.29 2863 |  -29.24 3219 |  East Texas A&M
3185  Kelcy Phipps              =  -3.55      287  |   -1.69 3033 |   -1.86 3114 |  -16.19 2920 |  UNC Asheville
3186  Marcos Gonzales           =  -3.55      125  |   -0.86 2509 |   -2.69 3245 |  -28.89 3217 |  The Citadel
3187  Gideon Ekukwai            =  -3.56      190  |   -1.37 2877 |   -2.19 3187 |  -15.13 2869 |  Delaware St.
3188  James Jones               =  -3.57      236  |   -3.08 3250 |   -0.48 2157 |  -18.78 3034 |  Central Conn. St.
3189  Rob Diaz III              =  -3.57      354  |   -1.78 3054 |   -1.80 3090 |  -13.19 2754 |  North Dakota St.
3190  Keenan Garner             =  -3.58      339  |   -0.87 2515 |   -2.71 3247 |  -15.44 2884 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Ralph Martino Jr.         =  -3.58      239  |   -1.45 2925 |   -2.13 3177 |  -31.65 3234 |  Florida A&M
3192  Elijah Elliott            =  -3.58      301  |   -1.73 3043 |   -1.85 3111 |  -14.16 2818 |  North Florida
3193  Shelton Henton            =  -3.58      198  |   -1.36 2869 |   -2.23 3195 |  -16.40 2932 |  Lafayette
3194  Deraje Agbaosi            =  -3.61      357  |   -2.53 3220 |   -1.08 2716 |  -17.91 3000 |  Mercyhurst
3195  Braylon Johnson           =  -3.61      195  |   -1.28 2814 |   -2.34 3206 |  -41.38 3261 |  Ark.-Pine Bluff
3196  Denver Anglin             =  -3.62      365  |   -1.29 2828 |   -2.33 3205 |  -10.02 2524 |  Merrimack
3197  Jozohn Price              =  -3.63      143  |   -1.12 2707 |   -2.52 3230 |  -33.01 3240 |  N.C. Central
3198  Devin Ceaser              =  -3.65      250  |   -3.15 3253 |   -0.49 2164 |  -19.06 3045 |  UMBC
3199  Luke Mayberry             =  -3.66      145  |   -2.81 3238 |   -0.84 2518 |  -23.82 3156 |  Navy
3200  Alfred Worrell Jr.        =  -3.67      380  |   -1.28 2815 |   -2.39 3213 |  -17.29 2972 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Daniel Dormu              =  -3.67      259  |   -1.48 2938 |   -2.20 3188 |  -28.50 3213 |  Southern U.
3202  Jahmari Hamilton-Brown    =  -3.68      157  |   -2.09 3157 |   -1.59 3016 |  -46.23 3266 |  Ark.-Pine Bluff
3203  Carter Berg-McLean        =  -3.68      343  |   -2.05 3145 |   -1.63 3037 |  -16.79 2953 |  Loyola Maryland
3204  Khalil Badru              =  -3.69      232  |   -0.46 2173 |   -3.23 3263 |  -13.21 2755 |  Vermont
3205  Jayden Kelsey             =  -3.70      182  |   -1.84 3079 |   -1.86 3113 |  -17.04 2963 |  Binghamton
3206  Malek Robinson            =  -3.71      330  |   -2.10 3160 |   -1.61 3024 |  -19.74 3068 |  Chicago St.
3207  Tyler Spratt              =  -3.71      295  |   -1.76 3052 |   -1.94 3138 |  -22.64 3133 |  Detroit Mercy
3208  Ace Valentine             =  -3.71      297  |   -1.19 2767 |   -2.51 3227 |  -19.64 3060 |  Robert Morris
3209  Nate Fouts                =  -3.72      342  |   -2.25 3190 |   -1.46 2960 |  -21.18 3106 |  Canisius
3210  John Kelly                =  -3.75      280  |   -3.00 3247 |   -0.75 2433 |  -19.41 3051 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Deondrea Lindsey          =  -3.78      203  |   -2.72 3233 |   -1.06 2706 |  -15.40 2882 |  Tennessee St.
3212  Jordan Lowery             =  -3.79      192  |   -1.82 3068 |   -1.97 3145 |  -24.91 3171 |  Cleveland St.
3213  Kean Webb                 =  -3.80      224  |   -2.31 3199 |   -1.49 2972 |  -21.99 3123 |  UAlbany
3214  Karris Bilal              =  -3.82      478  |   -2.77 3236 |   -1.05 2698 |  -20.99 3100 |  Texas Southern
3215  Rayvon Griffith           =  -3.84      251  |   -0.09 1801 |   -3.75 3267 |  -23.39 3150 |  Cleveland St.
3216  Rex Stirling              =  -3.84      128  |   -1.88 3089 |   -1.96 3143 |  -36.63 3252 |  Jacksonville
3217  Darrion Sutton            =  -3.84      236  |   -1.29 2825 |   -2.55 3235 |  -22.32 3127 |  Southeast Mo. St.
3218  Vince Buzelis             =  -3.85      359  |   -1.94 3116 |   -1.90 3127 |   -9.08 2430 |  South Dakota
3219  Jahseem Felton            =  -3.85      136  |   -1.85 3081 |   -2.00 3151 |  -41.24 3260 |  Alcorn
3220  Nicholas McLean           =  -3.90      181  |   -1.47 2933 |   -2.42 3217 |  -21.35 3108 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Mike James                =  -3.91      292  |   -1.81 3067 |   -2.10 3170 |  -25.69 3184 |  Alabama St.
3222  Juok Riak                 =  -3.91      148  |   -1.23 2787 |   -2.69 3244 |  -29.62 3225 |  Southern Utah
3223  Pavle Stosic              =  -3.91      192  |   -0.75 2403 |   -3.17 3261 |  -26.29 3191 |  FDU
3224  Chandler Davis            =  -3.93      223  |   -2.54 3221 |   -1.39 2909 |  -31.72 3235 |  Florida A&M
3225  Juaquin Dixon             =  -3.97      187  |   -2.70 3232 |   -1.27 2850 |  -24.65 3168 |  West Ga.
3226  Trenton Ruth              =  -3.98      284  |   -2.36 3209 |   -1.62 3030 |  -18.87 3039 |  Stonehill
3227  Dorian McMillian          =  -4.01      427  |   -3.08 3249 |   -0.93 2593 |  -24.71 3169 |  Jackson St.
3228  Josh Pratt                =  -4.02      261  |   -2.00 3132 |   -2.03 3156 |   -6.27 2171 |  Columbia
3229  Calvin Sirmans            =  -4.05      330  |   -1.38 2887 |   -2.66 3240 |  -34.42 3246 |  Alcorn
3230  Jai’chaunn Hayes          =  -4.05      298  |   -1.98 3126 |   -2.07 3165 |  -39.88 3258 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  MACALEAB.RICH             =  -4.11      140  |   -2.28 3196 |   -1.83 3108 |  -46.85 3267 |  Ark.-Pine Bluff
3232  Drew McKenna              =  -4.13      263  |   -3.37 3260 |   -0.76 2439 |  -16.21 2921 |  New Hampshire
3233  Bryan Akanmu              =  -4.14      100  |   -1.32 2842 |   -2.82 3252 |  -43.90 3264 |  Chicago St.
3234  Jesse Mcintosh            =  -4.15      189  |   -0.78 2437 |   -3.37 3264 |  -22.21 3126 |  William & Mary
3235  Victor Ezeh               =  -4.15      322  |   -3.34 3259 |   -0.81 2485 |  -26.93 3200 |  UMES
3236  Alvin Cole                =  -4.20      297  |   -2.59 3226 |   -1.61 3028 |  -29.60 3224 |  UMES
3237  Geoff Sprouse             =  -4.22      365  |   -3.02 3248 |   -1.20 2803 |  -18.44 3026 |  Mercyhurst
3238  LeBron Thomas             =  -4.22      121  |   -2.10 3162 |   -2.12 3175 |  -26.45 3196 |  Green Bay
3239  Flash Burton              =  -4.24      328  |   -2.19 3179 |   -2.04 3160 |  -19.99 3072 |  UMBC
3240  Patrick O'Brien           =  -4.25      202  |   -3.47 3262 |   -0.78 2457 |  -23.90 3159 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Zach Kraft                =  -4.28      291  |   -1.61 2995 |   -2.66 3241 |  -16.03 2909 |  North Dakota
3242  Armari Carraway           =  -4.30      180  |   -2.13 3167 |   -2.17 3181 |  -29.47 3222 |  Chicago St.
3243  Micah Bell                =  -4.31      222  |   -2.43 3212 |   -1.87 3116 |  -32.68 3237 |  Prairie View
3244  Bryce Baker               =  -4.34      360  |   -1.12 2717 |   -3.21 3262 |  -22.07 3124 |  Rider
3245  CJ Smith                  =  -4.36      283  |   -1.76 3049 |   -2.60 3237 |  -39.81 3257 |  Ark.-Pine Bluff
3246  Ben Pearce                =  -4.36      325  |   -2.47 3215 |   -1.89 3123 |  -13.56 2774 |  Manhattan
3247  Jaden Miller              =  -4.38      183  |   -0.81 2469 |   -3.57 3266 |  -33.68 3244 |  Eastern Ill.
3248  Brandon Weston            =  -4.41      257  |   -1.88 3091 |   -2.53 3232 |  -19.74 3067 |  Southern Miss.
3249  DeAndre Craig             =  -4.42      334  |   -1.36 2868 |   -3.06 3260 |  -14.18 2819 |  Purdue Fort Wayne
3250  Dayjaun Anderson          =  -4.44      431  |   -1.62 2997 |   -2.82 3251 |  -20.41 3080 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Marqueas Bell             =  -4.50      274  |   -1.64 3007 |   -2.86 3254 |  -20.70 3092 |  Southeast Mo. St.
3252  Nikk Williams             =  -4.50      240  |   -3.61 3265 |   -0.89 2558 |  -32.75 3239 |  Jackson St.
3253  Trey Thomas               =  -4.56      354  |   -2.29 3197 |   -2.28 3198 |  -33.07 3241 |  Alcorn
3254  Gabriel Martinez          =  -4.57      323  |   -2.06 3152 |   -2.51 3226 |  -30.81 3232 |  Mississippi Val.
3255  Everett Barnes            =  -4.63      204  |   -3.00 3246 |   -1.63 3038 |  -26.45 3195 |  Loyola Maryland
3256  Markus Blackwell          =  -4.84      112  |   -3.29 3256 |   -1.55 2999 |  -45.91 3265 |  Eastern Ill.
3257  Preist Ryan               =  -4.86      388  |   -2.69 3231 |   -2.17 3182 |  -20.10 3075 |  Canisius
3258  Killian Gribben           =  -4.88      206  |   -2.87 3241 |   -2.02 3153 |  -25.21 3175 |  Maine
3259  Josh Powell               =  -5.04      217  |   -2.32 3200 |   -2.72 3248 |  -41.57 3262 |  Alcorn
3260  Daisean Williford         =  -5.08      369  |   -2.10 3159 |   -2.99 3258 |  -29.95 3227 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Jalen Tatum               =  -5.18      406  |   -3.29 3257 |   -1.89 3121 |  -38.08 3253 |  Ark.-Pine Bluff
3262  Kalli Johnson             =  -5.28      243  |   -2.31 3198 |   -2.97 3256 |  -43.83 3263 |  Ark.-Pine Bluff
3263  Clinton Efinda            =  -5.34      431  |   -2.44 3213 |   -2.90 3255 |  -21.07 3103 |  Canisius
3264  Treven Raymon             =  -5.57      218  |   -2.58 3225 |   -2.99 3259 |  -25.79 3187 |  South Carolina St.
3265  Ma'Kye Taylor             =  -5.93      308  |   -3.10 3251 |   -2.83 3253 |  -38.86 3255 |  Alcorn
3266  Jaden Kempson             =  -5.93      375  |   -3.90 3266 |   -2.03 3157 |  -31.05 3233 |  Florida A&M
3267  Saadiq Moore              =  -6.80      323  |   -4.32 3268 |   -2.48 3224 |  -34.53 3247 |  UMES
3268  Creed Williamson          =  -7.33      323  |   -3.55 3264 |   -3.78 3268 |  -48.08 3268 |  Ark.-Pine Bluff
```
