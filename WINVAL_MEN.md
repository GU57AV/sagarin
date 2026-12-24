# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-23. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 23 Wednesday, 2230 games between Division I teams.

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
   2  Tyler Tanner              =  +7.30      414  |   +3.27   34 |   +4.03    4 |  +31.85   10 |  Vanderbilt
   3  Pryce Sandfort            =  +6.66      408  |   +5.37    1 |   +1.30  468 |  +26.04   52 |  Nebraska
   4  Quinn Ellis               =  +6.58      484  |   +3.59   20 |   +3.00   22 |  +20.06  177 |  St. John's (NY)
   5  Austin Goosby             =  +6.43      376  |   +2.64  103 |   +3.78    5 |  +30.12   18 |  Texas
   6  Dedan Thomas Jr.          =  +6.24      405  |   +3.32   31 |   +2.91   27 |  +22.91  105 |  Houston
   7  Quentin Coleman           =  +6.17      329  |   +4.92    3 |   +1.25  494 |  +29.04   24 |  Illinois
   8  Andrej Stojakovic         =  +5.97      339  |   +5.27    2 |   +0.70  911 |  +29.04   25 |  Illinois
   9  Mason Falslev             =  +5.87      422  |   +4.30    6 |   +1.57  320 |  +25.63   58 |  Utah St.
  10  Caleb Holt                =  +5.81      406  |   +3.37   28 |   +2.44   70 |  +21.17  146 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Shelton Henderson         =  +5.78      417  |   +1.66  386 |   +4.12    3 |  +26.57   47 |  Miami (FL)
  12  Ben Henshall              =  +5.64      324  |   +2.86   71 |   +2.78   36 |  +26.42   48 |  Ole Miss
  13  Dallin Hall               =  +5.62      435  |   +4.23    7 |   +1.40  407 |  +24.81   68 |  Utah St.
  14  Brady Koehler             =  +5.60      408  |   +4.14   10 |   +1.47  373 |  +18.23  235 |  Notre Dame
  15  Tounde Yessoufou          =  +5.59      386  |   +1.86  311 |   +3.72    6 |  +21.37  137 |  St. John's (NY)
  16  Jaylen Petty              =  +5.58      368  |   +2.90   64 |   +2.68   47 |  +26.97   41 |  UCLA
  17  Cayden Boozer             =  +5.56      308  |   +2.64  104 |   +2.93   26 |  +22.80  108 |  Duke
  18  Donovan Dent              =  +5.53      458  |   +3.20   38 |   +2.33   85 |  +23.02  102 |  LSU
  19  Brayden Shorter           =  +5.52      310  |   +2.84   77 |   +2.67   49 |  +28.44   30 |  Murray St.
  20  Robert Wright III         =  +5.47      316  |   +3.82   15 |   +1.65  265 |  +24.12   78 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Tomislav Ivisic           =  +5.45      289  |   +3.95   12 |   +1.50  355 |  +31.88    9 |  Illinois
  22  Narcisse Ngoy             =  +5.38      210  |   +1.90  298 |   +3.48    7 |  +30.68   15 |  Auburn
  23  Jermaine O'Neal Jr.       =  +5.36      186  |   +2.65   98 |   +2.71   43 |  +35.51    3 |  SMU
  24  Royce Parham              =  +5.29      398  |   +2.71   92 |   +2.58   55 |  +20.70  161 |  Marquette
  25  Johann Grünloh            =  +5.29      388  |   +1.81  328 |   +3.48    8 |  +22.97  103 |  Virginia
  26  Adam Clark                =  +5.18      409  |   +2.79   82 |   +2.39   76 |  +22.77  110 |  Ole Miss
  27  Darren Harris             =  +5.17      392  |   +4.20    9 |   +0.97  697 |  +26.28   51 |  Indiana
  28  Jaeden Mustaf             =  +5.17      345  |   +2.56  122 |   +2.61   54 |  +27.24   38 |  Indiana
  29  Cruz Davis                =  +4.99      398  |   +1.55  445 |   +3.44    9 |  +20.30  173 |  Texas Tech
  30  Brent Bland               =  +4.97      225  |   +3.04   46 |   +1.93  164 |  +33.67    5 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Nikola Kusturica          =  +4.95      379  |   +2.46  144 |   +2.49   62 |  +25.09   65 |  UCLA
  32  Zavier Zens               =  +4.94      277  |   +3.48   22 |   +1.47  374 |  +29.32   23 |  Illinois
  33  Tre White                 =  +4.94      400  |   +2.68   96 |   +2.26  103 |  +18.75  216 |  Kansas
  34  John Mobley Jr.           =  +4.92      453  |   +3.73   16 |   +1.19  541 |  +12.33  536 |  Ohio St.
  35  Ryan Moesch               =  +4.91      389  |   +2.45  146 |   +2.46   68 |  +23.15   97 |  Syracuse
  36  Lincoln Williams          =  +4.88      207  |   +3.84   13 |   +1.05  635 |  +31.72   11 |  Illinois
  37  JJ Andrews                =  +4.85      268  |   +2.15  209 |   +2.70   44 |  +22.63  113 |  Arkansas
  38  Josh Clark                =  +4.85      192  |   +3.01   49 |   +1.84  193 |  +29.96   19 |  Marquette
  39  Samet Yigitoglu           =  +4.83      279  |   +1.94  278 |   +2.89   30 |  +29.73   21 |  Indiana
  40  Ethan Brown               =  +4.74      345  |   +2.56  120 |   +2.17  117 |  +27.38   37 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Urban Klavzar             =  +4.74      301  |   +2.82   78 |   +1.91  167 |  +22.07  121 |  Florida
  42  Thijs De Ridder           =  +4.74      355  |   +2.92   63 |   +1.82  200 |  +23.29   92 |  Virginia
  43  Jalil Bethea              =  +4.73      306  |   +2.08  229 |   +2.65   51 |  +23.21   95 |  Pittsburgh
  44  Michael Ruzic             =  +4.73      302  |   +2.88   68 |   +1.85  190 |  +26.60   46 |  LSU
  45  Coen Carr                 =  +4.72      284  |   +2.45  147 |   +2.27   99 |  +21.96  124 |  Michigan St.
  46  Chase Foster              =  +4.70      413  |   +2.96   57 |   +1.75  223 |  +19.84  180 |  Pittsburgh
  47  Miles Heide               =  +4.70      244  |   +1.55  444 |   +3.15   16 |  +24.34   73 |  Virginia Tech
  48  Braylon Mullins           =  +4.68      365  |   +3.45   24 |   +1.22  512 |  +18.24  233 |  UConn
  49  Asim Djulovic             =  +4.67      391  |   +2.97   56 |   +1.70  249 |  +14.73  403 |  Butler
  50  Jake Hall                 =  +4.66      434  |   +2.11  218 |   +2.55   56 |  +12.28  542 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Brandon Williams          =  +4.59      226  |   +2.41  154 |   +2.19  116 |  +33.59    6 |  UCLA
  52  Joseph Tugler             =  +4.58      330  |   +2.85   75 |   +1.73  231 |  +21.11  149 |  Houston
  53  Braden Huff               =  +4.57      346  |   +2.47  142 |   +2.10  131 |  +12.42  532 |  Gonzaga
  54  Eric Dailey Jr.           =  +4.55      360  |   +1.86  313 |   +2.69   45 |  +25.31   63 |  UCLA
  55  David Punch               =  +4.53      369  |   +3.42   25 |   +1.11  603 |  +25.84   56 |  Texas
  56  Thomas Haugh              =  +4.51      411  |   +3.82   14 |   +0.69  921 |  +17.02  290 |  Florida
  57  Joe Philon III            =  +4.49      268  |   +2.78   85 |   +1.72  239 |  +29.53   22 |  UCLA
  58  Alijah Arenas             =  +4.46      421  |   +2.24  190 |   +2.22  111 |  +17.82  252 |  Southern California
  59  Caleb Gaskins             =  +4.46      294  |   +1.15  665 |   +3.31   13 |  +31.43   12 |  Miami (FL)
  60  Tre Singleton             =  +4.44      375  |   +1.31  574 |   +3.13   18 |  +21.22  144 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Matas Vokietaitis         =  +4.44      351  |   +1.64  396 |   +2.80   34 |  +27.02   40 |  Texas
  62  Jeremy Dent-Smith         =  +4.43      396  |   +3.62   19 |   +0.81  814 |  +13.23  482 |  Saint Mary's (CA)
  63  Jayden Ross               =  +4.42      382  |   +2.16  206 |   +2.26  105 |  +17.84  251 |  UConn
  64  Adonis Ratliff            =  +4.40      271  |   +2.63  105 |   +1.77  210 |  +24.31   74 |  Southern California
  65  Jeremy Fears Jr.          =  +4.40      381  |   +2.09  224 |   +2.31   91 |  +18.06  242 |  Michigan St.
  66  Baba Oladotun             =  +4.39      239  |   +1.50  470 |   +2.89   29 |  +17.59  267 |  Maryland
  67  Amari Allen               =  +4.38      424  |   +2.89   67 |   +1.50  364 |   +7.37  933 |  Alabama
  68  Cale Jacobsen             =  +4.38      346  |   +1.09  702 |   +3.29   14 |  +23.05  100 |  Nebraska
  69  Gavin Hightower           =  +4.38      255  |   -0.11 1824 |   +4.48    2 |  +17.68  261 |  Providence
  70  Robert Fields             =  +4.36      325  |   +2.79   83 |   +1.58  318 |  +23.39   90 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Bryce Lindsay             =  +4.36      335  |   +2.86   72 |   +1.50  359 |  +24.11   79 |  Indiana
  72  Jalen Cox                 =  +4.32      198  |   +1.29  587 |   +3.03   21 |  +30.50   16 |  Southern California
  73  Isaiah Johnson            =  +4.31      386  |   +2.27  181 |   +2.04  143 |  +23.68   88 |  Texas
  74  Jamichael Stillwell       =  +4.31      256  |   +1.36  537 |   +2.94   24 |  +22.46  116 |  Texas Tech
  75  Ryan Prather Jr.          =  +4.31      380  |   +2.07  234 |   +2.24  109 |  +21.25  143 |  Iowa St.
  76  Isaac Asuma               =  +4.29      382  |   +2.02  250 |   +2.27  102 |  +17.52  269 |  Minnesota
  77  J.P. Estrella             =  +4.29      337  |   +3.41   26 |   +0.87  768 |  +11.85  565 |  Michigan
  78  Kashie Natt               =  +4.27      371  |   +3.23   37 |   +1.04  643 |  +18.50  223 |  Oklahoma St.
  79  Trevan Leonhardt          =  +4.24      227  |   +2.65  100 |   +1.59  301 |  +31.00   14 |  Nebraska
  80  Lovro Urbiha              =  +4.23      340  |   +2.35  163 |   +1.89  176 |  +20.31  172 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Kevair Kennedy            =  +4.22      461  |   +3.19   39 |   +1.03  650 |  +16.42  319 |  Wake Forest
  82  Tae Simmons               =  +4.22      272  |   +3.11   41 |   +1.12  598 |  +19.69  186 |  San Diego St.
  83  Sebastian Williams-Adams  =  +4.22      312  |   +2.40  156 |   +1.82  201 |  +29.74   20 |  Vanderbilt
  84  Sam Lewis                 =  +4.22      364  |   +1.84  318 |   +2.37   80 |  +21.87  127 |  Virginia
  85  Chandler Bing             =  +4.21      330  |   +2.57  118 |   +1.65  270 |  +28.85   27 |  Vanderbilt
  86  Elijah Perryman           =  +4.19      236  |   +2.57  114 |   +1.61  293 |  +25.46   62 |  Cincinnati
  87  Seydou Traore             =  +4.18      280  |   +2.82   79 |   +1.36  429 |  +23.73   86 |  West Virginia
  88  Brandon Benjamin          =  +4.18      283  |   +1.49  476 |   +2.69   46 |  +23.04  101 |  Boston College
  89  Leroy Blyden Jr.          =  +4.17      392  |   +1.38  528 |   +2.79   35 |  +18.08  241 |  Kansas
  90  Paul Djobet               =  +4.16      397  |   +2.26  184 |   +1.90  172 |  +21.21  145 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Zak Smrekar               =  +4.16      416  |   +2.53  126 |   +1.63  283 |  +17.22  278 |  Boston College
  92  Tyran Stokes              =  +4.16      286  |   +1.87  306 |   +2.29   95 |  +18.80  213 |  Kansas
  93  Tamin Lipsey              =  +4.15      389  |   -0.35 2076 |   +4.50    1 |  +21.25  142 |  Iowa St.
  94  Dovydas Butka             =  +4.14      423  |   +1.66  389 |   +2.48   65 |  +12.72  517 |  Boise St.
  95  Jordan Scott              =  +4.14      321  |   +1.71  368 |   +2.44   72 |  +17.74  258 |  Michigan St.
  96  Martin Somerville         =  +4.12      300  |   +2.79   84 |   +1.33  446 |  +24.23   75 |  West Virginia
  97  Mo Dioubate               =  +4.09      322  |   +2.57  116 |   +1.52  349 |  +23.74   84 |  LSU
  98  Sananda Fru               =  +4.07      325  |   +0.95  811 |   +3.12   20 |  +21.28  140 |  Marquette
  99  Adrien Stevens            =  +4.06      367  |   +2.69   95 |   +1.38  423 |  +19.23  203 |  Marquette
 100  Nojus Indrusaitis         =  +4.06      356  |   +2.79   81 |   +1.26  491 |  +16.18  333 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Tyler Tejada              =  +4.05      351  |   +1.92  287 |   +2.13  126 |  +20.19  175 |  Cincinnati
 102  Vincent Iwuchukwu         =  +4.05      343  |   +4.22    8 |   -0.17 1829 |  +14.80  399 |  Georgetown
 103  Blake Barkley             =  +4.02      283  |   +2.15  210 |   +1.87  181 |  +18.91  209 |  Grand Canyon
 104  Layden Blocker            =  +4.02      357  |   +0.79  926 |   +3.23   15 |  +16.70  307 |  DePaul
 105  Peter Bandelj             =  +4.00      316  |   +1.49  477 |   +2.51   59 |  +15.54  365 |  Nevada
 106  Ben Hammond               =  +3.99      381  |   +2.35  164 |   +1.65  266 |  +18.42  229 |  Virginia Tech
 107  Trevin Jirak              =  +3.99      256  |   +2.86   73 |   +1.13  577 |  +21.64  132 |  Iowa
 108  JJ Mandaquit              =  +3.96      429  |   +1.61  414 |   +2.35   84 |  +16.87  300 |  Arizona
 109  Moustapha Thiam           =  +3.94      230  |   +2.59  111 |   +1.36  432 |  +15.16  380 |  Michigan
 110  Cooper Koch               =  +3.94      340  |   +2.26  183 |   +1.68  256 |  +17.77  255 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jacob Cofie               =  +3.93      310  |   +1.39  521 |   +2.54   57 |  +21.28  139 |  Southern California
 112  Juan Fernández            =  +3.93      339  |   +1.58  431 |   +2.36   82 |  +16.74  304 |  South Carolina
 113  Stefan Vaaks              =  +3.92      312  |   +3.45   23 |   +0.47 1128 |  +26.01   53 |  Illinois
 114  Kur Teng                  =  +3.92      196  |   +3.02   48 |   +0.90  743 |  +25.56   60 |  Michigan St.
 115  Tyler Betsey              =  +3.92      391  |   +2.48  140 |   +1.44  396 |  +17.99  245 |  BYU
 116  Tyshawn Archie            =  +3.88      191  |   +1.58  428 |   +2.30   93 |  +32.01    8 |  Texas A&M
 117  Flory Bidunga             =  +3.88      375  |   +2.59  109 |   +1.28  480 |  +11.23  602 |  Louisville
 118  Damarion Dennis           =  +3.88      248  |   +1.20  635 |   +2.68   48 |  +24.61   70 |  Texas Tech
 119  Mason Williams            =  +3.86      247  |   +2.93   61 |   +0.94  723 |  +18.05  243 |  Kentucky
 120  Santiago Trouet           =  +3.86      254  |   +1.62  403 |   +2.24  108 |  +25.08   66 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  John Blackwell            =  +3.86      365  |   +2.05  238 |   +1.81  205 |  +17.29  276 |  Duke
 122  Trey Kaufman-Renn         =  +3.85      353  |   +1.44  498 |   +2.41   74 |  +18.31  230 |  Kansas
 123  Jesse McCulloch           =  +3.85      103  |   +2.14  213 |   +1.71  247 |  +33.98    4 |  Michigan St.
 124  Simon Majok               =  +3.84      213  |   +1.36  539 |   +2.48   66 |  +20.26  174 |  Nevada
 125  Leonardo Marangon         =  +3.83      210  |   +1.94  276 |   +1.89  174 |  +16.42  321 |  Providence
 126  Somto Cyril               =  +3.83      288  |   +1.96  272 |   +1.87  183 |  +28.03   34 |  Miami (FL)
 127  Mark Morano               =  +3.80      287  |   +2.00  257 |   +1.80  206 |  +26.76   43 |  Syracuse
 128  Aiden Sherrell            =  +3.79      375  |   +2.30  173 |   +1.49  366 |  +25.57   59 |  Indiana
 129  Junior County             =  +3.79      225  |   +2.14  214 |   +1.65  263 |  +20.97  156 |  UConn
 130  Brenen Lorient            =  +3.79      304  |   +2.53  129 |   +1.26  492 |  +20.87  158 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Tyler Boston              =  +3.79      385  |   +0.46 1218 |   +3.33   10 |  +16.74  303 |  Seattle U
 132  Jackson McAndrew          =  +3.77      304  |   +3.29   32 |   +0.48 1118 |  +12.94  502 |  Creighton
 133  Miles Sadler              =  +3.77      388  |   +2.81   80 |   +0.96  714 |  +19.94  179 |  West Virginia
 134  Derek Dixon               =  +3.75      433  |   +1.93  282 |   +1.82  197 |  +16.44  318 |  Arizona
 135  Hampton Sanders           =  +3.75      268  |   +2.95   59 |   +0.80  827 |  +16.29  328 |  Columbia
 136  Jackson Shelstad          =  +3.74      428  |   +1.24  613 |   +2.50   60 |  +10.20  689 |  Louisville
 137  Kael Combs                =  +3.73      251  |   +2.65   99 |   +1.08  625 |  +19.78  183 |  Iowa
 138  Jacob Walker              =  +3.72      359  |   +2.00  256 |   +1.72  243 |  +17.70  260 |  Oklahoma St.
 139  Jayden Leverett           =  +3.71      129  |   +2.01  254 |   +1.70  250 |  +38.72    1 |  Vanderbilt
 140  Chance Mallory            =  +3.71      346  |   +3.01   50 |   +0.70  915 |  +20.56  166 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Mike McNair, Jr.          =  +3.69      341  |   +2.31  170 |   +1.38  419 |  +11.29  597 |  Maryland
 142  Pavle Nikolic             =  +3.67      190  |   +1.53  454 |   +2.14  123 |  +26.97   42 |  Murray St.
 143  Luke Almodovar            =  +3.66      324  |   +2.95   58 |   +0.71  900 |   +8.50  832 |  Memphis
 144  Jalen Shelley             =  +3.66      340  |   +2.57  117 |   +1.09  619 |  +19.57  193 |  Texas A&M
 145  Isaac Garrett             =  +3.66      320  |   +1.95  274 |   +1.71  248 |  +18.52  222 |  High Point
 146  Ace Glass III             =  +3.63      315  |   +2.05  240 |   +1.58  317 |  +28.43   31 |  Vanderbilt
 147  Amadou Seini              =  +3.62      191  |   +1.37  532 |   +2.25  106 |  +27.97   35 |  West Virginia
 148  Alex Condon               =  +3.62      365  |   +1.91  291 |   +1.71  245 |  +17.01  294 |  Florida
 149  Seth Trimble              =  +3.62      246  |   +2.42  153 |   +1.21  525 |  +11.19  606 |  Louisville
 150  Keanu Dawes               =  +3.61      285  |   +1.98  266 |   +1.62  287 |  +20.37  171 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Justin Ray                =  +3.60      384  |   +4.46    5 |   -0.86 2532 |  +16.63  311 |  Wake Forest
 152  Mason Williams            =  +3.60      312  |   +1.87  309 |   +1.73  232 |  +17.67  264 |  Seattle U
 153  Josh Hubbard              =  +3.59      426  |   +2.09  223 |   +1.50  360 |  +11.38  595 |  Mississippi St.
 154  Brayden Fagbemi           =  +3.59      174  |   +1.52  457 |   +2.07  138 |  +19.53  194 |  UC Davis
 155  Baye Ndongo               =  +3.59      408  |   +2.29  176 |   +1.29  471 |  +17.09  283 |  Pittsburgh
 156  Ilias Kamardine           =  +3.58      364  |   +1.67  381 |   +1.91  168 |  +21.11  150 |  Ole Miss
 157  Preston Edmead            =  +3.58      423  |   +3.96   11 |   -0.38 2059 |  +16.19  331 |  NC State
 158  Kam Williams              =  +3.58      219  |   +0.81  915 |   +2.77   38 |  +16.61  312 |  Kentucky
 159  Blake Harper              =  +3.58      378  |   +2.77   86 |   +0.81  818 |  +14.37  424 |  VCU
 160  Christian Bliss           =  +3.58      294  |   +0.83  894 |   +2.74   40 |  +15.67  354 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Leon Bond III             =  +3.57      229  |   +0.45 1234 |   +3.13   19 |  +23.73   87 |  Iowa St.
 162  Davi Remagen              =  +3.57      332  |   +2.29  178 |   +1.28  481 |   +8.04  866 |  UT Martin
 163  Blake Ellwein             =  +3.56      129  |   +1.75  347 |   +1.81  204 |  +22.88  106 |  South Dakota St.
 164  Abass Bodija              =  +3.54      282  |   +1.16  658 |   +2.38   78 |  +15.00  388 |  Fordham
 165  Elijah Williams           =  +3.54      221  |   +2.50  134 |   +1.04  642 |  +20.54  167 |  Baylor
 166  Chance Gladden            =  +3.54      329  |   +3.27   35 |   +0.27 1353 |  +15.63  357 |  San Diego St.
 167  Jason Rivera-Torres       =  +3.53      318  |   +1.15  666 |   +2.38   79 |  +16.36  323 |  High Point
 168  DeWayne Brown II          =  +3.52      343  |   +1.09  704 |   +2.44   71 |  +13.42  475 |  Tennessee
 169  Chase McCarty             =  +3.52      232  |   +0.87  863 |   +2.65   52 |  +20.85  159 |  Houston
 170  Sadiq White Jr.           =  +3.52      285  |   +1.88  304 |   +1.63  278 |  +21.83  129 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Keyshawn Hall             =  +3.51      455  |   +2.36  161 |   +1.15  571 |  +16.55  314 |  St. John's (NY)
 172  Joel Foxwell              =  +3.51      444  |   +1.59  423 |   +1.92  165 |  +14.71  406 |  Arizona St.
 173  Dame Sarr                 =  +3.50      340  |   +1.14  675 |   +2.37   81 |  +17.88  249 |  Duke
 174  DJ Thomas                 =  +3.50      306  |   +0.54 1144 |   +2.96   23 |  +18.76  215 |  TCU
 175  Ivan Kharchenkov          =  +3.49      351  |   +2.48  138 |   +1.01  667 |  +16.19  332 |  Arizona
 176  David Iweze               =  +3.48      132  |   +2.42  150 |   +1.06  632 |  +31.18   13 |  Cincinnati
 177  Abdi Bashir Jr.           =  +3.47      308  |   +2.61  106 |   +0.86  778 |  +23.76   83 |  LSU
 178  Benjamin Bill             =  +3.47      303  |   +2.50  135 |   +0.97  701 |  +13.16  486 |  St. Bonaventure
 179  Javan Buchanan            =  +3.47      241  |   +1.80  331 |   +1.66  261 |  +22.46  115 |  West Virginia
 180  Thomas Dowd               =  +3.47      325  |   +0.16 1532 |   +3.31   12 |  +18.44  225 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  BJ Davis                  =  +3.46      391  |   +0.98  786 |   +2.48   67 |  +10.16  696 |  Creighton
 182  Tim Ibukunoluwa           =  +3.44      502  |   +2.03  246 |   +1.41  403 |   +8.25  842 |  Siena
 183  Quentin Jones             =  +3.43      414  |   +2.90   65 |   +0.53 1056 |  +14.71  405 |  Saint Louis
 184  Riley Allenspach          =  +3.42      186  |   +2.53  127 |   +0.89  762 |  +25.92   55 |  Cincinnati
 185  Gavin Walsh               =  +3.42      340  |   +3.23   36 |   +0.18 1449 |  +13.53  465 |  UNCW
 186  DJ Hall                   =  +3.41      387  |   +3.04   44 |   +0.37 1224 |  +19.66  187 |  Texas St.
 187  Delrecco Gillespie        =  +3.40      298  |   +1.26  603 |   +2.14  124 |  +19.13  205 |  Houston
 188  Isaac Williams            =  +3.39      266  |   +1.48  484 |   +1.92  166 |  +18.20  238 |  Baylor
 189  Luka Bogavac              =  +3.39      198  |   +1.35  549 |   +2.04  142 |  +21.84  128 |  Oklahoma St.
 190  Chauncey Wiggins          =  +3.38      165  |   +2.18  203 |   +1.21  526 |  +15.65  355 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Kyler Theophile           =  +3.38      280  |   +2.23  192 |   +1.15  570 |  +11.74  572 |  Kennesaw St.
 192  Patrick Ngongba           =  +3.38      282  |   +0.72  991 |   +2.66   50 |  +17.98  246 |  Duke
 193  Berke Buyuktuncel         =  +3.38      320  |   +2.09  227 |   +1.29  475 |  +26.72   44 |  Vanderbilt
 194  Trent Pierce              =  +3.36      345  |   +2.37  159 |   +0.99  688 |  +14.24  429 |  Missouri
 195  Jayden Reid               =  +3.36      451  |   +1.85  316 |   +1.51  352 |   +7.33  941 |  Memphis
 196  Damarius Owens            =  +3.34      232  |   +1.26  607 |   +2.09  136 |  +22.64  112 |  Marquette
 197  William Berg              =  +3.34      270  |   +1.67  382 |   +1.67  259 |  +14.94  393 |  Wichita St.
 198  Latrell Allmond           =  +3.31      205  |   +1.73  353 |   +1.58  315 |  +23.38   91 |  Oklahoma St.
 199  Jamichael Davis           =  +3.31      253  |   +2.40  155 |   +0.90  740 |  +17.09  284 |  Rutgers
 200  Kellen Pickett            =  +3.31      378  |   +2.32  168 |   +0.99  689 |  +11.22  603 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Damari Wheeler-Thomas     =  +3.30      429  |   +2.37  160 |   +0.93  726 |  +10.99  624 |  Boise St.
 202  Brandon Lee               =  +3.30      348  |   +2.85   74 |   +0.45 1150 |  +13.05  497 |  James Madison
 203  Michael Cooper            =  +3.28      354  |   +2.08  231 |   +1.20  527 |  +13.44  474 |  California
 204  Bryson Howard             =  +3.27      132  |   +1.40  518 |   +1.88  177 |  +27.07   39 |  Duke
 205  Dior Johnson              =  +3.27      457  |   +2.52  130 |   +0.75  863 |   +8.05  864 |  UCF
 206  Rihards Vavers            =  +3.26      376  |   +1.90  301 |   +1.36  431 |   +8.58  827 |  Memphis
 207  Michael Gray Jr.          =  +3.23      227  |   +0.91  842 |   +2.32   88 |  +15.59  359 |  Wichita St.
 208  Mercy Miller              =  +3.23      343  |   +2.71   90 |   +0.52 1071 |  +19.46  197 |  Houston
 209  Brad Longcor III          =  +3.23      372  |   +2.42  151 |   +0.81  821 |  +10.59  663 |  Santa Clara
 210  Anthony Brown Jr          =  +3.23      223  |   +1.21  627 |   +2.01  148 |  +28.55   29 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Na'jai Hines              =  +3.22      304  |   +2.52  132 |   +0.70  910 |  +17.02  292 |  UConn
 212  Taylen Kinney             =  +3.22      364  |   +2.29  175 |   +0.92  732 |  +16.65  309 |  Kansas
 213  Nikos Chitikoudis         =  +3.21      230  |   +1.10  692 |   +2.11  130 |  +16.73  305 |  Xavier
 214  Daniel Culberson          =  +3.21      161  |   +0.93  827 |   +2.28   98 |  +15.18  379 |  CSUN
 215  Markus Burton             =  +3.19      361  |   +2.29  174 |   +0.90  744 |  +23.40   89 |  Indiana
 216  Elijah Crawford           =  +3.19      397  |   +1.68  377 |   +1.51  350 |   +9.94  717 |  Villanova
 217  Toni Bryant               =  +3.19      360  |   +1.07  716 |   +2.12  128 |  +15.82  348 |  Missouri
 218  Silas Demary Jr.          =  +3.19      374  |   +2.03  245 |   +1.15  565 |  +14.58  413 |  UConn
 219  Jaxon Kohler              =  +3.19      330  |   +2.24  189 |   +0.95  717 |  +18.42  228 |  BYU
 220  Billy Richmond III        =  +3.18      405  |   +1.87  310 |   +1.31  457 |  +14.13  436 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Sam Alexis                =  +3.17      235  |   +2.71   93 |   +0.46 1135 |  +23.84   82 |  Indiana
 222  Skyy Clark                =  +3.17      419  |   +2.57  113 |   +0.60  997 |  +19.78  182 |  LSU
 223  Corey Hadnot II           =  +3.17      240  |   +1.31  577 |   +1.86  184 |  +22.02  123 |  Houston
 224  Luke Wilson               =  +3.16      277  |   +1.87  308 |   +1.29  476 |  +21.26  141 |  Syracuse
 225  Nick Dorn                 =  +3.15      278  |   +1.57  436 |   +1.58  312 |  +24.13   77 |  Miami (FL)
 226  Layne Taylor              =  +3.15      434  |   +1.51  464 |   +1.64  276 |   +9.91  722 |  Arkansas St.
 227  Isiah Harwell             =  +3.15      314  |   +2.72   89 |   +0.43 1163 |  +10.98  626 |  Gonzaga
 228  Taj DeGourville           =  +3.15      230  |   +1.62  408 |   +1.53  344 |  +21.90  126 |  Nebraska
 229  RJ Keene                  =  +3.14      175  |   +1.27  600 |   +1.87  180 |  +20.76  160 |  NC State
 230  Jake Ensminger            =  +3.13      424  |   +1.06  719 |   +2.07  139 |   +8.93  798 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Drew Cooper               =  +3.13      171  |   +1.71  366 |   +1.42  402 |   +5.73 1082 |  Southeast Mo. St.
 232  Isaac Carr                =  +3.13      313  |   +1.60  418 |   +1.53  343 |  +17.07  286 |  Wake Forest
 233  Austin Rapp               =  +3.13      259  |   +1.52  461 |   +1.61  292 |  +13.15  487 |  Wisconsin
 234  Joson Sanon               =  +3.13      307  |   +2.58  112 |   +0.55 1043 |  +21.45  134 |  West Virginia
 235  Karson Templin            =  +3.13      304  |   +2.64  102 |   +0.48 1113 |  +22.71  111 |  Utah St.
 236  Damon Wilkinson           =  +3.11      224  |   +1.41  513 |   +1.71  246 |  +22.91  104 |  Nebraska
 237  Legend Smiley             =  +3.10      420  |   +3.35   29 |   -0.24 1900 |  +15.95  342 |  Oregon St.
 238  Jason Schofield           =  +3.10      235  |   +2.31  171 |   +0.79  834 |  +14.15  433 |  Loyola Chicago
 239  Jonathan Powell           =  +3.10      498  |   +1.04  733 |   +2.06  141 |  +15.36  374 |  Pittsburgh
 240  Arafan Diane              =  +3.10      191  |   +1.16  661 |   +1.94  160 |  +24.53   71 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Chance Westry             =  +3.09      294  |   +1.36  538 |   +1.72  235 |  +14.16  432 |  Xavier
 242  Sonny Wilson              =  +3.09      515  |   +3.33   30 |   -0.24 1897 |   +8.87  804 |  South Fla.
 243  Rylan Griffen             =  +3.08      329  |   +0.58 1118 |   +2.50   61 |  +16.63  310 |  Texas A&M
 244  Brandon Bass Jr.          =  +3.07      262  |   +2.57  115 |   +0.50 1089 |  +17.05  287 |  Florida St.
 245  Elijah Fisher             =  +3.07      352  |   +1.63  402 |   +1.45  386 |  +11.85  566 |  Seton Hall
 246  Dante Allen               =  +3.07      396  |   +1.60  416 |   +1.47  376 |  +22.24  120 |  Miami (FL)
 247  Armelo Boone              =  +3.07      309  |   +0.87  862 |   +2.19  114 |   +8.03  870 |  Western Ky.
 248  Rodney Brown Jr.          =  +3.07      285  |   +0.78  936 |   +2.29   96 |  +12.75  514 |  Seton Hall
 249  Thierry Darlan            =  +3.06      269  |   +3.68   17 |   -0.61 2295 |  +10.95  628 |  Santa Clara
 250  Juke Harris               =  +3.06      310  |   +0.80  918 |   +2.26  104 |  +13.95  445 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Rodney Rice               =  +3.06      380  |   +1.51  466 |   +1.55  331 |  +15.95  343 |  Southern California
 252  Connor May                =  +3.04      162  |   +0.66 1043 |   +2.38   77 |   +9.65  745 |  Yale
 253  Mihailo Petrovic          =  +3.03      241  |   +0.55 1139 |   +2.49   64 |  +12.77  513 |  Seton Hall
 254  Kimani Hamilton           =  +3.03      309  |   +1.37  536 |   +1.67  260 |  +12.74  515 |  Mississippi St.
 255  Braedan Lue               =  +3.03      189  |   +1.01  762 |   +2.02  147 |  +17.95  247 |  Tennessee
 256  Collin Chandler           =  +3.03      269  |   +3.54   21 |   -0.51 2182 |  +19.30  199 |  BYU
 257  Churchill Abass           =  +3.02      200  |   +2.26  185 |   +0.76  855 |  +13.15  488 |  UCF
 258  Tom Koppens               =  +3.02      273  |   +2.19  201 |   +0.83  804 |   +8.51  830 |  CSU Bakersfield
 259  Jaden Bailes              =  +3.02      264  |   +0.98  778 |   +2.03  145 |  +17.75  257 |  Seattle U
 260  Sebastian Wilkins         =  +3.01      216  |   +1.15  664 |   +1.86  186 |  +18.79  214 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Adam Olsen                =  +3.01      300  |   +1.28  593 |   +1.73  233 |  +17.40  275 |  Auburn
 262  Latrell Davis             =  +3.01      348  |   +2.25  186 |   +0.75  860 |  +13.71  454 |  San Diego St.
 263  François Wibaut           =  +3.01      223  |   +1.51  468 |   +1.50  356 |  +13.14  489 |  Penn St.
 264  Garwey Dual               =  +3.01      210  |   +1.72  360 |   +1.28  478 |  +17.51  270 |  Syracuse
 265  Jalen Reece               =  +3.00      167  |   +1.35  543 |   +1.65  268 |  +25.99   54 |  Texas A&M
 266  Anthony Robinson II       =  +2.99      261  |   +1.62  406 |   +1.37  426 |  +16.10  334 |  Florida St.
 267  Blue Cain                 =  +2.98      394  |   +1.17  656 |   +1.81  202 |  +13.29  479 |  Georgia
 268  Ben Roseborough           =  +2.98      297  |   +2.13  217 |   +0.85  788 |  +10.23  688 |  Towson
 269  Kahmare Holmes            =  +2.96      220  |   +2.03  243 |   +0.93  727 |  +19.79  181 |  DePaul
 270  Dante Censori-Hercules    =  +2.96      212  |   +1.38  529 |   +1.58  313 |   +6.17 1041 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Kellen Thames             =  +2.96      305  |   +1.42  505 |   +1.53  338 |  +17.68  263 |  Saint Louis
 272  Efrem Johnson             =  +2.96      212  |   +2.11  219 |   +0.84  794 |  +18.85  212 |  Virginia Tech
 273  Tomislav Buljan           =  +2.95      285  |   +2.48  139 |   +0.47 1123 |  +11.94  557 |  Maryland
 274  Armoni Zeigler            =  +2.95      432  |   +1.51  462 |   +1.44  390 |  +14.84  395 |  Boston College
 275  Ismaila Diagne            =  +2.94      319  |   +0.97  793 |   +1.98  155 |   +6.39 1014 |  San Francisco
 276  Aaron McGee               =  +2.94      322  |   +1.46  491 |   +1.48  367 |  +13.70  456 |  Arkansas St.
 277  Tate Sage                 =  +2.93      273  |   +1.29  590 |   +1.64  272 |  +17.45  272 |  Iowa
 278  Daniel Freitag            =  +2.93      416  |   +3.04   47 |   -0.11 1776 |  +15.54  364 |  Oregon St.
 279  Oziyah Sellers            =  +2.93      427  |   +0.83  896 |   +2.10  134 |  +13.25  481 |  SMU
 280  Zymicah Wilkins           =  +2.92      207  |   +2.89   66 |   +0.03 1621 |  +20.61  164 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Derrion Reid              =  +2.92      350  |   +1.38  530 |   +1.54  333 |  +12.28  541 |  Oklahoma
 282  Brooks Bahr               =  +2.92      195  |   +1.34  555 |   +1.58  314 |  +19.29  200 |  BYU
 283  KJ Lewis                  =  +2.92      366  |   +1.14  669 |   +1.77  211 |  +17.79  254 |  Southern California
 284  Antwone Woolfolk          =  +2.92      271  |   +0.75  963 |   +2.16  119 |  +12.67  522 |  Miami (OH)
 285  Ryder Frost               =  +2.91      198  |   +1.33  562 |   +1.58  310 |  +23.25   94 |  George Washington
 286  Semaj Stampley            =  +2.91      270  |   +2.92   62 |   -0.01 1670 |  +11.89  562 |  South Dakota St.
 287  Tristan Reed              =  +2.90      255  |   +1.60  417 |   +1.30  467 |  +13.13  491 |  Mississippi St.
 288  Jaylen Crocker-Johnson    =  +2.90      365  |   +2.56  121 |   +0.34 1267 |  +14.49  417 |  Minnesota
 289  Kayden Mingo              =  +2.90      323  |   +1.79  333 |   +1.10  608 |  +13.60  462 |  Baylor
 290  Alex Samodurov            =  +2.89      140  |   +1.31  573 |   +1.58  316 |  +19.48  195 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Ben Kopetzki              =  +2.89      374  |   +1.04  735 |   +1.85  189 |   +4.99 1149 |  App State
 292  Eemeli Yalaho             =  +2.89      188  |   +2.69   94 |   +0.20 1427 |  +21.13  147 |  NC State
 293  Dylan Mingo               =  +2.89      263  |   +0.95  806 |   +1.94  161 |  +16.72  306 |  Baylor
 294  Nolan Adekunle            =  +2.89      296  |   +1.84  320 |   +1.05  636 |  +21.13  148 |  Virginia
 295  Nasir Meyer               =  +2.88      401  |   +1.50  472 |   +1.38  422 |  +12.33  537 |  Wyoming
 296  Jarin Stevenson           =  +2.88      357  |   +1.60  419 |   +1.28  484 |   +8.03  867 |  North Carolina
 297  Nick Janowski             =  +2.87      437  |   +1.40  514 |   +1.47  370 |  +14.82  398 |  Davidson
 298  Caleb Williams            =  +2.87      231  |   +2.11  220 |   +0.77  853 |  +17.42  274 |  Auburn
 299  Jalen Stokes              =  +2.86      332  |   +1.62  405 |   +1.24  504 |  +10.77  643 |  UC Davis
 300  Eduardo Klafke            =  +2.86      438  |   +2.60  108 |   +0.26 1364 |  +10.71  651 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Mackenzie Mgbako          =  +2.86      363  |   +1.85  314 |   +1.01  668 |  +18.15  240 |  Texas A&M
 302  Solomon Callaghan         =  +2.86      367  |   +1.74  351 |   +1.11  602 |  +21.07  153 |  Utah St.
 303  Luke Ertel                =  +2.85      239  |   +2.21  196 |   +0.65  948 |  +11.46  593 |  Purdue
 304  Kolby King                =  +2.85      250  |   +1.71  364 |   +1.14  575 |  +18.00  244 |  Auburn
 305  Aidan Mahaney             =  +2.84      273  |   +1.64  393 |   +1.19  537 |  +14.97  391 |  UC Santa Barbara
 306  Elyjah Freeman            =  +2.83      325  |   +1.67  384 |   +1.16  556 |  +24.16   76 |  Texas
 307  Kyan Evans                =  +2.83      393  |   +1.93  279 |   +0.90  757 |  +13.91  448 |  Minnesota
 308  Azavier Robinson          =  +2.83      239  |   +2.54  124 |   +0.28 1332 |  +26.29   50 |  UCLA
 309  Boden Kapke               =  +2.82      260  |   +2.17  205 |   +0.66  946 |  +23.18   96 |  Nebraska
 310  Vangelis Zougris          =  +2.82      400  |   +3.00   53 |   -0.18 1831 |  +11.00  619 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Dra Gibbs-Lawhorn         =  +2.82      326  |   +1.16  662 |   +1.66  262 |  +17.03  289 |  Texas Tech
 312  Jeremiah Anderson         =  +2.82      249  |   +1.47  486 |   +1.34  441 |   +5.02 1147 |  Merrimack
 313  Nolan Minessale           =  +2.80      264  |   +0.48 1195 |   +2.32   87 |  +19.40  198 |  Marquette
 314  Jasper Johnson            =  +2.80      160  |   +1.00  765 |   +1.80  208 |  +15.69  353 |  Oregon
 315  MJ Collins                =  +2.80      362  |   +1.25  608 |   +1.55  332 |  +17.82  253 |  Cincinnati
 316  Acaden Lewis              =  +2.80      452  |   +1.80  330 |   +0.99  682 |  +22.41  117 |  Miami (FL)
 317  Fred Payne                =  +2.80      349  |   +3.00   52 |   -0.21 1861 |   +9.91  721 |  Oregon
 318  Gustav Winther            =  +2.80      238  |   +1.77  339 |   +1.03  656 |   +7.13  956 |  Evansville
 319  Jack Stanton              =  +2.79      302  |   +1.97  269 |   +0.82  809 |   +6.08 1054 |  Princeton
 320  Xaivian Lee               =  +2.79      274  |   -0.04 1750 |   +2.83   32 |  +11.52  588 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Isaiah West               =  +2.79      278  |   +0.04 1640 |   +2.74   39 |   +8.47  834 |  Belmont
 322  Terry Copeland Jr.        =  +2.78      214  |   +0.01 1673 |   +2.77   37 |  +14.79  400 |  Seton Hall
 323  Ian Inman                 =  +2.78      288  |   +2.15  211 |   +0.64  956 |  +12.72  516 |  Colorado
 324  Brian Carter Jr.          =  +2.78      320  |   +1.54  451 |   +1.25  497 |   +5.46 1114 |  William & Mary
 325  Roko Prkačin              =  +2.78      359  |   +2.52  131 |   +0.26 1371 |   +9.01  788 |  Penn St.
 326  Denzel Aberdeen           =  +2.77      368  |   +2.61  107 |   +0.16 1475 |  +15.54  363 |  Florida
 327  Jordan Butler             =  +2.77      189  |   +1.64  395 |   +1.13  580 |  +15.98  339 |  Furman
 328  Warren Keel               =  +2.77      314  |   +2.40  157 |   +0.37 1227 |   +0.97 1509 |  Radford
 329  Christian Hammond         =  +2.76      320  |   +2.53  128 |   +0.23 1395 |  +16.42  320 |  NC State
 330  Marcus Scurry             =  +2.76      253  |   +2.33  165 |   +0.43 1167 |   +9.26  772 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Dylan Grant               =  +2.76      254  |   +1.06  721 |   +1.70  252 |  +15.01  387 |  Charlotte
 332  Felix Kossaras            =  +2.76      300  |   +1.09  705 |   +1.67  258 |  +19.46  196 |  George Washington
 333  Andrija Grbovic           =  +2.76      166  |   +0.99  774 |   +1.77  215 |  +21.42  135 |  Oklahoma St.
 334  Barrington Hargress       =  +2.75      403  |   +1.89  302 |   +0.86  782 |   +9.47  757 |  Colorado
 335  Arminas Vilkas            =  +2.75      275  |   +1.85  315 |   +0.90  755 |   +6.88  967 |  UT Martin
 336  Andrija Jelavic           =  +2.74      332  |   +1.62  409 |   +1.12  590 |  +11.17  609 |  Ohio St.
 337  ROBBIE.AVILA              =  +2.74      188  |   +1.93  281 |   +0.81  820 |  +17.90  248 |  TCU
 338  Luigi Suigo               =  +2.72      320  |   +0.67 1041 |   +2.06  140 |   +9.12  782 |  Villanova
 339  Kyle Jorgensen            =  +2.72      385  |   +1.57  438 |   +1.15  563 |   +7.23  948 |  Colorado St.
 340  Edwin Suarez Jr.          =  +2.71      180  |   +2.14  212 |   +0.57 1020 |   +9.56  751 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Omari Witherspoon         =  +2.71      323  |   +0.26 1416 |   +2.45   69 |  +18.44  226 |  George Washington
 342  London Jemison            =  +2.71      246  |   +3.04   45 |   -0.33 1996 |  +10.99  625 |  Alabama
 343  Xavion Staton             =  +2.70      358  |   +3.01   51 |   -0.30 1963 |  +17.43  273 |  Oregon St.
 344  Jordan Ross               =  +2.70      330  |   +1.97  268 |   +0.72  892 |  +13.25  480 |  California
 345  Tahj Staveskie            =  +2.69      285  |   +0.67 1029 |   +2.02  146 |  +12.78  512 |  Akron
 346  Jahda Swann               =  +2.69      116  |   +1.14  676 |   +1.55  330 |  +22.06  122 |  UCF
 347  T.O. Barrett              =  +2.68      179  |   +0.56 1128 |   +2.13  127 |  +28.73   28 |  Vanderbilt
 348  Rueben Chinyelu           =  +2.68      318  |   +3.41   27 |   -0.73 2408 |  +16.92  295 |  Florida
 349  Kaden Gumbs               =  +2.68      245  |   +1.70  371 |   +0.98  691 |  +23.90   81 |  Texas St.
 350  Jack Benter               =  +2.68      317  |   +1.85  317 |   +0.83  800 |  +12.39  533 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Tre Holloman              =  +2.68      359  |   +1.55  443 |   +1.12  594 |  +11.90  559 |  Grand Canyon
 352  Aaron Bradshaw            =  +2.66      228  |   +1.03  744 |   +1.63  279 |   +8.79  810 |  Tennessee St.
 353  Elijah Mahi               =  +2.66      330  |   +1.89  303 |   +0.76  857 |   +9.61  747 |  Santa Clara
 354  Petar Majstorovic         =  +2.65      353  |   +1.71  365 |   +0.94  720 |  +10.18  691 |  Pepperdine
 355  Jordan Pope               =  +2.65      367  |   +2.08  230 |   +0.58 1016 |  +17.04  288 |  Texas A&M
 356  Kingston Tosi             =  +2.65      344  |   +1.55  446 |   +1.10  609 |  +21.10  151 |  Utah St.
 357  Bangot Dak                =  +2.65      205  |   +1.63  397 |   +1.02  663 |  +28.12   33 |  Vanderbilt
 358  James Scott               =  +2.65      336  |   +1.91  292 |   +0.74  875 |  +13.70  455 |  Georgia
 359  Cameron Williams          =  +2.63      137  |   +1.41  509 |   +1.22  516 |  +25.70   57 |  Duke
 360  Jean Aranguren            =  +2.63      331  |   +2.02  252 |   +0.62  975 |  +17.56  268 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Sharron Young             =  +2.63      359  |   +0.84  893 |   +1.80  207 |   +5.84 1074 |  Western Ky.
 362  C.J. Cox                  =  +2.62      353  |   +3.05   43 |   -0.43 2105 |  +11.18  608 |  Purdue
 363  Tyler Perkins             =  +2.62      426  |   +0.43 1253 |   +2.19  115 |   +8.07  862 |  Villanova
 364  Will Hornseth             =  +2.62      340  |   +2.36  162 |   +0.26 1360 |  +22.51  114 |  Utah St.
 365  Daniel Jacobsen           =  +2.62      365  |   +2.48  141 |   +0.14 1504 |  +10.67  654 |  Purdue
 366  Jaden Toombs              =  +2.61      352  |   +2.00  259 |   +0.61  986 |  +14.78  401 |  SMU
 367  Dimp Pernell              =  +2.61      322  |   +0.33 1348 |   +2.28   97 |  +21.34  138 |  Texas St.
 368  Mading Kuany              =  +2.60      129  |   +0.98  787 |   +1.63  286 |  +21.94  125 |  Georgia
 369  Keitenn Bristow           =  +2.60      147  |   +1.04  738 |   +1.56  324 |  +16.88  299 |  Alabama
 370  Tariq Francis             =  +2.60      332  |   +1.79  335 |   +0.81  823 |  +13.06  495 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Christian Collins         =  +2.60      238  |   +1.01  764 |   +1.59  303 |  +18.22  236 |  Southern California
 372  Isaiah Denis              =  +2.59      119  |   +1.14  671 |   +1.44  387 |  +19.63  189 |  North Carolina
 373  Josh Pascarelli           =  +2.58      427  |   +0.95  803 |   +1.63  284 |   +5.07 1142 |  Colorado St.
 374  Ahmad Nowell              =  +2.58      267  |   +1.88  305 |   +0.70  912 |  +16.88  298 |  VCU
 375  Fredrick King             =  +2.58      152  |   +2.08  228 |   +0.50 1096 |  +13.22  483 |  Creighton
 376  Kristian Payne            =  +2.57      129  |   +1.02  756 |   +1.55  329 |  +14.59  412 |  CSU Bakersfield
 377  Logan Carey               =  +2.57      228  |   +1.04  734 |   +1.53  341 |  +15.09  385 |  Saint Joseph's
 378  Derwin Hodge              =  +2.57      215  |   +0.64 1065 |   +1.93  163 |   +2.63 1352 |  South Carolina St.
 379  Hayden Jones              =  +2.57      197  |   +0.74  978 |   +1.83  195 |  +10.36  681 |  Wisconsin
 380  Wes Enis                  =  +2.57      462  |   +2.00  258 |   +0.56 1030 |   +7.82  897 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Teagan Moore              =  +2.57      340  |   +1.32  570 |   +1.25  496 |   +6.79  975 |  Western Ky.
 382  Torey Alston              =  +2.57      295  |   +2.99   54 |   -0.43 2104 |  +14.40  422 |  VCU
 383  Malique Ewin              =  +2.56      280  |   +2.24  191 |   +0.33 1276 |  +10.67  656 |  Oregon
 384  Christian Brown           =  +2.56      100  |   +1.17  654 |   +1.39  414 |  +33.22    7 |  Ole Miss
 385  Darin Smith, Jr.          =  +2.56      223  |   +2.42  152 |   +0.14 1494 |  +16.57  313 |  Rutgers
 386  Rubén Prey                =  +2.55      376  |   +0.97  791 |   +1.59  305 |  +15.53  367 |  St. John's (NY)
 387  Gavin Ward                =  +2.55      298  |   +1.72  361 |   +0.83  803 |   +5.24 1133 |  William & Mary
 388  Mantas Juzenas            =  +2.54      492  |   +2.47  143 |   +0.07 1586 |   +9.66  744 |  Saint Mary's (CA)
 389  Matas Deniusas            =  +2.54      290  |   +1.31  578 |   +1.23  506 |  +15.40  373 |  Rhode Island
 390  Myles Colvin              =  +2.54      224  |   +0.91  840 |   +1.63  285 |  +18.31  231 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Josiah Moseley            =  +2.54      176  |   -0.59 2285 |   +3.13   17 |  +23.73   85 |  Texas Tech
 392  Justin Pippen             =  +2.53      373  |   +2.22  193 |   +0.31 1293 |   +9.29  768 |  Ohio St.
 393  Nikola Dzepina            =  +2.53      356  |   +1.51  467 |   +1.02  657 |   +6.12 1049 |  Washington
 394  Alex Lloyd                =  +2.53      162  |   +2.50  137 |   +0.03 1629 |  +24.68   69 |  Florida
 395  Tru Washington            =  +2.52      407  |   +0.89  853 |   +1.63  282 |  +10.62  659 |  Xavier
 396  Christian Gurdak          =  +2.51      275  |   +2.15  208 |   +0.36 1234 |  +13.78  452 |  Rutgers
 397  Trey Parker               =  +2.51      302  |   +0.67 1040 |   +1.85  192 |  +11.25  600 |  Seton Hall
 398  Caden Hinker              =  +2.51      314  |   +2.66   97 |   -0.15 1803 |   +9.39  760 |  Lamar University
 399  Sergej Macura             =  +2.51      101  |   +0.91  845 |   +1.60  297 |  +37.34    2 |  UCLA
 400  Josh Scovens              =  +2.51      455  |   +1.39  522 |   +1.12  597 |  +14.08  439 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Mekhi Wallace             =  +2.50      134  |   +1.06  720 |   +1.43  398 |   +6.83  972 |  A&M-Corpus Christi
 402  Aaron McBride             =  +2.49      332  |   +0.91  843 |   +1.58  311 |   +6.24 1034 |  LMU (CA)
 403  Jaden Henley              =  +2.49      378  |   +0.40 1280 |   +2.09  135 |  +12.85  509 |  Grand Canyon
 404  Evan Ipsaro               =  +2.49      327  |   +1.19  644 |   +1.30  469 |  +10.41  677 |  Miami (OH)
 405  James Nnaji               =  +2.49       99  |   +0.25 1439 |   +2.24  107 |  +26.62   45 |  George Mason
 406  Miro Little               =  +2.49      252  |   +0.87  864 |   +1.62  291 |  +15.09  384 |  UC Santa Barbara
 407  Jahari Long               =  +2.49      343  |   +1.44  499 |   +1.05  638 |  +12.60  525 |  Wichita St.
 408  Magoon Gwath              =  +2.47      248  |   +0.63 1072 |   +1.85  191 |  +16.30  326 |  DePaul
 409  Marcus Spears Jr.         =  +2.47      288  |   +0.48 1199 |   +1.99  150 |  +23.13   99 |  Texas
 410  Amarri Monroe             =  +2.47      294  |   +2.09  226 |   +0.38 1214 |  +19.98  178 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Lateef Patrick Jr         =  +2.46      331  |   +3.08   42 |   -0.62 2298 |  +11.90  560 |  Fordham
 412  Rowan Brumbaugh           =  +2.46      275  |   +0.81  911 |   +1.65  269 |  +13.46  472 |  SMU
 413  Blake Buchanan            =  +2.45      286  |   -0.39 2114 |   +2.84   31 |  +21.09  152 |  Iowa St.
 414  Jackson Fields            =  +2.45      309  |   +1.90  295 |   +0.55 1046 |   +9.94  718 |  Georgia Tech
 415  Alex Steen                =  +2.44      239  |   +2.29  177 |   +0.16 1479 |  +16.66  308 |  Florida St.
 416  Keyshuan Tillery          =  +2.44      417  |   +2.10  222 |   +0.34 1262 |  +10.18  693 |  Charlotte
 417  Chris Loofe               =  +2.43      288  |   +0.98  785 |   +1.46  378 |  +14.00  441 |  Tulsa
 418  Patton Pinkins            =  +2.43      322  |   +0.67 1042 |   +1.77  214 |  +20.61  165 |  Ole Miss
 419  Divine Ugochukwu          =  +2.43      274  |   +0.83  900 |   +1.60  298 |  +21.46  133 |  LSU
 420  Brock Harding             =  +2.43      435  |   +2.05  241 |   +0.38 1208 |  +13.94  446 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Dominick Stewart          =  +2.42      395  |   +1.63  398 |   +0.79  836 |   +8.76  811 |  Richmond
 422  Davion Thompson           =  +2.41      373  |   +1.94  277 |   +0.47 1124 |  +13.81  450 |  Arkansas
 423  Parker Gerrits            =  +2.41      322  |   +0.88  858 |   +1.53  340 |  +13.21  484 |  Wyoming
 424  Jacob Bannarbie           =  +2.41      284  |   +0.86  876 |   +1.56  327 |   +8.87  803 |  Providence
 425  Anthony Felesi            =  +2.41      349  |   +0.26 1421 |   +2.15  121 |  +15.93  345 |  Oklahoma St.
 426  Elzie Harrington          =  +2.41      350  |   +1.10  694 |   +1.31  463 |  +13.03  499 |  San Diego St.
 427  Luca Vincini              =  +2.41      151  |   +1.19  642 |   +1.21  518 |  +19.74  184 |  San Diego St.
 428  Sam Hughes                =  +2.40      351  |   +1.12  686 |   +1.28  479 |   +7.35  935 |  Boston U.
 429  Mekhi Mason               =  +2.40      426  |   +1.34  560 |   +1.07  629 |   +9.07  783 |  San Jose St.
 430  Matthew Willenborg        =  +2.40      284  |   +1.57  433 |   +0.83  805 |   +8.33  838 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Paul McNeil, Jr.          =  +2.40      452  |   +1.56  439 |   +0.84  798 |  +13.65  458 |  NC State
 432  Antwane Daniels           =  +2.40      162  |   +0.26 1415 |   +2.14  125 |  +13.03  498 |  Kennesaw St.
 433  Donovan Atwell            =  +2.40      267  |   +0.07 1617 |   +2.33   86 |  +14.38  423 |  Texas Tech
 434  Robert Miller III         =  +2.39      198  |   +1.27  599 |   +1.13  584 |  +22.81  107 |  Miami (FL)
 435  AJ Levine                 =  +2.38      158  |   +0.09 1597 |   +2.29   94 |  +12.93  505 |  Penn
 436  Ousmane Ndiaye            =  +2.38      189  |   +2.08  232 |   +0.30 1304 |  +14.26  428 |  Kentucky
 437  Bubz Alvarez              =  +2.38      261  |   +1.61  411 |   +0.77  852 |  +10.89  632 |  Houston Christian
 438  Kalek House               =  +2.38      243  |   +1.23  619 |   +1.15  569 |  +12.18  548 |  Xavier
 439  Lefteris Liotopoulos      =  +2.38      223  |   +0.70 1002 |   +1.68  257 |  +17.24  277 |  St. John's (NY)
 440  ZZ Clark                  =  +2.36      253  |   +1.45  495 |   +0.92  737 |   +6.17 1040 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Justin Begg               =  +2.36      293  |   +1.44  500 |   +0.93  729 |   +1.99 1416 |  Sam Houston
 442  Jalen Haynes              =  +2.36      395  |   +1.91  294 |   +0.45 1145 |   +8.13  855 |  Southern Ill.
 443  Kamrin Oriol              =  +2.36      187  |   +2.27  180 |   +0.09 1570 |  +15.25  377 |  Akron
 444  Trey McKenney             =  +2.36      441  |   +2.51  133 |   -0.15 1804 |   +8.59  825 |  Michigan
 445  Cord Stansberry           =  +2.36      159  |   +1.75  348 |   +0.61  988 |  +13.10  492 |  Missouri
 446  Jeremiah Wilkinson        =  +2.35      246  |   +0.59 1103 |   +1.76  216 |  +19.10  208 |  Arkansas
 447  Malachi Moreno            =  +2.35      342  |   +2.76   87 |   -0.41 2093 |  +10.55  669 |  Kentucky
 448  Austin Herro              =  +2.35      272  |   +1.96  271 |   +0.38 1207 |   +7.56  919 |  St. Thomas (MN)
 449  Promis N'Landu            =  +2.34      239  |   +1.83  322 |   +0.51 1077 |  +19.64  188 |  George Washington
 450  Isaiah Sy                 =  +2.33      241  |   +0.45 1232 |   +1.89  175 |  +14.83  397 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Ofri Naveh                =  +2.32      300  |   +1.53  452 |   +0.79  833 |   +4.23 1218 |  Middle Tenn.
 452  Pietro Iannuzzi           =  +2.32      111  |   +0.50 1178 |   +1.82  198 |  +13.62  460 |  CSU Bakersfield
 453  Kanon Catchings           =  +2.32      363  |   +1.10  697 |   +1.22  515 |  +12.01  553 |  Georgia
 454  Hudson Greer              =  +2.32      261  |   -0.04 1738 |   +2.35   83 |   +9.81  732 |  Creighton
 455  Chase Thompson            =  +2.32      369  |   -0.08 1796 |   +2.40   75 |   +5.66 1094 |  Clemson
 456  Trent Lincoln             =  +2.32      172  |   +0.71  997 |   +1.60  296 |  +22.33  118 |  TCU
 457  Nate Pickens              =  +2.31      223  |   +1.12  683 |   +1.19  539 |  +17.66  265 |  BYU
 458  Bruce Branch III          =  +2.31      401  |   -0.60 2290 |   +2.91   28 |  +15.70  352 |  BYU
 459  Tyler Johnson             =  +2.31      286  |   +0.74  974 |   +1.56  325 |  +14.84  394 |  Virginia Tech
 460  Bobby Durkin              =  +2.30      294  |   +1.68  376 |   +0.62  973 |  +14.64  409 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Reed Bailey               =  +2.30      163  |   +0.99  777 |   +1.31  456 |  +19.24  201 |  St. John's (NY)
 462  Efeosa Oliogu-Elabor      =  +2.30      288  |   +1.17  649 |   +1.13  585 |  +16.51  316 |  George Mason
 463  JRob Croy                 =  +2.30      245  |   +1.73  352 |   +0.57 1025 |  +18.53  220 |  Arizona St.
 464  Jan Vide                  =  +2.30      118  |   +0.53 1152 |   +1.77  212 |  +25.18   64 |  Virginia
 465  Franck Kepnang            =  +2.30      121  |   +0.07 1612 |   +2.23  110 |  +18.89  210 |  Kentucky
 466  Kevin Patton Jr.          =  +2.29      285  |   +1.87  307 |   +0.43 1173 |   -2.85 1859 |  Bethune-Cookman
 467  Jordan Burks              =  +2.29      268  |   +2.28  179 |   +0.01 1649 |  +15.51  368 |  Oklahoma St.
 468  Jaylen Benard             =  +2.29      414  |   +2.16  207 |   +0.13 1516 |   +2.80 1336 |  Longwood
 469  John Carter               =  +2.29      263  |   +0.18 1507 |   +2.11  129 |  +15.99  338 |  Davidson
 470  Jax Kerr                  =  +2.28      210  |   +2.31  172 |   -0.02 1687 |  +19.61  191 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Jaylen Lawal              =  +2.28      323  |   +0.30 1383 |   +1.99  153 |  +11.99  555 |  Tulsa
 472  Juslin Bodo Bodo          =  +2.28      165  |   +1.54  447 |   +0.74  877 |  +19.58  192 |  Baylor
 473  Dillon Battie             =  +2.28      317  |   +2.33  166 |   -0.04 1703 |  +11.80  567 |  Wichita St.
 474  Jonah Butler              =  +2.28      176  |   +1.53  456 |   +0.76  859 |  +14.55  414 |  Stony Brook
 475  George Kimble III         =  +2.28      246  |   +1.15  663 |   +1.13  583 |  +16.44  317 |  Auburn
 476  Gabriel Pozzato           =  +2.27      232  |   +1.08  712 |   +1.20  533 |  +15.58  360 |  Xavier
 477  Colben Landrew            =  +2.27      388  |   +0.95  814 |   +1.33  448 |  +12.64  524 |  UConn
 478  Riley Kugel               =  +2.27      352  |   +1.99  262 |   +0.29 1330 |   +8.07  860 |  UCF
 479  Corey Stephenson          =  +2.27      340  |   +0.92  836 |   +1.35  440 |  +19.10  207 |  Ole Miss
 480  Rakim Chaney              =  +2.27      375  |   +0.66 1045 |   +1.60  300 |   +7.22  950 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Cavin Holden              =  +2.26      290  |   +2.06  235 |   +0.20 1434 |   +3.67 1266 |  Montana St.
 482  Alvaro Folgueiras         =  +2.26      333  |   +1.77  342 |   +0.49 1101 |   +9.60  748 |  Louisville
 483  Luke Moore                =  +2.25      300  |   +1.08  714 |   +1.18  547 |   +0.73 1537 |  Central Ark.
 484  Khadim Mboup              =  +2.25      251  |   +0.67 1034 |   +1.58  308 |  +16.35  324 |  BYU
 485  Garrett Sundra            =  +2.25      321  |   +1.19  641 |   +1.06  631 |  +11.14  613 |  James Madison
 486  Jahari Williamson         =  +2.25      359  |   +0.68 1018 |   +1.57  322 |   +9.01  787 |  Pepperdine
 487  Cooper Campbell           =  +2.24      338  |   +1.90  300 |   +0.35 1250 |  +10.05  706 |  Liberty
 488  B.J. Edwards              =  +2.24      361  |   +1.35  547 |   +0.89  759 |   +9.86  726 |  Oklahoma
 489  Jacobe Coleman            =  +2.24      336  |   +0.41 1267 |   +1.82  199 |   +1.13 1484 |  Sam Houston
 490  Justin Kirby              =  +2.24      308  |   +0.63 1070 |   +1.61  295 |  +10.24  686 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Colin Porter              =  +2.23      153  |   +1.33  564 |   +0.90  741 |  +19.24  202 |  Marquette
 492  Dillan Shaw               =  +2.23      442  |   +1.67  385 |   +0.57 1026 |  +12.83  511 |  Arizona St.
 493  Jerrell Colbert           =  +2.23      168  |   +0.71 1001 |   +1.52  347 |  +14.67  408 |  McNeese
 494  Jacob Patrick             =  +2.23      104  |   +1.26  606 |   +0.97  699 |  +23.14   98 |  SMU
 495  Malik Presley             =  +2.22      165  |   +1.02  755 |   +1.21  524 |  +20.67  162 |  George Mason
 496  Cade Phillips             =  +2.22      169  |   +1.02  757 |   +1.21  523 |  +28.93   26 |  Texas A&M
 497  BJ Plummer                =  +2.22      262  |   +0.32 1363 |   +1.91  171 |   +2.13 1397 |  North Florida
 498  Ty Owens                  =  +2.22      316  |   +1.47  487 |   +0.75  864 |   +9.69  741 |  Tennessee Tech
 499  Louie Semona              =  +2.22      165  |   +1.46  490 |   +0.76  856 |  +12.18  547 |  Illinois St.
 500  Shon Abaev                =  +2.22      191  |   +1.05  731 |   +1.17  552 |  +21.82  130 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Qayden Samuels            =  +2.22      284  |   +2.00  260 |   +0.22 1406 |   +5.61 1095 |  Alabama
 502  Braden East               =  +2.22      151  |   +0.89  855 |   +1.33  447 |  +22.78  109 |  Houston
 503  Tahaad Pettiford          =  +2.21      297  |   +1.91  290 |   +0.30 1307 |  +15.15  382 |  Auburn
 504  Patrick Wessler           =  +2.21      342  |   +1.69  373 |   +0.52 1076 |  +11.10  615 |  UNCW
 505  Jared Turner              =  +2.21      317  |   +1.96  270 |   +0.25 1383 |   +7.92  881 |  Old Dominion
 506  Martin Carrere            =  +2.21      119  |   +1.26  602 |   +0.95  718 |  +28.14   32 |  Virginia
 507  Joe Sterling              =  +2.20      173  |   +1.60  420 |   +0.61  987 |  +26.37   49 |  Texas
 508  Parker Robinson           =  +2.20      157  |   +1.77  338 |   +0.43 1168 |  +22.30  119 |  Oklahoma St.
 509  Noah Barnett              =  +2.20      325  |   +2.56  119 |   -0.36 2027 |   +4.02 1239 |  Vermont
 510  Efe Demirel               =  +2.20      317  |   +1.11  691 |   +1.09  615 |  +12.32  540 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Tylik Weeks               =  +2.20      400  |   +1.14  672 |   +1.05  634 |   +5.66 1092 |  Memphis
 512  Joshua Dent               =  +2.19      486  |   +2.25  187 |   -0.06 1721 |   +9.18  778 |  Saint Mary's (CA)
 513  Josiah Lake II            =  +2.19      470  |   +1.81  325 |   +0.37 1219 |  +14.12  437 |  Oregon St.
 514  Amani Hansberry           =  +2.18      360  |   +1.73  356 |   +0.45 1144 |  +14.96  392 |  Virginia Tech
 515  Tanner Toolson            =  +2.18      341  |   +2.44  148 |   -0.26 1916 |  +15.31  375 |  TCU
 516  Gicarri Harris            =  +2.18      281  |   +2.85   76 |   -0.66 2356 |  +11.21  604 |  Purdue
 517  Cam Hutson                =  +2.18      218  |   +1.47  488 |   +0.71  899 |  +18.59  219 |  Saint Louis
 518  Kenny Noland              =  +2.18      161  |   +0.42 1262 |   +1.76  217 |  +15.16  381 |  Michigan
 519  RJ Johnson                =  +2.18      327  |   +0.68 1025 |   +1.50  361 |  +10.14  699 |  Mississippi St.
 520  Owen Foxwell              =  +2.17      365  |   +0.45 1226 |   +1.72  236 |   +7.56  920 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Ethan Roberts             =  +2.17      334  |   +0.94  824 |   +1.23  508 |  +14.44  420 |  Notre Dame
 522  Braydon Hawthorne         =  +2.16      188  |   +0.99  776 |   +1.18  549 |  +14.71  404 |  Kentucky
 523  Samis Calderon            =  +2.16      322  |   +0.66 1047 |   +1.50  362 |  +10.59  662 |  Butler
 524  Terrence Hill Jr.         =  +2.15      325  |   -0.12 1845 |   +2.27  101 |  +11.58  585 |  Tennessee
 525  Tristian Ford             =  +2.15      393  |   +2.64  101 |   -0.50 2170 |   +8.39  836 |  Dayton
 526  Filip Petkovski           =  +2.14      314  |   +1.33  567 |   +0.82  810 |   +4.96 1154 |  UT Martin
 527  Baraka Okojie             =  +2.14      363  |   +0.04 1639 |   +2.10  132 |  +14.75  402 |  George Mason
 528  Braeden Shrewsberry       =  +2.13      401  |   +2.45  145 |   -0.32 1987 |  +11.89  561 |  Notre Dame
 529  Mason Klabo               =  +2.13      307  |   +2.71   91 |   -0.58 2263 |   +6.75  977 |  Illinois St.
 530  Conrad Martinez           =  +2.12      221  |   +0.93  834 |   +1.19  540 |  +16.90  297 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Kalu Anya                 =  +2.12      168  |   +0.48 1190 |   +1.63  280 |  +21.00  154 |  Virginia
 532  Gavin Placide             =  +2.11      422  |   +1.12  687 |   +0.99  687 |  +13.90  449 |  Wake Forest
 533  KJ LaMonte                =  +2.11      331  |   +1.11  689 |   +0.99  683 |   -1.41 1717 |  Mercer
 534  Brayden O'Connor          =  +2.10      380  |   +0.14 1545 |   +1.96  159 |  +14.51  416 |  George Mason
 535  Jahnathan Lamothe         =  +2.10      262  |   +0.25 1440 |   +1.85  188 |  +10.86  635 |  UNCW
 536  Malachi Richmond          =  +2.10      219  |   +1.30  582 |   +0.80  831 |   -0.97 1681 |  Eastern Wash.
 537  Sebastian Rancik          =  +2.10      456  |   +2.01  253 |   +0.08 1574 |  +11.60  583 |  Florida St.
 538  Anthony Ponga             =  +2.09      281  |   +1.59  424 |   +0.50 1086 |   +6.85  971 |  Cal St. Fullerton
 539  Goc Malual                =  +2.08      124  |   -1.24 2796 |   +3.33   11 |  +17.75  256 |  Colorado
 540  DeMarcus Surratt          =  +2.07      246  |   +1.91  293 |   +0.17 1471 |   +1.22 1477 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Emmanuel Manyuon          =  +2.07      338  |   -0.20 1926 |   +2.27  100 |   +8.39  837 |  Marshall
 542  Karim Rtail               =  +2.07      210  |   +3.15   40 |   -1.09 2722 |   +5.48 1110 |  Campbell
 543  Max Vanlaningham          =  +2.06      113  |   +0.45 1233 |   +1.62  290 |   +5.31 1126 |  Long Beach St.
 544  Isaia Howard              =  +2.06      307  |   +1.49  475 |   +0.56 1029 |  +13.31  478 |  Iowa
 545  Jordan Watford            =  +2.05      456  |   +2.50  136 |   -0.45 2124 |   +1.02 1500 |  Queens (NC)
 546  Filip Jovic               =  +2.05       99  |   +1.98  264 |   +0.07 1590 |  +30.27   17 |  UCLA
 547  Jaxon Johnson             =  +2.05      202  |   +0.85  877 |   +1.19  538 |   +9.19  776 |  Utah
 548  Zoom Diallo               =  +2.05      344  |   +0.78  940 |   +1.27  485 |  +10.56  666 |  Kentucky
 549  Naithan George            =  +2.04      458  |   +0.68 1024 |   +1.37  427 |  +14.52  415 |  Pittsburgh
 550  Bryson Tiller             =  +2.04      377  |   +1.20  636 |   +0.85  791 |  +11.68  576 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Aden Holloway             =  +2.04      352  |   +1.70  370 |   +0.34 1261 |   +2.85 1331 |  Alabama
 552  Zach Halligan             =  +2.03      193  |   +0.58 1110 |   +1.45  381 |  +13.48  469 |  Akron
 553  Joey Chammaa              =  +2.03      428  |   +1.12  681 |   +0.90  742 |   +7.90  886 |  San Jose St.
 554  Timothy Bollin            =  +2.02      291  |   +0.26 1427 |   +1.77  213 |   +4.56 1197 |  Brown
 555  Jakub Nečas               =  +2.02      304  |   +0.83  898 |   +1.19  536 |  +15.57  361 |  South Carolina
 556  Jaion Pitt                =  +2.02      387  |   +1.17  655 |   +0.85  784 |   +6.27 1030 |  Pacific
 557  Tajh Ariza                =  +2.02      211  |   +0.48 1194 |   +1.54  335 |   +9.39  761 |  Oregon
 558  Ben Waller                =  +2.02      214  |   +1.99  261 |   +0.03 1632 |   +1.53 1455 |  UC Riverside
 559  Chris Howell              =  +2.02      240  |   +2.03  247 |   -0.01 1677 |  +11.68  577 |  New Mexico
 560  Mason Bendinger           =  +2.01      200  |   +1.63  399 |   +0.38 1213 |   +8.99  789 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Jamarion Batemon          =  +2.01      283  |   +1.58  427 |   +0.43 1171 |  +18.52  221 |  Iowa St.
 562  Aleksas Bieliauskas       =  +2.01      306  |   +0.71  999 |   +1.30  470 |  +12.97  501 |  South Carolina
 563  Enel St. Bernard          =  +2.00      289  |   +0.98  781 |   +1.02  662 |   +1.46 1462 |  Sam Houston
 564  Noah Taitz                =  +2.00      153  |   +0.86  874 |   +1.14  574 |   +3.14 1308 |  Lindenwood
 565  Deron Rippey Jr.          =  +1.99      146  |   +0.26 1425 |   +1.74  228 |  +20.47  169 |  Duke
 566  Alex Zakheim              =  +1.99      181  |   +0.90  850 |   +1.09  616 |  +11.70  574 |  Boston U.
 567  Gavin Sykes               =  +1.99      298  |   +0.37 1313 |   +1.62  288 |  +13.97  444 |  TCU
 568  Carmelo Pacheco           =  +1.99      268  |   +2.86   70 |   -0.87 2542 |   +7.89  888 |  UCF
 569  Drew Fielder              =  +1.99      289  |   +2.13  215 |   -0.14 1800 |   +5.22 1135 |  Alabama
 570  Imanuel Zorgvol           =  +1.99      201  |   +0.68 1019 |   +1.31  460 |   +1.43 1465 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Max Weisbrod              =  +1.99      399  |   +3.64   18 |   -1.65 3047 |   +3.57 1270 |  NIU
 572  Rob Lee Jr.               =  +1.98      258  |   +1.65  392 |   +0.34 1271 |   +6.03 1058 |  Western Mich.
 573  CJ Shaw                   =  +1.98      278  |   +0.59 1101 |   +1.39  409 |  +13.50  468 |  UC Santa Barbara
 574  Jaden Brown               =  +1.98      149  |   +0.61 1086 |   +1.37  424 |  +11.78  568 |  Fairfield
 575  Davante Hackett           =  +1.98      223  |   +1.58  426 |   +0.39 1201 |  +10.93  629 |  Tennessee Tech
 576  Pop Isaacs                =  +1.97      354  |   +1.02  753 |   +0.95  715 |  +10.00  709 |  Oklahoma
 577  Kamai Samuels             =  +1.97      287  |   +2.56  123 |   -0.60 2273 |   +9.46  758 |  Tennessee Tech
 578  CJ Worsham                =  +1.96      205  |   +1.43  501 |   +0.53 1063 |   +3.27 1298 |  A&M-Corpus Christi
 579  Kendyl Sanders            =  +1.96      127  |   +1.34  554 |   +0.61  980 |  +18.19  239 |  Mississippi St.
 580  Roor Akhuar               =  +1.95      219  |   +0.76  960 |   +1.19  535 |  +13.38  477 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Roman Domon               =  +1.95      438  |   +1.43  503 |   +0.52 1070 |  +17.68  262 |  Murray St.
 582  Adrian Wooley             =  +1.95      393  |   +1.65  391 |   +0.30 1315 |   +7.79  898 |  Louisville
 583  Michael Zanoni            =  +1.95      440  |   +1.44  497 |   +0.51 1083 |   +5.85 1070 |  Penn
 584  Micah Robinson            =  +1.94      429  |   +2.10  221 |   -0.16 1814 |  +13.07  493 |  TCU
 585  Kai Shinholster           =  +1.94      194  |   +0.44 1235 |   +1.50  357 |  +13.63  459 |  Minnesota
 586  Jalen Haralson            =  +1.94      219  |   +1.92  285 |   +0.02 1640 |  +12.21  544 |  Tennessee
 587  Jason Clarke Jr.          =  +1.94      214  |   +0.96  802 |   +0.99  690 |   +5.66 1093 |  IU Indy
 588  Alex Dickeson             =  +1.94      362  |   +1.52  458 |   +0.42 1178 |   +9.36  762 |  Colorado
 589  Bryce Slay                =  +1.93      388  |   +1.28  595 |   +0.66  942 |   +7.51  923 |  Marshall
 590  Caleb Williams            =  +1.93      286  |   +1.35  551 |   +0.59 1007 |  +11.68  578 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Josh Gatete               =  +1.93      244  |   +1.45  496 |   +0.49 1108 |   +9.13  781 |  Air Force
 592  Josiah Sanders            =  +1.93      117  |   +1.31  575 |   +0.62  976 |   +2.75 1341 |  Montana
 593  Cole Franklin             =  +1.92      252  |   +0.89  857 |   +1.04  646 |   +6.52  999 |  North Texas
 594  Kaiden Bailey             =  +1.92      185  |   +0.76  955 |   +1.16  560 |  +12.38  535 |  Georgia Tech
 595  Niccolo Moretti           =  +1.92      292  |   +1.66  387 |   +0.26 1367 |  +10.58  665 |  Lamar University
 596  Shaun Arnold              =  +1.92      261  |   +0.82  908 |   +1.10  612 |  +10.70  652 |  Tennessee Tech
 597  Bubu Benjamin             =  +1.92      320  |   +0.57 1120 |   +1.34  442 |   +7.24  946 |  Old Dominion
 598  Zvonimir Ivisic           =  +1.91      145  |   +0.44 1236 |   +1.47  369 |  +23.97   80 |  Illinois
 599  Kaspar Sepp               =  +1.91      249  |   +1.05  729 |   +0.86  777 |   +7.34  938 |  Cornell
 600  Onyx Nnani                =  +1.91      362  |   +0.62 1075 |   +1.29  474 |   -1.97 1782 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Paulius Murauskas         =  +1.91      461  |   +1.21  628 |   +0.69  920 |  +12.67  521 |  Arizona St.
 602  Braden Frager             =  +1.91      382  |   +1.64  394 |   +0.26 1363 |  +18.87  211 |  Nebraska
 603  Jacolb Fredson-Cole       =  +1.90      403  |   +1.98  267 |   -0.08 1748 |   +3.55 1276 |  Georgia St.
 604  Derin Saran               =  +1.90      413  |   +2.59  110 |   -0.69 2384 |   +7.87  890 |  Richmond
 605  Sekou Konneh              =  +1.89      236  |   +1.92  284 |   -0.03 1689 |  +10.41  678 |  San Diego
 606  Amarion Dickerson         =  +1.89      272  |   +1.76  345 |   +0.13 1508 |  +10.83  638 |  Grand Canyon
 607  Malik Reneau              =  +1.89      242  |   +1.38  525 |   +0.50 1088 |  +20.95  157 |  Miami (FL)
 608  Joah Chappelle            =  +1.89      259  |   +0.50 1177 |   +1.39  415 |   +6.20 1038 |  Tulane
 609  Ayden Evans               =  +1.89      265  |   +0.24 1448 |   +1.64  271 |   +0.15 1589 |  Maine
 610  Myles Rigsby              =  +1.88      336  |   -0.10 1820 |   +1.99  152 |  +11.42  594 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Trent Mosquera            =  +1.88      358  |   +1.05  728 |   +0.83  806 |   +8.65  820 |  Tennessee Tech
 612  Evan Chatman              =  +1.88      201  |   -0.43 2146 |   +2.31   89 |  +15.14  383 |  Baylor
 613  Jakai Newton              =  +1.88      364  |   +0.24 1452 |   +1.64  273 |   +2.62 1353 |  UMass Lowell
 614  Brogan Madson             =  +1.88      243  |   +1.03  742 |   +0.85  793 |   +7.58  918 |  St. Thomas (MN)
 615  Koren Johnson             =  +1.87      189  |   +0.00 1687 |   +1.87  179 |   +6.30 1027 |  Portland St.
 616  Renars Sondors            =  +1.87      213  |   +1.77  340 |   +0.10 1547 |  +11.76  571 |  Wyoming
 617  Kory Mincy                =  +1.87      369  |   +0.55 1135 |   +1.32  455 |  +12.84  510 |  South Carolina
 618  Jacob Lanier              =  +1.86      101  |   +0.97  792 |   +0.90  753 |  +27.41   36 |  Nebraska
 619  Amari Evans               =  +1.86      224  |   +1.79  334 |   +0.07 1587 |  +25.50   61 |  Texas
 620  Martin Kheil              =  +1.86      187  |   +0.14 1544 |   +1.72  242 |   +8.11  857 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Mike Nwoko                =  +1.86      307  |   +0.02 1657 |   +1.83  194 |  +11.60  582 |  Xavier
 622  Tavari Johnson            =  +1.86      370  |   +2.20  199 |   -0.34 2008 |   +4.17 1227 |  Col. of Charleston
 623  Fawaz "Tacko" Ifaola      =  +1.86      220  |   +1.84  319 |   +0.01 1646 |   +4.36 1206 |  Fla. Atlantic
 624  Darrion Williams          =  +1.85      275  |   +0.82  907 |   +1.03  654 |  +13.38  476 |  Texas Tech
 625  Sader Servilus            =  +1.84      176  |   -0.03 1725 |   +1.87  182 |  +11.14  611 |  Valparaiso
 626  Marcus Johnson            =  +1.83      316  |   +1.69  375 |   +0.15 1488 |  +12.01  554 |  South Carolina
 627  Xabi Lopez                =  +1.83      123  |   +1.63  400 |   +0.20 1431 |   +8.58  826 |  Abilene Christian
 628  Kajus Kublickas           =  +1.83      295  |   +0.56 1124 |   +1.27  486 |   +2.74 1343 |  South Dakota
 629  Denton Forsythe           =  +1.83      170  |   +0.55 1131 |   +1.28  483 |  +16.28  329 |  Tulsa
 630  Kash Polk                 =  +1.83      198  |   +1.18  648 |   +0.65  947 |   +4.19 1224 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Cooper Bowser             =  +1.83      322  |   +0.08 1604 |   +1.75  221 |  +14.44  421 |  Arkansas
 632  Tristan Vukotic           =  +1.83      129  |   +1.75  346 |   +0.07 1584 |  +11.57  586 |  Rice
 633  Nordin Kapic              =  +1.83      343  |   +1.72  359 |   +0.10 1550 |   +1.19 1479 |  Campbell
 634  Jake Fiegen               =  +1.82      422  |   +0.01 1676 |   +1.81  203 |   +7.68  909 |  Villanova
 635  Trent Perry               =  +1.82      309  |   +0.38 1300 |   +1.44  395 |  +19.61  190 |  UCLA
 636  Jordan Smith Jr           =  +1.82      340  |   +1.90  297 |   -0.09 1753 |  +10.23  687 |  Arkansas
 637  Siebe Ledegen             =  +1.81      310  |   +1.58  432 |   +0.24 1392 |   +8.69  816 |  Ohio
 638  Courterius Scott          =  +1.81      163  |   -0.90 2538 |   +2.71   42 |   +8.95  795 |  SFA
 639  Rikus Schulte             =  +1.81      197  |   +0.61 1085 |   +1.20  531 |  +13.69  457 |  Fordham
 640  Andrew Meadow             =  +1.80      288  |   +1.91  289 |   -0.11 1778 |   +7.60  916 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Maper Maker               =  +1.80      117  |   +2.21  195 |   -0.41 2082 |  +20.40  170 |  Arkansas
 642  Gallagher Placide         =  +1.80      303  |   +0.98  783 |   +0.82  812 |  +15.78  350 |  Wake Forest
 643  Matt Able                 =  +1.80      369  |   +2.27  182 |   -0.47 2145 |   +6.11 1051 |  North Carolina
 644  Sayerr Senghore           =  +1.79      112  |   +1.27  598 |   +0.52 1065 |   +7.99  874 |  Binghamton
 645  Trey Pearson              =  +1.79      171  |   +0.58 1112 |   +1.21  520 |  +19.22  204 |  High Point
 646  Aziz Olajuwon             =  +1.79      325  |   +1.40  519 |   +0.39 1198 |  +10.00  710 |  Stanford
 647  Acen Jimenez              =  +1.78      173  |   +1.12  682 |   +0.66  938 |   +8.65  821 |  Dartmouth
 648  Jakub Szumert             =  +1.78      293  |   +0.13 1559 |   +1.65  264 |  +15.29  376 |  SMU
 649  Davis Fogle               =  +1.77      371  |   +0.77  951 |   +1.00  673 |   +6.62  987 |  Gonzaga
 650  TJ Drain                  =  +1.77      167  |   +1.93  280 |   -0.16 1819 |  +14.11  438 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Robert Vaihola            =  +1.77      341  |   +0.53 1151 |   +1.24  503 |   +9.76  734 |  San Jose St.
 652  Justin Román              =  +1.77      227  |   +0.45 1222 |   +1.31  459 |   +7.56  921 |  FIU
 653  Braden Pierce             =  +1.77      259  |   +0.45 1225 |   +1.31  458 |   +6.10 1052 |  Col. of Charleston
 654  Trey Green                =  +1.76      384  |   +2.13  216 |   -0.37 2039 |  +12.16  549 |  Saint Louis
 655  Chris Tadjo               =  +1.76      244  |   +0.54 1145 |   +1.22  511 |  +11.00  621 |  Santa Clara
 656  Alex Couto                =  +1.76      150  |   +1.35  548 |   +0.41 1180 |   +5.15 1139 |  Oral Roberts
 657  Austin Parks              =  +1.76      271  |   +0.65 1061 |   +1.11  604 |   +4.60 1186 |  Toledo
 658  Caleb Sanders             =  +1.76      353  |   +2.88   69 |   -1.12 2742 |   +6.13 1046 |  Tennessee Tech
 659  Jonah Hinton              =  +1.75      301  |   +1.58  429 |   +0.17 1464 |  +13.92  447 |  Rhode Island
 660  Andrew Phillips           =  +1.75      205  |   +1.74  349 |   +0.00 1659 |  +19.12  206 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Keelan Steele             =  +1.74      147  |   +0.96  801 |   +0.78  840 |   +5.54 1105 |  Mercer
 662  Mark Mitchell             =  +1.74      242  |   +1.57  435 |   +0.17 1467 |  +16.30  325 |  Missouri
 663  Jason Crowe Jr            =  +1.74      433  |   +0.94  825 |   +0.80  830 |  +11.00  622 |  Missouri
 664  Spencer Mahoney           =  +1.74      141  |   +0.84  889 |   +0.89  758 |   +3.99 1242 |  Denver
 665  Rashad King               =  +1.74      484  |   +0.95  816 |   +0.79  835 |   -0.75 1665 |  Northeastern
 666  Jojo McIver               =  +1.74      304  |   +0.73  982 |   +1.01  670 |   +5.47 1113 |  Colorado St.
 667  Khaden Bennett            =  +1.73      376  |   +1.56  442 |   +0.18 1458 |  +10.75  645 |  Wyoming
 668  Marcus Millender          =  +1.73      364  |   +1.17  650 |   +0.56 1036 |  +12.11  550 |  Georgia
 669  Austin Maurer             =  +1.73      252  |   -0.70 2367 |   +2.43   73 |   +9.18  777 |  Stanford
 670  Sammy Jackson             =  +1.73      117  |   +0.32 1355 |   +1.40  405 |  +23.29   93 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Zaide Lowery              =  +1.73      248  |   +0.14 1546 |   +1.58  309 |   +7.90  887 |  Dayton
 672  Money Williams            =  +1.72      336  |   +1.15  668 |   +0.58 1015 |  +11.88  563 |  Boston College
 673  Roddy Gayle Jr.           =  +1.72      316  |   +0.24 1445 |   +1.47  368 |   +7.44  928 |  Michigan
 674  Xavier Edmonds            =  +1.71      320  |   +1.36  540 |   +0.35 1240 |  +14.47  418 |  TCU
 675  TJ Nadeau                 =  +1.71      358  |   +1.19  643 |   +0.52 1072 |   +3.97 1244 |  Tulane
 676  Jayden Jones              =  +1.71      219  |   -0.39 2111 |   +2.10  133 |   +4.58 1191 |  Tennessee St.
 677  Will Garlock              =  +1.71      206  |   +0.24 1451 |   +1.47  372 |   +8.15  853 |  Wisconsin
 678  Chris Davis Jr            =  +1.70      457  |   +1.51  465 |   +0.20 1437 |   +7.48  926 |  South Fla.
 679  Dylan Darling             =  +1.70      388  |   -0.04 1748 |   +1.74  225 |  +11.50  589 |  Grand Canyon
 680  Harry Bates               =  +1.70      235  |   +0.57 1121 |   +1.13  581 |   +1.05 1497 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Michael Phillips II       =  +1.70      158  |   +0.97  794 |   +0.73  883 |  +21.65  131 |  Marquette
 682  Grant Randall             =  +1.70      394  |   +1.54  448 |   +0.16 1481 |   +6.87  970 |  Dayton
 683  Vincent Neugebauer        =  +1.69      293  |   +0.23 1453 |   +1.46  379 |   +4.76 1170 |  Belmont
 684  Maxim Logue               =  +1.69      133  |   +0.39 1297 |   +1.30  466 |  +10.73  646 |  Memphis
 685  Izzy Miles                =  +1.69      183  |   +1.14  670 |   +0.54 1049 |   +3.61 1269 |  Northwestern St.
 686  Panagiotis Pagonis        =  +1.69      285  |   +0.76  954 |   +0.92  730 |   +4.66 1182 |  Drexel
 687  Brewer Carruth            =  +1.68      111  |   -0.10 1819 |   +1.79  209 |   +4.33 1208 |  Southern Miss.
 688  Andreas Holst             =  +1.68      138  |   +2.04  242 |   -0.35 2022 |   +6.60  993 |  FIU
 689  Eric Mahaffey             =  +1.68      202  |   +0.87  868 |   +0.81  819 |  +15.74  351 |  Cincinnati
 690  Amare Bynum               =  +1.68      446  |   +1.98  263 |   -0.30 1962 |   +7.85  894 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Connor Igoe               =  +1.68      355  |   +0.09 1592 |   +1.58  307 |   +7.91  884 |  Columbia
 692  Kam Craft                 =  +1.67      392  |   +1.37  534 |   +0.31 1300 |   +8.23  846 |  Georgia Tech
 693  Owen Freeman              =  +1.67      201  |   +2.32  169 |   -0.65 2333 |  +14.84  396 |  Auburn
 694  Brant Byers               =  +1.67      305  |   -0.32 2039 |   +1.98  154 |   +8.03  868 |  Penn St.
 695  Jameel Brown              =  +1.67      210  |   +0.16 1518 |   +1.50  358 |   +8.22  847 |  Delaware
 696  Elijah Moore              =  +1.66      358  |   +1.60  421 |   +0.06 1593 |   +7.26  944 |  McNeese
 697  Drayton Jones             =  +1.66      334  |   +1.53  455 |   +0.13 1514 |   +9.83  730 |  Butler
 698  Jayden Tyler              =  +1.66      160  |   +0.44 1247 |   +1.22  513 |   +0.50 1561 |  Youngstown St.
 699  Christian Jones           =  +1.66      255  |   +1.41  511 |   +0.25 1382 |  +17.86  250 |  Murray St.
 700  Ahmere Carson             =  +1.65      318  |   +1.10  695 |   +0.55 1047 |   +0.47 1565 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Jonas Nichols             =  +1.64      157  |   +1.69  374 |   -0.05 1709 |  +10.34  684 |  Houston Christian
 702  Taj Manning               =  +1.64      180  |   +0.30 1380 |   +1.34  443 |  +21.37  136 |  Iowa St.
 703  Will Heimbrodt            =  +1.64      389  |   +0.12 1573 |   +1.52  345 |  +13.48  470 |  Seattle U
 704  Jace Whiting              =  +1.63      262  |   +1.56  440 |   +0.08 1578 |   +9.52  754 |  UTEP
 705  Justin Nordin             =  +1.63      126  |   +0.21 1473 |   +1.43  400 |   +0.96 1511 |  Navy
 706  Dorian Grosber            =  +1.63      474  |   +1.03  747 |   +0.60  994 |   -0.72 1663 |  Northeastern
 707  Miles Rubin               =  +1.63      273  |   +0.62 1074 |   +1.01  669 |  +11.30  596 |  Tennessee
 708  Avantae Parker            =  +1.62      367  |   +0.80  919 |   +0.82  808 |   +1.01 1501 |  Queens (NC)
 709  Teodor Simic              =  +1.62      196  |   +0.66 1048 |   +0.96  712 |   +2.01 1412 |  UT Arlington
 710  Derrick Green             =  +1.62      225  |   -1.01 2617 |   +2.63   53 |   +2.98 1321 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Riccardo Greppi           =  +1.61      203  |   +0.04 1647 |   +1.58  319 |   +1.76 1438 |  Sam Houston
 712  Tyler Jackson             =  +1.61      143  |   +0.58 1107 |   +1.03  652 |   +0.84 1523 |  Hampton
 713  Oskar Giltay              =  +1.61      185  |   -0.13 1858 |   +1.74  226 |  +15.97  341 |  UConn
 714  Dallis Dillard            =  +1.61      255  |   +0.96  798 |   +0.64  952 |   +4.00 1240 |  Temple
 715  Chaz Watson               =  +1.61      277  |   +1.17  657 |   +0.44 1159 |   +9.28  771 |  Arkansas St.
 716  CJ O'Hara                 =  +1.61      315  |   +0.94  819 |   +0.66  941 |   +9.28  770 |  Wright St.
 717  Bilal Abdur-Rahman        =  +1.60      156  |   +0.19 1486 |   +1.42  401 |   +0.78 1531 |  Alabama A&M
 718  Ben Defty                 =  +1.60      233  |   +0.42 1260 |   +1.18  545 |  +16.03  337 |  Arizona St.
 719  Carlos Medlock Jr.        =  +1.60      173  |   +1.43  502 |   +0.17 1473 |  +17.01  293 |  Michigan St.
 720  Cameron Holmes            =  +1.60      220  |   +1.50  473 |   +0.10 1557 |  +15.55  362 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Braden Hausen             =  +1.59      375  |   +0.44 1240 |   +1.15  567 |  +11.23  601 |  High Point
 722  Arne Osojnik              =  +1.59      130  |   -0.27 1996 |   +1.86  185 |   +5.85 1071 |  Northwestern St.
 723  Jaquay Randolph           =  +1.59      321  |   +1.36  542 |   +0.23 1394 |   +0.49 1564 |  Portland St.
 724  Kevin Overton             =  +1.59      246  |   -0.38 2100 |   +1.97  158 |  +14.45  419 |  Auburn
 725  Kenyon Giles              =  +1.58      348  |   +1.80  332 |   -0.21 1871 |  +11.61  581 |  Wichita St.
 726  Keyon Kensie Jr.          =  +1.58      170  |   +0.92  838 |   +0.66  937 |  +10.44  674 |  Nevada
 727  Yanis Bamba               =  +1.58      169  |   -0.73 2390 |   +2.31   90 |   -0.34 1630 |  Maine
 728  Halvine Dzellat           =  +1.58      338  |   +0.32 1362 |   +1.26  489 |  +13.47  471 |  Seattle U
 729  PJ Haggerty               =  +1.58      323  |   -0.01 1704 |   +1.59  306 |  +10.96  627 |  Texas A&M
 730  Andrea Holden             =  +1.57      319  |   +1.08  708 |   +0.49 1107 |   +9.62  746 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Jovan Milicevic           =  +1.57      338  |   +0.44 1250 |   +1.13  579 |  +10.88  633 |  Xavier
 732  Jalin Holland             =  +1.57      304  |   +0.33 1345 |   +1.24  505 |   +8.98  791 |  Colorado
 733  Darnell Lloyd IV          =  +1.56      183  |   -0.95 2576 |   +2.51   58 |   +9.54  752 |  Boston U.
 734  Kaleb Banks               =  +1.56      207  |   +0.59 1097 |   +0.97  703 |  +11.85  564 |  Tulsa
 735  Tanner Davis              =  +1.56      113  |   +1.05  730 |   +0.51 1085 |   +9.30  767 |  Utah Valley
 736  Jake Wahlin               =  +1.55      307  |   +0.33 1347 |   +1.23  510 |  +14.30  427 |  BYU
 737  Walter Campbell           =  +1.55      136  |   +0.31 1370 |   +1.24  501 |   -0.27 1627 |  LSU New Orleans
 738  Jaylon Dean-Vines         =  +1.55      247  |   +1.26  604 |   +0.29 1326 |   +8.90  801 |  McNeese
 739  Davion Hannah             =  +1.55      184  |   -0.17 1897 |   +1.72  240 |  +17.21  279 |  South Carolina
 740  Talis Soulhac             =  +1.54      289  |   +0.16 1533 |   +1.39  416 |  +18.73  217 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Kachi Nzeh                =  +1.54      310  |   +0.23 1458 |   +1.31  461 |   +4.90 1162 |  Delaware
 742  Christian Jeffrey         =  +1.53      254  |   -0.54 2237 |   +2.08  137 |   +8.07  863 |  Loyola Chicago
 743  Anthony Pacciarelli       =  +1.53       99  |   +0.47 1207 |   +1.06  633 |   +9.26  773 |  Manhattan
 744  Tyler Bike                =  +1.53      427  |   +0.41 1277 |   +1.12  595 |   -0.38 1636 |  New Hampshire
 745  Jaland Lowe               =  +1.52      491  |   +1.67  383 |   -0.15 1802 |   +7.66  912 |  Georgetown
 746  Elisee Assui              =  +1.52      305  |   +0.93  829 |   +0.59 1008 |  +11.53  587 |  Florida St.
 747  Braeden Smith             =  +1.52      409  |   +1.90  296 |   -0.38 2061 |  +11.69  575 |  Notre Dame
 748  Martin Kalu               =  +1.52      297  |   +1.53  453 |   -0.01 1678 |   +3.56 1273 |  Col. of Charleston
 749  Eric Michaels             =  +1.52      252  |   +0.37 1315 |   +1.15  568 |   +3.53 1277 |  American
 750  Adrian Myers              =  +1.51      327  |   +0.66 1050 |   +0.85  786 |   +9.53  753 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Justin Neely              =  +1.51      228  |   +2.21  194 |   -0.70 2395 |   +9.84  729 |  Colorado
 752  Dez White                 =  +1.51      225  |   +0.94  820 |   +0.56 1032 |   +5.36 1119 |  Temple
 753  Tama Isaac                =  +1.50      304  |   +0.74  975 |   +0.76  858 |   +5.35 1123 |  UC Irvine
 754  Cedric Taylor III         =  +1.50      485  |   -0.50 2198 |   +2.00  149 |   +1.99 1415 |  Howard
 755  Jermaine Washington       =  +1.50      284  |   +0.38 1304 |   +1.12  592 |   -1.71 1756 |  New Mexico St.
 756  Maxim Klitschko           =  +1.49      164  |   +0.76  958 |   +0.73  885 |   +5.69 1086 |  East Carolina
 757  Caleb Foster              =  +1.49      261  |   +1.34  552 |   +0.14 1490 |  +12.89  508 |  Duke
 758  Xzayvier Brown            =  +1.49      299  |   +0.10 1588 |   +1.39  410 |   +6.40 1013 |  Oklahoma
 759  Todd Brogna               =  +1.49      280  |   -0.04 1736 |   +1.52  346 |   +0.13 1591 |  Merrimack
 760  Darren Buchanan Jr.       =  +1.49      295  |   +0.31 1365 |   +1.17  553 |  +10.43  675 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Brayden Gross             =  +1.49      244  |   +1.34  553 |   +0.14 1492 |   +3.38 1290 |  NIU
 762  Kobi Williams             =  +1.48      284  |   +1.81  329 |   -0.33 1993 |  +11.14  612 |  Tulsa
 763  Shane Kirker              =  +1.48      265  |   +1.70  372 |   -0.22 1874 |   -5.55 2107 |  Mercyhurst
 764  Christian Reeves          =  +1.48      116  |   +1.22  621 |   +0.25 1379 |  +17.61  266 |  Kansas
 765  Okku Federiko             =  +1.48      308  |   +0.81  917 |   +0.67  934 |   +0.21 1582 |  Northwestern
 766  Caleb Embeya              =  +1.47      229  |   +1.29  585 |   +0.18 1459 |   +6.32 1026 |  Towson
 767  Griffen Goodbary          =  +1.47      117  |   +0.00 1685 |   +1.46  377 |   +8.91  799 |  Drake
 768  Ladji Coulibaly           =  +1.47      151  |   +0.17 1513 |   +1.29  472 |  +16.40  322 |  Seattle U
 769  Jaziah Harper             =  +1.47      231  |   +2.73   88 |   -1.27 2844 |   -0.20 1619 |  North Dakota St.
 770  Finley Bizjack            =  +1.46      250  |   +0.22 1460 |   +1.24  502 |  +15.50  370 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Keoni Sacco               =  +1.46      122  |   +1.40  516 |   +0.06 1594 |  +17.46  271 |  Saint Joseph's
 772  Isaiah Henry              =  +1.46      386  |   +1.13  677 |   +0.33 1277 |   -1.09 1694 |  Queens (NC)
 773  Macon Emory               =  +1.46      235  |   +0.34 1337 |   +1.12  596 |  +11.73  573 |  Tulsa
 774  Jeremy Clayville          =  +1.46      143  |   +0.37 1316 |   +1.09  618 |   +0.55 1556 |  Le Moyne
 775  Kruz McClure              =  +1.45      274  |   -0.75 2415 |   +2.21  112 |  +14.17  430 |  DePaul
 776  Malick Kordel             =  +1.45      193  |   +0.50 1172 |   +0.94  719 |  +16.55  315 |  Minnesota
 777  Kent Jackson              =  +1.44      419  |   +0.55 1132 |   +0.89  761 |   -2.13 1798 |  North Florida
 778  Sam Brown                 =  +1.44      420  |   +1.08  707 |   +0.36 1235 |  +12.39  534 |  Davidson
 779  Dylan Williamson          =  +1.44      359  |   +0.82  909 |   +0.63  967 |  +11.58  584 |  Rhode Island
 780  Ilija Milijasevic         =  +1.44      345  |   +0.94  821 |   +0.50 1090 |   +8.44  835 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Andrew Alekseyenko        =  +1.44      235  |   +0.40 1287 |   +1.04  640 |   +1.22 1475 |  Colgate
 782  Jadis Jones               =  +1.44      221  |   +0.09 1596 |   +1.35  439 |  +13.62  461 |  Southern California
 783  Zacch Wiggins             =  +1.44      376  |   +1.14  673 |   +0.30 1314 |   +5.81 1075 |  Old Dominion
 784  Peyton Law                =  +1.44      245  |   +0.25 1438 |   +1.19  544 |   +1.44 1463 |  South Alabama
 785  Frankquon Sherman         =  +1.44      255  |   +0.26 1426 |   +1.18  548 |  +12.54  528 |  High Point
 786  Chadlyn Traylor           =  +1.44      310  |   +0.66 1052 |   +0.78  844 |   +9.88  724 |  Wright St.
 787  CJ Brown                  =  +1.43      346  |   +1.06  722 |   +0.38 1217 |  +12.27  543 |  High Point
 788  Jacob Dar                 =  +1.43      288  |   +0.44 1246 |   +1.00  680 |   +3.34 1295 |  Rice
 789  Bo Ogden                  =  +1.43      148  |   -0.01 1707 |   +1.44  389 |  +24.94   67 |  Texas
 790  Styles Phipps             =  +1.43      350  |   +0.78  933 |   +0.65  950 |   +9.58  750 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Nils Cooper               =  +1.43      298  |   +0.72  989 |   +0.71  906 |   +5.69 1087 |  UC Irvine
 792  Jordan Frison             =  +1.43      302  |   +1.58  430 |   -0.15 1812 |  +10.46  673 |  Wichita St.
 793  Zach Bleshoy              =  +1.42      305  |   +1.21  630 |   +0.21 1417 |   +5.76 1080 |  Chattanooga
 794  Ryan Beasley              =  +1.42      402  |   +0.95  809 |   +0.47 1129 |   +4.03 1238 |  Washington
 795  Elliot Cadeau             =  +1.42      421  |   +0.50 1173 |   +0.92  734 |   +8.07  861 |  Michigan
 796  Jalen Wilson              =  +1.42      181  |   -0.30 2024 |   +1.72  238 |   -1.72 1757 |  UNI
 797  Austin Swartz             =  +1.41      373  |   +0.67 1032 |   +0.74  872 |   +6.95  964 |  Creighton
 798  Jaden Matingou            =  +1.41      245  |   +0.49 1186 |   +0.92  731 |   +8.01  872 |  Hawaii
 799  Brock Mendoza             =  +1.41      152  |   +1.32  572 |   +0.10 1560 |   -0.98 1686 |  Central Mich.
 800  Trent Egbiremolen         =  +1.41      518  |   +1.50  471 |   -0.09 1754 |   +5.11 1140 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Lino Mark                 =  +1.41      303  |   +1.49  479 |   -0.08 1747 |   +9.96  713 |  Rutgers
 802  Gage Mayfield             =  +1.41      105  |   +0.13 1560 |   +1.28  482 |  +14.15  434 |  Oklahoma
 803  Guillaume Grotzinger      =  +1.40      326  |   -0.29 2013 |   +1.69  253 |   +6.76  976 |  Loyola Chicago
 804  Kavien Jones              =  +1.40      160  |   +0.24 1443 |   +1.16  558 |   +7.78  899 |  Tennessee St.
 805  Kai Rogers                =  +1.40      237  |   +0.01 1670 |   +1.39  417 |   +7.91  883 |  Oklahoma
 806  Pharaoh Compton           =  +1.40      148  |   +1.35  545 |   +0.04 1612 |   +7.59  917 |  Oregon
 807  Trent Perry               =  +1.40      144  |   +2.03  249 |   -0.63 2318 |  +15.65  356 |  Kansas
 808  Dusty Stromer             =  +1.39      412  |   +1.05  727 |   +0.34 1260 |   +5.31 1127 |  San Diego
 809  Tristan Beckford          =  +1.39      290  |   +1.61  413 |   -0.22 1873 |   +3.49 1281 |  Bowling Green
 810  Kyran Tilley              =  +1.39      387  |   -0.60 2288 |   +1.99  151 |   +5.88 1069 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Isaiah Brown              =  +1.39      169  |   +1.13  678 |   +0.26 1366 |  +15.53  366 |  Florida
 812  Shane Cherry              =  +1.39      262  |   +1.09  703 |   +0.30 1306 |   -1.51 1727 |  Mercer
 813  Abdramane Siby            =  +1.39      191  |   +0.39 1293 |   +1.00  676 |  +19.69  185 |  Syracuse
 814  Noah Meeusen              =  +1.39      333  |   +0.95  812 |   +0.44 1158 |  +10.55  668 |  DePaul
 815  Cam Scott                 =  +1.39      385  |   +2.44  149 |   -1.06 2700 |   +2.36 1381 |  Temple
 816  Benjamin Ahmed            =  +1.39      151  |   +0.14 1547 |   +1.24  500 |  +18.24  234 |  Oklahoma St.
 817  Chase Walker              =  +1.39      234  |   +2.93   60 |   -1.55 2997 |   +5.90 1068 |  Illinois St.
 818  Aginaldo Neto             =  +1.38      415  |   +1.06  718 |   +0.32 1284 |   +8.28  841 |  Boise St.
 819  Ari Fulton                =  +1.38      341  |   +0.42 1263 |   +0.97  706 |  +10.54  670 |  St. Bonaventure
 820  Preston Squire            =  +1.38      272  |   +0.10 1587 |   +1.29  477 |   +4.19 1223 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  DeShawn Harris-Smith      =  +1.38      374  |   +0.41 1275 |   +0.97  700 |   +4.06 1236 |  Delaware
 822  Nolan Groves              =  +1.38      160  |   -1.43 2918 |   +2.81   33 |  +17.12  281 |  Minnesota
 823  Jeremiah Jackson          =  +1.38      383  |   +1.73  354 |   -0.35 2023 |   +6.23 1036 |  Southern Ill.
 824  Nolan Winter              =  +1.38      328  |   +0.16 1517 |   +1.21  519 |   +6.34 1022 |  Wisconsin
 825  Cade Norris               =  +1.38      353  |   +1.79  336 |   -0.41 2086 |   +0.76 1533 |  Samford
 826  Baron Walker              =  +1.37      144  |   +1.32  569 |   +0.05 1602 |  +11.03  618 |  Butler
 827  Brigham Rogers            =  +1.37      330  |   -0.03 1734 |   +1.41  404 |  +18.27  232 |  Murray St.
 828  Ernas Valauskas           =  +1.37      133  |   +0.47 1201 |   +0.90  746 |  +10.56  667 |  Dartmouth
 829  Ian Platteeuw             =  +1.37      349  |   -0.08 1794 |   +1.45  382 |  +12.66  523 |  Davidson
 830  Roddie Anderson III       =  +1.37      363  |   -0.06 1770 |   +1.43  399 |   +9.05  786 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Antione West              =  +1.37      343  |   +1.08  710 |   +0.29 1323 |   +8.70  812 |  Purdue
 832  Jonovan Wilkinson         =  +1.37      182  |   +1.06  724 |   +0.31 1289 |   +7.16  954 |  St. Thomas (MN)
 833  Chuck Bailey III          =  +1.37      314  |   +1.33  563 |   +0.04 1615 |   +6.20 1037 |  Delaware
 834  Gabe Oldham               =  +1.37      281  |   +0.25 1431 |   +1.12  600 |   +2.68 1349 |  Drake
 835  Thomas Bassong            =  +1.37      266  |   +0.87  865 |   +0.50 1094 |  +10.42  676 |  Mississippi St.
 836  KJ Cochran                =  +1.36      143  |   +2.20  198 |   -0.84 2508 |   +7.18  953 |  Santa Clara
 837  Ryan Mela                 =  +1.36      258  |   -0.13 1862 |   +1.49  365 |   +2.49 1368 |  Providence
 838  Garrett Johnson           =  +1.36      354  |   +1.52  460 |   -0.16 1816 |   +7.90  885 |  South Fla.
 839  Michael Belle             =  +1.36      233  |   +1.08  713 |   +0.28 1341 |  +11.48  592 |  VCU
 840  Zach Philipkoski          =  +1.36      378  |   +1.39  524 |   -0.03 1695 |   +9.58  749 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jahki Gupton              =  +1.36      194  |   +3.28   33 |   -1.93 3135 |   -4.99 2057 |  Norfolk St.
 842  Augustus Gerhart          =  +1.35      269  |   +0.58 1109 |   +0.77  848 |   +6.60  991 |  Penn
 843  Logan Imes                =  +1.35      272  |   +0.49 1187 |   +0.87  775 |   +9.84  728 |  Notre Dame
 844  Jonas Boulefaa            =  +1.35      176  |   +1.28  594 |   +0.07 1588 |  +18.59  218 |  Murray St.
 845  Mekhi Lowery              =  +1.35      338  |   +0.38 1308 |   +0.97  698 |   +8.56  828 |  UIC
 846  Lachlan Crate             =  +1.35      246  |   +0.12 1568 |   +1.23  509 |  +18.20  237 |  Murray St.
 847  Kaden Johnson             =  +1.35      218  |   +0.01 1677 |   +1.34  444 |   +4.43 1201 |  Eastern Mich.
 848  DeShawn Gory              =  +1.35      448  |   +1.24  612 |   +0.10 1554 |  +13.79  451 |  Oregon St.
 849  Jasen Green               =  +1.34      220  |   +1.21  632 |   +0.14 1502 |   +6.48 1007 |  Creighton
 850  Jevon Hill                =  +1.34      263  |   +1.42  506 |   -0.08 1745 |   +7.43  929 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Jimmy Oladokun Jr.        =  +1.34      303  |   -0.01 1708 |   +1.35  433 |   +5.33 1125 |  Rice
 852  Shawn Simmons II          =  +1.34      152  |   +0.74  979 |   +0.61  991 |  +10.59  661 |  Houston Christian
 853  Eli Shetlar               =  +1.34      262  |   +0.40 1281 |   +0.94  721 |   +4.34 1207 |  Drake
 854  Troy Plumtree             =  +1.34      189  |   +2.18  202 |   -0.84 2510 |   -1.97 1784 |  Cal Poly
 855  Tyrell Ward               =  +1.34      144  |   +1.06  723 |   +0.28 1337 |  +16.74  302 |  VCU
 856  Anton Bonke               =  +1.34      166  |   -0.42 2140 |   +1.76  218 |  +17.12  280 |  Michigan St.
 857  Brian Harris              =  +1.34      118  |   +0.28 1406 |   +1.06  630 |   +4.41 1203 |  South Carolina St.
 858  Aiden Argabright          =  +1.33      406  |   +0.95  813 |   +0.39 1205 |   +7.28  942 |  Richmond
 859  Kiyan Anthony             =  +1.33      285  |   -0.20 1934 |   +1.54  336 |  +17.11  282 |  Syracuse
 860  Cam Miles                 =  +1.33      378  |   +1.92  288 |   -0.59 2264 |   +2.16 1392 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Emmanuel Kanga            =  +1.33      189  |   +0.12 1570 |   +1.22  517 |  +16.30  327 |  George Mason
 862  Jaden Steppe              =  +1.33      216  |   +1.30  581 |   +0.03 1630 |   +3.53 1278 |  Montana St.
 863  Kennard Davis Jr.         =  +1.33      357  |   +0.22 1462 |   +1.11  605 |   +9.98  711 |  Missouri
 864  Avery Thomas II           =  +1.33      265  |   +0.25 1430 |   +1.07  628 |   +6.65  983 |  Kennesaw St.
 865  Julien Gomez              =  +1.33      207  |   +0.46 1215 |   +0.87  773 |   +6.05 1057 |  Western Mich.
 866  Gage Lattimore            =  +1.32      195  |   +0.22 1465 |   +1.10  610 |   +9.48  756 |  James Madison
 867  DaKari Spear              =  +1.32      163  |   -1.41 2903 |   +2.74   41 |  +20.62  163 |  Texas Tech
 868  Makaih Williams           =  +1.32      173  |   +0.72  984 |   +0.60 1001 |  +15.87  346 |  Grand Canyon
 869  Diego Trejo-Delgado       =  +1.32      181  |   +0.80  921 |   +0.52 1073 |   -0.10 1610 |  Idaho
 870  Evan Sterck               =  +1.32      233  |   +0.47 1208 |   +0.85  787 |   -8.91 2421 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Fynn Lastring             =  +1.31      238  |   +0.59 1096 |   +0.72  895 |   +6.98  962 |  New Mexico
 872  Brady Dunlap              =  +1.31      208  |   +0.31 1367 |   +1.00  675 |  +12.71  518 |  Georgia
 873  Trevon Lewis              =  +1.31      181  |   +0.66 1053 |   +0.66  945 |  -10.85 2597 |  Texas Southern
 874  Jamie Kaiser, Jr.         =  +1.31      404  |   +1.22  624 |   +0.09 1566 |   +6.53  998 |  Richmond
 875  Ian Jackson               =  +1.31      346  |   +0.45 1228 |   +0.86  781 |  +14.62  411 |  St. John's (NY)
 876  Madden Collins            =  +1.31      386  |   +1.86  312 |   -0.56 2236 |   +0.39 1571 |  American
 877  Josh Bowman               =  +1.30      147  |   +1.10  696 |   +0.20 1425 |   +8.96  794 |  Chattanooga
 878  Isaiah Elohim             =  +1.30      316  |   +0.64 1062 |   +0.66  943 |  +13.98  442 |  Virginia Tech
 879  Anthony Nimani            =  +1.30      246  |   +0.58 1117 |   +0.72  891 |   +5.58 1099 |  Cornell
 880  Nigel James Jr.           =  +1.30      331  |   -0.86 2507 |   +2.16  120 |  +16.07  335 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Bruno Alocen              =  +1.30      190  |   +0.32 1358 |   +0.98  694 |   +7.47  927 |  Valparaiso
 882  Conrad Luczynski          =  +1.30      132  |   +0.97  790 |   +0.33 1275 |   -2.25 1812 |  Central Mich.
 883  Koree Cotton              =  +1.30      302  |   -0.15 1872 |   +1.44  391 |  +13.52  466 |  DePaul
 884  Caden Wilkins             =  +1.29      246  |   +1.20  637 |   +0.09 1561 |   +5.36 1121 |  St. Thomas (MN)
 885  Nedas Raupelis            =  +1.29      217  |   +1.01  759 |   +0.28 1346 |  +11.14  610 |  Rhode Island
 886  Ted Neal                  =  +1.29      208  |   +0.30 1384 |   +0.99  684 |   +5.03 1145 |  App State
 887  Taylor Bol Bowen          =  +1.29      122  |   +0.94  822 |   +0.35 1244 |  +12.54  529 |  Oregon
 888  Mikey Williams            =  +1.29      209  |   -0.75 2406 |   +2.04  144 |   -1.31 1710 |  Sacramento St.
 889  Khaafiq Myers             =  +1.29      381  |   +0.27 1411 |   +1.02  658 |   +8.93  797 |  Saint Joseph's
 890  Reid Cason                =  +1.28      170  |   +0.52 1162 |   +0.77  851 |  +10.12  701 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Brice Dessert             =  +1.28      248  |   +0.69 1015 |   +0.60  999 |  +17.02  291 |  LSU
 892  Cooper Haynes             =  +1.28      125  |   +0.71  993 |   +0.57 1024 |   +8.21  848 |  Belmont
 893  Marcus Kell               =  +1.28      310  |   +1.31  576 |   -0.03 1696 |   +8.23  845 |  Furman
 894  Donovan Criss             =  +1.28      173  |   +0.13 1563 |   +1.15  564 |  +12.71  519 |  UTEP
 895  Drew Scharnowski          =  +1.27      100  |   +1.17  651 |   +0.10 1552 |  +17.08  285 |  Duke
 896  TJ Coulter                =  +1.27      187  |   +0.96  800 |   +0.31 1290 |  +11.19  607 |  Nevada
 897  Gregory Dunson Jr         =  +1.27      177  |   +1.37  533 |   -0.10 1766 |   +5.50 1109 |  Colorado St.
 898  David Douglas Jr.         =  +1.26      358  |   +1.29  588 |   -0.03 1697 |   +2.85 1332 |  NIU
 899  Johan Munch               =  +1.26      213  |   +0.61 1082 |   +0.65  949 |  +11.66  579 |  SMU
 900  Ace Buckner               =  +1.25      443  |   +1.35  550 |   -0.09 1763 |   +2.30 1387 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Eli Herbert               =  +1.25      308  |   +1.61  415 |   -0.35 2024 |   +8.08  859 |  Liberty
 902  Eli Sancomb               =  +1.25      345  |   +2.02  251 |   -0.77 2452 |   +7.92  882 |  Liberty
 903  Damarion Winston          =  +1.25      159  |   -0.69 2358 |   +1.93  162 |   +1.26 1470 |  A&M-Corpus Christi
 904  Darius Ratliff            =  +1.24      271  |   -0.06 1777 |   +1.31  462 |  +17.73  259 |  Southern California
 905  Terrence Brown            =  +1.24      396  |   +0.27 1409 |   +0.97  702 |   +4.72 1175 |  North Carolina
 906  Tijan Saine Jr.           =  +1.24      370  |   +1.48  485 |   -0.23 1891 |   +3.50 1280 |  FIU
 907  Benjamin Schuch           =  +1.24      121  |   +1.13  680 |   +0.11 1543 |  +15.60  358 |  New Mexico
 908  LA Pratt                  =  +1.23      414  |   +1.03  743 |   +0.20 1428 |   -1.32 1711 |  Northwestern
 909  Landen Joseph             =  +1.23      316  |   +1.03  748 |   +0.21 1419 |   +5.57 1100 |  Dayton
 910  Jemai Lake                =  +1.23      170  |   +0.92  839 |   +0.31 1291 |  +18.45  224 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jonathan Sanderson        =  +1.23      204  |   +1.18  647 |   +0.05 1605 |  +10.79  641 |  Notre Dame
 912  Jayden Harris             =  +1.23      283  |   +0.69 1008 |   +0.54 1053 |   +0.25 1581 |  UMass Lowell
 913  Rob Dockery               =  +1.23      262  |   +0.14 1549 |   +1.09  621 |   +1.23 1474 |  La Salle
 914  Corneilous Williams       =  +1.22      196  |   +2.09  225 |   -0.86 2536 |   +4.13 1230 |  Memphis
 915  Garret Dutro              =  +1.22      158  |   +0.67 1035 |   +0.56 1037 |   -0.55 1651 |  Montana
 916  Brayden Boe               =  +1.22      170  |   +0.60 1090 |   +0.62  972 |  +20.49  168 |  Utah St.
 917  Dominic Eason             =  +1.22      285  |   +0.73  980 |   +0.49 1104 |   +5.67 1091 |  Lamar University
 918  Jayce Nathaniel           =  +1.22      247  |   +0.56 1130 |   +0.66  940 |   +8.21  849 |  UIC
 919  Iyran Francis Jr.         =  +1.22      263  |   +0.48 1197 |   +0.74  879 |   +6.99  961 |  Louisiana Tech
 920  Khalil London             =  +1.21      264  |   +0.71 1000 |   +0.51 1084 |  -10.72 2584 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Mohammad Habhab           =  +1.21      333  |   +0.06 1623 |   +1.15  566 |   +3.48 1284 |  Eastern Mich.
 922  Khoi Thurmon              =  +1.21      185  |   -0.25 1976 |   +1.47  375 |   +7.35  936 |  Old Dominion
 923  Cole Cloer                =  +1.21      261  |   +0.58 1119 |   +0.63  960 |   +4.07 1235 |  Alabama
 924  Jonathan Moss             =  +1.21      216  |   -0.36 2079 |   +1.56  323 |   +3.91 1249 |  App State
 925  Aleks Alston              =  +1.20      223  |   +0.73  983 |   +0.48 1119 |   +3.02 1313 |  UAB
 926  Maki Johnson              =  +1.20      312  |   +2.98   55 |   -1.78 3086 |   +5.93 1063 |  ETSU
 927  Aleksa Milenkovic         =  +1.20      142  |   +0.79  925 |   +0.41 1184 |   -0.28 1628 |  California Baptist
 928  Stas Sivka                =  +1.20      216  |   +0.69 1009 |   +0.51 1080 |   +2.69 1346 |  William & Mary
 929  LeJuan Watts              =  +1.20      361  |   +1.49  480 |   -0.29 1947 |   +3.35 1293 |  Washington
 930  Kristian Gonzalez         =  +1.19      267  |   +0.60 1093 |   +0.60  998 |   -0.55 1650 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Jake DiMichele            =  +1.19      254  |   +0.85  882 |   +0.34 1265 |  +10.10  702 |  Duquesne
 932  Brandon Rechsteiner       =  +1.18      427  |   +0.77  945 |   +0.41 1181 |   +1.89 1428 |  Kansas St.
 933  Dax Hall                  =  +1.18      251  |   +2.37  158 |   -1.19 2789 |  +10.04  707 |  New Mexico
 934  Nathan De Sousa           =  +1.18      187  |   +1.70  369 |   -0.52 2191 |   +6.64  986 |  Gonzaga
 935  KJ Younger                =  +1.18      215  |   +0.31 1369 |   +0.87  770 |  +14.36  425 |  Texas St.
 936  Javan Simmons             =  +1.17      340  |   +1.45  493 |   -0.28 1937 |   +6.60  992 |  Ohio
 937  Kendall Campbell          =  +1.17      228  |   +0.49 1188 |   +0.68  925 |   +6.62  988 |  ETSU
 938  Kolton Mitchell           =  +1.16      319  |   +1.74  350 |   -0.58 2262 |   +7.40  932 |  Ohio
 939  AJ Bates                  =  +1.16      143  |   -0.19 1922 |   +1.35  438 |  +20.15  176 |  Utah St.
 940  Lee Dort                  =  +1.16      143  |   +0.68 1022 |   +0.48 1116 |  +12.98  500 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Isaiah Chappell           =  +1.16      315  |   +0.71  998 |   +0.45 1152 |   +7.66  911 |  UC Davis
 942  Elmarko Jackson           =  +1.15      455  |   +2.06  237 |   -0.90 2567 |   +7.26  945 |  Georgetown
 943  Jake Wilkins              =  +1.15      317  |   +0.41 1270 |   +0.74  873 |  +10.37  680 |  California
 944  Nick Townsend             =  +1.15      444  |   +0.42 1258 |   +0.73  884 |   +8.16  851 |  Stanford
 945  CJ Luster                 =  +1.15      295  |   +2.33  167 |   -1.17 2780 |   +9.28  769 |  UNCW
 946  Ege Demir                 =  +1.15      226  |   +0.51 1166 |   +0.64  955 |  +10.35  683 |  Duquesne
 947  Kris Keinys               =  +1.15      175  |   +1.02  754 |   +0.13 1513 |   +7.88  889 |  Houston Christian
 948  Emmanuel Okorafor         =  +1.15      113  |   +0.85  884 |   +0.30 1310 |  +10.40  679 |  Wichita St.
 949  Mouhamed Sylla            =  +1.14      258  |   +1.04  736 |   +0.10 1548 |  +15.93  344 |  West Virginia
 950  Adriel Nyorha             =  +1.14      435  |   +1.24  615 |   -0.09 1757 |   +5.03 1144 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Darius Adams              =  +1.14      210  |   -0.18 1907 |   +1.32  451 |  +15.02  386 |  NC State
 952  Milan Momcilovic          =  +1.14      430  |   +1.05  726 |   +0.08 1575 |   +7.70  904 |  Kentucky
 953  Preston Fowler            =  +1.14      384  |   +1.77  341 |   -0.63 2321 |   +8.87  805 |  James Madison
 954  Mervedi Miteo             =  +1.14      100  |   +0.81  912 |   +0.32 1283 |  +15.24  378 |  Rutgers
 955  Dylan Ducommun            =  +1.13      308  |   +0.61 1084 |   +0.53 1064 |   -2.12 1797 |  Buffalo
 956  Cade Bennett              =  +1.13      220  |   +1.27  596 |   -0.14 1796 |   -7.08 2238 |  Northern Ariz.
 957  Darrel Yepdo              =  +1.13      163  |   +0.93  826 |   +0.20 1430 |   +4.10 1233 |  Vermont
 958  Augustinas Kiudulas       =  +1.13      246  |   -0.06 1771 |   +1.19  543 |   +5.53 1106 |  Western Mich.
 959  Sean Logan                =  +1.13      352  |   -1.02 2630 |   +2.15  122 |   +9.23  774 |  Saint Joseph's
 960  BJ Ranson                 =  +1.13      371  |   -0.39 2110 |   +1.51  351 |   +9.30  766 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  CHRIS.JONES               =  +1.13      215  |   +0.47 1205 |   +0.66  944 |   +4.57 1195 |  Georgia St.
 962  Kobi Pearson              =  +1.12      160  |   +0.76  957 |   +0.36 1230 |   +6.34 1021 |  SFA
 963  Peyton McCollum           =  +1.12      155  |   +1.77  343 |   -0.65 2330 |  +15.51  369 |  Iowa
 964  Brooklyn Hicks            =  +1.12      343  |   +0.12 1572 |   +1.01  671 |   +1.98 1418 |  CSUN
 965  Tyler Doyle               =  +1.12      401  |   +1.08  709 |   +0.04 1616 |   -3.89 1959 |  Bellarmine
 966  Jon Mekonnen              =  +1.12      304  |   +1.34  558 |   -0.22 1878 |   +6.12 1048 |  South Dakota St.
 967  London Praytor            =  +1.12      134  |   -0.02 1713 |   +1.14  576 |   +3.30 1296 |  Montana St.
 968  Jordan Clayton            =  +1.12      367  |   +0.67 1028 |   +0.44 1156 |   +2.18 1391 |  Massachusetts
 969  Ven-Allen Lubin           =  +1.12      406  |   +0.81  914 |   +0.30 1302 |  +11.77  570 |  NC State
 970  Ade Popoola               =  +1.11      313  |   +0.43 1254 |   +0.68  927 |   +9.21  775 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Caden Symons              =  +1.11      313  |   +1.35  544 |   -0.24 1895 |   +1.85 1431 |  Evansville
 972  Del Jones                 =  +1.11      141  |   -0.77 2427 |   +1.88  178 |  +10.17  694 |  Seton Hall
 973  Grayson Grove             =  +1.11      212  |   +1.41  510 |   -0.30 1959 |  +10.84  637 |  Minnesota
 974  Ndewedo Newbury           =  +1.11      260  |   -0.25 1972 |   +1.35  434 |   +4.30 1212 |  San Francisco
 975  Jeremiah Davis            =  +1.11      251  |   +2.25  188 |   -1.14 2754 |   +1.92 1426 |  Montana St.
 976  Ethan Elliott             =  +1.10      221  |   +0.19 1488 |   +0.92  733 |   +3.82 1257 |  Northern Ky.
 977  Hudson Mayes              =  +1.10      299  |   +1.19  639 |   -0.09 1764 |   +8.24  843 |  New Mexico
 978  Kaleb Glenn               =  +1.10      171  |   -0.24 1961 |   +1.34  445 |  +14.99  390 |  Michigan St.
 979  Denis Badalau             =  +1.09      151  |   -0.29 2012 |   +1.38  420 |   +4.57 1193 |  Towson
 980  Tunde Vahlberg Fasasi     =  +1.09      382  |   +0.40 1289 |   +0.70  916 |   +7.86  891 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Bol Agu                   =  +1.09      277  |   -0.42 2141 |   +1.52  348 |   -5.49 2099 |  FDU
 982  Mekai Johnson             =  +1.09      152  |   -0.37 2089 |   +1.46  380 |  +10.18  692 |  Saint Joseph's
 983  Momo Nkugwa               =  +1.09      306  |   +1.21  629 |   -0.13 1788 |   -0.09 1606 |  Vermont
 984  Jonathan Griman           =  +1.09      157  |   +0.05 1635 |   +1.04  641 |   +9.71  738 |  Arizona St.
 985  Cole Certa                =  +1.09      430  |   -0.01 1698 |   +1.10  613 |   +2.10 1400 |  Clemson
 986  Parker Jones              =  +1.09      360  |   +1.10  693 |   -0.02 1679 |   -1.48 1724 |  Colgate
 987  EJ Horton                 =  +1.09      189  |   -1.22 2783 |   +2.30   92 |   +7.34  940 |  North Texas
 988  Hunter Harding            =  +1.08      173  |   +0.95  807 |   +0.13 1515 |   -0.93 1677 |  Elon
 989  Dasonte Bowen             =  +1.08      415  |   +1.09  701 |   -0.01 1671 |   +5.25 1131 |  Penn St.
 990  Chaze Harris              =  +1.08      261  |   +2.05  239 |   -0.97 2621 |   +8.99  790 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Kameron Taylor            =  +1.08      425  |   +1.81  327 |   -0.74 2415 |   +9.89  723 |  Florida St.
 992  Clayton Parker            =  +1.08      335  |   +1.92  286 |   -0.84 2519 |   -2.99 1866 |  Morehead St.
 993  Malchiah Marable          =  +1.08      156  |   +0.18 1505 |   +0.90  750 |   +0.05 1594 |  Central Ark.
 994  Al Amadou                 =  +1.07      108  |   +1.56  441 |   -0.48 2153 |   -8.30 2362 |  Milwaukee
 995  Joaquim Boumtje Boumtje   =  +1.07      281  |   -0.09 1810 |   +1.16  555 |  +12.46  531 |  Duke
 996  Braeden Carrington        =  +1.07      351  |   +0.17 1511 |   +0.90  752 |   +5.80 1076 |  Wisconsin
 997  Malick Diallo             =  +1.07      182  |   -0.36 2086 |   +1.43  397 |   +4.68 1180 |  Loyola Chicago
 998  Sean Pouedet              =  +1.07      102  |   +0.07 1618 |   +1.00  672 |   +8.68  817 |  CSU Bakersfield
 999  Jason Scott               =  +1.06      105  |   +1.73  357 |   -0.66 2352 |   -2.20 1807 |  Cal Poly
1000  D.J. Wagner               =  +1.06      336  |   +0.95  808 |   +0.11 1535 |   +6.38 1018 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Matas Buteliauskas        =  +1.06      123  |   -0.51 2204 |   +1.57  321 |   +3.01 1316 |  Buffalo
1002  M.J. Wardlow              =  +1.06      217  |   +1.04  737 |   +0.02 1641 |   +6.13 1045 |  Lamar University
1003  Riley Jacobs              =  +1.06      330  |   +0.12 1565 |   +0.94  724 |   -5.81 2132 |  UMBC
1004  Jaiden Glover-Toscano     =  +1.06      336  |   +0.32 1356 |   +0.74  880 |  +10.72  647 |  Saint Joseph's
1005  Samson Aletan             =  +1.06      103  |   -0.66 2331 |   +1.72  237 |  +11.48  591 |  Providence
1006  Derek Rollins             =  +1.06      159  |   +0.30 1376 |   +0.75  861 |   -2.25 1811 |  Lindenwood
1007  Trevor Mullin             =  +1.05      344  |   +0.85  883 |   +0.20 1424 |   -3.31 1892 |  Yale
1008  Aaron Goldstein           =  +1.05      125  |   +1.28  592 |   -0.23 1887 |   +2.45 1371 |  South Alabama
1009  Braylon Wenger            =  +1.05      390  |   -0.32 2042 |   +1.37  425 |   +5.03 1146 |  Louisiana Tech
1010  Brett Freeman             =  +1.05      140  |   -0.48 2181 |   +1.53  342 |   -1.65 1752 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Mookie Cook               =  +1.05      250  |   +0.58 1114 |   +0.47 1127 |   +7.41  930 |  San Jose St.
1012  Jaydon Young              =  +1.05      226  |   +1.49  474 |   -0.45 2122 |   +6.40 1012 |  North Carolina
1013  Cameron Lomax             =  +1.05      120  |   +2.07  233 |   -1.02 2669 |  +15.86  347 |  SMU
1014  Larry Johnson             =  +1.04      320  |   +2.03  244 |   -0.99 2640 |   +6.46 1008 |  McNeese
1015  Giannos Xanthopoulos      =  +1.04      128  |   -0.56 2249 |   +1.60  299 |   +2.04 1406 |  New Hampshire
1016  Jonathan Barton           =  +1.04      228  |   -0.69 2359 |   +1.73  229 |   +3.97 1243 |  Towson
1017  Tyus Parrish-Tillman      =  +1.04      217  |   -0.08 1799 |   +1.12  587 |   -0.93 1676 |  UC Riverside
1018  Martay Barnes             =  +1.04      195  |   +0.00 1683 |   +1.04  644 |  +10.71  649 |  Florida St.
1019  Aidan Cammann             =  +1.04      208  |   +0.41 1276 |   +0.63  964 |  +10.91  631 |  Stanford
1020  Kanye Clary               =  +1.03      118  |   +0.32 1354 |   +0.71  902 |  +10.51  671 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  King Grace                =  +1.03      246  |   +1.76  344 |   -0.73 2405 |   +8.82  809 |  Mississippi St.
1022  Micah Smith               =  +1.03      234  |   +0.20 1480 |   +0.83  807 |   -5.53 2103 |  West Ga.
1023  Solomon Ominu             =  +1.03      168  |   +0.26 1423 |   +0.77  850 |   -5.72 2127 |  LSU New Orleans
1024  Jack Janicki              =  +1.03      104  |   +0.71  994 |   +0.31 1296 |  +13.45  473 |  Wisconsin
1025  Boubacar Djigo            =  +1.02      142  |   +0.36 1321 |   +0.67  936 |   +8.68  818 |  Marshall
1026  Cobi Campbell             =  +1.02      154  |   +2.03  248 |   -1.01 2656 |  +12.55  527 |  Liberty
1027  Jalen Jackson             =  +1.02      368  |   +0.84  892 |   +0.18 1454 |   +7.68  910 |  Butler
1028  Jahmere Tripp             =  +1.02      271  |   +0.67 1038 |   +0.35 1246 |  +12.08  551 |  Rhode Island
1029  Lance Waddles             =  +1.02      420  |   +1.95  275 |   -0.93 2590 |   -1.07 1692 |  Campbell
1030  Moussa Konare             =  +1.01      179  |   +0.02 1665 |   +1.00  677 |   +4.26 1215 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Q.WILLIAMS                =  +1.01      102  |   -0.19 1917 |   +1.20  530 |   +4.70 1176 |  Coastal Carolina
1032  Rolyns Aligbe             =  +1.01      201  |   -0.43 2147 |   +1.45  385 |  +11.95  556 |  Xavier
1033  Amon Dörries              =  +1.01      334  |   +2.20  197 |   -1.19 2790 |   +6.82  973 |  Richmond
1034  Brayden Young             =  +1.00      246  |   -0.75 2409 |   +1.75  220 |   +0.03 1596 |  Northeastern
1035  JaQualon "JQ" Roberts     =  +1.00      165  |   +0.53 1149 |   +0.47 1125 |  +14.17  431 |  Davidson
1036  DJ Hudson                 =  +1.00      140  |   +0.83  899 |   +0.17 1468 |  +11.49  590 |  UIC
1037  Miles Byrd                =  +0.99      394  |   -0.52 2209 |   +1.51  353 |   +4.97 1151 |  Providence
1038  Matthieu Biembongo        =  +0.99      115  |   -0.90 2545 |   +1.90  173 |   -0.95 1679 |  Western Ill.
1039  Ben Bradford              =  +0.99      354  |   +0.07 1611 |   +0.92  736 |   +2.43 1373 |  Col. of Charleston
1040  Christian King            =  +0.99      218  |   +1.11  690 |   -0.12 1781 |   +2.60 1354 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Sean Cusano               =  +0.99      167  |   +1.42  508 |   -0.43 2108 |   +6.33 1023 |  Chattanooga
1042  Decarl Payne              =  +0.99      143  |   +0.24 1444 |   +0.74  868 |   +8.89  802 |  ETSU
1043  Triston Wilson            =  +0.99      386  |   +1.23  616 |   -0.25 1903 |   -4.50 2015 |  Presbyterian
1044  Ryan Jackson, Jr.         =  +0.99      132  |   +0.65 1059 |   +0.34 1269 |   +9.95  716 |  UTEP
1045  RaSheed Jones             =  +0.98      203  |   +0.77  948 |   +0.21 1412 |   +9.75  736 |  Rutgers
1046  Sheek Pearson             =  +0.98      133  |   +0.35 1327 |   +0.63  966 |  +15.97  340 |  Saint Louis
1047  Tamiel Green              =  +0.98      197  |   -0.02 1711 |   +0.99  681 |   -6.19 2159 |  Northern Ariz.
1048  Terrance Arceneaux        =  +0.98      173  |   +0.46 1217 |   +0.52 1067 |  +16.85  301 |  George Washington
1049  Arden Conyers             =  +0.98      216  |   +0.78  934 |   +0.20 1438 |  +10.92  630 |  Charlotte
1050  Dhani Miller              =  +0.98      315  |   -0.20 1927 |   +1.17  551 |   +3.18 1307 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Hudson Scroggins          =  +0.97      112  |   +0.67 1037 |   +0.31 1299 |   +7.92  880 |  Valparaiso
1052  Liutauras Lelevicius      =  +0.97      373  |   +0.66 1049 |   +0.31 1294 |   +3.26 1300 |  Clemson
1053  Michael Marcus Jr.        =  +0.97      121  |   +0.86  873 |   +0.11 1533 |  +16.91  296 |  George Mason
1054  Arrinten Page             =  +0.97      261  |   -0.11 1833 |   +1.08  622 |   +4.15 1228 |  Providence
1055  Brock Vice                =  +0.97      313  |   +1.15  667 |   -0.18 1837 |   +1.84 1432 |  Kansas St.
1056  Michael Mora              =  +0.97      253  |   +0.62 1076 |   +0.35 1254 |  +10.03  708 |  Wyoming
1057  Kaden House               =  +0.97      250  |   +0.75  973 |   +0.22 1409 |   +4.82 1166 |  Maryland
1058  Chace Holley              =  +0.97      220  |   -0.28 2008 |   +1.25  495 |   +4.73 1173 |  San Diego
1059  Tiefing Diawara           =  +0.96      149  |   +1.96  273 |   -1.00 2649 |   +8.95  796 |  South Fla.
1060  Erik Makke                =  +0.96      273  |   +1.73  355 |   -0.77 2450 |   +2.48 1369 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jamal Sumlin              =  +0.96      302  |   +0.69 1011 |   +0.27 1348 |   +3.00 1318 |  Kent St.
1062  Shane Pendergrass         =  +0.96      170  |   +0.67 1031 |   +0.29 1322 |  +15.49  371 |  George Mason
1063  Trevon Carter-Givens      =  +0.96      129  |   -0.39 2113 |   +1.35  435 |  +13.06  496 |  Creighton
1064  Damon Howard Jr           =  +0.96      107  |   -0.42 2139 |   +1.38  421 |  +12.21  545 |  Tennessee St.
1065  Morris Ugusuk             =  +0.96      344  |   +1.54  450 |   -0.58 2255 |   +6.39 1015 |  Stony Brook
1066  Jimmie Williams           =  +0.96      261  |   +0.95  810 |   +0.01 1652 |   +8.05  865 |  Ohio St.
1067  Jordy Barnes              =  +0.96      310  |   +0.06 1628 |   +0.90  745 |   +1.00 1502 |  Utah Valley
1068  Logan Duncomb             =  +0.96      335  |   +1.81  326 |   -0.86 2533 |  +12.32  539 |  Notre Dame
1069  Dominik Robinson          =  +0.95      163  |   +0.52 1155 |   +0.43 1169 |   +0.41 1569 |  Washington St.
1070  Brett Decker Jr.          =  +0.95      244  |   +0.94  818 |   +0.01 1656 |  +13.54  464 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Alex Wilkins              =  +0.95      306  |   +1.34  556 |   -0.39 2068 |   +7.20  952 |  Kentucky
1072  Felipe Patino             =  +0.95      246  |   -0.35 2078 |   +1.30  464 |   -5.34 2084 |  Stonehill
1073  Chansey Willis Jr.        =  +0.95      347  |   +0.30 1378 |   +0.65  951 |   +2.63 1351 |  Kent St.
1074  Neiko Mundey              =  +0.95      103  |   +0.22 1468 |   +0.73  887 |  +21.00  155 |  Texas A&M
1075  Olivier Rioux             =  +0.94      204  |   +0.55 1140 |   +0.39 1199 |   +5.24 1132 |  UC Irvine
1076  Malik Mack                =  +0.94      438  |   +0.60 1094 |   +0.34 1259 |   +3.64 1268 |  Providence
1077  Jeremiah Johnson          =  +0.94      204  |   +0.58 1108 |   +0.36 1237 |   +9.74  737 |  Tulsa
1078  Elias Rapieque            =  +0.93      196  |   -1.24 2793 |   +2.17  118 |   +4.56 1196 |  Loyola Chicago
1079  Katrelle Harmon           =  +0.93      305  |   +0.62 1077 |   +0.32 1286 |   +6.38 1017 |  Creighton
1080  Zayden High               =  +0.93      379  |   +0.59 1100 |   +0.34 1256 |   +8.12  856 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Zach Kinziger             =  +0.93      184  |   +0.79  931 |   +0.15 1489 |   +7.61  914 |  Wisconsin
1082  Brandon Jennings          =  +0.93      276  |   +1.18  645 |   -0.25 1905 |   +9.95  714 |  VCU
1083  Marley Zeller             =  +0.93      142  |   +0.33 1343 |   +0.60  996 |   +4.52 1200 |  Cal St. Fullerton
1084  Brandon Garrison          =  +0.93      269  |   +2.06  236 |   -1.13 2746 |   +3.83 1255 |  Alabama
1085  Marqus Marion             =  +0.93      298  |   +0.52 1159 |   +0.41 1183 |   +2.86 1329 |  ETSU
1086  Troy Henderson            =  +0.93      138  |   +0.82  905 |   +0.11 1546 |  +12.50  530 |  Tennessee
1087  Jaylen Smith              =  +0.93      421  |   +1.02  750 |   -0.09 1761 |   +3.48 1283 |  Kansas City
1088  Cheikh Biteye             =  +0.93      113  |   -0.19 1921 |   +1.12  593 |   -3.94 1965 |  Nicholls
1089  Colin White               =  +0.93      136  |   -0.24 1958 |   +1.17  554 |   +9.68  743 |  Akron
1090  Jeremiah Jones            =  +0.93      305  |   +0.67 1033 |   +0.26 1370 |   +6.61  990 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  John Bol                  =  +0.93      318  |   +0.18 1490 |   +0.74  869 |   +5.55 1103 |  UCF
1092  Damien Mayo Jr.           =  +0.92      356  |   +0.90  851 |   +0.03 1634 |   +6.05 1056 |  Southern Ill.
1093  Ozgur Cengiz              =  +0.92      229  |   +1.72  363 |   -0.79 2465 |   +5.40 1118 |  Stony Brook
1094  Quel'Ron House            =  +0.92      271  |   +1.19  640 |   -0.27 1925 |  +13.13  490 |  Texas St.
1095  Timotej Malovec           =  +0.92      260  |   +1.22  622 |   -0.30 1957 |   +1.78 1435 |  Kansas St.
1096  Roman Siulepa             =  +0.92      169  |   -0.53 2226 |   +1.45  383 |  +18.42  227 |  Ole Miss
1097  Kyle Evans                =  +0.91      174  |   -0.09 1805 |   +1.00  674 |  +13.54  463 |  NC State
1098  Mike James                =  +0.91      426  |   -0.09 1801 |   +1.00  678 |   +6.88  968 |  South Fla.
1099  Alex Mack                 =  +0.91      214  |   -0.08 1798 |   +0.99  685 |  -10.47 2555 |  Canisius
1100  Khaman Maker              =  +0.91      192  |   +0.22 1461 |   +0.68  926 |   +7.94  877 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Jaylen Fenner             =  +0.91      421  |   -0.72 2380 |   +1.62  289 |   +4.73 1172 |  Louisiana Tech
1102  Fedor Zugic               =  +0.91      294  |   -0.06 1772 |   +0.96  707 |   +6.53  997 |  Santa Clara
1103  Jibbe Sicking             =  +0.91      327  |   -1.07 2662 |   +1.98  156 |   +4.65 1184 |  Kansas City
1104  Johnny Kinziger           =  +0.90      420  |   +1.45  492 |   -0.55 2227 |   +2.56 1361 |  Illinois St.
1105  Billy White III           =  +0.90      249  |   +2.01  255 |   -1.11 2731 |  +10.36  682 |  SMU
1106  Yoav Vitlem               =  +0.90      398  |   -1.30 2833 |   +2.20  113 |   +2.59 1357 |  San Francisco
1107  Jeremiah Cherry           =  +0.90      303  |   +0.78  932 |   +0.12 1530 |  +10.18  690 |  San Diego St.
1108  David Tubek               =  +0.90      294  |   +0.93  832 |   -0.03 1690 |   -7.65 2303 |  USC Upstate
1109  Amadou Doumbia            =  +0.90      248  |   +0.06 1622 |   +0.83  801 |   +7.93  879 |  Arkansas St.
1110  Ruben Dominguez           =  +0.89      257  |   -0.43 2144 |   +1.33  449 |  +11.07  617 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Caden Powell              =  +0.89      215  |   +0.34 1338 |   +0.56 1038 |  +10.58  664 |  Baylor
1112  Cale Barclay              =  +0.89      238  |   +0.41 1273 |   +0.48 1111 |   -7.69 2305 |  Southern Utah
1113  De'Ante Green             =  +0.89      336  |   +0.85  879 |   +0.04 1617 |   +7.84  896 |  Tennessee Tech
1114  Vincent Delano            =  +0.89      230  |   +0.93  833 |   -0.04 1699 |   -6.24 2167 |  Northern Colo.
1115  Adlan Elamin              =  +0.89      161  |   -0.01 1709 |   +0.90  747 |  +13.98  443 |  Cincinnati
1116  Kerem Konan               =  +0.89      332  |   +0.67 1039 |   +0.22 1410 |   +7.85  892 |  Duquesne
1117  Dontrez Williams          =  +0.88      270  |   +0.44 1242 |   +0.44 1155 |   +1.74 1439 |  UNLV
1118  Grant Neal                =  +0.88      180  |   +0.32 1353 |   +0.55 1042 |   -2.99 1867 |  Bellarmine
1119  Pearson Carmichael        =  +0.87      277  |   +0.26 1419 |   +0.61  981 |   +8.21  850 |  Boise St.
1120  Jaxson Thompson           =  +0.87      353  |   +1.29  589 |   -0.42 2102 |   +3.70 1263 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Precious Idiaru           =  +0.87      274  |   +1.98  265 |   -1.12 2737 |   +1.05 1498 |  IU Indy
1122  Ty Pence                  =  +0.87      254  |   +0.38 1301 |   +0.48 1110 |   +8.70  814 |  Akron
1123  EJ Vernon                 =  +0.87      193  |   -0.83 2481 |   +1.70  251 |   +7.26  943 |  Boston U.
1124  Jaylin Stewart            =  +0.86      113  |   +1.38  531 |   -0.51 2189 |   +6.26 1032 |  SMU
1125  Joshua Dalton             =  +0.86      342  |   +0.93  835 |   -0.06 1725 |   -3.01 1869 |  Elon
1126  Dominick Nelson           =  +0.86      318  |   -0.17 1898 |   +1.03  649 |   +0.49 1563 |  Utah Valley
1127  HARRY.BEAUCHAMP           =  +0.86       99  |   -0.08 1793 |   +0.93  725 |   -1.52 1732 |  Central Ark.
1128  Isaiah Johnson-Arigu      =  +0.86      321  |   +1.66  388 |   -0.81 2482 |   -4.14 1984 |  UNI
1129  Armon Almuttar            =  +0.85      116  |   -0.13 1855 |   +0.98  693 |   +1.05 1496 |  Northwestern St.
1130  Cameron Grant             =  +0.85      336  |   +1.42  507 |   -0.57 2244 |   -5.62 2115 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Tyran Mason               =  +0.85      392  |   +0.62 1078 |   +0.23 1398 |   +3.74 1261 |  ETSU
1132  Isaac Hawkins             =  +0.85      181  |   +0.97  789 |   -0.12 1786 |   +1.25 1471 |  Utah Valley
1133  Kole Williams             =  +0.85      247  |   +0.38 1305 |   +0.47 1134 |   -3.86 1955 |  Le Moyne
1134  Frank Oguche              =  +0.85      234  |   +1.12  684 |   -0.27 1929 |   +7.70  905 |  Charlotte
1135  Jamari McDowell           =  +0.84      320  |   +1.68  379 |   -0.84 2507 |  +10.64  658 |  Wake Forest
1136  Julius Price              =  +0.84      441  |   +0.46 1213 |   +0.38 1210 |   +7.34  937 |  Stanford
1137  Nick Allen                =  +0.84      131  |   +0.28 1403 |   +0.56 1033 |   +6.98  963 |  Illinois St.
1138  Ishan Sharma              =  +0.84      375  |   +1.27  597 |   -0.43 2115 |  +10.71  650 |  Saint Louis
1139  Jayden Dawson             =  +0.84      298  |   +0.34 1335 |   +0.50 1091 |   +5.51 1107 |  Loyola Chicago
1140  Aidan McDowell            =  +0.84      342  |   +0.30 1379 |   +0.54 1052 |   -1.90 1770 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Devon Pryor               =  +0.84      314  |   -0.01 1696 |   +0.84  795 |   -1.42 1718 |  UTRGV
1142  Jerrin Samuel             =  +0.83      147  |   +0.09 1591 |   +0.74  876 |  +10.15  697 |  Furman
1143  JT Pettigrew              =  +0.83      313  |   +0.87  866 |   -0.04 1701 |   +5.22 1134 |  Valparaiso
1144  Jalen Pitre               =  +0.83      193  |   +0.38 1302 |   +0.45 1147 |   -1.46 1720 |  Buffalo
1145  Benny Gealer              =  +0.83      325  |   +1.22  625 |   -0.39 2064 |   +7.49  924 |  UIC
1146  Kayde Dotson              =  +0.83      176  |   -0.21 1939 |   +1.04  645 |   -2.55 1834 |  UC San Diego
1147  Mister Dean               =  +0.83      104  |   +0.90  849 |   -0.07 1736 |   +3.79 1259 |  UCF
1148  Kaden Magwood             =  +0.82      157  |   +0.49 1183 |   +0.33 1273 |  +12.92  506 |  Murray St.
1149  Dragos Lungu              =  +0.82      381  |   +0.55 1133 |   +0.27 1352 |   +1.56 1451 |  Fresno St.
1150  Dai Dai Ames              =  +0.82      256  |   +0.01 1680 |   +0.82  813 |   +7.96  876 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Jamier Jones              =  +0.82      293  |   +0.46 1216 |   +0.36 1229 |   +6.15 1043 |  Missouri
1152  Maksim Brnovic            =  +0.82      205  |   +1.00  768 |   -0.18 1842 |  +12.91  507 |  Arizona
1153  Sin'Cere Jones            =  +0.81      101  |   -0.07 1783 |   +0.88  766 |  +16.27  330 |  Virginia Tech
1154  Davion Hill               =  +0.81      288  |   +1.72  362 |   -0.91 2569 |   +5.55 1104 |  San Diego
1155  Vaughn Weems              =  +0.81      349  |   +0.80  920 |   +0.01 1648 |   +7.54  922 |  Nevada
1156  Jackson Holt              =  +0.81      240  |   +0.58 1104 |   +0.22 1403 |   -4.10 1978 |  Eastern Ky.
1157  Joe Sayler                =  +0.81      311  |   +1.50  469 |   -0.70 2393 |   +5.21 1136 |  South Dakota St.
1158  Tristen Guillouette       =  +0.80      139  |   +0.79  923 |   +0.01 1650 |   +7.13  955 |  FGCU
1159  Eric Dibami               =  +0.80      201  |   -0.09 1806 |   +0.89  760 |  +10.88  634 |  UC Santa Barbara
1160  Trevian Carson            =  +0.80      140  |   +0.18 1497 |   +0.62  979 |  +14.32  426 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Beau Billingsley          =  +0.80      182  |   -0.28 2010 |   +1.08  626 |   +0.44 1567 |  A&M-Corpus Christi
1162  David Terrell Jr.         =  +0.80      319  |   +0.54 1146 |   +0.26 1372 |  +10.71  648 |  SMU
1163  Sasa Ciani                =  +0.79      194  |   -0.24 1966 |   +1.04  648 |   -3.09 1875 |  Sacramento St.
1164  Corey Chest               =  +0.79      129  |   +0.85  886 |   -0.05 1715 |   +4.63 1185 |  McNeese
1165  Landon Vanderwarker       =  +0.79      195  |   -0.74 2398 |   +1.53  339 |   +4.55 1198 |  Kent St.
1166  Chandler Watts            =  +0.79      163  |   +0.53 1153 |   +0.26 1362 |   -3.86 1954 |  Southern Miss.
1167  Gerard O'Keefe            =  +0.79      340  |   +0.96  796 |   -0.18 1834 |   +6.28 1029 |  Columbia
1168  Hamad Mousa               =  +0.79      322  |   +1.16  659 |   -0.38 2050 |   -6.53 2193 |  Cal Poly
1169  Jayson Petty              =  +0.79      287  |   -0.42 2137 |   +1.20  528 |   -6.55 2196 |  Central Mich.
1170  Cameron Fens              =  +0.78      134  |   +0.22 1469 |   +0.57 1022 |   +5.92 1065 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Anton Strelnikov          =  +0.78      195  |   +0.31 1372 |   +0.47 1132 |   +4.93 1160 |  Dartmouth
1172  Dorian Finister           =  +0.78      263  |   -0.24 1962 |   +1.01  664 |   +7.69  906 |  Charlotte
1173  Christian Williams        =  +0.77      318  |   +0.69 1013 |   +0.08 1572 |   +3.23 1303 |  Cal St. Fullerton
1174  Jaquan Womack             =  +0.77      356  |   +0.48 1196 |   +0.29 1321 |   +3.18 1306 |  Towson
1175  Christophe Pare           =  +0.77      136  |   -0.79 2445 |   +1.56  326 |   -7.62 2300 |  UIW
1176  Elijah Jones              =  +0.77      243  |   +0.17 1508 |   +0.59 1002 |  +13.16  485 |  George Mason
1177  Jayden Riley              =  +0.77      122  |   -0.21 1944 |   +0.98  692 |   +0.99 1505 |  SIUE
1178  Isaiah Sutherland         =  +0.76      238  |   +0.41 1269 |   +0.35 1243 |   -0.74 1664 |  Green Bay
1179  Ansar Osman               =  +0.76      102  |   +0.20 1481 |   +0.57 1028 |   -1.83 1765 |  North Ala.
1180  Ariik Mawien              =  +0.76      113  |   +0.70 1005 |   +0.06 1600 |   -1.92 1772 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Alier Maluk               =  +0.75      252  |   +1.72  358 |   -0.97 2622 |   +6.62  989 |  McNeese
1182  Tylen Riley               =  +0.75      222  |   +0.12 1566 |   +0.62  971 |  +10.83  639 |  Cincinnati
1183  Kaia Isaac                =  +0.75      270  |   -1.08 2666 |   +1.82  196 |   -2.79 1851 |  Portland
1184  Oliver Kanden             =  +0.74      150  |   +1.33  561 |   -0.59 2265 |   +5.76 1079 |  Pepperdine
1185  Evan Boisdur              =  +0.74      291  |   +0.40 1288 |   +0.35 1248 |   -0.52 1648 |  Abilene Christian
1186  Jaxon Prunty              =  +0.74      185  |   +0.54 1147 |   +0.21 1416 |   -3.02 1871 |  Western Caro.
1187  Max Pikaar                =  +0.74      347  |   +1.63  401 |   -0.89 2560 |   +5.40 1117 |  Southern Ill.
1188  Luke Gray                 =  +0.74      280  |   +0.41 1272 |   +0.33 1274 |   -3.23 1884 |  Oral Roberts
1189  Elijah Price              =  +0.74      363  |   +1.38  526 |   -0.65 2332 |   +7.68  908 |  Nevada
1190  Luka Savanovic            =  +0.74      114  |   +0.68 1017 |   +0.05 1603 |   +1.90 1427 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Gasper Kocevar            =  +0.73      128  |   -0.01 1703 |   +0.74  871 |   +4.96 1157 |  Howard
1192  Langston Redfield         =  +0.73      161  |   +0.61 1087 |   +0.13 1518 |   +4.97 1152 |  UC Irvine
1193  Marin Petkov              =  +0.73      150  |   -0.07 1791 |   +0.81  826 |   +6.10 1053 |  Ohio
1194  Elijah Duval              =  +0.73      202  |   +0.91  844 |   -0.18 1843 |   +3.21 1304 |  UAB
1195  Michael Walz              =  +0.73      254  |   +0.79  927 |   -0.07 1728 |   +7.84  895 |  Charlotte
1196  Karl Poom                 =  +0.73      170  |   +0.91  847 |   -0.18 1838 |   -4.03 1970 |  North Dakota St.
1197  Salim London              =  +0.72      415  |   +0.65 1056 |   +0.07 1585 |   +0.95 1512 |  UAB
1198  Bryson Lucas              =  +0.72      359  |   +2.17  204 |   -1.46 2954 |   +0.49 1562 |  FGCU
1199  Reese Miller              =  +0.72      298  |   -0.36 2087 |   +1.08  624 |   +6.72  979 |  UTEP
1200  Hayden Tibbits            =  +0.72      465  |   +1.49  481 |   -0.77 2454 |   +3.27 1299 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  TreVaun Clark             =  +0.71      126  |   +0.05 1634 |   +0.67  935 |   +0.00 1601 |  UT Arlington
1202  Mari Jordan               =  +0.71      305  |   -0.38 2104 |   +1.10  614 |   -8.54 2389 |  Bethune-Cookman
1203  Elijah Gertrude           =  +0.71      232  |   -0.10 1823 |   +0.81  815 |  +14.62  410 |  Virginia
1204  Will Felton               =  +0.71      275  |   +0.39 1290 |   +0.32 1287 |   +0.86 1520 |  N.C. A&T
1205  Andrew Osasuyi            =  +0.71      125  |   +0.09 1599 |   +0.62  970 |  +12.02  552 |  Georgia
1206  Tom House                 =  +0.71      358  |   +1.71  367 |   -1.00 2653 |   +6.94  965 |  Furman
1207  Jeremy Elyzee             =  +0.71      358  |   +1.31  579 |   -0.60 2276 |   +1.55 1453 |  UAB
1208  Parker Friedrichsen       =  +0.71      150  |   +0.51 1167 |   +0.20 1432 |   +5.20 1137 |  Washington
1209  Rytis Petraitis           =  +0.71      172  |   -0.17 1895 |   +0.87  767 |   +7.35  934 |  New Mexico
1210  Cam Manyawu               =  +0.70      103  |   -0.39 2108 |   +1.09  620 |  +15.49  372 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Lathan Sommerville        =  +0.70      215  |   +1.30  583 |   -0.59 2271 |   +2.35 1382 |  Washington
1212  Curtis Givens III         =  +0.70      176  |   -0.55 2244 |   +1.25  493 |   +7.60  915 |  Ohio St.
1213  Daemar Kelly              =  +0.70      118  |   -0.22 1948 |   +0.92  738 |   -4.06 1974 |  Mercyhurst
1214  Quan Lax                  =  +0.70      222  |   +0.76  956 |   -0.07 1730 |   -3.71 1946 |  North Ala.
1215  Rene D'Amelio             =  +0.70      193  |   -0.09 1809 |   +0.79  838 |   -2.16 1802 |  California Baptist
1216  Dimitri Clerc             =  +0.69      112  |   -0.01 1702 |   +0.70  908 |   +6.33 1024 |  Massachusetts
1217  Caden Pierce              =  +0.69      294  |   +0.58 1106 |   +0.11 1536 |   +6.41 1010 |  Purdue
1218  Keegan Harvey             =  +0.69      362  |   -0.45 2163 |   +1.14  572 |   -4.42 2009 |  Bryant
1219  Demar Burton              =  +0.69      188  |   +0.32 1352 |   +0.36 1231 |  -10.73 2586 |  Eastern Ill.
1220  Elton James               =  +0.69      169  |   +0.50 1174 |   +0.19 1444 |   -0.51 1647 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Eoin Dillon               =  +0.69      226  |   -0.56 2250 |   +1.24  498 |   +1.07 1493 |  Belmont
1222  Jaxson Ford               =  +0.68      198  |   +0.15 1537 |   +0.53 1059 |   -5.29 2081 |  East Texas A&M
1223  Oscar Goodman             =  +0.68      129  |   +0.70 1004 |   -0.02 1685 |  +11.93  558 |  Michigan
1224  Arness Lawson             =  +0.68      188  |   +0.58 1113 |   +0.10 1553 |   +7.74  901 |  Duquesne
1225  Nyk Lewis                 =  +0.68      371  |   +1.34  557 |   -0.66 2350 |   +9.85  727 |  VCU
1226  Travis Perry              =  +0.68      185  |   +0.22 1464 |   +0.46 1140 |   +9.69  740 |  Dayton
1227  Kany Musungay Tchanda     =  +0.68      141  |   +0.95  805 |   -0.28 1933 |   +0.14 1590 |  Longwood
1228  Devin Royal               =  +0.68      406  |   +0.28 1401 |   +0.40 1197 |   +5.91 1067 |  Villanova
1229  Mason Fuentes             =  +0.68      178  |   -0.05 1761 |   +0.73  890 |   -8.40 2370 |  Stetson
1230  Milhan Charles            =  +0.68      139  |   +0.55 1137 |   +0.12 1522 |   +2.76 1340 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Anthony Thompson          =  +0.67      260  |   +0.16 1524 |   +0.51 1078 |  +10.15  698 |  Ohio St.
1232  Jamari Phillips           =  +0.67      306  |   -0.29 2016 |   +0.96  709 |   -0.67 1661 |  Washington St.
1233  Lazar Djokovic            =  +0.67      354  |   +0.10 1581 |   +0.57 1023 |  +10.13  700 |  VCU
1234  LJ Smith                  =  +0.67      227  |   +1.66  390 |   -0.99 2635 |   +9.15  780 |  Ohio St.
1235  Akbar Waheed III          =  +0.67      109  |   -0.45 2165 |   +1.12  591 |   +9.95  715 |  St. Bonaventure
1236  Devin Vanterpool          =  +0.67      173  |   -0.65 2318 |   +1.32  452 |   +2.77 1339 |  Providence
1237  Aidan Hadaway             =  +0.66      162  |   -0.78 2437 |   +1.44  388 |   -1.24 1704 |  Green Bay
1238  Jackson Keith             =  +0.66      246  |   +0.10 1586 |   +0.57 1027 |  +11.08  616 |  Davidson
1239  Bol Dengdit               =  +0.66      283  |   +0.16 1520 |   +0.50 1093 |   +5.34 1124 |  Hawaii
1240  Izaiah Day                =  +0.66      165  |   +1.22  623 |   -0.56 2235 |   -3.52 1920 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Jamarion Davis-Fleming    =  +0.66      104  |   -0.88 2526 |   +1.54  334 |   +5.76 1081 |  Alabama
1242  Jaheem Webber             =  +0.66      251  |   +0.25 1435 |   +0.41 1185 |   +6.49 1004 |  Southern Ill.
1243  Alex Harper               =  +0.66      183  |   +0.89  852 |   -0.24 1892 |   -0.08 1605 |  Charleston So.
1244  Trevon Payton             =  +0.65      316  |   -0.99 2601 |   +1.64  274 |   -2.05 1792 |  Bradley
1245  Chendall Weaver           =  +0.65      209  |   +0.18 1492 |   +0.47 1133 |  +13.07  494 |  Houston
1246  Trey Williams Jr          =  +0.65      132  |   +0.36 1320 |   +0.29 1319 |   +0.92 1515 |  Missouri St.
1247  Uriyah Rojas              =  +0.65      330  |   +1.39  520 |   -0.74 2421 |   +8.70  815 |  Wyoming
1248  CADE.TYSON                =  +0.65      144  |   +1.26  605 |   -0.61 2291 |  +10.09  703 |  Minnesota
1249  Brennan Miller            =  +0.65      257  |   +0.85  880 |   -0.21 1864 |   -2.18 1804 |  SIUE
1250  William Whorton           =  +0.65      138  |   +0.85  881 |   -0.21 1863 |   +5.61 1096 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Mike Broxton jr           =  +0.65      129  |   +1.40  517 |   -0.75 2428 |   -0.91 1674 |  UTSA
1252  Luke Rasmussen            =  +0.64      267  |   +0.10 1582 |   +0.54 1051 |   +4.22 1219 |  Marshall
1253  Caleb Hollenbeck          =  +0.64      233  |   +0.96  799 |   -0.32 1979 |   +6.71  980 |  Tennessee Tech
1254  Ben Oosterbaan            =  +0.64      196  |   -0.16 1888 |   +0.81  825 |   +8.16  852 |  San Francisco
1255  AJ Storr                  =  +0.64      130  |   +0.48 1198 |   +0.16 1474 |   +1.92 1425 |  UNLV
1256  Kareem Stagg              =  +0.64      268  |   +1.92  283 |   -1.28 2859 |   +9.70  739 |  Georgia
1257  Matt Bewley               =  +0.64      124  |   -0.58 2266 |   +1.22  514 |   -7.05 2236 |  LIU
1258  Kris Parker               =  +0.64      181  |   -1.09 2686 |   +1.73  230 |   +7.73  902 |  Kennesaw St.
1259  Tim Franks                =  +0.64      328  |   +0.38 1299 |   +0.25 1378 |   +3.18 1305 |  St. Thomas (MN)
1260  Foday Sheriff             =  +0.63      229  |   +1.36  541 |   -0.72 2400 |   -8.49 2379 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Will James, Jr.           =  +0.63      289  |   -0.32 2048 |   +0.96  713 |   +0.27 1580 |  Toledo
1262  Ben Shtolzberg            =  +0.63      179  |   +0.84  890 |   -0.21 1868 |  +15.81  349 |  Murray St.
1263  Seydina N'Diaye           =  +0.63      226  |   -0.49 2193 |   +1.12  588 |   +3.82 1258 |  FIU
1264  Scottie Hubbard           =  +0.63      119  |   +0.51 1165 |   +0.12 1528 |   +6.64  985 |  Old Dominion
1265  Massamba Diop             =  +0.63      262  |   +1.33  566 |   -0.70 2391 |   +6.55  994 |  Gonzaga
1266  Josiah Cunningham         =  +0.63      246  |   +0.96  797 |   -0.33 1998 |   +7.98  875 |  Columbia
1267  Buddy Hammer Jr.          =  +0.63      170  |   -0.04 1751 |   +0.67  933 |   +9.17  779 |  Akron
1268  Dillon Watt               =  +0.63      304  |   +0.60 1095 |   +0.03 1624 |   -2.68 1841 |  Army West Point
1269  Chidi Chiakwelu           =  +0.63      273  |   +0.34 1332 |   +0.29 1329 |   -3.67 1939 |  Presbyterian
1270  Sam Orme                  =  +0.63      252  |   +0.15 1542 |   +0.48 1117 |  +14.14  435 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Jayden Thomas             =  +0.62      217  |   -0.29 2018 |   +0.92  735 |   -4.84 2035 |  North Dakota
1272  Dayan Nessah              =  +0.62      280  |   +0.12 1564 |   +0.50 1092 |   +5.95 1062 |  Loyola Chicago
1273  Adante’ Holiman           =  +0.62      295  |   +1.82  323 |   -1.20 2797 |   +5.47 1112 |  Old Dominion
1274  Owen Bronston, Jr.        =  +0.62      177  |   -0.21 1941 |   +0.83  802 |   -7.72 2315 |  Cleveland St.
1275  Nic Codie                 =  +0.62      180  |   -0.82 2468 |   +1.44  393 |   +8.91  800 |  SMU
1276  Lase Olalere              =  +0.62      261  |   -0.16 1879 |   +0.78  843 |   -0.61 1654 |  Charleston So.
1277  Isaiah Lewis              =  +0.62      163  |   -0.10 1814 |   +0.72  896 |   -0.98 1685 |  A&M-Corpus Christi
1278  Baye Fall                 =  +0.62      166  |   +0.26 1418 |   +0.35 1239 |   +1.97 1421 |  Fresno St.
1279  Elidjah Savane            =  +0.61      261  |   -0.78 2440 |   +1.40  408 |   -0.75 1666 |  Ga. Southern
1280  Korbin Dixon              =  +0.60      118  |   -0.66 2328 |   +1.26  488 |   +0.01 1600 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Gus Yalden                =  +0.60      152  |   +0.66 1046 |   -0.06 1724 |   +5.29 1130 |  Vermont
1282  Dylan James               =  +0.60      318  |   -1.03 2635 |   +1.63  281 |  +14.99  389 |  George Washington
1283  Kameron Foman             =  +0.60      278  |   +0.51 1170 |   +0.09 1568 |   -8.17 2359 |  Chicago St.
1284  Antoine Lorick III        =  +0.60      303  |   -0.05 1757 |   +0.64  954 |   -2.81 1855 |  Buffalo
1285  Julian Bowie              =  +0.59      244  |   +1.21  633 |   -0.61 2293 |   +4.96 1156 |  Boise St.
1286  Rashaud Marshall          =  +0.59      242  |   -0.40 2119 |   +0.99  686 |   -3.64 1935 |  Austin Peay
1287  Yoav Berman               =  +0.59      363  |   +0.65 1055 |   -0.06 1722 |   +7.23  949 |  Duquesne
1288  Jevon Porter              =  +0.59      402  |   +0.95  804 |   -0.36 2035 |   +1.12 1485 |  LMU (CA)
1289  DUG.MCDANIEL              =  +0.59      125  |   +0.06 1626 |   +0.53 1058 |   +9.91  720 |  Pacific
1290  Devin Williams            =  +0.59      251  |   +0.81  916 |   -0.22 1879 |   +7.03  959 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Torian Lee                =  +0.59      135  |   +0.18 1501 |   +0.41 1186 |   +4.77 1167 |  UC Irvine
1292  Jameel Morris             =  +0.59      250  |   -0.11 1831 |   +0.70  919 |   -9.13 2434 |  Bethune-Cookman
1293  Gabriel Landeira          =  +0.59      163  |   +0.28 1399 |   +0.30 1305 |   +8.86  806 |  Georgetown
1294  Eetu Heinonen             =  +0.59      139  |   +0.04 1648 |   +0.55 1044 |  +14.06  440 |  Davidson
1295  Mason Ritter              =  +0.58      289  |   +1.03  745 |   -0.45 2121 |   +6.26 1031 |  Columbia
1296  Maruan Cicic              =  +0.58      153  |   +0.89  854 |   -0.31 1969 |   -0.63 1656 |  Green Bay
1297  Josh Smith                =  +0.58      251  |   +0.95  815 |   -0.37 2046 |   -4.62 2023 |  Southern Ind.
1298  Yonatan Levy              =  +0.58      271  |   +0.22 1463 |   +0.36 1238 |   +3.51 1279 |  Chattanooga
1299  Montana Wheeler           =  +0.58      178  |   +0.83  904 |   -0.25 1904 |   +3.42 1288 |  Kansas St.
1300  Rory Hawke                =  +0.57      108  |   +1.07  715 |   -0.50 2167 |  +11.65  580 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  LJ Hackman                =  +0.57      271  |   +1.37  535 |   -0.79 2468 |   +2.45 1372 |  Western Ky.
1302  Taj Au-Duke               =  +0.57      380  |   -0.14 1868 |   +0.71  901 |   +7.77  900 |  St. Bonaventure
1303  Gabe Weis                 =  +0.57      150  |   +0.36 1318 |   +0.21 1415 |   +3.00 1317 |  Western Ky.
1304  Caden Bell                =  +0.57      300  |   +1.10  698 |   -0.53 2202 |   -2.22 1808 |  UTRGV
1305  Sir Issac Herron          =  +0.57      108  |   +0.14 1551 |   +0.43 1166 |   +2.71 1344 |  Temple
1306  Donovan Williams Jr.      =  +0.57      138  |   +1.25  609 |   -0.68 2373 |  +14.69  407 |  Georgia
1307  Isaiah Brown              =  +0.56      190  |   -0.04 1754 |   +0.60  992 |   +2.53 1363 |  Howard
1308  Maximo Adams              =  +0.56      323  |   -1.19 2763 |   +1.75  219 |   +4.59 1187 |  North Carolina
1309  Tianhao (Howie) Wu        =  +0.56      130  |   +0.16 1534 |   +0.41 1190 |  -15.14 2871 |  Mississippi Val.
1310  Kai Simpson               =  +0.56      325  |   +0.51 1164 |   +0.05 1609 |   -3.36 1900 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jasraj Gill               =  +0.55      331  |   +0.53 1150 |   +0.02 1636 |   -3.64 1934 |  Lafayette
1312  BJ Ward                   =  +0.55      402  |   +0.35 1326 |   +0.20 1433 |   +2.33 1384 |  ETSU
1313  Alliou Fall               =  +0.55      197  |   -0.47 2174 |   +1.02  660 |   +0.81 1529 |  Iona
1314  RJ Jones                  =  +0.55      176  |   +0.04 1641 |   +0.51 1082 |   -0.18 1617 |  Washington St.
1315  Jackson Holcombe          =  +0.55      358  |   -0.20 1929 |   +0.75  866 |   +2.92 1326 |  Utah
1316  Kam Burton                =  +0.55      281  |   +1.52  459 |   -0.97 2623 |   -2.84 1858 |  La Salle
1317  Braelon Green             =  +0.55      317  |   -0.85 2495 |   +1.39  411 |   +2.14 1394 |  Eastern Mich.
1318  Ty-Laur Johnson           =  +0.55      266  |   -0.90 2536 |   +1.45  384 |   +0.59 1552 |  Tennessee St.
1319  Emmanuel Innocenti        =  +0.55      220  |   +0.34 1336 |   +0.21 1420 |   +8.63  822 |  Arizona St.
1320  Christian Martin          =  +0.54      128  |   -0.34 2058 |   +0.88  765 |   +4.12 1231 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Kamden McGilveary         =  +0.54      181  |   +0.50 1175 |   +0.04 1611 |   -5.66 2120 |  Ball St.
1322  Jack Browder              =  +0.54      193  |   +1.01  760 |   -0.47 2141 |   -0.03 1603 |  Campbell
1323  Tylis Jordan              =  +0.54      422  |   +1.68  378 |   -1.14 2753 |   +5.20 1138 |  Georgia Tech
1324  Zander Carter             =  +0.54      314  |   +1.05  732 |   -0.51 2177 |   +5.48 1111 |  Liberty
1325  Isaac Celiscar            =  +0.54      258  |   -0.03 1733 |   +0.58 1018 |   +9.87  725 |  Baylor
1326  IJ Ezuma                  =  +0.54      104  |   -0.57 2261 |   +1.11  601 |   -6.13 2152 |  Bethune-Cookman
1327  Anquan Boldin Jr.         =  +0.54      246  |   +0.54 1143 |   -0.00 1668 |   -7.31 2264 |  Stonehill
1328  Evan Stinson              =  +0.54      201  |   -0.83 2480 |   +1.36  430 |   +5.00 1148 |  Stanford
1329  Alton Hamilton IV         =  +0.53      302  |   +0.08 1601 |   +0.45 1148 |   -7.21 2254 |  Eastern Wash.
1330  Jed Miller                =  +0.53      246  |   +0.62 1073 |   -0.09 1756 |   +0.90 1518 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Justin Houser             =  +0.53      226  |   -0.11 1834 |   +0.64  953 |   +0.60 1550 |  FGCU
1332  Bryce Heard               =  +0.53      269  |   -0.08 1797 |   +0.61  982 |   +8.96  792 |  Wichita St.
1333  Joshua Obiora             =  +0.53      340  |   +1.03  739 |   -0.51 2183 |   -1.34 1712 |  Delaware St.
1334  Nate Malosa               =  +0.53      284  |   -1.22 2784 |   +1.75  224 |  -12.44 2704 |  Milwaukee
1335  Jaden Alexander           =  +0.53      367  |   +0.72  992 |   -0.19 1849 |   +2.83 1333 |  CSU Bakersfield
1336  Uriah Tenette             =  +0.52      394  |   -0.02 1716 |   +0.55 1048 |   +6.00 1060 |  New Mexico
1337  Marcus Jackson            =  +0.52      181  |   -0.19 1911 |   +0.71  903 |   -6.39 2181 |  Mercyhurst
1338  Myles Walker              =  +0.52      131  |   -0.20 1930 |   +0.72  893 |   +6.41 1009 |  Nevada
1339  Trey Harris III           =  +0.52      185  |   +0.38 1307 |   +0.15 1487 |   -0.87 1671 |  Tarleton St.
1340  Jorke Aav                 =  +0.52      230  |   +0.15 1539 |   +0.37 1222 |   +0.37 1573 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Tajuan Simpkins           =  +0.52      262  |   +1.49  478 |   -0.97 2626 |   +7.69  907 |  Mississippi St.
1342  Tyler Harris              =  +0.52      191  |   -0.19 1920 |   +0.71  904 |   +2.10 1401 |  UNLV
1343  Jabez Jenkins             =  +0.52      288  |   -0.78 2443 |   +1.30  465 |   +2.78 1337 |  Belmont
1344  Alonzo Clawson-Smith      =  +0.52      236  |   +0.72  985 |   -0.20 1857 |   -7.34 2270 |  Southeast Mo. St.
1345  Samson Reilly             =  +0.51      300  |   +2.19  200 |   -1.68 3057 |   -4.06 1975 |  Sacred Heart
1346  Jaxson Terry              =  +0.51      140  |   +0.61 1081 |   -0.10 1768 |   +5.72 1083 |  Boston U.
1347  Axton Perry               =  +0.51      179  |   +0.69 1007 |   -0.18 1839 |   -4.96 2050 |  Southeast Mo. St.
1348  Jayden Johnson            =  +0.51      100  |   +1.25  610 |   -0.74 2420 |   +1.68 1444 |  Bowling Green
1349  Dusan Makitan             =  +0.51      365  |   +1.48  483 |   -0.97 2628 |   +5.84 1073 |  Ohio
1350  Josh Goodwin              =  +0.51      132  |   +0.24 1446 |   +0.26 1359 |   -0.56 1653 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Makhan Diouf              =  +0.50      161  |   -0.18 1900 |   +0.68  930 |   -2.23 1809 |  Lindenwood
1352  David Torresani           =  +0.50      124  |   -1.14 2728 |   +1.64  275 |  +12.59  526 |  San Diego St.
1353  Will Occomy               =  +0.50       99  |   -1.22 2781 |   +1.72  241 |   -3.43 1910 |  Robert Morris
1354  Jacob Bascom              =  +0.50      173  |   -0.97 2589 |   +1.47  371 |   -5.54 2106 |  Central Mich.
1355  Ronnie Harrison           =  +0.50      320  |   +0.46 1214 |   +0.04 1619 |   -1.55 1737 |  Washington St.
1356  Saliou Niang              =  +0.50      318  |   +0.83  897 |   -0.33 2000 |  +16.05  336 |  LSU
1357  Rahmir Barno              =  +0.50      171  |   +1.32  568 |   -0.83 2501 |   -1.99 1785 |  UC San Diego
1358  Jaylen Thompson           =  +0.49      247  |   -0.48 2183 |   +0.97  705 |   +3.56 1272 |  Pacific
1359  Tre Powell                =  +0.49      166  |   +1.33  565 |   -0.84 2518 |  -12.14 2684 |  Alabama St.
1360  Manie Joses               =  +0.48      163  |   -0.84 2492 |   +1.33  450 |   +4.95 1158 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Antoine Hurns             =  +0.47      191  |   +0.38 1310 |   +0.10 1558 |   +1.50 1457 |  N.C. A&T
1362  Julen Iturbe              =  +0.47      341  |   +0.02 1668 |   +0.46 1142 |   -0.10 1608 |  American
1363  Deywilk Tavarez           =  +0.47      138  |   +1.08  711 |   -0.61 2287 |   -4.34 1998 |  Hofstra
1364  Will McClendon            =  +0.47      296  |   +1.23  620 |   -0.75 2437 |   +6.55  995 |  Pepperdine
1365  Josiah Shackelford        =  +0.47      320  |   +1.57  434 |   -1.10 2728 |   +1.48 1459 |  Bowling Green
1366  Quintero Barnett          =  +0.46      343  |   -0.13 1856 |   +0.59 1003 |   -1.09 1695 |  Middle Tenn.
1367  Luke Isaak                =  +0.46      109  |   -0.03 1731 |   +0.50 1097 |   +6.18 1039 |  UC Irvine
1368  Izan Almansa              =  +0.46      238  |   -0.80 2452 |   +1.26  490 |   +3.88 1252 |  Gonzaga
1369  James Brown               =  +0.46      365  |   -0.11 1840 |   +0.58 1017 |   +1.33 1468 |  Howard
1370  Kevon Vanderhorst         =  +0.46      449  |   -0.67 2341 |   +1.13  578 |   -0.63 1657 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Noah Feddersen            =  +0.46      307  |   -0.75 2410 |   +1.21  522 |   +5.36 1122 |  Colorado
1372  Dallas Hobbs              =  +0.46      238  |   -0.10 1813 |   +0.56 1039 |   +1.00 1503 |  Rice
1373  Kanaan Carlyle            =  +0.46      406  |   +0.69 1010 |   -0.23 1889 |   -1.55 1739 |  Fla. Atlantic
1374  Xander Pintelon           =  +0.46      206  |   -0.03 1730 |   +0.49 1105 |   +9.75  735 |  Wake Forest
1375  Jay Rodgers               =  +0.46      107  |   +0.13 1554 |   +0.33 1280 |   +7.22  951 |  Penn St.
1376  Nino Carter-Smith         =  +0.45      156  |   +0.18 1495 |   +0.27 1349 |   +1.57 1449 |  NIU
1377  Charles Johnston          =  +0.45      331  |   +1.61  412 |   -1.16 2769 |   +6.06 1055 |  Furman
1378  Jabri Fitzpatrick         =  +0.45      282  |   +0.13 1558 |   +0.32 1282 |   +2.12 1398 |  Eastern Mich.
1379  Orlando Lovejoy           =  +0.45      299  |   +0.01 1681 |   +0.44 1154 |   -1.41 1716 |  Green Bay
1380  James Morrow              =  +0.45      213  |   +0.00 1686 |   +0.45 1149 |  -11.10 2608 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Xavier Amos               =  +0.45      159  |   -0.28 2004 |   +0.73  889 |   +6.29 1028 |  Loyola Chicago
1382  Jeff Nwankwo              =  +0.45      315  |   -0.25 1975 |   +0.70  918 |   -3.41 1908 |  Youngstown St.
1383  Je'Shawn Stevenson        =  +0.45      406  |   +0.51 1168 |   -0.06 1723 |   +1.84 1433 |  North Texas
1384  Tyler King                =  +0.45      199  |   -1.53 2961 |   +1.97  157 |   +0.63 1543 |  SIUE
1385  Leo Ricketts              =  +0.44      301  |   -0.30 2022 |   +0.74  874 |   -8.49 2381 |  Loyola Maryland
1386  Vice Zanki                =  +0.44      109  |   +0.45 1224 |   -0.01 1672 |   -1.57 1745 |  La Salle
1387  Julius Thedford           =  +0.44      210  |   +0.34 1334 |   +0.10 1556 |   +3.92 1248 |  Memphis
1388  Danny Carbuccia           =  +0.44      319  |   -1.15 2739 |   +1.59  302 |   +2.70 1345 |  Massachusetts
1389  Gavin Gores               =  +0.44      262  |   -0.37 2093 |   +0.81  824 |   +8.63  823 |  Wyoming
1390  Jordan Marsh              =  +0.43      215  |   +0.09 1593 |   +0.34 1255 |   +2.13 1396 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Youssouf Singare          =  +0.43      239  |   -2.06 3152 |   +2.49   63 |  -12.78 2725 |  Wagner
1392  Dontae Russo-Nance        =  +0.43      213  |   -0.67 2347 |   +1.10  611 |   +8.70  813 |  Pepperdine
1393  Chris Johnson             =  +0.43      354  |   +1.09  700 |   -0.66 2354 |  +11.77  569 |  Oregon St.
1394  Papa Amadou Kante         =  +0.43      233  |   +0.74  976 |   -0.31 1972 |   -4.12 1983 |  Little Rock
1395  Harrison Beauchamp        =  +0.43      100  |   +0.66 1051 |   -0.23 1890 |   -5.49 2098 |  Central Ark.
1396  Owen Larson               =  +0.43      413  |   -0.18 1909 |   +0.61  983 |   +1.61 1447 |  Drake
1397  Dwayne Aristode           =  +0.43      210  |   +1.17  652 |   -0.75 2422 |   +5.68 1088 |  Oregon
1398  Jacob Meyer               =  +0.42      465  |   +0.11 1575 |   +0.30 1303 |   +0.99 1504 |  Georgia St.
1399  Ryan Agarwal              =  +0.42      270  |   -0.16 1890 |   +0.58 1012 |   +4.31 1211 |  Loyola Chicago
1400  Ashton Reynolds           =  +0.42      193  |   -0.30 2023 |   +0.72  897 |   -7.87 2330 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Brandon Fussell           =  +0.41      164  |   +0.15 1541 |   +0.27 1355 |   +0.60 1548 |  Samford
1402  Sam Wright                =  +0.41      308  |   +0.70 1003 |   -0.29 1946 |   -1.95 1778 |  Colgate
1403  Abdullah Ahmed            =  +0.41      197  |   -1.49 2948 |   +1.91  170 |   +0.98 1506 |  Massachusetts
1404  Dallas Gardner            =  +0.41      460  |   +0.41 1279 |   +0.01 1655 |   -1.96 1781 |  Ga. Southern
1405  Ognjen Stankovic          =  +0.41      308  |   +0.04 1645 |   +0.37 1220 |   -2.74 1847 |  Manhattan
1406  Paulius Narvilas          =  +0.41      275  |   +0.75  965 |   -0.34 2007 |   -0.43 1642 |  VMI
1407  Xavier Booker             =  +0.41      209  |   +0.16 1521 |   +0.25 1384 |  +13.51  467 |  UCLA
1408  Nick Petronio             =  +0.41      354  |   +0.77  947 |   -0.36 2029 |   +2.13 1395 |  Delaware
1409  Dominykas Daubaris        =  +0.41      165  |   +1.40  515 |   -0.99 2646 |  +10.59  660 |  California
1410  Frederik Erichsen         =  +0.40      247  |   -0.50 2196 |   +0.90  748 |   -3.72 1947 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Peyton Marshall           =  +0.40      147  |   +0.42 1266 |   -0.01 1676 |   +9.35  764 |  Charlotte
1412  Uzziah Buntyn             =  +0.40      232  |   +0.26 1417 |   +0.14 1499 |   +2.11 1399 |  NIU
1413  Kobe McDowell-White       =  +0.40      380  |   +0.94  823 |   -0.54 2215 |   +2.97 1322 |  Chattanooga
1414  Chad Cook                 =  +0.39      153  |   -1.33 2847 |   +1.72  234 |   +4.18 1225 |  Richmond
1415  Hank Alvey                =  +0.39      315  |   -0.04 1752 |   +0.43 1165 |   -2.78 1850 |  Lehigh
1416  Boogie Fland              =  +0.39      122  |   +0.06 1621 |   +0.32 1281 |   +3.90 1250 |  Florida
1417  Marqui Worthy             =  +0.39      305  |   +1.46  489 |   -1.07 2712 |   +3.93 1245 |  San Diego
1418  Josiah Moore              =  +0.39      338  |   -0.25 1973 |   +0.64  959 |   +2.01 1411 |  Tulane
1419  Marvin Christie III       =  +0.38      121  |   +0.27 1408 |   +0.11 1539 |   -1.46 1721 |  Jacksonville St.
1420  Martin Giant              =  +0.38      148  |   +0.91  846 |   -0.53 2200 |   -5.05 2060 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Tony Williams             =  +0.38      320  |   +0.09 1589 |   +0.29 1327 |   +2.01 1413 |  Fairfield
1422  Max Majerle               =  +0.38      163  |   +1.30  580 |   -0.92 2582 |   -9.88 2512 |  Northern Ariz.
1423  Kayvaun Mulready          =  +0.38      464  |   +1.41  512 |   -1.03 2675 |   +6.64  984 |  Georgetown
1424  Luke Winkel               =  +0.37      317  |   +0.14 1553 |   +0.24 1390 |   -4.07 1976 |  North Dakota
1425  Jarne Elouna Eyenga       =  +0.37      157  |   +1.57  437 |   -1.20 2805 |   +0.90 1519 |  Rice
1426  Kordrick Turner           =  +0.36      230  |   -0.44 2157 |   +0.81  822 |   -2.57 1835 |  Northwestern St.
1427  Jayden Williams           =  +0.36      123  |   +0.29 1392 |   +0.07 1582 |  -15.23 2874 |  Jackson St.
1428  Novak Manojlovic          =  +0.36      134  |   -0.54 2229 |   +0.90  749 |   -3.58 1925 |  Manhattan
1429  Cooper Schwieger          =  +0.36      192  |   -0.27 2001 |   +0.63  961 |  +10.86  636 |  Florida St.
1430  Shane Blakeney            =  +0.36      140  |   +0.21 1471 |   +0.15 1486 |  +10.76  644 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Tayshawn Comer            =  +0.35      267  |   -0.80 2456 |   +1.16  561 |   +2.58 1359 |  Washington
1432  Angelo Brizzi             =  +0.35      146  |   +0.68 1020 |   -0.33 1990 |   +6.36 1019 |  North Carolina
1433  Jaylen Alexander          =  +0.35      263  |   -1.09 2682 |   +1.44  394 |   +0.56 1555 |  Kansas St.
1434  Lazerek Houston           =  +0.35      390  |   +1.16  660 |   -0.82 2492 |   -2.96 1865 |  Washington St.
1435  Jeremy Foumena            =  +0.35      178  |   +0.88  859 |   -0.54 2211 |   +0.51 1560 |  UNLV
1436  Damarien Yates            =  +0.35      150  |   -0.69 2357 |   +1.03  651 |   -5.28 2077 |  North Ala.
1437  Jovan Jester Jr.          =  +0.35      280  |   +0.43 1251 |   -0.09 1752 |   +2.81 1335 |  UC Irvine
1438  Will Shaver               =  +0.34      265  |   -0.13 1857 |   +0.47 1122 |   -0.92 1675 |  Samford
1439  Yaroslav Nikonov          =  +0.34      335  |   +0.71  996 |   -0.38 2052 |   -2.33 1820 |  Portland St.
1440  Josiah Sanders            =  +0.34      351  |   +0.96  795 |   -0.63 2311 |   +6.25 1033 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Kamari Jones              =  +0.34      144  |   -0.03 1729 |   +0.37 1225 |  -10.06 2526 |  LIU
1442  Tahlan Pettway            =  +0.33      368  |   +1.14  674 |   -0.81 2483 |   +7.03  958 |  UNCW
1443  Matai Baptiste            =  +0.33      206  |   +1.18  646 |   -0.85 2526 |   +4.28 1213 |  Boston U.
1444  Ne'quan Brown             =  +0.33      255  |   +1.38  527 |   -1.05 2693 |   -1.02 1688 |  Green Bay
1445  Jackson Williams          =  +0.33      140  |   -0.11 1836 |   +0.44 1157 |  +10.80  640 |  Duquesne
1446  Stevie Elam               =  +0.33      291  |   +0.34 1340 |   -0.01 1674 |   +4.52 1199 |  Miami (OH)
1447  DeMarco Johnson           =  +0.32      106  |   +0.14 1548 |   +0.18 1450 |   +5.79 1077 |  Marshall
1448  Romari Robinson           =  +0.32      130  |   +0.29 1388 |   +0.03 1625 |   -4.92 2043 |  Sacramento St.
1449  Dominykas Pleta           =  +0.32      192  |   -0.27 1999 |   +0.60 1000 |  +12.32  538 |  Iowa St.
1450  Luke Skaljac              =  +0.32      308  |   +1.01  763 |   -0.69 2378 |   +4.75 1171 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Bradyn Hubbard            =  +0.32      264  |   +1.25  611 |   -0.93 2588 |   -5.23 2073 |  Little Rock
1452  Billy Smith               =  +0.32      307  |   +1.11  688 |   -0.79 2466 |   +0.84 1524 |  IU Indy
1453  Jaden Daughtry            =  +0.32      279  |   +0.78  937 |   -0.46 2135 |   +5.30 1129 |  Stony Brook
1454  Jules Isebaert            =  +0.32      108  |   -0.58 2264 |   +0.90  754 |   -3.70 1942 |  UNI
1455  Eli Wilborn               =  +0.32      194  |   -1.37 2882 |   +1.69  254 |   -1.66 1753 |  Merrimack
1456  Chuck Love III            =  +0.32      191  |   +0.04 1643 |   +0.28 1342 |   -5.19 2071 |  Austin Peay
1457  Mikehi Williams           =  +0.31      208  |   +0.64 1066 |   -0.32 1984 |   +2.42 1374 |  Cornell
1458  Adam Harakow              =  +0.31      258  |   -0.15 1878 |   +0.46 1136 |   +3.43 1286 |  Western Mich.
1459  Caleb Steger              =  +0.31      117  |   +0.64 1063 |   -0.33 1995 |  +11.28  599 |  Texas St.
1460  Elhadji Diallo            =  +0.31      156  |   -1.43 2916 |   +1.74  227 |   -0.64 1659 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Rashund Washington Jr     =  +0.31      332  |   +0.34 1331 |   -0.04 1698 |   +6.50 1002 |  UIC
1462  Lazar Milosevic           =  +0.30      267  |   +1.84  321 |   -1.54 2990 |   -0.56 1652 |  Longwood
1463  Sebastian Mack            =  +0.30      302  |   +0.41 1278 |   -0.10 1772 |   -0.28 1629 |  UNLV
1464  Rickey Ballard            =  +0.30      392  |   +0.29 1389 |   +0.01 1651 |   -2.20 1806 |  Queens (NC)
1465  Brendan Coyle             =  +0.30      429  |   +0.26 1420 |   +0.04 1614 |   +3.69 1265 |  Siena
1466  Isaac Davis               =  +0.30      236  |   +0.29 1390 |   +0.01 1653 |   -0.16 1615 |  Utah Valley
1467  Christopher Kirkpatrick   =  +0.29      319  |   +0.75  969 |   -0.46 2133 |   +0.39 1570 |  Princeton
1468  Caleb Smith               =  +0.29      131  |   -0.13 1853 |   +0.42 1177 |   +2.46 1370 |  CSUN
1469  Ashley Sims, II           =  +0.29      351  |   -0.80 2453 |   +1.09  617 |   -9.92 2514 |  Southeastern La.
1470  Cameron Hiatt             =  +0.29      253  |   +0.79  929 |   -0.50 2169 |   -1.13 1697 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Ylan Esso Essis           =  +0.29      293  |   -0.05 1758 |   +0.34 1268 |   +4.37 1205 |  UC Davis
1472  Jayden Pretty             =  +0.29      111  |   -0.00 1693 |   +0.29 1316 |   +0.76 1532 |  South Carolina St.
1473  Connor Dubsky             =  +0.29      265  |   +1.43  504 |   -1.14 2755 |   -5.28 2079 |  UNC Asheville
1474  Christian Doerr           =  +0.29      246  |   -0.57 2258 |   +0.86  779 |   +4.22 1220 |  Towson
1475  Kylan Howze               =  +0.29      234  |   -0.20 1931 |   +0.49 1109 |   +5.59 1098 |  Old Dominion
1476  Amir Taylor               =  +0.29      250  |   +0.17 1509 |   +0.11 1534 |   +3.67 1267 |  Kennesaw St.
1477  Terrance Ford Jr.         =  +0.29      134  |   -0.41 2133 |   +0.70  914 |   +0.32 1577 |  UNLV
1478  Filip Borovicanin         =  +0.28      387  |   -0.31 2033 |   +0.59 1004 |   +6.92  966 |  Xavier
1479  Camden Heide              =  +0.28      313  |   +1.06  725 |   -0.77 2456 |   +8.82  808 |  South Carolina
1480  Jaen Chatman              =  +0.28       99  |   +0.44 1244 |   -0.16 1813 |  +10.49  672 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Treyson Anderson          =  +0.28      238  |   +0.02 1659 |   +0.26 1369 |   +5.31 1128 |  Butler
1482  Bradley Floyd             =  +0.28      259  |   -0.74 2397 |   +1.02  659 |   -3.25 1886 |  Austin Peay
1483  Aleksa Dimitrijevic       =  +0.27      113  |   +0.17 1515 |   +0.10 1555 |   +8.54  829 |  Tulsa
1484  Preston Turner            =  +0.27      139  |   -1.12 2711 |   +1.39  418 |   -1.49 1725 |  UTSA
1485  MAJOR.FREEMAN             =  +0.27      136  |   -0.57 2256 |   +0.83  799 |  -13.26 2756 |  Texas Southern
1486  Davian Williams           =  +0.26      226  |   +0.01 1672 |   +0.25 1385 |  -18.08 3010 |  Prairie View
1487  Matt Dann                 =  +0.26      138  |   -0.19 1914 |   +0.45 1153 |   -3.10 1877 |  Sam Houston
1488  Terry McMorris            =  +0.25      237  |   -0.68 2350 |   +0.93  728 |   +2.03 1409 |  San Diego
1489  Iliam Fevry               =  +0.25      218  |   +0.93  828 |   -0.68 2370 |   +0.98 1508 |  South Dakota
1490  Julius Halaifonua         =  +0.25      280  |   +0.69 1016 |   -0.43 2117 |  +11.13  614 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Benicio Leons             =  +0.25      235  |   +0.05 1631 |   +0.20 1435 |   -7.15 2246 |  Stonehill
1492  Lenny Anigbata            =  +0.25      321  |   +0.44 1241 |   -0.19 1851 |   +2.38 1380 |  Chattanooga
1493  DJ Sandi                  =  +0.25      150  |   -0.79 2447 |   +1.04  647 |   -1.36 1713 |  American
1494  Tucker Anderson           =  +0.24      195  |   +0.31 1371 |   -0.07 1731 |   -3.25 1885 |  Central Ark.
1495  Dennis Parker, Jr.        =  +0.24      124  |   +0.78  935 |   -0.54 2216 |   +7.85  893 |  Kansas
1496  Jelani Hamilton           =  +0.24      298  |   +1.17  653 |   -0.93 2594 |   -2.28 1816 |  Fla. Atlantic
1497  Makhi Leach               =  +0.24      332  |   +1.54  449 |   -1.30 2870 |   +1.20 1478 |  Bowling Green
1498  Erich Harding             =  +0.24      181  |   -1.62 2996 |   +1.86  187 |   +2.69 1347 |  Marshall
1499  Landon Clark              =  +0.24      293  |   +0.17 1510 |   +0.06 1595 |   -0.22 1622 |  Princeton
1500  Bryce Cofield             =  +0.24      315  |   -0.37 2094 |   +0.61  984 |   +2.18 1390 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Kaden Tate                =  +0.23      173  |   -1.48 2938 |   +1.71  244 |   -6.20 2164 |  North Dakota St.
1502  Nathan Kirk               =  +0.23      214  |   +0.65 1058 |   -0.41 2092 |   -0.38 1637 |  Iona
1503  Jason Fontenet II         =  +0.23      331  |   +0.23 1454 |   -0.00 1664 |   +9.05  785 |  Rhode Island
1504  Kaseem Watson             =  +0.23      330  |   +0.01 1678 |   +0.23 1402 |   +0.58 1553 |  East Carolina
1505  Pace Prosser              =  +0.23      538  |   +1.26  601 |   -1.03 2673 |   +3.47 1285 |  Siena
1506  Jalen Vazquez             =  +0.23      274  |   +0.76  961 |   -0.52 2198 |   -1.92 1773 |  Lehigh
1507  Oskar Stumer              =  +0.23      339  |   +0.68 1021 |   -0.45 2126 |   -3.68 1941 |  Denver
1508  Mason Jones               =  +0.23      284  |   -1.52 2956 |   +1.75  222 |   -5.96 2138 |  Ball St.
1509  Jaeden Roberts            =  +0.23      247  |   +0.40 1284 |   -0.17 1826 |   -6.28 2172 |  Western Caro.
1510  Dylan Bordon              =  +0.23      449  |   -0.78 2441 |   +1.01  665 |   +1.16 1482 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  BRAXTON.STACKER           =  +0.23      113  |   +0.07 1614 |   +0.16 1480 |   -9.16 2437 |  UNC Greensboro
1512  Jhett Carter              =  +0.23      243  |   +0.74  977 |   -0.51 2188 |   -1.86 1767 |  Wofford
1513  Kyrone Alexander          =  +0.23      404  |   +0.02 1660 |   +0.21 1421 |   +3.72 1262 |  Boston U.
1514  Luca Ace-Nasteski         =  +0.22      159  |   -0.62 2301 |   +0.85  790 |   -7.54 2292 |  Harvard
1515  Christian Alston          =  +0.22      185  |   +1.21  631 |   -0.99 2638 |   +0.75 1535 |  Tennessee St.
1516  Issac Williamson          =  +0.22      222  |   -1.34 2848 |   +1.56  328 |   -0.36 1632 |  UNLV
1517  Owen Verna                =  +0.22       99  |   -0.04 1745 |   +0.26 1376 |   +9.68  742 |  Saint Joseph's
1518  Timoty van der Knaap      =  +0.22      219  |   -0.92 2556 |   +1.14  573 |   -2.80 1853 |  Bradley
1519  Eric Parnell              =  +0.22      123  |   +0.69 1014 |   -0.47 2142 |   +3.37 1292 |  Georgia St.
1520  Julian Greer              =  +0.21      113  |   -0.04 1755 |   +0.26 1374 |  -19.32 3052 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Tiernan Stynes            =  +0.21      277  |   +1.39  523 |   -1.18 2783 |   +2.66 1350 |  Cal St. Fullerton
1522  Zach Clemence             =  +0.21      234  |   +0.08 1606 |   +0.13 1507 |   +9.48  755 |  Texas A&M
1523  Isaiah Abraham            =  +0.21      303  |   +0.09 1598 |   +0.13 1521 |   +1.93 1424 |  Kansas St.
1524  Josh Ward                 =  +0.21      344  |   +0.57 1122 |   -0.36 2030 |   +1.48 1460 |  Cal St. Fullerton
1525  Victor Valdes             =  +0.21      332  |   -0.03 1727 |   +0.24 1389 |   +2.00 1414 |  Georgia Tech
1526  Jazz Gardner              =  +0.21      152  |   -0.95 2572 |   +1.15  562 |   +6.33 1025 |  Saint Mary's (CA)
1527  Jayden Ndjigue            =  +0.20      132  |   -0.66 2334 |   +0.87  772 |   -1.24 1705 |  Massachusetts
1528  K.J. Windham              =  +0.20      292  |   +0.20 1479 |   +0.00 1661 |   +5.99 1061 |  James Madison
1529  Emmanuel Stephen          =  +0.20      118  |   +0.71  995 |   -0.51 2184 |   +1.85 1430 |  CSUN
1530  Jaylen Harrell            =  +0.20      366  |   +0.86  875 |   -0.65 2340 |   -3.36 1901 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Jackson Hicke             =  +0.20      406  |   -0.27 2000 |   +0.48 1120 |   -0.37 1633 |  Princeton
1532  Antonio Dorn              =  +0.20      116  |   +0.39 1294 |   -0.19 1850 |   +8.85  807 |  Wake Forest
1533  Oliver Junker             =  +0.20      136  |   +0.08 1600 |   +0.11 1532 |   -4.10 1980 |  North Dakota St.
1534  Jasai Miles               =  +0.20      406  |   -0.50 2199 |   +0.70  913 |   +0.57 1554 |  LMU (CA)
1535  Eren Banks                =  +0.20      179  |   +0.36 1323 |   -0.16 1815 |   +0.00 1602 |  App State
1536  Elias Obenyah             =  +0.20      169  |   -0.41 2130 |   +0.61  985 |   +5.44 1115 |  Stanford
1537  Noah Lewis                =  +0.19      195  |   +0.11 1579 |   +0.08 1571 |   +6.67  981 |  Wright St.
1538  Isaiah Wilks              =  +0.19      179  |   -0.20 1925 |   +0.39 1204 |   -8.52 2385 |  Louisiana
1539  Ricky Liburd              =  +0.19      240  |   +0.31 1366 |   -0.13 1787 |   +5.57 1101 |  Michigan
1540  Javon Perry               =  +0.18      120  |   -0.24 1959 |   +0.42 1176 |   +9.35  763 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Elijah Garner             =  +0.18      201  |   +0.78  942 |   -0.59 2270 |   -9.35 2461 |  Idaho St.
1542  Andrew Hilman             =  +0.18      341  |   +0.02 1666 |   +0.17 1472 |   +0.61 1545 |  San Francisco
1543  Bryce Quinet              =  +0.18      402  |   +0.68 1026 |   -0.50 2168 |   -0.15 1612 |  Evansville
1544  Federico Grani            =  +0.18      128  |   -0.13 1861 |   +0.31 1292 |   +8.49  833 |  New Mexico
1545  Reid Ducharme             =  +0.18      397  |   +1.23  617 |   -1.05 2696 |   +3.42 1287 |  Siena
1546  Isaiah Mbeng              =  +0.18      228  |   -0.35 2077 |   +0.53 1057 |   -3.25 1888 |  Elon
1547  Josh Reed                 =  +0.18      359  |   +0.05 1632 |   +0.13 1519 |   +4.37 1204 |  Penn St.
1548  Cameron Elwer             =  +0.17      290  |   +0.84  891 |   -0.67 2362 |   +6.49 1003 |  Furman
1549  Curtis Williams Jr.       =  +0.17      299  |   -0.46 2168 |   +0.63  965 |  +10.17  695 |  High Point
1550  Ethan Taylor              =  +0.17      158  |   +0.83  901 |   -0.65 2341 |  +10.67  655 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Cal Liston                =  +0.16      118  |   +0.36 1322 |   -0.20 1853 |   -0.19 1618 |  VMI
1552  Jaden Tengan              =  +0.16      334  |   +1.62  407 |   -1.46 2957 |   -6.50 2191 |  Long Beach St.
1553  Quentin Duncan            =  +0.16      196  |   -0.59 2271 |   +0.75  865 |   -6.92 2227 |  NJIT
1554  Wyatt DeGraaf             =  +0.16      113  |   +0.05 1633 |   +0.11 1540 |   +0.66 1540 |  Brown
1555  Isaiah Watts              =  +0.16      260  |   -0.11 1825 |   +0.27 1354 |   -3.65 1936 |  UTSA
1556  Ryan Blount               =  +0.16      279  |   -0.05 1767 |   +0.21 1411 |   +0.61 1547 |  Tulane
1557  Dean Shepherd             =  +0.16      149  |   -0.06 1778 |   +0.22 1407 |   +0.83 1527 |  Delaware St.
1558  Daniel Ogunyemi           =  +0.16      268  |   +0.41 1271 |   -0.25 1906 |   -5.15 2067 |  Yale
1559  BB.WASHINGTON             =  +0.16      193  |   +0.02 1662 |   +0.14 1500 |   +2.93 1325 |  FGCU
1560  Martin Minarovjech        =  +0.16      103  |   -0.22 1950 |   +0.38 1215 |   +2.86 1330 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Isaiah Malone             =  +0.15      161  |   +0.64 1067 |   -0.48 2152 |   +3.09 1310 |  UCF
1562  Jaiun Simon               =  +0.15      142  |   -0.11 1837 |   +0.27 1357 |   +7.10  957 |  Dayton
1563  Jason Asemota             =  +0.15      110  |   -0.15 1873 |   +0.30 1309 |   +6.80  974 |  UCF
1564  Marvin McGhee IV          =  +0.15      196  |   +0.72  986 |   -0.57 2245 |   +8.09  858 |  UC Santa Barbara
1565  Evan Ashe                 =  +0.15      187  |   -0.12 1846 |   +0.27 1351 |   -3.18 1880 |  Binghamton
1566  Darius Washington III     =  +0.15      322  |   +0.32 1357 |   -0.17 1827 |   -3.31 1894 |  Coastal Carolina
1567  Belal Sohaib              =  +0.15      100  |   -1.06 2657 |   +1.21  521 |   -1.93 1774 |  SIUE
1568  Elijah Parker             =  +0.15      198  |   +0.09 1595 |   +0.06 1599 |   -5.68 2122 |  Central Conn. St.
1569  Jasiah Jervis             =  +0.14      314  |   -0.54 2232 |   +0.68  928 |  +11.20  605 |  Michigan St.
1570  Heri Bukinga              =  +0.14      126  |   -1.15 2737 |   +1.29  473 |   -7.98 2343 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  RJ.YOUNG                  =  +0.14      122  |   -0.67 2348 |   +0.81  816 |   -3.63 1933 |  Central Ark.
1572  Bradey Henige             =  +0.14      289  |   +0.98  779 |   -0.85 2521 |   +0.06 1593 |  Fresno St.
1573  Josh Irving               =  +0.14      177  |   -0.71 2377 |   +0.85  789 |  +13.77  453 |  Texas A&M
1574  Tyler Lundblade           =  +0.14      226  |   -0.59 2281 |   +0.73  886 |   +8.14  854 |  Tennessee
1575  Douglas Langford          =  +0.13      222  |   +0.18 1498 |   -0.05 1711 |   +5.71 1084 |  Columbia
1576  Tyrin Jones               =  +0.13      357  |   +0.88  860 |   -0.75 2424 |   -1.22 1703 |  UNLV
1577  Obinna Ekezie Jr.         =  +0.13      181  |   -0.16 1889 |   +0.29 1317 |   +4.77 1168 |  Louisville
1578  Brady MacAdams            =  +0.13      108  |   -0.49 2190 |   +0.62  978 |   -1.54 1736 |  Marist
1579  Zion Ibekwe               =  +0.13      104  |   +0.52 1160 |   -0.39 2071 |   -2.72 1845 |  Hampton
1580  Drew Fuquay               =  +0.12      193  |   -1.05 2649 |   +1.17  550 |   -3.14 1879 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Abijah Franklin           =  +0.12      295  |   +0.75  967 |   -0.63 2313 |   +5.92 1064 |  Furman
1582  Elijah Hulsewe            =  +0.12      111  |   +0.42 1264 |   -0.30 1951 |   +5.92 1066 |  UCF
1583  Lamar Washington          =  +0.12      120  |   -1.27 2811 |   +1.39  413 |   +2.05 1405 |  Boise St.
1584  Evan Haywood              =  +0.12      365  |   +0.86  872 |   -0.74 2419 |   +4.97 1153 |  Pepperdine
1585  Diing Maiwen              =  +0.12      165  |   -0.56 2247 |   +0.68  932 |   -8.37 2369 |  FDU
1586  Bryson Wilson             =  +0.12      133  |   -0.40 2122 |   +0.52 1075 |   -4.81 2032 |  Saint Peter's
1587  Josh Ahayere              =  +0.12      337  |   +0.39 1296 |   -0.27 1928 |   -3.19 1881 |  Colgate
1588  TJ Power                  =  +0.12      438  |   +0.08 1607 |   +0.04 1618 |   +2.75 1342 |  Penn
1589  Tristan Thompson          =  +0.12      347  |   -0.62 2300 |   +0.74  878 |   -3.07 1872 |  Coastal Carolina
1590  Chandler Jackson          =  +0.11      318  |   +0.99  775 |   -0.87 2546 |  -11.95 2674 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Phat Phat Brooks          =  +0.11      345  |   +0.80  922 |   -0.69 2382 |   -8.07 2354 |  Central Mich.
1592  MJ Thomas                 =  +0.11      186  |   +0.27 1410 |   -0.17 1821 |   -0.10 1607 |  UNLV
1593  Abdou Toure               =  +0.11      169  |   +0.36 1317 |   -0.26 1911 |  +12.68  520 |  Arkansas
1594  Isaiah Howard             =  +0.10      382  |   -0.00 1691 |   +0.10 1551 |   -4.10 1979 |  Grambling
1595  Luke Jack                 =  +0.10      164  |   -0.49 2191 |   +0.59 1006 |   -6.20 2163 |  Lipscomb
1596  Dominic Pangonis          =  +0.10      185  |   +0.34 1333 |   -0.24 1896 |   +6.24 1035 |  Wright St.
1597  Mohamed Sankhe            =  +0.10      160  |   -0.54 2234 |   +0.64  957 |   -3.00 1868 |  Washington St.
1598  Ashton Simmons            =  +0.10      122  |   +0.77  944 |   -0.68 2367 |   +2.93 1324 |  SFA
1599  Sean Jones                =  +0.10      409  |   +0.28 1404 |   -0.18 1840 |   -1.55 1741 |  Toledo
1600  Terron Garrett            =  +0.10      302  |   +0.39 1292 |   -0.30 1954 |   +4.70 1177 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Ose Okojie                =  +0.09      179  |   -0.52 2220 |   +0.62  977 |   +1.73 1440 |  Howard
1602  Dillon Tingler            =  +0.09      206  |   -0.68 2353 |   +0.77  849 |   -2.13 1799 |  Drexel
1603  Ayden Johnson             =  +0.09      353  |   +0.30 1385 |   -0.21 1858 |   -3.54 1923 |  Merrimack
1604  Drae Vasser               =  +0.09      186  |   +0.45 1231 |   -0.36 2025 |   -2.80 1852 |  Eastern Ky.
1605  Chris Mubiru              =  +0.09      320  |   +1.32  571 |   -1.23 2823 |   +3.83 1256 |  Houston Christian
1606  Darius Bivins             =  +0.09      360  |   +0.42 1256 |   -0.33 1997 |   +5.67 1090 |  Saint Mary's (CA)
1607  Elijah Saunders           =  +0.09      173  |   +0.77  946 |   -0.68 2374 |   +2.52 1366 |  Providence
1608  Tylon Chatman             =  +0.09      242  |   -0.92 2558 |   +1.01  666 |   -5.08 2063 |  UNC Asheville
1609  Carlos Varela             =  +0.09      252  |   -1.30 2836 |   +1.39  412 |   -7.16 2247 |  UMBC
1610  Justin Moore              =  +0.09      322  |   -0.13 1849 |   +0.21 1414 |   -6.76 2214 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Cooper Noard              =  +0.08      363  |   +1.03  746 |   -0.95 2608 |   -1.51 1730 |  Samford
1612  Jacoby Hill               =  +0.08      280  |   -0.42 2135 |   +0.50 1095 |   +4.58 1189 |  Kennesaw St.
1613  Colt Langdon              =  +0.08      149  |   +0.29 1387 |   -0.22 1872 |   +3.24 1301 |  Marshall
1614  Fynn Schott               =  +0.08      158  |   +0.99  772 |   -0.91 2577 |   +0.70 1538 |  Utah
1615  Victory Onuetu            =  +0.08      126  |   -1.51 2955 |   +1.59  304 |   +4.90 1163 |  Wisconsin
1616  Ramel Bethea              =  +0.08       99  |   -0.61 2292 |   +0.69  924 |   -7.71 2314 |  The Citadel
1617  Sammie Yeanay             =  +0.07      272  |   -0.28 2006 |   +0.35 1242 |   +9.77  733 |  California
1618  Austin Williford          =  +0.07      263  |   -1.04 2645 |   +1.12  599 |   +8.67  819 |  Saint Joseph's
1619  Owen Mackay               =  +0.07      358  |   -0.04 1741 |   +0.11 1544 |   -6.59 2200 |  Utah Tech
1620  Aliou Maiga               =  +0.07      122  |   +0.26 1424 |   -0.19 1847 |   +7.48  925 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Rashawn Tibby             =  +0.07      105  |   -0.06 1769 |   +0.13 1517 |   -4.93 2045 |  Central Conn. St.
1622  LaDricus Pittman          =  +0.07      338  |   +0.43 1252 |   -0.37 2036 |   -2.36 1823 |  Drexel
1623  Ruey Ruey                 =  +0.07      301  |   +0.44 1245 |   -0.37 2045 |   -1.94 1776 |  Niagara
1624  Brandon Ivery             =  +0.07      124  |   -0.44 2154 |   +0.50 1087 |   -1.63 1749 |  N.C. A&T
1625  Grant Best                =  +0.06      385  |   -0.11 1839 |   +0.17 1462 |   +1.98 1420 |  Air Force
1626  Dalton Scantlebury        =  +0.06      152  |   +0.03 1656 |   +0.03 1628 |   +2.58 1360 |  Penn
1627  Colton Watson             =  +0.06      118  |   -0.76 2418 |   +0.81  817 |   -4.42 2008 |  Lehigh
1628  Alonzo Dodd               =  +0.05      310  |   +0.85  878 |   -0.80 2476 |   -7.93 2334 |  East Texas A&M
1629  Jake West                 =  +0.05      372  |   +0.82  910 |   -0.76 2446 |   -3.65 1937 |  Northwestern
1630  Spencer Ahrens            =  +0.05      410  |   +1.09  699 |   -1.04 2684 |   +5.51 1108 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Bryce Ruglass Dortch      =  +0.05      152  |   -0.14 1869 |   +0.19 1441 |   +8.32  839 |  Notre Dame
1632  Jacob McFarland           =  +0.05      126  |   +0.03 1654 |   +0.02 1642 |   +2.91 1327 |  Pacific
1633  Abou Magassa              =  +0.05      168  |   +0.85  885 |   -0.80 2475 |   -6.19 2161 |  UNC Asheville
1634  Ryan Burbach              =  +0.05      169  |   -0.31 2027 |   +0.35 1241 |   +1.56 1452 |  Cornell
1635  Nes Emeneke               =  +0.04      173  |   -0.24 1970 |   +0.29 1325 |   +1.98 1419 |  UC Irvine
1636  Connor Teasley            =  +0.04      108  |   -0.14 1864 |   +0.18 1456 |  -12.51 2707 |  Bethune-Cookman
1637  Izaiah Pasha              =  +0.04      241  |   -0.16 1885 |   +0.20 1423 |   +6.13 1044 |  Duquesne
1638  Taye Moore                =  +0.04      205  |   -0.71 2376 |   +0.75  862 |   -7.61 2299 |  Western Ill.
1639  Michelangelo Oberti       =  +0.04      286  |   +1.34  559 |   -1.30 2868 |   +2.98 1320 |  Boston U.
1640  Dwayne Pierce             =  +0.04      351  |   +0.47 1203 |   -0.43 2114 |   -5.16 2069 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Adrame Diongue            =  +0.04      143  |   -1.04 2644 |   +1.08  623 |   -5.35 2087 |  New Mexico St.
1642  Tyler Behrend             =  +0.03      195  |   +0.16 1527 |   -0.12 1784 |   +8.50  831 |  Grand Canyon
1643  Jeremy Lorenz             =  +0.03      384  |   +0.58 1105 |   -0.55 2226 |   +2.34 1383 |  St. Thomas (MN)
1644  Aiden Derkack             =  +0.03      398  |   -0.53 2221 |   +0.56 1035 |   +4.58 1190 |  Dayton
1645  Michael Madueme           =  +0.03      174  |   -1.47 2933 |   +1.50  354 |   +4.17 1226 |  Columbia
1646  Trap Johnson              =  +0.03      293  |   -0.60 2287 |   +0.63  969 |   -1.55 1738 |  VMI
1647  Danny Delgardo III        =  +0.03      322  |   +0.07 1610 |   -0.05 1710 |   -1.63 1748 |  N.C. A&T
1648  Jordan Ellerbee           =  +0.03      230  |   -0.38 2097 |   +0.40 1195 |   +5.76 1078 |  Butler
1649  Parker Seithel            =  +0.02      171  |   +0.13 1556 |   -0.11 1777 |   -7.02 2234 |  Lindenwood
1650  Mike Price                =  +0.02      317  |   +0.44 1243 |   -0.42 2101 |  -11.11 2609 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Aidan Rice                =  +0.02      284  |   +0.24 1450 |   -0.22 1880 |   -5.53 2104 |  UC Riverside
1652  Dallas Washington         =  +0.02      208  |   -0.27 1994 |   +0.28 1331 |   -6.27 2171 |  UC Riverside
1653  Anthony Smith lll         =  +0.02      334  |   +2.54  125 |   -2.52 3229 |   -7.23 2256 |  Winthrop
1654  AJ Abrams                 =  +0.01      266  |   -0.67 2346 |   +0.69  922 |  -20.47 3084 |  Mississippi Val.
1655  Lucas Lueth               =  +0.01      365  |   +0.50 1176 |   -0.49 2159 |   +2.23 1388 |  Penn
1656  Ty'Reek Coleman           =  +0.01      183  |   +0.09 1594 |   -0.08 1743 |  +10.70  653 |  Iowa
1657  Carter Bjerke             =  +0.01      388  |   +0.33 1344 |   -0.33 1989 |   +2.82 1334 |  St. Thomas (MN)
1658  Eternity Eguagie          =  +0.00      257  |   +1.00  770 |   -0.99 2644 |   +2.41 1376 |  Rice
1659  Kareem Thomas             =  +0.00      129  |   -1.50 2950 |   +1.50  363 |   +9.93  719 |  Seton Hall
1660  Isaac Dye                 =  -0.00      298  |   +1.23  618 |   -1.23 2825 |   -2.26 1813 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Madison Durr              =  -0.00      314  |   -0.52 2219 |   +0.52 1074 |   -9.80 2504 |  Monmouth
1662  Shaun Wysocki             =  -0.01      422  |   +0.83  895 |   -0.84 2514 |   -4.15 1985 |  Denver
1663  Ethan Simmon              =  -0.01      229  |   -1.02 2633 |   +1.02  661 |   +4.90 1164 |  Stony Brook
1664  Evan Mahaffey             =  -0.01      271  |   -0.49 2189 |   +0.48 1114 |   +6.51 1001 |  Akron
1665  Alon Michaeli             =  -0.01      146  |   -0.54 2228 |   +0.53 1061 |   +5.70 1085 |  Saint Louis
1666  McCaden Adams             =  -0.01      353  |   +0.98  784 |   -0.99 2639 |   -5.91 2137 |  Long Beach St.
1667  Christian Green           =  -0.01      233  |   -0.55 2239 |   +0.53 1055 |   +0.32 1576 |  SFA
1668  Isaiah Williams           =  -0.01      163  |   +0.04 1642 |   -0.05 1716 |   +4.33 1209 |  Wright St.
1669  Trent Middleton Jr.       =  -0.01      216  |   -0.03 1724 |   +0.01 1645 |   -5.40 2093 |  Louisiana
1670  Paul Jones III            =  -0.02      272  |   -0.38 2103 |   +0.37 1226 |   +4.93 1161 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Ethan Croley              =  -0.02      292  |   +0.90  848 |   -0.92 2580 |   -3.70 1944 |  Jacksonville St.
1672  Jotham Nweke              =  -0.02      138  |   +0.06 1625 |   -0.08 1742 |   +4.24 1217 |  Old Dominion
1673  Zack Davidson             =  -0.02      234  |   -0.00 1689 |   -0.02 1681 |   +4.13 1229 |  Hawaii
1674  JoJo Wallace              =  -0.02      219  |   +0.25 1441 |   -0.27 1921 |   -2.66 1840 |  Sacred Heart
1675  RJ Greer                  =  -0.02      153  |   +0.76  962 |   -0.78 2458 |   -3.50 1919 |  UNC Greensboro
1676  Kayden Allen              =  -0.02      167  |   +0.33 1351 |   -0.35 2014 |   +1.57 1450 |  Georgia Tech
1677  RJ Smith                  =  -0.02      235  |   -1.15 2736 |   +1.12  586 |   +8.03  869 |  UC Santa Barbara
1678  Liam McChesney            =  -0.02      242  |   +0.66 1044 |   -0.69 2381 |   -3.46 1916 |  Manhattan
1679  Tristan Hankins           =  -0.02      365  |   +0.53 1148 |   -0.56 2232 |   -3.86 1957 |  UT Arlington
1680  Zsombor Maronka           =  -0.02      120  |   +0.99  771 |   -1.02 2666 |  +11.00  623 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Jean Lafleur              =  -0.03      110  |   -0.40 2123 |   +0.37 1218 |  -17.81 2997 |  ULM
1682  Alexander Leeth           =  -0.03      180  |   -0.59 2275 |   +0.56 1031 |   +0.97 1510 |  Rice
1683  Justin Bolis              =  -0.03      277  |   +0.16 1519 |   -0.19 1848 |   -8.05 2351 |  Omaha
1684  Kyle Waltz                =  -0.03      224  |   +0.03 1651 |   -0.06 1726 |   +3.87 1253 |  Miami (OH)
1685  Gasper Skorjanc           =  -0.03      247  |   -1.68 3023 |   +1.65  267 |   -8.87 2419 |  East Texas A&M
1686  Dayton Forsythe           =  -0.03      165  |   +0.31 1368 |   -0.34 2009 |   +6.54  996 |  Oklahoma
1687  Jefferson McLamb          =  -0.03      236  |   -0.19 1916 |   +0.16 1482 |   -4.42 2010 |  Charleston So.
1688  BJ Omot                   =  -0.03      180  |   -0.33 2052 |   +0.30 1313 |   -3.80 1952 |  CSUN
1689  Brycen Blaine             =  -0.03      390  |   -0.80 2450 |   +0.77  854 |   -0.41 1640 |  East Carolina
1690  Aleix Sempere             =  -0.03      244  |   +0.25 1436 |   -0.29 1944 |   -8.87 2418 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Ryan Zan                  =  -0.04      391  |   -0.19 1915 |   +0.15 1485 |   -2.15 1800 |  New Hampshire
1692  Ryan Hunt                 =  -0.04      137  |   +0.35 1324 |   -0.39 2069 |  +10.25  685 |  TCU
1693  Matt Mayock               =  -0.04      343  |   +0.76  959 |   -0.80 2470 |   -1.40 1714 |  American
1694  Luka Skoric               =  -0.04      171  |   -0.83 2483 |   +0.79  832 |   +7.70  903 |  San Diego St.
1695  Jaren Curtis              =  -0.04      142  |   +0.65 1054 |   -0.69 2389 |  -10.55 2562 |  Wagner
1696  Landon Williams           =  -0.04      243  |   +0.55 1141 |   -0.59 2266 |   -1.75 1759 |  Dartmouth
1697  Jason Singleton           =  -0.04      261  |   -0.11 1827 |   +0.07 1592 |   -7.71 2312 |  Harvard
1698  Bryson Cokley             =  -0.04      298  |   +1.00  767 |   -1.04 2685 |   -4.29 1996 |  Elon
1699  Louis OKeefe              =  -0.04      171  |   -0.93 2562 |   +0.89  764 |   -0.26 1625 |  Princeton
1700  Tan Yildizoglu            =  -0.04      303  |   -0.57 2257 |   +0.53 1062 |   +3.30 1297 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  David Thomas              =  -0.04      414  |   +0.78  941 |   -0.82 2496 |   +0.18 1585 |  Georgia St.
1702  Courtland Muldrew         =  -0.04      114  |   -0.31 2029 |   +0.27 1358 |  +10.09  704 |  Georgia Tech
1703  Fabian Flores             =  -0.04      208  |   -1.04 2639 |   +1.00  679 |   +8.24  844 |  DePaul
1704  Krisnan-Cole Ioane        =  -0.04      248  |   -0.59 2280 |   +0.55 1045 |  -11.11 2610 |  UIW
1705  Justin Johnson            =  -0.05      293  |   -0.89 2534 |   +0.85  792 |  -10.52 2557 |  LIU
1706  Beckett Currie            =  -0.05      368  |   +0.37 1314 |   -0.42 2096 |   -4.89 2040 |  Lafayette
1707  Cole Crissman             =  -0.05      105  |   -0.63 2304 |   +0.58 1013 |   -3.02 1870 |  Ga. Southern
1708  Ethan Lin                 =  -0.05      211  |   +1.24  614 |   -1.29 2861 |   +2.06 1403 |  Penn
1709  AJ Rodriguez              =  -0.05      191  |   -0.75 2416 |   +0.70  909 |  -14.22 2822 |  Wagner
1710  Emondrek Erkins-Ford      =  -0.05      215  |   -0.16 1882 |   +0.11 1545 |   +1.22 1476 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Oliver Kullamäe           =  -0.05      186  |   +0.18 1506 |   -0.23 1888 |   +4.69 1178 |  San Jose St.
1712  Frederik Jellum           =  -0.06      104  |   +0.76  953 |   -0.82 2497 |   +4.67 1181 |  Duquesne
1713  Baboucarr Njie            =  -0.06      167  |   +0.11 1576 |   -0.17 1824 |   +1.11 1487 |  Temple
1714  Ayuba Bryant Jr.          =  -0.06      331  |   -0.66 2333 |   +0.61  990 |   -4.55 2020 |  North Florida
1715  Alex Atkinson             =  -0.06      165  |   -1.59 2989 |   +1.54  337 |   +2.16 1393 |  Towson
1716  Malik Ferguson            =  -0.06      221  |   -0.52 2215 |   +0.46 1141 |  -18.12 3012 |  Southern U.
1717  Trevor Polite             =  -0.06      147  |   +1.78  337 |   -1.84 3108 |   -2.20 1805 |  NIU
1718  Peyton Smith              =  -0.06      261  |   -0.34 2063 |   +0.28 1338 |   +0.47 1566 |  Fairfield
1719  Linus Holmstrom           =  -0.06      281  |   +0.08 1608 |   -0.14 1795 |   -4.95 2049 |  Youngstown St.
1720  Isak Homelius             =  -0.06      217  |   +0.53 1154 |   -0.59 2267 |   -7.70 2310 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Krystian Lewis            =  -0.06      459  |   +0.21 1472 |   -0.27 1924 |   +1.25 1473 |  Tulane
1722  Marcis Ponder             =  -0.06      277  |   +0.16 1522 |   -0.23 1883 |   +7.99  873 |  Florida St.
1723  Felipe Minzer             =  -0.06      283  |   -1.26 2806 |   +1.20  532 |   -7.22 2255 |  Austin Peay
1724  Peyton White              =  -0.07      247  |   +0.22 1466 |   -0.28 1942 |   +6.48 1006 |  Nevada
1725  Kaleb Popotte             =  -0.07      127  |   -1.17 2753 |   +1.11  606 |  -13.94 2799 |  Chicago St.
1726  Mason Lee                 =  -0.07      304  |   +0.32 1361 |   -0.39 2067 |   -1.46 1719 |  North Florida
1727  Chris Uwayo Jr            =  -0.07      175  |   -0.81 2459 |   +0.74  881 |   -1.14 1700 |  UTRGV
1728  Diego Garavaglia          =  -0.07      108  |   +0.86  871 |   -0.93 2596 |   +9.97  712 |  Rutgers
1729  Jacob Zhu                 =  -0.07      215  |   +0.48 1192 |   -0.55 2231 |   -6.15 2155 |  Western Caro.
1730  Cameron Jackson           =  -0.07      221  |   +0.46 1209 |   -0.54 2214 |   -4.35 1999 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Jase Butler               =  -0.08      445  |   +1.59  422 |   -1.67 3053 |   +0.98 1507 |  Colorado St.
1732  Armandas Bancevicius      =  -0.08      158  |   +0.28 1405 |   -0.35 2020 |   -1.80 1761 |  UT Martin
1733  Bryson Bahl               =  -0.08      101  |   -0.09 1808 |   +0.01 1647 |   +0.27 1579 |  Drake
1734  Wei Lin                   =  -0.08      198  |   -0.26 1982 |   +0.18 1455 |   +5.06 1143 |  Oregon
1735  Lucas Toukam              =  -0.09      310  |   +0.27 1413 |   -0.35 2018 |  -10.96 2603 |  Northern Ariz.
1736  Gavin Ripp                =  -0.09      353  |   -0.43 2145 |   +0.35 1252 |   +3.49 1282 |  Pacific
1737  Liam Koelsch              =  -0.09      157  |   +0.59 1102 |   -0.67 2364 |   -3.90 1961 |  Northeastern
1738  Keshawn Fisher            =  -0.09      389  |   +1.90  299 |   -1.99 3152 |   -8.74 2408 |  Winthrop
1739  Eian Elmer                =  -0.09      235  |   -0.32 2041 |   +0.23 1401 |   +4.76 1169 |  Wisconsin
1740  Victor Yimga Moukouri     =  -0.09      154  |   +0.40 1285 |   -0.49 2163 |   -3.08 1874 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Chad Moodie               =  -0.09      283  |   -0.26 1985 |   +0.17 1470 |   -0.84 1669 |  App State
1742  Caleb McAbee              =  -0.09      115  |   -0.29 2014 |   +0.19 1440 |   -4.92 2042 |  Campbell
1743  Trevor Roe                =  -0.10      409  |   -0.13 1860 |   +0.03 1623 |   -8.61 2396 |  Le Moyne
1744  Ogbe Uagboe               =  -0.10      192  |   -0.58 2268 |   +0.48 1112 |   -9.52 2478 |  Cleveland St.
1745  A'lahn Sumler             =  -0.10      374  |   +0.29 1396 |   -0.39 2063 |  +10.06  705 |  Pittsburgh
1746  Dellquan Warren           =  -0.10      300  |   +0.16 1530 |   -0.26 1914 |   +4.59 1188 |  McNeese
1747  Seth Joba                 =  -0.10      238  |   +1.51  463 |   -1.61 3028 |   -3.44 1911 |  Idaho
1748  DANIEL.JAMES              =  -0.10      180  |   -0.66 2332 |   +0.56 1034 |   -4.67 2024 |  Central Conn. St.
1749  Howie Keene               =  -0.11      214  |   -0.28 2009 |   +0.17 1463 |   -2.08 1794 |  Montana St.
1750  KK Robinson               =  -0.11      132  |   -0.22 1949 |   +0.11 1541 |   -7.28 2262 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Jackson Cooper            =  -0.11      342  |   +0.16 1523 |   -0.27 1931 |   -6.55 2195 |  Indiana St.
1752  Sawyer Dotson             =  -0.12      192  |   -0.04 1746 |   -0.08 1744 |   -7.74 2316 |  Lipscomb
1753  Max Garcia-Plata          =  -0.12      138  |   -0.26 1983 |   +0.14 1493 |  -11.35 2627 |  UIW
1754  Jacob Hogarth             =  -0.12      180  |   -0.03 1720 |   -0.09 1762 |   +4.10 1232 |  James Madison
1755  Tyler McKinley            =  -0.12      158  |   -0.28 2011 |   +0.16 1477 |   +5.67 1089 |  Charlotte
1756  Ty Robinson               =  -0.12      281  |   +0.49 1184 |   -0.61 2296 |   -4.86 2037 |  Central Ark.
1757  CJ Geathers               =  -0.12      187  |   +1.82  324 |   -1.94 3141 |   +6.02 1059 |  Arkansas St.
1758  Amire Robinson            =  -0.12      105  |   -0.07 1785 |   -0.05 1718 |   -7.18 2249 |  Oral Roberts
1759  Blake Forrest             =  -0.12      293  |   -0.55 2240 |   +0.42 1175 |   -3.77 1951 |  Colgate
1760  Bowyn Beatty              =  -0.13      135  |   +0.67 1030 |   -0.80 2473 |   -6.68 2206 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Kenyon DeMuynck           =  -0.13      264  |   +0.29 1393 |   -0.41 2091 |  -10.28 2546 |  Idaho St.
1762  Desmond Kent Jr.          =  -0.13      190  |   +0.21 1475 |   -0.33 1994 |   -5.97 2140 |  A&M-Corpus Christi
1763  Sayon Keita               =  -0.13      271  |   -0.11 1826 |   -0.02 1683 |   +1.69 1443 |  North Carolina
1764  Samuel Mbingazo           =  -0.13      132  |   -0.06 1768 |   -0.07 1738 |  -12.76 2723 |  Jacksonville
1765  Takai Simpkins            =  -0.13      383  |   +1.67  380 |   -1.81 3095 |   -7.44 2280 |  Lipscomb
1766  Melian Martinez           =  -0.13      148  |   -0.53 2225 |   +0.40 1196 |  -11.62 2647 |  Bethune-Cookman
1767  David Gomez               =  -0.13      108  |   +0.18 1504 |   -0.31 1970 |   +6.16 1042 |  Colorado
1768  Josh Hayes                =  -0.14      212  |   -1.30 2834 |   +1.16  557 |   -2.85 1861 |  Tarleton St.
1769  Mitchell Taylor           =  -0.14      254  |   -1.00 2606 |   +0.86  783 |   -6.14 2153 |  South Carolina St.
1770  Josiah Parker             =  -0.14      280  |   +0.84  888 |   -0.98 2633 |   +4.41 1202 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Sheridan Sharp            =  -0.14      272  |   -0.65 2319 |   +0.51 1079 |  -10.13 2534 |  Nicholls
1772  Declan Wucherpfennig      =  -0.14      316  |   -1.34 2851 |   +1.20  534 |   +3.02 1314 |  Fairfield
1773  Erwann Bussing            =  -0.14      158  |   -0.49 2195 |   +0.35 1247 |   -5.35 2086 |  UAlbany
1774  Caleb Jones               =  -0.15      448  |   +1.62  410 |   -1.77 3080 |   -4.47 2012 |  Queens (NC)
1775  Justin McBride            =  -0.15      113  |   +0.37 1312 |   -0.52 2194 |   +5.55 1102 |  Kentucky
1776  Quinton Perkins II        =  -0.15      394  |   -0.01 1699 |   -0.14 1798 |   -7.92 2333 |  Mercer
1777  Amari McCottry            =  -0.15      337  |   -0.83 2477 |   +0.68  931 |   +6.87  969 |  Saint Louis
1778  Sam Walters               =  -0.15      222  |   +0.48 1200 |   -0.63 2310 |   -4.97 2052 |  Troy
1779  Ryan Kalambay             =  -0.15      160  |   -1.39 2890 |   +1.23  507 |   +4.98 1150 |  St. Bonaventure
1780  Jovani Ruff               =  -0.15      164  |   -1.52 2958 |   +1.37  428 |   +5.84 1072 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Youssouf Traore           =  -0.15      205  |   +1.03  741 |   -1.19 2786 |   +4.93 1159 |  UTEP
1782  Keyshawn Mitchell         =  -0.15      336  |   -0.15 1876 |   -0.00 1669 |   -2.50 1831 |  Iona
1783  Max Alexander             =  -0.16      337  |   +0.93  831 |   -1.09 2721 |   +2.88 1328 |  Houston Christian
1784  Nikola Janicic            =  -0.16      197  |   -1.05 2654 |   +0.90  756 |   +0.02 1599 |  UT Martin
1785  Jack Payne                =  -0.16      345  |   -0.01 1701 |   -0.15 1807 |   -6.17 2157 |  Long Beach St.
1786  Jordan Stiemke            =  -0.16      379  |   +0.49 1185 |   -0.65 2337 |   -4.10 1981 |  Jacksonville St.
1787  Lincoln Goodwin           =  -0.17      377  |   +1.62  404 |   -1.79 3089 |   +3.40 1289 |  Kansas City
1788  Kaden Cooper              =  -0.17      212  |   -0.29 2019 |   +0.13 1520 |   +0.74 1536 |  East Carolina
1789  Quentin Heady             =  -0.17      132  |   +1.30  584 |   -1.47 2961 |   -9.87 2509 |  Bethune-Cookman
1790  Sentinel Moore            =  -0.17      234  |   -0.53 2224 |   +0.36 1236 |   -3.76 1949 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Kelvin Amoako             =  -0.18      246  |   -0.12 1848 |   -0.05 1712 |   -5.72 2128 |  Youngstown St.
1792  Colby Duggan              =  -0.18      268  |   -0.70 2366 |   +0.52 1066 |   +8.96  793 |  Boston College
1793  Cade Kelderman            =  -0.18      420  |   +0.45 1223 |   -0.63 2314 |   -1.68 1754 |  South Dakota
1794  Marcus Whitlock           =  -0.18      245  |   +0.75  971 |   -0.92 2583 |   -2.50 1832 |  Middle Tenn.
1795  Donavin Young             =  -0.18      110  |   -0.17 1893 |   -0.01 1675 |   +3.35 1294 |  Stanford
1796  Jake Davis                =  -0.18      169  |   -1.05 2651 |   +0.87  771 |   -7.77 2319 |  Cal Poly
1797  Joshua Osayanrhion        =  -0.18      177  |   -0.24 1968 |   +0.06 1596 |   -4.40 2006 |  Queens (NC)
1798  Chase Cormier             =  -0.18      251  |   -0.41 2131 |   +0.23 1397 |   -9.11 2432 |  The Citadel
1799  Peter Kramer              =  -0.18      138  |   +0.35 1329 |   -0.54 2209 |   -3.66 1938 |  Lehigh
1800  Cam Thrower               =  -0.19      180  |   -0.21 1940 |   +0.02 1637 |   -4.97 2053 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Bailey Nunn               =  -0.19      238  |   -0.30 2025 |   +0.11 1538 |   +1.25 1472 |  Cal St. Fullerton
1802  Noah Cleveland            =  -0.19      244  |   -1.27 2809 |   +1.08  627 |   -0.10 1609 |  Illinois St.
1803  Quinn Costello            =  -0.19      283  |   +1.01  758 |   -1.21 2807 |   +4.69 1179 |  Michigan
1804  Mikah Ballew              =  -0.20      302  |   +0.18 1499 |   -0.38 2056 |   -1.56 1742 |  CSUN
1805  Zion Sensley              =  -0.20      438  |   +0.15 1538 |   -0.35 2015 |   -0.26 1624 |  LMU (CA)
1806  Jaidyn Coon               =  -0.20      118  |   -0.17 1892 |   -0.03 1693 |  +10.79  642 |  Iowa
1807  Boden Williams            =  -0.20      352  |   +0.48 1191 |   -0.68 2376 |   -5.68 2123 |  Oral Roberts
1808  Ousmane Ndour             =  -0.20      216  |   -0.34 2061 |   +0.14 1498 |   -0.16 1616 |  North Texas
1809  Brock McClure             =  -0.20      118  |   +0.50 1179 |   -0.70 2394 |   +2.99 1319 |  Southern Ill.
1810  Markus Maxwell-Grimes     =  -0.20      117  |   +0.44 1248 |   -0.64 2325 |  -10.66 2575 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Amir Lindsey              =  -0.20      314  |   -0.14 1865 |   -0.07 1735 |   +6.11 1050 |  Fordham
1812  Ethan Potter              =  -0.21      359  |   +0.07 1613 |   -0.28 1935 |   -7.63 2301 |  Utah Tech
1813  Rodrigo Farias            =  -0.21      128  |   -0.24 1963 |   +0.03 1627 |   -6.92 2228 |  West Florida
1814  Luca Soroa Schaller       =  -0.21      418  |   +0.00 1684 |   -0.21 1869 |   -9.08 2430 |  Bucknell
1815  Gus Etchison              =  -0.21      294  |   +0.52 1163 |   -0.73 2409 |   -1.14 1699 |  IU Indy
1816  Alex Charlotin            =  -0.22      100  |   -0.51 2208 |   +0.30 1308 |   -1.99 1786 |  Marshall
1817  Bryson Wheatfall          =  -0.22      134  |   -0.74 2394 |   +0.52 1069 |   -5.65 2118 |  A&M-Corpus Christi
1818  Samuel Obenjo             =  -0.22      275  |   -0.34 2057 |   +0.12 1525 |  -11.39 2631 |  Robert Morris
1819  Myles Mayfield            =  -0.22      387  |   -0.24 1964 |   +0.02 1644 |   -7.54 2293 |  UNC Asheville
1820  Trey Campbell             =  -0.22      444  |   -0.02 1718 |   -0.20 1854 |   +1.51 1456 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Marcus McDonald           =  -0.22      188  |   -0.07 1789 |   -0.15 1806 |  -10.67 2576 |  LSU New Orleans
1822  Myles Blackley            =  -0.22      281  |   -0.36 2083 |   +0.14 1501 |   -3.57 1924 |  New Hampshire
1823  Jacob Beccles             =  -0.22      239  |   -0.81 2460 |   +0.58 1010 |   +2.68 1348 |  Cornell
1824  Dezdrick Lindsay          =  -0.22      175  |   +0.64 1064 |   -0.86 2537 |   -2.36 1824 |  Kansas St.
1825  Ali Assran                =  -0.22      179  |   -0.52 2210 |   +0.29 1320 |   -8.10 2355 |  Cal Poly
1826  Damarion Vann-Kelly       =  -0.23      105  |   +0.79  928 |   -1.01 2663 |   +3.24 1302 |  Pacific
1827  Pharrel Payne             =  -0.23      357  |   +0.28 1398 |   -0.51 2185 |   +2.78 1338 |  Maryland
1828  Nehemiah Lawrence         =  -0.23      107  |   -0.86 2506 |   +0.63  963 |  -12.76 2722 |  Hampton
1829  Cam'Ron Fletcher          =  -0.23      272  |   -0.35 2073 |   +0.12 1527 |  +11.00  620 |  High Point
1830  Dace Pleasant             =  -0.23      225  |   -1.56 2973 |   +1.32  453 |   -9.04 2428 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Jalen Langsy              =  -0.23      369  |   +0.52 1161 |   -0.75 2432 |   -3.61 1928 |  South Alabama
1832  Tolu Samuels              =  -0.23      116  |   +0.19 1483 |   -0.43 2110 |   +2.03 1410 |  NIU
1833  Edwin Daniel              =  -0.24      120  |   -1.28 2819 |   +1.05  637 |   +1.33 1467 |  SFA
1834  Karter Knox               =  -0.24      346  |   -0.17 1896 |   -0.07 1734 |   +1.96 1423 |  Louisville
1835  Chase Martin              =  -0.24      237  |   -0.21 1938 |   -0.03 1694 |   -4.19 1988 |  Oral Roberts
1836  RChaun King               =  -0.24      206  |   +0.77  949 |   -1.01 2659 |  -19.58 3060 |  Southern U.
1837  Makuei Riek               =  -0.24      319  |   -1.02 2625 |   +0.77  847 |   +0.03 1598 |  Evansville
1838  Sasha Savkov              =  -0.24      354  |   -0.35 2074 |   +0.11 1537 |   +0.60 1551 |  UT Martin
1839  Trevor Manhertz           =  -0.24      162  |   +0.52 1156 |   -0.77 2451 |  +12.93  503 |  Indiana
1840  Sami Pissis               =  -0.25      259  |   +0.55 1134 |   -0.80 2474 |   -6.40 2183 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Manasseh Stackhouse       =  -0.25      247  |   -0.16 1881 |   -0.09 1755 |   +0.31 1578 |  IU Indy
1842  Mikhail Dulkay            =  -0.25      215  |   -1.41 2902 |   +1.16  559 |   -7.13 2244 |  Louisiana
1843  Maf Ndiaye                =  -0.25      101  |   -0.52 2213 |   +0.27 1356 |   -5.99 2141 |  North Ala.
1844  Samuel Nosakhare          =  -0.25      271  |   +0.08 1609 |   -0.33 1991 |  -12.81 2727 |  Gardner-Webb
1845  Junjie Wang               =  -0.25      306  |   -0.99 2599 |   +0.73  882 |   -0.07 1604 |  Massachusetts
1846  Semetri (TT) Carr         =  -0.25      263  |   +0.30 1382 |   -0.55 2230 |   +7.65  913 |  California
1847  Patrick Tivnan Jr.        =  -0.26      170  |   +0.04 1646 |   -0.30 1952 |   +1.97 1422 |  Dartmouth
1848  Ahmad Henderson II        =  -0.26      240  |   -1.66 3015 |   +1.40  406 |   +5.36 1120 |  UIC
1849  Spence Wewe               =  -0.26      138  |   -0.11 1830 |   -0.15 1810 |  -10.25 2541 |  Hofstra
1850  Colin Hardrick            =  -0.26      232  |   +0.78  938 |   -1.04 2681 |   -1.03 1691 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Mantas Kocanas            =  -0.26      104  |   +0.10 1583 |   -0.37 2038 |   +4.24 1216 |  California
1852  Trey Beamer               =  -0.26      364  |   -0.27 1991 |   +0.00 1660 |   +0.66 1541 |  FIU
1853  Owen Kelly                =  -0.27      344  |   -0.19 1912 |   -0.08 1749 |   -5.49 2100 |  Lafayette
1854  Charlie Dimmock           =  -0.27      114  |   -0.15 1875 |   -0.12 1782 |   -6.96 2231 |  Denver
1855  Josiah Johnson            =  -0.27      226  |   -1.05 2647 |   +0.78  845 |   +1.06 1495 |  UC Irvine
1856  Amael L'Etang             =  -0.27      337  |   -0.76 2424 |   +0.49 1106 |   +3.77 1260 |  Dayton
1857  Kedrick Curtis            =  -0.28      385  |   +1.00  769 |   -1.27 2853 |   -5.84 2133 |  Sacred Heart
1858  Jayshayne Woodard         =  -0.28      137  |   -0.01 1695 |   -0.27 1926 |   -2.45 1825 |  East Carolina
1859  Greg Jones                =  -0.28      240  |   +0.56 1129 |   -0.83 2506 |   -2.74 1846 |  American
1860  Hassan Washington         =  -0.28      198  |   -0.47 2176 |   +0.19 1442 |   -4.80 2031 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Malik Messina-Moore       =  -0.28      332  |   +0.55 1136 |   -0.83 2503 |   +0.43 1568 |  Illinois St.
1862  Jay Tyler                 =  -0.28      225  |   -0.02 1717 |   -0.26 1912 |   +0.54 1558 |  Louisiana Tech
1863  Jacobe Whitted            =  -0.28      201  |   +0.47 1202 |   -0.75 2438 |   -6.47 2186 |  North Ala.
1864  Tanner Hayhurst           =  -0.28      285  |   -1.09 2681 |   +0.80  829 |   +0.84 1522 |  Western Mich.
1865  Josh Lowe                 =  -0.29      266  |   +0.56 1126 |   -0.85 2525 |   -7.35 2272 |  Eastern Ky.
1866  Cole McCormick            =  -0.29      241  |   +1.03  740 |   -1.32 2883 |   -5.46 2095 |  Central Ark.
1867  Alessandro Perotti        =  -0.29      208  |   -0.78 2434 |   +0.49 1103 |   -8.68 2404 |  USC Upstate
1868  Fallou Diagne             =  -0.29      119  |   -0.07 1787 |   -0.22 1876 |   -8.31 2363 |  Southern Miss.
1869  Seven Spurlock            =  -0.29      154  |   +0.35 1328 |   -0.64 2328 |   +0.61 1546 |  Oregon
1870  Aleksander Pachucki       =  -0.29      433  |   +0.06 1629 |   -0.35 2012 |   -9.43 2470 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Ilia Ermakov              =  -0.29      359  |   +0.29 1394 |   -0.58 2256 |   +6.52 1000 |  St. Bonaventure
1872  Edward Onyia              =  -0.29      223  |   -1.01 2623 |   +0.72  894 |   -7.65 2304 |  Marist
1873  Jordan Pyke               =  -0.30      336  |   +0.46 1220 |   -0.75 2433 |   +6.67  982 |  Arkansas St.
1874  Assane Diop               =  -0.30      387  |   +0.59 1099 |   -0.89 2559 |   +2.41 1377 |  Kansas City
1875  Benjamin Thornbrue        =  -0.30      236  |   -0.38 2102 |   +0.08 1576 |   -4.74 2026 |  Bradley
1876  Mynor Strong              =  -0.30      417  |   -0.35 2065 |   +0.05 1608 |   -1.97 1783 |  Toledo
1877  Elijah Brooks             =  -0.30      224  |   -0.42 2136 |   +0.11 1531 |   -1.89 1769 |  FGCU
1878  Gioacchino Panzini        =  -0.30      133  |   -0.68 2355 |   +0.38 1209 |   +0.90 1517 |  Cornell
1879  Almar Atlason             =  -0.30      308  |   +0.72  987 |   -1.02 2668 |   +3.86 1254 |  Miami (OH)
1880  Deke Cooper Jr            =  -0.31      184  |   +0.22 1459 |   -0.53 2205 |   -1.94 1777 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Mert Kocagozoglu          =  -0.31      134  |   +0.81  913 |   -1.12 2740 |   -7.98 2342 |  Bucknell
1882  Tyrone Riley IV           =  -0.31      102  |   +1.13  679 |   -1.44 2943 |  +12.93  504 |  Oregon
1883  Chace Watley              =  -0.31      386  |   +0.44 1238 |   -0.75 2429 |   -5.86 2135 |  Wofford
1884  Timo George               =  -0.31      276  |   -0.37 2091 |   +0.06 1597 |   -5.67 2121 |  Portland
1885  B.B. Knight               =  -0.31      116  |   -1.04 2641 |   +0.73  888 |   -3.45 1913 |  UTRGV
1886  Khalon Hudson             =  -0.31      152  |   -0.13 1863 |   -0.18 1841 |   -7.71 2313 |  Presbyterian
1887  MJ Russell                =  -0.31      259  |   +0.11 1574 |   -0.43 2111 |   -0.38 1634 |  SFA
1888  Caleb Walker              =  -0.32      421  |   +0.61 1080 |   -0.93 2591 |   +1.17 1480 |  Air Force
1889  Demetrius Lilley          =  -0.32      311  |   +0.05 1637 |   -0.36 2031 |   -2.80 1854 |  Binghamton
1890  CJ Happy                  =  -0.32      134  |   -0.87 2519 |   +0.55 1040 |   -1.51 1726 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Quinn Gibson              =  -0.32      233  |   +0.87  861 |   -1.19 2791 |   +0.65 1542 |  Cornell
1892  Andrej Shoshkikj          =  -0.32      232  |   +0.59 1098 |   -0.91 2570 |   +4.57 1192 |  South Fla.
1893  Collin O'Connor           =  -0.32      123  |   -0.15 1871 |   -0.18 1835 |   +1.70 1442 |  Stony Brook
1894  Dylan Benner              =  -0.32      192  |   -0.14 1866 |   -0.18 1844 |   -5.48 2097 |  Army West Point
1895  Preston Vandermyde        =  -0.33      170  |   +0.40 1286 |   -0.73 2404 |  -10.54 2560 |  Utah Tech
1896  Marshal Destremau         =  -0.33      115  |   -0.67 2344 |   +0.34 1264 |  -11.49 2637 |  West Ga.
1897  Malik Abdullahi           =  -0.33      238  |   -0.31 2028 |   -0.03 1688 |   -1.53 1734 |  Princeton
1898  Jaden Johnson             =  -0.34      279  |   +0.98  780 |   -1.32 2882 |   -4.78 2028 |  La Salle
1899  KC Ugwuakazi              =  -0.34      266  |   -1.30 2835 |   +0.96  708 |  -10.68 2580 |  Robert Morris
1900  Treyvon Maddox            =  -0.34      150  |   -0.44 2150 |   +0.09 1565 |   +3.88 1251 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Eli Greenberg             =  -0.35      246  |   -1.20 2771 |   +0.86  780 |  -10.36 2551 |  Stonehill
1902  Esyah Pippa-White         =  -0.35      101  |   +0.86  869 |   -1.21 2810 |   +3.92 1246 |  Houston Christian
1903  Sash Gavalyugov           =  -0.35      229  |   +0.35 1330 |   -0.69 2390 |   +4.27 1214 |  Santa Clara
1904  Carter Evanson            =  -0.35      338  |   -0.00 1690 |   -0.35 2011 |   -4.89 2039 |  North Dakota
1905  Amir Danforth             =  -0.35      100  |   +0.92  837 |   -1.27 2847 |   -7.47 2283 |  North Dakota St.
1906  Marcus Adams Jr.          =  -0.35      153  |   -1.70 3036 |   +1.35  436 |   -0.20 1621 |  Hawaii
1907  Jaylen Washington         =  -0.35      310  |   -0.79 2446 |   +0.44 1162 |   +1.17 1481 |  Western Mich.
1908  Jaylen Curry              =  -0.35      300  |   -0.33 2053 |   -0.02 1686 |   +7.34  939 |  Virginia Tech
1909  Victor Payne              =  -0.36      207  |   +0.08 1603 |   -0.44 2119 |   -6.82 2219 |  Central Conn. St.
1910  Trashaun Combs-Pierce     =  -0.36      137  |   -0.64 2305 |   +0.28 1343 |   -2.64 1838 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Hamoudy Mashhour          =  -0.36      183  |   +0.41 1268 |   -0.78 2457 |  -16.75 2953 |  Oakland
1912  Eric Chatfield Jr         =  -0.36      190  |   +0.25 1437 |   -0.61 2294 |   -7.74 2317 |  Bryant
1913  Kole Grandison            =  -0.36      100  |   +0.20 1477 |   -0.57 2242 |  +10.66  657 |  Texas St.
1914  Peteris Pinnis            =  -0.36      156  |   +0.45 1230 |   -0.81 2487 |   +9.07  784 |  Oregon St.
1915  Aaron Rowe                =  -0.36      108  |   +0.32 1359 |   -0.68 2375 |   +2.60 1355 |  Missouri
1916  Gavin Lowe                =  -0.37      361  |   +0.18 1496 |   -0.55 2229 |  -12.38 2694 |  Weber St.
1917  Filip Brankovic           =  -0.37      149  |   -0.81 2462 |   +0.44 1160 |   +8.61  824 |  High Point
1918  Shareef Jackson           =  -0.37      293  |   -0.09 1811 |   -0.28 1936 |   -5.60 2113 |  Lafayette
1919  Naceiar Kirksey           =  -0.37      103  |   +0.91  841 |   -1.28 2856 |   +0.36 1574 |  CSUN
1920  Zach Howell               =  -0.37      311  |   +0.61 1079 |   -0.99 2637 |   -0.40 1639 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Vernon Collins Jr.        =  -0.37      133  |   -1.50 2952 |   +1.13  582 |   -9.59 2486 |  UNC Greensboro
1922  Dennis Johnson III        =  -0.38      306  |   +0.77  952 |   -1.15 2759 |   -4.25 1993 |  Portland St.
1923  Taj Walters               =  -0.38      226  |   +1.19  638 |   -1.57 3010 |   -7.53 2290 |  Little Rock
1924  Christian Gibson          =  -0.38      351  |   +1.58  425 |   -1.97 3145 |   -7.42 2278 |  Utah Tech
1925  Gabe Cupps                =  -0.38      273  |   -0.22 1947 |   -0.16 1820 |   +4.66 1183 |  UIC
1926  Abdoulaye Fall            =  -0.38      186  |   -1.34 2854 |   +0.96  711 |   -7.28 2261 |  UAlbany
1927  Sebastian Akins           =  -0.38      233  |   -0.52 2214 |   +0.14 1505 |   -4.47 2013 |  Washington St.
1928  David Bolden              =  -0.39      481  |   -0.90 2535 |   +0.51 1081 |   -9.73 2496 |  NJIT
1929  Grant Stubblefield        =  -0.39      302  |   -0.74 2399 |   +0.35 1245 |   -8.21 2360 |  Omaha
1930  Ben Tweedy                =  -0.39      259  |   -0.08 1792 |   -0.32 1975 |   -4.37 2001 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Derek Goodman             =  -0.39      366  |   +0.33 1342 |   -0.73 2406 |   -8.88 2420 |  Mercer
1932  Tim Hall Jr.              =  -0.39      114  |   -0.92 2557 |   +0.53 1060 |   -9.41 2467 |  West Florida
1933  Connor Dow                =  -0.40      213  |   +0.42 1259 |   -0.82 2494 |   -5.50 2101 |  Oral Roberts
1934  Jackson Kiss              =  -0.40      187  |   -0.89 2532 |   +0.49 1100 |   -2.32 1819 |  UNLV
1935  Zati Loubaki              =  -0.40      139  |   -0.78 2433 |   +0.38 1212 |   +1.44 1464 |  Utah
1936  Tyler Nelson              =  -0.40      283  |   +1.20  634 |   -1.60 3022 |   +5.60 1097 |  UNCW
1937  Mujahiid Burton           =  -0.40      107  |   +0.19 1482 |   -0.60 2275 |   -6.35 2176 |  N.C. A&T
1938  Mason Blazer              =  -0.40      207  |   +0.04 1638 |   -0.45 2128 |   +0.16 1588 |  FIU
1939  Josh Harris               =  -0.41      344  |   +0.46 1211 |   -0.87 2541 |   -2.83 1857 |  Fla. Atlantic
1940  Brannon Martinsen         =  -0.41      138  |   -1.35 2868 |   +0.95  716 |   +1.11 1488 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Yoda Oke                  =  -0.41      277  |   +1.02  749 |   -1.43 2939 |   -5.16 2070 |  Sam Houston
1942  Jordan Gabriel            =  -0.41      246  |   -0.73 2385 |   +0.31 1288 |   -5.02 2059 |  Marist
1943  Quincy Wadley             =  -0.41      129  |   +0.97  788 |   -1.38 2910 |   +4.32 1210 |  Oklahoma
1944  Tate McCubbin             =  -0.41      234  |   +1.29  586 |   -1.71 3067 |   -6.08 2144 |  UNI
1945  Chiante Tramble           =  -0.41      128  |   +0.75  964 |   -1.17 2775 |   -8.34 2367 |  Northern Colo.
1946  MJ Williams               =  -0.42      390  |   +0.87  867 |   -1.28 2857 |   -1.63 1750 |  Longwood
1947  Roberts Blums             =  -0.42      187  |   +0.03 1650 |   -0.45 2130 |   -0.95 1680 |  Penn St.
1948  Kwame Evans Jr.           =  -0.42      275  |   -0.70 2369 |   +0.29 1328 |   +2.04 1408 |  Villanova
1949  Joshua Skinner            =  -0.42      239  |   -2.06 3149 |   +1.64  277 |  -12.77 2724 |  LIU
1950  Luka Toews                =  -0.42      206  |   -0.88 2525 |   +0.46 1137 |   +4.21 1221 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Timeo Pons                =  -0.42      270  |   +0.83  903 |   -1.24 2828 |   -4.04 1971 |  Abilene Christian
1952  Trey Miller               =  -0.42      261  |   -0.74 2403 |   +0.33 1279 |  -15.53 2888 |  Alabama St.
1953  RJ Nance                  =  -0.42      285  |   -0.85 2501 |   +0.43 1170 |   -4.51 2016 |  Portland
1954  Clen David Jacob Moore    =  -0.43      197  |   +0.77  943 |   -1.20 2799 |   -4.98 2056 |  Merrimack
1955  Brock Felder              =  -0.43      120  |   +1.12  685 |   -1.55 2995 |  -11.57 2644 |  Weber St.
1956  Dallas Thomas             =  -0.43      255  |   -1.00 2607 |   +0.57 1021 |   -0.27 1626 |  Clemson
1957  Latief Lorenzano-White    =  -0.43      361  |   -0.02 1712 |   -0.41 2089 |   -2.08 1793 |  Drexel
1958  Freddie Dilione V         =  -0.43      232  |   -2.04 3144 |   +1.61  294 |   +7.24  947 |  Georgia
1959  Tayeshaun Smith           =  -0.43      181  |   -0.93 2561 |   +0.49 1098 |   -8.33 2366 |  Western Caro.
1960  Rickey Bradley            =  -0.43      310  |   -0.53 2222 |   +0.09 1564 |   -2.87 1862 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Levi Ball                 =  -0.44      209  |   -0.82 2475 |   +0.39 1203 |   +4.03 1237 |  Kennesaw St.
1962  Ali Diouf                 =  -0.44      112  |   +0.38 1309 |   -0.81 2490 |  -10.74 2588 |  Quinnipiac
1963  Ras Elijah Godbolt        =  -0.44      184  |   -1.14 2733 |   +0.71  907 |  -12.42 2700 |  FDU
1964  Ilja Kurucs               =  -0.44      122  |   -0.10 1821 |   -0.34 2005 |   -1.61 1747 |  Georgia Tech
1965  Bennett Basich            =  -0.44      195  |   -0.62 2298 |   +0.18 1460 |   -1.52 1731 |  NIU
1966  Eyal Harel                =  -0.45      104  |   +0.02 1661 |   -0.46 2139 |  -13.18 2753 |  Idaho St.
1967  Daniel Rouzan             =  -0.45      138  |   +0.68 1027 |   -1.12 2744 |  -14.11 2811 |  Bethune-Cookman
1968  Lucas Hobin               =  -0.45      368  |   +1.00  766 |   -1.45 2953 |   +1.10 1490 |  Air Force
1969  Josh Townley-Thomas       =  -0.45      206  |   +0.00 1682 |   -0.46 2131 |   -2.58 1836 |  South Dakota
1970  KC Ibekwe                 =  -0.45      207  |   -1.42 2908 |   +0.97  704 |   -4.83 2034 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Ethan Kizer               =  -0.45      110  |   -0.09 1807 |   -0.36 2032 |   -1.91 1771 |  South Dakota
1972  Aaron Ekwere              =  -0.45      363  |   -0.76 2425 |   +0.31 1298 |   -9.77 2501 |  The Citadel
1973  TJ Crumble                =  -0.45      165  |   -1.26 2805 |   +0.80  828 |   +0.81 1530 |  North Texas
1974  Alex Dupre                =  -0.46      154  |   +0.03 1655 |   -0.49 2158 |   -2.71 1844 |  Utah Tech
1975  Trey Patterson            =  -0.46      237  |   -0.06 1775 |   -0.40 2077 |   -6.91 2225 |  Saint Peter's
1976  AT Manyuon                =  -0.47      232  |   -0.72 2381 |   +0.25 1380 |  -19.32 3051 |  Jackson St.
1977  Xavier McKinney           =  -0.47      175  |   +0.89  856 |   -1.35 2892 |  -10.10 2529 |  Cleveland St.
1978  Dylan Godfrey             =  -0.47      295  |   +0.26 1422 |   -0.73 2402 |   -4.27 1995 |  Binghamton
1979  Dylan Sanders             =  -0.47      226  |   -0.18 1908 |   -0.28 1940 |  -12.48 2705 |  Southern Utah
1980  Dimitrije Pavlovic        =  -0.47      103  |   -0.46 2173 |   -0.00 1667 |   -7.41 2276 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Josh Jones                =  -0.47      251  |   -0.66 2335 |   +0.20 1436 |   -5.20 2072 |  North Dakota
1982  Jaylin Craine             =  -0.47      127  |   -0.38 2098 |   -0.09 1760 |  -27.21 3203 |  Alcorn
1983  Jayden Harrington         =  -0.47      178  |   -0.74 2402 |   +0.27 1347 |   -4.94 2047 |  Colgate
1984  Akir Souare               =  -0.47      145  |   -0.51 2206 |   +0.04 1613 |   +6.40 1011 |  Pittsburgh
1985  Turk Brown                =  -0.47      309  |   +0.78  939 |   -1.25 2831 |   -0.69 1662 |  FGCU
1986  Aeneas Alexander          =  -0.47      259  |   -0.70 2371 |   +0.23 1396 |   +1.03 1499 |  North Texas
1987  Ryan Lafferty             =  -0.47      163  |   -0.82 2469 |   +0.35 1251 |   -5.33 2083 |  Idaho
1988  Jeremiah Jenkins          =  -0.47      379  |   -0.41 2129 |   -0.06 1727 |   -1.72 1758 |  Brown
1989  Eric Acker                =  -0.47      406  |   -0.44 2156 |   -0.03 1691 |   -4.94 2046 |  Northern Ky.
1990  Jackson Crawford          =  -0.48      343  |   +0.15 1536 |   -0.63 2315 |   -3.59 1927 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Christian Henry           =  -0.48      261  |   -0.76 2419 |   +0.28 1340 |   -0.47 1645 |  Kent St.
1992  Isaac Taveras             =  -0.48      310  |   -1.72 3042 |   +1.24  499 |   -6.33 2175 |  Southern Miss.
1993  Cutter Sisk               =  -0.48      158  |   +0.57 1123 |   -1.05 2694 |   -7.57 2296 |  Wofford
1994  Marcus Overstreet         =  -0.48      109  |   -0.41 2134 |   -0.07 1733 |  -10.62 2571 |  Southern Miss.
1995  Mikhail Pocknett          =  -0.48      252  |   +0.16 1516 |   -0.65 2336 |  -14.78 2852 |  Gardner-Webb
1996  Kenyata Carbon            =  -0.48      189  |   +0.15 1540 |   -0.63 2320 |   -3.50 1918 |  Morehead St.
1997  Jackson Paveletzke        =  -0.49      375  |   +0.44 1237 |   -0.93 2593 |   +4.00 1241 |  Ohio
1998  Angelo Ciaravino          =  -0.49      361  |   -0.06 1774 |   -0.43 2107 |   -3.10 1876 |  Northwestern
1999  Cheick Sylla              =  -0.49      108  |   -0.35 2075 |   -0.14 1794 |   -3.34 1898 |  Massachusetts
2000  Max Iversen               =  -0.49      450  |   +1.22  626 |   -1.71 3068 |   -6.21 2165 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Chance Trujillo           =  -0.49      341  |   -1.36 2873 |   +0.87  769 |   +2.58 1358 |  Hawaii
2002  Deng Garang               =  -0.49      143  |   +0.45 1229 |   -0.94 2604 |   -0.47 1644 |  Illinois St.
2003  Jaden Winston             =  -0.49      201  |   -0.59 2272 |   +0.09 1563 |   +3.55 1275 |  Pacific
2004  Kota Suttle Jr.           =  -0.49      128  |   -0.48 2178 |   -0.02 1684 |   -4.35 2000 |  UNLV
2005  Alessio Calamita          =  -0.49      196  |   -0.12 1843 |   -0.38 2054 |   -8.00 2344 |  Indiana St.
2006  Carson Johnson            =  -0.50      454  |   +0.02 1667 |   -0.51 2187 |   -4.80 2030 |  Denver
2007  Andrew Alia               =  -0.50      332  |   +0.27 1407 |   -0.77 2453 |   +0.10 1592 |  Drake
2008  Jared Taylor              =  -0.50      210  |   -1.94 3109 |   +1.44  392 |   -9.94 2516 |  Nicholls
2009  Arterio Morris            =  -0.50      210  |   -0.57 2262 |   +0.08 1579 |   -0.97 1682 |  Tennessee St.
2010  Daemon Ely                =  -0.50      152  |   -0.40 2125 |   -0.10 1769 |   -7.90 2332 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Taj Glover                =  -0.50      138  |   +0.10 1580 |   -0.61 2290 |   -7.78 2320 |  Sacramento St.
2012  Josh Omojafo              =  -0.50      300  |   +0.67 1036 |   -1.17 2779 |   +3.92 1247 |  South Fla.
2013  Shey Eberwein             =  -0.50      194  |   -0.13 1851 |   -0.38 2058 |   -7.50 2285 |  UTSA
2014  Austin Goode              =  -0.51      233  |   -0.11 1835 |   -0.39 2075 |   -9.87 2511 |  Cal Poly
2015  Blake Nettles             =  -0.51      178  |   -0.14 1870 |   -0.37 2037 |  -16.38 2928 |  Jackson St.
2016  Tyler Rolison             =  -0.51      420  |   +0.61 1083 |   -1.12 2743 |  -10.57 2566 |  Southeastern La.
2017  Jarred Hall               =  -0.51      144  |   +0.47 1206 |   -0.98 2631 |   -3.23 1882 |  Middle Tenn.
2018  Vuk Boskovic              =  -0.51      309  |   -2.20 3180 |   +1.68  255 |  -11.92 2672 |  Bethune-Cookman
2019  Will Davies               =  -0.52      419  |   +1.28  591 |   -1.80 3091 |   -1.56 1743 |  Vermont
2020  Duce Paschal              =  -0.52      224  |   -0.19 1918 |   -0.33 1992 |   -7.87 2329 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Tristan Burth             =  -0.52      266  |   -0.97 2586 |   +0.45 1146 |   -9.21 2444 |  New Haven
2022  Emanuel Richards          =  -0.52      266  |   -0.99 2600 |   +0.47 1130 |   -0.16 1614 |  Eastern Mich.
2023  Fredy-Salam Sylla         =  -0.52      210  |   -0.67 2343 |   +0.15 1484 |   -8.32 2365 |  Southern Ind.
2024  Nick Jefferson            =  -0.52      323  |   -0.10 1815 |   -0.42 2098 |   -6.98 2232 |  Hofstra
2025  Jack Graham               =  -0.52      334  |   -1.04 2642 |   +0.52 1068 |   -6.71 2209 |  Marist
2026  Deion Ware                =  -0.52      177  |   +0.23 1456 |   -0.75 2427 |  -10.43 2553 |  Louisiana
2027  Osmar Garcia-Araujo       =  -0.52      144  |   -0.26 1986 |   -0.26 1915 |   +0.62 1544 |  Liberty
2028  Anderson Diaz             =  -0.52      181  |   -0.39 2109 |   -0.14 1793 |   -1.80 1762 |  Alabama
2029  Hassan Koureissi          =  -0.52      199  |   -1.55 2971 |   +1.03  655 |   +2.39 1378 |  Fordham
2030  Delang Muon               =  -0.52      251  |   -0.59 2273 |   +0.07 1591 |   +4.86 1165 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Simeon Wilcher            =  -0.52      177  |   -0.40 2127 |   -0.12 1780 |   +6.34 1020 |  Seton Hall
2032  Deng Deng                 =  -0.52      118  |   -0.77 2428 |   +0.24 1386 |   -5.45 2094 |  Utah Valley
2033  Noah Pagotto              =  -0.52      380  |   -0.58 2269 |   +0.06 1598 |   -4.09 1977 |  Northern Ky.
2034  DJ Dudley                 =  -0.53      249  |   -1.35 2858 |   +0.82  811 |   -8.03 2348 |  New Mexico St.
2035  Jamar Livingston          =  -0.53      125  |   -1.50 2953 |   +0.98  695 |   -7.40 2275 |  Youngstown St.
2036  Cbo Newton                =  -0.53      144  |   -0.28 2005 |   -0.25 1907 |   -2.16 1803 |  Tennessee Tech
2037  Aaron Gutman              =  -0.53      282  |   -0.48 2180 |   -0.05 1717 |   -2.49 1830 |  Evansville
2038  Gavin Doty                =  -0.53      189  |   +0.16 1535 |   -0.69 2380 |  +12.20  546 |  Syracuse
2039  Luke Flynn                =  -0.54      191  |   +0.27 1414 |   -0.80 2480 |  -10.66 2574 |  Wofford
2040  Will Feagles              =  -0.54      155  |   +0.50 1181 |   -1.03 2678 |   -2.10 1795 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Bobby Crawford Jr         =  -0.54      218  |   +0.10 1584 |   -0.64 2327 |   -4.20 1990 |  UTRGV
2042  Isaiah Vick               =  -0.54      296  |   -1.14 2731 |   +0.60  995 |   -4.84 2036 |  Northwestern St.
2043  Mathieu Grujicic          =  -0.54      338  |   -0.27 1993 |   -0.27 1932 |   -6.19 2162 |  Radford
2044  Noah Treadwell            =  -0.54      282  |   -0.89 2529 |   +0.35 1253 |   -7.94 2338 |  South Carolina St.
2045  Deshaun Jackson Jr.       =  -0.54      321  |   -0.95 2570 |   +0.40 1192 |   -7.10 2242 |  South Carolina St.
2046  Rashawn Inglemon          =  -0.54      416  |   +1.02  751 |   -1.57 3007 |   -3.49 1917 |  Campbell
2047  Logan Woods               =  -0.54      418  |   +0.61 1089 |   -1.15 2761 |   -4.18 1987 |  Niagara
2048  James O'Donnell           =  -0.55      232  |   -0.73 2392 |   +0.19 1443 |   -4.33 1997 |  Portland
2049  Tai Turnage               =  -0.55      262  |   +0.31 1374 |   -0.85 2529 |   -9.29 2457 |  Quinnipiac
2050  Dayton Williams           =  -0.55      114  |   -0.03 1722 |   -0.52 2196 |   +0.92 1516 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Arturo Dean               =  -0.55      341  |   -0.13 1854 |   -0.43 2109 |   +1.10 1492 |  UCF
2052  Dan Mukuna                =  -0.55      288  |   -0.29 2020 |   -0.26 1917 |   -5.56 2108 |  A&M-Corpus Christi
2053  Jaylen Jones              =  -0.56      224  |   +0.75  966 |   -1.31 2874 |  -11.65 2650 |  Bethune-Cookman
2054  Trent Sisley              =  -0.56      124  |   +0.20 1478 |   -0.76 2443 |  +11.28  598 |  Indiana
2055  Andy Sigiscar             =  -0.56      212  |   -1.22 2785 |   +0.66  939 |   -1.53 1733 |  LMU (CA)
2056  Amari Jedkins             =  -0.56      120  |   -0.47 2175 |   -0.09 1759 |  -10.41 2552 |  Montana
2057  Chase DeGraffenried       =  -0.56      230  |   -0.65 2314 |   +0.08 1573 |  -10.15 2535 |  Southern Utah
2058  Jalen Haynes              =  -0.57      180  |   -0.09 1803 |   -0.48 2149 |   +2.52 1364 |  Dayton
2059  Erik Taylor               =  -0.57      266  |   -0.21 1937 |   -0.36 2028 |   -6.61 2203 |  Presbyterian
2060  Adrian Shackleton         =  -0.57      207  |   -0.35 2072 |   -0.22 1877 |   -5.57 2110 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Pape N'Diaye              =  -0.57      127  |   -1.18 2756 |   +0.61  989 |   -5.06 2061 |  Kansas St.
2062  AJ Casey                  =  -0.57      144  |   -0.50 2197 |   -0.07 1737 |   -1.64 1751 |  Evansville
2063  Matt Mbole                =  -0.57       99  |   -1.20 2773 |   +0.63  962 |   -2.01 1789 |  UAB
2064  Pasha Goodarzi            =  -0.57      109  |   +0.03 1653 |   -0.61 2286 |   +5.09 1141 |  San Jose St.
2065  Kenneth Francis Jr.       =  -0.58      145  |   +0.58 1111 |   -1.15 2766 |   -2.58 1837 |  Brown
2066  Ponce James               =  -0.58      287  |   -1.52 2959 |   +0.94  722 |   -1.53 1735 |  N.C. A&T
2067  Ethan Griffin             =  -0.58      112  |   -0.87 2520 |   +0.29 1324 |  -23.95 3161 |  Alcorn
2068  Mekhi Connor              =  -0.58      236  |   -1.29 2824 |   +0.71  905 |  -12.35 2691 |  UIW
2069  Zack Parks                =  -0.58      302  |   -0.71 2379 |   +0.13 1512 |   -6.01 2142 |  North Dakota
2070  Elijah Perkins            =  -0.58      188  |   -0.73 2386 |   +0.14 1491 |   -6.38 2179 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Jaylen Colon              =  -0.59      390  |   -0.43 2149 |   -0.15 1809 |   -1.27 1708 |  App State
2072  Juan Cranford, Jr.        =  -0.59      201  |   +0.45 1221 |   -1.04 2682 |   -3.53 1921 |  Bowling Green
2073  Riley Massey              =  -0.59      405  |   +0.60 1092 |   -1.18 2785 |   -6.46 2185 |  North Dakota St.
2074  Rylan Parsley             =  -0.59      130  |   -0.43 2142 |   -0.16 1818 |   -2.75 1848 |  Fresno St.
2075  Azmar Abdullah            =  -0.59      332  |   -0.18 1902 |   -0.41 2088 |   +1.36 1466 |  Boston U.
2076  Amar Amkou                =  -0.59      229  |   -1.38 2887 |   +0.79  837 |   -1.03 1690 |  North Texas
2077  JaVaughn Hannah           =  -0.59      351  |   +0.61 1088 |   -1.20 2798 |   +3.69 1264 |  San Jose St.
2078  LoLo Rudolph              =  -0.59      132  |   -0.22 1946 |   -0.38 2051 |  -10.70 2581 |  Montana
2079  Justus McNair             =  -0.59      233  |   +0.06 1627 |   -0.65 2334 |   +0.04 1595 |  Valparaiso
2080  Pedro Santos              =  -0.59      262  |   -0.13 1850 |   -0.47 2140 |   -9.35 2462 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Andy Stefonowicz          =  -0.59      130  |   +0.16 1531 |   -0.75 2426 |   -9.25 2449 |  North Dakota St.
2082  Nehemiah Reedus           =  -0.60      107  |   -1.00 2612 |   +0.41 1187 |   -9.69 2492 |  Delaware St.
2083  Donovan Oday              =  -0.60      307  |   +0.84  887 |   -1.44 2945 |   -5.28 2078 |  Troy
2084  JR Jacobs                 =  -0.60      361  |   -0.39 2117 |   -0.21 1866 |  -10.73 2585 |  FDU
2085  Ryan Williams             =  -0.60      134  |   +0.28 1402 |   -0.88 2553 |   -9.44 2473 |  Northeastern
2086  Bryan Ndjonga             =  -0.60      304  |   -1.01 2616 |   +0.41 1189 |   +3.02 1315 |  Stony Brook
2087  Andrew Ball               =  -0.60      191  |   -0.10 1817 |   -0.50 2175 |   +0.55 1557 |  Richmond
2088  Jyi Dawkins               =  -0.60      150  |   -0.06 1780 |   -0.54 2219 |   -8.01 2345 |  Wofford
2089  Luke Susko                =  -0.61      224  |   -0.99 2603 |   +0.38 1206 |   +2.04 1407 |  Southern Ill.
2090  Jake Holmes               =  -0.61      195  |   -0.03 1719 |   -0.58 2260 |   -8.37 2368 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  EESHER.SINGH.SARAI        =  -0.61      175  |   +0.46 1210 |   -1.07 2713 |  -13.52 2768 |  Winthrop
2092  Jahvin Carter             =  -0.61      344  |   -0.26 1988 |   -0.35 2013 |   -2.96 1864 |  Middle Tenn.
2093  Japhet Moupadele          =  -0.62      197  |   -0.75 2412 |   +0.14 1503 |   -7.75 2318 |  Youngstown St.
2094  Khani Rooths              =  -0.62      272  |   -1.33 2846 |   +0.71  898 |   +4.72 1174 |  Oklahoma
2095  Connor Sevilla            =  -0.62      268  |   -0.11 1829 |   -0.51 2186 |   +4.08 1234 |  UC Davis
2096  Carl Daughtery Jr.        =  -0.62      238  |   -0.38 2099 |   -0.25 1901 |   -1.48 1723 |  Kansas City
2097  Bryce Ford                =  -0.63      118  |   +0.34 1339 |   -0.96 2618 |   +6.38 1016 |  Arizona St.
2098  Christian Jones           =  -0.63      184  |   -1.05 2653 |   +0.43 1172 |   -7.19 2251 |  Long Beach St.
2099  Josh Akpovwa              =  -0.63      146  |   -1.20 2769 |   +0.57 1019 |  -20.52 3085 |  Texas Southern
2100  Levi Valdo                =  -0.63      177  |   +0.06 1620 |   -0.69 2387 |   -9.35 2460 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Kase Wynott               =  -0.63      334  |   -0.01 1705 |   -0.62 2305 |   -4.89 2041 |  Idaho
2102  Felipe Quinones           =  -0.63      385  |   +1.07  717 |   -1.70 3064 |   -3.34 1899 |  Fla. Atlantic
2103  Colin Smith               =  -0.63      201  |   -0.80 2457 |   +0.17 1466 |   -5.96 2139 |  Northwestern
2104  Jayden Williams           =  -0.63      193  |   -0.52 2216 |   -0.12 1779 |   -5.09 2065 |  Ga. Southern
2105  Jack Whitbourn            =  -0.64      231  |   +0.32 1364 |   -0.95 2611 |   +3.07 1311 |  Fordham
2106  Sam Donald                =  -0.64      390  |   +0.58 1115 |   -1.22 2819 |   -6.70 2208 |  Bellarmine
2107  Donovan Rakotonanahary    =  -0.64      223  |   -0.31 2038 |   -0.32 1988 |   -5.79 2131 |  Northern Ky.
2108  TJ Burch                  =  -0.64      269  |   -0.82 2472 |   +0.18 1451 |   -0.38 1635 |  Utah
2109  Ethan Sage                =  -0.64      224  |   -0.18 1904 |   -0.46 2137 |   -1.10 1696 |  Belmont
2110  JaVar Daniel              =  -0.64      110  |   +0.02 1663 |   -0.66 2351 |   -7.06 2237 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Darnez Slater             =  -0.64      144  |   -1.23 2790 |   +0.58 1009 |   -6.39 2180 |  Montana St.
2112  EJ Walker                 =  -0.64      230  |   +0.25 1434 |   -0.90 2564 |   +0.85 1521 |  Western Ky.
2113  Mathis Courbon            =  -0.65      128  |   -0.90 2546 |   +0.26 1373 |   +9.35  765 |  Murray St.
2114  Jeremiah Quigley          =  -0.65      387  |   +0.07 1615 |   -0.72 2398 |   -3.68 1940 |  Binghamton
2115  Christian Nitu            =  -0.65      199  |   -0.65 2320 |   -0.00 1665 |   +1.78 1436 |  McNeese
2116  Kelvin Odih               =  -0.65      184  |   -0.66 2326 |   +0.01 1654 |   +1.61 1446 |  Fordham
2117  Jaden Jackson             =  -0.65      389  |   +0.40 1283 |   -1.05 2698 |   +1.65 1445 |  Georgia St.
2118  Tate Laczkowski           =  -0.65      276  |   -1.00 2610 |   +0.35 1249 |   -6.10 2147 |  Army West Point
2119  Dre Kindell               =  -0.66      398  |   +0.51 1169 |   -1.16 2772 |   +0.03 1597 |  Drake
2120  Deke Thompson             =  -0.66      335  |   -0.43 2143 |   -0.23 1884 |   -9.56 2482 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Louis Hutchinson          =  -0.66      203  |   -0.12 1842 |   -0.54 2217 |  -12.55 2710 |  West Ga.
2122  Cauã Pacheco              =  -0.66      283  |   -0.32 2047 |   -0.33 1999 |   -5.15 2068 |  Troy
2123  Amaree Abram              =  -0.66      369  |   -1.12 2712 |   +0.46 1139 |   -2.48 1829 |  Drexel
2124  Jaxon Richardson          =  -0.66      162  |   -0.07 1784 |   -0.60 2274 |   -1.81 1763 |  Alabama
2125  Isaiah Rogers             =  -0.67      160  |   -0.00 1692 |   -0.67 2363 |   +4.96 1155 |  Stanford
2126  Zaxton King               =  -0.67      167  |   -1.54 2965 |   +0.86  776 |   -0.98 1683 |  Illinois St.
2127  Mier Panoam               =  -0.67      363  |   +0.69 1012 |   -1.36 2896 |   -5.35 2085 |  UT Arlington
2128  Ivan Juric                =  -0.68      327  |   +0.50 1180 |   -1.17 2778 |   +0.68 1539 |  Penn St.
2129  Kam Sanders               =  -0.68      416  |   +0.98  782 |   -1.66 3049 |   +0.38 1572 |  Air Force
2130  Hudson Franz              =  -0.68      367  |   -0.60 2291 |   -0.07 1739 |   -7.19 2250 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Aiden Disu                =  -0.68      293  |   -0.87 2514 |   +0.19 1445 |   -0.82 1668 |  Iona
2132  KJ Torbert                =  -0.68      100  |   +0.86  870 |   -1.54 2992 |   -5.61 2114 |  Bowling Green
2133  Dom Aekins                =  -0.68      330  |   -0.31 2031 |   -0.37 2048 |   -6.88 2222 |  Youngstown St.
2134  Clayton Jewell            =  -0.69      101  |   -0.59 2283 |   -0.10 1765 |  -12.41 2698 |  Southeast Mo. St.
2135  Chase Konieczny           =  -0.69      397  |   +0.95  817 |   -1.64 3042 |   -1.21 1702 |  FGCU
2136  Jordan Clark              =  -0.69      275  |   -1.29 2827 |   +0.60  993 |  -10.62 2572 |  Montana
2137  Cole Scherer              =  -0.69      268  |   -1.39 2893 |   +0.70  917 |  -10.59 2569 |  Eastern Wash.
2138  Alex Egbuonu              =  -0.69      105  |   -0.04 1740 |   -0.66 2344 |   +9.42  759 |  Marquette
2139  Andrew Nagy               =  -0.69      305  |   +0.68 1023 |   -1.37 2902 |   -7.70 2307 |  North Dakota St.
2140  Noah Williams             =  -0.69      201  |   -1.56 2976 |   +0.87  774 |   -6.18 2158 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Alex Doyle                =  -0.70      236  |   +0.75  970 |   -1.44 2946 |  -13.70 2787 |  Stetson
2142  Jah Hatchett              =  -0.70      323  |   -0.70 2363 |   +0.00 1663 |   -0.61 1655 |  Fairfield
2143  Regimantas Ciunys         =  -0.70      148  |   -1.48 2939 |   +0.78  842 |  -13.09 2748 |  UMBC
2144  Viktor Alao               =  -0.70      121  |   -0.20 1932 |   -0.50 2172 |  -16.84 2957 |  N.C. Central
2145  Elliot Tulip              =  -0.70      128  |   -0.25 1971 |   -0.46 2134 |   -6.95 2229 |  Southern Miss.
2146  Mason Watkins             =  -0.71      327  |   -1.14 2726 |   +0.43 1164 |   -7.11 2243 |  North Florida
2147  Jaiden Martin             =  -0.71      208  |   +0.18 1500 |   -0.89 2557 |   -1.51 1728 |  Eastern Mich.
2148  Ben Brown                 =  -0.71      176  |   -1.09 2678 |   +0.38 1216 |   +1.14 1483 |  Dartmouth
2149  Etienne Strothers         =  -0.71      285  |   -1.05 2648 |   +0.34 1270 |   -6.59 2199 |  Hampton
2150  Gediminas Alisas          =  -0.71      237  |   +0.75  972 |   -1.46 2958 |   -1.83 1764 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Carey Booth               =  -0.72      408  |   +0.42 1255 |   -1.14 2756 |   +0.60 1549 |  Colorado St.
2152  Eli Pippins               =  -0.72      324  |   -0.85 2499 |   +0.13 1506 |  -21.75 3117 |  Mississippi Val.
2153  Zyree Collins             =  -0.72      414  |   -0.98 2595 |   +0.26 1365 |   -5.78 2130 |  Austin Peay
2154  Trey Lewis                =  -0.72      305  |   +0.10 1585 |   -0.82 2500 |   -8.75 2410 |  Ball St.
2155  Jeremiah Evans            =  -0.72      128  |   -1.28 2816 |   +0.55 1041 |  -10.85 2596 |  Louisiana
2156  Binael Basil              =  -0.73      174  |   -1.17 2751 |   +0.45 1151 |   -8.05 2352 |  A&M-Corpus Christi
2157  Todd Jones Jr.            =  -0.73      157  |   +0.12 1567 |   -0.85 2523 |   -9.24 2447 |  Louisiana
2158  Gabrielius Jokubauskas    =  -0.73      174  |   +0.42 1261 |   -1.15 2760 |   -7.80 2322 |  Northern Ky.
2159  Jalen Lyn                 =  -0.73      273  |   +0.72  990 |   -1.45 2950 |   -7.71 2311 |  Little Rock
2160  Josiah Dotzler            =  -0.73      312  |   +0.01 1679 |   -0.74 2414 |   -3.54 1922 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Josiah Lawson             =  -0.73      285  |   -0.54 2227 |   -0.19 1852 |   -0.98 1684 |  Howard
2162  Kevin Gad                 =  -0.73      120  |   +0.28 1397 |   -1.01 2661 |   +1.06 1494 |  Saint Mary's (CA)
2163  Noah Otshudi              =  -0.73      403  |   -1.02 2628 |   +0.28 1333 |   +1.99 1417 |  Marshall
2164  Chudi Dioramma            =  -0.74      193  |   -0.35 2066 |   -0.39 2066 |   +0.21 1583 |  CSU Bakersfield
2165  Kaidon Rayfield           =  -0.74      163  |   -1.10 2692 |   +0.36 1233 |  -10.55 2561 |  Northern Colo.
2166  Mateen Rafiq              =  -0.74      245  |   -0.07 1790 |   -0.66 2355 |   -0.24 1623 |  Cornell
2167  Dalen Davis               =  -0.74      152  |   -1.36 2872 |   +0.63  968 |   -5.54 2105 |  Princeton
2168  Isaiah Kerr               =  -0.74      129  |   +0.45 1227 |   -1.19 2787 |   -1.13 1698 |  Hawaii
2169  Yanis Ndjonga             =  -0.74      355  |   -0.65 2313 |   -0.09 1758 |  -10.01 2523 |  Southeastern La.
2170  Ashton Walker             =  -0.74      373  |   -1.14 2732 |   +0.40 1194 |   -9.75 2498 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Vince Dawson III          =  -0.74      310  |   +0.75  968 |   -1.49 2975 |   -6.78 2217 |  Morehead St.
2172  Dennis Evans              =  -0.74      196  |   -1.58 2986 |   +0.84  796 |   +7.93  878 |  Oregon St.
2173  Lucas Sekasi              =  -0.74      393  |   -0.59 2270 |   -0.16 1817 |   -9.64 2489 |  Quinnipiac
2174  Amani Lyles               =  -0.75      118  |   -0.97 2588 |   +0.22 1405 |   +6.12 1047 |  Cincinnati
2175  Jayson Peterson           =  -0.75      202  |   -1.13 2721 |   +0.38 1211 |   -7.13 2245 |  UTSA
2176  Filip Radaković           =  -0.75      142  |   -1.12 2709 |   +0.37 1223 |   -1.95 1780 |  Lamar University
2177  Lance Carr                =  -0.75      251  |   -1.67 3017 |   +0.91  739 |  -15.25 2876 |  ULM
2178  Stefanos Spartalis        =  -0.75      431  |   -1.08 2668 |   +0.33 1278 |   -9.84 2508 |  Monmouth
2179  Chike Ndefo               =  -0.75      137  |   -2.66 3229 |   +1.91  169 |   -1.57 1744 |  Towson
2180  Aaron Clark               =  -0.76      337  |   +0.30 1381 |   -1.06 2702 |   -7.34 2271 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Robert Jennings           =  -0.76      139  |   -0.98 2597 |   +0.22 1404 |   +0.52 1559 |  Maryland
2182  Will Lovings-Watts        =  -0.76      335  |   +0.73  981 |   -1.49 2972 |  -12.38 2695 |  Chicago St.
2183  O'Marion Harvey           =  -0.76      193  |   -0.10 1822 |   -0.66 2349 |  -10.35 2548 |  Monmouth
2184  Kingston McKoy            =  -0.77      316  |   -0.84 2489 |   +0.07 1583 |   -4.95 2048 |  Colgate
2185  Noah Mendy                =  -0.77      275  |   -0.59 2284 |   -0.18 1832 |   +0.17 1587 |  FIU
2186  KiJan Robinson            =  -0.77      180  |   -0.76 2422 |   -0.01 1673 |   -5.63 2116 |  Binghamton
2187  Tyler Mason               =  -0.77      319  |   -1.05 2655 |   +0.28 1334 |  -16.20 2920 |  N.C. Central
2188  Isaiah Kalala             =  -0.78      126  |   -1.07 2661 |   +0.29 1318 |   -6.32 2174 |  Longwood
2189  George Natsvlishvili      =  -0.78      222  |   +0.29 1391 |   -1.07 2711 |   -9.50 2476 |  Winthrop
2190  Kellen Robinson           =  -0.78      176  |   -0.30 2021 |   -0.49 2157 |   -9.23 2446 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Kellen Hampton            =  -0.78      102  |   +0.13 1557 |   -0.91 2575 |   -0.89 1672 |  Hawaii
2192  Mike Williams III         =  -0.78      108  |   -1.10 2689 |   +0.31 1295 |   +1.48 1461 |  Tulsa
2193  Ernest Shelton            =  -0.79      279  |   +0.49 1182 |   -1.28 2855 |   +9.83  731 |  Boston College
2194  TJ Johnson                =  -0.79      324  |   -0.51 2207 |   -0.27 1930 |   -3.46 1915 |  VMI
2195  Josiah LeGree             =  -0.79      160  |   +0.33 1350 |   -1.12 2738 |   -8.47 2377 |  UTSA
2196  Drew Steffe               =  -0.79      371  |   -0.39 2115 |   -0.40 2078 |   -6.29 2173 |  Buffalo
2197  Carl Parrish              =  -0.79      400  |   +0.34 1341 |   -1.13 2750 |   -7.64 2302 |  Presbyterian
2198  Jamese Jordan             =  -0.79      165  |   -0.84 2494 |   +0.05 1604 |  -14.05 2808 |  Norfolk St.
2199  Neo Avdalas               =  -0.79      100  |   -0.14 1867 |   -0.66 2345 |   +2.31 1386 |  North Carolina
2200  Stefan Marjanovic         =  -0.80      131  |   -0.98 2593 |   +0.18 1452 |  -11.92 2673 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  EJ Ryans                  =  -0.80      356  |   +0.42 1265 |   -1.22 2817 |   +2.05 1404 |  South Dakota St.
2202  Bryce Adams               =  -0.80      114  |   -0.59 2278 |   -0.21 1867 |  -15.12 2869 |  South Carolina St.
2203  Hudson Ward               =  -0.81      262  |   +0.48 1193 |   -1.29 2860 |   -6.26 2169 |  Idaho
2204  Raúl Villar               =  -0.81      299  |   +0.46 1212 |   -1.27 2846 |   -6.63 2204 |  Elon
2205  Adam Oumiddoch            =  -0.81      121  |   +0.01 1671 |   -0.82 2499 |   +2.38 1379 |  Villanova
2206  RJ Taylor                 =  -0.81      282  |   -0.02 1715 |   -0.79 2463 |  -17.31 2973 |  Oakland
2207  Tito Deng                 =  -0.81       99  |   -0.12 1844 |   -0.70 2392 |   -6.54 2194 |  Charleston So.
2208  Jordan Pickett            =  -0.82      322  |   -0.95 2573 |   +0.13 1511 |   -6.58 2198 |  SIUE
2209  Sherman Weatherspoon IV   =  -0.82      132  |   -1.16 2743 |   +0.34 1266 |   -3.94 1964 |  Utah Valley
2210  Dionjahe Thomas           =  -0.82      153  |   -0.52 2217 |   -0.30 1958 |   -7.52 2287 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  CJ Jones                  =  -0.82      401  |   -1.08 2674 |   +0.26 1368 |   +1.70 1441 |  Pacific
2212  Vukasin Todorovic         =  -0.82      115  |   -1.08 2669 |   +0.26 1377 |   -6.61 2202 |  Niagara
2213  Eric Mejia                =  -0.82      134  |   -0.58 2267 |   -0.24 1898 |   -5.69 2124 |  Fairfield
2214  Josiah Sabino             =  -0.82      401  |   -0.30 2026 |   -0.52 2195 |   -4.39 2005 |  Manhattan
2215  Dean Hogans               =  -0.83      144  |   -0.26 1987 |   -0.57 2240 |   -4.80 2029 |  American
2216  Kosy Akametu              =  -0.83      124  |   -0.72 2382 |   -0.11 1775 |   -9.35 2463 |  Iona
2217  Belal El Shakery          =  -0.84      139  |   -0.07 1788 |   -0.76 2448 |  -19.66 3061 |  Oakland
2218  Isaiah Sullivan           =  -0.84      284  |   +0.11 1578 |   -0.94 2603 |   -3.91 1962 |  Delaware St.
2219  Hayden Johns              =  -0.84      195  |   -0.70 2372 |   -0.13 1792 |   -6.52 2192 |  Vermont
2220  Jaevian Alston            =  -0.84      132  |   +0.08 1602 |   -0.92 2581 |   -9.04 2427 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Alex Godley               =  -0.84      280  |   +0.27 1412 |   -1.11 2734 |   -7.25 2260 |  West Florida
2222  Kheni Briggs              =  -0.85      114  |   -0.33 2049 |   -0.52 2192 |  -12.94 2735 |  New Haven
2223  Gabriel Ferreira          =  -0.85      179  |   -0.87 2521 |   +0.03 1633 |  -10.51 2556 |  Radford
2224  Alexander Daushvili       =  -0.85      241  |   -1.23 2792 |   +0.39 1202 |   -4.69 2025 |  VMI
2225  Afan Trnka                =  -0.85      230  |   -1.26 2803 |   +0.41 1182 |   -9.04 2426 |  Southern Ind.
2226  Malek Gomma               =  -0.85      144  |   -0.54 2236 |   -0.31 1965 |   -2.24 1810 |  Utah
2227  Ryder Bradley             =  -0.85      355  |   +0.52 1158 |   -1.37 2903 |  -17.33 2974 |  Oakland
2228  Chancellor Perkins        =  -0.85      107  |   -0.48 2179 |   -0.38 2053 |  -11.18 2617 |  Grambling
2229  Jerry Guerrero            =  -0.86      153  |   +0.35 1325 |   -1.21 2808 |  -16.25 2923 |  Canisius
2230  Victor Okojie             =  -0.86      411  |   -0.35 2071 |   -0.51 2178 |   -3.42 1909 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Julius Clark              =  -0.86      148  |   -1.17 2744 |   +0.31 1297 |   -9.93 2515 |  North Ala.
2232  DJ Hubbard                =  -0.86      350  |   -1.15 2740 |   +0.30 1311 |   -4.01 1968 |  Charleston So.
2233  EJ Mosley                 =  -0.86      298  |   -0.26 1989 |   -0.60 2280 |   -7.57 2295 |  Purdue Fort Wayne
2234  Da'Mori Lytch             =  -0.86      202  |   -0.22 1951 |   -0.64 2326 |   -3.45 1912 |  App State
2235  Kole Hanson               =  -0.87      254  |   -1.13 2723 |   +0.26 1361 |  -11.81 2664 |  Holy Cross
2236  Nikas Stuknys             =  -0.87      210  |   +0.72  988 |   -1.59 3015 |   -4.86 2038 |  UT Martin
2237  Markus Pastorcic-Straun   =  -0.87      184  |   +0.24 1447 |   -1.11 2735 |   -2.85 1860 |  IU Indy
2238  Kade Sebastian            =  -0.87      177  |   -0.18 1906 |   -0.69 2385 |   -6.61 2201 |  American
2239  Thomas Allard             =  -0.87      365  |   -0.06 1781 |   -0.81 2485 |   +2.51 1367 |  Penn St.
2240  Karon Boyd                =  -0.87      412  |   -0.38 2106 |   -0.49 2161 |   -7.59 2298 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Lionel Larvadain          =  -0.87      157  |   -1.66 3012 |   +0.78  841 |  -21.14 3104 |  Southern U.
2242  Carl Thompson III         =  -0.87      185  |   -0.40 2126 |   -0.47 2143 |   -8.73 2407 |  Purdue Fort Wayne
2243  Terrell Wright            =  -0.87      201  |   -1.06 2656 |   +0.18 1447 |   -6.78 2216 |  UTRGV
2244  Javion Guy-King           =  -0.88      195  |   -1.02 2627 |   +0.14 1495 |   -6.37 2178 |  Ball St.
2245  Thomas Batties II         =  -0.88      330  |   -1.10 2691 |   +0.22 1408 |  -10.20 2539 |  Harvard
2246  ND Okafor                 =  -0.88      156  |   -1.22 2786 |   +0.34 1258 |   +3.57 1271 |  Mississippi St.
2247  Maleek Arington           =  -0.88      223  |   -0.13 1852 |   -0.75 2431 |   +7.41  931 |  Seattle U
2248  Mikkel Tyne               =  -0.88      274  |   +0.55 1138 |   -1.43 2935 |   -6.09 2145 |  Buffalo
2249  Brian Amuneke             =  -0.88      383  |   +1.02  752 |   -1.90 3126 |   -1.55 1740 |  Fresno St.
2250  Braden Housley            =  -0.88      242  |   -0.20 1923 |   -0.69 2379 |   -3.62 1929 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Xavier Thomas             =  -0.88      300  |   -1.93 3104 |   +1.04  639 |   -8.66 2401 |  Saint Peter's
2252  Ian Imegwu                =  -0.88      115  |   -0.35 2068 |   -0.53 2208 |   -4.16 1986 |  Cornell
2253  Sebastian Hartmann        =  -0.88      306  |   -0.75 2414 |   -0.13 1791 |   -0.13 1611 |  Kansas City
2254  Terry Coner Jr.           =  -0.89      371  |   +0.18 1493 |   -1.07 2709 |   -6.89 2224 |  California Baptist
2255  Isaiah Langham            =  -0.89      210  |   -0.13 1859 |   -0.76 2440 |   -4.57 2021 |  Brown
2256  EJ Smith                  =  -0.89      169  |   +0.56 1125 |   -1.45 2952 |  -10.26 2542 |  Presbyterian
2257  Josh Ojianwuna            =  -0.89      116  |   -0.04 1747 |   -0.85 2527 |   +1.49 1458 |  Ohio St.
2258  Jermaurhiyun Anderson     =  -0.89      127  |   -1.21 2774 |   +0.32 1285 |  -10.12 2532 |  UNC Asheville
2259  Jacob Furphy              =  -0.89      138  |   -0.38 2105 |   -0.51 2179 |   +3.37 1291 |  Boston College
2260  Alec Squires              =  -0.89      171  |   -0.20 1933 |   -0.69 2383 |   +1.12 1486 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Ty Davis                  =  -0.89      300  |   +0.79  924 |   -1.69 3059 |   -3.63 1931 |  Samford
2262  Isaiah Buckley            =  -0.89      145  |   -0.83 2478 |   -0.07 1729 |  -17.09 2965 |  N.C. Central
2263  Kendrick De Luna          =  -0.89      186  |   -1.05 2650 |   +0.16 1483 |   -1.70 1755 |  Cal St. Fullerton
2264  Matthew Zobrist           =  -0.90      183  |   +0.14 1552 |   -1.03 2680 |   -3.40 1904 |  Belmont
2265  Kilian Brockhoff          =  -0.90      136  |   -1.00 2613 |   +0.10 1549 |   -4.40 2007 |  Eastern Mich.
2266  Shamiere Green            =  -0.91      317  |   -1.65 3009 |   +0.74  870 |   -7.70 2309 |  Lindenwood
2267  JJ Chaikovsky             =  -0.91      139  |   +0.07 1619 |   -0.97 2625 |   -9.03 2424 |  Long Beach St.
2268  Bastien Rieber            =  -0.91      376  |   +0.04 1644 |   -0.95 2607 |   -5.51 2102 |  Niagara
2269  Demari Williams           =  -0.91      107  |   +0.12 1571 |   -1.03 2670 |   -8.47 2376 |  UTSA
2270  Clem Edomwonyin           =  -0.91      246  |   -0.86 2513 |   -0.05 1704 |   -3.90 1960 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Augusto Cassia            =  -0.91      236  |   -2.03 3139 |   +1.12  589 |   +2.52 1365 |  UTEP
2272  Bencao Vungo              =  -0.91      380  |   -0.54 2233 |   -0.37 2049 |  -17.68 2990 |  Texas Southern
2273  Kevin de Kovachich        =  -0.92      117  |   -0.71 2378 |   -0.21 1859 |   -6.47 2188 |  Middle Tenn.
2274  Niko Abusara              =  -0.92      197  |   +0.13 1562 |   -1.05 2688 |   -4.93 2044 |  Dartmouth
2275  Alexander Lesburt Jr.     =  -0.92      388  |   -0.46 2171 |   -0.46 2138 |   -4.05 1972 |  Merrimack
2276  Carson Vis                =  -0.92      371  |   -0.16 1887 |   -0.76 2442 |   -7.80 2323 |  UNI
2277  Dalman Alexander          =  -0.92      229  |   -1.39 2891 |   +0.46 1138 |   -8.52 2384 |  Morehead St.
2278  KJ Martin Jr.             =  -0.92      256  |   -0.26 1980 |   -0.67 2359 |   +2.20 1389 |  San Jose St.
2279  De'Vion Lavergne          =  -0.92      289  |   -1.21 2775 |   +0.28 1335 |   -8.59 2393 |  Louisiana
2280  Brandon Hall              =  -0.92      107  |   -0.00 1688 |   -0.92 2587 |   -0.63 1658 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Ronald Jessamy            =  -0.93      164  |   -0.56 2251 |   -0.36 2034 |   +8.29  840 |  Texas St.
2282  John Broom                =  -0.93      349  |   +1.49  482 |   -2.42 3215 |   -0.99 1687 |  Vermont
2283  Taison Chatman            =  -0.93      317  |   -0.17 1899 |   -0.75 2436 |   -0.20 1620 |  Utah
2284  Lureon Walker             =  -0.93      115  |   -1.17 2749 |   +0.24 1388 |  -13.63 2782 |  Monmouth
2285  Joseph Hunter             =  -0.93      142  |   +0.19 1484 |   -1.12 2741 |  -21.38 3110 |  Southern U.
2286  Eli DeLaurier             =  -0.93      168  |   -0.09 1812 |   -0.84 2512 |   -4.82 2033 |  East Carolina
2287  Jerimiyah Smith           =  -0.93      139  |   -0.34 2056 |   -0.59 2272 |   -7.47 2282 |  UT Arlington
2288  David Fuchs               =  -0.93      228  |   -0.97 2584 |   +0.04 1620 |   -2.48 1827 |  Clemson
2289  Anthony Ruffolo           =  -0.93      420  |   -0.24 1965 |   -0.69 2388 |   -3.41 1907 |  Charleston So.
2290  Rickey Paulding III       =  -0.94      130  |   -1.02 2624 |   +0.08 1577 |   -7.39 2274 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  TJ Robinson               =  -0.94      280  |   -0.04 1749 |   -0.90 2565 |   -3.30 1891 |  Longwood
2292  Caden Diggs               =  -0.94      120  |   +0.25 1433 |   -1.19 2792 |  -10.04 2525 |  Troy
2293  Amare Hereford            =  -0.95      400  |   +0.14 1550 |   -1.09 2720 |  -14.77 2850 |  Milwaukee
2294  Jaylen Hunter-Coleman     =  -0.95      142  |   -0.38 2101 |   -0.57 2247 |   -5.37 2088 |  San Francisco
2295  Mathok Majok              =  -0.95      128  |   -0.45 2166 |   -0.49 2165 |   -9.21 2445 |  Charleston So.
2296  Connor Lyons              =  -0.95      120  |   -1.11 2702 |   +0.16 1478 |  -14.03 2806 |  Bryant
2297  Nick Coval                =  -0.95      111  |   -1.63 3005 |   +0.68  929 |   +2.54 1362 |  Davidson
2298  Dwayne Wimbley, Jr.       =  -0.95      360  |   -1.49 2944 |   +0.54 1054 |   -0.84 1670 |  Massachusetts
2299  Isaiah Walter             =  -0.95      350  |   -0.07 1782 |   -0.89 2554 |   -4.06 1973 |  UMass Lowell
2300  Alex Bruskotter           =  -0.95      162  |   -1.00 2609 |   +0.05 1607 |  -14.14 2815 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Jaiden Haynes             =  -0.95      357  |   -0.54 2231 |   -0.42 2095 |   -6.68 2207 |  Youngstown St.
2302  Max Langenfeld            =  -0.96      299  |   -0.05 1763 |   -0.90 2568 |   -3.07 1873 |  Evansville
2303  Mayar Wol                 =  -0.96      144  |   -1.26 2801 |   +0.30 1312 |   +1.59 1448 |  Seton Hall
2304  DJ Shine                  =  -0.96      334  |   -0.64 2308 |   -0.32 1983 |   -6.83 2220 |  West Florida
2305  Chris Komin               =  -0.96      350  |   +0.63 1069 |   -1.59 3018 |  -12.31 2688 |  Northern Ariz.
2306  Jordyn Kee                =  -0.96      151  |   -1.20 2772 |   +0.24 1387 |   -9.82 2506 |  Radford
2307  Donovan Hunter            =  -0.96      193  |   +0.15 1543 |   -1.11 2732 |  -12.90 2731 |  Southern Ind.
2308  Osiris Grady              =  -0.96      262  |   -0.61 2296 |   -0.35 2016 |   -8.70 2406 |  Sacramento St.
2309  Tey Barbour               =  -0.97      320  |   -0.11 1838 |   -0.85 2528 |   -9.95 2519 |  Harvard
2310  Yuto Yamanouchi-Williams  =  -0.97      166  |   -1.37 2879 |   +0.40 1193 |  -11.84 2669 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Kevin Paul Jr.            =  -0.97      203  |   +0.16 1525 |   -1.13 2748 |  -11.55 2643 |  Alabama A&M
2312  Lenni Kunzewitsch         =  -0.97      214  |   +0.93  830 |   -1.90 3124 |   -5.08 2064 |  South Alabama
2313  Jordan Briggs             =  -0.97      214  |   -0.67 2337 |   -0.30 1961 |  -15.71 2899 |  Detroit Mercy
2314  Peyton Heiss              =  -0.97      238  |   -0.85 2496 |   -0.12 1783 |   -2.87 1863 |  IU Indy
2315  Kyler D'Augustino         =  -0.97      150  |   -1.09 2688 |   +0.12 1523 |   -1.40 1715 |  Ohio
2316  Isaiah Carroll            =  -0.97      136  |   -1.45 2922 |   +0.47 1121 |   -3.25 1887 |  Penn
2317  Anthony Robinson          =  -0.97      286  |   +0.77  950 |   -1.74 3075 |   +3.03 1312 |  Pepperdine
2318  Kenyon Goodin             =  -0.98      363  |   -0.75 2408 |   -0.23 1886 |   -7.30 2263 |  Bellarmine
2319  Willan Marie-Anais        =  -0.98      230  |   -0.48 2182 |   -0.50 2171 |   -4.96 2051 |  Abilene Christian
2320  Jack Riley                =  -0.98      312  |   -0.75 2411 |   -0.23 1885 |  -10.56 2564 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Randall Pettus II         =  -0.98      342  |   -0.35 2070 |   -0.63 2319 |   -6.75 2212 |  Elon
2322  Mason Nicholson           =  -0.98      154  |   -0.27 1997 |   -0.71 2396 |   -6.15 2154 |  Georgia St.
2323  Leon Horner               =  -0.98      314  |   +1.35  546 |   -2.33 3205 |   -5.02 2058 |  Jacksonville St.
2324  Leif Moeller              =  -0.98      286  |   -0.76 2421 |   -0.22 1881 |   +1.82 1434 |  UTEP
2325  Jack Collins              =  -0.98      424  |   -1.45 2926 |   +0.47 1126 |  -10.00 2522 |  Monmouth
2326  Julian Adigun             =  -0.99      108  |   -0.87 2517 |   -0.12 1785 |  -14.49 2838 |  Harvard
2327  Sean Stewart              =  -0.99      125  |   -0.46 2172 |   -0.53 2203 |   +1.89 1429 |  Oregon
2328  ArDarius Grayson          =  -0.99      294  |   +0.60 1091 |   -1.59 3016 |  -14.01 2803 |  Weber St.
2329  Brandon Stores Jr.        =  -0.99      300  |   -1.45 2925 |   +0.46 1143 |  -11.72 2657 |  NJIT
2330  Aidan Able                =  -0.99      368  |   -1.36 2869 |   +0.36 1232 |  -11.44 2634 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Matija Samar              =  -0.99      222  |   +0.17 1512 |   -1.17 2774 |   -0.42 1641 |  Kansas City
2332  Ethan Connery             =  -1.00      261  |   +0.44 1239 |   -1.44 2942 |   -7.82 2325 |  William & Mary
2333  Rashaan Mbemba            =  -1.00      217  |   -0.23 1955 |   -0.76 2447 |   -3.33 1897 |  Colorado St.
2334  John Squire               =  -1.00      330  |   -0.66 2336 |   -0.33 2001 |   -4.98 2055 |  New Hampshire
2335  Carson Schwieger          =  -1.00      177  |   -0.51 2205 |   -0.49 2162 |   -0.93 1678 |  Tulane
2336  Jose Roberto Tanchyn      =  -1.00      253  |   -1.79 3058 |   +0.79  839 |   -1.26 1707 |  San Diego
2337  Carter Hopoi              =  -1.00      308  |   -1.28 2820 |   +0.28 1336 |   +2.07 1402 |  Valparaiso
2338  AJ Patterson              =  -1.00      179  |   -0.73 2389 |   -0.27 1927 |   -2.65 1839 |  Air Force
2339  Jayden Teat               =  -1.01      265  |   -0.45 2159 |   -0.56 2239 |  -10.68 2579 |  Le Moyne
2340  JJ Gray                   =  -1.01      189  |   +0.33 1346 |   -1.34 2886 |  -11.35 2629 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Alex Kazanecki            =  -1.01      122  |   -0.68 2351 |   -0.34 2002 |   -6.23 2166 |  Delaware
2342  Carmelo Adkins            =  -1.02      350  |   -0.10 1818 |   -0.91 2576 |   -0.47 1643 |  Rice
2343  Oswin Erhunmwunse         =  -1.02      192  |   -0.70 2364 |   -0.32 1980 |   +1.54 1454 |  Creighton
2344  Jaylan Ouwinga            =  -1.02      377  |   -0.57 2260 |   -0.45 2127 |   -3.59 1926 |  Toledo
2345  Caleb Zhu                 =  -1.03      136  |   -1.12 2710 |   +0.09 1567 |   -9.27 2456 |  Elon
2346  Evan Ramsey               =  -1.03      216  |   -0.35 2067 |   -0.68 2371 |   -7.95 2339 |  Wofford
2347  Gerlouis Tokody           =  -1.03      119  |   -1.81 3064 |   +0.78  846 |  -24.91 3170 |  UMES
2348  KaiMani Murdock           =  -1.03      173  |   -2.21 3184 |   +1.18  546 |  -11.47 2636 |  Lafayette
2349  Ryan Curry                =  -1.03      387  |   -0.05 1759 |   -0.99 2636 |   -6.17 2156 |  Army West Point
2350  Chance Puryear            =  -1.03      289  |   +0.18 1494 |   -1.22 2820 |   -9.26 2453 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Deuce Drake               =  -1.03      123  |   +0.38 1303 |   -1.42 2928 |   -5.65 2119 |  Temple
2352  Anthony Isaac Jr.         =  -1.04      260  |   -0.87 2518 |   -0.17 1823 |   -9.41 2468 |  Purdue Fort Wayne
2353  Aaron Womack III          =  -1.04      285  |   -0.67 2345 |   -0.37 2041 |  -15.63 2895 |  Milwaukee
2354  Tarris Bouie              =  -1.04      101  |   -0.86 2502 |   -0.18 1846 |   -2.01 1788 |  Alabama
2355  Eltramon Smith            =  -1.05      385  |   -0.16 1880 |   -0.89 2555 |   -4.48 2014 |  Ga. Southern
2356  Jadin Collins-Roberts     =  -1.05      342  |   -1.93 3106 |   +0.89  763 |   -7.32 2268 |  Marist
2357  Chuck Hare                =  -1.05      188  |   -0.45 2161 |   -0.60 2281 |  -14.04 2807 |  Holy Cross
2358  DeVontes Cobbs            =  -1.05      138  |   -0.39 2116 |   -0.66 2348 |  -14.21 2821 |  Alabama A&M
2359  Max Frazier               =  -1.05      321  |   -1.40 2896 |   +0.34 1257 |   -9.48 2475 |  Hampton
2360  Kareem Watson             =  -1.06      252  |   -0.39 2112 |   -0.67 2358 |  -15.06 2865 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Ante Beljan               =  -1.06      150  |   +0.39 1298 |   -1.45 2949 |   -8.44 2374 |  UNC Greensboro
2362  Jae'Coby Osborne          =  -1.06      299  |   -0.89 2528 |   -0.17 1828 |   -7.88 2331 |  New Mexico St.
2363  Veniamin Abosi            =  -1.06      197  |   -2.04 3141 |   +0.98  696 |   +0.19 1584 |  UC Davis
2364  Thomas Zorbas             =  -1.07      134  |   -0.65 2312 |   -0.42 2100 |  -11.81 2666 |  Oral Roberts
2365  Michael Eley              =  -1.07      255  |   -0.86 2508 |   -0.21 1865 |  -23.36 3148 |  Prairie View
2366  Thomas Ndong              =  -1.07      120  |   -0.04 1743 |   -1.03 2679 |   -0.40 1638 |  Saint Mary's (CA)
2367  Thiago Sucatzky           =  -1.07      324  |   +0.55 1142 |   -1.62 3031 |  -16.72 2949 |  Stetson
2368  Musa Sagnia               =  -1.07      133  |   -0.87 2516 |   -0.20 1856 |   +2.41 1375 |  Virginia Tech
2369  Hunter Carter             =  -1.07      187  |   -1.10 2695 |   +0.03 1631 |  -11.31 2625 |  Nicholls
2370  Cameron Ward              =  -1.07      233  |   -0.04 1753 |   -1.03 2676 |   +7.00  960 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Zavier Fitch              =  -1.08      225  |   -0.49 2188 |   -0.59 2268 |  -11.42 2632 |  UNC Greensboro
2372  Colby Garland             =  -1.08      308  |   -0.59 2277 |   -0.49 2160 |   -1.94 1775 |  Georgia Tech
2373  Hugo Tidare               =  -1.08      304  |   +0.44 1249 |   -1.52 2978 |   -9.24 2448 |  Lipscomb
2374  Ralfs Rudusans            =  -1.08      126  |   -0.76 2420 |   -0.32 1986 |   -9.80 2502 |  Lehigh
2375  Isaiah Manning            =  -1.08      222  |   -1.10 2697 |   +0.02 1635 |   -9.56 2481 |  Western Caro.
2376  Ethan Greenberg           =  -1.08      216  |   +1.01  761 |   -2.10 3168 |   -2.03 1790 |  Air Force
2377  Rich Barron               =  -1.08      151  |   -0.83 2486 |   -0.25 1902 |   -9.36 2464 |  Toledo
2378  Robert Davis Jr.          =  -1.08      293  |   +0.52 1157 |   -1.61 3023 |   -8.03 2347 |  Troy
2379  Jaden Schutt              =  -1.08      416  |   -0.96 2578 |   -0.13 1790 |   -1.46 1722 |  Kansas St.
2380  Jalyke Gaines-Wyatt       =  -1.08      441  |   -0.29 2015 |   -0.80 2471 |   -8.60 2394 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Ore Odutayo               =  -1.09      287  |   -1.30 2831 |   +0.21 1413 |   -1.95 1779 |  Iona
2382  Jake Blackburn            =  -1.09      149  |   -0.46 2170 |   -0.63 2312 |   -7.34 2269 |  Binghamton
2383  Karmani Gregory           =  -1.09      305  |   -1.57 2977 |   +0.48 1115 |   -5.26 2076 |  Indiana St.
2384  Anthony Parker            =  -1.09      335  |   -1.27 2812 |   +0.18 1453 |   -5.69 2126 |  Delaware St.
2385  Teshaun Steele            =  -1.09      371  |   -1.30 2832 |   +0.20 1422 |  -10.36 2550 |  New Haven
2386  Makhai Valentine          =  -1.09      304  |   -0.96 2577 |   -0.14 1797 |   +8.02  871 |  George Mason
2387  Truman Claytor IV         =  -1.10      477  |   -1.40 2899 |   +0.30 1301 |   -4.38 2003 |  Ga. Southern
2388  Ross Candelino            =  -1.10      439  |   -0.03 1728 |   -1.07 2707 |   -1.85 1766 |  Fresno St.
2389  Bishop Boswell            =  -1.10      236  |   -0.67 2342 |   -0.43 2112 |   -2.53 1833 |  Maryland
2390  Cameron Williams          =  -1.10      172  |   -0.23 1954 |   -0.87 2543 |   -3.76 1950 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Brady Shoulders           =  -1.10      410  |   -0.37 2090 |   -0.73 2413 |   -9.58 2485 |  Mercer
2392  Steele Venters            =  -1.10      278  |   +0.64 1068 |   -1.74 3073 |   -0.67 1660 |  Washington
2393  Will Shortt               =  -1.10      181  |   -0.63 2303 |   -0.48 2146 |   -9.94 2517 |  Northern Ky.
2394  Jalen Harper              =  -1.11      155  |   -0.09 1804 |   -1.02 2665 |   +2.60 1356 |  Rhode Island
2395  Nehemiah Turner           =  -1.11      154  |   -0.73 2391 |   -0.38 2055 |  -16.08 2916 |  Jacksonville
2396  Tyler Thompson            =  -1.11      265  |   -0.85 2500 |   -0.26 1913 |  -11.67 2654 |  Montana
2397  Brenden Moss              =  -1.11      145  |   -0.98 2596 |   -0.13 1789 |   -4.43 2011 |  Kent St.
2398  Davion Cunningham         =  -1.11      119  |   -0.12 1841 |   -1.00 2648 |  -10.62 2573 |  Morehead St.
2399  Tony Duckett              =  -1.11      295  |   -0.19 1913 |   -0.92 2584 |   -6.66 2205 |  UC Riverside
2400  Sir Mohammed              =  -1.11      134  |   -1.06 2658 |   -0.05 1714 |   -3.87 1958 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Noah Amenhauser           =  -1.12      231  |   +0.40 1282 |   -1.52 2979 |   -9.44 2471 |  Long Beach St.
2402  Daquan Davis              =  -1.12      395  |   -0.86 2504 |   -0.26 1918 |  -12.68 2720 |  LIU
2403  Dylan Faulkner            =  -1.12      353  |   +0.18 1491 |   -1.30 2873 |   -0.34 1631 |  Clemson
2404  Jordan Brathwaite         =  -1.12      297  |   -0.91 2550 |   -0.21 1860 |   -8.62 2398 |  Yale
2405  Ayomi Odetoyinbo          =  -1.12      112  |   -1.40 2897 |   +0.28 1344 |  -11.82 2667 |  Colgate
2406  Casmir Chavis             =  -1.12      354  |   -1.81 3065 |   +0.69  923 |   -1.02 1689 |  North Texas
2407  Dani Pounds               =  -1.13      199  |   -1.98 3125 |   +0.85  785 |  -10.99 2606 |  Louisiana
2408  Christopher Parker        =  -1.13      187  |   -2.45 3214 |   +1.32  454 |   -8.93 2422 |  South Carolina St.
2409  Josh Baldwin              =  -1.13      277  |   -0.10 1816 |   -1.03 2672 |   -7.53 2288 |  William & Mary
2410  Easton Reagan             =  -1.13      246  |   -1.36 2871 |   +0.23 1399 |   -7.96 2340 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Travis Torain             =  -1.13      372  |   +0.42 1257 |   -1.56 3003 |  -11.51 2638 |  FDU
2412  Justin Burns              =  -1.13      160  |   -0.77 2430 |   -0.36 2033 |   -0.81 1667 |  Drake
2413  David Wilson              =  -1.13      209  |   -1.33 2845 |   +0.19 1439 |   -9.41 2466 |  SIUE
2414  Harrison Pickett          =  -1.14      122  |   -1.54 2968 |   +0.40 1191 |  -34.88 3248 |  Ark.-Pine Bluff
2415  Cameron Brown             =  -1.14      162  |   -0.66 2324 |   -0.48 2151 |  -11.70 2655 |  Little Rock
2416  Leo Beath                 =  -1.14      288  |   +0.16 1526 |   -1.30 2871 |   -7.93 2335 |  UC San Diego
2417  Holden Pierre-Louis       =  -1.14      132  |   -1.10 2699 |   -0.04 1700 |  -17.86 2998 |  Quinnipiac
2418  Seifeldin Hendawy         =  -1.14      336  |   -0.11 1832 |   -1.03 2674 |  -10.59 2570 |  Winthrop
2419  Samuel Hincapie           =  -1.14      352  |   -0.05 1760 |   -1.09 2724 |   -7.09 2240 |  North Dakota
2420  Mike White                =  -1.14      198  |   +0.24 1449 |   -1.38 2909 |  -17.79 2996 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Louis Bond                =  -1.15      463  |   +0.82  906 |   -1.97 3146 |   -4.76 2027 |  Northeastern
2422  Stephen Osei              =  -1.15      125  |   -1.08 2672 |   -0.07 1732 |  -16.65 2944 |  Monmouth
2423  Miles Goodman             =  -1.15      124  |   -0.21 1943 |   -0.94 2600 |   -9.21 2443 |  UT Arlington
2424  Adrian Petkovic           =  -1.15      155  |   -0.78 2442 |   -0.37 2042 |   -3.86 1956 |  Drexel
2425  Malachi Johnson           =  -1.15      305  |   -0.92 2553 |   -0.24 1893 |  -12.44 2703 |  Idaho St.
2426  Cameron Love              =  -1.16      142  |   +0.24 1442 |   -1.40 2919 |   -2.76 1849 |  Kansas City
2427  Melakih Cunningham        =  -1.16      253  |   -0.21 1942 |   -0.94 2605 |  -10.92 2600 |  Missouri St.
2428  Magnus Entenmann          =  -1.16      332  |   +0.38 1311 |   -1.53 2986 |  -17.34 2975 |  Stetson
2429  Tomas Valentiny           =  -1.17      153  |   -1.71 3039 |   +0.54 1050 |   +1.29 1469 |  Stony Brook
2430  Alex Constanza            =  -1.17      189  |   +0.31 1373 |   -1.48 2966 |   +0.83 1528 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Ray Adams                 =  -1.17      125  |   -0.24 1969 |   -0.93 2592 |   +2.95 1323 |  Seattle U
2432  Ian Smikle                =  -1.17      167  |   +0.02 1658 |   -1.20 2794 |  -10.97 2605 |  UNI
2433  Trey Pettigrew            =  -1.18      161  |   -1.13 2722 |   -0.05 1706 |  -16.89 2958 |  Morgan St.
2434  Brandon Hardy             =  -1.18      342  |   -0.24 1960 |   -0.94 2601 |   -6.76 2213 |  Grambling
2435  Phillip Tillman           =  -1.18      368  |   -1.18 2759 |   +0.00 1658 |  -16.61 2938 |  ULM
2436  JT Rock                   =  -1.18      105  |   -0.31 2037 |   -0.87 2538 |   -7.83 2327 |  Kansas St.
2437  Yohandry Ortiz            =  -1.19      150  |   -0.23 1953 |   -0.96 2615 |  -16.73 2950 |  LSU New Orleans
2438  Ousseynou Sambe           =  -1.19      158  |   -0.80 2454 |   -0.38 2062 |   -7.10 2241 |  UT Martin
2439  Kerrington Kiel           =  -1.19      327  |   -0.03 1732 |   -1.15 2765 |   -6.95 2230 |  Troy
2440  Jace Posey                =  -1.19      330  |   +0.16 1529 |   -1.34 2887 |   -5.39 2092 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Martins Kilups            =  -1.19      143  |   +0.26 1428 |   -1.44 2947 |  -12.36 2692 |  Oral Roberts
2442  Sebastian Robinson        =  -1.19      215  |   +0.49 1189 |   -1.68 3056 |   -8.67 2403 |  A&M-Corpus Christi
2443  Landyn Colyer             =  -1.19      218  |   -1.45 2924 |   +0.26 1375 |   -6.39 2182 |  Middle Tenn.
2444  Jaelon Germany            =  -1.19      337  |   -0.90 2544 |   -0.29 1948 |  -11.64 2649 |  Holy Cross
2445  Lucas Scroggins           =  -1.20      181  |   -0.90 2541 |   -0.29 1949 |   +0.84 1526 |  UIC
2446  Gage Howard               =  -1.20      144  |   -0.86 2509 |   -0.34 2003 |  -13.94 2798 |  Loyola Maryland
2447  Hunter Te Ratana          =  -1.20      192  |   -1.10 2690 |   -0.10 1773 |  -18.15 3015 |  Mercyhurst
2448  Antoine Almuttar          =  -1.20      286  |   -0.56 2252 |   -0.64 2322 |   -7.52 2286 |  Northwestern St.
2449  Mateo Esmeraldo           =  -1.20      491  |   +0.23 1455 |   -1.43 2938 |   -8.80 2412 |  Lipscomb
2450  Ben Ndour                 =  -1.20      248  |   -2.47 3217 |   +1.27  487 |  -20.54 3087 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Lewis Walker              =  -1.21      171  |   +0.63 1071 |   -1.83 3107 |   +0.94 1513 |  UCF
2452  Peter Da Cruz             =  -1.21      180  |   -1.84 3076 |   +0.64  958 |  -10.89 2599 |  Hampton
2453  Kaleb Siler               =  -1.21      206  |   -1.12 2717 |   -0.08 1750 |   -6.03 2143 |  Middle Tenn.
2454  Kenyon Aguino             =  -1.21      130  |   -1.21 2780 |   +0.01 1657 |  -14.11 2813 |  Montana
2455  Hunter Vaughn             =  -1.21      175  |   -1.19 2764 |   -0.02 1680 |   -9.14 2435 |  Western Ill.
2456  Gavin Griffiths           =  -1.21      379  |   -0.19 1919 |   -1.02 2667 |   -2.27 1814 |  Temple
2457  Jaylon Johnson            =  -1.21      150  |   -1.35 2866 |   +0.14 1496 |  -12.30 2687 |  UNC Asheville
2458  Isaiah Brown              =  -1.21      121  |   +0.21 1470 |   -1.42 2930 |  -14.63 2846 |  North Florida
2459  SIMMMARTEN.SAADI          =  -1.21      150  |   +0.21 1474 |   -1.42 2931 |  -11.27 2623 |  Central Ark.
2460  Shadrak Lasu              =  -1.22      196  |   -1.35 2861 |   +0.13 1509 |  -11.22 2619 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Ja'Corey Lipkins          =  -1.22      293  |   -1.11 2705 |   -0.10 1770 |   -9.63 2488 |  UNC Asheville
2462  DeAndre Lewis             =  -1.22      171  |   -0.70 2368 |   -0.52 2190 |   -9.57 2483 |  Purdue Fort Wayne
2463  Jaylen Peterson           =  -1.22      373  |   -0.65 2317 |   -0.57 2241 |   -9.39 2465 |  Presbyterian
2464  Jayden Cooper             =  -1.22      242  |   -1.35 2864 |   +0.13 1510 |   -3.28 1889 |  ETSU
2465  Anthony Finkley           =  -1.22      291  |   -1.01 2620 |   -0.21 1862 |   -7.04 2235 |  La Salle
2466  Garrett Shoemaker         =  -1.22      310  |   +1.09  706 |   -2.31 3202 |  -12.02 2679 |  Southeastern La.
2467  Andre Mills               =  -1.22      252  |   -0.36 2081 |   -0.87 2539 |   +1.10 1491 |  Maryland
2468  Brandin Cummings          =  -1.23      158  |   -0.00 1694 |   -1.22 2821 |   -5.64 2117 |  Memphis
2469  Jaden Newell              =  -1.23      138  |   +0.12 1569 |   -1.34 2888 |  -22.39 3128 |  Jacksonville
2470  Treysen Eaglestaff        =  -1.23      201  |   -0.03 1721 |   -1.20 2802 |   -9.43 2469 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Maurice Vassel            =  -1.23      148  |   -1.40 2898 |   +0.17 1469 |  -19.56 3059 |  N.C. Central
2472  Jack Medalie              =  -1.23      150  |   -1.09 2683 |   -0.14 1799 |  -13.54 2770 |  Stonehill
2473  Tristan Gross             =  -1.23      320  |   -1.67 3019 |   +0.44 1161 |   -8.86 2416 |  Radford
2474  Carson Smith              =  -1.23      115  |   +0.30 1377 |   -1.53 2988 |  -14.58 2844 |  North Dakota St.
2475  Johann Pautsch            =  -1.23      174  |   -0.17 1894 |   -1.06 2705 |  -13.56 2772 |  Southern Ind.
2476  Aidan Braccia             =  -1.23      124  |   -0.82 2474 |   -0.41 2083 |   -5.24 2075 |  San Francisco
2477  Jaylen Cross              =  -1.24      369  |   -0.18 1905 |   -1.05 2697 |   -5.06 2062 |  Coastal Carolina
2478  Omer Mayer                =  -1.24      173  |   -2.07 3153 |   +0.84  797 |   -0.89 1673 |  Purdue
2479  Roi Behar                 =  -1.24      333  |   -1.09 2680 |   -0.15 1811 |   -8.65 2400 |  Bryant
2480  Sean Blake                =  -1.24      307  |   -1.34 2852 |   +0.10 1559 |   -9.26 2454 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Jonny Jordan Jr.          =  -1.24      354  |   -0.94 2566 |   -0.31 1967 |  -10.17 2537 |  Omaha
2482  Kevin Kearney             =  -1.25      133  |   -0.45 2162 |   -0.80 2469 |  -12.86 2728 |  Manhattan
2483  Amar Hot                  =  -1.25      149  |   +0.39 1291 |   -1.64 3046 |  -12.61 2718 |  East Texas A&M
2484  Franck Emmou              =  -1.25      311  |   -0.34 2055 |   -0.91 2574 |   -3.39 1903 |  Tarleton St.
2485  Jalen Kampen              =  -1.25      214  |   -0.36 2084 |   -0.89 2558 |  -11.35 2628 |  Central Mich.
2486  Samuel Dada               =  -1.25      201  |   +0.19 1485 |   -1.44 2944 |  -10.33 2547 |  Western Caro.
2487  Stef van Bussel           =  -1.25      226  |   -0.89 2527 |   -0.37 2040 |   -5.38 2091 |  South Dakota
2488  T.J. Caldwell             =  -1.26      257  |   -0.06 1776 |   -1.20 2793 |   -3.12 1878 |  UAB
2489  D'Aundre Samuels          =  -1.26      259  |   -0.05 1766 |   -1.21 2812 |   -0.15 1613 |  Houston Christian
2490  Mambourou Mara            =  -1.26      226  |   +0.01 1675 |   -1.28 2854 |   +0.76 1534 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Hayden Wood               =  -1.27      266  |   +0.13 1555 |   -1.40 2916 |  -14.50 2839 |  Jacksonville
2492  Mark Brown                =  -1.27      320  |   -0.01 1700 |   -1.26 2835 |  -10.09 2527 |  Utah Tech
2493  Jahni Summers             =  -1.27      337  |   -0.67 2338 |   -0.61 2289 |   -3.29 1890 |  South Dakota
2494  Cooper Kesler             =  -1.27      388  |   -0.28 2003 |   -1.00 2650 |   -8.04 2349 |  Lafayette
2495  Drew Haffner              =  -1.28      163  |   -0.12 1847 |   -1.15 2763 |   -7.20 2252 |  Abilene Christian
2496  Jacob Taylor              =  -1.28      363  |   -1.48 2934 |   +0.20 1429 |   -4.51 2017 |  Charleston So.
2497  Torrey Brooks Jr          =  -1.28      297  |   -0.65 2321 |   -0.62 2306 |   -9.44 2472 |  Monmouth
2498  Chris Morgan              =  -1.28      190  |   -0.78 2435 |   -0.50 2173 |  -10.35 2549 |  Purdue Fort Wayne
2499  Cam Cole                  =  -1.28      306  |   -1.77 3054 |   +0.49 1102 |   -9.92 2513 |  Navy
2500  Casey Jones               =  -1.28      141  |   -1.02 2629 |   -0.26 1919 |   -9.27 2455 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Jael Martin               =  -1.28      242  |   -1.01 2615 |   -0.28 1934 |   -5.38 2089 |  CSUN
2502  Robert Cowherd            =  -1.29      229  |   -0.42 2138 |   -0.87 2540 |  -17.45 2979 |  ULM
2503  Ray Cuevas                =  -1.29      219  |   -2.64 3228 |   +1.35  437 |   -6.10 2146 |  Brown
2504  Maxime Carrio             =  -1.29      133  |   -0.53 2223 |   -0.76 2444 |  -13.07 2746 |  East Texas A&M
2505  Mekhi Fitts               =  -1.29      286  |   -1.27 2813 |   -0.02 1682 |   -9.80 2503 |  Grambling
2506  Talon Todd                =  -1.29      117  |   +0.29 1386 |   -1.59 3013 |   -9.14 2436 |  Austin Peay
2507  Richie Rosa               =  -1.29      150  |   -1.34 2855 |   +0.05 1606 |  -18.43 3025 |  Rider
2508  Kyle Marshall             =  -1.30      120  |   -0.82 2473 |   -0.47 2144 |  -17.35 2976 |  Bucknell
2509  Jack Karasinski           =  -1.30      295  |   -0.25 1978 |   -1.04 2683 |   -6.24 2168 |  Northwestern
2510  Josh Holloway             =  -1.30      163  |   -0.98 2598 |   -0.31 1974 |   -6.50 2190 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Dawson Baker              =  -1.30      110  |   -1.13 2725 |   -0.17 1822 |   +5.41 1116 |  BYU
2512  Daivion Traylor           =  -1.31      238  |   -0.31 2034 |   -0.99 2647 |  -13.08 2747 |  Western Ill.
2513  Jack Smiley               =  -1.31      328  |   -0.20 1928 |   -1.11 2733 |   -3.23 1883 |  Belmont
2514  Omer Suljanovic           =  -1.31      143  |   +0.11 1577 |   -1.41 2926 |   -2.01 1787 |  UC Davis
2515  N'famara Dabo             =  -1.31      338  |   -0.90 2542 |   -0.41 2081 |   -3.32 1895 |  Brown
2516  Always Wright             =  -1.31      147  |   -0.05 1762 |   -1.26 2837 |  -10.10 2530 |  UTRGV
2517  Christian Barnes          =  -1.31      126  |   -0.71 2374 |   -0.61 2288 |  -15.62 2894 |  South Carolina St.
2518  Jon Carroll               =  -1.32      349  |   -0.59 2274 |   -0.72 2401 |   -1.88 1768 |  Drake
2519  Arius Alijosius           =  -1.32      295  |   -1.69 3028 |   +0.37 1221 |  -11.65 2651 |  Holy Cross
2520  Courtney Wallace          =  -1.32      263  |   -1.41 2904 |   +0.09 1562 |   -7.93 2336 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  RJ Smith                  =  -1.32      180  |   -1.44 2921 |   +0.12 1524 |   -9.65 2491 |  La Salle
2522  Edir Ortiz                =  -1.33      229  |   -0.32 2045 |   -1.01 2657 |  -11.17 2614 |  Purdue Fort Wayne
2523  Michael Collins           =  -1.33      214  |   -0.25 1977 |   -1.08 2717 |   -2.35 1822 |  Lamar University
2524  Jinup Dobuol              =  -1.33      144  |   -1.74 3047 |   +0.41 1188 |  -14.40 2833 |  Monmouth
2525  Cam McDaniels             =  -1.33      241  |   -0.33 2050 |   -1.00 2655 |   +2.31 1385 |  UTEP
2526  Alec Anigbata             =  -1.34      341  |   -1.46 2928 |   +0.12 1526 |   -1.25 1706 |  Utah
2527  Cameron McNamee           =  -1.34      256  |   +0.65 1060 |   -1.98 3151 |   -3.97 1967 |  Dartmouth
2528  Tanner Cuff               =  -1.34      228  |   -0.71 2375 |   -0.63 2317 |   +0.35 1575 |  Hawaii
2529  Najimi George             =  -1.35      125  |   -0.66 2329 |   -0.68 2377 |   -8.52 2383 |  Samford
2530  SAM.SIMMONS               =  -1.35      134  |   -0.41 2128 |   -0.95 2606 |   -5.60 2112 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Alex Cotton               =  -1.36      262  |   -1.54 2969 |   +0.18 1448 |   -4.52 2018 |  Howard
2532  Makai Kvamme              =  -1.36      357  |   -0.40 2124 |   -0.96 2613 |  -10.77 2590 |  Western Ill.
2533  Thomas Duchamp            =  -1.36      245  |   -1.47 2930 |   +0.11 1542 |  -12.94 2734 |  East Texas A&M
2534  Brock Scholl              =  -1.36      145  |   -0.97 2583 |   -0.39 2070 |  -15.20 2872 |  Omaha
2535  Rich Brisco               =  -1.36      291  |   -1.10 2693 |   -0.26 1920 |  -16.07 2914 |  Rider
2536  Ebenezer Ogoh             =  -1.36      118  |   -1.04 2640 |   -0.32 1982 |  -24.45 3164 |  UMES
2537  TRE.BLASSINGAME           =  -1.36      239  |   -1.19 2762 |   -0.18 1833 |   -8.02 2346 |  William & Mary
2538  Saxton Simley             =  -1.37      177  |   -1.02 2631 |   -0.34 2010 |   -7.00 2233 |  N.C. A&T
2539  Deuce Jones               =  -1.37      351  |   -0.46 2167 |   -0.91 2573 |   -2.48 1828 |  UAB
2540  Villiam Garcia Adsten     =  -1.37      153  |   -1.96 3121 |   +0.59 1005 |  -13.34 2761 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Nasir Muhammad            =  -1.38      301  |   -1.34 2856 |   -0.03 1692 |   -4.37 2002 |  Delaware St.
2542  Babacar Sane              =  -1.38      148  |   -0.16 1884 |   -1.21 2815 |   +3.55 1274 |  St. John's (NY)
2543  Leroy Kelly IV            =  -1.38      335  |   -1.13 2720 |   -0.25 1910 |   -6.19 2160 |  Tarleton St.
2544  Steven Reynolds III       =  -1.38      222  |   -1.13 2724 |   -0.25 1909 |  -10.27 2544 |  California Baptist
2545  Chamberlain Burgess       =  -1.39      244  |   -0.80 2455 |   -0.58 2259 |  -14.58 2845 |  Weber St.
2546  Luke Soden                =  -1.39      304  |   +0.28 1400 |   -1.67 3054 |  -10.93 2601 |  Bucknell
2547  Chris Walker              =  -1.39      329  |   -1.01 2622 |   -0.38 2057 |  -15.05 2864 |  Norfolk St.
2548  Duane Thompson            =  -1.39      301  |   -0.74 2396 |   -0.66 2343 |   -9.17 2439 |  Bryant
2549  Clayton Everett, Jr       =  -1.39      153  |   -1.86 3085 |   +0.47 1131 |  -13.59 2777 |  South Carolina St.
2550  Ollie Engen               =  -1.40      511  |   -1.20 2768 |   -0.20 1855 |   -8.06 2353 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Symon Ghai                =  -1.40      102  |   -0.73 2384 |   -0.67 2365 |  -15.86 2905 |  Northwestern
2552  PJ Farmer                 =  -1.40      214  |   -0.03 1735 |   -1.37 2899 |  -11.43 2633 |  Southeast Mo. St.
2553  Cam Gillus                =  -1.40      460  |   -1.98 3127 |   +0.58 1014 |   -2.15 1801 |  Howard
2554  Yaniel Rivera             =  -1.40      292  |   -1.43 2912 |   +0.02 1638 |   -6.12 2148 |  Abilene Christian
2555  Gabrielius Bubnys         =  -1.41      154  |   -0.04 1742 |   -1.37 2900 |   -8.53 2386 |  UT Martin
2556  Jaquan Johnson            =  -1.41      216  |   -0.88 2524 |   -0.52 2197 |   +6.48 1005 |  Iowa St.
2557  Kaiden Myers              =  -1.41      136  |   -0.34 2054 |   -1.07 2715 |   -3.96 1966 |  Rice
2558  Dante Kearse              =  -1.41      266  |   -0.01 1706 |   -1.40 2917 |   -8.41 2372 |  Queens (NC)
2559  Misha Bednostin           =  -1.41      143  |   -1.62 2997 |   +0.21 1418 |  -14.29 2827 |  Lafayette
2560  Justin McCarter           =  -1.41      221  |   -0.50 2202 |   -0.91 2571 |  -10.58 2567 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Jordan Cain               =  -1.41      111  |   -1.91 3097 |   +0.49 1099 |  -13.82 2791 |  Western Ill.
2562  Junior Sileu              =  -1.41      106  |   -0.85 2497 |   -0.57 2243 |  -19.67 3062 |  Nicholls
2563  Samu Adler                =  -1.42      273  |   -1.42 2906 |   +0.00 1662 |   +1.77 1437 |  Butler
2564  Edouard Benoit            =  -1.43      272  |   -0.25 1974 |   -1.18 2784 |   -7.24 2259 |  Lehigh
2565  Travelle Bryson           =  -1.43      163  |   -0.43 2148 |   -1.00 2652 |  -13.11 2749 |  Western Caro.
2566  Ashton Williamson         =  -1.43      161  |   -1.17 2746 |   -0.27 1922 |  -14.05 2809 |  Purdue Fort Wayne
2567  Jahki Howard              =  -1.44      311  |   +0.65 1057 |   -2.08 3165 |  -13.62 2781 |  LIU
2568  Christian Jones           =  -1.44      371  |   -0.44 2153 |   -1.00 2651 |   -4.53 2019 |  UMass Lowell
2569  Cian Medley               =  -1.44      405  |   -1.15 2734 |   -0.30 1953 |   -2.69 1842 |  East Carolina
2570  Brandon Arnold            =  -1.44      132  |   -1.54 2964 |   +0.09 1569 |  -11.18 2615 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Ace Talbert               =  -1.45      233  |   -1.01 2619 |   -0.43 2116 |  -16.00 2909 |  Gardner-Webb
2572  Abdullah Amzil            =  -1.45      199  |   -1.08 2670 |   -0.37 2044 |  -14.45 2836 |  Loyola Maryland
2573  Davee Flowers             =  -1.45      166  |   -0.20 1924 |   -1.25 2832 |  -15.62 2893 |  Western Ill.
2574  Jamil Miller              =  -1.45      313  |   -0.88 2522 |   -0.57 2250 |  -11.97 2676 |  Eastern Wash.
2575  Hermann Koffi             =  -1.46      119  |   -0.64 2310 |   -0.81 2488 |   -8.68 2405 |  App State
2576  Junseok Yeo               =  -1.46      226  |   -2.07 3154 |   +0.62  974 |   +6.74  978 |  Seattle U
2577  Elton Smith               =  -1.46      128  |   -0.81 2458 |   -0.65 2339 |   -8.45 2375 |  ETSU
2578  Andrew Urosevic           =  -1.46      102  |   -0.90 2539 |   -0.56 2233 |  -13.81 2790 |  Lehigh
2579  Tyler Kropp               =  -1.46      242  |   -2.20 3182 |   +0.75  867 |   -8.11 2356 |  Washington St.
2580  Halon Rawlins             =  -1.46      271  |   -0.84 2488 |   -0.62 2308 |   -2.35 1821 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Fontaine Williams, Jr.    =  -1.46      332  |   -1.05 2646 |   -0.42 2094 |  -12.58 2715 |  Southeast Mo. St.
2582  Larry Hughes II           =  -1.46      275  |   -1.66 3016 |   +0.20 1426 |  -10.19 2538 |  Sacramento St.
2583  Antonio Shannon           =  -1.47      220  |   -0.26 1979 |   -1.21 2811 |   -8.60 2395 |  Grambling
2584  Gianni Cobb               =  -1.47      315  |   -1.89 3094 |   +0.43 1174 |   -8.13 2357 |  SIUE
2585  Quante Berry              =  -1.47      344  |   -0.18 1910 |   -1.28 2858 |   +1.10 1489 |  Lamar University
2586  Mykolaus Ivanauskas       =  -1.47      150  |   -1.17 2750 |   -0.30 1956 |   -5.48 2096 |  NIU
2587  Xavier Abreu              =  -1.47      275  |   -0.27 1998 |   -1.20 2800 |   -3.41 1906 |  Col. of Charleston
2588  Trey Perry                =  -1.48      385  |   -0.92 2554 |   -0.56 2234 |   -6.40 2184 |  Coastal Carolina
2589  Jayden Wright             =  -1.48      255  |   -0.74 2405 |   -0.73 2411 |  -16.63 2940 |  Eastern Ill.
2590  Justin Menard             =  -1.48      248  |   -0.66 2327 |   -0.82 2493 |   -2.28 1815 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Tom Beattie               =  -1.48      184  |   +0.01 1674 |   -1.49 2970 |   -9.77 2500 |  UC San Diego
2592  Langston Hackworth        =  -1.48      113  |   -0.64 2309 |   -0.84 2513 |  -15.51 2887 |  Presbyterian
2593  Ryan Abelman              =  -1.48      331  |   +0.69 1006 |   -2.18 3185 |  -13.56 2773 |  Northern Ariz.
2594  Ethan Duncan              =  -1.49      241  |   -0.65 2311 |   -0.84 2516 |   -8.81 2413 |  California Baptist
2595  De'Undrae Perteete        =  -1.49      198  |   -1.08 2665 |   -0.41 2084 |   -9.83 2507 |  UC Riverside
2596  Dehrio McCaskill          =  -1.49      241  |   -0.96 2580 |   -0.53 2204 |   -8.49 2380 |  SIUE
2597  Kam Martin                =  -1.49      359  |   -0.32 2046 |   -1.17 2776 |   -6.89 2223 |  Denver
2598  Ladji Dembele             =  -1.49      209  |   -0.18 1901 |   -1.31 2879 |   -9.63 2487 |  Washington St.
2599  Chris Lockett Jr.         =  -1.50      383  |   -0.26 1990 |   -1.23 2824 |   -5.86 2136 |  Jacksonville St.
2600  Iverson King              =  -1.50      179  |   -0.44 2152 |   -1.06 2704 |  -10.71 2583 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Chip Brunt                =  -1.50      108  |   -1.43 2915 |   -0.07 1740 |  -23.38 3149 |  Jackson St.
2602  Leandro Gysel             =  -1.50      308  |   -1.36 2870 |   -0.14 1801 |  -11.81 2665 |  Le Moyne
2603  John Awoke                =  -1.50      156  |   -0.07 1786 |   -1.43 2937 |  -11.25 2621 |  Morgan St.
2604  Malik Johnson             =  -1.50      114  |   -0.47 2177 |   -1.03 2677 |  -17.73 2993 |  Idaho St.
2605  Bobby Cannon              =  -1.51      214  |   -0.74 2401 |   -0.76 2449 |  -27.96 3209 |  Alcorn
2606  Roger Fabrega Urpina      =  -1.51      392  |   -0.04 1744 |   -1.47 2964 |   -1.51 1729 |  Fresno St.
2607  Rashaad Williams          =  -1.51      275  |   -1.10 2696 |   -0.41 2087 |   -5.38 2090 |  Ga. Southern
2608  Justin Payne              =  -1.52      109  |   -1.37 2884 |   -0.15 1805 |  -17.96 3003 |  Morehead St.
2609  Lyndell Buckingham Jr.    =  -1.53      183  |   -0.31 2032 |   -1.22 2816 |  -20.63 3090 |  Jacksonville
2610  Abdou Khadre Kébé         =  -1.53      392  |   -1.21 2778 |   -0.32 1977 |  -12.56 2712 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Isaiah Campbell-Finch     =  -1.53      180  |   -0.62 2299 |   -0.91 2572 |   -6.78 2218 |  Samford
2612  Miles Mitchell            =  -1.53      117  |   -1.69 3034 |   +0.16 1476 |  -18.09 3011 |  Norfolk St.
2613  Dylan Anderson            =  -1.54      127  |   -0.77 2431 |   -0.77 2455 |  -21.69 3115 |  Northern Ariz.
2614  Jerry Ashley Jr.          =  -1.55      281  |   -1.19 2766 |   -0.35 2017 |   -9.52 2477 |  Navy
2615  Marcus Banks              =  -1.55      312  |   -1.16 2742 |   -0.39 2074 |  -12.02 2678 |  The Citadel
2616  Camarion Bead             =  -1.55      111  |   -1.01 2618 |   -0.54 2221 |  -15.87 2906 |  Central Ark.
2617  Naas Cunningham           =  -1.55      254  |   -0.59 2279 |   -0.96 2616 |   -7.70 2306 |  Jacksonville St.
2618  Vasileious Pourlidas      =  -1.55      217  |   +0.79  930 |   -2.34 3207 |   -6.55 2197 |  N.C. A&T
2619  Michael Montano           =  -1.55      148  |   -0.45 2164 |   -1.10 2729 |  -18.28 3018 |  Southern Miss.
2620  Noah Collier              =  -1.56      287  |   -0.62 2302 |   -0.93 2595 |   -7.17 2248 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Tyrese Lacey              =  -1.56      241  |   -0.36 2082 |   -1.20 2803 |   -9.87 2510 |  Little Rock
2622  Mobi Ikegwuruka           =  -1.56      165  |   -0.39 2118 |   -1.17 2773 |  -10.78 2592 |  Troy
2623  Bukky Oboye               =  -1.57      221  |   -0.05 1764 |   -1.51 2977 |   +4.20 1222 |  Auburn
2624  Miikka Muurinen           =  -1.57      229  |   -0.15 1874 |   -1.42 2932 |   +4.57 1194 |  Arkansas
2625  Marcus Wilson             =  -1.57      276  |   -0.75 2413 |   -0.82 2498 |  -10.28 2545 |  Sacramento St.
2626  Nate Guerengomba          =  -1.57      206  |   -0.03 1723 |   -1.55 2994 |  -17.65 2987 |  Quinnipiac
2627  Reece Robinson            =  -1.57      181  |   -0.04 1739 |   -1.54 2991 |   -5.56 2109 |  North Texas
2628  Doyel Cockrill III        =  -1.58      349  |   -1.00 2608 |   -0.58 2254 |  -11.79 2663 |  Nicholls
2629  Parrish Edmond, Jr.       =  -1.58      210  |   +0.23 1457 |   -1.81 3097 |   -3.63 1930 |  Siena
2630  Joe Hurlburt              =  -1.58      318  |   -0.01 1697 |   -1.57 3008 |  -12.89 2730 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Delyle Williams           =  -1.58      227  |   -0.67 2340 |   -0.92 2578 |  -19.85 3069 |  Jackson St.
2632  Eddie Placer              =  -1.58      306  |   -0.02 1714 |   -1.57 3006 |   -7.58 2297 |  North Florida
2633  Collin Kuhl               =  -1.59      220  |   +0.58 1116 |   -2.17 3184 |  -20.46 3082 |  Stetson
2634  Antoine Shannon           =  -1.59      152  |   -0.95 2574 |   -0.64 2329 |  -14.44 2835 |  Grambling
2635  Yesan Warren              =  -1.60      157  |   -1.17 2747 |   -0.43 2106 |  -14.75 2849 |  Southern Ind.
2636  Will Mortimore            =  -1.60      152  |   +0.20 1476 |   -1.80 3094 |   -8.48 2378 |  Col. of Charleston
2637  Vinny Sigona              =  -1.61      261  |   -0.70 2370 |   -0.90 2566 |  -18.84 3036 |  Canisius
2638  Dan Civello               =  -1.61      158  |   +0.02 1664 |   -1.62 3035 |   -7.84 2328 |  Dartmouth
2639  Armonii Benjamin          =  -1.61      105  |   -0.77 2432 |   -0.84 2509 |  -29.85 3226 |  Southern U.
2640  Parby Kabamba             =  -1.61      133  |   -0.46 2169 |   -1.15 2762 |  -13.02 2742 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Tycen McDaniels           =  -1.61      228  |   -0.81 2461 |   -0.80 2479 |   -9.04 2425 |  UT Arlington
2642  Declan Ryan               =  -1.61      151  |   -0.48 2184 |   -1.13 2752 |  -18.56 3029 |  Holy Cross
2643  Latif Diouf               =  -1.61      255  |   -0.55 2246 |   -1.06 2703 |   -3.63 1932 |  Kent St.
2644  Zion Stanford             =  -1.62      348  |   -1.12 2707 |   -0.50 2174 |   -1.15 1701 |  Towson
2645  Ryan Tolliver             =  -1.62      206  |   -0.83 2484 |   -0.79 2460 |  -10.70 2582 |  Northern Ky.
2646  Daniil Glazkov            =  -1.62      113  |   -1.52 2957 |   -0.11 1774 |  -13.90 2795 |  Vermont
2647  Stephen Williams          =  -1.63      302  |   +0.18 1489 |   -1.81 3098 |   -6.13 2151 |  South Alabama
2648  Clayton Mpiana            =  -1.63      177  |   -0.52 2218 |   -1.10 2730 |  -16.66 2945 |  Montana
2649  Trevor Best               =  -1.63      343  |   -1.07 2659 |   -0.56 2237 |   -3.38 1902 |  East Carolina
2650  Jordan Mathews            =  -1.63      181  |   -1.29 2826 |   -0.34 2004 |  -13.49 2765 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Darryl Simmons II         =  -1.63      111  |   -0.70 2373 |   -0.92 2585 |   -4.97 2054 |  Villanova
2652  Kyle Grill                =  -1.63      155  |   -1.91 3098 |   +0.28 1339 |   -8.53 2387 |  Bradley
2653  Amont'e Allen-Johnson     =  -1.63      347  |   -0.23 1956 |   -1.40 2915 |  -10.75 2589 |  USC Upstate
2654  Gavin Welch               =  -1.63      318  |   -0.56 2253 |   -1.07 2710 |  -17.63 2986 |  Eastern Ill.
2655  Omer Hamama               =  -1.64      162  |   -0.37 2096 |   -1.26 2839 |  -14.30 2828 |  Eastern Ky.
2656  EJ King                   =  -1.64       99  |   -0.34 2059 |   -1.30 2869 |  -18.35 3022 |  North Ala.
2657  Jess Esso Essis           =  -1.64      312  |   -0.81 2463 |   -0.83 2502 |  -11.52 2641 |  Cal Poly
2658  Alfredo Addesa            =  -1.64      109  |   -0.48 2185 |   -1.16 2771 |  -15.60 2891 |  Lehigh
2659  Daniel Johnson            =  -1.64      310  |   -0.37 2092 |   -1.27 2851 |  -15.23 2873 |  Bethune-Cookman
2660  TJ.COPE                   =  -1.65      272  |   -1.41 2901 |   -0.24 1894 |   -8.79 2411 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Wyatt Triestman           =  -1.65      150  |   -1.72 3041 |   +0.07 1581 |  -13.33 2760 |  Maine
2662  Robbie Long III           =  -1.65      218  |   -1.36 2874 |   -0.28 1941 |  -12.32 2689 |  Loyola Maryland
2663  Marquintez Dixon          =  -1.65      159  |   -0.90 2537 |   -0.75 2435 |  -21.78 3119 |  Alabama St.
2664  Griffin Barrouk           =  -1.66      409  |   +0.99  773 |   -2.64 3240 |   -8.64 2399 |  Sacred Heart
2665  Greyson Uelmen            =  -1.66      359  |   -0.24 1967 |   -1.41 2925 |   -8.83 2414 |  UNI
2666  D'Andre Harrison          =  -1.66      207  |   -0.96 2581 |   -0.69 2386 |  -15.07 2866 |  Loyola Maryland
2667  Marcus Eaves              =  -1.66      204  |   +0.56 1127 |   -2.22 3193 |  -13.86 2793 |  Southeast Mo. St.
2668  Eze Wali                  =  -1.66      266  |   -0.11 1828 |   -1.55 2998 |   -8.59 2392 |  West Florida
2669  Joshua Ingram             =  -1.66      304  |   -0.28 2007 |   -1.38 2908 |   -7.82 2324 |  Lehigh
2670  Rashaad Davis             =  -1.66      295  |   +0.01 1669 |   -1.68 3055 |  -15.09 2867 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Camaren Sparrow           =  -1.66      379  |   -1.49 2949 |   -0.17 1825 |  -16.80 2956 |  Coppin St.
2672  Malek Archie              =  -1.66      133  |   -0.99 2602 |   -0.68 2369 |  -20.47 3083 |  Lindenwood
2673  Jayden Hastings           =  -1.67      104  |   -1.27 2814 |   -0.39 2072 |   -2.29 1817 |  Cincinnati
2674  Zach Matulu               =  -1.67      334  |   -0.62 2297 |   -1.05 2690 |  -10.43 2554 |  UAlbany
2675  Charles Barnes            =  -1.67      216  |   -0.70 2365 |   -0.97 2619 |  -11.91 2671 |  UNC Greensboro
2676  Jeremiah Hammond          =  -1.67      211  |   +0.16 1528 |   -1.83 3104 |  -13.51 2767 |  Northern Colo.
2677  Sidi Gueye                =  -1.67      186  |   +0.04 1649 |   -1.71 3065 |   -2.70 1843 |  Santa Clara
2678  Kade Speckman             =  -1.67      127  |   -1.32 2840 |   -0.36 2026 |  -17.90 2999 |  Indiana St.
2679  Mike Evbagharu            =  -1.67      275  |   -0.26 1981 |   -1.42 2927 |  -13.12 2750 |  North Ala.
2680  Kaan Onat                 =  -1.68      179  |   -1.25 2797 |   -0.43 2113 |   -7.08 2239 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Logan Threatt             =  -1.68      151  |   -0.58 2265 |   -1.10 2727 |  -11.98 2677 |  Denver
2682  Brady Kennison            =  -1.68      110  |   -0.37 2095 |   -1.31 2875 |  -16.29 2925 |  Idaho
2683  Matar Diop                =  -1.68      121  |   -1.03 2637 |   -0.65 2335 |  -20.43 3081 |  Lindenwood
2684  Spencer Elliott           =  -1.68      149  |   -1.12 2713 |   -0.56 2238 |   -2.04 1791 |  UNCW
2685  Hunter Caldwell           =  -1.68      230  |   -0.49 2187 |   -1.20 2795 |  -12.70 2721 |  Northern Colo.
2686  Damarion Bonds            =  -1.69      215  |   -0.93 2565 |   -0.76 2439 |  -21.01 3101 |  Alabama St.
2687  Yvens Paul                =  -1.69      188  |   -0.68 2349 |   -1.01 2662 |  -15.00 2859 |  Eastern Ky.
2688  Jah'Likai King            =  -1.69      378  |   +0.41 1274 |   -2.10 3170 |   -9.25 2451 |  Little Rock
2689  Caden Harris              =  -1.70      241  |   -0.83 2476 |   -0.87 2544 |  -13.67 2785 |  North Ala.
2690  Kjay Bradley              =  -1.70      316  |   -1.18 2754 |   -0.52 2193 |   -1.28 1709 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Clarence Payia            =  -1.70      115  |   -0.84 2491 |   -0.85 2531 |  -14.23 2823 |  Green Bay
2692  Michael Parrotta          =  -1.70      167  |   -1.30 2837 |   -0.40 2076 |  -15.79 2902 |  Quinnipiac
2693  Curtis Stinson Jr.        =  -1.70      282  |   -1.35 2862 |   -0.35 2021 |  -14.52 2841 |  Cleveland St.
2694  Nelson Lamizana           =  -1.71      101  |   -1.07 2664 |   -0.63 2316 |  -28.70 3214 |  Coppin St.
2695  Justin Redmond            =  -1.71      344  |   -0.52 2212 |   -1.20 2796 |  -12.55 2709 |  West Ga.
2696  Isaiah Alexander          =  -1.71      332  |   -0.54 2230 |   -1.18 2782 |   -6.91 2226 |  West Florida
2697  Rokas Zilys               =  -1.72      204  |   -0.29 2017 |   -1.42 2933 |   -7.94 2337 |  VMI
2698  Ahmed Nedal Abdelrahman   =  -1.72      194  |   -0.08 1800 |   -1.64 3040 |  -21.88 3122 |  Texas Southern
2699  Jalik Dunkley             =  -1.72      310  |   -0.91 2549 |   -0.81 2486 |  -13.37 2763 |  Robert Morris
2700  Ryan Bewley               =  -1.72      223  |   -1.18 2755 |   -0.55 2223 |  -17.56 2984 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Fazl Oshodi               =  -1.72      179  |   -0.66 2322 |   -1.07 2706 |   -4.23 1992 |  Marshall
2702  Jaden Vance               =  -1.72      161  |   +0.09 1590 |   -1.82 3100 |  -13.61 2780 |  UC San Diego
2703  Ismail Habib              =  -1.72      398  |   -1.22 2782 |   -0.51 2181 |  -14.48 2837 |  UIW
2704  Trey Simpson              =  -1.73      150  |   -1.58 2983 |   -0.15 1808 |   -7.97 2341 |  Kennesaw St.
2705  Semaj Carter              =  -1.73      118  |   -1.12 2718 |   -0.60 2284 |  -19.70 3063 |  Montana
2706  Derek Edmond              =  -1.73      366  |   -1.76 3051 |   +0.03 1622 |  -10.83 2594 |  USC Upstate
2707  Darius Carr               =  -1.73      143  |   -1.43 2917 |   -0.30 1960 |  -12.56 2713 |  UTRGV
2708  Bryce Eaton               =  -1.73      313  |   -1.92 3102 |   +0.18 1446 |   -9.31 2459 |  Saint Peter's
2709  Joven Dulay               =  -1.73      147  |   -0.44 2151 |   -1.30 2867 |  -15.70 2898 |  Idaho St.
2710  Cam Estevez               =  -1.74      273  |   -1.69 3027 |   -0.05 1705 |  -19.51 3058 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Sublime Gbiegba           =  -1.74      201  |   -0.27 1992 |   -1.47 2963 |   -9.20 2440 |  Vermont
2712  Jaylen Wharton            =  -1.74      127  |   -0.89 2531 |   -0.85 2522 |  -30.03 3228 |  Prairie View
2713  Robert Hinton             =  -1.74      344  |   -0.69 2360 |   -1.05 2686 |  -11.51 2639 |  Harvard
2714  Tyler Wagner              =  -1.74      233  |   -0.61 2293 |   -1.13 2749 |  -11.83 2668 |  North Dakota
2715  Matthew Hampton           =  -1.74      342  |   -0.95 2575 |   -0.79 2461 |   -0.49 1646 |  Chattanooga
2716  Caleb Cameron             =  -1.74      370  |   -0.80 2449 |   -0.95 2610 |  -23.78 3155 |  Mississippi Val.
2717  Miles Klapper             =  -1.74      330  |   +0.03 1652 |   -1.78 3085 |   -7.45 2281 |  Idaho
2718  Andre Ngomabie            =  -1.75      162  |   -1.15 2735 |   -0.60 2283 |  -11.91 2670 |  South Carolina St.
2719  Kyrell Shaw               =  -1.75      161  |   -0.26 1984 |   -1.49 2974 |  -14.15 2816 |  Morehead St.
2720  Bo Aldridge               =  -1.76      329  |   +0.36 1319 |   -2.11 3173 |  -11.52 2640 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Erik Oliver-Bush          =  -1.76      303  |   -2.96 3243 |   +1.20  529 |   -7.54 2291 |  New Hampshire
2722  Ziyade Ndancky            =  -1.76      220  |   -0.55 2241 |   -1.21 2814 |  -18.02 3008 |  ULM
2723  Jalen Calloway            =  -1.76      281  |   -0.45 2160 |   -1.31 2878 |  -16.27 2924 |  Eastern Ill.
2724  Kayden Fish               =  -1.76      144  |   -0.32 2040 |   -1.45 2951 |   -8.93 2423 |  Belmont
2725  Jayden Thomas             =  -1.76      195  |   -0.61 2294 |   -1.15 2764 |  -17.93 3002 |  UIW
2726  T'Johnn Brown             =  -1.77      136  |   -0.90 2547 |   -0.86 2535 |  -12.10 2683 |  UTRGV
2727  David Burnett             =  -1.77      320  |   -1.09 2687 |   -0.68 2366 |  -10.84 2595 |  Navy
2728  Kenneth Chime             =  -1.77      344  |   -0.31 2036 |   -1.46 2955 |  -13.59 2776 |  West Ga.
2729  Hussain Williams          =  -1.77      278  |   -1.48 2935 |   -0.29 1950 |  -18.01 3006 |  Coppin St.
2730  Trey Moss                 =  -1.77      217  |   +0.26 1429 |   -2.03 3155 |   -9.94 2518 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Duor Duor                 =  -1.77      236  |   -1.17 2745 |   -0.61 2285 |  -18.66 3032 |  N.C. Central
2732  Christian Winborne        =  -1.77      199  |   -0.36 2080 |   -1.42 2929 |  -12.40 2697 |  Nicholls
2733  Melvin Bell Jr.           =  -1.78      415  |   +0.39 1295 |   -2.17 3182 |   -8.29 2361 |  North Dakota St.
2734  Drew Harris               =  -1.78      319  |   -1.39 2895 |   -0.38 2060 |   -4.27 1994 |  Howard
2735  Jaden Slaughter           =  -1.78      326  |   -0.54 2238 |   -1.23 2826 |  -10.10 2528 |  Sacred Heart
2736  Rayzhon Bergersen         =  -1.78      161  |   -1.25 2799 |   -0.53 2201 |   +0.17 1586 |  Boise St.
2737  Jordan Blair              =  -1.78      139  |   -2.15 3171 |   +0.37 1228 |  -16.18 2919 |  Missouri St.
2738  Makhi Myles               =  -1.79      188  |   +0.25 1432 |   -2.04 3160 |  -21.55 3113 |  Stetson
2739  Nassim Mashhour           =  -1.79      440  |   +0.32 1360 |   -2.11 3172 |  -19.50 3057 |  Oakland
2740  Max Green                 =  -1.79      296  |   -0.95 2571 |   -0.85 2524 |   -3.73 1948 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Sean Griffin              =  -1.80      149  |   -0.74 2400 |   -1.06 2699 |  -14.30 2829 |  Navy
2742  Chris Tshibola            =  -1.80      281  |   -1.37 2875 |   -0.44 2118 |   -8.58 2390 |  Lehigh
2743  Darius Kane               =  -1.81      261  |   -1.26 2808 |   -0.54 2220 |  -19.00 3044 |  N.C. Central
2744  Mohamed Diakite           =  -1.81      389  |   +0.18 1502 |   -1.99 3153 |  -10.97 2604 |  East Texas A&M
2745  Gustav Knudsen            =  -1.81      307  |   -1.55 2972 |   -0.25 1908 |   -0.52 1649 |  San Francisco
2746  Evan Morton               =  -1.81      251  |   -0.93 2564 |   -0.88 2550 |  -14.34 2830 |  UMBC
2747  Fidel Rotta               =  -1.82      260  |   -0.18 1903 |   -1.64 3044 |   -9.25 2452 |  Niagara
2748  K'Jei Parker              =  -1.82      180  |   -1.53 2962 |   -0.29 1945 |   -9.74 2497 |  Ball St.
2749  Sadiku Ibine Ayo          =  -1.82      216  |   -0.74 2395 |   -1.08 2718 |   -8.53 2388 |  Iona
2750  Malik Olafioye            =  -1.82      162  |   -1.18 2758 |   -0.64 2323 |  -16.58 2937 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Matheo Coffi              =  -1.82      364  |   -1.24 2795 |   -0.58 2257 |  -11.77 2662 |  NJIT
2752  Aidan Losiewicz           =  -1.82      165  |   -0.23 1952 |   -1.60 3020 |  -15.01 2861 |  New Haven
2753  Uchenna Amene             =  -1.83      104  |   -1.28 2818 |   -0.55 2224 |  -18.91 3041 |  Central Mich.
2754  Anastasios Rozakeas       =  -1.83      161  |   -2.01 3136 |   +0.18 1457 |  -16.94 2960 |  Mount St. Mary's
2755  Brady Loughlin            =  -1.83      321  |   -1.48 2937 |   -0.35 2019 |   -4.61 2022 |  Brown
2756  Andrew Crawford           =  -1.83      275  |   -0.97 2587 |   -0.86 2534 |  -13.42 2764 |  Northern Colo.
2757  Andrej Acimovic           =  -1.84      219  |   -0.58 2263 |   -1.26 2836 |  -13.68 2786 |  Missouri St.
2758  Taj Bryant                =  -1.84      289  |   -2.95 3242 |   +1.11  607 |  -17.27 2971 |  Wagner
2759  David Simonovic           =  -1.85      226  |   -0.17 1891 |   -1.68 3058 |   -7.53 2289 |  Drexel
2760  Isaiah Dorceus            =  -1.85      180  |   -1.09 2685 |   -0.76 2445 |  -20.03 3073 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Jasteven Walker           =  -1.86      147  |   -2.03 3138 |   +0.17 1461 |  -23.59 3152 |  Alabama St.
2762  Jackson Furman            =  -1.86      363  |   -1.10 2700 |   -0.75 2430 |  -12.87 2729 |  Southeastern La.
2763  Noah Shelby               =  -1.86      313  |   +0.07 1616 |   -1.93 3136 |   -7.35 2273 |  UT Arlington
2764  Zion Wilburn              =  -1.86      153  |   -0.92 2559 |   -0.94 2599 |   -6.87 2221 |  Georgia St.
2765  Qadir Martin              =  -1.86      176  |   -0.52 2211 |   -1.34 2889 |   -7.48 2284 |  Fairfield
2766  Jayden Williams           =  -1.87      349  |   -1.57 2978 |   -0.30 1955 |  -12.59 2716 |  Bucknell
2767  Reece Hagy                =  -1.87      105  |   -1.26 2802 |   -0.61 2297 |  -13.03 2743 |  IU Indy
2768  Jeremy Nyakundi           =  -1.88      104  |   -1.47 2929 |   -0.41 2085 |  -35.04 3249 |  Ark.-Pine Bluff
2769  Dylan Warlick             =  -1.88      387  |   -0.35 2069 |   -1.53 2983 |  -15.75 2900 |  Weber St.
2770  Phoenix Gill              =  -1.88      253  |   -1.42 2911 |   -0.46 2136 |   -9.16 2438 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Cameron Simpson           =  -1.88      165  |   -1.31 2839 |   -0.57 2248 |  -17.41 2978 |  Nicholls
2772  Jordyn Buchanan           =  -1.89      199  |   -1.67 3018 |   -0.22 1875 |   -7.42 2277 |  East Carolina
2773  Ahmad Torrence            =  -1.89      130  |   -1.61 2994 |   -0.28 1939 |  -20.64 3091 |  Norfolk St.
2774  Jacob Wassler             =  -1.89      306  |   -0.06 1779 |   -1.83 3103 |   -9.76 2499 |  Bellarmine
2775  Cam Ryans                 =  -1.89      334  |   -1.23 2788 |   -0.66 2357 |   -7.55 2294 |  Austin Peay
2776  Josiah Davis              =  -1.90      325  |   -1.57 2980 |   -0.32 1985 |   -5.77 2129 |  CSUN
2777  Gavin Headings            =  -1.90      144  |   -0.36 2085 |   -1.54 2989 |  -18.35 3021 |  Cleveland St.
2778  Gio Sanford               =  -1.90      261  |   -1.58 2985 |   -0.32 1978 |  -14.26 2824 |  Southeastern La.
2779  Vasean Allette            =  -1.90      247  |   -1.03 2634 |   -0.87 2545 |  -16.06 2912 |  LIU
2780  Keith Richard             =  -1.90      367  |   -1.85 3081 |   -0.05 1708 |  -13.97 2802 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Mason Porter-Brown        =  -1.90      199  |   -1.08 2677 |   -0.82 2495 |   -9.25 2450 |  Fla. Atlantic
2782  Ben Eisendrath            =  -1.91      308  |   -0.94 2569 |   -0.96 2617 |  -11.70 2656 |  Harvard
2783  Wilguens Junior Exacte    =  -1.91      355  |   -0.97 2585 |   -0.94 2598 |  -14.20 2820 |  Mount St. Mary's
2784  Brendan Johnson           =  -1.91      470  |   -1.11 2701 |   -0.80 2478 |  -17.71 2991 |  Coppin St.
2785  Jake Lemelman             =  -1.91      442  |   -0.54 2235 |   -1.37 2904 |  -13.03 2744 |  Mercyhurst
2786  Quincy Allen              =  -1.91      347  |   -0.82 2470 |   -1.09 2725 |  -13.49 2766 |  Southeastern La.
2787  DJ Daniel                 =  -1.92      175  |   -1.09 2679 |   -0.83 2504 |  -16.62 2939 |  Gardner-Webb
2788  Lucius Gibson-Savadel     =  -1.92      323  |   -2.09 3158 |   +0.17 1465 |  -25.28 3176 |  UMES
2789  Max Gaspa                 =  -1.92      245  |   -1.12 2708 |   -0.80 2477 |   -8.32 2364 |  Bradley
2790  Ethan Blackmon            =  -1.92      166  |   -1.94 3114 |   +0.02 1643 |   -7.32 2267 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  DaJohn Craig              =  -1.93      150  |   -1.19 2765 |   -0.73 2412 |  -12.96 2736 |  Coastal Carolina
2792  Cam Lowe                  =  -1.93      334  |   +1.45  494 |   -3.38 3265 |   -9.44 2474 |  Wofford
2793  Kevin McCarthy            =  -1.93      204  |   -0.03 1726 |   -1.90 3125 |  -15.25 2877 |  Army West Point
2794  Ezenwa Nwakamma           =  -1.93      197  |   -0.57 2259 |   -1.36 2894 |  -15.58 2890 |  LSU New Orleans
2795  Emil Skytta               =  -1.93      155  |   -1.63 3002 |   -0.31 1964 |  -12.10 2682 |  Portland St.
2796  Cameron Wallace           =  -1.94      298  |   -0.22 1945 |   -1.72 3071 |  -11.75 2660 |  Southern Miss.
2797  Daeshun Ruffin            =  -1.94      270  |   -2.21 3185 |   +0.27 1350 |  -25.31 3178 |  Jackson St.
2798  Cam Amboree               =  -1.94      219  |   +0.18 1503 |   -2.12 3175 |  -24.97 3172 |  Southern U.
2799  Brandon McCreesh          =  -1.94      382  |   -1.63 3004 |   -0.31 1973 |  -16.65 2943 |  UIW
2800  Nedas Cholevinskas        =  -1.94      106  |   -1.11 2703 |   -0.83 2505 |  -18.97 3043 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Jalyn Patterson           =  -1.95      352  |   -2.17 3177 |   +0.23 1400 |  -12.17 2686 |  USC Upstate
2802  Raysean Johnson           =  -1.95      143  |   -1.35 2859 |   -0.60 2282 |  -18.61 3030 |  FDU
2803  JaJuan Nicholls           =  -1.95      219  |   -1.37 2881 |   -0.58 2253 |  -15.33 2879 |  Southern Utah
2804  Baasil Saunders           =  -1.95      289  |   -2.34 3204 |   +0.39 1200 |  -18.52 3028 |  Coppin St.
2805  Aaron Bliss               =  -1.95      124  |   -0.68 2352 |   -1.27 2852 |  -19.70 3065 |  Utah Tech
2806  Devin Brown               =  -1.95      176  |   -2.20 3181 |   +0.25 1381 |  -17.93 3001 |  Alabama A&M
2807  Ky Pernell                =  -1.95      124  |   -0.40 2120 |   -1.56 3004 |   +0.93 1514 |  Texas St.
2808  Caleb Crawford            =  -1.96      206  |   -0.49 2192 |   -1.46 2960 |  -11.66 2653 |  Maine
2809  Malachi Brown             =  -1.96      268  |   -1.42 2907 |   -0.54 2218 |  -11.96 2675 |  Western Caro.
2810  Hunter Adam               =  -1.96      445  |   -0.34 2060 |   -1.62 3034 |   -7.20 2253 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Darrion Baker             =  -1.97      219  |   -1.56 2975 |   -0.40 2080 |  -10.78 2591 |  SIUE
2812  Marcus Hall               =  -1.97      420  |   +0.33 1349 |   -2.29 3200 |   -6.12 2149 |  Green Bay
2813  Kevin Stubblefield Jr     =  -1.97      251  |   -2.24 3189 |   +0.28 1345 |  -12.92 2733 |  Missouri St.
2814  David Jevtic              =  -1.97      338  |   -0.21 1936 |   -1.76 3078 |  -13.30 2759 |  FDU
2815  KJ Garris Jr              =  -1.97      278  |   -0.34 2062 |   -1.63 3036 |  -16.48 2934 |  Robert Morris
2816  Dywane Chess              =  -1.97      330  |   -1.49 2945 |   -0.48 2150 |  -10.02 2524 |  Marist
2817  James Evans Jr.           =  -1.97      111  |   -2.21 3183 |   +0.24 1391 |  -18.95 3042 |  UC Riverside
2818  Maguire Mitchell          =  -1.97      357  |   -1.90 3095 |   -0.08 1741 |  -10.10 2531 |  Indiana St.
2819  Micah Davis               =  -1.98       99  |   -0.96 2582 |   -1.01 2658 |  -28.27 3211 |  Winthrop
2820  Adam Boyd                 =  -1.98      313  |   -1.66 3013 |   -0.32 1976 |   -2.29 1818 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Kameron Tinsley           =  -1.98      323  |   -0.60 2289 |   -1.38 2906 |   -3.31 1893 |  IU Indy
2822  Jaylen Robinson           =  -1.98      334  |   -0.79 2448 |   -1.19 2788 |   -9.20 2441 |  Sacred Heart
2823  Cole Edelen               =  -1.98      145  |   -1.90 3096 |   -0.08 1746 |   -5.24 2074 |  Fairfield
2824  Ace Flagg                 =  -1.98      367  |   -1.59 2991 |   -0.39 2065 |  -10.58 2568 |  Maine
2825  Isaac Johnson             =  -1.99      163  |   -1.37 2877 |   -0.62 2302 |   -9.55 2480 |  Manhattan
2826  Seth Brown                =  -1.99      286  |   -1.49 2941 |   -0.50 2176 |  -17.78 2995 |  Gardner-Webb
2827  Daylon Dickerson          =  -1.99      255  |   -0.99 2605 |   -0.99 2645 |   -9.64 2490 |  West Florida
2828  Kaden Brown               =  -1.99      300  |   -1.94 3108 |   -0.05 1713 |  -12.78 2726 |  Southern Ind.
2829  Nathan Amoran             =  -1.99      270  |   -1.57 2979 |   -0.42 2097 |  -15.02 2863 |  Idaho St.
2830  Riley Fox                 =  -1.99      326  |   -1.45 2927 |   -0.54 2213 |   -9.20 2442 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Petar Ivancic             =  -2.00      143  |   -1.50 2951 |   -0.49 2166 |   -6.47 2187 |  CSU Bakersfield
2832  Finley Sheridan           =  -2.00      106  |   -1.42 2909 |   -0.58 2251 |  -26.28 3190 |  Stetson
2833  Dionte Neal               =  -2.00      328  |   -0.36 2088 |   -1.64 3041 |  -11.24 2620 |  UNC Greensboro
2834  Terrence Hampton Jr.      =  -2.01      201  |   -1.08 2673 |   -0.93 2589 |  -22.93 3140 |  Alabama St.
2835  Kedrick Osby              =  -2.01      310  |   -0.86 2503 |   -1.16 2767 |  -13.77 2789 |  LSU New Orleans
2836  Myles Parker              =  -2.01      169  |   -1.79 3061 |   -0.22 1882 |  -11.28 2624 |  Marist
2837  Tsvet Sotirov             =  -2.02      117  |   -0.90 2540 |   -1.12 2739 |  -14.02 2805 |  Ga. Southern
2838  Andre Wright Jr.          =  -2.02      399  |   -0.64 2307 |   -1.39 2911 |   -6.72 2210 |  Campbell
2839  Jaxon Olvera              =  -2.02      414  |   -1.37 2876 |   -0.66 2347 |   -7.43 2279 |  Portland
2840  Luke Hunger               =  -2.03      220  |   +0.05 1630 |   -2.08 3166 |   +0.84 1525 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Trevion LaBeaux           =  -2.03      199  |   +0.17 1514 |   -2.20 3189 |   -5.69 2125 |  Western Ky.
2842  Tanner Thomas             =  -2.04      307  |   -1.42 2910 |   -0.62 2299 |  -10.54 2559 |  Hofstra
2843  Andrija Radojevic         =  -2.04      137  |   -0.49 2194 |   -1.55 2996 |  -17.22 2970 |  North Dakota
2844  Kaleb Myers               =  -2.04       99  |   -1.62 3001 |   -0.42 2099 |  -21.33 3108 |  New Hampshire
2845  Jacob Huggins             =  -2.05      209  |   -0.89 2530 |   -1.16 2770 |   -7.32 2265 |  Princeton
2846  Greg Grays Jr.            =  -2.05      133  |   -0.98 2591 |   -1.08 2716 |  -21.75 3118 |  Detroit Mercy
2847  Ty Tabales                =  -2.06      269  |   -0.51 2203 |   -1.55 2999 |  -11.33 2626 |  Bryant
2848  Desmond Williams          =  -2.06      114  |   -1.38 2886 |   -0.68 2372 |  -13.57 2775 |  South Alabama
2849  Macarhy Morris            =  -2.06      366  |   -0.82 2467 |   -1.25 2830 |  -14.55 2842 |  Idaho St.
2850  Austin Ball               =  -2.06      231  |   -1.69 3030 |   -0.37 2047 |  -12.99 2741 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Tim Walker                =  -2.07      251  |   -1.89 3093 |   -0.17 1830 |  -13.85 2792 |  New Haven
2852  All Wright                =  -2.07      350  |   -0.78 2436 |   -1.29 2863 |   -3.46 1914 |  LMU (CA)
2853  Abdou Yadd                =  -2.07      267  |   -0.66 2330 |   -1.41 2924 |  -13.05 2745 |  Sacred Heart
2854  Kyle Morgan               =  -2.07      250  |   -0.86 2510 |   -1.21 2813 |  -13.92 2796 |  Winthrop
2855  Mike Loughnane            =  -2.07      419  |   -0.60 2286 |   -1.48 2965 |   -6.37 2177 |  Northeastern
2856  Jalen StClair             =  -2.08      146  |   -1.66 3011 |   -0.42 2103 |  -11.20 2618 |  Delaware St.
2857  David Simon               =  -2.08      157  |   -1.14 2727 |   -0.94 2602 |  -19.48 3056 |  West Ga.
2858  Derrian Ford              =  -2.08      394  |   -0.05 1765 |   -2.03 3157 |   -3.70 1943 |  Temple
2859  Christian Thompson        =  -2.09      161  |   -1.82 3070 |   -0.27 1923 |  -17.20 2967 |  Missouri St.
2860  Isaac Ondekane            =  -2.09      245  |   -0.72 2383 |   -1.37 2901 |  -14.84 2854 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Dylan Veillette           =  -2.09      116  |   -0.84 2487 |   -1.26 2834 |  -17.49 2980 |  Merrimack
2862  Deshawn Jean-Charles      =  -2.09      232  |   -0.88 2523 |   -1.22 2818 |  -17.98 3004 |  LIU
2863  Tamaje Izuagbe            =  -2.09      165  |   -0.20 1935 |   -1.89 3122 |  -12.41 2699 |  Purdue Fort Wayne
2864  Jon Mani                  =  -2.10      285  |   -1.99 3130 |   -0.10 1771 |  -12.43 2701 |  UNC Greensboro
2865  Redd Thompson Jr.         =  -2.10      403  |   -1.11 2704 |   -0.99 2634 |  -13.61 2779 |  Mount St. Mary's
2866  Emmett Marquardt          =  -2.10      309  |   -1.38 2885 |   -0.73 2403 |  -13.13 2752 |  Eastern Wash.
2867  Quaran McPherson          =  -2.10      183  |   -1.18 2757 |   -0.92 2586 |  -18.84 3037 |  ULM
2868  Diego Roman               =  -2.11      237  |   -1.62 3000 |   -0.49 2155 |   -8.83 2415 |  South Alabama
2869  Landren Blocker           =  -2.11      165  |   -1.47 2931 |   -0.64 2324 |  -19.70 3064 |  Southeast Mo. St.
2870  Jean Paul Ndong           =  -2.11      132  |   -1.02 2632 |   -1.09 2723 |  -20.89 3099 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Truman Byrne              =  -2.12      300  |   -0.73 2388 |   -1.39 2913 |  -14.66 2847 |  Lipscomb
2872  Mike Williams             =  -2.12      359  |   -2.02 3137 |   -0.10 1767 |  -23.19 3143 |  Jackson St.
2873  Keon Mitchell             =  -2.12      156  |   -1.59 2988 |   -0.54 2210 |  -22.60 3133 |  Norfolk St.
2874  Rajan Roberts             =  -2.12      170  |   -0.81 2466 |   -1.31 2876 |   -3.40 1905 |  Valparaiso
2875  Victor Vanderstraeten     =  -2.13      445  |   -1.15 2738 |   -0.98 2630 |  -12.50 2706 |  NJIT
2876  Darren Williams           =  -2.13      286  |   -1.68 3026 |   -0.45 2125 |   -6.77 2215 |  FGCU
2877  KJ Tenner                 =  -2.13      345  |   -0.59 2276 |   -1.54 2993 |   -7.32 2266 |  UTSA
2878  Je'kel Cotton             =  -2.14      126  |   +0.05 1636 |   -2.18 3186 |  -22.75 3135 |  Detroit Mercy
2879  Daniel Michelini-Jackson  =  -2.14      317  |   -1.09 2684 |   -1.05 2689 |   -8.43 2373 |  A&M-Corpus Christi
2880  Connor Dick               =  -2.14      104  |   -1.62 2999 |   -0.52 2199 |  -24.21 3163 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Niko Bundalo              =  -2.15      195  |   -0.89 2533 |   -1.25 2833 |  -12.97 2737 |  UT Arlington
2882  Jasiah Cannady            =  -2.15      326  |   -1.70 3035 |   -0.45 2129 |   -6.75 2211 |  UMass Lowell
2883  Miles Rose                =  -2.15      217  |   +0.83  902 |   -2.97 3256 |  -11.16 2613 |  UAlbany
2884  Alex Chaikin              =  -2.15      188  |   +0.50 1171 |   -2.65 3241 |  -13.92 2797 |  UC San Diego
2885  Cayden Ward               =  -2.15      209  |   +0.22 1467 |   -2.37 3209 |  -17.21 2968 |  Cal Poly
2886  Jayden Joseph             =  -2.15      174  |   -1.76 3050 |   -0.39 2073 |  -25.06 3174 |  Florida A&M
2887  Wyatt Nausadis            =  -2.15      263  |   -1.68 3021 |   -0.48 2147 |   -8.52 2382 |  American
2888  Ace Meeks                 =  -2.16      191  |   -1.85 3079 |   -0.31 1971 |   -2.11 1796 |  James Madison
2889  Josh Dixon                =  -2.16      230  |   +0.38 1306 |   -2.54 3233 |   -8.41 2371 |  Ga. Southern
2890  Kaden Rickard             =  -2.16      157  |   -1.10 2698 |   -1.06 2701 |   -5.28 2080 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Rontavious Blackshear     =  -2.16      151  |   -1.28 2817 |   -0.88 2551 |  -15.11 2868 |  Niagara
2892  Isaiah Coleman            =  -2.16      190  |   +0.06 1624 |   -2.22 3194 |  -10.55 2563 |  UTSA
2893  Jacob Daniels             =  -2.16      340  |   -0.70 2361 |   -1.47 2962 |   -8.14 2358 |  Wofford
2894  Jamias Ferere             =  -2.17      201  |   +0.47 1204 |   -2.64 3239 |  -19.41 3053 |  Gardner-Webb
2895  Mark Lavrenov             =  -2.17      241  |   -1.96 3120 |   -0.21 1870 |  -12.10 2681 |  New Mexico St.
2896  Aleksa Ristic             =  -2.17      187  |   -0.77 2429 |   -1.40 2920 |   -9.95 2520 |  Belmont
2897  Collin Tanner             =  -2.18      134  |   -1.19 2760 |   -0.99 2642 |   -7.70 2308 |  Richmond
2898  Xander Wedlow             =  -2.18      167  |   -1.59 2987 |   -0.59 2269 |  -23.61 3153 |  Texas Southern
2899  Sayed Sayed               =  -2.18      142  |   -2.59 3226 |   +0.42 1179 |  -24.51 3167 |  Texas Southern
2900  Daye Kaba                 =  -2.18      126  |   -0.78 2439 |   -1.40 2918 |  -18.14 3014 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Isaiah Griffin            =  -2.18      350  |   -1.14 2729 |   -1.05 2687 |  -23.31 3146 |  UMES
2902  Dom Clay                  =  -2.19      221  |   -2.01 3134 |   -0.18 1836 |  -13.95 2800 |  Lindenwood
2903  Jordan Wright             =  -2.19      101  |   -1.88 3089 |   -0.31 1968 |  -12.60 2717 |  Eastern Mich.
2904  Cal Furnish               =  -2.19      289  |   -0.83 2485 |   -1.36 2893 |  -10.73 2587 |  Oral Roberts
2905  Keith McKnight            =  -2.19      374  |   -0.59 2282 |   -1.60 3019 |  -12.57 2714 |  Quinnipiac
2906  Elijah Kelly              =  -2.19      205  |   -2.14 3169 |   -0.05 1707 |   -8.86 2417 |  Longwood
2907  William Kassi             =  -2.20      176  |   -0.40 2121 |   -1.80 3093 |  -25.75 3185 |  Oakland
2908  Ja'Corey Robinson         =  -2.20      275  |   -2.11 3164 |   -0.09 1751 |  -12.08 2680 |  Radford
2909  Sean Morgan               =  -2.21      217  |   -0.15 1877 |   -2.06 3163 |  -20.69 3093 |  Stetson
2910  Tyler Mrus                =  -2.21      321  |   -0.68 2356 |   -1.53 2984 |  -13.30 2758 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Danilo Jovanovich         =  -2.22      371  |   +0.29 1395 |   -2.50 3226 |  -15.99 2908 |  Milwaukee
2912  Lohan Stephane Djiya      =  -2.22      189  |   -2.27 3195 |   +0.06 1601 |  -20.77 3097 |  Chicago St.
2913  Akira Jacobs              =  -2.22      234  |   -0.70 2362 |   -1.52 2980 |   -1.79 1760 |  Fordham
2914  KJ Greene                 =  -2.22      432  |   -0.81 2464 |   -1.41 2923 |   -2.46 1826 |  Tulane
2915  Corey Caulker             =  -2.22      292  |   -0.41 2132 |   -1.81 3096 |   -4.21 1991 |  FIU
2916  Mason Blackwood           =  -2.22      186  |   -0.91 2548 |   -1.32 2881 |   -4.03 1969 |  St. Bonaventure
2917  Zoumana Traore            =  -2.23      303  |   -3.26 3254 |   +1.03  653 |  -13.53 2769 |  New Haven
2918  Chandler Thomas           =  -2.23      118  |   -0.64 2306 |   -1.60 3021 |  -26.71 3198 |  N.C. Central
2919  Mason Abittan             =  -2.24      295  |   -0.55 2243 |   -1.69 3060 |  -15.50 2886 |  Weber St.
2920  Justyn Fernandez          =  -2.24      243  |   -1.43 2914 |   -0.81 2491 |   -5.58 2111 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Josh Pickett              =  -2.24      267  |   -2.38 3210 |   +0.14 1497 |  -16.00 2910 |  LIU
2922  Ty Bevins                 =  -2.24      304  |   -0.31 2030 |   -1.93 3139 |  -17.67 2988 |  Rider
2923  Anthony Breland           =  -2.25      212  |   -1.07 2663 |   -1.17 2777 |  -16.99 2961 |  Southern Utah
2924  Davis Bynum               =  -2.25      169  |   -1.51 2954 |   -0.74 2416 |  -28.49 3212 |  Prairie View
2925  Justas Stonkus            =  -2.25      297  |   -0.33 2051 |   -1.92 3131 |   -9.70 2493 |  California Baptist
2926  Bradley Ballinger         =  -2.25      103  |   -0.32 2044 |   -1.93 3137 |  -21.81 3120 |  New Haven
2927  Atuka Bakhtadze           =  -2.25      206  |   -0.84 2493 |   -1.41 2921 |   -7.23 2258 |  Kansas City
2928  Nasir Mann                =  -2.25      549  |   +0.46 1219 |   -2.71 3246 |   -5.85 2134 |  Queens (NC)
2929  Iker Garmendia            =  -2.25      176  |   -1.52 2960 |   -0.73 2410 |  -13.12 2751 |  Elon
2930  Kam Wylie                 =  -2.25      144  |   -1.30 2830 |   -0.96 2614 |  -23.18 3142 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  JJ Starling               =  -2.25      352  |   -1.81 3066 |   -0.44 2120 |   -8.61 2397 |  Buffalo
2932  Dylan Rowe                =  -2.26      194  |   -0.82 2471 |   -1.43 2940 |  -15.00 2860 |  Missouri St.
2933  Tre Norman                =  -2.26      357  |   -0.99 2604 |   -1.26 2840 |  -17.56 2983 |  Milwaukee
2934  Jack Sullivan             =  -2.27      260  |   -1.00 2611 |   -1.26 2841 |  -11.65 2652 |  Yale
2935  Damone King               =  -2.27      271  |   -0.90 2543 |   -1.36 2898 |  -12.39 2696 |  Eastern Ky.
2936  Coen Collier              =  -2.27      187  |   -2.51 3219 |   +0.24 1393 |  -15.66 2896 |  USC Upstate
2937  Tameron Ferguson          =  -2.27      392  |   -0.06 1773 |   -2.21 3191 |   +3.12 1309 |  Arkansas St.
2938  Yakhya Diop               =  -2.27      266  |   -1.62 2998 |   -0.65 2342 |  -14.29 2826 |  Mount St. Mary's
2939  Will Fowler               =  -2.28      185  |   -1.94 3110 |   -0.34 2006 |  -20.72 3095 |  Canisius
2940  Josh Smith                =  -2.28      165  |   -0.67 2339 |   -1.61 3026 |   -3.82 1953 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jamari Piercy             =  -2.28      264  |   -1.82 3073 |   -0.46 2132 |  -19.72 3066 |  Coppin St.
2942  Cristian Sanon            =  -2.29      359  |   -0.83 2482 |   -1.46 2956 |  -18.40 3024 |  N.C. Central
2943  Cham Okey                 =  -2.29      291  |   -0.65 2315 |   -1.64 3045 |  -14.41 2834 |  LSU New Orleans
2944  Tyler Ringgold            =  -2.29      312  |   +0.13 1561 |   -2.42 3216 |   -4.39 2004 |  Tulane
2945  Shay Stephens             =  -2.29      255  |   -0.91 2551 |   -1.38 2907 |  -15.34 2880 |  Western Ill.
2946  Damien King               =  -2.29      219  |   -2.05 3147 |   -0.24 1899 |  -17.15 2966 |  Le Moyne
2947  Raphel Laurent            =  -2.29      306  |   -1.17 2748 |   -1.13 2747 |  -12.16 2685 |  Central Conn. St.
2948  U-Mier Graham             =  -2.30      377  |   -1.79 3060 |   -0.51 2180 |  -11.58 2645 |  UAlbany
2949  Samuele Miccoli           =  -2.30      381  |   -1.29 2822 |   -1.01 2660 |   -7.23 2257 |  Niagara
2950  Sano Rutatika             =  -2.30      246  |   -0.50 2201 |   -1.80 3090 |  -10.96 2602 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Stephaun Walker           =  -2.30      287  |   -1.35 2865 |   -0.95 2609 |  -13.29 2757 |  Alabama A&M
2952  DJ Davis                  =  -2.30      173  |   -1.08 2675 |   -1.22 2822 |  -27.10 3201 |  Jackson St.
2953  Eddrin Bronson            =  -2.31      266  |   -1.43 2913 |   -0.89 2556 |  -13.36 2762 |  The Citadel
2954  Cameron Johnson           =  -2.32      281  |   -2.35 3207 |   +0.03 1626 |  -16.06 2913 |  Mercyhurst
2955  Xander Alarie             =  -2.32      199  |   -1.33 2844 |   -0.99 2641 |  -10.67 2577 |  Bradley
2956  Zion Pipkin               =  -2.32      250  |   -1.58 2984 |   -0.74 2417 |  -10.87 2598 |  Sam Houston
2957  Vophcy Prophete           =  -2.32      233  |   -0.66 2325 |   -1.66 3050 |  -18.01 3007 |  FDU
2958  Favour Aire               =  -2.32      112  |   -1.79 3059 |   -0.53 2206 |  -29.61 3222 |  Coppin St.
2959  Sean Van Dorn Jr.         =  -2.34      171  |   +0.08 1605 |   -2.42 3214 |  -28.71 3215 |  Southern U.
2960  Marsai Mason              =  -2.34      259  |   -2.33 3202 |   -0.00 1666 |  -13.60 2778 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Narit Chotikavanic        =  -2.34      313  |   -0.85 2498 |   -1.49 2968 |   -3.71 1945 |  SFA
2962  AJ Dixon                  =  -2.34      113  |   -1.04 2638 |   -1.30 2872 |  -16.63 2941 |  Utah Valley
2963  Riley Parker              =  -2.34      392  |   -1.67 3020 |   -0.67 2361 |   -8.67 2402 |  Portland
2964  Nick Richart              =  -2.34      146  |   -0.73 2387 |   -1.62 3030 |  -14.50 2840 |  California Baptist
2965  Trey Brown                =  -2.35      292  |   -2.42 3211 |   +0.07 1580 |  -20.27 3076 |  N.C. Central
2966  Rocco Lamuno              =  -2.35      352  |   -1.60 2992 |   -0.75 2425 |  -12.98 2740 |  Bucknell
2967  Jonas Zilinskas           =  -2.35      155  |   -0.50 2200 |   -1.84 3109 |  -16.47 2933 |  California Baptist
2968  Armani Mighty             =  -2.35      109  |   -2.04 3145 |   -0.31 1966 |   -1.08 1693 |  Pittsburgh
2969  Meechie White             =  -2.35      243  |   -0.48 2186 |   -1.87 3116 |  -14.26 2825 |  Indiana St.
2970  Ty Francis                =  -2.36      343  |   -2.48 3218 |   +0.12 1529 |  -12.37 2693 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Drey Carter               =  -2.37      265  |   -0.04 1737 |   -2.34 3206 |  -14.78 2851 |  North Ala.
2972  Danny Young               =  -2.38      232  |   -1.93 3105 |   -0.45 2123 |  -14.99 2858 |  New Haven
2973  Chase Dawson              =  -2.38      371  |   -0.31 2035 |   -2.07 3164 |   -9.53 2479 |  Morehead St.
2974  Mazi Mosley               =  -2.38      373  |   -1.49 2947 |   -0.89 2563 |   -3.93 1963 |  LMU (CA)
2975  Bobby Montgomery Jr.      =  -2.39      254  |   -2.73 3233 |   +0.34 1263 |  -10.23 2540 |  Binghamton
2976  Xinyi Li                  =  -2.39      134  |   -1.34 2850 |   -1.05 2695 |  -25.59 3182 |  LIU
2977  Jaxson Whitaker           =  -2.39      318  |   +0.19 1487 |   -2.58 3237 |  -13.66 2784 |  Central Mich.
2978  Logan Rodriguez           =  -2.39      116  |   -2.98 3244 |   +0.58 1011 |  -23.26 3145 |  Marist
2979  Andrew Austin             =  -2.40      113  |   -1.80 3062 |   -0.60 2277 |  -26.43 3194 |  Eastern Ill.
2980  Josh Ibukunoluwa          =  -2.40      141  |   -2.13 3166 |   -0.28 1938 |  -15.67 2897 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Spence Sims               =  -2.41      387  |   -0.16 1886 |   -2.25 3197 |  -11.37 2630 |  Winthrop
2982  Ja'Caiden Cone            =  -2.41      126  |   -0.86 2505 |   -1.55 3000 |  -17.22 2969 |  South Carolina St.
2983  Tybo Bailey               =  -2.41      197  |   -1.34 2849 |   -1.07 2714 |  -16.67 2946 |  Southeastern La.
2984  Khayri Dunn               =  -2.41      229  |   -0.04 1756 |   -2.37 3210 |  -16.07 2915 |  UNC Asheville
2985  Nasir Whitlock            =  -2.42      287  |   -0.87 2515 |   -1.56 3002 |   -3.33 1896 |  Georgia Tech
2986  Jayden Moore              =  -2.43      260  |   -1.26 2804 |   -1.18 2781 |  -12.44 2702 |  North Dakota
2987  Arman Madi                =  -2.43      164  |   -1.89 3092 |   -0.55 2225 |  -15.82 2903 |  Sacramento St.
2988  Devon Malcolm             =  -2.44      140  |   -3.33 3258 |   +0.90  751 |  -14.93 2857 |  UC Riverside
2989  Manning Shareef           =  -2.44      179  |   -1.12 2714 |   -1.32 2880 |  -17.35 2977 |  Northern Colo.
2990  Jeromy Davis              =  -2.44      288  |   -0.68 2354 |   -1.76 3077 |   -9.09 2431 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Christian Matos           =  -2.45      149  |   -0.91 2552 |   -1.53 2985 |   -9.72 2494 |  Chattanooga
2992  JR Bartelus               =  -2.45      226  |   -2.08 3155 |   -0.37 2043 |  -15.24 2875 |  North Florida
2993  Luke Kearney              =  -2.46      184  |   -0.55 2245 |   -1.90 3127 |  -15.49 2885 |  Portland St.
2994  Jhace Johnson             =  -2.46      245  |   -1.88 3091 |   -0.57 2249 |  -14.68 2848 |  Central Conn. St.
2995  Jaiden Feroah             =  -2.46      359  |   -1.83 3075 |   -0.63 2309 |  -15.57 2889 |  Southern Utah
2996  Julius Gizzi              =  -2.46      183  |   -1.17 2752 |   -1.29 2862 |  -16.40 2930 |  Bellarmine
2997  Ibrahima Traore           =  -2.47      269  |   -2.15 3170 |   -0.32 1981 |  -14.38 2832 |  Morgan St.
2998  Tuscan Onuoha             =  -2.47      113  |   -1.85 3083 |   -0.62 2301 |  -32.59 3236 |  Florida A&M
2999  Warren Marshall IV        =  -2.48      324  |   -0.73 2393 |   -1.74 3076 |  -20.76 3096 |  Oakland
3000  Brett Wright              =  -2.48      210  |   -0.55 2242 |   -1.93 3138 |  -12.98 2739 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Davis Kern                =  -2.48      317  |   -0.45 2158 |   -2.04 3159 |   -1.60 1746 |  South Dakota St.
3002  Geon Hutchins             =  -2.48      198  |   -2.01 3133 |   -0.48 2148 |  -14.55 2843 |  UNI
3003  Daniel Ntambwe            =  -2.49      201  |   -1.48 2940 |   -1.00 2654 |  -19.02 3045 |  Eastern Ill.
3004  Josh Scott                =  -2.49      289  |   -1.60 2993 |   -0.89 2561 |  -12.92 2732 |  Lipscomb
3005  Tory James Jr.            =  -2.50      241  |   -1.29 2828 |   -1.20 2801 |  -26.79 3199 |  Mississippi Val.
3006  Jinwoo Kim                =  -2.50      372  |   -1.01 2621 |   -1.49 2967 |  -11.26 2622 |  Navy
3007  Saxby Sunderland          =  -2.50      267  |   -0.92 2560 |   -1.58 3011 |  -29.11 3218 |  Alcorn
3008  Jordan Skyers             =  -2.51      413  |   -0.94 2567 |   -1.57 3009 |  -15.95 2907 |  Norfolk St.
3009  Elijah Crispin            =  -2.51      132  |   -2.47 3216 |   -0.04 1702 |  -22.57 3132 |  Bryant
3010  DeAndre Williams          =  -2.51      406  |   -0.79 2444 |   -1.73 3072 |  -11.52 2642 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Caleb Middleton           =  -2.51      190  |   +0.30 1375 |   -2.82 3251 |  -14.02 2804 |  Coastal Carolina
3012  Rocco Awad                =  -2.52      233  |   -2.85 3239 |   +0.33 1272 |  -17.62 2985 |  NJIT
3013  Eddie Cooke III           =  -2.52      244  |   -3.48 3262 |   +0.96  710 |  -17.56 2982 |  Robert Morris
3014  Devin Dinkins             =  -2.52      180  |   -1.65 3008 |   -0.87 2547 |   -9.99 2521 |  Delaware
3015  Nas Hart                  =  -2.52      262  |   -1.94 3111 |   -0.58 2258 |  -13.74 2788 |  Quinnipiac
3016  Jordan Muller             =  -2.52      332  |   -0.61 2295 |   -1.91 3130 |   -9.58 2484 |  California Baptist
3017  Levi Beckwith             =  -2.53      267  |   -1.54 2963 |   -0.99 2643 |  -26.35 3192 |  UMES
3018  Elijah Hernandez          =  -2.53      125  |   -1.92 3103 |   -0.61 2292 |  -41.19 3260 |  Ark.-Pine Bluff
3019  Luke Jungers              =  -2.54      275  |   -1.66 3014 |   -0.87 2549 |   -8.58 2391 |  Iona
3020  Jackson Seastrunk         =  -2.54      116  |   -0.84 2490 |   -1.69 3062 |  -18.33 3020 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Ta'Zir Smith              =  -2.54      322  |   -1.91 3100 |   -0.62 2307 |  -15.01 2862 |  Robert Morris
3022  Justin Hinds              =  -2.54      162  |   -0.80 2451 |   -1.74 3074 |   -7.82 2326 |  Air Force
3023  Nigel Thomas              =  -2.54      130  |   -1.70 3038 |   -0.84 2511 |  -36.39 3251 |  Alcorn
3024  Aaron Powell              =  -2.56      226  |   -1.83 3074 |   -0.73 2407 |  -18.13 3013 |  Weber St.
3025  Quron Elliott             =  -2.56      317  |   -0.16 1883 |   -2.40 3213 |   -7.79 2321 |  Manhattan
3026  Jamyron Keller            =  -2.56      290  |   -1.98 3126 |   -0.58 2252 |  -11.73 2659 |  Louisiana
3027  Pearse McGuinn            =  -2.56      106  |   -0.23 1957 |   -2.33 3204 |  -25.69 3183 |  Stonehill
3028  B.J. Davis-Ray            =  -2.56      388  |   -1.82 3069 |   -0.75 2423 |   -8.05 2350 |  Northern Ky.
3029  Seth Hubbard              =  -2.57      328  |   -1.44 2920 |   -1.12 2745 |  -11.46 2635 |  Hampton
3030  Cade Orness               =  -2.57      167  |   -2.17 3176 |   -0.40 2079 |  -20.34 3079 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Jalen Griffith            =  -2.57      163  |   -1.69 3031 |   -0.88 2552 |  -20.62 3089 |  Eastern Wash.
3032  Trevor Hennig             =  -2.57      244  |   -1.43 2919 |   -1.14 2758 |   -6.13 2150 |  ETSU
3033  John Roland               =  -2.58      110  |   -1.23 2789 |   -1.35 2891 |  -23.24 3144 |  William & Mary
3034  Assane Mbaye              =  -2.58      179  |   -2.00 3131 |   -0.58 2261 |  -30.14 3229 |  Florida A&M
3035  Justin Jones              =  -2.58      272  |   -2.04 3140 |   -0.54 2222 |  -19.24 3049 |  Norfolk St.
3036  Mooda Gittens             =  -2.58      177  |   -1.25 2798 |   -1.33 2884 |  -16.31 2926 |  Sacred Heart
3037  Cornelius Robinson Jr.    =  -2.59      201  |   -1.33 2843 |   -1.26 2842 |  -16.50 2935 |  Hampton
3038  Clarence Massamba         =  -2.60      272  |   -1.68 3024 |   -0.92 2579 |   -4.12 1982 |  UC Davis
3039  Miles Webb                =  -2.61      304  |   -0.66 2323 |   -1.95 3142 |  -14.89 2856 |  USC Upstate
3040  Jaden Smith               =  -2.61      188  |   -1.80 3063 |   -0.81 2481 |  -17.00 2962 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jakai Sanders             =  -2.61      237  |   -1.96 3123 |   -0.65 2331 |  -18.08 3009 |  Monmouth
3042  Joel Mokweza              =  -2.61      103  |   -0.75 2417 |   -1.86 3113 |  -39.53 3256 |  Florida A&M
3043  Tai Hamilton              =  -2.61      109  |   -1.96 3122 |   -0.65 2338 |  -23.95 3160 |  Winthrop
3044  Jaden Zimmerman           =  -2.61      162  |   -0.92 2555 |   -1.70 3063 |   -4.19 1989 |  Grand Canyon
3045  Dyllan Thompson           =  -2.62      171  |   -0.08 1795 |   -2.54 3234 |  -21.65 3114 |  Weber St.
3046  Haki Muhammad II          =  -2.62      121  |   -0.96 2579 |   -1.66 3051 |  -27.21 3204 |  Southeastern La.
3047  Xavier Spencer            =  -2.63      330  |   -2.14 3168 |   -0.49 2156 |  -12.51 2708 |  Lindenwood
3048  Samuel Shoptaw            =  -2.63      207  |   -1.49 2943 |   -1.14 2757 |  -11.18 2616 |  South Alabama
3049  Chol Machot               =  -2.63      156  |   -1.97 3124 |   -0.66 2346 |   -6.47 2189 |  Georgetown
3050  Guzman Vasilic            =  -2.64      218  |   -1.14 2730 |   -1.50 2976 |  -16.38 2927 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Tafara Gapare             =  -2.64      369  |   -2.23 3186 |   -0.41 2090 |  -18.87 3039 |  Coppin St.
3052  Caleb Williams            =  -2.64      272  |   -0.76 2423 |   -1.88 3119 |  -20.05 3074 |  Jacksonville
3053  Carlos Lopez              =  -2.65      124  |   -0.77 2426 |   -1.89 3121 |  -17.68 2989 |  Hofstra
3054  Angel Montas Jr.          =  -2.65      295  |   -0.83 2479 |   -1.83 3105 |   -9.81 2505 |  Toledo
3055  JJ Kelly                  =  -2.66      273  |   -1.23 2791 |   -1.43 2934 |  -10.79 2593 |  UTSA
3056  John St. Germain III      =  -2.66      150  |   -1.86 3086 |   -0.79 2467 |  -21.16 3105 |  Holy Cross
3057  Cole Farrell              =  -2.66      231  |   -1.82 3071 |   -0.84 2515 |  -13.65 2783 |  Niagara
3058  Kieran Mullen             =  -2.67      173  |   -1.95 3117 |   -0.72 2399 |  -12.97 2738 |  Fla. Atlantic
3059  Oliver Spence             =  -2.67      153  |   -1.08 2671 |   -1.59 3017 |  -23.13 3141 |  Morgan St.
3060  Paul McMillan IV          =  -2.67      271  |   -1.40 2900 |   -1.27 2849 |  -23.34 3147 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Isaiah Barganier          =  -2.68      155  |   -2.05 3148 |   -0.62 2304 |  -27.87 3208 |  Alabama St.
3062  Chris Arias               =  -2.68      304  |   -0.39 2107 |   -2.29 3199 |  -10.26 2543 |  Wofford
3063  Titas Sargiunas           =  -2.69      426  |   -0.98 2594 |   -1.71 3066 |  -11.03 2607 |  Lipscomb
3064  Will Gerdes               =  -2.69      130  |   -1.26 2807 |   -1.43 2936 |  -20.86 3098 |  UNI
3065  Ryan Pettis               =  -2.70      173  |   -1.74 3046 |   -0.97 2620 |  -24.47 3166 |  Wagner
3066  Sebastien Emenalo         =  -2.71      251  |   -1.69 3029 |   -1.01 2664 |  -17.73 2992 |  Loyola Maryland
3067  Tanner Vogel              =  -2.72      233  |   -0.27 1995 |   -2.45 3221 |  -24.46 3165 |  Eastern Ill.
3068  Darius Livingston         =  -2.73      370  |   -1.93 3107 |   -0.79 2464 |  -16.11 2917 |  Robert Morris
3069  Aris Rodriguez            =  -2.73      236  |   -1.21 2777 |   -1.52 2981 |  -15.77 2901 |  Utah Tech
3070  Tyler Jones               =  -2.74      438  |   -2.79 3237 |   +0.04 1610 |  -10.68 2578 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  London Maiden             =  -2.75      234  |   -2.15 3172 |   -0.60 2279 |  -21.19 3107 |  Detroit Mercy
3072  Daniel Thomas             =  -2.75      374  |   -1.35 2860 |   -1.41 2922 |  -12.65 2719 |  UNC Asheville
3073  Darrae Goodwin            =  -2.76      370  |   -1.49 2946 |   -1.27 2845 |  -19.14 3047 |  UIW
3074  Tayvion Tangiora          =  -2.76      163  |   -1.78 3055 |   -0.98 2632 |  -16.63 2942 |  Morehead St.
3075  Jaelyn Lee                =  -2.77      193  |   -0.56 2248 |   -2.21 3192 |  -30.36 3230 |  Prairie View
3076  Langston Reynolds         =  -2.78      328  |   -1.07 2660 |   -1.71 3069 |  -13.55 2771 |  Northern Colo.
3077  Augustine Ekwe            =  -2.78      377  |   -2.04 3143 |   -0.74 2418 |  -16.67 2947 |  Weber St.
3078  Ewan Steele               =  -2.78      129  |   -2.11 3162 |   -0.68 2368 |  -25.31 3177 |  Stonehill
3079  KyeRon Lindsay-Martin     =  -2.79      180  |   -0.32 2043 |   -2.47 3224 |  -11.13 2611 |  UAB
3080  Jalen Carruth             =  -2.79      135  |   -0.65 2316 |   -2.14 3180 |  -22.84 3136 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Jamie Phillips Jr.        =  -2.79      348  |   -0.01 1710 |   -2.78 3249 |  -18.36 3023 |  Jacksonville
3082  Jaylin Payne              =  -2.79      110  |   -1.94 3112 |   -0.85 2530 |  -14.15 2817 |  FIU
3083  Cole Kirouac              =  -2.79      146  |   -2.13 3165 |   -0.67 2360 |   -9.30 2458 |  Georgia Tech
3084  Cahmai Crosby             =  -2.80      318  |   -1.82 3072 |   -0.97 2627 |  -15.35 2881 |  Omaha
3085  Justin Page               =  -2.80      239  |   -0.27 2002 |   -2.52 3231 |  -27.41 3205 |  Southern U.
3086  Anthony Igiede            =  -2.80      405  |   -0.34 2064 |   -2.46 3222 |  -11.73 2658 |  Southern Miss.
3087  Keziah Ekissi             =  -2.81      243  |   -1.19 2761 |   -1.62 3032 |   -9.13 2433 |  CSUN
3088  Tyler Weaver              =  -2.82      133  |   -1.70 3037 |   -1.12 2736 |  -16.53 2936 |  Utah Valley
3089  Jamai Felt                =  -2.82      169  |   -1.73 3044 |   -1.10 2726 |  -17.98 3005 |  Little Rock
3090  Darius Lopes              =  -2.83      337  |   -2.04 3142 |   -0.79 2462 |  -12.34 2690 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Willie Foster             =  -2.83      242  |   -1.54 2966 |   -1.30 2865 |  -14.36 2831 |  Northern Ky.
3092  Jayme Mitchell Jr.        =  -2.84      167  |   -2.56 3222 |   -0.28 1943 |  -18.64 3031 |  Hampton
3093  Chase Rawlins             =  -2.85      251  |   -2.31 3198 |   -0.54 2212 |   -5.09 2066 |  UC Davis
3094  Jordan Pennick            =  -2.85      345  |   -1.32 2842 |   -1.53 2987 |  -10.17 2536 |  Navy
3095  Dramane Camara            =  -2.86      265  |   -1.04 2643 |   -1.81 3099 |  -19.23 3048 |  Norfolk St.
3096  Jayden Mott               =  -2.86      174  |   -2.24 3188 |   -0.62 2300 |  -19.96 3071 |  Central Conn. St.
3097  Alphonzo Billups III      =  -2.86      412  |   -1.21 2776 |   -1.65 3048 |   -5.30 2082 |  Longwood
3098  Bahsil Laster             =  -2.86      396  |   -1.25 2800 |   -1.61 3024 |  -16.75 2952 |  Norfolk St.
3099  Christian Valarezo        =  -2.87      208  |   -0.94 2568 |   -1.93 3133 |  -13.96 2801 |  West Florida
3100  Matt Anglo                =  -2.87      189  |   -1.08 2667 |   -1.79 3088 |  -29.47 3221 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Jovan Ristic              =  -2.88      292  |   -2.34 3205 |   -0.53 2207 |  -16.42 2932 |  UMBC
3102  Jason Kimbrough Jr.       =  -2.88      347  |   -1.01 2614 |   -1.87 3117 |  -21.72 3116 |  Texas Southern
3103  Josiah Dunham             =  -2.89      200  |   -1.59 2990 |   -1.30 2866 |  -18.82 3035 |  Southern Ind.
3104  Aaron Davis               =  -2.91      200  |   -2.34 3203 |   -0.57 2246 |  -16.68 2948 |  Hampton
3105  Khalil Williams           =  -2.91      326  |   -1.95 3119 |   -0.96 2612 |  -13.87 2794 |  Le Moyne
3106  David Castillo            =  -2.91      295  |   -0.97 2590 |   -1.94 3140 |   -2.82 1856 |  Santa Clara
3107  Ryan Archey               =  -2.92      192  |   -1.56 2974 |   -1.36 2897 |  -23.80 3156 |  N.C. Central
3108  Tristen Wilson            =  -2.92      371  |   -2.26 3192 |   -0.66 2353 |  -15.42 2883 |  Holy Cross
3109  Adam Tokpah               =  -2.93      201  |   -2.88 3240 |   -0.06 1720 |  -33.32 3242 |  Alcorn
3110  Roman Miller              =  -2.93      141  |   -1.16 2741 |   -1.78 3084 |  -29.32 3220 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Mark Butler               =  -2.93      310  |   -1.27 2810 |   -1.67 3052 |  -20.33 3078 |  Rider
3112  Jude Haigh                =  -2.94      149  |   -1.73 3045 |   -1.21 2809 |  -22.55 3131 |  Holy Cross
3113  Joshua DeCady             =  -2.94      323  |   -1.38 2888 |   -1.56 3005 |  -11.63 2648 |  Hofstra
3114  Jalen Reed                =  -2.94      101  |   -2.16 3174 |   -0.78 2459 |  -11.15 2612 |  Michigan
3115  Jah-Mel Bruce             =  -2.94      185  |   -1.31 2838 |   -1.63 3037 |  -20.29 3077 |  Nicholls
3116  James Graham              =  -2.94      338  |   -1.92 3101 |   -1.03 2671 |  -14.11 2812 |  Alabama A&M
3117  Ayden Carter              =  -2.95      243  |   -0.98 2592 |   -1.97 3147 |  -20.68 3092 |  Detroit Mercy
3118  Anton Safin               =  -2.95      112  |   -1.68 3025 |   -1.27 2848 |  -23.46 3151 |  California Baptist
3119  Josiah Coleman            =  -2.96      340  |   -4.15 3267 |   +1.19  542 |   -9.73 2495 |  New Hampshire
3120  James Dyson-Merwe         =  -2.96      104  |   -1.24 2794 |   -1.72 3070 |  -21.43 3111 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Aaron Hall                =  -2.97      121  |   -2.35 3206 |   -0.62 2303 |  -34.39 3246 |  Southern U.
3122  Deandre Jones             =  -2.98      198  |   -2.19 3178 |   -0.80 2472 |  -22.92 3139 |  Cleveland St.
3123  Cortez Graham-Howard      =  -3.02      136  |   -1.57 2981 |   -1.45 2948 |  -28.81 3216 |  North Ala.
3124  Christian Richardson      =  -3.03      206  |   -0.74 2404 |   -2.28 3198 |  -37.99 3254 |  Alcorn
3125  Joel Cwik                 =  -3.03      199  |   -2.06 3151 |   -0.97 2624 |  -22.66 3134 |  Winthrop
3126  Devon Arlington           =  -3.03      291  |   -2.98 3245 |   -0.06 1719 |  -15.83 2904 |  Stonehill
3127  Noah Limol                =  -3.05      143  |   -1.85 3078 |   -1.21 2806 |  -24.05 3162 |  Mount St. Mary's
3128  Ken Walker                =  -3.06      173  |   -1.10 2694 |   -1.96 3143 |  -18.15 3016 |  Saint Peter's
3129  Teon Tindal               =  -3.06      183  |   -1.29 2825 |   -1.77 3082 |  -20.54 3086 |  South Carolina St.
3130  Jaden Ellis               =  -3.06      143  |   -1.68 3022 |   -1.39 2914 |  -19.48 3055 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Julien Smith              =  -3.07      121  |   -3.14 3252 |   +0.07 1589 |  -25.54 3181 |  Mount St. Mary's
3132  Camden Thompson           =  -3.08      228  |   -1.08 2676 |   -2.00 3154 |  -25.45 3180 |  Oakland
3133  Chris Fields Jr.          =  -3.08      458  |   -0.57 2255 |   -2.52 3228 |  -21.47 3112 |  Oakland
3134  Elijah Mitchell           =  -3.09      289  |   -1.85 3080 |   -1.24 2827 |  -27.55 3206 |  Prairie View
3135  Bobby Gardner             =  -3.10      375  |   -1.94 3116 |   -1.16 2768 |  -25.94 3188 |  UMES
3136  Nick Jones                =  -3.10      266  |   -1.12 2715 |   -1.98 3150 |  -17.06 2964 |  LSU New Orleans
3137  Gabe Pickens              =  -3.10      121  |   -1.49 2942 |   -1.61 3027 |  -22.45 3129 |  New Mexico St.
3138  Tajae Jones               =  -3.15      196  |   -2.10 3160 |   -1.05 2691 |  -25.77 3186 |  Wagner
3139  Tyrell Bowles             =  -3.19      283  |   -2.64 3227 |   -0.55 2228 |  -18.20 3017 |  LIU
3140  Roderick Williams Jr      =  -3.20      164  |   -1.42 2905 |   -1.79 3087 |  -17.51 2981 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Davius Loury              =  -3.23      170  |   -2.36 3208 |   -0.87 2548 |  -27.77 3207 |  Chicago St.
3142  Tayshaun Wells            =  -3.23      226  |   -1.74 3048 |   -1.49 2971 |  -22.85 3137 |  Gardner-Webb
3143  Kahlil Singleton          =  -3.23      355  |   -1.54 2970 |   -1.69 3061 |  -15.29 2878 |  LSU New Orleans
3144  Kendall Blue              =  -3.24      204  |   -0.57 2254 |   -2.67 3243 |   -8.75 2409 |  St. Thomas (MN)
3145  Nathan Ojukwu             =  -3.24      151  |   -1.03 2636 |   -2.21 3190 |  -21.03 3102 |  Northwestern St.
3146  Aidan Richard             =  -3.25      374  |   -2.27 3194 |   -0.98 2629 |  -15.62 2892 |  Holy Cross
3147  Khalil Farmer             =  -3.26      331  |   -1.37 2883 |   -1.89 3120 |  -19.91 3070 |  Rider
3148  Andre Pasha               =  -3.26      366  |   -1.91 3099 |   -1.35 2890 |  -12.56 2711 |  Bryant
3149  Michael Wilson Jr.        =  -3.29      438  |   -1.95 3118 |   -1.34 2885 |  -17.75 2994 |  Canisius
3150  Devin Booker              =  -3.31      259  |   -1.38 2889 |   -1.93 3134 |  -14.87 2855 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Max Ortega                =  -3.31      119  |   -1.88 3087 |   -1.44 2941 |  -27.98 3210 |  Loyola Maryland
3152  Jeremiah Kwarteng         =  -3.32      303  |   -2.01 3135 |   -1.31 2877 |  -18.86 3038 |  Morgan St.
3153  Shaedon Simpson           =  -3.33      129  |   -2.08 3156 |   -1.25 2829 |  -23.89 3159 |  Saint Peter's
3154  Jacoi Hutchinson          =  -3.34      353  |   -1.57 2982 |   -1.77 3079 |  -11.60 2646 |  Troy
3155  Jacen Holloway            =  -3.34      356  |   -2.74 3234 |   -0.60 2278 |  -10.57 2565 |  Army West Point
3156  Braylhan Thomas           =  -3.35      185  |   -1.99 3128 |   -1.36 2895 |  -35.35 3250 |  Alcorn
3157  Alex Montes               =  -3.35      174  |   -1.21 2779 |   -2.14 3179 |  -32.70 3238 |  Florida A&M
3158  Lance Stone               =  -3.37      259  |   -1.54 2967 |   -1.83 3106 |  -22.91 3138 |  Detroit Mercy
3159  Jermaine Coleman          =  -3.37      132  |   -1.78 3057 |   -1.59 3014 |  -26.52 3197 |  Youngstown St.
3160  Royal Blue Smith          =  -3.37      139  |   -1.28 2821 |   -2.09 3167 |  -11.77 2661 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Makoi Mabor Makoi         =  -3.37      279  |   -2.11 3163 |   -1.26 2838 |  -16.79 2955 |  Mercer
3162  Olavi Suutela             =  -3.39      146  |   -0.93 2563 |   -2.46 3223 |  -20.61 3088 |  UC San Diego
3163  AJ Dent                   =  -3.39      386  |   -3.41 3261 |   +0.02 1639 |  -14.08 2810 |  Nicholls
3164  Danny Stephens            =  -3.40      239  |   -2.56 3223 |   -0.84 2517 |  -16.40 2929 |  Western Ill.
3165  Kobe Edwards              =  -3.40      128  |   -1.63 3003 |   -1.77 3083 |  -18.76 3033 |  Col. of Charleston
3166  Devin Davenport           =  -3.42      144  |   -1.78 3056 |   -1.64 3043 |  -33.60 3243 |  Eastern Ill.
3167  Daveyon Lydner            =  -3.43      167  |   -1.94 3113 |   -1.49 2969 |  -26.38 3193 |  Coppin St.
3168  Kehlin Farooq             =  -3.43      267  |   -1.12 2719 |   -2.31 3203 |  -25.35 3179 |  Texas Southern
3169  Jackson Skipper           =  -3.44      202  |   -1.86 3084 |   -1.58 3012 |  -23.77 3154 |  Gardner-Webb
3170  Xavier Istomin-Monroe     =  -3.44      161  |   -1.20 2770 |   -2.24 3196 |  -30.47 3231 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Chas Lewless              =  -3.44      364  |   -1.39 2892 |   -2.05 3162 |  -16.14 2918 |  West Ga.
3172  Anthony Arrington, Jr.    =  -3.45      316  |   -1.34 2857 |   -2.11 3171 |  -18.32 3019 |  Mount St. Mary's
3173  Trent Edwards             =  -3.45      381  |   -3.27 3255 |   -0.18 1845 |  -16.89 2959 |  Morgan St.
3174  Zine Eddine Bedri         =  -3.45      160  |   -1.02 2626 |   -2.44 3219 |  -10.53 2558 |  San Jose St.
3175  Tymias Williams           =  -3.46      401  |   -2.33 3200 |   -1.13 2751 |  -26.07 3189 |  Mississippi Val.
3176  Kaden Stuckey             =  -3.47      162  |   -1.34 2853 |   -2.13 3177 |  -27.19 3202 |  Le Moyne
3177  Godswill Erheriene        =  -3.47      379  |   -1.65 3010 |   -1.82 3101 |  -18.46 3027 |  UIW
3178  Grant Whitaker            =  -3.48      151  |   -1.05 2652 |   -2.43 3218 |  -24.98 3173 |  Bellarmine
3179  Jalen Brown               =  -3.50      200  |   -2.23 3187 |   -1.26 2843 |  -21.83 3121 |  Montana
3180  Mario Tatum, Jr.          =  -3.51      406  |   -1.69 3032 |   -1.82 3102 |  -14.80 2853 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Ries Naugle               =  -3.52      382  |   -2.14 3167 |   -1.37 2905 |  -14.14 2814 |  USC Upstate
3182  Ben Kalonji               =  -3.52      237  |   -2.72 3232 |   -0.81 2484 |  -22.27 3126 |  Chicago St.
3183  Marko Markovic            =  -3.55      118  |   -2.26 3191 |   -1.29 2864 |  -29.24 3219 |  East Texas A&M
3184  Kelcy Phipps              =  -3.55      287  |   -1.69 3033 |   -1.86 3115 |  -16.20 2921 |  UNC Asheville
3185  Marcos Gonzales           =  -3.55      125  |   -0.86 2511 |   -2.69 3245 |  -28.89 3217 |  The Citadel
3186  Gideon Ekukwai            =  -3.56      190  |   -1.37 2878 |   -2.19 3187 |  -15.13 2870 |  Delaware St.
3187  Tayeshawn Cunningham-Pemb =  -3.56      305  |   -1.71 3040 |   -1.85 3110 |  -16.74 2951 |  Quinnipiac
3188  James Jones               =  -3.57      236  |   -3.08 3250 |   -0.48 2154 |  -18.78 3034 |  Central Conn. St.
3189  Rob Diaz III              =  -3.57      354  |   -1.77 3053 |   -1.80 3092 |  -13.19 2754 |  North Dakota St.
3190  Keenan Garner             =  -3.58      339  |   -0.86 2512 |   -2.71 3247 |  -15.44 2884 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Elijah Elliott            =  -3.58      301  |   -1.73 3043 |   -1.85 3112 |  -14.16 2818 |  North Florida
3192  Shelton Henton            =  -3.58      198  |   -1.35 2867 |   -2.23 3195 |  -16.40 2931 |  Lafayette
3193  Ralph Martino Jr.         =  -3.58      239  |   -1.45 2923 |   -2.13 3178 |  -31.66 3234 |  Florida A&M
3194  Deraje Agbaosi            =  -3.61      357  |   -2.53 3220 |   -1.08 2719 |  -17.91 3000 |  Mercyhurst
3195  Jahmari Hamilton-Brown    =  -3.62      158  |   -2.09 3157 |   -1.53 2982 |  -45.89 3265 |  Ark.-Pine Bluff
3196  Jozohn Price              =  -3.64      143  |   -1.11 2706 |   -2.52 3230 |  -33.02 3240 |  N.C. Central
3197  Ace Valentine             =  -3.64      297  |   -1.19 2767 |   -2.44 3220 |  -19.31 3050 |  Robert Morris
3198  Devin Ceaser              =  -3.64      250  |   -3.15 3253 |   -0.49 2164 |  -19.07 3046 |  UMBC
3199  Braylon Johnson           =  -3.66      195  |   -1.30 2829 |   -2.36 3208 |  -41.39 3261 |  Ark.-Pine Bluff
3200  Luke Mayberry             =  -3.66      145  |   -2.81 3238 |   -0.84 2520 |  -23.82 3157 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Khalil Badru              =  -3.67      232  |   -0.44 2155 |   -3.23 3263 |  -13.21 2755 |  Vermont
3202  Alfred Worrell Jr.        =  -3.67      380  |   -1.28 2815 |   -2.40 3212 |  -17.29 2972 |  Morgan St.
3203  Tyler Spratt              =  -3.67      295  |   -1.76 3052 |   -1.91 3129 |  -22.48 3130 |  Detroit Mercy
3204  Daniel Dormu              =  -3.67      259  |   -1.48 2936 |   -2.20 3188 |  -28.50 3213 |  Southern U.
3205  Carter Berg-McLean        =  -3.68      343  |   -2.05 3146 |   -1.63 3038 |  -16.79 2954 |  Loyola Maryland
3206  Denver Anglin             =  -3.69      365  |   -1.32 2841 |   -2.37 3211 |  -10.13 2533 |  Merrimack
3207  Jayden Kelsey             =  -3.70      182  |   -1.84 3077 |   -1.86 3114 |  -17.05 2963 |  Binghamton
3208  Nate Fouts                =  -3.71      342  |   -2.25 3190 |   -1.46 2959 |  -21.18 3106 |  Canisius
3209  John Kelly                =  -3.75      280  |   -3.00 3247 |   -0.75 2434 |  -19.41 3054 |  NJIT
3210  Malek Robinson            =  -3.76      331  |   -2.15 3173 |   -1.61 3025 |  -19.85 3068 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Jahseem Felton            =  -3.77      136  |   -1.85 3082 |   -1.92 3132 |  -40.85 3259 |  Alcorn
3212  Jordan Lowery             =  -3.79      192  |   -1.82 3068 |   -1.97 3148 |  -24.91 3171 |  Cleveland St.
3213  Kean Webb                 =  -3.80      224  |   -2.31 3197 |   -1.49 2973 |  -21.99 3123 |  UAlbany
3214  Deondrea Lindsey          =  -3.81      203  |   -2.74 3235 |   -1.07 2708 |  -15.40 2882 |  Tennessee St.
3215  Karris Bilal              =  -3.83      478  |   -2.78 3236 |   -1.05 2692 |  -20.99 3100 |  Texas Southern
3216  Rayvon Griffith           =  -3.83      251  |   -0.09 1802 |   -3.75 3268 |  -23.39 3150 |  Cleveland St.
3217  Rex Stirling              =  -3.84      128  |   -1.88 3088 |   -1.96 3144 |  -36.63 3252 |  Jacksonville
3218  Vince Buzelis             =  -3.85      359  |   -1.94 3115 |   -1.90 3128 |   -9.08 2429 |  South Dakota
3219  Darrion Sutton            =  -3.86      236  |   -1.29 2823 |   -2.57 3236 |  -22.32 3127 |  Southeast Mo. St.
3220  Nicholas McLean           =  -3.90      181  |   -1.47 2932 |   -2.42 3217 |  -21.35 3109 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Mike James                =  -3.91      291  |   -1.81 3067 |   -2.10 3169 |  -25.69 3184 |  Alabama St.
3222  Juok Riak                 =  -3.91      148  |   -1.22 2787 |   -2.69 3244 |  -29.62 3224 |  Southern Utah
3223  Pavle Stosic              =  -3.91      192  |   -0.75 2407 |   -3.17 3261 |  -26.29 3191 |  FDU
3224  Chandler Davis            =  -3.93      223  |   -2.54 3221 |   -1.39 2912 |  -31.73 3235 |  Florida A&M
3225  Juaquin Dixon             =  -3.97      187  |   -2.70 3231 |   -1.27 2850 |  -24.66 3168 |  West Ga.
3226  Trenton Ruth              =  -3.98      284  |   -2.36 3209 |   -1.62 3033 |  -18.87 3040 |  Stonehill
3227  Calvin Sirmans            =  -4.00      331  |   -1.39 2894 |   -2.61 3238 |  -34.26 3245 |  Alcorn
3228  Dorian McMillian          =  -4.01      427  |   -3.08 3249 |   -0.93 2597 |  -24.71 3169 |  Jackson St.
3229  Josh Pratt                =  -4.02      261  |   -2.00 3132 |   -2.03 3156 |   -6.27 2170 |  Columbia
3230  MACALEAB.RICH             =  -4.04      140  |   -2.27 3193 |   -1.77 3081 |  -46.46 3267 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Jai’chaunn Hayes          =  -4.11      298  |   -1.99 3129 |   -2.12 3174 |  -39.88 3258 |  Ark.-Pine Bluff
3232  Drew McKenna              =  -4.13      263  |   -3.37 3260 |   -0.76 2441 |  -16.21 2922 |  New Hampshire
3233  Jesse Mcintosh            =  -4.15      189  |   -0.78 2438 |   -3.37 3264 |  -22.21 3125 |  William & Mary
3234  Victor Ezeh               =  -4.15      322  |   -3.34 3259 |   -0.81 2489 |  -26.94 3200 |  UMES
3235  Bryan Akanmu              =  -4.19      100  |   -1.37 2880 |   -2.82 3252 |  -44.23 3264 |  Chicago St.
3236  Alvin Cole                =  -4.20      297  |   -2.59 3225 |   -1.61 3029 |  -29.61 3223 |  UMES
3237  Geoff Sprouse             =  -4.22      365  |   -3.02 3248 |   -1.20 2804 |  -18.44 3026 |  Mercyhurst
3238  LeBron Thomas             =  -4.22      121  |   -2.10 3161 |   -2.12 3176 |  -26.46 3196 |  Green Bay
3239  Patrick O'Brien           =  -4.23      203  |   -3.51 3263 |   -0.72 2397 |  -23.83 3158 |  Bucknell
3240  Flash Burton              =  -4.24      328  |   -2.19 3179 |   -2.04 3161 |  -19.99 3072 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Zach Kraft                =  -4.27      291  |   -1.61 2995 |   -2.67 3242 |  -16.03 2911 |  North Dakota
3242  Micah Bell                =  -4.31      222  |   -2.43 3213 |   -1.87 3118 |  -32.69 3237 |  Prairie View
3243  CJ Smith                  =  -4.32      283  |   -1.76 3049 |   -2.57 3235 |  -39.62 3257 |  Ark.-Pine Bluff
3244  Armari Carraway           =  -4.33      181  |   -2.16 3175 |   -2.17 3181 |  -29.66 3225 |  Chicago St.
3245  Bryce Baker               =  -4.34      360  |   -1.12 2716 |   -3.21 3262 |  -22.08 3124 |  Rider
3246  Ben Pearce                =  -4.36      325  |   -2.47 3215 |   -1.89 3123 |  -13.56 2774 |  Manhattan
3247  Jaden Miller              =  -4.38      183  |   -0.81 2465 |   -3.57 3266 |  -33.69 3244 |  Eastern Ill.
3248  Brandon Weston            =  -4.41      257  |   -1.88 3090 |   -2.53 3232 |  -19.74 3067 |  Southern Miss.
3249  DeAndre Craig             =  -4.42      334  |   -1.35 2863 |   -3.07 3260 |  -14.18 2819 |  Purdue Fort Wayne
3250  Dayjaun Anderson          =  -4.44      432  |   -1.64 3006 |   -2.80 3250 |  -20.39 3080 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Nikk Williams             =  -4.50      240  |   -3.61 3265 |   -0.89 2562 |  -32.75 3239 |  Jackson St.
3252  Marqueas Bell             =  -4.52      274  |   -1.64 3007 |   -2.88 3254 |  -20.70 3094 |  Southeast Mo. St.
3253  Gabriel Martinez          =  -4.57      323  |   -2.06 3150 |   -2.51 3227 |  -30.81 3232 |  Mississippi Val.
3254  Trey Thomas               =  -4.60      354  |   -2.30 3196 |   -2.30 3201 |  -33.07 3241 |  Alcorn
3255  Everett Barnes            =  -4.63      204  |   -2.99 3246 |   -1.63 3039 |  -26.45 3195 |  Loyola Maryland
3256  Markus Blackwell          =  -4.84      111  |   -3.29 3256 |   -1.55 3001 |  -45.91 3266 |  Eastern Ill.
3257  Preist Ryan               =  -4.86      388  |   -2.69 3230 |   -2.17 3183 |  -20.11 3075 |  Canisius
3258  Killian Gribben           =  -4.87      207  |   -2.90 3241 |   -1.97 3149 |  -25.14 3175 |  Maine
3259  Josh Powell               =  -5.08      217  |   -2.33 3201 |   -2.75 3248 |  -41.58 3262 |  Alcorn
3260  Daisean Williford         =  -5.08      369  |   -2.10 3159 |   -2.99 3257 |  -29.95 3227 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Jalen Tatum               =  -5.15      406  |   -3.30 3257 |   -1.85 3111 |  -37.95 3253 |  Ark.-Pine Bluff
3262  Kalli Johnson             =  -5.31      243  |   -2.32 3199 |   -2.99 3259 |  -43.83 3263 |  Ark.-Pine Bluff
3263  Clinton Efinda            =  -5.33      431  |   -2.43 3212 |   -2.90 3255 |  -21.07 3103 |  Canisius
3264  Treven Raymon             =  -5.57      218  |   -2.58 3224 |   -2.99 3258 |  -25.79 3187 |  South Carolina St.
3265  Jaden Kempson             =  -5.93      375  |   -3.90 3266 |   -2.04 3158 |  -31.06 3233 |  Florida A&M
3266  Ma'Kye Taylor             =  -5.95      308  |   -3.10 3251 |   -2.85 3253 |  -38.86 3255 |  Alcorn
3267  Saadiq Moore              =  -6.80      323  |   -4.32 3268 |   -2.48 3225 |  -34.53 3247 |  UMES
3268  Creed Williamson          =  -7.30      324  |   -3.56 3264 |   -3.74 3267 |  -47.91 3268 |  Ark.-Pine Bluff
```
