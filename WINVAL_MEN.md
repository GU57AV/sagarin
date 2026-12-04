# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-03. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 03 Thursday, 1439 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 64+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.2 points
per 40 minutes; pace = 70.2 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Quinn Ellis               =  +6.73      302  |   +3.88    3 |   +2.85   12 |  +27.35   52 |  St. John's (NY)
   2  Tyler Tanner              =  +6.27      283  |   +2.78   37 |   +3.50    5 |  +32.04   17 |  Vanderbilt
   3  Andrej Stojakovic         =  +6.03      247  |   +5.06    1 |   +0.96  560 |  +34.53    8 |  Illinois
   4  Motiejus Krivas           =  +5.84      264  |   +3.67    8 |   +2.17   59 |  +25.58   81 |  Arizona
   5  Dedan Thomas Jr.          =  +5.59      270  |   +2.93   31 |   +2.66   21 |  +29.28   33 |  Houston
   6  Asim Djulovic             =  +5.34      242  |   +3.78    4 |   +1.57  217 |  +23.61  123 |  Butler
   7  Thijs De Ridder           =  +5.12      285  |   +3.13   21 |   +1.99   93 |  +25.06   89 |  Virginia
   8  Toni Bryant               =  +5.07      239  |   +2.43   78 |   +2.64   25 |  +32.96   13 |  Missouri
   9  Isaac Asuma               =  +5.05      279  |   +3.00   25 |   +2.04   82 |  +20.58  196 |  Minnesota
  10  Cayden Boozer             =  +4.96      177  |   +2.45   75 |   +2.51   32 |  +26.70   65 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Donovan Dent              =  +4.92      329  |   +2.08  136 |   +2.84   13 |  +23.28  128 |  LSU
  12  Austin Goosby             =  +4.86      245  |   +1.12  563 |   +3.74    2 |  +29.19   34 |  Texas
  13  Brady Koehler             =  +4.84      292  |   +3.73    7 |   +1.10  452 |  +19.01  249 |  Notre Dame
  14  Joseph Tugler             =  +4.83      217  |   +2.59   57 |   +2.24   50 |  +29.81   30 |  Houston
  15  Simon Majok               =  +4.82      139  |   +1.77  237 |   +3.05    7 |  +31.93   19 |  Nevada
  16  Jaeden Mustaf             =  +4.76      257  |   +1.80  224 |   +2.96    9 |  +29.03   36 |  Indiana
  17  Tomislav Ivisic           =  +4.72      192  |   +3.74    6 |   +0.97  547 |  +36.20    4 |  Illinois
  18  Jermaine O'Neal Jr.       =  +4.69      142  |   +2.46   73 |   +2.24   51 |  +35.94    5 |  SMU
  19  Sebastian Williams-Adams  =  +4.68      216  |   +2.79   36 |   +1.89  126 |  +33.34   12 |  Vanderbilt
  20  Zavier Zens               =  +4.65      205  |   +3.22   17 |   +1.43  272 |  +33.67   11 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Eric Dailey Jr.           =  +4.59      253  |   +2.53   61 |   +2.06   78 |  +26.80   63 |  UCLA
  22  Shelton Henderson         =  +4.59      301  |   +0.84  784 |   +3.75    1 |  +25.61   80 |  Miami (FL)
  23  Quentin Coleman           =  +4.58      211  |   +4.09    2 |   +0.48 1029 |  +31.30   21 |  Illinois
  24  Sam Lewis                 =  +4.57      286  |   +2.24  105 |   +2.33   42 |  +23.07  136 |  Virginia
  25  Tounde Yessoufou          =  +4.46      231  |   +2.00  158 |   +2.47   33 |  +26.69   66 |  St. John's (NY)
  26  Darren Harris             =  +4.44      267  |   +3.57   10 |   +0.86  647 |  +27.22   54 |  Indiana
  27  J.P. Estrella             =  +4.41      246  |   +3.59    9 |   +0.82  684 |  +14.69  435 |  Michigan
  28  Tre Singleton             =  +4.40      240  |   +1.52  334 |   +2.88   11 |  +20.17  210 |  Iowa St.
  29  Amari Allen               =  +4.39      271  |   +2.43   79 |   +1.96  102 |  +13.84  497 |  Alabama
  30  Alijah Arenas             =  +4.38      292  |   +2.68   44 |   +1.70  183 |  +21.01  184 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Baye Ndongo               =  +4.37      268  |   +2.25  103 |   +2.12   68 |  +20.42  204 |  Pittsburgh
  32  Ethan Brown               =  +4.35      230  |   +3.24   16 |   +1.11  445 |  +32.17   15 |  Illinois
  33  Michael Ruzic             =  +4.31      218  |   +2.32   92 |   +1.99   94 |  +28.68   40 |  LSU
  34  Chandler Bing             =  +4.29      229  |   +2.99   26 |   +1.30  332 |  +30.67   25 |  Vanderbilt
  35  Jeremy Dent-Smith         =  +4.27      245  |   +3.25   15 |   +1.03  507 |  +18.93  252 |  Saint Mary's (CA)
  36  Kael Combs                =  +4.26      134  |   +2.23  109 |   +2.03   84 |  +34.04   10 |  Iowa
  37  Pryce Sandfort            =  +4.25      246  |   +3.76    5 |   +0.49 1021 |  +22.96  138 |  Nebraska
  38  Jaylen Petty              =  +4.24      243  |   +2.02  152 |   +2.22   53 |  +25.83   77 |  UCLA
  39  Jalil Bethea              =  +4.20      178  |   +2.05  149 |   +2.15   62 |  +25.28   86 |  Pittsburgh
  40  Adam Clark                =  +4.15      254  |   +1.71  259 |   +2.44   36 |  +21.11  179 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Tyran Stokes              =  +4.11      185  |   +1.65  279 |   +2.46   34 |  +24.64   99 |  Kansas
  42  Isaiah Johnson            =  +4.10      262  |   +2.23  108 |   +1.87  132 |  +23.80  115 |  Texas
  43  Ace Glass III             =  +4.09      213  |   +2.23  110 |   +1.86  134 |  +32.21   14 |  Vanderbilt
  44  Brandon Williams          =  +4.04      164  |   +2.08  137 |   +1.96  103 |  +34.93    7 |  UCLA
  45  Jeremy Fears Jr.          =  +4.03      233  |   +1.91  185 |   +2.12   69 |  +19.63  228 |  Michigan St.
  46  Chase Foster              =  +4.03      250  |   +2.69   42 |   +1.33  316 |  +20.40  206 |  Pittsburgh
  47  Mercy Miller              =  +3.99      242  |   +3.25   14 |   +0.74  755 |  +27.33   53 |  Houston
  48  Urban Klavzar             =  +3.98      211  |   +2.64   52 |   +1.34  312 |  +17.95  294 |  Florida
  49  Peter Bandelj             =  +3.97      208  |   +1.28  463 |   +2.69   18 |  +20.54  200 |  Nevada
  50  Luka Bogavac              =  +3.96      128  |   +2.53   62 |   +1.43  270 |  +30.43   27 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Braylon Mullins           =  +3.95      182  |   +2.58   58 |   +1.37  298 |  +23.73  117 |  UConn
  52  Na'jai Hines              =  +3.94      150  |   +2.65   49 |   +1.29  337 |  +28.20   43 |  UConn
  53  David Punch               =  +3.93      250  |   +2.47   70 |   +1.46  260 |  +25.31   85 |  Texas
  54  Santiago Trouet           =  +3.90      170  |   +1.80  226 |   +2.11   71 |  +27.05   57 |  Ole Miss
  55  David Iweze               =  +3.90       96  |   +1.91  183 |   +1.99   95 |  +38.57    2 |  Cincinnati
  56  Jake Hall                 =  +3.90      223  |   +2.11  127 |   +1.78  156 |  +17.95  293 |  New Mexico
  57  Mo Dioubate               =  +3.89      227  |   +1.63  285 |   +2.26   48 |  +24.91   91 |  LSU
  58  Jalen Shelley             =  +3.89      227  |   +2.47   69 |   +1.42  279 |  +19.88  219 |  Texas A&M
  59  Ivan Kharchenkov          =  +3.85      283  |   +2.65   50 |   +1.20  398 |  +17.97  291 |  Arizona
  60  Matas Vokietaitis         =  +3.84      235  |   +1.56  319 |   +2.29   47 |  +26.39   68 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Dra Gibbs-Lawhorn         =  +3.84      217  |   +1.88  198 |   +1.97  100 |  +23.29  127 |  Texas Tech
  62  Paul Djobet               =  +3.83      266  |   +2.74   39 |   +1.09  458 |  +25.97   74 |  Texas St.
  63  Jonathan Powell           =  +3.82      325  |   +1.74  255 |   +2.09   74 |  +17.47  312 |  Pittsburgh
  64  Damarion Dennis           =  +3.82      157  |   +1.03  615 |   +2.78   16 |  +29.08   35 |  Texas Tech
  65  John Mobley Jr.           =  +3.82      288  |   +2.66   47 |   +1.16  419 |  +14.78  430 |  Ohio St.
  66  Trey Kaufman-Renn         =  +3.81      233  |   +0.91  732 |   +2.90   10 |  +21.33  173 |  Kansas
  67  Thomas Haugh              =  +3.81      289  |   +3.04   24 |   +0.77  727 |  +12.34  596 |  Florida
  68  Cooper Koch               =  +3.81      200  |   +1.93  179 |   +1.88  127 |  +25.97   75 |  Iowa
  69  Caleb Holt                =  +3.81      289  |   +2.66   46 |   +1.14  426 |  +19.69  226 |  Arizona
  70  Damon Wilkinson           =  +3.80      148  |   +2.07  139 |   +1.73  166 |  +28.71   39 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Dovydas Butka             =  +3.80      275  |   +2.15  120 |   +1.65  199 |  +17.00  338 |  Boise St.
  72  Elijah Perryman           =  +3.80      148  |   +2.35   89 |   +1.45  262 |  +26.82   61 |  Cincinnati
  73  Cruz Davis                =  +3.78      275  |   +0.54 1058 |   +3.24    6 |  +20.80  190 |  Texas Tech
  74  Juke Harris               =  +3.78      230  |   +0.98  662 |   +2.80   15 |  +18.76  257 |  Tennessee
  75  Keanu Dawes               =  +3.75      195  |   +1.77  233 |   +1.98   98 |  +23.94  111 |  Kansas
  76  Dallin Hall               =  +3.75      264  |   +3.05   23 |   +0.70  792 |  +24.41  103 |  Utah St.
  77  Layden Blocker            =  +3.74      214  |   +0.98  654 |   +2.76   17 |  +21.28  174 |  DePaul
  78  Jordan Scott              =  +3.73      186  |   +1.58  310 |   +2.16   61 |  +19.07  244 |  Michigan St.
  79  Jacob Walker              =  +3.73      242  |   +2.83   34 |   +0.90  613 |  +21.56  166 |  Oklahoma St.
  80  Sonny Wilson              =  +3.73      319  |   +2.75   38 |   +0.98  539 |  +15.50  406 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Patrick Ngongba           =  +3.71      225  |   +1.68  270 |   +2.03   86 |  +18.64  261 |  Duke
  82  Anthony Robinson II       =  +3.69      219  |   +1.97  167 |   +1.72  173 |  +22.79  141 |  Florida St.
  83  DJ Hall                   =  +3.69      251  |   +3.16   20 |   +0.53  969 |  +25.67   79 |  Texas St.
  84  Collin Chandler           =  +3.69      241  |   +3.21   19 |   +0.48 1034 |  +18.17  282 |  BYU
  85  Robert Wright III         =  +3.66      123  |   +3.22   18 |   +0.44 1068 |  +29.60   32 |  BYU
  86  Vincent Iwuchukwu         =  +3.65      220  |   +3.31   13 |   +0.34 1204 |  +19.02  248 |  Georgetown
  87  Jackson Shelstad          =  +3.64      291  |   +1.61  298 |   +2.03   87 |  +13.09  538 |  Louisville
  88  Ben Hammond               =  +3.62      245  |   +2.26  102 |   +1.35  304 |  +18.31  274 |  Virginia Tech
  89  Jayden Ross               =  +3.61      203  |   +2.05  144 |   +1.56  222 |  +21.05  182 |  UConn
  90  Kellen Pickett            =  +3.59      248  |   +2.46   72 |   +1.13  434 |  +17.10  332 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Stefan Vaaks              =  +3.59      203  |   +2.45   76 |   +1.14  432 |  +31.22   22 |  Illinois
  92  Rodney Rice               =  +3.57      302  |   +1.54  328 |   +2.03   83 |  +19.62  229 |  Southern California
  93  Jacob Cofie               =  +3.56      199  |   +1.21  509 |   +2.35   40 |  +23.68  121 |  Southern California
  94  Robert Fields             =  +3.56      221  |   +2.65   48 |   +0.91  604 |  +27.60   49 |  Texas St.
  95  Coen Carr                 =  +3.56      173  |   +1.91  186 |   +1.65  200 |  +20.89  187 |  Michigan St.
  96  Trevin Jirak              =  +3.56      132  |   +2.87   32 |   +0.69  807 |  +32.01   18 |  Iowa
  97  Narcisse Ngoy             =  +3.56      119  |   +0.58 1014 |   +2.98    8 |  +26.23   70 |  Auburn
  98  Tre White                 =  +3.51      258  |   +1.69  266 |   +1.82  146 |  +19.51  231 |  Kansas
  99  Mason Falslev             =  +3.49      257  |   +3.10   22 |   +0.39 1143 |  +24.33  105 |  Utah St.
 100  Ben Henshall              =  +3.48      191  |   +1.43  373 |   +2.05   81 |  +23.19  130 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Antwone Woolfolk          =  +3.46      165  |   +1.28  467 |   +2.19   57 |  +20.09  211 |  Miami (OH)
 102  Martin Somerville         =  +3.45      161  |   +1.99  162 |   +1.46  259 |  +23.19  131 |  West Virginia
 103  Michael Gray Jr.          =  +3.44      154  |   +1.29  460 |   +2.16   60 |  +19.83  222 |  Wichita St.
 104  Dylan Mingo               =  +3.43      193  |   +1.91  188 |   +1.52  240 |  +20.62  194 |  Baylor
 105  Bryce Lindsay             =  +3.42      236  |   +2.15  118 |   +1.26  352 |  +23.87  113 |  Indiana
 106  Joe Philon III            =  +3.42      183  |   +1.63  287 |   +1.78  157 |  +28.34   42 |  UCLA
 107  Flory Bidunga             =  +3.41      242  |   +2.96   27 |   +0.45 1062 |  +13.98  487 |  Louisville
 108  Evan Ipsaro               =  +3.40      180  |   +2.08  135 |   +1.32  322 |  +19.22  240 |  Miami (OH)
 109  Seth Trimble              =  +3.40      235  |   +2.05  148 |   +1.35  303 |  +12.44  585 |  Louisville
 110  Brayden Shorter           =  +3.40      229  |   +0.96  675 |   +2.43   37 |  +24.86   93 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Nasir Meyer               =  +3.40      231  |   +1.43  375 |   +1.97  101 |  +19.74  225 |  Wyoming
 112  Caleb Gaskins             =  +3.39      212  |   +0.98  659 |   +2.41   38 |  +30.15   28 |  Miami (FL)
 113  Mason Williams            =  +3.39      211  |   +1.72  257 |   +1.67  193 |  +19.18  241 |  Seattle U
 114  Hampton Sanders           =  +3.38      177  |   +2.51   66 |   +0.87  640 |  +17.72  302 |  Columbia
 115  Berke Buyuktuncel         =  +3.37      219  |   +2.24  104 |   +1.13  437 |  +27.68   47 |  Vanderbilt
 116  Warren Keel               =  +3.36      192  |   +1.95  173 |   +1.40  284 |   +9.05  840 |  Radford
 117  Jason Rivera-Torres       =  +3.35      196  |   +1.33  429 |   +2.03   85 |  +18.60  263 |  High Point
 118  Ryder Frost               =  +3.32      122  |   +1.52  339 |   +1.81  149 |  +32.14   16 |  George Washington
 119  Josh Clark                =  +3.32      120  |   +1.65  277 |   +1.67  190 |  +28.61   41 |  Marquette
 120  Adonis Ratliff            =  +3.32      173  |   +1.76  244 |   +1.56  225 |  +27.51   51 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Xavion Staton             =  +3.31      223  |   +2.63   53 |   +0.68  816 |  +23.30  126 |  Oregon St.
 122  Ryan Prather Jr.          =  +3.31      249  |   +1.35  421 |   +1.96  105 |  +18.01  289 |  Iowa St.
 123  Abdi Bashir Jr.           =  +3.30      227  |   +2.35   90 |   +0.95  570 |  +24.73   98 |  LSU
 124  Blake Barkley             =  +3.29      178  |   +2.24  107 |   +1.05  487 |  +20.90  186 |  Grand Canyon
 125  JJ Mandaquit              =  +3.27      282  |   +1.83  212 |   +1.45  264 |  +17.72  303 |  Arizona
 126  Tae Simmons               =  +3.26      183  |   +2.36   86 |   +0.90  608 |  +18.04  288 |  San Diego St.
 127  Brent Bland               =  +3.26      162  |   +1.96  170 |   +1.30  330 |  +27.68   48 |  Miami (FL)
 128  Nojus Indrusaitis         =  +3.26      207  |   +1.93  178 |   +1.33  317 |  +15.80  385 |  California
 129  Ethan Roberts             =  +3.26      250  |   +1.36  415 |   +1.90  123 |  +17.62  309 |  Notre Dame
 130  Jordan Butler             =  +3.25      131  |   +1.58  311 |   +1.67  187 |  +20.56  198 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Gavin Walsh               =  +3.25      248  |   +2.95   28 |   +0.30 1259 |  +13.50  517 |  UNCW
 132  Kevair Kennedy            =  +3.23      291  |   +2.45   74 |   +0.77  729 |  +13.08  539 |  Wake Forest
 133  Benjamin Bill             =  +3.20      217  |   +1.99  161 |   +1.21  379 |  +18.42  267 |  St. Bonaventure
 134  Chase McCarty             =  +3.20      150  |   +1.26  475 |   +1.94  114 |  +26.89   60 |  Houston
 135  Royce Parham              =  +3.19      246  |   +1.49  357 |   +1.70  182 |  +15.73  391 |  Marquette
 136  Moustapha Thiam           =  +3.17      196  |   +1.77  238 |   +1.40  282 |  +13.92  494 |  Michigan
 137  Tyler Tejada              =  +3.17      212  |   +1.59  305 |   +1.58  216 |  +19.45  235 |  Cincinnati
 138  Cale Jacobsen             =  +3.15      206  |   +0.86  774 |   +2.30   44 |  +20.53  201 |  Nebraska
 139  Brian Carter Jr.          =  +3.15      200  |   +1.20  515 |   +1.95  108 |  +11.86  637 |  William & Mary
 140  Chance Mallory            =  +3.14      291  |   +2.68   45 |   +0.47 1047 |  +19.48  233 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Samet Yigitoglu           =  +3.14      205  |   +1.60  303 |   +1.54  228 |  +26.81   62 |  Indiana
 142  Leroy Blyden Jr.          =  +3.14      258  |   +1.13  555 |   +2.01   91 |  +18.42  268 |  Kansas
 143  Keyshawn Hall             =  +3.13      278  |   +2.35   88 |   +0.78  724 |  +21.10  180 |  St. John's (NY)
 144  Jamichael Stillwell       =  +3.12      150  |   +1.32  441 |   +1.80  150 |  +23.03  137 |  Texas Tech
 145  Kur Teng                  =  +3.12      125  |   +2.31   94 |   +0.81  696 |  +26.09   72 |  Michigan St.
 146  Daniel Freitag            =  +3.11      213  |   +2.32   93 |   +0.79  710 |  +22.20  153 |  Oregon St.
 147  Delrecco Gillespie        =  +3.11      215  |   +1.71  260 |   +1.40  283 |  +23.73  116 |  Houston
 148  Miles Sadler              =  +3.11      221  |   +1.88  196 |   +1.23  368 |  +17.68  304 |  West Virginia
 149  Armelo Boone              =  +3.11      209  |   +0.85  775 |   +2.25   49 |   +8.45  886 |  Western Ky.
 150  Sadiq White Jr.           =  +3.10      203  |   +1.25  487 |   +1.85  136 |  +14.61  444 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Braden Huff               =  +3.10      220  |   +2.24  106 |   +0.86  653 |  +14.18  467 |  Gonzaga
 152  Anthony Felesi            =  +3.09      250  |   +0.53 1068 |   +2.57   29 |  +19.39  236 |  Oklahoma St.
 153  Churchill Abass           =  +3.08      124  |   +2.62   55 |   +0.46 1048 |  +18.98  251 |  UCF
 154  Dimp Pernell              =  +3.08      223  |   +1.34  426 |   +1.73  167 |  +26.73   64 |  Texas St.
 155  Andrija Jelavic           =  +3.07      214  |   +1.79  228 |   +1.28  341 |  +16.13  369 |  Ohio St.
 156  Jesse McCulloch           =  +3.07       90  |   +1.76  242 |   +1.31  329 |  +28.75   38 |  Michigan St.
 157  Acaden Lewis              =  +3.05      334  |   +1.03  617 |   +2.02   88 |  +22.35  151 |  Miami (FL)
 158  Trent Perry               =  +3.05      236  |   +0.39 1213 |   +2.66   22 |  +24.57  101 |  UCLA
 159  MJ Collins                =  +3.04      238  |   +1.56  318 |   +1.48  251 |  +18.14  285 |  Cincinnati
 160  Dante Allen               =  +3.03      279  |   +1.50  354 |   +1.53  236 |  +22.01  156 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Kashie Natt               =  +3.03      236  |   +2.07  138 |   +0.96  567 |  +19.34  237 |  Oklahoma St.
 162  Lateef Patrick Jr         =  +3.03      247  |   +2.61   56 |   +0.42 1100 |  +12.91  552 |  Fordham
 163  Lucas Morillo             =  +3.01       80  |   +1.77  235 |   +1.24  363 |  +43.75    1 |  Illinois
 164  Thomas Dowd               =  +3.01      206  |   +0.33 1271 |   +2.67   20 |  +15.72  392 |  Auburn
 165  Isaia Howard              =  +3.01      161  |   +1.54  327 |   +1.47  256 |  +24.31  106 |  Iowa
 166  Jamichael Davis           =  +3.00      160  |   +2.40   83 |   +0.60  886 |  +17.37  316 |  Rutgers
 167  Solomon Callaghan         =  +3.00      243  |   +2.12  126 |   +0.88  635 |  +24.00  110 |  Utah St.
 168  Jeremiah Wilkinson        =  +2.99      168  |   +0.89  740 |   +2.10   72 |  +22.30  152 |  Arkansas
 169  Jayden Reid               =  +2.99      311  |   +1.78  230 |   +1.21  387 |   +9.15  829 |  Memphis
 170  John Blackwell            =  +2.99      233  |   +1.13  547 |   +1.85  138 |  +15.79  387 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Derek Dixon               =  +2.98      298  |   +1.87  200 |   +1.11  443 |  +16.35  363 |  Arizona
 172  Dior Johnson              =  +2.98      304  |   +1.95  174 |   +1.03  503 |   +9.42  803 |  UCF
 173  Nikola Kusturica          =  +2.97      253  |   +1.64  283 |   +1.34  315 |  +21.98  157 |  UCLA
 174  Tamin Lipsey              =  +2.97      246  |   -0.54 2269 |   +3.51    4 |  +17.65  306 |  Iowa St.
 175  Garrett Sundra            =  +2.95      215  |   +1.57  312 |   +1.38  293 |  +13.15  537 |  James Madison
 176  Kalek House               =  +2.94      199  |   +0.85  779 |   +2.10   73 |  +17.32  319 |  Xavier
 177  Somto Cyril               =  +2.93      207  |   +0.48 1124 |   +2.45   35 |  +26.31   69 |  Miami (FL)
 178  BJ Davis                  =  +2.93      271  |   +0.80  817 |   +2.12   67 |  +11.10  684 |  Creighton
 179  Zaide Lowery              =  +2.92      134  |   +0.12 1522 |   +2.80   14 |  +20.94  185 |  Dayton
 180  Wes Enis                  =  +2.92      288  |   +2.44   77 |   +0.48 1028 |  +10.87  704 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Markus Burton             =  +2.92      256  |   +1.95  175 |   +0.97  550 |  +23.68  120 |  Indiana
 182  Caden Hinker              =  +2.92      136  |   +2.43   80 |   +0.49 1016 |  +23.63  122 |  Lamar University
 183  Jordan Burks              =  +2.91      205  |   +2.35   87 |   +0.56  938 |  +20.53  203 |  Oklahoma St.
 184  Davi Remagen              =  +2.91      205  |   +1.69  267 |   +1.22  375 |  +10.88  702 |  UT Martin
 185  Jaylen Crocker-Johnson    =  +2.91      239  |   +2.85   33 |   +0.05 1573 |  +16.92  342 |  Minnesota
 186  Jacobe Coleman            =  +2.90      188  |   +0.88  751 |   +2.02   89 |   +2.68 1322 |  Sam Houston
 187  Elijah Williams           =  +2.90      164  |   +1.82  216 |   +1.08  466 |  +21.65  161 |  Baylor
 188  Isaac Garrett             =  +2.90      233  |   +1.93  181 |   +0.97  553 |  +17.17  324 |  High Point
 189  Kimani Hamilton           =  +2.90      233  |   +1.31  448 |   +1.59  213 |  +12.95  548 |  Mississippi St.
 190  Landen Joseph             =  +2.89      205  |   +1.13  549 |   +1.76  158 |  +15.37  410 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Trent Pierce              =  +2.89      234  |   +1.75  247 |   +1.14  433 |  +24.58  100 |  Missouri
 192  Kingston Tosi             =  +2.88      209  |   +1.68  272 |   +1.20  399 |  +23.54  125 |  Utah St.
 193  Luke Almodovar            =  +2.86      185  |   +2.30   97 |   +0.56  933 |  +11.97  628 |  Memphis
 194  Zak Smrekar               =  +2.86      271  |   +1.57  313 |   +1.28  340 |  +14.77  431 |  Boston College
 195  Corey Hadnot II           =  +2.85      147  |   +0.95  686 |   +1.90  121 |  +29.88   29 |  Houston
 196  Braedan Lue               =  +2.84      144  |   +0.99  647 |   +1.85  137 |  +20.78  192 |  Tennessee
 197  Omari Witherspoon         =  +2.84      198  |   +0.17 1478 |   +2.67   19 |  +22.42  148 |  George Washington
 198  Brandon Bass Jr.          =  +2.84      151  |   +1.96  171 |   +0.88  630 |  +24.24  107 |  Florida St.
 199  Amadou Seini              =  +2.84      121  |   +0.92  716 |   +1.91  118 |  +24.76   97 |  West Virginia
 200  Adrien Stevens            =  +2.83      239  |   +1.65  278 |   +1.18  403 |  +14.64  440 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  François Wibaut           =  +2.83      160  |   +1.39  398 |   +1.44  265 |  +19.88  220 |  Penn St.
 202  Thierry Darlan            =  +2.83      200  |   +2.51   65 |   +0.32 1237 |  +13.85  496 |  Santa Clara
 203  Juan Fernández            =  +2.82      195  |   +1.74  251 |   +1.08  465 |  +17.60  310 |  South Carolina
 204  Jasper Johnson            =  +2.81      159  |   +0.83  796 |   +1.99   96 |  +15.79  388 |  Oregon
 205  William Berg              =  +2.81      226  |   +1.53  331 |   +1.27  344 |  +15.36  413 |  Wichita St.
 206  Preston Edmead            =  +2.81      264  |   +2.94   30 |   -0.13 1798 |  +18.27  278 |  NC State
 207  Isaiah Denis              =  +2.80      113  |   +1.37  408 |   +1.42  275 |  +21.36  172 |  North Carolina
 208  Alex Condon               =  +2.79      257  |   +1.40  391 |   +1.39  286 |  +11.25  676 |  Florida
 209  Austin Rapp               =  +2.79      172  |   +1.48  361 |   +1.31  327 |  +18.50  265 |  Wisconsin
 210  Tate Sage                 =  +2.79      142  |   +1.31  447 |   +1.48  253 |  +27.02   58 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Zymicah Wilkins           =  +2.78      123  |   +2.58   59 |   +0.20 1377 |  +27.05   56 |  NC State
 212  Quentin Jones             =  +2.78      287  |   +1.93  180 |   +0.85  660 |  +11.12  683 |  Saint Louis
 213  Mason Bendinger           =  +2.78      119  |   +2.14  122 |   +0.63  852 |  +20.57  197 |  Western Mich.
 214  Chauncey Wiggins          =  +2.77      104  |   +2.00  157 |   +0.77  731 |  +19.56  230 |  Gonzaga
 215  Arden Conyers             =  +2.77      142  |   +1.13  552 |   +1.64  204 |  +19.08  243 |  Charlotte
 216  Dame Sarr                 =  +2.76      215  |   +1.01  634 |   +1.75  160 |  +16.54  353 |  Duke
 217  Mihailo Petrovic          =  +2.76      148  |   +1.03  612 |   +1.72  170 |  +14.31  460 |  Seton Hall
 218  Jason Crowe Jr            =  +2.76      278  |   +1.80  223 |   +0.96  566 |  +24.37  104 |  Missouri
 219  Jakai Newton              =  +2.76      238  |   +0.80  821 |   +1.96  106 |   +9.58  792 |  UMass Lowell
 220  Mantas Juzenas            =  +2.75      314  |   +2.62   54 |   +0.13 1475 |  +14.47  452 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Roko Prkačin              =  +2.75      232  |   +1.69  264 |   +1.06  477 |  +16.35  361 |  Penn St.
 222  Taj DeGourville           =  +2.75      130  |   +0.73  874 |   +2.02   90 |  +25.86   76 |  Nebraska
 223  Will Hornseth             =  +2.74      207  |   +2.56   60 |   +0.18 1401 |  +25.33   84 |  Utah St.
 224  Jack Stanton              =  +2.74      205  |   +1.52  337 |   +1.22  374 |   +9.06  839 |  Princeton
 225  Javan Buchanan            =  +2.73      151  |   +0.93  707 |   +1.80  151 |  +20.80  189 |  West Virginia
 226  Sam Alexis                =  +2.73      164  |   +1.50  349 |   +1.23  367 |  +25.17   88 |  Indiana
 227  Tru Washington            =  +2.73      264  |   +0.66  937 |   +2.07   76 |  +14.41  457 |  Xavier
 228  Armoni Zeigler            =  +2.72      283  |   +0.94  702 |   +1.79  155 |  +13.70  503 |  Boston College
 229  Jayden Leverett           =  +2.72       78  |   +1.22  505 |   +1.50  246 |  +37.06    3 |  Vanderbilt
 230  Seydou Traore             =  +2.71      145  |   +1.11  573 |   +1.60  208 |  +20.53  202 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Trey Parker               =  +2.70      167  |   +0.83  797 |   +1.87  131 |  +14.91  424 |  Seton Hall
 232  Robert Miller III         =  +2.69      168  |   +1.62  295 |   +1.07  471 |  +25.23   87 |  Miami (FL)
 233  Lachlan Crate             =  +2.69      181  |   +0.75  862 |   +1.94  110 |  +23.89  112 |  Murray St.
 234  DJ Thomas                 =  +2.65      203  |   +0.69  913 |   +1.97   99 |  +18.42  266 |  TCU
 235  Silas Demary Jr.          =  +2.65      204  |   +1.53  332 |   +1.12  439 |  +17.26  321 |  UConn
 236  Gavin Hightower           =  +2.64      186  |   -0.94 2664 |   +3.58    3 |  +14.60  445 |  Providence
 237  Tyler Boston              =  +2.64      258  |   -0.01 1661 |   +2.66   24 |  +15.50  405 |  Seattle U
 238  Elias Rapieque            =  +2.64      132  |   +0.10 1542 |   +2.54   31 |  +12.57  578 |  Loyola Chicago
 239  Chance Gladden            =  +2.63      218  |   +3.49   11 |   -0.86 2588 |  +13.30  530 |  San Diego St.
 240  Daniel Culberson          =  +2.62       81  |   +1.41  386 |   +1.21  382 |  +21.14  176 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Dillon Battie             =  +2.62      199  |   +2.07  140 |   +0.55  947 |  +14.12  474 |  Wichita St.
 242  Isiah Harwell             =  +2.61      194  |   +1.83  210 |   +0.78  718 |  +14.29  461 |  Gonzaga
 243  Marcus Scurry             =  +2.61      142  |   +2.29   99 |   +0.33 1232 |  +13.17  536 |  SFA
 244  Christian Collins         =  +2.61       98  |   +1.81  219 |   +0.80  702 |  +30.92   23 |  Southern California
 245  Johann Grünloh            =  +2.61      304  |   +1.05  605 |   +1.56  223 |  +18.26  279 |  Virginia
 246  Damari Wheeler-Thomas     =  +2.61      271  |   +2.22  111 |   +0.39 1144 |  +14.11  475 |  Boise St.
 247  Shaun Arnold              =  +2.61      152  |   +0.47 1133 |   +2.14   65 |  +15.99  377 |  Tennessee Tech
 248  Layne Taylor              =  +2.61      313  |   +1.26  477 |   +1.35  309 |   +8.95  850 |  Arkansas St.
 249  Taylen Kinney             =  +2.60      231  |   +1.34  425 |   +1.25  358 |  +18.77  256 |  Kansas
 250  Christian Gurdak          =  +2.59      198  |   +2.09  134 |   +0.50 1005 |  +12.77  566 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Andrea Holden             =  +2.58      203  |   +1.29  457 |   +1.29  335 |  +16.57  352 |  Wright St.
 252  Josh Hubbard              =  +2.58      295  |   +1.36  411 |   +1.22  377 |  +10.12  752 |  Mississippi St.
 253  Aaron McGee               =  +2.57      214  |   +1.68  273 |   +0.89  626 |  +14.37  458 |  Arkansas St.
 254  George Kimble III         =  +2.56      144  |   +1.08  588 |   +1.48  250 |  +17.34  318 |  Auburn
 255  Keitenn Bristow           =  +2.53      146  |   +1.18  523 |   +1.35  306 |  +16.98  339 |  Alabama
 256  Braeden Carrington        =  +2.53      223  |   +1.66  276 |   +0.87  639 |  +14.65  439 |  Wisconsin
 257  Karson Templin            =  +2.53      190  |   +1.37  406 |   +1.15  421 |  +22.61  143 |  Utah St.
 258  Eduardo Klafke            =  +2.53      266  |   +2.73   40 |   -0.20 1881 |  +15.67  398 |  Butler
 259  Nikos Chitikoudis         =  +2.52      149  |   +0.23 1395 |   +2.29   46 |  +19.69  227 |  Xavier
 260  Tristan Reed              =  +2.51      162  |   +1.70  262 |   +0.81  697 |  +14.88  426 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Blake Harper              =  +2.51      240  |   +1.82  214 |   +0.68  815 |  +11.05  689 |  VCU
 262  Rihards Vavers            =  +2.48      274  |   +1.90  191 |   +0.58  914 |   +9.02  844 |  Memphis
 263  Connor May                =  +2.47      120  |   +0.82  801 |   +1.65  201 |  +12.64  574 |  Yale
 264  Rubén Prey                =  +2.47      231  |   +1.46  368 |   +1.01  518 |  +20.35  207 |  St. John's (NY)
 265  Ahmad Nowell              =  +2.47      170  |   +2.03  150 |   +0.44 1078 |  +15.18  419 |  VCU
 266  Kolby King                =  +2.46      143  |   +1.32  436 |   +1.14  430 |  +17.05  334 |  Auburn
 267  Marcus Millender          =  +2.46      246  |   +2.01  154 |   +0.46 1058 |  +12.67  571 |  Georgia
 268  Magoon Gwath              =  +2.46      142  |   +1.02  625 |   +1.43  268 |  +22.59  144 |  DePaul
 269  Arafan Diane              =  +2.46      121  |   +0.79  825 |   +1.66  196 |  +30.73   24 |  Houston
 270  Ty Owens                  =  +2.46      209  |   +1.90  192 |   +0.56  936 |  +11.80  641 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Garwey Dual               =  +2.45      156  |   +1.72  258 |   +0.74  762 |  +11.91  632 |  Syracuse
 272  Lincoln Williams          =  +2.45      116  |   +2.11  131 |   +0.35 1198 |  +30.62   26 |  Illinois
 273  Vangelis Zougris          =  +2.45      250  |   +2.70   41 |   -0.25 1941 |  +15.32  416 |  Saint Mary's (CA)
 274  Jared Turner              =  +2.45      201  |   +1.81  220 |   +0.64  841 |  +12.06  616 |  Old Dominion
 275  Emmanuel Manyuon          =  +2.45      254  |   +0.11 1526 |   +2.33   41 |   +9.93  767 |  Marshall
 276  Jackson Fields            =  +2.45      239  |   +1.90  193 |   +0.55  952 |  +12.78  565 |  Georgia Tech
 277  Kamrin Oriol              =  +2.45      140  |   +1.61  300 |   +0.84  668 |  +17.14  328 |  Akron
 278  Aidan Mahaney             =  +2.44      157  |   +2.11  129 |   +0.33 1220 |  +17.16  326 |  UC Santa Barbara
 279  Fredrick King             =  +2.44      105  |   +2.05  147 |   +0.39 1141 |  +17.22  323 |  Creighton
 280  Rylan Griffen             =  +2.44      219  |   +0.37 1236 |   +2.07   77 |  +13.89  495 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Damarius Owens            =  +2.43      130  |   +1.17  530 |   +1.26  354 |  +21.63  162 |  Marquette
 282  Amari Evans               =  +2.43      174  |   +2.03  151 |   +0.40 1120 |  +26.09   73 |  Texas
 283  Chris Tadjo               =  +2.43      183  |   +0.72  883 |   +1.70  179 |  +16.02  374 |  Santa Clara
 284  Leonardo Marangon         =  +2.42      141  |   +0.69  911 |   +1.73  164 |  +15.56  404 |  Providence
 285  Aiden Sherrell            =  +2.42      260  |   +1.31  444 |   +1.10  450 |  +24.10  109 |  Indiana
 286  Amani Hansberry           =  +2.41      243  |   +2.52   63 |   -0.11 1772 |  +14.59  446 |  Virginia Tech
 287  Parker Gerrits            =  +2.41      201  |   +1.07  593 |   +1.34  311 |  +18.28  276 |  Wyoming
 288  Trent Lincoln             =  +2.41      115  |   +1.07  596 |   +1.34  313 |  +24.79   96 |  TCU
 289  Josiah Sanders            =  +2.40       80  |   +1.54  324 |   +0.86  654 |  +12.05  618 |  Montana
 290  Braeden Smith             =  +2.40      296  |   +2.40   81 |   -0.00 1650 |  +13.94  489 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Ilias Kamardine           =  +2.40      225  |   -0.22 1917 |   +2.62   26 |  +18.32  273 |  Ole Miss
 292  Brogan Madson             =  +2.40      153  |   +1.92  182 |   +0.47 1038 |  +11.45  665 |  St. Thomas (MN)
 293  Ben Roseborough           =  +2.40      242  |   +1.99  160 |   +0.40 1121 |  +10.55  725 |  Towson
 294  Isaac Williams            =  +2.39      196  |   +1.12  559 |   +1.27  346 |  +16.95  340 |  Baylor
 295  Malik Presley             =  +2.39      110  |   +0.91  734 |   +1.49  249 |  +22.56  145 |  George Mason
 296  Brandon Benjamin          =  +2.39      167  |   +0.21 1416 |   +2.18   58 |  +19.07  245 |  Boston College
 297  Kaden Gumbs               =  +2.39      200  |   +1.23  502 |   +1.16  410 |  +24.90   92 |  Texas St.
 298  Kahmare Holmes            =  +2.39      132  |   +1.46  366 |   +0.93  590 |  +24.23  108 |  DePaul
 299  Kristian Payne            =  +2.38       94  |   +0.86  765 |   +1.52  239 |  +17.11  330 |  CSU Bakersfield
 300  Kash Polk                 =  +2.38      157  |   +1.12  557 |   +1.26  356 |   +9.20  823 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Ade Popoola               =  +2.37      215  |   +1.77  239 |   +0.61  885 |  +16.35  362 |  DePaul
 302  Lefteris Liotopoulos      =  +2.37      143  |   +0.83  786 |   +1.54  232 |  +23.71  118 |  St. John's (NY)
 303  Colin Porter              =  +2.37      107  |   +1.63  291 |   +0.74  758 |  +21.13  178 |  Marquette
 304  Baraka Okojie             =  +2.37      249  |   +0.43 1170 |   +1.93  115 |  +15.76  389 |  George Mason
 305  Justin Pippen             =  +2.37      251  |   +2.17  116 |   +0.20 1379 |  +12.21  605 |  Ohio St.
 306  Cam Hutson                =  +2.37      141  |   +1.81  218 |   +0.55  950 |  +18.38  271 |  Saint Louis
 307  Eemeli Yalaho             =  +2.36      147  |   +2.29   98 |   +0.07 1550 |  +20.59  195 |  NC State
 308  Justin Ray                =  +2.36      228  |   +2.65   51 |   -0.29 1993 |  +12.53  581 |  Wake Forest
 309  Latrell Allmond           =  +2.36      131  |   +0.77  839 |   +1.58  214 |  +23.82  114 |  Oklahoma St.
 310  Tylik Weeks               =  +2.36      278  |   +0.79  826 |   +1.56  220 |   +8.79  861 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Domen Petrovic            =  +2.35       74  |   +0.41 1192 |   +1.94  111 |  +25.55   82 |  Florida
 312  Koree Cotton              =  +2.35      197  |   +1.23  499 |   +1.12  440 |  +18.76  258 |  DePaul
 313  Ilija Milijasevic         =  +2.35      212  |   +1.35  423 |   +1.00  525 |  +15.12  421 |  Wright St.
 314  Tyler Betsey              =  +2.34      227  |   +2.16  117 |   +0.19 1396 |  +14.61  443 |  BYU
 315  Jordan Ross               =  +2.33      209  |   +1.50  355 |   +0.83  674 |  +11.88  633 |  California
 316  Tyler Bike                =  +2.33      279  |   -0.25 1946 |   +2.58   27 |   +6.87  984 |  New Hampshire
 317  Kenny Noland              =  +2.33      107  |   +1.06  598 |   +1.27  347 |  +19.94  217 |  Michigan
 318  Rikus Schulte             =  +2.33      134  |   +1.24  489 |   +1.09  462 |  +17.11  331 |  Fordham
 319  Paul McNeil, Jr.          =  +2.32      284  |   +1.91  187 |   +0.42 1106 |  +16.06  373 |  NC State
 320  Kellen Thames             =  +2.32      200  |   +0.50 1097 |   +1.82  145 |  +14.17  468 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Mark Mitchell             =  +2.32      194  |   +1.82  217 |   +0.51  998 |  +26.10   71 |  Missouri
 322  Kyler Theophile           =  +2.32      178  |   +1.46  367 |   +0.87  644 |  +11.69  649 |  Kennesaw St.
 323  Dylan Grant               =  +2.32      162  |   +0.19 1450 |   +2.13   66 |  +15.32  415 |  Charlotte
 324  Sananda Fru               =  +2.32      210  |   -0.25 1951 |   +2.57   28 |  +16.01  375 |  Marquette
 325  Luigi Suigo               =  +2.31      200  |   +0.77  843 |   +1.54  231 |  +11.83  640 |  Villanova
 326  Jackson McAndrew          =  +2.30      162  |   +2.46   71 |   -0.16 1834 |  +15.09  422 |  Creighton
 327  Gavin Ward                =  +2.30      178  |   +1.12  558 |   +1.17  406 |  +10.60  721 |  William & Mary
 328  Joey Chammaa              =  +2.30      272  |   +1.26  476 |   +1.04  496 |   +9.65  786 |  San Jose St.
 329  Austin Herro              =  +2.29      154  |   +1.58  307 |   +0.71  784 |   +8.91  855 |  St. Thomas (MN)
 330  Darius Bivins             =  +2.29      237  |   +1.74  248 |   +0.54  962 |  +14.90  425 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Juslin Bodo Bodo          =  +2.29      122  |   +1.74  254 |   +0.55  957 |  +22.89  139 |  Baylor
 332  KJ Lewis                  =  +2.29      210  |   +1.47  363 |   +0.82  688 |  +20.56  199 |  Southern California
 333  RJ Smith                  =  +2.28      139  |   +0.37 1233 |   +1.91  117 |  +18.25  280 |  UC Santa Barbara
 334  Styles Phipps             =  +2.27      225  |   +0.56 1029 |   +1.71  177 |  +14.19  465 |  Nevada
 335  Arness Lawson             =  +2.27      167  |   +1.32  433 |   +0.94  578 |  +13.95  488 |  Duquesne
 336  Renars Sondors            =  +2.26      121  |   +2.27  101 |   -0.02 1667 |  +20.41  205 |  Wyoming
 337  Gabriel Pozzato           =  +2.25      158  |   +1.68  271 |   +0.57  927 |  +20.23  209 |  Xavier
 338  Braden East               =  +2.25      114  |   +1.51  346 |   +0.74  761 |  +28.78   37 |  Houston
 339  Isaac Carr                =  +2.24      223  |   +1.03  619 |   +1.21  384 |  +12.29  599 |  Wake Forest
 340  Jason Schofield           =  +2.24      170  |   +1.51  341 |   +0.73  766 |  +11.03  691 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Azavier Robinson          =  +2.23      171  |   +2.68   43 |   -0.45 2203 |  +23.17  133 |  UCLA
 342  Cavin Holden              =  +2.23      205  |   +1.84  206 |   +0.39 1140 |   +4.78 1129 |  Montana St.
 343  JJ Andrews                =  +2.23      149  |   +1.26  474 |   +0.97  552 |  +17.03  336 |  Arkansas
 344  Brock Harding             =  +2.23      282  |   +1.63  286 |   +0.60  890 |  +12.79  563 |  TCU
 345  Josiah Moseley            =  +2.23      130  |   -0.43 2164 |   +2.66   23 |  +24.82   95 |  Texas Tech
 346  Owen Foxwell              =  +2.23      237  |   +1.40  394 |   +0.83  678 |  +13.31  529 |  Wisconsin
 347  Stas Sivka                =  +2.23      128  |   +1.27  473 |   +0.96  561 |  +14.05  478 |  William & Mary
 348  Abass Bodija              =  +2.22      215  |   -0.07 1726 |   +2.29   45 |  +10.98  696 |  Fordham
 349  Jacob Lanier              =  +2.22      101  |   +1.18  526 |   +1.04  493 |  +27.58   50 |  Nebraska
 350  Jalen Haynes              =  +2.22      262  |   +1.52  336 |   +0.70  797 |   +7.42  953 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Nathan De Sousa           =  +2.21      108  |   +2.30   96 |   -0.08 1747 |  +18.22  281 |  Gonzaga
 352  Isaiah West               =  +2.21      148  |   +0.38 1221 |   +1.83  143 |   +9.70  779 |  Belmont
 353  Zayden High               =  +2.21      235  |   +0.80  814 |   +1.41  281 |  +16.13  370 |  South Fla.
 354  Bobby Durkin              =  +2.21      231  |   +1.00  637 |   +1.21  386 |  +15.36  412 |  Minnesota
 355  Leon Bond III             =  +2.20       92  |   +0.41 1187 |   +1.79  154 |  +23.59  124 |  Iowa St.
 356  Oziyah Sellers            =  +2.20      272  |   +1.24  496 |   +0.97  557 |  +13.31  528 |  SMU
 357  Jalen Stokes              =  +2.20      261  |   +0.98  666 |   +1.23  369 |   +7.72  930 |  UC Davis
 358  Christian Bliss           =  +2.20      186  |   +0.36 1248 |   +1.84  140 |  +13.57  508 |  Stanford
 359  Joe Sterling              =  +2.20      124  |   +1.63  290 |   +0.57  919 |  +26.90   59 |  Texas
 360  Niccolo Moretti           =  +2.20      175  |   +1.70  263 |   +0.50 1011 |  +17.16  325 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Ege Demir                 =  +2.19      131  |   +1.20  518 |   +1.00  530 |  +15.48  407 |  Duquesne
 362  PJ Haggerty               =  +2.19      290  |   +0.31 1311 |   +1.88  129 |  +13.07  540 |  Texas A&M
 363  ZZ Clark                  =  +2.17      159  |   +1.03  616 |   +1.14  428 |  +10.75  712 |  William & Mary
 364  Nick Janowski             =  +2.17      271  |   +0.58 1015 |   +1.59  211 |  +14.03  481 |  Davidson
 365  Dorian Grosber            =  +2.15      318  |   +1.46  369 |   +0.70  798 |   +2.01 1395 |  Northeastern
 366  Mike McNair, Jr.          =  +2.15      215  |   +2.14  124 |   +0.02 1623 |  +10.66  716 |  Maryland
 367  Kyan Evans                =  +2.15      276  |   +0.93  709 |   +1.22  376 |  +13.36  526 |  Minnesota
 368  Matas Deniusas            =  +2.14      190  |   +1.25  481 |   +0.89  620 |  +19.82  223 |  Rhode Island
 369  Jordan Pope               =  +2.14      251  |   +1.36  413 |   +0.78  719 |  +14.61  441 |  Texas A&M
 370  Dillan Shaw               =  +2.14      273  |   +1.36  416 |   +0.78  716 |  +14.33  459 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Garret Dutro              =  +2.14       71  |   +0.94  700 |   +1.20  395 |  +14.56  449 |  Montana
 372  Tom Koppens               =  +2.14      209  |   +1.96  172 |   +0.18 1403 |   +8.74  868 |  CSU Bakersfield
 373  Rowan Brumbaugh           =  +2.14      167  |   +1.17  535 |   +0.97  555 |  +15.82  382 |  SMU
 374  Josiah Lake II            =  +2.13      269  |   +1.32  440 |   +0.82  692 |  +18.16  284 |  Oregon St.
 375  Tyshawn Archie            =  +2.13      103  |   +1.11  576 |   +1.02  508 |  +27.13   55 |  Texas A&M
 376  Alex Samodurov            =  +2.12       95  |   +0.91  733 |   +1.21  380 |  +21.89  160 |  North Carolina
 377  Jacolb Fredson-Cole       =  +2.12      238  |   +1.83  209 |   +0.29 1273 |   +7.82  925 |  Georgia St.
 378  Kruz McClure              =  +2.12      178  |   -0.09 1746 |   +2.21   55 |  +17.93  295 |  DePaul
 379  Joel Foxwell              =  +2.11      263  |   +1.15  542 |   +0.97  554 |  +14.68  437 |  Arizona St.
 380  Alvaro Folgueiras         =  +2.11      236  |   +1.63  289 |   +0.48 1027 |  +10.77  709 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Khaden Bennett            =  +2.11      228  |   +1.69  268 |   +0.42 1097 |  +16.51  355 |  Wyoming
 382  Jarin Stevenson           =  +2.11      200  |   +0.61  981 |   +1.49  247 |  +10.98  697 |  North Carolina
 383  Gicarri Harris            =  +2.11      195  |   +1.60  302 |   +0.51  999 |  +12.10  613 |  Purdue
 384  Myles Colvin              =  +2.10      173  |   +1.28  462 |   +0.82  682 |  +17.48  311 |  Cincinnati
 385  Bryson Tiller             =  +2.10      243  |   +1.13  548 |   +0.97  551 |  +22.72  142 |  Missouri
 386  Jalen Cox                 =  +2.10      108  |   +0.38 1222 |   +1.72  174 |  +27.78   46 |  Southern California
 387  Tyler Johnson             =  +2.09      187  |   +0.81  810 |   +1.28  338 |  +15.82  381 |  Virginia Tech
 388  Antwane Daniels           =  +2.09      103  |   +0.19 1444 |   +1.90  122 |  +15.38  409 |  Kennesaw St.
 389  Dez White                 =  +2.09      128  |   +1.51  340 |   +0.58  912 |  +10.04  760 |  Temple
 390  Joshua Dent               =  +2.09      308  |   +2.29  100 |   -0.20 1877 |  +12.72  569 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Marcus Spears Jr.         =  +2.09      200  |   +0.37 1237 |   +1.72  172 |  +21.48  170 |  Texas
 392  Sebastian Wilkins         =  +2.09      148  |   +0.80  823 |   +1.29  334 |  +16.18  368 |  Duke
 393  Shon Abaev                =  +2.09      190  |   +0.98  655 |   +1.10  454 |  +21.95  158 |  Florida St.
 394  Eric Dibami               =  +2.08      120  |   +1.15  541 |   +0.93  587 |  +18.11  287 |  UC Santa Barbara
 395  Dorian Finister           =  +2.08      183  |   +0.40 1204 |   +1.68  186 |  +11.34  672 |  Charlotte
 396  Terry Copeland Jr.        =  +2.07      125  |   +0.41 1194 |   +1.67  192 |  +17.35  317 |  Seton Hall
 397  Trey Green                =  +2.07      268  |   +2.11  130 |   -0.03 1690 |  +10.07  758 |  Saint Louis
 398  Dallas Washington         =  +2.07       84  |   +0.40 1208 |   +1.67  188 |  +11.39  667 |  UC Riverside
 399  Jax Kerr                  =  +2.07      133  |   +1.56  316 |   +0.51  994 |  +17.97  290 |  Saint Louis
 400  Jaxon Prunty              =  +2.06      108  |   +1.22  507 |   +0.84  667 |   +8.63  872 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Tahj Staveskie            =  +2.05      214  |   +0.19 1443 |   +1.85  135 |  +11.77  644 |  Akron
 402  Latrell Davis             =  +2.04      238  |   +2.05  143 |   -0.01 1662 |  +10.98  695 |  San Diego St.
 403  Michael Cooper            =  +2.04      215  |   +1.02  629 |   +1.02  510 |  +10.36  741 |  California
 404  Mackenzie Mgbako          =  +2.04      256  |   +0.24 1380 |   +1.80  152 |  +14.66  438 |  Texas A&M
 405  Christian Hammond         =  +2.04      216  |   +2.00  156 |   +0.03 1598 |  +17.15  327 |  NC State
 406  Trevan Leonhardt          =  +2.03      154  |   +2.14  123 |   -0.11 1776 |  +21.24  175 |  Nebraska
 407  Martin Kalu               =  +2.03      172  |   +1.06  602 |   +0.98  545 |   +9.31  811 |  Col. of Charleston
 408  Lovro Urbiha              =  +2.03      201  |   +0.83  790 |   +1.20  393 |  +18.89  253 |  George Washington
 409  Aiden Argabright          =  +2.03      271  |   +1.12  561 |   +0.91  603 |   +8.35  891 |  Richmond
 410  Kory Mincy                =  +2.03      225  |   +1.07  590 |   +0.96  565 |  +14.78  429 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Jace Whiting              =  +2.03      183  |   +1.54  329 |   +0.49 1015 |  +12.37  590 |  UTEP
 412  Will Heimbrodt            =  +2.02      268  |   +0.34 1264 |   +1.68  184 |  +14.03  480 |  Seattle U
 413  Blue Cain                 =  +2.02      280  |   +1.32  437 |   +0.70  789 |  +10.41  738 |  Georgia
 414  Jordan Frison             =  +2.02      201  |   +1.78  229 |   +0.24 1333 |  +13.28  533 |  Wichita St.
 415  Matthew Willenborg        =  +2.02      175  |   +1.46  365 |   +0.56  940 |   +9.66  785 |  Cal St. Fullerton
 416  Peyton Law                =  +2.02      161  |   +0.66  936 |   +1.36  302 |   +9.46  800 |  South Alabama
 417  Chadlyn Traylor           =  +2.02      195  |   +1.41  388 |   +0.61  880 |  +16.49  356 |  Wright St.
 418  Dominick Stewart          =  +2.02      264  |   +1.36  417 |   +0.66  833 |   +8.10  903 |  Richmond
 419  Zach Philipkoski          =  +2.02      215  |   +1.55  321 |   +0.46 1053 |  +15.72  394 |  St. Bonaventure
 420  Reed Bailey               =  +2.01      103  |   +0.44 1160 |   +1.56  221 |  +24.83   94 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Enel St. Bernard          =  +2.01      175  |   +0.97  671 |   +1.03  500 |   +0.50 1544 |  Sam Houston
 422  Ahmere Carson             =  +2.00      213  |   +0.89  747 |   +1.12  441 |   +0.19 1576 |  Green Bay
 423  Darin Smith, Jr.          =  +2.00      143  |   +2.11  128 |   -0.11 1778 |  +15.71  395 |  Rutgers
 424  Jahari Long               =  +1.99      233  |   +0.27 1357 |   +1.73  169 |  +12.53  580 |  Wichita St.
 425  Justin Neely              =  +1.99      148  |   +2.39   84 |   -0.40 2147 |  +11.48  663 |  Colorado
 426  Christian Jeffrey         =  +1.99      165  |   -0.09 1741 |   +2.08   75 |  +10.50  730 |  Loyola Chicago
 427  Carmelo Pacheco           =  +1.99      179  |   +2.51   64 |   -0.52 2279 |   +9.58  793 |  UCF
 428  Maxim Klitschko           =  +1.99      121  |   +0.83  798 |   +1.17  408 |  +12.97  546 |  East Carolina
 429  Caleb Williams            =  +1.99      145  |   +1.34  427 |   +0.65  838 |  +13.92  493 |  Auburn
 430  Caden Wilkins             =  +1.99      169  |   +1.77  236 |   +0.22 1356 |   +9.03  842 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Blake Ellwein             =  +1.99       64  |   +0.95  685 |   +1.03  499 |  +22.01  155 |  South Dakota St.
 432  Mekhi Wallace             =  +1.99       74  |   +1.02  630 |   +0.97  556 |   +5.27 1093 |  A&M-Corpus Christi
 433  Emmanuel Kanga            =  +1.98      188  |   +0.60  994 |   +1.39  287 |  +16.40  358 |  George Mason
 434  Zacch Wiggins             =  +1.98      243  |   +1.11  571 |   +0.87  638 |   +9.27  815 |  Old Dominion
 435  Kamai Samuels             =  +1.98      191  |   +1.38  404 |   +0.60  888 |  +12.11  610 |  Tennessee Tech
 436  Cord Stansberry           =  +1.98       66  |   +1.35  422 |   +0.63  857 |  +34.10    9 |  Missouri
 437  DeWayne Brown II          =  +1.98      245  |   +0.11 1531 |   +1.87  133 |  +11.92  630 |  Tennessee
 438  KJ Younger                =  +1.97      142  |   +0.55 1044 |   +1.42  276 |  +23.70  119 |  Texas St.
 439  Cooper Bowser             =  +1.97      212  |   +0.23 1400 |   +1.74  161 |  +13.23  535 |  Arkansas
 440  Xaivian Lee               =  +1.97      167  |   -0.33 2033 |   +2.30   43 |  +14.14  471 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Torey Alston              =  +1.96      196  |   +2.80   35 |   -0.84 2571 |  +11.99  625 |  VCU
 442  Talis Soulhac             =  +1.96      211  |   +0.23 1402 |   +1.74  163 |  +19.86  221 |  Murray St.
 443  Jake Wilkins              =  +1.95      188  |   +1.58  309 |   +0.38 1164 |  +11.99  624 |  California
 444  Roman Siulepa             =  +1.95      138  |   +0.29 1334 |   +1.67  194 |  +21.50  168 |  Ole Miss
 445  Mading Kuany              =  +1.95       91  |   +0.76  854 |   +1.20  400 |  +19.04  247 |  Georgia
 446  Mike Nwoko                =  +1.95      209  |   +0.93  713 |   +1.02  517 |  +14.55  450 |  Xavier
 447  Elijah Crawford           =  +1.94      259  |   +1.18  525 |   +0.76  736 |  +10.47  733 |  Villanova
 448  Tomislav Buljan           =  +1.94      185  |   +1.42  385 |   +0.53  977 |  +11.71  646 |  Maryland
 449  Riley Allenspach          =  +1.94       99  |   +1.73  256 |   +0.22 1360 |  +22.52  146 |  Cincinnati
 450  Will Garlock              =  +1.94      116  |   +0.94  696 |   +1.00  529 |  +16.93  341 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Promis N'Landu            =  +1.94      148  |   +0.62  974 |   +1.32  323 |  +23.26  129 |  George Washington
 452  Aziz Olajuwon             =  +1.93      228  |   +1.64  282 |   +0.29 1264 |   +9.81  773 |  Stanford
 453  Kennard Davis Jr.         =  +1.93      236  |   +0.94  705 |   +1.00  532 |  +21.38  171 |  Missouri
 454  Alex Steen                =  +1.92      148  |   +2.06  141 |   -0.14 1801 |  +20.79  191 |  Florida St.
 455  Ishan Sharma              =  +1.92      266  |   +1.42  380 |   +0.49 1012 |  +10.04  761 |  Saint Louis
 456  Davante Hackett           =  +1.92      150  |   +0.87  761 |   +1.05  488 |  +14.45  454 |  Tennessee Tech
 457  Brooks Bahr               =  +1.91      123  |   +1.11  574 |   +0.80  700 |  +17.83  299 |  BYU
 458  Nick Dorn                 =  +1.91      194  |   +0.91  730 |   +1.00  527 |  +21.60  163 |  Miami (FL)
 459  Baba Oladotun             =  +1.91      145  |   +0.59  999 |   +1.32  324 |  +13.52  514 |  Maryland
 460  Tim Ibukunoluwa           =  +1.91      288  |   +1.74  253 |   +0.17 1433 |   +5.03 1108 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Ousmane Ndiaye            =  +1.90      134  |   +1.76  243 |   +0.15 1461 |  +11.12  682 |  Kentucky
 462  Jahmere Tripp             =  +1.90      195  |   +1.74  249 |   +0.16 1442 |  +17.84  297 |  Rhode Island
 463  Zach Bleshoy              =  +1.90      222  |   +1.86  202 |   +0.04 1585 |   +7.57  940 |  Chattanooga
 464  DeMarcus Surratt          =  +1.90      179  |   +0.78  837 |   +1.12  438 |   -0.48 1646 |  Bellarmine
 465  Jakub Szumert             =  +1.90      197  |   +0.77  844 |   +1.13  435 |  +17.10  333 |  SMU
 466  Kaspar Sepp               =  +1.90      169  |   +1.32  434 |   +0.57  918 |   +9.04  841 |  Cornell
 467  Donovan Atwell            =  +1.89      204  |   +0.16 1486 |   +1.73  168 |  +15.48  408 |  Texas Tech
 468  Patton Pinkins            =  +1.89      211  |   +0.33 1282 |   +1.56  219 |  +18.40  270 |  Ole Miss
 469  Beckett Currie            =  +1.89      248  |   +1.20  516 |   +0.69  808 |   +3.03 1291 |  Lafayette
 470  Josh Scovens              =  +1.89      286  |   +0.94  695 |   +0.94  577 |  +12.98  545 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Drew Fielder              =  +1.89      191  |   +1.85  205 |   +0.04 1594 |   +9.50  797 |  Alabama
 472  Brett Decker Jr.          =  +1.88      194  |   +1.50  356 |   +0.39 1145 |  +17.24  322 |  Baylor
 473  Xzayvier Brown            =  +1.88      217  |   +0.95  681 |   +0.93  589 |   +9.32  810 |  Oklahoma
 474  Adam Olsen                =  +1.88      189  |   +0.85  780 |   +1.04  498 |  +12.11  612 |  Auburn
 475  Logan Carey               =  +1.88      126  |   +1.11  568 |   +0.77  733 |  +13.80  500 |  Saint Joseph's
 476  Teodor Simic              =  +1.88      140  |   +0.72  879 |   +1.16  417 |   +9.54  795 |  UT Arlington
 477  Jackson Keith             =  +1.88      187  |   +0.70  906 |   +1.18  404 |  +14.75  433 |  Davidson
 478  Divine Ugochukwu          =  +1.87      191  |   +0.17 1476 |   +1.70  180 |  +21.59  164 |  LSU
 479  Jonah Hinton              =  +1.87      231  |   +1.35  420 |   +0.52  987 |  +17.44  313 |  Rhode Island
 480  Jason Jakstys             =  +1.87       75  |   +1.55  320 |   +0.31 1244 |  +35.49    6 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Andrija Grbovic           =  +1.86      123  |   +0.98  653 |   +0.88  631 |  +19.06  246 |  Oklahoma St.
 482  Zvonimir Ivisic           =  +1.86      111  |   +0.32 1294 |   +1.54  229 |  +26.55   67 |  Illinois
 483  Colben Landrew            =  +1.86      185  |   +0.95  688 |   +0.91  602 |  +14.76  432 |  UConn
 484  Quel'Ron House            =  +1.86      164  |   +1.77  234 |   +0.08 1532 |  +22.41  149 |  Texas St.
 485  Sharron Young             =  +1.85      226  |   +0.48 1123 |   +1.38  295 |   +3.36 1254 |  Western Ky.
 486  KJ LaMonte                =  +1.85      178  |   +1.14  545 |   +0.71  780 |   +0.94 1503 |  Mercer
 487  Chris Davis Jr            =  +1.85      279  |   +1.64  280 |   +0.21 1368 |  +12.10  615 |  South Fla.
 488  Seven Spurlock            =  +1.85       99  |   +1.69  265 |   +0.16 1445 |  +11.87  635 |  Oregon
 489  Yanis Bamba               =  +1.84      142  |   -0.38 2109 |   +2.23   52 |   +4.07 1190 |  Maine
 490  Ben Waller                =  +1.84      125  |   +1.48  359 |   +0.36 1189 |   +7.47  947 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Brant Byers               =  +1.83      199  |   +0.36 1245 |   +1.47  255 |  +13.70  504 |  Penn St.
 492  Jahari Williamson         =  +1.83      211  |   +1.18  527 |   +0.66  834 |   +5.35 1089 |  Pepperdine
 493  Gavin Gores               =  +1.83      165  |   +0.30 1317 |   +1.53  235 |  +17.65  307 |  Wyoming
 494  Naithan George            =  +1.83      283  |   +0.61  986 |   +1.22  370 |  +14.61  442 |  Pittsburgh
 495  London Jemison            =  +1.83      145  |   +1.87  199 |   -0.04 1697 |  +16.80  347 |  Alabama
 496  Austin Maurer             =  +1.83      224  |   -0.39 2117 |   +2.22   54 |   +8.93  852 |  Stanford
 497  Brayden Fagbemi           =  +1.82       97  |   +0.20 1429 |   +1.62  207 |  +16.58  351 |  UC Davis
 498  Khadim Mboup              =  +1.82      141  |   +0.46 1144 |   +1.36  299 |  +16.29  365 |  BYU
 499  Pharaoh Compton           =  +1.82      112  |   +1.61  299 |   +0.21 1371 |  +11.60  659 |  Oregon
 500  Dominic Eason             =  +1.81      122  |   +0.84  781 |   +0.97  549 |  +18.35  272 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  CJ Brown                  =  +1.81      231  |   +0.76  849 |   +1.04  490 |  +14.12  472 |  High Point
 502  Mekhi Mason               =  +1.81      265  |   +1.37  407 |   +0.43 1080 |   +9.18  825 |  San Jose St.
 503  Noah Barnett              =  +1.81      237  |   +2.50   67 |   -0.69 2444 |   +3.14 1278 |  Vermont
 504  Nordin Kapic              =  +1.80      222  |   +0.57 1026 |   +1.23  366 |   +2.21 1372 |  Campbell
 505  Preston Squire            =  +1.80      201  |   +0.82  799 |   +0.97  546 |   +6.48 1012 |  Bowling Green
 506  RJ Keene                  =  +1.80       69  |   +0.54 1057 |   +1.26  355 |  +27.82   45 |  NC State
 507  Jaylen Harrell            =  +1.80      231  |   +2.37   85 |   -0.57 2332 |   +2.10 1385 |  Washington St.
 508  Maper Maker               =  +1.80       85  |   +2.19  113 |   -0.40 2139 |  +22.44  147 |  Arkansas
 509  Miles Byrd                =  +1.79      269  |   -0.08 1735 |   +1.88  130 |   +8.76  864 |  Providence
 510  Adrian Wooley             =  +1.79      275  |   +1.96  169 |   -0.17 1841 |   +9.07  838 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Rodney Brown Jr.          =  +1.79      123  |   +0.77  838 |   +1.02  511 |  +12.75  568 |  Seton Hall
 512  Aleksas Bieliauskas       =  +1.79      196  |   +0.52 1078 |   +1.27  349 |  +14.20  464 |  South Carolina
 513  Xavier Edmonds            =  +1.78      209  |   +0.79  828 |   +0.99  537 |  +13.52  513 |  TCU
 514  Hudson Greer              =  +1.78      174  |   +0.24 1390 |   +1.54  230 |  +10.77  710 |  Creighton
 515  Jalen Reece               =  +1.77      125  |   +0.75  856 |   +1.02  513 |  +18.65  260 |  Texas A&M
 516  Shane Pendergrass         =  +1.77      133  |   +0.89  742 |   +0.88  633 |  +17.39  315 |  George Mason
 517  Felix Kossaras            =  +1.76      167  |   -0.07 1722 |   +1.83  142 |  +22.13  154 |  George Washington
 518  Adrian Myers              =  +1.76      207  |   +0.30 1321 |   +1.47  257 |   +9.13  830 |  James Madison
 519  Arminas Vilkas            =  +1.76      167  |   +1.78  232 |   -0.02 1671 |   +9.30  813 |  UT Martin
 520  Benjamin Ahmed            =  +1.76      109  |   +0.73  876 |   +1.03  505 |  +23.16  134 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Augustinas Kiudulas       =  +1.76      154  |   +0.04 1602 |   +1.72  175 |  +13.49  518 |  Western Mich.
 522  Cole Franklin             =  +1.75      162  |   +0.84  783 |   +0.92  599 |   +7.22  964 |  North Texas
 523  Dai Dai Ames              =  +1.75      196  |   +0.92  719 |   +0.83  679 |  +11.87  636 |  Tennessee
 524  Pavle Nikolic             =  +1.75      120  |   -0.26 1959 |   +2.01   92 |  +19.48  232 |  Murray St.
 525  Derin Saran               =  +1.75      276  |   +2.48   68 |   -0.73 2487 |   +7.34  958 |  Richmond
 526  Timothy Bollin            =  +1.74      194  |   +0.42 1179 |   +1.32  325 |   +4.99 1114 |  Brown
 527  Christian Brown           =  +1.73       68  |   +0.63  964 |   +1.10  449 |  +29.62   31 |  Ole Miss
 528  Martin Kheil              =  +1.73      115  |   +0.10 1539 |   +1.63  205 |   +9.67  784 |  Iona
 529  Trent Egbiremolen         =  +1.73      293  |   +1.74  252 |   -0.01 1661 |   +4.20 1178 |  Siena
 530  Jonathan Barton           =  +1.73      165  |   -0.66 2398 |   +2.39   39 |  +10.52  729 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Ian Jackson               =  +1.73      241  |   +1.05  603 |   +0.67  820 |  +17.67  305 |  St. John's (NY)
 532  Qayden Samuels            =  +1.73      182  |   +1.94  176 |   -0.22 1898 |   +9.43  802 |  Alabama
 533  CJ O'Hara                 =  +1.72      230  |   +0.82  800 |   +0.90  610 |  +12.79  561 |  Wright St.
 534  Jake Ensminger            =  +1.72      295  |   +0.64  952 |   +1.09  463 |   +9.49  798 |  Santa Clara
 535  Davion Thompson           =  +1.72      209  |   +1.68  274 |   +0.04 1588 |  +11.85  638 |  Arkansas
 536  Kaden House               =  +1.72      212  |   +1.21  510 |   +0.51  991 |   +8.08  905 |  Maryland
 537  Darrion Williams          =  +1.71      200  |   +1.00  644 |   +0.72  776 |  +15.25  417 |  Texas Tech
 538  Uzziah Buntyn             =  +1.71      149  |   +1.61  297 |   +0.10 1519 |   +8.03  910 |  NIU
 539  Anthony Ponga             =  +1.71      179  |   +1.86  203 |   -0.15 1809 |   +7.42  952 |  Cal St. Fullerton
 540  Kayden Mingo              =  +1.71      222  |   +0.81  809 |   +0.90  609 |  +11.98  627 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Noah Taitz                =  +1.71      133  |   +0.76  848 |   +0.95  574 |   +1.19 1480 |  Lindenwood
 542  Gabe Weis                 =  +1.71      104  |   +1.58  306 |   +0.13 1484 |  +10.15  751 |  Western Ky.
 543  Jake Fiegen               =  +1.71      285  |   +0.19 1453 |   +1.52  238 |   +9.97  764 |  Villanova
 544  Ismaila Diagne            =  +1.71      186  |   +1.13  553 |   +0.58  909 |   +7.11  974 |  San Francisco
 545  Kobe McDowell-White       =  +1.71      266  |   +1.70  261 |   +0.00 1641 |   +5.19 1097 |  Chattanooga
 546  Malique Ewin              =  +1.71      165  |   +1.98  165 |   -0.27 1962 |   +8.53  879 |  Oregon
 547  Jahnathan Lamothe         =  +1.70      189  |   +0.45 1151 |   +1.26  357 |   +9.94  766 |  UNCW
 548  Braden Hausen             =  +1.70      236  |   +0.48 1119 |   +1.22  371 |  +12.78  564 |  High Point
 549  Chris Loofe               =  +1.70      168  |   +0.98  660 |   +0.72  770 |  +11.05  690 |  Tulsa
 550  Alex Dickeson             =  +1.70      220  |   +1.07  591 |   +0.63  855 |   +7.98  913 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Austin Swartz             =  +1.70      259  |   +0.61  980 |   +1.09  461 |   +7.84  924 |  Creighton
 552  Franck Kepnang            =  +1.70       81  |   -0.24 1936 |   +1.94  112 |  +14.41  456 |  Kentucky
 553  Drew Cooper               =  +1.70      111  |   +1.29  459 |   +0.41 1112 |   +2.64 1332 |  Southeast Mo. St.
 554  Brandon Fussell           =  +1.70       92  |   +1.25  480 |   +0.44 1069 |  +11.65  654 |  Samford
 555  Marcus Johnson            =  +1.70      191  |   +1.46  364 |   +0.23 1336 |  +12.66  572 |  South Carolina
 556  Makaih Williams           =  +1.70      172  |   +1.05  604 |   +0.64  845 |  +15.97  378 |  Grand Canyon
 557  Benjamin Schuch           =  +1.69       70  |   +1.42  382 |   +0.27 1285 |  +28.01   44 |  New Mexico
 558  Miro Little               =  +1.69      143  |   +0.65  945 |   +1.04  492 |  +15.15  420 |  UC Santa Barbara
 559  Jaylen Lawal              =  +1.69      201  |   +0.70  905 |   +0.99  535 |   +9.57  794 |  Tulsa
 560  Bol Agu                   =  +1.69      151  |   +0.31 1304 |   +1.38  291 |   +1.84 1415 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Keyshuan Tillery          =  +1.68      291  |   +1.02  626 |   +0.66  832 |   +8.04  909 |  Charlotte
 562  James Scott               =  +1.68      247  |   +1.36  414 |   +0.32 1235 |  +10.41  737 |  Georgia
 563  Jaden Henley              =  +1.68      228  |   -0.27 1967 |   +1.95  109 |  +12.80  560 |  Grand Canyon
 564  Uriyah Rojas              =  +1.68      186  |   +1.50  351 |   +0.18 1412 |  +15.66  399 |  Wyoming
 565  Isaiah Elohim             =  +1.68      182  |   +1.19  522 |   +0.49 1018 |  +14.56  448 |  Virginia Tech
 566  Billy Richmond III        =  +1.67      250  |   +1.16  537 |   +0.51  993 |  +10.47  734 |  Arkansas
 567  Trent Mosquera            =  +1.66      223  |   +0.98  661 |   +0.68  817 |   +9.67  783 |  Tennessee Tech
 568  Nolan Minessale           =  +1.66      146  |   -0.01 1660 |   +1.67  189 |  +16.67  349 |  Marquette
 569  Legend Smiley             =  +1.66      245  |   +2.19  114 |   -0.53 2288 |  +17.86  296 |  Oregon St.
 570  Jasen Green               =  +1.66      155  |   +1.29  454 |   +0.36 1182 |   +8.93  851 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Ben Defty                 =  +1.65      137  |   +0.58 1008 |   +1.07  472 |  +19.92  218 |  Arizona St.
 572  Jimmie Williams           =  +1.65      179  |   +1.01  635 |   +0.64  844 |  +12.34  597 |  Ohio St.
 573  Mark Morano               =  +1.65      146  |   +0.06 1586 |   +1.59  212 |  +17.32  320 |  Syracuse
 574  Courterius Scott          =  +1.65       82  |   +0.06 1573 |   +1.58  215 |  +13.72  502 |  SFA
 575  Chris Johnson             =  +1.65      209  |   +1.39  396 |   +0.26 1305 |  +18.17  283 |  Oregon St.
 576  Ryan Moesch               =  +1.64      215  |   +0.63  968 |   +1.02  514 |  +10.08  754 |  Syracuse
 577  Miles Heide               =  +1.64      141  |   -0.04 1682 |   +1.68  185 |  +15.64  401 |  Virginia Tech
 578  Kameron Taylor            =  +1.64      255  |   +1.90  190 |   -0.26 1953 |  +16.52  354 |  Florida St.
 579  Lamine Niang              =  +1.64       67  |   +0.33 1284 |   +1.31  326 |  +14.87  427 |  CSUN
 580  Connor Igoe               =  +1.64      234  |   -0.51 2245 |   +2.15   63 |   +8.39  889 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Ronnie Harrison           =  +1.64      182  |   +0.44 1167 |   +1.20  396 |   +3.34 1256 |  Washington St.
 582  Chris Howell              =  +1.63      156  |   +1.25  485 |   +0.38 1152 |  +13.65  506 |  New Mexico
 583  Rakim Chaney              =  +1.63      233  |   +0.94  699 |   +0.69  803 |   +5.84 1057 |  Valparaiso
 584  Mervedi Miteo             =  +1.63       84  |   +1.25  483 |   +0.38 1160 |  +19.10  242 |  Rutgers
 585  Eli Herbert               =  +1.63      227  |   +1.55  323 |   +0.08 1538 |   +4.55 1149 |  Liberty
 586  Ryan Zan                  =  +1.63      260  |   -0.43 2162 |   +2.06   79 |   +6.23 1029 |  New Hampshire
 587  Mason Williams            =  +1.63      160  |   +1.64  284 |   -0.01 1658 |   +8.90  856 |  Kentucky
 588  Tavari Johnson            =  +1.63      231  |   +1.09  583 |   +0.54  968 |   +7.24  962 |  Col. of Charleston
 589  C.J. Cox                  =  +1.62      244  |   +1.97  166 |   -0.35 2085 |   +8.96  849 |  Purdue
 590  Fawaz "Tacko" Ifaola      =  +1.62      139  |   +2.01  155 |   -0.39 2126 |  +11.84  639 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Nolan Adekunle            =  +1.61      229  |   +1.28  468 |   +0.33 1213 |  +18.28  277 |  Virginia
 592  Jakub Nečas               =  +1.61      192  |   +1.03  620 |   +0.58  913 |  +16.36  360 |  South Carolina
 593  Michael Mora              =  +1.61      177  |   +1.33  430 |   +0.28 1278 |  +15.80  384 |  Wyoming
 594  Denzel Aberdeen           =  +1.60      248  |   +1.75  246 |   -0.15 1818 |   +8.51  881 |  Florida
 595  Brigham Rogers            =  +1.60      239  |   -0.33 2030 |   +1.93  116 |  +18.99  250 |  Murray St.
 596  Viljami Vartiainen        =  +1.60       64  |   +1.50  348 |   +0.10 1523 |  +25.52   83 |  UC Santa Barbara
 597  Corey Stephenson          =  +1.60      205  |   -0.19 1882 |   +1.79  153 |  +16.38  359 |  Ole Miss
 598  Cade Norris               =  +1.60      206  |   +1.62  293 |   -0.03 1683 |   +4.30 1170 |  Samford
 599  Darrel Yepdo              =  +1.59      162  |   +1.21  512 |   +0.38 1158 |   +4.12 1186 |  Vermont
 600  BJ Plummer                =  +1.59      190  |   +0.03 1613 |   +1.56  224 |   -0.84 1680 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Max Weisbrod              =  +1.58      272  |   +3.36   12 |   -1.77 3116 |   +3.69 1226 |  NIU
 602  Lino Mark                 =  +1.58      211  |   +1.76  241 |   -0.18 1850 |  +10.03  762 |  Rutgers
 603  Elyjah Freeman            =  +1.58      207  |   +1.22  506 |   +0.36 1188 |  +21.14  177 |  Texas
 604  Marley Zeller             =  +1.58      104  |   +0.87  759 |   +0.71  783 |  +11.34  671 |  Cal St. Fullerton
 605  Jaquay Randolph           =  +1.58      285  |   +1.23  500 |   +0.35 1195 |   -0.41 1637 |  Portland St.
 606  Jeremiah Jones            =  +1.58      135  |   +1.11  570 |   +0.46 1049 |  +17.84  298 |  Lamar University
 607  Patrick Wessler           =  +1.58      247  |   +1.88  195 |   -0.31 2014 |   +9.36  807 |  UNCW
 608  Kobi Pearson              =  +1.58       93  |   +0.98  663 |   +0.60  891 |  +12.57  579 |  SFA
 609  Ilia Ermakov              =  +1.57      212  |   +1.30  449 |   +0.27 1292 |  +13.93  491 |  St. Bonaventure
 610  King Grace                =  +1.57      167  |   +1.83  213 |   -0.25 1945 |  +11.33  673 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Fedor Zugic               =  +1.57      212  |   +0.41 1193 |   +1.16  412 |  +10.61  719 |  Santa Clara
 612  Ben Kopetzki              =  +1.57      252  |   +0.69  908 |   +0.88  634 |   +3.72 1224 |  App State
 613  Luke Ertel                =  +1.57      142  |   +0.89  744 |   +0.68  813 |  +12.13  608 |  Purdue
 614  Terrence Hill Jr.         =  +1.57      236  |   -0.34 2042 |   +1.91  119 |  +11.68  651 |  Tennessee
 615  Gregory Dunson Jr         =  +1.57       92  |   +1.19  520 |   +0.38 1162 |  +14.05  477 |  Colorado St.
 616  Ben Bradford              =  +1.56      230  |   +0.75  858 |   +0.81  693 |   +7.14  972 |  Col. of Charleston
 617  Ryan Jackson, Jr.         =  +1.56       92  |   +0.86  764 |   +0.70  795 |  +15.58  403 |  UTEP
 618  Jevon Porter              =  +1.56      229  |   +1.99  159 |   -0.43 2187 |   +8.49  882 |  LMU (CA)
 619  Isaiah Brown              =  +1.56       84  |   +0.95  690 |   +0.61  873 |  +11.03  692 |  Howard
 620  London Praytor            =  +1.56      101  |   +0.29 1325 |   +1.26  351 |   +7.91  920 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Kevin Patton Jr.          =  +1.55      140  |   +1.37  409 |   +0.19 1397 |   -0.40 1635 |  Bethune-Cookman
 622  Tayshawn Comer            =  +1.55      224  |   -0.33 2031 |   +1.88  128 |   +8.05  908 |  Washington
 623  Elijah Jones              =  +1.55      182  |   +0.21 1427 |   +1.35  310 |  +15.23  418 |  George Mason
 624  Hayden Tibbits            =  +1.55      306  |   +1.30  452 |   +0.25 1312 |   +4.76 1131 |  St. Thomas (MN)
 625  Andrew Meadow             =  +1.55      189  |   +1.57  315 |   -0.02 1669 |   +6.80  989 |  Oregon
 626  Brayden Gross             =  +1.55      159  |   +1.96  168 |   -0.42 2163 |   +4.06 1191 |  NIU
 627  Dusty Stromer             =  +1.55      254  |   +1.12  560 |   +0.42 1102 |  +10.44  736 |  San Diego
 628  Brenen Lorient            =  +1.54      187  |   +1.58  308 |   -0.04 1692 |  +14.82  428 |  West Virginia
 629  Mekhi Lowery              =  +1.54      218  |   +0.49 1112 |   +1.05  482 |   +8.65  871 |  UIC
 630  Mike James                =  +1.54      255  |   -0.35 2062 |   +1.89  125 |  +12.89  554 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Aleks Alston              =  +1.54      147  |   +0.63  959 |   +0.91  606 |   +9.02  846 |  UAB
 632  Gabe Oldham               =  +1.54      153  |   +0.17 1482 |   +1.37  297 |   +4.74 1134 |  Drake
 633  Anthony Brown Jr          =  +1.53      146  |   +0.47 1128 |   +1.06  476 |  +21.55  167 |  Vanderbilt
 634  Fred Payne                =  +1.53      213  |   +2.94   29 |   -1.41 2985 |   +6.64 1001 |  Oregon
 635  Martin Carrere            =  +1.53       91  |   +0.98  665 |   +0.55  944 |  +25.01   90 |  Virginia
 636  Izan Almansa              =  +1.53      155  |   +0.58 1016 |   +0.96  568 |   +9.84  771 |  Gonzaga
 637  Efrem Johnson             =  +1.53      140  |   +2.01  153 |   -0.48 2233 |  +14.09  476 |  Virginia Tech
 638  Dylan Williamson          =  +1.53      228  |   +0.32 1296 |   +1.21  381 |  +16.33  364 |  Rhode Island
 639  Vaughn Weems              =  +1.53      228  |   +0.99  645 |   +0.54  967 |  +10.98  694 |  Nevada
 640  David Douglas Jr.         =  +1.53      253  |   +2.14  121 |   -0.62 2380 |   +4.10 1187 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Andrew Alekseyenko        =  +1.52      217  |   +0.16 1490 |   +1.36  300 |   +2.41 1356 |  Colgate
 642  Gustav Winther            =  +1.51      136  |   +1.43  376 |   +0.09 1530 |   +4.35 1168 |  Evansville
 643  Donovan Criss             =  +1.51      124  |   +0.42 1183 |   +1.10  456 |  +15.84  380 |  UTEP
 644  Tanner Toolson            =  +1.51      222  |   +2.21  112 |   -0.70 2448 |  +13.52  516 |  TCU
 645  Justin Nordin             =  +1.51      117  |   +0.01 1633 |   +1.50  245 |   +0.73 1521 |  Navy
 646  CHRIS.JONES               =  +1.51       89  |   +0.54 1053 |   +0.96  559 |  +16.00  376 |  Georgia St.
 647  Jan Vide                  =  +1.50       86  |   +0.58 1010 |   +0.92  593 |  +22.41  150 |  Virginia
 648  Tunde Vahlberg Fasasi     =  +1.50      182  |   +0.94  697 |   +0.56  934 |  +13.28  534 |  New Mexico
 649  Amarion Dickerson         =  +1.50      165  |   +1.33  431 |   +0.17 1421 |  +12.34  595 |  Grand Canyon
 650  Quante Berry              =  +1.50      150  |   +1.14  546 |   +0.36 1186 |  +15.72  393 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Teagan Moore              =  +1.49      211  |   +0.37 1229 |   +1.12  442 |   +3.44 1247 |  Western Ky.
 652  Gavin Sykes               =  +1.49      195  |   +0.43 1174 |   +1.06  475 |  +11.69  647 |  TCU
 653  AJ Bates                  =  +1.49      102  |   +0.12 1524 |   +1.37  296 |  +23.17  132 |  Utah St.
 654  Braden Pierce             =  +1.49      154  |   -0.03 1672 |   +1.52  242 |   +9.90  768 |  Col. of Charleston
 655  Elisee Assui              =  +1.49      182  |   +1.08  586 |   +0.40 1119 |  +16.08  372 |  Florida St.
 656  Alex Wilkins              =  +1.49      209  |   +1.40  393 |   +0.09 1527 |   +5.53 1077 |  Kentucky
 657  Ernas Valauskas           =  +1.48      100  |   +0.65  944 |   +0.84  671 |  +11.61  657 |  Dartmouth
 658  DeShawn Harris-Smith      =  +1.48      229  |   +0.82  806 |   +0.67  825 |   +2.80 1312 |  Delaware
 659  Rob Lee Jr.               =  +1.48      136  |   +0.74  871 |   +0.75  747 |  +12.88  555 |  Western Mich.
 660  Chase Thompson            =  +1.48      234  |   +0.91  729 |   +0.57  922 |   +5.54 1076 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Mason Klabo               =  +1.47      170  |   +1.84  208 |   -0.36 2094 |   +5.42 1084 |  Illinois St.
 662  Amael L'Etang             =  +1.47      217  |   +0.70  898 |   +0.77  732 |  +10.63  718 |  Dayton
 663  Peyton McCollum           =  +1.47      119  |   +1.60  301 |   -0.14 1802 |  +21.50  169 |  Iowa
 664  Curtis Givens III         =  +1.47       98  |   +0.22 1406 |   +1.24  361 |  +16.92  343 |  Ohio St.
 665  Gus Yalden                =  +1.47       78  |   +0.31 1312 |   +1.16  415 |  +12.36  591 |  Vermont
 666  Jaydon Young              =  +1.46      119  |   +0.36 1244 |   +1.10  448 |  +14.46  453 |  North Carolina
 667  Jaland Lowe               =  +1.46      312  |   +1.42  383 |   +0.04 1583 |  +10.46  735 |  Georgetown
 668  Tyler Perkins             =  +1.46      284  |   -0.25 1944 |   +1.71  176 |   +8.33  892 |  Villanova
 669  Roman Domon               =  +1.46      313  |   +0.30 1315 |   +1.16  414 |  +16.24  366 |  Murray St.
 670  Kanon Catchings           =  +1.46      262  |   +0.24 1381 |   +1.21  378 |   +8.45  885 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Josh Ward                 =  +1.46      208  |   +1.12  562 |   +0.34 1206 |   +4.87 1125 |  Cal St. Fullerton
 672  Grayson Grove             =  +1.46      179  |   +1.75  245 |   -0.30 1999 |  +14.59  447 |  Minnesota
 673  Jojo McIver               =  +1.45      162  |   +0.58 1007 |   +0.87  641 |   +7.87  923 |  Colorado St.
 674  Elijah Fisher             =  +1.45      227  |   +0.96  677 |   +0.49 1017 |   +7.76  927 |  Seton Hall
 675  Cooper Campbell           =  +1.45      250  |   +1.42  378 |   +0.03 1606 |   +3.98 1199 |  Liberty
 676  Kanaan Carlyle            =  +1.45      270  |   +1.48  360 |   -0.03 1687 |   +6.28 1025 |  Fla. Atlantic
 677  Nikas Stuknys             =  +1.45      117  |   +1.07  597 |   +0.38 1153 |   +9.75  776 |  UT Martin
 678  CJ Worsham                =  +1.44      105  |   +1.12  567 |   +0.33 1225 |   -0.25 1618 |  A&M-Corpus Christi
 679  Samis Calderon            =  +1.44      217  |   +0.53 1066 |   +0.91  600 |  +11.27  674 |  Butler
 680  Andrew Phillips           =  +1.44      137  |   +1.23  497 |   +0.21 1369 |  +20.06  213 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Bryce Slay                =  +1.44      292  |   +0.89  748 |   +0.55  949 |   +6.83  987 |  Marshall
 682  Ted Neal                  =  +1.44      131  |   +0.38 1220 |   +1.06  478 |   +7.64  937 |  App State
 683  Joaquim Boumtje Boumtje   =  +1.42      189  |   +0.04 1600 |   +1.38  290 |  +12.23  604 |  Duke
 684  Chuck Bailey III          =  +1.42      169  |   +1.08  587 |   +0.34 1210 |   +6.55 1007 |  Delaware
 685  Corneilous Williams       =  +1.42      132  |   +2.40   82 |   -0.98 2714 |   +9.26  817 |  Memphis
 686  Sergej Macura             =  +1.41       73  |   +0.81  812 |   +0.61  879 |  +31.91   20 |  UCLA
 687  DANIEL.JAMES              =  +1.41       83  |   +0.37 1232 |   +1.04  495 |  +10.08  755 |  Central Conn. St.
 688  Cam Miles                 =  +1.41      271  |   +1.52  338 |   -0.11 1773 |   +6.21 1033 |  UNLV
 689  Caleb Steger              =  +1.41       71  |   +1.04  608 |   +0.37 1179 |  +25.83   78 |  Texas St.
 690  Brewer Carruth            =  +1.41       91  |   -0.34 2046 |   +1.75  159 |   +6.58 1005 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  David Tubek               =  +1.41      198  |   +1.10  580 |   +0.31 1247 |   -1.66 1749 |  USC Upstate
 692  Lase Olalere              =  +1.41      217  |   +0.40 1206 |   +1.01  519 |   +3.46 1244 |  Charleston So.
 693  Ari Fulton                =  +1.41      218  |   +0.70  904 |   +0.70  788 |  +13.52  515 |  St. Bonaventure
 694  Josh Omojafo              =  +1.40      199  |   +0.88  752 |   +0.52  983 |  +12.00  623 |  South Fla.
 695  Baron Walker              =  +1.40       67  |   +0.41 1191 |   +0.99  533 |  +19.24  239 |  Butler
 696  Quan Lax                  =  +1.40       99  |   +0.93  715 |   +0.48 1037 |   -0.16 1613 |  North Ala.
 697  Jerrell Colbert           =  +1.40       69  |   +0.65  942 |   +0.75  745 |  +11.68  650 |  McNeese
 698  Jachai Cantave            =  +1.40       64  |   -0.16 1836 |   +1.56  226 |  +14.49  451 |  New Mexico St.
 699  Amare Bynum               =  +1.40      286  |   +1.54  325 |   -0.15 1810 |   +9.64  787 |  Ohio St.
 700  Eric Mahaffey             =  +1.40      154  |   +0.52 1075 |   +0.87  636 |  +13.93  492 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Jaden Matingou            =  +1.39      128  |   +0.25 1379 |   +1.15  423 |   +7.53  943 |  Hawaii
 702  Garrett Johnson           =  +1.39      231  |   +1.88  197 |   -0.48 2237 |  +12.10  614 |  South Fla.
 703  CJ Shaw                   =  +1.39      156  |   +0.43 1169 |   +0.96  563 |  +14.01  484 |  UC Santa Barbara
 704  Khoi Thurmon              =  +1.39      123  |   +0.13 1513 |   +1.27  348 |  +10.68  714 |  Old Dominion
 705  Brayden Young             =  +1.39      159  |   -0.59 2322 |   +1.98   97 |   +4.03 1194 |  Northeastern
 706  Elzie Harrington          =  +1.39      233  |   +0.95  687 |   +0.43 1081 |   +9.64  788 |  San Diego St.
 707  Dasonte Bowen             =  +1.38      263  |   +1.39  400 |   -0.00 1644 |  +12.43  587 |  Penn St.
 708  Sebastian Rancik          =  +1.38      269  |   +1.80  225 |   -0.42 2164 |  +16.12  371 |  Florida St.
 709  Jaden Brown               =  +1.38      101  |   -0.09 1752 |   +1.48  252 |  +11.46  664 |  Fairfield
 710  Frankquon Sherman         =  +1.38      162  |   +0.63  961 |   +0.75  744 |  +13.40  524 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Elijah Price              =  +1.38      237  |   +0.88  755 |   +0.50 1008 |  +10.39  740 |  Nevada
 712  Shane Cherry              =  +1.38      164  |   +0.88  756 |   +0.50 1001 |   -0.12 1607 |  Mercer
 713  Obinna Ekezie Jr.         =  +1.38      127  |   +0.57 1025 |   +0.81  698 |  +12.85  558 |  Louisville
 714  Devin Royal               =  +1.38      275  |   +0.58 1012 |   +0.80  705 |   +9.27  816 |  Villanova
 715  Torian Lee                =  +1.38       73  |   +0.43 1173 |   +0.95  575 |   +8.74  867 |  UC Irvine
 716  Brad Longcor III          =  +1.37      248  |   +1.43  374 |   -0.06 1717 |  +10.05  759 |  Santa Clara
 717  Terrence Hayes Jr.        =  +1.37       66  |   +0.44 1166 |   +0.93  585 |  +17.74  301 |  Wright St.
 718  Ian Platteeuw             =  +1.37      219  |   +0.06 1579 |   +1.31  328 |  +12.79  562 |  Davidson
 719  Kyler Fox                 =  +1.36       65  |   +0.99  651 |   +0.38 1166 |  +21.57  165 |  Tennessee Tech
 720  Edward Onyia              =  +1.36      138  |   +0.31 1309 |   +1.05  485 |   +4.62 1140 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Jayden Jones              =  +1.36      122  |   +0.51 1088 |   +0.85  662 |   -6.53 2163 |  Tennessee St.
 722  Sean Jones                =  +1.36      279  |   +0.37 1238 |   +0.99  534 |   +1.31 1467 |  Toledo
 723  Rueben Chinyelu           =  +1.36      210  |   +2.34   91 |   -0.98 2717 |   +9.13  831 |  Florida
 724  Derwin Hodge              =  +1.36      117  |   +0.80  815 |   +0.55  946 |   +4.16 1181 |  South Carolina St.
 725  RJ Johnson                =  +1.35      226  |   +0.55 1041 |   +0.80  706 |   +8.31  893 |  Mississippi St.
 726  Xabi Lopez                =  +1.35       69  |   +1.21  513 |   +0.15 1464 |  +11.57  660 |  Abilene Christian
 727  Taylor Bol Bowen          =  +1.35      122  |   +0.83  793 |   +0.52  981 |  +12.61  577 |  Oregon
 728  Grant Randall             =  +1.35      250  |   +0.89  745 |   +0.46 1051 |   +9.51  796 |  Dayton
 729  Jayson Petty              =  +1.34      164  |   +0.70  900 |   +0.64  843 |   -0.11 1606 |  Central Mich.
 730  Shane Kirker              =  +1.34      159  |   +1.15  539 |   +0.19 1386 |   -5.19 2040 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Austin Parks              =  +1.33      164  |   +0.33 1269 |   +1.00  524 |   +5.38 1088 |  Toledo
 732  Pop Isaacs                =  +1.33      230  |   +0.67  927 |   +0.66  829 |   +8.49  883 |  Oklahoma
 733  Matt Mayock               =  +1.33      231  |   +1.50  347 |   -0.17 1842 |   +3.96 1202 |  American
 734  Jeremiah Jackson          =  +1.33      265  |   +1.54  330 |   -0.20 1885 |   +5.00 1112 |  Southern Ill.
 735  Salim London              =  +1.33      250  |   +0.92  725 |   +0.42 1110 |   +4.96 1116 |  UAB
 736  Isaiah Watts              =  +1.33      187  |   +0.67  928 |   +0.66  831 |   +4.57 1146 |  UTSA
 737  Reid Cason                =  +1.33      123  |   +0.50 1106 |   +0.84  672 |  +12.98  544 |  UTEP
 738  Justin Kirby              =  +1.33      176  |   +0.34 1265 |   +0.99  536 |  +12.18  606 |  Miami (OH)
 739  Jalen Jackson             =  +1.33      291  |   +1.03  614 |   +0.29 1263 |  +11.64  655 |  Butler
 740  Danny Carbuccia           =  +1.33      208  |   -0.78 2524 |   +2.11   70 |   +6.69  997 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Caleb Williams            =  +1.32      201  |   +1.17  532 |   +0.15 1451 |  +13.04  543 |  Georgetown
 742  Isaac Hawkins             =  +1.32      161  |   +1.11  575 |   +0.21 1361 |   +4.53 1150 |  Utah Valley
 743  Braeden Shrewsberry       =  +1.32      279  |   +2.31   95 |   -0.99 2721 |  +10.73  713 |  Notre Dame
 744  Eric Chatfield Jr         =  +1.32       95  |   +1.15  540 |   +0.17 1426 |   +4.35 1165 |  Bryant
 745  Eetu Heinonen             =  +1.32       80  |   -0.07 1720 |   +1.39  288 |  +20.07  212 |  Davidson
 746  Junior County             =  +1.32      111  |   +0.93  706 |   +0.38 1155 |  +16.62  350 |  UConn
 747  Okku Federiko             =  +1.32      216  |   +0.50 1101 |   +0.82  689 |   +5.76 1060 |  Northwestern
 748  Sam Hughes                =  +1.32      261  |   +0.63  967 |   +0.69  806 |   +3.74 1222 |  Boston U.
 749  Owen Freeman              =  +1.31      111  |   +1.62  294 |   -0.30 2008 |  +12.84  559 |  Auburn
 750  Jordy Barnes              =  +1.31      229  |   +0.57 1028 |   +0.74  752 |   +3.19 1272 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  RaSheed Jones             =  +1.31      135  |   +0.64  948 |   +0.66  828 |  +11.09  685 |  Rutgers
 752  Trent Perry               =  +1.31      117  |   +2.09  133 |   -0.78 2531 |  +15.79  386 |  Kansas
 753  Trevor Mullin             =  +1.30      281  |   +1.32  439 |   -0.01 1663 |   -0.48 1647 |  Yale
 754  Victor Payne              =  +1.30      118  |   +0.70  899 |   +0.59  897 |   +4.29 1173 |  Central Conn. St.
 755  Paulius Murauskas         =  +1.30      283  |   +1.36  412 |   -0.07 1729 |  +12.71  570 |  Arizona St.
 756  Miles Rubin               =  +1.29      199  |   -0.09 1742 |   +1.38  289 |  +12.03  619 |  Tennessee
 757  K.J. Windham              =  +1.29      236  |   +0.91  727 |   +0.38 1161 |   +7.75  928 |  James Madison
 758  Koren Johnson             =  +1.29      124  |   +0.15 1501 |   +1.14  427 |   +8.02  911 |  Portland St.
 759  Max Vanlaningham          =  +1.29       97  |   +0.08 1555 |   +1.21  388 |   +2.49 1350 |  Long Beach St.
 760  Brady Dunlap              =  +1.29      144  |   +0.25 1369 |   +1.03  502 |  +11.92  631 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Pearson Carmichael        =  +1.29      190  |   +0.26 1362 |   +1.03  506 |  +12.27  601 |  Boise St.
 762  Caleb Sanders             =  +1.28      245  |   +1.83  211 |   -0.55 2313 |   +6.32 1021 |  Tennessee Tech
 763  Gallagher Placide         =  +1.27      179  |   +0.33 1273 |   +0.94  582 |  +12.02  621 |  Wake Forest
 764  Aaron McBride             =  +1.27      192  |   +0.95  682 |   +0.31 1242 |   +8.80  859 |  LMU (CA)
 765  D.J. Wagner               =  +1.27      252  |   +1.26  479 |   +0.01 1628 |   +6.27 1026 |  Maryland
 766  Barrington Hargress       =  +1.27      256  |   +0.78  831 |   +0.48 1032 |   +5.18 1098 |  Colorado
 767  Ben Oosterbaan            =  +1.26      195  |   -0.04 1685 |   +1.30  331 |   +8.20  901 |  San Francisco
 768  M.J. Wardlow              =  +1.26       93  |   +0.87  757 |   +0.39 1138 |  +16.20  367 |  Lamar University
 769  Nate Pickens              =  +1.26      137  |   +0.55 1043 |   +0.70  787 |  +14.69  436 |  BYU
 770  Jaxon Johnson             =  +1.25      106  |   +0.52 1074 |   +0.73  765 |   +8.28  898 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Ryan Hunt                 =  +1.25       97  |   +1.31  446 |   -0.06 1715 |  +18.11  286 |  TCU
 772  Michael Marcus Jr.        =  +1.25       70  |   +0.51 1094 |   +0.74  751 |  +21.03  183 |  George Mason
 773  Kaia Isaac                =  +1.25      177  |   -0.47 2204 |   +1.72  171 |   +0.48 1546 |  Portland
 774  Trevon Payton             =  +1.25      194  |   -0.40 2123 |   +1.65  202 |   +2.96 1296 |  Bradley
 775  Darren Buchanan Jr.       =  +1.25      201  |   +0.94  701 |   +0.31 1250 |   +8.52  880 |  Rutgers
 776  Luca Vincini              =  +1.24      107  |   -0.01 1654 |   +1.25  360 |  +13.41  523 |  San Diego St.
 777  Denton Forsythe           =  +1.24       94  |   +0.56 1036 |   +0.68  811 |  +13.84  498 |  Tulsa
 778  Michael Phillips II       =  +1.24       99  |   +0.48 1121 |   +0.76  738 |  +20.30  208 |  Marquette
 779  Nick Allen                =  +1.24       80  |   +0.69  912 |   +0.55  948 |  +10.53  726 |  Illinois St.
 780  Alex Lloyd                =  +1.24       74  |   +0.91  728 |   +0.33 1231 |  +18.62  262 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Makhan Diouf              =  +1.24      132  |   -0.18 1866 |   +1.42  277 |   +0.92 1506 |  Lindenwood
 782  TJ Drain                  =  +1.24      110  |   +1.02  628 |   +0.22 1354 |   +7.94  915 |  Liberty
 783  Riccardo Greppi           =  +1.24      125  |   -0.23 1922 |   +1.47  258 |   -0.33 1626 |  Sam Houston
 784  Jamari McDowell           =  +1.24      195  |   +1.67  275 |   -0.43 2181 |   +8.75  865 |  Wake Forest
 785  Nikola Dzepina            =  +1.24      244  |   +0.93  710 |   +0.31 1252 |   +6.89  982 |  Washington
 786  Bilal Abdur-Rahman        =  +1.23      124  |   -0.21 1899 |   +1.44  266 |   +7.41  955 |  Alabama A&M
 787  Wesley Yates III          =  +1.23       67  |   +0.80  820 |   +0.43 1087 |  +23.14  135 |  Washington
 788  Dax Hall                  =  +1.23      129  |   +1.80  227 |   -0.57 2334 |  +15.65  400 |  New Mexico
 789  Marcus Kell               =  +1.22      207  |   +0.97  669 |   +0.25 1311 |   +7.95  914 |  Furman
 790  Braydon Hawthorne         =  +1.22      121  |   +1.00  643 |   +0.23 1345 |   +7.93  918 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  CJ Beaumont               =  +1.22       80  |   +0.25 1370 |   +0.97  558 |  +13.93  490 |  Kennesaw St.
 792  Filip Petkovski           =  +1.22      180  |   +1.06  600 |   +0.16 1440 |   +6.33 1020 |  UT Martin
 793  Ryan Burbach              =  +1.22      116  |   -0.21 1902 |   +1.43  273 |   +7.22  966 |  Cornell
 794  Kyle Jorgensen            =  +1.22      220  |   +0.57 1018 |   +0.64  842 |   +6.17 1038 |  Colorado St.
 795  Dominick Nelson           =  +1.22      228  |   +1.02  632 |   +0.20 1381 |   +2.73 1319 |  Utah Valley
 796  Ayden Evans               =  +1.22      198  |   +0.30 1318 |   +0.92  597 |   +2.24 1367 |  Maine
 797  Brayden O'Connor          =  +1.22      265  |   -0.63 2358 |   +1.84  139 |  +12.05  617 |  George Mason
 798  Aaron Bradshaw            =  +1.22      105  |   +0.59 1002 |   +0.63  859 |   -7.25 2228 |  Tennessee St.
 799  Willie Piggott Jr         =  +1.22       76  |   +0.28 1347 |   +0.94  580 |   +6.37 1016 |  Troy
 800  Gavin Placide             =  +1.22      263  |   +0.40 1207 |   +0.82  685 |   +8.99  848 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Josiah Parker             =  +1.21      165  |   +1.27  470 |   -0.06 1720 |  +11.21  680 |  Georgetown
 802  Efe Demirel               =  +1.21      174  |   +0.39 1211 |   +0.82  687 |  +12.13  609 |  Grand Canyon
 803  Ernest Shelton            =  +1.20      206  |   +0.96  674 |   +0.24 1324 |  +13.56  509 |  Boston College
 804  Christian Martin          =  +1.20       68  |   +0.63  958 |   +0.57  920 |  +13.62  507 |  Massachusetts
 805  William Whorton           =  +1.20       91  |   +0.92  718 |   +0.28 1279 |  +11.38  668 |  Memphis
 806  Adlan Elamin              =  +1.20      104  |   +0.48 1122 |   +0.72  771 |  +15.81  383 |  Cincinnati
 807  Jalen Pitre               =  +1.20      101  |   +0.61  983 |   +0.59  900 |   -1.29 1713 |  Buffalo
 808  Dominykas Daubaris        =  +1.19      102  |   +0.92  724 |   +0.28 1282 |  +15.75  390 |  California
 809  Jaden Bailes              =  +1.19      144  |   +0.74  867 |   +0.45 1061 |  +14.15  469 |  Seattle U
 810  Jaxon Kohler              =  +1.19      187  |   +1.55  322 |   -0.36 2089 |  +12.92  551 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Josiah Moore              =  +1.19      211  |   +0.57 1020 |   +0.62  866 |   +4.30 1172 |  Tulane
 812  Caleb Embeya              =  +1.19      176  |   +1.13  551 |   +0.06 1554 |   +8.08  906 |  Towson
 813  Tariq Francis             =  +1.19      215  |   +1.38  403 |   -0.19 1867 |   +8.41  888 |  Rutgers
 814  Rrezon Elezaj             =  +1.19       67  |   +0.34 1263 |   +0.85  664 |  +11.26  675 |  App State
 815  Trey McKenney             =  +1.19      287  |   +2.11  132 |   -0.92 2657 |   +6.12 1043 |  Michigan
 816  De'Ante Green             =  +1.18      215  |   +0.47 1132 |   +0.71  781 |   +9.40  805 |  Tennessee Tech
 817  Armandas Bancevicius      =  +1.18       99  |   +0.03 1614 |   +1.15  422 |   +9.36  809 |  UT Martin
 818  Justin Begg               =  +1.18      172  |   +0.75  861 |   +0.43 1088 |   -2.43 1828 |  Sam Houston
 819  Isaiah Johnson-Arigu      =  +1.18      236  |   +1.69  269 |   -0.51 2265 |   -2.99 1871 |  UNI
 820  Drayton Jones             =  +1.17      214  |   +0.71  891 |   +0.46 1055 |  +13.29  531 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Aginaldo Neto             =  +1.17      286  |   +0.80  819 |   +0.37 1174 |  +10.28  744 |  Boise St.
 822  Dylan Darling             =  +1.17      235  |   -0.50 2230 |   +1.67  191 |  +12.24  603 |  Grand Canyon
 823  Chendall Weaver           =  +1.17      142  |   +0.55 1048 |   +0.62  864 |  +20.05  214 |  Houston
 824  Brian Harris              =  +1.17       97  |   +0.38 1219 |   +0.79  715 |   +4.52 1152 |  South Carolina St.
 825  Kaleb Banks               =  +1.17      122  |   +0.01 1625 |   +1.15  420 |   +8.55  876 |  Tulsa
 826  Jaylon Dean-Vines         =  +1.17       88  |   +0.52 1083 |   +0.65  839 |   +3.77 1219 |  McNeese
 827  Jeremiah Davis            =  +1.16      176  |   +1.98  164 |   -0.81 2554 |   +2.16 1376 |  Montana St.
 828  Luke Skaljac              =  +1.16      152  |   +0.59  998 |   +0.57  921 |  +10.21  746 |  Miami (OH)
 829  Jaxson Thompson           =  +1.16      240  |   +1.28  466 |   -0.12 1784 |   +2.67 1324 |  Rice
 830  Jake Wahlin               =  +1.16      174  |   +0.81  808 |   +0.35 1197 |  +12.61  576 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Langston Redfield         =  +1.15      104  |   +0.41 1189 |   +0.74  754 |   +5.72 1064 |  UC Irvine
 832  Ofri Naveh                =  +1.15      232  |   +0.52 1077 |   +0.63  853 |   +2.65 1329 |  Middle Tenn.
 833  Cedric Taylor III         =  +1.15      276  |   -0.13 1789 |   +1.28  343 |   +2.75 1315 |  Howard
 834  Jamier Jones              =  +1.15      170  |   +0.36 1249 |   +0.79  709 |  +19.76  224 |  Missouri
 835  Camden Heide              =  +1.15      201  |   +0.96  673 |   +0.19 1398 |  +11.01  693 |  South Carolina
 836  Jacob Bannarbie           =  +1.15      182  |   +0.33 1276 |   +0.82  686 |   +7.93  916 |  Providence
 837  Evan Ashe                 =  +1.15      144  |   +0.55 1051 |   +0.60  887 |   +2.81 1311 |  Binghamton
 838  Kenyon DeMuynck           =  +1.14      175  |   +0.95  691 |   +0.20 1382 |   -3.28 1898 |  Idaho St.
 839  Dylan Ducommun            =  +1.14      183  |   +0.36 1242 |   +0.78  721 |   -4.17 1964 |  Buffalo
 840  Kris Parker               =  +1.14      133  |   -0.70 2439 |   +1.84  141 |  +10.88  703 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jack Benter               =  +1.14      204  |   +1.15  543 |   -0.00 1647 |   +9.62  791 |  Purdue
 842  Tylen Riley               =  +1.14      155  |   +0.31 1299 |   +0.83  680 |  +11.88  634 |  Cincinnati
 843  Parker Jones              =  +1.13      195  |   +0.90  737 |   +0.23 1337 |   +1.82 1417 |  Colgate
 844  Xavier Amos               =  +1.13      109  |   -0.24 1941 |   +1.38  294 |   +9.15  828 |  Loyola Chicago
 845  Mekai Johnson             =  +1.13       79  |   +0.03 1611 |   +1.10  453 |  +12.50  583 |  Saint Joseph's
 846  Sam Brown                 =  +1.13      250  |   +0.38 1214 |   +0.75  748 |  +11.34  670 |  Davidson
 847  Taj Au-Duke               =  +1.13      231  |   +0.42 1180 |   +0.71  786 |  +12.29  598 |  St. Bonaventure
 848  Bubz Alvarez              =  +1.13      131  |   -0.04 1684 |   +1.17  409 |  +11.62  656 |  Houston Christian
 849  Avantae Parker            =  +1.13      188  |   +0.89  749 |   +0.24 1321 |   -0.37 1630 |  Queens (NC)
 850  Oscar Goodman             =  +1.12       79  |   +0.63  960 |   +0.49 1013 |  +16.87  344 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Tre Holloman              =  +1.12      192  |   +0.95  693 |   +0.18 1417 |  +10.20  747 |  Grand Canyon
 852  Zach Halligan             =  +1.12      147  |   -0.23 1925 |   +1.35  307 |  +10.61  720 |  Akron
 853  Acen Jimenez              =  +1.12      117  |   +0.93  712 |   +0.19 1394 |   +6.17 1039 |  Dartmouth
 854  Josh Gatete               =  +1.12      144  |   +1.31  442 |   -0.20 1872 |   +4.40 1160 |  Air Force
 855  Jalen Vazquez             =  +1.12      187  |   +1.03  623 |   +0.09 1526 |   +3.10 1283 |  Lehigh
 856  Phat Phat Brooks          =  +1.11      215  |   +1.52  335 |   -0.41 2152 |   -1.91 1775 |  Central Mich.
 857  Brock Mendoza             =  +1.11      113  |   +1.20  517 |   -0.08 1745 |   +1.04 1493 |  Central Mich.
 858  Davion Hill               =  +1.11      175  |   +1.50  350 |   -0.39 2125 |  +11.14  681 |  San Diego
 859  Halvine Dzellat           =  +1.11      225  |   +0.10 1543 |   +1.02  516 |  +12.42  588 |  Seattle U
 860  Chaz Watson               =  +1.11      196  |   +0.79  824 |   +0.31 1241 |   +7.23  963 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Hudson Scroggins          =  +1.11       65  |   +0.93  714 |   +0.18 1402 |  +10.59  722 |  Valparaiso
 862  Anthony Nimani            =  +1.11      197  |   +0.21 1418 |   +0.89  617 |   +5.58 1073 |  Cornell
 863  Troy Plumtree             =  +1.11       97  |   +1.89  194 |   -0.78 2527 |   +2.23 1369 |  Cal Poly
 864  Finley Bizjack            =  +1.11      207  |   +0.83  789 |   +0.28 1283 |  +12.76  567 |  West Virginia
 865  Hunter Harding            =  +1.11      127  |   +1.45  371 |   -0.34 2068 |   +0.36 1563 |  Elon
 866  TreVaun Clark             =  +1.10      109  |   +0.69  917 |   +0.42 1105 |   +6.16 1040 |  UT Arlington
 867  Sir Issac Herron          =  +1.10       90  |   +0.74  870 |   +0.36 1184 |   +6.42 1014 |  Temple
 868  Rolyns Aligbe             =  +1.10      144  |   -0.11 1762 |   +1.20  391 |  +14.14  470 |  Xavier
 869  Isaiah Lewis              =  +1.10       91  |   +0.07 1572 |   +1.03  501 |   -0.42 1639 |  A&M-Corpus Christi
 870  Micah Robinson            =  +1.09      284  |   +1.57  314 |   -0.48 2232 |  +10.41  739 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Bubu Benjamin             =  +1.09      194  |   +0.31 1301 |   +0.78  722 |   +8.26  899 |  Old Dominion
 872  Imanuel Zorgvol           =  +1.09      128  |   +0.01 1623 |   +1.08  469 |   +1.28 1471 |  Hofstra
 873  Jayden Tyler              =  +1.09      112  |   +0.01 1641 |   +1.08  464 |   +2.51 1345 |  Youngstown St.
 874  Mouhamed Sylla            =  +1.09      141  |   +0.67  933 |   +0.42 1107 |  +13.35  527 |  West Virginia
 875  Yonatan Levy              =  +1.08      188  |   +0.74  863 |   +0.34 1205 |   +5.00 1113 |  Chattanooga
 876  Elliot Cadeau             =  +1.08      280  |   +0.29 1328 |   +0.79  711 |   +6.89  983 |  Michigan
 877  Tristan Beckford          =  +1.08      199  |   +1.24  492 |   -0.16 1830 |   +4.02 1196 |  Bowling Green
 878  Jeremiah Anderson         =  +1.08      128  |   +0.52 1087 |   +0.56  930 |   +3.20 1271 |  Merrimack
 879  Trevon Carter-Givens      =  +1.08       92  |   -0.37 2095 |   +1.45  263 |  +13.99  486 |  Creighton
 880  Joah Chappelle            =  +1.08      140  |   +0.55 1039 |   +0.52  984 |   +4.62 1141 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Lathan Sommerville        =  +1.08      125  |   +1.23  501 |   -0.15 1822 |   +8.70  869 |  Washington
 882  Damarien Yates            =  +1.07       84  |   +0.15 1496 |   +0.93  591 |   -0.46 1644 |  North Ala.
 883  Tahaad Pettiford          =  +1.07      196  |   +1.17  528 |   -0.10 1767 |   +8.29  896 |  Auburn
 884  Kamden McGilveary         =  +1.07       89  |   +1.12  566 |   -0.05 1707 |   -3.56 1920 |  Ball St.
 885  Noah Lewis                =  +1.07      110  |   +0.45 1154 |   +0.62  865 |  +13.46  519 |  Wright St.
 886  Brandon Lee               =  +1.07      215  |   +1.45  370 |   -0.39 2121 |   +7.41  954 |  James Madison
 887  Aleksa Milenkovic         =  +1.06       68  |   +0.91  726 |   +0.15 1453 |   +6.06 1047 |  California Baptist
 888  Evan Boisdur              =  +1.06      172  |   +0.68  924 |   +0.39 1148 |   +1.61 1433 |  Abilene Christian
 889  Jelani Hamilton           =  +1.06      161  |   +1.78  231 |   -0.72 2481 |   +8.62  873 |  Fla. Atlantic
 890  Colin White               =  +1.06      107  |   +0.22 1415 |   +0.84  666 |  +10.80  706 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Noah Cleveland            =  +1.06      158  |   +0.17 1472 |   +0.89  627 |   +4.26 1176 |  Illinois St.
 892  Milhan Charles            =  +1.06      120  |   +0.73  877 |   +0.33 1221 |   +8.91  854 |  Fla. Atlantic
 893  Tyler Doyle               =  +1.06      297  |   +0.71  890 |   +0.34 1200 |   -6.02 2123 |  Bellarmine
 894  Eli Shetlar               =  +1.06      154  |   -0.48 2212 |   +1.53  234 |   +5.46 1082 |  Drake
 895  Samuel Hincapie           =  +1.05      220  |   +0.31 1300 |   +0.74  757 |   +2.60 1336 |  North Dakota
 896  Sam Wright                =  +1.05      174  |   +0.83  791 |   +0.22 1349 |   +2.45 1353 |  Colgate
 897  Antonio Dorn              =  +1.05       91  |   +0.96  679 |   +0.09 1524 |  +13.45  520 |  Wake Forest
 898  Taj Manning               =  +1.05      125  |   +0.33 1285 |   +0.73  769 |  +17.03  337 |  Iowa St.
 899  Jaidyn Coon               =  +1.05       77  |   +0.50 1107 |   +0.56  941 |  +24.49  102 |  Iowa
 900  Nils Cooper               =  +1.05      181  |   -0.06 1704 |   +1.11  446 |   +1.98 1398 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Montana Wheeler           =  +1.05      112  |   +0.83  792 |   +0.22 1350 |   +5.73 1063 |  Kansas St.
 902  Will James, Jr.           =  +1.05      178  |   -0.31 2012 |   +1.36  301 |   +2.02 1394 |  Toledo
 903  Kayvaun Mulready          =  +1.05      282  |   +1.91  184 |   -0.86 2595 |  +10.08  756 |  Georgetown
 904  Onyx Nnani                =  +1.05      224  |   -0.01 1656 |   +1.06  479 |   -0.56 1654 |  Bryant
 905  Jalen Haralson            =  +1.04      144  |   +0.82  802 |   +0.22 1351 |   +9.98  763 |  Tennessee
 906  Jhett Carter              =  +1.04      170  |   +2.05  145 |   -1.01 2746 |   +1.62 1432 |  Wofford
 907  Jayden Harris             =  +1.04      235  |   +0.49 1109 |   +0.55  954 |   +3.03 1289 |  UMass Lowell
 908  Kobi Williams             =  +1.04      172  |   +1.19  521 |   -0.15 1814 |   +7.49  946 |  Tulsa
 909  Alex Mack                 =  +1.04      129  |   +0.15 1497 |   +0.89  619 |   -4.31 1974 |  Canisius
 910  Jay Rodgers               =  +1.04       88  |   +0.52 1079 |   +0.52  982 |  +15.60  402 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Emmanuel Okorafor         =  +1.04       87  |   +0.71  887 |   +0.32 1234 |  +11.54  662 |  Wichita St.
 912  Cooper Schwieger          =  +1.03      115  |   +0.29 1324 |   +0.74  753 |  +18.81  254 |  Florida St.
 913  Gavin Doty                =  +1.03      188  |   +0.99  652 |   +0.05 1578 |  +12.27  600 |  Syracuse
 914  T.O. Barrett              =  +1.03      117  |   -0.87 2606 |   +1.91  120 |  +20.78  193 |  Vanderbilt
 915  Isaiah Brown              =  +1.03      108  |   +0.83  794 |   +0.21 1373 |   +9.97  765 |  Florida
 916  Michael Zanoni            =  +1.03      290  |   +0.93  711 |   +0.10 1518 |   +2.52 1344 |  Penn
 917  Kolton Mitchell           =  +1.03      189  |   +1.35  424 |   -0.31 2024 |   +6.07 1046 |  Ohio
 918  Kole Williams             =  +1.03      142  |   +0.95  684 |   +0.07 1548 |   +0.12 1581 |  Le Moyne
 919  Jordan Smith Jr           =  +1.02      209  |   +1.29  455 |   -0.27 1964 |   +6.86  986 |  Arkansas
 920  Luka Savanovic            =  +1.02       89  |   +0.87  758 |   +0.15 1452 |   +4.50 1155 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Korbin Dixon              =  +1.02       75  |   -0.26 1958 |   +1.28  342 |   +6.45 1013 |  Elon
 922  Ven-Allen Lubin           =  +1.01      253  |   +0.70  901 |   +0.31 1246 |  +13.54  511 |  NC State
 923  Will Felton               =  +1.01      144  |   -0.49 2221 |   +1.50  244 |   +7.32  960 |  N.C. A&T
 924  Trey Pearson              =  +1.01       89  |   -0.16 1837 |   +1.17  407 |  +17.42  314 |  High Point
 925  Duke Brennan              =  +1.01       74  |   +0.57 1019 |   +0.44 1077 |  +21.07  181 |  Oklahoma
 926  Kaden Magwood             =  +1.01       91  |   -0.08 1737 |   +1.09  459 |  +14.03  482 |  Murray St.
 927  Gerard O'Keefe            =  +1.01      234  |   +0.59 1003 |   +0.42 1104 |   +7.00  980 |  Columbia
 928  Luke Wilson               =  +1.01      172  |   +0.35 1255 |   +0.65  836 |   +8.56  875 |  Syracuse
 929  Jovan Milicevic           =  +1.01      227  |   -0.17 1856 |   +1.18  405 |  +12.01  622 |  Xavier
 930  Darius Ratliff            =  +1.01      193  |   +0.62  971 |   +0.38 1156 |  +18.30  275 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  LA Pratt                  =  +1.00      272  |   +0.96  680 |   +0.05 1581 |   +3.67 1227 |  Northwestern
 932  Greg Jones                =  +1.00      213  |   +0.61  982 |   +0.39 1146 |   +2.13 1380 |  American
 933  Julius Thedford           =  +1.00      159  |   +0.73  878 |   +0.28 1284 |   +7.14  971 |  Memphis
 934  Tajh Ariza                =  +1.00      125  |   +0.30 1314 |   +0.70  793 |   +5.26 1094 |  Oregon
 935  Ryan Beasley              =  +1.00      272  |   +0.91  731 |   +0.09 1528 |   +6.21 1030 |  Washington
 936  Fynn Lastring             =  +1.00      110  |   +0.65  947 |   +0.35 1191 |   +7.89  922 |  New Mexico
 937  Johan Munch               =  +0.99      142  |   +0.68  923 |   +0.31 1243 |  +10.93  700 |  SMU
 938  Malachi Richmond          =  +0.99      142  |   +0.62  978 |   +0.38 1168 |   -7.25 2230 |  Eastern Wash.
 939  Semaj Stampley            =  +0.98      115  |   +1.82  215 |   -0.84 2573 |   +7.99  912 |  South Dakota St.
 940  Jacob Bascom              =  +0.98       93  |   -0.35 2065 |   +1.34  314 |   +3.85 1212 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Kamari Jones              =  +0.98      105  |   -0.09 1751 |   +1.08  467 |   -1.16 1703 |  LIU
 942  Sekou Konneh              =  +0.98      151  |   +1.21  508 |   -0.23 1914 |  +11.72  645 |  San Diego
 943  Anthony Isaac Jr.         =  +0.98      161  |   +0.23 1398 |   +0.75  743 |   +3.95 1205 |  Purdue Fort Wayne
 944  Rashad King               =  +0.98      314  |   +0.59 1004 |   +0.39 1134 |   -0.33 1625 |  Northeastern
 945  Kendall Campbell          =  +0.98      132  |   +1.00  640 |   -0.01 1666 |   +5.72 1065 |  ETSU
 946  Alonzo Dodd               =  +0.98      192  |   +1.25  484 |   -0.27 1961 |   -3.39 1908 |  East Texas A&M
 947  Braden Frager             =  +0.98      230  |   +1.23  503 |   -0.25 1935 |  +14.73  434 |  Nebraska
 948  Malick Kordel             =  +0.98      123  |   +0.20 1432 |   +0.78  725 |  +14.01  483 |  Minnesota
 949  LeJuan Watts              =  +0.98      229  |   +0.74  864 |   +0.24 1332 |   +6.61 1004 |  Washington
 950  Ty'Reek Coleman           =  +0.97      119  |   +0.74  865 |   +0.23 1338 |  +20.04  215 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Davion Hannah             =  +0.97       99  |   -0.17 1848 |   +1.14  431 |  +18.51  264 |  South Carolina
 952  Matthieu Biembongo        =  +0.97      111  |   -0.98 2709 |   +1.95  107 |   -0.22 1616 |  Western Ill.
 953  Xavier McKinney           =  +0.97      116  |   +1.27  472 |   -0.30 2005 |   +1.88 1406 |  Cleveland St.
 954  Jaylin Stewart            =  +0.96      105  |   +1.39  402 |   -0.42 2168 |   +6.27 1027 |  SMU
 955  Marcis Ponder             =  +0.96      174  |   +0.74  868 |   +0.22 1347 |  +16.46  357 |  Florida St.
 956  Seydina N'Diaye           =  +0.96      147  |   -0.05 1698 |   +1.01  520 |   +6.18 1036 |  FIU
 957  Kendrick De Luna          =  +0.96      104  |   +0.33 1279 |   +0.63  856 |   +7.39  956 |  Cal St. Fullerton
 958  Anton Bonke               =  +0.96       96  |   +0.27 1353 |   +0.69  810 |  +15.70  396 |  Michigan St.
 959  Tristian Ford             =  +0.96      265  |   +1.47  362 |   -0.51 2268 |   +7.80  926 |  Dayton
 960  Luke Laczkowski           =  +0.96       84  |   +0.27 1351 |   +0.68  814 |  +13.41  522 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Josh Bowman               =  +0.96      101  |   +1.28  464 |   -0.32 2042 |   +8.54  877 |  Chattanooga
 962  CJ Luster                 =  +0.96      229  |   +1.62  296 |   -0.66 2416 |   +7.43  951 |  UNCW
 963  Jeremy Clayville          =  +0.95       89  |   +0.09 1546 |   +0.86  649 |   +0.00 1594 |  Le Moyne
 964  Josh Reed                 =  +0.95      244  |   +0.89  743 |   +0.06 1555 |  +10.78  708 |  Penn St.
 965  Khaafiq Myers             =  +0.95      234  |   +0.35 1254 |   +0.60  889 |   +6.80  988 |  Saint Joseph's
 966  Jean Aranguren            =  +0.95      186  |   +0.29 1335 |   +0.66  826 |  +15.89  379 |  George Washington
 967  Jazz Gardner              =  +0.95      130  |   -0.29 2000 |   +1.24  365 |  +12.36  593 |  Saint Mary's (CA)
 968  Jake Holmes               =  +0.95      143  |   +0.77  846 |   +0.18 1409 |   +1.03 1495 |  UC San Diego
 969  Kris Keinys               =  +0.95      121  |   +0.44 1164 |   +0.50 1000 |  +10.93  699 |  Houston Christian
 970  Drae Vasser               =  +0.94       80  |   +0.52 1076 |   +0.42 1101 |   +3.97 1201 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Michael Madueme           =  +0.94      150  |   -0.62 2347 |   +1.56  218 |   +9.09  836 |  Columbia
 972  Giannos Xanthopoulos      =  +0.94       85  |   -0.65 2395 |   +1.60  210 |   +6.13 1042 |  New Hampshire
 973  Jayce Nathaniel           =  +0.94      170  |   +0.46 1142 |   +0.48 1025 |   +6.05 1048 |  UIC
 974  Skyy Clark                =  +0.94      296  |   +1.11  569 |   -0.18 1849 |  +15.36  411 |  LSU
 975  Jacob McFarland           =  +0.94       67  |   +0.97  672 |   -0.03 1686 |  +11.67  652 |  Pacific
 976  LJ Smith                  =  +0.94      152  |   +0.86  769 |   +0.08 1545 |  +11.98  626 |  Ohio St.
 977  Kerem Konan               =  +0.94      209  |   +0.38 1225 |   +0.56  937 |   +7.44  950 |  Duquesne
 978  Milan Momcilovic          =  +0.93      268  |   +1.03  622 |   -0.09 1755 |   +2.41 1358 |  Kentucky
 979  Logan Imes                =  +0.93      193  |   +0.36 1241 |   +0.57  924 |   +8.85  857 |  Notre Dame
 980  Jonovan Wilkinson         =  +0.93      166  |   +1.36  418 |   -0.43 2172 |   +5.96 1050 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Tyrin Jones               =  +0.93      287  |   +1.30  453 |   -0.37 2101 |   +3.97 1200 |  UNLV
 982  Tylis Jordan              =  +0.92      297  |   +1.54  326 |   -0.62 2382 |   +8.78  862 |  Georgia Tech
 983  Amon Dörries              =  +0.92      223  |   +2.15  119 |   -1.23 2884 |   +6.21 1032 |  Richmond
 984  Adriel Nyorha             =  +0.92      275  |   +1.10  579 |   -0.18 1851 |   +5.20 1096 |  Pacific
 985  Mohammad Habhab           =  +0.92      184  |   +0.48 1120 |   +0.44 1079 |   +5.87 1053 |  Eastern Mich.
 986  Arne Osojnik              =  +0.92       76  |   -0.29 2003 |   +1.21  383 |   +2.18 1375 |  Northwestern St.
 987  Malik Reneau              =  +0.91      167  |   +0.83  787 |   +0.08 1535 |  +15.70  397 |  Miami (FL)
 988  Bo Ogden                  =  +0.91      114  |   +0.03 1615 |   +0.89  624 |  +19.99  216 |  Texas
 989  Dominik Robinson          =  +0.91      121  |   +1.17  534 |   -0.26 1949 |   +2.99 1294 |  Washington St.
 990  Jimmy Oladokun Jr.        =  +0.90      196  |   -0.42 2144 |   +1.32  321 |   +2.47 1351 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Javan Simmons             =  +0.90      209  |   +0.92  717 |   -0.02 1670 |   +4.19 1179 |  Ohio
 992  Joshua Dalton             =  +0.90      248  |   +0.57 1023 |   +0.33 1219 |   -2.04 1787 |  Elon
 993  Kayde Dotson              =  +0.90      104  |   +0.01 1631 |   +0.89  622 |   +4.44 1157 |  UC San Diego
 994  Jayden Riley              =  +0.90       76  |   +0.46 1141 |   +0.44 1073 |   -0.53 1652 |  SIUE
 995  Zach Clemence             =  +0.90      193  |   +1.39  395 |   -0.50 2248 |  +10.33  743 |  Texas A&M
 996  Nick Townsend             =  +0.89      320  |   +0.54 1061 |   +0.35 1193 |   +6.67  999 |  Stanford
 997  Elijah Parker             =  +0.89      111  |   +0.07 1563 |   +0.82  690 |   +1.43 1457 |  Central Conn. St.
 998  Todd Brogna               =  +0.89      215  |   +0.16 1489 |   +0.73  764 |   -0.38 1632 |  Merrimack
 999  Davis Fogle               =  +0.89      236  |   +0.71  892 |   +0.18 1418 |   +7.73  929 |  Gonzaga
1000  Jackson Holt              =  +0.89      121  |   -0.30 2008 |   +1.19  402 |   -0.66 1662 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Clyde Walters             =  +0.89       91  |   +0.04 1605 |   +0.85  661 |  +12.26  602 |  Providence
1002  Luke Winkel               =  +0.88      196  |   +0.69  909 |   +0.19 1389 |   +3.05 1287 |  North Dakota
1003  A'lahn Sumler             =  +0.88      272  |   +0.83  788 |   +0.05 1577 |  +12.43  586 |  Pittsburgh
1004  Jaxson Bell               =  +0.88       78  |   +0.24 1382 |   +0.64  849 |   +9.25  818 |  Furman
1005  Darnell Lloyd IV          =  +0.88      115  |   -0.85 2594 |   +1.73  165 |   +5.39 1087 |  Boston U.
1006  Efeosa Oliogu-Elabor      =  +0.88      187  |   -0.03 1674 |   +0.91  607 |  +13.05  541 |  George Mason
1007  Trevon Lewis              =  +0.87       91  |   +0.17 1479 |   +0.70  790 |  -11.38 2564 |  Texas Southern
1008  Isaiah Sy                 =  +0.87      168  |   -0.79 2536 |   +1.66  195 |   +9.02  845 |  San Diego St.
1009  Alliou Fall               =  +0.87      126  |   -0.83 2577 |   +1.70  181 |   +5.13 1100 |  Iona
1010  Derek Rollins             =  +0.87       98  |   +0.57 1027 |   +0.30 1260 |   -1.64 1747 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Tanner Hayhurst           =  +0.86      162  |   -0.00 1651 |   +0.87  646 |   +9.08  837 |  Western Mich.
1012  Deron Rippey Jr.          =  +0.86       98  |   -0.46 2191 |   +1.32  318 |  +14.00  485 |  Duke
1013  Jameel Morris             =  +0.86      139  |   +0.25 1374 |   +0.61  875 |   -6.08 2132 |  Bethune-Cookman
1014  Triston Wilson            =  +0.86      231  |   +1.17  529 |   -0.31 2025 |   -5.83 2106 |  Presbyterian
1015  Panagiotis Pagonis        =  +0.86      191  |   +0.63  965 |   +0.23 1340 |   +1.55 1441 |  Drexel
1016  Jackson Hicke             =  +0.86      297  |   -0.15 1828 |   +1.01  521 |   +1.91 1401 |  Princeton
1017  Cobi Campbell             =  +0.86       88  |   +1.53  333 |   -0.67 2424 |   +6.35 1018 |  Liberty
1018  Caleb Foster              =  +0.86      172  |   +0.31 1305 |   +0.55  958 |   +9.23  820 |  Duke
1019  Dallas Gardner            =  +0.85      345  |   +0.72  882 |   +0.13 1483 |   +0.05 1586 |  Ga. Southern
1020  Jorke Aav                 =  +0.85      125  |   -0.25 1950 |   +1.10  451 |   +2.89 1303 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Malachi Johnson           =  +0.85      194  |   +0.27 1356 |   +0.58  907 |   -4.27 1972 |  Idaho St.
1022  Terrance Arceneaux        =  +0.84      136  |   +0.71  894 |   +0.14 1473 |  +16.74  348 |  George Washington
1023  Money Williams            =  +0.84      197  |   +1.03  618 |   -0.19 1859 |   +7.91  919 |  Boston College
1024  Damien Mayo Jr.           =  +0.84      241  |   +1.42  379 |   -0.58 2343 |   +4.51 1154 |  Southern Ill.
1025  John Carter               =  +0.84      138  |   -0.36 2082 |   +1.21  389 |  +11.22  679 |  Davidson
1026  Hamad Mousa               =  +0.84      201  |   +1.24  493 |   -0.40 2141 |   -5.13 2033 |  Cal Poly
1027  Christian Jones           =  +0.84      181  |   +0.31 1310 |   +0.53  973 |  +14.12  473 |  Murray St.
1028  Jeff Nwankwo              =  +0.84      225  |   +0.14 1506 |   +0.70  791 |   -0.53 1651 |  Youngstown St.
1029  Kam Williams              =  +0.84       96  |   -0.45 2181 |   +1.28  339 |   +2.09 1388 |  Kentucky
1030  Ladji Coulibaly           =  +0.83      105  |   +0.31 1306 |   +0.52  980 |  +13.78  501 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Shane Blakeney            =  +0.83      121  |   +0.46 1135 |   +0.37 1177 |  +13.81  499 |  South Carolina
1032  Abou Magassa              =  +0.83      127  |   +0.98  657 |   -0.15 1823 |   -0.76 1670 |  UNC Asheville
1033  Jonah Butler              =  +0.83       72  |   +0.17 1483 |   +0.66  827 |  +12.87  557 |  Stony Brook
1034  Buddy Hammer Jr.          =  +0.83      133  |   -0.02 1671 |   +0.85  655 |   +9.64  789 |  Akron
1035  LaDricus Pittman          =  +0.83      212  |   +0.80  822 |   +0.03 1608 |   +0.63 1527 |  Drexel
1036  Morris Ugusuk             =  +0.82      170  |   +1.24  494 |   -0.41 2157 |   +6.08 1044 |  Stony Brook
1037  Macon Emory               =  +0.82      146  |   +0.37 1234 |   +0.45 1060 |   +8.47  884 |  Tulsa
1038  Matt Able                 =  +0.82      214  |   +1.35  419 |   -0.53 2287 |   +6.65 1000 |  North Carolina
1039  RJ Jones                  =  +0.82      100  |   +0.53 1067 |   +0.29 1265 |   +2.94 1297 |  Washington St.
1040  Roor Akhuar               =  +0.82      155  |   -0.61 2332 |   +1.43  271 |   +7.71  931 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  BJ Ranson                 =  +0.82      225  |   -0.08 1733 |   +0.90  615 |   +6.77  991 |  Saint Joseph's
1042  Oliver Kanden             =  +0.82      100  |   +1.74  250 |   -0.93 2667 |   +3.46 1245 |  Pepperdine
1043  Amadou Doumbia            =  +0.81      183  |   -0.28 1989 |   +1.10  455 |   +7.06  979 |  Arkansas St.
1044  Desmond Kent Jr.          =  +0.81      107  |   +0.63  954 |   +0.18 1414 |   -5.43 2070 |  A&M-Corpus Christi
1045  Bangot Dak                =  +0.81      136  |   +0.20 1440 |   +0.61  871 |  +19.47  234 |  Vanderbilt
1046  Timoty van der Knaap      =  +0.81      133  |   -1.09 2776 |   +1.90  124 |   +1.67 1430 |  Bradley
1047  Akai Fleming              =  +0.81       96  |   +0.64  951 |   +0.17 1430 |  +15.35  414 |  Cincinnati
1048  Terrence Brown            =  +0.81      226  |   +0.31 1307 |   +0.50 1009 |   +6.51 1011 |  North Carolina
1049  Hunter Carter             =  +0.81       67  |   +0.09 1548 |   +0.72  775 |   +2.39 1360 |  Nicholls
1050  Goc Malual                =  +0.81       65  |   -1.15 2818 |   +1.96  104 |  +11.07  686 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Christopher Kirkpatrick   =  +0.81      217  |   +0.82  805 |   -0.01 1665 |   +3.17 1276 |  Princeton
1052  Jordan Watford            =  +0.80      224  |   +1.91  189 |   -1.10 2808 |   -3.02 1875 |  Queens (NC)
1053  Sean Logan                =  +0.80      215  |   -0.84 2584 |   +1.64  203 |   +7.07  977 |  Saint Joseph's
1054  Jalen Wilson              =  +0.80      149  |   -0.36 2080 |   +1.16  413 |   -3.70 1932 |  UNI
1055  Chase Walker              =  +0.80      130  |   +2.05  142 |   -1.25 2900 |   +4.13 1185 |  Illinois St.
1056  Emmanuel Innocenti        =  +0.80      100  |   +0.62  972 |   +0.18 1415 |  +10.27  745 |  Arizona St.
1057  Tianhao (Howie) Wu        =  +0.80       87  |   +1.13  556 |   -0.33 2044 |  -11.66 2585 |  Mississippi Val.
1058  Karim Rtail               =  +0.80      136  |   +1.80  222 |   -1.01 2745 |   +2.97 1295 |  Campbell
1059  Boogie Fland              =  +0.80      121  |   +0.46 1140 |   +0.34 1211 |   +3.92 1210 |  Florida
1060  Marqui Worthy             =  +0.80      188  |   +1.12  565 |   -0.32 2031 |   +9.18  824 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jake Davis                =  +0.80      101  |   -0.80 2551 |   +1.60  209 |   -0.04 1599 |  Cal Poly
1062  Gavin Ripp                =  +0.79      231  |   +0.55 1047 |   +0.25 1316 |   +5.32 1090 |  Pacific
1063  Zander Carter             =  +0.79      253  |   +0.79  830 |   +0.01 1631 |   +2.49 1349 |  Liberty
1064  Peteris Pinnis            =  +0.79       92  |   +0.08 1552 |   +0.71  782 |  +17.82  300 |  Oregon St.
1065  Jevon Hill                =  +0.79      169  |   +1.25  488 |   -0.45 2206 |   +9.46  799 |  San Diego
1066  Jacob Dar                 =  +0.79      256  |   +0.37 1231 |   +0.42 1108 |   +1.26 1472 |  Rice
1067  Andrija Vukovic           =  +0.79       74  |   +1.20  514 |   -0.41 2156 |  +19.29  238 |  George Washington
1068  Gabriel Landeira          =  +0.79      115  |   +0.58 1009 |   +0.20 1375 |  +12.53  582 |  Georgetown
1069  Brett Freeman             =  +0.78      103  |   -0.01 1657 |   +0.79  708 |   +4.26 1175 |  Tarleton St.
1070  Jerrin Samuel             =  +0.78       93  |   +0.01 1624 |   +0.77  734 |   +9.89  769 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Neiko Mundey              =  +0.78       66  |   +0.68  920 |   +0.10 1522 |  +17.64  308 |  Texas A&M
1072  Jayden Dawson             =  +0.78      183  |   +0.03 1610 |   +0.75  749 |   +3.93 1208 |  Loyola Chicago
1073  Noah Meeusen              =  +0.78      185  |   +0.92  720 |   -0.14 1808 |  +10.95  698 |  DePaul
1074  Jayden Thomas             =  +0.77       87  |   +0.71  888 |   +0.06 1565 |   +2.21 1371 |  North Dakota
1075  Lazar Djokovic            =  +0.77      222  |   +0.01 1629 |   +0.76  737 |   +7.70  932 |  VCU
1076  Chance Westry             =  +0.76      152  |   +0.29 1333 |   +0.47 1041 |  +12.35  594 |  Xavier
1077  Luke Moore                =  +0.76      193  |   -0.06 1705 |   +0.82  683 |   -5.01 2025 |  Central Ark.
1078  Chris Riddle              =  +0.76       91  |   +0.89  746 |   -0.13 1792 |   +1.19 1481 |  Toledo
1079  Izaiah Pasha              =  +0.76      160  |   +0.26 1367 |   +0.50 1003 |   +8.74  866 |  Duquesne
1080  Boubacar Djigo            =  +0.76       91  |   +0.19 1445 |   +0.57  928 |   +9.68  781 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Carter Bjerke             =  +0.76      252  |   +0.94  698 |   -0.18 1857 |   +4.03 1195 |  St. Thomas (MN)
1082  Erik Makke                =  +0.76      161  |   +1.40  392 |   -0.65 2407 |   +3.37 1252 |  SFA
1083  Cade Phillips             =  +0.76       89  |   -0.40 2128 |   +1.16  416 |  +22.84  140 |  Texas A&M
1084  Kyran Tilley              =  +0.76      223  |   -0.14 1810 |   +0.90  616 |   +2.50 1347 |  Louisiana Tech
1085  Abdramane Siby            =  +0.75      113  |   +0.56 1035 |   +0.19 1385 |  +11.37  669 |  Syracuse
1086  Peyton Marshall           =  +0.75       90  |   +0.68  922 |   +0.07 1549 |  +10.57  724 |  Charlotte
1087  Josiah Sanders            =  +0.75      223  |   -0.15 1826 |   +0.90  612 |   +4.72 1135 |  Colorado
1088  Bryce Heard               =  +0.75      194  |   -0.00 1649 |   +0.75  746 |   +9.70  778 |  Wichita St.
1089  Gediminas Alisas          =  +0.75      146  |   +1.29  456 |   -0.55 2304 |   +3.93 1209 |  SFA
1090  Elton James               =  +0.75      126  |   +1.04  610 |   -0.29 1989 |   +2.11 1384 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Dante Censori-Hercules    =  +0.75      135  |   -0.13 1798 |   +0.88  632 |   +0.35 1566 |  Portland
1092  Jack Janicki              =  +0.74      104  |   +0.46 1145 |   +0.29 1268 |  +13.53  512 |  Wisconsin
1093  Rashaud Marshall          =  +0.74      139  |   +0.03 1616 |   +0.72  774 |   -1.74 1759 |  Austin Peay
1094  Justin Román              =  +0.74      166  |   +0.18 1462 |   +0.56  931 |   +4.98 1115 |  FIU
1095  Kaleb Popotte             =  +0.74       83  |   -0.52 2249 |   +1.26  353 |   -5.55 2083 |  Chicago St.
1096  Nehemiah Pollard          =  +0.74       85  |   +0.45 1148 |   +0.29 1272 |   +3.76 1220 |  Portland St.
1097  Isaiah Mbeng              =  +0.74      178  |   +0.61  988 |   +0.13 1476 |   -0.32 1623 |  Elon
1098  Ruben Dominguez           =  +0.74      144  |   -1.46 2986 |   +2.19   56 |  +15.04  423 |  Xavier
1099  Elijah Moore              =  +0.74      133  |   +0.72  885 |   +0.02 1620 |   -0.06 1602 |  McNeese
1100  Kyle Evans                =  +0.73      143  |   -0.19 1880 |   +0.92  594 |  +13.29  532 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Moussa Konare             =  +0.73      118  |   -0.29 1996 |   +1.02  509 |   +2.73 1316 |  Western Ky.
1102  Kalu Anya                 =  +0.73      115  |   +0.46 1139 |   +0.27 1293 |  +14.19  466 |  Virginia
1103  Parker Robinson           =  +0.73      100  |   +0.33 1274 |   +0.40 1131 |  +18.80  255 |  Oklahoma St.
1104  Iyran Francis Jr.         =  +0.72      155  |   +0.70  902 |   +0.02 1619 |   +3.80 1217 |  Louisiana Tech
1105  Will Shaver               =  +0.72      154  |   +0.19 1447 |   +0.53  976 |   +2.65 1330 |  Samford
1106  LJ Hackman                =  +0.72      171  |   +1.02  633 |   -0.30 1997 |   +1.40 1458 |  Western Ky.
1107  Ethan Croley              =  +0.72      229  |   +1.49  358 |   -0.77 2518 |   -0.60 1659 |  Jacksonville St.
1108  Cameron Lomax             =  +0.72       81  |   +1.30  450 |   -0.59 2348 |  +14.42  455 |  SMU
1109  Adam Harakow              =  +0.72      144  |   -0.07 1719 |   +0.78  717 |   +9.69  780 |  Western Mich.
1110  Lenny Anigbata            =  +0.71      229  |   +0.68  919 |   +0.03 1604 |   +3.11 1281 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Tahlan Pettway            =  +0.71      264  |   +2.12  125 |   -1.41 2984 |   +6.54 1008 |  UNCW
1112  Spencer Ahrens            =  +0.71      262  |   +1.98  163 |   -1.27 2909 |   +9.36  808 |  Boise St.
1113  Vice Zanki                =  +0.71       91  |   +0.52 1072 |   +0.19 1399 |   +2.13 1381 |  La Salle
1114  CJ Jones                  =  +0.71      232  |   -0.16 1842 |   +0.87  637 |   +4.52 1153 |  Pacific
1115  Kevin Paul Jr.            =  +0.71      113  |   +0.54 1052 |   +0.16 1438 |   +6.34 1019 |  Alabama A&M
1116  Sam Walters               =  +0.71      164  |   +0.69  915 |   +0.02 1614 |   -1.33 1718 |  Troy
1117  Isaiah Williams           =  +0.71      124  |   +0.01 1626 |   +0.69  800 |   +9.63  790 |  Wright St.
1118  Bradley Floyd             =  +0.70      105  |   -0.93 2651 |   +1.63  206 |   -2.50 1834 |  Austin Peay
1119  Khaman Maker              =  +0.70      144  |   -0.19 1874 |   +0.89  621 |   +7.21  968 |  Marshall
1120  Alexander Leeth           =  +0.70      117  |   -0.26 1955 |   +0.96  562 |   +1.40 1459 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Myles Blackley            =  +0.70      189  |   -0.82 2560 |   +1.52  241 |   +2.14 1378 |  New Hampshire
1122  Chase Martin              =  +0.70      133  |   -0.14 1806 |   +0.84  669 |   +1.88 1407 |  Oral Roberts
1123  Ian Inman                 =  +0.70      182  |   +0.60  992 |   +0.10 1516 |   +5.57 1074 |  Colorado
1124  Kylan Howze               =  +0.70      168  |   +0.00 1647 |   +0.70  796 |   +7.70  933 |  Old Dominion
1125  Jordan Pyke               =  +0.70      244  |   +1.00  638 |   -0.30 2004 |   +8.54  878 |  Arkansas St.
1126  Ali Assran                =  +0.70       89  |   -0.24 1940 |   +0.94  581 |   -1.68 1752 |  Cal Poly
1127  Conrad Martinez           =  +0.69      124  |   +0.27 1354 |   +0.42 1098 |  +11.69  648 |  High Point
1128  Chandler Jackson          =  +0.69      192  |   +0.97  667 |   -0.29 1986 |   -9.63 2437 |  Milwaukee
1129  Bruno Alocen              =  +0.69      122  |   -0.01 1655 |   +0.69  801 |   +4.15 1182 |  Valparaiso
1130  Riley Jacobs              =  +0.68      231  |   +0.71  889 |   -0.03 1685 |   -7.08 2215 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Chandler Watts            =  +0.68      119  |   +0.38 1226 |   +0.30 1254 |   -0.34 1627 |  Southern Miss.
1132  Brayden Boe               =  +0.68       87  |   +0.50 1100 |   +0.18 1408 |  +20.83  188 |  Utah St.
1133  Dean Shepherd             =  +0.68      102  |   +0.15 1498 |   +0.53  971 |   +3.13 1280 |  Delaware St.
1134  Vincent Neugebauer        =  +0.68      171  |   -0.27 1973 |   +0.95  576 |   +1.40 1460 |  Belmont
1135  Victor Okojie             =  +0.68      284  |   +0.64  950 |   +0.03 1601 |   +2.10 1386 |  UMass Lowell
1136  Jalyn Collingwood         =  +0.67       90  |   +0.30 1316 |   +0.37 1172 |   +8.99  847 |  Mississippi St.
1137  Lance Waddles             =  +0.67      262  |   +1.28  465 |   -0.61 2372 |   -1.43 1725 |  Campbell
1138  Harris Reynolds           =  +0.67       66  |   +0.04 1603 |   +0.63  860 |   +7.93  917 |  Clemson
1139  Aidan Cammann             =  +0.66      147  |   +0.56 1033 |   +0.10 1515 |   +9.41  804 |  Stanford
1140  Ethan Lin                 =  +0.66      181  |   +1.24  491 |   -0.58 2339 |   +3.29 1264 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Dontrez Williams          =  +0.66      206  |   +0.45 1156 |   +0.22 1358 |   +5.02 1109 |  UNLV
1142  Antoine Hurns             =  +0.66       78  |   -0.55 2275 |   +1.20  392 |  +11.24  677 |  N.C. A&T
1143  Josh Ahayere              =  +0.66      183  |   +0.87  762 |   -0.21 1894 |   +0.85 1514 |  Colgate
1144  Jaen Chatman              =  +0.66       70  |   +1.00  642 |   -0.34 2066 |  +17.13  329 |  Rhode Island
1145  AJ Levine                 =  +0.66       78  |   -0.15 1832 |   +0.81  699 |   +4.09 1188 |  Penn
1146  Omaha Biliew              =  +0.65       65  |   +0.78  835 |   -0.12 1791 |  +17.97  292 |  Grand Canyon
1147  Max Pikaar                =  +0.65      245  |   +0.93  708 |   -0.28 1974 |   +3.81 1214 |  Southern Ill.
1148  Nolan Groves              =  +0.65      140  |   -1.50 3008 |   +2.15   64 |  +12.16  607 |  Minnesota
1149  Abdullah Ahmed            =  +0.65      133  |   -1.16 2821 |   +1.81  148 |   +4.92 1121 |  Massachusetts
1150  Jaylen Benard             =  +0.65      254  |   +0.43 1171 |   +0.22 1359 |   +0.46 1549 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Tyrell Ward               =  +0.64       80  |   +0.24 1383 |   +0.40 1123 |  +12.45  584 |  VCU
1152  Gasper Kocevar            =  +0.64       80  |   +0.10 1534 |   +0.54  963 |   +7.52  944 |  Howard
1153  Christian King            =  +0.64      146  |   +0.81  807 |   -0.17 1843 |   +2.03 1393 |  Montana St.
1154  Angelo Ciaravino          =  +0.64      258  |   +0.15 1493 |   +0.49 1014 |   +3.25 1267 |  Northwestern
1155  Erwann Bussing            =  +0.64      111  |   +0.06 1581 |   +0.59  903 |   +0.69 1522 |  UAlbany
1156  Amarri Monroe             =  +0.64      165  |   +0.96  676 |   -0.32 2033 |   +7.55  942 |  Syracuse
1157  Antione West              =  +0.64      225  |   +0.69  914 |   -0.05 1708 |   +6.77  992 |  Purdue
1158  Johnny Kinziger           =  +0.64      248  |   +1.09  582 |   -0.45 2208 |   +0.99 1498 |  Illinois St.
1159  Grant Neal                =  +0.64      148  |   +0.21 1424 |   +0.43 1090 |   -5.37 2062 |  Bellarmine
1160  Michael Belle             =  +0.63      126  |   +0.66  934 |   -0.03 1684 |   +7.57  941 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Aden Holloway             =  +0.63      209  |   +0.55 1045 |   +0.08 1539 |   +3.59 1234 |  Alabama
1162  Chike Ndefo               =  +0.63      113  |   -1.91 3138 |   +2.54   30 |   +8.41  887 |  Towson
1163  Isaiah Barganier          =  +0.63       78  |   -0.03 1681 |   +0.67  824 |   -7.14 2222 |  Alabama St.
1164  Kiyan Anthony             =  +0.63      178  |   +0.22 1405 |   +0.41 1118 |   +6.71  995 |  Syracuse
1165  Jaden Toombs              =  +0.63      226  |   +1.07  594 |   -0.44 2193 |  +11.06  688 |  SMU
1166  Sheridan Sharp            =  +0.63      227  |   -0.47 2200 |   +1.09  457 |   -5.81 2105 |  Nicholls
1167  AJ Clark                  =  +0.62       79  |   +0.23 1397 |   +0.39 1135 |   +3.60 1232 |  VMI
1168  Conrad Luczynski          =  +0.62      131  |   +0.36 1240 |   +0.26 1301 |   -2.27 1813 |  Central Mich.
1169  Will McClendon            =  +0.62      164  |   +0.59 1001 |   +0.03 1600 |   +2.87 1307 |  Pepperdine
1170  Lazerek Houston           =  +0.62      244  |   +1.32  435 |   -0.70 2459 |   -1.02 1694 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Sean Pouedet              =  +0.62       66  |   +0.01 1628 |   +0.61  878 |   +8.08  907 |  CSU Bakersfield
1172  Jayden Pretty             =  +0.62      111  |   +0.12 1525 |   +0.50 1004 |   +0.77 1518 |  South Carolina St.
1173  ROBBIE.AVILA              =  +0.62       70  |   +1.00  641 |   -0.38 2116 |   +2.90 1302 |  TCU
1174  Jemai Lake                =  +0.62      120  |   +0.71  893 |   -0.09 1757 |  +17.05  335 |  Oregon St.
1175  Jamarion Davis-Fleming    =  +0.61      103  |   -0.81 2559 |   +1.43  274 |   +5.79 1058 |  Alabama
1176  Olivier Rioux             =  +0.61      125  |   +0.23 1401 |   +0.38 1151 |   +1.45 1454 |  UC Irvine
1177  Evan Stinson              =  +0.61      164  |   -0.59 2312 |   +1.20  397 |   +4.40 1161 |  Stanford
1178  Elias Obenyah             =  +0.61      113  |   +0.12 1514 |   +0.49 1022 |   +4.61 1142 |  Stanford
1179  Tama Isaac                =  +0.61      192  |   -0.24 1937 |   +0.85  656 |   +0.41 1555 |  UC Irvine
1180  Sader Servilus            =  +0.61       64  |   +0.32 1297 |   +0.30 1262 |   +6.74  993 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Ryan Blount               =  +0.61      167  |   +0.34 1267 |   +0.27 1288 |   +1.90 1402 |  Tulane
1182  Aidan Rice                =  +0.61      151  |   +0.32 1286 |   +0.28 1277 |   +0.52 1539 |  UC Riverside
1183  Cayden Vasko              =  +0.60       68  |   +0.33 1278 |   +0.27 1286 |  +12.64  573 |  UCF
1184  Aaron Goldstein           =  +0.60      124  |   +0.99  646 |   -0.39 2134 |   +2.47 1352 |  South Alabama
1185  Julien Gomez              =  +0.60      113  |   +0.31 1302 |   +0.29 1271 |   +9.21  822 |  Western Mich.
1186  Elijah Mahi               =  +0.60      221  |   +1.05  607 |   -0.45 2201 |   +7.49  945 |  Santa Clara
1187  Bryce Ruglass Dortch      =  +0.60      105  |   -0.02 1670 |   +0.62  863 |  +11.22  678 |  Notre Dame
1188  Cade Kelderman            =  +0.60      296  |   +0.46 1136 |   +0.13 1474 |   +0.47 1547 |  South Dakota
1189  Preston Fowler            =  +0.60      239  |   +1.09  581 |   -0.50 2249 |   +5.76 1061 |  James Madison
1190  Felipe Quinones           =  +0.60      254  |   +1.63  292 |   -1.03 2760 |   +4.57 1147 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Dominykas Pleta           =  +0.59      152  |   -0.22 1916 |   +0.82  691 |  +11.60  658 |  Iowa St.
1192  Jay Tyler                 =  +0.59      172  |   +0.26 1360 |   +0.33 1224 |   +1.87 1411 |  Louisiana Tech
1193  Maxim Logue               =  +0.59       87  |   -0.27 1978 |   +0.86  650 |   +5.02 1110 |  Memphis
1194  Jaylen Washington         =  +0.59      174  |   +0.02 1617 |   +0.56  929 |   +8.69  870 |  Western Mich.
1195  Alon Michaeli             =  +0.59      127  |   -0.18 1870 |   +0.77  735 |   +7.46  949 |  Saint Louis
1196  Isaiah Howard             =  +0.59      243  |   +0.16 1487 |   +0.43 1092 |   -2.32 1819 |  Grambling
1197  Diego Garavaglia          =  +0.59       80  |   +0.72  881 |   -0.14 1806 |  +14.04  479 |  Rutgers
1198  Je'Shawn Stevenson        =  +0.58      235  |   +0.86  771 |   -0.28 1969 |   +0.90 1509 |  North Texas
1199  Paulius Narvilas          =  +0.58      221  |   +0.62  973 |   -0.04 1699 |   +2.58 1337 |  VMI
1200  Dylan Benner              =  +0.58      146  |   -0.37 2088 |   +0.95  571 |   -0.27 1620 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Jabri Fitzpatrick         =  +0.58      176  |   +0.80  816 |   -0.22 1906 |   +4.14 1184 |  Eastern Mich.
1202  Bailey Nunn               =  +0.58      138  |   +0.32 1287 |   +0.26 1304 |   +5.78 1059 |  Cal St. Fullerton
1203  Jeremy Foumena            =  +0.58      119  |   +0.56 1037 |   +0.02 1613 |   +6.53 1010 |  UNLV
1204  Siebe Ledegen             =  +0.58      194  |   +1.30  451 |   -0.72 2480 |   +4.35 1167 |  Ohio
1205  Armon Almuttar            =  +0.58       76  |   +0.05 1591 |   +0.53  972 |   -2.62 1846 |  Northwestern St.
1206  Thomas Bassong            =  +0.58      185  |   +0.18 1461 |   +0.40 1128 |   +6.99  981 |  Mississippi St.
1207  Kachi Nzeh                =  +0.58      190  |   +0.12 1517 |   +0.45 1059 |   +0.63 1526 |  Delaware
1208  Dallas Thomas             =  +0.58      185  |   +0.44 1159 |   +0.13 1479 |   +2.65 1328 |  Clemson
1209  DaKari Spear              =  +0.57      104  |   -1.48 3000 |   +2.05   80 |  +18.68  259 |  Texas Tech
1210  Ethan Taylor              =  +0.57       95  |   -0.05 1697 |   +0.62  867 |  +12.97  547 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Reese Miller              =  +0.57      212  |   -0.35 2067 |   +0.93  592 |   +7.37  957 |  UTEP
1212  Frederik Erichsen         =  +0.57      221  |   -0.57 2302 |   +1.14  425 |   -0.90 1685 |  Radford
1213  Landon Vanderwarker       =  +0.57       92  |   -0.29 2001 |   +0.86  652 |   +1.67 1429 |  Kent St.
1214  Eric Acker                =  +0.57      274  |   +0.23 1399 |   +0.34 1202 |   -5.39 2065 |  Northern Ky.
1215  Shey Eberwein             =  +0.57      133  |   +0.66  940 |   -0.09 1749 |   +1.93 1400 |  UTSA
1216  Jed Miller                =  +0.57      183  |   +0.76  850 |   -0.20 1875 |   +1.07 1491 |  Montana St.
1217  Sam Orme                  =  +0.56      132  |   -0.03 1678 |   +0.59  894 |  +13.66  505 |  Nebraska
1218  Kam Craft                 =  +0.56      264  |   +1.16  536 |   -0.60 2359 |   +8.77  863 |  Georgia Tech
1219  Jacob Patrick             =  +0.56       72  |   +0.90  736 |   -0.34 2073 |  +11.79  642 |  SMU
1220  Yoav Berman               =  +0.56      209  |   +0.63  963 |   -0.07 1731 |   +5.65 1072 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Cam'Ron Fletcher          =  +0.56      164  |   -0.42 2150 |   +0.98  543 |  +12.91  553 |  High Point
1222  Massamba Diop             =  +0.55      155  |   +0.63  957 |   -0.08 1738 |   +9.24  819 |  Gonzaga
1223  Jasai Miles               =  +0.55      226  |   +0.33 1283 |   +0.23 1343 |   +5.09 1102 |  LMU (CA)
1224  Kaden Johnson             =  +0.55      142  |   -0.09 1748 |   +0.65  840 |   +3.37 1253 |  Eastern Mich.
1225  Sean Cusano               =  +0.55      113  |   +1.13  554 |   -0.58 2337 |   +4.59 1144 |  Chattanooga
1226  Myles Rigsby              =  +0.55      203  |   -0.83 2570 |   +1.38  292 |   +5.52 1078 |  Tulsa
1227  Foday Sheriff             =  +0.55      168  |   +1.64  281 |   -1.09 2801 |   -7.86 2290 |  Chicago St.
1228  JaQualon "JQ" Roberts     =  +0.55      107  |   -0.38 2103 |   +0.93  588 |  +10.76  711 |  Davidson
1229  Mookie Cook               =  +0.55      138  |   +0.48 1118 |   +0.06 1556 |   +5.70 1066 |  San Jose St.
1230  Cooper Noard              =  +0.55      218  |   +1.27  469 |   -0.72 2485 |   +1.03 1494 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jahki Gupton              =  +0.55       84  |   +2.05  146 |   -1.50 3033 |   -8.01 2303 |  Norfolk St.
1232  Jah Hatchett              =  +0.55      171  |   +0.40 1201 |   +0.14 1467 |   +4.95 1117 |  Fairfield
1233  Al Amadou                 =  +0.54       91  |   +1.26  478 |   -0.71 2474 |   -8.42 2339 |  Milwaukee
1234  Cameron Jackson           =  +0.54      132  |   +1.51  344 |   -0.97 2703 |   +1.47 1451 |  Radford
1235  Jackson Rasmussen         =  +0.54       76  |   +0.23 1403 |   +0.31 1249 |  +18.42  269 |  Oregon St.
1236  Linus Holmstrom           =  +0.53      184  |   +0.61  985 |   -0.08 1736 |   -1.91 1774 |  Youngstown St.
1237  Dylan James               =  +0.53      188  |   -0.69 2421 |   +1.22  373 |  +16.84  346 |  George Washington
1238  TJ Power                  =  +0.53      296  |   +0.13 1510 |   +0.40 1125 |   +0.93 1504 |  Penn
1239  Michael Parrotta          =  +0.53       90  |   -0.12 1784 |   +0.65  837 |   +1.78 1418 |  Quinnipiac
1240  Rylie Marshall            =  +0.53       83  |   -0.10 1760 |   +0.63  854 |   -1.94 1776 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Hudson Mayes              =  +0.53      179  |   +1.41  387 |   -0.88 2617 |   +9.31  812 |  New Mexico
1242  Aaron Ekwere              =  +0.53      217  |   +0.36 1250 |   +0.17 1434 |   -0.45 1643 |  The Citadel
1243  Riley Kugel               =  +0.52      206  |   +1.17  533 |   -0.64 2403 |   +6.13 1041 |  UCF
1244  Eric Michaels             =  +0.52      181  |   -0.04 1683 |   +0.56  935 |   +1.55 1442 |  American
1245  Harrison Beauchamp        =  +0.52      100  |   +1.07  592 |   -0.55 2307 |   -5.52 2080 |  Central Ark.
1246  Dillon Tingler            =  +0.52      139  |   +0.22 1413 |   +0.30 1257 |   +0.87 1512 |  Drexel
1247  Zoom Diallo               =  +0.52      200  |   +0.15 1499 |   +0.37 1171 |   +2.84 1308 |  Kentucky
1248  Terry McMorris            =  +0.51      147  |   +0.27 1348 |   +0.24 1330 |   +8.35  890 |  San Diego
1249  Ethan Sabec               =  +0.51       81  |   -0.13 1788 |   +0.64  846 |   +4.93 1120 |  Princeton
1250  Maruan Cicic              =  +0.51       94  |   +1.21  511 |   -0.70 2454 |   -3.12 1885 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Brendan Coyle             =  +0.51      249  |   +0.80  818 |   -0.29 1996 |   +1.30 1469 |  Siena
1252  Jackson Sheffield         =  +0.51       64  |   -0.44 2176 |   +0.95  572 |  +21.92  159 |  Vanderbilt
1253  Elmarko Jackson           =  +0.50      280  |   +1.42  377 |   -0.92 2660 |   +8.61  874 |  Georgetown
1254  Ethan Kizer               =  +0.50       94  |   +0.23 1396 |   +0.27 1290 |   +4.24 1177 |  South Dakota
1255  Joson Sanon               =  +0.50      148  |   +0.75  859 |   -0.25 1937 |  +11.77  643 |  West Virginia
1256  Malachi Moreno            =  +0.50      196  |   +1.85  204 |   -1.35 2956 |   +2.01 1396 |  Kentucky
1257  Rory Hawke                =  +0.50       92  |   +1.06  601 |   -0.56 2323 |  +13.39  525 |  Saint Mary's (CA)
1258  Cam Thrower               =  +0.50      130  |   +0.38 1215 |   +0.11 1503 |   -1.00 1693 |  Elon
1259  Benicio Leons             =  +0.50      121  |   +0.46 1138 |   +0.03 1599 |   -8.20 2321 |  Stonehill
1260  Nigel James Jr.           =  +0.50      220  |   -1.44 2979 |   +1.94  113 |   +9.84  772 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Hudson Franz              =  +0.49      255  |   +0.14 1502 |   +0.35 1194 |   -1.57 1739 |  Maine
1262  Tyler Behrend             =  +0.49      134  |   +0.35 1258 |   +0.15 1460 |  +10.66  715 |  Grand Canyon
1263  Mikehi Williams           =  +0.49      136  |   +0.46 1134 |   +0.03 1610 |   +3.99 1197 |  Cornell
1264  Tristan Burth             =  +0.49      154  |   -0.34 2052 |   +0.83  677 |   -1.61 1744 |  New Haven
1265  Julian Adigun             =  +0.49       75  |   +0.01 1640 |   +0.48 1030 |   -1.65 1748 |  Harvard
1266  Blake Forrest             =  +0.48      153  |   +0.08 1556 |   +0.40 1122 |   -0.15 1611 |  Colgate
1267  Sasa Ciani                =  +0.48       92  |   +0.38 1224 |   +0.10 1513 |   -2.94 1865 |  Sacramento St.
1268  Billy White III           =  +0.48      179  |   +1.37  410 |   -0.89 2625 |   +7.60  939 |  SMU
1269  Marqus Marion             =  +0.48      160  |   -0.20 1887 |   +0.68  819 |   -0.02 1598 |  ETSU
1270  Robert Vaihola            =  +0.48      216  |   +0.41 1190 |   +0.06 1558 |   +7.21  967 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Blake Buchanan            =  +0.47      151  |   -1.04 2742 |   +1.51  243 |  +12.11  611 |  Iowa St.
1272  Mohamed Sankhe            =  +0.47       87  |   -0.57 2294 |   +1.04  494 |   -0.95 1688 |  Washington St.
1273  Jayden Williams           =  +0.47       65  |   -0.22 1910 |   +0.69  805 |  -10.46 2497 |  Jackson St.
1274  Devon Pryor               =  +0.47      166  |   +0.12 1516 |   +0.35 1196 |   -1.44 1726 |  UTRGV
1275  Wyatt DeGraaf             =  +0.47       90  |   +0.00 1645 |   +0.47 1044 |   +2.67 1323 |  Brown
1276  Isaiah Chappell           =  +0.47      246  |   +0.22 1404 |   +0.24 1323 |   +3.60 1233 |  UC Davis
1277  Elijah Duval              =  +0.47      158  |   +0.50 1103 |   -0.03 1689 |   +3.95 1204 |  UAB
1278  Jason Fontenet II         =  +0.46      207  |   +0.24 1384 |   +0.22 1348 |  +12.93  550 |  Rhode Island
1279  Jeremy Elyzee             =  +0.46      236  |   +1.63  288 |   -1.17 2854 |   +3.29 1262 |  UAB
1280  Tolu Samuels              =  +0.46       64  |   +0.19 1442 |   +0.27 1295 |   +9.28  814 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Mason Ritter              =  +0.46      207  |   +0.69  918 |   -0.22 1909 |   +6.23 1028 |  Columbia
1282  Curtis Williams Jr.       =  +0.45      201  |   -0.17 1853 |   +0.62  862 |  +10.19  749 |  High Point
1283  Connor Dubsky             =  +0.45      198  |   +1.44  372 |   -0.99 2728 |   -3.09 1883 |  UNC Asheville
1284  Tristan Gross             =  +0.45      226  |   -0.50 2234 |   +0.95  569 |   -1.42 1723 |  Radford
1285  Darius Adams              =  +0.45      173  |   -0.02 1669 |   +0.48 1036 |  +12.39  589 |  NC State
1286  Jalin Holland             =  +0.45      185  |   -0.32 2022 |   +0.77  730 |   +4.33 1169 |  Colorado
1287  Chuck Love III            =  +0.45      148  |   -0.31 2014 |   +0.76  739 |   -4.06 1957 |  Austin Peay
1288  Kaseem Watson             =  +0.45      254  |   -0.47 2205 |   +0.92  596 |   +3.30 1261 |  East Carolina
1289  Eren Banks                =  +0.44      178  |   +0.35 1256 |   +0.09 1525 |   +0.00 1595 |  App State
1290  Akir Souare               =  +0.44      114  |   -0.10 1756 |   +0.54  964 |  +13.44  521 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Bryson Lucas              =  +0.44      215  |   +1.94  177 |   -1.49 3031 |   -2.25 1812 |  FGCU
1292  Jean Lafleur              =  +0.44       91  |   -0.06 1710 |   +0.50 1002 |  -13.24 2669 |  ULM
1293  Jabez Jenkins             =  +0.44      151  |   -0.13 1801 |   +0.57  915 |   +1.34 1464 |  Belmont
1294  Derrion Reid              =  +0.44      223  |   +0.12 1518 |   +0.32 1239 |   +7.07  978 |  Oklahoma
1295  Louie Semona              =  +0.44       85  |   +0.92  723 |   -0.48 2234 |   +3.25 1266 |  Illinois St.
1296  Christian Reeves          =  +0.44       87  |   +1.13  550 |   -0.69 2447 |  +13.54  510 |  Kansas
1297  Luke Jack                 =  +0.43      125  |   -0.63 2369 |   +1.07  474 |   -5.73 2099 |  Lipscomb
1298  Boden Kapke               =  +0.43      146  |   +0.60  989 |   -0.17 1846 |  +13.04  542 |  Nebraska
1299  James Graham              =  +0.43      207  |   -0.19 1878 |   +0.62  869 |   +2.50 1348 |  Alabama A&M
1300  Thomas Allard             =  +0.43      241  |   +0.92  722 |   -0.49 2245 |  +10.79  707 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Benny Gealer              =  +0.43      211  |   +0.27 1352 |   +0.15 1446 |   +5.07 1104 |  UIC
1302  Tamiel Green              =  +0.42      127  |   +0.49 1116 |   -0.06 1723 |   -6.07 2130 |  Northern Ariz.
1303  Precious Idiaru           =  +0.42      174  |   +0.56 1034 |   -0.14 1804 |   +0.57 1531 |  IU Indy
1304  Brandon Jennings          =  +0.42      193  |   +1.60  304 |   -1.18 2859 |   +5.46 1083 |  VCU
1305  Daniel Jacobsen           =  +0.41      234  |   +0.64  953 |   -0.22 1904 |   +6.61 1003 |  Purdue
1306  Terrell Wright            =  +0.41      119  |   +0.19 1446 |   +0.22 1353 |   -1.74 1757 |  UTRGV
1307  Jarne Elouna Eyenga       =  +0.41      118  |   +1.11  572 |   -0.70 2460 |   -0.19 1615 |  Rice
1308  Jackson Kiss              =  +0.41      158  |   -0.33 2028 |   +0.73  763 |   +3.83 1213 |  UNLV
1309  Tom Stoiber               =  +0.40       65  |   -0.86 2601 |   +1.26  350 |  +10.19  750 |  Davidson
1310  Howie Keene               =  +0.40      174  |   +0.12 1515 |   +0.28 1280 |   +0.13 1580 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jaylen Smith              =  +0.40      234  |   +0.52 1084 |   -0.12 1786 |   +1.49 1450 |  Kansas City
1312  Isaiah Henry              =  +0.40      236  |   +0.86  768 |   -0.46 2215 |   -5.63 2093 |  Queens (NC)
1313  Kameron Foman             =  +0.40      227  |   +0.65  946 |   -0.25 1939 |   -8.59 2357 |  Chicago St.
1314  Brandon Garrison          =  +0.39      173  |   +1.31  445 |   -0.92 2655 |   +6.36 1017 |  Alabama
1315  Eli Pippins               =  +0.39      174  |   +0.20 1436 |   +0.19 1387 |  -18.00 2897 |  Mississippi Val.
1316  Jordan Clayton            =  +0.39      223  |   +0.20 1433 |   +0.19 1393 |   +2.88 1304 |  Massachusetts
1317  Augustus Gerhart          =  +0.39      171  |   -0.07 1714 |   +0.46 1057 |   +2.83 1309 |  Penn
1318  Ayden Johnson             =  +0.39      198  |   +0.09 1547 |   +0.30 1261 |   -1.71 1754 |  Merrimack
1319  Sebastian Mack            =  +0.38      270  |   +0.57 1024 |   -0.19 1861 |   +2.69 1321 |  UNLV
1320  HARRY.BEAUCHAMP           =  +0.38       74  |   -0.05 1699 |   +0.43 1086 |   -3.72 1933 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Amaree Abram              =  +0.38      214  |   -0.65 2391 |   +1.03  504 |   -1.11 1698 |  Drexel
1322  Krisnan-Cole Ioane        =  +0.38       83  |   -0.20 1892 |   +0.58  905 |   -8.23 2323 |  UIW
1323  Yaroslav Nikonov          =  +0.38      277  |   +0.59 1005 |   -0.21 1892 |   -3.07 1880 |  Portland St.
1324  Dennis Parker, Jr.        =  +0.38      123  |   +0.94  703 |   -0.56 2322 |   +7.90  921 |  Kansas
1325  Lazar Milosevic           =  +0.37      147  |   +0.92  721 |   -0.55 2299 |   +0.00 1596 |  Longwood
1326  Adrian Shackleton         =  +0.37      160  |   +0.06 1577 |   +0.31 1245 |   +0.31 1569 |  Tarleton St.
1327  Federico Grani            =  +0.37       89  |   -0.02 1665 |   +0.39 1139 |  +12.36  592 |  New Mexico
1328  Jaden Daughtry            =  +0.37      152  |   +0.42 1186 |   -0.04 1703 |   +4.70 1136 |  Stony Brook
1329  Alonzo Clawson-Smith      =  +0.37      171  |   +0.56 1030 |   -0.19 1869 |   -6.64 2177 |  Southeast Mo. St.
1330  Cal Liston                =  +0.37      101  |   +0.24 1391 |   +0.13 1478 |   +2.53 1343 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Karl Poom                 =  +0.37      132  |   +1.01  636 |   -0.64 2396 |   -4.44 1984 |  North Dakota St.
1332  Marcus McDonald           =  +0.37      131  |   +0.22 1409 |   +0.15 1457 |   -9.23 2410 |  LSU New Orleans
1333  Isaiah Malone             =  +0.37      160  |   +0.77  847 |   -0.40 2145 |   +3.10 1282 |  UCF
1334  JRob Croy                 =  +0.37      150  |   +1.22  504 |   -0.86 2592 |  +14.21  463 |  Arizona St.
1335  Dwayne Pierce             =  +0.37      225  |   +0.51 1091 |   -0.15 1811 |   -4.64 1994 |  Grambling
1336  Jefferson McLamb          =  +0.37      186  |   -0.15 1830 |   +0.52  988 |   -1.54 1734 |  Charleston So.
1337  Tyus Parrish-Tillman      =  +0.36      210  |   -0.26 1962 |   +0.62  861 |   -0.77 1671 |  UC Riverside
1338  Joshua Skinner            =  +0.36      124  |   -1.08 2766 |   +1.44  267 |   -4.46 1986 |  LIU
1339  Keelan Steele             =  +0.36       76  |   +0.49 1115 |   -0.13 1797 |   +0.53 1537 |  Mercer
1340  Preston Turner            =  +0.36      131  |   -1.47 2990 |   +1.82  144 |   +1.71 1425 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Sheek Pearson             =  +0.36       92  |   +0.44 1162 |   -0.09 1750 |   +8.83  858 |  Saint Louis
1342  Jonas Boulefaa            =  +0.35      124  |   +0.37 1230 |   -0.02 1672 |  +12.03  620 |  Murray St.
1343  Jaden Johnson             =  +0.35      192  |   +1.86  201 |   -1.51 3034 |   -0.16 1612 |  La Salle
1344  TJ Nadeau                 =  +0.35      245  |   +0.31 1308 |   +0.04 1590 |   +0.51 1541 |  Tulane
1345  Jack Graham               =  +0.35      205  |   -0.04 1691 |   +0.39 1133 |   -0.77 1672 |  Marist
1346  Max Majerle               =  +0.35      143  |   +1.51  343 |   -1.16 2846 |   -9.83 2452 |  Northern Ariz.
1347  Kyrone Alexander          =  +0.35      284  |   -0.57 2299 |   +0.92  595 |   +1.29 1470 |  Boston U.
1348  Anton Strelnikov          =  +0.35      135  |   +0.20 1434 |   +0.15 1456 |   +1.77 1419 |  Dartmouth
1349  Camden Cerese             =  +0.35       73  |   -0.24 1938 |   +0.59  899 |   -0.56 1655 |  Southern Miss.
1350  Oskar Stumer              =  +0.35      172  |   -0.35 2060 |   +0.70  799 |   -5.58 2088 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Jordan Marsh              =  +0.35      127  |   +0.11 1529 |   +0.24 1335 |   +2.44 1354 |  Temple
1352  Trap Johnson              =  +0.35      244  |   -0.16 1843 |   +0.51  990 |   +1.43 1456 |  VMI
1353  Kany Musungay Tchanda     =  +0.35      125  |   +0.91  735 |   -0.56 2320 |   -3.06 1879 |  Longwood
1354  Kelvin Odih               =  +0.35      148  |   -0.37 2087 |   +0.71  779 |   +4.05 1192 |  Fordham
1355  Erich Harding             =  +0.35      150  |   -1.11 2785 |   +1.45  261 |   +2.73 1318 |  Marshall
1356  Noah Feddersen            =  +0.35      218  |   -0.65 2390 |   +1.00  531 |   +3.31 1260 |  Colorado
1357  Maki Johnson              =  +0.34      141  |   +1.02  624 |   -0.68 2437 |   +2.55 1342 |  ETSU
1358  Tyler Mason               =  +0.34      142  |   -0.27 1979 |   +0.62  870 |   -6.50 2161 |  N.C. Central
1359  Nino Carter-Smith         =  +0.34       77  |   +0.62  977 |   -0.27 1965 |   +0.60 1530 |  NIU
1360  Isaiah Sutherland         =  +0.34      141  |   +0.38 1223 |   -0.04 1693 |   -4.66 1996 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  DJ Sandi                  =  +0.34       83  |   -0.80 2545 |   +1.14  429 |   +1.39 1461 |  American
1362  Petar Majstorovic         =  +0.34      202  |   +0.72  886 |   -0.38 2111 |   +0.88 1511 |  Pepperdine
1363  Justus McNair             =  +0.34      186  |   +0.26 1364 |   +0.08 1536 |   +2.23 1370 |  Valparaiso
1364  Jermaine Washington       =  +0.34      193  |   +0.28 1346 |   +0.06 1561 |   -2.94 1864 |  New Mexico St.
1365  Nyk Lewis                 =  +0.34      229  |   +0.74  866 |   -0.41 2151 |   +6.87  985 |  VCU
1366  Dean Hogans               =  +0.33      103  |   +0.29 1338 |   +0.04 1582 |   +1.16 1483 |  American
1367  Dominic Pangonis          =  +0.33      111  |   +0.55 1049 |   -0.22 1901 |  +11.54  661 |  Wright St.
1368  Caden Pierce              =  +0.33      187  |   -0.15 1824 |   +0.47 1039 |   +5.31 1091 |  Purdue
1369  Madden Collins            =  +0.33      270  |   +1.40  390 |   -1.08 2794 |   +0.44 1551 |  American
1370  Tanner Davis              =  +0.33       65  |   +0.53 1069 |   -0.20 1883 |   +3.63 1230 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Isaac Davis               =  +0.33      188  |   +0.70  907 |   -0.37 2103 |   +0.66 1524 |  Utah Valley
1372  B.J. Edwards              =  +0.32      221  |   +0.61  987 |   -0.28 1984 |   +5.40 1086 |  Oklahoma
1373  Carl Thompson III         =  +0.32      120  |   +0.47 1129 |   -0.15 1821 |   +1.52 1446 |  Purdue Fort Wayne
1374  Turk Brown                =  +0.32      161  |   +1.32  432 |   -1.00 2741 |   -2.71 1855 |  FGCU
1375  Malik Shackleford         =  +0.32       83  |   +0.78  836 |   -0.46 2212 |  -12.89 2652 |  Coppin St.
1376  Vincent Delano            =  +0.32      176  |   +0.26 1361 |   +0.06 1563 |   -7.26 2232 |  Northern Colo.
1377  Rob Dockery               =  +0.32      162  |   -0.37 2094 |   +0.69  804 |   +3.95 1203 |  La Salle
1378  Del Jones                 =  +0.32       97  |   -0.90 2627 |   +1.22  372 |   +9.03  843 |  Seton Hall
1379  Halil Barre               =  +0.32       64  |   -0.20 1884 |   +0.52  986 |   +9.22  821 |  Akron
1380  Cam Scott                 =  +0.32      244  |   +1.80  221 |   -1.49 3028 |   -0.84 1681 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Josh Irving               =  +0.32      124  |   -0.26 1964 |   +0.58  911 |  +10.36  742 |  Texas A&M
1382  Evan Chatman              =  +0.32      133  |   -1.39 2958 |   +1.71  178 |  +10.65  717 |  Baylor
1383  Keoni Sacco               =  +0.31       69  |   +1.02  627 |   -0.71 2465 |   +7.67  936 |  Saint Joseph's
1384  Christophe Pare           =  +0.31       82  |   -0.53 2257 |   +0.85  663 |   -8.30 2328 |  UIW
1385  Malik Mack                =  +0.31      276  |   +0.05 1595 |   +0.27 1299 |   +4.04 1193 |  Providence
1386  Victory Onuetu            =  +0.31       88  |   -1.12 2793 |   +1.43  269 |   +9.77  775 |  Wisconsin
1387  Tom House                 =  +0.31      241  |   +0.78  832 |   -0.48 2229 |   +5.51 1080 |  Furman
1388  Ace Buckner               =  +0.31      283  |   +1.39  399 |   -1.08 2795 |   +1.21 1479 |  Clemson
1389  Nehemiah Lawrence         =  +0.31      103  |   -0.75 2476 |   +1.05  480 |   -8.53 2350 |  Hampton
1390  Rene D'Amelio             =  +0.30      125  |   -0.26 1953 |   +0.56  932 |   -1.15 1702 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  JJ Gray                   =  +0.30      132  |   +0.77  841 |   -0.46 2220 |   -5.54 2082 |  Long Beach St.
1392  Max Alexander             =  +0.30      181  |   +0.67  926 |   -0.37 2102 |   +6.62 1002 |  Houston Christian
1393  Elijah Flowers            =  +0.30       80  |   -0.23 1923 |   +0.53  974 |   -5.57 2086 |  Holy Cross
1394  Dusan Makitan             =  +0.30      234  |   +1.24  495 |   -0.93 2673 |   +3.35 1255 |  Ohio
1395  Zach Kinziger             =  +0.30       98  |   +0.42 1184 |   -0.12 1788 |   +9.09  835 |  Wisconsin
1396  Stefanos Spartalis        =  +0.30      241  |   -0.95 2682 |   +1.25  359 |  -11.10 2536 |  Monmouth
1397  Ousseynou Sambe           =  +0.30      102  |   -0.32 2021 |   +0.61  872 |   +2.13 1382 |  UT Martin
1398  Luka Toews                =  +0.29      198  |   -0.31 2016 |   +0.61  883 |   +5.40 1085 |  Furman
1399  Martay Barnes             =  +0.29      106  |   +0.41 1188 |   -0.12 1789 |  +14.22  462 |  Florida St.
1400  Ashley Sims, II           =  +0.29      194  |   +0.12 1523 |   +0.17 1420 |  -11.14 2541 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Tony Williams             =  +0.29      172  |   -0.07 1718 |   +0.36 1187 |   +4.42 1159 |  Fairfield
1402  Tristan Hankins           =  +0.29      251  |   +0.51 1089 |   -0.22 1907 |   +0.97 1500 |  UT Arlington
1403  Kenyon Giles              =  +0.28      227  |   +0.88  750 |   -0.60 2361 |   +8.80  860 |  Wichita St.
1404  Issac Williamson          =  +0.28      170  |   -1.07 2761 |   +1.35  308 |   +1.88 1408 |  UNLV
1405  Trey Miller               =  +0.28      102  |   -0.13 1799 |   +0.41 1113 |   -6.58 2167 |  Alabama St.
1406  Parker Friedrichsen       =  +0.28       95  |   -0.06 1707 |   +0.34 1208 |   +5.85 1056 |  Washington
1407  Markus Maxwell-Grimes     =  +0.28       96  |   +0.59 1006 |   -0.31 2016 |   -6.33 2150 |  Mercyhurst
1408  Carlos Medlock Jr.        =  +0.28      100  |   +0.63  955 |   -0.36 2091 |  +10.52  727 |  Michigan St.
1409  Tiefing Diawara           =  +0.28       91  |   +1.11  577 |   -0.83 2566 |  +10.10  753 |  South Fla.
1410  Chris Mubiru              =  +0.27      159  |   +0.61  984 |   -0.34 2062 |   +7.47  948 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Jeremiah Cherry           =  +0.27      198  |   +1.03  621 |   -0.76 2507 |   +6.57 1006 |  San Diego St.
1412  Vernon Collins Jr.        =  +0.27       92  |   -0.34 2055 |   +0.61  876 |   -2.63 1848 |  UNC Greensboro
1413  Gage Lattimore            =  +0.27      108  |   -0.57 2293 |   +0.83  675 |   +1.85 1414 |  James Madison
1414  Hank Alvey                =  +0.26      220  |   +0.44 1158 |   -0.18 1854 |   -0.90 1684 |  Lehigh
1415  Boden Williams            =  +0.26      213  |   +0.40 1203 |   -0.14 1803 |   -3.24 1895 |  Oral Roberts
1416  Bruce Branch III          =  +0.26      228  |   -0.24 1939 |   +0.51  997 |   +9.39  806 |  BYU
1417  Dellquan Warren           =  +0.26      108  |   +0.78  834 |   -0.52 2277 |   -1.30 1714 |  McNeese
1418  Evan Sterck               =  +0.26      145  |   +0.22 1407 |   +0.04 1586 |  -10.56 2506 |  Jacksonville
1419  Matija Samar              =  +0.26      131  |   +0.77  842 |   -0.51 2263 |   +3.08 1285 |  Kansas City
1420  Aidan McDowell            =  +0.26      191  |   -0.12 1774 |   +0.38 1167 |   -6.03 2127 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Arturo Dean               =  +0.26      233  |   +0.58 1011 |   -0.32 2038 |   +2.94 1299 |  UCF
1422  Aliou Maiga               =  +0.26       87  |   +0.72  884 |   -0.46 2216 |   +7.25  961 |  Arkansas St.
1423  Karter Knox               =  +0.26      227  |   +0.45 1155 |   -0.19 1866 |   +4.35 1164 |  Louisville
1424  Carl Daughtery Jr.        =  +0.25      174  |   +0.26 1366 |   -0.00 1646 |   +1.65 1431 |  Kansas City
1425  Simeon Wilcher            =  +0.25      176  |   -0.34 2051 |   +0.60  892 |   +6.38 1015 |  Seton Hall
1426  Jason Clarke Jr.          =  +0.25      132  |   +0.48 1117 |   -0.23 1915 |   +1.36 1463 |  IU Indy
1427  Kristian Gonzalez         =  +0.25      165  |   +0.06 1583 |   +0.19 1392 |   -3.34 1903 |  Idaho
1428  Cauã Pacheco              =  +0.25      201  |   -0.26 1963 |   +0.51  989 |   -2.32 1817 |  Troy
1429  Roi Behar                 =  +0.25      210  |   -0.18 1865 |   +0.42 1096 |   -2.86 1862 |  Bryant
1430  KC Ugwuakazi              =  +0.25      155  |   -0.19 1871 |   +0.43 1083 |   -9.04 2395 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Devyn Martin              =  +0.25       92  |   -0.18 1864 |   +0.42 1099 |   -1.38 1721 |  Lipscomb
1432  Devin Williams            =  +0.24      138  |   +0.58 1013 |   -0.34 2063 |   +4.08 1189 |  Seton Hall
1433  Tyler Wagner              =  +0.24       88  |   -0.34 2040 |   +0.57  917 |   +0.52 1540 |  North Dakota
1434  Josh Smith                =  +0.24      174  |   +0.81  813 |   -0.57 2331 |   -6.27 2146 |  Southern Ind.
1435  Tajuan Simpkins           =  +0.23      180  |   +1.15  538 |   -0.92 2661 |   +5.69 1067 |  Mississippi St.
1436  Alex Atkinson             =  +0.23      129  |   -1.31 2917 |   +1.55  227 |   +5.07 1105 |  Towson
1437  Jamie Kaiser, Jr.         =  +0.23      278  |   +0.66  935 |   -0.43 2185 |   +3.57 1235 |  Richmond
1438  Kareem Stagg              =  +0.23      178  |   +1.32  438 |   -1.09 2800 |   +5.89 1052 |  Georgia
1439  Xavier Brown              =  +0.23       67  |   -0.10 1757 |   +0.33 1230 |   +7.22  965 |  UNCW
1440  Trevian Carson            =  +0.23       86  |   -0.83 2569 |   +1.05  483 |  +10.91  701 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Kaden Cooper              =  +0.22      142  |   +0.38 1218 |   -0.16 1829 |   +5.05 1107 |  East Carolina
1442  Ronald Jessamy            =  +0.22      105  |   -0.20 1889 |   +0.42 1103 |  +16.85  345 |  Texas St.
1443  Chad Cook                 =  +0.22      105  |   -1.26 2872 |   +1.48  254 |   +2.28 1365 |  Richmond
1444  Gioacchino Panzini        =  +0.22       92  |   -0.47 2197 |   +0.69  809 |   +3.48 1242 |  Cornell
1445  Omer Mayer                =  +0.22      126  |   -0.85 2587 |   +1.07  473 |   +4.81 1128 |  Purdue
1446  Jase Butler               =  +0.22      284  |   +0.90  738 |   -0.68 2439 |   +1.44 1455 |  Colorado St.
1447  Stef van Bussel           =  +0.22      169  |   +0.52 1085 |   -0.30 2000 |   +0.76 1519 |  South Dakota
1448  Quentin Duncan            =  +0.22      121  |   -0.16 1841 |   +0.38 1165 |   -5.32 2054 |  NJIT
1449  Ben Shtolzberg            =  +0.22      122  |   +0.46 1143 |   -0.24 1931 |  +12.94  549 |  Murray St.
1450  Donovan Williams Jr.      =  +0.22       92  |   +0.98  656 |   -0.77 2517 |   +9.16  827 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Chidi Chiakwelu           =  +0.21      159  |   +0.07 1569 |   +0.15 1463 |   -6.90 2206 |  Presbyterian
1452  Kanye Clary               =  +0.21       89  |   +0.09 1545 |   +0.12 1496 |   +3.49 1240 |  Oklahoma St.
1453  Austin Williford          =  +0.21      191  |   -0.64 2375 |   +0.85  658 |   +5.65 1070 |  Saint Joseph's
1454  Sammie Yeanay             =  +0.21      166  |   -0.31 2017 |   +0.52  979 |   +7.68  935 |  California
1455  Luke Gray                 =  +0.21      170  |   +0.15 1500 |   +0.06 1553 |   -2.95 1867 |  Oral Roberts
1456  Nedas Raupelis            =  +0.21      144  |   +0.51 1093 |   -0.30 2002 |  +10.20  748 |  Rhode Island
1457  Jerry Easter II           =  +0.21       72  |   +0.16 1491 |   +0.05 1574 |   -0.44 1642 |  Oregon
1458  Andrew Osasuyi            =  +0.21       91  |   -0.34 2053 |   +0.55  951 |   +6.18 1034 |  Georgia
1459  Damarion Bonds            =  +0.20      123  |   +0.36 1247 |   -0.16 1826 |   -8.50 2347 |  Alabama St.
1460  Chaze Harris              =  +0.20      167  |   +0.79  829 |   -0.59 2353 |   +3.51 1239 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Dwayne Aristode           =  +0.20      106  |   +1.00  639 |   -0.80 2541 |   +0.45 1550 |  Oregon
1462  KJ Martin Jr.             =  +0.20      161  |   +1.06  599 |   -0.87 2601 |   +4.88 1123 |  San Jose St.
1463  Papa Amadou Kante         =  +0.20      136  |   +0.04 1606 |   +0.16 1444 |   -3.36 1905 |  Little Rock
1464  Jaden Steppe              =  +0.19      149  |   +0.52 1086 |   -0.32 2039 |   -0.17 1614 |  Montana St.
1465  Ryan Lafferty             =  +0.19      110  |   +0.30 1313 |   -0.11 1780 |   -3.68 1930 |  Idaho
1466  Kevon Vanderhorst         =  +0.19      280  |   -1.13 2806 |   +1.32  319 |   -1.97 1779 |  Iona
1467  Alex Zakheim              =  +0.19      111  |   +0.67  929 |   -0.49 2240 |   +1.54 1444 |  Boston U.
1468  Xander Pintelon           =  +0.18      136  |   -0.59 2324 |   +0.78  726 |   +3.55 1238 |  Wake Forest
1469  Tre Powell                =  +0.18       86  |   +0.85  776 |   -0.67 2422 |   -8.60 2359 |  Alabama St.
1470  Dillon Watt               =  +0.18      206  |   +0.27 1349 |   -0.09 1756 |   -2.10 1794 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Jaden Slaughter           =  +0.18      124  |   +0.46 1146 |   -0.27 1968 |   -2.12 1798 |  Sacred Heart
1472  Deke Cooper Jr            =  +0.18      108  |   +0.27 1359 |   -0.08 1746 |   +2.67 1325 |  Army West Point
1473  Ivan Juric                =  +0.18      250  |   +0.18 1464 |   +0.00 1642 |   +8.92  853 |  Penn St.
1474  Cade Bennett              =  +0.18      131  |   +0.99  650 |   -0.81 2548 |   -7.78 2287 |  Northern Ariz.
1475  Vladimir Khryapa          =  +0.18       64  |   -0.11 1769 |   +0.29 1270 |   +2.51 1346 |  UT Martin
1476  Jadis Jones               =  +0.17      111  |   -0.07 1721 |   +0.24 1319 |   +9.88  770 |  Southern California
1477  Douglas Langford          =  +0.17      150  |   +0.06 1585 |   +0.12 1499 |   +4.28 1174 |  Columbia
1478  Rykan Woo                 =  +0.17       75  |   -0.02 1667 |   +0.19 1388 |   +1.57 1436 |  Brown
1479  Joe Hurlburt              =  +0.17      192  |   +0.98  664 |   -0.81 2550 |   -2.18 1805 |  The Citadel
1480  Didier Maleng             =  +0.17       78  |   -0.23 1921 |   +0.40 1132 |   -5.14 2034 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Ponce James               =  +0.17      178  |   -1.13 2800 |   +1.30  333 |   +2.93 1300 |  N.C. A&T
1482  Peyton Smith              =  +0.17      124  |   -0.70 2444 |   +0.87  642 |   +3.81 1215 |  Fairfield
1483  Collin O'Connor           =  +0.16      123  |   +0.22 1414 |   -0.05 1712 |   +1.71 1424 |  Stony Brook
1484  Chansey Willis Jr.        =  +0.16      187  |   +0.34 1261 |   -0.18 1853 |   -3.16 1888 |  Kent St.
1485  Malick Diallo             =  +0.16      114  |   -0.62 2340 |   +0.78  723 |   +0.80 1517 |  Loyola Chicago
1486  Ty Pence                  =  +0.16      184  |   -0.48 2208 |   +0.64  848 |   +6.30 1022 |  Akron
1487  Blake Nettles             =  +0.16      106  |   +0.33 1281 |   -0.17 1835 |  -10.57 2507 |  Jackson St.
1488  Jaheem Webber             =  +0.16      170  |   -0.18 1867 |   +0.34 1207 |   +3.18 1273 |  Southern Ill.
1489  Noah Mendy                =  +0.16      177  |   +0.28 1342 |   -0.12 1790 |   +3.04 1288 |  FIU
1490  David Wilson              =  +0.16      143  |   -0.02 1662 |   +0.17 1425 |   -6.94 2208 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Malchiah Marable          =  +0.16      101  |   -0.74 2469 |   +0.90  611 |   -6.37 2154 |  Central Ark.
1492  Kalen Garry               =  +0.16       73  |   -0.75 2483 |   +0.91  605 |   +1.10 1489 |  South Dakota St.
1493  Kyle Waltz                =  +0.16      131  |   +1.17  531 |   -1.01 2752 |   +6.69  998 |  Miami (OH)
1494  KiJan Robinson            =  +0.15      105  |   -0.35 2066 |   +0.51  995 |   +1.50 1448 |  Binghamton
1495  John Bol                  =  +0.15      188  |   -0.29 2002 |   +0.45 1066 |   +4.39 1162 |  UCF
1496  Reid Ducharme             =  +0.15      229  |   +0.53 1065 |   -0.38 2119 |   +0.91 1508 |  Siena
1497  JaVaughn Hannah           =  +0.15      248  |   +0.86  770 |   -0.71 2466 |   +5.11 1101 |  San Jose St.
1498  Oliver Junker             =  +0.15       76  |   -0.22 1913 |   +0.37 1178 |   -3.08 1881 |  North Dakota St.
1499  Mikah Ballew              =  +0.15      174  |   +0.78  833 |   -0.64 2393 |   -2.45 1831 |  CSUN
1500  Jaxson Ford               =  +0.15      110  |   -0.90 2623 |   +1.04  491 |   -5.91 2113 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Anthony Robinson          =  +0.15      160  |   +1.14  544 |   -1.00 2733 |   +1.12 1487 |  Pepperdine
1502  Kevin Overton             =  +0.15      163  |   -0.98 2711 |   +1.13  436 |   +5.66 1069 |  Auburn
1503  Jayden Fort               =  +0.15       73  |   +1.51  342 |   -1.37 2967 |   +1.94 1399 |  Charlotte
1504  Melakih Cunningham        =  +0.14      143  |   +0.69  910 |   -0.55 2302 |   -1.52 1732 |  Missouri St.
1505  Mathieu Grujicic          =  +0.14      215  |   +0.15 1495 |   -0.01 1652 |   -2.09 1793 |  Radford
1506  EJ Vernon                 =  +0.14      117  |   -0.78 2514 |   +0.92  598 |   +1.71 1426 |  Boston U.
1507  Marvin McGhee IV          =  +0.14      120  |   +1.07  589 |   -0.93 2672 |   +7.63  938 |  UC Santa Barbara
1508  Jaret Valencia            =  +0.14       69  |   -0.36 2078 |   +0.50 1007 |   +4.63 1139 |  Wichita St.
1509  Oskar Giltay              =  +0.14      115  |   -0.38 2104 |   +0.52  985 |   +8.31  894 |  UConn
1510  Trey Williams Jr          =  +0.14      131  |   -0.15 1825 |   +0.29 1274 |   +0.93 1505 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Levi Ball                 =  +0.14      176  |   -0.50 2233 |   +0.64  851 |   +4.55 1148 |  Kennesaw St.
1512  Harry Bates               =  +0.14      118  |   -1.28 2890 |   +1.42  278 |   -6.23 2143 |  Denver
1513  Orlando Lovejoy           =  +0.14      231  |   +0.04 1607 |   +0.10 1520 |   -4.72 2002 |  Green Bay
1514  Shareef Jackson           =  +0.13      201  |   +0.44 1163 |   -0.31 2013 |   -1.50 1729 |  Lafayette
1515  Dallas Hobbs              =  +0.13      184  |   +0.13 1512 |   +0.00 1637 |   -1.35 1719 |  Rice
1516  Peter Da Cruz             =  +0.13       94  |   -0.08 1736 |   +0.21 1363 |   -8.51 2348 |  Hampton
1517  Billy Smith               =  +0.13      197  |   +0.73  872 |   -0.60 2363 |   +0.54 1534 |  IU Indy
1518  Jaylen Alexander          =  +0.13      130  |   -0.81 2556 |   +0.94  579 |   -1.56 1737 |  Kansas St.
1519  Kai Shinholster           =  +0.13       86  |   -0.50 2231 |   +0.63  858 |   +6.53 1009 |  Minnesota
1520  Vasileious Pourlidas      =  +0.13      100  |   +0.34 1262 |   -0.21 1897 |   +4.47 1156 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Landon Clark              =  +0.13      225  |   +0.46 1137 |   -0.34 2060 |   +0.34 1567 |  Princeton
1522  Isak Homelius             =  +0.13      151  |   +0.99  648 |   -0.86 2599 |  -11.24 2554 |  Eastern Wash.
1523  Mitchell Taylor           =  +0.12      129  |   -0.34 2047 |   +0.46 1050 |   -1.86 1771 |  South Carolina St.
1524  Josiah Cunningham         =  +0.12      146  |   +0.36 1246 |   -0.24 1922 |   +4.74 1133 |  Columbia
1525  Malachi Palmer            =  +0.12       67  |   -0.27 1977 |   +0.39 1137 |  +11.41  666 |  Minnesota
1526  Matai Baptiste            =  +0.12      146  |   +0.30 1320 |   -0.17 1847 |   +1.32 1466 |  Boston U.
1527  Andre Mills               =  +0.12      190  |   +0.47 1130 |   -0.35 2086 |   +5.65 1071 |  Maryland
1528  Isaac Celiscar            =  +0.12      188  |   -0.63 2356 |   +0.74  750 |   +8.28  897 |  Baylor
1529  Charlie Dimmock           =  +0.12       88  |   +0.08 1561 |   +0.04 1587 |   -5.35 2057 |  Denver
1530  Chris Morgan              =  +0.12      124  |   -0.05 1702 |   +0.17 1432 |   +1.56 1440 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Wei Lin                   =  +0.12       99  |   +0.63  970 |   -0.51 2267 |   +5.24 1095 |  Oregon
1532  Brooklyn Hicks            =  +0.12      186  |   -0.28 1983 |   +0.39 1142 |   -1.12 1699 |  CSUN
1533  Elhadji Diallo            =  +0.12      122  |   -1.30 2903 |   +1.41  280 |   +1.15 1485 |  UMass Lowell
1534  Augusto Cassia            =  +0.11      169  |   -1.16 2824 |   +1.27  345 |   +5.67 1068 |  UTEP
1535  Paul Jones III            =  +0.11      178  |   -0.17 1858 |   +0.28 1275 |   +3.40 1249 |  James Madison
1536  Eric Parnell              =  +0.11      122  |   +0.63  969 |   -0.51 2271 |   +3.39 1251 |  Georgia St.
1537  Louis Hutchinson          =  +0.10      125  |   -0.23 1924 |   +0.33 1218 |   -9.29 2416 |  West Ga.
1538  Marcus Eaves              =  +0.10      127  |   +1.04  609 |   -0.94 2675 |   -7.35 2244 |  Southeast Mo. St.
1539  Khalil London             =  +0.10      208  |   +0.58 1017 |   -0.48 2228 |  -15.69 2794 |  ULM
1540  Maximo Adams              =  +0.10      198  |   -0.18 1863 |   +0.28 1281 |   +5.51 1081 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  David Fuchs               =  +0.10      148  |   +0.02 1620 |   +0.08 1544 |   +1.32 1465 |  Clemson
1542  Mike Williams III         =  +0.10       81  |   -0.77 2502 |   +0.87  645 |   +1.51 1447 |  Tulsa
1543  Arrinten Page             =  +0.10      137  |   -0.64 2377 |   +0.74  759 |   +3.78 1218 |  Providence
1544  Antoine Lorick III        =  +0.10      168  |   -0.33 2032 |   +0.43 1094 |   -6.23 2142 |  Buffalo
1545  Mantas Kocanas            =  +0.10      102  |   +0.29 1322 |   -0.20 1878 |   +5.05 1106 |  California
1546  Ante Beljan               =  +0.10      101  |   +0.56 1031 |   -0.46 2218 |   -1.88 1772 |  UNC Greensboro
1547  Jarred Hall               =  +0.10      113  |   +0.60  995 |   -0.50 2252 |   -0.14 1610 |  Middle Tenn.
1548  Josh Pascarelli           =  +0.10      267  |   +0.41 1198 |   -0.31 2018 |   +1.25 1473 |  Colorado St.
1549  Tijan Saine Jr.           =  +0.09      233  |   +0.44 1161 |   -0.35 2084 |   +2.01 1397 |  FIU
1550  Junjie Wang               =  +0.09      197  |   -0.74 2470 |   +0.83  676 |   +2.30 1363 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Colin Hardrick            =  +0.09      160  |   +0.49 1111 |   -0.40 2144 |   +0.54 1535 |  NIU
1552  Caden Bell                =  +0.09      153  |   +0.07 1566 |   +0.02 1617 |   -4.32 1975 |  UTRGV
1553  Chudi Dioramma            =  +0.09      128  |   +0.43 1172 |   -0.34 2072 |   +3.76 1221 |  CSU Bakersfield
1554  B.B. Knight               =  +0.09       83  |   -0.32 2023 |   +0.41 1115 |   -1.52 1731 |  UTRGV
1555  Jaiden Glover-Toscano     =  +0.09      213  |   -0.48 2214 |   +0.57  916 |   +6.21 1031 |  Saint Joseph's
1556  George Natsvlishvili      =  +0.09      124  |   +0.06 1575 |   +0.03 1611 |   -0.68 1664 |  Winthrop
1557  Cole Cloer                =  +0.09      201  |   -0.16 1839 |   +0.25 1313 |   +3.09 1284 |  Alabama
1558  Guillaume Grotzinger      =  +0.09      203  |   -0.25 1945 |   +0.34 1209 |   +1.56 1439 |  Loyola Chicago
1559  Romari Robinson           =  +0.09       75  |   +0.95  683 |   -0.86 2598 |   -5.85 2108 |  Sacramento St.
1560  Josh Pickett              =  +0.08      198  |   -0.96 2687 |   +1.04  489 |   -5.85 2107 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Tylon Chatman             =  +0.08      205  |   -0.63 2352 |   +0.71  785 |   -3.68 1931 |  UNC Asheville
1562  Braylon Wenger            =  +0.08      250  |   -0.58 2304 |   +0.66  830 |   +0.47 1548 |  Louisiana Tech
1563  Jasiah Cannady            =  +0.08      223  |   -0.65 2380 |   +0.73  768 |   +0.36 1564 |  UMass Lowell
1564  Carter Hopoi              =  +0.07      214  |   -0.18 1869 |   +0.25 1307 |   +2.64 1331 |  Valparaiso
1565  Shaun Wysocki             =  +0.07      217  |   -0.23 1930 |   +0.31 1251 |   -7.00 2212 |  Denver
1566  Alex Egbuonu              =  +0.07       88  |   +0.18 1460 |   -0.11 1777 |  +10.82  705 |  Marquette
1567  Edwin Daniel              =  +0.07       76  |   -0.78 2519 |   +0.85  657 |   +1.53 1445 |  SFA
1568  Solomon Ominu             =  +0.07      113  |   -0.54 2272 |   +0.61  877 |  -11.37 2562 |  LSU New Orleans
1569  Brady MacAdams            =  +0.07       85  |   -0.36 2083 |   +0.43 1082 |   -0.50 1648 |  Marist
1570  Dwayne Wimbley, Jr.       =  +0.07      217  |   -0.91 2637 |   +0.98  540 |   +2.88 1305 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Eian Elmer                =  +0.07      174  |   -0.66 2400 |   +0.73  767 |   +8.30  895 |  Wisconsin
1572  Ja'Corey Lipkins          =  +0.07      199  |   +0.02 1619 |   +0.04 1584 |   -4.30 1973 |  UNC Asheville
1573  Jaion Pitt                =  +0.07      239  |   +0.02 1621 |   +0.05 1580 |   +2.91 1301 |  Pacific
1574  Courtland Muldrew         =  +0.07      103  |   -0.36 2076 |   +0.43 1095 |  +11.93  629 |  Georgia Tech
1575  Chase Konieczny           =  +0.07      224  |   +1.39  401 |   -1.32 2936 |   -3.02 1874 |  FGCU
1576  Jibbe Sicking             =  +0.06      166  |   -0.57 2300 |   +0.64  850 |   +0.76 1520 |  Kansas City
1577  Gavin Headings            =  +0.06      112  |   +0.48 1127 |   -0.41 2158 |   -5.37 2061 |  Cleveland St.
1578  Tai Turnage               =  +0.06      141  |   +0.45 1147 |   -0.39 2129 |   -2.45 1830 |  Quinnipiac
1579  Andrew Ball               =  +0.06      141  |   +0.40 1202 |   -0.34 2071 |   +2.05 1391 |  Richmond
1580  Bryce Quinet              =  +0.06      255  |   +0.55 1042 |   -0.49 2246 |   -1.67 1751 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Jonathan Griman           =  +0.06       68  |   -0.11 1763 |   +0.16 1437 |   +1.18 1482 |  Arizona St.
1582  Mikhail Pocknett          =  +0.06      150  |   -0.16 1840 |   +0.22 1355 |  -13.11 2665 |  Gardner-Webb
1583  Josh Harris               =  +0.06      209  |   +0.76  851 |   -0.71 2464 |   +4.76 1132 |  Fla. Atlantic
1584  Caden Symons              =  +0.05      194  |   +0.19 1449 |   -0.14 1800 |   -1.61 1746 |  Evansville
1585  Keshawn Fisher            =  +0.05      270  |   +1.33  428 |   -1.28 2917 |   -5.46 2074 |  Winthrop
1586  Denis Badalau             =  +0.05       85  |   -0.40 2119 |   +0.45 1065 |   +3.31 1259 |  Towson
1587  Ne'quan Brown             =  +0.05      171  |   +0.59 1000 |   -0.54 2297 |   -3.87 1945 |  Green Bay
1588  Jaxson Terry              =  +0.04       67  |   +0.10 1541 |   -0.05 1709 |   -0.09 1605 |  Boston U.
1589  Samuel Nosakhare          =  +0.04      164  |   +0.04 1599 |   +0.00 1640 |  -11.15 2542 |  Gardner-Webb
1590  Hayden Johns              =  +0.04      149  |   -0.11 1773 |   +0.16 1441 |   -2.42 1825 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Mike Evbagharu            =  +0.04      142  |   +1.04  611 |   -0.99 2727 |  -10.13 2472 |  North Ala.
1592  TJ Burch                  =  +0.04      156  |   -0.43 2156 |   +0.47 1043 |   +0.51 1543 |  Utah
1593  Trashaun Combs-Pierce     =  +0.04       79  |   -0.15 1829 |   +0.19 1390 |   -6.64 2178 |  Louisiana Tech
1594  Jerimiyah Smith           =  +0.04       92  |   +0.01 1632 |   +0.03 1603 |   +0.96 1501 |  UT Arlington
1595  Caden Powell              =  +0.04      142  |   -0.30 2007 |   +0.34 1201 |   +7.33  959 |  Baylor
1596  Mert Kocagozoglu          =  +0.04      104  |   +0.75  860 |   -0.71 2471 |   -9.02 2393 |  Bucknell
1597  Isaiah Miranda            =  +0.04       83  |   -0.31 2011 |   +0.34 1199 |  -10.97 2526 |  Grambling
1598  Isaiah Walter             =  +0.04      227  |   +0.23 1393 |   -0.20 1876 |   -0.40 1634 |  UMass Lowell
1599  Jamari Phillips           =  +0.04      176  |   -0.14 1814 |   +0.18 1411 |   -1.66 1750 |  Washington St.
1600  Davian Williams           =  +0.04      135  |   -0.00 1650 |   +0.04 1593 |  -15.08 2774 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Diego Trejo-Delgado       =  +0.04       88  |   -0.00 1648 |   +0.04 1595 |   -6.02 2124 |  Idaho
1602  Jayson Peterson           =  +0.03      134  |   -0.43 2157 |   +0.46 1054 |   +0.29 1571 |  UTSA
1603  Fabian Flores             =  +0.03      130  |   -1.32 2922 |   +1.35  305 |   +9.81  774 |  DePaul
1604  Mikhail Dulkay            =  +0.03      115  |   -0.83 2575 |   +0.86  648 |   -8.07 2307 |  Louisiana
1605  Christopher Parker        =  +0.03      108  |   -1.29 2896 |   +1.32  320 |   -6.23 2141 |  South Carolina St.
1606  EESHER.SINGH.SARAI        =  +0.03      117  |   +0.69  916 |   -0.65 2411 |   -8.26 2325 |  Winthrop
1607  Assane Diop               =  +0.03      214  |   +0.71  896 |   -0.68 2435 |   +1.68 1427 |  Kansas City
1608  Jake West                 =  +0.03      296  |   +0.74  869 |   -0.71 2469 |   +1.07 1490 |  Northwestern
1609  Filip Malesevic           =  +0.03       78  |   +0.51 1090 |   -0.48 2239 |  +12.88  556 |  Arizona St.
1610  Jaiden Martin             =  +0.03      133  |   +0.23 1394 |   -0.20 1887 |   +1.57 1435 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Kent Jackson              =  +0.03      265  |   -0.52 2250 |   +0.55  956 |   -6.49 2159 |  North Florida
1612  Bryce Ford                =  +0.03      110  |   +0.94  704 |   -0.91 2647 |   +9.74  777 |  Arizona St.
1613  Mister Dean               =  +0.02       78  |   -0.17 1851 |   +0.19 1391 |   -1.58 1740 |  UCF
1614  Daniel Ogunyemi           =  +0.02      222  |   +0.34 1260 |   -0.32 2035 |   -3.50 1917 |  Yale
1615  Julius Price              =  +0.02      324  |   +0.40 1200 |   -0.38 2120 |   +4.65 1138 |  Stanford
1616  AT Manyuon                =  +0.02      136  |   -0.72 2458 |   +0.74  760 |  -13.85 2718 |  Jackson St.
1617  Derrick Green             =  +0.02      135  |   -1.03 2739 |   +1.05  486 |   -7.14 2221 |  Coastal Carolina
1618  Babacar Sane              =  +0.02       91  |   -0.06 1708 |   +0.08 1541 |  +10.58  723 |  St. John's (NY)
1619  Kaden Tate                =  +0.01      172  |   -1.52 3015 |   +1.53  233 |   -6.24 2144 |  North Dakota St.
1620  Mateen Rafiq              =  +0.01      179  |   -0.14 1808 |   +0.15 1450 |   +1.76 1420 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Dimitri Clerc             =  +0.01       66  |   +0.00 1644 |   +0.01 1633 |   +3.03 1290 |  Massachusetts
1622  Louis OKeefe              =  +0.01       99  |   -1.08 2768 |   +1.09  460 |   +0.12 1582 |  Princeton
1623  Tony Duckett              =  +0.01      160  |   +0.06 1588 |   -0.04 1704 |   -1.78 1763 |  UC Riverside
1624  Sami Pissis               =  +0.01      212  |   +0.34 1268 |   -0.33 2046 |   +0.84 1515 |  Alabama A&M
1625  Ethan Elliott             =  +0.01       83  |   -0.17 1846 |   +0.17 1427 |   +1.47 1452 |  Northern Ky.
1626  Tiger Cuff                =  +0.01       82  |   -0.66 2403 |   +0.67  823 |   +1.88 1405 |  Hawaii
1627  Mier Panoam               =  +0.01      254  |   +0.56 1032 |   -0.55 2314 |   +0.05 1587 |  UT Arlington
1628  Chancellor Perkins        =  +0.01       93  |   +0.06 1574 |   -0.06 1719 |   -4.72 2001 |  Grambling
1629  Kennedy Okpara            =  +0.00       70  |   +0.35 1257 |   -0.35 2081 |   -2.20 1806 |  Lipscomb
1630  Jack Medalie              =  +0.00       93  |   -0.12 1775 |   +0.12 1495 |  -10.34 2484 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Jon Mekonnen              =  +0.00      161  |   +1.25  482 |   -1.25 2897 |   +1.67 1428 |  South Dakota St.
1632  TJ Robinson               =  +0.00      171  |   -0.41 2136 |   +0.41 1111 |   -0.93 1686 |  Longwood
1633  Saxton Simley             =  +0.00       95  |   +0.02 1618 |   -0.02 1676 |   +2.14 1379 |  N.C. A&T
1634  Eli Sancomb               =  +0.00      258  |   +0.70  903 |   -0.70 2458 |   +0.38 1558 |  Liberty
1635  James Brown               =  -0.00      226  |   +0.32 1293 |   -0.32 2030 |   +0.07 1583 |  Howard
1636  Kendyl Sanders            =  -0.00       77  |   +0.55 1050 |   -0.55 2306 |   +6.01 1049 |  Mississippi St.
1637  Josh Lowe                 =  -0.00      169  |   +0.03 1608 |   -0.03 1691 |   -5.02 2028 |  Eastern Ky.
1638  Terron Garrett            =  -0.00      164  |   +0.39 1209 |   -0.40 2143 |   +2.60 1335 |  Valparaiso
1639  Larry Johnson             =  -0.01      119  |   +0.07 1570 |   -0.07 1733 |   -3.32 1901 |  McNeese
1640  Sayon Keita               =  -0.01      163  |   +0.88  754 |   -0.89 2622 |   +3.28 1265 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Brock Felder              =  -0.01       87  |   +1.27  471 |   -1.28 2913 |   -9.02 2394 |  Weber St.
1642  Semetri (TT) Carr         =  -0.01      158  |   +0.08 1553 |   -0.09 1754 |   +5.75 1062 |  California
1643  Josiah Shackelford        =  -0.01      213  |   +1.39  397 |   -1.40 2981 |   +0.98 1499 |  Bowling Green
1644  Liutauras Lelevicius      =  -0.01      227  |   +0.82  803 |   -0.83 2567 |   +1.24 1476 |  Clemson
1645  Youssouf Singare          =  -0.01      127  |   -1.12 2791 |   +1.11  447 |  -19.35 2941 |  Wagner
1646  Cole Crissman             =  -0.01       88  |   -0.94 2668 |   +0.93  586 |   -1.85 1770 |  Ga. Southern
1647  Clen David Jacob Moore    =  -0.01      112  |   +0.32 1292 |   -0.33 2048 |   -2.27 1814 |  Merrimack
1648  Misha Bednostin           =  -0.01       98  |   -0.52 2252 |   +0.51  992 |   -4.91 2018 |  Lafayette
1649  Chace Holley              =  -0.01      139  |   -0.38 2100 |   +0.37 1180 |   +5.54 1075 |  San Diego
1650  Jaziah Harper             =  -0.02      106  |   +0.89  741 |   -0.91 2642 |   -4.66 1997 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Nick Petronio             =  -0.02      227  |   +0.22 1412 |   -0.23 1919 |   -1.26 1711 |  Delaware
1652  Beau Billingsley          =  -0.02       70  |   -0.70 2441 |   +0.68  818 |  -10.84 2523 |  A&M-Corpus Christi
1653  Dontae Russo-Nance        =  -0.02       99  |   -0.21 1907 |   +0.20 1383 |   +3.32 1258 |  Pepperdine
1654  Brycen Blaine             =  -0.02      256  |   -1.13 2804 |   +1.11  444 |   +1.87 1410 |  East Carolina
1655  Keegan Harvey             =  -0.02      237  |   -1.76 3096 |   +1.74  162 |   -3.34 1902 |  Bryant
1656  Easton Reagan             =  -0.02      153  |   -1.00 2717 |   +0.98  544 |   -1.32 1717 |  UC Riverside
1657  Carlos Varela             =  -0.02      192  |   -0.42 2147 |   +0.40 1129 |   -8.32 2332 |  UMBC
1658  Marcus Adams Jr.          =  -0.02       76  |   -0.97 2698 |   +0.95  573 |   -2.61 1845 |  Hawaii
1659  Sebastian Akins           =  -0.02      170  |   -0.51 2244 |   +0.49 1023 |   -3.28 1899 |  Washington St.
1660  Will Feagles              =  -0.02      105  |   +0.65  941 |   -0.68 2436 |   +2.87 1306 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Jack Karasinski           =  -0.03      170  |   +0.27 1358 |   -0.29 1995 |   +0.88 1510 |  Northwestern
1662  Benjamin Thornbrue        =  -0.03      145  |   -0.57 2297 |   +0.54  961 |   -2.52 1837 |  Bradley
1663  Michelangelo Oberti       =  -0.03      207  |   +0.86  763 |   -0.89 2628 |   +0.19 1575 |  Boston U.
1664  Bowyn Beatty              =  -0.03       90  |   +0.45 1149 |   -0.48 2236 |   -3.16 1889 |  La Salle
1665  Kaleb Glenn               =  -0.03      119  |   -0.82 2565 |   +0.79  712 |   +9.45  801 |  Michigan St.
1666  Danny Delgardo III        =  -0.03      169  |   -0.91 2639 |   +0.88  628 |   +2.36 1361 |  N.C. A&T
1667  Quintero Barnett          =  -0.03      260  |   -0.09 1750 |   +0.06 1564 |   -1.43 1724 |  Middle Tenn.
1668  Leroy Kelly IV            =  -0.04      205  |   -0.71 2449 |   +0.67  822 |   -1.54 1733 |  Tarleton St.
1669  Myles Mayfield            =  -0.04      260  |   +0.28 1343 |   -0.32 2032 |   -5.19 2041 |  UNC Asheville
1670  Ricky Liburd              =  -0.04      162  |   +0.04 1598 |   -0.08 1740 |   +4.59 1143 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Larry Hughes II           =  -0.04      151  |   -0.37 2090 |   +0.33 1216 |   -7.35 2243 |  Sacramento St.
1672  BJ Omot                   =  -0.04      175  |   -0.45 2183 |   +0.41 1117 |   -3.45 1914 |  CSUN
1673  Colin Smith               =  -0.04      123  |   -0.41 2142 |   +0.38 1170 |   +0.31 1568 |  Northwestern
1674  Musa Sagnia               =  -0.04       81  |   +0.23 1392 |   -0.27 1966 |   +9.09  834 |  Virginia Tech
1675  Tyler King                =  -0.04       74  |   -0.74 2465 |   +0.69  802 |   -1.59 1741 |  SIUE
1676  James O'Donnell           =  -0.04       99  |   -0.19 1883 |   +0.15 1448 |   -2.00 1781 |  Portland
1677  Jaden Alexander           =  -0.04      243  |   +0.60  991 |   -0.64 2401 |   +2.63 1333 |  CSU Bakersfield
1678  Micah Smith               =  -0.04      153  |   -0.19 1881 |   +0.15 1455 |   -5.26 2047 |  West Ga.
1679  Max Green                 =  -0.04      199  |   -0.49 2217 |   +0.44 1071 |   +2.58 1339 |  Col. of Charleston
1680  Brenden Moss              =  -0.05       82  |   +0.20 1430 |   -0.25 1940 |   -4.21 1967 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Tyler Nelson              =  -0.05      217  |   +1.50  352 |   -1.55 3043 |   +4.94 1118 |  UNCW
1682  BJ Ward                   =  -0.05      216  |   +0.01 1622 |   -0.06 1724 |   -1.97 1778 |  ETSU
1683  Braelon Green             =  -0.05      190  |   -0.39 2112 |   +0.33 1215 |   +1.90 1403 |  Eastern Mich.
1684  Willan Marie-Anais        =  -0.05      146  |   +0.27 1350 |   -0.33 2045 |   -2.23 1809 |  Abilene Christian
1685  Roddie Anderson III       =  -0.05      189  |   +0.32 1290 |   -0.37 2109 |   +4.43 1158 |  Seton Hall
1686  Jonas Nichols             =  -0.06       69  |   +0.73  873 |   -0.79 2534 |   +5.01 1111 |  Houston Christian
1687  Rahmir Barno              =  -0.06      170  |   +0.76  852 |   -0.81 2555 |   -2.00 1782 |  UC San Diego
1688  Devin Brown               =  -0.06       90  |   -0.66 2402 |   +0.61  882 |   -0.43 1641 |  Alabama A&M
1689  JT Pettigrew              =  -0.06      197  |   +0.45 1153 |   -0.51 2260 |   +1.88 1409 |  Valparaiso
1690  Jack Payne                =  -0.06      238  |   -0.19 1875 |   +0.13 1481 |   -6.00 2120 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Jackson Cooper            =  -0.06      201  |   -0.23 1927 |   +0.17 1429 |   -0.59 1658 |  Indiana St.
1692  Rylan Parsley             =  -0.06       80  |   -0.27 1975 |   +0.21 1370 |   -4.13 1960 |  Fresno St.
1693  Jaquan Womack             =  -0.06      263  |   +0.39 1210 |   -0.45 2205 |   +3.40 1250 |  Towson
1694  Deywilk Tavarez           =  -0.07       93  |   +0.76  853 |   -0.82 2563 |   -5.56 2085 |  Hofstra
1695  Damarion Winston          =  -0.07       77  |   -1.56 3033 |   +1.49  248 |  -11.67 2587 |  A&M-Corpus Christi
1696  Kellen Robinson           =  -0.07       88  |   -0.55 2279 |   +0.48 1035 |   -5.68 2098 |  Lindenwood
1697  Jahvin Carter             =  -0.07      251  |   +0.18 1457 |   -0.25 1946 |   -1.23 1709 |  Middle Tenn.
1698  Baye Fall                 =  -0.08       89  |   -0.52 2247 |   +0.44 1072 |   -2.63 1847 |  Fresno St.
1699  Latief Lorenzano-White    =  -0.08      214  |   -0.29 1993 |   +0.21 1364 |   -2.39 1823 |  Drexel
1700  Jackson Holcombe          =  -0.08      192  |   -0.86 2599 |   +0.78  720 |   +1.03 1496 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Eoin Dillon               =  -0.08      141  |   -0.47 2194 |   +0.39 1149 |   -2.56 1839 |  Belmont
1702  Daemon Ely                =  -0.08       80  |   -0.30 2009 |   +0.22 1346 |   -0.89 1683 |  North Dakota
1703  Cameron Holmes            =  -0.08      153  |   +0.15 1494 |   -0.23 1913 |   +9.17  826 |  Arizona
1704  Takai Simpkins            =  -0.09      222  |   +0.83  795 |   -0.91 2650 |   -8.06 2305 |  Lipscomb
1705  Jalen Langsy              =  -0.09      267  |   +0.42 1177 |   -0.51 2269 |   +0.04 1589 |  South Alabama
1706  AJ Casey                  =  -0.09      106  |   -0.10 1753 |   +0.01 1634 |   +0.86 1513 |  Evansville
1707  Chris Uwayo Jr            =  -0.09       92  |   -0.38 2107 |   +0.29 1267 |   -1.72 1755 |  UTRGV
1708  Ryan Kalambay             =  -0.10       95  |   -0.80 2539 |   +0.70  794 |   +2.94 1298 |  St. Bonaventure
1709  Jasiah Jervis             =  -0.10      202  |   -0.69 2426 |   +0.59  898 |   +9.11  833 |  Michigan St.
1710  Jacob Beccles             =  -0.10      162  |   -0.10 1754 |   -0.00 1645 |   +2.57 1340 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Zack Davidson             =  -0.10      152  |   -0.05 1692 |   -0.05 1713 |   +1.15 1484 |  Hawaii
1712  Hamoudy Mashhour          =  -0.10      138  |   +0.17 1480 |   -0.27 1959 |  -15.44 2788 |  Oakland
1713  Jaeden Roberts            =  -0.10      158  |   +0.50 1102 |   -0.60 2360 |   -7.68 2280 |  Western Caro.
1714  Francis Chukwudebelu      =  -0.10       83  |   -0.55 2281 |   +0.45 1064 |   +2.42 1355 |  Santa Clara
1715  EJ Walker                 =  -0.10      132  |   -0.13 1790 |   +0.02 1612 |   -2.42 1826 |  Western Ky.
1716  Sash Gavalyugov           =  -0.10      227  |   +0.50 1098 |   -0.60 2365 |   +4.30 1171 |  Santa Clara
1717  Kam Burton                =  -0.10      199  |   +1.42  384 |   -1.52 3038 |   -1.90 1773 |  La Salle
1718  Madison Durr              =  -0.10      194  |   -0.07 1717 |   -0.04 1695 |  -12.80 2644 |  Monmouth
1719  Josh Jones                =  -0.10      141  |   -0.47 2207 |   +0.37 1173 |   +0.30 1570 |  North Dakota
1720  Jake DiMichele            =  -0.11      112  |   +0.27 1355 |   -0.38 2112 |   +2.11 1383 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  MJ Williams               =  -0.11      244  |   +0.99  649 |   -1.10 2805 |   -1.82 1767 |  Longwood
1722  Darius Washington III     =  -0.11      199  |   -0.63 2366 |   +0.52  978 |   -7.83 2289 |  Coastal Carolina
1723  Justin McBride            =  -0.11       88  |   +0.17 1469 |   -0.28 1979 |   +1.56 1438 |  Kentucky
1724  Christian Nitu            =  -0.11       71  |   +0.06 1580 |   -0.17 1840 |   -2.21 1807 |  McNeese
1725  Jackson Crawford          =  -0.11      254  |   +0.54 1055 |   -0.65 2409 |   -0.94 1687 |  Charleston So.
1726  Colton Watson             =  -0.11       74  |   -0.24 1935 |   +0.13 1487 |   -4.82 2009 |  Lehigh
1727  Jaylen Thompson           =  -0.11      156  |   -0.83 2574 |   +0.72  773 |   +1.54 1443 |  Pacific
1728  Kelvin Amoako             =  -0.11      176  |   -0.12 1783 |   +0.01 1630 |   -4.16 1962 |  Youngstown St.
1729  Jaden Tengan              =  -0.11      217  |   +1.23  498 |   -1.35 2951 |   -5.98 2119 |  Long Beach St.
1730  Mynor Strong              =  -0.11      281  |   -0.23 1928 |   +0.12 1500 |   -2.08 1792 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Jayden Harrington         =  -0.11       77  |   -0.79 2525 |   +0.67  821 |   -4.16 1963 |  Colgate
1732  Elijah Gertrude           =  -0.12      181  |   -0.03 1676 |   -0.09 1748 |  +10.50  731 |  Virginia
1733  Amir Danforth             =  -0.12       71  |   +1.12  564 |   -1.23 2888 |   -6.44 2156 |  North Dakota St.
1734  Duce Paschal              =  -0.12      118  |   -0.65 2384 |   +0.53  970 |   -0.39 1633 |  Indiana St.
1735  Nolan Winter              =  -0.12      195  |   +0.16 1485 |   -0.28 1976 |   +7.09  976 |  Wisconsin
1736  Ryan Mela                 =  -0.12      175  |   -0.26 1956 |   +0.14 1466 |   -1.19 1705 |  Providence
1737  Jordan Ellerbee           =  -0.12      153  |   -0.80 2547 |   +0.68  812 |   +6.70  996 |  Butler
1738  Bol Dengdit               =  -0.12      189  |   -0.11 1767 |   -0.01 1660 |   +0.37 1562 |  Hawaii
1739  Krystian Lewis            =  -0.12      312  |   +0.21 1426 |   -0.33 2047 |   +0.06 1585 |  Tulane
1740  Nate Guerengomba          =  -0.12       67  |   -0.37 2093 |   +0.25 1314 |  -10.80 2520 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Sawyer Dotson             =  -0.13      120  |   -0.52 2248 |   +0.39 1136 |  -11.05 2531 |  Lipscomb
1742  Will Occomy               =  -0.13       66  |   -1.29 2897 |   +1.16  418 |   -8.32 2331 |  Robert Morris
1743  Almar Atlason             =  -0.14      170  |   +0.07 1567 |   -0.21 1889 |   +5.85 1055 |  Miami (OH)
1744  Vuk Boskovic              =  -0.14      168  |   -0.69 2423 |   +0.55  955 |  -11.41 2565 |  Bethune-Cookman
1745  Babacar Faye              =  -0.14       70  |   -0.62 2341 |   +0.48 1033 |   +1.05 1492 |  Utah
1746  Dallis Dillard            =  -0.14      142  |   +0.25 1371 |   -0.39 2130 |   -3.36 1904 |  Temple
1747  Jose Roberto Tanchyn      =  -0.14      151  |   -0.25 1943 |   +0.11 1509 |   +4.77 1130 |  San Diego
1748  Marshal Destremau         =  -0.14       80  |   -1.04 2741 |   +0.89  618 |   -8.77 2371 |  West Ga.
1749  Malik Abdullahi           =  -0.14      176  |   -0.46 2193 |   +0.32 1236 |   -0.34 1629 |  Princeton
1750  Uriah Tenette             =  -0.15      204  |   +0.12 1519 |   -0.27 1955 |   +5.93 1051 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Zsombor Maronka           =  -0.15      119  |   +0.86  767 |   -1.01 2744 |  +11.06  687 |  St. John's (NY)
1752  Treyson Anderson          =  -0.15      143  |   +0.50 1105 |   -0.64 2400 |   +6.30 1024 |  Butler
1753  Jordan Clark              =  -0.15      176  |   -0.73 2462 |   +0.58  904 |   -8.43 2340 |  Montana
1754  David Torresani           =  -0.15       80  |   -1.81 3112 |   +1.66  197 |   +7.12  973 |  San Diego St.
1755  Tyran Mason               =  -0.15      198  |   -0.70 2443 |   +0.55  953 |   -1.20 1706 |  ETSU
1756  Mari Jordan               =  -0.15      158  |   +0.41 1196 |   -0.56 2315 |  -10.39 2489 |  Bethune-Cookman
1757  KK Robinson               =  -0.15       96  |   -0.20 1895 |   +0.05 1575 |   -5.87 2110 |  New Mexico St.
1758  Makuei Riek               =  -0.15      180  |   -0.91 2635 |   +0.75  741 |   -0.64 1661 |  Evansville
1759  Pace Prosser              =  -0.15      310  |   +0.97  668 |   -1.13 2824 |   +0.18 1577 |  Siena
1760  Kai Rogers                =  -0.16      119  |   -0.27 1981 |   +0.12 1497 |   +2.61 1334 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Declan Wucherpfennig      =  -0.16      225  |   -1.35 2940 |   +1.19  401 |   +2.26 1366 |  Fairfield
1762  Shawn Simmons II          =  -0.16       83  |   +0.18 1466 |   -0.33 2056 |   +4.92 1122 |  Houston Christian
1763  Michael Walz              =  -0.16      185  |   -0.44 2174 |   +0.28 1276 |   +4.18 1180 |  Charlotte
1764  Luke Rasmussen            =  -0.16      193  |   -0.75 2486 |   +0.59  896 |   +0.82 1516 |  Marshall
1765  Yvens Paul                =  -0.16      121  |   -0.93 2657 |   +0.77  728 |   -5.29 2049 |  Eastern Ky.
1766  Jaren Curtis              =  -0.16       64  |   +0.25 1375 |   -0.41 2153 |  -17.51 2878 |  Wagner
1767  Juan Cranford, Jr.        =  -0.16      134  |   +0.19 1452 |   -0.35 2080 |   -1.99 1780 |  Bowling Green
1768  Quentin Heady             =  -0.16      132  |   +1.10  578 |   -1.26 2906 |   -9.92 2459 |  Bethune-Cookman
1769  Jaden Jackson             =  -0.16      280  |   +0.36 1252 |   -0.52 2275 |   +1.85 1412 |  Georgia St.
1770  Mike Broxton jr           =  -0.16       99  |   +0.40 1205 |   -0.56 2317 |   -1.76 1762 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  RJ Nance                  =  -0.16      176  |   -1.06 2757 |   +0.90  614 |   -4.08 1958 |  Portland
1772  Tey Barbour               =  -0.16      239  |   +0.67  930 |   -0.83 2570 |   -5.79 2101 |  Harvard
1773  Jamal Sumlin              =  -0.17      158  |   +0.49 1110 |   -0.66 2414 |   -4.42 1981 |  Kent St.
1774  Owen Bronston, Jr.        =  -0.17      110  |   -0.00 1653 |   -0.16 1833 |   -6.59 2168 |  Cleveland St.
1775  Yohann Sissoko            =  -0.17       74  |   -0.65 2393 |   +0.48 1026 |   -5.40 2068 |  Long Beach St.
1776  Alton Hamilton IV         =  -0.17      232  |   -0.65 2392 |   +0.48 1031 |  -12.81 2646 |  Eastern Wash.
1777  Jaden Ghoreishi           =  -0.17       66  |   -1.17 2832 |   +1.00  523 |   +3.94 1206 |  Colorado St.
1778  Anthony Ruffolo           =  -0.17      301  |   +0.24 1386 |   -0.41 2159 |   -0.48 1645 |  Charleston So.
1779  KC Ibekwe                 =  -0.18      148  |   -0.92 2641 |   +0.74  756 |   -4.04 1954 |  Portland St.
1780  Jaylen Fenner             =  -0.18      250  |   -0.35 2059 |   +0.17 1431 |   +0.18 1578 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Tim Franks                =  -0.18      219  |   -0.27 1970 |   +0.09 1529 |   +0.51 1542 |  St. Thomas (MN)
1782  D'Aundre Samuels          =  -0.18      135  |   -0.20 1888 |   +0.02 1618 |   +4.65 1137 |  Houston Christian
1783  Joseph Hunter             =  -0.18      103  |   +0.18 1458 |   -0.36 2098 |  -18.61 2916 |  Southern U.
1784  Justin Bolis              =  -0.18      193  |   +0.86  773 |   -1.04 2768 |   -8.14 2316 |  Omaha
1785  Julius Halaifonua         =  -0.19      197  |   +0.31 1303 |   -0.50 2251 |  +10.07  757 |  Oklahoma St.
1786  Dace Pleasant             =  -0.19      101  |   -1.43 2973 |   +1.24  362 |   -8.57 2354 |  Omaha
1787  Freddie Dilione V         =  -0.19      178  |   -2.00 3153 |   +1.81  147 |   +6.30 1023 |  Georgia
1788  Chance Trujillo           =  -0.19      221  |   -0.49 2224 |   +0.30 1253 |   +0.02 1592 |  Hawaii
1789  Grant Best                =  -0.19      258  |   -0.34 2041 |   +0.15 1459 |   -2.93 1863 |  Air Force
1790  Pape N'Diaye              =  -0.19       97  |   -0.91 2632 |   +0.71  778 |   -4.12 1959 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Youssouf Traore           =  -0.19      137  |   +0.85  777 |   -1.04 2770 |   +5.29 1092 |  UTEP
1792  Truman Claytor IV         =  -0.20      342  |   -0.75 2487 |   +0.56  943 |   -2.04 1786 |  Ga. Southern
1793  Aleks Szymczyk            =  -0.20       76  |   -0.33 2036 |   +0.13 1477 |   -1.04 1696 |  UC Davis
1794  Logan Woods               =  -0.20      268  |   +0.67  925 |   -0.87 2606 |   -6.89 2204 |  Niagara
1795  Curtis Stinson Jr.        =  -0.20      208  |   -0.92 2642 |   +0.72  777 |   -8.29 2326 |  Cleveland St.
1796  Isaiah Langham            =  -0.20      172  |   -0.03 1677 |   -0.17 1845 |   -2.52 1836 |  Brown
1797  Ashton Reynolds           =  -0.20      125  |   -0.38 2102 |   +0.18 1416 |   -9.23 2412 |  Central Conn. St.
1798  Eternity Eguagie          =  -0.20      178  |   +0.33 1275 |   -0.54 2293 |   -0.37 1631 |  Rice
1799  Alexander Daushvili       =  -0.20      191  |   -0.71 2451 |   +0.51  996 |   -0.69 1665 |  VMI
1800  Ognjen Stankovic          =  -0.20      232  |   -0.42 2145 |   +0.21 1365 |   -5.36 2059 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Axton Perry               =  -0.21      116  |   +0.88  753 |   -1.09 2797 |   -8.12 2313 |  Southeast Mo. St.
1802  Jalen Harper              =  -0.21       87  |   +0.26 1365 |   -0.46 2219 |   +9.67  782 |  Rhode Island
1803  Trey Harris III           =  -0.21      125  |   +0.54 1056 |   -0.75 2503 |   -0.70 1666 |  Tarleton St.
1804  Amari Owens               =  -0.21       68  |   -0.05 1703 |   -0.15 1825 |   -8.33 2334 |  Eastern Ky.
1805  Alex Charlotin            =  -0.21       86  |   -0.58 2303 |   +0.37 1175 |   -3.25 1896 |  Marshall
1806  Tan Yildizoglu            =  -0.21      186  |   -0.11 1765 |   -0.10 1768 |   +0.49 1545 |  Siena
1807  Nick Jefferson            =  -0.21      219  |   +0.09 1544 |   -0.31 2009 |   -6.88 2201 |  Hofstra
1808  Aeneas Alexander          =  -0.21      154  |   -0.27 1980 |   +0.06 1562 |   +0.37 1561 |  North Texas
1809  Lucas Toukam              =  -0.21      213  |   -0.31 2018 |   +0.10 1521 |  -10.56 2504 |  Northern Ariz.
1810  Tyler Rolison             =  -0.22      249  |   +0.49 1113 |   -0.70 2463 |  -12.82 2648 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  RJ.YOUNG                  =  -0.22       70  |   -0.43 2155 |   +0.21 1366 |   -9.19 2406 |  Central Ark.
1812  Hudson Ward               =  -0.22      164  |   +0.67  931 |   -0.89 2620 |   -5.61 2089 |  Idaho
1813  Bryson Wilson             =  -0.22      112  |   -0.86 2597 |   +0.64  847 |   -8.68 2364 |  Saint Peter's
1814  Jacob Meyer               =  -0.22      275  |   -0.15 1831 |   -0.07 1727 |   +1.76 1421 |  Georgia St.
1815  Cian Medley               =  -0.22      274  |   -0.82 2568 |   +0.61  881 |   +1.46 1453 |  East Carolina
1816  Jonathan Moss             =  -0.22      105  |   -0.80 2544 |   +0.58  906 |   -0.73 1668 |  App State
1817  Tyler Mrus                =  -0.22      205  |   +0.32 1291 |   -0.54 2296 |   -3.10 1884 |  The Citadel
1818  Katrelle Harmon           =  -0.22      182  |   -0.21 1906 |   -0.01 1659 |   +3.18 1275 |  Creighton
1819  Ian Imegwu                =  -0.22       91  |   -0.10 1758 |   -0.13 1793 |   +0.02 1591 |  Cornell
1820  Kajus Kublickas           =  -0.23      208  |   -0.48 2213 |   +0.26 1303 |   -2.07 1791 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Julian Bowie              =  -0.23      138  |   +1.09  585 |   -1.31 2933 |   +5.09 1103 |  Boise St.
1822  Malik Olafioye            =  -0.23      122  |   -0.17 1860 |   -0.05 1710 |  -10.21 2479 |  Chicago St.
1823  Marin Petkov              =  -0.23       83  |   -0.65 2394 |   +0.43 1093 |   -0.97 1690 |  Ohio
1824  LJ Wells                  =  -0.23       78  |   +0.22 1408 |   -0.45 2199 |   +3.90 1211 |  Louisville
1825  Drew Harris               =  -0.23      199  |   -0.07 1729 |   -0.15 1824 |   -1.13 1700 |  Howard
1826  Isaiah Wilks              =  -0.23      125  |   -1.17 2828 |   +0.94  584 |   -9.47 2428 |  Louisiana
1827  Kosy Akametu              =  -0.23      111  |   -0.60 2330 |   +0.36 1183 |   -6.15 2137 |  Iona
1828  Osmar Garcia-Araujo       =  -0.23      114  |   -0.29 1998 |   +0.06 1568 |   -3.40 1909 |  Liberty
1829  Isaiah Buckley            =  -0.23       74  |   -0.82 2566 |   +0.59  901 |   -9.81 2450 |  N.C. Central
1830  Michael Montano           =  -0.24       76  |   -0.40 2121 |   +0.16 1436 |   -7.93 2299 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Zamoku Weluche-Ume        =  -0.24       88  |   -0.38 2097 |   +0.14 1471 |   +0.42 1553 |  Old Dominion
1832  Quinton Perkins II        =  -0.24      234  |   +0.79  827 |   -1.03 2761 |   -8.19 2319 |  Mercer
1833  Emanuel Richards          =  -0.24      153  |   -0.41 2133 |   +0.17 1428 |   +1.31 1468 |  Eastern Mich.
1834  Kavien Jones              =  -0.24       71  |   +0.19 1441 |   -0.43 2188 |  -15.27 2780 |  Tennessee St.
1835  TJ Crumble                =  -0.24       73  |   -1.04 2746 |   +0.80  703 |   -1.55 1736 |  North Texas
1836  Robert Jennings           =  -0.24      100  |   -0.68 2416 |   +0.44 1074 |   +2.73 1317 |  Maryland
1837  Abijah Franklin           =  -0.24      191  |   +0.08 1558 |   -0.32 2036 |   +3.74 1223 |  Furman
1838  Makhi Leach               =  -0.24      227  |   +1.25  486 |   -1.49 3030 |   +0.56 1532 |  Bowling Green
1839  Tyler Lundblade           =  -0.25      179  |   -1.30 2905 |   +1.05  481 |   +8.13  902 |  Tennessee
1840  Logan Duncomb             =  -0.25      232  |   +1.42  381 |   -1.67 3087 |   +9.12  832 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Kordrick Turner           =  -0.25      127  |   -0.54 2265 |   +0.29 1269 |   -7.23 2227 |  Northwestern St.
1842  Fallou Diagne             =  -0.25       77  |   +0.36 1251 |   -0.61 2373 |   -5.16 2037 |  Southern Miss.
1843  Will Mortimore            =  -0.25      109  |   +0.17 1468 |   -0.43 2174 |   -0.59 1657 |  Col. of Charleston
1844  Kareem Watson             =  -0.26      125  |   -0.37 2089 |   +0.11 1502 |  -18.55 2912 |  Wagner
1845  Oliver Spence             =  -0.26       88  |   +0.01 1636 |   -0.26 1954 |   -5.37 2060 |  Morgan St.
1846  Jovan Jester Jr.          =  -0.26      176  |   +0.20 1435 |   -0.46 2214 |   -2.57 1842 |  UC Irvine
1847  Demetrius Lilley          =  -0.26      239  |   +0.17 1467 |   -0.43 2183 |   -0.79 1674 |  Binghamton
1848  Connor Teasley            =  -0.26       80  |   +0.17 1471 |   -0.43 2184 |  -15.85 2803 |  Bethune-Cookman
1849  Ty Robinson               =  -0.26      179  |   -0.36 2079 |   +0.10 1517 |   -9.19 2407 |  Central Ark.
1850  Amari McCottry            =  -0.26      252  |   -1.42 2972 |   +1.16  411 |   +3.02 1292 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Miikka Muurinen           =  -0.26      146  |   +0.00 1643 |   -0.27 1956 |   +7.09  975 |  Arkansas
1852  Jack Daugherty            =  -0.26       83  |   -0.28 1986 |   +0.01 1624 |   -2.06 1790 |  NIU
1853  Jinup Dobuol              =  -0.26       79  |   -1.24 2864 |   +0.98  541 |  -14.84 2766 |  Monmouth
1854  Alex Constanza            =  -0.27      135  |   +0.66  938 |   -0.92 2663 |   -1.26 1710 |  Pepperdine
1855  DeShawn Gory              =  -0.27      250  |   +0.01 1627 |   -0.28 1973 |  +12.63  575 |  Oregon St.
1856  Marvin Christie III       =  -0.27       74  |   -1.07 2759 |   +0.80  707 |   -4.99 2024 |  Jacksonville St.
1857  Rollie Castineyra         =  -0.27       68  |   -1.08 2767 |   +0.80  701 |   -0.30 1622 |  Massachusetts
1858  KaiMani Murdock           =  -0.27      117  |   -1.25 2868 |   +0.98  542 |   -5.04 2030 |  Lafayette
1859  Cale Barclay              =  -0.27      150  |   +0.33 1270 |   -0.61 2370 |  -12.38 2618 |  Southern Utah
1860  Felipe Patino             =  -0.27      130  |   -0.60 2331 |   +0.33 1227 |  -13.79 2711 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Carson Johnson            =  -0.28      243  |   -0.77 2508 |   +0.50 1010 |   -7.56 2271 |  Denver
1862  Filip Borovicanin         =  -0.28      234  |   -0.86 2596 |   +0.58  910 |   +7.19  969 |  Xavier
1863  Trevor Polite             =  -0.28      146  |   +1.51  345 |   -1.79 3123 |   -2.21 1808 |  NIU
1864  Momo Nkugwa               =  -0.28      193  |   +0.85  778 |   -1.13 2826 |   -4.05 1955 |  Vermont
1865  Dennis Johnson III        =  -0.29      229  |   +0.62  975 |   -0.90 2639 |   -4.91 2017 |  Portland St.
1866  RJ Greer                  =  -0.29      140  |   +0.60  990 |   -0.89 2619 |   -3.74 1934 |  UNC Greensboro
1867  Deng Deng                 =  -0.29       75  |   -0.14 1807 |   -0.15 1816 |   -3.83 1941 |  Utah Valley
1868  Tarik Fadel Mula          =  -0.29       67  |   -0.73 2463 |   +0.44 1070 |   -3.56 1919 |  IU Indy
1869  Owen Kelly                =  -0.29      217  |   -0.53 2259 |   +0.24 1325 |   -2.39 1822 |  Lafayette
1870  Andrew Urosevic           =  -0.29       87  |   -0.34 2050 |   +0.05 1579 |   -5.19 2042 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Caleb Hollenbeck          =  -0.30      170  |   +0.71  897 |   -1.00 2739 |   +2.20 1374 |  Tennessee Tech
1872  Myles Walker              =  -0.30       96  |   -0.27 1971 |   -0.03 1681 |   +0.02 1590 |  Nevada
1873  Davis Kern                =  -0.30      172  |   +0.36 1243 |   -0.66 2415 |   +0.17 1579 |  South Dakota St.
1874  Martin Giant              =  -0.30       86  |   +0.52 1082 |   -0.82 2558 |   -6.83 2198 |  UNC Greensboro
1875  Josh Hayes                =  -0.30      122  |   -0.63 2364 |   +0.33 1223 |   -0.98 1691 |  Tarleton St.
1876  Ty Davis                  =  -0.30      179  |   +1.38  405 |   -1.68 3089 |   -1.50 1728 |  Samford
1877  LoLo Rudolph              =  -0.30       93  |   -0.08 1731 |   -0.23 1912 |   -7.81 2288 |  Montana
1878  Jaylen Colon              =  -0.30      262  |   -0.06 1713 |   -0.24 1925 |   -1.30 1715 |  App State
1879  Michael Eley              =  -0.30      158  |   -1.12 2792 |   +0.81  695 |  -18.91 2928 |  Prairie View
1880  Cole Certa                =  -0.30      278  |   +0.13 1509 |   -0.44 2189 |   +0.05 1588 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Bryce Cofield             =  -0.31      220  |   -0.46 2188 |   +0.15 1447 |   +2.05 1392 |  CSU Bakersfield
1882  Avery Thomas II           =  -0.31      171  |   -0.36 2081 |   +0.06 1569 |   +1.88 1404 |  Kennesaw St.
1883  Christian Williams        =  -0.31      182  |   +0.63  956 |   -0.94 2682 |   -0.13 1609 |  Cal St. Fullerton
1884  Peter Kramer              =  -0.31      115  |   +0.43 1175 |   -0.73 2490 |   -2.14 1800 |  Lehigh
1885  CJ Happy                  =  -0.31      104  |   -0.67 2405 |   +0.36 1190 |   -0.80 1677 |  Princeton
1886  Kaan Onat                 =  -0.31      151  |   -0.39 2114 |   +0.08 1542 |   +0.37 1560 |  UT Martin
1887  Tomas Valentiny           =  -0.31       71  |   -0.21 1905 |   -0.10 1764 |   +2.83 1310 |  Stony Brook
1888  Stefan Marjanovic         =  -0.31       72  |   -0.35 2064 |   +0.04 1591 |  -13.40 2681 |  Monmouth
1889  Jaelyn Lee                =  -0.31      108  |   -0.24 1933 |   -0.08 1735 |  -20.41 2975 |  Prairie View
1890  Anquan Boldin Jr.         =  -0.31      158  |   -0.14 1805 |   -0.18 1848 |  -12.15 2602 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Dezdrick Lindsay          =  -0.31      138  |   +0.10 1536 |   -0.41 2160 |   -4.83 2010 |  Kansas St.
1892  Jerry Ashley Jr.          =  -0.32      217  |   -0.23 1929 |   -0.08 1743 |   -6.79 2193 |  Navy
1893  Rashaad Williams          =  -0.32      171  |   -0.33 2029 |   +0.01 1627 |   -0.71 1667 |  Ga. Southern
1894  Malek Gomma               =  -0.32      125  |   -0.44 2173 |   +0.12 1493 |   +0.64 1525 |  Utah
1895  Zyree Collins             =  -0.32      213  |   -0.75 2475 |   +0.43 1091 |   -7.68 2281 |  Austin Peay
1896  Preston Vandermyde        =  -0.32      127  |   +0.06 1584 |   -0.38 2118 |  -13.98 2725 |  Utah Tech
1897  Jordan Pickett            =  -0.32      204  |   -0.51 2240 |   +0.18 1400 |   -9.00 2390 |  SIUE
1898  Mason Blazer              =  -0.33      146  |   +0.17 1484 |   -0.49 2243 |   -0.06 1601 |  FIU
1899  Roger Fabrega Urpina      =  -0.33      224  |   +0.60  993 |   -0.93 2665 |   -2.67 1850 |  Fresno St.
1900  Nate Malosa               =  -0.33      164  |   -1.54 3022 |   +1.21  385 |  -14.14 2733 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Tristan Vukotic           =  -0.33       65  |   -0.09 1749 |   -0.24 1930 |   -4.39 1980 |  Rice
1902  Cameron Grant             =  -0.34      220  |   +0.51 1096 |   -0.84 2576 |   -5.52 2081 |  UNC Greensboro
1903  Anthony Parker            =  -0.34      205  |   -0.63 2353 |   +0.29 1266 |   -5.62 2092 |  Delaware St.
1904  TJ Johnson                =  -0.34      265  |   +0.01 1635 |   -0.35 2076 |   -0.63 1660 |  VMI
1905  Aaron Clark               =  -0.34      202  |   +0.13 1511 |   -0.47 2225 |   -4.75 2005 |  Little Rock
1906  Malik Messina-Moore       =  -0.34      211  |   +0.95  692 |   -1.29 2924 |   -1.21 1707 |  Illinois St.
1907  Tayeshaun Smith           =  -0.34      102  |   -0.14 1821 |   -0.20 1871 |   -9.13 2400 |  Western Caro.
1908  Felipe Minzer             =  -0.34      181  |   -0.83 2572 |   +0.49 1019 |   -8.39 2338 |  Austin Peay
1909  Jaden Winston             =  -0.34      199  |   -0.61 2337 |   +0.27 1287 |   +3.57 1236 |  Pacific
1910  KJ Torbert                =  -0.34       86  |   +1.09  584 |   -1.43 2992 |   -3.62 1923 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Charles Johnston          =  -0.34      208  |   +1.05  606 |   -1.39 2980 |   +2.78 1313 |  Furman
1912  Levi Valdo                =  -0.34      148  |   +0.17 1475 |   -0.51 2270 |   -8.45 2343 |  UNI
1913  Jeremy Lorenz             =  -0.34      258  |   +0.32 1295 |   -0.66 2418 |   +0.60 1528 |  St. Thomas (MN)
1914  Alex Cotton               =  -0.35      207  |   -0.59 2313 |   +0.24 1328 |   -2.15 1801 |  Howard
1915  JoJo Wallace              =  -0.35      129  |   +0.55 1046 |   -0.90 2634 |   -2.71 1854 |  Sacred Heart
1916  Elliot Tulip              =  -0.35      108  |   +0.07 1571 |   -0.41 2161 |   -3.08 1882 |  Southern Miss.
1917  Cole McCormick            =  -0.35      159  |   -0.19 1877 |   -0.16 1827 |   -9.69 2439 |  Central Ark.
1918  Miguel Allen              =  -0.35       72  |   -0.26 1965 |   -0.08 1744 |   -0.85 1682 |  Charlotte
1919  Malik Ferguson            =  -0.35      145  |   -0.56 2289 |   +0.21 1367 |  -20.99 2993 |  Southern U.
1920  Saliou Niang              =  -0.35      232  |   +0.07 1564 |   -0.42 2171 |  +11.67  653 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Tate McCubbin             =  -0.35      154  |   +1.31  443 |   -1.67 3084 |   -5.49 2077 |  UNI
1922  Brandon McCreesh          =  -0.35      216  |   -0.80 2548 |   +0.45 1063 |  -12.79 2643 |  UIW
1923  Amire Robinson            =  -0.35       76  |   +0.05 1590 |   -0.41 2150 |   -5.66 2097 |  Oral Roberts
1924  Jason Singleton           =  -0.35      183  |   +0.35 1259 |   -0.70 2456 |   -5.30 2051 |  Harvard
1925  Jon Mani                  =  -0.35      193  |   -0.59 2329 |   +0.24 1326 |   -5.91 2112 |  UNC Greensboro
1926  Darius Carr               =  -0.35       70  |   -0.02 1666 |   -0.34 2059 |   -7.32 2239 |  UTRGV
1927  Kai Simpson               =  -0.36      190  |   -0.43 2168 |   +0.08 1543 |   -8.67 2361 |  Northwestern St.
1928  Jeremiah Jenkins          =  -0.36      276  |   -0.41 2143 |   +0.06 1566 |   -2.51 1835 |  Brown
1929  Ethan Simmon              =  -0.36      115  |   -1.29 2899 |   +0.94  583 |   +2.10 1387 |  Stony Brook
1930  Elías Pálsson             =  -0.36       77  |   +0.06 1576 |   -0.42 2165 |  -13.34 2672 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Taye Moore                =  -0.36      161  |   -1.11 2790 |   +0.76  740 |   -7.45 2259 |  Western Ill.
1932  Deuce Jones               =  -0.36      209  |   +0.51 1095 |   -0.86 2600 |   +1.39 1462 |  UAB
1933  Clayton Parker            =  -0.36      217  |   +1.56  317 |   -1.92 3140 |  -10.34 2485 |  Morehead St.
1934  Sean Stewart              =  -0.36       67  |   +0.21 1423 |   -0.57 2330 |   +4.87 1126 |  Oregon
1935  Stephen Williams          =  -0.36      218  |   +0.84  782 |   -1.20 2869 |   -0.34 1628 |  South Alabama
1936  Gabriel Ferreira          =  -0.36      124  |   -1.36 2947 |   +1.00  528 |   -6.55 2166 |  Radford
1937  Timotej Malovec           =  -0.36      130  |   +0.17 1470 |   -0.53 2289 |   -6.11 2135 |  Kansas St.
1938  Alessandro Perotti        =  -0.37      136  |   -0.97 2699 |   +0.61  884 |   -4.98 2022 |  USC Upstate
1939  Rashaad Davis             =  -0.37      205  |   +0.57 1022 |   -0.94 2678 |  -12.37 2615 |  Southern Utah
1940  Joe Sayler                =  -0.37      198  |   +0.19 1454 |   -0.55 2312 |   +0.38 1559 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Thomas Zorbas             =  -0.37       80  |   -0.12 1786 |   -0.24 1934 |   -7.25 2229 |  Oral Roberts
1942  Sasha Savkov              =  -0.37      206  |   -0.22 1914 |   -0.15 1819 |   +1.10 1488 |  UT Martin
1943  Justin Moore              =  -0.37      230  |   -0.64 2373 |   +0.27 1297 |   -7.14 2220 |  Hofstra
1944  Ryan Sabol                =  -0.37       72  |   -0.14 1809 |   -0.23 1916 |   +4.94 1119 |  Providence
1945  Cameron Ward              =  -0.37      146  |   +0.45 1152 |   -0.82 2560 |   +7.69  934 |  Michigan St.
1946  Desmond Bellot Jr         =  -0.37       77  |   -1.26 2875 |   +0.89  623 |   -1.60 1743 |  Fordham
1947  Jalen Kampen              =  -0.37      150  |   +0.32 1288 |   -0.70 2450 |   -5.92 2114 |  Central Mich.
1948  Justin Redmond            =  -0.37      199  |   -0.04 1687 |   -0.34 2058 |   -8.67 2363 |  West Ga.
1949  Yuto Yamanouchi-Williams  =  -0.38      120  |   -0.40 2127 |   +0.03 1607 |  -10.34 2486 |  Southern Ind.
1950  Dayton Williams           =  -0.38       77  |   -0.46 2189 |   +0.08 1533 |   -0.53 1653 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Jaden Newell              =  -0.38       87  |   +0.53 1070 |   -0.90 2638 |  -16.49 2830 |  Jacksonville
1952  Baboucarr Njie            =  -0.38      136  |   -0.79 2528 |   +0.41 1114 |   -1.82 1768 |  Temple
1953  Gavin Lowe                =  -0.38      230  |   +0.17 1474 |   -0.55 2308 |  -11.92 2597 |  Weber St.
1954  Sir Mohammed              =  -0.38       89  |   -0.51 2237 |   +0.13 1490 |   -6.71 2185 |  Penn
1955  MJ Thomas                 =  -0.38      125  |   +0.29 1331 |   -0.67 2429 |   -0.80 1676 |  UNLV
1956  Elijah Saunders           =  -0.38       98  |   -0.37 2096 |   -0.01 1654 |   -0.41 1636 |  Providence
1957  Josh Ojianwuna            =  -0.38      103  |   +0.49 1108 |   -0.88 2613 |   +4.81 1127 |  Ohio St.
1958  Rickey Bradley            =  -0.38      252  |   -0.51 2238 |   +0.12 1492 |   -0.81 1678 |  VMI
1959  Mikey Williams            =  -0.38       98  |   -1.62 3052 |   +1.24  364 |   -7.61 2275 |  Sacramento St.
1960  Christian Doerr           =  -0.38      192  |   -0.34 2049 |   -0.05 1705 |   +3.56 1237 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Elidjah Savane            =  -0.39      199  |   -1.19 2837 |   +0.80  704 |   -2.81 1859 |  Ga. Southern
1962  Brice Dessert             =  -0.39      162  |   -0.27 1974 |   -0.12 1787 |  +10.49  732 |  LSU
1963  Isaiah Abraham            =  -0.39      210  |   +0.17 1473 |   -0.56 2319 |   -2.55 1838 |  Kansas St.
1964  Antoine Arnett            =  -0.39       66  |   -0.72 2460 |   +0.33 1217 |   -4.27 1971 |  IU Indy
1965  Joshua Obiora             =  -0.39      214  |   +0.21 1417 |   -0.60 2364 |   -5.39 2064 |  Delaware St.
1966  Jeremiah Johnson          =  -0.39       86  |   -0.17 1850 |   -0.22 1911 |   -0.96 1689 |  Tulsa
1967  Chance Puryear            =  -0.39      161  |   -0.20 1885 |   -0.20 1873 |   -2.24 1811 |  Indiana St.
1968  Ray Adams                 =  -0.39      105  |   +0.42 1181 |   -0.81 2552 |   +6.18 1035 |  Seattle U
1969  Xinyi Li                  =  -0.39       68  |   -0.30 2004 |   -0.10 1759 |  -10.58 2509 |  LIU
1970  Trent Sisley              =  -0.39       99  |   +0.52 1081 |   -0.91 2649 |  +10.52  728 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Demarion Burch            =  -0.39       70  |   -0.05 1701 |   -0.34 2074 |  -10.41 2491 |  Illinois St.
1972  David Bolden              =  -0.40      354  |   -0.65 2389 |   +0.25 1306 |   -9.26 2413 |  NJIT
1973  John Squire               =  -0.40      223  |   -0.95 2675 |   +0.55  945 |   +0.41 1554 |  New Hampshire
1974  Rashaan Mbemba            =  -0.40      141  |   -0.10 1761 |   -0.29 1994 |   -1.51 1730 |  Colorado St.
1975  Caleb Jones               =  -0.40      236  |   +2.17  115 |   -2.57 3217 |   -9.13 2401 |  Queens (NC)
1976  Patrick Tivnan Jr.        =  -0.40      117  |   -0.29 1991 |   -0.11 1781 |   -1.69 1753 |  Dartmouth
1977  Binael Basil              =  -0.40       99  |   -0.80 2542 |   +0.40 1127 |  -11.66 2586 |  A&M-Corpus Christi
1978  Josiah LeGree             =  -0.40      125  |   +0.59  996 |   -1.00 2730 |   -3.52 1918 |  UTSA
1979  Yakhya Diop               =  -0.40      152  |   -0.96 2685 |   +0.56  942 |   -5.79 2102 |  Mount St. Mary's
1980  Mason Lee                 =  -0.40      189  |   +0.14 1503 |   -0.54 2298 |   -4.13 1961 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Kingston McKoy            =  -0.41      150  |   -0.96 2689 |   +0.56  939 |   -4.01 1952 |  Colgate
1982  Kaiden Bailey             =  -0.41       93  |   +0.18 1463 |   -0.59 2350 |   +8.25  900 |  Georgia Tech
1983  Gabrielius Jokubauskas    =  -0.41      129  |   +0.38 1227 |   -0.79 2532 |   -8.58 2356 |  Northern Ky.
1984  Julen Iturbe              =  -0.41      241  |   +0.10 1538 |   -0.51 2264 |   -1.31 1716 |  American
1985  Elijah Brooks             =  -0.41      131  |   -0.07 1725 |   -0.34 2067 |   -4.39 1979 |  FGCU
1986  Tristan Thompson          =  -0.41      209  |   -1.41 2967 |   +1.00  522 |   -9.84 2453 |  Coastal Carolina
1987  Stephaun Walker           =  -0.41      190  |   -0.55 2282 |   +0.14 1472 |   -0.67 1663 |  Alabama A&M
1988  Drew Steffe               =  -0.41      213  |   -0.09 1744 |   -0.32 2041 |   -9.28 2415 |  Buffalo
1989  Alec Anigbata             =  -0.42      195  |   -1.26 2877 |   +0.85  665 |   -0.05 1600 |  Utah
1990  Jacob Taylor              =  -0.42      268  |   -0.91 2636 |   +0.49 1024 |   -1.48 1727 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Jared Taylor              =  -0.42      137  |   -1.63 3053 |   +1.20  394 |   -9.40 2420 |  Nicholls
1992  Cam McDaniels             =  -0.42      158  |   +0.03 1609 |   -0.46 2213 |   +6.08 1045 |  UTEP
1993  Jalen Lyn                 =  -0.43      158  |   -0.02 1664 |   -0.41 2154 |   -6.18 2138 |  Little Rock
1994  Tim Hall Jr.              =  -0.43      113  |   -0.90 2626 |   +0.47 1040 |   -9.46 2427 |  West Florida
1995  O'Marion Harvey           =  -0.43       99  |   +0.35 1253 |   -0.78 2529 |  -12.98 2657 |  Monmouth
1996  Jordyn Buchanan           =  -0.43      137  |   -0.45 2182 |   +0.02 1622 |   -1.17 1704 |  East Carolina
1997  Trey Brown                =  -0.43      170  |   -1.51 3012 |   +1.08  468 |  -10.39 2488 |  N.C. Central
1998  Amar Hot                  =  -0.43      101  |   +0.45 1150 |   -0.89 2618 |  -11.52 2573 |  East Texas A&M
1999  Gabe Cupps                =  -0.44      194  |   -0.06 1709 |   -0.37 2108 |   +2.24 1368 |  UIC
2000  Zaxton King               =  -0.44       94  |   -0.59 2314 |   +0.15 1454 |   -2.59 1844 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Will Lovings-Watts        =  -0.44      234  |   +0.77  840 |   -1.21 2872 |  -11.17 2544 |  Chicago St.
2002  Justin Johnson            =  -0.44      207  |   -0.93 2649 |   +0.49 1020 |   -8.33 2333 |  LIU
2003  Niko Bundalo              =  -0.44      117  |   -0.61 2334 |   +0.17 1422 |   -3.47 1916 |  UT Arlington
2004  JaVar Daniel              =  -0.44       68  |   -0.47 2206 |   +0.04 1592 |   -4.70 1998 |  Tarleton St.
2005  Elijah Garner             =  -0.44      168  |   -0.04 1690 |   -0.39 2137 |   -8.86 2380 |  Idaho St.
2006  Jovani Ruff               =  -0.44      115  |   -1.00 2719 |   +0.57  925 |   +2.06 1390 |  California
2007  Isaac Dye                 =  -0.44      174  |   +0.52 1073 |   -0.96 2696 |   -3.77 1935 |  Abilene Christian
2008  Quinn Costello            =  -0.44      209  |   +0.48 1126 |   -0.91 2653 |   +1.14 1486 |  Michigan
2009  Filip Brankovic           =  -0.44       90  |   -0.77 2507 |   +0.33 1214 |   +3.99 1198 |  High Point
2010  Peyton Heiss              =  -0.44      158  |   -0.68 2419 |   +0.24 1327 |   -1.79 1764 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Ethan Marten-Coney        =  -0.45       67  |   -0.52 2255 |   +0.08 1540 |  -14.80 2765 |  Bucknell
2012  Emondrek Erkins-Ford      =  -0.45      136  |   -0.00 1652 |   -0.44 2198 |   -3.85 1943 |  Western Ky.
2013  Dylan Bordon              =  -0.45      272  |   -0.69 2433 |   +0.24 1318 |   +0.43 1552 |  San Francisco
2014  DJ Hubbard                =  -0.45      243  |   -0.68 2412 |   +0.23 1341 |   -2.04 1788 |  Charleston So.
2015  Edir Ortiz                =  -0.45      146  |   +0.21 1421 |   -0.66 2419 |   -2.56 1841 |  Purdue Fort Wayne
2016  Kam Martin                =  -0.45      193  |   -0.56 2287 |   +0.10 1512 |   -8.10 2311 |  Denver
2017  Trey Campbell             =  -0.45      239  |   -0.50 2228 |   +0.04 1589 |   -0.00 1597 |  Utah
2018  Brandon Rechsteiner       =  -0.45      262  |   -0.01 1659 |   -0.44 2196 |   -3.80 1938 |  Kansas St.
2019  Christian Green           =  -0.46      137  |   -0.71 2453 |   +0.25 1308 |   -2.69 1852 |  SFA
2020  Cameron Elwer             =  -0.46      156  |   +0.75  857 |   -1.21 2874 |   +3.48 1241 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Josiah Lawson             =  -0.46      151  |   -0.32 2024 |   -0.14 1807 |   -0.58 1656 |  Howard
2022  Samuel Dada               =  -0.46      109  |   +0.71  895 |   -1.17 2853 |   -9.05 2396 |  Western Caro.
2023  Jeremiah Quigley          =  -0.46      292  |   -0.38 2110 |   -0.08 1737 |   -2.11 1795 |  Binghamton
2024  Camarion Bead             =  -0.46       75  |   -0.22 1919 |   -0.24 1927 |  -13.34 2673 |  Central Ark.
2025  Rodrigo Farias            =  -0.46      127  |   -0.35 2070 |   -0.11 1779 |   -6.96 2210 |  West Florida
2026  Huascar Cuevas            =  -0.47       66  |   -0.94 2661 |   +0.47 1042 |   -2.46 1832 |  FIU
2027  Kerrington Kiel           =  -0.47      223  |   +0.25 1372 |   -0.72 2479 |   -5.87 2111 |  Troy
2028  Ruey Ruey                 =  -0.47      189  |   -0.25 1949 |   -0.21 1895 |   -7.19 2223 |  Niagara
2029  Aiden Disu                =  -0.47      171  |   -1.05 2750 |   +0.58  908 |   -3.04 1876 |  Iona
2030  Nehemiah Reedus           =  -0.47      107  |   -0.88 2611 |   +0.41 1116 |   -9.75 2441 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  David Thomas              =  -0.47      250  |   +0.43 1176 |   -0.89 2631 |   +1.57 1437 |  Georgia St.
2032  Joshua Osayanrhion        =  -0.47       68  |   -0.15 1835 |   -0.32 2028 |  -13.60 2699 |  Queens (NC)
2033  Jacobe Whitted            =  -0.47      103  |   -0.10 1755 |   -0.38 2113 |  -11.60 2578 |  North Ala.
2034  Noah Williams             =  -0.48      158  |   -1.48 2998 |   +1.00  526 |   -4.57 1991 |  Bradley
2035  Gio Sanford               =  -0.48      126  |   -0.62 2343 |   +0.14 1468 |  -13.18 2666 |  Southeastern La.
2036  Aidan Losiewicz           =  -0.48       97  |   -0.14 1811 |   -0.34 2064 |   -9.46 2426 |  New Haven
2037  Ogbe Uagboe               =  -0.48      124  |   -0.17 1855 |   -0.31 2015 |   -7.30 2238 |  Cleveland St.
2038  Alier Maluk               =  -0.48       78  |   -0.38 2108 |   -0.09 1758 |   -6.66 2180 |  McNeese
2039  Cutter Sisk               =  -0.48      157  |   +0.37 1235 |   -0.85 2581 |   -7.61 2276 |  Wofford
2040  Josiah Dotzler            =  -0.48      248  |   +0.42 1185 |   -0.90 2635 |   -1.21 1708 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Drew Haffner              =  -0.48       99  |   +0.28 1345 |   -0.76 2511 |   -5.61 2090 |  Abilene Christian
2042  Deshaun Jackson Jr.       =  -0.48      205  |   -0.69 2422 |   +0.20 1376 |   -5.85 2109 |  South Carolina St.
2043  Max Langenfeld            =  -0.49      230  |   +0.37 1228 |   -0.86 2596 |   -3.23 1894 |  Evansville
2044  Jayden Cooper             =  -0.49      140  |   -1.46 2988 |   +0.97  548 |   -5.14 2036 |  ETSU
2045  Roddy Gayle Jr.           =  -0.49      196  |   -0.29 1997 |   -0.20 1882 |   -0.41 1638 |  Michigan
2046  Justin Burns              =  -0.49      126  |   -0.43 2167 |   -0.06 1718 |   +0.54 1533 |  Drake
2047  Jasraj Gill               =  -0.49      225  |   -0.13 1794 |   -0.36 2093 |   -3.27 1897 |  Lafayette
2048  Osiris Grady              =  -0.49      140  |   -0.63 2365 |   +0.14 1469 |   -9.41 2421 |  Sacramento St.
2049  Anthony Gause             =  -0.49       86  |   -0.13 1800 |   -0.36 2092 |  -22.94 3062 |  Prairie View
2050  Nikola Janicic            =  -0.49      110  |   -0.21 1897 |   -0.29 1991 |   -0.81 1679 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Nasir Mann                =  -0.49      312  |   +1.76  240 |   -2.26 3197 |   -7.48 2261 |  Queens (NC)
2052  Alexander Lesburt Jr.     =  -0.50      241  |   -0.41 2132 |   -0.09 1753 |   -4.20 1966 |  Merrimack
2053  James Morrow              =  -0.50      121  |   -0.16 1845 |   -0.33 2053 |  -13.42 2683 |  Jacksonville
2054  Darryl Simmons II         =  -0.50       87  |   -0.18 1862 |   -0.32 2043 |   +3.24 1268 |  Villanova
2055  Randall Pettus II         =  -0.50      244  |   -0.27 1968 |   -0.24 1923 |   -6.10 2134 |  Elon
2056  Nes Emeneke               =  -0.51      107  |   -0.74 2472 |   +0.24 1331 |   -4.89 2015 |  UC Irvine
2057  Matheo Coffi              =  -0.51      267  |   -0.38 2099 |   -0.13 1795 |   -8.70 2366 |  NJIT
2058  Alex Kazanecki            =  -0.51       84  |   -0.33 2035 |   -0.18 1852 |   -6.21 2139 |  Delaware
2059  Andy Sigiscar             =  -0.51      129  |   -0.75 2489 |   +0.24 1320 |   +1.24 1475 |  LMU (CA)
2060  Ali Diouf                 =  -0.51       84  |   +0.25 1376 |   -0.76 2512 |   -8.99 2389 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Khani Rooths              =  -0.52      173  |   -0.78 2522 |   +0.27 1298 |   +3.05 1286 |  Oklahoma
2062  TJ Coulter                =  -0.52      104  |   +0.18 1459 |   -0.70 2451 |   +3.14 1279 |  Nevada
2063  Jordan Brathwaite         =  -0.52      238  |   -0.63 2357 |   +0.11 1505 |   -6.03 2126 |  Yale
2064  Eze Wali                  =  -0.52      183  |   -0.21 1904 |   -0.31 2011 |   -7.54 2269 |  West Florida
2065  David Simon               =  -0.52      119  |   -0.23 1926 |   -0.29 1987 |  -13.53 2694 |  West Ga.
2066  Teshaun Steele            =  -0.52      237  |   -1.31 2911 |   +0.79  714 |   -6.61 2171 |  New Haven
2067  Justin Menard             =  -0.52      201  |   +0.19 1448 |   -0.71 2472 |   -0.29 1621 |  Colorado St.
2068  Damone King               =  -0.52      158  |   -0.70 2442 |   +0.18 1413 |   -6.80 2195 |  Eastern Ky.
2069  Kilian Brockhoff          =  -0.52       91  |   -0.22 1912 |   -0.30 2006 |   -3.00 1873 |  Eastern Mich.
2070  Abdou Toure               =  -0.52       91  |   -0.07 1715 |   -0.46 2211 |   +7.17  970 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Jordyn Kee                =  -0.52       92  |   -0.79 2533 |   +0.27 1291 |   -6.55 2165 |  Radford
2072  Shamiere Green            =  -0.53      202  |   -0.92 2640 |   +0.39 1147 |   -7.13 2219 |  Lindenwood
2073  Hassan Washington         =  -0.53      106  |   -0.78 2523 |   +0.25 1310 |   -6.76 2190 |  Grambling
2074  Aidan Hadaway             =  -0.53      101  |   -1.35 2937 |   +0.81  694 |  -11.11 2538 |  Green Bay
2075  Luke Susko                =  -0.53      146  |   +0.41 1195 |   -0.94 2679 |   -0.79 1675 |  Southern Ill.
2076  Demari Williams           =  -0.54       74  |   +0.20 1431 |   -0.74 2495 |   -3.95 1949 |  UTSA
2077  Jordan Blair              =  -0.54       70  |   -0.59 2328 |   +0.06 1571 |   -7.45 2258 |  Missouri St.
2078  Jadin Collins-Roberts     =  -0.54      205  |   -0.77 2509 |   +0.24 1334 |   -2.15 1802 |  Marist
2079  Kota Suttle Jr.           =  -0.54      109  |   -0.55 2280 |   +0.01 1625 |   -2.84 1861 |  UNLV
2080  Mason Jones               =  -0.54      181  |   -0.94 2665 |   +0.40 1124 |   -9.49 2430 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Erik Taylor               =  -0.54      137  |   +0.17 1477 |   -0.71 2470 |  -10.01 2463 |  Presbyterian
2082  Liam McChesney            =  -0.54      160  |   +0.53 1063 |   -1.07 2792 |   -6.77 2191 |  Manhattan
2083  Bryson Wheatfall          =  -0.55       80  |   -0.88 2617 |   +0.34 1212 |  -12.48 2624 |  A&M-Corpus Christi
2084  Seth Amunrud              =  -0.55       73  |   -0.88 2613 |   +0.33 1228 |   -4.38 1978 |  Montana St.
2085  Jaylan Ouwinga            =  -0.55      254  |   -0.78 2521 |   +0.23 1339 |   -3.29 1900 |  Toledo
2086  Zoumana Traore            =  -0.55      196  |   -2.21 3178 |   +1.66  198 |   -7.05 2214 |  New Haven
2087  Kedrick Curtis            =  -0.55      178  |   +1.84  207 |   -2.39 3207 |   -4.79 2007 |  Sacred Heart
2088  Adam Oumiddoch            =  -0.55      112  |   +0.41 1197 |   -0.96 2695 |   +4.38 1163 |  Villanova
2089  Donovan Oday              =  -0.56      265  |   +0.96  678 |   -1.52 3036 |   -4.73 2003 |  Troy
2090  Nick Coval                =  -0.56       96  |   -1.31 2916 |   +0.75  742 |   +3.32 1257 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Kwame Evans Jr.           =  -0.56      176  |   -1.01 2723 |   +0.45 1067 |   +1.82 1416 |  Villanova
2092  Isaiah Coleman            =  -0.56      159  |   +0.57 1021 |   -1.13 2831 |   -0.43 1640 |  UTSA
2093  Trey Boyd III             =  -0.56       80  |   -0.52 2254 |   -0.04 1694 |  -12.45 2623 |  Hofstra
2094  Aaron Gutman              =  -0.56      189  |   -0.56 2288 |   -0.00 1651 |   -4.84 2011 |  Evansville
2095  Luke Hunger               =  -0.56      162  |   +0.82  804 |   -1.38 2978 |   +3.65 1229 |  Boston College
2096  Tyler Kropp               =  -0.56      161  |   -1.03 2738 |   +0.47 1045 |   -4.95 2020 |  Washington St.
2097  Jaiun Simon               =  -0.57       94  |   -0.63 2363 |   +0.07 1552 |   +3.45 1246 |  Dayton
2098  Farouk Muntari            =  -0.57       84  |   -1.53 3018 |   +0.96  564 |   -5.35 2058 |  Delaware St.
2099  Brock Vice                =  -0.57      177  |   +0.68  921 |   -1.25 2895 |   -5.65 2095 |  Kansas St.
2100  Neo Avdalas               =  -0.57      100  |   -0.14 1819 |   -0.43 2177 |   +2.32 1362 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  DaCory Porter             =  -0.57       64  |   +0.25 1373 |   -0.82 2562 |   -2.12 1797 |  Eastern Mich.
2102  Daniel Rouzan             =  -0.57      137  |   +0.22 1411 |   -0.79 2535 |  -14.19 2737 |  Bethune-Cookman
2103  Rashund Washington Jr     =  -0.57      221  |   -0.23 1932 |   -0.34 2069 |   +2.16 1377 |  UIC
2104  Adante’ Holiman           =  -0.58      193  |   +0.53 1064 |   -1.11 2813 |   +3.67 1228 |  Old Dominion
2105  Luca Ace-Nasteski         =  -0.58      125  |   -0.69 2428 |   +0.11 1504 |   -8.00 2302 |  Harvard
2106  Isaiah Manning            =  -0.58      135  |   -0.68 2420 |   +0.11 1508 |   -8.55 2353 |  Western Caro.
2107  Thomas Batties II         =  -0.58      254  |   -1.37 2950 |   +0.79  713 |   -6.62 2173 |  Harvard
2108  Ryan Agarwal              =  -0.58      192  |   -0.70 2446 |   +0.13 1489 |   -1.03 1695 |  Loyola Chicago
2109  Luka Skoric               =  -0.58      107  |   -0.71 2447 |   +0.13 1486 |   +3.00 1293 |  San Diego St.
2110  Demar Burton              =  -0.59       94  |   -0.07 1716 |   -0.52 2278 |  -24.87 3110 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  PHOENIX.WOODSON           =  -0.59       82  |   -0.19 1872 |   -0.40 2146 |   -7.41 2253 |  New Mexico St.
2112  Parker Seithel            =  -0.59       79  |   -0.67 2409 |   +0.09 1531 |  -11.64 2583 |  Lindenwood
2113  Sebastian Robinson        =  -0.59      117  |   +0.90  739 |   -1.49 3029 |  -12.23 2605 |  A&M-Corpus Christi
2114  Kayden Allen              =  -0.59      116  |   -0.06 1712 |   -0.52 2282 |   +2.58 1338 |  Georgia Tech
2115  Yaniel Rivera             =  -0.59      176  |   -0.83 2576 |   +0.25 1317 |   -5.46 2072 |  Abilene Christian
2116  Nas Hart                  =  -0.59      179  |   -0.38 2105 |   -0.21 1891 |   -3.58 1922 |  Quinnipiac
2117  Jameel Brown              =  -0.59      116  |   -1.31 2915 |   +0.72  772 |   -3.85 1942 |  Delaware
2118  Fredy-Salam Sylla         =  -0.59      160  |   -0.43 2158 |   -0.17 1837 |   -9.46 2424 |  Southern Ind.
2119  Jace Posey                =  -0.60      185  |   +0.54 1059 |   -1.14 2834 |   -5.46 2073 |  UTRGV
2120  Landon Williams           =  -0.60      174  |   -0.05 1693 |   -0.55 2311 |   -6.22 2140 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Bennett Basich            =  -0.60      137  |   -0.97 2695 |   +0.37 1176 |   -3.20 1892 |  NIU
2122  Da'Mori Lytch             =  -0.60      137  |   +0.01 1638 |   -0.61 2368 |   -3.65 1927 |  App State
2123  Spence Wewe               =  -0.60      117  |   -0.33 2037 |   -0.27 1960 |   -9.27 2414 |  Hofstra
2124  Bryan Ndjonga             =  -0.60      172  |   -0.51 2239 |   -0.10 1760 |   +0.67 1523 |  Stony Brook
2125  Jordan Stiemke            =  -0.60      279  |   +0.21 1422 |   -0.81 2553 |   -4.33 1976 |  Jacksonville St.
2126  Jordan Gabriel            =  -0.61      158  |   -0.28 1985 |   -0.33 2051 |   -2.76 1856 |  Marist
2127  Eddrin Bronson            =  -0.61      174  |   -0.53 2256 |   -0.09 1751 |   -2.28 1815 |  The Citadel
2128  Kenyata Carbon            =  -0.61      115  |   +0.30 1319 |   -0.91 2648 |   -8.33 2336 |  Morehead St.
2129  Novak Manojlovic          =  -0.62      118  |   -0.58 2310 |   -0.03 1688 |   -9.80 2449 |  Manhattan
2130  Stevie Elam               =  -0.62      154  |   +0.18 1465 |   -0.79 2538 |   +3.42 1248 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Najimi George             =  -0.62       82  |   -0.35 2061 |   -0.27 1957 |   -5.04 2029 |  Samford
2132  Cole Kirouac              =  -0.62      107  |   -0.79 2530 |   +0.17 1423 |   +2.65 1327 |  Georgia Tech
2133  Noah Treadwell            =  -0.62      172  |   -0.75 2480 |   +0.13 1482 |   -7.42 2255 |  South Carolina St.
2134  Connor Dow                =  -0.62       87  |   -0.02 1663 |   -0.61 2371 |   -7.41 2252 |  Oral Roberts
2135  Jalik Dunkley             =  -0.62      177  |   -0.04 1688 |   -0.58 2345 |  -12.38 2617 |  Robert Morris
2136  Zion Stanford             =  -0.62      266  |   -0.51 2243 |   -0.11 1782 |   +2.41 1357 |  Towson
2137  Chase Cormier             =  -0.62      176  |   -0.29 1999 |   -0.33 2055 |   -5.51 2079 |  The Citadel
2138  Timo George               =  -0.62      187  |   -0.34 2043 |   -0.29 1988 |   -6.49 2160 |  Portland
2139  Brendan Martin            =  -0.62       67  |   -0.94 2670 |   +0.32 1238 |   -7.20 2225 |  Air Force
2140  Kjay Bradley              =  -0.63      227  |   -0.46 2187 |   -0.17 1836 |   +1.22 1477 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Troy Henderson            =  -0.63      100  |   -0.38 2098 |   -0.25 1938 |   +3.21 1270 |  Tennessee
2142  AJ Abrams                 =  -0.63      134  |   -0.36 2077 |   -0.27 1963 |  -22.68 3055 |  Mississippi Val.
2143  Austin Ball               =  -0.63      125  |   -0.74 2466 |   +0.11 1511 |   -7.96 2300 |  Eastern Ky.
2144  Jamari Piercy             =  -0.63      144  |   -1.84 3121 |   +1.21  390 |  -18.70 2918 |  Coppin St.
2145  David Simonovic           =  -0.63      191  |   +0.20 1438 |   -0.83 2568 |   -4.48 1987 |  Drexel
2146  PJ Farmer                 =  -0.63      133  |   +1.02  631 |   -1.65 3077 |   -9.86 2454 |  Southeast Mo. St.
2147  Manasseh Stackhouse       =  -0.63      159  |   +0.29 1332 |   -0.92 2664 |   -3.00 1872 |  IU Indy
2148  Bradyn Hubbard            =  -0.63      148  |   +0.63  962 |   -1.26 2905 |   -6.32 2149 |  Little Rock
2149  Jack Riley                =  -0.64      278  |   -0.21 1903 |   -0.43 2173 |   -8.57 2355 |  Western Ill.
2150  Christian Jones           =  -0.64      133  |   -0.43 2161 |   -0.21 1890 |   -7.53 2268 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Lucas Hobin               =  -0.64      242  |   +0.72  880 |   -1.37 2965 |   -3.82 1940 |  Air Force
2152  Alec Squires              =  -0.64      107  |   -0.19 1873 |   -0.46 2209 |   -1.74 1760 |  South Dakota St.
2153  Alex Godley               =  -0.64      171  |   +0.64  949 |   -1.29 2925 |   -9.87 2455 |  West Florida
2154  Brannon Martinsen         =  -0.64       89  |   -1.02 2734 |   +0.38 1169 |   +1.75 1422 |  San Diego
2155  Caden Harris              =  -0.65      106  |   -0.10 1759 |   -0.55 2301 |  -15.46 2790 |  North Ala.
2156  Duran Parish              =  -0.65       67  |   -1.27 2878 |   +0.62  868 |  -24.01 3087 |  Southern U.
2157  Ethan Potter              =  -0.65      215  |   -0.41 2134 |   -0.24 1929 |  -13.71 2708 |  Utah Tech
2158  Isaiah Kalala             =  -0.65       78  |   -1.09 2775 |   +0.43 1084 |   -7.74 2284 |  Longwood
2159  Eric Mejia                =  -0.66       68  |   -0.56 2285 |   -0.10 1765 |   -5.32 2055 |  Fairfield
2160  Bradey Henige             =  -0.66      196  |   +0.95  694 |   -1.60 3061 |   -5.31 2052 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Quinn Gibson              =  -0.66      168  |   +0.86  772 |   -1.51 3035 |   -1.38 1720 |  Cornell
2162  Afan Trnka                =  -0.66      204  |   -0.69 2429 |   +0.03 1605 |   -9.80 2448 |  Southern Ind.
2163  Victor Valdes             =  -0.66      183  |   +0.05 1594 |   -0.71 2467 |   +3.80 1216 |  Georgia Tech
2164  Torrey Brooks Jr          =  -0.66      141  |   -0.42 2154 |   -0.24 1926 |  -12.50 2625 |  Monmouth
2165  Josiah Sabino             =  -0.66      268  |   -0.17 1847 |   -0.50 2247 |   -6.86 2200 |  Manhattan
2166  Isaac Taveras             =  -0.66      255  |   -2.06 3161 |   +1.39  285 |   -3.91 1948 |  Southern Miss.
2167  Jamarion Batemon          =  -0.67      193  |   -0.35 2058 |   -0.32 2027 |   +8.09  904 |  Iowa St.
2168  Trey Lewis                =  -0.67      174  |   -0.03 1675 |   -0.64 2392 |  -11.21 2550 |  Ball St.
2169  Jae'Coby Osborne          =  -0.67      214  |   -0.68 2418 |   +0.01 1626 |   -7.11 2217 |  New Mexico St.
2170  Dragos Lungu              =  -0.67      226  |   +0.29 1330 |   -0.96 2699 |   -4.45 1985 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Kaiden Myers              =  -0.67       74  |   -0.30 2006 |   -0.37 2107 |   -6.01 2122 |  Rice
2172  Jonathan Sanderson        =  -0.67      140  |   -0.22 1915 |   -0.45 2204 |   +2.57 1341 |  Notre Dame
2173  Matthew Hampton           =  -0.67      254  |   -0.25 1947 |   -0.42 2169 |   +0.53 1536 |  Chattanooga
2174  Travis Perry              =  -0.68      110  |   -0.41 2135 |   -0.26 1952 |   +2.67 1326 |  Dayton
2175  Terry Coner Jr.           =  -0.68      246  |   +0.29 1323 |   -0.97 2704 |   -4.06 1956 |  California Baptist
2176  Evan Haywood              =  -0.68      210  |   +0.44 1165 |   -1.12 2817 |   -2.44 1829 |  Pepperdine
2177  Jack Smiley               =  -0.68      236  |   -0.36 2072 |   -0.32 2040 |   -3.37 1907 |  Belmont
2178  Armonii Benjamin          =  -0.68       78  |   -0.63 2359 |   -0.05 1711 |  -26.15 3135 |  Southern U.
2179  Pharrel Payne             =  -0.69      230  |   -0.05 1694 |   -0.64 2399 |   +1.02 1497 |  Maryland
2180  Edouard Benoit            =  -0.69      180  |   +0.54 1060 |   -1.23 2885 |   -3.66 1928 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Ryan Tolliver             =  -0.69      125  |   -0.73 2461 |   +0.03 1596 |  -12.16 2603 |  Northern Ky.
2182  Lincoln Goodwin           =  -0.69      191  |   +1.18  524 |   -1.87 3135 |   +0.92 1507 |  Kansas City
2183  Andrew Alia               =  -0.69      217  |   +0.33 1277 |   -1.03 2757 |   -2.13 1799 |  Drake
2184  AJ Rodriguez              =  -0.69      129  |   -0.88 2609 |   +0.18 1406 |  -21.73 3020 |  Wagner
2185  Raúl Villar               =  -0.70      212  |   -0.04 1686 |   -0.66 2413 |   -7.02 2213 |  Elon
2186  Aidan Able                =  -0.70      258  |   -0.70 2445 |   +0.01 1635 |  -10.85 2524 |  UMBC
2187  Kyle Marshall             =  -0.70      117  |   -0.67 2406 |   -0.03 1682 |  -15.39 2784 |  Bucknell
2188  Lohan Stephane Djiya      =  -0.70      124  |   -0.83 2571 |   +0.13 1480 |  -16.75 2847 |  Chicago St.
2189  Robbie Long III           =  -0.70      127  |   -0.75 2478 |   +0.05 1576 |  -11.38 2563 |  Loyola Maryland
2190  Jaiden Haynes             =  -0.70      268  |   -0.54 2268 |   -0.16 1832 |   -6.08 2133 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  McCaden Adams             =  -0.70      232  |   -0.03 1679 |   -0.67 2423 |   -6.81 2196 |  Long Beach St.
2192  Sano Rutatika             =  -0.70      171  |   +0.42 1178 |   -1.13 2822 |   -9.34 2419 |  West Florida
2193  Sam Donald                =  -0.70      299  |   +0.47 1131 |   -1.17 2855 |   -9.80 2447 |  Bellarmine
2194  Noah Pagotto              =  -0.71      249  |   -0.31 2015 |   -0.39 2138 |   -7.53 2267 |  Northern Ky.
2195  Kenyon Goodin             =  -0.71      266  |   -0.92 2645 |   +0.22 1357 |  -10.07 2467 |  Bellarmine
2196  Ethan Griffin             =  -0.71      111  |   -0.85 2593 |   +0.15 1462 |  -24.10 3089 |  Alcorn
2197  Chad Moodie               =  -0.71      185  |   -0.16 1838 |   -0.55 2305 |   -2.99 1870 |  App State
2198  Maksim Brnovic            =  -0.71      119  |   +0.06 1582 |   -0.76 2513 |   +6.18 1037 |  Arizona
2199  Trevor Best               =  -0.71      228  |   -0.67 2404 |   -0.04 1701 |   +0.01 1593 |  East Carolina
2200  Zion Sensley              =  -0.71      257  |   -0.20 1886 |   -0.51 2262 |   +1.85 1413 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Cam Ryans                 =  -0.71      149  |   -0.12 1777 |   -0.59 2351 |  -10.46 2496 |  Austin Peay
2202  Jordi Rodriguez-Stegemeij =  -0.71       71  |   -0.44 2170 |   -0.27 1967 |   -1.73 1756 |  Charlotte
2203  Zack Parks                =  -0.71      188  |   -0.42 2153 |   -0.29 1992 |   -3.47 1915 |  North Dakota
2204  Ty Tabales                =  -0.71      155  |   -0.63 2367 |   -0.08 1741 |   -5.92 2115 |  Bryant
2205  Oliver Kullamäe           =  -0.71      116  |   +0.14 1505 |   -0.85 2582 |   -0.32 1624 |  San Jose St.
2206  Amari Jedkins             =  -0.71       71  |   -0.53 2260 |   -0.18 1856 |  -10.83 2521 |  Montana
2207  Junseok Yeo               =  -0.71      225  |   -1.75 3095 |   +1.04  497 |   +6.78  990 |  Seattle U
2208  Trevor Roe                =  -0.72      281  |   -0.65 2387 |   -0.07 1728 |   -9.41 2422 |  Le Moyne
2209  Jacob Furphy              =  -0.72       94  |   +0.09 1549 |   -0.80 2545 |   +0.22 1573 |  Boston College
2210  Aidan Braccia             =  -0.72       85  |   -0.29 1992 |   -0.43 2180 |   -2.97 1869 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Isaiah Carroll            =  -0.72       78  |   -0.62 2348 |   -0.10 1761 |   -8.18 2318 |  Penn
2212  Ralfs Rudusans            =  -0.72      100  |   -0.90 2622 |   +0.18 1410 |   -7.22 2226 |  Lehigh
2213  Adrame Diongue            =  -0.72      112  |   -0.68 2415 |   -0.04 1696 |  -10.05 2465 |  New Mexico St.
2214  Clayton Jewell            =  -0.72       93  |   -0.48 2215 |   -0.24 1921 |  -13.94 2722 |  Southeast Mo. St.
2215  Justin Houser             =  -0.72      134  |   -0.05 1695 |   -0.67 2432 |   -6.83 2197 |  FGCU
2216  Tim Walker                =  -0.72      158  |   -1.15 2820 |   +0.43 1085 |   -8.14 2314 |  New Haven
2217  Joey Hart                 =  -0.72       66  |   -0.53 2258 |   -0.19 1864 |  -17.18 2868 |  Ball St.
2218  Hassan Koureissi          =  -0.72      160  |   -1.27 2883 |   +0.54  960 |   -0.52 1649 |  Fordham
2219  Cbo Newton                =  -0.72      103  |   -0.15 1833 |   -0.57 2333 |   -7.28 2236 |  Tennessee Tech
2220  Mathis Courbon            =  -0.73      101  |   -0.99 2713 |   +0.26 1300 |   +5.87 1054 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Jayden Williams           =  -0.73      176  |   -0.26 1957 |   -0.47 2222 |   -4.22 1968 |  Ga. Southern
2222  Anthony Thompson          =  -0.73      171  |   -0.63 2360 |   -0.10 1763 |   +5.51 1079 |  Ohio St.
2223  Ben Brown                 =  -0.73      126  |   -0.97 2700 |   +0.24 1322 |   -1.59 1742 |  Dartmouth
2224  Colby Garland             =  -0.73      220  |   -0.56 2286 |   -0.17 1844 |   +1.49 1449 |  Georgia Tech
2225  Rashawn Inglemon          =  -0.73      255  |   +0.97  670 |   -1.70 3095 |   -4.59 1992 |  Campbell
2226  Josiah Johnson            =  -0.73      148  |   -1.05 2754 |   +0.33 1233 |   -4.87 2012 |  UC Irvine
2227  Samuel Obenjo             =  -0.73      180  |   -1.05 2747 |   +0.31 1240 |  -14.26 2741 |  Robert Morris
2228  Ray Cuevas                =  -0.73      182  |   -2.02 3159 |   +1.29  336 |   -5.18 2038 |  Brown
2229  Jalen Haynes              =  -0.73      100  |   -0.76 2495 |   +0.03 1609 |   +0.35 1565 |  Dayton
2230  Leif Moeller              =  -0.74      224  |   -0.59 2320 |   -0.15 1815 |   +3.22 1269 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  T'Johnn Brown             =  -0.74       66  |   -0.55 2278 |   -0.19 1865 |  -12.19 2604 |  UTRGV
2232  Jaxon Richardson          =  -0.74      138  |   +0.17 1481 |   -0.91 2645 |   -0.26 1619 |  Alabama
2233  Julius Clark              =  -0.74       87  |   -0.96 2690 |   +0.22 1352 |  -14.39 2751 |  North Ala.
2234  Eli Wilborn               =  -0.74      119  |   -1.12 2798 |   +0.38 1154 |   -6.73 2188 |  Merrimack
2235  Evan Mahaffey             =  -0.74      202  |   -1.28 2889 |   +0.54  966 |   +3.15 1277 |  Akron
2236  Samuel Mbingazo           =  -0.74      100  |   -0.13 1795 |   -0.61 2376 |  -16.54 2834 |  Jacksonville
2237  Dusan Eric                =  -0.74       77  |   -0.85 2591 |   +0.11 1507 |  -10.75 2517 |  Manhattan
2238  Bo Aldridge               =  -0.74      171  |   +0.01 1637 |   -0.75 2505 |  -10.11 2471 |  East Texas A&M
2239  Bukky Oboye               =  -0.74      139  |   +0.38 1216 |   -1.13 2823 |   +2.40 1359 |  Auburn
2240  Jacob Zhu                 =  -0.75      123  |   +0.49 1114 |   -1.23 2889 |  -10.16 2476 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  DJ Shine                  =  -0.75      231  |   -0.41 2139 |   -0.33 2050 |   -8.07 2306 |  West Florida
2242  Dalton Scantlebury        =  -0.75      102  |   -0.21 1900 |   -0.54 2295 |   -5.51 2078 |  Penn
2243  Mambourou Mara            =  -0.75      139  |   -0.28 1988 |   -0.47 2221 |   +3.18 1274 |  Houston Christian
2244  Mason Blackwood           =  -0.75       77  |   -0.47 2199 |   -0.28 1971 |   -3.05 1877 |  St. Bonaventure
2245  Ryan Curry                =  -0.75      283  |   -0.38 2101 |   -0.37 2099 |   -5.19 2039 |  Army West Point
2246  Christian Henry           =  -0.75      144  |   -0.65 2386 |   -0.10 1766 |   -6.72 2186 |  Kent St.
2247  Kevin Kearney             =  -0.75      117  |   -0.13 1791 |   -0.62 2385 |  -11.27 2555 |  Manhattan
2248  Japhet Moupadele          =  -0.75      146  |   -0.69 2436 |   -0.06 1714 |   -8.53 2351 |  Youngstown St.
2249  Rickey Ballard            =  -0.75      198  |   +0.53 1062 |   -1.28 2918 |   -8.76 2370 |  Queens (NC)
2250  Amar Amkou                =  -0.75      104  |   -1.28 2891 |   +0.53  975 |   -7.20 2224 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Jackson Paveletzke        =  -0.76      232  |   +0.18 1456 |   -0.94 2681 |   +0.26 1572 |  Ohio
2252  Aleix Sempere             =  -0.76      128  |   -0.74 2468 |   -0.02 1673 |   -9.09 2398 |  West Ga.
2253  Anthony Smith lll         =  -0.76      263  |   +1.41  389 |   -2.17 3186 |   -7.63 2278 |  Winthrop
2254  Colt Langdon              =  -0.76       87  |   -0.49 2216 |   -0.28 1970 |   -2.78 1857 |  Marshall
2255  Alex Harper               =  -0.77      140  |   +0.00 1642 |   -0.77 2521 |   -4.36 1977 |  Charleston So.
2256  Lucius Gibson-Savadel     =  -0.77      196  |   -0.95 2672 |   +0.18 1405 |  -19.97 2964 |  UMES
2257  Dhani Miller              =  -0.77      158  |   -0.92 2648 |   +0.16 1443 |   -6.53 2162 |  Kent St.
2258  Cameron Love              =  -0.77       78  |   +0.20 1428 |   -0.97 2707 |   -3.63 1925 |  Kansas City
2259  Joven Dulay               =  -0.77       87  |   +0.98  658 |   -1.75 3107 |  -12.75 2639 |  Idaho St.
2260  Trevor Frank              =  -0.77       67  |   -0.90 2625 |   +0.13 1485 |  -13.70 2705 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Gasper Skorjanc           =  -0.77      194  |   -1.76 3097 |   +0.99  538 |   -9.49 2431 |  East Texas A&M
2262  Trey Patterson            =  -0.78      164  |   -0.96 2686 |   +0.18 1404 |  -11.53 2574 |  Saint Peter's
2263  Brandin Cummings          =  -0.78      118  |   +0.20 1439 |   -0.97 2708 |   -3.90 1947 |  Memphis
2264  Daniil Glazkov            =  -0.78       97  |   -1.13 2803 |   +0.35 1192 |   -8.31 2330 |  Vermont
2265  Ore Odutayo               =  -0.78      224  |   -0.49 2227 |   -0.28 1983 |   -4.65 1995 |  Iona
2266  Jotham Nweke              =  -0.78       97  |   -0.13 1792 |   -0.65 2410 |   +0.60 1529 |  Old Dominion
2267  Abdou Yadd                =  -0.78       69  |   +0.26 1368 |   -1.04 2766 |  -11.91 2596 |  Sacred Heart
2268  Charles Barnes            =  -0.78      146  |   -0.09 1740 |   -0.70 2449 |   -7.76 2286 |  UNC Greensboro
2269  Ty-Laur Johnson           =  -0.79      142  |   -0.59 2318 |   -0.20 1880 |  -17.49 2877 |  Tennessee St.
2270  Isaac Ondekane            =  -0.79      141  |   +0.21 1419 |   -1.00 2736 |  -12.57 2629 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Keyon Kensie Jr.          =  -0.79       81  |   -0.21 1901 |   -0.58 2344 |   -3.81 1939 |  Nevada
2272  JJ Kelly                  =  -0.79      181  |   -0.47 2202 |   -0.32 2029 |   -2.16 1803 |  UTSA
2273  Qadir Martin              =  -0.80       99  |   -0.29 1995 |   -0.51 2261 |   -4.43 1983 |  Fairfield
2274  Matthew Zobrist           =  -0.80      103  |   -0.22 1911 |   -0.58 2340 |   -7.46 2260 |  Belmont
2275  Samson Reilly             =  -0.80      154  |   +1.28  461 |   -2.08 3173 |   -7.37 2246 |  Sacred Heart
2276  Justin Payne              =  -0.80       91  |   -0.62 2342 |   -0.18 1855 |  -15.77 2799 |  Morehead St.
2277  Xavier Booker             =  -0.80      115  |   -0.41 2137 |   -0.39 2123 |   +3.70 1225 |  UCLA
2278  Jyi Dawkins               =  -0.81       91  |   -0.11 1772 |   -0.69 2446 |  -10.69 2514 |  Wofford
2279  Mooda Gittens             =  -0.81       70  |   +0.86  766 |   -1.67 3088 |  -12.90 2653 |  Sacred Heart
2280  Deuce Drake               =  -0.81       99  |   +0.38 1217 |   -1.20 2864 |   -6.63 2175 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Tuscan Onuoha             =  -0.81       70  |   -0.88 2612 |   +0.06 1557 |  -23.39 3074 |  Florida A&M
2282  Dayton Forsythe           =  -0.82       86  |   -0.71 2450 |   -0.10 1769 |   -0.08 1604 |  Oklahoma
2283  Leandro Gysel             =  -0.82      207  |   -1.26 2873 |   +0.44 1075 |  -10.42 2492 |  Le Moyne
2284  Gustav Knudsen            =  -0.82      305  |   -1.36 2949 |   +0.54  959 |   -0.52 1650 |  San Francisco
2285  ND Okafor                 =  -0.82      130  |   -1.32 2920 |   +0.50 1006 |   +0.94 1502 |  Mississippi St.
2286  Chace Watley              =  -0.82      274  |   +0.40 1199 |   -1.22 2881 |   -7.41 2254 |  Wofford
2287  Ace Talbert               =  -0.82      142  |   -0.74 2467 |   -0.08 1742 |  -14.05 2727 |  Gardner-Webb
2288  Melvin Bell Jr.           =  -0.82      259  |   +0.32 1289 |   -1.15 2842 |   -7.38 2249 |  North Dakota St.
2289  Evan Morton               =  -0.83      159  |   +0.09 1550 |   -0.91 2652 |  -12.86 2651 |  UMBC
2290  Chase DeGraffenried       =  -0.83      139  |   -0.59 2319 |   -0.24 1928 |  -13.10 2663 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Anderson Diaz             =  -0.83      141  |   -0.22 1909 |   -0.61 2379 |   -1.75 1761 |  Alabama
2292  Cameron Hiatt             =  -0.83      177  |   -0.03 1673 |   -0.80 2542 |   -7.13 2218 |  Dartmouth
2293  Karon Boyd                =  -0.83      274  |   -0.41 2131 |   -0.42 2170 |   -8.55 2352 |  Mercer
2294  Cheick Sylla              =  -0.83       75  |   -0.48 2209 |   -0.36 2090 |   -4.27 1970 |  Massachusetts
2295  Lionel Larvadain          =  -0.83      102  |   -1.23 2862 |   +0.40 1126 |  -23.86 3082 |  Southern U.
2296  Kameron Tinsley           =  -0.83      204  |   -0.09 1739 |   -0.75 2502 |   -2.68 1851 |  IU Indy
2297  Gus Etchison              =  -0.84      201  |   +0.16 1492 |   -0.99 2725 |   -3.63 1924 |  IU Indy
2298  Duor Duor                 =  -0.84      127  |   -0.95 2681 |   +0.12 1501 |  -11.64 2582 |  N.C. Central
2299  Lureon Walker             =  -0.84       66  |   -0.64 2371 |   -0.20 1884 |  -18.83 2925 |  Monmouth
2300  Ethan Sage                =  -0.84      126  |   +0.05 1592 |   -0.89 2621 |   -4.99 2023 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Jalen StClair             =  -0.84      111  |   -0.54 2266 |   -0.30 2003 |   -7.28 2234 |  Delaware St.
2302  Max Garcia-Plata          =  -0.84       95  |   -0.65 2382 |   -0.20 1874 |  -18.05 2898 |  UIW
2303  Kaidon Rayfield           =  -0.84      130  |   -1.05 2748 |   +0.20 1374 |  -12.60 2632 |  Northern Colo.
2304  Jack Collins              =  -0.84      225  |   -1.01 2724 |   +0.16 1435 |  -14.21 2738 |  Monmouth
2305  Ndewedo Newbury           =  -0.85      132  |   -1.44 2976 |   +0.59  902 |   -1.06 1697 |  San Francisco
2306  Jeremiah Evans            =  -0.85       78  |   -0.93 2653 |   +0.08 1546 |  -16.35 2825 |  Louisiana
2307  Davis Molnar              =  -0.85       70  |   -1.73 3086 |   +0.88  629 |   -2.33 1820 |  Furman
2308  Yoav Vitlem               =  -0.86      252  |   -1.74 3091 |   +0.89  625 |   -0.98 1692 |  San Francisco
2309  Pedro Santos              =  -0.86      129  |   -0.63 2368 |   -0.22 1908 |   -9.94 2461 |  UAlbany
2310  Desmond Williams          =  -0.86       70  |   -0.12 1780 |   -0.74 2494 |   -5.31 2053 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Nic Codie                 =  -0.86       96  |   -1.68 3073 |   +0.82  681 |   +0.40 1556 |  SMU
2312  Akbar Waheed III          =  -0.86       70  |   -1.09 2778 |   +0.23 1344 |   -1.74 1758 |  St. Bonaventure
2313  Karmani Gregory           =  -0.86      237  |   -0.79 2531 |   -0.07 1730 |   -2.70 1853 |  Indiana St.
2314  Mike White                =  -0.86      136  |   -0.11 1771 |   -0.75 2504 |  -18.73 2922 |  ULM
2315  Cristian Sanon            =  -0.86      168  |   -0.72 2456 |   -0.15 1812 |  -11.47 2569 |  N.C. Central
2316  Deke Thompson             =  -0.86      183  |   -1.16 2827 |   +0.30 1258 |  -11.57 2576 |  Omaha
2317  Brady Shoulders           =  -0.87      248  |   +0.20 1437 |   -1.07 2787 |   -9.89 2457 |  Mercer
2318  Colby Duggan              =  -0.87      174  |   -0.88 2616 |   +0.01 1629 |   +4.14 1183 |  Boston College
2319  Marcus Whitlock           =  -0.87      168  |   +0.42 1182 |   -1.29 2926 |   -4.43 1982 |  Middle Tenn.
2320  All Wright                =  -0.87      243  |   +0.06 1578 |   -0.93 2668 |   +1.24 1474 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Steele Venters            =  -0.88      183  |   +0.28 1340 |   -1.16 2847 |   +1.73 1423 |  Washington
2322  Ebenezer Ogoh             =  -0.88       72  |   -0.26 1952 |   -0.62 2387 |  -21.78 3021 |  UMES
2323  Jamar Livingston          =  -0.88      104  |   -1.11 2789 |   +0.23 1342 |  -10.40 2490 |  Youngstown St.
2324  Dom Aekins                =  -0.88      228  |   -0.54 2263 |   -0.35 2079 |   -6.63 2176 |  Youngstown St.
2325  Jaylen Curry              =  -0.89      222  |   -0.81 2557 |   -0.07 1734 |   +4.88 1124 |  Virginia Tech
2326  Kai McGrew                =  -0.89       68  |   -0.95 2671 |   +0.06 1560 |  -14.71 2761 |  Ball St.
2327  Will Davies               =  -0.89      300  |   +1.07  595 |   -1.96 3154 |   -3.64 1926 |  Vermont
2328  Robert Davis Jr.          =  -0.89      197  |   +0.50 1104 |   -1.38 2976 |   -8.80 2377 |  Troy
2329  Thomas Ndong              =  -0.89       89  |   -0.37 2086 |   -0.52 2280 |   +3.29 1263 |  Saint Mary's (CA)
2330  Alfredo Addesa            =  -0.89       77  |   -0.46 2190 |   -0.43 2176 |  -10.63 2512 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Jaxson Whitaker           =  -0.89      198  |   +1.19  519 |   -2.08 3175 |   -8.22 2322 |  Central Mich.
2332  Carey Booth               =  -0.89      265  |   +0.28 1339 |   -1.17 2857 |   -0.75 1669 |  Colorado St.
2333  Javion Guy-King           =  -0.89       86  |   -0.97 2701 |   +0.08 1537 |  -10.66 2513 |  Ball St.
2334  Jaylin Craine             =  -0.89       85  |   -1.31 2912 |   +0.42 1109 |  -26.77 3144 |  Alcorn
2335  Markus Pastorcic-Straun   =  -0.90      122  |   +0.11 1528 |   -1.01 2748 |   -5.47 2075 |  IU Indy
2336  Ross Candelino            =  -0.90      266  |   +0.52 1080 |   -1.42 2986 |   -5.06 2032 |  Fresno St.
2337  Elijah Hayeems            =  -0.90       84  |   -1.28 2888 |   +0.38 1163 |   -6.35 2151 |  Bryant
2338  Jayden Hastings           =  -0.90       72  |   -0.75 2479 |   -0.15 1820 |   -1.14 1701 |  Cincinnati
2339  Steven Reynolds III       =  -0.90      141  |   -0.88 2610 |   -0.02 1677 |   -7.67 2279 |  California Baptist
2340  Derek Edmond              =  -0.90      260  |   -0.99 2712 |   +0.08 1534 |   -6.62 2172 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Samuele Miccoli           =  -0.91      240  |   -0.65 2383 |   -0.26 1951 |   -8.69 2365 |  Niagara
2342  Mason Watkins             =  -0.91      222  |   -1.77 3099 |   +0.86  651 |  -10.60 2511 |  North Florida
2343  Leopold Levillain         =  -0.91       67  |   -0.84 2582 |   -0.07 1732 |  -13.24 2668 |  New Mexico St.
2344  Bencao Vungo              =  -0.91      277  |   -0.58 2306 |   -0.33 2054 |  -18.36 2907 |  Texas Southern
2345  Nicholas Errica           =  -0.91       72  |   -0.68 2413 |   -0.23 1917 |  -11.58 2577 |  Charleston So.
2346  Louis Bond                =  -0.91      300  |   +0.54 1054 |   -1.46 3009 |   -3.97 1950 |  Northeastern
2347  Xavier Shegog             =  -0.92       76  |   -1.38 2953 |   +0.46 1052 |  -17.20 2870 |  West Ga.
2348  Riley Massey              =  -0.92      271  |   -0.17 1859 |   -0.75 2501 |   -7.36 2245 |  North Dakota St.
2349  EJ Mosley                 =  -0.92      188  |   -0.13 1802 |   -0.79 2533 |   -2.23 1810 |  Purdue Fort Wayne
2350  Evan Ramsey               =  -0.92      134  |   -0.20 1891 |   -0.72 2482 |  -11.23 2553 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Aiden Derkack             =  -0.92      259  |   -0.51 2236 |   -0.42 2167 |   +3.94 1207 |  Dayton
2352  Etienne Strothers         =  -0.93      157  |   -0.90 2630 |   -0.03 1679 |  -13.47 2688 |  Hampton
2353  Tamaje Izuagbe            =  -0.93      123  |   +0.13 1508 |   -1.06 2784 |   -2.95 1868 |  Purdue Fort Wayne
2354  Azmar Abdullah            =  -0.93      237  |   -0.82 2562 |   -0.12 1783 |   -1.83 1769 |  Boston U.
2355  Clem Edomwonyin           =  -0.93      125  |   -0.49 2225 |   -0.44 2194 |   -8.30 2329 |  Drexel
2356  Davee Flowers             =  -0.93      144  |   +0.04 1601 |   -0.97 2709 |  -13.50 2689 |  Western Ill.
2357  Amani Lyles               =  -0.93       95  |   -0.72 2457 |   -0.22 1899 |   +2.09 1389 |  Cincinnati
2358  Veniamin Abosi            =  -0.93      150  |   -1.85 3125 |   +0.91  601 |   -1.61 1745 |  UC Davis
2359  Derek Goodman             =  -0.93      212  |   +0.26 1363 |   -1.19 2863 |  -11.17 2545 |  Mercer
2360  Justas Stonkus            =  -0.94      197  |   -0.20 1894 |   -0.73 2492 |   -5.25 2046 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Jacob Huggins             =  -0.94      143  |   -0.05 1696 |   -0.89 2630 |   -4.02 1953 |  Princeton
2362  Tyler Thompson            =  -0.94      169  |   -0.93 2660 |   -0.01 1655 |  -11.20 2549 |  Montana
2363  Izaiah Day                =  -0.95      101  |   +0.76  855 |   -1.71 3097 |  -16.84 2851 |  Morehead St.
2364  Ethan Greenberg           =  -0.95      134  |   +0.39 1212 |   -1.34 2946 |   -8.33 2335 |  Air Force
2365  William Kassi             =  -0.95      106  |   +0.52 1071 |   -1.48 3021 |  -22.25 3038 |  Oakland
2366  Samu Adler                =  -0.96      166  |   -2.01 3157 |   +1.05  484 |   +4.35 1166 |  Butler
2367  Davis Bynum               =  -0.96      113  |   -0.59 2325 |   -0.37 2100 |  -22.38 3045 |  Prairie View
2368  Ebo Wilson                =  -0.96       70  |   -0.72 2459 |   -0.24 1932 |  -23.00 3064 |  Jackson St.
2369  Owen Larson               =  -0.96      262  |   -0.90 2629 |   -0.06 1721 |   -1.42 1722 |  Drake
2370  AJ Dixon                  =  -0.96       69  |   -0.66 2399 |   -0.30 2007 |  -10.44 2494 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Thiago Sucatzky           =  -0.96      165  |   -0.04 1689 |   -0.92 2658 |  -19.73 2956 |  Stetson
2372  Patrick McDonough         =  -0.96       76  |   -0.49 2223 |   -0.47 2227 |   -8.48 2345 |  Army West Point
2373  Regimantas Ciunys         =  -0.97       70  |   -0.81 2553 |   -0.16 1828 |  -21.28 3002 |  UMBC
2374  De'Undrae Perteete        =  -0.97      119  |   -1.58 3040 |   +0.61  874 |   -7.90 2296 |  UC Riverside
2375  Makai Kvamme              =  -0.97      292  |   +0.10 1535 |   -1.07 2791 |   -8.64 2360 |  Western Ill.
2376  Zach Howell               =  -0.97      221  |   +0.67  932 |   -1.64 3074 |   -2.04 1785 |  Bowling Green
2377  Josh Ibukunoluwa          =  -0.97       77  |   -1.30 2906 |   +0.33 1229 |   -9.58 2436 |  Bradley
2378  Junior Sileu              =  -0.98       78  |   -1.21 2850 |   +0.24 1329 |  -16.99 2859 |  Nicholls
2379  Hunter Te Ratana          =  -0.98      156  |   -1.04 2745 |   +0.06 1559 |  -16.94 2856 |  Mercyhurst
2380  Mac Wrecke                =  -0.98       81  |   -1.84 3123 |   +0.87  643 |  -15.99 2808 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Nathan Kirk               =  -0.98       83  |   -0.17 1861 |   -0.80 2543 |   -8.71 2367 |  Iona
2382  Adrian Petkovic           =  -0.98       80  |   -1.10 2783 |   +0.12 1491 |   -8.48 2344 |  Drexel
2383  Corey Caulker             =  -0.98      197  |   -0.75 2474 |   -0.23 1918 |   -2.03 1784 |  FIU
2384  Sentinel Moore            =  -0.98      152  |   -0.05 1700 |   -0.93 2670 |   -6.77 2192 |  Campbell
2385  Xander Alarie             =  -0.98      109  |   -1.82 3116 |   +0.84  670 |   -4.81 2008 |  Bradley
2386  Ben Ndour                 =  -0.99      156  |   -1.45 2982 |   +0.47 1046 |  -19.73 2954 |  Florida A&M
2387  Julius King, Jr.          =  -0.99       70  |   -0.11 1770 |   -0.87 2609 |  -14.38 2750 |  West Florida
2388  Darius Kane               =  -0.99      155  |   -0.08 1734 |   -0.91 2644 |  -13.51 2691 |  N.C. Central
2389  Abdou Khadre Kébé         =  -0.99      225  |   -0.42 2149 |   -0.57 2328 |   -9.23 2411 |  Mount St. Mary's
2390  Vukasin Todorovic         =  -0.99       70  |   -0.91 2633 |   -0.08 1739 |  -15.40 2785 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Josh Smith                =  -0.99      120  |   -0.47 2196 |   -0.52 2281 |   -2.43 1827 |  Duquesne
2392  Makhai Valentine          =  -0.99      185  |   -0.88 2614 |   -0.11 1774 |   +5.17 1099 |  George Mason
2393  Jaevian Alston            =  -0.99       81  |   -0.67 2408 |   -0.32 2037 |  -15.77 2798 |  Coastal Carolina
2394  Kellen Hampton            =  -0.99       80  |   -0.46 2192 |   -0.53 2290 |   -7.38 2248 |  Hawaii
2395  Isaiah Rogers             =  -1.00      129  |   -0.76 2493 |   -0.24 1924 |   +2.78 1314 |  Stanford
2396  Zach Matulu               =  -1.00      177  |   -0.13 1797 |   -0.87 2602 |   -6.79 2194 |  UAlbany
2397  Makhi Myles               =  -1.00       99  |   +0.55 1040 |   -1.56 3048 |  -20.89 2986 |  Stetson
2398  Abdoulaye Fall            =  -1.01      185  |   -1.84 3122 |   +0.83  673 |   -7.32 2240 |  UAlbany
2399  Ryan Bewley               =  -1.01      125  |   -0.71 2452 |   -0.30 1998 |  -14.36 2747 |  LIU
2400  Noah Amenhauser           =  -1.01      156  |   +0.29 1329 |   -1.30 2932 |   -9.31 2418 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  U-Mier Graham             =  -1.01      251  |   -0.84 2585 |   -0.17 1838 |   -6.37 2153 |  UAlbany
2402  Max Iversen               =  -1.01      306  |   +0.77  845 |   -1.77 3115 |   -7.28 2235 |  North Dakota St.
2403  Caleb Walker              =  -1.01      266  |   +0.48 1125 |   -1.49 3027 |   -5.20 2043 |  Air Force
2404  AJ Patterson              =  -1.01      115  |   -0.39 2113 |   -0.62 2388 |  -10.21 2478 |  Air Force
2405  Cameron Williams          =  -1.02       90  |   +0.21 1420 |   -1.23 2883 |  -11.11 2537 |  Kent St.
2406  Landyn Colyer             =  -1.02      169  |   -1.17 2829 |   +0.15 1458 |   -5.44 2071 |  Middle Tenn.
2407  Jake Blackburn            =  -1.02      108  |   -0.59 2326 |   -0.43 2175 |   -6.73 2187 |  Binghamton
2408  Mike Price                =  -1.02      267  |   +0.33 1280 |   -1.35 2954 |  -14.18 2736 |  Chicago St.
2409  Jordan Cain               =  -1.02       95  |   -1.40 2964 |   +0.38 1157 |  -11.14 2540 |  Western Ill.
2410  Ian Smikle                =  -1.02      116  |   +0.08 1560 |   -1.10 2806 |  -12.27 2607 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Tom Beattie               =  -1.02      156  |   +0.50 1099 |   -1.52 3039 |   -5.29 2050 |  UC San Diego
2412  Ryder Bradley             =  -1.02      235  |   -0.17 1849 |   -0.86 2593 |  -17.98 2896 |  Oakland
2413  Lance Carr                =  -1.03      202  |   -1.39 2959 |   +0.36 1181 |  -18.37 2908 |  ULM
2414  Liam Koelsch              =  -1.03      111  |   -0.07 1723 |   -0.96 2693 |   -9.54 2433 |  Northeastern
2415  Carmelo Adkins            =  -1.03      246  |   -0.69 2437 |   -0.33 2057 |   -3.77 1936 |  Rice
2416  Fidel Rotta               =  -1.03      182  |   -0.32 2026 |   -0.71 2468 |  -10.56 2505 |  Niagara
2417  Sebastian Hartmann        =  -1.03      166  |   -0.43 2160 |   -0.61 2369 |   -4.56 1989 |  Kansas City
2418  Cameron Wallace           =  -1.03      218  |   -0.18 1868 |   -0.86 2585 |   -5.62 2091 |  Southern Miss.
2419  Noah Otshudi              =  -1.03      307  |   -1.11 2787 |   +0.08 1547 |   +0.39 1557 |  Marshall
2420  T.J. Caldwell             =  -1.04      171  |   +0.25 1378 |   -1.29 2922 |   -2.40 1824 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Macarhy Morris            =  -1.04      235  |   -0.32 2025 |   -0.72 2476 |  -11.34 2559 |  Idaho St.
2422  Jeremiah Kwarteng         =  -1.04      162  |   -1.07 2764 |   +0.03 1597 |   -7.87 2292 |  Morgan St.
2423  Treysen Eaglestaff        =  -1.04      172  |   +0.43 1168 |   -1.47 3018 |   -6.07 2131 |  UC San Diego
2424  Elijah Perkins            =  -1.04      114  |   -1.21 2851 |   +0.17 1424 |  -12.56 2627 |  Saint Peter's
2425  Dayan Nessah              =  -1.04      172  |   -1.02 2730 |   -0.02 1674 |   -2.06 1789 |  Loyola Chicago
2426  Tate Laczkowski           =  -1.04      195  |   -0.56 2291 |   -0.48 2235 |   -7.60 2274 |  Army West Point
2427  Tarris Bouie              =  -1.04      100  |   -0.76 2492 |   -0.28 1982 |   -2.02 1783 |  Alabama
2428  Taj Glover                =  -1.04       69  |   -0.86 2598 |   -0.19 1862 |  -15.02 2770 |  Sacramento St.
2429  Daylon Dickerson          =  -1.04      174  |   -0.41 2129 |   -0.64 2394 |  -10.17 2477 |  West Florida
2430  Cam Gillus                =  -1.04      276  |   -1.64 3060 |   +0.59  893 |   -2.32 1816 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Isaiah Brown              =  -1.05       90  |   +0.10 1540 |   -1.15 2840 |  -16.53 2833 |  North Florida
2432  Kyle Grill                =  -1.05      124  |   -1.02 2735 |   -0.02 1678 |   -4.90 2016 |  Bradley
2433  Kam Sanders               =  -1.05      275  |   +0.73  875 |   -1.78 3119 |   -5.48 2076 |  Air Force
2434  Jacob Hudson              =  -1.05       76  |   -1.32 2924 |   +0.27 1296 |  -28.57 3159 |  Gardner-Webb
2435  Peyton White              =  -1.05      172  |   -0.21 1908 |   -0.84 2574 |   +1.21 1478 |  Nevada
2436  Jaylen Jones              =  -1.06      162  |   +0.32 1298 |   -1.37 2971 |  -14.38 2749 |  Bethune-Cookman
2437  Zion Wilburn              =  -1.06       73  |   -0.33 2027 |   -0.73 2488 |   -4.94 2019 |  Georgia St.
2438  Grant Chamberlain         =  -1.06       74  |   -0.09 1743 |   -0.97 2702 |  -24.67 3102 |  ULM
2439  DJ Daniel                 =  -1.06       91  |   -0.50 2229 |   -0.56 2324 |  -14.94 2769 |  Gardner-Webb
2440  Jaquan Johnson            =  -1.06      149  |   -0.45 2178 |   -0.61 2377 |   +2.71 1320 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Caden Diggs               =  -1.06       99  |   -0.07 1728 |   -0.99 2720 |  -11.62 2580 |  Troy
2442  Jael Martin               =  -1.06      167  |   -0.28 1984 |   -0.78 2530 |   -6.60 2169 |  CSUN
2443  Clayton Everett, Jr       =  -1.06       73  |   -0.62 2350 |   -0.44 2192 |  -14.29 2744 |  South Carolina St.
2444  Lenni Kunzewitsch         =  -1.07      150  |   +1.03  613 |   -2.10 3176 |   -3.79 1937 |  South Alabama
2445  Bryson Cokley             =  -1.07      218  |   +0.06 1587 |   -1.12 2820 |   -7.51 2265 |  Elon
2446  Timeo Pons                =  -1.07      150  |   +0.33 1272 |   -1.40 2982 |   -7.59 2273 |  Abilene Christian
2447  Jayden Thomas             =  -1.07      121  |   +0.62  976 |   -1.69 3090 |  -17.81 2889 |  UIW
2448  Brennan Miller            =  -1.07      174  |   -0.14 1804 |   -0.94 2674 |  -11.19 2547 |  SIUE
2449  Victor Yimga Moukouri     =  -1.07      101  |   -0.17 1857 |   -0.90 2636 |   -9.54 2434 |  Abilene Christian
2450  Mikkel Tyne               =  -1.07      166  |   -0.43 2163 |   -0.64 2402 |  -10.49 2498 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Josh Scott                =  -1.07      182  |   -0.76 2494 |   -0.31 2026 |  -11.88 2592 |  Lipscomb
2452  MJ Russell                =  -1.08      145  |   -0.69 2430 |   -0.39 2124 |   -4.74 2004 |  SFA
2453  Max Gaspa                 =  -1.08      164  |   -1.01 2727 |   -0.07 1725 |   -4.89 2014 |  Bradley
2454  BB.WASHINGTON             =  -1.08       85  |   +0.37 1239 |   -1.45 3007 |   -9.56 2435 |  FGCU
2455  Matt Mbole                =  -1.08       78  |   -1.14 2808 |   +0.06 1567 |   -5.65 2094 |  UAB
2456  Ozgur Cengiz              =  -1.09      111  |   -0.58 2307 |   -0.50 2255 |   -5.40 2067 |  Stony Brook
2457  Will Shortt               =  -1.09      144  |   -0.77 2503 |   -0.32 2034 |  -12.77 2640 |  Northern Ky.
2458  Tyler McKinley            =  -1.09      100  |   -1.02 2731 |   -0.07 1726 |   -3.15 1887 |  Charlotte
2459  Darius Livingston         =  -1.09      257  |   -0.92 2644 |   -0.17 1839 |  -13.51 2690 |  Robert Morris
2460  Ousmane Ndour             =  -1.09      132  |   -0.41 2141 |   -0.68 2433 |   -6.70 2183 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Ziyade Ndancky            =  -1.10      186  |   -0.65 2381 |   -0.45 2202 |  -18.09 2900 |  ULM
2462  Frank Oguche              =  -1.10      158  |   -0.06 1706 |   -1.04 2765 |   -2.32 1818 |  Charlotte
2463  Jonny Jordan Jr.          =  -1.10      178  |   -0.96 2691 |   -0.13 1799 |  -11.47 2568 |  Omaha
2464  Aaron Womack III          =  -1.10      145  |   -0.83 2573 |   -0.27 1958 |  -16.60 2839 |  Milwaukee
2465  Antonio Shannon           =  -1.10      182  |   +0.12 1520 |   -1.22 2880 |   -9.15 2402 |  Grambling
2466  Cameron Brown             =  -1.10      104  |   -0.34 2045 |   -0.77 2514 |  -13.42 2684 |  Little Rock
2467  Danilo Jovanovich         =  -1.11      261  |   -0.12 1776 |   -0.99 2722 |  -15.14 2779 |  Milwaukee
2468  Kevin de Kovachich        =  -1.11       82  |   -1.13 2801 |   +0.02 1615 |   -8.78 2373 |  Middle Tenn.
2469  Jaylen Peterson           =  -1.11      226  |   -0.08 1732 |   -1.04 2764 |  -12.41 2621 |  Presbyterian
2470  SIMMMARTEN.SAADI          =  -1.12       93  |   +0.08 1554 |   -1.20 2867 |  -17.87 2891 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Jahki Howard              =  -1.12      178  |   +0.65  943 |   -1.77 3113 |   -9.22 2409 |  LIU
2472  Leo Ricketts              =  -1.12      191  |   -0.58 2308 |   -0.54 2294 |  -15.04 2772 |  Loyola Maryland
2473  Trevor Manhertz           =  -1.12      116  |   -0.17 1854 |   -0.95 2687 |   +6.72  994 |  Indiana
2474  Mohamed Diakite           =  -1.12      221  |   +0.07 1562 |   -1.20 2865 |  -10.31 2483 |  East Texas A&M
2475  Tayeshawn Cunningham-Pemb =  -1.12      163  |   -0.44 2171 |   -0.69 2441 |   -6.63 2174 |  Quinnipiac
2476  Tiernan Stynes            =  -1.13      163  |   +0.24 1385 |   -1.37 2970 |   -3.19 1891 |  Cal St. Fullerton
2477  Mason Nicholson           =  -1.13      101  |   -0.24 1934 |   -0.89 2629 |   -5.40 2066 |  Georgia St.
2478  Robert Hinton             =  -1.13      247  |   -0.14 1803 |   -1.00 2731 |   -8.09 2309 |  Harvard
2479  Gage Howard               =  -1.13      123  |   -0.80 2540 |   -0.34 2061 |  -15.68 2793 |  Loyola Maryland
2480  Caleb Zhu                 =  -1.13      132  |   -1.13 2805 |   -0.00 1643 |   -8.94 2386 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Ahmad Henderson II        =  -1.13      155  |   -1.53 3020 |   +0.40 1130 |   -0.78 1673 |  UIC
2482  Akira Jacobs              =  -1.14      191  |   +0.08 1557 |   -1.22 2876 |   -0.12 1608 |  Fordham
2483  Ismail Habib              =  -1.14      205  |   -0.47 2203 |   -0.67 2421 |  -13.53 2695 |  UIW
2484  Redd Thompson Jr.         =  -1.14      231  |   -0.14 1823 |   -1.00 2734 |   -9.19 2405 |  Mount St. Mary's
2485  Owen Mackay               =  -1.14      224  |   -0.69 2431 |   -0.45 2207 |  -13.72 2709 |  Utah Tech
2486  Seth Hubbard              =  -1.15      186  |   -0.57 2295 |   -0.58 2338 |  -13.96 2723 |  Hampton
2487  Marcus Banks              =  -1.15      211  |   -0.48 2210 |   -0.67 2425 |   -6.00 2121 |  The Citadel
2488  Kyler D'Augustino         =  -1.15       97  |   -1.12 2795 |   -0.02 1675 |   -6.46 2158 |  Ohio
2489  Alex Doyle                =  -1.15      132  |   -0.36 2074 |   -0.79 2536 |  -20.94 2990 |  Stetson
2490  Lucas Lueth               =  -1.15      237  |   -0.50 2235 |   -0.65 2404 |   -3.68 1929 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Narit Chotikavanic        =  -1.15      172  |   -0.50 2232 |   -0.66 2412 |   -2.80 1858 |  SFA
2492  Grant Gondrezick II       =  -1.16       68  |   -0.14 1818 |   -1.01 2750 |  -14.54 2756 |  Jacksonville St.
2493  Tucker Anderson           =  -1.16      112  |   -0.76 2497 |   -0.39 2136 |  -13.98 2726 |  Central Ark.
2494  Christian Gibson          =  -1.16      221  |   +0.25 1377 |   -1.41 2983 |  -13.84 2717 |  Utah Tech
2495  Vinny Sigona              =  -1.16      132  |   -0.59 2315 |   -0.57 2335 |  -16.65 2841 |  Canisius
2496  Vophcy Prophete           =  -1.16      118  |   -0.49 2220 |   -0.67 2428 |  -15.53 2792 |  FDU
2497  Carson Schwieger          =  -1.16      158  |   -0.81 2558 |   -0.35 2082 |   -2.81 1860 |  Tulane
2498  Dylan Godfrey             =  -1.17      224  |   -0.26 1966 |   -0.90 2637 |   -4.55 1988 |  Binghamton
2499  DaJohn Craig              =  -1.17      109  |   -1.47 2996 |   +0.30 1255 |  -13.39 2678 |  Coastal Carolina
2500  Semaj Carter              =  -1.17       74  |   -0.65 2396 |   -0.52 2272 |  -17.87 2892 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Naas Cunningham           =  -1.17      222  |   -0.57 2292 |   -0.60 2366 |   -6.61 2170 |  Jacksonville St.
2502  Taj Walters               =  -1.17      130  |   -0.14 1817 |   -1.03 2758 |  -11.33 2557 |  Little Rock
2503  Alessio Calamita          =  -1.17      112  |   -0.76 2496 |   -0.41 2155 |   -7.51 2264 |  Indiana St.
2504  Miles Rose                =  -1.17      113  |   +1.24  490 |   -2.41 3209 |   -8.72 2369 |  UAlbany
2505  Rich Barron               =  -1.18      107  |   -1.07 2763 |   -0.10 1770 |  -11.23 2552 |  Toledo
2506  JR Jacobs                 =  -1.18      201  |   -0.87 2605 |   -0.31 2023 |  -12.31 2609 |  FDU
2507  Maurice Vassel            =  -1.18       82  |   -0.79 2527 |   -0.39 2135 |  -19.39 2942 |  N.C. Central
2508  Brandon Stores Jr.        =  -1.18      229  |   -0.80 2538 |   -0.39 2128 |  -12.27 2606 |  NJIT
2509  Trey Moss                 =  -1.19      168  |   +0.04 1597 |   -1.23 2887 |   -5.97 2117 |  La Salle
2510  Arop Arop                 =  -1.19       66  |   -0.21 1898 |   -0.98 2719 |  -17.92 2894 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Jalyke Gaines-Wyatt       =  -1.19      335  |   -0.07 1724 |   -1.12 2819 |   -5.56 2084 |  Southern Miss.
2512  Spence Sims               =  -1.19      279  |   +0.24 1388 |   -1.43 2993 |   -6.37 2155 |  Winthrop
2513  Dionjahe Thomas           =  -1.19       88  |   -0.61 2336 |   -0.58 2341 |  -16.78 2849 |  Northwestern St.
2514  Jeremiah Hammond          =  -1.19      168  |   +0.19 1451 |   -1.38 2973 |  -11.66 2584 |  Northern Colo.
2515  Assane Mbaye              =  -1.19       94  |   -1.01 2720 |   -0.19 1860 |  -23.46 3076 |  Florida A&M
2516  Wyatt Triestman           =  -1.19      121  |   -1.26 2876 |   +0.07 1551 |   -8.89 2381 |  Maine
2517  TJ.COPE                   =  -1.19      146  |   -0.59 2327 |   -0.60 2362 |   -8.09 2308 |  Tarleton St.
2518  Leo Beath                 =  -1.19      211  |   -0.08 1730 |   -1.12 2818 |   -5.14 2035 |  UC San Diego
2519  KJ Garris Jr              =  -1.19      217  |   -0.63 2370 |   -0.56 2321 |  -14.53 2755 |  Robert Morris
2520  Nedas Cholevinskas        =  -1.19       72  |   -0.69 2424 |   -0.51 2258 |  -14.13 2732 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Christian Winborne        =  -1.20      181  |   -0.40 2122 |   -0.80 2539 |   -8.60 2358 |  Nicholls
2522  Ja'Caiden Cone            =  -1.20       74  |   -0.52 2251 |   -0.68 2434 |  -14.72 2762 |  South Carolina St.
2523  Nasir Whitlock            =  -1.20      180  |   -0.85 2589 |   -0.35 2078 |   +2.20 1373 |  Georgia Tech
2524  Jahni Summers             =  -1.20      225  |   -0.30 2005 |   -0.90 2633 |   -3.86 1944 |  South Dakota
2525  Julian Greer              =  -1.20       74  |   -0.57 2301 |   -0.62 2386 |  -32.44 3193 |  Southern U.
2526  Collin Kuhl               =  -1.20      163  |   +0.56 1038 |   -1.75 3108 |  -20.78 2983 |  Stetson
2527  Dionte Neal               =  -1.20      214  |   -0.38 2106 |   -0.82 2559 |   -8.03 2304 |  UNC Greensboro
2528  Jacoby Hill               =  -1.21      172  |   -1.22 2857 |   +0.02 1621 |   -0.23 1617 |  Kennesaw St.
2529  Ashton Walker             =  -1.21      198  |   -0.96 2684 |   -0.25 1947 |  -15.72 2796 |  Monmouth
2530  Ja'Corey Robinson         =  -1.21      160  |   -1.80 3110 |   +0.59  895 |   -9.88 2456 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Iliam Fevry               =  -1.21      124  |   -0.41 2130 |   -0.80 2544 |   -6.05 2128 |  South Dakota
2532  DeVontes Cobbs            =  -1.21       80  |   -0.28 1987 |   -0.94 2676 |   -7.45 2257 |  Alabama A&M
2533  Jean Paul Ndong           =  -1.21      107  |   -1.08 2769 |   -0.14 1805 |  -15.28 2782 |  UMBC
2534  Brandon Arnold            =  -1.22      103  |   -1.32 2923 |   +0.11 1510 |   -9.79 2444 |  Marist
2535  Dalen Davis               =  -1.22      133  |   -0.90 2631 |   -0.31 2022 |   -6.03 2125 |  Princeton
2536  Uchenna Amene             =  -1.22       70  |   -0.94 2663 |   -0.28 1977 |  -14.34 2746 |  Central Mich.
2537  Mykolaus Ivanauskas       =  -1.22       89  |   -0.79 2526 |   -0.43 2178 |   -9.79 2446 |  NIU
2538  Duane Thompson            =  -1.22      213  |   -0.11 1764 |   -1.11 2815 |   -7.90 2297 |  Bryant
2539  Che Brogan                =  -1.22       65  |   -0.69 2435 |   -0.53 2283 |  -11.16 2543 |  Ohio
2540  Antoine Shannon           =  -1.22      107  |   -1.03 2737 |   -0.19 1863 |  -13.84 2715 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Hunter Vaughn             =  -1.22      173  |   -1.23 2860 |   +0.01 1636 |   -8.79 2375 |  Western Ill.
2542  Riley Fox                 =  -1.22      266  |   -0.75 2484 |   -0.47 2226 |   -5.97 2118 |  Yale
2543  Ras Elijah Godbolt        =  -1.22      109  |   -1.24 2865 |   +0.02 1616 |  -16.14 2816 |  FDU
2544  Stephen Osei              =  -1.22       87  |   -0.79 2535 |   -0.43 2182 |  -22.00 3031 |  Monmouth
2545  Jerry Guerrero            =  -1.23      121  |   +0.03 1612 |   -1.26 2902 |  -14.44 2752 |  Canisius
2546  Samuel Shoptaw            =  -1.23      125  |   -0.68 2410 |   -0.55 2309 |   -4.76 2006 |  South Alabama
2547  Mathok Majok              =  -1.23      104  |   -0.36 2075 |   -0.87 2603 |  -10.72 2516 |  Charleston So.
2548  Antoine Almuttar          =  -1.23      179  |   -0.27 1976 |   -0.96 2694 |  -12.30 2608 |  Northwestern St.
2549  Noah Shelby               =  -1.23      218  |   -0.20 1893 |   -1.02 2756 |   -3.23 1893 |  UT Arlington
2550  Steven Solano             =  -1.23       71  |   -0.84 2581 |   -0.39 2133 |  -16.85 2852 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Jordan Briggs             =  -1.23      162  |   -0.98 2704 |   -0.25 1942 |  -18.27 2902 |  Detroit Mercy
2552  David Terrell Jr.         =  -1.23      174  |   -0.34 2048 |   -0.89 2626 |   +4.57 1145 |  SMU
2553  Marcus Wilson             =  -1.23      162  |   -0.49 2219 |   -0.74 2499 |  -11.37 2561 |  Sacramento St.
2554  Tameron Ferguson          =  -1.24      269  |   -0.19 1879 |   -1.04 2774 |   +3.47 1243 |  Arkansas St.
2555  Dre Kindell               =  -1.24      252  |   -0.13 1796 |   -1.11 2812 |   -2.17 1804 |  Drake
2556  Daivion Traylor           =  -1.24      185  |   -0.33 2038 |   -0.91 2641 |  -11.63 2581 |  Western Ill.
2557  Dalman Alexander          =  -1.24      173  |   -0.93 2654 |   -0.31 2021 |  -13.85 2719 |  Morehead St.
2558  EJ Ryans                  =  -1.24      185  |   +0.29 1337 |   -1.53 3040 |   -2.94 1866 |  South Dakota St.
2559  Shia Francis              =  -1.24       76  |   +0.04 1604 |   -1.28 2919 |  -32.38 3191 |  Eastern Ill.
2560  Mateo Esmeraldo           =  -1.24      328  |   -0.14 1816 |   -1.10 2809 |  -10.84 2522 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Chris Lockett Jr.         =  -1.25      288  |   +0.09 1551 |   -1.33 2943 |   -5.25 2045 |  Jacksonville St.
2562  Darnez Slater             =  -1.25      100  |   -1.82 3114 |   +0.57  923 |  -11.54 2575 |  Montana St.
2563  Gavin Griffiths           =  -1.25      228  |   -0.36 2073 |   -0.89 2624 |   -4.71 2000 |  Temple
2564  Austin Goode              =  -1.25      140  |   -0.96 2692 |   -0.28 1981 |  -13.84 2716 |  Cal Poly
2565  Lucas Scroggins           =  -1.25      140  |   -0.57 2296 |   -0.68 2438 |   -2.58 1843 |  UIC
2566  Ashton Williamson         =  -1.25      108  |   -0.72 2455 |   -0.53 2291 |   -9.10 2399 |  Purdue Fort Wayne
2567  Aleksander Pachucki       =  -1.25      331  |   +0.05 1593 |   -1.30 2931 |  -14.88 2767 |  Bucknell
2568  Meechie White             =  -1.25      111  |   -0.86 2600 |   -0.39 2131 |   -7.55 2270 |  Indiana St.
2569  Maguire Mitchell          =  -1.25      230  |   -1.51 3014 |   +0.26 1302 |   -4.17 1965 |  Indiana St.
2570  Joao Panzo                =  -1.25       86  |   -1.50 3010 |   +0.25 1315 |  -10.23 2480 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Dylan Faulkner            =  -1.25      229  |   +0.61  979 |   -1.87 3132 |   -2.12 1796 |  Clemson
2572  Tyler Weaver              =  -1.26       87  |   -0.65 2379 |   -0.61 2375 |  -10.43 2493 |  Utah Valley
2573  Elijah Kelly              =  -1.26      153  |   -1.47 2997 |   +0.21 1362 |   -6.30 2148 |  Longwood
2574  Amir Taylor               =  -1.26      164  |   -0.95 2678 |   -0.31 2012 |   -3.45 1913 |  Kennesaw St.
2575  Jerrell Barron Jr.        =  -1.26       71  |   -0.61 2335 |   -0.65 2405 |   -8.49 2346 |  Brown
2576  Franck Emmou              =  -1.26      212  |   -0.95 2677 |   -0.31 2019 |   -3.90 1946 |  Tarleton St.
2577  Isaiah Alexander          =  -1.26      195  |   -0.76 2498 |   -0.50 2253 |   -8.83 2379 |  West Florida
2578  Bryce Eaton               =  -1.27      233  |   -2.29 3187 |   +1.02  512 |  -10.57 2508 |  Saint Peter's
2579  Doyel Cockrill III        =  -1.27      224  |   -0.89 2620 |   -0.38 2114 |  -10.15 2474 |  Nicholls
2580  Davion Cunningham         =  -1.27      101  |   +0.07 1565 |   -1.34 2950 |  -15.73 2797 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Amir Lindsey              =  -1.27      223  |   -1.08 2770 |   -0.20 1870 |   +0.53 1538 |  Fordham
2582  Malek Archie              =  -1.28       95  |   -0.87 2607 |   -0.41 2149 |  -20.96 2991 |  Lindenwood
2583  Cooper Kesler             =  -1.28      263  |   -0.42 2152 |   -0.86 2590 |   -5.92 2116 |  Lafayette
2584  Jack Whitbourn            =  -1.28      186  |   -0.54 2270 |   -0.74 2498 |   -1.56 1738 |  Fordham
2585  Casmir Chavis             =  -1.29      213  |   -1.83 3118 |   +0.54  965 |   -4.88 2013 |  North Texas
2586  Carl Parrish              =  -1.30      225  |   +0.18 1455 |   -1.48 3023 |  -12.02 2599 |  Presbyterian
2587  Kole Grandison            =  -1.30       72  |   -0.09 1745 |   -1.21 2873 |   +3.63 1231 |  Texas St.
2588  Jozohn Price              =  -1.30       78  |   -0.43 2159 |   -0.87 2610 |  -20.90 2987 |  N.C. Central
2589  Arterio Morris            =  -1.30      100  |   -0.81 2555 |   -0.49 2244 |  -22.81 3060 |  Tennessee St.
2590  Alex Bruskotter           =  -1.30      130  |   -1.33 2931 |   +0.03 1602 |  -16.55 2837 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Mike Loughnane            =  -1.31      300  |   -0.03 1680 |   -1.27 2908 |   -5.06 2031 |  Northeastern
2592  Will Fowler               =  -1.31      125  |   -1.47 2992 |   +0.16 1439 |  -15.04 2771 |  Canisius
2593  Kaleb Siler               =  -1.31      157  |   -1.20 2843 |   -0.11 1771 |   -6.36 2152 |  Middle Tenn.
2594  Jaelon Germany            =  -1.31      243  |   -1.02 2729 |   -0.29 1990 |  -11.68 2588 |  Holy Cross
2595  Always Wright             =  -1.31      103  |   +0.24 1387 |   -1.55 3044 |  -12.78 2642 |  UTRGV
2596  Ylan Esso Essis           =  -1.31      224  |   -0.75 2485 |   -0.56 2318 |   -3.44 1912 |  UC Davis
2597  Jacob Hogarth             =  -1.31      104  |   -0.94 2666 |   -0.37 2105 |   -7.63 2277 |  James Madison
2598  Anthony Finkley           =  -1.32      190  |   -0.54 2273 |   -0.78 2523 |   -5.66 2096 |  La Salle
2599  DeAndre Williams          =  -1.32      294  |   -0.56 2290 |   -0.75 2506 |   -7.08 2216 |  Maine
2600  Sidi Gueye                =  -1.32      111  |   +0.11 1527 |   -1.43 2996 |   -1.55 1735 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Yoda Oke                  =  -1.32      138  |   +0.24 1389 |   -1.56 3050 |  -14.49 2753 |  Sam Houston
2602  Kole Hanson               =  -1.33      194  |   -1.02 2728 |   -0.31 2020 |  -12.97 2656 |  Holy Cross
2603  Phoenix Gill              =  -1.33      156  |   -0.95 2679 |   -0.38 2110 |   -5.21 2044 |  Northwestern
2604  Alijah Curry              =  -1.33       66  |   -2.40 3199 |   +1.08  470 |  -18.57 2913 |  Jacksonville St.
2605  Jeremy Nyakundi           =  -1.33       75  |   -0.80 2541 |   -0.53 2286 |  -34.32 3200 |  Ark.-Pine Bluff
2606  Raphel Laurent            =  -1.33      191  |   -0.64 2374 |   -0.69 2443 |  -10.24 2481 |  Central Conn. St.
2607  Seifeldin Hendawy         =  -1.33      226  |   -0.53 2261 |   -0.79 2537 |   -8.79 2376 |  Winthrop
2608  Connor Sevilla            =  -1.33      187  |   -0.84 2583 |   -0.49 2242 |   -1.28 1712 |  UC Davis
2609  Eli Greenberg             =  -1.33      143  |   -1.32 2927 |   -0.01 1653 |  -19.06 2933 |  Stonehill
2610  David Jevtic              =  -1.33      191  |   -0.48 2211 |   -0.85 2583 |  -13.11 2664 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Diego Roman               =  -1.34      182  |   -0.97 2696 |   -0.37 2104 |   -3.57 1921 |  South Alabama
2612  Sherman Weatherspoon IV   =  -1.34       90  |   -0.86 2602 |   -0.48 2231 |   -8.99 2388 |  Utah Valley
2613  Bobby Montgomery Jr.      =  -1.34      197  |   -1.49 3003 |   +0.15 1449 |   -6.89 2205 |  Binghamton
2614  Delyle Williams           =  -1.34      156  |   -0.35 2063 |   -0.99 2729 |  -18.68 2917 |  Jackson St.
2615  Kayden Fish               =  -1.34       78  |   -0.36 2084 |   -0.98 2716 |  -12.64 2633 |  Belmont
2616  Brian Amuneke             =  -1.35      228  |   +0.87  760 |   -2.21 3192 |   -6.53 2164 |  Fresno St.
2617  Luke Flynn                =  -1.35      123  |   +0.08 1559 |   -1.43 2991 |  -18.32 2903 |  Wofford
2618  Andrin Njock              =  -1.35       70  |   -1.68 3072 |   +0.33 1222 |  -14.60 2758 |  App State
2619  Zion Pipkin               =  -1.35      142  |   -1.35 2943 |   +0.00 1639 |  -13.75 2710 |  Sam Houston
2620  Jayden Wright             =  -1.35      150  |   -1.01 2722 |   -0.34 2075 |  -23.42 3075 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Isaac Johnson             =  -1.35      112  |   -1.35 2939 |   -0.00 1648 |  -12.56 2628 |  Manhattan
2622  Courtney Wallace          =  -1.35      215  |   -0.89 2619 |   -0.46 2217 |   -6.94 2209 |  Yale
2623  Trey Pettigrew            =  -1.36       88  |   -1.30 2900 |   -0.06 1722 |  -12.34 2613 |  Morgan St.
2624  Trevion LaBeaux           =  -1.36      127  |   -0.55 2277 |   -0.81 2551 |   -7.86 2291 |  Western Ky.
2625  Isaiah Campbell-Finch     =  -1.36       98  |   -0.75 2481 |   -0.61 2378 |   -8.90 2382 |  Samford
2626  Darius Lopes              =  -1.37      230  |   -1.01 2725 |   -0.36 2088 |   -7.49 2262 |  Maine
2627  Jaylen Robinson           =  -1.37      165  |   -0.01 1658 |   -1.36 2960 |   -5.32 2056 |  Sacred Heart
2628  Ayuba Bryant Jr.          =  -1.37      198  |   -1.15 2813 |   -0.22 1905 |  -11.12 2539 |  North Florida
2629  Caleb Crawford            =  -1.37      151  |   -0.27 1969 |   -1.10 2810 |   -7.74 2285 |  Maine
2630  Carson Vis                =  -1.37      285  |   -0.29 1990 |   -1.09 2799 |   -9.17 2404 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Declan Ryan               =  -1.38       73  |   -0.98 2706 |   -0.40 2140 |  -18.75 2923 |  Holy Cross
2632  Andre Wright Jr.          =  -1.38      254  |   -0.11 1768 |   -1.27 2907 |   -7.27 2233 |  Campbell
2633  Trey Simmons              =  -1.38       90  |   -1.27 2887 |   -0.11 1775 |   -8.72 2368 |  Bowling Green
2634  Cal Furnish               =  -1.38      188  |   -0.35 2068 |   -1.03 2759 |   -8.45 2342 |  Oral Roberts
2635  Amare Hereford            =  -1.38      241  |   -0.06 1711 |   -1.32 2935 |  -15.71 2795 |  Milwaukee
2636  Cameron Simpson           =  -1.38       91  |   -0.82 2563 |   -0.56 2326 |  -17.90 2893 |  Nicholls
2637  Richie Rosa               =  -1.38      120  |   -1.44 2977 |   +0.06 1570 |  -21.33 3006 |  Rider
2638  Ky Pernell                =  -1.39       91  |   +0.10 1532 |   -1.49 3026 |   +4.52 1151 |  Texas St.
2639  Miles Goodman             =  -1.39       87  |   -0.34 2054 |   -1.04 2773 |  -10.99 2527 |  UT Arlington
2640  Josh Akpovwa              =  -1.39      106  |   -1.16 2825 |   -0.22 1910 |  -27.09 3149 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Vince Dawson III          =  -1.39      209  |   -0.02 1668 |   -1.37 2966 |  -13.40 2679 |  Morehead St.
2642  Andrej Acimovic           =  -1.39      136  |   -0.41 2138 |   -0.98 2712 |   -8.81 2378 |  Missouri St.
2643  Levi Beckwith             =  -1.39      150  |   -0.92 2646 |   -0.47 2224 |  -22.40 3046 |  UMES
2644  David Castillo            =  -1.40      225  |   -0.84 2580 |   -0.56 2316 |   +1.57 1434 |  Santa Clara
2645  Tyrese Lacey              =  -1.40      129  |   -0.34 2044 |   -1.06 2782 |  -11.41 2566 |  Little Rock
2646  Leon Horner               =  -1.40      222  |   +0.63  966 |   -2.02 3164 |   -5.79 2103 |  Jacksonville St.
2647  Jayden Teat               =  -1.40      244  |   -0.36 2085 |   -1.04 2767 |  -11.09 2532 |  Le Moyne
2648  Lukas Bojovic             =  -1.40       72  |   -1.79 3107 |   +0.39 1150 |   -5.01 2027 |  Wake Forest
2649  Mazi Mosley               =  -1.42      212  |   -1.06 2756 |   -0.36 2097 |   -0.06 1603 |  LMU (CA)
2650  Reece Robinson            =  -1.43      145  |   -0.35 2057 |   -1.08 2796 |   -7.87 2293 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  JaJuan Nicholls           =  -1.43      171  |   -1.18 2835 |   -0.24 1933 |  -16.38 2826 |  Southern Utah
2652  Hayden Wood               =  -1.43      159  |   -0.40 2126 |   -1.03 2762 |  -13.47 2687 |  Jacksonville
2653  Seth Joba                 =  -1.44      148  |   +0.05 1596 |   -1.48 3025 |  -10.59 2510 |  Idaho
2654  Isaiah Sullivan           =  -1.44      168  |   -0.09 1738 |   -1.35 2957 |   -8.12 2312 |  Delaware St.
2655  Clayton Mpiana            =  -1.44      107  |   -0.44 2175 |   -1.00 2737 |  -17.58 2879 |  Montana
2656  Ashton Williams           =  -1.44       66  |   -0.79 2537 |   -0.65 2406 |  -26.57 3141 |  Florida A&M
2657  Dehrio McCaskill          =  -1.44      178  |   -0.66 2401 |   -0.78 2528 |  -12.71 2635 |  SIUE
2658  Clarence Payia            =  -1.45      105  |   -0.59 2323 |   -0.85 2584 |  -16.31 2824 |  Green Bay
2659  Malachi Brown             =  -1.45      162  |   -0.92 2643 |   -0.53 2284 |  -12.84 2650 |  Western Caro.
2660  Sublime Gbiegba           =  -1.45      128  |   +0.28 1344 |   -1.73 3103 |  -10.07 2466 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Jermaurhiyun Anderson     =  -1.45      102  |   -1.56 3035 |   +0.11 1506 |  -13.70 2706 |  UNC Asheville
2662  Cameron McNamee           =  -1.45      179  |   +0.10 1533 |   -1.55 3047 |   -8.09 2310 |  Dartmouth
2663  Shadrak Lasu              =  -1.45      146  |   -1.11 2786 |   -0.35 2077 |  -11.48 2572 |  Eastern Ky.
2664  Jaden Zimmerman           =  -1.45      118  |   -0.20 1890 |   -1.25 2901 |   -1.80 1765 |  Grand Canyon
2665  SAM.SIMMONS               =  -1.46       87  |   +0.01 1639 |   -1.47 3014 |  -10.55 2503 |  Richmond
2666  Erik Oliver-Bush          =  -1.46      200  |   -2.99 3224 |   +1.52  237 |   -4.22 1969 |  New Hampshire
2667  Daeshun Ruffin            =  -1.46      142  |   -1.72 3080 |   +0.25 1309 |  -24.86 3109 |  Jackson St.
2668  Connor Dick               =  -1.47       78  |   -1.45 2983 |   -0.01 1664 |  -19.92 2962 |  Montana
2669  Josiah Davis              =  -1.47      209  |   -1.10 2780 |   -0.37 2106 |   -7.50 2263 |  CSUN
2670  Justin Hinds              =  -1.47      121  |   -0.14 1822 |   -1.33 2941 |   -9.45 2423 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Daquan Davis              =  -1.47      317  |   -0.88 2615 |   -0.59 2352 |  -10.75 2518 |  LIU
2672  Latif Diouf               =  -1.48      150  |   -0.49 2222 |   -0.99 2724 |   -9.93 2460 |  Kent St.
2673  Tre Norman                =  -1.48      221  |   -0.12 1782 |   -1.36 2964 |  -16.87 2854 |  Milwaukee
2674  Jamil Miller              =  -1.49      247  |   -1.27 2880 |   -0.22 1900 |  -16.65 2842 |  Eastern Wash.
2675  Dylan Rowe                =  -1.49      115  |   +0.10 1537 |   -1.59 3053 |  -10.16 2475 |  Missouri St.
2676  ArDarius Grayson          =  -1.49      188  |   +0.28 1341 |   -1.77 3117 |  -16.60 2838 |  Weber St.
2677  Kevin Stubblefield Jr     =  -1.49      139  |   -1.05 2753 |   -0.44 2195 |   -8.90 2383 |  Missouri St.
2678  Donovan Rakotonanahary    =  -1.50      164  |   -0.49 2218 |   -1.01 2747 |  -11.91 2595 |  Northern Ky.
2679  Jayden Joseph             =  -1.50      127  |   -0.98 2708 |   -0.52 2273 |  -21.18 3000 |  Florida A&M
2680  Atuka Bakhtadze           =  -1.50      127  |   -0.79 2534 |   -0.70 2461 |   -7.29 2237 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Bishop Boswell            =  -1.50      166  |   -1.35 2942 |   -0.15 1813 |   -3.17 1890 |  Maryland
2682  Wilguens Junior Exacte    =  -1.50      207  |   -0.63 2355 |   -0.87 2608 |  -11.48 2570 |  Mount St. Mary's
2683  Nathan Amoran             =  -1.50      168  |   -1.29 2898 |   -0.21 1893 |  -13.62 2701 |  Idaho St.
2684  Hugo Tidare               =  -1.50      231  |   -0.14 1820 |   -1.36 2961 |  -12.58 2630 |  Lipscomb
2685  Spencer Elliott           =  -1.50       91  |   -0.90 2624 |   -0.60 2367 |   -6.71 2184 |  UNCW
2686  Bobby Crawford Jr         =  -1.51      125  |   -0.76 2499 |   -0.74 2497 |  -10.25 2482 |  UTRGV
2687  Zine Eddine Bedri         =  -1.51      111  |   -0.37 2091 |   -1.14 2836 |   -5.01 2026 |  San Jose St.
2688  Oliver Sassella           =  -1.51       77  |   -1.27 2882 |   -0.25 1936 |  -14.08 2729 |  Iona
2689  DeAndre Craig             =  -1.52      221  |   +0.12 1521 |   -1.63 3073 |   -3.37 1906 |  Purdue Fort Wayne
2690  Dylan Sanders             =  -1.52      154  |   -0.31 2020 |   -1.20 2870 |  -18.86 2927 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Donovan Hunter            =  -1.52      138  |   -0.82 2564 |   -0.70 2455 |  -17.43 2875 |  Southern Ind.
2692  Trey Beamer               =  -1.52      238  |   -0.88 2618 |   -0.64 2391 |   -2.46 1833 |  FIU
2693  Taison Chatman            =  -1.52      144  |   -0.85 2592 |   -0.67 2430 |   -6.11 2136 |  Utah
2694  Belal El Shakery          =  -1.52       98  |   -0.29 1994 |   -1.24 2892 |  -26.13 3134 |  Oakland
2695  Ahmed Nedal Abdelrahman   =  -1.53      181  |   -0.20 1896 |   -1.32 2937 |  -21.44 3009 |  Texas Southern
2696  Josh Dixon                =  -1.53      158  |   +0.59  997 |   -2.12 3178 |   -7.91 2298 |  Ga. Southern
2697  JJ Chaikovsky             =  -1.53       90  |   -0.86 2603 |   -0.66 2420 |  -14.60 2760 |  Long Beach St.
2698  Gianni Cobb               =  -1.53      201  |   -1.73 3085 |   +0.20 1378 |  -12.15 2601 |  SIUE
2699  Adam Tokpah               =  -1.53      148  |   -1.67 3069 |   +0.14 1470 |  -26.56 3140 |  Alcorn
2700  Niko Abusara              =  -1.53      137  |   -0.26 1961 |   -1.27 2911 |  -11.01 2528 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  K'Jei Parker              =  -1.53      109  |   -1.74 3090 |   +0.21 1372 |  -13.44 2685 |  Ball St.
2702  Tyler Ringgold            =  -1.54      256  |   +0.06 1589 |   -1.59 3056 |   -3.44 1911 |  Tulane
2703  Sean Morgan               =  -1.54       96  |   -0.70 2438 |   -0.84 2575 |  -25.58 3124 |  Stetson
2704  Yohandry Ortiz            =  -1.55      115  |   -0.61 2339 |   -0.93 2669 |  -21.54 3013 |  LSU New Orleans
2705  Khalil Williams           =  -1.55      213  |   -0.63 2351 |   -0.92 2659 |  -11.48 2571 |  Le Moyne
2706  Jordan Mathews            =  -1.55      127  |   -0.97 2694 |   -0.58 2347 |  -16.66 2844 |  Saint Peter's
2707  Oswin Erhunmwunse         =  -1.55      121  |   -0.80 2550 |   -0.75 2500 |   -2.56 1840 |  Creighton
2708  Lyndell Buckingham Jr.    =  -1.55      101  |   -0.51 2242 |   -1.04 2769 |  -23.36 3072 |  Jacksonville
2709  EJ McQuillan              =  -1.55       75  |   -1.36 2945 |   -0.20 1879 |  -14.27 2743 |  Indiana St.
2710  Angel Montas Jr.          =  -1.56      201  |   -0.16 1844 |   -1.39 2979 |   -8.78 2372 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Josh Holloway             =  -1.56      107  |   -0.49 2226 |   -1.06 2785 |   -9.99 2462 |  Memphis
2712  Travis Torain             =  -1.57      215  |   -0.12 1778 |   -1.45 3005 |  -13.22 2667 |  FDU
2713  Victor Ezeh               =  -1.57      181  |   -1.56 3034 |   -0.01 1656 |  -19.71 2953 |  UMES
2714  Justyn Fernandez          =  -1.57      166  |   -1.01 2721 |   -0.57 2329 |   -1.96 1777 |  UAB
2715  Quincy Wadley             =  -1.57       78  |   -0.14 1813 |   -1.43 2995 |   -9.48 2429 |  Oklahoma
2716  Riley Parker              =  -1.58      245  |   -0.40 2120 |   -1.18 2860 |   -7.98 2301 |  Portland
2717  Keith McKnight            =  -1.58      219  |   -0.77 2506 |   -0.81 2547 |   -7.87 2294 |  Quinnipiac
2718  Jaden Schutt              =  -1.58      255  |   -0.63 2354 |   -0.95 2689 |   -6.44 2157 |  Kansas St.
2719  Mobi Ikegwuruka           =  -1.58      130  |   -0.69 2425 |   -0.89 2627 |  -12.31 2610 |  Troy
2720  Jacob Daniels             =  -1.58      239  |   +0.01 1634 |   -1.59 3055 |   -9.00 2391 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Ace Meeks                 =  -1.58      104  |   -1.71 3079 |   +0.13 1488 |   -7.70 2282 |  James Madison
2722  Greyson Uelmen            =  -1.58      269  |   +0.11 1530 |   -1.69 3092 |   -9.66 2438 |  UNI
2723  N'famara Dabo             =  -1.59      245  |   -0.81 2552 |   -0.78 2525 |   -5.41 2069 |  Brown
2724  Griffin Barrouk           =  -1.59      188  |   +1.50  353 |   -3.08 3229 |   -8.30 2327 |  Sacred Heart
2725  Marquintez Dixon          =  -1.59       91  |   -1.07 2762 |   -0.52 2274 |  -21.51 3012 |  Alabama St.
2726  Phillip Tillman           =  -1.59      269  |   -1.40 2960 |   -0.19 1868 |  -19.20 2937 |  ULM
2727  Ahmad Torrence            =  -1.59       82  |   -1.74 3088 |   +0.14 1465 |  -26.85 3147 |  Norfolk St.
2728  Christian Alston          =  -1.59       90  |   +0.07 1568 |   -1.66 3082 |  -26.46 3139 |  Tennessee St.
2729  Dylan Warlick             =  -1.59      260  |   -0.69 2427 |   -0.91 2640 |  -16.12 2815 |  Weber St.
2730  Chase Rawlins             =  -1.60      203  |   -0.93 2652 |   -0.67 2426 |   -4.63 1993 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Kade Sebastian            =  -1.60       93  |   -0.78 2513 |   -0.82 2561 |  -12.91 2654 |  American
2732  Will Harper III           =  -1.60       65  |   -1.40 2963 |   -0.20 1886 |  -13.62 2702 |  Richmond
2733  Chris Tshibola            =  -1.61      178  |   -1.40 2962 |   -0.20 1888 |   -7.44 2256 |  Lehigh
2734  Iverson King              =  -1.61      122  |   -0.37 2092 |   -1.24 2891 |  -14.77 2763 |  Presbyterian
2735  Christian Matos           =  -1.61      124  |   -0.27 1972 |   -1.34 2947 |   -8.14 2315 |  Chattanooga
2736  Ryan Pettis               =  -1.61      107  |   -1.22 2852 |   -0.39 2132 |  -26.09 3133 |  Wagner
2737  Dywane Chess              =  -1.61      212  |   -0.80 2546 |   -0.81 2549 |   -6.07 2129 |  Marist
2738  Christian Jones           =  -1.61      289  |   -0.39 2118 |   -1.22 2878 |   -3.06 1878 |  UMass Lowell
2739  Cam Lowe                  =  -1.61      209  |   +0.81  811 |   -2.42 3210 |  -12.43 2622 |  Wofford
2740  Ryan Abelman              =  -1.61      227  |   +0.66  939 |   -2.27 3199 |  -14.06 2728 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  TRE.BLASSINGAME           =  -1.61      163  |   -0.75 2482 |   -0.86 2594 |  -10.51 2501 |  William & Mary
2742  Joshua Ingram             =  -1.61      206  |   -0.31 2019 |   -1.30 2930 |   -6.92 2207 |  Lehigh
2743  Jaden Smith               =  -1.62       81  |   -0.92 2647 |   -0.69 2445 |  -23.61 3079 |  Ball St.
2744  Max Ortega                =  -1.62       76  |   -1.31 2909 |   -0.31 2017 |  -25.11 3116 |  Loyola Maryland
2745  Je'kel Cotton             =  -1.62       97  |   +0.16 1488 |   -1.78 3118 |  -22.58 3051 |  Detroit Mercy
2746  Gavin Welch               =  -1.62      202  |   -0.73 2464 |   -0.88 2616 |  -25.27 3118 |  Eastern Ill.
2747  Jalen Carruth             =  -1.62       75  |   +0.44 1157 |   -2.07 3170 |  -12.56 2626 |  Alabama A&M
2748  Ollie Engen               =  -1.63      312  |   -1.14 2807 |   -0.49 2241 |   -5.38 2063 |  UAlbany
2749  Daniel Thomas             =  -1.63      255  |   -0.56 2284 |   -1.07 2789 |  -10.02 2464 |  UNC Asheville
2750  Damien King               =  -1.63      160  |   -1.24 2866 |   -0.39 2127 |  -15.44 2789 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Alfred Worrell Jr.        =  -1.63      225  |   -1.38 2955 |   -0.25 1944 |   -8.34 2337 |  Morgan St.
2752  Chip Brunt                =  -1.63       99  |   -1.38 2956 |   -0.25 1943 |  -23.75 3081 |  Jackson St.
2753  Mihailo Stijovic          =  -1.64       72  |   -1.82 3115 |   +0.18 1407 |  -30.33 3173 |  Florida A&M
2754  Magnus Entenmann          =  -1.64      162  |   -0.58 2305 |   -1.06 2779 |  -22.45 3047 |  Stetson
2755  Hunter Adam               =  -1.64      276  |   -0.62 2349 |   -1.02 2754 |   -7.40 2251 |  Portland
2756  Omer Suljanovic           =  -1.64      108  |   -0.14 1812 |   -1.50 3032 |   -6.99 2211 |  UC Davis
2757  Robert Cowherd            =  -1.65      142  |   -0.13 1793 |   -1.52 3037 |  -22.63 3053 |  ULM
2758  Trent Middleton Jr.       =  -1.65       78  |   -1.21 2848 |   -0.44 2191 |  -17.03 2862 |  Louisiana
2759  Garrett Shoemaker         =  -1.65      162  |   +0.29 1327 |   -1.94 3149 |  -18.48 2910 |  Southeastern La.
2760  KJ Greene                 =  -1.65      296  |   -0.35 2069 |   -1.30 2929 |   -3.14 1886 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Mike Williams             =  -1.65      244  |   -1.56 3036 |   -0.09 1752 |  -20.37 2974 |  Jackson St.
2762  Landren Blocker           =  -1.65       86  |   -0.87 2608 |   -0.78 2524 |  -23.04 3065 |  Southeast Mo. St.
2763  Ashton Hardaway           =  -1.65       67  |   -1.35 2938 |   -0.31 2010 |  -26.24 3136 |  Coastal Carolina
2764  EJ Smith                  =  -1.65      109  |   +0.22 1410 |   -1.87 3133 |  -18.50 2911 |  Presbyterian
2765  DJ Dudley                 =  -1.65      167  |   -1.66 3066 |   +0.00 1638 |  -12.72 2636 |  New Mexico St.
2766  Andrew Hilman             =  -1.66      179  |   -0.77 2510 |   -0.88 2615 |   -4.57 1990 |  San Francisco
2767  Caleb Middleton           =  -1.66      125  |   -0.71 2454 |   -0.94 2683 |  -16.86 2853 |  Coastal Carolina
2768  Anthony Igiede            =  -1.66      304  |   +0.14 1504 |   -1.80 3124 |   -6.85 2199 |  Southern Miss.
2769  Jamese Jordan             =  -1.66      105  |   -1.27 2885 |   -0.39 2122 |  -25.48 3123 |  Norfolk St.
2770  Treyvon Maddox            =  -1.66       96  |   -1.13 2802 |   -0.53 2285 |   -6.74 2189 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Brady Loughlin            =  -1.66      248  |   -1.04 2744 |   -0.62 2384 |   -5.80 2104 |  Brown
2772  Chamberlain Burgess       =  -1.66      144  |   -1.28 2892 |   -0.38 2117 |  -15.87 2804 |  Weber St.
2773  Casey Jones               =  -1.66      105  |   -1.21 2846 |   -0.46 2210 |  -12.82 2647 |  Washington St.
2774  Keenan Garner             =  -1.66      198  |   +0.51 1092 |   -2.18 3187 |  -10.55 2502 |  Central Mich.
2775  Bobby Cannon              =  -1.67      154  |   -1.33 2932 |   -0.33 2049 |  -27.77 3154 |  Alcorn
2776  Harrison Pickett          =  -1.67      121  |   -1.86 3127 |   +0.19 1384 |  -35.09 3206 |  Ark.-Pine Bluff
2777  Dylan Anderson            =  -1.67       90  |   -0.71 2448 |   -0.96 2697 |  -24.74 3104 |  Northern Ariz.
2778  Daniel Ntambwe            =  -1.67      129  |   -0.81 2554 |   -0.86 2597 |  -23.99 3086 |  Eastern Ill.
2779  Marsai Mason              =  -1.67      168  |   -2.01 3158 |   +0.34 1203 |  -13.53 2693 |  Lindenwood
2780  Luke Jungers              =  -1.68      158  |   -1.30 2902 |   -0.38 2115 |  -10.11 2470 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Keyshawn Mitchell         =  -1.68      197  |   -1.03 2740 |   -0.64 2397 |   -9.74 2440 |  Iona
2782  Alex Chaikin              =  -1.68      126  |   +1.29  458 |   -2.97 3227 |  -10.45 2495 |  UC San Diego
2783  Iker Garmendia            =  -1.68      128  |   -1.58 3042 |   -0.10 1762 |  -13.07 2662 |  Elon
2784  Andrej Shoshkikj          =  -1.68      176  |   -0.55 2274 |   -1.13 2832 |   +2.30 1364 |  South Fla.
2785  Miles Klapper             =  -1.68      200  |   -0.80 2549 |   -0.88 2612 |  -10.37 2487 |  Idaho
2786  Ben Tweedy                =  -1.68      134  |   -1.38 2957 |   -0.30 2001 |  -15.79 2802 |  Manhattan
2787  Michael Collins           =  -1.68       94  |   -0.12 1781 |   -1.56 3049 |   -4.98 2021 |  Lamar University
2788  Devon Malcolm             =  -1.68      124  |   -2.83 3220 |   +1.15  424 |  -11.33 2558 |  UC Riverside
2789  Ladji Dembele             =  -1.69      146  |   -0.22 1918 |   -1.46 3013 |  -11.03 2529 |  Washington St.
2790  Amont'e Allen-Johnson     =  -1.69      268  |   -0.55 2276 |   -1.14 2835 |   -9.06 2397 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Jamias Ferere             =  -1.69      141  |   +0.83  785 |   -2.52 3216 |  -18.71 2919 |  Gardner-Webb
2792  Andre Ngomabie            =  -1.69       95  |   -0.45 2179 |   -1.25 2894 |  -14.79 2764 |  South Carolina St.
2793  Justin McCarter           =  -1.69      123  |   -0.78 2516 |   -0.91 2651 |  -13.36 2675 |  Eastern Ky.
2794  Miles Newton              =  -1.69       74  |   -0.99 2715 |   -0.70 2453 |  -12.74 2638 |  Northeastern
2795  Aaron Bliss               =  -1.69      102  |   -0.25 1948 |   -1.44 2998 |  -21.96 3028 |  Utah Tech
2796  Danny Young               =  -1.69      163  |   -1.27 2886 |   -0.42 2166 |  -11.82 2589 |  New Haven
2797  Christian Barnes          =  -1.69       93  |   -1.34 2936 |   -0.35 2083 |  -17.66 2884 |  South Carolina St.
2798  Travelle Bryson           =  -1.69      113  |   -0.78 2518 |   -0.91 2654 |  -17.36 2873 |  Western Caro.
2799  Isaiah Dorceus            =  -1.70      102  |   -1.42 2968 |   -0.28 1972 |  -22.35 3042 |  Milwaukee
2800  Martins Kilups            =  -1.70      105  |   -0.26 1960 |   -1.44 3000 |  -16.66 2843 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Tafara Gapare             =  -1.70      204  |   -1.89 3131 |   +0.19 1395 |  -21.22 3001 |  Coppin St.
2802  Wyatt Nausadis            =  -1.71      177  |   -1.65 3062 |   -0.06 1716 |   -7.72 2283 |  American
2803  RChaun King               =  -1.71      129  |   -1.56 3032 |   -0.15 1817 |  -27.58 3153 |  Southern U.
2804  Braden Housley            =  -1.71      180  |   -0.39 2115 |   -1.32 2934 |   -6.65 2179 |  Utah Valley
2805  Carson Smith              =  -1.72       79  |   -0.07 1727 |   -1.65 3075 |  -21.97 3029 |  North Dakota St.
2806  Or Ashkenazi              =  -1.72       79  |   -0.25 1942 |   -1.48 3020 |  -26.80 3145 |  Lipscomb
2807  DeAndre Lewis             =  -1.72      111  |   -0.43 2165 |   -1.29 2928 |   -9.79 2445 |  Purdue Fort Wayne
2808  Cameron Johnson           =  -1.72      223  |   -1.90 3134 |   +0.18 1419 |  -16.15 2817 |  Mercyhurst
2809  Dan Civello               =  -1.73      111  |   -0.65 2388 |   -1.08 2793 |  -13.37 2676 |  Dartmouth
2810  Rokas Zilys               =  -1.73      160  |   -0.78 2515 |   -0.95 2685 |   -7.58 2272 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Halon Rawlins             =  -1.73      154  |   -1.47 2989 |   -0.26 1950 |   -4.70 1999 |  Fairfield
2812  Lewis Walker              =  -1.73      135  |   +0.14 1507 |   -1.86 3131 |   -3.42 1910 |  UCF
2813  Ace Flagg                 =  -1.73      265  |   -1.40 2961 |   -0.33 2052 |   -8.45 2341 |  Maine
2814  RJ Taylor                 =  -1.73      180  |   -0.59 2321 |   -1.14 2837 |  -22.38 3043 |  Oakland
2815  Mason Abittan             =  -1.73      219  |   +0.21 1425 |   -1.94 3148 |  -15.27 2781 |  Weber St.
2816  RJ Smith                  =  -1.73      131  |   -2.30 3190 |   +0.57  926 |  -11.20 2548 |  La Salle
2817  Brandon Hardy             =  -1.73      232  |   -0.40 2124 |   -1.33 2944 |   -9.19 2408 |  Grambling
2818  Josh Baldwin              =  -1.74      157  |   -0.68 2411 |   -1.06 2783 |  -11.93 2598 |  William & Mary
2819  De'Vion Lavergne          =  -1.74      163  |   -1.55 3030 |   -0.19 1858 |  -14.24 2739 |  Louisiana
2820  Eli DeLaurier             =  -1.74      111  |   -0.36 2071 |   -1.38 2974 |   -9.77 2442 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Chris Komin               =  -1.74      242  |   +0.29 1336 |   -2.03 3165 |  -14.09 2730 |  Northern Ariz.
2822  Lucas Sekasi              =  -1.74      237  |   -1.12 2796 |   -0.62 2381 |   -7.89 2295 |  Quinnipiac
2823  Ethan Connery             =  -1.74      162  |   -0.15 1827 |   -1.60 3058 |  -11.23 2551 |  William & Mary
2824  Jalyn Patterson           =  -1.74      249  |   -1.63 3054 |   -0.12 1785 |   -9.46 2425 |  USC Upstate
2825  Parrish Edmond, Jr.       =  -1.75      114  |   -0.77 2505 |   -0.98 2715 |  -10.97 2525 |  Siena
2826  AJ Dent                   =  -1.75      248  |   -2.06 3162 |   +0.31 1248 |  -10.80 2519 |  Nicholls
2827  Anastasios Rozakeas       =  -1.75      105  |   -1.73 3084 |   -0.03 1680 |  -17.18 2867 |  Mount St. Mary's
2828  Jayden Mott               =  -1.75      132  |   -1.17 2831 |   -0.58 2346 |  -15.94 2806 |  Central Conn. St.
2829  Mark Brown                =  -1.76      211  |   -0.43 2166 |   -1.32 2938 |  -16.70 2845 |  Utah Tech
2830  Mark Lavrenov             =  -1.76      192  |   -1.32 2919 |   -0.44 2190 |  -11.87 2591 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Cade Orness               =  -1.76      107  |   -1.50 3007 |   -0.26 1948 |  -17.12 2865 |  Mount St. Mary's
2832  Shay Stephens             =  -1.76      197  |   -0.61 2333 |   -1.15 2843 |  -13.40 2680 |  Western Ill.
2833  Darrion Baker             =  -1.76      133  |   -1.05 2751 |   -0.71 2475 |  -16.18 2820 |  SIUE
2834  Dan Mukuna                =  -1.76      150  |   -1.55 3029 |   -0.21 1896 |  -17.05 2863 |  A&M-Corpus Christi
2835  Ezenwa Nwakamma           =  -1.77       93  |   -0.44 2172 |   -1.33 2940 |  -21.55 3014 |  LSU New Orleans
2836  Cam Cole                  =  -1.77      209  |   -2.42 3202 |   +0.66  835 |  -13.36 2674 |  Navy
2837  Jaiden Feroah             =  -1.77      217  |   -0.79 2529 |   -0.97 2710 |  -17.10 2864 |  Southern Utah
2838  Keon Mitchell             =  -1.78      144  |   -1.22 2856 |   -0.55 2310 |  -21.91 3027 |  Norfolk St.
2839  Kobe Edwards              =  -1.78       81  |   -0.64 2378 |   -1.13 2830 |  -13.61 2700 |  Col. of Charleston
2840  Bobby Gardner             =  -1.78      250  |   -1.15 2817 |   -0.63 2390 |  -20.77 2982 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Deshawn Jean-Charles      =  -1.78      104  |   -0.78 2512 |   -1.00 2743 |  -15.96 2807 |  LIU
2842  Tyler Jones               =  -1.78      316  |   -1.98 3149 |   +0.20 1380 |   -7.34 2241 |  UAlbany
2843  Ben Eisendrath            =  -1.78      234  |   -0.91 2638 |   -0.87 2605 |   -9.89 2458 |  Harvard
2844  Tycen McDaniels           =  -1.78      151  |   -0.95 2680 |   -0.83 2569 |   -7.26 2231 |  UT Arlington
2845  Hunter Caldwell           =  -1.80      188  |   -0.80 2543 |   -1.00 2740 |  -14.25 2740 |  Northern Colo.
2846  Zion Walker               =  -1.80       76  |   -0.55 2283 |   -1.25 2896 |  -20.25 2973 |  Radford
2847  Rajan Roberts             =  -1.80      124  |   -0.63 2362 |   -1.17 2856 |   -6.25 2145 |  Valparaiso
2848  JT Rock                   =  -1.80       72  |   -1.04 2743 |   -0.77 2516 |  -19.62 2949 |  Kansas St.
2849  Darren Williams           =  -1.81      180  |   -1.30 2901 |   -0.51 2266 |   -9.78 2443 |  FGCU
2850  Keith Richard             =  -1.81      190  |   -1.53 3019 |   -0.28 1975 |   -8.16 2317 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Will Gerdes               =  -1.81      107  |   -0.79 2532 |   -1.02 2753 |  -17.62 2880 |  UNI
2852  Jonas Zilinskas           =  -1.82      117  |   -0.44 2169 |   -1.38 2975 |  -12.66 2634 |  California Baptist
2853  Jah'Likai King            =  -1.82      218  |   -0.09 1747 |   -1.73 3102 |   -9.01 2392 |  Little Rock
2854  Symon Ghai                =  -1.82       65  |   -0.91 2634 |   -0.92 2656 |  -19.30 2939 |  Northwestern
2855  Maleek Arington           =  -1.83      162  |   -0.98 2705 |   -0.85 2578 |   +0.06 1584 |  Seattle U
2856  Grant Stubblefield        =  -1.83      229  |   -1.19 2839 |   -0.64 2398 |  -12.78 2641 |  Omaha
2857  Terrence Hampton Jr.      =  -1.83      101  |   -0.64 2376 |   -1.19 2862 |  -21.86 3025 |  Alabama St.
2858  Fazl Oshodi               =  -1.83      157  |   -0.98 2702 |   -0.86 2587 |   -5.57 2087 |  Marshall
2859  Villiam Garcia Adsten     =  -1.83      152  |   -2.26 3184 |   +0.43 1089 |  -13.42 2682 |  Maine
2860  Cole Scherer              =  -1.84      195  |   -1.61 3049 |   -0.22 1903 |  -18.83 2924 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Bryce James               =  -1.84       65  |   -0.40 2125 |   -1.44 2999 |   -2.67 1849 |  Arizona
2862  Cornelius Robinson Jr.    =  -1.84      131  |   -1.14 2811 |   -0.70 2457 |  -19.18 2936 |  Hampton
2863  Sean Blake                =  -1.85      176  |   -1.45 2981 |   -0.40 2142 |  -14.59 2757 |  Ball St.
2864  Kase Wynott               =  -1.85      201  |   -0.57 2298 |   -1.28 2915 |  -10.49 2499 |  Idaho
2865  Jaxson Fugate             =  -1.85       65  |   -0.90 2621 |   -0.95 2692 |  -17.74 2886 |  Southern Ill.
2866  Bastien Rieber            =  -1.85      251  |   -0.39 2116 |   -1.46 3011 |  -11.83 2590 |  Niagara
2867  Jalen Griffith            =  -1.85      140  |   -1.25 2871 |   -0.60 2358 |  -21.49 3010 |  Eastern Wash.
2868  Or Faran Frenkel          =  -1.86       66  |   -1.57 3039 |   -0.28 1980 |  -31.13 3180 |  Mercyhurst
2869  Eltramon Smith            =  -1.86      327  |   -0.51 2241 |   -1.35 2952 |   -5.29 2048 |  Ga. Southern
2870  Delang Muon               =  -1.86      187  |   -1.05 2752 |   -0.81 2546 |   -2.35 1821 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Anthony Breland           =  -1.86      112  |   -0.76 2501 |   -1.10 2803 |  -21.32 3003 |  Southern Utah
2872  Andrija Radojevic         =  -1.86       85  |   -0.42 2148 |   -1.45 3004 |  -17.45 2876 |  North Dakota
2873  Dom Clay                  =  -1.87      137  |   -2.33 3193 |   +0.46 1056 |  -16.02 2812 |  Lindenwood
2874  Aleksa Ristic             =  -1.87      119  |   -0.82 2561 |   -1.06 2777 |  -13.56 2696 |  Belmont
2875  Xavier Thomas             =  -1.87      211  |   -2.72 3217 |   +0.85  659 |  -13.79 2712 |  Saint Peter's
2876  Jaxon Olvera              =  -1.87      239  |   -0.52 2246 |   -1.36 2962 |   -8.52 2349 |  Portland
2877  Isaiah Vick               =  -1.88      163  |   -1.84 3120 |   -0.04 1698 |  -13.97 2724 |  Northwestern St.
2878  Kevin McCarthy            =  -1.88      161  |   -0.75 2477 |   -1.13 2828 |  -15.12 2777 |  Army West Point
2879  Brock Scholl              =  -1.89       76  |   -1.29 2895 |   -0.60 2354 |  -24.71 3103 |  Omaha
2880  Khalon Hudson             =  -1.89       76  |   -0.63 2361 |   -1.25 2899 |  -24.79 3106 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Nehemiah Turner           =  -1.89       83  |   -1.22 2853 |   -0.67 2427 |  -23.63 3080 |  Jacksonville
2882  D'Andre Harrison          =  -1.89      157  |   -1.20 2845 |   -0.69 2442 |  -20.12 2966 |  Loyola Maryland
2883  Quaran McPherson          =  -1.89      182  |   -1.05 2749 |   -0.85 2577 |  -18.95 2929 |  ULM
2884  Zavier Fitch              =  -1.89      137  |   -0.34 2056 |   -1.55 3045 |  -13.83 2714 |  UNC Greensboro
2885  Chuck Hare                =  -1.90      151  |   -0.62 2344 |   -1.28 2914 |  -17.78 2887 |  Holy Cross
2886  Jayden Williams           =  -1.90      272  |   -1.35 2941 |   -0.55 2303 |  -16.90 2855 |  Bucknell
2887  Camaren Sparrow           =  -1.90      215  |   -2.00 3154 |   +0.10 1514 |  -21.73 3019 |  Coppin St.
2888  Elijah Crispin            =  -1.90      106  |   -2.17 3172 |   +0.27 1289 |  -19.86 2959 |  Bryant
2889  Caleb McAbee              =  -1.90       84  |   -0.98 2703 |   -0.93 2666 |  -19.16 2935 |  Campbell
2890  Dennis Evans              =  -1.91      100  |   -1.15 2816 |   -0.76 2508 |   +0.22 1574 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Vasean Allette            =  -1.91      230  |   -1.31 2913 |   -0.60 2357 |  -14.12 2731 |  LIU
2892  Arman Madi                =  -1.91       85  |   -1.33 2929 |   -0.58 2342 |  -20.68 2980 |  Sacramento St.
2893  Greg Grays Jr.            =  -1.91      111  |   -0.94 2669 |   -0.97 2705 |  -23.60 3078 |  Detroit Mercy
2894  Quincy Allen              =  -1.92      174  |   -0.33 2039 |   -1.58 3052 |  -19.43 2945 |  Southeastern La.
2895  Paul McMillan IV          =  -1.92      161  |   -0.94 2667 |   -0.98 2713 |  -18.32 2904 |  Alabama St.
2896  Guzman Vasilic            =  -1.92      178  |   -0.17 1852 |   -1.75 3109 |  -15.08 2773 |  Cal Poly
2897  Coen Collier              =  -1.92      144  |   -1.90 3135 |   -0.02 1668 |  -12.84 2649 |  USC Upstate
2898  Jakai Sanders             =  -1.93      169  |   -1.23 2861 |   -0.70 2452 |  -19.62 2950 |  Monmouth
2899  John Awoke                =  -1.93      155  |   -0.12 1779 |   -1.81 3127 |  -11.32 2556 |  Morgan St.
2900  Ryan Archey               =  -1.93       90  |   -0.45 2180 |   -1.48 3024 |  -22.30 3041 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Isaac Palmer              =  -1.93       79  |   -0.98 2707 |   -0.95 2690 |  -25.76 3127 |  Idaho St.
2902  Kaden Brown               =  -1.93      231  |   -2.31 3192 |   +0.38 1159 |  -12.80 2645 |  Southern Ind.
2903  Cayden Ward               =  -1.94      153  |   -0.84 2578 |   -1.10 2807 |  -16.96 2857 |  Cal Poly
2904  Kieran Mullen             =  -1.94      114  |   -1.89 3132 |   -0.04 1702 |   -6.67 2181 |  Fla. Atlantic
2905  Kobe Butler               =  -1.94       76  |   -0.82 2567 |   -1.11 2816 |  -29.33 3165 |  Jackson St.
2906  DJ Davis                  =  -1.94      153  |   -0.98 2710 |   -0.95 2691 |  -23.34 3071 |  Jackson St.
2907  Aaron Davis               =  -1.94      111  |   -1.99 3152 |   +0.06 1572 |  -22.01 3032 |  Hampton
2908  Chris Eagan               =  -1.94       65  |   -1.00 2716 |   -0.94 2684 |  -19.64 2951 |  American
2909  Daveyon Lydner            =  -1.94       95  |   -0.97 2693 |   -0.98 2711 |  -25.81 3128 |  Coppin St.
2910  KJ Tenner                 =  -1.94      250  |   -0.66 2397 |   -1.28 2921 |   -4.00 1951 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Emil Skytta               =  -1.94      126  |   -1.37 2951 |   -0.58 2336 |  -14.60 2759 |  Portland St.
2912  Omer Hamama               =  -1.95      102  |   -0.97 2697 |   -0.98 2718 |  -16.01 2810 |  Eastern Ky.
2913  Carter Evanson            =  -1.95      207  |   -0.68 2414 |   -1.27 2912 |   -6.88 2202 |  North Dakota
2914  Gideon Ekukwai            =  -1.95      124  |   -1.08 2774 |   -0.87 2607 |  -13.59 2698 |  Delaware St.
2915  Shaedon Simpson           =  -1.96       98  |   -1.07 2760 |   -0.90 2632 |  -19.95 2963 |  Saint Peter's
2916  CJ Geathers               =  -1.97      120  |   +0.95  689 |   -2.92 3226 |   -5.74 2100 |  Arkansas St.
2917  Arius Alijosius           =  -1.97      213  |   -1.96 3147 |   -0.00 1649 |  -13.86 2720 |  Holy Cross
2918  Max Frazier               =  -1.97      197  |   -1.81 3111 |   -0.16 1831 |  -17.00 2861 |  Hampton
2919  Collin Tanner             =  -1.97       89  |   -1.17 2833 |   -0.80 2540 |  -12.74 2637 |  Richmond
2920  Chris Walker              =  -1.97      188  |   -1.38 2952 |   -0.60 2355 |  -22.77 3058 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Noah Collier              =  -1.98      195  |   -0.62 2345 |   -1.36 2963 |   -6.89 2203 |  La Salle
2922  Baasil Saunders           =  -1.98      171  |   -2.25 3183 |   +0.27 1294 |  -23.90 3085 |  Coppin St.
2923  Roderick Williams Jr      =  -1.99      107  |   -0.61 2338 |   -1.37 2972 |  -13.26 2671 |  South Alabama
2924  Rayzhon Bergersen         =  -2.00      140  |   -1.43 2974 |   -0.56 2325 |   -1.80 1766 |  Boise St.
2925  Jonathan Noudjihidi       =  -2.00       72  |   -1.57 3037 |   -0.43 2179 |  -24.92 3111 |  Saint Peter's
2926  Chandler Davis            =  -2.00      118  |   -0.96 2688 |   -1.04 2771 |  -25.85 3130 |  Florida A&M
2927  Truman Byrne              =  -2.01      191  |   -0.54 2264 |   -1.47 3016 |  -18.35 2905 |  Lipscomb
2928  Jalen Calloway            =  -2.01      162  |   -0.31 2013 |   -1.70 3094 |  -26.60 3143 |  Eastern Ill.
2929  Keziah Ekissi             =  -2.01      170  |   -0.54 2262 |   -1.48 3019 |   -8.67 2362 |  CSUN
2930  David Burnett             =  -2.01      249  |   -0.95 2673 |   -1.06 2786 |  -12.38 2616 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Jack Sullivan             =  -2.01      218  |   -1.08 2772 |   -0.93 2671 |   -9.82 2451 |  Yale
2932  Yesan Warren              =  -2.02      106  |   -1.57 3038 |   -0.44 2197 |  -19.24 2938 |  Southern Ind.
2933  Jamai Felt                =  -2.02       85  |   -0.93 2659 |   -1.09 2802 |  -18.05 2899 |  Little Rock
2934  Drey Carter               =  -2.03      122  |   -0.12 1785 |   -1.90 3137 |  -21.32 3005 |  North Ala.
2935  Mekhi Fitts               =  -2.03      193  |   -1.67 3071 |   -0.35 2087 |  -13.51 2692 |  Grambling
2936  Isaiah Griffin            =  -2.03      255  |   -1.42 2969 |   -0.61 2374 |  -20.52 2978 |  UMES
2937  Ethan Blackmon            =  -2.03       88  |   -1.49 3004 |   -0.54 2292 |  -17.66 2882 |  Louisiana Tech
2938  Reece Hagy                =  -2.03       84  |   -1.11 2788 |   -0.92 2662 |  -16.23 2822 |  IU Indy
2939  Xander Wedlow             =  -2.04      103  |   -1.52 3017 |   -0.52 2276 |  -25.76 3125 |  Texas Southern
2940  Thomas Duchamp            =  -2.05      165  |   -1.33 2930 |   -0.71 2473 |  -15.53 2791 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Dante Kearse              =  -2.05      160  |   +0.01 1630 |   -2.06 3169 |  -17.65 2881 |  Queens (NC)
2942  Luca Soroa Schaller       =  -2.06      315  |   -0.45 2184 |   -1.61 3063 |  -16.52 2831 |  Bucknell
2943  Fontaine Williams, Jr.    =  -2.07      200  |   -0.93 2656 |   -1.13 2833 |  -16.22 2821 |  Southeast Mo. St.
2944  Emmett Marquardt          =  -2.07      229  |   -1.47 2994 |   -0.60 2356 |  -18.38 2909 |  Eastern Wash.
2945  Rontavious Blackshear     =  -2.07       93  |   -1.10 2784 |   -0.96 2700 |  -22.48 3048 |  Niagara
2946  Darrae Goodwin            =  -2.07      212  |   -1.31 2908 |   -0.76 2509 |  -17.94 2895 |  UIW
2947  James Evans Jr.           =  -2.07       91  |   -1.94 3143 |   -0.13 1796 |  -16.53 2832 |  UC Riverside
2948  Chris Arias               =  -2.08      217  |   -0.14 1815 |   -1.93 3144 |  -11.45 2567 |  Wofford
2949  Tanner Thomas             =  -2.08      213  |   -1.13 2799 |   -0.95 2688 |  -12.39 2619 |  Hofstra
2950  Khayri Dunn               =  -2.08      171  |   +0.00 1646 |   -2.08 3174 |  -15.42 2786 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Ryan Williams             =  -2.08       88  |   -0.70 2440 |   -1.38 2977 |  -20.14 2969 |  Northeastern
2952  Kam Wylie                 =  -2.08       81  |   -1.07 2765 |   -1.01 2749 |  -31.29 3182 |  Rider
2953  Raysean Johnson           =  -2.09      142  |   -1.32 2921 |   -0.77 2515 |  -18.72 2920 |  FDU
2954  Logan Threatt             =  -2.09       96  |   -0.99 2714 |   -1.10 2804 |  -21.70 3017 |  Denver
2955  Deandre Jones             =  -2.09      118  |   -1.75 3094 |   -0.34 2065 |  -22.68 3056 |  Cleveland St.
2956  Trey Simpson              =  -2.10      104  |   -1.74 3087 |   -0.36 2095 |  -14.52 2754 |  Kennesaw St.
2957  Campbell Blogg            =  -2.10       75  |   -2.22 3181 |   +0.12 1494 |  -28.02 3156 |  Northern Colo.
2958  Kyrell Shaw               =  -2.10      105  |   -0.90 2628 |   -1.20 2868 |  -22.49 3049 |  Morehead St.
2959  Cole Edelen               =  -2.11      111  |   -2.10 3166 |   -0.01 1657 |   -8.91 2384 |  Fairfield
2960  Matar Diop                =  -2.11       74  |   -1.34 2933 |   -0.77 2520 |  -29.82 3167 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Jake Lemelman             =  -2.11      262  |   -1.20 2844 |   -0.91 2646 |  -16.98 2858 |  Mercyhurst
2962  Ewan Steele               =  -2.11      109  |   -2.07 3164 |   -0.05 1706 |  -27.02 3148 |  Stonehill
2963  Chol Machot               =  -2.12       98  |   -1.29 2893 |   -0.83 2564 |   -7.40 2250 |  Georgetown
2964  Xavier Abreu              =  -2.12      156  |   -0.42 2146 |   -1.70 3093 |   -6.67 2182 |  Col. of Charleston
2965  Andrew Austin             =  -2.12       66  |   -1.88 3130 |   -0.24 1920 |  -38.43 3219 |  Eastern Ill.
2966  Jeromy Davis              =  -2.12      189  |   -0.69 2432 |   -1.43 2994 |   -9.53 2432 |  Ga. Southern
2967  Jovan Ristic              =  -2.13      212  |   -1.36 2946 |   -0.77 2522 |  -16.01 2811 |  UMBC
2968  Cortez Graham-Howard      =  -2.13       95  |   -0.77 2504 |   -1.37 2968 |  -25.76 3126 |  North Ala.
2969  Maxime Carrio             =  -2.14       82  |   -1.10 2782 |   -1.03 2763 |  -22.27 3039 |  East Texas A&M
2970  Josh Townley-Thomas       =  -2.15      126  |   -1.30 2904 |   -0.85 2579 |  -13.25 2670 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Jaden Vance               =  -2.15       91  |   -0.13 1787 |   -2.02 3163 |  -16.76 2848 |  UC San Diego
2972  Nasir Muhammad            =  -2.15      180  |   -1.79 3105 |   -0.36 2096 |   -8.92 2385 |  Delaware St.
2973  Michael Wilson Jr.        =  -2.16      278  |   -1.00 2718 |   -1.15 2845 |  -14.15 2735 |  Canisius
2974  Drew Fuquay               =  -2.16      116  |   -1.65 3064 |   -0.51 2259 |  -21.43 3008 |  Coastal Carolina
2975  Hussain Williams          =  -2.16      116  |   -1.59 3045 |   -0.57 2327 |  -25.86 3131 |  Coppin St.
2976  Papa Kounta               =  -2.16       78  |   -0.69 2434 |   -1.47 3015 |  -21.01 2994 |  UAlbany
2977  Johann Pautsch            =  -2.17      107  |   -1.31 2910 |   -0.86 2589 |  -21.59 3015 |  Southern Ind.
2978  Deondrea Lindsey          =  -2.18      126  |   -1.21 2849 |   -0.96 2698 |  -24.44 3095 |  Tennessee St.
2979  Daniel Johnson            =  -2.18      175  |   -0.47 2198 |   -1.71 3098 |  -19.14 2934 |  Bethune-Cookman
2980  Jaylin Payne              =  -2.18       89  |   -1.46 2985 |   -0.72 2483 |  -13.03 2660 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Kedrick Osby              =  -2.18      162  |   -1.36 2948 |   -0.82 2556 |  -19.73 2955 |  LSU New Orleans
2982  Luke Kearney              =  -2.19      143  |   -0.47 2201 |   -1.72 3099 |  -16.46 2828 |  Portland St.
2983  Eddie Placer              =  -2.20      189  |   -0.86 2595 |   -1.34 2949 |  -13.67 2704 |  North Florida
2984  Parby Kabamba             =  -2.20       85  |   -1.15 2812 |   -1.06 2778 |  -18.85 2926 |  Radford
2985  Ace Valentine             =  -2.20      196  |   -0.76 2500 |   -1.44 2997 |  -18.57 2914 |  Robert Morris
2986  Anton Safin               =  -2.20       77  |   -0.75 2488 |   -1.45 3008 |  -21.32 3004 |  California Baptist
2987  Myles Parker              =  -2.21      111  |   -1.59 3043 |   -0.62 2383 |  -13.71 2707 |  Marist
2988  Dramane Camara            =  -2.22      157  |   -1.23 2858 |   -0.99 2723 |  -24.50 3096 |  Norfolk St.
2989  Petar Ivancic             =  -2.22      103  |   -1.72 3081 |   -0.50 2250 |  -10.14 2473 |  CSU Bakersfield
2990  Abdullah Amzil            =  -2.22      130  |   -1.50 3009 |   -0.72 2484 |  -21.81 3024 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Mekhi Connor              =  -2.23      149  |   -1.79 3106 |   -0.45 2200 |  -20.13 2967 |  UIW
2992  Seth Brown                =  -2.24      180  |   -1.51 3013 |   -0.73 2486 |  -20.17 2970 |  Gardner-Webb
2993  Andrew Nagy               =  -2.24      191  |   -1.08 2771 |   -1.16 2851 |  -14.37 2748 |  North Dakota St.
2994  Elijah Mitchell           =  -2.25      197  |   -1.75 3093 |   -0.50 2254 |  -24.82 3107 |  Prairie View
2995  Aris Rodriguez            =  -2.26      159  |   -1.48 2999 |   -0.78 2526 |  -20.41 2976 |  Utah Tech
2996  Yanis Ndjonga             =  -2.26      175  |   -1.32 2926 |   -0.94 2677 |  -18.96 2930 |  Southeastern La.
2997  Mason Porter-Brown        =  -2.27      131  |   -1.42 2970 |   -0.85 2580 |   -9.16 2403 |  Fla. Atlantic
2998  Sean Griffin              =  -2.28      116  |   -1.85 3124 |   -0.43 2186 |  -20.68 2981 |  Navy
2999  Caleb Cameron             =  -2.28      218  |   -0.33 2034 |   -1.95 3153 |  -26.45 3138 |  Mississippi Val.
3000  Ralph Martino Jr.         =  -2.28      109  |   -1.20 2841 |   -1.09 2798 |  -28.76 3161 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Rich Brisco               =  -2.29      224  |   -1.12 2794 |   -1.16 2848 |  -22.63 3052 |  Rider
3002  Sayed Sayed               =  -2.29      141  |   -2.59 3209 |   +0.30 1256 |  -24.66 3101 |  Texas Southern
3003  Aaron Powell              =  -2.30      157  |   -1.62 3051 |   -0.69 2440 |  -19.42 2944 |  Weber St.
3004  Mike James                =  -2.31      121  |   -0.85 2588 |   -1.46 3010 |  -25.01 3113 |  Alabama St.
3005  Jon Carroll               =  -2.31      213  |   -1.20 2842 |   -1.11 2814 |   -6.29 2147 |  Drake
3006  Pearse McGuinn            =  -2.32      105  |   -0.15 1834 |   -2.17 3185 |  -25.84 3129 |  Stonehill
3007  Rob Diaz III              =  -2.32      267  |   -0.27 1982 |   -2.05 3168 |  -11.89 2593 |  North Dakota St.
3008  Makoi Mabor Makoi         =  -2.32      187  |   -1.30 2907 |   -1.02 2755 |  -16.06 2814 |  Mercer
3009  Saxby Sunderland          =  -2.33      194  |   -1.27 2879 |   -1.06 2781 |  -27.98 3155 |  Alcorn
3010  Ty Francis                =  -2.33      252  |   -2.20 3176 |   -0.13 1794 |  -12.99 2658 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Cam Estevez               =  -2.33      153  |   -1.74 3089 |   -0.59 2349 |  -29.11 3164 |  Wagner
3012  Camden Thompson           =  -2.33      212  |   -0.58 2309 |   -1.75 3104 |  -22.66 3054 |  Oakland
3013  Jess Esso Essis           =  -2.33      185  |   -1.83 3117 |   -0.50 2256 |  -15.78 2800 |  Cal Poly
3014  John St. Germain III      =  -2.33      131  |   -2.29 3189 |   -0.04 1700 |  -20.61 2979 |  Holy Cross
3015  Jordan Pennick            =  -2.34      242  |   -1.19 2840 |   -1.15 2841 |  -10.72 2515 |  Navy
3016  Alan Gballou              =  -2.34       64  |   -1.16 2826 |   -1.17 2858 |  -34.61 3204 |  Eastern Wash.
3017  Kendall Blue              =  -2.34      146  |   -0.67 2407 |   -1.67 3086 |   -8.97 2387 |  St. Thomas (MN)
3018  Zach Kraft                =  -2.34      194  |   -0.75 2473 |   -1.60 3057 |   -8.78 2374 |  North Dakota
3019  Jacob Wassler             =  -2.34      217  |   -0.68 2417 |   -1.66 3081 |  -15.78 2801 |  Bellarmine
3020  Julius Gizzi              =  -2.34      149  |   -0.54 2271 |   -1.80 3126 |  -19.79 2957 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Cam Amboree               =  -2.35      101  |   -1.09 2779 |   -1.26 2903 |  -36.41 3210 |  Southern U.
3022  Jaden Ellis               =  -2.35      116  |   -1.45 2980 |   -0.91 2643 |  -17.26 2871 |  Army West Point
3023  Shelton Henton            =  -2.35      125  |   -1.19 2838 |   -1.17 2852 |  -13.46 2686 |  Lafayette
3024  Geoff Sprouse             =  -2.36      238  |   -1.34 2935 |   -1.01 2751 |  -17.85 2890 |  Mercyhurst
3025  London Maiden             =  -2.37      194  |   -1.72 3082 |   -0.65 2408 |  -21.15 2998 |  Detroit Mercy
3026  Derrian Ford              =  -2.37      229  |   -0.58 2311 |   -1.79 3122 |   -8.20 2320 |  Temple
3027  Titas Sargiunas           =  -2.37      283  |   -1.15 2819 |   -1.22 2877 |  -12.97 2655 |  Lipscomb
3028  Kenneth Chime             =  -2.38      206  |   -0.45 2186 |   -1.92 3141 |  -16.55 2836 |  West Ga.
3029  Anthony Arrington, Jr.    =  -2.38      180  |   -1.12 2797 |   -1.25 2898 |  -15.12 2778 |  Mount St. Mary's
3030  Ty Bevins                 =  -2.38      239  |   -0.54 2267 |   -1.84 3128 |  -21.79 3022 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Deven Bates               =  -2.38       92  |   -1.16 2823 |   -1.22 2882 |  -19.00 2931 |  Louisiana Tech
3032  Jayden Kelsey             =  -2.39      156  |   -1.22 2854 |   -1.16 2849 |  -11.90 2594 |  Binghamton
3033  Justin Jones              =  -2.40      175  |   -2.41 3200 |   +0.01 1632 |  -24.99 3112 |  Norfolk St.
3034  Brett Wright              =  -2.41      146  |   -0.64 2372 |   -1.77 3114 |  -15.43 2787 |  Long Beach St.
3035  Sean Van Dorn Jr.         =  -2.42       78  |   -0.23 1931 |   -2.18 3188 |  -43.03 3226 |  Southern U.
3036  Ethan Duncan              =  -2.42      168  |   -1.54 3024 |   -0.88 2611 |  -11.10 2535 |  California Baptist
3037  Favour Aire               =  -2.42       85  |   -1.59 3044 |   -0.83 2565 |  -34.52 3202 |  Coppin St.
3038  Trenton Walters           =  -2.42       91  |   -1.75 3092 |   -0.67 2431 |  -25.37 3121 |  Niagara
3039  Joel Cwik                 =  -2.42      116  |   -1.78 3104 |   -0.64 2395 |  -23.08 3066 |  Winthrop
3040  Jo Van Buggenhout         =  -2.43       92  |   -1.55 3027 |   -0.88 2614 |  -21.71 3018 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Christian Valarezo        =  -2.44      131  |   -0.44 2177 |   -1.99 3161 |  -19.31 2940 |  West Florida
3042  Andre Pasha               =  -2.44      214  |   -1.70 3078 |   -0.73 2491 |  -11.61 2579 |  Bryant
3043  Denver Anglin             =  -2.44      215  |   -0.78 2520 |   -1.66 3080 |  -10.08 2469 |  Merrimack
3044  John Roland               =  -2.45       84  |   -0.75 2490 |   -1.69 3091 |  -23.87 3084 |  William & Mary
3045  Nick Richart              =  -2.45      100  |   -1.46 2987 |   -0.99 2726 |  -16.04 2813 |  California Baptist
3046  J.C. Riley Jr.            =  -2.45       79  |   -0.41 2140 |   -2.04 3166 |  -31.85 3187 |  Norfolk St.
3047  Daniel Michelini-Jackson  =  -2.46      167  |   -1.17 2830 |   -1.28 2920 |  -18.72 2921 |  A&M-Corpus Christi
3048  Jamyron Keller            =  -2.46      169  |   -1.45 2984 |   -1.00 2742 |  -16.55 2835 |  Louisiana
3049  Devon Arlington           =  -2.46      172  |   -1.83 3119 |   -0.63 2389 |  -20.91 2988 |  Stonehill
3050  Jahmari Hamilton-Brown    =  -2.46      122  |   -1.34 2934 |   -1.12 2821 |  -43.50 3227 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Miles Webb                =  -2.46      198  |   -0.85 2590 |   -1.61 3065 |  -13.57 2697 |  USC Upstate
3052  Nate Fouts                =  -2.48      200  |   -1.06 2755 |   -1.42 2989 |  -16.82 2850 |  Canisius
3053  Jacoi Hutchinson          =  -2.48      244  |   -1.51 3011 |   -0.97 2706 |  -12.14 2600 |  Troy
3054  John Broom                =  -2.48      273  |   +0.34 1266 |   -2.82 3223 |   -7.38 2247 |  Vermont
3055  Devin Dinkins             =  -2.48       92  |   -1.78 3100 |   -0.70 2462 |  -20.06 2965 |  Delaware
3056  Sebastien Emenalo         =  -2.48      127  |   -2.01 3155 |   -0.48 2230 |  -25.12 3117 |  Loyola Maryland
3057  Jordan Lowery             =  -2.50      162  |   -1.23 2859 |   -1.27 2910 |  -20.47 2977 |  Cleveland St.
3058  Ayden Carter              =  -2.50      194  |   -0.23 1920 |   -2.28 3201 |  -21.07 2996 |  Detroit Mercy
3059  Kelcy Phipps              =  -2.51      223  |   -1.38 2954 |   -1.13 2829 |  -13.05 2661 |  UNC Asheville
3060  Olavi Suutela             =  -2.52      100  |   -0.59 2316 |   -1.93 3143 |  -16.47 2829 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Roman Miller              =  -2.53       71  |   -0.78 2511 |   -1.76 3111 |  -37.30 3214 |  Stetson
3062  Joshua DeCady             =  -2.54      212  |   -1.25 2869 |   -1.29 2923 |  -13.37 2677 |  Hofstra
3063  Adam Boyd                 =  -2.54      166  |   -1.49 3001 |   -1.05 2775 |  -12.40 2620 |  Louisiana Tech
3064  Alphonzo Billups III      =  -2.54      269  |   -1.08 2773 |   -1.46 3012 |   -7.34 2242 |  Longwood
3065  Jackson Furman            =  -2.56      190  |   -0.93 2655 |   -1.63 3068 |  -19.91 2961 |  Southeastern La.
3066  Royal Blue Smith          =  -2.56      122  |   -0.62 2346 |   -1.94 3146 |  -10.50 2500 |  Arkansas St.
3067  Tayshaun Wells            =  -2.56      152  |   -0.93 2658 |   -1.63 3070 |  -23.54 3077 |  Gardner-Webb
3068  Chris Fields Jr.          =  -2.57      323  |   -0.59 2317 |   -1.99 3160 |  -21.60 3016 |  Oakland
3069  Khalil Badru              =  -2.58      162  |   -0.26 1954 |   -2.33 3204 |  -12.59 2631 |  Vermont
3070  Jayden Moore              =  -2.59      132  |   -1.60 3046 |   -1.00 2732 |  -15.10 2775 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Jackson Seastrunk         =  -2.60       86  |   -1.01 2726 |   -1.59 3054 |  -21.41 3007 |  Bradley
3072  Tybo Bailey               =  -2.60      136  |   -1.66 3067 |   -0.94 2680 |  -22.12 3033 |  Southeastern La.
3073  Kyle Pock                 =  -2.61       73  |   -0.96 2683 |   -1.65 3076 |  -27.14 3150 |  UNI
3074  Marcus Hall               =  -2.61      276  |   -0.47 2195 |   -2.14 3182 |  -12.32 2612 |  Green Bay
3075  Ibrahima Traore           =  -2.62      170  |   -2.27 3186 |   -0.34 2070 |  -12.36 2614 |  Morgan St.
3076  Kyle Morgan               =  -2.63      174  |   -1.21 2847 |   -1.42 2990 |  -16.17 2819 |  Winthrop
3077  Sadiku Ibine Ayo          =  -2.65      151  |   -1.10 2781 |   -1.54 3042 |  -14.31 2745 |  Iona
3078  Quron Elliott             =  -2.65      179  |   -0.39 2111 |   -2.27 3198 |  -14.27 2742 |  Manhattan
3079  Julien Smith              =  -2.66       72  |   -3.10 3227 |   +0.44 1076 |  -29.87 3168 |  Mount St. Mary's
3080  Cham Okey                 =  -2.67      174  |   -1.60 3047 |   -1.07 2788 |  -19.42 2943 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Xavier Spencer            =  -2.67      201  |   -2.01 3156 |   -0.66 2417 |  -15.93 2805 |  Lindenwood
3082  Andrew Crawford           =  -2.67      186  |   -2.19 3174 |   -0.48 2238 |  -17.81 2888 |  Northern Colo.
3083  Eddie Cooke III           =  -2.68      164  |   -2.80 3219 |   +0.12 1498 |  -20.96 2992 |  Robert Morris
3084  Warren Marshall IV        =  -2.68      192  |   -1.63 3055 |   -1.06 2780 |  -24.12 3091 |  Oakland
3085  Trent Edwards             =  -2.69      218  |   -3.02 3225 |   +0.33 1226 |  -11.04 2530 |  Morgan St.
3086  Justin Page               =  -2.69      143  |   -0.45 2185 |   -2.23 3195 |  -32.26 3190 |  Southern U.
3087  Nigel Thomas              =  -2.69      126  |   -1.47 2993 |   -1.22 2879 |  -35.40 3208 |  Alcorn
3088  Godswill Erheriene        =  -2.70      205  |   -1.25 2870 |   -1.44 3003 |  -19.91 2960 |  UIW
3089  Devin Booker              =  -2.70      172  |   -0.95 2676 |   -1.75 3105 |  -13.81 2713 |  La Salle
3090  Trevor Hennig             =  -2.70      165  |   -1.09 2777 |   -1.62 3067 |  -11.09 2533 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Braylon Jackson           =  -2.71       68  |   -1.55 3028 |   -1.16 2850 |  -31.65 3185 |  South Carolina St.
3092  Victor Vanderstraeten     =  -2.72      322  |   -1.18 2834 |   -1.54 3041 |  -14.14 2734 |  NJIT
3093  Jamie Phillips Jr.        =  -2.72      207  |   +0.29 1326 |   -3.01 3228 |  -19.84 2958 |  Jacksonville
3094  Josiah Dunham             =  -2.72      150  |   -1.86 3128 |   -0.86 2591 |  -21.80 3023 |  Southern Ind.
3095  Brendan Johnson           =  -2.73      266  |   -1.91 3136 |   -0.82 2557 |  -22.70 3057 |  Coppin St.
3096  Tristen Wilson            =  -2.74      275  |   -2.34 3196 |   -0.40 2148 |  -15.32 2783 |  Holy Cross
3097  Geon Hutchins             =  -2.74      165  |   -1.97 3148 |   -0.77 2519 |  -17.00 2860 |  UNI
3098  Luke Soden                =  -2.75      218  |   -0.11 1766 |   -2.64 3218 |  -19.53 2946 |  Bucknell
3099  Ta'Zir Smith              =  -2.75      184  |   -1.99 3150 |   -0.76 2510 |  -20.24 2972 |  Robert Morris
3100  Jaylen Wharton            =  -2.75       97  |   -1.42 2971 |   -1.34 2945 |  -37.55 3215 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Josiah Coleman            =  -2.76      220  |   -3.77 3233 |   +1.02  515 |   -7.53 2266 |  New Hampshire
3102  Dyllan Thompson           =  -2.76      119  |   -0.65 2385 |   -2.11 3177 |  -25.10 3115 |  Weber St.
3103  Tajae Jones               =  -2.78      107  |   -1.64 3061 |   -1.14 2839 |  -36.73 3212 |  Wagner
3104  Tanner Cuff               =  -2.79      144  |   -1.44 2975 |   -1.35 2955 |  -11.10 2534 |  Hawaii
3105  Steven Huan               =  -2.80       76  |   -2.51 3204 |   -0.29 1985 |  -32.88 3195 |  UMBC
3106  Chase Dawson              =  -2.81      250  |   -0.52 2253 |   -2.28 3202 |  -16.41 2827 |  Morehead St.
3107  Rocco Lamuno              =  -2.81      265  |   -1.14 2809 |   -1.67 3085 |  -19.04 2932 |  Bucknell
3108  Cole Farrell              =  -2.82      174  |   -1.93 3141 |   -0.89 2623 |  -19.59 2947 |  Niagara
3109  JJ Starling               =  -2.82      186  |   -1.58 3041 |   -1.24 2890 |  -17.19 2869 |  Buffalo
3110  Rocco Awad                =  -2.82      181  |   -2.31 3191 |   -0.51 2257 |  -19.71 2952 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Ken Walker                =  -2.83      112  |   -1.50 3006 |   -1.33 2942 |  -24.27 3092 |  Saint Peter's
3112  Caleb Williams            =  -2.84      180  |   -0.87 2604 |   -1.97 3156 |  -22.24 3036 |  Jacksonville
3113  Manning Shareef           =  -2.85      140  |   -1.25 2867 |   -1.60 3059 |  -22.14 3034 |  Northern Colo.
3114  Rex Stirling              =  -2.87      101  |   -1.63 3057 |   -1.24 2893 |  -34.24 3199 |  Jacksonville
3115  Willie Foster             =  -2.87      222  |   -1.61 3050 |   -1.26 2904 |  -16.16 2818 |  Northern Ky.
3116  Luke Mayberry             =  -2.88      130  |   -1.91 3137 |   -0.97 2701 |  -21.91 3026 |  Navy
3117  Aaron Hall                =  -2.88       92  |   -2.15 3171 |   -0.73 2493 |  -37.70 3217 |  Southern U.
3118  Jude Haigh                =  -2.89      135  |   -1.44 2978 |   -1.44 3001 |  -24.37 3093 |  Holy Cross
3119  Noah Limol                =  -2.89       79  |   -1.47 2995 |   -1.42 2988 |  -29.49 3166 |  Mount St. Mary's
3120  Juok Riak                 =  -2.90       99  |   -0.93 2650 |   -1.97 3157 |  -30.20 3172 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Augustine Ekwe            =  -2.90      269  |   -1.76 3098 |   -1.14 2838 |  -18.35 2906 |  Weber St.
3122  Jermaine Coleman          =  -2.91      104  |   -1.56 3031 |   -1.36 2959 |  -26.35 3137 |  Youngstown St.
3123  Jaylen Cross              =  -2.93      200  |   -1.87 3129 |   -1.06 2776 |  -17.17 2866 |  Coastal Carolina
3124  Trey Perry                =  -2.93      233  |   -1.70 3076 |   -1.23 2886 |  -16.61 2840 |  Coastal Carolina
3125  Tory James Jr.            =  -2.93      180  |   -1.65 3065 |   -1.28 2916 |  -29.88 3169 |  Mississippi Val.
3126  JR Bartelus               =  -2.96      168  |   -2.50 3203 |   -0.47 2223 |  -21.50 3011 |  North Florida
3127  Teon Tindal               =  -2.97      105  |   -1.31 2914 |   -1.66 3078 |  -23.38 3073 |  South Carolina St.
3128  Kaden Rickard             =  -2.98      111  |   -1.50 3005 |   -1.48 3022 |  -13.03 2659 |  Kennesaw St.
3129  Nathan Ojukwu             =  -2.98      108  |   -0.78 2517 |   -2.20 3189 |  -27.52 3152 |  Northwestern St.
3130  Tyrell Bowles             =  -2.98      213  |   -2.70 3215 |   -0.28 1978 |  -16.71 2846 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Armari Carraway           =  -2.98       97  |   -1.02 2732 |   -1.96 3155 |  -31.56 3184 |  Chicago St.
3132  Kean Webb                 =  -2.98       95  |   -1.69 3075 |   -1.29 2927 |  -30.68 3176 |  UAlbany
3133  Jah-Mel Bruce             =  -2.99      148  |   -1.78 3102 |   -1.20 2871 |  -20.86 2985 |  Nicholls
3134  Tayvion Tangiora          =  -2.99       77  |   -1.54 3026 |   -1.45 3006 |  -35.18 3207 |  Morehead St.
3135  Devin Davenport           =  -2.99      108  |   -1.63 3056 |   -1.37 2969 |  -39.76 3221 |  Eastern Ill.
3136  Mario Tatum, Jr.          =  -3.00      288  |   -1.14 2810 |   -1.85 3129 |  -15.11 2776 |  NJIT
3137  Dani Pounds               =  -3.00      114  |   -2.13 3168 |   -0.87 2604 |  -24.57 3097 |  Louisiana
3138  Caden Hawkins             =  -3.03       76  |   -0.95 2674 |   -2.08 3172 |  -25.34 3120 |  Southern Ill.
3139  Langston Reynolds         =  -3.03      214  |   -1.99 3151 |   -1.04 2772 |  -17.29 2872 |  Northern Colo.
3140  Antonio Baker Jr.         =  -3.04       96  |   -1.02 2733 |   -2.02 3162 |  -37.60 3216 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Tyler Spratt              =  -3.04      233  |   -1.41 2965 |   -1.63 3072 |  -22.29 3040 |  Detroit Mercy
3142  Dorian McMillian          =  -3.05      275  |   -2.63 3211 |   -0.42 2162 |  -22.25 3037 |  Jackson St.
3143  Bahsil Laster             =  -3.05      230  |   -1.27 2884 |   -1.78 3121 |  -23.87 3083 |  Norfolk St.
3144  Braylon Johnson           =  -3.06      118  |   -0.74 2471 |   -2.32 3203 |  -44.29 3228 |  Ark.-Pine Bluff
3145  Jayme Mitchell Jr.        =  -3.08      147  |   -2.36 3197 |   -0.72 2477 |  -22.78 3059 |  Hampton
3146  Darrion Sutton            =  -3.08      140  |   -1.15 2815 |   -1.93 3142 |  -24.40 3094 |  Southeast Mo. St.
3147  Christian Richardson      =  -3.09      146  |   -1.29 2894 |   -1.80 3125 |  -38.81 3220 |  Alcorn
3148  Jason Kimbrough Jr.       =  -3.11      266  |   -0.75 2491 |   -2.36 3205 |  -23.27 3069 |  Texas Southern
3149  Jordan Skyers             =  -3.12      244  |   -1.70 3077 |   -1.42 2987 |  -23.23 3068 |  Norfolk St.
3150  Lance Stone               =  -3.13      195  |   -1.27 2881 |   -1.86 3130 |  -24.07 3088 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Preist Ryan               =  -3.14      261  |   -2.04 3160 |   -1.11 2811 |  -16.23 2823 |  Canisius
3152  Tai Hamilton              =  -3.14      100  |   -1.95 3145 |   -1.19 2861 |  -28.34 3158 |  Winthrop
3153  LeBron Thomas             =  -3.15       85  |   -1.53 3021 |   -1.62 3066 |  -31.16 3181 |  Green Bay
3154  Jacen Holloway            =  -3.15      268  |   -2.41 3201 |   -0.74 2496 |  -11.18 2546 |  Army West Point
3155  Matt Anglo                =  -3.17      131  |   -1.22 2855 |   -1.94 3150 |  -34.38 3201 |  Mississippi Val.
3156  Ben Pearce                =  -3.20      299  |   -1.72 3083 |   -1.47 3017 |  -12.32 2611 |  Manhattan
3157  Gabe Pickens              =  -3.21       90  |   -0.84 2579 |   -2.37 3206 |  -28.33 3157 |  New Mexico St.
3158  Jalen Brown               =  -3.23      138  |   -1.33 2928 |   -1.91 3138 |  -22.84 3061 |  Montana
3159  Treven Raymon             =  -3.24      131  |   -1.79 3108 |   -1.44 3002 |  -21.17 2999 |  South Carolina St.
3160  Taj Bryant                =  -3.24      143  |   -3.02 3226 |   -0.22 1902 |  -33.92 3198 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Cahmai Crosby             =  -3.27      189  |   -1.65 3063 |   -1.63 3069 |  -20.94 2989 |  Omaha
3162  Mark Butler               =  -3.28      215  |   -2.06 3163 |   -1.21 2875 |  -26.58 3142 |  Rider
3163  Josh Pratt                =  -3.28      180  |   -1.92 3140 |   -1.35 2958 |   -8.25 2324 |  Columbia
3164  Kehlin Farooq             =  -3.28      230  |   -0.42 2151 |   -2.86 3224 |  -25.45 3122 |  Texas Southern
3165  Chas Lewless              =  -3.28      219  |   -1.94 3142 |   -1.35 2953 |  -18.09 2901 |  West Ga.
3166  Jhace Johnson             =  -3.28      172  |   -1.63 3059 |   -1.66 3079 |  -18.61 2915 |  Central Conn. St.
3167  John Kelly                =  -3.29      206  |   -2.14 3170 |   -1.15 2844 |  -20.80 2984 |  NJIT
3168  Xavier Istomin-Monroe     =  -3.30      139  |   -1.36 2944 |   -1.94 3147 |  -30.87 3179 |  Detroit Mercy
3169  Jackson Skipper           =  -3.30      151  |   -1.26 2874 |   -2.04 3167 |  -24.63 3100 |  Gardner-Webb
3170  Tymias Williams           =  -3.32      239  |   -1.54 3023 |   -1.78 3120 |  -28.71 3160 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Nassim Mashhour           =  -3.33      315  |   -0.85 2586 |   -2.48 3213 |  -23.30 3070 |  Oakland
3172  Davius Loury              =  -3.33      130  |   -2.20 3177 |   -1.13 2825 |  -30.42 3175 |  Chicago St.
3173  Nikk Williams             =  -3.35      149  |   -2.63 3210 |   -0.72 2478 |  -30.73 3177 |  Jackson St.
3174  Nick Jones                =  -3.37      125  |   -1.67 3068 |   -1.70 3096 |  -28.81 3162 |  LSU New Orleans
3175  Flash Burton              =  -3.37      231  |   -2.17 3173 |   -1.20 2866 |  -20.13 2968 |  UMBC
3176  Drew McKenna              =  -3.38      186  |   -3.74 3232 |   +0.36 1185 |  -13.64 2703 |  New Hampshire
3177  Killian Gribben           =  -3.38      144  |   -2.38 3198 |   -1.00 2735 |  -21.98 3030 |  Maine
3178  Khalil Farmer             =  -3.39      242  |   -1.24 2863 |   -2.15 3183 |  -24.77 3105 |  Rider
3179  Juaquin Dixon             =  -3.40      149  |   -2.33 3194 |   -1.07 2790 |  -24.11 3090 |  West Ga.
3180  Deraje Agbaosi            =  -3.41      209  |   -2.87 3221 |   -0.55 2300 |  -22.55 3050 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Tanner Vogel              =  -3.42      174  |   -1.03 2736 |   -2.39 3208 |  -33.72 3196 |  Eastern Ill.
3182  B.J. Davis-Ray            =  -3.42      264  |   -2.08 3165 |   -1.34 2948 |  -14.92 2768 |  Northern Ky.
3183  Devin Ceaser              =  -3.42      186  |   -2.59 3208 |   -0.84 2572 |  -21.06 2995 |  UMBC
3184  Everett Barnes            =  -3.42      130  |   -2.29 3188 |   -1.13 2827 |  -29.95 3171 |  Loyola Maryland
3185  Vince Buzelis             =  -3.43      264  |   -1.68 3074 |   -1.75 3106 |   -9.31 2417 |  South Dakota
3186  Clarence Massamba         =  -3.45      207  |   -1.54 3025 |   -1.91 3139 |  -10.08 2468 |  UC Davis
3187  Jordan Muller             =  -3.45      244  |   -1.32 2918 |   -2.14 3181 |  -11.37 2560 |  California Baptist
3188  Calvin Sirmans            =  -3.47      248  |   -1.32 2925 |   -2.15 3184 |  -32.67 3194 |  Alcorn
3189  Gabriel Martinez          =  -3.50      210  |   -1.52 3016 |   -1.98 3159 |  -30.79 3178 |  Mississippi Val.
3190  Kaden Stuckey             =  -3.51      118  |   -1.06 2758 |   -2.44 3211 |  -31.83 3186 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Kahlil Singleton          =  -3.53      186  |   -1.95 3146 |   -1.57 3051 |  -23.21 3067 |  LSU New Orleans
3192  Josh Powell               =  -3.53      148  |   -1.78 3101 |   -1.75 3110 |  -36.90 3213 |  Alcorn
3193  Jinwoo Kim                =  -3.56      265  |   -1.61 3048 |   -1.95 3151 |  -16.00 2809 |  Navy
3194  Ben Kalonji               =  -3.60      177  |   -2.65 3213 |   -0.95 2686 |  -25.32 3119 |  Chicago St.
3195  Elijah Elliott            =  -3.63      190  |   -1.67 3070 |   -1.95 3152 |  -20.17 2971 |  North Florida
3196  Alvin Cole                =  -3.63      205  |   -2.90 3223 |   -0.73 2489 |  -27.34 3151 |  UMES
3197  Danny Stephens            =  -3.66      211  |   -2.34 3195 |   -1.33 2939 |  -17.39 2874 |  Western Ill.
3198  Bryan Akanmu              =  -3.68       70  |   -1.19 2836 |   -2.49 3214 |  -47.53 3232 |  Chicago St.
3199  Nicholas McLean           =  -3.71      160  |   -1.47 2991 |   -2.24 3196 |  -22.38 3044 |  Queens (NC)
3200  Aidan Richard             =  -3.74      274  |   -2.89 3222 |   -0.86 2586 |  -17.66 2885 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Pavle Stosic              =  -3.75      110  |   -1.63 3058 |   -2.12 3179 |  -34.61 3203 |  FDU
3202  James Jones               =  -3.78      171  |   -2.22 3182 |   -1.55 3046 |  -21.15 2997 |  Central Conn. St.
3203  Brandon Weston            =  -3.79      174  |   -1.92 3139 |   -1.87 3134 |  -17.66 2883 |  Southern Miss.
3204  Braylhan Thomas           =  -3.81      177  |   -2.21 3179 |   -1.60 3060 |  -34.66 3205 |  Alcorn
3205  Ries Naugle               =  -3.84      276  |   -1.90 3133 |   -1.94 3145 |  -13.92 2721 |  USC Upstate
3206  Jalen Tatum               =  -3.84      292  |   -1.95 3144 |   -1.89 3136 |  -36.60 3211 |  Ark.-Pine Bluff
3207  Bryce Baker               =  -3.86      264  |   -1.15 2814 |   -2.71 3219 |  -25.98 3132 |  Rider
3208  Saadiq Moore              =  -3.88      173  |   -2.27 3185 |   -1.61 3062 |  -30.34 3174 |  UMES
3209  Dayjaun Anderson          =  -3.91      331  |   -1.41 2966 |   -2.50 3215 |  -22.17 3035 |  ULM
3210  Grant Whitaker            =  -3.93      125  |   -1.16 2822 |   -2.77 3222 |  -31.95 3188 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Rayvon Griffith           =  -4.03      184  |   -0.30 2010 |   -3.72 3232 |  -22.99 3063 |  Cleveland St.
3212  Jesse Mcintosh            =  -4.05      121  |   -0.19 1876 |   -3.86 3233 |  -26.85 3146 |  William & Mary
3213  Daniel Dormu              =  -4.05      179  |   -1.81 3113 |   -2.23 3194 |  -33.91 3197 |  Southern U.
3214  Jahseem Felton            =  -4.08      135  |   -1.85 3126 |   -2.23 3193 |  -41.09 3224 |  Alcorn
3215  Marqueas Bell             =  -4.26      174  |   -1.78 3103 |   -2.48 3212 |  -25.06 3114 |  Southeast Mo. St.
3216  Trey Thomas               =  -4.27      253  |   -2.20 3175 |   -2.07 3171 |  -32.43 3192 |  Alcorn
3217  Carter Berg-McLean        =  -4.28      210  |   -2.52 3205 |   -1.76 3112 |  -24.59 3099 |  Loyola Maryland
3218  CJ Smith                  =  -4.33      217  |   -2.12 3167 |   -2.21 3191 |  -41.45 3225 |  Ark.-Pine Bluff
3219  Jaden Kempson             =  -4.33      211  |   -2.70 3216 |   -1.63 3071 |  -29.92 3170 |  Florida A&M
3220  Jai’chaunn Hayes          =  -4.34      231  |   -2.13 3169 |   -2.21 3190 |  -40.45 3222 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Jaden Miller              =  -4.37      153  |   -0.94 2662 |   -3.43 3231 |  -41.06 3223 |  Eastern Ill.
3222  Kalli Johnson             =  -4.38      159  |   -1.49 3002 |   -2.89 3225 |  -45.18 3229 |  Ark.-Pine Bluff
3223  Micah Bell                =  -4.39      158  |   -2.67 3214 |   -1.72 3101 |  -35.61 3209 |  Prairie View
3224  Trenton Ruth              =  -4.49      179  |   -2.22 3180 |   -2.27 3200 |  -28.92 3163 |  Stonehill
3225  MACALEAB.RICH             =  -4.50      139  |   -2.52 3206 |   -1.97 3158 |  -46.74 3230 |  Ark.-Pine Bluff
3226  Patrick O'Brien           =  -4.51      162  |   -3.51 3231 |   -1.00 2738 |  -31.30 3183 |  Bucknell
3227  Karris Bilal              =  -4.52      316  |   -2.79 3218 |   -1.72 3100 |  -24.83 3108 |  Texas Southern
3228  Clinton Efinda            =  -4.55      262  |   -1.80 3109 |   -2.75 3221 |  -19.61 2948 |  Canisius
3229  Malek Robinson            =  -4.78      255  |   -2.65 3212 |   -2.13 3180 |  -24.58 3098 |  Chicago St.
3230  Ma'Kye Taylor             =  -5.04      222  |   -3.43 3229 |   -1.61 3064 |  -37.71 3218 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Markus Blackwell          =  -5.09       98  |   -3.43 3228 |   -1.66 3083 |  -52.38 3233 |  Eastern Ill.
3232  Daisean Williford         =  -5.32      212  |   -2.58 3207 |   -2.74 3220 |  -31.98 3189 |  Florida A&M
3233  Creed Williamson          =  -6.72      256  |   -3.50 3230 |   -3.21 3230 |  -46.74 3231 |  Ark.-Pine Bluff
```
