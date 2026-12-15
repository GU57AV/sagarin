# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-13. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 13 Sunday, 1832 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 82+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.7 points
per 40 minutes; pace = 69.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.62      349  |   +3.02   38 |   +3.60    5 |  +31.33   14 |  Vanderbilt
   2  Motiejus Krivas           =  +6.43      328  |   +4.00    5 |   +2.43   55 |  +24.03   74 |  Arizona
   3  Quentin Coleman           =  +6.31      302  |   +4.77    2 |   +1.54  273 |  +31.30   16 |  Illinois
   4  Quinn Ellis               =  +6.24      408  |   +3.31   24 |   +2.93   21 |  +21.52  137 |  St. John's (NY)
   5  Dedan Thomas Jr.          =  +5.82      365  |   +3.35   23 |   +2.46   49 |  +23.63   85 |  Houston
   6  Austin Goosby             =  +5.77      312  |   +2.06  195 |   +3.71    4 |  +28.82   27 |  Texas
   7  Pryce Sandfort            =  +5.67      355  |   +4.46    3 |   +1.21  444 |  +21.51  138 |  Nebraska
   8  Andrej Stojakovic         =  +5.58      304  |   +5.00    1 |   +0.58  968 |  +30.66   19 |  Illinois
   9  Brady Koehler             =  +5.45      379  |   +4.22    4 |   +1.24  430 |  +17.69  261 |  Notre Dame
  10  Caleb Holt                =  +5.36      362  |   +3.36   21 |   +2.01  115 |  +20.13  176 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Tounde Yessoufou          =  +5.32      312  |   +1.81  281 |   +3.52    6 |  +23.70   82 |  St. John's (NY)
  12  Tomislav Ivisic           =  +5.19      266  |   +3.68   10 |   +1.51  284 |  +33.17   10 |  Illinois
  13  Donovan Dent              =  +5.18      386  |   +2.34  123 |   +2.84   23 |  +22.15  116 |  LSU
  14  Jaeden Mustaf             =  +5.11      317  |   +2.39  117 |   +2.71   29 |  +25.71   47 |  Indiana
  15  Sebastian Williams-Adams  =  +5.06      266  |   +2.84   49 |   +2.21   80 |  +32.53   11 |  Vanderbilt
  16  Zavier Zens               =  +5.04      264  |   +3.46   17 |   +1.58  259 |  +31.09   17 |  Illinois
  17  Cayden Boozer             =  +4.99      233  |   +1.91  239 |   +3.08   15 |  +23.39   89 |  Duke
  18  Peter Bandelj             =  +4.94      261  |   +1.82  271 |   +3.12   14 |  +21.08  150 |  Nevada
  19  Brayden Shorter           =  +4.92      271  |   +2.35  122 |   +2.57   39 |  +28.33   29 |  Murray St.
  20  Urban Klavzar             =  +4.91      261  |   +2.97   40 |   +1.93  127 |  +21.56  134 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Dallin Hall               =  +4.90      335  |   +3.74    9 |   +1.16  486 |  +25.74   45 |  Utah St.
  22  Johann Grünloh            =  +4.89      355  |   +1.77  295 |   +3.12   13 |  +23.62   86 |  Virginia
  23  Darren Harris             =  +4.85      325  |   +3.77    8 |   +1.08  545 |  +24.74   60 |  Indiana
  24  Ethan Brown               =  +4.82      319  |   +3.03   35 |   +1.79  168 |  +29.36   24 |  Illinois
  25  Mason Falslev             =  +4.79      322  |   +3.44   18 |   +1.36  371 |  +26.12   42 |  Utah St.
  26  Tre Singleton             =  +4.76      318  |   +1.42  430 |   +3.33   10 |  +22.28  114 |  Iowa St.
  27  Michael Ruzic             =  +4.75      260  |   +2.53   94 |   +2.22   79 |  +27.25   33 |  LSU
  28  Simon Majok               =  +4.74      180  |   +1.58  362 |   +3.16   12 |  +26.86   36 |  Nevada
  29  Dovydas Butka             =  +4.72      329  |   +2.43  111 |   +2.29   71 |  +16.76  300 |  Boise St.
  30  Shelton Henderson         =  +4.70      368  |   +0.86  816 |   +3.84    2 |  +22.69  101 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Royce Parham              =  +4.70      335  |   +2.68   72 |   +2.02  113 |  +21.57  133 |  Marquette
  32  Joseph Tugler             =  +4.70      312  |   +2.87   45 |   +1.83  155 |  +22.13  117 |  Houston
  33  Jeremy Dent-Smith         =  +4.70      337  |   +3.82    7 |   +0.88  678 |  +14.00  443 |  Saint Mary's (CA)
  34  Ace Glass III             =  +4.67      265  |   +2.44  109 |   +2.23   76 |  +31.62   12 |  Vanderbilt
  35  Tre White                 =  +4.62      328  |   +2.29  137 |   +2.34   65 |  +18.59  232 |  Kansas
  36  Brandon Williams          =  +4.61      188  |   +2.74   65 |   +1.87  138 |  +33.80    7 |  UCLA
  37  Tamin Lipsey              =  +4.59      327  |   +0.11 1569 |   +4.48    1 |  +22.55  107 |  Iowa St.
  38  Tyran Stokes              =  +4.59      257  |   +2.03  208 |   +2.56   41 |  +20.94  153 |  Kansas
  39  Thijs De Ridder           =  +4.55      323  |   +2.74   66 |   +1.81  164 |  +24.36   67 |  Virginia
  40  Asim Djulovic             =  +4.52      307  |   +3.58   13 |   +0.94  639 |  +15.27  378 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Lincoln Williams          =  +4.46      179  |   +3.35   22 |   +1.11  514 |  +33.74    8 |  Illinois
  42  Ryan Prather Jr.          =  +4.45      325  |   +2.12  172 |   +2.32   66 |  +22.04  120 |  Iowa St.
  43  Jaylen Petty              =  +4.43      311  |   +2.55   90 |   +1.88  136 |  +22.37  112 |  UCLA
  44  J.P. Estrella             =  +4.41      337  |   +3.54   15 |   +0.87  688 |  +11.87  575 |  Michigan
  45  David Punch               =  +4.38      318  |   +2.74   63 |   +1.64  228 |  +24.52   63 |  Texas
  46  Narcisse Ngoy             =  +4.37      159  |   +0.91  777 |   +3.46    8 |  +31.30   15 |  Auburn
  47  Eric Dailey Jr.           =  +4.36      309  |   +1.91  242 |   +2.45   50 |  +22.65  102 |  UCLA
  48  Adrien Stevens            =  +4.35      305  |   +2.57   89 |   +1.79  167 |  +21.55  135 |  Marquette
  49  Jeremy Fears Jr.          =  +4.35      321  |   +1.83  270 |   +2.52   44 |  +18.37  236 |  Michigan St.
  50  Amari Allen               =  +4.34      348  |   +2.70   69 |   +1.64  227 |   +9.49  733 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Brent Bland               =  +4.33      184  |   +2.54   92 |   +1.79  165 |  +30.96   18 |  Miami (FL)
  52  Adam Clark                =  +4.32      324  |   +2.21  150 |   +2.11   94 |  +21.23  147 |  Ole Miss
  53  JJ Andrews                =  +4.32      213  |   +2.39  118 |   +1.93  128 |  +24.84   58 |  Arkansas
  54  Jason Rivera-Torres       =  +4.31      251  |   +1.43  425 |   +2.88   22 |  +21.81  127 |  High Point
  55  Caleb Gaskins             =  +4.29      247  |   +1.52  384 |   +2.78   27 |  +30.08   21 |  Miami (FL)
  56  Stefan Vaaks              =  +4.29      283  |   +3.24   27 |   +1.05  562 |  +29.00   25 |  Illinois
  57  Sam Lewis                 =  +4.25      332  |   +1.91  238 |   +2.34   64 |  +23.27   91 |  Virginia
  58  Cale Jacobsen             =  +4.24      303  |   +1.23  543 |   +3.01   18 |  +19.35  202 |  Nebraska
  59  Alijah Arenas             =  +4.24      400  |   +2.12  170 |   +2.12   93 |  +16.38  315 |  Southern California
  60  Sananda Fru               =  +4.23      273  |   +0.72  929 |   +3.50    7 |  +23.64   84 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jacob Walker              =  +4.22      310  |   +2.71   67 |   +1.51  286 |  +18.97  219 |  Oklahoma St.
  62  Matas Vokietaitis         =  +4.22      294  |   +1.55  373 |   +2.66   31 |  +25.96   43 |  Texas
  63  Toni Bryant               =  +4.21      289  |   +1.98  217 |   +2.23   75 |  +23.17   93 |  Missouri
  64  Luka Bogavac              =  +4.19      170  |   +2.48  103 |   +1.72  196 |  +26.21   40 |  Oklahoma St.
  65  Cruz Davis                =  +4.19      344  |   +0.74  911 |   +3.45    9 |  +19.68  189 |  Texas Tech
  66  Ben Hammond               =  +4.19      331  |   +2.42  115 |   +1.77  174 |  +19.01  216 |  Virginia Tech
  67  Martin Somerville         =  +4.17      218  |   +2.60   83 |   +1.58  260 |  +25.61   48 |  West Virginia
  68  Amadou Seini              =  +4.15      152  |   +1.52  385 |   +2.63   33 |  +31.54   13 |  West Virginia
  69  Adonis Ratliff            =  +4.12      226  |   +2.48  102 |   +1.64  229 |  +23.86   80 |  Southern California
  70  Isaac Asuma               =  +4.12      324  |   +2.08  188 |   +2.04  108 |  +14.72  404 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Kael Combs                =  +4.10      203  |   +2.64   77 |   +1.46  311 |  +22.87   96 |  Iowa
  72  Josh Clark                =  +4.09      165  |   +2.63   81 |   +1.47  306 |  +29.76   22 |  Marquette
  73  Ben Henshall              =  +4.08      243  |   +2.07  190 |   +2.01  114 |  +24.15   71 |  Ole Miss
  74  Jermaine O'Neal Jr.       =  +4.08      143  |   +2.34  124 |   +1.74  181 |  +35.80    4 |  SMU
  75  Layden Blocker            =  +4.06      278  |   +0.98  699 |   +3.07   16 |  +20.27  172 |  DePaul
  76  Tae Simmons               =  +4.05      224  |   +3.30   25 |   +0.75  798 |  +20.87  155 |  San Diego St.
  77  Moustapha Thiam           =  +4.04      229  |   +2.61   82 |   +1.42  337 |  +15.19  385 |  Michigan
  78  Kevair Kennedy            =  +4.03      360  |   +2.87   46 |   +1.16  484 |  +17.21  280 |  Wake Forest
  79  Solomon Callaghan         =  +4.00      302  |   +2.75   61 |   +1.25  424 |  +25.56   49 |  Utah St.
  80  Thomas Haugh              =  +3.98      350  |   +3.15   28 |   +0.82  727 |  +14.79  399 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Chandler Bing             =  +3.96      280  |   +2.90   43 |   +1.06  557 |  +28.87   26 |  Vanderbilt
  82  Jordan Scott              =  +3.96      265  |   +1.68  330 |   +2.28   72 |  +17.58  269 |  Michigan St.
  83  Blake Barkley             =  +3.94      233  |   +2.20  152 |   +1.74  183 |  +19.91  181 |  Grand Canyon
  84  Paul Djobet               =  +3.93      353  |   +2.28  139 |   +1.65  222 |  +20.46  168 |  Texas St.
  85  Ivan Kharchenkov          =  +3.93      351  |   +2.45  106 |   +1.48  297 |  +16.22  328 |  Arizona
  86  Braden Huff               =  +3.92      314  |   +2.18  158 |   +1.74  182 |  +12.83  516 |  Gonzaga
  87  Trevin Jirak              =  +3.92      198  |   +3.07   34 |   +0.85  704 |  +24.30   68 |  Iowa
  88  Santiago Trouet           =  +3.89      210  |   +1.54  376 |   +2.36   62 |  +26.16   41 |  Ole Miss
  89  Miles Sadler              =  +3.89      296  |   +2.77   58 |   +1.12  505 |  +20.14  175 |  West Virginia
  90  Chase Foster              =  +3.87      311  |   +2.59   84 |   +1.28  415 |  +16.07  336 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Thomas Dowd               =  +3.86      250  |   +0.58 1077 |   +3.28   11 |  +21.47  139 |  Auburn
  92  Lucas Morillo             =  +3.84       88  |   +2.22  149 |   +1.62  241 |  +48.26    1 |  Illinois
  93  Braylon Mullins           =  +3.82      273  |   +2.65   76 |   +1.18  469 |  +16.97  293 |  UConn
  94  Jalen Shelley             =  +3.82      279  |   +2.77   57 |   +1.05  563 |  +19.60  195 |  Texas A&M
  95  Mihailo Petrovic          =  +3.80      213  |   +1.01  677 |   +2.79   26 |  +18.24  240 |  Seton Hall
  96  Mason Williams            =  +3.80      241  |   +1.93  228 |   +1.86  144 |  +18.61  229 |  Seattle U
  97  Isaiah Johnson            =  +3.79      324  |   +1.85  265 |   +1.95  124 |  +21.66  131 |  Texas
  98  Nojus Indrusaitis         =  +3.79      294  |   +3.08   33 |   +0.71  838 |  +14.46  418 |  California
  99  Bryce Lindsay             =  +3.79      286  |   +2.87   47 |   +0.92  646 |  +22.38  110 |  Indiana
 100  Leroy Blyden Jr.          =  +3.78      319  |   +1.20  563 |   +2.58   38 |  +17.60  267 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Abdi Bashir Jr.           =  +3.78      265  |   +2.67   73 |   +1.11  513 |  +25.04   55 |  LSU
 102  Kashie Natt               =  +3.78      311  |   +2.57   87 |   +1.21  445 |  +17.74  257 |  Oklahoma St.
 103  David Iweze               =  +3.78      104  |   +2.32  129 |   +1.46  317 |  +35.78    5 |  Cincinnati
 104  Sadiq White Jr.           =  +3.76      248  |   +1.90  243 |   +1.86  146 |  +18.67  228 |  Syracuse
 105  Jalil Bethea              =  +3.76      206  |   +2.05  198 |   +1.71  199 |  +19.66  190 |  Pittsburgh
 106  Patrick Ngongba           =  +3.75      275  |   +1.56  371 |   +2.19   83 |  +18.03  245 |  Duke
 107  John Mobley Jr.           =  +3.75      355  |   +2.81   54 |   +0.94  634 |  +11.25  612 |  Ohio St.
 108  Elijah Perryman           =  +3.74      167  |   +2.52   98 |   +1.23  436 |  +24.84   59 |  Cincinnati
 109  Keanu Dawes               =  +3.71      234  |   +1.99  215 |   +1.72  197 |  +20.85  157 |  Kansas
 110  Jackson Shelstad          =  +3.71      359  |   +1.57  364 |   +2.14   89 |   +9.90  710 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Zak Smrekar               =  +3.70      367  |   +2.35  121 |   +1.35  375 |  +15.41  368 |  Boston College
 112  Robert Fields             =  +3.69      292  |   +2.29  136 |   +1.40  350 |  +21.55  136 |  Texas St.
 113  Leon Bond III             =  +3.69      174  |   +1.21  557 |   +2.48   48 |  +25.24   52 |  Iowa St.
 114  Chance Gladden            =  +3.69      271  |   +3.99    6 |   -0.30 1990 |  +17.05  287 |  San Diego St.
 115  Adam Olsen                =  +3.68      233  |   +1.75  301 |   +1.92  129 |  +21.39  142 |  Auburn
 116  Jake Hall                 =  +3.67      293  |   +1.90  246 |   +1.78  173 |  +14.10  431 |  New Mexico
 117  Robert Wright III         =  +3.67      225  |   +3.13   29 |   +0.54 1009 |  +20.82  159 |  BYU
 118  Collin Chandler           =  +3.66      268  |   +3.62   12 |   +0.04 1590 |  +19.34  203 |  BYU
 119  Cooper Koch               =  +3.66      276  |   +2.28  138 |   +1.38  361 |  +18.79  226 |  Iowa
 120  Joe Philon III            =  +3.66      222  |   +2.45  107 |   +1.21  447 |  +25.72   46 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Brandon Benjamin          =  +3.65      238  |   +1.60  355 |   +2.05  107 |  +21.23  146 |  Boston College
 122  Leonardo Marangon         =  +3.64      190  |   +1.32  496 |   +2.32   67 |  +18.98  217 |  Providence
 123  Jayden Ross               =  +3.63      289  |   +1.81  280 |   +1.82  158 |  +16.64  305 |  UConn
 124  Vincent Iwuchukwu         =  +3.62      272  |   +3.50   16 |   +0.13 1495 |  +17.67  263 |  Georgetown
 125  Semaj Stampley            =  +3.61      210  |   +3.57   14 |   +0.04 1592 |  +16.34  319 |  South Dakota St.
 126  Coen Carr                 =  +3.61      237  |   +1.73  312 |   +1.88  135 |  +19.66  192 |  Michigan St.
 127  Damarion Dennis           =  +3.60      204  |   +0.94  738 |   +2.66   32 |  +24.84   57 |  Texas Tech
 128  Trey Kaufman-Renn         =  +3.58      289  |   +0.97  712 |   +2.61   35 |  +18.12  243 |  Kansas
 129  Nikola Kusturica          =  +3.58      320  |   +1.71  317 |   +1.87  141 |  +19.85  184 |  UCLA
 130  Hampton Sanders           =  +3.56      244  |   +2.74   64 |   +0.82  731 |  +15.79  346 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Sam Alexis                =  +3.55      201  |   +2.63   79 |   +0.92  650 |  +25.24   53 |  Indiana
 132  Juke Harris               =  +3.52      279  |   +1.18  577 |   +2.34   63 |  +12.77  521 |  Tennessee
 133  Tim Ibukunoluwa           =  +3.52      438  |   +2.67   74 |   +0.85  708 |  +10.34  680 |  Siena
 134  Gavin Hightower           =  +3.51      225  |   -0.32 2006 |   +3.83    3 |  +18.49  234 |  Providence
 135  Nikos Chitikoudis         =  +3.51      192  |   +0.95  733 |   +2.56   40 |  +22.05  119 |  Xavier
 136  Daniel Freitag            =  +3.50      288  |   +3.03   36 |   +0.47 1080 |  +20.72  162 |  Oregon St.
 137  Kur Teng                  =  +3.49      172  |   +2.64   78 |   +0.86  698 |  +24.11   73 |  Michigan St.
 138  BJ Davis                  =  +3.49      335  |   +1.13  603 |   +2.36   61 |  +10.18  690 |  Creighton
 139  Berke Buyuktuncel         =  +3.49      272  |   +2.50  100 |   +0.99  601 |  +27.11   34 |  Vanderbilt
 140  JJ Mandaquit              =  +3.49      353  |   +1.82  272 |   +1.66  220 |  +16.21  329 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Baba Oladotun             =  +3.46      192  |   +1.37  461 |   +2.09   99 |  +14.79  400 |  Maryland
 142  Quentin Jones             =  +3.46      320  |   +2.39  119 |   +1.07  555 |  +13.86  456 |  Saint Louis
 143  Jacob Cofie               =  +3.45      261  |   +0.65 1004 |   +2.79   25 |  +19.12  211 |  Southern California
 144  Kellen Pickett            =  +3.45      283  |   +2.31  131 |   +1.14  495 |  +14.67  407 |  Wright St.
 145  Preston Edmead            =  +3.44      327  |   +3.65   11 |   -0.22 1897 |  +18.85  225 |  NC State
 146  Jayden Leverett           =  +3.44      101  |   +1.46  411 |   +1.98  120 |  +39.06    2 |  Vanderbilt
 147  Rodney Rice               =  +3.43      379  |   +1.74  303 |   +1.69  208 |  +15.98  340 |  Southern California
 148  Omari Witherspoon         =  +3.43      268  |   +0.48 1181 |   +2.95   19 |  +22.82   98 |  George Washington
 149  Damarius Owens            =  +3.43      183  |   +1.28  516 |   +2.15   85 |  +26.40   38 |  Marquette
 150  Mercy Miller              =  +3.43      337  |   +2.67   75 |   +0.76  781 |  +20.10  177 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Tyshawn Archie            =  +3.42      137  |   +1.25  531 |   +2.17   84 |  +34.16    6 |  Texas A&M
 152  Sonny Wilson              =  +3.42      397  |   +3.12   30 |   +0.29 1294 |  +12.78  519 |  South Fla.
 153  Dame Sarr                 =  +3.41      273  |   +1.30  503 |   +2.11   96 |  +17.40  274 |  Duke
 154  Flory Bidunga             =  +3.41      310  |   +2.75   62 |   +0.66  893 |   +9.84  718 |  Louisville
 155  Davi Remagen              =  +3.41      256  |   +2.04  202 |   +1.37  368 |  +11.21  617 |  UT Martin
 156  Jamichael Stillwell       =  +3.41      213  |   +1.10  619 |   +2.30   70 |  +20.26  174 |  Texas Tech
 157  Baye Ndongo               =  +3.40      326  |   +1.78  290 |   +1.63  237 |  +14.35  424 |  Pittsburgh
 158  Alex Condon               =  +3.40      313  |   +1.95  223 |   +1.45  322 |  +14.90  397 |  Florida
 159  Javan Buchanan            =  +3.40      203  |   +1.65  336 |   +1.74  180 |  +23.54   87 |  West Virginia
 160  Seth Trimble              =  +3.39      246  |   +1.93  231 |   +1.46  316 |  +11.22  615 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Xavion Staton             =  +3.39      270  |   +2.77   56 |   +0.61  937 |  +22.23  115 |  Oregon St.
 162  Damon Wilkinson           =  +3.38      194  |   +1.64  341 |   +1.74  186 |  +22.50  108 |  Nebraska
 163  Braedan Lue               =  +3.37      165  |   +1.43  426 |   +1.94  125 |  +18.37  235 |  Tennessee
 164  Rodney Brown Jr.          =  +3.37      198  |   +0.92  763 |   +2.44   51 |  +17.96  246 |  Seton Hall
 165  Seydou Traore             =  +3.33      204  |   +2.18  157 |   +1.15  490 |  +22.60  105 |  West Virginia
 166  Lovro Urbiha              =  +3.33      275  |   +1.88  251 |   +1.45  324 |  +21.60  132 |  George Washington
 167  Armelo Boone              =  +3.32      255  |   +0.74  914 |   +2.59   36 |   +8.28  833 |  Western Ky.
 168  Miles Heide               =  +3.31      198  |   +1.11  617 |   +2.20   82 |  +21.75  129 |  Virginia Tech
 169  Thierry Darlan            =  +3.31      227  |   +3.11   31 |   +0.19 1426 |  +12.87  511 |  Santa Clara
 170  Brandon Bass Jr.          =  +3.31      196  |   +2.54   93 |   +0.77  776 |  +21.17  148 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Jonathan Powell           =  +3.30      392  |   +1.23  547 |   +2.08  102 |  +13.15  494 |  Pittsburgh
 172  Ahmad Nowell              =  +3.27      213  |   +2.81   53 |   +0.47 1086 |  +17.79  255 |  VCU
 173  Mo Dioubate               =  +3.26      269  |   +1.86  261 |   +1.40  349 |  +21.38  143 |  LSU
 174  Brooks Bahr               =  +3.25      171  |   +1.66  334 |   +1.60  255 |  +21.09  149 |  BYU
 175  Keyshawn Hall             =  +3.25      384  |   +2.44  110 |   +0.81  740 |  +17.63  265 |  St. John's (NY)
 176  Nasir Meyer               =  +3.24      300  |   +1.56  365 |   +1.68  212 |  +14.92  395 |  Wyoming
 177  MJ Collins                =  +3.23      267  |   +1.73  309 |   +1.50  288 |  +17.81  254 |  Cincinnati
 178  Chauncey Wiggins          =  +3.22      154  |   +2.30  135 |   +0.92  643 |  +16.43  312 |  Gonzaga
 179  Corey Hadnot II           =  +3.22      208  |   +1.36  466 |   +1.86  147 |  +24.00   76 |  Houston
 180  Andrija Jelavic           =  +3.22      264  |   +1.87  258 |   +1.35  376 |  +13.12  496 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  William Berg              =  +3.21      269  |   +1.82  275 |   +1.39  353 |  +14.97  393 |  Wichita St.
 182  Jackson McAndrew          =  +3.21      227  |   +2.76   60 |   +0.45 1103 |  +14.00  442 |  Creighton
 183  Jaylen Crocker-Johnson    =  +3.21      309  |   +2.94   41 |   +0.27 1334 |  +12.20  558 |  Minnesota
 184  Abass Bodija              =  +3.21      262  |   +0.83  833 |   +2.37   57 |  +13.87  455 |  Fordham
 185  Trent Pierce              =  +3.19      270  |   +1.84  266 |   +1.36  372 |  +19.52  196 |  Missouri
 186  Samet Yigitoglu           =  +3.17      235  |   +1.38  450 |   +1.79  169 |  +24.25   69 |  Indiana
 187  DJ Hall                   =  +3.16      335  |   +2.52   96 |   +0.64  914 |  +18.90  221 |  Texas St.
 188  RJ Keene                  =  +3.15      113  |   +1.92  237 |   +1.24  431 |  +29.58   23 |  NC State
 189  Somto Cyril               =  +3.15      249  |   +1.05  658 |   +2.10   97 |  +24.12   72 |  Miami (FL)
 190  Ryan Moesch               =  +3.15      282  |   +1.79  285 |   +1.36  373 |  +17.04  288 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Na'jai Hines              =  +3.14      234  |   +2.58   85 |   +0.57  989 |  +17.66  264 |  UConn
 192  Elijah Williams           =  +3.14      206  |   +2.32  128 |   +0.82  733 |  +20.46  167 |  Baylor
 193  Luke Almodovar            =  +3.14      254  |   +2.45  105 |   +0.69  864 |   +8.00  851 |  Memphis
 194  Justin Ray                =  +3.13      291  |   +3.40   19 |   -0.27 1951 |  +17.06  285 |  Wake Forest
 195  Chase McCarty             =  +3.13      198  |   +0.82  848 |   +2.31   68 |  +21.42  140 |  Houston
 196  Derek Dixon               =  +3.13      360  |   +1.74  307 |   +1.39  355 |  +15.52  362 |  Arizona
 197  Jamichael Davis           =  +3.13      199  |   +2.53   95 |   +0.60  949 |  +15.08  389 |  Rutgers
 198  Ryder Frost               =  +3.11      172  |   +1.51  386 |   +1.60  253 |  +26.48   37 |  George Washington
 199  Chance Westry             =  +3.11      228  |   +1.50  392 |   +1.61  244 |  +19.68  188 |  Xavier
 200  Michael Gray Jr.          =  +3.11      192  |   +0.99  694 |   +2.12   92 |  +15.94  341 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Nick Dorn                 =  +3.10      240  |   +1.42  431 |   +1.68  211 |  +22.47  109 |  Miami (FL)
 202  Tyler Boston              =  +3.10      293  |   +0.05 1631 |   +3.05   17 |  +15.50  363 |  Seattle U
 203  Dante Allen               =  +3.09      345  |   +1.60  354 |   +1.49  295 |  +19.74  185 |  Miami (FL)
 204  Ilias Kamardine           =  +3.09      280  |   +0.47 1190 |   +2.62   34 |  +20.26  173 |  Ole Miss
 205  Silas Demary Jr.          =  +3.09      305  |   +2.03  210 |   +1.06  560 |  +13.88  452 |  UConn
 206  Connor May                =  +3.09      161  |   +0.69  971 |   +2.40   56 |   +9.67  723 |  Yale
 207  Dra Gibbs-Lawhorn         =  +3.09      273  |   +1.24  539 |   +1.85  149 |  +19.02  215 |  Texas Tech
 208  Mason Williams            =  +3.08      201  |   +2.15  165 |   +0.93  640 |  +15.34  373 |  Kentucky
 209  Josiah Lake II            =  +3.08      332  |   +2.42  113 |   +0.66  888 |  +19.32  204 |  Oregon St.
 210  Gavin Walsh               =  +3.08      313  |   +2.84   50 |   +0.24 1365 |  +11.78  581 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Brock Harding             =  +3.07      372  |   +2.32  127 |   +0.75  794 |  +14.72  406 |  TCU
 212  Jordan Butler             =  +3.07      156  |   +1.69  322 |   +1.38  360 |  +18.60  231 |  Furman
 213  Kyler Theophile           =  +3.07      247  |   +1.88  254 |   +1.19  461 |  +12.02  567 |  Kennesaw St.
 214  Parker Gerrits            =  +3.07      251  |   +1.44  421 |   +1.62  238 |  +16.64  307 |  Wyoming
 215  KJ Lewis                  =  +3.06      303  |   +1.28  515 |   +1.78  171 |  +17.41  273 |  Southern California
 216  Vangelis Zougris          =  +3.06      346  |   +2.89   44 |   +0.17 1454 |  +11.51  598 |  Saint Mary's (CA)
 217  Tyler Tejada              =  +3.06      248  |   +2.19  155 |   +0.87  687 |  +17.73  259 |  Cincinnati
 218  Juan Fernández            =  +3.06      261  |   +1.36  469 |   +1.69  205 |  +15.94  342 |  South Carolina
 219  Dior Johnson              =  +3.05      362  |   +2.20  151 |   +0.85  705 |   +8.65  805 |  UCF
 220  Isaac Garrett             =  +3.04      277  |   +2.27  142 |   +0.77  775 |  +19.03  214 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Josh Hubbard              =  +3.04      358  |   +1.61  350 |   +1.42  338 |   +9.54  729 |  Mississippi St.
 222  Nick Janowski             =  +3.03      337  |   +1.73  311 |   +1.30  399 |  +15.34  374 |  Davidson
 223  Jesse McCulloch           =  +3.03       90  |   +1.76  297 |   +1.27  417 |  +28.65   28 |  Michigan St.
 224  Joel Foxwell              =  +3.02      335  |   +1.20  566 |   +1.82  157 |  +15.59  356 |  Arizona St.
 225  Isiah Harwell             =  +3.02      285  |   +2.44  108 |   +0.57  979 |  +12.24  554 |  Gonzaga
 226  Efrem Johnson             =  +3.02      211  |   +2.12  171 |   +0.89  668 |  +18.89  222 |  Virginia Tech
 227  Warren Keel               =  +3.01      257  |   +1.91  240 |   +1.10  520 |   +2.66 1335 |  Radford
 228  Christian Collins         =  +3.00      191  |   +1.32  497 |   +1.69  210 |  +18.85  224 |  Southern California
 229  Anthony Robinson II       =  +3.00      230  |   +1.76  300 |   +1.24  428 |  +20.36  170 |  Florida St.
 230  Dylan Mingo               =  +3.00      248  |   +1.35  476 |   +1.65  224 |  +17.88  251 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  London Jemison            =  +2.99      184  |   +2.94   42 |   +0.05 1574 |  +16.33  322 |  Alabama
 232  Jalen Reece               =  +2.98      159  |   +1.22  551 |   +1.75  179 |  +26.26   39 |  Texas A&M
 233  Gustav Winther            =  +2.96      189  |   +2.10  181 |   +0.86  695 |  +10.50  670 |  Evansville
 234  Arafan Diane              =  +2.95      176  |   +1.13  609 |   +1.83  156 |  +25.21   54 |  Houston
 235  Brenen Lorient            =  +2.95      254  |   +2.15  166 |   +0.80  748 |  +19.63  194 |  West Virginia
 236  Chance Mallory            =  +2.93      314  |   +2.71   68 |   +0.23 1379 |  +20.36  171 |  Virginia
 237  Trevan Leonhardt          =  +2.93      190  |   +2.09  183 |   +0.84  718 |  +23.86   78 |  Nebraska
 238  Armoni Zeigler            =  +2.91      376  |   +1.27  524 |   +1.64  225 |  +13.53  472 |  Boston College
 239  Luke Ertel                =  +2.91      223  |   +2.25  145 |   +0.66  894 |  +11.25  611 |  Purdue
 240  Churchill Abass           =  +2.91      162  |   +2.25  147 |   +0.66  892 |  +14.07  433 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Donovan Atwell            =  +2.90      240  |   +0.07 1604 |   +2.83   24 |  +17.67  262 |  Texas Tech
 242  Nolan Adekunle            =  +2.89      268  |   +1.86  260 |   +1.03  575 |  +22.63  103 |  Virginia
 243  Marcus Scurry             =  +2.88      186  |   +2.28  141 |   +0.61  945 |  +13.41  476 |  SFA
 244  Delrecco Gillespie        =  +2.87      267  |   +1.12  615 |   +1.76  178 |  +18.96  220 |  Houston
 245  Benjamin Bill             =  +2.87      273  |   +2.26  144 |   +0.61  939 |  +14.19  430 |  St. Bonaventure
 246  Aidan Mahaney             =  +2.86      217  |   +1.85  264 |   +1.01  587 |  +17.38  275 |  UC Santa Barbara
 247  Jack Stanton              =  +2.86      268  |   +2.10  180 |   +0.75  791 |   +7.39  903 |  Princeton
 248  Mike McNair, Jr.          =  +2.85      284  |   +2.31  130 |   +0.53 1017 |   +8.31  830 |  Maryland
 249  Kenny Noland              =  +2.83      145  |   +0.77  889 |   +2.07  103 |  +17.72  260 |  Michigan
 250  Caden Hinker              =  +2.83      255  |   +2.85   48 |   -0.02 1663 |  +12.83  515 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Taj DeGourville           =  +2.83      191  |   +1.42  433 |   +1.41  343 |  +19.48  200 |  Nebraska
 252  Latrell Allmond           =  +2.83      165  |   +1.15  594 |   +1.68  214 |  +22.73  100 |  Oklahoma St.
 253  DJ Thomas                 =  +2.82      269  |   +0.24 1437 |   +2.59   37 |  +17.31  278 |  TCU
 254  Braden Hausen             =  +2.82      295  |   +1.04  662 |   +1.78  170 |  +17.00  291 |  High Point
 255  Isaiah Denis              =  +2.82      113  |   +1.46  413 |   +1.36  370 |  +21.28  145 |  North Carolina
 256  Rowan Brumbaugh           =  +2.81      244  |   +1.39  447 |   +1.43  335 |  +15.21  383 |  SMU
 257  Malik Presley             =  +2.81      143  |   +1.43  429 |   +1.38  358 |  +23.78   81 |  George Mason
 258  Damari Wheeler-Thomas     =  +2.81      329  |   +2.49  101 |   +0.32 1258 |  +12.64  531 |  Boise St.
 259  Garrett Sundra            =  +2.80      260  |   +1.50  390 |   +1.30  400 |  +11.58  592 |  James Madison
 260  Jason Schofield           =  +2.80      214  |   +2.14  168 |   +0.66  886 |  +12.56  538 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Aiden Sherrell            =  +2.79      322  |   +1.80  283 |   +0.99  600 |  +21.91  123 |  Indiana
 262  Paul McNeil, Jr.          =  +2.79      347  |   +2.09  184 |   +0.70  851 |  +16.64  306 |  NC State
 263  Jakai Newton              =  +2.78      330  |   +0.56 1089 |   +2.22   78 |   +6.17  997 |  UMass Lowell
 264  Jasper Johnson            =  +2.78      159  |   +0.94  740 |   +1.84  150 |  +15.73  350 |  Oregon
 265  Billy Richmond III        =  +2.77      344  |   +1.73  310 |   +1.04  573 |  +14.55  413 |  Arkansas
 266  Rylan Griffen             =  +2.77      267  |   +0.00 1674 |   +2.76   28 |  +15.00  392 |  Texas A&M
 267  Kimani Hamilton           =  +2.76      263  |   +1.46  409 |   +1.30  402 |  +11.60  591 |  Mississippi St.
 268  John Blackwell            =  +2.75      284  |   +0.72  935 |   +2.03  109 |  +15.06  391 |  Duke
 269  Jeremiah Wilkinson        =  +2.75      212  |   +0.92  768 |   +1.84  152 |  +20.86  156 |  Arkansas
 270  Kellen Thames             =  +2.74      229  |   +1.01  674 |   +1.73  191 |  +16.89  297 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Dimp Pernell              =  +2.73      284  |   +0.59 1075 |   +2.14   87 |  +21.29  144 |  Texas St.
 272  Jonah Butler              =  +2.73      120  |   +1.24  534 |   +1.48  296 |  +22.74   99 |  Stony Brook
 273  Tomislav Buljan           =  +2.73      233  |   +2.12  174 |   +0.61  944 |  +10.55  666 |  Maryland
 274  Carmelo Pacheco           =  +2.72      215  |   +3.10   32 |   -0.39 2087 |  +10.69  653 |  UCF
 275  Felix Kossaras            =  +2.71      240  |   +0.98  704 |   +1.73  190 |  +23.01   95 |  George Washington
 276  Tristan Reed              =  +2.71      206  |   +1.48  402 |   +1.23  439 |  +12.11  562 |  Mississippi St.
 277  Isaiah West               =  +2.69      209  |   +0.27 1396 |   +2.43   54 |   +9.58  727 |  Belmont
 278  Karson Templin            =  +2.69      230  |   +1.88  255 |   +0.82  734 |  +23.21   92 |  Utah St.
 279  Luigi Suigo               =  +2.69      259  |   +0.74  912 |   +1.96  123 |  +11.74  583 |  Villanova
 280  Junior County             =  +2.69      166  |   +1.90  245 |   +0.79  758 |  +17.92  248 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Trent Perry               =  +2.68      308  |   +0.65 1010 |   +2.03  111 |  +19.65  193 |  UCLA
 282  Christian Bliss           =  +2.68      211  |   +0.55 1100 |   +2.13   91 |  +14.61  410 |  Stanford
 283  Brian Carter Jr.          =  +2.67      256  |   +1.24  538 |   +1.43  331 |   +4.83 1123 |  William & Mary
 284  Xaivian Lee               =  +2.66      251  |   -0.28 1970 |   +2.94   20 |  +12.58  536 |  Gonzaga
 285  Isaac Carr                =  +2.66      257  |   +1.23  545 |   +1.43  334 |  +16.11  332 |  Wake Forest
 286  Oziyah Sellers            =  +2.66      365  |   +1.00  687 |   +1.66  221 |  +13.09  498 |  SMU
 287  Sebastian Wilkins         =  +2.66      174  |   +0.95  734 |   +1.71  200 |  +18.17  242 |  Duke
 288  Kolby King                =  +2.66      182  |   +1.56  367 |   +1.10  528 |  +19.51  198 |  Auburn
 289  Isaac Williams            =  +2.65      236  |   +0.93  752 |   +1.72  195 |  +17.83  252 |  Baylor
 290  Kingston Tosi             =  +2.65      263  |   +1.38  448 |   +1.27  419 |  +22.08  118 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Divine Ugochukwu          =  +2.64      236  |   +0.65 1012 |   +2.00  117 |  +21.95  121 |  LSU
 292  Blake Harper              =  +2.64      291  |   +2.03  207 |   +0.61  940 |  +11.90  571 |  VCU
 293  Alex Samodurov            =  +2.64      123  |   +0.97  708 |   +1.67  216 |  +19.18  209 |  North Carolina
 294  Will Hornseth             =  +2.64      262  |   +2.06  191 |   +0.58  977 |  +23.97   77 |  Utah St.
 295  Darin Smith, Jr.          =  +2.63      193  |   +2.45  104 |   +0.18 1434 |  +15.11  388 |  Rutgers
 296  Zymicah Wilkins           =  +2.63      163  |   +3.28   26 |   -0.65 2352 |  +23.33   90 |  NC State
 297  Acaden Lewis              =  +2.63      394  |   +1.38  449 |   +1.25  426 |  +19.66  191 |  Miami (FL)
 298  Chris Tadjo               =  +2.63      196  |   +0.72  939 |   +1.91  132 |  +15.36  372 |  Santa Clara
 299  Wes Enis                  =  +2.62      360  |   +2.18  160 |   +0.44 1113 |   +8.14  844 |  Creighton
 300  Christian Brown           =  +2.62       88  |   +1.07  643 |   +1.55  267 |  +33.68    9 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Amari Evans               =  +2.62      198  |   +2.08  189 |   +0.54 1006 |  +27.00   35 |  Texas
 302  Pavle Nikolic             =  +2.62      152  |   +0.72  938 |   +1.90  133 |  +24.54   62 |  Murray St.
 303  Kam Williams              =  +2.62      158  |   +0.25 1419 |   +2.37   58 |  +12.89  508 |  Kentucky
 304  Taylen Kinney             =  +2.62      299  |   +1.68  331 |   +0.94  638 |  +15.53  361 |  Kansas
 305  Riley Allenspach          =  +2.61      121  |   +2.50   99 |   +0.11 1521 |  +23.86   79 |  Cincinnati
 306  Jordan Ross               =  +2.60      283  |   +2.09  186 |   +0.52 1034 |  +11.36  606 |  California
 307  Jordan Pope               =  +2.59      305  |   +1.92  234 |   +0.67  877 |  +16.20  330 |  Texas A&M
 308  Talis Soulhac             =  +2.57      255  |   +0.69  970 |   +1.89  134 |  +21.93  122 |  Murray St.
 309  Ismaila Diagne            =  +2.57      205  |   +1.35  475 |   +1.22  440 |  +10.90  637 |  San Francisco
 310  Dillon Battie             =  +2.57      260  |   +2.12  173 |   +0.45 1111 |  +12.66  527 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Mackenzie Mgbako          =  +2.56      309  |   +0.96  715 |   +1.60  252 |  +16.80  299 |  Texas A&M
 312  Blake Ellwein             =  +2.56       88  |   +0.96  726 |   +1.61  246 |  +23.42   88 |  South Dakota St.
 313  Fredrick King             =  +2.56      151  |   +2.06  193 |   +0.49 1056 |  +13.25  487 |  Creighton
 314  Trey Parker               =  +2.55      234  |   +0.71  949 |   +1.84  154 |  +13.84  457 |  Seton Hall
 315  Robert Miller III         =  +2.55      198  |   +1.56  366 |   +0.99  604 |  +22.86   97 |  Miami (FL)
 316  Gavin Ward                =  +2.54      234  |   +1.79  287 |   +0.75  790 |   +4.98 1116 |  William & Mary
 317  Kayden Mingo              =  +2.54      287  |   +1.59  360 |   +0.95  623 |  +13.95  444 |  Baylor
 318  Daniel Culberson          =  +2.54      132  |   +0.92  762 |   +1.62  240 |  +12.70  523 |  CSUN
 319  Arden Conyers             =  +2.54      164  |   +1.37  460 |   +1.17  472 |  +17.74  258 |  Charlotte
 320  Kristian Payne            =  +2.54      123  |   +0.84  826 |   +1.70  204 |  +14.29  427 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jayden Reid               =  +2.53      386  |   +1.37  465 |   +1.17  475 |   +5.69 1037 |  Memphis
 322  Eemeli Yalaho             =  +2.53      165  |   +2.42  114 |   +0.11 1522 |  +20.89  154 |  NC State
 323  Jaylen Lawal              =  +2.52      249  |   +0.75  900 |   +1.76  176 |  +14.09  432 |  Tulsa
 324  Jakub Nečas               =  +2.51      250  |   +1.41  438 |   +1.10  529 |  +17.21  281 |  South Carolina
 325  Malique Ewin              =  +2.51      225  |   +2.26  143 |   +0.25 1352 |   +9.85  717 |  Oregon
 326  Kamrin Oriol              =  +2.51      140  |   +1.66  335 |   +0.85  702 |  +17.08  284 |  Akron
 327  Keitenn Bristow           =  +2.50      147  |   +1.05  654 |   +1.45  319 |  +16.92  296 |  Alabama
 328  Elijah Crawford           =  +2.50      325  |   +1.36  467 |   +1.14  496 |  +11.05  625 |  Villanova
 329  Tyler Betsey              =  +2.50      309  |   +1.79  284 |   +0.70  845 |  +14.24  429 |  BYU
 330  Ethan Roberts             =  +2.49      310  |   +0.96  723 |   +1.54  277 |  +14.77  402 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Gabriel Pozzato           =  +2.49      204  |   +1.74  305 |   +0.75  792 |  +19.17  210 |  Xavier
 332  George Kimble III         =  +2.49      181  |   +1.09  632 |   +1.40  348 |  +19.09  212 |  Auburn
 333  Darrion Williams          =  +2.49      254  |   +1.46  410 |   +1.03  574 |  +16.39  313 |  Texas Tech
 334  Blue Cain                 =  +2.48      339  |   +1.33  487 |   +1.15  492 |  +10.58  661 |  Georgia
 335  Michael Cooper            =  +2.48      293  |   +1.92  233 |   +0.56  995 |   +9.83  719 |  California
 336  Antwone Woolfolk          =  +2.48      203  |   +0.47 1185 |   +2.00  116 |  +11.43  603 |  Miami (OH)
 337  Sebastian Rancik          =  +2.48      349  |   +2.79   55 |   -0.31 1999 |  +15.07  390 |  Florida St.
 338  Jared Turner              =  +2.47      260  |   +1.59  357 |   +0.88  677 |   +9.05  769 |  Old Dominion
 339  Myles Colvin              =  +2.47      184  |   +1.35  477 |   +1.12  504 |  +18.18  241 |  Cincinnati
 340  Bruce Branch III          =  +2.46      324  |   +0.10 1578 |   +2.36   60 |  +14.49  417 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Colin Porter              =  +2.46      137  |   +1.36  471 |   +1.10  530 |  +21.78  128 |  Marquette
 342  Tru Washington            =  +2.45      342  |   +0.90  779 |   +1.55  271 |  +13.21  491 |  Xavier
 343  Jacobe Coleman            =  +2.45      273  |   +0.62 1040 |   +1.84  151 |   -0.05 1577 |  Sam Houston
 344  Ben Roseborough           =  +2.44      243  |   +1.98  218 |   +0.46 1100 |  +10.51  669 |  Towson
 345  Jacob Bannarbie           =  +2.43      244  |   +0.89  785 |   +1.54  278 |  +12.62  533 |  Providence
 346  Kyan Evans                =  +2.43      336  |   +1.65  337 |   +0.78  764 |  +10.30  682 |  Minnesota
 347  Latrell Davis             =  +2.43      289  |   +2.10  182 |   +0.33 1254 |  +13.23  489 |  San Diego St.
 348  Rakim Chaney              =  +2.42      306  |   +0.87  805 |   +1.55  266 |   +7.54  885 |  Valparaiso
 349  Khadim Mboup              =  +2.42      195  |   +0.64 1018 |   +1.78  172 |  +16.94  295 |  BYU
 350  Andrija Grbovic           =  +2.42      133  |   +1.00  685 |   +1.41  342 |  +21.07  151 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Ege Demir                 =  +2.41      188  |   +1.45  415 |   +0.96  617 |  +15.67  352 |  Duquesne
 352  Elijah Fisher             =  +2.41      289  |   +1.22  549 |   +1.18  464 |  +12.19  559 |  Seton Hall
 353  Tom Koppens               =  +2.40      210  |   +2.19  154 |   +0.21 1402 |   +8.70  800 |  CSU Bakersfield
 354  François Wibaut           =  +2.40      193  |   +1.31  498 |   +1.09  538 |  +11.00  630 |  Penn St.
 355  Kahmare Holmes            =  +2.39      168  |   +1.74  308 |   +0.65  899 |  +22.38  111 |  DePaul
 356  Joson Sanon               =  +2.38      210  |   +1.97  219 |   +0.41 1148 |  +20.64  164 |  West Virginia
 357  Lateef Patrick Jr         =  +2.38      305  |   +3.02   37 |   -0.64 2344 |  +11.30  608 |  Fordham
 358  Jacob Patrick             =  +2.37       97  |   +1.38  456 |   +1.00  598 |  +24.43   64 |  SMU
 359  Enel St. Bernard          =  +2.37      237  |   +1.21  558 |   +1.16  485 |   +1.08 1466 |  Sam Houston
 360  Ben Kopetzki              =  +2.37      308  |   +1.27  523 |   +1.09  531 |   +5.20 1089 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Baraka Okojie             =  +2.36      302  |   +0.42 1234 |   +1.94  126 |  +15.50  364 |  George Mason
 362  Jaylon Dean-Vines         =  +2.35      185  |   +1.29  514 |   +1.07  553 |  +13.28  484 |  McNeese
 363  DeShawn Harris-Smith      =  +2.35      298  |   +0.93  750 |   +1.42  341 |   +7.65  871 |  Delaware
 364  Landen Joseph             =  +2.35      273  |   +0.91  778 |   +1.44  328 |   +8.92  781 |  Dayton
 365  Rubén Prey                =  +2.34      317  |   +0.81  858 |   +1.53  279 |  +16.30  325 |  St. John's (NY)
 366  ROBBIE.AVILA              =  +2.34      132  |   +1.50  388 |   +0.84  713 |  +16.12  331 |  TCU
 367  Caleb Williams            =  +2.34      240  |   +1.94  226 |   +0.40 1165 |  +15.39  369 |  Georgetown
 368  Matt Able                 =  +2.33      283  |   +1.85  263 |   +0.48 1068 |   +9.44  735 |  North Carolina
 369  Alex Mack                 =  +2.33      181  |   +0.61 1044 |   +1.72  194 |   -0.21 1588 |  Canisius
 370  Dylan Grant               =  +2.33      192  |   +0.69  966 |   +1.64  231 |  +15.25  380 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Jake Fiegen               =  +2.33      347  |   +0.19 1482 |   +2.14   90 |  +10.61  658 |  Villanova
 372  Benjamin Ahmed            =  +2.33      128  |   +0.84  830 |   +1.49  294 |  +24.00   75 |  Oklahoma St.
 373  Braden East               =  +2.33      132  |   +1.12  612 |   +1.21  450 |  +25.46   51 |  Houston
 374  Dillan Shaw               =  +2.32      341  |   +1.37  459 |   +0.95  624 |  +14.06  438 |  Arizona St.
 375  Jan Vide                  =  +2.32      116  |   +0.51 1143 |   +1.81  163 |  +25.55   50 |  Virginia
 376  Matas Deniusas            =  +2.32      241  |   +1.21  559 |   +1.11  512 |  +16.25  327 |  Rhode Island
 377  Jordan Burks              =  +2.32      267  |   +2.34  125 |   -0.02 1661 |  +15.55  359 |  Oklahoma St.
 378  Dominick Stewart          =  +2.31      320  |   +1.48  400 |   +0.83  726 |   +8.30  832 |  Richmond
 379  Drew Fielder              =  +2.31      247  |   +2.25  146 |   +0.06 1568 |   +7.60  878 |  Alabama
 380  Jason Jakstys             =  +2.31       84  |   +1.74  304 |   +0.57  987 |  +37.89    3 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Jaden Toombs              =  +2.31      301  |   +1.88  249 |   +0.42 1135 |  +14.62  409 |  SMU
 382  Patton Pinkins            =  +2.30      262  |   +0.75  905 |   +1.55  265 |  +19.86  183 |  Ole Miss
 383  Kanon Catchings           =  +2.30      307  |   +0.97  709 |   +1.33  387 |  +10.03  703 |  Georgia
 384  Alvaro Folgueiras         =  +2.30      271  |   +2.05  200 |   +0.25 1351 |   +9.10  764 |  Louisville
 385  Tyler Johnson             =  +2.30      242  |   +0.71  948 |   +1.59  258 |  +15.89  344 |  Virginia Tech
 386  Aziz Olajuwon             =  +2.30      254  |   +1.65  339 |   +0.65  897 |  +10.91  636 |  Stanford
 387  Martin Carrere            =  +2.30      119  |   +1.28  518 |   +1.02  582 |  +28.20   30 |  Virginia
 388  Rihards Vavers            =  +2.29      330  |   +1.53  380 |   +0.76  783 |   +5.89 1023 |  Memphis
 389  Jalen Haynes              =  +2.29      325  |   +2.06  194 |   +0.23 1378 |   +8.78  791 |  Southern Ill.
 390  Xzayvier Brown            =  +2.29      274  |   +0.69  967 |   +1.60  250 |   +8.88  786 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Jean Aranguren            =  +2.28      265  |   +1.71  318 |   +0.58  974 |  +19.99  180 |  George Washington
 392  Mantas Juzenas            =  +2.28      418  |   +2.11  177 |   +0.17 1447 |   +9.00  774 |  Saint Mary's (CA)
 393  Azavier Robinson          =  +2.28      193  |   +2.52   97 |   -0.24 1923 |  +21.86  125 |  UCLA
 394  Trent Lincoln             =  +2.27      145  |   +0.21 1462 |   +2.06  105 |  +22.57  106 |  TCU
 395  Derin Saran               =  +2.27      341  |   +2.69   70 |   -0.43 2112 |   +8.08  847 |  Richmond
 396  Antwane Daniels           =  +2.27      148  |   +0.17 1505 |   +2.10   98 |  +13.22  490 |  Kennesaw St.
 397  Aaron Bradshaw            =  +2.26      193  |   +0.83  837 |   +1.43  333 |   +5.80 1027 |  Tennessee St.
 398  Bryson Tiller             =  +2.26      294  |   +1.12  611 |   +1.14  498 |  +16.62  309 |  Missouri
 399  Keyshuan Tillery          =  +2.26      324  |   +1.90  247 |   +0.36 1200 |   +9.55  728 |  Charlotte
 400  Alex Steen                =  +2.26      192  |   +2.39  120 |   -0.13 1792 |  +17.91  250 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Harry Bates               =  +2.25      198  |   +0.56 1096 |   +1.69  206 |   +3.79 1224 |  Denver
 402  Jalen Cox                 =  +2.25      137  |   +0.43 1229 |   +1.82  161 |  +24.24   70 |  Southern California
 403  Miro Little               =  +2.25      196  |   +0.66 1002 |   +1.59  257 |  +16.63  308 |  UC Santa Barbara
 404  Jarin Stevenson           =  +2.24      261  |   +0.91  771 |   +1.33  388 |   +9.95  708 |  North Carolina
 405  Jaden Matingou            =  +2.24      190  |   +0.38 1287 |   +1.87  143 |  +10.76  644 |  Hawaii
 406  Kalu Anya                 =  +2.24      160  |   +0.60 1060 |   +1.64  232 |  +22.32  113 |  Virginia
 407  Davion Thompson           =  +2.23      299  |   +2.11  178 |   +0.12 1507 |  +14.94  394 |  Arkansas
 408  Evan Ipsaro               =  +2.23      241  |   +1.39  443 |   +0.84  714 |   +9.36  742 |  Miami (OH)
 409  Lefteris Liotopoulos      =  +2.23      192  |   +1.00  690 |   +1.23  434 |  +18.34  238 |  St. John's (NY)
 410  Zacch Wiggins             =  +2.22      311  |   +1.35  474 |   +0.86  694 |   +7.40  899 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  James Scott               =  +2.21      289  |   +1.48  401 |   +0.73  817 |  +10.95  633 |  Georgia
 412  Emmanuel Manyuon          =  +2.21      280  |   +0.13 1552 |   +2.08  100 |   +9.42  737 |  Marshall
 413  Bol Agu                   =  +2.20      206  |   +1.02  670 |   +1.18  468 |   +2.69 1330 |  FDU
 414  Christian Gurdak          =  +2.20      228  |   +2.04  204 |   +0.17 1452 |  +10.68  654 |  Rutgers
 415  Tahj Staveskie            =  +2.20      215  |   +0.33 1331 |   +1.87  142 |  +11.72  586 |  Akron
 416  Tahaad Pettiford          =  +2.20      233  |   +1.91  241 |   +0.29 1295 |  +16.08  334 |  Auburn
 417  Josh Scovens              =  +2.19      354  |   +1.15  597 |   +1.05  564 |  +13.68  464 |  Davidson
 418  Shaun Arnold              =  +2.18      206  |   +1.00  689 |   +1.18  463 |  +10.26  683 |  Tennessee Tech
 419  Blake Buchanan            =  +2.18      214  |   +0.10 1575 |   +2.08  101 |  +20.76  160 |  Iowa St.
 420  Aaron McGee               =  +2.18      271  |   +1.19  576 |   +1.00  596 |  +10.26  684 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Cade Phillips             =  +2.18      125  |   +0.51 1145 |   +1.67  217 |  +30.44   20 |  Texas A&M
 422  Jake Ensminger            =  +2.17      317  |   +0.64 1024 |   +1.54  275 |   +9.20  758 |  Santa Clara
 423  Mading Kuany              =  +2.17      112  |   +1.01  683 |   +1.17  474 |  +19.45  201 |  Georgia
 424  Jahnathan Lamothe         =  +2.17      240  |   +0.49 1167 |   +1.68  213 |  +10.18  691 |  UNCW
 425  Ari Fulton                =  +2.16      263  |   +1.10  620 |   +1.06  556 |  +13.63  465 |  St. Bonaventure
 426  Franck Kepnang            =  +2.16       98  |   -0.07 1742 |   +2.23   77 |  +17.92  249 |  Kentucky
 427  Kalek House               =  +2.15      227  |   +0.65 1009 |   +1.50  289 |  +13.60  467 |  Xavier
 428  Micah Robinson            =  +2.14      365  |   +1.97  220 |   +0.17 1455 |  +13.00  501 |  TCU
 429  Cam Hutson                =  +2.13      169  |   +1.85  262 |   +0.28 1319 |  +18.61  230 |  Saint Louis
 430  Ted Neal                  =  +2.13      178  |   +0.92  766 |   +1.21  451 |   +9.27  747 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Austin Herro              =  +2.13      226  |   +1.74  302 |   +0.38 1181 |   +7.88  857 |  St. Thomas (MN)
 432  Kaspar Sepp               =  +2.12      221  |   +1.29  510 |   +0.83  722 |   +8.86  787 |  Cornell
 433  Luke Wilson               =  +2.12      213  |   +1.36  473 |   +0.76  780 |  +15.27  377 |  Syracuse
 434  Shon Abaev                =  +2.12      191  |   +0.87  804 |   +1.25  423 |  +21.87  124 |  Florida St.
 435  Markus Burton             =  +2.12      310  |   +1.82  274 |   +0.30 1288 |  +19.30  205 |  Indiana
 436  Jahari Long               =  +2.12      291  |   +0.47 1191 |   +1.64  226 |  +11.87  576 |  Wichita St.
 437  Jahari Williamson         =  +2.12      272  |   +0.79  870 |   +1.33  391 |   +6.97  931 |  Pepperdine
 438  Brady Dunlap              =  +2.11      185  |   +0.41 1243 |   +1.70  202 |  +14.51  416 |  Georgia
 439  Jason Crowe Jr            =  +2.11      344  |   +1.37  457 |   +0.74  808 |  +15.82  345 |  Missouri
 440  Tyler Perkins             =  +2.11      355  |   +0.05 1626 |   +2.06  106 |   +9.25  749 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Fawaz "Tacko" Ifaola      =  +2.11      177  |   +1.99  214 |   +0.12 1506 |  +10.22  687 |  Fla. Atlantic
 442  Tajh Ariza                =  +2.11      167  |   +0.83  843 |   +1.28  411 |   +9.25  750 |  Oregon
 443  Joah Chappelle            =  +2.11      200  |   +0.80  863 |   +1.31  395 |   +7.65  872 |  Tulane
 444  CJ Brown                  =  +2.10      284  |   +1.10  621 |   +1.00  588 |  +16.38  316 |  High Point
 445  Nikola Dzepina            =  +2.10      328  |   +1.38  453 |   +0.72  822 |   +6.62  955 |  Washington
 446  Yanis Bamba               =  +2.10      161  |   -0.33 2021 |   +2.44   52 |   +3.13 1289 |  Maine
 447  Roko Prkačin              =  +2.10      275  |   +1.98  216 |   +0.12 1509 |   +7.52  886 |  Penn St.
 448  Logan Carey               =  +2.10      167  |   +1.12  616 |   +0.98  607 |  +12.31  550 |  Saint Joseph's
 449  Gallagher Placide         =  +2.10      225  |   +0.90  780 |   +1.19  458 |  +17.36  276 |  Wake Forest
 450  Jalen Jackson             =  +2.09      336  |   +1.23  546 |   +0.86  693 |  +10.10  698 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Garwey Dual               =  +2.09      156  |   +1.44  420 |   +0.65  901 |  +11.87  577 |  Syracuse
 452  Jaden Henley              =  +2.09      320  |   -0.22 1911 |   +2.31   69 |  +11.72  585 |  Grand Canyon
 453  Evan Sterck               =  +2.08      202  |   +1.35  479 |   +0.74  809 |   -3.76 1945 |  Jacksonville
 454  Jordan Smith Jr           =  +2.08      303  |   +2.30  133 |   -0.22 1900 |  +12.63  532 |  Arkansas
 455  Gabe Oldham               =  +2.08      199  |   +0.60 1058 |   +1.48  298 |   +6.21  991 |  Drake
 456  Christian Hammond         =  +2.08      258  |   +1.68  328 |   +0.40 1163 |  +17.06  286 |  NC State
 457  Fred Payne                =  +2.08      279  |   +2.83   51 |   -0.75 2448 |   +7.50  887 |  Oregon
 458  Cole Franklin             =  +2.08      231  |   +1.08  638 |   +1.00  595 |   +7.47  892 |  North Texas
 459  Jalen Stokes              =  +2.07      262  |   +0.94  739 |   +1.13  500 |   +7.69  868 |  UC Davis
 460  Denzel Aberdeen           =  +2.06      302  |   +2.03  206 |   +0.03 1601 |  +12.14  560 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Anthony Brown Jr          =  +2.06      182  |   +0.67  988 |   +1.40  351 |  +24.36   66 |  Vanderbilt
 462  Andrea Holden             =  +2.06      241  |   +1.09  627 |   +0.97  615 |  +12.69  524 |  Wright St.
 463  Tylik Weeks               =  +2.06      335  |   +0.86  813 |   +1.19  457 |   +5.49 1059 |  Memphis
 464  Austin Rapp               =  +2.05      223  |   +1.28  519 |   +0.77  774 |   +9.03  771 |  Wisconsin
 465  Jonah Hinton              =  +2.05      300  |   +1.72  314 |   +0.34 1243 |  +13.95  445 |  Rhode Island
 466  Jacob Lanier              =  +2.05      101  |   +1.09  630 |   +0.96  619 |  +27.47   32 |  Nebraska
 467  Mason Bendinger           =  +2.04      177  |   +1.92  236 |   +0.12 1500 |  +11.77  582 |  Western Mich.
 468  Jojo McIver               =  +2.04      252  |   +0.78  884 |   +1.26  420 |   +6.66  952 |  Colorado St.
 469  Josiah Moseley            =  +2.04      154  |   -0.66 2354 |   +2.70   30 |  +22.63  104 |  Texas Tech
 470  Jaxon Kohler              =  +2.03      266  |   +1.92  235 |   +0.11 1520 |  +14.38  420 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Rueben Chinyelu           =  +2.02      259  |   +2.57   88 |   -0.54 2238 |  +13.89  450 |  Florida
 472  Gavin Placide             =  +2.02      327  |   +0.94  736 |   +1.08  547 |  +14.06  435 |  Wake Forest
 473  David Douglas Jr.         =  +2.01      311  |   +2.06  197 |   -0.05 1687 |   +5.98 1015 |  NIU
 474  Zvonimir Ivisic           =  +2.00      126  |   +0.47 1187 |   +1.53  281 |  +27.51   31 |  Illinois
 475  Zayden High               =  +2.00      289  |   +0.59 1068 |   +1.41  344 |  +13.94  448 |  South Fla.
 476  Eric Dibami               =  +2.00      162  |   +0.76  895 |   +1.24  429 |  +17.16  282 |  UC Santa Barbara
 477  Aleksas Bieliauskas       =  +1.99      243  |   +0.36 1300 |   +1.63  235 |  +13.58  469 |  South Carolina
 478  T.O. Barrett              =  +1.99      146  |   -0.15 1837 |   +2.15   86 |  +25.83   44 |  Vanderbilt
 479  Hudson Greer              =  +1.99      212  |   +0.26 1412 |   +1.73  188 |   +9.40  740 |  Creighton
 480  Dez White                 =  +1.98      142  |   +1.42  434 |   +0.57  986 |   +7.97  854 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Isaia Howard              =  +1.98      243  |   +1.64  340 |   +0.34 1239 |  +14.31  425 |  Iowa
 482  Kamai Samuels             =  +1.98      251  |   +2.30  134 |   -0.32 2004 |   +8.74  793 |  Tennessee Tech
 483  Quel'Ron House            =  +1.98      235  |   +1.63  347 |   +0.35 1221 |  +16.33  323 |  Texas St.
 484  Trey Green                =  +1.98      289  |   +2.11  179 |   -0.13 1788 |  +10.74  647 |  Saint Louis
 485  Sam Hughes                =  +1.98      308  |   +0.69  963 |   +1.28  410 |   +3.94 1211 |  Boston U.
 486  Eduardo Klafke            =  +1.98      336  |   +2.63   80 |   -0.65 2356 |   +9.30  745 |  Butler
 487  Courterius Scott          =  +1.98      107  |   -0.06 1727 |   +2.03  110 |  +15.41  367 |  SFA
 488  Jovan Milicevic           =  +1.97      314  |   +0.70  960 |   +1.27  416 |  +13.61  466 |  Xavier
 489  Ousmane Ndiaye            =  +1.97      170  |   +1.79  289 |   +0.19 1433 |  +11.22  614 |  Kentucky
 490  Mike Nwoko                =  +1.97      278  |   +0.55 1099 |   +1.42  339 |  +13.78  460 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Noah Taitz                =  +1.97      153  |   +0.85  821 |   +1.12  503 |   +3.14 1287 |  Lindenwood
 492  Aleks Alston              =  +1.97      205  |   +0.93  756 |   +1.04  572 |   +6.81  939 |  UAB
 493  Sharron Young             =  +1.97      291  |   +0.53 1125 |   +1.44  327 |   +3.41 1262 |  Western Ky.
 494  Eric Mahaffey             =  +1.97      166  |   +0.66  992 |   +1.30  398 |  +15.76  348 |  Cincinnati
 495  Dusty Stromer             =  +1.97      348  |   +1.61  352 |   +0.36 1209 |   +9.07  766 |  San Diego
 496  Nolan Minessale           =  +1.96      209  |   +0.26 1403 |   +1.70  203 |  +19.30  206 |  Marquette
 497  Peyton Law                =  +1.96      195  |   +0.45 1210 |   +1.51  283 |   +9.23  753 |  South Alabama
 498  Imanuel Zorgvol           =  +1.96      172  |   +0.50 1156 |   +1.46  310 |   +2.60 1338 |  Hofstra
 499  Tristan Beckford          =  +1.96      235  |   +1.64  343 |   +0.32 1260 |   +7.49  891 |  Bowling Green
 500  Brett Decker Jr.          =  +1.96      232  |   +1.69  320 |   +0.26 1345 |  +17.01  290 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Tate Sage                 =  +1.96      218  |   +1.22  555 |   +0.74  805 |  +16.37  317 |  Iowa
 502  Tre Holloman              =  +1.96      293  |   +1.05  653 |   +0.90  658 |  +10.14  693 |  Grand Canyon
 503  Will Heimbrodt            =  +1.96      303  |   +0.13 1544 |   +1.82  159 |  +13.34  480 |  Seattle U
 504  Torey Alston              =  +1.95      235  |   +3.00   39 |   -1.04 2735 |  +12.96  502 |  VCU
 505  Andrew Phillips           =  +1.95      181  |   +1.93  232 |   +0.02 1611 |  +20.99  152 |  George Washington
 506  C.J. Cox                  =  +1.95      297  |   +2.31  132 |   -0.35 2049 |   +8.17  841 |  Purdue
 507  Brayden Gross             =  +1.95      210  |   +2.17  161 |   -0.22 1905 |   +6.39  969 |  NIU
 508  Jevon Hill                =  +1.95      229  |   +2.02  213 |   -0.07 1720 |  +11.89  574 |  San Diego
 509  ZZ Clark                  =  +1.94      204  |   +1.13  604 |   +0.81  744 |   +4.39 1165 |  William & Mary
 510  Martin Kalu               =  +1.94      206  |   +1.29  509 |   +0.65  904 |   +6.27  983 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Terry Copeland Jr.        =  +1.94      154  |   +0.07 1607 |   +1.86  145 |  +15.36  370 |  Seton Hall
 512  Jerrell Colbert           =  +1.93      136  |   +0.78  881 |   +1.15  487 |  +15.71  351 |  McNeese
 513  Decarl Payne              =  +1.93      113  |   +0.97  707 |   +0.96  618 |  +14.55  414 |  ETSU
 514  Brandon Lee               =  +1.93      268  |   +2.04  203 |   -0.11 1760 |   +8.91  782 |  James Madison
 515  Curtis Givens III         =  +1.92      128  |   +0.47 1197 |   +1.45  318 |  +13.87  454 |  Ohio St.
 516  Colben Landrew            =  +1.92      293  |   +0.94  735 |   +0.98  612 |  +10.88  640 |  UConn
 517  Roman Siulepa             =  +1.92      138  |   +0.16 1517 |   +1.76  177 |  +21.42  141 |  Ole Miss
 518  Arminas Vilkas            =  +1.92      204  |   +1.17  582 |   +0.74  800 |   +8.65  806 |  UT Martin
 519  Joe Sterling              =  +1.92      144  |   +1.27  522 |   +0.64  911 |  +24.67   61 |  Texas
 520  Daniel Jacobsen           =  +1.91      315  |   +1.76  298 |   +0.15 1470 |   +7.99  852 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Renars Sondors            =  +1.91      167  |   +2.33  126 |   -0.42 2106 |  +13.88  453 |  Wyoming
 522  Elyjah Freeman            =  +1.91      269  |   +1.06  647 |   +0.85  707 |  +20.85  158 |  Texas
 523  Aleksa Milenkovic         =  +1.91      110  |   +0.99  692 |   +0.92  649 |   +9.52  730 |  California Baptist
 524  Andrew Meadow             =  +1.91      261  |   +1.93  230 |   -0.03 1665 |   +6.88  937 |  Oregon
 525  Brigham Rogers            =  +1.91      297  |   +0.14 1532 |   +1.76  175 |  +19.69  187 |  Murray St.
 526  Khaden Bennett            =  +1.90      295  |   +1.56  368 |   +0.35 1227 |  +12.39  545 |  Wyoming
 527  Anthony Felesi            =  +1.90      290  |   -0.24 1929 |   +2.14   88 |  +14.36  422 |  Oklahoma St.
 528  Teodor Simic              =  +1.90      184  |   +1.33  489 |   +0.57  981 |   +4.44 1157 |  UT Arlington
 529  Skyy Clark                =  +1.89      356  |   +1.87  257 |   +0.02 1607 |  +16.73  301 |  LSU
 530  Reed Bailey               =  +1.89      140  |   +0.82  853 |   +1.08  544 |  +19.49  199 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Preston Squire            =  +1.89      226  |   +0.29 1372 |   +1.60  247 |   +7.78  865 |  Bowling Green
 532  Dylan Ducommun            =  +1.89      225  |   +0.96  718 |   +0.93  642 |   +2.09 1387 |  Buffalo
 533  Chris Davis Jr            =  +1.89      345  |   +1.49  399 |   +0.40 1159 |  +10.89  639 |  South Fla.
 534  Legend Smiley             =  +1.89      289  |   +2.43  112 |   -0.54 2233 |  +17.82  253 |  Oregon St.
 535  Patrick Wessler           =  +1.89      319  |   +1.63  346 |   +0.26 1349 |   +9.26  748 |  UNCW
 536  Jackson Fields            =  +1.88      260  |   +1.71  316 |   +0.17 1450 |   +9.68  722 |  Georgia Tech
 537  Xavier Edmonds            =  +1.88      270  |   +0.98  697 |   +0.89  670 |  +14.72  405 |  TCU
 538  Luca Vincini              =  +1.87      133  |   +0.83  834 |   +1.04  568 |  +17.34  277 |  San Diego St.
 539  Zach Philipkoski          =  +1.87      287  |   +1.53  381 |   +0.34 1236 |  +12.06  565 |  St. Bonaventure
 540  Chase Thompson            =  +1.87      294  |   +0.25 1421 |   +1.62  239 |   +5.88 1024 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Efe Demirel               =  +1.87      264  |   +0.52 1138 |   +1.35  379 |  +11.80  580 |  Grand Canyon
 542  Mekhi Wallace             =  +1.87       95  |   +1.26  529 |   +0.61  942 |   +3.37 1266 |  A&M-Corpus Christi
 543  Austin Maurer             =  +1.86      251  |   -0.64 2337 |   +2.50   46 |   +9.20  757 |  Stanford
 544  Chris Loofe               =  +1.86      209  |   +0.79  871 |   +1.07  550 |  +13.78  461 |  Tulsa
 545  Morris Ugusuk             =  +1.85      236  |   +1.55  372 |   +0.30 1284 |  +11.01  629 |  Stony Brook
 546  Braden Pierce             =  +1.85      177  |   +0.47 1195 |   +1.38  357 |   +9.07  767 |  Col. of Charleston
 547  Elias Rapieque            =  +1.85      165  |   -0.70 2386 |   +2.55   43 |   +8.81  789 |  Loyola Chicago
 548  Ilija Milijasevic         =  +1.85      252  |   +1.24  535 |   +0.60  946 |  +11.58  593 |  Wright St.
 549  Justin Pippen             =  +1.85      313  |   +2.14  167 |   -0.30 1987 |   +7.83  861 |  Ohio St.
 550  Grant Randall             =  +1.85      317  |   +1.31  499 |   +0.53 1016 |   +7.39  902 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Bangot Dak                =  +1.85      167  |   +1.01  679 |   +0.84  716 |  +24.43   65 |  Vanderbilt
 552  CJ Worsham                =  +1.84      170  |   +1.38  452 |   +0.46 1091 |   +2.31 1366 |  A&M-Corpus Christi
 553  Boden Kapke               =  +1.84      221  |   +1.47  408 |   +0.37 1193 |  +16.08  335 |  Nebraska
 554  Matthew Willenborg        =  +1.83      257  |   +1.30  502 |   +0.53 1021 |   +5.31 1077 |  Cal St. Fullerton
 555  Brogan Madson             =  +1.83      213  |   +1.13  610 |   +0.71  843 |   +8.47  821 |  St. Thomas (MN)
 556  Kendyl Sanders            =  +1.83      114  |   +1.19  574 |   +0.64  912 |  +16.39  314 |  Mississippi St.
 557  Sekou Konneh              =  +1.83      212  |   +1.79  286 |   +0.04 1591 |  +12.95  503 |  San Diego
 558  DeWayne Brown II          =  +1.83      299  |   +0.16 1520 |   +1.68  215 |   +6.99  930 |  Tennessee
 559  Acen Jimenez              =  +1.83      138  |   +1.33  488 |   +0.50 1050 |   +9.98  707 |  Dartmouth
 560  Mekhi Lowery              =  +1.83      249  |   +0.96  727 |   +0.87  683 |   +9.20  756 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Trent Perry               =  +1.82      128  |   +2.16  164 |   -0.33 2019 |  +17.58  268 |  Kansas
 562  Caleb Williams            =  +1.82      176  |   +1.47  404 |   +0.35 1222 |  +15.31  375 |  Auburn
 563  Mark Morano               =  +1.82      190  |   +0.69  968 |   +1.13  499 |  +19.73  186 |  Syracuse
 564  Jack Benter               =  +1.81      270  |   +1.33  486 |   +0.48 1071 |   +9.01  773 |  Purdue
 565  Elzie Harrington          =  +1.81      284  |   +1.16  591 |   +0.65  903 |  +12.27  552 |  San Diego St.
 566  Jaden Bailes              =  +1.81      172  |   +0.73  916 |   +1.07  549 |  +15.36  371 |  Seattle U
 567  Isaiah Elohim             =  +1.80      259  |   +1.15  595 |   +0.66  895 |  +15.18  387 |  Virginia Tech
 568  Bobby Durkin              =  +1.80      265  |   +1.39  444 |   +0.41 1149 |  +11.09  621 |  Minnesota
 569  Sader Servilus            =  +1.80      118  |   +0.50 1151 |   +1.29  403 |  +12.81  517 |  Valparaiso
 570  Kobi Pearson              =  +1.79      123  |   +0.79  873 |   +1.00  592 |  +13.29  482 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Ofri Naveh                =  +1.79      253  |   +0.90  783 |   +0.89  671 |   +3.69 1229 |  Middle Tenn.
 572  Aden Holloway             =  +1.79      280  |   +1.59  359 |   +0.20 1421 |   +3.71 1228 |  Alabama
 573  Nordin Kapic              =  +1.79      295  |   +1.49  397 |   +0.30 1290 |   +2.23 1374 |  Campbell
 574  Chris Howell              =  +1.79      166  |   +1.20  562 |   +0.58  966 |  +13.44  475 |  New Mexico
 575  Jax Kerr                  =  +1.78      150  |   +1.62  349 |   +0.16 1458 |  +18.36  237 |  Saint Louis
 576  Kevin Overton             =  +1.78      208  |   -0.19 1880 |   +1.98  121 |  +16.70  302 |  Auburn
 577  Brayden Fagbemi           =  +1.78       97  |   +0.21 1464 |   +1.57  263 |  +16.52  311 |  UC Davis
 578  Andrew Alekseyenko        =  +1.78      234  |   +0.49 1164 |   +1.29  407 |   +1.22 1456 |  Colgate
 579  Jonathan Barton           =  +1.77      166  |   -0.66 2348 |   +2.43   53 |  +10.48  672 |  Towson
 580  Aaron McBride             =  +1.77      275  |   +0.47 1189 |   +1.29  405 |   +5.62 1046 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Jaden Brown               =  +1.77      120  |   +0.17 1507 |   +1.60  254 |  +12.64  530 |  Fairfield
 582  Iyran Francis Jr.         =  +1.76      182  |   +1.10  626 |   +0.67  884 |   +8.99  777 |  Louisiana Tech
 583  Braeden Shrewsberry       =  +1.76      373  |   +2.39  116 |   -0.64 2339 |  +10.69  651 |  Notre Dame
 584  Kash Polk                 =  +1.75      181  |   +1.08  635 |   +0.67  879 |   +4.60 1147 |  Jacksonville St.
 585  Maper Maker               =  +1.75      100  |   +2.03  209 |   -0.28 1967 |  +21.83  126 |  Arkansas
 586  Jace Whiting              =  +1.74      218  |   +1.44  418 |   +0.30 1287 |  +10.35  679 |  UTEP
 587  Cooper Bowser             =  +1.74      290  |   +0.27 1385 |   +1.47  307 |  +14.07  434 |  Arkansas
 588  Jeremiah Anderson         =  +1.74      227  |   +0.79  875 |   +0.95  627 |   +1.28 1452 |  Merrimack
 589  Magoon Gwath              =  +1.74      186  |   -0.18 1872 |   +1.92  130 |  +17.57  270 |  DePaul
 590  Trey McKenney             =  +1.73      401  |   +2.18  159 |   -0.45 2135 |   +6.23  989 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Styles Phipps             =  +1.73      284  |   +0.43 1224 |   +1.30  397 |  +12.24  553 |  Nevada
 592  Ayden Evans               =  +1.73      236  |   +0.13 1546 |   +1.60  251 |   +1.17 1460 |  Maine
 593  Amani Hansberry           =  +1.73      316  |   +1.69  321 |   +0.04 1593 |  +13.89  451 |  Virginia Tech
 594  Marcus Spears Jr.         =  +1.73      240  |   +0.24 1433 |   +1.49  293 |  +20.07  178 |  Texas
 595  Derwin Hodge              =  +1.73      160  |   +0.56 1090 |   +1.16  479 |   +4.31 1178 |  South Carolina St.
 596  Dorian Finister           =  +1.73      204  |   -0.01 1683 |   +1.73  189 |  +10.19  689 |  Charlotte
 597  Logan Imes                =  +1.73      250  |   +0.73  922 |   +1.00  597 |  +10.72  649 |  Notre Dame
 598  Koree Cotton              =  +1.72      245  |   +0.15 1527 |   +1.57  262 |  +15.65  355 |  DePaul
 599  Max Weisbrod              =  +1.72      340  |   +3.36   20 |   -1.64 3061 |   +4.97 1117 |  NIU
 600  KJ Younger                =  +1.72      182  |   +0.80  864 |   +0.92  645 |  +16.67  303 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  CJ Shaw                   =  +1.72      219  |   +0.25 1418 |   +1.47  303 |  +14.78  401 |  UC Santa Barbara
 602  Efeosa Oliogu-Elabor      =  +1.71      242  |   +0.81  856 |   +0.90  660 |  +15.57  357 |  George Mason
 603  Joshua Dent               =  +1.71      412  |   +1.81  279 |   -0.10 1748 |   +8.08  848 |  Saint Mary's (CA)
 604  Jakub Szumert             =  +1.71      254  |   +0.29 1365 |   +1.42  340 |  +15.46  365 |  SMU
 605  Brooklyn Hicks            =  +1.71      302  |   +0.57 1088 |   +1.14  494 |   +2.39 1357 |  CSUN
 606  DeMarcus Surratt          =  +1.70      201  |   +0.96  719 |   +0.74  806 |   +0.01 1567 |  Bellarmine
 607  Chris Johnson             =  +1.70      257  |   +1.44  422 |   +0.26 1346 |  +17.60  266 |  Oregon St.
 608  Isaiah Henry              =  +1.70      309  |   +1.26  528 |   +0.44 1117 |   -2.55 1830 |  Queens (NC)
 609  Anthony Ponga             =  +1.70      250  |   +1.29  511 |   +0.41 1154 |   +4.35 1173 |  Cal St. Fullerton
 610  Niccolo Moretti           =  +1.69      291  |   +1.32  491 |   +0.37 1196 |  +10.60  659 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Koren Johnson             =  +1.69      144  |   +0.20 1475 |   +1.50  290 |   +9.94  709 |  Portland St.
 612  Qayden Samuels            =  +1.69      232  |   +1.82  277 |   -0.12 1783 |   +6.01 1013 |  Alabama
 613  Tavari Johnson            =  +1.69      265  |   +1.37  464 |   +0.32 1257 |   +5.41 1063 |  Col. of Charleston
 614  Marcus Millender          =  +1.69      302  |   +1.30  508 |   +0.39 1167 |   +9.89  713 |  Georgia
 615  Jaxon Johnson             =  +1.69      147  |   +0.99  695 |   +0.70  849 |   +9.39  741 |  Utah
 616  Jayden Tyler              =  +1.69      140  |   +0.54 1115 |   +1.15  493 |   +4.29 1179 |  Youngstown St.
 617  Braydon Hawthorne         =  +1.69      161  |   +1.04  661 |   +0.65  906 |  +11.65  590 |  Kentucky
 618  Chaz Watson               =  +1.69      244  |   +1.41  441 |   +0.28 1326 |   +7.74  866 |  Arkansas St.
 619  Kaden Gumbs               =  +1.68      226  |   +0.95  729 |   +0.73  812 |  +19.51  197 |  Texas St.
 620  Martin Kheil              =  +1.68      166  |   -0.31 1993 |   +1.99  119 |   +9.80  720 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Barrington Hargress       =  +1.68      325  |   +0.96  725 |   +0.72  828 |   +5.92 1022 |  Colorado
 622  Finley Bizjack            =  +1.68      249  |   +0.57 1082 |   +1.10  521 |  +15.53  360 |  West Virginia
 623  Ishan Sharma              =  +1.68      297  |   +1.77  294 |   -0.09 1738 |  +10.86  641 |  Saint Louis
 624  Cord Stansberry           =  +1.67       96  |   +1.05  656 |   +0.62  931 |  +19.19  208 |  Missouri
 625  Kyle Jorgensen            =  +1.67      321  |   +0.60 1056 |   +1.07  551 |   +5.62 1048 |  Colorado St.
 626  Tristan Vukotic           =  +1.67      106  |   +1.20  565 |   +0.47 1085 |  +13.54  471 |  Rice
 627  Samis Calderon            =  +1.66      242  |   +0.12 1553 |   +1.54  274 |   +9.61  725 |  Butler
 628  Ade Popoola               =  +1.66      245  |   +0.79  872 |   +0.87  681 |  +14.06  437 |  DePaul
 629  Justin Neely              =  +1.66      183  |   +2.08  187 |   -0.42 2107 |   +9.04  770 |  Colorado
 630  Max Vanlaningham          =  +1.66      112  |   +0.17 1510 |   +1.49  292 |   +3.94 1210 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Tyler Bike                =  +1.66      366  |   +0.32 1340 |   +1.33  386 |   +0.11 1562 |  New Hampshire
 632  Layne Taylor              =  +1.66      383  |   +0.98  698 |   +0.68  871 |   +5.20 1090 |  Arkansas St.
 633  Eric Michaels             =  +1.66      237  |   +0.37 1288 |   +1.28  412 |   +4.40 1163 |  American
 634  Jimmy Oladokun Jr.        =  +1.65      245  |   +0.14 1536 |   +1.51  282 |   +7.54  884 |  Rice
 635  Zach Bleshoy              =  +1.65      223  |   +1.69  323 |   -0.04 1679 |   +7.54  883 |  Chattanooga
 636  Filip Petkovski           =  +1.65      221  |   +0.63 1030 |   +1.02  579 |   +7.45  894 |  UT Martin
 637  Emmanuel Kanga            =  +1.64      189  |   +0.24 1438 |   +1.41  345 |  +16.33  321 |  George Mason
 638  Myles Rigsby              =  +1.64      247  |   -0.24 1922 |   +1.87  139 |  +11.49  600 |  Tulsa
 639  Owen Freeman              =  +1.64      142  |   +2.22  148 |   -0.58 2287 |  +16.81  298 |  Auburn
 640  Joey Chammaa              =  +1.64      343  |   +0.79  868 |   +0.84  709 |   +6.72  948 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Jackson Keith             =  +1.64      216  |   +0.81  854 |   +0.82  729 |  +13.69  462 |  Davidson
 642  Michael Phillips II       =  +1.64      134  |   +0.68  979 |   +0.96  622 |  +23.12   94 |  Marquette
 643  Connor Igoe               =  +1.64      326  |   -0.10 1788 |   +1.74  184 |   +7.25  909 |  Columbia
 644  Denton Forsythe           =  +1.62      137  |   +0.66  996 |   +0.96  621 |  +16.98  292 |  Tulsa
 645  Juslin Bodo Bodo          =  +1.62      150  |   +1.15  596 |   +0.47 1076 |  +18.10  244 |  Baylor
 646  Jaland Lowe               =  +1.62      384  |   +1.83  269 |   -0.21 1895 |  +10.38  678 |  Georgetown
 647  Josh Pascarelli           =  +1.61      364  |   +0.32 1342 |   +1.29  404 |   +3.59 1240 |  Colorado St.
 648  Ben Defty                 =  +1.61      178  |   +0.33 1334 |   +1.28  413 |  +17.76  256 |  Arizona St.
 649  Elisee Assui              =  +1.61      239  |   +1.12  614 |   +0.49 1058 |  +13.51  473 |  Florida St.
 650  Jayden Thomas             =  +1.61      159  |   +0.66  995 |   +0.95  633 |   +3.19 1283 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  TJ Nadeau                 =  +1.61      294  |   +1.06  648 |   +0.54 1005 |   +3.79 1223 |  Tulane
 652  Terrence Hill Jr.         =  +1.60      284  |   +0.03 1649 |   +1.57  264 |   +7.61  876 |  Tennessee
 653  Brewer Carruth            =  +1.60      111  |   -0.10 1783 |   +1.70  201 |   +4.34 1175 |  Southern Miss.
 654  Rikus Schulte             =  +1.60      178  |   +1.07  644 |   +0.54 1013 |  +12.94  504 |  Fordham
 655  Will Felton               =  +1.60      211  |   +0.41 1250 |   +1.19  462 |   +7.56  881 |  N.C. A&T
 656  Jordan Frison             =  +1.60      254  |   +1.68  329 |   -0.08 1730 |  +10.68  655 |  Wichita St.
 657  Fedor Zugic               =  +1.60      213  |   +0.43 1225 |   +1.17  478 |  +10.57  662 |  Santa Clara
 658  Aiden Argabright          =  +1.59      327  |   +0.87  807 |   +0.73  818 |   +7.29  905 |  Richmond
 659  Mekhi Mason               =  +1.59      329  |   +1.15  592 |   +0.44 1120 |   +7.16  916 |  San Jose St.
 660  Isaiah Sy                 =  +1.59      203  |   -0.14 1826 |   +1.73  187 |  +12.65  529 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Sam Brown                 =  +1.59      319  |   +0.85  822 |   +0.75  797 |  +12.29  551 |  Davidson
 662  Tariq Francis             =  +1.59      272  |   +1.41  436 |   +0.17 1445 |   +8.44  824 |  Rutgers
 663  Noah Barnett              =  +1.59      303  |   +2.58   86 |   -0.99 2691 |   +0.78 1490 |  Vermont
 664  Panagiotis Pagonis        =  +1.59      223  |   +0.72  934 |   +0.87  690 |   +3.80 1221 |  Drexel
 665  AJ Levine                 =  +1.59      127  |   +0.42 1233 |   +1.16  481 |   +8.95  779 |  Penn
 666  Matas Buteliauskas        =  +1.58       91  |   -0.29 1975 |   +1.87  140 |  +10.11  697 |  Buffalo
 667  Jaquay Randolph           =  +1.58      321  |   +1.20  567 |   +0.38 1188 |   +0.49 1522 |  Portland St.
 668  Justin Nordin             =  +1.57      126  |   +0.12 1560 |   +1.46  313 |   +0.96 1471 |  Navy
 669  Riccardo Greppi           =  +1.57      169  |   -0.17 1852 |   +1.74  185 |   +0.44 1530 |  Sam Houston
 670  Jelani Hamilton           =  +1.57      229  |   +2.13  169 |   -0.56 2261 |   +5.29 1079 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Amare Bynum               =  +1.57      351  |   +1.87  256 |   -0.30 1992 |   +7.26  907 |  Ohio St.
 672  Jamari McDowell           =  +1.57      251  |   +2.17  162 |   -0.60 2303 |  +12.78  520 |  Wake Forest
 673  Eetu Heinonen             =  +1.57      108  |   +0.11 1568 |   +1.46  314 |  +20.00  179 |  Davidson
 674  Jordy Barnes              =  +1.56      287  |   +0.48 1183 |   +1.09  537 |   +3.99 1203 |  Utah Valley
 675  Money Williams            =  +1.56      291  |   +1.17  585 |   +0.39 1169 |   +9.86  714 |  Boston College
 676  Malachi Richmond          =  +1.56      195  |   +1.07  646 |   +0.50 1052 |   -2.74 1843 |  Eastern Wash.
 677  Darrel Yepdo              =  +1.56      163  |   +1.10  625 |   +0.46 1087 |   +4.10 1196 |  Vermont
 678  Rashad King               =  +1.56      418  |   +0.67  989 |   +0.89  673 |   +0.35 1543 |  Northeastern
 679  Zaide Lowery              =  +1.56      198  |   -0.16 1841 |   +1.71  198 |   +8.68  803 |  Dayton
 680  Josh Gatete               =  +1.56      189  |   +0.97  706 |   +0.58  964 |   +5.65 1040 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Jimmie Williams           =  +1.56      202  |   +0.94  744 |   +0.62  932 |   +9.98  706 |  Ohio St.
 682  Jaxson Thompson           =  +1.56      292  |   +1.48  403 |   +0.08 1551 |   +6.17  996 |  Rice
 683  Michael Mora              =  +1.55      202  |   +0.65 1005 |   +0.90  663 |  +13.39  478 |  Wyoming
 684  Jake Wilkins              =  +1.55      259  |   +1.19  573 |   +0.36 1215 |   +9.32  743 |  California
 685  Mark Mitchell             =  +1.55      242  |   +1.58  361 |   -0.04 1677 |  +16.34  320 |  Missouri
 686  Gavin Sykes               =  +1.54      253  |   +0.20 1468 |   +1.34  382 |  +12.45  542 |  TCU
 687  Christian Jeffrey         =  +1.54      209  |   -0.69 2380 |   +2.24   74 |   +8.88  785 |  Loyola Chicago
 688  Brayden O'Connor          =  +1.54      323  |   -0.10 1780 |   +1.64  230 |  +13.35  479 |  George Mason
 689  Davion Hill               =  +1.54      241  |   +2.06  192 |   -0.52 2222 |  +10.74  646 |  San Diego
 690  Dorian Grosber            =  +1.54      420  |   +0.90  781 |   +0.64  917 |   +0.38 1539 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Ian Jackson               =  +1.53      314  |   +0.59 1072 |   +0.95  629 |  +15.21  381 |  St. John's (NY)
 692  Chase Walker              =  +1.53      190  |   +2.77   59 |   -1.24 2845 |   +8.63  808 |  Illinois St.
 693  Makaih Williams           =  +1.53      173  |   +1.13  601 |   +0.39 1168 |  +15.91  343 |  Grand Canyon
 694  Bruno Alocen              =  +1.52      163  |   +0.32 1348 |   +1.21  448 |   +9.00  775 |  Valparaiso
 695  Riley Kugel               =  +1.52      261  |   +1.77  291 |   -0.25 1933 |   +7.39  900 |  UCF
 696  JaQualon "JQ" Roberts     =  +1.52      134  |   +0.43 1227 |   +1.09  532 |  +16.57  310 |  Davidson
 697  BJ Plummer                =  +1.52      208  |   -0.03 1698 |   +1.54  272 |   -0.39 1598 |  North Florida
 698  RJ Smith                  =  +1.52      182  |   -0.15 1835 |   +1.67  218 |  +14.27  428 |  UC Santa Barbara
 699  Jayden Jones              =  +1.52      187  |   -0.15 1831 |   +1.66  219 |   +1.94 1400 |  Tennessee St.
 700  Isaiah Brown              =  +1.51      138  |   +0.95  728 |   +0.56  990 |  +14.00  441 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Corey Stephenson          =  +1.51      264  |   +0.19 1494 |   +1.33  390 |  +16.96  294 |  Ole Miss
 702  Grayson Grove             =  +1.51      207  |   +1.66  332 |   -0.15 1815 |  +11.46  601 |  Minnesota
 703  Parker Robinson           =  +1.51      123  |   +1.24  542 |   +0.27 1329 |  +20.73  161 |  Oklahoma St.
 704  Trent Egbiremolen         =  +1.51      431  |   +1.50  393 |   +0.01 1624 |   +7.24  911 |  Siena
 705  Kennard Davis Jr.         =  +1.51      293  |   +0.46 1199 |   +1.04  566 |  +13.40  477 |  Missouri
 706  Elijah Moore              =  +1.50      263  |   +1.09  633 |   +0.41 1143 |   +8.71  797 |  McNeese
 707  Tylen Riley               =  +1.50      176  |   +0.90  782 |   +0.60  951 |  +12.68  526 |  Cincinnati
 708  Davion Hannah             =  +1.50      130  |   -0.23 1915 |   +1.73  192 |  +19.25  207 |  South Carolina
 709  Ahmere Carson             =  +1.50      259  |   +1.02  671 |   +0.48 1070 |   -0.09 1581 |  Green Bay
 710  Amarri Monroe             =  +1.50      211  |   +1.76  299 |   -0.26 1942 |  +14.06  436 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Eli Herbert               =  +1.49      228  |   +1.50  389 |   -0.01 1646 |   +4.53 1151 |  Liberty
 712  Michael Zanoni            =  +1.49      368  |   +1.47  406 |   +0.02 1615 |   +3.90 1217 |  Penn
 713  Adrian Myers              =  +1.48      257  |   +0.41 1248 |   +1.08  546 |   +7.98  853 |  James Madison
 714  Lamine Niang              =  +1.48       88  |   +0.24 1435 |   +1.24  427 |  +10.85  642 |  CSUN
 715  CJ O'Hara                 =  +1.48      267  |   +0.77  888 |   +0.71  834 |  +10.43  673 |  Wright St.
 716  Bubz Alvarez              =  +1.48      187  |   +0.77  887 |   +0.71  840 |   +7.45  893 |  Houston Christian
 717  Mason Klabo               =  +1.48      251  |   +2.28  140 |   -0.80 2498 |   +7.43  896 |  Illinois St.
 718  Teagan Moore              =  +1.47      279  |   +0.48 1174 |   +0.98  605 |   +3.31 1270 |  Western Ky.
 719  Maxim Klitschko           =  +1.47      159  |   +0.83  836 |   +0.64  916 |   +6.35  974 |  East Carolina
 720  Chadlyn Traylor           =  +1.47      226  |   +0.97  714 |   +0.50 1049 |  +12.47  540 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Josiah Sanders            =  +1.47       99  |   +1.34  481 |   +0.13 1496 |   -0.00 1573 |  Montana
 722  Avantae Parker            =  +1.46      281  |   +0.64 1017 |   +0.82  730 |   -1.22 1671 |  Queens (NC)
 723  Chuck Bailey III          =  +1.46      240  |   +1.05  652 |   +0.41 1146 |   +9.14  762 |  Delaware
 724  Eli Shetlar               =  +1.46      200  |   +0.26 1408 |   +1.20  453 |   +6.15 1000 |  Drake
 725  Kaleb Banks               =  +1.46      153  |   +0.49 1169 |   +0.97  614 |  +12.61  534 |  Tulsa
 726  Tanner Toolson            =  +1.46      293  |   +1.93  229 |   -0.48 2173 |  +13.58  468 |  TCU
 727  Malachi Moreno            =  +1.46      281  |   +2.19  153 |   -0.74 2439 |   +6.65  953 |  Kentucky
 728  M.J. Wardlow              =  +1.45      171  |   +1.55  374 |   -0.10 1754 |   +9.13  763 |  Lamar University
 729  PJ Haggerty               =  +1.45      323  |   +0.16 1516 |   +1.29  408 |  +10.99  631 |  Texas A&M
 730  Todd Brogna               =  +1.45      252  |   -0.00 1680 |   +1.45  321 |   -0.97 1649 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Dominic Eason             =  +1.44      219  |   +1.10  624 |   +0.34 1231 |   +8.18  839 |  Lamar University
 732  Tyler Jackson             =  +1.44      130  |   +0.96  722 |   +0.48 1067 |   -1.23 1674 |  Hampton
 733  Jermaine Washington       =  +1.44      259  |   +0.66  998 |   +0.78  769 |   -2.35 1809 |  New Mexico St.
 734  Kory Mincy                =  +1.44      286  |   +0.32 1344 |   +1.12  506 |  +12.21  557 |  South Carolina
 735  Diego Trejo-Delgado       =  +1.43      162  |   +0.99  693 |   +0.44 1114 |   +2.09 1386 |  Idaho
 736  Davante Hackett           =  +1.43      193  |   +1.22  550 |   +0.21 1407 |   +7.49  890 |  Tennessee Tech
 737  Elijah Price              =  +1.43      299  |   +1.10  622 |   +0.33 1250 |  +10.56  664 |  Nevada
 738  Elliot Cadeau             =  +1.42      383  |   +0.33 1335 |   +1.09  533 |   +6.58  957 |  Michigan
 739  RJ Johnson                =  +1.42      277  |   +0.06 1614 |   +1.36  369 |   +7.21  912 |  Mississippi St.
 740  Lino Mark                 =  +1.42      275  |   +1.34  480 |   +0.08 1555 |   +8.24  836 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Kajus Kublickas           =  +1.42      268  |   +0.51 1147 |   +0.91  654 |   +1.09 1465 |  South Dakota
 742  Rob Lee Jr.               =  +1.42      225  |   +1.06  650 |   +0.36 1202 |   +7.63  874 |  Western Mich.
 743  Shane Pendergrass         =  +1.42      153  |   +0.64 1023 |   +0.78  765 |  +17.02  289 |  George Mason
 744  Alex Dickeson             =  +1.42      284  |   +0.88  790 |   +0.53 1020 |   +6.89  936 |  Colorado
 745  Rolyns Aligbe             =  +1.41      174  |   -0.21 1899 |   +1.62  242 |  +15.66  353 |  Xavier
 746  Pop Isaacs                =  +1.41      297  |   +0.71  955 |   +0.70  853 |   +8.72  796 |  Oklahoma
 747  Fynn Lastring             =  +1.40      166  |   +0.64 1020 |   +0.76  785 |   +8.58  809 |  New Mexico
 748  Derek Rollins             =  +1.40      127  |   +0.62 1041 |   +0.78  761 |   +1.26 1454 |  Lindenwood
 749  Bubu Benjamin             =  +1.40      260  |   +0.30 1358 |   +1.10  525 |   +6.50  964 |  Old Dominion
 750  Derrion Reid              =  +1.40      299  |   +0.17 1511 |   +1.23  435 |   +8.93  780 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Jadis Jones               =  +1.40      175  |   -0.22 1905 |   +1.61  243 |  +12.08  564 |  Southern California
 752  Corneilous Williams       =  +1.39      183  |   +2.18  156 |   -0.79 2491 |   +5.32 1073 |  Memphis
 753  Brant Byers               =  +1.39      232  |   +0.02 1665 |   +1.38  362 |   +6.96  934 |  Penn St.
 754  Roor Akhuar               =  +1.39      199  |   +0.31 1353 |   +1.08  539 |  +11.26  610 |  Fordham
 755  Dominik Robinson          =  +1.39      132  |   +1.30  506 |   +0.09 1541 |   +4.35 1174 |  Washington St.
 756  Louie Semona              =  +1.39      151  |   +1.17  584 |   +0.22 1391 |  +10.39  677 |  Illinois St.
 757  Kai Shinholster           =  +1.39      151  |   +0.48 1184 |   +0.91  651 |   +6.14 1001 |  Minnesota
 758  Jalen Pitre               =  +1.39      141  |   +0.92  769 |   +0.47 1075 |   +3.04 1299 |  Buffalo
 759  Taj Manning               =  +1.39      151  |   +0.39 1272 |   +1.00  593 |  +20.70  163 |  Iowa St.
 760  Kachi Nzeh                =  +1.39      252  |   +0.39 1274 |   +1.00  594 |   +6.50  962 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Augustinas Kiudulas       =  +1.39      221  |   -0.09 1772 |   +1.48  301 |   +8.53  814 |  Western Mich.
 762  Rob Dockery               =  +1.39      236  |   +0.22 1454 |   +1.17  473 |   +4.39 1164 |  La Salle
 763  Garrett Johnson           =  +1.39      292  |   +1.74  306 |   -0.35 2045 |  +10.40  675 |  South Fla.
 764  Quan Lax                  =  +1.39      142  |   +1.40  442 |   -0.01 1649 |   -1.80 1745 |  North Ala.
 765  Halvine Dzellat           =  +1.38      257  |   +0.10 1580 |   +1.28  409 |  +12.59  535 |  Seattle U
 766  Brad Longcor III          =  +1.38      281  |   +1.50  387 |   -0.12 1782 |   +8.16  842 |  Santa Clara
 767  Jeremiah Jackson          =  +1.38      319  |   +1.88  248 |   -0.50 2202 |   +6.68  951 |  Southern Ill.
 768  Jurian Dixon              =  +1.38       96  |   +0.91  772 |   +0.46 1096 |  +23.66   83 |  Virginia
 769  Donovan Criss             =  +1.37      145  |   +0.37 1292 |   +1.00  589 |  +13.79  459 |  UTEP
 770  Kavien Jones              =  +1.37      138  |   +0.37 1291 |   +1.00  591 |   +6.09 1007 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Ben Bradford              =  +1.37      261  |   +0.66  999 |   +0.71  839 |   +4.72 1139 |  Col. of Charleston
 772  Troy Plumtree             =  +1.36      117  |   +2.11  175 |   -0.75 2447 |   +0.43 1532 |  Cal Poly
 773  Marcus Kell               =  +1.36      265  |   +1.72  315 |   -0.35 2048 |   +8.45  823 |  Furman
 774  Joaquim Boumtje Boumtje   =  +1.36      231  |   +0.23 1440 |   +1.13  501 |  +11.91  570 |  Duke
 775  Neiko Mundey              =  +1.35       86  |   +0.72  930 |   +0.63  922 |  +24.93   56 |  Texas A&M
 776  Drew Cooper               =  +1.35      131  |   +0.85  823 |   +0.51 1038 |   -2.40 1815 |  Southeast Mo. St.
 777  Luke Moore                =  +1.35      225  |   +0.28 1379 |   +1.07  552 |   -3.58 1924 |  Central Ark.
 778  Caleb Foster              =  +1.35      211  |   +0.57 1083 |   +0.78  768 |  +11.55  595 |  Duke
 779  Kobe McDowell-White       =  +1.35      267  |   +1.49  396 |   -0.14 1803 |   +5.18 1092 |  Chattanooga
 780  Christian Reeves          =  +1.35      109  |   +1.30  501 |   +0.04 1587 |  +16.65  304 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Nils Cooper               =  +1.35      242  |   +0.33 1338 |   +1.02  580 |   +5.72 1035 |  UC Irvine
 782  Jonovan Wilkinson         =  +1.35      181  |   +1.01  678 |   +0.34 1241 |   +7.17  913 |  St. Thomas (MN)
 783  Arness Lawson             =  +1.35      178  |   +0.80  861 |   +0.55 1003 |  +10.40  676 |  Duquesne
 784  Frankquon Sherman         =  +1.34      198  |   +0.24 1424 |   +1.10  527 |  +14.51  415 |  High Point
 785  Alex Lloyd                =  +1.34      117  |   +1.28  517 |   +0.06 1567 |  +19.07  213 |  Florida
 786  Caleb Sanders             =  +1.34      325  |   +2.68   71 |   -1.34 2912 |   +3.61 1237 |  Tennessee Tech
 787  Mervedi Miteo             =  +1.34       92  |   +0.93  759 |   +0.41 1151 |  +15.73  349 |  Rutgers
 788  David Tubek               =  +1.34      223  |   +0.52 1136 |   +0.81  737 |   -1.63 1728 |  USC Upstate
 789  EJ Horton                 =  +1.33      131  |   -0.78 2452 |   +2.11   95 |   +9.31  744 |  North Texas
 790  Marcus Johnson            =  +1.33      245  |   +1.16  589 |   +0.16 1461 |  +10.67  656 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Promis N'Landu            =  +1.32      199  |   +0.91  775 |   +0.41 1147 |  +18.71  227 |  George Washington
 792  Ilia Ermakov              =  +1.32      272  |   +1.09  631 |   +0.23 1376 |  +10.52  667 |  St. Bonaventure
 793  Terrence Brown            =  +1.32      296  |   +0.49 1166 |   +0.83  720 |   +7.00  928 |  North Carolina
 794  Reid Cason                =  +1.32      132  |   +0.60 1062 |   +0.72  820 |  +11.84  579 |  UTEP
 795  Taylor Bol Bowen          =  +1.32      122  |   +0.93  755 |   +0.39 1171 |  +12.56  537 |  Oregon
 796  Tanner Davis              =  +1.32      100  |   +1.18  579 |   +0.14 1480 |  +11.27  609 |  Utah Valley
 797  Arne Osojnik              =  +1.32      105  |   -0.32 2003 |   +1.63  236 |   +1.93 1403 |  Northwestern St.
 798  Jacolb Fredson-Cole       =  +1.31      337  |   +1.69  324 |   -0.38 2073 |   +5.23 1084 |  Georgia St.
 799  Ryan Jackson, Jr.         =  +1.31      110  |   +0.93  760 |   +0.38 1179 |  +12.71  522 |  UTEP
 800  Owen Foxwell              =  +1.31      319  |   +0.52 1140 |   +0.80  754 |   +4.76 1135 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Cooper Campbell           =  +1.31      251  |   +1.37  462 |   -0.06 1706 |   +3.96 1207 |  Liberty
 802  Kam Craft                 =  +1.31      327  |   +1.28  520 |   +0.03 1602 |   +8.28  834 |  Georgia Tech
 803  Kolton Mitchell           =  +1.31      228  |   +1.53  378 |   -0.23 1906 |   +6.99  929 |  Ohio
 804  Ben Waller                =  +1.31      147  |   +1.44  417 |   -0.14 1797 |   +1.93 1402 |  UC Riverside
 805  Caden Powell              =  +1.30      190  |   +0.65 1008 |   +0.65  898 |  +13.06  499 |  Baylor
 806  DaKari Spear              =  +1.30      138  |   -1.20 2781 |   +2.50   47 |  +20.58  165 |  Texas Tech
 807  Malik Reneau              =  +1.30      207  |   +1.00  691 |   +0.30 1277 |  +16.05  337 |  Miami (FL)
 808  Trent Mosquera            =  +1.30      287  |   +1.39  446 |   -0.09 1734 |   +5.15 1093 |  Tennessee Tech
 809  Jake Wahlin               =  +1.30      247  |   +0.40 1260 |   +0.90  662 |  +12.46  541 |  BYU
 810  Parker Friedrichsen       =  +1.30      139  |   +1.00  688 |   +0.30 1281 |   +9.05  768 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Johan Munch               =  +1.30      186  |   +0.82  850 |   +0.48 1069 |  +12.05  566 |  SMU
 812  Kaiden Bailey             =  +1.30      145  |   +0.44 1222 |   +0.86  697 |  +11.67  589 |  Georgia Tech
 813  Armandas Bancevicius      =  +1.28      120  |   +0.19 1477 |   +1.09  535 |   +9.00  776 |  UT Martin
 814  Nathan De Sousa           =  +1.28      168  |   +1.87  259 |   -0.58 2288 |   +8.58  810 |  Gonzaga
 815  Macon Emory               =  +1.28      174  |   +0.66  991 |   +0.61  936 |  +12.89  509 |  Tulsa
 816  Giannos Xanthopoulos      =  +1.28       99  |   -0.54 2251 |   +1.82  162 |   +3.93 1212 |  New Hampshire
 817  Shane Cherry              =  +1.28      208  |   +0.95  731 |   +0.33 1252 |   -1.29 1687 |  Mercer
 818  Roddie Anderson III       =  +1.27      273  |   +0.10 1577 |   +1.17  471 |  +10.70  650 |  Seton Hall
 819  Billy White III           =  +1.27      222  |   +2.16  163 |   -0.89 2589 |  +11.70  588 |  SMU
 820  Lachlan Crate             =  +1.27      214  |   -0.12 1798 |   +1.39  356 |  +18.51  233 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Devin Williams            =  +1.27      198  |   +0.71  950 |   +0.56  994 |  +10.91  635 |  Seton Hall
 822  Bilal Abdur-Rahman        =  +1.26      156  |   -0.08 1760 |   +1.35  381 |   +0.78 1489 |  Alabama A&M
 823  Pharaoh Compton           =  +1.26      130  |   +1.26  527 |   -0.00 1640 |   +7.12  920 |  Oregon
 824  Evan Chatman              =  +1.26      170  |   -0.80 2471 |   +2.06  104 |  +14.59  411 |  Baylor
 825  Deron Rippey Jr.          =  +1.26      110  |   -0.18 1873 |   +1.44  329 |  +17.27  279 |  Duke
 826  Christian Martin          =  +1.26      109  |   +0.15 1526 |   +1.11  515 |   +7.04  925 |  Massachusetts
 827  Paulius Murauskas         =  +1.25      354  |   +0.99  696 |   +0.27 1335 |  +12.41  544 |  Arizona St.
 828  Gabriel Landeira          =  +1.25      143  |   +0.76  892 |   +0.49 1060 |  +13.68  463 |  Georgetown
 829  Caleb Embeya              =  +1.25      176  |   +1.13  607 |   +0.12 1504 |   +8.05  849 |  Towson
 830  AJ Bates                  =  +1.25      114  |   +0.13 1549 |   +1.12  502 |  +21.75  130 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  JRob Croy                 =  +1.25      185  |   +1.63  348 |   -0.38 2074 |  +17.16  283 |  Arizona St.
 832  Rene D'Amelio             =  +1.25      164  |   +0.19 1484 |   +1.06  561 |   +4.02 1202 |  California Baptist
 833  Mike James                =  +1.25      322  |   -0.39 2075 |   +1.63  234 |  +10.58  660 |  South Fla.
 834  Moussa Konare             =  +1.24      153  |   +0.20 1473 |   +1.04  567 |   +5.00 1112 |  Western Ky.
 835  Dominick Nelson           =  +1.24      292  |   +0.32 1345 |   +0.92  648 |   +2.72 1327 |  Utah Valley
 836  Davis Fogle               =  +1.23      340  |   +0.26 1410 |   +0.98  610 |   +6.74  947 |  Gonzaga
 837  Alex Wilkins              =  +1.23      267  |   +1.29  513 |   -0.06 1701 |   +6.01 1012 |  Kentucky
 838  Ven-Allen Lubin           =  +1.23      311  |   +0.70  962 |   +0.54 1015 |  +14.04  440 |  NC State
 839  Kyran Tilley              =  +1.23      260  |   +0.02 1664 |   +1.21  443 |   +5.38 1066 |  Louisiana Tech
 840  Kayde Dotson              =  +1.23      120  |   +0.21 1455 |   +1.02  585 |   +3.19 1284 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jack Janicki              =  +1.23      104  |   +0.79  866 |   +0.43 1123 |  +13.48  474 |  Wisconsin
 842  Caden Wilkins             =  +1.23      217  |   +1.12  613 |   +0.11 1519 |   +5.80 1028 |  St. Thomas (MN)
 843  DANIEL.JAMES              =  +1.23      134  |   +0.03 1650 |   +1.20  455 |   +5.95 1018 |  Central Conn. St.
 844  Zach Halligan             =  +1.23      148  |   -0.14 1825 |   +1.37  366 |  +10.57  663 |  Akron
 845  London Praytor            =  +1.23      122  |   +0.28 1377 |   +0.94  636 |   +1.98 1394 |  Montana St.
 846  Cole Cloer                =  +1.22      233  |   +0.72  931 |   +0.50 1048 |   +5.14 1096 |  Alabama
 847  Lase Olalere              =  +1.22      234  |   +0.11 1573 |   +1.12  507 |   +2.55 1342 |  Charleston So.
 848  Sir Issac Herron          =  +1.22      101  |   +0.51 1144 |   +0.71  837 |   +5.68 1038 |  Temple
 849  Will Garlock              =  +1.22      172  |   +0.46 1204 |   +0.76  782 |   +5.36 1070 |  Wisconsin
 850  Drayton Jones             =  +1.22      270  |   +0.80  859 |   +0.42 1136 |   +8.72  795 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Landon Vanderwarker       =  +1.22      161  |   -0.38 2070 |   +1.60  256 |   +5.95 1017 |  Kent St.
 852  Tyrell Ward               =  +1.22       98  |   +1.09  634 |   +0.13 1487 |  +17.48  272 |  VCU
 853  Kaden Johnson             =  +1.21      196  |   +0.08 1601 |   +1.14  497 |   +5.51 1056 |  Eastern Mich.
 854  Ty Owens                  =  +1.21      259  |   +1.03  667 |   +0.18 1442 |   +5.01 1108 |  Tennessee Tech
 855  Damarien Yates            =  +1.21      116  |   -0.06 1732 |   +1.27  418 |   -1.05 1657 |  North Ala.
 856  Khoi Thurmon              =  +1.20      153  |   +0.02 1657 |   +1.18  470 |   +7.59  879 |  Old Dominion
 857  Jameel Brown              =  +1.20      167  |   -0.28 1972 |   +1.48  299 |   +8.63  807 |  Delaware
 858  Jayden Riley              =  +1.19      104  |   +0.25 1414 |   +0.94  635 |   +3.46 1261 |  SIUE
 859  Cam Miles                 =  +1.19      326  |   +1.68  326 |   -0.49 2188 |   +1.98 1395 |  UNLV
 860  Josh Omojafo              =  +1.19      233  |   +1.19  571 |   -0.00 1641 |  +10.05  701 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  TJ Drain                  =  +1.19      110  |   +1.01  681 |   +0.18 1436 |   +7.91  856 |  Liberty
 862  Vincent Neugebauer        =  +1.19      219  |   -0.18 1864 |   +1.37  367 |   +3.65 1234 |  Belmont
 863  Tyler Doyle               =  +1.19      328  |   +1.03  666 |   +0.16 1460 |   -4.40 2006 |  Bellarmine
 864  Kevin Patton Jr.          =  +1.19      200  |   +1.17  586 |   +0.02 1612 |   -5.06 2071 |  Bethune-Cookman
 865  Torian Lee                =  +1.19      111  |   +0.28 1375 |   +0.90  659 |   +9.41  739 |  UC Irvine
 866  Luke Gray                 =  +1.19      220  |   +0.49 1170 |   +0.70  850 |   +0.29 1550 |  Oral Roberts
 867  Kendall Campbell          =  +1.18      177  |   +0.72  936 |   +0.46 1099 |   +5.85 1026 |  ETSU
 868  Isaac Hawkins             =  +1.18      161  |   +1.38  455 |   -0.20 1874 |   +4.51 1153 |  Utah Valley
 869  Ernas Valauskas           =  +1.18      100  |   +0.42 1235 |   +0.76  787 |  +11.57  594 |  Dartmouth
 870  Tunde Vahlberg Fasasi     =  +1.18      257  |   +0.72  927 |   +0.45 1106 |   +9.90  712 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Braeden Carrington        =  +1.17      310  |   +0.53 1121 |   +0.64  909 |   +4.38 1167 |  Wisconsin
 872  Brock Mendoza             =  +1.17      152  |   +1.21  560 |   -0.04 1676 |   -0.98 1651 |  Central Mich.
 873  Miles Byrd                =  +1.17      342  |   -0.18 1867 |   +1.35  377 |   +8.31  831 |  Providence
 874  Roman Domon               =  +1.17      379  |   +0.46 1208 |   +0.72  833 |  +16.35  318 |  Murray St.
 875  Braeden Smith             =  +1.17      380  |   +1.76  296 |   -0.59 2299 |  +10.52  668 |  Notre Dame
 876  Darren Buchanan Jr.       =  +1.16      259  |   +0.35 1311 |   +0.81  738 |   +7.43  895 |  Rutgers
 877  Goc Malual                =  +1.16       83  |   -1.35 2885 |   +2.51   45 |  +12.34  549 |  Colorado
 878  Miles Rubin               =  +1.16      240  |   +0.64 1022 |   +0.53 1023 |   +7.49  888 |  Tennessee
 879  Anthony Nimani            =  +1.16      246  |   +0.38 1279 |   +0.78  771 |   +5.59 1049 |  Cornell
 880  Beckett Currie            =  +1.16      313  |   +0.82  852 |   +0.34 1234 |   +0.18 1558 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Andreas Holst             =  +1.16       98  |   +1.82  273 |   -0.67 2365 |   +4.18 1189 |  FIU
 882  Hayden Tibbits            =  +1.16      407  |   +1.56  370 |   -0.40 2092 |   +4.19 1186 |  St. Thomas (MN)
 883  Conrad Luczynski          =  +1.15      132  |   +0.88  794 |   +0.27 1331 |   -2.26 1794 |  Central Mich.
 884  Jonathan Sanderson        =  +1.15      186  |   +1.09  628 |   +0.05 1572 |  +10.34  681 |  Notre Dame
 885  Cameron Lomax             =  +1.15      117  |   +2.05  199 |   -0.90 2611 |  +16.09  333 |  SMU
 886  Timothy Bollin            =  +1.15      255  |   -0.07 1740 |   +1.21  442 |   +2.37 1359 |  Brown
 887  Adrian Wooley             =  +1.14      324  |   +1.36  468 |   -0.22 1899 |   +5.37 1068 |  Louisville
 888  Jerrin Samuel             =  +1.14      133  |   +0.19 1478 |   +0.95  626 |  +11.16  618 |  Furman
 889  Trey Pearson              =  +1.14      111  |   -0.04 1710 |   +1.18  467 |  +18.98  218 |  High Point
 890  Taj Au-Duke               =  +1.14      299  |   +0.31 1349 |   +0.83  724 |   +9.99  705 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Jayson Petty              =  +1.14      261  |   -0.06 1725 |   +1.20  454 |   -3.36 1901 |  Central Mich.
 892  Kameron Foman             =  +1.14      261  |   +0.57 1086 |   +0.57  980 |   -6.25 2173 |  Chicago St.
 893  Gicarri Harris            =  +1.14      235  |   +1.36  470 |   -0.23 1907 |   +6.79  940 |  Purdue
 894  Trevon Lewis              =  +1.13      119  |   +0.41 1252 |   +0.73  816 |   -9.41 2450 |  Texas Southern
 895  Marqus Marion             =  +1.13      233  |   +0.39 1273 |   +0.74  801 |   +2.29 1368 |  ETSU
 896  Kenyon Giles              =  +1.13      293  |   +1.43  428 |   -0.30 1988 |  +10.50  671 |  Wichita St.
 897  Gavin Ripp                =  +1.13      287  |   +0.39 1269 |   +0.74  804 |   +5.97 1016 |  Pacific
 898  Jasen Green               =  +1.13      184  |   +1.20  569 |   -0.07 1711 |   +5.35 1071 |  Creighton
 899  Sin'Cere Jones            =  +1.13       87  |   +0.05 1635 |   +1.08  540 |  +18.86  223 |  Virginia Tech
 900  Dylan Williamson          =  +1.13      293  |   +0.35 1316 |   +0.78  767 |  +11.90  572 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Jahmere Tripp             =  +1.13      220  |   +1.24  540 |   -0.11 1769 |  +13.32  481 |  Rhode Island
 902  Bryce Slay                =  +1.13      321  |   +0.66  994 |   +0.46 1088 |   +6.46  966 |  Marshall
 903  Oskar Giltay              =  +1.13      145  |   -0.48 2182 |   +1.60  249 |  +12.41  543 |  UConn
 904  Ryan Beasley              =  +1.13      368  |   +0.72  937 |   +0.41 1153 |   +4.73 1138 |  Washington
 905  Vincent Delano            =  +1.13      190  |   +0.75  908 |   +0.38 1186 |   -3.98 1957 |  Northern Colo.
 906  Anton Bonke               =  +1.13      132  |   -0.08 1755 |   +1.21  452 |  +16.02  339 |  Michigan St.
 907  Darnell Lloyd IV          =  +1.12      154  |   -0.87 2523 |   +2.00  118 |   +5.63 1044 |  Boston U.
 908  Tamiel Green              =  +1.12      149  |   +0.88  797 |   +0.25 1359 |   -0.47 1609 |  Northern Ariz.
 909  Davian Williams           =  +1.12      193  |   +0.08 1593 |   +1.04  570 |  -10.81 2578 |  Prairie View
 910  Colin White               =  +1.12      108  |   +0.28 1382 |   +0.84  712 |  +10.76  645 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Rytis Petraitis           =  +1.12       86  |   +0.53 1128 |   +0.59  959 |  +12.87  512 |  New Mexico
 912  Brian Harris              =  +1.12       98  |   +0.42 1237 |   +0.70  847 |   +4.50 1154 |  South Carolina St.
 913  Kanaan Carlyle            =  +1.12      334  |   +1.08  639 |   +0.04 1597 |   +3.16 1285 |  Fla. Atlantic
 914  Rashaud Marshall          =  +1.11      187  |   -0.21 1898 |   +1.32  392 |   +0.22 1556 |  Austin Peay
 915  Trevor Mullin             =  +1.11      343  |   +0.86  817 |   +0.25 1353 |   -3.32 1897 |  Yale
 916  Elijah Jones              =  +1.11      216  |   +0.07 1610 |   +1.04  569 |  +13.90  449 |  George Mason
 917  Luke Laczkowski           =  +1.11       88  |   +0.30 1363 |   +0.81  736 |  +15.65  354 |  Saint Louis
 918  Beau Billingsley          =  +1.11      134  |   -0.43 2120 |   +1.53  280 |   +0.91 1477 |  A&M-Corpus Christi
 919  Jaxon Prunty              =  +1.10      130  |   +0.83  841 |   +0.27 1328 |   -1.09 1660 |  Western Caro.
 920  Boubacar Djigo            =  +1.10      112  |   +0.35 1310 |   +0.75  795 |  +11.06  623 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Thomas Bassong            =  +1.10      227  |   +0.46 1201 |   +0.64  915 |   +8.48  819 |  Mississippi St.
 922  Jake DiMichele            =  +1.10      192  |   +0.93  757 |   +0.17 1449 |  +11.03  627 |  Duquesne
 923  Dax Hall                  =  +1.10      173  |   +1.95  224 |   -0.85 2533 |  +12.34  548 |  New Mexico
 924  Justin Román              =  +1.10      202  |   -0.01 1690 |   +1.11  511 |   +4.36 1172 |  FIU
 925  Nino Carter-Smith         =  +1.10      111  |   +0.86  814 |   +0.24 1371 |   +7.93  855 |  NIU
 926  Kaden House               =  +1.10      231  |   +1.09  629 |   +0.00 1633 |   +4.54 1150 |  Maryland
 927  Damon Howard Jr           =  +1.10       90  |   -0.37 2069 |   +1.47  302 |  +11.96  569 |  Tennessee St.
 928  Ryan Mela                 =  +1.10      213  |   +0.39 1275 |   +0.71  842 |   +5.19 1091 |  Providence
 929  Cavin Holden              =  +1.09      265  |   +1.24  537 |   -0.15 1807 |   -1.92 1755 |  Montana St.
 930  Javan Simmons             =  +1.09      240  |   +0.97  710 |   +0.12 1503 |   +5.34 1072 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Vaughn Weems              =  +1.09      278  |   +0.84  828 |   +0.25 1355 |  +10.05  700 |  Nevada
 932  Jaylen Alexander          =  +1.09      217  |   -1.15 2761 |   +2.24   73 |   +0.39 1537 |  Kansas St.
 933  Arrinten Page             =  +1.09      214  |   +0.61 1054 |   +0.48 1064 |   +8.20  838 |  Providence
 934  Keoni Sacco               =  +1.09       85  |   +1.28  521 |   -0.19 1860 |  +13.27  485 |  Saint Joseph's
 935  Emmanuel Okorafor         =  +1.09      113  |   +0.86  812 |   +0.23 1382 |  +10.42  674 |  Wichita St.
 936  Khaafiq Myers             =  +1.09      299  |   +0.53 1123 |   +0.56  993 |   +5.86 1025 |  Saint Joseph's
 937  Ronnie Harrison           =  +1.09      267  |   +0.76  897 |   +0.33 1248 |   +0.99 1470 |  Washington St.
 938  Peyton McCollum           =  +1.09      139  |   +1.53  379 |   -0.44 2132 |  +16.33  324 |  Iowa
 939  Malik Mack                =  +1.09      368  |   +0.62 1037 |   +0.47 1084 |   +7.16  915 |  Providence
 940  Nick Townsend             =  +1.09      351  |   +0.57 1087 |   +0.52 1027 |   +7.34  904 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Mouhamed Sylla            =  +1.09      197  |   +0.96  724 |   +0.13 1492 |  +14.80  398 |  West Virginia
 942  Jaylen Benard             =  +1.09      323  |   +1.00  686 |   +0.09 1546 |   +0.53 1517 |  Longwood
 943  Benicio Leons             =  +1.08      186  |   +0.43 1226 |   +0.66  896 |   -3.00 1867 |  Stonehill
 944  Karim Rtail               =  +1.08      178  |   +2.55   91 |   -1.47 2979 |   +3.52 1252 |  Campbell
 945  Ruben Dominguez           =  +1.08      215  |   -0.35 2035 |   +1.43  332 |  +14.37  421 |  Xavier
 946  Peyton Marshall           =  +1.08      109  |   +0.93  751 |   +0.15 1478 |  +13.16  492 |  Charlotte
 947  RaSheed Jones             =  +1.08      174  |   +0.76  893 |   +0.31 1272 |   +8.41  827 |  Rutgers
 948  Michael Marcus Jr.        =  +1.07      101  |   +0.86  809 |   +0.21 1406 |  +18.26  239 |  George Mason
 949  Brandon Jennings          =  +1.07      245  |   +1.79  288 |   -0.72 2420 |   +8.80  790 |  VCU
 950  Lathan Sommerville        =  +1.07      188  |   +1.34  485 |   -0.27 1949 |   +5.62 1047 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Martay Barnes             =  +1.07      164  |   +0.41 1249 |   +0.66  887 |  +13.13  495 |  Florida St.
 952  Keelan Steele             =  +1.07      108  |   +0.63 1032 |   +0.44 1115 |   +4.14 1193 |  Mercer
 953  Mohammad Habhab           =  +1.07      302  |   -0.03 1704 |   +1.10  526 |   +4.38 1169 |  Eastern Mich.
 954  Gasper Kocevar            =  +1.07       91  |   +0.20 1469 |   +0.87  691 |   +9.24  752 |  Howard
 955  Noah Meeusen              =  +1.07      239  |   +0.92  767 |   +0.15 1477 |  +12.39  546 |  DePaul
 956  Triston Wilson            =  +1.06      315  |   +1.36  472 |   -0.30 1982 |   -3.47 1913 |  Presbyterian
 957  Kruz McClure              =  +1.06      221  |   -0.90 2546 |   +1.96  122 |  +13.94  447 |  DePaul
 958  Kamden McGilveary         =  +1.06      141  |   +1.20  564 |   -0.14 1800 |   -2.10 1776 |  Ball St.
 959  Sage Mateo                =  +1.06       82  |   +0.70  957 |   +0.35 1218 |   +9.71  721 |  Cornell
 960  Luka Savanovic            =  +1.05      105  |   +0.88  793 |   +0.18 1443 |   +5.01 1109 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Jamarion Batemon          =  +1.05      247  |   +0.62 1036 |   +0.43 1124 |  +16.04  338 |  Iowa St.
 962  Austin Parks              =  +1.05      248  |   +0.36 1301 |   +0.69  865 |   +2.26 1369 |  Toledo
 963  Tyus Parrish-Tillman      =  +1.04      211  |   -0.06 1737 |   +1.10  518 |   -0.76 1631 |  UC Riverside
 964  Spencer Mahoney           =  +1.04      114  |   +0.30 1360 |   +0.74  803 |   +1.39 1442 |  Denver
 965  Xabi Lopez                =  +1.04       97  |   +1.39  445 |   -0.35 2037 |   +4.77 1132 |  Abilene Christian
 966  Marcis Ponder             =  +1.04      216  |   +0.89  788 |   +0.15 1471 |  +13.81  458 |  Florida St.
 967  Nedas Raupelis            =  +1.04      183  |   +0.75  899 |   +0.28 1311 |  +10.89  638 |  Rhode Island
 968  Justin Begg               =  +1.03      226  |   +0.67  985 |   +0.36 1210 |   -3.46 1911 |  Sam Houston
 969  Petar Majstorovic         =  +1.03      268  |   +0.93  747 |   +0.10 1534 |   +4.76 1134 |  Pepperdine
 970  Zoom Diallo               =  +1.03      282  |   +0.26 1407 |   +0.77  779 |   +6.24  988 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Tristian Ford             =  +1.03      302  |   +2.11  176 |   -1.09 2762 |   +6.18  995 |  Dayton
 972  Jalen Wilson              =  +1.02      159  |   -0.42 2109 |   +1.44  325 |   -3.20 1890 |  UNI
 973  Brice Dessert             =  +1.02      206  |   +0.70  958 |   +0.32 1268 |  +14.56  412 |  LSU
 974  Alonzo Dodd               =  +1.01      266  |   +1.10  623 |   -0.08 1728 |   -5.14 2078 |  East Texas A&M
 975  Dylan Darling             =  +1.01      323  |   -0.78 2450 |   +1.79  166 |  +10.02  704 |  Grand Canyon
 976  Amarion Dickerson         =  +1.01      229  |   +1.25  533 |   -0.23 1916 |   +7.83  862 |  Grand Canyon
 977  Austin Swartz             =  +1.01      295  |   -0.05 1716 |   +1.06  559 |   +5.27 1081 |  Creighton
 978  Cade Norris               =  +1.01      283  |   +1.37  458 |   -0.36 2057 |   -0.18 1586 |  Samford
 979  Tama Isaac                =  +1.01      242  |   +0.29 1368 |   +0.72  831 |   +4.44 1158 |  UC Irvine
 980  Dellquan Warren           =  +1.01      232  |   +1.01  682 |   +0.00 1637 |   +8.71  799 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  CJ Luster                 =  +1.00      271  |   +1.88  250 |   -0.88 2582 |   +7.68  870 |  UNCW
 982  Kameron Taylor            =  +1.00      321  |   +1.77  293 |   -0.77 2467 |  +12.10  563 |  Florida St.
 983  Isaiah Johnson-Arigu      =  +1.00      261  |   +1.88  253 |   -0.88 2578 |   -4.14 1972 |  UNI
 984  B.J. Edwards              =  +1.00      303  |   +0.68  977 |   +0.32 1264 |   +7.42  897 |  Oklahoma
 985  Max Pikaar                =  +1.00      302  |   +1.46  414 |   -0.45 2153 |   +6.15  999 |  Southern Ill.
 986  Amael L'Etang             =  +1.00      280  |   +0.61 1043 |   +0.39 1176 |   +6.12 1004 |  Dayton
 987  Jalen Vazquez             =  +1.00      228  |   +0.93  749 |   +0.07 1562 |   +3.90 1216 |  Lehigh
 988  Curtis Williams Jr.       =  +1.00      237  |   +0.28 1378 |   +0.72  832 |  +14.35  423 |  High Point
 989  Andrew Osasuyi            =  +1.00      110  |   +0.23 1443 |   +0.77  777 |  +12.54  539 |  Georgia
 990  Montana Wheeler           =  +1.00      155  |   +1.07  641 |   -0.07 1719 |   +3.91 1214 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Kobi Williams             =  +1.00      216  |   +1.17  588 |   -0.17 1840 |  +10.20  688 |  Tulsa
 992  Julien Gomez              =  +0.99      184  |   +0.54 1106 |   +0.45 1107 |   +7.05  924 |  Western Mich.
 993  Arturo Dean               =  +0.99      289  |   +0.76  896 |   +0.24 1370 |   +4.60 1146 |  UCF
 994  Uzziah Buntyn             =  +0.99      192  |   +1.04  663 |   -0.04 1685 |   +5.07 1102 |  NIU
 995  Dallas Gardner            =  +0.99      408  |   +0.53 1127 |   +0.46 1095 |   +0.33 1546 |  Ga. Southern
 996  Emmanuel Innocenti        =  +0.99      152  |   +0.29 1369 |   +0.70  858 |  +11.09  622 |  Arizona St.
 997  Caden Pierce              =  +0.99      255  |   +0.55 1101 |   +0.44 1122 |   +5.37 1067 |  Purdue
 998  Nigel James Jr.           =  +0.98      303  |   -1.05 2681 |   +2.03  112 |  +15.43  366 |  Marquette
 999  Solomon Ominu             =  +0.98      147  |   +0.21 1465 |   +0.77  773 |   -4.92 2060 |  LSU New Orleans
1000  Salim London              =  +0.98      351  |   +0.70  959 |   +0.28 1316 |   +1.85 1409 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Dallas Washington         =  +0.98      143  |   +0.17 1508 |   +0.81  743 |   -0.23 1590 |  UC Riverside
1002  Chansey Willis Jr.        =  +0.98      285  |   +0.80  862 |   +0.18 1444 |   +1.54 1429 |  Kent St.
1003  Cedric Taylor III         =  +0.97      351  |   -0.33 2018 |   +1.31  396 |   +1.27 1453 |  Howard
1004  Jemai Lake                =  +0.97      151  |   +0.96  716 |   +0.01 1626 |  +17.48  271 |  Oregon St.
1005  Jalen Haralson            =  +0.97      181  |   +1.21  556 |   -0.25 1926 |   +5.03 1106 |  Tennessee
1006  Dontrez Williams          =  +0.97      233  |   +0.22 1446 |   +0.74  802 |   +2.87 1315 |  UNLV
1007  LeJuan Watts              =  +0.97      322  |   +1.22  553 |   -0.25 1929 |   +4.23 1185 |  Washington
1008  Shane Kirker              =  +0.97      221  |   +1.23  544 |   -0.26 1943 |   -6.81 2217 |  Mercyhurst
1009  Diing Maiwen              =  +0.97       95  |   +0.34 1326 |   +0.63  925 |   +2.37 1360 |  FDU
1010  Ponce James               =  +0.97      221  |   -1.24 2811 |   +2.21   81 |   +6.19  993 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Kai Rogers                =  +0.96      194  |   -0.25 1941 |   +1.21  441 |   +6.39  968 |  Oklahoma
1012  Will Shaver               =  +0.96      218  |   +0.16 1512 |   +0.80  753 |   +0.52 1519 |  Samford
1013  Elton James               =  +0.95      136  |   +0.69  969 |   +0.26 1344 |   +3.20 1282 |  Ga. Southern
1014  Marqui Worthy             =  +0.95      264  |   +1.52  383 |   -0.57 2269 |   +7.87  858 |  San Diego
1015  Kenyon DeMuynck           =  +0.95      215  |   +0.94  743 |   +0.01 1622 |   -5.72 2132 |  Idaho St.
1016  Isaiah Williams           =  +0.95      133  |   +0.34 1327 |   +0.61  943 |  +10.14  694 |  Wright St.
1017  Connor Dubsky             =  +0.95      219  |   +2.03  205 |   -1.09 2763 |   -1.79 1743 |  UNC Asheville
1018  Lance Waddles             =  +0.94      355  |   +1.82  276 |   -0.87 2574 |   -0.40 1601 |  Campbell
1019  Isaiah Brown              =  +0.94      114  |   +0.40 1257 |   +0.54 1014 |   +5.29 1078 |  Howard
1020  Devin Vanterpool          =  +0.94      116  |   +0.05 1637 |   +0.89  665 |  +11.42  604 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Massamba Diop             =  +0.94      238  |   +1.31  500 |   -0.37 2069 |   +8.71  798 |  Gonzaga
1022  Matthieu Biembongo        =  +0.94      114  |   -0.92 2563 |   +1.85  148 |   -0.95 1647 |  Western Ill.
1023  Ben Oosterbaan            =  +0.94      195  |   -0.23 1917 |   +1.16  482 |   +8.17  840 |  San Francisco
1024  Oliver Junker             =  +0.93      109  |   +0.49 1172 |   +0.45 1110 |   -0.46 1607 |  North Dakota St.
1025  Isaiah Lewis              =  +0.93      148  |   -0.08 1765 |   +1.02  581 |   -0.81 1637 |  A&M-Corpus Christi
1026  Hayden Jones              =  +0.93      136  |   +0.24 1434 |   +0.69  860 |   +2.68 1333 |  Wisconsin
1027  Alex Zakheim              =  +0.93      141  |   +0.98  702 |   -0.05 1693 |   +5.77 1030 |  Boston U.
1028  Gregory Dunson Jr         =  +0.93      144  |   +0.83  842 |   +0.10 1530 |   +5.63 1043 |  Colorado St.
1029  Brayden Boe               =  +0.93      125  |   +0.77  890 |   +0.16 1457 |  +20.48  166 |  Utah St.
1030  Kristian Gonzalez         =  +0.93      242  |   +0.66 1003 |   +0.27 1332 |   +0.23 1555 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Jackson Holt              =  +0.93      170  |   +0.33 1339 |   +0.60  950 |   -2.21 1790 |  Eastern Ky.
1032  Pace Prosser              =  +0.93      454  |   +1.71  319 |   -0.78 2483 |   +5.94 1021 |  Siena
1033  Riley Jacobs              =  +0.92      295  |   +0.24 1426 |   +0.68  868 |   -4.89 2054 |  UMBC
1034  Samson Aletan             =  +0.92       91  |   -0.55 2259 |   +1.47  304 |  +12.92  507 |  Providence
1035  Grant Neal                =  +0.92      160  |   +0.46 1198 |   +0.46 1098 |   -3.18 1885 |  Bellarmine
1036  Justin Kirby              =  +0.92      228  |   +0.08 1600 |   +0.85  706 |   +6.26  985 |  Miami (OH)
1037  Marley Zeller             =  +0.92      132  |   +0.32 1343 |   +0.60  947 |   +3.95 1209 |  Cal St. Fullerton
1038  Ali Assran                =  +0.92      113  |   +0.02 1663 |   +0.90  661 |   -3.05 1874 |  Cal Poly
1039  Preston Fowler            =  +0.92      301  |   +1.68  325 |   -0.77 2471 |   +6.36  972 |  James Madison
1040  Anton Strelnikov          =  +0.92      158  |   +0.65 1011 |   +0.27 1337 |   +5.09 1098 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Onyx Nnani                =  +0.92      293  |   -0.28 1968 |   +1.20  456 |   -4.25 1989 |  Bryant
1042  Buddy Hammer Jr.          =  +0.91      133  |   +0.04 1645 |   +0.87  684 |   +9.60  726 |  Akron
1043  Trevon Payton             =  +0.91      254  |   -0.74 2419 |   +1.65  223 |   -0.88 1639 |  Bradley
1044  Robert Vaihola            =  +0.91      269  |   +0.27 1387 |   +0.63  918 |   +7.16  917 |  San Jose St.
1045  Josh Bowman               =  +0.90      101  |   +1.25  532 |   -0.35 2029 |   +8.50  817 |  Chattanooga
1046  Lazar Milosevic           =  +0.90      201  |   +2.04  201 |   -1.14 2793 |   +0.54 1516 |  Longwood
1047  Dallas Thomas             =  +0.90      221  |   +0.36 1299 |   +0.54 1012 |   +3.97 1205 |  Clemson
1048  Logan Duncomb             =  +0.90      311  |   +1.95  222 |   -1.06 2739 |  +11.36  605 |  Notre Dame
1049  Dylan James               =  +0.90      267  |   -0.46 2162 |   +1.35  374 |  +17.95  247 |  George Washington
1050  Khalil London             =  +0.90      239  |   +0.88  799 |   +0.02 1610 |  -12.65 2712 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Jackson Rasmussen         =  +0.90       91  |   +0.54 1111 |   +0.36 1214 |  +19.89  182 |  Oregon St.
1052  Jason Clarke Jr.          =  +0.90      176  |   +0.43 1228 |   +0.47 1082 |   +1.41 1439 |  IU Indy
1053  Kris Keinys               =  +0.90      136  |   +0.38 1284 |   +0.52 1032 |   +8.67  804 |  Houston Christian
1054  Baron Walker              =  +0.89       87  |   +0.26 1411 |   +0.63  921 |   +8.43  825 |  Butler
1055  Maximo Adams              =  +0.88      251  |   -0.81 2477 |   +1.69  209 |   +6.55  958 |  North Carolina
1056  Al Amadou                 =  +0.87       99  |   +1.41  440 |   -0.54 2231 |   -7.50 2279 |  Milwaukee
1057  Obinna Ekezie Jr.         =  +0.87      155  |   +0.40 1264 |   +0.47 1074 |   +7.64  873 |  Louisville
1058  Jaylen Smith              =  +0.87      318  |   +1.19  570 |   -0.33 2012 |   +2.85 1318 |  Kansas City
1059  Jalin Holland             =  +0.87      243  |   -0.51 2212 |   +1.38  363 |   +5.78 1029 |  Colorado
1060  Dai Dai Ames              =  +0.86      231  |   +0.59 1066 |   +0.27 1338 |   +5.21 1088 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Isaiah Mbeng              =  +0.86      203  |   +0.62 1033 |   +0.24 1372 |   -1.30 1688 |  Elon
1062  Bo Ogden                  =  +0.86      131  |   +0.03 1651 |   +0.83  725 |  +20.46  169 |  Texas
1063  Adriel Nyorha             =  +0.86      338  |   +0.79  869 |   +0.06 1566 |   +4.80 1127 |  Pacific
1064  Hank Alvey                =  +0.86      258  |   +0.47 1196 |   +0.39 1172 |   +2.17 1378 |  Lehigh
1065  Sam Orme                  =  +0.86      213  |   +0.21 1457 |   +0.64  908 |  +11.71  587 |  Nebraska
1066  Jaylin Stewart            =  +0.86      113  |   +1.37  463 |   -0.51 2209 |   +6.27  982 |  SMU
1067  Gediminas Alisas          =  +0.85      184  |   +1.77  292 |   -0.92 2628 |   +4.78 1130 |  SFA
1068  Yonatan Levy              =  +0.85      189  |   +0.61 1052 |   +0.24 1367 |   +4.98 1115 |  Chattanooga
1069  D.J. Wagner               =  +0.85      274  |   +0.65 1007 |   +0.20 1423 |   +4.18 1190 |  Maryland
1070  John Carter               =  +0.85      184  |   -0.56 2267 |   +1.40  346 |  +11.54  596 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Aidan Hadaway             =  +0.85      161  |   -0.61 2315 |   +1.46  312 |   -1.24 1676 |  Green Bay
1072  William Whorton           =  +0.85      110  |   +0.98  700 |   -0.14 1798 |   +7.03  926 |  Memphis
1073  Donovan Williams Jr.      =  +0.85      111  |   +1.63  345 |   -0.78 2485 |  +14.75  403 |  Georgia
1074  Nikas Stuknys             =  +0.84      165  |   +0.87  803 |   -0.03 1666 |   +5.04 1104 |  UT Martin
1075  Zach Clemence             =  +0.84      225  |   +0.75  907 |   +0.09 1540 |  +11.44  602 |  Texas A&M
1076  Caleb Steger              =  +0.84       97  |   +0.83  838 |   +0.01 1623 |  +14.90  396 |  Texas St.
1077  Korbin Dixon              =  +0.84       98  |   -0.42 2114 |   +1.26  421 |   +2.06 1390 |  Elon
1078  LA Pratt                  =  +0.84      345  |   +0.91  770 |   -0.08 1722 |   -1.14 1661 |  Northwestern
1079  Roddy Gayle Jr.           =  +0.84      285  |   +0.11 1567 |   +0.73  815 |   +3.90 1218 |  Michigan
1080  Jibbe Sicking             =  +0.83      235  |   -0.78 2451 |   +1.61  245 |   +3.78 1225 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  RJ Jones                  =  +0.83      151  |   +0.53 1116 |   +0.30 1286 |   +2.40 1356 |  Washington St.
1082  Chendall Weaver           =  +0.83      191  |   +0.42 1236 |   +0.41 1144 |  +14.44  419 |  Houston
1083  Dhani Miller              =  +0.83      251  |   -0.19 1876 |   +1.02  583 |   +1.76 1418 |  Kent St.
1084  Adam Harakow              =  +0.83      237  |   +0.12 1554 |   +0.71  841 |   +6.45  967 |  Western Mich.
1085  Johnny Kinziger           =  +0.83      346  |   +1.01  675 |   -0.18 1857 |   +4.15 1192 |  Illinois St.
1086  Madden Collins            =  +0.83      356  |   +1.68  327 |   -0.86 2546 |   +0.30 1549 |  American
1087  Darius Bivins             =  +0.82      311  |   +0.91  773 |   -0.09 1740 |   +6.95  935 |  Saint Mary's (CA)
1088  Drae Vasser               =  +0.82      121  |   +0.45 1215 |   +0.38 1189 |   +2.64 1336 |  Eastern Ky.
1089  Ladji Coulibaly           =  +0.82      115  |   +0.22 1451 |   +0.60  948 |  +12.87  510 |  Seattle U
1090  Aidan Cammann             =  +0.82      154  |   +0.60 1064 |   +0.22 1384 |  +10.04  702 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Chris Riddle              =  +0.82       92  |   +0.93  754 |   -0.11 1771 |   +1.18 1458 |  Toledo
1092  Milhan Charles            =  +0.82      131  |   +0.50 1155 |   +0.32 1263 |   +6.31  977 |  Fla. Atlantic
1093  Antoine Lorick III        =  +0.82      214  |   +0.15 1524 |   +0.67  880 |   +0.14 1559 |  Buffalo
1094  HARRY.BEAUCHAMP           =  +0.82       99  |   +0.19 1486 |   +0.63  926 |   -1.52 1717 |  Central Ark.
1095  Dusan Makitan             =  +0.82      271  |   +1.46  412 |   -0.64 2343 |   +5.14 1095 |  Ohio
1096  Kamari Jones              =  +0.81      111  |   +0.24 1432 |   +0.58  975 |   -3.71 1937 |  LIU
1097  Brock McClure             =  +0.81       95  |   +1.18  578 |   -0.37 2060 |   +9.85  715 |  Southern Ill.
1098  Rory Hawke                =  +0.81       94  |   +1.30  507 |   -0.49 2186 |  +13.56  470 |  Saint Mary's (CA)
1099  Walter Campbell           =  +0.81      114  |   -0.08 1756 |   +0.89  672 |   -2.46 1820 |  LSU New Orleans
1100  Garret Dutro              =  +0.81      101  |   +0.43 1223 |   +0.38 1184 |   -1.68 1732 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Jasai Miles               =  +0.81      343  |   +0.40 1261 |   +0.41 1150 |   +1.95 1398 |  LMU (CA)
1102  Orlando Lovejoy           =  +0.81      299  |   +0.27 1388 |   +0.53 1019 |   -1.41 1704 |  Green Bay
1103  Eternity Eguagie          =  +0.81      221  |   +1.27  525 |   -0.46 2158 |   +6.06 1009 |  Rice
1104  Cobi Campbell             =  +0.81       88  |   +1.52  382 |   -0.72 2421 |   +6.32  975 |  Liberty
1105  Luke Winkel               =  +0.80      264  |   +0.67  987 |   +0.14 1485 |   +0.60 1507 |  North Dakota
1106  Jacob Dar                 =  +0.80      287  |   +0.33 1333 |   +0.47 1081 |   +3.35 1267 |  Rice
1107  Kaleb Glenn               =  +0.80      156  |   -0.39 2077 |   +1.19  459 |  +13.10  497 |  Michigan St.
1108  Jonathan Moss             =  +0.80      162  |   +0.29 1364 |   +0.51 1046 |   +4.07 1197 |  App State
1109  Aginaldo Neto             =  +0.80      351  |   +0.73  917 |   +0.07 1565 |   +8.20  837 |  Boise St.
1110  KJ LaMonte                =  +0.80      240  |   +0.36 1307 |   +0.44 1119 |   -3.62 1930 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Antione West              =  +0.80      295  |   +0.51 1148 |   +0.29 1293 |   +5.52 1055 |  Purdue
1112  Devin Royal               =  +0.80      341  |   +0.24 1423 |   +0.55  999 |   +7.85  860 |  Villanova
1113  Chad Cook                 =  +0.79      132  |   -0.94 2582 |   +1.72  193 |   +6.38  970 |  Richmond
1114  Jaion Pitt                =  +0.79      304  |   +0.32 1346 |   +0.47 1079 |   +4.42 1160 |  Pacific
1115  Jackson Williams          =  +0.79      103  |   +0.28 1381 |   +0.51 1044 |  +15.21  382 |  Duquesne
1116  Jeremy Foumena            =  +0.78      128  |   +0.73  923 |   +0.05 1573 |   +4.19 1187 |  UNLV
1117  Jon Mekonnen              =  +0.78      256  |   +1.59  358 |   -0.81 2510 |   +5.95 1020 |  South Dakota St.
1118  Jayden Harris             =  +0.78      283  |   +0.44 1221 |   +0.34 1242 |   +0.25 1554 |  UMass Lowell
1119  Jamari Phillips           =  +0.77      250  |   +0.05 1628 |   +0.72  821 |   +0.86 1480 |  Washington St.
1120  John Bol                  =  +0.77      240  |   +0.35 1309 |   +0.42 1141 |   +5.41 1064 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Jevon Porter              =  +0.77      339  |   +1.04  659 |   -0.28 1959 |   +2.14 1380 |  LMU (CA)
1122  Mister Dean               =  +0.77       89  |   +0.64 1019 |   +0.13 1498 |   +3.04 1298 |  UCF
1123  KC Ugwuakazi              =  +0.77      222  |   -0.61 2311 |   +1.37  364 |   -5.77 2139 |  Robert Morris
1124  Javon Perry               =  +0.77       87  |   +0.25 1420 |   +0.52 1029 |  +15.18  386 |  Rhode Island
1125  Reid Ducharme             =  +0.76      327  |   +1.38  454 |   -0.61 2316 |   +6.13 1002 |  Siena
1126  Naithan George            =  +0.76      358  |   -0.03 1700 |   +0.79  757 |   +9.19  759 |  Pittsburgh
1127  Douglas Langford          =  +0.76      207  |   +0.72  932 |   +0.04 1596 |   +7.28  906 |  Columbia
1128  Noah Cleveland            =  +0.76      197  |   -0.49 2194 |   +1.25  425 |   +4.32 1176 |  Illinois St.
1129  Kerem Konan               =  +0.76      294  |   +0.47 1194 |   +0.29 1300 |   +8.33  829 |  Duquesne
1130  Jaylen Harrell            =  +0.76      313  |   +1.65  338 |   -0.89 2590 |   -1.36 1697 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Dasonte Bowen             =  +0.76      324  |   +1.17  583 |   -0.41 2102 |   +3.80 1222 |  Penn St.
1132  Dante Censori-Hercules    =  +0.75      155  |   +0.03 1653 |   +0.72  819 |   -0.46 1608 |  Portland
1133  Ian Inman                 =  +0.75      219  |   +0.41 1244 |   +0.34 1237 |   +5.51 1057 |  Colorado
1134  Noah Feddersen            =  +0.75      262  |   -0.46 2163 |   +1.21  449 |   +4.43 1159 |  Colorado
1135  Nolan Groves              =  +0.75      141  |   -1.62 3024 |   +2.37   59 |  +12.11  561 |  Minnesota
1136  Lazar Djokovic            =  +0.75      276  |   -0.09 1771 |   +0.84  717 |   +8.51  816 |  VCU
1137  Milan Momcilovic          =  +0.74      355  |   +0.72  940 |   +0.02 1608 |   +4.38 1166 |  Kentucky
1138  Julius Thedford           =  +0.74      185  |   +0.83  840 |   -0.09 1743 |   +4.41 1162 |  Memphis
1139  Elmarko Jackson           =  +0.74      349  |   +2.09  185 |   -1.35 2917 |   +9.08  765 |  Georgetown
1140  Gage Lattimore            =  +0.74      129  |   -0.02 1691 |   +0.75  793 |   +4.07 1198 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Hunter Harding            =  +0.74      146  |   +1.19  575 |   -0.45 2151 |   -3.00 1871 |  Elon
1142  Akai Fleming              =  +0.74       96  |   +0.49 1161 |   +0.24 1366 |  +15.29  376 |  Cincinnati
1143  Siebe Ledegen             =  +0.73      229  |   +1.32  493 |   -0.59 2300 |   +5.32 1075 |  Ohio
1144  Luke Jack                 =  +0.73      142  |   -0.39 2076 |   +1.12  508 |   -3.56 1921 |  Lipscomb
1145  Maxim Logue               =  +0.73       87  |   -0.22 1912 |   +0.95  625 |   +5.00 1111 |  Memphis
1146  Elijah Duval              =  +0.73      195  |   +0.83  835 |   -0.10 1758 |   +3.96 1208 |  UAB
1147  Brandon Fussell           =  +0.73      136  |   +0.68  975 |   +0.04 1589 |   +1.72 1423 |  Samford
1148  Joshua Obiora             =  +0.73      315  |   +0.82  847 |   -0.09 1747 |   +1.45 1434 |  Delaware St.
1149  Josh Goodwin              =  +0.73      102  |   +0.05 1622 |   +0.67  873 |   +3.57 1243 |  Northeastern
1150  Guillaume Grotzinger      =  +0.73      269  |   -0.22 1910 |   +0.95  631 |   +5.07 1101 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Braden Frager             =  +0.72      327  |   +0.93  753 |   -0.21 1886 |  +12.66  528 |  Nebraska
1152  Alonzo Clawson-Smith      =  +0.72      207  |   +0.77  885 |   -0.06 1702 |   -8.22 2340 |  Southeast Mo. St.
1153  Ryan Blount               =  +0.71      217  |   +0.39 1276 |   +0.33 1251 |   +2.31 1364 |  Tulane
1154  LJ Hackman                =  +0.71      212  |   +0.89  787 |   -0.18 1852 |   +1.41 1440 |  Western Ky.
1155  Julen Iturbe              =  +0.71      309  |   +0.45 1214 |   +0.26 1343 |   +1.06 1467 |  American
1156  Victor Payne              =  +0.71      156  |   +0.78  882 |   -0.07 1712 |   +0.93 1473 |  Central Conn. St.
1157  Isaiah Sutherland         =  +0.71      172  |   +0.60 1061 |   +0.11 1518 |   -1.26 1678 |  Green Bay
1158  Billy Smith               =  +0.71      306  |   +1.41  437 |   -0.70 2402 |   +0.84 1483 |  IU Indy
1159  Lee Dort                  =  +0.71      100  |   +0.79  867 |   -0.09 1731 |   +7.61  877 |  California
1160  Jeremiah Cherry           =  +0.71      248  |   +0.88  796 |   -0.17 1836 |   +9.85  716 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Jordan Clayton            =  +0.71      336  |   +0.42 1231 |   +0.28 1310 |   +0.12 1561 |  Massachusetts
1162  Spencer Ahrens            =  +0.70      319  |   +1.90  244 |   -1.19 2819 |   +8.04  850 |  Boise St.
1163  Desmond Kent Jr.          =  +0.70      168  |   +0.66 1001 |   +0.05 1580 |   -4.10 1969 |  A&M-Corpus Christi
1164  Josiah Shackelford        =  +0.70      244  |   +1.43  424 |   -0.73 2434 |   +4.42 1161 |  Bowling Green
1165  Langston Redfield         =  +0.70      124  |   +0.53 1120 |   +0.17 1453 |   +4.76 1136 |  UC Irvine
1166  Josiah Cunningham         =  +0.70      223  |   +1.05  657 |   -0.35 2039 |   +7.40  898 |  Columbia
1167  Demar Burton              =  +0.70      170  |   +0.54 1107 |   +0.15 1468 |  -10.00 2511 |  Eastern Ill.
1168  Ian Platteeuw             =  +0.69      270  |   -0.14 1815 |   +0.83  721 |  +10.61  657 |  Davidson
1169  Sean Pouedet              =  +0.69       89  |   -0.15 1834 |   +0.84  710 |   +6.79  943 |  CSU Bakersfield
1170  Gavin Gores               =  +0.69      193  |   -0.54 2258 |   +1.24  432 |  +10.73  648 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Antonio Dorn              =  +0.69      108  |   +0.61 1047 |   +0.08 1552 |  +12.85  514 |  Wake Forest
1172  Bradley Floyd             =  +0.69      174  |   -1.00 2640 |   +1.69  207 |   -1.25 1677 |  Austin Peay
1173  Chidi Chiakwelu           =  +0.69      227  |   +0.24 1427 |   +0.45 1112 |   -3.09 1880 |  Presbyterian
1174  Foday Sheriff             =  +0.69      195  |   +1.47  405 |   -0.78 2487 |   -6.81 2218 |  Chicago St.
1175  Hudson Mayes              =  +0.69      245  |   +1.22  554 |   -0.53 2228 |   +8.46  822 |  New Mexico
1176  Jeff Nwankwo              =  +0.69      288  |   -0.16 1849 |   +0.85  703 |   -0.96 1648 |  Youngstown St.
1177  Chandler Watts            =  +0.69      152  |   +0.41 1240 |   +0.27 1330 |   -3.16 1883 |  Southern Miss.
1178  Elijah Mahi               =  +0.68      244  |   +0.92  765 |   -0.24 1920 |   +6.26  984 |  Santa Clara
1179  Tyler King                =  +0.68      132  |   -0.65 2344 |   +1.33  385 |   +4.59 1148 |  SIUE
1180  Christopher Kirkpatrick   =  +0.68      289  |   +0.91  776 |   -0.23 1915 |   +1.94 1401 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Trevon Carter-Givens      =  +0.68       95  |   -0.64 2338 |   +1.32  393 |  +11.03  626 |  Creighton
1182  Precious Idiaru           =  +0.68      255  |   +1.43  423 |   -0.76 2461 |   -0.25 1591 |  IU Indy
1183  Clyde Walters             =  +0.68       92  |   -0.10 1789 |   +0.78  766 |  +12.22  556 |  Providence
1184  Malick Kordel             =  +0.67      151  |   -0.06 1731 |   +0.73  811 |   +9.03  772 |  Minnesota
1185  Josiah Sanders            =  +0.67      283  |   +0.25 1415 |   +0.42 1134 |   +4.74 1137 |  Colorado
1186  Gabe Weis                 =  +0.67      121  |   +0.69  965 |   -0.02 1659 |   +2.41 1354 |  Western Ky.
1187  Brett Freeman             =  +0.67      140  |   -0.48 2188 |   +1.15  489 |   -1.66 1730 |  Tarleton St.
1188  Conrad Martinez           =  +0.67      151  |   +0.02 1660 |   +0.65  902 |  +13.29  483 |  High Point
1189  Jeremy Clayville          =  +0.67      101  |   -0.31 1994 |   +0.97  613 |   -2.76 1846 |  Le Moyne
1190  Josh Irving               =  +0.67      147  |   -0.36 2045 |   +1.02  578 |  +15.20  384 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Derrick Green             =  +0.66      178  |   -0.89 2534 |   +1.55  269 |   -1.41 1705 |  Coastal Carolina
1192  Uriyah Rojas              =  +0.66      243  |   +1.34  483 |   -0.67 2371 |   +9.19  760 |  Wyoming
1193  Zander Carter             =  +0.66      254  |   +0.73  924 |   -0.07 1710 |   +2.48 1346 |  Liberty
1194  Cam Scott                 =  +0.66      271  |   +2.03  212 |   -1.36 2922 |   -0.93 1645 |  Temple
1195  Ethan Elliott             =  +0.66      159  |   -0.07 1747 |   +0.74  810 |   +5.29 1080 |  Northern Ky.
1196  Kris Parker               =  +0.66      158  |   -1.25 2821 |   +1.91  131 |   +8.58  811 |  Kennesaw St.
1197  Ryan Burbach              =  +0.66      152  |   -0.20 1881 |   +0.85  700 |   +4.61 1145 |  Cornell
1198  Martin Giant              =  +0.66      121  |   +0.81  857 |   -0.15 1816 |   -3.34 1898 |  UNC Greensboro
1199  Noah Lewis                =  +0.66      123  |   +0.31 1352 |   +0.35 1224 |  +10.13  695 |  Wright St.
1200  Jonas Nichols             =  +0.66      100  |   +1.13  602 |   -0.48 2175 |   +6.51  960 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  K.J. Windham              =  +0.65      291  |   +0.61 1051 |   +0.05 1582 |   +6.00 1014 |  James Madison
1202  Manie Joses               =  +0.65      115  |   -0.72 2396 |   +1.37  365 |   +5.95 1019 |  Hawaii
1203  David Terrell Jr.         =  +0.65      260  |   +0.16 1518 |   +0.49 1054 |  +10.22  686 |  SMU
1204  Mike Broxton jr           =  +0.65      129  |   +1.42  435 |   -0.77 2468 |   -0.91 1641 |  UTSA
1205  Khaman Maker              =  +0.65      155  |   -0.07 1748 |   +0.72  826 |   +7.25  910 |  Marshall
1206  Caden Symons              =  +0.64      255  |   +0.54 1113 |   +0.10 1528 |   +1.77 1417 |  Evansville
1207  Abdramane Siby            =  +0.64      140  |   +0.36 1295 |   +0.28 1321 |  +13.27  486 |  Syracuse
1208  Chike Ndefo               =  +0.64      114  |   -1.92 3130 |   +2.56   42 |   +8.38  828 |  Towson
1209  Bryce Quinet              =  +0.64      329  |   +0.71  946 |   -0.08 1721 |   +1.40 1441 |  Evansville
1210  Nehemiah Pollard          =  +0.64       94  |   +0.63 1028 |   +0.01 1629 |   +3.27 1274 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Jordan Watford            =  +0.64      319  |   +1.81  278 |   -1.17 2803 |   -4.15 1974 |  Queens (NC)
1212  Oscar Goodman             =  +0.64      110  |   +0.35 1320 |   +0.29 1298 |   +9.90  711 |  Michigan
1213  Will James, Jr.           =  +0.64      258  |   -0.18 1866 |   +0.81  739 |   -0.78 1634 |  Toledo
1214  Julian Bowie              =  +0.63      190  |   +1.23  548 |   -0.59 2301 |   +6.78  944 |  Boise St.
1215  Avery Thomas II           =  +0.63      227  |   -0.26 1952 |   +0.89  666 |   +5.65 1041 |  Kennesaw St.
1216  Xavier McKinney           =  +0.63      134  |   +1.49  395 |   -0.86 2561 |   -0.22 1589 |  Cleveland St.
1217  Nate Pickens              =  +0.63      164  |   +0.46 1209 |   +0.17 1448 |  +11.90  573 |  BYU
1218  LJ Smith                  =  +0.63      169  |   +1.07  642 |   -0.44 2131 |   +8.69  801 |  Ohio St.
1219  Emmanuel Stephen          =  +0.63      100  |   +0.83  832 |   -0.21 1889 |   +2.92 1312 |  CSUN
1220  Alex Couto                =  +0.63       98  |   +0.16 1513 |   +0.46 1094 |   +4.19 1188 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Trevian Carson            =  +0.62      104  |   +0.34 1324 |   +0.28 1317 |  +12.85  513 |  Cincinnati
1222  Dillon Watt               =  +0.62      279  |   +0.60 1063 |   +0.03 1603 |   -0.75 1628 |  Army West Point
1223  Elijah Saunders           =  +0.62      148  |   +0.92  764 |   -0.30 1994 |   +7.56  882 |  Providence
1224  Cameron Fens              =  +0.62       98  |   +0.37 1290 |   +0.25 1361 |   +7.62  875 |  North Carolina
1225  Bryce Heard               =  +0.62      234  |   -0.08 1763 |   +0.70  848 |   +8.72  794 |  Wichita St.
1226  Peteris Pinnis            =  +0.62      116  |   -0.04 1712 |   +0.66  890 |  +15.79  347 |  Oregon St.
1227  Brayden Young             =  +0.61      221  |   -0.85 2502 |   +1.46  309 |   +0.21 1557 |  Northeastern
1228  Uriah Tenette             =  +0.61      268  |   +0.41 1245 |   +0.20 1416 |   +7.12  921 |  New Mexico
1229  A'lahn Sumler             =  +0.61      327  |   +0.57 1081 |   +0.04 1595 |   +9.28  746 |  Pittsburgh
1230  Kyle Evans                =  +0.61      144  |   -0.26 1950 |   +0.87  686 |  +13.24  488 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Alton Hamilton IV         =  +0.61      301  |   +0.04 1639 |   +0.57  988 |   -7.22 2253 |  Eastern Wash.
1232  Yoav Berman               =  +0.61      301  |   +0.76  898 |   -0.15 1806 |   +7.80  864 |  Duquesne
1233  Chase Martin              =  +0.61      190  |   -0.06 1735 |   +0.67  874 |   +0.27 1552 |  Oral Roberts
1234  Griffen Goodbary          =  +0.61       86  |   +0.26 1401 |   +0.34 1233 |   +6.12 1005 |  Drake
1235  Gerard O'Keefe            =  +0.61      319  |   +0.71  953 |   -0.10 1756 |   +5.41 1062 |  Columbia
1236  Ben Shtolzberg            =  +0.61      150  |   +0.45 1211 |   +0.16 1463 |  +15.26  379 |  Murray St.
1237  Damien Mayo Jr.           =  +0.61      291  |   +0.95  732 |   -0.34 2026 |   +5.73 1034 |  Southern Ill.
1238  Cole Certa                =  +0.60      336  |   -0.10 1779 |   +0.70  846 |   +1.74 1420 |  Clemson
1239  Braylon Wenger            =  +0.60      276  |   -0.31 1995 |   +0.91  653 |   +3.48 1260 |  Louisiana Tech
1240  Abou Magassa              =  +0.60      138  |   +1.07  640 |   -0.47 2167 |   -2.16 1783 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Jaydon Young              =  +0.60      154  |   +0.75  903 |   -0.15 1814 |   +7.58  880 |  North Carolina
1242  King Grace                =  +0.60      204  |   +1.42  432 |   -0.83 2520 |   +6.32  976 |  Mississippi St.
1243  Adlan Elamin              =  +0.59      115  |   +0.22 1450 |   +0.38 1187 |  +11.86  578 |  Cincinnati
1244  Kayvaun Mulready          =  +0.59      359  |   +1.60  353 |   -1.01 2712 |   +9.22  754 |  Georgetown
1245  Kole Williams             =  +0.59      160  |   +0.36 1304 |   +0.23 1375 |   -3.18 1887 |  Le Moyne
1246  Jay Tyler                 =  +0.59      196  |   +0.39 1270 |   +0.20 1417 |   +3.06 1297 |  Louisiana Tech
1247  RJ.YOUNG                  =  +0.59       87  |   -0.42 2116 |   +1.01  586 |   -2.67 1838 |  Central Ark.
1248  Kaseem Watson             =  +0.59      298  |   +0.05 1632 |   +0.54 1008 |   +1.73 1421 |  East Carolina
1249  Aaron Goldstein           =  +0.59      125  |   +1.10  618 |   -0.52 2217 |   +2.46 1349 |  South Alabama
1250  Amadou Doumbia            =  +0.58      214  |   -0.27 1955 |   +0.85  699 |   +4.72 1140 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Jake Holmes               =  +0.58      159  |   +0.95  730 |   -0.37 2068 |   -2.47 1822 |  UC San Diego
1252  Jacob Bascom              =  +0.58      147  |   -0.92 2565 |   +1.50  291 |   -2.18 1785 |  Central Mich.
1253  Isaac Celiscar            =  +0.58      235  |   -0.15 1830 |   +0.72  823 |  +10.69  652 |  Baylor
1254  Fabian Flores             =  +0.58      160  |   -0.41 2106 |   +0.99  603 |  +13.02  500 |  DePaul
1255  Jonas Boulefaa            =  +0.57      149  |   +0.73  918 |   -0.16 1827 |  +14.64  408 |  Murray St.
1256  Zati Loubaki              =  +0.57       91  |   -0.24 1921 |   +0.81  746 |   +7.07  923 |  Utah
1257  Joshua Dalton             =  +0.57      279  |   +0.49 1160 |   +0.08 1557 |   -4.25 1991 |  Elon
1258  Boogie Fland              =  +0.57      122  |   +0.27 1398 |   +0.30 1282 |   +3.91 1215 |  Florida
1259  Seven Spurlock            =  +0.57      127  |   +0.85  820 |   -0.29 1974 |   +2.56 1341 |  Oregon
1260  Jamie Kaiser, Jr.         =  +0.56      339  |   +0.77  891 |   -0.20 1885 |   +4.47 1155 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Jaidyn Coon               =  +0.56      105  |   +0.09 1589 |   +0.47 1073 |  +15.55  358 |  Iowa
1262  Mekai Johnson             =  +0.56      111  |   -0.54 2252 |   +1.10  522 |   +6.06 1010 |  Saint Joseph's
1263  Bryson Lucas              =  +0.56      305  |   +1.95  225 |   -1.39 2940 |   -1.35 1693 |  FGCU
1264  Tianhao (Howie) Wu        =  +0.56      124  |   +0.28 1376 |   +0.28 1322 |  -14.57 2828 |  Mississippi Val.
1265  Camden Heide              =  +0.56      249  |   +0.75  902 |   -0.19 1871 |   +8.84  788 |  South Carolina
1266  TJ Power                  =  +0.56      368  |   +0.51 1141 |   +0.05 1583 |   +1.88 1407 |  Penn
1267  Tai Turnage               =  +0.55      212  |   +0.87  808 |   -0.31 2000 |   -1.99 1764 |  Quinnipiac
1268  Matija Samar              =  +0.55      172  |   +1.44  419 |   -0.89 2596 |   +4.82 1124 |  Kansas City
1269  Dwayne Aristode           =  +0.55      150  |   +1.06  649 |   -0.51 2206 |   +4.03 1201 |  Oregon
1270  Jazz Gardner              =  +0.55      147  |   -0.47 2179 |   +1.03  576 |   +8.47  820 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Ousseynou Sambe           =  +0.55      134  |   -0.32 2002 |   +0.87  685 |   +3.37 1265 |  UT Martin
1272  Amon Dörries              =  +0.55      265  |   +1.83  268 |   -1.28 2872 |   +4.77 1131 |  Richmond
1273  Malchiah Marable          =  +0.55      121  |   -0.39 2074 |   +0.93  641 |   -4.63 2030 |  Central Ark.
1274  Jahki Gupton              =  +0.54      151  |   +2.81   52 |   -2.27 3192 |   -7.47 2275 |  Norfolk St.
1275  Hudson Scroggins          =  +0.54       83  |   +0.53 1118 |   +0.01 1627 |   +5.46 1060 |  Valparaiso
1276  Izan Almansa              =  +0.54      218  |   -0.63 2325 |   +1.17  476 |   +4.97 1118 |  Gonzaga
1277  Terry McMorris            =  +0.54      204  |   -0.62 2323 |   +1.16  480 |   +4.69 1141 |  San Diego
1278  Sean Logan                =  +0.53      276  |   -0.87 2517 |   +1.40  347 |   +5.07 1100 |  Saint Joseph's
1279  Jalyn Collingwood         =  +0.53       90  |   +0.21 1460 |   +0.32 1261 |   +8.95  778 |  Mississippi St.
1280  Jaiden Glover-Toscano     =  +0.53      284  |   -0.01 1685 |   +0.54 1010 |   +6.05 1011 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Ace Buckner               =  +0.53      346  |   +1.50  394 |   -0.97 2673 |   +1.34 1448 |  Clemson
1282  Evan Stinson              =  +0.53      175  |   -0.62 2319 |   +1.15  491 |   +4.36 1171 |  Stanford
1283  Tristen Guillouette       =  +0.53      104  |   +0.82  846 |   -0.29 1979 |   +5.26 1082 |  FGCU
1284  Jamarion Davis-Fleming    =  +0.53      104  |   -0.93 2577 |   +1.46  315 |   +5.77 1031 |  Alabama
1285  Harrison Beauchamp        =  +0.53      100  |   +0.96  721 |   -0.43 2119 |   -5.50 2111 |  Central Ark.
1286  Aidan McDowell            =  +0.53      283  |   +0.19 1479 |   +0.33 1246 |   -4.55 2020 |  Sam Houston
1287  Rylie Marshall            =  +0.52       83  |   -0.14 1823 |   +0.67  883 |   -1.93 1757 |  Central Ark.
1288  Isaac Davis               =  +0.52      214  |   +0.54 1103 |   -0.02 1660 |   +2.43 1351 |  Utah Valley
1289  Nolan Winter              =  +0.52      277  |   +0.01 1669 |   +0.51 1039 |   +3.02 1304 |  Wisconsin
1290  Nick Allen                =  +0.52      113  |   -0.07 1746 |   +0.59  957 |   +6.76  946 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Benny Gealer              =  +0.52      243  |   +0.72  941 |   -0.20 1877 |   +5.55 1051 |  UIC
1292  Nes Emeneke               =  +0.52      142  |   -0.27 1957 |   +0.79  760 |   +4.52 1152 |  UC Irvine
1293  Anthony Parker            =  +0.51      299  |   -0.10 1778 |   +0.61  941 |   +0.72 1496 |  Delaware St.
1294  Dayton Forsythe           =  +0.51      138  |   +0.71  945 |   -0.20 1880 |   +7.49  889 |  Oklahoma
1295  Zion Ibekwe               =  +0.51       97  |   +0.59 1067 |   -0.08 1723 |   -1.26 1680 |  Hampton
1296  Deywilk Tavarez           =  +0.51      124  |   +1.08  636 |   -0.57 2280 |   -3.92 1954 |  Hofstra
1297  Jamier Jones              =  +0.51      228  |   +0.25 1416 |   +0.26 1347 |   +9.51  731 |  Missouri
1298  Brady MacAdams            =  +0.51      100  |   -0.35 2040 |   +0.86  696 |   +2.37 1358 |  Marist
1299  Trey Harris III           =  +0.51      172  |   +0.19 1488 |   +0.32 1262 |   +0.46 1525 |  Tarleton St.
1300  Stas Sivka                =  +0.51      172  |   +0.68  983 |   -0.17 1839 |   -0.05 1576 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Maruan Cicic              =  +0.50      122  |   +1.00  684 |   -0.50 2193 |   -1.55 1719 |  Green Bay
1302  Josiah Moore              =  +0.50      275  |   -0.36 2057 |   +0.87  692 |   +2.43 1352 |  Tulane
1303  Wei Lin                   =  +0.50      142  |   +0.22 1453 |   +0.29 1306 |   +5.32 1074 |  Oregon
1304  Paulius Narvilas          =  +0.50      248  |   +0.79  874 |   -0.29 1980 |   +2.12 1382 |  VMI
1305  Oliver Kanden             =  +0.49      109  |   +1.38  451 |   -0.89 2593 |   +1.79 1414 |  Pepperdine
1306  Tajuan Simpkins           =  +0.49      218  |   +1.49  398 |   -1.00 2701 |   +6.71  950 |  Mississippi St.
1307  Linus Holmstrom           =  +0.49      254  |   +0.27 1392 |   +0.22 1394 |   -1.88 1752 |  Youngstown St.
1308  Evan Ashe                 =  +0.49      174  |   +0.19 1489 |   +0.30 1285 |   -1.15 1663 |  Binghamton
1309  LaDricus Pittman          =  +0.49      268  |   +0.35 1321 |   +0.14 1482 |   +0.59 1508 |  Drexel
1310  Josh Lowe                 =  +0.48      220  |   +0.48 1177 |   +0.00 1635 |   -4.28 1995 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Alon Michaeli             =  +0.48      131  |   -0.20 1885 |   +0.68  869 |   +7.83  863 |  Saint Louis
1312  Augustus Gerhart          =  +0.48      218  |   +0.40 1256 |   +0.08 1558 |   +3.20 1281 |  Penn
1313  Sean Cusano               =  +0.48      114  |   +1.08  637 |   -0.60 2308 |   +4.57 1149 |  Chattanooga
1314  JT Pettigrew              =  +0.48      247  |   +0.73  920 |   -0.25 1934 |   +4.06 1200 |  Valparaiso
1315  Howie Keene               =  +0.48      200  |   +0.33 1332 |   +0.14 1479 |   -2.03 1769 |  Montana St.
1316  Shane Blakeney            =  +0.48      129  |   +0.50 1157 |   -0.02 1662 |  +11.05  624 |  South Carolina
1317  TreVaun Clark             =  +0.47      126  |   -0.05 1718 |   +0.52 1024 |   +0.00 1569 |  UT Arlington
1318  Dominykas Daubaris        =  +0.47      146  |   +1.18  580 |   -0.70 2401 |   +8.91  783 |  California
1319  Christophe Pare           =  +0.47      106  |   -0.98 2615 |   +1.45  320 |   -7.99 2323 |  UIW
1320  Kam Burton                =  +0.47      257  |   +1.83  267 |   -1.36 2920 |   -1.03 1655 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Maksim Brnovic            =  +0.47      156  |   +0.97  711 |   -0.50 2197 |  +11.13  620 |  Arizona
1322  Aiden Disu                =  +0.47      258  |   -0.43 2122 |   +0.89  669 |   +3.56 1244 |  Iona
1323  Pearson Carmichael        =  +0.47      225  |   +0.41 1247 |   +0.06 1571 |   +8.13  845 |  Boise St.
1324  Jayden Pretty             =  +0.46      111  |   +0.12 1558 |   +0.35 1223 |   +0.77 1491 |  South Carolina St.
1325  Terrance Arceneaux        =  +0.46      150  |   +0.38 1282 |   +0.08 1554 |  +16.27  326 |  George Washington
1326  Erich Harding             =  +0.46      162  |   -1.09 2723 |   +1.55  270 |   +3.51 1255 |  Marshall
1327  Sean Jones                =  +0.46      377  |   +0.10 1581 |   +0.36 1208 |   -1.37 1699 |  Toledo
1328  Lenny Anigbata            =  +0.46      229  |   +0.54 1108 |   -0.08 1729 |   +3.10 1294 |  Chattanooga
1329  Jonathan Griman           =  +0.46      102  |   -0.08 1757 |   +0.54 1011 |   +6.71  949 |  Arizona St.
1330  Malick Diallo             =  +0.46      135  |   -0.49 2197 |   +0.95  628 |   +2.77 1325 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Kiyan Anthony             =  +0.45      207  |   -0.24 1932 |   +0.70  856 |   +9.43  736 |  Syracuse
1332  Scottie Hubbard           =  +0.45       87  |   +0.27 1395 |   +0.18 1437 |   +6.29  979 |  Old Dominion
1333  Sayon Keita               =  +0.45      202  |   +0.24 1439 |   +0.21 1401 |   +5.09 1097 |  North Carolina
1334  Jaden Daughtry            =  +0.45      200  |   +0.26 1406 |   +0.19 1432 |   +7.16  914 |  Stony Brook
1335  Brandon Rechsteiner       =  +0.45      362  |   +0.10 1579 |   +0.35 1226 |   -2.15 1782 |  Kansas St.
1336  Karl Poom                 =  +0.45      165  |   +0.92  761 |   -0.48 2177 |   -5.16 2082 |  North Dakota St.
1337  Okku Federiko             =  +0.45      264  |   +0.48 1180 |   -0.03 1672 |   -1.00 1653 |  Northwestern
1338  Trey Williams Jr          =  +0.44      131  |   +0.15 1521 |   +0.29 1299 |   +0.93 1474 |  Missouri St.
1339  Matt Dann                 =  +0.44      102  |   +0.29 1371 |   +0.16 1465 |   -5.19 2087 |  Sam Houston
1340  Sam Walters               =  +0.44      185  |   +0.46 1202 |   -0.02 1657 |   -2.78 1849 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Erik Makke                =  +0.44      215  |   +1.20  568 |   -0.76 2452 |   +3.03 1303 |  SFA
1342  Cade Bennett              =  +0.44      160  |   +1.17  587 |   -0.73 2432 |   -3.80 1949 |  Northern Ariz.
1343  Baye Fall                 =  +0.44      108  |   +0.03 1646 |   +0.40 1156 |   +3.52 1250 |  Fresno St.
1344  Jhett Carter              =  +0.44      208  |   +0.72  933 |   -0.29 1972 |   -1.05 1656 |  Wofford
1345  Alliou Fall               =  +0.44      160  |   -1.03 2665 |   +1.47  305 |   +3.26 1276 |  Iona
1346  Devon Pryor               =  +0.44      226  |   -0.16 1847 |   +0.60  952 |   -2.30 1798 |  UTRGV
1347  Fallou Diagne             =  +0.43       96  |   +0.56 1095 |   -0.12 1785 |   -2.04 1771 |  Southern Miss.
1348  Tyler Harris              =  +0.43      116  |   -0.79 2460 |   +1.23  438 |   +3.12 1292 |  UNLV
1349  Armon Almuttar            =  +0.43       90  |   -0.14 1818 |   +0.57  983 |   -4.00 1961 |  Northwestern St.
1350  Parker Jones              =  +0.43      285  |   +0.98  701 |   -0.55 2252 |   -3.55 1919 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Jeremiah Davis            =  +0.42      227  |   +1.61  351 |   -1.19 2816 |   -3.56 1922 |  Montana St.
1352  Jay Rodgers               =  +0.42       96  |   -0.01 1689 |   +0.43 1127 |   +6.84  938 |  Penn St.
1353  Malik Shackleford         =  +0.42       83  |   +0.68  973 |   -0.27 1952 |  -12.84 2724 |  Coppin St.
1354  De'Ante Green             =  +0.41      275  |   +0.66  997 |   -0.25 1927 |   +4.38 1168 |  Tennessee Tech
1355  Makhan Diouf              =  +0.41      160  |   -0.25 1936 |   +0.66  891 |   -2.23 1792 |  Lindenwood
1356  Nikola Janicic            =  +0.41      160  |   -0.37 2068 |   +0.78  762 |   +4.26 1182 |  UT Martin
1357  Tre Powell                =  +0.41      117  |   +0.78  880 |   -0.37 2072 |  -12.28 2680 |  Alabama St.
1358  Kevon Vanderhorst         =  +0.40      379  |   -1.10 2732 |   +1.51  287 |   +1.39 1444 |  Iona
1359  Dominic Pangonis          =  +0.40      112  |   +0.62 1039 |   -0.21 1893 |  +11.49  599 |  Wright St.
1360  Gavin Doty                =  +0.40      189  |   +0.50 1150 |   -0.11 1762 |  +12.23  555 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Nick Petronio             =  +0.40      281  |   +0.49 1163 |   -0.09 1744 |   +3.29 1272 |  Delaware
1362  Olivier Rioux             =  +0.40      161  |   +0.36 1305 |   +0.04 1594 |   +2.97 1307 |  UC Irvine
1363  Gavin Lowe                =  +0.40      295  |   +0.73  925 |   -0.33 2016 |   -7.46 2272 |  Weber St.
1364  Abdullah Ahmed            =  +0.40      183  |   -1.24 2810 |   +1.64  233 |   -0.08 1580 |  Massachusetts
1365  Jaden Tengan              =  +0.39      321  |   +1.97  221 |   -1.57 3033 |   -5.79 2141 |  Long Beach St.
1366  Mikehi Williams           =  +0.39      180  |   +0.88  792 |   -0.49 2187 |   +3.51 1256 |  Cornell
1367  Mookie Cook               =  +0.39      186  |   +0.55 1098 |   -0.16 1828 |   +4.24 1184 |  San Jose St.
1368  Michael Belle             =  +0.39      162  |   +0.19 1481 |   +0.20 1422 |   +7.14  918 |  VCU
1369  Marcus Adams Jr.          =  +0.39      114  |   -1.21 2795 |   +1.60  248 |   +2.86 1316 |  Hawaii
1370  Landon Clark              =  +0.39      273  |   +0.54 1109 |   -0.15 1822 |   +0.67 1500 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Xavier Amos               =  +0.39      131  |   -0.57 2278 |   +0.96  620 |   +6.13 1003 |  Loyola Chicago
1372  Cooper Schwieger          =  +0.38      140  |   -0.37 2067 |   +0.76  788 |  +12.92  506 |  Florida St.
1373  Ashton Simmons            =  +0.38       88  |   +0.55 1097 |   -0.17 1844 |   +6.97  933 |  SFA
1374  Darius Adams              =  +0.38      187  |   -0.24 1926 |   +0.62  935 |  +12.80  518 |  NC State
1375  Amaree Abram              =  +0.38      279  |   -0.95 2595 |   +1.33  389 |   +0.14 1560 |  Drexel
1376  Ryan Hunt                 =  +0.38      126  |   +0.58 1080 |   -0.20 1876 |  +11.96  568 |  TCU
1377  Jorke Aav                 =  +0.38      159  |   -0.51 2220 |   +0.89  675 |   -0.50 1612 |  Longwood
1378  Brock Vice                =  +0.38      259  |   +0.91  774 |   -0.54 2235 |   -2.81 1852 |  Kansas St.
1379  Marin Petkov              =  +0.38      101  |   -0.34 2025 |   +0.71  836 |   +3.56 1247 |  Ohio
1380  Kaden Magwood             =  +0.37      125  |   -0.35 2032 |   +0.72  825 |  +10.56  665 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Sam Wright                =  +0.37      245  |   +0.57 1084 |   -0.20 1873 |   -2.74 1844 |  Colgate
1382  Mason Jones               =  +0.37      240  |   -0.95 2592 |   +1.32  394 |   -4.70 2037 |  Ball St.
1383  Caden Bell                =  +0.37      212  |   +0.36 1302 |   +0.01 1628 |   -2.92 1860 |  UTRGV
1384  Chace Holley              =  +0.37      183  |   -0.42 2113 |   +0.79  759 |   +4.81 1126 |  San Diego
1385  Nic Codie                 =  +0.37      142  |   -0.92 2572 |   +1.29  406 |   +8.16  843 |  SMU
1386  Christian Nitu            =  +0.37      148  |   +0.06 1621 |   +0.31 1274 |   +6.79  942 |  McNeese
1387  CHRIS.JONES               =  +0.36      163  |   -0.02 1693 |   +0.38 1185 |   +6.58  956 |  Georgia St.
1388  Tristan Burth             =  +0.36      213  |   -0.74 2417 |   +1.10  524 |   -1.95 1761 |  New Haven
1389  Kai Simpson               =  +0.36      246  |   -0.00 1681 |   +0.36 1203 |   -7.05 2239 |  Northwestern St.
1390  Jeremiah Jones            =  +0.36      248  |   +0.50 1158 |   -0.14 1799 |   +7.12  919 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Jabri Fitzpatrick         =  +0.36      253  |   +0.26 1409 |   +0.09 1539 |   +3.00 1306 |  Eastern Mich.
1392  Luke Rasmussen            =  +0.35      229  |   -0.21 1901 |   +0.57  985 |   +3.67 1232 |  Marshall
1393  Jaziah Harper             =  +0.35      186  |   +1.73  313 |   -1.37 2929 |   -5.20 2089 |  North Dakota St.
1394  Evan Boisdur              =  +0.35      236  |   +0.26 1405 |   +0.09 1545 |   -2.03 1770 |  Abilene Christian
1395  Danny Delgardo III        =  +0.35      254  |   +0.01 1671 |   +0.34 1240 |   +2.67 1334 |  N.C. A&T
1396  Isaiah Chappell           =  +0.34      247  |   +0.19 1480 |   +0.15 1472 |   +3.59 1239 |  UC Davis
1397  Tristan Hankins           =  +0.34      325  |   +0.73  915 |   -0.39 2090 |   -2.28 1795 |  UT Arlington
1398  James O'Donnell           =  +0.34      154  |   -0.06 1736 |   +0.41 1155 |   -0.52 1615 |  Portland
1399  Riley Massey              =  +0.34      362  |   +1.24  541 |   -0.90 2604 |   -5.68 2126 |  North Dakota St.
1400  Jaheem Webber             =  +0.34      205  |   +0.37 1294 |   -0.03 1667 |   +5.65 1042 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Ozgur Cengiz              =  +0.34      135  |   +0.42 1238 |   -0.08 1725 |   +5.67 1039 |  Stony Brook
1402  Damarion Winston          =  +0.34      122  |   -1.10 2731 |   +1.44  330 |   -4.93 2061 |  A&M-Corpus Christi
1403  Federico Grani            =  +0.34      107  |   +0.05 1625 |   +0.29 1308 |   +9.65  724 |  New Mexico
1404  Jaden Steppe              =  +0.34      195  |   +0.71  956 |   -0.37 2066 |   -2.89 1858 |  Montana St.
1405  Ty Pence                  =  +0.34      184  |   -0.36 2048 |   +0.69  861 |   +6.28  981 |  Akron
1406  Jamal Sumlin              =  +0.33      250  |   +0.62 1035 |   -0.29 1978 |   +0.55 1514 |  Kent St.
1407  BJ Ranson                 =  +0.33      286  |   -0.30 1982 |   +0.62  929 |   +4.62 1144 |  Saint Joseph's
1408  Ethan Taylor              =  +0.32      127  |   +0.40 1258 |   -0.08 1724 |  +11.34  607 |  Michigan St.
1409  Elijah Gertrude           =  +0.32      217  |   -0.23 1920 |   +0.55  997 |  +13.94  446 |  Virginia
1410  Justin Bolis              =  +0.32      240  |   +0.49 1165 |   -0.17 1838 |   -7.12 2244 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Owen Bronston, Jr.        =  +0.32      134  |   +0.11 1566 |   +0.21 1409 |   -3.27 1894 |  Cleveland St.
1412  Marcus McDonald           =  +0.31      147  |   +0.03 1656 |   +0.29 1305 |   -8.46 2357 |  LSU New Orleans
1413  Jaxson Ford               =  +0.31      146  |   -0.35 2031 |   +0.66  889 |   -5.62 2122 |  East Texas A&M
1414  Tijan Saine Jr.           =  +0.31      307  |   +0.44 1216 |   -0.13 1791 |   +0.36 1542 |  FIU
1415  Je'Shawn Stevenson        =  +0.31      333  |   +0.53 1122 |   -0.22 1901 |   +0.91 1478 |  North Texas
1416  Kent Jackson              =  +0.31      303  |   -0.26 1948 |   +0.57  984 |   -4.76 2043 |  North Florida
1417  Michael Madueme           =  +0.31      165  |   -1.17 2771 |   +1.48  300 |   +5.15 1094 |  Columbia
1418  Kaleb Popotte             =  +0.31       94  |   -0.73 2403 |   +1.04  571 |   -9.06 2417 |  Chicago St.
1419  Tylis Jordan              =  +0.31      364  |   +1.63  344 |   -1.32 2894 |   +5.00 1113 |  Georgia Tech
1420  Mynor Strong              =  +0.31      379  |   -0.28 1971 |   +0.59  955 |   -1.66 1729 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Brandon Garrison          =  +0.31      219  |   +1.59  356 |   -1.29 2877 |   +3.48 1258 |  Alabama
1422  Ethan Lin                 =  +0.30      197  |   +1.01  676 |   -0.71 2412 |   +2.26 1370 |  Penn
1423  Jayce Nathaniel           =  +0.30      188  |   +0.01 1670 |   +0.29 1296 |   +3.98 1204 |  UIC
1424  Elias Obenyah             =  +0.30      123  |   -0.05 1715 |   +0.35 1228 |   +3.92 1213 |  Stanford
1425  Zach Kinziger             =  +0.30      134  |   +0.64 1021 |   -0.34 2025 |   +3.90 1219 |  Wisconsin
1426  Izaiah Pasha              =  +0.30      208  |   -0.17 1860 |   +0.47 1083 |   +7.69  869 |  Duquesne
1427  Timoty van der Knaap      =  +0.29      175  |   -1.15 2756 |   +1.44  326 |   -2.38 1813 |  Bradley
1428  Cale Barclay              =  +0.29      190  |   +0.38 1281 |   -0.09 1742 |   -9.06 2418 |  Southern Utah
1429  Carlos Varela             =  +0.29      222  |   -0.81 2479 |   +1.10  519 |   -5.78 2140 |  UMBC
1430  Trap Johnson              =  +0.29      265  |   -0.34 2028 |   +0.63  919 |   +1.32 1449 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Eric Parnell              =  +0.29      123  |   +0.72  944 |   -0.43 2116 |   +3.38 1264 |  Georgia St.
1432  Jabez Jenkins             =  +0.28      214  |   -0.71 2393 |   +0.99  602 |   +1.50 1430 |  Belmont
1433  Yaroslav Nikonov          =  +0.28      316  |   +0.56 1091 |   -0.29 1973 |   -1.94 1759 |  Portland St.
1434  Carlos Medlock Jr.        =  +0.27      136  |   +0.62 1034 |   -0.35 2042 |  +10.93  634 |  Michigan St.
1435  James Morrow              =  +0.27      170  |   +0.34 1325 |   -0.07 1715 |   -8.43 2354 |  Jacksonville
1436  EJ Vernon                 =  +0.27      155  |   -0.76 2434 |   +1.03  577 |   +2.07 1389 |  Boston U.
1437  Eren Banks                =  +0.27      179  |   +0.13 1542 |   +0.13 1486 |   +0.00 1570 |  App State
1438  Jaylen Fenner             =  +0.27      287  |   -0.20 1884 |   +0.46 1093 |   +2.95 1309 |  Louisiana Tech
1439  Tanner Hayhurst           =  +0.26      251  |   -0.81 2478 |   +1.08  542 |   +4.14 1194 |  Western Mich.
1440  Chandler Jackson          =  +0.26      264  |   +1.13  605 |   -0.87 2566 |  -11.14 2611 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Frederik Erichsen         =  +0.26      247  |   -0.54 2253 |   +0.80  747 |   -3.73 1942 |  Radford
1442  Tayshawn Comer            =  +0.26      253  |   -0.80 2469 |   +1.06  558 |   +3.04 1301 |  Washington
1443  Aaron Ekwere              =  +0.26      288  |   -0.48 2187 |   +0.74  807 |   -3.72 1940 |  The Citadel
1444  Hamad Mousa               =  +0.26      229  |   +0.71  954 |   -0.45 2149 |   -8.27 2343 |  Cal Poly
1445  Bryce Ruglass Dortch      =  +0.25      136  |   -0.16 1846 |   +0.42 1138 |   +9.24  751 |  Notre Dame
1446  Braelon Green             =  +0.25      280  |   -0.64 2340 |   +0.90  664 |   +2.86 1317 |  Eastern Mich.
1447  Krisnan-Cole Ioane        =  +0.25      156  |   -0.11 1795 |   +0.36 1206 |  -10.97 2593 |  UIW
1448  Isaiah Watts              =  +0.25      259  |   -0.03 1701 |   +0.28 1318 |   -3.65 1933 |  UTSA
1449  Sheek Pearson             =  +0.25      103  |   +0.30 1356 |   -0.05 1697 |   +9.45  734 |  Saint Louis
1450  Marvin Christie III       =  +0.25      100  |   -0.27 1961 |   +0.52 1028 |   -0.91 1640 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Kany Musungay Tchanda     =  +0.25      126  |   +0.61 1049 |   -0.36 2056 |   -3.05 1873 |  Longwood
1452  Mujahiid Burton           =  +0.24       91  |   +0.72  928 |   -0.48 2180 |   +0.91 1476 |  N.C. A&T
1453  Brock Felder              =  +0.24      106  |   +1.45  416 |   -1.20 2824 |   -6.09 2164 |  Weber St.
1454  Kanye Clary               =  +0.24       90  |   +0.16 1514 |   +0.08 1550 |   +3.48 1257 |  Oklahoma St.
1455  Dillon Tingler            =  +0.24      178  |   -0.44 2137 |   +0.68  870 |   +0.45 1529 |  Drexel
1456  Tyran Mason               =  +0.24      290  |   +0.05 1634 |   +0.19 1425 |   +0.75 1493 |  ETSU
1457  Shaun Wysocki             =  +0.24      352  |   +0.53 1129 |   -0.29 1975 |   -3.62 1931 |  Denver
1458  CJ Beaumont               =  +0.24       97  |   -0.09 1773 |   +0.33 1249 |   +6.19  994 |  Kennesaw St.
1459  Isaiah Miranda            =  +0.23       83  |   -0.13 1804 |   +0.36 1204 |  -10.93 2591 |  Grambling
1460  Felipe Quinones           =  +0.23      323  |   +1.32  494 |   -1.09 2764 |   +1.39 1443 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Myles Mayfield            =  +0.23      295  |   +0.48 1173 |   -0.25 1930 |   -4.73 2040 |  UNC Asheville
1462  Jack Graham               =  +0.23      274  |   -0.41 2104 |   +0.64  907 |   -1.61 1725 |  Marist
1463  Christian Williams        =  +0.23      282  |   +0.48 1179 |   -0.25 1928 |   -0.01 1574 |  Cal St. Fullerton
1464  TJ Burch                  =  +0.23      202  |   -0.40 2087 |   +0.62  928 |   +1.47 1432 |  Utah
1465  Caleb Hollenbeck          =  +0.22      198  |   +0.97  713 |   -0.74 2442 |   +3.84 1220 |  Tennessee Tech
1466  Kaden Tate                =  +0.22      173  |   -1.61 3022 |   +1.84  153 |   -6.21 2171 |  North Dakota St.
1467  Papa Amadou Kante         =  +0.22      163  |   +0.48 1176 |   -0.26 1945 |   -3.37 1902 |  Little Rock
1468  Aidan Rice                =  +0.22      211  |   -0.07 1741 |   +0.29 1307 |   -3.07 1876 |  UC Riverside
1469  Dennis Parker, Jr.        =  +0.22      124  |   +0.84  824 |   -0.63 2332 |   +7.87  859 |  Kansas
1470  Oliver Kullamäe           =  +0.22      172  |   +0.41 1241 |   -0.20 1872 |   +4.64 1143 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Edward Onyia              =  +0.22      169  |   -0.27 1962 |   +0.49 1061 |   -1.17 1665 |  Marist
1472  Cameron Holmes            =  +0.22      180  |   +0.93  745 |   -0.72 2422 |  +10.17  692 |  Arizona
1473  Mason Lee                 =  +0.21      209  |   +0.47 1188 |   -0.26 1941 |   -1.31 1690 |  North Florida
1474  Alex Atkinson             =  +0.21      129  |   -1.34 2879 |   +1.55  268 |   +5.05 1103 |  Towson
1475  Rahmir Barno              =  +0.21      171  |   +1.13  606 |   -0.92 2631 |   -1.99 1766 |  UC San Diego
1476  Jason Fontenet II         =  +0.21      266  |   +0.06 1619 |   +0.16 1466 |   +9.49  732 |  Rhode Island
1477  Filip Malesevic           =  +0.21       82  |   +0.56 1092 |   -0.35 2038 |  +14.30  426 |  Arizona St.
1478  Saliou Niang              =  +0.21      265  |   +0.45 1212 |   -0.24 1921 |  +14.05  439 |  LSU
1479  Makhi Leach               =  +0.21      262  |   +1.14  600 |   -0.93 2646 |   +3.23 1278 |  Bowling Green
1480  Christian Jones           =  +0.20      217  |   +0.27 1393 |   -0.07 1713 |  +12.68  525 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Owen Larson               =  +0.20      315  |   -0.06 1734 |   +0.26 1342 |   +1.82 1412 |  Drake
1482  Oskar Stumer              =  +0.20      288  |   +0.14 1540 |   +0.07 1563 |   -3.46 1912 |  Denver
1483  Cal Liston                =  +0.20      106  |   +0.24 1430 |   -0.04 1681 |   +1.67 1426 |  VMI
1484  Connor Teasley            =  +0.20      108  |   -0.10 1786 |   +0.30 1280 |  -12.53 2703 |  Bethune-Cookman
1485  Dallas Hobbs              =  +0.20      206  |   -0.01 1688 |   +0.21 1405 |   +0.55 1512 |  Rice
1486  Kaia Isaac                =  +0.20      237  |   -1.03 2666 |   +1.23  433 |   -4.22 1985 |  Portland
1487  Josh Reed                 =  +0.20      282  |   +0.19 1492 |   +0.01 1625 |   +3.64 1236 |  Penn St.
1488  Lucas Toukam              =  +0.20      242  |   +0.23 1444 |   -0.03 1671 |   -6.70 2205 |  Northern Ariz.
1489  Karter Knox               =  +0.20      297  |   +0.51 1142 |   -0.32 2003 |   +1.97 1396 |  Louisville
1490  Aeneas Alexander          =  +0.20      208  |   -0.09 1766 |   +0.28 1312 |   +2.04 1392 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  CJ Jones                  =  +0.19      302  |   -0.91 2559 |   +1.11  517 |   +2.91 1313 |  Pacific
1492  Jacob McFarland           =  +0.19       90  |   +0.27 1389 |   -0.08 1727 |   +3.68 1231 |  Pacific
1493  Jarne Elouna Eyenga       =  +0.19      136  |   +1.22  552 |   -1.03 2730 |   +0.48 1523 |  Rice
1494  Dragos Lungu              =  +0.18      292  |   +0.87  802 |   -0.69 2382 |   +2.33 1363 |  Fresno St.
1495  Justin McBride            =  +0.18      108  |   +0.46 1206 |   -0.27 1957 |   +6.11 1006 |  Kentucky
1496  Blake Nettles             =  +0.18      111  |   +0.23 1445 |   -0.04 1684 |  -11.85 2652 |  Jackson St.
1497  Eian Elmer                =  +0.18      215  |   -0.32 2010 |   +0.51 1045 |   +3.72 1227 |  Wisconsin
1498  Chance Puryear            =  +0.18      204  |   +0.48 1178 |   -0.30 1989 |   -1.76 1741 |  Indiana St.
1499  Jalen Langsy              =  +0.18      308  |   +0.46 1207 |   -0.28 1958 |   +1.59 1428 |  South Alabama
1500  Sebastian Mack            =  +0.18      301  |   +0.38 1278 |   -0.20 1883 |   -0.29 1593 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Matt Mayock               =  +0.18      308  |   +0.93  748 |   -0.75 2450 |   -0.14 1584 |  American
1502  Jacob Meyer               =  +0.18      390  |   -0.11 1794 |   +0.29 1304 |   +2.84 1319 |  Georgia St.
1503  Issac Williamson          =  +0.18      204  |   -1.16 2764 |   +1.34  384 |   -1.18 1666 |  UNLV
1504  RJ Nance                  =  +0.18      220  |   -0.67 2355 |   +0.84  711 |   -3.10 1881 |  Portland
1505  Preston Turner            =  +0.18      138  |   -1.17 2773 |   +1.35  378 |   -1.49 1714 |  UTSA
1506  Jeremy Lorenz             =  +0.18      342  |   +1.15  593 |   -0.97 2678 |   +2.84 1320 |  St. Thomas (MN)
1507  Makuei Riek               =  +0.17      255  |   -0.52 2233 |   +0.70  854 |   +1.77 1415 |  Evansville
1508  Dylan Benner              =  +0.17      180  |   +0.28 1380 |   -0.11 1763 |   -2.29 1796 |  Army West Point
1509  Christian Alston          =  +0.17      168  |   +0.93  746 |   -0.76 2466 |   -1.28 1684 |  Tennessee St.
1510  Dayton Williams           =  +0.17       93  |   +0.48 1182 |   -0.31 1998 |   +5.36 1069 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Cooper Haynes             =  +0.17       85  |   -0.02 1696 |   +0.19 1431 |   +1.83 1411 |  Belmont
1512  Ty-Laur Johnson           =  +0.17      237  |   -0.76 2432 |   +0.92  644 |   -2.36 1812 |  Tennessee St.
1513  Will Occomy               =  +0.17       99  |   -1.37 2892 |   +1.54  276 |   -3.44 1907 |  Robert Morris
1514  Reese Miller              =  +0.16      246  |   -0.56 2264 |   +0.72  829 |   +5.53 1054 |  UTEP
1515  Cauã Pacheco              =  +0.16      211  |   -0.33 2016 |   +0.49 1057 |   -2.77 1848 |  Troy
1516  Brendan Coyle             =  +0.16      377  |   +0.06 1618 |   +0.10 1531 |   +4.82 1125 |  Siena
1517  Tiefing Diawara           =  +0.16      117  |   +1.54  377 |   -1.38 2937 |   +6.79  941 |  South Fla.
1518  Devyn Martin              =  +0.16       93  |   -0.26 1946 |   +0.41 1145 |   -1.38 1700 |  Lipscomb
1519  EJ Walker                 =  +0.15      180  |   +0.21 1463 |   -0.05 1700 |   +0.46 1524 |  Western Ky.
1520  Vasileious Pourlidas      =  +0.15      172  |   +1.24  536 |   -1.09 2765 |   +2.22 1375 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Micah Smith               =  +0.15      179  |   -0.10 1782 |   +0.25 1354 |   -9.22 2428 |  West Ga.
1522  Ethan Sabec               =  +0.15       85  |   -0.39 2079 |   +0.54 1007 |   +0.92 1475 |  Princeton
1523  Jordan Marsh              =  +0.15      149  |   +0.38 1283 |   -0.23 1911 |   -0.10 1582 |  Temple
1524  Lazerek Houston           =  +0.15      331  |   +1.29  512 |   -1.14 2792 |   -2.29 1797 |  Washington St.
1525  Josiah Parker             =  +0.15      207  |   +0.61 1046 |   -0.46 2161 |   +7.11  922 |  Georgetown
1526  Dominykas Pleta           =  +0.15      191  |   -0.47 2170 |   +0.61  938 |  +12.35  547 |  Iowa St.
1527  Luke Isaak                =  +0.15       84  |   -0.49 2201 |   +0.64  913 |   +5.71 1036 |  UC Irvine
1528  Jackson Hicke             =  +0.14      369  |   -0.13 1811 |   +0.28 1325 |   +0.01 1568 |  Princeton
1529  Ne'quan Brown             =  +0.14      207  |   +0.72  943 |   -0.57 2279 |   -2.14 1781 |  Green Bay
1530  Victor Valdes             =  +0.14      279  |   +0.52 1137 |   -0.38 2076 |   +1.95 1399 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Josh Smith                =  +0.14      206  |   +0.59 1070 |   -0.45 2137 |   -5.69 2129 |  Southern Ind.
1532  Zack Davidson             =  +0.14      196  |   +0.05 1623 |   +0.08 1547 |   +3.52 1249 |  Hawaii
1533  Ty'Reek Coleman           =  +0.14      159  |   +0.40 1262 |   -0.27 1948 |  +11.74  584 |  Iowa
1534  Mikah Ballew              =  +0.14      271  |   +0.39 1268 |   -0.25 1936 |   -1.54 1718 |  CSUN
1535  Jake Davis                =  +0.14      120  |   -1.09 2725 |   +1.23  437 |   -5.99 2158 |  Cal Poly
1536  Daniel Ogunyemi           =  +0.14      267  |   +0.40 1263 |   -0.26 1946 |   -5.16 2084 |  Yale
1537  Deke Cooper Jr            =  +0.13      171  |   +0.59 1074 |   -0.45 2146 |   +1.38 1445 |  Army West Point
1538  Victor Okojie             =  +0.13      374  |   +0.13 1550 |   +0.01 1632 |   -0.45 1605 |  UMass Lowell
1539  Akir Souare               =  +0.13      139  |   -0.20 1882 |   +0.33 1253 |   +8.41  826 |  Pittsburgh
1540  Andy Sigiscar             =  +0.13      188  |   -0.46 2168 |   +0.60  953 |   +0.85 1482 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Jefferson McLamb          =  +0.13      195  |   -0.10 1777 |   +0.22 1386 |   -2.47 1821 |  Charleston So.
1542  Louis OKeefe              =  +0.13      145  |   -0.82 2481 |   +0.95  630 |   +0.80 1487 |  Princeton
1543  Levi Ball                 =  +0.13      199  |   -0.54 2249 |   +0.66  885 |   +5.43 1061 |  Kennesaw St.
1544  Ognjen Stankovic          =  +0.13      263  |   -0.45 2146 |   +0.57  978 |   -4.42 2008 |  Manhattan
1545  Isaiah Howard             =  +0.12      316  |   -0.15 1832 |   +0.27 1333 |   -2.81 1851 |  Grambling
1546  Julius Price              =  +0.12      357  |   +0.39 1265 |   -0.27 1956 |   +5.24 1083 |  Stanford
1547  Nyk Lewis                 =  +0.12      281  |   +0.68  976 |   -0.56 2262 |   +7.25  908 |  VCU
1548  Cameron Elwer             =  +0.12      223  |   +0.98  703 |   -0.86 2551 |   +6.28  980 |  Furman
1549  Anthony Isaac Jr.         =  +0.12      237  |   -0.06 1729 |   +0.18 1438 |   -4.22 1987 |  Purdue Fort Wayne
1550  Eli Pippins               =  +0.12      253  |   -0.40 2093 |   +0.52 1025 |  -19.47 3023 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Jeremiah Johnson          =  +0.12      114  |   +0.14 1538 |   -0.02 1656 |   +7.73  867 |  Tulsa
1552  Jaylen Thompson           =  +0.12      193  |   -0.86 2514 |   +0.98  609 |   +2.07 1388 |  Pacific
1553  Jeremy Elyzee             =  +0.12      310  |   +1.30  505 |   -1.19 2813 |   +0.55 1515 |  UAB
1554  David Torresani           =  +0.11      107  |   -1.46 2945 |   +1.58  261 |   +9.41  738 |  San Diego St.
1555  Kyle Waltz                =  +0.11      176  |   +0.76  894 |   -0.65 2357 |   +2.57 1339 |  Miami (OH)
1556  Chris Uwayo Jr            =  +0.11      108  |   -0.52 2225 |   +0.63  924 |   +0.00 1571 |  UTRGV
1557  Dallis Dillard            =  +0.11      147  |   +0.26 1402 |   -0.16 1823 |   -2.69 1840 |  Temple
1558  Jackson Cooper            =  +0.11      257  |   -0.62 2321 |   +0.73  814 |   -1.86 1751 |  Indiana St.
1559  Dontae Russo-Nance        =  +0.11      144  |   -0.56 2272 |   +0.67  878 |   +6.16  998 |  Pepperdine
1560  Jaen Chatman              =  +0.10       84  |   +0.63 1026 |   -0.53 2227 |  +10.06  699 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  AJ Abrams                 =  +0.10      193  |   -0.36 2054 |   +0.46 1089 |  -19.69 3030 |  Mississippi Val.
1562  Darius Ratliff            =  +0.10      229  |   -0.06 1726 |   +0.16 1462 |  +12.94  505 |  Southern California
1563  Ali Diouf                 =  +0.10      103  |   +1.02  672 |   -0.91 2627 |   -3.82 1951 |  Quinnipiac
1564  Seydina N'Diaye           =  +0.10      194  |   -0.68 2367 |   +0.78  772 |   +0.58 1509 |  FIU
1565  Amir Taylor               =  +0.10      218  |   -0.17 1855 |   +0.27 1339 |   +3.29 1273 |  Kennesaw St.
1566  Izzy Miles                =  +0.10       94  |   -0.03 1703 |   +0.13 1489 |   -6.78 2211 |  Northwestern St.
1567  Blake Forrest             =  +0.10      224  |   -0.27 1963 |   +0.37 1191 |   -4.37 2003 |  Colgate
1568  Jameel Morris             =  +0.10      196  |   -0.17 1861 |   +0.27 1327 |  -12.08 2666 |  Bethune-Cookman
1569  Carter Bjerke             =  +0.10      344  |   +0.49 1171 |   -0.39 2088 |   +3.12 1291 |  St. Thomas (MN)
1570  Del Jones                 =  +0.09      103  |   -0.92 2570 |   +1.02  584 |   +8.11  846 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Brandon Hall              =  +0.09       86  |   +0.44 1218 |   -0.35 2036 |   +6.25  986 |  Duquesne
1572  Lincoln Goodwin           =  +0.09      291  |   +1.57  363 |   -1.48 2987 |   +3.32 1269 |  Kansas City
1573  Brennan Miller            =  +0.09      219  |   +0.52 1132 |   -0.43 2121 |   -4.20 1982 |  SIUE
1574  Chance Trujillo           =  +0.09      279  |   -1.03 2659 |   +1.12  509 |   +2.71 1329 |  Hawaii
1575  Jasiah Jervis             =  +0.08      270  |   -0.58 2286 |   +0.67  882 |  +10.22  685 |  Michigan St.
1576  Marvin McGhee IV          =  +0.08      163  |   +0.98  705 |   -0.90 2601 |   +9.21  755 |  UC Santa Barbara
1577  Elijah Hulsewe            =  +0.08       84  |   +0.30 1361 |   -0.22 1898 |   +6.36  971 |  UCF
1578  B.B. Knight               =  +0.08       84  |   -0.24 1927 |   +0.32 1267 |   -1.51 1715 |  UTRGV
1579  Assane Diop               =  +0.08      293  |   +1.32  492 |   -1.25 2854 |   +2.24 1373 |  Kansas City
1580  Abijah Franklin           =  +0.07      246  |   +0.77  886 |   -0.70 2397 |   +5.50 1058 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Courtland Muldrew         =  +0.07      114  |   -0.24 1934 |   +0.32 1266 |  +10.11  696 |  Georgia Tech
1582  Austin Williford          =  +0.07      210  |   -0.84 2494 |   +0.91  652 |   +5.53 1053 |  Saint Joseph's
1583  Khani Rooths              =  +0.07      238  |   -1.04 2673 |   +1.11  516 |   +5.73 1033 |  Oklahoma
1584  TJ Robinson               =  +0.07      226  |   +0.18 1496 |   -0.12 1775 |   -1.43 1707 |  Longwood
1585  Luke Skaljac              =  +0.07      212  |   +0.61 1053 |   -0.54 2239 |   +2.10 1384 |  Miami (OH)
1586  Shawn Simmons II          =  +0.07       83  |   +0.13 1548 |   -0.07 1709 |   +4.90 1121 |  Houston Christian
1587  Dalton Scantlebury        =  +0.06      130  |   +0.12 1557 |   -0.05 1696 |   +0.90 1479 |  Penn
1588  Jayden Ndjigue            =  +0.06      110  |   -0.51 2211 |   +0.57  982 |   -4.40 2007 |  Massachusetts
1589  Vice Zanki                =  +0.06      105  |   +0.15 1528 |   -0.08 1726 |   -2.72 1842 |  La Salle
1590  Quintero Barnett          =  +0.06      284  |   -0.49 2195 |   +0.55 1000 |   -1.48 1711 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Xander Pintelon           =  +0.06      168  |   -0.39 2083 |   +0.46 1101 |   +6.97  932 |  Wake Forest
1592  Tony Williams             =  +0.06      266  |   -0.07 1749 |   +0.14 1484 |   +0.46 1526 |  Fairfield
1593  Larry Johnson             =  +0.06      236  |   +0.94  742 |   -0.87 2573 |   +5.21 1087 |  McNeese
1594  Elidjah Savane            =  +0.06      225  |   -1.04 2670 |   +1.10  523 |   -1.06 1658 |  Ga. Southern
1595  Denis Badalau             =  +0.06       86  |   -0.42 2112 |   +0.48 1072 |   +3.30 1271 |  Towson
1596  Nate Guerengomba          =  +0.06      117  |   +0.52 1133 |   -0.46 2156 |   -7.83 2308 |  Quinnipiac
1597  Jayden Harrington         =  +0.06      130  |   -1.03 2662 |   +1.09  534 |   -4.31 2001 |  Colgate
1598  Tahlan Pettway            =  +0.06      343  |   +1.21  561 |   -1.15 2795 |   +5.09 1099 |  UNCW
1599  Tom House                 =  +0.06      294  |   +1.26  526 |   -1.21 2825 |   +5.53 1052 |  Furman
1600  Madison Durr              =  +0.06      267  |   -0.44 2132 |   +0.49 1055 |  -10.49 2553 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Gavin Headings            =  +0.06      115  |   +0.29 1373 |   -0.23 1909 |   -4.82 2047 |  Cleveland St.
1602  Elijah Parker             =  +0.05      150  |   +0.07 1605 |   -0.02 1655 |   -2.13 1780 |  Central Conn. St.
1603  Isaiah Malone             =  +0.05      160  |   +0.59 1065 |   -0.54 2241 |   +3.09 1295 |  UCF
1604  Jack Medalie              =  +0.05      118  |   -0.56 2274 |   +0.62  934 |   -7.42 2270 |  Stonehill
1605  EESHER.SINGH.SARAI        =  +0.05      126  |   +0.46 1200 |   -0.42 2103 |   -8.51 2365 |  Winthrop
1606  Josh Hayes                =  +0.05      174  |   -1.00 2636 |   +1.05  565 |   -0.50 1613 |  Tarleton St.
1607  Tristan Thompson          =  +0.04      260  |   -1.38 2897 |   +1.43  336 |   -5.16 2081 |  Coastal Carolina
1608  Deng Garang               =  +0.04      105  |   +0.82  845 |   -0.78 2486 |   +3.51 1254 |  Illinois St.
1609  Elijah Brooks             =  +0.04      195  |   -0.48 2184 |   +0.52 1031 |   -1.99 1765 |  FGCU
1610  Gioacchino Panzini        =  +0.04      119  |   -0.47 2176 |   +0.51 1037 |   +3.04 1300 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Noah Pagotto              =  +0.04      321  |   -0.33 2012 |   +0.36 1201 |   -2.87 1856 |  Northern Ky.
1612  Ethan Croley              =  +0.04      266  |   +1.03  664 |   -1.00 2700 |   -3.60 1928 |  Jacksonville St.
1613  Arterio Morris            =  +0.03      177  |   -0.48 2181 |   +0.51 1040 |   -2.26 1793 |  Tennessee St.
1614  TJ Crumble                =  +0.03      128  |   -0.86 2510 |   +0.89  674 |   +1.92 1404 |  North Texas
1615  Will McClendon            =  +0.03      221  |   +0.80  860 |   -0.77 2480 |   +2.78 1323 |  Pepperdine
1616  Ashley Sims, II           =  +0.03      281  |   -0.33 2015 |   +0.36 1212 |  -10.80 2576 |  Southeastern La.
1617  Anthony Thompson          =  +0.03      199  |   -0.08 1754 |   +0.11 1524 |   +6.29  978 |  Ohio St.
1618  Mikhail Pocknett          =  +0.03      213  |   +0.20 1472 |   -0.17 1846 |  -10.03 2514 |  Gardner-Webb
1619  Brycen Blaine             =  +0.02      354  |   -0.97 2608 |   +0.99  599 |   +0.34 1545 |  East Carolina
1620  DJ Sandi                  =  +0.02      134  |   -0.76 2433 |   +0.78  770 |   -1.49 1713 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Maki Johnson              =  +0.02      232  |   +1.88  252 |   -1.86 3127 |   +1.44 1435 |  ETSU
1622  Jordan Pyke               =  +0.02      301  |   +0.52 1139 |   -0.50 2195 |   +5.21 1086 |  Arkansas St.
1623  Victory Onuetu            =  +0.02      107  |   -1.28 2839 |   +1.30  401 |   +3.12 1293 |  Wisconsin
1624  Max Majerle               =  +0.02      144  |   +1.32  495 |   -1.30 2883 |   -9.79 2490 |  Northern Ariz.
1625  Zsombor Maronka           =  +0.02      119  |   +1.01  680 |   -0.99 2696 |  +11.02  628 |  St. John's (NY)
1626  Ryan Zan                  =  +0.02      343  |   -0.44 2135 |   +0.45 1104 |   -2.11 1779 |  New Hampshire
1627  Elhadji Diallo            =  +0.01      137  |   -1.45 2937 |   +1.46  308 |   -1.08 1659 |  UMass Lowell
1628  BJ Omot                   =  +0.01      176  |   -0.21 1900 |   +0.22 1388 |   -3.44 1908 |  CSUN
1629  Charles Johnston          =  +0.01      267  |   +0.94  737 |   -0.93 2645 |   +4.84 1122 |  Furman
1630  Baboucarr Njie            =  +0.01      153  |   -0.09 1767 |   +0.10 1533 |   -0.65 1623 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Wyatt DeGraaf             =  +0.01      106  |   +0.12 1559 |   -0.10 1759 |   -0.44 1604 |  Brown
1632  Youssouf Singare          =  +0.01      170  |   -1.07 2701 |   +1.08  543 |  -21.51 3074 |  Wagner
1633  Mitchell Taylor           =  +0.01      189  |   -0.75 2426 |   +0.76  789 |   -2.33 1803 |  South Carolina St.
1634  Hudson Franz              =  +0.01      309  |   -0.41 2101 |   +0.42 1142 |   -4.78 2044 |  Maine
1635  Javion Guy-King           =  +0.01      157  |   -0.56 2265 |   +0.56  991 |   -2.31 1800 |  Ball St.
1636  Freddie Dilione V         =  +0.01      205  |   -1.87 3110 |   +1.88  137 |   +7.01  927 |  Georgia
1637  Kareem Thomas             =  +0.01       86  |   -1.82 3089 |   +1.82  160 |  +11.24  613 |  Seton Hall
1638  Katrelle Harmon           =  +0.00      230  |   +0.11 1572 |   -0.10 1755 |   +3.25 1277 |  Creighton
1639  Chaze Harris              =  +0.00      194  |   +0.88  795 |   -0.87 2571 |   +4.16 1191 |  Charlotte
1640  Ernest Shelton            =  +0.00      250  |   +0.68  984 |   -0.67 2372 |  +10.96  632 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Charlie Dimmock           =  +0.00       98  |   -0.29 1979 |   +0.29 1292 |   -5.72 2131 |  Denver
1642  Cooper Noard              =  +0.00      297  |   +0.94  741 |   -0.94 2649 |   -2.35 1808 |  Samford
1643  Cameron Jackson           =  +0.00      179  |   +0.74  909 |   -0.74 2443 |   -3.81 1950 |  Radford
1644  Tyrin Jones               =  -0.00      357  |   +0.87  800 |   -0.88 2576 |   -1.22 1672 |  UNLV
1645  Dimitri Clerc             =  -0.00       96  |   -0.25 1944 |   +0.25 1356 |   +0.39 1536 |  Massachusetts
1646  RJ Greer                  =  -0.00      140  |   +0.83  839 |   -0.83 2526 |   -3.72 1941 |  UNC Greensboro
1647  Dylan Bordon              =  -0.00      304  |   -0.36 2049 |   +0.35 1216 |   +3.01 1305 |  San Francisco
1648  Mantas Kocanas            =  -0.00      103  |   +0.13 1545 |   -0.14 1796 |   +5.03 1105 |  California
1649  Boden Williams            =  -0.01      282  |   +0.18 1495 |   -0.19 1867 |   -4.26 1993 |  Oral Roberts
1650  Chudi Dioramma            =  -0.01      160  |   +0.11 1564 |   -0.12 1778 |   +2.48 1345 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Sasa Ciani                =  -0.01      111  |   -0.06 1728 |   +0.04 1586 |   -7.92 2318 |  Sacramento St.
1652  Ashton Reynolds           =  -0.01      158  |   -0.36 2052 |   +0.35 1229 |   -6.78 2210 |  Central Conn. St.
1653  Jaeden Roberts            =  -0.01      212  |   +0.22 1452 |   -0.23 1910 |   -7.63 2297 |  Western Caro.
1654  Ryan Agarwal              =  -0.01      235  |   -0.38 2072 |   +0.36 1199 |   +2.05 1391 |  Loyola Chicago
1655  Cole Crissman             =  -0.01       88  |   -0.89 2537 |   +0.87  682 |   -1.85 1749 |  Ga. Southern
1656  Bradey Henige             =  -0.01      246  |   +1.14  598 |   -1.16 2798 |   +1.29 1450 |  Fresno St.
1657  Jasraj Gill               =  -0.02      281  |   +0.23 1442 |   -0.25 1925 |   -2.34 1806 |  Lafayette
1658  Jayden Dawson             =  -0.02      234  |   -0.25 1942 |   +0.23 1377 |   +3.07 1296 |  Loyola Chicago
1659  Liam McChesney            =  -0.02      184  |   +0.36 1296 |   -0.39 2083 |   -4.98 2063 |  Manhattan
1660  Justus McNair             =  -0.02      213  |   +0.03 1655 |   -0.05 1694 |   +2.15 1379 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Will Lovings-Watts        =  -0.02      290  |   +0.88  798 |   -0.90 2609 |   -9.88 2502 |  Chicago St.
1662  Quentin Heady             =  -0.03      132  |   +1.30  504 |   -1.33 2899 |   -9.89 2504 |  Bethune-Cookman
1663  Bowyn Beatty              =  -0.03      119  |   +0.41 1242 |   -0.44 2128 |   -3.74 1943 |  La Salle
1664  Tolu Samuels              =  -0.03       82  |   -0.05 1717 |   +0.02 1609 |   +4.80 1128 |  NIU
1665  Momo Nkugwa               =  -0.03      276  |   +0.87  801 |   -0.91 2618 |   -4.89 2053 |  Vermont
1666  Josh Jones                =  -0.03      196  |   -0.68 2369 |   +0.65  905 |   -0.80 1635 |  North Dakota
1667  Jarred Hall               =  -0.04      135  |   +0.68  974 |   -0.72 2426 |   -1.46 1708 |  Middle Tenn.
1668  Christopher Parker        =  -0.04      159  |   -1.22 2799 |   +1.18  465 |   -4.53 2013 |  South Carolina St.
1669  Jaquan Womack             =  -0.04      264  |   +0.35 1322 |   -0.39 2082 |   +3.38 1263 |  Towson
1670  Diego Garavaglia          =  -0.04       92  |   +0.60 1055 |   -0.64 2345 |   +8.78  792 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Tyler Nelson              =  -0.04      267  |   +1.35  478 |   -1.39 2942 |   +5.32 1076 |  UNCW
1672  Bailey Nunn               =  -0.04      216  |   -0.14 1827 |   +0.10 1529 |   +0.26 1553 |  Cal St. Fullerton
1673  Quentin Duncan            =  -0.04      169  |   -0.45 2153 |   +0.41 1152 |   -8.53 2367 |  NJIT
1674  Jalen Lyn                 =  -0.05      192  |   +0.73  926 |   -0.77 2475 |   -4.75 2042 |  Little Rock
1675  Taye Moore                =  -0.05      204  |   -0.70 2384 |   +0.65  900 |   -7.62 2294 |  Western Ill.
1676  Clayton Parker            =  -0.05      249  |   +1.66  333 |   -1.71 3087 |   -7.30 2261 |  Morehead St.
1677  Demetrius Lilley          =  -0.05      258  |   +0.05 1638 |   -0.09 1746 |   -1.18 1667 |  Binghamton
1678  Danny Carbuccia           =  -0.05      287  |   -1.13 2748 |   +1.08  541 |   +0.07 1563 |  Massachusetts
1679  Tim Franks                =  -0.06      280  |   +0.09 1585 |   -0.15 1810 |   +1.73 1422 |  St. Thomas (MN)
1680  Christian King            =  -0.06      196  |   +0.64 1015 |   -0.70 2399 |   -4.25 1988 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Mason Ritter              =  -0.06      263  |   +0.38 1285 |   -0.44 2124 |   +3.97 1206 |  Columbia
1682  Chuck Love III            =  -0.07      180  |   -0.07 1743 |   +0.00 1636 |   -6.20 2170 |  Austin Peay
1683  Tyler Behrend             =  -0.07      163  |   +0.19 1490 |   -0.26 1938 |   +6.51  961 |  Grand Canyon
1684  Bryson Wilson             =  -0.07      124  |   -0.47 2177 |   +0.40 1160 |   -5.83 2145 |  Saint Peter's
1685  Tan Yildizoglu            =  -0.07      269  |   -0.25 1938 |   +0.18 1441 |   +4.92 1119 |  Siena
1686  Timotej Malovec           =  -0.07      206  |   +0.82  851 |   -0.89 2594 |   -4.84 2049 |  Kansas St.
1687  Jean Lafleur              =  -0.07      110  |   -0.41 2100 |   +0.33 1245 |  -18.27 2984 |  ULM
1688  Mari Jordan               =  -0.08      212  |   -0.36 2050 |   +0.28 1315 |  -12.10 2667 |  Bethune-Cookman
1689  Carson Johnson            =  -0.08      385  |   -0.17 1851 |   +0.09 1543 |   -4.07 1967 |  Denver
1690  Kevin Paul Jr.            =  -0.08      154  |   +0.47 1186 |   -0.55 2251 |   -4.29 1996 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Stefanos Spartalis        =  -0.08      335  |   -0.80 2466 |   +0.72  830 |  -10.02 2513 |  Monmouth
1692  Tiger Cuff                =  -0.08       88  |   -0.45 2155 |   +0.37 1192 |   +2.68 1332 |  Hawaii
1693  Sasha Savkov              =  -0.08      270  |   -0.48 2191 |   +0.40 1162 |   +2.62 1337 |  UT Martin
1694  Cam Thrower               =  -0.09      154  |   +0.05 1629 |   -0.14 1794 |   -5.02 2069 |  Elon
1695  Malik Messina-Moore       =  -0.09      271  |   +0.85  818 |   -0.94 2654 |   +1.99 1393 |  Illinois St.
1696  Michael Walz              =  -0.09      187  |   -0.67 2363 |   +0.58  969 |   +4.37 1170 |  Charlotte
1697  KK Robinson               =  -0.09      132  |   -0.31 1999 |   +0.22 1389 |   -7.30 2260 |  New Mexico St.
1698  Jack Payne                =  -0.09      313  |   -0.21 1895 |   +0.12 1512 |   -6.32 2177 |  Long Beach St.
1699  Kendrick De Luna          =  -0.09      165  |   -0.60 2303 |   +0.51 1041 |   -0.70 1625 |  Cal St. Fullerton
1700  Zack Parks                =  -0.10      244  |   -0.05 1719 |   -0.05 1688 |   -1.70 1736 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Bol Dengdit               =  -0.10      230  |   -0.57 2280 |   +0.47 1078 |   +2.78 1324 |  Hawaii
1702  Eli Sancomb               =  -0.10      259  |   +0.64 1016 |   -0.75 2446 |   +0.38 1538 |  Liberty
1703  Elías Pálsson             =  -0.10       82  |   +0.21 1461 |   -0.31 2001 |  -10.99 2598 |  Detroit Mercy
1704  Eric Acker                =  -0.11      339  |   -0.22 1913 |   +0.11 1514 |   -4.25 1990 |  Northern Ky.
1705  Roger Fabrega Urpina      =  -0.11      295  |   +0.79  877 |   -0.90 2603 |   +2.45 1350 |  Fresno St.
1706  Mohamed Sankhe            =  -0.11      139  |   -0.81 2476 |   +0.70  855 |   -3.18 1886 |  Washington St.
1707  Filip Borovicanin         =  -0.11      316  |   -0.08 1761 |   -0.03 1669 |   +8.57  812 |  Xavier
1708  Trent Middleton Jr.       =  -0.11      139  |   -0.45 2149 |   +0.33 1247 |   -4.87 2052 |  Louisiana
1709  Kade Sebastian            =  -0.12      146  |   +0.34 1329 |   -0.45 2147 |   -3.02 1872 |  American
1710  Aliou Maiga               =  -0.12      103  |   +0.18 1499 |   -0.30 1986 |   +5.02 1107 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Mert Kocagozoglu          =  -0.12      127  |   +0.73  919 |   -0.85 2539 |   -7.78 2307 |  Bucknell
1712  Terry Coner Jr.           =  -0.12      315  |   +0.27 1399 |   -0.39 2084 |   -1.69 1734 |  California Baptist
1713  Ramel Bethea              =  -0.12       85  |   -0.52 2226 |   +0.40 1164 |   -5.24 2092 |  The Citadel
1714  Kedrick Curtis            =  -0.13      263  |   +1.54  375 |   -1.67 3073 |   -1.96 1763 |  Sacred Heart
1715  Eoin Dillon               =  -0.13      142  |   -0.35 2041 |   +0.22 1387 |   -2.55 1829 |  Belmont
1716  Bradyn Hubbard            =  -0.13      200  |   +1.34  484 |   -1.47 2980 |   -4.99 2066 |  Little Rock
1717  Carter Evanson            =  -0.13      275  |   -0.09 1774 |   -0.04 1680 |   -1.62 1727 |  North Dakota
1718  Keyon Kensie Jr.          =  -0.14      111  |   -0.18 1870 |   +0.04 1588 |   +3.33 1268 |  Nevada
1719  Isaiah Abraham            =  -0.14      262  |   +0.06 1612 |   -0.20 1879 |   -1.29 1686 |  Kansas St.
1720  Kota Suttle Jr.           =  -0.14      118  |   -0.12 1799 |   -0.02 1654 |   -2.30 1799 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Malik Abdullahi           =  -0.14      215  |   -0.37 2063 |   +0.22 1385 |   -0.61 1621 |  Princeton
1722  Jeremiah Jenkins          =  -0.14      342  |   -0.14 1819 |   -0.00 1644 |   -1.68 1733 |  Brown
1723  Mayar Wol                 =  -0.15       95  |   -0.83 2489 |   +0.69  863 |   +7.39  901 |  Seton Hall
1724  Antoine Hurns             =  -0.15      140  |   -0.33 2013 |   +0.18 1439 |   +3.15 1286 |  N.C. A&T
1725  Justin Moore              =  -0.15      290  |   -0.43 2123 |   +0.28 1313 |   -6.80 2215 |  Hofstra
1726  Jaylen Washington         =  -0.15      273  |   -0.73 2404 |   +0.58  971 |   +3.66 1233 |  Western Mich.
1727  Mikey Williams            =  -0.15       99  |   -1.43 2921 |   +1.28  414 |   -7.58 2288 |  Sacramento St.
1728  Dwayne Pierce             =  -0.15      295  |   +0.19 1493 |   -0.34 2023 |   -4.62 2028 |  Grambling
1729  Sash Gavalyugov           =  -0.15      228  |   +0.50 1154 |   -0.65 2355 |   +4.28 1180 |  Santa Clara
1730  Jaden Slaughter           =  -0.15      212  |   +0.08 1596 |   -0.23 1917 |   -2.54 1828 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Brenden Moss              =  -0.15      131  |   -0.40 2090 |   +0.24 1363 |   -1.59 1723 |  Kent St.
1732  Youssouf Traore           =  -0.16      167  |   +0.96  717 |   -1.12 2784 |   +4.78 1129 |  UTEP
1733  Kareem Stagg              =  -0.16      218  |   +1.50  391 |   -1.66 3071 |   +4.24 1183 |  Georgia
1734  Francis Chukwudebelu      =  -0.16       86  |   -0.46 2159 |   +0.30 1289 |   +1.90 1405 |  Santa Clara
1735  Andrew Ball               =  -0.16      164  |   +0.41 1254 |   -0.57 2270 |   +1.80 1413 |  Richmond
1736  Zamoku Weluche-Ume        =  -0.16       88  |   -0.31 1998 |   +0.15 1476 |   +0.42 1534 |  Old Dominion
1737  Kylan Howze               =  -0.17      201  |   -0.61 2310 |   +0.44 1118 |   +3.65 1235 |  Old Dominion
1738  Josiah Lawson             =  -0.17      189  |   -0.29 1976 |   +0.12 1502 |   +0.42 1533 |  Howard
1739  Jed Miller                =  -0.17      226  |   +0.22 1448 |   -0.39 2091 |   -4.30 1998 |  Montana St.
1740  Junjie Wang               =  -0.17      284  |   -1.05 2679 |   +0.87  680 |   -1.35 1694 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  KC Ibekwe                 =  -0.17      172  |   -0.87 2516 |   +0.70  859 |   -2.57 1833 |  Portland St.
1742  Nate Malosa               =  -0.17      229  |   -1.52 2971 |   +1.35  380 |  -12.45 2693 |  Milwaukee
1743  Phat Phat Brooks          =  -0.17      321  |   +0.54 1102 |   -0.72 2423 |   -7.04 2238 |  Central Mich.
1744  Jase Butler               =  -0.17      381  |   +1.17  581 |   -1.35 2914 |   +0.57 1511 |  Colorado St.
1745  Anthony Robinson          =  -0.18      216  |   +1.16  590 |   -1.34 2909 |   +2.20 1376 |  Pepperdine
1746  Tyler Lundblade           =  -0.18      207  |   -0.77 2447 |   +0.59  958 |   +5.01 1110 |  Tennessee
1747  Leo Ricketts              =  -0.18      245  |   -0.15 1829 |   -0.03 1670 |   -9.27 2433 |  Loyola Maryland
1748  Mathis Courbon            =  -0.18      115  |   -0.49 2193 |   +0.31 1275 |  +10.79  643 |  Murray St.
1749  Jaden Johnson             =  -0.18      256  |   +1.33  490 |   -1.51 3001 |   -2.57 1832 |  La Salle
1750  Anthony Ruffolo           =  -0.18      339  |   -0.02 1695 |   -0.16 1831 |   -0.67 1624 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Myles Walker              =  -0.18      109  |   -0.43 2130 |   +0.25 1357 |   +1.85 1410 |  Nevada
1752  George Natsvlishvili      =  -0.19      152  |   +0.50 1149 |   -0.69 2386 |   -3.17 1884 |  Winthrop
1753  Japhet Moupadele          =  -0.19      184  |   -0.40 2096 |   +0.22 1396 |   -5.07 2072 |  Youngstown St.
1754  Noah Williams             =  -0.19      159  |   -1.34 2883 |   +1.15  488 |   -4.56 2021 |  Bradley
1755  Jackson Paveletzke        =  -0.19      269  |   +0.35 1318 |   -0.54 2230 |   +2.68 1331 |  Ohio
1756  Samuel Nosakhare          =  -0.19      223  |   +0.27 1390 |   -0.46 2157 |   -9.43 2452 |  Gardner-Webb
1757  Josh Ahayere              =  -0.19      277  |   +0.75  901 |   -0.95 2661 |   -4.57 2022 |  Colgate
1758  Jaxson Terry              =  -0.19      111  |   +0.68  978 |   -0.88 2577 |   -1.19 1668 |  Boston U.
1759  Stephen Williams          =  -0.19      251  |   +0.84  829 |   -1.03 2729 |   +1.16 1462 |  South Alabama
1760  Leroy Kelly IV            =  -0.19      273  |   -1.27 2837 |   +1.08  548 |   -2.80 1850 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Ryan Kalambay             =  -0.20      124  |   -1.17 2772 |   +0.98  611 |   +2.25 1372 |  St. Bonaventure
1762  Jaylen Colon              =  -0.20      325  |   +0.31 1354 |   -0.50 2199 |   -0.47 1610 |  App State
1763  Anquan Boldin Jr.         =  -0.20      206  |   +0.21 1466 |   -0.40 2094 |   -8.72 2384 |  Stonehill
1764  Nehemiah Lawrence         =  -0.20      106  |   -0.91 2558 |   +0.71  835 |  -12.78 2717 |  Hampton
1765  Terrell Wright            =  -0.20      155  |   -0.51 2216 |   +0.31 1271 |   -4.69 2034 |  UTRGV
1766  Sheridan Sharp            =  -0.20      272  |   -0.89 2539 |   +0.69  862 |  -10.16 2523 |  Nicholls
1767  DeShawn Gory              =  -0.20      324  |   +0.29 1366 |   -0.49 2189 |  +13.15  493 |  Oregon St.
1768  Osmar Garcia-Araujo       =  -0.20      115  |   -0.31 1996 |   +0.11 1523 |   -3.38 1903 |  Liberty
1769  Malik Ferguson            =  -0.20      169  |   -0.56 2271 |   +0.36 1211 |  -19.81 3034 |  Southern U.
1770  Ruey Ruey                 =  -0.21      251  |   -0.30 1991 |   +0.10 1532 |   -2.52 1827 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Todd Jones Jr.            =  -0.21       87  |   +0.08 1598 |   -0.28 1971 |   -6.84 2220 |  Louisiana
1772  Drew Steffe               =  -0.21      262  |   -0.28 1969 |   +0.07 1559 |   -4.02 1962 |  Buffalo
1773  Marcus Overstreet         =  -0.21       82  |   -0.10 1785 |   -0.11 1765 |   -7.21 2251 |  Southern Miss.
1774  Colt Langdon              =  -0.21      106  |   +0.07 1603 |   -0.28 1969 |   +1.89 1406 |  Marshall
1775  Trevor Manhertz           =  -0.21      129  |   +0.63 1031 |   -0.84 2530 |  +11.52  597 |  Indiana
1776  Josh Harris               =  -0.21      276  |   +0.68  980 |   -0.89 2598 |   +1.11 1464 |  Fla. Atlantic
1777  Stevie Elam               =  -0.21      215  |   +0.36 1298 |   -0.57 2282 |   +1.46 1433 |  Miami (OH)
1778  Joe Sayler                =  -0.22      299  |   +0.67  990 |   -0.88 2587 |   +3.52 1251 |  South Dakota St.
1779  Rashaad Williams          =  -0.22      221  |   +0.19 1487 |   -0.41 2095 |   -0.53 1617 |  Ga. Southern
1780  Owen Kelly                =  -0.22      290  |   -0.32 2001 |   +0.10 1538 |   -2.63 1836 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Julian Adigun             =  -0.22       92  |   -0.20 1886 |   -0.02 1664 |  -10.48 2551 |  Harvard
1782  Colton Watson             =  -0.22       91  |   -0.34 2024 |   +0.12 1511 |   -3.51 1914 |  Lehigh
1783  Eli Wilborn               =  -0.22      182  |   -1.61 3023 |   +1.39  354 |   -4.64 2031 |  Merrimack
1784  KJ Martin Jr.             =  -0.23      197  |   +0.64 1014 |   -0.87 2568 |   +2.83 1321 |  San Jose St.
1785  Ndewedo Newbury           =  -0.23      164  |   -0.97 2613 |   +0.74  799 |   +4.11 1195 |  San Francisco
1786  Victor Yimga Moukouri     =  -0.23      138  |   +0.15 1523 |   -0.38 2080 |   -4.58 2023 |  Abilene Christian
1787  Jah Hatchett              =  -0.23      283  |   -0.50 2203 |   +0.27 1341 |   -0.28 1592 |  Fairfield
1788  Tony Duckett              =  -0.23      234  |   -0.05 1724 |   -0.18 1851 |   -4.13 1971 |  UC Riverside
1789  Nick Jefferson            =  -0.23      268  |   +0.32 1341 |   -0.56 2257 |   -6.76 2209 |  Hofstra
1790  Ja'Corey Lipkins          =  -0.23      225  |   -0.14 1816 |   -0.10 1749 |   -5.41 2107 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Ogbe Uagboe               =  -0.24      151  |   -0.27 1958 |   +0.04 1600 |   -5.23 2091 |  Cleveland St.
1792  Trashaun Combs-Pierce     =  -0.24       87  |   -0.45 2154 |   +0.22 1393 |   -6.42 2189 |  Louisiana Tech
1793  Jack Karasinski           =  -0.24      230  |   +0.32 1347 |   -0.55 2250 |   -4.04 1965 |  Northwestern
1794  Ryan Lafferty             =  -0.24      153  |   -0.45 2148 |   +0.21 1404 |   -3.55 1920 |  Idaho
1795  Erwann Bussing            =  -0.24      157  |   -0.62 2317 |   +0.38 1180 |   -5.36 2101 |  UAlbany
1796  Jack Daugherty            =  -0.24       84  |   -0.20 1891 |   -0.04 1678 |   -2.06 1772 |  NIU
1797  Matt Bewley               =  -0.24      104  |   -0.54 2256 |   +0.30 1278 |  -10.80 2575 |  LIU
1798  Hayden Johns              =  -0.24      190  |   -0.52 2224 |   +0.28 1323 |   -5.85 2147 |  Vermont
1799  Alier Maluk               =  -0.24      174  |   +0.37 1289 |   -0.62 2322 |   +5.22 1085 |  McNeese
1800  Dace Pleasant             =  -0.25      152  |   -1.43 2920 |   +1.18  466 |  -10.49 2554 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  MJ Thomas                 =  -0.25      153  |   -0.01 1686 |   -0.24 1922 |   -2.23 1791 |  UNLV
1802  Josiah Johnson            =  -0.25      192  |   -0.70 2388 |   +0.45 1102 |   +1.24 1455 |  UC Irvine
1803  Anthony Gause             =  -0.25       88  |   -0.14 1828 |   -0.11 1766 |  -23.28 3118 |  Prairie View
1804  Joshua Skinner            =  -0.25      174  |   -1.42 2917 |   +1.17  477 |   -9.65 2471 |  LIU
1805  Dean Shepherd             =  -0.25      134  |   -0.13 1809 |   -0.12 1784 |   +0.61 1505 |  Delaware St.
1806  Markus Maxwell-Grimes     =  -0.25      117  |   +0.41 1251 |   -0.66 2363 |  -10.68 2566 |  Mercyhurst
1807  Tey Barbour               =  -0.26      265  |   +0.15 1522 |   -0.41 2097 |   -7.75 2305 |  Harvard
1808  Luka Skoric               =  -0.26      142  |   -0.95 2598 |   +0.70  852 |   +6.50  963 |  San Diego St.
1809  Carmelo Adkins            =  -0.26      301  |   -0.16 1845 |   -0.10 1752 |   +1.86 1408 |  Rice
1810  Easton Reagan             =  -0.26      209  |   -1.24 2806 |   +0.98  608 |   -3.25 1892 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Aaron Gutman              =  -0.26      242  |   -0.49 2196 |   +0.23 1374 |   -1.30 1689 |  Evansville
1812  Louis Hutchinson          =  -0.26      139  |   -0.45 2152 |   +0.19 1427 |  -13.52 2765 |  West Ga.
1813  Aaron Womack III          =  -0.26      215  |   +0.25 1422 |   -0.51 2203 |  -12.08 2665 |  Milwaukee
1814  Declan Wucherpfennig      =  -0.27      255  |   -1.66 3041 |   +1.39  352 |   +2.30 1367 |  Fairfield
1815  Almar Atlason             =  -0.27      221  |   +0.59 1069 |   -0.86 2543 |   +1.77 1416 |  Miami (OH)
1816  Jack Browder              =  -0.27      121  |   +0.59 1071 |   -0.86 2542 |   -0.77 1633 |  Campbell
1817  Patrick Tivnan Jr.        =  -0.27      136  |   +0.17 1504 |   -0.44 2125 |   +0.64 1502 |  Dartmouth
1818  Yoav Vitlem               =  -0.27      283  |   -1.25 2822 |   +0.98  606 |   +2.25 1371 |  San Francisco
1819  Cameron Ward              =  -0.27      206  |   +0.28 1384 |   -0.54 2243 |   +8.69  802 |  Michigan St.
1820  Colin Hardrick            =  -0.27      189  |   +0.58 1076 |   -0.85 2540 |   -0.39 1599 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Lionel Larvadain          =  -0.28      120  |   -0.98 2622 |   +0.70  844 |  -20.08 3047 |  Southern U.
1822  Chase Cormier             =  -0.28      221  |   -0.67 2357 |   +0.39 1174 |   -5.98 2157 |  The Citadel
1823  Caleb Jones               =  -0.28      321  |   +2.03  211 |   -2.31 3198 |   -8.42 2353 |  Queens (NC)
1824  Luka Toews                =  -0.28      204  |   -0.74 2408 |   +0.45 1105 |   +4.45 1156 |  Furman
1825  Aaron Clark               =  -0.28      259  |   +0.65 1006 |   -0.94 2650 |   -5.17 2085 |  Little Rock
1826  Brandon Ivery             =  -0.28       95  |   -0.86 2511 |   +0.58  973 |   -0.35 1596 |  N.C. A&T
1827  Daniel Rouzan             =  -0.29      137  |   +0.64 1025 |   -0.92 2637 |  -14.14 2804 |  Bethune-Cookman
1828  Luke Susko                =  -0.29      189  |   +0.24 1436 |   -0.52 2223 |   +3.20 1280 |  Southern Ill.
1829  Amar Hot                  =  -0.29      102  |   +0.52 1134 |   -0.81 2507 |  -11.47 2624 |  East Texas A&M
1830  Julius Halaifonua         =  -0.29      237  |   +0.29 1374 |   -0.57 2281 |   +8.28  835 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Aiden Derkack             =  -0.29      327  |   -0.39 2084 |   +0.11 1525 |   +3.13 1290 |  Dayton
1832  Tiernan Stynes            =  -0.29      245  |   +1.02  669 |   -1.31 2890 |   -0.91 1643 |  Cal St. Fullerton
1833  Jaiden Martin             =  -0.29      195  |   +0.48 1175 |   -0.77 2478 |   +0.45 1528 |  Eastern Mich.
1834  Collin O'Connor           =  -0.29      123  |   +0.06 1615 |   -0.35 2043 |   +1.70 1424 |  Stony Brook
1835  Pape N'Diaye              =  -0.29      122  |   -1.02 2654 |   +0.73  813 |   -4.61 2025 |  Kansas St.
1836  Amir Lindsey              =  -0.29      283  |   -0.18 1874 |   -0.11 1768 |   +4.92 1120 |  Fordham
1837  Jacoby Hill               =  -0.29      247  |   -0.71 2394 |   +0.42 1137 |   +3.72 1226 |  Kennesaw St.
1838  TJ Coulter                =  -0.29      145  |   +0.18 1498 |   -0.47 2168 |   +5.58 1050 |  Nevada
1839  Noah Otshudi              =  -0.29      339  |   -0.74 2414 |   +0.45 1109 |   +2.47 1347 |  Marshall
1840  Josh Ward                 =  -0.30      308  |   +0.31 1350 |   -0.61 2311 |   -1.48 1712 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Musa Sagnia               =  -0.30      123  |   -0.52 2229 |   +0.22 1390 |   +6.53  959 |  Virginia Tech
1842  Emanuel Richards          =  -0.30      238  |   -0.43 2119 |   +0.13 1499 |   +1.18 1459 |  Eastern Mich.
1843  Elijah Garner             =  -0.30      200  |   +0.44 1217 |   -0.74 2444 |   -9.37 2446 |  Idaho St.
1844  Trevor Polite             =  -0.30      146  |   +1.56  369 |   -1.86 3128 |   -2.20 1788 |  NIU
1845  David Thomas              =  -0.30      339  |   +0.61 1048 |   -0.91 2625 |   +2.13 1381 |  Georgia St.
1846  Tayeshaun Smith           =  -0.30      142  |   -0.51 2217 |   +0.21 1408 |   -8.88 2398 |  Western Caro.
1847  Terron Garrett            =  -0.30      226  |   +0.38 1280 |   -0.69 2384 |   +2.73 1326 |  Valparaiso
1848  Rodrigo Farias            =  -0.31      127  |   -0.37 2062 |   +0.06 1569 |   -6.94 2232 |  West Florida
1849  Ryan Sabol                =  -0.31       89  |   -0.11 1792 |   -0.20 1881 |   +8.52  815 |  Providence
1850  Felipe Patino             =  -0.31      194  |   -0.89 2541 |   +0.58  965 |   -8.19 2338 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Myles Blackley            =  -0.31      235  |   -0.67 2362 |   +0.36 1205 |   -4.62 2027 |  New Hampshire
1852  Janis Jünemann            =  -0.31       82  |   +0.35 1319 |   -0.66 2360 |   +1.74 1419 |  Western Mich.
1853  Mikhail Dulkay            =  -0.31      158  |   -0.94 2584 |   +0.63  927 |   -8.01 2324 |  Louisiana
1854  AJ Casey                  =  -0.31      106  |   -0.17 1859 |   -0.14 1801 |   +0.86 1481 |  Evansville
1855  Mathieu Grujicic          =  -0.32      282  |   -0.43 2124 |   +0.11 1516 |   -5.71 2130 |  Radford
1856  Chancellor Perkins        =  -0.32      102  |   -0.28 1964 |   -0.04 1686 |   -7.47 2276 |  Grambling
1857  Ricky Liburd              =  -0.32      224  |   -0.12 1801 |   -0.20 1875 |   +2.96 1308 |  Michigan
1858  Ty Robinson               =  -0.33      210  |   -0.27 1956 |   -0.06 1705 |   -8.99 2412 |  Central Ark.
1859  JaVar Daniel              =  -0.33       89  |   -0.48 2185 |   +0.15 1474 |   -3.59 1926 |  Tarleton St.
1860  Drew Fuquay               =  -0.33      150  |   -1.13 2744 |   +0.80  751 |   -7.61 2293 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Zach Howell               =  -0.33      255  |   +0.71  952 |   -1.04 2733 |   +1.49 1431 |  Bowling Green
1862  Justin Houser             =  -0.33      191  |   -0.59 2294 |   +0.26 1350 |   -3.89 1953 |  FGCU
1863  Quante Berry              =  -0.33      279  |   +0.53 1117 |   -0.87 2564 |   +4.77 1133 |  Lamar University
1864  Dayan Nessah              =  -0.33      221  |   -0.35 2030 |   +0.01 1621 |   +2.81 1322 |  Loyola Chicago
1865  Latief Lorenzano-White    =  -0.34      258  |   -0.22 1907 |   -0.12 1777 |   -1.83 1747 |  Drexel
1866  BB.WASHINGTON             =  -0.34      148  |   +0.17 1506 |   -0.50 2201 |   -1.14 1662 |  FGCU
1867  Alexander Leeth           =  -0.34      140  |   -0.88 2531 |   +0.55 1002 |   -1.38 1702 |  Rice
1868  Shareef Jackson           =  -0.34      254  |   -0.58 2283 |   +0.23 1373 |   -3.08 1879 |  Lafayette
1869  Robbie Long III           =  -0.35      159  |   -0.55 2261 |   +0.20 1412 |   -7.53 2282 |  Loyola Maryland
1870  Joe Hurlburt              =  -0.35      247  |   +0.54 1105 |   -0.89 2595 |   -5.76 2136 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Trent Sisley              =  -0.35      100  |   +0.30 1355 |   -0.65 2351 |  +11.22  616 |  Indiana
1872  Zaxton King               =  -0.35      141  |   -1.61 3017 |   +1.26  422 |   +1.70 1425 |  Illinois St.
1873  Matai Baptiste            =  -0.35      182  |   +0.35 1317 |   -0.70 2394 |   -1.02 1654 |  Boston U.
1874  BJ Ward                   =  -0.35      303  |   +0.35 1323 |   -0.70 2392 |   -1.56 1721 |  ETSU
1875  Alessandro Perotti        =  -0.35      152  |   -0.99 2635 |   +0.64  910 |   -4.18 1980 |  USC Upstate
1876  Krystian Lewis            =  -0.35      385  |   +0.27 1391 |   -0.62 2329 |   +0.45 1527 |  Tulane
1877  Jovan Jester Jr.          =  -0.35      220  |   -0.18 1871 |   -0.17 1841 |   +0.50 1521 |  UC Irvine
1878  Jared Taylor              =  -0.35      161  |   -1.44 2932 |   +1.09  536 |  -10.27 2534 |  Nicholls
1879  Angelo Ciaravino          =  -0.35      314  |   -0.16 1850 |   -0.19 1866 |   -2.81 1853 |  Northwestern
1880  Angelo Brizzi             =  -0.35       95  |   +0.03 1652 |   -0.38 2081 |   +2.95 1310 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Andrew Urosevic           =  -0.35       91  |   -0.33 2020 |   -0.02 1658 |   -4.92 2059 |  Lehigh
1882  Luca Ace-Nasteski         =  -0.35      142  |   -1.12 2739 |   +0.76  784 |   -8.81 2393 |  Harvard
1883  Tate McCubbin             =  -0.36      178  |   +1.34  482 |   -1.70 3081 |   -6.08 2162 |  UNI
1884  Juan Cranford, Jr.        =  -0.36      152  |   +0.30 1357 |   -0.66 2362 |   -1.24 1675 |  Bowling Green
1885  Axton Perry               =  -0.36      148  |   +0.74  910 |   -1.11 2777 |  -11.05 2604 |  Southeast Mo. St.
1886  Noah Treadwell            =  -0.37      218  |   -0.74 2411 |   +0.37 1194 |   -5.14 2080 |  South Carolina St.
1887  Adante’ Holiman           =  -0.37      243  |   +1.05  655 |   -1.42 2954 |   +2.90 1314 |  Old Dominion
1888  Sammie Yeanay             =  -0.37      223  |   -0.55 2260 |   +0.18 1440 |   +6.20  992 |  California
1889  Jackson Holcombe          =  -0.37      283  |   -0.53 2236 |   +0.16 1464 |   +0.44 1531 |  Utah
1890  AJ Rodriguez              =  -0.37      151  |   -0.80 2470 |   +0.43 1129 |  -20.85 3061 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Binael Basil              =  -0.37      147  |   -0.97 2607 |   +0.59  956 |   -8.69 2382 |  A&M-Corpus Christi
1892  Aidan Able                =  -0.38      314  |   -1.04 2674 |   +0.67  881 |   -8.17 2335 |  UMBC
1893  Leif Moeller              =  -0.38      225  |   -0.34 2026 |   -0.04 1675 |   +3.21 1279 |  UTEP
1894  Cameron Grant             =  -0.38      275  |   +0.72  942 |   -1.09 2767 |   -7.43 2271 |  UNC Greensboro
1895  Curtis Stinson Jr.        =  -0.38      235  |   -1.29 2843 |   +0.91  656 |   -7.83 2309 |  Cleveland St.
1896  Rashund Washington Jr     =  -0.38      250  |   -0.19 1879 |   -0.19 1861 |   +3.03 1302 |  UIC
1897  Quincy Wadley             =  -0.38      107  |   +0.84  831 |   -1.21 2832 |   +3.51 1253 |  Oklahoma
1898  Amire Robinson            =  -0.38       93  |   -0.03 1699 |   -0.35 2046 |   -7.21 2252 |  Oral Roberts
1899  Darius Washington III     =  -0.38      247  |   -0.77 2445 |   +0.39 1177 |   -6.00 2159 |  Coastal Carolina
1900  CJ Happy                  =  -0.38      122  |   -0.59 2289 |   +0.20 1411 |   -1.70 1735 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Deshaun Jackson Jr.       =  -0.38      260  |   -0.94 2587 |   +0.56  992 |   -4.31 2000 |  South Carolina St.
1902  Romari Robinson           =  -0.38      102  |   +0.09 1582 |   -0.48 2174 |   -9.77 2485 |  Sacramento St.
1903  Troy Henderson            =  -0.38      111  |   +0.08 1595 |   -0.47 2163 |   +2.49 1344 |  Tennessee
1904  Kelvin Amoako             =  -0.39      221  |   -0.50 2210 |   +0.12 1508 |   -4.26 1992 |  Youngstown St.
1905  Lucas Lueth               =  -0.39      306  |   +0.25 1413 |   -0.64 2341 |   -0.45 1606 |  Penn
1906  Trey Lewis                =  -0.39      236  |   +0.44 1219 |   -0.83 2523 |   -7.76 2306 |  Ball St.
1907  Cameron Williams          =  -0.39      141  |   +0.51 1146 |   -0.90 2606 |   -2.99 1866 |  Kent St.
1908  Erik Taylor               =  -0.39      223  |   +0.06 1616 |   -0.45 2145 |   -5.91 2149 |  Presbyterian
1909  EJ King                   =  -0.39       82  |   +0.60 1059 |   -0.99 2695 |  -10.43 2547 |  North Ala.
1910  James Brown               =  -0.39      288  |   -0.44 2138 |   +0.05 1579 |   -1.38 1701 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Edwin Daniel              =  -0.39       96  |   -1.31 2863 |   +0.92  647 |   +0.81 1486 |  SFA
1912  Jaden Jackson             =  -0.39      388  |   +0.59 1073 |   -0.98 2684 |   +1.66 1427 |  Georgia St.
1913  Keshawn Fisher            =  -0.39      304  |   +1.64  342 |   -2.03 3159 |   -6.91 2229 |  Winthrop
1914  Mason Blazer              =  -0.40      180  |   +0.40 1259 |   -0.80 2500 |   -1.21 1670 |  FIU
1915  Truman Claytor IV         =  -0.40      415  |   -1.30 2858 |   +0.91  657 |   -2.07 1773 |  Ga. Southern
1916  Turk Brown                =  -0.40      248  |   +0.93  758 |   -1.33 2898 |   -3.00 1869 |  FGCU
1917  Grant Best                =  -0.40      315  |   -0.53 2238 |   +0.13 1490 |   -2.59 1834 |  Air Force
1918  Landon Williams           =  -0.40      196  |   +0.46 1205 |   -0.86 2549 |   -4.34 2002 |  Dartmouth
1919  Dezdrick Lindsay          =  -0.40      156  |   +0.20 1474 |   -0.60 2304 |   -5.54 2113 |  Kansas St.
1920  Tylon Chatman             =  -0.40      210  |   -1.08 2708 |   +0.67  872 |   -4.74 2041 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Christian Doerr           =  -0.40      193  |   -0.35 2043 |   -0.05 1691 |   +3.55 1248 |  Towson
1922  Jackson Crawford          =  -0.40      277  |   -0.03 1705 |   -0.37 2067 |   -1.95 1760 |  Charleston So.
1923  Tim Hall Jr.              =  -0.40      114  |   -0.98 2620 |   +0.58  976 |   -9.43 2451 |  West Florida
1924  Kosy Akametu              =  -0.41      111  |   -0.61 2308 |   +0.20 1419 |   -6.12 2169 |  Iona
1925  Greg Jones                =  -0.41      239  |   +0.29 1370 |   -0.70 2396 |   -2.75 1845 |  American
1926  Elliot Tulip              =  -0.41      108  |   -0.00 1677 |   -0.41 2099 |   -3.07 1877 |  Southern Miss.
1927  Cheick Sylla              =  -0.41      108  |   -0.32 2011 |   -0.09 1739 |   -3.34 1899 |  Massachusetts
1928  Samuel Mbingazo           =  -0.42      124  |   -0.01 1684 |   -0.41 2096 |  -12.90 2727 |  Jacksonville
1929  Maurice Vassel            =  -0.42      130  |   -1.01 2644 |   +0.59  960 |  -13.92 2792 |  N.C. Central
1930  Parker Seithel            =  -0.42      117  |   -0.44 2131 |   +0.02 1616 |   -7.54 2285 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Logan Woods               =  -0.42      344  |   +0.66  993 |   -1.08 2759 |   -4.16 1976 |  Niagara
1932  Lenni Kunzewitsch         =  -0.42      182  |   +1.41  439 |   -1.83 3117 |   +0.82 1485 |  South Alabama
1933  JaVaughn Hannah           =  -0.42      274  |   +0.61 1050 |   -1.03 2727 |   +2.42 1353 |  San Jose St.
1934  Gus Yalden                =  -0.42      128  |   +0.16 1519 |   -0.58 2284 |   -2.20 1786 |  Vermont
1935  Oliver Spence             =  -0.42      110  |   +0.15 1529 |   -0.57 2275 |   -8.93 2405 |  Morgan St.
1936  Quinn Gibson              =  -0.43      207  |   +0.83  844 |   -1.25 2856 |   +0.35 1544 |  Cornell
1937  Jackson Kiss              =  -0.43      187  |   -0.91 2556 |   +0.48 1065 |   -2.32 1802 |  UNLV
1938  Max Alexander             =  -0.43      242  |   +1.03  668 |   -1.46 2974 |   +0.79 1488 |  Houston Christian
1939  Liutauras Lelevicius      =  -0.43      281  |   -0.15 1836 |   -0.28 1962 |   +0.76 1492 |  Clemson
1940  Bishop Boswell            =  -0.43      218  |   -0.59 2296 |   +0.16 1459 |   -0.71 1626 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Derek Goodman             =  -0.43      270  |   +0.58 1078 |   -1.01 2711 |   -9.37 2444 |  Mercer
1942  Simeon Wilcher            =  -0.43      176  |   -0.40 2095 |   -0.03 1668 |   +6.36  973 |  Seton Hall
1943  Jaden Alexander           =  -0.43      295  |   +0.18 1497 |   -0.61 2317 |   +1.06 1468 |  CSU Bakersfield
1944  Vernon Collins Jr.        =  -0.43      117  |   -1.05 2687 |   +0.62  933 |   -9.90 2506 |  UNC Greensboro
1945  Ethan Kizer               =  -0.43      105  |   -0.09 1770 |   -0.35 2028 |   -2.42 1817 |  South Dakota
1946  Isak Homelius             =  -0.44      186  |   +0.68  981 |   -1.11 2782 |  -10.15 2522 |  Eastern Wash.
1947  Samson Reilly             =  -0.44      232  |   +1.80  282 |   -2.24 3187 |   -4.02 1963 |  Sacred Heart
1948  Kordrick Turner           =  -0.44      177  |   -0.69 2373 |   +0.24 1362 |   -8.57 2372 |  Northwestern St.
1949  Cam'Ron Fletcher          =  -0.44      198  |   -0.96 2602 |   +0.52 1033 |  +11.13  619 |  High Point
1950  Christian Green           =  -0.45      184  |   -0.52 2231 |   +0.08 1556 |   -0.53 1618 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Ethan Potter              =  -0.45      251  |   -0.21 1893 |   -0.24 1924 |   -9.97 2510 |  Utah Tech
1952  Alex Harper               =  -0.45      158  |   +0.11 1571 |   -0.56 2258 |   -2.85 1854 |  Charleston So.
1953  Jacob Beccles             =  -0.45      210  |   -0.55 2263 |   +0.10 1526 |   +2.11 1383 |  Cornell
1954  Karon Boyd                =  -0.45      305  |   -0.33 2019 |   -0.12 1776 |   -7.15 2247 |  Mercer
1955  Amar Amkou                =  -0.45      174  |   -1.09 2719 |   +0.63  920 |   -2.50 1824 |  North Texas
1956  Felipe Minzer             =  -0.46      260  |   -1.04 2672 |   +0.58  963 |   -6.47 2192 |  Austin Peay
1957  Ousmane Ndour             =  -0.46      184  |   -0.30 1989 |   -0.15 1819 |   -1.76 1740 |  North Texas
1958  Tucker Anderson           =  -0.46      133  |   -0.44 2140 |   -0.02 1651 |   -9.70 2477 |  Central Ark.
1959  Drew Harris               =  -0.46      236  |   -0.75 2420 |   +0.29 1309 |   -2.39 1814 |  Howard
1960  Michael Eley              =  -0.46      221  |   -1.05 2684 |   +0.59  961 |  -18.15 2980 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Amari McCottry            =  -0.46      270  |   -1.26 2828 |   +0.80  750 |   +3.69 1230 |  Saint Louis
1962  Cade Kelderman            =  -0.46      390  |   +0.35 1313 |   -0.81 2511 |   -3.05 1875 |  South Dakota
1963  Isaiah Walter             =  -0.46      313  |   +0.22 1449 |   -0.68 2378 |   -2.10 1775 |  UMass Lowell
1964  Alex Charlotin            =  -0.46       88  |   -0.67 2360 |   +0.20 1410 |   -5.04 2070 |  Marshall
1965  Daemon Ely                =  -0.46      121  |   -0.56 2270 |   +0.10 1535 |   -4.93 2062 |  North Dakota
1966  Ross Candelino            =  -0.47      331  |   +0.78  883 |   -1.24 2852 |   +0.41 1535 |  Fresno St.
1967  Ante Beljan               =  -0.47      142  |   +0.42 1230 |   -0.89 2600 |   -6.36 2180 |  UNC Greensboro
1968  Jake West                 =  -0.47      372  |   +0.63 1029 |   -1.10 2773 |   -3.66 1935 |  Northwestern
1969  Desmond Bellot Jr         =  -0.47       88  |   -1.27 2838 |   +0.80  749 |   -0.77 1632 |  Fordham
1970  Kaden Cooper              =  -0.48      187  |   -0.35 2042 |   -0.12 1781 |   -0.00 1572 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Samuel Dada               =  -0.48      156  |   +0.54 1112 |   -1.02 2718 |   -9.00 2413 |  Western Caro.
1972  Jordan Stiemke            =  -0.48      341  |   +0.06 1611 |   -0.54 2240 |   -4.66 2032 |  Jacksonville St.
1973  Aleksander Pachucki       =  -0.48      397  |   +0.01 1672 |   -0.49 2184 |  -10.78 2573 |  Bucknell
1974  Kyrone Alexander          =  -0.48      351  |   -0.60 2305 |   +0.12 1501 |   -0.75 1630 |  Boston U.
1975  Jordan Clark              =  -0.48      222  |   -1.07 2700 |   +0.59  962 |  -11.00 2599 |  Montana
1976  Deng Deng                 =  -0.48      104  |   -0.77 2442 |   +0.28 1314 |   -4.21 1984 |  Utah Valley
1977  Colin Smith               =  -0.49      165  |   -1.28 2840 |   +0.79  756 |   -5.34 2098 |  Northwestern
1978  Michael Montano           =  -0.49      112  |   -0.16 1844 |   -0.33 2015 |  -11.93 2656 |  Southern Miss.
1979  Samuel Hincapie           =  -0.49      289  |   -0.40 2089 |   -0.09 1736 |   -3.00 1868 |  North Dakota
1980  Shey Eberwein             =  -0.49      193  |   -0.15 1838 |   -0.33 2018 |   -7.51 2280 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Jahvin Carter             =  -0.49      284  |   -0.02 1694 |   -0.47 2169 |   -2.51 1825 |  Middle Tenn.
1982  Will Feagles              =  -0.49      132  |   +0.53 1124 |   -1.02 2719 |   -3.43 1905 |  William & Mary
1983  Adrame Diongue            =  -0.49      128  |   -0.92 2569 |   +0.43 1128 |   -8.74 2387 |  New Mexico St.
1984  Gasper Skorjanc           =  -0.49      247  |   -1.56 2996 |   +1.07  554 |   -8.89 2400 |  East Texas A&M
1985  Cbo Newton                =  -0.49      104  |   -0.38 2073 |   -0.11 1767 |   -7.26 2255 |  Tennessee Tech
1986  Taj Walters               =  -0.49      167  |   +0.79  865 |   -1.29 2876 |   -7.85 2310 |  Little Rock
1987  Sir Mohammed              =  -0.49       90  |   -0.67 2358 |   +0.17 1446 |   -6.68 2203 |  Penn
1988  Anthony Smith lll         =  -0.50      283  |   +1.93  227 |   -2.43 3215 |   -7.48 2277 |  Winthrop
1989  Darius Carr               =  -0.50      102  |   -0.64 2334 |   +0.14 1481 |   -7.40 2269 |  UTRGV
1990  Cutter Sisk               =  -0.50      158  |   +0.60 1057 |   -1.10 2771 |   -7.58 2289 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Jerimiyah Smith           =  -0.50      120  |   -0.45 2145 |   -0.05 1699 |   -5.69 2128 |  UT Arlington
1992  Julius Clark              =  -0.50      113  |   -1.00 2638 |   +0.50 1051 |  -10.68 2567 |  North Ala.
1993  Preston Vandermyde        =  -0.50      134  |   +0.04 1640 |   -0.54 2242 |  -13.28 2753 |  Utah Tech
1994  Heri Bukinga              =  -0.50       86  |   -0.99 2634 |   +0.49 1059 |  -13.89 2787 |  Omaha
1995  Lucas Hobin               =  -0.50      307  |   +0.53 1130 |   -1.03 2725 |   -2.43 1819 |  Air Force
1996  Souleymane Sylla          =  -0.50       87  |   -0.75 2423 |   +0.25 1360 |  -23.51 3123 |  UMES
1997  DJ Hubbard                =  -0.51      280  |   -1.06 2697 |   +0.56  996 |   -2.17 1784 |  Charleston So.
1998  Makhai Valentine          =  -0.51      248  |   -0.36 2051 |   -0.15 1813 |   +8.55  813 |  George Mason
1999  Emondrek Erkins-Ford      =  -0.51      169  |   -0.35 2033 |   -0.16 1830 |   -3.13 1882 |  Western Ky.
2000  Bo Aldridge               =  -0.51      232  |   +0.14 1541 |   -0.65 2348 |   -9.70 2476 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Isaiah Langham            =  -0.51      200  |   +0.07 1608 |   -0.58 2290 |   -3.59 1925 |  Brown
2002  Chad Moodie               =  -0.51      231  |   +0.01 1673 |   -0.52 2218 |   -2.08 1774 |  App State
2003  Louis Bond                =  -0.52      398  |   +1.05  651 |   -1.57 3034 |   -2.96 1863 |  Northeastern
2004  Eze Wali                  =  -0.52      212  |   +0.17 1503 |   -0.69 2385 |   -6.10 2166 |  West Florida
2005  Trey Miller               =  -0.52      175  |   -1.01 2645 |   +0.49 1062 |  -17.78 2971 |  Alabama St.
2006  Abdoulaye Fall            =  -0.52      186  |   -1.53 2975 |   +1.00  590 |   -7.30 2259 |  UAlbany
2007  Isaiah Wilks              =  -0.52      126  |   -1.31 2861 |   +0.78  763 |   -9.43 2453 |  Louisiana
2008  Darnez Slater             =  -0.53      130  |   -0.95 2591 |   +0.42 1133 |   -8.33 2347 |  Montana St.
2009  Connor Dow                =  -0.53      152  |   +0.04 1642 |   -0.57 2267 |   -4.54 2017 |  Oral Roberts
2010  Cameron Hiatt             =  -0.53      202  |   +0.44 1220 |   -0.97 2675 |   -4.70 2036 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Saxton Simley             =  -0.53      147  |   -0.36 2055 |   -0.17 1837 |   -0.51 1614 |  N.C. A&T
2012  Colby Duggan              =  -0.53      243  |   -0.84 2492 |   +0.31 1276 |   +6.25  987 |  Boston College
2013  Segun Ezekiel Obe         =  -0.54       98  |   +0.70  961 |   -1.24 2842 |  -20.02 3042 |  Rider
2014  Kareem Watson             =  -0.54      179  |   -0.67 2364 |   +0.13 1488 |  -21.22 3068 |  Wagner
2015  Alexander Daushvili       =  -0.54      215  |   -0.85 2505 |   +0.31 1270 |   -1.56 1720 |  VMI
2016  Rickey Ballard            =  -0.54      279  |   +0.02 1666 |   -0.56 2256 |   -7.54 2283 |  Queens (NC)
2017  Gerlouis Tokody           =  -0.54       91  |   -0.73 2401 |   +0.19 1430 |  -21.56 3076 |  UMES
2018  Deke Thompson             =  -0.54      239  |   -0.36 2060 |   -0.18 1850 |  -10.35 2543 |  Omaha
2019  Carter Hopoi              =  -0.54      264  |   -0.63 2324 |   +0.09 1544 |   +2.72 1328 |  Valparaiso
2020  Sawyer Dotson             =  -0.54      144  |   -0.43 2129 |   -0.11 1764 |  -11.02 2601 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  TJ Johnson                =  -0.54      295  |   -0.22 1908 |   -0.32 2010 |   -0.97 1650 |  VMI
2022  Ryan Williams             =  -0.54      116  |   +0.41 1246 |   -0.95 2664 |   -8.19 2337 |  Northeastern
2023  Seth Joba                 =  -0.54      221  |   +0.86  815 |   -1.40 2946 |   -3.92 1955 |  Idaho
2024  Ethan Simmon              =  -0.54      158  |   -1.88 3116 |   +1.34  383 |   +4.06 1199 |  Stony Brook
2025  Dennis Johnson III        =  -0.54      263  |   +0.79  876 |   -1.33 2903 |   -3.87 1952 |  Portland St.
2026  Brian Amuneke             =  -0.54      295  |   +1.14  599 |   -1.69 3077 |   +0.57 1510 |  Fresno St.
2027  Keegan Harvey             =  -0.55      301  |   -1.38 2899 |   +0.84  719 |   -7.55 2286 |  Bryant
2028  McCaden Adams             =  -0.55      335  |   +0.25 1417 |   -0.80 2495 |   -6.93 2231 |  Long Beach St.
2029  Travis Perry              =  -0.55      120  |   -0.01 1687 |   -0.54 2237 |   +2.09 1385 |  Dayton
2030  Bryce Ford                =  -0.55      116  |   +0.66 1000 |   -1.21 2827 |   +6.48  965 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Justin Burns              =  -0.56      140  |   -0.24 1924 |   -0.32 2005 |   +1.29 1451 |  Drake
2032  Mier Panoam               =  -0.56      328  |   +0.69  964 |   -1.25 2855 |   -4.26 1994 |  UT Arlington
2033  Ayden Johnson             =  -0.56      325  |   -0.07 1738 |   -0.49 2192 |   -5.81 2142 |  Merrimack
2034  MJ Williams               =  -0.56      303  |   +0.89  786 |   -1.45 2971 |   -2.90 1859 |  Longwood
2035  Jyi Dawkins               =  -0.56      122  |   -0.20 1887 |   -0.36 2055 |   -7.94 2320 |  Wofford
2036  Gabriel Ferreira          =  -0.56      146  |   -1.39 2902 |   +0.82  728 |  -10.20 2526 |  Radford
2037  CJ Geathers               =  -0.56      147  |   +2.06  196 |   -2.62 3222 |   +1.43 1437 |  Arkansas St.
2038  Amir Danforth             =  -0.56       90  |   +0.96  720 |   -1.52 3010 |   -9.72 2480 |  North Dakota St.
2039  Zion Stanford             =  -0.57      267  |   -0.52 2222 |   -0.05 1695 |   +2.40 1355 |  Towson
2040  Spence Wewe               =  -0.57      138  |   -0.24 1931 |   -0.33 2013 |  -10.27 2535 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Takai Simpkins            =  -0.57      266  |   +0.81  855 |   -1.38 2936 |   -8.57 2373 |  Lipscomb
2042  Ronald Jessamy            =  -0.57      135  |   -0.39 2082 |   -0.18 1853 |   +9.15  761 |  Texas St.
2043  Ryder Bradley             =  -0.57      297  |   +0.33 1336 |   -0.91 2619 |  -16.03 2891 |  Oakland
2044  Ilja Kurucs               =  -0.58       94  |   -0.01 1682 |   -0.57 2276 |   -3.08 1878 |  Georgia Tech
2045  Randall Pettus II         =  -0.58      274  |   -0.30 1988 |   -0.28 1961 |   -7.34 2264 |  Elon
2046  Jadin Collins-Roberts     =  -0.58      274  |   -1.38 2896 |   +0.80  752 |   -2.60 1835 |  Marist
2047  Regimantas Ciunys         =  -0.58      112  |   -1.52 2972 |   +0.94  637 |  -10.35 2542 |  UMBC
2048  Filip Brankovic           =  -0.58      111  |   -1.01 2650 |   +0.43 1125 |   +5.77 1032 |  High Point
2049  Mambourou Mara            =  -0.59      183  |   -0.04 1707 |   -0.55 2247 |   +0.68 1498 |  Houston Christian
2050  Evan Mahaffey             =  -0.59      202  |   -1.17 2768 |   +0.58  970 |   +3.14 1288 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  SIMMMARTEN.SAADI          =  -0.59      108  |   +0.27 1394 |   -0.86 2545 |  -12.96 2731 |  Central Ark.
2052  Malek Gomma               =  -0.59      140  |   -0.44 2144 |   -0.14 1804 |   -1.43 1706 |  Utah
2053  Eric Chatfield Jr         =  -0.59      178  |   +0.13 1551 |   -0.72 2418 |   -9.17 2424 |  Bryant
2054  Kole Hanson               =  -0.59      216  |   -0.95 2594 |   +0.36 1207 |   -9.43 2454 |  Holy Cross
2055  Yaniel Rivera             =  -0.59      239  |   -0.58 2285 |   -0.01 1645 |   -5.44 2108 |  Abilene Christian
2056  Dean Hogans               =  -0.59      138  |   -0.32 2009 |   -0.27 1953 |   -3.54 1917 |  American
2057  Marshal Destremau         =  -0.59       92  |   -1.07 2699 |   +0.47 1077 |  -15.50 2866 |  West Ga.
2058  Samuel Obenjo             =  -0.59      242  |   -0.80 2464 |   +0.20 1415 |  -11.24 2613 |  Robert Morris
2059  Justin Johnson            =  -0.60      270  |   -0.99 2632 |   +0.39 1170 |  -10.98 2596 |  LIU
2060  Hunter Carter             =  -0.60      116  |   -0.42 2115 |   -0.17 1849 |  -10.66 2564 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Holden Pierre-Louis       =  -0.60       83  |   -0.97 2612 |   +0.37 1195 |  -12.06 2664 |  Quinnipiac
2062  Cole McCormick            =  -0.60      181  |   +0.07 1606 |   -0.67 2373 |  -10.24 2532 |  Central Ark.
2063  Tate Laczkowski           =  -0.60      257  |   -0.90 2552 |   +0.30 1279 |   -4.53 2012 |  Army West Point
2064  EJ Ryans                  =  -0.60      286  |   +0.56 1094 |   -1.16 2800 |   +2.33 1362 |  South Dakota St.
2065  Bryce Cofield             =  -0.60      247  |   -1.04 2667 |   +0.43 1126 |   +0.37 1540 |  CSU Bakersfield
2066  Noah Mendy                =  -0.61      225  |   +0.02 1661 |   -0.63 2335 |   -0.99 1652 |  FIU
2067  Mike Evbagharu            =  -0.61      198  |   +1.03  665 |   -1.64 3059 |  -12.99 2733 |  North Ala.
2068  Akbar Waheed III          =  -0.61       86  |   -0.96 2603 |   +0.35 1220 |   -0.48 1611 |  St. Bonaventure
2069  Carl Daughtery Jr.        =  -0.61      208  |   -0.25 1935 |   -0.37 2065 |   -1.28 1682 |  Kansas City
2070  Jayson Peterson           =  -0.62      201  |   -1.08 2711 |   +0.46 1092 |   -7.14 2245 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Neil Summers              =  -0.62       85  |   +0.61 1045 |   -1.23 2839 |   +3.48 1259 |  Wyoming
2072  Gabe Cupps                =  -0.62      213  |   -0.10 1776 |   -0.52 2221 |   +2.20 1377 |  UIC
2073  Isaiah Sullivan           =  -0.62      259  |   -0.05 1723 |   -0.56 2263 |   -0.60 1620 |  Delaware St.
2074  Jaden Winston             =  -0.62      200  |   -0.40 2092 |   -0.22 1902 |   +3.56 1246 |  Pacific
2075  Owen Mackay               =  -0.62      258  |   -0.30 1986 |   -0.32 2009 |   -9.52 2460 |  Utah Tech
2076  Fynn Schott               =  -0.63       91  |   +0.75  906 |   -1.38 2932 |   -5.66 2125 |  Utah
2077  Anderson Diaz             =  -0.63      155  |   -0.46 2160 |   -0.17 1847 |   -1.73 1737 |  Alabama
2078  Jamar Livingston          =  -0.63      122  |   -1.52 2970 |   +0.89  676 |   -7.23 2254 |  Youngstown St.
2079  Melakih Cunningham        =  -0.63      199  |   +0.29 1367 |   -0.92 2640 |   -7.16 2248 |  Missouri St.
2080  Ben Brown                 =  -0.63      144  |   -0.98 2617 |   +0.34 1235 |   +0.55 1513 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Bryson Wheatfall          =  -0.64       94  |   -0.75 2430 |   +0.12 1510 |  -12.33 2684 |  A&M-Corpus Christi
2082  Armonii Benjamin          =  -0.64       87  |   -0.58 2288 |   -0.05 1698 |  -25.60 3159 |  Southern U.
2083  Elijah Perkins            =  -0.64      142  |   -0.98 2624 |   +0.35 1230 |   -6.73 2207 |  Saint Peter's
2084  Edouard Benoit            =  -0.64      216  |   +0.38 1286 |   -1.02 2717 |   -1.35 1695 |  Lehigh
2085  Christian Jones           =  -0.64      170  |   -1.12 2741 |   +0.48 1066 |   -7.53 2281 |  Long Beach St.
2086  Marcus Jackson            =  -0.64      122  |   -0.84 2495 |   +0.20 1414 |  -12.51 2700 |  Mercyhurst
2087  Clen David Jacob Moore    =  -0.64      177  |   +0.54 1104 |   -1.19 2812 |   -6.69 2204 |  Merrimack
2088  Isaiah Brown              =  -0.64      104  |   +0.23 1441 |   -0.87 2569 |  -12.23 2676 |  North Florida
2089  Tyler Kropp               =  -0.65      200  |   -1.46 2942 |   +0.81  741 |   -5.59 2117 |  Washington St.
2090  Quinn Costello            =  -0.65      248  |   +0.58 1079 |   -1.22 2838 |   +1.38 1446 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Vukasin Todorovic         =  -0.65       99  |   -1.13 2747 |   +0.48 1063 |   -6.44 2190 |  Niagara
2092  Josiah Dotzler            =  -0.65      311  |   -0.03 1702 |   -0.62 2328 |   -3.54 1918 |  South Dakota
2093  Liam Koelsch              =  -0.65      133  |   +0.27 1397 |   -0.92 2635 |   -5.82 2143 |  Northeastern
2094  Dylan Faulkner            =  -0.65      286  |   +0.78  878 |   -1.44 2967 |   +0.27 1551 |  Clemson
2095  Peter Kramer              =  -0.66      116  |   +0.42 1232 |   -1.08 2757 |   -3.20 1889 |  Lehigh
2096  Ryan Curry                =  -0.66      361  |   +0.20 1476 |   -0.85 2541 |   -4.17 1978 |  Army West Point
2097  Iliam Fevry               =  -0.66      194  |   +0.11 1565 |   -0.77 2473 |   -3.25 1893 |  South Dakota
2098  Kwame Evans Jr.           =  -0.66      227  |   -1.24 2813 |   +0.58  967 |   +2.46 1348 |  Villanova
2099  Jaden Newell              =  -0.66      101  |   +0.54 1114 |   -1.20 2823 |  -17.23 2947 |  Jacksonville
2100  Deuce Jones               =  -0.67      292  |   +0.24 1429 |   -0.91 2620 |   -1.28 1685 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Ivan Juric                =  -0.67      312  |   +0.08 1602 |   -0.74 2441 |   -0.21 1587 |  Penn St.
2102  Novak Manojlovic          =  -0.67      119  |   -0.54 2257 |   -0.12 1786 |   -9.77 2483 |  Manhattan
2103  Isaiah Carroll            =  -0.67      100  |   -0.78 2454 |   +0.11 1515 |   -5.98 2156 |  Penn
2104  Evan Ramsey               =  -0.67      195  |   -0.26 1949 |   -0.42 2104 |   -7.57 2287 |  Wofford
2105  Malachi Johnson           =  -0.67      259  |   -0.44 2139 |   -0.23 1918 |   -9.57 2463 |  Idaho St.
2106  Kenyata Carbon            =  -0.67      136  |   +0.33 1337 |   -1.01 2705 |   -6.42 2188 |  Morehead St.
2107  Paul Jones III            =  -0.68      211  |   -0.53 2241 |   -0.15 1808 |   +0.64 1503 |  James Madison
2108  Sebastian Akins           =  -0.68      232  |   -0.89 2544 |   +0.22 1395 |   -4.48 2010 |  Washington St.
2109  KiJan Robinson            =  -0.68      119  |   -1.08 2714 |   +0.40 1161 |   -4.69 2035 |  Binghamton
2110  Connor Lyons              =  -0.68       88  |   -1.30 2857 |   +0.62  930 |  -13.09 2741 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Clayton Jewell            =  -0.68       93  |   -0.45 2150 |   -0.23 1913 |  -13.88 2785 |  Southeast Mo. St.
2112  Jaiden Haynes             =  -0.68      329  |   -0.51 2214 |   -0.17 1843 |   -4.81 2045 |  Youngstown St.
2113  Jaylen Robinson           =  -0.68      195  |   +0.11 1561 |   -0.80 2497 |   -1.77 1742 |  Sacred Heart
2114  Alex Egbuonu              =  -0.68      102  |   +0.05 1627 |   -0.74 2436 |   +8.90  784 |  Marquette
2115  Pharrel Payne             =  -0.69      298  |   +0.08 1594 |   -0.77 2470 |   -0.71 1627 |  Maryland
2116  KJ Torbert                =  -0.69       94  |   +1.02  673 |   -1.70 3085 |   -5.00 2067 |  Bowling Green
2117  Chris Morgan              =  -0.69      178  |   -0.32 2008 |   -0.37 2061 |   -6.57 2195 |  Purdue Fort Wayne
2118  Eli Greenberg             =  -0.69      196  |   -1.07 2703 |   +0.38 1182 |  -10.63 2558 |  Stonehill
2119  Jacob Taylor              =  -0.69      307  |   -1.29 2848 |   +0.60  954 |   -2.21 1789 |  Charleston So.
2120  Hassan Washington         =  -0.70      156  |   -0.74 2416 |   +0.05 1577 |   -5.35 2100 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Luca Soroa Schaller       =  -0.70      385  |   +0.03 1654 |   -0.72 2429 |  -10.93 2590 |  Bucknell
2122  Josiah LeGree             =  -0.70      160  |   +0.31 1351 |   -1.01 2707 |   -8.49 2361 |  UTSA
2123  Franck Emmou              =  -0.70      246  |   -0.35 2038 |   -0.35 2030 |   -0.93 1644 |  Tarleton St.
2124  Semetri (TT) Carr         =  -0.70      217  |   +0.12 1556 |   -0.82 2512 |   +3.58 1241 |  California
2125  Tyler Wagner              =  -0.70      168  |   -0.82 2486 |   +0.13 1494 |   -6.42 2187 |  North Dakota
2126  Brannon Martinsen         =  -0.70      116  |   -1.47 2949 |   +0.77  778 |   +0.65 1501 |  San Diego
2127  Steven Reynolds III       =  -0.70      179  |   -0.89 2536 |   +0.19 1429 |   -5.36 2102 |  California Baptist
2128  Caleb Smith               =  -0.70      109  |   -0.53 2243 |   -0.17 1835 |   -5.13 2077 |  CSUN
2129  PHOENIX.WOODSON           =  -0.70       82  |   -0.17 1858 |   -0.53 2226 |   -7.39 2268 |  New Mexico St.
2130  Levi Valdo                =  -0.70      161  |   -0.15 1839 |   -0.55 2244 |  -10.30 2538 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Jordan Pickett            =  -0.70      260  |   -0.78 2453 |   +0.08 1553 |   -7.06 2242 |  SIUE
2132  Zyree Collins             =  -0.70      297  |   -1.03 2661 |   +0.33 1256 |   -6.72 2206 |  Austin Peay
2133  Markus Pastorcic-Straun   =  -0.71      166  |   +0.00 1675 |   -0.71 2410 |   -3.67 1936 |  IU Indy
2134  Ethan Sage                =  -0.71      182  |   -0.08 1764 |   -0.62 2327 |   -2.10 1778 |  Belmont
2135  Peyton Heiss              =  -0.71      237  |   -0.64 2335 |   -0.07 1714 |   -2.88 1857 |  IU Indy
2136  Marcus Eaves              =  -0.71      170  |   +0.71  951 |   -1.42 2953 |  -13.22 2749 |  Southeast Mo. St.
2137  Fredy-Salam Sylla         =  -0.71      181  |   -0.67 2361 |   -0.04 1682 |   -8.62 2378 |  Southern Ind.
2138  Peyton White              =  -0.71      227  |   -0.00 1679 |   -0.71 2407 |   +4.26 1181 |  Nevada
2139  Deuce Drake               =  -0.72      115  |   +0.57 1085 |   -1.29 2875 |   -6.10 2165 |  Temple
2140  Jaylin Craine             =  -0.72       94  |   -0.87 2522 |   +0.15 1469 |  -25.18 3152 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Duane Thompson            =  -0.72      252  |   -0.13 1810 |   -0.59 2298 |   -8.10 2330 |  Bryant
2142  Xavier Booker             =  -0.72      174  |   +0.03 1647 |   -0.76 2456 |   +4.32 1177 |  UCLA
2143  Mike White                =  -0.72      178  |   +0.54 1110 |   -1.27 2865 |  -17.71 2965 |  ULM
2144  Jason Singleton           =  -0.73      206  |   +0.05 1624 |   -0.78 2484 |   -8.56 2370 |  Harvard
2145  Joseph Hunter             =  -0.73      125  |   -0.21 1897 |   -0.52 2220 |  -21.10 3064 |  Southern U.
2146  Kase Wynott               =  -0.73      308  |   +0.14 1535 |   -0.87 2575 |   -4.16 1975 |  Idaho
2147  Isaiah Kerr               =  -0.73       95  |   +0.35 1312 |   -1.08 2761 |   -4.18 1981 |  Hawaii
2148  Michael Parrotta          =  -0.73      120  |   -0.50 2208 |   -0.23 1914 |   -7.60 2291 |  Quinnipiac
2149  Pedro Santos              =  -0.73      223  |   -0.54 2247 |   -0.20 1878 |   -9.21 2425 |  UAlbany
2150  Chase Konieczny           =  -0.74      335  |   +0.84  825 |   -1.58 3037 |   -3.31 1896 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Trevor Roe                =  -0.74      313  |   -0.68 2370 |   -0.06 1704 |  -10.23 2530 |  Le Moyne
2152  Amani Lyles               =  -0.74      100  |   -0.74 2410 |   -0.00 1643 |   +3.57 1242 |  Cincinnati
2153  Christian Gibson          =  -0.74      252  |   +0.85  819 |   -1.59 3043 |  -10.02 2512 |  Utah Tech
2154  Matthew Zobrist           =  -0.74      151  |   -0.36 2059 |   -0.38 2079 |   -3.77 1947 |  Belmont
2155  Bryson Cokley             =  -0.74      233  |   +0.09 1583 |   -0.84 2529 |   -7.37 2266 |  Elon
2156  Tyler Rolison             =  -0.74      364  |   +0.24 1425 |   -0.99 2693 |  -11.73 2646 |  Southeastern La.
2157  Aleix Sempere             =  -0.74      156  |   -0.53 2245 |   -0.21 1894 |  -13.90 2788 |  West Ga.
2158  Vuk Boskovic              =  -0.75      222  |   -1.66 3038 |   +0.91  655 |  -14.62 2831 |  Bethune-Cookman
2159  AT Manyuon                =  -0.75      163  |   -1.25 2819 |   +0.50 1047 |  -19.90 3038 |  Jackson St.
2160  Trey Campbell             =  -0.75      336  |   -0.15 1833 |   -0.60 2305 |   -0.13 1583 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Marcus Whitlock           =  -0.75      200  |   +0.38 1277 |   -1.13 2789 |   -4.17 1977 |  Middle Tenn.
2162  Osiris Grady              =  -0.75      170  |   -0.93 2578 |   +0.18 1435 |  -10.85 2584 |  Sacramento St.
2163  Adam Oumiddoch            =  -0.75      114  |   +0.36 1306 |   -1.11 2778 |   +3.26 1275 |  Villanova
2164  Jaxon Richardson          =  -0.75      161  |   -0.04 1711 |   -0.71 2408 |   -1.82 1746 |  Alabama
2165  Isaac Dye                 =  -0.75      231  |   +0.88  789 |   -1.64 3058 |   -5.40 2106 |  Abilene Christian
2166  Jacobe Whitted            =  -0.75      139  |   -0.24 1930 |   -0.51 2210 |  -11.09 2609 |  North Ala.
2167  Abdou Yadd                =  -0.75      141  |   -0.54 2255 |   -0.21 1892 |   -6.67 2202 |  Sacred Heart
2168  Alex Constanza            =  -0.76      164  |   +0.26 1404 |   -1.02 2720 |   -1.28 1683 |  Pepperdine
2169  Mike Price                =  -0.76      302  |   +0.22 1447 |   -0.98 2687 |  -12.63 2709 |  Chicago St.
2170  Nathan Kirk               =  -0.76      157  |   +0.19 1485 |   -0.95 2665 |   -0.75 1629 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Adrian Shackleton         =  -0.76      198  |   -0.71 2389 |   -0.06 1703 |   -4.83 2048 |  Tarleton St.
2172  Joshua Osayanrhion        =  -0.76      112  |   -0.05 1714 |   -0.72 2419 |  -12.76 2716 |  Queens (NC)
2173  Peyton Smith              =  -0.77      204  |   -1.00 2643 |   +0.24 1369 |   -2.95 1862 |  Fairfield
2174  Rylan Parsley             =  -0.77      107  |   -0.22 1909 |   -0.55 2246 |   -2.71 1841 |  Fresno St.
2175  Jaren Curtis              =  -0.77       91  |   -0.04 1708 |   -0.73 2433 |  -24.11 3136 |  Wagner
2176  T.J. Caldwell             =  -0.77      227  |   +0.13 1547 |   -0.90 2613 |   -1.32 1691 |  UAB
2177  Sami Pissis               =  -0.77      258  |   +0.09 1586 |   -0.86 2552 |   -6.41 2185 |  Alabama A&M
2178  Jordan Ellerbee           =  -0.77      186  |   -1.06 2696 |   +0.29 1297 |   +0.72 1495 |  Butler
2179  Frank Oguche              =  -0.77      176  |   +0.02 1659 |   -0.80 2496 |   -0.06 1578 |  Charlotte
2180  Xavier Thomas             =  -0.77      239  |   -1.97 3139 |   +1.19  460 |   -8.16 2333 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Quinton Perkins II        =  -0.77      299  |   -0.08 1762 |   -0.69 2388 |   -9.36 2443 |  Mercer
2182  David Bolden              =  -0.78      453  |   -1.29 2845 |   +0.51 1036 |  -10.86 2585 |  NJIT
2183  David Fuchs               =  -0.78      177  |   -0.64 2342 |   -0.13 1790 |   -2.31 1801 |  Clemson
2184  JoJo Wallace              =  -0.78      154  |   -0.16 1842 |   -0.62 2325 |   -2.98 1865 |  Sacred Heart
2185  Treyson Anderson          =  -0.78      184  |   -0.17 1856 |   -0.61 2314 |   +0.37 1541 |  Butler
2186  Kole Grandison            =  -0.78       89  |   -0.17 1854 |   -0.62 2319 |   +6.64  954 |  Texas St.
2187  Hamoudy Mashhour          =  -0.79      158  |   +0.14 1539 |   -0.92 2638 |  -18.06 2976 |  Oakland
2188  Jacob Zhu                 =  -0.79      166  |   +0.28 1383 |   -1.06 2742 |   -9.77 2487 |  Western Caro.
2189  Martin Minarovjech        =  -0.79       93  |   -0.61 2312 |   -0.18 1855 |   -3.75 1944 |  Lamar University
2190  De'Vion Lavergne          =  -0.79      228  |   -1.05 2683 |   +0.26 1348 |   -8.61 2377 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Sherman Weatherspoon IV   =  -0.79      128  |   -1.21 2790 |   +0.42 1139 |   -2.50 1823 |  Utah Valley
2192  Jae'Coby Osborne          =  -0.79      273  |   -0.75 2421 |   -0.04 1683 |   -8.18 2336 |  New Mexico St.
2193  Kellen Hampton            =  -0.79       93  |   +0.01 1667 |   -0.81 2504 |   -2.36 1811 |  Hawaii
2194  Josiah Sabino             =  -0.79      337  |   -0.20 1892 |   -0.59 2296 |   -5.57 2116 |  Manhattan
2195  Etienne Strothers         =  -0.80      251  |   -0.91 2554 |   +0.11 1517 |   -9.24 2431 |  Hampton
2196  Ray Cuevas                =  -0.80      208  |   -2.18 3171 |   +1.38  359 |   -4.91 2057 |  Brown
2197  Isaiah Rogers             =  -0.80      133  |   -0.84 2497 |   +0.04 1584 |   +3.61 1238 |  Stanford
2198  Nehemiah Reedus           =  -0.80      107  |   -1.16 2763 |   +0.36 1213 |   -9.71 2479 |  Delaware St.
2199  Sentinel Moore            =  -0.80      197  |   -0.65 2347 |   -0.15 1809 |   -5.31 2096 |  Campbell
2200  Larry Hughes II           =  -0.80      184  |   -0.99 2633 |   +0.19 1428 |  -11.09 2607 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Kaan Onat                 =  -0.80      169  |   -0.89 2542 |   +0.09 1542 |   -1.35 1692 |  UT Martin
2202  Trevion LaBeaux           =  -0.81      161  |   +0.06 1620 |   -0.86 2554 |   -3.77 1946 |  Western Ky.
2203  JJ Chaikovsky             =  -0.81      124  |   -0.29 1978 |   -0.51 2211 |   -9.22 2427 |  Long Beach St.
2204  Michelangelo Oberti       =  -0.81      245  |   +0.68  982 |   -1.48 2985 |   -2.41 1816 |  Boston U.
2205  Jayden Williams           =  -0.81      177  |   -0.17 1862 |   -0.63 2336 |   -4.20 1983 |  Ga. Southern
2206  Kerrington Kiel           =  -0.81      256  |   -0.13 1802 |   -0.68 2377 |   -6.49 2194 |  Troy
2207  Dalen Davis               =  -0.81      152  |   -1.44 2926 |   +0.63  923 |   -5.55 2114 |  Princeton
2208  Isaiah Manning            =  -0.81      177  |   -1.02 2653 |   +0.22 1399 |   -9.69 2475 |  Western Caro.
2209  Filip Radaković           =  -0.81      107  |   -0.66 2353 |   -0.14 1802 |   -2.86 1855 |  Lamar University
2210  Chiante Tramble           =  -0.81       90  |   -0.25 1945 |   -0.55 2254 |   -9.93 2507 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Chris Mubiru              =  -0.81      222  |   +0.84  827 |   -1.65 3066 |   -0.08 1579 |  Houston Christian
2212  Tomas Valentiny           =  -0.81      102  |   -0.82 2484 |   +0.01 1620 |   +2.35 1361 |  Stony Brook
2213  Cole Scherer              =  -0.81      243  |   -1.11 2738 |   +0.30 1283 |  -11.72 2645 |  Eastern Wash.
2214  Ethan Griffin             =  -0.81      112  |   -0.88 2530 |   +0.07 1561 |  -24.00 3134 |  Alcorn
2215  Matt Mbole                =  -0.81       94  |   -1.34 2878 |   +0.53 1022 |   -3.41 1904 |  UAB
2216  Bennett Basich            =  -0.81      165  |   -1.20 2783 |   +0.39 1175 |   -2.69 1839 |  NIU
2217  Josh Ojianwuna            =  -0.81      114  |   +0.21 1458 |   -1.02 2722 |   +1.20 1457 |  Ohio St.
2218  Afan Trnka                =  -0.81      230  |   -1.02 2651 |   +0.20 1413 |   -9.06 2416 |  Southern Ind.
2219  Rickey Bradley            =  -0.81      281  |   -0.77 2443 |   -0.05 1689 |   -1.73 1738 |  VMI
2220  Jack Smiley               =  -0.81      237  |   -0.25 1940 |   -0.56 2264 |   -3.35 1900 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Trevor Best               =  -0.81      313  |   -0.80 2472 |   -0.01 1647 |   -1.41 1703 |  East Carolina
2222  Izaiah Day                =  -0.82      111  |   +0.86  811 |   -1.68 3076 |  -13.25 2750 |  Morehead St.
2223  KaiMani Murdock           =  -0.82      133  |   -1.54 2982 |   +0.72  824 |   -8.02 2326 |  Lafayette
2224  CADE.TYSON                =  -0.82       90  |   +0.21 1459 |   -1.03 2731 |  -10.91 2588 |  Minnesota
2225  Kayden Allen              =  -0.83      141  |   +0.39 1271 |   -1.21 2830 |   -1.84 1748 |  Georgia Tech
2226  Kilian Brockhoff          =  -0.83      128  |   -0.85 2501 |   +0.02 1606 |   -3.77 1948 |  Eastern Mich.
2227  LJ Wells                  =  -0.83       97  |   -0.14 1822 |   -0.68 2381 |   -2.34 1805 |  Louisville
2228  Keyshawn Mitchell         =  -0.83      281  |   -0.92 2573 |   +0.10 1536 |   -2.00 1767 |  Iona
2229  Brandon Stores Jr.        =  -0.83      286  |   -1.33 2871 |   +0.50 1053 |  -11.58 2630 |  NJIT
2230  Mike Williams III         =  -0.83      100  |   -0.87 2520 |   +0.04 1599 |   -0.42 1603 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Hassan Koureissi          =  -0.84      188  |   -1.70 3057 |   +0.87  689 |   +0.61 1504 |  Fordham
2232  Misha Bednostin           =  -0.84      110  |   -0.84 2496 |   +0.00 1634 |   -9.75 2481 |  Lafayette
2233  Jake Blackburn            =  -0.84      115  |   -0.44 2141 |   -0.40 2093 |   -5.62 2123 |  Binghamton
2234  Belal El Shakery          =  -0.84      126  |   +0.39 1267 |   -1.23 2841 |  -20.22 3049 |  Oakland
2235  Ray Adams                 =  -0.84      117  |   +0.06 1613 |   -0.90 2617 |   +3.56 1245 |  Seattle U
2236  Kenneth Francis Jr.       =  -0.84      111  |   +0.34 1328 |   -1.18 2808 |   -5.96 2152 |  Brown
2237  Austin Goode              =  -0.85      161  |   -1.07 2698 |   +0.22 1392 |  -12.87 2725 |  Cal Poly
2238  Mateen Rafiq              =  -0.85      219  |   -0.27 1953 |   -0.58 2285 |   -0.63 1622 |  Cornell
2239  Jotham Nweke              =  -0.85      113  |   -0.04 1706 |   -0.81 2508 |   -0.14 1585 |  Old Dominion
2240  Elijah Hayeems            =  -0.85       92  |   -1.40 2908 |   +0.55 1001 |   -8.46 2356 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Dom Aekins                =  -0.85      297  |   -0.66 2351 |   -0.19 1864 |   -5.38 2105 |  Youngstown St.
2242  Chamberlain Burgess       =  -0.85      178  |   -1.08 2715 |   +0.23 1380 |  -10.14 2520 |  Weber St.
2243  Ore Odutayo               =  -0.85      286  |   -0.97 2611 |   +0.11 1513 |   -1.95 1762 |  Iona
2244  Thomas Batties II         =  -0.86      289  |   -1.67 3046 |   +0.81  742 |   -9.28 2434 |  Harvard
2245  Najimi George             =  -0.86      113  |   -0.48 2190 |   -0.37 2070 |   -7.28 2256 |  Samford
2246  Travis Torain             =  -0.86      288  |   +0.49 1168 |   -1.35 2913 |   -8.48 2359 |  FDU
2247  Alec Anigbata             =  -0.86      282  |   -1.24 2809 |   +0.38 1183 |   -0.94 1646 |  Utah
2248  Demari Williams           =  -0.86      107  |   +0.15 1525 |   -1.01 2716 |   -8.49 2360 |  UTSA
2249  Abdou Toure               =  -0.87      125  |   -0.22 1906 |   -0.65 2349 |   +8.49  818 |  Arkansas
2250  Neo Avdalas               =  -0.87      100  |   -0.08 1751 |   -0.79 2489 |   +2.31 1365 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Alex Godley               =  -0.87      191  |   +0.78  879 |   -1.65 3065 |   -8.96 2410 |  West Florida
2252  Shamiere Green            =  -0.87      269  |   -1.39 2904 |   +0.52 1030 |   -6.86 2224 |  Lindenwood
2253  Xavier Shegog             =  -0.87       82  |   -1.33 2874 |   +0.46 1090 |  -18.83 3005 |  West Ga.
2254  Mason Nicholson           =  -0.87      118  |   -0.30 1985 |   -0.57 2277 |   -3.64 1932 |  Georgia St.
2255  Jeremiah Evans            =  -0.87      102  |   -1.07 2704 |   +0.20 1418 |  -12.84 2723 |  Louisiana
2256  Chase DeGraffenried       =  -0.87      182  |   -0.83 2487 |   -0.05 1690 |  -11.51 2625 |  Southern Utah
2257  Casmir Chavis             =  -0.87      298  |   -1.70 3056 |   +0.83  723 |   -1.61 1726 |  North Texas
2258  Andre Mills               =  -0.88      212  |   -0.33 2014 |   -0.55 2245 |   +1.16 1461 |  Maryland
2259  Duce Paschal              =  -0.88      156  |   -1.08 2709 |   +0.20 1420 |   -5.14 2079 |  Indiana St.
2260  Jack Collins              =  -0.88      320  |   -1.27 2834 |   +0.38 1178 |  -11.64 2637 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Max Garcia-Plata          =  -0.88      104  |   -0.58 2282 |   -0.30 1993 |  -18.04 2975 |  UIW
2262  Ian Imegwu                =  -0.89      110  |   -0.43 2125 |   -0.45 2152 |   -3.58 1923 |  Cornell
2263  Grant Stubblefield        =  -0.89      275  |   -0.80 2468 |   -0.09 1732 |   -9.32 2440 |  Omaha
2264  Timo George               =  -0.89      217  |   -0.24 1925 |   -0.65 2353 |   -7.63 2295 |  Portland
2265  Carey Booth               =  -0.89      351  |   +0.19 1483 |   -1.08 2754 |   -0.33 1595 |  Colorado St.
2266  Justin Menard             =  -0.89      237  |   -0.17 1853 |   -0.72 2427 |   -1.20 1669 |  Colorado St.
2267  Alec Squires              =  -0.89      170  |   -0.30 1990 |   -0.59 2294 |   +1.12 1463 |  South Dakota St.
2268  Davion Cunningham         =  -0.89      119  |   +0.04 1644 |   -0.93 2644 |  -10.64 2560 |  Morehead St.
2269  Phoenix Gill              =  -0.89      185  |   -1.22 2797 |   +0.33 1255 |   -6.27 2174 |  Northwestern
2270  Isaiah Kalala             =  -0.90      100  |   -1.44 2933 |   +0.55 1004 |   -8.86 2396 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Hudson Ward               =  -0.90      236  |   +0.61 1042 |   -1.51 3004 |   -5.31 2097 |  Idaho
2272  David Jevtic              =  -0.90      262  |   +0.45 1213 |   -1.35 2916 |   -8.91 2403 |  FDU
2273  Jose Roberto Tanchyn      =  -0.90      200  |   -1.36 2888 |   +0.46 1097 |   +0.60 1506 |  San Diego
2274  Roberts Blums             =  -0.90      102  |   -0.08 1759 |   -0.82 2516 |   -8.93 2406 |  Penn St.
2275  Ahmad Henderson II        =  -0.90      175  |   -1.41 2913 |   +0.51 1042 |   +0.68 1499 |  UIC
2276  Justin Payne              =  -0.90       92  |   -0.64 2341 |   -0.26 1939 |  -15.71 2877 |  Morehead St.
2277  Nick Coval                =  -0.90      111  |   -1.62 3028 |   +0.72  827 |   +2.55 1343 |  Davidson
2278  Kevin Gad                 =  -0.90       89  |   +0.20 1467 |   -1.11 2779 |   -3.51 1915 |  Saint Mary's (CA)
2279  Jack Whitbourn            =  -0.90      216  |   +0.09 1584 |   -1.00 2698 |   +1.42 1438 |  Fordham
2280  Mihailo Stijovic          =  -0.90       94  |   -1.43 2918 |   +0.52 1026 |  -19.88 3036 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Kelvin Odih               =  -0.90      169  |   -0.56 2268 |   -0.35 2027 |   -0.36 1597 |  Fordham
2282  Roi Behar                 =  -0.91      274  |   -1.05 2680 |   +0.14 1483 |   -8.77 2391 |  Bryant
2283  Yoda Oke                  =  -0.91      222  |   +0.88  791 |   -1.79 3107 |   -9.29 2435 |  Sam Houston
2284  Cameron Love              =  -0.91      132  |   +0.14 1534 |   -1.05 2737 |   -1.86 1750 |  Kansas City
2285  Mateo Esmeraldo           =  -0.91      375  |   +0.10 1574 |   -1.01 2715 |   -8.95 2409 |  Lipscomb
2286  Charles Barnes            =  -0.91      184  |   -0.47 2172 |   -0.44 2130 |   -9.87 2501 |  UNC Greensboro
2287  AJ Patterson              =  -0.91      145  |   -0.46 2165 |   -0.45 2144 |   -6.63 2200 |  Air Force
2288  Rashaad Davis             =  -0.91      261  |   +0.50 1152 |   -1.42 2952 |  -13.01 2737 |  Southern Utah
2289  Taison Chatman            =  -0.91      241  |   +0.17 1509 |   -1.08 2753 |   -1.26 1679 |  Utah
2290  Bukky Oboye               =  -0.92      168  |   +0.69  972 |   -1.60 3045 |   +6.07 1008 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Chace Watley              =  -0.92      314  |   +0.11 1562 |   -1.03 2726 |   -7.34 2263 |  Wofford
2292  David Wilson              =  -0.92      165  |   -0.62 2320 |   -0.29 1981 |   -9.64 2468 |  SIUE
2293  Bryan Ndjonga             =  -0.92      218  |   -0.74 2415 |   -0.17 1848 |   +2.94 1311 |  Stony Brook
2294  Isaac Taveras             =  -0.92      310  |   -1.86 3106 |   +0.95  632 |   -6.35 2179 |  Southern Miss.
2295  Jaylen Jones              =  -0.92      162  |   +0.62 1038 |   -1.54 3014 |  -14.32 2815 |  Bethune-Cookman
2296  EJ Mosley                 =  -0.92      270  |   -0.10 1787 |   -0.82 2513 |   -5.68 2127 |  Purdue Fort Wayne
2297  Leo Beath                 =  -0.92      238  |   -0.13 1803 |   -0.79 2494 |   -6.42 2186 |  UC San Diego
2298  Mason Watkins             =  -0.92      252  |   -1.59 3011 |   +0.67  875 |   -9.37 2445 |  North Florida
2299  Jaiun Simon               =  -0.92       98  |   -0.85 2504 |   -0.07 1716 |   +0.04 1565 |  Dayton
2300  Donovan Oday              =  -0.93      306  |   +0.87  806 |   -1.79 3108 |   -5.29 2095 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Jalik Dunkley             =  -0.93      263  |   -0.65 2343 |   -0.28 1960 |  -10.19 2525 |  Robert Morris
2302  Brandin Cummings          =  -0.93      132  |   +0.41 1253 |   -1.33 2902 |   -5.59 2118 |  Memphis
2303  Parrish Edmond, Jr.       =  -0.93      174  |   -0.04 1709 |   -0.89 2592 |   -0.81 1636 |  Siena
2304  Augusto Cassia            =  -0.93      203  |   -1.82 3094 |   +0.89  667 |   +1.96 1397 |  UTEP
2305  Stefan Marjanovic         =  -0.93      122  |   -1.14 2753 |   +0.21 1403 |  -13.79 2779 |  Monmouth
2306  Isaiah Buckley            =  -0.93      109  |   -1.06 2691 |   +0.13 1493 |  -16.20 2906 |  N.C. Central
2307  Ty Davis                  =  -0.93      241  |   +0.53 1131 |   -1.46 2975 |   -4.91 2058 |  Samford
2308  James Graham              =  -0.93      267  |   -0.63 2326 |   -0.30 1995 |   -6.89 2227 |  Alabama A&M
2309  Dre Kindell               =  -0.93      303  |   +0.39 1266 |   -1.33 2897 |   -0.42 1602 |  Drake
2310  Robert Jennings           =  -0.94      119  |   -1.09 2722 |   +0.15 1467 |   -2.76 1847 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Bobby Crawford Jr         =  -0.94      167  |   -0.36 2044 |   -0.58 2286 |   -6.38 2181 |  UTRGV
2312  Patrick McDonough         =  -0.94       87  |   -0.60 2302 |   -0.34 2022 |   -7.37 2267 |  Army West Point
2313  Darryl Simmons II         =  -0.94       99  |   -0.49 2192 |   -0.45 2150 |   +0.04 1566 |  Villanova
2314  Matthew Hampton           =  -0.94      255  |   -0.41 2105 |   -0.53 2224 |   +0.53 1518 |  Chattanooga
2315  Sano Rutatika             =  -0.94      191  |   +0.53 1119 |   -1.47 2982 |   -8.75 2389 |  West Florida
2316  Ryan Tolliver             =  -0.94      172  |   -0.59 2290 |   -0.35 2047 |   -9.09 2421 |  Northern Ky.
2317  Ismail Habib              =  -0.94      302  |   -0.51 2218 |   -0.43 2115 |  -13.25 2751 |  UIW
2318  Derek Edmond              =  -0.94      299  |   -1.48 2953 |   +0.53 1018 |   -6.01 2160 |  USC Upstate
2319  Ian Smikle                =  -0.94      132  |   +0.36 1297 |   -1.31 2885 |  -11.62 2636 |  UNI
2320  Mac Wrecke                =  -0.95       82  |   -1.91 3125 |   +0.96  616 |  -14.26 2812 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Dwayne Wimbley, Jr.       =  -0.95      332  |   -1.51 2965 |   +0.55  998 |   -2.36 1810 |  Massachusetts
2322  Trey Beamer               =  -0.95      306  |   -0.60 2304 |   -0.35 2034 |   -2.20 1787 |  FIU
2323  Matheo Coffi              =  -0.96      339  |   -0.79 2458 |   -0.17 1834 |  -10.86 2586 |  NJIT
2324  LoLo Rudolph              =  -0.96      113  |   -0.39 2078 |   -0.57 2278 |  -13.93 2793 |  Montana
2325  Cam Cole                  =  -0.96      273  |   -1.71 3058 |   +0.75  796 |   -9.51 2458 |  Navy
2326  Kaidon Rayfield           =  -0.96      142  |   -1.24 2808 |   +0.28 1320 |  -11.54 2628 |  Northern Colo.
2327  Yohandry Ortiz            =  -0.96      147  |   -0.02 1697 |   -0.94 2652 |  -14.64 2832 |  LSU New Orleans
2328  Caden Diggs               =  -0.96      107  |   +0.24 1428 |   -1.21 2826 |  -10.84 2583 |  Troy
2329  Kyler D'Augustino         =  -0.97      109  |   -1.23 2803 |   +0.27 1340 |   -4.00 1959 |  Ohio
2330  Luke Flynn                =  -0.97      173  |   -0.07 1750 |   -0.89 2599 |  -12.28 2682 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Rashaan Mbemba            =  -0.97      182  |   -0.41 2103 |   -0.56 2260 |   -3.52 1916 |  Colorado St.
2332  Andrew Hilman             =  -0.97      210  |   -0.30 1983 |   -0.68 2375 |   +0.32 1547 |  San Francisco
2333  Ras Elijah Godbolt        =  -0.97      129  |   -1.26 2829 |   +0.29 1302 |  -12.46 2696 |  FDU
2334  Jaylan Ouwinga            =  -0.97      343  |   -0.79 2456 |   -0.19 1862 |   -4.30 1997 |  Toledo
2335  KJ Garris Jr              =  -0.98      237  |   -0.18 1868 |   -0.80 2499 |  -12.82 2720 |  Robert Morris
2336  Lance Carr                =  -0.98      225  |   -1.33 2873 |   +0.35 1217 |  -17.33 2950 |  ULM
2337  Desmond Williams          =  -0.98       84  |   -0.62 2316 |   -0.36 2053 |   -4.53 2016 |  South Alabama
2338  Jayden Teat               =  -0.98      265  |   -0.39 2085 |   -0.59 2295 |  -10.70 2569 |  Le Moyne
2339  Jamese Jordan             =  -0.98      149  |   -0.80 2465 |   -0.19 1863 |  -16.09 2895 |  Norfolk St.
2340  Babacar Sane              =  -0.98      134  |   -0.29 1977 |   -0.69 2390 |   +5.40 1065 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Jeremiah Quigley          =  -0.99      326  |   -0.45 2151 |   -0.54 2232 |   -3.98 1958 |  Binghamton
2342  Yakhya Diop               =  -0.99      225  |   -1.04 2668 |   +0.05 1576 |   -6.41 2183 |  Mount St. Mary's
2343  Junseok Yeo               =  -0.99      225  |   -1.75 3067 |   +0.76  786 |   +6.76  945 |  Seattle U
2344  Cian Medley               =  -0.99      373  |   -0.71 2392 |   -0.28 1964 |   -1.51 1716 |  East Carolina
2345  Josh Holloway             =  -0.99      134  |   -0.58 2287 |   -0.41 2098 |   -6.11 2167 |  Memphis
2346  Caleb Walker              =  -1.00      345  |   +0.08 1592 |   -1.08 2751 |   -3.72 1938 |  Air Force
2347  Tyler Mason               =  -1.00      269  |   -1.31 2866 |   +0.32 1265 |  -15.04 2848 |  N.C. Central
2348  TJ.COPE                   =  -1.00      211  |   -1.08 2710 |   +0.08 1548 |   -6.82 2219 |  Tarleton St.
2349  Redd Thompson Jr.         =  -1.00      337  |   -0.65 2345 |   -0.35 2031 |   -6.88 2226 |  Mount St. Mary's
2350  Justas Stonkus            =  -1.00      257  |   -0.06 1730 |   -0.94 2655 |   -3.59 1927 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Jordyn Kee                =  -1.00      114  |   -1.29 2850 |   +0.29 1301 |  -10.91 2589 |  Radford
2352  Farouk Muntari            =  -1.00       88  |   -1.81 3086 |   +0.81  745 |   -6.48 2193 |  Delaware St.
2353  John Squire               =  -1.01      290  |   -0.58 2284 |   -0.43 2113 |   -5.12 2075 |  New Hampshire
2354  Tanner Thomas             =  -1.01      265  |   -0.53 2244 |   -0.47 2172 |   -8.72 2385 |  Hofstra
2355  Ben Ndour                 =  -1.01      223  |   -2.22 3177 |   +1.21  446 |  -17.48 2957 |  Florida A&M
2356  Jovani Ruff               =  -1.01      140  |   -1.83 3098 |   +0.82  732 |   -1.17 1664 |  California
2357  Jordan Brathwaite         =  -1.01      296  |   -0.85 2506 |   -0.16 1825 |   -8.64 2381 |  Yale
2358  Tristan Gross             =  -1.01      300  |   -1.23 2801 |   +0.22 1398 |   -7.61 2292 |  Radford
2359  Kenyon Aguino             =  -1.02       83  |   -0.76 2435 |   -0.26 1947 |  -17.21 2946 |  Montana
2360  Veniamin Abosi            =  -1.03      151  |   -1.88 3115 |   +0.85  701 |   -1.60 1724 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Evan Morton               =  -1.03      211  |   -0.42 2117 |   -0.61 2309 |  -10.83 2579 |  UMBC
2362  Nasir Muhammad            =  -1.03      271  |   -0.92 2567 |   -0.11 1770 |   -0.58 1619 |  Delaware St.
2363  Brandon Hardy             =  -1.03      285  |   -0.29 1980 |   -0.74 2440 |   -5.82 2144 |  Grambling
2364  Dan Mukuna                =  -1.04      221  |   -0.87 2521 |   -0.16 1829 |   -9.65 2470 |  A&M-Corpus Christi
2365  Teshaun Steele            =  -1.04      311  |   -1.46 2944 |   +0.42 1132 |   -6.34 2178 |  New Haven
2366  Peter Da Cruz             =  -1.04      155  |   -1.11 2736 |   +0.07 1560 |  -13.91 2790 |  Hampton
2367  Jaquan Johnson            =  -1.04      182  |   -0.10 1781 |   -0.94 2651 |   +6.22  990 |  Iowa St.
2368  Jackson Furman            =  -1.04      272  |   -0.50 2209 |   -0.53 2229 |  -12.35 2686 |  Southeastern La.
2369  Gabrielius Jokubauskas    =  -1.04      144  |   +0.17 1501 |   -1.21 2828 |   -9.70 2478 |  Northern Ky.
2370  Tyler Mrus                =  -1.04      270  |   -0.14 1814 |   -0.90 2608 |   -6.98 2235 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  ND Okafor                 =  -1.04      144  |   -1.25 2825 |   +0.22 1397 |   +0.82 1484 |  Mississippi St.
2372  Abdou Khadre Kébé         =  -1.04      335  |   -0.88 2525 |   -0.17 1833 |   -7.17 2249 |  Mount St. Mary's
2373  Da'Mori Lytch             =  -1.04      168  |   -0.32 2007 |   -0.72 2424 |   -4.68 2033 |  App State
2374  Jayshayne Woodard         =  -1.05      116  |   -0.39 2080 |   -0.66 2358 |   -6.63 2199 |  East Carolina
2375  Miles Mitchell            =  -1.05       96  |   -1.92 3131 |   +0.88  679 |  -17.07 2939 |  Norfolk St.
2376  SAM.SIMMONS               =  -1.05      116  |   -0.13 1808 |   -0.92 2634 |   -5.45 2109 |  Richmond
2377  Jacob Furphy              =  -1.05      119  |   -0.39 2081 |   -0.66 2361 |   +0.51 1520 |  Boston College
2378  Samuele Miccoli           =  -1.05      307  |   -0.61 2306 |   -0.45 2138 |   -5.60 2121 |  Niagara
2379  Khalon Hudson             =  -1.05      112  |   -0.63 2331 |   -0.42 2110 |  -12.49 2699 |  Presbyterian
2380  Ethan Greenberg           =  -1.06      178  |   +0.41 1239 |   -1.47 2983 |   -5.74 2133 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Caden Harris              =  -1.06      156  |   -0.35 2039 |   -0.71 2404 |  -16.43 2915 |  North Ala.
2382  Clem Edomwonyin           =  -1.06      166  |   -0.85 2499 |   -0.21 1891 |   -5.52 2112 |  Drexel
2383  Tyler Thompson            =  -1.06      216  |   -1.06 2690 |   -0.00 1642 |  -12.45 2694 |  Montana
2384  Amari Jedkins             =  -1.06       84  |   -0.52 2228 |   -0.54 2236 |  -17.37 2951 |  Montana
2385  Lucius Gibson-Savadel     =  -1.06      257  |   -1.29 2846 |   +0.23 1383 |  -22.58 3106 |  UMES
2386  Colby Garland             =  -1.07      307  |   -0.55 2262 |   -0.52 2212 |   -1.94 1758 |  Georgia Tech
2387  Carson Vis                =  -1.07      317  |   +0.17 1502 |   -1.24 2851 |   -8.72 2383 |  UNI
2388  JR Jacobs                 =  -1.08      274  |   -0.28 1965 |   -0.80 2501 |   -8.90 2402 |  FDU
2389  Bastien Rieber            =  -1.08      317  |   -0.14 1813 |   -0.95 2656 |   -6.41 2184 |  Niagara
2390  Noah Shelby               =  -1.08      277  |   +0.53 1126 |   -1.61 3050 |   -5.18 2086 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Trey Pettigrew            =  -1.09      108  |   -1.11 2735 |   +0.02 1613 |  -12.58 2705 |  Morgan St.
2392  Carson Schwieger          =  -1.09      171  |   -0.74 2412 |   -0.35 2032 |   -1.67 1731 |  Tulane
2393  Kade Speckman             =  -1.09       88  |   -0.34 2027 |   -0.74 2445 |  -12.25 2677 |  Indiana St.
2394  Collin Kuhl               =  -1.09      194  |   +0.73  921 |   -1.82 3114 |  -21.74 3082 |  Stetson
2395  Samuel Shoptaw            =  -1.09      153  |   -0.52 2232 |   -0.57 2268 |   -1.79 1744 |  South Alabama
2396  Sam Donald                =  -1.09      328  |   +0.40 1255 |   -1.49 2995 |   -8.83 2394 |  Bellarmine
2397  Vinny Sigona              =  -1.09      215  |   -0.32 2004 |   -0.77 2479 |  -13.78 2778 |  Canisius
2398  Chris Walker              =  -1.09      273  |   -1.37 2889 |   +0.28 1324 |  -15.07 2850 |  Norfolk St.
2399  Jayden Cooper             =  -1.09      164  |   -1.93 3134 |   +0.84  715 |   -7.05 2240 |  ETSU
2400  Antoine Almuttar          =  -1.09      215  |   -0.37 2064 |   -0.73 2431 |  -11.32 2617 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Bencao Vungo              =  -1.10      302  |   -0.78 2449 |   -0.32 2007 |  -18.00 2974 |  Texas Southern
2402  Thomas Allard             =  -1.10      293  |   +0.50 1153 |   -1.60 3044 |   +0.74 1494 |  Penn St.
2403  Narit Chotikavanic        =  -1.10      223  |   -0.27 1959 |   -0.83 2522 |   -0.29 1594 |  SFA
2404  T'Johnn Brown             =  -1.10       95  |   -0.53 2242 |   -0.57 2273 |  -11.01 2600 |  UTRGV
2405  Trey Patterson            =  -1.10      184  |   -0.69 2377 |   -0.41 2100 |   -9.80 2491 |  Saint Peter's
2406  Chris Komin               =  -1.10      275  |   +0.75  904 |   -1.85 3123 |   -9.57 2462 |  Northern Ariz.
2407  Mohamed Diakite           =  -1.10      289  |   +0.09 1588 |   -1.19 2818 |  -10.27 2536 |  East Texas A&M
2408  TRE.BLASSINGAME           =  -1.10      186  |   -0.74 2413 |   -0.36 2054 |   -9.68 2473 |  William & Mary
2409  Kam Martin                =  -1.11      302  |   -0.40 2086 |   -0.71 2414 |   -6.29 2175 |  Denver
2410  Dusan Eric                =  -1.11       82  |   -1.14 2754 |   +0.04 1598 |  -12.00 2663 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Andre Wright Jr.          =  -1.11      341  |   -0.21 1894 |   -0.90 2612 |   -4.82 2046 |  Campbell
2412  Makhi Myles               =  -1.11      126  |   +1.04  660 |   -2.15 3176 |  -22.74 3110 |  Stetson
2413  Jalen Haynes              =  -1.11      131  |   -0.48 2183 |   -0.64 2340 |   -2.92 1861 |  Dayton
2414  Malik Johnson             =  -1.11       86  |   -0.14 1817 |   -0.97 2680 |  -15.62 2872 |  Idaho St.
2415  Anthony Finkley           =  -1.12      267  |   -0.59 2297 |   -0.52 2219 |   -4.86 2050 |  La Salle
2416  Vince Dawson III          =  -1.12      238  |   +0.11 1570 |   -1.22 2837 |  -10.26 2533 |  Morehead St.
2417  Tarris Bouie              =  -1.12      100  |   -0.86 2512 |   -0.25 1931 |   -2.01 1768 |  Alabama
2418  Jack Riley                =  -1.12      311  |   -0.76 2436 |   -0.36 2051 |  -10.58 2557 |  Western Ill.
2419  Treyvon Maddox            =  -1.12      129  |   -1.24 2812 |   +0.13 1497 |   -1.92 1754 |  UNCW
2420  RJ Taylor                 =  -1.12      251  |   -0.05 1721 |   -1.07 2745 |  -18.21 2982 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Aidan Braccia             =  -1.12       95  |   -0.49 2198 |   -0.63 2331 |   -4.38 2005 |  San Francisco
2422  Mooda Gittens             =  -1.12      132  |   -0.37 2061 |   -0.76 2453 |   -9.08 2419 |  Sacred Heart
2423  Damarion Bonds            =  -1.12      185  |   -0.90 2551 |   -0.22 1904 |  -20.09 3048 |  Alabama St.
2424  Eli DeLaurier             =  -1.13      160  |   -0.13 1805 |   -1.00 2702 |   -5.07 2073 |  East Carolina
2425  Eddrin Bronson            =  -1.13      198  |   -0.76 2438 |   -0.37 2064 |   -5.83 2146 |  The Citadel
2426  Caleb Zhu                 =  -1.13      135  |   -1.12 2740 |   -0.01 1648 |   -9.29 2437 |  Elon
2427  Ralfs Rudusans            =  -1.13      107  |   -1.04 2676 |   -0.09 1737 |   -8.58 2374 |  Lehigh
2428  Jasiah Cannady            =  -1.13      291  |   -1.59 3006 |   +0.45 1108 |   -3.72 1939 |  UMass Lowell
2429  Kaiden Myers              =  -1.14       89  |   -0.40 2094 |   -0.74 2437 |   -6.39 2182 |  Rice
2430  Jaevian Alston            =  -1.14      104  |   -0.30 1992 |   -0.83 2528 |  -12.62 2707 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Kevin de Kovachich        =  -1.14       82  |   -1.16 2762 |   +0.02 1617 |   -8.75 2388 |  Middle Tenn.
2432  Cam McDaniels             =  -1.14      186  |   -0.05 1713 |   -1.10 2768 |   +2.56 1340 |  UTEP
2433  Johann Pautsch            =  -1.14      134  |   -0.43 2128 |   -0.71 2409 |  -12.83 2721 |  Southern Ind.
2434  Nasir Mann                =  -1.14      416  |   +1.19  572 |   -2.34 3202 |   -7.90 2316 |  Queens (NC)
2435  Will Davies               =  -1.15      387  |   +1.07  645 |   -2.21 3184 |   -4.90 2055 |  Vermont
2436  Mathok Majok              =  -1.15      128  |   -0.44 2134 |   -0.71 2413 |   -9.23 2429 |  Charleston So.
2437  Zion Sensley              =  -1.15      377  |   -0.30 1984 |   -0.85 2537 |   -1.58 1722 |  LMU (CA)
2438  Ben Tweedy                =  -1.15      197  |   -0.77 2448 |   -0.38 2075 |   -8.35 2348 |  Manhattan
2439  Daeshun Ruffin            =  -1.15      159  |   -1.82 3093 |   +0.67  876 |  -24.97 3148 |  Jackson St.
2440  Yuto Yamanouchi-Williams  =  -1.15      131  |   -1.17 2769 |   +0.02 1618 |  -12.80 2719 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  DJ Shine                  =  -1.15      247  |   -0.69 2378 |   -0.46 2154 |   -8.73 2386 |  West Florida
2442  Josh Townley-Thomas       =  -1.15      185  |   -0.57 2275 |   -0.59 2292 |   -6.78 2213 |  South Dakota
2443  Jalyke Gaines-Wyatt       =  -1.16      398  |   -0.15 1840 |   -1.00 2703 |   -6.92 2230 |  Southern Miss.
2444  Xander Alarie             =  -1.16      156  |   -1.40 2909 |   +0.24 1368 |   -7.08 2243 |  Bradley
2445  Tim Walker                =  -1.16      210  |   -1.53 2976 |   +0.37 1197 |   -7.64 2298 |  New Haven
2446  Melian Martinez           =  -1.16       90  |   -0.64 2339 |   -0.52 2214 |  -21.47 3073 |  Bethune-Cookman
2447  MJ Russell                =  -1.16      189  |   -0.46 2157 |   -0.71 2403 |   -2.56 1831 |  SFA
2448  Cooper Kesler             =  -1.16      324  |   -0.47 2171 |   -0.70 2393 |   -5.55 2115 |  Lafayette
2449  Isaac Johnson             =  -1.16      144  |   -0.94 2581 |   -0.23 1908 |   -7.17 2250 |  Manhattan
2450  Camaren Sparrow           =  -1.16      296  |   -1.56 2995 |   +0.39 1166 |  -15.67 2875 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Rashawn Inglemon          =  -1.17      350  |   +1.25  530 |   -2.42 3214 |   -4.22 1986 |  Campbell
2452  Donovan Rakotonanahary    =  -1.17      195  |   -0.47 2173 |   -0.70 2398 |   -7.70 2303 |  Northern Ky.
2453  Kevin Kearney             =  -1.17      133  |   -0.35 2036 |   -0.82 2518 |  -12.89 2726 |  Manhattan
2454  Hunter Te Ratana          =  -1.17      174  |   -1.11 2737 |   -0.06 1708 |  -18.40 2988 |  Mercyhurst
2455  Junior Sileu              =  -1.17       97  |   -1.06 2694 |   -0.11 1773 |  -18.92 3010 |  Nicholls
2456  Jacob Hogarth             =  -1.18      135  |   -0.57 2281 |   -0.60 2306 |   -4.87 2051 |  James Madison
2457  Jeremiah Hammond          =  -1.18      169  |   +0.15 1530 |   -1.32 2895 |  -11.62 2634 |  Northern Colo.
2458  David Simonovic           =  -1.18      202  |   +0.16 1515 |   -1.34 2907 |   -6.22 2172 |  Drexel
2459  Nedas Cholevinskas        =  -1.18       90  |   -0.47 2180 |   -0.71 2405 |  -12.18 2671 |  Quinnipiac
2460  Drew Haffner              =  -1.18      132  |   -0.42 2118 |   -0.76 2460 |   -8.79 2392 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Omer Mayer                =  -1.18      150  |   -1.87 3108 |   +0.68  867 |   -3.46 1910 |  Purdue
2462  DJ Dudley                 =  -1.19      221  |   -1.53 2977 |   +0.34 1238 |  -11.05 2603 |  New Mexico St.
2463  Clayton Mpiana            =  -1.19      144  |   -0.67 2365 |   -0.52 2213 |  -16.07 2892 |  Montana
2464  Rich Barron               =  -1.19      141  |   -0.99 2628 |   -0.20 1884 |  -10.22 2529 |  Toledo
2465  Alessio Calamita          =  -1.19      144  |   -1.09 2720 |   -0.10 1753 |   -6.95 2233 |  Indiana St.
2466  Andre Ngomabie            =  -1.19      136  |   -0.68 2366 |   -0.52 2216 |   -8.31 2345 |  South Carolina St.
2467  Rollie Castineyra         =  -1.19       83  |   -1.52 2969 |   +0.32 1259 |   -8.89 2401 |  Massachusetts
2468  Quincy Allen              =  -1.20      262  |   +0.04 1643 |   -1.23 2840 |  -13.01 2736 |  Southeastern La.
2469  Donovan Hunter            =  -1.20      155  |   -0.43 2121 |   -0.77 2472 |  -14.21 2808 |  Southern Ind.
2470  Raúl Villar               =  -1.20      233  |   -0.31 1997 |   -0.89 2597 |   -9.34 2441 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Kellen Robinson           =  -1.20      127  |   -1.04 2675 |   -0.15 1818 |  -10.98 2595 |  Lindenwood
2472  Harrison Pickett          =  -1.20      121  |   -1.63 3031 |   +0.43 1130 |  -34.96 3223 |  Ark.-Pine Bluff
2473  Jordyn Buchanan           =  -1.20      184  |   -1.21 2794 |   +0.01 1619 |   -4.55 2019 |  East Carolina
2474  JJ Gray                   =  -1.20      189  |   +0.24 1431 |   -1.44 2968 |  -11.37 2619 |  Long Beach St.
2475  Alijah Curry              =  -1.20       89  |   -2.36 3193 |   +1.16  483 |  -13.80 2780 |  Jacksonville St.
2476  Deion Ware                =  -1.20      112  |   -0.22 1902 |   -0.99 2689 |  -16.07 2893 |  Louisiana
2477  Uchenna Amene             =  -1.20       90  |   -0.95 2589 |   -0.26 1937 |  -13.32 2754 |  Central Mich.
2478  Davis Kern                =  -1.21      253  |   +0.21 1456 |   -1.42 2955 |   +0.69 1497 |  South Dakota St.
2479  Timeo Pons                =  -1.21      201  |   +0.56 1093 |   -1.77 3101 |   -7.93 2319 |  Abilene Christian
2480  RJ Smith                  =  -1.21      173  |   -1.59 3007 |   +0.38 1190 |   -7.91 2317 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Stef van Bussel           =  -1.21      211  |   -0.60 2298 |   -0.62 2323 |   -5.97 2153 |  South Dakota
2482  Max Green                 =  -1.22      228  |   -0.98 2626 |   -0.23 1912 |   -2.34 1807 |  Col. of Charleston
2483  Travelle Bryson           =  -1.22      150  |   -0.43 2126 |   -0.78 2488 |  -12.63 2711 |  Western Caro.
2484  Shadrak Lasu              =  -1.22      147  |   -1.49 2955 |   +0.27 1336 |  -11.44 2621 |  Eastern Ky.
2485  Christian Henry           =  -1.22      195  |   -0.71 2390 |   -0.51 2207 |   -4.99 2064 |  Kent St.
2486  Braden Housley            =  -1.22      230  |   -0.36 2056 |   -0.86 2550 |   -3.61 1929 |  Utah Valley
2487  Dylan Godfrey             =  -1.22      243  |   -0.26 1951 |   -0.96 2671 |   -5.20 2088 |  Binghamton
2488  Isaiah Campbell-Finch     =  -1.22      136  |   -0.23 1916 |   -1.00 2699 |   -7.59 2290 |  Samford
2489  RChaun King               =  -1.22      140  |   -1.10 2733 |   -0.12 1780 |  -25.17 3151 |  Southern U.
2490  Mykolaus Ivanauskas       =  -1.23      125  |   -0.81 2473 |   -0.42 2108 |   -4.17 1979 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Kjay Bradley              =  -1.23      263  |   -0.72 2397 |   -0.51 2205 |   -0.91 1642 |  CSU Bakersfield
2492  Manasseh Stackhouse       =  -1.23      220  |   -0.63 2330 |   -0.60 2302 |   -3.96 1956 |  IU Indy
2493  Alexander Lesburt Jr.     =  -1.23      361  |   -0.88 2527 |   -0.35 2035 |   -5.59 2120 |  Merrimack
2494  Bobby Cannon              =  -1.23      184  |   -1.05 2685 |   -0.18 1854 |  -23.97 3132 |  Alcorn
2495  Eric Mejia                =  -1.23      112  |   -0.86 2509 |   -0.37 2071 |  -10.04 2515 |  Fairfield
2496  Isaiah Barganier          =  -1.23      124  |   -1.23 2804 |   +0.00 1638 |  -23.50 3122 |  Alabama St.
2497  Gage Howard               =  -1.23      144  |   -0.89 2540 |   -0.34 2024 |  -13.97 2798 |  Loyola Maryland
2498  Jean Paul Ndong           =  -1.23      109  |   -0.87 2518 |   -0.37 2059 |  -15.03 2847 |  UMBC
2499  Niko Abusara              =  -1.24      154  |   +0.06 1617 |   -1.30 2879 |   -7.95 2322 |  Dartmouth
2500  Ja'Caiden Cone            =  -1.24      100  |   -0.60 2301 |   -0.64 2342 |  -11.27 2614 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Brady Shoulders           =  -1.24      311  |   -0.06 1733 |   -1.18 2809 |  -10.47 2550 |  Mercer
2502  Jinup Dobuol              =  -1.24      132  |   -1.93 3132 |   +0.68  866 |  -15.55 2870 |  Monmouth
2503  David Simon               =  -1.24      129  |   -0.63 2327 |   -0.62 2318 |  -18.36 2986 |  West Ga.
2504  Fidel Rotta               =  -1.24      217  |   -0.20 1883 |   -1.05 2736 |   -8.85 2395 |  Niagara
2505  Jaylen Curry              =  -1.24      266  |   -0.79 2455 |   -0.46 2155 |   +4.66 1142 |  Virginia Tech
2506  Lureon Walker             =  -1.25       94  |   -1.46 2943 |   +0.21 1400 |  -17.61 2959 |  Monmouth
2507  Nehemiah Turner           =  -1.25      125  |   -0.88 2526 |   -0.37 2063 |  -14.81 2837 |  Jacksonville
2508  Alex Cotton               =  -1.25      261  |   -1.54 2984 |   +0.30 1291 |   -4.53 2014 |  Howard
2509  Thiago Sucatzky           =  -1.25      191  |   +0.03 1648 |   -1.29 2874 |  -22.02 3091 |  Stetson
2510  William Kassi             =  -1.25      138  |   +0.02 1662 |   -1.27 2866 |  -22.04 3093 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Ryan Bewley               =  -1.26      167  |   -0.90 2547 |   -0.36 2050 |  -15.04 2849 |  LIU
2512  Dionjahe Thomas           =  -1.26      109  |   -0.95 2597 |   -0.31 1996 |  -15.37 2862 |  Northwestern St.
2513  Kaleb Siler               =  -1.26      173  |   -1.41 2914 |   +0.15 1473 |   -6.01 2161 |  Middle Tenn.
2514  Hunter Vaughn             =  -1.26      175  |   -1.20 2788 |   -0.06 1707 |   -9.15 2423 |  Western Ill.
2515  Dylan Rowe                =  -1.26      149  |   -0.13 1807 |   -1.13 2790 |  -10.28 2537 |  Missouri St.
2516  Hayden Wood               =  -1.26      204  |   +0.08 1591 |   -1.34 2911 |  -12.37 2687 |  Jacksonville
2517  Cameron Wallace           =  -1.26      262  |   +0.01 1668 |   -1.27 2867 |   -7.90 2315 |  Southern Miss.
2518  Jace Posey                =  -1.26      243  |   +0.36 1303 |   -1.62 3051 |   -6.86 2223 |  UTRGV
2519  Amare Hereford            =  -1.27      326  |   +0.30 1359 |   -1.57 3032 |  -14.33 2816 |  Milwaukee
2520  Tycen McDaniels           =  -1.27      205  |   -0.75 2429 |   -0.52 2215 |   -7.49 2278 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Carl Parrish              =  -1.27      330  |   -0.08 1758 |   -1.19 2815 |   -8.36 2350 |  Presbyterian
2522  Richie Rosa               =  -1.27      149  |   -1.33 2872 |   +0.06 1570 |  -18.47 2992 |  Rider
2523  Kyle Marshall             =  -1.27      119  |   -0.82 2485 |   -0.45 2143 |  -17.39 2954 |  Bucknell
2524  Naas Cunningham           =  -1.28      253  |   -0.51 2221 |   -0.76 2464 |   -7.71 2304 |  Jacksonville St.
2525  Jordan Gabriel            =  -1.28      207  |   -1.01 2649 |   -0.26 1944 |   -5.02 2068 |  Marist
2526  Oswin Erhunmwunse         =  -1.28      136  |   -1.00 2637 |   -0.28 1965 |   -1.36 1696 |  Creighton
2527  Delyle Williams           =  -1.28      163  |   -0.40 2098 |   -0.88 2583 |  -19.10 3014 |  Jackson St.
2528  Robert Davis Jr.          =  -1.29      222  |   +0.08 1597 |   -1.37 2926 |   -9.81 2493 |  Troy
2529  Will Mortimore            =  -1.29      127  |   +0.07 1609 |   -1.36 2921 |   -7.54 2284 |  Col. of Charleston
2530  Kam Sanders               =  -1.29      346  |   +0.52 1135 |   -1.82 3113 |   -4.53 2015 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Iverson King              =  -1.30      156  |   -0.33 2022 |   -0.96 2672 |  -10.86 2587 |  Presbyterian
2532  Jerry Guerrero            =  -1.30      131  |   +0.19 1491 |   -1.49 2988 |  -15.09 2853 |  Canisius
2533  Zoumana Traore            =  -1.30      253  |   -2.81 3224 |   +1.51  285 |   -7.87 2311 |  New Haven
2534  Lucas Scroggins           =  -1.30      149  |   -0.75 2425 |   -0.55 2248 |   -1.91 1753 |  UIC
2535  Rich Brisco               =  -1.30      290  |   -1.04 2677 |   -0.26 1940 |  -16.10 2896 |  Rider
2536  Zion Pipkin               =  -1.30      220  |   -1.25 2826 |   -0.05 1692 |   -9.82 2495 |  Sam Houston
2537  Clayton Everett, Jr       =  -1.31      102  |   -1.10 2728 |   -0.21 1887 |  -12.21 2674 |  South Carolina St.
2538  Mazi Mosley               =  -1.31      323  |   -0.88 2524 |   -0.43 2123 |   -1.92 1756 |  LMU (CA)
2539  Kenyon Goodin             =  -1.32      294  |   -1.02 2652 |   -0.30 1991 |   -9.55 2461 |  Bellarmine
2540  Josh Scott                =  -1.32      218  |   -0.56 2269 |   -0.76 2465 |  -11.32 2616 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Isaac Ondekane            =  -1.32      183  |   +0.14 1537 |   -1.46 2977 |  -14.20 2807 |  Omaha
2542  Tyler Weaver              =  -1.32      113  |   -0.70 2387 |   -0.62 2326 |   -8.22 2341 |  Utah Valley
2543  Bobby Montgomery Jr.      =  -1.33      213  |   -1.84 3101 |   +0.51 1035 |   -7.15 2246 |  Binghamton
2544  Seifeldin Hendawy         =  -1.33      260  |   -0.32 2005 |   -1.01 2708 |   -8.94 2407 |  Winthrop
2545  Zion Wilburn              =  -1.33      126  |   -0.64 2333 |   -0.69 2391 |   -2.33 1804 |  Georgia St.
2546  Jonny Jordan Jr.          =  -1.33      244  |   -0.90 2549 |   -0.43 2117 |  -11.95 2657 |  Omaha
2547  Steele Venters            =  -1.33      252  |   +0.49 1162 |   -1.82 3115 |   -0.40 1600 |  Washington
2548  Wilguens Junior Exacte    =  -1.34      301  |   -0.83 2488 |   -0.51 2204 |   -8.52 2366 |  Mount St. Mary's
2549  Rokas Zilys               =  -1.34      184  |   -0.11 1791 |   -1.24 2844 |   -5.12 2076 |  VMI
2550  David Castillo            =  -1.35      253  |   -0.45 2147 |   -0.90 2610 |   +0.95 1472 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Cam Lowe                  =  -1.35      275  |   +1.47  407 |   -2.82 3231 |   -9.27 2432 |  Wofford
2552  Omer Hamama               =  -1.35      145  |   -0.59 2295 |   -0.76 2454 |  -12.39 2688 |  Eastern Ky.
2553  Brandon Arnold            =  -1.35      118  |   -1.38 2894 |   +0.03 1604 |   -9.83 2497 |  Marist
2554  Devin Brown               =  -1.35      137  |   -1.58 3004 |   +0.23 1381 |  -13.13 2745 |  Alabama A&M
2555  Aidan Losiewicz           =  -1.35      132  |   -0.17 1863 |   -1.18 2807 |  -10.24 2531 |  New Haven
2556  Gustav Knudsen            =  -1.35      307  |   -1.67 3049 |   +0.32 1269 |   -0.52 1616 |  San Francisco
2557  Bryce Eaton               =  -1.35      257  |   -1.93 3135 |   +0.58  972 |   -8.51 2364 |  Saint Peter's
2558  Tyler McKinley            =  -1.35      117  |   -1.07 2705 |   -0.28 1966 |   -2.66 1837 |  Charlotte
2559  Mason Blackwood           =  -1.36      134  |   -0.52 2223 |   -0.84 2531 |   -4.71 2039 |  St. Bonaventure
2560  Reece Robinson            =  -1.36      166  |   -0.25 1939 |   -1.11 2780 |   -5.64 2124 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Torrey Brooks Jr          =  -1.36      194  |   -0.48 2189 |   -0.88 2579 |  -12.40 2689 |  Monmouth
2562  DeAndre Lewis             =  -1.36      162  |   -0.63 2332 |   -0.72 2430 |   -9.35 2442 |  Purdue Fort Wayne
2563  Courtney Wallace          =  -1.36      263  |   -1.46 2946 |   +0.10 1527 |   -7.95 2321 |  Yale
2564  Maguire Mitchell          =  -1.36      268  |   -1.53 2974 |   +0.17 1456 |   -5.38 2104 |  Indiana St.
2565  O'Marion Harvey           =  -1.36      125  |   -0.53 2240 |   -0.83 2527 |  -16.36 2912 |  Monmouth
2566  Evan Haywood              =  -1.36      272  |   +0.27 1386 |   -1.63 3057 |   -1.36 1698 |  Pepperdine
2567  Malik Olafioye            =  -1.36      154  |   -1.04 2678 |   -0.32 2006 |  -14.87 2839 |  Chicago St.
2568  Darius Kane               =  -1.37      231  |   -1.25 2823 |   -0.11 1774 |  -16.13 2900 |  N.C. Central
2569  Erik Oliver-Bush          =  -1.37      264  |   -2.81 3225 |   +1.45  323 |   -6.86 2222 |  New Hampshire
2570  Benjamin Thornbrue        =  -1.37      192  |   -1.05 2689 |   -0.32 2008 |   -8.77 2390 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Ashton Walker             =  -1.38      273  |   -1.06 2693 |   -0.31 2002 |  -13.16 2746 |  Monmouth
2572  Jalen Harper              =  -1.38      104  |   -0.51 2219 |   -0.86 2562 |   +0.31 1548 |  Rhode Island
2573  Ayuba Bryant Jr.          =  -1.38      225  |   -0.99 2631 |   -0.39 2089 |   -9.50 2457 |  North Florida
2574  Gus Etchison              =  -1.38      265  |   +0.08 1590 |   -1.47 2978 |   -5.38 2103 |  IU Indy
2575  Melvin Bell Jr.           =  -1.39      347  |   +0.46 1203 |   -1.85 3120 |   -9.29 2436 |  North Dakota St.
2576  Jamil Miller              =  -1.39      312  |   -0.92 2562 |   -0.47 2166 |  -12.00 2662 |  Eastern Wash.
2577  Justin McCarter           =  -1.39      183  |   +0.04 1641 |   -1.43 2958 |  -10.14 2521 |  Eastern Ky.
2578  Anastasios Rozakeas       =  -1.39      140  |   -1.79 3081 |   +0.40 1157 |  -11.74 2648 |  Mount St. Mary's
2579  Edir Ortiz                =  -1.39      206  |   -0.24 1933 |   -1.15 2794 |   -9.94 2508 |  Purdue Fort Wayne
2580  Alex Doyle                =  -1.39      138  |   -0.44 2136 |   -0.95 2667 |  -22.60 3107 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Jordan Cain               =  -1.39      111  |   -1.90 3120 |   +0.51 1043 |  -13.85 2784 |  Western Ill.
2582  Max Frazier               =  -1.39      300  |   -1.41 2915 |   +0.02 1614 |  -11.73 2647 |  Hampton
2583  Max Langenfeld            =  -1.40      264  |   -0.09 1768 |   -1.31 2886 |   -3.30 1895 |  Evansville
2584  Jordan Briggs             =  -1.40      185  |   -1.05 2686 |   -0.35 2033 |  -16.69 2929 |  Detroit Mercy
2585  Dani Pounds               =  -1.40      153  |   -1.77 3070 |   +0.37 1198 |  -12.95 2729 |  Louisiana
2586  Jayden Wright             =  -1.40      232  |   -0.50 2205 |   -0.90 2614 |  -16.58 2923 |  Eastern Ill.
2587  Truman Byrne              =  -1.40      233  |   -0.37 2066 |   -1.03 2728 |  -13.64 2772 |  Lipscomb
2588  Daniil Glazkov            =  -1.41      113  |   -1.41 2912 |   +0.00 1639 |  -13.93 2794 |  Vermont
2589  Reece Hagy                =  -1.41      100  |   -1.02 2655 |   -0.39 2086 |  -11.66 2641 |  IU Indy
2590  Thomas Ndong              =  -1.41      110  |   -0.25 1943 |   -1.16 2796 |   -2.97 1864 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Dylan Sanders             =  -1.41      192  |   -0.13 1806 |   -1.28 2873 |  -16.11 2898 |  Southern Utah
2592  Daquan Davis              =  -1.41      394  |   -1.24 2807 |   -0.17 1842 |  -12.71 2715 |  LIU
2593  Deshawn Jean-Charles      =  -1.41      180  |   -0.54 2248 |   -0.88 2581 |  -14.71 2833 |  LIU
2594  Cameron Brown             =  -1.41      114  |   -0.60 2299 |   -0.82 2517 |  -14.42 2820 |  Little Rock
2595  Antonio Shannon           =  -1.42      220  |   -0.05 1722 |   -1.37 2923 |   -8.62 2379 |  Grambling
2596  Sean Stewart              =  -1.42       87  |   -0.43 2127 |   -0.99 2694 |   -4.14 1973 |  Oregon
2597  Treysen Eaglestaff        =  -1.42      200  |   -0.09 1769 |   -1.33 2906 |   -9.45 2456 |  UC San Diego
2598  Daivion Traylor           =  -1.42      238  |   -0.42 2111 |   -1.01 2706 |  -13.11 2743 |  Western Ill.
2599  Mekhi Connor              =  -1.43      203  |   -1.56 2991 |   +0.13 1491 |  -15.97 2887 |  UIW
2600  Joao Panzo                =  -1.43       95  |   -1.67 3048 |   +0.24 1364 |  -10.10 2518 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Miikka Muurinen           =  -1.43      202  |   -0.19 1877 |   -1.24 2846 |   +5.63 1045 |  Arkansas
2602  Ryan Abelman              =  -1.43      259  |   +0.82  849 |   -2.25 3188 |  -10.52 2555 |  Northern Ariz.
2603  Jerry Ashley Jr.          =  -1.43      251  |   -0.93 2579 |   -0.49 2191 |   -9.64 2469 |  Navy
2604  Greyson Uelmen            =  -1.43      301  |   +0.47 1192 |   -1.90 3137 |   -9.41 2449 |  UNI
2605  Ahmed Nedal Abdelrahman   =  -1.43      185  |   -0.12 1800 |   -1.31 2891 |  -20.52 3053 |  Texas Southern
2606  Joshua Ingram             =  -1.43      244  |   -0.57 2276 |   -0.87 2563 |   -4.03 1964 |  Lehigh
2607  Willan Marie-Anais        =  -1.43      184  |   -0.72 2398 |   -0.71 2411 |   -8.04 2327 |  Abilene Christian
2608  Miles Goodman             =  -1.43      101  |   -0.76 2439 |   -0.67 2369 |  -12.20 2672 |  UT Arlington
2609  Noah Amenhauser           =  -1.43      215  |   +0.35 1315 |   -1.78 3106 |  -10.65 2563 |  Long Beach St.
2610  Marcos Gonzales           =  -1.44       87  |   -0.05 1720 |   -1.38 2939 |  -16.68 2927 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Jayden Thomas             =  -1.44      155  |   -0.10 1790 |   -1.33 2904 |  -17.72 2966 |  UIW
2612  Vophcy Prophete           =  -1.44      164  |   -0.49 2199 |   -0.95 2663 |  -13.45 2760 |  FDU
2613  Spencer Elliott           =  -1.44      130  |   -1.11 2734 |   -0.33 2020 |   -3.66 1934 |  UNCW
2614  Always Wright             =  -1.44      135  |   -0.02 1692 |   -1.43 2956 |  -11.91 2654 |  UTRGV
2615  Miles Klapper             =  -1.45      299  |   +0.14 1533 |   -1.59 3040 |   -5.98 2155 |  Idaho
2616  Noah Collier              =  -1.45      267  |   -0.19 1878 |   -1.26 2860 |   -5.26 2093 |  La Salle
2617  Marcus Banks              =  -1.45      259  |   -0.59 2293 |   -0.86 2547 |   -8.17 2334 |  The Citadel
2618  Isaiah Alexander          =  -1.45      229  |   -0.46 2167 |   -0.99 2688 |   -7.89 2314 |  West Florida
2619  Macarhy Morris            =  -1.45      298  |   -0.53 2246 |   -0.92 2630 |  -12.45 2692 |  Idaho St.
2620  Isaiah Vick               =  -1.45      216  |   -1.79 3076 |   +0.34 1244 |  -11.65 2640 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Zach Matulu               =  -1.45      271  |   -0.51 2213 |   -0.95 2659 |   -9.31 2439 |  UAlbany
2622  N'famara Dabo             =  -1.46      302  |   -1.01 2648 |   -0.45 2142 |   -4.38 2004 |  Brown
2623  Chip Brunt                =  -1.46      100  |   -1.25 2816 |   -0.22 1903 |  -23.66 3125 |  Jackson St.
2624  Josiah Davis              =  -1.47      298  |   -0.99 2630 |   -0.48 2179 |   -5.74 2134 |  CSUN
2625  Trey Moss                 =  -1.47      201  |   +0.10 1576 |   -1.57 3031 |   -7.29 2257 |  La Salle
2626  Josh Akpovwa              =  -1.47      115  |   -1.44 2927 |   -0.03 1673 |  -26.38 3173 |  Texas Southern
2627  Ylan Esso Essis           =  -1.47      225  |   -0.80 2467 |   -0.67 2368 |   -3.43 1906 |  UC Davis
2628  Ebenezer Ogoh             =  -1.47       96  |   -0.70 2383 |   -0.78 2481 |  -24.95 3147 |  UMES
2629  Mikkel Tyne               =  -1.47      199  |   -0.35 2034 |   -1.12 2787 |   -7.04 2237 |  Buffalo
2630  Brandon McCreesh          =  -1.47      297  |   -1.32 2867 |   -0.15 1821 |  -15.90 2882 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Xander Wedlow             =  -1.47      128  |   -1.37 2893 |   -0.10 1751 |  -19.75 3033 |  Texas Southern
2632  Declan Ryan               =  -1.47      105  |   -1.00 2642 |   -0.47 2165 |  -15.55 2869 |  Holy Cross
2633  JT Rock                   =  -1.48       85  |   -0.69 2375 |   -0.79 2490 |  -14.42 2819 |  Kansas St.
2634  Langston Hackworth        =  -1.48      102  |   -0.63 2329 |   -0.85 2535 |  -16.33 2910 |  Presbyterian
2635  Marcus Wilson             =  -1.48      198  |   -0.87 2519 |   -0.61 2312 |  -12.53 2702 |  Sacramento St.
2636  Carson Smith              =  -1.48      111  |   +0.37 1293 |   -1.85 3122 |  -16.34 2911 |  North Dakota St.
2637  Jermaurhiyun Anderson     =  -1.48      103  |   -1.58 3003 |   +0.10 1537 |  -13.65 2773 |  UNC Asheville
2638  Jaelyn Lee                =  -1.49      161  |   -0.17 1857 |   -1.32 2892 |  -23.15 3114 |  Prairie View
2639  Jalen Kampen              =  -1.49      196  |   -0.29 1974 |   -1.20 2821 |  -10.97 2594 |  Central Mich.
2640  Alex Kazanecki            =  -1.49      111  |   -0.93 2580 |   -0.55 2253 |   -8.30 2344 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Ladji Dembele             =  -1.49      182  |   +0.08 1599 |   -1.57 3029 |   -9.77 2488 |  Washington St.
2642  Stephen Osei              =  -1.49      103  |   -0.88 2529 |   -0.61 2315 |  -21.42 3071 |  Monmouth
2643  Ethan Duncan              =  -1.49      201  |   -0.50 2206 |   -0.99 2697 |   -5.96 2151 |  California Baptist
2644  Ashton Williamson         =  -1.49      135  |   -0.85 2498 |   -0.65 2350 |  -12.94 2728 |  Purdue Fort Wayne
2645  Alex Bruskotter           =  -1.49      148  |   -1.48 2954 |   -0.02 1650 |  -15.09 2852 |  Cleveland St.
2646  Ziyade Ndancky            =  -1.50      210  |   -0.59 2291 |   -0.91 2624 |  -18.10 2977 |  ULM
2647  Vasean Allette            =  -1.50      231  |   -1.05 2688 |   -0.45 2140 |  -14.07 2800 |  LIU
2648  Daniel Thomas             =  -1.50      285  |   -0.67 2359 |   -0.83 2525 |   -9.38 2447 |  UNC Asheville
2649  Dalman Alexander          =  -1.50      187  |   -1.20 2789 |   -0.30 1984 |  -12.79 2718 |  Morehead St.
2650  Andrew Alia               =  -1.50      258  |   +0.05 1630 |   -1.55 3022 |   -3.00 1870 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Robert Hinton             =  -1.50      284  |   -0.68 2371 |   -0.82 2515 |  -10.83 2580 |  Harvard
2652  Jaelon Germany            =  -1.50      284  |   -1.35 2886 |   -0.15 1817 |  -10.84 2582 |  Holy Cross
2653  Joven Dulay               =  -1.51      128  |   +0.35 1314 |   -1.85 3125 |  -14.24 2811 |  Idaho St.
2654  Ace Flagg                 =  -1.51      311  |   -1.30 2856 |   -0.21 1888 |   -9.01 2414 |  Maine
2655  DJ Daniel                 =  -1.51      148  |   -0.71 2391 |   -0.80 2502 |  -12.27 2679 |  Gardner-Webb
2656  Connor Sevilla            =  -1.51      187  |   -0.92 2574 |   -0.58 2289 |   -1.27 1681 |  UC Davis
2657  Malachi Brown             =  -1.51      213  |   -1.22 2800 |   -0.29 1976 |  -12.28 2681 |  Western Caro.
2658  Carl Thompson III         =  -1.51      172  |   -0.87 2515 |   -0.64 2346 |  -10.05 2517 |  Purdue Fort Wayne
2659  Corey Caulker             =  -1.51      243  |   -0.75 2428 |   -0.76 2458 |   -4.62 2029 |  FIU
2660  Davee Flowers             =  -1.51      166  |   -0.20 1889 |   -1.31 2888 |  -15.65 2873 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Ace Talbert               =  -1.51      185  |   -0.75 2431 |   -0.76 2457 |  -14.07 2801 |  Gardner-Webb
2662  John Broom                =  -1.51      322  |   +1.43  427 |   -2.94 3234 |   -4.70 2038 |  Vermont
2663  Delang Muon               =  -1.52      215  |   -1.10 2726 |   -0.42 2105 |   -1.23 1673 |  Arkansas St.
2664  Yanis Ndjonga             =  -1.52      279  |   -0.77 2446 |   -0.76 2451 |  -12.35 2685 |  Southeastern La.
2665  Garrett Shoemaker         =  -1.52      264  |   +0.33 1330 |   -1.86 3126 |  -13.76 2777 |  Southeastern La.
2666  Arius Alijosius           =  -1.52      256  |   -1.94 3137 |   +0.42 1140 |  -11.09 2608 |  Holy Cross
2667  Nasir Whitlock            =  -1.53      247  |   -1.05 2682 |   -0.48 2178 |   -1.46 1709 |  Georgia Tech
2668  Cole Kirouac              =  -1.53      137  |   -1.43 2925 |   -0.09 1745 |   -4.06 1966 |  Georgia Tech
2669  Lyndell Buckingham Jr.    =  -1.53      130  |   -0.46 2166 |   -1.07 2746 |  -19.59 3028 |  Jacksonville
2670  Doyel Cockrill III        =  -1.53      272  |   -0.81 2474 |   -0.72 2425 |  -12.61 2706 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Levi Beckwith             =  -1.53      198  |   -1.09 2718 |   -0.45 2139 |  -23.87 3130 |  UMES
2672  Dennis Evans              =  -1.54      132  |   -0.93 2576 |   -0.61 2313 |   +4.98 1114 |  Oregon St.
2673  Matar Diop                =  -1.54       96  |   -1.10 2729 |   -0.44 2126 |  -21.37 3070 |  Lindenwood
2674  K'Jei Parker              =  -1.54      160  |   -1.58 3005 |   +0.04 1585 |   -9.24 2430 |  Ball St.
2675  Sean Griffin              =  -1.54      143  |   -0.81 2475 |   -0.73 2435 |  -13.51 2764 |  Navy
2676  Makai Kvamme              =  -1.54      356  |   -0.48 2186 |   -1.07 2744 |  -10.79 2574 |  Western Ill.
2677  EJ Smith                  =  -1.55      140  |   -0.00 1678 |   -1.54 3019 |  -14.37 2817 |  Presbyterian
2678  Mark Brown                =  -1.55      237  |   -0.14 1820 |   -1.41 2950 |  -13.47 2761 |  Utah Tech
2679  Mobi Ikegwuruka           =  -1.55      150  |   -0.50 2202 |   -1.06 2738 |  -11.10 2610 |  Troy
2680  Lucas Sekasi              =  -1.56      311  |   -0.90 2553 |   -0.65 2354 |   -7.68 2301 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Darrion Baker             =  -1.56      180  |   -1.29 2844 |   -0.27 1954 |  -10.45 2548 |  SIUE
2682  Parby Kabamba             =  -1.56      109  |   -0.66 2350 |   -0.90 2607 |  -13.67 2774 |  Radford
2683  Jaylen Peterson           =  -1.56      322  |   -0.89 2543 |   -0.67 2366 |   -9.77 2484 |  Presbyterian
2684  Karmani Gregory           =  -1.56      304  |   -1.29 2852 |   -0.27 1950 |   -5.27 2094 |  Indiana St.
2685  Max Iversen               =  -1.57      386  |   +0.89  784 |   -2.46 3218 |   -8.89 2399 |  North Dakota St.
2686  Cameron Simpson           =  -1.57      129  |   -0.72 2395 |   -0.85 2538 |  -17.98 2972 |  Nicholls
2687  Luke Hunger               =  -1.57      200  |   -0.20 1888 |   -1.37 2925 |   +1.00 1469 |  Boston College
2688  Cam Gillus                =  -1.57      344  |   -2.27 3181 |   +0.70  857 |   -3.45 1909 |  Howard
2689  Jamari Piercy             =  -1.57      219  |   -1.86 3105 |   +0.29 1303 |  -17.76 2969 |  Coppin St.
2690  Landyn Colyer             =  -1.57      192  |   -1.39 2903 |   -0.19 1859 |   -7.46 2273 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Diego Roman               =  -1.58      192  |   -1.29 2847 |   -0.29 1977 |   -4.00 1960 |  South Alabama
2692  Andrija Radojevic         =  -1.59      110  |   -0.40 2088 |   -1.19 2814 |  -12.95 2730 |  North Dakota
2693  Trey Simmons              =  -1.59       92  |   -1.26 2831 |   -0.32 2011 |   -8.57 2371 |  Bowling Green
2694  Isaiah Dorceus            =  -1.59      141  |   -0.95 2590 |   -0.64 2347 |  -18.76 3001 |  Milwaukee
2695  Jasir Rencher             =  -1.60       97  |   -1.12 2742 |   -0.47 2170 |   -8.10 2329 |  Washington
2696  Jeremiah Kwarteng         =  -1.60      227  |   -1.09 2716 |   -0.51 2208 |  -10.76 2572 |  Morgan St.
2697  Caleb Cameron             =  -1.60      293  |   -0.63 2328 |   -0.97 2677 |  -23.67 3126 |  Mississippi Val.
2698  Jaden Vance               =  -1.60      122  |   -0.24 1923 |   -1.37 2924 |  -13.60 2770 |  UC San Diego
2699  Gavin Welch               =  -1.61      295  |   -0.36 2046 |   -1.25 2858 |  -17.72 2967 |  Eastern Ill.
2700  ArDarius Grayson          =  -1.61      248  |   +0.13 1543 |   -1.74 3094 |  -13.53 2767 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Cam Ryans                 =  -1.61      227  |   -1.17 2770 |   -0.44 2134 |   -9.51 2459 |  Austin Peay
2702  Josh Dixon                =  -1.62      188  |   -0.07 1739 |   -1.55 3021 |   -7.06 2241 |  Ga. Southern
2703  Chuck Hare                =  -1.62      161  |   -0.70 2382 |   -0.92 2636 |  -15.65 2874 |  Holy Cross
2704  Lohan Stephane Djiya      =  -1.62      146  |   -1.38 2900 |   -0.24 1919 |  -19.08 3013 |  Chicago St.
2705  Damien King               =  -1.62      177  |   -1.44 2930 |   -0.18 1856 |  -15.61 2871 |  Le Moyne
2706  Kyle Grill                =  -1.62      155  |   -1.77 3071 |   +0.15 1475 |   -8.55 2369 |  Bradley
2707  Sidi Gueye                =  -1.62      131  |   +0.30 1362 |   -1.92 3145 |   -4.08 1968 |  Santa Clara
2708  Gavin Griffiths           =  -1.63      264  |   +0.00 1676 |   -1.63 3052 |   -6.08 2163 |  Temple
2709  Dylan Warlick             =  -1.63      325  |   -0.46 2156 |   -1.17 2801 |  -12.99 2734 |  Weber St.
2710  Christian Barnes          =  -1.63       95  |   -1.14 2751 |   -0.49 2190 |  -16.40 2914 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Adrian Petkovic           =  -1.63      111  |   -1.20 2787 |   -0.43 2122 |   -8.26 2342 |  Drexel
2712  Mekhi Fitts               =  -1.63      237  |   -1.44 2934 |   -0.19 1868 |  -10.64 2559 |  Grambling
2713  Will Fowler               =  -1.64      157  |   -1.63 3029 |   -0.02 1653 |  -14.48 2824 |  Canisius
2714  Dehrio McCaskill          =  -1.64      216  |   -0.96 2600 |   -0.69 2383 |  -10.21 2527 |  SIUE
2715  Ace Meeks                 =  -1.64      131  |   -1.61 3019 |   -0.03 1674 |   -6.11 2168 |  James Madison
2716  Danny Young               =  -1.65      201  |   -1.56 2992 |   -0.09 1735 |   -9.59 2464 |  New Haven
2717  Kayden Fish               =  -1.65      102  |   -0.41 2099 |   -1.24 2848 |  -11.46 2623 |  Belmont
2718  Jordan Mathews            =  -1.65      143  |   -1.03 2657 |   -0.62 2330 |  -13.95 2797 |  Saint Peter's
2719  Antoine Shannon           =  -1.65      130  |   -1.32 2869 |   -0.33 2014 |  -15.34 2859 |  Grambling
2720  Yvens Paul                =  -1.65      168  |   -1.07 2707 |   -0.58 2283 |  -14.43 2821 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Villiam Garcia Adsten     =  -1.65      152  |   -2.09 3157 |   +0.44 1121 |  -13.37 2757 |  Maine
2722  Danilo Jovanovich         =  -1.65      355  |   +0.20 1470 |   -1.85 3124 |  -15.14 2855 |  Milwaukee
2723  Justin Redmond            =  -1.65      237  |   -0.69 2372 |   -0.97 2674 |  -15.91 2883 |  West Ga.
2724  Landren Blocker           =  -1.66      125  |   -0.79 2457 |   -0.87 2570 |  -22.56 3104 |  Southeast Mo. St.
2725  Sebastian Robinson        =  -1.66      173  |   +0.63 1027 |   -2.29 3195 |  -13.50 2763 |  A&M-Corpus Christi
2726  Jacob Huggins             =  -1.67      186  |   -0.66 2349 |   -1.01 2709 |   -6.30 2176 |  Princeton
2727  Jayden Williams           =  -1.67      322  |   -1.54 2979 |   -0.13 1789 |  -13.39 2758 |  Bucknell
2728  Jahki Howard              =  -1.67      274  |   +0.71  947 |   -2.39 3207 |  -13.02 2738 |  LIU
2729  Samu Adler                =  -1.67      221  |   -1.39 2905 |   -0.28 1970 |   -1.46 1710 |  Butler
2730  Duor Duor                 =  -1.67      202  |   -0.74 2418 |   -0.93 2643 |  -17.44 2956 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  All Wright                =  -1.67      339  |   -0.73 2402 |   -0.95 2657 |   -2.52 1826 |  LMU (CA)
2732  Josh Pickett              =  -1.68      252  |   -2.03 3145 |   +0.35 1219 |  -13.80 2781 |  LIU
2733  Leon Horner               =  -1.68      280  |   +0.74  913 |   -2.41 3213 |   -6.66 2201 |  Jacksonville St.
2734  Elton Smith               =  -1.68       90  |   -0.80 2462 |   -0.88 2585 |  -16.01 2888 |  ETSU
2735  Daylon Dickerson          =  -1.68      202  |   -0.35 2029 |   -1.34 2908 |  -10.37 2544 |  West Florida
2736  Cameron McNamee           =  -1.68      206  |   +0.65 1013 |   -2.33 3201 |   -6.80 2214 |  Dartmouth
2737  Yesan Warren              =  -1.68      118  |   -1.13 2745 |   -0.55 2249 |  -15.20 2857 |  Southern Ind.
2738  Griffin Barrouk           =  -1.69      285  |   +1.13  608 |   -2.81 3230 |   -5.77 2138 |  Sacred Heart
2739  Ayomi Odetoyinbo          =  -1.69       93  |   -1.81 3085 |   +0.12 1505 |  -18.22 2983 |  Colgate
2740  Caleb Crawford            =  -1.69      181  |   -0.33 2017 |   -1.36 2918 |  -10.41 2545 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Jah'Likai King            =  -1.69      294  |   +0.47 1193 |   -2.16 3177 |   -8.38 2351 |  Little Rock
2742  Ty Tabales                =  -1.69      203  |   -0.61 2313 |   -1.08 2755 |  -12.26 2678 |  Bryant
2743  Jaden Schutt              =  -1.70      350  |   -1.19 2780 |   -0.50 2200 |   -5.93 2150 |  Kansas St.
2744  Christian Matos           =  -1.70      125  |   -0.34 2023 |   -1.36 2919 |   -8.11 2331 |  Chattanooga
2745  Seth Brown                =  -1.70      236  |   -1.34 2876 |   -0.36 2058 |  -14.50 2825 |  Gardner-Webb
2746  Hugo Tidare               =  -1.71      231  |   -0.42 2108 |   -1.29 2878 |  -12.53 2701 |  Lipscomb
2747  Tyrese Lacey              =  -1.71      178  |   -0.47 2169 |   -1.24 2850 |  -11.53 2627 |  Little Rock
2748  Collin Tanner             =  -1.71      108  |   -1.26 2830 |   -0.45 2141 |   -8.14 2332 |  Richmond
2749  Alfredo Addesa            =  -1.71       86  |   -0.73 2406 |   -0.98 2682 |  -15.07 2851 |  Lehigh
2750  Elijah Kelly              =  -1.71      190  |   -1.64 3036 |   -0.07 1717 |   -7.46 2274 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  PJ Farmer                 =  -1.71      171  |   +0.26 1400 |   -1.98 3151 |  -16.15 2903 |  Southeast Mo. St.
2752  Cal Furnish               =  -1.71      236  |   -0.76 2441 |   -0.95 2662 |   -9.09 2422 |  Oral Roberts
2753  Martins Kilups            =  -1.71      123  |   -0.23 1918 |   -1.48 2986 |  -15.71 2876 |  Oral Roberts
2754  Chris Tshibola            =  -1.71      221  |   -1.61 3018 |   -0.10 1757 |   -4.91 2056 |  Lehigh
2755  Casey Jones               =  -1.72      130  |   -1.15 2757 |   -0.57 2274 |  -11.60 2632 |  Washington St.
2756  Ethan Connery             =  -1.72      203  |   +0.11 1563 |   -1.83 3116 |  -12.30 2683 |  William & Mary
2757  Robert Cowherd            =  -1.72      196  |   -0.23 1919 |   -1.49 2994 |  -20.80 3059 |  ULM
2758  Tom Beattie               =  -1.72      183  |   -0.07 1744 |   -1.65 3068 |   -9.79 2489 |  UC San Diego
2759  Sean Morgan               =  -1.72      114  |   -0.53 2234 |   -1.20 2822 |  -27.47 3187 |  Stetson
2760  Thomas Zorbas             =  -1.73      106  |   -0.79 2459 |   -0.94 2648 |  -16.01 2889 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Luke Jungers              =  -1.73      225  |   -1.16 2765 |   -0.57 2271 |   -5.16 2083 |  Iona
2762  Meechie White             =  -1.73      146  |   -0.85 2500 |   -0.88 2584 |   -8.51 2363 |  Indiana St.
2763  Jalen Calloway            =  -1.73      251  |   -0.47 2175 |   -1.26 2862 |  -16.45 2917 |  Eastern Ill.
2764  Atuka Bakhtadze           =  -1.73      177  |   -0.54 2250 |   -1.20 2820 |   -5.76 2137 |  Kansas City
2765  Sublime Gbiegba           =  -1.74      181  |   -0.30 1987 |   -1.44 2965 |  -11.64 2638 |  Vermont
2766  Keon Mitchell             =  -1.74      145  |   -1.26 2832 |   -0.47 2171 |  -21.83 3085 |  Norfolk St.
2767  Jordan Blair              =  -1.74      112  |   -1.59 3009 |   -0.15 1812 |  -16.16 2904 |  Missouri St.
2768  Je'kel Cotton             =  -1.74      111  |   +0.14 1531 |   -1.89 3133 |  -20.81 3060 |  Detroit Mercy
2769  Nick Richart              =  -1.74      128  |   -0.70 2385 |   -1.04 2734 |   -9.68 2472 |  California Baptist
2770  Chase Rawlins             =  -1.74      203  |   -0.97 2604 |   -0.78 2482 |   -4.61 2026 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Chris Lockett Jr.         =  -1.74      353  |   -0.46 2161 |   -1.28 2871 |   -6.59 2196 |  Jacksonville St.
2772  John Awoke                =  -1.74      156  |   -0.11 1797 |   -1.63 3053 |  -11.28 2615 |  Morgan St.
2773  Josh Ibukunoluwa          =  -1.74      119  |   -2.05 3150 |   +0.31 1273 |  -13.92 2791 |  Bradley
2774  Symon Ghai                =  -1.75       86  |   -1.18 2778 |   -0.57 2266 |  -17.37 2953 |  Northwestern
2775  Assane Mbaye              =  -1.75      138  |   -1.67 3050 |   -0.07 1718 |  -23.79 3127 |  Florida A&M
2776  Niko Bundalo              =  -1.75      170  |   -1.09 2717 |   -0.66 2364 |  -11.84 2650 |  UT Arlington
2777  Cade Orness               =  -1.75      139  |   -1.84 3100 |   +0.08 1549 |  -13.53 2768 |  Mount St. Mary's
2778  Ryan Pettis               =  -1.75      134  |   -1.59 3010 |   -0.16 1832 |  -27.57 3188 |  Wagner
2779  James Evans Jr.           =  -1.76       96  |   -1.78 3073 |   +0.03 1605 |  -16.12 2899 |  UC Riverside
2780  Jon Mani                  =  -1.76      240  |   -1.61 3021 |   -0.14 1805 |  -11.92 2655 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Mark Lavrenov             =  -1.76      229  |   -1.64 3034 |   -0.12 1779 |  -11.69 2643 |  New Mexico St.
2782  Omer Suljanovic           =  -1.76      109  |   -0.18 1869 |   -1.58 3036 |   -6.96 2234 |  UC Davis
2783  Tamaje Izuagbe            =  -1.76      151  |   -0.22 1903 |   -1.54 3017 |   -9.29 2438 |  Purdue Fort Wayne
2784  Joel Cwik                 =  -1.76      129  |   -1.31 2862 |   -0.45 2148 |  -18.46 2991 |  Winthrop
2785  Ky Pernell                =  -1.76      110  |   -0.07 1745 |   -1.69 3078 |   -0.01 1575 |  Texas St.
2786  Jalyn Patterson           =  -1.77      278  |   -1.82 3088 |   +0.05 1575 |   -8.36 2349 |  USC Upstate
2787  KyeRon Lindsay-Martin     =  -1.77      126  |   +0.12 1555 |   -1.89 3134 |  -10.65 2562 |  UAB
2788  Mason Abittan             =  -1.77      273  |   -0.28 1966 |   -1.49 2993 |  -12.20 2673 |  Weber St.
2789  Max Gaspa                 =  -1.77      204  |   -1.44 2929 |   -0.33 2017 |   -8.46 2355 |  Bradley
2790  Sebastian Hartmann        =  -1.77      221  |   -0.89 2533 |   -0.89 2588 |   -5.34 2099 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Saxby Sunderland          =  -1.78      227  |   -0.76 2440 |   -1.01 2714 |  -23.82 3129 |  Alcorn
2792  Brady Kennison            =  -1.78       90  |   -0.26 1947 |   -1.52 3007 |  -16.94 2936 |  Idaho
2793  Bradley Ballinger         =  -1.78       86  |   -0.28 1967 |   -1.50 2996 |  -16.59 2924 |  New Haven
2794  Jasteven Walker           =  -1.78      108  |   -1.10 2727 |   -0.68 2380 |  -27.88 3191 |  Alabama St.
2795  Gianni Cobb               =  -1.78      249  |   -1.79 3077 |   +0.01 1631 |   -9.81 2492 |  SIUE
2796  D'Andre Harrison          =  -1.79      207  |   -1.15 2759 |   -0.64 2338 |  -15.10 2854 |  Loyola Maryland
2797  Jaxon Olvera              =  -1.79      314  |   -0.69 2381 |   -1.10 2769 |   -7.88 2313 |  Portland
2798  Tuscan Onuoha             =  -1.79       96  |   -1.58 3002 |   -0.21 1896 |  -27.06 3180 |  Florida A&M
2799  Caleb McAbee              =  -1.79       90  |   -1.27 2836 |   -0.53 2225 |  -17.37 2952 |  Campbell
2800  Spence Sims               =  -1.80      299  |   +0.20 1471 |   -2.00 3156 |   -8.06 2328 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Clarence Payia            =  -1.80      106  |   -0.84 2493 |   -0.96 2670 |  -16.25 2909 |  Green Bay
2802  Jaden Zimmerman           =  -1.80      152  |   -0.20 1890 |   -1.60 3046 |   -2.43 1818 |  Grand Canyon
2803  Leandro Gysel             =  -1.80      227  |   -1.59 3012 |   -0.21 1890 |  -13.95 2796 |  Le Moyne
2804  Dylan Anderson            =  -1.80      100  |   -1.09 2724 |   -0.71 2416 |  -22.41 3102 |  Northern Ariz.
2805  Eltramon Smith            =  -1.81      385  |   -0.40 2091 |   -1.41 2947 |   -4.49 2011 |  Ga. Southern
2806  Cayden Ward               =  -1.81      154  |   -0.73 2400 |   -1.08 2760 |  -16.90 2934 |  Cal Poly
2807  Andrej Shoshkikj          =  -1.81      192  |   -0.44 2133 |   -1.38 2931 |   +1.44 1436 |  South Fla.
2808  Christian Winborne        =  -1.81      199  |   -0.62 2318 |   -1.19 2817 |  -12.42 2691 |  Nicholls
2809  Jon Carroll               =  -1.81      267  |   -0.95 2593 |   -0.86 2557 |   -3.24 1891 |  Drake
2810  Greg Grays Jr.            =  -1.82      120  |   -0.86 2508 |   -0.96 2668 |  -21.15 3065 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Wyatt Triestman           =  -1.82      148  |   -1.73 3062 |   -0.09 1733 |  -13.28 2752 |  Maine
2812  Xavier Spencer            =  -1.82      267  |   -1.57 2998 |   -0.25 1935 |  -10.67 2565 |  Lindenwood
2813  Akira Jacobs              =  -1.83      217  |   -0.49 2200 |   -1.33 2905 |   -1.75 1739 |  Fordham
2814  Marcus Hall               =  -1.83      350  |   -0.08 1753 |   -1.75 3097 |   -7.36 2265 |  Green Bay
2815  Azmar Abdullah            =  -1.83      286  |   -0.95 2596 |   -0.88 2580 |   -4.59 2024 |  Boston U.
2816  Amont'e Allen-Johnson     =  -1.83      282  |   -0.53 2237 |   -1.30 2882 |   -8.50 2362 |  USC Upstate
2817  Nas Hart                  =  -1.83      205  |   -1.66 3037 |   -0.17 1845 |   -8.58 2375 |  Quinnipiac
2818  Alex Chaikin              =  -1.83      153  |   +0.86  810 |   -2.69 3224 |  -12.69 2714 |  UC San Diego
2819  Qadir Martin              =  -1.83      159  |   -0.52 2227 |   -1.31 2889 |   -8.54 2368 |  Fairfield
2820  Hunter Caldwell           =  -1.83      201  |   -0.52 2230 |   -1.31 2887 |  -13.34 2756 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Malek Archie              =  -1.83      107  |   -0.89 2532 |   -0.95 2660 |  -23.13 3112 |  Lindenwood
2822  Logan Threatt             =  -1.84      130  |   -0.92 2566 |   -0.92 2632 |  -14.11 2803 |  Denver
2823  Aaron Bliss               =  -1.84      107  |   -0.44 2143 |   -1.40 2944 |  -21.16 3067 |  Utah Tech
2824  Ben Eisendrath            =  -1.84      260  |   -1.15 2760 |   -0.69 2389 |  -11.52 2626 |  Harvard
2825  D'Aundre Samuels          =  -1.85      188  |   -0.47 2178 |   -1.37 2928 |   -5.12 2074 |  Houston Christian
2826  KJ Greene                 =  -1.85      370  |   -0.36 2053 |   -1.49 2990 |   -2.10 1777 |  Tulane
2827  Isaac Palmer              =  -1.85       82  |   -0.94 2585 |   -0.91 2623 |  -25.23 3153 |  Idaho St.
2828  JaJuan Nicholls           =  -1.85      203  |   -1.50 2962 |   -0.35 2041 |  -15.40 2865 |  Southern Utah
2829  Stephen Olowoniyi         =  -1.85       82  |   -1.08 2712 |   -0.77 2474 |   -5.46 2110 |  Duquesne
2830  Rajan Roberts             =  -1.85      138  |   -0.57 2279 |   -1.28 2869 |   -4.13 1970 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Connor Dick               =  -1.85       99  |   -1.52 2968 |   -0.34 2021 |  -22.70 3109 |  Montana
2832  Haki Muhammad II          =  -1.85       91  |   -0.56 2266 |   -1.30 2880 |  -26.95 3179 |  Southeastern La.
2833  Josh Smith                =  -1.85      128  |   -0.75 2427 |   -1.10 2774 |   -4.46 2009 |  Duquesne
2834  Darius Lopes              =  -1.85      279  |   -1.56 2994 |   -0.30 1985 |   -9.76 2482 |  Maine
2835  Tameron Ferguson          =  -1.87      343  |   -0.11 1793 |   -1.76 3100 |   +1.35 1447 |  Arkansas St.
2836  Lewis Walker              =  -1.87      142  |   +0.18 1500 |   -2.05 3162 |   -3.19 1888 |  UCF
2837  Ollie Engen               =  -1.87      432  |   -1.28 2841 |   -0.59 2297 |   -7.87 2312 |  UAlbany
2838  AJ Dixon                  =  -1.87       98  |   -0.79 2461 |   -1.08 2752 |  -13.48 2762 |  Utah Valley
2839  Jacob Wassler             =  -1.87      245  |   -0.10 1784 |   -1.77 3102 |  -11.77 2649 |  Bellarmine
2840  Ezenwa Nwakamma           =  -1.88      168  |   -0.50 2207 |   -1.38 2935 |  -14.98 2844 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Julius Gizzi              =  -1.89      161  |   -0.25 1937 |   -1.64 3060 |  -15.79 2880 |  Bellarmine
2842  Jayden Joseph             =  -1.89      154  |   -1.45 2939 |   -0.44 2127 |  -21.61 3080 |  Florida A&M
2843  Magnus Entenmann          =  -1.90      196  |   -0.36 2058 |   -1.53 3013 |  -24.56 3142 |  Stetson
2844  Stephaun Walker           =  -1.90      240  |   -1.13 2746 |   -0.77 2469 |   -9.89 2503 |  Alabama A&M
2845  Adam Tokpah               =  -1.90      166  |   -2.33 3190 |   +0.43 1131 |  -26.41 3174 |  Alcorn
2846  Dan Civello               =  -1.90      126  |   -0.37 2065 |   -1.53 3012 |  -12.22 2675 |  Dartmouth
2847  Kingston McKoy            =  -1.91      242  |   -1.43 2919 |   -0.48 2181 |   -9.61 2466 |  Colgate
2848  Kaden Brown               =  -1.91      248  |   -2.30 3188 |   +0.39 1173 |  -11.64 2639 |  Southern Ind.
2849  Wyatt Nausadis            =  -1.91      235  |   -1.36 2887 |   -0.55 2255 |   -7.67 2299 |  American
2850  Jahni Summers             =  -1.91      311  |   -0.82 2482 |   -1.09 2766 |   -5.75 2135 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Trey Brown                =  -1.91      271  |   -1.80 3084 |   -0.11 1772 |  -18.15 2979 |  N.C. Central
2852  Darrae Goodwin            =  -1.92      314  |   -1.38 2898 |   -0.54 2234 |  -16.46 2918 |  UIW
2853  Quaran McPherson          =  -1.92      182  |   -1.20 2785 |   -0.72 2428 |  -18.88 3007 |  ULM
2854  Aleksa Ristic             =  -1.92      142  |   -0.80 2463 |   -1.13 2788 |  -11.61 2633 |  Belmont
2855  Trey Simpson              =  -1.93      134  |   -1.57 2997 |   -0.36 2052 |   -9.83 2496 |  Kennesaw St.
2856  Cam Estevez               =  -1.93      215  |   -1.79 3080 |   -0.13 1793 |  -27.10 3182 |  Wagner
2857  Luke Soden                =  -1.93      273  |   +0.02 1658 |   -1.96 3150 |  -13.84 2783 |  Bucknell
2858  Halon Rawlins             =  -1.93      216  |   -1.55 2989 |   -0.38 2078 |   -5.22 2090 |  Fairfield
2859  Iker Garmendia            =  -1.93      139  |   -1.84 3102 |   -0.09 1741 |  -14.97 2843 |  Elon
2860  Hunter Adam               =  -1.94      354  |   -0.53 2235 |   -1.41 2951 |   -7.69 2302 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Dywane Chess              =  -1.94      263  |   -0.97 2609 |   -0.97 2676 |   -6.85 2221 |  Marist
2862  Rayzhon Bergersen         =  -1.94      151  |   -1.44 2928 |   -0.50 2196 |   -0.84 1638 |  Boise St.
2863  Jael Martin               =  -1.95      215  |   -0.97 2606 |   -0.98 2683 |   -8.63 2380 |  CSUN
2864  Jeremy Nyakundi           =  -1.95      104  |   -1.53 2978 |   -0.42 2109 |  -35.11 3224 |  Ark.-Pine Bluff
2865  Phillip Tillman           =  -1.95      335  |   -1.49 2956 |   -0.47 2162 |  -19.23 3016 |  ULM
2866  David Burnett             =  -1.96      302  |   -1.03 2663 |   -0.93 2642 |  -11.34 2618 |  Navy
2867  Raphel Laurent            =  -1.96      253  |   -0.98 2627 |   -0.97 2679 |   -9.44 2455 |  Central Conn. St.
2868  Elijah Crispin            =  -1.96      122  |   -2.13 3161 |   +0.17 1451 |  -20.59 3057 |  Bryant
2869  Eddie Placer              =  -1.96      219  |   -0.47 2174 |   -1.49 2991 |  -10.99 2597 |  North Florida
2870  DaJohn Craig              =  -1.96      126  |   -1.25 2818 |   -0.71 2415 |  -15.38 2864 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Kevin McCarthy            =  -1.96      186  |   -0.16 1848 |   -1.80 3109 |  -14.38 2818 |  Army West Point
2872  Jamias Ferere             =  -1.97      169  |   +0.67  986 |   -2.64 3223 |  -17.33 2949 |  Gardner-Webb
2873  Will Shortt               =  -1.98      160  |   -1.00 2639 |   -0.97 2681 |  -14.24 2810 |  Northern Ky.
2874  Riley Fox                 =  -1.98      325  |   -1.48 2952 |   -0.50 2198 |   -9.22 2426 |  Yale
2875  Max Ortega                =  -1.98      101  |   -1.63 3032 |   -0.35 2044 |  -21.78 3083 |  Loyola Maryland
2876  KJ Tenner                 =  -1.98      344  |   -0.50 2204 |   -1.49 2989 |   -7.33 2262 |  UTSA
2877  Guzman Vasilic            =  -1.99      196  |   -0.24 1928 |   -1.75 3096 |  -15.95 2885 |  Cal Poly
2878  Mason Porter-Brown        =  -2.00      165  |   -1.33 2870 |   -0.67 2370 |   -8.01 2325 |  Fla. Atlantic
2879  Damone King               =  -2.01      217  |   -0.41 2107 |   -1.59 3042 |  -12.10 2668 |  Eastern Ky.
2880  Daniel Michelini-Jackson  =  -2.01      250  |   -0.75 2424 |   -1.26 2863 |  -11.39 2620 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Rocco Lamuno              =  -2.01      321  |   -1.25 2817 |   -0.76 2463 |  -13.72 2776 |  Bucknell
2882  Anthony Igiede            =  -2.02      349  |   -0.08 1752 |   -1.94 3149 |   -8.60 2376 |  Southern Miss.
2883  Abdullah Amzil            =  -2.02      150  |   -1.55 2988 |   -0.46 2160 |  -17.66 2961 |  Loyola Maryland
2884  Yoro Diallo               =  -2.02       84  |   -1.58 3001 |   -0.44 2129 |  -10.48 2552 |  Notre Dame
2885  Xavier Abreu              =  -2.02      182  |   -0.18 1865 |   -1.85 3119 |   -6.87 2225 |  Col. of Charleston
2886  Jeromy Davis              =  -2.02      233  |   -0.69 2379 |   -1.33 2901 |   -7.67 2300 |  Ga. Southern
2887  Cole Edelen               =  -2.03      126  |   -1.87 3109 |   -0.15 1820 |   -6.99 2236 |  Fairfield
2888  Nasir Washington          =  -2.03       90  |   -1.17 2767 |   -0.86 2560 |  -30.26 3203 |  Rider
2889  Andrew Nagy               =  -2.03      257  |   -0.18 1875 |   -1.85 3121 |  -13.13 2744 |  North Dakota St.
2890  Keith Richard             =  -2.04      260  |   -1.47 2947 |   -0.57 2272 |   -9.68 2474 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Xinyi Li                  =  -2.04      108  |   -0.97 2605 |   -1.07 2749 |  -24.00 3133 |  LIU
2892  Maleek Arington           =  -2.04      162  |   -0.98 2618 |   -1.06 2740 |   +0.06 1564 |  Seattle U
2893  Angel Montas Jr.          =  -2.05      273  |   -0.61 2314 |   -1.43 2959 |   -8.97 2411 |  Toledo
2894  Jamie Phillips Jr.        =  -2.05      280  |   +0.36 1308 |   -2.41 3212 |  -14.99 2845 |  Jacksonville
2895  Caleb Middleton           =  -2.06      146  |   -0.14 1824 |   -1.92 3144 |  -15.25 2858 |  Coastal Carolina
2896  Marquintez Dixon          =  -2.06      131  |   -1.43 2922 |   -0.63 2337 |  -25.94 3165 |  Alabama St.
2897  Maxime Carrio             =  -2.07       91  |   -1.29 2853 |   -0.77 2476 |  -21.45 3072 |  East Texas A&M
2898  Dyllan Thompson           =  -2.07      137  |   +0.09 1587 |   -2.16 3178 |  -18.43 2990 |  Weber St.
2899  Jaylen Cross              =  -2.08      266  |   -1.01 2647 |   -1.07 2748 |   -9.60 2465 |  Coastal Carolina
2900  Ta'Zir Smith              =  -2.08      275  |   -1.88 3114 |   -0.20 1882 |  -13.07 2740 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Cham Okey                 =  -2.08      238  |   -0.68 2368 |   -1.41 2948 |  -13.70 2775 |  LSU New Orleans
2902  Emil Skytta               =  -2.08      142  |   -1.79 3074 |   -0.30 1983 |  -12.98 2732 |  Portland St.
2903  Sean Blake                =  -2.08      251  |   -2.09 3158 |   +0.01 1630 |  -10.97 2592 |  Ball St.
2904  Jordan Wright             =  -2.09      101  |   -1.90 3122 |   -0.19 1865 |  -12.63 2708 |  Eastern Mich.
2905  Trey Perry                =  -2.09      287  |   -1.67 3044 |   -0.43 2114 |  -10.32 2540 |  Coastal Carolina
2906  Emmett Marquardt          =  -2.10      283  |   -1.47 2950 |   -0.63 2333 |  -14.06 2799 |  Eastern Wash.
2907  Zine Eddine Bedri         =  -2.10      135  |   -0.38 2071 |   -1.73 3090 |   -6.74 2208 |  San Jose St.
2908  Coen Collier              =  -2.10      154  |   -1.91 3126 |   -0.19 1869 |  -12.46 2697 |  USC Upstate
2909  Adam Boyd                 =  -2.11      183  |   -1.20 2784 |   -0.91 2621 |   -8.38 2352 |  Louisiana Tech
2910  Zavier Fitch              =  -2.11      167  |   -0.89 2538 |   -1.22 2835 |  -15.52 2868 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Miles Rose                =  -2.11      161  |   +0.49 1159 |   -2.61 3221 |  -11.08 2606 |  UAlbany
2912  Kaleb Myers               =  -2.12       96  |   -1.62 3026 |   -0.50 2194 |  -21.16 3066 |  New Hampshire
2913  Riley Parker              =  -2.12      309  |   -1.42 2916 |   -0.70 2400 |   -9.05 2415 |  Portland
2914  Andrej Acimovic           =  -2.12      195  |   -0.88 2528 |   -1.24 2847 |  -12.69 2713 |  Missouri St.
2915  Darren Williams           =  -2.12      241  |   -1.56 2993 |   -0.57 2265 |   -8.91 2404 |  FGCU
2916  Josh Baldwin              =  -2.12      202  |   -0.69 2376 |   -1.43 2962 |  -14.10 2802 |  William & Mary
2917  Ja'Corey Robinson         =  -2.13      213  |   -1.99 3141 |   -0.14 1795 |  -13.53 2766 |  Radford
2918  Gio Sanford               =  -2.13      197  |   -2.04 3148 |   -0.10 1750 |  -17.24 2948 |  Southeastern La.
2919  Keziah Ekissi             =  -2.13      234  |   -0.96 2599 |   -1.18 2805 |   -7.63 2296 |  CSUN
2920  Fazl Oshodi               =  -2.13      162  |   -1.15 2758 |   -0.98 2686 |   -6.63 2198 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Alfred Worrell Jr.        =  -2.14      295  |   -1.21 2793 |   -0.92 2639 |  -10.31 2539 |  Morgan St.
2922  Titas Sargiunas           =  -2.14      325  |   -0.76 2437 |   -1.38 2933 |  -11.17 2612 |  Lipscomb
2923  Cameron Johnson           =  -2.14      276  |   -2.04 3147 |   -0.11 1761 |  -15.81 2881 |  Mercyhurst
2924  Cristian Sanon            =  -2.14      283  |   -1.10 2730 |   -1.04 2732 |  -16.81 2933 |  N.C. Central
2925  Deandre Jones             =  -2.14      147  |   -1.66 3039 |   -0.49 2185 |  -18.58 2995 |  Cleveland St.
2926  Chandler Thomas           =  -2.15       96  |   -0.91 2557 |   -1.24 2843 |  -26.70 3177 |  N.C. Central
2927  Miles Webb                =  -2.15      230  |   -0.93 2575 |   -1.22 2836 |  -10.65 2561 |  USC Upstate
2928  Olavi Suutela             =  -2.15      112  |   -0.60 2300 |   -1.55 3023 |  -15.35 2860 |  UC San Diego
2929  Roderick Williams Jr      =  -2.15      123  |   -0.83 2491 |   -1.32 2893 |  -11.96 2658 |  South Alabama
2930  Jaiden Feroah             =  -2.15      286  |   -1.39 2907 |   -0.76 2462 |  -15.76 2878 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Chris Arias               =  -2.16      251  |   -0.42 2110 |   -1.74 3092 |  -10.18 2524 |  Wofford
2932  Julien Smith              =  -2.17      100  |   -2.98 3229 |   +0.82  735 |  -18.92 3009 |  Mount St. Mary's
2933  Jalen StClair             =  -2.17      131  |   -1.69 3052 |   -0.48 2176 |  -10.70 2568 |  Delaware St.
2934  Dylan Veillette           =  -2.17      110  |   -1.01 2646 |   -1.16 2799 |  -19.56 3027 |  Merrimack
2935  Tayeshawn Cunningham-Pemb =  -2.17      220  |   -1.27 2835 |   -0.90 2615 |  -10.42 2546 |  Quinnipiac
2936  Manning Shareef           =  -2.17      167  |   -1.07 2702 |   -1.10 2776 |  -16.02 2890 |  Northern Colo.
2937  Ahmad Torrence            =  -2.17      114  |   -1.69 3054 |   -0.48 2183 |  -23.25 3117 |  Norfolk St.
2938  Austin Ball               =  -2.18      190  |   -1.25 2824 |   -0.92 2641 |  -13.91 2789 |  Eastern Ky.
2939  Will Gerdes               =  -2.18      124  |   -1.06 2692 |   -1.12 2783 |  -18.68 2999 |  UNI
2940  Dom Clay                  =  -2.18      177  |   -2.23 3178 |   +0.05 1578 |  -14.45 2823 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jamyron Keller            =  -2.19      206  |   -1.45 2941 |   -0.74 2438 |  -13.00 2735 |  Louisiana
2942  Mike Williams             =  -2.19      280  |   -2.17 3169 |   -0.02 1652 |  -23.48 3120 |  Jackson St.
2943  Campbell Blogg            =  -2.19       89  |   -2.64 3211 |   +0.44 1116 |  -24.47 3141 |  Northern Colo.
2944  Christian Thompson        =  -2.20      100  |   -1.71 3059 |   -0.48 2182 |  -19.24 3019 |  Missouri St.
2945  Nathan Amoran             =  -2.20      223  |   -1.75 3068 |   -0.45 2136 |  -14.90 2840 |  Idaho St.
2946  Ty Bevins                 =  -2.20      303  |   -0.30 1981 |   -1.90 3138 |  -17.70 2964 |  Rider
2947  Trevor Hennig             =  -2.20      212  |   -1.29 2854 |   -0.90 2616 |   -6.80 2216 |  ETSU
2948  Andrew Crawford           =  -2.20      209  |   -1.34 2877 |   -0.86 2558 |  -14.53 2827 |  Northern Colo.
2949  Kyrell Shaw               =  -2.20      106  |   -0.90 2545 |   -1.31 2884 |  -22.40 3101 |  Morehead St.
2950  Jaylen Wharton            =  -2.20      127  |   -1.03 2660 |   -1.17 2804 |  -30.09 3202 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Isaiah Coleman            =  -2.20      189  |   +0.05 1633 |   -2.25 3189 |  -10.58 2556 |  UTSA
2952  Myles Parker              =  -2.21      152  |   -2.08 3155 |   -0.13 1787 |  -10.75 2571 |  Marist
2953  Christian Jones           =  -2.21      370  |   -0.82 2480 |   -1.39 2941 |   -4.54 2018 |  UMass Lowell
2954  Kam Wylie                 =  -2.21      144  |   -1.27 2833 |   -0.95 2658 |  -23.23 3116 |  Rider
2955  Tyler Ringgold            =  -2.22      280  |   -0.14 1821 |   -2.08 3167 |   -4.31 1999 |  Tulane
2956  Latif Diouf               =  -2.22      207  |   -0.53 2239 |   -1.69 3080 |   -8.22 2339 |  Kent St.
2957  Semaj Carter              =  -2.23      100  |   -1.34 2882 |   -0.89 2591 |  -25.56 3158 |  Montana
2958  Raysean Johnson           =  -2.23      142  |   -1.54 2981 |   -0.69 2387 |  -18.65 2998 |  FDU
2959  Dionte Neal               =  -2.24      269  |   -0.66 2352 |   -1.58 3035 |  -11.99 2661 |  UNC Greensboro
2960  Josiah Dunham             =  -2.24      177  |   -1.38 2895 |   -0.86 2555 |  -16.70 2930 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Isaiah Griffin            =  -2.24      287  |   -1.06 2695 |   -1.18 2806 |  -23.00 3111 |  UMES
2962  Sebastien Emenalo         =  -2.25      185  |   -1.39 2906 |   -0.86 2553 |  -17.53 2958 |  Loyola Maryland
2963  Seth Hubbard              =  -2.25      295  |   -0.92 2568 |   -1.33 2900 |  -13.43 2759 |  Hampton
2964  Jaden Smith               =  -2.25      145  |   -1.90 3121 |   -0.35 2040 |  -17.12 2941 |  Ball St.
2965  Brett Wright              =  -2.25      191  |   -0.41 2102 |   -1.85 3118 |  -13.05 2739 |  Long Beach St.
2966  Khalil Williams           =  -2.25      245  |   -1.37 2891 |   -0.88 2586 |  -13.89 2786 |  Le Moyne
2967  Fontaine Williams, Jr.    =  -2.26      261  |   -1.08 2713 |   -1.18 2810 |  -17.77 2970 |  Southeast Mo. St.
2968  Tanner Cuff               =  -2.26      176  |   -1.20 2782 |   -1.06 2741 |   -4.99 2065 |  Hawaii
2969  Alex Montes               =  -2.26      135  |   -0.98 2625 |   -1.28 2868 |  -24.86 3144 |  Florida A&M
2970  Jalen Carruth             =  -2.26      105  |   -0.13 1812 |   -2.13 3174 |  -19.24 3017 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Jacob Daniels             =  -2.26      283  |   -0.54 2254 |   -1.72 3089 |   -9.39 2448 |  Wofford
2972  Jordan Muller             =  -2.26      297  |   -0.27 1960 |   -1.99 3155 |   -5.97 2154 |  California Baptist
2973  Jayden Moore              =  -2.27      194  |   -1.88 3113 |   -0.39 2085 |  -10.74 2570 |  North Dakota
2974  Brock Scholl              =  -2.27       97  |   -1.40 2911 |   -0.87 2567 |  -25.52 3157 |  Omaha
2975  Kevin Stubblefield Jr     =  -2.27      204  |   -2.12 3160 |   -0.16 1826 |  -12.57 2704 |  Missouri St.
2976  Ty Francis                =  -2.28      271  |   -2.52 3203 |   +0.25 1358 |  -13.33 2755 |  Le Moyne
2977  Jack Sullivan             =  -2.28      259  |   -1.03 2664 |   -1.25 2853 |  -11.68 2642 |  Yale
2978  Davis Bynum               =  -2.28      149  |   -1.69 3055 |   -0.59 2293 |  -26.27 3171 |  Prairie View
2979  Rocco Awad                =  -2.28      230  |   -2.68 3216 |   +0.40 1158 |  -17.02 2938 |  NJIT
2980  Nassim Mashhour           =  -2.29      380  |   -0.09 1775 |   -2.19 3182 |  -19.99 3041 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Brady Loughlin            =  -2.29      291  |   -1.43 2924 |   -0.86 2544 |   -6.45 2191 |  Brown
2982  Marsai Mason              =  -2.29      211  |   -2.48 3202 |   +0.19 1424 |  -13.82 2782 |  Lindenwood
2983  Anthony Breland           =  -2.29      159  |   -1.07 2706 |   -1.22 2834 |  -18.92 3008 |  Southern Utah
2984  Ken Walker                =  -2.29      129  |   -0.86 2507 |   -1.43 2961 |  -17.00 2937 |  Saint Peter's
2985  Jakai Sanders             =  -2.29      209  |   -1.62 3025 |   -0.68 2376 |  -18.56 2994 |  Monmouth
2986  Camden Thompson           =  -2.30      213  |   -0.75 2422 |   -1.55 3020 |  -22.57 3105 |  Oakland
2987  Jalen Griffith            =  -2.30      160  |   -1.45 2940 |   -0.84 2532 |  -19.72 3031 |  Eastern Wash.
2988  Sayed Sayed               =  -2.31      142  |   -2.65 3212 |   +0.34 1232 |  -24.57 3143 |  Texas Southern
2989  Kelcy Phipps              =  -2.31      239  |   -1.18 2777 |   -1.13 2791 |  -12.15 2669 |  UNC Asheville
2990  Baasil Saunders           =  -2.32      239  |   -2.17 3167 |   -0.15 1811 |  -19.95 3039 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  De'Undrae Perteete        =  -2.32      159  |   -1.51 2967 |   -0.81 2503 |  -14.59 2829 |  UC Riverside
2992  Favour Aire               =  -2.33      108  |   -1.66 3040 |   -0.67 2367 |  -30.73 3205 |  Coppin St.
2993  Marko Markovic            =  -2.34       95  |   -1.92 3129 |   -0.42 2111 |  -25.63 3161 |  East Texas A&M
2994  Keith McKnight            =  -2.35      293  |   -0.91 2560 |   -1.44 2964 |   -9.85 2498 |  Quinnipiac
2995  Kameron Tinsley           =  -2.35      289  |   -0.69 2374 |   -1.66 3072 |   -5.90 2148 |  IU Indy
2996  Petar Ivancic             =  -2.36      118  |   -1.74 3064 |   -0.62 2320 |  -10.13 2519 |  CSU Bakersfield
2997  Jess Esso Essis           =  -2.36      213  |   -1.89 3119 |   -0.46 2159 |  -15.96 2886 |  Cal Poly
2998  Thomas Duchamp            =  -2.36      206  |   -1.73 3060 |   -0.63 2334 |  -16.19 2905 |  East Texas A&M
2999  Jaxson Whitaker           =  -2.36      294  |   +0.05 1636 |   -2.40 3211 |  -12.18 2670 |  Central Mich.
3000  Dante Kearse              =  -2.36      195  |   -0.22 1904 |   -2.15 3175 |  -16.54 2920 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Christian Valarezo        =  -2.37      149  |   -0.56 2273 |   -1.81 3112 |  -16.15 2902 |  West Florida
3002  Daniel Johnson            =  -2.37      230  |   -1.03 2658 |   -1.35 2915 |  -19.87 3035 |  Bethune-Cookman
3003  Jozohn Price              =  -2.38      109  |   -0.86 2513 |   -1.51 3005 |  -27.78 3190 |  N.C. Central
3004  Tybo Bailey               =  -2.38      196  |   -1.26 2827 |   -1.12 2786 |  -16.71 2931 |  Southeastern La.
3005  Sean Van Dorn Jr.         =  -2.39      105  |   -0.21 1896 |   -2.19 3181 |  -35.80 3226 |  Southern U.
3006  Alan Gballou              =  -2.40       88  |   -1.55 2985 |   -0.85 2536 |  -25.31 3155 |  Eastern Wash.
3007  Luke Kearney              =  -2.40      146  |   -0.46 2164 |   -1.94 3148 |  -16.65 2926 |  Portland St.
3008  JJ Starling               =  -2.40      248  |   -1.49 2960 |   -0.91 2622 |   -8.86 2397 |  Buffalo
3009  Tre Norman                =  -2.41      295  |   -0.61 2307 |   -1.80 3110 |  -17.99 2973 |  Milwaukee
3010  Jinwoo Kim                =  -2.41      334  |   -0.91 2555 |   -1.50 3000 |  -11.69 2644 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Kyle Morgan               =  -2.41      191  |   -0.92 2571 |   -1.49 2992 |  -14.82 2838 |  Winthrop
3012  Augustine Ekwe            =  -2.42      334  |   -1.63 3030 |   -0.79 2492 |  -13.94 2795 |  Weber St.
3013  Shay Stephens             =  -2.42      254  |   -0.98 2621 |   -1.44 2963 |  -15.38 2863 |  Western Ill.
3014  Jovan Ristic              =  -2.42      249  |   -1.74 3065 |   -0.68 2379 |  -14.44 2822 |  UMBC
3015  Papa Kounta               =  -2.42       87  |   -0.99 2629 |   -1.44 2966 |  -22.50 3103 |  UAlbany
3016  John Roland               =  -2.42      106  |   -0.98 2614 |   -1.45 2970 |  -23.15 3113 |  William & Mary
3017  Royal Blue Smith          =  -2.43      122  |   -0.62 2322 |   -1.81 3111 |  -10.46 2549 |  Arkansas St.
3018  Jamai Felt                =  -2.43      124  |   -1.44 2931 |   -0.99 2692 |  -17.74 2968 |  Little Rock
3019  Ethan Blackmon            =  -2.44       98  |   -1.66 3042 |   -0.77 2477 |  -18.31 2985 |  Louisiana Tech
3020  Aris Rodriguez            =  -2.44      177  |   -1.73 3061 |   -0.71 2406 |  -18.12 2978 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  DeAndre Williams          =  -2.44      354  |   -0.83 2490 |   -1.60 3047 |  -10.84 2581 |  Maine
3022  Elijah Mitchell           =  -2.44      254  |   -1.54 2983 |   -0.90 2605 |  -23.49 3121 |  Prairie View
3023  Kobe Edwards              =  -2.44       93  |   -0.92 2561 |   -1.53 3011 |  -18.49 2993 |  Col. of Charleston
3024  Arman Madi                =  -2.45      106  |   -1.79 3078 |   -0.66 2359 |  -22.21 3098 |  Sacramento St.
3025  Justin Jones              =  -2.45      231  |   -2.29 3187 |   -0.16 1824 |  -20.07 3046 |  Norfolk St.
3026  Miles Newton              =  -2.46       86  |   -1.60 3013 |   -0.86 2556 |  -17.10 2940 |  Northeastern
3027  Chol Machot               =  -2.46      125  |   -1.64 3035 |   -0.82 2519 |   -6.78 2212 |  Georgetown
3028  John St. Germain III      =  -2.46      131  |   -2.27 3182 |   -0.19 1870 |  -20.53 3054 |  Holy Cross
3029  Tyler Jones               =  -2.47      378  |   -2.28 3185 |   -0.18 1858 |   -9.64 2467 |  UAlbany
3030  Ayden Carter              =  -2.47      224  |   -0.35 2037 |   -2.12 3171 |  -18.82 3003 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  B.J. Davis-Ray            =  -2.47      343  |   -1.67 3043 |   -0.81 2505 |   -8.32 2346 |  Northern Ky.
3032  Jonas Zilinskas           =  -2.47      126  |   -0.73 2407 |   -1.74 3093 |  -14.19 2806 |  California Baptist
3033  Deven Bates               =  -2.48       93  |   -1.22 2798 |   -1.25 2859 |  -18.93 3011 |  Louisiana Tech
3034  U-Mier Graham             =  -2.48      317  |   -1.61 3020 |   -0.87 2565 |  -11.62 2635 |  UAlbany
3035  Devon Malcolm             =  -2.48      140  |   -3.28 3233 |   +0.79  755 |  -14.96 2842 |  UC Riverside
3036  Nick Jones                =  -2.48      217  |   -0.85 2503 |   -1.63 3055 |  -16.13 2901 |  LSU New Orleans
3037  Jaylin Payne              =  -2.48      104  |   -1.59 3008 |   -0.90 2602 |  -14.16 2805 |  FIU
3038  Jake Lemelman             =  -2.49      370  |   -0.90 2550 |   -1.59 3039 |  -15.02 2846 |  Mercyhurst
3039  Quron Elliott             =  -2.49      249  |   -0.11 1796 |   -2.38 3206 |   -9.89 2505 |  Manhattan
3040  Justyn Fernandez          =  -2.49      243  |   -1.50 2964 |   -0.99 2690 |   -5.59 2119 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Darius Livingston         =  -2.49      321  |   -2.18 3172 |   -0.31 1997 |  -14.81 2836 |  Robert Morris
3042  Brendan Johnson           =  -2.49      370  |   -1.58 3000 |   -0.92 2633 |  -18.83 3004 |  Coppin St.
3043  Terrence Hampton Jr.      =  -2.50      159  |   -1.56 2990 |   -0.94 2653 |  -27.72 3189 |  Alabama St.
3044  Elijah Hernandez          =  -2.50      125  |   -1.83 3095 |   -0.67 2374 |  -41.28 3236 |  Ark.-Pine Bluff
3045  Chase Dawson              =  -2.50      282  |   -0.40 2097 |   -2.10 3170 |  -13.20 2748 |  Morehead St.
3046  Jackson Seastrunk         =  -2.51      116  |   -0.73 2405 |   -1.78 3104 |  -18.37 2987 |  Bradley
3047  Cam Amboree               =  -2.51      131  |   -0.92 2564 |   -1.59 3041 |  -32.43 3214 |  Southern U.
3048  Rontavious Blackshear     =  -2.52      109  |   -1.49 2961 |   -1.02 2721 |  -21.60 3079 |  Niagara
3049  Josiah Coleman            =  -2.52      289  |   -3.63 3240 |   +1.12  510 |   -9.81 2494 |  New Hampshire
3050  Jhace Johnson             =  -2.52      216  |   -1.82 3092 |   -0.70 2395 |  -13.19 2747 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Pearse McGuinn            =  -2.54      106  |   -0.27 1954 |   -2.27 3191 |  -25.74 3162 |  Stonehill
3052  Shelton Henton            =  -2.54      171  |   -0.98 2616 |   -1.57 3030 |  -11.46 2622 |  Lafayette
3053  Justin Hinds              =  -2.55      144  |   -0.98 2619 |   -1.57 3028 |  -11.60 2631 |  Air Force
3054  Ace Valentine             =  -2.55      244  |   -0.94 2586 |   -1.61 3049 |  -16.77 2932 |  Robert Morris
3055  Tanner Vogel              =  -2.55      220  |   -0.16 1843 |   -2.39 3208 |  -24.16 3137 |  Eastern Ill.
3056  Jayden Kelsey             =  -2.55      168  |   -1.31 2860 |   -1.24 2849 |  -12.47 2698 |  Binghamton
3057  Mike Loughnane            =  -2.55      369  |   -0.77 2444 |   -1.78 3105 |   -6.60 2197 |  Northeastern
3058  Trenton Walters           =  -2.55       94  |   -1.79 3082 |   -0.76 2455 |  -26.78 3178 |  Niagara
3059  Joshua DeCady             =  -2.55      260  |   -1.21 2792 |   -1.34 2910 |  -12.45 2695 |  Hofstra
3060  Cortez Graham-Howard      =  -2.56      122  |   -1.19 2779 |   -1.37 2927 |  -26.59 3176 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  JJ Kelly                  =  -2.56      273  |   -1.18 2775 |   -1.38 2938 |  -10.81 2577 |  UTSA
3062  Jo Van Buggenhout         =  -2.56       92  |   -1.55 2986 |   -1.01 2713 |  -21.63 3081 |  Sacred Heart
3063  Aaron Powell              =  -2.56      198  |   -2.31 3189 |   -0.25 1932 |  -16.56 2921 |  Weber St.
3064  Michael Collins           =  -2.57      180  |   -0.65 2346 |   -1.92 3143 |   -7.29 2258 |  Lamar University
3065  Jacoi Hutchinson          =  -2.59      280  |   -1.43 2923 |   -1.16 2797 |  -11.56 2629 |  Troy
3066  Kedrick Osby              =  -2.60      255  |   -1.58 2999 |   -1.02 2723 |  -15.51 2867 |  LSU New Orleans
3067  Makoi Mabor Makoi         =  -2.61      224  |   -1.51 2966 |   -1.10 2772 |  -16.23 2908 |  Mercer
3068  Shaedon Simpson           =  -2.61      104  |   -1.49 2959 |   -1.11 2781 |  -21.91 3087 |  Saint Peter's
3069  Jordan Pennick            =  -2.61      308  |   -1.14 2749 |   -1.48 2984 |  -10.22 2528 |  Navy
3070  Andrew Austin             =  -2.62       98  |   -1.79 3075 |   -0.83 2521 |  -29.27 3198 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Ryan Archey               =  -2.62      164  |   -1.22 2796 |   -1.40 2945 |  -22.02 3092 |  N.C. Central
3072  Kieran Mullen             =  -2.62      149  |   -2.00 3142 |   -0.62 2321 |  -11.03 2602 |  Fla. Atlantic
3073  Cornelius Robinson Jr.    =  -2.63      183  |   -1.68 3051 |   -0.95 2666 |  -19.43 3022 |  Hampton
3074  DJ Davis                  =  -2.64      172  |   -1.14 2750 |   -1.50 2998 |  -27.16 3184 |  Jackson St.
3075  Ibrahima Traore           =  -2.64      229  |   -2.28 3183 |   -0.37 2062 |  -11.99 2660 |  Morgan St.
3076  Warren Marshall IV        =  -2.65      261  |   -1.02 2656 |   -1.63 3054 |  -21.52 3075 |  Oakland
3077  Tayshaun Wells            =  -2.66      194  |   -1.45 2936 |   -1.21 2831 |  -19.24 3018 |  Gardner-Webb
3078  Kenneth Chime             =  -2.67      238  |   -0.61 2309 |   -2.06 3164 |  -19.68 3029 |  West Ga.
3079  Aaron Hall                =  -2.68       93  |   -2.06 3151 |   -0.62 2324 |  -37.55 3231 |  Southern U.
3080  Gideon Ekukwai            =  -2.69      170  |   -1.04 2671 |   -1.65 3067 |   -9.86 2499 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Langston Reynolds         =  -2.69      254  |   -1.83 3099 |   -0.86 2559 |  -13.63 2771 |  Northern Colo.
3082  Alphonzo Billups III      =  -2.70      323  |   -1.18 2776 |   -1.52 3009 |   -6.91 2228 |  Longwood
3083  Derrian Ford              =  -2.70      263  |   -0.36 2047 |   -2.35 3204 |   -8.95 2408 |  Temple
3084  Trent Edwards             =  -2.72      285  |   -2.77 3222 |   +0.05 1581 |  -11.89 2653 |  Morgan St.
3085  Geon Hutchins             =  -2.72      180  |   -1.87 3111 |   -0.85 2534 |  -16.48 2919 |  UNI
3086  Bobby Gardner             =  -2.73      323  |   -1.75 3066 |   -0.98 2685 |  -23.53 3124 |  UMES
3087  Daniel Ntambwe            =  -2.73      185  |   -1.79 3079 |   -0.94 2647 |  -20.05 3045 |  Eastern Ill.
3088  Dramane Camara            =  -2.73      215  |   -0.98 2623 |   -1.75 3095 |  -20.57 3056 |  Norfolk St.
3089  Victor Vanderstraeten     =  -2.73      411  |   -1.47 2951 |   -1.26 2864 |  -14.31 2814 |  NJIT
3090  Aaron Davis               =  -2.73      177  |   -2.17 3170 |   -0.56 2259 |  -19.21 3015 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Tafara Gapare             =  -2.73      297  |   -1.92 3128 |   -0.82 2514 |  -19.50 3025 |  Coppin St.
3092  Chandler Davis            =  -2.73      180  |   -1.88 3112 |   -0.86 2548 |  -25.62 3160 |  Florida A&M
3093  Antonio Baker Jr.         =  -2.74       96  |   -0.74 2409 |   -2.00 3157 |  -37.46 3230 |  Florida A&M
3094  Nigel Thomas              =  -2.75      126  |   -1.49 2957 |   -1.26 2861 |  -35.27 3225 |  Alcorn
3095  Ewan Steele               =  -2.75      128  |   -2.15 3164 |   -0.61 2310 |  -25.36 3156 |  Stonehill
3096  Anton Safin               =  -2.77       86  |   -1.34 2880 |   -1.43 2957 |  -23.20 3115 |  California Baptist
3097  Devin Dinkins             =  -2.77      124  |   -1.67 3047 |   -1.10 2775 |  -14.51 2826 |  Delaware
3098  Jude Haigh                =  -2.78      142  |   -1.32 2868 |   -1.46 2972 |  -22.62 3108 |  Holy Cross
3099  Elijah Elliott            =  -2.79      218  |   -1.28 2842 |   -1.50 2999 |  -15.17 2856 |  North Florida
3100  Tayvion Tangiora          =  -2.79       96  |   -1.60 3015 |   -1.19 2811 |  -26.53 3175 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  London Maiden             =  -2.80      215  |   -2.20 3174 |   -0.60 2307 |  -20.97 3063 |  Detroit Mercy
3102  Eddie Cooke III           =  -2.80      223  |   -3.15 3230 |   +0.35 1225 |  -17.14 2943 |  Robert Morris
3103  Caden Hawkins             =  -2.81       89  |   -0.89 2535 |   -1.93 3147 |  -18.64 2997 |  Southern Ill.
3104  Jason Kimbrough Jr.       =  -2.82      287  |   -0.59 2292 |   -2.23 3185 |  -21.56 3078 |  Texas Southern
3105  Noah Limol                =  -2.82      117  |   -2.01 3144 |   -0.81 2506 |  -20.05 3044 |  Mount St. Mary's
3106  Hussain Williams          =  -2.83      194  |   -1.38 2901 |   -1.44 2969 |  -22.34 3100 |  Coppin St.
3107  Tyrell Bowles             =  -2.85      257  |   -2.44 3198 |   -0.41 2101 |  -16.64 2925 |  LIU
3108  Ralph Martino Jr.         =  -2.85      177  |   -1.21 2791 |   -1.64 3062 |  -26.19 3170 |  Florida A&M
3109  Jordan Lowery             =  -2.86      173  |   -1.13 2743 |   -1.73 3091 |  -20.77 3058 |  Cleveland St.
3110  JR Bartelus               =  -2.87      180  |   -2.59 3206 |   -0.28 1963 |  -19.38 3021 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Kahlil Singleton          =  -2.87      301  |   -1.37 2890 |   -1.50 2997 |  -14.60 2830 |  LSU New Orleans
3112  Godswill Erheriene        =  -2.88      296  |   -0.96 2601 |   -1.92 3142 |  -18.82 3002 |  UIW
3113  Jayden Mott               =  -2.89      153  |   -1.93 3133 |   -0.96 2669 |  -18.85 3006 |  Central Conn. St.
3114  Mark Butler               =  -2.90      309  |   -1.24 2814 |   -1.65 3070 |  -20.38 3052 |  Rider
3115  Tyler Spratt              =  -2.91      259  |   -1.52 2973 |   -1.38 2934 |  -20.55 3055 |  Detroit Mercy
3116  Devon Arlington           =  -2.92      227  |   -2.45 3199 |   -0.47 2164 |  -16.22 2907 |  Stonehill
3117  Khayri Dunn               =  -2.93      193  |   -0.64 2336 |   -2.29 3193 |  -17.14 2942 |  UNC Asheville
3118  Keenan Garner             =  -2.93      307  |   -0.57 2277 |   -2.36 3205 |  -12.83 2722 |  Central Mich.
3119  Sadiku Ibine Ayo          =  -2.93      180  |   -1.24 2815 |   -1.69 3079 |  -11.96 2659 |  Iona
3120  Nate Fouts                =  -2.93      279  |   -1.64 3033 |   -1.30 2881 |  -15.92 2884 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Cole Farrell              =  -2.94      211  |   -1.93 3136 |   -1.00 2704 |  -16.08 2894 |  Niagara
3122  Calvin Sirmans            =  -2.94      282  |   -1.29 2851 |   -1.65 3064 |  -29.11 3196 |  Alcorn
3123  Devin Booker              =  -2.94      239  |   -1.24 2805 |   -1.71 3086 |  -12.63 2710 |  La Salle
3124  Tai Hamilton              =  -2.97      102  |   -1.76 3069 |   -1.21 2829 |  -27.22 3185 |  Winthrop
3125  Christian Richardson      =  -2.97      159  |   -1.25 2820 |   -1.72 3088 |  -36.20 3228 |  Alcorn
3126  Bahsil Laster             =  -2.97      327  |   -1.60 3014 |   -1.37 2930 |  -18.18 2981 |  Norfolk St.
3127  Xavier Istomin-Monroe     =  -2.98      148  |   -0.97 2610 |   -2.01 3158 |  -28.70 3193 |  Detroit Mercy
3128  Jaden Ellis               =  -2.98      132  |   -1.47 2948 |   -1.51 3003 |  -18.69 3000 |  Army West Point
3129  Jah-Mel Bruce             =  -2.99      184  |   -1.45 2938 |   -1.54 3016 |  -20.33 3051 |  Nicholls
3130  James Dyson-Merwe         =  -3.00       89  |   -1.45 2935 |   -1.55 3024 |  -24.36 3140 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Denver Anglin             =  -3.00      343  |   -0.82 2483 |   -2.18 3179 |   -9.97 2509 |  Merrimack
3132  Tymias Williams           =  -3.01      314  |   -1.69 3053 |   -1.32 2896 |  -26.18 3169 |  Mississippi Val.
3133  Drey Carter               =  -3.01      178  |   -0.22 1914 |   -2.79 3228 |  -22.07 3094 |  North Ala.
3134  Jayme Mitchell Jr.        =  -3.02      153  |   -2.75 3219 |   -0.27 1955 |  -22.15 3097 |  Hampton
3135  Kehlin Farooq             =  -3.03      241  |   -0.29 1973 |   -2.74 3225 |  -23.96 3131 |  Texas Southern
3136  Kaden Rickard             =  -3.03      141  |   -1.40 2910 |   -1.63 3056 |   -9.86 2500 |  Kennesaw St.
3137  Kendall Blue              =  -3.03      184  |   -0.72 2399 |   -2.31 3199 |   -9.09 2420 |  St. Thomas (MN)
3138  Anthony Arrington, Jr.    =  -3.03      263  |   -1.33 2875 |   -1.70 3083 |  -13.10 2742 |  Mount St. Mary's
3139  AJ Dent                   =  -3.06      309  |   -2.68 3215 |   -0.38 2077 |  -14.91 2841 |  Nicholls
3140  Matt Anglo                =  -3.07      132  |   -1.00 2641 |   -2.07 3166 |  -34.25 3220 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Willie Foster             =  -3.09      223  |   -1.62 3027 |   -1.47 2981 |  -16.10 2897 |  Northern Ky.
3142  Justin Page               =  -3.10      167  |   -0.67 2356 |   -2.43 3216 |  -32.15 3213 |  Southern U.
3143  Jermaine Coleman          =  -3.10      114  |   -1.82 3090 |   -1.28 2870 |  -25.14 3150 |  Youngstown St.
3144  Teon Tindal               =  -3.12      127  |   -1.15 2755 |   -1.98 3152 |  -20.90 3062 |  South Carolina St.
3145  Devin Davenport           =  -3.14      133  |   -1.88 3118 |   -1.25 2857 |  -33.03 3215 |  Eastern Ill.
3146  Devin Ceaser              =  -3.14      210  |   -2.71 3217 |   -0.43 2120 |  -17.20 2945 |  UMBC
3147  Armari Carraway           =  -3.16      139  |   -1.17 2774 |   -1.98 3154 |  -27.06 3181 |  Chicago St.
3148  Lance Stone               =  -3.17      222  |   -1.50 2963 |   -1.67 3074 |  -22.26 3099 |  Detroit Mercy
3149  Geoff Sprouse             =  -3.18      319  |   -2.47 3201 |   -0.71 2417 |  -17.44 2955 |  Mercyhurst
3150  John Kelly                =  -3.18      260  |   -2.60 3207 |   -0.59 2291 |  -18.94 3012 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Khalil Farmer             =  -3.20      330  |   -1.31 2865 |   -1.88 3132 |  -19.95 3040 |  Rider
3152  Gabe Pickens              =  -3.21      107  |   -1.30 2855 |   -1.91 3141 |  -26.13 3168 |  New Mexico St.
3153  Dorian McMillian          =  -3.21      310  |   -2.93 3228 |   -0.28 1968 |  -24.03 3135 |  Jackson St.
3154  Caleb Williams            =  -3.22      226  |   -1.14 2752 |   -2.08 3168 |  -20.03 3043 |  Jacksonville
3155  Jalen Reed                =  -3.23       83  |   -2.21 3176 |   -1.03 2724 |  -19.88 3037 |  Michigan
3156  Nathan Ojukwu             =  -3.25      130  |   -0.94 2583 |   -2.31 3197 |  -26.01 3166 |  Northwestern St.
3157  James Jones               =  -3.25      208  |   -2.13 3162 |   -1.12 2785 |  -16.56 2922 |  Central Conn. St.
3158  Juaquin Dixon             =  -3.25      162  |   -2.08 3156 |   -1.17 2802 |  -24.86 3145 |  West Ga.
3159  Cahmai Crosby             =  -3.26      229  |   -2.05 3149 |   -1.22 2833 |  -19.75 3032 |  Omaha
3160  Taj Bryant                =  -3.27      200  |   -3.34 3237 |   +0.07 1564 |  -31.23 3207 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  DeAndre Craig             =  -3.27      307  |   -0.51 2215 |   -2.76 3226 |  -10.35 2541 |  Purdue Fort Wayne
3162  Chris Fields Jr.          =  -3.28      385  |   -0.94 2588 |   -2.34 3203 |  -21.93 3089 |  Oakland
3163  Paul McMillan IV          =  -3.29      242  |   -1.31 2864 |   -1.98 3153 |  -26.33 3172 |  Alabama St.
3164  Rob Diaz III              =  -3.30      303  |   -1.20 2786 |   -2.10 3169 |  -14.21 2809 |  North Dakota St.
3165  Daveyon Lydner            =  -3.30      124  |   -1.87 3107 |   -1.43 2960 |  -29.47 3200 |  Coppin St.
3166  Everett Barnes            =  -3.32      163  |   -2.26 3180 |   -1.07 2747 |  -23.28 3119 |  Loyola Maryland
3167  Kaden Stuckey             =  -3.36      139  |   -1.30 2859 |   -2.06 3163 |  -28.99 3194 |  Le Moyne
3168  Ben Kalonji               =  -3.38      221  |   -2.62 3209 |   -0.75 2449 |  -21.92 3088 |  Chicago St.
3169  Khalil Badru              =  -3.38      225  |   -0.46 2158 |   -2.93 3233 |  -14.30 2813 |  Vermont
3170  Tristen Wilson            =  -3.42      308  |   -2.66 3213 |   -0.76 2459 |  -15.37 2861 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Darrion Sutton            =  -3.43      190  |   -1.16 2766 |   -2.27 3190 |  -25.28 3154 |  Southeast Mo. St.
3172  Jordan Skyers             =  -3.44      348  |   -1.67 3045 |   -1.77 3103 |  -18.60 2996 |  Norfolk St.
3173  Danny Stephens            =  -3.46      239  |   -2.54 3204 |   -0.92 2629 |  -16.43 2916 |  Western Ill.
3174  Rex Stirling              =  -3.46      117  |   -1.78 3072 |   -1.68 3075 |  -33.28 3216 |  Jacksonville
3175  Zach Kraft                =  -3.46      244  |   -1.23 2802 |   -2.23 3186 |  -11.84 2651 |  North Dakota
3176  Victor Ezeh               =  -3.47      255  |   -2.40 3195 |   -1.07 2743 |  -25.77 3163 |  UMES
3177  Nicholas McLean           =  -3.47      178  |   -1.34 2884 |   -2.13 3173 |  -20.23 3050 |  Queens (NC)
3178  Michael Wilson Jr.        =  -3.47      378  |   -1.96 3138 |   -1.51 3002 |  -14.75 2834 |  Canisius
3179  Andre Pasha               =  -3.48      298  |   -2.40 3196 |   -1.08 2756 |  -14.77 2835 |  Bryant
3180  Jalen Brown               =  -3.49      188  |   -2.03 3146 |   -1.46 2976 |  -21.81 3084 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Clarence Massamba         =  -3.50      208  |   -1.60 3016 |   -1.89 3135 |  -10.04 2516 |  UC Davis
3182  Jacen Holloway            =  -3.53      332  |   -2.74 3218 |   -0.79 2493 |   -9.77 2486 |  Army West Point
3183  Tajae Jones               =  -3.55      148  |   -2.68 3214 |   -0.87 2572 |  -37.14 3229 |  Wagner
3184  Deraje Agbaosi            =  -3.59      295  |   -2.76 3221 |   -0.83 2524 |  -19.52 3026 |  Mercyhurst
3185  Grant Whitaker            =  -3.60      132  |   -1.04 2669 |   -2.56 3219 |  -28.26 3192 |  Bellarmine
3186  Mike James                =  -3.60      198  |   -1.84 3103 |   -1.76 3099 |  -31.35 3209 |  Alabama St.
3187  Nikk Williams             =  -3.60      175  |   -3.16 3231 |   -0.44 2133 |  -32.13 3212 |  Jackson St.
3188  Chas Lewless              =  -3.61      255  |   -1.91 3124 |   -1.70 3082 |  -21.36 3069 |  West Ga.
3189  LeBron Thomas             =  -3.61       89  |   -2.07 3152 |   -1.54 3018 |  -31.40 3211 |  Green Bay
3190  Carter Berg-McLean        =  -3.63      269  |   -2.07 3153 |   -1.56 3025 |  -17.69 2963 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Deondrea Lindsey          =  -3.63      178  |   -2.55 3205 |   -1.08 2750 |  -18.41 2989 |  Tennessee St.
3192  Juok Riak                 =  -3.64      132  |   -1.34 2881 |   -2.30 3196 |  -29.43 3199 |  Southern Utah
3193  Malek Robinson            =  -3.65      296  |   -2.11 3159 |   -1.54 3015 |  -19.47 3024 |  Chicago St.
3194  Tory James Jr.            =  -3.66      204  |   -1.79 3083 |   -1.86 3130 |  -31.23 3206 |  Mississippi Val.
3195  Brandon Weston            =  -3.67      217  |   -1.55 2987 |   -2.12 3172 |  -17.16 2944 |  Southern Miss.
3196  Jahmari Hamilton-Brown    =  -3.68      157  |   -2.15 3165 |   -1.52 3008 |  -45.99 3239 |  Ark.-Pine Bluff
3197  Braylon Johnson           =  -3.69      194  |   -1.29 2849 |   -2.40 3209 |  -41.47 3237 |  Ark.-Pine Bluff
3198  Trenton Ruth              =  -3.71      235  |   -2.14 3163 |   -1.56 3027 |  -19.28 3020 |  Stonehill
3199  Alvin Cole                =  -3.72      235  |   -2.80 3223 |   -0.91 2626 |  -29.00 3195 |  UMES
3200  Mario Tatum, Jr.          =  -3.72      369  |   -1.83 3096 |   -1.89 3136 |  -16.37 2913 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Davius Loury              =  -3.73      156  |   -2.64 3210 |   -1.10 2770 |  -29.51 3201 |  Chicago St.
3202  Aidan Richard             =  -3.74      320  |   -3.31 3235 |   -0.43 2118 |  -15.78 2879 |  Holy Cross
3203  Flash Burton              =  -3.75      276  |   -2.34 3191 |   -1.41 2949 |  -17.68 2962 |  UMBC
3204  Braylhan Thomas           =  -3.78      177  |   -2.17 3168 |   -1.60 3048 |  -34.53 3222 |  Alcorn
3205  Jackson Skipper           =  -3.78      165  |   -1.73 3063 |   -2.04 3161 |  -24.88 3146 |  Gardner-Webb
3206  Karris Bilal              =  -3.79      357  |   -2.39 3194 |   -1.40 2943 |  -21.84 3086 |  Texas Southern
3207  Josh Powell               =  -3.81      164  |   -2.16 3166 |   -1.65 3069 |  -35.83 3227 |  Alcorn
3208  Luke Mayberry             =  -3.84      140  |   -2.76 3220 |   -1.08 2758 |  -25.09 3149 |  Navy
3209  Ries Naugle               =  -3.84      309  |   -2.28 3184 |   -1.56 3026 |  -12.41 2690 |  USC Upstate
3210  Rayvon Griffith           =  -3.88      194  |   -0.31 2000 |   -3.56 3241 |  -21.56 3077 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Killian Gribben           =  -3.89      170  |   -2.43 3197 |   -1.46 2973 |  -23.82 3128 |  Maine
3212  Jesse Mcintosh            =  -3.89      163  |   -0.44 2142 |   -3.44 3240 |  -24.36 3139 |  William & Mary
3213  Daniel Dormu              =  -4.00      190  |   -1.82 3091 |   -2.18 3180 |  -33.46 3217 |  Southern U.
3214  Trey Thomas               =  -4.04      294  |   -1.98 3140 |   -2.07 3165 |  -29.15 3197 |  Alcorn
3215  MACALEAB.RICH             =  -4.05      140  |   -2.29 3186 |   -1.75 3098 |  -46.56 3241 |  Ark.-Pine Bluff
3216  Kean Webb                 =  -4.11      187  |   -2.20 3173 |   -1.90 3139 |  -24.16 3138 |  UAlbany
3217  Ben Pearce                =  -4.13      324  |   -2.20 3175 |   -1.93 3146 |  -13.59 2769 |  Manhattan
3218  Jaden Miller              =  -4.14      172  |   -0.90 2548 |   -3.24 3239 |  -33.57 3218 |  Eastern Ill.
3219  Vince Buzelis             =  -4.15      330  |   -1.86 3104 |   -2.29 3194 |  -11.07 2605 |  South Dakota
3220  Josh Pratt                =  -4.16      236  |   -2.25 3179 |   -1.91 3140 |   -8.47 2358 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Jai’chaunn Hayes          =  -4.22      297  |   -2.00 3143 |   -2.21 3183 |  -39.97 3234 |  Ark.-Pine Bluff
3222  Jahseem Felton            =  -4.22      136  |   -1.90 3123 |   -2.32 3200 |  -40.94 3235 |  Alcorn
3223  Drew McKenna              =  -4.28      236  |   -3.27 3232 |   -1.01 2710 |  -17.65 2960 |  New Hampshire
3224  Pavle Stosic              =  -4.32      140  |   -1.54 2980 |   -2.78 3227 |  -30.35 3204 |  FDU
3225  Treven Raymon             =  -4.32      162  |   -2.61 3208 |   -1.70 3084 |  -21.98 3090 |  South Carolina St.
3226  Bryce Baker               =  -4.32      359  |   -1.09 2721 |   -3.23 3238 |  -22.12 3096 |  Rider
3227  Gabriel Martinez          =  -4.36      264  |   -1.91 3127 |   -2.44 3217 |  -31.28 3208 |  Mississippi Val.
3228  CJ Smith                  =  -4.39      282  |   -1.81 3087 |   -2.58 3220 |  -39.70 3233 |  Ark.-Pine Bluff
3229  Preist Ryan               =  -4.49      360  |   -2.85 3226 |   -1.65 3063 |  -16.68 2928 |  Canisius
3230  Micah Bell                =  -4.50      209  |   -2.46 3200 |   -2.04 3160 |  -31.38 3210 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Patrick O'Brien           =  -4.54      194  |   -3.73 3242 |   -0.81 2509 |  -26.01 3167 |  Bucknell
3232  Marqueas Bell             =  -4.63      217  |   -1.83 3097 |   -2.80 3229 |  -25.86 3164 |  Southeast Mo. St.
3233  Dayjaun Anderson          =  -4.66      398  |   -1.49 2958 |   -3.17 3237 |  -22.10 3095 |  ULM
3234  Ma'Kye Taylor             =  -4.74      252  |   -2.87 3227 |   -1.87 3131 |  -34.02 3219 |  Alcorn
3235  Clinton Efinda            =  -4.77      367  |   -1.88 3117 |   -2.89 3232 |  -16.92 2935 |  Canisius
3236  Markus Blackwell          =  -4.90      111  |   -3.32 3236 |   -1.58 3038 |  -46.01 3240 |  Eastern Ill.
3237  Daisean Williford         =  -5.09      303  |   -2.08 3154 |   -3.01 3235 |  -27.29 3186 |  Florida A&M
3238  Jalen Tatum               =  -5.15      405  |   -3.29 3234 |   -1.86 3129 |  -38.03 3232 |  Ark.-Pine Bluff
3239  Jaden Kempson             =  -5.21      314  |   -3.69 3241 |   -1.52 3006 |  -27.14 3183 |  Florida A&M
3240  Kalli Johnson             =  -5.42      243  |   -2.36 3192 |   -3.07 3236 |  -43.92 3238 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Saadiq Moore              =  -6.02      248  |   -3.62 3239 |   -2.40 3210 |  -34.36 3221 |  UMES
3242  Creed Williamson          =  -7.39      323  |   -3.56 3238 |   -3.83 3242 |  -48.01 3242 |  Ark.-Pine Bluff
```
