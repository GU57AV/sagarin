# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-02. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 02 Wednesday, 1403 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 64+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.3 points
per 40 minutes; pace = 70.2 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Quinn Ellis               =  +6.72      302  |   +3.87    3 |   +2.85   12 |  +27.35   53 |  St. John's (NY)
   2  Tyler Tanner              =  +6.25      283  |   +2.74   37 |   +3.51    4 |  +32.03   17 |  Vanderbilt
   3  Andrej Stojakovic         =  +6.02      247  |   +5.07    1 |   +0.96  550 |  +34.52    8 |  Illinois
   4  Motiejus Krivas           =  +5.84      264  |   +3.68    8 |   +2.16   59 |  +25.57   78 |  Arizona
   5  Dedan Thomas Jr.          =  +5.59      270  |   +2.93   28 |   +2.66   22 |  +29.27   33 |  Houston
   6  Asim Djulovic             =  +5.33      243  |   +3.76    4 |   +1.57  213 |  +23.61  117 |  Butler
   7  Toni Bryant               =  +5.13      239  |   +2.47   67 |   +2.65   23 |  +32.95   13 |  Missouri
   8  Thijs De Ridder           =  +5.12      285  |   +3.13   19 |   +1.99   94 |  +25.06   85 |  Virginia
   9  Isaac Asuma               =  +5.05      279  |   +3.01   23 |   +2.04   82 |  +20.57  195 |  Minnesota
  10  Cayden Boozer             =  +4.95      177  |   +2.45   71 |   +2.50   31 |  +26.69   63 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Donovan Dent              =  +4.93      329  |   +2.08  131 |   +2.84   13 |  +23.27  122 |  LSU
  12  Austin Goosby             =  +4.90      245  |   +1.15  533 |   +3.75    2 |  +29.18   34 |  Texas
  13  Joseph Tugler             =  +4.83      217  |   +2.59   55 |   +2.24   50 |  +29.80   30 |  Houston
  14  Brady Koehler             =  +4.82      292  |   +3.74    6 |   +1.09  449 |  +19.01  248 |  Notre Dame
  15  Simon Majok               =  +4.82      139  |   +1.78  229 |   +3.04    7 |  +31.92   19 |  Nevada
  16  Tomislav Ivisic           =  +4.71      192  |   +3.74    5 |   +0.96  544 |  +36.19    4 |  Illinois
  17  Jermaine O'Neal Jr.       =  +4.70      143  |   +2.46   69 |   +2.24   49 |  +35.93    5 |  SMU
  18  Sebastian Williams-Adams  =  +4.66      216  |   +2.76   36 |   +1.90  123 |  +33.33   12 |  Vanderbilt
  19  Zavier Zens               =  +4.64      205  |   +3.22   15 |   +1.42  270 |  +33.66   11 |  Illinois
  20  Jaeden Mustaf             =  +4.62      238  |   +1.82  208 |   +2.79   16 |  +27.67   49 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Shelton Henderson         =  +4.61      302  |   +0.84  763 |   +3.76    1 |  +25.60   77 |  Miami (FL)
  22  Eric Dailey Jr.           =  +4.60      253  |   +2.53   59 |   +2.07   77 |  +26.79   62 |  UCLA
  23  Sam Lewis                 =  +4.57      286  |   +2.24  105 |   +2.33   40 |  +23.07  130 |  Virginia
  24  Quentin Coleman           =  +4.57      211  |   +4.10    2 |   +0.48 1026 |  +31.30   21 |  Illinois
  25  Tounde Yessoufou          =  +4.45      231  |   +1.99  159 |   +2.46   32 |  +26.68   64 |  St. John's (NY)
  26  J.P. Estrella             =  +4.41      246  |   +3.60    9 |   +0.82  670 |  +14.69  425 |  Michigan
  27  Tre Singleton             =  +4.40      240  |   +1.52  335 |   +2.88   11 |  +20.17  209 |  Iowa St.
  28  Alijah Arenas             =  +4.38      292  |   +2.70   40 |   +1.69  181 |  +21.00  182 |  Southern California
  29  Baye Ndongo               =  +4.38      268  |   +2.27  104 |   +2.11   70 |  +20.41  203 |  Pittsburgh
  30  Amari Allen               =  +4.36      271  |   +2.41   75 |   +1.95  107 |  +13.84  483 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Ethan Brown               =  +4.34      230  |   +3.24   14 |   +1.10  440 |  +32.16   15 |  Illinois
  32  Michael Ruzic             =  +4.31      218  |   +2.32   88 |   +1.99   95 |  +28.67   39 |  LSU
  33  Chandler Bing             =  +4.28      229  |   +2.97   25 |   +1.31  321 |  +30.66   25 |  Vanderbilt
  34  Kael Combs                =  +4.26      135  |   +2.23  108 |   +2.03   89 |  +34.03   10 |  Iowa
  35  Jaylen Petty              =  +4.25      243  |   +2.03  149 |   +2.21   54 |  +25.83   76 |  UCLA
  36  Jeremy Dent-Smith         =  +4.24      245  |   +3.24   13 |   +1.00  506 |  +18.93  251 |  Saint Mary's (CA)
  37  Pryce Sandfort            =  +4.22      246  |   +3.72    7 |   +0.50  990 |  +22.95  132 |  Nebraska
  38  Jalil Bethea              =  +4.17      178  |   +2.03  150 |   +2.14   63 |  +25.27   82 |  Pittsburgh
  39  Isaiah Johnson            =  +4.16      262  |   +2.27  103 |   +1.90  125 |  +23.80  110 |  Texas
  40  Adam Clark                =  +4.16      254  |   +1.72  254 |   +2.44   35 |  +21.11  175 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Tyran Stokes              =  +4.09      185  |   +1.64  288 |   +2.45   34 |  +24.64   95 |  Kansas
  42  Ace Glass III             =  +4.07      213  |   +2.20  114 |   +1.87  131 |  +32.20   14 |  Vanderbilt
  43  Brandon Williams          =  +4.05      164  |   +2.10  130 |   +1.96  103 |  +34.93    7 |  UCLA
  44  Jeremy Fears Jr.          =  +4.03      233  |   +1.90  186 |   +2.12   68 |  +19.62  227 |  Michigan St.
  45  Chase Foster              =  +4.01      251  |   +2.71   39 |   +1.31  322 |  +20.40  205 |  Pittsburgh
  46  Urban Klavzar             =  +4.01      211  |   +2.67   46 |   +1.34  300 |  +17.95  291 |  Florida
  47  Mercy Miller              =  +3.99      242  |   +3.25   12 |   +0.74  745 |  +27.33   54 |  Houston
  48  Peter Bandelj             =  +3.98      208  |   +1.29  445 |   +2.68   19 |  +20.54  199 |  Nevada
  49  David Punch               =  +3.97      250  |   +2.49   63 |   +1.47  249 |  +25.30   81 |  Texas
  50  Luka Bogavac              =  +3.96      128  |   +2.53   61 |   +1.43  262 |  +30.42   27 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Braylon Mullins           =  +3.95      182  |   +2.58   56 |   +1.36  290 |  +23.72  113 |  UConn
  52  Na'jai Hines              =  +3.94      150  |   +2.65   49 |   +1.29  332 |  +28.20   42 |  UConn
  53  Santiago Trouet           =  +3.90      170  |   +1.80  218 |   +2.11   72 |  +27.04   57 |  Ole Miss
  54  Mo Dioubate               =  +3.90      227  |   +1.64  289 |   +2.26   48 |  +24.90   89 |  LSU
  55  David Iweze               =  +3.90       96  |   +1.92  183 |   +1.98   96 |  +38.56    2 |  Cincinnati
  56  Jake Hall                 =  +3.89      223  |   +2.12  124 |   +1.78  157 |  +17.95  290 |  New Mexico
  57  Jalen Shelley             =  +3.89      227  |   +2.47   68 |   +1.42  271 |  +19.87  218 |  Texas A&M
  58  Matas Vokietaitis         =  +3.88      235  |   +1.57  311 |   +2.31   43 |  +26.38   67 |  Texas
  59  Ivan Kharchenkov          =  +3.85      283  |   +2.67   44 |   +1.17  395 |  +17.96  288 |  Arizona
  60  Dra Gibbs-Lawhorn         =  +3.84      217  |   +1.88  194 |   +1.96  102 |  +23.28  121 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Thomas Haugh              =  +3.84      289  |   +3.06   21 |   +0.78  713 |  +12.33  580 |  Florida
  62  Jonathan Powell           =  +3.83      325  |   +1.76  237 |   +2.07   76 |  +17.47  307 |  Pittsburgh
  63  Damarion Dennis           =  +3.81      157  |   +1.04  603 |   +2.78   17 |  +29.07   35 |  Texas Tech
  64  Caleb Holt                =  +3.81      289  |   +2.67   45 |   +1.14  419 |  +19.69  225 |  Arizona
  65  Cooper Koch               =  +3.81      200  |   +1.93  178 |   +1.88  127 |  +25.96   74 |  Iowa
  66  Trey Kaufman-Renn         =  +3.80      233  |   +0.90  722 |   +2.90   10 |  +21.33  171 |  Kansas
  67  Damon Wilkinson           =  +3.79      148  |   +2.05  142 |   +1.74  164 |  +28.70   38 |  Nebraska
  68  Darren Harris             =  +3.78      244  |   +3.15   18 |   +0.64  839 |  +24.42   99 |  Indiana
  69  Elijah Perryman           =  +3.78      148  |   +2.34   87 |   +1.44  258 |  +26.82   61 |  Cincinnati
  70  Cruz Davis                =  +3.78      275  |   +0.54 1035 |   +3.24    6 |  +20.80  188 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Juke Harris               =  +3.78      230  |   +0.98  647 |   +2.79   15 |  +18.76  256 |  Tennessee
  72  John Mobley Jr.           =  +3.77      288  |   +2.65   50 |   +1.12  428 |  +14.78  420 |  Ohio St.
  73  Dovydas Butka             =  +3.76      275  |   +2.17  116 |   +1.59  210 |  +17.00  333 |  Boise St.
  74  Patrick Ngongba           =  +3.74      225  |   +1.70  258 |   +2.04   85 |  +18.64  259 |  Duke
  75  Jordan Scott              =  +3.73      186  |   +1.57  312 |   +2.16   61 |  +19.07  243 |  Michigan St.
  76  Jacob Walker              =  +3.73      242  |   +2.83   33 |   +0.89  607 |  +21.55  162 |  Oklahoma St.
  77  Sonny Wilson              =  +3.72      319  |   +2.81   34 |   +0.91  593 |  +15.50  399 |  South Fla.
  78  Keanu Dawes               =  +3.72      196  |   +1.75  246 |   +1.97   99 |  +23.94  108 |  Kansas
  79  Dallin Hall               =  +3.70      264  |   +3.01   22 |   +0.69  793 |  +24.40  100 |  Utah St.
  80  Anthony Robinson II       =  +3.70      219  |   +1.98  162 |   +1.72  172 |  +22.78  136 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Layden Blocker            =  +3.70      181  |   +0.74  852 |   +2.96    9 |  +21.60  158 |  DePaul
  82  Vincent Iwuchukwu         =  +3.67      220  |   +3.32   11 |   +0.35 1195 |  +19.02  247 |  Georgetown
  83  Collin Chandler           =  +3.66      241  |   +3.20   16 |   +0.46 1053 |  +18.17  279 |  BYU
  84  Ben Hammond               =  +3.65      245  |   +2.29   97 |   +1.36  291 |  +18.31  271 |  Virginia Tech
  85  Robert Wright III         =  +3.65      123  |   +3.20   17 |   +0.45 1066 |  +29.59   32 |  BYU
  86  Jackson Shelstad          =  +3.64      291  |   +1.60  302 |   +2.04   84 |  +13.08  524 |  Louisville
  87  Paul Djobet               =  +3.62      237  |   +2.60   54 |   +1.03  486 |  +24.97   87 |  Texas St.
  88  Jayden Ross               =  +3.61      203  |   +2.05  143 |   +1.56  218 |  +21.04  180 |  UConn
  89  Rodney Rice               =  +3.58      302  |   +1.56  318 |   +2.02   90 |  +19.61  228 |  Southern California
  90  Stefan Vaaks              =  +3.58      203  |   +2.45   70 |   +1.13  423 |  +31.22   22 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Jacob Cofie               =  +3.58      199  |   +1.23  488 |   +2.35   39 |  +23.67  115 |  Southern California
  92  Trevin Jirak              =  +3.56      132  |   +2.87   31 |   +0.69  799 |  +32.00   18 |  Iowa
  93  Coen Carr                 =  +3.55      173  |   +1.90  189 |   +1.65  194 |  +20.89  185 |  Michigan St.
  94  Narcisse Ngoy             =  +3.55      119  |   +0.57 1002 |   +2.98    8 |  +26.23   70 |  Auburn
  95  Tre White                 =  +3.50      258  |   +1.69  270 |   +1.82  145 |  +19.50  230 |  Kansas
  96  Mason Falslev             =  +3.49      257  |   +3.09   20 |   +0.40 1122 |  +24.33  103 |  Utah St.
  97  Ben Henshall              =  +3.49      191  |   +1.43  371 |   +2.05   81 |  +23.19  124 |  Ole Miss
  98  Antwone Woolfolk          =  +3.47      165  |   +1.26  469 |   +2.21   53 |  +20.08  210 |  Miami (OH)
  99  Martin Somerville         =  +3.44      161  |   +1.99  161 |   +1.46  255 |  +23.19  125 |  West Virginia
 100  Michael Gray Jr.          =  +3.44      154  |   +1.29  450 |   +2.16   60 |  +19.83  220 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Dylan Mingo               =  +3.44      193  |   +1.92  181 |   +1.52  234 |  +20.61  193 |  Baylor
 102  Joe Philon III            =  +3.42      184  |   +1.65  280 |   +1.77  158 |  +28.33   41 |  UCLA
 103  Flory Bidunga             =  +3.42      242  |   +2.96   26 |   +0.46 1050 |  +13.98  473 |  Louisville
 104  Seth Trimble              =  +3.41      235  |   +2.04  148 |   +1.38  288 |  +12.43  569 |  Louisville
 105  Caleb Gaskins             =  +3.41      212  |   +0.99  643 |   +2.42   36 |  +30.14   28 |  Miami (FL)
 106  Evan Ipsaro               =  +3.40      180  |   +2.05  144 |   +1.35  297 |  +19.22  239 |  Miami (OH)
 107  Mason Williams            =  +3.39      211  |   +1.75  244 |   +1.64  197 |  +19.18  240 |  Seattle U
 108  Hampton Sanders           =  +3.39      177  |   +2.49   65 |   +0.89  601 |  +17.72  297 |  Columbia
 109  Brayden Shorter           =  +3.38      207  |   +1.25  479 |   +2.13   66 |  +24.38  101 |  Murray St.
 110  Warren Keel               =  +3.37      192  |   +1.96  170 |   +1.41  272 |   +9.05  818 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Nasir Meyer               =  +3.37      231  |   +1.43  372 |   +1.94  110 |  +19.73  224 |  Wyoming
 112  Adonis Ratliff            =  +3.36      173  |   +1.79  220 |   +1.56  217 |  +27.50   52 |  Southern California
 113  Berke Buyuktuncel         =  +3.35      219  |   +2.22  112 |   +1.13  422 |  +27.68   47 |  Vanderbilt
 114  Samet Yigitoglu           =  +3.35      187  |   +1.93  177 |   +1.42  268 |  +26.60   65 |  Indiana
 115  Josh Clark                =  +3.34      120  |   +1.64  285 |   +1.71  175 |  +28.60   40 |  Marquette
 116  Xavion Staton             =  +3.34      223  |   +2.66   47 |   +0.68  805 |  +23.30  120 |  Oregon St.
 117  Jason Rivera-Torres       =  +3.34      196  |   +1.36  404 |   +1.97   97 |  +18.60  261 |  High Point
 118  Ryder Frost               =  +3.32      122  |   +1.50  345 |   +1.81  147 |  +32.14   16 |  George Washington
 119  Robert Fields             =  +3.31      198  |   +2.34   86 |   +0.97  532 |  +26.34   68 |  Texas St.
 120  Abdi Bashir Jr.           =  +3.30      227  |   +2.35   84 |   +0.95  554 |  +24.73   94 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Ryan Prather Jr.          =  +3.30      249  |   +1.35  413 |   +1.95  105 |  +18.01  287 |  Iowa St.
 122  Gavin Walsh               =  +3.27      248  |   +2.98   24 |   +0.29 1262 |  +13.50  504 |  UNCW
 123  Brent Bland               =  +3.27      162  |   +1.97  165 |   +1.30  328 |  +27.67   48 |  Miami (FL)
 124  JJ Mandaquit              =  +3.26      282  |   +1.84  202 |   +1.42  265 |  +17.72  298 |  Arizona
 125  Tae Simmons               =  +3.26      184  |   +2.37   80 |   +0.89  609 |  +18.03  286 |  San Diego St.
 126  Nojus Indrusaitis         =  +3.26      207  |   +1.92  182 |   +1.34  302 |  +15.79  377 |  California
 127  Ethan Roberts             =  +3.25      250  |   +1.37  401 |   +1.89  126 |  +17.62  304 |  Notre Dame
 128  Blake Barkley             =  +3.25      178  |   +2.23  111 |   +1.02  490 |  +20.90  184 |  Grand Canyon
 129  Kevair Kennedy            =  +3.25      291  |   +2.49   64 |   +0.76  727 |  +13.07  525 |  Wake Forest
 130  Jordan Butler             =  +3.24      131  |   +1.57  315 |   +1.67  188 |  +20.55  197 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  DJ Hall                   =  +3.21      231  |   +2.96   27 |   +0.25 1300 |  +23.77  111 |  Texas St.
 132  Royce Parham              =  +3.19      246  |   +1.49  353 |   +1.70  176 |  +15.72  383 |  Marquette
 133  Chase McCarty             =  +3.19      150  |   +1.26  471 |   +1.93  113 |  +26.88   60 |  Houston
 134  Moustapha Thiam           =  +3.17      196  |   +1.77  233 |   +1.40  277 |  +13.91  480 |  Michigan
 135  Brian Carter Jr.          =  +3.16      200  |   +1.19  504 |   +1.97  100 |  +11.86  622 |  William & Mary
 136  Chance Mallory            =  +3.14      291  |   +2.68   42 |   +0.46 1041 |  +19.47  231 |  Virginia
 137  Tyler Tejada              =  +3.14      212  |   +1.59  307 |   +1.56  221 |  +19.44  233 |  Cincinnati
 138  Cale Jacobsen             =  +3.14      206  |   +0.82  788 |   +2.32   42 |  +20.53  200 |  Nebraska
 139  Armelo Boone              =  +3.12      209  |   +0.83  769 |   +2.29   46 |   +8.45  866 |  Western Ky.
 140  Keyshawn Hall             =  +3.11      278  |   +2.34   85 |   +0.77  716 |  +21.10  176 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jamichael Stillwell       =  +3.11      150  |   +1.31  433 |   +1.80  151 |  +23.03  131 |  Texas Tech
 142  Leroy Blyden Jr.          =  +3.11      258  |   +1.11  560 |   +2.00   92 |  +18.42  266 |  Kansas
 143  Benjamin Bill             =  +3.11      217  |   +1.97  163 |   +1.14  418 |  +18.42  265 |  St. Bonaventure
 144  Kur Teng                  =  +3.11      125  |   +2.30   94 |   +0.81  679 |  +26.08   72 |  Michigan St.
 145  Delrecco Gillespie        =  +3.11      215  |   +1.71  256 |   +1.40  278 |  +23.73  112 |  Houston
 146  RJ Smith                  =  +3.10      113  |   +0.69  896 |   +2.42   37 |  +27.56   51 |  UC Santa Barbara
 147  Miles Sadler              =  +3.10      221  |   +1.88  193 |   +1.22  363 |  +17.67  299 |  West Virginia
 148  Anthony Felesi            =  +3.09      250  |   +0.53 1046 |   +2.56   28 |  +19.39  234 |  Oklahoma St.
 149  Braden Huff               =  +3.09      220  |   +2.24  107 |   +0.85  638 |  +14.18  456 |  Gonzaga
 150  Churchill Abass           =  +3.08      124  |   +2.62   52 |   +0.46 1051 |  +18.97  250 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Acaden Lewis              =  +3.08      334  |   +1.04  602 |   +2.04   86 |  +22.35  146 |  Miami (FL)
 152  Jesse McCulloch           =  +3.07       90  |   +1.76  239 |   +1.31  323 |  +28.75   37 |  Michigan St.
 153  Trent Perry               =  +3.06      236  |   +0.42 1166 |   +2.64   24 |  +24.57   97 |  UCLA
 154  Daniel Freitag            =  +3.06      213  |   +2.27  101 |   +0.79  699 |  +22.20  148 |  Oregon St.
 155  Sadiq White Jr.           =  +3.06      203  |   +1.23  484 |   +1.83  143 |  +14.60  434 |  Syracuse
 156  Lateef Patrick Jr         =  +3.05      247  |   +2.62   53 |   +0.43 1086 |  +12.91  537 |  Fordham
 157  Andrija Jelavic           =  +3.04      214  |   +1.79  223 |   +1.25  350 |  +16.13  360 |  Ohio St.
 158  Dante Allen               =  +3.04      279  |   +1.52  336 |   +1.52  233 |  +22.01  151 |  Miami (FL)
 159  Garrett Sundra            =  +3.03      183  |   +1.61  296 |   +1.42  269 |  +15.82  371 |  James Madison
 160  Kashie Natt               =  +3.03      236  |   +2.08  133 |   +0.95  558 |  +19.33  235 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  John Blackwell            =  +3.02      233  |   +1.15  525 |   +1.87  130 |  +15.78  379 |  Duke
 162  MJ Collins                =  +3.02      238  |   +1.56  317 |   +1.46  253 |  +18.13  283 |  Cincinnati
 163  Kellen Pickett            =  +3.02      221  |   +2.13  123 |   +0.89  608 |  +14.87  417 |  Wright St.
 164  Isaia Howard              =  +3.01      161  |   +1.54  327 |   +1.47  251 |  +24.30  104 |  Iowa
 165  Jeremiah Wilkinson        =  +3.00      168  |   +0.93  690 |   +2.08   75 |  +22.30  147 |  Arkansas
 166  Lucas Morillo             =  +3.00       80  |   +1.76  235 |   +1.23  357 |  +43.74    1 |  Illinois
 167  Aidan Mahaney             =  +2.99      125  |   +2.31   91 |   +0.68  803 |  +25.24   83 |  UC Santa Barbara
 168  Solomon Callaghan         =  +2.98      243  |   +2.10  127 |   +0.88  620 |  +23.99  107 |  Utah St.
 169  Derek Dixon               =  +2.97      298  |   +1.88  195 |   +1.10  441 |  +16.34  355 |  Arizona
 170  Dior Johnson              =  +2.97      304  |   +1.95  172 |   +1.02  494 |   +9.42  784 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Thomas Dowd               =  +2.97      206  |   +0.30 1299 |   +2.66   20 |  +15.72  384 |  Auburn
 172  Tamin Lipsey              =  +2.96      246  |   -0.54 2252 |   +3.51    5 |  +17.65  301 |  Iowa St.
 173  Nikola Kusturica          =  +2.96      253  |   +1.64  286 |   +1.33  306 |  +21.97  152 |  UCLA
 174  Somto Cyril               =  +2.95      207  |   +0.49 1094 |   +2.46   33 |  +26.30   69 |  Miami (FL)
 175  Jayden Reid               =  +2.95      311  |   +1.78  224 |   +1.16  403 |   +9.15  809 |  Memphis
 176  Jamichael Davis           =  +2.94      160  |   +2.37   81 |   +0.57  909 |  +17.37  311 |  Rutgers
 177  Ade Popoola               =  +2.94      188  |   +1.75  243 |   +1.19  387 |  +18.15  282 |  DePaul
 178  Kalek House               =  +2.93      199  |   +0.85  759 |   +2.09   73 |  +17.32  316 |  Xavier
 179  Koree Cotton              =  +2.93      169  |   +1.09  569 |   +1.84  138 |  +21.06  178 |  DePaul
 180  Zaide Lowery              =  +2.92      134  |   +0.12 1496 |   +2.81   14 |  +20.93  183 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  BJ Davis                  =  +2.92      271  |   +0.79  812 |   +2.13   64 |  +11.10  672 |  Creighton
 182  Jacobe Coleman            =  +2.92      188  |   +0.89  729 |   +2.03   88 |   +2.68 1308 |  Sam Houston
 183  Wes Enis                  =  +2.92      288  |   +2.43   73 |   +0.49 1006 |  +10.87  691 |  Creighton
 184  Caden Hinker              =  +2.92      136  |   +2.43   74 |   +0.49 1004 |  +23.62  116 |  Lamar University
 185  Elijah Williams           =  +2.92      164  |   +1.84  201 |   +1.07  456 |  +21.64  156 |  Baylor
 186  Jaylen Crocker-Johnson    =  +2.91      239  |   +2.86   32 |   +0.05 1548 |  +16.92  337 |  Minnesota
 187  Isaac Garrett             =  +2.91      233  |   +1.97  164 |   +0.94  569 |  +17.17  321 |  High Point
 188  Jordan Burks              =  +2.91      205  |   +2.35   83 |   +0.55  936 |  +20.52  202 |  Oklahoma St.
 189  Kimani Hamilton           =  +2.89      233  |   +1.30  441 |   +1.59  208 |  +12.94  534 |  Mississippi St.
 190  Davi Remagen              =  +2.89      205  |   +1.70  259 |   +1.19  384 |  +10.88  689 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Trent Pierce              =  +2.89      234  |   +1.77  234 |   +1.12  429 |  +24.58   96 |  Missouri
 192  Kingston Tosi             =  +2.87      209  |   +1.66  277 |   +1.20  375 |  +23.54  119 |  Utah St.
 193  Landen Joseph             =  +2.86      205  |   +1.12  547 |   +1.74  165 |  +15.36  403 |  Dayton
 194  Corey Hadnot II           =  +2.86      147  |   +0.95  668 |   +1.90  122 |  +29.88   29 |  Houston
 195  Zak Smrekar               =  +2.86      271  |   +1.54  324 |   +1.31  318 |  +14.77  421 |  Boston College
 196  Adrian Myers              =  +2.85      181  |   +0.81  793 |   +2.04   83 |  +14.60  435 |  James Madison
 197  Brandon Bass Jr.          =  +2.85      151  |   +1.97  166 |   +0.87  621 |  +24.23  105 |  Florida St.
 198  Omari Witherspoon         =  +2.84      198  |   +0.15 1469 |   +2.69   18 |  +22.41  143 |  George Washington
 199  Braedan Lue               =  +2.84      144  |   +0.99  633 |   +1.84  137 |  +20.77  190 |  Tennessee
 200  Amadou Seini              =  +2.83      121  |   +0.93  692 |   +1.91  120 |  +24.75   93 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Adrien Stevens            =  +2.83      239  |   +1.64  282 |   +1.19  385 |  +14.64  430 |  Marquette
 202  François Wibaut           =  +2.83      160  |   +1.39  388 |   +1.44  261 |  +19.87  219 |  Penn St.
 203  Markus Burton             =  +2.82      234  |   +2.10  128 |   +0.72  760 |  +22.12  150 |  Indiana
 204  Juan Fernández            =  +2.82      196  |   +1.73  251 |   +1.08  451 |  +17.59  305 |  South Carolina
 205  William Berg              =  +2.81      226  |   +1.54  329 |   +1.27  337 |  +15.35  406 |  Wichita St.
 206  Alex Condon               =  +2.81      257  |   +1.42  376 |   +1.39  282 |  +11.24  663 |  Florida
 207  Jasper Johnson            =  +2.80      159  |   +0.83  778 |   +1.97   98 |  +15.78  380 |  Oregon
 208  Dame Sarr                 =  +2.79      215  |   +1.03  606 |   +1.76  159 |  +16.54  347 |  Duke
 209  Isaiah Denis              =  +2.79      113  |   +1.37  402 |   +1.42  266 |  +21.35  170 |  North Carolina
 210  Tate Sage                 =  +2.79      142  |   +1.31  436 |   +1.48  242 |  +27.02   58 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Luke Almodovar            =  +2.79      185  |   +2.29   96 |   +0.49 1000 |  +11.97  613 |  Memphis
 212  Lachlan Crate             =  +2.78      160  |   +1.31  440 |   +1.47  248 |  +24.00  106 |  Murray St.
 213  Austin Rapp               =  +2.78      172  |   +1.48  356 |   +1.30  326 |  +18.50  263 |  Wisconsin
 214  Mason Bendinger           =  +2.78      119  |   +2.15  121 |   +0.63  844 |  +20.57  196 |  Western Mich.
 215  Arden Conyers             =  +2.77      142  |   +1.13  542 |   +1.64  198 |  +19.08  242 |  Charlotte
 216  Chauncey Wiggins          =  +2.77      104  |   +2.00  157 |   +0.76  722 |  +19.56  229 |  Gonzaga
 217  Jason Crowe Jr            =  +2.76      278  |   +1.84  204 |   +0.92  582 |  +24.37  102 |  Missouri
 218  Preston Edmead            =  +2.76      264  |   +2.89   30 |   -0.12 1783 |  +18.26  276 |  NC State
 219  Jakai Newton              =  +2.75      238  |   +0.80  803 |   +1.95  106 |   +9.58  776 |  UMass Lowell
 220  Zymicah Wilkins           =  +2.75      123  |   +2.55   57 |   +0.20 1361 |  +27.04   56 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Tru Washington            =  +2.75      264  |   +0.67  911 |   +2.08   74 |  +14.41  447 |  Xavier
 222  Roko Prkačin              =  +2.75      232  |   +1.69  265 |   +1.06  465 |  +16.35  354 |  Penn St.
 223  Mihailo Petrovic          =  +2.75      148  |   +1.03  609 |   +1.72  170 |  +14.31  449 |  Seton Hall
 224  Dimp Pernell              =  +2.74      202  |   +1.41  382 |   +1.33  304 |  +24.96   88 |  Texas St.
 225  Taj DeGourville           =  +2.74      130  |   +0.70  882 |   +2.04   87 |  +25.85   75 |  Nebraska
 226  Javan Buchanan            =  +2.73      151  |   +0.94  685 |   +1.80  153 |  +20.80  187 |  West Virginia
 227  Armoni Zeigler            =  +2.72      283  |   +0.91  714 |   +1.82  146 |  +13.70  490 |  Boston College
 228  Mantas Juzenas            =  +2.71      314  |   +2.63   51 |   +0.08 1508 |  +14.47  442 |  Saint Mary's (CA)
 229  Jayden Leverett           =  +2.71       78  |   +1.21  495 |   +1.50  237 |  +37.05    3 |  Vanderbilt
 230  Robert Miller III         =  +2.71      168  |   +1.63  292 |   +1.08  450 |  +25.22   84 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Seydou Traore             =  +2.71      145  |   +1.11  556 |   +1.60  207 |  +20.52  201 |  West Virginia
 232  Will Hornseth             =  +2.70      207  |   +2.53   60 |   +0.17 1407 |  +25.32   80 |  Utah St.
 233  Bryce Lindsay             =  +2.70      217  |   +1.34  415 |   +1.35  293 |  +20.62  192 |  Indiana
 234  Trey Parker               =  +2.69      167  |   +0.81  796 |   +1.88  129 |  +14.91  414 |  Seton Hall
 235  DJ Thomas                 =  +2.68      203  |   +0.72  868 |   +1.96  101 |  +18.42  264 |  TCU
 236  Quentin Jones             =  +2.68      262  |   +1.65  279 |   +1.02  491 |   +7.61  918 |  Saint Louis
 237  Silas Demary Jr.          =  +2.65      204  |   +1.53  332 |   +1.12  427 |  +17.26  318 |  UConn
 238  Marcus Scurry             =  +2.65      142  |   +2.31   90 |   +0.34 1198 |  +13.16  522 |  SFA
 239  Chance Gladden            =  +2.62      218  |   +3.50   10 |   -0.88 2592 |  +13.29  516 |  San Diego St.
 240  Eric Dibami               =  +2.62       93  |   +1.46  360 |   +1.16  405 |  +27.76   46 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Christian Collins         =  +2.61       98  |   +1.82  211 |   +0.80  695 |  +30.92   23 |  Southern California
 242  Johann Grünloh            =  +2.61      304  |   +1.05  591 |   +1.56  220 |  +18.26  277 |  Virginia
 243  Dillon Battie             =  +2.61      200  |   +2.06  139 |   +0.55  935 |  +14.11  462 |  Wichita St.
 244  Gavin Hightower           =  +2.61      186  |   -0.94 2648 |   +3.55    3 |  +14.60  436 |  Providence
 245  Isiah Harwell             =  +2.61      194  |   +1.83  206 |   +0.78  714 |  +14.28  450 |  Gonzaga
 246  Elias Rapieque            =  +2.60      132  |   +0.07 1558 |   +2.53   30 |  +12.57  563 |  Loyola Chicago
 247  Tyler Boston              =  +2.60      258  |   -0.01 1643 |   +2.61   26 |  +15.50  398 |  Seattle U
 248  Taylen Kinney             =  +2.59      231  |   +1.33  423 |   +1.25  349 |  +18.77  255 |  Kansas
 249  Josh Hubbard              =  +2.58      295  |   +1.36  405 |   +1.22  364 |  +10.12  741 |  Mississippi St.
 250  Shaun Arnold              =  +2.58      152  |   +0.46 1125 |   +2.12   67 |  +15.99  367 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Damari Wheeler-Thomas     =  +2.57      271  |   +2.24  106 |   +0.33 1213 |  +14.11  463 |  Boise St.
 252  Karson Templin            =  +2.54      190  |   +1.37  396 |   +1.16  402 |  +22.60  139 |  Utah St.
 253  Christian Gurdak          =  +2.53      198  |   +2.06  138 |   +0.48 1024 |  +12.77  550 |  Rutgers
 254  Thierry Darlan            =  +2.53      177  |   +2.38   78 |   +0.14 1447 |  +12.30  582 |  Santa Clara
 255  Braeden Carrington        =  +2.52      223  |   +1.64  287 |   +0.88  610 |  +14.65  429 |  Wisconsin
 256  Keitenn Bristow           =  +2.52      146  |   +1.18  513 |   +1.34  299 |  +16.98  334 |  Alabama
 257  George Kimble III         =  +2.52      144  |   +1.04  598 |   +1.47  247 |  +17.34  315 |  Auburn
 258  Nikos Chitikoudis         =  +2.51      149  |   +0.23 1378 |   +2.28   47 |  +19.68  226 |  Xavier
 259  Tristan Reed              =  +2.51      162  |   +1.70  257 |   +0.81  677 |  +14.88  416 |  Mississippi St.
 260  Eduardo Klafke            =  +2.50      266  |   +2.70   41 |   -0.19 1870 |  +15.66  391 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Jax Kerr                  =  +2.46      117  |   +1.80  219 |   +0.66  818 |  +17.01  332 |  Saint Louis
 262  Arafan Diane              =  +2.46      121  |   +0.79  808 |   +1.66  191 |  +30.72   24 |  Houston
 263  Rubén Prey                =  +2.46      231  |   +1.45  365 |   +1.01  503 |  +20.34  206 |  St. John's (NY)
 264  Jared Turner              =  +2.45      201  |   +1.81  214 |   +0.64  831 |  +12.06  604 |  Old Dominion
 265  Amari Evans               =  +2.45      174  |   +2.04  147 |   +0.41 1107 |  +26.08   73 |  Texas
 266  Marcus Millender          =  +2.45      246  |   +2.01  156 |   +0.45 1062 |  +12.67  556 |  Georgia
 267  Lincoln Williams          =  +2.45      116  |   +2.11  126 |   +0.34 1199 |  +30.61   26 |  Illinois
 268  Kellen Thames             =  +2.45      179  |   +0.83  779 |   +1.62  204 |  +11.36  656 |  Saint Louis
 269  Damarius Owens            =  +2.44      130  |   +1.17  517 |   +1.28  335 |  +21.62  157 |  Marquette
 270  Amani Hansberry           =  +2.44      243  |   +2.55   58 |   -0.11 1764 |  +14.59  437 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Emmanuel Manyuon          =  +2.44      254  |   +0.11 1503 |   +2.32   41 |   +9.93  753 |  Marshall
 272  Jackson Fields            =  +2.44      239  |   +1.90  190 |   +0.54  956 |  +12.77  549 |  Georgia Tech
 273  Fredrick King             =  +2.44      105  |   +2.05  146 |   +0.39 1146 |  +17.21  320 |  Creighton
 274  Connor May                =  +2.43      120  |   +0.83  775 |   +1.61  205 |  +12.64  559 |  Yale
 275  Rihards Vavers            =  +2.43      274  |   +1.90  188 |   +0.53  963 |   +9.02  822 |  Memphis
 276  Kolby King                =  +2.43      143  |   +1.29  446 |   +1.14  420 |  +17.04  328 |  Auburn
 277  Rylan Griffen             =  +2.43      219  |   +0.37 1222 |   +2.06   78 |  +13.89  482 |  Texas A&M
 278  Kamrin Oriol              =  +2.43      140  |   +1.61  300 |   +0.82  668 |  +17.14  324 |  Akron
 279  Ty Owens                  =  +2.42      209  |   +1.89  192 |   +0.53  964 |  +11.80  627 |  Tennessee Tech
 280  Ben Roseborough           =  +2.41      242  |   +2.01  155 |   +0.40 1124 |  +10.55  714 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Trent Lincoln             =  +2.41      115  |   +1.08  575 |   +1.33  303 |  +24.79   92 |  TCU
 282  Isaac Williams            =  +2.41      196  |   +1.14  534 |   +1.27  340 |  +16.95  335 |  Baylor
 283  Brogan Madson             =  +2.41      153  |   +1.96  168 |   +0.45 1056 |  +11.45  652 |  St. Thomas (MN)
 284  Vangelis Zougris          =  +2.41      250  |   +2.71   38 |   -0.30 2005 |  +15.31  409 |  Saint Mary's (CA)
 285  Kash Polk                 =  +2.40      157  |   +1.15  532 |   +1.26  346 |   +9.20  803 |  Jacksonville St.
 286  Malik Presley             =  +2.40      110  |   +0.91  703 |   +1.49  241 |  +22.55  140 |  George Mason
 287  Ilias Kamardine           =  +2.40      225  |   -0.22 1901 |   +2.63   25 |  +18.32  270 |  Ole Miss
 288  Parker Gerrits            =  +2.39      201  |   +1.07  585 |   +1.33  305 |  +18.27  274 |  Wyoming
 289  Brandon Benjamin          =  +2.39      167  |   +0.20 1420 |   +2.20   56 |  +19.06  244 |  Boston College
 290  Baraka Okojie             =  +2.39      249  |   +0.45 1135 |   +1.94  112 |  +15.76  381 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Braeden Smith             =  +2.39      296  |   +2.40   76 |   -0.02 1653 |  +13.94  475 |  Notre Dame
 292  Garwey Dual               =  +2.38      156  |   +1.69  266 |   +0.69  800 |  +11.91  617 |  Syracuse
 293  Colin Porter              =  +2.37      107  |   +1.62  293 |   +0.75  732 |  +21.12  174 |  Marquette
 294  Leonardo Marangon         =  +2.37      141  |   +0.69  894 |   +1.68  183 |  +15.55  397 |  Providence
 295  Jack Stanton              =  +2.37      178  |   +1.08  577 |   +1.29  331 |   +8.49  861 |  Princeton
 296  Lefteris Liotopoulos      =  +2.36      143  |   +0.83  776 |   +1.54  227 |  +23.70  114 |  St. John's (NY)
 297  Justin Ray                =  +2.36      228  |   +2.66   48 |   -0.29 1996 |  +12.52  566 |  Wake Forest
 298  Joey Chammaa              =  +2.36      272  |   +1.32  432 |   +1.05  474 |   +9.65  771 |  San Jose St.
 299  Latrell Allmond           =  +2.35      131  |   +0.77  820 |   +1.58  211 |  +23.82  109 |  Oklahoma St.
 300  Domen Petrovic            =  +2.35       74  |   +0.41 1180 |   +1.94  111 |  +25.55   79 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Eemeli Yalaho             =  +2.35      147  |   +2.29   98 |   +0.06 1537 |  +20.58  194 |  NC State
 302  Justin Pippen             =  +2.34      251  |   +2.16  117 |   +0.18 1391 |  +12.21  593 |  Ohio St.
 303  Rikus Schulte             =  +2.34      134  |   +1.26  464 |   +1.08  454 |  +17.10  326 |  Fordham
 304  Jordan Ross               =  +2.33      209  |   +1.50  349 |   +0.84  653 |  +11.88  618 |  California
 305  Luigi Suigo               =  +2.33      200  |   +0.78  815 |   +1.55  224 |  +11.83  626 |  Villanova
 306  Tylik Weeks               =  +2.33      278  |   +0.79  809 |   +1.53  228 |   +8.79  839 |  Memphis
 307  Kenny Noland              =  +2.33      107  |   +1.06  587 |   +1.26  343 |  +19.93  216 |  Michigan
 308  Dylan Grant               =  +2.32      162  |   +0.19 1426 |   +2.13   65 |  +15.32  408 |  Charlotte
 309  Tyler Betsey              =  +2.32      227  |   +2.16  118 |   +0.17 1416 |  +14.60  433 |  BYU
 310  Mark Mitchell             =  +2.32      194  |   +1.84  203 |   +0.48 1023 |  +26.09   71 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Styles Phipps             =  +2.32      225  |   +0.59  982 |   +1.73  169 |  +14.19  454 |  Nevada
 312  Sananda Fru               =  +2.31      210  |   -0.26 1941 |   +2.57   27 |  +16.01  365 |  Marquette
 313  Austin Herro              =  +2.31      154  |   +1.61  298 |   +0.70  774 |   +8.91  834 |  St. Thomas (MN)
 314  Kyler Theophile           =  +2.31      178  |   +1.46  359 |   +0.85  640 |  +11.69  636 |  Kennesaw St.
 315  KJ Lewis                  =  +2.30      210  |   +1.49  351 |   +0.81  676 |  +20.55  198 |  Southern California
 316  Gavin Ward                =  +2.30      178  |   +1.11  554 |   +1.19  388 |  +10.60  710 |  William & Mary
 317  Juslin Bodo Bodo          =  +2.30      122  |   +1.75  242 |   +0.55  948 |  +22.88  133 |  Baylor
 318  Arness Lawson             =  +2.30      167  |   +1.33  421 |   +0.96  545 |  +13.95  474 |  Duquesne
 319  Jackson McAndrew          =  +2.29      162  |   +2.45   72 |   -0.15 1814 |  +15.08  412 |  Creighton
 320  Paul McNeil, Jr.          =  +2.28      284  |   +1.85  199 |   +0.43 1084 |  +16.06  364 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Gabriel Pozzato           =  +2.28      158  |   +1.70  262 |   +0.58  903 |  +20.22  208 |  Xavier
 322  Isaac Carr                =  +2.27      223  |   +1.07  584 |   +1.20  378 |  +12.28  584 |  Wake Forest
 323  Darius Bivins             =  +2.27      237  |   +1.75  245 |   +0.52  975 |  +14.90  415 |  Saint Mary's (CA)
 324  Uzziah Buntyn             =  +2.26      120  |   +1.67  275 |   +0.59  884 |  +12.23  591 |  NIU
 325  Brock Harding             =  +2.25      282  |   +1.66  278 |   +0.59  885 |  +12.79  547 |  TCU
 326  Braden East               =  +2.24      114  |   +1.51  341 |   +0.74  744 |  +28.77   36 |  Houston
 327  Azavier Robinson          =  +2.24      171  |   +2.68   43 |   -0.44 2178 |  +23.16  127 |  UCLA
 328  Renars Sondors            =  +2.24      121  |   +2.27  100 |   -0.03 1675 |  +20.40  204 |  Wyoming
 329  Abass Bodija              =  +2.23      215  |   -0.06 1703 |   +2.30   44 |  +10.98  683 |  Fordham
 330  Peyton Law                =  +2.23      195  |   +0.92  700 |   +1.31  319 |   +9.03  819 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Josiah Moseley            =  +2.23      130  |   -0.43 2142 |   +2.66   21 |  +24.82   91 |  Texas Tech
 332  Stas Sivka                =  +2.22      128  |   +1.26  470 |   +0.97  539 |  +14.05  465 |  William & Mary
 333  Bobby Durkin              =  +2.21      231  |   +1.00  627 |   +1.21  369 |  +15.36  405 |  Minnesota
 334  Joe Sterling              =  +2.21      124  |   +1.63  291 |   +0.59  894 |  +26.89   59 |  Texas
 335  Jacob Lanier              =  +2.21      101  |   +1.15  527 |   +1.06  460 |  +27.57   50 |  Nebraska
 336  Ege Demir                 =  +2.21      131  |   +1.21  497 |   +1.01  504 |  +15.47  400 |  Duquesne
 337  Owen Foxwell              =  +2.21      237  |   +1.36  403 |   +0.85  645 |  +13.31  515 |  Wisconsin
 338  Nathan De Sousa           =  +2.21      108  |   +2.30   95 |   -0.09 1746 |  +18.21  278 |  Gonzaga
 339  Nick Janowski             =  +2.21      271  |   +0.61  963 |   +1.60  206 |  +14.03  469 |  Davidson
 340  Oziyah Sellers            =  +2.21      272  |   +1.23  485 |   +0.98  530 |  +13.31  514 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Isaiah West               =  +2.20      148  |   +0.37 1218 |   +1.83  141 |   +9.70  765 |  Belmont
 342  Zayden High               =  +2.20      235  |   +0.85  757 |   +1.35  296 |  +16.12  361 |  South Fla.
 343  Leon Bond III             =  +2.20       92  |   +0.41 1169 |   +1.79  156 |  +23.59  118 |  Iowa St.
 344  Jason Schofield           =  +2.20      170  |   +1.50  344 |   +0.69  790 |  +11.03  678 |  Loyola Chicago
 345  JJ Andrews                =  +2.20      149  |   +1.27  459 |   +0.93  578 |  +17.03  330 |  Arkansas
 346  Niccolo Moretti           =  +2.19      175  |   +1.70  261 |   +0.49  999 |  +17.16  322 |  Lamar University
 347  PJ Haggerty               =  +2.18      290  |   +0.30 1296 |   +1.88  128 |  +13.06  526 |  Texas A&M
 348  Christian Bliss           =  +2.18      186  |   +0.34 1258 |   +1.84  140 |  +13.56  495 |  Stanford
 349  ZZ Clark                  =  +2.18      159  |   +1.02  611 |   +1.15  411 |  +10.74  700 |  William & Mary
 350  Josiah Lake II            =  +2.17      269  |   +1.33  422 |   +0.84  650 |  +18.16  281 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Cavin Holden              =  +2.16      205  |   +1.79  221 |   +0.37 1173 |   +4.78 1121 |  Montana St.
 352  Dorian Grosber            =  +2.16      318  |   +1.45  367 |   +0.71  769 |   +2.01 1385 |  Northeastern
 353  Kyan Evans                =  +2.15      276  |   +0.94  680 |   +1.22  365 |  +13.35  512 |  Minnesota
 354  Mike McNair, Jr.          =  +2.15      215  |   +2.14  122 |   +0.01 1615 |  +10.66  705 |  Maryland
 355  Jacolb Fredson-Cole       =  +2.15      238  |   +1.85  198 |   +0.29 1252 |   +7.81  907 |  Georgia St.
 356  Rowan Brumbaugh           =  +2.14      167  |   +1.18  512 |   +0.97  543 |  +15.81  373 |  SMU
 357  Jordan Pope               =  +2.14      251  |   +1.36  410 |   +0.78  708 |  +14.61  431 |  Texas A&M
 358  Matas Deniusas            =  +2.14      190  |   +1.27  462 |   +0.87  623 |  +19.82  221 |  Rhode Island
 359  Aaron McGee               =  +2.13      189  |   +1.38  393 |   +0.75  730 |  +12.26  587 |  Arkansas St.
 360  Jalen Cox                 =  +2.13      108  |   +0.41 1178 |   +1.72  171 |  +27.77   45 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Alvaro Folgueiras         =  +2.13      236  |   +1.62  295 |   +0.51  981 |  +10.76  697 |  Louisville
 362  Tyshawn Archie            =  +2.12      103  |   +1.10  565 |   +1.02  493 |  +27.12   55 |  Texas A&M
 363  Tyler Johnson             =  +2.12      188  |   +0.84  768 |   +1.28  334 |  +15.81  372 |  Virginia Tech
 364  Marcus Spears Jr.         =  +2.12      200  |   +0.38 1210 |   +1.74  166 |  +21.48  168 |  Texas
 365  Alex Samodurov            =  +2.12       95  |   +0.90  717 |   +1.21  367 |  +21.89  155 |  North Carolina
 366  Antwane Daniels           =  +2.11      103  |   +0.20 1409 |   +1.91  118 |  +15.38  402 |  Kennesaw St.
 367  Bryson Tiller             =  +2.10      243  |   +1.17  518 |   +0.93  571 |  +22.72  138 |  Missouri
 368  Jarin Stevenson           =  +2.10      200  |   +0.61  965 |   +1.49  240 |  +10.97  684 |  North Carolina
 369  Dez White                 =  +2.09      128  |   +1.51  337 |   +0.58  900 |  +10.04  747 |  Temple
 370  Sebastian Wilkins         =  +2.09      148  |   +0.80  806 |   +1.30  329 |  +16.17  359 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Khaden Bennett            =  +2.09      228  |   +1.69  269 |   +0.40 1119 |  +16.50  349 |  Wyoming
 372  Noah Barnett              =  +2.09      211  |   +2.31   92 |   -0.22 1895 |   +4.76 1124 |  Vermont
 373  Gicarri Harris            =  +2.09      195  |   +1.61  299 |   +0.48 1021 |  +12.10  601 |  Purdue
 374  Joel Foxwell              =  +2.09      263  |   +1.16  523 |   +0.93  574 |  +14.68  427 |  Arizona St.
 375  Dorian Finister           =  +2.08      183  |   +0.40 1186 |   +1.68  184 |  +11.34  658 |  Charlotte
 376  Dillan Shaw               =  +2.08      273  |   +1.36  407 |   +0.72  754 |  +14.33  448 |  Arizona St.
 377  Myles Colvin              =  +2.08      173  |   +1.28  453 |   +0.80  694 |  +17.47  306 |  Cincinnati
 378  Kaden Gumbs               =  +2.07      183  |   +1.27  457 |   +0.79  696 |  +22.82  135 |  Texas St.
 379  Shon Abaev                =  +2.07      190  |   +0.99  639 |   +1.08  453 |  +21.94  153 |  Florida St.
 380  Terry Copeland Jr.        =  +2.06      125  |   +0.40 1188 |   +1.66  190 |  +17.35  312 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Blake Harper              =  +2.06      222  |   +1.37  399 |   +0.69  792 |   +7.85  905 |  VCU
 382  Jaxon Prunty              =  +2.06      108  |   +1.22  493 |   +0.84  651 |   +8.63  850 |  Western Caro.
 383  Joshua Dent               =  +2.05      308  |   +2.28   99 |   -0.22 1906 |  +12.71  554 |  Saint Mary's (CA)
 384  Michael Cooper            =  +2.04      215  |   +1.01  620 |   +1.03  484 |  +10.36  730 |  California
 385  Martin Kalu               =  +2.04      172  |   +1.06  590 |   +0.98  527 |   +9.31  792 |  Col. of Charleston
 386  Latrell Davis             =  +2.03      238  |   +2.06  135 |   -0.03 1672 |  +10.98  682 |  San Diego St.
 387  Lovro Urbiha              =  +2.03      201  |   +0.82  789 |   +1.21  368 |  +18.89  252 |  George Washington
 388  Mackenzie Mgbako          =  +2.03      257  |   +0.24 1367 |   +1.79  154 |  +14.66  428 |  Texas A&M
 389  Aiden Argabright          =  +2.03      271  |   +1.12  548 |   +0.90  595 |   +8.34  873 |  Richmond
 390  Jordan Frison             =  +2.02      201  |   +1.79  222 |   +0.23 1321 |  +13.28  519 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Jace Whiting              =  +2.02      183  |   +1.54  328 |   +0.48 1013 |  +12.36  574 |  UTEP
 392  Chris Tadjo               =  +2.02      164  |   +0.53 1045 |   +1.49  239 |  +13.89  481 |  Santa Clara
 393  Will Heimbrodt            =  +2.02      268  |   +0.36 1236 |   +1.66  193 |  +14.03  468 |  Seattle U
 394  Trevan Leonhardt          =  +2.02      154  |   +2.10  129 |   -0.09 1744 |  +21.23  172 |  Nebraska
 395  Blue Cain                 =  +2.02      280  |   +1.32  428 |   +0.70  783 |  +10.41  726 |  Georgia
 396  Kory Mincy                =  +2.01      225  |   +1.06  589 |   +0.95  555 |  +14.78  419 |  South Carolina
 397  Enel St. Bernard          =  +2.01      175  |   +0.97  657 |   +1.04  478 |   +0.50 1537 |  Sam Houston
 398  Trey Green                =  +2.01      244  |   +1.93  179 |   +0.08 1512 |   +6.66  972 |  Saint Louis
 399  Christian Hammond         =  +2.00      216  |   +1.96  169 |   +0.04 1563 |  +17.14  323 |  NC State
 400  Tahj Staveskie            =  +2.00      214  |   +0.19 1422 |   +1.81  148 |  +11.76  631 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Reed Bailey               =  +2.00      103  |   +0.44 1151 |   +1.56  216 |  +24.82   90 |  St. John's (NY)
 402  Jahari Long               =  +2.00      233  |   +0.27 1331 |   +1.73  167 |  +12.53  565 |  Wichita St.
 403  Emmanuel Kanga            =  +2.00      188  |   +0.61  966 |   +1.39  279 |  +16.39  351 |  George Mason
 404  Carmelo Pacheco           =  +2.00      179  |   +2.52   62 |   -0.53 2271 |   +9.58  777 |  UCF
 405  Dominick Stewart          =  +2.00      264  |   +1.36  411 |   +0.64  834 |   +8.09  888 |  Richmond
 406  Aiden Sherrell            =  +1.99      237  |   +1.28  455 |   +0.72  764 |  +21.53  164 |  Indiana
 407  Maxim Klitschko           =  +1.99      121  |   +0.83  774 |   +1.16  406 |  +12.96  532 |  East Carolina
 408  Tyler Bike                =  +1.99      248  |   -0.22 1900 |   +2.21   52 |   +5.65 1048 |  New Hampshire
 409  Cooper Bowser             =  +1.99      212  |   +0.24 1366 |   +1.74  161 |  +13.23  521 |  Arkansas
 410  Zacch Wiggins             =  +1.98      243  |   +1.11  555 |   +0.87  625 |   +9.27  795 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Caden Wilkins             =  +1.98      169  |   +1.78  227 |   +0.20 1365 |   +9.03  820 |  St. Thomas (MN)
 412  Justin Neely              =  +1.98      148  |   +2.38   79 |   -0.40 2135 |  +11.47  650 |  Colorado
 413  Jaylen Harrell            =  +1.98      211  |   +2.30   93 |   -0.32 2039 |   +4.24 1172 |  Washington St.
 414  Mekhi Wallace             =  +1.98       74  |   +1.01  621 |   +0.96  546 |   +5.27 1074 |  A&M-Corpus Christi
 415  Cord Stansberry           =  +1.97       66  |   +1.36  409 |   +0.62  865 |  +34.09    9 |  Missouri
 416  DeWayne Brown II          =  +1.97      245  |   +0.11 1510 |   +1.87  132 |  +11.92  615 |  Tennessee
 417  Mike Nwoko                =  +1.97      209  |   +0.94  676 |   +1.02  492 |  +14.55  440 |  Xavier
 418  Kamai Samuels             =  +1.97      191  |   +1.37  397 |   +0.60  882 |  +12.11  598 |  Tennessee Tech
 419  Layne Taylor              =  +1.97      286  |   +1.10  567 |   +0.87  627 |   +6.43  989 |  Arkansas St.
 420  Darin Smith, Jr.          =  +1.97      143  |   +2.08  132 |   -0.11 1770 |  +15.70  387 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Elijah Crawford           =  +1.97      259  |   +1.20  498 |   +0.76  724 |  +10.47  721 |  Villanova
 422  Xaivian Lee               =  +1.96      167  |   -0.33 2006 |   +2.29   45 |  +14.13  460 |  Gonzaga
 423  Roman Siulepa             =  +1.96      138  |   +0.29 1306 |   +1.67  189 |  +21.50  166 |  Ole Miss
 424  Christian Jeffrey         =  +1.96      165  |   -0.09 1743 |   +2.05   80 |  +10.49  718 |  Loyola Chicago
 425  Jake Wilkins              =  +1.95      188  |   +1.57  313 |   +0.38 1150 |  +11.99  610 |  California
 426  Caleb Williams            =  +1.95      145  |   +1.31  438 |   +0.64  830 |  +13.91  479 |  Auburn
 427  Mading Kuany              =  +1.95       91  |   +0.76  838 |   +1.19  379 |  +19.04  246 |  Georgia
 428  Zach Philipkoski          =  +1.95      215  |   +1.54  326 |   +0.41 1116 |  +15.72  386 |  St. Bonaventure
 429  Tomislav Buljan           =  +1.94      186  |   +1.42  378 |   +0.52  968 |  +11.71  633 |  Maryland
 430  Quel'Ron House            =  +1.94      150  |   +1.49  352 |   +0.45 1060 |  +22.40  145 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Riley Allenspach          =  +1.93       99  |   +1.73  252 |   +0.21 1353 |  +22.51  141 |  Cincinnati
 432  Chadlyn Traylor           =  +1.93      170  |   +1.29  449 |   +0.65  826 |  +15.69  390 |  Wright St.
 433  Kennard Davis Jr.         =  +1.93      236  |   +0.94  679 |   +0.99  519 |  +21.38  169 |  Missouri
 434  Promis N'Landu            =  +1.93      148  |   +0.60  972 |   +1.33  307 |  +23.26  123 |  George Washington
 435  Ousmane Ndiaye            =  +1.93      134  |   +1.78  225 |   +0.14 1446 |  +11.12  670 |  Kentucky
 436  Alex Steen                =  +1.92      148  |   +2.06  137 |   -0.14 1797 |  +20.78  189 |  Florida St.
 437  Nick Dorn                 =  +1.92      194  |   +0.92  699 |   +1.00  505 |  +21.60  159 |  Miami (FL)
 438  Will Garlock              =  +1.92      116  |   +0.90  716 |   +1.02  497 |  +16.92  336 |  Wisconsin
 439  Josh Scovens              =  +1.92      286  |   +0.97  659 |   +0.94  564 |  +12.97  531 |  Davidson
 440  Mekhi Mason               =  +1.91      265  |   +1.45  363 |   +0.45 1054 |   +9.18  805 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Brett Decker Jr.          =  +1.91      194  |   +1.53  333 |   +0.38 1153 |  +17.24  319 |  Baylor
 442  Baba Oladotun             =  +1.91      145  |   +0.59  981 |   +1.32  316 |  +13.52  501 |  Maryland
 443  Tim Ibukunoluwa           =  +1.91      288  |   +1.76  238 |   +0.15 1441 |   +5.03 1094 |  Siena
 444  BJ Plummer                =  +1.90      164  |   +0.23 1380 |   +1.67  187 |   +0.24 1561 |  North Florida
 445  Jakub Szumert             =  +1.90      197  |   +0.76  833 |   +1.14  417 |  +17.10  327 |  SMU
 446  Patton Pinkins            =  +1.90      211  |   +0.33 1269 |   +1.57  214 |  +18.40  268 |  Ole Miss
 447  Brooks Bahr               =  +1.90      123  |   +1.12  549 |   +0.78  710 |  +17.82  295 |  BYU
 448  Jackson Keith             =  +1.90      187  |   +0.71  878 |   +1.19  386 |  +14.75  423 |  Davidson
 449  Donovan Atwell            =  +1.89      204  |   +0.16 1458 |   +1.73  168 |  +15.47  401 |  Texas Tech
 450  Jahmere Tripp             =  +1.89      196  |   +1.74  249 |   +0.15 1440 |  +17.84  293 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Miro Little               =  +1.89      112  |   +0.77  827 |   +1.12  431 |  +21.07  177 |  UC Santa Barbara
 452  Xzayvier Brown            =  +1.88      217  |   +0.97  661 |   +0.92  587 |   +9.32  791 |  Oklahoma
 453  Logan Carey               =  +1.88      126  |   +1.11  559 |   +0.77  719 |  +13.79  486 |  Saint Joseph's
 454  Davante Hackett           =  +1.88      150  |   +0.85  756 |   +1.03  487 |  +14.45  444 |  Tennessee Tech
 455  Beckett Currie            =  +1.88      248  |   +1.16  521 |   +0.72  762 |   +3.03 1277 |  Lafayette
 456  Divine Ugochukwu          =  +1.88      192  |   +0.18 1444 |   +1.70  178 |  +21.58  160 |  LSU
 457  Jalen Stokes              =  +1.87      234  |   +0.64  939 |   +1.23  359 |   +7.21  937 |  UC Davis
 458  Ronnie Harrison           =  +1.87      156  |   +0.75  843 |   +1.13  425 |   +6.74  966 |  Washington St.
 459  Brigham Rogers            =  +1.87      215  |   -0.14 1792 |   +2.01   91 |  +19.00  249 |  Murray St.
 460  Aziz Olajuwon             =  +1.87      228  |   +1.61  297 |   +0.26 1289 |   +9.81  760 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Zach Bleshoy              =  +1.87      222  |   +1.85  200 |   +0.02 1596 |   +7.57  920 |  Chattanooga
 462  Drew Fielder              =  +1.87      191  |   +1.84  205 |   +0.03 1583 |   +9.50  780 |  Alabama
 463  Jason Jakstys             =  +1.87       75  |   +1.55  320 |   +0.31 1231 |  +35.48    6 |  Illinois
 464  Zvonimir Ivisic           =  +1.87      111  |   +0.32 1277 |   +1.54  225 |  +26.54   66 |  Illinois
 465  Andrija Grbovic           =  +1.86      123  |   +0.99  644 |   +0.88  615 |  +19.05  245 |  Oklahoma St.
 466  Jonah Hinton              =  +1.86      231  |   +1.37  395 |   +0.49 1009 |  +17.43  308 |  Rhode Island
 467  KJ LaMonte                =  +1.86      178  |   +1.16  522 |   +0.70  773 |   +0.93 1492 |  Mercer
 468  Colben Landrew            =  +1.86      185  |   +0.95  670 |   +0.91  592 |  +14.75  422 |  UConn
 469  Brayden Fagbemi           =  +1.86       97  |   +0.42 1168 |   +1.44  260 |  +16.58  346 |  UC Davis
 470  Sharron Young             =  +1.85      226  |   +0.47 1117 |   +1.38  286 |   +3.35 1240 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Gavin Gores               =  +1.85      165  |   +0.31 1289 |   +1.54  226 |  +17.65  302 |  Wyoming
 472  Adam Olsen                =  +1.85      189  |   +0.82  791 |   +1.03  482 |  +12.10  600 |  Auburn
 473  Naithan George            =  +1.84      283  |   +0.63  955 |   +1.22  366 |  +14.60  432 |  Pittsburgh
 474  Seven Spurlock            =  +1.84       99  |   +1.69  267 |   +0.15 1432 |  +11.87  620 |  Oregon
 475  Yanis Bamba               =  +1.84      142  |   -0.37 2068 |   +2.22   51 |   +4.06 1184 |  Maine
 476  Chris Davis Jr            =  +1.83      279  |   +1.69  268 |   +0.14 1444 |  +12.10  603 |  South Fla.
 477  Brant Byers               =  +1.83      200  |   +0.36 1241 |   +1.48  245 |  +13.69  491 |  Penn St.
 478  Maper Maker               =  +1.83       85  |   +2.23  109 |   -0.40 2134 |  +22.43  142 |  Arkansas
 479  Kristian Payne            =  +1.83       77  |   +0.95  669 |   +0.88  616 |  +15.79  376 |  CSU Bakersfield
 480  Jahari Williamson         =  +1.82      211  |   +1.17  515 |   +0.65  820 |   +5.35 1069 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Blake Ellwein             =  +1.82       75  |   +0.89  723 |   +0.93  581 |  +17.34  314 |  South Dakota St.
 482  Ilija Milijasevic         =  +1.82      183  |   +0.82  781 |   +0.99  514 |  +12.73  553 |  Wright St.
 483  Matthew Willenborg        =  +1.82      148  |   +1.51  343 |   +0.31 1235 |   +8.63  851 |  Cal St. Fullerton
 484  Fedor Zugic               =  +1.81      212  |   +0.65  938 |   +1.17  397 |  +10.61  708 |  Santa Clara
 485  Dominic Eason             =  +1.81      122  |   +0.84  762 |   +0.97  535 |  +18.35  269 |  Lamar University
 486  London Jemison            =  +1.81      145  |   +1.86  197 |   -0.05 1694 |  +16.80  342 |  Alabama
 487  Khadim Mboup              =  +1.81      141  |   +0.46 1128 |   +1.35  295 |  +16.29  357 |  BYU
 488  Adrian Wooley             =  +1.81      275  |   +1.96  171 |   -0.15 1815 |   +9.07  817 |  Louisville
 489  Nordin Kapic              =  +1.81      222  |   +0.57 1005 |   +1.23  355 |   +2.21 1360 |  Campbell
 490  CJ Brown                  =  +1.80      231  |   +0.81  800 |   +1.00  508 |  +14.12  461 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  K.J. Windham              =  +1.80      199  |   +1.39  391 |   +0.42 1101 |  +10.99  680 |  James Madison
 492  Pharaoh Compton           =  +1.80      112  |   +1.61  301 |   +0.19 1374 |  +11.59  646 |  Oregon
 493  Xavier Edmonds            =  +1.80      209  |   +0.81  797 |   +0.99  521 |  +13.52  500 |  TCU
 494  Preston Squire            =  +1.79      201  |   +0.84  764 |   +0.95  556 |   +6.48  988 |  Bowling Green
 495  Rodney Brown Jr.          =  +1.79      123  |   +0.77  829 |   +1.02  489 |  +12.75  552 |  Seton Hall
 496  RJ Keene                  =  +1.79       69  |   +0.54 1036 |   +1.25  352 |  +27.81   44 |  NC State
 497  Shane Pendergrass         =  +1.79      133  |   +0.91  709 |   +0.88  619 |  +17.39  310 |  George Mason
 498  Aleksas Bieliauskas       =  +1.77      196  |   +0.51 1066 |   +1.26  345 |  +14.20  453 |  South Carolina
 499  Hudson Greer              =  +1.77      174  |   +0.22 1384 |   +1.55  223 |  +10.76  698 |  Creighton
 500  Jalen Reece               =  +1.77      125  |   +0.75  840 |   +1.02  496 |  +18.64  258 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Pavle Nikolic             =  +1.77      102  |   -0.35 2036 |   +2.12   69 |  +19.33  236 |  Murray St.
 502  Miles Byrd                =  +1.77      269  |   -0.08 1730 |   +1.85  135 |   +8.76  843 |  Providence
 503  Austin Maurer             =  +1.77      224  |   -0.43 2135 |   +2.19   57 |   +8.93  831 |  Stanford
 504  KJ Younger                =  +1.76      127  |   +0.44 1148 |   +1.32  311 |  +22.72  137 |  Texas St.
 505  Arminas Vilkas            =  +1.76      167  |   +1.78  228 |   -0.02 1655 |   +9.29  794 |  UT Martin
 506  Augustinas Kiudulas       =  +1.76      154  |   +0.04 1583 |   +1.71  173 |  +13.49  505 |  Western Mich.
 507  Felix Kossaras            =  +1.75      167  |   -0.09 1733 |   +1.84  139 |  +22.13  149 |  George Washington
 508  Benjamin Ahmed            =  +1.75      109  |   +0.73  857 |   +1.03  488 |  +23.15  128 |  Oklahoma St.
 509  Jake Fiegen               =  +1.75      285  |   +0.22 1387 |   +1.53  229 |   +9.97  750 |  Villanova
 510  Dai Dai Ames              =  +1.75      196  |   +0.92  695 |   +0.82  664 |  +11.87  621 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Cole Franklin             =  +1.74      162  |   +0.84  760 |   +0.90  599 |   +7.22  934 |  North Texas
 512  Derin Saran               =  +1.74      276  |   +2.48   66 |   -0.74 2479 |   +7.34  929 |  Richmond
 513  Christian Brown           =  +1.74       68  |   +0.63  951 |   +1.11  432 |  +29.61   31 |  Ole Miss
 514  Timothy Bollin            =  +1.74      194  |   +0.44 1152 |   +1.30  327 |   +4.99 1099 |  Brown
 515  Sam Alexis                =  +1.74      150  |   +0.56 1010 |   +1.17  396 |  +19.79  222 |  Indiana
 516  Martin Kheil              =  +1.73      115  |   +0.10 1514 |   +1.63  201 |   +9.66  770 |  Iona
 517  Noah Taitz                =  +1.72      133  |   +0.77  823 |   +0.95  557 |   +1.19 1471 |  Lindenwood
 518  Nehemiah Pollard          =  +1.72       65  |   +0.94  682 |   +0.79  704 |  +10.89  688 |  Portland St.
 519  Ian Jackson               =  +1.72      241  |   +1.05  596 |   +0.67  810 |  +17.66  300 |  St. John's (NY)
 520  Jonathan Barton           =  +1.72      165  |   -0.67 2378 |   +2.39   38 |  +10.52  717 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Trent Egbiremolen         =  +1.72      293  |   +1.78  231 |   -0.06 1700 |   +4.20 1174 |  Siena
 522  Kahmare Holmes            =  +1.72      110  |   +0.86  753 |   +0.86  634 |  +21.52  165 |  DePaul
 523  Kaden House               =  +1.72      212  |   +1.21  496 |   +0.51  984 |   +8.08  890 |  Maryland
 524  Kayden Mingo              =  +1.72      222  |   +0.81  794 |   +0.90  596 |  +11.98  612 |  Baylor
 525  Jordy Barnes              =  +1.71      197  |   +0.91  704 |   +0.80  685 |   +5.96 1027 |  Utah Valley
 526  Jahnathan Lamothe         =  +1.71      189  |   +0.47 1113 |   +1.25  351 |   +9.93  752 |  UNCW
 527  Benjamin Schuch           =  +1.71       70  |   +1.42  374 |   +0.29 1257 |  +28.01   43 |  New Mexico
 528  Darrion Williams          =  +1.71      200  |   +1.00  631 |   +0.72  763 |  +15.25  410 |  Texas Tech
 529  Qayden Samuels            =  +1.71      182  |   +1.94  174 |   -0.23 1912 |   +9.43  783 |  Alabama
 530  Gabe Weis                 =  +1.71      104  |   +1.57  314 |   +0.14 1453 |  +10.15  740 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Chris Loofe               =  +1.70      168  |   +0.99  640 |   +0.71  767 |  +11.05  677 |  Tulsa
 532  Austin Swartz             =  +1.70      259  |   +0.60  970 |   +1.10  439 |   +7.84  906 |  Creighton
 533  Legend Smiley             =  +1.70      245  |   +2.20  113 |   -0.50 2244 |  +17.86  292 |  Oregon St.
 534  Drew Cooper               =  +1.70      111  |   +1.28  451 |   +0.41 1105 |   +2.64 1318 |  Southeast Mo. St.
 535  Isaiah Elohim             =  +1.69      182  |   +1.20  501 |   +0.49  998 |  +14.55  439 |  Virginia Tech
 536  Mason Williams            =  +1.69      160  |   +1.67  274 |   +0.02 1603 |   +8.90  835 |  Kentucky
 537  Franck Kepnang            =  +1.69       81  |   -0.24 1922 |   +1.93  114 |  +14.41  446 |  Kentucky
 538  Jaylen Lawal              =  +1.69      201  |   +0.71  875 |   +0.98  528 |   +9.57  778 |  Tulsa
 539  Alex Dickeson             =  +1.69      220  |   +1.06  588 |   +0.63  849 |   +7.98  894 |  Colorado
 540  Keyshuan Tillery          =  +1.69      292  |   +1.03  608 |   +0.66  815 |   +8.04  893 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Brandon Fussell           =  +1.69       92  |   +1.25  477 |   +0.44 1075 |  +11.65  641 |  Samford
 542  Malique Ewin              =  +1.69      165  |   +1.96  167 |   -0.28 1971 |   +8.53  857 |  Oregon
 543  Davion Thompson           =  +1.68      209  |   +1.68  273 |   +0.01 1619 |  +11.85  623 |  Arkansas
 544  David Douglas Jr.         =  +1.68      224  |   +2.27  102 |   -0.59 2324 |   +4.34 1163 |  NIU
 545  Marcus Johnson            =  +1.68      192  |   +1.45  362 |   +0.23 1327 |  +12.65  557 |  South Carolina
 546  Bol Agu                   =  +1.68      151  |   +0.28 1324 |   +1.40  276 |   +1.84 1401 |  FDU
 547  James Scott               =  +1.67      247  |   +1.36  408 |   +0.32 1228 |  +10.41  725 |  Georgia
 548  Chris Johnson             =  +1.67      209  |   +1.41  380 |   +0.26 1292 |  +18.17  280 |  Oregon St.
 549  Braden Hausen             =  +1.67      237  |   +0.51 1075 |   +1.17  401 |  +12.78  548 |  High Point
 550  Kobe McDowell-White       =  +1.67      266  |   +1.69  271 |   -0.02 1654 |   +5.19 1080 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Chris Howell              =  +1.67      156  |   +1.27  460 |   +0.40 1134 |  +13.64  493 |  New Mexico
 552  Uriyah Rojas              =  +1.67      186  |   +1.50  346 |   +0.16 1418 |  +15.66  392 |  Wyoming
 553  Courterius Scott          =  +1.66       82  |   +0.08 1543 |   +1.59  209 |  +13.71  489 |  SFA
 554  Nolan Minessale           =  +1.66      146  |   -0.02 1652 |   +1.68  185 |  +16.66  344 |  Marquette
 555  Jasen Green               =  +1.66      155  |   +1.31  437 |   +0.35 1188 |   +8.93  830 |  Creighton
 556  Miles Heide               =  +1.66      141  |   -0.03 1663 |   +1.69  182 |  +15.64  394 |  Virginia Tech
 557  Anthony Ponga             =  +1.66      151  |   +1.71  255 |   -0.06 1698 |   +6.62  976 |  Cal St. Fullerton
 558  Trent Mosquera            =  +1.65      223  |   +0.98  652 |   +0.68  807 |   +9.67  769 |  Tennessee Tech
 559  Connor Igoe               =  +1.65      234  |   -0.52 2228 |   +2.17   58 |   +8.38  871 |  Columbia
 560  Billy Richmond III        =  +1.64      250  |   +1.15  524 |   +0.49 1005 |  +10.47  722 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Makaih Williams           =  +1.64      172  |   +1.04  597 |   +0.60  880 |  +15.96  368 |  Grand Canyon
 562  Jaden Henley              =  +1.64      228  |   -0.27 1947 |   +1.90  121 |  +12.80  545 |  Grand Canyon
 563  Tavari Johnson            =  +1.64      231  |   +1.10  566 |   +0.54  952 |   +7.24  933 |  Col. of Charleston
 564  Mark Morano               =  +1.63      146  |   +0.06 1566 |   +1.58  212 |  +17.31  317 |  Syracuse
 565  Jimmie Williams           =  +1.63      179  |   +1.00  625 |   +0.63  848 |  +12.33  581 |  Ohio St.
 566  Jeremiah Jackson          =  +1.63      238  |   +1.39  392 |   +0.25 1308 |   +5.04 1093 |  Southern Ill.
 567  Rakim Chaney              =  +1.63      233  |   +0.93  688 |   +0.70  779 |   +5.83 1036 |  Valparaiso
 568  Kameron Taylor            =  +1.63      255  |   +1.91  184 |   -0.28 1972 |  +16.51  348 |  Florida St.
 569  Denzel Aberdeen           =  +1.62      249  |   +1.77  232 |   -0.15 1806 |   +8.51  860 |  Florida
 570  Elyjah Freeman            =  +1.62      207  |   +1.25  476 |   +0.37 1169 |  +21.13  173 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Fawaz "Tacko" Ifaola      =  +1.62      139  |   +2.02  154 |   -0.40 2136 |  +11.84  625 |  Fla. Atlantic
 572  C.J. Cox                  =  +1.62      244  |   +1.99  160 |   -0.37 2102 |   +8.96  829 |  Purdue
 573  Ben Defty                 =  +1.62      137  |   +0.57 1003 |   +1.04  475 |  +19.92  217 |  Arizona St.
 574  Kevin Patton Jr.          =  +1.61      140  |   +1.37  398 |   +0.24 1311 |   -0.40 1623 |  Bethune-Cookman
 575  Eli Herbert               =  +1.61      227  |   +1.55  321 |   +0.06 1538 |   +4.54 1145 |  Liberty
 576  Jevon Porter              =  +1.61      229  |   +2.03  151 |   -0.42 2153 |   +8.49  862 |  LMU (CA)
 577  Kaspar Sepp               =  +1.61      141  |   +1.20  500 |   +0.41 1110 |   +8.28  881 |  Cornell
 578  Nolan Adekunle            =  +1.61      229  |   +1.27  456 |   +0.33 1210 |  +18.27  275 |  Virginia
 579  Corey Stephenson          =  +1.61      205  |   -0.19 1862 |   +1.80  152 |  +16.38  352 |  Ole Miss
 580  Ryan Moesch               =  +1.60      215  |   +0.62  957 |   +0.98  529 |  +10.08  743 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Mervedi Miteo             =  +1.59       84  |   +1.23  483 |   +0.36 1184 |  +19.10  241 |  Rutgers
 582  Michael Mora              =  +1.59      177  |   +1.33  426 |   +0.27 1283 |  +15.79  375 |  Wyoming
 583  Jakub Nečas               =  +1.59      192  |   +1.02  614 |   +0.57  912 |  +16.35  353 |  South Carolina
 584  Patrick Wessler           =  +1.58      247  |   +1.91  185 |   -0.32 2031 |   +9.36  788 |  UNCW
 585  Kobi Pearson              =  +1.58       93  |   +0.98  645 |   +0.60  881 |  +12.57  564 |  SFA
 586  Mike James                =  +1.58      255  |   -0.28 1966 |   +1.86  133 |  +12.88  539 |  South Fla.
 587  Dominick Nelson           =  +1.58      197  |   +1.19  505 |   +0.39 1148 |   +5.21 1078 |  Utah Valley
 588  Jeremiah Jones            =  +1.57      135  |   +1.11  557 |   +0.46 1040 |  +17.83  294 |  Lamar University
 589  Ben Bradford              =  +1.57      230  |   +0.76  835 |   +0.82  671 |   +7.14  942 |  Col. of Charleston
 590  Gabe Oldham               =  +1.57      153  |   +0.22 1392 |   +1.36  292 |   +4.73 1128 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Tom Koppens               =  +1.57      179  |   +1.48  357 |   +0.10 1495 |   +7.08  949 |  CSU Bakersfield
 592  Vaughn Weems              =  +1.57      228  |   +1.02  617 |   +0.56  932 |  +10.98  681 |  Nevada
 593  CJ O'Hara                 =  +1.57      207  |   +0.56 1016 |   +1.01  501 |  +11.28  660 |  Wright St.
 594  Hayden Tibbits            =  +1.57      306  |   +1.35  412 |   +0.22 1335 |   +4.76 1125 |  St. Thomas (MN)
 595  King Grace                =  +1.57      167  |   +1.82  210 |   -0.25 1944 |  +11.32  659 |  Mississippi St.
 596  Terrence Hill Jr.         =  +1.57      236  |   -0.33 2008 |   +1.90  124 |  +11.68  638 |  Tennessee
 597  Luke Ertel                =  +1.56      143  |   +0.89  726 |   +0.67  811 |  +12.13  596 |  Purdue
 598  Ryan Jackson, Jr.         =  +1.56       92  |   +0.86  748 |   +0.70  781 |  +15.58  396 |  UTEP
 599  Elijah Jones              =  +1.56      182  |   +0.21 1404 |   +1.35  294 |  +15.23  411 |  George Mason
 600  Mekhi Lowery              =  +1.56      218  |   +0.48 1100 |   +1.08  455 |   +8.65  849 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Ben Kopetzki              =  +1.56      253  |   +0.68  905 |   +0.88  617 |   +3.72 1213 |  App State
 602  Kameron Foman             =  +1.55      198  |   +1.62  294 |   -0.07 1718 |   -2.60 1824 |  Chicago St.
 603  Darrel Yepdo              =  +1.55      162  |   +1.34  419 |   +0.21 1339 |   +4.12 1181 |  Vermont
 604  Lino Mark                 =  +1.55      211  |   +1.74  250 |   -0.19 1861 |  +10.02  748 |  Rutgers
 605  Dusty Stromer             =  +1.55      254  |   +1.14  535 |   +0.40 1117 |  +10.44  724 |  San Diego
 606  Efrem Johnson             =  +1.55      141  |   +2.03  152 |   -0.48 2223 |  +14.08  464 |  Virginia Tech
 607  London Praytor            =  +1.55      101  |   +0.27 1328 |   +1.27  338 |   +7.91  902 |  Montana St.
 608  Aleks Alston              =  +1.54      147  |   +0.63  946 |   +0.91  594 |   +9.01  825 |  UAB
 609  Brenen Lorient            =  +1.54      188  |   +1.58  309 |   -0.04 1681 |  +14.82  418 |  West Virginia
 610  Ismaila Diagne            =  +1.53      165  |   +1.15  530 |   +0.39 1149 |   +8.52  858 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Andrea Holden             =  +1.53      181  |   +0.37 1219 |   +1.16  407 |  +12.25  589 |  Wright St.
 612  Martin Carrere            =  +1.53       91  |   +0.98  653 |   +0.55  941 |  +25.00   86 |  Virginia
 613  Tanner Toolson            =  +1.53      222  |   +2.23  110 |   -0.70 2432 |  +13.51  503 |  TCU
 614  Gustav Winther            =  +1.53      136  |   +1.40  385 |   +0.13 1458 |   +4.34 1161 |  Evansville
 615  Alex Wilkins              =  +1.53      209  |   +1.41  381 |   +0.12 1478 |   +5.53 1055 |  Kentucky
 616  Dylan Williamson          =  +1.53      228  |   +0.33 1272 |   +1.19  381 |  +16.33  356 |  Rhode Island
 617  Izan Almansa              =  +1.52      155  |   +0.58  999 |   +0.95  560 |   +9.84  757 |  Gonzaga
 618  Andrew Meadow             =  +1.52      189  |   +1.55  323 |   -0.03 1663 |   +6.79  961 |  Oregon
 619  Andrew Alekseyenko        =  +1.52      217  |   +0.18 1432 |   +1.34  301 |   +2.41 1342 |  Colgate
 620  CHRIS.JONES               =  +1.52       89  |   +0.56 1023 |   +0.97  541 |  +15.99  366 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Cade Norris               =  +1.52      206  |   +1.58  310 |   -0.06 1705 |   +4.30 1165 |  Samford
 622  DeShawn Harris-Smith      =  +1.52      229  |   +0.82  792 |   +0.70  776 |   +2.80 1300 |  Delaware
 623  Anthony Brown Jr          =  +1.51      146  |   +0.45 1141 |   +1.07  458 |  +21.54  163 |  Vanderbilt
 624  Justin Nordin             =  +1.51      117  |   +0.01 1612 |   +1.50  236 |   +0.73 1510 |  Navy
 625  Talis Soulhac             =  +1.51      187  |   +0.34 1254 |   +1.17  400 |  +17.35  313 |  Murray St.
 626  Gavin Sykes               =  +1.51      195  |   +0.45 1132 |   +1.06  464 |  +11.69  634 |  TCU
 627  Magoon Gwath              =  +1.51      113  |   +0.41 1175 |   +1.10  442 |  +18.09  285 |  DePaul
 628  Tunde Vahlberg Fasasi     =  +1.51      182  |   +0.94  678 |   +0.56  924 |  +13.28  520 |  New Mexico
 629  Donovan Criss             =  +1.51      124  |   +0.42 1167 |   +1.09  446 |  +15.84  370 |  UTEP
 630  Tayshawn Comer            =  +1.51      224  |   -0.34 2021 |   +1.85  136 |   +8.05  892 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Jaland Lowe               =  +1.51      312  |   +1.45  366 |   +0.06 1544 |  +10.46  723 |  Georgetown
 632  AJ Bates                  =  +1.50      102  |   +0.11 1507 |   +1.39  281 |  +23.17  126 |  Utah St.
 633  Jan Vide                  =  +1.50       86  |   +0.58  994 |   +0.92  583 |  +22.40  144 |  Virginia
 634  Braden Pierce             =  +1.50      154  |   -0.02 1659 |   +1.52  232 |   +9.89  754 |  Col. of Charleston
 635  Quante Berry              =  +1.49      150  |   +1.13  539 |   +0.36 1185 |  +15.72  385 |  Lamar University
 636  Teagan Moore              =  +1.49      211  |   +0.37 1223 |   +1.12  426 |   +3.44 1232 |  Western Ky.
 637  CJ Shaw                   =  +1.49      131  |   +0.55 1029 |   +0.94  565 |  +18.30  273 |  UC Santa Barbara
 638  Ernas Valauskas           =  +1.49      100  |   +0.65  927 |   +0.83  656 |  +11.61  644 |  Dartmouth
 639  Rob Lee Jr.               =  +1.49      137  |   +0.74  850 |   +0.75  734 |  +12.88  540 |  Western Mich.
 640  Amarion Dickerson         =  +1.48      165  |   +1.33  424 |   +0.15 1427 |  +12.34  579 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Teodor Simic              =  +1.48      117  |   +0.38 1205 |   +1.10  438 |  +11.84  624 |  UT Arlington
 642  Tyler Perkins             =  +1.48      284  |   -0.23 1909 |   +1.71  174 |   +8.33  874 |  Villanova
 643  Fred Payne                =  +1.48      213  |   +2.91   29 |   -1.43 2980 |   +6.64  974 |  Oregon
 644  Isak Homelius             =  +1.48      133  |   +1.74  247 |   -0.27 1962 |   -4.24 1956 |  Eastern Wash.
 645  Ilia Ermakov              =  +1.47      212  |   +1.29  448 |   +0.19 1385 |  +13.93  477 |  St. Bonaventure
 646  Dominik Robinson          =  +1.47      109  |   +1.55  319 |   -0.08 1737 |   +8.41  868 |  Washington St.
 647  Elisee Assui              =  +1.47      182  |   +1.08  574 |   +0.39 1147 |  +16.08  363 |  Florida St.
 648  Grayson Grove             =  +1.47      179  |   +1.76  240 |   -0.29 1993 |  +14.58  438 |  Minnesota
 649  Brewer Carruth            =  +1.46       91  |   -0.29 1980 |   +1.76  160 |   +6.58  980 |  Southern Miss.
 650  Peyton McCollum           =  +1.46      119  |   +1.60  303 |   -0.14 1798 |  +21.49  167 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Cam Hutson                =  +1.46      121  |   +1.04  599 |   +0.42 1096 |  +10.38  729 |  Saint Louis
 652  Curtis Givens III         =  +1.46       98  |   +0.22 1389 |   +1.24  353 |  +16.91  338 |  Ohio St.
 653  Jaden Matingou            =  +1.46      128  |   +0.31 1287 |   +1.15  414 |   +7.52  922 |  Hawaii
 654  Jaydon Young              =  +1.46      119  |   +0.36 1242 |   +1.10  436 |  +14.46  443 |  North Carolina
 655  Chuck Bailey III          =  +1.46      169  |   +1.08  580 |   +0.38 1154 |   +6.55  982 |  Delaware
 656  Ahmad Nowell              =  +1.46      154  |   +1.26  467 |   +0.20 1368 |   +9.02  824 |  VCU
 657  Langston Redfield         =  +1.46       82  |   +0.36 1229 |   +1.09  443 |   +8.26  883 |  UC Irvine
 658  Kanon Catchings           =  +1.45      262  |   +0.24 1363 |   +1.21  371 |   +8.45  865 |  Georgia
 659  Jake Holmes               =  +1.45      128  |   +0.88  736 |   +0.57  914 |   +3.72 1214 |  UC San Diego
 660  Gus Yalden                =  +1.45       78  |   +0.36 1231 |   +1.09  448 |  +12.36  575 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Amael L'Etang             =  +1.45      217  |   +0.69  888 |   +0.75  729 |  +10.63  707 |  Dayton
 662  Elijah Fisher             =  +1.44      227  |   +0.96  666 |   +0.49 1010 |   +7.76  909 |  Seton Hall
 663  Mason Klabo               =  +1.44      170  |   +1.82  207 |   -0.38 2115 |   +5.42 1062 |  Illinois St.
 664  Joaquim Boumtje Boumtje   =  +1.44      189  |   +0.05 1569 |   +1.39  283 |  +12.23  592 |  Duke
 665  Marley Zeller             =  +1.44       87  |   +0.51 1068 |   +0.93  575 |   +9.82  759 |  Cal St. Fullerton
 666  Kanaan Carlyle            =  +1.43      270  |   +1.50  347 |   -0.07 1714 |   +6.28 1004 |  Fla. Atlantic
 667  Cooper Campbell           =  +1.43      250  |   +1.44  370 |   -0.00 1638 |   +3.98 1192 |  Liberty
 668  David Tubek               =  +1.43      198  |   +1.13  538 |   +0.30 1246 |   -1.66 1731 |  USC Upstate
 669  Jaquay Randolph           =  +1.43      245  |   +1.11  558 |   +0.32 1219 |   -3.27 1882 |  Portland St.
 670  Nikas Stuknys             =  +1.43      117  |   +1.05  593 |   +0.38 1160 |   +9.75  762 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Elijah Price              =  +1.43      237  |   +0.91  712 |   +0.52  969 |  +10.39  728 |  Nevada
 672  Chase Thompson            =  +1.43      234  |   +0.91  708 |   +0.52  972 |   +5.54 1054 |  Clemson
 673  Ted Neal                  =  +1.43      131  |   +0.37 1216 |   +1.06  463 |   +7.64  917 |  App State
 674  Andrew Phillips           =  +1.43      137  |   +1.23  489 |   +0.20 1362 |  +20.05  212 |  George Washington
 675  Sergej Macura             =  +1.43       73  |   +0.82  787 |   +0.61  875 |  +31.90   20 |  UCLA
 676  Jake Ensminger            =  +1.43      272  |   +0.22 1385 |   +1.20  373 |   +7.91  900 |  Santa Clara
 677  CJ Worsham                =  +1.43      105  |   +1.11  561 |   +0.32 1222 |   -0.25 1608 |  A&M-Corpus Christi
 678  Samis Calderon            =  +1.43      217  |   +0.51 1072 |   +0.92  585 |  +11.26  661 |  Butler
 679  Bryce Slay                =  +1.42      292  |   +0.87  744 |   +0.54  949 |   +6.83  958 |  Marshall
 680  DANIEL.JAMES              =  +1.41       83  |   +0.37 1217 |   +1.04  477 |  +10.08  744 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Kamari Jones              =  +1.40       98  |   +0.22 1383 |   +1.18  389 |   +2.02 1384 |  LIU
 682  Devin Royal               =  +1.40      275  |   +0.60  971 |   +0.80  688 |   +9.27  796 |  Villanova
 683  Jachai Cantave            =  +1.40       64  |   -0.15 1812 |   +1.55  222 |  +14.49  441 |  New Mexico St.
 684  Ian Platteeuw             =  +1.40      219  |   +0.09 1530 |   +1.32  315 |  +12.79  546 |  Davidson
 685  Jerrell Colbert           =  +1.40       69  |   +0.65  935 |   +0.75  731 |  +11.68  637 |  McNeese
 686  Brayden Young             =  +1.40      159  |   -0.60 2301 |   +2.00   93 |   +4.03 1187 |  Northeastern
 687  Khoi Thurmon              =  +1.39      123  |   +0.13 1487 |   +1.27  341 |  +10.68  703 |  Old Dominion
 688  Baron Walker              =  +1.39       67  |   +0.40 1189 |   +0.99  512 |  +19.24  238 |  Butler
 689  Elzie Harrington          =  +1.39      233  |   +0.97  662 |   +0.42 1092 |   +9.64  773 |  San Diego St.
 690  Rueben Chinyelu           =  +1.39      210  |   +2.37   82 |   -0.98 2694 |   +9.13  810 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Sebastian Rancik          =  +1.39      269  |   +1.81  215 |   -0.42 2152 |  +16.12  362 |  Florida St.
 692  Eric Mahaffey             =  +1.39      154  |   +0.52 1053 |   +0.86  632 |  +13.92  478 |  Cincinnati
 693  Obinna Ekezie Jr.         =  +1.39      127  |   +0.56 1019 |   +0.83  661 |  +12.85  543 |  Louisville
 694  Shane Cherry              =  +1.39      164  |   +0.88  734 |   +0.50  988 |   -0.12 1597 |  Mercer
 695  Jaden Brown               =  +1.38      101  |   -0.09 1741 |   +1.48  243 |  +11.45  651 |  Fairfield
 696  Dasonte Bowen             =  +1.38      263  |   +1.39  390 |   -0.01 1641 |  +12.42  571 |  Penn St.
 697  Corneilous Williams       =  +1.38      132  |   +2.40   77 |   -1.02 2728 |   +9.25  797 |  Memphis
 698  Josh Ward                 =  +1.38      167  |   +0.81  798 |   +0.57  911 |   +3.14 1261 |  Cal St. Fullerton
 699  Frankquon Sherman         =  +1.38      162  |   +0.66  919 |   +0.72  756 |  +13.40  510 |  High Point
 700  Quan Lax                  =  +1.37       80  |   +1.00  629 |   +0.38 1167 |   +3.71 1215 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Kyler Fox                 =  +1.37       65  |   +0.99  641 |   +0.38 1157 |  +21.57  161 |  Tennessee Tech
 702  Kyran Tilley              =  +1.37      196  |   +0.28 1323 |   +1.09  444 |   +8.76  842 |  Louisiana Tech
 703  Chandler Jackson          =  +1.37      168  |   +0.90  721 |   +0.47 1033 |   -6.13 2109 |  Milwaukee
 704  Nils Cooper               =  +1.37      149  |   +0.05 1570 |   +1.31  317 |   +2.95 1285 |  UC Irvine
 705  Josh Omojafo              =  +1.37      199  |   +0.91  713 |   +0.46 1043 |  +12.00  609 |  South Fla.
 706  Amare Bynum               =  +1.37      286  |   +1.54  330 |   -0.17 1840 |   +9.64  772 |  Ohio St.
 707  Max Vanlaningham          =  +1.37       97  |   +0.11 1504 |   +1.25  348 |   +2.49 1334 |  Long Beach St.
 708  Shane Kirker              =  +1.36      159  |   +1.15  526 |   +0.21 1340 |   -5.19 2023 |  Mercyhurst
 709  Edward Onyia              =  +1.36      139  |   +0.31 1285 |   +1.05  470 |   +4.62 1135 |  Marist
 710  Garrett Johnson           =  +1.36      231  |   +1.90  187 |   -0.54 2288 |  +12.10  602 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  RJ Johnson                =  +1.35      226  |   +0.55 1024 |   +0.80  693 |   +8.31  876 |  Mississippi St.
 712  Jayden Jones              =  +1.35      122  |   +0.49 1096 |   +0.86  629 |   -6.53 2142 |  Tennessee St.
 713  Xabi Lopez                =  +1.35       69  |   +1.20  499 |   +0.15 1430 |  +11.57  647 |  Abilene Christian
 714  Caleb Williams            =  +1.35      201  |   +1.19  508 |   +0.16 1420 |  +13.03  529 |  Georgetown
 715  Ryan Zan                  =  +1.34      233  |   -0.56 2267 |   +1.91  119 |   +4.94 1107 |  New Hampshire
 716  Matt Mayock               =  +1.34      231  |   +1.49  350 |   -0.15 1818 |   +3.96 1194 |  American
 717  Pop Isaacs                =  +1.34      230  |   +0.69  891 |   +0.65  824 |   +8.49  863 |  Oklahoma
 718  Ben Waller                =  +1.34       98  |   +1.22  491 |   +0.11 1479 |   +6.26 1008 |  UC Riverside
 719  Sean Jones                =  +1.33      279  |   +0.37 1226 |   +0.97  537 |   +1.31 1455 |  Toledo
 720  Reid Cason                =  +1.33      123  |   +0.50 1084 |   +0.83  654 |  +12.97  530 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Jayson Petty              =  +1.33      164  |   +0.70  883 |   +0.63  845 |   -0.11 1596 |  Central Mich.
 722  Eetu Heinonen             =  +1.33       80  |   -0.05 1692 |   +1.38  285 |  +20.07  211 |  Davidson
 723  Lase Olalere              =  +1.33      189  |   +0.18 1441 |   +1.15  412 |   +2.32 1348 |  Charleston So.
 724  Ari Fulton                =  +1.33      218  |   +0.69  898 |   +0.64  833 |  +13.51  502 |  St. Bonaventure
 725  Sam Hughes                =  +1.33      261  |   +0.62  959 |   +0.71  770 |   +3.74 1211 |  Boston U.
 726  Salim London              =  +1.33      250  |   +0.91  711 |   +0.42 1100 |   +4.96 1103 |  UAB
 727  Danny Carbuccia           =  +1.33      208  |   -0.78 2506 |   +2.11   71 |   +6.69  969 |  Massachusetts
 728  Braeden Shrewsberry       =  +1.32      279  |   +2.32   89 |   -0.99 2707 |  +10.73  701 |  Notre Dame
 729  Justin Kirby              =  +1.32      176  |   +0.31 1291 |   +1.02  495 |  +12.18  594 |  Miami (OH)
 730  DeMarcus Surratt          =  +1.32      160  |   +0.79  814 |   +0.53  959 |   -3.54 1906 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Aaron McBride             =  +1.32      192  |   +0.97  660 |   +0.35 1190 |   +8.80  837 |  LMU (CA)
 732  Eric Chatfield Jr         =  +1.32       95  |   +1.15  528 |   +0.17 1412 |   +4.35 1158 |  Bryant
 733  Grant Randall             =  +1.32      250  |   +0.87  742 |   +0.44 1069 |   +9.51  779 |  Dayton
 734  Brayden Gross             =  +1.32      133  |   +1.78  230 |   -0.46 2200 |   +3.11 1266 |  NIU
 735  Jalen Haynes              =  +1.32      231  |   +1.02  612 |   +0.29 1253 |   +4.43 1151 |  Southern Ill.
 736  Joshua Dalton             =  +1.31      215  |   +0.79  811 |   +0.52  970 |   -1.23 1690 |  Elon
 737  Junior County             =  +1.31      111  |   +0.93  686 |   +0.38 1163 |  +16.61  345 |  UConn
 738  Jalen Jackson             =  +1.31      291  |   +1.02  619 |   +0.30 1250 |  +11.64  642 |  Butler
 739  Austin Parks              =  +1.31      164  |   +0.34 1262 |   +0.97  534 |   +5.38 1067 |  Toledo
 740  Troy Plumtree             =  +1.31       66  |   +1.67  276 |   -0.36 2083 |   +6.49  987 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Trevon Payton             =  +1.31      194  |   -0.39 2098 |   +1.70  177 |   +2.96 1283 |  Bradley
 742  Isaiah Watts              =  +1.30      187  |   +0.65  926 |   +0.65  821 |   +4.57 1141 |  UTSA
 743  Okku Federiko             =  +1.30      216  |   +0.50 1083 |   +0.80  686 |   +5.76 1038 |  Northwestern
 744  Victor Payne              =  +1.30      118  |   +0.71  880 |   +0.59  883 |   +4.29 1168 |  Central Conn. St.
 745  Taylor Bol Bowen          =  +1.30      122  |   +0.80  801 |   +0.50  995 |  +12.61  562 |  Oregon
 746  Owen Freeman              =  +1.29      111  |   +1.60  306 |   -0.31 2010 |  +12.84  544 |  Auburn
 747  Miles Rubin               =  +1.29      200  |   -0.09 1737 |   +1.38  287 |  +12.03  606 |  Tennessee
 748  Pearson Carmichael        =  +1.29      190  |   +0.30 1298 |   +0.98  526 |  +12.26  586 |  Boise St.
 749  Cam Miles                 =  +1.28      240  |   +1.48  354 |   -0.20 1884 |   +4.97 1101 |  UNLV
 750  Brady Dunlap              =  +1.28      144  |   +0.25 1355 |   +1.03  483 |  +11.92  616 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Gallagher Placide         =  +1.28      179  |   +0.35 1247 |   +0.93  579 |  +12.02  607 |  Wake Forest
 752  Trent Perry               =  +1.28      117  |   +2.07  134 |   -0.79 2520 |  +15.79  378 |  Kansas
 753  TreVaun Clark             =  +1.27       93  |   +0.29 1312 |   +0.99  518 |  +11.22  665 |  UT Arlington
 754  Riccardo Greppi           =  +1.27      125  |   -0.21 1884 |   +1.48  246 |   -0.33 1614 |  Sam Houston
 755  Trevor Mullin             =  +1.26      281  |   +1.33  420 |   -0.07 1717 |   -0.48 1630 |  Yale
 756  D.J. Wagner               =  +1.26      252  |   +1.26  473 |   +0.01 1622 |   +6.27 1006 |  Maryland
 757  Michael Phillips II       =  +1.26       99  |   +0.47 1110 |   +0.79  700 |  +20.30  207 |  Marquette
 758  Ryan Hunt                 =  +1.26       97  |   +1.32  431 |   -0.06 1699 |  +18.10  284 |  TCU
 759  Bilal Abdur-Rahman        =  +1.26      124  |   -0.17 1840 |   +1.43  263 |   +7.40  927 |  Alabama A&M
 760  Michael Marcus Jr.        =  +1.26       70  |   +0.51 1065 |   +0.75  738 |  +21.02  181 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  M.J. Wardlow              =  +1.26       93  |   +0.87  747 |   +0.39 1142 |  +16.19  358 |  Lamar University
 762  Jamari Phillips           =  +1.26      159  |   +0.34 1256 |   +0.91  588 |   +4.97 1102 |  Washington St.
 763  Jaxon Johnson             =  +1.26      106  |   +0.51 1070 |   +0.75  735 |   +8.28  882 |  Utah
 764  RaSheed Jones             =  +1.25      135  |   +0.62  960 |   +0.63  840 |  +11.09  673 |  Rutgers
 765  Dax Hall                  =  +1.25      129  |   +1.81  213 |   -0.56 2305 |  +15.64  393 |  New Mexico
 766  Makhan Diouf              =  +1.25      133  |   -0.17 1841 |   +1.43  264 |   +0.92 1496 |  Lindenwood
 767  Jamari McDowell           =  +1.25      196  |   +1.70  260 |   -0.45 2192 |   +8.75  844 |  Wake Forest
 768  Alex Lloyd                =  +1.25       74  |   +0.92  702 |   +0.33 1209 |  +18.62  260 |  Florida
 769  Nate Pickens              =  +1.25      137  |   +0.56 1017 |   +0.69  794 |  +14.68  426 |  BYU
 770  Barrington Hargress       =  +1.25      256  |   +0.77  826 |   +0.48 1022 |   +5.18 1083 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Paulius Murauskas         =  +1.25      283  |   +1.36  406 |   -0.11 1772 |  +12.71  555 |  Arizona St.
 772  Wesley Yates III          =  +1.25       67  |   +0.80  807 |   +0.45 1059 |  +23.14  129 |  Washington
 773  Caleb Sanders             =  +1.25      245  |   +1.82  209 |   -0.58 2315 |   +6.32  999 |  Tennessee Tech
 774  Denton Forsythe           =  +1.24       94  |   +0.56 1011 |   +0.68  806 |  +13.84  484 |  Tulsa
 775  Luca Vincini              =  +1.24      107  |   +0.00 1624 |   +1.23  356 |  +13.41  508 |  San Diego St.
 776  Nick Allen                =  +1.24       80  |   +0.68  903 |   +0.56  931 |  +10.53  715 |  Illinois St.
 777  Josiah Moore              =  +1.24      211  |   +0.60  974 |   +0.64  838 |   +4.30 1167 |  Tulane
 778  Damien Mayo Jr.           =  +1.23      213  |   +1.74  248 |   -0.51 2254 |   +4.94 1106 |  Southern Ill.
 779  Filip Petkovski           =  +1.23      180  |   +1.09  572 |   +0.14 1449 |   +6.32  997 |  UT Martin
 780  Brayden O'Connor          =  +1.23      265  |   -0.63 2329 |   +1.85  134 |  +12.05  605 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Gavin Placide             =  +1.23      263  |   +0.42 1164 |   +0.81  680 |   +8.98  828 |  Wake Forest
 782  TJ Drain                  =  +1.23      110  |   +1.03  607 |   +0.20 1367 |   +7.94  896 |  Liberty
 783  CJ Beaumont               =  +1.23       80  |   +0.26 1345 |   +0.97  538 |  +13.93  476 |  Kennesaw St.
 784  Marcus Kell               =  +1.22      207  |   +0.97  656 |   +0.25 1305 |   +7.95  895 |  Furman
 785  Josiah Parker             =  +1.22      165  |   +1.28  454 |   -0.06 1697 |  +11.21  668 |  Georgetown
 786  Braydon Hawthorne         =  +1.22      121  |   +0.99  637 |   +0.23 1329 |   +7.92  899 |  Kentucky
 787  Willie Piggott Jr         =  +1.22       76  |   +0.28 1320 |   +0.94  568 |   +6.37  993 |  Troy
 788  Ayden Evans               =  +1.21      198  |   +0.29 1314 |   +0.93  580 |   +2.24 1355 |  Maine
 789  Ernest Shelton            =  +1.20      206  |   +0.93  691 |   +0.28 1271 |  +13.56  496 |  Boston College
 790  Justin Begg               =  +1.20      172  |   +0.77  830 |   +0.44 1078 |   -2.43 1805 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Jaden Bailes              =  +1.20      144  |   +0.76  834 |   +0.44 1072 |  +14.15  458 |  Seattle U
 792  Adlan Elamin              =  +1.20      104  |   +0.49 1095 |   +0.71  766 |  +15.81  374 |  Cincinnati
 793  Luke Skaljac              =  +1.20      152  |   +0.63  954 |   +0.57  913 |  +10.21  735 |  Miami (OH)
 794  Christian Martin          =  +1.20       68  |   +0.63  947 |   +0.57  921 |  +13.61  494 |  Massachusetts
 795  Dominykas Daubaris        =  +1.20      102  |   +0.91  707 |   +0.29 1263 |  +15.75  382 |  California
 796  Aaron Bradshaw            =  +1.19      105  |   +0.55 1033 |   +0.65  823 |   -7.24 2203 |  Tennessee St.
 797  Jalen Pitre               =  +1.19      101  |   +0.60  967 |   +0.59  891 |   -1.29 1693 |  Buffalo
 798  Nikola Dzepina            =  +1.19      244  |   +0.91  706 |   +0.28 1267 |   +6.89  955 |  Washington
 799  Armandas Bancevicius      =  +1.19       99  |   +0.04 1588 |   +1.15  413 |   +9.36  790 |  UT Martin
 800  Trey McKenney             =  +1.19      287  |   +2.11  125 |   -0.92 2638 |   +6.12 1020 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Caleb Embeya              =  +1.19      176  |   +1.13  540 |   +0.05 1550 |   +8.08  891 |  Towson
 802  Darren Buchanan Jr.       =  +1.18      201  |   +0.89  725 |   +0.29 1256 |   +8.52  859 |  Rutgers
 803  William Whorton           =  +1.18       91  |   +0.92  694 |   +0.26 1291 |  +11.38  654 |  Memphis
 804  Kaia Isaac                =  +1.18      177  |   -0.44 2155 |   +1.63  200 |   +0.48 1539 |  Portland
 805  Rrezon Elezaj             =  +1.18       67  |   +0.34 1264 |   +0.84  647 |  +11.26  662 |  App State
 806  Noah Meeusen              =  +1.18      163  |   +1.13  537 |   +0.04 1564 |  +11.78  629 |  DePaul
 807  Noah Lewis                =  +1.18       97  |   +0.69  897 |   +0.49 1003 |  +14.04  466 |  Wright St.
 808  Jaxon Kohler              =  +1.18      187  |   +1.55  322 |   -0.37 2103 |  +12.92  536 |  BYU
 809  Sam Brown                 =  +1.17      250  |   +0.41 1172 |   +0.76  725 |  +11.34  657 |  Davidson
 810  Isaiah Johnson-Arigu      =  +1.17      236  |   +1.69  264 |   -0.52 2264 |   -2.99 1856 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Efe Demirel               =  +1.17      174  |   +0.39 1199 |   +0.78  706 |  +12.13  597 |  Grand Canyon
 812  Kayde Dotson              =  +1.17       78  |   +0.53 1044 |   +0.64  835 |   +6.91  954 |  UC San Diego
 813  De'Ante Green             =  +1.17      215  |   +0.47 1112 |   +0.70  777 |   +9.39  786 |  Tennessee Tech
 814  Maruan Cicic              =  +1.17       86  |   +1.69  263 |   -0.53 2270 |   +1.29 1458 |  Green Bay
 815  Chendall Weaver           =  +1.16      142  |   +0.55 1028 |   +0.62  868 |  +20.05  213 |  Houston
 816  Jacob Bannarbie           =  +1.16      182  |   +0.33 1271 |   +0.83  662 |   +7.93  897 |  Providence
 817  Hunter Harding            =  +1.15      118  |   +1.58  308 |   -0.43 2162 |   +0.11 1572 |  Elon
 818  Drayton Jones             =  +1.15      214  |   +0.69  889 |   +0.46 1048 |  +13.29  517 |  Butler
 819  Kaleb Banks               =  +1.15      122  |   +0.01 1611 |   +1.14  416 |   +8.55  855 |  Tulsa
 820  Jamier Jones              =  +1.15      170  |   +0.36 1234 |   +0.79  697 |  +19.76  223 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Jack Benter               =  +1.15      204  |   +1.17  514 |   -0.02 1658 |   +9.62  775 |  Purdue
 822  Jojo McIver               =  +1.15      142  |   -0.08 1724 |   +1.23  361 |   +5.70 1044 |  Colorado St.
 823  Bubz Alvarez              =  +1.15      131  |   -0.03 1665 |   +1.18  392 |  +11.61  643 |  Houston Christian
 824  Jaxson Thompson           =  +1.14      240  |   +1.27  461 |   -0.13 1784 |   +2.67 1310 |  Rice
 825  Jake Wahlin               =  +1.14      174  |   +0.82  786 |   +0.32 1220 |  +12.61  561 |  BYU
 826  Tylen Riley               =  +1.14      155  |   +0.32 1278 |   +0.82  666 |  +11.88  619 |  Cincinnati
 827  Parker Jones              =  +1.14      195  |   +0.93  689 |   +0.21 1341 |   +1.82 1403 |  Colgate
 828  Jaylon Dean-Vines         =  +1.14       88  |   +0.50 1079 |   +0.64  836 |   +3.76 1210 |  McNeese
 829  Dylan Ducommun            =  +1.14      183  |   +0.36 1239 |   +0.78  711 |   -4.17 1949 |  Buffalo
 830  Kris Parker               =  +1.14      133  |   -0.69 2400 |   +1.83  142 |  +10.87  690 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Cedric Taylor III         =  +1.13      238  |   -0.19 1860 |   +1.32  308 |   +2.02 1383 |  Howard
 832  Mekai Johnson             =  +1.13       79  |   +0.03 1597 |   +1.10  433 |  +12.50  568 |  Saint Joseph's
 833  Avantae Parker            =  +1.13      188  |   +0.89  724 |   +0.24 1317 |   -0.37 1617 |  Queens (NC)
 834  Ofri Naveh                =  +1.13      232  |   +0.52 1055 |   +0.61  873 |   +2.65 1315 |  Middle Tenn.
 835  Camden Heide              =  +1.13      201  |   +0.95  671 |   +0.18 1392 |  +11.01  679 |  South Carolina
 836  Dylan Darling             =  +1.13      235  |   -0.50 2203 |   +1.62  202 |  +12.24  590 |  Grand Canyon
 837  Oscar Goodman             =  +1.13       80  |   +0.63  948 |   +0.49 1002 |  +16.87  339 |  Michigan
 838  Aginaldo Neto             =  +1.13      286  |   +0.82  782 |   +0.30 1245 |  +10.27  733 |  Boise St.
 839  Acen Jimenez              =  +1.12      117  |   +0.94  683 |   +0.19 1380 |   +6.17 1017 |  Dartmouth
 840  Micah Robinson            =  +1.12      284  |   +1.60  304 |   -0.48 2221 |  +10.41  727 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Joah Chappelle            =  +1.12      140  |   +0.58  989 |   +0.54  957 |   +4.62 1136 |  Tulane
 842  Tariq Francis             =  +1.12      215  |   +1.34  417 |   -0.22 1900 |   +8.41  869 |  Rutgers
 843  Davion Hill               =  +1.11      175  |   +1.51  342 |   -0.39 2125 |  +11.14  669 |  San Diego
 844  Isaiah Brown              =  +1.11       66  |   +0.59  978 |   +0.51  977 |   +7.31  932 |  Howard
 845  Rolyns Aligbe             =  +1.11      144  |   -0.10 1752 |   +1.21  370 |  +14.13  459 |  Xavier
 846  Halvine Dzellat           =  +1.11      225  |   +0.12 1491 |   +0.98  524 |  +12.42  572 |  Seattle U
 847  Xavier Amos               =  +1.11      109  |   -0.24 1925 |   +1.35  298 |   +9.15  808 |  Loyola Chicago
 848  Josh Gatete               =  +1.11      144  |   +1.31  439 |   -0.20 1883 |   +4.40 1153 |  Air Force
 849  Finley Bizjack            =  +1.10      207  |   +0.83  771 |   +0.27 1278 |  +12.76  551 |  West Virginia
 850  Hudson Scroggins          =  +1.10       65  |   +0.92  693 |   +0.18 1395 |  +10.58  711 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Sir Issac Herron          =  +1.10       90  |   +0.74  851 |   +0.36 1178 |   +6.42  990 |  Temple
 852  Tre Holloman              =  +1.10      192  |   +0.95  674 |   +0.16 1425 |  +10.20  736 |  Grand Canyon
 853  Isaiah Lewis              =  +1.10       91  |   +0.07 1559 |   +1.03  481 |   -0.42 1626 |  A&M-Corpus Christi
 854  Lathan Sommerville        =  +1.10      125  |   +1.22  494 |   -0.12 1777 |   +8.70  846 |  Washington
 855  Jalen Vazquez             =  +1.10      187  |   +1.00  628 |   +0.10 1494 |   +3.09 1269 |  Lehigh
 856  Gregory Dunson Jr         =  +1.10       74  |   +0.65  930 |   +0.45 1064 |  +10.71  702 |  Colorado St.
 857  Jeremiah Davis            =  +1.10      176  |   +1.94  173 |   -0.84 2562 |   +2.16 1364 |  Montana St.
 858  Bubu Benjamin             =  +1.10      194  |   +0.32 1283 |   +0.78  712 |   +8.25  884 |  Old Dominion
 859  Isaac Hawkins             =  +1.10      161  |   +1.00  626 |   +0.09 1501 |   +4.53 1146 |  Utah Valley
 860  Zach Halligan             =  +1.09      147  |   -0.23 1904 |   +1.32  314 |  +10.61  709 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Brock Mendoza             =  +1.09      113  |   +1.19  506 |   -0.10 1756 |   +1.04 1484 |  Central Mich.
 862  Brandon Lee               =  +1.09      181  |   +1.32  430 |   -0.23 1916 |   +9.00  826 |  James Madison
 863  Mouhamed Sylla            =  +1.08      141  |   +0.67  915 |   +0.41 1104 |  +13.35  513 |  West Virginia
 864  Elliot Cadeau             =  +1.08      280  |   +0.30 1303 |   +0.78  705 |   +6.89  956 |  Michigan
 865  Derwin Hodge              =  +1.08       98  |   +0.65  925 |   +0.42 1091 |   +2.02 1382 |  South Carolina St.
 866  Jeremiah Anderson         =  +1.08      128  |   +0.52 1058 |   +0.56  928 |   +3.20 1257 |  Merrimack
 867  Phat Phat Brooks          =  +1.08      215  |   +1.51  339 |   -0.43 2171 |   -1.91 1753 |  Central Mich.
 868  Yonatan Levy              =  +1.08      188  |   +0.74  846 |   +0.33 1208 |   +5.00 1098 |  Chattanooga
 869  Imanuel Zorgvol           =  +1.07      128  |   +0.02 1604 |   +1.05  467 |   +1.28 1460 |  Hofstra
 870  Evan Boisdur              =  +1.07      172  |   +0.68  908 |   +0.40 1135 |   +1.61 1421 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Roman Domon               =  +1.07      279  |   +0.46 1122 |   +0.61  870 |  +14.15  457 |  Murray St.
 872  Grant Neal                =  +1.07      137  |   +0.45 1133 |   +0.62  859 |   -4.31 1961 |  Bellarmine
 873  Milhan Charles            =  +1.07      120  |   +0.75  839 |   +0.32 1225 |   +8.91  833 |  Fla. Atlantic
 874  Kayvaun Mulready          =  +1.07      282  |   +1.92  180 |   -0.86 2567 |  +10.08  745 |  Georgetown
 875  Torey Alston              =  +1.07      180  |   +2.02  153 |   -0.95 2665 |   +6.64  975 |  VCU
 876  Trevon Carter-Givens      =  +1.07       92  |   -0.39 2096 |   +1.46  254 |  +13.99  472 |  Creighton
 877  Kamden McGilveary         =  +1.07       89  |   +1.11  553 |   -0.05 1688 |   -3.56 1910 |  Ball St.
 878  Jelani Hamilton           =  +1.07      161  |   +1.76  236 |   -0.70 2426 |   +8.62  852 |  Fla. Atlantic
 879  Ryan Burbach              =  +1.06       94  |   -0.11 1763 |   +1.18  393 |   +6.81  959 |  Cornell
 880  Tristan Beckford          =  +1.06      199  |   +1.24  480 |   -0.18 1851 |   +4.02 1189 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Trey Pearson              =  +1.06       89  |   -0.12 1770 |   +1.18  390 |  +17.41  309 |  High Point
 882  Antonio Dorn              =  +1.06       91  |   +0.97  655 |   +0.08 1509 |  +13.45  506 |  Wake Forest
 883  Kolton Mitchell           =  +1.06      189  |   +1.34  416 |   -0.28 1979 |   +6.07 1023 |  Ohio
 884  Sam Wright                =  +1.06      174  |   +0.85  754 |   +0.20 1364 |   +2.45 1338 |  Colgate
 885  Alex Mack                 =  +1.05      129  |   +0.16 1461 |   +0.89  606 |   -4.31 1960 |  Canisius
 886  Taj Manning               =  +1.05      125  |   +0.33 1275 |   +0.72  753 |  +17.02  331 |  Iowa St.
 887  Darius Ratliff            =  +1.05      193  |   +0.67  913 |   +0.38 1164 |  +18.30  272 |  Southern California
 888  Kole Williams             =  +1.05      118  |   +0.94  677 |   +0.10 1489 |   +0.21 1565 |  Le Moyne
 889  Jaidyn Coon               =  +1.05       77  |   +0.49 1090 |   +0.55  939 |  +24.49   98 |  Iowa
 890  Jayden Harris             =  +1.05      235  |   +0.50 1088 |   +0.55  942 |   +3.03 1275 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Jake Davis                =  +1.05       76  |   -0.74 2454 |   +1.79  155 |   +3.14 1262 |  Cal Poly
 892  Michael Zanoni            =  +1.04      290  |   +0.94  684 |   +0.11 1485 |   +2.52 1329 |  Penn
 893  Onyx Nnani                =  +1.04      224  |   -0.02 1656 |   +1.06  461 |   -0.56 1637 |  Bryant
 894  Tahaad Pettiford          =  +1.04      196  |   +1.15  531 |   -0.11 1765 |   +8.28  879 |  Auburn
 895  Kobi Williams             =  +1.04      172  |   +1.20  502 |   -0.16 1822 |   +7.48  923 |  Tulsa
 896  Jay Rodgers               =  +1.04       88  |   +0.52 1059 |   +0.52  973 |  +15.59  395 |  Penn St.
 897  Jalen Haralson            =  +1.04      144  |   +0.82  783 |   +0.21 1337 |   +9.98  749 |  Tennessee
 898  Jovan Milicevic           =  +1.04      227  |   -0.16 1819 |   +1.19  380 |  +12.00  608 |  Xavier
 899  Isaiah Brown              =  +1.04      108  |   +0.83  777 |   +0.21 1350 |   +9.96  751 |  Florida
 900  Emmanuel Okorafor         =  +1.03       87  |   +0.71  871 |   +0.32 1224 |  +11.53  649 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Eli Shetlar               =  +1.03      154  |   -0.49 2201 |   +1.52  231 |   +5.46 1061 |  Drake
 902  Jeremy Foumena            =  +1.03      116  |   +0.72  865 |   +0.31 1233 |   +7.75  910 |  UNLV
 903  Montana Wheeler           =  +1.03      112  |   +0.82  790 |   +0.21 1345 |   +5.73 1040 |  Kansas St.
 904  Taj Au-Duke               =  +1.03      231  |   +0.40 1183 |   +0.62  853 |  +12.29  583 |  St. Bonaventure
 905  Gerard O'Keefe            =  +1.03      234  |   +0.58  998 |   +0.45 1057 |   +7.00  952 |  Columbia
 906  Jefferson McLamb          =  +1.03      172  |   +0.03 1598 |   +1.00  510 |   -0.03 1587 |  Charleston So.
 907  Colin White               =  +1.02      107  |   +0.21 1395 |   +0.81  678 |  +10.80  693 |  Akron
 908  Duke Brennan              =  +1.02       74  |   +0.60  975 |   +0.43 1087 |  +21.06  179 |  Oklahoma
 909  Jhett Carter              =  +1.02      170  |   +2.06  140 |   -1.03 2739 |   +1.62 1420 |  Wofford
 910  Noah Cleveland            =  +1.02      158  |   +0.15 1466 |   +0.87  626 |   +4.26 1171 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Luka Savanovic            =  +1.02       89  |   +0.87  743 |   +0.15 1434 |   +4.50 1148 |  Campbell
 912  Cooper Schwieger          =  +1.02      115  |   +0.29 1307 |   +0.73  751 |  +18.80  253 |  Florida St.
 913  T.O. Barrett              =  +1.02      117  |   -0.89 2610 |   +1.91  116 |  +20.77  191 |  Vanderbilt
 914  Lazar Djokovic            =  +1.02      203  |   +0.39 1197 |   +0.63  846 |   +6.27 1005 |  VCU
 915  George Natsvlishvili      =  +1.02      102  |   +0.30 1301 |   +0.72  761 |   +5.95 1029 |  Winthrop
 916  Jeremy Clayville          =  +1.01       74  |   +0.63  945 |   +0.38 1162 |   +0.47 1540 |  Le Moyne
 917  Jordan Smith Jr           =  +1.01      209  |   +1.30  442 |   -0.29 1994 |   +6.86  957 |  Arkansas
 918  Will Felton               =  +1.01      144  |   -0.48 2189 |   +1.49  238 |   +7.31  931 |  N.C. A&T
 919  Will James, Jr.           =  +1.01      178  |   -0.31 1989 |   +1.32  312 |   +2.02 1381 |  Toledo
 920  Johan Munch               =  +1.01      142  |   +0.70  887 |   +0.31 1237 |  +10.92  686 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Greg Jones                =  +1.01      213  |   +0.60  969 |   +0.40 1123 |   +2.13 1369 |  American
 922  Evan Ashe                 =  +1.00      112  |   +0.87  746 |   +0.13 1455 |   +2.60 1321 |  Binghamton
 923  Sekou Konneh              =  +1.00      151  |   +1.22  492 |   -0.22 1907 |  +11.71  632 |  San Diego
 924  Fynn Lastring             =  +0.99      110  |   +0.65  929 |   +0.34 1197 |   +7.89  904 |  New Mexico
 925  LA Pratt                  =  +0.99      272  |   +0.96  665 |   +0.03 1581 |   +3.67 1217 |  Northwestern
 926  Samuel Hincapie           =  +0.99      220  |   +0.31 1293 |   +0.69  797 |   +2.60 1322 |  North Dakota
 927  Kendall Campbell          =  +0.99      133  |   +0.99  638 |   +0.00 1634 |   +5.72 1042 |  ETSU
 928  Anthony Isaac Jr.         =  +0.99      161  |   +0.23 1377 |   +0.76  726 |   +3.95 1197 |  Purdue Fort Wayne
 929  Rashad King               =  +0.99      314  |   +0.58  997 |   +0.41 1114 |   -0.33 1613 |  Northeastern
 930  Alonzo Dodd               =  +0.98      192  |   +1.25  475 |   -0.27 1960 |   -3.38 1892 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Tajh Ariza                =  +0.98      125  |   +0.30 1304 |   +0.69  795 |   +5.25 1075 |  Oregon
 932  Ven-Allen Lubin           =  +0.98      253  |   +0.66  922 |   +0.33 1217 |  +13.53  498 |  NC State
 933  Julius Thedford           =  +0.98      159  |   +0.72  859 |   +0.26 1295 |   +7.14  941 |  Memphis
 934  Kerem Konan               =  +0.98      209  |   +0.39 1196 |   +0.59  889 |   +7.44  925 |  Duquesne
 935  Malick Kordel             =  +0.98      123  |   +0.21 1405 |   +0.77  718 |  +14.01  470 |  Minnesota
 936  Jaylin Stewart            =  +0.98      105  |   +1.40  383 |   -0.42 2155 |   +6.27 1007 |  SMU
 937  Christian Jones           =  +0.98      160  |   +0.36 1238 |   +0.62  863 |  +13.74  488 |  Murray St.
 938  CJ Luster                 =  +0.97      229  |   +1.64  281 |   -0.67 2407 |   +7.43  926 |  UNCW
 939  Ty'Reek Coleman           =  +0.97      119  |   +0.74  849 |   +0.23 1325 |  +20.04  214 |  Iowa
 940  Gavin Doty                =  +0.97      188  |   +0.97  658 |   -0.00 1639 |  +12.27  585 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Jacob Bascom              =  +0.97       93  |   -0.36 2039 |   +1.32  309 |   +3.85 1205 |  Central Mich.
 942  Marcis Ponder             =  +0.97      174  |   +0.74  844 |   +0.22 1330 |  +16.46  350 |  Florida St.
 943  Davion Hannah             =  +0.97       99  |   -0.17 1836 |   +1.14  421 |  +18.50  262 |  South Carolina
 944  Jay Tyler                 =  +0.96      153  |   +0.15 1468 |   +0.81  674 |   +6.53  984 |  Louisiana Tech
 945  Kris Keinys               =  +0.96      121  |   +0.44 1146 |   +0.52  976 |  +10.93  685 |  Houston Christian
 946  Luke Wilson               =  +0.96      172  |   +0.34 1260 |   +0.62  864 |   +8.56  854 |  Syracuse
 947  Braden Frager             =  +0.96      230  |   +1.18  511 |   -0.22 1908 |  +14.72  424 |  Nebraska
 948  Arne Osojnik              =  +0.95       76  |   -0.25 1936 |   +1.21  372 |   +2.18 1363 |  Northwestern St.
 949  Milan Momcilovic          =  +0.95      268  |   +1.04  600 |   -0.09 1745 |   +2.41 1344 |  Kentucky
 950  Anton Bonke               =  +0.95       96  |   +0.27 1335 |   +0.69  801 |  +15.70  388 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Khaafiq Myers             =  +0.95      235  |   +0.35 1250 |   +0.60  879 |   +6.80  960 |  Saint Joseph's
 952  Jonovan Wilkinson         =  +0.95      166  |   +1.37  400 |   -0.42 2154 |   +5.96 1028 |  St. Thomas (MN)
 953  Josh Reed                 =  +0.95      244  |   +0.89  732 |   +0.06 1542 |  +10.78  695 |  Penn St.
 954  Jean Aranguren            =  +0.94      186  |   +0.27 1326 |   +0.67  812 |  +15.89  369 |  George Washington
 955  Skyy Clark                =  +0.94      296  |   +1.12  546 |   -0.18 1852 |  +15.36  404 |  LSU
 956  Seydina N'Diaye           =  +0.94      147  |   -0.05 1694 |   +0.99  513 |   +6.18 1015 |  FIU
 957  Rylan Parsley             =  +0.94       66  |   +0.05 1579 |   +0.89  604 |   +8.41  870 |  Fresno St.
 958  Jacob McFarland           =  +0.94       67  |   +0.98  646 |   -0.05 1690 |  +11.67  639 |  Pacific
 959  Michael Madueme           =  +0.93      150  |   -0.63 2340 |   +1.56  215 |   +9.09  815 |  Columbia
 960  Ryan Beasley              =  +0.93      272  |   +0.89  728 |   +0.04 1573 |   +6.21 1010 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Giannos Xanthopoulos      =  +0.93       82  |   -0.46 2175 |   +1.39  280 |   +5.73 1041 |  New Hampshire
 962  Jayce Nathaniel           =  +0.93      170  |   +0.47 1115 |   +0.46 1042 |   +6.05 1025 |  UIC
 963  Malik Reneau              =  +0.93      167  |   +0.82  784 |   +0.11 1487 |  +15.69  389 |  Miami (FL)
 964  Javan Simmons             =  +0.93      209  |   +0.93  687 |   -0.01 1642 |   +4.19 1175 |  Ohio
 965  Christopher Kirkpatrick   =  +0.93      194  |   +0.52 1054 |   +0.40 1125 |   +3.40 1235 |  Princeton
 966  Logan Imes                =  +0.92      193  |   +0.36 1227 |   +0.56  927 |   +8.84  836 |  Notre Dame
 967  Tristian Ford             =  +0.92      265  |   +1.46  361 |   -0.53 2281 |   +7.80  908 |  Dayton
 968  Josh Bowman               =  +0.92      101  |   +1.26  465 |   -0.34 2061 |   +8.53  856 |  Chattanooga
 969  Bo Ogden                  =  +0.92      114  |   +0.03 1596 |   +0.89  605 |  +19.99  215 |  Texas
 970  Kruz McClure              =  +0.92      155  |   -0.61 2306 |   +1.53  230 |  +13.13  523 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Drae Vasser               =  +0.92       80  |   +0.46 1121 |   +0.46 1047 |   +3.97 1193 |  Eastern Ky.
 972  Mohammad Habhab           =  +0.92      184  |   +0.48 1099 |   +0.44 1074 |   +5.87 1032 |  Eastern Mich.
 973  Jazz Gardner              =  +0.92      130  |   -0.29 1976 |   +1.20  374 |  +12.35  577 |  Saint Mary's (CA)
 974  Torian Lee                =  +0.91       64  |   +0.14 1477 |   +0.77  717 |   +5.01 1096 |  UC Irvine
 975  Tylis Jordan              =  +0.91      297  |   +1.54  325 |   -0.63 2367 |   +8.78  840 |  Georgia Tech
 976  Amon Dörries              =  +0.91      223  |   +2.15  119 |   -1.24 2870 |   +6.21 1012 |  Richmond
 977  LJ Smith                  =  +0.91      152  |   +0.85  755 |   +0.05 1553 |  +11.98  611 |  Ohio St.
 978  LeJuan Watts              =  +0.91      229  |   +0.72  860 |   +0.18 1388 |   +6.61  979 |  Washington
 979  Efeosa Oliogu-Elabor      =  +0.90      187  |   -0.01 1642 |   +0.91  590 |  +13.05  527 |  George Mason
 980  Jayden Riley              =  +0.90       76  |   +0.46 1126 |   +0.44 1067 |   -0.53 1634 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Caleb Foster              =  +0.90      172  |   +0.34 1263 |   +0.56  923 |   +9.23  800 |  Duke
 982  Adriel Nyorha             =  +0.90      275  |   +1.10  564 |   -0.20 1886 |   +5.20 1079 |  Pacific
 983  Todd Brogna               =  +0.90      215  |   +0.18 1440 |   +0.72  759 |   -0.38 1620 |  Merrimack
 984  Jimmy Oladokun Jr.        =  +0.90      196  |   -0.42 2126 |   +1.31  320 |   +2.47 1336 |  Rice
 985  Zach Clemence             =  +0.89      193  |   +1.39  387 |   -0.50 2236 |  +10.33  732 |  Texas A&M
 986  Elijah Parker             =  +0.89      111  |   +0.07 1549 |   +0.82  667 |   +1.43 1443 |  Central Conn. St.
 987  Ishan Sharma              =  +0.89      240  |   +0.43 1160 |   +0.47 1037 |   +3.81 1206 |  Saint Louis
 988  Koren Johnson             =  +0.89       86  |   +0.09 1522 |   +0.80  692 |   +3.20 1256 |  Portland St.
 989  Jameel Morris             =  +0.89      139  |   +0.25 1351 |   +0.63  843 |   -6.07 2106 |  Bethune-Cookman
 990  Darnell Lloyd IV          =  +0.88      115  |   -0.86 2588 |   +1.74  163 |   +5.39 1066 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  A'lahn Sumler             =  +0.88      272  |   +0.86  752 |   +0.03 1593 |  +12.43  570 |  Pittsburgh
 992  Jackson Holt              =  +0.88      121  |   -0.31 1986 |   +1.19  383 |   -0.66 1647 |  Eastern Ky.
 993  Davis Fogle               =  +0.88      237  |   +0.71  873 |   +0.17 1413 |   +7.73  911 |  Gonzaga
 994  Trevon Lewis              =  +0.87       91  |   +0.17 1454 |   +0.70  775 |  -11.38 2527 |  Texas Southern
 995  Deron Rippey Jr.          =  +0.87       98  |   -0.45 2164 |   +1.32  310 |  +13.99  471 |  Duke
 996  Jaxson Bell               =  +0.87       78  |   +0.23 1374 |   +0.63  841 |   +9.24  798 |  Furman
 997  Derek Rollins             =  +0.87       98  |   +0.57 1008 |   +0.30 1243 |   -1.64 1729 |  Lindenwood
 998  Tanner Hayhurst           =  +0.87      162  |   +0.00 1625 |   +0.86  630 |   +9.08  816 |  Western Mich.
 999  Alliou Fall               =  +0.86      126  |   -0.83 2559 |   +1.69  180 |   +5.12 1085 |  Iona
1000  Isaiah Sy                 =  +0.86      168  |   -0.78 2504 |   +1.64  196 |   +9.02  823 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Ali Assran                =  +0.86       72  |   +0.06 1568 |   +0.81  681 |   +0.18 1568 |  Cal Poly
1002  Clyde Walters             =  +0.86       91  |   +0.03 1591 |   +0.82  663 |  +12.26  588 |  Providence
1003  Panagiotis Pagonis        =  +0.86      191  |   +0.63  952 |   +0.23 1328 |   +1.55 1429 |  Drexel
1004  Xavier McKinney           =  +0.86       91  |   +1.03  605 |   -0.18 1848 |   +1.64 1419 |  Cleveland St.
1005  Cobi Campbell             =  +0.85       88  |   +1.52  334 |   -0.67 2401 |   +6.35  995 |  Liberty
1006  Jorke Aav                 =  +0.85      125  |   -0.25 1935 |   +1.10  437 |   +2.89 1292 |  Longwood
1007  Dallas Gardner            =  +0.85      345  |   +0.72  866 |   +0.13 1461 |   +0.05 1576 |  Ga. Southern
1008  Terrance Arceneaux        =  +0.85      136  |   +0.70  886 |   +0.15 1436 |  +16.74  343 |  George Washington
1009  Timoty van der Knaap      =  +0.85      133  |   -1.06 2748 |   +1.91  117 |   +1.67 1417 |  Bradley
1010  Triston Wilson            =  +0.84      231  |   +1.18  510 |   -0.34 2068 |   -5.83 2086 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Nick Townsend             =  +0.84      320  |   +0.53 1043 |   +0.31 1236 |   +6.67  971 |  Stanford
1012  John Carter               =  +0.84      139  |   -0.36 2051 |   +1.20  377 |  +11.22  667 |  Davidson
1013  Iyran Francis Jr.         =  +0.84      137  |   +0.76  837 |   +0.08 1519 |   +8.66  848 |  Louisiana Tech
1014  Money Williams            =  +0.84      197  |   +1.05  595 |   -0.22 1894 |   +7.91  901 |  Boston College
1015  Roor Akhuar               =  +0.83      155  |   -0.61 2316 |   +1.44  257 |   +7.71  912 |  Fordham
1016  Jonah Butler              =  +0.83       72  |   +0.17 1451 |   +0.66  817 |  +12.87  542 |  Stony Brook
1017  Luke Winkel               =  +0.83      196  |   +0.69  893 |   +0.14 1448 |   +3.05 1273 |  North Dakota
1018  Oliver Kanden             =  +0.83      100  |   +1.75  241 |   -0.92 2640 |   +3.46 1230 |  Pepperdine
1019  LaDricus Pittman          =  +0.83      212  |   +0.80  802 |   +0.03 1588 |   +0.63 1519 |  Drexel
1020  Max Weisbrod              =  +0.83      243  |   +2.80   35 |   -1.98 3139 |   +1.58 1422 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Macon Emory               =  +0.82      146  |   +0.38 1212 |   +0.45 1061 |   +8.46  864 |  Tulsa
1022  Morris Ugusuk             =  +0.82      170  |   +1.26  472 |   -0.43 2168 |   +6.08 1021 |  Stony Brook
1023  Abou Magassa              =  +0.82      127  |   +0.98  649 |   -0.16 1820 |   -0.76 1657 |  UNC Asheville
1024  Ladji Coulibaly           =  +0.82      105  |   +0.32 1280 |   +0.51  980 |  +13.78  487 |  Seattle U
1025  Jordan Watford            =  +0.82      224  |   +1.93  176 |   -1.11 2802 |   -3.02 1861 |  Queens (NC)
1026  Isaiah Howard             =  +0.82      207  |   +0.35 1251 |   +0.47 1031 |   -0.22 1605 |  Grambling
1027  BJ Ranson                 =  +0.82      225  |   -0.08 1729 |   +0.90  600 |   +6.77  963 |  Saint Joseph's
1028  Shane Blakeney            =  +0.81      121  |   +0.45 1136 |   +0.36 1180 |  +13.81  485 |  South Carolina
1029  Kam Williams              =  +0.81       96  |   -0.46 2174 |   +1.27  336 |   +2.09 1376 |  Kentucky
1030  Akai Fleming              =  +0.81       96  |   +0.64  940 |   +0.17 1408 |  +15.34  407 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Matt Able                 =  +0.81      214  |   +1.35  414 |   -0.54 2283 |   +6.65  973 |  North Carolina
1032  Myles Blackley            =  +0.81      189  |   -0.87 2597 |   +1.68  186 |   +2.14 1367 |  New Hampshire
1033  Jevon Hill                =  +0.81      169  |   +1.25  478 |   -0.44 2183 |   +9.46  781 |  San Diego
1034  Jalen Wilson              =  +0.81      149  |   -0.36 2049 |   +1.17  399 |   -3.70 1921 |  UNI
1035  Goc Malual                =  +0.81       65  |   -1.15 2801 |   +1.96  104 |  +11.07  674 |  Colorado
1036  Tianhao (Howie) Wu        =  +0.80       87  |   +1.13  545 |   -0.32 2040 |  -11.66 2549 |  Mississippi Val.
1037  Lazerek Houston           =  +0.80      227  |   +1.57  316 |   -0.76 2492 |   +0.90 1500 |  Washington St.
1038  Bangot Dak                =  +0.80      136  |   +0.18 1434 |   +0.62  857 |  +19.46  232 |  Vanderbilt
1039  Karim Rtail               =  +0.80      136  |   +1.80  217 |   -1.00 2714 |   +2.97 1281 |  Campbell
1040  Marqui Worthy             =  +0.80      188  |   +1.13  541 |   -0.33 2049 |   +9.18  804 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Sean Logan                =  +0.80      215  |   -0.84 2573 |   +1.64  199 |   +7.07  950 |  Saint Joseph's
1042  Luke Moore                =  +0.80      193  |   -0.05 1693 |   +0.85  643 |   -5.01 2006 |  Central Ark.
1043  Gabriel Landeira          =  +0.80      115  |   +0.59  985 |   +0.21 1346 |  +12.52  567 |  Georgetown
1044  Terrence Brown            =  +0.80      226  |   +0.30 1297 |   +0.49 1001 |   +6.51  986 |  North Carolina
1045  Jackson Hicke             =  +0.80      267  |   -0.52 2235 |   +1.32  313 |   +1.51 1436 |  Princeton
1046  Buddy Hammer Jr.          =  +0.80      133  |   -0.02 1660 |   +0.82  665 |   +9.63  774 |  Akron
1047  Ben Oosterbaan            =  +0.79      195  |   -0.39 2092 |   +1.18  391 |   +8.20  886 |  San Francisco
1048  Peteris Pinnis            =  +0.79       92  |   +0.07 1554 |   +0.72  755 |  +17.81  296 |  Oregon St.
1049  Brett Freeman             =  +0.79      103  |   -0.01 1645 |   +0.80  684 |   +4.26 1170 |  Tarleton St.
1050  Desmond Kent Jr.          =  +0.79      107  |   +0.62  956 |   +0.16 1417 |   -5.43 2056 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Kendrick De Luna          =  +0.79       77  |   -0.02 1653 |   +0.81  682 |   +4.72 1129 |  Cal St. Fullerton
1052  Jayden Thomas             =  +0.78       87  |   +0.73  858 |   +0.06 1541 |   +2.21 1359 |  North Dakota
1053  Andrija Vukovic           =  +0.78       74  |   +1.19  503 |   -0.41 2143 |  +19.28  237 |  George Washington
1054  Boogie Fland              =  +0.78      121  |   +0.45 1139 |   +0.34 1206 |   +3.92 1202 |  Florida
1055  Gediminas Alisas          =  +0.78      146  |   +1.31  435 |   -0.53 2279 |   +3.93 1201 |  SFA
1056  Isaac Davis               =  +0.78      166  |   +0.77  832 |   +0.01 1610 |   +3.41 1234 |  Utah Valley
1057  Carter Bjerke             =  +0.78      252  |   +0.99  634 |   -0.21 1891 |   +4.02 1188 |  St. Thomas (MN)
1058  Fabian Flores             =  +0.78      125  |   -1.15 2797 |   +1.92  115 |  +13.40  509 |  DePaul
1059  Chase Walker              =  +0.77      131  |   +2.05  141 |   -1.28 2898 |   +4.13 1180 |  Illinois St.
1060  Erik Makke                =  +0.77      161  |   +1.42  379 |   -0.64 2374 |   +3.37 1238 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Izaiah Pasha              =  +0.77      160  |   +0.25 1361 |   +0.52  967 |   +8.74  845 |  Duquesne
1062  Zander Carter             =  +0.77      253  |   +0.80  805 |   -0.02 1662 |   +2.49 1333 |  Liberty
1063  Neiko Mundey              =  +0.77       66  |   +0.68  904 |   +0.09 1502 |  +17.63  303 |  Texas A&M
1064  Gavin Ripp                =  +0.77      231  |   +0.56 1012 |   +0.21 1348 |   +5.32 1070 |  Pacific
1065  Jacob Dar                 =  +0.77      256  |   +0.37 1221 |   +0.40 1127 |   +1.26 1461 |  Rice
1066  Ahmere Carson             =  +0.77      184  |   +0.28 1321 |   +0.49 1008 |   -3.92 1937 |  Green Bay
1067  Chase Martin              =  +0.77      133  |   -0.08 1731 |   +0.85  641 |   +1.88 1396 |  Oral Roberts
1068  Mier Panoam               =  +0.76      221  |   +0.92  701 |   -0.15 1817 |   +4.84 1118 |  UT Arlington
1069  Jayden Dawson             =  +0.76      183  |   +0.03 1601 |   +0.74  747 |   +3.93 1200 |  Loyola Chicago
1070  Jerrin Samuel             =  +0.76       93  |   +0.01 1622 |   +0.76  728 |   +9.89  755 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Tyler Doyle               =  +0.76      266  |   +0.90  715 |   -0.14 1800 |   -7.99 2272 |  Bellarmine
1072  Boubacar Djigo            =  +0.76       91  |   +0.19 1425 |   +0.57  918 |   +9.68  767 |  Marshall
1073  Chance Westry             =  +0.76      152  |   +0.29 1309 |   +0.47 1034 |  +12.34  578 |  Xavier
1074  Peyton Marshall           =  +0.75       90  |   +0.68  901 |   +0.07 1523 |  +10.57  713 |  Charlotte
1075  Chris Riddle              =  +0.75       91  |   +0.88  733 |   -0.13 1787 |   +1.19 1472 |  Toledo
1076  Ruben Dominguez           =  +0.75      144  |   -1.45 2967 |   +2.20   55 |  +15.04  413 |  Xavier
1077  Bryce Heard               =  +0.75      194  |   +0.01 1621 |   +0.74  739 |   +9.70  764 |  Wichita St.
1078  Dante Censori-Hercules    =  +0.74      135  |   -0.10 1756 |   +0.85  644 |   +0.35 1555 |  Portland
1079  Cade Phillips             =  +0.74       89  |   -0.41 2116 |   +1.15  410 |  +22.84  134 |  Texas A&M
1080  Justin Román              =  +0.74      166  |   +0.19 1428 |   +0.55  938 |   +4.98 1100 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Elton James               =  +0.74      126  |   +1.02  613 |   -0.28 1978 |   +2.11 1373 |  Ga. Southern
1082  Semaj Stampley            =  +0.74      133  |   +1.68  272 |   -0.94 2653 |   +5.52 1057 |  South Dakota St.
1083  Moussa Konare             =  +0.74      118  |   -0.30 1984 |   +1.05  473 |   +2.73 1303 |  Western Ky.
1084  Kevin Paul Jr.            =  +0.74      113  |   +0.58  992 |   +0.16 1422 |   +6.33  996 |  Alabama A&M
1085  Jack Janicki              =  +0.74      104  |   +0.45 1131 |   +0.29 1260 |  +13.53  499 |  Wisconsin
1086  Josiah Sanders            =  +0.74      223  |   -0.16 1820 |   +0.89  602 |   +4.72 1130 |  Colorado
1087  Jayden Tyler              =  +0.74      102  |   +0.19 1430 |   +0.55  944 |   +0.00 1581 |  Youngstown St.
1088  Emmanuel Innocenti        =  +0.73      100  |   +0.59  979 |   +0.14 1450 |  +10.27  734 |  Arizona St.
1089  Vice Zanki                =  +0.73       91  |   +0.54 1037 |   +0.19 1372 |   +2.13 1370 |  La Salle
1090  LJ Hackman                =  +0.73      171  |   +1.01  624 |   -0.28 1975 |   +1.40 1444 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Abdramane Siby            =  +0.73      113  |   +0.56 1022 |   +0.17 1404 |  +11.37  655 |  Syracuse
1092  Tahlan Pettway            =  +0.73      264  |   +2.15  120 |   -1.42 2970 |   +6.54  983 |  UNCW
1093  Kalu Anya                 =  +0.73      115  |   +0.46 1123 |   +0.27 1281 |  +14.18  455 |  Virginia
1094  Damarien Yates            =  +0.73       76  |   +0.01 1620 |   +0.72  757 |   -1.59 1721 |  North Ala.
1095  Cameron Lomax             =  +0.73       82  |   +1.32  429 |   -0.59 2331 |  +14.41  445 |  SMU
1096  Parker Robinson           =  +0.72      100  |   +0.33 1273 |   +0.39 1139 |  +18.80  254 |  Oklahoma St.
1097  Jayden Pretty             =  +0.72       93  |   +0.04 1586 |   +0.68  808 |   +0.43 1544 |  South Carolina St.
1098  Adam Harakow              =  +0.72      144  |   -0.06 1706 |   +0.78  709 |   +9.68  766 |  Western Mich.
1099  Rashaud Marshall          =  +0.71      139  |   +0.02 1608 |   +0.70  784 |   -1.74 1738 |  Austin Peay
1100  Chaz Watson               =  +0.71      177  |   +0.45 1130 |   +0.26 1294 |   +4.87 1115 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Lenny Anigbata            =  +0.71      229  |   +0.68  900 |   +0.03 1587 |   +3.11 1265 |  Chattanooga
1102  Conrad Martinez           =  +0.71      124  |   +0.30 1295 |   +0.40 1120 |  +11.69  635 |  High Point
1103  Sam Walters               =  +0.71      164  |   +0.69  892 |   +0.02 1605 |   -1.33 1697 |  Troy
1104  Bruno Alocen              =  +0.71      122  |   -0.00 1632 |   +0.71  771 |   +4.15 1177 |  Valparaiso
1105  Kyle Evans                =  +0.71      143  |   -0.23 1906 |   +0.93  570 |  +13.29  518 |  NC State
1106  Amadou Doumbia            =  +0.70      169  |   -0.09 1745 |   +0.80  691 |   +5.30 1072 |  Arkansas St.
1107  Elijah Moore              =  +0.70      133  |   +0.70  884 |   +0.00 1635 |   -0.06 1591 |  McNeese
1108  Kylan Howze               =  +0.70      168  |   +0.00 1627 |   +0.70  782 |   +7.70  913 |  Old Dominion
1109  Ethan Croley              =  +0.70      229  |   +1.50  348 |   -0.80 2530 |   -0.60 1641 |  Jacksonville St.
1110  Alexander Leeth           =  +0.70      117  |   -0.26 1937 |   +0.95  559 |   +1.40 1445 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Bradley Floyd             =  +0.69      105  |   -0.93 2635 |   +1.62  203 |   -2.50 1811 |  Austin Peay
1112  Terrell Wright            =  +0.69       95  |   +0.38 1206 |   +0.31 1232 |   -0.53 1633 |  UTRGV
1113  Ian Inman                 =  +0.69      182  |   +0.59  983 |   +0.10 1490 |   +5.57 1052 |  Colorado
1114  Khaman Maker              =  +0.69      144  |   -0.19 1863 |   +0.88  613 |   +7.21  938 |  Marshall
1115  Harris Reynolds           =  +0.69       66  |   +0.06 1562 |   +0.63  850 |   +7.93  898 |  Clemson
1116  Riley Jacobs              =  +0.68      231  |   +0.72  869 |   -0.03 1674 |   -7.08 2186 |  UMBC
1117  Tamiel Green              =  +0.68      109  |   +0.88  740 |   -0.19 1868 |   -4.04 1943 |  Northern Ariz.
1118  Victor Okojie             =  +0.68      284  |   +0.65  933 |   +0.03 1580 |   +2.10 1374 |  UMass Lowell
1119  CJ Jones                  =  +0.68      232  |   -0.16 1817 |   +0.83  655 |   +4.52 1147 |  Pacific
1120  Spencer Ahrens            =  +0.68      262  |   +1.99  158 |   -1.32 2921 |   +9.36  789 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Lance Waddles             =  +0.67      262  |   +1.28  452 |   -0.61 2347 |   -1.43 1706 |  Campbell
1122  Ethan Sabec               =  +0.67       78  |   -0.06 1696 |   +0.73  749 |   +6.13 1018 |  Princeton
1123  Aidan Rice                =  +0.67      112  |   +0.24 1364 |   +0.43 1083 |   +1.76 1408 |  UC Riverside
1124  Dean Shepherd             =  +0.67      102  |   +0.15 1474 |   +0.52  966 |   +3.13 1264 |  Delaware St.
1125  Jalyn Collingwood         =  +0.67       90  |   +0.30 1302 |   +0.37 1175 |   +8.99  827 |  Mississippi St.
1126  Chandler Watts            =  +0.67      119  |   +0.37 1215 |   +0.29 1251 |   -0.34 1615 |  Southern Miss.
1127  Matthieu Biembongo        =  +0.67      102  |   -1.28 2874 |   +1.94  109 |   +0.21 1564 |  Western Ill.
1128  Josh Ahayere              =  +0.67      183  |   +0.90  720 |   -0.23 1919 |   +0.85 1505 |  Colgate
1129  AJ Levine                 =  +0.66       78  |   -0.15 1809 |   +0.81  673 |   +4.08 1182 |  Penn
1130  Brayden Boe               =  +0.66       87  |   +0.47 1106 |   +0.19 1381 |  +20.82  186 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Omaha Biliew              =  +0.66       65  |   +0.78  819 |   -0.12 1775 |  +17.96  289 |  Grand Canyon
1132  Vincent Neugebauer        =  +0.66      171  |   -0.28 1964 |   +0.94  566 |   +1.40 1446 |  Belmont
1133  Ethan Lin                 =  +0.66      181  |   +1.24  481 |   -0.58 2316 |   +3.29 1249 |  Penn
1134  Nolan Groves              =  +0.66      141  |   -1.49 2989 |   +2.15   62 |  +12.15  595 |  Minnesota
1135  Antoine Hurns             =  +0.65       78  |   -0.54 2247 |   +1.19  382 |  +11.24  664 |  N.C. A&T
1136  Jaen Chatman              =  +0.65       70  |   +0.99  635 |   -0.34 2065 |  +17.12  325 |  Rhode Island
1137  Will Shaver               =  +0.65      154  |   +0.16 1463 |   +0.50  996 |   +2.65 1316 |  Samford
1138  Antione West              =  +0.65      225  |   +0.71  874 |   -0.06 1702 |   +6.77  964 |  Purdue
1139  Jemai Lake                =  +0.65      120  |   +0.73  853 |   -0.08 1736 |  +17.04  329 |  Oregon St.
1140  Aden Holloway             =  +0.65      209  |   +0.57 1007 |   +0.08 1514 |   +3.59 1221 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Jaylen Benard             =  +0.65      255  |   +0.44 1153 |   +0.21 1338 |   +0.46 1541 |  Longwood
1142  Abdullah Ahmed            =  +0.65      133  |   -1.16 2805 |   +1.80  150 |   +4.92 1109 |  Massachusetts
1143  Angelo Ciaravino          =  +0.64      258  |   +0.16 1460 |   +0.49 1011 |   +3.25 1252 |  Northwestern
1144  Isaiah Barganier          =  +0.64       78  |   -0.01 1649 |   +0.66  816 |   -7.14 2196 |  Alabama St.
1145  Aidan Cammann             =  +0.64      147  |   +0.56 1015 |   +0.08 1515 |   +9.41  785 |  Stanford
1146  Jaden Toombs              =  +0.64      226  |   +1.07  581 |   -0.44 2172 |  +11.06  676 |  SMU
1147  Erwann Bussing            =  +0.63      111  |   +0.05 1573 |   +0.58  899 |   +0.69 1513 |  UAlbany
1148  Hamad Mousa               =  +0.63      162  |   +1.64  284 |   -1.01 2717 |   -6.45 2135 |  Cal Poly
1149  Will McClendon            =  +0.63      164  |   +0.59  980 |   +0.04 1571 |   +2.86 1296 |  Pepperdine
1150  Amarri Monroe             =  +0.63      165  |   +0.96  664 |   -0.34 2055 |   +7.54  921 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  AJ Clark                  =  +0.63       80  |   +0.23 1376 |   +0.39 1138 |   +3.60 1220 |  VMI
1152  Ryan Lafferty             =  +0.62       90  |   +0.57 1004 |   +0.05 1555 |   -0.93 1671 |  Idaho
1153  Tristan Hankins           =  +0.62      223  |   +0.68  902 |   -0.06 1703 |   +4.34 1162 |  UT Arlington
1154  Sader Servilus            =  +0.62       64  |   +0.32 1279 |   +0.30 1248 |   +6.74  965 |  Valparaiso
1155  Cam'Ron Fletcher          =  +0.62      164  |   -0.37 2067 |   +0.99  517 |  +12.91  538 |  High Point
1156  Issac Williamson          =  +0.62      154  |   -0.77 2488 |   +1.38  284 |   +2.33 1347 |  UNLV
1157  Chike Ndefo               =  +0.61      113  |   -1.92 3118 |   +2.54   29 |   +8.41  867 |  Towson
1158  Ryan Blount               =  +0.61      167  |   +0.33 1267 |   +0.28 1268 |   +1.90 1392 |  Tulane
1159  Jasai Miles               =  +0.61      226  |   +0.37 1220 |   +0.24 1313 |   +5.09 1087 |  LMU (CA)
1160  Ethan Kizer               =  +0.61       94  |   +0.27 1329 |   +0.34 1203 |   +4.23 1173 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Joe Hurlburt              =  +0.61      160  |   +0.84  761 |   -0.24 1921 |   +0.67 1514 |  The Citadel
1162  ROBBIE.AVILA              =  +0.61       70  |   +0.99  642 |   -0.38 2109 |   +2.90 1291 |  TCU
1163  Cayden Vasko              =  +0.61       68  |   +0.34 1266 |   +0.27 1276 |  +12.64  558 |  UCF
1164  Conrad Luczynski          =  +0.61      131  |   +0.36 1240 |   +0.25 1306 |   -2.27 1789 |  Central Mich.
1165  Siebe Ledegen             =  +0.61      194  |   +1.29  447 |   -0.69 2415 |   +4.35 1160 |  Ohio
1166  Johnny Kinziger           =  +0.60      248  |   +1.09  568 |   -0.49 2228 |   +0.99 1489 |  Illinois St.
1167  Julien Gomez              =  +0.60      113  |   +0.32 1281 |   +0.29 1261 |   +9.21  802 |  Western Mich.
1168  Kachi Nzeh                =  +0.60      190  |   +0.12 1495 |   +0.48 1017 |   +0.63 1518 |  Delaware
1169  Evan Stinson              =  +0.60      164  |   -0.57 2271 |   +1.17  398 |   +4.40 1154 |  Stanford
1170  Yoav Berman               =  +0.60      209  |   +0.65  934 |   -0.05 1693 |   +5.64 1051 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Armon Almuttar            =  +0.60       76  |   +0.05 1577 |   +0.55  945 |   -2.62 1827 |  Northwestern St.
1172  Christian King            =  +0.60      146  |   +0.79  813 |   -0.19 1873 |   +2.03 1380 |  Montana St.
1173  Jamarion Davis-Fleming    =  +0.59      103  |   -0.83 2557 |   +1.42  267 |   +5.79 1037 |  Alabama
1174  Kiyan Anthony             =  +0.59      178  |   +0.21 1397 |   +0.38 1156 |   +6.70  967 |  Syracuse
1175  Tama Isaac                =  +0.59      159  |   -0.41 2110 |   +1.00  507 |   -0.25 1607 |  UC Irvine
1176  Frederik Erichsen         =  +0.59      221  |   -0.57 2274 |   +1.16  404 |   -0.90 1669 |  Radford
1177  Landon Vanderwarker       =  +0.59       92  |   -0.28 1960 |   +0.87  624 |   +1.67 1416 |  Kent St.
1178  Dominykas Pleta           =  +0.59      152  |   -0.22 1895 |   +0.81  672 |  +11.60  645 |  Iowa St.
1179  Bryce Ruglass Dortch      =  +0.59      105  |   -0.02 1661 |   +0.62  866 |  +11.22  666 |  Notre Dame
1180  Jaylen Washington         =  +0.59      174  |   +0.03 1599 |   +0.56  925 |   +8.69  847 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Felipe Quinones           =  +0.59      255  |   +1.64  283 |   -1.06 2760 |   +4.57 1142 |  Fla. Atlantic
1182  Brad Longcor III          =  +0.58      220  |   +0.58  995 |   +0.00 1628 |   +6.40  991 |  Santa Clara
1183  Paulius Narvilas          =  +0.58      221  |   +0.62  958 |   -0.04 1682 |   +2.58 1323 |  VMI
1184  Jabri Fitzpatrick         =  +0.58      176  |   +0.80  804 |   -0.22 1901 |   +4.14 1179 |  Eastern Mich.
1185  Diego Garavaglia          =  +0.58       80  |   +0.72  867 |   -0.14 1791 |  +14.03  467 |  Rutgers
1186  Maxim Logue               =  +0.58       87  |   -0.27 1953 |   +0.85  646 |   +5.02 1095 |  Memphis
1187  Thomas Bassong            =  +0.58      185  |   +0.18 1438 |   +0.40 1128 |   +6.99  953 |  Mississippi St.
1188  Dallas Thomas             =  +0.58      185  |   +0.48 1102 |   +0.10 1492 |   +2.65 1314 |  Clemson
1189  Je'Shawn Stevenson        =  +0.58      235  |   +0.89  727 |   -0.32 2024 |   +0.90 1499 |  North Texas
1190  Jah Hatchett              =  +0.58      171  |   +0.45 1143 |   +0.13 1459 |   +4.95 1104 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Dylan Benner              =  +0.57      146  |   -0.38 2088 |   +0.96  551 |   -0.27 1610 |  Army West Point
1192  DaKari Spear              =  +0.57      104  |   -1.48 2983 |   +2.05   79 |  +18.67  257 |  Texas Tech
1193  Jacob Patrick             =  +0.57       72  |   +0.92  696 |   -0.35 2076 |  +11.78  628 |  SMU
1194  Ethan Taylor              =  +0.57       95  |   -0.05 1690 |   +0.62  862 |  +12.96  533 |  Michigan St.
1195  Reese Miller              =  +0.57      212  |   -0.35 2033 |   +0.92  584 |   +7.37  928 |  UTEP
1196  Kaden Johnson             =  +0.56      143  |   -0.09 1739 |   +0.65  825 |   +3.37 1239 |  Eastern Mich.
1197  Mookie Cook               =  +0.56      139  |   +0.50 1087 |   +0.06 1539 |   +5.70 1043 |  San Jose St.
1198  Shey Eberwein             =  +0.56      133  |   +0.65  932 |   -0.09 1751 |   +1.93 1391 |  UTSA
1199  JaQualon "JQ" Roberts     =  +0.55      107  |   -0.38 2074 |   +0.93  573 |  +10.76  699 |  Davidson
1200  Elias Obenyah             =  +0.55      113  |   +0.08 1541 |   +0.47 1029 |   +4.60 1137 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Jed Miller                =  +0.55      183  |   +0.73  854 |   -0.18 1849 |   +1.07 1482 |  Montana St.
1202  Kam Craft                 =  +0.55      264  |   +1.16  520 |   -0.61 2352 |   +8.76  841 |  Georgia Tech
1203  Jackson Rasmussen         =  +0.55       76  |   +0.23 1375 |   +0.31 1229 |  +18.41  267 |  Oregon St.
1204  Jahki Gupton              =  +0.55       84  |   +2.05  145 |   -1.50 3007 |   -8.01 2274 |  Norfolk St.
1205  Cameron Jackson           =  +0.55      133  |   +1.51  340 |   -0.96 2676 |   +1.47 1439 |  Radford
1206  Myles Rigsby              =  +0.55      203  |   -0.82 2553 |   +1.37  289 |   +5.52 1056 |  Tulsa
1207  Massamba Diop             =  +0.55      155  |   +0.63  950 |   -0.09 1742 |   +9.24  799 |  Gonzaga
1208  Malik Shackleford         =  +0.55       75  |   +0.41 1181 |   +0.14 1452 |   -9.15 2377 |  Coppin St.
1209  Sam Orme                  =  +0.54      132  |   -0.04 1675 |   +0.58  896 |  +13.66  492 |  Nebraska
1210  Rylie Marshall            =  +0.54       83  |   -0.10 1755 |   +0.65  828 |   -1.94 1755 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Braylon Wenger            =  +0.54      228  |   -0.05 1688 |   +0.59  890 |   +4.89 1112 |  Louisiana Tech
1212  Elmarko Jackson           =  +0.54      280  |   +1.45  364 |   -0.91 2629 |   +8.61  853 |  Georgetown
1213  TJ Power                  =  +0.54      296  |   +0.13 1479 |   +0.40 1118 |   +0.93 1494 |  Penn
1214  Aaron Goldstein           =  +0.54      124  |   +1.00  632 |   -0.46 2201 |   +2.47 1337 |  South Alabama
1215  Dominic Pangonis          =  +0.54      111  |   +0.72  862 |   -0.19 1856 |  +11.53  648 |  Wright St.
1216  Hudson Mayes              =  +0.53      179  |   +1.42  375 |   -0.89 2605 |   +9.31  793 |  New Mexico
1217  Terry McMorris            =  +0.53      147  |   +0.29 1311 |   +0.24 1312 |   +8.35  872 |  San Diego
1218  Dylan James               =  +0.53      188  |   -0.71 2427 |   +1.24  354 |  +16.83  340 |  George Washington
1219  Julian Adigun             =  +0.53       68  |   +0.06 1561 |   +0.47 1035 |   -0.63 1644 |  Harvard
1220  Robert Vaihola            =  +0.53      216  |   +0.47 1114 |   +0.06 1534 |   +7.21  936 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Eric Michaels             =  +0.53      181  |   -0.04 1677 |   +0.57  920 |   +1.54 1430 |  American
1222  Michael Parrotta          =  +0.53       90  |   -0.12 1774 |   +0.65  827 |   +1.78 1405 |  Quinnipiac
1223  Eric Acker                =  +0.52      274  |   +0.17 1448 |   +0.35 1194 |   -5.39 2051 |  Northern Ky.
1224  Malachi Moreno            =  +0.52      196  |   +1.87  196 |   -1.35 2932 |   +2.01 1386 |  Kentucky
1225  Dillon Tingler            =  +0.52      139  |   +0.22 1390 |   +0.30 1247 |   +0.87 1503 |  Drexel
1226  Harrison Beauchamp        =  +0.52      100  |   +1.07  582 |   -0.55 2297 |   -5.52 2064 |  Central Ark.
1227  Sean Cusano               =  +0.52      113  |   +1.11  551 |   -0.60 2337 |   +4.58 1139 |  Chattanooga
1228  Zoom Diallo               =  +0.51      200  |   +0.15 1472 |   +0.36 1179 |   +2.84 1297 |  Kentucky
1229  Riley Kugel               =  +0.51      206  |   +1.16  519 |   -0.65 2384 |   +6.13 1019 |  UCF
1230  Brendan Coyle             =  +0.51      249  |   +0.83  780 |   -0.32 2026 |   +1.30 1457 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jackson Sheffield         =  +0.51       64  |   -0.44 2154 |   +0.95  563 |  +21.91  154 |  Vanderbilt
1232  Anthony Nimani            =  +0.51      165  |   +0.00 1628 |   +0.50  986 |   +3.02 1278 |  Cornell
1233  Lucas Toukam              =  +0.50      186  |   +0.07 1553 |   +0.43 1085 |   -7.98 2271 |  Northern Ariz.
1234  Joson Sanon               =  +0.50      148  |   +0.75  841 |   -0.25 1939 |  +11.76  630 |  West Virginia
1235  Nigel James Jr.           =  +0.50      220  |   -1.45 2971 |   +1.95  108 |   +9.84  758 |  Marquette
1236  Rory Hawke                =  +0.49       92  |   +1.08  579 |   -0.58 2323 |  +13.38  511 |  Saint Mary's (CA)
1237  Mason Ritter              =  +0.49      207  |   +0.69  895 |   -0.19 1874 |   +6.23 1009 |  Columbia
1238  Hudson Franz              =  +0.49      255  |   +0.13 1483 |   +0.36 1181 |   -1.57 1718 |  Maine
1239  Dwayne Pierce             =  +0.49      203  |   +0.55 1031 |   -0.06 1704 |   -3.54 1907 |  Grambling
1240  Billy White III           =  +0.49      179  |   +1.38  394 |   -0.89 2611 |   +7.60  919 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Marqus Marion             =  +0.48      160  |   -0.21 1887 |   +0.70  780 |   -0.02 1586 |  ETSU
1242  Blake Forrest             =  +0.48      153  |   +0.09 1526 |   +0.40 1136 |   -0.15 1601 |  Colgate
1243  Benicio Leons             =  +0.48      121  |   +0.44 1147 |   +0.04 1566 |   -8.20 2294 |  Stonehill
1244  Tyler Behrend             =  +0.48      134  |   +0.35 1246 |   +0.13 1464 |  +10.66  704 |  Grand Canyon
1245  Jayden Williams           =  +0.48       65  |   -0.21 1880 |   +0.68  802 |  -10.46 2470 |  Jackson St.
1246  Tristan Burth             =  +0.47      154  |   -0.36 2040 |   +0.83  660 |   -1.61 1725 |  New Haven
1247  Rashaad Davis             =  +0.47      179  |   +0.68  899 |   -0.21 1893 |   -9.47 2405 |  Southern Utah
1248  Wyatt DeGraaf             =  +0.47       90  |   -0.01 1637 |   +0.47 1027 |   +2.67 1309 |  Brown
1249  Blake Buchanan            =  +0.47      151  |   -1.04 2733 |   +1.51  235 |  +12.11  599 |  Iowa St.
1250  Oliver Junker             =  +0.47       67  |   +0.09 1529 |   +0.38 1161 |   -0.53 1636 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Elijah Duval              =  +0.46      158  |   +0.49 1093 |   -0.03 1670 |   +3.95 1196 |  UAB
1252  Jeremy Elyzee             =  +0.46      236  |   +1.63  290 |   -1.17 2834 |   +3.29 1247 |  UAB
1253  Tristan Gross             =  +0.46      226  |   -0.50 2210 |   +0.96  549 |   -1.42 1704 |  Radford
1254  Baye Fall                 =  +0.46       75  |   -0.09 1734 |   +0.54  950 |   +4.86 1117 |  Fresno St.
1255  Jason Fontenet II         =  +0.46      207  |   +0.25 1356 |   +0.21 1356 |  +12.92  535 |  Rhode Island
1256  Cade Kelderman            =  +0.46      259  |   +0.38 1207 |   +0.08 1521 |   -0.10 1595 |  South Dakota
1257  Akir Souare               =  +0.45      114  |   -0.09 1732 |   +0.54  953 |  +13.44  507 |  Pittsburgh
1258  Cooper Noard              =  +0.45      218  |   +1.22  490 |   -0.77 2503 |   +1.03 1485 |  Samford
1259  Jean Lafleur              =  +0.45       91  |   -0.06 1700 |   +0.51  979 |  -13.24 2635 |  ULM
1260  Brian Harris              =  +0.45       88  |   -0.02 1654 |   +0.46 1038 |   -0.92 1670 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Al Amadou                 =  +0.45       79  |   +1.08  576 |   -0.63 2369 |   -8.13 2285 |  Milwaukee
1262  Bryson Lucas              =  +0.45      215  |   +1.94  175 |   -1.49 3002 |   -2.25 1787 |  FGCU
1263  Derrion Reid              =  +0.44      223  |   +0.14 1476 |   +0.30 1241 |   +7.07  951 |  Oklahoma
1264  James Graham              =  +0.44      207  |   -0.13 1785 |   +0.58  907 |   +2.50 1332 |  Alabama A&M
1265  Connor Dubsky             =  +0.44      198  |   +1.44  368 |   -1.00 2710 |   -3.09 1868 |  UNC Asheville
1266  Malachi Richmond          =  +0.44      112  |   +0.24 1368 |   +0.20 1359 |   -9.17 2381 |  Eastern Wash.
1267  Curtis Williams Jr.       =  +0.44      201  |   -0.15 1805 |   +0.59  893 |  +10.19  738 |  High Point
1268  Benny Gealer              =  +0.44      211  |   +0.27 1338 |   +0.17 1402 |   +5.07 1089 |  UIC
1269  Darius Adams              =  +0.44      173  |   -0.04 1679 |   +0.48 1019 |  +12.38  573 |  NC State
1270  Luke Laczkowski           =  +0.44       74  |   +0.08 1535 |   +0.36 1186 |   +7.09  946 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Kaseem Watson             =  +0.44      255  |   -0.48 2185 |   +0.92  586 |   +3.30 1246 |  East Carolina
1272  Francis Chukwudebelu      =  +0.44       76  |   -0.12 1773 |   +0.56  930 |   +6.32  998 |  Santa Clara
1273  Jalin Holland             =  +0.44      186  |   -0.33 2010 |   +0.77  721 |   +4.33 1164 |  Colorado
1274  Chuck Love III            =  +0.44      148  |   -0.31 1987 |   +0.75  736 |   -4.06 1944 |  Austin Peay
1275  Precious Idiaru           =  +0.44      174  |   +0.55 1027 |   -0.11 1774 |   +0.57 1525 |  IU Indy
1276  Eren Banks                =  +0.43      178  |   +0.34 1259 |   +0.09 1503 |   +0.00 1582 |  App State
1277  Luke Jack                 =  +0.43      125  |   -0.63 2342 |   +1.06  459 |   -5.73 2080 |  Lipscomb
1278  Jabez Jenkins             =  +0.43      151  |   -0.14 1800 |   +0.57  916 |   +1.34 1451 |  Belmont
1279  Thomas Allard             =  +0.42      241  |   +0.92  697 |   -0.50 2239 |  +10.78  694 |  Penn St.
1280  Daniel Jacobsen           =  +0.42      234  |   +0.65  937 |   -0.22 1911 |   +6.61  978 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Christian Reeves          =  +0.42       87  |   +1.11  552 |   -0.70 2423 |  +13.54  497 |  Kansas
1282  HARRY.BEAUCHAMP           =  +0.42       74  |   -0.04 1682 |   +0.46 1046 |   -3.72 1922 |  Central Ark.
1283  Isaiah Henry              =  +0.41      236  |   +0.88  739 |   -0.46 2203 |   -5.63 2074 |  Queens (NC)
1284  Boden Kapke               =  +0.41      146  |   +0.57 1006 |   -0.16 1821 |  +13.03  528 |  Nebraska
1285  Jordan Pyke               =  +0.41      219  |   +0.83  773 |   -0.42 2156 |   +6.29 1003 |  Arkansas St.
1286  TJ Nadeau                 =  +0.41      245  |   +0.34 1261 |   +0.07 1528 |   +0.51 1534 |  Tulane
1287  Tom Stoiber               =  +0.41       65  |   -0.86 2585 |   +1.26  344 |  +10.19  739 |  Davidson
1288  Melakih Cunningham        =  +0.40      114  |   +0.63  943 |   -0.23 1917 |   +2.99 1280 |  Missouri St.
1289  Louie Semona              =  +0.40       85  |   +0.88  735 |   -0.48 2226 |   +3.25 1251 |  Illinois St.
1290  Isaiah Williams           =  +0.40      111  |   -0.16 1824 |   +0.56  926 |   +7.11  944 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Eli Pippins               =  +0.40      174  |   +0.20 1414 |   +0.19 1370 |  -18.00 2856 |  Mississippi Val.
1292  Ayden Johnson             =  +0.39      198  |   +0.11 1501 |   +0.28 1265 |   -1.71 1735 |  Merrimack
1293  Isaiah Sutherland         =  +0.39      141  |   +0.47 1118 |   -0.07 1723 |   -4.66 1977 |  Green Bay
1294  Jarne Elouna Eyenga       =  +0.39      118  |   +1.10  562 |   -0.71 2447 |   -0.19 1604 |  Rice
1295  KC Ibekwe                 =  +0.39      122  |   -0.57 2275 |   +0.96  547 |   -4.92 1997 |  Portland St.
1296  Adrian Shackleton         =  +0.39      160  |   +0.05 1574 |   +0.34 1205 |   +0.31 1557 |  Tarleton St.
1297  Augustus Gerhart          =  +0.39      171  |   -0.06 1704 |   +0.45 1055 |   +2.83 1298 |  Penn
1298  Jordan Clayton            =  +0.39      223  |   +0.20 1408 |   +0.18 1389 |   +2.88 1293 |  Massachusetts
1299  Jaden Johnson             =  +0.39      192  |   +1.89  191 |   -1.51 3009 |   -0.16 1602 |  La Salle
1300  Amaree Abram              =  +0.38      214  |   -0.64 2361 |   +1.03  485 |   -1.11 1680 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Krisnan-Cole Ioane        =  +0.38       83  |   -0.20 1866 |   +0.58  905 |   -8.23 2296 |  UIW
1302  Federico Grani            =  +0.38       89  |   -0.01 1646 |   +0.39 1144 |  +12.36  576 |  New Mexico
1303  Isaiah Mbeng              =  +0.38      166  |   +0.36 1230 |   +0.01 1608 |   -2.30 1791 |  Elon
1304  Jeff Nwankwo              =  +0.38      196  |   -0.00 1633 |   +0.38 1165 |   -3.27 1881 |  Youngstown St.
1305  Lazar Milosevic           =  +0.38      147  |   +0.92  698 |   -0.55 2290 |   +0.00 1583 |  Longwood
1306  Brandon Garrison          =  +0.38      173  |   +1.30  444 |   -0.92 2639 |   +6.36  994 |  Alabama
1307  Jaden Daughtry            =  +0.37      152  |   +0.43 1154 |   -0.06 1706 |   +4.70 1131 |  Stony Brook
1308  Marcus McDonald           =  +0.37      131  |   +0.22 1382 |   +0.15 1435 |   -9.23 2387 |  LSU New Orleans
1309  Josiah Sanders            =  +0.37       64  |   +0.41 1170 |   -0.04 1685 |   -5.99 2097 |  Montana
1310  Isaiah Malone             =  +0.37      160  |   +0.77  821 |   -0.40 2141 |   +3.10 1268 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Alonzo Clawson-Smith      =  +0.37      171  |   +0.56 1020 |   -0.19 1862 |   -6.64 2153 |  Southeast Mo. St.
1312  Cal Liston                =  +0.37      101  |   +0.24 1371 |   +0.13 1457 |   +2.53 1328 |  VMI
1313  Jaylen Smith              =  +0.37      234  |   +0.51 1064 |   -0.15 1804 |   +1.49 1438 |  Kansas City
1314  Colin Hardrick            =  +0.36      143  |   +0.51 1073 |   -0.14 1802 |   +1.36 1449 |  NIU
1315  Camden Cerese             =  +0.36       73  |   -0.22 1897 |   +0.58  897 |   -0.56 1638 |  Southern Miss.
1316  Kyrone Alexander          =  +0.36      284  |   -0.58 2278 |   +0.94  567 |   +1.29 1459 |  Boston U.
1317  Keelan Steele             =  +0.36       76  |   +0.51 1074 |   -0.15 1805 |   +0.53 1531 |  Mercer
1318  Justus McNair             =  +0.36      186  |   +0.26 1342 |   +0.09 1498 |   +2.23 1358 |  Valparaiso
1319  Foday Sheriff             =  +0.36      142  |   +1.72  253 |   -1.36 2942 |   -6.48 2137 |  Chicago St.
1320  Maki Johnson              =  +0.35      141  |   +1.02  618 |   -0.66 2392 |   +2.55 1327 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Anton Strelnikov          =  +0.35      135  |   +0.21 1406 |   +0.15 1438 |   +1.77 1406 |  Dartmouth
1322  Jack Graham               =  +0.35      205  |   -0.04 1673 |   +0.39 1143 |   -0.77 1658 |  Marist
1323  Kany Musungay Tchanda     =  +0.35      125  |   +0.91  705 |   -0.56 2303 |   -3.06 1865 |  Longwood
1324  Josh Pickett              =  +0.35      173  |   -0.70 2418 |   +1.06  466 |   -4.84 1992 |  LIU
1325  Kelvin Odih               =  +0.35      148  |   -0.36 2053 |   +0.71  768 |   +4.04 1185 |  Fordham
1326  Boden Williams            =  +0.35      213  |   +0.47 1109 |   -0.12 1782 |   -3.24 1877 |  Oral Roberts
1327  Caden Pierce              =  +0.35      187  |   -0.12 1769 |   +0.47 1036 |   +5.31 1071 |  Purdue
1328  Gasper Kocevar            =  +0.35       77  |   -0.06 1701 |   +0.41 1112 |   +5.22 1077 |  Howard
1329  Trap Johnson              =  +0.35      245  |   -0.16 1822 |   +0.51  978 |   +1.43 1442 |  VMI
1330  Preston Turner            =  +0.35      131  |   -1.48 2982 |   +1.83  144 |   +1.71 1412 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Tyler Mason               =  +0.35      142  |   -0.27 1954 |   +0.62  861 |   -6.50 2139 |  N.C. Central
1332  JRob Croy                 =  +0.35      150  |   +1.23  486 |   -0.88 2594 |  +14.21  452 |  Arizona St.
1333  Oskar Stumer              =  +0.35      172  |   -0.34 2018 |   +0.69  798 |   -5.58 2070 |  Denver
1334  Malachi Johnson           =  +0.35      166  |   -0.38 2076 |   +0.72  752 |   -8.65 2331 |  Idaho St.
1335  Jordan Marsh              =  +0.35      127  |   +0.11 1506 |   +0.23 1319 |   +2.44 1339 |  Temple
1336  Dontrez Williams          =  +0.34      186  |   +0.39 1192 |   -0.05 1695 |   +2.95 1284 |  UNLV
1337  Dennis Parker, Jr.        =  +0.34      123  |   +0.91  710 |   -0.57 2308 |   +7.89  903 |  Kansas
1338  DJ Sandi                  =  +0.34       83  |   -0.80 2535 |   +1.15  415 |   +1.39 1447 |  American
1339  Erich Harding             =  +0.34      150  |   -1.11 2768 |   +1.45  256 |   +2.73 1305 |  Marshall
1340  Jermaine Washington       =  +0.34      193  |   +0.28 1318 |   +0.06 1540 |   -2.94 1851 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Rob Dockery               =  +0.34      162  |   -0.36 2047 |   +0.70  785 |   +3.95 1195 |  La Salle
1342  Dean Hogans               =  +0.33      103  |   +0.27 1330 |   +0.06 1536 |   +1.16 1474 |  American
1343  Madden Collins            =  +0.33      270  |   +1.40  384 |   -1.06 2768 |   +0.44 1543 |  American
1344  Noah Feddersen            =  +0.33      218  |   -0.66 2376 |   +1.00  509 |   +3.30 1245 |  Colorado
1345  Dusan Makitan             =  +0.33      234  |   +1.23  487 |   -0.90 2617 |   +3.35 1241 |  Ohio
1346  Petar Majstorovic         =  +0.33      202  |   +0.72  864 |   -0.39 2124 |   +0.88 1502 |  Pepperdine
1347  Tony Williams             =  +0.33      172  |   -0.03 1662 |   +0.35 1187 |   +4.41 1152 |  Fairfield
1348  Chris Mubiru              =  +0.33      159  |   +0.65  928 |   -0.33 2043 |   +7.47  924 |  Houston Christian
1349  Turk Brown                =  +0.33      161  |   +1.33  425 |   -1.00 2712 |   -2.71 1837 |  FGCU
1350  Carl Thompson III         =  +0.33      120  |   +0.48 1104 |   -0.15 1812 |   +1.52 1434 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Evan Chatman              =  +0.32      133  |   -1.37 2937 |   +1.70  179 |  +10.65  706 |  Baylor
1352  Kenyon DeMuynck           =  +0.32      153  |   +0.25 1359 |   +0.07 1522 |   -8.91 2358 |  Idaho St.
1353  Cam Scott                 =  +0.32      244  |   +1.81  216 |   -1.48 3001 |   -0.84 1663 |  Temple
1354  Howie Keene               =  +0.32      174  |   +0.07 1547 |   +0.25 1309 |   +0.13 1571 |  Montana St.
1355  Del Jones                 =  +0.32       97  |   -0.91 2622 |   +1.23  362 |   +9.03  821 |  Seton Hall
1356  Keoni Sacco               =  +0.31       69  |   +1.02  615 |   -0.70 2433 |   +7.67  916 |  Saint Joseph's
1357  B.J. Edwards              =  +0.31      221  |   +0.61  964 |   -0.29 1997 |   +5.39 1065 |  Oklahoma
1358  Olivier Rioux             =  +0.31      110  |   -0.23 1902 |   +0.54  955 |   -0.38 1619 |  UC Irvine
1359  Kyle Jorgensen            =  +0.31      195  |   +0.26 1341 |   +0.05 1561 |   +1.81 1404 |  Colorado St.
1360  Josh Irving               =  +0.31      124  |   -0.26 1945 |   +0.58  904 |  +10.35  731 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Christophe Pare           =  +0.31       82  |   -0.52 2230 |   +0.83  659 |   -8.30 2301 |  UIW
1362  Max Alexander             =  +0.31      181  |   +0.67  917 |   -0.35 2077 |   +6.61  977 |  Houston Christian
1363  Halil Barre               =  +0.31       64  |   -0.20 1864 |   +0.51  982 |   +9.22  801 |  Akron
1364  Elijah Flowers            =  +0.31       80  |   -0.23 1903 |   +0.54  958 |   -5.56 2068 |  Holy Cross
1365  Victory Onuetu            =  +0.31       88  |   -1.13 2790 |   +1.44  259 |   +9.77  761 |  Wisconsin
1366  Nehemiah Lawrence         =  +0.31      103  |   -0.75 2457 |   +1.05  469 |   -8.53 2323 |  Hampton
1367  Taye Moore                =  +0.30      138  |   -0.73 2445 |   +1.04  479 |   -0.89 1666 |  Western Ill.
1368  Tom House                 =  +0.30      241  |   +0.78  817 |   -0.48 2219 |   +5.51 1059 |  Furman
1369  Trey Miller               =  +0.30      102  |   -0.06 1699 |   +0.36 1183 |   -6.57 2145 |  Alabama St.
1370  Ronald Jessamy            =  +0.30       97  |   -0.07 1713 |   +0.37 1174 |  +16.83  341 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Luka Toews                =  +0.29      198  |   -0.31 1985 |   +0.60  878 |   +5.40 1064 |  Furman
1372  Stefanos Spartalis        =  +0.29      241  |   -0.94 2642 |   +1.23  360 |  -11.10 2504 |  Monmouth
1373  Aidan McDowell            =  +0.29      192  |   -0.09 1744 |   +0.39 1145 |   -6.03 2101 |  Sam Houston
1374  Marvin McGhee IV          =  +0.29      101  |   +1.24  482 |   -0.95 2661 |  +11.11  671 |  UC Santa Barbara
1375  Zach Kinziger             =  +0.29       98  |   +0.41 1179 |   -0.12 1780 |   +9.09  814 |  Wisconsin
1376  Ashley Sims, II           =  +0.29      194  |   +0.12 1492 |   +0.17 1411 |  -11.14 2506 |  Southeastern La.
1377  James Brown               =  +0.29      193  |   +0.46 1127 |   -0.17 1835 |   -0.12 1598 |  Howard
1378  Markus Maxwell-Grimes     =  +0.29       96  |   +0.60  977 |   -0.31 2013 |   -6.33 2124 |  Mercyhurst
1379  Kenyon Giles              =  +0.29      227  |   +0.89  730 |   -0.60 2343 |   +8.79  838 |  Wichita St.
1380  Mitchell Taylor           =  +0.28      103  |   -0.71 2428 |   +0.99  511 |   -2.30 1792 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Martay Barnes             =  +0.28      106  |   +0.41 1171 |   -0.13 1789 |  +14.22  451 |  Florida St.
1382  Cauã Pacheco              =  +0.28      201  |   -0.24 1926 |   +0.52  971 |   -2.32 1793 |  Troy
1383  KiJan Robinson            =  +0.28       73  |   +0.35 1248 |   -0.07 1726 |   +2.50 1331 |  Binghamton
1384  Sheridan Sharp            =  +0.28      201  |   -0.83 2560 |   +1.10  435 |   -7.55 2238 |  Nicholls
1385  Vernon Collins Jr.        =  +0.27       92  |   -0.35 2028 |   +0.62  855 |   -2.63 1828 |  UNC Greensboro
1386  Carlos Medlock Jr.        =  +0.27      100  |   +0.63  949 |   -0.36 2084 |  +10.52  716 |  Michigan St.
1387  Ousseynou Sambe           =  +0.27      102  |   -0.32 1993 |   +0.59  888 |   +2.13 1371 |  UT Martin
1388  Jeremiah Cherry           =  +0.27      198  |   +1.04  601 |   -0.77 2497 |   +6.57  981 |  San Diego St.
1389  Tiefing Diawara           =  +0.27       91  |   +1.13  544 |   -0.86 2569 |  +10.10  742 |  South Fla.
1390  Parker Friedrichsen       =  +0.27       95  |   -0.07 1710 |   +0.34 1204 |   +5.85 1035 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Xavier Brown              =  +0.27       67  |   -0.08 1721 |   +0.34 1201 |   +7.22  935 |  UNCW
1392  Michael Belle             =  +0.26      113  |   +0.51 1069 |   -0.25 1931 |   +3.53 1226 |  VCU
1393  Luke Gray                 =  +0.26      170  |   +0.19 1427 |   +0.07 1525 |   -2.95 1852 |  Oral Roberts
1394  Jason Clarke Jr.          =  +0.26      133  |   +0.48 1103 |   -0.22 1896 |   +1.36 1450 |  IU Indy
1395  Simeon Wilcher            =  +0.26      176  |   -0.35 2026 |   +0.60  876 |   +6.38  992 |  Seton Hall
1396  Ace Buckner               =  +0.26      283  |   +1.39  386 |   -1.13 2815 |   +1.21 1468 |  Clemson
1397  KC Ugwuakazi              =  +0.25      155  |   -0.18 1845 |   +0.43 1080 |   -9.04 2368 |  Robert Morris
1398  Mikehi Williams           =  +0.25      121  |   -0.00 1635 |   +0.26 1297 |   +2.14 1366 |  Cornell
1399  Tyler Wagner              =  +0.25       88  |   -0.32 1992 |   +0.57  915 |   +0.52 1533 |  North Dakota
1400  Karter Knox               =  +0.25      227  |   +0.44 1145 |   -0.19 1869 |   +4.35 1157 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Arturo Dean               =  +0.25      233  |   +0.58  996 |   -0.33 2045 |   +2.93 1288 |  UCF
1402  Malik Mack                =  +0.25      276  |   +0.04 1589 |   +0.21 1351 |   +4.04 1186 |  Providence
1403  Devin Williams            =  +0.25      138  |   +0.58  988 |   -0.34 2057 |   +4.08 1183 |  Seton Hall
1404  Kaden Magwood             =  +0.25       80  |   -0.47 2182 |   +0.72  758 |   +7.09  947 |  Murray St.
1405  Bruce Branch III          =  +0.24      228  |   -0.24 1928 |   +0.49 1007 |   +9.38  787 |  BYU
1406  Josh Smith                =  +0.24      174  |   +0.81  795 |   -0.57 2309 |   -6.27 2120 |  Southern Ind.
1407  Alex Atkinson             =  +0.24      129  |   -1.32 2903 |   +1.56  219 |   +5.07 1090 |  Towson
1408  Devyn Martin              =  +0.24       92  |   -0.18 1844 |   +0.42 1097 |   -1.38 1702 |  Lipscomb
1409  Dellquan Warren           =  +0.24      108  |   +0.77  824 |   -0.53 2275 |   -1.30 1694 |  McNeese
1410  JaVaughn Hannah           =  +0.24      249  |   +0.94  681 |   -0.70 2422 |   +5.11 1086 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Roi Behar                 =  +0.24      210  |   -0.18 1850 |   +0.42 1090 |   -2.86 1848 |  Bryant
1412  Matija Samar              =  +0.24      131  |   +0.77  831 |   -0.53 2276 |   +3.08 1271 |  Kansas City
1413  RJ Jones                  =  +0.24       85  |   -0.07 1711 |   +0.30 1240 |   +0.08 1573 |  Washington St.
1414  Hank Alvey                =  +0.23      220  |   +0.42 1165 |   -0.19 1857 |   -0.89 1668 |  Lehigh
1415  Bailey Nunn               =  +0.23      111  |   -0.00 1636 |   +0.24 1318 |   +2.42 1341 |  Cal St. Fullerton
1416  Alon Michaeli             =  +0.23      115  |   -0.50 2206 |   +0.73  748 |   +1.70 1414 |  Saint Louis
1417  Damarion Bonds            =  +0.23      123  |   +0.43 1157 |   -0.20 1885 |   -8.50 2320 |  Alabama St.
1418  Trevian Carson            =  +0.23       86  |   -0.82 2552 |   +1.05  471 |  +10.91  687 |  Cincinnati
1419  Tajuan Simpkins           =  +0.23      180  |   +1.15  529 |   -0.92 2641 |   +5.69 1045 |  Mississippi St.
1420  Kareem Stagg              =  +0.22      178  |   +1.31  434 |   -1.09 2784 |   +5.89 1031 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Kaden Cooper              =  +0.22      142  |   +0.39 1200 |   -0.16 1830 |   +5.05 1092 |  East Carolina
1422  Carl Daughtery Jr.        =  +0.22      174  |   +0.26 1346 |   -0.04 1678 |   +1.65 1418 |  Kansas City
1423  Karl Poom                 =  +0.22      129  |   +0.96  667 |   -0.74 2472 |   -4.93 1998 |  North Dakota St.
1424  Kanye Clary               =  +0.22       89  |   +0.10 1515 |   +0.12 1467 |   +3.49 1228 |  Oklahoma St.
1425  KJ Martin Jr.             =  +0.22      161  |   +1.08  573 |   -0.86 2578 |   +4.88 1113 |  San Jose St.
1426  Chad Cook                 =  +0.22      105  |   -1.25 2854 |   +1.47  250 |   +2.28 1353 |  Richmond
1427  Omer Mayer                =  +0.22      126  |   -0.85 2582 |   +1.07  457 |   +4.81 1120 |  Purdue
1428  Aliou Maiga               =  +0.22       78  |   +0.38 1211 |   -0.16 1828 |   +6.07 1024 |  Arkansas St.
1429  Paul Jones III            =  +0.22      161  |   +0.13 1486 |   +0.09 1505 |   +4.77 1123 |  James Madison
1430  Jaziah Harper             =  +0.22       79  |   +0.40 1185 |   -0.19 1860 |   -5.21 2029 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Dwayne Aristode           =  +0.22      106  |   +1.01  623 |   -0.79 2523 |   +0.45 1542 |  Oregon
1432  Donovan Williams Jr.      =  +0.21       92  |   +0.98  648 |   -0.77 2500 |   +9.15  807 |  Georgia
1433  Kristian Gonzalez         =  +0.21      135  |   -0.23 1916 |   +0.44 1068 |   -3.79 1926 |  Idaho
1434  Jamie Kaiser, Jr.         =  +0.21      278  |   +0.66  921 |   -0.45 2190 |   +3.57 1222 |  Richmond
1435  Nedas Raupelis            =  +0.21      144  |   +0.52 1061 |   -0.31 2011 |  +10.20  737 |  Rhode Island
1436  Evan Sterck               =  +0.21      145  |   +0.20 1416 |   +0.01 1614 |  -10.56 2478 |  Jacksonville
1437  Austin Williford          =  +0.21      191  |   -0.64 2358 |   +0.85  642 |   +5.65 1049 |  Saint Joseph's
1438  Sammie Yeanay             =  +0.21      166  |   -0.32 1995 |   +0.53  962 |   +7.68  915 |  California
1439  Chidi Chiakwelu           =  +0.21      159  |   +0.07 1551 |   +0.13 1456 |   -6.90 2178 |  Presbyterian
1440  Andrew Osasuyi            =  +0.20       91  |   -0.34 2022 |   +0.55  946 |   +6.18 1013 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Kalen Garry               =  +0.20       73  |   -0.76 2476 |   +0.96  548 |   +1.10 1480 |  South Dakota St.
1442  Chaze Harris              =  +0.20      167  |   +0.79  810 |   -0.59 2332 |   +3.51 1227 |  Charlotte
1443  Chansey Willis Jr.        =  +0.20      187  |   +0.36 1232 |   -0.16 1833 |   -3.15 1871 |  Kent St.
1444  Mikah Ballew              =  +0.20      134  |   +0.47 1105 |   -0.28 1976 |   -4.12 1947 |  CSUN
1445  Korbin Dixon              =  +0.19       68  |   -0.59 2296 |   +0.78  707 |   -1.13 1682 |  Elon
1446  Sasa Ciani                =  +0.19       78  |   +0.16 1459 |   +0.03 1578 |   -4.49 1971 |  Sacramento St.
1447  Nyk Lewis                 =  +0.19      207  |   +0.45 1142 |   -0.25 1941 |   +3.92 1203 |  VCU
1448  Alex Zakheim              =  +0.19      111  |   +0.67  916 |   -0.48 2216 |   +1.54 1432 |  Boston U.
1449  Kevon Vanderhorst         =  +0.19      280  |   -1.11 2774 |   +1.30  325 |   -1.97 1759 |  Iona
1450  Bryce Cofield             =  +0.19      198  |   +0.00 1626 |   +0.19 1383 |   +2.48 1335 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Devon Pryor               =  +0.19      132  |   +0.03 1595 |   +0.16 1424 |   -3.26 1879 |  UTRGV
1452  Jerry Easter II           =  +0.19       72  |   +0.15 1473 |   +0.04 1570 |   -0.44 1629 |  Oregon
1453  Quentin Duncan            =  +0.19      121  |   -0.16 1827 |   +0.35 1192 |   -5.32 2039 |  NJIT
1454  Xander Pintelon           =  +0.18      136  |   -0.58 2285 |   +0.76  723 |   +3.55 1225 |  Wake Forest
1455  Peyton Smith              =  +0.18      124  |   -0.67 2384 |   +0.85  639 |   +3.81 1207 |  Fairfield
1456  Jadis Jones               =  +0.18      111  |   -0.06 1698 |   +0.24 1316 |   +9.88  756 |  Southern California
1457  Tre Powell                =  +0.18       86  |   +0.89  731 |   -0.71 2443 |   -8.60 2330 |  Alabama St.
1458  Malchiah Marable          =  +0.18      101  |   -0.74 2450 |   +0.91  589 |   -6.37 2129 |  Central Ark.
1459  Blake Nettles             =  +0.17      106  |   +0.35 1252 |   -0.17 1846 |  -10.56 2479 |  Jackson St.
1460  Ivan Juric                =  +0.17      251  |   +0.18 1439 |   -0.00 1640 |   +8.92  832 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Dillon Watt               =  +0.17      206  |   +0.26 1348 |   -0.08 1735 |   -2.10 1771 |  Army West Point
1462  Deke Cooper Jr            =  +0.17      108  |   +0.25 1353 |   -0.08 1732 |   +2.67 1311 |  Army West Point
1463  Collin O'Connor           =  +0.17      123  |   +0.24 1365 |   -0.07 1720 |   +1.71 1411 |  Stony Brook
1464  Vladimir Khryapa          =  +0.17       64  |   -0.12 1772 |   +0.29 1255 |   +2.51 1330 |  UT Martin
1465  Ponce James               =  +0.17      178  |   -1.11 2773 |   +1.28  333 |   +2.93 1289 |  N.C. A&T
1466  Didier Maleng             =  +0.17       78  |   -0.22 1898 |   +0.39 1137 |   -5.14 2017 |  Southern Ind.
1467  B.B. Knight               =  +0.17       83  |   -0.24 1927 |   +0.41 1113 |   -1.51 1712 |  UTRGV
1468  Rykan Woo                 =  +0.17       75  |   -0.04 1670 |   +0.20 1363 |   +1.57 1424 |  Brown
1469  Orlando Lovejoy           =  +0.17      206  |   +0.11 1502 |   +0.05 1547 |   -5.16 2019 |  Green Bay
1470  Jaden Slaughter           =  +0.17      124  |   +0.44 1150 |   -0.27 1967 |   -2.12 1774 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Douglas Langford          =  +0.16      150  |   +0.05 1575 |   +0.12 1477 |   +4.28 1169 |  Columbia
1472  Cam Thrower               =  +0.16      118  |   +0.26 1343 |   -0.10 1754 |   -3.47 1900 |  Elon
1473  Noah Mendy                =  +0.16      177  |   +0.30 1300 |   -0.14 1796 |   +3.04 1274 |  FIU
1474  Jaylen Fenner             =  +0.16      230  |   -0.38 2078 |   +0.54  954 |   +4.00 1190 |  Louisiana Tech
1475  Mathieu Grujicic          =  +0.16      215  |   +0.15 1470 |   +0.01 1621 |   -2.09 1770 |  Radford
1476  David Wilson              =  +0.15      143  |   -0.01 1640 |   +0.16 1419 |   -6.93 2180 |  SIUE
1477  Papa Amadou Kante         =  +0.15      136  |   +0.03 1593 |   +0.12 1470 |   -3.36 1888 |  Little Rock
1478  Kevin Overton             =  +0.15      163  |   -0.98 2684 |   +1.13  424 |   +5.66 1047 |  Auburn
1479  Jayden Fort               =  +0.15       73  |   +1.51  338 |   -1.36 2941 |   +1.94 1390 |  Charlotte
1480  Billy Smith               =  +0.15      198  |   +0.72  861 |   -0.57 2314 |   +0.54 1528 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Eric Parnell              =  +0.15      122  |   +0.66  923 |   -0.51 2252 |   +3.39 1237 |  Georgia St.
1482  Jaxson Ford               =  +0.15      110  |   -0.90 2613 |   +1.04  476 |   -5.91 2090 |  East Texas A&M
1483  Anthony Robinson          =  +0.15      160  |   +1.14  536 |   -1.00 2708 |   +1.12 1478 |  Pepperdine
1484  John Bol                  =  +0.15      188  |   -0.29 1979 |   +0.44 1071 |   +4.39 1155 |  UCF
1485  Reid Ducharme             =  +0.15      229  |   +0.55 1032 |   -0.40 2137 |   +0.91 1498 |  Siena
1486  EJ Vernon                 =  +0.15      117  |   -0.78 2508 |   +0.93  577 |   +1.70 1413 |  Boston U.
1487  Malick Diallo             =  +0.15      114  |   -0.63 2337 |   +0.78  715 |   +0.80 1508 |  Loyola Chicago
1488  Kyle Waltz                =  +0.14      131  |   +1.13  543 |   -0.98 2697 |   +6.68  970 |  Miami (OH)
1489  Ty Pence                  =  +0.14      184  |   -0.47 2179 |   +0.61  869 |   +6.30 1000 |  Akron
1490  Mike Evbagharu            =  +0.14      117  |   +0.75  842 |   -0.61 2349 |   -7.19 2198 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Louis OKeefe              =  +0.14       92  |   -0.87 2595 |   +1.01  502 |   +0.60 1522 |  Princeton
1492  Levi Ball                 =  +0.14      176  |   -0.48 2191 |   +0.62  856 |   +4.55 1144 |  Kennesaw St.
1493  Jaret Valencia            =  +0.14       69  |   -0.36 2052 |   +0.50  992 |   +4.63 1134 |  Wichita St.
1494  Oskar Giltay              =  +0.14      115  |   -0.38 2084 |   +0.52  974 |   +8.30  877 |  UConn
1495  Peter Da Cruz             =  +0.13       94  |   -0.08 1722 |   +0.21 1342 |   -8.51 2321 |  Hampton
1496  Cale Barclay              =  +0.13      132  |   +0.47 1107 |   -0.34 2062 |  -10.39 2465 |  Southern Utah
1497  Isaac Celiscar            =  +0.13      188  |   -0.61 2312 |   +0.74  740 |   +8.28  880 |  Baylor
1498  Owen Bronston, Jr.        =  +0.13       85  |   +0.55 1026 |   -0.42 2149 |   -6.01 2099 |  Cleveland St.
1499  Josiah Cunningham         =  +0.13      146  |   +0.36 1243 |   -0.22 1905 |   +4.74 1127 |  Columbia
1500  Jalen Langsy              =  +0.13      306  |   +0.56 1013 |   -0.43 2163 |   +0.93 1493 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Matai Baptiste            =  +0.13      146  |   +0.29 1308 |   -0.16 1827 |   +1.32 1453 |  Boston U.
1502  Justin Johnson            =  +0.13      179  |   -0.70 2409 |   +0.83  657 |   -6.70 2160 |  LIU
1503  Harry Bates               =  +0.13      118  |   -1.28 2876 |   +1.41  273 |   -6.23 2117 |  Denver
1504  Jaden Steppe              =  +0.13      149  |   +0.46 1120 |   -0.34 2056 |   -0.17 1603 |  Montana St.
1505  Vasileious Pourlidas      =  +0.13      100  |   +0.35 1253 |   -0.22 1898 |   +4.47 1149 |  N.C. A&T
1506  Malachi Palmer            =  +0.13       67  |   -0.27 1948 |   +0.39 1141 |  +11.41  653 |  Minnesota
1507  Shareef Jackson           =  +0.13      201  |   +0.41 1176 |   -0.29 1984 |   -1.50 1709 |  Lafayette
1508  Brandon Jennings          =  +0.12      174  |   +1.17  516 |   -1.05 2750 |   +1.96 1389 |  VCU
1509  Chris Morgan              =  +0.12      124  |   -0.05 1691 |   +0.17 1405 |   +1.56 1428 |  Purdue Fort Wayne
1510  Charlie Dimmock           =  +0.12       88  |   +0.08 1534 |   +0.04 1575 |   -5.35 2044 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Kai Shinholster           =  +0.12       86  |   -0.50 2212 |   +0.62  854 |   +6.53  985 |  Minnesota
1512  Ante Beljan               =  +0.12      101  |   +0.57 1001 |   -0.46 2196 |   -1.88 1751 |  UNC Greensboro
1513  Elhadji Diallo            =  +0.12      122  |   -1.30 2890 |   +1.41  274 |   +1.15 1476 |  UMass Lowell
1514  Andre Mills               =  +0.12      190  |   +0.47 1108 |   -0.36 2080 |   +5.65 1050 |  Maryland
1515  Hayden Johns              =  +0.12      126  |   -0.09 1742 |   +0.21 1347 |   -1.97 1757 |  Vermont
1516  Tony Duckett              =  +0.11      160  |   +0.18 1436 |   -0.07 1713 |   -1.77 1741 |  UC Riverside
1517  Khalil London             =  +0.11      208  |   +0.58  991 |   -0.47 2210 |  -15.69 2759 |  ULM
1518  Dallas Hobbs              =  +0.11      184  |   +0.12 1494 |   -0.01 1644 |   -1.35 1699 |  Rice
1519  Augusto Cassia            =  +0.11      169  |   -1.16 2806 |   +1.26  342 |   +5.66 1046 |  UTEP
1520  Louis Hutchinson          =  +0.10      125  |   -0.20 1877 |   +0.31 1238 |   -9.29 2393 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Preston Fowler            =  +0.10      203  |   +1.05  594 |   -0.95 2663 |   +5.38 1068 |  James Madison
1522  Marcus Eaves              =  +0.10      127  |   +1.03  604 |   -0.93 2650 |   -7.35 2216 |  Southeast Mo. St.
1523  Mantas Kocanas            =  +0.10      102  |   +0.29 1310 |   -0.19 1863 |   +5.05 1091 |  California
1524  Antoine Lorick III        =  +0.10      168  |   -0.33 2001 |   +0.43 1089 |   -6.23 2116 |  Buffalo
1525  Mike Williams III         =  +0.10       81  |   -0.76 2479 |   +0.86  635 |   +1.51 1435 |  Tulsa
1526  Sash Gavalyugov           =  +0.10      227  |   +0.73  855 |   -0.63 2365 |   +4.30 1166 |  Santa Clara
1527  Wei Lin                   =  +0.09       99  |   +0.62  961 |   -0.52 2268 |   +5.24 1076 |  Oregon
1528  Jarred Hall               =  +0.09      113  |   +0.60  976 |   -0.51 2247 |   -0.14 1600 |  Middle Tenn.
1529  Junjie Wang               =  +0.09      198  |   -0.74 2452 |   +0.83  658 |   +2.30 1351 |  Massachusetts
1530  Jasiah Cannady            =  +0.09      223  |   -0.64 2353 |   +0.73  750 |   +0.36 1553 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Maximo Adams              =  +0.09      198  |   -0.19 1854 |   +0.27 1275 |   +5.51 1060 |  North Carolina
1532  Bryce Quinet              =  +0.09      255  |   +0.53 1049 |   -0.44 2182 |   -1.67 1732 |  Evansville
1533  Tijan Saine Jr.           =  +0.09      233  |   +0.45 1140 |   -0.36 2089 |   +2.00 1387 |  FIU
1534  Jaiden Glover-Toscano     =  +0.08      213  |   -0.48 2186 |   +0.56  922 |   +6.21 1011 |  Saint Joseph's
1535  Edwin Daniel              =  +0.08       76  |   -0.77 2492 |   +0.86  636 |   +1.53 1433 |  SFA
1536  Tyus Parrish-Tillman      =  +0.08      175  |   -0.66 2372 |   +0.74  743 |   -1.37 1700 |  UC Riverside
1537  Cole Cloer                =  +0.08      201  |   -0.17 1835 |   +0.25 1304 |   +3.09 1270 |  Alabama
1538  Solomon Ominu             =  +0.08      113  |   -0.53 2241 |   +0.61  871 |  -11.37 2524 |  LSU New Orleans
1539  Guillaume Grotzinger      =  +0.08      203  |   -0.23 1910 |   +0.31 1239 |   +1.56 1427 |  Loyola Chicago
1540  James O'Donnell           =  +0.08       99  |   -0.13 1782 |   +0.20 1360 |   -2.00 1761 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Caden Symons              =  +0.08      194  |   +0.17 1457 |   -0.09 1749 |   -1.61 1728 |  Evansville
1542  Denis Badalau             =  +0.07       85  |   -0.40 2103 |   +0.47 1030 |   +3.31 1244 |  Towson
1543  Chase Konieczny           =  +0.07      224  |   +1.39  389 |   -1.31 2918 |   -3.02 1860 |  FGCU
1544  Mateen Rafiq              =  +0.07      154  |   -0.35 2035 |   +0.43 1088 |   +1.26 1462 |  Cornell
1545  Jaylen Alexander          =  +0.07      131  |   -0.84 2569 |   +0.91  591 |   -1.56 1715 |  Kansas St.
1546  Alex Egbuonu              =  +0.07       88  |   +0.17 1452 |   -0.10 1757 |  +10.81  692 |  Marquette
1547  Tylon Chatman             =  +0.07      205  |   -0.63 2339 |   +0.70  772 |   -3.68 1920 |  UNC Asheville
1548  Carter Hopoi              =  +0.07      214  |   -0.19 1857 |   +0.26 1288 |   +2.64 1317 |  Valparaiso
1549  Shaun Wysocki             =  +0.07      217  |   -0.22 1893 |   +0.29 1254 |   -6.99 2184 |  Denver
1550  Alex Cotton               =  +0.07      186  |   -0.61 2313 |   +0.68  804 |   -1.50 1710 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Joshua Skinner            =  +0.07      105  |   -0.81 2536 |   +0.88  618 |   -6.39 2131 |  LIU
1552  Eian Elmer                =  +0.07      174  |   -0.67 2382 |   +0.74  746 |   +8.30  878 |  Wisconsin
1553  Brady MacAdams            =  +0.07       86  |   -0.36 2056 |   +0.43 1082 |   -0.50 1631 |  Marist
1554  Tai Turnage               =  +0.07      141  |   +0.47 1111 |   -0.40 2140 |   -2.45 1807 |  Quinnipiac
1555  Elijah Mahi               =  +0.06      195  |   +0.78  818 |   -0.71 2448 |   +4.56 1143 |  Santa Clara
1556  Dwayne Wimbley, Jr.       =  +0.06      217  |   -0.91 2623 |   +0.97  533 |   +2.88 1294 |  Massachusetts
1557  Mikhail Pocknett          =  +0.06      150  |   -0.16 1818 |   +0.22 1332 |  -13.10 2628 |  Gardner-Webb
1558  Ja'Corey Lipkins          =  +0.06      199  |   +0.02 1605 |   +0.04 1569 |   -4.30 1959 |  UNC Asheville
1559  Courtland Muldrew         =  +0.06      103  |   -0.36 2050 |   +0.42 1094 |  +11.93  614 |  Georgia Tech
1560  Josh Harris               =  +0.06      209  |   +0.78  816 |   -0.72 2460 |   +4.76 1126 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Mohamed Sankhe            =  +0.05       76  |   -0.92 2628 |   +0.97  536 |   -3.21 1874 |  Washington St.
1562  Mert Kocagozoglu          =  +0.05      104  |   +0.76  836 |   -0.70 2434 |   -9.02 2366 |  Bucknell
1563  Andrew Ball               =  +0.05      141  |   +0.41 1173 |   -0.36 2086 |   +2.05 1379 |  Richmond
1564  Jaxson Terry              =  +0.05       67  |   +0.09 1524 |   -0.04 1680 |   -0.09 1594 |  Boston U.
1565  Cade Bennett              =  +0.05      111  |   +1.00  630 |   -0.95 2660 |   -8.27 2299 |  Northern Ariz.
1566  Tyler Kropp               =  +0.05      141  |   -0.85 2578 |   +0.90  598 |   -0.86 1665 |  Washington St.
1567  Mikhail Dulkay            =  +0.05      115  |   -0.83 2563 |   +0.88  612 |   -8.07 2278 |  Louisiana
1568  David Fuchs               =  +0.05      148  |   +0.03 1592 |   +0.02 1606 |   +1.32 1452 |  Clemson
1569  Samuel Nosakhare          =  +0.05      164  |   +0.04 1582 |   +0.00 1629 |  -11.14 2508 |  Gardner-Webb
1570  Derrick Green             =  +0.05      135  |   -1.01 2711 |   +1.06  462 |   -7.14 2195 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Isaiah Walter             =  +0.04      227  |   +0.24 1369 |   -0.19 1871 |   -0.40 1622 |  UMass Lowell
1572  Gage Lattimore            =  +0.04      100  |   -0.61 2307 |   +0.65  822 |   +1.20 1469 |  James Madison
1573  Arrinten Page             =  +0.04      137  |   -0.65 2368 |   +0.69  791 |   +3.78 1209 |  Providence
1574  Jibbe Sicking             =  +0.04      166  |   -0.57 2276 |   +0.62  867 |   +0.76 1509 |  Kansas City
1575  Caden Powell              =  +0.04      142  |   -0.30 1982 |   +0.34 1196 |   +7.33  930 |  Baylor
1576  Isaiah Chappell           =  +0.04      215  |   -0.24 1924 |   +0.28 1270 |   +2.43 1340 |  UC Davis
1577  Jaion Pitt                =  +0.04      239  |   +0.02 1603 |   +0.01 1607 |   +2.91 1290 |  Pacific
1578  Jayson Peterson           =  +0.03      134  |   -0.43 2137 |   +0.46 1044 |   +0.29 1559 |  UTSA
1579  Filip Malesevic           =  +0.03       78  |   +0.53 1040 |   -0.50 2241 |  +12.88  541 |  Arizona St.
1580  Jaiden Martin             =  +0.03      133  |   +0.23 1372 |   -0.20 1881 |   +1.57 1423 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  TJ Burch                  =  +0.03      156  |   -0.44 2151 |   +0.47 1032 |   +0.51 1536 |  Utah
1582  Jonathan Griman           =  +0.03       68  |   -0.12 1767 |   +0.15 1439 |   +1.18 1473 |  Arizona St.
1583  Jackson Crawford          =  +0.03      231  |   +0.40 1187 |   -0.37 2100 |   -1.61 1726 |  Charleston So.
1584  AT Manyuon                =  +0.03      136  |   -0.71 2430 |   +0.74  741 |  -13.84 2674 |  Jackson St.
1585  Sami Pissis               =  +0.02      212  |   +0.39 1193 |   -0.37 2099 |   +0.84 1506 |  Alabama A&M
1586  Bryce Ford                =  +0.02      110  |   +0.95  673 |   -0.92 2642 |   +9.73  763 |  Arizona St.
1587  Christopher Parker        =  +0.02      108  |   -1.27 2871 |   +1.29  330 |   -6.23 2115 |  South Carolina St.
1588  Davian Williams           =  +0.02      135  |   -0.01 1641 |   +0.03 1586 |  -15.08 2736 |  Prairie View
1589  Jake West                 =  +0.02      296  |   +0.74  845 |   -0.72 2459 |   +1.07 1481 |  Northwestern
1590  Mister Dean               =  +0.02       78  |   -0.16 1828 |   +0.18 1386 |   -1.58 1719 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Liutauras Lelevicius      =  +0.02      227  |   +0.83  770 |   -0.82 2540 |   +1.24 1465 |  Clemson
1592  Babacar Sane              =  +0.02       91  |   -0.06 1702 |   +0.08 1520 |  +10.58  712 |  St. John's (NY)
1593  Gavin Headings            =  +0.02       96  |   +0.60  968 |   -0.59 2326 |   -6.07 2105 |  Cleveland St.
1594  Nick Petronio             =  +0.01      227  |   +0.21 1400 |   -0.20 1876 |   -1.26 1692 |  Delaware
1595  JJ Gray                   =  +0.01      118  |   +0.40 1191 |   -0.38 2113 |   -8.90 2356 |  Long Beach St.
1596  Daniel Ogunyemi           =  +0.01      222  |   +0.37 1214 |   -0.36 2088 |   -3.50 1902 |  Yale
1597  Dimitri Clerc             =  +0.01       66  |   +0.01 1623 |   +0.01 1626 |   +3.03 1276 |  Massachusetts
1598  Benjamin Thornbrue        =  +0.01      145  |   -0.54 2251 |   +0.55  943 |   -2.52 1815 |  Bradley
1599  Josiah Shackelford        =  +0.01      213  |   +1.42  377 |   -1.41 2959 |   +0.98 1490 |  Bowling Green
1600  Assane Diop               =  +0.01      214  |   +0.70  881 |   -0.70 2427 |   +1.68 1415 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Tiger Cuff                =  +0.00       82  |   -0.67 2377 |   +0.67  813 |   +1.88 1395 |  Hawaii
1602  Kennedy Okpara            =  +0.00       70  |   +0.35 1244 |   -0.35 2074 |   -2.20 1780 |  Lipscomb
1603  Tyrin Jones               =  +0.00      261  |   +0.90  718 |   -0.90 2619 |   +0.65 1516 |  UNLV
1604  Jaden Tengan              =  +0.00      187  |   +1.25  474 |   -1.25 2878 |   -7.74 2255 |  Long Beach St.
1605  Saxton Simley             =  +0.00       95  |   +0.03 1600 |   -0.03 1664 |   +2.14 1368 |  N.C. A&T
1606  Jack Medalie              =  +0.00       93  |   -0.13 1781 |   +0.13 1463 |  -10.33 2460 |  Stonehill
1607  TJ Robinson               =  +0.00      171  |   -0.41 2119 |   +0.41 1109 |   -0.93 1672 |  Longwood
1608  Terron Garrett            =  -0.00      164  |   +0.40 1190 |   -0.40 2131 |   +2.60 1320 |  Valparaiso
1609  Ethan Elliott             =  -0.00       83  |   -0.21 1881 |   +0.21 1354 |   +1.47 1440 |  Northern Ky.
1610  Kendyl Sanders            =  -0.00       77  |   +0.55 1030 |   -0.55 2292 |   +6.01 1026 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Marcus Adams Jr.          =  -0.00       76  |   -0.95 2660 |   +0.95  562 |   -2.61 1825 |  Hawaii
1612  Youssouf Singare          =  -0.00      127  |   -1.11 2770 |   +1.10  434 |  -19.34 2910 |  Wagner
1613  Clen David Jacob Moore    =  -0.01      112  |   +0.33 1270 |   -0.34 2064 |   -2.27 1790 |  Merrimack
1614  Semetri (TT) Carr         =  -0.01      158  |   +0.07 1550 |   -0.08 1731 |   +5.75 1039 |  California
1615  Brycen Blaine             =  -0.01      256  |   -1.12 2781 |   +1.12  430 |   +1.87 1398 |  East Carolina
1616  Mason Lee                 =  -0.01      162  |   +0.32 1276 |   -0.33 2052 |   -3.29 1884 |  North Florida
1617  Chace Holley              =  -0.01      139  |   -0.37 2065 |   +0.36 1182 |   +5.54 1053 |  San Diego
1618  Niko Bundalo              =  -0.01      101  |   -0.70 2416 |   +0.69  789 |   +1.20 1470 |  UT Arlington
1619  Bowyn Beatty              =  -0.01       90  |   +0.46 1124 |   -0.47 2212 |   -3.16 1872 |  La Salle
1620  Josh Pascarelli           =  -0.01      243  |   +0.52 1057 |   -0.53 2282 |   -0.62 1642 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Isaiah Miranda            =  -0.01       83  |   -0.31 1988 |   +0.30 1249 |  -10.97 2498 |  Grambling
1622  Josh Lowe                 =  -0.01      169  |   +0.01 1619 |   -0.02 1656 |   -5.01 2009 |  Eastern Ky.
1623  Cole Crissman             =  -0.01       88  |   -0.94 2653 |   +0.93  576 |   -1.85 1750 |  Ga. Southern
1624  Sayon Keita               =  -0.01      163  |   +0.88  741 |   -0.89 2608 |   +3.28 1250 |  North Carolina
1625  Will Feagles              =  -0.01      105  |   +0.65  931 |   -0.66 2397 |   +2.87 1295 |  William & Mary
1626  Tyler Nelson              =  -0.02      217  |   +1.53  331 |   -1.55 3022 |   +4.94 1105 |  UNCW
1627  Musa Sagnia               =  -0.02       81  |   +0.25 1354 |   -0.27 1966 |   +9.09  813 |  Virginia Tech
1628  Michelangelo Oberti       =  -0.02      207  |   +0.86  750 |   -0.88 2591 |   +0.19 1566 |  Boston U.
1629  Misha Bednostin           =  -0.02       98  |   -0.52 2232 |   +0.50  987 |   -4.91 1996 |  Lafayette
1630  Brenden Moss              =  -0.02       82  |   +0.22 1388 |   -0.24 1925 |   -4.20 1952 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Carlos Varela             =  -0.02      192  |   -0.42 2127 |   +0.40 1133 |   -8.32 2307 |  UMBC
1632  Rashaan Mbemba            =  -0.02      126  |   -0.36 2059 |   +0.34 1200 |   -1.17 1685 |  Colorado St.
1633  Beau Billingsley          =  -0.03       70  |   -0.70 2411 |   +0.68  809 |  -10.84 2494 |  A&M-Corpus Christi
1634  Jackson Cooper            =  -0.03      201  |   -0.20 1871 |   +0.17 1403 |   -0.59 1640 |  Indiana St.
1635  Keegan Harvey             =  -0.03      237  |   -1.77 3078 |   +1.74  162 |   -3.33 1886 |  Bryant
1636  Jase Butler               =  -0.03      259  |   +0.59  987 |   -0.62 2356 |   -0.75 1656 |  Colorado St.
1637  Eli Sancomb               =  -0.03      258  |   +0.71  879 |   -0.74 2473 |   +0.38 1549 |  Liberty
1638  Tyrell Ward               =  -0.03       64  |   -0.22 1891 |   +0.19 1376 |   +3.11 1267 |  VCU
1639  Danny Delgardo III        =  -0.03      169  |   -0.90 2616 |   +0.87  628 |   +2.36 1346 |  N.C. A&T
1640  Larry Johnson             =  -0.03      119  |   +0.06 1564 |   -0.09 1748 |   -3.32 1885 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Colin Smith               =  -0.03      123  |   -0.41 2120 |   +0.38 1159 |   +0.31 1556 |  Northwestern
1642  Tyler Mrus                =  -0.03      173  |   +0.19 1429 |   -0.22 1902 |   -1.59 1723 |  The Citadel
1643  Jack Karasinski           =  -0.03      170  |   +0.26 1350 |   -0.29 1992 |   +0.88 1501 |  Northwestern
1644  Leroy Kelly IV            =  -0.03      205  |   -0.73 2442 |   +0.69  786 |   -1.54 1713 |  Tarleton St.
1645  Tyler King                =  -0.04       74  |   -0.72 2437 |   +0.69  796 |   -1.59 1720 |  SIUE
1646  Aaron Ekwere              =  -0.04      196  |   +0.14 1475 |   -0.18 1850 |   -1.34 1698 |  The Citadel
1647  Kaleb Glenn               =  -0.04      119  |   -0.83 2558 |   +0.79  702 |   +9.45  782 |  Michigan St.
1648  Kent Jackson              =  -0.04      230  |   -0.53 2245 |   +0.50  994 |   -7.45 2230 |  North Florida
1649  Max Green                 =  -0.04      200  |   -0.48 2192 |   +0.45 1065 |   +2.58 1325 |  Col. of Charleston
1650  Julius Price              =  -0.04      324  |   +0.38 1203 |   -0.42 2161 |   +4.65 1133 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Ricky Liburd              =  -0.04      162  |   +0.04 1581 |   -0.08 1739 |   +4.59 1138 |  Michigan
1652  JT Pettigrew              =  -0.04      198  |   +0.45 1129 |   -0.50 2240 |   +1.88 1397 |  Valparaiso
1653  Dontae Russo-Nance        =  -0.04       99  |   -0.23 1914 |   +0.19 1379 |   +3.32 1243 |  Pepperdine
1654  BJ Ward                   =  -0.05      216  |   +0.02 1607 |   -0.06 1708 |   -1.97 1758 |  ETSU
1655  Trey Williams Jr          =  -0.05      131  |   -0.22 1896 |   +0.18 1401 |   +0.93 1495 |  Missouri St.
1656  Myles Mayfield            =  -0.05      260  |   +0.28 1325 |   -0.33 2042 |   -5.19 2024 |  UNC Asheville
1657  Yoav Vitlem               =  -0.05      216  |   -1.06 2746 |   +1.01  498 |   +2.95 1286 |  San Francisco
1658  Jaquan Womack             =  -0.05      263  |   +0.40 1184 |   -0.45 2195 |   +3.40 1236 |  Towson
1659  Micah Smith               =  -0.05      153  |   -0.18 1849 |   +0.13 1462 |   -5.26 2032 |  West Ga.
1660  Braelon Green             =  -0.05      190  |   -0.39 2095 |   +0.33 1207 |   +1.89 1393 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Willan Marie-Anais        =  -0.05      146  |   +0.26 1340 |   -0.32 2028 |   -2.23 1783 |  Abilene Christian
1662  Kellen Robinson           =  -0.05       88  |   -0.54 2250 |   +0.48 1014 |   -5.68 2079 |  Lindenwood
1663  Jahvin Carter             =  -0.05      251  |   +0.19 1424 |   -0.25 1935 |   -1.23 1689 |  Middle Tenn.
1664  Devin Brown               =  -0.06       90  |   -0.63 2348 |   +0.58  902 |   -0.43 1628 |  Alabama A&M
1665  Zack Davidson             =  -0.06      152  |   -0.02 1651 |   -0.04 1684 |   +1.15 1475 |  Hawaii
1666  Sebastian Akins           =  -0.06      151  |   -0.71 2422 |   +0.64  832 |   -2.39 1800 |  Washington St.
1667  Cameron Holmes            =  -0.06      153  |   +0.17 1455 |   -0.23 1915 |   +9.17  806 |  Arizona
1668  Jaden Ghoreishi           =  -0.06       66  |   -1.03 2726 |   +0.97  542 |   +3.94 1198 |  Colorado St.
1669  Quintero Barnett          =  -0.06      260  |   -0.10 1749 |   +0.03 1584 |   -1.43 1705 |  Middle Tenn.
1670  Jonas Nichols             =  -0.07       69  |   +0.72  863 |   -0.79 2514 |   +5.00 1097 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Gioacchino Panzini        =  -0.07       70  |   -0.44 2153 |   +0.37 1171 |   +0.57 1524 |  Cornell
1672  Deywilk Tavarez           =  -0.07       93  |   +0.77  825 |   -0.84 2559 |   -5.56 2067 |  Hofstra
1673  Roddie Anderson III       =  -0.07      189  |   +0.31 1286 |   -0.38 2114 |   +4.43 1150 |  Seton Hall
1674  Krystian Lewis            =  -0.07      312  |   +0.24 1370 |   -0.31 2015 |   +0.06 1575 |  Tulane
1675  Colton Watson             =  -0.07       74  |   -0.22 1899 |   +0.15 1428 |   -4.82 1989 |  Lehigh
1676  Latief Lorenzano-White    =  -0.07      214  |   -0.28 1972 |   +0.21 1344 |   -2.39 1799 |  Drexel
1677  Justin McBride            =  -0.07       88  |   +0.18 1437 |   -0.25 1940 |   +1.56 1426 |  Kentucky
1678  Jackson Holcombe          =  -0.07      192  |   -0.87 2592 |   +0.79  698 |   +1.03 1486 |  Utah
1679  Kam Burton                =  -0.08      199  |   +1.44  369 |   -1.51 3013 |   -1.90 1752 |  La Salle
1680  Max Pikaar                =  -0.08      219  |   +0.71  876 |   -0.79 2515 |   +0.73 1512 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Daemon Ely                =  -0.08       80  |   -0.30 1981 |   +0.22 1333 |   -0.89 1667 |  North Dakota
1682  Ne'quan Brown             =  -0.08      150  |   +0.18 1443 |   -0.25 1942 |   -4.99 2003 |  Green Bay
1683  Sebastian Mack            =  -0.08      243  |   +0.58  990 |   -0.66 2391 |   +0.17 1569 |  UNLV
1684  Darius Washington III     =  -0.08      199  |   -0.61 2315 |   +0.53  960 |   -7.83 2259 |  Coastal Carolina
1685  Bol Dengdit               =  -0.08      189  |   -0.08 1725 |   -0.00 1636 |   +0.37 1552 |  Hawaii
1686  Hamoudy Mashhour          =  -0.08      138  |   +0.17 1445 |   -0.26 1946 |  -15.44 2750 |  Oakland
1687  Takai Simpkins            =  -0.09      222  |   +0.83  772 |   -0.92 2634 |   -8.06 2276 |  Lipscomb
1688  Jake DiMichele            =  -0.09      112  |   +0.27 1332 |   -0.36 2079 |   +2.11 1372 |  Duquesne
1689  Damarion Winston          =  -0.09       77  |   -1.57 3020 |   +1.48  244 |  -11.67 2551 |  A&M-Corpus Christi
1690  EJ Walker                 =  -0.09      132  |   -0.14 1790 |   +0.04 1567 |   -2.42 1803 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Yohann Sissoko            =  -0.09       74  |   -0.62 2320 |   +0.53  965 |   -5.40 2054 |  Long Beach St.
1692  BJ Omot                   =  -0.09      150  |   -0.47 2180 |   +0.38 1166 |   -4.80 1987 |  CSUN
1693  Duce Paschal              =  -0.09      118  |   -0.63 2328 |   +0.53  961 |   -0.39 1621 |  Indiana St.
1694  Eoin Dillon               =  -0.09      141  |   -0.48 2184 |   +0.38 1152 |   -2.56 1818 |  Belmont
1695  Jaeden Roberts            =  -0.10      158  |   +0.50 1081 |   -0.60 2340 |   -7.68 2250 |  Western Caro.
1696  Jasiah Jervis             =  -0.10      202  |   -0.69 2403 |   +0.59  886 |   +9.11  812 |  Michigan St.
1697  AJ Casey                  =  -0.11      106  |   -0.07 1719 |   -0.03 1671 |   +0.86 1504 |  Evansville
1698  Dylan Bordon              =  -0.11      242  |   -0.38 2077 |   +0.27 1277 |   +2.97 1282 |  San Francisco
1699  MJ Williams               =  -0.11      244  |   +0.99  636 |   -1.10 2789 |   -1.82 1747 |  Longwood
1700  Jerimiyah Smith           =  -0.11       75  |   -0.38 2087 |   +0.28 1274 |   +2.70 1307 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Jayden Harrington         =  -0.11       77  |   -0.78 2503 |   +0.67  814 |   -4.16 1948 |  Colgate
1702  Madison Durr              =  -0.11      194  |   -0.05 1689 |   -0.06 1707 |  -12.80 2607 |  Monmouth
1703  Chance Trujillo           =  -0.11      221  |   -0.44 2150 |   +0.32 1218 |   +0.02 1579 |  Hawaii
1704  Christian Nitu            =  -0.11       71  |   +0.06 1567 |   -0.17 1844 |   -2.21 1781 |  McNeese
1705  Jaylen Thompson           =  -0.12      156  |   -0.83 2561 |   +0.72  765 |   +1.54 1431 |  Pacific
1706  Elijah Gertrude           =  -0.12      181  |   -0.03 1664 |   -0.09 1747 |  +10.49  719 |  Virginia
1707  Tey Barbour               =  -0.12      210  |   +0.73  856 |   -0.84 2563 |   -5.26 2033 |  Harvard
1708  Ndewedo Newbury           =  -0.12      111  |   -0.81 2541 |   +0.69  788 |   +4.91 1111 |  San Francisco
1709  Mari Jordan               =  -0.12      158  |   +0.41 1177 |   -0.53 2274 |  -10.39 2464 |  Bethune-Cookman
1710  Babacar Faye              =  -0.12       70  |   -0.62 2321 |   +0.50  991 |   +1.05 1483 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Jaden Jackson             =  -0.12      280  |   +0.39 1201 |   -0.51 2255 |   +1.85 1399 |  Georgia St.
1712  Quentin Heady             =  -0.12      132  |   +1.10  563 |   -1.22 2861 |   -9.92 2439 |  Bethune-Cookman
1713  Declan Wucherpfennig      =  -0.12      225  |   -1.29 2889 |   +1.17  394 |   +2.26 1354 |  Fairfield
1714  Nino Carter-Smith         =  -0.12       73  |   +0.34 1257 |   -0.47 2206 |   -4.21 1953 |  NIU
1715  Sawyer Dotson             =  -0.13      120  |   -0.52 2233 |   +0.40 1131 |  -11.05 2501 |  Lipscomb
1716  Will Occomy               =  -0.13       66  |   -1.28 2882 |   +1.16  408 |   -8.31 2306 |  Robert Morris
1717  Trent Sisley              =  -0.13       89  |   +0.37 1225 |   -0.50 2237 |  +10.78  696 |  Indiana
1718  Nate Guerengomba          =  -0.13       67  |   -0.38 2086 |   +0.25 1299 |  -10.80 2491 |  Quinnipiac
1719  Jordan Ellerbee           =  -0.13      153  |   -0.82 2555 |   +0.69  787 |   +6.70  968 |  Butler
1720  Jamal Sumlin              =  -0.13      158  |   +0.51 1063 |   -0.64 2380 |   -4.42 1966 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Nolan Winter              =  -0.13      195  |   +0.13 1485 |   -0.26 1950 |   +7.08  948 |  Wisconsin
1722  Vincent Delano            =  -0.13      153  |   -0.14 1804 |   +0.01 1617 |  -10.44 2468 |  Northern Colo.
1723  Dallis Dillard            =  -0.13      142  |   +0.25 1357 |   -0.39 2117 |   -3.35 1887 |  Temple
1724  Vuk Boskovic              =  -0.14      168  |   -0.68 2395 |   +0.55  947 |  -11.41 2528 |  Bethune-Cookman
1725  Trevor Polite             =  -0.14      146  |   +1.60  305 |   -1.74 3092 |   -2.21 1782 |  NIU
1726  Shawn Simmons II          =  -0.14       83  |   +0.20 1421 |   -0.33 2051 |   +4.92 1110 |  Houston Christian
1727  Josh Jones                =  -0.14      141  |   -0.49 2198 |   +0.35 1189 |   +0.30 1558 |  North Dakota
1728  Jose Roberto Tanchyn      =  -0.14      151  |   -0.24 1919 |   +0.10 1493 |   +4.77 1122 |  San Diego
1729  Makuei Riek               =  -0.14      180  |   -0.94 2656 |   +0.80  683 |   -0.64 1645 |  Evansville
1730  Treyson Anderson          =  -0.14      143  |   +0.51 1067 |   -0.65 2387 |   +6.29 1002 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Tyran Mason               =  -0.15      198  |   -0.70 2420 |   +0.56  929 |   -1.20 1687 |  ETSU
1732  David Torresani           =  -0.15       80  |   -1.80 3087 |   +1.65  195 |   +7.12  943 |  San Diego St.
1733  Zsombor Maronka           =  -0.15      119  |   +0.86  751 |   -1.00 2716 |  +11.06  675 |  St. John's (NY)
1734  Mynor Strong              =  -0.15      281  |   -0.24 1918 |   +0.09 1507 |   -2.07 1769 |  Toledo
1735  Kajus Kublickas           =  -0.15      195  |   -0.19 1853 |   +0.03 1577 |   -2.62 1826 |  South Dakota
1736  Almar Atlason             =  -0.15      170  |   +0.02 1609 |   -0.17 1838 |   +5.85 1034 |  Miami (OH)
1737  KK Robinson               =  -0.15       96  |   -0.20 1875 |   +0.05 1558 |   -5.87 2087 |  New Mexico St.
1738  Uriah Tenette             =  -0.15      204  |   +0.13 1489 |   -0.28 1973 |   +5.93 1030 |  New Mexico
1739  RJ Nance                  =  -0.15      176  |   -1.01 2706 |   +0.85  637 |   -4.08 1945 |  Portland
1740  D'Aundre Samuels          =  -0.15      135  |   -0.19 1852 |   +0.03 1582 |   +4.65 1132 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Jaren Curtis              =  -0.15       64  |   +0.25 1352 |   -0.41 2144 |  -17.50 2839 |  Wagner
1742  Marshal Destremau         =  -0.15       80  |   -1.02 2716 |   +0.86  633 |   -8.77 2343 |  West Ga.
1743  Juan Cranford, Jr.        =  -0.16      134  |   +0.21 1407 |   -0.36 2090 |   -1.99 1760 |  Bowling Green
1744  Kaden Tate                =  -0.16      172  |   -1.31 2902 |   +1.15  409 |   -6.24 2118 |  North Dakota St.
1745  Michael Walz              =  -0.16      185  |   -0.44 2152 |   +0.28 1266 |   +4.18 1176 |  Charlotte
1746  Pace Prosser              =  -0.16      310  |   +1.01  622 |   -1.17 2833 |   +0.18 1567 |  Siena
1747  Kai Rogers                =  -0.16      119  |   -0.28 1959 |   +0.12 1476 |   +2.61 1319 |  Oklahoma
1748  Ryan Kalambay             =  -0.16       95  |   -0.80 2528 |   +0.63  842 |   +2.94 1287 |  St. Bonaventure
1749  Jovan Jester Jr.          =  -0.16      146  |   +0.04 1590 |   -0.20 1880 |   -3.36 1889 |  UC Irvine
1750  Max Majerle               =  -0.16      143  |   +1.26  466 |   -1.42 2973 |   -9.83 2433 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Aleks Szymczyk            =  -0.17       76  |   -0.18 1848 |   +0.01 1609 |   -1.04 1677 |  UC Davis
1752  Tim Franks                =  -0.17      219  |   -0.24 1923 |   +0.07 1524 |   +0.51 1535 |  St. Thomas (MN)
1753  Mike Broxton jr           =  -0.17       99  |   +0.39 1198 |   -0.56 2302 |   -1.76 1740 |  UTSA
1754  Dalman Alexander          =  -0.17      154  |   -0.10 1753 |   -0.07 1716 |  -10.40 2466 |  Morehead St.
1755  Jack Riley                =  -0.17      257  |   +0.17 1450 |   -0.35 2073 |   -5.03 2011 |  Western Ill.
1756  Luke Rasmussen            =  -0.17      194  |   -0.76 2474 |   +0.58  895 |   +0.82 1507 |  Marshall
1757  Yvens Paul                =  -0.17      121  |   -0.96 2668 |   +0.79  703 |   -5.28 2037 |  Eastern Ky.
1758  Jacob Meyer               =  -0.18      275  |   -0.12 1771 |   -0.06 1701 |   +1.76 1407 |  Georgia St.
1759  Joseph Hunter             =  -0.18      103  |   +0.19 1431 |   -0.36 2091 |  -18.61 2879 |  Southern U.
1760  Aeneas Alexander          =  -0.18      154  |   -0.23 1913 |   +0.05 1556 |   +0.37 1551 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Chudi Dioramma            =  -0.19       99  |   +0.11 1505 |   -0.30 2001 |   +1.97 1388 |  CSU Bakersfield
1762  Ryan Mela                 =  -0.19      175  |   -0.27 1952 |   +0.08 1513 |   -1.19 1686 |  Providence
1763  Julius Halaifonua         =  -0.19      198  |   +0.32 1284 |   -0.50 2242 |  +10.07  746 |  Oklahoma St.
1764  Dace Pleasant             =  -0.19      101  |   -1.42 2960 |   +1.23  358 |   -8.57 2328 |  Omaha
1765  Freddie Dilione V         =  -0.19      178  |   -2.00 3131 |   +1.81  149 |   +6.30 1001 |  Georgia
1766  Amir Danforth             =  -0.19       70  |   +1.08  578 |   -1.27 2893 |   -6.61 2147 |  North Dakota St.
1767  RJ.YOUNG                  =  -0.19       70  |   -0.42 2134 |   +0.23 1324 |   -9.19 2385 |  Central Ark.
1768  Julian Bowie              =  -0.19      139  |   +1.12  550 |   -1.31 2916 |   +5.09 1088 |  Boise St.
1769  Deshaun Jackson Jr.       =  -0.20      180  |   -0.38 2085 |   +0.19 1384 |   -6.43 2132 |  South Carolina St.
1770  Deng Deng                 =  -0.20       69  |   -0.01 1644 |   -0.19 1858 |   -2.42 1802 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Isaiah Langham            =  -0.20      172  |   +0.00 1629 |   -0.20 1878 |   -2.52 1814 |  Brown
1772  Isaiah Wilks              =  -0.20      125  |   -1.16 2812 |   +0.97  540 |   -9.47 2404 |  Louisiana
1773  Caden Harris              =  -0.20       86  |   -0.10 1748 |   -0.10 1758 |  -11.14 2507 |  North Ala.
1774  Alexander Daushvili       =  -0.20      191  |   -0.71 2423 |   +0.51  983 |   -0.69 1650 |  VMI
1775  Youssouf Traore           =  -0.20      137  |   +0.85  758 |   -1.05 2753 |   +5.29 1073 |  UTEP
1776  Ashton Reynolds           =  -0.20      125  |   -0.38 2083 |   +0.18 1394 |   -9.23 2389 |  Central Conn. St.
1777  Diego Trejo-Delgado       =  -0.20       72  |   -0.29 1975 |   +0.08 1510 |   -9.02 2367 |  Idaho
1778  Logan Woods               =  -0.20      268  |   +0.65  924 |   -0.86 2575 |   -6.89 2177 |  Niagara
1779  Jaden Alexander           =  -0.20      209  |   +0.54 1038 |   -0.74 2476 |   +1.32 1454 |  CSU Bakersfield
1780  Ognjen Stankovic          =  -0.20      232  |   -0.43 2147 |   +0.23 1323 |   -5.36 2046 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Eternity Eguagie          =  -0.20      178  |   +0.34 1265 |   -0.54 2286 |   -0.37 1618 |  Rice
1782  Axton Perry               =  -0.20      116  |   +0.88  737 |   -1.08 2777 |   -8.12 2283 |  Southeast Mo. St.
1783  Momo Nkugwa               =  -0.21      170  |   +0.68  907 |   -0.89 2598 |   -3.87 1933 |  Vermont
1784  Jalen Harper              =  -0.21       87  |   +0.27 1339 |   -0.47 2213 |   +9.67  768 |  Rhode Island
1785  Amari Owens               =  -0.21       68  |   -0.04 1678 |   -0.17 1839 |   -8.33 2308 |  Eastern Ky.
1786  Fallou Diagne             =  -0.21       77  |   +0.39 1195 |   -0.60 2341 |   -5.16 2020 |  Southern Miss.
1787  Trey Harris III           =  -0.21      125  |   +0.52 1060 |   -0.73 2464 |   -0.70 1652 |  Tarleton St.
1788  Bryson Wilson             =  -0.21      112  |   -0.86 2587 |   +0.65  829 |   -8.67 2334 |  Saint Peter's
1789  Truman Claytor IV         =  -0.21      342  |   -0.78 2505 |   +0.57  919 |   -2.04 1766 |  Ga. Southern
1790  Alex Charlotin            =  -0.21       86  |   -0.58 2286 |   +0.37 1176 |   -3.25 1878 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Tan Yildizoglu            =  -0.21      186  |   -0.07 1714 |   -0.14 1801 |   +0.49 1538 |  Siena
1792  Cian Medley               =  -0.21      274  |   -0.82 2551 |   +0.61  874 |   +1.46 1441 |  East Carolina
1793  Justin Bolis              =  -0.21      193  |   +0.87  745 |   -1.08 2781 |   -8.14 2288 |  Omaha
1794  Marin Petkov              =  -0.22       83  |   -0.66 2374 |   +0.45 1063 |   -0.97 1674 |  Ohio
1795  DeShawn Gory              =  -0.22      250  |   +0.04 1584 |   -0.26 1949 |  +12.62  560 |  Oregon St.
1796  Sheek Pearson             =  -0.22       79  |   +0.11 1512 |   -0.32 2035 |   +0.59 1523 |  Saint Louis
1797  Tyler Rolison             =  -0.22      249  |   +0.50 1082 |   -0.72 2455 |  -12.82 2609 |  Southeastern La.
1798  Kordrick Turner           =  -0.22      127  |   -0.53 2242 |   +0.31 1230 |   -7.23 2202 |  Northwestern St.
1799  Pape N'Diaye              =  -0.22       97  |   -0.92 2631 |   +0.70  778 |   -4.12 1946 |  Kansas St.
1800  Jaheem Webber             =  -0.22      139  |   -0.37 2064 |   +0.15 1437 |   +0.40 1546 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Jon Mekonnen              =  -0.22      196  |   +1.47  358 |   -1.69 3077 |   +0.15 1570 |  South Dakota St.
1802  Jonathan Moss             =  -0.22      105  |   -0.80 2534 |   +0.58  901 |   -0.73 1655 |  App State
1803  Malik Abdullahi           =  -0.23      160  |   -0.38 2081 |   +0.16 1426 |   -1.13 1681 |  Princeton
1804  LJ Wells                  =  -0.23       78  |   +0.22 1393 |   -0.44 2185 |   +3.90 1204 |  Louisville
1805  Jack Daugherty            =  -0.23       84  |   -0.24 1917 |   +0.01 1623 |   -2.06 1768 |  NIU
1806  Clayton Parker            =  -0.23      188  |   +2.06  136 |   -2.29 3174 |  -10.80 2490 |  Morehead St.
1807  Katrelle Harmon           =  -0.23      182  |   -0.23 1915 |   +0.00 1630 |   +3.18 1259 |  Creighton
1808  TJ Crumble                =  -0.23       73  |   -1.04 2735 |   +0.81  675 |   -1.55 1714 |  North Texas
1809  Kosy Akametu              =  -0.23      111  |   -0.58 2282 |   +0.35 1191 |   -6.14 2110 |  Iona
1810  Isaiah Buckley            =  -0.23       74  |   -0.82 2550 |   +0.59  892 |   -9.81 2430 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Ty Robinson               =  -0.23      179  |   -0.36 2042 |   +0.12 1466 |   -9.19 2386 |  Central Ark.
1812  Quinton Perkins II        =  -0.23      234  |   +0.82  785 |   -1.06 2761 |   -8.18 2291 |  Mercer
1813  Zamoku Weluche-Ume        =  -0.24       88  |   -0.38 2070 |   +0.14 1451 |   +0.42 1545 |  Old Dominion
1814  Nick Jefferson            =  -0.24      219  |   +0.07 1556 |   -0.31 2017 |   -6.87 2174 |  Hofstra
1815  Makhi Leach               =  -0.24      227  |   +1.27  458 |   -1.51 3011 |   +0.56 1526 |  Bowling Green
1816  Myles Walker              =  -0.24       96  |   -0.23 1912 |   -0.01 1643 |   +0.02 1578 |  Nevada
1817  Jackson Kiss              =  -0.24      148  |   -0.52 2231 |   +0.28 1272 |   +0.00 1584 |  UNLV
1818  Drew Harris               =  -0.24      178  |   +0.03 1602 |   -0.27 1963 |   -1.93 1754 |  Howard
1819  Robert Jennings           =  -0.24      100  |   -0.68 2392 |   +0.44 1077 |   +2.73 1304 |  Maryland
1820  Emanuel Richards          =  -0.24      153  |   -0.41 2123 |   +0.17 1410 |   +1.31 1456 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Logan Duncomb             =  -0.25      232  |   +1.43  373 |   -1.68 3066 |   +9.12  811 |  Notre Dame
1822  Osmar Garcia-Araujo       =  -0.25      114  |   -0.29 1977 |   +0.04 1574 |   -3.40 1893 |  Liberty
1823  Abijah Franklin           =  -0.25      191  |   +0.07 1546 |   -0.32 2041 |   +3.74 1212 |  Furman
1824  Filip Borovicanin         =  -0.25      234  |   -0.84 2575 |   +0.59  887 |   +7.19  939 |  Xavier
1825  Rahmir Barno              =  -0.25      170  |   +0.70  885 |   -0.95 2664 |   -2.00 1762 |  UC San Diego
1826  Tyler Lundblade           =  -0.25      179  |   -1.30 2893 |   +1.05  472 |   +8.12  887 |  Tennessee
1827  Oliver Spence             =  -0.25       88  |   +0.01 1616 |   -0.26 1952 |   -5.36 2047 |  Morgan St.
1828  Kareem Watson             =  -0.25      125  |   -0.36 2057 |   +0.11 1481 |  -18.55 2875 |  Wagner
1829  Amari Jedkins             =  -0.25       64  |   -0.45 2158 |   +0.19 1371 |   -9.96 2442 |  Montana
1830  Michael Montano           =  -0.25       76  |   -0.41 2108 |   +0.15 1431 |   -7.93 2268 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Will Mortimore            =  -0.26      109  |   +0.17 1449 |   -0.43 2164 |   -0.59 1639 |  Col. of Charleston
1832  Jinup Dobuol              =  -0.26       79  |   -1.25 2850 |   +0.99  523 |  -14.83 2727 |  Monmouth
1833  Curtis Stinson Jr.        =  -0.26      179  |   -1.01 2705 |   +0.75  737 |   -9.17 2380 |  Cleveland St.
1834  Alex Constanza            =  -0.26      135  |   +0.66  918 |   -0.93 2643 |   -1.25 1691 |  Pepperdine
1835  Kavien Jones              =  -0.26       71  |   +0.16 1462 |   -0.42 2159 |  -15.26 2743 |  Tennessee St.
1836  Martin Giant              =  -0.27       86  |   +0.53 1041 |   -0.80 2531 |   -6.83 2170 |  UNC Greensboro
1837  Miikka Muurinen           =  -0.27      146  |   +0.01 1617 |   -0.28 1977 |   +7.09  945 |  Arkansas
1838  Marvin Christie III       =  -0.27       74  |   -1.04 2738 |   +0.77  720 |   -4.99 2005 |  Jacksonville St.
1839  Grant Best                =  -0.27      258  |   -0.35 2037 |   +0.08 1517 |   -2.93 1850 |  Air Force
1840  Hudson Ward               =  -0.27      144  |   +0.68  910 |   -0.95 2667 |   -6.06 2102 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Felipe Patino             =  -0.27      131  |   -0.61 2305 |   +0.33 1211 |  -13.78 2670 |  Stonehill
1842  Rollie Castineyra         =  -0.28       68  |   -1.08 2753 |   +0.80  690 |   -0.30 1611 |  Massachusetts
1843  Connor Teasley            =  -0.28       80  |   +0.17 1456 |   -0.44 2187 |  -15.84 2765 |  Bethune-Cookman
1844  Carson Johnson            =  -0.28      243  |   -0.76 2480 |   +0.49 1012 |   -7.56 2241 |  Denver
1845  Veniamin Abosi            =  -0.28      137  |   -1.54 3007 |   +1.26  347 |   +1.21 1467 |  UC Davis
1846  Landon Clark              =  -0.28      203  |   +0.13 1482 |   -0.41 2147 |   -1.38 1701 |  Princeton
1847  Easton Reagan             =  -0.28      113  |   -1.18 2824 |   +0.90  597 |   -1.80 1745 |  UC Riverside
1848  Tarik Fadel Mula          =  -0.28       67  |   -0.74 2455 |   +0.46 1045 |   -3.56 1909 |  IU Indy
1849  Yaroslav Nikonov          =  -0.28      239  |   +0.21 1398 |   -0.49 2234 |   -7.55 2239 |  Portland St.
1850  Tom Beattie               =  -0.28      131  |   +0.63  953 |   -0.91 2630 |   -2.84 1847 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  KaiMani Murdock           =  -0.28      117  |   -1.27 2869 |   +0.99  522 |   -5.04 2012 |  Lafayette
1852  Jacobe Whitted            =  -0.29       75  |   -0.13 1784 |   -0.16 1823 |   -8.55 2325 |  North Ala.
1853  Josh Hayes                =  -0.30      122  |   -0.63 2331 |   +0.33 1214 |   -0.98 1675 |  Tarleton St.
1854  Ben Shtolzberg            =  -0.30      104  |   +0.31 1288 |   -0.61 2351 |   +8.33  875 |  Murray St.
1855  Andrew Urosevic           =  -0.30       87  |   -0.34 2019 |   +0.04 1568 |   -5.19 2025 |  Lehigh
1856  Jaelyn Lee                =  -0.30      108  |   -0.23 1911 |   -0.07 1724 |  -20.40 2944 |  Prairie View
1857  Owen Kelly                =  -0.30      217  |   -0.57 2269 |   +0.26 1286 |   -2.39 1797 |  Lafayette
1858  Mason Blazer              =  -0.31      146  |   +0.20 1411 |   -0.51 2253 |   -0.06 1590 |  FIU
1859  Avery Thomas II           =  -0.31      171  |   -0.35 2034 |   +0.05 1562 |   +1.88 1394 |  Kennesaw St.
1860  Tomas Valentiny           =  -0.31       71  |   -0.21 1886 |   -0.10 1753 |   +2.83 1299 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Kai Simpson               =  -0.31      190  |   -0.42 2130 |   +0.11 1486 |   -8.66 2332 |  Northwestern St.
1862  Luca Ace-Nasteski         =  -0.31      102  |   -0.36 2041 |   +0.04 1565 |   -6.60 2146 |  Harvard
1863  Stefan Marjanovic         =  -0.31       72  |   -0.34 2015 |   +0.02 1594 |  -13.40 2643 |  Monmouth
1864  Jerry Ashley Jr.          =  -0.31      217  |   -0.23 1908 |   -0.09 1743 |   -6.78 2166 |  Navy
1865  RJ Greer                  =  -0.32      140  |   +0.58 1000 |   -0.89 2612 |   -3.74 1923 |  UNC Greensboro
1866  Anquan Boldin Jr.         =  -0.32      158  |   -0.15 1807 |   -0.17 1845 |  -12.15 2567 |  Stonehill
1867  Cameron Grant             =  -0.32      220  |   +0.50 1077 |   -0.82 2549 |   -5.52 2065 |  UNC Greensboro
1868  Michael Eley              =  -0.32      158  |   -1.12 2778 |   +0.80  689 |  -18.90 2893 |  Prairie View
1869  Jeremy Lorenz             =  -0.32      258  |   +0.36 1228 |   -0.68 2412 |   +0.60 1520 |  St. Thomas (MN)
1870  Jaylen Colon              =  -0.32      262  |   -0.08 1726 |   -0.24 1924 |   -1.30 1695 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Jordan Pickett            =  -0.32      204  |   -0.50 2217 |   +0.18 1390 |   -8.99 2363 |  SIUE
1872  Kaan Onat                 =  -0.32      151  |   -0.38 2082 |   +0.06 1543 |   +0.37 1550 |  UT Martin
1873  Cole McCormick            =  -0.32      159  |   -0.19 1855 |   -0.14 1794 |   -9.69 2419 |  Central Ark.
1874  Amire Robinson            =  -0.32       76  |   +0.08 1537 |   -0.41 2142 |   -5.66 2078 |  Oral Roberts
1875  Thomas Zorbas             =  -0.33       80  |   -0.09 1736 |   -0.24 1922 |   -7.25 2204 |  Oral Roberts
1876  Elliot Tulip              =  -0.33      108  |   +0.08 1532 |   -0.41 2146 |   -3.08 1867 |  Southern Miss.
1877  Jon Mani                  =  -0.33      193  |   -0.59 2295 |   +0.26 1290 |   -5.90 2089 |  UNC Greensboro
1878  Jacob Beccles             =  -0.33      133  |   -0.18 1847 |   -0.15 1816 |   +0.73 1511 |  Cornell
1879  Anthony Parker            =  -0.34      205  |   -0.62 2326 |   +0.29 1258 |   -5.62 2073 |  Delaware St.
1880  TJ Johnson                =  -0.34      265  |   +0.01 1615 |   -0.35 2072 |   -0.63 1643 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Tristan Vukotic           =  -0.34       65  |   -0.10 1746 |   -0.24 1926 |   -4.39 1965 |  Rice
1882  Tayeshaun Smith           =  -0.34      102  |   -0.14 1798 |   -0.20 1875 |   -9.12 2375 |  Western Caro.
1883  Charles Johnston          =  -0.34      208  |   +1.05  592 |   -1.39 2954 |   +2.78 1301 |  Furman
1884  Chris Uwayo Jr            =  -0.34       72  |   -0.32 1996 |   -0.02 1649 |   -4.46 1969 |  UTRGV
1885  Zyree Collins             =  -0.34      213  |   -0.75 2470 |   +0.41 1108 |   -7.68 2251 |  Austin Peay
1886  Luke Susko                =  -0.34      128  |   +0.10 1517 |   -0.44 2174 |   -1.09 1679 |  Southern Ill.
1887  Caleb Hollenbeck          =  -0.34      170  |   +0.69  890 |   -1.03 2740 |   +2.20 1362 |  Tennessee Tech
1888  Gustav Knudsen            =  -0.34      269  |   -0.98 2681 |   +0.64  837 |   +2.23 1357 |  San Francisco
1889  Rashaad Williams          =  -0.34      171  |   -0.38 2071 |   +0.03 1579 |   -0.71 1653 |  Ga. Southern
1890  Malek Gomma               =  -0.34      125  |   -0.46 2173 |   +0.12 1475 |   +0.64 1517 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Levi Valdo                =  -0.35      148  |   +0.18 1442 |   -0.52 2266 |   -8.45 2315 |  UNI
1892  Malik Ferguson            =  -0.35      145  |   -0.55 2258 |   +0.21 1349 |  -20.98 2964 |  Southern U.
1893  Saliou Niang              =  -0.35      232  |   +0.08 1542 |   -0.42 2160 |  +11.66  640 |  LSU
1894  Peter Kramer              =  -0.35      115  |   +0.41 1174 |   -0.76 2490 |   -2.14 1776 |  Lehigh
1895  Miguel Allen              =  -0.35       72  |   -0.26 1944 |   -0.09 1740 |   -0.85 1664 |  Charlotte
1896  Gabriel Ferreira          =  -0.35      124  |   -1.36 2930 |   +1.01  500 |   -6.55 2144 |  Radford
1897  Felipe Minzer             =  -0.35      181  |   -0.83 2564 |   +0.48 1016 |   -8.39 2311 |  Austin Peay
1898  Ethan Simmon              =  -0.35      115  |   -1.28 2883 |   +0.93  572 |   +2.09 1375 |  Stony Brook
1899  Dezdrick Lindsay          =  -0.36      138  |   +0.08 1539 |   -0.43 2170 |   -4.83 1990 |  Kansas St.
1900  Jason Singleton           =  -0.36      163  |   +0.36 1237 |   -0.71 2451 |   -5.23 2030 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Cole Certa                =  -0.36      278  |   +0.13 1481 |   -0.49 2232 |   +0.05 1577 |  Clemson
1902  Kota Suttle Jr.           =  -0.36      108  |   -0.51 2224 |   +0.16 1423 |   -2.90 1849 |  UNLV
1903  Aaron Clark               =  -0.36      202  |   +0.13 1488 |   -0.48 2224 |   -4.74 1984 |  Little Rock
1904  Jared Taylor              =  -0.36      117  |   -1.66 3050 |   +1.30  324 |  -10.62 2482 |  Nicholls
1905  Brandon McCreesh          =  -0.36      216  |   -0.82 2547 |   +0.46 1049 |  -12.79 2606 |  UIW
1906  Tate McCubbin             =  -0.36      154  |   +1.32  427 |   -1.68 3070 |   -5.49 2062 |  UNI
1907  Chance Puryear            =  -0.36      161  |   -0.17 1837 |   -0.19 1867 |   -2.24 1786 |  Indiana St.
1908  Elías Pálsson             =  -0.36       77  |   +0.07 1552 |   -0.44 2173 |  -13.34 2636 |  Detroit Mercy
1909  Malik Olafioye            =  -0.36      122  |   -0.35 2027 |   -0.02 1652 |  -10.21 2455 |  Chicago St.
1910  Amari McCottry            =  -0.36      233  |   -1.25 2851 |   +0.88  611 |   -0.68 1649 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Deuce Jones               =  -0.36      209  |   +0.50 1076 |   -0.87 2581 |   +1.39 1448 |  UAB
1912  Jeremiah Jenkins          =  -0.37      276  |   -0.41 2122 |   +0.05 1560 |   -2.51 1813 |  Brown
1913  Desmond Bellot Jr         =  -0.37       77  |   -1.26 2864 |   +0.89  603 |   -1.60 1724 |  Fordham
1914  Yuto Yamanouchi-Williams  =  -0.37      120  |   -0.40 2101 |   +0.03 1585 |  -10.34 2461 |  Southern Ind.
1915  JoJo Wallace              =  -0.37      129  |   +0.52 1056 |   -0.89 2609 |   -2.71 1836 |  Sacred Heart
1916  KJ Torbert                =  -0.37       86  |   +1.09  570 |   -1.46 2990 |   -3.62 1913 |  Bowling Green
1917  Sasha Savkov              =  -0.37      206  |   -0.20 1872 |   -0.17 1842 |   +1.10 1479 |  UT Martin
1918  Malik Messina-Moore       =  -0.37      211  |   +0.95  675 |   -1.32 2920 |   -1.20 1688 |  Illinois St.
1919  Christian Doerr           =  -0.37      192  |   -0.33 1999 |   -0.05 1689 |   +3.56 1224 |  Towson
1920  Cameron Ward              =  -0.37      146  |   +0.45 1144 |   -0.82 2543 |   +7.69  914 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Alessandro Perotti        =  -0.37      136  |   -0.98 2680 |   +0.60  877 |   -4.98 2002 |  USC Upstate
1922  Christian Williams        =  -0.37      159  |   +0.68  909 |   -1.05 2757 |   -1.69 1733 |  Cal St. Fullerton
1923  Sir Mohammed              =  -0.37       89  |   -0.50 2218 |   +0.13 1460 |   -6.70 2159 |  Penn
1924  Brice Dessert             =  -0.38      162  |   -0.26 1942 |   -0.12 1779 |  +10.49  720 |  LSU
1925  Jaden Winston             =  -0.38      200  |   -0.61 2314 |   +0.23 1320 |   +3.57 1223 |  Pacific
1926  Dayton Williams           =  -0.38       77  |   -0.44 2156 |   +0.07 1530 |   -0.53 1635 |  Loyola Chicago
1927  Demarion Burch            =  -0.38       70  |   -0.01 1648 |   -0.36 2092 |  -10.41 2467 |  Illinois St.
1928  Baboucarr Njie            =  -0.38      137  |   -0.79 2516 |   +0.41 1111 |   -1.82 1748 |  Temple
1929  Keshawn Fisher            =  -0.38      235  |   +0.97  663 |   -1.35 2929 |   -7.08 2187 |  Winthrop
1930  Rickey Bradley            =  -0.38      253  |   -0.50 2213 |   +0.12 1469 |   -0.81 1660 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Ryan Sabol                =  -0.39       72  |   -0.14 1797 |   -0.24 1928 |   +4.93 1108 |  Providence
1932  Joshua Obiora             =  -0.39      214  |   +0.22 1391 |   -0.61 2345 |   -5.39 2050 |  Delaware St.
1933  Tristan Thompson          =  -0.39      209  |   -1.40 2944 |   +1.01  499 |   -9.83 2434 |  Coastal Carolina
1934  Jonas Boulefaa            =  -0.39      100  |   +0.45 1138 |   -0.84 2557 |   +5.41 1063 |  Murray St.
1935  Ty Davis                  =  -0.39      179  |   +1.34  418 |   -1.73 3087 |   -1.50 1708 |  Samford
1936  Justin Moore              =  -0.39      230  |   -0.65 2365 |   +0.26 1293 |   -7.13 2194 |  Hofstra
1937  Linus Holmstrom           =  -0.39      144  |   +0.23 1381 |   -0.61 2354 |   -7.47 2232 |  Youngstown St.
1938  Caleb Jones               =  -0.39      237  |   +2.18  115 |   -2.57 3192 |   -9.13 2376 |  Queens (NC)
1939  Jeremiah Johnson          =  -0.39       86  |   -0.16 1825 |   -0.23 1913 |   -0.96 1673 |  Tulsa
1940  Josh Ojianwuna            =  -0.39      103  |   +0.49 1091 |   -0.88 2595 |   +4.81 1119 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Elijah Saunders           =  -0.39       98  |   -0.38 2069 |   -0.02 1651 |   -0.41 1624 |  Providence
1942  Brooklyn Hicks            =  -0.39      145  |   -0.58 2279 |   +0.18 1387 |   -4.73 1981 |  CSUN
1943  Jalen Lyn                 =  -0.39      158  |   -0.01 1647 |   -0.38 2108 |   -6.17 2111 |  Little Rock
1944  Rene D'Amelio             =  -0.39      105  |   -0.53 2238 |   +0.14 1454 |   -5.98 2096 |  California Baptist
1945  Patrick Tivnan Jr.        =  -0.39      117  |   -0.28 1965 |   -0.11 1771 |   -1.69 1734 |  Dartmouth
1946  Sean Stewart              =  -0.39       67  |   +0.19 1423 |   -0.59 2327 |   +4.86 1116 |  Oregon
1947  Justin Redmond            =  -0.40      200  |   -0.02 1658 |   -0.37 2104 |   -8.67 2333 |  West Ga.
1948  Antoine Arnett            =  -0.40       66  |   -0.72 2434 |   +0.32 1221 |   -4.27 1958 |  IU Indy
1949  Raúl Villar               =  -0.40      177  |   +0.26 1349 |   -0.65 2388 |   -7.27 2206 |  Elon
1950  Kingston McKoy            =  -0.40      150  |   -0.94 2647 |   +0.54  951 |   -4.01 1942 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Stephaun Walker           =  -0.40      190  |   -0.50 2211 |   +0.10 1491 |   -0.67 1648 |  Alabama A&M
1952  Elidjah Savane            =  -0.40      199  |   -1.20 2832 |   +0.80  687 |   -2.81 1845 |  Ga. Southern
1953  Timotej Malovec           =  -0.40      130  |   +0.15 1467 |   -0.56 2299 |   -6.11 2107 |  Kansas St.
1954  Mikey Williams            =  -0.40       98  |   -1.49 2988 |   +1.09  447 |   -7.61 2246 |  Sacramento St.
1955  Yakhya Diop               =  -0.40      152  |   -0.96 2664 |   +0.55  937 |   -5.79 2083 |  Mount St. Mary's
1956  Julen Iturbe              =  -0.40      241  |   +0.09 1523 |   -0.50 2235 |   -1.31 1696 |  American
1957  Jamar Livingston          =  -0.41       96  |   -0.73 2444 |   +0.33 1215 |   -8.31 2304 |  Youngstown St.
1958  Binael Basil              =  -0.41       99  |   -0.80 2532 |   +0.40 1132 |  -11.66 2550 |  A&M-Corpus Christi
1959  Isaiah Abraham            =  -0.41      210  |   +0.15 1465 |   -0.56 2306 |   -2.55 1817 |  Kansas St.
1960  Elijah Brooks             =  -0.41      131  |   -0.07 1715 |   -0.34 2054 |   -4.39 1964 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Ian Imegwu                =  -0.41       74  |   -0.24 1920 |   -0.17 1841 |   -2.65 1829 |  Cornell
1962  Makai Kvamme              =  -0.41      267  |   +0.43 1155 |   -0.84 2561 |   -4.78 1985 |  Western Ill.
1963  Jalen Kampen              =  -0.41      150  |   +0.31 1290 |   -0.72 2457 |   -5.92 2091 |  Central Mich.
1964  Kaiden Bailey             =  -0.41       93  |   +0.18 1433 |   -0.59 2333 |   +8.25  885 |  Georgia Tech
1965  Josiah Johnson            =  -0.41      121  |   -0.64 2357 |   +0.23 1322 |   -4.96 2000 |  UC Irvine
1966  Ray Adams                 =  -0.41      105  |   +0.41 1182 |   -0.82 2542 |   +6.18 1014 |  Seattle U
1967  Caden Bell                =  -0.41      120  |   -0.28 1967 |   -0.13 1785 |   -8.13 2284 |  UTRGV
1968  Jaden Newell              =  -0.41       87  |   +0.52 1062 |   -0.93 2647 |  -16.48 2789 |  Jacksonville
1969  Davis Kern                =  -0.42      204  |   +0.29 1305 |   -0.71 2442 |   -0.64 1646 |  South Dakota St.
1970  Drew Steffe               =  -0.42      213  |   -0.10 1747 |   -0.32 2032 |   -9.28 2392 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Peyton Heiss              =  -0.42      158  |   -0.70 2414 |   +0.28 1264 |   -1.79 1742 |  IU Indy
1972  Josiah LeGree             =  -0.42      125  |   +0.59  986 |   -1.01 2718 |   -3.52 1903 |  UTSA
1973  Gabe Cupps                =  -0.42      194  |   -0.08 1720 |   -0.34 2070 |   +2.24 1356 |  UIC
1974  Chase Cormier             =  -0.42      154  |   -0.16 1816 |   -0.27 1961 |   -4.50 1972 |  The Citadel
1975  Ross Candelino            =  -0.42      229  |   +0.60  973 |   -1.02 2736 |   -1.51 1711 |  Fresno St.
1976  O'Marion Harvey           =  -0.42       99  |   +0.35 1249 |   -0.78 2507 |  -12.98 2621 |  Monmouth
1977  Chancellor Perkins        =  -0.42       82  |   -0.16 1823 |   -0.26 1955 |   -7.31 2211 |  Grambling
1978  David Bolden              =  -0.42      355  |   -0.64 2363 |   +0.22 1331 |   -9.26 2390 |  NJIT
1979  Trey Brown                =  -0.43      170  |   -1.51 2996 |   +1.08  452 |  -10.39 2463 |  N.C. Central
1980  Christian Green           =  -0.43      137  |   -0.70 2407 |   +0.27 1282 |   -2.69 1834 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Amar Hot                  =  -0.43      101  |   +0.45 1134 |   -0.88 2593 |  -11.52 2538 |  East Texas A&M
1982  Cam McDaniels             =  -0.43      158  |   +0.03 1594 |   -0.47 2205 |   +6.08 1022 |  UTEP
1983  Filip Brankovic           =  -0.43       90  |   -0.75 2468 |   +0.32 1223 |   +3.99 1191 |  High Point
1984  Tim Hall Jr.              =  -0.43      113  |   -0.91 2624 |   +0.48 1025 |   -9.46 2403 |  West Florida
1985  Isaac Dye                 =  -0.43      174  |   +0.53 1050 |   -0.96 2673 |   -3.76 1924 |  Abilene Christian
1986  JaVar Daniel              =  -0.43       68  |   -0.49 2195 |   +0.05 1552 |   -4.70 1978 |  Tarleton St.
1987  Jovani Ruff               =  -0.44      115  |   -1.01 2707 |   +0.57  917 |   +2.06 1378 |  California
1988  Rodrigo Farias            =  -0.44      127  |   -0.33 2007 |   -0.10 1761 |   -6.96 2183 |  West Florida
1989  Quinn Costello            =  -0.44      209  |   +0.48 1101 |   -0.92 2633 |   +1.14 1477 |  Michigan
1990  Zaxton King               =  -0.44       94  |   -0.58 2291 |   +0.15 1442 |   -2.59 1823 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Kerrington Kiel           =  -0.44      223  |   +0.27 1333 |   -0.71 2441 |   -5.87 2088 |  Troy
1992  Jordyn Buchanan           =  -0.44      137  |   -0.45 2162 |   +0.01 1618 |   -1.16 1684 |  East Carolina
1993  Emondrek Erkins-Ford      =  -0.44      136  |   -0.01 1638 |   -0.44 2175 |   -3.85 1932 |  Western Ky.
1994  Alec Anigbata             =  -0.44      196  |   -1.29 2886 |   +0.84  648 |   -0.05 1589 |  Utah
1995  Melvin Bell Jr.           =  -0.45      221  |   -0.12 1768 |   -0.33 2046 |   -7.45 2229 |  North Dakota St.
1996  Gabrielius Jokubauskas    =  -0.45      129  |   +0.35 1245 |   -0.80 2529 |   -8.58 2329 |  Northern Ky.
1997  Ethan Marten-Coney        =  -0.45       67  |   -0.53 2237 |   +0.08 1518 |  -14.80 2724 |  Bucknell
1998  Edir Ortiz                =  -0.45      146  |   +0.21 1396 |   -0.66 2395 |   -2.56 1821 |  Purdue Fort Wayne
1999  Camarion Bead             =  -0.45       75  |   -0.23 1907 |   -0.22 1909 |  -13.34 2637 |  Central Ark.
2000  Nehemiah Reedus           =  -0.45      107  |   -0.87 2599 |   +0.42 1102 |   -9.75 2422 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Max Langenfeld            =  -0.46      230  |   +0.34 1255 |   -0.80 2528 |   -3.23 1876 |  Evansville
2002  David Thomas              =  -0.46      250  |   +0.43 1156 |   -0.89 2606 |   +1.57 1425 |  Georgia St.
2003  Samuel Dada               =  -0.46      109  |   +0.71  877 |   -1.17 2836 |   -9.05 2369 |  Western Caro.
2004  Jeremiah Quigley          =  -0.46      260  |   -0.29 1974 |   -0.17 1847 |   -2.53 1816 |  Binghamton
2005  Kam Martin                =  -0.46      193  |   -0.55 2259 |   +0.09 1500 |   -8.09 2281 |  Denver
2006  Stephen Williams          =  -0.46      218  |   +0.77  822 |   -1.23 2867 |   -0.34 1616 |  South Alabama
2007  CJ Happy                  =  -0.46       90  |   -0.91 2621 |   +0.44 1070 |   -2.66 1830 |  Princeton
2008  Eddrin Bronson            =  -0.47      147  |   -0.89 2605 |   +0.42 1095 |   -0.81 1661 |  The Citadel
2009  Brandon Rechsteiner       =  -0.47      262  |   -0.03 1668 |   -0.44 2177 |   -3.80 1927 |  Kansas St.
2010  Trey Campbell             =  -0.47      239  |   -0.52 2226 |   +0.05 1559 |   -0.00 1585 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Noah Williams             =  -0.47      158  |   -1.46 2975 |   +0.99  516 |   -4.57 1974 |  Bradley
2012  Ruey Ruey                 =  -0.47      189  |   -0.27 1957 |   -0.20 1877 |   -7.19 2197 |  Niagara
2013  Huascar Cuevas            =  -0.47       66  |   -0.93 2634 |   +0.46 1052 |   -2.46 1808 |  FIU
2014  Joshua Osayanrhion        =  -0.47       68  |   -0.16 1821 |   -0.31 2019 |  -13.59 2659 |  Queens (NC)
2015  Aiden Disu                =  -0.47      171  |   -1.05 2742 |   +0.57  910 |   -3.04 1862 |  Iona
2016  Eze Wali                  =  -0.48      183  |   -0.19 1861 |   -0.29 1987 |   -7.54 2237 |  West Florida
2017  Cameron Elwer             =  -0.48      156  |   +0.74  848 |   -1.22 2858 |   +3.48 1229 |  Furman
2018  Drew Haffner              =  -0.48       99  |   +0.27 1337 |   -0.75 2481 |   -5.61 2071 |  Abilene Christian
2019  Cutter Sisk               =  -0.48      157  |   +0.39 1194 |   -0.88 2585 |   -7.61 2247 |  Wofford
2020  Roddy Gayle Jr.           =  -0.48      196  |   -0.28 1968 |   -0.20 1882 |   -0.41 1625 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Danilo Jovanovich         =  -0.48      234  |   +0.07 1557 |   -0.55 2295 |  -12.98 2620 |  Milwaukee
2022  Nasir Mann                =  -0.48      312  |   +1.78  226 |   -2.27 3171 |   -7.48 2233 |  Queens (NC)
2023  Aidan Losiewicz           =  -0.48       97  |   -0.14 1803 |   -0.34 2069 |   -9.46 2402 |  New Haven
2024  MJ Thomas                 =  -0.49      104  |   +0.33 1274 |   -0.81 2536 |   -2.80 1844 |  UNLV
2025  Jayden Cooper             =  -0.49      140  |   -1.47 2981 |   +0.99  520 |   -5.14 2018 |  ETSU
2026  Bradey Henige             =  -0.49      171  |   +0.66  920 |   -1.15 2822 |   -2.74 1839 |  Fresno St.
2027  Gio Sanford               =  -0.49      126  |   -0.61 2310 |   +0.12 1471 |  -13.18 2630 |  Southeastern La.
2028  TJ Coulter                =  -0.49      104  |   +0.20 1415 |   -0.69 2417 |   +3.13 1263 |  Nevada
2029  Darryl Simmons II         =  -0.49       87  |   -0.17 1831 |   -0.32 2036 |   +3.24 1253 |  Villanova
2030  Alexander Lesburt Jr.     =  -0.49      241  |   -0.39 2090 |   -0.10 1760 |   -4.20 1951 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Alier Maluk               =  -0.49       78  |   -0.39 2094 |   -0.10 1759 |   -6.66 2154 |  McNeese
2032  Jack Payne                =  -0.49      215  |   -0.50 2204 |   +0.01 1625 |   -8.86 2352 |  Long Beach St.
2033  Brian Amuneke             =  -0.49      190  |   +1.09  571 |   -1.58 3032 |   -1.47 1707 |  Fresno St.
2034  Nikola Janicic            =  -0.49      110  |   -0.20 1867 |   -0.29 1995 |   -0.81 1662 |  UT Martin
2035  Mac Wrecke                =  -0.50       70  |   -1.45 2965 |   +0.95  561 |  -13.84 2675 |  Green Bay
2036  Anthony Gause             =  -0.50       86  |   -0.14 1789 |   -0.36 2093 |  -22.94 3032 |  Prairie View
2037  Trevor Frank              =  -0.50       64  |   -0.75 2471 |   +0.25 1298 |  -11.86 2555 |  Portland St.
2038  Jasraj Gill               =  -0.50      225  |   -0.16 1815 |   -0.35 2071 |   -3.27 1880 |  Lafayette
2039  Tiernan Stynes            =  -0.50      134  |   +0.37 1213 |   -0.88 2588 |   -3.07 1866 |  Cal St. Fullerton
2040  James Morrow              =  -0.51      121  |   -0.17 1830 |   -0.34 2067 |  -13.42 2645 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Ali Diouf                 =  -0.51       84  |   +0.27 1336 |   -0.78 2508 |   -8.99 2362 |  Quinnipiac
2042  Shamiere Green            =  -0.51      202  |   -0.90 2618 |   +0.39 1140 |   -7.13 2192 |  Lindenwood
2043  Abdou Toure               =  -0.51       91  |   -0.05 1685 |   -0.47 2204 |   +7.17  940 |  Arkansas
2044  Larry Hughes II           =  -0.51      122  |   -0.73 2440 |   +0.21 1336 |   -8.86 2351 |  Sacramento St.
2045  Bennett Basich            =  -0.51      125  |   -0.99 2696 |   +0.48 1018 |   -3.52 1904 |  NIU
2046  Stef van Bussel           =  -0.51      150  |   +0.56 1014 |   -1.07 2773 |   -2.75 1840 |  South Dakota
2047  Alex Kazanecki            =  -0.51       84  |   -0.33 2004 |   -0.18 1854 |   -6.21 2112 |  Delaware
2048  Khani Rooths              =  -0.51      173  |   -0.77 2487 |   +0.25 1301 |   +3.05 1272 |  Oklahoma
2049  Andy Sigiscar             =  -0.51      129  |   -0.75 2469 |   +0.24 1315 |   +1.24 1464 |  LMU (CA)
2050  Kilian Brockhoff          =  -0.52       91  |   -0.22 1889 |   -0.30 2006 |   -3.00 1858 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Matheo Coffi              =  -0.52      267  |   -0.38 2080 |   -0.14 1799 |   -8.70 2336 |  NJIT
2052  David Simon               =  -0.52      119  |   -0.21 1882 |   -0.32 2027 |  -13.52 2654 |  West Ga.
2053  Donovan Oday              =  -0.53      265  |   +0.98  651 |   -1.50 3008 |   -4.73 1982 |  Troy
2054  Jordyn Kee                =  -0.53       92  |   -0.79 2519 |   +0.26 1285 |   -6.55 2143 |  Radford
2055  Desmond Williams          =  -0.53       87  |   -0.45 2163 |   -0.08 1729 |   -1.61 1727 |  South Alabama
2056  John Squire               =  -0.53      198  |   -0.96 2667 |   +0.43 1079 |   -1.09 1678 |  New Hampshire
2057  Kwame Evans Jr.           =  -0.53      176  |   -0.98 2682 |   +0.45 1058 |   +1.82 1402 |  Villanova
2058  Daniel Rouzan             =  -0.53      137  |   +0.22 1386 |   -0.75 2484 |  -14.19 2691 |  Bethune-Cookman
2059  Anthony Ruffolo           =  -0.53      266  |   -0.28 1969 |   -0.25 1936 |   -2.51 1812 |  Charleston So.
2060  Justin Burns              =  -0.53      126  |   -0.46 2167 |   -0.08 1728 |   +0.54 1527 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Adam Oumiddoch            =  -0.53      112  |   +0.42 1163 |   -0.96 2670 |   +4.38 1156 |  Villanova
2062  Connor Dow                =  -0.53       87  |   +0.05 1571 |   -0.59 2325 |   -7.41 2222 |  Oral Roberts
2063  Teshaun Steele            =  -0.53      237  |   -1.32 2911 |   +0.79  701 |   -6.61 2149 |  New Haven
2064  Mason Jones               =  -0.54      181  |   -0.94 2645 |   +0.40 1121 |   -9.49 2407 |  Ball St.
2065  Aidan Braccia             =  -0.54       78  |   -0.05 1695 |   -0.48 2225 |   -0.69 1651 |  San Francisco
2066  Jadin Collins-Roberts     =  -0.54      205  |   -0.77 2490 |   +0.23 1326 |   -2.15 1777 |  Marist
2067  Thomas Batties II         =  -0.54      220  |   -1.17 2813 |   +0.63  847 |   -6.38 2130 |  Harvard
2068  Jordan Clark              =  -0.54      147  |   -0.79 2524 |   +0.25 1307 |  -13.09 2626 |  Montana
2069  Liam McChesney            =  -0.55      160  |   +0.52 1051 |   -1.07 2772 |   -6.77 2164 |  Manhattan
2070  Demari Williams           =  -0.55       74  |   +0.20 1419 |   -0.74 2478 |   -3.95 1938 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Damone King               =  -0.55      158  |   -0.75 2462 |   +0.20 1366 |   -6.79 2168 |  Eastern Ky.
2072  Dragos Lungu              =  -0.55      194  |   +0.42 1162 |   -0.97 2688 |   -1.65 1730 |  Fresno St.
2073  Erik Taylor               =  -0.55      137  |   +0.18 1435 |   -0.73 2469 |  -10.01 2445 |  Presbyterian
2074  Rashund Washington Jr     =  -0.56      221  |   -0.25 1932 |   -0.31 2020 |   +2.16 1365 |  UIC
2075  Bryson Wheatfall          =  -0.56       80  |   -0.89 2608 |   +0.33 1216 |  -12.48 2589 |  A&M-Corpus Christi
2076  Jordan Brathwaite         =  -0.56      238  |   -0.65 2367 |   +0.09 1506 |   -6.03 2100 |  Yale
2077  Aaron Gutman              =  -0.56      189  |   -0.58 2283 |   +0.02 1601 |   -4.84 1991 |  Evansville
2078  Zoumana Traore            =  -0.56      196  |   -2.22 3153 |   +1.66  192 |   -7.05 2185 |  New Haven
2079  Nick Coval                =  -0.56       96  |   -1.31 2901 |   +0.75  733 |   +3.32 1242 |  Davidson
2080  Farouk Muntari            =  -0.57       84  |   -1.52 3002 |   +0.96  552 |   -5.35 2045 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Japhet Moupadele          =  -0.57      119  |   -0.72 2435 |   +0.15 1433 |   -9.78 2425 |  Youngstown St.
2082  Luke Hunger               =  -0.57      162  |   +0.81  799 |   -1.38 2945 |   +3.65 1219 |  Boston College
2083  Isaac Taveras             =  -0.57      255  |   -1.98 3126 |   +1.41  275 |   -3.91 1936 |  Southern Miss.
2084  Trey Boyd III             =  -0.57       80  |   -0.53 2236 |   -0.05 1687 |  -12.44 2587 |  Hofstra
2085  Adante’ Holiman           =  -0.57      193  |   +0.53 1039 |   -1.11 2797 |   +3.67 1218 |  Old Dominion
2086  DaCory Porter             =  -0.57       64  |   +0.25 1360 |   -0.82 2547 |   -2.12 1773 |  Eastern Mich.
2087  Brock Vice                =  -0.57      177  |   +0.67  914 |   -1.24 2872 |   -5.65 2076 |  Kansas St.
2088  Kelvin Amoako             =  -0.58      160  |   -0.21 1879 |   -0.37 2098 |   -7.62 2248 |  Youngstown St.
2089  Kedrick Curtis            =  -0.58      178  |   +1.82  212 |   -2.39 3181 |   -4.79 1986 |  Sacred Heart
2090  Isaiah Manning            =  -0.58      135  |   -0.68 2394 |   +0.10 1488 |   -8.55 2326 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Neo Avdalas               =  -0.58      100  |   -0.15 1808 |   -0.43 2165 |   +2.32 1349 |  North Carolina
2092  Jaylan Ouwinga            =  -0.58      255  |   -0.78 2509 |   +0.21 1355 |   -3.29 1883 |  Toledo
2093  Isaiah Coleman            =  -0.58      159  |   +0.57 1009 |   -1.14 2820 |   -0.43 1627 |  UTSA
2094  Jameel Brown              =  -0.58      116  |   -1.32 2909 |   +0.74  742 |   -3.85 1931 |  Delaware
2095  Sebastian Robinson        =  -0.58      117  |   +0.90  719 |   -1.48 3000 |  -12.23 2570 |  A&M-Corpus Christi
2096  Jaiun Simon               =  -0.58       94  |   -0.64 2349 |   +0.05 1549 |   +3.45 1231 |  Dayton
2097  Parker Seithel            =  -0.58       79  |   -0.67 2383 |   +0.09 1504 |  -11.64 2547 |  Lindenwood
2098  Alex Harper               =  -0.58      124  |   -0.03 1669 |   -0.55 2294 |   -5.21 2028 |  Charleston So.
2099  Luka Skoric               =  -0.58      107  |   -0.69 2404 |   +0.11 1483 |   +3.00 1279 |  San Diego St.
2100  PHOENIX.WOODSON           =  -0.58       82  |   -0.18 1851 |   -0.40 2133 |   -7.41 2223 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Joe Sayler                =  -0.58      235  |   +0.27 1327 |   -0.86 2576 |   -0.71 1654 |  South Dakota St.
2102  Quinn Gibson              =  -0.59      152  |   +0.53 1048 |   -1.11 2803 |   -2.38 1796 |  Cornell
2103  Fredy-Salam Sylla         =  -0.59      160  |   -0.42 2131 |   -0.17 1837 |   -9.45 2400 |  Southern Ind.
2104  Jordan Stiemke            =  -0.59      279  |   +0.23 1373 |   -0.82 2546 |   -4.33 1962 |  Jacksonville St.
2105  Osiris Grady              =  -0.59      101  |   -1.01 2708 |   +0.42 1099 |   -9.50 2409 |  Sacramento St.
2106  Semaj Carter              =  -0.59       70  |   -0.33 1997 |   -0.26 1957 |  -15.47 2751 |  Montana
2107  Landon Williams           =  -0.59      174  |   -0.04 1674 |   -0.55 2296 |   -6.22 2114 |  Dartmouth
2108  Nas Hart                  =  -0.60      179  |   -0.38 2079 |   -0.22 1897 |   -3.58 1911 |  Quinnipiac
2109  Bryan Ndjonga             =  -0.60      172  |   -0.48 2190 |   -0.12 1776 |   +0.67 1515 |  Stony Brook
2110  Kayden Allen              =  -0.60      116  |   -0.07 1708 |   -0.53 2278 |   +2.58 1324 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Ogbe Uagboe               =  -0.60       95  |   -0.59 2293 |   -0.01 1646 |  -10.48 2471 |  Cleveland St.
2112  Spence Wewe               =  -0.60      117  |   -0.34 2016 |   -0.26 1954 |   -9.27 2391 |  Hofstra
2113  Yaniel Rivera             =  -0.60      176  |   -0.85 2581 |   +0.25 1303 |   -5.46 2059 |  Abilene Christian
2114  Seth Amunrud              =  -0.60       73  |   -0.92 2629 |   +0.32 1227 |   -4.38 1963 |  Montana St.
2115  Nes Emeneke               =  -0.60       85  |   -0.41 2117 |   -0.19 1866 |   -7.39 2219 |  UC Irvine
2116  Ryan Agarwal              =  -0.60      192  |   -0.70 2408 |   +0.09 1496 |   -1.03 1676 |  Loyola Chicago
2117  Mathis Courbon            =  -0.61      101  |   -1.01 2714 |   +0.41 1115 |   +5.87 1033 |  Murray St.
2118  Da'Mori Lytch             =  -0.61      137  |   -0.00 1631 |   -0.61 2348 |   -3.65 1917 |  App State
2119  Demar Burton              =  -0.61       94  |   -0.06 1705 |   -0.55 2289 |  -24.87 3083 |  Eastern Ill.
2120  Novak Manojlovic          =  -0.61      118  |   -0.57 2272 |   -0.04 1683 |   -9.80 2429 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Jordan Gabriel            =  -0.61      158  |   -0.27 1958 |   -0.34 2059 |   -2.76 1841 |  Marist
2122  Noah Treadwell            =  -0.61      172  |   -0.70 2405 |   +0.08 1511 |   -7.41 2225 |  South Carolina St.
2123  Marcus Banks              =  -0.62      180  |   -0.54 2253 |   -0.07 1727 |   -3.96 1939 |  The Citadel
2124  Zion Stanford             =  -0.62      266  |   -0.51 2220 |   -0.11 1766 |   +2.41 1343 |  Towson
2125  Kenyata Carbon            =  -0.62       88  |   +0.77  828 |   -1.39 2953 |   -9.65 2416 |  Morehead St.
2126  Jalik Dunkley             =  -0.62      177  |   -0.04 1672 |   -0.58 2322 |  -12.37 2582 |  Robert Morris
2127  Manasseh Stackhouse       =  -0.62      159  |   +0.28 1317 |   -0.90 2624 |   -3.00 1857 |  IU Indy
2128  Cole Kirouac              =  -0.62      107  |   -0.79 2521 |   +0.17 1414 |   +2.65 1313 |  Georgia Tech
2129  AJ Abrams                 =  -0.63      134  |   -0.36 2043 |   -0.27 1964 |  -22.67 3025 |  Mississippi Val.
2130  Jamari Piercy             =  -0.63      132  |   -1.46 2977 |   +0.84  652 |  -17.32 2832 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Troy Henderson            =  -0.63      100  |   -0.38 2073 |   -0.25 1937 |   +3.21 1255 |  Tennessee
2132  David Simonovic           =  -0.63      191  |   +0.20 1412 |   -0.83 2554 |   -4.48 1970 |  Drexel
2133  Stevie Elam               =  -0.63      154  |   +0.13 1478 |   -0.77 2494 |   +3.42 1233 |  Miami (OH)
2134  Preston Vandermyde        =  -0.63      115  |   -0.13 1787 |   -0.50 2238 |  -17.45 2836 |  Utah Tech
2135  PJ Farmer                 =  -0.64      133  |   +1.02  616 |   -1.65 3057 |   -9.86 2435 |  Southeast Mo. St.
2136  Alex Godley               =  -0.64      171  |   +0.63  942 |   -1.27 2890 |   -9.87 2436 |  West Florida
2137  Andrew Alia               =  -0.64      217  |   +0.38 1209 |   -1.02 2729 |   -2.13 1775 |  Drake
2138  Timo George               =  -0.64      187  |   -0.28 1971 |   -0.36 2078 |   -6.49 2138 |  Portland
2139  Brannon Martinsen         =  -0.64       89  |   -1.02 2720 |   +0.38 1158 |   +1.75 1409 |  San Diego
2140  Austin Ball               =  -0.64      125  |   -0.75 2467 |   +0.11 1482 |   -7.96 2269 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Duran Parish              =  -0.64       67  |   -1.26 2865 |   +0.62  858 |  -24.00 3055 |  Southern U.
2142  Bradyn Hubbard            =  -0.64      148  |   +0.63  944 |   -1.28 2897 |   -6.32 2123 |  Little Rock
2143  Nate Malosa               =  -0.65      152  |   -1.27 2872 |   +0.62  851 |  -14.72 2720 |  Milwaukee
2144  Afan Trnka                =  -0.65      204  |   -0.68 2387 |   +0.03 1591 |   -9.80 2428 |  Southern Ind.
2145  Isaiah Kalala             =  -0.65       78  |   -1.08 2760 |   +0.43 1081 |   -7.74 2253 |  Longwood
2146  Najimi George             =  -0.65       82  |   -0.37 2061 |   -0.29 1989 |   -5.03 2010 |  Samford
2147  Zion Sensley              =  -0.65      257  |   -0.16 1826 |   -0.49 2231 |   +1.85 1400 |  LMU (CA)
2148  Torrey Brooks Jr          =  -0.66      141  |   -0.41 2115 |   -0.25 1938 |  -12.50 2590 |  Monmouth
2149  Eric Mejia                =  -0.66       68  |   -0.56 2261 |   -0.11 1762 |   -5.32 2041 |  Fairfield
2150  Trey Lewis                =  -0.66      174  |   -0.03 1666 |   -0.64 2370 |  -11.20 2515 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Josiah Sabino             =  -0.66      268  |   -0.19 1859 |   -0.47 2214 |   -6.86 2172 |  Manhattan
2152  Jae'Coby Osborne          =  -0.67      214  |   -0.68 2390 |   +0.01 1616 |   -7.11 2190 |  New Mexico St.
2153  Jacob Taylor              =  -0.67      233  |   -1.29 2887 |   +0.62  852 |   -3.59 1912 |  Charleston So.
2154  Victor Valdes             =  -0.67      183  |   +0.05 1578 |   -0.72 2454 |   +3.80 1208 |  Georgia Tech
2155  Evan Haywood              =  -0.67      210  |   +0.44 1149 |   -1.11 2798 |   -2.44 1806 |  Pepperdine
2156  Jamarion Batemon          =  -0.67      193  |   -0.35 2030 |   -0.32 2033 |   +8.09  889 |  Iowa St.
2157  Sano Rutatika             =  -0.67      171  |   +0.43 1158 |   -1.10 2792 |   -9.34 2395 |  West Florida
2158  Jonathan Sanderson        =  -0.67      140  |   -0.22 1890 |   -0.46 2198 |   +2.57 1326 |  Notre Dame
2159  Daniil Glazkov            =  -0.68       95  |   -1.16 2804 |   +0.48 1020 |   -7.58 2243 |  Vermont
2160  Demetrius Lilley          =  -0.68      217  |   +0.09 1518 |   -0.77 2501 |   -2.24 1785 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Armonii Benjamin          =  -0.68       78  |   -0.63 2327 |   -0.05 1696 |  -26.14 3107 |  Southern U.
2162  Kaiden Myers              =  -0.68       74  |   -0.30 1983 |   -0.38 2105 |   -6.01 2098 |  Rice
2163  Travis Perry              =  -0.68      110  |   -0.42 2124 |   -0.26 1958 |   +2.66 1312 |  Dayton
2164  AJ Rodriguez              =  -0.69      129  |   -0.87 2594 |   +0.18 1396 |  -21.72 2987 |  Wagner
2165  Lucas Hobin               =  -0.69      243  |   +0.71  872 |   -1.40 2956 |   -3.81 1929 |  Air Force
2166  Pharrel Payne             =  -0.69      230  |   -0.04 1683 |   -0.64 2379 |   +1.02 1487 |  Maryland
2167  Jacob Huggins             =  -0.69      129  |   -0.25 1933 |   -0.44 2188 |   -3.47 1901 |  Princeton
2168  Jack Smiley               =  -0.69      236  |   -0.37 2063 |   -0.33 2044 |   -3.37 1891 |  Belmont
2169  Robbie Long III           =  -0.70      127  |   -0.75 2461 |   +0.05 1557 |  -11.38 2526 |  Loyola Maryland
2170  Trevor Best               =  -0.70      228  |   -0.66 2373 |   -0.04 1677 |   +0.01 1580 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Aidan Able                =  -0.70      258  |   -0.70 2413 |   +0.01 1627 |  -10.84 2495 |  UMBC
2172  Brendan Martin            =  -0.70       67  |   -0.96 2669 |   +0.26 1284 |   -7.20 2200 |  Air Force
2173  Ethan Griffin             =  -0.70      111  |   -0.85 2580 |   +0.15 1429 |  -24.09 3058 |  Alcorn
2174  Maksim Brnovic            =  -0.70      119  |   +0.06 1563 |   -0.76 2491 |   +6.17 1016 |  Arizona
2175  Riley Massey              =  -0.70      241  |   -0.54 2248 |   -0.16 1831 |   -7.44 2227 |  North Dakota St.
2176  Dhani Miller              =  -0.70      158  |   -0.88 2603 |   +0.18 1393 |   -6.53 2141 |  Kent St.
2177  JaJuan Nicholls           =  -0.70      142  |   -0.98 2686 |   +0.28 1269 |  -14.63 2716 |  Southern Utah
2178  Ryan Abelman              =  -0.71      195  |   +0.98  650 |   -1.69 3074 |  -11.88 2558 |  Northern Ariz.
2179  Noah Shelby               =  -0.71      195  |   -0.03 1667 |   -0.68 2411 |   +0.54 1529 |  UT Arlington
2180  Alton Hamilton IV         =  -0.71      194  |   -1.12 2779 |   +0.41 1106 |  -14.27 2698 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Lincoln Goodwin           =  -0.71      191  |   +1.19  507 |   -1.90 3119 |   +0.92 1497 |  Kansas City
2182  Matthew Hampton           =  -0.71      254  |   -0.27 1946 |   -0.44 2186 |   +0.53 1530 |  Chattanooga
2183  Jordi Rodriguez-Stegemeij =  -0.71       71  |   -0.44 2149 |   -0.27 1968 |   -1.72 1736 |  Charlotte
2184  Ty Tabales                =  -0.71      155  |   -0.64 2354 |   -0.07 1719 |   -5.92 2092 |  Bryant
2185  Kyle Marshall             =  -0.71      117  |   -0.68 2389 |   -0.03 1676 |  -15.38 2747 |  Bucknell
2186  Ralfs Rudusans            =  -0.71      100  |   -0.89 2607 |   +0.18 1400 |   -7.22 2201 |  Lehigh
2187  Ayuba Bryant Jr.          =  -0.71      178  |   -0.77 2484 |   +0.05 1554 |   -9.66 2418 |  North Florida
2188  DJ Shine                  =  -0.71      231  |   -0.40 2104 |   -0.32 2023 |   -8.07 2277 |  West Florida
2189  Will Lovings-Watts        =  -0.72      234  |   +0.36 1235 |   -1.08 2776 |  -11.16 2510 |  Chicago St.
2190  Justin Houser             =  -0.72      134  |   -0.05 1684 |   -0.67 2403 |   -6.83 2169 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Sam Donald                =  -0.72      267  |   +0.88  738 |   -1.59 3037 |  -11.56 2542 |  Bellarmine
2192  Jacob Furphy              =  -0.72       94  |   +0.06 1565 |   -0.78 2505 |   +0.22 1562 |  Boston College
2193  Isaiah Carroll            =  -0.72       78  |   -0.62 2323 |   -0.10 1755 |   -8.18 2290 |  Penn
2194  Chad Moodie               =  -0.72      185  |   -0.17 1839 |   -0.55 2291 |   -2.99 1854 |  App State
2195  Edouard Benoit            =  -0.72      180  |   +0.51 1071 |   -1.23 2863 |   -3.66 1918 |  Lehigh
2196  Clayton Jewell            =  -0.72       93  |   -0.49 2194 |   -0.23 1918 |  -13.93 2678 |  Southeast Mo. St.
2197  Joey Hart                 =  -0.72       66  |   -0.53 2239 |   -0.19 1864 |  -17.18 2823 |  Ball St.
2198  Hassan Koureissi          =  -0.72      160  |   -1.28 2873 |   +0.56  933 |   -0.52 1632 |  Fordham
2199  Adrame Diongue            =  -0.72      112  |   -0.68 2396 |   -0.04 1679 |  -10.05 2448 |  New Mexico St.
2200  Cam Ryans                 =  -0.72      149  |   -0.13 1777 |   -0.60 2338 |  -10.46 2469 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Ben Brown                 =  -0.73      126  |   -0.97 2673 |   +0.24 1314 |   -1.59 1722 |  Dartmouth
2202  Samuel Obenjo             =  -0.73      180  |   -1.04 2737 |   +0.32 1226 |  -14.26 2695 |  Robert Morris
2203  Jackson Paveletzke        =  -0.73      232  |   +0.17 1446 |   -0.90 2620 |   +0.26 1560 |  Ohio
2204  Rashawn Inglemon          =  -0.73      255  |   +0.98  654 |   -1.70 3081 |   -4.59 1975 |  Campbell
2205  Ryan Tolliver             =  -0.73      125  |   -0.75 2459 |   +0.02 1602 |  -12.16 2568 |  Northern Ky.
2206  Oliver Kullamäe           =  -0.73      116  |   +0.13 1490 |   -0.86 2568 |   -0.32 1612 |  San Jose St.
2207  Christian Henry           =  -0.73      144  |   -0.64 2351 |   -0.09 1750 |   -6.72 2161 |  Kent St.
2208  Jayden Williams           =  -0.73      176  |   -0.27 1955 |   -0.46 2202 |   -4.22 1954 |  Ga. Southern
2209  Jaxon Richardson          =  -0.73      139  |   +0.17 1447 |   -0.91 2625 |   -0.26 1609 |  Alabama
2210  Ray Cuevas                =  -0.73      182  |   -2.00 3132 |   +1.27  339 |   -5.18 2021 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Aaron Womack III          =  -0.74      124  |   -1.02 2723 |   +0.29 1259 |  -14.83 2726 |  Milwaukee
2212  Tim Walker                =  -0.74      158  |   -1.17 2819 |   +0.44 1076 |   -8.14 2286 |  New Haven
2213  Mambourou Mara            =  -0.74      139  |   -0.28 1970 |   -0.45 2194 |   +3.18 1258 |  Houston Christian
2214  Trevor Roe                =  -0.74      245  |   -0.25 1929 |   -0.49 2233 |  -10.96 2496 |  Le Moyne
2215  Dalton Scantlebury        =  -0.74      102  |   -0.20 1873 |   -0.54 2284 |   -5.50 2063 |  Penn
2216  Jalen Haynes              =  -0.74      100  |   -0.77 2486 |   +0.03 1589 |   +0.35 1554 |  Dayton
2217  Bo Aldridge               =  -0.74      171  |   +0.01 1614 |   -0.75 2485 |  -10.11 2451 |  East Texas A&M
2218  Eli Wilborn               =  -0.74      119  |   -1.12 2782 |   +0.38 1155 |   -6.73 2162 |  Merrimack
2219  Rickey Ballard            =  -0.74      198  |   +0.55 1034 |   -1.29 2901 |   -8.75 2342 |  Queens (NC)
2220  Junseok Yeo               =  -0.74      225  |   -1.72 3063 |   +0.98  531 |   +6.78  962 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Leif Moeller              =  -0.74      224  |   -0.59 2297 |   -0.16 1819 |   +3.22 1254 |  UTEP
2222  Colby Garland             =  -0.74      220  |   -0.56 2263 |   -0.18 1855 |   +1.49 1437 |  Georgia Tech
2223  Jacob Zhu                 =  -0.74      123  |   +0.49 1092 |   -1.24 2869 |  -10.16 2452 |  Western Caro.
2224  Dusan Eric                =  -0.75       77  |   -0.87 2596 |   +0.12 1465 |  -10.75 2489 |  Manhattan
2225  Charles Barnes            =  -0.75      146  |   -0.07 1709 |   -0.68 2410 |   -7.76 2256 |  UNC Greensboro
2226  Treysen Eaglestaff        =  -0.75      142  |   +0.47 1119 |   -1.21 2849 |   -6.44 2134 |  UC San Diego
2227  Kevin Kearney             =  -0.75      117  |   -0.13 1786 |   -0.61 2353 |  -11.27 2520 |  Manhattan
2228  Junior Sileu              =  -0.75       72  |   -0.77 2491 |   +0.02 1604 |  -16.09 2774 |  Nicholls
2229  Mason Abittan             =  -0.75      184  |   +0.84  766 |   -1.59 3036 |  -13.61 2660 |  Weber St.
2230  Julius Clark              =  -0.75       66  |   -0.97 2677 |   +0.22 1334 |  -14.21 2692 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Anthony Thompson          =  -0.75      171  |   -0.64 2352 |   -0.11 1773 |   +5.51 1058 |  Ohio St.
2232  Samuel Mbingazo           =  -0.75      100  |   -0.14 1793 |   -0.62 2358 |  -16.54 2791 |  Jacksonville
2233  Josiah Lawson             =  -0.76      135  |   -0.46 2172 |   -0.30 2000 |   -3.01 1859 |  Howard
2234  Brock Felder              =  -0.76       73  |   +0.95  672 |   -1.71 3082 |  -16.16 2778 |  Weber St.
2235  Ryan Curry                =  -0.76      283  |   -0.40 2107 |   -0.36 2081 |   -5.18 2022 |  Army West Point
2236  Jake Blackburn            =  -0.76      107  |   -0.62 2325 |   -0.14 1792 |   -5.29 2038 |  Binghamton
2237  Noah Pagotto              =  -0.76      249  |   -0.36 2048 |   -0.40 2138 |   -7.53 2236 |  Northern Ky.
2238  Jace Posey                =  -0.76      153  |   +0.20 1413 |   -0.96 2674 |   -7.34 2215 |  UTRGV
2239  Lucius Gibson-Savadel     =  -0.76      196  |   -0.93 2637 |   +0.17 1415 |  -19.96 2932 |  UMES
2240  Brandin Cummings          =  -0.76      118  |   +0.20 1410 |   -0.97 2682 |   -3.90 1935 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Hassan Washington         =  -0.76       95  |   -0.63 2336 |   -0.13 1788 |   -7.91 2267 |  Grambling
2242  Cameron Love              =  -0.76       78  |   +0.21 1403 |   -0.98 2689 |   -3.63 1915 |  Kansas City
2243  Aleix Sempere             =  -0.76      128  |   -0.74 2448 |   -0.03 1669 |   -9.09 2373 |  West Ga.
2244  Colt Langdon              =  -0.77       87  |   -0.49 2197 |   -0.28 1970 |   -2.78 1842 |  Marshall
2245  Anthony Smith lll         =  -0.77      233  |   +1.30  443 |   -2.07 3149 |   -8.30 2303 |  Winthrop
2246  Cbo Newton                =  -0.77      103  |   -0.17 1829 |   -0.60 2342 |   -7.28 2209 |  Tennessee Tech
2247  Gasper Skorjanc           =  -0.77      194  |   -1.76 3075 |   +0.99  515 |   -9.49 2408 |  East Texas A&M
2248  Bukky Oboye               =  -0.77      139  |   +0.36 1233 |   -1.13 2814 |   +2.40 1345 |  Auburn
2249  Trey Patterson            =  -0.77      164  |   -0.97 2671 |   +0.19 1373 |  -11.53 2539 |  Saint Peter's
2250  Roger Fabrega Urpina      =  -0.77      224  |   +0.50 1086 |   -1.27 2891 |   -2.67 1832 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Ore Odutayo               =  -0.78      224  |   -0.48 2187 |   -0.30 2003 |   -4.65 1976 |  Iona
2252  Dom Aekins                =  -0.78      194  |   -0.82 2545 |   +0.04 1576 |   -8.43 2312 |  Youngstown St.
2253  Keyon Kensie Jr.          =  -0.78       81  |   -0.20 1868 |   -0.58 2318 |   -3.81 1928 |  Nevada
2254  Jotham Nweke              =  -0.78       97  |   -0.13 1779 |   -0.65 2386 |   +0.60 1521 |  Old Dominion
2255  Qadir Martin              =  -0.78       99  |   -0.27 1949 |   -0.51 2260 |   -4.43 1968 |  Fairfield
2256  Mason Blackwood           =  -0.78       77  |   -0.47 2176 |   -0.32 2029 |   -3.05 1863 |  St. Bonaventure
2257  Abdou Yadd                =  -0.79       69  |   +0.25 1362 |   -1.04 2742 |  -11.91 2560 |  Sacred Heart
2258  Amar Amkou                =  -0.79      104  |   -1.28 2881 |   +0.50  997 |   -7.20 2199 |  North Texas
2259  Zack Parks                =  -0.79      188  |   -0.43 2146 |   -0.36 2082 |   -3.47 1899 |  North Dakota
2260  Owen Mackay               =  -0.79      185  |   -0.38 2072 |   -0.42 2151 |  -16.64 2798 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Steven Reynolds III       =  -0.80      117  |   -0.70 2412 |   -0.09 1752 |   -8.55 2327 |  California Baptist
2262  Leandro Gysel             =  -0.80      189  |   -0.98 2690 |   +0.19 1378 |  -11.48 2535 |  Le Moyne
2263  Evan Mahaffey             =  -0.80      202  |   -1.28 2879 |   +0.48 1015 |   +3.15 1260 |  Akron
2264  Matthew Zobrist           =  -0.80      103  |   -0.22 1892 |   -0.58 2321 |   -7.46 2231 |  Belmont
2265  Mathok Majok              =  -0.80       99  |   -0.14 1796 |   -0.66 2390 |   -8.89 2354 |  Charleston So.
2266  Tuscan Onuoha             =  -0.80       70  |   -0.87 2593 |   +0.07 1532 |  -23.39 3042 |  Florida A&M
2267  Ty-Laur Johnson           =  -0.80      142  |   -0.63 2343 |   -0.17 1843 |  -17.48 2838 |  Tennessee St.
2268  Will Davies               =  -0.80      270  |   +0.74  847 |   -1.55 3020 |   -3.45 1896 |  Vermont
2269  Jyi Dawkins               =  -0.81       91  |   -0.11 1764 |   -0.70 2424 |  -10.69 2487 |  Wofford
2270  JJ Kelly                  =  -0.81      181  |   -0.49 2193 |   -0.32 2038 |   -2.16 1778 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Isaac Ondekane            =  -0.81      141  |   +0.22 1394 |   -1.03 2738 |  -12.57 2594 |  Omaha
2272  Dayton Forsythe           =  -0.81       86  |   -0.70 2419 |   -0.11 1767 |   -0.08 1593 |  Oklahoma
2273  Samson Reilly             =  -0.81      154  |   +1.27  463 |   -2.08 3150 |   -7.37 2217 |  Sacred Heart
2274  Kameron Tinsley           =  -0.81      204  |   -0.10 1750 |   -0.71 2449 |   -2.68 1833 |  IU Indy
2275  Xavier Booker             =  -0.81      115  |   -0.42 2128 |   -0.40 2130 |   +3.70 1216 |  UCLA
2276  Deuce Drake               =  -0.82       99  |   +0.38 1208 |   -1.20 2843 |   -6.63 2152 |  Temple
2277  ND Okafor                 =  -0.82      130  |   -1.32 2905 |   +0.50  989 |   +0.94 1491 |  Mississippi St.
2278  Jahki Howard              =  -0.82      138  |   +0.68  906 |   -1.50 3004 |   -8.92 2360 |  LIU
2279  Ace Talbert               =  -0.82      142  |   -0.74 2447 |   -0.08 1733 |  -14.05 2684 |  Gardner-Webb
2280  Cam Gillus                =  -0.82      241  |   -1.37 2936 |   +0.55  940 |   -2.99 1855 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Karmani Gregory           =  -0.82      237  |   -0.76 2475 |   -0.06 1710 |   -2.70 1835 |  Indiana St.
2282  Cameron Hiatt             =  -0.82      177  |   -0.02 1655 |   -0.80 2533 |   -7.13 2191 |  Dartmouth
2283  Mooda Gittens             =  -0.82       70  |   +0.86  749 |   -1.68 3072 |  -12.90 2614 |  Sacred Heart
2284  Christian Jones           =  -0.83      109  |   -0.34 2012 |   -0.49 2230 |  -11.45 2530 |  Long Beach St.
2285  Jael Martin               =  -0.83      129  |   -0.05 1686 |   -0.78 2509 |   -8.23 2297 |  CSUN
2286  Gus Etchison              =  -0.83      201  |   +0.15 1471 |   -0.98 2690 |   -3.62 1914 |  IU Indy
2287  All Wright                =  -0.83      243  |   +0.08 1536 |   -0.91 2626 |   +1.24 1463 |  LMU (CA)
2288  Anderson Diaz             =  -0.83      141  |   -0.22 1888 |   -0.61 2350 |   -1.75 1739 |  Alabama
2289  Evan Morton               =  -0.83      159  |   +0.09 1525 |   -0.92 2635 |  -12.86 2612 |  UMBC
2290  Lionel Larvadain          =  -0.83      102  |   -1.23 2845 |   +0.40 1130 |  -23.86 3051 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Duor Duor                 =  -0.83      127  |   -0.95 2659 |   +0.12 1473 |  -11.64 2546 |  N.C. Central
2292  Karon Boyd                =  -0.83      274  |   -0.38 2089 |   -0.45 2189 |   -8.55 2324 |  Mercer
2293  Cheick Sylla              =  -0.83       75  |   -0.47 2183 |   -0.36 2085 |   -4.27 1957 |  Massachusetts
2294  Max Iversen               =  -0.84      269  |   +0.59  984 |   -1.43 2974 |   -7.67 2249 |  North Dakota St.
2295  Chace Watley              =  -0.84      274  |   +0.43 1159 |   -1.26 2887 |   -7.41 2224 |  Wofford
2296  Jeremiah Evans            =  -0.84       78  |   -0.93 2640 |   +0.09 1497 |  -16.34 2785 |  Louisiana
2297  DJ Hubbard                =  -0.84      220  |   -1.03 2727 |   +0.19 1375 |   -4.22 1955 |  Charleston So.
2298  Jalen StClair             =  -0.84      111  |   -0.54 2246 |   -0.30 2009 |   -7.28 2207 |  Delaware St.
2299  Lureon Walker             =  -0.84       66  |   -0.63 2335 |   -0.21 1890 |  -18.83 2891 |  Monmouth
2300  Pedro Santos              =  -0.84      129  |   -0.62 2324 |   -0.22 1904 |   -9.94 2441 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Ethan Sage                =  -0.84      126  |   +0.05 1580 |   -0.89 2604 |   -4.99 2004 |  Belmont
2302  Nic Codie                 =  -0.85       96  |   -1.67 3051 |   +0.82  669 |   +0.40 1547 |  SMU
2303  Max Garcia-Plata          =  -0.85       95  |   -0.63 2345 |   -0.21 1892 |  -18.04 2857 |  UIW
2304  Jack Collins              =  -0.85      225  |   -0.99 2695 |   +0.14 1443 |  -14.21 2693 |  Monmouth
2305  EESHER.SINGH.SARAI        =  -0.85       99  |   +0.38 1204 |   -1.23 2868 |  -15.21 2742 |  Winthrop
2306  Cristian Sanon            =  -0.86      168  |   -0.71 2429 |   -0.14 1803 |  -11.47 2533 |  N.C. Central
2307  Jaylen Curry              =  -0.86      222  |   -0.79 2525 |   -0.07 1712 |   +4.87 1114 |  Virginia Tech
2308  Mike White                =  -0.87      137  |   -0.12 1766 |   -0.75 2482 |  -18.72 2887 |  ULM
2309  Nicholas Errica           =  -0.87       72  |   -0.58 2287 |   -0.29 1982 |  -11.58 2543 |  Charleston So.
2310  Marcus Whitlock           =  -0.87      168  |   +0.43 1161 |   -1.29 2908 |   -4.43 1967 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Colby Duggan              =  -0.87      174  |   -0.90 2615 |   +0.03 1590 |   +4.14 1178 |  Boston College
2312  Brady Shoulders           =  -0.87      248  |   +0.21 1402 |   -1.08 2779 |   -9.89 2438 |  Mercer
2313  Justin Menard             =  -0.87      181  |   +0.31 1292 |   -1.18 2838 |   -3.46 1898 |  Colorado St.
2314  Davis Molnar              =  -0.88       70  |   -1.75 3070 |   +0.87  622 |   -2.33 1795 |  Furman
2315  Thomas Ndong              =  -0.88       89  |   -0.36 2044 |   -0.52 2263 |   +3.29 1248 |  Saint Mary's (CA)
2316  Markus Pastorcic-Straun   =  -0.88      122  |   +0.10 1516 |   -0.97 2686 |   -5.47 2060 |  IU Indy
2317  Robert Davis Jr.          =  -0.88      197  |   +0.50 1078 |   -1.38 2949 |   -8.80 2347 |  Troy
2318  Isaiah Brown              =  -0.88       79  |   +0.15 1464 |   -1.04 2745 |  -17.23 2827 |  North Florida
2319  Akbar Waheed III          =  -0.88       70  |   -1.09 2761 |   +0.20 1357 |   -1.74 1737 |  St. Bonaventure
2320  Kai McGrew                =  -0.88       68  |   -0.95 2658 |   +0.06 1535 |  -14.70 2718 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Deke Thompson             =  -0.88      183  |   -1.16 2809 |   +0.28 1273 |  -11.56 2541 |  Omaha
2322  Javion Guy-King           =  -0.88       86  |   -0.97 2672 |   +0.08 1516 |  -10.66 2485 |  Ball St.
2323  Dylan Rowe                =  -0.89       91  |   +0.01 1618 |   -0.90 2615 |   -5.12 2016 |  Missouri St.
2324  Shay Stephens             =  -0.89      167  |   -0.50 2207 |   -0.39 2126 |   -7.13 2193 |  Western Ill.
2325  Alfredo Addesa            =  -0.89       77  |   -0.46 2169 |   -0.43 2169 |  -10.63 2484 |  Lehigh
2326  Dalen Davis               =  -0.89      120  |   -0.74 2456 |   -0.15 1810 |   -5.32 2040 |  Princeton
2327  Steele Venters            =  -0.90      183  |   +0.27 1334 |   -1.16 2831 |   +1.73 1410 |  Washington
2328  Jayden Hastings           =  -0.90       72  |   -0.75 2463 |   -0.15 1809 |   -1.14 1683 |  Cincinnati
2329  Justin Payne              =  -0.90       84  |   -0.50 2215 |   -0.39 2128 |  -17.66 2845 |  Morehead St.
2330  Elijah Hayeems            =  -0.90       84  |   -1.28 2880 |   +0.38 1151 |   -6.34 2126 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Derek Edmond              =  -0.90      260  |   -0.97 2675 |   +0.07 1526 |   -6.62 2150 |  USC Upstate
2332  Bencao Vungo              =  -0.90      277  |   -0.60 2304 |   -0.30 2002 |  -18.35 2870 |  Texas Southern
2333  McCaden Adams             =  -0.90      203  |   +0.11 1513 |   -1.01 2723 |   -9.55 2413 |  Long Beach St.
2334  Jaylin Craine             =  -0.91       85  |   -1.33 2912 |   +0.42 1098 |  -26.76 3116 |  Alcorn
2335  Ebenezer Ogoh             =  -0.91       72  |   -0.27 1950 |   -0.64 2376 |  -21.78 2988 |  UMES
2336  Louis Bond                =  -0.91      300  |   +0.53 1042 |   -1.44 2985 |   -3.97 1940 |  Northeastern
2337  Leopold Levillain         =  -0.91       67  |   -0.84 2567 |   -0.07 1725 |  -13.24 2634 |  New Mexico St.
2338  Samuele Miccoli           =  -0.91      240  |   -0.67 2379 |   -0.25 1932 |   -8.68 2335 |  Niagara
2339  Jeremy Nyakundi           =  -0.91       67  |   -0.41 2118 |   -0.50 2245 |  -31.09 3156 |  Ark.-Pine Bluff
2340  Jaxson Whitaker           =  -0.92      198  |   +1.18  509 |   -2.10 3153 |   -8.22 2295 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  EJ Mosley                 =  -0.92      188  |   -0.14 1794 |   -0.78 2510 |   -2.23 1784 |  Purdue Fort Wayne
2342  Doyel Cockrill III        =  -0.92      203  |   -0.62 2319 |   -0.30 2008 |  -10.01 2446 |  Nicholls
2343  Etienne Strothers         =  -0.92      157  |   -0.90 2614 |   -0.03 1666 |  -13.47 2650 |  Hampton
2344  Derek Goodman             =  -0.92      212  |   +0.28 1322 |   -1.20 2846 |  -11.17 2511 |  Mercer
2345  Azmar Abdullah            =  -0.92      237  |   -0.82 2548 |   -0.11 1763 |   -1.83 1749 |  Boston U.
2346  Tamaje Izuagbe            =  -0.93      123  |   +0.13 1484 |   -1.06 2762 |   -2.95 1853 |  Purdue Fort Wayne
2347  Clem Edomwonyin           =  -0.93      125  |   -0.49 2196 |   -0.44 2181 |   -8.30 2302 |  Drexel
2348  Kellen Hampton            =  -0.93       80  |   -0.41 2113 |   -0.52 2267 |   -7.38 2218 |  Hawaii
2349  Xander Alarie             =  -0.93      109  |   -1.82 3094 |   +0.88  614 |   -4.81 1988 |  Bradley
2350  Xavier Shegog             =  -0.94       76  |   -1.36 2929 |   +0.42 1093 |  -17.19 2826 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  William Kassi             =  -0.94      106  |   +0.53 1047 |   -1.47 2993 |  -22.25 3007 |  Oakland
2352  Hunter Te Ratana          =  -0.94      156  |   -1.04 2730 |   +0.09 1499 |  -16.93 2812 |  Mercyhurst
2353  Evan Ramsey               =  -0.94      134  |   -0.20 1874 |   -0.74 2477 |  -11.23 2519 |  Wofford
2354  Amani Lyles               =  -0.95       95  |   -0.72 2432 |   -0.23 1914 |   +2.09 1377 |  Cincinnati
2355  Thiago Sucatzky           =  -0.95      165  |   -0.04 1671 |   -0.91 2628 |  -19.73 2924 |  Stetson
2356  Jaiden Haynes             =  -0.95      228  |   -0.81 2537 |   -0.14 1795 |   -8.72 2339 |  Youngstown St.
2357  Mason Watkins             =  -0.95      200  |   -1.56 3017 |   +0.61  872 |  -11.38 2525 |  North Florida
2358  Lohan Stephane Djiya      =  -0.95      104  |   -0.94 2654 |   -0.01 1645 |  -17.62 2841 |  Chicago St.
2359  Aiden Derkack             =  -0.95      259  |   -0.51 2223 |   -0.44 2180 |   +3.94 1199 |  Dayton
2360  Ebo Wilson                =  -0.95       70  |   -0.71 2426 |   -0.25 1930 |  -23.00 3033 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Josh Smith                =  -0.96      120  |   -0.45 2165 |   -0.51 2246 |   -2.43 1804 |  Duquesne
2362  Josh Ibukunoluwa          =  -0.96       77  |   -1.33 2916 |   +0.37 1172 |   -9.57 2415 |  Bradley
2363  Aaron Bliss               =  -0.96       89  |   +0.09 1528 |   -1.05 2751 |  -20.56 2947 |  Utah Tech
2364  Makhai Valentine          =  -0.96      186  |   -0.85 2583 |   -0.11 1768 |   +5.17 1084 |  George Mason
2365  Ben Ndour                 =  -0.97      156  |   -1.44 2964 |   +0.47 1028 |  -19.72 2922 |  Florida A&M
2366  Regimantas Ciunys         =  -0.97       70  |   -0.80 2533 |   -0.16 1829 |  -21.28 2972 |  UMBC
2367  Julius King, Jr.          =  -0.97       70  |   -0.10 1757 |   -0.86 2577 |  -14.38 2703 |  West Florida
2368  Patrick McDonough         =  -0.97       76  |   -0.50 2209 |   -0.47 2209 |   -8.48 2318 |  Army West Point
2369  Alec Squires              =  -0.97      133  |   -0.63 2333 |   -0.34 2066 |   -3.22 1875 |  South Dakota St.
2370  Jaevian Alston            =  -0.97       81  |   -0.65 2371 |   -0.32 2022 |  -15.76 2761 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Ethan Greenberg           =  -0.97      135  |   +0.39 1202 |   -1.35 2936 |   -8.33 2309 |  Air Force
2372  Samu Adler                =  -0.97      166  |   -2.02 3135 |   +1.05  468 |   +4.35 1159 |  Butler
2373  Chase DeGraffenried       =  -0.97      117  |   -0.67 2381 |   -0.30 2007 |  -14.82 2725 |  Southern Utah
2374  Owen Larson               =  -0.97      262  |   -0.90 2617 |   -0.07 1721 |   -1.42 1703 |  Drake
2375  Corey Caulker             =  -0.98      197  |   -0.73 2443 |   -0.25 1933 |   -2.03 1764 |  FIU
2376  U-Mier Graham             =  -0.98      251  |   -0.82 2549 |   -0.16 1824 |   -6.36 2128 |  UAlbany
2377  Sentinel Moore            =  -0.98      152  |   -0.05 1687 |   -0.93 2648 |   -6.77 2165 |  Campbell
2378  Nathan Kirk               =  -0.98       83  |   -0.18 1842 |   -0.80 2532 |   -8.71 2337 |  Iona
2379  Leo Beath                 =  -0.98      181  |   +0.08 1544 |   -1.06 2759 |   -5.33 2043 |  UC San Diego
2380  Adrian Petkovic           =  -0.98       80  |   -1.10 2767 |   +0.12 1468 |   -8.47 2316 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Abdoulaye Fall            =  -0.98      185  |   -1.82 3096 |   +0.84  649 |   -7.32 2212 |  UAlbany
2382  Darius Kane               =  -0.98      155  |   -0.08 1723 |   -0.90 2622 |  -13.51 2652 |  N.C. Central
2383  Davis Bynum               =  -0.98      113  |   -0.60 2303 |   -0.38 2110 |  -22.38 3014 |  Prairie View
2384  Kaidon Rayfield           =  -0.98      122  |   -0.96 2665 |   -0.02 1661 |  -14.46 2706 |  Northern Colo.
2385  Zach Howell               =  -0.98      221  |   +0.67  912 |   -1.65 3058 |   -2.04 1765 |  Bowling Green
2386  Vukasin Todorovic         =  -0.98       70  |   -0.91 2625 |   -0.07 1722 |  -15.39 2748 |  Niagara
2387  Cameron Williams          =  -0.98       90  |   +0.23 1379 |   -1.21 2851 |  -11.10 2505 |  Kent St.
2388  Abdou Khadre Kébé         =  -0.99      225  |   -0.42 2129 |   -0.57 2310 |   -9.23 2388 |  Mount St. Mary's
2389  Isaiah Rogers             =  -1.00      129  |   -0.75 2465 |   -0.24 1927 |   +2.78 1302 |  Stanford
2390  Alex Bruskotter           =  -1.00      118  |   -0.86 2589 |   -0.14 1790 |  -15.64 2757 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Makhi Myles               =  -1.00       99  |   +0.55 1025 |   -1.55 3024 |  -20.88 2957 |  Stetson
2392  Peyton White              =  -1.00      172  |   -0.18 1843 |   -0.82 2545 |   +1.21 1466 |  Nevada
2393  Terry Coner Jr.           =  -1.00      220  |   -0.21 1885 |   -0.79 2521 |   -6.21 2113 |  California Baptist
2394  Kyle Grill                =  -1.00      124  |   -1.02 2721 |   +0.02 1600 |   -4.90 1995 |  Bradley
2395  Zach Matulu               =  -1.01      177  |   -0.13 1788 |   -0.88 2586 |   -6.79 2167 |  UAlbany
2396  Antoine Shannon           =  -1.01       90  |   -0.72 2433 |   -0.30 1998 |  -12.95 2616 |  Grambling
2397  Gavin Lowe                =  -1.02      198  |   -0.07 1716 |   -0.94 2658 |  -15.01 2732 |  Weber St.
2398  Jaylen Jones              =  -1.02      162  |   +0.32 1282 |   -1.33 2924 |  -14.37 2702 |  Bethune-Cookman
2399  Trevor Manhertz           =  -1.02      104  |   -0.21 1878 |   -0.81 2538 |   +5.18 1081 |  Indiana
2400  Tameron Ferguson          =  -1.02      239  |   -0.25 1931 |   -0.78 2506 |   +2.31 1350 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Ian Smikle                =  -1.02      116  |   +0.08 1540 |   -1.10 2793 |  -12.27 2572 |  UNI
2402  Sherman Weatherspoon IV   =  -1.03       73  |   -0.57 2273 |   -0.46 2199 |   -7.28 2208 |  Utah Valley
2403  Liam Koelsch              =  -1.03      111  |   -0.07 1718 |   -0.95 2668 |   -9.54 2411 |  Northeastern
2404  Cameron Wallace           =  -1.03      218  |   -0.17 1838 |   -0.86 2574 |   -5.62 2072 |  Southern Miss.
2405  T.J. Caldwell             =  -1.03      171  |   +0.25 1358 |   -1.28 2900 |   -2.40 1801 |  UAB
2406  Lance Carr                =  -1.03      202  |   -1.40 2946 |   +0.37 1177 |  -18.36 2871 |  ULM
2407  Robert Hinton             =  -1.03      215  |   +0.28 1316 |   -1.32 2919 |   -7.76 2258 |  Harvard
2408  Daylon Dickerson          =  -1.03      174  |   -0.40 2100 |   -0.64 2373 |  -10.17 2453 |  West Florida
2409  Fidel Rotta               =  -1.03      182  |   -0.33 2005 |   -0.71 2435 |  -10.56 2477 |  Niagara
2410  Ryder Bradley             =  -1.04      235  |   -0.17 1834 |   -0.87 2579 |  -17.97 2855 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Chris Komin               =  -1.04      210  |   +0.50 1085 |   -1.54 3016 |  -12.41 2584 |  Northern Ariz.
2412  Max Gaspa                 =  -1.04      164  |   -1.02 2719 |   -0.02 1657 |   -4.89 1994 |  Bradley
2413  Antonio Shannon           =  -1.04      154  |   -0.02 1657 |   -1.02 2734 |   -8.73 2341 |  Grambling
2414  Elijah Perkins            =  -1.04      114  |   -1.22 2839 |   +0.18 1399 |  -12.56 2592 |  Saint Peter's
2415  Clayton Mpiana            =  -1.04       94  |   -0.07 1707 |   -0.98 2693 |  -18.19 2862 |  Montana
2416  Tate Laczkowski           =  -1.04      195  |   -0.57 2270 |   -0.48 2217 |   -7.59 2245 |  Army West Point
2417  Jacob Hudson              =  -1.05       76  |   -1.32 2904 |   +0.27 1279 |  -28.56 3134 |  Gardner-Webb
2418  Noah Otshudi              =  -1.05      307  |   -1.12 2777 |   +0.07 1527 |   +0.39 1548 |  Marshall
2419  Grant Chamberlain         =  -1.05       74  |   -0.09 1735 |   -0.97 2681 |  -24.66 3075 |  ULM
2420  Landyn Colyer             =  -1.05      169  |   -1.17 2818 |   +0.12 1472 |   -5.44 2057 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Carmelo Adkins            =  -1.05      246  |   -0.70 2417 |   -0.35 2075 |   -3.77 1925 |  Rice
2422  MJ Russell                =  -1.05      145  |   -0.67 2386 |   -0.38 2112 |   -4.74 1983 |  SFA
2423  Marcus Wilson             =  -1.05      123  |   -0.63 2338 |   -0.42 2158 |  -10.69 2486 |  Sacramento St.
2424  Jeremiah Kwarteng         =  -1.05      162  |   -1.07 2752 |   +0.02 1599 |   -7.87 2261 |  Morgan St.
2425  DJ Daniel                 =  -1.06       91  |   -0.49 2200 |   -0.56 2307 |  -14.94 2730 |  Gardner-Webb
2426  Caleb Walker              =  -1.06      266  |   +0.47 1116 |   -1.52 3015 |   -5.20 2026 |  Air Force
2427  Caden Diggs               =  -1.06       99  |   -0.07 1717 |   -0.98 2698 |  -11.61 2545 |  Troy
2428  EJ Ryans                  =  -1.06      210  |   +0.48 1098 |   -1.54 3018 |   -2.56 1820 |  South Dakota St.
2429  Tarris Bouie              =  -1.06      100  |   -0.77 2493 |   -0.29 1986 |   -2.02 1763 |  Alabama
2430  Dayan Nessah              =  -1.06      172  |   -1.00 2697 |   -0.06 1711 |   -2.06 1767 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Jaquan Johnson            =  -1.06      149  |   -0.45 2160 |   -0.61 2355 |   +2.71 1306 |  Iowa St.
2432  Timeo Pons                =  -1.06      150  |   +0.33 1268 |   -1.40 2955 |   -7.59 2244 |  Abilene Christian
2433  Zion Wilburn              =  -1.06       73  |   -0.33 2009 |   -0.73 2465 |   -4.94 1999 |  Georgia St.
2434  Taj Glover                =  -1.06       69  |   -0.80 2530 |   -0.26 1956 |  -15.02 2733 |  Sacramento St.
2435  Brennan Miller            =  -1.06      174  |   -0.13 1780 |   -0.94 2654 |  -11.18 2513 |  SIUE
2436  Sebastian Hartmann        =  -1.07      166  |   -0.43 2141 |   -0.64 2372 |   -4.56 1973 |  Kansas City
2437  Jayden Thomas             =  -1.07      121  |   +0.64  941 |   -1.71 3084 |  -17.80 2851 |  UIW
2438  Ky Pernell                =  -1.07       81  |   +0.12 1498 |   -1.18 2841 |   +5.18 1082 |  Texas St.
2439  AJ Patterson              =  -1.07      115  |   -0.40 2105 |   -0.67 2404 |  -10.21 2454 |  Air Force
2440  Isaiah Dorceus            =  -1.08       92  |   -1.13 2788 |   +0.06 1545 |  -18.26 2864 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Victor Yimga Moukouri     =  -1.08      101  |   -0.18 1846 |   -0.90 2614 |   -9.54 2412 |  Abilene Christian
2442  BB.WASHINGTON             =  -1.08       85  |   +0.37 1224 |   -1.45 2986 |   -9.56 2414 |  FGCU
2443  Ozgur Cengiz              =  -1.08      111  |   -0.55 2257 |   -0.52 2269 |   -5.40 2053 |  Stony Brook
2444  Josh Scott                =  -1.08      182  |   -0.76 2482 |   -0.31 2021 |  -11.88 2557 |  Lipscomb
2445  Mikkel Tyne               =  -1.08      166  |   -0.43 2148 |   -0.64 2378 |  -10.48 2472 |  Buffalo
2446  Darius Livingston         =  -1.08      257  |   -0.92 2627 |   -0.17 1836 |  -13.50 2651 |  Robert Morris
2447  Dylan Sanders             =  -1.08      141  |   -0.11 1758 |   -0.98 2692 |  -16.92 2811 |  Southern Utah
2448  Matt Mbole                =  -1.08       78  |   -1.14 2793 |   +0.06 1546 |   -5.65 2075 |  UAB
2449  Tyler McKinley            =  -1.08      100  |   -1.02 2718 |   -0.07 1715 |   -3.15 1870 |  Charlotte
2450  Mason Nicholson           =  -1.09      101  |   -0.20 1869 |   -0.89 2602 |   -5.40 2052 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  SIMMMARTEN.SAADI          =  -1.09       93  |   +0.08 1538 |   -1.17 2835 |  -17.86 2853 |  Central Ark.
2452  Frank Oguche              =  -1.09      158  |   -0.06 1697 |   -1.03 2741 |   -2.32 1794 |  Charlotte
2453  Ryan Bewley               =  -1.09      125  |   -0.70 2421 |   -0.39 2121 |  -14.35 2701 |  LIU
2454  Bobby Montgomery Jr.      =  -1.09      184  |   -1.28 2878 |   +0.19 1382 |   -6.53 2140 |  Binghamton
2455  Ziyade Ndancky            =  -1.10      186  |   -0.65 2366 |   -0.45 2191 |  -18.08 2859 |  ULM
2456  Ousmane Ndour             =  -1.10      132  |   -0.41 2109 |   -0.70 2421 |   -6.69 2157 |  North Texas
2457  Narit Chotikavanic        =  -1.11      172  |   -0.47 2181 |   -0.64 2371 |   -2.80 1843 |  SFA
2458  Andrej Acimovic           =  -1.11      103  |   -0.40 2106 |   -0.71 2445 |   -5.44 2058 |  Missouri St.
2459  Jacob Hogarth             =  -1.11       93  |   -0.64 2362 |   -0.47 2207 |   -6.33 2125 |  James Madison
2460  Kam Sanders               =  -1.11      275  |   +0.71  870 |   -1.83 3109 |   -5.48 2061 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Mohamed Diakite           =  -1.12      221  |   +0.07 1548 |   -1.19 2842 |  -10.31 2458 |  East Texas A&M
2462  Christian Winborne        =  -1.12      154  |   -0.36 2060 |   -0.75 2486 |   -9.82 2431 |  Nicholls
2463  Tycen McDaniels           =  -1.12      130  |   -0.83 2562 |   -0.29 1988 |   -2.47 1810 |  UT Arlington
2464  Izaiah Day                =  -1.12      101  |   +0.49 1089 |   -1.61 3041 |  -16.83 2807 |  Morehead St.
2465  Tayeshawn Cunningham-Pemb =  -1.12      163  |   -0.41 2121 |   -0.71 2437 |   -6.62 2151 |  Quinnipiac
2466  Leo Ricketts              =  -1.12      191  |   -0.58 2281 |   -0.54 2285 |  -15.04 2735 |  Loyola Maryland
2467  Kevin de Kovachich        =  -1.12       82  |   -1.13 2789 |   +0.01 1611 |   -8.78 2345 |  Middle Tenn.
2468  Jalyke Gaines-Wyatt       =  -1.12      335  |   -0.02 1650 |   -1.11 2795 |   -5.56 2066 |  Southern Miss.
2469  Josiah Davis              =  -1.12      173  |   -0.87 2598 |   -0.25 1943 |   -8.31 2305 |  CSUN
2470  Carson Schwieger          =  -1.12      158  |   -0.79 2513 |   -0.33 2053 |   -2.81 1846 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Josiah Dotzler            =  -1.12      213  |   -0.00 1634 |   -1.12 2806 |   -3.55 1908 |  South Dakota
2472  Ismail Habib              =  -1.12      205  |   -0.46 2166 |   -0.67 2400 |  -13.53 2655 |  UIW
2473  Kyler D'Augustino         =  -1.12       97  |   -1.15 2799 |   +0.02 1597 |   -6.46 2136 |  Ohio
2474  Will Shortt               =  -1.13      144  |   -0.79 2515 |   -0.34 2060 |  -12.76 2604 |  Northern Ky.
2475  Jonny Jordan Jr.          =  -1.13      178  |   -0.94 2651 |   -0.19 1859 |  -11.46 2532 |  Omaha
2476  Grant Gondrezick II       =  -1.13       68  |   -0.14 1795 |   -0.99 2704 |  -14.54 2710 |  Jacksonville St.
2477  Tucker Anderson           =  -1.13      112  |   -0.76 2477 |   -0.37 2097 |  -13.98 2682 |  Central Ark.
2478  Jaylen Peterson           =  -1.13      226  |   -0.07 1712 |   -1.06 2765 |  -12.41 2585 |  Presbyterian
2479  Randall Pettus II         =  -1.13      207  |   -0.42 2133 |   -0.71 2439 |   -9.15 2378 |  Elon
2480  Gage Howard               =  -1.13      123  |   -0.79 2523 |   -0.34 2063 |  -15.67 2758 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Davee Flowers             =  -1.13      132  |   -0.24 1921 |   -0.89 2613 |  -12.76 2603 |  Western Ill.
2482  Miles Rose                =  -1.14      113  |   +1.26  468 |   -2.39 3182 |   -8.72 2340 |  UAlbany
2483  Alex Doyle                =  -1.14      132  |   -0.35 2029 |   -0.79 2517 |  -20.94 2961 |  Stetson
2484  Bryson Cokley             =  -1.14      188  |   +0.11 1500 |   -1.25 2879 |   -8.84 2350 |  Elon
2485  Ahmad Henderson II        =  -1.14      155  |   -1.54 3006 |   +0.40 1126 |   -0.78 1659 |  UIC
2486  Akira Jacobs              =  -1.14      191  |   +0.08 1533 |   -1.22 2857 |   -0.12 1599 |  Fordham
2487  Seth Hubbard              =  -1.14      186  |   -0.56 2264 |   -0.58 2319 |  -13.96 2679 |  Hampton
2488  Redd Thompson Jr.         =  -1.14      231  |   -0.14 1799 |   -1.00 2711 |   -9.19 2384 |  Mount St. Mary's
2489  Lucas Lueth               =  -1.15      237  |   -0.50 2216 |   -0.64 2377 |   -3.68 1919 |  Penn
2490  Cameron Brown             =  -1.15      104  |   -0.34 2024 |   -0.81 2535 |  -13.42 2646 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Alessio Calamita          =  -1.16      112  |   -0.75 2458 |   -0.41 2145 |   -7.51 2235 |  Indiana St.
2492  Trey Moss                 =  -1.16      168  |   +0.07 1555 |   -1.23 2864 |   -5.97 2094 |  La Salle
2493  DaJohn Craig              =  -1.16      109  |   -1.46 2976 |   +0.30 1242 |  -13.39 2642 |  Coastal Carolina
2494  Daivion Traylor           =  -1.16      169  |   -0.10 1751 |   -1.06 2764 |   -9.18 2383 |  Western Ill.
2495  Vophcy Prophete           =  -1.16      118  |   -0.51 2221 |   -0.65 2385 |  -15.53 2754 |  FDU
2496  JJ Chaikovsky             =  -1.16       80  |   -1.08 2759 |   -0.08 1734 |  -14.54 2711 |  Long Beach St.
2497  Devon Malcolm             =  -1.17      111  |   -2.64 3189 |   +1.47  252 |   -9.43 2397 |  UC Riverside
2498  Naas Cunningham           =  -1.17      222  |   -0.56 2260 |   -0.62 2357 |   -6.61 2148 |  Jacksonville St.
2499  Taj Walters               =  -1.17      130  |   -0.15 1811 |   -1.02 2737 |  -11.32 2522 |  Little Rock
2500  Dionte Neal               =  -1.18      214  |   -0.38 2075 |   -0.80 2527 |   -8.03 2275 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Maurice Vassel            =  -1.18       82  |   -0.79 2511 |   -0.39 2120 |  -19.38 2911 |  N.C. Central
2502  Vinny Sigona              =  -1.18      132  |   -0.60 2302 |   -0.58 2317 |  -16.64 2799 |  Canisius
2503  TJ.COPE                   =  -1.18      146  |   -0.59 2299 |   -0.59 2329 |   -8.09 2279 |  Tarleton St.
2504  Ja'Corey Robinson         =  -1.18      160  |   -1.80 3089 |   +0.62  860 |   -9.88 2437 |  Radford
2505  Assane Mbaye              =  -1.18       94  |   -1.00 2703 |   -0.18 1853 |  -23.46 3044 |  Florida A&M
2506  Collin Kuhl               =  -1.19      163  |   +0.56 1021 |   -1.74 3094 |  -20.78 2953 |  Stetson
2507  Brandon Stores Jr.        =  -1.19      229  |   -0.79 2517 |   -0.40 2132 |  -12.26 2571 |  NJIT
2508  Antoine Almuttar          =  -1.19      179  |   -0.26 1943 |   -0.93 2644 |  -12.30 2574 |  Northwestern St.
2509  Dionjahe Thomas           =  -1.19       88  |   -0.62 2322 |   -0.57 2311 |  -16.77 2804 |  Northwestern St.
2510  KJ Garris Jr              =  -1.19      217  |   -0.63 2347 |   -0.56 2300 |  -14.53 2709 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  JR Jacobs                 =  -1.19      201  |   -0.91 2620 |   -0.29 1985 |  -12.31 2576 |  FDU
2512  Rich Barron               =  -1.19      107  |   -1.07 2751 |   -0.12 1781 |  -11.23 2518 |  Toledo
2513  Wyatt Triestman           =  -1.19      121  |   -1.26 2863 |   +0.07 1529 |   -8.88 2353 |  Maine
2514  Nedas Cholevinskas        =  -1.19       72  |   -0.68 2393 |   -0.51 2259 |  -14.13 2688 |  Quinnipiac
2515  Julian Greer              =  -1.20       74  |   -0.57 2268 |   -0.63 2362 |  -32.43 3167 |  Southern U.
2516  Diego Roman               =  -1.20      203  |   -1.22 2843 |   +0.02 1595 |   -2.39 1798 |  South Alabama
2517  Jerry Guerrero            =  -1.20      121  |   +0.05 1572 |   -1.25 2881 |  -14.44 2705 |  Canisius
2518  Omer Suljanovic           =  -1.21       95  |   +0.09 1519 |   -1.30 2910 |   -5.05 2013 |  UC Davis
2519  Cole Scherer              =  -1.21      183  |   -1.06 2744 |   -0.15 1811 |  -16.42 2787 |  Eastern Wash.
2520  Jacoby Hill               =  -1.21      172  |   -1.21 2833 |   -0.00 1637 |   -0.23 1606 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Nasir Whitlock            =  -1.21      180  |   -0.85 2577 |   -0.36 2087 |   +2.20 1361 |  Georgia Tech
2522  Brandon Arnold            =  -1.21      103  |   -1.32 2907 |   +0.11 1484 |   -9.78 2426 |  Marist
2523  Jean Paul Ndong           =  -1.21      107  |   -1.08 2754 |   -0.14 1793 |  -15.27 2745 |  UMBC
2524  Isaiah Alexander          =  -1.22      195  |   -0.74 2451 |   -0.48 2220 |   -8.82 2349 |  West Florida
2525  Lenni Kunzewitsch         =  -1.22      168  |   +1.02  610 |   -2.24 3169 |   -3.53 1905 |  South Alabama
2526  Che Brogan                =  -1.22       65  |   -0.70 2415 |   -0.52 2261 |  -11.16 2509 |  Ohio
2527  Maguire Mitchell          =  -1.22      230  |   -1.48 2984 |   +0.26 1287 |   -4.17 1950 |  Indiana St.
2528  Stephen Osei              =  -1.22       87  |   -0.78 2507 |   -0.44 2176 |  -21.99 2999 |  Monmouth
2529  Ashton Walker             =  -1.22      198  |   -0.93 2638 |   -0.29 1991 |  -15.72 2760 |  Monmouth
2530  Ras Elijah Godbolt        =  -1.22      109  |   -1.23 2848 |   +0.01 1612 |  -16.13 2776 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  David Terrell Jr.         =  -1.22      174  |   -0.34 2017 |   -0.88 2596 |   +4.57 1140 |  SMU
2532  Duane Thompson            =  -1.22      213  |   -0.11 1762 |   -1.11 2800 |   -7.90 2265 |  Bryant
2533  Uchenna Amene             =  -1.22       70  |   -0.94 2652 |   -0.28 1980 |  -14.33 2700 |  Central Mich.
2534  Steven Solano             =  -1.22       71  |   -0.83 2565 |   -0.39 2122 |  -16.84 2808 |  Delaware
2535  Tyler Weaver              =  -1.23       78  |   -0.49 2199 |   -0.73 2471 |  -10.61 2481 |  Utah Valley
2536  Kjay Bradley              =  -1.23      203  |   -0.69 2399 |   -0.54 2287 |   -1.79 1743 |  CSU Bakersfield
2537  Jordan Briggs             =  -1.23      162  |   -0.97 2678 |   -0.26 1945 |  -18.26 2865 |  Detroit Mercy
2538  DeVontes Cobbs            =  -1.23       80  |   -0.25 1934 |   -0.98 2699 |   -7.44 2228 |  Alabama A&M
2539  Vince Dawson III          =  -1.23      179  |   +0.52 1052 |   -1.76 3098 |  -14.04 2683 |  Morehead St.
2540  Meechie White             =  -1.23      111  |   -0.85 2579 |   -0.38 2116 |   -7.55 2240 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Riley Fox                 =  -1.24      266  |   -0.73 2439 |   -0.51 2256 |   -5.97 2095 |  Yale
2542  Dre Kindell               =  -1.24      253  |   -0.11 1760 |   -1.13 2813 |   -2.17 1779 |  Drake
2543  Lucas Scroggins           =  -1.24      141  |   -0.58 2277 |   -0.67 2398 |   -2.58 1822 |  UIC
2544  Gavin Griffiths           =  -1.24      228  |   -0.36 2038 |   -0.89 2600 |   -4.71 1980 |  Temple
2545  Chris Lockett Jr.         =  -1.24      288  |   +0.11 1509 |   -1.35 2934 |   -5.25 2031 |  Jacksonville St.
2546  Christian Gibson          =  -1.24      183  |   +0.26 1347 |   -1.50 3005 |  -18.30 2866 |  Utah Tech
2547  Dylan Godfrey             =  -1.24      202  |   -0.04 1680 |   -1.20 2847 |   -5.26 2034 |  Binghamton
2548  Mateo Esmeraldo           =  -1.25      328  |   -0.15 1806 |   -1.10 2790 |  -10.84 2493 |  Lipscomb
2549  Ashton Williamson         =  -1.25      108  |   -0.72 2431 |   -0.53 2280 |   -9.10 2374 |  Purdue Fort Wayne
2550  Joao Panzo                =  -1.25       86  |   -1.50 2993 |   +0.25 1310 |  -10.22 2456 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Shia Francis              =  -1.26       76  |   +0.04 1587 |   -1.30 2911 |  -32.37 3165 |  Eastern Ill.
2552  Amir Lindsey              =  -1.26      223  |   -1.07 2750 |   -0.19 1872 |   +0.53 1532 |  Fordham
2553  Elijah Kelly              =  -1.26      153  |   -1.47 2980 |   +0.21 1343 |   -6.30 2122 |  Longwood
2554  Franck Emmou              =  -1.26      212  |   -0.96 2670 |   -0.30 1999 |   -3.90 1934 |  Tarleton St.
2555  Aleksander Pachucki       =  -1.26      331  |   +0.05 1576 |   -1.31 2915 |  -14.88 2728 |  Bucknell
2556  Roderick Williams Jr      =  -1.26      131  |   -0.55 2255 |   -0.71 2444 |   -6.95 2182 |  South Alabama
2557  Malek Archie              =  -1.26       95  |   -0.86 2586 |   -0.40 2139 |  -20.95 2962 |  Lindenwood
2558  De'Undrae Perteete        =  -1.26       92  |   -1.76 3073 |   +0.50  993 |  -10.62 2483 |  UC Riverside
2559  Bryce Eaton               =  -1.26      233  |   -2.30 3164 |   +1.04  480 |  -10.57 2480 |  Saint Peter's
2560  Jerrell Barron Jr.        =  -1.27       71  |   -0.63 2341 |   -0.63 2368 |   -8.49 2319 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Mike Price                =  -1.27      237  |   +0.28 1319 |   -1.55 3021 |  -13.64 2664 |  Chicago St.
2562  Jack Whitbourn            =  -1.27      186  |   -0.55 2254 |   -0.72 2456 |   -1.56 1716 |  Fordham
2563  Carey Booth               =  -1.27      240  |   +0.12 1497 |   -1.39 2952 |   -3.65 1916 |  Colorado St.
2564  Will Fowler               =  -1.28      125  |   -1.45 2968 |   +0.17 1409 |  -15.03 2734 |  Canisius
2565  Camaren Sparrow           =  -1.28      190  |   -1.68 3054 |   +0.40 1129 |  -18.75 2889 |  Coppin St.
2566  Yoda Oke                  =  -1.28      138  |   +0.26 1344 |   -1.54 3019 |  -14.49 2707 |  Sam Houston
2567  Darnez Slater             =  -1.28      100  |   -1.84 3099 |   +0.55  934 |  -11.54 2540 |  Montana St.
2568  Amir Taylor               =  -1.28      164  |   -0.95 2661 |   -0.33 2050 |   -3.45 1897 |  Kennesaw St.
2569  Dylan Faulkner            =  -1.28      229  |   +0.61  962 |   -1.90 3118 |   -2.12 1772 |  Clemson
2570  Anthony Finkley           =  -1.29      190  |   -0.52 2229 |   -0.77 2499 |   -5.66 2077 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Baasil Saunders           =  -1.29      149  |   -2.25 3158 |   +0.96  553 |  -20.39 2943 |  Coppin St.
2572  Cooper Kesler             =  -1.30      263  |   -0.46 2171 |   -0.84 2558 |   -5.92 2093 |  Lafayette
2573  Jozohn Price              =  -1.30       78  |   -0.43 2136 |   -0.87 2584 |  -20.89 2958 |  N.C. Central
2574  Alijah Curry              =  -1.30       66  |   -2.39 3174 |   +1.09  445 |  -18.56 2876 |  Jacksonville St.
2575  Mike Loughnane            =  -1.30      300  |   -0.04 1681 |   -1.26 2882 |   -5.06 2014 |  Northeastern
2576  Emil Skytta               =  -1.30      121  |   -0.98 2687 |   -0.32 2030 |  -12.89 2613 |  Portland St.
2577  Dennis Johnson III        =  -1.30      203  |   +0.11 1511 |   -1.41 2962 |  -10.83 2492 |  Portland St.
2578  Seifeldin Hendawy         =  -1.30      199  |   -0.71 2425 |   -0.60 2336 |   -9.38 2396 |  Winthrop
2579  ArDarius Grayson          =  -1.31      167  |   +0.56 1018 |   -1.86 3112 |  -17.31 2831 |  Weber St.
2580  Erik Oliver-Bush          =  -1.31      174  |   -2.51 3180 |   +1.20  376 |   -5.27 2035 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Cal Furnish               =  -1.31      188  |   -0.29 1978 |   -1.02 2730 |   -8.45 2314 |  Oral Roberts
2582  Deshawn Jean-Charles      =  -1.31       78  |   -0.64 2356 |   -0.67 2402 |  -15.99 2768 |  LIU
2583  Carl Parrish              =  -1.31      225  |   +0.20 1417 |   -1.51 3010 |  -12.01 2562 |  Presbyterian
2584  Jaelon Germany            =  -1.31      243  |   -1.04 2739 |   -0.27 1965 |  -11.68 2552 |  Holy Cross
2585  Arterio Morris            =  -1.31      100  |   -0.85 2576 |   -0.47 2211 |  -22.80 3029 |  Tennessee St.
2586  Samuel Shoptaw            =  -1.32      146  |   -0.20 1870 |   -1.12 2804 |   -3.82 1930 |  South Alabama
2587  Miles Goodman             =  -1.32       76  |   -0.36 2055 |   -0.95 2669 |   -8.81 2348 |  UT Arlington
2588  Kaleb Siler               =  -1.32      157  |   -1.20 2830 |   -0.12 1778 |   -6.36 2127 |  Middle Tenn.
2589  Casmir Chavis             =  -1.32      213  |   -1.82 3098 |   +0.50  985 |   -4.88 1993 |  North Texas
2590  Clarence Payia            =  -1.32       96  |   -0.33 2011 |   -0.99 2701 |  -16.79 2805 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  DeAndre Williams          =  -1.32      294  |   -0.59 2294 |   -0.74 2474 |   -7.08 2188 |  Maine
2592  Amare Hereford            =  -1.32      209  |   -0.11 1761 |   -1.22 2852 |  -15.57 2755 |  Milwaukee
2593  Zion Pipkin               =  -1.33      142  |   -1.34 2919 |   +0.01 1613 |  -13.75 2669 |  Sam Houston
2594  Delyle Williams           =  -1.33      156  |   -0.34 2014 |   -0.99 2705 |  -18.67 2880 |  Jackson St.
2595  David Castillo            =  -1.33      201  |   -0.64 2359 |   -0.68 2413 |   -0.04 1588 |  Santa Clara
2596  Raphel Laurent            =  -1.33      191  |   -0.64 2355 |   -0.69 2416 |  -10.24 2457 |  Central Conn. St.
2597  Eli Greenberg             =  -1.33      143  |   -1.33 2915 |   +0.00 1633 |  -19.06 2899 |  Stonehill
2598  Jahni Summers             =  -1.33      197  |   -0.33 2000 |   -1.00 2713 |   -5.09 2015 |  South Dakota
2599  Chamberlain Burgess       =  -1.33      128  |   -1.13 2785 |   -0.21 1887 |  -15.63 2756 |  Weber St.
2600  Luke Flynn                =  -1.33      123  |   +0.09 1527 |   -1.42 2969 |  -18.31 2867 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Always Wright             =  -1.33       82  |   +0.08 1531 |   -1.42 2966 |  -15.82 2763 |  UTRGV
2602  Phoenix Gill              =  -1.33      156  |   -0.95 2657 |   -0.39 2119 |   -5.21 2027 |  Northwestern
2603  Kole Hanson               =  -1.33      194  |   -1.03 2724 |   -0.31 2012 |  -12.97 2619 |  Holy Cross
2604  Jamil Miller              =  -1.34      209  |   -1.38 2940 |   +0.04 1572 |  -16.62 2797 |  Eastern Wash.
2605  Kenyon Goodin             =  -1.34      235  |   -0.77 2489 |   -0.57 2312 |  -13.66 2666 |  Bellarmine
2606  David Jevtic              =  -1.34      192  |   -0.52 2227 |   -0.83 2552 |  -13.10 2627 |  FDU
2607  Kayden Fish               =  -1.35       78  |   -0.37 2062 |   -0.98 2696 |  -12.64 2597 |  Belmont
2608  Isaac Johnson             =  -1.35      112  |   -1.37 2935 |   +0.02 1598 |  -12.56 2593 |  Manhattan
2609  Connor Sevilla            =  -1.35      156  |   -1.53 3003 |   +0.18 1398 |   -1.57 1717 |  UC Davis
2610  Trevion LaBeaux           =  -1.35      127  |   -0.56 2262 |   -0.80 2524 |   -7.86 2260 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Tre Norman                =  -1.35      201  |   -0.11 1759 |   -1.25 2874 |  -16.10 2775 |  Milwaukee
2612  Andrin Njock              =  -1.36       70  |   -1.69 3056 |   +0.33 1212 |  -14.59 2714 |  App State
2613  Trey Simmons              =  -1.37       90  |   -1.26 2861 |   -0.11 1769 |   -8.72 2338 |  Bowling Green
2614  Courtney Wallace          =  -1.37      215  |   -0.86 2591 |   -0.51 2248 |   -6.94 2181 |  Yale
2615  Darius Lopes              =  -1.37      230  |   -1.04 2736 |   -0.33 2047 |   -7.49 2234 |  Maine
2616  Ethan Potter              =  -1.37      188  |   -0.62 2317 |   -0.76 2488 |  -18.98 2897 |  Utah Tech
2617  Mazi Mosley               =  -1.37      212  |   -1.03 2728 |   -0.34 2058 |   -0.06 1592 |  LMU (CA)
2618  Caleb Crawford            =  -1.37      151  |   -0.27 1956 |   -1.10 2791 |   -7.74 2254 |  Maine
2619  Andre Wright Jr.          =  -1.37      254  |   -0.10 1754 |   -1.27 2889 |   -7.26 2205 |  Campbell
2620  Jayden Wright             =  -1.37      150  |   -1.00 2698 |   -0.38 2106 |  -23.42 3043 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Trey Pettigrew            =  -1.38       88  |   -1.30 2891 |   -0.08 1730 |  -12.34 2579 |  Morgan St.
2622  Carson Vis                =  -1.38      285  |   -0.28 1962 |   -1.10 2787 |   -9.17 2382 |  UNI
2623  Declan Ryan               =  -1.38       73  |   -1.00 2702 |   -0.38 2107 |  -18.74 2888 |  Holy Cross
2624  Jayden Teat               =  -1.38      224  |   -0.41 2111 |   -0.98 2691 |  -12.07 2564 |  Le Moyne
2625  Richie Rosa               =  -1.39      120  |   -1.45 2970 |   +0.06 1533 |  -21.33 2973 |  Rider
2626  Josh Akpovwa              =  -1.39      106  |   -1.16 2811 |   -0.22 1910 |  -27.08 3121 |  Texas Southern
2627  Jaylen Robinson           =  -1.39      165  |   -0.04 1676 |   -1.35 2933 |   -5.32 2042 |  Sacred Heart
2628  Cameron Simpson           =  -1.39       79  |   -0.80 2529 |   -0.59 2334 |  -20.83 2956 |  Nicholls
2629  Lukas Bojovic             =  -1.40       72  |   -1.77 3080 |   +0.37 1170 |   -5.01 2008 |  Wake Forest
2630  Delang Muon               =  -1.40      174  |   -0.97 2674 |   -0.43 2167 |   -2.26 1788 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Justas Stonkus            =  -1.40      171  |   -0.61 2309 |   -0.79 2522 |   -8.19 2292 |  California Baptist
2632  Leon Horner               =  -1.40      222  |   +0.65  936 |   -2.05 3146 |   -5.79 2084 |  Jacksonville St.
2633  Macarhy Morris            =  -1.40      216  |   -0.39 2099 |   -1.01 2726 |  -14.99 2731 |  Idaho St.
2634  Hayden Wood               =  -1.41      159  |   -0.39 2097 |   -1.02 2731 |  -13.46 2649 |  Jacksonville
2635  Caleb Zhu                 =  -1.42      129  |   -1.25 2853 |   -0.17 1834 |  -11.35 2523 |  Elon
2636  Dylan Anderson            =  -1.42       78  |   -0.87 2601 |   -0.55 2293 |  -24.89 3085 |  Northern Ariz.
2637  Kevin Stubblefield Jr     =  -1.42      101  |   -0.79 2520 |   -0.63 2366 |   -7.11 2189 |  Missouri St.
2638  Levi Beckwith             =  -1.42      150  |   -0.94 2646 |   -0.49 2227 |  -22.39 3016 |  UMES
2639  Latif Diouf               =  -1.43      150  |   -0.46 2168 |   -0.97 2685 |   -9.93 2440 |  Kent St.
2640  Tyrese Lacey              =  -1.43      129  |   -0.35 2025 |   -1.08 2780 |  -11.41 2529 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Hunter Caldwell           =  -1.43      164  |   -0.91 2626 |   -0.52 2262 |  -15.09 2737 |  Northern Colo.
2642  Ace Meeks                 =  -1.43       93  |   -1.42 2958 |   -0.01 1647 |   -6.86 2173 |  James Madison
2643  Reece Robinson            =  -1.44      145  |   -0.33 1998 |   -1.11 2801 |   -7.87 2262 |  North Texas
2644  Ashton Williams           =  -1.44       66  |   -0.79 2522 |   -0.65 2381 |  -26.57 3112 |  Florida A&M
2645  Isaiah Sullivan           =  -1.44      168  |   -0.08 1728 |   -1.36 2938 |   -8.12 2282 |  Delaware St.
2646  Dehrio McCaskill          =  -1.44      178  |   -0.65 2370 |   -0.79 2518 |  -12.70 2599 |  SIUE
2647  Malachi Brown             =  -1.44      162  |   -0.92 2630 |   -0.53 2272 |  -12.84 2611 |  Western Caro.
2648  Nathan Amoran             =  -1.45      143  |   -1.30 2894 |   -0.15 1807 |  -17.31 2830 |  Idaho St.
2649  Cameron McNamee           =  -1.45      179  |   +0.11 1508 |   -1.56 3026 |   -8.09 2280 |  Dartmouth
2650  Braden Housley            =  -1.45      152  |   -0.63 2346 |   -0.81 2539 |   -5.75 2081 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Joven Dulay               =  -1.45       74  |   +0.49 1097 |   -1.94 3127 |  -21.82 2993 |  Idaho St.
2652  Jermaurhiyun Anderson     =  -1.45      102  |   -1.57 3019 |   +0.11 1480 |  -13.70 2667 |  UNC Asheville
2653  Jaden Zimmerman           =  -1.45      118  |   -0.21 1883 |   -1.25 2875 |   -1.80 1744 |  Grand Canyon
2654  Elijah Garner             =  -1.46      134  |   -0.74 2449 |   -0.72 2458 |  -17.38 2834 |  Idaho St.
2655  SAM.SIMMONS               =  -1.46       87  |   +0.01 1613 |   -1.47 2995 |  -10.55 2476 |  Richmond
2656  Daeshun Ruffin            =  -1.46      142  |   -1.72 3064 |   +0.26 1296 |  -24.85 3082 |  Jackson St.
2657  Andrew Hilman             =  -1.46      152  |   -0.68 2388 |   -0.79 2516 |   -2.71 1838 |  San Francisco
2658  Isaiah Campbell-Finch     =  -1.47       98  |   -0.80 2531 |   -0.67 2405 |   -8.90 2355 |  Samford
2659  Mykolaus Ivanauskas       =  -1.47       75  |   -1.00 2700 |   -0.47 2215 |  -14.77 2722 |  NIU
2660  Zine Eddine Bedri         =  -1.48      111  |   -0.35 2032 |   -1.13 2808 |   -5.01 2007 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Shadrak Lasu              =  -1.48      146  |   -1.16 2808 |   -0.32 2034 |  -11.48 2536 |  Eastern Ky.
2662  Atuka Bakhtadze           =  -1.49      127  |   -0.79 2514 |   -0.70 2430 |   -7.29 2210 |  Kansas City
2663  Jayden Joseph             =  -1.49      127  |   -0.97 2676 |   -0.52 2265 |  -21.18 2971 |  Florida A&M
2664  Noah Amenhauser           =  -1.49      132  |   +0.07 1560 |   -1.56 3027 |  -14.66 2717 |  Long Beach St.
2665  Tyler Ringgold            =  -1.49      256  |   +0.08 1545 |   -1.57 3029 |   -3.44 1895 |  Tulane
2666  Ahmed Nedal Abdelrahman   =  -1.50      181  |   -0.19 1856 |   -1.31 2914 |  -21.44 2976 |  Texas Southern
2667  Seth Joba                 =  -1.50      125  |   -0.32 1990 |   -1.18 2839 |  -12.30 2575 |  Idaho
2668  Wilguens Junior Exacte    =  -1.50      207  |   -0.63 2330 |   -0.87 2583 |  -11.47 2534 |  Mount St. Mary's
2669  Justin Hinds              =  -1.50      121  |   -0.15 1813 |   -1.35 2928 |   -9.44 2398 |  Air Force
2670  Spencer Elliott           =  -1.50       91  |   -0.89 2612 |   -0.61 2344 |   -6.70 2158 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Kole Grandison            =  -1.50       68  |   -0.22 1894 |   -1.28 2899 |   +1.00 1488 |  Texas St.
2672  Bishop Boswell            =  -1.50      166  |   -1.35 2924 |   -0.15 1813 |   -3.17 1873 |  Maryland
2673  Hugo Tidare               =  -1.50      231  |   -0.15 1810 |   -1.35 2935 |  -12.57 2595 |  Lipscomb
2674  Drey Carter               =  -1.51       91  |   -0.14 1791 |   -1.37 2944 |  -18.19 2863 |  North Ala.
2675  Daquan Davis              =  -1.51      282  |   -1.27 2868 |   -0.24 1923 |  -11.22 2516 |  LIU
2676  Donovan Hunter            =  -1.51      138  |   -0.81 2539 |   -0.70 2429 |  -17.43 2835 |  Southern Ind.
2677  AJ Dent                   =  -1.51      217  |   -2.09 3141 |   +0.58  906 |  -11.65 2548 |  Nicholls
2678  DeAndre Craig             =  -1.51      221  |   +0.11 1499 |   -1.63 3047 |   -3.36 1890 |  Purdue Fort Wayne
2679  Aidan Hadaway             =  -1.51       76  |   -2.09 3142 |   +0.58  898 |  -22.25 3008 |  Green Bay
2680  Donovan Rakotonanahary    =  -1.51      164  |   -0.50 2214 |   -1.01 2724 |  -11.90 2559 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Oliver Sassella           =  -1.51       77  |   -1.26 2859 |   -0.26 1948 |  -14.07 2685 |  Iona
2682  Adam Tokpah               =  -1.51      148  |   -1.67 3052 |   +0.16 1421 |  -26.56 3111 |  Alcorn
2683  Taison Chatman            =  -1.52      144  |   -0.86 2584 |   -0.66 2393 |   -6.11 2108 |  Utah
2684  Belal El Shakery          =  -1.52       98  |   -0.29 1973 |   -1.23 2865 |  -26.13 3106 |  Oakland
2685  Gianni Cobb               =  -1.53      201  |   -1.72 3062 |   +0.19 1377 |  -12.14 2566 |  SIUE
2686  Damien King               =  -1.53      139  |   -0.83 2556 |   -0.70 2431 |  -17.29 2829 |  Le Moyne
2687  Niko Abusara              =  -1.53      137  |   -0.26 1938 |   -1.27 2892 |  -11.01 2499 |  Dartmouth
2688  EJ McQuillan              =  -1.53       75  |   -1.33 2913 |   -0.20 1879 |  -14.27 2697 |  Indiana St.
2689  K'Jei Parker              =  -1.53      109  |   -1.74 3068 |   +0.21 1352 |  -13.44 2647 |  Ball St.
2690  Sean Morgan               =  -1.53       96  |   -0.70 2406 |   -0.84 2555 |  -25.57 3098 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Josh Dixon                =  -1.53      158  |   +0.58  993 |   -2.11 3154 |   -7.91 2266 |  Ga. Southern
2692  Trey Beamer               =  -1.54      238  |   -0.87 2602 |   -0.66 2394 |   -2.46 1809 |  FIU
2693  Yohandry Ortiz            =  -1.54      115  |   -0.61 2311 |   -0.93 2646 |  -21.54 2979 |  LSU New Orleans
2694  Jordan Mathews            =  -1.54      127  |   -0.95 2662 |   -0.59 2330 |  -16.66 2801 |  Saint Peter's
2695  Oswin Erhunmwunse         =  -1.55      121  |   -0.82 2544 |   -0.73 2470 |   -2.56 1819 |  Creighton
2696  Spence Sims               =  -1.55      243  |   -0.08 1727 |   -1.47 2994 |   -7.76 2257 |  Winthrop
2697  Mobi Ikegwuruka           =  -1.57      130  |   -0.68 2391 |   -0.89 2607 |  -12.31 2577 |  Troy
2698  Keziah Ekissi             =  -1.57      131  |   +0.09 1521 |   -1.66 3063 |   -9.97 2443 |  CSUN
2699  Angel Montas Jr.          =  -1.57      201  |   -0.17 1833 |   -1.40 2958 |   -8.78 2344 |  Toledo
2700  Travis Torain             =  -1.57      215  |   -0.14 1801 |   -1.43 2976 |  -13.22 2633 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Victor Ezeh               =  -1.57      181  |   -1.55 3010 |   -0.03 1665 |  -19.71 2921 |  UMES
2702  Brandon Hardy             =  -1.57      199  |   -0.51 2222 |   -1.06 2769 |   -8.48 2317 |  Grambling
2703  Keith McKnight            =  -1.58      219  |   -0.75 2466 |   -0.82 2548 |   -7.87 2263 |  Quinnipiac
2704  Quincy Wadley             =  -1.58       78  |   -0.14 1802 |   -1.43 2977 |   -9.48 2406 |  Oklahoma
2705  Tafara Gapare             =  -1.58      182  |   -1.92 3116 |   +0.34 1202 |  -19.79 2926 |  Coppin St.
2706  Marquintez Dixon          =  -1.58       91  |   -1.02 2722 |   -0.56 2301 |  -21.51 2978 |  Alabama St.
2707  Justyn Fernandez          =  -1.58      166  |   -1.01 2713 |   -0.57 2313 |   -1.96 1756 |  UAB
2708  Josh Holloway             =  -1.59      107  |   -0.50 2208 |   -1.09 2782 |   -9.98 2444 |  Memphis
2709  Khalil Williams           =  -1.59      190  |   -0.79 2518 |   -0.80 2525 |  -13.11 2629 |  Le Moyne
2710  Greyson Uelmen            =  -1.59      269  |   +0.12 1493 |   -1.71 3083 |   -9.66 2417 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Hunter Vaughn             =  -1.59      164  |   -1.65 3046 |   +0.07 1531 |   -9.05 2370 |  Western Ill.
2712  Anthony Igiede            =  -1.59      304  |   +0.20 1418 |   -1.79 3104 |   -6.85 2171 |  Southern Miss.
2713  Phillip Tillman           =  -1.59      269  |   -1.40 2948 |   -0.19 1865 |  -19.19 2904 |  ULM
2714  N'famara Dabo             =  -1.59      245  |   -0.81 2538 |   -0.78 2512 |   -5.41 2055 |  Brown
2715  Austin Goode              =  -1.59      106  |   -1.00 2699 |   -0.60 2335 |  -19.11 2900 |  Cal Poly
2716  Ahmad Torrence            =  -1.59       82  |   -1.74 3069 |   +0.14 1445 |  -26.85 3119 |  Norfolk St.
2717  Ollie Engen               =  -1.60      312  |   -1.12 2776 |   -0.48 2222 |   -5.38 2048 |  UAlbany
2718  Jordan Cain               =  -1.60       91  |   -1.62 3035 |   +0.03 1592 |  -14.71 2719 |  Western Ill.
2719  Christian Alston          =  -1.60       90  |   +0.04 1585 |   -1.64 3055 |  -26.46 3110 |  Tennessee St.
2720  Kade Sebastian            =  -1.60       93  |   -0.78 2500 |   -0.82 2551 |  -12.91 2615 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Christian Jones           =  -1.60      289  |   -0.39 2093 |   -1.22 2854 |   -3.05 1864 |  UMass Lowell
2722  Ryan Pettis               =  -1.60      107  |   -1.21 2835 |   -0.39 2123 |  -26.09 3105 |  Wagner
2723  Sublime Gbiegba           =  -1.61      109  |   -0.19 1858 |   -1.42 2965 |  -12.27 2573 |  Vermont
2724  Cam Lowe                  =  -1.61      209  |   +0.84  767 |   -2.44 3185 |  -12.43 2586 |  Wofford
2725  Jacob Daniels             =  -1.61      239  |   +0.02 1610 |   -1.62 3044 |   -9.00 2364 |  Wofford
2726  Dywane Chess              =  -1.61      212  |   -0.80 2527 |   -0.81 2537 |   -6.07 2103 |  Marist
2727  Will Harper III           =  -1.61       65  |   -1.40 2949 |   -0.21 1889 |  -13.61 2662 |  Richmond
2728  Griffin Barrouk           =  -1.61      188  |   +1.48  355 |   -3.09 3204 |   -8.29 2300 |  Sacred Heart
2729  Jaden Schutt              =  -1.61      255  |   -0.65 2369 |   -0.96 2672 |   -6.44 2133 |  Kansas St.
2730  Lyndell Buckingham Jr.    =  -1.61      101  |   -0.52 2234 |   -1.09 2783 |  -23.35 3041 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Riley Parker              =  -1.61      245  |   -0.36 2058 |   -1.25 2876 |   -7.98 2270 |  Portland
2732  Iverson King              =  -1.61      122  |   -0.37 2066 |   -1.24 2871 |  -14.77 2721 |  Presbyterian
2733  TRE.BLASSINGAME           =  -1.61      163  |   -0.76 2481 |   -0.85 2565 |  -10.51 2474 |  William & Mary
2734  Max Ortega                =  -1.62       76  |   -1.31 2898 |   -0.31 2016 |  -25.10 3090 |  Loyola Maryland
2735  Gavin Welch               =  -1.62      202  |   -0.73 2438 |   -0.89 2610 |  -25.27 3092 |  Eastern Ill.
2736  Chris Tshibola            =  -1.62      178  |   -1.41 2951 |   -0.21 1888 |   -7.44 2226 |  Lehigh
2737  Chip Brunt                =  -1.62       99  |   -1.37 2934 |   -0.25 1934 |  -23.74 3050 |  Jackson St.
2738  Jaden Smith               =  -1.62       81  |   -0.92 2632 |   -0.69 2420 |  -23.61 3048 |  Ball St.
2739  Ben Eisendrath            =  -1.62      207  |   -0.66 2375 |   -0.96 2671 |   -9.45 2399 |  Harvard
2740  Je'kel Cotton             =  -1.62       97  |   +0.17 1453 |   -1.80 3106 |  -22.57 3021 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Christian Matos           =  -1.63      124  |   -0.28 1963 |   -1.35 2930 |   -8.14 2287 |  Chattanooga
2742  Ylan Esso Essis           =  -1.63      193  |   -1.56 3018 |   -0.06 1709 |   -5.38 2049 |  UC Davis
2743  Jalen Carruth             =  -1.63       75  |   +0.45 1137 |   -2.08 3151 |  -12.55 2591 |  Alabama A&M
2744  Mike Williams             =  -1.63      244  |   -1.55 3009 |   -0.08 1738 |  -20.36 2942 |  Jackson St.
2745  Magnus Entenmann          =  -1.63      162  |   -0.58 2290 |   -1.05 2755 |  -22.44 3017 |  Stetson
2746  Daniel Thomas             =  -1.63      255  |   -0.56 2265 |   -1.07 2774 |  -10.02 2447 |  UNC Asheville
2747  Mihailo Stijovic          =  -1.64       72  |   -1.82 3093 |   +0.18 1397 |  -30.32 3149 |  Florida A&M
2748  LoLo Rudolph              =  -1.64       79  |   -0.93 2639 |   -0.71 2438 |  -21.94 2997 |  Montana
2749  KJ Greene                 =  -1.64      296  |   -0.35 2031 |   -1.29 2904 |   -3.14 1869 |  Tulane
2750  Iliam Fevry               =  -1.65       96  |   -0.50 2202 |   -1.15 2824 |  -10.37 2462 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Marsai Mason              =  -1.65      168  |   -2.00 3129 |   +0.35 1193 |  -13.52 2653 |  Lindenwood
2752  Robert Cowherd            =  -1.65      142  |   -0.13 1783 |   -1.52 3014 |  -22.63 3023 |  ULM
2753  Caleb Middleton           =  -1.65      125  |   -0.71 2424 |   -0.94 2655 |  -16.85 2809 |  Coastal Carolina
2754  Joshua Ingram             =  -1.65      206  |   -0.34 2020 |   -1.31 2913 |   -6.92 2179 |  Lehigh
2755  Hunter Adam               =  -1.65      276  |   -0.58 2284 |   -1.07 2770 |   -7.39 2221 |  Portland
2756  Bobby Crawford Jr         =  -1.65      105  |   -0.74 2453 |   -0.91 2627 |  -12.96 2617 |  UTRGV
2757  Landren Blocker           =  -1.65       86  |   -0.87 2600 |   -0.78 2511 |  -23.03 3034 |  Southeast Mo. St.
2758  Treyvon Maddox            =  -1.65       96  |   -1.12 2784 |   -0.53 2277 |   -6.74 2163 |  UNCW
2759  Garrett Shoemaker         =  -1.65      162  |   +0.30 1294 |   -1.96 3135 |  -18.47 2873 |  Southeastern La.
2760  DJ Dudley                 =  -1.65      167  |   -1.66 3048 |   +0.00 1631 |  -12.71 2600 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Andrej Shoshkikj          =  -1.65      176  |   -0.50 2205 |   -1.16 2828 |   +2.30 1352 |  South Fla.
2762  EJ Smith                  =  -1.66      109  |   +0.21 1401 |   -1.87 3113 |  -18.50 2874 |  Presbyterian
2763  Iker Garmendia            =  -1.66       97  |   -1.57 3022 |   -0.09 1741 |  -16.44 2788 |  Elon
2764  Jamese Jordan             =  -1.66      105  |   -1.27 2870 |   -0.39 2118 |  -25.47 3096 |  Norfolk St.
2765  Ashton Hardaway           =  -1.66       67  |   -1.35 2925 |   -0.31 2014 |  -26.23 3108 |  Coastal Carolina
2766  Brady Loughlin            =  -1.67      248  |   -1.05 2743 |   -0.62 2359 |   -5.80 2085 |  Brown
2767  Amont'e Allen-Johnson     =  -1.67      268  |   -0.52 2225 |   -1.15 2825 |   -9.06 2372 |  USC Upstate
2768  Alfred Worrell Jr.        =  -1.67      225  |   -1.38 2942 |   -0.28 1981 |   -8.34 2310 |  Morgan St.
2769  Trent Middleton Jr.       =  -1.67       78  |   -1.22 2837 |   -0.45 2193 |  -17.03 2817 |  Louisiana
2770  Bobby Cannon              =  -1.67      154  |   -1.34 2920 |   -0.33 2048 |  -27.77 3129 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Luke Jungers              =  -1.67      158  |   -1.29 2888 |   -0.38 2111 |  -10.11 2450 |  Iona
2772  Keyshawn Mitchell         =  -1.68      197  |   -1.03 2725 |   -0.65 2383 |   -9.74 2421 |  Iona
2773  Carson Smith              =  -1.68       69  |   +0.09 1520 |   -1.77 3100 |  -24.84 3081 |  North Dakota St.
2774  Ben Tweedy                =  -1.68      134  |   -1.42 2959 |   -0.26 1951 |  -15.79 2762 |  Manhattan
2775  CJ Geathers               =  -1.68      108  |   +1.07  583 |   -2.75 3198 |   -5.78 2082 |  Arkansas St.
2776  Mekhi Fitts               =  -1.68      169  |   -1.52 3000 |   -0.16 1826 |  -12.61 2596 |  Grambling
2777  Jamias Ferere             =  -1.68      141  |   +0.84  765 |   -2.52 3190 |  -18.71 2884 |  Gardner-Webb
2778  Michael Collins           =  -1.68       94  |   -0.12 1775 |   -1.56 3028 |   -4.97 2001 |  Lamar University
2779  Anton Safin               =  -1.68       70  |   -0.33 2003 |   -1.36 2937 |  -18.68 2883 |  California Baptist
2780  Cameron Johnson           =  -1.68      223  |   -1.88 3110 |   +0.20 1369 |  -16.15 2777 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Christian Barnes          =  -1.69       87  |   -1.41 2954 |   -0.28 1969 |  -19.26 2906 |  South Carolina St.
2782  Keenan Garner             =  -1.69      198  |   +0.50 1080 |   -2.19 3164 |  -10.55 2475 |  Central Mich.
2783  Travelle Bryson           =  -1.69      113  |   -0.78 2499 |   -0.91 2631 |  -17.35 2833 |  Western Caro.
2784  Justin McCarter           =  -1.70      123  |   -0.80 2526 |   -0.90 2621 |  -13.36 2639 |  Eastern Ky.
2785  Martins Kilups            =  -1.70      105  |   -0.26 1939 |   -1.44 2984 |  -16.65 2800 |  Oral Roberts
2786  Miles Newton              =  -1.70       74  |   -0.99 2693 |   -0.71 2440 |  -12.74 2602 |  Northeastern
2787  Daniel Ntambwe            =  -1.70      129  |   -0.81 2543 |   -0.88 2597 |  -23.98 3054 |  Eastern Ill.
2788  Jordan Lowery             =  -1.70      135  |   -0.73 2446 |   -0.96 2680 |  -19.75 2925 |  Cleveland St.
2789  RChaun King               =  -1.70      129  |   -1.55 3012 |   -0.15 1808 |  -27.57 3127 |  Southern U.
2790  Wyatt Nausadis            =  -1.70      177  |   -1.65 3047 |   -0.05 1692 |   -7.72 2252 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Danny Young               =  -1.70      163  |   -1.28 2877 |   -0.42 2157 |  -11.81 2553 |  New Haven
2792  Connor Dick               =  -1.70       70  |   -1.40 2945 |   -0.31 2018 |  -25.67 3099 |  Montana
2793  James Evans Jr.           =  -1.71       74  |   -1.88 3109 |   +0.17 1406 |  -16.20 2781 |  UC Riverside
2794  Halon Rawlins             =  -1.71      154  |   -1.43 2962 |   -0.28 1974 |   -4.70 1979 |  Fairfield
2795  Kase Wynott               =  -1.71      169  |   -0.77 2494 |   -0.94 2657 |  -11.49 2537 |  Idaho
2796  De'Vion Lavergne          =  -1.72      163  |   -1.55 3013 |   -0.16 1825 |  -14.24 2694 |  Louisiana
2797  RJ Smith                  =  -1.72      131  |   -2.29 3162 |   +0.57  908 |  -11.19 2514 |  La Salle
2798  Davion Cunningham         =  -1.72       80  |   +0.21 1399 |   -1.93 3126 |  -22.86 3030 |  Morehead St.
2799  Tyler Thompson            =  -1.72      144  |   -1.23 2847 |   -0.49 2229 |  -17.79 2850 |  Montana
2800  RJ Taylor                 =  -1.72      180  |   -0.59 2298 |   -1.13 2810 |  -22.37 3012 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Cayden Ward               =  -1.72      138  |   -0.27 1951 |   -1.45 2989 |  -17.69 2846 |  Cal Poly
2802  Or Ashkenazi              =  -1.72       79  |   -0.25 1930 |   -1.47 2998 |  -26.79 3117 |  Lipscomb
2803  Dan Civello               =  -1.72      111  |   -0.64 2360 |   -1.08 2775 |  -13.37 2640 |  Dartmouth
2804  DeAndre Lewis             =  -1.72      111  |   -0.43 2144 |   -1.29 2905 |   -9.79 2427 |  Purdue Fort Wayne
2805  Daveyon Lydner            =  -1.72       85  |   -0.89 2609 |   -0.83 2553 |  -24.10 3059 |  Coppin St.
2806  Rokas Zilys               =  -1.72      160  |   -0.77 2496 |   -0.95 2662 |   -7.58 2242 |  VMI
2807  Jalyn Patterson           =  -1.73      249  |   -1.59 3029 |   -0.13 1786 |   -9.46 2401 |  USC Upstate
2808  Lewis Walker              =  -1.73      135  |   +0.13 1480 |   -1.87 3114 |   -3.42 1894 |  UCF
2809  Eli DeLaurier             =  -1.74      111  |   -0.36 2045 |   -1.38 2947 |   -9.77 2423 |  East Carolina
2810  Ace Flagg                 =  -1.74      265  |   -1.42 2961 |   -0.32 2025 |   -8.44 2313 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Lucas Sekasi              =  -1.74      237  |   -1.11 2769 |   -0.63 2364 |   -7.89 2264 |  Quinnipiac
2812  Josh Baldwin              =  -1.74      157  |   -0.69 2401 |   -1.05 2752 |  -11.93 2561 |  William & Mary
2813  Anastasios Rozakeas       =  -1.75      105  |   -1.72 3065 |   -0.03 1667 |  -17.18 2822 |  Mount St. Mary's
2814  Tyler Jones               =  -1.75      316  |   -1.95 3122 |   +0.20 1358 |   -7.33 2213 |  UAlbany
2815  Jayden Mott               =  -1.75      132  |   -1.17 2817 |   -0.58 2320 |  -15.93 2767 |  Central Conn. St.
2816  Chase Rawlins             =  -1.75      182  |   -0.88 2604 |   -0.87 2580 |   -6.07 2104 |  UC Davis
2817  Cade Orness               =  -1.75      107  |   -1.50 2991 |   -0.26 1947 |  -17.12 2820 |  Mount St. Mary's
2818  Parrish Edmond, Jr.       =  -1.75      114  |   -0.75 2460 |   -1.01 2721 |  -10.97 2497 |  Siena
2819  Mark Lavrenov             =  -1.76      192  |   -1.32 2906 |   -0.44 2179 |  -11.87 2556 |  New Mexico St.
2820  Anthony Breland           =  -1.76       90  |   -1.07 2749 |   -0.69 2418 |  -24.39 3065 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Ezenwa Nwakamma           =  -1.76       93  |   -0.43 2143 |   -1.33 2923 |  -21.54 2981 |  LSU New Orleans
2822  Darrion Baker             =  -1.76      133  |   -1.05 2741 |   -0.72 2452 |  -16.17 2780 |  SIUE
2823  Cam Cole                  =  -1.76      209  |   -2.42 3176 |   +0.66  819 |  -13.35 2638 |  Navy
2824  Ethan Connery             =  -1.77      162  |   -0.17 1832 |   -1.60 3040 |  -11.23 2517 |  William & Mary
2825  Dan Mukuna                =  -1.77      150  |   -1.55 3011 |   -0.22 1899 |  -17.05 2818 |  A&M-Corpus Christi
2826  Zion Walker               =  -1.77       76  |   -0.55 2256 |   -1.22 2853 |  -20.25 2940 |  Radford
2827  Jaxson Fugate             =  -1.77       65  |   -0.84 2572 |   -0.93 2649 |  -17.74 2848 |  Southern Ill.
2828  Keon Mitchell             =  -1.78      144  |   -1.22 2841 |   -0.55 2298 |  -21.91 2996 |  Norfolk St.
2829  Miles Klapper             =  -1.78      168  |   -1.01 2710 |   -0.77 2496 |  -12.17 2569 |  Idaho
2830  Jonas Zilinskas           =  -1.78      114  |   -0.53 2244 |   -1.25 2873 |  -13.64 2663 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Joel Cwik                 =  -1.78      101  |   -1.11 2775 |   -0.67 2399 |  -21.54 2980 |  Winthrop
2832  Guzman Vasilic            =  -1.78      148  |   -0.78 2497 |   -1.01 2720 |  -16.68 2803 |  Cal Poly
2833  Kobe Edwards              =  -1.78       82  |   -0.65 2364 |   -1.14 2817 |  -13.61 2661 |  Col. of Charleston
2834  Keith Richard             =  -1.78      190  |   -1.52 2999 |   -0.27 1959 |   -8.16 2289 |  Morgan St.
2835  Terrence Hampton Jr.      =  -1.79      101  |   -0.59 2292 |   -1.20 2848 |  -21.85 2994 |  Alabama St.
2836  Rajan Roberts             =  -1.79      124  |   -0.63 2334 |   -1.16 2830 |   -6.25 2119 |  Valparaiso
2837  Darren Williams           =  -1.80      180  |   -1.30 2892 |   -0.51 2250 |   -9.78 2424 |  FGCU
2838  Jah'Likai King            =  -1.81      218  |   -0.09 1738 |   -1.72 3085 |   -9.01 2365 |  Little Rock
2839  Will Gerdes               =  -1.81      107  |   -0.79 2512 |   -1.02 2732 |  -17.62 2840 |  UNI
2840  Harrison Pickett          =  -1.82      121  |   -1.82 3097 |   +0.01 1624 |  -35.08 3180 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Bobby Gardner             =  -1.82      250  |   -1.15 2802 |   -0.66 2396 |  -20.77 2952 |  UMES
2842  Isaiah Vick               =  -1.82      163  |   -1.80 3090 |   -0.02 1648 |  -13.96 2680 |  Northwestern St.
2843  Bryce James               =  -1.82       65  |   -0.39 2091 |   -1.43 2978 |   -2.67 1831 |  Arizona
2844  Symon Ghai                =  -1.82       65  |   -0.90 2619 |   -0.92 2637 |  -19.30 2907 |  Northwestern
2845  JT Rock                   =  -1.83       72  |   -1.04 2732 |   -0.79 2519 |  -19.62 2917 |  Kansas St.
2846  Campbell Blogg            =  -1.83       71  |   -1.82 3095 |   -0.02 1650 |  -27.46 3124 |  Northern Colo.
2847  Villiam Garcia Adsten     =  -1.83      152  |   -2.25 3157 |   +0.41 1103 |  -13.41 2644 |  Maine
2848  Fazl Oshodi               =  -1.84      157  |   -0.98 2685 |   -0.86 2570 |   -5.57 2069 |  Marshall
2849  Cornelius Robinson Jr.    =  -1.84      131  |   -1.14 2794 |   -0.70 2428 |  -19.17 2903 |  Hampton
2850  Sean Blake                =  -1.84      176  |   -1.45 2969 |   -0.39 2127 |  -14.59 2713 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Jaiden Feroah             =  -1.85      194  |   -0.84 2570 |   -1.01 2722 |  -17.72 2847 |  Southern Utah
2852  Dom Clay                  =  -1.85      137  |   -2.32 3169 |   +0.46 1039 |  -16.01 2772 |  Lindenwood
2853  Jeremiah Hammond          =  -1.85      140  |   -0.43 2139 |   -1.43 2975 |  -17.19 2825 |  Northern Colo.
2854  Bastien Rieber            =  -1.86      251  |   -0.41 2112 |   -1.45 2988 |  -11.82 2554 |  Niagara
2855  Or Faran Frenkel          =  -1.86       66  |   -1.57 3021 |   -0.29 1990 |  -31.12 3157 |  Mercyhurst
2856  Maleek Arington           =  -1.86      162  |   -0.98 2688 |   -0.88 2589 |   +0.06 1574 |  Seattle U
2857  Grant Stubblefield        =  -1.86      229  |   -1.17 2816 |   -0.69 2419 |  -12.77 2605 |  Omaha
2858  Eltramon Smith            =  -1.87      327  |   -0.53 2240 |   -1.34 2927 |   -5.28 2036 |  Ga. Southern
2859  Xavier Thomas             =  -1.87      211  |   -2.74 3192 |   +0.86  631 |  -13.78 2671 |  Saint Peter's
2860  Zavier Fitch              =  -1.87      137  |   -0.34 2013 |   -1.54 3017 |  -13.83 2673 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Paul McMillan IV          =  -1.88      161  |   -0.86 2590 |   -1.01 2727 |  -18.31 2868 |  Alabama St.
2862  Aleksa Ristic             =  -1.88      119  |   -0.82 2546 |   -1.06 2763 |  -13.56 2656 |  Belmont
2863  Chuck Hare                =  -1.88      151  |   -0.62 2318 |   -1.26 2886 |  -17.78 2849 |  Holy Cross
2864  Casey Jones               =  -1.88       97  |   -1.49 2987 |   -0.40 2129 |  -13.65 2665 |  Washington St.
2865  Quaran McPherson          =  -1.88      182  |   -1.04 2734 |   -0.84 2564 |  -18.95 2895 |  ULM
2866  Khalon Hudson             =  -1.89       76  |   -0.63 2332 |   -1.26 2884 |  -24.78 3078 |  Presbyterian
2867  Kevin McCarthy            =  -1.89      161  |   -0.78 2498 |   -1.11 2799 |  -15.11 2740 |  Army West Point
2868  Brock Scholl              =  -1.89       76  |   -1.28 2875 |   -0.61 2346 |  -24.70 3076 |  Omaha
2869  D'Andre Harrison          =  -1.89      157  |   -1.20 2831 |   -0.69 2414 |  -20.12 2934 |  Loyola Maryland
2870  Jaxon Olvera              =  -1.89      239  |   -0.48 2188 |   -1.41 2960 |   -8.52 2322 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Nehemiah Turner           =  -1.89       83  |   -1.22 2836 |   -0.67 2408 |  -23.62 3049 |  Jacksonville
2872  Isaac Palmer              =  -1.89       68  |   -0.75 2464 |   -1.14 2819 |  -30.50 3151 |  Idaho St.
2873  Dennis Evans              =  -1.89      100  |   -1.14 2796 |   -0.75 2483 |   +0.22 1563 |  Oregon St.
2874  Andrija Radojevic         =  -1.90       85  |   -0.42 2132 |   -1.47 2997 |  -17.45 2837 |  North Dakota
2875  Caleb McAbee              =  -1.90       84  |   -0.97 2679 |   -0.93 2645 |  -19.16 2902 |  Campbell
2876  Elijah Crispin            =  -1.91      106  |   -2.17 3150 |   +0.27 1280 |  -19.85 2928 |  Bryant
2877  Alex Chaikin              =  -1.91      107  |   +1.06  586 |   -2.97 3202 |  -14.42 2704 |  UC San Diego
2878  Greg Grays Jr.            =  -1.91      111  |   -0.94 2649 |   -0.97 2687 |  -23.59 3047 |  Detroit Mercy
2879  Coen Collier              =  -1.91      144  |   -1.89 3112 |   -0.02 1659 |  -12.84 2610 |  USC Upstate
2880  Luke Kearney              =  -1.92      139  |   -0.26 1940 |   -1.66 3062 |  -16.60 2795 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Quincy Allen              =  -1.92      174  |   -0.32 1994 |   -1.60 3039 |  -19.43 2913 |  Southeastern La.
2882  Jayden Williams           =  -1.92      272  |   -1.36 2931 |   -0.56 2304 |  -16.90 2810 |  Bucknell
2883  Kieran Mullen             =  -1.92      114  |   -1.88 3108 |   -0.05 1686 |   -6.67 2155 |  Fla. Atlantic
2884  Ryan Archey               =  -1.92       90  |   -0.44 2157 |   -1.48 2999 |  -22.29 3011 |  N.C. Central
2885  Kaden Brown               =  -1.93      231  |   -2.30 3165 |   +0.38 1168 |  -12.80 2608 |  Southern Ind.
2886  Kobe Butler               =  -1.93       76  |   -0.81 2540 |   -1.12 2805 |  -29.33 3141 |  Jackson St.
2887  Mark Brown                =  -1.93      174  |   -0.50 2219 |   -1.42 2972 |  -22.09 3002 |  Utah Tech
2888  Jakai Sanders             =  -1.93      169  |   -1.22 2844 |   -0.71 2436 |  -19.62 2918 |  Monmouth
2889  DJ Davis                  =  -1.93      153  |   -0.99 2694 |   -0.94 2659 |  -23.33 3040 |  Jackson St.
2890  Aaron Davis               =  -1.94      111  |   -1.99 3128 |   +0.05 1551 |  -22.01 3000 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Chris Eagan               =  -1.94       65  |   -1.00 2701 |   -0.94 2652 |  -19.63 2919 |  American
2892  Gideon Ekukwai            =  -1.96      124  |   -1.08 2756 |   -0.88 2587 |  -13.58 2658 |  Delaware St.
2893  John Awoke                =  -1.96      155  |   -0.12 1776 |   -1.84 3110 |  -11.31 2521 |  Morgan St.
2894  Shaedon Simpson           =  -1.96       98  |   -1.06 2747 |   -0.90 2618 |  -19.95 2931 |  Saint Peter's
2895  KJ Tenner                 =  -1.96      250  |   -0.67 2385 |   -1.29 2907 |   -4.00 1941 |  UTSA
2896  Max Frazier               =  -1.96      198  |   -1.80 3088 |   -0.16 1832 |  -17.00 2815 |  Hampton
2897  Noah Collier              =  -1.97      196  |   -0.61 2308 |   -1.36 2939 |   -6.89 2176 |  La Salle
2898  Collin Tanner             =  -1.97       89  |   -1.17 2815 |   -0.80 2526 |  -12.74 2601 |  Richmond
2899  Chris Walker              =  -1.97      188  |   -1.38 2939 |   -0.60 2339 |  -22.76 3027 |  Norfolk St.
2900  Arius Alijosius           =  -1.97      213  |   -1.98 3125 |   +0.00 1632 |  -13.86 2676 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Omer Hamama               =  -1.97      102  |   -1.01 2704 |   -0.97 2684 |  -16.01 2770 |  Eastern Ky.
2902  Nick Richart              =  -1.98       91  |   -0.98 2683 |   -1.00 2709 |  -14.54 2712 |  California Baptist
2903  Ladji Dembele             =  -1.98      132  |   -0.34 2023 |   -1.64 3054 |  -12.47 2588 |  Washington St.
2904  Sidi Gueye                =  -1.99       92  |   -0.36 2046 |   -1.63 3051 |   -9.31 2394 |  Santa Clara
2905  Jalen Calloway            =  -1.99      162  |   -0.28 1961 |   -1.72 3086 |  -26.60 3114 |  Eastern Ill.
2906  Hussain Williams          =  -2.00      106  |   -1.53 3004 |   -0.47 2208 |  -24.57 3071 |  Coppin St.
2907  Emmett Marquardt          =  -2.00      194  |   -1.26 2862 |   -0.74 2475 |  -18.81 2890 |  Eastern Wash.
2908  Jonathan Noudjihidi       =  -2.00       72  |   -1.58 3026 |   -0.42 2150 |  -24.92 3086 |  Saint Peter's
2909  Truman Byrne              =  -2.00      191  |   -0.54 2249 |   -1.47 2992 |  -18.35 2869 |  Lipscomb
2910  David Burnett             =  -2.00      249  |   -0.94 2655 |   -1.06 2767 |  -12.37 2581 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Chandler Davis            =  -2.01      118  |   -0.96 2666 |   -1.04 2748 |  -25.85 3102 |  Florida A&M
2912  Cortez Graham-Howard      =  -2.01       78  |   -0.99 2692 |   -1.02 2735 |  -25.28 3093 |  North Ala.
2913  Yesan Warren              =  -2.01      106  |   -1.57 3023 |   -0.44 2184 |  -19.23 2905 |  Southern Ind.
2914  Aris Rodriguez            =  -2.02      139  |   -1.16 2810 |   -0.86 2571 |  -23.15 3035 |  Utah Tech
2915  Rayzhon Bergersen         =  -2.03      141  |   -1.40 2947 |   -0.63 2363 |   -1.80 1746 |  Boise St.
2916  Reece Hagy                =  -2.03       84  |   -1.11 2772 |   -0.92 2632 |  -16.23 2783 |  IU Indy
2917  Jamai Felt                =  -2.03       86  |   -0.94 2644 |   -1.10 2786 |  -18.04 2858 |  Little Rock
2918  Carter Evanson            =  -2.04      207  |   -0.70 2410 |   -1.34 2925 |   -6.87 2175 |  North Dakota
2919  Thomas Duchamp            =  -2.04      165  |   -1.33 2914 |   -0.71 2446 |  -15.52 2753 |  East Texas A&M
2920  Jack Sullivan             =  -2.04      218  |   -1.06 2745 |   -0.98 2700 |   -9.82 2432 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Eddie Placer              =  -2.05      158  |   -0.67 2380 |   -1.38 2946 |  -15.83 2764 |  North Florida
2922  Dante Kearse              =  -2.05      160  |   -0.00 1630 |   -2.05 3147 |  -17.65 2842 |  Queens (NC)
2923  Jake Lemelman             =  -2.06      262  |   -1.19 2825 |   -0.87 2582 |  -16.98 2813 |  Mercyhurst
2924  Xander Wedlow             =  -2.06      103  |   -1.55 3014 |   -0.51 2249 |  -25.75 3100 |  Texas Southern
2925  Isaiah Griffin            =  -2.06      255  |   -1.41 2955 |   -0.65 2382 |  -20.52 2946 |  UMES
2926  Fontaine Williams, Jr.    =  -2.07      200  |   -0.94 2643 |   -1.13 2811 |  -16.21 2782 |  Southeast Mo. St.
2927  Rontavious Blackshear     =  -2.07       93  |   -1.10 2766 |   -0.97 2683 |  -22.47 3018 |  Niagara
2928  Darrae Goodwin            =  -2.07      212  |   -1.30 2895 |   -0.77 2498 |  -17.93 2854 |  UIW
2929  Deandre Jones             =  -2.07      116  |   -1.78 3082 |   -0.30 2004 |  -22.08 3001 |  Cleveland St.
2930  Ryan Williams             =  -2.08       88  |   -0.69 2402 |   -1.38 2948 |  -20.13 2937 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Vasean Allette            =  -2.08      230  |   -1.33 2917 |   -0.75 2480 |  -14.12 2687 |  LIU
2932  Luca Soroa Schaller       =  -2.08      315  |   -0.45 2161 |   -1.63 3049 |  -16.52 2790 |  Bucknell
2933  Raysean Johnson           =  -2.09      142  |   -1.32 2910 |   -0.77 2495 |  -18.71 2885 |  FDU
2934  Khayri Dunn               =  -2.09      171  |   -0.01 1639 |   -2.08 3152 |  -15.42 2749 |  UNC Asheville
2935  Kam Wylie                 =  -2.09       81  |   -1.08 2757 |   -1.01 2719 |  -31.28 3158 |  Rider
2936  Cole Edelen               =  -2.09      111  |   -2.06 3138 |   -0.03 1673 |   -8.91 2357 |  Fairfield
2937  Logan Threatt             =  -2.09       96  |   -0.99 2691 |   -1.10 2794 |  -21.70 2985 |  Denver
2938  Trey Simpson              =  -2.09      104  |   -1.73 3066 |   -0.37 2095 |  -14.51 2708 |  Kennesaw St.
2939  Chris Arias               =  -2.10      217  |   -0.13 1778 |   -1.97 3137 |  -11.45 2531 |  Wofford
2940  Tanner Thomas             =  -2.10      213  |   -1.14 2792 |   -0.96 2675 |  -12.39 2583 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Chol Machot               =  -2.11       98  |   -1.29 2884 |   -0.82 2550 |   -7.39 2220 |  Georgetown
2942  Matar Diop                =  -2.11       74  |   -1.34 2921 |   -0.77 2502 |  -29.81 3144 |  Lindenwood
2943  Ewan Steele               =  -2.11      109  |   -2.07 3139 |   -0.05 1691 |  -27.01 3120 |  Stonehill
2944  Xavier Abreu              =  -2.12      156  |   -0.42 2125 |   -1.70 3079 |   -6.67 2156 |  Col. of Charleston
2945  Braylon Jackson           =  -2.12       65  |   -1.20 2828 |   -0.92 2636 |  -27.76 3128 |  South Carolina St.
2946  Jovan Ristic              =  -2.13      212  |   -1.36 2928 |   -0.77 2504 |  -16.01 2771 |  UMBC
2947  Maxime Carrio             =  -2.13       82  |   -1.10 2765 |   -1.04 2744 |  -22.26 3009 |  East Texas A&M
2948  Jeromy Davis              =  -2.14      189  |   -0.72 2436 |   -1.42 2964 |   -9.53 2410 |  Ga. Southern
2949  Michael Wilson Jr.        =  -2.14      278  |   -0.98 2689 |   -1.15 2826 |  -14.15 2690 |  Canisius
2950  Drew Fuquay               =  -2.15      116  |   -1.64 3041 |   -0.50 2243 |  -21.43 2975 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Andrew Austin             =  -2.15       66  |   -1.89 3111 |   -0.26 1953 |  -38.42 3193 |  Eastern Ill.
2952  Nasir Muhammad            =  -2.15      180  |   -1.78 3083 |   -0.37 2096 |   -8.92 2359 |  Delaware St.
2953  Daniel Johnson            =  -2.15      175  |   -0.47 2177 |   -1.68 3071 |  -19.13 2901 |  Bethune-Cookman
2954  Papa Kounta               =  -2.16       78  |   -0.69 2398 |   -1.47 2996 |  -21.00 2965 |  UAlbany
2955  Kedrick Osby              =  -2.16      162  |   -1.34 2922 |   -0.82 2541 |  -19.73 2923 |  LSU New Orleans
2956  Johann Pautsch            =  -2.16      107  |   -1.30 2897 |   -0.86 2573 |  -21.59 2982 |  Southern Ind.
2957  LeBron Thomas             =  -2.16       78  |   -1.11 2771 |   -1.05 2754 |  -25.54 3097 |  Green Bay
2958  Jaylin Payne              =  -2.17       89  |   -1.44 2963 |   -0.73 2468 |  -13.03 2624 |  FIU
2959  Aaron Powell              =  -2.17      128  |   -1.12 2783 |   -1.05 2756 |  -21.79 2990 |  Weber St.
2960  Parby Kabamba             =  -2.19       85  |   -1.15 2798 |   -1.05 2749 |  -18.84 2892 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Deondrea Lindsey          =  -2.19      126  |   -1.26 2860 |   -0.94 2651 |  -24.43 3067 |  Tennessee St.
2962  Kyle Morgan               =  -2.20      158  |   -1.04 2729 |   -1.16 2829 |  -15.26 2744 |  Winthrop
2963  Ace Valentine             =  -2.20      196  |   -0.77 2485 |   -1.44 2982 |  -18.56 2877 |  Robert Morris
2964  Myles Parker              =  -2.21      111  |   -1.59 3028 |   -0.62 2360 |  -13.70 2668 |  Marist
2965  Jayden Kelsey             =  -2.21      145  |   -0.78 2501 |   -1.44 2981 |  -12.04 2563 |  Binghamton
2966  Dramane Camara            =  -2.22      157  |   -1.23 2846 |   -0.99 2706 |  -24.50 3069 |  Norfolk St.
2967  Abdullah Amzil            =  -2.22      130  |   -1.50 2992 |   -0.73 2461 |  -21.80 2992 |  Loyola Maryland
2968  Mike James                =  -2.23      121  |   -0.82 2554 |   -1.41 2961 |  -25.00 3088 |  Alabama St.
2969  Seth Brown                =  -2.23      180  |   -1.51 2995 |   -0.73 2462 |  -20.16 2938 |  Gardner-Webb
2970  Mekhi Connor              =  -2.25      149  |   -1.79 3086 |   -0.46 2197 |  -20.12 2935 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Elijah Mitchell           =  -2.27      197  |   -1.75 3072 |   -0.51 2257 |  -24.82 3079 |  Prairie View
2972  Favour Aire               =  -2.27       80  |   -1.42 2956 |   -0.85 2566 |  -32.87 3170 |  Coppin St.
2973  Yanis Ndjonga             =  -2.27      175  |   -1.31 2899 |   -0.96 2677 |  -18.95 2896 |  Southeastern La.
2974  Sean Griffin              =  -2.28      116  |   -1.85 3102 |   -0.43 2166 |  -20.68 2950 |  Navy
2975  Caleb Cameron             =  -2.28      218  |   -0.33 2002 |   -1.95 3132 |  -26.44 3109 |  Mississippi Val.
2976  Brendan Johnson           =  -2.28      235  |   -2.05 3137 |   -0.23 1920 |  -20.72 2951 |  Coppin St.
2977  Rich Brisco               =  -2.29      224  |   -1.13 2786 |   -1.16 2827 |  -22.62 3022 |  Rider
2978  Mason Porter-Brown        =  -2.29      131  |   -1.40 2950 |   -0.89 2599 |   -9.16 2379 |  Fla. Atlantic
2979  Ralph Martino Jr.         =  -2.29      109  |   -1.20 2829 |   -1.09 2785 |  -28.75 3136 |  Florida A&M
2980  Josh Townley-Thomas       =  -2.30      105  |   -1.36 2932 |   -0.94 2656 |  -16.58 2794 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Sayed Sayed               =  -2.30      141  |   -2.61 3187 |   +0.31 1234 |  -24.65 3074 |  Texas Southern
2982  Kyrell Shaw               =  -2.31      101  |   -1.10 2763 |   -1.21 2850 |  -24.16 3062 |  Morehead St.
2983  Julius Gizzi              =  -2.31      139  |   -0.58 2288 |   -1.73 3090 |  -21.12 2968 |  Bellarmine
2984  Saxby Sunderland          =  -2.32      194  |   -1.25 2856 |   -1.06 2766 |  -27.97 3130 |  Alcorn
2985  Cam Estevez               =  -2.32      153  |   -1.73 3067 |   -0.59 2328 |  -29.10 3139 |  Wagner
2986  Andre Ngomabie            =  -2.32       68  |   -0.73 2441 |   -1.59 3035 |  -28.17 3131 |  South Carolina St.
2987  Ethan Blackmon            =  -2.32       75  |   -1.53 3005 |   -0.78 2513 |  -18.67 2881 |  Louisiana Tech
2988  Geoff Sprouse             =  -2.32      238  |   -1.33 2918 |   -0.99 2703 |  -17.84 2852 |  Mercyhurst
2989  Pearse McGuinn            =  -2.32      105  |   -0.15 1814 |   -2.17 3160 |  -25.83 3101 |  Stonehill
2990  Kendall Blue              =  -2.32      146  |   -0.64 2350 |   -1.69 3075 |   -8.97 2361 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Makoi Mabor Makoi         =  -2.32      187  |   -1.29 2885 |   -1.04 2743 |  -16.05 2773 |  Mercer
2992  Jon Carroll               =  -2.32      213  |   -1.22 2838 |   -1.11 2796 |   -6.29 2121 |  Drake
2993  John St. Germain III      =  -2.33      131  |   -2.30 3166 |   -0.03 1668 |  -20.61 2948 |  Holy Cross
2994  Marcus Hall               =  -2.33      246  |   -0.63 2344 |   -1.70 3080 |  -13.00 2622 |  Green Bay
2995  Jordan Pennick            =  -2.34      243  |   -1.19 2826 |   -1.15 2821 |  -10.72 2488 |  Navy
2996  Jacob Wassler             =  -2.34      190  |   -0.40 2102 |   -1.94 3128 |  -18.46 2872 |  Bellarmine
2997  Camden Thompson           =  -2.34      212  |   -0.59 2300 |   -1.75 3095 |  -22.65 3024 |  Oakland
2998  Cam Amboree               =  -2.35      101  |   -1.09 2762 |   -1.26 2885 |  -36.40 3184 |  Southern U.
2999  Jaden Ellis               =  -2.35      116  |   -1.45 2973 |   -0.90 2616 |  -17.26 2828 |  Army West Point
3000  Juok Riak                 =  -2.35       85  |   -0.84 2574 |   -1.51 3012 |  -29.53 3143 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Ethan Duncan              =  -2.35      148  |   -1.13 2787 |   -1.22 2860 |  -12.67 2598 |  California Baptist
3002  Derrian Ford              =  -2.36      229  |   -0.58 2289 |   -1.78 3102 |   -8.20 2293 |  Temple
3003  Shelton Henton            =  -2.37      125  |   -1.22 2840 |   -1.15 2823 |  -13.46 2648 |  Lafayette
3004  Petar Ivancic             =  -2.37       94  |   -1.47 2978 |   -0.90 2623 |  -13.18 2631 |  CSU Bakersfield
3005  Titas Sargiunas           =  -2.37      283  |   -1.15 2803 |   -1.22 2856 |  -12.97 2618 |  Lipscomb
3006  Anthony Arrington, Jr.    =  -2.37      180  |   -1.12 2780 |   -1.25 2880 |  -15.12 2741 |  Mount St. Mary's
3007  London Maiden             =  -2.38      194  |   -1.70 3059 |   -0.67 2409 |  -21.15 2970 |  Detroit Mercy
3008  Teon Tindal               =  -2.38       96  |   -1.25 2855 |   -1.12 2807 |  -21.69 2984 |  South Carolina St.
3009  Zach Kraft                =  -2.38      194  |   -0.76 2473 |   -1.62 3046 |   -8.78 2346 |  North Dakota
3010  Jess Esso Essis           =  -2.38      145  |   -2.14 3145 |   -0.24 1929 |  -19.32 2909 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Ty Bevins                 =  -2.38      239  |   -0.56 2266 |   -1.82 3108 |  -21.78 2989 |  Rider
3012  Kenneth Chime             =  -2.39      206  |   -0.43 2140 |   -1.96 3133 |  -16.54 2793 |  West Ga.
3013  Olavi Suutela             =  -2.40       86  |   -0.09 1740 |   -2.31 3175 |  -18.68 2882 |  UC San Diego
3014  Justin Jones              =  -2.40      175  |   -2.41 3175 |   +0.01 1620 |  -24.98 3087 |  Norfolk St.
3015  Christian Valarezo        =  -2.41      131  |   -0.43 2145 |   -1.98 3140 |  -19.31 2908 |  West Florida
3016  Sean Van Dorn Jr.         =  -2.42       78  |   -0.23 1905 |   -2.19 3163 |  -43.02 3201 |  Southern U.
3017  Trenton Walters           =  -2.42       91  |   -1.75 3071 |   -0.67 2406 |  -25.36 3094 |  Niagara
3018  Augustine Ekwe            =  -2.42      234  |   -1.17 2822 |   -1.25 2877 |  -18.92 2894 |  Weber St.
3019  Denver Anglin             =  -2.43      215  |   -0.77 2483 |   -1.67 3064 |  -10.08 2449 |  Merrimack
3020  Jo Van Buggenhout         =  -2.43       92  |   -1.56 3015 |   -0.88 2590 |  -21.70 2986 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Jamyron Keller            =  -2.44      169  |   -1.46 2974 |   -0.98 2695 |  -16.54 2792 |  Louisiana
3022  Jah-Mel Bruce             =  -2.44      131  |   -1.35 2927 |   -1.08 2778 |  -20.51 2945 |  Nicholls
3023  Andre Pasha               =  -2.44      214  |   -1.71 3061 |   -0.73 2463 |  -11.61 2544 |  Bryant
3024  J.C. Riley Jr.            =  -2.44       79  |   -0.41 2114 |   -2.03 3144 |  -31.84 3161 |  Norfolk St.
3025  Adam Boyd                 =  -2.45      138  |   -1.56 3016 |   -0.89 2603 |   -9.05 2371 |  Louisiana Tech
3026  Andrew Nagy               =  -2.45      165  |   -1.50 2990 |   -0.95 2666 |  -17.12 2819 |  North Dakota St.
3027  John Roland               =  -2.45       84  |   -0.76 2472 |   -1.69 3076 |  -23.87 3053 |  William & Mary
3028  Royal Blue Smith          =  -2.45      122  |   -0.53 2243 |   -1.92 3123 |  -10.49 2473 |  Arkansas St.
3029  Chase Dawson              =  -2.46      219  |   +0.02 1606 |   -2.47 3187 |  -17.01 2816 |  Morehead St.
3030  Rob Diaz III              =  -2.46      240  |   -0.78 2502 |   -1.68 3068 |  -13.21 2632 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Nate Fouts                =  -2.46      200  |   -1.04 2740 |   -1.41 2963 |  -16.82 2806 |  Canisius
3032  Daniel Michelini-Jackson  =  -2.46      167  |   -1.17 2821 |   -1.29 2902 |  -18.72 2886 |  A&M-Corpus Christi
3033  Jahmari Hamilton-Brown    =  -2.47      103  |   -1.21 2834 |   -1.26 2883 |  -45.36 3203 |  Ark.-Pine Bluff
3034  Devin Dinkins             =  -2.47       92  |   -1.77 3081 |   -0.70 2425 |  -20.05 2933 |  Delaware
3035  Miles Webb                =  -2.47      198  |   -0.84 2568 |   -1.63 3053 |  -13.57 2657 |  USC Upstate
3036  Devon Arlington           =  -2.47      172  |   -1.85 3103 |   -0.62 2361 |  -20.91 2959 |  Stonehill
3037  Sebastien Emenalo         =  -2.48      127  |   -2.00 3130 |   -0.48 2218 |  -25.11 3091 |  Loyola Maryland
3038  Jacoi Hutchinson          =  -2.49      244  |   -1.51 2997 |   -0.99 2702 |  -12.13 2565 |  Troy
3039  Caden Hawkins             =  -2.52       69  |   -0.76 2478 |   -1.75 3097 |  -23.56 3046 |  Southern Ill.
3040  Kelcy Phipps              =  -2.52      223  |   -1.38 2941 |   -1.14 2816 |  -13.04 2625 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Ayden Carter              =  -2.52      194  |   -0.20 1876 |   -2.32 3178 |  -21.07 2967 |  Detroit Mercy
3042  Roman Miller              =  -2.53       71  |   -0.77 2495 |   -1.75 3096 |  -37.29 3187 |  Stetson
3043  Alphonzo Billups III      =  -2.54      269  |   -1.08 2755 |   -1.46 2991 |   -7.34 2214 |  Longwood
3044  Langston Reynolds         =  -2.54      189  |   -2.22 3152 |   -0.32 2037 |  -18.18 2861 |  Northern Colo.
3045  Jalen Griffith            =  -2.55      117  |   -1.50 2994 |   -1.04 2747 |  -26.62 3115 |  Eastern Wash.
3046  Joshua DeCady             =  -2.55      212  |   -1.25 2849 |   -1.30 2912 |  -13.37 2641 |  Hofstra
3047  Chris Fields Jr.          =  -2.55      323  |   -0.58 2280 |   -1.98 3138 |  -21.60 2983 |  Oakland
3048  Tayshaun Wells            =  -2.55      152  |   -0.93 2636 |   -1.63 3048 |  -23.54 3045 |  Gardner-Webb
3049  Jackson Furman            =  -2.56      190  |   -0.93 2633 |   -1.63 3052 |  -19.91 2930 |  Southeastern La.
3050  John Broom                =  -2.59      249  |   +0.29 1315 |   -2.88 3200 |   -8.00 2273 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Dylan Warlick             =  -2.60      227  |   -1.30 2896 |   -1.30 2909 |  -20.32 2941 |  Weber St.
3052  Jackson Seastrunk         =  -2.60       86  |   -1.02 2715 |   -1.59 3034 |  -21.40 2974 |  Bradley
3053  Dyllan Thompson           =  -2.61      110  |   -0.69 2397 |   -1.92 3124 |  -25.96 3103 |  Weber St.
3054  Tybo Bailey               =  -2.61      136  |   -1.64 3042 |   -0.96 2679 |  -22.11 3003 |  Southeastern La.
3055  Kyle Pock                 =  -2.61       73  |   -0.95 2663 |   -1.66 3061 |  -27.13 3122 |  UNI
3056  Khalil Badru              =  -2.62      143  |   -0.46 2170 |   -2.16 3159 |  -13.97 2681 |  Vermont
3057  Jayden Moore              =  -2.62      132  |   -1.60 3031 |   -1.02 2733 |  -15.10 2738 |  North Dakota
3058  Manning Shareef           =  -2.63      131  |   -0.89 2611 |   -1.73 3091 |  -22.93 3031 |  Northern Colo.
3059  Ibrahima Traore           =  -2.64      170  |   -2.27 3160 |   -0.36 2094 |  -12.36 2580 |  Morgan St.
3060  Deven Bates               =  -2.64       81  |   -1.36 2933 |   -1.27 2896 |  -20.80 2955 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Ty Francis                =  -2.64      227  |   -1.84 3100 |   -0.80 2534 |  -15.48 2752 |  Le Moyne
3062  Braylon Johnson           =  -2.64      110  |   -1.02 2717 |   -1.63 3050 |  -42.00 3200 |  Ark.-Pine Bluff
3063  Sadiku Ibine Ayo          =  -2.65      151  |   -1.10 2764 |   -1.55 3023 |  -14.30 2699 |  Iona
3064  Quron Elliott             =  -2.65      179  |   -0.36 2054 |   -2.28 3173 |  -14.26 2696 |  Manhattan
3065  Cham Okey                 =  -2.65      174  |   -1.58 3025 |   -1.07 2771 |  -19.41 2912 |  LSU New Orleans
3066  Julien Smith              =  -2.66       72  |   -3.10 3201 |   +0.44 1073 |  -29.86 3145 |  Mount St. Mary's
3067  Xavier Spencer            =  -2.66      201  |   -2.01 3133 |   -0.66 2389 |  -15.93 2766 |  Lindenwood
3068  Eddie Cooke III           =  -2.67      164  |   -2.79 3193 |   +0.12 1474 |  -20.95 2963 |  Robert Morris
3069  Warren Marshall IV        =  -2.67      192  |   -1.62 3034 |   -1.05 2758 |  -24.12 3061 |  Oakland
3070  Devin Booker              =  -2.68      172  |   -0.93 2641 |   -1.74 3093 |  -13.81 2672 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Justin Page               =  -2.68      143  |   -0.45 2159 |   -2.24 3168 |  -32.25 3164 |  Southern U.
3072  Godswill Erheriene        =  -2.69      205  |   -1.26 2858 |   -1.44 2983 |  -19.90 2929 |  UIW
3073  Trevor Hennig             =  -2.70      165  |   -1.08 2758 |   -1.62 3043 |  -11.09 2502 |  ETSU
3074  Nigel Thomas              =  -2.70      126  |   -1.49 2985 |   -1.22 2855 |  -35.39 3181 |  Alcorn
3075  Josiah Dunham             =  -2.71      150  |   -1.86 3105 |   -0.86 2572 |  -21.79 2991 |  Southern Ind.
3076  Trent Edwards             =  -2.71      218  |   -3.02 3200 |   +0.30 1244 |  -11.04 2500 |  Morgan St.
3077  Tristen Wilson            =  -2.73      275  |   -2.36 3172 |   -0.37 2101 |  -15.31 2746 |  Holy Cross
3078  Tanner Cuff               =  -2.73      144  |   -1.41 2952 |   -1.32 2922 |  -11.10 2503 |  Hawaii
3079  Geon Hutchins             =  -2.73      165  |   -1.97 3124 |   -0.77 2493 |  -16.99 2814 |  UNI
3080  Jamie Phillips Jr.        =  -2.74      207  |   +0.29 1313 |   -3.03 3203 |  -19.83 2927 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Ta'Zir Smith              =  -2.74      184  |   -1.98 3127 |   -0.76 2489 |  -20.23 2939 |  Robert Morris
3082  Victor Vanderstraeten     =  -2.75      322  |   -1.17 2820 |   -1.57 3031 |  -14.14 2689 |  NJIT
3083  Jaylen Wharton            =  -2.76       97  |   -1.42 2957 |   -1.34 2926 |  -37.54 3188 |  Prairie View
3084  Luke Soden                =  -2.76      218  |   -0.11 1765 |   -2.65 3193 |  -19.52 2914 |  Bucknell
3085  JR Bartelus               =  -2.77      151  |   -2.13 3143 |   -0.64 2375 |  -22.51 3019 |  North Florida
3086  Tajae Jones               =  -2.78      107  |   -1.63 3039 |   -1.14 2818 |  -36.72 3185 |  Wagner
3087  Brett Wright              =  -2.78      127  |   -0.47 2178 |   -2.31 3177 |  -20.65 2949 |  Long Beach St.
3088  Steven Huan               =  -2.80       76  |   -2.51 3181 |   -0.29 1983 |  -32.87 3171 |  UMBC
3089  Josiah Coleman            =  -2.81      192  |   -3.79 3207 |   +0.98  525 |   -9.71 2420 |  New Hampshire
3090  Cole Farrell              =  -2.81      174  |   -1.92 3117 |   -0.89 2601 |  -19.58 2915 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  JJ Starling               =  -2.82      186  |   -1.59 3027 |   -1.23 2866 |  -17.18 2824 |  Buffalo
3092  Rocco Lamuno              =  -2.82      265  |   -1.14 2795 |   -1.68 3069 |  -19.04 2898 |  Bucknell
3093  Ken Walker                =  -2.82      112  |   -1.51 2998 |   -1.31 2917 |  -24.26 3063 |  Saint Peter's
3094  Tyrell Bowles             =  -2.84      199  |   -2.82 3194 |   -0.02 1660 |  -16.68 2802 |  LIU
3095  Rocco Awad                =  -2.84      181  |   -2.31 3168 |   -0.53 2273 |  -19.70 2920 |  NJIT
3096  Luke Mayberry             =  -2.87      130  |   -1.91 3115 |   -0.96 2678 |  -21.91 2995 |  Navy
3097  Caleb Williams            =  -2.87      180  |   -0.89 2606 |   -1.99 3142 |  -22.24 3005 |  Jacksonville
3098  Jude Haigh                =  -2.87      135  |   -1.45 2972 |   -1.42 2971 |  -24.36 3064 |  Holy Cross
3099  Aaron Hall                =  -2.88       92  |   -2.15 3147 |   -0.73 2466 |  -37.69 3190 |  Southern U.
3100  Jaylen Cross              =  -2.88      200  |   -1.84 3101 |   -1.04 2746 |  -17.17 2821 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Noah Limol                =  -2.88       79  |   -1.47 2979 |   -1.42 2967 |  -29.48 3142 |  Mount St. Mary's
3102  Trey Perry                =  -2.90      233  |   -1.67 3053 |   -1.22 2859 |  -16.61 2796 |  Coastal Carolina
3103  Jermaine Coleman          =  -2.90      101  |   -1.62 3032 |   -1.29 2903 |  -27.50 3125 |  Youngstown St.
3104  Rex Stirling              =  -2.91      101  |   -1.65 3043 |   -1.27 2888 |  -34.23 3176 |  Jacksonville
3105  Tory James Jr.            =  -2.92      180  |   -1.65 3044 |   -1.27 2894 |  -29.87 3146 |  Mississippi Val.
3106  Willie Foster             =  -2.93      222  |   -1.66 3049 |   -1.27 2895 |  -16.16 2779 |  Northern Ky.
3107  Treven Raymon             =  -2.96      106  |   -1.79 3084 |   -1.18 2837 |  -24.87 3084 |  South Carolina St.
3108  Dani Pounds               =  -2.98      114  |   -2.14 3144 |   -0.84 2560 |  -24.56 3070 |  Louisiana
3109  Kaden Rickard             =  -2.98      111  |   -1.49 2986 |   -1.50 3003 |  -13.02 2623 |  Kennesaw St.
3110  Nathan Ojukwu             =  -2.98      108  |   -0.81 2542 |   -2.17 3161 |  -27.52 3126 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Kean Webb                 =  -2.99       95  |   -1.70 3058 |   -1.29 2906 |  -30.68 3152 |  UAlbany
3112  Mario Tatum, Jr.          =  -3.01      288  |   -1.14 2791 |   -1.87 3115 |  -15.11 2739 |  NJIT
3113  Antonio Baker Jr.         =  -3.01       96  |   -1.01 2709 |   -2.00 3143 |  -37.59 3189 |  Florida A&M
3114  Dorian McMillian          =  -3.01      275  |   -2.60 3186 |   -0.41 2148 |  -22.24 3006 |  Jackson St.
3115  Devin Davenport           =  -3.04      108  |   -1.64 3040 |   -1.40 2957 |  -39.75 3196 |  Eastern Ill.
3116  Tyler Spratt              =  -3.05      233  |   -1.39 2943 |   -1.66 3059 |  -22.28 3010 |  Detroit Mercy
3117  Bahsil Laster             =  -3.05      230  |   -1.27 2866 |   -1.79 3103 |  -23.87 3052 |  Norfolk St.
3118  Jayme Mitchell Jr.        =  -3.07      147  |   -2.36 3171 |   -0.72 2453 |  -22.78 3028 |  Hampton
3119  Darrion Sutton            =  -3.08      140  |   -1.15 2800 |   -1.93 3125 |  -24.40 3066 |  Southeast Mo. St.
3120  Andrew Crawford           =  -3.09      158  |   -2.58 3184 |   -0.51 2251 |  -22.72 3026 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Armari Carraway           =  -3.10       97  |   -1.19 2827 |   -1.90 3121 |  -31.55 3160 |  Chicago St.
3122  Christian Richardson      =  -3.10      146  |   -1.31 2900 |   -1.79 3105 |  -38.80 3194 |  Alcorn
3123  Preist Ryan               =  -3.11      261  |   -2.01 3134 |   -1.10 2788 |  -16.23 2784 |  Canisius
3124  Jason Kimbrough Jr.       =  -3.11      266  |   -0.79 2510 |   -2.33 3179 |  -23.27 3038 |  Texas Southern
3125  Tayvion Tangiora          =  -3.12       72  |   -1.62 3033 |   -1.50 3006 |  -38.22 3192 |  Morehead St.
3126  Jordan Skyers             =  -3.12      244  |   -1.70 3060 |   -1.42 2968 |  -23.22 3037 |  Norfolk St.
3127  Lance Stone               =  -3.14      195  |   -1.25 2852 |   -1.89 3117 |  -24.07 3056 |  Detroit Mercy
3128  Davius Loury              =  -3.14      101  |   -1.70 3057 |   -1.45 2987 |  -32.10 3163 |  Chicago St.
3129  Tai Hamilton              =  -3.16      100  |   -1.93 3120 |   -1.23 2862 |  -28.33 3133 |  Winthrop
3130  Jacen Holloway            =  -3.16      268  |   -2.43 3177 |   -0.73 2467 |  -11.18 2512 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Matt Anglo                =  -3.17      131  |   -1.22 2842 |   -1.94 3130 |  -34.37 3177 |  Mississippi Val.
3132  Ben Pearce                =  -3.20      299  |   -1.76 3074 |   -1.43 2979 |  -12.31 2578 |  Manhattan
3133  Drew McKenna              =  -3.20      170  |   -3.45 3204 |   +0.25 1302 |  -14.80 2723 |  New Hampshire
3134  Gabe Pickens              =  -3.21       90  |   -0.84 2566 |   -2.37 3180 |  -28.33 3132 |  New Mexico St.
3135  Kaden Stuckey             =  -3.21      109  |   -1.04 2731 |   -2.17 3162 |  -32.65 3168 |  Le Moyne
3136  Taj Bryant                =  -3.23      143  |   -3.01 3199 |   -0.22 1903 |  -33.91 3174 |  Wagner
3137  Mark Butler               =  -3.27      215  |   -2.07 3140 |   -1.20 2845 |  -26.57 3113 |  Rider
3138  Josh Pratt                =  -3.27      180  |   -1.93 3119 |   -1.35 2931 |   -8.25 2298 |  Columbia
3139  Kehlin Farooq             =  -3.28      230  |   -0.43 2138 |   -2.85 3199 |  -25.45 3095 |  Texas Southern
3140  Jhace Johnson             =  -3.29      172  |   -1.63 3037 |   -1.66 3060 |  -18.61 2878 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Vince Buzelis             =  -3.29      235  |   -1.37 2938 |   -1.91 3122 |  -10.32 2459 |  South Dakota
3142  Chas Lewless              =  -3.29      219  |   -1.91 3114 |   -1.39 2950 |  -18.09 2860 |  West Ga.
3143  Xavier Istomin-Monroe     =  -3.29      139  |   -1.35 2926 |   -1.94 3129 |  -30.86 3155 |  Detroit Mercy
3144  Jackson Skipper           =  -3.30      151  |   -1.26 2857 |   -2.04 3145 |  -24.63 3073 |  Gardner-Webb
3145  Nassim Mashhour           =  -3.31      315  |   -0.84 2571 |   -2.47 3186 |  -23.29 3039 |  Oakland
3146  Cahmai Crosby             =  -3.31      189  |   -1.63 3036 |   -1.68 3067 |  -20.94 2960 |  Omaha
3147  Tymias Williams           =  -3.32      239  |   -1.54 3008 |   -1.78 3101 |  -28.70 3135 |  Mississippi Val.
3148  John Kelly                =  -3.32      206  |   -2.14 3146 |   -1.18 2840 |  -20.79 2954 |  NJIT
3149  Nikk Williams             =  -3.34      149  |   -2.62 3188 |   -0.71 2450 |  -30.72 3153 |  Jackson St.
3150  Nick Jones                =  -3.35      125  |   -1.65 3045 |   -1.70 3078 |  -28.80 3137 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Deraje Agbaosi            =  -3.37      209  |   -2.85 3196 |   -0.51 2258 |  -22.54 3020 |  Mercyhurst
3152  Flash Burton              =  -3.37      231  |   -2.17 3149 |   -1.20 2844 |  -20.12 2936 |  UMBC
3153  Killian Gribben           =  -3.38      144  |   -2.37 3173 |   -1.01 2725 |  -21.97 2998 |  Maine
3154  Khalil Farmer             =  -3.39      242  |   -1.27 2867 |   -2.12 3157 |  -24.77 3077 |  Rider
3155  Ben Kalonji               =  -3.40      160  |   -2.03 3136 |   -1.37 2943 |  -24.09 3057 |  Chicago St.
3156  Jalen Brown               =  -3.41      115  |   -1.58 3024 |   -1.84 3111 |  -29.32 3140 |  Montana
3157  Everett Barnes            =  -3.42      130  |   -2.29 3161 |   -1.13 2812 |  -29.94 3148 |  Loyola Maryland
3158  Devin Ceaser              =  -3.42      186  |   -2.59 3185 |   -0.84 2556 |  -21.06 2966 |  UMBC
3159  Juaquin Dixon             =  -3.42      149  |   -2.29 3163 |   -1.13 2809 |  -24.11 3060 |  West Ga.
3160  Tanner Vogel              =  -3.44      174  |   -1.01 2712 |   -2.43 3183 |  -33.71 3172 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Calvin Sirmans            =  -3.47      248  |   -1.35 2923 |   -2.12 3156 |  -32.66 3169 |  Alcorn
3162  Elijah Elliott            =  -3.47      169  |   -1.32 2908 |   -2.15 3158 |  -21.44 2977 |  North Florida
3163  Josh Powell               =  -3.50      148  |   -1.77 3077 |   -1.73 3089 |  -36.89 3186 |  Alcorn
3164  Gabriel Martinez          =  -3.50      210  |   -1.52 3001 |   -1.98 3141 |  -30.78 3154 |  Mississippi Val.
3165  Kahlil Singleton          =  -3.50      186  |   -1.94 3121 |   -1.57 3030 |  -23.20 3036 |  LSU New Orleans
3166  B.J. Davis-Ray            =  -3.51      264  |   -2.15 3148 |   -1.36 2940 |  -14.91 2729 |  Northern Ky.
3167  Jinwoo Kim                =  -3.55      265  |   -1.60 3030 |   -1.95 3131 |  -16.00 2769 |  Navy
3168  Rayvon Griffith           =  -3.57      155  |   -0.32 1991 |   -3.25 3205 |  -24.45 3068 |  Cleveland St.
3169  Bryan Akanmu              =  -3.59       68  |   -1.16 2807 |   -2.43 3184 |  -46.96 3205 |  Chicago St.
3170  CJ Smith                  =  -3.63      196  |   -1.81 3092 |   -1.82 3107 |  -39.30 3195 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Danny Stephens            =  -3.64      200  |   -2.48 3178 |   -1.17 2832 |  -16.41 2786 |  Western Ill.
3172  Alvin Cole                =  -3.65      205  |   -2.90 3197 |   -0.75 2487 |  -27.33 3123 |  UMES
3173  Nicholas McLean           =  -3.69      160  |   -1.45 2966 |   -2.25 3170 |  -22.38 3013 |  Queens (NC)
3174  Jalen Tatum               =  -3.69      255  |   -2.31 3167 |   -1.39 2951 |  -36.11 3183 |  Ark.-Pine Bluff
3175  Aidan Richard             =  -3.74      274  |   -2.92 3198 |   -0.82 2544 |  -17.66 2844 |  Holy Cross
3176  Pavle Stosic              =  -3.75      110  |   -1.63 3038 |   -2.12 3155 |  -34.60 3178 |  FDU
3177  Brandon Weston            =  -3.77      174  |   -1.89 3113 |   -1.88 3116 |  -17.66 2843 |  Southern Miss.
3178  James Jones               =  -3.78      171  |   -2.22 3154 |   -1.55 3025 |  -21.14 2969 |  Central Conn. St.
3179  Braylhan Thomas           =  -3.78      177  |   -2.20 3151 |   -1.58 3033 |  -34.65 3179 |  Alcorn
3180  Ries Naugle               =  -3.82      276  |   -1.86 3106 |   -1.96 3134 |  -13.92 2677 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Grant Whitaker            =  -3.84      115  |   -1.18 2823 |   -2.66 3194 |  -34.19 3175 |  Bellarmine
3182  Jordan Muller             =  -3.84      209  |   -1.87 3107 |   -1.97 3136 |  -14.62 2715 |  California Baptist
3183  Bryce Baker               =  -3.86      264  |   -1.17 2814 |   -2.69 3195 |  -25.97 3104 |  Rider
3184  Jai’chaunn Hayes          =  -3.87      196  |   -1.97 3123 |   -1.90 3120 |  -39.78 3197 |  Ark.-Pine Bluff
3185  Saadiq Moore              =  -3.89      173  |   -2.27 3159 |   -1.61 3042 |  -30.33 3150 |  UMES
3186  Dayjaun Anderson          =  -3.91      331  |   -1.41 2953 |   -2.49 3189 |  -22.16 3004 |  ULM
3187  Malek Robinson            =  -3.99      216  |   -1.68 3055 |   -2.31 3176 |  -22.39 3015 |  Chicago St.
3188  Clarence Massamba         =  -3.99      173  |   -2.35 3170 |   -1.65 3056 |  -14.11 2686 |  UC Davis
3189  Daniel Dormu              =  -4.04      179  |   -1.81 3091 |   -2.23 3167 |  -33.90 3173 |  Southern U.
3190  Jahseem Felton            =  -4.05      135  |   -1.85 3104 |   -2.20 3165 |  -41.08 3199 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Jesse Mcintosh            =  -4.06      121  |   -0.20 1865 |   -3.86 3207 |  -26.84 3118 |  William & Mary
3192  Marqueas Bell             =  -4.27      174  |   -1.79 3085 |   -2.48 3188 |  -25.05 3089 |  Southeast Mo. St.
3193  Carter Berg-McLean        =  -4.28      210  |   -2.52 3182 |   -1.76 3099 |  -24.59 3072 |  Loyola Maryland
3194  Trey Thomas               =  -4.30      253  |   -2.23 3156 |   -2.07 3148 |  -32.42 3166 |  Alcorn
3195  Jaden Kempson             =  -4.32      211  |   -2.70 3191 |   -1.62 3045 |  -29.91 3147 |  Florida A&M
3196  Kalli Johnson             =  -4.33      148  |   -1.77 3079 |   -2.56 3191 |  -45.20 3202 |  Ark.-Pine Bluff
3197  Jaden Miller              =  -4.39      153  |   -0.94 2650 |   -3.44 3206 |  -41.05 3198 |  Eastern Ill.
3198  Micah Bell                =  -4.40      158  |   -2.67 3190 |   -1.73 3088 |  -35.60 3182 |  Prairie View
3199  Trenton Ruth              =  -4.50      179  |   -2.23 3155 |   -2.27 3172 |  -28.91 3138 |  Stonehill
3200  Patrick O'Brien           =  -4.51      162  |   -3.50 3205 |   -1.00 2715 |  -31.29 3159 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Karris Bilal              =  -4.51      316  |   -2.82 3195 |   -1.68 3073 |  -24.83 3080 |  Texas Southern
3202  Clinton Efinda            =  -4.51      262  |   -1.76 3076 |   -2.74 3197 |  -19.61 2916 |  Canisius
3203  MACALEAB.RICH             =  -4.73      139  |   -2.51 3179 |   -2.22 3166 |  -46.73 3204 |  Ark.-Pine Bluff
3204  Ma'Kye Taylor             =  -5.03      222  |   -3.43 3202 |   -1.60 3038 |  -37.70 3191 |  Alcorn
3205  Markus Blackwell          =  -5.11       98  |   -3.44 3203 |   -1.67 3065 |  -52.37 3207 |  Eastern Ill.
3206  Daisean Williford         =  -5.31      212  |   -2.58 3183 |   -2.73 3196 |  -31.97 3162 |  Florida A&M
3207  Creed Williamson          =  -6.58      227  |   -3.61 3206 |   -2.97 3201 |  -47.34 3206 |  Ark.-Pine Bluff
```
