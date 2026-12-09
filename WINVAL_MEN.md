# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-07. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 07 Monday, 1617 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 69+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.7 points
per 40 minutes; pace = 70.1 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.79      316  |   +3.24   22 |   +3.55    5 |  +31.32   18 |  Vanderbilt
   2  Quinn Ellis               =  +6.71      341  |   +3.60   10 |   +3.11   12 |  +24.46   92 |  St. John's (NY)
   3  Dedan Thomas Jr.          =  +6.31      305  |   +3.19   25 |   +3.11   11 |  +29.35   27 |  Houston
   4  Andrej Stojakovic         =  +5.88      274  |   +4.84    1 |   +1.04  536 |  +32.07   10 |  Illinois
   5  Motiejus Krivas           =  +5.67      295  |   +3.25   20 |   +2.41   42 |  +22.23  135 |  Arizona
   6  Zavier Zens               =  +5.63      223  |   +3.57   12 |   +2.05   89 |  +34.93    6 |  Illinois
   7  Tounde Yessoufou          =  +5.48      262  |   +1.98  189 |   +3.50    6 |  +26.11   66 |  St. John's (NY)
   8  Thijs De Ridder           =  +5.19      286  |   +3.13   26 |   +2.06   87 |  +25.02   82 |  Virginia
   9  Joseph Tugler             =  +5.15      251  |   +2.64   59 |   +2.51   34 |  +28.77   34 |  Houston
  10  Tre Singleton             =  +5.13      269  |   +1.88  219 |   +3.25    8 |  +22.02  141 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Brady Koehler             =  +5.11      323  |   +3.94    3 |   +1.17  441 |  +17.70  290 |  Notre Dame
  12  Isaac Asuma               =  +5.07      279  |   +3.00   31 |   +2.07   83 |  +20.54  178 |  Minnesota
  13  Tre White                 =  +5.02      290  |   +2.30  120 |   +2.72   24 |  +22.73  124 |  Kansas
  14  Jaeden Mustaf             =  +5.01      288  |   +2.19  138 |   +2.82   20 |  +27.52   44 |  Indiana
  15  Asim Djulovic             =  +5.01      278  |   +3.70    8 |   +1.31  357 |  +19.86  195 |  Butler
  16  Eric Dailey Jr.           =  +4.91      290  |   +2.54   71 |   +2.37   49 |  +24.93   85 |  UCLA
  17  Austin Goosby             =  +4.88      246  |   +1.15  574 |   +3.73    2 |  +29.14   30 |  Texas
  18  Cayden Boozer             =  +4.88      199  |   +2.00  183 |   +2.88   18 |  +25.97   68 |  Duke
  19  Simon Majok               =  +4.86      139  |   +1.81  243 |   +3.05   14 |  +31.87   12 |  Nevada
  20  Quentin Coleman           =  +4.85      244  |   +4.41    2 |   +0.44 1108 |  +29.08   31 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Tyran Stokes              =  +4.83      224  |   +1.91  208 |   +2.92   17 |  +25.00   83 |  Kansas
  22  Darren Harris             =  +4.73      293  |   +3.87    5 |   +0.86  682 |  +26.54   60 |  Indiana
  23  Caleb Holt                =  +4.71      327  |   +2.67   54 |   +2.03   95 |  +18.52  248 |  Arizona
  24  Pryce Sandfort            =  +4.69      281  |   +3.90    4 |   +0.78  751 |  +21.37  154 |  Nebraska
  25  Ace Glass III             =  +4.68      245  |   +2.78   38 |   +1.90  120 |  +31.34   17 |  Vanderbilt
  26  Shelton Henderson         =  +4.67      327  |   +0.99  686 |   +3.68    3 |  +26.19   64 |  Miami (FL)
  27  Donovan Dent              =  +4.65      353  |   +2.13  152 |   +2.52   33 |  +22.55  129 |  LSU
  28  J.P. Estrella             =  +4.65      275  |   +3.58   11 |   +1.07  511 |  +14.70  419 |  Michigan
  29  Sebastian Williams-Adams  =  +4.65      243  |   +2.78   39 |   +1.87  127 |  +31.31   19 |  Vanderbilt
  30  Narcisse Ngoy             =  +4.65      144  |   +1.34  454 |   +3.30    7 |  +31.78   15 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jaylen Petty              =  +4.63      279  |   +2.23  134 |   +2.40   46 |  +24.53   91 |  UCLA
  32  Ethan Brown               =  +4.62      261  |   +3.22   23 |   +1.41  312 |  +30.36   23 |  Illinois
  33  Sam Lewis                 =  +4.62      287  |   +2.24  133 |   +2.39   47 |  +23.03  118 |  Virginia
  34  Urban Klavzar             =  +4.60      237  |   +2.76   42 |   +1.84  138 |  +21.27  156 |  Florida
  35  Baye Ndongo               =  +4.60      299  |   +2.27  127 |   +2.33   56 |  +21.04  164 |  Pittsburgh
  36  Toni Bryant               =  +4.58      265  |   +2.22  135 |   +2.36   52 |  +26.86   54 |  Missouri
  37  Amari Allen               =  +4.58      271  |   +2.51   77 |   +2.07   84 |  +13.82  467 |  Alabama
  38  Jermaine O'Neal Jr.       =  +4.58      143  |   +2.56   66 |   +2.02  101 |  +35.88    4 |  SMU
  39  Jeremy Dent-Smith         =  +4.57      269  |   +3.61    9 |   +0.96  601 |  +16.27  349 |  Saint Mary's (CA)
  40  Ben Henshall              =  +4.49      223  |   +2.31  116 |   +2.19   64 |  +25.08   81 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Mercy Miller              =  +4.42      277  |   +3.28   18 |   +1.14  468 |  +26.91   53 |  Houston
  42  Jalil Bethea              =  +4.41      190  |   +2.03  176 |   +2.38   48 |  +25.72   73 |  Pittsburgh
  43  Jacob Walker              =  +4.36      273  |   +2.87   34 |   +1.48  267 |  +21.83  146 |  Oklahoma St.
  44  Dovydas Butka             =  +4.29      302  |   +2.14  149 |   +2.15   69 |  +15.21  395 |  Boise St.
  45  Michael Ruzic             =  +4.28      235  |   +2.38   97 |   +1.90  119 |  +28.33   38 |  LSU
  46  Mason Falslev             =  +4.28      284  |   +3.25   21 |   +1.03  547 |  +27.34   48 |  Utah St.
  47  Dallin Hall               =  +4.27      294  |   +3.29   17 |   +0.98  579 |  +26.80   57 |  Utah St.
  48  Robert Wright III         =  +4.26      154  |   +3.71    7 |   +0.55  998 |  +29.87   25 |  BYU
  49  Chase Foster              =  +4.21      287  |   +2.57   64 |   +1.65  209 |  +20.71  174 |  Pittsburgh
  50  Adam Clark                =  +4.20      292  |   +1.85  230 |   +2.35   53 |  +20.67  176 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Kashie Natt               =  +4.14      272  |   +2.75   45 |   +1.40  322 |  +21.02  166 |  Oklahoma St.
  52  Alijah Arenas             =  +4.13      331  |   +2.30  117 |   +1.83  140 |  +18.58  244 |  Southern California
  53  Kael Combs                =  +4.12      161  |   +2.50   79 |   +1.62  219 |  +26.38   62 |  Iowa
  54  Jalen Shelley             =  +4.12      246  |   +2.72   48 |   +1.40  318 |  +22.59  127 |  Texas A&M
  55  Luka Bogavac              =  +4.12      147  |   +2.32  112 |   +1.80  158 |  +29.04   32 |  Oklahoma St.
  56  Damon Wilkinson           =  +4.10      162  |   +1.99  184 |   +2.10   77 |  +28.05   39 |  Nebraska
  57  Tomislav Ivisic           =  +4.10      212  |   +3.20   24 |   +0.90  645 |  +32.07   11 |  Illinois
  58  Adrien Stevens            =  +4.09      269  |   +2.35  104 |   +1.75  175 |  +18.77  234 |  Marquette
  59  Isaiah Johnson            =  +4.06      262  |   +2.26  128 |   +1.80  152 |  +23.76  109 |  Texas
  60  Juke Harris               =  +4.05      250  |   +1.07  629 |   +2.98   16 |  +17.62  297 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jake Hall                 =  +4.04      254  |   +2.02  178 |   +2.03   96 |  +17.04  321 |  New Mexico
  62  Joe Philon III            =  +4.04      201  |   +2.05  170 |   +1.98  107 |  +28.51   36 |  UCLA
  63  Jacob Cofie               =  +4.02      215  |   +1.53  357 |   +2.49   35 |  +23.78  106 |  Southern California
  64  Peter Bandelj             =  +3.99      208  |   +1.33  464 |   +2.66   27 |  +20.51  179 |  Nevada
  65  Brent Bland               =  +3.98      178  |   +2.45   87 |   +1.53  249 |  +30.71   21 |  Miami (FL)
  66  Jeremy Fears Jr.          =  +3.97      258  |   +1.93  201 |   +2.04   94 |  +18.67  237 |  Michigan St.
  67  Paul Djobet               =  +3.95      291  |   +2.65   56 |   +1.30  362 |  +22.20  136 |  Texas St.
  68  DJ Hall                   =  +3.94      277  |   +3.08   27 |   +0.86  684 |  +22.18  137 |  Texas St.
  69  Chandler Bing             =  +3.94      256  |   +2.65   55 |   +1.29  368 |  +28.35   37 |  Vanderbilt
  70  Caleb Gaskins             =  +3.93      230  |   +1.40  424 |   +2.53   31 |  +31.60   16 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  David Punch               =  +3.93      250  |   +2.50   80 |   +1.43  296 |  +25.26   78 |  Texas
  72  Moustapha Thiam           =  +3.91      229  |   +2.38   98 |   +1.53  251 |  +15.22  393 |  Michigan
  73  Dra Gibbs-Lawhorn         =  +3.91      217  |   +1.95  193 |   +1.95  113 |  +23.25  116 |  Texas Tech
  74  Bryce Lindsay             =  +3.90      260  |   +2.75   44 |   +1.14  462 |  +24.25   96 |  Indiana
  75  Collin Chandler           =  +3.89      267  |   +3.43   14 |   +0.46 1086 |  +19.38  214 |  BYU
  76  Thomas Dowd               =  +3.88      228  |   +0.75  887 |   +3.14   10 |  +20.03  190 |  Auburn
  77  Josh Clark                =  +3.85      134  |   +2.20  137 |   +1.65  207 |  +30.33   24 |  Marquette
  78  Matas Vokietaitis         =  +3.85      235  |   +1.60  331 |   +2.25   59 |  +26.34   63 |  Texas
  79  Cruz Davis                =  +3.85      275  |   +0.64  987 |   +3.21    9 |  +20.77  173 |  Texas Tech
  80  Brandon Williams          =  +3.85      174  |   +2.14  147 |   +1.71  189 |  +32.69    8 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Damarion Dennis           =  +3.82      157  |   +1.08  620 |   +2.74   23 |  +29.03   33 |  Texas Tech
  82  David Iweze               =  +3.81      103  |   +2.34  109 |   +1.47  275 |  +35.86    5 |  Cincinnati
  83  Royce Parham              =  +3.80      275  |   +2.07  167 |   +1.74  177 |  +18.28  261 |  Marquette
  84  Berke Buyuktuncel         =  +3.79      249  |   +2.73   46 |   +1.05  524 |  +27.21   51 |  Vanderbilt
  85  Tae Simmons               =  +3.78      206  |   +2.64   60 |   +1.14  467 |  +20.39  184 |  San Diego St.
  86  Thomas Haugh              =  +3.77      316  |   +2.86   35 |   +0.91  635 |  +14.08  452 |  Florida
  87  Jason Rivera-Torres       =  +3.77      216  |   +1.35  452 |   +2.43   40 |  +21.09  163 |  High Point
  88  Solomon Callaghan         =  +3.76      269  |   +2.60   61 |   +1.16  448 |  +27.07   52 |  Utah St.
  89  Sonny Wilson              =  +3.76      319  |   +2.81   37 |   +0.95  607 |  +15.47  380 |  South Fla.
  90  Trey Kaufman-Renn         =  +3.74      261  |   +0.92  756 |   +2.83   19 |  +21.13  159 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Elijah Perryman           =  +3.74      166  |   +2.51   75 |   +1.23  412 |  +24.89   87 |  Cincinnati
  92  Keanu Dawes               =  +3.74      216  |   +1.98  187 |   +1.75  173 |  +23.50  112 |  Kansas
  93  Stefan Vaaks              =  +3.73      230  |   +2.45   88 |   +1.28  373 |  +29.54   26 |  Illinois
  94  Robert Fields             =  +3.73      248  |   +2.38   96 |   +1.34  342 |  +22.94  120 |  Texas St.
  95  Mason Williams            =  +3.71      240  |   +1.88  218 |   +1.84  139 |  +18.65  238 |  Seattle U
  96  Jonathan Powell           =  +3.70      364  |   +1.52  365 |   +2.18   65 |  +17.45  300 |  Pittsburgh
  97  Brayden Shorter           =  +3.69      249  |   +1.35  450 |   +2.34   55 |  +24.11   99 |  Murray St.
  98  Vincent Iwuchukwu         =  +3.68      220  |   +3.35   16 |   +0.33 1232 |  +18.99  228 |  Georgetown
  99  Patrick Ngongba           =  +3.66      247  |   +1.66  299 |   +2.00  104 |  +19.20  218 |  Duke
 100  Trevin Jirak              =  +3.65      147  |   +3.05   29 |   +0.60  939 |  +27.44   46 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Sam Alexis                =  +3.64      177  |   +2.30  119 |   +1.34  344 |  +27.95   41 |  Indiana
 102  Ivan Kharchenkov          =  +3.64      323  |   +2.17  143 |   +1.47  280 |  +14.75  411 |  Arizona
 103  Tamin Lipsey              =  +3.62      269  |   -0.39 2141 |   +4.01    1 |  +19.81  199 |  Iowa St.
 104  Warren Keel               =  +3.60      223  |   +2.36  102 |   +1.24  399 |   +7.94  882 |  Radford
 105  Abdi Bashir Jr.           =  +3.59      251  |   +2.35  103 |   +1.24  397 |  +25.18   79 |  LSU
 106  Braylon Mullins           =  +3.57      212  |   +2.42   89 |   +1.16  454 |  +16.77  334 |  UConn
 107  Na'jai Hines              =  +3.56      184  |   +2.55   68 |   +1.01  559 |  +19.15  220 |  UConn
 108  John Mobley Jr.           =  +3.55      321  |   +2.55   69 |   +1.00  565 |  +12.76  529 |  Ohio St.
 109  Mihailo Petrovic          =  +3.55      194  |   +1.14  581 |   +2.41   44 |  +19.01  225 |  Seton Hall
 110  Cooper Koch               =  +3.54      223  |   +2.13  151 |   +1.41  306 |  +20.94  168 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Martin Somerville         =  +3.54      182  |   +1.65  305 |   +1.89  122 |  +21.69  150 |  West Virginia
 112  Ryder Frost               =  +3.53      142  |   +1.51  374 |   +2.03   97 |  +31.86   13 |  George Washington
 113  Jordan Scott              =  +3.51      210  |   +1.65  306 |   +1.86  130 |  +17.63  296 |  Michigan St.
 114  Coen Carr                 =  +3.50      199  |   +1.75  265 |   +1.75  174 |  +19.65  205 |  Michigan St.
 115  Adonis Ratliff            =  +3.49      200  |   +1.76  259 |   +1.73  178 |  +24.80   89 |  Southern California
 116  Layden Blocker            =  +3.49      247  |   +0.71  927 |   +2.78   21 |  +18.33  258 |  DePaul
 117  Seth Trimble              =  +3.49      245  |   +1.85  229 |   +1.63  214 |  +11.24  633 |  Louisville
 118  Hampton Sanders           =  +3.48      200  |   +2.53   72 |   +0.95  608 |  +17.29  309 |  Columbia
 119  Quentin Jones             =  +3.48      320  |   +2.40   93 |   +1.08  500 |  +13.89  463 |  Saint Louis
 120  Kellen Pickett            =  +3.45      283  |   +2.31  114 |   +1.14  465 |  +14.70  421 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Mo Dioubate               =  +3.44      247  |   +1.84  232 |   +1.60  224 |  +23.26  115 |  LSU
 122  Brian Carter Jr.          =  +3.43      228  |   +1.63  317 |   +1.81  151 |   +8.81  824 |  William & Mary
 123  Nasir Meyer               =  +3.43      265  |   +1.45  395 |   +1.98  111 |  +18.27  262 |  Wyoming
 124  Cale Jacobsen             =  +3.41      243  |   +1.09  613 |   +2.32   57 |  +18.18  267 |  Nebraska
 125  Corey Hadnot II           =  +3.38      167  |   +1.18  557 |   +2.20   62 |  +30.40   22 |  Houston
 126  Ben Hammond               =  +3.38      272  |   +2.28  124 |   +1.10  495 |  +15.01  405 |  Virginia Tech
 127  Kevair Kennedy            =  +3.35      330  |   +2.37  100 |   +0.98  578 |  +14.04  456 |  Wake Forest
 128  Leroy Blyden Jr.          =  +3.35      290  |   +0.93  744 |   +2.42   41 |  +19.12  222 |  Kansas
 129  Blake Barkley             =  +3.34      194  |   +2.05  171 |   +1.29  367 |  +19.61  208 |  Grand Canyon
 130  Jayden Ross               =  +3.30      230  |   +1.74  270 |   +1.56  241 |  +15.62  372 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jackson Shelstad          =  +3.29      331  |   +1.62  318 |   +1.67  202 |   +9.89  750 |  Louisville
 132  Alex Condon               =  +3.29      285  |   +1.80  249 |   +1.49  265 |  +14.36  438 |  Florida
 133  Rodney Rice               =  +3.28      341  |   +1.51  372 |   +1.77  168 |  +17.26  311 |  Southern California
 134  Javan Buchanan            =  +3.28      174  |   +1.19  549 |   +2.09   80 |  +20.84  171 |  West Virginia
 135  Acaden Lewis              =  +3.27      360  |   +1.37  438 |   +1.89  121 |  +23.28  114 |  Miami (FL)
 136  Jordan Burks              =  +3.26      235  |   +2.76   41 |   +0.49 1048 |  +20.23  187 |  Oklahoma St.
 137  Somto Cyril               =  +3.26      224  |   +0.90  776 |   +2.36   50 |  +27.69   42 |  Miami (FL)
 138  Santiago Trouet           =  +3.26      190  |   +1.20  538 |   +2.06   88 |  +24.04  102 |  Ole Miss
 139  Arafan Diane              =  +3.25      143  |   +1.19  548 |   +2.06   86 |  +32.17    9 |  Houston
 140  Colin Porter              =  +3.25      120  |   +2.21  136 |   +1.03  545 |  +26.11   65 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Michael Gray Jr.          =  +3.24      171  |   +1.08  625 |   +2.17   68 |  +18.33  259 |  Wichita St.
 142  William Berg              =  +3.24      254  |   +1.73  271 |   +1.51  257 |  +16.50  341 |  Wichita St.
 143  Braden Huff               =  +3.24      257  |   +2.32  113 |   +0.92  623 |  +11.80  600 |  Gonzaga
 144  Ryan Prather Jr.          =  +3.23      270  |   +1.38  435 |   +1.85  131 |  +18.37  256 |  Iowa St.
 145  Chance Mallory            =  +3.23      291  |   +2.69   52 |   +0.54 1006 |  +19.45  211 |  Virginia
 146  Andrija Jelavic           =  +3.23      240  |   +1.97  190 |   +1.26  391 |  +15.09  400 |  Ohio St.
 147  MJ Collins                =  +3.23      267  |   +1.73  272 |   +1.50  263 |  +17.85  280 |  Cincinnati
 148  Thierry Darlan            =  +3.21      227  |   +3.07   28 |   +0.14 1492 |  +12.90  519 |  Santa Clara
 149  Jeremiah Wilkinson        =  +3.19      184  |   +0.83  825 |   +2.36   51 |  +21.92  143 |  Arkansas
 150  Daniel Freitag            =  +3.19      252  |   +2.69   51 |   +0.49 1047 |  +20.32  185 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Lucas Morillo             =  +3.18       81  |   +1.77  258 |   +1.41  314 |  +44.76    1 |  Illinois
 152  Flory Bidunga             =  +3.17      279  |   +2.69   49 |   +0.48 1066 |  +10.52  695 |  Louisville
 153  Churchill Abass           =  +3.17      141  |   +2.68   53 |   +0.50 1042 |  +18.92  231 |  UCF
 154  Davi Remagen              =  +3.17      229  |   +1.69  285 |   +1.49  266 |  +10.26  722 |  UT Martin
 155  Omari Witherspoon         =  +3.17      217  |   +0.38 1236 |   +2.78   22 |  +24.30   95 |  George Washington
 156  Jesse McCulloch           =  +3.17       90  |   +1.79  252 |   +1.37  330 |  +28.71   35 |  Michigan St.
 157  Tyler Boston              =  +3.16      293  |   +0.08 1588 |   +3.09   13 |  +15.54  376 |  Seattle U
 158  Luke Almodovar            =  +3.16      217  |   +2.64   58 |   +0.52 1025 |   +9.37  785 |  Memphis
 159  Jordan Butler             =  +3.16      141  |   +1.49  381 |   +1.67  200 |  +19.33  215 |  Furman
 160  Jamichael Stillwell       =  +3.15      150  |   +1.38  437 |   +1.77  164 |  +22.99  119 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Chase McCarty             =  +3.15      163  |   +1.17  562 |   +1.98  110 |  +25.78   71 |  Houston
 162  Sadiq White Jr.           =  +3.15      203  |   +1.33  466 |   +1.82  145 |  +14.58  427 |  Syracuse
 163  Samet Yigitoglu           =  +3.13      218  |   +1.52  362 |   +1.61  223 |  +25.78   72 |  Indiana
 164  Trent Pierce              =  +3.12      248  |   +1.83  234 |   +1.30  365 |  +22.05  139 |  Missouri
 165  Nojus Indrusaitis         =  +3.12      236  |   +2.10  158 |   +1.01  556 |  +11.76  605 |  California
 166  Baba Oladotun             =  +3.11      170  |   +1.42  410 |   +1.69  193 |  +15.53  377 |  Maryland
 167  Ahmad Nowell              =  +3.11      189  |   +2.72   47 |   +0.38 1174 |  +18.36  257 |  VCU
 168  Isiah Harwell             =  +3.11      228  |   +2.31  115 |   +0.80  737 |  +12.86  524 |  Gonzaga
 169  JJ Andrews                =  +3.10      170  |   +1.76  260 |   +1.34  345 |  +19.82  198 |  Arkansas
 170  Dante Allen               =  +3.10      306  |   +1.58  339 |   +1.52  252 |  +22.82  123 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  JJ Mandaquit              =  +3.10      322  |   +1.30  485 |   +1.80  156 |  +14.54  432 |  Arizona
 172  Armelo Boone              =  +3.09      229  |   +0.62 1012 |   +2.48   36 |   +6.64  971 |  Western Ky.
 173  Rihards Vavers            =  +3.09      305  |   +2.01  179 |   +1.08  506 |   +8.24  861 |  Memphis
 174  Antwone Woolfolk          =  +3.09      186  |   +0.92  755 |   +2.17   67 |  +16.80  331 |  Miami (OH)
 175  Elijah Williams           =  +3.09      189  |   +2.29  123 |   +0.79  741 |  +20.39  182 |  Baylor
 176  John Blackwell            =  +3.07      259  |   +0.99  683 |   +2.08   82 |  +16.98  324 |  Duke
 177  DJ Thomas                 =  +3.06      231  |   +0.41 1217 |   +2.66   28 |  +17.36  303 |  TCU
 178  Braedan Lue               =  +3.06      155  |   +1.06  638 |   +2.00  105 |  +19.62  206 |  Tennessee
 179  Dame Sarr                 =  +3.04      241  |   +0.96  716 |   +2.09   79 |  +18.12  271 |  Duke
 180  Anthony Robinson II       =  +3.04      229  |   +1.93  202 |   +1.11  481 |  +20.41  181 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Damarius Owens            =  +3.04      149  |   +1.32  469 |   +1.72  184 |  +24.40   93 |  Marquette
 182  BJ Davis                  =  +3.04      302  |   +0.90  777 |   +2.14   70 |   +9.99  743 |  Creighton
 183  Tim Ibukunoluwa           =  +3.03      363  |   +2.41   91 |   +0.63  904 |   +8.42  849 |  Siena
 184  Brandon Bass Jr.          =  +3.03      167  |   +2.35  105 |   +0.68  840 |  +23.78  107 |  Florida St.
 185  Rylan Griffen             =  +3.02      237  |   +0.31 1322 |   +2.71   25 |  +17.87  279 |  Texas A&M
 186  Kur Teng                  =  +3.02      141  |   +2.47   85 |   +0.55  995 |  +23.77  108 |  Michigan St.
 187  Brandon Benjamin          =  +3.02      191  |   +0.91  763 |   +2.11   74 |  +21.17  157 |  Boston College
 188  Nikola Kusturica          =  +3.01      295  |   +1.74  267 |   +1.27  385 |  +19.81  201 |  UCLA
 189  Isaac Garrett             =  +3.01      250  |   +2.09  164 |   +0.92  627 |  +18.55  247 |  High Point
 190  Jamichael Davis           =  +3.00      160  |   +2.42   90 |   +0.58  959 |  +17.34  305 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Tyler Tejada              =  +2.99      247  |   +2.16  144 |   +0.83  706 |  +17.77  288 |  Cincinnati
 192  Tyshawn Archie            =  +2.99      123  |   +1.31  476 |   +1.68  198 |  +34.52    7 |  Texas A&M
 193  Tristan Reed              =  +2.99      175  |   +1.81  244 |   +1.18  433 |  +17.44  302 |  Mississippi St.
 194  Preston Edmead            =  +2.98      297  |   +3.36   15 |   -0.39 2160 |  +16.67  336 |  NC State
 195  Keyshawn Hall             =  +2.98      314  |   +2.05  169 |   +0.92  620 |  +18.61  241 |  St. John's (NY)
 196  Jayden Leverett           =  +2.97       85  |   +1.16  573 |   +1.82  144 |  +36.84    3 |  Vanderbilt
 197  Miles Sadler              =  +2.97      244  |   +2.05  172 |   +0.93  618 |  +15.83  359 |  West Virginia
 198  Jakai Newton              =  +2.97      264  |   +0.87  802 |   +2.10   78 |   +7.88  887 |  UMass Lowell
 199  Oziyah Sellers            =  +2.96      307  |   +1.32  473 |   +1.65  208 |  +12.74  532 |  SMU
 200  Derek Dixon               =  +2.96      328  |   +1.60  329 |   +1.36  335 |  +14.38  437 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Jaylen Crocker-Johnson    =  +2.95      239  |   +2.86   36 |   +0.09 1552 |  +16.89  328 |  Minnesota
 202  Sananda Fru               =  +2.95      233  |   -0.06 1755 |   +3.01   15 |  +18.60  242 |  Marquette
 203  Zak Smrekar               =  +2.95      302  |   +1.82  235 |   +1.13  472 |  +15.11  398 |  Boston College
 204  Kyler Theophile           =  +2.95      209  |   +1.72  274 |   +1.22  414 |  +13.75  470 |  Kennesaw St.
 205  Mike McNair, Jr.          =  +2.93      247  |   +2.34  108 |   +0.60  940 |  +10.55  689 |  Maryland
 206  Dylan Mingo               =  +2.93      219  |   +1.52  367 |   +1.42  303 |  +17.83  281 |  Baylor
 207  Kimani Hamilton           =  +2.92      250  |   +1.52  364 |   +1.40  315 |  +13.67  476 |  Mississippi St.
 208  Rodney Brown Jr.          =  +2.90      167  |   +0.89  787 |   +2.02  100 |  +19.68  204 |  Seton Hall
 209  Jack Stanton              =  +2.90      229  |   +1.85  227 |   +1.05  530 |   +8.47  847 |  Princeton
 210  Aaron McGee               =  +2.90      243  |   +1.52  361 |   +1.38  329 |  +14.66  423 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Juan Fernández            =  +2.90      229  |   +1.17  564 |   +1.73  179 |  +16.42  342 |  South Carolina
 212  Lincoln Williams          =  +2.89      138  |   +2.26  129 |   +0.63  896 |  +29.14   29 |  Illinois
 213  Delrecco Gillespie        =  +2.88      223  |   +1.58  337 |   +1.30  364 |  +22.83  122 |  Houston
 214  Lateef Patrick Jr         =  +2.87      282  |   +3.04   30 |   -0.17 1888 |  +11.86  597 |  Fordham
 215  Latrell Davis             =  +2.86      267  |   +2.37   99 |   +0.49 1055 |  +14.12  448 |  San Diego St.
 216  Tyler Betsey              =  +2.86      250  |   +2.69   50 |   +0.17 1458 |  +17.05  319 |  BYU
 217  Evan Ipsaro               =  +2.86      210  |   +1.75  264 |   +1.11  487 |  +15.14  397 |  Miami (OH)
 218  Dillon Battie             =  +2.85      228  |   +2.34  107 |   +0.51 1033 |  +15.10  399 |  Wichita St.
 219  Taj DeGourville           =  +2.85      157  |   +1.17  566 |   +1.68  196 |  +22.12  138 |  Nebraska
 220  Will Hornseth             =  +2.84      230  |   +2.18  140 |   +0.66  857 |  +26.83   56 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Isaiah Denis              =  +2.84      113  |   +1.44  403 |   +1.40  319 |  +21.32  155 |  North Carolina
 222  Markus Burton             =  +2.84      282  |   +2.03  174 |   +0.81  726 |  +22.34  133 |  Indiana
 223  François Wibaut           =  +2.83      160  |   +1.41  419 |   +1.42  299 |  +19.84  197 |  Penn St.
 224  Antwane Daniels           =  +2.82      132  |   +0.56 1070 |   +2.27   58 |  +17.14  315 |  Kennesaw St.
 225  Jasper Johnson            =  +2.82      159  |   +0.96  715 |   +1.87  129 |  +15.76  363 |  Oregon
 226  Jason Crowe Jr            =  +2.82      314  |   +1.94  198 |   +0.88  661 |  +19.59  209 |  Missouri
 227  Josh Hubbard              =  +2.81      324  |   +1.80  247 |   +1.01  557 |  +11.54  622 |  Mississippi St.
 228  Kingston Tosi             =  +2.81      234  |   +1.67  291 |   +1.14  466 |  +24.40   94 |  Utah St.
 229  Kenny Noland              =  +2.81      124  |   +0.97  703 |   +1.84  135 |  +20.10  188 |  Michigan
 230  Aidan Mahaney             =  +2.80      184  |   +2.11  157 |   +0.69  832 |  +18.31  260 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Dior Johnson              =  +2.79      327  |   +1.90  213 |   +0.90  646 |   +9.82  753 |  UCF
 232  Latrell Allmond           =  +2.79      138  |   +1.24  521 |   +1.55  243 |  +25.53   74 |  Oklahoma St.
 233  Kellen Thames             =  +2.79      229  |   +1.03  659 |   +1.75  171 |  +16.92  327 |  Saint Louis
 234  Aiden Sherrell            =  +2.79      289  |   +1.82  237 |   +0.97  598 |  +23.51  111 |  Indiana
 235  Kalek House               =  +2.78      219  |   +0.95  719 |   +1.82  142 |  +14.08  453 |  Xavier
 236  Roko Prkačin              =  +2.77      232  |   +1.70  279 |   +1.06  515 |  +16.33  346 |  Penn St.
 237  Amadou Seini              =  +2.76      125  |   +0.81  842 |   +1.95  115 |  +23.99  103 |  West Virginia
 238  Gavin Walsh               =  +2.76      281  |   +2.65   57 |   +0.11 1525 |  +11.69  609 |  UNCW
 239  Robert Miller III         =  +2.76      183  |   +1.59  336 |   +1.17  442 |  +25.88   69 |  Miami (FL)
 240  Karson Templin            =  +2.74      208  |   +1.44  404 |   +1.30  358 |  +24.83   88 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Connor May                =  +2.74      140  |   +0.86  810 |   +1.88  124 |  +10.82  666 |  Yale
 242  Shaun Arnold              =  +2.73      186  |   +1.07  626 |   +1.66  205 |  +15.03  402 |  Tennessee Tech
 243  Johann Grünloh            =  +2.73      305  |   +1.11  603 |   +1.62  221 |  +18.23  265 |  Virginia
 244  KJ Lewis                  =  +2.73      245  |   +1.29  490 |   +1.44  292 |  +19.61  207 |  Southern California
 245  Ilias Kamardine           =  +2.72      249  |   +0.09 1579 |   +2.63   29 |  +18.78  233 |  Ole Miss
 246  Justin Ray                =  +2.72      263  |   +2.57   65 |   +0.15 1486 |  +14.16  447 |  Wake Forest
 247  Chauncey Wiggins          =  +2.70      113  |   +1.81  240 |   +0.89  651 |  +16.28  348 |  Gonzaga
 248  Brock Harding             =  +2.69      316  |   +1.93  203 |   +0.76  763 |  +12.45  555 |  TCU
 249  Nikos Chitikoudis         =  +2.68      163  |   +0.57 1062 |   +2.11   76 |  +17.68  292 |  Xavier
 250  Anthony Felesi            =  +2.68      268  |   +0.28 1355 |   +2.40   45 |  +17.77  287 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Christian Bliss           =  +2.67      210  |   +0.57 1065 |   +2.11   75 |  +14.64  425 |  Stanford
 252  George Kimble III         =  +2.67      165  |   +1.50  375 |   +1.17  445 |  +18.57  245 |  Auburn
 253  Nick Janowski             =  +2.65      308  |   +1.36  448 |   +1.30  363 |  +14.95  406 |  Davidson
 254  Eduardo Klafke            =  +2.65      301  |   +2.76   43 |   -0.11 1810 |  +13.99  459 |  Butler
 255  Keitenn Bristow           =  +2.63      146  |   +1.22  527 |   +1.41  310 |  +16.95  325 |  Alabama
 256  Alex Samodurov            =  +2.63      109  |   +1.14  584 |   +1.50  264 |  +21.72  149 |  North Carolina
 257  Christian Gurdak          =  +2.63      198  |   +2.14  150 |   +0.49 1052 |  +12.75  530 |  Rutgers
 258  Chance Gladden            =  +2.63      243  |   +3.50   13 |   -0.87 2632 |  +14.46  434 |  San Diego St.
 259  Ethan Roberts             =  +2.63      267  |   +1.03  660 |   +1.59  229 |  +14.89  408 |  Notre Dame
 260  Cole Franklin             =  +2.62      208  |   +1.31  480 |   +1.32  352 |  +11.00  654 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Matas Deniusas            =  +2.62      216  |   +1.71  276 |   +0.91  632 |  +19.81  200 |  Rhode Island
 262  Tomislav Buljan           =  +2.61      207  |   +1.99  185 |   +0.62  912 |  +12.05  580 |  Maryland
 263  Arden Conyers             =  +2.61      163  |   +1.42  411 |   +1.19  429 |  +17.77  286 |  Charlotte
 264  Dimp Pernell              =  +2.61      239  |   +1.10  611 |   +1.52  256 |  +22.28  134 |  Texas St.
 265  Kamai Samuels             =  +2.61      220  |   +2.01  180 |   +0.60  934 |  +13.97  461 |  Tennessee Tech
 266  Ismaila Diagne            =  +2.60      205  |   +1.39  429 |   +1.21  417 |  +10.92  663 |  San Francisco
 267  Elias Rapieque            =  +2.59      132  |   +0.12 1536 |   +2.47   37 |  +12.55  546 |  Loyola Chicago
 268  Blake Ellwein             =  +2.59       77  |   +1.01  677 |   +1.59  231 |  +25.37   76 |  South Dakota St.
 269  Leon Bond III             =  +2.59      116  |   +0.81  844 |   +1.78  161 |  +24.04  101 |  Iowa St.
 270  Chris Tadjo               =  +2.58      195  |   +0.71  918 |   +1.87  128 |  +15.39  385 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Benjamin Ahmed            =  +2.58      122  |   +0.96  706 |   +1.62  222 |  +27.29   49 |  Oklahoma St.
 272  Benjamin Bill             =  +2.58      240  |   +1.75  266 |   +0.83  709 |  +15.82  360 |  St. Bonaventure
 273  Armoni Zeigler            =  +2.57      313  |   +0.92  754 |   +1.66  206 |  +13.68  475 |  Boston College
 274  Gavin Hightower           =  +2.57      189  |   -1.08 2766 |   +3.64    4 |  +13.89  464 |  Providence
 275  Carmelo Pacheco           =  +2.56      198  |   +2.94   33 |   -0.38 2152 |  +12.09  577 |  UCF
 276  Trent Perry               =  +2.56      275  |   +0.15 1505 |   +2.41   43 |  +20.91  169 |  UCLA
 277  Kristian Payne            =  +2.56      123  |   +0.84  815 |   +1.71  186 |  +14.32  439 |  CSU Bakersfield
 278  Riley Allenspach          =  +2.56      121  |   +2.49   81 |   +0.07 1582 |  +23.91  104 |  Cincinnati
 279  Jayden Reid               =  +2.55      346  |   +1.53  360 |   +1.03  548 |   +6.23 1016 |  Memphis
 280  Taylen Kinney             =  +2.55      263  |   +1.42  415 |   +1.14  470 |  +18.46  251 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jacobe Coleman            =  +2.55      219  |   +0.91  757 |   +1.64  212 |   +0.86 1504 |  Sam Houston
 282  Wes Enis                  =  +2.54      326  |   +2.11  156 |   +0.43 1128 |   +8.62  837 |  Creighton
 283  Garwey Dual               =  +2.53      156  |   +1.78  254 |   +0.74  779 |  +11.89  592 |  Syracuse
 284  Lefteris Liotopoulos      =  +2.52      168  |   +0.81  840 |   +1.70  191 |  +21.15  158 |  St. John's (NY)
 285  Jackson McAndrew          =  +2.51      193  |   +2.58   63 |   -0.07 1760 |  +13.34  494 |  Creighton
 286  Jordan Pope               =  +2.51      271  |   +1.67  290 |   +0.84  702 |  +17.78  285 |  Texas A&M
 287  Damari Wheeler-Thomas     =  +2.51      300  |   +2.10  163 |   +0.41 1146 |  +11.12  643 |  Boise St.
 288  Christian Collins         =  +2.51      129  |   +1.64  309 |   +0.87  676 |  +24.05  100 |  Southern California
 289  Kolby King                =  +2.51      160  |   +1.68  289 |   +0.82  713 |  +17.89  278 |  Auburn
 290  Jake Wilkins              =  +2.50      216  |   +1.80  248 |   +0.70  815 |  +10.27  718 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Caden Hinker              =  +2.50      196  |   +2.51   78 |   -0.00 1682 |  +17.74  289 |  Lamar University
 292  Silas Demary Jr.          =  +2.50      236  |   +1.63  314 |   +0.87  677 |  +12.18  573 |  UConn
 293  Fredrick King             =  +2.50      128  |   +1.91  212 |   +0.59  944 |  +14.92  407 |  Creighton
 294  Landen Joseph             =  +2.50      238  |   +1.06  635 |   +1.44  291 |  +10.51  696 |  Dayton
 295  Adam Olsen                =  +2.50      209  |   +1.23  524 |   +1.26  386 |  +16.09  353 |  Auburn
 296  Paul McNeil, Jr.          =  +2.49      316  |   +2.17  142 |   +0.32 1245 |  +14.74  413 |  NC State
 297  Daniel Culberson          =  +2.49      113  |   +1.28  499 |   +1.21  419 |  +14.24  442 |  CSUN
 298  Jordan Ross               =  +2.49      235  |   +1.69  286 |   +0.80  728 |   +9.41  783 |  California
 299  Jahari Long               =  +2.49      256  |   +0.69  940 |   +1.80  157 |  +14.08  454 |  Wichita St.
 300  Blake Harper              =  +2.47      265  |   +1.88  217 |   +0.59  943 |  +11.68  611 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Mantas Juzenas            =  +2.46      352  |   +2.29  122 |   +0.17 1450 |  +10.52  694 |  Saint Mary's (CA)
 302  Tom Koppens               =  +2.46      209  |   +2.24  131 |   +0.22 1373 |   +8.72  830 |  CSU Bakersfield
 303  Eemeli Yalaho             =  +2.46      156  |   +2.28  125 |   +0.19 1425 |  +19.78  202 |  NC State
 304  Myles Colvin              =  +2.46      184  |   +1.35  451 |   +1.11  483 |  +18.21  266 |  Cincinnati
 305  Jared Turner              =  +2.46      223  |   +1.64  311 |   +0.82  718 |  +11.62  615 |  Old Dominion
 306  Amari Evans               =  +2.46      174  |   +2.06  168 |   +0.40 1158 |  +26.05   67 |  Texas
 307  Nick Dorn                 =  +2.45      209  |   +1.16  570 |   +1.29  370 |  +23.86  105 |  Miami (FL)
 308  Kamrin Oriol              =  +2.45      140  |   +1.62  319 |   +0.82  714 |  +17.11  318 |  Akron
 309  Torey Alston              =  +2.44      215  |   +3.28   19 |   -0.83 2598 |  +14.66  424 |  VCU
 310  Dylan Grant               =  +2.44      192  |   +0.74  894 |   +1.71  190 |  +15.28  390 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  DeWayne Brown II          =  +2.44      273  |   +0.36 1271 |   +2.09   81 |  +11.42  628 |  Tennessee
 312  Trey Parker               =  +2.44      209  |   +0.47 1147 |   +1.97  112 |  +15.29  389 |  Seton Hall
 313  Garrett Sundra            =  +2.44      232  |   +1.63  316 |   +0.80  731 |  +10.55  690 |  James Madison
 314  Marcus Millender          =  +2.43      246  |   +2.00  182 |   +0.43 1117 |  +12.65  539 |  Georgia
 315  DeShawn Harris-Smith      =  +2.43      262  |   +1.10  605 |   +1.32  348 |   +6.88  954 |  Delaware
 316  Renars Sondors            =  +2.41      138  |   +2.33  110 |   +0.08 1563 |  +19.94  194 |  Wyoming
 317  Chris Johnson             =  +2.41      240  |   +1.91  209 |   +0.50 1043 |  +19.31  216 |  Oregon St.
 318  Marcus Scurry             =  +2.41      164  |   +2.12  154 |   +0.29 1276 |  +11.80  601 |  SFA
 319  Gabriel Pozzato           =  +2.41      172  |   +1.81  242 |   +0.60  937 |  +18.07  272 |  Xavier
 320  Jalen Reece               =  +2.40      147  |   +1.08  621 |   +1.32  349 |  +25.36   77 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Luigi Suigo               =  +2.40      200  |   +0.82  833 |   +1.58  233 |  +11.81  598 |  Villanova
 322  Jalen Cox                 =  +2.40      125  |   +0.36 1265 |   +2.04   93 |  +26.50   61 |  Southern California
 323  Sebastian Wilkins         =  +2.40      162  |   +0.88  792 |   +1.52  253 |  +18.04  273 |  Duke
 324  Parker Gerrits            =  +2.39      229  |   +1.30  482 |   +1.09  499 |  +17.05  320 |  Wyoming
 325  Baraka Okojie             =  +2.39      249  |   +0.47 1149 |   +1.92  118 |  +15.74  364 |  George Mason
 326  Jonah Hinton              =  +2.39      265  |   +1.70  280 |   +0.69  829 |  +17.31  307 |  Rhode Island
 327  Malik Presley             =  +2.38      110  |   +0.94  725 |   +1.43  295 |  +22.52  130 |  George Mason
 328  Magoon Gwath              =  +2.38      167  |   +0.55 1076 |   +1.82  143 |  +19.40  213 |  DePaul
 329  Ben Roseborough           =  +2.37      242  |   +1.94  199 |   +0.43 1114 |  +10.53  692 |  Towson
 330  Tyler Bike                =  +2.37      311  |   +0.26 1378 |   +2.11   73 |   +6.03 1033 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Xaivian Lee               =  +2.36      203  |   +0.01 1672 |   +2.35   54 |  +12.20  572 |  Gonzaga
 332  Lovro Urbiha              =  +2.35      224  |   +1.31  474 |   +1.04  541 |  +20.87  170 |  George Washington
 333  Vangelis Zougris          =  +2.35      280  |   +2.51   76 |   -0.16 1878 |  +11.66  612 |  Saint Mary's (CA)
 334  Andrija Grbovic           =  +2.35      132  |   +0.93  741 |   +1.42  300 |  +21.11  160 |  Oklahoma St.
 335  Kahmare Holmes            =  +2.35      150  |   +1.20  539 |   +1.15  459 |  +21.76  147 |  DePaul
 336  Keyshuan Tillery          =  +2.35      323  |   +1.94  200 |   +0.41 1148 |   +9.57  769 |  Charlotte
 337  Felix Kossaras            =  +2.34      190  |   +0.36 1263 |   +1.98  109 |  +24.93   86 |  George Washington
 338  Seydou Traore             =  +2.34      162  |   +0.71  917 |   +1.62  220 |  +16.93  326 |  West Virginia
 339  Ege Demir                 =  +2.33      150  |   +1.30  484 |   +1.03  546 |  +13.74  471 |  Duquesne
 340  Mackenzie Mgbako          =  +2.33      277  |   +0.52 1101 |   +1.81  148 |  +17.78  284 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Josiah Lake II            =  +2.32      302  |   +1.67  293 |   +0.65  871 |  +17.46  298 |  Oregon St.
 342  Jaylon Dean-Vines         =  +2.32      138  |   +1.36  445 |   +0.96  603 |  +12.32  565 |  McNeese
 343  Koree Cotton              =  +2.31      229  |   +0.96  709 |   +1.35  338 |  +16.64  337 |  DePaul
 344  Aziz Olajuwon             =  +2.31      253  |   +1.66  295 |   +0.65  879 |  +10.93  660 |  Stanford
 345  Josiah Moseley            =  +2.31      130  |   -0.37 2128 |   +2.68   26 |  +24.78   90 |  Texas Tech
 346  Kash Polk                 =  +2.30      166  |   +0.82  831 |   +1.48  271 |   +7.01  944 |  Jacksonville St.
 347  Mason Bendinger           =  +2.29      142  |   +1.95  194 |   +0.34 1213 |  +13.57  482 |  Western Mich.
 348  Styles Phipps             =  +2.29      225  |   +0.61 1013 |   +1.68  199 |  +14.17  444 |  Nevada
 349  Gregory Dunson Jr         =  +2.29      116  |   +1.29  492 |   +0.99  569 |  +13.45  488 |  Colorado St.
 350  Abass Bodija              =  +2.28      239  |   +0.34 1292 |   +1.95  114 |  +10.68  678 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Divine Ugochukwu          =  +2.28      211  |   +0.54 1085 |   +1.74  176 |  +22.85  121 |  LSU
 352  Alvaro Folgueiras         =  +2.28      256  |   +2.03  175 |   +0.25 1341 |   +9.45  780 |  Louisville
 353  Kaden Gumbs               =  +2.28      210  |   +1.12  590 |   +1.15  458 |  +21.97  142 |  Texas St.
 354  Domen Petrovic            =  +2.27       74  |   +0.40 1226 |   +1.87  126 |  +25.51   75 |  Florida
 355  Elijah Fisher             =  +2.26      266  |   +1.20  536 |   +1.06  523 |  +12.62  540 |  Seton Hall
 356  Xavion Staton             =  +2.26      246  |   +2.08  166 |   +0.17 1445 |  +19.09  223 |  Oregon St.
 357  RJ Smith                  =  +2.25      164  |   +0.38 1243 |   +1.88  125 |  +17.64  295 |  UC Santa Barbara
 358  Josh Scovens              =  +2.25      315  |   +1.22  530 |   +1.04  543 |  +14.10  449 |  Davidson
 359  Bobby Durkin              =  +2.25      231  |   +0.99  691 |   +1.26  387 |  +15.34  386 |  Minnesota
 360  Zayden High               =  +2.25      235  |   +0.84  822 |   +1.41  308 |  +16.10  352 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Lachlan Crate             =  +2.25      203  |   +0.57 1064 |   +1.68  197 |  +20.67  175 |  Murray St.
 362  Zymicah Wilkins           =  +2.23      146  |   +2.99   32 |   -0.76 2521 |  +20.56  177 |  NC State
 363  Gavin Placide             =  +2.23      301  |   +0.94  729 |   +1.29  366 |  +12.34  563 |  Wake Forest
 364  Joe Sterling              =  +2.23      124  |   +1.66  296 |   +0.57  972 |  +26.85   55 |  Texas
 365  Isaia Howard              =  +2.22      189  |   +1.60  332 |   +0.62  906 |  +16.63  338 |  Iowa
 366  Jason Schofield           =  +2.22      171  |   +1.54  355 |   +0.68  836 |  +11.01  653 |  Loyola Chicago
 367  RJ Keene                  =  +2.22       90  |   +1.33  458 |   +0.88  658 |  +24.14   98 |  NC State
 368  Kaspar Sepp               =  +2.21      198  |   +1.52  370 |   +0.70  821 |   +8.90  820 |  Cornell
 369  Jahnathan Lamothe         =  +2.20      219  |   +0.73  901 |   +1.47  276 |  +10.77  669 |  UNCW
 370  Jalen Stokes              =  +2.20      261  |   +0.98  696 |   +1.22  415 |   +7.70  901 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Brayden Gross             =  +2.20      187  |   +2.52   74 |   -0.32 2078 |   +7.94  881 |  NIU
 372  Brett Decker Jr.          =  +2.19      209  |   +1.88  215 |   +0.31 1254 |  +17.68  291 |  Baylor
 373  Joel Foxwell              =  +2.19      298  |   +0.94  728 |   +1.25  396 |  +13.50  485 |  Arizona St.
 374  Brooks Bahr               =  +2.18      136  |   +1.12  593 |   +1.06  514 |  +19.13  221 |  BYU
 375  Sebastian Rancik          =  +2.18      305  |   +2.53   73 |   -0.34 2110 |  +16.87  330 |  Florida St.
 376  Jalen Haynes              =  +2.18      263  |   +1.50  376 |   +0.69  833 |   +7.40  922 |  Southern Ill.
 377  Leonardo Marangon         =  +2.18      157  |   +0.71  915 |   +1.47  281 |  +12.51  549 |  Providence
 378  Kyan Evans                =  +2.18      277  |   +0.91  760 |   +1.27  384 |  +13.33  495 |  Minnesota
 379  Kayden Mingo              =  +2.18      257  |   +1.54  353 |   +0.64  891 |  +12.62  542 |  Baylor
 380  Christian Brown           =  +2.17       80  |   +1.17  560 |   +1.00  564 |  +30.90   20 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Cam Hutson                =  +2.17      169  |   +1.87  223 |   +0.31 1258 |  +18.65  239 |  Saint Louis
 382  Aleksas Bieliauskas       =  +2.17      217  |   +0.39 1234 |   +1.78  160 |  +14.71  418 |  South Carolina
 383  CJ Worsham                =  +2.16      157  |   +1.64  310 |   +0.52 1021 |   +6.12 1026 |  A&M-Corpus Christi
 384  Dorian Grosber            =  +2.16      358  |   +1.48  383 |   +0.68  841 |   +2.68 1336 |  Northeastern
 385  Isaac Williams            =  +2.16      209  |   +0.65  974 |   +1.50  262 |  +16.27  350 |  Baylor
 386  Bryson Tiller             =  +2.15      272  |   +1.05  639 |   +1.10  494 |  +18.38  255 |  Missouri
 387  Emmanuel Manyuon          =  +2.15      280  |   +0.10 1571 |   +2.05   92 |   +9.44  781 |  Marshall
 388  Arminas Vilkas            =  +2.15      195  |   +1.52  368 |   +0.63  898 |   +8.81  823 |  UT Martin
 389  Ousmane Ndiaye            =  +2.15      148  |   +1.88  216 |   +0.27 1310 |  +11.41  629 |  Kentucky
 390  Dillan Shaw               =  +2.15      307  |   +1.25  514 |   +0.90  642 |  +13.16  505 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Braden East               =  +2.15      122  |   +1.15  578 |   +1.00  566 |  +27.51   45 |  Houston
 392  Semaj Stampley            =  +2.15      146  |   +2.34  106 |   -0.20 1918 |  +13.02  510 |  South Dakota St.
 393  Noah Taitz                =  +2.14      152  |   +0.75  888 |   +1.40  320 |   +3.15 1295 |  Lindenwood
 394  Bol Agu                   =  +2.14      206  |   +0.96  712 |   +1.18  434 |   +2.69 1334 |  FDU
 395  Trent Lincoln             =  +2.14      118  |   +0.84  819 |   +1.30  359 |  +22.61  126 |  TCU
 396  Tru Washington            =  +2.14      290  |   +0.86  806 |   +1.27  379 |  +10.49  698 |  Xavier
 397  Braden Hausen             =  +2.14      255  |   +0.60 1022 |   +1.53  250 |  +15.30  388 |  High Point
 398  Jason Jakstys             =  +2.13       77  |   +1.69  283 |   +0.44 1106 |  +37.44    2 |  Illinois
 399  Tyler Johnson             =  +2.12      206  |   +0.49 1131 |   +1.63  216 |  +13.62  478 |  Virginia Tech
 400  Shon Abaev                =  +2.12      191  |   +0.92  751 |   +1.20  423 |  +21.91  144 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Jacob Lanier              =  +2.12      101  |   +1.15  575 |   +0.97  596 |  +27.53   43 |  Nebraska
 402  Khaden Bennett            =  +2.12      259  |   +1.48  382 |   +0.63  895 |  +15.49  379 |  Wyoming
 403  Layne Taylor              =  +2.11      345  |   +1.11  600 |   +1.00  561 |   +7.87  890 |  Arkansas St.
 404  Eric Dibami               =  +2.11      142  |   +1.04  652 |   +1.07  508 |  +18.16  269 |  UC Santa Barbara
 405  Jordan Frison             =  +2.11      231  |   +1.86  226 |   +0.26 1324 |  +13.29  499 |  Wichita St.
 406  Jacolb Fredson-Cole       =  +2.11      273  |   +2.10  162 |   +0.01 1652 |   +7.59  907 |  Georgia St.
 407  Marcus Spears Jr.         =  +2.11      200  |   +0.39 1230 |   +1.71  188 |  +21.45  153 |  Texas
 408  Rubén Prey                =  +2.11      269  |   +0.90  771 |   +1.21  421 |  +16.78  332 |  St. John's (NY)
 409  Aleksa Milenkovic         =  +2.10       94  |   +1.12  596 |   +0.98  580 |  +12.00  585 |  California Baptist
 410  Zacch Wiggins             =  +2.09      276  |   +1.03  664 |   +1.07  512 |   +9.01  811 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Peyton Law                =  +2.09      195  |   +0.54 1084 |   +1.55  246 |   +9.25  794 |  South Alabama
 412  Elijah Crawford           =  +2.08      259  |   +1.26  510 |   +0.82  717 |  +10.45  702 |  Villanova
 413  Tahj Staveskie            =  +2.08      214  |   +0.24 1398 |   +1.84  134 |  +11.75  606 |  Akron
 414  Jakub Nečas               =  +2.08      219  |   +1.19  551 |   +0.89  650 |  +16.88  329 |  South Carolina
 415  Zaide Lowery              =  +2.08      165  |   -0.16 1871 |   +2.24   61 |  +12.39  558 |  Dayton
 416  Jaden Henley              =  +2.06      258  |   -0.06 1762 |   +2.13   71 |  +12.68  535 |  Grand Canyon
 417  Ari Fulton                =  +2.06      245  |   +0.87  800 |   +1.19  432 |  +14.47  433 |  St. Bonaventure
 418  Andrea Holden             =  +2.06      240  |   +1.10  612 |   +0.96  600 |  +12.71  533 |  Wright St.
 419  Jake Ensminger            =  +2.06      316  |   +0.58 1048 |   +1.47  278 |   +9.22  797 |  Santa Clara
 420  Jean Aranguren            =  +2.04      216  |   +1.06  634 |   +0.98  577 |  +20.79  172 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Will Heimbrodt            =  +2.04      302  |   +0.19 1458 |   +1.85  132 |  +13.37  493 |  Seattle U
 422  Dominic Eason             =  +2.04      146  |   +1.28  502 |   +0.76  765 |  +17.44  301 |  Lamar University
 423  Christian Hammond         =  +2.03      234  |   +2.14  148 |   -0.11 1812 |  +15.88  356 |  NC State
 424  Trevan Leonhardt          =  +2.03      165  |   +1.81  239 |   +0.22 1378 |  +20.06  189 |  Nebraska
 425  Blue Cain                 =  +2.03      280  |   +1.34  455 |   +0.70  825 |  +10.39  709 |  Georgia
 426  Jackson Fields            =  +2.03      259  |   +1.76  262 |   +0.27 1298 |   +9.70  759 |  Georgia Tech
 427  Derwin Hodge              =  +2.02      136  |   +0.87  798 |   +1.15  460 |   +7.20  932 |  South Carolina St.
 428  Nate Pickens              =  +2.00      146  |   +0.74  893 |   +1.27  383 |  +18.47  250 |  BYU
 429  Trey Green                =  +1.99      288  |   +2.10  161 |   -0.10 1807 |  +10.76  672 |  Saint Louis
 430  Donovan Atwell            =  +1.99      205  |   +0.24 1394 |   +1.75  172 |  +15.45  381 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Braeden Smith             =  +1.99      332  |   +2.24  132 |   -0.25 1987 |  +11.55  620 |  Notre Dame
 432  David Douglas Jr.         =  +1.99      281  |   +2.46   86 |   -0.47 2247 |   +6.66  969 |  NIU
 433  Dez White                 =  +1.99      142  |   +1.39  428 |   +0.60  938 |   +7.98  876 |  Temple
 434  Ade Popoola               =  +1.99      234  |   +1.19  550 |   +0.80  734 |  +13.83  466 |  DePaul
 435  Isaac Carr                =  +1.99      242  |   +0.83  828 |   +1.16  453 |  +12.31  566 |  Wake Forest
 436  Miles Byrd                =  +1.98      303  |   +0.19 1461 |   +1.80  155 |   +7.54  912 |  Providence
 437  Rikus Schulte             =  +1.98      160  |   +1.20  541 |   +0.79  748 |  +14.09  451 |  Fordham
 438  Zach Philipkoski          =  +1.98      253  |   +1.41  417 |   +0.57  971 |  +14.30  440 |  St. Bonaventure
 439  Tristan Beckford          =  +1.98      235  |   +1.64  307 |   +0.33 1228 |   +7.50  916 |  Bowling Green
 440  Darin Smith, Jr.          =  +1.97      143  |   +2.13  153 |   -0.15 1868 |  +15.68  368 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Alex Lloyd                =  +1.97       95  |   +1.47  391 |   +0.50 1038 |  +25.14   80 |  Florida
 442  Isaiah Brown              =  +1.97      121  |   +1.31  478 |   +0.67  856 |  +17.04  322 |  Florida
 443  Eric Mahaffey             =  +1.97      166  |   +0.68  952 |   +1.29  369 |  +15.80  361 |  Cincinnati
 444  Mekhi Wallace             =  +1.97       85  |   +1.05  645 |   +0.92  628 |   +6.51  979 |  A&M-Corpus Christi
 445  Brenen Lorient            =  +1.97      214  |   +1.70  282 |   +0.27 1304 |  +14.54  431 |  West Virginia
 446  Martin Kalu               =  +1.96      205  |   +1.29  491 |   +0.67  847 |   +6.28 1007 |  Col. of Charleston
 447  Drew Fielder              =  +1.96      192  |   +1.86  224 |   +0.10 1539 |   +9.48  777 |  Alabama
 448  Azavier Robinson          =  +1.96      177  |   +2.39   94 |   -0.43 2207 |  +21.85  145 |  UCLA
 449  Emmanuel Kanga            =  +1.96      188  |   +0.61 1014 |   +1.35  341 |  +16.37  344 |  George Mason
 450  Mekhi Mason               =  +1.96      296  |   +1.35  449 |   +0.60  930 |   +7.58  909 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Talis Soulhac             =  +1.96      234  |   +0.07 1599 |   +1.89  123 |  +18.59  243 |  Murray St.
 452  Legend Smiley             =  +1.96      261  |   +2.54   70 |   -0.58 2360 |  +17.89  277 |  Oregon St.
 453  Caleb Williams            =  +1.96      161  |   +1.70  278 |   +0.25 1326 |  +15.09  401 |  Auburn
 454  Tate Sage                 =  +1.96      162  |   +0.99  690 |   +0.97  594 |  +19.00  227 |  Iowa
 455  Mading Kuany              =  +1.96       91  |   +0.75  883 |   +1.20  422 |  +19.01  226 |  Georgia
 456  Christian Jeffrey         =  +1.95      165  |   -0.07 1770 |   +2.03   98 |  +10.48  699 |  Loyola Chicago
 457  Jayden Jones              =  +1.95      169  |   -0.03 1724 |   +1.98  108 |   +2.15 1393 |  Tennessee St.
 458  Zvonimir Ivisic           =  +1.95      115  |   +0.34 1286 |   +1.60  225 |  +27.28   50 |  Illinois
 459  KJ Cochran                =  +1.94       72  |   +1.42  412 |   +0.52 1018 |  +19.85  196 |  Santa Clara
 460  Juslin Bodo Bodo          =  +1.94      134  |   +1.32  472 |   +0.63  903 |  +19.96  192 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Roman Siulepa             =  +1.94      138  |   +0.26 1377 |   +1.68  194 |  +21.47  152 |  Ole Miss
 462  Jaxon Kohler              =  +1.93      210  |   +2.17  141 |   -0.24 1976 |  +16.31  347 |  BYU
 463  Caleb Sanders             =  +1.93      287  |   +2.29  121 |   -0.36 2130 |   +8.09  870 |  Tennessee Tech
 464  Rueben Chinyelu           =  +1.93      234  |   +2.49   82 |   -0.55 2327 |  +12.92  516 |  Florida
 465  Yanis Bamba               =  +1.93      152  |   -0.27 2005 |   +2.20   63 |   +3.51 1252 |  Maine
 466  Antonio Chol              =  +1.93       70  |   +0.56 1069 |   +1.37  333 |  +26.66   59 |  UC Santa Barbara
 467  London Jemison            =  +1.92      146  |   +1.93  204 |   -0.00 1672 |  +16.77  333 |  Alabama
 468  Reed Bailey               =  +1.92      112  |   +0.34 1294 |   +1.59  232 |  +22.57  128 |  St. John's (NY)
 469  Isaiah West               =  +1.92      176  |   +0.20 1440 |   +1.72  185 |   +7.94  883 |  Belmont
 470  Gavin Sykes               =  +1.92      216  |   +0.65  983 |   +1.28  377 |  +12.05  582 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Darius Bivins             =  +1.92      262  |   +1.24  517 |   +0.68  842 |  +10.72  674 |  Saint Mary's (CA)
 472  Braeden Carrington        =  +1.92      251  |   +1.36  444 |   +0.56  984 |   +8.57  840 |  Wisconsin
 473  Barrington Hargress       =  +1.92      290  |   +0.91  766 |   +1.02  555 |   +7.21  931 |  Colorado
 474  Gavin Ward                =  +1.92      209  |   +1.27  504 |   +0.64  885 |   +4.91 1115 |  William & Mary
 475  Austin Maurer             =  +1.91      251  |   -0.62 2372 |   +2.53   32 |   +9.22  796 |  Stanford
 476  Owen Foxwell              =  +1.91      262  |   +1.30  488 |   +0.61  922 |   +8.52  845 |  Wisconsin
 477  Tylik Weeks               =  +1.91      306  |   +0.90  768 |   +1.00  560 |   +5.77 1053 |  Memphis
 478  Nordin Kapic              =  +1.91      249  |   +1.02  668 |   +0.89  655 |   +3.68 1232 |  Campbell
 479  Miles Heide               =  +1.90      156  |   +0.42 1199 |   +1.48  272 |  +14.44  435 |  Virginia Tech
 480  Preston Squire            =  +1.90      225  |   +0.30 1332 |   +1.60  226 |   +7.79  897 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Justin Neely              =  +1.90      167  |   +2.56   67 |   -0.66 2426 |  +10.68  676 |  Colorado
 482  Logan Carey               =  +1.89      126  |   +1.13  589 |   +0.77  761 |  +13.77  469 |  Saint Joseph's
 483  Jaden Bailes              =  +1.89      172  |   +0.81  846 |   +1.08  505 |  +15.39  384 |  Seattle U
 484  Max Weisbrod              =  +1.88      303  |   +3.76    6 |   -1.88 3181 |   +5.82 1050 |  NIU
 485  Ryan Zan                  =  +1.88      293  |   +0.11 1555 |   +1.77  167 |   +5.84 1047 |  New Hampshire
 486  Braden Pierce             =  +1.88      177  |   +0.48 1143 |   +1.40  317 |   +9.09  803 |  Col. of Charleston
 487  DANIEL.JAMES              =  +1.88      112  |   +0.64  986 |   +1.23  407 |  +11.12  642 |  Central Conn. St.
 488  Rowan Brumbaugh           =  +1.88      189  |   +0.83  824 |   +1.05  532 |  +12.43  556 |  SMU
 489  Jake Fiegen               =  +1.87      286  |   +0.28 1352 |   +1.60  228 |   +9.95  747 |  Villanova
 490  Amani Hansberry           =  +1.87      266  |   +2.36  101 |   -0.48 2263 |  +11.24  635 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Joey Chammaa              =  +1.87      310  |   +0.87  801 |   +1.00  562 |   +6.78  959 |  San Jose St.
 492  Teodor Simic              =  +1.87      140  |   +0.73  902 |   +1.14  461 |   +9.52  774 |  UT Arlington
 493  Jahmere Tripp             =  +1.87      196  |   +1.65  301 |   +0.22 1371 |  +17.81  283 |  Rhode Island
 494  Brant Byers               =  +1.87      200  |   +0.43 1189 |   +1.44  290 |  +13.67  477 |  Penn St.
 495  Aaron Bradshaw            =  +1.87      167  |   +0.45 1167 |   +1.41  309 |   +3.11 1302 |  Tennessee St.
 496  Drew Cooper               =  +1.86      122  |   +1.40  425 |   +0.47 1078 |   +1.46 1461 |  Southeast Mo. St.
 497  Terry Copeland Jr.        =  +1.86      132  |   +0.15 1496 |   +1.71  187 |  +17.24  313 |  Seton Hall
 498  ZZ Clark                  =  +1.85      179  |   +1.05  646 |   +0.80  732 |   +6.38  990 |  William & Mary
 499  Mason Williams            =  +1.85      176  |   +1.61  327 |   +0.24 1345 |   +9.51  775 |  Kentucky
 500  Cord Stansberry           =  +1.85       71  |   +1.14  582 |   +0.71  810 |  +29.15   28 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Alex Wilkins              =  +1.85      228  |   +1.58  340 |   +0.27 1302 |   +6.44  986 |  Kentucky
 502  Jeremiah Anderson         =  +1.85      179  |   +0.65  975 |   +1.20  428 |   +4.94 1112 |  Merrimack
 503  Gallagher Placide         =  +1.85      200  |   +0.44 1180 |   +1.41  313 |  +14.56  430 |  Wake Forest
 504  PJ Haggerty               =  +1.85      291  |   +0.18 1474 |   +1.67  201 |  +13.05  507 |  Texas A&M
 505  Ilija Milijasevic         =  +1.84      252  |   +1.26  512 |   +0.58  950 |  +11.60  617 |  Wright St.
 506  Mike Nwoko                =  +1.84      227  |   +0.56 1071 |   +1.28  372 |  +11.76  603 |  Xavier
 507  Tajh Ariza                =  +1.84      149  |   +0.64  985 |   +1.19  430 |   +7.14  935 |  Oregon
 508  Thomas Bassong            =  +1.83      210  |   +0.73  897 |   +1.10  490 |  +12.39  559 |  Mississippi St.
 509  Curtis Givens III         =  +1.83      102  |   +0.51 1111 |   +1.32  353 |  +18.14  270 |  Ohio St.
 510  Jax Kerr                  =  +1.83      150  |   +1.65  304 |   +0.18 1427 |  +18.40  253 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Ben Defty                 =  +1.83      161  |   +0.53 1096 |   +1.30  360 |  +18.48  249 |  Arizona St.
 512  CJ Shaw                   =  +1.83      185  |   +0.65  982 |   +1.18  438 |  +15.73  365 |  UC Santa Barbara
 513  Fawaz "Tacko" Ifaola      =  +1.83      159  |   +1.92  206 |   -0.09 1796 |  +10.61  684 |  Fla. Atlantic
 514  Fred Payne                =  +1.83      248  |   +2.78   40 |   -0.95 2691 |   +5.73 1055 |  Oregon
 515  Gustav Winther            =  +1.82      158  |   +1.62  320 |   +0.21 1390 |   +6.51  980 |  Evansville
 516  Connor Igoe               =  +1.82      267  |   -0.20 1914 |   +2.02   99 |   +8.84  821 |  Columbia
 517  Dominick Stewart          =  +1.82      292  |   +0.98  695 |   +0.84  699 |   +6.35  996 |  Richmond
 518  Patrick Wessler           =  +1.82      283  |   +1.80  251 |   +0.02 1637 |   +9.67  760 |  UNCW
 519  Jarin Stevenson           =  +1.82      231  |   +0.58 1055 |   +1.24  400 |   +8.80  825 |  North Carolina
 520  ROBBIE.AVILA              =  +1.81       90  |   +1.99  186 |   -0.18 1891 |   +9.98  744 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Jaxon Prunty              =  +1.81      108  |   +1.24  518 |   +0.57  965 |   +8.62  838 |  Western Caro.
 522  Quel'Ron House            =  +1.81      191  |   +1.57  343 |   +0.24 1355 |  +16.52  340 |  Texas St.
 523  C.J. Cox                  =  +1.81      261  |   +2.14  146 |   -0.33 2089 |   +7.01  943 |  Purdue
 524  Chris Howell              =  +1.81      161  |   +1.32  467 |   +0.49 1056 |  +13.73  472 |  New Mexico
 525  Denton Forsythe           =  +1.81      117  |   +0.69  941 |   +1.12  478 |  +16.41  343 |  Tulsa
 526  Jace Whiting              =  +1.81      217  |   +1.45  401 |   +0.36 1197 |  +10.37  712 |  UTEP
 527  Derin Saran               =  +1.81      306  |   +2.60   62 |   -0.79 2562 |   +6.25 1015 |  Richmond
 528  Micah Robinson            =  +1.80      317  |   +1.80  245 |   +0.00 1667 |  +10.86  665 |  TCU
 529  Promis N'Landu            =  +1.79      166  |   +0.56 1073 |   +1.24  403 |  +22.44  131 |  George Washington
 530  Rakim Chaney              =  +1.79      275  |   +0.88  794 |   +0.92  626 |   +4.45 1157 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Trey McKenney             =  +1.79      325  |   +2.48   83 |   -0.69 2459 |   +7.64  905 |  Michigan
 532  Qayden Samuels            =  +1.79      183  |   +1.95  195 |   -0.16 1871 |   +9.42  782 |  Alabama
 533  Josiah Sanders            =  +1.79       90  |   +1.45  397 |   +0.34 1216 |   +2.65 1340 |  Montana
 534  Patton Pinkins            =  +1.79      236  |   +0.51 1116 |   +1.28  371 |  +17.96  275 |  Ole Miss
 535  Chris Davis Jr            =  +1.79      280  |   +1.61  323 |   +0.18 1431 |  +12.08  579 |  South Fla.
 536  Davion Thompson           =  +1.79      237  |   +1.92  207 |   -0.13 1835 |  +11.65  613 |  Arkansas
 537  Brayden Fagbemi           =  +1.79       97  |   +0.23 1409 |   +1.56  239 |  +16.55  339 |  UC Davis
 538  Zach Bleshoy              =  +1.79      222  |   +1.78  255 |   +0.01 1655 |   +7.56  910 |  Chattanooga
 539  Darrion Williams          =  +1.79      200  |   +1.05  641 |   +0.74  782 |  +15.22  392 |  Texas Tech
 540  Pavle Nikolic             =  +1.79      132  |   -0.27 2000 |   +2.05   91 |  +18.87  232 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Shane Cherry              =  +1.79      191  |   +1.28  497 |   +0.50 1040 |   +2.35 1376 |  Mercer
 542  Arness Lawson             =  +1.78      178  |   +1.04  656 |   +0.75  775 |  +10.42  706 |  Duquesne
 543  Ofri Naveh                =  +1.78      253  |   +0.90  774 |   +0.89  656 |   +3.70 1227 |  Middle Tenn.
 544  Terrence Hill Jr.         =  +1.78      263  |   -0.06 1758 |   +1.84  136 |  +10.65  682 |  Tennessee
 545  Jackson Keith             =  +1.78      206  |   +0.65  976 |   +1.13  473 |  +14.58  428 |  Davidson
 546  Shane Pendergrass         =  +1.78      134  |   +0.91  758 |   +0.86  683 |  +17.36  304 |  George Mason
 547  Aleks Alston              =  +1.78      162  |   +0.86  808 |   +0.91  629 |   +9.67  761 |  UAB
 548  Hudson Greer              =  +1.78      192  |   +0.21 1428 |   +1.56  240 |   +9.75  756 |  Creighton
 549  Denzel Aberdeen           =  +1.77      271  |   +1.82  238 |   -0.04 1726 |  +10.92  662 |  Florida
 550  Justin Pippen             =  +1.77      278  |   +1.83  233 |   -0.06 1752 |   +9.60  767 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Alex Steen                =  +1.77      165  |   +2.33  111 |   -0.56 2331 |  +18.99  229 |  Florida St.
 552  Brigham Rogers            =  +1.77      272  |   -0.04 1732 |   +1.81  150 |  +17.83  282 |  Murray St.
 553  Jasen Green               =  +1.77      170  |   +1.56  347 |   +0.21 1389 |   +8.40  850 |  Creighton
 554  Austin Rapp               =  +1.76      192  |   +1.22  529 |   +0.54 1008 |  +10.35  713 |  Wisconsin
 555  Benjamin Schuch           =  +1.76       70  |   +1.51  373 |   +0.25 1332 |  +27.97   40 |  New Mexico
 556  Khadim Mboup              =  +1.75      157  |   +0.07 1595 |   +1.68  195 |  +16.12  351 |  BYU
 557  Jonathan Barton           =  +1.75      165  |   -0.69 2439 |   +2.44   39 |  +10.50  697 |  Towson
 558  Kruz McClure              =  +1.75      202  |   -0.26 1993 |   +2.01  102 |  +15.02  404 |  DePaul
 559  Sam Brown                 =  +1.75      285  |   +0.89  782 |   +0.86  690 |  +12.91  517 |  Davidson
 560  Makaih Williams           =  +1.74      173  |   +1.09  616 |   +0.66  867 |  +15.94  354 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Maper Maker               =  +1.74       90  |   +2.12  155 |   -0.37 2139 |  +22.02  140 |  Arkansas
 562  Franck Kepnang            =  +1.74       84  |   -0.38 2130 |   +2.12   72 |  +14.00  458 |  Kentucky
 563  Pharaoh Compton           =  +1.74      122  |   +1.65  300 |   +0.09 1557 |   +9.56  772 |  Oregon
 564  Courterius Scott          =  +1.74       96  |   +0.11 1549 |   +1.63  218 |  +13.72  473 |  SFA
 565  Iyran Francis Jr.         =  +1.73      182  |   +1.08  619 |   +0.65  877 |   +9.01  812 |  Louisiana Tech
 566  Dorian Finister           =  +1.73      204  |   +0.01 1676 |   +1.73  180 |  +10.21  724 |  Charlotte
 567  Andrew Phillips           =  +1.73      152  |   +1.65  303 |   +0.08 1568 |  +21.72  148 |  George Washington
 568  Trent Perry               =  +1.72      126  |   +2.30  118 |   -0.58 2356 |  +18.17  268 |  Kansas
 569  Corey Stephenson          =  +1.72      237  |   -0.05 1750 |   +1.77  165 |  +16.70  335 |  Ole Miss
 570  Elzie Harrington          =  +1.72      257  |   +1.16  571 |   +0.56  988 |  +11.86  596 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Chris Loofe               =  +1.71      193  |   +0.63 1002 |   +1.09  498 |  +11.43  626 |  Tulsa
 572  Will Felton               =  +1.71      164  |   -0.11 1814 |   +1.83  141 |  +12.26  568 |  N.C. A&T
 573  Elisee Assui              =  +1.71      213  |   +1.36  447 |   +0.35 1206 |  +15.63  371 |  Florida St.
 574  Tavari Johnson            =  +1.71      264  |   +1.38  433 |   +0.33 1238 |   +5.42 1077 |  Col. of Charleston
 575  Naithan George            =  +1.71      323  |   +0.24 1401 |   +1.47  279 |  +14.85  409 |  Pittsburgh
 576  Will Garlock              =  +1.71      137  |   +0.98  693 |   +0.72  799 |   +9.96  745 |  Wisconsin
 577  Miro Little               =  +1.71      167  |   +0.65  972 |   +1.05  527 |  +15.41  383 |  UC Santa Barbara
 578  Marcus Johnson            =  +1.71      219  |   +1.49  380 |   +0.22 1376 |  +12.16  574 |  South Carolina
 579  Garret Dutro              =  +1.70       84  |   +0.71  920 |   +0.99  572 |   +4.24 1182 |  Montana
 580  Jaylen Lawal              =  +1.70      232  |   +0.53 1095 |   +1.18  440 |  +10.14  729 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Mark Mitchell             =  +1.70      222  |   +1.59  334 |   +0.11 1523 |  +18.92  230 |  Missouri
 582  Mark Morano               =  +1.70      146  |   +0.10 1569 |   +1.60  227 |  +17.29  310 |  Syracuse
 583  Malique Ewin              =  +1.70      199  |   +1.70  281 |   +0.00 1664 |   +6.26 1012 |  Oregon
 584  Nolan Adekunle            =  +1.70      229  |   +1.32  471 |   +0.38 1175 |  +18.25  264 |  Virginia
 585  James Scott               =  +1.70      248  |   +1.39  430 |   +0.31 1253 |  +10.39  708 |  Georgia
 586  Darrel Yepdo              =  +1.70      163  |   +1.36  442 |   +0.33 1230 |   +4.11 1190 |  Vermont
 587  Nolan Minessale           =  +1.70      166  |   -0.07 1775 |   +1.77  166 |  +17.13  317 |  Marquette
 588  Cameron Williams          =  +1.69       74  |   +0.44 1181 |   +1.25  393 |  +25.86   70 |  Duke
 589  Jojo McIver               =  +1.69      188  |   +0.58 1053 |   +1.11  485 |   +6.30 1000 |  Colorado St.
 590  Jayden Thomas             =  +1.69      106  |   +1.10  610 |   +0.60  941 |   +6.29 1003 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  DeMarcus Surratt          =  +1.69      201  |   +0.96  718 |   +0.74  783 |   +0.01 1585 |  Bellarmine
 592  RJ Johnson                =  +1.69      247  |   +0.30 1330 |   +1.39  325 |  +10.38  710 |  Mississippi St.
 593  Dai Dai Ames              =  +1.69      212  |   +0.97  700 |   +0.72  806 |  +10.19  725 |  Tennessee
 594  Cooper Bowser             =  +1.69      243  |   +0.21 1437 |   +1.48  270 |  +11.87  594 |  Arkansas
 595  Ryan Moesch               =  +1.68      215  |   +0.70  932 |   +0.99  576 |  +10.06  735 |  Syracuse
 596  Tianhao (Howie) Wu        =  +1.68      106  |   +1.19  544 |   +0.49 1053 |   -5.80 2165 |  Mississippi Val.
 597  Jahari Williamson         =  +1.68      245  |   +1.02  666 |   +0.66  864 |   +5.41 1078 |  Pepperdine
 598  Ishan Sharma              =  +1.68      297  |   +1.74  268 |   -0.06 1749 |  +10.88  664 |  Saint Louis
 599  T.O. Barrett              =  +1.67      130  |   -0.34 2081 |   +2.01  103 |  +23.04  117 |  Vanderbilt
 600  Efrem Johnson             =  +1.66      163  |   +1.66  297 |   +0.00 1666 |  +11.38  630 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Ty Owens                  =  +1.66      237  |   +1.41  418 |   +0.25 1338 |   +9.03  806 |  Tennessee Tech
 602  Dusty Stromer             =  +1.66      286  |   +1.23  525 |   +0.43 1121 |   +8.68  835 |  San Diego
 603  Kameron Taylor            =  +1.66      286  |   +1.68  288 |   -0.03 1712 |  +15.59  374 |  Florida St.
 604  Ben Waller                =  +1.65      137  |   +1.57  344 |   +0.08 1566 |   +5.34 1086 |  UC Riverside
 605  Billy Richmond III        =  +1.65      284  |   +1.15  577 |   +0.50 1039 |  +10.03  739 |  Arkansas
 606  Spencer Mahoney           =  +1.65       77  |   +0.17 1476 |   +1.47  274 |   +6.70  966 |  Denver
 607  Braydon Hawthorne         =  +1.65      130  |   +1.04  653 |   +0.61  926 |  +10.13  730 |  Kentucky
 608  Ben Kopetzki              =  +1.65      280  |   +0.72  912 |   +0.93  617 |   +2.34 1377 |  App State
 609  Cade Norris               =  +1.65      251  |   +1.88  220 |   -0.23 1968 |   +2.39 1369 |  Samford
 610  Chase Thompson            =  +1.64      267  |   +0.59 1039 |   +1.05  525 |   +7.53  915 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Aaron McBride             =  +1.64      233  |   +0.77  873 |   +0.88  666 |   +8.39  853 |  LMU (CA)
 612  Justin Nordin             =  +1.64      126  |   +0.24 1393 |   +1.39  323 |   +0.96 1495 |  Navy
 613  Tyler Perkins             =  +1.64      284  |   -0.14 1844 |   +1.78  162 |   +8.32  856 |  Villanova
 614  Jamari McDowell           =  +1.64      229  |   +1.81  241 |   -0.17 1884 |  +11.11  644 |  Wake Forest
 615  Jaden Brown               =  +1.63      119  |   +0.06 1610 |   +1.58  236 |  +12.67  537 |  Fairfield
 616  Mervedi Miteo             =  +1.63       84  |   +1.26  509 |   +0.37 1192 |  +19.07  224 |  Rutgers
 617  BJ Plummer                =  +1.63      190  |   +0.05 1621 |   +1.58  234 |   -0.84 1675 |  North Florida
 618  Niccolo Moretti           =  +1.63      243  |   +1.55  350 |   +0.07 1574 |  +13.29  497 |  Lamar University
 619  M.J. Wardlow              =  +1.63      131  |   +0.76  879 |   +0.87  675 |  +15.43  382 |  Lamar University
 620  Sharron Young             =  +1.62      262  |   +0.46 1163 |   +1.16  452 |   +1.05 1492 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Jelani Hamilton           =  +1.62      202  |   +1.93  205 |   -0.31 2062 |   +6.98  946 |  Fla. Atlantic
 622  Anthony Ponga             =  +1.62      203  |   +1.89  214 |   -0.27 2024 |   +5.94 1036 |  Cal St. Fullerton
 623  Aiden Argabright          =  +1.61      295  |   +0.73  900 |   +0.88  660 |   +6.32  999 |  Richmond
 624  Elijah Jones              =  +1.61      182  |   +0.27 1362 |   +1.34  346 |  +15.21  394 |  George Mason
 625  Elyjah Freeman            =  +1.61      207  |   +1.27  506 |   +0.34 1223 |  +21.10  162 |  Texas
 626  Colben Landrew            =  +1.60      225  |   +0.82  830 |   +0.78  753 |   +8.80  826 |  UConn
 627  AJ Bates                  =  +1.60      111  |   +0.16 1484 |   +1.44  289 |  +24.23   97 |  Utah St.
 628  Amarion Dickerson         =  +1.60      189  |   +1.62  321 |   -0.01 1693 |  +11.18  640 |  Grand Canyon
 629  Sekou Konneh              =  +1.60      168  |   +1.40  423 |   +0.20 1397 |  +12.48  553 |  San Diego
 630  Martin Carrere            =  +1.60       91  |   +1.04  655 |   +0.56  978 |  +24.96   84 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Lino Mark                 =  +1.60      212  |   +1.82  236 |   -0.22 1958 |  +10.01  740 |  Rutgers
 632  Alex Mack                 =  +1.60      163  |   +0.02 1651 |   +1.57  237 |   -1.50 1740 |  Canisius
 633  Jalen Jackson             =  +1.60      331  |   +1.08  624 |   +0.52 1026 |  +10.59  687 |  Butler
 634  Joshua Dent               =  +1.60      341  |   +1.86  225 |   -0.26 2012 |   +8.92  817 |  Saint Mary's (CA)
 635  Quan Lax                  =  +1.59      121  |   +1.42  414 |   +0.18 1443 |   -0.35 1622 |  North Ala.
 636  Jan Vide                  =  +1.59       86  |   +0.61 1020 |   +0.98  582 |  +22.37  132 |  Virginia
 637  Caleb Steger              =  +1.59       82  |   +0.94  731 |   +0.65  876 |  +21.56  151 |  Texas St.
 638  Antoine Hurns             =  +1.59       95  |   -0.06 1753 |   +1.64  210 |  +19.42  212 |  N.C. A&T
 639  Dominick Nelson           =  +1.58      259  |   +0.77  872 |   +0.81  721 |   +5.22 1095 |  Utah Valley
 640  Grant Randall             =  +1.57      282  |   +1.20  540 |   +0.38 1181 |   +7.69  902 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Mike James                =  +1.57      255  |   -0.27 2006 |   +1.85  133 |  +12.87  522 |  South Fla.
 642  Ian Jackson               =  +1.57      261  |   +0.81  839 |   +0.76  768 |  +15.68  367 |  St. John's (NY)
 643  Braeden Shrewsberry       =  +1.56      312  |   +2.39   95 |   -0.83 2594 |   +9.93  748 |  Notre Dame
 644  KJ Younger                =  +1.56      158  |   +0.32 1315 |   +1.24  398 |  +17.24  312 |  Texas St.
 645  Koren Johnson             =  +1.56      144  |   +0.19 1460 |   +1.37  332 |   +9.96  746 |  Portland St.
 646  Michael Cooper            =  +1.56      243  |   +1.11  602 |   +0.45 1092 |   +6.03 1032 |  California
 647  Skyy Clark                =  +1.56      326  |   +1.67  294 |   -0.10 1808 |  +17.00  323 |  LSU
 648  CJ Luster                 =  +1.56      256  |   +1.78  257 |   -0.22 1951 |   +9.02  808 |  UNCW
 649  Kobe McDowell-White       =  +1.56      267  |   +1.61  325 |   -0.05 1735 |   +5.19 1098 |  Chattanooga
 650  AJ Levine                 =  +1.55      127  |   +0.44 1185 |   +1.11  480 |   +8.97  815 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Davante Hackett           =  +1.55      166  |   +0.71  919 |   +0.84  701 |  +12.33  564 |  Tennessee Tech
 652  Brewer Carruth            =  +1.55      102  |   -0.12 1819 |   +1.67  203 |   +5.53 1067 |  Southern Miss.
 653  Vaughn Weems              =  +1.55      229  |   +1.04  654 |   +0.51 1032 |  +10.97  658 |  Nevada
 654  Jaland Lowe               =  +1.55      313  |   +1.48  384 |   +0.07 1580 |  +10.45  704 |  Georgetown
 655  CJ Brown                  =  +1.55      247  |   +0.57 1066 |   +0.98  581 |  +14.68  422 |  High Point
 656  Justin Begg               =  +1.55      202  |   +1.00  681 |   +0.55  999 |   -1.30 1719 |  Sam Houston
 657  Andrew Meadow             =  +1.55      230  |   +1.38  436 |   +0.17 1453 |   +4.68 1130 |  Oregon
 658  Keelan Steele             =  +1.55       94  |   +1.05  648 |   +0.50 1044 |  +10.21  723 |  Mercer
 659  Fedor Zugic               =  +1.55      212  |   +0.43 1194 |   +1.12  475 |  +10.59  685 |  Santa Clara
 660  Eli Herbert               =  +1.54      228  |   +1.55  349 |   -0.01 1692 |   +4.54 1146 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Ahmere Carson             =  +1.54      238  |   +0.80  850 |   +0.73  786 |   -0.96 1688 |  Green Bay
 662  Gabe Oldham               =  +1.54      175  |   +0.07 1598 |   +1.46  282 |   +2.53 1352 |  Drake
 663  Josh Gatete               =  +1.53      168  |   +1.21  533 |   +0.32 1240 |   +7.07  938 |  Air Force
 664  Matt Able                 =  +1.52      250  |   +1.68  287 |   -0.16 1875 |   +7.45  920 |  North Carolina
 665  Sam Hughes                =  +1.52      284  |   +0.69  943 |   +0.83  708 |   +4.02 1197 |  Boston U.
 666  Marcis Ponder             =  +1.52      200  |   +0.96  711 |   +0.56  981 |  +17.13  316 |  Florida St.
 667  Bubz Alvarez              =  +1.52      187  |   +0.74  889 |   +0.78  758 |   +7.47  919 |  Houston Christian
 668  Drayton Jones             =  +1.51      241  |   +0.79  855 |   +0.72  804 |  +12.82  527 |  Butler
 669  Elliot Cadeau             =  +1.51      314  |   +0.52 1103 |   +0.99  574 |   +7.94  878 |  Michigan
 670  Tahaad Pettiford          =  +1.51      211  |   +1.47  390 |   +0.04 1616 |  +12.05  583 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Cavin Holden              =  +1.51      236  |   +1.61  326 |   -0.10 1802 |   +1.46 1460 |  Montana St.
 672  Kory Mincy                =  +1.51      256  |   +0.47 1152 |   +1.04  539 |  +12.66  538 |  South Carolina
 673  Neiko Mundey              =  +1.50       83  |   +0.62 1004 |   +0.88  668 |  +26.69   58 |  Texas A&M
 674  Amare Bynum               =  +1.50      317  |   +1.79  253 |   -0.29 2040 |   +8.82  822 |  Ohio St.
 675  Devin Royal               =  +1.50      275  |   +0.67  955 |   +0.83  712 |   +9.26  793 |  Villanova
 676  Riccardo Greppi           =  +1.50      141  |   -0.43 2177 |   +1.93  117 |   +0.85 1507 |  Sam Houston
 677  Chadlyn Traylor           =  +1.50      225  |   +0.94  727 |   +0.55  990 |  +12.50  551 |  Wright St.
 678  Pop Isaacs                =  +1.50      270  |   +0.33 1297 |   +1.16  451 |   +9.75  757 |  Oklahoma
 679  Chuck Bailey III          =  +1.50      202  |   +0.94  730 |   +0.56  986 |   +8.27  859 |  Delaware
 680  Mekhi Lowery              =  +1.48      218  |   +0.50 1125 |   +0.99  575 |   +8.64  836 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Kobi Pearson              =  +1.48      112  |   +0.85  813 |   +0.63  897 |  +11.44  625 |  SFA
 682  Kanon Catchings           =  +1.48      262  |   +0.27 1359 |   +1.21  418 |   +8.44  848 |  Georgia
 683  Xzayvier Brown            =  +1.48      241  |   +0.22 1416 |   +1.26  389 |   +8.28  858 |  Oklahoma
 684  Alex Dickeson             =  +1.48      252  |   +0.90  775 |   +0.58  953 |   +7.77  898 |  Colorado
 685  Jordy Barnes              =  +1.48      259  |   +0.63  994 |   +0.84  697 |   +5.17 1099 |  Utah Valley
 686  Tristian Ford             =  +1.47      284  |   +1.96  192 |   -0.49 2271 |   +7.56  911 |  Dayton
 687  Torian Lee                =  +1.47       93  |   +0.11 1545 |   +1.36  336 |  +10.74  673 |  UC Irvine
 688  Jaxson Thompson           =  +1.47      265  |   +1.64  313 |   -0.17 1879 |   +3.76 1222 |  Rice
 689  Salim London              =  +1.47      284  |   +0.92  748 |   +0.54 1005 |   +5.50 1073 |  UAB
 690  Grayson Grove             =  +1.47      179  |   +1.74  269 |   -0.27 2025 |  +14.56  429 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Finley Bizjack            =  +1.47      234  |   +0.92  750 |   +0.54 1004 |  +12.62  541 |  West Virginia
 692  CJ O'Hara                 =  +1.47      266  |   +0.77  870 |   +0.70  824 |  +10.45  703 |  Wright St.
 693  Lamine Niang              =  +1.47       71  |   +0.31 1324 |   +1.16  456 |  +13.49  486 |  CSUN
 694  Michael Zanoni            =  +1.46      367  |   +1.45  402 |   +0.02 1643 |   +3.91 1211 |  Penn
 695  Tylen Riley               =  +1.46      176  |   +0.89  789 |   +0.58  960 |  +12.71  534 |  Cincinnati
 696  Jaydon Young              =  +1.46      140  |   +0.93  745 |   +0.53 1012 |  +12.05  581 |  North Carolina
 697  Jaden Matingou            =  +1.46      157  |   +0.25 1384 |   +1.21  420 |   +6.36  993 |  Hawaii
 698  King Grace                =  +1.46      184  |   +1.73  273 |   -0.27 2016 |  +11.76  602 |  Mississippi St.
 699  Jacob Dar                 =  +1.46      287  |   +0.77  871 |   +0.69  831 |   +3.36 1270 |  Rice
 700  Victor Payne              =  +1.45      141  |   +0.87  803 |   +0.58  949 |   +5.31 1090 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  LJ Smith                  =  +1.45      159  |   +1.28  500 |   +0.17 1462 |  +12.97  514 |  Ohio St.
 702  Jonovan Wilkinson         =  +1.45      176  |   +1.19  553 |   +0.26 1315 |   +7.17  934 |  St. Thomas (MN)
 703  Martin Kheil              =  +1.45      153  |   -0.35 2105 |   +1.80  154 |   +7.76  899 |  Iona
 704  Montana Wheeler           =  +1.44      127  |   +1.22  528 |   +0.22 1367 |   +5.37 1084 |  Kansas St.
 705  Jacob Bannarbie           =  +1.44      205  |   +0.47 1155 |   +0.97  589 |   +7.41  921 |  Providence
 706  Ernas Valauskas           =  +1.44      100  |   +0.64  990 |   +0.80  736 |  +11.59  618 |  Dartmouth
 707  Davion Hannah             =  +1.44      116  |   -0.07 1768 |   +1.51  258 |  +20.00  191 |  South Carolina
 708  Jaquay Randolph           =  +1.43      320  |   +1.18  559 |   +0.26 1320 |   +0.49 1541 |  Portland St.
 709  Garrett Johnson           =  +1.43      232  |   +1.94  196 |   -0.51 2292 |  +12.08  578 |  South Fla.
 710  Josh Omojafo              =  +1.43      200  |   +0.89  783 |   +0.54 1007 |  +11.98  586 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Brogan Madson             =  +1.43      180  |   +1.38  432 |   +0.05 1611 |   +6.62  972 |  St. Thomas (MN)
 712  Viljami Vartiainen        =  +1.43       72  |   +1.44  405 |   -0.00 1680 |  +22.63  125 |  UC Santa Barbara
 713  Jaxon Johnson             =  +1.43      119  |   +0.83  829 |   +0.60  927 |   +9.01  813 |  Utah
 714  EJ Horton                 =  +1.43      102  |   -1.04 2728 |   +2.47   38 |  +14.39  436 |  North Texas
 715  Dominik Robinson          =  +1.43      131  |   +1.25  515 |   +0.18 1430 |   +4.36 1166 |  Washington St.
 716  Gus Yalden                =  +1.42       78  |   +0.31 1327 |   +1.12  476 |  +12.34  562 |  Vermont
 717  Jovan Milicevic           =  +1.42      256  |   +0.36 1261 |   +1.06  520 |  +10.32  716 |  Xavier
 718  Frankquon Sherman         =  +1.42      181  |   +0.47 1148 |   +0.95  605 |  +14.84  410 |  High Point
 719  Enel St. Bernard          =  +1.42      200  |   +0.95  724 |   +0.47 1073 |   -1.72 1772 |  Sam Houston
 720  Sammy Jackson             =  +1.42       74  |   +0.03 1645 |   +1.39  324 |  +23.73  110 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Marley Zeller             =  +1.42      113  |   +0.68  949 |   +0.73  789 |   +9.28  790 |  Cal St. Fullerton
 722  Halvine Dzellat           =  +1.41      257  |   +0.13 1518 |   +1.28  375 |  +12.62  543 |  Seattle U
 723  Matthew Willenborg        =  +1.41      200  |   +1.47  386 |   -0.06 1754 |   +6.23 1017 |  Cal St. Fullerton
 724  Xavier Edmonds            =  +1.41      223  |   +0.89  779 |   +0.52 1027 |  +11.73  607 |  TCU
 725  Dasonte Bowen             =  +1.41      263  |   +1.40  420 |   +0.00 1668 |  +12.40  557 |  Penn St.
 726  Luke Ertel                =  +1.40      166  |   +1.19  552 |   +0.22 1372 |   +7.04  940 |  Purdue
 727  Elijah Price              =  +1.40      238  |   +0.93  743 |   +0.48 1071 |  +10.38  711 |  Nevada
 728  Amael L'Etang             =  +1.40      251  |   +0.82  835 |   +0.59  948 |   +7.75  900 |  Dayton
 729  B.J. Edwards              =  +1.40      278  |   +1.35  453 |   +0.06 1598 |   +8.92  816 |  Oklahoma
 730  Hayden Tibbits            =  +1.40      340  |   +1.28  501 |   +0.12 1507 |   +3.78 1220 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Isaiah Henry              =  +1.40      260  |   +1.30  487 |   +0.10 1534 |   -1.69 1770 |  Queens (NC)
 732  Jakub Szumert             =  +1.40      216  |   +0.23 1405 |   +1.17  444 |  +13.70  474 |  SMU
 733  Pietro Iannuzzi           =  +1.40       76  |   +0.33 1298 |   +1.06  517 |  +12.51  548 |  CSU Bakersfield
 734  Caleb Williams            =  +1.39      202  |   +1.23  526 |   +0.17 1463 |  +13.01  511 |  Georgetown
 735  Caden Wilkins             =  +1.39      186  |   +1.48  385 |   -0.09 1789 |   +5.89 1040 |  St. Thomas (MN)
 736  Troy Plumtree             =  +1.38      117  |   +2.10  159 |   -0.72 2488 |   +0.43 1550 |  Cal Poly
 737  David Tubek               =  +1.38      223  |   +0.48 1139 |   +0.90  643 |   -1.63 1761 |  USC Upstate
 738  Adrian Myers              =  +1.38      237  |   +0.49 1132 |   +0.89  652 |   +7.14  936 |  James Madison
 739  Ernest Shelton            =  +1.38      224  |   +1.36  443 |   +0.02 1649 |  +14.75  412 |  Boston College
 740  Trey Pearson              =  +1.38      107  |   -0.05 1747 |   +1.43  294 |  +20.39  183 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Nils Cooper               =  +1.38      210  |   +0.08 1589 |   +1.30  361 |   +5.32 1089 |  UC Irvine
 742  Willie Piggott Jr         =  +1.38       79  |   +0.56 1074 |   +0.82  716 |   +7.18  933 |  Troy
 743  Tanner Davis              =  +1.38       93  |   +1.06  631 |   +0.32 1251 |  +12.98  513 |  Utah Valley
 744  Maxim Klitschko           =  +1.38      131  |   +0.60 1028 |   +0.78  757 |   +9.51  776 |  East Carolina
 745  Roman Domon               =  +1.38      350  |   +0.42 1202 |   +0.96  604 |  +15.17  396 |  Murray St.
 746  Donovan Criss             =  +1.38      145  |   +0.36 1268 |   +1.02  552 |  +13.82  468 |  UTEP
 747  Avantae Parker            =  +1.37      214  |   +0.73  895 |   +0.64  887 |   +1.36 1467 |  Queens (NC)
 748  Sergej Macura             =  +1.37       73  |   +0.81  845 |   +0.56  977 |  +31.86   14 |  UCLA
 749  Ben Bradford              =  +1.37      261  |   +0.67  958 |   +0.70  822 |   +4.73 1126 |  Col. of Charleston
 750  Nikola Dzepina            =  +1.37      266  |   +1.04  650 |   +0.33 1236 |   +5.42 1076 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Kavien Jones              =  +1.37      114  |   +0.81  843 |   +0.56  987 |   +5.19 1096 |  Tennessee St.
 752  Khoi Thurmon              =  +1.37      136  |   +0.06 1607 |   +1.31  356 |  +10.26  720 |  Old Dominion
 753  Uzziah Buntyn             =  +1.37      170  |   +1.65  302 |   -0.28 2034 |   +7.49  917 |  NIU
 754  Jacob Patrick             =  +1.36       81  |   +1.27  505 |   +0.09 1550 |  +15.92  355 |  SMU
 755  CHRIS.JONES               =  +1.36      115  |   +0.51 1115 |   +0.85  692 |  +13.31  496 |  Georgia St.
 756  Cooper Campbell           =  +1.36      250  |   +1.42  409 |   -0.06 1756 |   +3.97 1200 |  Liberty
 757  Josiah Cunningham         =  +1.36      171  |   +1.28  498 |   +0.08 1572 |  +10.11  732 |  Columbia
 758  Paulius Murauskas         =  +1.36      318  |   +1.18  555 |   +0.18 1438 |  +11.80  599 |  Arizona St.
 759  London Praytor            =  +1.36      110  |   +0.12 1543 |   +1.24  401 |   +4.72 1127 |  Montana St.
 760  Taylor Bol Bowen          =  +1.36      122  |   +0.96  714 |   +0.40 1159 |  +12.59  545 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Kevin Patton Jr.          =  +1.36      176  |   +1.46  394 |   -0.10 1805 |   -2.34 1837 |  Bethune-Cookman
 762  Jonah Butler              =  +1.35       94  |   +0.37 1248 |   +0.98  585 |  +15.26  391 |  Stony Brook
 763  Dylan Ducommun            =  +1.35      204  |   +0.70  931 |   +0.65  878 |   -2.39 1841 |  Buffalo
 764  Nathan De Sousa           =  +1.35      129  |   +1.75  263 |   -0.41 2182 |   +9.40  784 |  Gonzaga
 765  Will Shaver               =  +1.34      193  |   +0.70  933 |   +0.65  882 |   +2.78 1331 |  Samford
 766  Michael Mora              =  +1.34      190  |   +0.72  908 |   +0.62  916 |  +14.27  441 |  Wyoming
 767  Tunde Vahlberg Fasasi     =  +1.34      219  |   +0.67  966 |   +0.67  849 |  +11.95  587 |  New Mexico
 768  Beau Billingsley          =  +1.34      121  |   -0.30 2038 |   +1.63  213 |   +4.33 1169 |  A&M-Corpus Christi
 769  Isaiah Elohim             =  +1.33      204  |   +1.12  591 |   +0.21 1382 |  +10.99  655 |  Virginia Tech
 770  Jeremiah Jackson          =  +1.33      265  |   +1.54  352 |   -0.21 1930 |   +4.99 1108 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Kam Williams              =  +1.33      115  |   +0.11 1550 |   +1.22  413 |   +5.93 1037 |  Kentucky
 772  Kaleb Banks               =  +1.33      136  |   -0.09 1796 |   +1.43  298 |  +10.33  715 |  Tulsa
 773  RaSheed Jones             =  +1.33      135  |   +0.67  965 |   +0.66  858 |  +11.07  649 |  Rutgers
 774  Johan Munch               =  +1.33      159  |   +0.58 1052 |   +0.75  777 |  +10.65  681 |  SMU
 775  Darnell Lloyd IV          =  +1.33      129  |   -0.66 2403 |   +1.99  106 |   +9.15  798 |  Boston U.
 776  Deron Rippey Jr.          =  +1.32      109  |   -0.15 1858 |   +1.48  273 |  +17.30  308 |  Duke
 777  Kobi Williams             =  +1.32      197  |   +0.89  781 |   +0.43 1115 |   +9.14  800 |  Tulsa
 778  John Carter               =  +1.32      160  |   +0.05 1617 |   +1.27  382 |  +13.29  498 |  Davidson
 779  Joaquim Boumtje Boumtje   =  +1.31      205  |   +0.24 1391 |   +1.07  509 |  +12.79  528 |  Duke
 780  Bruno Alocen              =  +1.31      141  |   +0.21 1438 |   +1.10  489 |   +5.84 1045 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Gicarri Harris            =  +1.31      211  |   +1.29  495 |   +0.02 1646 |   +6.60  974 |  Purdue
 782  Malik Reneau              =  +1.31      190  |   +1.14  580 |   +0.16 1465 |  +18.55  246 |  Miami (FL)
 783  Christian Reeves          =  +1.31      103  |   +1.55  351 |   -0.25 1984 |  +18.03  274 |  Kansas
 784  Stas Sivka                =  +1.30      154  |   +1.05  644 |   +0.25 1333 |   +4.61 1135 |  William & Mary
 785  Ryan Jackson, Jr.         =  +1.30      109  |   +0.91  765 |   +0.40 1162 |  +12.74  531 |  UTEP
 786  Luke Winkel               =  +1.30      220  |   +1.24  516 |   +0.06 1596 |   +3.81 1217 |  North Dakota
 787  Parker Robinson           =  +1.30      115  |   +1.11  604 |   +0.19 1416 |  +21.10  161 |  Oklahoma St.
 788  Kolton Mitchell           =  +1.30      227  |   +1.53  359 |   -0.23 1971 |   +7.01  942 |  Ohio
 789  Parker Jones              =  +1.30      228  |   +1.39  431 |   -0.09 1788 |   +3.11 1303 |  Colgate
 790  Reid Cason                =  +1.30      132  |   +0.57 1060 |   +0.72  802 |  +11.86  595 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Kennard Davis Jr.         =  +1.29      275  |   +0.42 1209 |   +0.88  664 |  +14.60  426 |  Missouri
 792  Noah Barnett              =  +1.29      257  |   +2.10  160 |   -0.80 2580 |   -0.51 1639 |  Vermont
 793  Rene D'Amelio             =  +1.29      142  |   +0.02 1650 |   +1.27  381 |   +4.56 1140 |  California Baptist
 794  Brock Mendoza             =  +1.29      146  |   +1.20  543 |   +0.10 1540 |   +0.94 1500 |  Central Mich.
 795  Kaden House               =  +1.29      225  |   +1.01  673 |   +0.28 1283 |   +6.05 1029 |  Maryland
 796  Timothy Bollin            =  +1.29      254  |   +0.02 1661 |   +1.27  378 |   +2.38 1374 |  Brown
 797  Kaia Isaac                =  +1.28      178  |   -0.44 2188 |   +1.72  182 |   +0.48 1543 |  Portland
 798  Gavin Gores               =  +1.28      179  |   -0.22 1946 |   +1.50  260 |  +14.71  416 |  Wyoming
 799  Jimmie Williams           =  +1.28      198  |   +0.86  809 |   +0.43 1129 |  +10.00  741 |  Ohio St.
 800  Kaden Magwood             =  +1.28      113  |   +0.18 1465 |   +1.10  491 |  +14.16  446 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Brady Dunlap              =  +1.28      145  |   +0.26 1372 |   +1.02  553 |  +11.90  591 |  Georgia
 802  Lathan Sommerville        =  +1.27      145  |   +1.53  356 |   -0.26 2007 |   +6.97  947 |  Washington
 803  Darren Buchanan Jr.       =  +1.27      201  |   +0.97  699 |   +0.30 1265 |   +8.51  846 |  Rutgers
 804  Uriyah Rojas              =  +1.27      214  |   +1.33  461 |   -0.06 1747 |  +13.46  487 |  Wyoming
 805  Justin Kirby              =  +1.27      204  |   +0.39 1235 |   +0.88  659 |  +10.31  717 |  Miami (OH)
 806  Eli Shetlar               =  +1.27      177  |   +0.09 1582 |   +1.18  436 |   +4.04 1196 |  Drake
 807  Chaz Watson               =  +1.27      223  |   +1.21  534 |   +0.06 1589 |   +7.94  879 |  Arkansas St.
 808  Ilia Ermakov              =  +1.27      238  |   +0.87  804 |   +0.40 1160 |  +12.39  560 |  St. Bonaventure
 809  Jermaine Washington       =  +1.26      227  |   +0.69  944 |   +0.57  964 |   -1.63 1760 |  New Mexico St.
 810  Samis Calderon            =  +1.26      241  |   +0.02 1662 |   +1.25  395 |   +9.63  763 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Josh Irving               =  +1.26      141  |   -0.08 1784 |   +1.34  343 |  +18.68  236 |  Texas A&M
 812  Jayden Tyler              =  +1.26      120  |   +0.21 1431 |   +1.05  526 |   +4.33 1170 |  Youngstown St.
 813  Kam Craft                 =  +1.26      299  |   +1.59  335 |   -0.33 2094 |   +7.85  892 |  Georgia Tech
 814  Kyran Tilley              =  +1.26      260  |   +0.04 1631 |   +1.22  416 |   +5.39 1081 |  Louisiana Tech
 815  Jayson Petty              =  +1.26      198  |   +0.60 1034 |   +0.66  863 |   -0.99 1692 |  Central Mich.
 816  Brad Longcor III          =  +1.25      281  |   +1.45  399 |   -0.19 1913 |   +8.18  864 |  Santa Clara
 817  Joah Chappelle            =  +1.25      162  |   +0.50 1123 |   +0.75  771 |   +4.74 1125 |  Tulane
 818  Rob Dockery               =  +1.25      189  |   +0.14 1514 |   +1.11  482 |   +6.56  976 |  La Salle
 819  Shane Kirker              =  +1.25      203  |   +1.24  519 |   +0.01 1658 |   -3.87 1995 |  Mercyhurst
 820  Peteris Pinnis            =  +1.24      105  |   +0.26 1373 |   +0.98  584 |  +19.70  203 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Dallas Washington         =  +1.24      117  |   -0.17 1885 |   +1.41  305 |   +4.37 1165 |  UC Riverside
 822  Brandon Lee               =  +1.24      238  |   +1.61  322 |   -0.38 2146 |   +7.02  941 |  James Madison
 823  Josiah Parker             =  +1.24      165  |   +1.28  503 |   -0.04 1724 |  +11.19  639 |  Georgetown
 824  Jordan Watford            =  +1.23      259  |   +2.15  145 |   -0.91 2660 |   -0.67 1654 |  Queens (NC)
 825  Brayden O'Connor          =  +1.23      265  |   -0.58 2329 |   +1.81  146 |  +12.03  584 |  George Mason
 826  Michael Marcus Jr.        =  +1.23       70  |   +0.53 1094 |   +0.70  813 |  +20.99  167 |  George Mason
 827  Luca Vincini              =  +1.23      120  |   +0.04 1641 |   +1.19  431 |  +13.40  490 |  San Diego St.
 828  Davion Hill               =  +1.23      194  |   +1.42  413 |   -0.19 1909 |   +9.84  752 |  San Diego
 829  Anthony Nimani            =  +1.23      224  |   +0.29 1345 |   +0.94  613 |   +5.09 1102 |  Cornell
 830  Damon Howard Jr           =  +1.23       70  |   -0.01 1702 |   +1.24  402 |  +13.51  483 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Brandon Fussell           =  +1.23      112  |   +1.28  496 |   -0.06 1746 |   +5.60 1064 |  Samford
 832  Blake Forrest             =  +1.22      176  |   +0.21 1429 |   +1.01  558 |   +3.50 1253 |  Colgate
 833  Emmanuel Innocenti        =  +1.22      126  |   +0.46 1162 |   +0.76  764 |  +11.21  637 |  Arizona St.
 834  Austin Herro              =  +1.22      174  |   +1.06  632 |   +0.16 1469 |   +4.23 1184 |  St. Thomas (MN)
 835  Lase Olalere              =  +1.22      233  |   +0.11 1548 |   +1.11  486 |   +2.56 1348 |  Charleston So.
 836  Rashaud Marshall          =  +1.22      144  |   +0.12 1535 |   +1.10  492 |   -0.84 1676 |  Austin Peay
 837  Tariq Francis             =  +1.22      216  |   +1.43  407 |   -0.21 1932 |   +8.40  852 |  Rutgers
 838  Gerard O'Keefe            =  +1.21      264  |   +0.66  969 |   +0.55  992 |   +7.87  888 |  Columbia
 839  Jack Benter               =  +1.21      220  |   +0.99  687 |   +0.22 1366 |   +7.29  927 |  Purdue
 840  William Whorton           =  +1.21      101  |   +1.10  608 |   +0.11 1520 |   +9.61  766 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jevon Hill                =  +1.21      189  |   +1.31  475 |   -0.10 1801 |   +9.30  788 |  San Diego
 842  Isaiah Johnson-Arigu      =  +1.21      236  |   +1.69  284 |   -0.48 2256 |   -2.99 1907 |  UNI
 843  Augustinas Kiudulas       =  +1.21      172  |   -0.37 2120 |   +1.58  235 |   +8.13  868 |  Western Mich.
 844  Sir Issac Herron          =  +1.21      101  |   +0.51 1119 |   +0.70  814 |   +5.70 1059 |  Temple
 845  Oscar Goodman             =  +1.21       94  |   +0.77  868 |   +0.44 1109 |  +15.79  362 |  Michigan
 846  Jalen Pitre               =  +1.21      122  |   +0.94  732 |   +0.27 1306 |   -0.78 1667 |  Buffalo
 847  Ted Neal                  =  +1.21      152  |   +0.15 1502 |   +1.06  521 |   +4.24 1183 |  App State
 848  Jalen Haralson            =  +1.20      167  |   +1.45  398 |   -0.25 1988 |   +8.56  841 |  Tennessee
 849  Kayde Dotson              =  +1.20      120  |   +0.23 1411 |   +0.97  590 |   +3.20 1286 |  UC San Diego
 850  Desmond Kent Jr.          =  +1.20      148  |   +0.91  761 |   +0.29 1277 |   +0.45 1545 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  TJ Drain                  =  +1.20      110  |   +1.01  675 |   +0.19 1417 |   +7.92  885 |  Liberty
 852  Kendyl Sanders            =  +1.20       97  |   +1.17  565 |   +0.03 1629 |  +15.88  357 |  Mississippi St.
 853  Drae Vasser               =  +1.19       80  |   +0.51 1120 |   +0.69  830 |   +3.96 1203 |  Eastern Ky.
 854  Kaden Johnson             =  +1.19      154  |   +0.13 1526 |   +1.06  516 |   +5.72 1057 |  Eastern Mich.
 855  Filip Petkovski           =  +1.19      202  |   +0.67  957 |   +0.52 1024 |   +5.23 1094 |  UT Martin
 856  D.J. Wagner               =  +1.19      252  |   +1.22  531 |   -0.03 1711 |   +6.26 1013 |  Maryland
 857  Armandas Bancevicius      =  +1.19       99  |   +0.15 1503 |   +1.04  535 |   +9.34  787 |  UT Martin
 858  Anthony Brown Jr          =  +1.19      160  |   +0.02 1655 |   +1.17  443 |  +19.54  210 |  Vanderbilt
 859  Ayden Evans               =  +1.19      216  |   +0.10 1574 |   +1.09  497 |   +1.49 1457 |  Maine
 860  Seven Spurlock            =  +1.19      117  |   +1.29  493 |   -0.10 1809 |   +5.51 1071 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jake Wahlin               =  +1.19      191  |   +0.35 1282 |   +0.84  700 |  +13.39  492 |  BYU
 862  Fynn Lastring             =  +1.18      137  |   +0.69  945 |   +0.49 1050 |   +9.29  789 |  New Mexico
 863  Bubu Benjamin             =  +1.18      225  |   +0.31 1326 |   +0.87  672 |   +8.02  874 |  Old Dominion
 864  Caleb Embeya              =  +1.18      176  |   +1.09  618 |   +0.09 1547 |   +8.07  873 |  Towson
 865  Evan Sterck               =  +1.18      170  |   +0.77  869 |   +0.41 1150 |   -6.19 2193 |  Jacksonville
 866  Corneilous Williams       =  +1.18      157  |   +2.40   92 |   -1.22 2906 |   +5.19 1097 |  Memphis
 867  Peyton McCollum           =  +1.17      126  |   +1.64  312 |   -0.46 2239 |  +17.33  306 |  Iowa
 868  Taj Au-Duke               =  +1.17      266  |   +0.20 1454 |   +0.98  588 |  +11.71  608 |  St. Bonaventure
 869  Myles Rigsby              =  +1.17      229  |   -0.24 1974 |   +1.42  304 |   +8.22  862 |  Tulsa
 870  Chance Westry             =  +1.17      166  |   +0.73  906 |   +0.44 1103 |  +11.55  621 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Tre Holloman              =  +1.17      230  |   +1.04  649 |   +0.12 1509 |   +9.03  805 |  Grand Canyon
 872  Onyx Nnani                =  +1.17      256  |   -0.15 1859 |   +1.32  351 |   +0.13 1574 |  Bryant
 873  Jaidyn Coon               =  +1.16       88  |   +0.73  896 |   +0.43 1122 |  +20.49  180 |  Iowa
 874  Baron Walker              =  +1.16       72  |   +0.44 1183 |   +0.72  795 |  +15.60  373 |  Butler
 875  Trevon Payton             =  +1.16      222  |   -0.65 2394 |   +1.81  149 |   +0.41 1553 |  Bradley
 876  Tyler Doyle               =  +1.16      327  |   +1.00  678 |   +0.16 1475 |   -4.40 2046 |  Bellarmine
 877  Miles Rubin               =  +1.16      223  |   +0.29 1343 |   +0.87  674 |   +9.86  751 |  Tennessee
 878  Brian Harris              =  +1.16       97  |   +0.47 1145 |   +0.68  837 |   +4.51 1150 |  South Carolina St.
 879  Kamden McGilveary         =  +1.16      118  |   +0.93  738 |   +0.22 1368 |   -1.25 1716 |  Ball St.
 880  Max Vanlaningham          =  +1.15       97  |   -0.07 1774 |   +1.23  410 |   +2.89 1321 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Nick Allen                =  +1.15       87  |   +0.59 1040 |   +0.56  980 |   +8.70  832 |  Illinois St.
 882  Isaiah Brown              =  +1.15      101  |   +0.73  899 |   +0.42 1133 |   +7.94  884 |  Howard
 883  Xabi Lopez                =  +1.15       80  |   +1.46  392 |   -0.31 2071 |   +7.32  926 |  Abilene Christian
 884  Adrian Wooley             =  +1.15      289  |   +1.47  387 |   -0.32 2083 |   +6.30 1002 |  Louisville
 885  Beckett Currie            =  +1.15      313  |   +0.84  820 |   +0.31 1255 |   +0.18 1571 |  Lafayette
 886  Rrezon Elezaj             =  +1.15       72  |   +0.58 1054 |   +0.57  970 |   +9.28  791 |  App State
 887  Luke Laczkowski           =  +1.14       87  |   +0.32 1318 |   +0.83  711 |  +15.68  366 |  Saint Louis
 888  Tayshawn Comer            =  +1.14      245  |   -0.41 2156 |   +1.55  244 |   +5.25 1091 |  Washington
 889  Tamiel Green              =  +1.14      149  |   +0.88  793 |   +0.26 1317 |   -0.47 1636 |  Northern Ariz.
 890  Blake Buchanan            =  +1.14      171  |   -0.62 2370 |   +1.76  169 |  +15.84  358 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Zach Halligan             =  +1.14      148  |   -0.21 1929 |   +1.35  339 |  +10.59  686 |  Akron
 892  Gavin Ripp                =  +1.14      253  |   +0.65  977 |   +0.49 1061 |   +4.84 1121 |  Pacific
 893  Ven-Allen Lubin           =  +1.14      285  |   +0.97  702 |   +0.16 1464 |  +12.35  561 |  NC State
 894  Peyton Marshall           =  +1.14      109  |   +0.96  713 |   +0.18 1434 |  +13.19  503 |  Charlotte
 895  Jaylen Benard             =  +1.13      290  |   +0.81  849 |   +0.33 1233 |   +1.49 1458 |  Longwood
 896  Dylan Darling             =  +1.13      267  |   -0.59 2349 |   +1.72  181 |  +11.07  650 |  Grand Canyon
 897  Panagiotis Pagonis        =  +1.13      192  |   +0.71  916 |   +0.42 1139 |   +1.54 1448 |  Drexel
 898  Kenyon Giles              =  +1.13      259  |   +1.33  459 |   -0.20 1928 |  +11.60  616 |  Wichita St.
 899  Bangot Dak                =  +1.13      148  |   +0.43 1191 |   +0.70  819 |  +20.27  186 |  Vanderbilt
 900  Trent Mosquera            =  +1.13      251  |   +0.50 1121 |   +0.62  910 |   +8.18  865 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Jaylin Stewart            =  +1.12      112  |   +1.56  348 |   -0.43 2209 |   +6.28 1006 |  SMU
 902  Mason Klabo               =  +1.12      194  |   +1.52  363 |   -0.40 2171 |   +3.39 1264 |  Illinois St.
 903  Kayvaun Mulready          =  +1.12      283  |   +1.97  191 |   -0.85 2610 |  +10.06  736 |  Georgetown
 904  Julien Gomez              =  +1.12      139  |   +0.45 1169 |   +0.67  852 |   +8.36  855 |  Western Mich.
 905  Morris Ugusuk             =  +1.12      204  |   +1.24  522 |   -0.12 1820 |   +7.59  906 |  Stony Brook
 906  Eugene Alvin              =  +1.12       70  |   +0.80  853 |   +0.32 1243 |   +9.37  786 |  Delaware
 907  Riley Jacobs              =  +1.12      265  |   +0.71  913 |   +0.41 1151 |   -4.82 2078 |  UMBC
 908  Ian Platteeuw             =  +1.12      250  |   +0.14 1507 |   +0.98  586 |  +11.94  588 |  Davidson
 909  Sam Wright                =  +1.12      202  |   +1.26  511 |   -0.14 1858 |   +3.61 1236 |  Colgate
 910  Obinna Ekezie Jr.         =  +1.12      141  |   +0.48 1140 |   +0.64  892 |   +9.55  773 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Giannos Xanthopoulos      =  +1.12       86  |   -0.58 2326 |   +1.70  192 |   +7.87  889 |  New Hampshire
 912  Mekai Johnson             =  +1.12       79  |   +0.02 1654 |   +1.09  496 |  +12.48  552 |  Saint Joseph's
 913  Rytis Petraitis           =  +1.11       74  |   +0.38 1238 |   +0.73  787 |  +14.72  415 |  New Mexico
 914  Damarien Yates            =  +1.11       98  |   +0.14 1512 |   +0.98  587 |   -1.15 1705 |  North Ala.
 915  Acen Jimenez              =  +1.11      118  |   +0.91  762 |   +0.20 1395 |   +6.16 1023 |  Dartmouth
 916  Hunter Harding            =  +1.11      128  |   +1.45  396 |   -0.34 2105 |   +0.36 1557 |  Elon
 917  Eetu Heinonen             =  +1.11       88  |   -0.00 1686 |   +1.12  477 |  +18.25  263 |  Davidson
 918  Isaiah Watts              =  +1.11      215  |   +0.28 1347 |   +0.83  710 |   +2.64 1341 |  UTSA
 919  Kenyon DeMuynck           =  +1.11      200  |   +1.17  561 |   -0.06 1753 |   -3.98 2003 |  Idaho St.
 920  Riley Kugel               =  +1.11      228  |   +1.52  369 |   -0.41 2189 |   +8.70  833 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Kachi Nzeh                =  +1.10      220  |   +0.27 1367 |   +0.83  705 |   +4.54 1145 |  Delaware
 922  Isaiah Lewis              =  +1.10      132  |   -0.05 1746 |   +1.16  455 |   +1.83 1420 |  A&M-Corpus Christi
 923  Boubacar Djigo            =  +1.10      112  |   +0.29 1336 |   +0.81  727 |  +11.08  646 |  Marshall
 924  Teagan Moore              =  +1.10      247  |   +0.18 1463 |   +0.91  633 |   +0.66 1529 |  Western Ky.
 925  JaQualon "JQ" Roberts     =  +1.10      117  |   +0.10 1564 |   +0.99  571 |  +14.70  420 |  Davidson
 926  Jack Janicki              =  +1.10      104  |   +0.62 1007 |   +0.47 1072 |  +13.51  484 |  Wisconsin
 927  Isaac Hawkins             =  +1.10      161  |   +1.19  547 |   -0.09 1797 |   +4.52 1148 |  Utah Valley
 928  Drew Scharnowski          =  +1.10       72  |   +0.60 1029 |   +0.50 1045 |  +15.65  370 |  Duke
 929  Owen Freeman              =  +1.09      126  |   +2.01  181 |   -0.91 2657 |  +12.53  547 |  Auburn
 930  Arne Osojnik              =  +1.09       87  |   -0.32 2064 |   +1.41  307 |   +2.32 1378 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Jalen Vazquez             =  +1.09      228  |   +0.96  705 |   +0.13 1503 |   +3.91 1210 |  Lehigh
 932  Sader Servilus            =  +1.09       92  |   +0.33 1306 |   +0.76  767 |   +6.47  983 |  Valparaiso
 933  Junior County             =  +1.09      132  |   +0.99  689 |   +0.10 1536 |  +10.46  701 |  UConn
 934  Josiah Sanders            =  +1.09      253  |   +0.22 1427 |   +0.87  670 |   +6.39  989 |  Colorado
 935  TreVaun Clark             =  +1.09      110  |   +0.68  953 |   +0.40 1152 |   +6.15 1024 |  UT Arlington
 936  Gavin Doty                =  +1.08      189  |   +0.97  704 |   +0.12 1514 |  +12.25  569 |  Syracuse
 937  Devin Williams            =  +1.08      180  |   +0.63  996 |   +0.45 1095 |  +11.29  632 |  Seton Hall
 938  Efe Demirel               =  +1.08      206  |   +0.41 1215 |   +0.67  846 |  +10.42  705 |  Grand Canyon
 939  Jemai Lake                =  +1.08      129  |   +0.89  784 |   +0.19 1419 |  +18.68  235 |  Oregon St.
 940  Joson Sanon               =  +1.08      167  |   +0.92  753 |   +0.16 1468 |  +13.39  491 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Jevon Porter              =  +1.08      280  |   +1.37  441 |   -0.29 2043 |   +5.90 1038 |  LMU (CA)
 942  KJ LaMonte                =  +1.07      209  |   +0.52 1105 |   +0.55  991 |   -0.90 1680 |  Mercer
 943  Jah Hatchett              =  +1.07      247  |   +0.36 1266 |   +0.71  808 |   +6.00 1034 |  Fairfield
 944  Kyle Jorgensen            =  +1.07      252  |   +0.28 1354 |   +0.80  738 |   +3.15 1297 |  Colorado St.
 945  Darius Ratliff            =  +1.07      204  |   +0.72  911 |   +0.35 1203 |  +17.65  293 |  Southern California
 946  Trevon Carter-Givens      =  +1.07       92  |   -0.37 2121 |   +1.44  288 |  +13.97  462 |  Creighton
 947  Jaden Daughtry            =  +1.07      180  |   +0.73  903 |   +0.34 1214 |   +7.96  877 |  Stony Brook
 948  Kanaan Carlyle            =  +1.07      303  |   +0.96  710 |   +0.11 1526 |   +4.30 1174 |  Fla. Atlantic
 949  Dylan Williamson          =  +1.07      259  |   +0.38 1244 |   +0.69  827 |  +14.09  450 |  Rhode Island
 950  Colin White               =  +1.07      107  |   +0.23 1407 |   +0.84  704 |  +10.78  668 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Nick Townsend             =  +1.07      350  |   +0.59 1042 |   +0.48 1068 |   +7.36  923 |  Stanford
 952  Cam Miles                 =  +1.06      301  |   +1.34  456 |   -0.27 2021 |   +2.39 1370 |  UNLV
 953  Xavier Amos               =  +1.06      109  |   -0.25 1981 |   +1.31  355 |   +9.14  801 |  Loyola Chicago
 954  Jerrin Samuel             =  +1.06      113  |   +0.17 1477 |   +0.89  653 |  +10.65  683 |  Furman
 955  Jeremiah Cherry           =  +1.06      225  |   +1.37  439 |   -0.31 2070 |  +10.67  679 |  San Diego St.
 956  Bryce Slay                =  +1.06      321  |   +0.63  998 |   +0.43 1124 |   +6.47  984 |  Marshall
 957  Luke Wilson               =  +1.06      172  |   +0.42 1208 |   +0.64  886 |   +8.55  842 |  Syracuse
 958  Jaziah Harper             =  +1.05      135  |   +1.91  211 |   -0.85 2617 |   +1.06 1489 |  North Dakota St.
 959  Jacob Bascom              =  +1.05      100  |   -0.27 1999 |   +1.31  354 |   +3.60 1238 |  Central Mich.
 960  Zach Clemence             =  +1.05      208  |   +1.18  554 |   -0.13 1843 |  +13.28  500 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Austin Swartz             =  +1.05      278  |   +0.29 1340 |   +0.76  769 |   +5.45 1075 |  Creighton
 962  Jeremiah Jones            =  +1.05      190  |   +1.01  671 |   +0.04 1624 |  +13.42  489 |  Lamar University
 963  Dax Hall                  =  +1.04      153  |   +1.76  261 |   -0.72 2492 |  +13.60  479 |  New Mexico
 964  Money Williams            =  +1.04      229  |   +1.23  523 |   -0.20 1916 |   +9.26  792 |  Boston College
 965  Justin Román              =  +1.04      182  |   -0.05 1738 |   +1.08  501 |   +5.88 1042 |  FIU
 966  Malick Kordel             =  +1.04      123  |   +0.22 1420 |   +0.82  719 |  +13.99  460 |  Minnesota
 967  Cedric Taylor III         =  +1.04      314  |   -0.30 2033 |   +1.33  347 |   +2.81 1325 |  Howard
 968  Javan Simmons             =  +1.03      240  |   +0.96  707 |   +0.07 1577 |   +5.36 1085 |  Ohio
 969  Brayden Boe               =  +1.03      109  |   +0.78  865 |   +0.25 1342 |  +23.46  113 |  Utah St.
 970  Korbin Dixon              =  +1.02       75  |   -0.26 1992 |   +1.28  374 |   +6.44  985 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Jaylen Smith              =  +1.02      260  |   +1.14  583 |   -0.12 1822 |   +3.49 1255 |  Kansas City
 972  Jay Rodgers               =  +1.02       88  |   +0.51 1118 |   +0.51 1030 |  +15.57  375 |  Penn St.
 973  Trevor Mullin             =  +1.01      313  |   +1.10  609 |   -0.09 1783 |   -2.73 1881 |  Yale
 974  Karim Rtail               =  +1.01      148  |   +2.09  165 |   -1.08 2812 |   +4.38 1160 |  Campbell
 975  Alonzo Dodd               =  +1.01      265  |   +1.13  586 |   -0.12 1828 |   -5.15 2109 |  East Texas A&M
 976  Evan Chatman              =  +1.01      156  |   -1.06 2749 |   +2.07   85 |  +13.15  506 |  Baylor
 977  Ryan Beasley              =  +1.01      306  |   +0.70  930 |   +0.30 1260 |   +4.34 1168 |  Washington
 978  Evan Ashe                 =  +1.01      144  |   +0.51 1110 |   +0.49 1051 |   +2.81 1327 |  Binghamton
 979  Roddie Anderson III       =  +1.01      243  |   +0.21 1439 |   +0.80  733 |  +11.20  638 |  Seton Hall
 980  Vincent Delano            =  +1.00      190  |   +0.70  929 |   +0.30 1269 |   -3.99 2004 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Camden Heide              =  +1.00      227  |   +0.94  726 |   +0.06 1599 |  +10.27  719 |  South Carolina
 982  Griffen Goodbary          =  +0.99       73  |   +0.29 1341 |   +0.70  818 |   +8.70  831 |  Drake
 983  Ben Oosterbaan            =  +0.99      195  |   -0.21 1921 |   +1.20  426 |   +8.19  863 |  San Francisco
 984  Yonatan Levy              =  +0.99      189  |   +0.68  950 |   +0.30 1259 |   +4.99 1109 |  Chattanooga
 985  Kendall Campbell          =  +0.99      144  |   +0.78  866 |   +0.21 1388 |   +5.50 1072 |  ETSU
 986  Cade Phillips             =  +0.98      102  |   -0.25 1975 |   +1.23  408 |  +27.35   47 |  Texas A&M
 987  LA Pratt                  =  +0.98      303  |   +0.99  688 |   -0.00 1683 |   +0.67 1527 |  Northwestern
 988  Goc Malual                =  +0.98       72  |   -1.26 2896 |   +2.24   60 |  +12.67  536 |  Colorado
 989  Elijah Parker             =  +0.98      129  |   +0.24 1395 |   +0.74  780 |   +2.79 1330 |  Central Conn. St.
 990  Walter Campbell           =  +0.98       90  |   +0.16 1491 |   +0.82  715 |   -0.90 1682 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Brycen Blaine             =  +0.98      290  |   -0.42 2169 |   +1.40  316 |   +4.55 1141 |  East Carolina
 992  A'lahn Sumler             =  +0.98      305  |   +0.82  838 |   +0.16 1466 |  +13.24  502 |  Pittsburgh
 993  Tanner Toolson            =  +0.98      246  |   +1.84  231 |   -0.87 2627 |  +10.70  675 |  TCU
 994  Seydina N'Diaye           =  +0.98      171  |   +0.10 1562 |   +0.87  671 |   +5.75 1054 |  FIU
 995  Clyde Walters             =  +0.98       92  |   +0.07 1600 |   +0.91  637 |  +12.24  570 |  Providence
 996  Taj Manning               =  +0.97      131  |   +0.12 1537 |   +0.85  691 |  +17.45  299 |  Iowa St.
 997  Isaiah Williams           =  +0.97      133  |   +0.37 1260 |   +0.61  923 |  +10.16  726 |  Wright St.
 998  Diing Maiwen              =  +0.96       95  |   +0.35 1276 |   +0.61  918 |   +2.37 1375 |  FDU
 999  Maki Johnson              =  +0.96      173  |   +1.61  324 |   -0.65 2421 |   +4.66 1131 |  ETSU
1000  Brayden Young             =  +0.96      187  |   -0.71 2460 |   +1.67  204 |   +3.01 1313 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Tama Isaac                =  +0.96      222  |   -0.12 1825 |   +1.08  503 |   +3.95 1204 |  UC Irvine
1002  Foday Sheriff             =  +0.96      189  |   +1.64  308 |   -0.68 2456 |   -5.06 2099 |  Chicago St.
1003  Elijah Moore              =  +0.96      200  |   +1.01  670 |   -0.06 1744 |   +4.87 1119 |  McNeese
1004  Rashad King               =  +0.95      354  |   +0.53 1091 |   +0.42 1131 |   +0.61 1535 |  Northeastern
1005  Nino Carter-Smith         =  +0.95       88  |   +0.89  780 |   +0.06 1590 |   +7.53  914 |  NIU
1006  Macon Emory               =  +0.95      162  |   +0.49 1134 |   +0.46 1084 |   +9.66  762 |  Tulsa
1007  Gabe Weis                 =  +0.95      120  |   +0.84  821 |   +0.11 1518 |   +3.44 1260 |  Western Ky.
1008  Kris Keinys               =  +0.95      136  |   +0.39 1233 |   +0.56  982 |   +8.69  834 |  Houston Christian
1009  Danny Delgardo III        =  +0.95      182  |   -0.25 1982 |   +1.20  427 |   +8.11  869 |  N.C. A&T
1010  Jeremiah Davis            =  +0.94      204  |   +1.91  210 |   -0.97 2712 |   +0.16 1572 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Vincent Neugebauer        =  +0.94      192  |   +0.05 1616 |   +0.89  654 |   +2.90 1320 |  Belmont
1012  Duke Brennan              =  +0.94       74  |   +0.59 1043 |   +0.35 1207 |  +21.03  165 |  Oklahoma
1013  Khaafiq Myers             =  +0.94      235  |   +0.35 1281 |   +0.59  946 |   +6.79  958 |  Saint Joseph's
1014  Hank Alvey                =  +0.94      257  |   +0.48 1141 |   +0.46 1089 |   +2.18 1391 |  Lehigh
1015  Josh Reed                 =  +0.93      245  |   +0.88  795 |   +0.06 1593 |  +10.76  671 |  Penn St.
1016  Isaiah Sy                 =  +0.93      185  |   -0.87 2595 |   +1.80  153 |   +9.93  749 |  San Diego St.
1017  Derek Rollins             =  +0.93      110  |   +0.57 1059 |   +0.35 1204 |   -1.08 1700 |  Lindenwood
1018  Josh Bowman               =  +0.92      101  |   +1.25  513 |   -0.34 2103 |   +8.52  843 |  Chattanooga
1019  Lazar Milosevic           =  +0.92      176  |   +1.70  277 |   -0.79 2560 |   +1.73 1434 |  Longwood
1020  Cooper Schwieger          =  +0.91      128  |   +0.42 1197 |   +0.49 1058 |  +17.18  314 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Ne'quan Brown             =  +0.91      195  |   +0.81  848 |   +0.10 1531 |   -0.47 1634 |  Green Bay
1022  Josh Ward                 =  +0.91      241  |   +1.03  662 |   -0.12 1829 |   +2.59 1346 |  Cal St. Fullerton
1023  Langston Redfield         =  +0.91      111  |   +0.54 1088 |   +0.37 1189 |   +5.73 1056 |  UC Irvine
1024  Matthieu Biembongo        =  +0.91      112  |   -1.04 2727 |   +1.94  116 |   -0.22 1607 |  Western Ill.
1025  Bo Ogden                  =  +0.91      114  |   +0.05 1620 |   +0.86  688 |  +19.96  193 |  Texas
1026  Joshua Dalton             =  +0.90      248  |   +0.55 1075 |   +0.35 1208 |   -2.04 1805 |  Elon
1027  Ali Assran                =  +0.90      113  |   +0.01 1671 |   +0.89  648 |   -3.06 1915 |  Cal Poly
1028  Conrad Luczynski          =  +0.90      131  |   +0.60 1031 |   +0.30 1263 |   -2.26 1829 |  Central Mich.
1029  Jordan Smith Jr           =  +0.90      241  |   +1.49  379 |   -0.60 2373 |   +6.75  962 |  Arkansas
1030  Aginaldo Neto             =  +0.90      320  |   +0.85  812 |   +0.04 1615 |   +7.00  945 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Tyler Jackson             =  +0.89       88  |   +0.29 1337 |   +0.60  936 |   -3.19 1932 |  Hampton
1032  Aden Holloway             =  +0.89      210  |   +0.70  937 |   +0.20 1407 |   +3.58 1241 |  Alabama
1033  EJ Vernon                 =  +0.89      134  |   -0.37 2123 |   +1.26  388 |   +6.89  953 |  Boston U.
1034  Brooklyn Hicks            =  +0.89      232  |   +0.08 1592 |   +0.81  724 |   +1.19 1478 |  CSUN
1035  Dellquan Warren           =  +0.89      176  |   +1.04  657 |   -0.15 1863 |   +5.95 1035 |  McNeese
1036  Antonio Dorn              =  +0.89      107  |   +0.89  786 |   -0.00 1677 |  +12.88  521 |  Wake Forest
1037  Grant Neal                =  +0.88      160  |   +0.44 1175 |   +0.44 1105 |   -3.18 1931 |  Bellarmine
1038  Ashley Sims, II           =  +0.88      229  |   +0.25 1381 |   +0.63  902 |   -7.13 2288 |  Southeastern La.
1039  Conrad Martinez           =  +0.88      141  |   +0.20 1444 |   +0.68  843 |  +14.17  443 |  High Point
1040  Chandler Jackson          =  +0.88      213  |   +1.13  587 |   -0.25 1996 |   -9.63 2506 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Efeosa Oliogu-Elabor      =  +0.88      187  |   -0.00 1692 |   +0.88  663 |  +13.03  508 |  George Mason
1042  Moussa Konare             =  +0.87      137  |   -0.21 1926 |   +1.08  502 |   +1.76 1431 |  Western Ky.
1043  Will McClendon            =  +0.87      192  |   +0.78  861 |   +0.09 1549 |   +4.49 1154 |  Pepperdine
1044  Ronnie Harrison           =  +0.87      217  |   +0.60 1032 |   +0.28 1290 |   +0.09 1576 |  Washington St.
1045  Jaden Tengan              =  +0.87      255  |   +1.94  197 |   -1.07 2804 |   -2.41 1842 |  Long Beach St.
1046  Jerrell Colbert           =  +0.87       94  |   +0.04 1639 |   +0.83  707 |   +8.91  819 |  McNeese
1047  Christopher Kirkpatrick   =  +0.87      249  |   +0.94  733 |   -0.07 1766 |   +2.40 1367 |  Princeton
1048  Hayden Jones              =  +0.87       78  |   +1.00  682 |   -0.13 1839 |   +6.26 1014 |  Wisconsin
1049  Tyrell Ward               =  +0.86       92  |   +0.82  836 |   +0.05 1610 |  +15.66  369 |  VCU
1050  Christian Jones           =  +0.86      200  |   +0.49 1135 |   +0.38 1182 |  +13.58  481 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Caleb Foster              =  +0.86      190  |   +0.25 1388 |   +0.62  914 |  +10.68  677 |  Duke
1052  Massamba Diop             =  +0.86      195  |   +0.84  817 |   +0.02 1640 |   +7.28  929 |  Gonzaga
1053  Marqus Marion             =  +0.86      186  |   +0.02 1659 |   +0.84  698 |   +1.51 1451 |  ETSU
1054  Ruben Dominguez           =  +0.86      169  |   -0.77 2517 |   +1.63  217 |  +11.42  627 |  Xavier
1055  Matas Buteliauskas        =  +0.86       74  |   -0.55 2300 |   +1.41  311 |   +1.78 1428 |  Buffalo
1056  Todd Brogna               =  +0.86      251  |   -0.07 1769 |   +0.93  619 |   -0.97 1689 |  Merrimack
1057  Jayce Nathaniel           =  +0.85      171  |   +0.43 1187 |   +0.42 1137 |   +6.04 1030 |  UIC
1058  Amadou Doumbia            =  +0.85      199  |   -0.10 1804 |   +0.95  606 |   +7.10  937 |  Arkansas St.
1059  Trevon Lewis              =  +0.85       91  |   +0.14 1513 |   +0.71  807 |  -11.37 2630 |  Texas Southern
1060  Matt Mayock               =  +0.85      255  |   +1.29  494 |   -0.44 2215 |   +0.77 1518 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Malachi Moreno            =  +0.85      228  |   +2.27  126 |   -1.42 3021 |   +3.68 1230 |  Kentucky
1062  CJ Beaumont               =  +0.85       86  |   +0.12 1542 |   +0.73  784 |  +11.10  645 |  Kennesaw St.
1063  Samson Aletan             =  +0.85       71  |   -0.12 1823 |   +0.97  592 |  +10.26  721 |  Providence
1064  Trent Egbiremolen         =  +0.85      354  |   +1.12  595 |   -0.27 2017 |   +4.38 1162 |  Siena
1065  Gabriel Landeira          =  +0.85      115  |   +0.63 1001 |   +0.22 1370 |  +12.51  550 |  Georgetown
1066  Buddy Hammer Jr.          =  +0.85      133  |   +0.00 1678 |   +0.84  695 |   +9.62  764 |  Akron
1067  Chris Riddle              =  +0.84       92  |   +1.00  680 |   -0.16 1872 |   +1.18 1480 |  Toledo
1068  Mason Ritter              =  +0.84      235  |   +0.94  736 |   -0.09 1790 |   +7.67  903 |  Columbia
1069  Ladji Coulibaly           =  +0.84      115  |   +0.22 1415 |   +0.62  911 |  +12.90  518 |  Seattle U
1070  Tyus Parrish-Tillman      =  +0.84      210  |   +0.12 1540 |   +0.73  794 |   -0.76 1661 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  RJ Jones                  =  +0.84      121  |   +0.56 1068 |   +0.28 1288 |   +2.74 1332 |  Washington St.
1072  Dylan James               =  +0.84      215  |   -0.54 2285 |   +1.39  326 |  +19.17  219 |  George Washington
1073  Damien Mayo Jr.           =  +0.84      241  |   +1.40  421 |   -0.56 2335 |   +4.50 1151 |  Southern Ill.
1074  Jaden Toombs              =  +0.84      248  |   +1.18  556 |   -0.34 2108 |  +10.14  728 |  SMU
1075  Jaen Chatman              =  +0.84       77  |   +0.99  692 |   -0.15 1861 |  +17.64  294 |  Rhode Island
1076  Bilal Abdur-Rahman        =  +0.84      155  |   -0.20 1915 |   +1.04  538 |   +0.79 1515 |  Alabama A&M
1077  Abou Magassa              =  +0.84      127  |   +0.96  708 |   -0.12 1831 |   -0.76 1660 |  UNC Asheville
1078  Cayden Vasko              =  +0.83       72  |   +0.58 1051 |   +0.25 1331 |  +14.73  414 |  UCF
1079  DeMarco Johnson           =  +0.83       73  |   +0.54 1086 |   +0.29 1274 |  +11.63  614 |  Marshall
1080  Logan Imes                =  +0.83      209  |   +0.08 1586 |   +0.75  773 |   +7.34  924 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Luke Moore                =  +0.83      193  |   -0.04 1726 |   +0.86  680 |   -5.00 2092 |  Central Ark.
1082  Curtis Williams Jr.       =  +0.83      216  |   +0.13 1520 |   +0.69  826 |  +12.98  512 |  High Point
1083  Anton Bonke               =  +0.82      106  |   +0.10 1573 |   +0.73  793 |  +14.71  417 |  Michigan St.
1084  Caden Powell              =  +0.82      168  |   +0.61 1019 |   +0.22 1379 |  +10.42  707 |  Baylor
1085  Kevin Overton             =  +0.82      183  |   -0.50 2253 |   +1.32  350 |  +10.94  659 |  Auburn
1086  Jaxson Bell               =  +0.82       78  |   +0.22 1419 |   +0.60  931 |   +9.23  795 |  Furman
1087  Reid Ducharme             =  +0.82      274  |   +0.83  826 |   -0.01 1686 |   +4.60 1136 |  Siena
1088  Andrew Alekseyenko        =  +0.82      234  |   +0.04 1632 |   +0.78  756 |   +1.22 1474 |  Colgate
1089  Dallas Gardner            =  +0.82      345  |   +0.77  874 |   +0.05 1605 |   +0.05 1578 |  Ga. Southern
1090  Jazz Gardner              =  +0.82      139  |   -0.23 1959 |   +1.05  529 |   +9.56  771 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Cobi Campbell             =  +0.82       88  |   +1.52  366 |   -0.70 2471 |   +6.34  998 |  Liberty
1092  Jibbe Sicking             =  +0.81      189  |   -0.44 2192 |   +1.26  390 |   +3.85 1214 |  Kansas City
1093  Chendall Weaver           =  +0.81      152  |   +0.12 1539 |   +0.69  828 |  +18.45  252 |  Houston
1094  Kamari Jones              =  +0.81      110  |   +0.18 1471 |   +0.63  901 |   -3.71 1982 |  LIU
1095  Roor Akhuar               =  +0.80      174  |   -0.12 1818 |   +0.92  621 |   +7.84  895 |  Fordham
1096  Sean Logan                =  +0.80      215  |   -0.83 2558 |   +1.63  215 |   +7.06  939 |  Saint Joseph's
1097  Abdramane Siby            =  +0.80      114  |   +0.59 1044 |   +0.21 1385 |  +11.35  631 |  Syracuse
1098  Nikas Stuknys             =  +0.80      137  |   +0.67  956 |   +0.12 1508 |   +4.52 1149 |  UT Martin
1099  Ben Shtolzberg            =  +0.80      137  |   +0.63 1000 |   +0.17 1457 |  +15.02  403 |  Murray St.
1100  Aidan Cammann             =  +0.79      154  |   +0.60 1027 |   +0.19 1414 |  +10.06  737 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Emmanuel Okorafor         =  +0.79       99  |   +0.60 1023 |   +0.19 1422 |   +9.80  754 |  Wichita St.
1102  BJ Ranson                 =  +0.79      225  |   -0.09 1791 |   +0.88  662 |   +6.76  961 |  Saint Joseph's
1103  Austin Parks              =  +0.79      192  |   -0.09 1789 |   +0.88  665 |   +1.88 1412 |  Toledo
1104  Jalen Wilson              =  +0.79      150  |   -0.41 2160 |   +1.20  424 |   -3.69 1979 |  UNI
1105  Martay Barnes             =  +0.79      133  |   +0.51 1113 |   +0.28 1295 |  +15.52  378 |  Florida St.
1106  Michael Phillips II       =  +0.79      108  |   +0.34 1288 |   +0.44 1102 |  +17.93  276 |  Marquette
1107  Ethan Taylor              =  +0.78      105  |   +0.36 1273 |   +0.43 1120 |  +14.07  455 |  Michigan St.
1108  Brett Freeman             =  +0.78      140  |   -0.47 2241 |   +1.26  392 |   -1.66 1763 |  Tarleton St.
1109  Luka Savanovic            =  +0.78       94  |   +0.38 1241 |   +0.40 1156 |   +3.40 1262 |  Campbell
1110  Dusan Makitan             =  +0.78      270  |   +1.46  393 |   -0.68 2455 |   +5.16 1101 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  LeJuan Watts              =  +0.78      264  |   +0.71  914 |   +0.06 1584 |   +4.05 1195 |  Washington
1112  Akai Fleming              =  +0.77       96  |   +0.51 1114 |   +0.26 1313 |  +15.32  387 |  Cincinnati
1113  Alex Zakheim              =  +0.77      129  |   +1.04  658 |   -0.26 2010 |   +6.35  997 |  Boston U.
1114  Rob Lee Jr.               =  +0.77      162  |   +0.36 1270 |   +0.41 1142 |   +5.90 1039 |  Western Mich.
1115  Ian Inman                 =  +0.77      198  |   +0.64  991 |   +0.13 1500 |   +6.27 1010 |  Colorado
1116  Dante Censori-Hercules    =  +0.77      135  |   -0.09 1792 |   +0.86  687 |   +0.34 1559 |  Portland
1117  Luke Gray                 =  +0.77      186  |   +0.41 1218 |   +0.36 1199 |   -1.58 1750 |  Oral Roberts
1118  Rolyns Aligbe             =  +0.77      153  |   -0.37 2115 |   +1.13  471 |  +10.98  657 |  Xavier
1119  TJ Nadeau                 =  +0.76      264  |   +0.34 1293 |   +0.43 1127 |   +1.10 1485 |  Tulane
1120  Quante Berry              =  +0.76      213  |   +0.96  717 |   -0.19 1914 |  +11.47  624 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Danny Carbuccia           =  +0.76      223  |   -0.71 2459 |   +1.46  283 |   +2.96 1316 |  Massachusetts
1122  Christian Martin          =  +0.75       82  |   +0.13 1527 |   +0.62  907 |   +5.39 1079 |  Massachusetts
1123  Anthony Isaac Jr.         =  +0.75      189  |   +0.28 1349 |   +0.47 1076 |   +3.38 1267 |  Purdue Fort Wayne
1124  Marqui Worthy             =  +0.75      214  |   +1.09  614 |   -0.35 2118 |   +6.95  949 |  San Diego
1125  Kyle Evans                =  +0.74      144  |   -0.29 2022 |   +1.04  542 |  +13.27  501 |  NC State
1126  Jaylen Harrell            =  +0.74      253  |   +2.25  130 |   -1.51 3060 |   -1.85 1786 |  Washington St.
1127  Imanuel Zorgvol           =  +0.74      143  |   +0.08 1590 |   +0.66  859 |   -2.99 1910 |  Hofstra
1128  Dontrez Williams          =  +0.74      221  |   +0.57 1067 |   +0.18 1440 |   +2.82 1324 |  UNLV
1129  Rory Hawke                =  +0.74       94  |   +1.30  486 |   -0.56 2338 |  +13.59  480 |  Saint Mary's (CA)
1130  Josiah Shackelford        =  +0.74      244  |   +1.45  400 |   -0.71 2482 |   +4.43 1159 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Siebe Ledegen             =  +0.73      228  |   +1.33  465 |   -0.60 2375 |   +5.33 1087 |  Ohio
1132  Elton James               =  +0.73      126  |   +1.03  661 |   -0.30 2057 |   +2.11 1396 |  Ga. Southern
1133  Isaiah Mbeng              =  +0.73      178  |   +0.59 1036 |   +0.14 1495 |   -0.32 1618 |  Elon
1134  Stefanos Spartalis        =  +0.73      273  |   -0.71 2461 |   +1.44  293 |   -9.22 2467 |  Monmouth
1135  Jayden Dawson             =  +0.73      183  |   +0.04 1625 |   +0.69  834 |   +3.92 1207 |  Loyola Chicago
1136  Terrence Hayes Jr.        =  +0.73       72  |   +0.15 1495 |   +0.57  963 |  +10.53  693 |  Wright St.
1137  Tristan Burth             =  +0.73      184  |   -0.24 1970 |   +0.97  595 |   -1.37 1723 |  New Haven
1138  Ponce James               =  +0.73      198  |   -0.67 2419 |   +1.40  321 |   +7.29  928 |  N.C. A&T
1139  Aidan Rice                =  +0.72      182  |   +0.01 1669 |   +0.72  805 |   +0.66 1531 |  UC Riverside
1140  Adriel Nyorha             =  +0.72      306  |   +0.78  859 |   -0.06 1748 |   +3.36 1268 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Dallas Thomas             =  +0.72      207  |   +0.15 1500 |   +0.57  966 |   +4.77 1124 |  Clemson
1142  Sean Pouedet              =  +0.72       89  |   -0.15 1861 |   +0.88  667 |   +6.80  957 |  CSU Bakersfield
1143  Terrence Brown            =  +0.72      261  |   +0.40 1223 |   +0.32 1247 |   +5.32 1088 |  North Carolina
1144  Zander Carter             =  +0.72      253  |   +0.80  851 |   -0.08 1777 |   +2.48 1358 |  Liberty
1145  Jamie Kaiser, Jr.         =  +0.72      308  |   +0.87  805 |   -0.15 1866 |   +3.74 1224 |  Richmond
1146  Pearson Carmichael        =  +0.72      209  |   +0.20 1442 |   +0.51 1029 |   +7.87  891 |  Boise St.
1147  Jimmy Oladokun Jr.        =  +0.71      221  |   -0.45 2205 |   +1.17  446 |   +2.20 1389 |  Rice
1148  Izan Almansa              =  +0.71      172  |   -0.01 1701 |   +0.72  797 |   +4.72 1128 |  Gonzaga
1149  Kalu Anya                 =  +0.71      116  |   +0.43 1190 |   +0.28 1285 |  +14.16  445 |  Virginia
1150  Benicio Leons             =  +0.71      156  |   +0.07 1594 |   +0.64  890 |   -4.11 2016 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Xavier McKinney           =  +0.71      133  |   +1.56  346 |   -0.85 2620 |   -0.22 1609 |  Cleveland St.
1152  Jeremy Clayville          =  +0.71      100  |   -0.29 2019 |   +1.00  567 |   -2.76 1884 |  Le Moyne
1153  Karl Poom                 =  +0.71      141  |   +1.09  617 |   -0.38 2150 |   -1.57 1747 |  North Dakota St.
1154  Olivier Rioux             =  +0.71      141  |   +0.44 1177 |   +0.27 1308 |   +3.77 1221 |  UC Irvine
1155  Sam Orme                  =  +0.71      152  |   -0.04 1729 |   +0.74  781 |  +12.95  515 |  Nebraska
1156  Jhett Carter              =  +0.71      196  |   +1.19  546 |   -0.49 2268 |   -0.56 1644 |  Wofford
1157  Boogie Fland              =  +0.70      121  |   +0.42 1205 |   +0.29 1280 |   +3.92 1209 |  Florida
1158  Maxim Logue               =  +0.70       87  |   -0.25 1985 |   +0.96  602 |   +5.01 1107 |  Memphis
1159  Solomon Ominu             =  +0.70      141  |   +0.04 1635 |   +0.66  865 |   -6.54 2232 |  LSU New Orleans
1160  Samuel Hincapie           =  +0.70      242  |   +0.20 1446 |   +0.49 1049 |   +1.40 1466 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Jackson Holt              =  +0.69      142  |   -0.01 1703 |   +0.71  811 |   -5.14 2107 |  Eastern Ky.
1162  Noah Lewis                =  +0.69      122  |   +0.32 1314 |   +0.37 1187 |  +10.15  727 |  Wright St.
1163  Eli Pippins               =  +0.69      214  |   +0.05 1618 |   +0.64  884 |  -15.87 2901 |  Mississippi Val.
1164  Amarri Monroe             =  +0.69      166  |   +1.05  640 |   -0.36 2134 |   +7.53  913 |  Syracuse
1165  Joshua Skinner            =  +0.69      127  |   -1.15 2820 |   +1.84  137 |   -4.04 2009 |  LIU
1166  Robert Vaihola            =  +0.68      243  |   +0.37 1247 |   +0.31 1256 |   +6.11 1027 |  San Jose St.
1167  Gasper Kocevar            =  +0.68       84  |   -0.02 1706 |   +0.70  816 |   +8.08  872 |  Howard
1168  Amon Dörries              =  +0.67      249  |   +2.04  173 |   -1.37 2990 |   +4.27 1179 |  Richmond
1169  Chike Ndefo               =  +0.67      113  |   -1.89 3171 |   +2.56   30 |   +8.40  851 |  Towson
1170  Jonas Nichols             =  +0.67      100  |   +1.12  592 |   -0.45 2229 |   +6.53  977 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Daniel Jacobsen           =  +0.67      256  |   +0.90  770 |   -0.23 1974 |   +4.44 1158 |  Purdue
1172  Adam Harakow              =  +0.67      168  |   -0.18 1892 |   +0.85  693 |   +6.40  988 |  Western Mich.
1173  Nolan Groves              =  +0.66      141  |   -1.51 3038 |   +2.18   66 |  +12.14  576 |  Minnesota
1174  Evan Boisdur              =  +0.66      208  |   +0.25 1390 |   +0.42 1138 |   -1.19 1707 |  Abilene Christian
1175  Jasai Miles               =  +0.66      284  |   +0.41 1213 |   +0.25 1339 |   +4.50 1153 |  LMU (CA)
1176  Andrija Vukovic           =  +0.66       74  |   +1.13  588 |   -0.47 2246 |  +19.26  217 |  George Washington
1177  Ayden Johnson             =  +0.66      267  |   +0.00 1679 |   +0.65  872 |   -0.69 1656 |  Merrimack
1178  Terry McMorris            =  +0.65      168  |   +0.42 1200 |   +0.23 1359 |   +6.35  995 |  San Diego
1179  AJ Clark                  =  +0.65       80  |   +0.23 1412 |   +0.43 1125 |   +3.60 1239 |  VMI
1180  Max Pikaar                =  +0.65      246  |   +0.93  746 |   -0.28 2028 |   +3.81 1218 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Kiyan Anthony             =  +0.65      179  |   +0.27 1368 |   +0.38 1180 |   +6.69  967 |  Syracuse
1182  Jeremy Foumena            =  +0.65      128  |   +0.64  988 |   +0.01 1661 |   +4.20 1185 |  UNLV
1183  Malachi Richmond          =  +0.65      171  |   +0.62 1011 |   +0.03 1630 |   -7.60 2330 |  Eastern Wash.
1184  Bryce Heard               =  +0.65      218  |   +0.04 1626 |   +0.60  929 |   +9.72  758 |  Wichita St.
1185  Kole Williams             =  +0.64      160  |   +0.36 1262 |   +0.28 1289 |   -3.19 1934 |  Le Moyne
1186  K.J. Windham              =  +0.64      264  |   +0.79  858 |   -0.14 1855 |   +5.39 1080 |  James Madison
1187  Noah Feddersen            =  +0.64      243  |   -0.73 2490 |   +1.38  328 |   +4.95 1111 |  Colorado
1188  Josh Ahayere              =  +0.64      215  |   +0.99  685 |   -0.35 2121 |   +1.89 1410 |  Colgate
1189  Ace Buckner               =  +0.64      311  |   +1.60  330 |   -0.96 2701 |   +3.54 1248 |  Clemson
1190  Cam Scott                 =  +0.63      271  |   +1.98  188 |   -1.35 2969 |   -0.94 1686 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Tyler Wagner              =  +0.63      120  |   -0.18 1887 |   +0.81  725 |   +0.73 1520 |  North Dakota
1192  Noah Cleveland            =  +0.63      181  |   -0.37 2127 |   +1.00  563 |   +1.80 1423 |  Illinois St.
1193  Caden Symons              =  +0.63      228  |   +0.52 1104 |   +0.11 1524 |   +1.46 1462 |  Evansville
1194  Jonas Boulefaa            =  +0.63      132  |   +0.46 1161 |   +0.17 1461 |  +13.19  504 |  Murray St.
1195  Bruce Branch III          =  +0.63      256  |   -0.16 1867 |   +0.78  750 |  +11.58  619 |  BYU
1196  Dominykas Daubaris        =  +0.63      118  |   +0.92  747 |   -0.30 2052 |   +8.14  866 |  California
1197  Linus Holmstrom           =  +0.63      216  |   +0.65  981 |   -0.02 1702 |   +0.03 1580 |  Youngstown St.
1198  Jeff Nwankwo              =  +0.62      253  |   -0.12 1822 |   +0.75  778 |   +0.02 1582 |  Youngstown St.
1199  Kaleb Popotte             =  +0.62       83  |   -0.54 2281 |   +1.16  450 |   -5.54 2134 |  Chicago St.
1200  De'Ante Green             =  +0.62      248  |   +0.34 1289 |   +0.28 1286 |   +7.80  896 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Orlando Lovejoy           =  +0.62      269  |   +0.37 1255 |   +0.25 1328 |   -2.89 1901 |  Green Bay
1202  DaKari Spear              =  +0.62      104  |   -1.43 2997 |   +2.05   90 |  +18.64  240 |  Texas Tech
1203  Lenny Anigbata            =  +0.62      229  |   +0.63  993 |   -0.01 1695 |   +3.11 1304 |  Chattanooga
1204  Adlan Elamin              =  +0.62      115  |   +0.25 1389 |   +0.37 1184 |  +11.89  593 |  Cincinnati
1205  Julius Thedford           =  +0.62      173  |   +0.87  799 |   -0.25 1998 |   +4.08 1194 |  Memphis
1206  Jorke Aav                 =  +0.61      147  |   -0.43 2181 |   +1.05  531 |   +1.09 1487 |  Longwood
1207  Derrion Reid              =  +0.61      264  |   -0.09 1787 |   +0.70  820 |   +8.29  857 |  Oklahoma
1208  Braylon Wenger            =  +0.61      275  |   -0.30 2025 |   +0.91  638 |   +3.48 1256 |  Louisiana Tech
1209  Khalil London             =  +0.61      239  |   +0.75  882 |   -0.14 1853 |  -12.68 2722 |  ULM
1210  Erik Makke                =  +0.61      188  |   +1.18  558 |   -0.57 2349 |   +3.39 1265 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Jamarion Davis-Fleming    =  +0.61      103  |   -0.84 2566 |   +1.45  286 |   +5.78 1052 |  Alabama
1212  Preston Fowler            =  +0.61      270  |   +1.20  537 |   -0.60 2371 |   +5.25 1092 |  James Madison
1213  Jameel Morris             =  +0.60      167  |   +0.41 1211 |   +0.19 1415 |   -7.71 2341 |  Bethune-Cookman
1214  Kameron Foman             =  +0.60      250  |   +0.60 1030 |   +0.01 1660 |   -6.84 2262 |  Chicago St.
1215  Trevian Carson            =  +0.60      104  |   +0.32 1317 |   +0.28 1284 |  +12.88  520 |  Cincinnati
1216  Brendan Coyle             =  +0.60      324  |   +0.60 1035 |   +0.00 1663 |   +3.61 1235 |  Siena
1217  Khaman Maker              =  +0.60      154  |   -0.10 1801 |   +0.70  823 |   +7.26  930 |  Marshall
1218  Oliver Junker             =  +0.60       92  |   +0.42 1198 |   +0.18 1437 |   +0.54 1538 |  North Dakota St.
1219  Terrance Arceneaux        =  +0.60      144  |   +0.36 1272 |   +0.24 1351 |  +16.34  345 |  George Washington
1220  Sage Mateo                =  +0.60       71  |   +0.73  904 |   -0.13 1838 |   +5.56 1065 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Jake Holmes               =  +0.59      159  |   +0.97  701 |   -0.38 2153 |   -2.48 1852 |  UC San Diego
1222  Logan Duncomb             =  +0.59      259  |   +1.85  228 |   -1.26 2930 |  +10.34  714 |  Notre Dame
1223  Lazar Djokovic            =  +0.59      244  |   -0.30 2029 |   +0.88  657 |   +8.00  875 |  VCU
1224  Bryson Lucas              =  +0.59      274  |   +1.67  292 |   -1.08 2815 |   -2.62 1868 |  FGCU
1225  Elijah Mahi               =  +0.59      244  |   +0.88  791 |   -0.30 2051 |   +6.27 1009 |  Santa Clara
1226  Tylis Jordan              =  +0.59      315  |   +1.78  256 |   -1.19 2884 |   +6.71  965 |  Georgia Tech
1227  Elmarko Jackson           =  +0.59      281  |   +1.47  389 |   -0.88 2639 |   +8.59  839 |  Georgetown
1228  Jackson Rasmussen         =  +0.58       76  |   +0.22 1423 |   +0.37 1193 |  +18.39  254 |  Oregon St.
1229  Jalin Holland             =  +0.58      219  |   -0.70 2449 |   +1.28  376 |   +5.49 1074 |  Colorado
1230  Jahki Gupton              =  +0.58      120  |   +2.47   84 |   -1.89 3186 |   -6.81 2259 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Milhan Charles            =  +0.58      124  |   +0.46 1160 |   +0.12 1515 |   +6.12 1025 |  Fla. Atlantic
1232  Jayden Riley              =  +0.58       86  |   +0.13 1524 |   +0.45 1098 |   -2.32 1836 |  SIUE
1233  Nehemiah Pollard          =  +0.58       94  |   +0.60 1026 |   -0.02 1705 |   +3.28 1278 |  Portland St.
1234  Cole Certa                =  +0.58      303  |   +0.18 1468 |   +0.40 1163 |   +3.64 1234 |  Clemson
1235  Chace Holley              =  +0.57      152  |   +0.04 1636 |   +0.54 1010 |   +6.44  987 |  San Diego
1236  Mookie Cook               =  +0.57      162  |   +0.54 1082 |   +0.03 1634 |   +4.08 1193 |  San Jose St.
1237  Diego Garavaglia          =  +0.57       80  |   +0.75  885 |   -0.18 1896 |  +14.01  457 |  Rutgers
1238  Makhan Diouf              =  +0.57      160  |   -0.33 2076 |   +0.90  644 |   -2.24 1826 |  Lindenwood
1239  Malachi Johnson           =  +0.57      230  |   +0.37 1252 |   +0.20 1409 |   -5.35 2121 |  Idaho St.
1240  Zack Davidson             =  +0.57      178  |   +0.11 1556 |   +0.46 1091 |   +3.19 1288 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Vice Zanki                =  +0.56       95  |   +0.29 1344 |   +0.28 1293 |   +1.62 1441 |  La Salle
1242  Milan Momcilovic          =  +0.56      297  |   +0.95  720 |   -0.39 2162 |   +1.87 1418 |  Kentucky
1243  Paulius Narvilas          =  +0.56      248  |   +0.88  790 |   -0.32 2082 |   +2.12 1395 |  VMI
1244  Tai Turnage               =  +0.56      211  |   +0.91  764 |   -0.34 2116 |   -1.99 1798 |  Quinnipiac
1245  Aaron Goldstein           =  +0.56      124  |   +1.08  623 |   -0.52 2298 |   +2.46 1360 |  South Alabama
1246  Jalyn Collingwood         =  +0.56       90  |   +0.22 1417 |   +0.34 1219 |   +8.97  814 |  Mississippi St.
1247  Arturo Dean               =  +0.56      259  |   +0.38 1246 |   +0.18 1426 |   +4.95 1110 |  UCF
1248  Dillon Watt               =  +0.56      246  |   +0.24 1396 |   +0.32 1246 |   -0.33 1619 |  Army West Point
1249  Jarne Elouna Eyenga       =  +0.56      130  |   +1.33  460 |   -0.78 2539 |   +1.73 1433 |  Rice
1250  Felipe Quinones           =  +0.56      290  |   +1.56  345 |   -1.01 2741 |   +3.19 1290 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Evan Stinson              =  +0.56      175  |   -0.58 2332 |   +1.14  469 |   +4.37 1164 |  Stanford
1252  Petar Majstorovic         =  +0.56      235  |   +0.65  980 |   -0.09 1795 |   +2.53 1350 |  Pepperdine
1253  Rylie Marshall            =  +0.55       83  |   -0.11 1813 |   +0.67  854 |   -1.93 1791 |  Central Ark.
1254  Jay Tyler                 =  +0.55      196  |   +0.37 1250 |   +0.18 1429 |   +3.07 1309 |  Louisiana Tech
1255  Eren Banks                =  +0.55      179  |   +0.37 1254 |   +0.18 1428 |   +0.00 1586 |  App State
1256  Chandler Watts            =  +0.55      143  |   +0.27 1358 |   +0.28 1292 |   -2.80 1889 |  Southern Miss.
1257  Mohammad Habhab           =  +0.55      235  |   +0.12 1534 |   +0.43 1119 |   +3.06 1311 |  Eastern Mich.
1258  Jayden Pretty             =  +0.55      111  |   +0.18 1472 |   +0.37 1185 |   +0.77 1517 |  South Carolina St.
1259  Sean Jones                =  +0.55      317  |   -0.17 1881 |   +0.72  800 |   -1.38 1726 |  Toledo
1260  Ethan Croley              =  +0.55      251  |   +1.50  377 |   -0.95 2689 |   -2.73 1880 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Jeremy Elyzee             =  +0.55      267  |   +1.58  341 |   -1.03 2760 |   +3.83 1216 |  UAB
1262  Lance Waddles             =  +0.54      293  |   +1.59  333 |   -1.05 2778 |   -0.24 1611 |  Campbell
1263  Harrison Beauchamp        =  +0.54      100  |   +1.05  643 |   -0.51 2291 |   -5.51 2133 |  Central Ark.
1264  Alonzo Clawson-Smith      =  +0.54      199  |   +0.76  877 |   -0.22 1946 |   -8.11 2368 |  Southeast Mo. St.
1265  Boden Williams            =  +0.54      249  |   +0.70  936 |   -0.16 1873 |   -3.39 1950 |  Oral Roberts
1266  Eric Michaels             =  +0.54      197  |   -0.19 1904 |   +0.73  790 |   +0.22 1568 |  American
1267  Tyler Behrend             =  +0.54      143  |   +0.48 1142 |   +0.06 1585 |   +9.99  742 |  Grand Canyon
1268  Landon Vanderwarker       =  +0.54      114  |   -0.92 2636 |   +1.46  284 |   +1.79 1425 |  Kent St.
1269  Mouhamed Sylla            =  +0.54      159  |   +0.20 1441 |   +0.33 1231 |   +9.80  755 |  West Virginia
1270  Krisnan-Cole Ioane        =  +0.54      137  |   -0.13 1837 |   +0.67  855 |   -7.29 2301 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Christophe Pare           =  +0.53       99  |   -0.83 2556 |   +1.36  334 |   -6.04 2183 |  UIW
1272  Erwann Bussing            =  +0.53      134  |   -0.15 1852 |   +0.68  839 |   +0.29 1563 |  UAlbany
1273  Oliver Kanden             =  +0.53      107  |   +1.39  426 |   -0.86 2625 |   +2.25 1386 |  Pepperdine
1274  Tyler Harris              =  +0.53       84  |   -0.92 2640 |   +1.46  285 |   +5.86 1043 |  UNLV
1275  Mitchell Taylor           =  +0.53      154  |   -0.55 2294 |   +1.08  504 |   +0.26 1565 |  South Carolina St.
1276  Zoom Diallo               =  +0.53      229  |   +0.35 1274 |   +0.18 1442 |   +3.20 1285 |  Kentucky
1277  Martin Giant              =  +0.53      103  |   +0.98  697 |   -0.45 2230 |   -0.67 1653 |  UNC Greensboro
1278  Isaiah Howard             =  +0.52      281  |   -0.12 1824 |   +0.65  880 |   -2.71 1879 |  Grambling
1279  Brady MacAdams            =  +0.52       99  |   -0.34 2094 |   +0.86  679 |   +2.38 1373 |  Marist
1280  Marcus Kell               =  +0.52      232  |   +0.61 1015 |   -0.09 1791 |   +5.52 1068 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Malik Mack                =  +0.52      314  |   +0.35 1278 |   +0.17 1454 |   +3.29 1275 |  Providence
1282  Sayon Keita               =  +0.51      189  |   +0.66  971 |   -0.15 1859 |   +4.53 1147 |  North Carolina
1283  TJ Power                  =  +0.51      367  |   +0.49 1137 |   +0.03 1632 |   +1.88 1413 |  Penn
1284  Jameel Brown              =  +0.51      139  |   -0.90 2621 |   +1.42  302 |   +4.55 1142 |  Delaware
1285  LaDricus Pittman          =  +0.51      237  |   +0.73  898 |   -0.22 1956 |   -0.48 1637 |  Drexel
1286  Chase Martin              =  +0.51      162  |   -0.17 1874 |   +0.68  845 |   -0.66 1652 |  Oral Roberts
1287  Chad Cook                 =  +0.51      114  |   -1.27 2902 |   +1.78  163 |   +3.52 1250 |  Richmond
1288  Gediminas Alisas          =  +0.51      170  |   +1.51  371 |   -1.01 2742 |   +3.29 1276 |  SFA
1289  Kyrone Alexander          =  +0.50      319  |   +0.08 1591 |   +0.43 1126 |   +1.94 1404 |  Boston U.
1290  Isaiah Chappell           =  +0.50      246  |   +0.22 1421 |   +0.28 1282 |   +3.59 1240 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Okku Federiko             =  +0.50      250  |   +0.02 1657 |   +0.48 1065 |   -0.14 1601 |  Northwestern
1292  Jaylen Alexander          =  +0.50      160  |   -1.04 2729 |   +1.54  247 |   -2.49 1853 |  Kansas St.
1293  Sean Cusano               =  +0.50      114  |   +1.09  615 |   -0.59 2366 |   +4.58 1138 |  Chattanooga
1294  Jason Fontenet II         =  +0.50      241  |   +0.37 1257 |   +0.13 1499 |  +12.15  575 |  Rhode Island
1295  Kris Parker               =  +0.50      146  |   -1.14 2810 |   +1.64  211 |   +8.52  844 |  Kennesaw St.
1296  Darius Adams              =  +0.50      175  |   -0.06 1760 |   +0.56  979 |  +12.47  554 |  NC State
1297  Alon Michaeli             =  +0.50      131  |   -0.17 1882 |   +0.67  853 |   +7.85  893 |  Saint Louis
1298  Cam Thrower               =  +0.49      130  |   +0.40 1225 |   +0.09 1546 |   -1.00 1693 |  Elon
1299  Precious Idiaru           =  +0.49      201  |   +0.67  960 |   -0.18 1893 |   +1.51 1452 |  IU Indy
1300  Jon Mekonnen              =  +0.49      193  |   +1.11  599 |   -0.62 2395 |   +4.26 1180 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Ethan Elliott             =  +0.49      116  |   -0.16 1865 |   +0.65  881 |   +4.47 1155 |  Northern Ky.
1302  Gage Lattimore            =  +0.49      119  |   -0.13 1833 |   +0.62  915 |   +3.07 1308 |  James Madison
1303  Makuei Riek               =  +0.49      221  |   -0.57 2315 |   +1.06  522 |   +2.39 1368 |  Evansville
1304  Eric Chatfield Jr         =  +0.48      123  |   +0.71  928 |   -0.22 1957 |   +0.72 1523 |  Bryant
1305  Brandon Garrison          =  +0.48      174  |   +1.33  457 |   -0.85 2618 |   +6.35  994 |  Alabama
1306  Chansey Willis Jr.        =  +0.48      220  |   +0.40 1227 |   +0.08 1560 |   -1.07 1699 |  Kent St.
1307  Mikah Ballew              =  +0.48      214  |   +0.84  816 |   -0.36 2128 |   -0.44 1629 |  CSUN
1308  Cameron Fens              =  +0.48       75  |   +0.24 1399 |   +0.24 1346 |   +9.02  807 |  North Carolina
1309  Kaiden Bailey             =  +0.48      104  |   +0.44 1174 |   +0.03 1626 |  +11.69  610 |  Georgia Tech
1310  Tom Stoiber               =  +0.47       78  |   -0.67 2416 |   +1.14  464 |  +10.66  680 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Spencer Ahrens            =  +0.47      293  |   +1.80  250 |   -1.33 2956 |   +6.20 1020 |  Boise St.
1312  Louie Semona              =  +0.47      104  |   +0.78  862 |   -0.31 2074 |   +2.85 1322 |  Illinois St.
1313  Wei Lin                   =  +0.47      130  |   +0.65  979 |   -0.18 1900 |   +4.63 1134 |  Oregon
1314  Charles Johnston          =  +0.47      237  |   +1.47  388 |   -1.00 2735 |   +4.84 1120 |  Furman
1315  Kai Rogers                =  +0.47      166  |   -0.35 2099 |   +0.81  720 |   +6.48  982 |  Oklahoma
1316  Dominic Pangonis          =  +0.46      111  |   +0.64  992 |   -0.17 1887 |  +11.52  623 |  Wright St.
1317  Davis Fogle               =  +0.46      277  |   +0.27 1364 |   +0.19 1420 |   +4.69 1129 |  Gonzaga
1318  Sam Walters               =  +0.45      185  |   +0.47 1151 |   -0.01 1694 |   -2.78 1887 |  Troy
1319  Augustus Gerhart          =  +0.45      218  |   +0.36 1264 |   +0.09 1545 |   +3.21 1284 |  Penn
1320  Jordan Pyke               =  +0.45      277  |   +0.94  735 |   -0.49 2267 |   +7.94  880 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Cade Bennett              =  +0.45      160  |   +1.16  567 |   -0.71 2483 |   -3.81 1989 |  Northern Ariz.
1322  Kevin Paul Jr.            =  +0.45      137  |   +0.47 1154 |   -0.02 1699 |   +0.95 1499 |  Alabama A&M
1323  Brandon Jennings          =  +0.45      220  |   +1.40  422 |   -0.95 2693 |   +6.85  956 |  VCU
1324  Connor Dubsky             =  +0.45      198  |   +1.43  408 |   -0.98 2719 |   -3.09 1920 |  UNC Asheville
1325  Phat Phat Brooks          =  +0.45      252  |   +1.17  563 |   -0.72 2494 |   -4.49 2055 |  Central Mich.
1326  Tyrin Jones               =  +0.44      323  |   +1.05  642 |   -0.61 2385 |   +0.16 1573 |  UNLV
1327  Boden Kapke               =  +0.44      170  |   +0.82  837 |   -0.37 2142 |  +11.17  641 |  Nebraska
1328  Ryan Hunt                 =  +0.44      109  |   +0.69  947 |   -0.25 1986 |  +10.93  661 |  TCU
1329  Angelo Brizzi             =  +0.44       85  |   +0.36 1267 |   +0.08 1569 |   +9.01  810 |  North Carolina
1330  Isaac Celiscar            =  +0.44      212  |   -0.14 1848 |   +0.58  952 |   +9.56  770 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Luke Skaljac              =  +0.44      182  |   +0.31 1328 |   +0.13 1498 |   +6.36  992 |  Miami (OH)
1332  Triston Wilson            =  +0.44      257  |   +1.01  676 |   -0.57 2346 |   -6.96 2274 |  Presbyterian
1333  Dallas Hobbs              =  +0.43      206  |   +0.16 1486 |   +0.27 1300 |   +0.56 1537 |  Rice
1334  Cale Barclay              =  +0.43      173  |   +0.60 1024 |   -0.17 1886 |   -7.87 2352 |  Southern Utah
1335  LJ Hackman                =  +0.43      189  |   +0.75  886 |   -0.32 2080 |   -1.22 1712 |  Western Ky.
1336  Shane Blakeney            =  +0.42      129  |   +0.43 1195 |   -0.00 1674 |  +11.08  647 |  South Carolina
1337  Thomas Allard             =  +0.42      241  |   +0.90  772 |   -0.47 2251 |  +10.77  670 |  Penn St.
1338  Jayden Harris             =  +0.42      259  |   +0.49 1128 |   -0.08 1769 |   -0.02 1591 |  UMass Lowell
1339  Marcus Adams Jr.          =  +0.41       98  |   -0.82 2552 |   +1.24  405 |   +0.43 1549 |  Hawaii
1340  Owen Bronston, Jr.        =  +0.41      134  |   +0.17 1479 |   +0.25 1344 |   -3.28 1939 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Hudson Scroggins          =  +0.41       73  |   +0.70  938 |   -0.28 2037 |   +2.82 1323 |  Valparaiso
1342  Tijan Saine Jr.           =  +0.41      267  |   +0.93  742 |   -0.52 2303 |   +2.66 1338 |  FIU
1343  Erich Harding             =  +0.41      162  |   -1.11 2790 |   +1.52  254 |   +3.52 1251 |  Marshall
1344  Jamier Jones              =  +0.40      206  |   +0.20 1443 |   +0.20 1402 |  +11.06  651 |  Missouri
1345  Jaeden Roberts            =  +0.40      185  |   +0.30 1329 |   +0.10 1537 |   -2.90 1903 |  Western Caro.
1346  Tre Powell                =  +0.40       96  |   +1.03  665 |   -0.62 2402 |   -8.91 2438 |  Alabama St.
1347  Al Amadou                 =  +0.40       94  |   +1.11  598 |   -0.71 2481 |   -9.74 2516 |  Milwaukee
1348  CJ Jones                  =  +0.40      266  |   -0.53 2278 |   +0.93  615 |   +1.97 1401 |  Pacific
1349  HARRY.BEAUCHAMP           =  +0.40       74  |   -0.01 1697 |   +0.41 1149 |   -3.72 1983 |  Central Ark.
1350  Tristan Vukotic           =  +0.40       87  |   +0.45 1170 |   -0.06 1739 |   +3.09 1306 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Mathieu Grujicic          =  +0.39      253  |   +0.22 1414 |   +0.17 1449 |   -1.94 1792 |  Radford
1352  Kevon Vanderhorst         =  +0.39      356  |   -0.98 2684 |   +1.37  331 |   +0.02 1583 |  Iona
1353  Luke Jack                 =  +0.39      125  |   -0.67 2417 |   +1.06  518 |   -5.72 2161 |  Lipscomb
1354  Greg Jones                =  +0.39      235  |   +0.60 1025 |   -0.21 1936 |   -1.45 1730 |  American
1355  Jean Lafleur              =  +0.39       91  |   -0.14 1847 |   +0.53 1013 |  -13.22 2759 |  ULM
1356  Hudson Mayes              =  +0.39      214  |   +1.11  601 |   -0.72 2489 |   +8.78  827 |  New Mexico
1357  Pace Prosser              =  +0.39      375  |   +1.30  489 |   -0.91 2652 |   +3.24 1279 |  Siena
1358  Marin Petkov              =  +0.39      101  |   -0.34 2090 |   +0.73  791 |   +3.56 1246 |  Ohio
1359  Roi Behar                 =  +0.39      238  |   -0.09 1788 |   +0.48 1069 |   -1.85 1788 |  Bryant
1360  Izaiah Pasha              =  +0.39      178  |   -0.12 1821 |   +0.51 1036 |   +5.61 1063 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Victor Okojie             =  +0.38      311  |   +0.33 1299 |   +0.05 1608 |   +0.12 1575 |  UMass Lowell
1362  Christian King            =  +0.38      172  |   +0.95  722 |   -0.57 2347 |   -0.36 1623 |  Montana St.
1363  Todd Jones Jr.            =  +0.38       74  |   +0.37 1253 |   +0.01 1656 |   -1.54 1744 |  Louisiana
1364  Elijah Brooks             =  +0.37      177  |   +0.26 1375 |   +0.11 1519 |   -1.73 1777 |  FGCU
1365  Trap Johnson              =  +0.37      265  |   -0.25 1984 |   +0.63  905 |   +1.32 1471 |  VMI
1366  Braden Frager             =  +0.37      260  |   +0.94  734 |   -0.57 2341 |  +11.76  604 |  Nebraska
1367  Bradley Floyd             =  +0.37      140  |   -1.04 2738 |   +1.42  301 |   -4.69 2071 |  Austin Peay
1368  Damarion Winston          =  +0.37      108  |   -1.15 2817 |   +1.52  255 |   -2.99 1909 |  A&M-Corpus Christi
1369  Luke Rasmussen            =  +0.37      229  |   -0.23 1955 |   +0.60  932 |   +3.68 1231 |  Marshall
1370  Aaron Ekwere              =  +0.37      248  |   -0.19 1897 |   +0.55  994 |   -2.69 1876 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Landon Clark              =  +0.36      245  |   +0.47 1146 |   -0.11 1814 |   +0.63 1533 |  Princeton
1372  Federico Grani            =  +0.36       96  |   -0.02 1710 |   +0.39 1169 |  +11.07  648 |  New Mexico
1373  Maruan Cicic              =  +0.36      104  |   +1.06  636 |   -0.69 2463 |   -3.47 1955 |  Green Bay
1374  Sebastian Mack            =  +0.36      280  |   +0.42 1207 |   -0.06 1742 |   +0.73 1522 |  UNLV
1375  Benny Gealer              =  +0.36      211  |   +0.28 1351 |   +0.08 1565 |   +5.07 1103 |  UIC
1376  Kam Burton                =  +0.36      221  |   +1.72  275 |   -1.36 2981 |   -0.35 1621 |  La Salle
1377  Jaxson Ford               =  +0.36      146  |   -0.29 2024 |   +0.65  874 |   -5.63 2150 |  East Texas A&M
1378  Bryce Quinet              =  +0.36      291  |   +0.65  984 |   -0.29 2042 |   +0.34 1560 |  Evansville
1379  Elias Obenyah             =  +0.35      123  |   -0.03 1719 |   +0.39 1170 |   +3.92 1208 |  Stanford
1380  Tajuan Simpkins           =  +0.35      202  |   +1.54  354 |   -1.19 2880 |   +7.58  908 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Josiah Moore              =  +0.35      243  |   +0.11 1553 |   +0.24 1352 |   +1.27 1472 |  Tulane
1382  Anton Strelnikov          =  +0.35      135  |   +0.20 1453 |   +0.15 1485 |   +1.77 1430 |  Dartmouth
1383  Manie Joses               =  +0.35       94  |   -0.59 2352 |   +0.94  614 |   +1.69 1437 |  Hawaii
1384  Alier Maluk               =  +0.34      130  |   +0.62 1003 |   -0.28 2031 |   +4.54 1144 |  McNeese
1385  Jason Clarke Jr.          =  +0.34      133  |   +0.41 1216 |   -0.06 1757 |   +1.35 1469 |  IU Indy
1386  Kerem Konan               =  +0.34      242  |   +0.17 1475 |   +0.17 1455 |   +4.31 1171 |  Duquesne
1387  Trey Williams Jr          =  +0.34      131  |   +0.05 1622 |   +0.29 1273 |   +0.93 1501 |  Missouri St.
1388  Jacob Beccles             =  +0.34      189  |   +0.22 1425 |   +0.12 1506 |   +3.65 1233 |  Cornell
1389  JT Pettigrew              =  +0.34      229  |   +0.44 1182 |   -0.10 1804 |   +1.92 1407 |  Valparaiso
1390  Nedas Raupelis            =  +0.34      165  |   +0.59 1038 |   -0.26 2000 |  +10.10  733 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Jacob McFarland           =  +0.34       79  |   +0.59 1037 |   -0.26 2002 |   +3.84 1215 |  Pacific
1392  Jaiden Martin             =  +0.34      157  |   +0.81  847 |   -0.47 2248 |   +2.61 1344 |  Eastern Mich.
1393  Assane Diop               =  +0.33      239  |   +1.10  607 |   -0.77 2533 |   +3.06 1310 |  Kansas City
1394  Josh Pascarelli           =  +0.33      299  |   +0.28 1348 |   +0.05 1612 |   -0.23 1610 |  Colorado St.
1395  Michael Belle             =  +0.33      144  |   +0.33 1301 |   -0.01 1685 |   +6.90  951 |  VCU
1396  John Bol                  =  +0.33      209  |   -0.10 1798 |   +0.42 1132 |   +6.27 1008 |  UCF
1397  Deke Thompson             =  +0.32      212  |   +0.10 1566 |   +0.22 1377 |   -5.46 2129 |  Omaha
1398  Ethan Simmon              =  +0.32      147  |   -1.18 2843 |   +1.50  261 |   +6.30 1001 |  Stony Brook
1399  Dominykas Pleta           =  +0.32      160  |   -0.19 1901 |   +0.51 1034 |  +11.23  636 |  Iowa St.
1400  Tiefing Diawara           =  +0.32       91  |   +1.16  572 |   -0.84 2604 |  +10.08  734 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Malik Shackleford         =  +0.32       83  |   +0.74  892 |   -0.42 2197 |  -12.87 2739 |  Coppin St.
1402  Bailey Nunn               =  +0.31      167  |   +0.34 1290 |   -0.03 1709 |   +3.75 1223 |  Cal St. Fullerton
1403  Avery Thomas II           =  +0.31      191  |   -0.29 2020 |   +0.60  928 |   +5.67 1060 |  Kennesaw St.
1404  Issac Williamson          =  +0.31      188  |   -1.16 2830 |   +1.47  277 |   -0.21 1606 |  UNLV
1405  Tristan Hankins           =  +0.31      251  |   +0.52 1102 |   -0.22 1945 |   +0.97 1494 |  UT Arlington
1406  Chase Walker              =  +0.30      148  |   +1.80  246 |   -1.50 3058 |   +0.81 1511 |  Illinois St.
1407  Keoni Sacco               =  +0.30       69  |   +1.01  672 |   -0.71 2479 |   +7.66  904 |  Saint Joseph's
1408  Noah Mendy                =  +0.30      202  |   +0.59 1041 |   -0.29 2044 |   +3.46 1258 |  FIU
1409  Timoty van der Knaap      =  +0.30      153  |   -1.21 2863 |   +1.51  259 |   -2.47 1850 |  Bradley
1410  Elijah Duval              =  +0.30      168  |   +0.57 1058 |   -0.28 2029 |   +3.69 1229 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Devon Pryor               =  +0.30      196  |   +0.14 1508 |   +0.16 1476 |   -1.21 1711 |  UTRGV
1412  Terron Garrett            =  +0.30      197  |   +0.74  891 |   -0.44 2218 |   +2.13 1394 |  Valparaiso
1413  Mike Williams III         =  +0.29       83  |   -0.67 2422 |   +0.96  599 |   +3.89 1212 |  Tulsa
1414  Ognjen Stankovic          =  +0.29      263  |   -0.34 2095 |   +0.63  894 |   -4.43 2048 |  Manhattan
1415  Kyle Waltz                =  +0.29      145  |   +1.07  627 |   -0.78 2546 |   +6.67  968 |  Miami (OH)
1416  Armon Almuttar            =  +0.29       84  |   -0.12 1827 |   +0.41 1144 |   -4.73 2073 |  Northwestern St.
1417  Tyran Mason               =  +0.29      226  |   -0.28 2007 |   +0.56  976 |   +0.38 1554 |  ETSU
1418  Johnny Kinziger           =  +0.29      282  |   +0.62 1005 |   -0.34 2100 |   -0.27 1614 |  Illinois St.
1419  Bowyn Beatty              =  +0.29      104  |   +0.53 1090 |   -0.24 1983 |   -0.77 1662 |  La Salle
1420  Nehemiah Lawrence         =  +0.28      103  |   -0.62 2367 |   +0.89  647 |   -8.52 2395 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Dwayne Pierce             =  +0.28      258  |   +0.18 1467 |   +0.10 1543 |   -4.63 2069 |  Grambling
1422  Japhet Moupadele          =  +0.28      162  |   -0.28 2010 |   +0.55  989 |   -2.26 1827 |  Youngstown St.
1423  Aidan McDowell            =  +0.28      221  |   -0.05 1740 |   +0.32 1242 |   -5.62 2147 |  Sam Houston
1424  Dhani Miller              =  +0.27      190  |   -0.62 2369 |   +0.89  649 |   -1.23 1713 |  Kent St.
1425  Isaiah Sutherland         =  +0.27      154  |   +0.31 1320 |   -0.04 1721 |   -4.27 2032 |  Green Bay
1426  Isaiah Malone             =  +0.27      160  |   +0.75  881 |   -0.48 2254 |   +3.10 1305 |  UCF
1427  Tanner Hayhurst           =  +0.27      193  |   -0.72 2473 |   +0.99  568 |   +3.73 1225 |  Western Mich.
1428  Alexander Leeth           =  +0.27      122  |   -0.44 2185 |   +0.71  809 |   -0.25 1612 |  Rice
1429  Chris Morgan              =  +0.27      145  |   +0.30 1331 |   -0.03 1713 |   +2.73 1333 |  Purdue Fort Wayne
1430  Ethan Lin                 =  +0.27      197  |   +0.95  721 |   -0.68 2453 |   +2.26 1384 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Jabez Jenkins             =  +0.27      180  |   -0.31 2054 |   +0.58  951 |   +1.35 1470 |  Belmont
1432  Jerry Easter II           =  +0.27       72  |   +0.27 1366 |   -0.00 1669 |   -0.43 1628 |  Oregon
1433  Sheek Pearson             =  +0.27      102  |   +0.28 1350 |   -0.01 1688 |   +9.47  778 |  Saint Louis
1434  Cian Medley               =  +0.27      314  |   -0.24 1966 |   +0.51 1035 |   +2.80 1328 |  East Carolina
1435  Victory Onuetu            =  +0.27       95  |   -1.30 2929 |   +1.57  238 |   +6.08 1028 |  Wisconsin
1436  Kareem Stagg              =  +0.26      178  |   +1.32  468 |   -1.06 2787 |   +5.88 1041 |  Georgia
1437  Oskar Giltay              =  +0.26      123  |   -0.41 2152 |   +0.67  848 |   +6.49  981 |  UConn
1438  Ryan Mela                 =  +0.26      182  |   -0.20 1913 |   +0.46 1083 |   -0.03 1593 |  Providence
1439  Jayden Harrington         =  +0.26       94  |   -0.78 2529 |   +1.04  533 |   -0.05 1594 |  Colgate
1440  Jaylen Thompson           =  +0.26      178  |   -0.68 2432 |   +0.94  612 |   +1.58 1444 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Jaylen Fenner             =  +0.26      287  |   -0.19 1908 |   +0.45 1097 |   +2.96 1317 |  Louisiana Tech
1442  Jack Graham               =  +0.26      273  |   -0.40 2149 |   +0.66  862 |   -1.61 1756 |  Marist
1443  Vasileious Pourlidas      =  +0.26      116  |   +0.47 1157 |   -0.21 1931 |   +6.62  973 |  N.C. A&T
1444  Jackson Holcombe          =  +0.26      217  |   -0.76 2513 |   +1.02  551 |   +2.38 1371 |  Utah
1445  Ty-Laur Johnson           =  +0.26      208  |   -0.28 2012 |   +0.54 1009 |   -4.23 2028 |  Tennessee St.
1446  Kaseem Watson             =  +0.25      291  |   -0.23 1957 |   +0.48 1063 |   +3.16 1294 |  East Carolina
1447  Jalen Langsy              =  +0.25      307  |   +0.53 1092 |   -0.28 2032 |   +1.59 1443 |  South Alabama
1448  Edward Onyia              =  +0.25      168  |   -0.21 1930 |   +0.46 1085 |   -1.18 1706 |  Marist
1449  Deke Cooper Jr            =  +0.25      146  |   +0.29 1334 |   -0.05 1731 |   +2.48 1357 |  Army West Point
1450  Cameron Lomax             =  +0.25       94  |   +1.06  633 |   -0.81 2588 |   +8.72  829 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Billy White III           =  +0.25      184  |   +1.31  479 |   -1.06 2793 |   +6.73  964 |  SMU
1452  Nes Emeneke               =  +0.24      122  |   -0.63 2381 |   +0.87  673 |   +1.78 1426 |  UC Irvine
1453  Christopher Parker        =  +0.24      132  |   -1.18 2842 |   +1.43  297 |   -3.34 1943 |  South Carolina St.
1454  Noah Meeusen              =  +0.24      207  |   +0.47 1153 |   -0.23 1962 |   +8.09  871 |  DePaul
1455  Donovan Williams Jr.      =  +0.24       92  |   +1.02  669 |   -0.78 2544 |   +9.14  799 |  Georgia
1456  Michael Madueme           =  +0.24      161  |   -1.12 2793 |   +1.35  337 |   +6.27 1011 |  Columbia
1457  Jaden Steppe              =  +0.23      172  |   +0.72  910 |   -0.49 2269 |   -0.90 1681 |  Montana St.
1458  Elijah Flowers            =  +0.23       80  |   -0.19 1898 |   +0.42 1134 |   -5.56 2138 |  Holy Cross
1459  Will Feagles              =  +0.23      119  |   +0.71  923 |   -0.47 2250 |   +1.70 1436 |  William & Mary
1460  Tristen Guillouette       =  +0.23       81  |   +0.49 1129 |   -0.26 2006 |   -0.45 1632 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Angelo Ciaravino          =  +0.23      277  |   +0.24 1402 |   -0.01 1684 |   -0.16 1603 |  Northwestern
1462  Jamarion Batemon          =  +0.23      210  |   -0.06 1759 |   +0.29 1271 |  +12.20  571 |  Iowa St.
1463  Mateen Rafiq              =  +0.23      202  |   +0.31 1325 |   -0.08 1771 |   +1.88 1417 |  Cornell
1464  Rykan Woo                 =  +0.23       75  |   +0.02 1649 |   +0.21 1394 |   +1.56 1446 |  Brown
1465  Kai Simpson               =  +0.23      221  |   -0.12 1816 |   +0.35 1212 |   -6.58 2234 |  Northwestern St.
1466  Akir Souare               =  +0.23      124  |   -0.25 1983 |   +0.48 1067 |  +12.60  544 |  Pittsburgh
1467  Cole Cloer                =  +0.23      202  |   -0.08 1776 |   +0.30 1262 |   +3.09 1307 |  Alabama
1468  Charlie Dimmock           =  +0.23       92  |   +0.14 1510 |   +0.09 1555 |   -4.71 2072 |  Denver
1469  Tony Williams             =  +0.23      233  |   -0.11 1810 |   +0.34 1224 |   +3.95 1206 |  Fairfield
1470  JRob Croy                 =  +0.23      158  |   +1.16  569 |   -0.94 2682 |  +13.02  509 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Ty'Reek Coleman           =  +0.23      131  |   +0.68  954 |   -0.46 2234 |  +12.87  523 |  Iowa
1472  Makhi Leach               =  +0.22      262  |   +1.14  579 |   -0.92 2670 |   +3.23 1281 |  Bowling Green
1473  Kylan Howze               =  +0.22      192  |   -0.11 1809 |   +0.33 1234 |   +5.71 1058 |  Old Dominion
1474  Saliou Niang              =  +0.22      256  |   +0.40 1221 |   -0.18 1899 |  +13.86  465 |  LSU
1475  B.B. Knight               =  +0.22       83  |   -0.26 1995 |   +0.48 1064 |   -1.51 1743 |  UTRGV
1476  Cooper Noard              =  +0.21      263  |   +1.32  470 |   -1.10 2828 |   -1.12 1704 |  Samford
1477  Parker Friedrichsen       =  +0.21      122  |   -0.01 1694 |   +0.22 1369 |   +3.18 1291 |  Washington
1478  Del Jones                 =  +0.21       98  |   -0.86 2593 |   +1.08  507 |   +9.02  809 |  Seton Hall
1479  Andrew Osasuyi            =  +0.21       92  |   -0.34 2098 |   +0.56  985 |   +6.17 1022 |  Georgia
1480  Will James, Jr.           =  +0.21      196  |   -0.55 2302 |   +0.77  762 |   -1.84 1785 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Austin Williford          =  +0.21      192  |   -0.65 2399 |   +0.86  681 |   +5.64 1062 |  Saint Joseph's
1482  Devyn Martin              =  +0.21       92  |   -0.22 1945 |   +0.43 1116 |   -1.38 1725 |  Lipscomb
1483  Isaac Davis               =  +0.21      208  |   +0.35 1283 |   -0.14 1846 |   +1.93 1406 |  Utah Valley
1484  Uriah Tenette             =  +0.21      232  |   -0.06 1756 |   +0.27 1311 |   +6.97  948 |  New Mexico
1485  Alex Atkinson             =  +0.20      129  |   -1.34 2953 |   +1.55  245 |   +5.06 1104 |  Towson
1486  Tyler King                =  +0.20      101  |   -0.64 2392 |   +0.85  694 |   +0.85 1506 |  SIUE
1487  Carlos Medlock Jr.        =  +0.20      110  |   +0.66  968 |   -0.46 2238 |   +9.57  768 |  Michigan St.
1488  Kajus Kublickas           =  +0.20      229  |   -0.45 2204 |   +0.65  873 |   -2.07 1810 |  South Dakota
1489  Jackson Kiss              =  +0.20      176  |   -0.41 2155 |   +0.61  924 |   +0.48 1542 |  UNLV
1490  Kendrick De Luna          =  +0.20      118  |   +0.37 1259 |   -0.17 1883 |   +2.45 1361 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Aidan Hadaway             =  +0.20      132  |   -0.60 2354 |   +0.80  740 |   -5.71 2159 |  Green Bay
1492  Josh Hayes                =  +0.19      149  |   -0.90 2620 |   +1.10  493 |   -1.92 1790 |  Tarleton St.
1493  Jalen Lyn                 =  +0.19      176  |   +0.53 1099 |   -0.33 2095 |   -3.67 1975 |  Little Rock
1494  Segun Ezekiel Obe         =  +0.19       72  |   +0.33 1305 |   -0.14 1849 |  -12.61 2718 |  Rider
1495  Jordan Clayton            =  +0.19      260  |   -0.05 1745 |   +0.24 1349 |   -0.61 1649 |  Massachusetts
1496  Ryan Lafferty             =  +0.19      124  |   +0.01 1664 |   +0.18 1436 |   -3.86 1994 |  Idaho
1497  Malchiah Marable          =  +0.19      101  |   -0.73 2487 |   +0.92  625 |   -6.36 2208 |  Central Ark.
1498  Zach Kinziger             =  +0.19      108  |   +0.39 1231 |   -0.20 1929 |   +4.90 1116 |  Wisconsin
1499  Jackson Hicke             =  +0.19      333  |   -0.28 2009 |   +0.47 1080 |   +0.01 1584 |  Princeton
1500  Ty Pence                  =  +0.19      184  |   -0.44 2187 |   +0.63  899 |   +6.29 1004 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Ethan Kizer               =  +0.19       99  |   +0.16 1483 |   +0.02 1636 |   +1.52 1449 |  South Dakota
1502  Madden Collins            =  +0.18      300  |   +1.33  463 |   -1.15 2853 |   -1.63 1758 |  American
1503  Shey Eberwein             =  +0.18      155  |   +0.27 1363 |   -0.09 1787 |   -0.89 1679 |  UTSA
1504  Cal Liston                =  +0.18      106  |   +0.27 1370 |   -0.08 1778 |   +1.68 1439 |  VMI
1505  Reese Miller              =  +0.18      245  |   -0.57 2316 |   +0.75  770 |   +5.54 1066 |  UTEP
1506  Hamad Mousa               =  +0.18      229  |   +0.71  922 |   -0.53 2307 |   -8.29 2376 |  Cal Poly
1507  Jaden Johnson             =  +0.18      211  |   +1.41  416 |   -1.23 2915 |   -0.52 1642 |  La Salle
1508  Nigel James Jr.           =  +0.18      247  |   -1.64 3091 |   +1.81  147 |  +10.54  691 |  Marquette
1509  James Brown               =  +0.17      259  |   +0.00 1682 |   +0.17 1447 |   +1.22 1475 |  Howard
1510  Dennis Parker, Jr.        =  +0.17      123  |   +0.91  759 |   -0.74 2506 |   +7.88  886 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Mari Jordan               =  +0.17      186  |   +0.47 1150 |   -0.30 2054 |   -9.10 2455 |  Bethune-Cookman
1512  Kai Shinholster           =  +0.17       86  |   -0.47 2237 |   +0.64  883 |   +6.52  978 |  Minnesota
1513  Jordan Marsh              =  +0.17      149  |   +0.37 1251 |   -0.20 1920 |   -0.10 1598 |  Temple
1514  Deuce Jones               =  +0.17      241  |   +0.54 1083 |   -0.37 2141 |   +3.19 1287 |  UAB
1515  Rahmir Barno              =  +0.17      170  |   +1.08  622 |   -0.91 2656 |   -2.00 1800 |  UC San Diego
1516  Cauã Pacheco              =  +0.17      210  |   -0.32 2059 |   +0.49 1059 |   -2.78 1886 |  Troy
1517  Lucas Toukam              =  +0.17      241  |   +0.22 1418 |   -0.05 1734 |   -6.72 2249 |  Northern Ariz.
1518  Ivan Juric                =  +0.17      251  |   +0.15 1494 |   +0.01 1651 |   +8.91  818 |  Penn St.
1519  Alex Couto                =  +0.17       72  |   -0.17 1873 |   +0.33 1229 |   -0.51 1638 |  Oral Roberts
1520  Antione West              =  +0.17      243  |   +0.35 1277 |   -0.19 1901 |   +3.13 1301 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  TJ Burch                  =  +0.16      167  |   -0.27 2002 |   +0.43 1113 |   +1.46 1459 |  Utah
1522  Junjie Wang               =  +0.16      229  |   -1.06 2754 |   +1.23  411 |   -0.29 1617 |  Massachusetts
1523  Jayden Fort               =  +0.16       80  |   +1.53  358 |   -1.37 2983 |   +2.67 1337 |  Charlotte
1524  Kany Musungay Tchanda     =  +0.16      125  |   +0.70  934 |   -0.54 2312 |   -3.05 1914 |  Longwood
1525  Scottie Hubbard           =  +0.16       72  |   -0.09 1790 |   +0.25 1335 |   +6.65  970 |  Old Dominion
1526  Paul Jones III            =  +0.16      194  |   -0.20 1911 |   +0.35 1205 |   +3.13 1298 |  James Madison
1527  Matija Samar              =  +0.16      139  |   +0.49 1133 |   -0.33 2096 |   +2.91 1319 |  Kansas City
1528  Yaroslav Nikonov          =  +0.16      315  |   +0.55 1081 |   -0.39 2166 |   -1.95 1793 |  Portland St.
1529  Esyah Pippa-White         =  +0.15       74  |   +0.24 1397 |   -0.08 1781 |   +5.65 1061 |  Houston Christian
1530  Mantas Kocanas            =  +0.15      102  |   +0.29 1335 |   -0.14 1850 |   +5.04 1105 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  KiJan Robinson            =  +0.15      105  |   -0.33 2079 |   +0.49 1060 |   +1.50 1454 |  Binghamton
1532  Karter Knox               =  +0.15      263  |   +0.41 1220 |   -0.25 1994 |   +2.51 1354 |  Louisville
1533  Kanye Clary               =  +0.15       89  |   +0.13 1530 |   +0.03 1633 |   +3.49 1254 |  Oklahoma St.
1534  Josh Smith                =  +0.15      206  |   +0.59 1047 |   -0.43 2210 |   -5.70 2154 |  Southern Ind.
1535  Ryan Blount               =  +0.15      194  |   +0.16 1487 |   -0.01 1691 |   -0.28 1616 |  Tulane
1536  Nic Codie                 =  +0.15      111  |   -1.30 2927 |   +1.45  287 |   +5.39 1082 |  SMU
1537  Cameron Holmes            =  +0.15      157  |   +0.40 1229 |   -0.25 1993 |   +9.47  779 |  Arizona
1538  Tolu Samuels              =  +0.14       70  |   +0.07 1601 |   +0.08 1573 |   +6.87  955 |  NIU
1539  Courtland Muldrew         =  +0.14      114  |   -0.22 1941 |   +0.36 1198 |  +10.13  731 |  Georgia Tech
1540  Anthony Robinson          =  +0.14      190  |   +1.11  597 |   -0.97 2713 |   +2.06 1398 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Jabri Fitzpatrick         =  +0.14      219  |   +0.62 1010 |   -0.48 2257 |   +1.45 1463 |  Eastern Mich.
1542  Myles Blackley            =  +0.14      204  |   -1.09 2778 |   +1.23  409 |   -0.14 1602 |  New Hampshire
1543  Chance Trujillo           =  +0.14      255  |   -0.74 2491 |   +0.87  669 |   +0.78 1516 |  Hawaii
1544  James Morrow              =  +0.13      144  |   +0.09 1581 |   +0.04 1613 |   -8.84 2431 |  Jacksonville
1545  Ali Diouf                 =  +0.13      103  |   +1.04  651 |   -0.91 2666 |   -3.82 1991 |  Quinnipiac
1546  David Torresani           =  +0.13       97  |   -1.60 3077 |   +1.72  183 |   +9.07  804 |  San Diego St.
1547  Jefferson McLamb          =  +0.12      194  |   -0.04 1735 |   +0.17 1459 |   -2.48 1851 |  Charleston So.
1548  Jaheem Webber             =  +0.12      170  |   -0.20 1919 |   +0.33 1237 |   +3.18 1293 |  Southern Ill.
1549  Lincoln Goodwin           =  +0.12      223  |   +1.60  328 |   -1.48 3051 |   +3.47 1257 |  Kansas City
1550  Andy Sigiscar             =  +0.12      156  |   -0.21 1928 |   +0.33 1235 |   +3.32 1273 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Jackson Cooper            =  +0.12      228  |   -0.34 2091 |   +0.46 1088 |   +0.00 1587 |  Indiana St.
1552  Tyler Nelson              =  +0.12      235  |   +1.66  298 |   -1.54 3073 |   +5.84 1046 |  UNCW
1553  Samuel Dada               =  +0.12      131  |   +0.90  767 |   -0.79 2554 |   -2.52 1856 |  Western Caro.
1554  Antoine Lorick III        =  +0.12      193  |   -0.19 1900 |   +0.30 1261 |   -5.02 2095 |  Buffalo
1555  Malick Diallo             =  +0.12      114  |   -0.61 2361 |   +0.72  796 |   +0.80 1512 |  Loyola Chicago
1556  Abdullah Ahmed            =  +0.12      155  |   -1.48 3018 |   +1.59  230 |   -0.78 1669 |  Massachusetts
1557  Arrinten Page             =  +0.11      170  |   -0.47 2232 |   +0.58  958 |   +1.92 1408 |  Providence
1558  Blake Nettles             =  +0.11      106  |   +0.23 1404 |   -0.12 1824 |  -10.55 2571 |  Jackson St.
1559  Billy Smith               =  +0.11      240  |   +1.12  594 |   -1.01 2738 |   +1.50 1453 |  IU Indy
1560  Nolan Winter              =  +0.11      222  |   +0.18 1464 |   -0.07 1764 |   +4.10 1191 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Katrelle Harmon           =  +0.11      204  |   +0.16 1492 |   -0.04 1730 |   +4.01 1198 |  Creighton
1562  Filip Malesevic           =  +0.11       78  |   +0.59 1045 |   -0.48 2253 |  +12.86  525 |  Arizona St.
1563  Daemon Ely                =  +0.11       92  |   -0.13 1831 |   +0.23 1358 |   -0.27 1615 |  North Dakota
1564  Roddy Gayle Jr.           =  +0.10      223  |   +0.02 1656 |   +0.08 1559 |   +2.50 1355 |  Michigan
1565  Marcus McDonald           =  +0.10      138  |   -0.10 1799 |   +0.20 1401 |   -9.89 2536 |  LSU New Orleans
1566  Tylon Chatman             =  +0.10      205  |   -0.62 2377 |   +0.73  792 |   -3.68 1976 |  UNC Asheville
1567  Musa Sagnia               =  +0.10      100  |   -0.24 1961 |   +0.34 1220 |   +6.03 1031 |  Virginia Tech
1568  Jed Miller                =  +0.10      203  |   +0.28 1353 |   -0.17 1889 |   -1.62 1757 |  Montana St.
1569  Khani Rooths              =  +0.10      213  |   -0.69 2437 |   +0.79  745 |   +6.59  975 |  Oklahoma
1570  Damarion Bonds            =  +0.10      146  |   -0.07 1763 |   +0.17 1452 |  -11.54 2645 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Julius Price              =  +0.10      356  |   +0.41 1212 |   -0.31 2064 |   +5.25 1093 |  Stanford
1572  Didier Maleng             =  +0.10       78  |   -0.25 1978 |   +0.35 1211 |   -5.13 2105 |  Southern Ind.
1573  Jaiden Glover-Toscano     =  +0.10      213  |   -0.46 2216 |   +0.56  983 |   +6.20 1018 |  Saint Joseph's
1574  Diego Trejo-Delgado       =  +0.10      108  |   +0.13 1522 |   -0.03 1714 |   -5.61 2144 |  Idaho
1575  Bradyn Hubbard            =  +0.10      174  |   +1.20  542 |   -1.10 2824 |   -4.17 2021 |  Little Rock
1576  Fallou Diagne             =  +0.10       84  |   +0.53 1093 |   -0.43 2203 |   -2.81 1891 |  Southern Miss.
1577  Dylan Benner              =  +0.10      155  |   -0.32 2067 |   +0.42 1135 |   -2.28 1831 |  Army West Point
1578  Gavin Headings            =  +0.09      115  |   +0.33 1310 |   -0.23 1972 |   -4.83 2080 |  Cleveland St.
1579  Ja'Corey Lipkins          =  +0.09      200  |   +0.05 1614 |   +0.04 1621 |   -4.30 2036 |  UNC Asheville
1580  Justin Houser             =  +0.09      172  |   -0.16 1870 |   +0.25 1327 |   -3.63 1969 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Josh Harris               =  +0.09      240  |   +0.69  942 |   -0.60 2379 |   +3.29 1277 |  Fla. Atlantic
1582  Tim Franks                =  +0.09      235  |   -0.06 1761 |   +0.15 1481 |   +0.79 1513 |  St. Thomas (MN)
1583  Jake Davis                =  +0.09      120  |   -1.09 2780 |   +1.18  435 |   -6.01 2179 |  Cal Poly
1584  Eric Parnell              =  +0.09      122  |   +0.57 1063 |   -0.48 2266 |   +3.39 1266 |  Georgia St.
1585  Hunter Carter             =  +0.08       90  |   -0.12 1817 |   +0.20 1399 |   -4.85 2083 |  Nicholls
1586  MJ Williams               =  +0.08      267  |   +1.13  585 |   -1.05 2779 |   -0.87 1677 |  Longwood
1587  Wyatt DeGraaf             =  +0.08      106  |   +0.14 1506 |   -0.06 1755 |   -0.45 1630 |  Brown
1588  Shawn Simmons II          =  +0.08       83  |   +0.11 1559 |   -0.03 1708 |   +4.91 1114 |  Houston Christian
1589  Ethan Sabec               =  +0.08       85  |   -0.39 2135 |   +0.47 1077 |   +0.92 1502 |  Princeton
1590  Jerimiyah Smith           =  +0.08       92  |   +0.04 1630 |   +0.04 1623 |   +0.96 1496 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Isaiah Miranda            =  +0.08       83  |   -0.22 1942 |   +0.30 1267 |  -10.96 2601 |  Grambling
1592  Dalton Scantlebury        =  +0.08      129  |   +0.12 1538 |   -0.04 1727 |   +0.90 1503 |  Penn
1593  Kent Jackson              =  +0.08      265  |   -0.50 2258 |   +0.58  957 |   -6.48 2223 |  North Florida
1594  Jack Payne                =  +0.08      272  |   +0.02 1652 |   +0.05 1601 |   -4.46 2052 |  Long Beach St.
1595  Isaiah Walter             =  +0.08      250  |   +0.52 1106 |   -0.44 2220 |   -1.65 1762 |  UMass Lowell
1596  Dean Shepherd             =  +0.08      126  |   +0.20 1447 |   -0.12 1833 |   +0.00 1588 |  Delaware St.
1597  Ryan Burbach              =  +0.07      132  |   -0.61 2364 |   +0.69  835 |   -0.83 1674 |  Cornell
1598  Quintero Barnett          =  +0.07      284  |   -0.46 2218 |   +0.53 1014 |   -1.48 1737 |  Middle Tenn.
1599  Nikola Janicic            =  +0.07      130  |   -0.38 2129 |   +0.45 1099 |   +1.51 1450 |  UT Martin
1600  Derrick Green             =  +0.07      149  |   -1.04 2736 |   +1.11  484 |   -5.39 2125 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Carlos Varela             =  +0.07      207  |   -0.67 2409 |   +0.73  788 |   -6.94 2271 |  UMBC
1602  Dallis Dillard            =  +0.07      146  |   +0.25 1387 |   -0.18 1895 |   -2.70 1878 |  Temple
1603  Latief Lorenzano-White    =  +0.07      236  |   -0.04 1725 |   +0.10 1532 |   -1.98 1797 |  Drexel
1604  Cameron Grant             =  +0.07      252  |   +0.98  698 |   -0.91 2658 |   -3.96 2001 |  UNC Greensboro
1605  Tom House                 =  +0.06      266  |   +0.71  924 |   -0.64 2413 |   +4.64 1133 |  Furman
1606  Douglas Langford          =  +0.06      165  |   +0.05 1615 |   +0.01 1653 |   +4.56 1139 |  Columbia
1607  Jake DiMichele            =  +0.06      137  |   +0.58 1049 |   -0.52 2302 |   +2.65 1339 |  Duquesne
1608  Chaze Harris              =  +0.06      194  |   +0.90  773 |   -0.84 2603 |   +4.17 1186 |  Charlotte
1609  Liam McChesney            =  +0.06      184  |   +0.42 1203 |   -0.36 2131 |   -4.99 2091 |  Manhattan
1610  Elhadji Diallo            =  +0.06      128  |   -1.48 3020 |   +1.53  248 |   -0.17 1604 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Kalen Garry               =  +0.05       73  |   -0.69 2446 |   +0.75  776 |   +1.09 1486 |  South Dakota St.
1612  Elijah Hulsewe            =  +0.05       76  |   +0.31 1321 |   -0.26 2001 |   +7.84  894 |  UCF
1613  CJ Happy                  =  +0.05      117  |   -0.62 2374 |   +0.67  850 |   +0.99 1493 |  Princeton
1614  BJ Ward                   =  +0.05      244  |   +0.27 1361 |   -0.22 1960 |   -1.40 1728 |  ETSU
1615  Miles Mitchell            =  +0.05       74  |   -1.10 2781 |   +1.14  463 |   -9.70 2511 |  Norfolk St.
1616  Jeremiah Jenkins          =  +0.05      341  |   -0.04 1730 |   +0.08 1562 |   -1.69 1767 |  Brown
1617  Baboucarr Njie            =  +0.05      153  |   -0.07 1772 |   +0.12 1513 |   -0.65 1651 |  Temple
1618  Jaxson Terry              =  +0.05       86  |   +0.30 1333 |   -0.25 1990 |   +1.77 1429 |  Boston U.
1619  Colin Hardrick            =  +0.04      171  |   +0.46 1159 |   -0.42 2194 |   +1.20 1477 |  NIU
1620  Nyk Lewis                 =  +0.04      250  |   +0.63  999 |   -0.59 2365 |   +6.90  952 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Edwin Suarez Jr.          =  +0.04       74  |   +1.05  647 |   -1.01 2747 |   -3.62 1967 |  Temple
1622  Ramel Bethea              =  +0.04       81  |   -0.51 2262 |   +0.55  996 |   -4.01 2006 |  The Citadel
1623  Yoav Berman               =  +0.04      240  |   +0.44 1186 |   -0.40 2173 |   +2.91 1318 |  Duquesne
1624  Mike Broxton jr           =  +0.04      108  |   +0.37 1249 |   -0.34 2098 |   -0.92 1684 |  UTSA
1625  Chudi Dioramma            =  +0.03      160  |   +0.11 1560 |   -0.07 1765 |   +2.49 1356 |  CSU Bakersfield
1626  Levi Ball                 =  +0.03      187  |   -0.33 2070 |   +0.36 1202 |   +5.37 1083 |  Kennesaw St.
1627  Kristian Gonzalez         =  +0.03      194  |   +0.01 1667 |   +0.02 1638 |   -4.30 2037 |  Idaho
1628  Mier Panoam               =  +0.03      255  |   +0.58 1050 |   -0.55 2325 |   +0.05 1579 |  UT Arlington
1629  Louis Hutchinson          =  +0.03      125  |   -0.23 1953 |   +0.26 1322 |   -9.28 2470 |  West Ga.
1630  Bradey Henige             =  +0.03      225  |   +1.39  427 |   -1.37 2982 |   -0.35 1620 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Will Lovings-Watts        =  +0.03      255  |   +0.95  723 |   -0.92 2671 |   -8.52 2394 |  Chicago St.
1632  Guillaume Grotzinger      =  +0.03      203  |   -0.23 1950 |   +0.25 1329 |   +1.56 1447 |  Loyola Chicago
1633  Joshua Osayanrhion        =  +0.03       84  |   +0.43 1196 |   -0.40 2175 |   -6.52 2229 |  Queens (NC)
1634  Jayson Peterson           =  +0.02      162  |   -0.55 2295 |   +0.57  967 |   -0.98 1691 |  UTSA
1635  Alton Hamilton IV         =  +0.02      266  |   -0.45 2200 |   +0.47 1075 |  -11.00 2605 |  Eastern Wash.
1636  Je'Shawn Stevenson        =  +0.02      295  |   +0.27 1357 |   -0.25 1995 |   +1.84 1419 |  North Texas
1637  Denis Badalau             =  +0.02       85  |   -0.45 2196 |   +0.47 1082 |   +3.30 1274 |  Towson
1638  Tiger Cuff                =  +0.02       82  |   -0.57 2312 |   +0.58  955 |   +1.88 1416 |  Hawaii
1639  Isaiah Manning            =  +0.02      158  |   -0.43 2183 |   +0.45 1096 |   -3.00 1911 |  Western Caro.
1640  Jaion Pitt                =  +0.01      271  |   -0.13 1835 |   +0.14 1489 |   +1.41 1465 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Darius Washington III     =  +0.01      224  |   -0.60 2353 |   +0.61  921 |   -5.71 2158 |  Coastal Carolina
1642  Aeneas Alexander          =  +0.01      184  |   -0.55 2297 |   +0.57  975 |   +3.23 1282 |  North Texas
1643  KC Ugwuakazi              =  +0.01      176  |   -0.47 2239 |   +0.49 1062 |   -9.57 2502 |  Robert Morris
1644  Hudson Franz              =  +0.01      281  |   -0.17 1883 |   +0.19 1424 |   -3.13 1928 |  Maine
1645  Xander Pintelon           =  +0.01      151  |   -0.94 2652 |   +0.95  610 |   +3.97 1202 |  Wake Forest
1646  Braelon Green             =  +0.01      222  |   -0.63 2384 |   +0.64  889 |   +1.44 1464 |  Eastern Mich.
1647  Zsombor Maronka           =  +0.00      119  |   +1.06  637 |   -1.06 2789 |  +11.04  652 |  St. John's (NY)
1648  Dillon Tingler            =  -0.00      161  |   -0.27 2001 |   +0.27 1305 |   -1.47 1735 |  Drexel
1649  Dylan Bordon              =  -0.00      303  |   -0.37 2117 |   +0.36 1194 |   +3.02 1312 |  San Francisco
1650  Adrian Shackleton         =  -0.01      182  |   -0.25 1980 |   +0.24 1350 |   -3.48 1957 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Jonathan Moss             =  -0.01      128  |   -0.64 2389 |   +0.63  893 |   -1.58 1748 |  App State
1652  Lazerek Houston           =  -0.01      271  |   +1.43  406 |   -1.44 3027 |   -3.40 1951 |  Washington St.
1653  Ante Beljan               =  -0.01      131  |   +0.66  970 |   -0.67 2443 |   -1.75 1779 |  UNC Greensboro
1654  EESHER.SINGH.SARAI        =  -0.01      126  |   +0.44 1176 |   -0.45 2227 |   -8.53 2398 |  Winthrop
1655  Jovan Jester Jr.          =  -0.01      198  |   +0.27 1369 |   -0.28 2030 |   +0.77 1519 |  UC Irvine
1656  Terry Coner Jr.           =  -0.01      282  |   +0.34 1284 |   -0.36 2124 |   -1.47 1734 |  California Baptist
1657  Harry Bates               =  -0.01      138  |   -1.12 2795 |   +1.11  488 |   -6.27 2201 |  Denver
1658  Kennedy Okpara            =  -0.01       70  |   +0.32 1312 |   -0.34 2104 |   -2.20 1820 |  Lipscomb
1659  Carter Bjerke             =  -0.01      278  |   +0.34 1296 |   -0.35 2122 |   +1.61 1442 |  St. Thomas (MN)
1660  Brenden Moss              =  -0.02       92  |   -0.19 1906 |   +0.18 1439 |   -2.76 1883 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Justin McBride            =  -0.02       93  |   +0.20 1450 |   -0.21 1943 |   +2.40 1366 |  Kentucky
1662  Kaden Cooper              =  -0.02      158  |   +0.32 1311 |   -0.34 2115 |   +4.30 1173 |  East Carolina
1663  Micah Smith               =  -0.02      154  |   -0.14 1846 |   +0.12 1512 |   -5.25 2114 |  West Ga.
1664  David Wilson              =  -0.02      150  |   +0.11 1561 |   -0.13 1837 |   -7.13 2287 |  SIUE
1665  Markus Maxwell-Grimes     =  -0.02      105  |   +0.42 1201 |   -0.44 2219 |   -7.29 2302 |  Mercyhurst
1666  Elijah Gertrude           =  -0.03      182  |   +0.00 1677 |   -0.03 1715 |  +10.48  700 |  Virginia
1667  Cole Crissman             =  -0.03       88  |   -0.95 2655 |   +0.92  622 |   -1.85 1787 |  Ga. Southern
1668  Trey Harris III           =  -0.03      154  |   +0.18 1466 |   -0.21 1935 |   -3.39 1948 |  Tarleton St.
1669  Kareem Thomas             =  -0.03       78  |   -1.78 3140 |   +1.76  170 |  +11.93  589 |  Seton Hall
1670  Tayeshaun Smith           =  -0.03      122  |   -0.62 2371 |   +0.59  947 |   -4.18 2024 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Cameron Jackson           =  -0.03      157  |   +1.20  535 |   -1.23 2916 |   -1.78 1782 |  Radford
1672  Mister Dean               =  -0.03       78  |   -0.19 1903 |   +0.16 1472 |   -1.58 1749 |  UCF
1673  AT Manyuon                =  -0.03      136  |   -0.75 2508 |   +0.72  801 |  -13.82 2801 |  Jackson St.
1674  Jaden Jackson             =  -0.03      317  |   +0.72  909 |   -0.76 2524 |   +2.52 1353 |  Georgia St.
1675  Jasraj Gill               =  -0.03      280  |   +0.25 1386 |   -0.28 2033 |   -2.35 1839 |  Lafayette
1676  Benjamin Thornbrue        =  -0.03      166  |   -0.45 2194 |   +0.41 1147 |   -4.12 2017 |  Bradley
1677  Preston Turner            =  -0.04      134  |   -1.39 2980 |   +1.35  340 |   -0.39 1624 |  UTSA
1678  Luka Toews                =  -0.04      203  |   -0.43 2173 |   +0.39 1171 |   +4.46 1156 |  Furman
1679  Myles Mayfield            =  -0.04      261  |   +0.25 1382 |   -0.30 2047 |   -5.18 2110 |  UNC Asheville
1680  Jadis Jones               =  -0.04      120  |   -0.24 1965 |   +0.20 1408 |   +8.14  867 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Jarred Hall               =  -0.04      135  |   +0.65  978 |   -0.69 2464 |   -1.46 1733 |  Middle Tenn.
1682  Bryson Wilson             =  -0.04      124  |   -0.47 2231 |   +0.42 1130 |   -5.84 2168 |  Saint Peter's
1683  Tyler Rolison             =  -0.04      314  |   +0.85  814 |   -0.90 2643 |   -9.15 2458 |  Southeastern La.
1684  Joe Sayler                =  -0.05      229  |   +0.23 1410 |   -0.27 2020 |   +2.64 1342 |  South Dakota St.
1685  AJ Abrams                 =  -0.05      158  |   -0.24 1973 |   +0.20 1405 |  -18.28 3008 |  Mississippi Val.
1686  Max Majerle               =  -0.05      144  |   +1.33  462 |   -1.38 2999 |   -9.81 2525 |  Northern Ariz.
1687  Howie Keene               =  -0.05      186  |   -0.11 1811 |   +0.06 1587 |   -2.43 1846 |  Montana St.
1688  Ryan Kalambay             =  -0.05      116  |   -0.86 2590 |   +0.81  723 |   +3.46 1259 |  St. Bonaventure
1689  Cam'Ron Fletcher          =  -0.05      185  |   -1.04 2739 |   +0.99  570 |  +11.92  590 |  High Point
1690  Mohamed Sankhe            =  -0.05       98  |   -0.85 2575 |   +0.79  742 |   -4.46 2053 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  James O'Donnell           =  -0.05      100  |   -0.17 1875 |   +0.11 1522 |   -1.99 1799 |  Portland
1692  Connor Teasley            =  -0.06       96  |   +0.03 1643 |   -0.09 1786 |  -13.24 2762 |  Bethune-Cookman
1693  Mayar Wol                 =  -0.06       81  |   -0.78 2526 |   +0.72  803 |   +9.62  765 |  Seton Hall
1694  Davian Williams           =  -0.06      136  |   -0.08 1782 |   +0.02 1639 |  -15.06 2858 |  Prairie View
1695  Takai Simpkins            =  -0.06      223  |   +0.80  854 |   -0.86 2623 |   -8.04 2363 |  Lipscomb
1696  Chris Uwayo Jr            =  -0.06      100  |   -0.40 2145 |   +0.34 1215 |   -0.77 1664 |  UTRGV
1697  Eli Sancomb               =  -0.06      258  |   +0.73  907 |   -0.79 2553 |   +0.38 1555 |  Liberty
1698  Sasa Ciani                =  -0.06      110  |   -0.12 1820 |   +0.06 1595 |   -7.94 2357 |  Sacramento St.
1699  Trevor Manhertz           =  -0.06      124  |   +0.59 1046 |   -0.65 2420 |  +12.83  526 |  Indiana
1700  Brice Dessert             =  -0.06      181  |   +0.03 1642 |   -0.10 1798 |  +12.28  567 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Jaret Valencia            =  -0.07       71  |   -0.45 2206 |   +0.38 1176 |   +2.81 1326 |  Wichita St.
1702  Julen Iturbe              =  -0.07      268  |   +0.06 1608 |   -0.13 1836 |   -2.08 1811 |  American
1703  Clayton Parker            =  -0.07      248  |   +1.63  315 |   -1.70 3137 |   -7.32 2305 |  Morehead St.
1704  Marcus Jackson            =  -0.07      106  |   -0.67 2421 |   +0.60  933 |   -7.32 2304 |  Mercyhurst
1705  Alex Egbuonu              =  -0.07       88  |   +0.10 1568 |   -0.17 1890 |  +10.80  667 |  Marquette
1706  Caleb Hollenbeck          =  -0.07      198  |   +1.15  576 |   -1.22 2904 |   +3.85 1213 |  Tennessee Tech
1707  James Graham              =  -0.07      241  |   -0.41 2164 |   +0.34 1217 |   -2.00 1802 |  Alabama A&M
1708  Liutauras Lelevicius      =  -0.07      257  |   +0.26 1379 |   -0.33 2092 |   +3.13 1300 |  Clemson
1709  Dontae Russo-Nance        =  -0.08      122  |   -0.68 2430 |   +0.60  935 |   +3.97 1201 |  Pepperdine
1710  Nate Guerengomba          =  -0.08      116  |   +0.40 1224 |   -0.48 2258 |   -7.84 2349 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Demar Burton              =  -0.08      123  |   +0.57 1061 |   -0.65 2425 |  -18.90 3032 |  Eastern Ill.
1712  TJ Robinson               =  -0.08      194  |   -0.14 1841 |   +0.05 1602 |   -1.20 1708 |  Longwood
1713  Julian Bowie              =  -0.08      170  |   +1.21  532 |   -1.29 2942 |   +2.43 1362 |  Boise St.
1714  Michael Walz              =  -0.09      187  |   -0.65 2395 |   +0.57  973 |   +4.38 1161 |  Charlotte
1715  Cameron Elwer             =  -0.09      191  |   +0.92  749 |   -1.01 2744 |   +4.54 1143 |  Furman
1716  Sami Pissis               =  -0.09      227  |   +0.25 1383 |   -0.34 2109 |   -1.49 1739 |  Alabama A&M
1717  Alec Anigbata             =  -0.09      229  |   -1.20 2859 |   +1.12  479 |   +1.36 1468 |  Utah
1718  Shaun Wysocki             =  -0.09      250  |   -0.30 2039 |   +0.21 1384 |   -6.72 2250 |  Denver
1719  Ashton Reynolds           =  -0.10      141  |   -0.28 2016 |   +0.19 1418 |   -6.97 2276 |  Central Conn. St.
1720  Collin O'Connor           =  -0.10      123  |   +0.15 1504 |   -0.24 1980 |   +1.71 1435 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Peter Da Cruz             =  -0.10      123  |   -1.00 2708 |   +0.90  640 |   -8.80 2426 |  Hampton
1722  Jonathan Sanderson        =  -0.10      156  |   +0.33 1303 |   -0.43 2206 |   +4.09 1192 |  Notre Dame
1723  Youssouf Traore           =  -0.10      167  |   +0.99  684 |   -1.09 2822 |   +4.79 1123 |  UTEP
1724  Brock Felder              =  -0.10       98  |   +1.24  520 |   -1.34 2964 |   -9.25 2469 |  Weber St.
1725  Tyler Kropp               =  -0.10      168  |   -0.94 2653 |   +0.84  696 |   -4.29 2034 |  Washington St.
1726  Jaquan Womack             =  -0.10      263  |   +0.33 1304 |   -0.43 2208 |   +3.39 1263 |  Towson
1727  Papa Amadou Kante         =  -0.10      145  |   +0.20 1445 |   -0.30 2059 |   -4.87 2084 |  Little Rock
1728  Kordrick Turner           =  -0.10      154  |   -0.44 2186 |   +0.33 1226 |   -6.49 2226 |  Northwestern St.
1729  Anthony Ruffolo           =  -0.11      339  |   +0.04 1624 |   -0.15 1862 |   -0.68 1655 |  Charleston So.
1730  Maximo Adams              =  -0.11      216  |   -1.01 2717 |   +0.90  639 |   +4.26 1181 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Larry Johnson             =  -0.11      179  |   +0.45 1173 |   -0.55 2330 |   +1.50 1455 |  McNeese
1732  Gioacchino Panzini        =  -0.11      100  |   -0.60 2355 |   +0.49 1054 |   -0.80 1672 |  Cornell
1733  Camden Cerese             =  -0.11       78  |   -0.33 2075 |   +0.22 1374 |   -5.05 2098 |  Southern Miss.
1734  Dace Pleasant             =  -0.11      126  |   -1.16 2831 |   +1.05  528 |   -6.01 2180 |  Omaha
1735  Kaleb Glenn               =  -0.11      128  |   -0.73 2482 |   +0.61  917 |   +8.75  828 |  Michigan St.
1736  Jack Medalie              =  -0.12      102  |   -0.59 2338 |   +0.47 1079 |   -9.77 2517 |  Stonehill
1737  Nate Malosa               =  -0.12      176  |   -1.30 2928 |   +1.18  437 |  -13.43 2776 |  Milwaukee
1738  Mert Kocagozoglu          =  -0.12      117  |   +0.87  796 |   -1.00 2730 |   -8.74 2417 |  Bucknell
1739  Chuck Love III            =  -0.12      171  |   -0.32 2061 |   +0.19 1412 |   -7.23 2297 |  Austin Peay
1740  Ogbe Uagboe               =  -0.12      151  |   -0.20 1918 |   +0.08 1567 |   -5.24 2112 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Jonathan Griman           =  -0.13       79  |   -0.32 2057 |   +0.19 1421 |   +0.00 1589 |  Arizona St.
1742  Tyler Mason               =  -0.13      211  |   -0.99 2689 |   +0.86  689 |   -8.52 2396 |  N.C. Central
1743  Abdou Toure               =  -0.13       97  |   +0.00 1680 |   -0.13 1841 |  +10.04  738 |  Arkansas
1744  Eoin Dillon               =  -0.13      141  |   -0.45 2207 |   +0.32 1241 |   -2.55 1862 |  Belmont
1745  Tahlan Pettway            =  -0.13      303  |   +1.57  342 |   -1.70 3136 |   +4.89 1117 |  UNCW
1746  Louis OKeefe              =  -0.13      120  |   -1.29 2922 |   +1.16  447 |   -1.23 1714 |  Princeton
1747  Ousseynou Sambe           =  -0.13      112  |   -0.36 2109 |   +0.23 1364 |   -1.59 1753 |  UT Martin
1748  Bryce Ruglass Dortch      =  -0.13      112  |   -0.41 2159 |   +0.28 1294 |   +5.51 1070 |  Notre Dame
1749  Quentin Heady             =  -0.13      132  |   +1.10  606 |   -1.24 2917 |   -9.91 2537 |  Bethune-Cookman
1750  Carl Daughtery Jr.        =  -0.13      189  |   +0.29 1346 |   -0.42 2195 |   +0.67 1528 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  RJ Nance                  =  -0.14      177  |   -1.04 2737 |   +0.91  636 |   -4.07 2012 |  Portland
1752  Roger Fabrega Urpina      =  -0.14      261  |   +0.78  860 |   -0.92 2669 |   +0.60 1536 |  Fresno St.
1753  Isaiah Barganier          =  -0.14       93  |   -0.55 2296 |   +0.41 1145 |  -14.57 2841 |  Alabama St.
1754  Riley Massey              =  -0.14      307  |   +0.67  961 |   -0.81 2584 |   -4.38 2041 |  North Dakota St.
1755  Bryce Ford                =  -0.14      113  |   +0.93  740 |   -1.07 2806 |   +8.38  854 |  Arizona St.
1756  Alliou Fall               =  -0.14      144  |   -1.38 2971 |   +1.24  404 |   -0.22 1608 |  Iona
1757  Mikey Williams            =  -0.14       98  |   -1.39 2984 |   +1.25  394 |   -7.60 2329 |  Sacramento St.
1758  Amir Danforth             =  -0.14       74  |   +1.19  545 |   -1.33 2961 |   -4.83 2079 |  North Dakota St.
1759  Caden Bell                =  -0.14      187  |   +0.15 1499 |   -0.29 2045 |   -3.58 1965 |  UTRGV
1760  Aiden Disu                =  -0.14      234  |   -0.77 2519 |   +0.62  908 |   +0.35 1558 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Stephen Williams          =  -0.15      251  |   +0.90  769 |   -1.05 2781 |   +1.16 1481 |  South Alabama
1762  Francis Chukwudebelu      =  -0.15       86  |   -0.44 2191 |   +0.29 1270 |   +1.90 1409 |  Santa Clara
1763  Elías Pálsson             =  -0.15       82  |   +0.18 1469 |   -0.33 2088 |  -11.01 2606 |  Detroit Mercy
1764  Jacob Meyer               =  -0.15      310  |   -0.08 1779 |   -0.08 1768 |   +2.32 1379 |  Georgia St.
1765  Freddie Dilione V         =  -0.15      178  |   -1.94 3186 |   +1.79  159 |   +6.29 1005 |  Georgia
1766  Jasiah Jervis             =  -0.16      219  |   -0.72 2479 |   +0.57  969 |   +9.11  802 |  Michigan St.
1767  Eric Acker                =  -0.16      300  |   -0.17 1884 |   +0.02 1648 |   -5.88 2173 |  Northern Ky.
1768  Grant Best                =  -0.16      285  |   -0.34 2082 |   +0.18 1435 |   -1.60 1754 |  Air Force
1769  Caleb Smith               =  -0.16       74  |   +0.09 1577 |   -0.26 1999 |   -3.29 1940 |  CSUN
1770  Baye Fall                 =  -0.16       90  |   -0.56 2309 |   +0.40 1161 |   -2.62 1869 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  George Natsvlishvili      =  -0.17      152  |   +0.46 1165 |   -0.62 2400 |   -3.18 1930 |  Winthrop
1772  JJ Gray                   =  -0.17      151  |   +0.45 1171 |   -0.62 2396 |   -6.65 2240 |  Long Beach St.
1773  Vernon Collins Jr.        =  -0.17       98  |   -0.70 2448 |   +0.53 1017 |   -5.71 2157 |  UNC Greensboro
1774  Amaree Abram              =  -0.17      246  |   -0.96 2665 |   +0.79  747 |   -2.42 1843 |  Drexel
1775  Dezdrick Lindsay          =  -0.17      156  |   +0.20 1448 |   -0.37 2138 |   -5.56 2137 |  Kansas St.
1776  Aliou Maiga               =  -0.18      102  |   +0.26 1376 |   -0.44 2212 |   +5.03 1106 |  Arkansas St.
1777  Dwayne Aristode           =  -0.18      122  |   +0.79  856 |   -0.96 2704 |   -2.30 1833 |  Oregon
1778  Marshal Destremau         =  -0.18       80  |   -0.99 2693 |   +0.81  722 |   -8.76 2418 |  West Ga.
1779  Jaden Slaughter           =  -0.18      176  |   +0.43 1188 |   -0.61 2384 |   -3.52 1960 |  Sacred Heart
1780  Tristan Gross             =  -0.18      263  |   -0.56 2304 |   +0.38 1183 |   -3.64 1970 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Jordan Clark              =  -0.18      194  |   -0.97 2680 |   +0.79  746 |  -11.54 2646 |  Montana
1782  Heri Bukinga              =  -0.19       75  |   -0.65 2396 |   +0.47 1081 |   -9.09 2453 |  Omaha
1783  McCaden Adams             =  -0.19      273  |   +0.53 1089 |   -0.72 2490 |   -4.43 2049 |  Long Beach St.
1784  Gabriel Ferreira          =  -0.19      131  |   -1.21 2865 |   +1.03  549 |   -6.18 2192 |  Radford
1785  Colton Watson             =  -0.19       91  |   -0.34 2093 |   +0.15 1484 |   -3.51 1958 |  Lehigh
1786  RJ.YOUNG                  =  -0.19       70  |   -0.40 2144 |   +0.21 1383 |   -9.17 2463 |  Central Ark.
1787  Sash Gavalyugov           =  -0.20      228  |   +0.53 1097 |   -0.72 2493 |   +4.29 1175 |  Santa Clara
1788  Saxton Simley             =  -0.20      102  |   -0.01 1700 |   -0.19 1902 |   +2.80 1329 |  N.C. A&T
1789  Trashaun Combs-Pierce     =  -0.20       87  |   -0.46 2214 |   +0.26 1318 |   -6.44 2216 |  Louisiana Tech
1790  Jamal Sumlin              =  -0.20      180  |   +0.44 1184 |   -0.63 2408 |   -3.19 1933 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Isaiah Abraham            =  -0.20      211  |   +0.38 1237 |   -0.58 2359 |   -2.54 1861 |  Kansas St.
1792  Ty Robinson               =  -0.20      179  |   -0.33 2072 |   +0.13 1504 |   -9.17 2464 |  Central Ark.
1793  Simeon Wilcher            =  -0.20      176  |   -0.35 2101 |   +0.14 1490 |   +6.37  991 |  Seton Hall
1794  Cade Kelderman            =  -0.21      321  |   +0.09 1580 |   -0.30 2049 |   -2.50 1854 |  South Dakota
1795  Mason Jones               =  -0.21      217  |   -1.28 2913 |   +1.07  510 |   -6.29 2203 |  Ball St.
1796  Justin Bolis              =  -0.21      216  |   +0.50 1127 |   -0.70 2472 |   -6.29 2202 |  Omaha
1797  Marvin McGhee IV          =  -0.21      140  |   +0.80  852 |   -1.01 2739 |   +7.34  925 |  UC Santa Barbara
1798  Nemanja Popovic           =  -0.21       70  |   -1.25 2884 |   +1.04  540 |   +4.80 1122 |  Memphis
1799  Jackson Paveletzke        =  -0.21      268  |   +0.35 1279 |   -0.56 2332 |   +2.68 1335 |  Ohio
1800  Dimitri Clerc             =  -0.21       74  |   -0.27 2003 |   +0.06 1586 |   -0.59 1646 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  EJ Walker                 =  -0.21      148  |   -0.07 1767 |   -0.14 1848 |   -3.75 1987 |  Western Ky.
1802  Sawyer Dotson             =  -0.21      120  |   -0.58 2320 |   +0.37 1191 |  -11.03 2608 |  Lipscomb
1803  RJ Greer                  =  -0.21      140  |   +0.69  948 |   -0.90 2645 |   -3.73 1985 |  UNC Greensboro
1804  Jay Jones                 =  -0.21       74  |   -0.17 1879 |   -0.04 1728 |   -0.95 1687 |  Penn
1805  BJ Omot                   =  -0.21      175  |   -0.39 2137 |   +0.18 1433 |   -3.45 1953 |  CSUN
1806  Tey Barbour               =  -0.21      264  |   +0.22 1426 |   -0.43 2200 |   -7.77 2345 |  Harvard
1807  Javion Guy-King           =  -0.22      127  |   -0.71 2465 |   +0.50 1046 |   -2.84 1893 |  Ball St.
1808  Demetrius Lilley          =  -0.22      239  |   +0.20 1451 |   -0.42 2192 |   -0.78 1668 |  Binghamton
1809  Victor Valdes             =  -0.22      219  |   +0.33 1309 |   -0.55 2320 |   +2.59 1345 |  Georgia Tech
1810  Frederik Erichsen         =  -0.22      246  |   -0.85 2574 |   +0.63  900 |   -3.73 1986 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Jaylen Colon              =  -0.22      294  |   +0.26 1374 |   -0.48 2259 |   -2.28 1832 |  App State
1812  Babacar Faye              =  -0.22       70  |   -0.66 2404 |   +0.44 1107 |   +1.05 1491 |  Utah
1813  Ndewedo Newbury           =  -0.22      164  |   -0.97 2679 |   +0.75  772 |   +4.12 1189 |  San Francisco
1814  Ruey Ruey                 =  -0.23      250  |   -0.25 1979 |   +0.02 1635 |   -2.53 1859 |  Niagara
1815  David Thomas              =  -0.23      265  |   +0.67  962 |   -0.90 2644 |   +2.38 1372 |  Georgia St.
1816  Maksim Brnovic            =  -0.23      135  |   +0.38 1242 |   -0.61 2383 |   +6.93  950 |  Arizona
1817  Jinup Dobuol              =  -0.23       98  |   -1.29 2921 |   +1.07  513 |  -12.70 2725 |  Monmouth
1818  Colt Langdon              =  -0.23      106  |   +0.04 1634 |   -0.27 2019 |   +1.89 1411 |  Marshall
1819  Almar Atlason             =  -0.23      194  |   +0.27 1356 |   -0.51 2287 |   +4.66 1132 |  Miami (OH)
1820  Keegan Harvey             =  -0.23      260  |   -1.38 2977 |   +1.15  457 |   -3.37 1947 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Joshua Obiora             =  -0.23      245  |   +0.33 1300 |   -0.56 2339 |   -4.22 2027 |  Delaware St.
1822  Quincy Wadley             =  -0.23      107  |   +0.86  807 |   -1.09 2823 |   +3.52 1249 |  Oklahoma
1823  Josiah LeGree             =  -0.23      144  |   +0.79  857 |   -1.02 2754 |   -3.03 1913 |  UTSA
1824  Kareem Watson             =  -0.24      152  |   -0.45 2201 |   +0.21 1381 |  -18.99 3035 |  Wagner
1825  Youssouf Singare          =  -0.24      145  |   -1.18 2839 |   +0.94  611 |  -21.16 3091 |  Wagner
1826  AJ Casey                  =  -0.24      106  |   -0.12 1826 |   -0.12 1821 |   +0.86 1505 |  Evansville
1827  Noah Williams             =  -0.24      158  |   -1.36 2965 |   +1.12  474 |   -4.57 2061 |  Bradley
1828  Curtis Stinson Jr.        =  -0.24      235  |   -1.16 2829 |   +0.92  624 |   -7.85 2350 |  Cleveland St.
1829  Omer Mayer                =  -0.24      139  |   -1.44 2999 |   +1.20  425 |   -0.02 1592 |  Purdue
1830  Aleks Szymczyk            =  -0.24       76  |   -0.32 2068 |   +0.08 1564 |   -1.04 1697 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Truman Claytor IV         =  -0.24      343  |   -0.74 2495 |   +0.50 1041 |   -2.04 1804 |  Ga. Southern
1832  Julian Adigun             =  -0.24       92  |   -0.18 1890 |   -0.06 1751 |  -10.50 2569 |  Harvard
1833  Zamoku Weluche-Ume        =  -0.24       88  |   -0.34 2085 |   +0.09 1548 |   +0.42 1552 |  Old Dominion
1834  DJ Sandi                  =  -0.25       96  |   -0.97 2675 |   +0.72  798 |   -4.60 2063 |  American
1835  David Terrell Jr.         =  -0.25      204  |   -0.17 1876 |   -0.08 1774 |   +6.20 1019 |  SMU
1836  LJ Wells                  =  -0.25       92  |   +0.08 1584 |   -0.33 2090 |   +1.99 1400 |  Louisville
1837  Ousmane Ndour             =  -0.25      169  |   -0.13 1836 |   -0.12 1825 |   +0.21 1569 |  North Texas
1838  Peyton Smith              =  -0.25      171  |   -0.72 2476 |   +0.47 1074 |   +2.07 1397 |  Fairfield
1839  Osmar Garcia-Araujo       =  -0.25      114  |   -0.31 2050 |   +0.06 1592 |   -3.39 1949 |  Liberty
1840  Sheridan Sharp            =  -0.25      246  |   -0.91 2624 |   +0.66  868 |   -9.10 2456 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Aaron Gutman              =  -0.25      223  |   -0.45 2203 |   +0.20 1406 |   -1.95 1795 |  Evansville
1842  Adante’ Holiman           =  -0.25      216  |   +0.75  884 |   -1.00 2736 |   +4.50 1152 |  Old Dominion
1843  Sebastian Akins           =  -0.25      198  |   -0.30 2031 |   +0.04 1617 |   -4.02 2008 |  Washington St.
1844  Madison Durr              =  -0.25      231  |   -0.22 1940 |   -0.03 1718 |  -11.94 2676 |  Monmouth
1845  Alessandro Perotti        =  -0.26      152  |   -0.96 2667 |   +0.70  812 |   -4.19 2025 |  USC Upstate
1846  Amir Taylor               =  -0.26      197  |   -0.36 2112 |   +0.11 1528 |   +2.41 1364 |  Kennesaw St.
1847  Marvin Christie III       =  -0.26       82  |   -0.87 2596 |   +0.61  920 |   -5.87 2172 |  Jacksonville St.
1848  Mikhail Dulkay            =  -0.26      137  |   -0.91 2623 |   +0.65  875 |   -7.76 2344 |  Louisiana
1849  Noah Pagotto              =  -0.26      284  |   -0.33 2078 |   +0.07 1576 |   -4.94 2090 |  Northern Ky.
1850  Marcus Overstreet         =  -0.26       72  |   -0.04 1737 |   -0.21 1942 |   -6.45 2219 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Anthony Parker            =  -0.26      227  |   -0.92 2632 |   +0.66  866 |   -4.94 2089 |  Delaware St.
1852  Oskar Stumer              =  -0.26      196  |   -0.37 2126 |   +0.11 1521 |   -7.15 2291 |  Denver
1853  Nick Petronio             =  -0.26      258  |   -0.13 1838 |   -0.13 1840 |   +0.46 1544 |  Delaware
1854  Drew Steffe               =  -0.26      241  |   +0.14 1511 |   -0.40 2177 |   -7.39 2312 |  Buffalo
1855  Dean Hogans               =  -0.26      110  |   -0.04 1727 |   -0.23 1965 |   -3.65 1971 |  American
1856  Carl Thompson III         =  -0.27      139  |   +0.29 1338 |   -0.56 2334 |   -0.41 1626 |  Purdue Fort Wayne
1857  Mikhail Pocknett          =  -0.27      184  |   -0.16 1868 |   -0.11 1813 |  -12.43 2702 |  Gardner-Webb
1858  Pape N'Diaye              =  -0.27      106  |   -1.05 2743 |   +0.78  752 |   -5.74 2163 |  Kansas St.
1859  Yohann Sissoko            =  -0.27       74  |   -0.73 2484 |   +0.45 1094 |   -5.40 2127 |  Long Beach St.
1860  Alec Squires              =  -0.27      129  |   +0.05 1619 |   -0.32 2081 |   +2.03 1399 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Jack Karasinski           =  -0.27      196  |   +0.21 1432 |   -0.48 2264 |   -2.91 1905 |  Northwestern
1862  Kaden Tate                =  -0.27      173  |   -1.76 3128 |   +1.48  269 |   -6.23 2196 |  North Dakota St.
1863  Owen Kelly                =  -0.27      289  |   -0.32 2066 |   +0.05 1607 |   -2.64 1870 |  Lafayette
1864  Mikehi Williams           =  -0.27      161  |   +0.34 1295 |   -0.61 2387 |   -1.30 1720 |  Cornell
1865  Rashaad Williams          =  -0.28      171  |   -0.23 1949 |   -0.05 1733 |   -0.71 1658 |  Ga. Southern
1866  Jack Daugherty            =  -0.28       84  |   -0.30 2032 |   +0.02 1642 |   -2.06 1809 |  NIU
1867  Kheni Briggs              =  -0.28       76  |   -0.37 2116 |   +0.09 1554 |   -4.74 2075 |  New Haven
1868  Eternity Eguagie          =  -0.28      199  |   +0.52 1100 |   -0.80 2579 |   -0.12 1599 |  Rice
1869  Myles Walker              =  -0.28       96  |   -0.25 1976 |   -0.03 1717 |   +0.02 1581 |  Nevada
1870  Eric Mejia                =  -0.28       93  |   -0.52 2273 |   +0.24 1348 |   -2.60 1865 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Kedrick Curtis            =  -0.28      230  |   +1.87  222 |   -2.15 3229 |   -3.19 1935 |  Sacred Heart
1872  Brock Vice                =  -0.28      204  |   +0.71  921 |   -0.99 2726 |   -6.45 2218 |  Kansas St.
1873  Stevie Elam               =  -0.28      183  |   +0.35 1275 |   -0.63 2406 |   +4.16 1187 |  Miami (OH)
1874  KC Ibekwe                 =  -0.28      172  |   -0.90 2614 |   +0.62  913 |   -2.57 1863 |  Portland St.
1875  Luka Skoric               =  -0.28      124  |   -0.58 2334 |   +0.30 1264 |   +5.52 1069 |  San Diego St.
1876  Stef van Bussel           =  -0.29      186  |   -0.00 1689 |   -0.28 2038 |   -2.68 1873 |  South Dakota
1877  Fabian Flores             =  -0.29      144  |   -1.33 2946 |   +1.04  534 |   +7.48  918 |  DePaul
1878  Yoav Vitlem               =  -0.29      283  |   -1.26 2901 |   +0.97  591 |   +2.26 1385 |  San Francisco
1879  Carson Johnson            =  -0.29      278  |   -0.84 2568 |   +0.55  997 |   -6.77 2255 |  Denver
1880  Maurice Vassel            =  -0.29      114  |   -0.96 2669 |   +0.67  851 |  -10.66 2577 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Jaylen Washington         =  -0.29      204  |   -0.59 2336 |   +0.29 1272 |   +2.53 1349 |  Western Mich.
1882  Ryder Bradley             =  -0.29      275  |   +0.49 1130 |   -0.79 2551 |  -14.36 2830 |  Oakland
1883  Eli Wilborn               =  -0.29      157  |   -1.33 2947 |   +1.04  537 |   -3.07 1917 |  Merrimack
1884  Sammie Yeanay             =  -0.29      182  |   -0.69 2438 |   +0.39 1164 |   +3.71 1226 |  California
1885  Quinn Gibson              =  -0.30      187  |   +1.01  674 |   -1.30 2948 |   +0.19 1570 |  Cornell
1886  Mike Evbagharu            =  -0.30      170  |   +1.27  508 |   -1.57 3078 |  -12.05 2680 |  North Ala.
1887  Jase Butler               =  -0.30      317  |   +0.83  827 |   -1.13 2842 |   -1.38 1724 |  Colorado St.
1888  Levi Valdo                =  -0.30      148  |   +0.16 1490 |   -0.46 2236 |   -8.44 2389 |  UNI
1889  Christian Alston          =  -0.30      145  |   +0.54 1087 |   -0.84 2606 |   -5.61 2145 |  Tennessee St.
1890  Ronald Jessamy            =  -0.30      113  |   -0.42 2171 |   +0.12 1510 |  +10.98  656 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Christian Green           =  -0.30      153  |   -0.64 2390 |   +0.34 1222 |   -1.07 1698 |  SFA
1892  Jaden Winston             =  -0.30      200  |   -0.45 2193 |   +0.14 1491 |   +3.57 1245 |  Pacific
1893  Martin Minarovjech        =  -0.31       77  |   -0.13 1834 |   -0.18 1894 |   +1.78 1427 |  Lamar University
1894  KJ Martin Jr.             =  -0.31      180  |   +0.67  963 |   -0.97 2717 |   +1.75 1432 |  San Jose St.
1895  Samson Reilly             =  -0.31      201  |   +2.02  177 |   -2.32 3250 |   -4.49 2054 |  Sacred Heart
1896  Mynor Strong              =  -0.31      319  |   -0.54 2283 |   +0.23 1357 |   -3.10 1923 |  Toledo
1897  Turk Brown                =  -0.31      209  |   +0.78  863 |   -1.09 2818 |   -5.69 2153 |  FGCU
1898  Jordan Pickett            =  -0.31      229  |   -0.48 2242 |   +0.17 1456 |   -7.64 2336 |  SIUE
1899  Tan Yildizoglu            =  -0.31      231  |   +0.01 1673 |   -0.32 2077 |   +2.32 1380 |  Siena
1900  Zach Howell               =  -0.31      254  |   +0.74  890 |   -1.05 2782 |   +1.49 1456 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Aleksander Pachucki       =  -0.31      364  |   +0.51 1112 |   -0.82 2592 |  -11.44 2633 |  Bucknell
1902  Deng Deng                 =  -0.32       86  |   -0.57 2314 |   +0.25 1330 |   -1.42 1729 |  Utah Valley
1903  Krystian Lewis            =  -0.32      348  |   +0.15 1497 |   -0.47 2243 |   -0.52 1640 |  Tulane
1904  Jacob Furphy              =  -0.32      103  |   +0.07 1603 |   -0.38 2156 |   +3.79 1219 |  Boston College
1905  Cole McCormick            =  -0.32      160  |   -0.19 1896 |   -0.13 1842 |   -9.67 2509 |  Central Ark.
1906  Samuel Nosakhare          =  -0.32      192  |   +0.06 1605 |   -0.38 2154 |  -11.40 2632 |  Gardner-Webb
1907  Jaren Curtis              =  -0.32       83  |   +0.20 1457 |   -0.52 2299 |  -19.67 3043 |  Wagner
1908  Lenni Kunzewitsch         =  -0.33      182  |   +1.50  378 |   -1.82 3168 |   +0.82 1508 |  South Alabama
1909  Treyson Anderson          =  -0.33      169  |   +0.44 1178 |   -0.77 2530 |   +3.95 1205 |  Butler
1910  Quentin Duncan            =  -0.33      132  |   -0.52 2272 |   +0.19 1410 |  -10.64 2575 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Jeremy Lorenz             =  -0.33      287  |   +0.70  935 |   -1.03 2758 |   +0.51 1540 |  St. Thomas (MN)
1912  Chidi Chiakwelu           =  -0.33      177  |   -0.19 1902 |   -0.14 1854 |   -8.91 2437 |  Presbyterian
1913  Josiah Dotzler            =  -0.33      268  |   +0.25 1385 |   -0.58 2357 |   -2.20 1819 |  South Dakota
1914  Kosy Akametu              =  -0.33      111  |   -0.58 2330 |   +0.25 1336 |   -6.14 2191 |  Iona
1915  Luca Ace-Nasteski         =  -0.34      142  |   -1.07 2760 |   +0.73  785 |   -8.83 2429 |  Harvard
1916  Juan Cranford, Jr.        =  -0.34      152  |   +0.33 1302 |   -0.67 2444 |   -1.24 1715 |  Bowling Green
1917  Andrew Urosevic           =  -0.34       91  |   -0.34 2083 |   -0.00 1673 |   -4.93 2087 |  Lehigh
1918  Tate Laczkowski           =  -0.34      239  |   -0.36 2111 |   +0.02 1647 |   -3.86 1993 |  Army West Point
1919  Kota Suttle Jr.           =  -0.35      115  |   -0.50 2255 |   +0.15 1479 |   -3.07 1916 |  UNLV
1920  Caden Pierce              =  -0.35      204  |   -0.23 1948 |   -0.12 1830 |   +0.71 1524 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Joe Hurlburt              =  -0.35      210  |   +0.73  905 |   -1.08 2811 |   -5.24 2111 |  The Citadel
1922  Tristan Thompson          =  -0.35      231  |   -1.37 2966 |   +1.02  554 |   -7.81 2346 |  Coastal Carolina
1923  Jeremiah Johnson          =  -0.36       99  |   -0.31 2052 |   -0.05 1732 |   +1.23 1473 |  Tulsa
1924  Demarion Burch            =  -0.36       70  |   +0.06 1611 |   -0.41 2190 |  -10.39 2564 |  Illinois St.
1925  Oliver Spence             =  -0.36       90  |   +0.03 1648 |   -0.39 2158 |   -6.12 2189 |  Morgan St.
1926  Anquan Boldin Jr.         =  -0.36      178  |   +0.04 1629 |   -0.40 2176 |  -10.13 2550 |  Stonehill
1927  Jackson Crawford          =  -0.36      277  |   +0.02 1660 |   -0.38 2151 |   -1.95 1794 |  Charleston So.
1928  Ryan Sabol                =  -0.36       72  |   -0.11 1812 |   -0.25 1991 |   +4.93 1113 |  Providence
1929  Kelvin Odih               =  -0.37      162  |   -0.39 2133 |   +0.02 1644 |   +1.10 1484 |  Fordham
1930  Connor Dow                =  -0.37      116  |   +0.13 1517 |   -0.50 2282 |   -5.87 2171 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Jaden Alexander           =  -0.37      294  |   +0.21 1430 |   -0.58 2355 |   +1.06 1488 |  CSU Bakersfield
1932  Justin Johnson            =  -0.37      225  |   -0.90 2611 |   +0.53 1015 |   -9.77 2519 |  LIU
1933  Filip Brankovic           =  -0.37      101  |   -0.92 2637 |   +0.55  993 |   +6.73  963 |  High Point
1934  Deywilk Tavarez           =  -0.37      110  |   +0.67  964 |   -1.04 2766 |   -9.88 2535 |  Hofstra
1935  Jovani Ruff               =  -0.38      126  |   -1.14 2814 |   +0.77  760 |   +0.30 1562 |  California
1936  Evan Ramsey               =  -0.38      162  |   +0.00 1681 |   -0.38 2148 |   -7.98 2360 |  Wofford
1937  Jasiah Cannady            =  -0.38      242  |   -0.57 2318 |   +0.20 1404 |   -2.15 1816 |  UMass Lowell
1938  Isak Homelius             =  -0.38      168  |   +0.83  823 |   -1.21 2895 |  -12.40 2699 |  Eastern Wash.
1939  Noah Otshudi              =  -0.38      339  |   -0.81 2547 |   +0.44 1111 |   +2.47 1359 |  Marshall
1940  Elidjah Savane            =  -0.38      199  |   -1.16 2826 |   +0.78  755 |   -2.80 1888 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Malik Abdullahi           =  -0.38      196  |   -0.55 2291 |   +0.17 1460 |   -1.51 1742 |  Princeton
1942  Terrell Wright            =  -0.38      135  |   -0.24 1968 |   -0.14 1852 |   -4.84 2081 |  UTRGV
1943  Amar Hot                  =  -0.38      101  |   +0.48 1138 |   -0.87 2628 |  -11.50 2641 |  East Texas A&M
1944  Leroy Kelly IV            =  -0.38      242  |   -1.24 2879 |   +0.86  686 |   -5.13 2104 |  Tarleton St.
1945  Pedro Santos              =  -0.38      165  |   -0.39 2140 |   +0.01 1654 |   -5.62 2149 |  UAlbany
1946  Hayden Johns              =  -0.38      172  |   -0.58 2327 |   +0.19 1411 |   -7.89 2353 |  Vermont
1947  Shareef Jackson           =  -0.39      254  |   -0.59 2340 |   +0.20 1398 |   -3.08 1919 |  Lafayette
1948  Jacoby Hill               =  -0.39      209  |   -0.65 2398 |   +0.27 1309 |   +4.01 1199 |  Kennesaw St.
1949  Malek Gomma               =  -0.39      125  |   -0.46 2224 |   +0.07 1575 |   +0.64 1532 |  Utah
1950  Malik Ferguson            =  -0.39      169  |   -0.63 2383 |   +0.24 1354 |  -19.85 3049 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Mason Lee                 =  -0.39      189  |   +0.17 1482 |   -0.55 2329 |   -4.12 2018 |  North Florida
1952  Michael Eley              =  -0.39      159  |   -1.19 2845 |   +0.80  739 |  -18.88 3030 |  Prairie View
1953  Jaelyn Lee                =  -0.39      108  |   -0.30 2037 |   -0.09 1794 |  -20.37 3063 |  Prairie View
1954  Cameron Love              =  -0.39       96  |   +0.52 1109 |   -0.91 2651 |   -0.14 1600 |  Kansas City
1955  Romari Robinson           =  -0.39      102  |   -0.00 1690 |   -0.39 2163 |   -9.79 2523 |  Sacramento St.
1956  Tate McCubbin             =  -0.39      154  |   +1.27  507 |   -1.66 3122 |   -5.48 2131 |  UNI
1957  Dayton Williams           =  -0.39       77  |   -0.45 2199 |   +0.05 1600 |   -0.53 1643 |  Loyola Chicago
1958  Chance Puryear            =  -0.39      181  |   -0.03 1716 |   -0.36 2132 |   -2.00 1801 |  Indiana St.
1959  Mike Price                =  -0.39      291  |   +0.55 1078 |   -0.95 2686 |  -11.17 2619 |  Chicago St.
1960  JaVaughn Hannah           =  -0.39      273  |   +0.62 1009 |   -1.02 2749 |   +2.43 1363 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Demari Williams           =  -0.40       85  |   +0.05 1613 |   -0.45 2226 |   -2.91 1904 |  UTSA
1962  Tony Duckett              =  -0.40      200  |   -0.66 2400 |   +0.26 1319 |   -2.60 1866 |  UC Riverside
1963  Jerry Ashley Jr.          =  -0.40      238  |   -0.29 2017 |   -0.11 1818 |   -7.35 2308 |  Navy
1964  Christian Doerr           =  -0.40      192  |   -0.34 2084 |   -0.06 1750 |   +3.56 1247 |  Towson
1965  Rodrigo Farias            =  -0.40      127  |   -0.33 2069 |   -0.07 1767 |   -6.95 2272 |  West Florida
1966  Semetri (TT) Carr         =  -0.40      176  |   -0.07 1764 |   -0.33 2097 |   +1.93 1405 |  California
1967  Abijah Franklin           =  -0.40      219  |   -0.00 1688 |   -0.40 2174 |   +2.96 1315 |  Furman
1968  Derek Goodman             =  -0.41      237  |   +0.48 1144 |   -0.88 2638 |   -8.13 2370 |  Mercer
1969  Patrick Tivnan Jr.        =  -0.41      117  |   -0.30 2035 |   -0.11 1816 |   -1.69 1768 |  Dartmouth
1970  Aaron Clark               =  -0.41      233  |   -0.00 1687 |   -0.41 2183 |   -5.54 2136 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Max Alexander             =  -0.41      241  |   +1.00  679 |   -1.41 3014 |   +0.79 1514 |  Houston Christian
1972  Jacob Zhu                 =  -0.41      143  |   +0.63  995 |   -1.04 2775 |   -5.36 2123 |  Western Caro.
1973  Lionel Larvadain          =  -0.41      119  |   -1.01 2709 |   +0.59  945 |  -20.12 3056 |  Southern U.
1974  O'Marion Harvey           =  -0.41       99  |   +0.46 1166 |   -0.87 2629 |  -12.96 2746 |  Monmouth
1975  Ethan Potter              =  -0.41      250  |   -0.15 1860 |   -0.26 2005 |   -9.99 2543 |  Utah Tech
1976  Taye Moore                =  -0.42      161  |   -1.21 2861 |   +0.79  749 |   -7.44 2315 |  Western Ill.
1977  Alexander Daushvili       =  -0.42      215  |   -0.74 2492 |   +0.32 1250 |   -1.56 1746 |  VMI
1978  Axton Perry               =  -0.42      135  |   +0.92  752 |   -1.34 2965 |  -10.66 2576 |  Southeast Mo. St.
1979  AJ Rodriguez              =  -0.42      140  |   -0.78 2530 |   +0.36 1201 |  -20.61 3074 |  Wagner
1980  Elliot Tulip              =  -0.42      108  |   +0.01 1666 |   -0.44 2211 |   -3.08 1918 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Edwin Daniel              =  -0.43       84  |   -1.19 2852 |   +0.77  759 |   -1.01 1694 |  SFA
1982  Isaiah Wilks              =  -0.43      126  |   -1.34 2954 |   +0.91  634 |   -9.45 2483 |  Louisiana
1983  Tim Hall Jr.              =  -0.43      114  |   -0.91 2625 |   +0.48 1070 |   -9.45 2482 |  West Florida
1984  Keshawn Fisher            =  -0.43      303  |   +1.58  338 |   -2.01 3209 |   -6.93 2269 |  Winthrop
1985  Leif Moeller              =  -0.43      224  |   -0.35 2103 |   -0.08 1779 |   +3.22 1283 |  UTEP
1986  Niko Bundalo              =  -0.43      117  |   -0.59 2346 |   +0.16 1471 |   -3.47 1954 |  UT Arlington
1987  Malik Messina-Moore       =  -0.43      243  |   +0.65  973 |   -1.09 2817 |   -1.72 1771 |  Illinois St.
1988  Josh Jones                =  -0.43      157  |   -0.69 2435 |   +0.25 1325 |   -1.21 1710 |  North Dakota
1989  Darryl Simmons II         =  -0.44       87  |   -0.14 1842 |   -0.30 2050 |   +3.24 1280 |  Villanova
1990  Michael Montano           =  -0.44       98  |   -0.02 1707 |   -0.42 2193 |  -10.72 2582 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Nehemiah Reedus           =  -0.44      107  |   -0.81 2542 |   +0.37 1186 |   -9.74 2514 |  Delaware St.
1992  Kole Hanson               =  -0.44      215  |   -0.90 2612 |   +0.46 1087 |   -9.45 2484 |  Holy Cross
1993  Anthony Gause             =  -0.44       86  |   -0.07 1773 |   -0.37 2135 |  -22.90 3137 |  Prairie View
1994  Emondrek Erkins-Ford      =  -0.45      152  |   -0.05 1751 |   -0.39 2167 |   -4.76 2077 |  Western Ky.
1995  Camarion Bead             =  -0.45       75  |   -0.22 1935 |   -0.23 1969 |  -13.32 2767 |  Central Ark.
1996  Rashaan Mbemba            =  -0.45      152  |   -0.10 1806 |   -0.34 2111 |   -2.44 1848 |  Colorado St.
1997  TJ Johnson                =  -0.45      295  |   -0.10 1805 |   -0.35 2119 |   -0.97 1690 |  VMI
1998  Cutter Sisk               =  -0.45      157  |   +0.55 1080 |   -0.99 2728 |   -7.60 2331 |  Wofford
1999  TJ Crumble                =  -0.45      105  |   -1.31 2932 |   +0.86  685 |   +1.19 1479 |  North Texas
2000  Brannon Martinsen         =  -0.45       98  |   -1.15 2822 |   +0.70  817 |   +1.58 1445 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Bol Dengdit               =  -0.45      207  |   -0.43 2176 |   -0.02 1703 |   -0.61 1648 |  Hawaii
2002  Justin Redmond            =  -0.45      200  |   -0.01 1696 |   -0.44 2217 |   -8.66 2411 |  West Ga.
2003  Deshaun Jackson Jr.       =  -0.45      228  |   -0.97 2677 |   +0.52 1022 |   -4.57 2059 |  South Carolina St.
2004  Lucas Lueth               =  -0.45      305  |   +0.21 1434 |   -0.66 2432 |   -0.45 1631 |  Penn
2005  Ethan Greenberg           =  -0.45      158  |   +0.63  997 |   -1.08 2814 |   -3.11 1925 |  Air Force
2006  Jake West                 =  -0.45      329  |   +0.67  959 |   -1.13 2839 |   -2.44 1847 |  Northwestern
2007  Jaylen Curry              =  -0.45      244  |   -0.61 2359 |   +0.15 1482 |   +4.59 1137 |  Virginia Tech
2008  Oliver Kullamäe           =  -0.45      143  |   +0.13 1525 |   -0.58 2362 |   +0.24 1566 |  San Jose St.
2009  Trent Sisley              =  -0.45      100  |   +0.34 1291 |   -0.79 2573 |  +11.24  634 |  Indiana
2010  Jahvin Carter             =  -0.45      283  |   -0.03 1713 |   -0.43 2198 |   -2.51 1855 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  T'Johnn Brown             =  -0.46       87  |   -0.15 1851 |   -0.31 2065 |   -6.52 2230 |  UTRGV
2012  Samuel Mbingazo           =  -0.46      113  |   -0.05 1741 |   -0.41 2185 |  -13.73 2796 |  Jacksonville
2013  Alex Harper               =  -0.46      157  |   +0.11 1558 |   -0.56 2340 |   -2.86 1895 |  Charleston So.
2014  Najimi George             =  -0.46      100  |   -0.39 2138 |   -0.07 1761 |   -4.57 2060 |  Samford
2015  Anthony Thompson          =  -0.46      183  |   -0.72 2480 |   +0.27 1312 |   +5.83 1048 |  Ohio St.
2016  Ty Davis                  =  -0.46      218  |   +1.30  481 |   -1.76 3154 |   -3.02 1912 |  Samford
2017  Adam Oumiddoch            =  -0.46      112  |   +0.50 1126 |   -0.95 2695 |   +4.38 1163 |  Villanova
2018  Spence Wewe               =  -0.46      138  |   -0.19 1907 |   -0.27 2018 |  -10.29 2561 |  Hofstra
2019  Jaiden Haynes             =  -0.46      301  |   -0.55 2288 |   +0.08 1561 |   -3.94 2000 |  Youngstown St.
2020  Julius Clark              =  -0.46       98  |   -0.85 2572 |   +0.38 1173 |  -11.51 2642 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Andrew Ball               =  -0.46      151  |   +0.26 1371 |   -0.73 2499 |   -0.69 1657 |  Richmond
2022  Chancellor Perkins        =  -0.46      101  |   -0.29 2023 |   -0.17 1882 |   -7.92 2355 |  Grambling
2023  Gabe Cupps                =  -0.46      194  |   -0.05 1744 |   -0.41 2187 |   +2.24 1387 |  UIC
2024  Eian Elmer                =  -0.46      189  |   -0.72 2472 |   +0.26 1321 |   +3.18 1292 |  Wisconsin
2025  DJ Hubbard                =  -0.46      279  |   -1.01 2713 |   +0.55 1001 |   -2.18 1818 |  Charleston So.
2026  Sasha Savkov              =  -0.47      234  |   -0.55 2303 |   +0.09 1556 |   +0.27 1564 |  UT Martin
2027  Trevor Polite             =  -0.47      146  |   +1.36  446 |   -1.83 3170 |   -2.21 1824 |  NIU
2028  Dayton Forsythe           =  -0.47      120  |   -0.22 1934 |   -0.25 1997 |   +3.58 1242 |  Oklahoma
2029  Ricky Liburd              =  -0.47      175  |   -0.15 1853 |   -0.32 2084 |   +3.19 1289 |  Michigan
2030  Colin Smith               =  -0.47      138  |   -0.86 2586 |   +0.39 1172 |   -4.07 2011 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  David Fuchs               =  -0.48      159  |   -0.61 2365 |   +0.14 1494 |   +0.69 1525 |  Clemson
2032  Jordyn Buchanan           =  -0.48      152  |   -0.51 2266 |   +0.04 1622 |   -0.79 1670 |  East Carolina
2033  Amari McCottry            =  -0.48      269  |   -1.27 2905 |   +0.79  744 |   +3.70 1228 |  Saint Louis
2034  Duce Paschal              =  -0.48      140  |   -1.14 2811 |   +0.66  860 |   -1.73 1776 |  Indiana St.
2035  Logan Woods               =  -0.48      344  |   +0.71  925 |   -1.18 2877 |   -4.17 2022 |  Niagara
2036  Jonny Jordan Jr.          =  -0.48      215  |   -0.31 2046 |   -0.17 1885 |   -7.04 2282 |  Omaha
2037  Tyler Lundblade           =  -0.48      194  |   -1.28 2917 |   +0.80  729 |   +5.78 1051 |  Tennessee
2038  Daniel Rouzan             =  -0.48      137  |   +0.27 1360 |   -0.75 2518 |  -14.17 2822 |  Bethune-Cookman
2039  Ismail Habib              =  -0.48      270  |   -0.34 2092 |   -0.14 1851 |  -10.25 2555 |  UIW
2040  Josh Lowe                 =  -0.48      188  |   -0.07 1766 |   -0.41 2191 |   -9.47 2487 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Marcus Eaves              =  -0.48      148  |   +0.90  778 |   -1.38 2998 |  -11.46 2634 |  Southeast Mo. St.
2042  Alex Cotton               =  -0.48      236  |   -1.10 2783 |   +0.61  919 |   -1.48 1736 |  Howard
2043  KK Robinson               =  -0.49      112  |   -0.54 2280 |   +0.05 1604 |   -8.60 2406 |  New Mexico St.
2044  MJ Thomas                 =  -0.49      140  |   +0.11 1547 |   -0.60 2376 |   -3.31 1941 |  UNLV
2045  Gavin Lowe                =  -0.49      261  |   +0.23 1406 |   -0.72 2487 |  -10.79 2588 |  Weber St.
2046  Rickey Ballard            =  -0.49      224  |   +0.78  864 |   -1.27 2931 |   -6.36 2207 |  Queens (NC)
2047  Kwame Evans Jr.           =  -0.49      176  |   -0.99 2700 |   +0.51 1037 |   +1.82 1421 |  Villanova
2048  Gasper Skorjanc           =  -0.49      246  |   -1.52 3044 |   +1.04  544 |   -8.91 2439 |  East Texas A&M
2049  Jeremiah Quigley          =  -0.49      293  |   -0.41 2154 |   -0.08 1775 |   -2.10 1812 |  Binghamton
2050  Noah Treadwell            =  -0.49      197  |   -0.85 2578 |   +0.36 1195 |   -5.70 2156 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Lucius Gibson-Savadel     =  -0.49      206  |   -0.76 2514 |   +0.27 1299 |  -19.77 3047 |  UMES
2052  Jyi Dawkins               =  -0.49      112  |   +0.15 1493 |   -0.65 2419 |   -8.33 2380 |  Wofford
2053  Rylan Parsley             =  -0.50      101  |   -0.05 1743 |   -0.45 2222 |   -2.81 1890 |  Fresno St.
2054  Randall Pettus II         =  -0.50      245  |   -0.28 2013 |   -0.22 1944 |   -6.09 2185 |  Elon
2055  Jacobe Whitted            =  -0.50      118  |   +0.00 1684 |   -0.50 2278 |  -11.07 2609 |  North Ala.
2056  Timotej Malovec           =  -0.50      157  |   +0.11 1546 |   -0.61 2386 |   -8.61 2408 |  Kansas St.
2057  Trey Campbell             =  -0.50      265  |   -0.58 2331 |   +0.09 1558 |   +0.45 1546 |  Utah
2058  TJ Coulter                =  -0.50      104  |   +0.21 1436 |   -0.71 2477 |   +3.13 1299 |  Nevada
2059  Drew Harris               =  -0.50      221  |   -0.67 2425 |   +0.17 1444 |   -1.46 1731 |  Howard
2060  Travis Perry              =  -0.50      117  |   -0.14 1850 |   -0.36 2126 |   +2.53 1351 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Alex Charlotin            =  -0.50       87  |   -0.67 2413 |   +0.16 1467 |   -5.05 2097 |  Marshall
2062  Josh Pickett              =  -0.51      224  |   -1.25 2892 |   +0.75  774 |   -9.83 2527 |  LIU
2063  Chase DeGraffenried       =  -0.51      164  |   -0.89 2605 |   +0.38 1179 |   -9.54 2497 |  Southern Utah
2064  Melakih Cunningham        =  -0.51      168  |   +0.51 1117 |   -1.02 2751 |   -5.58 2143 |  Missouri St.
2065  Eze Wali                  =  -0.51      183  |   -0.21 1932 |   -0.30 2055 |   -7.53 2325 |  West Florida
2066  Arterio Morris            =  -0.52      153  |   -0.83 2562 |   +0.32 1249 |   -6.78 2256 |  Tennessee St.
2067  Jaylen Robinson           =  -0.52      195  |   +0.01 1675 |   -0.52 2304 |   -1.77 1781 |  Sacred Heart
2068  Hudson Ward               =  -0.52      192  |   +0.69  946 |   -1.21 2893 |   -6.71 2247 |  Idaho
2069  Samu Adler                =  -0.52      188  |   -1.30 2924 |   +0.78  754 |   +4.89 1118 |  Butler
2070  Neo Avdalas               =  -0.52      100  |   +0.01 1674 |   -0.53 2305 |   +2.32 1381 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Christian Jones           =  -0.52      146  |   -0.33 2074 |   -0.19 1915 |   -5.71 2160 |  Long Beach St.
2072  David Bolden              =  -0.52      384  |   -0.68 2431 |   +0.16 1477 |  -11.25 2624 |  NJIT
2073  Christian Henry           =  -0.52      170  |   -0.31 2043 |   -0.22 1954 |   -4.29 2035 |  Kent St.
2074  Amari Owens               =  -0.53       76  |   -0.52 2274 |   -0.00 1675 |  -13.63 2791 |  Eastern Ky.
2075  Preston Vandermyde        =  -0.53      133  |   +0.06 1604 |   -0.59 2368 |  -13.31 2766 |  Utah Tech
2076  Anthony Smith lll         =  -0.53      283  |   +1.87  221 |   -2.40 3256 |   -7.49 2321 |  Winthrop
2077  Christian Nitu            =  -0.54      103  |   -0.14 1845 |   -0.40 2170 |   -0.77 1665 |  McNeese
2078  Hassan Washington         =  -0.54      131  |   -0.94 2646 |   +0.40 1157 |   -6.42 2212 |  Grambling
2079  Christian Williams        =  -0.54      212  |   +0.52 1107 |   -1.06 2786 |   -1.21 1709 |  Cal St. Fullerton
2080  Evan Morton               =  -0.54      193  |   -0.00 1691 |   -0.54 2311 |   -9.53 2495 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Darius Carr               =  -0.54       86  |   -0.24 1963 |   -0.31 2061 |   -6.37 2209 |  UTRGV
2082  Isaac Dye                 =  -0.54      189  |   +0.45 1168 |   -1.00 2731 |   -5.38 2124 |  Abilene Christian
2083  Trey Boyd III             =  -0.54       80  |   -0.57 2317 |   +0.03 1628 |  -12.42 2701 |  Hofstra
2084  Justin Moore              =  -0.55      258  |   -0.51 2267 |   -0.03 1716 |   -9.16 2461 |  Hofstra
2085  Desmond Bellot Jr         =  -0.55       80  |   -1.50 3032 |   +0.95  609 |   -2.95 1906 |  Fordham
2086  Alexander Lesburt Jr.     =  -0.55      314  |   -0.64 2386 |   +0.09 1553 |   -3.36 1946 |  Merrimack
2087  Binael Basil              =  -0.55      130  |   -1.06 2751 |   +0.51 1031 |   -7.97 2359 |  A&M-Corpus Christi
2088  Mason Blazer              =  -0.55      166  |   +0.21 1435 |   -0.76 2523 |   -0.75 1659 |  FIU
2089  Jared Taylor              =  -0.55      160  |   -1.53 3046 |   +0.98  583 |  -10.29 2560 |  Nicholls
2090  Chase Konieczny           =  -0.55      292  |   +0.89  785 |   -1.44 3028 |   -5.07 2100 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Filip Borovicanin         =  -0.55      260  |   -0.35 2104 |   -0.20 1922 |   +4.27 1178 |  Xavier
2092  Clen David Jacob Moore    =  -0.55      142  |   +0.24 1392 |   -0.79 2569 |   -4.39 2043 |  Merrimack
2093  JoJo Wallace              =  -0.55      153  |   -0.21 1933 |   -0.34 2102 |   -2.99 1908 |  Sacred Heart
2094  JaVar Daniel              =  -0.56       78  |   -0.40 2150 |   -0.15 1867 |   -7.75 2343 |  Tarleton St.
2095  Caleb Jones               =  -0.56      262  |   +2.19  139 |   -2.74 3273 |   -8.44 2388 |  Queens (NC)
2096  Edouard Benoit            =  -0.56      216  |   +0.41 1214 |   -0.97 2710 |   -1.36 1722 |  Lehigh
2097  Luke Susko                =  -0.56      146  |   +0.42 1210 |   -0.97 2714 |   -0.79 1671 |  Southern Ill.
2098  Mambourou Mara            =  -0.56      182  |   -0.06 1752 |   -0.50 2285 |   +0.68 1526 |  Houston Christian
2099  Seth Amunrud              =  -0.56       75  |   -0.95 2657 |   +0.39 1166 |   -5.33 2119 |  Montana St.
2100  Isaiah Langham            =  -0.56      200  |   +0.03 1644 |   -0.59 2367 |   -3.60 1966 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Stefan Marjanovic         =  -0.56      101  |   -0.86 2582 |   +0.30 1268 |  -12.61 2717 |  Monmouth
2102  Daniel Ogunyemi           =  -0.56      246  |   +0.02 1653 |   -0.59 2363 |   -6.59 2235 |  Yale
2103  Luke Flynn                =  -0.57      145  |   -0.03 1711 |   -0.54 2316 |  -12.69 2724 |  Wofford
2104  Sir Mohammed              =  -0.57       90  |   -0.67 2408 |   +0.10 1542 |   -6.69 2245 |  Penn
2105  Bo Aldridge               =  -0.57      232  |   +0.16 1489 |   -0.73 2500 |   -9.72 2512 |  East Texas A&M
2106  Lureon Walker             =  -0.57       74  |   -0.68 2429 |   +0.11 1527 |  -15.16 2868 |  Monmouth
2107  Bryce Cofield             =  -0.57      246  |   -0.99 2692 |   +0.41 1140 |   +0.37 1556 |  CSU Bakersfield
2108  Jordyn Kee                =  -0.57      101  |   -1.09 2779 |   +0.52 1023 |   -6.79 2258 |  Radford
2109  Dragos Lungu              =  -0.57      255  |   +0.34 1287 |   -0.92 2668 |   -1.48 1738 |  Fresno St.
2110  Alex Constanza            =  -0.58      142  |   +0.61 1018 |   -1.18 2879 |   -2.04 1806 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Chase Cormier             =  -0.58      192  |   -0.34 2086 |   -0.24 1979 |   -6.48 2225 |  The Citadel
2112  Quinton Perkins II        =  -0.58      264  |   +0.20 1452 |   -0.78 2543 |   -7.86 2351 |  Mercer
2113  Zoumana Traore            =  -0.58      232  |   -2.06 3206 |   +1.48  268 |   -6.81 2260 |  New Haven
2114  Melvin Bell Jr.           =  -0.58      291  |   +0.71  926 |   -1.29 2941 |   -5.45 2128 |  North Dakota St.
2115  Jadin Collins-Roberts     =  -0.59      273  |   -1.39 2982 |   +0.80  730 |   -2.60 1867 |  Marist
2116  David Simon               =  -0.59      119  |   -0.23 1954 |   -0.36 2125 |  -13.51 2782 |  West Ga.
2117  Timo George               =  -0.60      187  |   -0.30 2041 |   -0.29 2046 |   -6.48 2224 |  Portland
2118  Justin Burns              =  -0.60      132  |   -0.48 2244 |   -0.12 1832 |   -0.09 1597 |  Drake
2119  John Squire               =  -0.60      247  |   -0.67 2420 |   +0.07 1581 |   -0.39 1625 |  New Hampshire
2120  Rashund Washington Jr     =  -0.60      222  |   -0.22 1938 |   -0.39 2159 |   +2.15 1392 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Josiah Johnson            =  -0.61      167  |   -1.15 2824 |   +0.55 1000 |   -1.67 1765 |  UC Irvine
2122  Regimantas Ciunys         =  -0.61       89  |   -0.86 2583 |   +0.25 1343 |  -13.87 2803 |  UMBC
2123  Holden Pierre-Louis       =  -0.61       83  |   -0.98 2686 |   +0.37 1188 |  -12.08 2683 |  Quinnipiac
2124  Amar Amkou                =  -0.62      147  |   -1.18 2840 |   +0.57  974 |   -1.59 1752 |  North Texas
2125  Owen Mackay               =  -0.62      257  |   -0.28 2008 |   -0.34 2107 |   -9.54 2496 |  Utah Tech
2126  Bishop Boswell            =  -0.62      196  |   -0.85 2576 |   +0.23 1361 |   -0.64 1650 |  Maryland
2127  Miguel Allen              =  -0.63       77  |   -0.31 2047 |   -0.32 2079 |   -2.77 1885 |  Charlotte
2128  Jamar Livingston          =  -0.63      118  |   -1.20 2860 |   +0.58  961 |   -7.13 2289 |  Youngstown St.
2129  Declan Wucherpfennig      =  -0.63      255  |   -1.86 3164 |   +1.23  406 |   +2.31 1382 |  Fairfield
2130  Landon Williams           =  -0.63      174  |   -0.06 1757 |   -0.57 2348 |   -6.21 2194 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Zion Stanford             =  -0.63      266  |   -0.55 2301 |   -0.08 1772 |   +2.41 1365 |  Towson
2132  Vuk Boskovic              =  -0.63      197  |   -0.94 2649 |   +0.31 1257 |  -12.55 2712 |  Bethune-Cookman
2133  Josiah Sabino             =  -0.63      306  |   -0.03 1723 |   -0.60 2378 |   -6.93 2270 |  Manhattan
2134  Michelangelo Oberti       =  -0.63      234  |   +0.84  818 |   -1.47 3049 |   -1.69 1769 |  Boston U.
2135  Jaevian Alston            =  -0.63       99  |   -0.30 2030 |   -0.34 2101 |   -9.72 2513 |  Coastal Carolina
2136  Ryan Agarwal              =  -0.63      192  |   -0.68 2426 |   +0.04 1620 |   -1.03 1695 |  Loyola Chicago
2137  Dan Mukuna                =  -0.64      202  |   -0.54 2287 |   -0.09 1793 |   -7.00 2279 |  A&M-Corpus Christi
2138  Trevor Best               =  -0.64      258  |   -0.77 2516 |   +0.13 1502 |   +0.62 1534 |  East Carolina
2139  Caleb Walker              =  -0.64      303  |   +0.56 1072 |   -1.19 2885 |   -2.53 1860 |  Air Force
2140  Farouk Muntari            =  -0.64       87  |   -1.47 3017 |   +0.84  703 |   -5.62 2148 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Jordi Rodriguez-Stegemeij =  -0.64       71  |   -0.45 2202 |   -0.19 1906 |   -1.72 1773 |  Charlotte
2142  Quinn Costello            =  -0.64      213  |   +0.29 1339 |   -0.93 2678 |   +0.95 1497 |  Michigan
2143  Aidan Able                =  -0.64      287  |   -0.81 2546 |   +0.17 1446 |   -9.19 2465 |  UMBC
2144  Pharrel Payne             =  -0.64      261  |   +0.13 1523 |   -0.77 2536 |   +0.24 1567 |  Maryland
2145  Cheick Sylla              =  -0.64       91  |   -0.45 2209 |   -0.19 1904 |   -4.84 2082 |  Massachusetts
2146  Peter Kramer              =  -0.64      116  |   +0.42 1206 |   -1.06 2792 |   -3.21 1936 |  Lehigh
2147  Dennis Johnson III        =  -0.64      262  |   +0.77  875 |   -1.41 3013 |   -3.88 1996 |  Portland St.
2148  Josiah Lawson             =  -0.64      171  |   -0.58 2328 |   -0.06 1758 |   -0.47 1635 |  Howard
2149  Jaxon Richardson          =  -0.65      139  |   +0.20 1456 |   -0.84 2605 |   -0.26 1613 |  Alabama
2150  Zack Parks                =  -0.65      200  |   -0.31 2044 |   -0.34 2113 |   -2.86 1896 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Ethan Marten-Coney        =  -0.65       72  |   -0.62 2368 |   -0.04 1719 |  -14.82 2850 |  Bucknell
2152  Brandin Cummings          =  -0.65      128  |   +0.58 1057 |   -1.23 2909 |   -4.25 2030 |  Memphis
2153  Amire Robinson            =  -0.65       90  |   -0.09 1795 |   -0.56 2333 |   -8.77 2422 |  Oral Roberts
2154  PHOENIX.WOODSON           =  -0.65       82  |   -0.15 1862 |   -0.50 2281 |   -7.40 2313 |  New Mexico St.
2155  Jon Mani                  =  -0.66      215  |   -0.90 2617 |   +0.25 1340 |   -6.44 2217 |  UNC Greensboro
2156  Matt Mbole                =  -0.66       86  |   -1.20 2857 |   +0.55 1002 |   -1.38 1727 |  UAB
2157  Jacob Taylor              =  -0.66      307  |   -1.24 2875 |   +0.58  956 |   -2.21 1825 |  Charleston So.
2158  Brandon Stores Jr.        =  -0.66      243  |   -0.79 2532 |   +0.13 1501 |  -12.00 2678 |  NJIT
2159  Novak Manojlovic          =  -0.66      118  |   -0.58 2322 |   -0.09 1782 |   -9.79 2522 |  Manhattan
2160  Elijah Perkins            =  -0.66      142  |   -1.05 2746 |   +0.39 1168 |   -6.74 2253 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Cbo Newton                =  -0.66      103  |   -0.22 1939 |   -0.45 2224 |   -7.27 2300 |  Tennessee Tech
2162  Patrick McDonough         =  -0.67       84  |   -0.46 2226 |   -0.20 1927 |   -5.73 2162 |  Army West Point
2163  Kenyata Carbon            =  -0.67      136  |   +0.33 1307 |   -1.00 2729 |   -6.44 2215 |  Morehead St.
2164  Mathis Courbon            =  -0.67      102  |   -0.98 2687 |   +0.31 1252 |   +5.86 1044 |  Murray St.
2165  Jamari Phillips           =  -0.67      202  |   -0.73 2483 |   +0.06 1594 |   -4.08 2013 |  Washington St.
2166  Robbie Long III           =  -0.67      127  |   -0.70 2451 |   +0.03 1631 |  -11.36 2629 |  Loyola Maryland
2167  Willan Marie-Anais        =  -0.67      168  |   +0.13 1521 |   -0.80 2578 |   -5.70 2155 |  Abilene Christian
2168  Matai Baptiste            =  -0.67      168  |   +0.29 1342 |   -0.96 2700 |   -1.82 1784 |  Boston U.
2169  Sherman Weatherspoon IV   =  -0.67      112  |   -0.75 2501 |   +0.08 1571 |   -1.11 1702 |  Utah Valley
2170  Edir Ortiz                =  -0.67      162  |   +0.05 1612 |   -0.73 2495 |   -2.52 1857 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Kaiden Myers              =  -0.67       74  |   -0.33 2077 |   -0.34 2106 |   -6.00 2178 |  Rice
2172  Zion Sensley              =  -0.68      319  |   -0.22 1943 |   -0.45 2231 |   +1.64 1440 |  LMU (CA)
2173  Jason Singleton           =  -0.68      206  |   +0.10 1572 |   -0.78 2540 |   -8.58 2402 |  Harvard
2174  Caden Harris              =  -0.68      129  |   +0.12 1533 |   -0.80 2575 |  -15.66 2892 |  North Ala.
2175  Rollie Castineyra         =  -0.68       80  |   -1.20 2856 |   +0.52 1019 |   -5.25 2113 |  Massachusetts
2176  Carter Hopoi              =  -0.68      235  |   -0.62 2379 |   -0.05 1738 |   -0.18 1605 |  Valparaiso
2177  Elijah Saunders           =  -0.68      111  |   +0.01 1668 |   -0.69 2462 |   -2.87 1899 |  Providence
2178  Isaiah Carroll            =  -0.68      100  |   -0.80 2537 |   +0.11 1517 |   -5.99 2177 |  Penn
2179  Felipe Minzer             =  -0.69      220  |   -1.04 2731 |   +0.35 1209 |   -9.47 2486 |  Austin Peay
2180  Nick Jefferson            =  -0.69      242  |   +0.16 1485 |   -0.85 2615 |   -9.48 2489 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Alex Godley               =  -0.69      171  |   +0.60 1021 |   -1.29 2943 |   -9.86 2531 |  West Florida
2182  Parker Seithel            =  -0.69       97  |   -0.46 2223 |   -0.23 1964 |  -10.29 2559 |  Lindenwood
2183  Yvens Paul                =  -0.69      149  |   -0.67 2410 |   -0.03 1707 |  -11.77 2661 |  Eastern Ky.
2184  Steven Reynolds III       =  -0.69      166  |   -0.68 2427 |   -0.02 1700 |   -5.56 2139 |  California Baptist
2185  Raúl Villar               =  -0.70      213  |   -0.07 1765 |   -0.63 2403 |   -7.01 2281 |  Elon
2186  Robert Jennings           =  -0.70      108  |   -1.04 2732 |   +0.34 1218 |   -0.43 1627 |  Maryland
2187  Noah Amenhauser           =  -0.70      182  |   +0.66  967 |   -1.36 2978 |   -6.75 2254 |  Long Beach St.
2188  Zaxton King               =  -0.70      105  |   -0.98 2681 |   +0.28 1291 |   -4.57 2062 |  Illinois St.
2189  Vukasin Todorovic         =  -0.70       98  |   -1.14 2809 |   +0.44 1104 |   -6.46 2220 |  Niagara
2190  Emanuel Richards          =  -0.70      193  |   -0.75 2506 |   +0.05 1603 |   -1.03 1696 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Jayshayne Woodard         =  -0.70       77  |   -0.29 2021 |   -0.41 2188 |   -4.24 2029 |  East Carolina
2192  Adrame Diongue            =  -0.71      120  |   -0.86 2589 |   +0.15 1480 |   -9.96 2540 |  New Mexico St.
2193  Fredy-Salam Sylla         =  -0.71      180  |   -0.69 2440 |   -0.02 1701 |   -8.63 2410 |  Southern Ind.
2194  Zach Matulu               =  -0.71      219  |   +0.06 1606 |   -0.77 2535 |   -4.74 2074 |  UAlbany
2195  Kingston McKoy            =  -0.71      180  |   -0.91 2628 |   +0.20 1403 |   -3.34 1944 |  Colgate
2196  Owen Larson               =  -0.71      289  |   -0.86 2588 |   +0.15 1488 |   -1.72 1774 |  Drake
2197  Kenneth Francis Jr.       =  -0.71      110  |   +0.40 1222 |   -1.11 2834 |   -5.97 2175 |  Brown
2198  Gerlouis Tokody           =  -0.71       73  |   -0.70 2456 |   -0.01 1689 |  -22.52 3127 |  UMES
2199  Clayton Jewell            =  -0.71       93  |   -0.51 2263 |   -0.20 1925 |  -13.91 2809 |  Southeast Mo. St.
2200  DJ Shine                  =  -0.71      232  |   -0.40 2148 |   -0.31 2072 |   -8.06 2364 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Ethan Griffin             =  -0.71      111  |   -0.81 2548 |   +0.10 1535 |  -24.05 3149 |  Alcorn
2202  EJ Ryans                  =  -0.71      221  |   +0.50 1124 |   -1.21 2900 |   +0.44 1547 |  South Dakota St.
2203  Kayden Allen              =  -0.72      122  |   -0.15 1857 |   -0.57 2342 |   +0.42 1551 |  Georgia Tech
2204  Ben Brown                 =  -0.72      126  |   -0.95 2659 |   +0.24 1356 |   -1.59 1751 |  Dartmouth
2205  Troy Henderson            =  -0.72      105  |   -0.23 1951 |   -0.49 2273 |   +1.88 1414 |  Tennessee
2206  Jaden Newell              =  -0.72       94  |   +0.34 1285 |   -1.06 2798 |  -18.53 3021 |  Jacksonville
2207  Jalen Harper              =  -0.72       97  |   +0.11 1551 |   -0.83 2595 |   +5.82 1049 |  Rhode Island
2208  Sano Rutatika             =  -0.72      171  |   +0.41 1219 |   -1.13 2841 |   -9.33 2476 |  West Florida
2209  KJ Torbert                =  -0.72       94  |   +1.03  663 |   -1.75 3150 |   -5.01 2094 |  Bowling Green
2210  Evan Mahaffey             =  -0.72      202  |   -1.25 2890 |   +0.53 1016 |   +3.15 1296 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Filip Radaković           =  -0.72       79  |   -0.67 2414 |   -0.06 1741 |   +1.10 1483 |  Lamar University
2212  Max Iversen               =  -0.73      333  |   +1.31  477 |   -2.03 3210 |   -5.33 2118 |  North Dakota St.
2213  Torrey Brooks Jr          =  -0.73      141  |   -0.38 2132 |   -0.35 2120 |  -12.48 2708 |  Monmouth
2214  BB.WASHINGTON             =  -0.73      122  |   +0.22 1424 |   -0.94 2685 |   -7.00 2278 |  FGCU
2215  Nick Coval                =  -0.73      108  |   -1.39 2985 |   +0.66  861 |   +3.36 1269 |  Davidson
2216  Jaylan Ouwinga            =  -0.73      282  |   -0.88 2603 |   +0.15 1483 |   -4.39 2045 |  Toledo
2217  Dusan Eric                =  -0.73       77  |   -0.85 2573 |   +0.12 1516 |  -10.73 2584 |  Manhattan
2218  Aidan Losiewicz           =  -0.73      104  |   -0.10 1800 |   -0.63 2409 |  -11.08 2610 |  New Haven
2219  Josh Ojianwuna            =  -0.73      112  |   +0.18 1473 |   -0.91 2662 |   +1.96 1403 |  Ohio St.
2220  Julius Halaifonua         =  -0.74      217  |   +0.00 1683 |   -0.74 2503 |   +8.24  860 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Frank Oguche              =  -0.74      176  |   +0.04 1633 |   -0.78 2542 |   -0.06 1595 |  Charlotte
2222  Marcus Whitlock           =  -0.74      200  |   +0.37 1256 |   -1.11 2832 |   -4.18 2023 |  Middle Tenn.
2223  Antoine Almuttar          =  -0.74      200  |   -0.03 1717 |   -0.71 2478 |   -9.78 2521 |  Northwestern St.
2224  Anderson Diaz             =  -0.74      142  |   -0.18 1895 |   -0.55 2328 |   -1.75 1778 |  Alabama
2225  Jordan Ellerbee           =  -0.74      161  |   -1.26 2898 |   +0.52 1020 |   +3.42 1261 |  Butler
2226  Rickey Bradley            =  -0.74      281  |   -0.66 2401 |   -0.08 1780 |   -1.73 1775 |  VMI
2227  Osiris Grady              =  -0.74      169  |   -1.01 2712 |   +0.27 1303 |  -10.88 2595 |  Sacramento St.
2228  Chad Moodie               =  -0.74      215  |   -0.24 1969 |   -0.50 2284 |   -4.27 2031 |  App State
2229  Yakhya Diop               =  -0.74      204  |   -1.15 2816 |   +0.40 1155 |   -5.89 2174 |  Mount St. Mary's
2230  Hamoudy Mashhour          =  -0.74      147  |   +0.22 1413 |   -0.97 2711 |  -17.18 2963 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Markus Pastorcic-Straun   =  -0.74      140  |   +0.39 1232 |   -1.13 2846 |   -3.52 1961 |  IU Indy
2232  Trey Lewis                =  -0.75      204  |   +0.13 1529 |   -0.87 2631 |   -9.17 2462 |  Ball St.
2233  Amani Lyles               =  -0.75      100  |   -0.73 2489 |   -0.01 1696 |   +3.58 1243 |  Cincinnati
2234  Mooda Gittens             =  -0.75      107  |   +0.19 1462 |   -0.93 2679 |   -8.72 2415 |  Sacred Heart
2235  Jaylen Hunter-Coleman     =  -0.75       75  |   -0.24 1972 |   -0.51 2286 |   -3.54 1964 |  San Francisco
2236  JJ Kelly                  =  -0.75      217  |   -0.47 2240 |   -0.27 2023 |   -2.74 1882 |  UTSA
2237  Xavier Booker             =  -0.75      147  |   -0.08 1785 |   -0.67 2441 |   +4.35 1167 |  UCLA
2238  Christian Gibson          =  -0.75      252  |   +0.89  788 |   -1.64 3113 |  -10.04 2546 |  Utah Tech
2239  Michael Parrotta          =  -0.75      120  |   -0.53 2276 |   -0.22 1955 |   -7.62 2334 |  Quinnipiac
2240  Aleix Sempere             =  -0.75      128  |   -0.70 2450 |   -0.06 1745 |   -9.07 2449 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Justin Menard             =  -0.76      215  |   +0.04 1637 |   -0.79 2570 |   -2.68 1874 |  Colorado St.
2242  Elijah Garner             =  -0.76      200  |   +0.10 1576 |   -0.85 2616 |   -9.39 2478 |  Idaho St.
2243  Deuce Drake               =  -0.76      114  |   +0.53 1098 |   -1.28 2939 |   -6.11 2188 |  Temple
2244  Xavier Thomas             =  -0.76      239  |   -2.03 3203 |   +1.27  380 |   -8.18 2372 |  Saint Peter's
2245  Malik Olafioye            =  -0.76      137  |   -0.62 2373 |   -0.14 1856 |  -11.48 2637 |  Chicago St.
2246  Brandon Rechsteiner       =  -0.76      293  |   -0.30 2042 |   -0.46 2235 |   -6.22 2195 |  Kansas St.
2247  Kerrington Kiel           =  -0.76      256  |   -0.09 1797 |   -0.67 2442 |   -6.51 2228 |  Troy
2248  Bryson Wheatfall          =  -0.76       80  |   -1.05 2744 |   +0.29 1278 |  -12.46 2705 |  A&M-Corpus Christi
2249  Duran Parish              =  -0.77       71  |   -1.34 2952 |   +0.58  962 |  -25.00 3171 |  Southern U.
2250  Cameron Ward              =  -0.77      163  |   +0.35 1280 |   -1.12 2835 |   +6.17 1021 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Chris Mubiru              =  -0.77      222  |   +0.81  841 |   -1.58 3090 |   -0.08 1596 |  Houston Christian
2252  De'Vion Lavergne          =  -0.77      198  |   -0.82 2550 |   +0.05 1609 |   -9.11 2457 |  Louisiana
2253  Trevor Roe                =  -0.77      312  |   -0.75 2502 |   -0.02 1706 |  -10.26 2556 |  Le Moyne
2254  Langston Hackworth        =  -0.78       75  |   -0.43 2179 |   -0.34 2112 |  -14.44 2835 |  Presbyterian
2255  Gabrielius Jokubauskas    =  -0.78      138  |   +0.13 1519 |   -0.91 2655 |   -9.50 2491 |  Northern Ky.
2256  Keyon Kensie Jr.          =  -0.78       81  |   -0.19 1905 |   -0.59 2364 |   -3.80 1988 |  Nevada
2257  Jayden Williams           =  -0.78      176  |   -0.32 2063 |   -0.46 2237 |   -4.21 2026 |  Ga. Southern
2258  Jack Smiley               =  -0.78      237  |   -0.34 2080 |   -0.44 2221 |   -3.36 1945 |  Belmont
2259  Kaan Onat                 =  -0.78      160  |   -0.66 2405 |   -0.12 1826 |   -2.16 1817 |  UT Martin
2260  Ray Adams                 =  -0.79      116  |   +0.11 1554 |   -0.89 2642 |   +3.57 1244 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Donovan Rakotonanahary    =  -0.79      185  |   -0.36 2113 |   -0.43 2199 |   -7.52 2323 |  Northern Ky.
2262  Maguire Mitchell          =  -0.79      250  |   -1.17 2835 |   +0.38 1178 |   -2.88 1900 |  Indiana St.
2263  Matthew Hampton           =  -0.79      255  |   -0.34 2087 |   -0.45 2233 |   +0.53 1539 |  Chattanooga
2264  Davis Molnar              =  -0.79       74  |   -1.82 3152 |   +1.02  550 |   -1.67 1764 |  Furman
2265  Karon Boyd                =  -0.80      304  |   -0.63 2385 |   -0.16 1877 |   -7.17 2294 |  Mercer
2266  Brandon McCreesh          =  -0.80      269  |   -1.01 2714 |   +0.21 1380 |  -12.81 2734 |  UIW
2267  Samuel Obenjo             =  -0.80      204  |   -1.01 2710 |   +0.21 1386 |  -13.11 2753 |  Robert Morris
2268  Jose Roberto Tanchyn      =  -0.80      166  |   -0.47 2236 |   -0.33 2091 |   +0.73 1521 |  San Diego
2269  Thomas Batties II         =  -0.80      288  |   -1.60 3078 |   +0.80  735 |   -9.30 2471 |  Harvard
2270  Armonii Benjamin          =  -0.80       87  |   -0.67 2411 |   -0.14 1847 |  -25.65 3186 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Ryan Curry                =  -0.80      324  |   -0.25 1986 |   -0.55 2324 |   -4.28 2033 |  Army West Point
2272  Andre Mills               =  -0.81      197  |   -0.16 1866 |   -0.65 2422 |   +2.21 1388 |  Maryland
2273  Izaiah Day                =  -0.81      110  |   +0.85  811 |   -1.66 3123 |  -13.27 2764 |  Morehead St.
2274  Larry Hughes II           =  -0.81      184  |   -1.07 2761 |   +0.26 1314 |  -11.11 2612 |  Sacramento St.
2275  Mihailo Stijovic          =  -0.81       94  |   -1.30 2923 |   +0.49 1057 |  -19.92 3050 |  Florida A&M
2276  Isaiah Coleman            =  -0.81      160  |   +0.64  989 |   -1.45 3035 |   -1.68 1766 |  UTSA
2277  Matthew Zobrist           =  -0.81      133  |   -0.31 2055 |   -0.50 2276 |   -4.60 2064 |  Belmont
2278  Jordan Stiemke            =  -0.81      309  |   -0.15 1854 |   -0.66 2434 |   -6.05 2184 |  Jacksonville St.
2279  Junior Sileu              =  -0.81       80  |   -1.03 2724 |   +0.22 1375 |  -16.38 2931 |  Nicholls
2280  Kevin Kearney             =  -0.81      130  |   -0.02 1708 |   -0.79 2563 |  -11.69 2659 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Evan Haywood              =  -0.81      241  |   +0.42 1204 |   -1.23 2912 |   -1.46 1732 |  Pepperdine
2282  Afan Trnka                =  -0.81      229  |   -1.04 2735 |   +0.23 1363 |   -9.08 2450 |  Southern Ind.
2283  Ray Cuevas                =  -0.82      207  |   -2.20 3225 |   +1.38  327 |   -4.92 2086 |  Brown
2284  Joey Hart                 =  -0.82       69  |   -0.37 2118 |   -0.45 2228 |  -16.98 2955 |  Ball St.
2285  Aaron Womack III          =  -0.82      173  |   -0.50 2256 |   -0.32 2075 |  -15.12 2866 |  Milwaukee
2286  Derek Edmond              =  -0.82      299  |   -1.46 3011 |   +0.64  888 |   -6.02 2181 |  USC Upstate
2287  Kameron Tinsley           =  -0.82      243  |   +0.22 1422 |   -1.04 2767 |   -1.28 1717 |  IU Indy
2288  Mykolaus Ivanauskas       =  -0.82      112  |   -0.43 2178 |   -0.39 2164 |   -2.20 1821 |  NIU
2289  Jack Riley                =  -0.82      278  |   -0.36 2110 |   -0.46 2241 |   -8.56 2400 |  Western Ill.
2290  Donovan Oday              =  -0.83      305  |   +0.93  737 |   -1.76 3152 |   -5.30 2117 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Mason Watkins             =  -0.84      223  |   -1.75 3125 |   +0.91  631 |  -10.58 2572 |  North Florida
2292  Misha Bednostin           =  -0.84      110  |   -0.82 2551 |   -0.02 1698 |   -9.77 2518 |  Lafayette
2293  Justus McNair             =  -0.84      200  |   -0.18 1888 |   -0.66 2437 |   -1.98 1796 |  Valparaiso
2294  Keyshawn Mitchell         =  -0.84      260  |   -0.71 2462 |   -0.14 1845 |   -3.53 1963 |  Iona
2295  Rashawn Inglemon          =  -0.84      285  |   +1.16  568 |   -2.01 3205 |   -3.13 1927 |  Campbell
2296  Taj Walters               =  -0.85      146  |   +0.10 1563 |   -0.95 2690 |   -9.56 2500 |  Little Rock
2297  Cameron Hiatt             =  -0.85      177  |   -0.05 1748 |   -0.79 2565 |   -7.12 2286 |  Dartmouth
2298  Will Occomy               =  -0.85       74  |   -1.91 3177 |   +1.06  519 |  -13.82 2800 |  Robert Morris
2299  Lucas Hobin               =  -0.85      272  |   +0.76  876 |   -1.61 3103 |   -2.87 1898 |  Air Force
2300  Clayton Everett, Jr       =  -0.86       87  |   -0.81 2543 |   -0.04 1729 |   -9.62 2504 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Tomas Valentiny           =  -0.86       90  |   -0.83 2561 |   -0.02 1704 |   +0.00 1590 |  Stony Brook
2302  Nicholas Errica           =  -0.86       72  |   -0.55 2293 |   -0.31 2067 |  -11.56 2649 |  Charleston So.
2303  Erik Taylor               =  -0.86      159  |   -0.22 1937 |   -0.64 2411 |  -10.64 2574 |  Presbyterian
2304  Mason Nicholson           =  -0.86      105  |   -0.25 1977 |   -0.61 2390 |   -3.67 1973 |  Georgia St.
2305  Jamari Piercy             =  -0.86      182  |   -1.48 3023 |   +0.62  909 |  -15.39 2878 |  Coppin St.
2306  Redd Thompson Jr.         =  -0.86      302  |   -0.46 2212 |   -0.41 2180 |   -6.89 2268 |  Mount St. Mary's
2307  Isaac Taveras             =  -0.86      282  |   -1.73 3116 |   +0.87  678 |   -5.27 2115 |  Southern Miss.
2308  KaiMani Murdock           =  -0.86      133  |   -1.54 3052 |   +0.68  844 |   -8.03 2362 |  Lafayette
2309  Dom Aekins                =  -0.86      260  |   -0.80 2536 |   -0.06 1759 |   -4.75 2076 |  Youngstown St.
2310  Babacar Sane              =  -0.87       99  |   -0.23 1958 |   -0.63 2407 |   +4.16 1188 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Isaiah Rogers             =  -0.87      133  |   -0.86 2584 |   -0.01 1687 |   +3.61 1237 |  Stanford
2312  Travis Torain             =  -0.87      287  |   +0.47 1156 |   -1.33 2958 |   -8.50 2391 |  FDU
2313  DJ Daniel                 =  -0.87      123  |   -0.18 1889 |   -0.68 2458 |  -11.21 2622 |  Gardner-Webb
2314  Darius Kane               =  -0.87      204  |   -0.67 2418 |   -0.20 1923 |  -11.18 2620 |  N.C. Central
2315  Austin Goode              =  -0.87      160  |   -1.08 2768 |   +0.21 1387 |  -12.89 2742 |  Cal Poly
2316  Junseok Yeo               =  -0.87      225  |   -1.67 3096 |   +0.79  743 |   +6.77  960 |  Seattle U
2317  Casmir Chavis             =  -0.87      271  |   -1.44 3003 |   +0.57  968 |   -0.60 1647 |  North Texas
2318  Joven Dulay               =  -0.87      104  |   +0.82  834 |   -1.69 3133 |  -11.81 2664 |  Idaho St.
2319  Augusto Cassia            =  -0.88      202  |   -1.81 3150 |   +0.93  616 |   +1.96 1402 |  UTEP
2320  Wyatt Triestman           =  -0.88      133  |   -1.27 2907 |   +0.39 1165 |   -7.22 2296 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Joseph Hunter             =  -0.88      125  |   -0.25 1988 |   -0.62 2399 |  -21.14 3090 |  Southern U.
2322  Bencao Vungo              =  -0.88      277  |   -0.56 2308 |   -0.32 2076 |  -18.33 3011 |  Texas Southern
2323  Thomas Ndong              =  -0.88       92  |   -0.37 2122 |   -0.51 2288 |   +1.88 1415 |  Saint Mary's (CA)
2324  Doyel Cockrill III        =  -0.88      243  |   -0.72 2478 |   -0.15 1870 |   -9.88 2534 |  Nicholls
2325  Tarik Fadel Mula          =  -0.88       74  |   -0.94 2651 |   +0.06 1588 |   -7.11 2285 |  IU Indy
2326  Justas Stonkus            =  -0.88      231  |   -0.26 1997 |   -0.62 2391 |   -3.81 1990 |  California Baptist
2327  Jaiun Simon               =  -0.88       96  |   -0.88 2599 |   -0.00 1678 |   +0.44 1548 |  Dayton
2328  Josh Smith                =  -0.88      120  |   -0.40 2146 |   -0.48 2261 |   -2.42 1844 |  Duquesne
2329  Jaylin Craine             =  -0.88       85  |   -1.31 2936 |   +0.43 1123 |  -26.72 3203 |  Alcorn
2330  Felipe Patino             =  -0.89      166  |   -1.06 2756 |   +0.18 1432 |  -11.74 2660 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Louis Bond                =  -0.89      336  |   +0.62 1008 |   -1.51 3063 |   -2.69 1875 |  Northeastern
2332  Trent Middleton Jr.       =  -0.89      110  |   -0.69 2442 |   -0.20 1919 |   -8.73 2416 |  Louisiana
2333  Ma'Shy Hill               =  -0.89       71  |   -0.93 2645 |   +0.04 1619 |  -12.89 2741 |  Jacksonville St.
2334  AJ Patterson              =  -0.89      132  |   -0.33 2071 |   -0.56 2337 |   -6.38 2210 |  Air Force
2335  Xinyi Li                  =  -0.89       85  |   -0.15 1863 |   -0.73 2502 |  -17.01 2957 |  LIU
2336  Stephaun Walker           =  -0.89      219  |   -0.81 2541 |   -0.08 1776 |   -4.61 2065 |  Alabama A&M
2337  Nasir Mann                =  -0.89      348  |   +1.30  483 |   -2.19 3236 |   -6.64 2238 |  Queens (NC)
2338  Brennan Miller            =  -0.89      193  |   -0.11 1807 |   -0.78 2550 |   -9.31 2474 |  SIUE
2339  Kelvin Amoako             =  -0.89      201  |   -0.58 2325 |   -0.31 2068 |   -5.47 2130 |  Youngstown St.
2340  Miikka Muurinen           =  -0.89      165  |   -0.23 1956 |   -0.66 2429 |   +4.31 1172 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Clem Edomwonyin           =  -0.89      147  |   -0.59 2342 |   -0.30 2058 |   -6.82 2261 |  Drexel
2342  Andrew Alia               =  -0.89      235  |   +0.20 1449 |   -1.09 2819 |   -3.15 1929 |  Drake
2343  Jayden Cooper             =  -0.89      153  |   -1.55 3056 |   +0.66  869 |   -6.53 2231 |  ETSU
2344  Isaiah Kalala             =  -0.89       86  |   -1.32 2941 |   +0.43 1118 |   -8.81 2427 |  Longwood
2345  Luke Hunger               =  -0.89      173  |   +0.32 1316 |   -1.21 2897 |   +3.01 1314 |  Boston College
2346  Erik Oliver-Bush          =  -0.90      224  |   -2.45 3250 |   +1.56  242 |   -2.14 1815 |  New Hampshire
2347  Mason Fuentes             =  -0.90       74  |   -0.75 2498 |   -0.15 1865 |  -24.35 3156 |  Stetson
2348  Kilian Brockhoff          =  -0.90      105  |   -0.74 2494 |   -0.16 1874 |   -5.35 2122 |  Eastern Mich.
2349  Davion Cunningham         =  -0.90      118  |   +0.04 1628 |   -0.94 2683 |  -10.67 2578 |  Morehead St.
2350  Brian Amuneke             =  -0.90      263  |   +0.93  739 |   -1.83 3171 |   -2.30 1834 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Ben Ndour                 =  -0.90      222  |   -2.08 3208 |   +1.18  439 |  -17.52 2975 |  Florida A&M
2352  Brendan Martin            =  -0.90       70  |   -1.02 2723 |   +0.12 1511 |   -8.53 2399 |  Air Force
2353  Justin Payne              =  -0.91       92  |   -0.63 2380 |   -0.28 2035 |  -15.75 2894 |  Morehead St.
2354  PJ Farmer                 =  -0.91      153  |   +0.98  694 |   -1.89 3184 |  -12.47 2707 |  Southeast Mo. St.
2355  David Jevtic              =  -0.91      261  |   +0.43 1192 |   -1.34 2963 |   -8.93 2443 |  FDU
2356  Yohandry Ortiz            =  -0.91      147  |   +0.10 1565 |   -1.02 2752 |  -14.67 2845 |  LSU New Orleans
2357  Ian Imegwu                =  -0.92      100  |   -0.42 2168 |   -0.49 2274 |   -6.33 2205 |  Cornell
2358  Logan Rodriguez           =  -0.92       80  |   -1.89 3167 |   +0.97  593 |  -12.05 2681 |  Marist
2359  Davis Kern                =  -0.92      191  |   -0.21 1925 |   -0.72 2485 |   -0.46 1633 |  South Dakota St.
2360  Chace Watley              =  -0.92      313  |   -0.01 1704 |   -0.91 2653 |   -7.35 2307 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Chiante Tramble           =  -0.93       90  |   -0.26 1996 |   -0.66 2439 |   -9.95 2538 |  Northern Colo.
2362  Ebo Wilson                =  -0.93       70  |   -0.73 2485 |   -0.20 1924 |  -22.96 3139 |  Jackson St.
2363  Carson Schwieger          =  -0.93      166  |   -0.66 2407 |   -0.27 2015 |   -2.21 1823 |  Tulane
2364  Dwayne Wimbley, Jr.       =  -0.93      251  |   -1.53 3045 |   +0.59  942 |   -2.46 1849 |  Massachusetts
2365  Will Davies               =  -0.93      324  |   +1.07  628 |   -2.00 3204 |   -5.81 2166 |  Vermont
2366  Zyree Collins             =  -0.93      256  |   -1.00 2707 |   +0.07 1579 |   -9.38 2477 |  Austin Peay
2367  Max Garcia-Plata          =  -0.93       96  |   -0.61 2358 |   -0.33 2086 |  -18.02 2996 |  UIW
2368  Ethan Sage                =  -0.93      154  |   +0.05 1623 |   -0.98 2721 |   -3.53 1962 |  Belmont
2369  Devin Brown               =  -0.94      112  |   -0.95 2660 |   +0.02 1645 |   -8.91 2440 |  Alabama A&M
2370  Bryan Ndjonga             =  -0.94      192  |   -0.71 2457 |   -0.23 1970 |   +0.81 1510 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Veniamin Abosi            =  -0.94      150  |   -1.85 3161 |   +0.91  630 |   -1.61 1755 |  UC Davis
2372  Josiah Davis              =  -0.94      225  |   -0.85 2579 |   -0.09 1784 |   -5.14 2108 |  CSUN
2373  TJ.COPE                   =  -0.94      183  |   -0.94 2648 |   -0.00 1676 |   -9.40 2479 |  Tarleton St.
2374  T.J. Caldwell             =  -0.94      193  |   +0.44 1179 |   -1.38 3000 |   -1.12 1703 |  UAB
2375  Victor Yimga Moukouri     =  -0.95      124  |   -0.24 1971 |   -0.71 2473 |   -8.48 2390 |  Abilene Christian
2376  Jalik Dunkley             =  -0.95      209  |   -0.69 2441 |   -0.26 2003 |  -11.83 2668 |  Robert Morris
2377  Qadir Martin              =  -0.95      133  |   -0.02 1705 |   -0.93 2680 |   -2.04 1807 |  Fairfield
2378  Teshaun Steele            =  -0.95      275  |   -1.37 2968 |   +0.42 1136 |   -7.44 2316 |  New Haven
2379  Makhai Valentine          =  -0.95      186  |   -0.83 2557 |   -0.13 1834 |   +5.16 1100 |  George Mason
2380  Julius King, Jr.          =  -0.95       70  |   -0.08 1777 |   -0.88 2635 |  -14.36 2831 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Hassan Koureissi          =  -0.95      176  |   -1.56 3063 |   +0.61  925 |   -0.92 1685 |  Fordham
2382  Marcus Banks              =  -0.95      234  |   -0.04 1736 |   -0.91 2659 |   -6.59 2236 |  The Citadel
2383  Da'Mori Lytch             =  -0.95      150  |   +0.11 1544 |   -1.07 2803 |   -6.09 2186 |  App State
2384  Ross Candelino            =  -0.96      295  |   +0.49 1136 |   -1.44 3032 |   -2.68 1872 |  Fresno St.
2385  Caden Diggs               =  -0.96      107  |   +0.26 1380 |   -1.21 2896 |  -10.87 2593 |  Troy
2386  Mike White                =  -0.96      148  |   +0.19 1459 |   -1.15 2856 |  -17.86 2990 |  ULM
2387  Akbar Waheed III          =  -0.96       74  |   -1.19 2851 |   +0.23 1360 |   -2.70 1877 |  St. Bonaventure
2388  Elijah Hayeems            =  -0.96       86  |   -1.30 2926 |   +0.34 1225 |   -7.15 2290 |  Bryant
2389  Kyler D'Augustino         =  -0.96      109  |   -1.22 2868 |   +0.26 1323 |   -4.01 2005 |  Ohio
2390  Jacob Hogarth             =  -0.96      125  |   -0.86 2591 |   -0.10 1806 |   -4.09 2015 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  DeAndre Lewis             =  -0.97      130  |   -0.12 1815 |   -0.85 2613 |   -3.66 1972 |  Purdue Fort Wayne
2392  Xavier Shegog             =  -0.97       76  |   -1.37 2967 |   +0.40 1154 |  -17.17 2962 |  West Ga.
2393  Eli DeLaurier             =  -0.97      130  |   -0.03 1718 |   -0.94 2681 |   -3.69 1978 |  East Carolina
2394  Desmond Williams          =  -0.97       84  |   -0.58 2323 |   -0.39 2168 |   -4.54 2057 |  South Alabama
2395  Davis Bynum               =  -0.98      113  |   -0.60 2356 |   -0.37 2143 |  -22.34 3122 |  Prairie View
2396  AJ Dixon                  =  -0.98       82  |   -0.59 2347 |   -0.38 2155 |   -6.86 2263 |  Utah Valley
2397  Leo Beath                 =  -0.98      237  |   -0.12 1828 |   -0.85 2619 |   -6.43 2214 |  UC San Diego
2398  Andrew Hilman             =  -0.98      209  |   -0.31 2048 |   -0.67 2445 |   +0.32 1561 |  San Francisco
2399  Isaiah Brown              =  -0.98       90  |   +0.12 1532 |   -1.10 2827 |  -16.50 2936 |  North Florida
2400  Trey Miller               =  -0.98      126  |   -0.72 2470 |   -0.26 2004 |  -15.87 2902 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Matheo Coffi              =  -0.98      290  |   -0.91 2626 |   -0.07 1763 |  -11.58 2650 |  NJIT
2402  Jordan Brathwaite         =  -0.98      267  |   -0.79 2531 |   -0.20 1917 |   -8.39 2383 |  Yale
2403  DeShawn Gory              =  -0.98      291  |   -0.22 1936 |   -0.77 2531 |  +10.59  688 |  Oregon St.
2404  Kaidon Rayfield           =  -0.99      142  |   -1.31 2935 |   +0.32 1239 |  -11.56 2648 |  Northern Colo.
2405  Robert Cowherd            =  -0.99      166  |   +0.21 1433 |   -1.20 2888 |  -17.34 2965 |  ULM
2406  Peyton Heiss              =  -0.99      190  |   -1.00 2703 |   +0.01 1657 |   -2.31 1835 |  IU Indy
2407  Ian Smikle                =  -0.99      116  |   +0.09 1583 |   -1.08 2809 |  -12.25 2691 |  UNI
2408  Jalen Haynes              =  -1.00      117  |   -0.77 2523 |   -0.23 1961 |   -2.83 1892 |  Dayton
2409  Ryan Bewley               =  -1.00      130  |   -0.99 2690 |   -0.02 1697 |  -15.02 2857 |  LIU
2410  Bennett Basich            =  -1.00      146  |   -1.17 2836 |   +0.17 1451 |   -3.83 1992 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Peyton White              =  -1.00      173  |   -0.15 1864 |   -0.85 2614 |   +1.21 1476 |  Nevada
2412  Ore Odutayo               =  -1.00      270  |   -1.01 2715 |   +0.01 1659 |   -3.70 1980 |  Iona
2413  Cristian Sanon            =  -1.00      232  |   -1.06 2753 |   +0.06 1597 |  -10.69 2581 |  N.C. Central
2414  ArDarius Grayson          =  -1.01      221  |   +0.38 1245 |   -1.38 3003 |  -13.18 2757 |  Weber St.
2415  Dylan Faulkner            =  -1.01      259  |   +0.62 1006 |   -1.63 3112 |   +1.05 1490 |  Clemson
2416  Dalen Davis               =  -1.01      151  |   -1.46 3014 |   +0.45 1093 |   -5.56 2140 |  Princeton
2417  Charles Barnes            =  -1.01      160  |   -0.26 1994 |   -0.75 2513 |   -8.28 2375 |  UNC Greensboro
2418  Jotham Nweke              =  -1.01      108  |   -0.19 1910 |   -0.81 2591 |   -0.58 1645 |  Old Dominion
2419  Tarris Bouie              =  -1.01      100  |   -0.77 2518 |   -0.25 1985 |   -2.02 1803 |  Alabama
2420  Samuel Shoptaw            =  -1.01      152  |   -0.45 2211 |   -0.56 2336 |   -1.80 1783 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Uchenna Amene             =  -1.02       79  |   -0.75 2503 |   -0.27 2014 |  -11.31 2626 |  Central Mich.
2422  Aiden Derkack             =  -1.02      297  |   -0.58 2335 |   -0.43 2205 |   +1.80 1424 |  Dayton
2423  Ras Elijah Godbolt        =  -1.02      128  |   -1.29 2920 |   +0.27 1297 |  -12.48 2709 |  FDU
2424  Abdoulaye Fall            =  -1.02      185  |   -1.78 3138 |   +0.76  766 |   -7.31 2303 |  UAlbany
2425  Anthony Finkley           =  -1.03      211  |   -0.41 2163 |   -0.61 2389 |   -3.96 2002 |  La Salle
2426  Taison Chatman            =  -1.03      176  |   -0.64 2388 |   -0.39 2161 |   -2.52 1858 |  Utah
2427  Mac Wrecke                =  -1.03       81  |   -1.93 3184 |   +0.90  641 |  -15.97 2907 |  Green Bay
2428  Amir Lindsey              =  -1.03      256  |   -0.55 2298 |   -0.48 2255 |   +1.68 1438 |  Fordham
2429  Tyler Mrus                =  -1.03      231  |   +0.11 1557 |   -1.14 2849 |   -6.73 2252 |  The Citadel
2430  Ashton Williams           =  -1.03       75  |   -0.52 2268 |   -0.52 2297 |  -21.90 3112 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Easton Reagan             =  -1.03      190  |   -1.61 3081 |   +0.58  954 |   -4.42 2047 |  UC Riverside
2432  Daylon Dickerson          =  -1.03      175  |   -0.41 2162 |   -0.62 2398 |  -10.15 2551 |  West Florida
2433  Dionjahe Thomas           =  -1.04       98  |   -0.67 2415 |   -0.37 2136 |  -14.28 2827 |  Northwestern St.
2434  Darius Lopes              =  -1.04      254  |   -0.96 2671 |   -0.08 1770 |   -6.30 2204 |  Maine
2435  Jaylen Jones              =  -1.04      162  |   +0.33 1308 |   -1.37 2984 |  -14.35 2829 |  Bethune-Cookman
2436  Jalyke Gaines-Wyatt       =  -1.04      364  |   -0.17 1878 |   -0.87 2630 |   -5.79 2164 |  Southern Miss.
2437  Jake Blackburn            =  -1.04      108  |   -0.61 2366 |   -0.43 2204 |   -6.72 2248 |  Binghamton
2438  Alessio Calamita          =  -1.05      135  |   -0.80 2534 |   -0.25 1992 |   -5.33 2120 |  Indiana St.
2439  Belal El Shakery          =  -1.05      107  |   +0.17 1480 |   -1.22 2901 |  -21.12 3089 |  Oakland
2440  Jalen Kampen              =  -1.05      174  |   -0.01 1699 |   -1.04 2769 |   -8.59 2404 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  William Kassi             =  -1.05      119  |   +0.46 1164 |   -1.51 3061 |  -20.35 3062 |  Oakland
2442  Isaiah Kerr               =  -1.05       73  |   -0.01 1695 |   -1.04 2772 |  -11.51 2643 |  Hawaii
2443  Shia Francis              =  -1.05       79  |   +0.13 1516 |   -1.18 2878 |  -30.19 3237 |  Eastern Ill.
2444  Abdou Khadre Kébé         =  -1.05      299  |   -0.84 2564 |   -0.21 1940 |   -7.63 2335 |  Mount St. Mary's
2445  Narit Chotikavanic        =  -1.05      204  |   -0.35 2107 |   -0.70 2466 |   -0.77 1663 |  SFA
2446  U-Mier Graham             =  -1.05      251  |   -0.78 2527 |   -0.27 2022 |   -6.36 2206 |  UAlbany
2447  Kellen Hampton            =  -1.06       81  |   -0.51 2264 |   -0.54 2318 |   -7.33 2306 |  Hawaii
2448  Cameron Williams          =  -1.06      110  |   -0.03 1714 |   -1.03 2759 |   -8.93 2444 |  Kent St.
2449  Malachi Brown             =  -1.06      187  |   -0.85 2569 |   -0.21 1939 |   -7.99 2361 |  Western Caro.
2450  Jordan Buzzard            =  -1.06       69  |   -0.98 2685 |   -0.08 1773 |  -17.78 2985 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Colby Duggan              =  -1.06      187  |   -1.25 2886 |   +0.19 1423 |   +4.28 1177 |  Boston College
2452  DeVontes Cobbs            =  -1.06       80  |   -0.18 1893 |   -0.88 2633 |   -7.43 2314 |  Alabama A&M
2453  Jayden Teat               =  -1.06      264  |   -0.46 2219 |   -0.60 2380 |  -10.73 2583 |  Le Moyne
2454  Trey Patterson            =  -1.06      183  |   -0.73 2486 |   -0.34 2099 |   -9.83 2526 |  Saint Peter's
2455  Max Langenfeld            =  -1.06      235  |   +0.17 1481 |   -1.23 2913 |   -3.51 1959 |  Evansville
2456  Yaniel Rivera             =  -1.07      210  |   -1.51 3036 |   +0.44 1101 |   -7.46 2317 |  Abilene Christian
2457  Deion Ware                =  -1.07       87  |   -0.17 1880 |   -0.90 2646 |  -17.52 2976 |  Louisiana
2458  Jacob Hudson              =  -1.07       76  |   -1.28 2912 |   +0.20 1396 |  -28.52 3223 |  Gardner-Webb
2459  Tyler Thompson            =  -1.07      187  |   -1.13 2802 |   +0.06 1591 |  -14.35 2828 |  Montana
2460  Davee Flowers             =  -1.07      145  |   -0.06 1754 |   -1.02 2753 |  -13.48 2778 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  David Simonovic           =  -1.08      202  |   -0.03 1722 |   -1.04 2771 |   -6.23 2197 |  Drexel
2462  Braden Housley            =  -1.08      204  |   -0.16 1872 |   -0.91 2663 |   -2.11 1813 |  Utah Valley
2463  All Wright                =  -1.08      290  |   -0.43 2182 |   -0.64 2414 |   +0.66 1530 |  LMU (CA)
2464  Elijah Kelly              =  -1.08      177  |   -1.35 2961 |   +0.28 1296 |   -4.93 2088 |  Longwood
2465  Cam Gillus                =  -1.08      311  |   -2.07 3207 |   +0.99  573 |   -1.51 1741 |  Howard
2466  Bukky Oboye               =  -1.08      152  |   +0.55 1079 |   -1.63 3108 |   +2.63 1343 |  Auburn
2467  Manasseh Stackhouse       =  -1.08      187  |   +0.38 1239 |   -1.46 3044 |   -3.10 1921 |  IU Indy
2468  KJ Garris Jr              =  -1.08      217  |   -0.41 2161 |   -0.67 2447 |  -14.50 2838 |  Robert Morris
2469  Quincy Allen              =  -1.08      217  |   +0.15 1501 |   -1.23 2914 |  -12.21 2688 |  Southeastern La.
2470  Jace Posey                =  -1.09      214  |   +0.46 1158 |   -1.55 3075 |   -5.85 2169 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Latif Diouf               =  -1.09      169  |   -0.05 1749 |   -1.03 2761 |   -6.70 2246 |  Kent St.
2472  Makai Kvamme              =  -1.09      292  |   -0.03 1721 |   -1.05 2785 |   -8.62 2409 |  Western Ill.
2473  Bryson Cokley             =  -1.09      219  |   +0.04 1640 |   -1.13 2840 |   -7.50 2322 |  Elon
2474  Jordan Cain               =  -1.09       95  |   -1.46 3010 |   +0.37 1190 |  -11.12 2614 |  Western Ill.
2475  Alex Kazanecki            =  -1.09       99  |   -0.59 2351 |   -0.50 2280 |   -7.70 2339 |  Delaware
2476  Thomas Zorbas             =  -1.09       98  |   -0.34 2088 |   -0.76 2522 |  -12.41 2700 |  Oral Roberts
2477  Courtney Wallace          =  -1.09      237  |   -0.87 2597 |   -0.22 1959 |   -6.96 2273 |  Yale
2478  Makhi Myles               =  -1.10      126  |   +1.06  630 |   -2.16 3231 |  -22.79 3135 |  Stetson
2479  SIMMMARTEN.SAADI          =  -1.10       93  |   +0.11 1552 |   -1.21 2892 |  -17.84 2989 |  Central Ark.
2480  MJ Russell                =  -1.10      160  |   -0.77 2520 |   -0.33 2087 |   -3.73 1984 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Cameron Simpson           =  -1.10      106  |   -0.70 2453 |   -0.40 2178 |  -15.49 2882 |  Nicholls
2482  JR Jacobs                 =  -1.10      273  |   -0.31 2051 |   -0.79 2561 |   -8.92 2441 |  FDU
2483  Samuele Miccoli           =  -1.10      307  |   -0.57 2313 |   -0.54 2309 |   -5.61 2146 |  Niagara
2484  LoLo Rudolph              =  -1.10      104  |   -0.40 2151 |   -0.70 2468 |  -15.50 2883 |  Montana
2485  Sentinel Moore            =  -1.10      161  |   -0.32 2058 |   -0.79 2556 |   -6.42 2211 |  Campbell
2486  Momo Nkugwa               =  -1.10      220  |   +0.17 1478 |   -1.27 2933 |   -9.78 2520 |  Vermont
2487  Ralfs Rudusans            =  -1.11      107  |   -1.05 2745 |   -0.05 1737 |   -8.59 2405 |  Lehigh
2488  Dayan Nessah              =  -1.11      172  |   -1.01 2711 |   -0.10 1799 |   -2.06 1808 |  Loyola Chicago
2489  Sean Stewart              =  -1.11       83  |   -0.35 2100 |   -0.76 2525 |   -2.90 1902 |  Oregon
2490  K'Jei Parker              =  -1.11      132  |   -1.79 3142 |   +0.68  838 |   -8.41 2387 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Sam Donald                =  -1.11      327  |   +0.40 1228 |   -1.51 3062 |   -8.85 2432 |  Bellarmine
2492  Tucker Anderson           =  -1.11      112  |   -0.75 2504 |   -0.36 2129 |  -13.96 2813 |  Central Ark.
2493  Hunter Te Ratana          =  -1.11      156  |   -1.13 2801 |   +0.02 1641 |  -16.91 2951 |  Mercyhurst
2494  Luca Soroa Schaller       =  -1.11      352  |   +0.03 1646 |   -1.14 2850 |  -12.65 2719 |  Bucknell
2495  Collin Kuhl               =  -1.11      194  |   +0.75  880 |   -1.87 3177 |  -21.78 3110 |  Stetson
2496  Ashton Walker             =  -1.11      228  |   -1.13 2798 |   +0.02 1650 |  -13.86 2802 |  Monmouth
2497  Yuto Yamanouchi-Williams  =  -1.11      131  |   -1.15 2821 |   +0.04 1625 |  -12.83 2736 |  Southern Ind.
2498  ND Okafor                 =  -1.12      141  |   -1.27 2908 |   +0.16 1478 |   +1.11 1482 |  Mississippi St.
2499  Aidan Braccia             =  -1.12       95  |   -0.49 2252 |   -0.62 2401 |   -4.39 2044 |  San Francisco
2500  Jeremiah Evans            =  -1.12       88  |   -1.31 2934 |   +0.19 1413 |  -16.15 2920 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Taj Glover                =  -1.12       81  |   -0.47 2238 |   -0.65 2416 |  -15.79 2895 |  Sacramento St.
2502  JT Rock                   =  -1.12       78  |   -0.48 2246 |   -0.64 2410 |  -13.70 2795 |  Kansas St.
2503  Gavin Edwards             =  -1.12       76  |   -0.37 2124 |   -0.75 2511 |  -24.87 3169 |  Wagner
2504  Kevin de Kovachich        =  -1.12       82  |   -1.12 2796 |   -0.00 1671 |   -8.77 2419 |  Middle Tenn.
2505  RJ Smith                  =  -1.12      150  |   -1.56 3061 |   +0.43 1112 |   -7.24 2298 |  La Salle
2506  Kai McGrew                =  -1.12       78  |   -0.89 2607 |   -0.23 1966 |  -13.91 2808 |  Ball St.
2507  Josh Scott                =  -1.13      182  |   -0.80 2535 |   -0.33 2085 |  -11.86 2669 |  Lipscomb
2508  Jalen StClair             =  -1.13      120  |   -0.90 2619 |   -0.23 1963 |   -8.33 2379 |  Delaware St.
2509  Vinny Sigona              =  -1.13      184  |   -0.59 2350 |   -0.54 2310 |  -12.79 2731 |  Canisius
2510  Leo Ricketts              =  -1.13      191  |   -0.56 2307 |   -0.57 2351 |  -15.02 2856 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Cam McDaniels             =  -1.13      186  |   -0.04 1728 |   -1.10 2825 |   +2.56 1347 |  UTEP
2512  Cameron Brown             =  -1.13      104  |   -0.33 2073 |   -0.80 2581 |  -13.40 2775 |  Little Rock
2513  Jae'Coby Osborne          =  -1.13      249  |   -0.99 2694 |   -0.14 1857 |   -8.83 2430 |  New Mexico St.
2514  Jayden Wright             =  -1.13      178  |   -0.46 2225 |   -0.67 2446 |  -20.38 3064 |  Eastern Ill.
2515  Chris Komin               =  -1.13      274  |   +0.76  878 |   -1.89 3185 |   -9.59 2503 |  Northern Ariz.
2516  Gage Howard               =  -1.14      123  |   -0.77 2524 |   -0.36 2133 |  -15.65 2891 |  Loyola Maryland
2517  Mathok Majok              =  -1.14      127  |   -0.39 2134 |   -0.75 2512 |   -9.25 2468 |  Charleston So.
2518  Caleb Zhu                 =  -1.14      132  |   -1.14 2806 |   -0.00 1681 |   -8.92 2442 |  Elon
2519  Shadrak Lasu              =  -1.14      146  |   -1.21 2866 |   +0.07 1578 |  -11.47 2635 |  Eastern Ky.
2520  Tyler Weaver              =  -1.15       98  |   -0.41 2153 |   -0.74 2507 |   -6.72 2251 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Rashaad Davis             =  -1.15      230  |   +0.31 1323 |   -1.46 3040 |  -13.37 2771 |  Southern Utah
2522  Brady Shoulders           =  -1.15      277  |   -0.01 1693 |   -1.14 2852 |   -9.31 2475 |  Mercer
2523  Mohamed Diakite           =  -1.15      288  |   +0.10 1575 |   -1.25 2925 |  -10.29 2562 |  East Texas A&M
2524  Kam Martin                =  -1.15      214  |   -0.76 2512 |   -0.39 2165 |   -9.56 2499 |  Denver
2525  Chamberlain Burgess       =  -1.16      160  |   -0.96 2663 |   -0.20 1921 |  -12.25 2690 |  Weber St.
2526  Ahmad Henderson II        =  -1.16      156  |   -1.51 3035 |   +0.35 1210 |   -0.77 1666 |  UIC
2527  Lance Carr                =  -1.16      225  |   -1.45 3005 |   +0.29 1279 |  -17.37 2968 |  ULM
2528  Vince Dawson III          =  -1.16      237  |   +0.08 1585 |   -1.24 2922 |  -10.28 2558 |  Morehead St.
2529  Dylan Godfrey             =  -1.16      225  |   -0.28 2014 |   -0.88 2636 |   -4.54 2056 |  Binghamton
2530  Bastien Rieber            =  -1.16      317  |   -0.13 1832 |   -1.04 2768 |   -6.42 2213 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Cam Lowe                  =  -1.17      240  |   +1.38  434 |   -2.55 3261 |  -10.28 2557 |  Wofford
2532  Shamiere Green            =  -1.17      235  |   -1.33 2944 |   +0.16 1474 |   -8.36 2381 |  Lindenwood
2533  Phoenix Gill              =  -1.17      180  |   -1.42 2995 |   +0.25 1334 |   -6.68 2242 |  Northwestern
2534  Bobby Crawford Jr         =  -1.17      150  |   -0.37 2119 |   -0.81 2582 |   -6.61 2237 |  UTRGV
2535  Raphel Laurent            =  -1.18      224  |   -0.44 2184 |   -0.74 2509 |   -7.47 2318 |  Central Conn. St.
2536  Carmelo Adkins            =  -1.18      271  |   -0.71 2464 |   -0.47 2242 |   -3.10 1924 |  Rice
2537  Jaquan Johnson            =  -1.18      157  |   -0.34 2097 |   -0.83 2599 |   +3.35 1271 |  Iowa St.
2538  Johann Pautsch            =  -1.18      134  |   -0.45 2208 |   -0.73 2496 |  -12.86 2737 |  Southern Ind.
2539  Danny Young               =  -1.18      181  |   -1.03 2725 |   -0.15 1864 |   -9.30 2472 |  New Haven
2540  Mason Blackwood           =  -1.18      103  |   -0.66 2406 |   -0.52 2296 |   -3.47 1956 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Darnez Slater             =  -1.18      114  |   -1.47 3015 |   +0.28 1287 |  -10.87 2594 |  Montana St.
2542  Cameron Wallace           =  -1.19      234  |   -0.15 1855 |   -1.04 2765 |   -6.58 2233 |  Southern Miss.
2543  Gregory Lawson            =  -1.19       81  |   -1.23 2873 |   +0.04 1614 |   -8.70 2413 |  Eastern Mich.
2544  Kjay Bradley              =  -1.19      263  |   -0.67 2423 |   -0.52 2295 |   -0.91 1683 |  CSU Bakersfield
2545  Jack Whitbourn            =  -1.19      197  |   -0.14 1849 |   -1.05 2783 |   -1.09 1701 |  Fordham
2546  Dylan Sanders             =  -1.19      177  |   -0.18 1891 |   -1.01 2746 |  -15.07 2859 |  Southern Utah
2547  Andre Wright Jr.          =  -1.20      286  |   +0.18 1470 |   -1.37 2991 |   -4.63 2068 |  Campbell
2548  Parrish Edmond, Jr.       =  -1.20      150  |   -0.53 2277 |   -0.66 2438 |   -4.36 2039 |  Siena
2549  Isaiah Alexander          =  -1.20      195  |   -0.72 2481 |   -0.47 2249 |   -8.81 2428 |  West Florida
2550  Dre Kindell               =  -1.20      277  |   +0.23 1403 |   -1.43 3022 |   -2.86 1897 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Cooper Kesler             =  -1.20      324  |   -0.45 2198 |   -0.75 2519 |   -5.56 2141 |  Lafayette
2552  RJ Taylor                 =  -1.20      222  |   +0.01 1665 |   -1.22 2902 |  -17.67 2979 |  Oakland
2553  Amari Jedkins             =  -1.21       83  |   -0.64 2387 |   -0.57 2344 |  -17.40 2969 |  Montana
2554  Noah Shelby               =  -1.21      218  |   -0.20 1917 |   -1.00 2737 |   -3.22 1937 |  UT Arlington
2555  Liam Koelsch              =  -1.21      111  |   -0.13 1839 |   -1.08 2808 |   -9.52 2494 |  Northeastern
2556  Rich Barron               =  -1.21      119  |   -1.31 2933 |   +0.10 1541 |  -11.02 2607 |  Toledo
2557  Kellen Robinson           =  -1.21      104  |   -0.93 2642 |   -0.28 2039 |  -12.68 2723 |  Lindenwood
2558  Cal Furnish               =  -1.21      214  |   -0.22 1944 |   -0.99 2724 |   -8.14 2371 |  Oral Roberts
2559  Jacob Huggins             =  -1.22      168  |   -0.31 2045 |   -0.91 2654 |   -5.54 2135 |  Princeton
2560  Drew Haffner              =  -1.22      120  |   -0.23 1952 |   -0.99 2727 |   -9.74 2515 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Dylan Veillette           =  -1.22       75  |   -0.41 2157 |   -0.81 2589 |  -12.65 2720 |  Merrimack
2562  Ben Tweedy                =  -1.22      163  |   -1.03 2726 |   -0.19 1903 |  -12.50 2711 |  Manhattan
2563  Austin Ball               =  -1.22      152  |   -0.81 2544 |   -0.41 2186 |  -13.91 2807 |  Eastern Ky.
2564  Franck Emmou              =  -1.22      213  |   -0.58 2319 |   -0.65 2418 |   -3.89 1997 |  Tarleton St.
2565  Stephen Osei              =  -1.22       87  |   -0.71 2466 |   -0.51 2290 |  -21.96 3114 |  Monmouth
2566  Isaiah Buckley            =  -1.22      106  |   -1.06 2747 |   -0.17 1880 |  -15.92 2905 |  N.C. Central
2567  Max Green                 =  -1.22      227  |   -0.98 2683 |   -0.24 1982 |   -2.35 1840 |  Col. of Charleston
2568  Isaac Ondekane            =  -1.23      162  |   +0.36 1269 |   -1.58 3092 |  -11.90 2673 |  Omaha
2569  Nedas Cholevinskas        =  -1.23       90  |   -0.51 2261 |   -0.72 2486 |  -12.21 2689 |  Quinnipiac
2570  Eddrin Bronson            =  -1.23      198  |   -1.02 2720 |   -0.21 1938 |   -5.85 2170 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Jack Collins              =  -1.23      262  |   -1.57 3066 |   +0.34 1221 |  -13.76 2797 |  Monmouth
2572  Jordan Gabriel            =  -1.23      207  |   -1.02 2722 |   -0.21 1933 |   -5.03 2096 |  Marist
2573  Isaiah Campbell-Finch     =  -1.23      119  |   -0.25 1987 |   -0.98 2720 |   -7.68 2338 |  Samford
2574  Dylan Warlick             =  -1.24      290  |   -0.31 2056 |   -0.92 2673 |  -13.62 2789 |  Weber St.
2575  Jayden Hastings           =  -1.24       79  |   -0.85 2571 |   -0.39 2169 |   -3.10 1922 |  Cincinnati
2576  Ozgur Cengiz              =  -1.24      111  |   -0.58 2333 |   -0.66 2427 |   -5.39 2126 |  Stony Brook
2577  Abdou Yadd                =  -1.24      116  |   -0.40 2143 |   -0.85 2611 |  -10.91 2597 |  Sacred Heart
2578  Jerry Guerrero            =  -1.25      126  |   +0.45 1172 |   -1.70 3134 |  -15.13 2867 |  Canisius
2579  Kaleb Siler               =  -1.25      173  |   -1.35 2960 |   +0.10 1530 |   -6.03 2182 |  Middle Tenn.
2580  Donovan Hunter            =  -1.25      155  |   -0.47 2230 |   -0.78 2547 |  -14.24 2826 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Tamaje Izuagbe            =  -1.25      137  |   -0.30 2034 |   -0.95 2694 |   -3.90 1998 |  Purdue Fort Wayne
2582  Dylan Rowe                =  -1.25      133  |   -0.00 1685 |   -1.25 2926 |   -9.63 2505 |  Missouri St.
2583  Naas Cunningham           =  -1.25      253  |   -0.46 2222 |   -0.79 2566 |   -7.73 2342 |  Jacksonville St.
2584  Daivion Traylor           =  -1.25      186  |   -0.35 2106 |   -0.90 2648 |  -11.61 2653 |  Western Ill.
2585  Ty Tabales                =  -1.26      164  |   -0.65 2397 |   -0.61 2381 |   -7.83 2348 |  Bryant
2586  Jeremiah Hammond          =  -1.26      168  |   +0.12 1531 |   -1.38 3002 |  -11.64 2655 |  Northern Colo.
2587  Grant Stubblefield        =  -1.26      262  |   -0.88 2604 |   -0.38 2149 |   -8.86 2433 |  Omaha
2588  Chris Walker              =  -1.26      244  |   -1.53 3047 |   +0.27 1307 |  -15.90 2903 |  Norfolk St.
2589  Alijah Curry              =  -1.26       78  |   -2.42 3249 |   +1.16  449 |  -16.86 2948 |  Jacksonville St.
2590  JJ Chaikovsky             =  -1.26      102  |   -0.46 2213 |   -0.81 2583 |  -10.78 2587 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Robert Davis Jr.          =  -1.26      221  |   +0.10 1567 |   -1.37 2985 |   -9.83 2528 |  Troy
2592  Isaiah Sullivan           =  -1.26      192  |   -0.49 2250 |   -0.78 2541 |   -6.67 2241 |  Delaware St.
2593  Karmani Gregory           =  -1.27      271  |   -1.18 2838 |   -0.09 1792 |   -3.25 1938 |  Indiana St.
2594  Jean Paul Ndong           =  -1.27      108  |   -1.05 2742 |   -0.22 1952 |  -15.25 2871 |  UMBC
2595  Macarhy Morris            =  -1.27      271  |   -0.21 1924 |   -1.06 2799 |  -11.33 2628 |  Idaho St.
2596  Hunter Vaughn             =  -1.27      173  |   -1.24 2882 |   -0.03 1710 |   -8.77 2421 |  Western Ill.
2597  Nasir Whitlock            =  -1.28      193  |   -1.10 2782 |   -0.18 1898 |   +0.82 1509 |  Georgia Tech
2598  Jeremiah Kwarteng         =  -1.28      192  |   -1.23 2872 |   -0.05 1736 |   -7.48 2320 |  Morgan St.
2599  Rokas Zilys               =  -1.28      184  |   -0.04 1731 |   -1.25 2923 |   -5.13 2106 |  VMI
2600  Andre Ngomabie            =  -1.28      116  |   -0.85 2581 |   -0.43 2202 |   -9.30 2473 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Thiago Sucatzky           =  -1.29      191  |   +0.04 1638 |   -1.32 2953 |  -22.07 3115 |  Stetson
2602  Lohan Stephane Djiya      =  -1.29      137  |   -1.34 2949 |   +0.05 1606 |  -17.46 2974 |  Chicago St.
2603  Kole Grandison            =  -1.29       78  |   +0.07 1602 |   -1.36 2975 |   +1.81 1422 |  Texas St.
2604  Lucas Scroggins           =  -1.29      141  |   -0.56 2311 |   -0.73 2497 |   -2.58 1864 |  UIC
2605  Spencer Elliott           =  -1.29      111  |   -0.89 2606 |   -0.41 2181 |   -3.63 1968 |  UNCW
2606  Tim Walker                =  -1.29      187  |   -1.40 2988 |   +0.10 1533 |   -9.66 2508 |  New Haven
2607  Ashton Williamson         =  -1.30      108  |   -0.68 2428 |   -0.62 2394 |   -9.09 2451 |  Purdue Fort Wayne
2608  Andrija Radojevic         =  -1.30       98  |   -0.10 1802 |   -1.20 2887 |  -11.60 2652 |  North Dakota
2609  Ayuba Bryant Jr.          =  -1.30      198  |   -1.12 2792 |   -0.18 1897 |  -11.11 2611 |  North Florida
2610  Daniil Glazkov            =  -1.30      113  |   -1.29 2918 |   -0.01 1690 |  -13.96 2814 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Kyle Marshall             =  -1.30      119  |   -1.00 2701 |   -0.31 2063 |  -17.42 2971 |  Bucknell
2612  Will Fowler               =  -1.31      148  |   -1.48 3019 |   +0.17 1448 |  -13.24 2763 |  Canisius
2613  Will Mortimore            =  -1.31      126  |   +0.08 1593 |   -1.38 3001 |   -7.56 2328 |  Col. of Charleston
2614  N'famara Dabo             =  -1.31      301  |   -0.92 2641 |   -0.38 2157 |   -4.39 2042 |  Brown
2615  Cole Kirouac              =  -1.31      112  |   -1.19 2846 |   -0.12 1827 |   -2.12 1814 |  Georgia Tech
2616  Gianni Cobb               =  -1.31      225  |   -1.51 3037 |   +0.20 1400 |   -9.96 2539 |  SIUE
2617  Gus Etchison              =  -1.32      224  |   +0.31 1319 |   -1.63 3110 |   -4.38 2040 |  IU Indy
2618  Brandon Hardy             =  -1.32      253  |   -0.26 1990 |   -1.06 2794 |   -7.62 2333 |  Grambling
2619  Bryce Eaton               =  -1.32      257  |   -1.97 3191 |   +0.65  870 |   -8.53 2397 |  Saint Peter's
2620  Julian Greer              =  -1.32       76  |   -0.55 2299 |   -0.77 2534 |  -32.79 3252 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Ryan Tolliver             =  -1.32      136  |   -0.75 2500 |   -0.57 2352 |  -14.46 2836 |  Northern Ky.
2622  Fidel Rotta               =  -1.33      216  |   -0.20 1912 |   -1.13 2844 |   -8.87 2435 |  Niagara
2623  Harrison Pickett          =  -1.33      121  |   -1.62 3083 |   +0.29 1281 |  -35.03 3260 |  Ark.-Pine Bluff
2624  Ylan Esso Essis           =  -1.34      224  |   -0.77 2515 |   -0.57 2345 |   -3.43 1952 |  UC Davis
2625  Tyler McKinley            =  -1.34      117  |   -1.07 2762 |   -0.26 2011 |   -2.67 1871 |  Charlotte
2626  Gustav Knudsen            =  -1.34      306  |   -1.70 3110 |   +0.36 1200 |   -0.52 1641 |  San Francisco
2627  Joshua Ingram             =  -1.34      243  |   -0.55 2290 |   -0.79 2572 |   -4.04 2010 |  Lehigh
2628  Connor Sevilla            =  -1.34      187  |   -0.86 2587 |   -0.48 2260 |   -1.28 1718 |  UC Davis
2629  Carey Booth               =  -1.34      287  |   -0.01 1698 |   -1.33 2957 |   -3.33 1942 |  Colorado St.
2630  Trey Pettigrew            =  -1.34       88  |   -1.30 2931 |   -0.04 1720 |  -12.32 2695 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  EJ Mosley                 =  -1.34      220  |   -0.36 2108 |   -0.98 2723 |   -2.27 1830 |  Purdue Fort Wayne
2632  Mateo Esmeraldo           =  -1.34      328  |   -0.23 1947 |   -1.12 2837 |  -10.82 2589 |  Lipscomb
2633  Kenyon Goodin             =  -1.35      293  |   -1.04 2734 |   -0.30 2060 |   -9.57 2501 |  Bellarmine
2634  Akira Jacobs              =  -1.35      206  |   -0.34 2089 |   -1.01 2745 |   -0.88 1678 |  Fordham
2635  Mike Loughnane            =  -1.35      334  |   -0.13 1840 |   -1.21 2899 |   -3.92 1999 |  Northeastern
2636  Ky Pernell                =  -1.35      101  |   +0.03 1647 |   -1.38 2997 |   +2.20 1390 |  Texas St.
2637  Brandon Arnold            =  -1.35      118  |   -1.38 2976 |   +0.03 1627 |   -9.85 2529 |  Marist
2638  Trey Beamer               =  -1.35      267  |   -0.92 2631 |   -0.44 2213 |   -1.63 1759 |  FIU
2639  Kam Sanders               =  -1.36      307  |   +0.77  867 |   -2.13 3226 |   -4.44 2050 |  Air Force
2640  Delyle Williams           =  -1.36      156  |   -0.40 2142 |   -0.96 2705 |  -18.64 3026 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Aleksa Ristic             =  -1.37      132  |   -0.69 2436 |   -0.68 2451 |   -9.22 2466 |  Belmont
2642  Dennis Evans              =  -1.37      119  |   -0.83 2559 |   -0.54 2313 |   +4.28 1176 |  Oregon St.
2643  Carson Vis                =  -1.37      285  |   -0.32 2062 |   -1.05 2784 |   -9.16 2459 |  UNI
2644  Corey Caulker             =  -1.37      217  |   -0.72 2475 |   -0.65 2423 |   -3.12 1926 |  FIU
2645  Etienne Strothers         =  -1.38      194  |   -1.44 3002 |   +0.07 1583 |  -13.15 2755 |  Hampton
2646  RChaun King               =  -1.38      140  |   -1.14 2813 |   -0.24 1975 |  -25.23 3179 |  Southern U.
2647  Jackson Furman            =  -1.38      225  |   -0.62 2376 |   -0.75 2520 |  -12.60 2716 |  Southeastern La.
2648  Carson Smith              =  -1.38       90  |   +0.15 1498 |   -1.53 3069 |  -16.29 2927 |  North Dakota St.
2649  Joao Panzo                =  -1.38       95  |   -1.62 3085 |   +0.24 1353 |  -10.12 2549 |  VMI
2650  Seifeldin Hendawy         =  -1.38      259  |   -0.42 2165 |   -0.96 2706 |   -8.96 2445 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  SAM.SIMMONS               =  -1.38      104  |   -0.21 1923 |   -1.18 2876 |   -9.16 2460 |  Richmond
2652  Alex Bruskotter           =  -1.38      148  |   -1.38 2974 |   -0.00 1670 |  -15.12 2865 |  Cleveland St.
2653  Cole Scherer              =  -1.38      215  |   -1.75 3121 |   +0.36 1196 |  -16.17 2921 |  Eastern Wash.
2654  Miles Goodman             =  -1.38       87  |   -0.34 2096 |   -1.04 2773 |  -10.97 2602 |  UT Arlington
2655  Duor Duor                 =  -1.39      139  |   -1.20 2853 |   -0.19 1905 |  -13.51 2783 |  N.C. Central
2656  Seth Joba                 =  -1.39      171  |   +0.06 1609 |   -1.45 3033 |   -9.86 2530 |  Idaho
2657  Andrin Njock              =  -1.39       70  |   -1.73 3117 |   +0.33 1227 |  -14.57 2840 |  App State
2658  Jaelon Germany            =  -1.39      283  |   -1.24 2876 |   -0.15 1869 |  -10.86 2592 |  Holy Cross
2659  Gavin Welch               =  -1.39      230  |   -0.09 1793 |   -1.30 2946 |  -22.76 3133 |  Eastern Ill.
2660  Parby Kabamba             =  -1.39       98  |   -0.56 2310 |   -0.83 2596 |  -11.52 2644 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  David Castillo            =  -1.39      252  |   -0.47 2234 |   -0.92 2674 |   +0.95 1498 |  Santa Clara
2662  DaJohn Craig              =  -1.40      122  |   -1.13 2799 |   -0.26 2013 |  -12.80 2733 |  Coastal Carolina
2663  Josh Akpovwa              =  -1.40      106  |   -1.20 2858 |   -0.19 1910 |  -27.04 3210 |  Texas Southern
2664  Sebastian Robinson        =  -1.40      147  |   +0.69  939 |   -2.09 3217 |  -11.61 2654 |  A&M-Corpus Christi
2665  Carter Evanson            =  -1.40      225  |   -0.61 2363 |   -0.79 2557 |   -4.61 2066 |  North Dakota
2666  Alfred Worrell Jr.        =  -1.40      262  |   -1.27 2903 |   -0.13 1844 |   -6.69 2243 |  Morgan St.
2667  Seth Hubbard              =  -1.40      228  |   -1.09 2776 |   -0.31 2069 |  -12.80 2732 |  Hampton
2668  Garrett Shoemaker         =  -1.40      217  |   +0.61 1017 |   -2.01 3208 |  -12.26 2692 |  Southeastern La.
2669  Trevion LaBeaux           =  -1.41      144  |   -0.21 1927 |   -1.20 2891 |   -8.71 2414 |  Western Ky.
2670  Mekhi Fitts               =  -1.41      222  |   -1.59 3073 |   +0.18 1441 |  -10.47 2567 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Colby Garland             =  -1.41      255  |   -0.71 2463 |   -0.71 2476 |   -2.21 1822 |  Georgia Tech
2672  Reece Robinson            =  -1.42      165  |   -0.26 1991 |   -1.16 2861 |   -5.65 2152 |  North Texas
2673  Kaleb Myers               =  -1.42       70  |   -1.42 2994 |   -0.00 1679 |  -16.67 2942 |  New Hampshire
2674  Anastasios Rozakeas       =  -1.42      130  |   -1.93 3185 |   +0.51 1028 |  -12.34 2697 |  Mount St. Mary's
2675  Xander Alarie             =  -1.42      130  |   -1.69 3108 |   +0.27 1301 |   -8.80 2425 |  Bradley
2676  Jamese Jordan             =  -1.42      144  |   -1.02 2721 |   -0.40 2179 |  -18.03 2997 |  Norfolk St.
2677  Jordan Briggs             =  -1.42      184  |   -1.09 2777 |   -0.33 2093 |  -16.72 2945 |  Detroit Mercy
2678  Jermaurhiyun Anderson     =  -1.43      102  |   -1.52 3040 |   +0.09 1551 |  -13.68 2794 |  UNC Asheville
2679  Bobby Montgomery Jr.      =  -1.43      198  |   -1.57 3067 |   +0.14 1493 |   -6.88 2265 |  Binghamton
2680  Isaiah Vick               =  -1.43      190  |   -1.75 3127 |   +0.32 1248 |  -11.17 2618 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Jayden Williams           =  -1.44      298  |   -1.27 2909 |   -0.16 1876 |  -13.92 2812 |  Bucknell
2682  Jordan Blair              =  -1.44       90  |   -1.25 2885 |   -0.19 1907 |  -14.73 2846 |  Missouri St.
2683  Alex Doyle                =  -1.44      138  |   -0.47 2228 |   -0.97 2715 |  -22.65 3129 |  Stetson
2684  Casey Jones               =  -1.44      106  |   -1.17 2833 |   -0.28 2027 |  -12.79 2730 |  Washington St.
2685  Gio Sanford               =  -1.44      159  |   -1.33 2943 |   -0.12 1823 |  -13.92 2811 |  Southeastern La.
2686  Caleb Middleton           =  -1.45      142  |   -0.03 1720 |   -1.41 3015 |  -13.07 2750 |  Coastal Carolina
2687  Miles Rose                =  -1.45      144  |   +0.68  951 |   -2.13 3227 |   -7.55 2327 |  UAlbany
2688  Lyndell Buckingham Jr.    =  -1.45      116  |   -0.48 2249 |   -0.96 2707 |  -20.54 3069 |  Jacksonville
2689  Trey Moss                 =  -1.45      173  |   +0.07 1597 |   -1.52 3068 |   -6.50 2227 |  La Salle
2690  Tiernan Stynes            =  -1.45      194  |   +0.43 1193 |   -1.88 3180 |   -4.15 2019 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Arop Arop                 =  -1.45       71  |   -0.28 2015 |   -1.17 2870 |  -20.67 3077 |  Nicholls
2692  Robert Hinton             =  -1.45      283  |   -0.62 2375 |   -0.83 2597 |  -10.86 2591 |  Harvard
2693  Darius Livingston         =  -1.45      296  |   -1.25 2883 |   -0.21 1934 |  -13.12 2754 |  Robert Morris
2694  Arius Alijosius           =  -1.46      255  |   -1.84 3159 |   +0.38 1177 |  -11.12 2613 |  Holy Cross
2695  Lukas Bojovic             =  -1.46       72  |   -1.75 3124 |   +0.29 1275 |   -5.01 2093 |  Wake Forest
2696  Trey Brown                =  -1.46      205  |   -1.90 3173 |   +0.44 1100 |  -13.87 2804 |  N.C. Central
2697  Kayden Fish               =  -1.46       92  |   -0.46 2217 |   -1.00 2734 |  -11.19 2621 |  Belmont
2698  DJ Dudley                 =  -1.46      195  |   -1.67 3098 |   +0.21 1391 |  -11.88 2671 |  New Mexico St.
2699  Zion Wilburn              =  -1.46       88  |   -0.21 1931 |   -1.25 2927 |   -5.65 2151 |  Georgia St.
2700  Ryan Abelman              =  -1.47      258  |   +0.82  832 |   -2.29 3246 |  -10.54 2570 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Vophcy Prophete           =  -1.47      163  |   -0.51 2259 |   -0.96 2702 |  -13.48 2779 |  FDU
2702  Daeshun Ruffin            =  -1.47      142  |   -1.70 3111 |   +0.23 1365 |  -24.82 3168 |  Jackson St.
2703  Jaylen Peterson           =  -1.47      257  |   -0.32 2060 |   -1.15 2858 |  -12.46 2706 |  Presbyterian
2704  Travelle Bryson           =  -1.47      134  |   -0.54 2284 |   -0.93 2676 |  -11.68 2657 |  Western Caro.
2705  Marcus Wilson             =  -1.47      198  |   -0.95 2656 |   -0.52 2301 |  -12.56 2714 |  Sacramento St.
2706  Antonio Shannon           =  -1.48      196  |   -0.09 1794 |   -1.39 3005 |  -10.11 2548 |  Grambling
2707  Elijah Crispin            =  -1.48      113  |   -1.87 3166 |   +0.39 1167 |  -16.09 2914 |  Bryant
2708  Declan Ryan               =  -1.48      105  |   -0.94 2650 |   -0.54 2319 |  -15.58 2885 |  Holy Cross
2709  Jael Martin               =  -1.49      188  |   -0.70 2452 |   -0.79 2555 |   -7.16 2293 |  CSUN
2710  Riley Parker              =  -1.49      245  |   -0.30 2026 |   -1.19 2883 |   -7.96 2358 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Dalman Alexander          =  -1.49      187  |   -1.21 2862 |   -0.28 2036 |  -12.82 2735 |  Morehead St.
2712  Cameron McNamee           =  -1.49      179  |   +0.09 1578 |   -1.58 3089 |   -8.08 2366 |  Dartmouth
2713  Logan Threatt             =  -1.49      110  |   -0.96 2672 |   -0.53 2306 |  -15.21 2869 |  Denver
2714  Treysen Eaglestaff        =  -1.49      200  |   -0.08 1781 |   -1.42 3016 |   -9.47 2488 |  UC San Diego
2715  Jaden Smith               =  -1.50      117  |   -1.25 2887 |   -0.25 1989 |  -15.36 2874 |  Ball St.
2716  Lucas Sekasi              =  -1.50      310  |   -0.88 2601 |   -0.62 2392 |   -7.70 2340 |  Quinnipiac
2717  Kade Sebastian            =  -1.50      103  |   -0.65 2393 |   -0.85 2621 |  -13.10 2752 |  American
2718  EJ Smith                  =  -1.50      121  |   +0.38 1240 |   -1.88 3182 |  -16.60 2940 |  Presbyterian
2719  Amare Hereford            =  -1.50      266  |   +0.10 1570 |   -1.61 3099 |  -15.87 2900 |  Milwaukee
2720  Kyle Grill                =  -1.50      141  |   -1.63 3088 |   +0.13 1505 |   -8.27 2374 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Max Gaspa                 =  -1.51      184  |   -1.17 2834 |   -0.34 2114 |   -7.65 2337 |  Bradley
2722  Lewis Walker              =  -1.51      139  |   +0.37 1258 |   -1.88 3179 |   -1.54 1745 |  UCF
2723  Steele Venters            =  -1.51      197  |   +0.14 1509 |   -1.65 3119 |   -1.86 1789 |  Washington
2724  Jaden Zimmerman           =  -1.51      130  |   -0.03 1712 |   -1.48 3054 |   -2.34 1838 |  Grand Canyon
2725  Mobi Ikegwuruka           =  -1.52      150  |   -0.47 2235 |   -1.05 2777 |  -11.13 2615 |  Troy
2726  Nathan Kirk               =  -1.52      134  |   -0.20 1920 |   -1.32 2950 |   -6.26 2199 |  Iona
2727  Richie Rosa               =  -1.52      130  |   -1.62 3087 |   +0.11 1529 |  -20.03 3052 |  Rider
2728  Ebenezer Ogoh             =  -1.52       86  |   -0.74 2493 |   -0.79 2552 |  -25.89 3192 |  UMES
2729  Cam Ryans                 =  -1.53      191  |   -0.44 2190 |   -1.09 2816 |  -12.14 2685 |  Austin Peay
2730  Iverson King              =  -1.53      130  |   -0.31 2053 |   -1.22 2905 |  -14.06 2819 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Josh Dixon                =  -1.54      158  |   +0.60 1033 |   -2.13 3228 |   -7.90 2354 |  Ga. Southern
2732  Danilo Jovanovich         =  -1.54      291  |   -0.10 1803 |   -1.44 3030 |  -16.07 2913 |  Milwaukee
2733  Adam Tokpah               =  -1.54      148  |   -1.64 3093 |   +0.10 1538 |  -26.52 3199 |  Alcorn
2734  Hunter Adam               =  -1.55      276  |   -0.55 2289 |   -1.00 2732 |   -7.38 2311 |  Portland
2735  Tre Norman                =  -1.55      251  |   -0.09 1786 |   -1.46 3041 |  -16.88 2949 |  Milwaukee
2736  Hugo Tidare               =  -1.55      231  |   -0.18 1886 |   -1.37 2987 |  -12.56 2713 |  Lipscomb
2737  Jake Lemelman             =  -1.55      342  |   -0.51 2265 |   -1.04 2764 |  -11.69 2658 |  Mercyhurst
2738  Mason Porter-Brown        =  -1.55      152  |   -1.10 2785 |   -0.45 2232 |   -5.57 2142 |  Fla. Atlantic
2739  Duane Thompson            =  -1.55      236  |   -0.51 2260 |   -1.04 2774 |   -7.82 2347 |  Bryant
2740  Wyatt Nausadis            =  -1.55      197  |   -1.34 2948 |   -0.22 1948 |   -8.57 2401 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Carl Parrish              =  -1.55      255  |   -0.04 1733 |   -1.52 3065 |  -12.03 2679 |  Presbyterian
2742  Ahmed Nedal Abdelrahman   =  -1.56      181  |   -0.24 1962 |   -1.32 2952 |  -21.41 3096 |  Texas Southern
2743  Trey Simmons              =  -1.56       92  |   -1.26 2895 |   -0.30 2053 |   -8.58 2403 |  Bowling Green
2744  Ace Talbert               =  -1.56      164  |   -1.08 2770 |   -0.48 2252 |  -15.91 2904 |  Gardner-Webb
2745  Elijah Hernandez          =  -1.56       71  |   -0.86 2592 |   -0.70 2465 |  -46.42 3280 |  Ark.-Pine Bluff
2746  Tameron Ferguson          =  -1.56      307  |   -0.39 2139 |   -1.17 2869 |   +3.32 1272 |  Arkansas St.
2747  Jaden Vance               =  -1.56      121  |   -0.18 1894 |   -1.38 2996 |  -13.63 2790 |  UC San Diego
2748  Darren Williams           =  -1.56      221  |   -1.25 2888 |   -0.31 2073 |   -8.40 2385 |  FGCU
2749  Will Shortt               =  -1.57      151  |   -0.97 2676 |   -0.59 2370 |  -14.02 2818 |  Northern Ky.
2750  Mark Brown                =  -1.57      236  |   -0.13 1829 |   -1.45 3034 |  -13.49 2781 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Sean Blake                =  -1.58      220  |   -1.36 2964 |   -0.22 1947 |  -10.18 2553 |  Ball St.
2752  Greyson Uelmen            =  -1.58      269  |   +0.07 1596 |   -1.65 3120 |   -9.64 2507 |  UNI
2753  Mikkel Tyne               =  -1.58      180  |   -0.45 2195 |   -1.14 2848 |  -10.84 2590 |  Buffalo
2754  Halon Rawlins             =  -1.59      198  |   -1.44 2998 |   -0.15 1860 |   -2.26 1828 |  Fairfield
2755  Jahki Howard              =  -1.59      215  |   +0.52 1108 |   -2.11 3219 |  -13.23 2761 |  LIU
2756  Niko Abusara              =  -1.59      137  |   -0.29 2018 |   -1.30 2945 |  -10.99 2604 |  Dartmouth
2757  Chris Lockett Jr.         =  -1.59      323  |   -0.19 1899 |   -1.40 3012 |   -7.06 2283 |  Jacksonville St.
2758  Hayden Wood               =  -1.59      170  |   -0.35 2102 |   -1.24 2921 |  -13.80 2799 |  Jacksonville
2759  Kase Wynott               =  -1.59      236  |   -0.52 2270 |   -1.07 2805 |   -9.10 2454 |  Idaho
2760  KyeRon Lindsay-Martin     =  -1.60       79  |   +0.58 1056 |   -2.18 3233 |  -13.49 2780 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Che Brogan                =  -1.60       72  |   -0.88 2602 |   -0.72 2484 |  -12.20 2686 |  Ohio
2762  David Burnett             =  -1.60      290  |   -0.81 2540 |   -0.79 2568 |  -11.14 2616 |  Navy
2763  Diego Roman               =  -1.60      192  |   -1.29 2919 |   -0.31 2066 |   -4.01 2007 |  South Alabama
2764  Daniel Michelini-Jackson  =  -1.60      228  |   -0.43 2174 |   -1.18 2875 |   -8.98 2448 |  A&M-Corpus Christi
2765  Eli Greenberg             =  -1.60      178  |   -1.83 3157 |   +0.23 1362 |  -15.10 2862 |  Stonehill
2766  Landyn Colyer             =  -1.60      192  |   -1.36 2963 |   -0.24 1978 |   -7.48 2319 |  Middle Tenn.
2767  Nehemiah Turner           =  -1.60      102  |   -0.92 2634 |   -0.68 2457 |  -17.94 2994 |  Jacksonville
2768  Nathan Amoran             =  -1.61      197  |   -1.08 2767 |   -0.53 2308 |  -12.96 2745 |  Idaho St.
2769  Oliver Sassella           =  -1.61       78  |   -1.25 2889 |   -0.36 2127 |  -15.28 2872 |  Iona
2770  Ethan Connery             =  -1.61      184  |   -0.13 1830 |   -1.49 3055 |  -12.13 2684 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Noah Collier              =  -1.61      217  |   -0.30 2028 |   -1.32 2951 |   -5.09 2102 |  La Salle
2772  DeAndre Craig             =  -1.62      256  |   -0.05 1742 |   -1.57 3079 |   -2.43 1845 |  Purdue Fort Wayne
2773  Chip Brunt                =  -1.62      100  |   -1.40 2990 |   -0.21 1941 |  -23.71 3146 |  Jackson St.
2774  Daniel Thomas             =  -1.62      255  |   -0.56 2305 |   -1.06 2795 |  -10.01 2544 |  UNC Asheville
2775  Jalyn Patterson           =  -1.62      277  |   -1.77 3132 |   +0.15 1487 |   -8.38 2382 |  USC Upstate
2776  Jordan Mathews            =  -1.62      143  |   -1.04 2730 |   -0.58 2361 |  -13.98 2817 |  Saint Peter's
2777  Grant Chamberlain         =  -1.62       77  |   -0.32 2065 |   -1.30 2947 |  -28.64 3225 |  ULM
2778  Sebastian Hartmann        =  -1.62      184  |   -0.78 2528 |   -0.84 2607 |   -5.49 2132 |  Kansas City
2779  Ziyade Ndancky            =  -1.62      209  |   -0.66 2402 |   -0.97 2708 |  -18.14 3004 |  ULM
2780  Chris Tshibola            =  -1.63      220  |   -1.59 3072 |   -0.04 1723 |   -4.92 2085 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Christian Matos           =  -1.63      124  |   -0.27 2004 |   -1.36 2976 |   -8.13 2369 |  Chattanooga
2782  Baasil Saunders           =  -1.63      207  |   -1.93 3183 |   +0.30 1266 |  -18.75 3028 |  Coppin St.
2783  Cam Cole                  =  -1.63      247  |   -2.09 3210 |   +0.46 1090 |  -12.31 2694 |  Navy
2784  Clayton Mpiana            =  -1.64      124  |   -0.96 2664 |   -0.68 2450 |  -20.87 3084 |  Montana
2785  Tuscan Onuoha             =  -1.64       92  |   -1.35 2957 |   -0.29 2041 |  -26.19 3197 |  Florida A&M
2786  Gavin Griffiths           =  -1.64      263  |   -0.02 1709 |   -1.61 3104 |   -6.09 2187 |  Temple
2787  Jaxson Whitaker           =  -1.64      229  |   +0.55 1077 |   -2.19 3235 |  -10.38 2563 |  Central Mich.
2788  Chase Rawlins             =  -1.64      203  |   -0.96 2673 |   -0.67 2449 |   -4.62 2067 |  UC Davis
2789  Ace Meeks                 =  -1.64      119  |   -1.91 3176 |   +0.26 1316 |   -6.69 2244 |  James Madison
2790  Chuck Hare                =  -1.64      161  |   -0.72 2468 |   -0.93 2675 |  -15.69 2893 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Jerrell Barron Jr.        =  -1.65       73  |   -0.90 2618 |   -0.74 2510 |  -11.50 2639 |  Brown
2792  Clarence Payia            =  -1.65      106  |   -0.74 2496 |   -0.90 2649 |  -16.29 2925 |  Green Bay
2793  Vasean Allette            =  -1.65      230  |   -1.18 2841 |   -0.46 2240 |  -14.10 2820 |  LIU
2794  Darrae Goodwin            =  -1.65      281  |   -1.46 3009 |   -0.19 1911 |  -14.40 2834 |  UIW
2795  Josh Ibukunoluwa          =  -1.66       99  |   -1.86 3163 |   +0.21 1393 |  -14.75 2847 |  Bradley
2796  Azmar Abdullah            =  -1.66      258  |   -1.00 2704 |   -0.66 2430 |   -3.68 1977 |  Boston U.
2797  Andrej Shoshkikj          =  -1.66      176  |   -0.49 2251 |   -1.17 2868 |   +2.29 1383 |  South Fla.
2798  Max Ortega                =  -1.66       76  |   -1.31 2937 |   -0.35 2117 |  -25.06 3174 |  Loyola Maryland
2799  Mike Williams             =  -1.66      244  |   -1.60 3079 |   -0.06 1743 |  -20.33 3060 |  Jackson St.
2800  Camaren Sparrow           =  -1.66      255  |   -1.80 3145 |   +0.13 1496 |  -17.90 2993 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Yoda Oke                  =  -1.67      161  |   +0.12 1541 |   -1.78 3157 |  -14.47 2837 |  Sam Houston
2802  Iker Garmendia            =  -1.67      128  |   -1.60 3076 |   -0.07 1762 |  -13.05 2749 |  Elon
2803  Khalon Hudson             =  -1.67       83  |   -0.54 2279 |   -1.13 2843 |  -21.74 3108 |  Presbyterian
2804  Yesan Warren              =  -1.67      118  |   -1.12 2797 |   -0.55 2322 |  -15.23 2870 |  Southern Ind.
2805  TRE.BLASSINGAME           =  -1.67      167  |   -1.01 2719 |   -0.66 2428 |  -11.48 2636 |  William & Mary
2806  Rich Brisco               =  -1.67      285  |   -1.01 2716 |   -0.66 2433 |  -16.29 2926 |  Rider
2807  Sidi Gueye                =  -1.68      131  |   +0.27 1365 |   -1.95 3194 |   -4.08 2014 |  Santa Clara
2808  Andrew Nagy               =  -1.68      220  |   -0.19 1909 |   -1.48 3052 |  -10.69 2580 |  North Dakota St.
2809  Noa Zemljić               =  -1.68       70  |   -1.41 2993 |   -0.26 2008 |  -17.81 2986 |  Massachusetts
2810  Alfredo Addesa            =  -1.68       86  |   -0.72 2469 |   -0.96 2703 |  -15.10 2863 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Josh Holloway             =  -1.68      116  |   -0.72 2474 |   -0.96 2699 |  -11.15 2617 |  Memphis
2812  Bobby Cannon              =  -1.68      154  |   -1.33 2942 |   -0.35 2123 |  -27.73 3215 |  Alcorn
2813  Nas Hart                  =  -1.68      205  |   -1.58 3068 |   -0.10 1800 |   -8.60 2407 |  Quinnipiac
2814  Malek Archie              =  -1.69      102  |   -0.73 2488 |   -0.96 2697 |  -22.78 3134 |  Lindenwood
2815  Carlos Lopez              =  -1.69       71  |   -0.41 2158 |   -1.28 2935 |  -23.15 3141 |  Hofstra
2816  Daquan Davis              =  -1.69      345  |   -0.90 2615 |   -0.78 2549 |  -12.67 2721 |  LIU
2817  Damien King               =  -1.69      176  |   -1.49 3027 |   -0.20 1926 |  -15.65 2889 |  Le Moyne
2818  Omer Suljanovic           =  -1.69      108  |   -0.15 1856 |   -1.54 3074 |   -6.97 2275 |  UC Davis
2819  Christian Barnes          =  -1.70       95  |   -1.19 2848 |   -0.51 2289 |  -16.43 2932 |  South Carolina St.
2820  CJ Geathers               =  -1.70      130  |   +1.02  667 |   -2.72 3272 |   -3.70 1981 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Symon Ghai                =  -1.71       71  |   -0.96 2666 |   -0.75 2514 |  -18.11 3001 |  Northwestern
2822  Mason Abittan             =  -1.71      249  |   +0.08 1587 |   -1.79 3160 |  -13.58 2786 |  Weber St.
2823  Jaroslavs Pihtovs         =  -1.71       69  |   -0.45 2197 |   -1.26 2929 |  -13.10 2751 |  San Francisco
2824  Jah'Likai King            =  -1.71      259  |   -0.08 1783 |   -1.63 3111 |   -8.80 2424 |  Little Rock
2825  De'Undrae Perteete        =  -1.71      130  |   -1.67 3101 |   -0.04 1725 |  -11.82 2666 |  UC Riverside
2826  Cornelius Robinson Jr.    =  -1.72      151  |   -1.35 2955 |   -0.37 2137 |  -16.47 2933 |  Hampton
2827  EJ McQuillan              =  -1.72       79  |   -1.34 2950 |   -0.38 2145 |  -15.11 2864 |  Indiana St.
2828  Tanner Thomas             =  -1.72      232  |   -0.82 2549 |   -0.90 2647 |  -12.20 2687 |  Hofstra
2829  Jordan Wright             =  -1.72       78  |   -1.80 3143 |   +0.08 1570 |  -12.71 2726 |  Eastern Mich.
2830  Timeo Pons                =  -1.72      167  |   -0.03 1715 |   -1.69 3132 |  -10.93 2599 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Steven Solano             =  -1.72       74  |   -0.99 2699 |   -0.73 2501 |  -19.56 3042 |  Delaware
2832  Adrian Petkovic           =  -1.72       95  |   -0.93 2644 |   -0.79 2564 |  -11.87 2670 |  Drexel
2833  Justyn Fernandez          =  -1.72      190  |   -1.06 2752 |   -0.66 2436 |   -1.32 1721 |  UAB
2834  Jahni Summers             =  -1.72      253  |   -0.48 2245 |   -1.25 2924 |   -6.27 2200 |  South Dakota
2835  Tom Beattie               =  -1.73      183  |   -0.05 1739 |   -1.68 3127 |   -9.81 2524 |  UC San Diego
2836  Iliam Fevry               =  -1.73      150  |   -0.45 2210 |   -1.27 2934 |   -8.78 2423 |  South Dakota
2837  Zion Walker               =  -1.73       76  |   -0.58 2324 |   -1.15 2857 |  -20.22 3059 |  Radford
2838  Amont'e Allen-Johnson     =  -1.73      282  |   -0.52 2269 |   -1.21 2898 |   -8.51 2393 |  USC Upstate
2839  Darrion Baker             =  -1.73      153  |   -1.07 2757 |   -0.67 2440 |  -13.58 2787 |  SIUE
2840  Or Ashkenazi              =  -1.73       79  |   -0.26 1998 |   -1.47 3047 |  -26.76 3204 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Treyvon Maddox            =  -1.74      109  |   -1.00 2702 |   -0.74 2505 |   -5.98 2176 |  UNCW
2842  Josh Townley-Thomas       =  -1.74      140  |   -0.89 2608 |   -0.84 2608 |  -11.33 2627 |  South Dakota
2843  Jayden Joseph             =  -1.74      153  |   -1.25 2891 |   -0.49 2270 |  -21.66 3104 |  Florida A&M
2844  Damone King               =  -1.74      180  |   -0.91 2630 |   -0.83 2593 |  -14.18 2823 |  Eastern Ky.
2845  Riley Fox                 =  -1.74      294  |   -1.19 2847 |   -0.55 2326 |   -8.41 2386 |  Yale
2846  Dan Civello               =  -1.74      111  |   -0.67 2412 |   -1.08 2810 |  -13.35 2768 |  Dartmouth
2847  Kam Wylie                 =  -1.74      120  |   -1.10 2788 |   -0.64 2412 |  -20.84 3082 |  Rider
2848  Spence Sims               =  -1.74      298  |   +0.16 1488 |   -1.90 3188 |   -8.07 2365 |  Winthrop
2849  Ja'Corey Robinson         =  -1.75      194  |   -1.95 3188 |   +0.21 1392 |  -10.98 2603 |  Radford
2850  Mekhi Connor              =  -1.75      185  |   -1.51 3039 |   -0.23 1973 |  -15.99 2910 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Phillip Tillman           =  -1.75      304  |   -1.34 2951 |   -0.41 2184 |  -17.89 2991 |  ULM
2852  Miles Newton              =  -1.75       79  |   -1.18 2837 |   -0.58 2354 |  -12.07 2682 |  Northeastern
2853  Jeremy Nyakundi           =  -1.75       83  |   -0.99 2696 |   -0.76 2526 |  -38.29 3271 |  Ark.-Pine Bluff
2854  Tycen McDaniels           =  -1.76      151  |   -0.95 2654 |   -0.81 2586 |   -7.25 2299 |  UT Arlington
2855  Wilguens Junior Exacte    =  -1.76      272  |   -0.91 2629 |   -0.85 2609 |   -9.87 2533 |  Mount St. Mary's
2856  Ibrahim Olajuwon          =  -1.76       75  |   -1.16 2827 |   -0.61 2382 |  -32.42 3249 |  Southern U.
2857  Tyrese Lacey              =  -1.77      154  |   -0.70 2454 |   -1.07 2802 |  -12.95 2744 |  Little Rock
2858  Omer Hamama               =  -1.77      124  |   -0.48 2248 |   -1.29 2940 |  -17.05 2960 |  Eastern Ky.
2859  Ben Eisendrath            =  -1.77      260  |   -1.08 2769 |   -0.69 2461 |  -11.54 2647 |  Harvard
2860  Caleb Cameron             =  -1.77      255  |   -0.42 2170 |   -1.35 2968 |  -22.90 3136 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Je'kel Cotton             =  -1.77      111  |   +0.13 1528 |   -1.90 3187 |  -20.85 3083 |  Detroit Mercy
2862  Miles Klapper             =  -1.78      230  |   -0.59 2343 |   -1.19 2881 |  -10.02 2545 |  Idaho
2863  Sean Morgan               =  -1.78      114  |   -0.54 2282 |   -1.24 2918 |  -27.53 3213 |  Stetson
2864  Antoine Shannon           =  -1.78      128  |   -1.48 3022 |   -0.30 2048 |  -15.65 2890 |  Grambling
2865  Ladji Dembele             =  -1.78      156  |   +0.20 1455 |   -1.98 3200 |  -12.38 2698 |  Washington St.
2866  Tyler Ringgold            =  -1.78      280  |   +0.01 1670 |   -1.79 3158 |   -4.32 2038 |  Tulane
2867  Mazi Mosley               =  -1.78      267  |   -1.35 2958 |   -0.43 2201 |   -0.81 1673 |  LMU (CA)
2868  Rajan Roberts             =  -1.78      124  |   -0.56 2306 |   -1.22 2908 |   -6.24 2198 |  Valparaiso
2869  Will Gerdes               =  -1.79      107  |   -0.81 2545 |   -0.97 2716 |  -17.59 2978 |  UNI
2870  Griffin Barrouk           =  -1.79      249  |   +1.37  440 |   -3.16 3282 |   -7.15 2292 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Villiam Garcia Adsten     =  -1.79      152  |   -2.20 3224 |   +0.40 1153 |  -13.39 2774 |  Maine
2872  Oswin Erhunmwunse         =  -1.79      124  |   -1.00 2706 |   -0.79 2571 |   -4.46 2051 |  Creighton
2873  Jayden Thomas             =  -1.80      150  |   -0.28 2011 |   -1.52 3067 |  -18.08 3000 |  UIW
2874  Martins Kilups            =  -1.80      112  |   -0.20 1916 |   -1.60 3095 |  -16.90 2950 |  Oral Roberts
2875  Leandro Gysel             =  -1.81      226  |   -1.62 3082 |   -0.19 1908 |  -13.98 2816 |  Le Moyne
2876  Atuka Bakhtadze           =  -1.81      146  |   -0.79 2533 |   -1.01 2748 |   -7.53 2324 |  Kansas City
2877  Tyler Jones               =  -1.81      336  |   -1.85 3160 |   +0.04 1618 |   -6.78 2257 |  UAlbany
2878  Leon Horner               =  -1.81      245  |   +0.50 1122 |   -2.31 3249 |   -8.08 2367 |  Jacksonville St.
2879  Jaxon Olvera              =  -1.82      239  |   -0.46 2220 |   -1.36 2974 |   -8.51 2392 |  Portland
2880  Aaron Davis               =  -1.82      145  |   -2.06 3205 |   +0.24 1347 |  -17.46 2973 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Caleb Crawford            =  -1.82      166  |   -0.42 2166 |   -1.40 3011 |   -9.69 2510 |  Maine
2882  Greg Grays Jr.            =  -1.82      119  |   -0.86 2594 |   -0.96 2696 |  -21.20 3092 |  Detroit Mercy
2883  Dehrio McCaskill          =  -1.82      193  |   -0.99 2691 |   -0.84 2602 |  -12.71 2727 |  SIUE
2884  Landren Blocker           =  -1.82      108  |   -0.62 2378 |   -1.20 2889 |  -24.02 3148 |  Southeast Mo. St.
2885  Zine Eddine Bedri         =  -1.83      122  |   -0.54 2286 |   -1.28 2937 |   -6.89 2267 |  San Jose St.
2886  Levi Beckwith             =  -1.83      159  |   -1.14 2808 |   -0.69 2460 |  -24.64 3164 |  UMES
2887  Cameron Johnson           =  -1.83      263  |   -1.99 3195 |   +0.16 1473 |  -13.53 2784 |  Mercyhurst
2888  Shay Stephens             =  -1.83      197  |   -0.67 2424 |   -1.15 2859 |  -13.38 2773 |  Western Ill.
2889  Drew Fuquay               =  -1.83      123  |   -1.24 2877 |   -0.59 2369 |  -17.83 2988 |  Coastal Carolina
2890  Always Wright             =  -1.83      115  |   -0.04 1734 |   -1.80 3162 |  -13.88 2805 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Collin Tanner             =  -1.84       92  |   -1.16 2832 |   -0.67 2448 |  -11.81 2665 |  Richmond
2892  Dylan Anderson            =  -1.84       99  |   -1.09 2774 |   -0.75 2516 |  -22.46 3125 |  Northern Ariz.
2893  Ryan Archey               =  -1.85      141  |   -0.84 2565 |   -1.01 2743 |  -16.23 2924 |  N.C. Central
2894  Ollie Engen               =  -1.85      355  |   -1.10 2784 |   -0.75 2517 |   -5.08 2101 |  UAlbany
2895  Keziah Ekissi             =  -1.85      193  |   -0.75 2499 |   -1.10 2830 |   -6.99 2277 |  CSUN
2896  Max Frazier               =  -1.85      231  |   -2.01 3201 |   +0.16 1470 |  -14.65 2843 |  Hampton
2897  Fontaine Williams, Jr.    =  -1.85      230  |   -0.59 2348 |   -1.26 2928 |  -16.57 2939 |  Southeast Mo. St.
2898  D'Aundre Samuels          =  -1.85      188  |   -0.50 2254 |   -1.35 2973 |   -5.13 2103 |  Houston Christian
2899  Joel Cwik                 =  -1.86      129  |   -1.35 2962 |   -0.50 2283 |  -18.50 3016 |  Winthrop
2900  Christian Jones           =  -1.86      316  |   -0.69 2434 |   -1.17 2872 |   -4.55 2058 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Eltramon Smith            =  -1.86      328  |   -0.47 2233 |   -1.39 3008 |   -5.28 2116 |  Ga. Southern
2902  Cayden Ward               =  -1.86      154  |   -0.71 2458 |   -1.16 2863 |  -16.93 2952 |  Cal Poly
2903  Seth Brown                =  -1.87      215  |   -1.45 3008 |   -0.42 2196 |  -16.50 2935 |  Gardner-Webb
2904  Anthony Igiede            =  -1.87      325  |   +0.04 1627 |   -1.91 3189 |   -7.61 2332 |  Southern Miss.
2905  Delang Muon               =  -1.87      202  |   -0.96 2668 |   -0.91 2664 |   -1.75 1780 |  Arkansas St.
2906  KJ Tenner                 =  -1.88      288  |   -0.85 2577 |   -1.02 2757 |   -4.16 2020 |  UTSA
2907  Keon Mitchell             =  -1.88      145  |   -1.28 2915 |   -0.60 2377 |  -21.88 3111 |  Norfolk St.
2908  Ezenwa Nwakamma           =  -1.88      137  |   -0.64 2391 |   -1.24 2920 |  -17.17 2961 |  LSU New Orleans
2909  Ja'Caiden Cone            =  -1.88       82  |   -0.80 2539 |   -1.08 2813 |  -17.67 2980 |  South Carolina St.
2910  Connor Dick               =  -1.88       91  |   -1.44 3000 |   -0.44 2214 |  -24.24 3155 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  James Evans Jr.           =  -1.88       92  |   -1.78 3136 |   -0.11 1811 |  -16.50 2934 |  UC Riverside
2912  John Awoke                =  -1.89      156  |   -0.08 1780 |   -1.81 3164 |  -11.30 2625 |  Morgan St.
2913  Tafara Gapare             =  -1.89      241  |   -1.98 3194 |   +0.09 1544 |  -18.47 3014 |  Coppin St.
2914  Devin Booker              =  -1.89      199  |   -0.52 2271 |   -1.37 2988 |   -9.51 2492 |  La Salle
2915  DJ Davis                  =  -1.90      153  |   -0.99 2695 |   -0.90 2650 |  -23.30 3144 |  Jackson St.
2916  Aaron Bliss               =  -1.90      106  |   -0.42 2167 |   -1.47 3050 |  -21.21 3093 |  Utah Tech
2917  Jacob Wassler             =  -1.90      244  |   -0.11 1808 |   -1.79 3159 |  -11.80 2662 |  Bellarmine
2918  D'Andre Harrison          =  -1.90      157  |   -1.19 2849 |   -0.71 2475 |  -20.09 3054 |  Loyola Maryland
2919  Kaden Brown               =  -1.90      247  |   -2.32 3242 |   +0.41 1143 |  -11.67 2656 |  Southern Ind.
2920  Alex Chaikin              =  -1.90      153  |   +0.87  797 |   -2.78 3274 |  -12.72 2728 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Kobe Butler               =  -1.91       76  |   -0.83 2560 |   -1.07 2807 |  -29.28 3230 |  Jackson St.
2922  Keith Richard             =  -1.91      227  |   -1.37 2969 |   -0.54 2314 |   -7.19 2295 |  Morgan St.
2923  Julius Gizzi              =  -1.91      160  |   -0.26 1989 |   -1.65 3121 |  -15.82 2897 |  Bellarmine
2924  Dionte Neal               =  -1.91      245  |   -0.63 2382 |   -1.28 2938 |   -9.09 2452 |  UNC Greensboro
2925  Angel Montas Jr.          =  -1.92      232  |   -0.59 2341 |   -1.33 2960 |   -9.49 2490 |  Toledo
2926  Mark Lavrenov             =  -1.92      215  |   -1.71 3114 |   -0.21 1937 |  -12.30 2693 |  New Mexico St.
2927  Caleb McAbee              =  -1.93       84  |   -1.04 2733 |   -0.89 2640 |  -19.13 3037 |  Campbell
2928  Dywane Chess              =  -1.93      263  |   -0.96 2662 |   -0.98 2718 |   -6.86 2264 |  Marist
2929  Matar Diop                =  -1.93       77  |   -1.19 2850 |   -0.74 2508 |  -27.92 3216 |  Lindenwood
2930  Hunter Caldwell           =  -1.94      201  |   -0.55 2292 |   -1.39 3007 |  -13.37 2772 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Jamai Felt                =  -1.94      111  |   -1.40 2989 |   -0.54 2317 |  -16.13 2917 |  Little Rock
2932  Jaiden Feroah             =  -1.94      255  |   -1.13 2805 |   -0.81 2587 |  -14.90 2852 |  Southern Utah
2933  Magnus Entenmann          =  -1.94      196  |   -0.38 2131 |   -1.57 3080 |  -24.61 3162 |  Stetson
2934  Assane Mbaye              =  -1.95      123  |   -1.73 3119 |   -0.22 1950 |  -25.07 3176 |  Florida A&M
2935  Miles Webb                =  -1.96      229  |   -0.86 2585 |   -1.10 2826 |  -10.67 2579 |  USC Upstate
2936  Brady Kennison            =  -1.96       70  |   -0.59 2344 |   -1.37 2986 |  -24.39 3158 |  Idaho
2937  Reece Hagy                =  -1.96       88  |   -1.10 2786 |   -0.86 2624 |  -15.58 2886 |  IU Indy
2938  Isaac Palmer              =  -1.96       82  |   -1.07 2763 |   -0.89 2641 |  -25.28 3180 |  Idaho St.
2939  JaJuan Nicholls           =  -1.96      203  |   -1.59 3071 |   -0.38 2144 |  -15.43 2881 |  Southern Utah
2940  John Roland               =  -1.97       96  |   -0.77 2521 |   -1.20 2886 |  -20.73 3079 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jaden Schutt              =  -1.97      287  |   -0.90 2613 |   -1.07 2801 |   -8.77 2420 |  Kansas St.
2942  Kevin Stubblefield Jr     =  -1.98      171  |   -1.76 3130 |   -0.22 1949 |  -11.25 2623 |  Missouri St.
2943  Jalen Griffith            =  -1.98      160  |   -1.18 2844 |   -0.80 2576 |  -19.76 3046 |  Eastern Wash.
2944  Maleek Arington           =  -1.98      162  |   -0.96 2670 |   -1.02 2755 |   +0.06 1577 |  Seattle U
2945  Marcus Hall               =  -1.99      315  |   -0.14 1843 |   -1.85 3174 |   -9.46 2485 |  Green Bay
2946  Brock Scholl              =  -1.99       83  |   -1.07 2758 |   -0.92 2672 |  -22.76 3132 |  Omaha
2947  Ayomi Odetoyinbo          =  -1.99       73  |   -2.00 3197 |   +0.00 1665 |  -20.89 3086 |  Colgate
2948  Marquintez Dixon          =  -2.00      110  |   -1.52 3041 |   -0.48 2265 |  -24.37 3157 |  Alabama St.
2949  KJ Greene                 =  -2.00      333  |   -0.39 2136 |   -1.61 3105 |   -3.67 1974 |  Tulane
2950  Deandre Jones             =  -2.01      146  |   -1.56 3064 |   -0.45 2223 |  -18.62 3024 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Bobby Gardner             =  -2.01      270  |   -1.24 2880 |   -0.76 2527 |  -21.47 3098 |  UMES
2952  Xavier Abreu              =  -2.01      182  |   -0.17 1877 |   -1.84 3173 |   -6.89 2266 |  Col. of Charleston
2953  Xander Wedlow             =  -2.01      103  |   -1.50 3034 |   -0.51 2293 |  -25.71 3189 |  Texas Southern
2954  Anthony Breland           =  -2.01      136  |   -0.84 2567 |   -1.17 2873 |  -18.24 3007 |  Southern Utah
2955  Jon Carroll               =  -2.01      239  |   -0.92 2638 |   -1.09 2820 |   -6.12 2190 |  Drake
2956  Quaran McPherson          =  -2.02      182  |   -1.24 2874 |   -0.78 2545 |  -18.92 3033 |  ULM
2957  Meechie White             =  -2.03      136  |   -1.07 2764 |   -0.95 2692 |   -9.42 2481 |  Indiana St.
2958  Coen Collier              =  -2.03      154  |   -1.91 3179 |   -0.11 1817 |  -12.49 2710 |  USC Upstate
2959  Nasir Washington          =  -2.03       80  |   -1.38 2975 |   -0.64 2415 |  -30.46 3239 |  Rider
2960  Rayzhon Bergersen         =  -2.03      143  |   -1.48 3024 |   -0.55 2321 |   -2.85 1894 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Isaac Johnson             =  -2.03      119  |   -1.63 3089 |   -0.40 2172 |  -15.86 2899 |  Manhattan
2962  DeAndre Williams          =  -2.04      323  |   -0.98 2682 |   -1.06 2796 |   -8.67 2412 |  Maine
2963  James Dyson-Merwe         =  -2.04       82  |   -0.99 2697 |   -1.05 2780 |  -18.13 3003 |  Evansville
2964  Jamil Miller              =  -2.06      279  |   -1.39 2987 |   -0.66 2435 |  -16.33 2929 |  Eastern Wash.
2965  Chol Machot               =  -2.06       98  |   -1.26 2900 |   -0.80 2577 |   -7.38 2310 |  Georgetown
2966  Maxime Carrio             =  -2.07       91  |   -1.28 2916 |   -0.79 2558 |  -21.49 3099 |  East Texas A&M
2967  Justin McCarter           =  -2.07      146  |   -0.59 2339 |   -1.49 3056 |  -17.02 2958 |  Eastern Ky.
2968  Cade Orness               =  -2.08      132  |   -1.78 3135 |   -0.30 2056 |  -15.38 2876 |  Mount St. Mary's
2969  Kevin McCarthy            =  -2.08      161  |   -0.72 2471 |   -1.36 2979 |  -15.09 2861 |  Army West Point
2970  Terrence Hampton Jr.      =  -2.08      117  |   -0.91 2627 |   -1.17 2874 |  -24.13 3152 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Guzman Vasilic            =  -2.09      196  |   -0.23 1960 |   -1.85 3175 |  -15.98 2909 |  Cal Poly
2972  Christian Winborne        =  -2.09      198  |   -0.75 2505 |   -1.34 2966 |  -12.45 2704 |  Nicholls
2973  Jalen Carruth             =  -2.09       86  |   +0.02 1658 |   -2.11 3221 |  -17.36 2966 |  Alabama A&M
2974  Adam Boyd                 =  -2.09      182  |   -1.22 2867 |   -0.88 2634 |   -8.40 2384 |  Louisiana Tech
2975  Truman Byrne              =  -2.10      191  |   -0.59 2337 |   -1.51 3064 |  -18.32 3009 |  Lipscomb
2976  Gideon Ekukwai            =  -2.10      143  |   -0.76 2511 |   -1.34 2967 |  -12.33 2696 |  Delaware St.
2977  Isaiah Dorceus            =  -2.11      114  |   -1.53 3050 |   -0.58 2358 |  -23.82 3147 |  Milwaukee
2978  Josh Baldwin              =  -2.12      181  |   -0.50 2257 |   -1.61 3102 |  -14.38 2832 |  William & Mary
2979  Ryan Williams             =  -2.12       88  |   -0.70 2455 |   -1.42 3019 |  -20.11 3055 |  Northeastern
2980  Zion Pipkin               =  -2.12      156  |   -1.55 3057 |   -0.57 2343 |  -16.36 2930 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Ace Valentine             =  -2.12      197  |   -0.59 2345 |   -1.53 3070 |  -18.54 3023 |  Robert Morris
2982  Semaj Carter              =  -2.13       94  |   -1.07 2759 |   -1.06 2797 |  -26.21 3198 |  Montana
2983  Brady Loughlin            =  -2.13      291  |   -1.31 2939 |   -0.81 2590 |   -6.46 2221 |  Brown
2984  Kieran Mullen             =  -2.13      130  |   -1.91 3178 |   -0.22 1953 |   -8.31 2378 |  Fla. Atlantic
2985  Christian Thompson        =  -2.13       76  |   -1.90 3172 |   -0.24 1977 |  -20.55 3070 |  Missouri St.
2986  Jonathan Noudjihidi       =  -2.14       72  |   -1.67 3097 |   -0.47 2245 |  -24.88 3170 |  Saint Peter's
2987  Luke Jungers              =  -2.14      202  |   -1.52 3042 |   -0.62 2397 |   -8.29 2377 |  Iona
2988  Emil Skytta               =  -2.14      141  |   -1.87 3165 |   -0.27 2026 |  -13.00 2747 |  Portland St.
2989  Sublime Gbiegba           =  -2.15      154  |   -0.21 1922 |   -1.94 3193 |  -16.10 2915 |  Vermont
2990  Khayri Dunn               =  -2.15      171  |   -0.07 1771 |   -2.08 3215 |  -15.40 2879 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Andrej Acimovic           =  -2.15      162  |   -0.78 2525 |   -1.38 2995 |  -12.59 2715 |  Missouri St.
2992  Tayeshawn Cunningham-Pemb =  -2.15      219  |   -1.24 2878 |   -0.91 2665 |  -10.44 2566 |  Quinnipiac
2993  Eddie Placer              =  -2.16      190  |   -0.84 2563 |   -1.33 2955 |  -13.64 2792 |  North Florida
2994  Jacob Daniels             =  -2.17      251  |   -0.48 2247 |   -1.69 3130 |  -10.40 2565 |  Wofford
2995  Ryan Pettis               =  -2.17      119  |   -1.67 3103 |   -0.50 2277 |  -29.15 3229 |  Wagner
2996  Justin Jones              =  -2.18      213  |   -2.14 3216 |   -0.04 1722 |  -19.75 3045 |  Norfolk St.
2997  Jayden Mott               =  -2.18      145  |   -1.48 3021 |   -0.70 2469 |  -15.53 2884 |  Central Conn. St.
2998  Jeromy Davis              =  -2.18      189  |   -0.74 2497 |   -1.44 3029 |   -9.52 2493 |  Ga. Southern
2999  John Broom                =  -2.18      273  |   +0.61 1016 |   -2.79 3276 |   -7.36 2309 |  Vermont
3000  Yanis Ndjonga             =  -2.19      234  |   -1.10 2787 |   -1.09 2821 |  -13.35 2769 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Kyrell Shaw               =  -2.19      105  |   -0.89 2610 |   -1.30 2944 |  -22.45 3124 |  Morehead St.
3002  Cole Edelen               =  -2.20      125  |   -1.97 3189 |   -0.23 1967 |   -7.01 2280 |  Fairfield
3003  Fazl Oshodi               =  -2.20      162  |   -1.15 2823 |   -1.05 2776 |   -6.65 2239 |  Marshall
3004  Roderick Williams Jr      =  -2.20      122  |   -0.83 2555 |   -1.37 2993 |  -11.98 2677 |  South Alabama
3005  Olavi Suutela             =  -2.21      112  |   -0.60 2357 |   -1.61 3098 |  -15.38 2877 |  UC San Diego
3006  Alex Montes               =  -2.21      104  |   -1.28 2914 |   -0.93 2677 |  -24.64 3165 |  Florida A&M
3007  Luke Soden                =  -2.21      247  |   +0.14 1515 |   -2.34 3251 |  -15.62 2888 |  Bucknell
3008  Ethan Duncan              =  -2.22      179  |   -1.06 2748 |   -1.16 2864 |   -8.89 2436 |  California Baptist
3009  Alan Gballou              =  -2.22       77  |   -1.20 2854 |   -1.02 2750 |  -28.53 3224 |  Eastern Wash.
3010  Josiah Dunham             =  -2.22      177  |   -1.37 2970 |   -0.85 2612 |  -16.74 2946 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Myles Parker              =  -2.23      152  |   -2.11 3212 |   -0.11 1819 |  -10.77 2586 |  Marist
3012  Khalil Williams           =  -2.23      245  |   -1.39 2986 |   -0.84 2601 |  -13.92 2810 |  Le Moyne
3013  Abdullah Amzil            =  -2.23      130  |   -1.49 3028 |   -0.74 2504 |  -21.77 3109 |  Loyola Maryland
3014  Drey Carter               =  -2.23      149  |   +0.24 1400 |   -2.47 3258 |  -20.76 3080 |  North Ala.
3015  Marsai Mason              =  -2.24      186  |   -2.19 3223 |   -0.06 1740 |  -15.08 2860 |  Lindenwood
3016  Manning Shareef           =  -2.25      167  |   -1.14 2807 |   -1.11 2833 |  -16.05 2912 |  Northern Colo.
3017  Jaylin Payne              =  -2.25       96  |   -1.26 2899 |   -0.99 2725 |  -12.86 2738 |  FIU
3018  Warren Marshall IV        =  -2.26      229  |   -1.09 2775 |   -1.17 2867 |  -19.74 3044 |  Oakland
3019  Dani Pounds               =  -2.26      133  |   -2.16 3219 |   -0.10 1803 |  -18.50 3017 |  Louisiana
3020  Jack Sullivan             =  -2.26      241  |   -1.14 2812 |   -1.12 2836 |  -11.37 2631 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Chris Arias               =  -2.26      222  |   -0.16 1869 |   -2.10 3218 |  -11.94 2675 |  Wofford
3022  Jonas Zilinskas           =  -2.26      118  |   -0.69 2433 |   -1.57 3087 |  -13.79 2798 |  California Baptist
3023  Sayed Sayed               =  -2.27      141  |   -2.59 3264 |   +0.32 1244 |  -24.62 3163 |  Texas Southern
3024  Campbell Blogg            =  -2.27       89  |   -2.68 3266 |   +0.41 1141 |  -24.52 3160 |  Northern Colo.
3025  Raysean Johnson           =  -2.28      142  |   -1.60 3075 |   -0.68 2452 |  -18.69 3027 |  FDU
3026  Ken Walker                =  -2.28      129  |   -0.89 2609 |   -1.38 3004 |  -17.03 2959 |  Saint Peter's
3027  Pearse McGuinn            =  -2.28      106  |   -0.08 1778 |   -2.20 3238 |  -25.80 3191 |  Stonehill
3028  Daniel Johnson            =  -2.28      196  |   -0.61 2360 |   -1.67 3124 |  -18.63 3025 |  Bethune-Cookman
3029  Brett Wright              =  -2.28      153  |   -0.53 2275 |   -1.76 3151 |  -13.20 2758 |  Long Beach St.
3030  Jakai Sanders             =  -2.29      195  |   -1.57 3065 |   -0.73 2498 |  -18.88 3031 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Jovan Ristic              =  -2.30      230  |   -1.39 2978 |   -0.91 2661 |  -14.93 2854 |  UMBC
3032  Elijah Mitchell           =  -2.30      197  |   -1.78 3141 |   -0.52 2300 |  -24.78 3166 |  Prairie View
3033  Daniel Ntambwe            =  -2.30      136  |   -1.27 2906 |   -1.03 2763 |  -26.10 3195 |  Eastern Ill.
3034  Cortez Graham-Howard      =  -2.30      112  |   -0.82 2553 |   -1.48 3053 |  -25.36 3182 |  North Ala.
3035  Mark Butler               =  -2.31      281  |   -1.35 2956 |   -0.97 2709 |  -18.12 3002 |  Rider
3036  Petar Ivancic             =  -2.31      118  |   -1.70 3112 |   -0.61 2388 |  -10.16 2552 |  CSU Bakersfield
3037  Josiah Coleman            =  -2.32      247  |   -3.28 3278 |   +0.97  597 |   -5.84 2167 |  New Hampshire
3038  Michael Collins           =  -2.32      127  |   -0.75 2507 |   -1.57 3081 |   -4.64 2070 |  Lamar University
3039  Keith McKnight            =  -2.32      293  |   -0.90 2616 |   -1.42 3020 |   -9.87 2532 |  Quinnipiac
3040  Tybo Bailey               =  -2.33      182  |   -1.12 2791 |   -1.21 2894 |  -15.38 2875 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Emmett Marquardt          =  -2.33      260  |   -1.55 3059 |   -0.77 2538 |  -17.28 2964 |  Eastern Wash.
3042  Ty Francis                =  -2.33      270  |   -2.58 3263 |   +0.25 1337 |  -13.36 2770 |  Le Moyne
3043  Andrew Crawford           =  -2.33      209  |   -1.39 2979 |   -0.95 2688 |  -14.56 2839 |  Northern Colo.
3044  Marko Markovic            =  -2.34       95  |   -1.89 3169 |   -0.45 2225 |  -25.68 3188 |  East Texas A&M
3045  Luke Kearney              =  -2.34      146  |   -0.48 2243 |   -1.86 3176 |  -16.69 2944 |  Portland St.
3046  Zavier Fitch              =  -2.34      145  |   -0.72 2477 |   -1.62 3106 |  -15.33 2873 |  UNC Greensboro
3047  Xavier Spencer            =  -2.34      232  |   -1.75 3122 |   -0.60 2374 |  -13.28 2765 |  Lindenwood
3048  Jamias Ferere             =  -2.35      154  |   +0.23 1408 |   -2.58 3265 |  -20.58 3072 |  Gardner-Webb
3049  Jayden Moore              =  -2.35      149  |   -1.81 3151 |   -0.54 2315 |  -12.87 2740 |  North Dakota
3050  Saxby Sunderland          =  -2.35      195  |   -1.22 2869 |   -1.13 2845 |  -27.93 3217 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Nasir Muhammad            =  -2.36      209  |   -2.25 3233 |   -0.11 1815 |   -8.23 2373 |  Delaware St.
3052  Keenan Garner             =  -2.37      237  |   +0.01 1663 |   -2.39 3255 |  -11.91 2674 |  Central Mich.
3053  Titas Sargiunas           =  -2.38      283  |   -1.15 2818 |   -1.23 2911 |  -12.95 2743 |  Lipscomb
3054  Dante Kearse              =  -2.40      171  |   -0.24 1964 |   -2.16 3230 |  -17.53 2977 |  Queens (NC)
3055  Jess Esso Essis           =  -2.40      212  |   -1.90 3174 |   -0.49 2272 |  -15.99 2911 |  Cal Poly
3056  John St. Germain III      =  -2.40      131  |   -2.22 3229 |   -0.18 1892 |  -20.58 3071 |  Holy Cross
3057  Kyle Morgan               =  -2.41      190  |   -0.95 2661 |   -1.45 3036 |  -14.85 2851 |  Winthrop
3058  Deshawn Jean-Charles      =  -2.41      134  |   -1.08 2772 |   -1.33 2954 |  -20.48 3068 |  LIU
3059  Justin Hinds              =  -2.42      142  |   -0.98 2688 |   -1.43 3023 |  -10.93 2600 |  Air Force
3060  Thomas Duchamp            =  -2.42      205  |   -1.76 3129 |   -0.66 2431 |  -16.23 2923 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Nate Fouts                =  -2.43      253  |   -1.47 3016 |   -0.96 2698 |  -14.24 2825 |  Canisius
3062  Ty Bevins                 =  -2.43      282  |   -0.47 2227 |   -1.96 3197 |  -17.73 2982 |  Rider
3063  Favour Aire               =  -2.43       85  |   -1.64 3090 |   -0.79 2567 |  -34.46 3258 |  Coppin St.
3064  Aris Rodriguez            =  -2.43      177  |   -1.71 3113 |   -0.72 2491 |  -18.16 3006 |  Utah Tech
3065  Jasteven Walker           =  -2.43       79  |   -1.08 2771 |   -1.35 2970 |  -32.29 3247 |  Alabama St.
3066  Arman Madi                =  -2.44      106  |   -1.86 3162 |   -0.58 2353 |  -22.26 3120 |  Sacramento St.
3067  Tayshaun Wells            =  -2.44      176  |   -1.09 2773 |   -1.35 2971 |  -20.35 3061 |  Gardner-Webb
3068  AJ Dent                   =  -2.44      279  |   -2.35 3245 |   -0.09 1785 |  -12.74 2729 |  Nicholls
3069  Ace Flagg                 =  -2.44      288  |   -1.61 3080 |   -0.83 2600 |   -9.98 2542 |  Maine
3070  Jayden Kelsey             =  -2.45      156  |   -1.24 2881 |   -1.20 2890 |  -11.88 2672 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Victor Ezeh               =  -2.45      198  |   -1.81 3148 |   -0.65 2417 |  -22.99 3140 |  UMES
3072  Kendall Blue              =  -2.46      158  |   -0.69 2445 |   -1.76 3155 |   -9.55 2498 |  St. Thomas (MN)
3073  Kenneth Chime             =  -2.46      206  |   -0.47 2229 |   -1.99 3202 |  -16.52 2938 |  West Ga.
3074  Kobe Edwards              =  -2.46       92  |   -0.92 2635 |   -1.54 3072 |  -18.53 3020 |  Col. of Charleston
3075  Jozohn Price              =  -2.46       99  |   -0.71 2467 |   -1.75 3147 |  -27.03 3209 |  N.C. Central
3076  Daveyon Lydner            =  -2.46      106  |   -1.13 2803 |   -1.33 2959 |  -26.71 3202 |  Coppin St.
3077  Denver Anglin             =  -2.47      279  |   -0.85 2580 |   -1.61 3101 |   -7.93 2356 |  Merrimack
3078  Christian Valarezo        =  -2.47      131  |   -0.46 2215 |   -2.01 3207 |  -19.28 3039 |  West Florida
3079  Ahmad Torrence            =  -2.47      103  |   -1.92 3181 |   -0.55 2323 |  -26.79 3206 |  Norfolk St.
3080  Paul McMillan IV          =  -2.47      184  |   -0.90 2622 |   -1.57 3083 |  -21.56 3101 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Jordan Pennick            =  -2.48      282  |   -1.31 2938 |   -1.17 2866 |  -10.90 2596 |  Navy
3082  Ewan Steele               =  -2.48      121  |   -2.22 3228 |   -0.26 2009 |  -25.66 3187 |  Stonehill
3083  Ethan Blackmon            =  -2.48       98  |   -1.67 3102 |   -0.81 2585 |  -18.35 3013 |  Louisiana Tech
3084  Sean Griffin              =  -2.48      120  |   -1.69 3109 |   -0.79 2559 |  -21.35 3094 |  Navy
3085  Ayden Carter              =  -2.49      224  |   -0.36 2114 |   -2.12 3223 |  -18.86 3029 |  Detroit Mercy
3086  Sebastien Emenalo         =  -2.49      128  |   -1.98 3193 |   -0.52 2294 |  -25.08 3177 |  Loyola Maryland
3087  Trent Edwards             =  -2.49      247  |   -2.93 3272 |   +0.44 1110 |   -9.42 2480 |  Morgan St.
3088  Deven Bates               =  -2.50       92  |   -1.22 2871 |   -1.28 2936 |  -18.97 3034 |  Louisiana Tech
3089  Nick Richart              =  -2.51      112  |   -1.27 2910 |   -1.24 2919 |  -14.62 2842 |  California Baptist
3090  Ibrahima Traore           =  -2.51      207  |   -2.27 3237 |   -0.24 1981 |   -9.98 2541 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Rocco Lamuno              =  -2.52      295  |   -1.06 2750 |   -1.46 3043 |  -16.21 2922 |  Bucknell
3092  J.C. Riley Jr.            =  -2.52       79  |   -0.43 2180 |   -2.09 3216 |  -31.79 3244 |  Norfolk St.
3093  Shelton Henton            =  -2.52      171  |   -0.95 2658 |   -1.57 3085 |  -11.48 2638 |  Lafayette
3094  Sean Van Dorn Jr.         =  -2.53      104  |   -0.30 2040 |   -2.22 3241 |  -35.88 3263 |  Southern U.
3095  Julien Smith              =  -2.53       93  |   -3.07 3275 |   +0.55 1003 |  -22.50 3126 |  Mount St. Mary's
3096  Kelcy Phipps              =  -2.53      223  |   -1.39 2981 |   -1.14 2851 |  -13.03 2748 |  UNC Asheville
3097  Hussain Williams          =  -2.53      143  |   -1.73 3118 |   -0.80 2574 |  -23.19 3142 |  Coppin St.
3098  Alphonzo Billups III      =  -2.53      295  |   -0.82 2554 |   -1.71 3138 |   -6.47 2222 |  Longwood
3099  Jo Van Buggenhout         =  -2.53       92  |   -1.59 3070 |   -0.94 2684 |  -21.67 3105 |  Sacred Heart
3100  Trey Simpson              =  -2.53      115  |   -1.77 3133 |   -0.77 2528 |  -14.21 2824 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Royal Blue Smith          =  -2.54      122  |   -0.58 2321 |   -1.96 3196 |  -10.48 2568 |  Arkansas St.
3102  Chandler Davis            =  -2.54      149  |   -1.83 3156 |   -0.71 2480 |  -25.72 3190 |  Florida A&M
3103  Rontavious Blackshear     =  -2.55      109  |   -1.49 3026 |   -1.06 2788 |  -21.65 3103 |  Niagara
3104  Augustine Ekwe            =  -2.55      304  |   -1.80 3144 |   -0.75 2515 |  -15.59 2887 |  Weber St.
3105  Chase Dawson              =  -2.55      281  |   -0.44 2189 |   -2.11 3220 |  -13.23 2760 |  Morehead St.
3106  Camden Thompson           =  -2.58      212  |   -0.80 2538 |   -1.78 3156 |  -22.62 3128 |  Oakland
3107  Dom Clay                  =  -2.58      158  |   -2.20 3226 |   -0.38 2147 |  -17.74 2983 |  Lindenwood
3108  Jacoi Hutchinson          =  -2.59      280  |   -1.46 3012 |   -1.14 2847 |  -11.58 2651 |  Troy
3109  Shaedon Simpson           =  -2.60      104  |   -1.50 3033 |   -1.10 2829 |  -21.95 3113 |  Saint Peter's
3110  Roman Miller              =  -2.60       77  |   -0.92 2639 |   -1.68 3126 |  -37.71 3270 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Papa Kounta               =  -2.61       84  |   -1.05 2740 |   -1.57 3082 |  -23.36 3145 |  UAlbany
3112  Cam Amboree               =  -2.61      131  |   -0.97 2678 |   -1.64 3115 |  -32.50 3250 |  Southern U.
3113  Isaiah Griffin            =  -2.62      279  |   -1.49 3031 |   -1.12 2838 |  -22.21 3118 |  UMES
3114  Jalen Calloway            =  -2.62      183  |   -0.40 2147 |   -2.22 3240 |  -26.78 3205 |  Eastern Ill.
3115  Zach Kraft                =  -2.62      217  |   -0.61 2362 |   -2.01 3206 |   -8.86 2434 |  North Dakota
3116  Jordan Muller             =  -2.62      268  |   -0.88 2600 |   -1.74 3143 |   -7.54 2326 |  California Baptist
3117  Jackson Seastrunk         =  -2.63      107  |   -0.69 2443 |   -1.94 3192 |  -19.93 3051 |  Bradley
3118  Devon Malcolm             =  -2.63      140  |   -3.16 3276 |   +0.53 1011 |  -14.99 2855 |  UC Riverside
3119  Bahsil Laster             =  -2.64      291  |   -1.53 3048 |   -1.10 2831 |  -18.07 2999 |  Norfolk St.
3120  Cam Estevez               =  -2.64      181  |   -2.01 3200 |   -0.63 2404 |  -29.48 3231 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Devon Arlington           =  -2.64      208  |   -2.14 3218 |   -0.49 2275 |  -16.94 2953 |  Stonehill
3122  Jamyron Keller            =  -2.65      170  |   -1.62 3084 |   -1.02 2756 |  -16.52 2937 |  Louisiana
3123  Andre Pasha               =  -2.65      243  |   -1.94 3187 |   -0.71 2474 |  -10.20 2554 |  Bryant
3124  Kyle Pock                 =  -2.65       73  |   -1.00 2705 |   -1.65 3118 |  -27.09 3211 |  UNI
3125  Nassim Mashhour           =  -2.66      355  |   -0.30 2036 |   -2.36 3254 |  -19.81 3048 |  Oakland
3126  Jamie Phillips Jr.        =  -2.67      245  |   +0.32 1313 |   -2.99 3280 |  -17.41 2970 |  Jacksonville
3127  Nick Jones                =  -2.68      190  |   -0.92 2633 |   -1.76 3153 |  -18.33 3012 |  LSU New Orleans
3128  Trenton Walters           =  -2.68       94  |   -1.80 3147 |   -0.88 2637 |  -26.84 3207 |  Niagara
3129  Joshua DeCady             =  -2.69      238  |   -1.12 2794 |   -1.57 3086 |  -14.76 2848 |  Hofstra
3130  Nigel Thomas              =  -2.69      126  |   -1.46 3013 |   -1.23 2910 |  -35.34 3261 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Trey Perry                =  -2.69      254  |   -1.55 3055 |   -1.15 2854 |  -13.98 2815 |  Coastal Carolina
3132  JJ Starling               =  -2.71      222  |   -1.55 3058 |   -1.16 2860 |  -13.88 2806 |  Buffalo
3133  Cham Okey                 =  -2.72      213  |   -1.26 2897 |   -1.46 3039 |  -16.63 2941 |  LSU New Orleans
3134  Derrian Ford              =  -2.72      263  |   -0.37 2125 |   -2.35 3253 |   -8.97 2446 |  Temple
3135  Rocco Awad                =  -2.73      202  |   -2.54 3257 |   -0.19 1912 |  -20.18 3058 |  NJIT
3136  Dyllan Thompson           =  -2.73      123  |   -0.46 2221 |   -2.27 3245 |  -24.14 3153 |  Weber St.
3137  Jhace Johnson             =  -2.74      196  |   -1.68 3105 |   -1.06 2791 |  -14.13 2821 |  Central Conn. St.
3138  Aaron Powell              =  -2.74      182  |   -2.14 3217 |   -0.60 2372 |  -18.49 3015 |  Weber St.
3139  Braylon Jackson           =  -2.74       75  |   -1.67 3100 |   -1.07 2800 |  -28.26 3221 |  South Carolina St.
3140  Jude Haigh                =  -2.74      141  |   -1.30 2925 |   -1.44 3031 |  -22.67 3130 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Brendan Johnson           =  -2.74      311  |   -1.97 3190 |   -0.77 2537 |  -19.54 3041 |  Coppin St.
3142  Devin Dinkins             =  -2.75      100  |   -1.72 3115 |   -1.03 2762 |  -19.15 3038 |  Delaware
3143  Khalil Farmer             =  -2.76      305  |   -1.01 2718 |   -1.75 3148 |  -18.32 3010 |  Rider
3144  Anthony Arrington, Jr.    =  -2.76      233  |   -1.39 2983 |   -1.37 2989 |  -13.43 2777 |  Mount St. Mary's
3145  Jaylen Cross              =  -2.77      233  |   -1.21 2864 |   -1.56 3076 |  -13.56 2785 |  Coastal Carolina
3146  Dramane Camara            =  -2.78      194  |   -1.20 2855 |   -1.58 3088 |  -21.53 3100 |  Norfolk St.
3147  Geon Hutchins             =  -2.79      165  |   -2.00 3198 |   -0.78 2548 |  -16.97 2954 |  UNI
3148  Godswill Erheriene        =  -2.79      264  |   -1.11 2789 |   -1.68 3125 |  -17.43 2972 |  UIW
3149  Jaden Ellis               =  -2.80      125  |   -1.41 2992 |   -1.40 3010 |  -18.52 3018 |  Army West Point
3150  Antonio Baker Jr.         =  -2.81       96  |   -0.76 2510 |   -2.05 3212 |  -37.54 3267 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Jaylen Wharton            =  -2.81       97  |   -1.45 3006 |   -1.36 2980 |  -37.49 3266 |  Prairie View
3152  Michael Wilson Jr.        =  -2.82      353  |   -1.66 3094 |   -1.16 2862 |  -13.16 2756 |  Canisius
3153  Aaron Hall                =  -2.82       92  |   -2.12 3213 |   -0.70 2470 |  -37.63 3268 |  Southern U.
3154  Jermaine Coleman          =  -2.82      109  |   -1.45 3007 |   -1.38 2994 |  -24.18 3154 |  Youngstown St.
3155  Rob Diaz III              =  -2.84      272  |   -0.85 2570 |   -1.99 3203 |  -11.83 2667 |  North Dakota St.
3156  Jah-Mel Bruce             =  -2.85      166  |   -1.35 2959 |   -1.50 3057 |  -19.52 3040 |  Nicholls
3157  Tayvion Tangiora          =  -2.85       96  |   -1.66 3095 |   -1.19 2882 |  -26.58 3200 |  Morehead St.
3158  London Maiden             =  -2.86      215  |   -2.23 3230 |   -0.63 2405 |  -21.01 3087 |  Detroit Mercy
3159  Langston Reynolds         =  -2.87      253  |   -1.92 3182 |   -0.95 2687 |  -13.66 2793 |  Northern Colo.
3160  Tanner Cuff               =  -2.87      154  |   -1.40 2991 |   -1.47 3046 |  -10.62 2573 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Quron Elliott             =  -2.87      216  |   -0.69 2447 |   -2.18 3234 |  -14.40 2833 |  Manhattan
3162  Jordan Lowery             =  -2.88      172  |   -1.13 2800 |   -1.74 3145 |  -20.81 3081 |  Cleveland St.
3163  Kedrick Osby              =  -2.88      219  |   -1.82 3153 |   -1.06 2790 |  -17.90 2992 |  LSU New Orleans
3164  Ta'Zir Smith              =  -2.89      220  |   -2.12 3215 |   -0.77 2529 |  -17.97 2995 |  Robert Morris
3165  Chris Fields Jr.          =  -2.91      348  |   -0.87 2598 |   -2.03 3211 |  -20.65 3076 |  Oakland
3166  Tanner Vogel              =  -2.92      202  |   -0.31 2049 |   -2.61 3267 |  -28.89 3227 |  Eastern Ill.
3167  Armari Carraway           =  -2.94      108  |   -0.99 2698 |   -1.95 3195 |  -28.15 3220 |  Chicago St.
3168  Jacen Holloway            =  -2.95      312  |   -2.46 3251 |   -0.48 2262 |   -8.97 2447 |  Army West Point
3169  Anton Safin               =  -2.95       82  |   -1.26 2894 |   -1.69 3129 |  -25.22 3178 |  California Baptist
3170  Willie Foster             =  -2.95      223  |   -1.56 3060 |   -1.40 3009 |  -16.13 2918 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Nathan Ojukwu             =  -2.96      120  |   -0.69 2444 |   -2.27 3244 |  -25.03 3172 |  Northwestern St.
3172  B.J. Davis-Ray            =  -2.96      300  |   -2.05 3204 |   -0.92 2667 |  -11.50 2640 |  Northern Ky.
3173  JR Bartelus               =  -2.96      168  |   -2.49 3253 |   -0.47 2244 |  -21.46 3097 |  North Florida
3174  Chris Eagan               =  -2.96       80  |   -1.49 3029 |   -1.47 3048 |  -26.96 3208 |  American
3175  Gabe Pickens              =  -2.97      102  |   -1.22 2870 |   -1.75 3149 |  -25.06 3173 |  New Mexico St.
3176  Tajae Jones               =  -2.99      124  |   -2.01 3199 |   -0.98 2722 |  -35.99 3264 |  Wagner
3177  Tai Hamilton              =  -2.99      102  |   -1.77 3134 |   -1.22 2903 |  -27.28 3212 |  Winthrop
3178  Noah Limol                =  -3.00      101  |   -1.68 3107 |   -1.31 2949 |  -24.08 3151 |  Mount St. Mary's
3179  Mike James                =  -3.00      146  |   -1.30 2930 |   -1.70 3135 |  -28.12 3218 |  Alabama St.
3180  Victor Vanderstraeten     =  -3.01      349  |   -1.45 3004 |   -1.56 3077 |  -16.14 2919 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Caden Hawkins             =  -3.02       76  |   -0.94 2647 |   -2.08 3214 |  -25.29 3181 |  Southern Ill.
3182  Tyler Spratt              =  -3.02      258  |   -1.58 3069 |   -1.43 3025 |  -20.59 3073 |  Detroit Mercy
3183  Khalil Badru              =  -3.02      182  |   -0.43 2175 |   -2.59 3266 |  -16.31 2928 |  Vermont
3184  Trevor Hennig             =  -3.03      173  |   -1.44 3001 |   -1.59 3093 |  -11.80 2663 |  ETSU
3185  Steven Huan               =  -3.04       80  |   -2.55 3258 |   -0.50 2279 |  -33.20 3254 |  UMBC
3186  Kaden Rickard             =  -3.05      128  |   -1.59 3074 |   -1.46 3038 |  -10.91 2598 |  Kennesaw St.
3187  Caleb Williams            =  -3.05      211  |   -0.93 2643 |   -2.13 3224 |  -20.67 3078 |  Jacksonville
3188  Jordan Skyers             =  -3.05      310  |   -1.49 3025 |   -1.57 3084 |  -18.52 3019 |  Norfolk St.
3189  Christian Richardson      =  -3.06      147  |   -1.27 2911 |   -1.79 3161 |  -38.75 3272 |  Alcorn
3190  Dorian McMillian          =  -3.11      276  |   -2.74 3268 |   -0.37 2140 |  -22.21 3119 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Jason Kimbrough Jr.       =  -3.12      267  |   -0.77 2522 |   -2.35 3252 |  -23.23 3143 |  Texas Southern
3192  Kahlil Singleton          =  -3.12      264  |   -1.67 3099 |   -1.45 3037 |  -16.67 2943 |  LSU New Orleans
3193  Deraje Agbaosi            =  -3.14      269  |   -2.57 3262 |   -0.57 2350 |  -16.84 2947 |  Mercyhurst
3194  Sadiku Ibine Ayo          =  -3.15      164  |   -1.42 2996 |   -1.72 3140 |  -14.93 2853 |  Iona
3195  Cole Farrell              =  -3.16      211  |   -1.99 3196 |   -1.16 2865 |  -16.12 2916 |  Niagara
3196  Teon Tindal               =  -3.16      116  |   -1.32 2940 |   -1.84 3172 |  -22.13 3116 |  South Carolina St.
3197  Geoff Sprouse             =  -3.16      293  |   -1.89 3170 |   -1.27 2932 |  -15.97 2908 |  Mercyhurst
3198  Jayme Mitchell Jr.        =  -3.17      153  |   -2.55 3259 |   -0.62 2393 |  -22.20 3117 |  Hampton
3199  Xavier Istomin-Monroe     =  -3.18      148  |   -1.06 2755 |   -2.12 3222 |  -28.76 3226 |  Detroit Mercy
3200  Devin Davenport           =  -3.19      112  |   -1.77 3131 |   -1.42 3018 |  -39.72 3274 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Makoi Mabor Makoi         =  -3.19      203  |   -1.68 3106 |   -1.50 3059 |  -17.77 2984 |  Mercer
3202  Luke Mayberry             =  -3.20      138  |   -2.34 3244 |   -0.85 2622 |  -22.95 3138 |  Navy
3203  Jahmari Hamilton-Brown    =  -3.21      138  |   -1.82 3154 |   -1.39 3006 |  -47.17 3282 |  Ark.-Pine Bluff
3204  Jinwoo Kim                =  -3.23      302  |   -1.49 3030 |   -1.74 3142 |  -14.67 2844 |  Navy
3205  LeBron Thomas             =  -3.23       85  |   -1.62 3086 |   -1.61 3100 |  -31.10 3241 |  Green Bay
3206  Tyrell Bowles             =  -3.24      224  |   -2.56 3260 |   -0.68 2454 |  -18.54 3022 |  LIU
3207  Tymias Williams           =  -3.24      278  |   -1.56 3062 |   -1.68 3128 |  -25.98 3194 |  Mississippi Val.
3208  Ben Kalonji               =  -3.24      192  |   -2.38 3247 |   -0.86 2626 |  -21.69 3106 |  Chicago St.
3209  Kehlin Farooq             =  -3.25      230  |   -0.43 2172 |   -2.82 3277 |  -25.41 3183 |  Texas Southern
3210  John Kelly                =  -3.25      221  |   -2.21 3227 |   -1.04 2770 |  -21.39 3095 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Lance Stone               =  -3.27      221  |   -1.54 3053 |   -1.73 3141 |  -22.30 3121 |  Detroit Mercy
3212  Killian Gribben           =  -3.27      158  |   -2.27 3238 |   -1.01 2740 |  -20.47 3067 |  Maine
3213  Darrion Sutton            =  -3.28      166  |   -0.97 2674 |   -2.31 3248 |  -25.50 3184 |  Southeast Mo. St.
3214  Matt Anglo                =  -3.29      132  |   -1.16 2828 |   -2.13 3225 |  -34.32 3257 |  Mississippi Val.
3215  Justin Page               =  -3.29      167  |   -0.75 2509 |   -2.54 3260 |  -32.22 3246 |  Southern U.
3216  Rex Stirling              =  -3.30      117  |   -1.68 3104 |   -1.62 3107 |  -33.35 3255 |  Jacksonville
3217  Brandon Weston            =  -3.33      192  |   -1.52 3043 |   -1.81 3165 |  -15.86 2898 |  Southern Miss.
3218  Tristen Wilson            =  -3.33      307  |   -2.56 3261 |   -0.77 2532 |  -15.40 2880 |  Holy Cross
3219  Chas Lewless              =  -3.34      220  |   -1.91 3175 |   -1.44 3026 |  -18.06 2998 |  West Ga.
3220  Jackson Skipper           =  -3.35      157  |   -1.38 2972 |   -1.97 3198 |  -24.40 3159 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Clarence Massamba         =  -3.36      207  |   -1.54 3054 |   -1.82 3167 |  -10.06 2547 |  UC Davis
3222  Taj Bryant                =  -3.39      168  |   -3.39 3282 |   +0.00 1662 |  -32.82 3253 |  Wagner
3223  Josh Pratt                =  -3.39      198  |   -1.75 3126 |   -1.64 3114 |   -7.08 2284 |  Columbia
3224  Nikk Williams             =  -3.39      149  |   -2.69 3267 |   -0.70 2467 |  -30.68 3240 |  Jackson St.
3225  Deondrea Lindsey          =  -3.40      159  |   -2.03 3202 |   -1.37 2992 |  -21.10 3088 |  Tennessee St.
3226  Cahmai Crosby             =  -3.41      205  |   -1.81 3149 |   -1.60 3096 |  -19.01 3036 |  Omaha
3227  Jalen Brown               =  -3.41      160  |   -1.53 3049 |   -1.87 3178 |  -25.07 3175 |  Montana
3228  Flash Burton              =  -3.41      253  |   -1.98 3192 |   -1.43 3024 |  -18.15 3005 |  UMBC
3229  Everett Barnes            =  -3.42      130  |   -2.27 3239 |   -1.15 2855 |  -29.89 3234 |  Loyola Maryland
3230  Kaden Stuckey             =  -3.44      139  |   -1.38 2973 |   -2.07 3213 |  -29.05 3228 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Calvin Sirmans            =  -3.47      248  |   -1.27 2904 |   -2.20 3237 |  -32.62 3251 |  Alcorn
3232  Juaquin Dixon             =  -3.47      150  |   -2.30 3241 |   -1.17 2871 |  -24.07 3150 |  West Ga.
3233  Nicholas McLean           =  -3.47      167  |   -1.26 2893 |   -2.21 3239 |  -20.46 3066 |  Queens (NC)
3234  Eddie Cooke III           =  -3.52      184  |   -3.35 3280 |   -0.17 1881 |  -22.44 3123 |  Robert Morris
3235  Devin Ceaser              =  -3.53      190  |   -2.53 3256 |   -1.00 2733 |  -20.65 3075 |  UMBC
3236  Bryce Baker               =  -3.53      330  |   -1.07 2765 |   -2.46 3257 |  -20.07 3053 |  Rider
3237  Josh Powell               =  -3.54      148  |   -1.80 3146 |   -1.75 3146 |  -36.84 3265 |  Alcorn
3238  Mario Tatum, Jr.          =  -3.56      311  |   -1.75 3123 |   -1.81 3163 |  -17.71 2981 |  NJIT
3239  Tory James Jr.            =  -3.56      201  |   -1.92 3180 |   -1.64 3116 |  -29.89 3233 |  Mississippi Val.
3240  Elijah Elliott            =  -3.57      190  |   -1.64 3092 |   -1.92 3191 |  -20.13 3057 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Davius Loury              =  -3.58      137  |   -2.36 3246 |   -1.22 2907 |  -29.85 3232 |  Chicago St.
3242  Grant Whitaker            =  -3.61      132  |   -1.05 2741 |   -2.57 3264 |  -28.32 3222 |  Bellarmine
3243  Alvin Cole                =  -3.64      213  |   -2.98 3274 |   -0.65 2424 |  -28.15 3219 |  UMES
3244  Juok Riak                 =  -3.65      110  |   -1.15 2819 |   -2.50 3259 |  -31.90 3245 |  Southern Utah
3245  Aidan Richard             =  -3.65      319  |   -3.21 3277 |   -0.44 2216 |  -15.81 2896 |  Holy Cross
3246  Bryan Akanmu              =  -3.68       70  |   -1.13 2804 |   -2.55 3262 |  -47.45 3284 |  Chicago St.
3247  James Jones               =  -3.69      194  |   -2.23 3231 |   -1.46 3042 |  -17.81 2987 |  Central Conn. St.
3248  Kean Webb                 =  -3.70      133  |   -2.16 3221 |   -1.54 3071 |  -25.61 3185 |  UAlbany
3249  Vince Buzelis             =  -3.71      284  |   -1.74 3120 |   -1.97 3199 |  -10.75 2585 |  South Dakota
3250  Ries Naugle               =  -3.71      309  |   -2.25 3234 |   -1.46 3045 |  -12.44 2703 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Danny Stephens            =  -3.74      212  |   -2.39 3248 |   -1.35 2972 |  -17.36 2967 |  Western Ill.
3252  Braylhan Thomas           =  -3.77      177  |   -2.17 3222 |   -1.60 3097 |  -34.60 3259 |  Alcorn
3253  Drew McKenna              =  -3.77      196  |   -3.90 3286 |   +0.13 1497 |  -14.82 2849 |  New Hampshire
3254  Trenton Ruth              =  -3.83      210  |   -2.24 3232 |   -1.58 3091 |  -21.74 3107 |  Stonehill
3255  Ralph Martino Jr.         =  -3.86      151  |   -2.27 3236 |   -1.59 3094 |  -31.59 3243 |  Florida A&M
3256  Rayvon Griffith           =  -3.88      194  |   -0.30 2027 |   -3.59 3285 |  -21.61 3102 |  Cleveland St.
3257  Jesse Mcintosh            =  -4.01      144  |   -0.24 1967 |   -3.77 3286 |  -25.97 3193 |  William & Mary
3258  Gabriel Martinez          =  -4.01      234  |   -1.78 3139 |   -2.23 3242 |  -30.14 3236 |  Mississippi Val.
3259  Ben Pearce                =  -4.02      323  |   -2.11 3211 |   -1.91 3190 |  -13.62 2788 |  Manhattan
3260  Dayjaun Anderson          =  -4.04      368  |   -1.33 2945 |   -2.71 3271 |  -20.45 3065 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Jahseem Felton            =  -4.08      136  |   -1.83 3155 |   -2.26 3243 |  -41.02 3276 |  Alcorn
3262  Braylon Johnson           =  -4.08      144  |   -1.16 2825 |   -2.93 3279 |  -48.24 3286 |  Ark.-Pine Bluff
3263  Treven Raymon             =  -4.15      148  |   -2.52 3255 |   -1.63 3109 |  -22.71 3131 |  South Carolina St.
3264  MACALEAB.RICH             =  -4.15      140  |   -2.26 3235 |   -1.89 3183 |  -46.66 3281 |  Ark.-Pine Bluff
3265  Daniel Dormu              =  -4.20      190  |   -1.89 3168 |   -2.31 3247 |  -33.53 3256 |  Southern U.
3266  Preist Ryan               =  -4.23      329  |   -2.86 3271 |   -1.36 2977 |  -15.93 2906 |  Canisius
3267  Trey Thomas               =  -4.28      253  |   -2.12 3214 |   -2.16 3232 |  -32.38 3248 |  Alcorn
3268  Carter Berg-McLean        =  -4.30      210  |   -2.49 3252 |   -1.81 3166 |  -24.55 3161 |  Loyola Maryland
3269  Saadiq Moore              =  -4.32      189  |   -2.34 3243 |   -1.98 3201 |  -31.37 3242 |  UMES
3270  Pavle Stosic              =  -4.32      140  |   -1.54 3051 |   -2.78 3275 |  -30.41 3238 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3271  Malek Robinson            =  -4.33      280  |   -2.50 3254 |   -1.83 3169 |  -20.88 3085 |  Chicago St.
3272  Jaden Miller              =  -4.37      154  |   -1.14 2815 |   -3.23 3283 |  -40.99 3275 |  Eastern Ill.
3273  Karris Bilal              =  -4.48      316  |   -2.79 3270 |   -1.69 3131 |  -24.79 3167 |  Texas Southern
3274  Micah Bell                =  -4.49      159  |   -2.75 3269 |   -1.74 3144 |  -35.55 3262 |  Prairie View
3275  Marqueas Bell             =  -4.51      194  |   -1.83 3158 |   -2.68 3269 |  -26.14 3196 |  Southeast Mo. St.
3276  Jalen Tatum               =  -4.66      333  |   -2.95 3273 |   -1.71 3139 |  -39.51 3273 |  Ark.-Pine Bluff
3277  Jaden Kempson             =  -4.77      287  |   -3.35 3279 |   -1.42 3017 |  -26.65 3201 |  Florida A&M
3278  Kalli Johnson             =  -4.80      181  |   -1.78 3137 |   -3.03 3281 |  -47.26 3283 |  Ark.-Pine Bluff
3279  CJ Smith                  =  -4.81      240  |   -2.16 3220 |   -2.65 3268 |  -43.69 3278 |  Ark.-Pine Bluff
3280  Markus Blackwell          =  -4.91      111  |   -3.39 3283 |   -1.52 3066 |  -46.11 3279 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3281  Clinton Efinda            =  -4.92      335  |   -2.08 3209 |   -2.84 3278 |  -16.99 2956 |  Canisius
3282  Daisean Williford         =  -4.99      267  |   -2.28 3240 |   -2.71 3270 |  -27.71 3214 |  Florida A&M
3283  Patrick O'Brien           =  -4.99      176  |   -3.65 3284 |   -1.34 2962 |  -30.03 3235 |  Bucknell
3284  Ma'Kye Taylor             =  -5.01      222  |   -3.36 3281 |   -1.65 3117 |  -37.65 3269 |  Alcorn
3285  Jai’chaunn Hayes          =  -5.18      260  |   -2.63 3265 |   -2.55 3263 |  -43.63 3277 |  Ark.-Pine Bluff
3286  Creed Williamson          =  -7.07      291  |   -3.74 3285 |   -3.33 3284 |  -47.98 3285 |  Ark.-Pine Bluff
```
