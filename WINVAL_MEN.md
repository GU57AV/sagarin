# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-28. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 28 Monday, 2242 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 99+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.5 points
per 40 minutes; pace = 69.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Motiejus Krivas           =  +7.71      421  |   +4.61    4 |   +3.10   21 |  +26.12   51 |  Arizona
   2  Tyler Tanner              =  +7.30      414  |   +3.27   32 |   +4.03    4 |  +31.84    9 |  Vanderbilt
   3  Pryce Sandfort            =  +6.67      408  |   +5.37    1 |   +1.30  471 |  +26.04   52 |  Nebraska
   4  Quinn Ellis               =  +6.61      484  |   +3.60   20 |   +3.01   23 |  +20.05  179 |  St. John's (NY)
   5  Austin Goosby             =  +6.42      376  |   +2.64  102 |   +3.78    5 |  +30.11   17 |  Texas
   6  Caleb Holt                =  +6.30      435  |   +3.69   17 |   +2.61   54 |  +23.23   99 |  Arizona
   7  Dedan Thomas Jr.          =  +6.22      405  |   +3.31   30 |   +2.91   29 |  +22.90  109 |  Houston
   8  Quentin Coleman           =  +6.18      329  |   +4.92    3 |   +1.26  488 |  +29.03   24 |  Illinois
   9  Andrej Stojakovic         =  +5.98      339  |   +5.26    2 |   +0.72  892 |  +29.03   25 |  Illinois
  10  Mason Falslev             =  +5.87      422  |   +4.30    6 |   +1.58  321 |  +25.62   60 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Ben Henshall              =  +5.82      347  |   +2.90   67 |   +2.92   27 |  +27.75   36 |  Ole Miss
  12  Shelton Henderson         =  +5.79      417  |   +1.67  392 |   +4.13    3 |  +26.57   47 |  Miami (FL)
  13  Donovan Dent              =  +5.79      488  |   +2.99   54 |   +2.79   35 |  +23.38   94 |  LSU
  14  Jaylen Petty              =  +5.69      368  |   +2.98   55 |   +2.71   43 |  +27.10   40 |  UCLA
  15  Dallin Hall               =  +5.63      435  |   +4.22    7 |   +1.40  407 |  +24.81   70 |  Utah St.
  16  Brady Koehler             =  +5.61      408  |   +4.14   10 |   +1.47  376 |  +18.22  236 |  Notre Dame
  17  Tounde Yessoufou          =  +5.61      386  |   +1.87  315 |   +3.74    6 |  +21.36  141 |  St. John's (NY)
  18  Cayden Boozer             =  +5.58      308  |   +2.62  105 |   +2.96   25 |  +22.79  112 |  Duke
  19  Adam Clark                =  +5.48      434  |   +3.01   48 |   +2.46   72 |  +24.46   74 |  Ole Miss
  20  Tomislav Ivisic           =  +5.46      290  |   +3.94   12 |   +1.52  349 |  +31.88    8 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Robert Wright III         =  +5.42      316  |   +3.78   15 |   +1.63  287 |  +24.11   81 |  BYU
  22  Narcisse Ngoy             =  +5.40      210  |   +1.91  301 |   +3.49    8 |  +30.68   14 |  Auburn
  23  Jermaine O'Neal Jr.       =  +5.35      186  |   +2.64  100 |   +2.71   44 |  +35.51    3 |  SMU
  24  Royce Parham              =  +5.30      398  |   +2.71   89 |   +2.59   56 |  +20.70  164 |  Marquette
  25  Johann Grünloh            =  +5.25      388  |   +1.76  350 |   +3.49    9 |  +22.97  107 |  Virginia
  26  Darren Harris             =  +5.18      392  |   +4.20    9 |   +0.98  699 |  +26.28   50 |  Indiana
  27  Jaeden Mustaf             =  +5.17      345  |   +2.56  118 |   +2.61   55 |  +27.23   39 |  Indiana
  28  Brayden Shorter           =  +5.13      323  |   +2.46  143 |   +2.67   48 |  +26.85   43 |  Murray St.
  29  Brent Bland               =  +4.98      225  |   +3.04   44 |   +1.93  166 |  +33.66    5 |  Miami (FL)
  30  Nikola Kusturica          =  +4.95      380  |   +2.44  147 |   +2.51   61 |  +25.09   68 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Tre White                 =  +4.95      400  |   +2.68   95 |   +2.26  104 |  +18.75  219 |  Kansas
  32  Zavier Zens               =  +4.95      277  |   +3.47   22 |   +1.47  375 |  +29.31   23 |  Illinois
  33  John Mobley Jr.           =  +4.92      453  |   +3.72   16 |   +1.20  532 |  +12.33  539 |  Ohio St.
  34  Ryan Moesch               =  +4.91      389  |   +2.45  145 |   +2.46   71 |  +23.14  102 |  Syracuse
  35  Lincoln Williams          =  +4.89      207  |   +3.83   13 |   +1.06  633 |  +31.71   10 |  Illinois
  36  JJ Andrews                =  +4.86      268  |   +2.16  208 |   +2.70   46 |  +22.63  117 |  Arkansas
  37  Josh Clark                =  +4.85      192  |   +3.01   49 |   +1.84  192 |  +29.96   19 |  Marquette
  38  Samet Yigitoglu           =  +4.83      279  |   +1.94  282 |   +2.89   31 |  +29.73   21 |  Indiana
  39  Urban Klavzar             =  +4.79      300  |   +2.82   79 |   +1.97  161 |  +22.20  124 |  Florida
  40  Coen Carr                 =  +4.78      284  |   +2.50  135 |   +2.28   99 |  +22.13  125 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Ethan Brown               =  +4.75      345  |   +2.56  119 |   +2.19  118 |  +27.37   38 |  Illinois
  42  Jalil Bethea              =  +4.73      306  |   +2.08  232 |   +2.65   51 |  +23.20  100 |  Pittsburgh
  43  Thijs De Ridder           =  +4.72      355  |   +2.94   62 |   +1.78  208 |  +23.32   96 |  Virginia
  44  Miles Heide               =  +4.71      244  |   +1.55  452 |   +3.16   17 |  +24.34   75 |  Virginia Tech
  45  Braylon Mullins           =  +4.70      365  |   +3.46   23 |   +1.24  504 |  +18.24  234 |  UConn
  46  Chase Foster              =  +4.70      413  |   +2.95   60 |   +1.75  222 |  +19.84  185 |  Pittsburgh
  47  Asim Djulovic             =  +4.67      391  |   +2.97   57 |   +1.71  251 |  +14.73  409 |  Butler
  48  Jake Hall                 =  +4.65      434  |   +2.09  226 |   +2.56   57 |  +12.27  545 |  New Mexico
  49  Cruz Davis                =  +4.62      398  |   +1.04  737 |   +3.58    7 |  +20.30  175 |  Texas Tech
  50  Eric Dailey Jr.           =  +4.61      360  |   +1.92  295 |   +2.70   45 |  +25.44   64 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Braden Huff               =  +4.60      346  |   +2.49  138 |   +2.10  133 |  +12.42  535 |  Gonzaga
  52  Brandon Williams          =  +4.58      226  |   +2.38  155 |   +2.19  117 |  +33.59    6 |  UCLA
  53  Jamichael Stillwell       =  +4.57      277  |   +1.83  326 |   +2.74   41 |  +24.10   83 |  Texas Tech
  54  Joe Philon III            =  +4.57      267  |   +2.84   76 |   +1.73  233 |  +29.72   22 |  UCLA
  55  Joseph Tugler             =  +4.55      330  |   +2.84   77 |   +1.71  246 |  +21.11  153 |  Houston
  56  David Punch               =  +4.52      370  |   +3.42   25 |   +1.11  606 |  +25.84   56 |  Texas
  57  Thomas Haugh              =  +4.52      411  |   +3.82   14 |   +0.70  919 |  +17.02  294 |  Florida
  58  Alijah Arenas             =  +4.50      421  |   +2.25  187 |   +2.25  109 |  +17.81  254 |  Southern California
  59  Ilias Kamardine           =  +4.49      395  |   +2.02  254 |   +2.47   69 |  +24.12   80 |  Ole Miss
  60  Caleb Gaskins             =  +4.47      294  |   +1.16  660 |   +3.31   13 |  +31.42   11 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Tre Singleton             =  +4.45      375  |   +1.31  574 |   +3.13   19 |  +21.21  149 |  Iowa St.
  62  Pavle Nikolic             =  +4.45      205  |   +2.20  199 |   +2.25  110 |  +29.01   26 |  Murray St.
  63  Jeremy Dent-Smith         =  +4.44      396  |   +3.62   19 |   +0.82  813 |  +13.23  486 |  Saint Mary's (CA)
  64  Michael Ruzic             =  +4.43      320  |   +2.83   78 |   +1.60  301 |  +25.37   66 |  LSU
  65  Jayden Ross               =  +4.43      382  |   +2.17  206 |   +2.26  106 |  +17.84  252 |  UConn
  66  Matas Vokietaitis         =  +4.42      351  |   +1.64  401 |   +2.78   37 |  +27.01   42 |  Texas
  67  Adonis Ratliff            =  +4.40      271  |   +2.62  104 |   +1.78  210 |  +24.30   76 |  Southern California
  68  Baba Oladotun             =  +4.39      239  |   +1.50  478 |   +2.89   30 |  +17.58  269 |  Maryland
  69  Amari Allen               =  +4.39      424  |   +2.89   71 |   +1.50  362 |   +7.37  940 |  Alabama
  70  Jeremy Fears Jr.          =  +4.38      381  |   +2.07  237 |   +2.31   92 |  +18.06  243 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Cale Jacobsen             =  +4.38      346  |   +1.09  704 |   +3.29   14 |  +23.05  105 |  Nebraska
  72  Gavin Hightower           =  +4.37      255  |   -0.11 1825 |   +4.48    2 |  +17.68  263 |  Providence
  73  Bryce Lindsay             =  +4.36      335  |   +2.86   73 |   +1.50  364 |  +24.11   82 |  Indiana
  74  Robert Fields             =  +4.35      325  |   +2.78   84 |   +1.57  327 |  +23.39   93 |  Texas St.
  75  JJ Mandaquit              =  +4.33      452  |   +1.82  329 |   +2.51   63 |  +18.75  220 |  Arizona
  76  Isaiah Johnson            =  +4.32      386  |   +2.28  178 |   +2.04  142 |  +23.67   91 |  Texas
  77  Jalen Cox                 =  +4.32      198  |   +1.30  584 |   +3.02   22 |  +30.49   15 |  Southern California
  78  Ryan Prather Jr.          =  +4.31      380  |   +2.07  234 |   +2.24  111 |  +21.24  148 |  Iowa St.
  79  Isaac Asuma               =  +4.29      382  |   +2.02  252 |   +2.27  103 |  +17.52  271 |  Minnesota
  80  J.P. Estrella             =  +4.28      337  |   +3.40   27 |   +0.88  762 |  +11.85  567 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Kevair Kennedy            =  +4.25      461  |   +3.20   37 |   +1.05  638 |  +16.42  319 |  Wake Forest
  82  Kashie Natt               =  +4.25      371  |   +3.23   36 |   +1.02  655 |  +18.50  225 |  Oklahoma St.
  83  Trevan Leonhardt          =  +4.24      227  |   +2.65   98 |   +1.60  307 |  +30.99   13 |  Nebraska
  84  Tae Simmons               =  +4.24      272  |   +3.10   40 |   +1.14  571 |  +19.69  191 |  San Diego St.
  85  Lovro Urbiha              =  +4.24      340  |   +2.35  161 |   +1.89  178 |  +20.30  174 |  George Washington
  86  Sebastian Williams-Adams  =  +4.22      312  |   +2.40  153 |   +1.82  198 |  +29.74   20 |  Vanderbilt
  87  Sam Lewis                 =  +4.22      364  |   +1.88  312 |   +2.34   87 |  +21.90  130 |  Virginia
  88  Chandler Bing             =  +4.22      330  |   +2.57  114 |   +1.65  271 |  +28.85   28 |  Vanderbilt
  89  Mo Dioubate               =  +4.21      346  |   +2.63  103 |   +1.58  316 |  +23.97   85 |  LSU
  90  Elijah Perryman           =  +4.20      237  |   +2.57  111 |   +1.63  291 |  +25.45   63 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Seydou Traore             =  +4.19      280  |   +2.82   80 |   +1.37  426 |  +23.72   89 |  West Virginia
  92  Brandon Benjamin          =  +4.18      284  |   +1.49  482 |   +2.69   47 |  +23.04  106 |  Boston College
  93  Leroy Blyden Jr.          =  +4.18      392  |   +1.39  530 |   +2.79   36 |  +18.08  241 |  Kansas
  94  Zak Smrekar               =  +4.17      417  |   +2.53  123 |   +1.63  285 |  +17.22  284 |  Boston College
  95  Tyran Stokes              =  +4.16      286  |   +1.87  314 |   +2.28   98 |  +18.80  216 |  Kansas
  96  Paul Djobet               =  +4.15      397  |   +2.26  185 |   +1.90  173 |  +21.21  150 |  Texas St.
  97  Tamin Lipsey              =  +4.15      389  |   -0.35 2069 |   +4.50    1 |  +21.25  147 |  Iowa St.
  98  Martin Somerville         =  +4.13      300  |   +2.79   83 |   +1.34  446 |  +24.22   77 |  West Virginia
  99  Dovydas Butka             =  +4.13      423  |   +1.65  397 |   +2.47   68 |  +12.72  519 |  Boise St.
 100  Jordan Scott              =  +4.13      321  |   +1.69  382 |   +2.44   74 |  +17.74  259 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Sananda Fru               =  +4.07      325  |   +0.95  816 |   +3.13   20 |  +21.27  145 |  Marquette
 102  Tyler Tejada              =  +4.07      351  |   +1.92  291 |   +2.15  122 |  +20.19  177 |  Cincinnati
 103  Adrien Stevens            =  +4.07      367  |   +2.68   93 |   +1.38  419 |  +19.23  207 |  Marquette
 104  Nojus Indrusaitis         =  +4.06      356  |   +2.79   82 |   +1.26  486 |  +16.18  333 |  California
 105  Vincent Iwuchukwu         =  +4.05      343  |   +4.22    8 |   -0.17 1833 |  +14.80  404 |  Georgetown
 106  Trevin Jirak              =  +4.03      255  |   +2.89   69 |   +1.13  575 |  +21.83  133 |  Iowa
 107  Blake Barkley             =  +4.02      283  |   +2.15  213 |   +1.87  185 |  +18.91  213 |  Grand Canyon
 108  Ben Hammond               =  +3.99      381  |   +2.34  164 |   +1.66  264 |  +18.41  230 |  Virginia Tech
 109  Peter Bandelj             =  +3.99      316  |   +1.49  485 |   +2.50   64 |  +15.53  363 |  Nevada
 110  Layden Blocker            =  +3.99      357  |   +0.79  930 |   +3.20   16 |  +16.60  313 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Tyler Betsey              =  +3.98      391  |   +2.52  130 |   +1.46  381 |  +17.98  245 |  BYU
 112  Kur Teng                  =  +3.98      196  |   +3.07   42 |   +0.90  745 |  +25.82   57 |  Michigan St.
 113  Cooper Koch               =  +3.96      339  |   +2.29  176 |   +1.68  257 |  +17.91  249 |  Iowa
 114  Juan Fernández            =  +3.94      339  |   +1.58  439 |   +2.36   85 |  +16.74  306 |  South Carolina
 115  Jacob Cofie               =  +3.93      310  |   +1.39  527 |   +2.54   58 |  +21.28  144 |  Southern California
 116  Stefan Vaaks              =  +3.93      312  |   +3.45   24 |   +0.48 1115 |  +26.01   53 |  Illinois
 117  Derek Dixon               =  +3.93      466  |   +1.90  303 |   +2.02  144 |  +18.16  239 |  Arizona
 118  Moustapha Thiam           =  +3.93      230  |   +2.56  116 |   +1.36  427 |  +15.16  382 |  Michigan
 119  Tyshawn Archie            =  +3.89      191  |   +1.58  437 |   +2.31   94 |  +32.00    7 |  Texas A&M
 120  Flory Bidunga             =  +3.89      375  |   +2.59  108 |   +1.30  473 |  +11.23  606 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Damarion Dennis           =  +3.87      271  |   +0.95  804 |   +2.92   28 |  +25.40   65 |  Texas Tech
 122  Trey Kaufman-Renn         =  +3.86      353  |   +1.45  498 |   +2.41   77 |  +18.31  232 |  Kansas
 123  John Blackwell            =  +3.85      366  |   +2.04  246 |   +1.82  199 |  +17.29  282 |  Duke
 124  Jesse McCulloch           =  +3.84      103  |   +2.14  217 |   +1.71  250 |  +33.97    4 |  Michigan St.
 125  Somto Cyril               =  +3.84      288  |   +1.96  278 |   +1.87  183 |  +28.02   34 |  Miami (FL)
 126  Josh Hubbard              =  +3.84      461  |   +2.26  184 |   +1.57  322 |  +12.45  534 |  Mississippi St.
 127  Leonardo Marangon         =  +3.83      210  |   +1.94  283 |   +1.89  179 |  +16.42  321 |  Providence
 128  Simon Majok               =  +3.82      213  |   +1.36  543 |   +2.47   70 |  +20.26  176 |  Nevada
 129  Aiden Sherrell            =  +3.80      375  |   +2.30  171 |   +1.49  368 |  +25.57   61 |  Indiana
 130  Junior County             =  +3.79      225  |   +2.13  219 |   +1.66  262 |  +20.97  159 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Brenen Lorient            =  +3.79      304  |   +2.53  125 |   +1.26  489 |  +20.86  161 |  West Virginia
 132  Tyler Boston              =  +3.78      385  |   +0.45 1227 |   +3.33   10 |  +16.74  305 |  Seattle U
 133  Mark Morano               =  +3.78      287  |   +1.99  266 |   +1.79  207 |  +26.75   44 |  Syracuse
 134  Jackson McAndrew          =  +3.78      304  |   +3.29   31 |   +0.48 1110 |  +12.93  506 |  Creighton
 135  Miles Sadler              =  +3.77      388  |   +2.81   81 |   +0.96  713 |  +19.94  183 |  West Virginia
 136  Kael Combs                =  +3.77      251  |   +2.68   94 |   +1.08  621 |  +19.97  181 |  Iowa
 137  Jackson Shelstad          =  +3.76      428  |   +1.24  612 |   +2.52   59 |  +10.19  687 |  Louisville
 138  Hampton Sanders           =  +3.75      268  |   +2.95   61 |   +0.81  827 |  +16.28  327 |  Columbia
 139  Jayden Leverett           =  +3.71      129  |   +2.01  259 |   +1.70  252 |  +38.72    1 |  Vanderbilt
 140  Mike McNair, Jr.          =  +3.70      341  |   +2.31  169 |   +1.38  417 |  +11.29  601 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jacob Walker              =  +3.70      359  |   +2.00  263 |   +1.70  254 |  +17.69  261 |  Oklahoma St.
 142  Luke Almodovar            =  +3.68      324  |   +2.96   59 |   +0.73  890 |   +8.50  836 |  Memphis
 143  Chance Mallory            =  +3.68      346  |   +2.97   58 |   +0.72  898 |  +20.56  168 |  Virginia
 144  Isaac Garrett             =  +3.66      320  |   +1.95  280 |   +1.72  241 |  +18.51  224 |  High Point
 145  Jalen Shelley             =  +3.66      340  |   +2.57  113 |   +1.09  613 |  +19.56  196 |  Texas A&M
 146  Santiago Trouet           =  +3.66      274  |   +1.64  406 |   +2.02  146 |  +25.73   58 |  Ole Miss
 147  Ivan Kharchenkov          =  +3.65      368  |   +2.66   96 |   +1.00  684 |  +18.06  242 |  Arizona
 148  Skyy Clark                =  +3.64      453  |   +2.89   68 |   +0.74  874 |  +20.69  165 |  LSU
 149  Amadou Seini              =  +3.63      191  |   +1.38  536 |   +2.26  107 |  +27.97   35 |  West Virginia
 150  Ace Glass III             =  +3.63      315  |   +2.05  243 |   +1.58  317 |  +28.43   31 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Seth Trimble              =  +3.63      246  |   +2.41  151 |   +1.22  511 |  +11.19  609 |  Louisville
 152  Justin Ray                =  +3.63      384  |   +4.47    5 |   -0.84 2524 |  +16.62  312 |  Wake Forest
 153  Alex Condon               =  +3.63      365  |   +1.91  296 |   +1.72  244 |  +17.01  296 |  Florida
 154  Preston Edmead            =  +3.62      423  |   +3.99   11 |   -0.36 2040 |  +16.19  332 |  NC State
 155  Keanu Dawes               =  +3.61      285  |   +1.98  268 |   +1.63  289 |  +20.36  173 |  Kansas
 156  Blake Harper              =  +3.59      378  |   +2.76   85 |   +0.83  807 |  +14.36  428 |  VCU
 157  Mason Williams            =  +3.59      312  |   +1.87  316 |   +1.72  239 |  +17.67  264 |  Seattle U
 158  Davi Remagen              =  +3.58      333  |   +2.28  177 |   +1.30  472 |   +8.04  873 |  UT Martin
 159  Brayden Fagbemi           =  +3.58      174  |   +1.52  465 |   +2.06  137 |  +19.52  197 |  UC Davis
 160  Christian Bliss           =  +3.58      294  |   +0.83  900 |   +2.75   40 |  +15.66  354 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Leon Bond III             =  +3.58      229  |   +0.44 1243 |   +3.13   18 |  +23.72   90 |  Iowa St.
 162  Baye Ndongo               =  +3.57      408  |   +2.29  175 |   +1.29  476 |  +17.09  288 |  Pittsburgh
 163  Blake Ellwein             =  +3.56      129  |   +1.75  352 |   +1.81  203 |  +22.88  110 |  South Dakota St.
 164  Chase McCarty             =  +3.56      232  |   +0.90  853 |   +2.66   50 |  +20.84  162 |  Houston
 165  Chance Gladden            =  +3.55      329  |   +3.26   33 |   +0.29 1335 |  +15.62  357 |  San Diego St.
 166  Jason Rivera-Torres       =  +3.54      318  |   +1.16  652 |   +2.38   82 |  +16.35  323 |  High Point
 167  Elijah Williams           =  +3.54      221  |   +2.51  133 |   +1.04  646 |  +20.53  169 |  Baylor
 168  Abass Bodija              =  +3.54      282  |   +1.16  654 |   +2.38   83 |  +14.99  392 |  Fordham
 169  DeWayne Brown II          =  +3.53      343  |   +1.09  703 |   +2.44   75 |  +13.41  480 |  Tennessee
 170  Keyshawn Hall             =  +3.53      455  |   +2.37  156 |   +1.15  561 |  +16.55  315 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Joel Foxwell              =  +3.52      444  |   +1.59  432 |   +1.92  168 |  +14.71  410 |  Arizona St.
 172  Sadiq White Jr.           =  +3.51      286  |   +1.88  310 |   +1.63  293 |  +21.82  134 |  Syracuse
 173  DJ Thomas                 =  +3.51      306  |   +0.54 1147 |   +2.96   24 |  +18.76  218 |  TCU
 174  Dame Sarr                 =  +3.49      340  |   +1.12  680 |   +2.37   84 |  +17.88  251 |  Duke
 175  Thomas Dowd               =  +3.49      325  |   +0.16 1522 |   +3.33   11 |  +18.44  227 |  Auburn
 176  Javan Buchanan            =  +3.48      241  |   +1.81  335 |   +1.67  260 |  +22.45  119 |  West Virginia
 177  David Iweze               =  +3.48      132  |   +2.42  149 |   +1.06  629 |  +31.17   12 |  Cincinnati
 178  BJ Davis                  =  +3.46      391  |   +0.98  783 |   +2.48   67 |  +10.16  694 |  Creighton
 179  Benjamin Bill             =  +3.46      303  |   +2.50  136 |   +0.96  710 |  +13.16  490 |  St. Bonaventure
 180  Quentin Jones             =  +3.44      414  |   +2.92   64 |   +0.53 1069 |  +14.83  401 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Riley Allenspach          =  +3.44      186  |   +2.54  121 |   +0.90  753 |  +25.92   55 |  Cincinnati
 182  Tim Ibukunoluwa           =  +3.44      502  |   +2.02  251 |   +1.41  404 |   +8.25  850 |  Siena
 183  Gavin Walsh               =  +3.42      340  |   +3.23   35 |   +0.18 1451 |  +13.53  469 |  UNCW
 184  DJ Hall                   =  +3.40      387  |   +3.04   46 |   +0.37 1230 |  +19.66  192 |  Texas St.
 185  Isaac Williams            =  +3.40      266  |   +1.48  488 |   +1.92  169 |  +18.19  238 |  Baylor
 186  Luka Bogavac              =  +3.40      198  |   +1.35  549 |   +2.05  140 |  +21.84  132 |  Oklahoma St.
 187  Delrecco Gillespie        =  +3.39      298  |   +1.26  602 |   +2.14  124 |  +19.13  209 |  Houston
 188  Kyler Theophile           =  +3.39      280  |   +2.23  191 |   +1.15  565 |  +11.74  576 |  Kennesaw St.
 189  Berke Buyuktuncel         =  +3.38      320  |   +2.09  227 |   +1.29  474 |  +26.72   45 |  Vanderbilt
 190  Chauncey Wiggins          =  +3.38      165  |   +2.18  204 |   +1.20  529 |  +15.65  355 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Patrick Ngongba           =  +3.37      282  |   +0.73  983 |   +2.63   52 |  +17.97  246 |  Duke
 192  Trent Pierce              =  +3.36      345  |   +2.37  157 |   +0.99  688 |  +14.23  432 |  Missouri
 193  Tristan Reed              =  +3.36      282  |   +2.11  223 |   +1.25  493 |  +15.01  390 |  Mississippi St.
 194  Kellen Pickett            =  +3.35      378  |   +2.34  163 |   +1.01  670 |  +11.35  599 |  Wright St.
 195  Damarius Owens            =  +3.35      232  |   +1.25  603 |   +2.09  134 |  +22.64  115 |  Marquette
 196  Jayden Reid               =  +3.34      452  |   +1.84  325 |   +1.51  358 |   +7.33  946 |  Memphis
 197  William Berg              =  +3.34      270  |   +1.66  394 |   +1.68  258 |  +14.94  397 |  Wichita St.
 198  Jamichael Davis           =  +3.31      253  |   +2.40  152 |   +0.91  738 |  +17.09  289 |  Rutgers
 199  Latrell Allmond           =  +3.30      205  |   +1.73  362 |   +1.57  324 |  +23.37   95 |  Oklahoma St.
 200  Brandon Lee               =  +3.29      348  |   +2.84   75 |   +0.45 1147 |  +13.05  500 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Michael Cooper            =  +3.29      354  |   +2.08  233 |   +1.21  519 |  +13.44  479 |  California
 202  Dior Johnson              =  +3.28      457  |   +2.53  128 |   +0.76  857 |   +8.05  871 |  UCF
 203  Damari Wheeler-Thomas     =  +3.28      429  |   +2.36  159 |   +0.92  730 |  +10.99  628 |  Boise St.
 204  Bryson Howard             =  +3.28      132  |   +1.39  529 |   +1.89  176 |  +27.07   41 |  Duke
 205  Rihards Vavers            =  +3.25      376  |   +1.90  304 |   +1.36  438 |   +8.58  830 |  Memphis
 206  Anthony Brown Jr          =  +3.23      223  |   +1.22  626 |   +2.01  149 |  +28.54   30 |  Vanderbilt
 207  Jaxon Kohler              =  +3.23      330  |   +2.26  183 |   +0.96  709 |  +18.42  229 |  BYU
 208  Na'jai Hines              =  +3.22      304  |   +2.51  131 |   +0.71  901 |  +17.01  295 |  UConn
 209  Michael Gray Jr.          =  +3.22      227  |   +0.90  852 |   +2.32   91 |  +15.59  359 |  Wichita St.
 210  Nikos Chitikoudis         =  +3.22      230  |   +1.10  694 |   +2.11  129 |  +16.73  307 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Silas Demary Jr.          =  +3.21      374  |   +2.04  245 |   +1.17  550 |  +14.57  417 |  UConn
 212  Mercy Miller              =  +3.21      343  |   +2.70   91 |   +0.51 1091 |  +19.45  200 |  Houston
 213  Daniel Culberson          =  +3.21      161  |   +0.92  843 |   +2.29   97 |  +15.18  381 |  CSUN
 214  Taylen Kinney             =  +3.21      364  |   +2.29  173 |   +0.92  735 |  +16.65  310 |  Kansas
 215  Markus Burton             =  +3.20      361  |   +2.30  172 |   +0.91  743 |  +23.39   92 |  Indiana
 216  Nikola Dzepina            =  +3.20      362  |   +1.90  305 |   +1.30  469 |   +8.57  831 |  Washington
 217  Elijah Crawford           =  +3.20      397  |   +1.68  387 |   +1.52  351 |   +9.94  714 |  Villanova
 218  Jake Ensminger            =  +3.19      449  |   +1.42  508 |   +1.77  213 |   +7.72  910 |  Santa Clara
 219  Toni Bryant               =  +3.19      360  |   +1.07  719 |   +2.12  127 |  +15.82  349 |  Missouri
 220  Billy Richmond III        =  +3.18      405  |   +1.85  320 |   +1.33  449 |  +14.13  438 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Mason Williams            =  +3.18      265  |   +2.54  122 |   +0.65  952 |  +16.20  331 |  Kentucky
 222  Abdi Bashir Jr.           =  +3.18      328  |   +2.48  139 |   +0.70  918 |  +22.63  116 |  LSU
 223  Sam Alexis                =  +3.17      235  |   +2.71   90 |   +0.46 1132 |  +23.83   88 |  Indiana
 224  RJ Keene                  =  +3.17      175  |   +1.28  593 |   +1.89  177 |  +20.75  163 |  NC State
 225  Austin Rapp               =  +3.16      259  |   +1.51  472 |   +1.65  269 |  +13.15  491 |  Wisconsin
 226  Isiah Harwell             =  +3.16      314  |   +2.73   86 |   +0.43 1169 |  +10.98  630 |  Gonzaga
 227  Layne Taylor              =  +3.15      434  |   +1.51  476 |   +1.64  278 |   +9.90  719 |  Arkansas St.
 228  Nick Dorn                 =  +3.15      278  |   +1.57  445 |   +1.58  320 |  +24.13   79 |  Miami (FL)
 229  Taj DeGourville           =  +3.15      230  |   +1.62  416 |   +1.53  348 |  +21.90  131 |  Nebraska
 230  Drew Cooper               =  +3.14      171  |   +1.71  369 |   +1.43  399 |   +5.73 1081 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Joson Sanon               =  +3.14      307  |   +2.58  109 |   +0.56 1039 |  +21.45  138 |  West Virginia
 232  Isaac Carr                =  +3.14      313  |   +1.59  435 |   +1.55  338 |  +17.07  291 |  Wake Forest
 233  Corey Hadnot II           =  +3.14      240  |   +1.29  591 |   +1.85  190 |  +22.02  128 |  Houston
 234  Luke Wilson               =  +3.13      277  |   +1.86  319 |   +1.28  481 |  +21.26  146 |  Syracuse
 235  Karson Templin            =  +3.12      304  |   +2.64  101 |   +0.48 1112 |  +22.70  114 |  Utah St.
 236  Jason Schofield           =  +3.12      235  |   +2.31  170 |   +0.80  828 |  +14.15  436 |  Loyola Chicago
 237  Damon Wilkinson           =  +3.12      224  |   +1.41  514 |   +1.71  248 |  +22.91  108 |  Nebraska
 238  Sonny Wilson              =  +3.11      515  |   +3.33   29 |   -0.22 1890 |   +8.87  805 |  South Fla.
 239  Arafan Diane              =  +3.10      191  |   +1.16  658 |   +1.94  164 |  +24.52   73 |  Houston
 240  Rodney Rice               =  +3.10      380  |   +1.51  470 |   +1.59  311 |  +15.94  344 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Collin Chandler           =  +3.10      269  |   +3.58   21 |   -0.48 2163 |  +19.30  203 |  BYU
 242  Chance Westry             =  +3.10      294  |   +1.36  540 |   +1.73  229 |  +14.16  435 |  Xavier
 243  Jonathan Powell           =  +3.10      498  |   +1.04  741 |   +2.06  139 |  +15.36  375 |  Pittsburgh
 244  Dante Allen               =  +3.09      396  |   +1.62  418 |   +1.48  371 |  +22.24  123 |  Miami (FL)
 245  Rylan Griffen             =  +3.09      329  |   +0.58 1113 |   +2.51   62 |  +16.63  311 |  Texas A&M
 246  Elijah Fisher             =  +3.08      352  |   +1.63  410 |   +1.45  389 |  +11.84  568 |  Seton Hall
 247  Legend Smiley             =  +3.07      420  |   +3.33   28 |   -0.26 1919 |  +15.95  343 |  Oregon St.
 248  Rodney Brown Jr.          =  +3.07      286  |   +0.78  938 |   +2.29   96 |  +12.75  516 |  Seton Hall
 249  Armelo Boone              =  +3.07      309  |   +0.88  865 |   +2.19  115 |   +8.03  877 |  Western Ky.
 250  Brandon Bass Jr.          =  +3.07      262  |   +2.57  115 |   +0.51 1089 |  +17.04  292 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Juke Harris               =  +3.06      310  |   +0.81  919 |   +2.26  108 |  +13.95  447 |  Tennessee
 252  Kam Williams              =  +3.05      249  |   +0.67 1044 |   +2.38   80 |  +15.31  376 |  Kentucky
 253  Connor May                =  +3.04      162  |   +0.66 1049 |   +2.38   81 |   +9.65  741 |  Yale
 254  Mihailo Petrovic          =  +3.04      241  |   +0.55 1140 |   +2.49   66 |  +12.76  515 |  Seton Hall
 255  Braedan Lue               =  +3.03      189  |   +1.01  759 |   +2.02  147 |  +17.94  248 |  Tennessee
 256  Adam Olsen                =  +3.03      300  |   +1.29  589 |   +1.74  228 |  +17.40  279 |  Auburn
 257  Churchill Abass           =  +3.02      200  |   +2.26  186 |   +0.77  851 |  +13.15  492 |  UCF
 258  Latrell Davis             =  +3.02      348  |   +2.24  190 |   +0.78  839 |  +13.71  456 |  San Diego St.
 259  Sebastian Wilkins         =  +3.02      216  |   +1.15  667 |   +1.87  184 |  +18.78  217 |  Duke
 260  François Wibaut           =  +3.02      223  |   +1.50  477 |   +1.51  356 |  +13.14  493 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Tom Koppens               =  +3.01      273  |   +2.19  201 |   +0.83  808 |   +8.51  834 |  CSU Bakersfield
 262  Jaden Bailes              =  +3.01      264  |   +0.99  773 |   +2.02  145 |  +17.75  258 |  Seattle U
 263  Jalen Reece               =  +3.01      167  |   +1.36  544 |   +1.65  266 |  +25.98   54 |  Texas A&M
 264  Anthony Robinson II       =  +3.00      261  |   +1.63  409 |   +1.38  421 |  +16.10  335 |  Florida St.
 265  Kahmare Holmes            =  +2.98      220  |   +2.04  247 |   +0.95  717 |  +19.78  186 |  DePaul
 266  Kellen Thames             =  +2.98      305  |   +1.45  495 |   +1.53  346 |  +17.83  253 |  Saint Louis
 267  Blue Cain                 =  +2.98      394  |   +1.14  669 |   +1.83  195 |  +13.28  483 |  Georgia
 268  Garwey Dual               =  +2.97      210  |   +1.71  372 |   +1.27  484 |  +17.50  272 |  Syracuse
 269  Efrem Johnson             =  +2.97      212  |   +2.12  221 |   +0.85  778 |  +18.85  215 |  Virginia Tech
 270  Donovan Atwell            =  +2.97      296  |   +0.71 1004 |   +2.26  105 |  +17.44  274 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Ben Roseborough           =  +2.97      297  |   +2.13  220 |   +0.84  794 |  +10.23  686 |  Towson
 272  Tate Sage                 =  +2.97      272  |   +1.32  564 |   +1.65  274 |  +17.63  267 |  Iowa
 273  Armoni Zeigler            =  +2.96      432  |   +1.51  469 |   +1.45  394 |  +14.84  399 |  Boston College
 274  Dante Censori-Hercules    =  +2.96      212  |   +1.37  537 |   +1.58  319 |   +6.17 1038 |  Portland
 275  Elijah Mahi               =  +2.96      356  |   +2.15  210 |   +0.80  829 |   +8.66  821 |  Santa Clara
 276  Tomislav Buljan           =  +2.95      285  |   +2.48  140 |   +0.47 1124 |  +11.94  559 |  Maryland
 277  Zymicah Wilkins           =  +2.95      207  |   +2.90   66 |   +0.05 1608 |  +20.61  167 |  NC State
 278  Brooks Bahr               =  +2.95      195  |   +1.36  542 |   +1.59  310 |  +19.29  204 |  BYU
 279  KJ Lewis                  =  +2.94      366  |   +1.15  662 |   +1.79  206 |  +17.79  256 |  Southern California
 280  Ismaila Diagne            =  +2.94      319  |   +0.96  799 |   +1.98  158 |   +6.39 1014 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Kayden Mingo              =  +2.94      323  |   +1.81  333 |   +1.12  589 |  +13.60  465 |  Baylor
 282  Aaron McGee               =  +2.93      322  |   +1.45  494 |   +1.48  369 |  +13.70  459 |  Arkansas St.
 283  Oziyah Sellers            =  +2.93      427  |   +0.84  899 |   +2.09  135 |  +13.24  485 |  SMU
 284  Ryder Frost               =  +2.91      198  |   +1.33  562 |   +1.58  314 |  +23.25   98 |  George Washington
 285  Semaj Stampley            =  +2.91      270  |   +2.92   65 |   -0.00 1669 |  +11.89  564 |  South Dakota St.
 286  Daniel Freitag            =  +2.91      416  |   +3.03   47 |   -0.12 1783 |  +15.53  362 |  Oregon St.
 287  Franck Kepnang            =  +2.91      129  |   +0.50 1176 |   +2.41   79 |  +22.02  127 |  Kentucky
 288  Jaylen Crocker-Johnson    =  +2.91      365  |   +2.56  117 |   +0.34 1261 |  +14.48  422 |  Minnesota
 289  Caleb Williams            =  +2.90      231  |   +2.12  222 |   +0.79  836 |  +17.42  278 |  Auburn
 290  Alex Samodurov            =  +2.90      140  |   +1.32  571 |   +1.58  318 |  +19.48  198 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Eemeli Yalaho             =  +2.89      188  |   +2.69   92 |   +0.21 1420 |  +21.13  152 |  NC State
 292  Dylan Mingo               =  +2.89      263  |   +0.95  808 |   +1.94  165 |  +16.71  308 |  Baylor
 293  Nolan Adekunle            =  +2.89      296  |   +1.88  313 |   +1.01  674 |  +21.16  151 |  Virginia
 294  Ben Kopetzki              =  +2.88      374  |   +1.03  745 |   +1.85  191 |   +4.99 1149 |  App State
 295  Nick Janowski             =  +2.88      437  |   +1.40  519 |   +1.48  370 |  +14.82  403 |  Davidson
 296  Antwone Woolfolk          =  +2.88      271  |   +0.75  968 |   +2.12  128 |  +12.52  531 |  Miami (OH)
 297  Nasir Meyer               =  +2.87      401  |   +1.50  480 |   +1.38  420 |  +12.33  540 |  Wyoming
 298  Jarin Stevenson           =  +2.87      357  |   +1.60  431 |   +1.27  482 |   +8.03  874 |  North Carolina
 299  Mackenzie Mgbako          =  +2.87      363  |   +1.85  321 |   +1.01  665 |  +18.15  240 |  Texas A&M
 300  Eduardo Klafke            =  +2.86      438  |   +2.60  107 |   +0.27 1352 |  +10.71  653 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Solomon Callaghan         =  +2.86      367  |   +1.74  357 |   +1.12  597 |  +21.06  156 |  Utah St.
 302  Jalen Stokes              =  +2.86      331  |   +1.66  395 |   +1.20  528 |  +10.79  643 |  UC Davis
 303  Kolby King                =  +2.86      250  |   +1.72  368 |   +1.14  568 |  +17.99  244 |  Auburn
 304  Kimani Hamilton           =  +2.85      331  |   +1.25  605 |   +1.60  304 |  +12.99  503 |  Mississippi St.
 305  Luke Ertel                =  +2.85      239  |   +2.20  197 |   +0.65  950 |  +11.45  597 |  Purdue
 306  Kyan Evans                =  +2.83      393  |   +1.93  286 |   +0.90  748 |  +13.91  450 |  Minnesota
 307  Aidan Mahaney             =  +2.83      273  |   +1.64  405 |   +1.19  539 |  +14.97  395 |  UC Santa Barbara
 308  Azavier Robinson          =  +2.83      239  |   +2.53  124 |   +0.29 1319 |  +26.29   49 |  UCLA
 309  Vangelis Zougris          =  +2.82      400  |   +2.99   53 |   -0.17 1835 |  +11.00  624 |  Saint Mary's (CA)
 310  Jeremiah Anderson         =  +2.82      249  |   +1.51  471 |   +1.31  464 |   +5.03 1145 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Boden Kapke               =  +2.82      260  |   +2.17  207 |   +0.66  945 |  +23.17  101 |  Nebraska
 312  Elyjah Freeman            =  +2.82      325  |   +1.67  389 |   +1.15  566 |  +24.15   78 |  Texas
 313  Acaden Lewis              =  +2.82      452  |   +1.81  332 |   +1.00  679 |  +22.41  120 |  Miami (FL)
 314  Nolan Minessale           =  +2.82      264  |   +0.48 1194 |   +2.33   88 |  +19.39  201 |  Marquette
 315  Fred Payne                =  +2.81      349  |   +3.00   52 |   -0.18 1851 |   +9.91  718 |  Oregon
 316  MJ Collins                =  +2.81      362  |   +1.25  606 |   +1.56  331 |  +17.81  255 |  Cincinnati
 317  Jasper Johnson            =  +2.81      160  |   +0.97  786 |   +1.84  194 |  +15.69  353 |  Oregon
 318  Christian Hammond         =  +2.80      320  |   +2.55  120 |   +0.25 1376 |  +16.42  320 |  NC State
 319  Xaivian Lee               =  +2.80      274  |   -0.03 1729 |   +2.83   33 |  +11.52  592 |  Gonzaga
 320  Brian Carter Jr.          =  +2.80      320  |   +1.55  453 |   +1.25  496 |   +5.46 1113 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Gustav Winther            =  +2.80      239  |   +1.77  345 |   +1.03  653 |   +7.12  958 |  Evansville
 322  Isaiah West               =  +2.79      278  |   +0.04 1639 |   +2.75   39 |   +8.47  838 |  Belmont
 323  Terry Copeland Jr.        =  +2.79      214  |   +0.01 1671 |   +2.78   38 |  +14.79  405 |  Seton Hall
 324  Jack Stanton              =  +2.79      302  |   +1.97  275 |   +0.82  812 |   +6.08 1051 |  Princeton
 325  Corey Stephenson          =  +2.79      365  |   +1.20  633 |   +1.58  315 |  +21.75  136 |  Ole Miss
 326  Roko Prkačin              =  +2.78      359  |   +2.52  129 |   +0.26 1368 |   +9.01  790 |  Penn St.
 327  Ian Inman                 =  +2.77      288  |   +2.14  216 |   +0.63  962 |  +12.72  518 |  Colorado
 328  Jordan Butler             =  +2.77      189  |   +1.64  403 |   +1.13  580 |  +15.98  339 |  Furman
 329  Warren Keel               =  +2.76      314  |   +2.40  154 |   +0.37 1226 |   +0.97 1513 |  Radford
 330  Andrija Grbovic           =  +2.76      166  |   +1.00  766 |   +1.76  218 |  +21.41  139 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Dra Gibbs-Lawhorn         =  +2.76      355  |   +1.65  400 |   +1.11  600 |  +18.37  231 |  Texas Tech
 332  Dylan Grant               =  +2.76      254  |   +1.06  724 |   +1.70  255 |  +15.00  391 |  Charlotte
 333  Marcus Scurry             =  +2.76      253  |   +2.33  165 |   +0.43 1163 |   +9.26  768 |  SFA
 334  Felix Kossaras            =  +2.76      300  |   +1.09  707 |   +1.67  259 |  +19.46  199 |  George Washington
 335  Andrija Jelavic           =  +2.75      332  |   +1.62  413 |   +1.13  582 |  +11.16  612 |  Ohio St.
 336  Brad Longcor III          =  +2.75      390  |   +2.07  236 |   +0.68  928 |   +8.44  840 |  Santa Clara
 337  ROBBIE.AVILA              =  +2.74      188  |   +1.93  285 |   +0.81  818 |  +17.90  250 |  TCU
 338  Barrington Hargress       =  +2.73      403  |   +1.88  311 |   +0.85  789 |   +9.47  754 |  Colorado
 339  Luigi Suigo               =  +2.73      320  |   +0.66 1050 |   +2.06  138 |   +9.12  780 |  Villanova
 340  Denzel Aberdeen           =  +2.72      369  |   +2.61  106 |   +0.12 1529 |  +15.44  373 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Omari Witherspoon         =  +2.71      323  |   +0.26 1423 |   +2.45   73 |  +18.44  228 |  George Washington
 342  Edwin Suarez Jr.          =  +2.71      180  |   +2.14  215 |   +0.57 1023 |   +9.55  747 |  Temple
 343  London Jemison            =  +2.71      247  |   +3.04   45 |   -0.33 1993 |  +10.98  629 |  Alabama
 344  Kyle Jorgensen            =  +2.71      385  |   +1.56  449 |   +1.15  563 |   +7.23  952 |  Colorado St.
 345  Arminas Vilkas            =  +2.70      275  |   +1.85  322 |   +0.85  785 |   +6.73  980 |  UT Martin
 346  Jordan Ross               =  +2.70      330  |   +1.97  274 |   +0.73  891 |  +13.25  484 |  California
 347  Xavion Staton             =  +2.69      358  |   +3.00   51 |   -0.31 1974 |  +17.43  276 |  Oregon St.
 348  Jahda Swann               =  +2.69      116  |   +1.14  674 |   +1.55  337 |  +22.06  126 |  UCF
 349  Tahj Staveskie            =  +2.69      285  |   +0.67 1043 |   +2.02  148 |  +12.78  514 |  Akron
 350  T.O. Barrett              =  +2.69      179  |   +0.56 1130 |   +2.13  126 |  +28.72   29 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Rueben Chinyelu           =  +2.68      318  |   +3.41   26 |   -0.72 2401 |  +16.91  297 |  Florida
 352  Thierry Darlan            =  +2.68      284  |   +3.13   39 |   -0.44 2121 |   +8.44  841 |  Santa Clara
 353  Kaden Gumbs               =  +2.68      245  |   +1.69  378 |   +0.98  695 |  +23.89   87 |  Texas St.
 354  Jack Benter               =  +2.67      317  |   +1.84  323 |   +0.83  803 |  +12.39  536 |  Purdue
 355  Aaron Bradshaw            =  +2.67      228  |   +1.04  738 |   +1.63  288 |   +8.79  811 |  Tennessee St.
 356  Jordan Pope               =  +2.66      367  |   +2.08  231 |   +0.58 1016 |  +17.04  293 |  Texas A&M
 357  Bangot Dak                =  +2.65      205  |   +1.63  408 |   +1.02  659 |  +28.12   33 |  Vanderbilt
 358  Kingston Tosi             =  +2.65      344  |   +1.55  456 |   +1.11  608 |  +21.10  154 |  Utah St.
 359  Tre Holloman              =  +2.65      359  |   +1.55  455 |   +1.10  609 |  +11.90  561 |  Grand Canyon
 360  Cameron Williams          =  +2.64      137  |   +1.39  522 |   +1.25  499 |  +25.70   59 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Sharron Young             =  +2.63      359  |   +0.84  897 |   +1.80  204 |   +5.84 1074 |  Western Ky.
 362  James Scott               =  +2.63      336  |   +1.89  309 |   +0.75  871 |  +13.70  458 |  Georgia
 363  Jean Aranguren            =  +2.63      331  |   +2.01  258 |   +0.62  977 |  +17.56  270 |  George Washington
 364  Petar Majstorovic         =  +2.63      353  |   +1.70  374 |   +0.93  724 |  +10.18  689 |  Pepperdine
 365  Christian Collins         =  +2.63      238  |   +1.02  757 |   +1.61  297 |  +18.21  237 |  Southern California
 366  C.J. Cox                  =  +2.63      353  |   +3.05   43 |   -0.42 2104 |  +11.18  611 |  Purdue
 367  Tyler Perkins             =  +2.62      427  |   +0.43 1262 |   +2.19  116 |   +8.07  870 |  Villanova
 368  Will Hornseth             =  +2.62      340  |   +2.36  160 |   +0.27 1354 |  +22.51  118 |  Utah St.
 369  Mading Kuany              =  +2.62      129  |   +0.97  792 |   +1.65  270 |  +21.93  129 |  Georgia
 370  Jaden Toombs              =  +2.61      352  |   +2.01  260 |   +0.61  993 |  +14.77  406 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Daniel Jacobsen           =  +2.61      365  |   +2.48  141 |   +0.14 1499 |  +10.67  656 |  Purdue
 372  Josh Pascarelli           =  +2.61      427  |   +0.96  796 |   +1.64  281 |   +5.07 1142 |  Colorado St.
 373  Derrion Reid              =  +2.60      375  |   +1.13  676 |   +1.47  377 |  +11.80  569 |  Oklahoma
 374  Keitenn Bristow           =  +2.60      147  |   +1.04  742 |   +1.56  330 |  +16.88  301 |  Alabama
 375  Dimp Pernell              =  +2.60      323  |   +0.32 1355 |   +2.27  100 |  +21.34  143 |  Texas St.
 376  Tariq Francis             =  +2.60      332  |   +1.79  340 |   +0.81  819 |  +13.06  498 |  Rutgers
 377  Torey Alston              =  +2.59      295  |   +3.00   50 |   -0.41 2089 |  +14.40  427 |  VCU
 378  Ahmad Nowell              =  +2.59      267  |   +1.89  308 |   +0.71  908 |  +16.88  300 |  VCU
 379  Isaiah Denis              =  +2.59      119  |   +1.15  666 |   +1.45  393 |  +19.62  194 |  North Carolina
 380  Sergej Macura             =  +2.59      101  |   +0.98  775 |   +1.60  300 |  +37.84    2 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Malique Ewin              =  +2.59      280  |   +2.23  193 |   +0.36 1241 |  +10.66  658 |  Oregon
 382  Rubén Prey                =  +2.59      376  |   +0.98  776 |   +1.60  303 |  +15.53  365 |  St. John's (NY)
 383  Ousmane Ndiaye            =  +2.59      192  |   +2.16  209 |   +0.43 1170 |  +15.03  388 |  Kentucky
 384  Fredrick King             =  +2.58      152  |   +2.08  229 |   +0.50 1094 |  +13.22  487 |  Creighton
 385  Derwin Hodge              =  +2.58      215  |   +0.63 1073 |   +1.95  163 |   +2.63 1355 |  South Carolina St.
 386  Wes Enis                  =  +2.57      462  |   +2.01  261 |   +0.57 1027 |   +7.82  904 |  Creighton
 387  Logan Carey               =  +2.57      228  |   +1.04  736 |   +1.53  347 |  +15.09  387 |  Saint Joseph's
 388  Hayden Jones              =  +2.57      196  |   +0.78  936 |   +1.79  205 |  +10.39  678 |  Wisconsin
 389  Kristian Payne            =  +2.57      129  |   +1.01  761 |   +1.56  334 |  +14.58  416 |  CSU Bakersfield
 390  Gavin Ward                =  +2.57      298  |   +1.73  363 |   +0.84  795 |   +5.24 1134 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Teagan Moore              =  +2.57      340  |   +1.32  567 |   +1.25  497 |   +6.78  975 |  Western Ky.
 392  Darin Smith, Jr.          =  +2.56      223  |   +2.42  150 |   +0.14 1489 |  +16.56  314 |  Rutgers
 393  Myles Colvin              =  +2.55      224  |   +0.91  844 |   +1.64  283 |  +18.30  233 |  Cincinnati
 394  Mantas Juzenas            =  +2.54      492  |   +2.47  142 |   +0.08 1575 |   +9.66  739 |  Saint Mary's (CA)
 395  Jared Turner              =  +2.54      351  |   +2.23  192 |   +0.31 1298 |   +8.41  842 |  Old Dominion
 396  Matas Deniusas            =  +2.54      290  |   +1.30  582 |   +1.24  503 |  +15.40  374 |  Rhode Island
 397  Tru Washington            =  +2.54      407  |   +0.89  858 |   +1.64  275 |  +10.62  661 |  Xavier
 398  Alex Lloyd                =  +2.53      162  |   +2.50  137 |   +0.04 1621 |  +24.68   71 |  Florida
 399  Justin Pippen             =  +2.52      373  |   +2.20  196 |   +0.32 1282 |   +9.29  765 |  Ohio St.
 400  Josiah Moseley            =  +2.52      180  |   -0.68 2351 |   +3.20   15 |  +24.02   84 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Evan Ipsaro               =  +2.52      327  |   +1.19  642 |   +1.33  448 |  +10.41  675 |  Miami (OH)
 402  Trey Parker               =  +2.52      302  |   +0.67 1046 |   +1.85  189 |  +11.25  604 |  Seton Hall
 403  Christian Jones           =  +2.52      278  |   +1.98  272 |   +0.54 1056 |  +19.96  182 |  Murray St.
 404  Caden Hinker              =  +2.52      314  |   +2.66   97 |   -0.14 1805 |   +9.39  758 |  Lamar University
 405  Christian Gurdak          =  +2.51      275  |   +2.15  211 |   +0.36 1234 |  +13.78  454 |  Rutgers
 406  Josh Scovens              =  +2.51      455  |   +1.38  532 |   +1.13  584 |  +14.07  441 |  Davidson
 407  Mekhi Wallace             =  +2.49      134  |   +1.06  725 |   +1.43  400 |   +6.83  972 |  A&M-Corpus Christi
 408  Jahari Long               =  +2.49      343  |   +1.44  501 |   +1.05  636 |  +12.60  526 |  Wichita St.
 409  Aaron McBride             =  +2.49      332  |   +0.91  848 |   +1.59  313 |   +6.24 1033 |  LMU (CA)
 410  Miro Little               =  +2.48      252  |   +0.87  871 |   +1.62  296 |  +15.09  386 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Marcus Spears Jr.         =  +2.48      288  |   +0.48 1198 |   +2.00  151 |  +23.12  104 |  Texas
 412  Jackson Fields            =  +2.47      309  |   +1.91  299 |   +0.56 1035 |   +9.94  715 |  Georgia Tech
 413  Jaden Henley              =  +2.47      378  |   +0.39 1298 |   +2.08  136 |  +12.85  511 |  Grand Canyon
 414  Lateef Patrick Jr         =  +2.46      331  |   +3.08   41 |   -0.62 2300 |  +11.90  562 |  Fordham
 415  James Nnaji               =  +2.46       99  |   +0.22 1462 |   +2.24  112 |  +26.62   46 |  George Mason
 416  Rowan Brumbaugh           =  +2.46      275  |   +0.82  911 |   +1.64  280 |  +13.46  477 |  SMU
 417  Blake Buchanan            =  +2.46      286  |   -0.39 2114 |   +2.85   32 |  +21.08  155 |  Iowa St.
 418  Alex Steen                =  +2.45      239  |   +2.29  174 |   +0.16 1475 |  +16.65  309 |  Florida St.
 419  Amarri Monroe             =  +2.45      294  |   +2.08  230 |   +0.37 1223 |  +19.97  180 |  Syracuse
 420  Brock Harding             =  +2.45      435  |   +2.05  242 |   +0.40 1198 |  +13.93  448 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Paul McNeil, Jr.          =  +2.45      452  |   +1.59  434 |   +0.85  781 |  +13.65  461 |  NC State
 422  Keyshuan Tillery          =  +2.44      417  |   +2.10  225 |   +0.34 1260 |  +10.17  691 |  Charlotte
 423  Magoon Gwath              =  +2.44      248  |   +0.62 1076 |   +1.81  202 |  +16.15  334 |  DePaul
 424  Jacob Bannarbie           =  +2.43      284  |   +0.86  875 |   +1.57  328 |   +8.87  804 |  Providence
 425  Davion Thompson           =  +2.43      374  |   +1.95  281 |   +0.48 1108 |  +13.80  452 |  Arkansas
 426  Zoom Diallo               =  +2.43      370  |   +0.97  784 |   +1.45  386 |  +11.77  572 |  Kentucky
 427  Elzie Harrington          =  +2.42      350  |   +1.10  699 |   +1.32  454 |  +13.02  502 |  San Diego St.
 428  Chris Loofe               =  +2.41      288  |   +0.97  791 |   +1.45  391 |  +14.00  443 |  Tulsa
 429  Parker Gerrits            =  +2.41      322  |   +0.88  863 |   +1.53  345 |  +13.21  488 |  Wyoming
 430  Dominick Stewart          =  +2.41      395  |   +1.62  417 |   +0.79  833 |   +8.75  812 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Anthony Felesi            =  +2.41      349  |   +0.26 1424 |   +2.15  121 |  +15.93  346 |  Oklahoma St.
 432  Ofri Naveh                =  +2.41      299  |   +1.61  421 |   +0.80  832 |   +4.53 1198 |  Middle Tenn.
 433  Mekhi Mason               =  +2.40      426  |   +1.33  560 |   +1.07  627 |   +9.07  783 |  San Jose St.
 434  Sam Hughes                =  +2.40      351  |   +1.12  688 |   +1.29  477 |   +7.35  942 |  Boston U.
 435  Luca Vincini              =  +2.40      151  |   +1.19  637 |   +1.21  520 |  +19.73  189 |  San Diego St.
 436  Matthew Willenborg        =  +2.40      284  |   +1.57  441 |   +0.83  806 |   +8.32  844 |  Cal St. Fullerton
 437  Robert Miller III         =  +2.40      198  |   +1.27  594 |   +1.13  579 |  +22.81  111 |  Miami (FL)
 438  Antwane Daniels           =  +2.40      162  |   +0.26 1420 |   +2.14  123 |  +13.03  501 |  Kennesaw St.
 439  Lefteris Liotopoulos      =  +2.40      223  |   +0.72 1000 |   +1.68  256 |  +17.23  283 |  St. John's (NY)
 440  Kalek House               =  +2.38      243  |   +1.23  615 |   +1.16  560 |  +12.18  551 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  AJ Levine                 =  +2.38      158  |   +0.09 1594 |   +2.29   95 |  +12.92  509 |  Penn
 442  Bubz Alvarez              =  +2.38      261  |   +1.61  423 |   +0.77  850 |  +10.89  634 |  Houston Christian
 443  ZZ Clark                  =  +2.37      253  |   +1.45  496 |   +0.92  728 |   +6.17 1037 |  William & Mary
 444  Jalen Haynes              =  +2.37      394  |   +1.94  284 |   +0.43 1167 |   +8.14  863 |  Southern Ill.
 445  Trey McKenney             =  +2.36      441  |   +2.51  132 |   -0.15 1811 |   +8.59  828 |  Michigan
 446  Cord Stansberry           =  +2.36      159  |   +1.75  355 |   +0.61  988 |  +13.10  495 |  Missouri
 447  Kamrin Oriol              =  +2.36      187  |   +2.27  180 |   +0.09 1571 |  +15.25  379 |  Akron
 448  Justin Begg               =  +2.36      293  |   +1.44  504 |   +0.92  732 |   +1.98 1421 |  Sam Houston
 449  Nate Pickens              =  +2.35      223  |   +1.14  671 |   +1.21  517 |  +17.66  265 |  BYU
 450  Roman Domon               =  +2.35      475  |   +1.64  404 |   +0.71  904 |  +17.65  266 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Austin Herro              =  +2.35      272  |   +1.96  279 |   +0.39 1205 |   +7.56  926 |  St. Thomas (MN)
 452  Promis N'Landu            =  +2.35      239  |   +1.83  327 |   +0.52 1079 |  +19.63  193 |  George Washington
 453  Bruce Branch III          =  +2.34      401  |   -0.58 2267 |   +2.92   26 |  +15.69  352 |  BYU
 454  Kanon Catchings           =  +2.34      363  |   +1.15  665 |   +1.19  540 |  +12.03  555 |  Georgia
 455  Isaiah Sy                 =  +2.34      241  |   +0.45 1242 |   +1.89  175 |  +14.82  402 |  San Diego St.
 456  Chase Thompson            =  +2.34      369  |   -0.07 1782 |   +2.41   78 |   +5.66 1094 |  Clemson
 457  Jeremiah Wilkinson        =  +2.33      246  |   +0.55 1138 |   +1.78  209 |  +19.09  212 |  Arkansas
 458  Jax Kerr                  =  +2.32      210  |   +2.35  162 |   -0.03 1691 |  +19.85  184 |  Saint Louis
 459  Hudson Greer              =  +2.32      261  |   -0.04 1739 |   +2.35   86 |   +9.80  727 |  Creighton
 460  Trent Lincoln             =  +2.32      172  |   +0.71 1002 |   +1.61  299 |  +22.33  121 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Jan Vide                  =  +2.32      117  |   +0.59 1101 |   +1.72  237 |  +25.30   67 |  Virginia
 462  Pietro Iannuzzi           =  +2.32      112  |   +0.50 1183 |   +1.82  197 |  +13.62  463 |  CSU Bakersfield
 463  Kevin Patton Jr.          =  +2.31      285  |   +1.86  317 |   +0.45 1150 |   -2.84 1859 |  Bethune-Cookman
 464  Reed Bailey               =  +2.31      163  |   +0.99  772 |   +1.32  457 |  +19.24  205 |  St. John's (NY)
 465  Bobby Durkin              =  +2.30      294  |   +1.68  385 |   +0.62  976 |  +14.63  412 |  Minnesota
 466  JRob Croy                 =  +2.30      245  |   +1.73  365 |   +0.57 1022 |  +18.53  222 |  Arizona St.
 467  Colben Landrew            =  +2.30      388  |   +0.95  812 |   +1.35  442 |  +12.64  525 |  UConn
 468  Tyler Johnson             =  +2.30      286  |   +0.73  987 |   +1.57  329 |  +14.84  398 |  Virginia Tech
 469  Jaylen Lawal              =  +2.29      323  |   +0.30 1381 |   +1.99  152 |  +11.99  557 |  Tulsa
 470  Juslin Bodo Bodo          =  +2.29      165  |   +1.55  450 |   +0.74  879 |  +19.57  195 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  George Kimble III         =  +2.29      247  |   +1.15  661 |   +1.13  577 |  +16.43  318 |  Auburn
 472  Efeosa Oliogu-Elabor      =  +2.29      288  |   +1.15  663 |   +1.14  569 |  +16.51  317 |  George Mason
 473  Dillon Battie             =  +2.29      317  |   +2.33  166 |   -0.04 1710 |  +11.80  570 |  Wichita St.
 474  Riley Kugel               =  +2.28      352  |   +1.99  265 |   +0.29 1320 |   +8.07  868 |  UCF
 475  Gabriel Pozzato           =  +2.28      232  |   +1.08  710 |   +1.20  526 |  +15.58  360 |  Xavier
 476  Jonah Butler              =  +2.28      176  |   +1.52  463 |   +0.76  856 |  +14.54  418 |  Stony Brook
 477  Khadim Mboup              =  +2.28      251  |   +0.68 1026 |   +1.60  306 |  +16.35  324 |  BYU
 478  Alvaro Folgueiras         =  +2.28      333  |   +1.77  344 |   +0.51 1090 |   +9.59  744 |  Louisville
 479  John Carter               =  +2.28      263  |   +0.16 1528 |   +2.11  130 |  +15.99  338 |  Davidson
 480  Jaylen Benard             =  +2.27      414  |   +2.14  214 |   +0.13 1514 |   +2.80 1338 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Jordan Burks              =  +2.27      268  |   +2.28  179 |   -0.01 1670 |  +15.51  366 |  Oklahoma St.
 482  Rakim Chaney              =  +2.27      375  |   +0.66 1053 |   +1.61  298 |   +7.22  954 |  Valparaiso
 483  Cavin Holden              =  +2.27      290  |   +2.06  238 |   +0.20 1430 |   +3.67 1266 |  Montana St.
 484  Justin Kirby              =  +2.27      308  |   +0.63 1075 |   +1.64  282 |  +10.24  684 |  Miami (OH)
 485  Garrett Sundra            =  +2.25      321  |   +1.19  643 |   +1.06  628 |  +11.13  616 |  James Madison
 486  Cooper Campbell           =  +2.24      339  |   +1.89  306 |   +0.35 1250 |  +10.05  703 |  Liberty
 487  Dillan Shaw               =  +2.24      442  |   +1.67  388 |   +0.57 1024 |  +12.83  513 |  Arizona St.
 488  Ty Owens                  =  +2.24      316  |   +1.48  491 |   +0.77  854 |   +9.69  736 |  Tennessee Tech
 489  Tahaad Pettiford          =  +2.24      297  |   +1.92  292 |   +0.32 1289 |  +15.15  384 |  Auburn
 490  Colin Porter              =  +2.24      153  |   +1.33  561 |   +0.91  737 |  +19.23  206 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Jahari Williamson         =  +2.23      359  |   +0.67 1037 |   +1.56  332 |   +9.01  788 |  Pepperdine
 492  Cade Phillips             =  +2.23      169  |   +1.02  756 |   +1.21  513 |  +28.93   27 |  Texas A&M
 493  Jacobe Coleman            =  +2.23      336  |   +0.41 1277 |   +1.82  200 |   +1.13 1486 |  Sam Houston
 494  Jacob Patrick             =  +2.23      104  |   +1.25  604 |   +0.97  702 |  +23.14  103 |  SMU
 495  Qayden Samuels            =  +2.23      284  |   +2.00  264 |   +0.23 1400 |   +5.61 1095 |  Alabama
 496  Malik Presley             =  +2.22      165  |   +1.01  758 |   +1.21  524 |  +20.67  166 |  George Mason
 497  Shon Abaev                =  +2.22      191  |   +1.05  730 |   +1.17  549 |  +21.82  135 |  Florida St.
 498  Jerrell Colbert           =  +2.21      168  |   +0.70 1011 |   +1.51  353 |  +14.67  411 |  McNeese
 499  Patrick Wessler           =  +2.21      342  |   +1.69  379 |   +0.52 1080 |  +11.10  618 |  UNCW
 500  BJ Plummer                =  +2.21      262  |   +0.30 1378 |   +1.90  171 |   +2.13 1399 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Parker Robinson           =  +2.21      157  |   +1.78  342 |   +0.43 1168 |  +22.29  122 |  Oklahoma St.
 502  Joe Sterling              =  +2.21      173  |   +1.60  428 |   +0.61  992 |  +26.36   48 |  Texas
 503  Martin Carrere            =  +2.21      119  |   +1.25  608 |   +0.95  714 |  +28.13   32 |  Virginia
 504  Amani Hansberry           =  +2.20      360  |   +1.74  359 |   +0.47 1131 |  +14.96  396 |  Virginia Tech
 505  Braden East               =  +2.20      151  |   +0.88  868 |   +1.32  453 |  +22.78  113 |  Houston
 506  Tanner Toolson            =  +2.20      341  |   +2.45  146 |   -0.25 1915 |  +15.31  377 |  TCU
 507  Louie Semona              =  +2.20      165  |   +1.45  497 |   +0.75  867 |  +12.18  550 |  Illinois St.
 508  Joshua Dent               =  +2.20      486  |   +2.25  188 |   -0.05 1719 |   +9.18  774 |  Saint Mary's (CA)
 509  Tylik Weeks               =  +2.19      400  |   +1.14  670 |   +1.05  639 |   +5.66 1092 |  Memphis
 510  Patton Pinkins            =  +2.19      343  |   +0.21 1477 |   +1.98  156 |  +21.34  142 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Gicarri Harris            =  +2.18      281  |   +2.84   74 |   -0.66 2353 |  +11.21  607 |  Purdue
 512  Owen Foxwell              =  +2.18      365  |   +0.45 1236 |   +1.73  230 |   +7.56  927 |  Wisconsin
 513  RJ Johnson                =  +2.18      358  |   +0.47 1206 |   +1.71  249 |  +11.08  619 |  Mississippi St.
 514  Noah Barnett              =  +2.18      325  |   +2.53  127 |   -0.35 2026 |   +4.02 1239 |  Vermont
 515  Efe Demirel               =  +2.17      317  |   +1.10  697 |   +1.08  624 |  +12.32  543 |  Grand Canyon
 516  Ethan Roberts             =  +2.17      334  |   +0.94  825 |   +1.23  506 |  +14.44  425 |  Notre Dame
 517  Kenny Noland              =  +2.17      161  |   +0.40 1287 |   +1.77  215 |  +15.15  383 |  Michigan
 518  Samis Calderon            =  +2.16      322  |   +0.66 1052 |   +1.50  365 |  +10.59  664 |  Butler
 519  Cam Hutson                =  +2.16      218  |   +1.45  500 |   +0.72  896 |  +18.59  221 |  Saint Louis
 520  Terrence Hill Jr.         =  +2.16      325  |   -0.12 1839 |   +2.27  101 |  +11.58  589 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Luke Moore                =  +2.16      333  |   +0.95  807 |   +1.20  525 |   +1.01 1505 |  Central Ark.
 522  Filip Petkovski           =  +2.16      314  |   +1.32  566 |   +0.83  799 |   +4.96 1154 |  UT Martin
 523  Karim Rtail               =  +2.16      210  |   +3.15   38 |   -0.99 2644 |   +5.48 1110 |  Campbell
 524  Josiah Lake II            =  +2.15      470  |   +1.79  338 |   +0.36 1240 |  +14.12  439 |  Oregon St.
 525  Baraka Okojie             =  +2.14      364  |   +0.03 1650 |   +2.11  131 |  +14.75  407 |  George Mason
 526  Gavin Placide             =  +2.14      422  |   +1.12  681 |   +1.02  661 |  +13.89  451 |  Wake Forest
 527  Braeden Shrewsberry       =  +2.13      401  |   +2.46  144 |   -0.32 1986 |  +11.89  563 |  Notre Dame
 528  DaKari Spear              =  +2.13      184  |   -0.53 2229 |   +2.66   49 |  +24.67   72 |  Texas Tech
 529  Tristian Ford             =  +2.13      393  |   +2.64   99 |   -0.51 2196 |   +8.28  847 |  Dayton
 530  Mason Klabo               =  +2.12      307  |   +2.72   88 |   -0.59 2276 |   +6.74  978 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Conrad Martinez           =  +2.12      221  |   +0.93  831 |   +1.19  541 |  +16.89  299 |  High Point
 532  Kalu Anya                 =  +2.12      168  |   +0.47 1205 |   +1.65  273 |  +21.00  157 |  Virginia
 533  KJ LaMonte                =  +2.11      331  |   +1.11  691 |   +1.00  680 |   -1.41 1715 |  Mercer
 534  Sebastian Rancik          =  +2.10      456  |   +2.02  257 |   +0.09 1566 |  +11.59  587 |  Florida St.
 535  Jahnathan Lamothe         =  +2.10      262  |   +0.25 1443 |   +1.85  188 |  +10.86  637 |  UNCW
 536  Brayden O'Connor          =  +2.09      380  |   +0.13 1565 |   +1.97  162 |  +14.51  420 |  George Mason
 537  Anthony Ponga             =  +2.09      282  |   +1.58  436 |   +0.51 1087 |   +6.85  971 |  Cal St. Fullerton
 538  Isaia Howard              =  +2.09      307  |   +1.52  464 |   +0.57 1031 |  +13.46  476 |  Iowa
 539  Goc Malual                =  +2.08      124  |   -1.24 2799 |   +3.32   12 |  +17.75  257 |  Colorado
 540  Malachi Richmond          =  +2.08      219  |   +1.30  581 |   +0.78  843 |   -0.97 1681 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  DeMarcus Surratt          =  +2.07      246  |   +1.90  302 |   +0.17 1470 |   +1.22 1481 |  Bellarmine
 542  Emmanuel Manyuon          =  +2.07      339  |   -0.20 1926 |   +2.27  102 |   +8.39  843 |  Marshall
 543  Max Vanlaningham          =  +2.06      113  |   +0.45 1239 |   +1.62  295 |   +5.31 1126 |  Long Beach St.
 544  Jordan Watford            =  +2.05      456  |   +2.50  134 |   -0.45 2135 |   +1.02 1503 |  Queens (NC)
 545  Jaxon Johnson             =  +2.05      202  |   +0.85  880 |   +1.20  535 |   +9.19  771 |  Utah
 546  Aden Holloway             =  +2.05      352  |   +1.70  376 |   +0.35 1254 |   +2.85 1333 |  Alabama
 547  Bryson Tiller             =  +2.05      377  |   +1.19  638 |   +0.85  782 |  +11.68  580 |  Missouri
 548  Jakub Nečas               =  +2.05      304  |   +0.84  898 |   +1.21  521 |  +15.57  361 |  South Carolina
 549  Naithan George            =  +2.04      458  |   +0.68 1035 |   +1.37  424 |  +14.52  419 |  Pittsburgh
 550  Filip Jovic               =  +2.04       99  |   +1.98  273 |   +0.07 1587 |  +30.26   16 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Christian Brown           =  +2.03      105  |   +1.26  598 |   +0.77  853 |  +30.01   18 |  Ole Miss
 552  Joey Chammaa              =  +2.03      428  |   +1.12  682 |   +0.91  744 |   +7.89  893 |  San Jose St.
 553  Zach Halligan             =  +2.03      193  |   +0.58 1121 |   +1.45  388 |  +13.48  473 |  Akron
 554  Aleksas Bieliauskas       =  +2.02      306  |   +0.72  992 |   +1.30  468 |  +12.97  505 |  South Carolina
 555  Timothy Bollin            =  +2.02      291  |   +0.26 1429 |   +1.77  214 |   +4.56 1195 |  Brown
 556  Tajh Ariza                =  +2.02      211  |   +0.48 1197 |   +1.54  339 |   +9.39  759 |  Oregon
 557  Imanuel Zorgvol           =  +2.02      201  |   +0.69 1015 |   +1.33  451 |   +1.43 1469 |  Hofstra
 558  Ben Waller                =  +2.02      214  |   +1.98  267 |   +0.03 1624 |   +1.53 1458 |  UC Riverside
 559  Jaion Pitt                =  +2.02      387  |   +1.16  657 |   +0.85  779 |   +6.27 1029 |  Pacific
 560  Jamarion Batemon          =  +2.01      284  |   +1.58  438 |   +0.43 1162 |  +18.52  223 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Gavin Sykes               =  +2.01      298  |   +0.38 1310 |   +1.63  284 |  +13.97  446 |  TCU
 562  Mason Bendinger           =  +2.01      200  |   +1.62  414 |   +0.38 1206 |   +8.99  791 |  Western Mich.
 563  Chris Howell              =  +2.00      240  |   +2.02  255 |   -0.02 1683 |  +11.68  581 |  New Mexico
 564  Davante Hackett           =  +2.00      223  |   +1.60  429 |   +0.40 1194 |  +10.93  632 |  Tennessee Tech
 565  Noah Taitz                =  +2.00      153  |   +0.86  879 |   +1.14  567 |   +3.14 1309 |  Lindenwood
 566  Drew Fielder              =  +1.99      290  |   +2.13  218 |   -0.14 1803 |   +5.22 1136 |  Alabama
 567  Enel St. Bernard          =  +1.99      290  |   +0.98  779 |   +1.01  669 |   +1.46 1466 |  Sam Houston
 568  Carmelo Pacheco           =  +1.99      268  |   +2.86   72 |   -0.87 2544 |   +7.89  895 |  UCF
 569  Max Weisbrod              =  +1.99      399  |   +3.64   18 |   -1.65 3050 |   +3.57 1271 |  NIU
 570  Alex Zakheim              =  +1.99      181  |   +0.90  857 |   +1.10  611 |  +11.70  578 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Deron Rippey Jr.          =  +1.99      146  |   +0.25 1441 |   +1.74  225 |  +20.46  171 |  Duke
 572  Kamai Samuels             =  +1.98      287  |   +2.58  110 |   -0.59 2273 |   +9.46  755 |  Tennessee Tech
 573  Jaden Brown               =  +1.98      149  |   +0.61 1089 |   +1.37  423 |  +11.78  571 |  Fairfield
 574  CJ Shaw                   =  +1.98      278  |   +0.58 1112 |   +1.39  412 |  +13.50  472 |  UC Santa Barbara
 575  Rob Lee Jr.               =  +1.97      258  |   +1.62  411 |   +0.34 1262 |   +6.03 1056 |  Western Mich.
 576  Darrion Williams          =  +1.96      303  |   +0.88  864 |   +1.08  619 |  +15.45  372 |  Texas Tech
 577  Jason Clarke Jr.          =  +1.96      214  |   +0.94  818 |   +1.02  662 |   +5.66 1093 |  IU Indy
 578  Micah Robinson            =  +1.96      429  |   +2.11  224 |   -0.14 1807 |  +13.07  496 |  TCU
 579  CJ Worsham                =  +1.96      205  |   +1.43  506 |   +0.53 1068 |   +3.27 1299 |  A&M-Corpus Christi
 580  Adrian Wooley             =  +1.95      393  |   +1.65  398 |   +0.31 1306 |   +7.79  905 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Roor Akhuar               =  +1.95      219  |   +0.76  966 |   +1.20  537 |  +13.38  481 |  Fordham
 582  Jalen Haralson            =  +1.95      219  |   +1.92  289 |   +0.03 1634 |  +12.21  547 |  Tennessee
 583  Xzayvier Brown            =  +1.95      328  |   +0.22 1465 |   +1.73  234 |   +8.02  878 |  Oklahoma
 584  Thomas Bassong            =  +1.95      290  |   +1.40  518 |   +0.55 1047 |  +12.67  522 |  Mississippi St.
 585  Kai Shinholster           =  +1.95      194  |   +0.44 1245 |   +1.50  361 |  +13.63  462 |  Minnesota
 586  Michael Zanoni            =  +1.95      440  |   +1.44  503 |   +0.51 1088 |   +5.85 1070 |  Penn
 587  Caleb Williams            =  +1.94      286  |   +1.35  552 |   +0.59 1007 |  +11.68  582 |  Georgetown
 588  Niccolo Moretti           =  +1.94      292  |   +1.66  393 |   +0.27 1346 |  +10.57  666 |  Lamar University
 589  Josiah Sanders            =  +1.93      117  |   +1.31  576 |   +0.62  978 |   +2.75 1344 |  Montana
 590  Kaiden Bailey             =  +1.93      185  |   +0.77  953 |   +1.16  554 |  +12.37  538 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Bryce Slay                =  +1.93      388  |   +1.25  607 |   +0.68  932 |   +7.51  930 |  Marshall
 592  Trent Perry               =  +1.93      309  |   +0.46 1213 |   +1.46  380 |  +19.76  187 |  UCLA
 593  Alex Dickeson             =  +1.92      362  |   +1.51  475 |   +0.41 1184 |   +9.36  760 |  Colorado
 594  Paulius Murauskas         =  +1.92      461  |   +1.22  621 |   +0.70  917 |  +12.67  523 |  Arizona St.
 595  Josh Gatete               =  +1.92      244  |   +1.43  505 |   +0.49 1105 |   +9.13  779 |  Air Force
 596  Zvonimir Ivisic           =  +1.92      145  |   +0.44 1247 |   +1.48  372 |  +23.96   86 |  Illinois
 597  Shaun Arnold              =  +1.91      261  |   +0.82  910 |   +1.09  614 |  +10.70  654 |  Tennessee Tech
 598  Onyx Nnani                =  +1.91      362  |   +0.62 1080 |   +1.29  475 |   -1.97 1781 |  Bryant
 599  Malik Reneau              =  +1.91      242  |   +1.39  523 |   +0.52 1081 |  +20.94  160 |  Miami (FL)
 600  Trent Mosquera            =  +1.91      358  |   +1.07  718 |   +0.84  793 |   +8.65  822 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Braden Frager             =  +1.91      382  |   +1.64  402 |   +0.27 1355 |  +18.86  214 |  Nebraska
 602  Jacolb Fredson-Cole       =  +1.90      403  |   +1.98  271 |   -0.08 1742 |   +3.55 1276 |  Georgia St.
 603  Evan Chatman              =  +1.90      201  |   -0.43 2138 |   +2.33   89 |  +15.14  385 |  Baylor
 604  Braydon Hawthorne         =  +1.89      199  |   +0.90  856 |   +1.00  683 |  +13.71  457 |  Kentucky
 605  Sekou Konneh              =  +1.89      236  |   +1.92  294 |   -0.03 1690 |  +10.41  676 |  San Diego
 606  Kory Mincy                =  +1.89      369  |   +0.56 1131 |   +1.33  450 |  +12.84  512 |  South Carolina
 607  Derin Saran               =  +1.89      413  |   +2.57  112 |   -0.68 2376 |   +7.87  897 |  Richmond
 608  Ayden Evans               =  +1.89      265  |   +0.22 1464 |   +1.66  261 |   +0.15 1591 |  Maine
 609  Jakai Newton              =  +1.88      364  |   +0.24 1450 |   +1.64  276 |   +2.62 1356 |  UMass Lowell
 610  Amari Evans               =  +1.88      224  |   +1.79  341 |   +0.09 1567 |  +25.50   62 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Myles Rigsby              =  +1.87      336  |   -0.11 1836 |   +1.99  154 |  +11.41  598 |  Tulsa
 612  Kai Rogers                =  +1.87      250  |   +0.36 1323 |   +1.51  357 |   +9.40  757 |  Oklahoma
 613  Renars Sondors            =  +1.87      213  |   +1.77  347 |   +0.11 1546 |  +11.76  575 |  Wyoming
 614  Amarion Dickerson         =  +1.87      272  |   +1.75  354 |   +0.12 1526 |  +10.83  640 |  Grand Canyon
 615  Koren Johnson             =  +1.87      189  |   -0.00 1689 |   +1.88  182 |   +6.30 1027 |  Portland St.
 616  Brogan Madson             =  +1.87      243  |   +1.03  750 |   +0.85  791 |   +7.58  925 |  St. Thomas (MN)
 617  Jacob Lanier              =  +1.87      101  |   +0.97  790 |   +0.90  752 |  +27.41   37 |  Nebraska
 618  Mike Nwoko                =  +1.87      307  |   +0.02 1657 |   +1.84  193 |  +11.60  586 |  Xavier
 619  Tavari Johnson            =  +1.86      370  |   +2.20  198 |   -0.34 2009 |   +4.17 1227 |  Col. of Charleston
 620  Martin Kheil              =  +1.86      187  |   +0.14 1546 |   +1.72  243 |   +8.10  865 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Joah Chappelle            =  +1.86      259  |   +0.45 1235 |   +1.41  405 |   +6.19 1035 |  Tulane
 622  Fawaz "Tacko" Ifaola      =  +1.86      220  |   +1.84  324 |   +0.02 1642 |   +4.36 1210 |  Fla. Atlantic
 623  Xabi Lopez                =  +1.84      123  |   +1.64  407 |   +0.21 1419 |   +8.58  829 |  Abilene Christian
 624  Sader Servilus            =  +1.84      176  |   -0.03 1730 |   +1.87  186 |  +11.14  614 |  Valparaiso
 625  Marcus Johnson            =  +1.84      316  |   +1.69  381 |   +0.15 1486 |  +12.01  556 |  South Carolina
 626  Ryan Beasley              =  +1.84      428  |   +1.07  721 |   +0.77  847 |   +5.91 1066 |  Washington
 627  Kajus Kublickas           =  +1.83      295  |   +0.56 1128 |   +1.27  483 |   +2.74 1346 |  South Dakota
 628  Denton Forsythe           =  +1.83      170  |   +0.55 1136 |   +1.28  480 |  +16.27  328 |  Tulsa
 629  Cole Franklin             =  +1.83      252  |   +0.80  921 |   +1.02  654 |   +6.35 1020 |  North Texas
 630  Andrew Meadow             =  +1.83      288  |   +1.91  298 |   -0.08 1750 |   +7.60  923 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Kash Polk                 =  +1.83      198  |   +1.18  647 |   +0.65  949 |   +4.19 1224 |  Jacksonville St.
 632  Tristan Vukotic           =  +1.83      129  |   +1.75  353 |   +0.07 1581 |  +11.57  590 |  Rice
 633  Jordan Smith Jr           =  +1.83      340  |   +1.93  288 |   -0.10 1771 |  +10.23  685 |  Arkansas
 634  Jake Fiegen               =  +1.82      422  |   +0.01 1678 |   +1.82  201 |   +7.68  915 |  Villanova
 635  Cooper Bowser             =  +1.82      322  |   +0.06 1623 |   +1.76  217 |  +14.44  426 |  Arkansas
 636  Gallagher Placide         =  +1.82      303  |   +0.99  774 |   +0.83  800 |  +15.78  350 |  Wake Forest
 637  Rikus Schulte             =  +1.81      197  |   +0.61 1086 |   +1.20  531 |  +13.68  460 |  Fordham
 638  Siebe Ledegen             =  +1.81      310  |   +1.57  444 |   +0.24 1389 |   +8.69  817 |  Ohio
 639  Courterius Scott          =  +1.81      163  |   -0.90 2548 |   +2.71   42 |   +8.95  797 |  SFA
 640  Matt Able                 =  +1.80      370  |   +2.27  181 |   -0.47 2153 |   +6.11 1048 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Maper Maker               =  +1.80      117  |   +2.20  194 |   -0.41 2093 |  +20.40  172 |  Arkansas
 642  Aziz Olajuwon             =  +1.79      325  |   +1.39  524 |   +0.40 1197 |   +9.99  707 |  Stanford
 643  Davis Fogle               =  +1.79      371  |   +0.79  932 |   +1.00  678 |   +6.62  990 |  Gonzaga
 644  Caleb Sanders             =  +1.79      353  |   +2.89   70 |   -1.10 2732 |   +6.13 1043 |  Tennessee Tech
 645  Sayerr Senghore           =  +1.79      112  |   +1.27  596 |   +0.52 1071 |   +7.99  882 |  Binghamton
 646  Trey Pearson              =  +1.78      171  |   +0.57 1123 |   +1.21  515 |  +19.21  208 |  High Point
 647  Jakub Szumert             =  +1.78      293  |   +0.13 1560 |   +1.65  267 |  +15.29  378 |  SMU
 648  Acen Jimenez              =  +1.78      173  |   +1.12  686 |   +0.66  943 |   +8.64  823 |  Dartmouth
 649  Justin Román              =  +1.78      227  |   +0.46 1218 |   +1.32  458 |   +7.56  928 |  FIU
 650  Trey Green                =  +1.77      384  |   +2.15  212 |   -0.37 2057 |  +12.28  544 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Braden Pierce             =  +1.77      259  |   +0.46 1224 |   +1.32  462 |   +6.10 1049 |  Col. of Charleston
 652  Robert Vaihola            =  +1.77      341  |   +0.53 1153 |   +1.24  501 |   +9.76  729 |  San Jose St.
 653  TJ Drain                  =  +1.77      167  |   +1.93  287 |   -0.16 1825 |  +14.10  440 |  Liberty
 654  Nordin Kapic              =  +1.76      362  |   +1.73  360 |   +0.03 1633 |   -0.08 1609 |  Campbell
 655  Marcus Millender          =  +1.76      363  |   +1.22  623 |   +0.54 1052 |  +12.12  552 |  Georgia
 656  Alex Couto                =  +1.76      150  |   +1.35  551 |   +0.41 1187 |   +5.15 1139 |  Oral Roberts
 657  Keelan Steele             =  +1.76      147  |   +0.96  802 |   +0.80  830 |   +5.54 1105 |  Mercer
 658  Jonah Hinton              =  +1.75      301  |   +1.58  440 |   +0.18 1462 |  +13.91  449 |  Rhode Island
 659  Andrew Phillips           =  +1.75      205  |   +1.74  356 |   +0.01 1656 |  +19.11  211 |  George Washington
 660  Andrew Alekseyenko        =  +1.74      235  |   +0.68 1030 |   +1.06  630 |   +2.07 1405 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Jojo McIver               =  +1.74      304  |   +0.73  988 |   +1.01  667 |   +5.47 1112 |  Colorado St.
 662  Jason Crowe Jr            =  +1.74      433  |   +0.94  827 |   +0.81  826 |  +11.00  626 |  Missouri
 663  Rashad King               =  +1.74      484  |   +0.92  838 |   +0.82  811 |   -0.75 1664 |  Northeastern
 664  Mark Mitchell             =  +1.74      242  |   +1.57  447 |   +0.17 1464 |  +16.30  325 |  Missouri
 665  Zaide Lowery              =  +1.74      249  |   +0.14 1547 |   +1.60  305 |   +7.89  894 |  Dayton
 666  Jayden Jones              =  +1.74      219  |   -0.37 2093 |   +2.11  132 |   +4.58 1190 |  Tennessee St.
 667  Roddy Gayle Jr.           =  +1.74      316  |   +0.26 1422 |   +1.47  373 |   +7.44  935 |  Michigan
 668  Spencer Mahoney           =  +1.73      141  |   +0.84  895 |   +0.89  757 |   +3.98 1242 |  Denver
 669  Money Williams            =  +1.73      336  |   +1.15  664 |   +0.58 1014 |  +11.88  565 |  Boston College
 670  Khaden Bennett            =  +1.73      376  |   +1.55  451 |   +0.18 1455 |  +10.75  647 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Will Garlock              =  +1.73      206  |   +0.30 1383 |   +1.43  401 |   +8.18  859 |  Wisconsin
 672  B.J. Edwards              =  +1.73      384  |   +0.88  866 |   +0.85  784 |   +9.18  773 |  Oklahoma
 673  Austin Parks              =  +1.73      271  |   +0.62 1083 |   +1.11  601 |   +4.59 1186 |  Toledo
 674  Xavier Edmonds            =  +1.73      320  |   +1.36  541 |   +0.37 1228 |  +14.47  423 |  TCU
 675  Chris Davis Jr            =  +1.72      457  |   +1.51  473 |   +0.21 1413 |   +7.48  933 |  South Fla.
 676  Sammy Jackson             =  +1.72      117  |   +0.32 1360 |   +1.40  408 |  +23.28   97 |  VCU
 677  Kam Craft                 =  +1.71      392  |   +1.39  528 |   +0.32 1281 |   +8.23  854 |  Georgia Tech
 678  Divine Ugochukwu          =  +1.71      296  |   +0.62 1084 |   +1.09  615 |  +19.34  202 |  LSU
 679  Michael Phillips II       =  +1.70      158  |   +0.97  793 |   +0.74  877 |  +21.65  137 |  Marquette
 680  Panagiotis Pagonis        =  +1.70      285  |   +0.78  945 |   +0.93  725 |   +4.66 1180 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Harry Bates               =  +1.70      235  |   +0.57 1125 |   +1.13  581 |   +1.05 1500 |  Denver
 682  Maxim Logue               =  +1.70      133  |   +0.39 1299 |   +1.30  467 |  +10.73  648 |  Memphis
 683  Dylan Darling             =  +1.69      388  |   -0.04 1752 |   +1.74  227 |  +11.49  593 |  Grand Canyon
 684  LeJuan Watts              =  +1.69      393  |   +1.70  373 |   -0.01 1681 |   +5.46 1114 |  Washington
 685  Vincent Neugebauer        =  +1.69      293  |   +0.23 1455 |   +1.46  382 |   +4.76 1171 |  Belmont
 686  Owen Freeman              =  +1.69      201  |   +2.32  167 |   -0.64 2326 |  +14.83  400 |  Auburn
 687  Eric Mahaffey             =  +1.68      202  |   +0.86  874 |   +0.82  817 |  +15.73  351 |  Cincinnati
 688  Connor Igoe               =  +1.68      355  |   +0.09 1590 |   +1.59  312 |   +7.91  891 |  Columbia
 689  Andreas Holst             =  +1.68      138  |   +2.03  248 |   -0.35 2027 |   +6.60  996 |  FIU
 690  Grant Randall             =  +1.68      394  |   +1.54  457 |   +0.14 1500 |   +6.76  976 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Austin Maurer             =  +1.68      252  |   -0.75 2412 |   +2.43   76 |   +9.03  787 |  Stanford
 692  Jayden Tyler              =  +1.68      160  |   +0.45 1237 |   +1.23  509 |   +0.50 1563 |  Youngstown St.
 693  TJ Nadeau                 =  +1.68      358  |   +1.13  677 |   +0.54 1049 |   +3.97 1244 |  Tulane
 694  Amare Bynum               =  +1.68      446  |   +1.97  276 |   -0.29 1958 |   +7.84  901 |  Ohio St.
 695  Brant Byers               =  +1.67      305  |   -0.32 2038 |   +1.99  153 |   +8.03  875 |  Penn St.
 696  Jameel Brown              =  +1.67      210  |   +0.16 1526 |   +1.51  360 |   +8.22  855 |  Delaware
 697  Brewer Carruth            =  +1.67      111  |   -0.11 1828 |   +1.78  211 |   +4.33 1212 |  Southern Miss.
 698  Izzy Miles                =  +1.66      183  |   +1.12  685 |   +0.54 1050 |   +3.61 1270 |  Northwestern St.
 699  Drayton Jones             =  +1.66      334  |   +1.53  462 |   +0.13 1508 |   +9.83  725 |  Butler
 700  Carlos Medlock Jr.        =  +1.66      173  |   +1.49  483 |   +0.17 1469 |  +17.30  281 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Kaden Magwood             =  +1.64      180  |   +1.11  692 |   +0.53 1062 |  +15.97  340 |  Murray St.
 702  Taj Manning               =  +1.64      180  |   +0.30 1390 |   +1.35  444 |  +21.37  140 |  Iowa St.
 703  Ahmere Carson             =  +1.64      318  |   +1.10  696 |   +0.55 1048 |   +0.47 1568 |  Green Bay
 704  Jonas Nichols             =  +1.64      157  |   +1.69  384 |   -0.05 1715 |  +10.34  682 |  Houston Christian
 705  Jace Whiting              =  +1.64      262  |   +1.56  448 |   +0.08 1574 |   +9.52  750 |  UTEP
 706  Elijah Moore              =  +1.64      358  |   +1.59  433 |   +0.05 1613 |   +7.26  949 |  McNeese
 707  Miles Rubin               =  +1.64      273  |   +0.62 1077 |   +1.01  671 |  +11.30  600 |  Tennessee
 708  Will Heimbrodt            =  +1.63      389  |   +0.12 1572 |   +1.52  352 |  +13.48  474 |  Seattle U
 709  Avantae Parker            =  +1.63      367  |   +0.81  920 |   +0.82  809 |   +1.01 1504 |  Queens (NC)
 710  Oskar Giltay              =  +1.63      185  |   -0.12 1846 |   +1.75  221 |  +15.96  342 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Justin Nordin             =  +1.63      126  |   +0.20 1484 |   +1.43  403 |   +0.96 1515 |  Navy
 712  Dorian Grosber            =  +1.63      474  |   +1.06  727 |   +0.57 1026 |   -0.72 1661 |  Northeastern
 713  Ben Defty                 =  +1.63      233  |   +0.43 1261 |   +1.20  538 |  +16.02  337 |  Arizona St.
 714  Chris Tadjo               =  +1.63      261  |   +0.07 1611 |   +1.55  336 |   +9.16  776 |  Santa Clara
 715  Kevin Overton             =  +1.62      247  |   -0.36 2085 |   +1.99  155 |  +14.44  424 |  Auburn
 716  Teodor Simic              =  +1.62      196  |   +0.66 1055 |   +0.96  712 |   +2.01 1416 |  UT Arlington
 717  Braden Hausen             =  +1.62      375  |   +0.45 1226 |   +1.16  555 |  +11.23  605 |  High Point
 718  Kaspar Sepp               =  +1.62      272  |   +0.93  832 |   +0.69  923 |   +4.83 1166 |  Cornell
 719  Jake Wahlin               =  +1.62      307  |   +0.37 1316 |   +1.25  498 |  +14.30  431 |  BYU
 720  Derrick Green             =  +1.61      225  |   -1.01 2629 |   +2.63   53 |   +2.98 1321 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Bilal Abdur-Rahman        =  +1.61      156  |   +0.18 1498 |   +1.43  402 |   +0.78 1535 |  Alabama A&M
 722  Anthony Nimani            =  +1.61      247  |   +0.77  950 |   +0.84  796 |   +5.58 1099 |  Cornell
 723  Riccardo Greppi           =  +1.61      203  |   +0.04 1642 |   +1.57  325 |   +1.76 1441 |  Sam Houston
 724  Jonas Boulefaa            =  +1.61      186  |   +1.53  461 |   +0.07 1582 |  +19.73  188 |  Murray St.
 725  Chaz Watson               =  +1.61      277  |   +1.16  656 |   +0.44 1155 |   +9.28  767 |  Arkansas St.
 726  Dallis Dillard            =  +1.60      255  |   +0.96  800 |   +0.65  953 |   +4.00 1240 |  Temple
 727  Arne Osojnik              =  +1.60      130  |   -0.28 1991 |   +1.88  181 |   +5.85 1071 |  Northwestern St.
 728  Tyler Jackson             =  +1.60      143  |   +0.56 1127 |   +1.04  644 |   +0.84 1527 |  Hampton
 729  Kenyon Giles              =  +1.59      348  |   +1.80  337 |   -0.21 1871 |  +11.61  585 |  Wichita St.
 730  Jaquay Randolph           =  +1.59      321  |   +1.35  548 |   +0.24 1390 |   +0.49 1567 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  PJ Haggerty               =  +1.59      323  |   -0.01 1697 |   +1.59  308 |  +10.96  631 |  Texas A&M
 732  Yanis Bamba               =  +1.58      169  |   -0.74 2403 |   +2.32   90 |   -0.34 1630 |  Maine
 733  Malachi Moreno            =  +1.58      369  |   +2.26  182 |   -0.68 2375 |   +9.65  740 |  Kentucky
 734  Keyon Kensie Jr.          =  +1.58      170  |   +0.92  842 |   +0.67  940 |  +10.44  672 |  Nevada
 735  Jovan Milicevic           =  +1.58      338  |   +0.44 1251 |   +1.14  573 |  +10.88  635 |  Xavier
 736  Halvine Dzellat           =  +1.57      339  |   +0.32 1367 |   +1.25  491 |  +13.47  475 |  Seattle U
 737  Kaleb Banks               =  +1.56      207  |   +0.59 1105 |   +0.97  705 |  +11.85  566 |  Tulsa
 738  Darnell Lloyd IV          =  +1.56      183  |   -0.96 2585 |   +2.51   60 |   +9.53  748 |  Boston U.
 739  Jalin Holland             =  +1.56      304  |   +0.32 1357 |   +1.23  505 |   +8.98  793 |  Colorado
 740  Andrea Holden             =  +1.56      319  |   +1.05  733 |   +0.51 1085 |   +9.62  742 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Davion Hannah             =  +1.55      184  |   -0.17 1889 |   +1.73  235 |  +17.21  285 |  South Carolina
 742  Tanner Davis              =  +1.55      113  |   +1.05  731 |   +0.50 1092 |   +9.29  764 |  Utah Valley
 743  Kachi Nzeh                =  +1.54      310  |   +0.23 1457 |   +1.31  463 |   +4.90 1163 |  Delaware
 744  CJ O'Hara                 =  +1.54      315  |   +0.92  841 |   +0.62  972 |   +9.15  777 |  Wright St.
 745  Kendyl Sanders            =  +1.54      140  |   +0.97  789 |   +0.57 1029 |  +16.20  330 |  Mississippi St.
 746  Brigham Rogers            =  +1.53      359  |   -0.12 1844 |   +1.65  268 |  +17.68  262 |  Murray St.
 747  Jaland Lowe               =  +1.53      491  |   +1.67  391 |   -0.14 1802 |   +7.66  918 |  Georgetown
 748  Jaylon Dean-Vines         =  +1.53      247  |   +1.26  599 |   +0.27 1344 |   +8.89  802 |  McNeese
 749  Walter Campbell           =  +1.53      136  |   +0.30 1391 |   +1.23  508 |   -0.27 1626 |  LSU New Orleans
 750  Anthony Pacciarelli       =  +1.53       99  |   +0.47 1210 |   +1.06  632 |   +9.25  769 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Braeden Smith             =  +1.53      409  |   +1.91  300 |   -0.38 2070 |  +11.69  579 |  Notre Dame
 752  Tyler Bike                =  +1.52      427  |   +0.40 1285 |   +1.12  593 |   -0.38 1636 |  New Hampshire
 753  Elisee Assui              =  +1.52      305  |   +0.93  830 |   +0.59 1008 |  +11.53  591 |  Florida St.
 754  Martin Kalu               =  +1.52      297  |   +1.53  459 |   -0.01 1677 |   +3.55 1273 |  Col. of Charleston
 755  Adrian Myers              =  +1.52      327  |   +0.66 1054 |   +0.86  775 |   +9.53  749 |  James Madison
 756  Eric Michaels             =  +1.52      252  |   +0.37 1318 |   +1.15  564 |   +3.53 1277 |  American
 757  Cedric Taylor III         =  +1.51      485  |   -0.50 2199 |   +2.01  150 |   +1.99 1419 |  Howard
 758  Christian Jeffrey         =  +1.50      254  |   -0.54 2236 |   +2.05  141 |   +7.92  889 |  Loyola Chicago
 759  Dez White                 =  +1.50      225  |   +0.94  824 |   +0.56 1036 |   +5.36 1119 |  Temple
 760  Tama Isaac                =  +1.50      304  |   +0.74  980 |   +0.76  855 |   +5.35 1123 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Justin Neely              =  +1.50      228  |   +2.20  195 |   -0.71 2390 |   +9.84  724 |  Colorado
 762  Jermaine Washington       =  +1.50      284  |   +0.38 1313 |   +1.12  591 |   -1.71 1751 |  New Mexico St.
 763  Brayden Gross             =  +1.50      244  |   +1.34  555 |   +0.15 1483 |   +3.38 1291 |  NIU
 764  Maxim Klitschko           =  +1.49      164  |   +0.76  958 |   +0.73  888 |   +5.69 1085 |  East Carolina
 765  Caleb Foster              =  +1.49      261  |   +1.34  554 |   +0.15 1487 |  +12.88  510 |  Duke
 766  Todd Brogna               =  +1.49      279  |   -0.01 1693 |   +1.50  367 |   +0.13 1593 |  Merrimack
 767  Darren Buchanan Jr.       =  +1.49      295  |   +0.31 1370 |   +1.17  548 |  +10.43  674 |  Rutgers
 768  Chadlyn Traylor           =  +1.49      310  |   +0.69 1020 |   +0.80  831 |  +10.03  706 |  Wright St.
 769  Kobi Williams             =  +1.48      284  |   +1.81  336 |   -0.32 1987 |  +11.14  615 |  Tulsa
 770  Okku Federiko             =  +1.48      308  |   +0.81  918 |   +0.67  933 |   +0.21 1584 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Finley Bizjack            =  +1.48      250  |   +0.23 1461 |   +1.25  494 |  +15.50  368 |  West Virginia
 772  Kruz McClure              =  +1.48      274  |   -0.75 2410 |   +2.23  113 |  +14.17  433 |  DePaul
 773  Shane Kirker              =  +1.47      265  |   +1.69  380 |   -0.22 1886 |   -5.55 2106 |  Mercyhurst
 774  Ladji Coulibaly           =  +1.47      151  |   +0.17 1516 |   +1.31  466 |  +16.40  322 |  Seattle U
 775  Christian Reeves          =  +1.47      116  |   +1.22  622 |   +0.25 1377 |  +17.61  268 |  Kansas
 776  Griffen Goodbary          =  +1.46      117  |   -0.00 1687 |   +1.46  379 |   +8.91  800 |  Drake
 777  Keoni Sacco               =  +1.46      122  |   +1.40  517 |   +0.06 1589 |  +17.46  273 |  Saint Joseph's
 778  Isaiah Henry              =  +1.46      386  |   +1.14  675 |   +0.33 1275 |   -1.09 1692 |  Queens (NC)
 779  Jadis Jones               =  +1.46      221  |   +0.10 1589 |   +1.36  429 |  +13.62  464 |  Southern California
 780  Macon Emory               =  +1.46      235  |   +0.34 1344 |   +1.12  595 |  +11.73  577 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Caleb Embeya              =  +1.46      229  |   +1.30  585 |   +0.16 1477 |   +6.31 1026 |  Towson
 782  Jeremy Clayville          =  +1.46      143  |   +0.36 1322 |   +1.09  612 |   +0.55 1558 |  Le Moyne
 783  Gage Mayfield             =  +1.45      116  |   +0.17 1517 |   +1.29  478 |  +14.49  421 |  Oklahoma
 784  Kent Jackson              =  +1.45      419  |   +0.54 1148 |   +0.91  739 |   -2.13 1796 |  North Florida
 785  Malick Kordel             =  +1.45      194  |   +0.50 1172 |   +0.95  718 |  +16.55  316 |  Minnesota
 786  Jaziah Harper             =  +1.45      231  |   +2.73   87 |   -1.28 2855 |   -0.20 1619 |  North Dakota St.
 787  CJ Brown                  =  +1.45      346  |   +1.07  716 |   +0.38 1214 |  +12.26  546 |  High Point
 788  Dylan Williamson          =  +1.44      359  |   +0.81  914 |   +0.63  969 |  +11.58  588 |  Rhode Island
 789  Frankquon Sherman         =  +1.44      255  |   +0.26 1427 |   +1.18  544 |  +12.54  529 |  High Point
 790  Bo Ogden                  =  +1.44      148  |   -0.02 1710 |   +1.45  387 |  +24.94   69 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Ilija Milijasevic         =  +1.44      345  |   +0.97  788 |   +0.47 1129 |   +8.46  839 |  Wright St.
 792  Sam Brown                 =  +1.43      420  |   +1.07  715 |   +0.36 1236 |  +12.39  537 |  Davidson
 793  Jacob Dar                 =  +1.43      288  |   +0.44 1254 |   +0.99  685 |   +3.34 1295 |  Rice
 794  Guillaume Grotzinger      =  +1.43      326  |   -0.29 2004 |   +1.71  247 |   +6.76  977 |  Loyola Chicago
 795  Jordan Frison             =  +1.43      302  |   +1.57  443 |   -0.15 1813 |  +10.45  671 |  Wichita St.
 796  Kavien Jones              =  +1.42      160  |   +0.26 1426 |   +1.17  551 |   +7.78  906 |  Tennessee St.
 797  Zach Bleshoy              =  +1.42      305  |   +1.21  628 |   +0.21 1418 |   +5.75 1079 |  Chattanooga
 798  Nils Cooper               =  +1.42      298  |   +0.72  996 |   +0.71  907 |   +5.69 1086 |  UC Irvine
 799  Peyton Law                =  +1.42      245  |   +0.23 1453 |   +1.19  543 |   +1.44 1467 |  South Alabama
 800  Styles Phipps             =  +1.42      350  |   +0.78  942 |   +0.64  954 |   +9.58  746 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Austin Swartz             =  +1.42      373  |   +0.67 1039 |   +0.75  868 |   +6.95  967 |  Creighton
 802  Jalen Wilson              =  +1.42      181  |   -0.30 2022 |   +1.72  240 |   -1.72 1752 |  UNI
 803  Jaden Matingou            =  +1.42      245  |   +0.50 1182 |   +0.92  727 |   +8.01  880 |  Hawaii
 804  Brock Mendoza             =  +1.41      153  |   +1.32  572 |   +0.10 1555 |   -0.98 1686 |  Central Mich.
 805  Lino Mark                 =  +1.41      303  |   +1.49  484 |   -0.08 1748 |   +9.96  710 |  Rutgers
 806  Trent Egbiremolen         =  +1.41      518  |   +1.49  481 |   -0.09 1754 |   +5.11 1140 |  Siena
 807  Elliot Cadeau             =  +1.41      421  |   +0.48 1192 |   +0.92  726 |   +8.07  869 |  Michigan
 808  Anton Bonke               =  +1.40      166  |   -0.36 2083 |   +1.76  216 |  +17.39  280 |  Michigan St.
 809  Trent Perry               =  +1.40      144  |   +2.03  250 |   -0.63 2315 |  +15.64  356 |  Kansas
 810  Khalil London             =  +1.40      287  |   +0.75  969 |   +0.65  951 |  -10.31 2552 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Isaiah Brown              =  +1.40      169  |   +1.13  678 |   +0.26 1358 |  +15.53  364 |  Florida
 812  Shane Cherry              =  +1.40      262  |   +1.09  705 |   +0.31 1305 |   -1.51 1727 |  Mercer
 813  Kaden Johnson             =  +1.39      218  |   +0.05 1628 |   +1.34  445 |   +4.61 1184 |  Eastern Mich.
 814  Pharaoh Compton           =  +1.39      148  |   +1.34  557 |   +0.06 1597 |   +7.59  924 |  Oregon
 815  Ryan Mela                 =  +1.39      258  |   -0.12 1840 |   +1.51  359 |   +2.49 1371 |  Providence
 816  Cam Scott                 =  +1.39      385  |   +2.44  148 |   -1.05 2695 |   +2.36 1384 |  Temple
 817  Milan Momcilovic          =  +1.39      461  |   +1.16  659 |   +0.23 1395 |   +8.64  824 |  Kentucky
 818  Michael Belle             =  +1.39      233  |   +1.09  700 |   +0.30 1315 |  +11.48  596 |  VCU
 819  Dusty Stromer             =  +1.39      412  |   +1.05  735 |   +0.34 1264 |   +5.31 1127 |  San Diego
 820  Tristan Beckford          =  +1.39      290  |   +1.61  422 |   -0.22 1892 |   +3.49 1282 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Pop Isaacs                =  +1.39      381  |   +0.73  984 |   +0.65  947 |   +9.19  772 |  Oklahoma
 822  DeShawn Harris-Smith      =  +1.38      374  |   +0.40 1286 |   +0.98  696 |   +4.06 1237 |  Delaware
 823  Kyran Tilley              =  +1.38      387  |   -0.60 2293 |   +1.98  157 |   +5.88 1069 |  Louisiana Tech
 824  Aginaldo Neto             =  +1.38      415  |   +1.06  723 |   +0.32 1286 |   +8.28  848 |  Boise St.
 825  Preston Squire            =  +1.38      272  |   +0.10 1583 |   +1.28  479 |   +4.19 1223 |  Bowling Green
 826  Nolan Groves              =  +1.38      160  |   -1.43 2921 |   +2.81   34 |  +17.12  286 |  Minnesota
 827  Cade Norris               =  +1.38      353  |   +1.79  339 |   -0.41 2091 |   +0.76 1537 |  Samford
 828  Abdramane Siby            =  +1.38      191  |   +0.39 1301 |   +0.99  686 |  +19.69  190 |  Syracuse
 829  Roddie Anderson III       =  +1.38      363  |   -0.06 1764 |   +1.44  397 |   +9.05  786 |  Seton Hall
 830  Baron Walker              =  +1.38      144  |   +1.32  565 |   +0.06 1600 |  +11.03  623 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Ian Platteeuw             =  +1.38      349  |   -0.08 1792 |   +1.46  383 |  +12.65  524 |  Davidson
 832  Zacch Wiggins             =  +1.38      412  |   +1.19  639 |   +0.19 1447 |   +5.69 1087 |  Old Dominion
 833  Benjamin Ahmed            =  +1.38      151  |   +0.14 1551 |   +1.24  502 |  +18.23  235 |  Oklahoma St.
 834  Chuck Bailey III          =  +1.37      314  |   +1.33  563 |   +0.05 1612 |   +6.20 1034 |  Delaware
 835  Chase Walker              =  +1.37      234  |   +2.94   63 |   -1.56 3012 |   +5.90 1068 |  Illinois St.
 836  Ernas Valauskas           =  +1.37      133  |   +0.47 1204 |   +0.90  749 |  +10.56  667 |  Dartmouth
 837  Nolan Winter              =  +1.37      328  |   +0.16 1530 |   +1.21  514 |   +6.34 1023 |  Wisconsin
 838  Gabe Oldham               =  +1.37      281  |   +0.25 1442 |   +1.12  590 |   +2.68 1352 |  Drake
 839  Garrett Johnson           =  +1.37      354  |   +1.51  468 |   -0.14 1806 |   +7.89  892 |  South Fla.
 840  Antione West              =  +1.37      343  |   +1.08  711 |   +0.29 1324 |   +8.70  813 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jonovan Wilkinson         =  +1.36      182  |   +1.05  729 |   +0.31 1296 |   +7.16  956 |  St. Thomas (MN)
 842  Brice Dessert             =  +1.36      276  |   +0.44 1244 |   +0.92  731 |  +17.97  247 |  LSU
 843  Ari Fulton                =  +1.36      341  |   +0.41 1279 |   +0.95  715 |  +10.54  668 |  St. Bonaventure
 844  Noah Meeusen              =  +1.36      333  |   +0.95  814 |   +0.41 1183 |  +10.44  673 |  DePaul
 845  Logan Imes                =  +1.36      272  |   +0.49 1185 |   +0.87  771 |   +9.84  723 |  Notre Dame
 846  Tyrell Ward               =  +1.35      144  |   +1.06  726 |   +0.29 1318 |  +16.74  304 |  VCU
 847  Mekhi Lowery              =  +1.35      338  |   +0.37 1315 |   +0.98  697 |   +8.56  832 |  UIC
 848  Augustus Gerhart          =  +1.35      269  |   +0.58 1120 |   +0.77  846 |   +6.60  994 |  Penn
 849  Shawn Simmons II          =  +1.35      153  |   +0.74  982 |   +0.61  990 |  +10.59  663 |  Houston Christian
 850  Jasen Green               =  +1.35      220  |   +1.21  632 |   +0.14 1497 |   +6.48 1008 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Zach Philipkoski          =  +1.35      378  |   +1.38  531 |   -0.04 1707 |   +9.58  745 |  St. Bonaventure
 852  Emmanuel Kanga            =  +1.34      189  |   +0.13 1555 |   +1.21  516 |  +16.30  326 |  George Mason
 853  Jimmy Oladokun Jr.        =  +1.34      303  |   -0.01 1707 |   +1.36  437 |   +5.33 1125 |  Rice
 854  Eli Shetlar               =  +1.34      262  |   +0.40 1291 |   +0.94  719 |   +4.34 1211 |  Drake
 855  Bubu Benjamin             =  +1.34      353  |   +0.51 1169 |   +0.83  801 |   +6.00 1059 |  Old Dominion
 856  Kiyan Anthony             =  +1.34      285  |   -0.20 1931 |   +1.54  342 |  +17.10  287 |  Syracuse
 857  Gage Lattimore            =  +1.34      195  |   +0.22 1471 |   +1.12  596 |   +9.48  752 |  James Madison
 858  Troy Plumtree             =  +1.34      189  |   +2.18  203 |   -0.84 2525 |   -1.97 1782 |  Cal Poly
 859  Aiden Argabright          =  +1.34      407  |   +0.94  822 |   +0.39 1200 |   +7.27  947 |  Richmond
 860  Brady Dunlap              =  +1.33      207  |   +0.37 1320 |   +0.97  703 |  +12.75  517 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Cam Miles                 =  +1.33      378  |   +1.92  290 |   -0.59 2269 |   +2.16 1395 |  UNLV
 862  Kennard Davis Jr.         =  +1.33      357  |   +0.22 1466 |   +1.11  603 |   +9.98  708 |  Missouri
 863  Julien Gomez              =  +1.33      207  |   +0.46 1223 |   +0.88  764 |   +6.05 1054 |  Western Mich.
 864  Jaden Steppe              =  +1.33      216  |   +1.30  583 |   +0.03 1628 |   +3.53 1278 |  Montana St.
 865  Brian Harris              =  +1.33      118  |   +0.28 1409 |   +1.06  634 |   +4.41 1205 |  South Carolina St.
 866  Cameron Holmes            =  +1.33      246  |   +1.16  653 |   +0.17 1471 |  +15.48  371 |  Arizona
 867  Jeremiah Jackson          =  +1.33      383  |   +1.70  375 |   -0.37 2052 |   +6.12 1046 |  Southern Ill.
 868  Avery Thomas II           =  +1.33      265  |   +0.25 1433 |   +1.08  625 |   +6.65  987 |  Kennesaw St.
 869  Makaih Williams           =  +1.33      173  |   +0.73  986 |   +0.60 1006 |  +15.87  347 |  Grand Canyon
 870  DeShawn Gory              =  +1.33      448  |   +1.22  618 |   +0.10 1549 |  +13.79  453 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Jahki Gupton              =  +1.33      194  |   +3.25   34 |   -1.92 3135 |   -4.99 2052 |  Norfolk St.
 872  Jevon Hill                =  +1.32      263  |   +1.41  513 |   -0.09 1755 |   +7.43  936 |  San Diego
 873  Trevon Lewis              =  +1.32      181  |   +0.66 1057 |   +0.67  939 |  -10.85 2601 |  Texas Southern
 874  Evan Sterck               =  +1.32      233  |   +0.47 1208 |   +0.85  783 |   -8.91 2424 |  Jacksonville
 875  Koree Cotton              =  +1.32      302  |   -0.14 1866 |   +1.47  378 |  +13.52  470 |  DePaul
 876  Ian Jackson               =  +1.32      346  |   +0.45 1230 |   +0.86  773 |  +14.61  415 |  St. John's (NY)
 877  Isaiah Elohim             =  +1.31      316  |   +0.65 1062 |   +0.67  938 |  +13.98  444 |  Virginia Tech
 878  Nigel James Jr.           =  +1.31      331  |   -0.86 2506 |   +2.17  119 |  +16.07  336 |  Marquette
 879  Diego Trejo-Delgado       =  +1.31      181  |   +0.80  922 |   +0.51 1083 |   -0.10 1613 |  Idaho
 880  Fynn Lastring             =  +1.31      239  |   +0.60 1098 |   +0.71  902 |   +6.98  965 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Caleb Blackwell           =  +1.31      117  |   +1.12  689 |   +0.19 1437 |   +9.10  781 |  Tarleton St.
 882  Madden Collins            =  +1.31      386  |   +1.86  318 |   -0.56 2237 |   +0.39 1575 |  American
 883  Josh Bowman               =  +1.31      147  |   +1.10  695 |   +0.20 1428 |   +8.96  796 |  Chattanooga
 884  Ace Buckner               =  +1.30      443  |   +1.38  533 |   -0.08 1744 |   +2.30 1389 |  Clemson
 885  Jamie Kaiser, Jr.         =  +1.30      404  |   +1.20  634 |   +0.10 1556 |   +6.52  999 |  Richmond
 886  Taylor Bol Bowen          =  +1.30      122  |   +0.91  845 |   +0.39 1204 |  +12.53  530 |  Oregon
 887  Bruno Alocen              =  +1.30      190  |   +0.32 1365 |   +0.98  698 |   +7.47  934 |  Valparaiso
 888  Conrad Luczynski          =  +1.30      132  |   +0.96  798 |   +0.33 1272 |   -2.25 1811 |  Central Mich.
 889  Khaafiq Myers             =  +1.29      381  |   +0.27 1413 |   +1.02  660 |   +8.93  799 |  Saint Joseph's
 890  Reid Cason                =  +1.29      170  |   +0.52 1161 |   +0.77  849 |  +10.11  698 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Donovan Criss             =  +1.29      173  |   +0.13 1557 |   +1.16  558 |  +12.70  520 |  UTEP
 892  Nedas Raupelis            =  +1.29      217  |   +1.01  760 |   +0.28 1342 |  +11.14  613 |  Rhode Island
 893  Lachlan Crate             =  +1.29      260  |   -0.07 1780 |   +1.36  433 |  +17.42  277 |  Murray St.
 894  Caden Wilkins             =  +1.29      247  |   +1.19  640 |   +0.10 1560 |   +5.36 1121 |  St. Thomas (MN)
 895  Cooper Haynes             =  +1.28      125  |   +0.71 1001 |   +0.57 1025 |   +8.21  856 |  Belmont
 896  Ted Neal                  =  +1.28      208  |   +0.29 1393 |   +0.99  691 |   +5.03 1146 |  App State
 897  Marcus Kell               =  +1.28      310  |   +1.31  578 |   -0.03 1705 |   +8.23  853 |  Furman
 898  Drew Scharnowski          =  +1.28      100  |   +1.17  651 |   +0.11 1541 |  +17.08  290 |  Duke
 899  Mikey Williams            =  +1.27      209  |   -0.76 2422 |   +2.03  143 |   -1.31 1707 |  Sacramento St.
 900  TJ Coulter                =  +1.27      187  |   +0.96  803 |   +0.31 1295 |  +11.19  610 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Gregory Dunson Jr         =  +1.27      177  |   +1.37  539 |   -0.10 1769 |   +5.50 1109 |  Colorado St.
 902  David Douglas Jr.         =  +1.26      358  |   +1.29  586 |   -0.03 1696 |   +2.85 1334 |  NIU
 903  Malchiah Marable          =  +1.26      179  |   +0.36 1325 |   +0.90  746 |   +1.62 1449 |  Central Ark.
 904  Eli Herbert               =  +1.25      308  |   +1.61  424 |   -0.35 2022 |   +8.08  867 |  Liberty
 905  Eli Sancomb               =  +1.25      345  |   +2.02  256 |   -0.77 2455 |   +7.91  890 |  Liberty
 906  Landen Joseph             =  +1.25      316  |   +1.03  749 |   +0.23 1402 |   +5.57 1100 |  Dayton
 907  Tijan Saine Jr.           =  +1.25      370  |   +1.48  490 |   -0.23 1901 |   +3.50 1281 |  FIU
 908  Damarion Winston          =  +1.24      159  |   -0.69 2357 |   +1.93  167 |   +1.26 1475 |  A&M-Corpus Christi
 909  Johan Munch               =  +1.24      213  |   +0.60 1094 |   +0.64  957 |  +11.65  583 |  SMU
 910  Darius Ratliff            =  +1.24      271  |   -0.08 1789 |   +1.32  459 |  +17.72  260 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Terrence Brown            =  +1.24      396  |   +0.27 1417 |   +0.97  704 |   +4.72 1174 |  North Carolina
 912  LA Pratt                  =  +1.23      415  |   +1.03  747 |   +0.21 1426 |   -1.32 1708 |  Northwestern
 913  Jemai Lake                =  +1.23      170  |   +0.91  846 |   +0.32 1278 |  +18.44  226 |  Oregon St.
 914  Benjamin Schuch           =  +1.23      121  |   +1.12  684 |   +0.11 1534 |  +15.60  358 |  New Mexico
 915  Jonathan Sanderson        =  +1.23      204  |   +1.18  645 |   +0.05 1606 |  +10.79  644 |  Notre Dame
 916  Jayden Harris             =  +1.23      284  |   +0.69 1023 |   +0.54 1053 |   +0.25 1583 |  UMass Lowell
 917  Brayden Boe               =  +1.23      170  |   +0.60 1095 |   +0.62  973 |  +20.49  170 |  Utah St.
 918  Rob Dockery               =  +1.22      262  |   +0.14 1553 |   +1.09  618 |   +1.23 1479 |  La Salle
 919  Garret Dutro              =  +1.22      159  |   +0.66 1048 |   +0.56 1040 |   -0.55 1651 |  Montana
 920  Corneilous Williams       =  +1.22      196  |   +2.08  228 |   -0.86 2539 |   +4.13 1230 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Iyran Francis Jr.         =  +1.22      263  |   +0.49 1188 |   +0.73  887 |   +6.99  964 |  Louisiana Tech
 922  Stas Sivka                =  +1.22      216  |   +0.70 1012 |   +0.52 1075 |   +2.69 1350 |  William & Mary
 923  Aleksa Milenkovic         =  +1.22      142  |   +0.79  928 |   +0.43 1172 |   -0.28 1627 |  California Baptist
 924  Jayce Nathaniel           =  +1.21      247  |   +0.55 1137 |   +0.66  942 |   +8.20  857 |  UIC
 925  Cole Cloer                =  +1.21      261  |   +0.58 1118 |   +0.64  960 |   +4.07 1235 |  Alabama
 926  Maki Johnson              =  +1.21      312  |   +2.98   56 |   -1.76 3085 |   +5.93 1062 |  ETSU
 927  Dominic Eason             =  +1.21      285  |   +0.73  989 |   +0.48 1109 |   +5.67 1091 |  Lamar University
 928  Aleks Alston              =  +1.21      223  |   +0.73  990 |   +0.48 1116 |   +3.02 1314 |  UAB
 929  Jonathan Moss             =  +1.20      216  |   -0.36 2072 |   +1.56  333 |   +3.91 1249 |  App State
 930  Kendall Campbell          =  +1.20      228  |   +0.49 1187 |   +0.71  903 |   +6.62  991 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Jake DiMichele            =  +1.20      254  |   +0.85  883 |   +0.35 1256 |  +10.10  699 |  Duquesne
 932  Christophe Pare           =  +1.19      156  |   -0.58 2268 |   +1.78  212 |   -7.61 2303 |  UIW
 933  Kristian Gonzalez         =  +1.19      267  |   +0.60 1097 |   +0.59 1010 |   -0.55 1650 |  Idaho
 934  Mohammad Habhab           =  +1.19      333  |   +0.03 1647 |   +1.15  562 |   +3.48 1285 |  Eastern Mich.
 935  Nathan De Sousa           =  +1.18      187  |   +1.70  377 |   -0.51 2194 |   +6.63  989 |  Gonzaga
 936  Brandon Rechsteiner       =  +1.18      427  |   +0.77  956 |   +0.42 1177 |   +1.89 1431 |  Kansas St.
 937  Scottie Hubbard           =  +1.17      135  |   +1.00  768 |   +0.18 1459 |   +9.69  735 |  Old Dominion
 938  KJ Younger                =  +1.17      215  |   +0.31 1372 |   +0.86  774 |  +14.35  429 |  Texas St.
 939  Dax Hall                  =  +1.17      251  |   +2.36  158 |   -1.19 2798 |  +10.04  704 |  New Mexico
 940  Javan Simmons             =  +1.17      341  |   +1.45  499 |   -0.28 1943 |   +6.60  995 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Elmarko Jackson           =  +1.16      455  |   +2.06  239 |   -0.89 2568 |   +7.26  950 |  Georgetown
 942  Mouhamed Sylla            =  +1.16      258  |   +1.05  732 |   +0.11 1537 |  +15.93  345 |  West Virginia
 943  Lee Dort                  =  +1.16      143  |   +0.68 1031 |   +0.48 1114 |  +12.98  504 |  California
 944  Jake Wilkins              =  +1.16      317  |   +0.41 1276 |   +0.75  870 |  +10.36  679 |  California
 945  Kolton Mitchell           =  +1.16      319  |   +1.74  358 |   -0.58 2265 |   +7.40  939 |  Ohio
 946  Isaiah Chappell           =  +1.16      315  |   +0.74  979 |   +0.41 1181 |   +7.68  916 |  UC Davis
 947  AJ Bates                  =  +1.16      143  |   -0.19 1920 |   +1.35  441 |  +20.15  178 |  Utah St.
 948  Nick Townsend             =  +1.15      444  |   +0.42 1265 |   +0.73  886 |   +8.16  860 |  Stanford
 949  Kris Keinys               =  +1.15      175  |   +1.02  754 |   +0.14 1501 |   +7.88  896 |  Houston Christian
 950  Ven-Allen Lubin           =  +1.15      407  |   +0.83  901 |   +0.32 1284 |  +11.76  574 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Ege Demir                 =  +1.15      226  |   +0.51 1165 |   +0.64  961 |  +10.34  681 |  Duquesne
 952  CJ Luster                 =  +1.15      295  |   +2.32  168 |   -1.18 2785 |   +9.28  766 |  UNCW
 953  Jordan Clayton            =  +1.15      367  |   +0.70 1010 |   +0.45 1151 |   +2.29 1390 |  Massachusetts
 954  Preston Fowler            =  +1.14      384  |   +1.76  349 |   -0.62 2307 |   +8.87  806 |  James Madison
 955  Emmanuel Okorafor         =  +1.14      114  |   +0.84  889 |   +0.30 1314 |  +10.40  677 |  Wichita St.
 956  Adriel Nyorha             =  +1.14      435  |   +1.23  614 |   -0.09 1759 |   +5.03 1144 |  Pacific
 957  Mervedi Miteo             =  +1.14      100  |   +0.81  915 |   +0.32 1280 |  +15.24  380 |  Rutgers
 958  Alex Harper               =  +1.14      205  |   +1.07  714 |   +0.06 1592 |   +1.11 1489 |  Charleston So.
 959  Darius Adams              =  +1.13      210  |   -0.19 1905 |   +1.32  455 |  +15.02  389 |  NC State
 960  CHRIS.JONES               =  +1.13      215  |   +0.47 1203 |   +0.66  944 |   +4.56 1194 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Dylan Ducommun            =  +1.13      308  |   +0.61 1090 |   +0.52 1072 |   -2.12 1795 |  Buffalo
 962  BJ Ranson                 =  +1.13      372  |   -0.39 2107 |   +1.51  354 |   +9.30  763 |  Saint Joseph's
 963  Sean Logan                =  +1.13      352  |   -1.02 2635 |   +2.15  120 |   +9.22  770 |  Saint Joseph's
 964  RJ Jones                  =  +1.13      192  |   +0.61 1085 |   +0.51 1084 |   +0.46 1570 |  Washington St.
 965  Cole Certa                =  +1.13      430  |   +0.02 1665 |   +1.11  604 |   +2.10 1402 |  Clemson
 966  Augustinas Kiudulas       =  +1.12      246  |   -0.07 1785 |   +1.20  536 |   +5.53 1106 |  Western Mich.
 967  Momo Nkugwa               =  +1.12      305  |   +1.24  610 |   -0.12 1788 |   +0.06 1596 |  Vermont
 968  Kobi Pearson              =  +1.12      160  |   +0.76  962 |   +0.36 1232 |   +6.34 1022 |  SFA
 969  Jon Mekonnen              =  +1.12      304  |   +1.34  556 |   -0.22 1884 |   +6.12 1045 |  South Dakota St.
 970  London Praytor            =  +1.12      134  |   -0.02 1711 |   +1.14  574 |   +3.30 1297 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Cade Bennett              =  +1.12      220  |   +1.27  595 |   -0.15 1815 |   -7.08 2240 |  Northern Ariz.
 972  Brooklyn Hicks            =  +1.12      342  |   +0.14 1544 |   +0.98  700 |   +1.99 1420 |  CSUN
 973  Tyler Doyle               =  +1.12      401  |   +1.08  709 |   +0.04 1617 |   -3.89 1954 |  Bellarmine
 974  Darrel Yepdo              =  +1.12      163  |   +0.92  837 |   +0.20 1434 |   +4.10 1233 |  Vermont
 975  Caden Symons              =  +1.12      313  |   +1.35  546 |   -0.24 1905 |   +1.85 1434 |  Evansville
 976  Jeremiah Davis            =  +1.11      251  |   +2.25  189 |   -1.13 2758 |   +1.92 1429 |  Montana St.
 977  Del Jones                 =  +1.11      141  |   -0.77 2433 |   +1.88  180 |  +10.17  692 |  Seton Hall
 978  Peyton McCollum           =  +1.11      155  |   +1.75  351 |   -0.64 2330 |  +15.50  367 |  Iowa
 979  Brett Freeman             =  +1.11      140  |   -0.46 2173 |   +1.57  323 |   -1.65 1748 |  Tarleton St.
 980  Grayson Grove             =  +1.11      212  |   +1.41  511 |   -0.30 1966 |  +10.84  639 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Ndewedo Newbury           =  +1.11      260  |   -0.25 1969 |   +1.36  434 |   +4.30 1214 |  San Francisco
 982  Ethan Elliott             =  +1.10      221  |   +0.19 1494 |   +0.92  734 |   +3.82 1255 |  Northern Ky.
 983  Clayton Parker            =  +1.10      335  |   +1.92  293 |   -0.82 2499 |   -2.99 1864 |  Morehead St.
 984  Denis Badalau             =  +1.10      151  |   -0.28 2003 |   +1.38  418 |   +4.57 1192 |  Towson
 985  Mekai Johnson             =  +1.09      153  |   -0.37 2090 |   +1.46  384 |  +10.18  690 |  Saint Joseph's
 986  Dasonte Bowen             =  +1.09      415  |   +1.09  702 |   -0.00 1667 |   +5.25 1132 |  Penn St.
 987  Aidan Cammann             =  +1.09      209  |   +0.46 1222 |   +0.63  966 |  +11.08  620 |  Stanford
 988  Ade Popoola               =  +1.09      313  |   +0.43 1256 |   +0.65  946 |   +9.08  782 |  DePaul
 989  Kaleb Glenn               =  +1.09      171  |   -0.25 1972 |   +1.34  447 |  +14.98  394 |  Michigan St.
 990  Tunde Vahlberg Fasasi     =  +1.09      382  |   +0.38 1304 |   +0.70  913 |   +7.86  898 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Bol Agu                   =  +1.09      277  |   -0.43 2141 |   +1.51  355 |   -5.49 2098 |  FDU
 992  Hunter Harding            =  +1.08      173  |   +0.95  809 |   +0.13 1515 |   -0.93 1675 |  Elon
 993  EJ Horton                 =  +1.08      189  |   -1.23 2794 |   +2.31   93 |   +7.34  945 |  North Texas
 994  Chaze Harris              =  +1.08      261  |   +2.05  244 |   -0.97 2621 |   +8.99  792 |  Charlotte
 995  Kameron Taylor            =  +1.08      425  |   +1.81  334 |   -0.73 2409 |   +9.89  720 |  Florida St.
 996  Hudson Mayes              =  +1.08      299  |   +1.17  649 |   -0.09 1763 |   +8.24  851 |  New Mexico
 997  Jonathan Griman           =  +1.07      157  |   +0.04 1637 |   +1.03  651 |   +9.71  733 |  Arizona St.
 998  D.J. Wagner               =  +1.07      337  |   +0.95  805 |   +0.11 1532 |   +6.38 1018 |  Maryland
 999  Sean Pouedet              =  +1.07      102  |   +0.06 1621 |   +1.01  677 |   +8.68  818 |  CSU Bakersfield
1000  M.J. Wardlow              =  +1.07      217  |   +1.04  739 |   +0.03 1632 |   +6.13 1042 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Braeden Carrington        =  +1.07      351  |   +0.17 1519 |   +0.90  747 |   +5.80 1075 |  Wisconsin
1002  Joaquim Boumtje Boumtje   =  +1.07      281  |   -0.09 1806 |   +1.16  559 |  +12.45  533 |  Duke
1003  Alex Wilkins              =  +1.06      330  |   +1.33  558 |   -0.27 1935 |   +8.26  849 |  Kentucky
1004  Jason Scott               =  +1.06      105  |   +1.73  361 |   -0.67 2360 |   -2.20 1805 |  Cal Poly
1005  Samson Aletan             =  +1.06      103  |   -0.65 2321 |   +1.71  245 |  +11.48  595 |  Providence
1006  Aaron Goldstein           =  +1.06      125  |   +1.29  587 |   -0.23 1902 |   +2.45 1374 |  South Alabama
1007  Matas Buteliauskas        =  +1.06      123  |   -0.51 2213 |   +1.57  326 |   +3.01 1317 |  Buffalo
1008  Jaiden Glover-Toscano     =  +1.06      336  |   +0.32 1364 |   +0.74  883 |  +10.72  649 |  Saint Joseph's
1009  Derek Rollins             =  +1.06      159  |   +0.30 1380 |   +0.75  858 |   -2.25 1810 |  Lindenwood
1010  Al Amadou                 =  +1.06      108  |   +1.55  454 |   -0.49 2174 |   -8.29 2368 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Riley Jacobs              =  +1.05      331  |   +0.12 1569 |   +0.94  722 |   -5.81 2134 |  UMBC
1012  Trevor Mullin             =  +1.05      344  |   +0.85  888 |   +0.21 1421 |   -3.31 1890 |  Yale
1013  Lance Waddles             =  +1.05      449  |   +2.06  241 |   -1.00 2657 |   -2.27 1813 |  Campbell
1014  Mookie Cook               =  +1.05      250  |   +0.58 1117 |   +0.47 1123 |   +7.41  937 |  San Jose St.
1015  Cameron Lomax             =  +1.05      120  |   +2.07  235 |   -1.02 2673 |  +15.86  348 |  SMU
1016  Talis Soulhac             =  +1.05      307  |   -0.31 2030 |   +1.36  435 |  +16.83  303 |  Murray St.
1017  Martay Barnes             =  +1.04      195  |   +0.00 1684 |   +1.04  642 |  +10.71  651 |  Florida St.
1018  Giannos Xanthopoulos      =  +1.04      128  |   -0.56 2250 |   +1.60  302 |   +2.04 1410 |  New Hampshire
1019  Micah Smith               =  +1.04      234  |   +0.19 1493 |   +0.85  787 |   -5.53 2102 |  West Ga.
1020  Jack Janicki              =  +1.04      104  |   +0.72  993 |   +0.32 1279 |  +13.45  478 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Solomon Ominu             =  +1.04      168  |   +0.27 1414 |   +0.77  848 |   -5.71 2128 |  LSU New Orleans
1022  Kanye Clary               =  +1.04      118  |   +0.32 1361 |   +0.72  895 |  +10.51  669 |  Oklahoma St.
1023  Khoi Thurmon              =  +1.04      199  |   -0.12 1849 |   +1.16  553 |   +6.68  985 |  Old Dominion
1024  Tyus Parrish-Tillman      =  +1.03      217  |   -0.09 1804 |   +1.12  588 |   -0.93 1674 |  UC Riverside
1025  Jaydon Young              =  +1.03      226  |   +1.49  486 |   -0.45 2133 |   +6.40 1013 |  North Carolina
1026  Braylon Wenger            =  +1.03      390  |   -0.33 2046 |   +1.36  432 |   +5.03 1147 |  Louisiana Tech
1027  Jonathan Barton           =  +1.03      228  |   -0.69 2359 |   +1.72  238 |   +3.97 1243 |  Towson
1028  Malick Diallo             =  +1.03      182  |   -0.36 2086 |   +1.39  413 |   +4.47 1203 |  Loyola Chicago
1029  Liutauras Lelevicius      =  +1.03      373  |   +0.69 1016 |   +0.34 1269 |   +3.26 1301 |  Clemson
1030  Larry Johnson             =  +1.02      320  |   +2.02  253 |   -1.00 2655 |   +6.46 1009 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Cobi Campbell             =  +1.02      154  |   +2.03  249 |   -1.00 2660 |  +12.55  528 |  Liberty
1032  Boubacar Djigo            =  +1.02      142  |   +0.34 1343 |   +0.68  929 |   +8.68  819 |  Marshall
1033  Rolyns Aligbe             =  +1.02      201  |   -0.44 2146 |   +1.45  385 |  +11.95  558 |  Xavier
1034  Moussa Konare             =  +1.02      179  |   +0.02 1661 |   +1.00  682 |   +4.25 1217 |  Western Ky.
1035  Miles Byrd                =  +1.02      394  |   -0.50 2205 |   +1.52  350 |   +4.97 1151 |  Providence
1036  Parker Jones              =  +1.02      360  |   +1.04  740 |   -0.02 1688 |   -1.48 1724 |  Colgate
1037  Jahmere Tripp             =  +1.02      271  |   +0.66 1051 |   +0.35 1247 |  +12.07  554 |  Rhode Island
1038  Jalen Jackson             =  +1.02      368  |   +0.83  903 |   +0.18 1450 |   +7.67  917 |  Butler
1039  Q.WILLIAMS                =  +1.01      102  |   -0.19 1912 |   +1.20  530 |   +4.70 1175 |  Coastal Carolina
1040  DJ Hudson                 =  +1.00      140  |   +0.83  902 |   +0.17 1466 |  +11.48  594 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Brayden Young             =  +1.00      246  |   -0.75 2416 |   +1.76  219 |   +0.03 1599 |  Northeastern
1042  JaQualon "JQ" Roberts     =  +1.00      165  |   +0.53 1156 |   +0.47 1126 |  +14.17  434 |  Davidson
1043  Amon Dörries              =  +1.00      334  |   +2.18  202 |   -1.19 2790 |   +6.82  973 |  Richmond
1044  Christian King            =  +0.99      218  |   +1.11  693 |   -0.11 1782 |   +2.60 1357 |  Montana St.
1045  Decarl Payne              =  +0.99      143  |   +0.24 1445 |   +0.75  864 |   +8.89  803 |  ETSU
1046  Triston Wilson            =  +0.99      386  |   +1.24  611 |   -0.24 1910 |   -4.50 2011 |  Presbyterian
1047  Ben Bradford              =  +0.99      354  |   +0.08 1608 |   +0.92  733 |   +2.43 1376 |  Col. of Charleston
1048  Sean Cusano               =  +0.99      167  |   +1.42  510 |   -0.43 2113 |   +6.33 1024 |  Chattanooga
1049  Matthieu Biembongo        =  +0.99      115  |   -0.90 2549 |   +1.89  174 |   -0.95 1677 |  Western Ill.
1050  Ryan Jackson, Jr.         =  +0.98      132  |   +0.64 1064 |   +0.34 1266 |   +9.94  713 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  RaSheed Jones             =  +0.98      203  |   +0.77  951 |   +0.21 1411 |   +9.75  731 |  Rutgers
1052  Terrance Arceneaux        =  +0.98      173  |   +0.46 1221 |   +0.52 1070 |  +16.85  302 |  George Washington
1053  Arrinten Page             =  +0.98      261  |   -0.11 1827 |   +1.09  617 |   +4.15 1228 |  Providence
1054  Arden Conyers             =  +0.98      216  |   +0.78  937 |   +0.20 1433 |  +10.92  633 |  Charlotte
1055  Dhani Miller              =  +0.98      315  |   -0.20 1923 |   +1.18  546 |   +3.17 1308 |  Kent St.
1056  Tiefing Diawara           =  +0.98      149  |   +1.96  277 |   -0.99 2637 |   +8.95  798 |  South Fla.
1057  Hudson Scroggins          =  +0.98      112  |   +0.67 1047 |   +0.31 1301 |   +7.92  888 |  Valparaiso
1058  Brandon Jennings          =  +0.97      276  |   +1.21  629 |   -0.24 1906 |   +9.95  711 |  VCU
1059  Tamiel Green              =  +0.97      197  |   -0.02 1715 |   +0.99  687 |   -6.19 2162 |  Northern Ariz.
1060  Sheek Pearson             =  +0.97      133  |   +0.34 1338 |   +0.63  968 |  +15.96  341 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Michael Marcus Jr.        =  +0.97      121  |   +0.85  886 |   +0.12 1525 |  +16.91  298 |  George Mason
1062  Kaden House               =  +0.97      250  |   +0.75  975 |   +0.22 1406 |   +4.82 1167 |  Maryland
1063  Shane Pendergrass         =  +0.97      170  |   +0.68 1032 |   +0.29 1328 |  +15.49  369 |  George Mason
1064  Zayden High               =  +0.97      379  |   +0.59 1103 |   +0.37 1217 |   +8.12  864 |  South Fla.
1065  Brock Vice                =  +0.97      313  |   +1.14  668 |   -0.18 1843 |   +1.84 1435 |  Kansas St.
1066  Michael Mora              =  +0.96      253  |   +0.62 1082 |   +0.35 1258 |  +10.03  705 |  Wyoming
1067  Jamal Sumlin              =  +0.96      302  |   +0.69 1021 |   +0.28 1341 |   +3.00 1318 |  Kent St.
1068  Erik Makke                =  +0.96      273  |   +1.73  364 |   -0.76 2451 |   +2.48 1373 |  SFA
1069  Trevon Carter-Givens      =  +0.96      129  |   -0.39 2113 |   +1.35  439 |  +13.06  499 |  Creighton
1070  Chace Holley              =  +0.96      220  |   -0.29 2006 |   +1.25  495 |   +4.73 1173 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Malik Mack                =  +0.96      438  |   +0.61 1092 |   +0.35 1245 |   +3.64 1269 |  Providence
1072  Logan Duncomb             =  +0.96      335  |   +1.82  331 |   -0.86 2535 |  +12.32  542 |  Notre Dame
1073  Neiko Mundey              =  +0.96      103  |   +0.22 1468 |   +0.74  880 |  +20.99  158 |  Texas A&M
1074  Morris Ugusuk             =  +0.96      344  |   +1.53  460 |   -0.58 2259 |   +6.39 1015 |  Stony Brook
1075  Zach Kinziger             =  +0.95      183  |   +0.84  896 |   +0.11 1533 |   +7.63  921 |  Wisconsin
1076  Jimmie Williams           =  +0.95      261  |   +0.94  823 |   +0.01 1647 |   +8.04  872 |  Ohio St.
1077  Jordy Barnes              =  +0.95      310  |   +0.05 1631 |   +0.90  750 |   +1.00 1506 |  Utah Valley
1078  Chansey Willis Jr.        =  +0.95      347  |   +0.30 1388 |   +0.65  948 |   +2.63 1354 |  Kent St.
1079  Damon Howard Jr           =  +0.95      108  |   -0.43 2142 |   +1.38  422 |  +12.21  548 |  Tennessee St.
1080  Felipe Patino             =  +0.94      246  |   -0.36 2076 |   +1.30  470 |   -5.34 2083 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Kyle Evans                =  +0.94      174  |   -0.06 1775 |   +1.01  676 |  +13.54  466 |  NC State
1082  Damien Mayo Jr.           =  +0.94      356  |   +0.94  820 |   +0.00 1663 |   +6.06 1052 |  Southern Ill.
1083  Olivier Rioux             =  +0.94      204  |   +0.55 1144 |   +0.39 1199 |   +5.24 1133 |  UC Irvine
1084  Katrelle Harmon           =  +0.94      305  |   +0.62 1081 |   +0.32 1285 |   +6.38 1017 |  Creighton
1085  Brett Decker Jr.          =  +0.94      244  |   +0.94  826 |   +0.00 1662 |  +13.53  468 |  Baylor
1086  Brandon Garrison          =  +0.94      269  |   +2.06  240 |   -1.12 2750 |   +3.83 1253 |  Alabama
1087  Marley Zeller             =  +0.93      142  |   +0.33 1348 |   +0.60 1001 |   +4.52 1199 |  Cal St. Fullerton
1088  Troy Henderson            =  +0.93      138  |   +0.82  907 |   +0.11 1542 |  +12.50  532 |  Tennessee
1089  John Bol                  =  +0.93      318  |   +0.18 1497 |   +0.75  865 |   +5.55 1103 |  UCF
1090  Jaylen Smith              =  +0.93      421  |   +1.02  755 |   -0.09 1760 |   +3.48 1284 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Jeremiah Jones            =  +0.93      305  |   +0.67 1045 |   +0.26 1367 |   +6.61  993 |  Lamar University
1092  Marqus Marion             =  +0.93      298  |   +0.51 1166 |   +0.41 1182 |   +2.86 1331 |  ETSU
1093  Colin White               =  +0.93      136  |   -0.24 1957 |   +1.16  552 |   +9.67  738 |  Akron
1094  Mason Fuentes             =  +0.93      196  |   +0.02 1660 |   +0.91  740 |   -7.20 2252 |  Stetson
1095  Ozgur Cengiz              =  +0.92      229  |   +1.72  367 |   -0.79 2474 |   +5.39 1117 |  Stony Brook
1096  Mike James                =  +0.92      426  |   -0.09 1803 |   +1.01  673 |   +6.87  970 |  South Fla.
1097  Timotej Malovec           =  +0.92      260  |   +1.22  625 |   -0.30 1964 |   +1.78 1438 |  Kansas St.
1098  Cheikh Biteye             =  +0.92      114  |   -0.20 1921 |   +1.11  602 |   -3.94 1961 |  Nicholls
1099  Jeremiah Cherry           =  +0.91      303  |   +0.78  941 |   +0.14 1495 |  +10.18  688 |  San Diego St.
1100  Jeremiah Johnson          =  +0.91      204  |   +0.56 1126 |   +0.35 1248 |   +9.74  732 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  De'Ante Green             =  +0.91      336  |   +0.87  872 |   +0.05 1609 |   +7.84  903 |  Tennessee Tech
1102  Caden Powell              =  +0.91      215  |   +0.35 1332 |   +0.56 1034 |  +10.58  665 |  Baylor
1103  Quel'Ron House            =  +0.91      271  |   +1.19  644 |   -0.28 1941 |  +13.13  494 |  Texas St.
1104  Johnny Kinziger           =  +0.91      420  |   +1.46  492 |   -0.55 2227 |   +2.56 1363 |  Illinois St.
1105  Jibbe Sicking             =  +0.91      327  |   -1.07 2670 |   +1.98  159 |   +4.65 1182 |  Kansas City
1106  Jaylen Fenner             =  +0.90      421  |   -0.71 2381 |   +1.62  294 |   +4.73 1172 |  Louisiana Tech
1107  Alex Mack                 =  +0.90      214  |   -0.09 1800 |   +0.99  690 |  -10.47 2561 |  Canisius
1108  Cale Barclay              =  +0.90      238  |   +0.41 1274 |   +0.49 1101 |   -7.69 2308 |  Southern Utah
1109  Khaman Maker              =  +0.90      192  |   +0.22 1469 |   +0.68  927 |   +7.94  885 |  Marshall
1110  Yoav Vitlem               =  +0.90      398  |   -1.30 2839 |   +2.20  114 |   +2.59 1360 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Amadou Doumbia            =  +0.90      249  |   +0.06 1620 |   +0.83  798 |   +7.92  887 |  Arkansas St.
1112  Adlan Elamin              =  +0.90      161  |   -0.01 1699 |   +0.91  742 |  +13.98  445 |  Cincinnati
1113  Elias Rapieque            =  +0.90      196  |   -1.24 2797 |   +2.13  125 |   +4.38 1207 |  Loyola Chicago
1114  Billy White III           =  +0.89      249  |   +2.00  262 |   -1.11 2740 |  +10.36  680 |  SMU
1115  Ruben Dominguez           =  +0.89      257  |   -0.43 2143 |   +1.32  452 |  +11.07  622 |  Xavier
1116  Dontrez Williams          =  +0.89      270  |   +0.44 1249 |   +0.45 1143 |   +1.74 1442 |  UNLV
1117  Vincent Delano            =  +0.89      230  |   +0.92  835 |   -0.03 1699 |   -6.24 2170 |  Northern Colo.
1118  David Tubek               =  +0.89      294  |   +0.92  839 |   -0.03 1692 |   -7.65 2306 |  USC Upstate
1119  Jaylin Stewart            =  +0.89      113  |   +1.40  515 |   -0.51 2191 |   +6.26 1031 |  SMU
1120  Saliou Niang              =  +0.89      349  |   +0.98  778 |   -0.09 1764 |  +17.44  275 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Kerem Konan               =  +0.88      333  |   +0.67 1042 |   +0.21 1412 |   +7.85  899 |  Duquesne
1122  Grant Neal                =  +0.88      180  |   +0.32 1358 |   +0.55 1045 |   -2.99 1865 |  Bellarmine
1123  Armon Almuttar            =  +0.88      116  |   -0.11 1831 |   +0.99  692 |   +1.05 1499 |  Northwestern St.
1124  Precious Idiaru           =  +0.88      274  |   +1.98  270 |   -1.10 2737 |   +1.05 1501 |  IU Indy
1125  King Grace                =  +0.87      246  |   +1.61  425 |   -0.73 2413 |   +8.81  810 |  Mississippi St.
1126  Jaxson Thompson           =  +0.87      353  |   +1.29  592 |   -0.42 2106 |   +3.70 1261 |  Rice
1127  Joshua Dalton             =  +0.87      342  |   +0.93  834 |   -0.06 1727 |   -3.01 1866 |  Elon
1128  Pearson Carmichael        =  +0.87      277  |   +0.26 1428 |   +0.61  987 |   +8.20  858 |  Boise St.
1129  Jamari McDowell           =  +0.86      320  |   +1.69  383 |   -0.82 2506 |  +10.64  660 |  Wake Forest
1130  EJ Vernon                 =  +0.86      193  |   -0.84 2490 |   +1.70  253 |   +7.26  948 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Tyran Mason               =  +0.86      392  |   +0.61 1088 |   +0.25 1374 |   +3.74 1258 |  ETSU
1132  Ty Pence                  =  +0.86      254  |   +0.38 1308 |   +0.48 1107 |   +8.70  815 |  Akron
1133  Nick Allen                =  +0.86      131  |   +0.28 1407 |   +0.58 1020 |   +6.98  966 |  Illinois St.
1134  Dominick Nelson           =  +0.85      318  |   -0.18 1895 |   +1.03  648 |   +0.49 1566 |  Utah Valley
1135  Isaiah Johnson-Arigu      =  +0.85      321  |   +1.65  396 |   -0.80 2483 |   -4.14 1980 |  UNI
1136  Cameron Grant             =  +0.85      336  |   +1.42  509 |   -0.57 2255 |   -5.62 2114 |  UNC Greensboro
1137  Frank Oguche              =  +0.85      234  |   +1.12  683 |   -0.27 1936 |   +7.69  912 |  Charlotte
1138  Kole Williams             =  +0.85      247  |   +0.38 1307 |   +0.47 1128 |   -3.86 1950 |  Le Moyne
1139  Julius Price              =  +0.84      441  |   +0.46 1217 |   +0.38 1207 |   +7.34  943 |  Stanford
1140  Isaac Hawkins             =  +0.84      181  |   +0.97  787 |   -0.13 1794 |   +1.25 1476 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Benny Gealer              =  +0.83      325  |   +1.21  627 |   -0.38 2068 |   +7.49  931 |  UIC
1142  JT Pettigrew              =  +0.83      313  |   +0.87  870 |   -0.03 1706 |   +5.22 1135 |  Valparaiso
1143  Jerrin Samuel             =  +0.83      147  |   +0.09 1591 |   +0.74  876 |  +10.15  695 |  Furman
1144  Devon Pryor               =  +0.83      314  |   -0.01 1701 |   +0.84  792 |   -1.42 1716 |  UTRGV
1145  Aidan McDowell            =  +0.83      342  |   +0.30 1379 |   +0.53 1065 |   -1.90 1768 |  Sam Houston
1146  Mister Dean               =  +0.83      104  |   +0.91  849 |   -0.07 1741 |   +3.79 1257 |  UCF
1147  Jalen Pitre               =  +0.83      194  |   +0.38 1309 |   +0.45 1146 |   -1.46 1720 |  Buffalo
1148  Dai Dai Ames              =  +0.83      256  |   +0.01 1675 |   +0.82  814 |   +7.96  884 |  Tennessee
1149  Kayde Dotson              =  +0.83      176  |   -0.21 1939 |   +1.04  643 |   -2.55 1835 |  UC San Diego
1150  Jamier Jones              =  +0.83      294  |   +0.46 1219 |   +0.37 1225 |   +6.15 1040 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Sin'Cere Jones            =  +0.81      101  |   -0.06 1771 |   +0.88  765 |  +16.27  329 |  Virginia Tech
1152  Jackson Holt              =  +0.81      241  |   +0.58 1111 |   +0.23 1396 |   -4.10 1975 |  Eastern Ky.
1153  Dragos Lungu              =  +0.81      380  |   +0.57 1122 |   +0.24 1391 |   +1.57 1455 |  Fresno St.
1154  Tristen Guillouette       =  +0.81      139  |   +0.80  923 |   +0.01 1645 |   +7.13  957 |  FGCU
1155  Lase Olalere              =  +0.81      286  |   +0.06 1624 |   +0.75  863 |   -0.31 1629 |  Charleston So.
1156  Joe Sayler                =  +0.81      311  |   +1.50  479 |   -0.69 2386 |   +5.21 1137 |  South Dakota St.
1157  Trevian Carson            =  +0.81      140  |   +0.18 1496 |   +0.62  975 |  +14.32  430 |  Cincinnati
1158  Jayden Dawson             =  +0.80      297  |   +0.34 1342 |   +0.46 1137 |   +5.38 1118 |  Loyola Chicago
1159  Davion Hill               =  +0.80      288  |   +1.71  371 |   -0.91 2578 |   +5.54 1104 |  San Diego
1160  Eric Dibami               =  +0.80      202  |   -0.09 1812 |   +0.89  758 |  +10.88  636 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Vaughn Weems              =  +0.80      349  |   +0.79  927 |   +0.00 1660 |   +7.54  929 |  Nevada
1162  KJ Cochran                =  +0.80      171  |   +1.77  343 |   -0.98 2627 |   +2.42 1377 |  Santa Clara
1163  Ishan Sharma              =  +0.80      376  |   +1.22  619 |   -0.43 2115 |  +10.71  652 |  Saint Louis
1164  Beau Billingsley          =  +0.80      182  |   -0.28 2002 |   +1.08  623 |   +0.44 1571 |  A&M-Corpus Christi
1165  Landon Vanderwarker       =  +0.79      195  |   -0.74 2405 |   +1.54  343 |   +4.55 1196 |  Kent St.
1166  Hamad Mousa               =  +0.79      322  |   +1.17  650 |   -0.38 2063 |   -6.52 2196 |  Cal Poly
1167  Sasa Ciani                =  +0.79      194  |   -0.24 1965 |   +1.03  647 |   -3.09 1873 |  Sacramento St.
1168  Gerard O'Keefe            =  +0.79      340  |   +0.96  797 |   -0.17 1841 |   +6.27 1028 |  Columbia
1169  Jayson Petty              =  +0.79      287  |   -0.42 2136 |   +1.21  518 |   -6.54 2199 |  Central Mich.
1170  Luka Savanovic            =  +0.79      114  |   +0.68 1028 |   +0.11 1547 |   +1.90 1430 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Roman Siulepa             =  +0.79      184  |   -0.61 2297 |   +1.40  410 |  +19.12  210 |  Ole Miss
1172  Corey Chest               =  +0.78      129  |   +0.84  890 |   -0.06 1730 |   +4.63 1183 |  McNeese
1173  Chandler Watts            =  +0.78      163  |   +0.53 1157 |   +0.25 1375 |   -3.86 1949 |  Southern Miss.
1174  Christian Williams        =  +0.78      318  |   +0.69 1022 |   +0.09 1565 |   +3.23 1304 |  Cal St. Fullerton
1175  Dorian Finister           =  +0.78      263  |   -0.24 1956 |   +1.02  663 |   +7.69  913 |  Charlotte
1176  David Terrell Jr.         =  +0.78      319  |   +0.53 1155 |   +0.25 1378 |  +10.71  650 |  SMU
1177  Anton Strelnikov          =  +0.77      196  |   +0.31 1375 |   +0.47 1130 |   +4.93 1160 |  Dartmouth
1178  Cameron Fens              =  +0.77      134  |   +0.21 1474 |   +0.56 1037 |   +5.92 1064 |  North Carolina
1179  Isaiah Sutherland         =  +0.77      239  |   +0.41 1273 |   +0.36 1244 |   -0.74 1662 |  Green Bay
1180  Jayden Riley              =  +0.77      122  |   -0.21 1941 |   +0.98  694 |   +0.99 1509 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Elijah Jones              =  +0.76      243  |   +0.16 1524 |   +0.60  999 |  +13.16  489 |  George Mason
1182  Jaquan Womack             =  +0.76      356  |   +0.48 1202 |   +0.29 1331 |   +3.18 1307 |  Towson
1183  Ansar Osman               =  +0.76      102  |   +0.19 1489 |   +0.57 1032 |   -1.83 1761 |  North Ala.
1184  Ariik Mawien              =  +0.75      113  |   +0.70 1013 |   +0.06 1599 |   -1.92 1772 |  Northern Colo.
1185  Tylen Riley               =  +0.75      222  |   +0.12 1568 |   +0.63  965 |  +10.82  641 |  Cincinnati
1186  Jaxon Prunty              =  +0.75      185  |   +0.54 1149 |   +0.21 1417 |   -3.02 1868 |  Western Caro.
1187  Andrew Osasuyi            =  +0.75      124  |   +0.15 1540 |   +0.60  997 |  +12.09  553 |  Georgia
1188  Dimitri Clerc             =  +0.74      112  |   +0.04 1640 |   +0.70  911 |   +6.70  983 |  Massachusetts
1189  Kaia Isaac                =  +0.74      270  |   -1.08 2684 |   +1.83  196 |   -2.79 1851 |  Portland
1190  Evan Boisdur              =  +0.74      291  |   +0.39 1297 |   +0.35 1252 |   -0.52 1648 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Alier Maluk               =  +0.73      252  |   +1.72  366 |   -0.99 2635 |   +6.62  992 |  McNeese
1192  Langston Redfield         =  +0.73      161  |   +0.61 1091 |   +0.13 1521 |   +4.97 1152 |  UC Irvine
1193  Marin Petkov              =  +0.73      151  |   -0.08 1790 |   +0.81  825 |   +6.10 1050 |  Ohio
1194  Gasper Kocevar            =  +0.73      128  |   -0.02 1709 |   +0.74  872 |   +4.96 1157 |  Howard
1195  Elijah Duval              =  +0.73      202  |   +0.91  847 |   -0.18 1848 |   +3.21 1305 |  UAB
1196  Salim London              =  +0.73      415  |   +0.65 1061 |   +0.08 1578 |   +0.95 1516 |  UAB
1197  Elijah Price              =  +0.73      363  |   +1.38  534 |   -0.65 2339 |   +7.68  914 |  Nevada
1198  Oliver Kanden             =  +0.73      150  |   +1.32  569 |   -0.60 2279 |   +5.76 1078 |  Pepperdine
1199  Michael Walz              =  +0.73      254  |   +0.79  929 |   -0.06 1731 |   +7.84  902 |  Charlotte
1200  Bryson Lucas              =  +0.72      359  |   +2.17  205 |   -1.45 2953 |   +0.49 1564 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Reese Miller              =  +0.72      298  |   -0.36 2082 |   +1.08  622 |   +6.72  981 |  UTEP
1202  Karl Poom                 =  +0.72      170  |   +0.91  850 |   -0.19 1855 |   -4.03 1966 |  North Dakota St.
1203  Dominik Robinson          =  +0.72      174  |   +0.52 1159 |   +0.19 1439 |   -1.91 1771 |  Washington St.
1204  Nyk Lewis                 =  +0.72      372  |   +1.35  547 |   -0.63 2325 |   +9.84  722 |  VCU
1205  TreVaun Clark             =  +0.71      126  |   +0.05 1634 |   +0.67  937 |   +0.00 1605 |  UT Arlington
1206  Hayden Tibbits            =  +0.71      465  |   +1.48  487 |   -0.77 2456 |   +3.27 1300 |  St. Thomas (MN)
1207  Jeremy Elyzee             =  +0.71      358  |   +1.30  580 |   -0.59 2277 |   +1.55 1456 |  UAB
1208  Lathan Sommerville        =  +0.71      239  |   +1.10  698 |   -0.39 2073 |   +3.70 1262 |  Washington
1209  Tom House                 =  +0.71      358  |   +1.71  370 |   -1.00 2659 |   +6.93  968 |  Furman
1210  Will Felton               =  +0.71      275  |   +0.39 1295 |   +0.31 1293 |   +0.86 1523 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Caden Pierce              =  +0.70      294  |   +0.58 1114 |   +0.12 1524 |   +6.41 1011 |  Purdue
1212  Quan Lax                  =  +0.70      222  |   +0.76  963 |   -0.06 1726 |   -3.71 1941 |  North Ala.
1213  Curtis Givens III         =  +0.70      176  |   -0.56 2248 |   +1.25  492 |   +7.60  922 |  Ohio St.
1214  Josh Hayes                =  +0.69      237  |   -0.70 2363 |   +1.39  415 |   +0.85 1525 |  Tarleton St.
1215  Cam Manyawu               =  +0.69      103  |   -0.40 2120 |   +1.09  616 |  +15.49  370 |  Iowa
1216  Daemar Kelly              =  +0.69      118  |   -0.22 1948 |   +0.91  736 |   -4.05 1970 |  Mercyhurst
1217  Rytis Petraitis           =  +0.69      172  |   -0.18 1898 |   +0.87  767 |   +7.35  941 |  New Mexico
1218  Elijah Gertrude           =  +0.69      232  |   -0.13 1856 |   +0.82  810 |  +14.62  414 |  Virginia
1219  Tajuan Simpkins           =  +0.69      287  |   +1.77  348 |   -1.08 2717 |   +9.01  789 |  Mississippi St.
1220  Demar Burton              =  +0.69      188  |   +0.32 1362 |   +0.37 1231 |  -10.73 2591 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Elton James               =  +0.69      169  |   +0.50 1178 |   +0.19 1444 |   -0.51 1647 |  Ga. Southern
1222  Keegan Harvey             =  +0.69      362  |   -0.45 2163 |   +1.14  572 |   -4.42 2005 |  Bryant
1223  Max Pikaar                =  +0.69      347  |   +1.60  427 |   -0.92 2581 |   +5.27 1130 |  Southern Ill.
1224  Lazar Djokovic            =  +0.68      354  |   +0.10 1580 |   +0.58 1019 |  +10.13  697 |  VCU
1225  Eoin Dillon               =  +0.68      226  |   -0.56 2254 |   +1.24  500 |   +1.07 1496 |  Belmont
1226  Devin Royal               =  +0.68      406  |   +0.28 1405 |   +0.40 1195 |   +5.91 1067 |  Villanova
1227  Luke Gray                 =  +0.68      281  |   +0.35 1333 |   +0.33 1274 |   -3.38 1900 |  Oral Roberts
1228  Milhan Charles            =  +0.68      139  |   +0.55 1139 |   +0.13 1519 |   +2.76 1342 |  Fla. Atlantic
1229  Aidan Hadaway             =  +0.67      162  |   -0.77 2441 |   +1.45  390 |   -1.24 1702 |  Green Bay
1230  Arness Lawson             =  +0.67      188  |   +0.59 1110 |   +0.09 1569 |   +7.74  908 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Mari Jordan               =  +0.67      305  |   -0.39 2108 |   +1.06  635 |   -8.68 2408 |  Bethune-Cookman
1232  Jackson Keith             =  +0.67      246  |   +0.10 1581 |   +0.57 1028 |  +11.07  621 |  Davidson
1233  Will James, Jr.           =  +0.67      289  |   -0.29 2009 |   +0.96  711 |   +0.41 1573 |  Toledo
1234  Oscar Goodman             =  +0.67      129  |   +0.69 1024 |   -0.02 1686 |  +11.93  560 |  Michigan
1235  Jaxson Ford               =  +0.67      198  |   +0.15 1539 |   +0.52 1073 |   -5.28 2079 |  East Texas A&M
1236  Jaheem Webber             =  +0.67      250  |   +0.30 1392 |   +0.37 1222 |   +6.50 1002 |  Southern Ill.
1237  Izaiah Day                =  +0.67      165  |   +1.22  624 |   -0.55 2230 |   -3.52 1916 |  Morehead St.
1238  Kany Musungay Tchanda     =  +0.66      141  |   +0.93  828 |   -0.27 1934 |   +0.14 1592 |  Longwood
1239  Anthony Thompson          =  +0.66      260  |   +0.14 1543 |   +0.52 1077 |  +10.15  696 |  Ohio St.
1240  Akbar Waheed III          =  +0.66      109  |   -0.46 2171 |   +1.12  592 |   +9.95  712 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Jamarion Davis-Fleming    =  +0.66      104  |   -0.88 2528 |   +1.54  340 |   +5.75 1080 |  Alabama
1242  Rene D'Amelio             =  +0.66      193  |   -0.09 1809 |   +0.75  861 |   -2.37 1826 |  California Baptist
1243  LJ Smith                  =  +0.66      227  |   +1.65  399 |   -0.99 2636 |   +9.15  778 |  Ohio St.
1244  Maksim Brnovic            =  +0.66      228  |   +0.76  967 |   -0.10 1767 |  +13.54  467 |  Arizona
1245  Devin Vanterpool          =  +0.65      173  |   -0.66 2331 |   +1.32  460 |   +2.77 1341 |  Providence
1246  Trevon Payton             =  +0.65      316  |   -0.99 2615 |   +1.64  277 |   -2.05 1789 |  Bradley
1247  Bol Dengdit               =  +0.65      284  |   +0.17 1513 |   +0.48 1111 |   +5.34 1124 |  Hawaii
1248  Trey Williams Jr          =  +0.65      132  |   +0.36 1324 |   +0.29 1322 |   +0.92 1519 |  Missouri St.
1249  CADE.TYSON                =  +0.65      144  |   +1.26  600 |   -0.60 2288 |  +10.09  700 |  Minnesota
1250  Massamba Diop             =  +0.65      262  |   +1.34  553 |   -0.70 2387 |   +6.55  997 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Uriyah Rojas              =  +0.65      330  |   +1.39  526 |   -0.74 2420 |   +8.70  816 |  Wyoming
1252  Gus Yalden                =  +0.65      152  |   +0.71 1006 |   -0.06 1729 |   +5.59 1098 |  Vermont
1253  Brennan Miller            =  +0.65      257  |   +0.85  882 |   -0.21 1872 |   -2.18 1801 |  SIUE
1254  Ben Oosterbaan            =  +0.65      196  |   -0.16 1880 |   +0.81  823 |   +8.15  861 |  San Francisco
1255  Travis Perry              =  +0.65      185  |   +0.22 1467 |   +0.43 1173 |   +9.48  753 |  Dayton
1256  Mike Broxton jr           =  +0.65      129  |   +1.39  521 |   -0.75 2430 |   -0.91 1672 |  UTSA
1257  AJ Storr                  =  +0.65      130  |   +0.48 1191 |   +0.16 1478 |   +1.92 1428 |  UNLV
1258  Caleb Hollenbeck          =  +0.64      233  |   +0.95  810 |   -0.31 1973 |   +6.71  982 |  Tennessee Tech
1259  Kareem Stagg              =  +0.64      268  |   +1.91  297 |   -1.27 2848 |   +9.70  734 |  Georgia
1260  Dayan Nessah              =  +0.64      280  |   +0.13 1563 |   +0.51 1082 |   +5.95 1061 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Kris Parker               =  +0.64      181  |   -1.09 2693 |   +1.73  231 |   +7.73  909 |  Kennesaw St.
1262  Tim Franks                =  +0.64      328  |   +0.38 1305 |   +0.26 1372 |   +3.18 1306 |  St. Thomas (MN)
1263  Luke Rasmussen            =  +0.64      267  |   +0.10 1588 |   +0.54 1054 |   +4.22 1219 |  Marshall
1264  Josiah Cunningham         =  +0.63      247  |   +0.96  794 |   -0.33 2001 |   +7.98  883 |  Columbia
1265  Chidi Chiakwelu           =  +0.63      273  |   +0.34 1335 |   +0.29 1332 |   -3.67 1934 |  Presbyterian
1266  William Whorton           =  +0.63      138  |   +0.84  893 |   -0.21 1879 |   +5.61 1096 |  Memphis
1267  Matt Bewley               =  +0.63      124  |   -0.58 2273 |   +1.21  512 |   -7.05 2239 |  LIU
1268  Chendall Weaver           =  +0.63      209  |   +0.17 1510 |   +0.46 1142 |  +13.06  497 |  Houston
1269  Seydina N'Diaye           =  +0.63      226  |   -0.50 2200 |   +1.12  587 |   +3.82 1256 |  FIU
1270  Foday Sheriff             =  +0.63      229  |   +1.35  545 |   -0.72 2399 |   -8.48 2384 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Buddy Hammer Jr.          =  +0.63      170  |   -0.04 1751 |   +0.67  935 |   +9.16  775 |  Akron
1272  Dillon Watt               =  +0.62      304  |   +0.59 1104 |   +0.03 1625 |   -2.68 1842 |  Army West Point
1273  Sam Orme                  =  +0.62      252  |   +0.15 1538 |   +0.48 1119 |  +14.14  437 |  Nebraska
1274  Jayden Thomas             =  +0.62      217  |   -0.30 2016 |   +0.92  729 |   -4.84 2035 |  North Dakota
1275  Tucker Anderson           =  +0.62      224  |   +0.48 1199 |   +0.14 1491 |   -0.59 1654 |  Central Ark.
1276  Owen Bronston, Jr.        =  +0.62      177  |   -0.21 1937 |   +0.83  805 |   -7.71 2317 |  Cleveland St.
1277  Elidjah Savane            =  +0.62      261  |   -0.78 2448 |   +1.40  409 |   -0.75 1665 |  Ga. Southern
1278  Jameel Morris             =  +0.62      250  |   -0.12 1842 |   +0.73  884 |   -9.13 2440 |  Bethune-Cookman
1279  Isaiah Lewis              =  +0.62      163  |   -0.10 1817 |   +0.72  894 |   -0.98 1685 |  A&M-Corpus Christi
1280  Nic Codie                 =  +0.61      180  |   -0.83 2480 |   +1.44  396 |   +8.91  801 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Jaylen Harrell            =  +0.61      396  |   +0.81  916 |   -0.20 1867 |   -4.00 1964 |  Washington St.
1282  Baye Fall                 =  +0.61      165  |   +0.30 1376 |   +0.30 1307 |   +1.98 1424 |  Fresno St.
1283  Dylan James               =  +0.60      318  |   -1.03 2641 |   +1.63  286 |  +14.99  393 |  George Washington
1284  Donovan Williams Jr.      =  +0.60      138  |   +1.31  573 |   -0.71 2394 |  +14.74  408 |  Georgia
1285  Korbin Dixon              =  +0.60      118  |   -0.66 2333 |   +1.26  487 |   +0.01 1604 |  Elon
1286  Rashaud Marshall          =  +0.59      242  |   -0.40 2119 |   +0.99  689 |   -3.64 1930 |  Austin Peay
1287  Kameron Foman             =  +0.59      278  |   +0.50 1170 |   +0.09 1568 |   -8.17 2364 |  Chicago St.
1288  Antoine Lorick III        =  +0.59      303  |   -0.05 1753 |   +0.64  958 |   -2.81 1855 |  Buffalo
1289  Gabriel Landeira          =  +0.59      163  |   +0.28 1400 |   +0.31 1303 |   +8.86  807 |  Georgetown
1290  Devin Williams            =  +0.59      251  |   +0.81  917 |   -0.22 1887 |   +7.02  961 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Braelon Green             =  +0.59      317  |   -0.81 2462 |   +1.40  411 |   +2.26 1391 |  Eastern Mich.
1292  Yoav Berman               =  +0.59      364  |   +0.65 1059 |   -0.07 1733 |   +7.23  953 |  Duquesne
1293  Jevon Porter              =  +0.59      402  |   +0.95  811 |   -0.36 2038 |   +1.12 1487 |  LMU (CA)
1294  Julian Bowie              =  +0.59      244  |   +1.20  635 |   -0.61 2298 |   +4.96 1156 |  Boise St.
1295  Mason Ritter              =  +0.59      289  |   +1.03  746 |   -0.44 2122 |   +6.26 1030 |  Columbia
1296  Torian Lee                =  +0.59      135  |   +0.18 1504 |   +0.41 1189 |   +4.77 1168 |  UC Irvine
1297  DUG.MCDANIEL              =  +0.59      125  |   +0.06 1625 |   +0.53 1064 |   +9.91  717 |  Pacific
1298  Eetu Heinonen             =  +0.58      139  |   +0.03 1655 |   +0.56 1041 |  +14.06  442 |  Davidson
1299  Yonatan Levy              =  +0.58      271  |   +0.22 1463 |   +0.36 1242 |   +3.51 1279 |  Chattanooga
1300  Josh Smith                =  +0.58      251  |   +0.95  813 |   -0.37 2051 |   -4.62 2020 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  LJ Hackman                =  +0.58      271  |   +1.37  538 |   -0.79 2472 |   +2.45 1375 |  Western Ky.
1302  Maruan Cicic              =  +0.58      153  |   +0.89  861 |   -0.31 1977 |   -0.63 1656 |  Green Bay
1303  Montana Wheeler           =  +0.58      178  |   +0.82  908 |   -0.25 1911 |   +3.42 1289 |  Kansas St.
1304  Kai Simpson               =  +0.57      325  |   +0.52 1158 |   +0.05 1605 |   -3.35 1898 |  Northwestern St.
1305  Isaiah Brown              =  +0.57      190  |   -0.04 1744 |   +0.61  984 |   +2.53 1365 |  Howard
1306  Rory Hawke                =  +0.57      108  |   +1.07  717 |   -0.50 2177 |  +11.64  584 |  Saint Mary's (CA)
1307  Sir Issac Herron          =  +0.57      108  |   +0.14 1550 |   +0.43 1161 |   +2.71 1347 |  Temple
1308  Caden Bell                =  +0.57      300  |   +1.09  701 |   -0.52 2204 |   -2.22 1807 |  UTRGV
1309  Ty-Laur Johnson           =  +0.57      266  |   -0.88 2526 |   +1.45  392 |   +0.59 1554 |  Tennessee St.
1310  Fedor Zugic               =  +0.56      310  |   -0.49 2191 |   +1.05  637 |   +4.53 1197 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jackson Holcombe          =  +0.56      358  |   -0.19 1913 |   +0.75  859 |   +2.92 1328 |  Utah
1312  Taj Au-Duke               =  +0.56      380  |   -0.15 1867 |   +0.71  906 |   +7.77  907 |  St. Bonaventure
1313  BJ Ward                   =  +0.56      402  |   +0.34 1336 |   +0.22 1407 |   +2.33 1386 |  ETSU
1314  Nate Malosa               =  +0.56      284  |   -1.18 2765 |   +1.74  224 |  -12.31 2696 |  Milwaukee
1315  Emmanuel Innocenti        =  +0.55      220  |   +0.35 1330 |   +0.20 1429 |   +8.63  825 |  Arizona St.
1316  Anquan Boldin Jr.         =  +0.55      247  |   +0.54 1146 |   +0.01 1651 |   -7.31 2265 |  Stonehill
1317  Alliou Fall               =  +0.55      198  |   -0.47 2178 |   +1.02  657 |   +0.81 1533 |  Iona
1318  Tylis Jordan              =  +0.55      422  |   +1.68  386 |   -1.13 2756 |   +5.20 1138 |  Georgia Tech
1319  Jasraj Gill               =  +0.55      331  |   +0.53 1154 |   +0.02 1636 |   -3.64 1929 |  Lafayette
1320  Maximo Adams              =  +0.55      323  |   -1.19 2770 |   +1.74  223 |   +4.58 1187 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  IJ Ezuma                  =  +0.55      104  |   -0.58 2265 |   +1.13  585 |   -6.13 2154 |  Bethune-Cookman
1322  Kam Burton                =  +0.54      281  |   +1.51  467 |   -0.97 2623 |   -2.84 1858 |  La Salle
1323  Kamden McGilveary         =  +0.54      181  |   +0.50 1180 |   +0.05 1614 |   -5.66 2120 |  Ball St.
1324  Zander Carter             =  +0.54      314  |   +1.05  734 |   -0.50 2185 |   +5.48 1111 |  Liberty
1325  Isaac Celiscar            =  +0.54      258  |   -0.04 1738 |   +0.58 1021 |   +9.87  721 |  Baylor
1326  Christian Martin          =  +0.54      128  |   -0.35 2061 |   +0.88  760 |   +4.12 1231 |  Massachusetts
1327  Evan Stinson              =  +0.54      201  |   -0.83 2479 |   +1.36  431 |   +5.00 1148 |  Stanford
1328  Jed Miller                =  +0.54      246  |   +0.62 1079 |   -0.09 1753 |   +0.90 1521 |  Montana St.
1329  Alton Hamilton IV         =  +0.54      302  |   +0.08 1605 |   +0.46 1141 |   -7.21 2256 |  Eastern Wash.
1330  Justin Houser             =  +0.53      226  |   -0.11 1835 |   +0.64  955 |   +0.60 1552 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Bryce Heard               =  +0.53      269  |   -0.09 1799 |   +0.61  983 |   +8.96  794 |  Wichita St.
1332  Joshua Obiora             =  +0.53      340  |   +1.03  744 |   -0.51 2188 |   -1.34 1709 |  Delaware St.
1333  Jabez Jenkins             =  +0.52      288  |   -0.79 2450 |   +1.31  465 |   +2.78 1339 |  Belmont
1334  Jaden Alexander           =  +0.52      367  |   +0.71 1003 |   -0.19 1857 |   +2.83 1335 |  CSU Bakersfield
1335  Marcus Jackson            =  +0.52      181  |   -0.19 1907 |   +0.71  905 |   -6.39 2185 |  Mercyhurst
1336  Gabe Weis                 =  +0.52      150  |   +0.31 1373 |   +0.21 1416 |   +2.76 1343 |  Western Ky.
1337  Will Occomy               =  +0.51       99  |   -1.22 2787 |   +1.73  232 |   -3.43 1906 |  Robert Morris
1338  Myles Walker              =  +0.51      131  |   -0.20 1925 |   +0.71  900 |   +6.41 1010 |  Nevada
1339  Jorke Aav                 =  +0.51      230  |   +0.13 1556 |   +0.38 1212 |   +0.37 1576 |  Longwood
1340  Jaxson Terry              =  +0.51      140  |   +0.61 1087 |   -0.10 1768 |   +5.72 1082 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Adante’ Holiman           =  +0.51      327  |   +1.98  269 |   -1.47 2964 |   +5.26 1131 |  Old Dominion
1342  Sage Mateo                =  +0.51      112  |   +0.25 1434 |   +0.26 1373 |   +2.52 1369 |  Cornell
1343  Josh Goodwin              =  +0.51      132  |   +0.24 1449 |   +0.27 1347 |   -0.56 1653 |  Northeastern
1344  Samson Reilly             =  +0.51      300  |   +2.19  200 |   -1.68 3061 |   -4.06 1972 |  Sacred Heart
1345  Uriah Tenette             =  +0.51      394  |   -0.04 1747 |   +0.55 1046 |   +6.00 1058 |  New Mexico
1346  Jayden Johnson            =  +0.51      100  |   +1.26  597 |   -0.75 2435 |   +1.68 1447 |  Bowling Green
1347  Dusan Makitan             =  +0.51      365  |   +1.48  489 |   -0.97 2624 |   +5.84 1073 |  Ohio
1348  David Torresani           =  +0.50      124  |   -1.14 2733 |   +1.64  279 |  +12.58  527 |  San Diego St.
1349  Tyler Harris              =  +0.50      191  |   -0.18 1899 |   +0.68  926 |   +2.10 1403 |  UNLV
1350  Makhan Diouf              =  +0.50      161  |   -0.18 1893 |   +0.68  930 |   -2.23 1808 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Jacob Bascom              =  +0.50      173  |   -0.97 2597 |   +1.47  374 |   -5.54 2105 |  Central Mich.
1352  Rahmir Barno              =  +0.50      171  |   +1.32  568 |   -0.82 2503 |   -1.99 1783 |  UC San Diego
1353  Harrison Beauchamp        =  +0.49      100  |   +0.69 1014 |   -0.21 1873 |   -5.49 2097 |  Central Ark.
1354  Jaylen Thompson           =  +0.49      247  |   -0.48 2189 |   +0.97  707 |   +3.56 1272 |  Pacific
1355  Tre Powell                =  +0.48      166  |   +1.32  570 |   -0.84 2516 |  -12.14 2688 |  Alabama St.
1356  Josiah Shackelford        =  +0.48      320  |   +1.57  442 |   -1.09 2730 |   +1.48 1463 |  Bowling Green
1357  Nino Carter-Smith         =  +0.48      156  |   +0.20 1488 |   +0.28 1339 |   +1.57 1453 |  NIU
1358  Antoine Hurns             =  +0.48      191  |   +0.38 1312 |   +0.10 1554 |   +1.50 1461 |  N.C. A&T
1359  Julen Iturbe              =  +0.48      341  |   +0.02 1666 |   +0.46 1138 |   -0.10 1611 |  American
1360  James Brown               =  +0.48      366  |   -0.11 1824 |   +0.58 1017 |   +1.33 1472 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Xander Pintelon           =  +0.48      206  |   -0.03 1720 |   +0.50 1095 |   +9.75  730 |  Wake Forest
1362  Manie Joses               =  +0.48      163  |   -0.84 2493 |   +1.32  461 |   +4.95 1158 |  Hawaii
1363  Deywilk Tavarez           =  +0.47      138  |   +1.08  712 |   -0.60 2285 |   -4.34 1994 |  Hofstra
1364  Alonzo Clawson-Smith      =  +0.47      236  |   +0.72  994 |   -0.25 1916 |   -7.54 2294 |  Southeast Mo. St.
1365  Quintero Barnett          =  +0.47      342  |   -0.13 1854 |   +0.60 1002 |   -0.96 1680 |  Middle Tenn.
1366  Luke Isaak                =  +0.46      109  |   -0.03 1731 |   +0.50 1098 |   +6.18 1036 |  UC Irvine
1367  Kanaan Carlyle            =  +0.46      406  |   +0.69 1018 |   -0.23 1895 |   -1.55 1737 |  Fla. Atlantic
1368  Jay Rodgers               =  +0.46      108  |   +0.13 1561 |   +0.33 1271 |   +7.22  955 |  Penn St.
1369  Kevon Vanderhorst         =  +0.46      449  |   -0.67 2347 |   +1.13  576 |   -0.63 1657 |  Iona
1370  Axton Perry               =  +0.46      178  |   +0.69 1019 |   -0.23 1897 |   -5.22 2071 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Jeff Nwankwo              =  +0.46      315  |   -0.24 1962 |   +0.70  915 |   -3.41 1904 |  Youngstown St.
1372  Will McClendon            =  +0.46      296  |   +1.22  620 |   -0.76 2453 |   +6.55  998 |  Pepperdine
1373  Orlando Lovejoy           =  +0.46      299  |   +0.01 1679 |   +0.45 1148 |   -1.41 1714 |  Green Bay
1374  Dallas Hobbs              =  +0.46      238  |   -0.10 1816 |   +0.56 1043 |   +1.00 1507 |  Rice
1375  Noah Feddersen            =  +0.46      307  |   -0.75 2411 |   +1.21  522 |   +5.36 1122 |  Colorado
1376  Charles Johnston          =  +0.45      331  |   +1.61  420 |   -1.16 2773 |   +6.05 1053 |  Furman
1377  Tyler King                =  +0.45      199  |   -1.53 2964 |   +1.98  160 |   +0.63 1545 |  SIUE
1378  Izan Almansa              =  +0.45      238  |   -0.81 2466 |   +1.26  490 |   +3.88 1252 |  Gonzaga
1379  Dontae Russo-Nance        =  +0.45      213  |   -0.67 2344 |   +1.12  598 |   +8.70  814 |  Pepperdine
1380  Xavier Booker             =  +0.44      209  |   +0.17 1508 |   +0.27 1353 |  +13.51  471 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Vice Zanki                =  +0.44      109  |   +0.45 1233 |   -0.01 1674 |   -1.57 1741 |  La Salle
1382  Leo Ricketts              =  +0.44      301  |   -0.30 2020 |   +0.74  875 |   -8.49 2386 |  Loyola Maryland
1383  Jordan Marsh              =  +0.44      215  |   +0.09 1595 |   +0.35 1253 |   +2.13 1398 |  Temple
1384  Ryan Agarwal              =  +0.44      270  |   -0.16 1883 |   +0.60  998 |   +4.31 1213 |  Loyola Chicago
1385  Youssouf Singare          =  +0.44      239  |   -2.06 3158 |   +2.50   65 |  -12.77 2730 |  Wagner
1386  Gavin Gores               =  +0.43      262  |   -0.37 2095 |   +0.81  824 |   +8.63  826 |  Wyoming
1387  Sam Wright                =  +0.43      308  |   +0.72  995 |   -0.29 1952 |   -1.81 1757 |  Colgate
1388  Jabri Fitzpatrick         =  +0.43      282  |   +0.11 1578 |   +0.33 1277 |   +2.12 1400 |  Eastern Mich.
1389  Julius Thedford           =  +0.43      210  |   +0.34 1347 |   +0.09 1562 |   +3.92 1248 |  Memphis
1390  Paulius Narvilas          =  +0.43      275  |   +0.76  960 |   -0.34 2004 |   -0.43 1642 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  James Morrow              =  +0.43      213  |   -0.01 1704 |   +0.44 1159 |  -11.09 2611 |  Jacksonville
1392  Owen Larson               =  +0.42      413  |   -0.19 1911 |   +0.61  982 |   +1.61 1451 |  Drake
1393  Dwayne Aristode           =  +0.42      210  |   +1.16  655 |   -0.74 2416 |   +5.68 1088 |  Oregon
1394  Jacob Meyer               =  +0.42      465  |   +0.11 1573 |   +0.31 1299 |   +0.99 1508 |  Georgia St.
1395  Danny Carbuccia           =  +0.42      319  |   -1.18 2764 |   +1.59  309 |   +2.70 1348 |  Massachusetts
1396  Dallas Gardner            =  +0.41      460  |   +0.41 1283 |   +0.01 1649 |   -1.96 1780 |  Ga. Southern
1397  Nick Petronio             =  +0.41      354  |   +0.77  955 |   -0.35 2021 |   +2.13 1397 |  Delaware
1398  Brandon Fussell           =  +0.41      164  |   +0.15 1542 |   +0.27 1351 |   +0.60 1550 |  Samford
1399  Ashton Reynolds           =  +0.41      193  |   -0.30 2019 |   +0.71  899 |   -7.87 2334 |  Central Conn. St.
1400  Xavier Amos               =  +0.41      159  |   -0.28 1992 |   +0.69  924 |   +6.04 1055 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Je'Shawn Stevenson        =  +0.41      406  |   +0.48 1195 |   -0.07 1739 |   +1.84 1436 |  North Texas
1402  Ognjen Stankovic          =  +0.41      308  |   +0.04 1643 |   +0.37 1220 |   -2.74 1847 |  Manhattan
1403  Dominykas Daubaris        =  +0.41      165  |   +1.40  516 |   -0.99 2643 |  +10.59  662 |  California
1404  Chris Johnson             =  +0.41      354  |   +1.08  708 |   -0.67 2364 |  +11.77  573 |  Oregon St.
1405  Peyton Marshall           =  +0.41      147  |   +0.42 1270 |   -0.01 1675 |   +9.35  762 |  Charlotte
1406  Uzziah Buntyn             =  +0.40      232  |   +0.27 1418 |   +0.14 1502 |   +2.11 1401 |  NIU
1407  Kobe McDowell-White       =  +0.40      380  |   +0.94  821 |   -0.54 2219 |   +2.97 1322 |  Chattanooga
1408  Abdullah Ahmed            =  +0.40      197  |   -1.51 2955 |   +1.91  170 |   +0.98 1510 |  Massachusetts
1409  Frederik Erichsen         =  +0.40      247  |   -0.50 2202 |   +0.90  751 |   -3.72 1942 |  Radford
1410  Jamari Phillips           =  +0.40      336  |   -0.66 2336 |   +1.06  631 |   -3.22 1880 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Max Majerle               =  +0.39      163  |   +1.31  575 |   -0.92 2584 |   -9.88 2516 |  Northern Ariz.
1412  Papa Amadou Kante         =  +0.39      233  |   +0.74  981 |   -0.35 2018 |   -4.33 1993 |  Little Rock
1413  Josiah Moore              =  +0.39      337  |   -0.23 1951 |   +0.62  980 |   +2.02 1415 |  Tulane
1414  Boogie Fland              =  +0.39      122  |   +0.06 1617 |   +0.33 1276 |   +3.90 1250 |  Florida
1415  Chad Cook                 =  +0.39      153  |   -1.34 2852 |   +1.73  236 |   +4.18 1225 |  Richmond
1416  Marqui Worthy             =  +0.39      305  |   +1.46  493 |   -1.07 2712 |   +3.93 1245 |  San Diego
1417  Marvin Christie III       =  +0.39      121  |   +0.27 1415 |   +0.11 1535 |   -1.46 1721 |  Jacksonville St.
1418  Kayvaun Mulready          =  +0.38      464  |   +1.41  512 |   -1.03 2677 |   +6.64  988 |  Georgetown
1419  Kordrick Turner           =  +0.38      230  |   -0.43 2139 |   +0.81  821 |   -2.57 1836 |  Northwestern St.
1420  Tony Williams             =  +0.38      320  |   +0.09 1593 |   +0.29 1327 |   +2.01 1417 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Martin Giant              =  +0.38      148  |   +0.90  851 |   -0.53 2205 |   -5.05 2057 |  UNC Greensboro
1422  Luke Winkel               =  +0.37      317  |   +0.13 1559 |   +0.24 1386 |   -4.06 1973 |  North Dakota
1423  Hank Alvey                =  +0.37      315  |   -0.05 1758 |   +0.42 1174 |   -2.78 1850 |  Lehigh
1424  Jarne Elouna Eyenga       =  +0.37      157  |   +1.57  446 |   -1.20 2808 |   +0.90 1522 |  Rice
1425  Novak Manojlovic          =  +0.36      134  |   -0.54 2231 |   +0.90  756 |   -3.58 1922 |  Manhattan
1426  Cooper Schwieger          =  +0.36      192  |   -0.28 1995 |   +0.64  959 |  +10.85  638 |  Florida St.
1427  Shane Blakeney            =  +0.36      140  |   +0.21 1475 |   +0.15 1485 |  +10.76  646 |  South Carolina
1428  Angelo Brizzi             =  +0.35      146  |   +0.68 1029 |   -0.33 1995 |   +6.36 1019 |  North Carolina
1429  Jeremy Foumena            =  +0.35      178  |   +0.88  867 |   -0.53 2207 |   +0.51 1562 |  UNLV
1430  Jaylen Alexander          =  +0.35      263  |   -1.09 2690 |   +1.44  395 |   +0.56 1557 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Will Shaver               =  +0.35      265  |   -0.13 1855 |   +0.48 1120 |   -0.92 1673 |  Samford
1432  Jovan Jester Jr.          =  +0.34      280  |   +0.43 1260 |   -0.09 1757 |   +2.80 1337 |  UC Irvine
1433  Damarien Yates            =  +0.34      150  |   -0.69 2355 |   +1.03  650 |   -5.28 2075 |  North Ala.
1434  Yaroslav Nikonov          =  +0.34      335  |   +0.71 1005 |   -0.37 2056 |   -2.33 1821 |  Portland St.
1435  Ashley Sims, II           =  +0.33      351  |   -0.77 2434 |   +1.10  610 |   -9.81 2509 |  Southeastern La.
1436  Tahlan Pettway            =  +0.33      368  |   +1.14  672 |   -0.81 2489 |   +7.03  960 |  UNCW
1437  Matai Baptiste            =  +0.33      206  |   +1.18  646 |   -0.85 2531 |   +4.28 1215 |  Boston U.
1438  Jackson Williams          =  +0.33      140  |   -0.12 1838 |   +0.44 1154 |  +10.80  642 |  Duquesne
1439  Dominykas Pleta           =  +0.33      192  |   -0.27 1988 |   +0.60 1003 |  +12.32  541 |  Iowa St.
1440  Kamari Jones              =  +0.33      144  |   -0.03 1735 |   +0.36 1237 |  -10.06 2530 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Romari Robinson           =  +0.33      130  |   +0.29 1399 |   +0.04 1620 |   -4.92 2040 |  Sacramento St.
1442  Josiah Sanders            =  +0.32      351  |   +0.95  806 |   -0.63 2318 |   +6.25 1032 |  Colorado
1443  Ne'quan Brown             =  +0.32      255  |   +1.38  535 |   -1.06 2703 |   -1.02 1687 |  Green Bay
1444  Jaden Daughtry            =  +0.32      279  |   +0.77  946 |   -0.46 2144 |   +5.30 1129 |  Stony Brook
1445  Jules Isebaert            =  +0.32      108  |   -0.58 2269 |   +0.90  754 |   -3.70 1937 |  UNI
1446  DeMarco Johnson           =  +0.32      106  |   +0.12 1566 |   +0.19 1440 |   +5.79 1076 |  Marshall
1447  Chuck Love III            =  +0.32      191  |   +0.04 1641 |   +0.28 1343 |   -5.19 2069 |  Austin Peay
1448  Rashund Washington Jr     =  +0.31      333  |   +0.34 1339 |   -0.03 1695 |   +6.50 1003 |  UIC
1449  Caleb Steger              =  +0.31      117  |   +0.64 1067 |   -0.33 1999 |  +11.28  603 |  Texas St.
1450  Elhadji Diallo            =  +0.31      156  |   -1.43 2919 |   +1.74  226 |   -0.64 1659 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Adam Harakow              =  +0.31      258  |   -0.17 1885 |   +0.47 1122 |   +3.43 1287 |  Western Mich.
1452  Billy Smith               =  +0.30      307  |   +1.12  687 |   -0.81 2490 |   +0.84 1528 |  IU Indy
1453  Camden Heide              =  +0.30      313  |   +1.06  722 |   -0.76 2446 |   +8.82  809 |  South Carolina
1454  Isaac Davis               =  +0.30      237  |   +0.29 1398 |   +0.01 1653 |   -0.16 1617 |  Utah Valley
1455  Brendan Coyle             =  +0.30      429  |   +0.25 1436 |   +0.04 1615 |   +3.69 1264 |  Siena
1456  Stevie Elam               =  +0.30      290  |   +0.34 1346 |   -0.04 1711 |   +4.38 1208 |  Miami (OH)
1457  Filip Borovicanin         =  +0.29      387  |   -0.31 2026 |   +0.60  996 |   +6.92  969 |  Xavier
1458  Luke Skaljac              =  +0.29      308  |   +1.01  763 |   -0.72 2395 |   +4.61 1185 |  Miami (OH)
1459  Ylan Esso Essis           =  +0.29      293  |   -0.02 1714 |   +0.31 1297 |   +4.38 1206 |  UC Davis
1460  Rickey Ballard            =  +0.29      392  |   +0.29 1394 |   -0.00 1666 |   -2.20 1804 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Christopher Kirkpatrick   =  +0.29      319  |   +0.75  976 |   -0.45 2140 |   +0.39 1574 |  Princeton
1462  Caleb Smith               =  +0.29      131  |   -0.08 1791 |   +0.37 1224 |   +2.48 1372 |  CSUN
1463  Sebastian Mack            =  +0.29      302  |   +0.41 1280 |   -0.12 1786 |   -0.28 1628 |  UNLV
1464  Connor Dubsky             =  +0.29      265  |   +1.43  507 |   -1.14 2761 |   -5.28 2077 |  UNC Asheville
1465  Amir Taylor               =  +0.29      250  |   +0.17 1509 |   +0.12 1531 |   +3.67 1267 |  Kennesaw St.
1466  Lazar Milosevic           =  +0.29      267  |   +1.82  328 |   -1.54 2991 |   -0.56 1652 |  Longwood
1467  Cameron Hiatt             =  +0.29      253  |   +0.79  933 |   -0.50 2178 |   -1.13 1695 |  Dartmouth
1468  Jayden Pretty             =  +0.29      111  |   -0.00 1686 |   +0.29 1333 |   +0.76 1536 |  South Carolina St.
1469  Terrance Ford Jr.         =  +0.29      134  |   -0.42 2133 |   +0.70  914 |   +0.32 1580 |  UNLV
1470  Bradyn Hubbard            =  +0.29      264  |   +1.25  609 |   -0.96 2619 |   -5.41 2093 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Christian Doerr           =  +0.28      246  |   -0.58 2264 |   +0.86  776 |   +4.22 1220 |  Towson
1472  Bradley Floyd             =  +0.28      259  |   -0.74 2404 |   +1.02  656 |   -3.25 1883 |  Austin Peay
1473  Jaen Chatman              =  +0.28       99  |   +0.44 1252 |   -0.16 1820 |  +10.49  670 |  Rhode Island
1474  Treyson Anderson          =  +0.28      238  |   +0.02 1662 |   +0.26 1366 |   +5.31 1128 |  Butler
1475  Preston Turner            =  +0.27      139  |   -1.12 2720 |   +1.39  416 |   -1.49 1725 |  UTSA
1476  Aleksa Dimitrijevic       =  +0.27      113  |   +0.17 1520 |   +0.10 1553 |   +8.54  833 |  Tulsa
1477  Julius Halaifonua         =  +0.26      280  |   +0.69 1017 |   -0.43 2116 |  +11.13  617 |  Oklahoma St.
1478  Eli Wilborn               =  +0.26      194  |   -1.40 2901 |   +1.66  263 |   -1.87 1764 |  Merrimack
1479  Jack Browder              =  +0.26      232  |   +1.02  752 |   -0.76 2449 |   -3.73 1943 |  Campbell
1480  Matt Dann                 =  +0.26      138  |   -0.19 1906 |   +0.44 1152 |   -3.10 1875 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Benicio Leons             =  +0.26      235  |   +0.05 1632 |   +0.21 1427 |   -7.15 2247 |  Stonehill
1482  MAJOR.FREEMAN             =  +0.26      136  |   -0.58 2263 |   +0.83  802 |  -13.25 2761 |  Texas Southern
1483  Terry McMorris            =  +0.25      237  |   -0.68 2350 |   +0.93  723 |   +2.03 1413 |  San Diego
1484  Jayden Ndjigue            =  +0.25      132  |   -0.62 2300 |   +0.87  770 |   -0.96 1679 |  Massachusetts
1485  Iliam Fevry               =  +0.25      218  |   +0.93  829 |   -0.68 2370 |   +0.98 1512 |  South Dakota
1486  Davian Williams           =  +0.25      226  |   +0.01 1674 |   +0.24 1382 |  -18.07 3012 |  Prairie View
1487  Lenny Anigbata            =  +0.25      321  |   +0.44 1246 |   -0.19 1859 |   +2.38 1383 |  Chattanooga
1488  Makhi Leach               =  +0.25      333  |   +1.54  458 |   -1.29 2863 |   +1.20 1482 |  Bowling Green
1489  DJ Sandi                  =  +0.25      150  |   -0.79 2453 |   +1.04  645 |   -1.36 1710 |  American
1490  Jelani Hamilton           =  +0.24      298  |   +1.17  648 |   -0.93 2592 |   -2.28 1816 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Kaden Tate                =  +0.24      173  |   -1.48 2941 |   +1.72  242 |   -6.20 2166 |  North Dakota St.
1492  Jaeden Roberts            =  +0.24      247  |   +0.41 1278 |   -0.17 1832 |   -6.28 2176 |  Western Caro.
1493  Dennis Parker, Jr.        =  +0.24      124  |   +0.78  940 |   -0.54 2218 |   +7.85  900 |  Kansas
1494  Victor Valdes             =  +0.24      333  |   -0.01 1694 |   +0.25 1380 |   +2.00 1418 |  Georgia Tech
1495  Erich Harding             =  +0.24      181  |   -1.62 3002 |   +1.85  187 |   +2.69 1351 |  Marshall
1496  Jason Fontenet II         =  +0.23      331  |   +0.23 1456 |   +0.00 1661 |   +9.05  785 |  Rhode Island
1497  Landon Clark              =  +0.23      294  |   +0.17 1514 |   +0.06 1591 |   -0.22 1622 |  Princeton
1498  Mason Jones               =  +0.23      284  |   -1.52 2959 |   +1.75  220 |   -5.96 2141 |  Ball St.
1499  Bryce Cofield             =  +0.23      315  |   -0.38 2101 |   +0.61  986 |   +2.18 1394 |  CSU Bakersfield
1500  Nathan Kirk               =  +0.23      214  |   +0.64 1063 |   -0.41 2100 |   -0.38 1637 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Trey Harris III           =  +0.23      190  |   +0.24 1446 |   -0.01 1679 |   -1.90 1769 |  Tarleton St.
1502  Oskar Stumer              =  +0.23      339  |   +0.68 1034 |   -0.45 2128 |   -3.68 1936 |  Denver
1503  Jhett Carter              =  +0.23      243  |   +0.73  985 |   -0.50 2183 |   -1.86 1763 |  Wofford
1504  BRAXTON.STACKER           =  +0.23      113  |   +0.07 1612 |   +0.16 1480 |   -9.15 2443 |  UNC Greensboro
1505  Pace Prosser              =  +0.23      538  |   +1.26  601 |   -1.03 2680 |   +3.47 1286 |  Siena
1506  Kaseem Watson             =  +0.23      330  |   -0.00 1690 |   +0.23 1397 |   +0.58 1555 |  East Carolina
1507  Dylan Bordon              =  +0.23      449  |   -0.79 2451 |   +1.01  664 |   +1.16 1484 |  San Francisco
1508  Issac Williamson          =  +0.23      222  |   -1.33 2848 |   +1.56  335 |   -0.36 1632 |  UNLV
1509  Zach Clemence             =  +0.22      234  |   +0.08 1601 |   +0.14 1492 |   +9.48  751 |  Texas A&M
1510  Kyrone Alexander          =  +0.22      404  |   +0.01 1668 |   +0.21 1414 |   +3.72 1260 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Luca Ace-Nasteski         =  +0.22      159  |   -0.62 2305 |   +0.85  788 |   -7.54 2295 |  Harvard
1512  Owen Verna                =  +0.22       99  |   -0.04 1737 |   +0.26 1369 |   +9.68  737 |  Saint Joseph's
1513  Tianhao (Howie) Wu        =  +0.22      136  |   -0.19 1919 |   +0.42 1179 |  -17.45 2985 |  Mississippi Val.
1514  Ben Shtolzberg            =  +0.22      188  |   +0.37 1319 |   -0.14 1809 |  +14.62  413 |  Murray St.
1515  Tiernan Stynes            =  +0.22      277  |   +1.39  525 |   -1.17 2784 |   +2.66 1353 |  Cal St. Fullerton
1516  Jalen Vazquez             =  +0.22      274  |   +0.75  972 |   -0.53 2213 |   -1.92 1773 |  Lehigh
1517  Timoty van der Knaap      =  +0.22      219  |   -0.92 2565 |   +1.14  570 |   -2.80 1853 |  Bradley
1518  Josh Ward                 =  +0.22      344  |   +0.57 1124 |   -0.36 2030 |   +1.48 1464 |  Cal St. Fullerton
1519  Antonio Dorn              =  +0.22      116  |   +0.40 1293 |   -0.18 1849 |   +8.84  808 |  Wake Forest
1520  Julian Greer              =  +0.21      113  |   -0.04 1748 |   +0.26 1371 |  -19.32 3052 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  K.J. Windham              =  +0.21      292  |   +0.20 1487 |   +0.02 1641 |   +5.99 1060 |  James Madison
1522  Jazz Gardner              =  +0.21      153  |   -0.95 2576 |   +1.16  557 |   +6.33 1025 |  Saint Mary's (CA)
1523  Eric Parnell              =  +0.21      123  |   +0.68 1027 |   -0.47 2152 |   +3.37 1293 |  Georgia St.
1524  Isaiah Abraham            =  +0.21      303  |   +0.08 1604 |   +0.13 1513 |   +1.93 1427 |  Kansas St.
1525  Christian Alston          =  +0.21      185  |   +1.21  630 |   -1.00 2658 |   +0.75 1539 |  Tennessee St.
1526  Eren Banks                =  +0.21      179  |   +0.36 1326 |   -0.15 1817 |   +0.00 1606 |  App State
1527  Jackson Hicke             =  +0.20      406  |   -0.28 1993 |   +0.48 1118 |   -0.37 1633 |  Princeton
1528  Emmanuel Stephen          =  +0.20      118  |   +0.76  964 |   -0.56 2240 |   +1.86 1433 |  CSUN
1529  Noah Lewis                =  +0.20      195  |   +0.14 1548 |   +0.05 1602 |   +6.69  984 |  Wright St.
1530  Elias Obenyah             =  +0.20      169  |   -0.41 2131 |   +0.61  989 |   +5.44 1115 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Jasai Miles               =  +0.19      406  |   -0.51 2208 |   +0.70  916 |   +0.57 1556 |  LMU (CA)
1532  Curtis Williams Jr.       =  +0.19      299  |   -0.44 2151 |   +0.63  967 |  +10.16  693 |  High Point
1533  Oliver Junker             =  +0.19      136  |   +0.08 1599 |   +0.11 1545 |   -4.10 1977 |  North Dakota St.
1534  Isaiah Wilks              =  +0.19      179  |   -0.19 1917 |   +0.38 1211 |   -8.52 2390 |  Louisiana
1535  Josh Reed                 =  +0.18      359  |   +0.05 1629 |   +0.13 1512 |   +4.37 1209 |  Penn St.
1536  Bryce Quinet              =  +0.18      402  |   +0.67 1036 |   -0.49 2172 |   -0.15 1615 |  Evansville
1537  Javon Perry               =  +0.18      120  |   -0.24 1960 |   +0.42 1176 |   +9.35  761 |  Rhode Island
1538  Isaiah Mbeng              =  +0.18      228  |   -0.35 2070 |   +0.54 1060 |   -3.25 1885 |  Elon
1539  Elijah Garner             =  +0.18      201  |   +0.77  948 |   -0.59 2272 |   -9.35 2466 |  Idaho St.
1540  Andrew Hilman             =  +0.18      341  |   +0.01 1673 |   +0.17 1472 |   +0.61 1547 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Ricky Liburd              =  +0.18      241  |   +0.29 1397 |   -0.11 1781 |   +5.57 1101 |  Michigan
1542  Cameron Elwer             =  +0.17      290  |   +0.84  894 |   -0.67 2358 |   +6.49 1004 |  Furman
1543  Cal Liston                =  +0.17      118  |   +0.36 1321 |   -0.19 1858 |   -0.19 1618 |  VMI
1544  Dominic Pangonis          =  +0.17      185  |   +0.39 1300 |   -0.22 1885 |   +6.48 1005 |  Wright St.
1545  Reid Ducharme             =  +0.17      397  |   +1.23  616 |   -1.05 2702 |   +3.42 1288 |  Siena
1546  Federico Grani            =  +0.17      128  |   -0.15 1872 |   +0.32 1287 |   +8.49  837 |  New Mexico
1547  Ethan Taylor              =  +0.17      158  |   +0.82  912 |   -0.65 2341 |  +10.66  657 |  Michigan St.
1548  Jaden Tengan              =  +0.17      334  |   +1.62  415 |   -1.45 2955 |   -6.50 2194 |  Long Beach St.
1549  Jaiun Simon               =  +0.16      142  |   -0.11 1834 |   +0.28 1340 |   +7.10  959 |  Dayton
1550  Isaiah Malone             =  +0.16      161  |   +0.64 1069 |   -0.48 2159 |   +3.09 1311 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Ryan Blount               =  +0.16      279  |   -0.04 1743 |   +0.20 1431 |   +0.60 1549 |  Tulane
1552  Quentin Duncan            =  +0.16      196  |   -0.59 2277 |   +0.75  866 |   -6.92 2228 |  NJIT
1553  Daniel Ogunyemi           =  +0.16      268  |   +0.41 1281 |   -0.25 1912 |   -5.15 2065 |  Yale
1554  Chandler Jackson          =  +0.16      318  |   +1.02  751 |   -0.86 2541 |  -11.82 2667 |  Milwaukee
1555  Wyatt DeGraaf             =  +0.16      114  |   +0.05 1630 |   +0.11 1540 |   +0.66 1543 |  Brown
1556  Dean Shepherd             =  +0.16      149  |   -0.06 1773 |   +0.22 1404 |   +0.83 1531 |  Delaware St.
1557  Isaiah Watts              =  +0.16      260  |   -0.11 1829 |   +0.27 1350 |   -3.65 1931 |  UTSA
1558  Heri Bukinga              =  +0.16      126  |   -1.16 2748 |   +1.32  456 |   -7.98 2347 |  Omaha
1559  Martin Minarovjech        =  +0.15      103  |   -0.22 1950 |   +0.38 1215 |   +2.86 1332 |  Lamar University
1560  BB.WASHINGTON             =  +0.15      193  |   +0.01 1669 |   +0.14 1494 |   +2.92 1327 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Jason Asemota             =  +0.15      110  |   -0.15 1869 |   +0.30 1312 |   +6.80  974 |  UCF
1562  Dayton Forsythe           =  +0.15      177  |   +0.51 1167 |   -0.36 2036 |   +7.64  920 |  Oklahoma
1563  Tayshawn Comer            =  +0.15      290  |   -0.98 2608 |   +1.13  578 |   +3.34 1296 |  Washington
1564  Marvin McGhee IV          =  +0.15      196  |   +0.72  998 |   -0.57 2252 |   +8.09  866 |  UC Santa Barbara
1565  Belal Sohaib              =  +0.15      100  |   -1.06 2664 |   +1.21  523 |   -1.93 1774 |  SIUE
1566  Josh Irving               =  +0.15      177  |   -0.71 2378 |   +0.86  777 |  +13.77  455 |  Texas A&M
1567  Evan Ashe                 =  +0.15      187  |   -0.12 1848 |   +0.27 1349 |   -3.18 1879 |  Binghamton
1568  Darius Washington III     =  +0.14      323  |   +0.31 1369 |   -0.17 1831 |   -3.31 1892 |  Coastal Carolina
1569  Elijah Parker             =  +0.14      198  |   +0.09 1596 |   +0.06 1598 |   -5.68 2123 |  Central Conn. St.
1570  Tyler Lundblade           =  +0.14      226  |   -0.59 2283 |   +0.73  885 |   +8.14  862 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Jasiah Jervis             =  +0.13      314  |   -0.55 2245 |   +0.69  921 |  +11.19  608 |  Michigan St.
1572  Douglas Langford          =  +0.13      222  |   +0.18 1500 |   -0.05 1716 |   +5.71 1083 |  Columbia
1573  Obinna Ekezie Jr.         =  +0.13      181  |   -0.16 1884 |   +0.30 1316 |   +4.77 1169 |  Louisville
1574  Zion Ibekwe               =  +0.13      104  |   +0.52 1163 |   -0.39 2076 |   -2.72 1845 |  Hampton
1575  Tyrin Jones               =  +0.13      357  |   +0.89  862 |   -0.76 2444 |   -1.22 1701 |  UNLV
1576  Brady MacAdams            =  +0.13      108  |   -0.49 2194 |   +0.62  979 |   -1.54 1735 |  Marist
1577  Abijah Franklin           =  +0.12      295  |   +0.75  971 |   -0.63 2314 |   +5.92 1063 |  Furman
1578  Bradey Henige             =  +0.12      290  |   +0.96  801 |   -0.83 2513 |   +0.06 1595 |  Fresno St.
1579  Drew Fuquay               =  +0.12      193  |   -1.05 2658 |   +1.17  547 |   -3.14 1878 |  Coastal Carolina
1580  Elijah Hulsewe            =  +0.12      111  |   +0.42 1268 |   -0.30 1963 |   +5.91 1065 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Josh Ahayere              =  +0.12      337  |   +0.40 1288 |   -0.28 1945 |   -3.06 1869 |  Colgate
1582  Diing Maiwen              =  +0.12      165  |   -0.56 2249 |   +0.68  931 |   -8.36 2374 |  FDU
1583  Bryson Wilson             =  +0.12      133  |   -0.40 2122 |   +0.52 1078 |   -4.81 2031 |  Saint Peter's
1584  TJ Power                  =  +0.12      438  |   +0.08 1607 |   +0.04 1619 |   +2.75 1345 |  Penn
1585  Sean Jones                =  +0.11      409  |   +0.29 1396 |   -0.18 1847 |   -1.45 1718 |  Toledo
1586  MJ Thomas                 =  +0.11      186  |   +0.27 1412 |   -0.16 1827 |   -0.10 1610 |  UNLV
1587  Tristan Thompson          =  +0.11      347  |   -0.63 2307 |   +0.74  878 |   -3.06 1870 |  Coastal Carolina
1588  Phat Phat Brooks          =  +0.11      345  |   +0.79  926 |   -0.68 2377 |   -8.07 2359 |  Central Mich.
1589  Justin Moore              =  +0.10      322  |   -0.11 1822 |   +0.21 1422 |   -6.76 2217 |  Hofstra
1590  Ayden Johnson             =  +0.10      353  |   +0.32 1359 |   -0.22 1891 |   -3.55 1919 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Isaiah Howard             =  +0.10      382  |   -0.00 1691 |   +0.10 1548 |   -4.10 1976 |  Grambling
1592  Luke Jack                 =  +0.10      164  |   -0.49 2196 |   +0.59 1009 |   -6.20 2165 |  Lipscomb
1593  Terron Garrett            =  +0.10      302  |   +0.39 1296 |   -0.29 1959 |   +4.69 1176 |  Valparaiso
1594  Elijah Saunders           =  +0.10      173  |   +0.78  943 |   -0.68 2368 |   +2.52 1368 |  Providence
1595  Evan Haywood              =  +0.10      365  |   +0.85  884 |   -0.75 2439 |   +4.97 1153 |  Pepperdine
1596  Ashton Simmons            =  +0.10      122  |   +0.77  949 |   -0.68 2367 |   +2.93 1325 |  SFA
1597  Grant Best                =  +0.10      385  |   -0.08 1795 |   +0.18 1457 |   +2.09 1404 |  Air Force
1598  Victory Onuetu            =  +0.10      125  |   -1.44 2925 |   +1.53  344 |   +4.92 1162 |  Wisconsin
1599  Darius Bivins             =  +0.09      360  |   +0.42 1264 |   -0.33 1994 |   +5.67 1090 |  Saint Mary's (CA)
1600  Drae Vasser               =  +0.09      186  |   +0.45 1238 |   -0.35 2023 |   -2.80 1852 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Abdou Toure               =  +0.09      169  |   +0.35 1328 |   -0.26 1923 |  +12.68  521 |  Arkansas
1602  Fynn Schott               =  +0.09      158  |   +1.00  767 |   -0.91 2577 |   +0.70 1541 |  Utah
1603  Tylon Chatman             =  +0.09      242  |   -0.92 2563 |   +1.01  668 |   -5.08 2060 |  UNC Asheville
1604  Chris Mubiru              =  +0.09      320  |   +1.31  577 |   -1.22 2820 |   +3.83 1254 |  Houston Christian
1605  Ose Okojie                =  +0.09      179  |   -0.53 2228 |   +0.62  981 |   +1.73 1443 |  Howard
1606  Cooper Noard              =  +0.09      363  |   +1.03  748 |   -0.94 2606 |   -1.51 1729 |  Samford
1607  Carlos Varela             =  +0.08      252  |   -1.31 2842 |   +1.39  414 |   -7.15 2248 |  UMBC
1608  Jacoby Hill               =  +0.08      280  |   -0.42 2134 |   +0.50 1097 |   +4.58 1189 |  Kennesaw St.
1609  Dillon Tingler            =  +0.08      206  |   -0.70 2362 |   +0.78  845 |   -2.13 1797 |  Drexel
1610  Lamar Washington          =  +0.08      120  |   -1.28 2823 |   +1.36  430 |   +2.05 1409 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Colt Langdon              =  +0.08      149  |   +0.28 1408 |   -0.20 1865 |   +3.24 1302 |  Marshall
1612  Mikehi Williams           =  +0.08      231  |   +0.54 1150 |   -0.46 2145 |   -0.06 1608 |  Cornell
1613  Owen Mackay               =  +0.08      358  |   -0.02 1719 |   +0.10 1550 |   -6.59 2203 |  Utah Tech
1614  Sammie Yeanay             =  +0.08      272  |   -0.28 1997 |   +0.36 1243 |   +9.77  728 |  California
1615  Ramel Bethea              =  +0.08       99  |   -0.61 2296 |   +0.69  925 |   -7.71 2316 |  The Citadel
1616  Austin Williford          =  +0.07      263  |   -1.04 2651 |   +1.12  599 |   +8.67  820 |  Saint Joseph's
1617  Aliou Maiga               =  +0.07      122  |   +0.26 1425 |   -0.19 1854 |   +7.48  932 |  Arkansas St.
1618  Rashawn Tibby             =  +0.07      105  |   -0.06 1766 |   +0.13 1520 |   -4.93 2042 |  Central Conn. St.
1619  Connor Teasley            =  +0.07      108  |   -0.15 1870 |   +0.22 1410 |  -12.50 2712 |  Bethune-Cookman
1620  Ruey Ruey                 =  +0.07      301  |   +0.43 1255 |   -0.37 2048 |   -1.94 1776 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Brandon Ivery             =  +0.06      124  |   -0.44 2152 |   +0.50 1093 |   -1.63 1745 |  N.C. A&T
1622  Colton Watson             =  +0.06      118  |   -0.75 2418 |   +0.82  816 |   -4.41 2004 |  Lehigh
1623  Max Garcia-Plata          =  +0.06      158  |   -0.07 1783 |   +0.13 1504 |  -12.17 2691 |  UIW
1624  Jake West                 =  +0.06      372  |   +0.82  913 |   -0.76 2441 |   -3.65 1932 |  Northwestern
1625  LaDricus Pittman          =  +0.06      339  |   +0.41 1272 |   -0.35 2025 |   -2.36 1824 |  Drexel
1626  Dalton Scantlebury        =  +0.06      152  |   +0.03 1652 |   +0.03 1629 |   +2.58 1362 |  Penn
1627  Alonzo Dodd               =  +0.06      310  |   +0.85  885 |   -0.79 2473 |   -7.93 2339 |  East Texas A&M
1628  Bryce Ruglass Dortch      =  +0.05      152  |   -0.14 1865 |   +0.19 1438 |   +8.32  845 |  Notre Dame
1629  Abou Magassa              =  +0.05      168  |   +0.85  887 |   -0.80 2475 |   -6.19 2163 |  UNC Asheville
1630  Izaiah Pasha              =  +0.05      241  |   -0.16 1877 |   +0.21 1423 |   +6.13 1041 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Jacob McFarland           =  +0.05      126  |   +0.03 1654 |   +0.02 1639 |   +2.91 1329 |  Pacific
1632  Nes Emeneke               =  +0.04      173  |   -0.24 1966 |   +0.29 1326 |   +1.98 1423 |  UC Irvine
1633  Taye Moore                =  +0.04      205  |   -0.71 2380 |   +0.75  860 |   -7.61 2302 |  Western Ill.
1634  Parker Friedrichsen       =  +0.04      171  |   +0.23 1454 |   -0.19 1862 |   +2.92 1326 |  Washington
1635  Tyler Behrend             =  +0.04      196  |   +0.16 1525 |   -0.12 1792 |   +8.50  835 |  Grand Canyon
1636  Michelangelo Oberti       =  +0.04      286  |   +1.33  559 |   -1.29 2866 |   +2.98 1320 |  Boston U.
1637  Adrame Diongue            =  +0.04      143  |   -1.05 2654 |   +1.08  620 |   -5.35 2086 |  New Mexico St.
1638  Trap Johnson              =  +0.04      293  |   -0.59 2278 |   +0.62  974 |   -1.55 1736 |  VMI
1639  Dwayne Pierce             =  +0.04      351  |   +0.47 1209 |   -0.43 2119 |   -5.15 2067 |  Grambling
1640  Spencer Ahrens            =  +0.04      410  |   +1.09  706 |   -1.05 2697 |   +5.51 1108 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Jeremy Lorenz             =  +0.03      384  |   +0.58 1115 |   -0.55 2229 |   +2.34 1385 |  St. Thomas (MN)
1642  Jordan Ellerbee           =  +0.03      230  |   -0.38 2099 |   +0.41 1191 |   +5.76 1077 |  Butler
1643  Michael Madueme           =  +0.03      174  |   -1.48 2940 |   +1.50  363 |   +4.17 1226 |  Columbia
1644  Danny Delgardo III        =  +0.02      322  |   +0.07 1610 |   -0.05 1718 |   -1.63 1744 |  N.C. A&T
1645  Parker Seithel            =  +0.02      171  |   +0.13 1562 |   -0.11 1778 |   -7.02 2237 |  Lindenwood
1646  Madison Durr              =  +0.02      314  |   -0.52 2218 |   +0.54 1058 |   -9.80 2508 |  Monmouth
1647  Mike Price                =  +0.02      317  |   +0.44 1248 |   -0.42 2107 |  -11.11 2612 |  Chicago St.
1648  Aidan Rice                =  +0.02      284  |   +0.23 1451 |   -0.22 1883 |   -5.53 2103 |  UC Riverside
1649  Dallas Washington         =  +0.02      208  |   -0.27 1989 |   +0.29 1325 |   -6.27 2174 |  UC Riverside
1650  Aiden Derkack             =  +0.01      397  |   -0.52 2226 |   +0.54 1055 |   +4.48 1202 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Trent Middleton Jr.       =  +0.01      216  |   -0.01 1705 |   +0.02 1637 |   -5.39 2092 |  Louisiana
1652  Lucas Lueth               =  +0.01      365  |   +0.50 1181 |   -0.49 2169 |   +2.23 1392 |  Penn
1653  Anthony Smith lll         =  +0.01      334  |   +2.53  126 |   -2.52 3237 |   -7.22 2258 |  Winthrop
1654  Carter Bjerke             =  +0.00      388  |   +0.33 1352 |   -0.32 1989 |   +2.82 1336 |  St. Thomas (MN)
1655  Kareem Thomas             =  +0.00      129  |   -1.50 2951 |   +1.50  366 |   +9.93  716 |  Seton Hall
1656  Isaac Dye                 =  +0.00      298  |   +1.23  617 |   -1.23 2823 |   -2.26 1812 |  Abilene Christian
1657  Eternity Eguagie          =  +0.00      257  |   +0.99  770 |   -0.99 2646 |   +2.41 1379 |  Rice
1658  Ty'Reek Coleman           =  -0.00      183  |   +0.07 1609 |   -0.08 1743 |  +10.69  655 |  Iowa
1659  RJ Greer                  =  -0.01      153  |   +0.77  954 |   -0.77 2460 |   -3.50 1915 |  UNC Greensboro
1660  Shaun Wysocki             =  -0.01      423  |   +0.83  904 |   -0.84 2515 |   -4.15 1981 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Alon Michaeli             =  -0.01      146  |   -0.54 2235 |   +0.53 1061 |   +5.70 1084 |  Saint Louis
1662  Ethan Simmon              =  -0.01      229  |   -1.03 2640 |   +1.02  658 |   +4.90 1164 |  Stony Brook
1663  McCaden Adams             =  -0.01      353  |   +0.98  782 |   -0.99 2633 |   -5.91 2140 |  Long Beach St.
1664  Evan Mahaffey             =  -0.01      271  |   -0.49 2195 |   +0.48 1113 |   +6.51 1001 |  Akron
1665  Christian Green           =  -0.01      233  |   -0.55 2239 |   +0.54 1059 |   +0.32 1579 |  SFA
1666  Lazerek Houston           =  -0.01      422  |   +0.83  906 |   -0.84 2521 |   -5.00 2053 |  Washington St.
1667  Kayden Allen              =  -0.01      167  |   +0.32 1353 |   -0.34 2008 |   +1.57 1454 |  Georgia Tech
1668  Justin Bolis              =  -0.01      276  |   +0.18 1503 |   -0.19 1863 |   -8.06 2358 |  Omaha
1669  JoJo Wallace              =  -0.02      219  |   +0.25 1444 |   -0.26 1925 |   -2.66 1841 |  Sacred Heart
1670  Paul Jones III            =  -0.02      272  |   -0.39 2110 |   +0.37 1221 |   +4.93 1161 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Ethan Croley              =  -0.02      292  |   +0.90  855 |   -0.92 2580 |   -3.70 1939 |  Jacksonville St.
1672  Zack Davidson             =  -0.02      234  |   +0.01 1677 |   -0.03 1693 |   +4.13 1229 |  Hawaii
1673  Kylan Howze               =  -0.02      246  |   -0.44 2149 |   +0.42 1180 |   +4.48 1201 |  Old Dominion
1674  Fabian Flores             =  -0.02      208  |   -1.04 2645 |   +1.01  666 |   +8.24  852 |  DePaul
1675  Tristan Hankins           =  -0.02      366  |   +0.53 1151 |   -0.55 2234 |   -3.86 1952 |  UT Arlington
1676  Alexander Leeth           =  -0.03      180  |   -0.59 2285 |   +0.57 1033 |   +0.97 1514 |  Rice
1677  Zsombor Maronka           =  -0.03      120  |   +0.99  771 |   -1.02 2672 |  +10.99  627 |  St. John's (NY)
1678  RJ Smith                  =  -0.03      235  |   -1.15 2741 |   +1.13  583 |   +8.03  876 |  UC Santa Barbara
1679  Aleix Sempere             =  -0.03      244  |   +0.25 1431 |   -0.28 1948 |   -8.87 2421 |  West Ga.
1680  Liam McChesney            =  -0.03      243  |   +0.66 1056 |   -0.69 2382 |   -3.46 1912 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  BJ Omot                   =  -0.03      180  |   -0.34 2058 |   +0.31 1302 |   -3.80 1947 |  CSUN
1682  Ryan Hunt                 =  -0.04      137  |   +0.35 1327 |   -0.39 2075 |  +10.24  683 |  TCU
1683  Gasper Skorjanc           =  -0.04      247  |   -1.68 3028 |   +1.65  272 |   -8.87 2422 |  East Texas A&M
1684  Courtland Muldrew         =  -0.04      114  |   -0.30 2018 |   +0.26 1360 |  +10.09  701 |  Georgia Tech
1685  Matt Mayock               =  -0.04      343  |   +0.76  965 |   -0.79 2471 |   -1.40 1711 |  American
1686  Ryan Zan                  =  -0.04      391  |   -0.19 1914 |   +0.15 1482 |   -2.15 1798 |  New Hampshire
1687  Bryson Cokley             =  -0.04      298  |   +1.00  765 |   -1.04 2686 |   -4.29 1991 |  Elon
1688  Jaren Curtis              =  -0.04      142  |   +0.65 1060 |   -0.69 2383 |  -10.55 2568 |  Wagner
1689  Jason Singleton           =  -0.04      261  |   -0.11 1830 |   +0.07 1585 |   -7.71 2314 |  Harvard
1690  Tan Yildizoglu            =  -0.04      303  |   -0.57 2262 |   +0.53 1063 |   +3.30 1298 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Luka Skoric               =  -0.04      171  |   -0.83 2483 |   +0.79  835 |   +7.70  911 |  San Diego St.
1692  Brycen Blaine             =  -0.04      390  |   -0.81 2469 |   +0.77  852 |   -0.41 1640 |  East Carolina
1693  David Thomas              =  -0.04      414  |   +0.78  944 |   -0.82 2498 |   +0.18 1587 |  Georgia St.
1694  Louis OKeefe              =  -0.04      171  |   -0.93 2568 |   +0.88  761 |   -0.26 1624 |  Princeton
1695  Cole Crissman             =  -0.04      105  |   -0.63 2309 |   +0.58 1015 |   -3.02 1867 |  Ga. Southern
1696  Landon Williams           =  -0.05      243  |   +0.54 1145 |   -0.59 2270 |   -1.75 1754 |  Dartmouth
1697  Linus Holmstrom           =  -0.05      281  |   +0.08 1598 |   -0.13 1798 |   -4.95 2045 |  Youngstown St.
1698  TK Lawson                 =  -0.05      114  |   -0.18 1900 |   +0.13 1505 |  -22.44 3134 |  Jackson St.
1699  Jase Butler               =  -0.05      445  |   +1.60  426 |   -1.65 3051 |   +0.98 1511 |  Colorado St.
1700  AJ Rodriguez              =  -0.05      191  |   -0.75 2417 |   +0.70  910 |  -14.22 2826 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Beckett Currie            =  -0.05      368  |   +0.37 1317 |   -0.42 2101 |   -4.89 2038 |  Lafayette
1702  Emondrek Erkins-Ford      =  -0.05      215  |   -0.16 1875 |   +0.11 1544 |   +1.22 1480 |  Western Ky.
1703  Oliver Kullamäe           =  -0.05      186  |   +0.18 1507 |   -0.23 1899 |   +4.69 1177 |  San Jose St.
1704  Ethan Lin                 =  -0.05      211  |   +1.23  613 |   -1.29 2862 |   +2.06 1407 |  Penn
1705  Frederik Jellum           =  -0.06      104  |   +0.76  961 |   -0.82 2495 |   +4.67 1179 |  Duquesne
1706  Jean Lafleur              =  -0.06      110  |   -0.42 2135 |   +0.36 1239 |  -17.80 3001 |  ULM
1707  Cole McCormick            =  -0.06      267  |   +1.40  520 |   -1.45 2956 |   -3.74 1945 |  Central Ark.
1708  Alex Atkinson             =  -0.06      165  |   -1.60 2999 |   +1.54  341 |   +2.16 1396 |  Towson
1709  Peyton Smith              =  -0.06      261  |   -0.35 2059 |   +0.29 1334 |   +0.47 1569 |  Fairfield
1710  Baboucarr Njie            =  -0.06      167  |   +0.11 1576 |   -0.17 1830 |   +1.11 1490 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Marcis Ponder             =  -0.06      277  |   +0.16 1523 |   -0.22 1893 |   +7.99  881 |  Florida St.
1712  Jackson Crawford          =  -0.06      378  |   +0.70 1008 |   -0.76 2448 |   -2.95 1863 |  Charleston So.
1713  Kaleb Popotte             =  -0.06      127  |   -1.17 2753 |   +1.11  605 |  -13.94 2803 |  Chicago St.
1714  Jacob Beccles             =  -0.06      265  |   -1.07 2668 |   +1.01  675 |   +1.52 1459 |  Cornell
1715  Justin McBride            =  -0.06      114  |   +0.42 1263 |   -0.48 2166 |   +5.55 1102 |  Kentucky
1716  Malik Ferguson            =  -0.06      221  |   -0.52 2223 |   +0.46 1139 |  -18.12 3014 |  Southern U.
1717  Felipe Minzer             =  -0.07      283  |   -1.26 2811 |   +1.20  534 |   -7.22 2257 |  Austin Peay
1718  Isaiah Williams           =  -0.07      162  |   +0.03 1653 |   -0.09 1765 |   +4.06 1236 |  Wright St.
1719  Kyle Waltz                =  -0.07      224  |   +0.03 1645 |   -0.10 1770 |   +3.68 1265 |  Miami (OH)
1720  Jacob Zhu                 =  -0.07      215  |   +0.49 1190 |   -0.55 2233 |   -6.15 2157 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Diego Garavaglia          =  -0.07      108  |   +0.86  877 |   -0.93 2594 |   +9.97  709 |  Rutgers
1722  Ayuba Bryant Jr.          =  -0.07      331  |   -0.68 2354 |   +0.61  985 |   -4.55 2015 |  North Florida
1723  Trevor Polite             =  -0.07      147  |   +1.77  346 |   -1.84 3114 |   -2.20 1802 |  NIU
1724  Chris Uwayo Jr            =  -0.07      175  |   -0.81 2465 |   +0.74  882 |   -1.14 1698 |  UTRGV
1725  Justin Johnson            =  -0.07      293  |   -0.90 2544 |   +0.83  804 |  -10.51 2563 |  LIU
1726  Mason Lee                 =  -0.07      304  |   +0.30 1386 |   -0.37 2055 |   -1.46 1719 |  North Florida
1727  Peyton White              =  -0.07      247  |   +0.22 1473 |   -0.29 1954 |   +6.48 1007 |  Nevada
1728  Cameron Jackson           =  -0.08      221  |   +0.46 1212 |   -0.54 2221 |   -4.35 1995 |  Radford
1729  Wei Lin                   =  -0.08      198  |   -0.26 1980 |   +0.18 1452 |   +5.06 1143 |  Oregon
1730  Krystian Lewis            =  -0.08      458  |   +0.20 1478 |   -0.29 1953 |   +1.25 1478 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Bryson Bahl               =  -0.08      101  |   -0.09 1813 |   +0.01 1646 |   +0.27 1582 |  Drake
1732  Lucas Toukam              =  -0.08      310  |   +0.27 1416 |   -0.35 2024 |  -10.96 2606 |  Northern Ariz.
1733  Eian Elmer                =  -0.08      235  |   -0.32 2041 |   +0.24 1387 |   +4.76 1170 |  Wisconsin
1734  Isak Homelius             =  -0.08      217  |   +0.53 1152 |   -0.61 2296 |   -7.70 2313 |  Eastern Wash.
1735  Blake Forrest             =  -0.09      293  |   -0.51 2215 |   +0.43 1166 |   -3.63 1927 |  Colgate
1736  Gavin Ripp                =  -0.09      353  |   -0.44 2148 |   +0.35 1249 |   +3.48 1283 |  Pacific
1737  Liam Koelsch              =  -0.09      157  |   +0.63 1072 |   -0.72 2402 |   -3.91 1957 |  Northeastern
1738  Victor Yimga Moukouri     =  -0.09      154  |   +0.40 1292 |   -0.49 2173 |   -3.08 1872 |  Abilene Christian
1739  Jackson Cooper            =  -0.09      342  |   +0.17 1512 |   -0.26 1929 |   -6.54 2198 |  Indiana St.
1740  Ogbe Uagboe               =  -0.10      192  |   -0.58 2270 |   +0.49 1103 |   -9.52 2484 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Trevor Roe                =  -0.10      409  |   -0.13 1860 |   +0.04 1622 |   -8.61 2398 |  Le Moyne
1742  DANIEL.JAMES              =  -0.10      180  |   -0.66 2332 |   +0.56 1038 |   -4.67 2021 |  Central Conn. St.
1743  Keshawn Fisher            =  -0.10      389  |   +1.89  307 |   -2.00 3153 |   -8.74 2411 |  Winthrop
1744  Howie Keene               =  -0.10      214  |   -0.28 2000 |   +0.18 1460 |   -2.08 1791 |  Montana St.
1745  A'lahn Sumler             =  -0.11      374  |   +0.28 1406 |   -0.39 2074 |  +10.06  702 |  Pittsburgh
1746  Chad Moodie               =  -0.11      283  |   -0.27 1987 |   +0.16 1479 |   -0.84 1668 |  App State
1747  Seth Joba                 =  -0.11      238  |   +1.51  474 |   -1.62 3034 |   -3.44 1907 |  Idaho
1748  KK Robinson               =  -0.11      132  |   -0.22 1946 |   +0.11 1539 |   -7.28 2263 |  New Mexico St.
1749  Sheridan Sharp            =  -0.11      272  |   -0.64 2313 |   +0.53 1067 |  -10.13 2539 |  Nicholls
1750  Sawyer Dotson             =  -0.12      192  |   -0.04 1746 |   -0.08 1749 |   -7.74 2319 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Jacob Hogarth             =  -0.12      180  |   -0.03 1732 |   -0.09 1756 |   +4.10 1232 |  James Madison
1752  Tyler McKinley            =  -0.12      158  |   -0.28 2001 |   +0.16 1476 |   +5.67 1089 |  Charlotte
1753  CJ Geathers               =  -0.12      187  |   +1.82  330 |   -1.94 3143 |   +6.02 1057 |  Arkansas St.
1754  Amire Robinson            =  -0.13      105  |   -0.07 1786 |   -0.05 1723 |   -7.18 2250 |  Oral Roberts
1755  Dellquan Warren           =  -0.13      300  |   +0.15 1534 |   -0.28 1946 |   +4.58 1188 |  McNeese
1756  Bowyn Beatty              =  -0.13      135  |   +0.67 1041 |   -0.80 2477 |   -6.68 2210 |  La Salle
1757  Jayden Williams           =  -0.13      135  |   +0.22 1472 |   -0.35 2015 |  -19.81 3071 |  Jackson St.
1758  Kenyon DeMuynck           =  -0.13      264  |   +0.28 1401 |   -0.41 2095 |  -10.28 2551 |  Idaho St.
1759  Amari McCottry            =  -0.13      337  |   -0.80 2457 |   +0.67  936 |   +7.00  962 |  Saint Louis
1760  Mitchell Taylor           =  -0.13      254  |   -1.01 2623 |   +0.88  763 |   -6.14 2155 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Armandas Bancevicius      =  -0.13      158  |   +0.27 1411 |   -0.40 2084 |   -2.08 1792 |  UT Martin
1762  Sayon Keita               =  -0.13      271  |   -0.11 1833 |   -0.02 1685 |   +1.69 1446 |  North Carolina
1763  David Gomez               =  -0.13      108  |   +0.18 1505 |   -0.31 1975 |   +6.16 1039 |  Colorado
1764  Desmond Kent Jr.          =  -0.13      190  |   +0.20 1485 |   -0.33 2000 |   -5.97 2143 |  A&M-Corpus Christi
1765  Quinton Perkins II        =  -0.13      394  |   -0.01 1706 |   -0.12 1787 |   -7.92 2338 |  Mercer
1766  Takai Simpkins            =  -0.13      383  |   +1.67  390 |   -1.80 3100 |   -7.44 2280 |  Lipscomb
1767  Josiah Parker             =  -0.14      280  |   +0.84  891 |   -0.98 2631 |   +4.41 1204 |  Georgetown
1768  Declan Wucherpfennig      =  -0.14      316  |   -1.34 2856 |   +1.20  533 |   +3.02 1315 |  Fairfield
1769  Kelvin Amoako             =  -0.15      246  |   -0.11 1826 |   -0.04 1708 |   -5.72 2129 |  Youngstown St.
1770  Sam Walters               =  -0.15      222  |   +0.48 1201 |   -0.62 2312 |   -4.97 2047 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Nikola Janicic            =  -0.15      197  |   -1.05 2662 |   +0.91  741 |   +0.02 1603 |  UT Martin
1772  Marcus Whitlock           =  -0.15      245  |   +0.77  947 |   -0.92 2586 |   -2.32 1820 |  Middle Tenn.
1773  Jovani Ruff               =  -0.15      164  |   -1.52 2960 |   +1.37  425 |   +5.84 1072 |  California
1774  Jotham Nweke              =  -0.15      146  |   +0.07 1613 |   -0.22 1888 |   +3.50 1280 |  Old Dominion
1775  Samuel Mbingazo           =  -0.15      132  |   -0.07 1781 |   -0.08 1751 |  -12.75 2727 |  Jacksonville
1776  Jack Payne                =  -0.15      345  |   -0.01 1695 |   -0.14 1808 |   -6.17 2159 |  Long Beach St.
1777  Keyshawn Mitchell         =  -0.15      337  |   -0.15 1873 |   -0.00 1664 |   -2.50 1833 |  Iona
1778  Erwann Bussing            =  -0.15      158  |   -0.50 2201 |   +0.34 1263 |   -5.35 2085 |  UAlbany
1779  Youssouf Traore           =  -0.16      205  |   +1.04  743 |   -1.19 2794 |   +4.93 1159 |  UTEP
1780  Caleb McAbee              =  -0.16      130  |   -0.37 2089 |   +0.21 1415 |   -6.61 2204 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Max Alexander             =  -0.16      337  |   +0.92  836 |   -1.08 2721 |   +2.88 1330 |  Houston Christian
1782  Quentin Heady             =  -0.16      132  |   +1.29  588 |   -1.45 2950 |   -9.86 2514 |  Bethune-Cookman
1783  Ryan Kalambay             =  -0.16      160  |   -1.39 2895 |   +1.23  507 |   +4.97 1150 |  St. Bonaventure
1784  Caleb Jones               =  -0.16      448  |   +1.61  419 |   -1.77 3087 |   -4.47 2008 |  Queens (NC)
1785  Jordan Stiemke            =  -0.16      379  |   +0.49 1189 |   -0.65 2335 |   -4.10 1978 |  Jacksonville St.
1786  Lincoln Goodwin           =  -0.16      377  |   +1.62  412 |   -1.79 3091 |   +3.40 1290 |  Kansas City
1787  Chase Cormier             =  -0.16      251  |   -0.41 2129 |   +0.25 1379 |   -9.10 2438 |  The Citadel
1788  Samuel Nosakhare          =  -0.17      297  |   +0.14 1549 |   -0.31 1972 |  -13.06 2751 |  Gardner-Webb
1789  Ousmane Ndour             =  -0.17      216  |   -0.30 2021 |   +0.13 1510 |   +0.03 1600 |  North Texas
1790  Colby Duggan              =  -0.17      268  |   -0.70 2367 |   +0.53 1066 |   +8.96  795 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Cade Kelderman            =  -0.18      420  |   +0.45 1229 |   -0.63 2317 |   -1.68 1749 |  South Dakota
1792  Kaden Cooper              =  -0.18      212  |   -0.31 2025 |   +0.13 1518 |   +0.74 1540 |  East Carolina
1793  Donavin Young             =  -0.18      110  |   -0.17 1887 |   -0.01 1676 |   +3.34 1294 |  Stanford
1794  Jake Davis                =  -0.18      169  |   -1.05 2659 |   +0.87  769 |   -7.77 2322 |  Cal Poly
1795  Melian Martinez           =  -0.19      148  |   -0.54 2234 |   +0.35 1246 |  -11.91 2676 |  Bethune-Cookman
1796  Cam Thrower               =  -0.19      180  |   -0.21 1934 |   +0.02 1638 |   -4.97 2048 |  Elon
1797  Noah Cleveland            =  -0.19      244  |   -1.26 2809 |   +1.07  626 |   -0.10 1612 |  Illinois St.
1798  Joshua Osayanrhion        =  -0.19      177  |   -0.24 1961 |   +0.05 1604 |   -4.40 2002 |  Queens (NC)
1799  Bailey Nunn               =  -0.19      238  |   -0.30 2017 |   +0.11 1536 |   +1.25 1477 |  Cal St. Fullerton
1800  Ethan Potter              =  -0.19      359  |   +0.09 1597 |   -0.28 1940 |   -7.63 2304 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Quinn Costello            =  -0.19      283  |   +1.01  764 |   -1.20 2805 |   +4.69 1178 |  Michigan
1802  Sash Gavalyugov           =  -0.20      229  |   +0.45 1234 |   -0.64 2331 |   +4.27 1216 |  Santa Clara
1803  Gus Etchison              =  -0.20      294  |   +0.51 1168 |   -0.71 2392 |   -1.14 1697 |  IU Indy
1804  Zion Sensley              =  -0.20      438  |   +0.15 1541 |   -0.35 2017 |   -0.26 1623 |  LMU (CA)
1805  Peter Kramer              =  -0.20      138  |   +0.34 1337 |   -0.54 2224 |   -3.66 1933 |  Lehigh
1806  Mohamed Sankhe            =  -0.20      181  |   -0.95 2582 |   +0.75  862 |   -6.18 2161 |  Washington St.
1807  Amir Lindsey              =  -0.20      314  |   -0.14 1863 |   -0.07 1736 |   +6.11 1047 |  Fordham
1808  Mikah Ballew              =  -0.20      301  |   +0.21 1476 |   -0.41 2096 |   -1.56 1739 |  CSUN
1809  Boden Williams            =  -0.21      352  |   +0.48 1200 |   -0.68 2373 |   -5.68 2124 |  Oral Roberts
1810  Markus Maxwell-Grimes     =  -0.21      117  |   +0.43 1257 |   -0.64 2327 |  -10.65 2582 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Jaidyn Coon               =  -0.21      118  |   -0.18 1892 |   -0.03 1701 |  +10.79  645 |  Iowa
1812  Jefferson McLamb          =  -0.21      236  |   -0.45 2164 |   +0.24 1383 |   -4.42 2006 |  Charleston So.
1813  Brock McClure             =  -0.21      118  |   +0.49 1186 |   -0.70 2389 |   +2.99 1319 |  Southern Ill.
1814  Trey Campbell             =  -0.21      444  |   -0.02 1717 |   -0.19 1861 |   +1.51 1460 |  Utah
1815  Alex Charlotin            =  -0.21      100  |   -0.51 2210 |   +0.30 1317 |   -1.99 1784 |  Marshall
1816  Junjie Wang               =  -0.22      306  |   -0.95 2580 |   +0.74  881 |   +0.05 1597 |  Massachusetts
1817  Bryson Wheatfall          =  -0.22      134  |   -0.74 2402 |   +0.52 1074 |   -5.65 2118 |  A&M-Corpus Christi
1818  Ali Assran                =  -0.22      179  |   -0.52 2217 |   +0.30 1310 |   -8.10 2361 |  Cal Poly
1819  Cam'Ron Fletcher          =  -0.22      272  |   -0.34 2057 |   +0.12 1523 |  +11.00  625 |  High Point
1820  Dace Pleasant             =  -0.22      225  |   -1.57 2983 |   +1.36  436 |   -9.04 2434 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Myles Mayfield            =  -0.22      387  |   -0.24 1959 |   +0.02 1640 |   -7.54 2296 |  UNC Asheville
1822  Myles Blackley            =  -0.22      282  |   -0.36 2084 |   +0.14 1496 |   -3.57 1921 |  New Hampshire
1823  Dezdrick Lindsay          =  -0.22      175  |   +0.64 1070 |   -0.86 2540 |   -2.36 1825 |  Kansas St.
1824  Tolu Samuels              =  -0.23      116  |   +0.20 1480 |   -0.43 2117 |   +2.03 1414 |  NIU
1825  Damarion Vann-Kelly       =  -0.23      105  |   +0.79  931 |   -1.01 2668 |   +3.24 1303 |  Pacific
1826  Pharrel Payne             =  -0.23      357  |   +0.28 1403 |   -0.51 2190 |   +2.78 1340 |  Maryland
1827  Luca Soroa Schaller       =  -0.23      419  |   -0.05 1757 |   -0.18 1844 |   -9.08 2436 |  Bucknell
1828  Sasha Savkov              =  -0.23      354  |   -0.36 2074 |   +0.13 1516 |   +0.60 1553 |  UT Martin
1829  Nehemiah Lawrence         =  -0.23      107  |   -0.86 2508 |   +0.63  964 |  -12.75 2726 |  Hampton
1830  Manasseh Stackhouse       =  -0.23      247  |   -0.16 1882 |   -0.07 1738 |   +0.31 1581 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Edwin Daniel              =  -0.23      120  |   -1.28 2822 |   +1.05  640 |   +1.33 1471 |  SFA
1832  Marcus McDonald           =  -0.24      188  |   -0.08 1793 |   -0.16 1822 |  -10.66 2583 |  LSU New Orleans
1833  Karter Knox               =  -0.24      346  |   -0.18 1897 |   -0.06 1724 |   +1.96 1426 |  Louisville
1834  Sami Pissis               =  -0.24      259  |   +0.55 1141 |   -0.79 2465 |   -6.40 2186 |  Alabama A&M
1835  Chase Martin              =  -0.24      237  |   -0.21 1935 |   -0.03 1698 |   -4.19 1983 |  Oral Roberts
1836  Ronnie Harrison           =  -0.24      345  |   -0.09 1811 |   -0.15 1810 |   -4.58 2017 |  Washington St.
1837  Makuei Riek               =  -0.24      319  |   -1.02 2631 |   +0.78  844 |   +0.03 1602 |  Evansville
1838  Trevor Manhertz           =  -0.24      162  |   +0.52 1160 |   -0.76 2450 |  +12.93  507 |  Indiana
1839  Mikhail Dulkay            =  -0.24      215  |   -1.40 2904 |   +1.16  556 |   -7.12 2245 |  Louisiana
1840  RChaun King               =  -0.24      206  |   +0.77  952 |   -1.01 2665 |  -19.57 3060 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Jalen Langsy              =  -0.25      370  |   +0.50 1171 |   -0.75 2428 |   -3.61 1923 |  South Alabama
1842  Maf Ndiaye                =  -0.25      101  |   -0.52 2220 |   +0.27 1345 |   -5.99 2144 |  North Ala.
1843  Semetri (TT) Carr         =  -0.25      263  |   +0.30 1387 |   -0.55 2226 |   +7.65  919 |  California
1844  Ahmad Henderson II        =  -0.26      240  |   -1.66 3019 |   +1.40  406 |   +5.36 1120 |  UIC
1845  Mantas Kocanas            =  -0.26      104  |   +0.11 1579 |   -0.37 2044 |   +4.24 1218 |  California
1846  Trey Beamer               =  -0.26      364  |   -0.27 1981 |   +0.01 1657 |   +0.66 1544 |  FIU
1847  Colin Hardrick            =  -0.26      232  |   +0.78  935 |   -1.04 2688 |   -1.03 1690 |  NIU
1848  Patrick Tivnan Jr.        =  -0.26      170  |   +0.04 1644 |   -0.30 1965 |   +1.97 1425 |  Dartmouth
1849  Charlie Dimmock           =  -0.27      114  |   -0.15 1871 |   -0.12 1784 |   -6.96 2232 |  Denver
1850  Jay Tyler                 =  -0.27      225  |   -0.02 1712 |   -0.25 1918 |   +0.54 1560 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Josiah Johnson            =  -0.27      226  |   -1.05 2655 |   +0.78  842 |   +1.06 1498 |  UC Irvine
1852  Owen Kelly                =  -0.27      344  |   -0.19 1910 |   -0.08 1752 |   -5.49 2099 |  Lafayette
1853  Seven Spurlock            =  -0.27      155  |   +0.35 1334 |   -0.62 2302 |   +0.61 1548 |  Oregon
1854  Greg Jones                =  -0.27      240  |   +0.56 1134 |   -0.83 2511 |   -2.74 1846 |  American
1855  Spence Wewe               =  -0.28      138  |   -0.11 1821 |   -0.17 1837 |  -10.25 2546 |  Hofstra
1856  Kedrick Curtis            =  -0.28      385  |   +1.00  769 |   -1.27 2852 |   -5.84 2136 |  Sacred Heart
1857  Fallou Diagne             =  -0.28      119  |   -0.07 1778 |   -0.21 1881 |   -8.31 2369 |  Southern Miss.
1858  Mynor Strong              =  -0.28      417  |   -0.33 2048 |   +0.05 1611 |   -1.87 1765 |  Toledo
1859  Malik Messina-Moore       =  -0.28      332  |   +0.55 1142 |   -0.83 2512 |   +0.43 1572 |  Illinois St.
1860  Caleb Walker              =  -0.28      421  |   +0.64 1068 |   -0.93 2589 |   +1.28 1474 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Josh Lowe                 =  -0.28      266  |   +0.56 1132 |   -0.84 2526 |   -7.35 2272 |  Eastern Ky.
1862  Alessandro Perotti        =  -0.29      208  |   -0.78 2445 |   +0.49 1102 |   -8.67 2406 |  USC Upstate
1863  Hassan Washington         =  -0.29      198  |   -0.48 2181 |   +0.19 1446 |   -4.80 2030 |  Grambling
1864  Jacobe Whitted            =  -0.29      201  |   +0.46 1214 |   -0.75 2434 |   -6.46 2189 |  North Ala.
1865  Jayshayne Woodard         =  -0.29      137  |   -0.02 1716 |   -0.27 1932 |   -2.45 1827 |  East Carolina
1866  Andrej Shoshkikj          =  -0.29      232  |   +0.59 1106 |   -0.88 2559 |   +4.57 1191 |  South Fla.
1867  AJ Abrams                 =  -0.29      278  |   -0.89 2536 |   +0.60 1005 |  -21.91 3127 |  Mississippi Val.
1868  Jordan Pyke               =  -0.29      337  |   +0.45 1228 |   -0.75 2427 |   +6.66  986 |  Arkansas St.
1869  Amael L'Etang             =  -0.30      337  |   -0.76 2425 |   +0.46 1133 |   +3.64 1268 |  Dayton
1870  Edward Onyia              =  -0.30      223  |   -1.02 2630 |   +0.72  893 |   -7.65 2307 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Assane Diop               =  -0.30      387  |   +0.59 1107 |   -0.89 2564 |   +2.41 1380 |  Kansas City
1872  Rodrigo Farias            =  -0.30      128  |   -0.29 2008 |   -0.01 1673 |   -6.92 2229 |  West Florida
1873  Samuel Obenjo             =  -0.30      274  |   -0.34 2055 |   +0.04 1618 |  -11.72 2658 |  Robert Morris
1874  Chace Watley              =  -0.30      386  |   +0.43 1258 |   -0.73 2410 |   -5.86 2138 |  Wofford
1875  Tanner Hayhurst           =  -0.30      285  |   -1.11 2710 |   +0.81  820 |   +0.84 1526 |  Western Mich.
1876  Benjamin Thornbrue        =  -0.30      236  |   -0.38 2104 |   +0.08 1576 |   -4.74 2025 |  Bradley
1877  Ilia Ermakov              =  -0.31      359  |   +0.28 1402 |   -0.59 2268 |   +6.52 1000 |  St. Bonaventure
1878  Tyrone Riley IV           =  -0.31      102  |   +1.14  673 |   -1.44 2946 |  +12.93  508 |  Oregon
1879  Deke Cooper Jr            =  -0.31      184  |   +0.22 1470 |   -0.53 2211 |   -1.94 1777 |  Army West Point
1880  B.B. Knight               =  -0.31      116  |   -1.04 2648 |   +0.73  889 |   -3.45 1909 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Khalon Hudson             =  -0.31      153  |   -0.13 1857 |   -0.18 1846 |   -7.71 2315 |  Presbyterian
1882  MJ Russell                =  -0.31      259  |   +0.11 1574 |   -0.43 2114 |   -0.38 1634 |  SFA
1883  Timo George               =  -0.32      276  |   -0.38 2098 |   +0.06 1593 |   -5.67 2122 |  Portland
1884  CJ Happy                  =  -0.32      134  |   -0.87 2518 |   +0.56 1042 |   -1.51 1726 |  Princeton
1885  Elijah Brooks             =  -0.32      224  |   -0.43 2137 |   +0.11 1538 |   -1.89 1767 |  FGCU
1886  Bassala Bagayoko          =  -0.32      108  |   -0.49 2197 |   +0.18 1458 |  +13.36  482 |  Texas Tech
1887  Mert Kocagozoglu          =  -0.32      133  |   +0.86  878 |   -1.18 2786 |   -8.02 2350 |  Bucknell
1888  Demetrius Lilley          =  -0.32      311  |   +0.04 1636 |   -0.36 2041 |   -2.80 1854 |  Binghamton
1889  Collin O'Connor           =  -0.32      123  |   -0.15 1868 |   -0.18 1842 |   +1.70 1445 |  Stony Brook
1890  Dylan Benner              =  -0.32      192  |   -0.14 1864 |   -0.18 1850 |   -5.48 2096 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Aleksander Pachucki       =  -0.32      432  |   +0.06 1619 |   -0.39 2072 |   -9.44 2477 |  Bucknell
1892  Preston Vandermyde        =  -0.33      170  |   +0.41 1282 |   -0.73 2412 |  -10.54 2566 |  Utah Tech
1893  Sentinel Moore            =  -0.33      260  |   -0.34 2056 |   +0.01 1643 |   -5.56 2107 |  Campbell
1894  Marshal Destremau         =  -0.33      115  |   -0.68 2349 |   +0.35 1259 |  -11.49 2638 |  West Ga.
1895  Eli Greenberg             =  -0.33      247  |   -1.21 2781 |   +0.88  766 |  -10.36 2557 |  Stonehill
1896  Almar Atlason             =  -0.33      307  |   +0.72  991 |   -1.05 2701 |   +3.72 1259 |  Miami (OH)
1897  Malik Abdullahi           =  -0.33      238  |   -0.31 2028 |   -0.03 1689 |   -1.53 1733 |  Princeton
1898  Treyvon Maddox            =  -0.34      150  |   -0.43 2145 |   +0.09 1561 |   +3.88 1251 |  UNCW
1899  Jaylen Curry              =  -0.34      300  |   -0.33 2050 |   -0.01 1672 |   +7.34  944 |  Virginia Tech
1900  Jaden Johnson             =  -0.34      279  |   +0.98  780 |   -1.32 2880 |   -4.78 2027 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Marcus Adams Jr.          =  -0.34      153  |   -1.71 3042 |   +1.36  428 |   -0.20 1621 |  Hawaii
1902  HARRY.BEAUCHAMP           =  -0.34      111  |   -0.37 2094 |   +0.03 1630 |   -8.07 2360 |  Central Ark.
1903  Esyah Pippa-White         =  -0.35      101  |   +0.86  876 |   -1.21 2813 |   +3.92 1246 |  Houston Christian
1904  Amir Danforth             =  -0.35      100  |   +0.92  840 |   -1.27 2847 |   -7.47 2283 |  North Dakota St.
1905  Carter Evanson            =  -0.35      338  |   -0.01 1692 |   -0.34 2010 |   -4.89 2037 |  North Dakota
1906  Peteris Pinnis            =  -0.35      156  |   +0.45 1232 |   -0.80 2482 |   +9.06  784 |  Oregon St.
1907  Ryan Burbach              =  -0.36      185  |   -0.59 2274 |   +0.23 1399 |   -1.40 1712 |  Cornell
1908  Victor Payne              =  -0.36      207  |   +0.08 1602 |   -0.44 2120 |   -6.82 2223 |  Central Conn. St.
1909  Filip Brankovic           =  -0.36      149  |   -0.80 2459 |   +0.44 1156 |   +8.61  827 |  High Point
1910  Hamoudy Mashhour          =  -0.36      183  |   +0.41 1275 |   -0.77 2461 |  -16.75 2955 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Aaron Rowe                =  -0.36      108  |   +0.32 1366 |   -0.68 2371 |   +2.60 1358 |  Missouri
1912  Jaylen Washington         =  -0.37      310  |   -0.81 2468 |   +0.44 1153 |   +1.17 1483 |  Western Mich.
1913  Christian Gibson          =  -0.37      351  |   +1.60  430 |   -1.96 3148 |   -7.42 2278 |  Utah Tech
1914  Eric Chatfield Jr         =  -0.37      190  |   +0.25 1440 |   -0.61 2299 |   -7.74 2320 |  Bryant
1915  Zach Howell               =  -0.37      311  |   +0.62 1078 |   -0.99 2640 |   -0.40 1639 |  Bowling Green
1916  KC Ugwuakazi              =  -0.37      266  |   -1.30 2838 |   +0.94  721 |  -10.84 2599 |  Robert Morris
1917  Taj Walters               =  -0.37      226  |   +1.19  641 |   -1.56 3010 |   -7.53 2292 |  Little Rock
1918  Naceiar Kirksey           =  -0.37      103  |   +0.90  854 |   -1.27 2850 |   +0.36 1577 |  CSUN
1919  Shareef Jackson           =  -0.37      293  |   -0.10 1814 |   -0.28 1944 |   -5.60 2112 |  Lafayette
1920  Khani Rooths              =  -0.37      284  |   -0.97 2595 |   +0.60 1004 |   +5.51 1107 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Kole Grandison            =  -0.37      100  |   +0.20 1486 |   -0.58 2257 |  +10.66  659 |  Texas St.
1922  Abdoulaye Fall            =  -0.37      186  |   -1.34 2855 |   +0.97  708 |   -7.28 2262 |  UAlbany
1923  Krisnan-Cole Ioane        =  -0.38      271  |   -0.59 2289 |   +0.22 1409 |  -13.86 2797 |  UIW
1924  Gavin Lowe                =  -0.38      361  |   +0.18 1499 |   -0.56 2241 |  -12.38 2701 |  Weber St.
1925  Vernon Collins Jr.        =  -0.38      133  |   -1.50 2953 |   +1.12  586 |   -9.58 2491 |  UNC Greensboro
1926  Dennis Johnson III        =  -0.38      306  |   +0.76  959 |   -1.14 2762 |   -4.25 1988 |  Portland St.
1927  Gabe Cupps                =  -0.38      273  |   -0.22 1947 |   -0.16 1824 |   +4.66 1181 |  UIC
1928  Zati Loubaki              =  -0.38      139  |   -0.76 2428 |   +0.38 1208 |   +1.44 1468 |  Utah
1929  RJ.YOUNG                  =  -0.39      134  |   -1.13 2727 |   +0.74  873 |   -5.66 2121 |  Central Ark.
1930  Trashaun Combs-Pierce     =  -0.39      137  |   -0.65 2320 |   +0.26 1364 |   -2.64 1839 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  David Bolden              =  -0.39      481  |   -0.90 2543 |   +0.51 1086 |   -9.73 2499 |  NJIT
1932  Ben Tweedy                =  -0.39      259  |   -0.08 1788 |   -0.31 1978 |   -4.37 1997 |  Manhattan
1933  Grant Stubblefield        =  -0.39      301  |   -0.71 2379 |   +0.32 1283 |   -8.23 2365 |  Omaha
1934  Dallas Thomas             =  -0.39      255  |   -0.98 2601 |   +0.58 1013 |   -0.27 1625 |  Clemson
1935  Derek Goodman             =  -0.39      366  |   +0.33 1350 |   -0.72 2397 |   -8.88 2423 |  Mercer
1936  Timeo Pons                =  -0.40      270  |   +0.83  905 |   -1.22 2821 |   -4.04 1968 |  Abilene Christian
1937  Steele Venters            =  -0.40      300  |   +0.89  859 |   -1.29 2864 |   +2.69 1349 |  Washington
1938  Sebastian Akins           =  -0.40      233  |   -0.46 2167 |   +0.06 1594 |   -4.47 2009 |  Washington St.
1939  Josh Harris               =  -0.40      344  |   +0.46 1211 |   -0.86 2543 |   -2.83 1856 |  Fla. Atlantic
1940  Jackson Kiss              =  -0.40      187  |   -0.89 2533 |   +0.48 1106 |   -2.32 1819 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Tyler Nelson              =  -0.40      283  |   +1.20  636 |   -1.60 3027 |   +5.60 1097 |  UNCW
1942  Mujahiid Burton           =  -0.40      107  |   +0.19 1492 |   -0.60 2282 |   -6.35 2180 |  N.C. A&T
1943  Mason Blazer              =  -0.41      207  |   +0.04 1638 |   -0.45 2130 |   +0.16 1590 |  FIU
1944  Connor Dow                =  -0.41      213  |   +0.42 1269 |   -0.82 2505 |   -5.50 2100 |  Oral Roberts
1945  Brannon Martinsen         =  -0.41      138  |   -1.36 2870 |   +0.95  716 |   +1.11 1491 |  San Diego
1946  Ilja Kurucs               =  -0.41      122  |   -0.09 1801 |   -0.32 1990 |   -1.61 1743 |  Georgia Tech
1947  Jordan Gabriel            =  -0.41      246  |   -0.73 2386 |   +0.31 1292 |   -5.02 2055 |  Marist
1948  Tate McCubbin             =  -0.41      234  |   +1.29  590 |   -1.70 3067 |   -6.08 2146 |  UNI
1949  Kwame Evans Jr.           =  -0.42      275  |   -0.70 2372 |   +0.29 1329 |   +2.04 1412 |  Villanova
1950  Chiante Tramble           =  -0.42      128  |   +0.75  970 |   -1.17 2782 |   -8.34 2372 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Luka Toews                =  -0.42      206  |   -0.88 2531 |   +0.46 1135 |   +4.21 1221 |  Furman
1952  Yoda Oke                  =  -0.42      277  |   +1.02  753 |   -1.44 2944 |   -5.16 2068 |  Sam Houston
1953  Roberts Blums             =  -0.42      187  |   +0.03 1649 |   -0.45 2137 |   -0.95 1678 |  Penn St.
1954  Trey Miller               =  -0.42      261  |   -0.75 2419 |   +0.33 1273 |  -15.52 2891 |  Alabama St.
1955  Rickey Bradley            =  -0.42      310  |   -0.52 2216 |   +0.09 1563 |   -2.87 1861 |  VMI
1956  Daniel Rouzan             =  -0.43      138  |   +0.67 1040 |   -1.10 2731 |  -14.11 2815 |  Bethune-Cookman
1957  RJ Nance                  =  -0.43      285  |   -0.86 2504 |   +0.43 1164 |   -4.51 2012 |  Portland
1958  MJ Williams               =  -0.43      390  |   +0.85  881 |   -1.28 2856 |   -1.63 1746 |  Longwood
1959  Freddie Dilione V         =  -0.43      232  |   -2.06 3155 |   +1.63  290 |   +7.23  951 |  Georgia
1960  Quincy Wadley             =  -0.43      134  |   +1.13  679 |   -1.56 3007 |   +4.49 1200 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Brock Felder              =  -0.43      120  |   +1.12  690 |   -1.55 2995 |  -11.56 2646 |  Weber St.
1962  Joshua Skinner            =  -0.43      239  |   -2.06 3156 |   +1.63  292 |  -12.77 2729 |  LIU
1963  Levi Ball                 =  -0.43      209  |   -0.83 2481 |   +0.39 1202 |   +4.03 1238 |  Kennesaw St.
1964  Jaylin Craine             =  -0.44      127  |   -0.36 2078 |   -0.08 1745 |  -27.21 3208 |  Alcorn
1965  Clen David Jacob Moore    =  -0.44      197  |   +0.75  974 |   -1.18 2789 |   -4.98 2051 |  Merrimack
1966  Latief Lorenzano-White    =  -0.44      361  |   -0.04 1742 |   -0.40 2085 |   -2.08 1790 |  Drexel
1967  Ras Elijah Godbolt        =  -0.44      184  |   -1.15 2739 |   +0.70  912 |  -12.42 2706 |  FDU
1968  Aaron Ekwere              =  -0.45      363  |   -0.76 2427 |   +0.32 1291 |   -9.77 2505 |  The Citadel
1969  Bennett Basich            =  -0.45      195  |   -0.62 2302 |   +0.17 1468 |   -1.52 1731 |  NIU
1970  Eyal Harel                =  -0.45      104  |   +0.02 1664 |   -0.46 2147 |  -13.17 2758 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  TJ Crumble                =  -0.45      165  |   -1.26 2808 |   +0.81  822 |   +0.81 1534 |  North Texas
1972  Josh Townley-Thomas       =  -0.45      206  |   +0.00 1682 |   -0.45 2141 |   -2.58 1837 |  South Dakota
1973  Ethan Kizer               =  -0.45      110  |   -0.09 1807 |   -0.36 2035 |   -1.91 1770 |  South Dakota
1974  KC Ibekwe                 =  -0.45      207  |   -1.42 2912 |   +0.97  706 |   -4.83 2034 |  Portland St.
1975  Xavier McKinney           =  -0.45      175  |   +0.89  860 |   -1.34 2888 |  -10.09 2535 |  Cleveland St.
1976  Trey Patterson            =  -0.46      237  |   -0.06 1770 |   -0.40 2080 |   -6.91 2227 |  Saint Peter's
1977  Turk Brown                =  -0.46      309  |   +0.78  939 |   -1.24 2827 |   -0.68 1660 |  FGCU
1978  Marcus Overstreet         =  -0.46      109  |   -0.41 2128 |   -0.06 1725 |  -10.62 2578 |  Southern Miss.
1979  Cutter Sisk               =  -0.47      158  |   +0.56 1133 |   -1.02 2675 |   -7.57 2299 |  Wofford
1980  Akir Souare               =  -0.47      145  |   -0.51 2212 |   +0.04 1616 |   +6.40 1012 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Dimitrije Pavlovic        =  -0.47      103  |   -0.46 2174 |   -0.00 1668 |   -7.41 2276 |  Bradley
1982  Josh Jones                =  -0.47      251  |   -0.67 2342 |   +0.20 1432 |   -5.20 2070 |  North Dakota
1983  Aeneas Alexander          =  -0.47      259  |   -0.70 2369 |   +0.23 1393 |   +1.03 1502 |  North Texas
1984  Eric Acker                =  -0.47      406  |   -0.44 2155 |   -0.03 1697 |   -4.93 2043 |  Northern Ky.
1985  Deng Garang               =  -0.47      143  |   +0.46 1220 |   -0.93 2590 |   -0.47 1644 |  Illinois St.
1986  Emanuel Richards          =  -0.47      266  |   -0.94 2572 |   +0.47 1127 |   -0.01 1607 |  Eastern Mich.
1987  Dylan Godfrey             =  -0.47      295  |   +0.25 1430 |   -0.73 2404 |   -4.27 1990 |  Binghamton
1988  Josh Omojafo              =  -0.47      300  |   +0.67 1038 |   -1.14 2763 |   +3.92 1247 |  South Fla.
1989  Ryan Lafferty             =  -0.47      163  |   -0.82 2476 |   +0.35 1255 |   -5.33 2081 |  Idaho
1990  Christian Henry           =  -0.47      261  |   -0.76 2423 |   +0.28 1336 |   -0.47 1645 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Jeremiah Jenkins          =  -0.47      380  |   -0.41 2130 |   -0.06 1728 |   -1.72 1753 |  Brown
1992  Kenyata Carbon            =  -0.47      189  |   +0.15 1537 |   -0.62 2311 |   -3.50 1914 |  Morehead St.
1993  Alessio Calamita          =  -0.48      196  |   -0.11 1823 |   -0.37 2050 |   -8.00 2348 |  Indiana St.
1994  Lucas Hobin               =  -0.48      368  |   +0.97  785 |   -1.45 2951 |   +1.10 1493 |  Air Force
1995  Dylan Sanders             =  -0.48      226  |   -0.19 1915 |   -0.29 1951 |  -12.47 2710 |  Southern Utah
1996  Alex Dupre                =  -0.48      154  |   +0.02 1659 |   -0.50 2181 |   -2.71 1844 |  Utah Tech
1997  Tim Hall Jr.              =  -0.48      114  |   -0.97 2592 |   +0.49 1104 |   -9.41 2472 |  West Florida
1998  Will Davies               =  -0.49      419  |   +1.31  579 |   -1.79 3095 |   -1.45 1717 |  Vermont
1999  Angelo Ciaravino          =  -0.49      361  |   -0.06 1769 |   -0.42 2111 |   -3.09 1874 |  Northwestern
2000  Jaden Winston             =  -0.49      201  |   -0.59 2284 |   +0.10 1551 |   +3.55 1275 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Jackson Paveletzke        =  -0.49      375  |   +0.44 1250 |   -0.93 2591 |   +4.00 1241 |  Ohio
2002  Kota Suttle Jr.           =  -0.49      128  |   -0.48 2182 |   -0.01 1680 |   -4.35 1996 |  UNLV
2003  Duce Paschal              =  -0.49      224  |   -0.17 1891 |   -0.32 1981 |   -7.87 2333 |  Indiana St.
2004  Nick Jefferson            =  -0.49      323  |   -0.08 1794 |   -0.41 2098 |   -6.98 2234 |  Hofstra
2005  Andrew Alia               =  -0.49      332  |   +0.27 1419 |   -0.76 2447 |   +0.10 1594 |  Drake
2006  Cheick Sylla              =  -0.50      108  |   -0.36 2080 |   -0.13 1801 |   -3.34 1896 |  Massachusetts
2007  Arterio Morris            =  -0.50      210  |   -0.57 2257 |   +0.07 1583 |   -0.97 1682 |  Tennessee St.
2008  Makhi Myles               =  -0.50      210  |   +0.96  795 |   -1.46 2959 |  -15.63 2898 |  Stetson
2009  Max Iversen               =  -0.50      450  |   +1.21  631 |   -1.71 3068 |   -6.21 2168 |  North Dakota St.
2010  Carson Johnson            =  -0.50      454  |   +0.01 1672 |   -0.51 2189 |   -4.80 2029 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Ali Diouf                 =  -0.50      112  |   +0.38 1314 |   -0.87 2552 |  -11.16 2615 |  Quinnipiac
2012  Jared Taylor              =  -0.50      210  |   -1.93 3115 |   +1.43  398 |   -9.93 2520 |  Nicholls
2013  Austin Goode              =  -0.50      233  |   -0.11 1832 |   -0.39 2079 |   -9.87 2515 |  Cal Poly
2014  Daemon Ely                =  -0.50      152  |   -0.41 2127 |   -0.10 1766 |   -7.90 2337 |  North Dakota
2015  Shey Eberwein             =  -0.51      194  |   -0.13 1852 |   -0.38 2064 |   -7.49 2286 |  UTSA
2016  Adrian Shackleton         =  -0.51      207  |   -0.35 2064 |   -0.16 1821 |   -5.56 2109 |  Tarleton St.
2017  Chance Trujillo           =  -0.51      341  |   -1.36 2874 |   +0.85  786 |   +2.58 1361 |  Hawaii
2018  Isaac Taveras             =  -0.51      310  |   -1.74 3051 |   +1.23  510 |   -6.33 2179 |  Southern Miss.
2019  Quinn Gibson              =  -0.51      255  |   +0.86  873 |   -1.37 2903 |   -1.11 1694 |  Cornell
2020  Jayden Harrington         =  -0.51      178  |   -0.77 2439 |   +0.26 1365 |   -4.94 2044 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Fredy-Salam Sylla         =  -0.52      210  |   -0.67 2345 |   +0.15 1481 |   -8.32 2371 |  Southern Ind.
2022  Alex Doyle                =  -0.52      268  |   +0.95  815 |   -1.47 2963 |  -12.34 2698 |  Stetson
2023  Tristan Burth             =  -0.52      266  |   -0.97 2598 |   +0.45 1144 |   -9.21 2449 |  New Haven
2024  Anderson Diaz             =  -0.52      181  |   -0.39 2106 |   -0.13 1799 |   -1.80 1756 |  Alabama
2025  Deion Ware                =  -0.52      177  |   +0.23 1452 |   -0.75 2436 |  -10.42 2559 |  Louisiana
2026  Osmar Garcia-Araujo       =  -0.52      144  |   -0.26 1977 |   -0.26 1920 |   +0.62 1546 |  Liberty
2027  Jack Graham               =  -0.52      334  |   -1.04 2652 |   +0.52 1076 |   -6.71 2213 |  Marist
2028  Delang Muon               =  -0.52      251  |   -0.59 2287 |   +0.07 1584 |   +4.86 1165 |  Arkansas St.
2029  Tai Turnage               =  -0.52      262  |   +0.30 1377 |   -0.83 2508 |   -9.29 2461 |  Quinnipiac
2030  Hassan Koureissi          =  -0.52      200  |   -1.55 2977 |   +1.03  652 |   +2.39 1381 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Taj Glover                =  -0.52      138  |   +0.10 1587 |   -0.62 2305 |   -7.78 2323 |  Sacramento St.
2032  Simeon Wilcher            =  -0.52      177  |   -0.41 2126 |   -0.12 1785 |   +6.34 1021 |  Seton Hall
2033  Lance Carr                =  -0.52      266  |   -1.53 2966 |   +1.01  672 |  -14.38 2837 |  ULM
2034  DJ Dudley                 =  -0.52      249  |   -1.34 2862 |   +0.82  815 |   -8.03 2353 |  New Mexico St.
2035  Will Feagles              =  -0.52      155  |   +0.50 1173 |   -1.03 2678 |   -2.10 1793 |  William & Mary
2036  Tyler Rolison             =  -0.53      420  |   +0.60 1099 |   -1.12 2751 |  -10.57 2572 |  Southeastern La.
2037  Ty Robinson               =  -0.53      314  |   +0.08 1600 |   -0.61 2292 |   -4.73 2024 |  Central Ark.
2038  Noah Pagotto              =  -0.53      380  |   -0.59 2276 |   +0.06 1596 |   -4.09 1974 |  Northern Ky.
2039  Cbo Newton                =  -0.53      144  |   -0.28 1999 |   -0.25 1914 |   -2.16 1800 |  Tennessee Tech
2040  Deng Deng                 =  -0.53      118  |   -0.77 2437 |   +0.24 1384 |   -5.45 2094 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Noah Treadwell            =  -0.53      282  |   -0.90 2542 |   +0.37 1229 |   -7.94 2343 |  South Carolina St.
2042  Aaron Gutman              =  -0.53      282  |   -0.48 2186 |   -0.05 1721 |   -2.49 1832 |  Evansville
2043  Jarred Hall               =  -0.53      144  |   +0.45 1240 |   -0.98 2630 |   -3.23 1881 |  Middle Tenn.
2044  Jamar Livingston          =  -0.54      125  |   -1.51 2956 |   +0.97  701 |   -7.39 2275 |  Youngstown St.
2045  Isaiah Vick               =  -0.54      296  |   -1.14 2732 |   +0.60 1000 |   -4.84 2036 |  Northwestern St.
2046  Deshaun Jackson Jr.       =  -0.54      321  |   -0.95 2584 |   +0.42 1178 |   -7.10 2243 |  South Carolina St.
2047  Dayton Williams           =  -0.54      114  |   -0.03 1725 |   -0.51 2195 |   +0.92 1520 |  Loyola Chicago
2048  Luke Flynn                =  -0.54      191  |   +0.26 1421 |   -0.80 2487 |  -10.65 2581 |  Wofford
2049  Bobby Crawford Jr         =  -0.54      218  |   +0.10 1585 |   -0.64 2328 |   -4.19 1985 |  UTRGV
2050  James O'Donnell           =  -0.54      232  |   -0.73 2395 |   +0.19 1442 |   -4.32 1992 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Mathieu Grujicic          =  -0.54      338  |   -0.27 1986 |   -0.27 1939 |   -6.19 2164 |  Radford
2052  Arturo Dean               =  -0.55      341  |   -0.12 1850 |   -0.42 2108 |   +1.10 1495 |  UCF
2053  Vuk Boskovic              =  -0.55      309  |   -2.20 3189 |   +1.65  265 |  -12.05 2683 |  Bethune-Cookman
2054  Logan Woods               =  -0.55      418  |   +0.60 1096 |   -1.15 2767 |   -4.18 1982 |  Niagara
2055  Jalen Haynes              =  -0.55      180  |   -0.09 1802 |   -0.46 2146 |   +2.52 1366 |  Dayton
2056  Trent Sisley              =  -0.56      124  |   +0.20 1482 |   -0.76 2443 |  +11.28  602 |  Indiana
2057  Dan Mukuna                =  -0.56      288  |   -0.30 2014 |   -0.26 1924 |   -5.56 2108 |  A&M-Corpus Christi
2058  Andy Sigiscar             =  -0.56      212  |   -1.22 2791 |   +0.66  941 |   -1.53 1732 |  LMU (CA)
2059  Amari Jedkins             =  -0.56      120  |   -0.47 2179 |   -0.09 1762 |  -10.41 2558 |  Montana
2060  Erik Taylor               =  -0.56      266  |   -0.20 1930 |   -0.36 2037 |   -6.61 2207 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  AJ Casey                  =  -0.57      144  |   -0.50 2203 |   -0.07 1734 |   -1.63 1747 |  Evansville
2062  Pape N'Diaye              =  -0.57      127  |   -1.18 2762 |   +0.61  991 |   -5.06 2058 |  Kansas St.
2063  Ethan Griffin             =  -0.57      112  |   -0.87 2519 |   +0.30 1308 |  -23.95 3166 |  Alcorn
2064  Pasha Goodarzi            =  -0.57      109  |   +0.03 1651 |   -0.60 2286 |   +5.09 1141 |  San Jose St.
2065  Matt Mbole                =  -0.57       99  |   -1.21 2780 |   +0.63  963 |   -2.01 1787 |  UAB
2066  Kenneth Francis Jr.       =  -0.58      145  |   +0.58 1116 |   -1.15 2772 |   -2.58 1838 |  Brown
2067  Gavin Doty                =  -0.58      189  |   +0.13 1558 |   -0.71 2391 |  +12.20  549 |  Syracuse
2068  Juan Cranford, Jr.        =  -0.58      201  |   +0.45 1225 |   -1.03 2683 |   -3.53 1917 |  Bowling Green
2069  Chase DeGraffenried       =  -0.58      230  |   -0.66 2325 |   +0.08 1579 |  -10.15 2540 |  Southern Utah
2070  Ponce James               =  -0.58      287  |   -1.52 2962 |   +0.94  720 |   -1.53 1734 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Elijah Perkins            =  -0.59      188  |   -0.73 2388 |   +0.14 1490 |   -6.38 2183 |  Saint Peter's
2072  Zack Parks                =  -0.59      302  |   -0.72 2383 |   +0.13 1509 |   -6.01 2145 |  North Dakota
2073  Azmar Abdullah            =  -0.59      332  |   -0.18 1901 |   -0.41 2090 |   +1.35 1470 |  Boston U.
2074  Andy Stefonowicz          =  -0.59      130  |   +0.15 1536 |   -0.74 2421 |   -9.24 2453 |  North Dakota St.
2075  Justus McNair             =  -0.59      233  |   +0.05 1627 |   -0.65 2334 |   +0.04 1598 |  Valparaiso
2076  JaVaughn Hannah           =  -0.59      351  |   +0.60 1093 |   -1.20 2800 |   +3.69 1263 |  San Jose St.
2077  Donovan Oday              =  -0.59      307  |   +0.84  892 |   -1.44 2937 |   -5.28 2076 |  Troy
2078  LoLo Rudolph              =  -0.59      132  |   -0.22 1943 |   -0.38 2062 |  -10.69 2587 |  Montana
2079  Luke Susko                =  -0.60      224  |   -1.01 2621 |   +0.41 1186 |   +2.04 1411 |  Southern Ill.
2080  Jahvin Carter             =  -0.60      344  |   -0.25 1971 |   -0.35 2013 |   -2.84 1857 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Gioacchino Panzini        =  -0.60      144  |   -0.96 2588 |   +0.36 1235 |   -2.22 1806 |  Cornell
2082  Nehemiah Reedus           =  -0.60      107  |   -1.00 2619 |   +0.40 1193 |   -9.69 2495 |  Delaware St.
2083  Jaylen Jones              =  -0.60      223  |   +0.75  977 |   -1.34 2889 |  -11.86 2671 |  Bethune-Cookman
2084  Tayeshaun Smith           =  -0.60      180  |   -1.09 2695 |   +0.49 1099 |   -9.01 2429 |  Western Caro.
2085  Riley Massey              =  -0.60      405  |   +0.60 1100 |   -1.20 2802 |   -6.46 2188 |  North Dakota St.
2086  Jaylen Colon              =  -0.60      390  |   -0.44 2158 |   -0.16 1823 |   -1.27 1705 |  App State
2087  EESHER.SINGH.SARAI        =  -0.60      175  |   +0.47 1207 |   -1.07 2713 |  -13.52 2773 |  Winthrop
2088  Rylan Parsley             =  -0.60      130  |   -0.44 2157 |   -0.16 1826 |   -2.75 1848 |  Fresno St.
2089  Bryan Ndjonga             =  -0.60      304  |   -1.01 2625 |   +0.41 1192 |   +3.01 1316 |  Stony Brook
2090  Andrew Ball               =  -0.60      191  |   -0.11 1820 |   -0.50 2179 |   +0.55 1559 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Jake Holmes               =  -0.61      195  |   -0.03 1726 |   -0.58 2263 |   -8.36 2373 |  UC San Diego
2092  Jyi Dawkins               =  -0.61      151  |   -0.06 1768 |   -0.55 2228 |   -8.01 2349 |  Wofford
2093  Ryan Williams             =  -0.61      133  |   +0.32 1354 |   -0.94 2600 |   -9.48 2480 |  Northeastern
2094  JR Jacobs                 =  -0.61      361  |   -0.40 2118 |   -0.21 1882 |  -10.73 2590 |  FDU
2095  Bryce Ford                =  -0.62      118  |   +0.34 1341 |   -0.96 2615 |   +6.38 1016 |  Arizona St.
2096  Japhet Moupadele          =  -0.62      197  |   -0.75 2415 |   +0.13 1506 |   -7.75 2321 |  Youngstown St.
2097  Josh Akpovwa              =  -0.62      146  |   -1.19 2768 |   +0.57 1030 |  -20.52 3087 |  Texas Southern
2098  Carl Daughtery Jr.        =  -0.62      238  |   -0.38 2102 |   -0.24 1908 |   -1.48 1723 |  Kansas City
2099  Christian Jones           =  -0.62      184  |   -1.05 2661 |   +0.43 1165 |   -7.19 2251 |  Long Beach St.
2100  Pedro Santos              =  -0.63      262  |   -0.14 1862 |   -0.49 2170 |   -9.35 2467 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Levi Valdo                =  -0.63      177  |   +0.06 1616 |   -0.69 2384 |   -9.35 2465 |  UNI
2102  Felipe Quinones           =  -0.63      385  |   +1.07  720 |   -1.69 3064 |   -3.34 1897 |  Fla. Atlantic
2103  Jayden Williams           =  -0.63      194  |   -0.52 2219 |   -0.11 1780 |   -5.09 2063 |  Ga. Southern
2104  Amar Amkou                =  -0.63      229  |   -1.41 2907 |   +0.78  840 |   -1.03 1689 |  North Texas
2105  Colin Smith               =  -0.63      201  |   -0.81 2461 |   +0.17 1465 |   -5.96 2142 |  Northwestern
2106  Mathis Courbon            =  -0.63      142  |   -1.04 2649 |   +0.41 1190 |   +9.61  743 |  Murray St.
2107  Ethan Sage                =  -0.63      224  |   -0.18 1894 |   -0.46 2143 |   -1.10 1693 |  Belmont
2108  Donovan Rakotonanahary    =  -0.64      223  |   -0.32 2034 |   -0.32 1988 |   -5.79 2133 |  Northern Ky.
2109  Jack Whitbourn            =  -0.64      231  |   +0.31 1371 |   -0.95 2612 |   +3.07 1312 |  Fordham
2110  Sam Donald                =  -0.64      390  |   +0.58 1119 |   -1.21 2819 |   -6.69 2212 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Connor Sevilla            =  -0.64      268  |   -0.13 1859 |   -0.51 2187 |   +4.08 1234 |  UC Davis
2112  Deke Thompson             =  -0.64      335  |   -0.46 2175 |   -0.17 1840 |   -9.56 2488 |  Omaha
2113  Darnez Slater             =  -0.64      144  |   -1.23 2793 |   +0.59 1011 |   -6.39 2184 |  Montana St.
2114  Kase Wynott               =  -0.64      334  |   -0.01 1702 |   -0.63 2322 |   -4.89 2039 |  Idaho
2115  EJ Walker                 =  -0.64      230  |   +0.25 1437 |   -0.90 2571 |   +0.85 1524 |  Western Ky.
2116  Jaden Jackson             =  -0.64      389  |   +0.40 1290 |   -1.04 2689 |   +1.65 1448 |  Georgia St.
2117  Kam Sanders               =  -0.64      416  |   +1.01  762 |   -1.66 3054 |   +0.49 1565 |  Air Force
2118  TJ Burch                  =  -0.65      269  |   -0.83 2484 |   +0.18 1449 |   -0.38 1635 |  Utah
2119  Louis Hutchinson          =  -0.65      204  |   -0.12 1847 |   -0.53 2212 |  -12.55 2715 |  West Ga.
2120  Dre Kindell               =  -0.65      398  |   +0.50 1179 |   -1.15 2770 |   +0.03 1601 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Dom Aekins                =  -0.65      330  |   -0.29 2011 |   -0.36 2034 |   -6.88 2225 |  Youngstown St.
2122  Kelvin Odih               =  -0.65      184  |   -0.66 2330 |   +0.01 1654 |   +1.61 1450 |  Fordham
2123  Cauã Pacheco              =  -0.66      283  |   -0.32 2043 |   -0.33 1997 |   -5.15 2066 |  Troy
2124  Tate Laczkowski           =  -0.66      276  |   -1.01 2622 |   +0.35 1257 |   -6.10 2149 |  Army West Point
2125  Jeremiah Quigley          =  -0.66      387  |   +0.06 1618 |   -0.72 2398 |   -3.68 1935 |  Binghamton
2126  Zaxton King               =  -0.66      167  |   -1.54 2969 |   +0.87  768 |   -0.98 1683 |  Illinois St.
2127  Jaxon Richardson          =  -0.66      162  |   -0.07 1779 |   -0.60 2278 |   -1.81 1758 |  Alabama
2128  Ivan Juric                =  -0.67      327  |   +0.50 1177 |   -1.17 2781 |   +0.68 1542 |  Penn St.
2129  Christian Nitu            =  -0.67      199  |   -0.66 2329 |   -0.01 1671 |   +1.78 1439 |  McNeese
2130  Isaiah Rogers             =  -0.67      160  |   -0.00 1688 |   -0.67 2356 |   +4.96 1155 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Mier Panoam               =  -0.68      363  |   +0.69 1025 |   -1.36 2896 |   -5.35 2084 |  UT Arlington
2132  Mike White                =  -0.68      227  |   +0.50 1175 |   -1.18 2787 |  -16.07 2922 |  ULM
2133  Amaree Abram              =  -0.68      369  |   -1.14 2737 |   +0.46 1134 |   -2.48 1831 |  Drexel
2134  Aiden Disu                =  -0.68      294  |   -0.87 2514 |   +0.19 1443 |   -0.82 1667 |  Iona
2135  KJ Torbert                =  -0.68      100  |   +0.87  869 |   -1.55 3001 |   -5.61 2113 |  Bowling Green
2136  Elliot Tulip              =  -0.68      128  |   -0.24 1955 |   -0.45 2125 |   -6.95 2230 |  Southern Miss.
2137  DJ Shine                  =  -0.68      370  |   -0.35 2068 |   -0.33 1998 |   -6.27 2175 |  West Florida
2138  Chase Konieczny           =  -0.68      397  |   +0.94  819 |   -1.63 3040 |   -1.21 1700 |  FGCU
2139  Hudson Franz              =  -0.69      367  |   -0.58 2272 |   -0.11 1777 |   -7.20 2255 |  Maine
2140  Alex Egbuonu              =  -0.69      105  |   -0.04 1741 |   -0.65 2344 |   +9.42  756 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Jordan Clark              =  -0.69      275  |   -1.30 2832 |   +0.60  995 |  -10.62 2579 |  Montana
2142  Anthony Ruffolo           =  -0.69      457  |   +0.04 1635 |   -0.74 2415 |   -3.11 1876 |  Charleston So.
2143  Noah Williams             =  -0.70      201  |   -1.56 2980 |   +0.87  772 |   -6.18 2160 |  Bradley
2144  Carey Booth               =  -0.70      409  |   +0.43 1259 |   -1.13 2755 |   +0.60 1551 |  Colorado St.
2145  Cole Scherer              =  -0.70      268  |   -1.38 2892 |   +0.69  922 |  -10.59 2574 |  Eastern Wash.
2146  Jah Hatchett              =  -0.70      323  |   -0.70 2368 |   +0.00 1659 |   -0.61 1655 |  Fairfield
2147  Todd Jones Jr.            =  -0.70      157  |   +0.14 1552 |   -0.84 2520 |   -9.24 2451 |  Louisiana
2148  Viktor Alao               =  -0.70      121  |   -0.20 1927 |   -0.50 2182 |  -16.84 2960 |  N.C. Central
2149  Andrew Nagy               =  -0.70      305  |   +0.68 1033 |   -1.38 2905 |   -7.70 2310 |  North Dakota St.
2150  Regimantas Ciunys         =  -0.71      148  |   -1.49 2946 |   +0.78  838 |  -13.09 2753 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Etienne Strothers         =  -0.71      285  |   -1.04 2653 |   +0.34 1268 |   -6.59 2202 |  Hampton
2152  Ben Brown                 =  -0.71      176  |   -1.09 2686 |   +0.38 1216 |   +1.14 1485 |  Dartmouth
2153  Mason Watkins             =  -0.71      327  |   -1.15 2744 |   +0.44 1157 |   -7.11 2244 |  North Florida
2154  Gediminas Alisas          =  -0.72      237  |   +0.74  978 |   -1.46 2958 |   -1.83 1760 |  SFA
2155  Yanis Ndjonga             =  -0.72      355  |   -0.61 2298 |   -0.10 1773 |   -9.89 2517 |  Southeastern La.
2156  Jeremiah Evans            =  -0.72      128  |   -1.27 2817 |   +0.55 1044 |  -10.85 2600 |  Louisiana
2157  Zyree Collins             =  -0.72      415  |   -0.98 2610 |   +0.26 1357 |   -5.78 2132 |  Austin Peay
2158  Jaiden Martin             =  -0.72      208  |   +0.16 1527 |   -0.89 2563 |   -1.51 1728 |  Eastern Mich.
2159  Trey Lewis                =  -0.72      305  |   +0.10 1586 |   -0.82 2501 |   -8.75 2413 |  Ball St.
2160  Vince Dawson III          =  -0.72      310  |   +0.75  973 |   -1.47 2966 |   -6.78 2220 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Gabrielius Jokubauskas    =  -0.73      174  |   +0.42 1267 |   -1.15 2765 |   -7.80 2326 |  Northern Ky.
2162  Josiah Lawson             =  -0.73      286  |   -0.54 2232 |   -0.19 1860 |   -0.98 1684 |  Howard
2163  Binael Basil              =  -0.73      174  |   -1.18 2761 |   +0.45 1149 |   -8.05 2356 |  A&M-Corpus Christi
2164  Josiah Dotzler            =  -0.73      312  |   +0.01 1680 |   -0.74 2414 |   -3.53 1918 |  South Dakota
2165  Kevin Gad                 =  -0.73      120  |   +0.28 1404 |   -1.01 2670 |   +1.06 1497 |  Saint Mary's (CA)
2166  Dalen Davis               =  -0.73      152  |   -1.36 2878 |   +0.63  970 |   -5.53 2104 |  Princeton
2167  Kaidon Rayfield           =  -0.74      163  |   -1.10 2702 |   +0.36 1233 |  -10.55 2567 |  Northern Colo.
2168  Chudi Dioramma            =  -0.74      193  |   -0.35 2067 |   -0.38 2071 |   +0.21 1585 |  CSU Bakersfield
2169  Noah Otshudi              =  -0.74      403  |   -1.04 2646 |   +0.30 1311 |   +1.98 1422 |  Marshall
2170  Clayton Jewell            =  -0.75      101  |   -0.59 2286 |   -0.15 1819 |  -12.87 2733 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Filip Radaković           =  -0.75      142  |   -1.12 2718 |   +0.37 1218 |   -1.95 1779 |  Lamar University
2172  Kingston McKoy            =  -0.75      316  |   -0.81 2472 |   +0.07 1588 |   -4.82 2033 |  Colgate
2173  Amani Lyles               =  -0.75      118  |   -0.98 2599 |   +0.23 1398 |   +6.12 1044 |  Cincinnati
2174  Jayson Peterson           =  -0.75      202  |   -1.13 2728 |   +0.38 1213 |   -7.13 2246 |  UTSA
2175  Dennis Evans              =  -0.75      196  |   -1.59 2993 |   +0.84  797 |   +7.93  886 |  Oregon St.
2176  AT Manyuon                =  -0.75      241  |   -0.83 2488 |   +0.08 1580 |  -21.26 3110 |  Jackson St.
2177  Noah Mendy                =  -0.76      275  |   -0.59 2279 |   -0.17 1829 |   +0.17 1589 |  FIU
2178  DJ Hubbard                =  -0.76      379  |   -0.85 2503 |   +0.10 1557 |   -3.91 1956 |  Charleston So.
2179  Isaiah Kerr               =  -0.76      129  |   +0.45 1241 |   -1.20 2806 |   -1.13 1696 |  Hawaii
2180  Mikhail Pocknett          =  -0.76      270  |   -0.29 2005 |   -0.47 2154 |  -15.88 2909 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Chike Ndefo               =  -0.76      137  |   -2.66 3235 |   +1.90  172 |   -1.57 1740 |  Towson
2182  Robert Jennings           =  -0.76      139  |   -0.98 2611 |   +0.22 1403 |   +0.52 1561 |  Maryland
2183  Tyler Mason               =  -0.76      319  |   -1.06 2663 |   +0.29 1321 |  -16.19 2926 |  N.C. Central
2184  Rashawn Inglemon          =  -0.76      450  |   +0.94  817 |   -1.71 3072 |   -5.03 2056 |  Campbell
2185  Stefanos Spartalis        =  -0.76      431  |   -1.08 2680 |   +0.32 1288 |   -9.83 2512 |  Monmouth
2186  Ashton Walker             =  -0.77      374  |   -1.15 2742 |   +0.38 1209 |   -9.74 2501 |  Monmouth
2187  Jalen Lyn                 =  -0.77      273  |   +0.72  999 |   -1.49 2973 |   -7.88 2336 |  Little Rock
2188  KiJan Robinson            =  -0.78      180  |   -0.76 2430 |   -0.01 1678 |   -5.63 2115 |  Binghamton
2189  TJ Johnson                =  -0.78      325  |   -0.51 2209 |   -0.27 1933 |   -3.46 1911 |  VMI
2190  Mike Williams III         =  -0.78      108  |   -1.09 2694 |   +0.31 1294 |   +1.48 1465 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Kellen Robinson           =  -0.78      176  |   -0.30 2015 |   -0.49 2168 |   -9.23 2450 |  Lindenwood
2192  Ernest Shelton            =  -0.78      279  |   +0.49 1184 |   -1.28 2854 |   +9.83  726 |  Boston College
2193  Isaiah Kalala             =  -0.79      126  |   -1.08 2677 |   +0.30 1313 |   -6.32 2178 |  Longwood
2194  Lucas Sekasi              =  -0.79      392  |   -0.59 2282 |   -0.20 1864 |   -9.75 2502 |  Quinnipiac
2195  Neo Avdalas               =  -0.79      100  |   -0.13 1861 |   -0.65 2340 |   +2.31 1388 |  North Carolina
2196  Jamese Jordan             =  -0.79      165  |   -0.84 2492 |   +0.05 1601 |  -14.05 2811 |  Norfolk St.
2197  Carl Parrish              =  -0.79      400  |   +0.34 1340 |   -1.13 2754 |   -7.64 2305 |  Presbyterian
2198  Aaron Clark               =  -0.79      337  |   +0.30 1389 |   -1.09 2725 |   -7.48 2285 |  Little Rock
2199  Josiah LeGree             =  -0.79      160  |   +0.32 1356 |   -1.12 2746 |   -8.47 2382 |  UTSA
2200  Kellen Hampton            =  -0.80      102  |   +0.13 1564 |   -0.92 2587 |   -0.89 1670 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Drew Steffe               =  -0.80      371  |   -0.39 2116 |   -0.40 2082 |   -6.29 2177 |  Buffalo
2202  EJ Ryans                  =  -0.80      356  |   +0.41 1271 |   -1.21 2817 |   +2.05 1408 |  South Dakota St.
2203  Hudson Ward               =  -0.80      262  |   +0.48 1196 |   -1.28 2857 |   -6.26 2172 |  Idaho
2204  Stefan Marjanovic         =  -0.80      131  |   -0.98 2604 |   +0.18 1461 |  -11.92 2677 |  Monmouth
2205  Raúl Villar               =  -0.80      299  |   +0.46 1215 |   -1.27 2845 |   -6.63 2208 |  Elon
2206  Bryce Adams               =  -0.80      114  |   -0.59 2290 |   -0.21 1877 |  -15.12 2872 |  South Carolina St.
2207  Will Lovings-Watts        =  -0.80      335  |   +0.71 1007 |   -1.51 2979 |  -12.38 2702 |  Chicago St.
2208  O'Marion Harvey           =  -0.80      194  |   -0.12 1845 |   -0.69 2378 |  -10.34 2554 |  Monmouth
2209  Dionjahe Thomas           =  -0.81      153  |   -0.51 2214 |   -0.29 1961 |   -7.52 2289 |  Northwestern St.
2210  Adam Oumiddoch            =  -0.81      121  |   +0.01 1670 |   -0.82 2500 |   +2.38 1382 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  George Natsvlishvili      =  -0.81      222  |   +0.27 1410 |   -1.09 2724 |   -9.50 2481 |  Winthrop
2212  RJ Taylor                 =  -0.81      282  |   -0.02 1718 |   -0.79 2468 |  -17.31 2979 |  Oakland
2213  Jordan Pickett            =  -0.82      322  |   -0.95 2577 |   +0.13 1511 |   -6.58 2201 |  SIUE
2214  Sherman Weatherspoon IV   =  -0.82      132  |   -1.16 2747 |   +0.34 1267 |   -3.94 1960 |  Utah Valley
2215  Eric Mejia                =  -0.82      134  |   -0.59 2275 |   -0.24 1904 |   -5.69 2125 |  Fairfield
2216  Kosy Akametu              =  -0.82      124  |   -0.72 2384 |   -0.10 1774 |   -9.35 2468 |  Iona
2217  Vukasin Todorovic         =  -0.82      115  |   -1.08 2675 |   +0.26 1370 |   -6.61 2206 |  Niagara
2218  CJ Jones                  =  -0.82      401  |   -1.09 2685 |   +0.26 1363 |   +1.70 1444 |  Pacific
2219  Josiah Sabino             =  -0.83      401  |   -0.30 2023 |   -0.52 2203 |   -4.39 2001 |  Manhattan
2220  Dean Hogans               =  -0.83      144  |   -0.26 1978 |   -0.56 2247 |   -4.79 2028 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Isaiah Sullivan           =  -0.84      284  |   +0.11 1577 |   -0.94 2605 |   -3.91 1958 |  Delaware St.
2222  Belal El Shakery          =  -0.84      139  |   -0.07 1784 |   -0.77 2454 |  -19.65 3062 |  Oakland
2223  Hayden Johns              =  -0.84      195  |   -0.72 2382 |   -0.12 1789 |   -6.52 2195 |  Vermont
2224  Jaevian Alston            =  -0.84      132  |   +0.08 1603 |   -0.92 2588 |   -9.04 2433 |  Coastal Carolina
2225  Kheni Briggs              =  -0.84      114  |   -0.33 2047 |   -0.52 2198 |  -12.94 2739 |  New Haven
2226  Gabriel Ferreira          =  -0.85      179  |   -0.87 2521 |   +0.03 1631 |  -10.50 2562 |  Radford
2227  Afan Trnka                =  -0.85      230  |   -1.26 2807 |   +0.41 1185 |   -9.04 2432 |  Southern Ind.
2228  Alexander Daushvili       =  -0.85      241  |   -1.23 2796 |   +0.38 1210 |   -4.69 2022 |  VMI
2229  Ryder Bradley             =  -0.85      355  |   +0.52 1164 |   -1.37 2900 |  -17.33 2980 |  Oakland
2230  Victor Okojie             =  -0.85      411  |   -0.35 2065 |   -0.50 2184 |   -3.42 1905 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Malek Gomma               =  -0.86      144  |   -0.55 2240 |   -0.31 1971 |   -2.24 1809 |  Utah
2232  Jerry Guerrero            =  -0.86      153  |   +0.35 1329 |   -1.21 2812 |  -16.25 2930 |  Canisius
2233  Karon Boyd                =  -0.86      413  |   -0.39 2109 |   -0.47 2150 |   -7.59 2301 |  Mercer
2234  Thomas Allard             =  -0.86      365  |   -0.06 1776 |   -0.79 2470 |   +2.51 1370 |  Penn St.
2235  Chancellor Perkins        =  -0.86      108  |   -0.48 2188 |   -0.38 2065 |  -11.18 2620 |  Grambling
2236  Markus Pastorcic-Straun   =  -0.86      184  |   +0.24 1448 |   -1.10 2736 |   -2.85 1860 |  IU Indy
2237  EJ Mosley                 =  -0.86      298  |   -0.27 1983 |   -0.60 2281 |   -7.57 2298 |  Purdue Fort Wayne
2238  Julius Clark              =  -0.87      148  |   -1.17 2757 |   +0.31 1304 |   -9.93 2519 |  North Ala.
2239  Kole Hanson               =  -0.87      254  |   -1.13 2730 |   +0.26 1356 |  -11.81 2665 |  Holy Cross
2240  Javion Guy-King           =  -0.87      195  |   -1.02 2632 |   +0.15 1488 |   -6.37 2181 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Da'Mori Lytch             =  -0.87      202  |   -0.23 1952 |   -0.64 2329 |   -3.45 1908 |  App State
2242  Ladji Dembele             =  -0.87      220  |   +0.32 1363 |   -1.19 2796 |   -8.25 2366 |  Washington St.
2243  Kade Sebastian            =  -0.87      177  |   -0.18 1902 |   -0.69 2381 |   -6.61 2205 |  American
2244  Lionel Larvadain          =  -0.88      157  |   -1.66 3018 |   +0.78  837 |  -21.13 3107 |  Southern U.
2245  Carl Thompson III         =  -0.88      185  |   -0.41 2125 |   -0.47 2151 |   -8.72 2410 |  Purdue Fort Wayne
2246  Josh Ojianwuna            =  -0.88      116  |   -0.03 1722 |   -0.85 2533 |   +1.49 1462 |  Ohio St.
2247  Terrell Wright            =  -0.88      201  |   -1.06 2666 |   +0.19 1445 |   -6.78 2219 |  UTRGV
2248  Maleek Arington           =  -0.88      223  |   -0.13 1853 |   -0.75 2431 |   +7.41  938 |  Seattle U
2249  Thomas Batties II         =  -0.88      330  |   -1.10 2700 |   +0.22 1405 |  -10.20 2544 |  Harvard
2250  Isaiah Buckley            =  -0.88      145  |   -0.83 2485 |   -0.05 1717 |  -17.09 2968 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Xavier Thomas             =  -0.88      300  |   -1.93 3112 |   +1.05  641 |   -8.66 2403 |  Saint Peter's
2252  EJ Smith                  =  -0.88      169  |   +0.56 1129 |   -1.45 2948 |  -10.26 2547 |  Presbyterian
2253  Sebastian Hartmann        =  -0.88      306  |   -0.76 2421 |   -0.13 1797 |   -0.13 1614 |  Kansas City
2254  Mikkel Tyne               =  -0.88      274  |   +0.55 1143 |   -1.43 2934 |   -6.08 2147 |  Buffalo
2255  Jermaurhiyun Anderson     =  -0.89      127  |   -1.20 2778 |   +0.32 1290 |  -10.12 2538 |  UNC Asheville
2256  Braden Housley            =  -0.89      242  |   -0.20 1924 |   -0.69 2380 |   -3.62 1924 |  Utah Valley
2257  Isaiah Langham            =  -0.89      210  |   -0.13 1858 |   -0.75 2438 |   -4.57 2016 |  Brown
2258  Ty Davis                  =  -0.89      300  |   +0.79  925 |   -1.68 3062 |   -3.63 1926 |  Samford
2259  Kendrick De Luna          =  -0.89      186  |   -1.05 2657 |   +0.16 1474 |   -1.70 1750 |  Cal St. Fullerton
2260  Alec Squires              =  -0.89      171  |   -0.20 1929 |   -0.69 2379 |   +1.12 1488 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Jacob Furphy              =  -0.89      138  |   -0.38 2105 |   -0.50 2186 |   +3.37 1292 |  Boston College
2262  Tito Deng                 =  -0.89       99  |   -0.22 1945 |   -0.67 2361 |   -6.54 2197 |  Charleston So.
2263  John Broom                =  -0.89      349  |   +1.52  466 |   -2.41 3221 |   -0.86 1669 |  Vermont
2264  Matthew Zobrist           =  -0.89      183  |   +0.14 1554 |   -1.03 2679 |   -3.40 1901 |  Belmont
2265  Taison Chatman            =  -0.90      317  |   -0.16 1876 |   -0.74 2419 |   -0.20 1620 |  Utah
2266  David Fuchs               =  -0.90      228  |   -0.95 2578 |   +0.05 1607 |   -2.48 1829 |  Clemson
2267  Bencao Vungo              =  -0.90      380  |   -0.53 2227 |   -0.37 2059 |  -17.68 2996 |  Texas Southern
2268  Shamiere Green            =  -0.90      317  |   -1.65 3015 |   +0.75  869 |   -7.70 2312 |  Lindenwood
2269  Kilian Brockhoff          =  -0.90      136  |   -1.01 2627 |   +0.11 1543 |   -4.40 2003 |  Eastern Mich.
2270  JJ Chaikovsky             =  -0.90      139  |   +0.07 1614 |   -0.97 2622 |   -9.03 2430 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Bastien Rieber            =  -0.91      376  |   +0.03 1646 |   -0.94 2608 |   -5.51 2101 |  Niagara
2272  Brian Amuneke             =  -0.91      383  |   +0.98  781 |   -1.89 3128 |   -1.55 1738 |  Fresno St.
2273  De'Vion Lavergne          =  -0.91      289  |   -1.20 2775 |   +0.29 1323 |   -8.59 2395 |  Louisiana
2274  Terry Coner Jr.           =  -0.91      371  |   +0.18 1502 |   -1.09 2726 |   -7.01 2236 |  California Baptist
2275  Demari Williams           =  -0.91      107  |   +0.12 1571 |   -1.03 2676 |   -8.47 2381 |  UTSA
2276  Augusto Cassia            =  -0.91      236  |   -2.03 3147 |   +1.12  594 |   +2.52 1367 |  UTEP
2277  Nikas Stuknys             =  -0.92      210  |   +0.72  997 |   -1.63 3042 |   -5.08 2062 |  UT Martin
2278  Alexander Lesburt Jr.     =  -0.92      388  |   -0.44 2153 |   -0.48 2160 |   -4.06 1971 |  Merrimack
2279  Clem Edomwonyin           =  -0.92      246  |   -0.88 2523 |   -0.04 1712 |   -3.90 1955 |  Drexel
2280  Dwayne Wimbley, Jr.       =  -0.92      360  |   -1.46 2935 |   +0.54 1057 |   -0.74 1663 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Lureon Walker             =  -0.92      115  |   -1.17 2751 |   +0.24 1381 |  -13.63 2787 |  Monmouth
2282  Dalman Alexander          =  -0.92      229  |   -1.39 2893 |   +0.46 1136 |   -8.52 2389 |  Morehead St.
2283  Niko Abusara              =  -0.92      198  |   +0.12 1567 |   -1.05 2692 |   -4.93 2041 |  Dartmouth
2284  KJ Martin Jr.             =  -0.92      256  |   -0.26 1974 |   -0.67 2357 |   +2.20 1393 |  San Jose St.
2285  Carson Vis                =  -0.93      371  |   -0.17 1888 |   -0.76 2442 |   -7.80 2327 |  UNI
2286  Amare Hereford            =  -0.93      400  |   +0.17 1518 |   -1.09 2729 |  -14.66 2852 |  Milwaukee
2287  Ronald Jessamy            =  -0.93      164  |   -0.56 2256 |   -0.36 2042 |   +8.29  846 |  Texas St.
2288  Eli DeLaurier             =  -0.93      168  |   -0.09 1810 |   -0.84 2517 |   -4.82 2032 |  East Carolina
2289  Brandon Hall              =  -0.93      108  |   +0.00 1685 |   -0.93 2593 |   -0.63 1658 |  Duquesne
2290  Jerimiyah Smith           =  -0.93      139  |   -0.34 2054 |   -0.59 2274 |   -7.46 2282 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Joseph Hunter             =  -0.93      142  |   +0.19 1495 |   -1.12 2748 |  -21.38 3113 |  Southern U.
2292  Jaiden Haynes             =  -0.93      357  |   -0.53 2230 |   -0.41 2087 |   -6.68 2211 |  Youngstown St.
2293  Kevin de Kovachich        =  -0.93      117  |   -0.73 2394 |   -0.20 1868 |   -6.47 2191 |  Middle Tenn.
2294  Nick Coval                =  -0.94      111  |   -1.63 3009 |   +0.69  920 |   +2.54 1364 |  Davidson
2295  Caden Diggs               =  -0.94      120  |   +0.25 1435 |   -1.19 2795 |  -10.04 2529 |  Troy
2296  TJ Robinson               =  -0.94      280  |   -0.05 1755 |   -0.89 2569 |   -3.30 1889 |  Longwood
2297  Rickey Paulding III       =  -0.94      130  |   -1.03 2643 |   +0.09 1572 |   -7.39 2274 |  Drexel
2298  Alex Bruskotter           =  -0.94      162  |   -1.00 2618 |   +0.05 1603 |  -14.14 2819 |  Cleveland St.
2299  Jaylen Hunter-Coleman     =  -0.95      142  |   -0.38 2103 |   -0.57 2253 |   -5.37 2087 |  San Francisco
2300  Isaiah Walter             =  -0.95      350  |   -0.07 1777 |   -0.88 2562 |   -4.05 1969 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Max Langenfeld            =  -0.95      299  |   -0.05 1762 |   -0.90 2572 |   -3.07 1871 |  Evansville
2302  Mayar Wol                 =  -0.95      144  |   -1.25 2805 |   +0.30 1309 |   +1.59 1452 |  Seton Hall
2303  Kevin Paul Jr.            =  -0.96      203  |   +0.16 1531 |   -1.11 2744 |  -11.55 2645 |  Alabama A&M
2304  Phillip Tillman           =  -0.96      396  |   -0.89 2535 |   -0.07 1737 |  -16.05 2917 |  ULM
2305  Chris Komin               =  -0.96      350  |   +0.64 1071 |   -1.60 3021 |  -12.30 2695 |  Northern Ariz.
2306  Jordyn Kee                =  -0.96      151  |   -1.20 2779 |   +0.24 1385 |   -9.81 2510 |  Radford
2307  Lenni Kunzewitsch         =  -0.96      214  |   +0.93  833 |   -1.89 3129 |   -5.08 2061 |  South Alabama
2308  Donovan Hunter            =  -0.96      193  |   +0.14 1545 |   -1.11 2739 |  -12.89 2735 |  Southern Ind.
2309  Tey Barbour               =  -0.96      320  |   -0.11 1837 |   -0.85 2532 |   -9.94 2523 |  Harvard
2310  Rashaan Mbemba            =  -0.97      217  |   -0.22 1944 |   -0.75 2425 |   -3.33 1895 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Yuto Yamanouchi-Williams  =  -0.97      166  |   -1.37 2879 |   +0.40 1196 |  -11.83 2670 |  Southern Ind.
2312  Connor Lyons              =  -0.97      120  |   -1.12 2721 |   +0.15 1484 |  -14.03 2809 |  Bryant
2313  Kyler D'Augustino         =  -0.97      151  |   -1.09 2697 |   +0.12 1522 |   -1.40 1713 |  Ohio
2314  Willan Marie-Anais        =  -0.97      230  |   -0.48 2187 |   -0.49 2171 |   -4.96 2046 |  Abilene Christian
2315  Osiris Grady              =  -0.98      262  |   -0.63 2306 |   -0.35 2019 |   -8.70 2409 |  Sacramento St.
2316  Isaiah Carroll            =  -0.98      136  |   -1.45 2929 |   +0.47 1121 |   -3.25 1884 |  Penn
2317  Randall Pettus II         =  -0.98      342  |   -0.35 2062 |   -0.63 2319 |   -6.75 2215 |  Elon
2318  Kenyon Goodin             =  -0.98      363  |   -0.75 2408 |   -0.23 1898 |   -7.29 2264 |  Bellarmine
2319  Peyton Heiss              =  -0.98      238  |   -0.85 2496 |   -0.13 1800 |   -2.87 1862 |  IU Indy
2320  Leif Moeller              =  -0.98      286  |   -0.75 2414 |   -0.23 1896 |   +1.82 1437 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Leon Horner               =  -0.98      314  |   +1.35  550 |   -2.33 3211 |   -5.02 2054 |  Jacksonville St.
2322  Ethan Connery             =  -0.98      261  |   +0.45 1231 |   -1.43 2935 |   -7.82 2329 |  William & Mary
2323  Jack Riley                =  -0.98      312  |   -0.75 2413 |   -0.23 1900 |  -10.56 2570 |  Western Ill.
2324  Anthony Robinson          =  -0.98      286  |   +0.77  957 |   -1.75 3079 |   +3.02 1313 |  Pepperdine
2325  Mason Nicholson           =  -0.99      154  |   -0.28 1994 |   -0.71 2393 |   -6.15 2156 |  Georgia St.
2326  Julian Adigun             =  -0.99      108  |   -0.87 2516 |   -0.12 1790 |  -14.52 2845 |  Harvard
2327  Matija Samar              =  -0.99      222  |   +0.17 1511 |   -1.16 2780 |   -0.42 1641 |  Kansas City
2328  Brandon Stores Jr.        =  -1.00      300  |   -1.45 2931 |   +0.46 1140 |  -11.72 2657 |  NJIT
2329  ArDarius Grayson          =  -1.00      294  |   +0.59 1102 |   -1.59 3015 |  -14.01 2806 |  Weber St.
2330  Carter Hopoi              =  -1.00      308  |   -1.29 2826 |   +0.29 1330 |   +2.07 1406 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  John Squire               =  -1.00      331  |   -0.67 2339 |   -0.33 2002 |   -4.98 2050 |  New Hampshire
2332  Thiago Sucatzky           =  -1.00      355  |   +0.59 1108 |   -1.59 3016 |  -15.49 2887 |  Stetson
2333  Aidan Able                =  -1.00      368  |   -1.36 2875 |   +0.36 1238 |  -11.44 2635 |  UMBC
2334  Jaylan Ouwinga            =  -1.00      377  |   -0.56 2246 |   -0.45 2129 |   -3.48 1913 |  Toledo
2335  Jose Roberto Tanchyn      =  -1.00      253  |   -1.79 3065 |   +0.79  834 |   -1.26 1704 |  San Diego
2336  Sean Stewart              =  -1.01      125  |   -0.48 2183 |   -0.53 2209 |   +1.89 1432 |  Oregon
2337  Chance Puryear            =  -1.01      289  |   +0.19 1490 |   -1.20 2804 |   -9.25 2457 |  Indiana St.
2338  JJ Gray                   =  -1.01      189  |   +0.33 1351 |   -1.34 2882 |  -11.35 2630 |  Long Beach St.
2339  Alex Kazanecki            =  -1.01      122  |   -0.68 2352 |   -0.33 1996 |   -6.22 2169 |  Delaware
2340  Jayden Teat               =  -1.01      265  |   -0.45 2162 |   -0.56 2242 |  -10.68 2586 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Jordan Briggs             =  -1.01      214  |   -0.67 2340 |   -0.35 2014 |  -15.92 2910 |  Detroit Mercy
2342  AJ Patterson              =  -1.01      179  |   -0.74 2406 |   -0.27 1931 |   -2.65 1840 |  Air Force
2343  Carson Schwieger          =  -1.02      177  |   -0.46 2168 |   -0.56 2238 |   -0.94 1676 |  Tulane
2344  Oswin Erhunmwunse         =  -1.02      192  |   -0.70 2366 |   -0.32 1982 |   +1.54 1457 |  Creighton
2345  Jack Collins              =  -1.02      424  |   -1.47 2937 |   +0.45 1145 |  -10.00 2526 |  Monmouth
2346  Carmelo Adkins            =  -1.02      350  |   -0.11 1819 |   -0.91 2579 |   -0.47 1643 |  Rice
2347  Thomas Zorbas             =  -1.02      134  |   -0.60 2292 |   -0.42 2109 |  -11.51 2641 |  Oral Roberts
2348  Caleb Zhu                 =  -1.02      136  |   -1.12 2715 |   +0.10 1559 |   -9.27 2460 |  Elon
2349  Gerlouis Tokody           =  -1.03      119  |   -1.81 3071 |   +0.78  841 |  -24.91 3176 |  UMES
2350  Mathok Majok              =  -1.03      141  |   -0.30 2024 |   -0.73 2405 |   -9.33 2464 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Evan Ramsey               =  -1.03      216  |   -0.35 2066 |   -0.68 2372 |   -7.95 2344 |  Wofford
2352  Colby Garland             =  -1.03      308  |   -0.57 2259 |   -0.47 2148 |   -1.94 1775 |  Georgia Tech
2353  KaiMani Murdock           =  -1.04      173  |   -2.21 3191 |   +1.18  545 |  -11.47 2637 |  Lafayette
2354  Ryan Curry                =  -1.04      387  |   -0.05 1756 |   -0.99 2634 |   -6.16 2158 |  Army West Point
2355  Deuce Drake               =  -1.04      123  |   +0.38 1311 |   -1.42 2924 |   -5.65 2119 |  Temple
2356  Ethan Greenberg           =  -1.04      216  |   +1.05  728 |   -2.09 3171 |   -1.82 1759 |  Air Force
2357  Anthony Isaac Jr.         =  -1.04      260  |   -0.87 2522 |   -0.17 1828 |   -9.41 2473 |  Purdue Fort Wayne
2358  Eltramon Smith            =  -1.04      386  |   -0.16 1874 |   -0.88 2561 |   -4.48 2010 |  Ga. Southern
2359  Tarris Bouie              =  -1.04      101  |   -0.86 2505 |   -0.18 1852 |   -2.01 1786 |  Alabama
2360  Ace Talbert               =  -1.04      251  |   -0.48 2185 |   -0.56 2246 |  -14.74 2854 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  DeVontes Cobbs            =  -1.05      138  |   -0.39 2111 |   -0.66 2346 |  -14.20 2825 |  Alabama A&M
2362  Ante Beljan               =  -1.05      150  |   +0.39 1294 |   -1.44 2942 |   -8.44 2379 |  UNC Greensboro
2363  Jadin Collins-Roberts     =  -1.05      342  |   -1.93 3117 |   +0.89  759 |   -7.32 2269 |  Marist
2364  Chuck Hare                =  -1.05      188  |   -0.45 2160 |   -0.60 2284 |  -14.04 2810 |  Holy Cross
2365  Mekhi Connor              =  -1.06      276  |   -1.76 3056 |   +0.71  909 |  -15.48 2886 |  UIW
2366  Kareem Watson             =  -1.06      252  |   -0.39 2112 |   -0.66 2354 |  -15.06 2868 |  Wagner
2367  Max Frazier               =  -1.06      321  |   -1.41 2906 |   +0.35 1251 |   -9.47 2479 |  Hampton
2368  Jae'Coby Osborne          =  -1.07      299  |   -0.89 2540 |   -0.17 1838 |   -7.87 2335 |  New Mexico St.
2369  Zavier Fitch              =  -1.07      225  |   -0.49 2192 |   -0.58 2260 |  -11.42 2633 |  UNC Greensboro
2370  Aaron Womack III          =  -1.07      285  |   -0.69 2360 |   -0.37 2058 |  -15.63 2899 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Veniamin Abosi            =  -1.07      197  |   -2.06 3154 |   +0.98  693 |   +0.19 1586 |  UC Davis
2372  Michael Eley              =  -1.07      255  |   -0.86 2509 |   -0.21 1878 |  -23.36 3152 |  Prairie View
2373  Thomas Ndong              =  -1.07      120  |   -0.04 1745 |   -1.04 2684 |   -0.40 1638 |  Saint Mary's (CA)
2374  Musa Sagnia               =  -1.08      133  |   -0.88 2524 |   -0.20 1866 |   +2.41 1378 |  Virginia Tech
2375  Isaiah Manning            =  -1.08      222  |   -1.10 2704 |   +0.02 1635 |   -9.55 2487 |  Western Caro.
2376  Robert Davis Jr.          =  -1.08      293  |   +0.52 1162 |   -1.60 3024 |   -8.03 2352 |  Troy
2377  Hugo Tidare               =  -1.08      304  |   +0.44 1253 |   -1.52 2983 |   -9.24 2452 |  Lipscomb
2378  Dylan Faulkner            =  -1.08      353  |   +0.20 1479 |   -1.28 2859 |   -0.34 1631 |  Clemson
2379  Cameron Ward              =  -1.08      233  |   -0.05 1759 |   -1.03 2681 |   +7.00  963 |  Michigan St.
2380  Ore Odutayo               =  -1.08      287  |   -1.30 2836 |   +0.22 1408 |   -1.95 1778 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Jaden Schutt              =  -1.09      416  |   -0.96 2589 |   -0.12 1791 |   -1.46 1722 |  Kansas St.
2382  Jake Blackburn            =  -1.09      149  |   -0.46 2172 |   -0.63 2316 |   -7.33 2271 |  Binghamton
2383  Ralfs Rudusans            =  -1.09      126  |   -0.76 2424 |   -0.33 1991 |   -9.80 2506 |  Lehigh
2384  Alex Godley               =  -1.09      310  |   -0.01 1698 |   -1.08 2720 |   -7.72 2318 |  West Florida
2385  Anthony Parker            =  -1.09      335  |   -1.27 2816 |   +0.18 1454 |   -5.69 2127 |  Delaware St.
2386  Truman Claytor IV         =  -1.09      477  |   -1.40 2902 |   +0.31 1300 |   -4.38 1999 |  Ga. Southern
2387  Davion Cunningham         =  -1.09      119  |   -0.12 1841 |   -0.98 2629 |  -10.62 2580 |  Morehead St.
2388  Daylon Dickerson          =  -1.09      278  |   -0.65 2316 |   -0.45 2126 |   -6.96 2233 |  West Florida
2389  Brady Shoulders           =  -1.09      410  |   -0.37 2092 |   -0.72 2400 |   -9.58 2490 |  Mercer
2390  Teshaun Steele            =  -1.10      371  |   -1.30 2837 |   +0.21 1425 |  -10.36 2556 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Jalyke Gaines-Wyatt       =  -1.10      441  |   -0.29 2012 |   -0.80 2484 |   -8.60 2396 |  Southern Miss.
2392  Rich Barron               =  -1.10      151  |   -0.85 2500 |   -0.25 1913 |   -9.36 2469 |  Toledo
2393  Bishop Boswell            =  -1.10      236  |   -0.67 2343 |   -0.43 2118 |   -2.53 1834 |  Maryland
2394  Cameron Williams          =  -1.10      172  |   -0.23 1954 |   -0.87 2548 |   -3.76 1946 |  Kent St.
2395  Hunter Carter             =  -1.10      187  |   -1.11 2711 |   +0.01 1650 |  -11.31 2627 |  Nicholls
2396  Karmani Gregory           =  -1.10      305  |   -1.58 2985 |   +0.47 1125 |   -5.26 2074 |  Indiana St.
2397  Will Shortt               =  -1.10      181  |   -0.63 2310 |   -0.47 2155 |   -9.94 2521 |  Northern Ky.
2398  Nehemiah Turner           =  -1.10      154  |   -0.73 2390 |   -0.37 2060 |  -16.08 2923 |  Jacksonville
2399  Jalen Harper              =  -1.10      155  |   -0.09 1808 |   -1.01 2669 |   +2.60 1359 |  Rhode Island
2400  Makhai Valentine          =  -1.11      304  |   -0.98 2605 |   -0.13 1795 |   +8.01  879 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Brenden Moss              =  -1.11      145  |   -0.98 2609 |   -0.13 1796 |   -4.43 2007 |  Kent St.
2402  Sir Mohammed              =  -1.11      134  |   -1.06 2665 |   -0.05 1720 |   -3.87 1953 |  Penn
2403  Tony Duckett              =  -1.11      295  |   -0.19 1916 |   -0.92 2583 |   -6.66 2209 |  UC Riverside
2404  Tyler Thompson            =  -1.11      265  |   -0.85 2502 |   -0.26 1922 |  -11.67 2653 |  Montana
2405  Christopher Parker        =  -1.11      187  |   -2.46 3220 |   +1.35  443 |   -8.92 2425 |  South Carolina St.
2406  Noah Amenhauser           =  -1.11      231  |   +0.40 1289 |   -1.52 2982 |   -9.43 2475 |  Long Beach St.
2407  Dani Pounds               =  -1.12      199  |   -1.97 3132 |   +0.85  780 |  -10.99 2609 |  Louisiana
2408  Josh Baldwin              =  -1.12      277  |   -0.10 1815 |   -1.02 2674 |   -7.52 2290 |  William & Mary
2409  Ross Candelino            =  -1.12      439  |   -0.01 1700 |   -1.11 2743 |   -1.85 1762 |  Fresno St.
2410  Jordan Brathwaite         =  -1.12      297  |   -0.92 2560 |   -0.21 1870 |   -8.62 2400 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Harrison Pickett          =  -1.12      122  |   -1.55 2976 |   +0.42 1175 |  -34.87 3254 |  Ark.-Pine Bluff
2412  Blake Nettles             =  -1.13      202  |   -0.30 2013 |   -0.83 2510 |  -20.56 3090 |  Jackson St.
2413  Cameron Brown             =  -1.13      162  |   -0.66 2326 |   -0.47 2149 |  -11.69 2654 |  Little Rock
2414  Easton Reagan             =  -1.13      246  |   -1.36 2876 |   +0.23 1394 |   -7.96 2345 |  UC Riverside
2415  Justin Burns              =  -1.13      160  |   -0.77 2435 |   -0.36 2039 |   -0.81 1666 |  Drake
2416  Holden Pierre-Louis       =  -1.13      132  |   -1.11 2707 |   -0.03 1694 |  -17.85 3002 |  Quinnipiac
2417  David Wilson              =  -1.14      209  |   -1.33 2849 |   +0.19 1435 |   -9.40 2471 |  SIUE
2418  Ayomi Odetoyinbo          =  -1.14      112  |   -1.41 2908 |   +0.27 1348 |  -11.82 2668 |  Colgate
2419  Louis Bond                =  -1.14      463  |   +0.80  924 |   -1.93 3140 |   -4.76 2026 |  Northeastern
2420  Travis Torain             =  -1.14      372  |   +0.42 1266 |   -1.56 3009 |  -11.50 2639 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Leo Beath                 =  -1.14      288  |   +0.16 1532 |   -1.30 2872 |   -7.93 2340 |  UC San Diego
2422  Daquan Davis              =  -1.14      395  |   -0.87 2517 |   -0.27 1938 |  -12.68 2722 |  LIU
2423  Samuel Hincapie           =  -1.14      352  |   -0.05 1760 |   -1.09 2728 |   -7.09 2241 |  North Dakota
2424  Yohandry Ortiz            =  -1.15      150  |   -0.21 1938 |   -0.94 2599 |  -16.73 2952 |  LSU New Orleans
2425  Melakih Cunningham        =  -1.15      253  |   -0.21 1940 |   -0.94 2601 |  -10.92 2604 |  Missouri St.
2426  Tyler Kropp               =  -1.15      263  |   -1.87 3094 |   +0.72  897 |   -8.37 2375 |  Washington St.
2427  Miles Goodman             =  -1.15      124  |   -0.22 1942 |   -0.94 2604 |   -9.21 2448 |  UT Arlington
2428  Malachi Johnson           =  -1.15      305  |   -0.92 2564 |   -0.23 1903 |  -12.44 2709 |  Idaho St.
2429  Adrian Petkovic           =  -1.15      155  |   -0.79 2452 |   -0.37 2046 |   -3.86 1951 |  Drexel
2430  Stephen Osei              =  -1.16      125  |   -1.08 2678 |   -0.07 1740 |  -16.64 2947 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Cameron Love              =  -1.16      142  |   +0.24 1447 |   -1.40 2914 |   -2.76 1849 |  Kansas City
2432  Caleb Cameron             =  -1.16      391  |   -0.46 2166 |   -0.70 2388 |  -23.50 3157 |  Mississippi Val.
2433  ND Okafor                 =  -1.16      162  |   -1.42 2914 |   +0.26 1361 |   +2.94 1324 |  Mississippi St.
2434  Landyn Colyer             =  -1.16      218  |   -1.43 2918 |   +0.26 1362 |   -6.21 2167 |  Middle Tenn.
2435  Tomas Valentiny           =  -1.16      153  |   -1.71 3044 |   +0.54 1051 |   +1.29 1473 |  Stony Brook
2436  Casmir Chavis             =  -1.16      354  |   -1.84 3082 |   +0.67  934 |   -1.02 1688 |  North Texas
2437  Ray Adams                 =  -1.16      125  |   -0.25 1967 |   -0.92 2582 |   +2.95 1323 |  Seattle U
2438  Kaleb Siler               =  -1.17      206  |   -1.09 2691 |   -0.08 1746 |   -5.83 2135 |  Middle Tenn.
2439  Seifeldin Hendawy         =  -1.17      337  |   -0.13 1851 |   -1.05 2690 |  -10.59 2575 |  Winthrop
2440  Ian Smikle                =  -1.17      167  |   +0.02 1663 |   -1.19 2797 |  -10.97 2608 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Antoine Almuttar          =  -1.18      286  |   -0.54 2237 |   -0.63 2321 |   -7.51 2288 |  Northwestern St.
2442  Ousseynou Sambe           =  -1.18      158  |   -0.80 2460 |   -0.38 2061 |   -7.09 2242 |  UT Martin
2443  JT Rock                   =  -1.18      105  |   -0.31 2032 |   -0.87 2546 |   -7.83 2331 |  Kansas St.
2444  Brandon Hardy             =  -1.18      342  |   -0.24 1963 |   -0.94 2603 |   -6.76 2216 |  Grambling
2445  Kerrington Kiel           =  -1.18      327  |   -0.03 1734 |   -1.15 2768 |   -6.95 2231 |  Troy
2446  Franck Emmou              =  -1.19      347  |   -0.19 1908 |   -1.00 2651 |   -2.20 1803 |  Tarleton St.
2447  Alex Constanza            =  -1.19      189  |   +0.30 1385 |   -1.49 2974 |   +0.83 1532 |  Pepperdine
2448  Jace Posey                =  -1.19      330  |   +0.15 1535 |   -1.34 2886 |   -5.39 2091 |  UTRGV
2449  Jaelon Germany            =  -1.19      337  |   -0.90 2547 |   -0.29 1957 |  -11.64 2650 |  Holy Cross
2450  Lucas Scroggins           =  -1.20      181  |   -0.91 2551 |   -0.29 1955 |   +0.84 1530 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Sebastian Robinson        =  -1.20      215  |   +0.48 1193 |   -1.68 3060 |   -8.67 2405 |  A&M-Corpus Christi
2452  Martins Kilups            =  -1.20      143  |   +0.25 1439 |   -1.45 2949 |  -12.36 2699 |  Oral Roberts
2453  Hunter Te Ratana          =  -1.20      192  |   -1.09 2696 |   -0.11 1776 |  -18.14 3017 |  Mercyhurst
2454  Lewis Walker              =  -1.20      171  |   +0.63 1074 |   -1.83 3112 |   +0.94 1517 |  UCF
2455  Mateo Esmeraldo           =  -1.20      491  |   +0.23 1459 |   -1.43 2933 |   -8.80 2414 |  Lipscomb
2456  Gage Howard               =  -1.20      144  |   -0.87 2512 |   -0.34 2006 |  -13.94 2802 |  Loyola Maryland
2457  Ben Ndour                 =  -1.20      248  |   -2.47 3222 |   +1.27  485 |  -20.54 3089 |  Florida A&M
2458  Peter Da Cruz             =  -1.21      180  |   -1.85 3087 |   +0.64  956 |  -10.89 2603 |  Hampton
2459  Kenyon Aguino             =  -1.21      130  |   -1.22 2786 |   +0.01 1652 |  -14.11 2817 |  Montana
2460  Gavin Griffiths           =  -1.21      379  |   -0.19 1918 |   -1.02 2671 |   -2.27 1814 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Jaylen Peterson           =  -1.21      373  |   -0.65 2317 |   -0.56 2244 |   -9.39 2470 |  Presbyterian
2462  Shadrak Lasu              =  -1.21      196  |   -1.35 2866 |   +0.14 1498 |  -11.21 2622 |  Eastern Ky.
2463  Trey Pettigrew            =  -1.21      161  |   -1.14 2738 |   -0.07 1735 |  -16.88 2961 |  Morgan St.
2464  Hunter Vaughn             =  -1.21      175  |   -1.19 2771 |   -0.02 1684 |   -9.13 2441 |  Western Ill.
2465  Jaylon Johnson            =  -1.21      151  |   -1.36 2871 |   +0.14 1493 |  -12.30 2694 |  UNC Asheville
2466  Isaiah Brown              =  -1.22      121  |   +0.20 1481 |   -1.42 2929 |  -14.63 2850 |  North Florida
2467  Ja'Corey Lipkins          =  -1.22      293  |   -1.11 2712 |   -0.10 1772 |   -9.63 2492 |  UNC Asheville
2468  DeAndre Lewis             =  -1.22      171  |   -0.70 2370 |   -0.51 2197 |   -9.57 2489 |  Purdue Fort Wayne
2469  Jayden Cooper             =  -1.22      243  |   -1.35 2868 |   +0.13 1503 |   -3.28 1887 |  ETSU
2470  Anthony Finkley           =  -1.22      291  |   -1.01 2628 |   -0.21 1874 |   -7.04 2238 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Maurice Vassel            =  -1.22      148  |   -1.40 2900 |   +0.17 1463 |  -19.56 3059 |  N.C. Central
2472  Andre Mills               =  -1.22      252  |   -0.36 2079 |   -0.86 2542 |   +1.10 1494 |  Maryland
2473  Jaden Newell              =  -1.23      138  |   +0.12 1570 |   -1.34 2887 |  -22.38 3133 |  Jacksonville
2474  Omer Mayer                =  -1.23      173  |   -2.07 3160 |   +0.85  790 |   -0.89 1671 |  Purdue
2475  Treysen Eaglestaff        =  -1.23      201  |   -0.03 1733 |   -1.20 2801 |   -9.43 2474 |  UC San Diego
2476  Jonny Jordan Jr.          =  -1.23      353  |   -0.91 2556 |   -0.32 1980 |  -10.19 2542 |  Omaha
2477  Johann Pautsch            =  -1.23      174  |   -0.17 1886 |   -1.06 2709 |  -13.55 2777 |  Southern Ind.
2478  Aidan Braccia             =  -1.23      124  |   -0.82 2478 |   -0.41 2092 |   -5.24 2073 |  San Francisco
2479  Tristan Gross             =  -1.23      321  |   -1.67 3022 |   +0.44 1158 |   -8.86 2419 |  Radford
2480  Jack Medalie              =  -1.24      151  |   -1.09 2689 |   -0.15 1814 |  -13.53 2775 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Brandin Cummings          =  -1.24      159  |   -0.01 1708 |   -1.22 2822 |   -5.64 2117 |  Memphis
2482  Carson Smith              =  -1.24      115  |   +0.30 1382 |   -1.54 2992 |  -14.58 2848 |  North Dakota St.
2483  Sean Blake                =  -1.24      307  |   -1.34 2857 |   +0.10 1552 |   -9.26 2458 |  Ball St.
2484  Magnus Entenmann          =  -1.24      368  |   +0.59 1109 |   -1.83 3108 |  -16.34 2934 |  Stetson
2485  Jaylen Cross              =  -1.24      369  |   -0.19 1909 |   -1.05 2698 |   -5.06 2059 |  Coastal Carolina
2486  Roi Behar                 =  -1.24      333  |   -1.09 2688 |   -0.15 1818 |   -8.65 2402 |  Bryant
2487  Samuel Dada               =  -1.25      201  |   +0.19 1491 |   -1.44 2941 |  -10.33 2553 |  Western Caro.
2488  JaVar Daniel              =  -1.25      117  |   -0.36 2075 |   -0.89 2566 |  -10.07 2531 |  Tarleton St.
2489  Casey Jones               =  -1.25      146  |   -0.89 2539 |   -0.36 2028 |   -9.51 2482 |  Washington St.
2490  Garrett Shoemaker         =  -1.25      310  |   +1.07  713 |   -2.32 3210 |  -12.02 2682 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Jalen Kampen              =  -1.25      214  |   -0.36 2087 |   -0.88 2560 |  -11.34 2629 |  Central Mich.
2492  Amar Hot                  =  -1.25      149  |   +0.39 1302 |   -1.64 3048 |  -12.61 2720 |  East Texas A&M
2493  Drew Haffner              =  -1.25      163  |   -0.12 1843 |   -1.13 2759 |   -7.20 2253 |  Abilene Christian
2494  Stef van Bussel           =  -1.25      226  |   -0.89 2534 |   -0.36 2043 |   -5.38 2090 |  South Dakota
2495  Kevin Kearney             =  -1.25      133  |   -0.46 2165 |   -0.80 2476 |  -12.86 2732 |  Manhattan
2496  Eli Pippins               =  -1.25      344  |   -1.16 2750 |   -0.09 1761 |  -23.50 3156 |  Mississippi Val.
2497  T.J. Caldwell             =  -1.25      257  |   -0.06 1772 |   -1.19 2793 |   -3.12 1877 |  UAB
2498  D'Aundre Samuels          =  -1.26      259  |   -0.06 1765 |   -1.21 2809 |   -0.15 1616 |  Houston Christian
2499  Mambourou Mara            =  -1.27      226  |   +0.00 1681 |   -1.27 2851 |   +0.76 1538 |  Houston Christian
2500  Robert Cowherd            =  -1.27      257  |   -0.52 2224 |   -0.75 2426 |  -17.14 2969 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Cam Cole                  =  -1.27      306  |   -1.77 3060 |   +0.50 1096 |   -9.92 2518 |  Navy
2502  Jahni Summers             =  -1.27      337  |   -0.66 2335 |   -0.61 2290 |   -3.29 1888 |  South Dakota
2503  Cooper Kesler             =  -1.28      388  |   -0.28 1998 |   -1.00 2652 |   -8.04 2354 |  Lafayette
2504  Chris Morgan              =  -1.28      190  |   -0.78 2447 |   -0.50 2180 |  -10.35 2555 |  Purdue Fort Wayne
2505  Jael Martin               =  -1.28      242  |   -1.03 2639 |   -0.26 1921 |   -5.37 2088 |  CSUN
2506  Mark Brown                =  -1.29      320  |   -0.02 1713 |   -1.27 2849 |  -10.09 2533 |  Utah Tech
2507  Talon Todd                =  -1.29      117  |   +0.29 1395 |   -1.59 3014 |   -9.14 2442 |  Austin Peay
2508  Ray Cuevas                =  -1.29      219  |   -2.64 3233 |   +1.35  440 |   -6.10 2148 |  Brown
2509  Richie Rosa               =  -1.29      150  |   -1.34 2859 |   +0.05 1610 |  -18.42 3028 |  Rider
2510  Hayden Wood               =  -1.29      266  |   +0.11 1575 |   -1.41 2919 |  -14.50 2842 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Jack Karasinski           =  -1.29      295  |   -0.26 1973 |   -1.04 2685 |   -6.24 2171 |  Northwestern
2512  Mekhi Fitts               =  -1.30      286  |   -1.28 2819 |   -0.02 1687 |   -9.80 2507 |  Grambling
2513  Kyle Marshall             =  -1.30      120  |   -0.85 2495 |   -0.46 2142 |  -17.35 2981 |  Bucknell
2514  Daivion Traylor           =  -1.30      239  |   -0.31 2031 |   -0.99 2641 |  -13.08 2752 |  Western Ill.
2515  Josh Holloway             =  -1.31      163  |   -0.99 2616 |   -0.32 1979 |   -6.49 2193 |  Memphis
2516  Jacob Taylor              =  -1.31      398  |   -1.42 2916 |   +0.12 1530 |   -4.61 2018 |  Charleston So.
2517  Dawson Baker              =  -1.31      110  |   -1.14 2735 |   -0.17 1836 |   +5.41 1116 |  BYU
2518  N'famara Dabo             =  -1.31      338  |   -0.90 2550 |   -0.41 2088 |   -3.32 1893 |  Brown
2519  Alec Anigbata             =  -1.31      341  |   -1.44 2927 |   +0.13 1517 |   -1.25 1703 |  Utah
2520  Maxime Carrio             =  -1.31      133  |   -0.54 2233 |   -0.77 2459 |  -13.06 2750 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Omer Suljanovic           =  -1.31      143  |   +0.10 1584 |   -1.41 2920 |   -2.01 1785 |  UC Davis
2522  Jack Smiley               =  -1.31      328  |   -0.20 1928 |   -1.11 2741 |   -3.23 1882 |  Belmont
2523  Jon Carroll               =  -1.31      349  |   -0.59 2281 |   -0.72 2403 |   -1.88 1766 |  Drake
2524  Always Wright             =  -1.31      147  |   -0.05 1761 |   -1.26 2840 |  -10.10 2536 |  UTRGV
2525  Torrey Brooks Jr          =  -1.32      297  |   -0.67 2346 |   -0.65 2333 |   -9.43 2476 |  Monmouth
2526  Arius Alijosius           =  -1.32      295  |   -1.69 3032 |   +0.37 1219 |  -11.65 2651 |  Holy Cross
2527  Courtney Wallace          =  -1.32      263  |   -1.41 2910 |   +0.10 1558 |   -7.93 2341 |  Yale
2528  Christian Barnes          =  -1.32      126  |   -0.71 2377 |   -0.61 2293 |  -15.62 2897 |  South Carolina St.
2529  Michael Collins           =  -1.32      214  |   -0.25 1970 |   -1.07 2715 |   -2.35 1823 |  Lamar University
2530  RJ Smith                  =  -1.33      180  |   -1.44 2928 |   +0.12 1528 |   -9.64 2493 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Edir Ortiz                =  -1.33      229  |   -0.32 2040 |   -1.01 2662 |  -11.16 2617 |  Purdue Fort Wayne
2532  Jinup Dobuol              =  -1.34      144  |   -1.74 3052 |   +0.41 1188 |  -14.40 2838 |  Monmouth
2533  Cam McDaniels             =  -1.34      241  |   -0.33 2045 |   -1.01 2666 |   +2.31 1387 |  UTEP
2534  Cameron McNamee           =  -1.34      256  |   +0.64 1065 |   -1.99 3150 |   -3.96 1963 |  Dartmouth
2535  Najimi George             =  -1.34      125  |   -0.66 2328 |   -0.68 2374 |   -8.52 2388 |  Samford
2536  Alex Cotton               =  -1.34      262  |   -1.54 2967 |   +0.19 1436 |   -4.52 2013 |  Howard
2537  Brock Scholl              =  -1.35      145  |   -0.98 2602 |   -0.38 2066 |  -15.20 2875 |  Omaha
2538  Tanner Cuff               =  -1.36      228  |   -0.71 2376 |   -0.65 2336 |   +0.35 1578 |  Hawaii
2539  Makai Kvamme              =  -1.36      357  |   -0.40 2124 |   -0.95 2613 |  -10.77 2593 |  Western Ill.
2540  Ebenezer Ogoh             =  -1.36      118  |   -1.04 2647 |   -0.32 1985 |  -24.45 3169 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Rich Brisco               =  -1.36      291  |   -1.10 2701 |   -0.26 1926 |  -16.06 2920 |  Rider
2542  Deuce Jones               =  -1.36      351  |   -0.46 2169 |   -0.91 2574 |   -2.48 1830 |  UAB
2543  Saxton Simley             =  -1.37      177  |   -1.02 2636 |   -0.34 2012 |   -7.00 2235 |  N.C. A&T
2544  Villiam Garcia Adsten     =  -1.37      153  |   -1.97 3134 |   +0.60  994 |  -13.34 2766 |  Maine
2545  Babacar Sane              =  -1.37      148  |   -0.16 1878 |   -1.21 2816 |   +3.55 1274 |  St. John's (NY)
2546  SAM.SIMMONS               =  -1.37      134  |   -0.43 2140 |   -0.94 2607 |   -5.59 2111 |  Richmond
2547  Steven Reynolds III       =  -1.37      222  |   -1.13 2731 |   -0.24 1907 |  -10.27 2549 |  California Baptist
2548  Nasir Muhammad            =  -1.37      301  |   -1.34 2858 |   -0.03 1702 |   -4.37 1998 |  Delaware St.
2549  TRE.BLASSINGAME           =  -1.38      239  |   -1.19 2769 |   -0.18 1853 |   -8.02 2351 |  William & Mary
2550  PJ Farmer                 =  -1.38      214  |   -0.04 1740 |   -1.34 2884 |  -11.43 2634 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Chip Brunt                =  -1.38      108  |   -1.36 2877 |   -0.02 1682 |  -23.38 3153 |  Jackson St.
2552  Duane Thompson            =  -1.39      301  |   -0.74 2399 |   -0.65 2338 |   -9.17 2445 |  Bryant
2553  Clayton Everett, Jr       =  -1.39      153  |   -1.87 3093 |   +0.48 1117 |  -13.59 2782 |  South Carolina St.
2554  Yaniel Rivera             =  -1.39      292  |   -1.42 2915 |   +0.03 1626 |   -6.12 2150 |  Abilene Christian
2555  Cam Gillus                =  -1.40      460  |   -1.98 3137 |   +0.59 1012 |   -2.15 1799 |  Howard
2556  Chamberlain Burgess       =  -1.40      244  |   -0.81 2463 |   -0.59 2271 |  -14.58 2849 |  Weber St.
2557  Thomas Duchamp            =  -1.40      245  |   -1.48 2945 |   +0.08 1573 |  -12.94 2738 |  East Texas A&M
2558  Symon Ghai                =  -1.40      102  |   -0.73 2385 |   -0.67 2363 |  -15.86 2908 |  Northwestern
2559  Jaquan Johnson            =  -1.40      216  |   -0.88 2525 |   -0.52 2201 |   +6.48 1006 |  Iowa St.
2560  Dante Kearse              =  -1.40      266  |   -0.01 1703 |   -1.39 2910 |   -8.41 2377 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Kaiden Myers              =  -1.41      136  |   -0.34 2052 |   -1.07 2714 |   -3.96 1962 |  Rice
2562  Junior Sileu              =  -1.41      106  |   -0.85 2497 |   -0.56 2248 |  -19.66 3063 |  Nicholls
2563  Justin McCarter           =  -1.41      221  |   -0.51 2207 |   -0.91 2575 |  -10.58 2573 |  Eastern Ky.
2564  Samu Adler                =  -1.41      273  |   -1.42 2911 |   +0.01 1655 |   +1.77 1440 |  Butler
2565  Chris Walker              =  -1.41      329  |   -1.03 2642 |   -0.38 2069 |  -15.05 2867 |  Norfolk St.
2566  Misha Bednostin           =  -1.41      143  |   -1.62 3004 |   +0.21 1424 |  -14.29 2831 |  Lafayette
2567  Jordan Cain               =  -1.42      111  |   -1.91 3105 |   +0.49 1100 |  -13.81 2795 |  Western Ill.
2568  Luke Soden                =  -1.42      304  |   +0.31 1374 |   -1.73 3075 |  -10.95 2605 |  Bucknell
2569  Ollie Engen               =  -1.43      511  |   -1.21 2782 |   -0.22 1889 |   -8.06 2357 |  UAlbany
2570  Travelle Bryson           =  -1.43      163  |   -0.43 2144 |   -1.00 2653 |  -13.11 2754 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Ashton Williamson         =  -1.43      161  |   -1.17 2756 |   -0.26 1928 |  -14.05 2812 |  Purdue Fort Wayne
2572  Christian Jones           =  -1.44      371  |   -0.44 2154 |   -1.00 2649 |   -4.53 2014 |  UMass Lowell
2573  Brandon Arnold            =  -1.45      132  |   -1.54 2971 |   +0.09 1564 |  -11.18 2618 |  Marist
2574  Collin Kuhl               =  -1.45      250  |   +0.34 1345 |   -1.78 3089 |  -18.35 3025 |  Stetson
2575  Jamil Miller              =  -1.45      313  |   -0.88 2527 |   -0.57 2251 |  -11.97 2679 |  Eastern Wash.
2576  Davee Flowers             =  -1.45      166  |   -0.20 1922 |   -1.25 2834 |  -15.62 2896 |  Western Ill.
2577  Edouard Benoit            =  -1.45      272  |   -0.26 1975 |   -1.19 2791 |   -7.24 2261 |  Lehigh
2578  Abdullah Amzil            =  -1.45      199  |   -1.08 2683 |   -0.37 2047 |  -14.45 2841 |  Loyola Maryland
2579  Cian Medley               =  -1.45      405  |   -1.16 2745 |   -0.29 1962 |   -2.69 1843 |  East Carolina
2580  Junseok Yeo               =  -1.45      226  |   -2.08 3162 |   +0.63  971 |   +6.74  979 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Gabrielius Bubnys         =  -1.45      154  |   -0.04 1736 |   -1.42 2930 |   -8.84 2417 |  UT Martin
2582  Justin Menard             =  -1.46      248  |   -0.65 2322 |   -0.81 2488 |   -2.28 1815 |  Colorado St.
2583  Halon Rawlins             =  -1.46      271  |   -0.84 2491 |   -0.62 2309 |   -2.35 1822 |  Fairfield
2584  Mykolaus Ivanauskas       =  -1.46      151  |   -1.17 2755 |   -0.29 1956 |   -5.48 2095 |  NIU
2585  Jahki Howard              =  -1.46      311  |   +0.64 1066 |   -2.10 3172 |  -13.62 2786 |  LIU
2586  Elton Smith               =  -1.46      128  |   -0.81 2467 |   -0.65 2343 |   -8.45 2380 |  ETSU
2587  Andrew Urosevic           =  -1.46      102  |   -0.91 2552 |   -0.56 2239 |  -13.80 2794 |  Lehigh
2588  Xavier Abreu              =  -1.47      275  |   -0.27 1985 |   -1.20 2803 |   -3.41 1903 |  Col. of Charleston
2589  Quante Berry              =  -1.47      344  |   -0.19 1904 |   -1.28 2858 |   +1.10 1492 |  Lamar University
2590  Gianni Cobb               =  -1.47      315  |   -1.90 3103 |   +0.43 1171 |   -8.13 2362 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Antonio Shannon           =  -1.47      220  |   -0.26 1979 |   -1.21 2811 |   -8.60 2397 |  Grambling
2592  Roger Fabrega Urpina      =  -1.47      391  |   +0.00 1683 |   -1.48 2967 |   -1.51 1730 |  Fresno St.
2593  Jayden Wright             =  -1.48      255  |   -0.75 2407 |   -0.73 2406 |  -16.62 2944 |  Eastern Ill.
2594  Tom Beattie               =  -1.48      184  |   +0.01 1676 |   -1.49 2970 |   -9.76 2504 |  UC San Diego
2595  Langston Hackworth        =  -1.48      113  |   -0.64 2314 |   -0.84 2518 |  -15.51 2890 |  Presbyterian
2596  Trey Perry                =  -1.48      386  |   -0.92 2566 |   -0.56 2235 |   -6.40 2187 |  Coastal Carolina
2597  Larry Hughes II           =  -1.48      275  |   -1.67 3023 |   +0.19 1441 |  -10.19 2543 |  Sacramento St.
2598  Ryan Abelman              =  -1.48      331  |   +0.70 1009 |   -2.18 3190 |  -13.56 2778 |  Northern Ariz.
2599  Hermann Koffi             =  -1.48      119  |   -0.66 2324 |   -0.83 2509 |   -8.68 2407 |  App State
2600  De'Undrae Perteete        =  -1.49      198  |   -1.08 2674 |   -0.41 2094 |   -9.83 2511 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Dehrio McCaskill          =  -1.49      241  |   -0.96 2586 |   -0.53 2210 |   -8.49 2385 |  SIUE
2602  Kam Martin                =  -1.49      359  |   -0.32 2044 |   -1.16 2779 |   -6.89 2226 |  Denver
2603  Chris Lockett Jr.         =  -1.50      384  |   -0.27 1984 |   -1.23 2824 |   -5.86 2139 |  Jacksonville St.
2604  Iverson King              =  -1.50      179  |   -0.44 2147 |   -1.06 2707 |  -10.71 2589 |  Presbyterian
2605  Leandro Gysel             =  -1.50      308  |   -1.36 2873 |   -0.14 1804 |  -11.81 2666 |  Le Moyne
2606  Justin Payne              =  -1.50      109  |   -1.38 2888 |   -0.12 1793 |  -17.96 3006 |  Morehead St.
2607  Fontaine Williams, Jr.    =  -1.50      332  |   -1.05 2656 |   -0.45 2138 |  -12.72 2725 |  Southeast Mo. St.
2608  Malik Johnson             =  -1.51      114  |   -0.47 2180 |   -1.03 2682 |  -17.73 2999 |  Idaho St.
2609  Mateen Rafiq              =  -1.51      263  |   -0.37 2091 |   -1.15 2764 |   -3.56 1920 |  Cornell
2610  Lyndell Buckingham Jr.    =  -1.52      183  |   -0.31 2027 |   -1.21 2815 |  -20.63 3093 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Rashaad Williams          =  -1.52      275  |   -1.10 2705 |   -0.41 2099 |   -5.38 2089 |  Ga. Southern
2612  Miles Mitchell            =  -1.53      117  |   -1.69 3035 |   +0.17 1473 |  -18.09 3013 |  Norfolk St.
2613  Ethan Duncan              =  -1.53      241  |   -0.65 2319 |   -0.88 2554 |   -9.00 2428 |  California Baptist
2614  Isaiah Campbell-Finch     =  -1.53      180  |   -0.62 2304 |   -0.91 2576 |   -6.78 2221 |  Samford
2615  Reece Robinson            =  -1.53      181  |   +0.02 1658 |   -1.55 3004 |   -5.33 2082 |  North Texas
2616  Abdou Khadre Kébé         =  -1.53      392  |   -1.21 2784 |   -0.32 1983 |  -12.56 2717 |  Mount St. Mary's
2617  Marcus Banks              =  -1.53      312  |   -1.16 2749 |   -0.37 2054 |  -12.02 2681 |  The Citadel
2618  Dylan Anderson            =  -1.54      127  |   -0.76 2426 |   -0.77 2462 |  -21.68 3119 |  Northern Ariz.
2619  Jamias Ferere             =  -1.54      220  |   +0.66 1058 |   -2.19 3193 |  -17.18 2971 |  Gardner-Webb
2620  John Awoke                =  -1.54      156  |   -0.08 1797 |   -1.45 2957 |  -11.25 2624 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Michael Montano           =  -1.54      148  |   -0.44 2156 |   -1.10 2734 |  -18.28 3020 |  Southern Miss.
2622  Jerry Ashley Jr.          =  -1.54      281  |   -1.20 2772 |   -0.35 2016 |   -9.51 2483 |  Navy
2623  Bobby Cannon              =  -1.55      214  |   -0.73 2391 |   -0.82 2496 |  -28.20 3215 |  Alcorn
2624  Bukky Oboye               =  -1.55      221  |   -0.05 1754 |   -1.50 2976 |   +4.20 1222 |  Auburn
2625  Nate Guerengomba          =  -1.55      206  |   -0.03 1724 |   -1.53 2988 |  -17.65 2993 |  Quinnipiac
2626  Vasileious Pourlidas      =  -1.55      217  |   +0.78  934 |   -2.34 3215 |   -6.55 2200 |  N.C. A&T
2627  Mobi Ikegwuruka           =  -1.56      165  |   -0.39 2115 |   -1.16 2778 |  -10.78 2595 |  Troy
2628  Naas Cunningham           =  -1.56      254  |   -0.60 2294 |   -0.96 2617 |   -7.70 2309 |  Jacksonville St.
2629  Noah Collier              =  -1.56      287  |   -0.63 2308 |   -0.93 2597 |   -7.17 2249 |  La Salle
2630  Joe Hurlburt              =  -1.56      318  |   -0.01 1696 |   -1.55 3003 |  -12.88 2734 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Miikka Muurinen           =  -1.57      229  |   -0.16 1879 |   -1.40 2916 |   +4.57 1193 |  Arkansas
2632  Eddie Placer              =  -1.57      306  |   -0.03 1721 |   -1.55 2996 |   -7.58 2300 |  North Florida
2633  Ian Imegwu                =  -1.57      121  |   -0.69 2361 |   -0.88 2555 |   -9.26 2459 |  Cornell
2634  Parrish Edmond, Jr.       =  -1.58      210  |   +0.23 1460 |   -1.81 3102 |   -3.63 1925 |  Siena
2635  Doyel Cockrill III        =  -1.58      349  |   -1.00 2617 |   -0.59 2267 |  -11.78 2664 |  Nicholls
2636  Marcus Wilson             =  -1.59      276  |   -0.76 2429 |   -0.82 2502 |  -10.28 2550 |  Sacramento St.
2637  Yesan Warren              =  -1.59      157  |   -1.17 2752 |   -0.43 2112 |  -14.75 2855 |  Southern Ind.
2638  Antoine Shannon           =  -1.60      152  |   -0.95 2583 |   -0.64 2332 |  -14.44 2840 |  Grambling
2639  Will Mortimore            =  -1.60      152  |   +0.20 1483 |   -1.80 3101 |   -8.48 2383 |  Col. of Charleston
2640  Tyrese Lacey              =  -1.60      241  |   -0.36 2077 |   -1.25 2832 |  -10.08 2532 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Vinny Sigona              =  -1.61      261  |   -0.71 2374 |   -0.90 2573 |  -18.83 3039 |  Canisius
2642  Tycen McDaniels           =  -1.61      228  |   -0.81 2464 |   -0.80 2480 |   -9.03 2431 |  UT Arlington
2643  Dan Civello               =  -1.61      158  |   +0.02 1667 |   -1.62 3037 |   -7.84 2332 |  Dartmouth
2644  Armonii Benjamin          =  -1.61      105  |   -0.77 2438 |   -0.84 2514 |  -29.85 3232 |  Southern U.
2645  Parby Kabamba             =  -1.61      133  |   -0.46 2170 |   -1.15 2769 |  -13.02 2746 |  Radford
2646  Declan Ryan               =  -1.61      151  |   -0.48 2184 |   -1.13 2757 |  -18.55 3031 |  Holy Cross
2647  Latif Diouf               =  -1.61      255  |   -0.56 2247 |   -1.06 2705 |   -3.63 1928 |  Kent St.
2648  Ryan Tolliver             =  -1.62      206  |   -0.83 2487 |   -0.79 2466 |  -10.69 2588 |  Northern Ky.
2649  Clayton Mpiana            =  -1.63      177  |   -0.52 2225 |   -1.10 2738 |  -16.66 2948 |  Montana
2650  Darryl Simmons II         =  -1.63      111  |   -0.71 2373 |   -0.92 2585 |   -4.97 2049 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Kyle Grill                =  -1.63      155  |   -1.91 3107 |   +0.28 1338 |   -8.53 2391 |  Bradley
2652  Jordan Mathews            =  -1.63      181  |   -1.29 2830 |   -0.34 2005 |  -13.49 2770 |  Saint Peter's
2653  Zion Stanford             =  -1.63      348  |   -1.12 2722 |   -0.51 2192 |   -1.15 1699 |  Towson
2654  Gavin Welch               =  -1.63      318  |   -0.57 2258 |   -1.07 2711 |  -17.62 2992 |  Eastern Ill.
2655  Trevor Best               =  -1.63      343  |   -1.08 2673 |   -0.56 2236 |   -3.38 1899 |  East Carolina
2656  Daniil Glazkov            =  -1.63      113  |   -1.53 2963 |   -0.11 1779 |  -13.90 2799 |  Vermont
2657  Amont'e Allen-Johnson     =  -1.63      347  |   -0.24 1958 |   -1.39 2911 |  -10.75 2592 |  USC Upstate
2658  EJ King                   =  -1.63       99  |   -0.34 2053 |   -1.30 2871 |  -18.35 3024 |  North Ala.
2659  Omer Hamama               =  -1.63      162  |   -0.37 2097 |   -1.26 2839 |  -14.29 2832 |  Eastern Ky.
2660  Stephen Williams          =  -1.64      302  |   +0.16 1529 |   -1.80 3098 |   -6.13 2153 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Jess Esso Essis           =  -1.64      312  |   -0.82 2474 |   -0.82 2504 |  -11.52 2643 |  Cal Poly
2662  Wyatt Triestman           =  -1.64      150  |   -1.73 3046 |   +0.09 1570 |  -13.33 2765 |  Maine
2663  Rashaad Davis             =  -1.64      295  |   +0.02 1656 |   -1.67 3057 |  -15.09 2870 |  Southern Utah
2664  Alfredo Addesa            =  -1.64      109  |   -0.48 2190 |   -1.16 2776 |  -15.60 2894 |  Lehigh
2665  Jasir Rencher             =  -1.65      118  |   -1.08 2679 |   -0.56 2250 |   -5.63 2116 |  Washington
2666  Robbie Long III           =  -1.65      218  |   -1.37 2881 |   -0.28 1949 |  -12.32 2697 |  Loyola Maryland
2667  Greyson Uelmen            =  -1.66      359  |   -0.25 1968 |   -1.41 2921 |   -8.83 2415 |  UNI
2668  Jah'Likai King            =  -1.66      378  |   +0.41 1284 |   -2.07 3166 |   -9.25 2455 |  Little Rock
2669  Griffin Barrouk           =  -1.66      409  |   +0.98  777 |   -2.64 3244 |   -8.64 2401 |  Sacred Heart
2670  Daeshun Ruffin            =  -1.66      270  |   -2.05 3150 |   +0.39 1203 |  -25.31 3184 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  TJ.COPE                   =  -1.66      296  |   -1.45 2933 |   -0.21 1875 |   -7.51 2287 |  Tarleton St.
2672  Charles Barnes            =  -1.66      216  |   -0.71 2375 |   -0.96 2614 |  -11.90 2675 |  UNC Greensboro
2673  D'Andre Harrison          =  -1.66      207  |   -0.97 2593 |   -0.69 2385 |  -15.06 2869 |  Loyola Maryland
2674  Marquintez Dixon          =  -1.66      159  |   -0.91 2559 |   -0.75 2432 |  -21.78 3123 |  Alabama St.
2675  Camaren Sparrow           =  -1.66      379  |   -1.49 2950 |   -0.17 1834 |  -16.80 2958 |  Coppin St.
2676  Jayden Hastings           =  -1.67      104  |   -1.27 2818 |   -0.39 2077 |   -2.29 1817 |  Cincinnati
2677  Malek Archie              =  -1.67      133  |   -0.99 2614 |   -0.68 2369 |  -20.46 3086 |  Lindenwood
2678  Jeremiah Hammond          =  -1.67      211  |   +0.16 1533 |   -1.82 3106 |  -13.51 2772 |  Northern Colo.
2679  Clarence Payia            =  -1.67      115  |   -0.83 2482 |   -0.84 2522 |  -14.23 2827 |  Green Bay
2680  Kade Speckman             =  -1.67      127  |   -1.31 2844 |   -0.36 2029 |  -17.90 3003 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Joshua Ingram             =  -1.67      304  |   -0.29 2007 |   -1.38 2906 |   -7.82 2328 |  Lehigh
2682  Daniel Johnson            =  -1.67      310  |   -0.38 2100 |   -1.30 2870 |  -15.38 2882 |  Bethune-Cookman
2683  Zach Matulu               =  -1.68      334  |   -0.62 2303 |   -1.06 2704 |  -10.42 2560 |  UAlbany
2684  Mike Evbagharu            =  -1.68      275  |   -0.27 1982 |   -1.41 2923 |  -13.11 2755 |  North Ala.
2685  Hunter Caldwell           =  -1.68      230  |   -0.49 2193 |   -1.19 2792 |  -12.70 2724 |  Northern Colo.
2686  Spencer Elliott           =  -1.68      149  |   -1.12 2719 |   -0.56 2243 |   -2.04 1788 |  UNCW
2687  Matar Diop                =  -1.68      121  |   -1.03 2644 |   -0.65 2337 |  -20.42 3085 |  Lindenwood
2688  Logan Threatt             =  -1.68      151  |   -0.58 2271 |   -1.10 2735 |  -11.98 2680 |  Denver
2689  Sublime Gbiegba           =  -1.68      200  |   -0.22 1949 |   -1.46 2960 |   -8.98 2427 |  Vermont
2690  Yvens Paul                =  -1.68      188  |   -0.67 2348 |   -1.01 2663 |  -14.99 2863 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Brady Kennison            =  -1.69      110  |   -0.37 2096 |   -1.31 2878 |  -16.29 2932 |  Idaho
2692  Curtis Stinson Jr.        =  -1.69      282  |   -1.35 2863 |   -0.34 2011 |  -14.51 2844 |  Cleveland St.
2693  Ismail Habib              =  -1.69      438  |   -1.33 2850 |   -0.36 2033 |  -15.82 2905 |  UIW
2694  Damarion Bonds            =  -1.70      215  |   -0.94 2573 |   -0.75 2437 |  -21.00 3104 |  Alabama St.
2695  Caden Harris              =  -1.70      241  |   -0.83 2486 |   -0.87 2547 |  -13.67 2790 |  North Ala.
2696  Justin Redmond            =  -1.70      344  |   -0.52 2222 |   -1.18 2788 |  -12.54 2714 |  West Ga.
2697  Kjay Bradley              =  -1.70      316  |   -1.18 2766 |   -0.52 2200 |   -1.28 1706 |  CSU Bakersfield
2698  Nelson Lamizana           =  -1.70      101  |   -1.07 2671 |   -0.63 2320 |  -28.70 3219 |  Coppin St.
2699  Ahmed Nedal Abdelrahman   =  -1.71      194  |   -0.08 1798 |   -1.62 3036 |  -21.88 3126 |  Texas Southern
2700  Ryan Bewley               =  -1.71      223  |   -1.17 2758 |   -0.53 2216 |  -17.56 2989 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Marcus Eaves              =  -1.71      204  |   +0.56 1135 |   -2.26 3202 |  -14.10 2814 |  Southeast Mo. St.
2702  Isaiah Alexander          =  -1.71      362  |   -0.74 2397 |   -0.97 2625 |   -6.79 2222 |  West Florida
2703  Rokas Zilys               =  -1.71      204  |   -0.29 2010 |   -1.42 2926 |   -7.94 2342 |  VMI
2704  Fazl Oshodi               =  -1.72      179  |   -0.66 2327 |   -1.06 2706 |   -4.22 1987 |  Marshall
2705  Trey Simpson              =  -1.72      151  |   -1.58 2987 |   -0.15 1812 |   -7.97 2346 |  Kennesaw St.
2706  Jalik Dunkley             =  -1.73      310  |   -0.91 2555 |   -0.82 2492 |  -13.51 2771 |  Robert Morris
2707  Jaden Vance               =  -1.73      161  |   +0.09 1592 |   -1.82 3105 |  -13.61 2785 |  UC San Diego
2708  Semaj Carter              =  -1.73      118  |   -1.12 2725 |   -0.61 2291 |  -19.69 3065 |  Montana
2709  Kaan Onat                 =  -1.73      179  |   -1.25 2802 |   -0.48 2161 |   -7.33 2270 |  UT Martin
2710  Joven Dulay               =  -1.73      147  |   -0.44 2150 |   -1.29 2867 |  -15.70 2902 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Cam Estevez               =  -1.73      273  |   -1.69 3030 |   -0.04 1714 |  -19.51 3058 |  Wagner
2712  Derek Edmond              =  -1.73      366  |   -1.77 3058 |   +0.03 1623 |  -10.83 2597 |  USC Upstate
2713  Darius Carr               =  -1.73      143  |   -1.43 2923 |   -0.30 1967 |  -12.56 2718 |  UTRGV
2714  Andre Ngomabie            =  -1.73      162  |   -1.16 2746 |   -0.58 2258 |  -11.90 2674 |  South Carolina St.
2715  Bryce Eaton               =  -1.74      313  |   -1.92 3111 |   +0.19 1448 |   -9.31 2463 |  Saint Peter's
2716  SIMMMARTEN.SAADI          =  -1.74      167  |   -0.08 1796 |   -1.65 3052 |  -11.89 2673 |  Central Ark.
2717  Robert Hinton             =  -1.74      344  |   -0.70 2364 |   -1.04 2687 |  -11.51 2640 |  Harvard
2718  Jaylen Wharton            =  -1.74      127  |   -0.89 2538 |   -0.85 2529 |  -30.02 3234 |  Prairie View
2719  Matthew Hampton           =  -1.74      342  |   -0.95 2579 |   -0.79 2467 |   -0.49 1646 |  Chattanooga
2720  Tyler Wagner              =  -1.74      233  |   -0.62 2299 |   -1.13 2753 |  -11.83 2669 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Kyrell Shaw               =  -1.74      161  |   -0.26 1976 |   -1.48 2969 |  -14.14 2820 |  Morehead St.
2722  Miles Klapper             =  -1.74      331  |   +0.03 1648 |   -1.78 3088 |   -7.45 2281 |  Idaho
2723  Delyle Williams           =  -1.75      247  |   -0.88 2529 |   -0.87 2545 |  -21.72 3121 |  Jackson St.
2724  Kenneth Chime             =  -1.75      344  |   -0.32 2039 |   -1.44 2939 |  -13.59 2781 |  West Ga.
2725  Camarion Bead             =  -1.76      117  |   -0.98 2612 |   -0.77 2458 |  -16.01 2914 |  Central Ark.
2726  Erik Oliver-Bush          =  -1.76      303  |   -2.96 3249 |   +1.20  527 |   -7.54 2293 |  New Hampshire
2727  Michael Parrotta          =  -1.76      166  |   -1.31 2841 |   -0.45 2134 |  -16.05 2916 |  Quinnipiac
2728  Jalen Calloway            =  -1.76      281  |   -0.45 2161 |   -1.31 2877 |  -16.26 2931 |  Eastern Ill.
2729  Kayden Fish               =  -1.76      144  |   -0.32 2037 |   -1.44 2947 |   -8.93 2426 |  Belmont
2730  Drew Harris               =  -1.77      319  |   -1.39 2894 |   -0.38 2067 |   -4.27 1989 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  T'Johnn Brown             =  -1.77      136  |   -0.91 2553 |   -0.86 2538 |  -12.10 2687 |  UTRGV
2732  David Burnett             =  -1.77      321  |   -1.10 2699 |   -0.67 2362 |  -10.83 2598 |  Navy
2733  Trey Moss                 =  -1.77      217  |   +0.25 1432 |   -2.02 3159 |   -9.94 2522 |  La Salle
2734  Seth Brown                =  -1.77      315  |   -1.58 2991 |   -0.19 1856 |  -17.56 2990 |  Gardner-Webb
2735  Hussain Williams          =  -1.77      278  |   -1.48 2942 |   -0.29 1960 |  -18.00 3009 |  Coppin St.
2736  Rayzhon Bergersen         =  -1.77      161  |   -1.25 2801 |   -0.52 2199 |   +0.17 1588 |  Boise St.
2737  Bo Aldridge               =  -1.77      329  |   +0.35 1331 |   -2.12 3178 |  -11.52 2642 |  East Texas A&M
2738  Duor Duor                 =  -1.77      236  |   -1.17 2754 |   -0.60 2289 |  -18.66 3034 |  N.C. Central
2739  Christian Winborne        =  -1.78      199  |   -0.36 2088 |   -1.41 2922 |  -12.40 2704 |  Nicholls
2740  Leroy Kelly IV            =  -1.78      368  |   -1.31 2840 |   -0.48 2158 |   -5.75 2130 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Jordan Blair              =  -1.78      139  |   -2.15 3179 |   +0.37 1227 |  -16.18 2925 |  Missouri St.
2742  Jaden Slaughter           =  -1.79      326  |   -0.55 2242 |   -1.24 2826 |  -10.09 2534 |  Sacred Heart
2743  Max Green                 =  -1.79      296  |   -0.94 2574 |   -0.85 2527 |   -3.73 1944 |  Col. of Charleston
2744  Sean Griffin              =  -1.79      149  |   -0.74 2400 |   -1.05 2700 |  -14.30 2833 |  Navy
2745  Melvin Bell Jr.           =  -1.79      415  |   +0.39 1303 |   -2.18 3189 |   -8.29 2367 |  North Dakota St.
2746  Nassim Mashhour           =  -1.79      440  |   +0.32 1368 |   -2.11 3174 |  -19.49 3057 |  Oakland
2747  Malik Olafioye            =  -1.80      162  |   -1.14 2736 |   -0.66 2350 |  -16.35 2935 |  Chicago St.
2748  Gustav Knudsen            =  -1.81      307  |   -1.55 2979 |   -0.25 1917 |   -0.52 1649 |  San Francisco
2749  K'Jei Parker              =  -1.81      180  |   -1.53 2965 |   -0.28 1950 |   -9.74 2500 |  Ball St.
2750  Evan Morton               =  -1.81      251  |   -0.94 2570 |   -0.88 2553 |  -14.34 2834 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Darius Kane               =  -1.81      261  |   -1.27 2814 |   -0.55 2225 |  -19.00 3046 |  N.C. Central
2752  Sadiku Ibine Ayo          =  -1.81      216  |   -0.74 2401 |   -1.08 2719 |   -8.53 2392 |  Iona
2753  Fidel Rotta               =  -1.82      260  |   -0.18 1896 |   -1.64 3047 |   -9.25 2456 |  Niagara
2754  Chris Tshibola            =  -1.82      281  |   -1.37 2887 |   -0.45 2124 |   -8.57 2393 |  Lehigh
2755  Jackson Furman            =  -1.82      363  |   -1.08 2672 |   -0.75 2424 |  -12.77 2728 |  Southeastern La.
2756  Uchenna Amene             =  -1.82      104  |   -1.28 2824 |   -0.54 2222 |  -18.91 3044 |  Central Mich.
2757  Aidan Losiewicz           =  -1.83      165  |   -0.23 1953 |   -1.60 3022 |  -15.01 2865 |  New Haven
2758  Matheo Coffi              =  -1.83      364  |   -1.25 2800 |   -0.58 2262 |  -11.77 2663 |  NJIT
2759  Andrew Crawford           =  -1.83      275  |   -0.97 2596 |   -0.85 2534 |  -13.42 2769 |  Northern Colo.
2760  Mohamed Diakite           =  -1.83      389  |   +0.17 1521 |   -1.99 3152 |  -10.97 2607 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Anastasios Rozakeas       =  -1.83      161  |   -2.01 3142 |   +0.18 1456 |  -16.94 2963 |  Mount St. Mary's
2762  Brady Loughlin            =  -1.83      321  |   -1.48 2944 |   -0.35 2020 |   -4.61 2019 |  Brown
2763  Andrej Acimovic           =  -1.83      219  |   -0.58 2266 |   -1.25 2837 |  -13.68 2791 |  Missouri St.
2764  Taj Bryant                =  -1.84      289  |   -2.95 3248 |   +1.11  607 |  -17.27 2977 |  Wagner
2765  David Simonovic           =  -1.84      226  |   -0.17 1890 |   -1.67 3058 |   -7.53 2291 |  Drexel
2766  Brandon McCreesh          =  -1.84      397  |   -1.69 3037 |   -0.15 1816 |  -17.23 2976 |  UIW
2767  Zion Wilburn              =  -1.85      153  |   -0.92 2562 |   -0.93 2598 |   -6.87 2224 |  Georgia St.
2768  Jasteven Walker           =  -1.85      147  |   -2.03 3148 |   +0.18 1453 |  -23.59 3158 |  Alabama St.
2769  Eze Wali                  =  -1.86      286  |   -0.03 1727 |   -1.83 3110 |   -8.85 2418 |  West Florida
2770  Noah Shelby               =  -1.86      313  |   +0.07 1615 |   -1.92 3134 |   -7.35 2273 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Qadir Martin              =  -1.86      176  |   -0.52 2221 |   -1.34 2885 |   -7.48 2284 |  Fairfield
2772  Ahmad Torrence            =  -1.86      130  |   -1.59 2996 |   -0.27 1930 |  -20.63 3094 |  Norfolk St.
2773  Reece Hagy                =  -1.87      105  |   -1.26 2806 |   -0.61 2297 |  -13.03 2747 |  IU Indy
2774  Jeremy Nyakundi           =  -1.87      104  |   -1.47 2936 |   -0.40 2086 |  -35.03 3255 |  Ark.-Pine Bluff
2775  Isaiah Dorceus            =  -1.87      180  |   -1.11 2709 |   -0.76 2452 |  -20.02 3076 |  Milwaukee
2776  Keith Richard             =  -1.87      367  |   -1.84 3084 |   -0.03 1700 |  -13.96 2805 |  Morgan St.
2777  Phoenix Gill              =  -1.88      253  |   -1.42 2913 |   -0.45 2136 |   -9.15 2444 |  Northwestern
2778  Jayden Williams           =  -1.88      349  |   -1.61 3000 |   -0.27 1937 |  -12.59 2719 |  Bucknell
2779  Gavin Headings            =  -1.88      144  |   -0.36 2073 |   -1.53 2989 |  -18.34 3023 |  Cleveland St.
2780  Vasean Allette            =  -1.89      247  |   -1.02 2637 |   -0.86 2537 |  -16.05 2918 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Cam Ryans                 =  -1.89      334  |   -1.23 2792 |   -0.66 2352 |   -7.54 2297 |  Austin Peay
2782  Jacob Wassler             =  -1.89      306  |   -0.06 1774 |   -1.82 3107 |   -9.76 2503 |  Bellarmine
2783  Quincy Allen              =  -1.89      347  |   -0.79 2455 |   -1.10 2733 |  -13.38 2768 |  Southeastern La.
2784  Jordyn Buchanan           =  -1.89      200  |   -1.68 3026 |   -0.21 1880 |   -7.41 2277 |  East Carolina
2785  Cameron Simpson           =  -1.90      165  |   -1.32 2845 |   -0.58 2261 |  -17.41 2983 |  Nicholls
2786  Dylan Warlick             =  -1.90      387  |   -0.36 2071 |   -1.54 2994 |  -15.75 2903 |  Weber St.
2787  Josiah Davis              =  -1.90      325  |   -1.54 2974 |   -0.36 2032 |   -5.78 2131 |  CSUN
2788  Mason Porter-Brown        =  -1.90      199  |   -1.08 2681 |   -0.82 2494 |   -9.24 2454 |  Fla. Atlantic
2789  Finley Sheridan           =  -1.90      112  |   -1.54 2970 |   -0.37 2045 |  -24.64 3173 |  Stetson
2790  Ben Eisendrath            =  -1.91      308  |   -0.95 2575 |   -0.96 2618 |  -11.70 2655 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Cam Lowe                  =  -1.91      334  |   +1.44  502 |   -3.35 3270 |   -9.44 2478 |  Wofford
2792  Brendan Johnson           =  -1.91      470  |   -1.11 2708 |   -0.80 2481 |  -17.70 2997 |  Coppin St.
2793  Wilguens Junior Exacte    =  -1.91      355  |   -0.97 2594 |   -0.94 2602 |  -14.20 2824 |  Mount St. Mary's
2794  Gio Sanford               =  -1.91      261  |   -1.59 2995 |   -0.32 1984 |  -14.26 2828 |  Southeastern La.
2795  Jake Lemelman             =  -1.92      442  |   -0.55 2238 |   -1.37 2902 |  -13.03 2748 |  Mercyhurst
2796  Max Gaspa                 =  -1.92      245  |   -1.12 2717 |   -0.80 2479 |   -8.32 2370 |  Bradley
2797  Lucius Gibson-Savadel     =  -1.92      323  |   -2.09 3165 |   +0.17 1467 |  -25.27 3182 |  UMES
2798  Aaron Bliss               =  -1.92      124  |   -0.66 2323 |   -1.27 2846 |  -19.70 3067 |  Utah Tech
2799  Kevin McCarthy            =  -1.93      204  |   -0.03 1728 |   -1.90 3131 |  -15.25 2877 |  Army West Point
2800  DaJohn Craig              =  -1.93      150  |   -1.20 2773 |   -0.73 2411 |  -12.96 2740 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Devin Brown               =  -1.93      176  |   -2.19 3187 |   +0.26 1359 |  -17.92 3005 |  Alabama A&M
2802  Ezenwa Nwakamma           =  -1.93      197  |   -0.56 2255 |   -1.37 2898 |  -15.58 2893 |  LSU New Orleans
2803  Emil Skytta               =  -1.93      155  |   -1.63 3007 |   -0.30 1969 |  -12.10 2686 |  Portland St.
2804  Cameron Wallace           =  -1.93      298  |   -0.21 1933 |   -1.72 3073 |  -11.75 2661 |  Southern Miss.
2805  Ethan Blackmon            =  -1.94      166  |   -1.95 3125 |   +0.01 1648 |   -7.32 2268 |  Louisiana Tech
2806  Cam Amboree               =  -1.94      219  |   +0.18 1506 |   -2.12 3179 |  -24.96 3178 |  Southern U.
2807  Jalyn Patterson           =  -1.95      352  |   -2.17 3185 |   +0.23 1401 |  -12.17 2690 |  USC Upstate
2808  Baasil Saunders           =  -1.95      289  |   -2.34 3209 |   +0.39 1201 |  -18.52 3030 |  Coppin St.
2809  Malachi Brown             =  -1.95      268  |   -1.41 2909 |   -0.54 2220 |  -11.96 2678 |  Western Caro.
2810  Raysean Johnson           =  -1.95      143  |   -1.35 2865 |   -0.60 2287 |  -18.61 3032 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Maguire Mitchell          =  -1.96      357  |   -1.89 3101 |   -0.06 1732 |  -10.10 2537 |  Indiana St.
2812  Marcus Hall               =  -1.96      421  |   +0.33 1349 |   -2.29 3207 |   -6.12 2151 |  Green Bay
2813  Kevin Stubblefield Jr     =  -1.96      251  |   -2.24 3194 |   +0.28 1337 |  -12.92 2737 |  Missouri St.
2814  Kameron Tinsley           =  -1.96      323  |   -0.61 2295 |   -1.35 2893 |   -3.31 1891 |  IU Indy
2815  JaJuan Nicholls           =  -1.96      219  |   -1.38 2890 |   -0.58 2264 |  -15.33 2879 |  Southern Utah
2816  Ky Pernell                =  -1.96      124  |   -0.40 2123 |   -1.56 3011 |   +0.93 1518 |  Texas St.
2817  Darrion Baker             =  -1.97      219  |   -1.56 2981 |   -0.40 2083 |  -10.77 2594 |  SIUE
2818  Hunter Adam               =  -1.97      445  |   -0.35 2063 |   -1.62 3035 |   -7.20 2254 |  Portland
2819  Micah Davis               =  -1.97       99  |   -0.96 2590 |   -1.01 2661 |  -28.27 3216 |  Winthrop
2820  David Jevtic              =  -1.97      338  |   -0.21 1936 |   -1.76 3084 |  -13.30 2764 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  James Evans Jr.           =  -1.97      112  |   -2.21 3190 |   +0.24 1388 |  -18.94 3045 |  UC Riverside
2822  Sidi Gueye                =  -1.97      198  |   -0.10 1818 |   -1.87 3121 |   -4.72 2023 |  Santa Clara
2823  Dywane Chess              =  -1.97      330  |   -1.49 2949 |   -0.48 2162 |  -10.02 2527 |  Marist
2824  Cole Edelen               =  -1.98      145  |   -1.90 3104 |   -0.08 1747 |   -5.24 2072 |  Fairfield
2825  Dionte Neal               =  -1.99      328  |   -0.36 2081 |   -1.63 3039 |  -11.24 2623 |  UNC Greensboro
2826  Isaac Johnson             =  -1.99      163  |   -1.37 2882 |   -0.62 2304 |   -9.55 2486 |  Manhattan
2827  Kaden Brown               =  -1.99      300  |   -1.94 3118 |   -0.05 1722 |  -12.78 2731 |  Southern Ind.
2828  Nathan Amoran             =  -1.99      270  |   -1.58 2984 |   -0.42 2103 |  -15.01 2866 |  Idaho St.
2829  Riley Fox                 =  -1.99      326  |   -1.46 2934 |   -0.54 2217 |   -9.19 2447 |  Yale
2830  Ace Flagg                 =  -1.99      366  |   -1.58 2986 |   -0.42 2102 |  -10.60 2577 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Jaylen Robinson           =  -1.99      335  |   -0.80 2458 |   -1.19 2799 |   -9.19 2446 |  Sacred Heart
2832  Adam Boyd                 =  -2.00      313  |   -1.67 3021 |   -0.33 1992 |   -2.29 1818 |  Louisiana Tech
2833  Petar Ivancic             =  -2.00      143  |   -1.50 2954 |   -0.49 2175 |   -6.47 2190 |  CSU Bakersfield
2834  Nedas Cholevinskas        =  -2.01      106  |   -1.11 2713 |   -0.89 2570 |  -19.42 3054 |  Quinnipiac
2835  Myles Parker              =  -2.01      169  |   -1.79 3066 |   -0.22 1894 |  -11.27 2626 |  Marist
2836  Caleb Crawford            =  -2.02      206  |   -0.50 2204 |   -1.51 2981 |  -11.88 2672 |  Maine
2837  Terrence Hampton Jr.      =  -2.02      201  |   -1.09 2687 |   -0.93 2596 |  -22.93 3145 |  Alabama St.
2838  Tsvet Sotirov             =  -2.02      117  |   -0.90 2546 |   -1.12 2749 |  -14.02 2808 |  Ga. Southern
2839  Luke Hunger               =  -2.03      220  |   +0.06 1626 |   -2.08 3168 |   +0.84 1529 |  Boston College
2840  Kedrick Osby              =  -2.03      310  |   -0.87 2513 |   -1.16 2777 |  -13.77 2793 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Tanner Thomas             =  -2.03      307  |   -1.41 2905 |   -0.62 2308 |  -10.54 2565 |  Hofstra
2842  Jaxon Olvera              =  -2.03      414  |   -1.37 2884 |   -0.66 2347 |   -7.43 2279 |  Portland
2843  Trevion LaBeaux           =  -2.03      199  |   +0.17 1515 |   -2.20 3195 |   -5.69 2126 |  Western Ky.
2844  Greg Grays Jr.            =  -2.04      133  |   -0.98 2600 |   -1.06 2710 |  -21.75 3122 |  Detroit Mercy
2845  Andrija Radojevic         =  -2.04      137  |   -0.49 2198 |   -1.55 2997 |  -17.22 2975 |  North Dakota
2846  Kaleb Myers               =  -2.04       99  |   -1.62 3006 |   -0.42 2105 |  -21.33 3111 |  New Hampshire
2847  KJ Garris Jr              =  -2.05      278  |   -0.35 2060 |   -1.70 3066 |  -16.82 2959 |  Robert Morris
2848  Jacob Huggins             =  -2.05      209  |   -0.89 2537 |   -1.16 2774 |   -7.32 2266 |  Princeton
2849  Austin Ball               =  -2.06      231  |   -1.69 3033 |   -0.37 2049 |  -12.99 2744 |  Eastern Ky.
2850  Ty Tabales                =  -2.06      269  |   -0.51 2211 |   -1.55 3002 |  -11.33 2628 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Macarhy Morris            =  -2.07      366  |   -0.82 2477 |   -1.24 2829 |  -14.55 2846 |  Idaho St.
2852  Tim Walker                =  -2.07      251  |   -1.89 3102 |   -0.17 1839 |  -13.85 2796 |  New Haven
2853  Desmond Williams          =  -2.07      114  |   -1.39 2898 |   -0.67 2366 |  -13.57 2780 |  South Alabama
2854  All Wright                =  -2.07      350  |   -0.78 2449 |   -1.29 2860 |   -3.46 1910 |  LMU (CA)
2855  Derrian Ford              =  -2.08      394  |   -0.06 1763 |   -2.02 3158 |   -3.70 1938 |  Temple
2856  David Simon               =  -2.08      157  |   -1.15 2740 |   -0.93 2595 |  -19.47 3056 |  West Ga.
2857  Mike Loughnane            =  -2.08      418  |   -0.56 2253 |   -1.52 2984 |   -6.38 2182 |  Northeastern
2858  Jalen StClair             =  -2.08      146  |   -1.66 3017 |   -0.42 2110 |  -11.20 2621 |  Delaware St.
2859  Christian Thompson        =  -2.08      161  |   -1.82 3077 |   -0.26 1927 |  -17.19 2972 |  Missouri St.
2860  Abdou Yadd                =  -2.08      267  |   -0.67 2341 |   -1.42 2927 |  -13.05 2749 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Kyle Morgan               =  -2.09      250  |   -0.87 2520 |   -1.21 2818 |  -13.92 2800 |  Winthrop
2862  Isaac Ondekane            =  -2.09      245  |   -0.69 2358 |   -1.40 2912 |  -14.87 2858 |  Omaha
2863  Keon Mitchell             =  -2.09      156  |   -1.58 2988 |   -0.51 2193 |  -22.60 3138 |  Norfolk St.
2864  Jon Mani                  =  -2.09      286  |   -1.99 3138 |   -0.10 1775 |  -12.43 2707 |  UNC Greensboro
2865  Dylan Veillette           =  -2.09      116  |   -0.85 2499 |   -1.25 2831 |  -17.49 2986 |  Merrimack
2866  Tamaje Izuagbe            =  -2.09      165  |   -0.21 1932 |   -1.89 3127 |  -12.41 2705 |  Purdue Fort Wayne
2867  Landren Blocker           =  -2.09      165  |   -1.47 2939 |   -0.62 2310 |  -19.69 3066 |  Southeast Mo. St.
2868  Andre Wright Jr.          =  -2.10      427  |   -0.74 2398 |   -1.37 2897 |   -7.80 2325 |  Campbell
2869  Redd Thompson Jr.         =  -2.10      403  |   -1.12 2714 |   -0.99 2638 |  -13.60 2784 |  Mount St. Mary's
2870  Diego Roman               =  -2.11      237  |   -1.63 3010 |   -0.48 2165 |   -8.83 2416 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Jean Paul Ndong           =  -2.11      132  |   -1.03 2638 |   -1.09 2727 |  -20.89 3102 |  UMBC
2872  Truman Byrne              =  -2.12      300  |   -0.73 2392 |   -1.39 2909 |  -14.65 2851 |  Lipscomb
2873  Deshawn Jean-Charles      =  -2.12      232  |   -0.89 2532 |   -1.23 2825 |  -17.98 3007 |  LIU
2874  Emmett Marquardt          =  -2.12      309  |   -1.37 2886 |   -0.75 2423 |  -13.12 2757 |  Eastern Wash.
2875  Rajan Roberts             =  -2.12      170  |   -0.82 2473 |   -1.31 2874 |   -3.40 1902 |  Valparaiso
2876  Je'kel Cotton             =  -2.12      126  |   +0.05 1633 |   -2.17 3188 |  -22.74 3141 |  Detroit Mercy
2877  Jordan Wright             =  -2.13      101  |   -1.82 3078 |   -0.31 1970 |  -12.26 2693 |  Eastern Mich.
2878  DJ Davis                  =  -2.13      173  |   -0.98 2606 |   -1.15 2766 |  -27.09 3206 |  Jackson St.
2879  Victor Vanderstraeten     =  -2.13      445  |   -1.15 2743 |   -0.98 2628 |  -12.50 2711 |  NJIT
2880  KJ Tenner                 =  -2.13      345  |   -0.59 2288 |   -1.54 2993 |   -7.32 2267 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Cal Furnish               =  -2.13      289  |   -0.78 2444 |   -1.36 2894 |  -10.59 2576 |  Oral Roberts
2882  Cayden Ward               =  -2.14      209  |   +0.23 1458 |   -2.36 3217 |  -17.20 2973 |  Cal Poly
2883  Darren Williams           =  -2.14      286  |   -1.69 3031 |   -0.45 2131 |   -6.76 2218 |  FGCU
2884  Daniel Michelini-Jackson  =  -2.14      317  |   -1.09 2698 |   -1.05 2693 |   -8.42 2378 |  A&M-Corpus Christi
2885  Connor Dick               =  -2.14      104  |   -1.62 3003 |   -0.53 2206 |  -24.21 3168 |  Montana
2886  Jasiah Cannady            =  -2.15      327  |   -1.70 3041 |   -0.45 2132 |   -6.74 2214 |  UMass Lowell
2887  Niko Bundalo              =  -2.15      195  |   -0.89 2541 |   -1.25 2835 |  -12.97 2741 |  UT Arlington
2888  Alex Chaikin              =  -2.15      188  |   +0.50 1174 |   -2.65 3246 |  -13.92 2801 |  UC San Diego
2889  Wyatt Nausadis            =  -2.15      263  |   -1.68 3024 |   -0.47 2156 |   -8.52 2387 |  American
2890  Sayed Sayed               =  -2.15      142  |   -2.58 3230 |   +0.43 1160 |  -24.51 3172 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Jayden Joseph             =  -2.15      174  |   -1.76 3055 |   -0.39 2078 |  -25.05 3180 |  Florida A&M
2892  Josh Dixon                =  -2.15      230  |   +0.38 1306 |   -2.53 3238 |   -8.41 2376 |  Ga. Southern
2893  Miles Rose                =  -2.16      217  |   +0.82  909 |   -2.98 3264 |  -11.16 2616 |  UAlbany
2894  Jacob Daniels             =  -2.16      341  |   -0.70 2371 |   -1.45 2954 |   -8.14 2363 |  Wofford
2895  Kaden Rickard             =  -2.16      157  |   -1.10 2706 |   -1.05 2699 |   -5.28 2078 |  Kennesaw St.
2896  Isaiah Coleman            =  -2.16      190  |   +0.06 1622 |   -2.22 3199 |  -10.55 2569 |  UTSA
2897  Rontavious Blackshear     =  -2.16      151  |   -1.28 2821 |   -0.88 2556 |  -15.10 2871 |  Niagara
2898  Ace Meeks                 =  -2.16      191  |   -1.85 3088 |   -0.31 1976 |   -2.11 1794 |  James Madison
2899  Mark Lavrenov             =  -2.17      241  |   -1.96 3129 |   -0.21 1876 |  -12.10 2685 |  New Mexico St.
2900  Quaran McPherson          =  -2.17      182  |   -1.18 2763 |   -0.99 2647 |  -18.90 3043 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Aleksa Ristic             =  -2.17      187  |   -0.77 2436 |   -1.40 2915 |   -9.95 2524 |  Belmont
2902  Collin Tanner             =  -2.17      134  |   -1.18 2767 |   -0.99 2645 |   -7.70 2311 |  Richmond
2903  Daye Kaba                 =  -2.18      126  |   -0.78 2446 |   -1.40 2913 |  -18.13 3016 |  Wagner
2904  Xander Wedlow             =  -2.18      167  |   -1.59 2992 |   -0.59 2275 |  -23.60 3159 |  Texas Southern
2905  Isaiah Griffin            =  -2.18      350  |   -1.14 2734 |   -1.05 2691 |  -23.31 3150 |  UMES
2906  Dom Clay                  =  -2.19      221  |   -2.01 3141 |   -0.18 1845 |  -13.94 2804 |  Lindenwood
2907  Tyler Mrus                =  -2.19      321  |   -0.69 2356 |   -1.51 2978 |  -13.30 2763 |  The Citadel
2908  Elijah Kelly              =  -2.20      205  |   -2.16 3182 |   -0.04 1709 |   -8.86 2420 |  Longwood
2909  William Kassi             =  -2.20      176  |   -0.40 2121 |   -1.80 3097 |  -25.74 3191 |  Oakland
2910  Ja'Corey Robinson         =  -2.20      275  |   -2.12 3173 |   -0.09 1758 |  -12.08 2684 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Lohan Stephane Djiya      =  -2.21      189  |   -2.27 3199 |   +0.06 1595 |  -20.77 3098 |  Chicago St.
2912  Ziyade Ndancky            =  -2.21      225  |   -0.78 2443 |   -1.44 2940 |  -19.08 3049 |  ULM
2913  Corey Caulker             =  -2.22      292  |   -0.42 2132 |   -1.80 3099 |   -4.21 1986 |  FIU
2914  Mason Blackwood           =  -2.22      186  |   -0.91 2554 |   -1.31 2876 |   -4.03 1965 |  St. Bonaventure
2915  Akira Jacobs              =  -2.22      234  |   -0.70 2365 |   -1.52 2985 |   -1.79 1755 |  Fordham
2916  Anthony Breland           =  -2.22      212  |   -1.06 2667 |   -1.16 2775 |  -16.99 2964 |  Southern Utah
2917  Chandler Thomas           =  -2.22      118  |   -0.63 2311 |   -1.59 3019 |  -26.71 3204 |  N.C. Central
2918  Zoumana Traore            =  -2.23      303  |   -3.26 3260 |   +1.03  649 |  -13.53 2774 |  New Haven
2919  Keith McKnight            =  -2.23      374  |   -0.60 2291 |   -1.64 3045 |  -12.69 2723 |  Quinnipiac
2920  KJ Greene                 =  -2.23      432  |   -0.79 2454 |   -1.44 2943 |   -2.46 1828 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Tre Norman                =  -2.24      356  |   -0.97 2591 |   -1.27 2853 |  -17.45 2984 |  Milwaukee
2922  Mason Abittan             =  -2.24      295  |   -0.55 2244 |   -1.69 3063 |  -15.50 2889 |  Weber St.
2923  Ty Bevins                 =  -2.24      304  |   -0.31 2029 |   -1.93 3139 |  -17.66 2994 |  Rider
2924  Justyn Fernandez          =  -2.25      243  |   -1.43 2922 |   -0.82 2493 |   -5.58 2110 |  UAB
2925  Danilo Jovanovich         =  -2.25      371  |   +0.25 1438 |   -2.50 3232 |  -15.99 2912 |  Milwaukee
2926  Bradley Ballinger         =  -2.25      103  |   -0.32 2042 |   -1.93 3137 |  -21.80 3124 |  New Haven
2927  Davis Bynum               =  -2.25      169  |   -1.51 2957 |   -0.74 2417 |  -28.49 3217 |  Prairie View
2928  Iker Garmendia            =  -2.25      176  |   -1.52 2961 |   -0.73 2407 |  -13.12 2756 |  Elon
2929  Josh Pickett              =  -2.25      267  |   -2.39 3216 |   +0.13 1507 |  -16.00 2913 |  LIU
2930  Atuka Bakhtadze           =  -2.25      206  |   -0.85 2498 |   -1.41 2918 |   -7.23 2260 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Nasir Mann                =  -2.25      549  |   +0.46 1216 |   -2.71 3252 |   -5.85 2137 |  Queens (NC)
2932  Dylan Rowe                =  -2.25      194  |   -0.82 2475 |   -1.43 2936 |  -14.99 2864 |  Missouri St.
2933  Kam Wylie                 =  -2.25      144  |   -1.30 2834 |   -0.96 2616 |  -23.18 3147 |  Rider
2934  Darrae Goodwin            =  -2.25      383  |   -1.40 2899 |   -0.86 2536 |  -18.72 3035 |  UIW
2935  JJ Starling               =  -2.26      352  |   -1.81 3072 |   -0.44 2123 |   -8.61 2399 |  Buffalo
2936  Damone King               =  -2.26      271  |   -0.90 2545 |   -1.36 2895 |  -12.39 2703 |  Eastern Ky.
2937  Jack Sullivan             =  -2.26      260  |   -1.00 2620 |   -1.26 2841 |  -11.65 2652 |  Yale
2938  Coen Collier              =  -2.27      187  |   -2.50 3225 |   +0.23 1392 |  -15.66 2900 |  USC Upstate
2939  Tameron Ferguson          =  -2.27      392  |   -0.06 1767 |   -2.21 3196 |   +3.12 1310 |  Arkansas St.
2940  Josh Smith                =  -2.27      165  |   -0.66 2338 |   -1.61 3028 |   -3.82 1948 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Cham Okey                 =  -2.27      291  |   -0.64 2312 |   -1.63 3044 |  -14.41 2839 |  LSU New Orleans
2942  Cristian Sanon            =  -2.28      359  |   -0.83 2489 |   -1.44 2945 |  -18.40 3027 |  N.C. Central
2943  Will Fowler               =  -2.28      185  |   -1.94 3119 |   -0.34 2007 |  -20.72 3096 |  Canisius
2944  Yakhya Diop               =  -2.28      266  |   -1.62 3005 |   -0.66 2349 |  -14.29 2830 |  Mount St. Mary's
2945  Justas Stonkus            =  -2.28      297  |   -0.33 2051 |   -1.94 3145 |   -9.86 2513 |  California Baptist
2946  Jamari Piercy             =  -2.28      264  |   -1.83 3080 |   -0.45 2139 |  -19.72 3068 |  Coppin St.
2947  Shay Stephens             =  -2.29      255  |   -0.92 2561 |   -1.37 2904 |  -15.34 2880 |  Western Ill.
2948  Damien King               =  -2.29      219  |   -2.05 3152 |   -0.24 1909 |  -17.15 2970 |  Le Moyne
2949  Eddrin Bronson            =  -2.30      266  |   -1.43 2920 |   -0.87 2550 |  -13.35 2767 |  The Citadel
2950  Stephaun Walker           =  -2.30      287  |   -1.36 2869 |   -0.94 2609 |  -13.29 2762 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Raphel Laurent            =  -2.30      306  |   -1.17 2759 |   -1.13 2752 |  -12.16 2689 |  Central Conn. St.
2952  Samuele Miccoli           =  -2.30      381  |   -1.29 2828 |   -1.01 2664 |   -7.23 2259 |  Niagara
2953  Tyler Ringgold            =  -2.30      312  |   +0.10 1582 |   -2.40 3220 |   -4.39 2000 |  Tulane
2954  Christian Valarezo        =  -2.31      233  |   -0.56 2251 |   -1.75 3078 |  -11.39 2632 |  West Florida
2955  Mike Williams             =  -2.31      389  |   -2.32 3205 |   +0.01 1658 |  -24.77 3175 |  Jackson St.
2956  Jayden Thomas             =  -2.31      200  |   -0.94 2571 |   -1.37 2899 |  -20.12 3079 |  UIW
2957  Meechie White             =  -2.32      243  |   -0.46 2176 |   -1.85 3116 |  -14.26 2829 |  Indiana St.
2958  Xander Alarie             =  -2.32      199  |   -1.33 2847 |   -0.99 2639 |  -10.67 2584 |  Bradley
2959  Cameron Johnson           =  -2.32      282  |   -2.35 3213 |   +0.03 1627 |  -16.06 2919 |  Mercyhurst
2960  U-Mier Graham             =  -2.32      377  |   -1.80 3068 |   -0.52 2202 |  -11.57 2647 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Favour Aire               =  -2.32      112  |   -1.79 3064 |   -0.53 2215 |  -29.60 3229 |  Coppin St.
2962  Zion Pipkin               =  -2.32      250  |   -1.58 2990 |   -0.74 2418 |  -10.86 2602 |  Sam Houston
2963  Vophcy Prophete           =  -2.33      233  |   -0.66 2337 |   -1.66 3055 |  -18.01 3010 |  FDU
2964  Nick Richart              =  -2.33      146  |   -0.73 2393 |   -1.60 3025 |  -14.50 2843 |  California Baptist
2965  Jonas Zilinskas           =  -2.33      155  |   -0.51 2206 |   -1.83 3111 |  -16.47 2941 |  California Baptist
2966  Marsai Mason              =  -2.34      259  |   -2.34 3208 |   -0.00 1665 |  -13.60 2783 |  Lindenwood
2967  Sean Van Dorn Jr.         =  -2.34      171  |   +0.08 1606 |   -2.42 3223 |  -28.70 3220 |  Southern U.
2968  Narit Chotikavanic        =  -2.34      313  |   -0.85 2501 |   -1.49 2971 |   -3.71 1940 |  SFA
2969  AJ Dixon                  =  -2.34      113  |   -1.04 2650 |   -1.30 2873 |  -16.62 2945 |  Utah Valley
2970  Trey Brown                =  -2.35      292  |   -2.42 3217 |   +0.08 1577 |  -20.27 3081 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Armani Mighty             =  -2.35      110  |   -2.04 3149 |   -0.30 1968 |   -1.08 1691 |  Pittsburgh
2972  Riley Parker              =  -2.35      392  |   -1.68 3027 |   -0.66 2355 |   -8.67 2404 |  Portland
2973  Chase Dawson              =  -2.36      371  |   -0.32 2033 |   -2.04 3163 |   -9.52 2485 |  Morehead St.
2974  Ty Francis                =  -2.36      343  |   -2.48 3224 |   +0.12 1527 |  -12.37 2700 |  Le Moyne
2975  Danny Young               =  -2.38      232  |   -1.93 3113 |   -0.45 2127 |  -14.99 2862 |  New Haven
2976  Drey Carter               =  -2.38      265  |   -0.04 1749 |   -2.33 3213 |  -14.78 2856 |  North Ala.
2977  Mazi Mosley               =  -2.38      373  |   -1.50 2952 |   -0.89 2565 |   -3.93 1959 |  LMU (CA)
2978  Bobby Montgomery Jr.      =  -2.39      254  |   -2.73 3240 |   +0.34 1265 |  -10.22 2545 |  Binghamton
2979  Jaxson Whitaker           =  -2.39      318  |   +0.18 1501 |   -2.57 3242 |  -13.66 2789 |  Central Mich.
2980  Rocco Lamuno              =  -2.39      351  |   -1.59 2994 |   -0.80 2485 |  -13.00 2745 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Andrew Austin             =  -2.39      114  |   -1.80 3069 |   -0.60 2280 |  -26.43 3198 |  Eastern Ill.
2982  Logan Rodriguez           =  -2.39      116  |   -2.98 3250 |   +0.58 1018 |  -23.26 3149 |  Marist
2983  Josh Ibukunoluwa          =  -2.40      141  |   -2.13 3174 |   -0.28 1942 |  -15.67 2901 |  Bradley
2984  Ja'Caiden Cone            =  -2.41      126  |   -0.86 2507 |   -1.55 2998 |  -17.21 2974 |  South Carolina St.
2985  Khayri Dunn               =  -2.41      229  |   -0.04 1750 |   -2.37 3218 |  -16.06 2921 |  UNC Asheville
2986  Tybo Bailey               =  -2.42      197  |   -1.34 2853 |   -1.08 2718 |  -16.67 2949 |  Southeastern La.
2987  Xinyi Li                  =  -2.42      134  |   -1.34 2860 |   -1.07 2716 |  -25.58 3188 |  LIU
2988  Sean Morgan               =  -2.42      218  |   -0.32 2036 |   -2.10 3173 |  -20.87 3101 |  Stetson
2989  Nasir Whitlock            =  -2.42      288  |   -0.87 2511 |   -1.56 3006 |   -3.32 1894 |  Georgia Tech
2990  Manning Shareef           =  -2.43      179  |   -1.12 2723 |   -1.31 2875 |  -17.35 2982 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Jaiden Feroah             =  -2.43      359  |   -1.82 3075 |   -0.61 2295 |  -15.57 2892 |  Southern Utah
2992  Arman Madi                =  -2.43      164  |   -1.89 3100 |   -0.54 2223 |  -15.82 2906 |  Sacramento St.
2993  Jayden Moore              =  -2.43      260  |   -1.26 2810 |   -1.17 2783 |  -12.44 2708 |  North Dakota
2994  Devon Malcolm             =  -2.44      140  |   -3.34 3264 |   +0.90  755 |  -14.92 2861 |  UC Riverside
2995  Jeromy Davis              =  -2.44      288  |   -0.68 2353 |   -1.76 3083 |   -9.09 2437 |  Ga. Southern
2996  Christian Matos           =  -2.45      149  |   -0.91 2558 |   -1.53 2990 |   -9.72 2497 |  Chattanooga
2997  JR Bartelus               =  -2.45      226  |   -2.08 3161 |   -0.37 2053 |  -15.23 2876 |  North Florida
2998  Spence Sims               =  -2.45      387  |   -0.18 1903 |   -2.27 3203 |  -11.37 2631 |  Winthrop
2999  Luke Kearney              =  -2.46      184  |   -0.55 2241 |   -1.90 3133 |  -15.49 2888 |  Portland St.
3000  Jhace Johnson             =  -2.46      245  |   -1.89 3099 |   -0.57 2256 |  -14.67 2853 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Julius Gizzi              =  -2.46      183  |   -1.17 2760 |   -1.29 2861 |  -16.40 2938 |  Bellarmine
3002  Tuscan Onuoha             =  -2.47      113  |   -1.85 3089 |   -0.62 2303 |  -32.58 3242 |  Florida A&M
3003  Saxby Sunderland          =  -2.47      267  |   -0.92 2567 |   -1.55 3000 |  -29.11 3224 |  Alcorn
3004  Warren Marshall IV        =  -2.47      324  |   -0.73 2396 |   -1.74 3077 |  -20.76 3097 |  Oakland
3005  Eddie Cooke III           =  -2.48      245  |   -3.48 3268 |   +1.00  681 |  -17.56 2988 |  Robert Morris
3006  Davis Kern                =  -2.48      317  |   -0.45 2159 |   -2.03 3161 |   -1.60 1742 |  South Dakota St.
3007  Brett Wright              =  -2.48      210  |   -0.55 2243 |   -1.93 3138 |  -12.98 2743 |  Long Beach St.
3008  Geon Hutchins             =  -2.49      198  |   -2.01 3143 |   -0.47 2157 |  -14.55 2847 |  UNI
3009  Daniel Ntambwe            =  -2.49      201  |   -1.49 2947 |   -1.00 2654 |  -19.01 3047 |  Eastern Ill.
3010  Jinwoo Kim                =  -2.49      372  |   -1.01 2624 |   -1.48 2968 |  -11.26 2625 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Ibrahima Traore           =  -2.49      269  |   -2.15 3181 |   -0.34 2003 |  -14.37 2836 |  Morgan St.
3012  Josh Scott                =  -2.49      290  |   -1.60 2998 |   -0.89 2567 |  -12.92 2736 |  Lipscomb
3013  Nas Hart                  =  -2.49      262  |   -1.94 3121 |   -0.55 2232 |  -13.74 2792 |  Quinnipiac
3014  Jordan Skyers             =  -2.51      413  |   -0.95 2581 |   -1.56 3008 |  -15.95 2911 |  Norfolk St.
3015  Nigel Thomas              =  -2.51      130  |   -1.69 3039 |   -0.82 2497 |  -36.38 3257 |  Alcorn
3016  Caleb Middleton           =  -2.51      190  |   +0.30 1384 |   -2.81 3256 |  -14.02 2807 |  Coastal Carolina
3017  Devin Dinkins             =  -2.52      180  |   -1.65 3014 |   -0.87 2549 |   -9.98 2525 |  Delaware
3018  Matt Anglo                =  -2.52      207  |   -0.73 2389 |   -1.79 3093 |  -28.72 3221 |  Mississippi Val.
3019  Rocco Awad                =  -2.52      233  |   -2.85 3245 |   +0.33 1270 |  -17.61 2991 |  NJIT
3020  Elijah Crispin            =  -2.52      132  |   -2.48 3223 |   -0.04 1713 |  -22.56 3137 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  DeAndre Williams          =  -2.52      406  |   -0.77 2432 |   -1.75 3080 |  -11.54 2644 |  Maine
3022  Elijah Hernandez          =  -2.52      125  |   -1.91 3106 |   -0.61 2294 |  -41.18 3265 |  Ark.-Pine Bluff
3023  Levi Beckwith             =  -2.53      267  |   -1.54 2968 |   -0.99 2642 |  -26.34 3196 |  UMES
3024  Jamyron Keller            =  -2.54      290  |   -1.97 3131 |   -0.57 2254 |  -11.73 2660 |  Louisiana
3025  Luke Jungers              =  -2.54      275  |   -1.66 3020 |   -0.87 2551 |   -8.58 2394 |  Iona
3026  Jackson Seastrunk         =  -2.54      116  |   -0.84 2494 |   -1.70 3065 |  -18.32 3022 |  Bradley
3027  Ta'Zir Smith              =  -2.55      322  |   -1.91 3110 |   -0.63 2324 |  -15.14 2874 |  Robert Morris
3028  Trevor Hennig             =  -2.55      244  |   -1.44 2926 |   -1.11 2742 |   -6.13 2152 |  ETSU
3029  Justin Hinds              =  -2.55      162  |   -0.81 2471 |   -1.74 3076 |   -7.82 2330 |  Air Force
3030  Justin Jones              =  -2.55      272  |   -2.02 3146 |   -0.53 2208 |  -19.24 3051 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Jordan Muller             =  -2.55      332  |   -0.62 2301 |   -1.94 3141 |   -9.71 2496 |  California Baptist
3032  Pearse McGuinn            =  -2.55      106  |   -0.24 1964 |   -2.31 3208 |  -25.68 3189 |  Stonehill
3033  Quron Elliott             =  -2.56      317  |   -0.16 1881 |   -2.39 3219 |   -7.79 2324 |  Manhattan
3034  B.J. Davis-Ray            =  -2.56      388  |   -1.82 3076 |   -0.74 2422 |   -8.05 2355 |  Northern Ky.
3035  John Roland               =  -2.57      110  |   -1.22 2788 |   -1.35 2890 |  -23.23 3148 |  William & Mary
3036  Aaron Powell              =  -2.57      226  |   -1.84 3083 |   -0.73 2408 |  -18.13 3015 |  Weber St.
3037  Seth Hubbard              =  -2.57      328  |   -1.45 2932 |   -1.12 2747 |  -11.46 2636 |  Hampton
3038  Jalen Griffith            =  -2.57      163  |   -1.69 3036 |   -0.88 2558 |  -20.62 3092 |  Eastern Wash.
3039  Cade Orness               =  -2.57      167  |   -2.17 3184 |   -0.40 2081 |  -20.33 3084 |  Mount St. Mary's
3040  Assane Mbaye              =  -2.58      179  |   -2.00 3140 |   -0.58 2266 |  -30.14 3235 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Mooda Gittens             =  -2.59      177  |   -1.25 2804 |   -1.33 2881 |  -16.30 2933 |  Sacred Heart
3042  Clarence Massamba         =  -2.59      271  |   -1.64 3013 |   -0.95 2610 |   -4.13 1979 |  UC Davis
3043  Cornelius Robinson Jr.    =  -2.60      201  |   -1.34 2851 |   -1.26 2842 |  -16.50 2942 |  Hampton
3044  Miles Webb                =  -2.61      304  |   -0.66 2334 |   -1.94 3144 |  -14.88 2860 |  USC Upstate
3045  Jaden Smith               =  -2.61      188  |   -1.80 3070 |   -0.80 2486 |  -17.00 2965 |  Ball St.
3046  Joel Mokweza              =  -2.61      103  |   -0.76 2420 |   -1.86 3117 |  -39.52 3262 |  Florida A&M
3047  Jakai Sanders             =  -2.61      237  |   -1.96 3128 |   -0.65 2345 |  -18.07 3011 |  Monmouth
3048  Haki Muhammad II          =  -2.61      121  |   -0.96 2587 |   -1.65 3053 |  -27.21 3209 |  Southeastern La.
3049  Tai Hamilton              =  -2.62      110  |   -1.96 3130 |   -0.65 2342 |  -23.94 3165 |  Winthrop
3050  Dyllan Thompson           =  -2.62      171  |   -0.07 1787 |   -2.54 3240 |  -21.64 3118 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Jaden Zimmerman           =  -2.62      162  |   -0.91 2557 |   -1.71 3070 |   -4.19 1984 |  Grand Canyon
3052  Angel Montas Jr.          =  -2.62      295  |   -0.80 2456 |   -1.83 3109 |   -9.68 2494 |  Toledo
3053  Guzman Vasilic            =  -2.62      218  |   -1.13 2729 |   -1.49 2975 |  -16.38 2936 |  Cal Poly
3054  Xavier Spencer            =  -2.63      330  |   -2.14 3177 |   -0.48 2164 |  -12.51 2713 |  Lindenwood
3055  Chol Machot               =  -2.63      156  |   -1.97 3133 |   -0.66 2348 |   -6.47 2192 |  Georgetown
3056  Tafara Gapare             =  -2.64      369  |   -2.23 3192 |   -0.41 2097 |  -18.87 3041 |  Coppin St.
3057  Samuel Shoptaw            =  -2.65      207  |   -1.51 2958 |   -1.14 2760 |  -11.18 2619 |  South Alabama
3058  John St. Germain III      =  -2.66      150  |   -1.86 3092 |   -0.79 2469 |  -21.15 3108 |  Holy Cross
3059  JJ Kelly                  =  -2.66      273  |   -1.23 2795 |   -1.43 2931 |  -10.79 2596 |  UTSA
3060  Carlos Lopez              =  -2.66      124  |   -0.78 2442 |   -1.88 3124 |  -17.68 2995 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Paul McMillan IV          =  -2.66      271  |   -1.40 2903 |   -1.26 2838 |  -23.34 3151 |  Alabama St.
3062  Cole Farrell              =  -2.66      231  |   -1.82 3079 |   -0.84 2519 |  -13.64 2788 |  Niagara
3063  Caleb Williams            =  -2.66      272  |   -0.77 2440 |   -1.89 3126 |  -20.04 3077 |  Jacksonville
3064  Kieran Mullen             =  -2.67      173  |   -1.95 3124 |   -0.72 2396 |  -12.97 2742 |  Fla. Atlantic
3065  Chris Arias               =  -2.67      304  |   -0.40 2117 |   -2.27 3204 |  -10.26 2548 |  Wofford
3066  Oliver Spence             =  -2.67      153  |   -1.08 2676 |   -1.59 3017 |  -23.12 3146 |  Morgan St.
3067  Isaiah Barganier          =  -2.69      155  |   -2.06 3157 |   -0.63 2313 |  -27.87 3213 |  Alabama St.
3068  Titas Sargiunas           =  -2.69      426  |   -0.98 2607 |   -1.71 3069 |  -11.03 2610 |  Lipscomb
3069  Will Gerdes               =  -2.69      130  |   -1.26 2812 |   -1.43 2932 |  -20.86 3099 |  UNI
3070  Ryan Pettis               =  -2.70      173  |   -1.74 3050 |   -0.97 2620 |  -24.47 3171 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Sebastien Emenalo         =  -2.70      251  |   -1.69 3034 |   -1.01 2667 |  -17.72 2998 |  Loyola Maryland
3072  DJ Daniel                 =  -2.71      185  |   -1.25 2803 |   -1.46 2961 |  -19.67 3064 |  Gardner-Webb
3073  Tyler Jones               =  -2.72      438  |   -2.78 3243 |   +0.06 1590 |  -10.68 2585 |  UAlbany
3074  Darius Livingston         =  -2.72      370  |   -1.93 3116 |   -0.79 2464 |  -16.23 2929 |  Robert Morris
3075  Tanner Vogel              =  -2.72      233  |   -0.27 1990 |   -2.45 3227 |  -24.46 3170 |  Eastern Ill.
3076  Sano Rutatika             =  -2.73      268  |   -0.59 2280 |   -2.14 3185 |  -11.70 2656 |  West Florida
3077  Aris Rodriguez            =  -2.75      236  |   -1.22 2789 |   -1.53 2987 |  -15.76 2904 |  Utah Tech
3078  Daniel Thomas             =  -2.75      374  |   -1.35 2864 |   -1.41 2917 |  -12.65 2721 |  UNC Asheville
3079  Tayvion Tangiora          =  -2.77      163  |   -1.78 3062 |   -0.99 2648 |  -16.63 2946 |  Morehead St.
3080  Jaelyn Lee                =  -2.77      193  |   -0.56 2252 |   -2.21 3198 |  -30.35 3236 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Jalen Carruth             =  -2.77      135  |   -0.64 2315 |   -2.13 3181 |  -22.83 3142 |  Alabama A&M
3082  KyeRon Lindsay-Martin     =  -2.78      180  |   -0.32 2035 |   -2.46 3230 |  -11.12 2613 |  UAB
3083  Langston Reynolds         =  -2.78      328  |   -1.07 2669 |   -1.71 3071 |  -13.55 2776 |  Northern Colo.
3084  Darius Lopes              =  -2.78      337  |   -2.02 3145 |   -0.76 2445 |  -12.23 2692 |  Maine
3085  Jaylin Payne              =  -2.78      110  |   -1.93 3114 |   -0.85 2530 |  -14.15 2821 |  FIU
3086  Ewan Steele               =  -2.78      129  |   -2.11 3171 |   -0.67 2365 |  -25.30 3183 |  Stonehill
3087  Anthony Igiede            =  -2.78      405  |   -0.33 2049 |   -2.45 3229 |  -11.72 2659 |  Southern Miss.
3088  London Maiden             =  -2.79      234  |   -2.15 3180 |   -0.63 2323 |  -21.38 3114 |  Detroit Mercy
3089  Cahmai Crosby             =  -2.79      317  |   -1.79 3067 |   -1.00 2650 |  -15.37 2881 |  Omaha
3090  Augustine Ekwe            =  -2.80      378  |   -2.05 3151 |   -0.75 2429 |  -16.67 2950 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Cole Kirouac              =  -2.80      146  |   -2.13 3175 |   -0.67 2359 |   -9.30 2462 |  Georgia Tech
3092  Justin Page               =  -2.80      239  |   -0.28 1996 |   -2.52 3236 |  -27.40 3210 |  Southern U.
3093  Keziah Ekissi             =  -2.81      243  |   -1.21 2783 |   -1.60 3023 |   -9.13 2439 |  CSUN
3094  Dramane Camara            =  -2.81      265  |   -1.02 2634 |   -1.79 3092 |  -19.23 3050 |  Norfolk St.
3095  Jamai Felt                =  -2.81      169  |   -1.73 3047 |   -1.08 2723 |  -17.98 3008 |  Little Rock
3096  Jamie Phillips Jr.        =  -2.81      348  |   -0.03 1723 |   -2.79 3255 |  -18.36 3026 |  Jacksonville
3097  Tyler Weaver              =  -2.82      133  |   -1.71 3043 |   -1.12 2745 |  -16.53 2943 |  Utah Valley
3098  Willie Foster             =  -2.83      242  |   -1.54 2972 |   -1.29 2865 |  -14.36 2835 |  Northern Ky.
3099  Jordan Pennick            =  -2.84      345  |   -1.31 2843 |   -1.52 2986 |  -10.16 2541 |  Navy
3100  Chase Rawlins             =  -2.84      250  |   -2.28 3202 |   -0.56 2249 |   -5.10 2064 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Jason Kimbrough Jr.       =  -2.85      347  |   -0.99 2613 |   -1.87 3120 |  -21.71 3120 |  Texas Southern
3102  Jayme Mitchell Jr.        =  -2.85      167  |   -2.57 3229 |   -0.28 1947 |  -18.64 3033 |  Hampton
3103  Bahsil Laster             =  -2.86      396  |   -1.26 2813 |   -1.59 3018 |  -16.74 2954 |  Norfolk St.
3104  Jayden Mott               =  -2.86      174  |   -2.24 3195 |   -0.62 2301 |  -19.96 3074 |  Central Conn. St.
3105  Alphonzo Billups III      =  -2.87      412  |   -1.22 2790 |   -1.65 3049 |   -5.30 2080 |  Longwood
3106  Jovan Ristic              =  -2.88      292  |   -2.35 3212 |   -0.53 2214 |  -16.42 2940 |  UMBC
3107  Josiah Dunham             =  -2.89      200  |   -1.59 2997 |   -1.30 2869 |  -18.82 3038 |  Southern Ind.
3108  Adam Tokpah               =  -2.90      201  |   -2.87 3247 |   -0.03 1704 |  -33.31 3248 |  Alcorn
3109  Ryan Archey               =  -2.90      192  |   -1.55 2978 |   -1.35 2892 |  -23.80 3161 |  N.C. Central
3110  Khalil Williams           =  -2.91      326  |   -1.96 3127 |   -0.95 2611 |  -13.86 2798 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Aaron Davis               =  -2.91      200  |   -2.35 3211 |   -0.56 2245 |  -16.67 2951 |  Hampton
3112  Jah-Mel Bruce             =  -2.91      185  |   -1.30 2835 |   -1.62 3032 |  -20.28 3082 |  Nicholls
3113  James Graham              =  -2.91      338  |   -1.91 3109 |   -1.00 2656 |  -14.11 2816 |  Alabama A&M
3114  Tristen Wilson            =  -2.92      371  |   -2.26 3198 |   -0.66 2351 |  -15.42 2884 |  Holy Cross
3115  Joshua DeCady             =  -2.92      323  |   -1.38 2889 |   -1.55 2999 |  -11.63 2649 |  Hofstra
3116  Bryce James               =  -2.92      108  |   -0.65 2318 |   -2.27 3205 |   -3.27 1886 |  Arizona
3117  Mark Butler               =  -2.93      310  |   -1.27 2815 |   -1.67 3056 |  -20.33 3083 |  Rider
3118  Jalen Reed                =  -2.94      101  |   -2.16 3183 |   -0.78 2463 |  -11.15 2614 |  Michigan
3119  Jude Haigh                =  -2.94      149  |   -1.73 3048 |   -1.21 2814 |  -22.55 3136 |  Holy Cross
3120  Anton Safin               =  -2.95      112  |   -1.68 3029 |   -1.26 2843 |  -23.45 3155 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Josiah Coleman            =  -2.96      341  |   -4.14 3273 |   +1.19  542 |   -9.72 2498 |  New Hampshire
3122  James Dyson-Merwe         =  -2.96      104  |   -1.24 2798 |   -1.72 3074 |  -21.43 3115 |  Evansville
3123  Aaron Hall                =  -2.97      121  |   -2.35 3210 |   -0.62 2306 |  -34.38 3251 |  Southern U.
3124  Jackson Skipper           =  -2.98      220  |   -1.37 2883 |   -1.61 3029 |  -21.61 3117 |  Gardner-Webb
3125  Ayden Carter              =  -2.99      243  |   -0.98 2603 |   -2.01 3156 |  -20.87 3100 |  Detroit Mercy
3126  Deandre Jones             =  -2.99      198  |   -2.19 3186 |   -0.80 2478 |  -22.91 3144 |  Cleveland St.
3127  Devon Arlington           =  -3.02      291  |   -2.98 3251 |   -0.03 1703 |  -15.82 2907 |  Stonehill
3128  Cortez Graham-Howard      =  -3.03      136  |   -1.58 2989 |   -1.45 2952 |  -28.81 3222 |  North Ala.
3129  Joel Cwik                 =  -3.05      199  |   -2.07 3159 |   -0.98 2632 |  -22.66 3140 |  Winthrop
3130  Noah Limol                =  -3.05      143  |   -1.85 3085 |   -1.21 2810 |  -24.05 3167 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Teon Tindal               =  -3.06      183  |   -1.30 2833 |   -1.76 3082 |  -20.54 3088 |  South Carolina St.
3132  Ken Walker                =  -3.06      173  |   -1.10 2703 |   -1.96 3147 |  -18.15 3018 |  Saint Peter's
3133  Jaden Ellis               =  -3.07      143  |   -1.68 3025 |   -1.39 2908 |  -19.47 3055 |  Army West Point
3134  Julien Smith              =  -3.07      121  |   -3.14 3257 |   +0.07 1586 |  -25.54 3187 |  Mount St. Mary's
3135  David Castillo            =  -3.07      316  |   -0.88 2530 |   -2.18 3191 |   -4.03 1967 |  Santa Clara
3136  Christian Richardson      =  -3.07      206  |   -0.73 2387 |   -2.34 3216 |  -38.25 3260 |  Alcorn
3137  Camden Thompson           =  -3.08      228  |   -1.08 2682 |   -2.00 3154 |  -25.45 3186 |  Oakland
3138  Chris Fields Jr.          =  -3.08      458  |   -0.57 2261 |   -2.51 3234 |  -21.46 3116 |  Oakland
3139  Bobby Gardner             =  -3.09      375  |   -1.94 3122 |   -1.15 2771 |  -25.94 3194 |  UMES
3140  Nick Jones                =  -3.10      266  |   -1.09 2692 |   -2.00 3155 |  -17.06 2967 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Elijah Mitchell           =  -3.10      289  |   -1.85 3090 |   -1.24 2828 |  -27.55 3211 |  Prairie View
3142  Gabe Pickens              =  -3.10      121  |   -1.49 2948 |   -1.61 3030 |  -22.45 3135 |  New Mexico St.
3143  Tajae Jones               =  -3.15      196  |   -2.10 3166 |   -1.05 2694 |  -25.76 3192 |  Wagner
3144  Tyrell Bowles             =  -3.20      284  |   -2.64 3234 |   -0.55 2231 |  -18.20 3019 |  LIU
3145  Nathan Ojukwu             =  -3.22      151  |   -1.01 2626 |   -2.21 3197 |  -21.02 3105 |  Northwestern St.
3146  Kahlil Singleton          =  -3.22      355  |   -1.54 2975 |   -1.68 3059 |  -15.29 2878 |  LSU New Orleans
3147  Roderick Williams Jr      =  -3.22      164  |   -1.44 2924 |   -1.79 3090 |  -17.51 2987 |  South Alabama
3148  Davius Loury              =  -3.23      170  |   -2.35 3214 |   -0.88 2557 |  -27.77 3212 |  Chicago St.
3149  Kendall Blue              =  -3.24      204  |   -0.57 2260 |   -2.67 3249 |   -8.75 2412 |  St. Thomas (MN)
3150  Aidan Richard             =  -3.25      374  |   -2.27 3200 |   -0.97 2626 |  -15.62 2895 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Khalil Farmer             =  -3.26      331  |   -1.37 2885 |   -1.88 3123 |  -19.91 3072 |  Rider
3152  Andre Pasha               =  -3.26      366  |   -1.91 3108 |   -1.35 2891 |  -12.55 2716 |  Bryant
3153  Tory James Jr.            =  -3.27      267  |   -1.64 3012 |   -1.62 3038 |  -29.14 3225 |  Mississippi Val.
3154  Michael Wilson Jr.        =  -3.29      438  |   -1.95 3126 |   -1.34 2883 |  -17.75 3000 |  Canisius
3155  Devin Booker              =  -3.32      259  |   -1.39 2896 |   -1.93 3136 |  -14.87 2859 |  La Salle
3156  Max Ortega                =  -3.32      119  |   -1.88 3097 |   -1.44 2938 |  -27.98 3214 |  Loyola Maryland
3157  Shaedon Simpson           =  -3.33      129  |   -2.09 3163 |   -1.24 2830 |  -23.88 3163 |  Saint Peter's
3158  Jeremiah Kwarteng         =  -3.33      303  |   -2.01 3144 |   -1.32 2879 |  -18.86 3040 |  Morgan St.
3159  Jacoi Hutchinson          =  -3.33      353  |   -1.57 2982 |   -1.76 3081 |  -11.59 2648 |  Troy
3160  Lance Stone               =  -3.34      259  |   -1.54 2973 |   -1.80 3096 |  -22.90 3143 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Jacen Holloway            =  -3.34      356  |   -2.74 3241 |   -0.60 2283 |  -10.57 2571 |  Army West Point
3162  Jermaine Coleman          =  -3.35      132  |   -1.77 3059 |   -1.58 3013 |  -26.52 3201 |  Youngstown St.
3163  Alex Montes               =  -3.35      174  |   -1.21 2785 |   -2.14 3183 |  -32.70 3244 |  Florida A&M
3164  Makoi Mabor Makoi         =  -3.36      280  |   -2.12 3172 |   -1.25 2833 |  -16.79 2957 |  Mercer
3165  Royal Blue Smith          =  -3.37      139  |   -1.29 2825 |   -2.08 3169 |  -11.76 2662 |  Arkansas St.
3166  Tymias Williams           =  -3.38      427  |   -1.88 3096 |   -1.50 2977 |  -26.65 3202 |  Mississippi Val.
3167  Olavi Suutela             =  -3.38      146  |   -0.93 2569 |   -2.45 3228 |  -20.60 3091 |  UC San Diego
3168  Braylhan Thomas           =  -3.40      184  |   -1.98 3136 |   -1.42 2925 |  -35.62 3256 |  Alcorn
3169  Kobe Edwards              =  -3.40      128  |   -1.63 3008 |   -1.77 3086 |  -18.75 3036 |  Col. of Charleston
3170  Danny Stephens            =  -3.40      239  |   -2.56 3228 |   -0.84 2523 |  -16.39 2937 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  AJ Dent                   =  -3.41      386  |   -3.42 3267 |   +0.01 1644 |  -14.08 2813 |  Nicholls
3172  Devin Davenport           =  -3.42      144  |   -1.78 3063 |   -1.64 3046 |  -33.59 3249 |  Eastern Ill.
3173  Xavier Istomin-Monroe     =  -3.43      161  |   -1.20 2776 |   -2.22 3200 |  -30.46 3237 |  Detroit Mercy
3174  Daveyon Lydner            =  -3.43      167  |   -1.94 3120 |   -1.49 2972 |  -26.38 3197 |  Coppin St.
3175  Kehlin Farooq             =  -3.43      267  |   -1.12 2724 |   -2.31 3209 |  -25.34 3185 |  Texas Southern
3176  Chas Lewless              =  -3.44      364  |   -1.39 2897 |   -2.05 3165 |  -16.14 2924 |  West Ga.
3177  Zine Eddine Bedri         =  -3.45      160  |   -1.02 2633 |   -2.44 3226 |  -10.53 2564 |  San Jose St.
3178  Anthony Arrington, Jr.    =  -3.45      316  |   -1.34 2861 |   -2.11 3175 |  -18.32 3021 |  Mount St. Mary's
3179  Kaden Stuckey             =  -3.46      162  |   -1.34 2854 |   -2.12 3180 |  -27.19 3207 |  Le Moyne
3180  Grant Whitaker            =  -3.48      151  |   -1.05 2660 |   -2.43 3224 |  -24.98 3179 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Trent Edwards             =  -3.49      381  |   -3.28 3261 |   -0.20 1869 |  -16.89 2962 |  Morgan St.
3182  Ben Kalonji               =  -3.50      237  |   -2.67 3236 |   -0.82 2507 |  -22.12 3130 |  Chicago St.
3183  Jalen Brown               =  -3.50      200  |   -2.23 3193 |   -1.26 2844 |  -21.82 3125 |  Montana
3184  Mario Tatum, Jr.          =  -3.51      406  |   -1.69 3040 |   -1.82 3104 |  -14.79 2857 |  NJIT
3185  Ries Naugle               =  -3.52      382  |   -2.15 3178 |   -1.37 2901 |  -14.13 2818 |  USC Upstate
3186  Tayshaun Wells            =  -3.52      243  |   -2.10 3170 |   -1.42 2928 |  -23.61 3160 |  Gardner-Webb
3187  Tayeshawn Cunningham-Pemb =  -3.53      305  |   -1.72 3045 |   -1.81 3103 |  -16.74 2953 |  Quinnipiac
3188  Marcos Gonzales           =  -3.54      125  |   -0.86 2510 |   -2.68 3250 |  -28.89 3223 |  The Citadel
3189  Roman Miller              =  -3.55      160  |   -1.42 2917 |   -2.12 3177 |  -29.53 3228 |  Stetson
3190  Marko Markovic            =  -3.55      118  |   -2.26 3197 |   -1.29 2868 |  -29.24 3226 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Kelcy Phipps              =  -3.55      288  |   -1.69 3038 |   -1.86 3119 |  -16.19 2927 |  UNC Asheville
3192  Gideon Ekukwai            =  -3.56      190  |   -1.37 2880 |   -2.19 3192 |  -15.13 2873 |  Delaware St.
3193  Rob Diaz III              =  -3.57      354  |   -1.78 3061 |   -1.79 3094 |  -13.18 2759 |  North Dakota St.
3194  James Jones               =  -3.57      236  |   -3.08 3255 |   -0.49 2167 |  -18.78 3037 |  Central Conn. St.
3195  Keenan Garner             =  -3.57      339  |   -0.87 2515 |   -2.70 3251 |  -15.44 2885 |  Central Mich.
3196  Elijah Elliott            =  -3.58      301  |   -1.74 3049 |   -1.84 3115 |  -14.16 2822 |  North Florida
3197  Ralph Martino Jr.         =  -3.58      239  |   -1.45 2930 |   -2.13 3182 |  -31.65 3240 |  Florida A&M
3198  Shelton Henton            =  -3.58      198  |   -1.36 2872 |   -2.23 3201 |  -16.40 2939 |  Lafayette
3199  Braylon Johnson           =  -3.62      195  |   -1.28 2820 |   -2.34 3214 |  -41.38 3267 |  Ark.-Pine Bluff
3200  Deraje Agbaosi            =  -3.62      357  |   -2.53 3226 |   -1.08 2722 |  -17.91 3004 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Denver Anglin             =  -3.62      365  |   -1.29 2831 |   -2.33 3212 |  -10.02 2528 |  Merrimack
3202  Jozohn Price              =  -3.64      143  |   -1.12 2716 |   -2.52 3235 |  -33.01 3246 |  N.C. Central
3203  Devin Ceaser              =  -3.65      250  |   -3.16 3258 |   -0.49 2176 |  -19.06 3048 |  UMBC
3204  Luke Mayberry             =  -3.66      145  |   -2.82 3244 |   -0.85 2528 |  -23.82 3162 |  Navy
3205  Daniel Dormu              =  -3.68      259  |   -1.48 2943 |   -2.20 3194 |  -28.50 3218 |  Southern U.
3206  Jahmari Hamilton-Brown    =  -3.68      157  |   -2.09 3164 |   -1.59 3020 |  -46.23 3272 |  Ark.-Pine Bluff
3207  Carter Berg-McLean        =  -3.69      343  |   -2.06 3153 |   -1.63 3041 |  -16.78 2956 |  Loyola Maryland
3208  Khalil Badru              =  -3.69      232  |   -0.47 2177 |   -3.23 3269 |  -13.20 2760 |  Vermont
3209  Alfred Worrell Jr.        =  -3.70      380  |   -1.29 2827 |   -2.41 3222 |  -17.29 2978 |  Morgan St.
3210  Jayden Kelsey             =  -3.70      182  |   -1.85 3086 |   -1.86 3118 |  -17.04 2966 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Tyler Spratt              =  -3.71      295  |   -1.76 3057 |   -1.94 3142 |  -22.64 3139 |  Detroit Mercy
3212  Ace Valentine             =  -3.71      297  |   -1.20 2774 |   -2.51 3233 |  -19.63 3061 |  Robert Morris
3213  Malek Robinson            =  -3.71      331  |   -2.10 3168 |   -1.62 3033 |  -19.73 3070 |  Chicago St.
3214  Nate Fouts                =  -3.72      342  |   -2.25 3196 |   -1.46 2962 |  -21.18 3109 |  Canisius
3215  John Kelly                =  -3.75      280  |   -3.00 3253 |   -0.75 2433 |  -19.41 3053 |  NJIT
3216  Deondrea Lindsey          =  -3.78      203  |   -2.72 3239 |   -1.06 2708 |  -15.40 2883 |  Tennessee St.
3217  Jordan Lowery             =  -3.79      192  |   -1.82 3073 |   -1.97 3149 |  -24.91 3177 |  Cleveland St.
3218  Jahseem Felton            =  -3.82      136  |   -1.83 3081 |   -1.99 3151 |  -41.24 3266 |  Alcorn
3219  Karris Bilal              =  -3.82      478  |   -2.77 3242 |   -1.05 2696 |  -20.99 3103 |  Texas Southern
3220  Rex Stirling              =  -3.83      128  |   -1.87 3095 |   -1.95 3146 |  -36.62 3258 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Rayvon Griffith           =  -3.83      251  |   -0.09 1805 |   -3.74 3273 |  -23.39 3154 |  Cleveland St.
3222  Kean Webb                 =  -3.83      224  |   -2.32 3207 |   -1.51 2980 |  -21.99 3128 |  UAlbany
3223  Vince Buzelis             =  -3.84      359  |   -1.94 3123 |   -1.90 3132 |   -9.07 2435 |  South Dakota
3224  Darrion Sutton            =  -3.84      237  |   -1.29 2829 |   -2.55 3241 |  -22.31 3132 |  Southeast Mo. St.
3225  Juok Riak                 =  -3.87      148  |   -1.20 2777 |   -2.67 3248 |  -29.62 3231 |  Southern Utah
3226  Nicholas McLean           =  -3.90      181  |   -1.47 2938 |   -2.43 3225 |  -21.35 3112 |  Queens (NC)
3227  Mike James                =  -3.91      292  |   -1.82 3074 |   -2.09 3170 |  -25.68 3190 |  Alabama St.
3228  Pavle Stosic              =  -3.92      192  |   -0.75 2409 |   -3.17 3267 |  -26.29 3195 |  FDU
3229  Chandler Davis            =  -3.93      223  |   -2.55 3227 |   -1.39 2907 |  -31.72 3241 |  Florida A&M
3230  Juaquin Dixon             =  -3.96      187  |   -2.71 3238 |   -1.25 2836 |  -24.65 3174 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Trenton Ruth              =  -3.97      284  |   -2.36 3215 |   -1.60 3026 |  -18.87 3042 |  Stonehill
3232  Godswill Erheriene        =  -4.00      407  |   -1.86 3091 |   -2.14 3184 |  -20.17 3080 |  UIW
3233  Josh Pratt                =  -4.02      261  |   -2.00 3139 |   -2.02 3160 |   -6.27 2173 |  Columbia
3234  Calvin Sirmans            =  -4.03      331  |   -1.38 2891 |   -2.65 3245 |  -34.41 3252 |  Alcorn
3235  Jai’chaunn Hayes          =  -4.05      298  |   -1.98 3135 |   -2.07 3167 |  -39.88 3264 |  Ark.-Pine Bluff
3236  MACALEAB.RICH             =  -4.11      140  |   -2.28 3201 |   -1.83 3113 |  -46.84 3273 |  Ark.-Pine Bluff
3237  Jesse Mcintosh            =  -4.13      189  |   -0.77 2431 |   -3.36 3271 |  -22.21 3131 |  William & Mary
3238  Drew McKenna              =  -4.13      263  |   -3.37 3266 |   -0.75 2440 |  -16.20 2928 |  New Hampshire
3239  Bryan Akanmu              =  -4.14      100  |   -1.32 2846 |   -2.83 3257 |  -43.90 3270 |  Chicago St.
3240  Victor Ezeh               =  -4.16      322  |   -3.34 3265 |   -0.81 2491 |  -26.93 3205 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Alvin Cole                =  -4.20      297  |   -2.59 3231 |   -1.62 3031 |  -29.60 3230 |  UMES
3242  LeBron Thomas             =  -4.22      121  |   -2.10 3169 |   -2.12 3176 |  -26.45 3200 |  Green Bay
3243  Geoff Sprouse             =  -4.22      365  |   -3.02 3254 |   -1.20 2807 |  -18.43 3029 |  Mercyhurst
3244  Flash Burton              =  -4.24      328  |   -2.20 3188 |   -2.05 3164 |  -19.98 3075 |  UMBC
3245  Patrick O'Brien           =  -4.26      202  |   -3.49 3269 |   -0.77 2457 |  -23.90 3164 |  Bucknell
3246  Zach Kraft                =  -4.27      291  |   -1.61 3001 |   -2.66 3247 |  -16.03 2915 |  North Dakota
3247  Armari Carraway           =  -4.29      180  |   -2.13 3176 |   -2.16 3186 |  -29.47 3227 |  Chicago St.
3248  Micah Bell                =  -4.31      222  |   -2.44 3218 |   -1.87 3122 |  -32.68 3243 |  Prairie View
3249  Bryce Baker               =  -4.34      360  |   -1.13 2726 |   -3.21 3268 |  -22.07 3129 |  Rider
3250  Nikk Williams             =  -4.34      253  |   -3.98 3272 |   -0.36 2031 |  -32.91 3245 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  CJ Smith                  =  -4.36      283  |   -1.76 3054 |   -2.60 3243 |  -39.80 3263 |  Ark.-Pine Bluff
3252  Ben Pearce                =  -4.36      325  |   -2.47 3221 |   -1.89 3130 |  -13.56 2779 |  Manhattan
3253  Jaden Miller              =  -4.38      183  |   -0.81 2470 |   -3.56 3272 |  -33.68 3250 |  Eastern Ill.
3254  Dayjaun Anderson          =  -4.41      462  |   -1.65 3016 |   -2.76 3254 |  -19.92 3073 |  ULM
3255  DeAndre Craig             =  -4.42      334  |   -1.35 2867 |   -3.06 3266 |  -14.18 2823 |  Purdue Fort Wayne
3256  Brandon Weston            =  -4.43      257  |   -1.89 3098 |   -2.54 3239 |  -19.73 3069 |  Southern Miss.
3257  Marqueas Bell             =  -4.50      274  |   -1.64 3011 |   -2.85 3259 |  -20.69 3095 |  Southeast Mo. St.
3258  Trey Thomas               =  -4.58      354  |   -2.30 3203 |   -2.28 3206 |  -33.06 3247 |  Alcorn
3259  Gabriel Martinez          =  -4.62      349  |   -1.75 3053 |   -2.87 3260 |  -31.19 3239 |  Mississippi Val.
3260  Everett Barnes            =  -4.63      204  |   -3.00 3252 |   -1.63 3043 |  -26.45 3199 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Dorian McMillian          =  -4.69      460  |   -3.22 3259 |   -1.47 2965 |  -26.71 3203 |  Jackson St.
3262  Markus Blackwell          =  -4.84      112  |   -3.29 3262 |   -1.55 3005 |  -45.90 3271 |  Eastern Ill.
3263  Preist Ryan               =  -4.86      388  |   -2.69 3237 |   -2.17 3187 |  -20.10 3078 |  Canisius
3264  Killian Gribben           =  -4.88      206  |   -2.87 3246 |   -2.02 3157 |  -25.21 3181 |  Maine
3265  Josh Powell               =  -5.03      217  |   -2.32 3206 |   -2.72 3253 |  -41.57 3268 |  Alcorn
3266  Daisean Williford         =  -5.08      369  |   -2.10 3167 |   -2.99 3265 |  -29.95 3233 |  Florida A&M
3267  Jalen Tatum               =  -5.18      406  |   -3.29 3263 |   -1.89 3125 |  -38.08 3259 |  Ark.-Pine Bluff
3268  Kalli Johnson             =  -5.28      243  |   -2.31 3204 |   -2.97 3262 |  -43.82 3269 |  Ark.-Pine Bluff
3269  Clinton Efinda            =  -5.34      431  |   -2.44 3219 |   -2.90 3261 |  -21.07 3106 |  Canisius
3270  Treven Raymon             =  -5.57      218  |   -2.59 3232 |   -2.98 3263 |  -25.78 3193 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3271  Ma'Kye Taylor             =  -5.93      308  |   -3.10 3256 |   -2.83 3258 |  -38.85 3261 |  Alcorn
3272  Jaden Kempson             =  -5.93      375  |   -3.90 3271 |   -2.03 3162 |  -31.05 3238 |  Florida A&M
3273  Saadiq Moore              =  -6.80      323  |   -4.32 3274 |   -2.48 3231 |  -34.53 3253 |  UMES
3274  Creed Williamson          =  -7.32      323  |   -3.55 3270 |   -3.77 3274 |  -48.07 3274 |  Ark.-Pine Bluff
```
