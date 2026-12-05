# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-04. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 04 Friday, 1457 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 64+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.2 points
per 40 minutes; pace = 70.2 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Quinn Ellis               =  +6.74      302  |   +3.88    3 |   +2.85   12 |  +27.35   51 |  St. John's (NY)
   2  Tyler Tanner              =  +6.27      283  |   +2.78   38 |   +3.49    5 |  +32.03   16 |  Vanderbilt
   3  Andrej Stojakovic         =  +5.86      274  |   +4.88    1 |   +0.98  542 |  +32.12   14 |  Illinois
   4  Motiejus Krivas           =  +5.81      264  |   +3.66    7 |   +2.15   64 |  +25.57   81 |  Arizona
   5  Zavier Zens               =  +5.60      223  |   +3.62    8 |   +1.98  100 |  +34.99    6 |  Illinois
   6  Dedan Thomas Jr.          =  +5.60      270  |   +2.93   31 |   +2.67   21 |  +29.27   31 |  Houston
   7  Asim Djulovic             =  +5.34      243  |   +3.78    4 |   +1.57  222 |  +23.61  122 |  Butler
   8  Thijs De Ridder           =  +5.12      285  |   +3.13   21 |   +1.99   95 |  +25.06   89 |  Virginia
   9  Toni Bryant               =  +5.08      239  |   +2.44   77 |   +2.64   25 |  +32.96   11 |  Missouri
  10  Isaac Asuma               =  +5.05      279  |   +3.01   25 |   +2.04   85 |  +20.57  195 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Donovan Dent              =  +4.93      329  |   +2.09  138 |   +2.84   14 |  +23.28  127 |  LSU
  12  Austin Goosby             =  +4.86      245  |   +1.13  556 |   +3.73    2 |  +29.18   33 |  Texas
  13  Brady Koehler             =  +4.84      292  |   +3.74    6 |   +1.10  451 |  +19.01  251 |  Notre Dame
  14  Joseph Tugler             =  +4.83      217  |   +2.59   57 |   +2.24   51 |  +29.80   27 |  Houston
  15  Quentin Coleman           =  +4.82      243  |   +4.44    2 |   +0.39 1152 |  +29.12   34 |  Illinois
  16  Simon Majok               =  +4.82      139  |   +1.77  242 |   +3.05    7 |  +31.92   18 |  Nevada
  17  Cayden Boozer             =  +4.79      198  |   +1.95  176 |   +2.84   13 |  +26.01   72 |  Duke
  18  Jaeden Mustaf             =  +4.76      257  |   +1.81  223 |   +2.96    9 |  +29.02   36 |  Indiana
  19  Jermaine O'Neal Jr.       =  +4.70      142  |   +2.46   74 |   +2.24   52 |  +35.93    5 |  SMU
  20  Sebastian Williams-Adams  =  +4.68      216  |   +2.80   36 |   +1.89  128 |  +33.33   10 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Eric Dailey Jr.           =  +4.60      253  |   +2.54   59 |   +2.06   80 |  +26.80   63 |  UCLA
  22  Shelton Henderson         =  +4.60      302  |   +0.86  777 |   +3.74    1 |  +25.61   80 |  Miami (FL)
  23  Ethan Brown               =  +4.59      260  |   +3.26   14 |   +1.33  318 |  +30.40   24 |  Illinois
  24  Sam Lewis                 =  +4.57      286  |   +2.24  107 |   +2.33   42 |  +23.07  135 |  Virginia
  25  Tounde Yessoufou          =  +4.47      231  |   +2.00  157 |   +2.47   33 |  +26.69   65 |  St. John's (NY)
  26  Darren Harris             =  +4.44      267  |   +3.58   10 |   +0.86  649 |  +27.22   54 |  Indiana
  27  Tre Singleton             =  +4.41      240  |   +1.53  334 |   +2.88   11 |  +20.17  210 |  Iowa St.
  28  Amari Allen               =  +4.40      271  |   +2.45   75 |   +1.95  110 |  +13.84  500 |  Alabama
  29  J.P. Estrella             =  +4.39      246  |   +3.59    9 |   +0.80  710 |  +14.69  440 |  Michigan
  30  Alijah Arenas             =  +4.38      292  |   +2.69   44 |   +1.70  184 |  +21.00  183 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Baye Ndongo               =  +4.37      268  |   +2.26  103 |   +2.12   69 |  +20.41  204 |  Pittsburgh
  32  Michael Ruzic             =  +4.31      218  |   +2.33   92 |   +1.99   96 |  +28.68   40 |  LSU
  33  Chandler Bing             =  +4.29      229  |   +3.00   26 |   +1.30  334 |  +30.67   22 |  Vanderbilt
  34  Jeremy Dent-Smith         =  +4.28      245  |   +3.25   16 |   +1.03  508 |  +18.93  254 |  Saint Mary's (CA)
  35  Kael Combs                =  +4.26      135  |   +2.23  110 |   +2.03   88 |  +34.03    9 |  Iowa
  36  Pryce Sandfort            =  +4.25      246  |   +3.77    5 |   +0.48 1035 |  +22.96  137 |  Nebraska
  37  Jaylen Petty              =  +4.25      243  |   +2.03  152 |   +2.22   55 |  +25.83   77 |  UCLA
  38  Jalil Bethea              =  +4.21      178  |   +2.05  146 |   +2.16   63 |  +25.28   86 |  Pittsburgh
  39  Adam Clark                =  +4.15      254  |   +1.72  256 |   +2.43   36 |  +21.11  179 |  Ole Miss
  40  Tyran Stokes              =  +4.11      185  |   +1.65  278 |   +2.46   34 |  +24.64   99 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Isaiah Johnson            =  +4.10      262  |   +2.25  104 |   +1.85  138 |  +23.80  115 |  Texas
  42  Ace Glass III             =  +4.09      213  |   +2.24  109 |   +1.86  136 |  +32.20   12 |  Vanderbilt
  43  Tomislav Ivisic           =  +4.06      212  |   +3.24   17 |   +0.82  691 |  +32.12   15 |  Illinois
  44  Jeremy Fears Jr.          =  +4.05      233  |   +1.93  179 |   +2.12   68 |  +19.63  228 |  Michigan St.
  45  Brandon Williams          =  +4.04      164  |   +2.08  139 |   +1.96  107 |  +34.93    7 |  UCLA
  46  Chase Foster              =  +4.04      250  |   +2.71   42 |   +1.33  319 |  +20.40  206 |  Pittsburgh
  47  Urban Klavzar             =  +4.00      211  |   +2.67   46 |   +1.33  323 |  +17.95  298 |  Florida
  48  Mercy Miller              =  +3.99      242  |   +3.25   15 |   +0.74  756 |  +27.33   52 |  Houston
  49  Peter Bandelj             =  +3.97      208  |   +1.29  467 |   +2.68   19 |  +20.54  199 |  Nevada
  50  Luka Bogavac              =  +3.96      128  |   +2.53   61 |   +1.44  271 |  +30.42   23 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  David Punch               =  +3.93      250  |   +2.48   68 |   +1.45  266 |  +25.30   85 |  Texas
  52  Santiago Trouet           =  +3.90      170  |   +1.80  225 |   +2.10   71 |  +27.04   57 |  Ole Miss
  53  David Iweze               =  +3.90       96  |   +1.92  184 |   +1.99   97 |  +38.56    2 |  Cincinnati
  54  Jake Hall                 =  +3.90      223  |   +2.12  132 |   +1.78  161 |  +17.95  297 |  New Mexico
  55  Mo Dioubate               =  +3.90      227  |   +1.64  289 |   +2.26   49 |  +24.91   91 |  LSU
  56  Jalen Shelley             =  +3.89      227  |   +2.48   70 |   +1.41  282 |  +19.87  219 |  Texas A&M
  57  Jason Rivera-Torres       =  +3.86      216  |   +1.43  379 |   +2.43   37 |  +21.12  178 |  High Point
  58  Dra Gibbs-Lawhorn         =  +3.85      217  |   +1.89  196 |   +1.96  105 |  +23.28  126 |  Texas Tech
  59  Matas Vokietaitis         =  +3.84      235  |   +1.57  318 |   +2.27   48 |  +26.38   66 |  Texas
  60  Paul Djobet               =  +3.84      266  |   +2.75   39 |   +1.09  458 |  +25.97   73 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jonathan Powell           =  +3.84      325  |   +1.76  248 |   +2.08   75 |  +17.47  315 |  Pittsburgh
  62  Damarion Dennis           =  +3.83      157  |   +1.05  614 |   +2.78   16 |  +29.08   35 |  Texas Tech
  63  Thomas Haugh              =  +3.83      289  |   +3.07   23 |   +0.75  745 |  +12.34  599 |  Florida
  64  Ivan Kharchenkov          =  +3.82      283  |   +2.65   51 |   +1.17  409 |  +17.97  295 |  Arizona
  65  Trey Kaufman-Renn         =  +3.82      233  |   +0.92  737 |   +2.90   10 |  +21.33  172 |  Kansas
  66  Dovydas Butka             =  +3.82      275  |   +2.15  122 |   +1.67  189 |  +17.00  341 |  Boise St.
  67  Cooper Koch               =  +3.81      200  |   +1.93  181 |   +1.88  130 |  +25.97   74 |  Iowa
  68  Damon Wilkinson           =  +3.81      148  |   +2.08  140 |   +1.73  167 |  +28.70   39 |  Nebraska
  69  Cruz Davis                =  +3.80      275  |   +0.56 1033 |   +3.24    6 |  +20.80  189 |  Texas Tech
  70  Elijah Perryman           =  +3.80      148  |   +2.35   89 |   +1.45  265 |  +26.82   61 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  John Mobley Jr.           =  +3.79      288  |   +2.65   50 |   +1.14  434 |  +14.78  435 |  Ohio St.
  72  Juke Harris               =  +3.79      230  |   +1.01  639 |   +2.78   17 |  +18.76  259 |  Tennessee
  73  Caleb Holt                =  +3.79      289  |   +2.66   48 |   +1.13  442 |  +19.69  226 |  Arizona
  74  Keanu Dawes               =  +3.76      195  |   +1.78  235 |   +1.98  101 |  +23.94  111 |  Kansas
  75  Jordan Scott              =  +3.75      186  |   +1.60  307 |   +2.16   61 |  +19.07  246 |  Michigan St.
  76  Dallin Hall               =  +3.75      264  |   +3.05   24 |   +0.70  796 |  +24.40  103 |  Utah St.
  77  Jacob Walker              =  +3.75      242  |   +2.88   32 |   +0.87  645 |  +21.56  165 |  Oklahoma St.
  78  Layden Blocker            =  +3.75      214  |   +0.99  658 |   +2.75   18 |  +21.27  173 |  DePaul
  79  Sonny Wilson              =  +3.73      319  |   +2.79   37 |   +0.95  574 |  +15.50  409 |  South Fla.
  80  DJ Hall                   =  +3.69      251  |   +3.16   20 |   +0.53  982 |  +25.66   79 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Collin Chandler           =  +3.69      241  |   +3.21   19 |   +0.48 1040 |  +18.17  284 |  BYU
  82  Stefan Vaaks              =  +3.69      229  |   +2.49   67 |   +1.20  387 |  +29.59   30 |  Illinois
  83  Anthony Robinson II       =  +3.68      219  |   +1.98  165 |   +1.70  179 |  +22.78  140 |  Florida St.
  84  Robert Wright III         =  +3.66      123  |   +3.22   18 |   +0.44 1081 |  +29.60   29 |  BYU
  85  Patrick Ngongba           =  +3.66      247  |   +1.68  275 |   +1.98   99 |  +19.23  240 |  Duke
  86  Vincent Iwuchukwu         =  +3.65      220  |   +3.31   13 |   +0.34 1214 |  +19.02  250 |  Georgetown
  87  Jackson Shelstad          =  +3.64      291  |   +1.62  298 |   +2.02   89 |  +13.08  541 |  Louisville
  88  Ben Hammond               =  +3.62      245  |   +2.27  101 |   +1.35  313 |  +18.31  276 |  Virginia Tech
  89  Kellen Pickett            =  +3.59      248  |   +2.46   72 |   +1.13  443 |  +17.10  334 |  Wright St.
  90  Coen Carr                 =  +3.58      173  |   +1.91  189 |   +1.67  195 |  +20.89  186 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Rodney Rice               =  +3.58      302  |   +1.54  328 |   +2.03   86 |  +19.62  229 |  Southern California
  92  Robert Fields             =  +3.57      221  |   +2.66   47 |   +0.91  606 |  +27.60   48 |  Texas St.
  93  Jacob Cofie               =  +3.57      199  |   +1.22  513 |   +2.35   41 |  +23.67  120 |  Southern California
  94  Narcisse Ngoy             =  +3.56      119  |   +0.58 1017 |   +2.98    8 |  +26.23   68 |  Auburn
  95  Trevin Jirak              =  +3.56      132  |   +2.87   33 |   +0.69  816 |  +32.01   17 |  Iowa
  96  Na'jai Hines              =  +3.52      183  |   +2.50   65 |   +1.01  517 |  +19.18  242 |  UConn
  97  Tre White                 =  +3.51      258  |   +1.70  264 |   +1.82  147 |  +19.51  231 |  Kansas
  98  Braylon Mullins           =  +3.51      212  |   +2.33   90 |   +1.18  406 |  +16.79  351 |  UConn
  99  Mason Falslev             =  +3.50      257  |   +3.11   22 |   +0.39 1151 |  +24.33  105 |  Utah St.
 100  Ben Henshall              =  +3.48      191  |   +1.44  377 |   +2.04   84 |  +23.19  129 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Hampton Sanders           =  +3.47      199  |   +2.50   66 |   +0.97  551 |  +17.32  322 |  Columbia
 102  Antwone Woolfolk          =  +3.46      165  |   +1.28  470 |   +2.18   57 |  +20.09  211 |  Miami (OH)
 103  Martin Somerville         =  +3.45      161  |   +1.99  159 |   +1.46  262 |  +23.19  130 |  West Virginia
 104  Michael Gray Jr.          =  +3.44      154  |   +1.29  464 |   +2.16   62 |  +19.83  222 |  Wichita St.
 105  Dylan Mingo               =  +3.43      193  |   +1.91  191 |   +1.52  242 |  +20.62  193 |  Baylor
 106  Joe Philon III            =  +3.42      184  |   +1.64  283 |   +1.78  160 |  +28.33   42 |  UCLA
 107  Bryce Lindsay             =  +3.42      236  |   +2.16  118 |   +1.26  347 |  +23.86  113 |  Indiana
 108  Mason Williams            =  +3.42      211  |   +1.77  241 |   +1.65  202 |  +19.18  243 |  Seattle U
 109  Flory Bidunga             =  +3.42      242  |   +2.97   28 |   +0.45 1074 |  +13.98  490 |  Louisville
 110  Caleb Gaskins             =  +3.42      212  |   +1.03  628 |   +2.38   39 |  +30.15   25 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Brayden Shorter           =  +3.41      229  |   +0.99  657 |   +2.41   38 |  +24.86   93 |  Murray St.
 112  Seth Trimble              =  +3.40      235  |   +2.05  147 |   +1.36  306 |  +12.44  588 |  Louisville
 113  Evan Ipsaro               =  +3.40      180  |   +2.09  137 |   +1.31  326 |  +19.22  241 |  Miami (OH)
 114  Nasir Meyer               =  +3.39      231  |   +1.42  392 |   +1.97  103 |  +19.74  225 |  Wyoming
 115  Berke Buyuktuncel         =  +3.37      219  |   +2.25  105 |   +1.12  444 |  +27.68   46 |  Vanderbilt
 116  Warren Keel               =  +3.35      192  |   +1.95  175 |   +1.40  288 |   +9.05  844 |  Radford
 117  Adonis Ratliff            =  +3.32      173  |   +1.76  245 |   +1.56  226 |  +27.50   50 |  Southern California
 118  Xavion Staton             =  +3.32      223  |   +2.64   52 |   +0.68  826 |  +23.30  125 |  Oregon St.
 119  Ryan Prather Jr.          =  +3.31      249  |   +1.36  423 |   +1.95  109 |  +18.01  293 |  Iowa St.
 120  Ryder Frost               =  +3.31      122  |   +1.52  344 |   +1.79  157 |  +32.14   13 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Abdi Bashir Jr.           =  +3.30      227  |   +2.35   88 |   +0.95  570 |  +24.73   98 |  LSU
 122  Josh Clark                =  +3.29      120  |   +1.64  282 |   +1.65  201 |  +28.60   41 |  Marquette
 123  Blake Barkley             =  +3.29      178  |   +2.24  108 |   +1.05  488 |  +20.90  185 |  Grand Canyon
 124  Nojus Indrusaitis         =  +3.27      207  |   +1.94  177 |   +1.33  322 |  +15.79  387 |  California
 125  Tae Simmons               =  +3.27      184  |   +2.37   86 |   +0.90  610 |  +18.03  292 |  San Diego St.
 126  Ethan Roberts             =  +3.26      250  |   +1.36  418 |   +1.90  125 |  +17.62  312 |  Notre Dame
 127  Brent Bland               =  +3.26      162  |   +1.97  166 |   +1.29  337 |  +27.67   47 |  Miami (FL)
 128  JJ Mandaquit              =  +3.25      282  |   +1.82  215 |   +1.43  274 |  +17.72  306 |  Arizona
 129  Gavin Walsh               =  +3.25      248  |   +2.96   29 |   +0.29 1269 |  +13.50  521 |  UNCW
 130  Jordan Butler             =  +3.25      131  |   +1.58  316 |   +1.67  192 |  +20.56  197 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jayden Ross               =  +3.23      229  |   +1.67  277 |   +1.57  221 |  +15.65  402 |  UConn
 132  Kevair Kennedy            =  +3.23      291  |   +2.46   73 |   +0.77  732 |  +13.07  542 |  Wake Forest
 133  Chase McCarty             =  +3.20      150  |   +1.26  480 |   +1.94  114 |  +26.88   60 |  Houston
 134  Benjamin Bill             =  +3.18      217  |   +1.99  161 |   +1.20  399 |  +18.42  269 |  St. Bonaventure
 135  Tyler Tejada              =  +3.17      212  |   +1.59  310 |   +1.58  219 |  +19.45  235 |  Cincinnati
 136  Royce Parham              =  +3.16      246  |   +1.49  359 |   +1.68  186 |  +15.73  392 |  Marquette
 137  Moustapha Thiam           =  +3.16      196  |   +1.77  243 |   +1.39  289 |  +13.92  497 |  Michigan
 138  Cale Jacobsen             =  +3.16      206  |   +0.86  775 |   +2.29   44 |  +20.53  200 |  Nebraska
 139  Brian Carter Jr.          =  +3.15      200  |   +1.21  514 |   +1.94  116 |  +11.86  641 |  William & Mary
 140  Samet Yigitoglu           =  +3.15      205  |   +1.60  305 |   +1.54  230 |  +26.81   62 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Leroy Blyden Jr.          =  +3.14      258  |   +1.13  558 |   +2.01   91 |  +18.42  270 |  Kansas
 142  Chance Mallory            =  +3.14      291  |   +2.68   45 |   +0.46 1060 |  +19.48  233 |  Virginia
 143  Keyshawn Hall             =  +3.14      278  |   +2.36   87 |   +0.78  721 |  +21.10  180 |  St. John's (NY)
 144  Jamichael Stillwell       =  +3.14      150  |   +1.34  434 |   +1.80  154 |  +23.03  136 |  Texas Tech
 145  Kur Teng                  =  +3.13      125  |   +2.32   93 |   +0.81  695 |  +26.09   70 |  Michigan St.
 146  Armelo Boone              =  +3.12      209  |   +0.87  766 |   +2.25   50 |   +8.45  890 |  Western Ky.
 147  Lucas Morillo             =  +3.12       81  |   +1.81  219 |   +1.31  328 |  +44.83    1 |  Illinois
 148  Delrecco Gillespie        =  +3.12      215  |   +1.71  257 |   +1.40  285 |  +23.73  116 |  Houston
 149  Daniel Freitag            =  +3.12      213  |   +2.33   91 |   +0.79  718 |  +22.20  152 |  Oregon St.
 150  Miles Sadler              =  +3.11      221  |   +1.89  194 |   +1.22  374 |  +17.67  307 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Anthony Felesi            =  +3.11      250  |   +0.57 1028 |   +2.54   32 |  +19.39  236 |  Oklahoma St.
 152  Sadiq White Jr.           =  +3.09      203  |   +1.25  494 |   +1.85  140 |  +14.60  449 |  Syracuse
 153  Braden Huff               =  +3.09      220  |   +2.25  106 |   +0.84  667 |  +14.18  472 |  Gonzaga
 154  Jesse McCulloch           =  +3.08       90  |   +1.78  238 |   +1.30  331 |  +28.75   38 |  Michigan St.
 155  Churchill Abass           =  +3.08      124  |   +2.61   55 |   +0.46 1061 |  +18.98  253 |  UCF
 156  Dimp Pernell              =  +3.08      223  |   +1.35  429 |   +1.73  168 |  +26.73   64 |  Texas St.
 157  Acaden Lewis              =  +3.07      334  |   +1.06  602 |   +2.01   92 |  +22.35  150 |  Miami (FL)
 158  Isaac Garrett             =  +3.06      249  |   +2.13  127 |   +0.93  586 |  +18.58  265 |  High Point
 159  John Blackwell            =  +3.06      259  |   +1.00  650 |   +2.06   78 |  +17.00  340 |  Duke
 160  Trent Perry               =  +3.05      236  |   +0.40 1214 |   +2.66   23 |  +24.57  101 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Andrija Jelavic           =  +3.04      214  |   +1.79  233 |   +1.26  351 |  +16.13  370 |  Ohio St.
 162  Kashie Natt               =  +3.04      236  |   +2.12  133 |   +0.93  594 |  +19.33  237 |  Oklahoma St.
 163  Dante Allen               =  +3.04      279  |   +1.51  349 |   +1.53  238 |  +22.01  155 |  Miami (FL)
 164  MJ Collins                =  +3.04      238  |   +1.56  323 |   +1.48  255 |  +18.13  288 |  Cincinnati
 165  Dame Sarr                 =  +3.02      240  |   +0.96  689 |   +2.06   79 |  +18.15  287 |  Duke
 166  Lateef Patrick Jr         =  +3.01      247  |   +2.62   54 |   +0.39 1140 |  +12.91  556 |  Fordham
 167  Thomas Dowd               =  +3.01      206  |   +0.34 1278 |   +2.67   20 |  +15.72  393 |  Auburn
 168  Isaia Howard              =  +3.00      161  |   +1.54  332 |   +1.46  259 |  +24.30  106 |  Iowa
 169  Solomon Callaghan         =  +3.00      243  |   +2.13  129 |   +0.87  640 |  +24.00  110 |  Utah St.
 170  Jeremiah Wilkinson        =  +3.00      168  |   +0.90  745 |   +2.09   73 |  +22.30  151 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Jamichael Davis           =  +2.99      160  |   +2.41   79 |   +0.58  915 |  +17.37  318 |  Rutgers
 172  Jayden Reid               =  +2.99      311  |   +1.79  229 |   +1.20  393 |   +9.15  834 |  Memphis
 173  Dior Johnson              =  +2.98      304  |   +1.95  172 |   +1.03  506 |   +9.42  809 |  UCF
 174  Tamin Lipsey              =  +2.98      246  |   -0.53 2265 |   +3.51    4 |  +17.65  309 |  Iowa St.
 175  Nikola Kusturica          =  +2.98      253  |   +1.65  280 |   +1.33  321 |  +21.98  156 |  UCLA
 176  Derek Dixon               =  +2.95      298  |   +1.86  200 |   +1.09  459 |  +16.34  365 |  Arizona
 177  Kalek House               =  +2.95      199  |   +0.85  782 |   +2.09   74 |  +17.32  323 |  Xavier
 178  Mihailo Petrovic          =  +2.95      176  |   +1.08  590 |   +1.86  135 |  +15.39  412 |  Seton Hall
 179  Garrett Sundra            =  +2.95      215  |   +1.58  317 |   +1.37  298 |  +13.14  540 |  James Madison
 180  Somto Cyril               =  +2.94      207  |   +0.50 1108 |   +2.45   35 |  +26.30   67 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Trey Parker               =  +2.94      192  |   +0.95  705 |   +2.00   94 |  +15.85  381 |  Seton Hall
 182  Zaide Lowery              =  +2.93      134  |   +0.12 1527 |   +2.81   15 |  +20.93  184 |  Dayton
 183  Caden Hinker              =  +2.93      136  |   +2.43   78 |   +0.50 1019 |  +23.63  121 |  Lamar University
 184  Markus Burton             =  +2.92      256  |   +1.95  174 |   +0.97  552 |  +23.68  119 |  Indiana
 185  Jordan Burks              =  +2.92      205  |   +2.38   84 |   +0.54  976 |  +20.52  202 |  Oklahoma St.
 186  BJ Davis                  =  +2.91      271  |   +0.81  819 |   +2.11   70 |  +11.10  686 |  Creighton
 187  Wes Enis                  =  +2.91      288  |   +2.44   76 |   +0.47 1057 |  +10.87  706 |  Creighton
 188  Jaylen Crocker-Johnson    =  +2.91      239  |   +2.86   34 |   +0.05 1588 |  +16.92  345 |  Minnesota
 189  Davi Remagen              =  +2.91      205  |   +1.70  263 |   +1.21  381 |  +10.88  704 |  UT Martin
 190  Elijah Williams           =  +2.90      164  |   +1.82  214 |   +1.08  471 |  +21.65  160 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Kimani Hamilton           =  +2.90      233  |   +1.31  452 |   +1.59  214 |  +12.94  552 |  Mississippi St.
 192  Trent Pierce              =  +2.89      234  |   +1.76  246 |   +1.14  435 |  +24.58  100 |  Missouri
 193  Landen Joseph             =  +2.89      205  |   +1.14  549 |   +1.75  164 |  +15.36  414 |  Dayton
 194  Kingston Tosi             =  +2.89      209  |   +1.69  268 |   +1.19  400 |  +23.54  124 |  Utah St.
 195  Lincoln Williams          =  +2.88      138  |   +2.26  102 |   +0.62  879 |  +29.19   32 |  Illinois
 196  Braedan Lue               =  +2.86      144  |   +1.04  616 |   +1.82  145 |  +20.78  191 |  Tennessee
 197  Corey Hadnot II           =  +2.86      147  |   +0.96  693 |   +1.90  123 |  +29.88   26 |  Houston
 198  Luke Almodovar            =  +2.86      185  |   +2.30   96 |   +0.56  949 |  +11.97  631 |  Memphis
 199  Thierry Darlan            =  +2.85      200  |   +2.52   62 |   +0.33 1229 |  +13.84  499 |  Santa Clara
 200  Preston Edmead            =  +2.85      264  |   +2.99   27 |   -0.14 1821 |  +18.26  280 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Omari Witherspoon         =  +2.84      198  |   +0.19 1456 |   +2.65   24 |  +22.41  147 |  George Washington
 202  Amadou Seini              =  +2.84      121  |   +0.93  723 |   +1.91  120 |  +24.76   97 |  West Virginia
 203  Juan Fernández            =  +2.83      195  |   +1.75  250 |   +1.08  465 |  +17.60  313 |  South Carolina
 204  Brandon Bass Jr.          =  +2.83      151  |   +1.96  170 |   +0.87  646 |  +24.23  107 |  Florida St.
 205  Zak Smrekar               =  +2.82      271  |   +1.59  309 |   +1.23  372 |  +14.77  436 |  Boston College
 206  François Wibaut           =  +2.82      160  |   +1.38  405 |   +1.44  270 |  +19.87  220 |  Penn St.
 207  Austin Rapp               =  +2.82      172  |   +1.50  356 |   +1.32  325 |  +18.50  267 |  Wisconsin
 208  Jasper Johnson            =  +2.82      159  |   +0.83  800 |   +1.99   98 |  +15.78  389 |  Oregon
 209  Adrien Stevens            =  +2.81      239  |   +1.65  279 |   +1.17  412 |  +14.64  445 |  Marquette
 210  Quentin Jones             =  +2.81      287  |   +1.95  173 |   +0.86  658 |  +11.11  685 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  William Berg              =  +2.81      226  |   +1.54  331 |   +1.27  342 |  +15.36  417 |  Wichita St.
 212  Alex Condon               =  +2.81      257  |   +1.44  376 |   +1.37  301 |  +11.24  678 |  Florida
 213  Zymicah Wilkins           =  +2.81      123  |   +2.61   56 |   +0.19 1395 |  +27.05   56 |  NC State
 214  Isaiah Denis              =  +2.80      113  |   +1.38  409 |   +1.42  278 |  +21.36  171 |  North Carolina
 215  Tate Sage                 =  +2.78      142  |   +1.31  451 |   +1.47  258 |  +27.02   58 |  Iowa
 216  Chauncey Wiggins          =  +2.78      104  |   +2.02  154 |   +0.76  742 |  +19.56  230 |  Gonzaga
 217  Arden Conyers             =  +2.77      142  |   +1.14  552 |   +1.63  203 |  +19.08  245 |  Charlotte
 218  Jason Crowe Jr            =  +2.77      278  |   +1.81  221 |   +0.96  564 |  +24.37  104 |  Missouri
 219  Mason Bendinger           =  +2.77      119  |   +2.14  123 |   +0.62  871 |  +20.57  196 |  Western Mich.
 220  Mantas Juzenas            =  +2.77      314  |   +2.63   53 |   +0.13 1486 |  +14.47  457 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Taj DeGourville           =  +2.75      130  |   +0.74  877 |   +2.02   90 |  +25.86   76 |  Nebraska
 222  Will Hornseth             =  +2.75      207  |   +2.56   58 |   +0.18 1411 |  +25.33   84 |  Utah St.
 223  Javan Buchanan            =  +2.74      151  |   +0.94  708 |   +1.80  155 |  +20.80  188 |  West Virginia
 224  Sam Alexis                =  +2.74      164  |   +1.51  355 |   +1.23  370 |  +25.17   88 |  Indiana
 225  Roko Prkačin              =  +2.73      232  |   +1.68  273 |   +1.05  486 |  +16.35  363 |  Penn St.
 226  Jakai Newton              =  +2.73      238  |   +0.84  795 |   +1.89  127 |   +9.58  798 |  UMass Lowell
 227  Jayden Leverett           =  +2.72       78  |   +1.23  508 |   +1.50  249 |  +37.06    4 |  Vanderbilt
 228  Tru Washington            =  +2.72      264  |   +0.67  936 |   +2.05   82 |  +14.41  462 |  Xavier
 229  Seydou Traore             =  +2.72      145  |   +1.12  569 |   +1.60  210 |  +20.52  201 |  West Virginia
 230  Jack Stanton              =  +2.72      205  |   +1.52  340 |   +1.19  402 |   +9.06  843 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Armoni Zeigler            =  +2.71      283  |   +0.96  690 |   +1.75  163 |  +13.70  506 |  Boston College
 232  Robert Miller III         =  +2.70      168  |   +1.63  293 |   +1.07  476 |  +25.22   87 |  Miami (FL)
 233  Lachlan Crate             =  +2.70      181  |   +0.76  859 |   +1.94  115 |  +23.89  112 |  Murray St.
 234  Gavin Hightower           =  +2.69      186  |   -0.90 2638 |   +3.59    3 |  +14.60  450 |  Providence
 235  Tyler Boston              =  +2.66      258  |   +0.03 1625 |   +2.64   26 |  +15.50  408 |  Seattle U
 236  DJ Thomas                 =  +2.66      203  |   +0.69  917 |   +1.96  104 |  +18.42  268 |  TCU
 237  Jacobe Coleman            =  +2.64      219  |   +0.95  707 |   +1.69  185 |   +0.86 1516 |  Sam Houston
 238  Chance Gladden            =  +2.64      218  |   +3.50   11 |   -0.86 2605 |  +13.29  533 |  San Diego St.
 239  Elias Rapieque            =  +2.63      132  |   +0.10 1551 |   +2.54   31 |  +12.57  581 |  Loyola Chicago
 240  Layne Taylor              =  +2.63      313  |   +1.26  482 |   +1.37  302 |   +8.95  854 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Marcus Scurry             =  +2.63      142  |   +2.29   99 |   +0.34 1222 |  +13.16  539 |  SFA
 242  Daniel Culberson          =  +2.63       81  |   +1.42  391 |   +1.21  383 |  +21.14  175 |  CSUN
 243  Damari Wheeler-Thomas     =  +2.63      271  |   +2.22  111 |   +0.40 1127 |  +14.11  479 |  Boise St.
 244  Isiah Harwell             =  +2.62      194  |   +1.85  205 |   +0.77  735 |  +14.28  465 |  Gonzaga
 245  Christian Collins         =  +2.62       98  |   +1.81  218 |   +0.81  703 |  +30.92   20 |  Southern California
 246  Dillon Battie             =  +2.62      199  |   +2.07  141 |   +0.55  959 |  +14.11  478 |  Wichita St.
 247  Johann Grünloh            =  +2.61      304  |   +1.05  609 |   +1.56  223 |  +18.26  281 |  Virginia
 248  Christian Gurdak          =  +2.61      198  |   +2.12  131 |   +0.49 1030 |  +12.77  569 |  Rutgers
 249  Shaun Arnold              =  +2.61      152  |   +0.47 1137 |   +2.14   66 |  +15.99  378 |  Tennessee Tech
 250  Taylen Kinney             =  +2.60      231  |   +1.35  430 |   +1.26  352 |  +18.77  258 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Aaron McGee               =  +2.58      214  |   +1.69  271 |   +0.90  616 |  +14.37  463 |  Arkansas St.
 252  Andrea Holden             =  +2.58      203  |   +1.30  458 |   +1.28  338 |  +16.57  355 |  Wright St.
 253  Josh Hubbard              =  +2.58      295  |   +1.37  415 |   +1.21  382 |  +10.12  757 |  Mississippi St.
 254  George Kimble III         =  +2.56      144  |   +1.08  588 |   +1.48  256 |  +17.34  320 |  Auburn
 255  Braeden Carrington        =  +2.55      223  |   +1.69  266 |   +0.86  652 |  +14.65  444 |  Wisconsin
 256  Keitenn Bristow           =  +2.54      146  |   +1.19  528 |   +1.35  308 |  +16.98  342 |  Alabama
 257  Eduardo Klafke            =  +2.53      266  |   +2.73   40 |   -0.20 1896 |  +15.66  400 |  Butler
 258  Karson Templin            =  +2.53      190  |   +1.38  410 |   +1.15  424 |  +22.61  142 |  Utah St.
 259  Blake Harper              =  +2.51      240  |   +1.83  211 |   +0.69  817 |  +11.05  691 |  VCU
 260  Nikos Chitikoudis         =  +2.51      149  |   +0.24 1393 |   +2.27   47 |  +19.69  227 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Tristan Reed              =  +2.51      162  |   +1.71  260 |   +0.81  705 |  +14.88  430 |  Mississippi St.
 262  Connor May                =  +2.50      120  |   +0.83  805 |   +1.68  188 |  +12.64  577 |  Yale
 263  Rubén Prey                =  +2.49      231  |   +1.47  365 |   +1.01  518 |  +20.35  207 |  St. John's (NY)
 264  Rihards Vavers            =  +2.48      274  |   +1.91  190 |   +0.57  926 |   +9.02  848 |  Memphis
 265  Ahmad Nowell              =  +2.47      170  |   +2.03  151 |   +0.44 1087 |  +15.18  424 |  VCU
 266  Kolby King                =  +2.47      143  |   +1.33  437 |   +1.14  433 |  +17.05  336 |  Auburn
 267  Marcus Millender          =  +2.46      246  |   +2.01  155 |   +0.45 1068 |  +12.67  574 |  Georgia
 268  Magoon Gwath              =  +2.46      142  |   +1.03  631 |   +1.43  273 |  +22.59  143 |  DePaul
 269  Garwey Dual               =  +2.46      156  |   +1.72  254 |   +0.74  757 |  +11.91  636 |  Syracuse
 270  Vangelis Zougris          =  +2.46      250  |   +2.71   41 |   -0.25 1955 |  +15.31  421 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Jackson Fields            =  +2.46      239  |   +1.91  185 |   +0.55  969 |  +12.77  568 |  Georgia Tech
 272  Arafan Diane              =  +2.46      121  |   +0.80  828 |   +1.66  197 |  +30.72   21 |  Houston
 273  Ty Owens                  =  +2.45      209  |   +1.90  192 |   +0.55  955 |  +11.80  645 |  Tennessee Tech
 274  Jared Turner              =  +2.45      201  |   +1.81  220 |   +0.64  854 |  +12.06  619 |  Old Dominion
 275  Kamrin Oriol              =  +2.45      140  |   +1.61  301 |   +0.84  671 |  +17.14  330 |  Akron
 276  Emmanuel Manyuon          =  +2.45      254  |   +0.12 1534 |   +2.33   43 |   +9.93  773 |  Marshall
 277  Chris Tadjo               =  +2.45      183  |   +0.73  884 |   +1.72  175 |  +16.02  375 |  Santa Clara
 278  Leonardo Marangon         =  +2.44      141  |   +0.70  907 |   +1.74  166 |  +15.55  407 |  Providence
 279  Fredrick King             =  +2.44      105  |   +2.05  148 |   +0.39 1143 |  +17.21  326 |  Creighton
 280  Aidan Mahaney             =  +2.44      157  |   +2.11  134 |   +0.33 1241 |  +17.16  328 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Rylan Griffen             =  +2.44      219  |   +0.37 1242 |   +2.06   77 |  +13.89  498 |  Texas A&M
 282  Silas Demary Jr.          =  +2.43      235  |   +1.54  329 |   +0.89  620 |  +12.20  608 |  UConn
 283  Amari Evans               =  +2.43      174  |   +2.04  149 |   +0.39 1153 |  +26.09   71 |  Texas
 284  Aiden Sherrell            =  +2.42      260  |   +1.32  445 |   +1.11  450 |  +24.10  109 |  Indiana
 285  Damarius Owens            =  +2.42      130  |   +1.17  537 |   +1.25  361 |  +21.62  161 |  Marquette
 286  Amani Hansberry           =  +2.42      243  |   +2.53   60 |   -0.12 1797 |  +14.59  451 |  Virginia Tech
 287  Trent Lincoln             =  +2.41      115  |   +1.07  596 |   +1.33  317 |  +24.79   96 |  TCU
 288  Braeden Smith             =  +2.40      296  |   +2.41   80 |   -0.00 1657 |  +13.94  492 |  Notre Dame
 289  Josiah Sanders            =  +2.40       80  |   +1.55  324 |   +0.85  666 |  +12.04  621 |  Montana
 290  Isaac Williams            =  +2.40      196  |   +1.13  560 |   +1.27  343 |  +16.95  343 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Parker Gerrits            =  +2.40      201  |   +1.06  606 |   +1.34  314 |  +18.28  278 |  Wyoming
 292  Ilias Kamardine           =  +2.40      225  |   -0.22 1919 |   +2.61   27 |  +18.32  275 |  Ole Miss
 293  Brogan Madson             =  +2.39      153  |   +1.92  183 |   +0.48 1049 |  +11.45  667 |  St. Thomas (MN)
 294  Kaden Gumbs               =  +2.39      200  |   +1.23  503 |   +1.16  416 |  +24.89   92 |  Texas St.
 295  Ben Roseborough           =  +2.39      242  |   +1.99  160 |   +0.40 1131 |  +10.55  729 |  Towson
 296  Kahmare Holmes            =  +2.39      132  |   +1.46  370 |   +0.93  592 |  +24.23  108 |  DePaul
 297  Cam Hutson                =  +2.39      141  |   +1.83  209 |   +0.56  950 |  +18.38  273 |  Saint Louis
 298  Malik Presley             =  +2.39      110  |   +0.93  721 |   +1.45  264 |  +22.55  144 |  George Mason
 299  Kash Polk                 =  +2.38      157  |   +1.13  565 |   +1.25  353 |   +9.20  828 |  Jacksonville St.
 300  Kristian Payne            =  +2.38       94  |   +0.86  774 |   +1.52  244 |  +17.11  332 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Ade Popoola               =  +2.38      215  |   +1.77  240 |   +0.61  889 |  +16.35  364 |  DePaul
 302  Brandon Benjamin          =  +2.38      167  |   +0.22 1409 |   +2.16   60 |  +19.06  247 |  Boston College
 303  Lefteris Liotopoulos      =  +2.38      143  |   +0.85  788 |   +1.53  241 |  +23.71  117 |  St. John's (NY)
 304  Latrell Allmond           =  +2.37      131  |   +0.80  823 |   +1.57  220 |  +23.82  114 |  Oklahoma St.
 305  Tyler Bike                =  +2.37      279  |   -0.17 1862 |   +2.54   29 |   +6.87  987 |  New Hampshire
 306  Eemeli Yalaho             =  +2.37      147  |   +2.30   97 |   +0.07 1567 |  +20.59  194 |  NC State
 307  Justin Ray                =  +2.36      228  |   +2.66   49 |   -0.29 2003 |  +12.53  584 |  Wake Forest
 308  Tylik Weeks               =  +2.36      278  |   +0.80  825 |   +1.56  225 |   +8.79  866 |  Memphis
 309  Paul McNeil, Jr.          =  +2.36      284  |   +1.96  171 |   +0.40 1128 |  +16.06  374 |  NC State
 310  Koree Cotton              =  +2.36      197  |   +1.24  498 |   +1.12  445 |  +18.76  260 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Colin Porter              =  +2.35      107  |   +1.63  296 |   +0.73  771 |  +21.13  177 |  Marquette
 312  Kellen Thames             =  +2.35      200  |   +0.53 1077 |   +1.82  143 |  +14.17  473 |  Saint Louis
 313  Domen Petrovic            =  +2.35       74  |   +0.41 1201 |   +1.94  113 |  +25.55   82 |  Florida
 314  Tyler Betsey              =  +2.35      227  |   +2.16  117 |   +0.19 1400 |  +14.60  448 |  BYU
 315  Ilija Milijasevic         =  +2.34      212  |   +1.35  425 |   +0.99  534 |  +15.12  426 |  Wright St.
 316  Sebastian Wilkins         =  +2.34      162  |   +0.86  781 |   +1.48  254 |  +18.07  291 |  Duke
 317  Justin Pippen             =  +2.34      251  |   +2.16  116 |   +0.18 1415 |  +12.21  607 |  Ohio St.
 318  Baraka Okojie             =  +2.34      249  |   +0.44 1173 |   +1.90  121 |  +15.76  390 |  George Mason
 319  Jordan Ross               =  +2.34      209  |   +1.51  352 |   +0.83  678 |  +11.88  637 |  California
 320  Kenny Noland              =  +2.34      107  |   +1.08  595 |   +1.26  349 |  +19.93  217 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Mark Mitchell             =  +2.33      194  |   +1.83  213 |   +0.51 1007 |  +26.10   69 |  Missouri
 322  Rikus Schulte             =  +2.33      134  |   +1.26  486 |   +1.07  473 |  +17.10  333 |  Fordham
 323  Kyler Theophile           =  +2.33      178  |   +1.48  364 |   +0.85  663 |  +11.69  652 |  Kennesaw St.
 324  Dylan Grant               =  +2.32      162  |   +0.19 1453 |   +2.12   67 |  +15.32  420 |  Charlotte
 325  Gavin Ward                =  +2.31      178  |   +1.14  547 |   +1.16  415 |  +10.60  725 |  William & Mary
 326  Sananda Fru               =  +2.30      210  |   -0.26 1961 |   +2.55   28 |  +16.01  376 |  Marquette
 327  Darius Bivins             =  +2.30      237  |   +1.75  249 |   +0.54  972 |  +14.90  429 |  Saint Mary's (CA)
 328  Joey Chammaa              =  +2.30      272  |   +1.26  484 |   +1.04  499 |   +9.65  792 |  San Jose St.
 329  Jackson McAndrew          =  +2.30      162  |   +2.46   71 |   -0.17 1857 |  +15.09  427 |  Creighton
 330  KJ Lewis                  =  +2.29      210  |   +1.47  366 |   +0.82  686 |  +20.55  198 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Juslin Bodo Bodo          =  +2.29      122  |   +1.74  252 |   +0.55  966 |  +22.89  138 |  Baylor
 332  Austin Herro              =  +2.29      154  |   +1.58  313 |   +0.70  792 |   +8.91  859 |  St. Thomas (MN)
 333  Luigi Suigo               =  +2.28      200  |   +0.75  866 |   +1.53  237 |  +11.83  644 |  Villanova
 334  RJ Smith                  =  +2.28      139  |   +0.37 1243 |   +1.91  119 |  +18.24  282 |  UC Santa Barbara
 335  Arness Lawson             =  +2.28      167  |   +1.33  435 |   +0.95  575 |  +13.95  491 |  Duquesne
 336  Styles Phipps             =  +2.27      225  |   +0.57 1030 |   +1.70  181 |  +14.19  470 |  Nevada
 337  Renars Sondors            =  +2.26      121  |   +2.28  100 |   -0.02 1683 |  +20.40  205 |  Wyoming
 338  Gabriel Pozzato           =  +2.25      158  |   +1.69  265 |   +0.56  944 |  +20.23  209 |  Xavier
 339  Cavin Holden              =  +2.25      205  |   +1.86  203 |   +0.39 1144 |   +4.78 1133 |  Montana St.
 340  Braden East               =  +2.25      114  |   +1.51  350 |   +0.74  760 |  +28.77   37 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Isaac Carr                =  +2.25      223  |   +1.04  625 |   +1.21  384 |  +12.28  602 |  Wake Forest
 342  Owen Foxwell              =  +2.24      237  |   +1.42  389 |   +0.82  682 |  +13.31  532 |  Wisconsin
 343  Jason Schofield           =  +2.24      170  |   +1.52  347 |   +0.73  772 |  +11.03  693 |  Loyola Chicago
 344  Josiah Moseley            =  +2.24      130  |   -0.42 2154 |   +2.66   22 |  +24.82   95 |  Texas Tech
 345  Azavier Robinson          =  +2.24      171  |   +2.69   43 |   -0.45 2212 |  +23.16  132 |  UCLA
 346  JJ Andrews                =  +2.24      149  |   +1.27  477 |   +0.97  555 |  +17.03  338 |  Arkansas
 347  Brock Harding             =  +2.23      282  |   +1.64  286 |   +0.59  904 |  +12.79  567 |  TCU
 348  Stas Sivka                =  +2.23      128  |   +1.28  469 |   +0.95  571 |  +14.05  482 |  William & Mary
 349  Jacob Lanier              =  +2.22      101  |   +1.18  529 |   +1.04  498 |  +27.57   49 |  Nebraska
 350  Jalen Haynes              =  +2.22      262  |   +1.53  337 |   +0.70  801 |   +7.41  957 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Zayden High               =  +2.22      235  |   +0.84  794 |   +1.38  292 |  +16.13  371 |  South Fla.
 352  Nathan De Sousa           =  +2.22      108  |   +2.31   94 |   -0.09 1770 |  +18.21  283 |  Gonzaga
 353  Abass Bodija              =  +2.22      215  |   -0.06 1725 |   +2.28   46 |  +10.98  698 |  Fordham
 354  Braden Hausen             =  +2.21      255  |   +0.69  923 |   +1.53  239 |  +15.32  419 |  High Point
 355  Isaiah West               =  +2.21      148  |   +0.39 1226 |   +1.83  142 |   +9.70  786 |  Belmont
 356  Oziyah Sellers            =  +2.21      272  |   +1.25  495 |   +0.96  560 |  +13.31  531 |  SMU
 357  Ege Demir                 =  +2.21      131  |   +1.21  517 |   +1.00  525 |  +15.48  410 |  Duquesne
 358  Bobby Durkin              =  +2.21      231  |   +1.00  646 |   +1.20  388 |  +15.36  416 |  Minnesota
 359  Niccolo Moretti           =  +2.21      175  |   +1.70  262 |   +0.51 1009 |  +17.16  327 |  Lamar University
 360  Leon Bond III             =  +2.20       92  |   +0.41 1196 |   +1.79  158 |  +23.59  123 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Christian Bliss           =  +2.20      186  |   +0.36 1259 |   +1.84  141 |  +13.56  512 |  Stanford
 362  Jalen Stokes              =  +2.20      261  |   +0.98  675 |   +1.22  376 |   +7.72  933 |  UC Davis
 363  Joe Sterling              =  +2.19      124  |   +1.64  285 |   +0.55  953 |  +26.89   59 |  Texas
 364  PJ Haggerty               =  +2.19      290  |   +0.31 1319 |   +1.88  131 |  +13.07  543 |  Texas A&M
 365  Cole Franklin             =  +2.18      179  |   +1.04  621 |   +1.14  430 |   +9.87  777 |  North Texas
 366  ZZ Clark                  =  +2.17      159  |   +1.04  618 |   +1.13  437 |  +10.74  715 |  William & Mary
 367  Matas Deniusas            =  +2.17      190  |   +1.26  479 |   +0.90  609 |  +19.82  223 |  Rhode Island
 368  Mike McNair, Jr.          =  +2.15      215  |   +2.14  124 |   +0.01 1645 |  +10.66  720 |  Maryland
 369  Kyan Evans                =  +2.15      276  |   +0.94  717 |   +1.21  378 |  +13.36  529 |  Minnesota
 370  Dillan Shaw               =  +2.15      273  |   +1.37  416 |   +0.78  723 |  +14.33  464 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Jordan Pope               =  +2.15      251  |   +1.37  417 |   +0.78  724 |  +14.61  446 |  Texas A&M
 372  Garret Dutro              =  +2.15       71  |   +0.95  706 |   +1.20  395 |  +14.55  454 |  Montana
 373  Nick Janowski             =  +2.14      271  |   +0.56 1035 |   +1.58  218 |  +14.03  485 |  Davidson
 374  Rowan Brumbaugh           =  +2.14      167  |   +1.17  534 |   +0.97  557 |  +15.81  384 |  SMU
 375  Josiah Lake II            =  +2.14      269  |   +1.32  441 |   +0.81  696 |  +18.16  286 |  Oregon St.
 376  Tom Koppens               =  +2.14      209  |   +1.96  169 |   +0.17 1424 |   +8.74  873 |  CSU Bakersfield
 377  Tyshawn Archie            =  +2.14      103  |   +1.11  575 |   +1.02  510 |  +27.13   55 |  Texas A&M
 378  Dorian Grosber            =  +2.13      318  |   +1.47  367 |   +0.66  839 |   +2.01 1402 |  Northeastern
 379  Jacolb Fredson-Cole       =  +2.13      238  |   +1.85  204 |   +0.28 1292 |   +7.82  929 |  Georgia St.
 380  Alex Samodurov            =  +2.13       95  |   +0.91  739 |   +1.21  380 |  +21.89  159 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Kruz McClure              =  +2.12      178  |   -0.09 1752 |   +2.21   56 |  +17.93  299 |  DePaul
 382  Joel Foxwell              =  +2.12      263  |   +1.16  544 |   +0.97  558 |  +14.68  442 |  Arizona St.
 383  Alvaro Folgueiras         =  +2.12      236  |   +1.63  291 |   +0.48 1036 |  +10.77  712 |  Louisville
 384  Jarin Stevenson           =  +2.11      200  |   +0.62  981 |   +1.49  251 |  +10.98  699 |  North Carolina
 385  Bryson Tiller             =  +2.11      243  |   +1.14  548 |   +0.97  550 |  +22.72  141 |  Missouri
 386  Gicarri Harris            =  +2.11      195  |   +1.61  302 |   +0.50 1012 |  +12.10  616 |  Purdue
 387  Myles Colvin              =  +2.11      173  |   +1.29  466 |   +0.82  687 |  +17.48  314 |  Cincinnati
 388  Jalen Cox                 =  +2.10      108  |   +0.38 1228 |   +1.72  173 |  +27.78   45 |  Southern California
 389  Khaden Bennett            =  +2.10      228  |   +1.68  274 |   +0.42 1106 |  +16.51  357 |  Wyoming
 390  Joshua Dent               =  +2.10      308  |   +2.30   98 |   -0.20 1892 |  +12.71  571 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Antwane Daniels           =  +2.10      103  |   +0.20 1446 |   +1.90  124 |  +15.38  413 |  Kennesaw St.
 392  Dez White                 =  +2.10      128  |   +1.52  345 |   +0.58  919 |  +10.04  766 |  Temple
 393  Dorian Finister           =  +2.10      183  |   +0.42 1183 |   +1.67  190 |  +11.34  674 |  Charlotte
 394  Tyler Johnson             =  +2.10      188  |   +0.82  810 |   +1.28  339 |  +15.82  383 |  Virginia Tech
 395  Trey Green                =  +2.09      268  |   +2.12  130 |   -0.03 1697 |  +10.07  763 |  Saint Louis
 396  Marcus Spears Jr.         =  +2.09      200  |   +0.38 1231 |   +1.71  177 |  +21.48  169 |  Texas
 397  Jason Jakstys             =  +2.09       77  |   +1.70  261 |   +0.38 1158 |  +37.50    3 |  Illinois
 398  Shon Abaev                =  +2.08      190  |   +1.00  656 |   +1.08  464 |  +21.95  157 |  Florida St.
 399  Tim Ibukunoluwa           =  +2.08      329  |   +1.80  227 |   +0.27 1294 |   +5.24 1104 |  Siena
 400  Eric Dibami               =  +2.07      120  |   +1.15  546 |   +0.93  593 |  +18.10  290 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Dallas Washington         =  +2.06       84  |   +0.39 1215 |   +1.67  191 |  +11.39  669 |  UC Riverside
 402  Jax Kerr                  =  +2.06      133  |   +1.56  322 |   +0.50 1015 |  +17.97  294 |  Saint Louis
 403  Christian Hammond         =  +2.06      216  |   +2.04  150 |   +0.03 1620 |  +17.15  329 |  NC State
 404  Jaxon Prunty              =  +2.06      108  |   +1.22  510 |   +0.84  672 |   +8.63  877 |  Western Caro.
 405  Bol Agu                   =  +2.06      174  |   +0.29 1346 |   +1.77  162 |   +3.67 1231 |  FDU
 406  Will Heimbrodt            =  +2.05      268  |   +0.38 1227 |   +1.67  194 |  +14.03  484 |  Seattle U
 407  Tahj Staveskie            =  +2.05      214  |   +0.20 1441 |   +1.85  139 |  +11.77  648 |  Akron
 408  Terry Copeland Jr.        =  +2.05      125  |   +0.46 1149 |   +1.59  213 |  +17.35  319 |  Seton Hall
 409  Peyton Law                =  +2.05      161  |   +0.69  921 |   +1.36  305 |   +9.46  806 |  South Alabama
 410  Latrell Davis             =  +2.05      238  |   +2.06  143 |   -0.01 1677 |  +10.98  697 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Michael Cooper            =  +2.05      215  |   +1.03  630 |   +1.02  516 |  +10.36  746 |  California
 412  Mackenzie Mgbako          =  +2.04      256  |   +0.25 1381 |   +1.79  156 |  +14.66  443 |  Texas A&M
 413  Kory Mincy                =  +2.04      225  |   +1.08  591 |   +0.96  565 |  +14.78  434 |  South Carolina
 414  Trevan Leonhardt          =  +2.04      154  |   +2.15  121 |   -0.11 1791 |  +21.23  174 |  Nebraska
 415  Aiden Argabright          =  +2.04      271  |   +1.13  563 |   +0.91  608 |   +8.34  894 |  Richmond
 416  Martin Kalu               =  +2.03      172  |   +1.05  608 |   +0.98  546 |   +9.31  817 |  Col. of Charleston
 417  Lovro Urbiha              =  +2.03      201  |   +0.85  789 |   +1.18  405 |  +18.89  255 |  George Washington
 418  Blue Cain                 =  +2.02      280  |   +1.32  439 |   +0.70  793 |  +10.41  743 |  Georgia
 419  Jordan Frison             =  +2.02      201  |   +1.79  230 |   +0.23 1339 |  +13.28  536 |  Wichita St.
 420  Jayden Jones              =  +2.02      145  |   +0.41 1198 |   +1.61  207 |   -1.66 1759 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Chadlyn Traylor           =  +2.02      195  |   +1.42  396 |   +0.60  894 |  +16.49  358 |  Wright St.
 422  Darin Smith, Jr.          =  +2.02      143  |   +2.14  126 |   -0.12 1800 |  +15.71  396 |  Rutgers
 423  Dominick Stewart          =  +2.02      264  |   +1.36  421 |   +0.65  844 |   +8.09  906 |  Richmond
 424  Matthew Willenborg        =  +2.02      175  |   +1.47  369 |   +0.55  956 |   +9.66  791 |  Cal St. Fullerton
 425  Jace Whiting              =  +2.02      183  |   +1.55  327 |   +0.47 1056 |  +12.36  593 |  UTEP
 426  Martin Kheil              =  +2.01      133  |   +0.20 1439 |   +1.81  150 |  +10.77  711 |  Iona
 427  Justin Neely              =  +2.00      148  |   +2.40   82 |   -0.40 2154 |  +11.47  666 |  Colorado
 428  Ahmere Carson             =  +2.00      213  |   +0.89  758 |   +1.11  448 |   +0.19 1585 |  Green Bay
 429  Zach Philipkoski          =  +2.00      215  |   +1.55  326 |   +0.45 1076 |  +15.72  395 |  St. Bonaventure
 430  Jahari Long               =  +2.00      233  |   +0.27 1361 |   +1.73  171 |  +12.53  583 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Carmelo Pacheco           =  +2.00      179  |   +2.52   63 |   -0.52 2283 |   +9.58  799 |  UCF
 432  Christian Jeffrey         =  +2.00      165  |   -0.08 1750 |   +2.08   76 |  +10.49  734 |  Loyola Chicago
 433  Maxim Klitschko           =  +1.99      121  |   +0.83  802 |   +1.16  414 |  +12.96  550 |  East Carolina
 434  Caleb Williams            =  +1.99      145  |   +1.34  433 |   +0.65  847 |  +13.92  496 |  Auburn
 435  Mekhi Wallace             =  +1.99       74  |   +1.02  636 |   +0.97  554 |   +5.27 1101 |  A&M-Corpus Christi
 436  Reed Bailey               =  +1.99      103  |   +0.44 1167 |   +1.55  229 |  +24.83   94 |  St. John's (NY)
 437  Zacch Wiggins             =  +1.99      243  |   +1.13  561 |   +0.86  657 |   +9.27  821 |  Old Dominion
 438  Blake Ellwein             =  +1.99       64  |   +0.96  692 |   +1.03  503 |  +22.01  154 |  South Dakota St.
 439  Caden Wilkins             =  +1.99      169  |   +1.77  244 |   +0.22 1357 |   +9.03  846 |  St. Thomas (MN)
 440  Kamai Samuels             =  +1.98      191  |   +1.39  404 |   +0.60  900 |  +12.11  613 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Cord Stansberry           =  +1.98       66  |   +1.35  427 |   +0.63  865 |  +34.10    8 |  Missouri
 442  KJ Younger                =  +1.98      142  |   +0.56 1046 |   +1.42  279 |  +23.70  118 |  Texas St.
 443  Cooper Bowser             =  +1.98      212  |   +0.24 1398 |   +1.74  165 |  +13.23  538 |  Arkansas
 444  Talis Soulhac             =  +1.97      211  |   +0.25 1383 |   +1.72  172 |  +19.85  221 |  Murray St.
 445  DeWayne Brown II          =  +1.97      245  |   +0.10 1549 |   +1.87  133 |  +11.92  634 |  Tennessee
 446  Torey Alston              =  +1.97      196  |   +2.80   35 |   -0.83 2584 |  +11.99  628 |  VCU
 447  Elijah Crawford           =  +1.97      259  |   +1.20  520 |   +0.77  738 |  +10.47  738 |  Villanova
 448  Xaivian Lee               =  +1.97      167  |   -0.32 2035 |   +2.28   45 |  +14.13  476 |  Gonzaga
 449  Jake Wilkins              =  +1.96      188  |   +1.58  312 |   +0.37 1172 |  +11.99  627 |  California
 450  Emmanuel Kanga            =  +1.96      188  |   +0.59 1009 |   +1.37  299 |  +16.39  360 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Roman Siulepa             =  +1.96      138  |   +0.29 1336 |   +1.66  196 |  +21.50  167 |  Ole Miss
 452  Mading Kuany              =  +1.95       91  |   +0.76  857 |   +1.20  398 |  +19.04  249 |  Georgia
 453  Ishan Sharma              =  +1.95      266  |   +1.44  374 |   +0.51 1008 |  +10.04  767 |  Saint Louis
 454  Will Garlock              =  +1.95      116  |   +0.95  696 |   +0.99  532 |  +16.92  344 |  Wisconsin
 455  Mike Nwoko                =  +1.94      209  |   +0.94  715 |   +1.00  523 |  +14.55  455 |  Xavier
 456  Riley Allenspach          =  +1.94       99  |   +1.73  253 |   +0.21 1366 |  +22.51  145 |  Cincinnati
 457  Kennard Davis Jr.         =  +1.94      236  |   +0.94  710 |   +1.00  530 |  +21.38  170 |  Missouri
 458  Aziz Olajuwon             =  +1.94      228  |   +1.64  287 |   +0.30 1264 |   +9.81  780 |  Stanford
 459  Zvonimir Ivisic           =  +1.94      115  |   +0.36 1260 |   +1.58  216 |  +27.32   53 |  Illinois
 460  Tomislav Buljan           =  +1.93      186  |   +1.42  390 |   +0.51 1000 |  +11.71  650 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Promis N'Landu            =  +1.93      148  |   +0.63  967 |   +1.30  333 |  +23.26  128 |  George Washington
 462  Nick Dorn                 =  +1.92      194  |   +0.93  722 |   +0.99  535 |  +21.60  162 |  Miami (FL)
 463  Ousmane Ndiaye            =  +1.92      134  |   +1.78  239 |   +0.14 1476 |  +11.12  684 |  Kentucky
 464  Alex Steen                =  +1.92      148  |   +2.06  142 |   -0.15 1827 |  +20.78  190 |  Florida St.
 465  Davante Hackett           =  +1.92      150  |   +0.87  764 |   +1.04  493 |  +14.45  459 |  Tennessee Tech
 466  Brooks Bahr               =  +1.92      123  |   +1.11  577 |   +0.81  706 |  +17.83  303 |  BYU
 467  Donovan Atwell            =  +1.91      204  |   +0.18 1473 |   +1.73  169 |  +15.47  411 |  Texas Tech
 468  Jakub Szumert             =  +1.91      197  |   +0.78  846 |   +1.13  438 |  +17.10  335 |  SMU
 469  Jahmere Tripp             =  +1.90      195  |   +1.74  251 |   +0.16 1451 |  +17.84  301 |  Rhode Island
 470  Baba Oladotun             =  +1.90      145  |   +0.59 1004 |   +1.31  330 |  +13.52  518 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Zach Bleshoy              =  +1.90      222  |   +1.86  201 |   +0.04 1607 |   +7.57  945 |  Chattanooga
 472  DeMarcus Surratt          =  +1.90      179  |   +0.78  843 |   +1.12  446 |   -0.48 1657 |  Bellarmine
 473  Teodor Simic              =  +1.89      140  |   +0.74  873 |   +1.15  426 |   +9.53  801 |  UT Arlington
 474  Patton Pinkins            =  +1.89      211  |   +0.33 1290 |   +1.56  224 |  +18.40  272 |  Ole Miss
 475  Jonah Hinton              =  +1.89      231  |   +1.36  419 |   +0.53  986 |  +17.43  316 |  Rhode Island
 476  Xzayvier Brown            =  +1.89      217  |   +0.96  686 |   +0.93  591 |   +9.32  816 |  Oklahoma
 477  Kaspar Sepp               =  +1.89      169  |   +1.32  443 |   +0.57  934 |   +9.04  845 |  Cornell
 478  Brett Decker Jr.          =  +1.89      194  |   +1.50  357 |   +0.39 1154 |  +17.24  325 |  Baylor
 479  Adam Olsen                =  +1.89      189  |   +0.85  785 |   +1.03  502 |  +12.11  615 |  Auburn
 480  Elijah Fisher             =  +1.88      255  |   +1.03  629 |   +0.85  662 |  +10.04  765 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Andrija Grbovic           =  +1.88      123  |   +1.00  652 |   +0.88  632 |  +19.05  248 |  Oklahoma St.
 482  Josh Scovens              =  +1.88      286  |   +0.94  716 |   +0.94  580 |  +12.97  549 |  Davidson
 483  Jackson Keith             =  +1.88      187  |   +0.70  915 |   +1.18  407 |  +14.75  437 |  Davidson
 484  Divine Ugochukwu          =  +1.88      192  |   +0.17 1481 |   +1.70  182 |  +21.58  163 |  LSU
 485  Yanis Bamba               =  +1.88      142  |   -0.34 2070 |   +2.22   54 |   +4.06 1189 |  Maine
 486  Logan Carey               =  +1.88      126  |   +1.12  571 |   +0.76  743 |  +13.79  503 |  Saint Joseph's
 487  Drew Fielder              =  +1.87      191  |   +1.84  206 |   +0.02 1622 |   +9.50  803 |  Alabama
 488  Connor Igoe               =  +1.87      266  |   -0.19 1885 |   +2.06   81 |   +8.86  861 |  Columbia
 489  Sharron Young             =  +1.87      226  |   +0.49 1111 |   +1.37  296 |   +3.35 1261 |  Western Ky.
 490  Naithan George            =  +1.86      283  |   +0.63  965 |   +1.23  371 |  +14.61  447 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Quel'Ron House            =  +1.86      164  |   +1.78  237 |   +0.08 1547 |  +22.41  148 |  Texas St.
 492  Rodney Brown Jr.          =  +1.86      141  |   +0.79  836 |   +1.07  475 |  +13.60  511 |  Seton Hall
 493  Seven Spurlock            =  +1.85       99  |   +1.69  267 |   +0.16 1453 |  +11.87  639 |  Oregon
 494  Miles Byrd                =  +1.85      269  |   -0.03 1684 |   +1.88  132 |   +8.76  869 |  Providence
 495  KJ LaMonte                =  +1.85      178  |   +1.14  551 |   +0.71  788 |   +0.94 1508 |  Mercer
 496  Chris Davis Jr            =  +1.84      279  |   +1.64  284 |   +0.20 1388 |  +12.10  618 |  South Fla.
 497  Austin Maurer             =  +1.84      224  |   -0.39 2124 |   +2.23   53 |   +8.93  856 |  Stanford
 498  Ben Waller                =  +1.84      125  |   +1.48  362 |   +0.35 1201 |   +7.47  951 |  UC Riverside
 499  Dominic Eason             =  +1.83      122  |   +0.85  790 |   +0.99  540 |  +18.35  274 |  Lamar University
 500  London Jemison            =  +1.83      145  |   +1.88  198 |   -0.05 1729 |  +16.80  350 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Gavin Gores               =  +1.83      165  |   +0.29 1339 |   +1.53  234 |  +17.65  310 |  Wyoming
 502  Khadim Mboup              =  +1.83      141  |   +0.46 1148 |   +1.37  303 |  +16.29  367 |  BYU
 503  Brayden Fagbemi           =  +1.82       97  |   +0.21 1434 |   +1.62  205 |  +16.58  354 |  UC Davis
 504  RJ Keene                  =  +1.82       69  |   +0.58 1023 |   +1.25  360 |  +27.82   44 |  NC State
 505  Pharaoh Compton           =  +1.82      112  |   +1.61  300 |   +0.21 1377 |  +11.59  662 |  Oregon
 506  Jaylen Harrell            =  +1.81      231  |   +2.39   83 |   -0.58 2345 |   +2.10 1392 |  Washington St.
 507  Jahari Williamson         =  +1.81      211  |   +1.16  543 |   +0.65  843 |   +5.35 1097 |  Pepperdine
 508  EJ Horton                 =  +1.81       79  |   -0.36 2089 |   +2.16   59 |  +18.63  263 |  North Texas
 509  Mekhi Mason               =  +1.81      265  |   +1.38  411 |   +0.43 1098 |   +9.18  830 |  San Jose St.
 510  Brant Byers               =  +1.80      199  |   +0.36 1256 |   +1.44  269 |  +13.69  507 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Preston Squire            =  +1.80      201  |   +0.83  799 |   +0.97  556 |   +6.48 1018 |  Bowling Green
 512  Adrian Wooley             =  +1.80      275  |   +1.97  168 |   -0.17 1855 |   +9.07  842 |  Louisville
 513  Maper Maker               =  +1.80       85  |   +2.19  114 |   -0.40 2149 |  +22.43  146 |  Arkansas
 514  Nordin Kapic              =  +1.79      222  |   +0.57 1031 |   +1.22  375 |   +2.21 1378 |  Campbell
 515  Aleksas Bieliauskas       =  +1.79      196  |   +0.53 1080 |   +1.27  344 |  +14.20  468 |  South Carolina
 516  Noah Barnett              =  +1.79      237  |   +2.51   64 |   -0.72 2493 |   +3.14 1286 |  Vermont
 517  Xavier Edmonds            =  +1.78      209  |   +0.80  829 |   +0.99  537 |  +13.52  517 |  TCU
 518  Hudson Greer              =  +1.78      174  |   +0.24 1389 |   +1.53  236 |  +10.76  713 |  Creighton
 519  Jalen Reece               =  +1.77      125  |   +0.75  861 |   +1.02  514 |  +18.64  262 |  Texas A&M
 520  Benjamin Ahmed            =  +1.77      109  |   +0.74  876 |   +1.03  504 |  +23.16  133 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Dai Dai Ames              =  +1.76      196  |   +0.95  701 |   +0.81  699 |  +11.87  640 |  Tennessee
 522  Adrian Myers              =  +1.76      207  |   +0.30 1331 |   +1.46  260 |   +9.13  835 |  James Madison
 523  Arminas Vilkas            =  +1.75      167  |   +1.78  234 |   -0.03 1695 |   +9.29  819 |  UT Martin
 524  Shane Pendergrass         =  +1.75      133  |   +0.89  747 |   +0.86  653 |  +17.39  317 |  George Mason
 525  Pavle Nikolic             =  +1.75      120  |   -0.25 1958 |   +2.00   93 |  +19.48  232 |  Murray St.
 526  Felix Kossaras            =  +1.75      167  |   -0.06 1728 |   +1.82  148 |  +22.13  153 |  George Washington
 527  Jake Ensminger            =  +1.75      295  |   +0.65  950 |   +1.10  455 |   +9.48  804 |  Santa Clara
 528  Augustinas Kiudulas       =  +1.75      154  |   +0.04 1606 |   +1.70  178 |  +13.49  522 |  Western Mich.
 529  Derin Saran               =  +1.75      276  |   +2.48   69 |   -0.74 2503 |   +7.34  962 |  Richmond
 530  Ian Jackson               =  +1.75      241  |   +1.07  597 |   +0.67  830 |  +17.67  308 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Jake Fiegen               =  +1.74      285  |   +0.22 1417 |   +1.53  240 |   +9.97  770 |  Villanova
 532  Christian Brown           =  +1.73       68  |   +0.63  969 |   +1.10  454 |  +29.62   28 |  Ole Miss
 533  Jonathan Barton           =  +1.73      165  |   -0.66 2406 |   +2.38   40 |  +10.52  733 |  Towson
 534  Gabe Weis                 =  +1.72      104  |   +1.59  308 |   +0.13 1494 |  +10.15  755 |  Western Ky.
 535  Davion Thompson           =  +1.72      209  |   +1.69  272 |   +0.04 1602 |  +11.85  642 |  Arkansas
 536  Darrion Williams          =  +1.72      200  |   +1.01  642 |   +0.72  779 |  +15.25  422 |  Texas Tech
 537  CJ O'Hara                 =  +1.72      230  |   +0.83  803 |   +0.89  621 |  +12.79  565 |  Wright St.
 538  Jahnathan Lamothe         =  +1.72      189  |   +0.47 1139 |   +1.25  358 |   +9.94  772 |  UNCW
 539  Kaden House               =  +1.72      212  |   +1.22  512 |   +0.50 1022 |   +8.08  908 |  Maryland
 540  Kayden Mingo              =  +1.72      222  |   +0.82  812 |   +0.90  613 |  +11.98  630 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Ismaila Diagne            =  +1.72      186  |   +1.14  553 |   +0.58  920 |   +7.10  977 |  San Francisco
 542  Alex Dickeson             =  +1.71      220  |   +1.08  592 |   +0.63  860 |   +7.98  916 |  Colorado
 543  Uzziah Buntyn             =  +1.71      149  |   +1.60  304 |   +0.11 1521 |   +8.03  913 |  NIU
 544  Anthony Ponga             =  +1.71      179  |   +1.86  202 |   -0.15 1836 |   +7.42  956 |  Cal St. Fullerton
 545  Chris Loofe               =  +1.71      168  |   +0.99  663 |   +0.72  775 |  +11.05  692 |  Tulsa
 546  Malique Ewin              =  +1.71      165  |   +1.98  164 |   -0.27 1976 |   +8.53  884 |  Oregon
 547  Makaih Williams           =  +1.70      172  |   +1.06  605 |   +0.64  852 |  +15.96  379 |  Grand Canyon
 548  Qayden Samuels            =  +1.70      182  |   +1.93  180 |   -0.23 1932 |   +9.43  808 |  Alabama
 549  Marcus Johnson            =  +1.70      192  |   +1.47  368 |   +0.23 1340 |  +12.66  575 |  South Carolina
 550  Kobe McDowell-White       =  +1.70      266  |   +1.71  259 |   -0.01 1661 |   +5.19 1106 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Austin Swartz             =  +1.70      259  |   +0.62  982 |   +1.08  470 |   +7.84  928 |  Creighton
 552  Keyshuan Tillery          =  +1.70      292  |   +1.05  612 |   +0.65  849 |   +8.04  912 |  Charlotte
 553  Drew Cooper               =  +1.70      111  |   +1.29  465 |   +0.41 1121 |   +2.64 1337 |  Southeast Mo. St.
 554  Jaylen Lawal              =  +1.70      201  |   +0.71  905 |   +0.99  536 |   +9.57  800 |  Tulsa
 555  Benjamin Schuch           =  +1.70       70  |   +1.42  386 |   +0.27 1299 |  +28.01   43 |  New Mexico
 556  Franck Kepnang            =  +1.70       81  |   -0.24 1946 |   +1.93  117 |  +14.41  461 |  Kentucky
 557  Brandon Fussell           =  +1.69       92  |   +1.25  491 |   +0.44 1086 |  +11.65  657 |  Samford
 558  Noah Taitz                =  +1.69      133  |   +0.75  867 |   +0.94  578 |   +1.19 1484 |  Lindenwood
 559  Miro Little               =  +1.69      143  |   +0.65  951 |   +1.04  496 |  +15.15  425 |  UC Santa Barbara
 560  Jaden Henley              =  +1.69      228  |   -0.26 1970 |   +1.95  111 |  +12.80  564 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  James Scott               =  +1.68      247  |   +1.36  420 |   +0.32 1247 |  +10.41  742 |  Georgia
 562  Isaiah Elohim             =  +1.68      182  |   +1.20  523 |   +0.48 1045 |  +14.56  453 |  Virginia Tech
 563  Uriyah Rojas              =  +1.68      186  |   +1.50  358 |   +0.18 1414 |  +15.66  401 |  Wyoming
 564  Ryan Zan                  =  +1.67      260  |   -0.36 2091 |   +2.03   87 |   +6.23 1036 |  New Hampshire
 565  Billy Richmond III        =  +1.67      250  |   +1.17  540 |   +0.50 1010 |  +10.47  739 |  Arkansas
 566  Legend Smiley             =  +1.66      245  |   +2.20  113 |   -0.53 2304 |  +17.86  300 |  Oregon St.
 567  Trent Mosquera            =  +1.66      223  |   +0.98  666 |   +0.67  831 |   +9.67  790 |  Tennessee Tech
 568  Ben Defty                 =  +1.66      137  |   +0.59 1013 |   +1.07  474 |  +19.92  218 |  Arizona St.
 569  Chris Johnson             =  +1.65      209  |   +1.40  398 |   +0.25 1319 |  +18.17  285 |  Oregon St.
 570  Jasen Green               =  +1.65      155  |   +1.29  462 |   +0.36 1197 |   +8.93  855 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Mark Morano               =  +1.65      146  |   +0.06 1594 |   +1.59  212 |  +17.31  324 |  Syracuse
 572  Cameron Williams          =  +1.65       74  |   +0.41 1206 |   +1.24  364 |  +25.90   75 |  Duke
 573  Miles Heide               =  +1.65      141  |   -0.03 1685 |   +1.68  187 |  +15.64  404 |  Virginia Tech
 574  Courterius Scott          =  +1.65       82  |   +0.07 1580 |   +1.58  217 |  +13.71  505 |  SFA
 575  Justin Begg               =  +1.64      201  |   +1.05  613 |   +0.60  903 |   -1.30 1727 |  Sam Houston
 576  Ronnie Harrison           =  +1.64      182  |   +0.45 1163 |   +1.20  394 |   +3.34 1263 |  Washington St.
 577  Nolan Minessale           =  +1.64      146  |   -0.02 1670 |   +1.66  200 |  +16.66  353 |  Marquette
 578  Kameron Taylor            =  +1.64      255  |   +1.91  186 |   -0.27 1981 |  +16.51  356 |  Florida St.
 579  Eli Herbert               =  +1.64      227  |   +1.56  321 |   +0.08 1557 |   +4.54 1154 |  Liberty
 580  Chris Howell              =  +1.64      156  |   +1.26  488 |   +0.38 1163 |  +13.64  509 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Lamine Niang              =  +1.64       67  |   +0.33 1295 |   +1.31  329 |  +14.86  431 |  CSUN
 582  Jaden Brown               =  +1.63      119  |   +0.03 1617 |   +1.60  209 |  +12.69  573 |  Fairfield
 583  Mervedi Miteo             =  +1.63       84  |   +1.26  483 |   +0.37 1179 |  +19.10  244 |  Rutgers
 584  C.J. Cox                  =  +1.63      244  |   +1.98  163 |   -0.35 2094 |   +8.96  853 |  Purdue
 585  Jimmie Williams           =  +1.63      179  |   +1.01  644 |   +0.62  869 |  +12.34  600 |  Ohio St.
 586  CJ Brown                  =  +1.63      247  |   +0.64  957 |   +0.99  539 |  +14.71  439 |  High Point
 587  Ryan Moesch               =  +1.63      215  |   +0.62  983 |   +1.00  522 |  +10.08  759 |  Syracuse
 588  Tavari Johnson            =  +1.63      231  |   +1.09  584 |   +0.54  979 |   +7.24  966 |  Col. of Charleston
 589  Rakim Chaney              =  +1.63      233  |   +0.94  718 |   +0.69  811 |   +5.83 1064 |  Valparaiso
 590  Fawaz "Tacko" Ifaola      =  +1.62      139  |   +2.01  156 |   -0.39 2139 |  +11.84  643 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Denzel Aberdeen           =  +1.62      248  |   +1.79  232 |   -0.17 1859 |   +8.51  886 |  Florida
 592  BJ Plummer                =  +1.61      190  |   +0.03 1618 |   +1.58  215 |   -0.84 1690 |  North Florida
 593  Mason Williams            =  +1.61      160  |   +1.64  281 |   -0.03 1699 |   +8.90  860 |  Kentucky
 594  Nolan Adekunle            =  +1.61      229  |   +1.28  472 |   +0.34 1219 |  +18.27  279 |  Virginia
 595  Lino Mark                 =  +1.61      211  |   +1.80  224 |   -0.19 1886 |  +10.03  768 |  Rutgers
 596  Jakub Nečas               =  +1.61      192  |   +1.04  624 |   +0.58  923 |  +16.36  362 |  South Carolina
 597  Brigham Rogers            =  +1.61      239  |   -0.29 2008 |   +1.90  126 |  +18.99  252 |  Murray St.
 598  Michael Mora              =  +1.60      177  |   +1.32  442 |   +0.28 1288 |  +15.80  386 |  Wyoming
 599  Viljami Vartiainen        =  +1.60       64  |   +1.51  353 |   +0.09 1536 |  +25.52   83 |  UC Santa Barbara
 600  Ben Kopetzki              =  +1.60      252  |   +0.72  893 |   +0.88  630 |   +3.72 1226 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Corey Stephenson          =  +1.60      205  |   -0.19 1883 |   +1.79  159 |  +16.38  361 |  Ole Miss
 602  Jeremiah Anderson         =  +1.59      153  |   +0.54 1062 |   +1.05  487 |   +3.97 1198 |  Merrimack
 603  Cade Norris               =  +1.59      206  |   +1.63  294 |   -0.03 1701 |   +4.30 1172 |  Samford
 604  Jeremiah Jones            =  +1.59      135  |   +1.11  573 |   +0.48 1047 |  +17.84  302 |  Lamar University
 605  Elyjah Freeman            =  +1.59      207  |   +1.24  500 |   +0.35 1204 |  +21.13  176 |  Texas
 606  Riccardo Greppi           =  +1.59      141  |   -0.38 2120 |   +1.97  102 |   +0.85 1519 |  Sam Houston
 607  Timothy Bollin            =  +1.59      221  |   +0.33 1289 |   +1.25  356 |   +3.83 1212 |  Brown
 608  Fedor Zugic               =  +1.58      212  |   +0.42 1194 |   +1.17  410 |  +10.61  723 |  Santa Clara
 609  Patrick Wessler           =  +1.58      247  |   +1.90  193 |   -0.31 2033 |   +9.36  813 |  UNCW
 610  Kobi Pearson              =  +1.58       93  |   +0.98  669 |   +0.60  898 |  +12.57  582 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Terrence Hill Jr.         =  +1.58      236  |   -0.30 2013 |   +1.88  129 |  +11.68  654 |  Tennessee
 612  Colben Landrew            =  +1.58      225  |   +0.75  862 |   +0.83  680 |   +8.81  864 |  UConn
 613  London Praytor            =  +1.58      101  |   +0.32 1310 |   +1.26  345 |   +7.91  923 |  Montana St.
 614  King Grace                =  +1.58      167  |   +1.83  210 |   -0.25 1958 |  +11.32  675 |  Mississippi St.
 615  Marley Zeller             =  +1.58      104  |   +0.87  768 |   +0.71  787 |  +11.34  673 |  Cal St. Fullerton
 616  Luke Ertel                =  +1.58      142  |   +0.89  748 |   +0.68  823 |  +12.13  611 |  Purdue
 617  Jaquay Randolph           =  +1.58      285  |   +1.23  506 |   +0.34 1210 |   -0.41 1648 |  Portland St.
 618  Alex Mack                 =  +1.57      138  |   +0.31 1313 |   +1.26  350 |   -2.01 1795 |  Canisius
 619  Gregory Dunson Jr         =  +1.57       92  |   +1.20  524 |   +0.38 1166 |  +14.05  481 |  Colorado St.
 620  Dusty Stromer             =  +1.57      254  |   +1.17  539 |   +0.41 1124 |  +10.44  741 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Gabe Oldham               =  +1.57      153  |   +0.19 1462 |   +1.38  291 |   +4.73 1138 |  Drake
 622  Tayshawn Comer            =  +1.57      224  |   -0.30 2015 |   +1.87  134 |   +8.05  911 |  Washington
 623  Ben Bradford              =  +1.57      230  |   +0.75  864 |   +0.81  697 |   +7.14  975 |  Col. of Charleston
 624  Max Weisbrod              =  +1.57      272  |   +3.37   12 |   -1.80 3140 |   +3.69 1228 |  NIU
 625  Ryan Jackson, Jr.         =  +1.56       92  |   +0.87  769 |   +0.69  806 |  +15.58  406 |  UTEP
 626  Ilia Ermakov              =  +1.56      212  |   +1.30  455 |   +0.26 1314 |  +13.93  494 |  St. Bonaventure
 627  Darrel Yepdo              =  +1.56      162  |   +1.22  509 |   +0.34 1220 |   +4.12 1186 |  Vermont
 628  Brenen Lorient            =  +1.55      188  |   +1.59  311 |   -0.04 1709 |  +14.82  433 |  West Virginia
 629  Kevin Patton Jr.          =  +1.55      140  |   +1.37  414 |   +0.18 1417 |   -0.40 1646 |  Bethune-Cookman
 630  Andrew Meadow             =  +1.55      189  |   +1.57  319 |   -0.02 1686 |   +6.79  992 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Dylan Williamson          =  +1.55      228  |   +0.33 1298 |   +1.22  377 |  +16.33  366 |  Rhode Island
 632  Isaiah Brown              =  +1.55       84  |   +0.96  687 |   +0.59  910 |  +11.03  694 |  Howard
 633  Hayden Tibbits            =  +1.55      306  |   +1.30  459 |   +0.25 1324 |   +4.76 1135 |  St. Thomas (MN)
 634  Mike James                =  +1.54      255  |   -0.31 2028 |   +1.85  137 |  +12.89  557 |  South Fla.
 635  Izan Almansa              =  +1.54      155  |   +0.59 1005 |   +0.95  576 |   +9.84  778 |  Gonzaga
 636  Anthony Brown Jr          =  +1.54      146  |   +0.48 1127 |   +1.06  482 |  +21.54  166 |  Vanderbilt
 637  Efrem Johnson             =  +1.54      140  |   +2.02  153 |   -0.48 2240 |  +14.08  480 |  Virginia Tech
 638  Martin Carrere            =  +1.54       91  |   +0.98  671 |   +0.56  951 |  +25.00   90 |  Virginia
 639  Fred Payne                =  +1.53      213  |   +2.94   30 |   -1.41 3004 |   +6.64 1005 |  Oregon
 640  Brayden Gross             =  +1.53      159  |   +1.97  167 |   -0.44 2195 |   +4.06 1190 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Vaughn Weems              =  +1.53      228  |   +1.00  653 |   +0.53  981 |  +10.98  696 |  Nevada
 642  Aleks Alston              =  +1.53      147  |   +0.64  958 |   +0.89  623 |   +9.01  850 |  UAB
 643  Mekhi Lowery              =  +1.53      218  |   +0.49 1118 |   +1.04  494 |   +8.65  876 |  UIC
 644  Elijah Jones              =  +1.52      182  |   +0.21 1423 |   +1.31  327 |  +15.23  423 |  George Mason
 645  Andrew Alekseyenko        =  +1.52      217  |   +0.17 1480 |   +1.35  312 |   +2.41 1361 |  Colgate
 646  CHRIS.JONES               =  +1.52       89  |   +0.57 1032 |   +0.95  569 |  +16.00  377 |  Georgia St.
 647  Tanner Toolson            =  +1.51      222  |   +2.21  112 |   -0.70 2463 |  +13.51  520 |  TCU
 648  Justin Nordin             =  +1.51      117  |   +0.02 1633 |   +1.49  250 |   +0.73 1527 |  Navy
 649  Gustav Winther            =  +1.51      136  |   +1.43  382 |   +0.08 1546 |   +4.34 1170 |  Evansville
 650  Quante Berry              =  +1.51      150  |   +1.14  554 |   +0.37 1176 |  +15.72  394 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Enel St. Bernard          =  +1.51      199  |   +0.98  668 |   +0.52  990 |   -1.72 1765 |  Sam Houston
 652  Tunde Vahlberg Fasasi     =  +1.51      182  |   +0.95  700 |   +0.56  948 |  +13.28  537 |  New Mexico
 653  Amarion Dickerson         =  +1.51      165  |   +1.33  436 |   +0.17 1425 |  +12.34  598 |  Grand Canyon
 654  David Douglas Jr.         =  +1.51      253  |   +2.15  120 |   -0.65 2418 |   +4.10 1187 |  NIU
 655  Jan Vide                  =  +1.50       86  |   +0.58 1018 |   +0.92  596 |  +22.40  149 |  Virginia
 656  Donovan Criss             =  +1.50      124  |   +0.42 1184 |   +1.08  467 |  +15.84  382 |  UTEP
 657  Gavin Sykes               =  +1.50      195  |   +0.43 1177 |   +1.06  479 |  +11.69  651 |  TCU
 658  Alex Wilkins              =  +1.49      209  |   +1.42  387 |   +0.07 1561 |   +5.53 1084 |  Kentucky
 659  Teagan Moore              =  +1.49      211  |   +0.38 1234 |   +1.11  447 |   +3.44 1253 |  Western Ky.
 660  AJ Bates                  =  +1.49      102  |   +0.12 1528 |   +1.37  297 |  +23.17  131 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Elisee Assui              =  +1.49      182  |   +1.09  586 |   +0.41 1126 |  +16.08  373 |  Florida St.
 662  Frankquon Sherman         =  +1.49      180  |   +0.53 1070 |   +0.96  562 |  +14.86  432 |  High Point
 663  Braden Pierce             =  +1.49      154  |   -0.03 1680 |   +1.52  243 |   +9.89  774 |  Col. of Charleston
 664  Chase Thompson            =  +1.49      234  |   +0.92  735 |   +0.57  929 |   +5.54 1083 |  Clemson
 665  Tyler Perkins             =  +1.49      284  |   -0.23 1932 |   +1.71  176 |   +8.33  895 |  Villanova
 666  DeShawn Harris-Smith      =  +1.48      229  |   +0.82  809 |   +0.66  837 |   +2.80 1319 |  Delaware
 667  Jacob Dar                 =  +1.48      286  |   +0.81  818 |   +0.68  827 |   +3.36 1260 |  Rice
 668  Rob Lee Jr.               =  +1.48      137  |   +0.74  878 |   +0.74  753 |  +12.88  558 |  Western Mich.
 669  Roman Domon               =  +1.48      313  |   +0.33 1288 |   +1.14  428 |  +16.24  368 |  Murray St.
 670  Amael L'Etang             =  +1.48      217  |   +0.71  902 |   +0.77  736 |  +10.63  722 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Mason Klabo               =  +1.48      170  |   +1.84  207 |   -0.36 2108 |   +5.42 1091 |  Illinois St.
 672  Gus Yalden                =  +1.47       78  |   +0.31 1317 |   +1.16  420 |  +12.36  594 |  Vermont
 673  Jaydon Young              =  +1.47      119  |   +0.37 1250 |   +1.10  452 |  +14.46  458 |  North Carolina
 674  Jaland Lowe               =  +1.47      312  |   +1.42  385 |   +0.04 1596 |  +10.46  740 |  Georgetown
 675  Peyton McCollum           =  +1.47      119  |   +1.61  303 |   -0.14 1816 |  +21.50  168 |  Iowa
 676  Ernas Valauskas           =  +1.46      100  |   +0.66  942 |   +0.81  704 |  +11.61  660 |  Dartmouth
 677  CJ Worsham                =  +1.46      105  |   +1.11  574 |   +0.35 1205 |   -0.25 1630 |  A&M-Corpus Christi
 678  Jojo McIver               =  +1.46      162  |   +0.59 1007 |   +0.87  644 |   +7.87  927 |  Colorado St.
 679  Curtis Givens III         =  +1.46       98  |   +0.22 1406 |   +1.24  367 |  +16.91  346 |  Ohio St.
 680  Kanon Catchings           =  +1.46      262  |   +0.25 1385 |   +1.21  379 |   +8.45  889 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  DANIEL.JAMES              =  +1.46       83  |   +0.44 1171 |   +1.02  513 |  +10.08  760 |  Central Conn. St.
 682  Grayson Grove             =  +1.46      179  |   +1.76  247 |   -0.30 2013 |  +14.59  452 |  Minnesota
 683  Cooper Campbell           =  +1.46      250  |   +1.43  378 |   +0.02 1630 |   +3.98 1197 |  Liberty
 684  Josh Ward                 =  +1.45      208  |   +1.12  567 |   +0.33 1228 |   +4.87 1129 |  Cal St. Fullerton
 685  Beckett Currie            =  +1.45      277  |   +1.29  463 |   +0.16 1449 |   +1.24 1480 |  Lafayette
 686  Kanaan Carlyle            =  +1.45      270  |   +1.49  360 |   -0.04 1704 |   +6.28 1032 |  Fla. Atlantic
 687  Ted Neal                  =  +1.45      131  |   +0.40 1209 |   +1.05  491 |   +7.64  942 |  App State
 688  Nikas Stuknys             =  +1.45      117  |   +1.07  599 |   +0.38 1167 |   +9.75  783 |  UT Martin
 689  Samis Calderon            =  +1.45      217  |   +0.53 1068 |   +0.91  602 |  +11.26  676 |  Butler
 690  Jaden Matingou            =  +1.44      157  |   +0.22 1418 |   +1.22  373 |   +6.37 1023 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Bryce Slay                =  +1.44      292  |   +0.89  749 |   +0.55  965 |   +6.83  990 |  Marshall
 692  Jaxson Thompson           =  +1.44      265  |   +1.62  299 |   -0.18 1871 |   +3.76 1221 |  Rice
 693  Andrew Phillips           =  +1.43      137  |   +1.23  505 |   +0.20 1387 |  +20.06  213 |  George Washington
 694  Jerrell Colbert           =  +1.43       69  |   +0.66  944 |   +0.77  731 |  +11.68  653 |  McNeese
 695  Chuck Bailey III          =  +1.42      169  |   +1.08  589 |   +0.34 1217 |   +6.55 1012 |  Delaware
 696  Corneilous Williams       =  +1.42      132  |   +2.40   81 |   -0.98 2725 |   +9.25  823 |  Memphis
 697  Josh Omojafo              =  +1.42      199  |   +0.90  743 |   +0.51  999 |  +12.00  626 |  South Fla.
 698  Sergej Macura             =  +1.42       73  |   +0.81  815 |   +0.61  887 |  +31.91   19 |  UCLA
 699  Cam Miles                 =  +1.41      271  |   +1.53  338 |   -0.11 1792 |   +6.21 1040 |  UNLV
 700  Caleb Steger              =  +1.41       71  |   +1.05  615 |   +0.37 1184 |  +25.83   78 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Devin Royal               =  +1.41      275  |   +0.61  990 |   +0.80  709 |   +9.27  822 |  Villanova
 702  Baron Walker              =  +1.41       67  |   +0.41 1199 |   +0.99  531 |  +19.24  239 |  Butler
 703  Montana Wheeler           =  +1.41      127  |   +1.17  538 |   +0.23 1337 |   +5.37 1096 |  Kansas St.
 704  Lase Olalere              =  +1.41      217  |   +0.40 1212 |   +1.01  521 |   +3.46 1250 |  Charleston So.
 705  David Tubek               =  +1.40      198  |   +1.10  581 |   +0.31 1260 |   -1.66 1758 |  USC Upstate
 706  Trey Pearson              =  +1.40      107  |   -0.06 1719 |   +1.46  261 |  +20.42  203 |  High Point
 707  Jachai Cantave            =  +1.40       64  |   -0.15 1838 |   +1.55  227 |  +14.49  456 |  New Mexico St.
 708  Quan Lax                  =  +1.40       99  |   +0.93  724 |   +0.47 1052 |   -0.16 1626 |  North Ala.
 709  Garrett Johnson           =  +1.40      231  |   +1.91  188 |   -0.52 2278 |  +12.10  617 |  South Fla.
 710  Brewer Carruth            =  +1.40       91  |   -0.30 2020 |   +1.70  183 |   +6.58 1010 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Eric Mahaffey             =  +1.40      154  |   +0.52 1081 |   +0.87  642 |  +13.93  495 |  Cincinnati
 712  Brad Longcor III          =  +1.39      248  |   +1.44  375 |   -0.05 1718 |  +10.05  764 |  Santa Clara
 713  Khoi Thurmon              =  +1.39      123  |   +0.13 1517 |   +1.26  348 |  +10.68  718 |  Old Dominion
 714  Elzie Harrington          =  +1.39      233  |   +0.96  691 |   +0.43 1099 |   +9.64  794 |  San Diego St.
 715  CJ Shaw                   =  +1.39      156  |   +0.44 1172 |   +0.95  567 |  +14.01  488 |  UC Santa Barbara
 716  Ari Fulton                =  +1.39      218  |   +0.70  911 |   +0.68  818 |  +13.51  519 |  St. Bonaventure
 717  Josiah Cunningham         =  +1.38      170  |   +1.31  448 |   +0.07 1565 |  +10.13  756 |  Columbia
 718  Brayden Young             =  +1.38      159  |   -0.57 2308 |   +1.96  108 |   +4.03 1193 |  Northeastern
 719  Elijah Price              =  +1.38      237  |   +0.89  757 |   +0.49 1028 |  +10.39  745 |  Nevada
 720  Obinna Ekezie Jr.         =  +1.38      127  |   +0.57 1026 |   +0.81  702 |  +12.85  561 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Rueben Chinyelu           =  +1.38      210  |   +2.38   85 |   -1.00 2747 |   +9.13  836 |  Florida
 722  Sebastian Rancik          =  +1.38      269  |   +1.81  222 |   -0.43 2191 |  +16.12  372 |  Florida St.
 723  Shane Cherry              =  +1.37      164  |   +0.88  761 |   +0.50 1023 |   -0.12 1619 |  Mercer
 724  Torian Lee                =  +1.37       73  |   +0.44 1170 |   +0.93  583 |   +8.74  872 |  UC Irvine
 725  Terrence Hayes Jr.        =  +1.37       66  |   +0.44 1169 |   +0.93  589 |  +17.74  305 |  Wright St.
 726  Amare Bynum               =  +1.37      286  |   +1.54  333 |   -0.17 1858 |   +9.64  793 |  Ohio St.
 727  Kyler Fox                 =  +1.36       65  |   +0.99  660 |   +0.37 1173 |  +21.57  164 |  Tennessee Tech
 728  Sean Jones                =  +1.36      279  |   +0.37 1241 |   +0.98  544 |   +1.31 1474 |  Toledo
 729  Dasonte Bowen             =  +1.36      263  |   +1.38  408 |   -0.02 1688 |  +12.42  590 |  Penn St.
 730  Victor Payne              =  +1.35      118  |   +0.78  844 |   +0.58  921 |   +4.29 1175 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Derwin Hodge              =  +1.35      117  |   +0.80  820 |   +0.55  958 |   +4.16 1181 |  South Carolina St.
 732  Xabi Lopez                =  +1.35       69  |   +1.21  515 |   +0.14 1475 |  +11.57  663 |  Abilene Christian
 733  RJ Johnson                =  +1.35      226  |   +0.56 1044 |   +0.79  713 |   +8.31  896 |  Mississippi St.
 734  Taylor Bol Bowen          =  +1.35      122  |   +0.83  801 |   +0.52  991 |  +12.61  580 |  Oregon
 735  Ian Platteeuw             =  +1.34      219  |   +0.05 1603 |   +1.30  335 |  +12.79  566 |  Davidson
 736  Pop Isaacs                =  +1.34      230  |   +0.68  928 |   +0.66  840 |   +8.49  887 |  Oklahoma
 737  Grant Randall             =  +1.34      250  |   +0.89  750 |   +0.45 1075 |   +9.51  802 |  Dayton
 738  Trent Egbiremolen         =  +1.34      331  |   +1.53  336 |   -0.19 1884 |   +3.47 1248 |  Siena
 739  Jayson Petty              =  +1.34      164  |   +0.70  906 |   +0.63  858 |   -0.11 1618 |  Central Mich.
 740  Jevon Porter              =  +1.34      251  |   +1.71  258 |   -0.37 2116 |   +6.99  983 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Okku Federiko             =  +1.34      216  |   +0.50 1103 |   +0.84  674 |   +5.76 1068 |  Northwestern
 742  Jeremiah Jackson          =  +1.33      265  |   +1.54  330 |   -0.21 1907 |   +5.00 1118 |  Southern Ill.
 743  Jalen Jackson             =  +1.33      291  |   +1.04  620 |   +0.29 1268 |  +11.64  658 |  Butler
 744  Austin Parks              =  +1.33      164  |   +0.34 1282 |   +0.99  533 |   +5.38 1095 |  Toledo
 745  Isaiah Watts              =  +1.33      187  |   +0.69  919 |   +0.64  855 |   +4.57 1149 |  UTSA
 746  Matt Mayock               =  +1.33      231  |   +1.52  346 |   -0.19 1877 |   +3.96 1201 |  American
 747  Justin Kirby              =  +1.33      176  |   +0.34 1274 |   +0.99  541 |  +12.18  609 |  Miami (OH)
 748  Sam Hughes                =  +1.33      261  |   +0.65  947 |   +0.67  829 |   +3.74 1223 |  Boston U.
 749  Caleb Williams            =  +1.33      201  |   +1.17  535 |   +0.15 1457 |  +13.03  546 |  Georgetown
 750  Joaquim Boumtje Boumtje   =  +1.33      205  |   +0.28 1357 |   +1.05  489 |  +12.81  563 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Braeden Shrewsberry       =  +1.32      279  |   +2.31   95 |   -0.98 2727 |  +10.73  716 |  Notre Dame
 752  Reid Cason                =  +1.32      123  |   +0.50 1100 |   +0.82  688 |  +12.97  548 |  UTEP
 753  Isaac Hawkins             =  +1.32      161  |   +1.11  576 |   +0.21 1373 |   +4.53 1155 |  Utah Valley
 754  Trevor Mullin             =  +1.32      281  |   +1.32  444 |   +0.00 1652 |   -0.48 1658 |  Yale
 755  Salim London              =  +1.32      250  |   +0.92  731 |   +0.40 1135 |   +4.96 1121 |  UAB
 756  Owen Freeman              =  +1.32      111  |   +1.62  297 |   -0.31 2027 |  +12.84  562 |  Auburn
 757  Eetu Heinonen             =  +1.31       80  |   -0.07 1734 |   +1.38  290 |  +20.07  212 |  Davidson
 758  Jordy Barnes              =  +1.31      229  |   +0.57 1027 |   +0.74  762 |   +3.19 1280 |  Utah Valley
 759  Trent Perry               =  +1.31      117  |   +2.09  136 |   -0.79 2548 |  +15.79  388 |  Kansas
 760  Paulius Murauskas         =  +1.30      283  |   +1.37  413 |   -0.07 1748 |  +12.71  572 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Danny Carbuccia           =  +1.30      208  |   -0.80 2553 |   +2.10   72 |   +6.69 1001 |  Massachusetts
 762  Miles Rubin               =  +1.30      199  |   -0.07 1737 |   +1.37  300 |  +12.03  622 |  Tennessee
 763  RaSheed Jones             =  +1.30      135  |   +0.65  952 |   +0.65  846 |  +11.09  687 |  Rutgers
 764  Shane Kirker              =  +1.29      159  |   +1.13  555 |   +0.16 1450 |   -5.19 2053 |  Mercyhurst
 765  Brady Dunlap              =  +1.29      144  |   +0.26 1370 |   +1.03  505 |  +11.92  635 |  Georgia
 766  K.J. Windham              =  +1.29      236  |   +0.92  738 |   +0.37 1175 |   +7.75  931 |  James Madison
 767  Koren Johnson             =  +1.29      124  |   +0.14 1510 |   +1.14  431 |   +8.02  914 |  Portland St.
 768  Max Vanlaningham          =  +1.28       97  |   +0.08 1565 |   +1.20  389 |   +2.49 1355 |  Long Beach St.
 769  Pearson Carmichael        =  +1.28      190  |   +0.25 1382 |   +1.03  501 |  +12.27  604 |  Boise St.
 770  Deron Rippey Jr.          =  +1.28      109  |   -0.17 1863 |   +1.45  263 |  +17.33  321 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Aaron McBride             =  +1.28      213  |   +0.53 1069 |   +0.75  749 |   +7.64  941 |  LMU (CA)
 772  Barrington Hargress       =  +1.27      256  |   +0.79  833 |   +0.48 1037 |   +5.18 1107 |  Colorado
 773  Caleb Sanders             =  +1.27      245  |   +1.83  208 |   -0.56 2329 |   +6.32 1028 |  Tennessee Tech
 774  Darren Buchanan Jr.       =  +1.27      201  |   +0.96  683 |   +0.31 1254 |   +8.52  885 |  Rutgers
 775  M.J. Wardlow              =  +1.27       93  |   +0.87  763 |   +0.40 1132 |  +16.19  369 |  Lamar University
 776  Gallagher Placide         =  +1.27      179  |   +0.34 1281 |   +0.93  581 |  +12.02  624 |  Wake Forest
 777  Ben Oosterbaan            =  +1.27      195  |   -0.03 1686 |   +1.30  332 |   +8.20  903 |  San Francisco
 778  Nate Pickens              =  +1.26      137  |   +0.56 1047 |   +0.71  790 |  +14.69  441 |  BYU
 779  Alex Lloyd                =  +1.26       74  |   +0.95  704 |   +0.31 1252 |  +18.62  264 |  Florida
 780  Gerard O'Keefe            =  +1.26      264  |   +0.69  924 |   +0.57  927 |   +7.88  926 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Jaxon Johnson             =  +1.26      106  |   +0.53 1078 |   +0.73  767 |   +8.28  900 |  Utah
 782  Nikola Dzepina            =  +1.26      244  |   +0.97  679 |   +0.29 1275 |   +6.89  985 |  Washington
 783  Ryan Hunt                 =  +1.25       97  |   +1.31  449 |   -0.06 1736 |  +18.10  289 |  TCU
 784  D.J. Wagner               =  +1.25      252  |   +1.26  485 |   -0.01 1659 |   +6.27 1034 |  Maryland
 785  Kaia Isaac                =  +1.25      177  |   -0.47 2213 |   +1.72  174 |   +0.48 1552 |  Portland
 786  Michael Marcus Jr.        =  +1.25       70  |   +0.51 1095 |   +0.73  764 |  +21.02  182 |  George Mason
 787  Denton Forsythe           =  +1.25       94  |   +0.56 1037 |   +0.68  820 |  +13.84  501 |  Tulsa
 788  Luca Vincini              =  +1.25      107  |   -0.00 1658 |   +1.25  359 |  +13.41  527 |  San Diego St.
 789  Nick Allen                =  +1.24       80  |   +0.69  920 |   +0.55  957 |  +10.53  730 |  Illinois St.
 790  Jamari McDowell           =  +1.24      195  |   +1.67  276 |   -0.43 2189 |   +8.75  870 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Makhan Diouf              =  +1.23      133  |   -0.18 1872 |   +1.42  280 |   +0.92 1511 |  Lindenwood
 792  TJ Drain                  =  +1.23      110  |   +1.02  638 |   +0.22 1356 |   +7.94  918 |  Liberty
 793  Bilal Abdur-Rahman        =  +1.23      124  |   -0.20 1898 |   +1.44  272 |   +7.40  959 |  Alabama A&M
 794  Wesley Yates III          =  +1.23       67  |   +0.80  830 |   +0.43 1094 |  +23.14  134 |  Washington
 795  Kyle Jorgensen            =  +1.23      220  |   +0.58 1015 |   +0.65  850 |   +6.17 1045 |  Colorado St.
 796  Dax Hall                  =  +1.23      129  |   +1.80  226 |   -0.57 2344 |  +15.65  403 |  New Mexico
 797  Ayden Evans               =  +1.23      198  |   +0.32 1305 |   +0.91  607 |   +2.24 1373 |  Maine
 798  Michael Phillips II       =  +1.22       99  |   +0.48 1129 |   +0.75  750 |  +20.30  208 |  Marquette
 799  CJ Beaumont               =  +1.22       80  |   +0.26 1372 |   +0.96  561 |  +13.93  493 |  Kennesaw St.
 800  Tariq Francis             =  +1.22      215  |   +1.42  388 |   -0.20 1897 |   +8.41  892 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Marcus Kell               =  +1.22      207  |   +0.97  677 |   +0.25 1326 |   +7.95  917 |  Furman
 802  Gavin Placide             =  +1.22      263  |   +0.40 1208 |   +0.82  690 |   +8.98  852 |  Wake Forest
 803  Willie Piggott Jr         =  +1.22       76  |   +0.27 1358 |   +0.94  577 |   +6.37 1022 |  Troy
 804  Filip Petkovski           =  +1.22      180  |   +1.06  603 |   +0.15 1454 |   +6.32 1027 |  UT Martin
 805  Dominick Nelson           =  +1.22      228  |   +1.03  634 |   +0.19 1397 |   +2.73 1327 |  Utah Valley
 806  Josiah Parker             =  +1.21      165  |   +1.27  476 |   -0.06 1734 |  +11.21  682 |  Georgetown
 807  Efe Demirel               =  +1.21      174  |   +0.39 1216 |   +0.82  683 |  +12.13  612 |  Grand Canyon
 808  Ryan Burbach              =  +1.21      116  |   -0.21 1913 |   +1.42  277 |   +7.22  969 |  Cornell
 809  Braydon Hawthorne         =  +1.21      121  |   +1.01  643 |   +0.21 1375 |   +7.92  921 |  Kentucky
 810  William Whorton           =  +1.20       91  |   +0.93  726 |   +0.28 1291 |  +11.38  670 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Adlan Elamin              =  +1.20      104  |   +0.48 1125 |   +0.72  776 |  +15.81  385 |  Cincinnati
 812  Onyx Nnani                =  +1.20      256  |   -0.15 1831 |   +1.34  316 |   +0.13 1589 |  Bryant
 813  Jaxon Kohler              =  +1.20      187  |   +1.55  325 |   -0.35 2102 |  +12.92  555 |  BYU
 814  Dominykas Daubaris        =  +1.20      102  |   +0.92  729 |   +0.27 1297 |  +15.75  391 |  California
 815  Jeremiah Davis            =  +1.20      176  |   +2.00  158 |   -0.81 2565 |   +2.16 1383 |  Montana St.
 816  Jaden Bailes              =  +1.19      144  |   +0.76  860 |   +0.44 1093 |  +14.15  474 |  Seattle U
 817  Rrezon Elezaj             =  +1.19       67  |   +0.35 1265 |   +0.84  670 |  +11.26  677 |  App State
 818  Jaylon Dean-Vines         =  +1.19       88  |   +0.53 1073 |   +0.66  834 |   +3.76 1219 |  McNeese
 819  Josiah Moore              =  +1.19      211  |   +0.57 1029 |   +0.62  877 |   +4.30 1174 |  Tulane
 820  Christian Martin          =  +1.19       68  |   +0.63  977 |   +0.56  942 |  +13.62  510 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Caleb Embeya              =  +1.19      176  |   +1.13  564 |   +0.06 1576 |   +8.08  909 |  Towson
 822  Jalen Pitre               =  +1.18      101  |   +0.61  988 |   +0.57  924 |   -1.29 1724 |  Buffalo
 823  Dylan Darling             =  +1.18      235  |   -0.49 2235 |   +1.67  193 |  +12.24  606 |  Grand Canyon
 824  De'Ante Green             =  +1.18      215  |   +0.47 1134 |   +0.71  789 |   +9.39  811 |  Tennessee Tech
 825  Aginaldo Neto             =  +1.18      286  |   +0.80  827 |   +0.38 1168 |  +10.28  749 |  Boise St.
 826  Armandas Bancevicius      =  +1.18       99  |   +0.03 1622 |   +1.15  427 |   +9.36  815 |  UT Martin
 827  Isaiah Johnson-Arigu      =  +1.18      236  |   +1.69  270 |   -0.51 2276 |   -2.99 1879 |  UNI
 828  Chendall Weaver           =  +1.17      142  |   +0.55 1056 |   +0.62  868 |  +20.05  214 |  Houston
 829  Drayton Jones             =  +1.17      214  |   +0.72  895 |   +0.46 1067 |  +13.29  534 |  Butler
 830  Brayden O'Connor          =  +1.17      265  |   -0.64 2384 |   +1.81  152 |  +12.05  620 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Kaleb Banks               =  +1.17      122  |   +0.02 1634 |   +1.15  423 |   +8.55  881 |  Tulsa
 832  Brian Harris              =  +1.16       97  |   +0.38 1229 |   +0.78  720 |   +4.52 1157 |  South Carolina St.
 833  Jake Wahlin               =  +1.16      174  |   +0.81  814 |   +0.35 1206 |  +12.61  579 |  BYU
 834  Ernest Shelton            =  +1.16      206  |   +0.98  667 |   +0.18 1420 |  +13.56  513 |  Boston College
 835  Luke Skaljac              =  +1.16      152  |   +0.60 1001 |   +0.56  940 |  +10.21  751 |  Miami (OH)
 836  Trey McKenney             =  +1.16      287  |   +2.10  135 |   -0.94 2693 |   +6.12 1050 |  Michigan
 837  Jamier Jones              =  +1.16      170  |   +0.36 1253 |   +0.79  714 |  +19.76  224 |  Missouri
 838  Ofri Naveh                =  +1.16      232  |   +0.53 1076 |   +0.63  863 |   +2.65 1334 |  Middle Tenn.
 839  Camden Heide              =  +1.15      201  |   +0.97  678 |   +0.18 1407 |  +11.01  695 |  South Carolina
 840  Kris Parker               =  +1.15      133  |   -0.67 2416 |   +1.82  146 |  +10.87  705 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jacob Bannarbie           =  +1.15      182  |   +0.33 1291 |   +0.82  685 |   +7.93  919 |  Providence
 842  Langston Redfield         =  +1.15      104  |   +0.42 1192 |   +0.73  769 |   +5.72 1071 |  UC Irvine
 843  Jack Benter               =  +1.15      204  |   +1.16  542 |   -0.01 1658 |   +9.62  797 |  Purdue
 844  Cedric Taylor III         =  +1.15      276  |   -0.10 1762 |   +1.24  363 |   +2.75 1323 |  Howard
 845  Kenyon DeMuynck           =  +1.14      175  |   +0.95  699 |   +0.19 1392 |   -3.28 1909 |  Idaho St.
 846  Tylen Riley               =  +1.14      155  |   +0.31 1315 |   +0.83  679 |  +11.88  638 |  Cincinnati
 847  Parker Jones              =  +1.14      195  |   +0.92  730 |   +0.22 1359 |   +1.82 1422 |  Colgate
 848  Evan Ashe                 =  +1.13      144  |   +0.53 1067 |   +0.60  902 |   +2.81 1318 |  Binghamton
 849  Xavier Amos               =  +1.13      109  |   -0.24 1948 |   +1.37  295 |   +9.15  833 |  Loyola Chicago
 850  Tre Holloman              =  +1.13      192  |   +0.95  698 |   +0.18 1419 |  +10.20  752 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Halvine Dzellat           =  +1.13      225  |   +0.12 1525 |   +1.00  526 |  +12.42  591 |  Seattle U
 852  Davion Hill               =  +1.13      175  |   +1.53  339 |   -0.40 2153 |  +11.14  683 |  San Diego
 853  Hunter Harding            =  +1.12      127  |   +1.45  373 |   -0.32 2048 |   +0.36 1570 |  Elon
 854  Mekai Johnson             =  +1.12       79  |   +0.03 1620 |   +1.09  461 |  +12.50  586 |  Saint Joseph's
 855  Bubz Alvarez              =  +1.12      131  |   -0.04 1691 |   +1.16  419 |  +11.62  659 |  Houston Christian
 856  Avantae Parker            =  +1.12      188  |   +0.89  751 |   +0.23 1344 |   -0.37 1642 |  Queens (NC)
 857  Josh Gatete               =  +1.12      144  |   +1.31  447 |   -0.19 1888 |   +4.40 1163 |  Air Force
 858  Zach Halligan             =  +1.12      147  |   -0.23 1933 |   +1.35  311 |  +10.61  724 |  Akron
 859  Trevon Payton             =  +1.12      221  |   -0.70 2445 |   +1.81  149 |   +0.41 1562 |  Bradley
 860  Oscar Goodman             =  +1.12       80  |   +0.63  972 |   +0.49 1029 |  +16.87  347 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Finley Bizjack            =  +1.12      207  |   +0.84  791 |   +0.27 1298 |  +12.76  570 |  West Virginia
 862  TreVaun Clark             =  +1.11      109  |   +0.70  908 |   +0.41 1120 |   +6.16 1047 |  UT Arlington
 863  Taj Au-Duke               =  +1.11      231  |   +0.42 1188 |   +0.69  809 |  +12.29  601 |  St. Bonaventure
 864  Brock Mendoza             =  +1.11      113  |   +1.20  521 |   -0.09 1767 |   +1.04 1496 |  Central Mich.
 865  Phat Phat Brooks          =  +1.11      215  |   +1.52  341 |   -0.41 2164 |   -1.91 1787 |  Central Mich.
 866  Chaz Watson               =  +1.11      196  |   +0.80  831 |   +0.31 1250 |   +7.23  967 |  Arkansas St.
 867  Sam Brown                 =  +1.11      250  |   +0.37 1239 |   +0.74  763 |  +11.34  672 |  Davidson
 868  Dylan Ducommun            =  +1.11      183  |   +0.35 1263 |   +0.75  746 |   -4.17 1978 |  Buffalo
 869  Hudson Scroggins          =  +1.11       65  |   +0.93  725 |   +0.18 1416 |  +10.59  726 |  Valparaiso
 870  Bubu Benjamin             =  +1.10      194  |   +0.34 1286 |   +0.77  734 |   +8.25  901 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Isaiah Lewis              =  +1.10       91  |   +0.07 1581 |   +1.04  495 |   -0.42 1650 |  A&M-Corpus Christi
 872  Troy Plumtree             =  +1.10       97  |   +1.89  195 |   -0.79 2547 |   +2.23 1375 |  Cal Poly
 873  Sir Issac Herron          =  +1.10       90  |   +0.74  874 |   +0.36 1190 |   +6.42 1020 |  Temple
 874  Acen Jimenez              =  +1.10      117  |   +0.94  719 |   +0.16 1441 |   +6.17 1046 |  Dartmouth
 875  Anthony Nimani            =  +1.10      197  |   +0.21 1427 |   +0.89  625 |   +5.58 1080 |  Cornell
 876  Rolyns Aligbe             =  +1.10      144  |   -0.10 1764 |   +1.20  396 |  +14.13  475 |  Xavier
 877  Micah Robinson            =  +1.10      284  |   +1.58  315 |   -0.48 2237 |  +10.41  744 |  TCU
 878  Imanuel Zorgvol           =  +1.09      128  |   +0.03 1619 |   +1.06  481 |   +1.28 1477 |  Hofstra
 879  Eli Shetlar               =  +1.09      154  |   -0.45 2191 |   +1.54  232 |   +5.46 1089 |  Drake
 880  Drew Scharnowski          =  +1.09       72  |   +0.58 1016 |   +0.51 1006 |  +15.67  399 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Mouhamed Sylla            =  +1.09      141  |   +0.68  931 |   +0.42 1113 |  +13.35  530 |  West Virginia
 882  Jayden Tyler              =  +1.09      112  |   +0.01 1646 |   +1.08  466 |   +2.51 1350 |  Youngstown St.
 883  Tristan Beckford          =  +1.08      199  |   +1.25  493 |   -0.16 1850 |   +4.02 1195 |  Bowling Green
 884  Yonatan Levy              =  +1.08      188  |   +0.75  868 |   +0.33 1226 |   +5.00 1119 |  Chattanooga
 885  Jalen Vazquez             =  +1.08      187  |   +1.04  619 |   +0.04 1599 |   +3.10 1292 |  Lehigh
 886  Joah Chappelle            =  +1.08      140  |   +0.56 1039 |   +0.52  993 |   +4.62 1144 |  Tulane
 887  Trevon Carter-Givens      =  +1.08       92  |   -0.37 2105 |   +1.44  268 |  +13.99  489 |  Creighton
 888  Tahaad Pettiford          =  +1.08      196  |   +1.18  531 |   -0.10 1781 |   +8.29  898 |  Auburn
 889  Damarien Yates            =  +1.07       84  |   +0.15 1506 |   +0.93  595 |   -0.46 1655 |  North Ala.
 890  Lathan Sommerville        =  +1.07      125  |   +1.22  511 |   -0.15 1830 |   +8.70  874 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Noah Lewis                =  +1.07      110  |   +0.45 1157 |   +0.62  878 |  +13.45  523 |  Wright St.
 892  Evan Boisdur              =  +1.07      172  |   +0.69  927 |   +0.38 1164 |   +1.61 1439 |  Abilene Christian
 893  Elliot Cadeau             =  +1.06      280  |   +0.29 1335 |   +0.77  733 |   +6.89  986 |  Michigan
 894  Kamden McGilveary         =  +1.06       89  |   +1.12  572 |   -0.05 1726 |   -3.56 1931 |  Ball St.
 895  Brandon Lee               =  +1.06      215  |   +1.45  371 |   -0.39 2137 |   +7.41  958 |  James Madison
 896  Jelani Hamilton           =  +1.06      161  |   +1.79  231 |   -0.72 2497 |   +8.62  878 |  Fla. Atlantic
 897  Jalen Haralson            =  +1.06      144  |   +0.86  780 |   +0.20 1380 |   +9.98  769 |  Tennessee
 898  Colin White               =  +1.06      107  |   +0.22 1415 |   +0.84  669 |  +10.80  708 |  Akron
 899  Milhan Charles            =  +1.06      120  |   +0.73  883 |   +0.33 1232 |   +8.91  858 |  Fla. Atlantic
 900  Noah Cleveland            =  +1.06      158  |   +0.18 1478 |   +0.88  628 |   +4.26 1177 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Ven-Allen Lubin           =  +1.06      253  |   +0.76  854 |   +0.30 1266 |  +13.53  515 |  NC State
 902  Taj Manning               =  +1.06      125  |   +0.33 1293 |   +0.72  773 |  +17.02  339 |  Iowa St.
 903  Junior County             =  +1.06      132  |   +0.96  681 |   +0.09 1540 |  +10.47  737 |  UConn
 904  Antonio Dorn              =  +1.05       91  |   +0.96  684 |   +0.09 1539 |  +13.45  524 |  Wake Forest
 905  Sam Wright                =  +1.05      174  |   +0.84  793 |   +0.22 1361 |   +2.45 1358 |  Colgate
 906  Samuel Hincapie           =  +1.05      220  |   +0.32 1309 |   +0.74  761 |   +2.60 1341 |  North Dakota
 907  Kayvaun Mulready          =  +1.05      282  |   +1.91  187 |   -0.86 2609 |  +10.08  761 |  Georgetown
 908  Jaidyn Coon               =  +1.05       77  |   +0.50 1106 |   +0.55  952 |  +24.49  102 |  Iowa
 909  Will James, Jr.           =  +1.05      178  |   -0.30 2019 |   +1.35  309 |   +2.02 1401 |  Toledo
 910  Tyler Doyle               =  +1.05      298  |   +0.71  899 |   +0.34 1223 |   -6.02 2136 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Aleksa Milenkovic         =  +1.05       68  |   +0.92  736 |   +0.13 1492 |   +6.06 1054 |  California Baptist
 912  Kobi Williams             =  +1.05      172  |   +1.19  525 |   -0.15 1832 |   +7.48  950 |  Tulsa
 913  Isaiah Brown              =  +1.04      108  |   +0.84  792 |   +0.20 1384 |   +9.96  771 |  Florida
 914  Nils Cooper               =  +1.04      181  |   -0.05 1706 |   +1.09  463 |   +1.98 1405 |  UC Irvine
 915  Kolton Mitchell           =  +1.04      189  |   +1.34  431 |   -0.30 2021 |   +6.07 1053 |  Ohio
 916  Jhett Carter              =  +1.04      170  |   +2.05  145 |   -1.01 2763 |   +1.62 1438 |  Wofford
 917  T.O. Barrett              =  +1.04      117  |   -0.87 2613 |   +1.90  122 |  +20.77  192 |  Vanderbilt
 918  Emmanuel Okorafor         =  +1.04       87  |   +0.72  894 |   +0.32 1246 |  +11.53  665 |  Wichita St.
 919  Michael Zanoni            =  +1.03      290  |   +0.94  720 |   +0.10 1530 |   +2.52 1349 |  Penn
 920  Kole Williams             =  +1.03      142  |   +0.96  680 |   +0.07 1568 |   +0.12 1590 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Cooper Schwieger          =  +1.03      115  |   +0.30 1329 |   +0.73  770 |  +18.81  256 |  Florida St.
 922  Gavin Doty                =  +1.03      188  |   +0.98  672 |   +0.05 1592 |  +12.27  603 |  Syracuse
 923  LA Pratt                  =  +1.03      272  |   +0.96  682 |   +0.06 1571 |   +3.67 1230 |  Northwestern
 924  Jordan Smith Jr           =  +1.03      209  |   +1.30  457 |   -0.27 1983 |   +6.86  989 |  Arkansas
 925  Kaden Magwood             =  +1.02       91  |   -0.06 1714 |   +1.08  469 |  +14.03  486 |  Murray St.
 926  Ryan Beasley              =  +1.02      272  |   +0.94  709 |   +0.08 1555 |   +6.21 1037 |  Washington
 927  Duke Brennan              =  +1.02       74  |   +0.58 1021 |   +0.44 1090 |  +21.06  181 |  Oklahoma
 928  Korbin Dixon              =  +1.02       75  |   -0.26 1965 |   +1.28  340 |   +6.45 1019 |  Elon
 929  Luke Wilson               =  +1.02      172  |   +0.36 1258 |   +0.66  841 |   +8.56  880 |  Syracuse
 930  Luka Savanovic            =  +1.02       89  |   +0.87  767 |   +0.15 1469 |   +4.50 1160 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Darius Ratliff            =  +1.01      193  |   +0.63  968 |   +0.38 1162 |  +18.30  277 |  Southern California
 932  Will Felton               =  +1.01      144  |   -0.49 2230 |   +1.50  248 |   +7.32  964 |  N.C. A&T
 933  Jay Rodgers               =  +1.01       88  |   +0.50 1104 |   +0.51 1001 |  +15.60  405 |  Penn St.
 934  Jayden Harris             =  +1.01      235  |   +0.52 1086 |   +0.49 1031 |   +3.03 1298 |  UMass Lowell
 935  Diing Maiwen              =  +1.00       79  |   +0.11 1541 |   +0.90  615 |   +3.56 1242 |  FDU
 936  Julius Thedford           =  +1.00      159  |   +0.73  882 |   +0.27 1300 |   +7.14  974 |  Memphis
 937  Tajh Ariza                =  +1.00      125  |   +0.30 1323 |   +0.70  794 |   +5.25 1102 |  Oregon
 938  Jovan Milicevic           =  +1.00      227  |   -0.16 1850 |   +1.17  413 |  +12.00  625 |  Xavier
 939  Fynn Lastring             =  +1.00      110  |   +0.65  949 |   +0.35 1203 |   +7.89  925 |  New Mexico
 940  Johan Munch               =  +1.00      142  |   +0.69  926 |   +0.31 1251 |  +10.93  702 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  LeJuan Watts              =  +1.00      229  |   +0.78  845 |   +0.22 1354 |   +6.61 1009 |  Washington
 942  Alonzo Dodd               =  +1.00      192  |   +1.25  490 |   -0.26 1965 |   -3.38 1919 |  East Texas A&M
 943  Sekou Konneh              =  +0.99      151  |   +1.23  504 |   -0.24 1942 |  +11.71  649 |  San Diego
 944  Kamari Jones              =  +0.99      105  |   -0.08 1747 |   +1.08  468 |   -1.16 1714 |  LIU
 945  Greg Jones                =  +0.99      213  |   +0.63  973 |   +0.36 1189 |   +2.13 1387 |  American
 946  Semaj Stampley            =  +0.99      115  |   +1.83  212 |   -0.84 2592 |   +7.99  915 |  South Dakota St.
 947  Braden Frager             =  +0.99      230  |   +1.23  501 |   -0.25 1954 |  +14.72  438 |  Nebraska
 948  Kendall Campbell          =  +0.98      133  |   +1.00  648 |   -0.02 1680 |   +5.72 1072 |  ETSU
 949  Malick Kordel             =  +0.98      123  |   +0.21 1433 |   +0.78  726 |  +14.01  487 |  Minnesota
 950  Jacob Bascom              =  +0.98       93  |   -0.35 2080 |   +1.33  320 |   +3.85 1211 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Malachi Richmond          =  +0.98      142  |   +0.62  980 |   +0.36 1199 |   -7.25 2237 |  Eastern Wash.
 952  Davion Hannah             =  +0.97       99  |   -0.16 1844 |   +1.14  436 |  +18.50  266 |  South Carolina
 953  Ty'Reek Coleman           =  +0.97      119  |   +0.75  872 |   +0.23 1342 |  +20.04  215 |  Iowa
 954  Giannos Xanthopoulos      =  +0.97       85  |   -0.64 2377 |   +1.60  208 |   +6.13 1049 |  New Hampshire
 955  Jaylin Stewart            =  +0.97      105  |   +1.39  402 |   -0.42 2174 |   +6.27 1035 |  SMU
 956  Anthony Isaac Jr.         =  +0.97      161  |   +0.22 1407 |   +0.75  751 |   +3.95 1204 |  Purdue Fort Wayne
 957  Seydina N'Diaye           =  +0.97      147  |   -0.04 1699 |   +1.01  520 |   +6.18 1043 |  FIU
 958  Anton Bonke               =  +0.97       96  |   +0.28 1356 |   +0.69  812 |  +15.70  397 |  Michigan St.
 959  Xavier McKinney           =  +0.97      116  |   +1.27  474 |   -0.31 2025 |   +1.88 1413 |  Cleveland St.
 960  Kerem Konan               =  +0.96      209  |   +0.40 1213 |   +0.57  932 |   +7.44  954 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Marcis Ponder             =  +0.96      174  |   +0.75  869 |   +0.22 1360 |  +16.46  359 |  Florida St.
 962  CJ Luster                 =  +0.96      229  |   +1.63  295 |   -0.66 2429 |   +7.43  955 |  UNCW
 963  Rashad King               =  +0.96      314  |   +0.60  994 |   +0.36 1196 |   -0.33 1638 |  Northeastern
 964  Matthieu Biembongo        =  +0.96      111  |   -0.98 2721 |   +1.94  112 |   -0.22 1628 |  Western Ill.
 965  Kendrick De Luna          =  +0.96      104  |   +0.33 1294 |   +0.63  867 |   +7.38  960 |  Cal St. Fullerton
 966  Josh Bowman               =  +0.96      101  |   +1.28  468 |   -0.33 2054 |   +8.53  882 |  Chattanooga
 967  Tylis Jordan              =  +0.96      297  |   +1.58  314 |   -0.62 2395 |   +8.78  867 |  Georgia Tech
 968  Tristian Ford             =  +0.95      265  |   +1.48  363 |   -0.52 2292 |   +7.80  930 |  Dayton
 969  Jeremy Clayville          =  +0.95       89  |   +0.09 1553 |   +0.86  654 |   +0.00 1604 |  Le Moyne
 970  Luke Laczkowski           =  +0.95       84  |   +0.27 1359 |   +0.68  825 |  +13.41  526 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Jazz Gardner              =  +0.95      130  |   -0.29 2004 |   +1.24  366 |  +12.35  596 |  Saint Mary's (CA)
 972  Clyde Walters             =  +0.95       91  |   +0.10 1547 |   +0.85  665 |  +12.26  605 |  Providence
 973  Jean Aranguren            =  +0.95      186  |   +0.30 1332 |   +0.65  845 |  +15.89  380 |  George Washington
 974  Drae Vasser               =  +0.94       80  |   +0.52 1082 |   +0.42 1110 |   +3.97 1200 |  Eastern Ky.
 975  Skyy Clark                =  +0.94      296  |   +1.12  568 |   -0.18 1869 |  +15.36  415 |  LSU
 976  Jayce Nathaniel           =  +0.94      170  |   +0.45 1152 |   +0.49 1032 |   +6.05 1055 |  UIC
 977  LJ Smith                  =  +0.94      152  |   +0.87  772 |   +0.08 1556 |  +11.98  629 |  Ohio St.
 978  Kris Keinys               =  +0.94      121  |   +0.44 1165 |   +0.50 1021 |  +10.93  701 |  Houston Christian
 979  Logan Imes                =  +0.94      193  |   +0.37 1244 |   +0.57  930 |   +8.84  862 |  Notre Dame
 980  Milan Momcilovic          =  +0.94      268  |   +1.05  610 |   -0.12 1798 |   +2.41 1363 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Tyrin Jones               =  +0.94      288  |   +1.30  454 |   -0.37 2114 |   +3.97 1199 |  UNLV
 982  Khaafiq Myers             =  +0.93      235  |   +0.36 1261 |   +0.57  925 |   +6.80  991 |  Saint Joseph's
 983  Conrad Martinez           =  +0.93      141  |   +0.25 1384 |   +0.68  822 |  +14.19  469 |  High Point
 984  Jonovan Wilkinson         =  +0.93      166  |   +1.35  424 |   -0.43 2180 |   +5.96 1057 |  St. Thomas (MN)
 985  Jake Holmes               =  +0.93      143  |   +0.78  842 |   +0.15 1460 |   +1.03 1498 |  UC San Diego
 986  Amon Dörries              =  +0.93      223  |   +2.16  119 |   -1.23 2898 |   +6.21 1039 |  Richmond
 987  Dominik Robinson          =  +0.92      121  |   +1.18  530 |   -0.26 1970 |   +2.99 1302 |  Washington St.
 988  Arne Osojnik              =  +0.92       76  |   -0.29 2011 |   +1.21  385 |   +2.18 1382 |  Northwestern St.
 989  Bo Ogden                  =  +0.92      114  |   +0.04 1609 |   +0.88  635 |  +19.99  216 |  Texas
 990  Mohammad Habhab           =  +0.92      184  |   +0.48 1122 |   +0.43 1095 |   +5.87 1060 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Todd Brogna               =  +0.92      251  |   -0.02 1672 |   +0.93  585 |   -0.97 1700 |  Merrimack
 992  Elijah Parker             =  +0.91      111  |   +0.10 1546 |   +0.81  698 |   +1.43 1464 |  Central Conn. St.
 993  Javan Simmons             =  +0.91      209  |   +0.92  727 |   -0.01 1667 |   +4.19 1179 |  Ohio
 994  Joshua Dalton             =  +0.91      248  |   +0.58 1025 |   +0.34 1218 |   -2.04 1800 |  Elon
 995  Jacob McFarland           =  +0.91       67  |   +0.96  685 |   -0.05 1723 |  +11.67  655 |  Pacific
 996  Josh Reed                 =  +0.91      244  |   +0.87  771 |   +0.04 1595 |  +10.78  710 |  Penn St.
 997  Jayden Riley              =  +0.90       76  |   +0.47 1140 |   +0.44 1092 |   -0.53 1662 |  SIUE
 998  Caleb Foster              =  +0.90      190  |   +0.30 1324 |   +0.60  899 |  +10.70  717 |  Duke
 999  Curtis Williams Jr.       =  +0.90      216  |   +0.19 1457 |   +0.71  783 |  +13.00  547 |  High Point
1000  Nick Townsend             =  +0.90      320  |   +0.54 1063 |   +0.36 1191 |   +6.67 1003 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Zach Clemence             =  +0.90      193  |   +1.40  399 |   -0.50 2255 |  +10.33  748 |  Texas A&M
1002  A'lahn Sumler             =  +0.90      272  |   +0.85  787 |   +0.05 1594 |  +12.43  589 |  Pittsburgh
1003  Kayde Dotson              =  +0.89      104  |   +0.02 1635 |   +0.87  641 |   +4.44 1162 |  UC San Diego
1004  Jackson Holt              =  +0.89      121  |   -0.30 2016 |   +1.19  403 |   -0.66 1673 |  Eastern Ky.
1005  Davis Fogle               =  +0.89      237  |   +0.72  888 |   +0.16 1442 |   +7.73  932 |  Gonzaga
1006  Malik Reneau              =  +0.88      167  |   +0.82  808 |   +0.06 1579 |  +15.69  398 |  Miami (FL)
1007  Luke Winkel               =  +0.88      196  |   +0.69  918 |   +0.19 1401 |   +3.05 1296 |  North Dakota
1008  Jaxson Bell               =  +0.88       78  |   +0.24 1391 |   +0.63  859 |   +9.24  824 |  Furman
1009  Darnell Lloyd IV          =  +0.87      115  |   -0.85 2603 |   +1.73  170 |   +5.39 1094 |  Boston U.
1010  Isaiah Sy                 =  +0.87      168  |   -0.79 2537 |   +1.66  198 |   +9.02  849 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Mason Ritter              =  +0.87      235  |   +0.95  703 |   -0.08 1758 |   +7.68  938 |  Columbia
1012  Trevon Lewis              =  +0.87       91  |   +0.17 1491 |   +0.70  797 |  -11.38 2582 |  Texas Southern
1013  Cobi Campbell             =  +0.86       88  |   +1.53  335 |   -0.67 2432 |   +6.35 1025 |  Liberty
1014  Adriel Nyorha             =  +0.86      275  |   +1.09  587 |   -0.22 1922 |   +5.20 1105 |  Pacific
1015  Panagiotis Pagonis        =  +0.86      191  |   +0.63  964 |   +0.23 1343 |   +1.55 1447 |  Drexel
1016  Triston Wilson            =  +0.86      231  |   +1.18  532 |   -0.32 2037 |   -5.83 2121 |  Presbyterian
1017  Jameel Morris             =  +0.86      139  |   +0.25 1380 |   +0.61  890 |   -6.07 2143 |  Bethune-Cookman
1018  Derek Rollins             =  +0.86       98  |   +0.56 1040 |   +0.30 1267 |   -1.64 1757 |  Lindenwood
1019  Amadou Doumbia            =  +0.85      183  |   -0.28 1992 |   +1.13  440 |   +7.06  982 |  Arkansas St.
1020  Tanner Hayhurst           =  +0.85      162  |   +0.00 1653 |   +0.85  664 |   +9.08  841 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Christian Jones           =  +0.85      181  |   +0.34 1284 |   +0.51  998 |  +14.12  477 |  Murray St.
1022  Jorke Aav                 =  +0.85      125  |   -0.25 1960 |   +1.10  456 |   +2.89 1310 |  Longwood
1023  Malachi Johnson           =  +0.85      194  |   +0.27 1362 |   +0.58  922 |   -4.27 1987 |  Idaho St.
1024  Dallas Gardner            =  +0.85      345  |   +0.73  885 |   +0.12 1511 |   +0.05 1596 |  Ga. Southern
1025  Damien Mayo Jr.           =  +0.85      241  |   +1.43  383 |   -0.58 2355 |   +4.51 1159 |  Southern Ill.
1026  Jackson Hicke             =  +0.84      298  |   -0.14 1819 |   +0.98  543 |   +1.91 1408 |  Princeton
1027  Terrance Arceneaux        =  +0.84      136  |   +0.72  887 |   +0.12 1513 |  +16.74  352 |  George Washington
1028  Ladji Coulibaly           =  +0.84      105  |   +0.34 1283 |   +0.50 1011 |  +13.78  504 |  Seattle U
1029  Efeosa Oliogu-Elabor      =  +0.84      187  |   -0.04 1693 |   +0.88  631 |  +13.05  544 |  George Mason
1030  Shane Blakeney            =  +0.84      121  |   +0.47 1135 |   +0.37 1183 |  +13.81  502 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Kam Williams              =  +0.84       96  |   -0.44 2175 |   +1.27  341 |   +2.09 1395 |  Kentucky
1032  Jeff Nwankwo              =  +0.83      225  |   +0.14 1516 |   +0.70  800 |   -0.53 1661 |  Youngstown St.
1033  Hamad Mousa               =  +0.83      201  |   +1.24  499 |   -0.40 2159 |   -5.13 2047 |  Cal Poly
1034  RJ Jones                  =  +0.83      100  |   +0.54 1060 |   +0.29 1280 |   +2.94 1304 |  Washington St.
1035  Jonah Butler              =  +0.83       72  |   +0.17 1492 |   +0.66  838 |  +12.87  560 |  Stony Brook
1036  Buddy Hammer Jr.          =  +0.83      133  |   -0.02 1675 |   +0.85  661 |   +9.63  795 |  Akron
1037  Abou Magassa              =  +0.83      127  |   +0.99  664 |   -0.16 1841 |   -0.76 1681 |  UNC Asheville
1038  Matt Able                 =  +0.83      214  |   +1.36  422 |   -0.53 2303 |   +6.65 1004 |  North Carolina
1039  Morris Ugusuk             =  +0.83      170  |   +1.24  496 |   -0.42 2167 |   +6.08 1051 |  Stony Brook
1040  Macon Emory               =  +0.83      146  |   +0.37 1240 |   +0.45 1073 |   +8.47  888 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Money Williams            =  +0.82      197  |   +1.03  633 |   -0.20 1899 |   +7.91  922 |  Boston College
1042  Jah Hatchett              =  +0.82      212  |   +0.41 1197 |   +0.41 1119 |   +6.61 1007 |  Fairfield
1043  John Carter               =  +0.82      138  |   -0.37 2111 |   +1.20  397 |  +11.22  681 |  Davidson
1044  LaDricus Pittman          =  +0.82      212  |   +0.80  824 |   +0.02 1633 |   +0.63 1534 |  Drexel
1045  Marqui Worthy             =  +0.82      188  |   +1.15  545 |   -0.33 2063 |   +9.18  829 |  San Diego
1046  Terrence Brown            =  +0.82      226  |   +0.32 1303 |   +0.49 1027 |   +6.51 1016 |  North Carolina
1047  Bangot Dak                =  +0.81      136  |   +0.20 1437 |   +0.61  883 |  +19.46  234 |  Vanderbilt
1048  Desmond Kent Jr.          =  +0.81      107  |   +0.63  966 |   +0.18 1412 |   -5.43 2083 |  A&M-Corpus Christi
1049  Zander Carter             =  +0.81      253  |   +0.81  816 |   +0.00 1651 |   +2.49 1354 |  Liberty
1050  Goc Malual                =  +0.81       65  |   -1.15 2823 |   +1.96  106 |  +11.07  688 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Akai Fleming              =  +0.81       96  |   +0.64  962 |   +0.17 1429 |  +15.34  418 |  Cincinnati
1052  Christopher Kirkpatrick   =  +0.81      217  |   +0.82  807 |   -0.02 1681 |   +3.17 1284 |  Princeton
1053  Jevon Hill                =  +0.81      169  |   +1.27  478 |   -0.46 2222 |   +9.46  805 |  San Diego
1054  Hunter Carter             =  +0.80       67  |   +0.09 1558 |   +0.72  780 |   +2.39 1365 |  Nicholls
1055  Chase Walker              =  +0.80      131  |   +2.06  144 |   -1.26 2914 |   +4.13 1185 |  Illinois St.
1056  Roor Akhuar               =  +0.80      155  |   -0.60 2339 |   +1.40  287 |   +7.71  934 |  Fordham
1057  Emmanuel Innocenti        =  +0.80      100  |   +0.63  976 |   +0.18 1422 |  +10.27  750 |  Arizona St.
1058  Jalen Wilson              =  +0.80      149  |   -0.36 2096 |   +1.16  417 |   -3.70 1946 |  UNI
1059  Peteris Pinnis            =  +0.80       92  |   +0.09 1560 |   +0.71  784 |  +17.82  304 |  Oregon St.
1060  BJ Ranson                 =  +0.80      225  |   -0.08 1741 |   +0.87  639 |   +6.77  994 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Tianhao (Howie) Wu        =  +0.80       87  |   +1.12  566 |   -0.33 2057 |  -11.66 2604 |  Mississippi Val.
1062  Jake Davis                =  +0.79      101  |   -0.80 2555 |   +1.59  211 |   -0.04 1611 |  Cal Poly
1063  Oliver Kanden             =  +0.79      100  |   +1.72  255 |   -0.93 2684 |   +3.46 1251 |  Pepperdine
1064  Karim Rtail               =  +0.79      136  |   +1.82  216 |   -1.03 2774 |   +2.97 1303 |  Campbell
1065  Gabriel Landeira          =  +0.79      115  |   +0.58 1014 |   +0.20 1379 |  +12.52  585 |  Georgetown
1066  Boogie Fland              =  +0.79      121  |   +0.44 1166 |   +0.35 1207 |   +3.92 1209 |  Florida
1067  Jordan Watford            =  +0.79      224  |   +1.92  182 |   -1.13 2845 |   -3.02 1884 |  Queens (NC)
1068  Izaiah Pasha              =  +0.78      160  |   +0.28 1352 |   +0.50 1013 |   +8.74  871 |  Duquesne
1069  Sean Logan                =  +0.78      215  |   -0.83 2581 |   +1.62  206 |   +7.07  980 |  Saint Joseph's
1070  Brett Freeman             =  +0.78      103  |   -0.01 1662 |   +0.79  717 |   +4.26 1176 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Noah Meeusen              =  +0.78      185  |   +0.92  728 |   -0.14 1819 |  +10.95  700 |  DePaul
1072  Neiko Mundey              =  +0.78       66  |   +0.69  925 |   +0.10 1533 |  +17.63  311 |  Texas A&M
1073  Jerrin Samuel             =  +0.78       93  |   +0.01 1640 |   +0.77  739 |   +9.89  775 |  Furman
1074  Lazar Djokovic            =  +0.78      222  |   +0.01 1639 |   +0.77  741 |   +7.70  935 |  VCU
1075  Andrija Vukovic           =  +0.78       74  |   +1.20  519 |   -0.43 2179 |  +19.29  238 |  George Washington
1076  Jayden Dawson             =  +0.78      183  |   +0.03 1616 |   +0.74  755 |   +3.93 1207 |  Loyola Chicago
1077  Erik Makke                =  +0.78      161  |   +1.40  397 |   -0.63 2396 |   +3.37 1258 |  SFA
1078  Jayden Thomas             =  +0.77       87  |   +0.72  896 |   +0.06 1584 |   +2.21 1377 |  North Dakota
1079  Jack Janicki              =  +0.77      104  |   +0.48 1126 |   +0.29 1281 |  +13.53  516 |  Wisconsin
1080  Chris Riddle              =  +0.76       91  |   +0.89  754 |   -0.13 1806 |   +1.19 1485 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Chance Westry             =  +0.76      152  |   +0.30 1330 |   +0.46 1063 |  +12.35  597 |  Xavier
1082  Boubacar Djigo            =  +0.76       91  |   +0.20 1449 |   +0.56  939 |   +9.68  788 |  Marshall
1083  Cade Phillips             =  +0.76       89  |   -0.40 2130 |   +1.16  418 |  +22.84  139 |  Texas A&M
1084  Luke Moore                =  +0.76      193  |   -0.05 1712 |   +0.82  693 |   -5.01 2039 |  Central Ark.
1085  Gediminas Alisas          =  +0.76      146  |   +1.30  461 |   -0.54 2308 |   +3.93 1208 |  SFA
1086  Kyran Tilley              =  +0.76      223  |   -0.13 1805 |   +0.89  622 |   +2.50 1352 |  Louisiana Tech
1087  Josiah Sanders            =  +0.76      223  |   -0.14 1823 |   +0.90  612 |   +4.72 1139 |  Colorado
1088  Carter Bjerke             =  +0.76      252  |   +0.94  714 |   -0.18 1872 |   +4.03 1194 |  St. Thomas (MN)
1089  Elijah Moore              =  +0.76      133  |   +0.72  889 |   +0.03 1611 |   -0.06 1614 |  McNeese
1090  Gavin Ripp                =  +0.75      231  |   +0.54 1066 |   +0.22 1362 |   +5.32 1098 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Moussa Konare             =  +0.75      118  |   -0.27 1988 |   +1.03  509 |   +2.73 1324 |  Western Ky.
1092  Tristan Burth             =  +0.75      183  |   -0.20 1891 |   +0.95  572 |   -1.37 1732 |  New Haven
1093  Kyle Evans                =  +0.75      143  |   -0.17 1854 |   +0.92  599 |  +13.29  535 |  NC State
1094  Myles Blackley            =  +0.75      189  |   -0.78 2532 |   +1.53  235 |   +2.14 1385 |  New Hampshire
1095  Bryce Heard               =  +0.75      194  |   +0.01 1650 |   +0.75  752 |   +9.70  785 |  Wichita St.
1096  Dante Censori-Hercules    =  +0.75      135  |   -0.12 1798 |   +0.87  643 |   +0.35 1573 |  Portland
1097  Aaron Bradshaw            =  +0.75      136  |   +0.13 1521 |   +0.62  875 |   -7.06 2222 |  Tennessee St.
1098  Peyton Marshall           =  +0.75       90  |   +0.68  930 |   +0.07 1566 |  +10.57  728 |  Charlotte
1099  Justin Román              =  +0.75      166  |   +0.19 1463 |   +0.56  945 |   +4.98 1120 |  FIU
1100  Elton James               =  +0.74      126  |   +1.04  623 |   -0.29 2005 |   +2.11 1391 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Rashaud Marshall          =  +0.74      139  |   +0.03 1623 |   +0.71  781 |   -1.74 1769 |  Austin Peay
1102  LJ Hackman                =  +0.74      171  |   +1.03  627 |   -0.29 2002 |   +1.40 1465 |  Western Ky.
1103  Nehemiah Pollard          =  +0.74       85  |   +0.45 1155 |   +0.29 1278 |   +3.76 1220 |  Portland St.
1104  Isaiah Mbeng              =  +0.74      178  |   +0.61  991 |   +0.13 1488 |   -0.32 1636 |  Elon
1105  Abdramane Siby            =  +0.73      113  |   +0.55 1055 |   +0.18 1408 |  +11.37  671 |  Syracuse
1106  Parker Robinson           =  +0.73      100  |   +0.33 1287 |   +0.40 1134 |  +18.80  257 |  Oklahoma St.
1107  Spencer Ahrens            =  +0.73      262  |   +1.98  162 |   -1.25 2913 |   +9.36  814 |  Boise St.
1108  Kalu Anya                 =  +0.73      115  |   +0.46 1145 |   +0.27 1309 |  +14.18  471 |  Virginia
1109  Jordan Pyke               =  +0.73      244  |   +1.00  645 |   -0.27 1984 |   +8.53  883 |  Arkansas St.
1110  Ruben Dominguez           =  +0.73      144  |   -1.45 2995 |   +2.18   58 |  +15.04  428 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Kaleb Popotte             =  +0.72       83  |   -0.53 2263 |   +1.25  355 |   -5.55 2098 |  Chicago St.
1112  Iyran Francis Jr.         =  +0.72      155  |   +0.71  903 |   +0.02 1636 |   +3.80 1216 |  Louisiana Tech
1113  Tahlan Pettway            =  +0.72      264  |   +2.14  125 |   -1.42 3005 |   +6.54 1013 |  UNCW
1114  Cameron Lomax             =  +0.72       82  |   +1.31  453 |   -0.59 2360 |  +14.42  460 |  SMU
1115  Will Shaver               =  +0.72      154  |   +0.19 1452 |   +0.52  988 |   +2.65 1335 |  Samford
1116  Ethan Croley              =  +0.72      229  |   +1.49  361 |   -0.77 2532 |   -0.60 1668 |  Jacksonville St.
1117  Devin Williams            =  +0.71      171  |   +0.39 1220 |   +0.33 1236 |   +8.19  904 |  Seton Hall
1118  Vice Zanki                =  +0.71       91  |   +0.53 1075 |   +0.19 1406 |   +2.13 1388 |  La Salle
1119  Kylan Howze               =  +0.71      168  |   +0.01 1638 |   +0.70  799 |   +7.70  936 |  Old Dominion
1120  Lenny Anigbata            =  +0.71      229  |   +0.69  922 |   +0.02 1629 |   +3.11 1289 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Ian Inman                 =  +0.71      182  |   +0.60  993 |   +0.10 1523 |   +5.57 1081 |  Colorado
1122  Kevin Paul Jr.            =  +0.71      113  |   +0.55 1057 |   +0.16 1448 |   +6.34 1026 |  Alabama A&M
1123  Isaiah Williams           =  +0.70      124  |   +0.01 1636 |   +0.69  805 |   +9.62  796 |  Wright St.
1124  Chase Martin              =  +0.70      133  |   -0.13 1808 |   +0.84  673 |   +1.88 1414 |  Oral Roberts
1125  Khaman Maker              =  +0.70      144  |   -0.18 1878 |   +0.89  626 |   +7.21  971 |  Marshall
1126  Adam Harakow              =  +0.70      144  |   -0.06 1727 |   +0.77  740 |   +9.68  787 |  Western Mich.
1127  Bradley Floyd             =  +0.70      105  |   -0.93 2665 |   +1.63  204 |   -2.50 1844 |  Austin Peay
1128  Matt Dann                 =  +0.70       68  |   +0.50 1099 |   +0.19 1390 |   -3.68 1941 |  Sam Houston
1129  Ali Assran                =  +0.69       89  |   -0.24 1952 |   +0.93  582 |   -1.68 1762 |  Cal Poly
1130  Sam Walters               =  +0.69      164  |   +0.71  904 |   -0.01 1678 |   -1.33 1730 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Tai Turnage               =  +0.69      170  |   +0.92  733 |   -0.23 1931 |   -0.09 1616 |  Quinnipiac
1132  CJ Jones                  =  +0.69      232  |   -0.16 1846 |   +0.85  660 |   +4.52 1158 |  Pacific
1133  Jimmy Oladokun Jr.        =  +0.69      221  |   -0.47 2205 |   +1.16  421 |   +2.20 1380 |  Rice
1134  Chandler Jackson          =  +0.69      192  |   +0.98  676 |   -0.29 1999 |   -9.63 2452 |  Milwaukee
1135  Bruno Alocen              =  +0.68      122  |   -0.01 1661 |   +0.69  807 |   +4.15 1182 |  Valparaiso
1136  Brayden Boe               =  +0.68       87  |   +0.50 1101 |   +0.18 1418 |  +20.83  187 |  Utah St.
1137  Vincent Neugebauer        =  +0.68      171  |   -0.27 1977 |   +0.94  579 |   +1.40 1466 |  Belmont
1138  Ethan Lin                 =  +0.67      181  |   +1.25  492 |   -0.58 2348 |   +3.29 1271 |  Penn
1139  Harris Reynolds           =  +0.67       66  |   +0.04 1605 |   +0.63  866 |   +7.93  920 |  Clemson
1140  Jalyn Collingwood         =  +0.67       90  |   +0.30 1325 |   +0.37 1185 |   +8.99  851 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  AJ Levine                 =  +0.67       78  |   -0.14 1829 |   +0.81  700 |   +4.08 1188 |  Penn
1142  Lazerek Houston           =  +0.67      244  |   +1.38  406 |   -0.72 2487 |   -1.02 1705 |  Washington St.
1143  Dontrez Williams          =  +0.66      206  |   +0.45 1159 |   +0.21 1367 |   +5.02 1115 |  UNLV
1144  Jaen Chatman              =  +0.66       70  |   +1.00  651 |   -0.34 2073 |  +17.13  331 |  Rhode Island
1145  Chandler Watts            =  +0.66      119  |   +0.39 1218 |   +0.27 1301 |   -0.34 1639 |  Southern Miss.
1146  Aidan Cammann             =  +0.66      147  |   +0.56 1041 |   +0.10 1527 |   +9.41  810 |  Stanford
1147  Max Pikaar                =  +0.66      245  |   +0.94  713 |   -0.28 1994 |   +3.81 1214 |  Southern Ill.
1148  Antoine Hurns             =  +0.66       78  |   -0.54 2280 |   +1.20  390 |  +11.24  679 |  N.C. A&T
1149  Josh Ahayere              =  +0.66      183  |   +0.88  759 |   -0.23 1928 |   +0.85 1518 |  Colgate
1150  Omaha Biliew              =  +0.66       65  |   +0.78  840 |   -0.13 1807 |  +17.96  296 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Lance Waddles             =  +0.66      262  |   +1.28  471 |   -0.62 2394 |   -1.43 1738 |  Campbell
1152  Angelo Ciaravino          =  +0.65      258  |   +0.15 1500 |   +0.50 1017 |   +3.25 1274 |  Northwestern
1153  Victor Okojie             =  +0.65      284  |   +0.67  935 |   -0.02 1685 |   +2.10 1393 |  UMass Lowell
1154  Nolan Groves              =  +0.65      140  |   -1.50 3014 |   +2.15   65 |  +12.15  610 |  Minnesota
1155  Abdullah Ahmed            =  +0.65      133  |   -1.16 2826 |   +1.81  153 |   +4.92 1125 |  Massachusetts
1156  Aden Holloway             =  +0.65      209  |   +0.59 1008 |   +0.06 1572 |   +3.59 1238 |  Alabama
1157  Tyrell Ward               =  +0.65       80  |   +0.24 1390 |   +0.40 1129 |  +12.44  587 |  VCU
1158  Riley Jacobs              =  +0.65      231  |   +0.72  892 |   -0.07 1752 |   -7.08 2223 |  UMBC
1159  Jaylen Benard             =  +0.64      254  |   +0.43 1176 |   +0.21 1370 |   +0.46 1555 |  Longwood
1160  Dean Shepherd             =  +0.64      102  |   +0.12 1535 |   +0.53  985 |   +3.13 1288 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Antione West              =  +0.64      225  |   +0.70  916 |   -0.05 1727 |   +6.77  995 |  Purdue
1162  Erwann Bussing            =  +0.64      111  |   +0.06 1582 |   +0.58  918 |   +0.69 1529 |  UAlbany
1163  Gasper Kocevar            =  +0.64       80  |   +0.10 1548 |   +0.54  975 |   +7.52  948 |  Howard
1164  Christian King            =  +0.64      146  |   +0.82  811 |   -0.18 1867 |   +2.03 1400 |  Montana St.
1165  Johnny Kinziger           =  +0.64      248  |   +1.10  580 |   -0.46 2219 |   +0.99 1501 |  Illinois St.
1166  Michael Belle             =  +0.64      126  |   +0.67  938 |   -0.03 1696 |   +7.57  946 |  VCU
1167  Jaden Toombs              =  +0.64      226  |   +1.08  593 |   -0.44 2198 |  +11.06  690 |  SMU
1168  Chike Ndefo               =  +0.63      113  |   -1.91 3150 |   +2.54   30 |   +8.41  891 |  Towson
1169  Grant Neal                =  +0.63      148  |   +0.21 1431 |   +0.42 1104 |   -5.37 2075 |  Bellarmine
1170  Isaiah Barganier          =  +0.63       78  |   -0.03 1687 |   +0.66  836 |   -7.14 2231 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Amarri Monroe             =  +0.63      165  |   +0.96  688 |   -0.33 2062 |   +7.54  947 |  Syracuse
1172  Reid Ducharme             =  +0.63      250  |   +0.83  797 |   -0.21 1909 |   +2.47 1356 |  Siena
1173  Will McClendon            =  +0.62      164  |   +0.59 1003 |   +0.03 1616 |   +2.87 1314 |  Pepperdine
1174  AJ Clark                  =  +0.62       80  |   +0.23 1400 |   +0.39 1147 |   +3.60 1236 |  VMI
1175  Edward Onyia              =  +0.62      157  |   +0.16 1497 |   +0.46 1062 |   +0.22 1581 |  Marist
1176  Sheridan Sharp            =  +0.62      227  |   -0.47 2210 |   +1.09  460 |   -5.81 2119 |  Nicholls
1177  Conrad Luczynski          =  +0.62      131  |   +0.37 1252 |   +0.26 1317 |   -2.27 1825 |  Central Mich.
1178  Sean Pouedet              =  +0.62       66  |   +0.01 1637 |   +0.61  891 |   +8.07  910 |  CSU Bakersfield
1179  ROBBIE.AVILA              =  +0.62       70  |   +1.00  655 |   -0.38 2123 |   +2.90 1309 |  TCU
1180  Jemai Lake                =  +0.62      120  |   +0.71  897 |   -0.09 1776 |  +17.04  337 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Jasai Miles               =  +0.62      254  |   +0.34 1280 |   +0.28 1286 |   +4.56 1152 |  LMU (CA)
1182  Jayden Pretty             =  +0.62      111  |   +0.12 1531 |   +0.50 1020 |   +0.77 1524 |  South Carolina St.
1183  Evan Stinson              =  +0.62      164  |   -0.58 2321 |   +1.20  392 |   +4.40 1164 |  Stanford
1184  Olivier Rioux             =  +0.61      125  |   +0.23 1399 |   +0.38 1170 |   +1.45 1461 |  UC Irvine
1185  Kiyan Anthony             =  +0.61      178  |   +0.21 1420 |   +0.40 1138 |   +6.71  999 |  Syracuse
1186  Ryan Blount               =  +0.61      167  |   +0.34 1285 |   +0.27 1303 |   +1.90 1409 |  Tulane
1187  Cayden Vasko              =  +0.61       68  |   +0.33 1292 |   +0.27 1295 |  +12.64  576 |  UCF
1188  Eric Chatfield Jr         =  +0.61      123  |   +0.71  898 |   -0.11 1787 |   +0.72 1528 |  Bryant
1189  Cade Kelderman            =  +0.61      296  |   +0.47 1132 |   +0.13 1491 |   +0.47 1553 |  South Dakota
1190  Sader Servilus            =  +0.61       64  |   +0.32 1312 |   +0.29 1274 |   +6.74  997 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Elias Obenyah             =  +0.60      113  |   +0.13 1523 |   +0.48 1044 |   +4.60 1145 |  Stanford
1192  Tama Isaac                =  +0.60      192  |   -0.23 1939 |   +0.83  675 |   +0.41 1563 |  UC Irvine
1193  Dominykas Pleta           =  +0.60      152  |   -0.21 1914 |   +0.82  692 |  +11.60  661 |  Iowa St.
1194  Jed Miller                =  +0.60      183  |   +0.79  834 |   -0.19 1879 |   +1.07 1494 |  Montana St.
1195  Aidan Rice                =  +0.60      151  |   +0.32 1301 |   +0.28 1290 |   +0.52 1547 |  UC Riverside
1196  Bryce Ruglass Dortch      =  +0.60      105  |   -0.02 1676 |   +0.62  870 |  +11.22  680 |  Notre Dame
1197  Ayden Johnson             =  +0.60      233  |   -0.09 1754 |   +0.69  813 |   -1.60 1754 |  Merrimack
1198  Je'Shawn Stevenson        =  +0.60      259  |   +0.98  674 |   -0.38 2132 |   +2.37 1366 |  North Texas
1199  Felipe Quinones           =  +0.60      254  |   +1.63  292 |   -1.03 2779 |   +4.57 1151 |  Fla. Atlantic
1200  Jamarion Davis-Fleming    =  +0.60      103  |   -0.82 2568 |   +1.42  281 |   +5.79 1066 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Alon Michaeli             =  +0.60      127  |   -0.18 1869 |   +0.77  730 |   +7.46  953 |  Saint Louis
1202  Kam Craft                 =  +0.59      264  |   +1.20  522 |   -0.60 2375 |   +8.77  868 |  Georgia Tech
1203  Yoav Berman               =  +0.59      209  |   +0.66  943 |   -0.06 1741 |   +5.64 1079 |  Duquesne
1204  Wyatt DeGraaf             =  +0.59       94  |   +0.15 1503 |   +0.44 1082 |   +3.79 1217 |  Brown
1205  Preston Fowler            =  +0.59      239  |   +1.10  582 |   -0.50 2261 |   +5.76 1069 |  James Madison
1206  Jay Tyler                 =  +0.59      172  |   +0.27 1363 |   +0.32 1242 |   +1.87 1418 |  Louisiana Tech
1207  Diego Garavaglia          =  +0.59       80  |   +0.74  875 |   -0.15 1835 |  +14.04  483 |  Rutgers
1208  Elijah Mahi               =  +0.59      221  |   +1.05  607 |   -0.46 2225 |   +7.49  949 |  Santa Clara
1209  Siebe Ledegen             =  +0.59      194  |   +1.30  456 |   -0.71 2478 |   +4.35 1169 |  Ohio
1210  Maxim Logue               =  +0.59       87  |   -0.27 1984 |   +0.86  655 |   +5.02 1116 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Julien Gomez              =  +0.59      113  |   +0.32 1304 |   +0.27 1308 |   +9.21  827 |  Western Mich.
1212  Ethan Taylor              =  +0.58       95  |   -0.04 1692 |   +0.62  872 |  +12.96  551 |  Michigan St.
1213  Jeremy Foumena            =  +0.58      119  |   +0.56 1042 |   +0.02 1624 |   +6.52 1015 |  UNLV
1214  Thomas Bassong            =  +0.58      185  |   +0.19 1465 |   +0.39 1139 |   +6.99  984 |  Mississippi St.
1215  Dallas Thomas             =  +0.58      185  |   +0.45 1160 |   +0.13 1490 |   +2.65 1333 |  Clemson
1216  Bailey Nunn               =  +0.58      138  |   +0.33 1299 |   +0.25 1322 |   +5.78 1067 |  Cal St. Fullerton
1217  Armon Almuttar            =  +0.58       76  |   +0.05 1601 |   +0.53  984 |   -2.62 1852 |  Northwestern St.
1218  Jabri Fitzpatrick         =  +0.58      176  |   +0.80  821 |   -0.22 1925 |   +4.14 1184 |  Eastern Mich.
1219  Paulius Narvilas          =  +0.58      221  |   +0.62  979 |   -0.05 1719 |   +2.58 1342 |  VMI
1220  Jaylen Washington         =  +0.58      174  |   +0.03 1621 |   +0.55  961 |   +8.69  875 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Jarne Elouna Eyenga       =  +0.58      130  |   +1.35  426 |   -0.77 2536 |   +1.73 1427 |  Rice
1222  Aaron Goldstein           =  +0.58      124  |   +1.00  647 |   -0.42 2177 |   +2.47 1357 |  South Alabama
1223  Kachi Nzeh                =  +0.58      190  |   +0.12 1526 |   +0.45 1072 |   +0.63 1533 |  Delaware
1224  Shey Eberwein             =  +0.58      133  |   +0.65  948 |   -0.07 1755 |   +1.93 1407 |  UTSA
1225  DaKari Spear              =  +0.57      104  |   -1.48 3005 |   +2.05   83 |  +18.67  261 |  Texas Tech
1226  Dylan Benner              =  +0.57      146  |   -0.35 2071 |   +0.92  600 |   -0.27 1633 |  Army West Point
1227  Landon Vanderwarker       =  +0.57       92  |   -0.29 2010 |   +0.86  656 |   +1.67 1435 |  Kent St.
1228  Eric Acker                =  +0.57      274  |   +0.23 1402 |   +0.33 1224 |   -5.39 2078 |  Northern Ky.
1229  Sam Orme                  =  +0.56      132  |   -0.03 1678 |   +0.59  907 |  +13.66  508 |  Nebraska
1230  Frederik Erichsen         =  +0.56      221  |   -0.58 2316 |   +1.14  432 |   -0.90 1695 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jacob Patrick             =  +0.56       72  |   +0.91  741 |   -0.34 2080 |  +11.78  646 |  SMU
1232  Reese Miller              =  +0.56      212  |   -0.35 2074 |   +0.91  605 |   +7.37  961 |  UTEP
1233  Myles Rigsby              =  +0.55      203  |   -0.82 2570 |   +1.38  294 |   +5.52 1085 |  Tulsa
1234  Massamba Diop             =  +0.55      155  |   +0.65  953 |   -0.09 1775 |   +9.24  825 |  Gonzaga
1235  Sean Cusano               =  +0.55      113  |   +1.13  562 |   -0.58 2352 |   +4.58 1147 |  Chattanooga
1236  JaQualon "JQ" Roberts     =  +0.55      107  |   -0.38 2116 |   +0.93  588 |  +10.76  714 |  Davidson
1237  Kaden Johnson             =  +0.55      142  |   -0.09 1759 |   +0.64  853 |   +3.37 1259 |  Eastern Mich.
1238  TJ Power                  =  +0.55      296  |   +0.15 1505 |   +0.40 1133 |   +0.93 1509 |  Penn
1239  Mookie Cook               =  +0.55      138  |   +0.49 1120 |   +0.06 1575 |   +5.70 1073 |  San Jose St.
1240  Cooper Noard              =  +0.54      218  |   +1.27  473 |   -0.73 2501 |   +1.03 1497 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Al Amadou                 =  +0.54       91  |   +1.26  487 |   -0.71 2484 |   -8.42 2348 |  Milwaukee
1242  Aaron Ekwere              =  +0.54      217  |   +0.38 1233 |   +0.16 1452 |   -0.45 1654 |  The Citadel
1243  Jaden Slaughter           =  +0.54      148  |   +0.56 1034 |   -0.03 1691 |   +0.39 1565 |  Sacred Heart
1244  Jackson Rasmussen         =  +0.54       76  |   +0.23 1403 |   +0.31 1256 |  +18.41  271 |  Oregon St.
1245  Terry McMorris            =  +0.54      147  |   +0.32 1311 |   +0.22 1352 |   +8.35  893 |  San Diego
1246  Cameron Jackson           =  +0.54      133  |   +1.51  354 |   -0.97 2719 |   +1.47 1458 |  Radford
1247  Dylan James               =  +0.53      188  |   -0.66 2412 |   +1.19  401 |  +16.83  349 |  George Washington
1248  Hudson Mayes              =  +0.53      179  |   +1.42  393 |   -0.89 2630 |   +9.31  818 |  New Mexico
1249  Rylie Marshall            =  +0.53       83  |   -0.10 1769 |   +0.63  864 |   -1.94 1788 |  Central Ark.
1250  Riley Kugel               =  +0.53      206  |   +1.17  536 |   -0.65 2417 |   +6.13 1048 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Zack Davidson             =  +0.53      177  |   +0.05 1597 |   +0.47 1054 |   +3.19 1279 |  Hawaii
1252  Linus Holmstrom           =  +0.52      184  |   +0.61  989 |   -0.08 1763 |   -1.90 1786 |  Youngstown St.
1253  Zoom Diallo               =  +0.52      200  |   +0.18 1474 |   +0.34 1211 |   +2.84 1315 |  Kentucky
1254  Harrison Beauchamp        =  +0.52      100  |   +1.07  598 |   -0.55 2324 |   -5.52 2095 |  Central Ark.
1255  Eric Michaels             =  +0.52      181  |   -0.03 1679 |   +0.55  968 |   +1.54 1448 |  American
1256  Foday Sheriff             =  +0.52      168  |   +1.64  290 |   -1.12 2834 |   -7.86 2305 |  Chicago St.
1257  Dillon Tingler            =  +0.51      139  |   +0.22 1414 |   +0.29 1271 |   +0.87 1515 |  Drexel
1258  Ethan Sabec               =  +0.51       81  |   -0.12 1794 |   +0.63  861 |   +4.93 1124 |  Princeton
1259  Jackson Sheffield         =  +0.51       64  |   -0.44 2176 |   +0.95  573 |  +21.91  158 |  Vanderbilt
1260  Joson Sanon               =  +0.51      148  |   +0.76  855 |   -0.25 1957 |  +11.77  647 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Elmarko Jackson           =  +0.51      280  |   +1.43  380 |   -0.92 2669 |   +8.61  879 |  Georgetown
1262  Maruan Cicic              =  +0.51       94  |   +1.21  516 |   -0.70 2468 |   -3.12 1894 |  Green Bay
1263  Malachi Moreno            =  +0.51      196  |   +1.88  197 |   -1.37 2990 |   +2.01 1403 |  Kentucky
1264  Cam Thrower               =  +0.51      130  |   +0.38 1230 |   +0.12 1503 |   -1.00 1704 |  Elon
1265  Ethan Kizer               =  +0.51       94  |   +0.24 1397 |   +0.27 1305 |   +4.24 1178 |  South Dakota
1266  Hudson Franz              =  +0.50      255  |   +0.18 1470 |   +0.32 1243 |   -1.57 1749 |  Maine
1267  Rory Hawke                =  +0.50       92  |   +1.06  601 |   -0.56 2334 |  +13.38  528 |  Saint Mary's (CA)
1268  Tyler Behrend             =  +0.50      134  |   +0.35 1266 |   +0.15 1467 |  +10.66  719 |  Grand Canyon
1269  Benicio Leons             =  +0.49      121  |   +0.46 1146 |   +0.03 1612 |   -8.20 2330 |  Stonehill
1270  Blake Forrest             =  +0.49      153  |   +0.09 1554 |   +0.39 1142 |   -0.15 1624 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Mohamed Sankhe            =  +0.48       87  |   -0.55 2288 |   +1.04  500 |   -0.95 1698 |  Washington St.
1272  Mikehi Williams           =  +0.48      137  |   +0.46 1144 |   +0.02 1631 |   +3.99 1196 |  Cornell
1273  Billy White III           =  +0.48      179  |   +1.37  412 |   -0.89 2640 |   +7.60  944 |  SMU
1274  Nigel James Jr.           =  +0.48      220  |   -1.44 2989 |   +1.92  118 |   +9.84  779 |  Marquette
1275  Sasa Ciani                =  +0.48       92  |   +0.38 1232 |   +0.10 1529 |   -2.94 1873 |  Sacramento St.
1276  Blake Buchanan            =  +0.48      151  |   -1.03 2749 |   +1.51  246 |  +12.11  614 |  Iowa St.
1277  Marqus Marion             =  +0.48      160  |   -0.20 1892 |   +0.68  828 |   -0.02 1609 |  ETSU
1278  Eren Banks                =  +0.48      178  |   +0.39 1223 |   +0.09 1537 |   +0.00 1605 |  App State
1279  Robert Vaihola            =  +0.48      216  |   +0.42 1193 |   +0.06 1573 |   +7.21  970 |  San Jose St.
1280  Jason Fontenet II         =  +0.47      207  |   +0.25 1386 |   +0.23 1347 |  +12.92  554 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Jahki Gupton              =  +0.47       96  |   +2.13  128 |   -1.66 3096 |   -6.35 2162 |  Norfolk St.
1282  Jayden Williams           =  +0.47       65  |   -0.22 1918 |   +0.69  814 |  -10.46 2512 |  Jackson St.
1283  Isaiah Chappell           =  +0.47      246  |   +0.23 1404 |   +0.24 1332 |   +3.60 1237 |  UC Davis
1284  Devon Pryor               =  +0.47      166  |   +0.13 1524 |   +0.34 1212 |   -1.44 1739 |  UTRGV
1285  Akir Souare               =  +0.46      114  |   -0.08 1744 |   +0.54  971 |  +13.44  525 |  Pittsburgh
1286  Darius Adams              =  +0.46      173  |   -0.01 1667 |   +0.48 1048 |  +12.39  592 |  NC State
1287  Jalin Holland             =  +0.46      186  |   -0.31 2030 |   +0.77  728 |   +4.33 1171 |  Colorado
1288  Dallas Hobbs              =  +0.46      206  |   +0.17 1489 |   +0.29 1282 |   +0.56 1540 |  Rice
1289  Elijah Duval              =  +0.46      158  |   +0.51 1098 |   -0.05 1725 |   +3.95 1203 |  UAB
1290  Kaseem Watson             =  +0.45      254  |   -0.46 2201 |   +0.92  598 |   +3.30 1268 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Tolu Samuels              =  +0.45       64  |   +0.20 1447 |   +0.25 1321 |   +9.28  820 |  NIU
1292  Connor Dubsky             =  +0.45      198  |   +1.45  372 |   -1.00 2745 |   -3.09 1891 |  UNC Asheville
1293  Chuck Love III            =  +0.45      148  |   -0.31 2025 |   +0.76  744 |   -4.06 1971 |  Austin Peay
1294  Isaiah Howard             =  +0.45      280  |   -0.19 1884 |   +0.64  856 |   -2.72 1862 |  Grambling
1295  Tristan Gross             =  +0.45      226  |   -0.50 2247 |   +0.95  568 |   -1.42 1736 |  Radford
1296  Derrion Reid              =  +0.45      223  |   +0.13 1518 |   +0.32 1249 |   +7.07  981 |  Oklahoma
1297  Jeremy Elyzee             =  +0.45      236  |   +1.64  288 |   -1.19 2878 |   +3.29 1269 |  UAB
1298  Jaylen Alexander          =  +0.44      160  |   -1.11 2797 |   +1.55  228 |   -2.49 1842 |  Kansas St.
1299  Bryson Lucas              =  +0.44      215  |   +1.94  178 |   -1.50 3047 |   -2.25 1824 |  FGCU
1300  Louie Semona              =  +0.44       85  |   +0.92  732 |   -0.48 2243 |   +3.25 1273 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Jean Lafleur              =  +0.44       91  |   -0.06 1721 |   +0.50 1018 |  -13.24 2687 |  ULM
1302  Christian Reeves          =  +0.44       87  |   +1.13  557 |   -0.69 2457 |  +13.54  514 |  Kansas
1303  Jabez Jenkins             =  +0.44      151  |   -0.13 1804 |   +0.57  931 |   +1.34 1470 |  Belmont
1304  Boden Kapke               =  +0.43      146  |   +0.61  987 |   -0.18 1866 |  +13.03  545 |  Nebraska
1305  Luke Jack                 =  +0.43      125  |   -0.63 2372 |   +1.06  480 |   -5.73 2115 |  Lipscomb
1306  James Graham              =  +0.43      207  |   -0.18 1875 |   +0.61  884 |   +2.50 1353 |  Alabama A&M
1307  Brandon Jennings          =  +0.43      193  |   +1.60  306 |   -1.17 2867 |   +5.46 1090 |  VCU
1308  Howie Keene               =  +0.42      174  |   +0.14 1511 |   +0.28 1289 |   +0.13 1588 |  Montana St.
1309  Tamiel Green              =  +0.42      127  |   +0.49 1121 |   -0.07 1744 |   -6.07 2141 |  Northern Ariz.
1310  Daniel Jacobsen           =  +0.42      234  |   +0.64  956 |   -0.22 1923 |   +6.61 1008 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Kevon Vanderhorst         =  +0.42      324  |   -0.98 2723 |   +1.40  286 |   -0.60 1669 |  Iona
1312  Precious Idiaru           =  +0.42      174  |   +0.56 1038 |   -0.14 1823 |   +0.57 1538 |  IU Indy
1313  Jackson Kiss              =  +0.41      158  |   -0.32 2037 |   +0.73  768 |   +3.83 1213 |  UNLV
1314  Terrell Wright            =  +0.41      119  |   +0.20 1450 |   +0.22 1363 |   -1.74 1767 |  UTRGV
1315  Benny Gealer              =  +0.41      211  |   +0.26 1368 |   +0.15 1462 |   +5.07 1111 |  UIC
1316  Augustus Gerhart          =  +0.40      171  |   -0.06 1716 |   +0.45 1069 |   +2.83 1316 |  Penn
1317  Roi Behar                 =  +0.39      238  |   -0.11 1777 |   +0.50 1025 |   -1.85 1782 |  Bryant
1318  Sebastian Mack            =  +0.39      270  |   +0.58 1022 |   -0.19 1876 |   +2.69 1329 |  UNLV
1319  Eli Pippins               =  +0.39      174  |   +0.20 1443 |   +0.19 1404 |  -18.00 2918 |  Mississippi Val.
1320  Krisnan-Cole Ioane        =  +0.39       83  |   -0.18 1874 |   +0.57  928 |   -8.23 2332 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Marcus Adams Jr.          =  +0.38       98  |   -0.85 2596 |   +1.23  369 |   +0.43 1558 |  Hawaii
1322  Aidan McDowell            =  +0.38      221  |   +0.01 1643 |   +0.37 1177 |   -5.62 2109 |  Sam Houston
1323  Tom Stoiber               =  +0.38       65  |   -0.87 2614 |   +1.25  357 |  +10.19  754 |  Davidson
1324  HARRY.BEAUCHAMP           =  +0.38       74  |   -0.04 1701 |   +0.43 1102 |   -3.72 1947 |  Central Ark.
1325  Brandon Garrison          =  +0.38      173  |   +1.31  450 |   -0.93 2682 |   +6.36 1024 |  Alabama
1326  Isaiah Henry              =  +0.38      236  |   +0.87  762 |   -0.49 2254 |   -5.63 2110 |  Queens (NC)
1327  Dennis Parker, Jr.        =  +0.38      123  |   +0.94  711 |   -0.56 2333 |   +7.89  924 |  Kansas
1328  Jaylen Smith              =  +0.38      234  |   +0.51 1096 |   -0.13 1810 |   +1.49 1457 |  Kansas City
1329  Tristan Vukotic           =  +0.38       87  |   +0.43 1178 |   -0.05 1731 |   +3.10 1291 |  Rice
1330  Federico Grani            =  +0.38       89  |   -0.01 1668 |   +0.39 1148 |  +12.36  595 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Kyrone Alexander          =  +0.37      284  |   -0.54 2277 |   +0.91  601 |   +1.29 1476 |  Boston U.
1332  Yaroslav Nikonov          =  +0.37      277  |   +0.59 1010 |   -0.21 1916 |   -3.07 1888 |  Portland St.
1333  Karl Poom                 =  +0.37      132  |   +1.01  640 |   -0.64 2408 |   -4.44 1997 |  North Dakota St.
1334  Jaden Daughtry            =  +0.37      152  |   +0.42 1191 |   -0.05 1722 |   +4.70 1140 |  Stony Brook
1335  Adrian Shackleton         =  +0.37      160  |   +0.06 1584 |   +0.31 1257 |   +0.31 1576 |  Tarleton St.
1336  Lazar Milosevic           =  +0.37      147  |   +0.92  734 |   -0.55 2320 |   +0.00 1606 |  Longwood
1337  Ognjen Stankovic          =  +0.37      262  |   -0.32 2041 |   +0.69  803 |   -4.43 1996 |  Manhattan
1338  Thomas Allard             =  +0.37      241  |   +0.89  755 |   -0.52 2281 |  +10.78  709 |  Penn St.
1339  JRob Croy                 =  +0.37      150  |   +1.23  507 |   -0.86 2606 |  +14.21  467 |  Arizona St.
1340  Amaree Abram              =  +0.37      214  |   -0.65 2394 |   +1.02  515 |   -1.11 1709 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Isaiah Malone             =  +0.37      160  |   +0.77  850 |   -0.40 2152 |   +3.10 1290 |  UCF
1342  Joshua Skinner            =  +0.37      124  |   -1.06 2768 |   +1.43  275 |   -4.46 2000 |  LIU
1343  Cal Liston                =  +0.37      101  |   +0.24 1395 |   +0.13 1497 |   +2.53 1348 |  VMI
1344  Marcus McDonald           =  +0.37      131  |   +0.22 1408 |   +0.14 1471 |   -9.23 2423 |  LSU New Orleans
1345  Alonzo Clawson-Smith      =  +0.36      171  |   +0.56 1036 |   -0.20 1900 |   -6.64 2187 |  Southeast Mo. St.
1346  Jefferson McLamb          =  +0.36      186  |   -0.15 1836 |   +0.51 1003 |   -1.54 1746 |  Charleston So.
1347  Kameron Foman             =  +0.36      227  |   +0.64  960 |   -0.28 1988 |   -8.59 2369 |  Chicago St.
1348  Tyus Parrish-Tillman      =  +0.36      210  |   -0.26 1971 |   +0.62  876 |   -0.77 1682 |  UC Riverside
1349  Preston Turner            =  +0.36      131  |   -1.46 2999 |   +1.82  144 |   +1.71 1430 |  UTSA
1350  Jonas Boulefaa            =  +0.36      124  |   +0.37 1245 |   -0.01 1669 |  +12.03  623 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Keelan Steele             =  +0.36       76  |   +0.49 1116 |   -0.13 1812 |   +0.53 1545 |  Mercer
1352  Jaden Johnson             =  +0.36      192  |   +1.87  199 |   -1.51 3050 |   -0.16 1625 |  La Salle
1353  Jordan Clayton            =  +0.36      223  |   +0.18 1469 |   +0.17 1426 |   +2.88 1311 |  Massachusetts
1354  Jordan Marsh              =  +0.35      127  |   +0.12 1536 |   +0.24 1334 |   +2.44 1359 |  Temple
1355  Noah Feddersen            =  +0.35      218  |   -0.64 2391 |   +1.00  528 |   +3.31 1267 |  Colorado
1356  TJ Nadeau                 =  +0.35      245  |   +0.31 1314 |   +0.04 1605 |   +0.51 1549 |  Tulane
1357  Sheek Pearson             =  +0.35       92  |   +0.44 1168 |   -0.09 1771 |   +8.83  863 |  Saint Louis
1358  Maki Johnson              =  +0.35      141  |   +1.03  632 |   -0.68 2449 |   +2.55 1347 |  ETSU
1359  Erich Harding             =  +0.34      150  |   -1.10 2793 |   +1.45  267 |   +2.73 1326 |  Marshall
1360  Camden Cerese             =  +0.34       73  |   -0.24 1944 |   +0.58  917 |   -0.56 1664 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Nyk Lewis                 =  +0.34      229  |   +0.75  871 |   -0.40 2156 |   +6.87  988 |  VCU
1362  Oskar Stumer              =  +0.34      172  |   -0.35 2072 |   +0.69  810 |   -5.58 2104 |  Denver
1363  Trap Johnson              =  +0.34      245  |   -0.16 1843 |   +0.50 1016 |   +1.43 1463 |  VMI
1364  Max Majerle               =  +0.34      143  |   +1.51  351 |   -1.17 2864 |   -9.83 2467 |  Northern Ariz.
1365  Malik Mack                =  +0.34      276  |   +0.08 1564 |   +0.26 1315 |   +4.04 1192 |  Providence
1366  Kany Musungay Tchanda     =  +0.34      125  |   +0.90  744 |   -0.56 2335 |   -3.06 1887 |  Longwood
1367  Manie Joses               =  +0.34       94  |   -0.64 2389 |   +0.98  545 |   +1.69 1432 |  Hawaii
1368  Jermaine Washington       =  +0.34      193  |   +0.28 1355 |   +0.06 1582 |   -2.94 1872 |  New Mexico St.
1369  Justus McNair             =  +0.34      186  |   +0.26 1374 |   +0.08 1551 |   +2.23 1376 |  Valparaiso
1370  Tyler Mason               =  +0.34      142  |   -0.27 1990 |   +0.61  888 |   -6.50 2174 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Isaiah Sutherland         =  +0.33      141  |   +0.38 1236 |   -0.04 1714 |   -4.66 2014 |  Green Bay
1372  B.J. Edwards              =  +0.33      221  |   +0.63  975 |   -0.29 2001 |   +5.39 1093 |  Oklahoma
1373  Caden Pierce              =  +0.33      187  |   -0.14 1815 |   +0.47 1053 |   +5.31 1099 |  Purdue
1374  Dominic Pangonis          =  +0.33      111  |   +0.55 1053 |   -0.22 1921 |  +11.53  664 |  Wright St.
1375  Nate Guerengomba          =  +0.33       94  |   +0.26 1376 |   +0.07 1560 |   -5.45 2085 |  Quinnipiac
1376  DJ Sandi                  =  +0.33       83  |   -0.80 2551 |   +1.13  439 |   +1.39 1467 |  American
1377  Anton Strelnikov          =  +0.33      135  |   +0.21 1424 |   +0.12 1515 |   +1.77 1423 |  Dartmouth
1378  Nino Carter-Smith         =  +0.33       77  |   +0.63  970 |   -0.30 2017 |   +0.60 1537 |  NIU
1379  Petar Majstorovic         =  +0.33      202  |   +0.70  909 |   -0.38 2126 |   +0.88 1514 |  Pepperdine
1380  Cam Scott                 =  +0.33      244  |   +1.81  217 |   -1.49 3046 |   -0.84 1691 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Isaac Davis               =  +0.33      188  |   +0.70  912 |   -0.38 2124 |   +0.66 1531 |  Utah Valley
1382  Rob Dockery               =  +0.33      162  |   -0.37 2108 |   +0.69  802 |   +3.95 1202 |  La Salle
1383  Tanner Davis              =  +0.32       65  |   +0.53 1072 |   -0.20 1904 |   +3.63 1234 |  Utah Valley
1384  Christophe Pare           =  +0.32       82  |   -0.51 2249 |   +0.83  677 |   -8.30 2336 |  UIW
1385  Victory Onuetu            =  +0.32       88  |   -1.11 2800 |   +1.43  276 |   +9.77  782 |  Wisconsin
1386  Vincent Delano            =  +0.32      176  |   +0.26 1367 |   +0.06 1581 |   -7.26 2239 |  Northern Colo.
1387  Josh Irving               =  +0.32      124  |   -0.26 1972 |   +0.58  916 |  +10.36  747 |  Texas A&M
1388  Turk Brown                =  +0.32      161  |   +1.32  440 |   -1.01 2753 |   -2.71 1860 |  FGCU
1389  Madden Collins            =  +0.32      270  |   +1.42  395 |   -1.10 2820 |   +0.44 1557 |  American
1390  Evan Chatman              =  +0.32      133  |   -1.39 2965 |   +1.70  180 |  +10.65  721 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Halil Barre               =  +0.32       64  |   -0.20 1890 |   +0.51  997 |   +9.22  826 |  Akron
1392  Ace Buckner               =  +0.32      283  |   +1.39  400 |   -1.08 2810 |   +1.21 1483 |  Clemson
1393  Dean Hogans               =  +0.31      103  |   +0.30 1326 |   +0.01 1639 |   +1.16 1487 |  American
1394  Kelvin Odih               =  +0.31      148  |   -0.38 2114 |   +0.69  804 |   +4.05 1191 |  Fordham
1395  Dusan Makitan             =  +0.31      234  |   +1.23  502 |   -0.92 2671 |   +3.35 1262 |  Ohio
1396  Zach Kinziger             =  +0.31       98  |   +0.42 1181 |   -0.11 1795 |   +9.09  840 |  Wisconsin
1397  Kavien Jones              =  +0.31       84  |   +0.31 1318 |   -0.00 1655 |   -7.67 2291 |  Tennessee St.
1398  Nehemiah Lawrence         =  +0.31      103  |   -0.75 2489 |   +1.05  484 |   -8.53 2360 |  Hampton
1399  Tom House                 =  +0.31      241  |   +0.79  837 |   -0.48 2244 |   +5.51 1087 |  Furman
1400  Timoty van der Knaap      =  +0.31      153  |   -1.20 2860 |   +1.51  245 |   -2.47 1841 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Keoni Sacco               =  +0.30       69  |   +1.02  637 |   -0.71 2485 |   +7.67  940 |  Saint Joseph's
1402  JJ Gray                   =  +0.30      132  |   +0.77  848 |   -0.47 2228 |   -5.54 2097 |  Long Beach St.
1403  Tristan Hankins           =  +0.30      251  |   +0.54 1065 |   -0.24 1941 |   +0.97 1504 |  UT Arlington
1404  Carl Thompson III         =  +0.30      120  |   +0.47 1143 |   -0.17 1852 |   +1.52 1453 |  Purdue Fort Wayne
1405  Max Alexander             =  +0.30      181  |   +0.67  932 |   -0.37 2122 |   +6.61 1006 |  Houston Christian
1406  Malik Shackleford         =  +0.30       83  |   +0.76  853 |   -0.46 2226 |  -12.89 2672 |  Coppin St.
1407  Stefanos Spartalis        =  +0.30      241  |   -0.95 2693 |   +1.24  362 |  -11.10 2555 |  Monmouth
1408  Ousseynou Sambe           =  +0.29      102  |   -0.31 2031 |   +0.61  886 |   +2.13 1389 |  UT Martin
1409  Rene D'Amelio             =  +0.29      125  |   -0.24 1951 |   +0.54  977 |   -1.15 1713 |  California Baptist
1410  Del Jones                 =  +0.29       97  |   -0.88 2623 |   +1.17  411 |   +9.03  847 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Carlos Medlock Jr.        =  +0.29      100  |   +0.64  954 |   -0.35 2096 |  +10.52  731 |  Michigan St.
1412  Luka Toews                =  +0.29      198  |   -0.31 2027 |   +0.60  897 |   +5.40 1092 |  Furman
1413  Martay Barnes             =  +0.29      106  |   +0.42 1190 |   -0.13 1813 |  +14.22  466 |  Florida St.
1414  Elijah Flowers            =  +0.29       80  |   -0.22 1926 |   +0.51 1002 |   -5.57 2102 |  Holy Cross
1415  Kenyon Giles              =  +0.29      227  |   +0.89  753 |   -0.60 2374 |   +8.79  865 |  Wichita St.
1416  Ashley Sims, II           =  +0.29      194  |   +0.12 1532 |   +0.17 1434 |  -11.14 2560 |  Southeastern La.
1417  Tiefing Diawara           =  +0.29       91  |   +1.13  559 |   -0.85 2596 |  +10.10  758 |  South Fla.
1418  Issac Williamson          =  +0.29      170  |   -1.06 2769 |   +1.35  310 |   +1.88 1415 |  UNLV
1419  Parker Friedrichsen       =  +0.28       95  |   -0.05 1709 |   +0.33 1230 |   +5.85 1063 |  Washington
1420  Alexander Leeth           =  +0.28      122  |   -0.44 2177 |   +0.72  778 |   -0.25 1631 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Dellquan Warren           =  +0.28      108  |   +0.79  839 |   -0.51 2268 |   -1.30 1725 |  McNeese
1422  Trey Miller               =  +0.28      102  |   -0.13 1807 |   +0.41 1123 |   -6.57 2180 |  Alabama St.
1423  Jeremiah Cherry           =  +0.27      198  |   +1.03  626 |   -0.76 2524 |   +6.57 1011 |  San Diego St.
1424  Bruce Branch III          =  +0.27      228  |   -0.24 1947 |   +0.51 1005 |   +9.39  812 |  BYU
1425  Gage Lattimore            =  +0.27      108  |   -0.56 2298 |   +0.83  676 |   +1.85 1420 |  James Madison
1426  Vernon Collins Jr.        =  +0.27       92  |   -0.34 2066 |   +0.61  892 |   -2.63 1854 |  UNC Greensboro
1427  Chris Mubiru              =  +0.27      159  |   +0.61  986 |   -0.35 2083 |   +7.47  952 |  Houston Christian
1428  Boden Williams            =  +0.26      213  |   +0.41 1204 |   -0.14 1822 |   -3.24 1906 |  Oral Roberts
1429  Arturo Dean               =  +0.26      233  |   +0.59 1012 |   -0.32 2045 |   +2.93 1306 |  UCF
1430  Karter Knox               =  +0.26      227  |   +0.45 1156 |   -0.19 1880 |   +4.35 1167 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Evan Sterck               =  +0.26      145  |   +0.22 1405 |   +0.04 1603 |  -10.56 2523 |  Jacksonville
1432  Aliou Maiga               =  +0.26       87  |   +0.72  891 |   -0.47 2227 |   +7.25  965 |  Arkansas St.
1433  Markus Maxwell-Grimes     =  +0.25       96  |   +0.58 1019 |   -0.33 2053 |   -6.33 2161 |  Mercyhurst
1434  Jason Clarke Jr.          =  +0.25      133  |   +0.49 1119 |   -0.24 1937 |   +1.36 1469 |  IU Indy
1435  Quentin Duncan            =  +0.25      121  |   -0.11 1785 |   +0.36 1188 |   -5.32 2069 |  NJIT
1436  Devyn Martin              =  +0.25       92  |   -0.17 1866 |   +0.42 1105 |   -1.38 1734 |  Lipscomb
1437  Kristian Gonzalez         =  +0.25      165  |   +0.06 1587 |   +0.19 1403 |   -3.34 1913 |  Idaho
1438  Carl Daughtery Jr.        =  +0.24      174  |   +0.26 1373 |   -0.01 1672 |   +1.65 1436 |  Kansas City
1439  KC Ugwuakazi              =  +0.24      155  |   -0.18 1876 |   +0.42 1103 |   -9.04 2409 |  Robert Morris
1440  Michael Madueme           =  +0.24      160  |   -1.10 2792 |   +1.34  315 |   +6.28 1033 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Matija Samar              =  +0.24      131  |   +0.77  852 |   -0.53 2297 |   +3.08 1294 |  Kansas City
1442  Hank Alvey                =  +0.24      220  |   +0.46 1147 |   -0.22 1924 |   -0.89 1694 |  Lehigh
1443  Kareem Stagg              =  +0.23      178  |   +1.33  438 |   -1.09 2813 |   +5.89 1059 |  Georgia
1444  Tajuan Simpkins           =  +0.23      180  |   +1.16  541 |   -0.93 2675 |   +5.69 1074 |  Mississippi St.
1445  Alliou Fall               =  +0.23      133  |   -0.86 2609 |   +1.09  457 |   +1.53 1452 |  Iona
1446  Josh Smith                =  +0.23      174  |   +0.81  817 |   -0.57 2342 |   -6.27 2157 |  Southern Ind.
1447  Jamie Kaiser, Jr.         =  +0.23      278  |   +0.67  937 |   -0.44 2193 |   +3.57 1239 |  Richmond
1448  Tyler Wagner              =  +0.23       88  |   -0.33 2056 |   +0.57  936 |   +0.52 1548 |  North Dakota
1449  Cauã Pacheco              =  +0.23      201  |   -0.24 1949 |   +0.47 1050 |   -2.32 1828 |  Troy
1450  Alex Atkinson             =  +0.23      129  |   -1.31 2918 |   +1.54  231 |   +5.07 1112 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Xavier Brown              =  +0.23       67  |   -0.10 1767 |   +0.33 1234 |   +7.22  968 |  UNCW
1452  Trevian Carson            =  +0.23       86  |   -0.83 2575 |   +1.05  485 |  +10.91  703 |  Cincinnati
1453  Jase Butler               =  +0.23      284  |   +0.91  740 |   -0.68 2451 |   +1.44 1462 |  Colorado St.
1454  Kaden Cooper              =  +0.22      142  |   +0.39 1224 |   -0.16 1851 |   +5.05 1114 |  East Carolina
1455  Tony Williams             =  +0.22      202  |   -0.17 1851 |   +0.39 1149 |   +4.74 1137 |  Fairfield
1456  Omer Mayer                =  +0.22      126  |   -0.84 2592 |   +1.07  478 |   +4.81 1132 |  Purdue
1457  Stef van Bussel           =  +0.22      169  |   +0.52 1084 |   -0.30 2015 |   +0.76 1525 |  South Dakota
1458  Chad Cook                 =  +0.22      105  |   -1.25 2881 |   +1.48  257 |   +2.28 1372 |  Richmond
1459  Ronald Jessamy            =  +0.22      105  |   -0.20 1895 |   +0.42 1109 |  +16.85  348 |  Texas St.
1460  Ben Shtolzberg            =  +0.22      122  |   +0.48 1130 |   -0.26 1962 |  +12.94  553 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Donovan Williams Jr.      =  +0.22       92  |   +0.99  659 |   -0.77 2533 |   +9.15  832 |  Georgia
1462  Sammie Yeanay             =  +0.22      166  |   -0.30 2021 |   +0.52  992 |   +7.68  939 |  California
1463  Gioacchino Panzini        =  +0.22       92  |   -0.47 2207 |   +0.68  819 |   +3.48 1247 |  Cornell
1464  Chidi Chiakwelu           =  +0.22      159  |   +0.07 1577 |   +0.14 1473 |   -6.90 2212 |  Presbyterian
1465  Deke Cooper Jr            =  +0.21      108  |   +0.28 1351 |   -0.07 1746 |   +2.67 1330 |  Army West Point
1466  Oskar Giltay              =  +0.21      123  |   -0.47 2204 |   +0.68  824 |   +6.50 1017 |  UConn
1467  Nedas Raupelis            =  +0.21      144  |   +0.51 1093 |   -0.30 2012 |  +10.20  753 |  Rhode Island
1468  Luke Gray                 =  +0.21      170  |   +0.15 1502 |   +0.06 1577 |   -2.95 1875 |  Oral Roberts
1469  Jerry Easter II           =  +0.21       72  |   +0.16 1498 |   +0.05 1590 |   -0.44 1653 |  Oregon
1470  Andrew Osasuyi            =  +0.21       91  |   -0.34 2065 |   +0.55  962 |   +6.18 1041 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Kanye Clary               =  +0.21       89  |   +0.08 1566 |   +0.13 1502 |   +3.49 1245 |  Oklahoma St.
1472  Dillon Watt               =  +0.20      206  |   +0.32 1302 |   -0.12 1803 |   -2.10 1807 |  Army West Point
1473  Chaze Harris              =  +0.20      167  |   +0.80  826 |   -0.60 2371 |   +3.51 1244 |  Charlotte
1474  Jaden Steppe              =  +0.20      149  |   +0.52 1087 |   -0.32 2042 |   -0.17 1627 |  Montana St.
1475  Damarion Bonds            =  +0.20      123  |   +0.36 1255 |   -0.16 1849 |   -8.50 2356 |  Alabama St.
1476  Dwayne Aristode           =  +0.20      106  |   +1.00  649 |   -0.80 2562 |   +0.45 1556 |  Oregon
1477  Dwayne Pierce             =  +0.20      258  |   +0.15 1504 |   +0.05 1593 |   -4.64 2013 |  Grambling
1478  Brady MacAdams            =  +0.20       93  |   -0.39 2125 |   +0.59  913 |   -0.03 1610 |  Marist
1479  Papa Amadou Kante         =  +0.19      136  |   +0.04 1608 |   +0.15 1455 |   -3.36 1915 |  Little Rock
1480  KJ Martin Jr.             =  +0.19      161  |   +1.06  604 |   -0.87 2614 |   +4.88 1127 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Ryan Lafferty             =  +0.19      110  |   +0.31 1321 |   -0.11 1794 |   -3.68 1944 |  Idaho
1482  Oliver Junker             =  +0.19       76  |   -0.19 1889 |   +0.38 1161 |   -3.08 1889 |  North Dakota St.
1483  Joe Hurlburt              =  +0.19      192  |   +1.00  654 |   -0.81 2567 |   -2.18 1817 |  The Citadel
1484  Xander Pintelon           =  +0.18      136  |   -0.59 2330 |   +0.77  727 |   +3.55 1243 |  Wake Forest
1485  Austin Williford          =  +0.18      191  |   -0.64 2383 |   +0.82  689 |   +5.65 1077 |  Saint Joseph's
1486  Tre Powell                =  +0.18       86  |   +0.85  784 |   -0.67 2438 |   -8.60 2372 |  Alabama St.
1487  Jadis Jones               =  +0.18      111  |   -0.07 1730 |   +0.24 1327 |   +9.88  776 |  Southern California
1488  Cade Bennett              =  +0.18      131  |   +0.99  662 |   -0.81 2566 |   -7.78 2299 |  Northern Ariz.
1489  Vladimir Khryapa          =  +0.17       64  |   -0.11 1780 |   +0.28 1285 |   +2.51 1351 |  UT Martin
1490  Alex Zakheim              =  +0.17      111  |   +0.67  934 |   -0.50 2262 |   +1.54 1450 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Didier Maleng             =  +0.17       78  |   -0.23 1931 |   +0.39 1145 |   -5.14 2048 |  Southern Ind.
1492  Ponce James               =  +0.17      178  |   -1.12 2807 |   +1.29  336 |   +2.93 1307 |  N.C. A&T
1493  Noah Mendy                =  +0.17      177  |   +0.29 1344 |   -0.12 1805 |   +3.04 1297 |  FIU
1494  Ty Pence                  =  +0.17      184  |   -0.47 2209 |   +0.64  857 |   +6.30 1029 |  Akron
1495  Jaheem Webber             =  +0.17      170  |   -0.17 1865 |   +0.34 1216 |   +3.18 1281 |  Southern Ill.
1496  Chansey Willis Jr.        =  +0.16      187  |   +0.35 1268 |   -0.18 1874 |   -3.15 1898 |  Kent St.
1497  Brendan Coyle             =  +0.16      290  |   +0.47 1141 |   -0.31 2024 |   +0.98 1502 |  Siena
1498  Malick Diallo             =  +0.16      114  |   -0.62 2350 |   +0.78  725 |   +0.80 1522 |  Loyola Chicago
1499  Collin O'Connor           =  +0.16      123  |   +0.22 1411 |   -0.06 1737 |   +1.71 1429 |  Stony Brook
1500  Blake Nettles             =  +0.16      106  |   +0.33 1297 |   -0.17 1856 |  -10.57 2524 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  John Bol                  =  +0.16      188  |   -0.29 2005 |   +0.44 1080 |   +4.39 1165 |  UCF
1502  Malchiah Marable          =  +0.16      101  |   -0.74 2480 |   +0.90  618 |   -6.37 2165 |  Central Ark.
1503  Kyle Waltz                =  +0.16      131  |   +1.17  533 |   -1.02 2769 |   +6.69 1002 |  Miami (OH)
1504  Qadir Martin              =  +0.15      121  |   +0.37 1249 |   -0.21 1914 |   +3.67 1229 |  Fairfield
1505  David Wilson              =  +0.15      143  |   -0.01 1666 |   +0.17 1438 |   -6.93 2214 |  SIUE
1506  KiJan Robinson            =  +0.15      105  |   -0.36 2093 |   +0.51 1004 |   +1.50 1455 |  Binghamton
1507  Levi Ball                 =  +0.15      176  |   -0.47 2211 |   +0.62  873 |   +4.55 1153 |  Kennesaw St.
1508  JaVaughn Hannah           =  +0.15      248  |   +0.86  778 |   -0.71 2476 |   +5.11 1109 |  San Jose St.
1509  Jayden Fort               =  +0.15       73  |   +1.52  343 |   -1.37 2982 |   +1.94 1406 |  Charlotte
1510  Melakih Cunningham        =  +0.15      143  |   +0.70  914 |   -0.55 2322 |   -1.52 1744 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Kevin Overton             =  +0.15      163  |   -0.98 2718 |   +1.13  441 |   +5.66 1076 |  Auburn
1512  Jaxson Ford               =  +0.15      110  |   -0.90 2635 |   +1.05  492 |   -5.91 2128 |  East Texas A&M
1513  Ivan Juric                =  +0.15      250  |   +0.16 1494 |   -0.01 1676 |   +8.92  857 |  Penn St.
1514  Trey Williams Jr          =  +0.14      131  |   -0.14 1820 |   +0.28 1284 |   +0.93 1510 |  Missouri St.
1515  Arrinten Page             =  +0.14      137  |   -0.60 2336 |   +0.74  758 |   +3.78 1218 |  Providence
1516  EJ Vernon                 =  +0.14      117  |   -0.77 2517 |   +0.91  604 |   +1.71 1431 |  Boston U.
1517  Anthony Robinson          =  +0.14      160  |   +1.14  550 |   -1.00 2743 |   +1.12 1490 |  Pepperdine
1518  Jaret Valencia            =  +0.14       69  |   -0.36 2086 |   +0.50 1026 |   +4.63 1143 |  Wichita St.
1519  Kalen Garry               =  +0.14       73  |   -0.74 2478 |   +0.88  636 |   +1.10 1492 |  South Dakota St.
1520  Marvin McGhee IV          =  +0.14      120  |   +1.08  594 |   -0.94 2687 |   +7.63  943 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Mathieu Grujicic          =  +0.14      215  |   +0.15 1509 |   -0.01 1665 |   -2.09 1806 |  Radford
1522  Mikah Ballew              =  +0.13      174  |   +0.79  838 |   -0.65 2422 |   -2.45 1838 |  CSUN
1523  Harry Bates               =  +0.13      118  |   -1.28 2894 |   +1.41  283 |   -6.23 2154 |  Denver
1524  Kai Shinholster           =  +0.13       86  |   -0.50 2238 |   +0.63  862 |   +6.53 1014 |  Minnesota
1525  Eric Parnell              =  +0.13      122  |   +0.65  946 |   -0.52 2290 |   +3.39 1257 |  Georgia St.
1526  Billy Smith               =  +0.13      197  |   +0.74  879 |   -0.61 2380 |   +0.54 1542 |  IU Indy
1527  Orlando Lovejoy           =  +0.13      231  |   +0.04 1611 |   +0.09 1541 |   -4.72 2019 |  Green Bay
1528  Vasileious Pourlidas      =  +0.13      100  |   +0.34 1273 |   -0.22 1918 |   +4.47 1161 |  N.C. A&T
1529  Peter Da Cruz             =  +0.13       94  |   -0.09 1751 |   +0.21 1369 |   -8.51 2357 |  Hampton
1530  Elhadji Diallo            =  +0.12      122  |   -1.28 2897 |   +1.41  284 |   +1.15 1488 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Mitchell Taylor           =  +0.12      129  |   -0.34 2057 |   +0.46 1064 |   -1.86 1783 |  South Carolina St.
1532  Malachi Palmer            =  +0.12       67  |   -0.27 1981 |   +0.39 1146 |  +11.41  668 |  Minnesota
1533  Isaac Celiscar            =  +0.12      188  |   -0.62 2359 |   +0.74  754 |   +8.28  899 |  Baylor
1534  Wei Lin                   =  +0.12       99  |   +0.63  974 |   -0.51 2269 |   +5.24 1103 |  Oregon
1535  Simeon Wilcher            =  +0.12      176  |   -0.26 1966 |   +0.38 1171 |   +6.38 1021 |  Seton Hall
1536  Landon Clark              =  +0.12      225  |   +0.47 1136 |   -0.35 2100 |   +0.34 1574 |  Princeton
1537  Brooklyn Hicks            =  +0.11      186  |   -0.27 1985 |   +0.38 1157 |   -1.12 1710 |  CSUN
1538  Charlie Dimmock           =  +0.11       88  |   +0.08 1570 |   +0.04 1608 |   -5.35 2071 |  Denver
1539  Jeremiah Jenkins          =  +0.11      307  |   -0.08 1742 |   +0.19 1396 |   -1.35 1731 |  Brown
1540  Paul Jones III            =  +0.11      178  |   -0.17 1864 |   +0.28 1287 |   +3.40 1255 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Augusto Cassia            =  +0.11      169  |   -1.16 2827 |   +1.26  346 |   +5.67 1075 |  UTEP
1542  Maximo Adams              =  +0.11      198  |   -0.17 1859 |   +0.28 1293 |   +5.51 1088 |  North Carolina
1543  Rykan Woo                 =  +0.11       75  |   -0.04 1702 |   +0.15 1459 |   +1.57 1442 |  Brown
1544  David Fuchs               =  +0.10      148  |   +0.03 1626 |   +0.08 1552 |   +1.32 1472 |  Clemson
1545  Chris Morgan              =  +0.10      124  |   -0.06 1715 |   +0.16 1447 |   +1.56 1446 |  Purdue Fort Wayne
1546  Josh Pascarelli           =  +0.10      267  |   +0.41 1195 |   -0.31 2028 |   +1.25 1478 |  Colorado St.
1547  Chance Trujillo           =  +0.10      255  |   -0.79 2540 |   +0.89  619 |   +0.79 1523 |  Hawaii
1548  Mike Williams III         =  +0.10       81  |   -0.76 2508 |   +0.86  648 |   +1.51 1454 |  Tulsa
1549  Andre Mills               =  +0.10      190  |   +0.47 1131 |   -0.37 2118 |   +5.65 1078 |  Maryland
1550  Mantas Kocanas            =  +0.10      102  |   +0.30 1328 |   -0.20 1893 |   +5.05 1113 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Courtland Muldrew         =  +0.10      103  |   -0.32 2039 |   +0.42 1108 |  +11.93  633 |  Georgia Tech
1552  Matai Baptiste            =  +0.10      146  |   +0.30 1322 |   -0.20 1905 |   +1.32 1473 |  Boston U.
1553  Isak Homelius             =  +0.10      151  |   +1.01  641 |   -0.91 2659 |  -11.24 2573 |  Eastern Wash.
1554  Marcus Eaves              =  +0.10      127  |   +1.04  617 |   -0.94 2690 |   -7.35 2253 |  Southeast Mo. St.
1555  Louis Hutchinson          =  +0.10      125  |   -0.23 1934 |   +0.33 1238 |   -9.29 2429 |  West Ga.
1556  Tijan Saine Jr.           =  +0.10      233  |   +0.45 1158 |   -0.35 2093 |   +2.01 1404 |  FIU
1557  Jarred Hall               =  +0.10      113  |   +0.60  998 |   -0.50 2260 |   -0.14 1623 |  Middle Tenn.
1558  B.B. Knight               =  +0.10       83  |   -0.32 2033 |   +0.41 1116 |   -1.51 1743 |  UTRGV
1559  Khalil London             =  +0.09      208  |   +0.58 1020 |   -0.49 2248 |  -15.69 2811 |  ULM
1560  Chudi Dioramma            =  +0.09      128  |   +0.43 1174 |   -0.34 2082 |   +3.76 1222 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Ante Beljan               =  +0.09      101  |   +0.56 1043 |   -0.47 2229 |   -1.88 1784 |  UNC Greensboro
1562  Josh Pickett              =  +0.09      198  |   -0.94 2680 |   +1.03  507 |   -5.85 2122 |  LIU
1563  Guillaume Grotzinger      =  +0.09      203  |   -0.25 1955 |   +0.33 1227 |   +1.56 1445 |  Loyola Chicago
1564  Braylon Wenger            =  +0.09      250  |   -0.57 2302 |   +0.66  842 |   +0.47 1554 |  Louisiana Tech
1565  Douglas Langford          =  +0.09      165  |   +0.06 1596 |   +0.03 1614 |   +4.57 1150 |  Columbia
1566  Caden Bell                =  +0.09      153  |   +0.07 1575 |   +0.01 1643 |   -4.32 1989 |  UTRGV
1567  Cole Cloer                =  +0.08      201  |   -0.14 1826 |   +0.23 1349 |   +3.09 1293 |  Alabama
1568  Jaxson Terry              =  +0.08       67  |   +0.12 1529 |   -0.04 1706 |   -0.09 1617 |  Boston U.
1569  Romari Robinson           =  +0.08       75  |   +0.95  697 |   -0.87 2616 |   -5.85 2123 |  Sacramento St.
1570  Tylon Chatman             =  +0.08      205  |   -0.62 2358 |   +0.71  791 |   -3.68 1945 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  George Natsvlishvili      =  +0.08      124  |   +0.06 1590 |   +0.02 1623 |   -0.68 1675 |  Winthrop
1572  Liam McChesney            =  +0.08      184  |   +0.40 1210 |   -0.32 2043 |   -4.99 2038 |  Manhattan
1573  Junjie Wang               =  +0.08      197  |   -0.75 2492 |   +0.83  681 |   +2.30 1370 |  Massachusetts
1574  Keshawn Fisher            =  +0.08      270  |   +1.35  428 |   -1.27 2924 |   -5.46 2088 |  Winthrop
1575  Colin Hardrick            =  +0.07      160  |   +0.50 1107 |   -0.42 2175 |   +0.54 1543 |  NIU
1576  Edwin Daniel              =  +0.07       76  |   -0.78 2530 |   +0.85  659 |   +1.53 1451 |  SFA
1577  Eian Elmer                =  +0.07      174  |   -0.65 2402 |   +0.72  774 |   +8.30  897 |  Wisconsin
1578  Carter Hopoi              =  +0.07      214  |   -0.18 1877 |   +0.25 1323 |   +2.64 1336 |  Valparaiso
1579  Jasiah Cannady            =  +0.07      223  |   -0.63 2369 |   +0.70  795 |   +0.36 1571 |  UMass Lowell
1580  Shaun Wysocki             =  +0.07      217  |   -0.23 1938 |   +0.30 1265 |   -6.99 2219 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Antoine Lorick III        =  +0.07      168  |   -0.34 2058 |   +0.40 1130 |   -6.23 2152 |  Buffalo
1582  Chase Konieczny           =  +0.06      224  |   +1.39  403 |   -1.32 2955 |   -3.02 1883 |  FGCU
1583  Ja'Corey Lipkins          =  +0.06      199  |   +0.03 1628 |   +0.04 1601 |   -4.30 1988 |  UNC Asheville
1584  Solomon Ominu             =  +0.06      113  |   -0.53 2266 |   +0.60  901 |  -11.37 2580 |  LSU New Orleans
1585  Gavin Headings            =  +0.06      112  |   +0.48 1128 |   -0.42 2166 |   -5.37 2074 |  Cleveland St.
1586  Andrew Ball               =  +0.06      141  |   +0.41 1205 |   -0.34 2081 |   +2.05 1398 |  Richmond
1587  Jaiden Glover-Toscano     =  +0.06      213  |   -0.47 2215 |   +0.54  978 |   +6.21 1038 |  Saint Joseph's
1588  Josh Harris               =  +0.06      209  |   +0.77  851 |   -0.71 2473 |   +4.76 1136 |  Fla. Atlantic
1589  Bryce Quinet              =  +0.06      255  |   +0.56 1045 |   -0.50 2258 |   -1.67 1761 |  Evansville
1590  Jonathan Griman           =  +0.06       68  |   -0.10 1775 |   +0.16 1443 |   +1.18 1486 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Isaiah Miranda            =  +0.06       83  |   -0.21 1912 |   +0.27 1311 |  -10.97 2544 |  Grambling
1592  Alex Egbuonu              =  +0.06       88  |   +0.18 1476 |   -0.12 1804 |  +10.81  707 |  Marquette
1593  Kent Jackson              =  +0.05      265  |   -0.51 2252 |   +0.57  935 |   -6.49 2172 |  North Florida
1594  Jake West                 =  +0.05      296  |   +0.75  870 |   -0.69 2455 |   +1.07 1493 |  Northwestern
1595  Caden Symons              =  +0.05      194  |   +0.19 1455 |   -0.14 1818 |   -1.61 1756 |  Evansville
1596  Hayden Johns              =  +0.05      149  |   -0.10 1761 |   +0.15 1466 |   -2.42 1834 |  Vermont
1597  Aeneas Alexander          =  +0.05      169  |   -0.24 1950 |   +0.29 1272 |   +3.20 1278 |  North Texas
1598  Jerimiyah Smith           =  +0.05       92  |   +0.03 1627 |   +0.02 1628 |   +0.96 1506 |  UT Arlington
1599  Jamari Phillips           =  +0.05      176  |   -0.13 1803 |   +0.18 1421 |   -1.66 1760 |  Washington St.
1600  EESHER.SINGH.SARAI        =  +0.05      117  |   +0.70  910 |   -0.65 2424 |   -8.26 2333 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Denis Badalau             =  +0.05       85  |   -0.40 2131 |   +0.44 1078 |   +3.31 1266 |  Towson
1602  Ne'quan Brown             =  +0.05      171  |   +0.59 1006 |   -0.55 2317 |   -3.87 1957 |  Green Bay
1603  TJ Burch                  =  +0.04      156  |   -0.42 2163 |   +0.47 1059 |   +0.51 1551 |  Utah
1604  Mike Evbagharu            =  +0.04      142  |   +1.04  622 |   -1.00 2742 |  -10.13 2485 |  North Ala.
1605  Jibbe Sicking             =  +0.04      166  |   -0.57 2305 |   +0.61  881 |   +0.76 1526 |  Kansas City
1606  Caden Powell              =  +0.04      142  |   -0.30 2014 |   +0.34 1215 |   +7.33  963 |  Baylor
1607  Trashaun Combs-Pierce     =  +0.04       79  |   -0.15 1835 |   +0.19 1402 |   -6.64 2188 |  Louisiana Tech
1608  Mert Kocagozoglu          =  +0.04      104  |   +0.75  865 |   -0.71 2482 |   -9.02 2407 |  Bucknell
1609  Julius Price              =  +0.04      324  |   +0.41 1203 |   -0.37 2111 |   +4.65 1142 |  Stanford
1610  Mikhail Dulkay            =  +0.04      115  |   -0.83 2574 |   +0.86  651 |   -8.07 2317 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Fabian Flores             =  +0.04      131  |   -1.32 2922 |   +1.35  307 |   +9.81  781 |  DePaul
1612  Diego Trejo-Delgado       =  +0.04       88  |   +0.00 1655 |   +0.03 1609 |   -6.02 2137 |  Idaho
1613  Kaden Tate                =  +0.04      172  |   -1.51 3018 |   +1.54  233 |   -6.24 2155 |  North Dakota St.
1614  Mikhail Pocknett          =  +0.03      150  |   -0.17 1857 |   +0.20 1386 |  -13.11 2683 |  Gardner-Webb
1615  Isaiah Walter             =  +0.03      227  |   +0.26 1365 |   -0.23 1933 |   -0.40 1645 |  UMass Lowell
1616  Filip Malesevic           =  +0.03       78  |   +0.52 1089 |   -0.48 2247 |  +12.88  559 |  Arizona St.
1617  Babacar Sane              =  +0.03       91  |   -0.05 1708 |   +0.08 1558 |  +10.58  727 |  St. John's (NY)
1618  Bryce Ford                =  +0.03      110  |   +0.94  712 |   -0.91 2661 |   +9.74  784 |  Arizona St.
1619  Davian Williams           =  +0.03      135  |   -0.00 1657 |   +0.03 1617 |  -15.08 2789 |  Prairie View
1620  Christopher Parker        =  +0.03      108  |   -1.29 2905 |   +1.32  324 |   -6.23 2151 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Dwayne Wimbley, Jr.       =  +0.03      217  |   -0.93 2674 |   +0.96  563 |   +2.88 1312 |  Massachusetts
1622  Jayson Peterson           =  +0.03      134  |   -0.42 2151 |   +0.44 1079 |   +0.29 1578 |  UTSA
1623  Jaion Pitt                =  +0.03      239  |   +0.01 1641 |   +0.01 1637 |   +2.91 1308 |  Pacific
1624  Jaiden Martin             =  +0.02      133  |   +0.23 1401 |   -0.21 1908 |   +1.57 1441 |  Eastern Mich.
1625  Samuel Nosakhare          =  +0.02      164  |   +0.04 1615 |   -0.01 1670 |  -11.15 2561 |  Gardner-Webb
1626  Daniel Ogunyemi           =  +0.02      222  |   +0.34 1279 |   -0.32 2035 |   -3.50 1928 |  Yale
1627  Mister Dean               =  +0.02       78  |   -0.17 1858 |   +0.19 1399 |   -1.58 1750 |  UCF
1628  Mier Panoam               =  +0.02      254  |   +0.59 1011 |   -0.57 2338 |   +0.05 1597 |  UT Arlington
1629  Larry Johnson             =  +0.02      119  |   +0.07 1576 |   -0.06 1732 |   -3.32 1912 |  McNeese
1630  AT Manyuon                =  +0.02      136  |   -0.71 2461 |   +0.73  766 |  -13.84 2733 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Eli Sancomb               =  +0.02      258  |   +0.72  890 |   -0.71 2472 |   +0.38 1567 |  Liberty
1632  Derrick Green             =  +0.02      135  |   -1.03 2751 |   +1.05  490 |   -7.14 2230 |  Coastal Carolina
1633  Tony Duckett              =  +0.01      160  |   +0.06 1588 |   -0.05 1721 |   -1.78 1774 |  UC Riverside
1634  Louis OKeefe              =  +0.01       99  |   -1.07 2774 |   +1.09  462 |   +0.12 1591 |  Princeton
1635  Jack Medalie              =  +0.01       93  |   -0.12 1790 |   +0.13 1495 |  -10.33 2499 |  Stonehill
1636  Kennedy Okpara            =  +0.01       70  |   +0.35 1264 |   -0.35 2085 |   -2.20 1818 |  Lipscomb
1637  Sami Pissis               =  +0.01      212  |   +0.34 1275 |   -0.34 2068 |   +0.84 1520 |  Alabama A&M
1638  Mateen Rafiq              =  +0.01      179  |   -0.14 1822 |   +0.15 1468 |   +1.76 1424 |  Cornell
1639  Assane Diop               =  +0.01      214  |   +0.70  913 |   -0.70 2459 |   +1.68 1433 |  Kansas City
1640  Ethan Elliott             =  +0.00       83  |   -0.16 1849 |   +0.17 1433 |   +1.47 1459 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Kendyl Sanders            =  +0.00       77  |   +0.55 1054 |   -0.55 2323 |   +6.01 1056 |  Mississippi St.
1642  Saxton Simley             =  +0.00       95  |   +0.03 1624 |   -0.03 1694 |   +2.14 1386 |  N.C. A&T
1643  Logan Woods               =  +0.00      304  |   +0.82  813 |   -0.81 2570 |   -4.59 2008 |  Niagara
1644  TJ Robinson               =  -0.00      171  |   -0.41 2146 |   +0.41 1117 |   -0.93 1696 |  Longwood
1645  Jaziah Harper             =  -0.00      106  |   +0.91  742 |   -0.91 2655 |   -4.66 2015 |  North Dakota St.
1646  Sayon Keita               =  -0.00      163  |   +0.89  756 |   -0.89 2633 |   +3.28 1272 |  North Carolina
1647  Josh Lowe                 =  -0.00      169  |   +0.04 1613 |   -0.04 1708 |   -5.02 2042 |  Eastern Ky.
1648  Liutauras Lelevicius      =  -0.00      227  |   +0.83  806 |   -0.83 2581 |   +1.24 1479 |  Clemson
1649  Semetri (TT) Carr         =  -0.00      158  |   +0.09 1556 |   -0.09 1773 |   +5.75 1070 |  California
1650  James Brown               =  -0.00      226  |   +0.35 1269 |   -0.35 2091 |   +0.07 1593 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Chace Holley              =  -0.00      139  |   -0.36 2102 |   +0.36 1192 |   +5.54 1082 |  San Diego
1652  Jon Mekonnen              =  -0.00      161  |   +1.26  481 |   -1.27 2920 |   +1.67 1434 |  South Dakota St.
1653  Michelangelo Oberti       =  -0.00      207  |   +0.89  752 |   -0.90 2642 |   +0.19 1584 |  Boston U.
1654  Terron Garrett            =  -0.01      164  |   +0.39 1217 |   -0.40 2148 |   +2.60 1340 |  Valparaiso
1655  Brock Felder              =  -0.01       87  |   +1.27  475 |   -1.28 2929 |   -9.02 2408 |  Weber St.
1656  Benjamin Thornbrue        =  -0.01      166  |   -0.45 2186 |   +0.44 1091 |   -4.12 1973 |  Bradley
1657  Josiah Shackelford        =  -0.01      213  |   +1.39  401 |   -1.40 2999 |   +0.98 1503 |  Bowling Green
1658  Beau Billingsley          =  -0.01       70  |   -0.70 2449 |   +0.69  815 |  -10.84 2541 |  A&M-Corpus Christi
1659  Cole Crissman             =  -0.01       88  |   -0.94 2686 |   +0.93  590 |   -1.85 1781 |  Ga. Southern
1660  Dimitri Clerc             =  -0.01       66  |   -0.01 1660 |   -0.01 1662 |   +3.03 1299 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Brycen Blaine             =  -0.01      256  |   -1.12 2808 |   +1.11  449 |   +1.87 1417 |  East Carolina
1662  Dontae Russo-Nance        =  -0.01       99  |   -0.21 1907 |   +0.19 1393 |   +3.32 1265 |  Pepperdine
1663  Jack Karasinski           =  -0.01      170  |   +0.26 1366 |   -0.28 1990 |   +0.88 1513 |  Northwestern
1664  Sebastian Akins           =  -0.02      170  |   -0.50 2243 |   +0.48 1034 |   -3.28 1910 |  Washington St.
1665  Segun Ezekiel Obe         =  -0.02       66  |   +0.17 1488 |   -0.19 1875 |  -15.68 2810 |  Rider
1666  Nick Petronio             =  -0.02      227  |   +0.22 1413 |   -0.24 1943 |   -1.26 1722 |  Delaware
1667  Aiden Disu                =  -0.02      206  |   -0.63 2374 |   +0.61  882 |   +0.00 1607 |  Iona
1668  Will Feagles              =  -0.02      105  |   +0.67  939 |   -0.69 2452 |   +2.87 1313 |  William & Mary
1669  Cam'Ron Fletcher          =  -0.02      185  |   -1.03 2750 |   +1.01  519 |  +11.94  632 |  High Point
1670  TJ Crumble                =  -0.02       87  |   -0.81 2557 |   +0.78  719 |   +2.80 1320 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Misha Bednostin           =  -0.02       98  |   -0.57 2304 |   +0.55  967 |   -4.91 2031 |  Lafayette
1672  Colin Smith               =  -0.02      123  |   -0.41 2141 |   +0.38 1159 |   +0.31 1575 |  Northwestern
1673  Kaleb Glenn               =  -0.02      119  |   -0.81 2563 |   +0.79  716 |   +9.45  807 |  Michigan St.
1674  James O'Donnell           =  -0.02       99  |   -0.16 1840 |   +0.13 1489 |   -2.00 1792 |  Portland
1675  Easton Reagan             =  -0.03      153  |   -1.00 2734 |   +0.97  553 |   -1.32 1729 |  UC Riverside
1676  Bowyn Beatty              =  -0.03       90  |   +0.45 1151 |   -0.48 2245 |   -3.16 1899 |  La Salle
1677  Danny Delgardo III        =  -0.03      169  |   -0.91 2644 |   +0.88  637 |   +2.36 1367 |  N.C. A&T
1678  Quintero Barnett          =  -0.03      260  |   -0.09 1753 |   +0.05 1587 |   -1.43 1737 |  Middle Tenn.
1679  Tyler Nelson              =  -0.04      217  |   +1.52  348 |   -1.55 3057 |   +4.94 1122 |  UNCW
1680  Leroy Kelly IV            =  -0.04      205  |   -0.71 2455 |   +0.67  832 |   -1.54 1745 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Larry Hughes II           =  -0.04      151  |   -0.37 2103 |   +0.33 1237 |   -7.35 2252 |  Sacramento St.
1682  Myles Mayfield            =  -0.04      260  |   +0.28 1349 |   -0.32 2050 |   -5.19 2054 |  UNC Asheville
1683  Musa Sagnia               =  -0.04       81  |   +0.24 1396 |   -0.28 1991 |   +9.09  839 |  Virginia Tech
1684  Max Green                 =  -0.04      199  |   -0.49 2227 |   +0.44 1083 |   +2.58 1344 |  Col. of Charleston
1685  Micah Smith               =  -0.04      153  |   -0.19 1882 |   +0.14 1472 |   -5.26 2062 |  West Ga.
1686  Jaden Alexander           =  -0.05      243  |   +0.61  992 |   -0.65 2420 |   +2.63 1338 |  CSU Bakersfield
1687  Tyler King                =  -0.05       74  |   -0.74 2484 |   +0.70  798 |   -1.59 1751 |  SIUE
1688  BJ Ward                   =  -0.05      216  |   +0.02 1632 |   -0.06 1742 |   -1.97 1790 |  ETSU
1689  Tiger Cuff                =  -0.05       82  |   -0.61 2344 |   +0.56  946 |   +1.88 1412 |  Hawaii
1690  Brenden Moss              =  -0.05       82  |   +0.21 1435 |   -0.25 1960 |   -4.21 1982 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Carlos Varela             =  -0.05      192  |   -0.42 2159 |   +0.37 1178 |   -8.32 2341 |  UMBC
1692  Willan Marie-Anais        =  -0.05      146  |   +0.28 1353 |   -0.33 2061 |   -2.23 1821 |  Abilene Christian
1693  BJ Omot                   =  -0.05      175  |   -0.44 2181 |   +0.39 1150 |   -3.45 1925 |  CSUN
1694  Yakhya Diop               =  -0.05      182  |   -0.64 2388 |   +0.59  909 |   -4.62 2010 |  Mount St. Mary's
1695  Jackson Cooper            =  -0.05      201  |   -0.22 1929 |   +0.17 1431 |   -0.59 1667 |  Indiana St.
1696  Braelon Green             =  -0.06      190  |   -0.38 2121 |   +0.33 1233 |   +1.89 1410 |  Eastern Mich.
1697  Devin Brown               =  -0.06       90  |   -0.66 2411 |   +0.60  896 |   -0.43 1652 |  Alabama A&M
1698  Jonas Nichols             =  -0.06       69  |   +0.73  880 |   -0.79 2551 |   +5.00 1117 |  Houston Christian
1699  Ricky Liburd              =  -0.06      162  |   +0.04 1607 |   -0.10 1780 |   +4.59 1146 |  Michigan
1700  Jack Payne                =  -0.06      238  |   -0.18 1873 |   +0.12 1506 |   -5.99 2133 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Deywilk Tavarez           =  -0.06       93  |   +0.77  847 |   -0.83 2588 |   -5.56 2100 |  Hofstra
1702  Jack Graham               =  -0.06      241  |   -0.61 2342 |   +0.55  970 |   -2.49 1843 |  Marist
1703  Damarion Winston          =  -0.06       77  |   -1.56 3045 |   +1.50  247 |  -11.67 2606 |  A&M-Corpus Christi
1704  JT Pettigrew              =  -0.06      197  |   +0.45 1162 |   -0.51 2270 |   +1.88 1416 |  Valparaiso
1705  Rylan Parsley             =  -0.06       80  |   -0.27 1979 |   +0.20 1382 |   -4.12 1974 |  Fresno St.
1706  Kenneth Francis Jr.       =  -0.07       80  |   +0.58 1024 |   -0.64 2413 |   -2.71 1861 |  Brown
1707  Jaquan Womack             =  -0.07      263  |   +0.39 1219 |   -0.46 2218 |   +3.40 1256 |  Towson
1708  Jahvin Carter             =  -0.07      251  |   +0.19 1460 |   -0.26 1966 |   -1.23 1720 |  Middle Tenn.
1709  Rahmir Barno              =  -0.07      170  |   +0.78  841 |   -0.85 2599 |   -2.00 1793 |  UC San Diego
1710  Jalen Langsy              =  -0.07      267  |   +0.47 1133 |   -0.54 2315 |   +0.04 1599 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Jackson Holcombe          =  -0.07      192  |   -0.85 2604 |   +0.78  722 |   +1.03 1499 |  Utah
1712  Kellen Robinson           =  -0.07       88  |   -0.55 2285 |   +0.48 1046 |   -5.68 2114 |  Lindenwood
1713  Baye Fall                 =  -0.07       89  |   -0.52 2253 |   +0.44 1085 |   -2.63 1853 |  Fresno St.
1714  Latief Lorenzano-White    =  -0.08      214  |   -0.29 2007 |   +0.21 1371 |   -2.39 1832 |  Drexel
1715  Eoin Dillon               =  -0.08      141  |   -0.46 2198 |   +0.38 1160 |   -2.56 1846 |  Belmont
1716  Sash Gavalyugov           =  -0.08      227  |   +0.51 1094 |   -0.59 2364 |   +4.30 1173 |  Santa Clara
1717  Cameron Holmes            =  -0.08      153  |   +0.15 1501 |   -0.23 1936 |   +9.17  831 |  Arizona
1718  Daemon Ely                =  -0.08       80  |   -0.30 2018 |   +0.22 1353 |   -0.89 1693 |  North Dakota
1719  Jasiah Jervis             =  -0.08      202  |   -0.67 2419 |   +0.59  906 |   +9.11  838 |  Michigan St.
1720  Takai Simpkins            =  -0.09      222  |   +0.83  798 |   -0.92 2667 |   -8.06 2315 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  AJ Casey                  =  -0.09      106  |   -0.09 1758 |   +0.00 1650 |   +0.86 1517 |  Evansville
1722  Christian Nitu            =  -0.09       71  |   +0.06 1586 |   -0.15 1833 |   -2.21 1819 |  McNeese
1723  EJ Walker                 =  -0.09      132  |   -0.11 1784 |   +0.02 1621 |   -2.42 1835 |  Western Ky.
1724  Francis Chukwudebelu      =  -0.09       83  |   -0.54 2281 |   +0.45 1071 |   +2.42 1360 |  Santa Clara
1725  Chris Uwayo Jr            =  -0.10       92  |   -0.38 2117 |   +0.29 1283 |   -1.72 1764 |  UTRGV
1726  Jake DiMichele            =  -0.10      112  |   +0.28 1354 |   -0.38 2130 |   +2.11 1390 |  Duquesne
1727  Mooda Gittens             =  -0.10       89  |   +0.43 1179 |   -0.52 2287 |   -4.53 2002 |  Sacred Heart
1728  Kam Burton                =  -0.10      199  |   +1.42  384 |   -1.52 3053 |   -1.90 1785 |  La Salle
1729  Josh Jones                =  -0.10      141  |   -0.47 2212 |   +0.37 1182 |   +0.30 1577 |  North Dakota
1730  Darius Washington III     =  -0.10      199  |   -0.63 2366 |   +0.52  989 |   -7.83 2303 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Nolan Winter              =  -0.10      195  |   +0.18 1472 |   -0.29 1997 |   +7.08  979 |  Wisconsin
1732  Hamoudy Mashhour          =  -0.10      138  |   +0.17 1490 |   -0.27 1980 |  -15.44 2802 |  Oakland
1733  Jaeden Roberts            =  -0.10      158  |   +0.50 1102 |   -0.61 2376 |   -7.68 2292 |  Western Caro.
1734  Jacob Beccles             =  -0.11      162  |   -0.10 1766 |   -0.01 1660 |   +2.57 1345 |  Cornell
1735  Ryan Kalambay             =  -0.11       95  |   -0.80 2549 |   +0.69  808 |   +2.94 1305 |  St. Bonaventure
1736  Madison Durr              =  -0.11      194  |   -0.06 1729 |   -0.04 1716 |  -12.80 2664 |  Monmouth
1737  Jackson Crawford          =  -0.11      254  |   +0.54 1058 |   -0.65 2423 |   -0.94 1697 |  Charleston So.
1738  Jaden Tengan              =  -0.11      217  |   +1.24  497 |   -1.35 2970 |   -5.98 2132 |  Long Beach St.
1739  Duce Paschal              =  -0.11      118  |   -0.64 2392 |   +0.53  983 |   -0.39 1644 |  Indiana St.
1740  Jayden Harrington         =  -0.11       77  |   -0.78 2527 |   +0.67  833 |   -4.16 1977 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Colton Watson             =  -0.11       74  |   -0.23 1940 |   +0.12 1512 |   -4.82 2026 |  Lehigh
1742  Jordan Ellerbee           =  -0.11      153  |   -0.80 2546 |   +0.68  821 |   +6.70 1000 |  Butler
1743  MJ Williams               =  -0.11      244  |   +0.99  661 |   -1.10 2825 |   -1.82 1778 |  Longwood
1744  Elijah Gertrude           =  -0.12      181  |   -0.03 1683 |   -0.09 1766 |  +10.49  735 |  Virginia
1745  Kelvin Amoako             =  -0.12      176  |   -0.12 1796 |   +0.01 1648 |   -4.16 1976 |  Youngstown St.
1746  Mynor Strong              =  -0.12      281  |   -0.22 1930 |   +0.11 1520 |   -2.07 1805 |  Toledo
1747  Justin McBride            =  -0.12       88  |   +0.17 1493 |   -0.29 1998 |   +1.56 1444 |  Kentucky
1748  Krystian Lewis            =  -0.12      312  |   +0.21 1430 |   -0.33 2060 |   +0.06 1595 |  Tulane
1749  Amir Danforth             =  -0.12       71  |   +1.12  570 |   -1.24 2901 |   -6.44 2168 |  North Dakota St.
1750  Michael Parrotta          =  -0.12      113  |   -0.41 2145 |   +0.29 1279 |   -3.16 1900 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Jose Roberto Tanchyn      =  -0.12      151  |   -0.22 1923 |   +0.10 1531 |   +4.77 1134 |  San Diego
1752  Jaylen Thompson           =  -0.13      156  |   -0.84 2585 |   +0.71  785 |   +1.54 1449 |  Pacific
1753  Sawyer Dotson             =  -0.13      120  |   -0.52 2256 |   +0.39 1155 |  -11.05 2549 |  Lipscomb
1754  Ryan Mela                 =  -0.14      175  |   -0.28 1993 |   +0.14 1477 |   -1.19 1716 |  Providence
1755  Will Occomy               =  -0.14       66  |   -1.29 2906 |   +1.15  422 |   -8.31 2340 |  Robert Morris
1756  Babacar Faye              =  -0.14       70  |   -0.62 2352 |   +0.48 1042 |   +1.05 1495 |  Utah
1757  Almar Atlason             =  -0.14      170  |   +0.07 1573 |   -0.21 1913 |   +5.85 1062 |  Miami (OH)
1758  Dallis Dillard            =  -0.14      142  |   +0.26 1375 |   -0.39 2143 |   -3.35 1914 |  Temple
1759  Vuk Boskovic              =  -0.14      168  |   -0.68 2435 |   +0.54  973 |  -11.41 2583 |  Bethune-Cookman
1760  Uriah Tenette             =  -0.14      204  |   +0.13 1522 |   -0.27 1973 |   +5.93 1058 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Michael Walz              =  -0.14      185  |   -0.42 2149 |   +0.27 1304 |   +4.18 1180 |  Charlotte
1762  Marshal Destremau         =  -0.14       80  |   -1.03 2753 |   +0.89  624 |   -8.77 2384 |  West Ga.
1763  Zsombor Maronka           =  -0.15      119  |   +0.86  773 |   -1.01 2757 |  +11.06  689 |  St. John's (NY)
1764  David Torresani           =  -0.15       80  |   -1.80 3122 |   +1.66  199 |   +7.12  976 |  San Diego St.
1765  Tyran Mason               =  -0.15      198  |   -0.70 2448 |   +0.55  960 |   -1.20 1717 |  ETSU
1766  Treyson Anderson          =  -0.15      143  |   +0.49 1112 |   -0.64 2407 |   +6.30 1031 |  Butler
1767  Malik Abdullahi           =  -0.15      176  |   -0.46 2199 |   +0.31 1253 |   -0.34 1641 |  Princeton
1768  Jaden Jackson             =  -0.15      280  |   +0.38 1238 |   -0.53 2295 |   +1.85 1419 |  Georgia St.
1769  Kai Rogers                =  -0.15      119  |   -0.26 1976 |   +0.11 1517 |   +2.61 1339 |  Oklahoma
1770  KK Robinson               =  -0.15       96  |   -0.20 1897 |   +0.05 1591 |   -5.87 2125 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Makuei Riek               =  -0.15      180  |   -0.91 2642 |   +0.75  747 |   -0.64 1672 |  Evansville
1772  Holden Pierre-Louis       =  -0.15       75  |   -0.82 2567 |   +0.66  835 |   -7.50 2271 |  Quinnipiac
1773  Mari Jordan               =  -0.15      158  |   +0.41 1202 |   -0.56 2331 |  -10.39 2504 |  Bethune-Cookman
1774  Yvens Paul                =  -0.16      121  |   -0.93 2670 |   +0.77  729 |   -5.28 2064 |  Eastern Ky.
1775  Luke Rasmussen            =  -0.16      193  |   -0.75 2493 |   +0.59  908 |   +0.82 1521 |  Marshall
1776  Shawn Simmons II          =  -0.16       83  |   +0.18 1475 |   -0.34 2074 |   +4.92 1126 |  Houston Christian
1777  RJ Nance                  =  -0.16      176  |   -1.06 2767 |   +0.90  617 |   -4.08 1972 |  Portland
1778  Quentin Heady             =  -0.16      132  |   +1.11  578 |   -1.27 2923 |   -9.92 2473 |  Bethune-Cookman
1779  Mike Broxton jr           =  -0.16       99  |   +0.40 1211 |   -0.56 2330 |   -1.76 1772 |  UTSA
1780  Jordan Clark              =  -0.16      176  |   -0.72 2468 |   +0.56  947 |   -8.43 2349 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Juan Cranford, Jr.        =  -0.17      134  |   +0.19 1461 |   -0.35 2098 |   -1.99 1791 |  Bowling Green
1782  Jaden Ghoreishi           =  -0.17       66  |   -1.17 2838 |   +1.00  527 |   +3.94 1205 |  Colorado St.
1783  Jamal Sumlin              =  -0.17      158  |   +0.50 1109 |   -0.66 2426 |   -4.42 1994 |  Kent St.
1784  Owen Bronston, Jr.        =  -0.17      110  |   -0.00 1656 |   -0.17 1853 |   -6.59 2181 |  Cleveland St.
1785  Anthony Ruffolo           =  -0.17      301  |   +0.24 1388 |   -0.42 2165 |   -0.48 1656 |  Charleston So.
1786  Yohann Sissoko            =  -0.17       74  |   -0.65 2403 |   +0.48 1041 |   -5.40 2081 |  Long Beach St.
1787  Jaylen Fenner             =  -0.17      250  |   -0.34 2062 |   +0.16 1439 |   +0.18 1586 |  Louisiana Tech
1788  Kedrick Curtis            =  -0.18      207  |   +1.80  228 |   -1.98 3177 |   -2.00 1794 |  Sacred Heart
1789  KC Ibekwe                 =  -0.18      148  |   -0.92 2652 |   +0.74  759 |   -4.04 1968 |  Portland St.
1790  Tim Franks                =  -0.18      219  |   -0.27 1978 |   +0.09 1544 |   +0.51 1550 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Julius Halaifonua         =  -0.18      197  |   +0.35 1271 |   -0.53 2296 |  +10.07  762 |  Oklahoma St.
1792  Grant Best                =  -0.18      258  |   -0.33 2049 |   +0.15 1463 |   -2.93 1871 |  Air Force
1793  Joseph Hunter             =  -0.18      103  |   +0.18 1466 |   -0.37 2112 |  -18.61 2938 |  Southern U.
1794  Freddie Dilione V         =  -0.18      178  |   -1.99 3168 |   +1.81  151 |   +6.30 1030 |  Georgia
1795  D'Aundre Samuels          =  -0.18      135  |   -0.20 1894 |   +0.01 1640 |   +4.65 1141 |  Houston Christian
1796  Roddie Anderson III       =  -0.19      220  |   -0.15 1832 |   -0.04 1711 |   +5.79 1065 |  Seton Hall
1797  Justin Bolis              =  -0.19      193  |   +0.86  779 |   -1.05 2788 |   -8.14 2325 |  Omaha
1798  Dace Pleasant             =  -0.19      101  |   -1.42 2980 |   +1.24  365 |   -8.57 2366 |  Omaha
1799  Tey Barbour               =  -0.19      264  |   +0.27 1360 |   -0.46 2223 |   -7.78 2300 |  Harvard
1800  Alton Hamilton IV         =  -0.19      232  |   -0.64 2378 |   +0.44 1084 |  -12.81 2666 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Julian Bowie              =  -0.19      138  |   +1.10  579 |   -1.30 2942 |   +5.09 1110 |  Boise St.
1802  Bryson Wilson             =  -0.20      112  |   -0.84 2591 |   +0.64  851 |   -8.67 2378 |  Saint Peter's
1803  Aleks Szymczyk            =  -0.20       76  |   -0.33 2050 |   +0.13 1493 |   -1.04 1707 |  UC Davis
1804  Tyler Mrus                =  -0.20      205  |   +0.35 1270 |   -0.55 2319 |   -3.10 1892 |  The Citadel
1805  Truman Claytor IV         =  -0.20      342  |   -0.75 2490 |   +0.55  963 |   -2.04 1799 |  Ga. Southern
1806  Jalen Harper              =  -0.20       87  |   +0.26 1371 |   -0.46 2224 |   +9.67  789 |  Rhode Island
1807  Curtis Stinson Jr.        =  -0.20      208  |   -0.91 2649 |   +0.71  782 |   -8.29 2335 |  Cleveland St.
1808  Youssouf Traore           =  -0.20      137  |   +0.85  786 |   -1.05 2792 |   +5.29 1100 |  UTEP
1809  Jacob Meyer               =  -0.20      275  |   -0.13 1801 |   -0.08 1760 |   +1.76 1425 |  Georgia St.
1810  Ashton Reynolds           =  -0.21      125  |   -0.39 2127 |   +0.19 1405 |   -9.23 2424 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Alexander Daushvili       =  -0.21      191  |   -0.71 2456 |   +0.50 1014 |   -0.69 1676 |  VMI
1812  Amari Owens               =  -0.21       68  |   -0.05 1711 |   -0.16 1842 |   -8.33 2343 |  Eastern Ky.
1813  Trey Harris III           =  -0.21      125  |   +0.54 1061 |   -0.75 2518 |   -0.70 1677 |  Tarleton St.
1814  Axton Perry               =  -0.21      116  |   +0.88  760 |   -1.09 2816 |   -8.12 2323 |  Southeast Mo. St.
1815  Cian Medley               =  -0.21      274  |   -0.82 2564 |   +0.61  893 |   +1.46 1460 |  East Carolina
1816  Alex Charlotin            =  -0.21       86  |   -0.58 2315 |   +0.37 1186 |   -3.25 1908 |  Marshall
1817  Marin Petkov              =  -0.22       83  |   -0.65 2404 |   +0.44 1089 |   -0.97 1701 |  Ohio
1818  RJ.YOUNG                  =  -0.22       70  |   -0.42 2162 |   +0.21 1376 |   -9.19 2420 |  Central Ark.
1819  Hudson Ward               =  -0.22      164  |   +0.67  933 |   -0.89 2635 |   -5.60 2105 |  Idaho
1820  Demetrius Lilley          =  -0.22      239  |   +0.20 1436 |   -0.42 2173 |   -0.79 1684 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Katrelle Harmon           =  -0.22      182  |   -0.21 1903 |   -0.01 1674 |   +3.18 1283 |  Creighton
1822  Jonathan Moss             =  -0.22      105  |   -0.81 2558 |   +0.59  912 |   -0.73 1679 |  App State
1823  Tyler Rolison             =  -0.22      249  |   +0.49 1115 |   -0.71 2477 |  -12.82 2668 |  Southeastern La.
1824  Zamoku Weluche-Ume        =  -0.22       88  |   -0.35 2076 |   +0.13 1500 |   +0.42 1560 |  Old Dominion
1825  Amari McCottry            =  -0.22      252  |   -1.40 2969 |   +1.17  408 |   +3.02 1300 |  Saint Louis
1826  Lucas Toukam              =  -0.22      213  |   -0.31 2032 |   +0.09 1538 |  -10.55 2522 |  Northern Ariz.
1827  Malik Olafioye            =  -0.22      122  |   -0.17 1855 |   -0.06 1735 |  -10.21 2493 |  Chicago St.
1828  Kajus Kublickas           =  -0.22      208  |   -0.48 2217 |   +0.25 1320 |   -2.07 1804 |  South Dakota
1829  LJ Wells                  =  -0.22       78  |   +0.22 1410 |   -0.45 2205 |   +3.90 1210 |  Louisville
1830  Nick Jefferson            =  -0.23      219  |   +0.09 1552 |   -0.32 2040 |   -6.87 2208 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Drew Harris               =  -0.23      199  |   -0.06 1717 |   -0.17 1854 |   -1.13 1711 |  Howard
1832  Osmar Garcia-Araujo       =  -0.23      114  |   -0.28 2002 |   +0.06 1580 |   -3.40 1920 |  Liberty
1833  Ian Imegwu                =  -0.23       91  |   -0.10 1768 |   -0.13 1808 |   +0.02 1602 |  Cornell
1834  Isaiah Wilks              =  -0.23      125  |   -1.16 2834 |   +0.93  587 |   -9.47 2444 |  Louisiana
1835  Shareef Jackson           =  -0.23      226  |   -0.33 2048 |   +0.10 1528 |   -2.90 1869 |  Lafayette
1836  Ruey Ruey                 =  -0.23      214  |   -0.28 2001 |   +0.05 1585 |   -4.45 1998 |  Niagara
1837  Michael Montano           =  -0.23       76  |   -0.39 2128 |   +0.16 1445 |   -7.93 2310 |  Southern Miss.
1838  Dezdrick Lindsay          =  -0.23      155  |   +0.13 1520 |   -0.36 2105 |   -5.56 2101 |  Kansas St.
1839  Tyler Lundblade           =  -0.24      179  |   -1.26 2884 |   +1.02  512 |   +8.13  905 |  Tennessee
1840  Emanuel Richards          =  -0.24      153  |   -0.41 2142 |   +0.17 1432 |   +1.31 1475 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Keegan Harvey             =  -0.24      260  |   -1.39 2967 |   +1.15  425 |   -3.37 1918 |  Bryant
1842  Isaiah Buckley            =  -0.24       74  |   -0.82 2572 |   +0.58  914 |   -9.81 2465 |  N.C. Central
1843  Logan Duncomb             =  -0.24      232  |   +1.43  381 |   -1.67 3103 |   +9.12  837 |  Notre Dame
1844  Quinton Perkins II        =  -0.24      234  |   +0.79  832 |   -1.04 2784 |   -8.18 2328 |  Mercer
1845  Makhi Leach               =  -0.24      227  |   +1.26  489 |   -1.50 3049 |   +0.56 1539 |  Bowling Green
1846  Abijah Franklin           =  -0.24      191  |   +0.08 1567 |   -0.32 2051 |   +3.74 1224 |  Furman
1847  Robert Jennings           =  -0.25      100  |   -0.68 2421 |   +0.43 1101 |   +2.73 1325 |  Maryland
1848  Kordrick Turner           =  -0.25      127  |   -0.54 2272 |   +0.29 1277 |   -7.23 2235 |  Northwestern St.
1849  Kareem Watson             =  -0.25      152  |   -0.45 2189 |   +0.20 1381 |  -19.02 2954 |  Wagner
1850  Noah Williams             =  -0.25      158  |   -1.35 2944 |   +1.10  453 |   -4.57 2006 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Will Mortimore            =  -0.25      109  |   +0.17 1483 |   -0.43 2181 |   -0.59 1666 |  Col. of Charleston
1852  KaiMani Murdock           =  -0.25      125  |   -1.15 2825 |   +0.90  614 |   -4.70 2017 |  Lafayette
1853  Kheni Briggs              =  -0.25       76  |   -0.36 2088 |   +0.10 1525 |   -4.75 2023 |  New Haven
1854  Clen David Jacob Moore    =  -0.25      126  |   +0.49 1114 |   -0.74 2510 |   -3.92 1961 |  Merrimack
1855  Julian Adigun             =  -0.26       92  |   -0.18 1867 |   -0.08 1761 |  -10.52 2518 |  Harvard
1856  Cale Barclay              =  -0.26      150  |   +0.35 1262 |   -0.61 2383 |  -12.38 2636 |  Southern Utah
1857  Oliver Spence             =  -0.26       88  |   +0.02 1630 |   -0.28 1987 |   -5.37 2073 |  Morgan St.
1858  Kosy Akametu              =  -0.26      111  |   -0.61 2347 |   +0.35 1200 |   -6.14 2147 |  Iona
1859  Miikka Muurinen           =  -0.26      146  |   +0.01 1644 |   -0.27 1972 |   +7.09  978 |  Arkansas
1860  Felipe Patino             =  -0.26      131  |   -0.61 2343 |   +0.35 1208 |  -13.78 2727 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Samson Reilly             =  -0.26      175  |   +1.69  269 |   -1.95 3172 |   -3.68 1942 |  Sacred Heart
1862  Connor Teasley            =  -0.26       80  |   +0.17 1485 |   -0.43 2190 |  -15.84 2819 |  Bethune-Cookman
1863  DeShawn Gory              =  -0.26      250  |   +0.02 1631 |   -0.28 1993 |  +12.63  578 |  Oregon St.
1864  Ty Robinson               =  -0.26      179  |   -0.36 2090 |   +0.10 1534 |   -9.19 2421 |  Central Ark.
1865  Jinup Dobuol              =  -0.26       79  |   -1.24 2875 |   +0.98  547 |  -14.83 2781 |  Monmouth
1866  Jovan Jester Jr.          =  -0.27      176  |   +0.21 1425 |   -0.48 2235 |   -2.57 1849 |  UC Irvine
1867  Jack Daugherty            =  -0.27       83  |   -0.27 1989 |   +0.01 1647 |   -2.06 1803 |  NIU
1868  Isaiah Abraham            =  -0.27      210  |   +0.34 1276 |   -0.61 2381 |   -2.55 1845 |  Kansas St.
1869  Youssouf Singare          =  -0.27      144  |   -1.19 2856 |   +0.92  597 |  -21.19 3030 |  Wagner
1870  Marvin Christie III       =  -0.27       74  |   -1.07 2771 |   +0.79  712 |   -4.99 2037 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Jasraj Gill               =  -0.27      252  |   +0.10 1544 |   -0.38 2131 |   -2.90 1870 |  Lafayette
1872  Jerry Ashley Jr.          =  -0.28      217  |   -0.21 1905 |   -0.07 1747 |   -6.78 2199 |  Navy
1873  Fallou Diagne             =  -0.28       77  |   +0.37 1248 |   -0.65 2416 |   -5.16 2051 |  Southern Miss.
1874  Jaylen Colon              =  -0.28      262  |   -0.04 1697 |   -0.24 1940 |   -1.30 1726 |  App State
1875  Rollie Castineyra         =  -0.28       68  |   -1.08 2781 |   +0.80  708 |   -0.30 1635 |  Massachusetts
1876  Carson Johnson            =  -0.28      243  |   -0.77 2516 |   +0.49 1033 |   -7.56 2280 |  Denver
1877  Filip Borovicanin         =  -0.28      234  |   -0.85 2595 |   +0.56  941 |   +7.19  972 |  Xavier
1878  Alex Constanza            =  -0.29      135  |   +0.64  961 |   -0.92 2674 |   -1.25 1721 |  Pepperdine
1879  Deng Deng                 =  -0.29       75  |   -0.14 1811 |   -0.15 1837 |   -3.83 1953 |  Utah Valley
1880  Dennis Johnson III        =  -0.29      229  |   +0.62  984 |   -0.91 2658 |   -4.91 2030 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Andrew Urosevic           =  -0.29       87  |   -0.32 2042 |   +0.03 1613 |   -5.19 2055 |  Lehigh
1882  RJ Greer                  =  -0.29      140  |   +0.60  995 |   -0.89 2641 |   -3.74 1948 |  UNC Greensboro
1883  Pape N'Diaye              =  -0.29      105  |   -1.09 2785 |   +0.79  715 |   -5.75 2117 |  Kansas St.
1884  Myles Walker              =  -0.29       96  |   -0.26 1975 |   -0.03 1698 |   +0.02 1601 |  Nevada
1885  Tarik Fadel Mula          =  -0.29       67  |   -0.73 2474 |   +0.44 1088 |   -3.56 1930 |  IU Indy
1886  Momo Nkugwa               =  -0.29      193  |   +0.86  776 |   -1.16 2859 |   -4.05 1969 |  Vermont
1887  Caleb Hollenbeck          =  -0.29      170  |   +0.71  900 |   -1.01 2751 |   +2.20 1381 |  Tennessee Tech
1888  Cole Certa                =  -0.30      278  |   +0.14 1513 |   -0.44 2194 |   +0.05 1598 |  Clemson
1889  Josh Hayes                =  -0.30      122  |   -0.63 2362 |   +0.33 1235 |   -0.98 1702 |  Tarleton St.
1890  Trevor Polite             =  -0.30      146  |   +1.52  342 |   -1.83 3144 |   -2.21 1820 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Ty Davis                  =  -0.30      179  |   +1.38  407 |   -1.68 3107 |   -1.50 1741 |  Samford
1892  Filip Brankovic           =  -0.31      101  |   -0.86 2607 |   +0.55  954 |   +6.74  996 |  High Point
1893  Bryce Cofield             =  -0.31      220  |   -0.45 2193 |   +0.15 1464 |   +2.05 1399 |  CSU Bakersfield
1894  Martin Giant              =  -0.31       86  |   +0.52 1088 |   -0.82 2575 |   -6.83 2205 |  UNC Greensboro
1895  Tomas Valentiny           =  -0.31       71  |   -0.21 1908 |   -0.10 1778 |   +2.83 1317 |  Stony Brook
1896  LoLo Rudolph              =  -0.31       93  |   -0.07 1732 |   -0.24 1939 |   -7.81 2301 |  Montana
1897  Christian Williams        =  -0.31      182  |   +0.64  959 |   -0.95 2699 |   -0.13 1622 |  Cal St. Fullerton
1898  CJ Happy                  =  -0.31      104  |   -0.66 2414 |   +0.36 1198 |   -0.80 1687 |  Princeton
1899  Avery Thomas II           =  -0.31      171  |   -0.35 2073 |   +0.04 1606 |   +1.88 1411 |  Kennesaw St.
1900  Anquan Boldin Jr.         =  -0.31      158  |   -0.14 1818 |   -0.17 1860 |  -12.15 2622 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Kaan Onat                 =  -0.31      151  |   -0.38 2118 |   +0.07 1564 |   +0.37 1569 |  UT Martin
1902  Michael Eley              =  -0.31      158  |   -1.12 2803 |   +0.80  707 |  -18.91 2950 |  Prairie View
1903  Davis Kern                =  -0.31      172  |   +0.37 1247 |   -0.68 2450 |   +0.17 1587 |  South Dakota St.
1904  Isaac Munkadi             =  -0.31       65  |   -0.06 1713 |   -0.26 1968 |   +3.73 1225 |  Fairfield
1905  Malek Gomma               =  -0.32      125  |   -0.44 2173 |   +0.12 1510 |   +0.64 1532 |  Utah
1906  Jordan Pickett            =  -0.32      204  |   -0.48 2223 |   +0.17 1436 |   -8.99 2404 |  SIUE
1907  Stefan Marjanovic         =  -0.32       72  |   -0.35 2082 |   +0.04 1604 |  -13.40 2699 |  Monmouth
1908  Jaelyn Lee                =  -0.32      108  |   -0.24 1942 |   -0.08 1762 |  -20.40 3002 |  Prairie View
1909  Mason Blazer              =  -0.32      146  |   +0.17 1487 |   -0.49 2253 |   -0.06 1613 |  FIU
1910  Rashaad Williams          =  -0.32      171  |   -0.33 2043 |   +0.01 1649 |   -0.71 1678 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Preston Vandermyde        =  -0.32      127  |   +0.06 1589 |   -0.38 2135 |  -13.98 2740 |  Utah Tech
1912  Zyree Collins             =  -0.33      213  |   -0.75 2487 |   +0.42 1111 |   -7.68 2293 |  Austin Peay
1913  Roger Fabrega Urpina      =  -0.33      224  |   +0.60  997 |   -0.93 2677 |   -2.67 1856 |  Fresno St.
1914  Ryan Sabol                =  -0.33       72  |   -0.10 1763 |   -0.23 1934 |   +4.93 1123 |  Providence
1915  Nate Malosa               =  -0.33      164  |   -1.53 3031 |   +1.21  386 |  -14.14 2747 |  Milwaukee
1916  Miguel Allen              =  -0.33       72  |   -0.25 1954 |   -0.09 1765 |   -0.85 1692 |  Charlotte
1917  Luca Ace-Nasteski         =  -0.33      142  |   -1.04 2756 |   +0.71  786 |   -8.84 2395 |  Harvard
1918  Stephen Williams          =  -0.33      218  |   +0.87  770 |   -1.20 2886 |   -0.34 1640 |  South Alabama
1919  Malik Messina-Moore       =  -0.33      211  |   +0.95  695 |   -1.29 2936 |   -1.20 1718 |  Illinois St.
1920  Jaren Curtis              =  -0.34       83  |   +0.20 1451 |   -0.53 2301 |  -19.70 2973 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Aaron Clark               =  -0.34      202  |   +0.14 1515 |   -0.48 2236 |   -4.74 2022 |  Little Rock
1922  David Bolden              =  -0.34      355  |   -0.56 2293 |   +0.22 1358 |   -9.26 2425 |  NJIT
1923  Brandon McCreesh          =  -0.34      216  |   -0.76 2509 |   +0.42 1107 |  -12.79 2663 |  UIW
1924  Tayeshaun Smith           =  -0.34      102  |   -0.14 1827 |   -0.20 1894 |   -9.12 2416 |  Western Caro.
1925  KJ Torbert                =  -0.34       86  |   +1.09  583 |   -1.43 3010 |   -3.62 1935 |  Bowling Green
1926  TJ Johnson                =  -0.34      265  |   +0.01 1642 |   -0.35 2095 |   -0.63 1671 |  VMI
1927  Levi Valdo                =  -0.34      148  |   +0.17 1484 |   -0.52 2279 |   -8.45 2352 |  UNI
1928  Charles Johnston          =  -0.34      208  |   +1.05  611 |   -1.40 2998 |   +2.78 1321 |  Furman
1929  Peter Kramer              =  -0.34      115  |   +0.43 1175 |   -0.78 2542 |   -2.14 1812 |  Lehigh
1930  Eternity Eguagie          =  -0.35      198  |   +0.49 1117 |   -0.83 2586 |   -0.12 1620 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Felipe Minzer             =  -0.35      181  |   -0.83 2579 |   +0.48 1038 |   -8.39 2347 |  Austin Peay
1932  Cameron Grant             =  -0.35      220  |   +0.51 1097 |   -0.85 2604 |   -5.52 2096 |  UNC Greensboro
1933  Alex Cotton               =  -0.35      207  |   -0.57 2311 |   +0.23 1346 |   -2.15 1813 |  Howard
1934  Jeremy Lorenz             =  -0.35      258  |   +0.32 1306 |   -0.67 2430 |   +0.60 1535 |  St. Thomas (MN)
1935  Anthony Parker            =  -0.35      205  |   -0.64 2382 |   +0.29 1276 |   -5.62 2108 |  Delaware St.
1936  Saliou Niang              =  -0.35      232  |   +0.08 1571 |   -0.42 2178 |  +11.66  656 |  LSU
1937  Cole McCormick            =  -0.35      159  |   -0.19 1881 |   -0.16 1848 |   -9.69 2455 |  Central Ark.
1938  Rashaad Davis             =  -0.35      205  |   +0.59 1002 |   -0.94 2696 |  -12.36 2633 |  Southern Utah
1939  Amire Robinson            =  -0.35       76  |   +0.06 1593 |   -0.41 2160 |   -5.66 2113 |  Oral Roberts
1940  Malik Ferguson            =  -0.35      145  |   -0.56 2295 |   +0.20 1378 |  -20.98 3023 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Sir Mohammed              =  -0.35       89  |   -0.48 2222 |   +0.13 1496 |   -6.71 2194 |  Penn
1942  Elliot Tulip              =  -0.35      108  |   +0.09 1559 |   -0.44 2199 |   -3.08 1890 |  Southern Miss.
1943  Ethan Simmon              =  -0.35      115  |   -1.29 2903 |   +0.93  584 |   +2.09 1394 |  Stony Brook
1944  Kai Simpson               =  -0.35      190  |   -0.43 2170 |   +0.08 1554 |   -8.66 2375 |  Northwestern St.
1945  Tate McCubbin             =  -0.36      154  |   +1.32  446 |   -1.67 3104 |   -5.49 2092 |  UNI
1946  Cameron Ward              =  -0.36      146  |   +0.47 1142 |   -0.82 2574 |   +7.69  937 |  Michigan St.
1947  Darius Carr               =  -0.36       70  |   -0.02 1673 |   -0.34 2076 |   -7.32 2247 |  UTRGV
1948  Andy Sigiscar             =  -0.36      146  |   -0.59 2328 |   +0.23 1345 |   +1.64 1437 |  LMU (CA)
1949  Elías Pálsson             =  -0.36       77  |   +0.06 1583 |   -0.42 2171 |  -13.34 2690 |  Detroit Mercy
1950  Clayton Parker            =  -0.36      217  |   +1.57  320 |   -1.93 3161 |  -10.34 2500 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Sean Stewart              =  -0.36       67  |   +0.21 1429 |   -0.57 2340 |   +4.86 1130 |  Oregon
1952  Gabriel Ferreira          =  -0.36      124  |   -1.36 2952 |   +1.00  529 |   -6.55 2179 |  Radford
1953  Alessandro Perotti        =  -0.36      136  |   -0.97 2710 |   +0.60  895 |   -4.98 2035 |  USC Upstate
1954  Jon Mani                  =  -0.36      193  |   -0.59 2334 |   +0.23 1341 |   -5.90 2127 |  UNC Greensboro
1955  Brock Vice                =  -0.36      203  |   +0.63  971 |   -0.99 2733 |   -6.46 2170 |  Kansas St.
1956  Pace Prosser              =  -0.37      340  |   +0.77  849 |   -1.14 2846 |   +0.03 1600 |  Siena
1957  Thomas Zorbas             =  -0.37       80  |   -0.12 1799 |   -0.25 1952 |   -7.25 2236 |  Oral Roberts
1958  Sasha Savkov              =  -0.37      206  |   -0.21 1916 |   -0.16 1843 |   +1.10 1491 |  UT Martin
1959  Justin Moore              =  -0.37      230  |   -0.63 2367 |   +0.26 1312 |   -7.13 2229 |  Hofstra
1960  Deuce Jones               =  -0.37      209  |   +0.52 1090 |   -0.89 2631 |   +1.39 1468 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Baboucarr Njie            =  -0.37      137  |   -0.79 2535 |   +0.41 1118 |   -1.82 1779 |  Temple
1962  Dayton Williams           =  -0.38       77  |   -0.46 2196 |   +0.08 1548 |   -0.53 1663 |  Loyola Chicago
1963  Jalen Kampen              =  -0.38      150  |   +0.32 1300 |   -0.70 2465 |   -5.92 2129 |  Central Mich.
1964  Ray Adams                 =  -0.38      105  |   +0.45 1154 |   -0.83 2580 |   +6.18 1042 |  Seattle U
1965  John Squire               =  -0.38      223  |   -0.89 2631 |   +0.51  995 |   +0.41 1561 |  New Hampshire
1966  Joe Sayler                =  -0.38      198  |   +0.20 1448 |   -0.58 2347 |   +0.38 1568 |  South Dakota St.
1967  Mikey Williams            =  -0.38       98  |   -1.61 3067 |   +1.23  368 |   -7.61 2284 |  Sacramento St.
1968  MJ Thomas                 =  -0.38      125  |   +0.29 1337 |   -0.67 2439 |   -0.80 1686 |  UNLV
1969  Justin Redmond            =  -0.38      199  |   -0.04 1689 |   -0.34 2079 |   -8.67 2377 |  West Ga.
1970  Jaden Newell              =  -0.38       87  |   +0.53 1074 |   -0.91 2656 |  -16.48 2850 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Yuto Yamanouchi-Williams  =  -0.38      120  |   -0.40 2135 |   +0.02 1626 |  -10.34 2501 |  Southern Ind.
1972  Gavin Lowe                =  -0.38      230  |   +0.17 1482 |   -0.56 2328 |  -11.91 2616 |  Weber St.
1973  Owen Kelly                =  -0.38      252  |   -0.45 2194 |   +0.07 1563 |   -2.85 1868 |  Lafayette
1974  Christian Doerr           =  -0.38      192  |   -0.34 2063 |   -0.04 1717 |   +3.56 1241 |  Towson
1975  Mason Lee                 =  -0.38      189  |   +0.15 1507 |   -0.53 2300 |   -4.13 1975 |  North Florida
1976  Xinyi Li                  =  -0.38       68  |   -0.28 1997 |   -0.11 1784 |  -10.58 2526 |  LIU
1977  Josh Ojianwuna            =  -0.39      103  |   +0.49 1110 |   -0.88 2627 |   +4.81 1131 |  Ohio St.
1978  Desmond Bellot Jr         =  -0.39       77  |   -1.27 2891 |   +0.88  629 |   -1.60 1753 |  Fordham
1979  Brice Dessert             =  -0.39      162  |   -0.27 1982 |   -0.12 1801 |  +10.49  736 |  LSU
1980  Antoine Arnett            =  -0.39       66  |   -0.72 2466 |   +0.33 1231 |   -4.27 1986 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Taye Moore                =  -0.39      161  |   -1.12 2806 |   +0.73  765 |   -7.45 2266 |  Western Ill.
1982  Rickey Bradley            =  -0.39      252  |   -0.50 2246 |   +0.12 1516 |   -0.81 1688 |  VMI
1983  Elidjah Savane            =  -0.39      199  |   -1.18 2850 |   +0.80  711 |   -2.81 1865 |  Ga. Southern
1984  Chance Puryear            =  -0.39      161  |   -0.19 1886 |   -0.20 1891 |   -2.24 1823 |  Indiana St.
1985  Jeremiah Johnson          =  -0.39       86  |   -0.16 1847 |   -0.23 1929 |   -0.96 1699 |  Tulsa
1986  Jaden Winston             =  -0.39      199  |   -0.63 2360 |   +0.23 1338 |   +3.57 1240 |  Pacific
1987  Binael Basil              =  -0.39       99  |   -0.80 2552 |   +0.41 1122 |  -11.66 2605 |  A&M-Corpus Christi
1988  Trent Sisley              =  -0.39       99  |   +0.52 1085 |   -0.91 2663 |  +10.52  732 |  Indiana
1989  Rashaan Mbemba            =  -0.39      141  |   -0.10 1770 |   -0.29 2006 |   -1.51 1742 |  Colorado St.
1990  Demarion Burch            =  -0.40       70  |   -0.05 1710 |   -0.35 2086 |  -10.41 2506 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Elijah Saunders           =  -0.40       98  |   -0.38 2119 |   -0.01 1675 |   -0.41 1647 |  Providence
1992  Joshua Obiora             =  -0.40      214  |   +0.21 1426 |   -0.61 2384 |   -5.39 2077 |  Delaware St.
1993  Kaiden Bailey             =  -0.40       93  |   +0.19 1464 |   -0.59 2363 |   +8.25  902 |  Georgia Tech
1994  Caleb Jones               =  -0.40      237  |   +2.18  115 |   -2.58 3239 |   -9.13 2417 |  Queens (NC)
1995  Kingston McKoy            =  -0.41      150  |   -0.95 2697 |   +0.55  964 |   -4.01 1966 |  Colgate
1996  Josiah LeGree             =  -0.41      125  |   +0.60  996 |   -1.01 2755 |   -3.52 1929 |  UTSA
1997  Elijah Brooks             =  -0.41      131  |   -0.07 1735 |   -0.34 2075 |   -4.39 1993 |  FGCU
1998  Gabrielius Jokubauskas    =  -0.41      129  |   +0.38 1235 |   -0.79 2550 |   -8.58 2368 |  Northern Ky.
1999  Tristan Thompson          =  -0.41      209  |   -1.40 2971 |   +0.99  538 |   -9.83 2468 |  Coastal Carolina
2000  Stephaun Walker           =  -0.41      190  |   -0.55 2282 |   +0.13 1487 |   -0.67 1674 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Alec Anigbata             =  -0.42      195  |   -1.26 2886 |   +0.84  668 |   -0.05 1612 |  Utah
2002  Amar Hot                  =  -0.42      101  |   +0.45 1153 |   -0.87 2622 |  -11.52 2591 |  East Texas A&M
2003  Jacob Taylor              =  -0.42      268  |   -0.91 2643 |   +0.48 1039 |   -1.48 1740 |  Charleston So.
2004  Patrick Tivnan Jr.        =  -0.42      117  |   -0.28 1995 |   -0.15 1825 |   -1.69 1763 |  Dartmouth
2005  Jared Taylor              =  -0.43      137  |   -1.63 3075 |   +1.20  391 |   -9.40 2435 |  Nicholls
2006  Jordyn Buchanan           =  -0.43      137  |   -0.44 2180 |   +0.01 1638 |   -1.16 1715 |  East Carolina
2007  Jalen Lyn                 =  -0.43      158  |   -0.01 1665 |   -0.42 2168 |   -6.17 2148 |  Little Rock
2008  O'Marion Harvey           =  -0.43       99  |   +0.36 1257 |   -0.79 2549 |  -12.98 2676 |  Monmouth
2009  Tim Hall Jr.              =  -0.43      113  |   -0.90 2639 |   +0.47 1051 |   -9.46 2443 |  West Florida
2010  Julen Iturbe              =  -0.43      241  |   +0.11 1540 |   -0.54 2309 |   -1.31 1728 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Jeremiah Quigley          =  -0.43      292  |   -0.36 2098 |   -0.07 1750 |   -2.11 1808 |  Binghamton
2012  Declan Wucherpfennig      =  -0.43      254  |   -1.81 3124 |   +1.38  293 |   +2.31 1369 |  Fairfield
2013  Jovani Ruff               =  -0.43      115  |   -1.00 2735 |   +0.57  938 |   +2.06 1397 |  California
2014  Isaac Dye                 =  -0.43      174  |   +0.53 1071 |   -0.97 2716 |   -3.77 1949 |  Abilene Christian
2015  Justin Johnson            =  -0.43      207  |   -0.91 2648 |   +0.48 1043 |   -8.32 2342 |  LIU
2016  Zaxton King               =  -0.43       94  |   -0.58 2323 |   +0.15 1461 |   -2.59 1851 |  Illinois St.
2017  Niko Bundalo              =  -0.44      117  |   -0.60 2338 |   +0.16 1440 |   -3.47 1927 |  UT Arlington
2018  Elijah Garner             =  -0.44      168  |   -0.04 1698 |   -0.40 2144 |   -8.85 2396 |  Idaho St.
2019  JaVar Daniel              =  -0.44       68  |   -0.47 2214 |   +0.03 1610 |   -4.70 2016 |  Tarleton St.
2020  Dylan Bordon              =  -0.44      272  |   -0.68 2431 |   +0.24 1330 |   +0.43 1559 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Gabe Cupps                =  -0.44      194  |   -0.07 1731 |   -0.37 2119 |   +2.24 1374 |  UIC
2022  Emondrek Erkins-Ford      =  -0.44      136  |   +0.01 1648 |   -0.45 2207 |   -3.85 1955 |  Western Ky.
2023  Christian Green           =  -0.44      137  |   -0.72 2462 |   +0.27 1302 |   -2.69 1858 |  SFA
2024  Peyton Heiss              =  -0.44      158  |   -0.68 2428 |   +0.24 1335 |   -1.79 1775 |  IU Indy
2025  Trey Brown                =  -0.45      170  |   -1.51 3021 |   +1.07  477 |  -10.39 2503 |  N.C. Central
2026  Ethan Marten-Coney        =  -0.45       67  |   -0.52 2257 |   +0.07 1559 |  -14.80 2780 |  Bucknell
2027  Quinn Costello            =  -0.45      209  |   +0.48 1124 |   -0.93 2681 |   +1.14 1489 |  Michigan
2028  Cam McDaniels             =  -0.45      158  |   +0.04 1610 |   -0.49 2249 |   +6.08 1052 |  UTEP
2029  Alexander Lesburt Jr.     =  -0.45      280  |   -0.39 2123 |   -0.06 1740 |   -4.19 1981 |  Merrimack
2030  Trey Campbell             =  -0.45      239  |   -0.49 2232 |   +0.04 1600 |   -0.00 1608 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  David Thomas              =  -0.45      250  |   +0.45 1150 |   -0.90 2653 |   +1.57 1443 |  Georgia St.
2032  DJ Hubbard                =  -0.45      243  |   -0.68 2422 |   +0.23 1350 |   -2.04 1801 |  Charleston So.
2033  Drew Steffe               =  -0.45      213  |   -0.10 1772 |   -0.35 2092 |   -9.28 2428 |  Buffalo
2034  AJ Rodriguez              =  -0.45      139  |   -0.77 2519 |   +0.32 1248 |  -20.64 3009 |  Wagner
2035  Kam Martin                =  -0.46      193  |   -0.55 2292 |   +0.10 1532 |   -8.09 2321 |  Denver
2036  Cameron Elwer             =  -0.46      156  |   +0.75  863 |   -1.22 2892 |   +3.48 1246 |  Furman
2037  Huascar Cuevas            =  -0.46       66  |   -0.93 2676 |   +0.47 1055 |   -2.46 1839 |  FIU
2038  Alier Maluk               =  -0.46       78  |   -0.38 2112 |   -0.09 1764 |   -6.66 2190 |  McNeese
2039  Kerrington Kiel           =  -0.46      223  |   +0.25 1379 |   -0.72 2490 |   -5.87 2126 |  Troy
2040  Samuel Dada               =  -0.46      109  |   +0.71  901 |   -1.17 2868 |   -9.05 2410 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Nehemiah Reedus           =  -0.46      107  |   -0.87 2617 |   +0.41 1125 |   -9.75 2457 |  Delaware St.
2042  Rodrigo Farias            =  -0.46      127  |   -0.35 2084 |   -0.11 1793 |   -6.96 2217 |  West Florida
2043  Camarion Bead             =  -0.46       75  |   -0.22 1928 |   -0.24 1948 |  -13.34 2691 |  Central Ark.
2044  Joshua Osayanrhion        =  -0.47       68  |   -0.16 1839 |   -0.31 2032 |  -13.60 2715 |  Queens (NC)
2045  Josiah Lawson             =  -0.47      151  |   -0.31 2029 |   -0.16 1845 |   -0.58 1665 |  Howard
2046  Chancellor Perkins        =  -0.47      101  |   -0.32 2034 |   -0.15 1839 |   -7.93 2311 |  Grambling
2047  Matheo Coffi              =  -0.47      267  |   -0.32 2038 |   -0.15 1840 |   -8.70 2379 |  NJIT
2048  Justin Burns              =  -0.47      126  |   -0.42 2157 |   -0.05 1730 |   +0.54 1541 |  Drake
2049  Jacobe Whitted            =  -0.48      103  |   -0.10 1760 |   -0.38 2134 |  -11.59 2598 |  North Ala.
2050  Edir Ortiz                =  -0.48      146  |   +0.20 1440 |   -0.68 2446 |   -2.56 1848 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Josiah Dotzler            =  -0.48      248  |   +0.42 1180 |   -0.90 2645 |   -1.21 1719 |  South Dakota
2052  Ogbe Uagboe               =  -0.48      124  |   -0.17 1853 |   -0.31 2030 |   -7.30 2246 |  Cleveland St.
2053  Gio Sanford               =  -0.48      126  |   -0.62 2353 |   +0.14 1482 |  -13.18 2685 |  Southeastern La.
2054  Drew Haffner              =  -0.48       99  |   +0.28 1350 |   -0.77 2526 |   -5.61 2106 |  Abilene Christian
2055  Tan Yildizoglu            =  -0.48      215  |   -0.28 1999 |   -0.20 1901 |   +0.08 1592 |  Siena
2056  Cutter Sisk               =  -0.48      157  |   +0.37 1246 |   -0.85 2602 |   -7.61 2285 |  Wofford
2057  Randall Pettus II         =  -0.49      244  |   -0.26 1969 |   -0.23 1926 |   -6.10 2145 |  Elon
2058  Jayden Cooper             =  -0.49      140  |   -1.46 2998 |   +0.97  548 |   -5.14 2050 |  ETSU
2059  Peyton Smith              =  -0.49      146  |   -1.00 2737 |   +0.52  994 |   +1.33 1471 |  Fairfield
2060  Deshaun Jackson Jr.       =  -0.49      205  |   -0.68 2433 |   +0.20 1389 |   -5.85 2124 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Eli Wilborn               =  -0.49      138  |   -1.39 2966 |   +0.90  611 |   -5.20 2057 |  Merrimack
2062  Will Lovings-Watts        =  -0.49      234  |   +0.76  858 |   -1.25 2908 |  -11.16 2563 |  Chicago St.
2063  Max Langenfeld            =  -0.49      230  |   +0.38 1237 |   -0.87 2615 |   -3.23 1905 |  Evansville
2064  Bol Dengdit               =  -0.49      207  |   -0.48 2219 |   -0.01 1668 |   -0.61 1670 |  Hawaii
2065  Osiris Grady              =  -0.49      140  |   -0.63 2365 |   +0.13 1485 |   -9.40 2436 |  Sacramento St.
2066  Anthony Gause             =  -0.49       86  |   -0.13 1806 |   -0.36 2106 |  -22.94 3087 |  Prairie View
2067  Nikola Janicic            =  -0.50      110  |   -0.20 1900 |   -0.29 2008 |   -0.81 1689 |  UT Martin
2068  Darryl Simmons II         =  -0.50       87  |   -0.17 1861 |   -0.33 2055 |   +3.24 1275 |  Villanova
2069  James Morrow              =  -0.50      121  |   -0.16 1848 |   -0.34 2069 |  -13.42 2701 |  Jacksonville
2070  Jordan Brathwaite         =  -0.50      238  |   -0.63 2364 |   +0.13 1499 |   -6.03 2139 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Khani Rooths              =  -0.51      173  |   -0.78 2524 |   +0.27 1307 |   +3.05 1295 |  Oklahoma
2072  Alex Kazanecki            =  -0.51       84  |   -0.33 2046 |   -0.18 1870 |   -6.21 2149 |  Delaware
2073  Nasir Mann                =  -0.51      312  |   +1.78  236 |   -2.29 3220 |   -7.48 2269 |  Queens (NC)
2074  Justin Menard             =  -0.51      201  |   +0.20 1445 |   -0.71 2480 |   -0.29 1634 |  Colorado St.
2075  TJ Coulter                =  -0.52      104  |   +0.18 1467 |   -0.70 2464 |   +3.14 1287 |  Nevada
2076  Nes Emeneke               =  -0.52      107  |   -0.73 2472 |   +0.21 1364 |   -4.89 2029 |  UC Irvine
2077  Roddy Gayle Jr.           =  -0.52      196  |   -0.30 2022 |   -0.21 1917 |   -0.41 1649 |  Michigan
2078  Damone King               =  -0.52      158  |   -0.69 2444 |   +0.17 1423 |   -6.79 2201 |  Eastern Ky.
2079  Eze Wali                  =  -0.52      183  |   -0.21 1910 |   -0.31 2029 |   -7.54 2278 |  West Florida
2080  Abdou Toure               =  -0.52       91  |   -0.06 1724 |   -0.46 2220 |   +7.17  973 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  David Simon               =  -0.52      119  |   -0.23 1935 |   -0.29 2004 |  -13.53 2710 |  West Ga.
2082  Kilian Brockhoff          =  -0.52       91  |   -0.22 1921 |   -0.30 2022 |   -3.00 1882 |  Eastern Mich.
2083  Jordyn Kee                =  -0.53       92  |   -0.80 2545 |   +0.27 1306 |   -6.55 2178 |  Radford
2084  Bryson Wheatfall          =  -0.53       80  |   -0.88 2628 |   +0.36 1195 |  -12.48 2642 |  A&M-Corpus Christi
2085  Luke Susko                =  -0.53      146  |   +0.41 1200 |   -0.94 2689 |   -0.79 1685 |  Southern Ill.
2086  Adam Oumiddoch            =  -0.53      112  |   +0.42 1186 |   -0.96 2705 |   +4.38 1166 |  Villanova
2087  Jordan Blair              =  -0.53       70  |   -0.59 2331 |   +0.06 1583 |   -7.45 2265 |  Missouri St.
2088  Kota Suttle Jr.           =  -0.53      109  |   -0.55 2283 |   +0.01 1642 |   -2.84 1867 |  UNLV
2089  Demari Williams           =  -0.54       74  |   +0.21 1422 |   -0.75 2514 |   -3.95 1963 |  UTSA
2090  Aidan Hadaway             =  -0.54      101  |   -1.35 2943 |   +0.81  701 |  -11.11 2557 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Erik Taylor               =  -0.54      137  |   +0.17 1486 |   -0.71 2479 |  -10.01 2477 |  Presbyterian
2092  Kwame Evans Jr.           =  -0.54      176  |   -0.99 2725 |   +0.45 1077 |   +1.82 1421 |  Villanova
2093  Seth Amunrud              =  -0.54       73  |   -0.87 2612 |   +0.33 1240 |   -4.38 1992 |  Montana St.
2094  Mason Jones               =  -0.54      181  |   -0.94 2679 |   +0.39 1141 |   -9.49 2446 |  Ball St.
2095  Timotej Malovec           =  -0.54      157  |   +0.09 1561 |   -0.63 2399 |   -8.63 2373 |  Kansas St.
2096  Tyler Kropp               =  -0.54      161  |   -1.00 2736 |   +0.46 1066 |   -4.95 2033 |  Washington St.
2097  Shamiere Green            =  -0.55      202  |   -0.93 2667 |   +0.38 1165 |   -7.13 2228 |  Lindenwood
2098  Zoumana Traore            =  -0.55      232  |   -2.04 3179 |   +1.49  252 |   -6.82 2203 |  New Haven
2099  Jaylan Ouwinga            =  -0.55      254  |   -0.77 2520 |   +0.22 1351 |   -3.29 1911 |  Toledo
2100  Isaiah Coleman            =  -0.56      159  |   +0.60  999 |   -1.16 2858 |   -0.43 1651 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Jaiun Simon               =  -0.56       94  |   -0.63 2361 |   +0.06 1574 |   +3.45 1252 |  Dayton
2102  Nick Coval                =  -0.56       96  |   -1.31 2917 |   +0.75  748 |   +3.32 1264 |  Davidson
2103  Aaron Gutman              =  -0.56      189  |   -0.56 2294 |   -0.01 1664 |   -4.84 2027 |  Evansville
2104  Trey Boyd III             =  -0.57       80  |   -0.53 2267 |   -0.03 1703 |  -12.44 2641 |  Hofstra
2105  Josiah Sabino             =  -0.57      305  |   +0.00 1652 |   -0.57 2341 |   -6.94 2216 |  Manhattan
2106  Ali Diouf                 =  -0.57       88  |   +0.42 1182 |   -0.99 2735 |   -9.06 2411 |  Quinnipiac
2107  Adante’ Holiman           =  -0.57      193  |   +0.56 1049 |   -1.12 2836 |   +3.67 1232 |  Old Dominion
2108  Neo Avdalas               =  -0.57      100  |   -0.14 1816 |   -0.43 2185 |   +2.32 1368 |  North Carolina
2109  Donovan Oday              =  -0.57      265  |   +0.98  673 |   -1.55 3055 |   -4.73 2020 |  Troy
2110  DaCory Porter             =  -0.57       64  |   +0.25 1378 |   -0.83 2576 |   -2.12 1810 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Farouk Muntari            =  -0.57       84  |   -1.53 3028 |   +0.95  566 |   -5.35 2072 |  Delaware St.
2112  Luke Hunger               =  -0.57      162  |   +0.84  796 |   -1.41 3002 |   +3.65 1233 |  Boston College
2113  Rashund Washington Jr     =  -0.57      221  |   -0.24 1945 |   -0.34 2070 |   +2.16 1384 |  UIC
2114  Ryan Agarwal              =  -0.58      192  |   -0.70 2450 |   +0.12 1505 |   -1.03 1706 |  Loyola Chicago
2115  Luka Skoric               =  -0.58      107  |   -0.70 2451 |   +0.13 1501 |   +3.00 1301 |  San Diego St.
2116  Daniel Rouzan             =  -0.58      137  |   +0.22 1416 |   -0.80 2553 |  -14.19 2750 |  Bethune-Cookman
2117  Isaiah Manning            =  -0.58      135  |   -0.68 2430 |   +0.10 1526 |   -8.55 2365 |  Western Caro.
2118  Da'Mori Lytch             =  -0.58      137  |   +0.01 1651 |   -0.59 2362 |   -3.65 1939 |  App State
2119  Yaniel Rivera             =  -0.59      176  |   -0.83 2576 |   +0.24 1333 |   -5.46 2086 |  Abilene Christian
2120  Sebastian Robinson        =  -0.59      117  |   +0.90  746 |   -1.49 3039 |  -12.23 2625 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Amar Amkou                =  -0.59      121  |   -1.10 2791 |   +0.51  996 |   -3.92 1962 |  North Texas
2122  Kayden Allen              =  -0.59      116  |   -0.06 1720 |   -0.53 2294 |   +2.58 1343 |  Georgia Tech
2123  PHOENIX.WOODSON           =  -0.59       82  |   -0.19 1880 |   -0.40 2157 |   -7.41 2260 |  New Mexico St.
2124  Demar Burton              =  -0.59       94  |   -0.07 1733 |   -0.52 2288 |  -24.87 3131 |  Eastern Ill.
2125  Jameel Brown              =  -0.59      116  |   -1.31 2914 |   +0.72  777 |   -3.85 1954 |  Delaware
2126  Isaiah Langham            =  -0.59      187  |   -0.22 1917 |   -0.38 2129 |   -3.59 1933 |  Brown
2127  Jace Posey                =  -0.60      185  |   +0.54 1059 |   -1.14 2848 |   -5.46 2087 |  UTRGV
2128  Fredy-Salam Sylla         =  -0.60      160  |   -0.43 2165 |   -0.17 1862 |   -9.45 2440 |  Southern Ind.
2129  Chase Cormier             =  -0.60      176  |   -0.26 1974 |   -0.34 2072 |   -5.51 2094 |  The Citadel
2130  Parker Seithel            =  -0.60       79  |   -0.68 2432 |   +0.08 1549 |  -11.64 2602 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Bryan Ndjonga             =  -0.60      172  |   -0.50 2244 |   -0.10 1779 |   +0.67 1530 |  Stony Brook
2132  Vukasin Todorovic         =  -0.60       87  |   -0.74 2483 |   +0.14 1481 |   -8.31 2338 |  Niagara
2133  Jordan Stiemke            =  -0.61      279  |   +0.21 1432 |   -0.81 2571 |   -4.33 1990 |  Jacksonville St.
2134  Spence Wewe               =  -0.61      117  |   -0.34 2067 |   -0.27 1977 |   -9.27 2426 |  Hofstra
2135  Bennett Basich            =  -0.61      137  |   -0.95 2699 |   +0.34 1213 |   -3.20 1903 |  NIU
2136  Ty-Laur Johnson           =  -0.61      179  |   -0.92 2656 |   +0.31 1261 |  -12.50 2644 |  Tennessee St.
2137  Kenyata Carbon            =  -0.61      115  |   +0.30 1327 |   -0.91 2664 |   -8.33 2345 |  Morehead St.
2138  Hassan Washington         =  -0.62      131  |   -0.98 2719 |   +0.36 1187 |   -6.43 2167 |  Grambling
2139  Najimi George             =  -0.62       82  |   -0.35 2078 |   -0.27 1971 |   -5.03 2043 |  Samford
2140  Stevie Elam               =  -0.62      154  |   +0.18 1471 |   -0.80 2559 |   +3.42 1254 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Brendan Martin            =  -0.62       67  |   -0.94 2685 |   +0.32 1245 |   -7.20 2233 |  Air Force
2142  Timo George               =  -0.62      187  |   -0.32 2040 |   -0.30 2014 |   -6.49 2173 |  Portland
2143  Troy Henderson            =  -0.62      100  |   -0.37 2104 |   -0.26 1961 |   +3.21 1277 |  Tennessee
2144  Connor Dow                =  -0.62       87  |   -0.01 1669 |   -0.61 2378 |   -7.41 2259 |  Oral Roberts
2145  Cole Kirouac              =  -0.62      107  |   -0.80 2543 |   +0.17 1428 |   +2.65 1332 |  Georgia Tech
2146  Zion Stanford             =  -0.63      266  |   -0.51 2251 |   -0.12 1799 |   +2.41 1362 |  Towson
2147  Eddrin Bronson            =  -0.63      174  |   -0.53 2270 |   -0.09 1772 |   -2.28 1826 |  The Citadel
2148  Jalik Dunkley             =  -0.63      177  |   -0.04 1696 |   -0.59 2361 |  -12.38 2635 |  Robert Morris
2149  Kjay Bradley              =  -0.63      227  |   -0.45 2195 |   -0.17 1864 |   +1.22 1481 |  CSU Bakersfield
2150  Noah Treadwell            =  -0.63      172  |   -0.75 2496 |   +0.12 1508 |   -7.41 2262 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Austin Ball               =  -0.63      125  |   -0.73 2475 |   +0.10 1524 |   -7.96 2312 |  Eastern Ky.
2152  David Simonovic           =  -0.63      191  |   +0.20 1438 |   -0.83 2583 |   -4.48 2001 |  Drexel
2153  AJ Abrams                 =  -0.63      134  |   -0.36 2092 |   -0.27 1982 |  -22.68 3082 |  Mississippi Val.
2154  Victor Valdes             =  -0.63      183  |   +0.08 1568 |   -0.71 2483 |   +3.80 1215 |  Georgia Tech
2155  Bradyn Hubbard            =  -0.63      148  |   +0.63  963 |   -1.27 2922 |   -6.32 2160 |  Little Rock
2156  Landon Williams           =  -0.64      174  |   -0.04 1695 |   -0.60 2366 |   -6.22 2150 |  Dartmouth
2157  Christian Jones           =  -0.64      133  |   -0.42 2164 |   -0.21 1912 |   -7.53 2277 |  Long Beach St.
2158  Alec Squires              =  -0.64      107  |   -0.19 1879 |   -0.45 2210 |   -1.74 1770 |  South Dakota St.
2159  PJ Farmer                 =  -0.64      133  |   +1.02  635 |   -1.66 3098 |   -9.86 2469 |  Southeast Mo. St.
2160  Manasseh Stackhouse       =  -0.64      159  |   +0.29 1341 |   -0.93 2683 |   -3.00 1881 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Lucas Hobin               =  -0.64      243  |   +0.73  886 |   -1.37 2979 |   -3.81 1952 |  Air Force
2162  Brannon Martinsen         =  -0.64       89  |   -1.01 2743 |   +0.37 1180 |   +1.75 1426 |  San Diego
2163  Novak Manojlovic          =  -0.64      118  |   -0.57 2303 |   -0.08 1756 |   -9.80 2464 |  Manhattan
2164  Alex Godley               =  -0.65      171  |   +0.64  955 |   -1.29 2934 |   -9.87 2470 |  West Florida
2165  Caden Harris              =  -0.65      106  |   -0.10 1765 |   -0.55 2321 |  -15.46 2804 |  North Ala.
2166  Isaac Taveras             =  -0.65      255  |   -2.01 3172 |   +1.36  304 |   -3.91 1960 |  Southern Miss.
2167  Duran Parish              =  -0.65       67  |   -1.26 2887 |   +0.61  880 |  -24.00 3109 |  Southern U.
2168  Ethan Potter              =  -0.65      215  |   -0.41 2140 |   -0.24 1949 |  -13.71 2724 |  Utah Tech
2169  Torrey Brooks Jr          =  -0.65      141  |   -0.41 2148 |   -0.24 1946 |  -12.50 2643 |  Monmouth
2170  Eric Mejia                =  -0.66       68  |   -0.55 2289 |   -0.10 1782 |   -5.32 2070 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Jamarion Batemon          =  -0.66      193  |   -0.34 2059 |   -0.32 2038 |   +8.09  907 |  Iowa St.
2172  Isaiah Kalala             =  -0.66       78  |   -1.09 2786 |   +0.43 1100 |   -7.74 2296 |  Longwood
2173  Bradey Henige             =  -0.66      196  |   +0.95  702 |   -1.61 3075 |   -5.31 2067 |  Fresno St.
2174  Jamari Piercy             =  -0.66      144  |   -1.85 3134 |   +1.19  404 |  -18.70 2940 |  Coppin St.
2175  Andrew Alia               =  -0.66      217  |   +0.35 1267 |   -1.01 2764 |   -2.13 1811 |  Drake
2176  Afan Trnka                =  -0.67      204  |   -0.69 2437 |   +0.02 1632 |   -9.80 2463 |  Southern Ind.
2177  Jonathan Sanderson        =  -0.67      140  |   -0.22 1920 |   -0.45 2209 |   +2.57 1346 |  Notre Dame
2178  Jason Singleton           =  -0.67      206  |   +0.15 1508 |   -0.81 2569 |   -8.59 2370 |  Harvard
2179  Quinn Gibson              =  -0.67      168  |   +0.85  783 |   -1.52 3051 |   -1.38 1733 |  Cornell
2180  Dragos Lungu              =  -0.67      226  |   +0.29 1338 |   -0.96 2714 |   -4.45 1999 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Jae'Coby Osborne          =  -0.67      214  |   -0.68 2424 |   +0.01 1646 |   -7.11 2226 |  New Mexico St.
2182  Trey Lewis                =  -0.67      174  |   -0.03 1681 |   -0.64 2415 |  -11.21 2569 |  Ball St.
2183  Travis Perry              =  -0.68      110  |   -0.40 2138 |   -0.27 1975 |   +2.66 1331 |  Dayton
2184  Matthew Hampton           =  -0.68      254  |   -0.25 1957 |   -0.43 2183 |   +0.53 1544 |  Chattanooga
2185  Jack Riley                =  -0.68      278  |   -0.22 1922 |   -0.46 2214 |   -8.57 2367 |  Western Ill.
2186  Robbie Long III           =  -0.68      127  |   -0.73 2471 |   +0.05 1589 |  -11.38 2581 |  Loyola Maryland
2187  Chad Moodie               =  -0.68      185  |   -0.14 1830 |   -0.54 2306 |   -2.99 1878 |  App State
2188  Jack Smiley               =  -0.68      236  |   -0.35 2079 |   -0.33 2058 |   -3.37 1917 |  Belmont
2189  Raúl Villar               =  -0.68      212  |   -0.03 1688 |   -0.65 2419 |   -7.02 2221 |  Elon
2190  Terry Coner Jr.           =  -0.68      247  |   +0.31 1320 |   -0.99 2736 |   -4.05 1970 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Armonii Benjamin          =  -0.68       78  |   -0.63 2363 |   -0.06 1733 |  -26.15 3155 |  Southern U.
2192  Ben Ndour                 =  -0.69      186  |   -1.57 3047 |   +0.88  634 |  -16.16 2838 |  Florida A&M
2193  Evan Haywood              =  -0.69      210  |   +0.42 1185 |   -1.11 2832 |   -2.44 1837 |  Pepperdine
2194  Ryan Tolliver             =  -0.69      125  |   -0.72 2469 |   +0.03 1615 |  -12.16 2623 |  Northern Ky.
2195  Lincoln Goodwin           =  -0.70      191  |   +1.19  526 |   -1.89 3154 |   +0.92 1512 |  Kansas City
2196  Maksim Brnovic            =  -0.70      119  |   +0.06 1585 |   -0.76 2522 |   +6.18 1044 |  Arizona
2197  Dusan Eric                =  -0.70       77  |   -0.83 2580 |   +0.14 1484 |  -10.75 2536 |  Manhattan
2198  Junseok Yeo               =  -0.70      225  |   -1.74 3103 |   +1.04  497 |   +6.78  993 |  Seattle U
2199  Jordi Rodriguez-Stegemeij =  -0.70       71  |   -0.42 2158 |   -0.28 1986 |   -1.72 1766 |  Charlotte
2200  Pharrel Payne             =  -0.70      230  |   -0.04 1690 |   -0.66 2427 |   +1.02 1500 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Trevor Best               =  -0.70      228  |   -0.66 2408 |   -0.04 1713 |   +0.01 1603 |  East Carolina
2202  Kyle Marshall             =  -0.70      117  |   -0.66 2413 |   -0.04 1707 |  -15.39 2799 |  Bucknell
2203  McCaden Adams             =  -0.70      232  |   -0.03 1682 |   -0.67 2436 |   -6.81 2202 |  Long Beach St.
2204  Sano Rutatika             =  -0.70      171  |   +0.42 1187 |   -1.13 2837 |   -9.34 2434 |  West Florida
2205  Trevor Roe                =  -0.71      281  |   -0.63 2376 |   -0.07 1751 |   -9.41 2437 |  Le Moyne
2206  Noah Pagotto              =  -0.71      249  |   -0.31 2026 |   -0.40 2151 |   -7.53 2276 |  Northern Ky.
2207  Ethan Griffin             =  -0.71      111  |   -0.85 2601 |   +0.14 1474 |  -24.09 3111 |  Alcorn
2208  Isaiah Carroll            =  -0.71       78  |   -0.61 2348 |   -0.09 1774 |   -8.18 2327 |  Penn
2209  Jaiden Haynes             =  -0.71      268  |   -0.54 2274 |   -0.17 1861 |   -6.08 2144 |  Youngstown St.
2210  Kaiden Myers              =  -0.71       74  |   -0.34 2061 |   -0.37 2117 |   -6.01 2135 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Mathis Courbon            =  -0.71      101  |   -0.96 2706 |   +0.25 1318 |   +5.87 1061 |  Murray St.
2212  Edouard Benoit            =  -0.71      180  |   +0.55 1051 |   -1.26 2919 |   -3.66 1940 |  Lehigh
2213  Sam Donald                =  -0.71      300  |   +0.47 1138 |   -1.18 2874 |   -9.80 2462 |  Bellarmine
2214  Kenyon Goodin             =  -0.71      266  |   -0.92 2657 |   +0.21 1374 |  -10.07 2481 |  Bellarmine
2215  Oliver Kullamäe           =  -0.71      116  |   +0.14 1514 |   -0.85 2603 |   -0.32 1637 |  San Jose St.
2216  Zack Parks                =  -0.71      188  |   -0.42 2156 |   -0.29 2007 |   -3.47 1926 |  North Dakota
2217  Aidan Losiewicz           =  -0.71      104  |   -0.08 1743 |   -0.63 2403 |  -11.09 2553 |  New Haven
2218  Cam Ryans                 =  -0.71      149  |   -0.12 1789 |   -0.60 2367 |  -10.46 2511 |  Austin Peay
2219  Aidan Braccia             =  -0.71       85  |   -0.28 2000 |   -0.43 2188 |   -2.97 1877 |  San Francisco
2220  Amari Jedkins             =  -0.72       71  |   -0.53 2258 |   -0.19 1883 |  -10.83 2539 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Abdou Yadd                =  -0.72       85  |   -0.23 1936 |   -0.49 2250 |   -8.71 2380 |  Sacred Heart
2222  Jacob Furphy              =  -0.72       94  |   +0.10 1550 |   -0.82 2572 |   +0.22 1582 |  Boston College
2223  Justin Houser             =  -0.72      134  |   -0.04 1704 |   -0.68 2445 |   -6.83 2204 |  FGCU
2224  Clayton Jewell            =  -0.72       93  |   -0.48 2220 |   -0.24 1945 |  -13.93 2737 |  Southeast Mo. St.
2225  Adrame Diongue            =  -0.72      112  |   -0.68 2429 |   -0.04 1710 |  -10.05 2479 |  New Mexico St.
2226  JoJo Wallace              =  -0.72      153  |   -0.20 1901 |   -0.52 2282 |   -2.99 1880 |  Sacred Heart
2227  Cbo Newton                =  -0.72      103  |   -0.15 1837 |   -0.57 2343 |   -7.28 2244 |  Tennessee Tech
2228  Ralfs Rudusans            =  -0.72      100  |   -0.89 2629 |   +0.16 1446 |   -7.22 2234 |  Lehigh
2229  Joey Hart                 =  -0.73       66  |   -0.53 2268 |   -0.19 1889 |  -17.18 2889 |  Ball St.
2230  Colby Garland             =  -0.73      220  |   -0.55 2290 |   -0.17 1865 |   +1.49 1456 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Jayden Williams           =  -0.73      176  |   -0.26 1964 |   -0.47 2230 |   -4.22 1983 |  Ga. Southern
2232  Jaylen Robinson           =  -0.73      194  |   +0.05 1599 |   -0.78 2545 |   -1.77 1773 |  Sacred Heart
2233  Hassan Koureissi          =  -0.73      160  |   -1.26 2885 |   +0.53  987 |   -0.52 1659 |  Fordham
2234  Samuel Obenjo             =  -0.74      180  |   -1.04 2759 |   +0.31 1259 |  -14.26 2755 |  Robert Morris
2235  Bo Aldridge               =  -0.74      171  |   -0.00 1659 |   -0.74 2504 |  -10.11 2483 |  East Texas A&M
2236  Rashawn Inglemon          =  -0.74      255  |   +0.98  670 |   -1.72 3117 |   -4.59 2007 |  Campbell
2237  Jalen Haynes              =  -0.74      100  |   -0.75 2497 |   +0.01 1641 |   +0.35 1572 |  Dayton
2238  T'Johnn Brown             =  -0.74       66  |   -0.55 2284 |   -0.19 1887 |  -12.19 2624 |  UTRGV
2239  Bukky Oboye               =  -0.74      139  |   +0.39 1221 |   -1.13 2839 |   +2.40 1364 |  Auburn
2240  Julius Clark              =  -0.74       87  |   -0.96 2703 |   +0.22 1355 |  -14.39 2764 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Evan Mahaffey             =  -0.74      202  |   -1.28 2893 |   +0.53  980 |   +3.15 1285 |  Akron
2242  Ray Cuevas                =  -0.74      195  |   -1.99 3167 |   +1.25  354 |   -4.63 2012 |  Brown
2243  Anthony Thompson          =  -0.74      171  |   -0.63 2373 |   -0.11 1790 |   +5.51 1086 |  Ohio St.
2244  Samuel Mbingazo           =  -0.74      100  |   -0.13 1802 |   -0.61 2386 |  -16.54 2854 |  Jacksonville
2245  Dalton Scantlebury        =  -0.74      102  |   -0.20 1902 |   -0.54 2312 |   -5.50 2093 |  Penn
2246  Mason Blackwood           =  -0.74       77  |   -0.47 2208 |   -0.28 1985 |   -3.05 1885 |  St. Bonaventure
2247  Jackson Paveletzke        =  -0.74      232  |   +0.18 1468 |   -0.93 2679 |   +0.26 1579 |  Ohio
2248  Josiah Johnson            =  -0.75      148  |   -1.04 2755 |   +0.29 1273 |   -4.87 2028 |  UC Irvine
2249  Lohan Stephane Djiya      =  -0.75      124  |   -0.84 2586 |   +0.09 1543 |  -16.75 2867 |  Chicago St.
2250  DJ Shine                  =  -0.75      231  |   -0.41 2147 |   -0.33 2064 |   -8.07 2316 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Jacob Zhu                 =  -0.75      123  |   +0.49 1113 |   -1.24 2904 |  -10.16 2489 |  Western Caro.
2252  Jadin Collins-Roberts     =  -0.75      240  |   -1.37 2958 |   +0.62  874 |   -3.15 1896 |  Marist
2253  Christian Henry           =  -0.75      144  |   -0.64 2390 |   -0.10 1783 |   -6.72 2195 |  Kent St.
2254  Ben Brown                 =  -0.75      126  |   -0.96 2705 |   +0.21 1368 |   -1.59 1752 |  Dartmouth
2255  Mambourou Mara            =  -0.75      139  |   -0.28 1994 |   -0.47 2231 |   +3.18 1282 |  Houston Christian
2256  Thomas Batties II         =  -0.75      288  |   -1.52 3024 |   +0.77  737 |   -9.32 2432 |  Harvard
2257  Aidan Able                =  -0.75      258  |   -0.70 2452 |   -0.05 1724 |  -10.85 2542 |  UMBC
2258  Leif Moeller              =  -0.75      224  |   -0.58 2322 |   -0.17 1863 |   +3.22 1276 |  UTEP
2259  Japhet Moupadele          =  -0.75      146  |   -0.69 2441 |   -0.06 1738 |   -8.53 2361 |  Youngstown St.
2260  Ryan Curry                =  -0.76      283  |   -0.34 2060 |   -0.42 2169 |   -5.18 2052 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Rickey Ballard            =  -0.76      198  |   +0.54 1064 |   -1.30 2940 |   -8.75 2383 |  Queens (NC)
2262  Anthony Smith lll         =  -0.76      263  |   +1.42  394 |   -2.18 3204 |   -7.63 2288 |  Winthrop
2263  Gasper Skorjanc           =  -0.76      194  |   -1.76 3109 |   +1.00  524 |   -9.49 2447 |  East Texas A&M
2264  Aleix Sempere             =  -0.76      128  |   -0.74 2476 |   -0.02 1690 |   -9.09 2414 |  West Ga.
2265  Lucius Gibson-Savadel     =  -0.76      196  |   -0.93 2678 |   +0.17 1427 |  -19.97 2989 |  UMES
2266  Jaxon Richardson          =  -0.76      138  |   +0.16 1499 |   -0.92 2670 |   -0.26 1632 |  Alabama
2267  Trey Patterson            =  -0.76      164  |   -0.96 2701 |   +0.19 1391 |  -11.53 2593 |  Saint Peter's
2268  Colt Langdon              =  -0.76       87  |   -0.49 2228 |   -0.28 1989 |   -2.78 1863 |  Marshall
2269  Dhani Miller              =  -0.77      158  |   -0.92 2655 |   +0.15 1456 |   -6.53 2175 |  Kent St.
2270  Alex Harper               =  -0.77      140  |   +0.01 1647 |   -0.78 2539 |   -4.36 1991 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Joven Dulay               =  -0.77       87  |   +0.99  665 |   -1.76 3127 |  -12.75 2659 |  Idaho St.
2272  Trevor Frank              =  -0.77       67  |   -0.90 2637 |   +0.13 1498 |  -13.70 2722 |  Portland St.
2273  Brandin Cummings          =  -0.78      118  |   +0.20 1444 |   -0.98 2722 |   -3.90 1959 |  Memphis
2274  Ousmane Ndour             =  -0.78      149  |   -0.34 2064 |   -0.44 2202 |   -3.24 1907 |  North Texas
2275  Kevin Kearney             =  -0.78      129  |   -0.01 1663 |   -0.78 2540 |  -11.71 2608 |  Manhattan
2276  Jotham Nweke              =  -0.79       97  |   -0.12 1797 |   -0.66 2428 |   +0.60 1536 |  Old Dominion
2277  Daniil Glazkov            =  -0.79       97  |   -1.14 2816 |   +0.35 1202 |   -8.31 2339 |  Vermont
2278  JJ Kelly                  =  -0.79      181  |   -0.46 2200 |   -0.33 2052 |   -2.16 1814 |  UTSA
2279  Keyon Kensie Jr.          =  -0.79       81  |   -0.21 1904 |   -0.58 2357 |   -3.81 1951 |  Nevada
2280  Charles Barnes            =  -0.79      146  |   -0.08 1748 |   -0.70 2470 |   -7.76 2298 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Cameron Love              =  -0.79       78  |   +0.19 1454 |   -0.98 2728 |   -3.63 1937 |  Kansas City
2282  Isaac Ondekane            =  -0.79      141  |   +0.21 1419 |   -1.01 2750 |  -12.57 2648 |  Omaha
2283  Matthew Zobrist           =  -0.80      103  |   -0.21 1915 |   -0.58 2356 |   -7.46 2268 |  Belmont
2284  Melvin Bell Jr.           =  -0.80      259  |   +0.35 1272 |   -1.14 2853 |   -7.38 2256 |  North Dakota St.
2285  Justin Payne              =  -0.80       91  |   -0.62 2351 |   -0.18 1873 |  -15.77 2816 |  Morehead St.
2286  Xavier Booker             =  -0.80      115  |   -0.41 2144 |   -0.39 2138 |   +3.70 1227 |  UCLA
2287  Jyi Dawkins               =  -0.81       91  |   -0.11 1783 |   -0.69 2458 |  -10.69 2533 |  Wofford
2288  Deuce Drake               =  -0.81       99  |   +0.39 1225 |   -1.20 2880 |   -6.63 2185 |  Temple
2289  Dayton Forsythe           =  -0.81       86  |   -0.71 2453 |   -0.11 1785 |   -0.08 1615 |  Oklahoma
2290  Gustav Knudsen            =  -0.81      305  |   -1.35 2946 |   +0.54  974 |   -0.52 1660 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Chase DeGraffenried       =  -0.81      139  |   -0.57 2309 |   -0.24 1947 |  -13.10 2682 |  Southern Utah
2292  Leandro Gysel             =  -0.82      207  |   -1.25 2878 |   +0.43 1096 |  -10.41 2507 |  Le Moyne
2293  ND Okafor                 =  -0.82      130  |   -1.32 2921 |   +0.50 1024 |   +0.94 1507 |  Mississippi St.
2294  Chace Watley              =  -0.82      274  |   +0.40 1207 |   -1.23 2896 |   -7.41 2261 |  Wofford
2295  Ace Talbert               =  -0.83      142  |   -0.74 2482 |   -0.09 1768 |  -14.05 2742 |  Gardner-Webb
2296  Lionel Larvadain          =  -0.83      102  |   -1.23 2870 |   +0.40 1137 |  -23.86 3105 |  Southern U.
2297  Evan Morton               =  -0.83      159  |   +0.07 1578 |   -0.91 2654 |  -12.86 2671 |  UMBC
2298  Karon Boyd                =  -0.84      274  |   -0.40 2137 |   -0.43 2186 |   -8.55 2364 |  Mercer
2299  Kameron Tinsley           =  -0.84      204  |   -0.08 1746 |   -0.75 2519 |   -2.68 1857 |  IU Indy
2300  Anderson Diaz             =  -0.84      141  |   -0.21 1909 |   -0.63 2400 |   -1.75 1771 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Ethan Sage                =  -0.84      126  |   +0.05 1598 |   -0.89 2634 |   -4.99 2036 |  Belmont
2302  Gus Etchison              =  -0.84      201  |   +0.16 1496 |   -1.00 2744 |   -3.63 1936 |  IU Indy
2303  Lureon Walker             =  -0.84       66  |   -0.64 2380 |   -0.20 1902 |  -18.83 2947 |  Monmouth
2304  Jack Collins              =  -0.84      225  |   -1.00 2738 |   +0.16 1444 |  -14.21 2752 |  Monmouth
2305  Kaidon Rayfield           =  -0.84      130  |   -1.05 2760 |   +0.20 1385 |  -12.60 2651 |  Northern Colo.
2306  Duor Duor                 =  -0.85      127  |   -0.95 2698 |   +0.11 1522 |  -11.64 2601 |  N.C. Central
2307  Ndewedo Newbury           =  -0.85      132  |   -1.43 2986 |   +0.59  911 |   -1.06 1708 |  San Francisco
2308  Cheick Sylla              =  -0.85       75  |   -0.49 2231 |   -0.36 2104 |   -4.27 1985 |  Massachusetts
2309  Yoav Vitlem               =  -0.85      252  |   -1.74 3102 |   +0.89  627 |   -0.98 1703 |  San Francisco
2310  Max Garcia-Plata          =  -0.85       95  |   -0.66 2410 |   -0.19 1882 |  -18.04 2920 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Desmond Williams          =  -0.85       70  |   -0.10 1773 |   -0.75 2516 |   -5.31 2068 |  South Alabama
2312  Jeremiah Evans            =  -0.85       78  |   -0.92 2660 |   +0.07 1562 |  -16.35 2844 |  Louisiana
2313  Davis Molnar              =  -0.85       70  |   -1.73 3100 |   +0.88  633 |   -2.33 1830 |  Furman
2314  Karmani Gregory           =  -0.85      237  |   -0.78 2534 |   -0.07 1749 |   -2.70 1859 |  Indiana St.
2315  Jalen StClair             =  -0.86      111  |   -0.55 2287 |   -0.31 2023 |   -7.28 2242 |  Delaware St.
2316  Nic Codie                 =  -0.86       96  |   -1.68 3088 |   +0.82  684 |   +0.40 1564 |  SMU
2317  Cameron Hiatt             =  -0.86      177  |   -0.02 1677 |   -0.83 2587 |   -7.13 2227 |  Dartmouth
2318  Steele Venters            =  -0.86      183  |   +0.31 1316 |   -1.17 2869 |   +1.73 1428 |  Washington
2319  Mike White                =  -0.86      137  |   -0.11 1781 |   -0.75 2521 |  -18.72 2944 |  ULM
2320  Deke Thompson             =  -0.87      183  |   -1.16 2833 |   +0.29 1270 |  -11.56 2596 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Marcus Whitlock           =  -0.87      168  |   +0.42 1189 |   -1.29 2938 |   -4.43 1995 |  Middle Tenn.
2322  Akbar Waheed III          =  -0.87       70  |   -1.09 2787 |   +0.21 1365 |   -1.74 1768 |  St. Bonaventure
2323  Cristian Sanon            =  -0.88      168  |   -0.72 2464 |   -0.16 1844 |  -11.47 2588 |  N.C. Central
2324  Brady Shoulders           =  -0.88      248  |   +0.20 1442 |   -1.08 2808 |   -9.89 2472 |  Mercer
2325  Jaylen Curry              =  -0.88      222  |   -0.80 2556 |   -0.07 1754 |   +4.88 1128 |  Virginia Tech
2326  Jamar Livingston          =  -0.88      104  |   -1.11 2796 |   +0.23 1348 |  -10.40 2505 |  Youngstown St.
2327  Arterio Morris            =  -0.88      126  |   -0.92 2662 |   +0.04 1597 |  -15.52 2805 |  Tennessee St.
2328  Carey Booth               =  -0.88      265  |   +0.29 1340 |   -1.17 2871 |   -0.75 1680 |  Colorado St.
2329  Jamese Jordan             =  -0.88      128  |   -0.91 2647 |   +0.03 1619 |  -15.91 2823 |  Norfolk St.
2330  Riley Massey              =  -0.88      271  |   -0.15 1833 |   -0.74 2505 |   -7.36 2254 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Thomas Ndong              =  -0.88       89  |   -0.36 2100 |   -0.52 2289 |   +3.29 1270 |  Saint Mary's (CA)
2332  Kai McGrew                =  -0.89       68  |   -0.95 2691 |   +0.06 1578 |  -14.70 2774 |  Ball St.
2333  Colby Duggan              =  -0.89      174  |   -0.87 2619 |   -0.02 1679 |   +4.14 1183 |  Boston College
2334  Ebenezer Ogoh             =  -0.89       72  |   -0.26 1968 |   -0.63 2397 |  -21.78 3050 |  UMES
2335  Mason Watkins             =  -0.89      222  |   -1.76 3110 |   +0.88  638 |  -10.60 2528 |  North Florida
2336  Dom Aekins                =  -0.89      228  |   -0.54 2273 |   -0.35 2097 |   -6.63 2186 |  Youngstown St.
2337  Robert Davis Jr.          =  -0.89      197  |   +0.50 1105 |   -1.39 2994 |   -8.80 2391 |  Troy
2338  Javion Guy-King           =  -0.89       86  |   -0.97 2711 |   +0.08 1553 |  -10.66 2532 |  Ball St.
2339  Jaxson Whitaker           =  -0.89      198  |   +1.19  527 |   -2.09 3194 |   -8.22 2331 |  Central Mich.
2340  Jaylin Craine             =  -0.90       85  |   -1.31 2912 |   +0.41 1114 |  -26.76 3163 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Alfredo Addesa            =  -0.90       77  |   -0.45 2187 |   -0.45 2206 |  -10.63 2531 |  Lehigh
2342  Ross Candelino            =  -0.90      266  |   +0.52 1083 |   -1.42 3007 |   -5.06 2045 |  Fresno St.
2343  Markus Pastorcic-Straun   =  -0.90      122  |   +0.11 1538 |   -1.01 2761 |   -5.47 2089 |  IU Indy
2344  Teshaun Steele            =  -0.90      275  |   -1.33 2931 |   +0.43 1097 |   -7.45 2267 |  New Haven
2345  Pedro Santos              =  -0.90      129  |   -0.66 2409 |   -0.24 1950 |   -9.94 2475 |  UAlbany
2346  Azmar Abdullah            =  -0.90      237  |   -0.79 2536 |   -0.11 1796 |   -1.83 1780 |  Boston U.
2347  Derek Edmond              =  -0.90      260  |   -0.98 2720 |   +0.08 1550 |   -6.62 2184 |  USC Upstate
2348  Jayden Hastings           =  -0.90       72  |   -0.75 2498 |   -0.15 1831 |   -1.14 1712 |  Cincinnati
2349  Brandon Rechsteiner       =  -0.90      293  |   -0.42 2161 |   -0.48 2242 |   -6.23 2153 |  Kansas St.
2350  Steven Reynolds III       =  -0.91      141  |   -0.87 2618 |   -0.03 1702 |   -7.67 2290 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Will Davies               =  -0.91      300  |   +1.09  585 |   -2.00 3183 |   -3.64 1938 |  Vermont
2352  Leopold Levillain         =  -0.91       67  |   -0.84 2589 |   -0.07 1753 |  -13.24 2686 |  New Mexico St.
2353  Nicholas Errica           =  -0.91       72  |   -0.68 2427 |   -0.23 1935 |  -11.58 2597 |  Charleston So.
2354  Nas Hart                  =  -0.92      191  |   -0.77 2515 |   -0.15 1829 |   -4.61 2009 |  Quinnipiac
2355  Bencao Vungo              =  -0.92      277  |   -0.58 2320 |   -0.33 2066 |  -18.35 2929 |  Texas Southern
2356  Xavier Shegog             =  -0.92       76  |   -1.38 2960 |   +0.46 1065 |  -17.20 2891 |  West Ga.
2357  Owen Larson               =  -0.92      262  |   -0.87 2622 |   -0.05 1720 |   -1.42 1735 |  Drake
2358  Evan Ramsey               =  -0.92      134  |   -0.20 1896 |   -0.72 2495 |  -11.23 2572 |  Wofford
2359  Aiden Derkack             =  -0.93      259  |   -0.50 2242 |   -0.43 2182 |   +3.94 1206 |  Dayton
2360  Louis Bond                =  -0.93      300  |   +0.56 1048 |   -1.49 3045 |   -3.97 1964 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Amani Lyles               =  -0.93       95  |   -0.71 2460 |   -0.22 1920 |   +2.09 1396 |  Cincinnati
2362  Veniamin Abosi            =  -0.93      150  |   -1.85 3132 |   +0.91  603 |   -1.61 1755 |  UC Davis
2363  Etienne Strothers         =  -0.93      157  |   -0.91 2646 |   -0.03 1693 |  -13.47 2705 |  Hampton
2364  Derek Goodman             =  -0.94      212  |   +0.26 1369 |   -1.20 2884 |  -11.17 2564 |  Mercer
2365  Tamaje Izuagbe            =  -0.94      123  |   +0.13 1519 |   -1.07 2805 |   -2.95 1876 |  Purdue Fort Wayne
2366  Clem Edomwonyin           =  -0.94      125  |   -0.49 2234 |   -0.45 2211 |   -8.30 2337 |  Drexel
2367  Logan Rodriguez           =  -0.94       67  |   -1.91 3151 |   +0.96  559 |  -14.05 2743 |  Marist
2368  Justas Stonkus            =  -0.94      197  |   -0.19 1887 |   -0.75 2517 |   -5.25 2061 |  California Baptist
2369  Jacob Huggins             =  -0.95      143  |   -0.04 1700 |   -0.90 2649 |   -4.02 1967 |  Princeton
2370  EJ Mosley                 =  -0.95      188  |   -0.15 1834 |   -0.80 2561 |   -2.23 1822 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Izaiah Day                =  -0.95      101  |   +0.76  856 |   -1.71 3112 |  -16.83 2871 |  Morehead St.
2372  Tyler Thompson            =  -0.95      169  |   -0.93 2668 |   -0.02 1689 |  -11.20 2568 |  Montana
2373  Ethan Greenberg           =  -0.95      135  |   +0.39 1222 |   -1.34 2964 |   -8.33 2344 |  Air Force
2374  Zion Sensley              =  -0.95      285  |   -0.33 2053 |   -0.62 2390 |   +0.96 1505 |  LMU (CA)
2375  Davee Flowers             =  -0.96      144  |   +0.04 1614 |   -0.99 2737 |  -13.50 2706 |  Western Ill.
2376  Samu Adler                =  -0.96      166  |   -2.01 3175 |   +1.06  483 |   +4.35 1168 |  Butler
2377  William Kassi             =  -0.96      106  |   +0.53 1079 |   -1.48 3035 |  -22.25 3067 |  Oakland
2378  Patrick McDonough         =  -0.96       76  |   -0.48 2221 |   -0.48 2234 |   -8.48 2354 |  Army West Point
2379  Regimantas Ciunys         =  -0.96       70  |   -0.81 2561 |   -0.15 1828 |  -21.28 3032 |  UMBC
2380  AJ Dixon                  =  -0.96       69  |   -0.66 2407 |   -0.31 2026 |  -10.44 2509 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Ebo Wilson                =  -0.96       70  |   -0.72 2465 |   -0.24 1951 |  -23.00 3089 |  Jackson St.
2382  Davis Bynum               =  -0.97      113  |   -0.59 2335 |   -0.37 2121 |  -22.38 3074 |  Prairie View
2383  Thiago Sucatzky           =  -0.97      165  |   -0.04 1705 |   -0.92 2672 |  -19.73 2977 |  Stetson
2384  De'Undrae Perteete        =  -0.97      119  |   -1.58 3053 |   +0.61  885 |   -7.90 2308 |  UC Riverside
2385  Zach Howell               =  -0.97      221  |   +0.68  929 |   -1.65 3091 |   -2.04 1798 |  Bowling Green
2386  Max Iversen               =  -0.97      306  |   +0.79  835 |   -1.76 3131 |   -7.28 2243 |  North Dakota St.
2387  Corey Caulker             =  -0.98      197  |   -0.74 2481 |   -0.24 1938 |   -2.03 1797 |  FIU
2388  Jaevian Alston            =  -0.98       81  |   -0.65 2396 |   -0.33 2059 |  -15.76 2815 |  Coastal Carolina
2389  Junior Sileu              =  -0.98       78  |   -1.21 2864 |   +0.24 1336 |  -16.99 2881 |  Nicholls
2390  Zach Matulu               =  -0.98      177  |   -0.10 1776 |   -0.88 2624 |   -6.79 2200 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Adrian Petkovic           =  -0.98       80  |   -1.10 2790 |   +0.12 1509 |   -8.48 2353 |  Drexel
2392  Mac Wrecke                =  -0.98       81  |   -1.84 3131 |   +0.86  650 |  -15.99 2827 |  Green Bay
2393  Josh Smith                =  -0.98      120  |   -0.46 2197 |   -0.52 2285 |   -2.43 1836 |  Duquesne
2394  Isaiah Rogers             =  -0.99      129  |   -0.76 2505 |   -0.23 1927 |   +2.78 1322 |  Stanford
2395  Julius King, Jr.          =  -0.99       70  |   -0.11 1787 |   -0.87 2621 |  -14.38 2763 |  West Florida
2396  Isaiah Kerr               =  -0.99       73  |   +0.04 1612 |   -1.03 2771 |  -11.53 2592 |  Hawaii
2397  Elijah Hayeems            =  -0.99       86  |   -1.31 2913 |   +0.32 1244 |   -7.16 2232 |  Bryant
2398  Darius Kane               =  -1.00      155  |   -0.08 1745 |   -0.91 2665 |  -13.51 2708 |  N.C. Central
2399  Sentinel Moore            =  -1.00      152  |   -0.04 1703 |   -0.95 2704 |   -6.77 2198 |  Campbell
2400  Makai Kvamme              =  -1.00      292  |   +0.09 1555 |   -1.09 2815 |   -8.64 2374 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Keyshawn Mitchell         =  -1.00      235  |   -0.93 2666 |   -0.08 1757 |   -5.29 2065 |  Iona
2402  Caleb Walker              =  -1.00      266  |   +0.48 1123 |   -1.49 3041 |   -5.20 2056 |  Air Force
2403  Makhi Myles               =  -1.01       99  |   +0.55 1050 |   -1.56 3062 |  -20.88 3016 |  Stetson
2404  Jake Blackburn            =  -1.01      108  |   -0.58 2317 |   -0.43 2184 |   -6.73 2196 |  Binghamton
2405  Noah Amenhauser           =  -1.01      156  |   +0.29 1334 |   -1.30 2944 |   -9.31 2431 |  Long Beach St.
2406  Assane Mbaye              =  -1.01      107  |   -1.18 2845 |   +0.17 1435 |  -19.76 2978 |  Florida A&M
2407  JR Jacobs                 =  -1.01      241  |   -0.82 2566 |   -0.20 1890 |   -9.46 2442 |  FDU
2408  Ryan Bewley               =  -1.01      125  |   -0.71 2457 |   -0.30 2020 |  -14.36 2760 |  LIU
2409  Cameron Williams          =  -1.02       90  |   +0.21 1421 |   -1.23 2899 |  -11.10 2556 |  Kent St.
2410  Landyn Colyer             =  -1.02      169  |   -1.16 2835 |   +0.14 1470 |   -5.44 2084 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  AJ Patterson              =  -1.02      115  |   -0.39 2126 |   -0.63 2402 |  -10.21 2492 |  Air Force
2412  Makhai Valentine          =  -1.02      186  |   -0.88 2626 |   -0.14 1817 |   +5.17 1108 |  George Mason
2413  Ian Smikle                =  -1.02      116  |   +0.08 1569 |   -1.10 2826 |  -12.27 2627 |  UNI
2414  Lance Carr                =  -1.03      202  |   -1.39 2963 |   +0.36 1193 |  -18.37 2930 |  ULM
2415  Isaiah Brown              =  -1.03       90  |   +0.11 1543 |   -1.13 2840 |  -16.53 2853 |  North Florida
2416  T.J. Caldwell             =  -1.03      171  |   +0.27 1364 |   -1.29 2939 |   -2.40 1833 |  UAB
2417  Brandon Arnold            =  -1.03      113  |   -1.19 2857 |   +0.17 1437 |   -8.54 2362 |  Marist
2418  Ryder Bradley             =  -1.03      235  |   -0.16 1845 |   -0.87 2612 |  -17.98 2917 |  Oakland
2419  Hunter Te Ratana          =  -1.03      156  |   -1.05 2764 |   +0.02 1625 |  -16.94 2877 |  Mercyhurst
2420  Tate Laczkowski           =  -1.03      195  |   -0.53 2261 |   -0.50 2264 |   -7.59 2283 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Kellen Hampton            =  -1.03       81  |   -0.48 2216 |   -0.55 2327 |   -7.34 2250 |  Hawaii
2422  Abdoulaye Fall            =  -1.03      185  |   -1.85 3133 |   +0.81  694 |   -7.32 2248 |  UAlbany
2423  Jordan Cain               =  -1.03       95  |   -1.41 2976 |   +0.37 1174 |  -11.13 2559 |  Western Ill.
2424  Treysen Eaglestaff        =  -1.04      172  |   +0.44 1164 |   -1.48 3033 |   -6.07 2142 |  UC San Diego
2425  Cameron Wallace           =  -1.04      218  |   -0.13 1809 |   -0.90 2650 |   -5.62 2107 |  Southern Miss.
2426  Noah Otshudi              =  -1.04      307  |   -1.11 2795 |   +0.07 1569 |   +0.39 1566 |  Marshall
2427  Jeremiah Kwarteng         =  -1.04      162  |   -1.06 2765 |   +0.02 1635 |   -7.87 2307 |  Morgan St.
2428  Liam Koelsch              =  -1.04      111  |   -0.07 1736 |   -0.97 2715 |   -9.54 2449 |  Northeastern
2429  Dayan Nessah              =  -1.04      172  |   -1.01 2745 |   -0.03 1692 |   -2.06 1802 |  Loyola Chicago
2430  Macarhy Morris            =  -1.04      235  |   -0.32 2036 |   -0.72 2496 |  -11.34 2577 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Taj Glover                =  -1.04       69  |   -0.85 2599 |   -0.19 1885 |  -15.02 2786 |  Sacramento St.
2432  Zion Wilburn              =  -1.04       73  |   -0.31 2024 |   -0.73 2502 |   -4.94 2032 |  Georgia St.
2433  Elijah Perkins            =  -1.04      114  |   -1.18 2847 |   +0.14 1483 |  -12.56 2647 |  Saint Peter's
2434  Tom Beattie               =  -1.04      156  |   +0.51 1091 |   -1.56 3060 |   -5.29 2066 |  UC San Diego
2435  Mike Price                =  -1.05      267  |   +0.33 1296 |   -1.37 2988 |  -14.17 2749 |  Chicago St.
2436  U-Mier Graham             =  -1.05      251  |   -0.84 2584 |   -0.21 1911 |   -6.37 2164 |  UAlbany
2437  Daylon Dickerson          =  -1.05      174  |   -0.41 2139 |   -0.64 2412 |  -10.17 2490 |  West Florida
2438  Kam Sanders               =  -1.05      275  |   +0.73  881 |   -1.78 3137 |   -5.48 2091 |  Air Force
2439  Cam Gillus                =  -1.05      276  |   -1.61 3065 |   +0.56  943 |   -2.31 1827 |  Howard
2440  Tarris Bouie              =  -1.05      100  |   -0.78 2526 |   -0.27 1978 |   -2.02 1796 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Sebastian Hartmann        =  -1.05      166  |   -0.43 2167 |   -0.62 2392 |   -4.56 2004 |  Kansas City
2442  Mihailo Stijovic          =  -1.05       88  |   -1.43 2981 |   +0.38 1169 |  -21.83 3053 |  Florida A&M
2443  Peyton White              =  -1.05      172  |   -0.21 1911 |   -0.84 2593 |   +1.21 1482 |  Nevada
2444  Jaquan Johnson            =  -1.05      149  |   -0.44 2178 |   -0.61 2385 |   +2.71 1328 |  Iowa St.
2445  Brennan Miller            =  -1.05      174  |   -0.11 1779 |   -0.95 2697 |  -11.18 2566 |  SIUE
2446  Nedas Cholevinskas        =  -1.05       79  |   -0.57 2310 |   -0.48 2239 |  -11.87 2610 |  Quinnipiac
2447  Jayden Thomas             =  -1.05      121  |   +0.67  940 |   -1.72 3115 |  -17.81 2910 |  UIW
2448  DJ Daniel                 =  -1.06       91  |   -0.49 2237 |   -0.56 2336 |  -14.94 2785 |  Gardner-Webb
2449  Ore Odutayo               =  -1.06      260  |   -0.65 2400 |   -0.41 2162 |   -4.17 1979 |  Iona
2450  Jaylen Jones              =  -1.06      162  |   +0.32 1307 |   -1.38 2991 |  -14.38 2762 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Grant Chamberlain         =  -1.06       74  |   -0.09 1755 |   -0.97 2718 |  -24.67 3124 |  ULM
2452  Clayton Everett, Jr       =  -1.06       73  |   -0.62 2356 |   -0.44 2201 |  -14.29 2758 |  South Carolina St.
2453  Timeo Pons                =  -1.07      150  |   +0.34 1277 |   -1.41 3000 |   -7.59 2282 |  Abilene Christian
2454  Bryson Cokley             =  -1.07      218  |   +0.06 1595 |   -1.12 2835 |   -7.51 2274 |  Elon
2455  MJ Russell                =  -1.07      145  |   -0.69 2439 |   -0.38 2125 |   -4.74 2021 |  SFA
2456  Jael Martin               =  -1.07      167  |   -0.27 1986 |   -0.80 2557 |   -6.60 2182 |  CSUN
2457  Victor Yimga Moukouri     =  -1.07      101  |   -0.17 1860 |   -0.90 2652 |   -9.54 2450 |  Abilene Christian
2458  Lenni Kunzewitsch         =  -1.07      150  |   +1.07  600 |   -2.14 3198 |   -3.79 1950 |  South Alabama
2459  Caden Diggs               =  -1.07       99  |   -0.06 1722 |   -1.01 2762 |  -11.61 2599 |  Troy
2460  Casmir Chavis             =  -1.08      241  |   -1.43 2984 |   +0.36 1194 |   -2.18 1816 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Tyler McKinley            =  -1.08      100  |   -1.01 2742 |   -0.07 1743 |   -3.15 1897 |  Charlotte
2462  Josh Scott                =  -1.08      182  |   -0.76 2501 |   -0.32 2041 |  -11.88 2612 |  Lipscomb
2463  BB.WASHINGTON             =  -1.08       85  |   +0.37 1251 |   -1.45 3020 |   -9.56 2451 |  FGCU
2464  Cooper Kesler             =  -1.08      294  |   -0.56 2297 |   -0.52 2284 |   -5.43 2082 |  Lafayette
2465  Frank Oguche              =  -1.09      158  |   -0.05 1707 |   -1.04 2786 |   -2.32 1829 |  Charlotte
2466  Will Shortt               =  -1.09      144  |   -0.76 2510 |   -0.32 2044 |  -12.76 2660 |  Northern Ky.
2467  Ozgur Cengiz              =  -1.09      111  |   -0.58 2318 |   -0.51 2266 |   -5.40 2080 |  Stony Brook
2468  Jacob Hudson              =  -1.09       76  |   -1.33 2934 |   +0.24 1329 |  -28.56 3181 |  Gardner-Webb
2469  Darius Livingston         =  -1.09      257  |   -0.92 2654 |   -0.18 1868 |  -13.51 2707 |  Robert Morris
2470  Matt Mbole                =  -1.10       78  |   -1.14 2815 |   +0.04 1598 |   -5.65 2111 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Ziyade Ndancky            =  -1.10      186  |   -0.64 2387 |   -0.45 2213 |  -18.08 2922 |  ULM
2472  Aaron Womack III          =  -1.10      145  |   -0.83 2578 |   -0.27 1974 |  -16.60 2859 |  Milwaukee
2473  Jonny Jordan Jr.          =  -1.10      178  |   -0.96 2702 |   -0.14 1820 |  -11.47 2587 |  Omaha
2474  Leo Ricketts              =  -1.10      191  |   -0.56 2296 |   -0.54 2313 |  -15.04 2787 |  Loyola Maryland
2475  Cameron Brown             =  -1.10      104  |   -0.33 2055 |   -0.77 2530 |  -13.42 2702 |  Little Rock
2476  Danilo Jovanovich         =  -1.11      261  |   -0.11 1786 |   -0.99 2738 |  -15.14 2793 |  Milwaukee
2477  Mohamed Diakite           =  -1.11      221  |   +0.07 1579 |   -1.18 2872 |  -10.31 2498 |  East Texas A&M
2478  Abdou Khadre Kébé         =  -1.11      259  |   -0.76 2511 |   -0.35 2084 |   -9.28 2427 |  Mount St. Mary's
2479  Kevin de Kovachich        =  -1.11       82  |   -1.13 2810 |   +0.02 1634 |   -8.78 2386 |  Middle Tenn.
2480  Jahki Howard              =  -1.11      178  |   +0.66  941 |   -1.77 3133 |   -9.22 2422 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Gavin Edwards             =  -1.11       76  |   -0.37 2107 |   -0.74 2509 |  -24.91 3132 |  Wagner
2482  Jaylen Peterson           =  -1.11      226  |   -0.07 1739 |   -1.04 2785 |  -12.41 2639 |  Presbyterian
2483  SIMMMARTEN.SAADI          =  -1.12       93  |   +0.08 1563 |   -1.20 2882 |  -17.86 2912 |  Central Ark.
2484  Trevor Manhertz           =  -1.12      116  |   -0.17 1852 |   -0.95 2700 |   +6.72  998 |  Indiana
2485  Mason Nicholson           =  -1.12      101  |   -0.22 1925 |   -0.90 2643 |   -5.40 2079 |  Georgia St.
2486  Mikkel Tyne               =  -1.12      166  |   -0.44 2182 |   -0.67 2442 |  -10.49 2513 |  Buffalo
2487  Ismail Habib              =  -1.12      205  |   -0.42 2152 |   -0.70 2466 |  -13.53 2711 |  UIW
2488  Akira Jacobs              =  -1.12      191  |   +0.09 1557 |   -1.21 2891 |   -0.12 1621 |  Fordham
2489  Marcus Banks              =  -1.12      211  |   -0.45 2185 |   -0.68 2443 |   -6.00 2134 |  The Citadel
2490  Gage Howard               =  -1.12      123  |   -0.78 2529 |   -0.34 2078 |  -15.68 2809 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Lucas Lueth               =  -1.13      237  |   -0.48 2224 |   -0.64 2414 |   -3.68 1943 |  Penn
2492  Dylan Godfrey             =  -1.13      224  |   -0.24 1943 |   -0.89 2637 |   -4.55 2003 |  Binghamton
2493  Tiernan Stynes            =  -1.13      163  |   +0.24 1387 |   -1.37 2985 |   -3.19 1902 |  Cal St. Fullerton
2494  Samuele Miccoli           =  -1.13      270  |   -0.76 2503 |   -0.37 2113 |   -7.27 2241 |  Niagara
2495  Ahmad Henderson II        =  -1.13      155  |   -1.53 3027 |   +0.40 1136 |   -0.78 1683 |  UIC
2496  JT Rock                   =  -1.13       78  |   -0.51 2250 |   -0.62 2393 |  -13.72 2725 |  Kansas St.
2497  Caleb Zhu                 =  -1.13      132  |   -1.13 2814 |   +0.00 1653 |   -8.94 2401 |  Elon
2498  Will Fowler               =  -1.13      142  |   -1.38 2959 |   +0.24 1331 |  -12.67 2654 |  Canisius
2499  Kyler D'Augustino         =  -1.13       97  |   -1.12 2805 |   -0.02 1682 |   -6.46 2169 |  Ohio
2500  Ben Tweedy                =  -1.14      163  |   -1.00 2739 |   -0.13 1814 |  -12.52 2645 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Narit Chotikavanic        =  -1.14      172  |   -0.50 2240 |   -0.64 2411 |   -2.80 1864 |  SFA
2502  Alex Montes               =  -1.14       87  |   -1.00 2733 |   -0.14 1824 |  -16.99 2882 |  Florida A&M
2503  Owen Mackay               =  -1.14      224  |   -0.69 2436 |   -0.46 2217 |  -13.72 2726 |  Utah Tech
2504  DaJohn Craig              =  -1.15      109  |   -1.45 2991 |   +0.30 1263 |  -13.39 2696 |  Coastal Carolina
2505  Danny Young               =  -1.15      181  |   -1.01 2741 |   -0.14 1815 |   -9.32 2433 |  New Haven
2506  Ras Elijah Godbolt        =  -1.15      121  |   -1.17 2842 |   +0.02 1627 |  -14.19 2751 |  FDU
2507  Seth Hubbard              =  -1.15      186  |   -0.57 2307 |   -0.58 2353 |  -13.96 2738 |  Hampton
2508  Grant Gondrezick II       =  -1.15       68  |   -0.14 1825 |   -1.01 2759 |  -14.54 2769 |  Jacksonville St.
2509  Griffin Barrouk           =  -1.15      216  |   +1.34  432 |   -2.50 3236 |   -5.06 2046 |  Sacred Heart
2510  Alex Doyle                =  -1.16      132  |   -0.36 2097 |   -0.80 2552 |  -20.94 3020 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Christian Gibson          =  -1.16      221  |   +0.25 1377 |   -1.41 3001 |  -13.84 2732 |  Utah Tech
2512  Tucker Anderson           =  -1.16      112  |   -0.76 2502 |   -0.40 2145 |  -13.98 2741 |  Central Ark.
2513  Carson Schwieger          =  -1.16      158  |   -0.81 2559 |   -0.35 2090 |   -2.81 1866 |  Tulane
2514  All Wright                =  -1.16      265  |   -0.22 1924 |   -0.94 2691 |   +0.23 1580 |  LMU (CA)
2515  Semaj Carter              =  -1.17       74  |   -0.65 2401 |   -0.52 2277 |  -17.87 2913 |  Montana
2516  Carmelo Adkins            =  -1.17      270  |   -0.69 2440 |   -0.48 2232 |   -3.11 1893 |  Rice
2517  Alessio Calamita          =  -1.17      112  |   -0.76 2500 |   -0.41 2163 |   -7.51 2273 |  Indiana St.
2518  Taj Walters               =  -1.17      130  |   -0.14 1814 |   -1.03 2781 |  -11.32 2575 |  Little Rock
2519  Naas Cunningham           =  -1.17      222  |   -0.57 2300 |   -0.61 2377 |   -6.61 2183 |  Jacksonville St.
2520  Rich Barron               =  -1.18      107  |   -1.07 2773 |   -0.11 1786 |  -11.23 2571 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Brandon Stores Jr.        =  -1.18      229  |   -0.78 2531 |   -0.40 2147 |  -12.26 2626 |  NJIT
2522  Trey Moss                 =  -1.18      168  |   +0.05 1600 |   -1.23 2900 |   -5.97 2130 |  La Salle
2523  Wyatt Triestman           =  -1.18      121  |   -1.25 2880 |   +0.07 1570 |   -8.89 2397 |  Maine
2524  Samuel Shoptaw            =  -1.19      125  |   -0.65 2397 |   -0.54 2311 |   -4.76 2024 |  South Alabama
2525  Jordan Gabriel            =  -1.19      183  |   -0.82 2571 |   -0.37 2110 |   -5.24 2059 |  Marist
2526  Fidel Rotta               =  -1.19      203  |   -0.41 2143 |   -0.78 2541 |   -9.07 2413 |  Niagara
2527  Jahni Summers             =  -1.19      225  |   -0.29 2012 |   -0.90 2644 |   -3.86 1956 |  South Dakota
2528  Arop Arop                 =  -1.19       66  |   -0.20 1899 |   -0.99 2731 |  -17.92 2915 |  Nicholls
2529  Maurice Vassel            =  -1.19       82  |   -0.79 2541 |   -0.40 2146 |  -19.39 2965 |  N.C. Central
2530  Jeremiah Hammond          =  -1.19      168  |   +0.19 1458 |   -1.38 2992 |  -11.66 2603 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Dionjahe Thomas           =  -1.19       88  |   -0.61 2346 |   -0.58 2354 |  -16.78 2869 |  Northwestern St.
2532  TJ.COPE                   =  -1.19      146  |   -0.59 2332 |   -0.60 2372 |   -8.09 2318 |  Tarleton St.
2533  Nasir Whitlock            =  -1.19      180  |   -0.85 2593 |   -0.35 2087 |   +2.20 1379 |  Georgia Tech
2534  Ja'Caiden Cone            =  -1.19       74  |   -0.52 2255 |   -0.68 2447 |  -14.72 2775 |  South Carolina St.
2535  Christian Winborne        =  -1.20      181  |   -0.40 2134 |   -0.80 2554 |   -8.59 2371 |  Nicholls
2536  Jacoby Hill               =  -1.20      172  |   -1.19 2852 |   -0.01 1666 |   -0.23 1629 |  Kennesaw St.
2537  Nathan Kirk               =  -1.20      111  |   -0.09 1757 |   -1.11 2828 |   -6.87 2207 |  Iona
2538  KJ Garris Jr              =  -1.20      217  |   -0.63 2370 |   -0.57 2339 |  -14.53 2768 |  Robert Morris
2539  Tameron Ferguson          =  -1.20      269  |   -0.18 1870 |   -1.02 2768 |   +3.47 1249 |  Arkansas St.
2540  Jalyke Gaines-Wyatt       =  -1.20      335  |   -0.01 1664 |   -1.19 2876 |   -5.56 2099 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Julian Greer              =  -1.20       74  |   -0.57 2306 |   -0.63 2398 |  -32.43 3212 |  Southern U.
2542  Spence Sims               =  -1.20      279  |   +0.24 1394 |   -1.44 3016 |   -6.37 2166 |  Winthrop
2543  Collin Kuhl               =  -1.20      163  |   +0.55 1052 |   -1.75 3126 |  -20.78 3013 |  Stetson
2544  Iliam Fevry               =  -1.20      124  |   -0.40 2132 |   -0.80 2563 |   -6.05 2140 |  South Dakota
2545  Riley Fox                 =  -1.21      266  |   -0.75 2495 |   -0.46 2216 |   -5.97 2131 |  Yale
2546  Leo Beath                 =  -1.21      211  |   -0.06 1726 |   -1.15 2855 |   -5.14 2049 |  UC San Diego
2547  Ashton Walker             =  -1.21      198  |   -0.95 2695 |   -0.26 1969 |  -15.72 2813 |  Monmouth
2548  Dionte Neal               =  -1.21      214  |   -0.38 2115 |   -0.83 2582 |   -8.03 2314 |  UNC Greensboro
2549  DeVontes Cobbs            =  -1.21       80  |   -0.27 1991 |   -0.94 2686 |   -7.44 2264 |  Alabama A&M
2550  Dre Kindell               =  -1.21      252  |   -0.12 1788 |   -1.10 2822 |   -2.17 1815 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Ja'Corey Robinson         =  -1.22      160  |   -1.81 3123 |   +0.59  905 |   -9.88 2471 |  Radford
2552  Noah Shelby               =  -1.22      218  |   -0.18 1871 |   -1.03 2782 |   -3.23 1904 |  UT Arlington
2553  Che Brogan                =  -1.22       65  |   -0.69 2442 |   -0.52 2293 |  -11.16 2562 |  Ohio
2554  Mykolaus Ivanauskas       =  -1.22       89  |   -0.80 2544 |   -0.42 2176 |   -9.79 2461 |  NIU
2555  Uchenna Amene             =  -1.22       70  |   -0.94 2681 |   -0.28 1995 |  -14.33 2759 |  Central Mich.
2556  Stephen Osei              =  -1.22       87  |   -0.79 2539 |   -0.43 2187 |  -21.99 3060 |  Monmouth
2557  David Terrell Jr.         =  -1.22      174  |   -0.33 2051 |   -0.89 2638 |   +4.57 1148 |  SMU
2558  Jean Paul Ndong           =  -1.22      107  |   -1.08 2777 |   -0.15 1826 |  -15.28 2795 |  UMBC
2559  Antoine Almuttar          =  -1.23      179  |   -0.27 1983 |   -0.96 2708 |  -12.30 2628 |  Northwestern St.
2560  Mathok Majok              =  -1.23      104  |   -0.36 2094 |   -0.87 2620 |  -10.72 2535 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Steven Solano             =  -1.23       71  |   -0.84 2587 |   -0.39 2141 |  -16.84 2872 |  Delaware
2562  Daivion Traylor           =  -1.23      186  |   -0.33 2045 |   -0.90 2651 |  -11.63 2600 |  Western Ill.
2563  Dalen Davis               =  -1.23      133  |   -0.90 2634 |   -0.33 2065 |   -6.03 2138 |  Princeton
2564  Marcus Wilson             =  -1.23      162  |   -0.48 2225 |   -0.75 2515 |  -11.37 2579 |  Sacramento St.
2565  Ty Tabales                =  -1.23      163  |   -0.63 2375 |   -0.60 2369 |   -7.85 2304 |  Bryant
2566  Jordan Briggs             =  -1.23      162  |   -0.98 2715 |   -0.26 1964 |  -18.26 2924 |  Detroit Mercy
2567  Ashton Williamson         =  -1.24      108  |   -0.71 2454 |   -0.53 2298 |   -9.10 2415 |  Purdue Fort Wayne
2568  Darnez Slater             =  -1.24      100  |   -1.80 3121 |   +0.57  937 |  -11.54 2594 |  Montana St.
2569  Gavin Griffiths           =  -1.24      228  |   -0.35 2075 |   -0.89 2636 |   -4.71 2018 |  Temple
2570  Bryce Eaton               =  -1.24      233  |   -2.26 3205 |   +1.02  511 |  -10.57 2525 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Dalman Alexander          =  -1.24      173  |   -0.92 2663 |   -0.32 2036 |  -13.85 2734 |  Morehead St.
2572  Shia Francis              =  -1.24       76  |   +0.05 1604 |   -1.29 2935 |  -32.37 3210 |  Eastern Ill.
2573  Maguire Mitchell          =  -1.25      230  |   -1.50 3016 |   +0.26 1313 |   -4.17 1980 |  Indiana St.
2574  Hunter Vaughn             =  -1.25      173  |   -1.24 2874 |   -0.01 1663 |   -8.78 2389 |  Western Ill.
2575  Chris Lockett Jr.         =  -1.25      288  |   +0.09 1562 |   -1.33 2963 |   -5.25 2060 |  Jacksonville St.
2576  Aleksander Pachucki       =  -1.25      331  |   +0.06 1592 |   -1.30 2946 |  -14.88 2782 |  Bucknell
2577  Dylan Faulkner            =  -1.25      229  |   +0.62  985 |   -1.87 3150 |   -2.12 1809 |  Clemson
2578  Meechie White             =  -1.25      111  |   -0.86 2606 |   -0.39 2142 |   -7.55 2279 |  Indiana St.
2579  Mateo Esmeraldo           =  -1.25      328  |   -0.14 1817 |   -1.11 2831 |  -10.84 2540 |  Lipscomb
2580  Austin Goode              =  -1.25      140  |   -0.96 2708 |   -0.29 2000 |  -13.84 2731 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Miles Rose                =  -1.25      113  |   +1.21  518 |   -2.46 3231 |   -8.72 2382 |  UAlbany
2582  Lucas Scroggins           =  -1.25      140  |   -0.57 2312 |   -0.68 2448 |   -2.58 1850 |  UIC
2583  Joao Panzo                =  -1.26       86  |   -1.50 3015 |   +0.24 1328 |  -10.23 2495 |  VMI
2584  EJ Ryans                  =  -1.26      185  |   +0.29 1343 |   -1.55 3056 |   -2.94 1874 |  South Dakota St.
2585  Tyler Weaver              =  -1.26       87  |   -0.64 2393 |   -0.62 2388 |  -10.43 2508 |  Utah Valley
2586  Franck Emmou              =  -1.26      212  |   -0.95 2694 |   -0.31 2034 |   -3.90 1958 |  Tarleton St.
2587  Amir Taylor               =  -1.26      164  |   -0.94 2682 |   -0.32 2046 |   -3.45 1924 |  Kennesaw St.
2588  Elijah Kelly              =  -1.26      153  |   -1.47 3002 |   +0.21 1372 |   -6.30 2159 |  Longwood
2589  Keith McKnight            =  -1.27      258  |   -0.50 2241 |   -0.77 2527 |   -6.54 2177 |  Quinnipiac
2590  Isaiah Alexander          =  -1.27      195  |   -0.76 2507 |   -0.50 2263 |   -8.82 2394 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Amir Lindsey              =  -1.27      223  |   -1.06 2766 |   -0.21 1910 |   +0.53 1546 |  Fordham
2592  Davion Cunningham         =  -1.27      101  |   +0.08 1572 |   -1.35 2969 |  -15.73 2814 |  Morehead St.
2593  Doyel Cockrill III        =  -1.27      224  |   -0.90 2633 |   -0.38 2128 |  -10.15 2487 |  Nicholls
2594  Tim Walker                =  -1.28      187  |   -1.36 2956 |   +0.09 1542 |   -9.67 2454 |  New Haven
2595  Raphel Laurent            =  -1.28      191  |   -0.58 2325 |   -0.70 2460 |  -10.24 2496 |  Central Conn. St.
2596  Malek Archie              =  -1.28       95  |   -0.88 2625 |   -0.41 2161 |  -20.95 3021 |  Lindenwood
2597  DeAndre Williams          =  -1.29      294  |   -0.53 2264 |   -0.76 2523 |   -7.08 2224 |  Maine
2598  Carl Parrish              =  -1.30      225  |   +0.19 1459 |   -1.49 3040 |  -12.01 2619 |  Presbyterian
2599  Kole Grandison            =  -1.30       72  |   -0.09 1756 |   -1.21 2889 |   +3.63 1235 |  Texas St.
2600  Jack Whitbourn            =  -1.30      186  |   -0.53 2269 |   -0.77 2528 |   -1.56 1748 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Kaleb Siler               =  -1.30      157  |   -1.19 2858 |   -0.11 1788 |   -6.36 2163 |  Middle Tenn.
2602  Alex Bruskotter           =  -1.31      131  |   -1.33 2932 |   +0.03 1618 |  -16.55 2857 |  Cleveland St.
2603  Jozohn Price              =  -1.31       78  |   -0.43 2168 |   -0.88 2625 |  -20.89 3017 |  N.C. Central
2604  Anthony Finkley           =  -1.31      190  |   -0.53 2271 |   -0.78 2538 |   -5.66 2112 |  La Salle
2605  Always Wright             =  -1.31      103  |   +0.24 1392 |   -1.55 3058 |  -12.78 2662 |  UTRGV
2606  Jacob Hogarth             =  -1.31      104  |   -0.94 2683 |   -0.37 2120 |   -7.63 2287 |  James Madison
2607  Diego Roman               =  -1.31      182  |   -0.93 2669 |   -0.38 2136 |   -3.57 1932 |  South Alabama
2608  Ylan Esso Essis           =  -1.31      224  |   -0.75 2494 |   -0.56 2332 |   -3.44 1923 |  UC Davis
2609  Phoenix Gill              =  -1.31      156  |   -0.94 2689 |   -0.37 2115 |   -5.21 2058 |  Northwestern
2610  Eli Greenberg             =  -1.31      143  |   -1.33 2928 |   +0.01 1644 |  -19.06 2956 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Sidi Gueye                =  -1.31      111  |   +0.12 1530 |   -1.43 3012 |   -1.55 1747 |  Santa Clara
2612  Jerry Guerrero            =  -1.31      126  |   +0.32 1308 |   -1.63 3088 |  -15.55 2807 |  Canisius
2613  Kole Hanson               =  -1.32      194  |   -1.02 2747 |   -0.30 2016 |  -12.97 2675 |  Holy Cross
2614  Jaelon Germany            =  -1.32      243  |   -1.01 2746 |   -0.30 2018 |  -11.68 2607 |  Holy Cross
2615  Redd Thompson Jr.         =  -1.32      264  |   -0.37 2110 |   -0.95 2698 |   -9.41 2438 |  Mount St. Mary's
2616  Connor Sevilla            =  -1.32      187  |   -0.83 2583 |   -0.49 2251 |   -1.28 1723 |  UC Davis
2617  Seifeldin Hendawy         =  -1.32      226  |   -0.53 2262 |   -0.80 2555 |   -8.79 2390 |  Winthrop
2618  Alijah Curry              =  -1.33       66  |   -2.40 3220 |   +1.08  472 |  -18.56 2935 |  Jacksonville St.
2619  Mike Loughnane            =  -1.33      300  |   -0.02 1674 |   -1.31 2947 |   -5.06 2044 |  Northeastern
2620  Jerrell Barron Jr.        =  -1.33       71  |   -0.65 2405 |   -0.67 2437 |   -8.49 2355 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Jeremy Nyakundi           =  -1.33       75  |   -0.80 2542 |   -0.53 2305 |  -34.31 3219 |  Ark.-Pine Bluff
2622  Caleb Crawford            =  -1.34      151  |   -0.23 1937 |   -1.11 2830 |   -7.74 2297 |  Maine
2623  Sherman Weatherspoon IV   =  -1.34       90  |   -0.86 2608 |   -0.48 2241 |   -8.99 2403 |  Utah Valley
2624  Bobby Montgomery Jr.      =  -1.34      197  |   -1.49 3011 |   +0.15 1458 |   -6.89 2211 |  Binghamton
2625  Brandon Hardy             =  -1.34      253  |   -0.28 1996 |   -1.06 2800 |   -7.63 2286 |  Grambling
2626  Brian Amuneke             =  -1.34      228  |   +0.87  765 |   -2.22 3210 |   -6.53 2176 |  Fresno St.
2627  Kayden Fish               =  -1.34       78  |   -0.36 2099 |   -0.98 2726 |  -12.64 2652 |  Belmont
2628  Richie Rosa               =  -1.34      123  |   -1.48 3007 |   +0.14 1479 |  -19.82 2980 |  Rider
2629  Jayden Wright             =  -1.34      150  |   -1.00 2731 |   -0.35 2088 |  -23.42 3098 |  Eastern Ill.
2630  Trey Pettigrew            =  -1.35       88  |   -1.29 2898 |   -0.06 1739 |  -12.34 2631 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Delyle Williams           =  -1.35      156  |   -0.36 2087 |   -0.99 2734 |  -18.67 2939 |  Jackson St.
2632  Chris Walker              =  -1.35      217  |   -1.47 3003 |   +0.12 1507 |  -16.96 2879 |  Norfolk St.
2633  Ayuba Bryant Jr.          =  -1.35      198  |   -1.14 2817 |   -0.21 1906 |  -11.12 2558 |  North Florida
2634  Courtney Wallace          =  -1.35      215  |   -0.89 2630 |   -0.46 2221 |   -6.94 2215 |  Yale
2635  Andrin Njock              =  -1.35       70  |   -1.68 3087 |   +0.33 1239 |  -14.60 2771 |  App State
2636  Luke Flynn                =  -1.35      123  |   +0.07 1574 |   -1.43 3009 |  -18.31 2925 |  Wofford
2637  Trevion LaBeaux           =  -1.35      127  |   -0.54 2278 |   -0.81 2568 |   -7.86 2306 |  Western Ky.
2638  Isaiah Campbell-Finch     =  -1.36       98  |   -0.75 2488 |   -0.62 2389 |   -8.90 2398 |  Samford
2639  Lucas Sekasi              =  -1.37      276  |   -0.86 2605 |   -0.51 2271 |   -6.48 2171 |  Quinnipiac
2640  David Castillo            =  -1.37      225  |   -0.83 2577 |   -0.55 2318 |   +1.57 1440 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Darius Lopes              =  -1.37      230  |   -1.00 2732 |   -0.38 2127 |   -7.49 2270 |  Maine
2642  Miles Goodman             =  -1.38       87  |   -0.33 2044 |   -1.05 2790 |  -10.98 2545 |  UT Arlington
2643  Carson Vis                =  -1.38      285  |   -0.28 1998 |   -1.10 2818 |   -9.17 2419 |  UNI
2644  Declan Ryan               =  -1.38       73  |   -0.98 2717 |   -0.40 2155 |  -18.75 2945 |  Holy Cross
2645  Cal Furnish               =  -1.38      188  |   -0.35 2077 |   -1.03 2780 |   -8.45 2351 |  Oral Roberts
2646  Ky Pernell                =  -1.38       91  |   +0.10 1545 |   -1.49 3043 |   +4.52 1156 |  Texas St.
2647  Amare Hereford            =  -1.38      241  |   -0.06 1718 |   -1.32 2957 |  -15.71 2812 |  Milwaukee
2648  Andrej Acimovic           =  -1.38      136  |   -0.40 2136 |   -0.98 2723 |   -8.81 2392 |  Missouri St.
2649  Cameron Simpson           =  -1.38       91  |   -0.82 2565 |   -0.57 2337 |  -17.90 2914 |  Nicholls
2650  Trey Simmons              =  -1.38       90  |   -1.27 2892 |   -0.11 1789 |   -8.72 2381 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Josh Akpovwa              =  -1.39      106  |   -1.16 2836 |   -0.23 1930 |  -27.08 3167 |  Texas Southern
2652  Jayden Teat               =  -1.39      244  |   -0.35 2085 |   -1.03 2783 |  -11.09 2551 |  Le Moyne
2653  Vince Dawson III          =  -1.39      209  |   -0.02 1671 |   -1.37 2986 |  -13.40 2697 |  Morehead St.
2654  Levi Beckwith             =  -1.39      150  |   -0.91 2650 |   -0.48 2233 |  -22.39 3075 |  UMES
2655  Andre Wright Jr.          =  -1.39      254  |   -0.10 1774 |   -1.29 2933 |   -7.27 2240 |  Campbell
2656  Dylan Veillette           =  -1.39       67  |   -0.62 2357 |   -0.77 2535 |  -15.89 2822 |  Merrimack
2657  Ashton Williams           =  -1.40       66  |   -0.72 2470 |   -0.67 2434 |  -26.57 3161 |  Florida A&M
2658  Tyrese Lacey              =  -1.40      129  |   -0.33 2052 |   -1.06 2802 |  -11.41 2584 |  Little Rock
2659  Lukas Bojovic             =  -1.40       72  |   -1.78 3116 |   +0.39 1156 |   -5.01 2041 |  Wake Forest
2660  Leon Horner               =  -1.40      222  |   +0.63  978 |   -2.03 3184 |   -5.79 2118 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Bastien Rieber            =  -1.40      281  |   -0.26 1973 |   -1.14 2849 |   -8.54 2363 |  Niagara
2662  Elijah Crispin            =  -1.42      113  |   -1.83 3128 |   +0.41 1115 |  -16.12 2834 |  Bryant
2663  Reece Robinson            =  -1.43      160  |   -0.34 2069 |   -1.08 2811 |   -5.82 2120 |  North Texas
2664  JaJuan Nicholls           =  -1.43      171  |   -1.18 2846 |   -0.25 1953 |  -16.38 2845 |  Southern Utah
2665  Hayden Wood               =  -1.43      159  |   -0.40 2133 |   -1.03 2775 |  -13.47 2704 |  Jacksonville
2666  Isaiah Sullivan           =  -1.44      168  |   -0.07 1738 |   -1.36 2975 |   -8.12 2322 |  Delaware St.
2667  Seth Joba                 =  -1.44      148  |   +0.05 1602 |   -1.48 3037 |  -10.59 2527 |  Idaho
2668  Robert Hinton             =  -1.44      283  |   -0.57 2299 |   -0.87 2619 |  -10.87 2543 |  Harvard
2669  Mekhi Fitts               =  -1.44      221  |   -1.62 3068 |   +0.18 1413 |  -10.49 2514 |  Grambling
2670  Sublime Gbiegba           =  -1.44      128  |   +0.29 1345 |   -1.73 3120 |  -10.06 2480 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Dehrio McCaskill          =  -1.44      178  |   -0.65 2398 |   -0.80 2556 |  -12.70 2655 |  SIUE
2672  Anastasios Rozakeas       =  -1.45      115  |   -1.72 3099 |   +0.27 1296 |  -14.75 2776 |  Mount St. Mary's
2673  Travis Torain             =  -1.45      252  |   -0.04 1694 |   -1.41 3003 |  -10.61 2529 |  FDU
2674  Clayton Mpiana            =  -1.45      107  |   -0.43 2171 |   -1.02 2766 |  -17.58 2900 |  Montana
2675  Malachi Brown             =  -1.45      162  |   -0.92 2653 |   -0.53 2302 |  -12.84 2670 |  Western Caro.
2676  David Jevtic              =  -1.45      226  |   -0.27 1987 |   -1.18 2873 |  -11.08 2550 |  FDU
2677  Jaden Zimmerman           =  -1.45      118  |   -0.20 1893 |   -1.25 2912 |   -1.80 1776 |  Grand Canyon
2678  Jermaurhiyun Anderson     =  -1.45      102  |   -1.56 3044 |   +0.11 1519 |  -13.70 2723 |  UNC Asheville
2679  Clarence Payia            =  -1.45      105  |   -0.59 2333 |   -0.86 2608 |  -16.31 2843 |  Green Bay
2680  Shadrak Lasu              =  -1.45      146  |   -1.11 2794 |   -0.35 2089 |  -11.48 2590 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Erik Oliver-Bush          =  -1.46      200  |   -2.94 3242 |   +1.49  253 |   -4.22 1984 |  New Hampshire
2682  SAM.SIMMONS               =  -1.46       87  |   +0.01 1645 |   -1.47 3030 |  -10.55 2521 |  Richmond
2683  Daquan Davis              =  -1.46      317  |   -0.85 2600 |   -0.61 2382 |  -10.75 2537 |  LIU
2684  Daeshun Ruffin            =  -1.47      142  |   -1.71 3096 |   +0.25 1325 |  -24.85 3130 |  Jackson St.
2685  Justin Hinds              =  -1.47      121  |   -0.14 1821 |   -1.33 2959 |   -9.45 2439 |  Air Force
2686  Antonio Shannon           =  -1.47      196  |   -0.10 1771 |   -1.37 2983 |  -10.13 2484 |  Grambling
2687  Connor Dick               =  -1.48       78  |   -1.45 2990 |   -0.03 1700 |  -19.92 2986 |  Montana
2688  Latif Diouf               =  -1.48      150  |   -0.49 2229 |   -0.99 2739 |   -9.93 2474 |  Kent St.
2689  Tre Norman                =  -1.48      221  |   -0.12 1791 |   -1.36 2977 |  -16.87 2874 |  Milwaukee
2690  Dylan Rowe                =  -1.48      115  |   +0.11 1542 |   -1.59 3066 |  -10.16 2488 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Josiah Davis              =  -1.49      209  |   -1.09 2789 |   -0.39 2140 |   -7.50 2272 |  CSUN
2692  Duane Thompson            =  -1.49      235  |   -0.49 2233 |   -1.00 2741 |   -7.83 2302 |  Bryant
2693  Kevin Stubblefield Jr     =  -1.49      139  |   -1.04 2757 |   -0.45 2204 |   -8.90 2399 |  Missouri St.
2694  Cameron McNamee           =  -1.49      179  |   +0.11 1539 |   -1.60 3071 |   -8.09 2319 |  Dartmouth
2695  Spencer Elliott           =  -1.49       91  |   -0.88 2627 |   -0.61 2379 |   -6.70 2193 |  UNCW
2696  Dylan Sanders             =  -1.49      154  |   -0.29 2006 |   -1.20 2888 |  -18.86 2949 |  Southern Utah
2697  ArDarius Grayson          =  -1.49      188  |   +0.29 1347 |   -1.78 3136 |  -16.59 2858 |  Weber St.
2698  Xander Alarie             =  -1.50      130  |   -1.75 3107 |   +0.26 1316 |   -8.82 2393 |  Bradley
2699  Donovan Rakotonanahary    =  -1.50      164  |   -0.48 2226 |   -1.01 2760 |  -11.90 2615 |  Northern Ky.
2700  Kyle Grill                =  -1.50      141  |   -1.68 3089 |   +0.18 1410 |   -8.28 2334 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Nathan Amoran             =  -1.50      168  |   -1.29 2901 |   -0.21 1915 |  -13.61 2717 |  Idaho St.
2702  Bishop Boswell            =  -1.51      166  |   -1.34 2942 |   -0.16 1847 |   -3.17 1901 |  Maryland
2703  Bobby Crawford Jr         =  -1.51      125  |   -0.76 2506 |   -0.75 2512 |  -10.25 2497 |  UTRGV
2704  Hugo Tidare               =  -1.51      231  |   -0.14 1828 |   -1.36 2978 |  -12.58 2649 |  Lipscomb
2705  Jamil Miller              =  -1.51      247  |   -1.25 2879 |   -0.26 1963 |  -16.65 2861 |  Eastern Wash.
2706  N'famara Dabo             =  -1.51      278  |   -0.87 2616 |   -0.64 2409 |   -4.77 2025 |  Brown
2707  Atuka Bakhtadze           =  -1.51      127  |   -0.80 2548 |   -0.71 2481 |   -7.29 2245 |  Kansas City
2708  Zine Eddine Bedri         =  -1.51      111  |   -0.37 2109 |   -1.14 2850 |   -5.01 2040 |  San Jose St.
2709  Mazi Mosley               =  -1.51      241  |   -1.51 3020 |   -0.00 1656 |   -0.37 1643 |  LMU (CA)
2710  Trey Beamer               =  -1.51      238  |   -0.88 2624 |   -0.64 2405 |   -2.46 1840 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Gianni Cobb               =  -1.52      201  |   -1.71 3095 |   +0.19 1394 |  -12.14 2621 |  SIUE
2712  Taison Chatman            =  -1.52      144  |   -0.85 2597 |   -0.67 2440 |   -6.11 2146 |  Utah
2713  Donovan Hunter            =  -1.52      138  |   -0.82 2569 |   -0.70 2469 |  -17.43 2896 |  Southern Ind.
2714  Khalil Williams           =  -1.53      213  |   -0.60 2341 |   -0.92 2673 |  -11.48 2589 |  Le Moyne
2715  Josh Dixon                =  -1.53      158  |   +0.60 1000 |   -2.12 3196 |   -7.91 2309 |  Ga. Southern
2716  JJ Chaikovsky             =  -1.53       90  |   -0.86 2610 |   -0.67 2431 |  -14.60 2773 |  Long Beach St.
2717  Belal El Shakery          =  -1.53       98  |   -0.29 2009 |   -1.24 2905 |  -26.13 3154 |  Oakland
2718  Adam Tokpah               =  -1.53      148  |   -1.67 3085 |   +0.14 1478 |  -26.56 3160 |  Alcorn
2719  Vophcy Prophete           =  -1.53      136  |   -0.99 2724 |   -0.55 2316 |  -14.91 2783 |  FDU
2720  Ahmed Nedal Abdelrahman   =  -1.53      181  |   -0.21 1906 |   -1.33 2958 |  -21.44 3038 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  DeAndre Craig             =  -1.53      221  |   +0.12 1533 |   -1.65 3093 |   -3.36 1916 |  Purdue Fort Wayne
2722  Tyler Ringgold            =  -1.54      256  |   +0.06 1591 |   -1.59 3069 |   -3.44 1922 |  Tulane
2723  K'Jei Parker              =  -1.54      109  |   -1.74 3104 |   +0.20 1383 |  -13.44 2703 |  Ball St.
2724  Jordan Mathews            =  -1.54      127  |   -0.96 2704 |   -0.58 2351 |  -16.66 2863 |  Saint Peter's
2725  Max Gaspa                 =  -1.54      183  |   -1.22 2865 |   -0.32 2047 |   -7.66 2289 |  Bradley
2726  Sean Morgan               =  -1.54       96  |   -0.70 2446 |   -0.84 2594 |  -25.57 3143 |  Stetson
2727  Yoda Oke                  =  -1.55      160  |   +0.18 1479 |   -1.72 3116 |  -14.49 2766 |  Sam Houston
2728  Yohandry Ortiz            =  -1.55      115  |   -0.61 2345 |   -0.94 2688 |  -21.54 3042 |  LSU New Orleans
2729  Lyndell Buckingham Jr.    =  -1.55      101  |   -0.51 2248 |   -1.05 2787 |  -23.35 3096 |  Jacksonville
2730  EJ McQuillan              =  -1.55       75  |   -1.35 2947 |   -0.20 1895 |  -14.27 2756 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Angel Montas Jr.          =  -1.55      201  |   -0.16 1842 |   -1.40 2997 |   -8.78 2385 |  Toledo
2732  Oswin Erhunmwunse         =  -1.56      121  |   -0.80 2554 |   -0.75 2520 |   -2.56 1847 |  Creighton
2733  Josh Holloway             =  -1.56      107  |   -0.49 2236 |   -1.07 2803 |   -9.99 2476 |  Memphis
2734  Quincy Wadley             =  -1.57       78  |   -0.13 1810 |   -1.44 3013 |   -9.48 2445 |  Oklahoma
2735  Victor Ezeh               =  -1.57      181  |   -1.55 3041 |   -0.02 1684 |  -19.71 2975 |  UMES
2736  Riley Parker              =  -1.57      245  |   -0.38 2113 |   -1.19 2879 |   -7.98 2313 |  Portland
2737  Niko Abusara              =  -1.57      137  |   -0.26 1962 |   -1.32 2954 |  -11.01 2546 |  Dartmouth
2738  Tuscan Onuoha             =  -1.58       83  |   -1.43 2982 |   -0.15 1834 |  -26.41 3158 |  Florida A&M
2739  Mobi Ikegwuruka           =  -1.58      130  |   -0.68 2426 |   -0.90 2648 |  -12.31 2629 |  Troy
2740  Ace Meeks                 =  -1.58      104  |   -1.71 3094 |   +0.12 1504 |   -7.70 2294 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Greyson Uelmen            =  -1.59      269  |   +0.12 1537 |   -1.70 3109 |   -9.66 2453 |  UNI
2742  Jacob Daniels             =  -1.59      239  |   +0.01 1649 |   -1.59 3068 |   -9.00 2405 |  Wofford
2743  Marquintez Dixon          =  -1.59       91  |   -1.07 2772 |   -0.52 2286 |  -21.51 3041 |  Alabama St.
2744  Phillip Tillman           =  -1.59      269  |   -1.39 2968 |   -0.20 1898 |  -19.19 2960 |  ULM
2745  Justyn Fernandez          =  -1.59      166  |   -0.99 2729 |   -0.60 2370 |   -1.96 1789 |  UAB
2746  Dylan Warlick             =  -1.60      260  |   -0.68 2434 |   -0.91 2662 |  -16.12 2835 |  Weber St.
2747  Chase Rawlins             =  -1.60      203  |   -0.93 2664 |   -0.68 2444 |   -4.63 2011 |  UC Davis
2748  Will Harper III           =  -1.60       65  |   -1.40 2970 |   -0.20 1903 |  -13.61 2718 |  Richmond
2749  Iverson King              =  -1.61      122  |   -0.37 2106 |   -1.24 2902 |  -14.77 2777 |  Presbyterian
2750  Gavin Welch               =  -1.61      202  |   -0.72 2463 |   -0.89 2639 |  -25.27 3139 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  TRE.BLASSINGAME           =  -1.61      163  |   -0.74 2477 |   -0.87 2618 |  -10.51 2517 |  William & Mary
2752  Kade Sebastian            =  -1.61       93  |   -0.78 2533 |   -0.83 2579 |  -12.91 2673 |  American
2753  Christian Matos           =  -1.61      124  |   -0.27 1980 |   -1.35 2967 |   -8.14 2324 |  Chattanooga
2754  Joshua Ingram             =  -1.62      206  |   -0.30 2023 |   -1.31 2952 |   -6.92 2213 |  Lehigh
2755  Je'kel Cotton             =  -1.62       97  |   +0.16 1495 |   -1.78 3135 |  -22.57 3079 |  Detroit Mercy
2756  Ryan Abelman              =  -1.62      227  |   +0.65  945 |   -2.27 3217 |  -14.06 2744 |  Northern Ariz.
2757  Jaden Smith               =  -1.62       81  |   -0.92 2661 |   -0.70 2461 |  -23.61 3102 |  Ball St.
2758  Jalen Carruth             =  -1.62       75  |   +0.45 1161 |   -2.07 3189 |  -12.56 2646 |  Alabama A&M
2759  Cam Lowe                  =  -1.62      209  |   +0.80  822 |   -2.43 3228 |  -12.43 2640 |  Wofford
2760  Horace Simmons Jr.        =  -1.62       66  |   -1.12 2809 |   -0.50 2259 |  -25.63 3145 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Daniel Thomas             =  -1.63      255  |   -0.55 2291 |   -1.08 2807 |  -10.02 2478 |  UNC Asheville
2762  Hunter Adam               =  -1.63      276  |   -0.60 2340 |   -1.03 2777 |   -7.39 2258 |  Portland
2763  Christian Jones           =  -1.63      289  |   -0.36 2095 |   -1.27 2925 |   -3.06 1886 |  UMass Lowell
2764  Ashton Hardaway           =  -1.63       67  |   -1.31 2919 |   -0.32 2039 |  -26.23 3156 |  Coastal Carolina
2765  Alfred Worrell Jr.        =  -1.63      225  |   -1.36 2954 |   -0.27 1979 |   -8.34 2346 |  Morgan St.
2766  Max Ortega                =  -1.64       76  |   -1.31 2915 |   -0.32 2049 |  -25.10 3137 |  Loyola Maryland
2767  Omer Suljanovic           =  -1.64      108  |   -0.14 1813 |   -1.50 3048 |   -6.98 2218 |  UC Davis
2768  Chris Tshibola            =  -1.64      178  |   -1.39 2964 |   -0.25 1956 |   -7.44 2263 |  Lehigh
2769  Chip Brunt                =  -1.64       99  |   -1.38 2962 |   -0.25 1959 |  -23.74 3104 |  Jackson St.
2770  Magnus Entenmann          =  -1.64      162  |   -0.58 2319 |   -1.06 2797 |  -22.44 3076 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Damien King               =  -1.64      160  |   -1.24 2876 |   -0.40 2150 |  -15.44 2803 |  Le Moyne
2772  Trent Middleton Jr.       =  -1.64       78  |   -1.20 2861 |   -0.44 2197 |  -17.03 2885 |  Louisiana
2773  Treyvon Maddox            =  -1.65       96  |   -1.11 2802 |   -0.53 2299 |   -6.74 2197 |  UNCW
2774  Caleb Middleton           =  -1.65      125  |   -0.69 2443 |   -0.95 2701 |  -16.85 2873 |  Coastal Carolina
2775  Casey Jones               =  -1.65      105  |   -1.17 2841 |   -0.48 2238 |  -12.81 2667 |  Washington St.
2776  Andrew Hilman             =  -1.65      179  |   -0.77 2514 |   -0.88 2629 |   -4.57 2005 |  San Francisco
2777  Robert Cowherd            =  -1.65      142  |   -0.12 1800 |   -1.52 3054 |  -22.63 3080 |  ULM
2778  Oliver Sassella           =  -1.65       78  |   -1.32 2924 |   -0.33 2056 |  -15.30 2796 |  Iona
2779  KJ Greene                 =  -1.65      296  |   -0.35 2081 |   -1.30 2941 |   -3.14 1895 |  Tulane
2780  Anthony Igiede            =  -1.65      304  |   +0.18 1477 |   -1.83 3145 |   -6.85 2206 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Landren Blocker           =  -1.65       86  |   -0.87 2620 |   -0.78 2544 |  -23.03 3090 |  Southeast Mo. St.
2782  EJ Smith                  =  -1.65      109  |   +0.22 1412 |   -1.87 3153 |  -18.50 2934 |  Presbyterian
2783  Garrett Shoemaker         =  -1.66      162  |   +0.29 1342 |   -1.95 3170 |  -18.47 2933 |  Southeastern La.
2784  Ty Bevins                 =  -1.66      269  |   -0.06 1723 |   -1.59 3070 |  -16.67 2864 |  Rider
2785  Mike Williams             =  -1.66      244  |   -1.57 3048 |   -0.09 1769 |  -20.36 3001 |  Jackson St.
2786  DJ Dudley                 =  -1.66      167  |   -1.66 3081 |   +0.00 1654 |  -12.72 2656 |  New Mexico St.
2787  Chamberlain Burgess       =  -1.66      144  |   -1.28 2895 |   -0.38 2133 |  -15.87 2820 |  Weber St.
2788  Ladji Dembele             =  -1.66      146  |   -0.19 1888 |   -1.47 3031 |  -11.02 2547 |  Washington St.
2789  Keenan Garner             =  -1.67      198  |   +0.51 1092 |   -2.18 3206 |  -10.55 2520 |  Central Mich.
2790  Harrison Pickett          =  -1.67      121  |   -1.86 3138 |   +0.19 1398 |  -35.08 3224 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Bobby Cannon              =  -1.67      154  |   -1.33 2935 |   -0.34 2071 |  -27.77 3174 |  Alcorn
2792  Andrej Shoshkikj          =  -1.67      176  |   -0.53 2259 |   -1.15 2854 |   +2.30 1371 |  South Fla.
2793  Dylan Anderson            =  -1.67       90  |   -0.71 2459 |   -0.96 2713 |  -24.73 3126 |  Northern Ariz.
2794  Iker Garmendia            =  -1.68      128  |   -1.58 3054 |   -0.10 1777 |  -13.07 2681 |  Elon
2795  Alex Chaikin              =  -1.68      126  |   +1.30  460 |   -2.98 3247 |  -10.45 2510 |  UC San Diego
2796  Daniel Ntambwe            =  -1.68      129  |   -0.81 2560 |   -0.87 2613 |  -23.99 3108 |  Eastern Ill.
2797  Michael Collins           =  -1.68       94  |   -0.12 1792 |   -1.56 3061 |   -4.98 2034 |  Lamar University
2798  Miles Klapper             =  -1.68      200  |   -0.80 2550 |   -0.88 2628 |  -10.37 2502 |  Idaho
2799  Devon Malcolm             =  -1.68      124  |   -2.83 3238 |   +1.14  429 |  -11.33 2576 |  UC Riverside
2800  Miles Newton              =  -1.68       74  |   -0.99 2728 |   -0.69 2454 |  -12.74 2658 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Andre Ngomabie            =  -1.69       95  |   -0.44 2179 |   -1.24 2907 |  -14.79 2779 |  South Carolina St.
2802  Ollie Engen               =  -1.69      312  |   -1.14 2818 |   -0.54 2314 |   -5.38 2076 |  UAlbany
2803  Amont'e Allen-Johnson     =  -1.69      268  |   -0.54 2279 |   -1.14 2852 |   -9.06 2412 |  USC Upstate
2804  Marsai Mason              =  -1.69      168  |   -2.03 3177 |   +0.33 1225 |  -13.53 2709 |  Lindenwood
2805  Justin McCarter           =  -1.69      123  |   -0.78 2522 |   -0.92 2666 |  -13.36 2693 |  Eastern Ky.
2806  Christian Alston          =  -1.69      119  |   -0.43 2169 |   -1.26 2918 |  -19.86 2983 |  Tennessee St.
2807  Aaron Bliss               =  -1.69      102  |   -0.25 1959 |   -1.44 3017 |  -21.95 3057 |  Utah Tech
2808  Isaiah Dorceus            =  -1.69      102  |   -1.41 2977 |   -0.28 1992 |  -22.35 3071 |  Milwaukee
2809  Travelle Bryson           =  -1.70      113  |   -0.78 2525 |   -0.92 2668 |  -17.36 2894 |  Western Caro.
2810  Christian Barnes          =  -1.70       93  |   -1.34 2941 |   -0.35 2101 |  -17.66 2905 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  RChaun King               =  -1.70      129  |   -1.55 3039 |   -0.15 1838 |  -27.58 3173 |  Southern U.
2812  Martins Kilups            =  -1.71      105  |   -0.26 1967 |   -1.45 3019 |  -16.65 2862 |  Oral Roberts
2813  Vinny Sigona              =  -1.71      150  |   -0.91 2645 |   -0.80 2558 |  -18.03 2919 |  Canisius
2814  Ace Flagg                 =  -1.71      265  |   -1.35 2945 |   -0.36 2103 |   -8.45 2350 |  Maine
2815  Braden Housley            =  -1.71      180  |   -0.38 2122 |   -1.32 2956 |   -6.65 2189 |  Utah Valley
2816  Jamias Ferere             =  -1.71      141  |   +0.83  804 |   -2.54 3238 |  -18.71 2941 |  Gardner-Webb
2817  Lewis Walker              =  -1.72      135  |   +0.14 1512 |   -1.86 3148 |   -3.42 1921 |  UCF
2818  Wyatt Nausadis            =  -1.73      177  |   -1.65 3079 |   -0.08 1759 |   -7.72 2295 |  American
2819  Or Ashkenazi              =  -1.73       79  |   -0.25 1956 |   -1.48 3034 |  -26.80 3164 |  Lipscomb
2820  Tafara Gapare             =  -1.73      204  |   -1.90 3148 |   +0.17 1430 |  -21.22 3031 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  RJ Smith                  =  -1.73      131  |   -2.30 3209 |   +0.57  933 |  -11.19 2567 |  La Salle
2822  Carson Smith              =  -1.73       79  |   -0.08 1740 |   -1.65 3094 |  -21.97 3058 |  North Dakota St.
2823  Rokas Zilys               =  -1.73      160  |   -0.78 2523 |   -0.95 2703 |   -7.58 2281 |  VMI
2824  De'Vion Lavergne          =  -1.73      163  |   -1.54 3035 |   -0.19 1881 |  -14.24 2753 |  Louisiana
2825  Mason Abittan             =  -1.73      219  |   +0.21 1428 |   -1.95 3169 |  -15.27 2794 |  Weber St.
2826  RJ Taylor                 =  -1.73      180  |   -0.58 2326 |   -1.15 2857 |  -22.38 3072 |  Oakland
2827  Josh Ibukunoluwa          =  -1.74       99  |   -1.92 3154 |   +0.18 1409 |  -14.78 2778 |  Bradley
2828  Eli DeLaurier             =  -1.74      111  |   -0.35 2083 |   -1.38 2993 |   -9.77 2458 |  East Carolina
2829  Dan Civello               =  -1.74      111  |   -0.65 2399 |   -1.09 2814 |  -13.37 2694 |  Dartmouth
2830  Jayden Mott               =  -1.74      132  |   -1.16 2828 |   -0.58 2359 |  -15.94 2825 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  DeAndre Lewis             =  -1.74      111  |   -0.44 2174 |   -1.30 2945 |   -9.79 2460 |  Purdue Fort Wayne
2832  Josh Baldwin              =  -1.74      157  |   -0.67 2420 |   -1.07 2804 |  -11.93 2617 |  William & Mary
2833  Ethan Connery             =  -1.74      162  |   -0.14 1812 |   -1.61 3076 |  -11.23 2570 |  William & Mary
2834  Jalyn Patterson           =  -1.74      249  |   -1.62 3072 |   -0.12 1802 |   -9.46 2441 |  USC Upstate
2835  Jaiden Feroah             =  -1.74      217  |   -0.76 2512 |   -0.98 2724 |  -17.09 2887 |  Southern Utah
2836  Chris Komin               =  -1.75      242  |   +0.28 1348 |   -2.03 3185 |  -14.09 2745 |  Northern Ariz.
2837  Brady Loughlin            =  -1.75      270  |   -1.04 2754 |   -0.72 2486 |   -5.48 2090 |  Brown
2838  AJ Dent                   =  -1.75      248  |   -2.06 3181 |   +0.31 1258 |  -10.79 2538 |  Nicholls
2839  Mark Brown                =  -1.76      211  |   -0.43 2166 |   -1.33 2960 |  -16.69 2865 |  Utah Tech
2840  Ben Eisendrath            =  -1.76      259  |   -1.03 2752 |   -0.72 2498 |  -11.56 2595 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Mark Lavrenov             =  -1.76      192  |   -1.32 2920 |   -0.44 2200 |  -11.87 2611 |  New Mexico St.
2842  Darrion Baker             =  -1.76      133  |   -1.05 2761 |   -0.72 2491 |  -16.18 2840 |  SIUE
2843  Ezenwa Nwakamma           =  -1.77       93  |   -0.42 2160 |   -1.34 2966 |  -21.55 3043 |  LSU New Orleans
2844  Bobby Gardner             =  -1.77      250  |   -1.13 2812 |   -0.64 2404 |  -20.77 3012 |  UMES
2845  Dan Mukuna                =  -1.77      150  |   -1.55 3040 |   -0.22 1919 |  -17.05 2886 |  A&M-Corpus Christi
2846  Kobe Edwards              =  -1.77       82  |   -0.64 2386 |   -1.13 2843 |  -13.61 2716 |  Col. of Charleston
2847  Cameron Johnson           =  -1.78      223  |   -1.92 3153 |   +0.14 1480 |  -16.15 2836 |  Mercyhurst
2848  Deshawn Jean-Charles      =  -1.79      104  |   -0.77 2518 |   -1.01 2765 |  -15.96 2826 |  LIU
2849  Tycen McDaniels           =  -1.79      151  |   -0.95 2700 |   -0.83 2585 |   -7.26 2238 |  UT Arlington
2850  Shay Stephens             =  -1.79      197  |   -0.62 2355 |   -1.17 2865 |  -13.40 2698 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Cam Cole                  =  -1.79      209  |   -2.44 3221 |   +0.65  848 |  -13.35 2692 |  Navy
2852  Bradley Ballinger         =  -1.79       65  |   -0.48 2218 |   -1.31 2951 |  -24.41 3118 |  New Haven
2853  Zion Walker               =  -1.80       76  |   -0.55 2286 |   -1.25 2911 |  -20.25 3000 |  Radford
2854  Hunter Caldwell           =  -1.80      188  |   -0.80 2547 |   -1.01 2752 |  -14.25 2754 |  Northern Colo.
2855  Tayeshawn Cunningham-Pemb =  -1.81      198  |   -1.08 2778 |   -0.73 2499 |   -8.51 2358 |  Quinnipiac
2856  Darren Williams           =  -1.81      180  |   -1.29 2907 |   -0.51 2275 |   -9.78 2459 |  FGCU
2857  Rajan Roberts             =  -1.81      124  |   -0.64 2379 |   -1.17 2866 |   -6.25 2156 |  Valparaiso
2858  Jonas Zilinskas           =  -1.81      117  |   -0.43 2172 |   -1.37 2987 |  -12.66 2653 |  California Baptist
2859  Keith Richard             =  -1.81      190  |   -1.50 3017 |   -0.30 2019 |   -8.16 2326 |  Morgan St.
2860  Will Gerdes               =  -1.81      107  |   -0.79 2538 |   -1.02 2770 |  -17.62 2901 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Symon Ghai                =  -1.82       65  |   -0.90 2641 |   -0.91 2660 |  -19.30 2963 |  Northwestern
2862  Villiam Garcia Adsten     =  -1.82      152  |   -2.23 3200 |   +0.42 1112 |  -13.42 2700 |  Maine
2863  Jah'Likai King            =  -1.82      218  |   -0.08 1749 |   -1.74 3121 |   -9.01 2406 |  Little Rock
2864  Maleek Arington           =  -1.82      162  |   -0.98 2714 |   -0.84 2595 |   +0.06 1594 |  Seattle U
2865  Bryce James               =  -1.83       65  |   -0.40 2129 |   -1.43 3011 |   -2.67 1855 |  Arizona
2866  Grant Stubblefield        =  -1.83      229  |   -1.18 2848 |   -0.65 2421 |  -12.78 2661 |  Omaha
2867  Fazl Oshodi               =  -1.83      157  |   -0.97 2713 |   -0.86 2610 |   -5.57 2103 |  Marshall
2868  Terrence Hampton Jr.      =  -1.84      101  |   -0.64 2385 |   -1.20 2881 |  -21.85 3054 |  Alabama St.
2869  Anthony Breland           =  -1.84      112  |   -0.74 2486 |   -1.10 2821 |  -21.31 3034 |  Southern Utah
2870  Xavier Thomas             =  -1.84      211  |   -2.71 3235 |   +0.87  647 |  -13.79 2728 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Cornelius Robinson Jr.    =  -1.85      131  |   -1.15 2822 |   -0.70 2462 |  -19.17 2959 |  Hampton
2872  Kase Wynott               =  -1.85      201  |   -0.57 2301 |   -1.28 2930 |  -10.49 2515 |  Idaho
2873  Jalen Griffith            =  -1.85      140  |   -1.26 2883 |   -0.60 2365 |  -21.48 3039 |  Eastern Wash.
2874  Jaxson Fugate             =  -1.85       65  |   -0.89 2632 |   -0.96 2707 |  -17.74 2907 |  Southern Ill.
2875  Sean Blake                =  -1.85      176  |   -1.45 2994 |   -0.40 2158 |  -14.59 2770 |  Ball St.
2876  Tyler Jones               =  -1.85      316  |   -2.00 3170 |   +0.15 1465 |   -7.33 2249 |  UAlbany
2877  Delang Muon               =  -1.85      188  |   -1.05 2762 |   -0.81 2564 |   -2.35 1831 |  Arkansas St.
2878  Or Faran Frenkel          =  -1.85       66  |   -1.57 3050 |   -0.28 1996 |  -31.12 3199 |  Mercyhurst
2879  Cole Scherer              =  -1.85      195  |   -1.60 3060 |   -0.26 1967 |  -18.82 2946 |  Eastern Wash.
2880  Antoine Shannon           =  -1.85      128  |   -1.56 3043 |   -0.29 2009 |  -15.67 2808 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Parrish Edmond, Jr.       =  -1.86      128  |   -1.36 2953 |   -0.50 2256 |  -10.21 2491 |  Siena
2882  Eltramon Smith            =  -1.86      327  |   -0.50 2245 |   -1.36 2972 |   -5.28 2063 |  Ga. Southern
2883  Halon Rawlins             =  -1.86      179  |   -1.55 3038 |   -0.31 2031 |   -3.61 1934 |  Fairfield
2884  Cade Orness               =  -1.86      114  |   -1.36 2950 |   -0.50 2265 |  -17.57 2899 |  Mount St. Mary's
2885  Andrija Radojevic         =  -1.87       85  |   -0.42 2153 |   -1.45 3022 |  -17.45 2898 |  North Dakota
2886  Jaxon Olvera              =  -1.87      239  |   -0.50 2239 |   -1.37 2984 |   -8.52 2359 |  Portland
2887  Wilguens Junior Exacte    =  -1.87      239  |   -0.87 2615 |   -1.00 2749 |  -11.96 2618 |  Mount St. Mary's
2888  Aleksa Ristic             =  -1.87      119  |   -0.81 2562 |   -1.06 2796 |  -13.56 2712 |  Belmont
2889  Isaiah Vick               =  -1.88      163  |   -1.83 3130 |   -0.04 1712 |  -13.96 2739 |  Northwestern St.
2890  Dom Clay                  =  -1.88      137  |   -2.33 3213 |   +0.45 1070 |  -16.02 2831 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Keon Mitchell             =  -1.88      144  |   -1.16 2837 |   -0.72 2488 |  -21.91 3056 |  Norfolk St.
2892  Brock Scholl              =  -1.89       76  |   -1.29 2899 |   -0.60 2368 |  -24.70 3125 |  Omaha
2893  D'Andre Harrison          =  -1.89      157  |   -1.19 2855 |   -0.69 2456 |  -20.12 2993 |  Loyola Maryland
2894  Khalon Hudson             =  -1.89       76  |   -0.63 2368 |   -1.26 2915 |  -24.78 3127 |  Presbyterian
2895  Nehemiah Turner           =  -1.89       83  |   -1.22 2866 |   -0.67 2435 |  -23.62 3103 |  Jacksonville
2896  Quaran McPherson          =  -1.89      182  |   -1.04 2758 |   -0.85 2600 |  -18.95 2951 |  ULM
2897  Jayden Williams           =  -1.89      272  |   -1.34 2940 |   -0.55 2325 |  -16.90 2875 |  Bucknell
2898  Caleb McAbee              =  -1.90       84  |   -0.97 2712 |   -0.93 2680 |  -19.16 2958 |  Campbell
2899  Zavier Fitch              =  -1.90      137  |   -0.34 2068 |   -1.56 3063 |  -13.83 2730 |  UNC Greensboro
2900  Vasean Allette            =  -1.90      230  |   -1.29 2904 |   -0.62 2387 |  -14.12 2746 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Dennis Evans              =  -1.91      100  |   -1.15 2819 |   -0.76 2525 |   +0.22 1583 |  Oregon St.
2902  Chuck Hare                =  -1.91      151  |   -0.60 2337 |   -1.31 2948 |  -17.78 2908 |  Holy Cross
2903  Arman Madi                =  -1.91       85  |   -1.33 2929 |   -0.58 2358 |  -20.68 3010 |  Sacramento St.
2904  Greg Grays Jr.            =  -1.92      111  |   -0.94 2688 |   -0.98 2720 |  -23.60 3100 |  Detroit Mercy
2905  Coen Collier              =  -1.92      144  |   -1.90 3149 |   -0.02 1687 |  -12.84 2669 |  USC Upstate
2906  Quincy Allen              =  -1.92      174  |   -0.33 2054 |   -1.59 3067 |  -19.43 2968 |  Southeastern La.
2907  Camaren Sparrow           =  -1.92      215  |   -2.01 3174 |   +0.09 1545 |  -21.72 3049 |  Coppin St.
2908  Paul McMillan IV          =  -1.93      161  |   -0.94 2684 |   -0.99 2730 |  -18.32 2926 |  Alabama St.
2909  Guzman Vasilic            =  -1.93      178  |   -0.17 1856 |   -1.76 3130 |  -15.08 2788 |  Cal Poly
2910  CJ Geathers               =  -1.93      120  |   +0.96  694 |   -2.89 3244 |   -5.73 2116 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Kevin McCarthy            =  -1.93      161  |   -0.72 2467 |   -1.21 2890 |  -15.11 2792 |  Army West Point
2912  Jakai Sanders             =  -1.93      169  |   -1.23 2869 |   -0.71 2474 |  -19.62 2970 |  Monmouth
2913  Kieran Mullen             =  -1.93      114  |   -1.89 3144 |   -0.04 1715 |   -6.67 2191 |  Fla. Atlantic
2914  John Awoke                =  -1.93      155  |   -0.11 1782 |   -1.82 3143 |  -11.32 2574 |  Morgan St.
2915  Isaac Palmer              =  -1.94       79  |   -0.98 2716 |   -0.96 2709 |  -25.76 3148 |  Idaho St.
2916  Ryan Archey               =  -1.94       90  |   -0.45 2188 |   -1.49 3044 |  -22.29 3070 |  N.C. Central
2917  Kobe Butler               =  -1.94       76  |   -0.82 2573 |   -1.11 2833 |  -29.33 3186 |  Jackson St.
2918  Cayden Ward               =  -1.94      153  |   -0.83 2582 |   -1.11 2829 |  -16.96 2878 |  Cal Poly
2919  Emil Skytta               =  -1.94      126  |   -1.36 2955 |   -0.58 2350 |  -14.60 2772 |  Portland St.
2920  Aaron Davis               =  -1.94      111  |   -2.00 3169 |   +0.05 1586 |  -22.01 3061 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Kaden Brown               =  -1.94      231  |   -2.31 3210 |   +0.37 1181 |  -12.80 2665 |  Southern Ind.
2922  DJ Davis                  =  -1.94      153  |   -0.99 2726 |   -0.95 2702 |  -23.33 3095 |  Jackson St.
2923  KJ Tenner                 =  -1.94      250  |   -0.64 2381 |   -1.31 2949 |   -4.00 1965 |  UTSA
2924  Shaedon Simpson           =  -1.95       98  |   -1.05 2763 |   -0.90 2646 |  -19.95 2987 |  Saint Peter's
2925  Daveyon Lydner            =  -1.95       95  |   -0.96 2707 |   -0.99 2732 |  -25.80 3149 |  Coppin St.
2926  Omer Hamama               =  -1.95      102  |   -0.97 2709 |   -0.99 2729 |  -16.01 2829 |  Eastern Ky.
2927  Gideon Ekukwai            =  -1.95      124  |   -1.08 2784 |   -0.87 2617 |  -13.58 2714 |  Delaware St.
2928  Chris Eagan               =  -1.95       65  |   -1.00 2730 |   -0.96 2710 |  -19.64 2972 |  American
2929  Carter Evanson            =  -1.95      207  |   -0.68 2423 |   -1.28 2928 |   -6.88 2209 |  North Dakota
2930  Isaac Johnson             =  -1.96      119  |   -1.62 3069 |   -0.34 2067 |  -15.89 2821 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Collin Tanner             =  -1.97       89  |   -1.17 2840 |   -0.80 2560 |  -12.74 2657 |  Richmond
2932  Noah Collier              =  -1.97      195  |   -0.61 2349 |   -1.36 2974 |   -6.89 2210 |  La Salle
2933  Max Frazier               =  -1.97      197  |   -1.81 3126 |   -0.16 1846 |  -17.00 2884 |  Hampton
2934  Arius Alijosius           =  -1.98      213  |   -1.96 3161 |   -0.01 1671 |  -13.86 2735 |  Holy Cross
2935  Baasil Saunders           =  -1.98      171  |   -2.24 3201 |   +0.27 1310 |  -23.89 3107 |  Coppin St.
2936  David Burnett             =  -1.98      249  |   -0.92 2658 |   -1.06 2799 |  -12.38 2634 |  Navy
2937  Jalen Calloway            =  -1.99      162  |   -0.29 2003 |   -1.71 3111 |  -26.60 3162 |  Eastern Ill.
2938  Rayzhon Bergersen         =  -1.99      140  |   -1.44 2987 |   -0.55 2326 |   -1.80 1777 |  Boise St.
2939  Jonathan Noudjihidi       =  -1.99       72  |   -1.57 3052 |   -0.42 2172 |  -24.92 3133 |  Saint Peter's
2940  Roderick Williams Jr      =  -2.00      107  |   -0.59 2329 |   -1.42 3006 |  -13.26 2689 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Justin Jones              =  -2.01      195  |   -2.34 3215 |   +0.34 1221 |  -20.10 2992 |  Norfolk St.
2942  Keziah Ekissi             =  -2.01      170  |   -0.53 2260 |   -1.48 3038 |   -8.67 2376 |  CSUN
2943  Truman Byrne              =  -2.02      191  |   -0.54 2275 |   -1.48 3032 |  -18.35 2927 |  Lipscomb
2944  Jack Sullivan             =  -2.02      218  |   -1.08 2782 |   -0.93 2685 |   -9.82 2466 |  Yale
2945  Yesan Warren              =  -2.02      106  |   -1.57 3051 |   -0.45 2208 |  -19.23 2961 |  Southern Ind.
2946  Jamai Felt                =  -2.02       85  |   -0.93 2671 |   -1.10 2817 |  -18.04 2921 |  Little Rock
2947  Isaiah Griffin            =  -2.03      255  |   -1.40 2973 |   -0.62 2391 |  -20.52 3005 |  UMES
2948  Thomas Duchamp            =  -2.03      165  |   -1.32 2927 |   -0.70 2467 |  -15.53 2806 |  East Texas A&M
2949  Drey Carter               =  -2.03      122  |   -0.12 1793 |   -1.91 3156 |  -21.32 3036 |  North Ala.
2950  Ethan Blackmon            =  -2.03       88  |   -1.49 3013 |   -0.54 2310 |  -17.66 2903 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Rich Brisco               =  -2.03      252  |   -1.19 2854 |   -0.84 2591 |  -18.39 2932 |  Rider
2952  Reece Hagy                =  -2.04       84  |   -1.11 2798 |   -0.93 2676 |  -16.23 2842 |  IU Indy
2953  Xander Wedlow             =  -2.04      103  |   -1.53 3026 |   -0.52 2280 |  -25.75 3146 |  Texas Southern
2954  Zion Pipkin               =  -2.05      156  |   -1.53 3029 |   -0.52 2291 |  -16.38 2846 |  Sam Houston
2955  Luca Soroa Schaller       =  -2.06      315  |   -0.45 2184 |   -1.62 3082 |  -16.52 2851 |  Bucknell
2956  Darrae Goodwin            =  -2.06      212  |   -1.28 2896 |   -0.78 2543 |  -17.93 2916 |  UIW
2957  Dante Kearse              =  -2.07      160  |   +0.02 1629 |   -2.09 3193 |  -17.65 2902 |  Queens (NC)
2958  James Evans Jr.           =  -2.07       91  |   -1.94 3158 |   -0.13 1811 |  -16.53 2852 |  UC Riverside
2959  Fontaine Williams, Jr.    =  -2.07      200  |   -0.93 2672 |   -1.14 2851 |  -16.22 2841 |  Southeast Mo. St.
2960  Dramane Camara            =  -2.07      182  |   -1.11 2801 |   -0.96 2711 |  -19.84 2982 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Jayden Joseph             =  -2.08      132  |   -1.33 2933 |   -0.74 2508 |  -23.60 3101 |  Florida A&M
2962  Chris Arias               =  -2.08      217  |   -0.14 1824 |   -1.94 3163 |  -11.45 2586 |  Wofford
2963  Ahmad Torrence            =  -2.08       95  |   -2.01 3176 |   -0.07 1745 |  -25.58 3144 |  Norfolk St.
2964  Khayri Dunn               =  -2.08      171  |   +0.00 1654 |   -2.08 3192 |  -15.42 2800 |  UNC Asheville
2965  Emmett Marquardt          =  -2.08      229  |   -1.45 2997 |   -0.63 2401 |  -18.38 2931 |  Eastern Wash.
2966  Ryan Williams             =  -2.09       88  |   -0.70 2447 |   -1.39 2995 |  -20.14 2996 |  Northeastern
2967  Tanner Thomas             =  -2.09      213  |   -1.13 2811 |   -0.96 2706 |  -12.39 2637 |  Hofstra
2968  Logan Threatt             =  -2.09       96  |   -0.99 2727 |   -1.10 2823 |  -21.70 3047 |  Denver
2969  Deandre Jones             =  -2.09      118  |   -1.75 3106 |   -0.34 2077 |  -22.68 3083 |  Cleveland St.
2970  Trey Simpson              =  -2.10      104  |   -1.74 3101 |   -0.36 2109 |  -14.51 2767 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Kyrell Shaw               =  -2.10      105  |   -0.90 2636 |   -1.20 2887 |  -22.49 3077 |  Morehead St.
2972  Campbell Blogg            =  -2.10       75  |   -2.22 3199 |   +0.12 1514 |  -28.02 3176 |  Northern Colo.
2973  Ewan Steele               =  -2.11      109  |   -2.07 3183 |   -0.04 1705 |  -27.01 3166 |  Stonehill
2974  Raysean Johnson           =  -2.11      142  |   -1.34 2936 |   -0.77 2531 |  -18.72 2942 |  FDU
2975  Jaden Schutt              =  -2.11      286  |   -1.02 2748 |   -1.09 2812 |   -8.78 2387 |  Kansas St.
2976  Chol Machot               =  -2.11       98  |   -1.29 2902 |   -0.83 2578 |   -7.39 2257 |  Georgetown
2977  Maxime Carrio             =  -2.11       82  |   -1.08 2783 |   -1.03 2776 |  -22.27 3068 |  East Texas A&M
2978  Xavier Abreu              =  -2.11      156  |   -0.42 2150 |   -1.70 3108 |   -6.67 2192 |  Col. of Charleston
2979  Matar Diop                =  -2.11       74  |   -1.34 2939 |   -0.77 2537 |  -29.82 3188 |  Lindenwood
2980  Andrew Austin             =  -2.12       66  |   -1.88 3143 |   -0.24 1944 |  -38.42 3237 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Jeromy Davis              =  -2.13      189  |   -0.69 2438 |   -1.44 3015 |   -9.53 2448 |  Ga. Southern
2982  Cortez Graham-Howard      =  -2.13       95  |   -0.76 2513 |   -1.37 2980 |  -25.75 3147 |  North Ala.
2983  Anthony Arrington, Jr.    =  -2.14      213  |   -0.92 2651 |   -1.22 2893 |  -13.18 2684 |  Mount St. Mary's
2984  Josh Townley-Thomas       =  -2.14      126  |   -1.29 2908 |   -0.85 2597 |  -13.25 2688 |  South Dakota
2985  Nasir Muhammad            =  -2.14      180  |   -1.78 3114 |   -0.36 2107 |   -8.92 2400 |  Delaware St.
2986  Papa Kounta               =  -2.15       78  |   -0.67 2418 |   -1.48 3036 |  -21.00 3024 |  UAlbany
2987  Drew Fuquay               =  -2.15      116  |   -1.64 3077 |   -0.51 2273 |  -21.43 3037 |  Coastal Carolina
2988  Shelton Henton            =  -2.15      152  |   -0.87 2621 |   -1.28 2931 |  -10.52 2519 |  Lafayette
2989  Jake Lemelman             =  -2.16      262  |   -1.21 2863 |   -0.94 2695 |  -16.98 2880 |  Mercyhurst
2990  Kam Wylie                 =  -2.16       93  |   -1.19 2853 |   -0.97 2717 |  -27.49 3171 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Jaden Vance               =  -2.16       91  |   -0.12 1795 |   -2.04 3186 |  -16.75 2868 |  UC San Diego
2992  Cole Edelen               =  -2.16      125  |   -1.97 3163 |   -0.19 1878 |   -7.02 2220 |  Fairfield
2993  Myles Parker              =  -2.16      132  |   -2.26 3204 |   +0.09 1535 |  -11.76 2609 |  Marist
2994  Johann Pautsch            =  -2.17      107  |   -1.31 2911 |   -0.86 2607 |  -21.59 3044 |  Southern Ind.
2995  Jaylin Payne              =  -2.17       89  |   -1.45 2996 |   -0.72 2494 |  -13.03 2679 |  FIU
2996  Jovan Ristic              =  -2.18      212  |   -1.36 2948 |   -0.82 2573 |  -16.01 2830 |  UMBC
2997  Dywane Chess              =  -2.18      233  |   -1.11 2799 |   -1.07 2806 |   -8.09 2320 |  Marist
2998  Daniel Johnson            =  -2.18      175  |   -0.47 2203 |   -1.71 3113 |  -19.14 2957 |  Bethune-Cookman
2999  Hussain Williams          =  -2.18      116  |   -1.60 3063 |   -0.58 2349 |  -25.86 3151 |  Coppin St.
3000  Eddie Placer              =  -2.18      189  |   -0.85 2602 |   -1.33 2962 |  -13.66 2721 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Luke Kearney              =  -2.19      143  |   -0.47 2206 |   -1.72 3114 |  -16.46 2848 |  Portland St.
3002  Ryan Pettis               =  -2.19      119  |   -1.68 3090 |   -0.51 2267 |  -29.20 3185 |  Wagner
3003  Kedrick Osby              =  -2.19      162  |   -1.34 2938 |   -0.85 2601 |  -19.73 2976 |  LSU New Orleans
3004  Anton Safin               =  -2.20       77  |   -0.75 2491 |   -1.45 3024 |  -21.31 3035 |  California Baptist
3005  Parby Kabamba             =  -2.21       85  |   -1.15 2821 |   -1.06 2794 |  -18.85 2948 |  Radford
3006  Ace Valentine             =  -2.21      196  |   -0.76 2504 |   -1.45 3018 |  -18.57 2936 |  Robert Morris
3007  Petar Ivancic             =  -2.21      103  |   -1.72 3097 |   -0.50 2257 |  -10.14 2486 |  CSU Bakersfield
3008  Rontavious Blackshear     =  -2.22      103  |   -1.18 2851 |   -1.03 2778 |  -20.55 3006 |  Niagara
3009  Abdullah Amzil            =  -2.22      130  |   -1.49 3010 |   -0.73 2500 |  -21.81 3052 |  Loyola Maryland
3010  Mekhi Connor              =  -2.24      149  |   -1.80 3119 |   -0.45 2203 |  -20.13 2994 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Andrew Nagy               =  -2.24      191  |   -1.08 2776 |   -1.17 2862 |  -14.37 2761 |  North Dakota St.
3012  Aris Rodriguez            =  -2.26      159  |   -1.47 3004 |   -0.78 2546 |  -20.41 3003 |  Utah Tech
3013  Elijah Mitchell           =  -2.26      197  |   -1.75 3105 |   -0.51 2274 |  -24.82 3128 |  Prairie View
3014  Seth Brown                =  -2.26      180  |   -1.52 3022 |   -0.75 2513 |  -20.16 2997 |  Gardner-Webb
3015  Mason Porter-Brown        =  -2.26      131  |   -1.41 2978 |   -0.85 2598 |   -9.16 2418 |  Fla. Atlantic
3016  Yanis Ndjonga             =  -2.27      175  |   -1.32 2926 |   -0.94 2692 |  -18.96 2952 |  Southeastern La.
3017  Jon Carroll               =  -2.27      213  |   -1.18 2844 |   -1.10 2819 |   -6.29 2158 |  Drake
3018  Sean Griffin              =  -2.29      116  |   -1.85 3135 |   -0.44 2196 |  -20.68 3011 |  Navy
3019  Caleb Cameron             =  -2.29      218  |   -0.33 2047 |   -1.96 3174 |  -26.44 3159 |  Mississippi Val.
3020  Jordan Pennick            =  -2.29      243  |   -1.16 2832 |   -1.13 2844 |  -10.72 2534 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Sayed Sayed               =  -2.29      141  |   -2.60 3228 |   +0.30 1262 |  -24.66 3123 |  Texas Southern
3022  Rob Diaz III              =  -2.30      267  |   -0.26 1963 |   -2.04 3187 |  -11.89 2613 |  North Dakota St.
3023  Aaron Powell              =  -2.30      157  |   -1.61 3066 |   -0.69 2453 |  -19.42 2967 |  Weber St.
3024  Pearse McGuinn            =  -2.30      105  |   -0.16 1841 |   -2.15 3200 |  -25.84 3150 |  Stonehill
3025  Mike James                =  -2.31      121  |   -0.85 2594 |   -1.46 3028 |  -25.00 3134 |  Alabama St.
3026  Ty Francis                =  -2.33      252  |   -2.20 3194 |   -0.13 1809 |  -12.98 2677 |  Le Moyne
3027  Saxby Sunderland          =  -2.33      194  |   -1.27 2888 |   -1.06 2798 |  -27.98 3175 |  Alcorn
3028  Camden Thompson           =  -2.33      212  |   -0.58 2314 |   -1.75 3124 |  -22.66 3081 |  Oakland
3029  Makoi Mabor Makoi         =  -2.33      187  |   -1.30 2909 |   -1.03 2772 |  -16.05 2833 |  Mercer
3030  John St. Germain III      =  -2.34      131  |   -2.29 3208 |   -0.05 1728 |  -20.61 3007 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Jess Esso Essis           =  -2.34      185  |   -1.83 3127 |   -0.51 2272 |  -15.78 2817 |  Cal Poly
3032  Kendall Blue              =  -2.34      146  |   -0.67 2417 |   -1.67 3102 |   -8.97 2402 |  St. Thomas (MN)
3033  Zach Kraft                =  -2.34      194  |   -0.74 2485 |   -1.60 3073 |   -8.78 2388 |  North Dakota
3034  Julius Gizzi              =  -2.35      149  |   -0.54 2276 |   -1.81 3142 |  -19.79 2979 |  Bellarmine
3035  Jacob Wassler             =  -2.35      217  |   -0.68 2425 |   -1.67 3100 |  -15.78 2818 |  Bellarmine
3036  Alan Gballou              =  -2.35       64  |   -1.16 2831 |   -1.19 2877 |  -34.61 3222 |  Eastern Wash.
3037  Cam Amboree               =  -2.35      101  |   -1.09 2788 |   -1.26 2917 |  -36.40 3229 |  Southern U.
3038  Derrian Ford              =  -2.36      229  |   -0.58 2313 |   -1.79 3139 |   -8.20 2329 |  Temple
3039  Jaden Ellis               =  -2.37      116  |   -1.45 2992 |   -0.93 2678 |  -17.26 2892 |  Army West Point
3040  Titas Sargiunas           =  -2.37      283  |   -1.15 2824 |   -1.22 2894 |  -12.97 2674 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jayden Kelsey             =  -2.38      156  |   -1.21 2862 |   -1.17 2863 |  -11.90 2614 |  Binghamton
3042  London Maiden             =  -2.38      194  |   -1.72 3098 |   -0.66 2425 |  -21.15 3028 |  Detroit Mercy
3043  Kenneth Chime             =  -2.38      206  |   -0.45 2190 |   -1.93 3162 |  -16.54 2856 |  West Ga.
3044  Deven Bates               =  -2.39       92  |   -1.16 2830 |   -1.23 2897 |  -19.00 2953 |  Louisiana Tech
3045  Nasir Washington          =  -2.39       67  |   -1.37 2957 |   -1.03 2773 |  -38.79 3238 |  Rider
3046  Brett Wright              =  -2.40      146  |   -0.63 2371 |   -1.77 3134 |  -15.43 2801 |  Long Beach St.
3047  Joel Cwik                 =  -2.41      116  |   -1.77 3111 |   -0.64 2406 |  -23.07 3091 |  Winthrop
3048  Geoff Sprouse             =  -2.41      238  |   -1.36 2951 |   -1.06 2793 |  -17.84 2911 |  Mercyhurst
3049  Ethan Duncan              =  -2.42      168  |   -1.53 3030 |   -0.89 2632 |  -11.10 2554 |  California Baptist
3050  Sean Van Dorn Jr.         =  -2.42       78  |   -0.23 1941 |   -2.19 3207 |  -43.03 3245 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Favour Aire               =  -2.43       85  |   -1.60 3061 |   -0.83 2589 |  -34.51 3221 |  Coppin St.
3052  Devon Arlington           =  -2.44      172  |   -1.83 3129 |   -0.60 2373 |  -20.91 3018 |  Stonehill
3053  John Roland               =  -2.44       84  |   -0.73 2473 |   -1.70 3110 |  -23.87 3106 |  William & Mary
3054  Christian Valarezo        =  -2.44      131  |   -0.45 2183 |   -1.99 3181 |  -19.31 2964 |  West Florida
3055  Nick Richart              =  -2.44      100  |   -1.45 2993 |   -1.00 2740 |  -16.04 2832 |  California Baptist
3056  Jamyron Keller            =  -2.45      169  |   -1.44 2988 |   -1.01 2754 |  -16.54 2855 |  Louisiana
3057  Daniel Michelini-Jackson  =  -2.45      167  |   -1.17 2843 |   -1.27 2926 |  -18.72 2943 |  A&M-Corpus Christi
3058  Sebastien Emenalo         =  -2.46      127  |   -1.98 3164 |   -0.48 2246 |  -25.12 3138 |  Loyola Maryland
3059  Miles Webb                =  -2.46      198  |   -0.85 2598 |   -1.62 3084 |  -13.57 2713 |  USC Upstate
3060  Jahmari Hamilton-Brown    =  -2.46      122  |   -1.34 2937 |   -1.13 2838 |  -43.50 3246 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Devin Dinkins             =  -2.48       92  |   -1.77 3112 |   -0.71 2471 |  -20.05 2990 |  Delaware
3062  John Broom                =  -2.49      273  |   +0.36 1254 |   -2.86 3242 |   -7.38 2255 |  Vermont
3063  Luke Jungers              =  -2.49      178  |   -1.67 3084 |   -0.83 2577 |  -11.43 2585 |  Iona
3064  Jacoi Hutchinson          =  -2.49      244  |   -1.49 3009 |   -1.01 2756 |  -12.13 2620 |  Troy
3065  Jordan Lowery             =  -2.50      162  |   -1.22 2868 |   -1.28 2927 |  -20.47 3004 |  Cleveland St.
3066  Ayden Carter              =  -2.51      194  |   -0.22 1927 |   -2.28 3219 |  -21.07 3026 |  Detroit Mercy
3067  J.C. Riley Jr.            =  -2.51       79  |   -0.36 2101 |   -2.15 3199 |  -31.84 3206 |  Norfolk St.
3068  Olavi Suutela             =  -2.51      100  |   -0.58 2327 |   -1.93 3159 |  -16.47 2849 |  UC San Diego
3069  Kelcy Phipps              =  -2.52      223  |   -1.38 2961 |   -1.14 2847 |  -13.05 2680 |  UNC Asheville
3070  Roman Miller              =  -2.53       71  |   -0.78 2521 |   -1.76 3128 |  -37.29 3232 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Adam Boyd                 =  -2.53      166  |   -1.48 3006 |   -1.05 2791 |  -12.40 2638 |  Louisiana Tech
3072  Joshua DeCady             =  -2.53      212  |   -1.24 2873 |   -1.30 2943 |  -13.37 2695 |  Hofstra
3073  Michael Wilson Jr.        =  -2.54      312  |   -1.17 2839 |   -1.37 2981 |  -14.28 2757 |  Canisius
3074  Andre Pasha               =  -2.54      243  |   -1.90 3147 |   -0.64 2410 |  -10.21 2494 |  Bryant
3075  Denver Anglin             =  -2.54      247  |   -0.93 2677 |   -1.61 3079 |   -9.75 2456 |  Merrimack
3076  Alphonzo Billups III      =  -2.55      269  |   -1.08 2779 |   -1.47 3029 |   -7.34 2251 |  Longwood
3077  Jackson Furman            =  -2.56      190  |   -0.93 2673 |   -1.63 3086 |  -19.91 2985 |  Southeastern La.
3078  Royal Blue Smith          =  -2.57      122  |   -0.62 2354 |   -1.95 3173 |  -10.49 2516 |  Arkansas St.
3079  Khalil Badru              =  -2.57      162  |   -0.24 1953 |   -2.33 3223 |  -12.58 2650 |  Vermont
3080  Chris Fields Jr.          =  -2.58      323  |   -0.58 2324 |   -2.00 3182 |  -21.60 3045 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Trenton Walters           =  -2.58       93  |   -1.87 3141 |   -0.71 2475 |  -25.92 3152 |  Niagara
3082  Tayshaun Wells            =  -2.59      152  |   -0.94 2687 |   -1.65 3092 |  -23.54 3099 |  Gardner-Webb
3083  Jayden Moore              =  -2.60      132  |   -1.59 3059 |   -1.00 2748 |  -15.10 2790 |  North Dakota
3084  Tybo Bailey               =  -2.61      136  |   -1.66 3082 |   -0.94 2694 |  -22.12 3062 |  Southeastern La.
3085  Kyle Pock                 =  -2.61       73  |   -0.95 2696 |   -1.66 3095 |  -27.13 3168 |  UNI
3086  Ibrahima Traore           =  -2.61      170  |   -2.26 3203 |   -0.35 2099 |  -12.36 2632 |  Morgan St.
3087  Marcus Hall               =  -2.62      276  |   -0.47 2202 |   -2.15 3202 |  -12.32 2630 |  Green Bay
3088  Jo Van Buggenhout         =  -2.62       92  |   -1.52 3023 |   -1.10 2824 |  -21.71 3048 |  Sacred Heart
3089  Kyle Morgan               =  -2.62      174  |   -1.20 2859 |   -1.42 3008 |  -16.17 2839 |  Winthrop
3090  Jackson Seastrunk         =  -2.63      107  |   -0.71 2458 |   -1.92 3158 |  -19.96 2988 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Julien Smith              =  -2.65       77  |   -3.11 3244 |   +0.47 1058 |  -28.20 3177 |  Mount St. Mary's
3092  Cham Okey                 =  -2.67      174  |   -1.57 3049 |   -1.10 2827 |  -19.41 2966 |  LSU New Orleans
3093  Andrew Crawford           =  -2.67      186  |   -2.18 3192 |   -0.49 2252 |  -17.80 2909 |  Northern Colo.
3094  Cam Estevez               =  -2.68      181  |   -2.00 3171 |   -0.67 2441 |  -29.53 3187 |  Wagner
3095  Victor Vanderstraeten     =  -2.68      322  |   -1.12 2804 |   -1.56 3064 |  -14.14 2748 |  NJIT
3096  Eddie Cooke III           =  -2.68      164  |   -2.79 3236 |   +0.11 1518 |  -20.96 3022 |  Robert Morris
3097  Trent Edwards             =  -2.68      218  |   -2.99 3243 |   +0.31 1255 |  -11.04 2548 |  Morgan St.
3098  Warren Marshall IV        =  -2.69      192  |   -1.62 3073 |   -1.06 2801 |  -24.12 3113 |  Oakland
3099  Justin Page               =  -2.69      143  |   -0.45 2192 |   -2.24 3213 |  -32.25 3208 |  Southern U.
3100  Chandler Davis            =  -2.69      126  |   -1.26 2882 |   -1.44 3014 |  -28.41 3180 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Godswill Erheriene        =  -2.69      205  |   -1.23 2872 |   -1.46 3025 |  -19.91 2984 |  UIW
3102  Nigel Thomas              =  -2.69      126  |   -1.47 3001 |   -1.23 2895 |  -35.39 3226 |  Alcorn
3103  Devin Booker              =  -2.69      172  |   -0.94 2690 |   -1.75 3123 |  -13.81 2729 |  La Salle
3104  Xavier Spencer            =  -2.70      201  |   -2.03 3178 |   -0.67 2433 |  -15.93 2824 |  Lindenwood
3105  Trevor Hennig             =  -2.70      165  |   -1.08 2780 |   -1.62 3083 |  -11.09 2552 |  ETSU
3106  Braylon Jackson           =  -2.71       68  |   -1.55 3037 |   -1.16 2861 |  -31.65 3204 |  South Carolina St.
3107  Jamie Phillips Jr.        =  -2.72      207  |   +0.30 1333 |   -3.02 3248 |  -19.84 2981 |  Jacksonville
3108  Josiah Dunham             =  -2.73      150  |   -1.87 3140 |   -0.86 2611 |  -21.80 3051 |  Southern Ind.
3109  Deondrea Lindsey          =  -2.74      140  |   -1.43 2983 |   -1.31 2950 |  -24.29 3115 |  Tennessee St.
3110  Geon Hutchins             =  -2.74      165  |   -1.97 3162 |   -0.77 2534 |  -17.00 2883 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Josiah Coleman            =  -2.75      220  |   -3.72 3251 |   +0.97  549 |   -7.53 2275 |  New Hampshire
3112  Luke Soden                =  -2.75      218  |   -0.11 1778 |   -2.64 3240 |  -19.52 2969 |  Bucknell
3113  Ta'Zir Smith              =  -2.75      184  |   -1.99 3165 |   -0.77 2529 |  -20.24 2999 |  Robert Morris
3114  Tristen Wilson            =  -2.76      275  |   -2.32 3211 |   -0.43 2192 |  -15.32 2797 |  Holy Cross
3115  Brendan Johnson           =  -2.76      266  |   -1.92 3155 |   -0.84 2590 |  -22.69 3084 |  Coppin St.
3116  Jaylen Wharton            =  -2.76       97  |   -1.42 2979 |   -1.34 2965 |  -37.54 3233 |  Prairie View
3117  Dyllan Thompson           =  -2.76      119  |   -0.65 2395 |   -2.12 3195 |  -25.10 3136 |  Weber St.
3118  Nate Fouts                =  -2.80      227  |   -1.60 3062 |   -1.20 2885 |  -16.78 2870 |  Canisius
3119  Rocco Awad                =  -2.80      181  |   -2.27 3206 |   -0.54 2307 |  -19.70 2974 |  NJIT
3120  Chase Dawson              =  -2.81      250  |   -0.52 2254 |   -2.29 3221 |  -16.40 2847 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Steven Huan               =  -2.81       76  |   -2.52 3225 |   -0.29 2010 |  -32.88 3215 |  UMBC
3122  Rocco Lamuno              =  -2.81      265  |   -1.13 2813 |   -1.68 3106 |  -19.04 2955 |  Bucknell
3123  Ken Walker                =  -2.83      112  |   -1.51 3019 |   -1.33 2961 |  -24.26 3114 |  Saint Peter's
3124  Caleb Williams            =  -2.84      180  |   -0.86 2611 |   -1.97 3175 |  -22.24 3065 |  Jacksonville
3125  Luke Mayberry             =  -2.84      130  |   -1.88 3142 |   -0.96 2712 |  -21.91 3055 |  Navy
3126  Manning Shareef           =  -2.85      140  |   -1.25 2877 |   -1.60 3074 |  -22.14 3063 |  Northern Colo.
3127  JJ Starling               =  -2.86      186  |   -1.59 3058 |   -1.27 2921 |  -17.18 2890 |  Buffalo
3128  Tanner Cuff               =  -2.86      154  |   -1.40 2974 |   -1.46 3026 |  -10.63 2530 |  Hawaii
3129  Rex Stirling              =  -2.87      101  |   -1.63 3074 |   -1.24 2906 |  -34.24 3218 |  Jacksonville
3130  Willie Foster             =  -2.87      222  |   -1.61 3064 |   -1.26 2916 |  -16.16 2837 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Juok Riak                 =  -2.88       99  |   -0.90 2640 |   -1.97 3176 |  -30.20 3191 |  Southern Utah
3132  Aaron Hall                =  -2.88       92  |   -2.15 3190 |   -0.74 2506 |  -37.69 3235 |  Southern U.
3133  Jude Haigh                =  -2.90      135  |   -1.43 2985 |   -1.46 3027 |  -24.36 3116 |  Holy Cross
3134  Augustine Ekwe            =  -2.91      269  |   -1.76 3108 |   -1.15 2856 |  -18.35 2928 |  Weber St.
3135  Jermaine Coleman          =  -2.91      104  |   -1.55 3042 |   -1.36 2976 |  -26.35 3157 |  Youngstown St.
3136  Trey Perry                =  -2.92      233  |   -1.68 3091 |   -1.24 2903 |  -16.61 2860 |  Coastal Carolina
3137  Jaylen Cross              =  -2.92      200  |   -1.87 3139 |   -1.06 2795 |  -17.17 2888 |  Coastal Carolina
3138  Tory James Jr.            =  -2.94      180  |   -1.65 3080 |   -1.28 2932 |  -29.87 3189 |  Mississippi Val.
3139  Quron Elliott             =  -2.94      216  |   -0.67 2415 |   -2.28 3218 |  -14.42 2765 |  Manhattan
3140  JR Bartelus               =  -2.95      168  |   -2.49 3223 |   -0.46 2215 |  -21.50 3040 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Mario Tatum, Jr.          =  -2.95      288  |   -1.07 2775 |   -1.87 3152 |  -15.11 2791 |  NJIT
3142  Kaden Rickard             =  -2.97      111  |   -1.48 3008 |   -1.49 3042 |  -13.02 2678 |  Kennesaw St.
3143  Teon Tindal               =  -2.97      105  |   -1.31 2916 |   -1.66 3097 |  -23.38 3097 |  South Carolina St.
3144  Tyrell Bowles             =  -2.97      213  |   -2.67 3234 |   -0.30 2011 |  -16.71 2866 |  LIU
3145  Cole Farrell              =  -2.97      193  |   -2.07 3182 |   -0.91 2657 |  -17.44 2897 |  Niagara
3146  Kean Webb                 =  -2.98       95  |   -1.69 3092 |   -1.29 2937 |  -30.68 3194 |  UAlbany
3147  Nathan Ojukwu             =  -2.98      108  |   -0.78 2528 |   -2.20 3208 |  -27.52 3172 |  Northwestern St.
3148  Jah-Mel Bruce             =  -2.99      148  |   -1.79 3117 |   -1.20 2883 |  -20.86 3015 |  Nicholls
3149  Sadiku Ibine Ayo          =  -2.99      154  |   -1.33 2930 |   -1.66 3099 |  -15.34 2798 |  Iona
3150  Tayvion Tangiora          =  -2.99       77  |   -1.54 3036 |   -1.45 3023 |  -35.17 3225 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Devin Davenport           =  -3.00      108  |   -1.62 3071 |   -1.37 2989 |  -39.75 3240 |  Eastern Ill.
3152  Dani Pounds               =  -3.00      114  |   -2.12 3188 |   -0.87 2623 |  -24.57 3119 |  Louisiana
3153  Armari Carraway           =  -3.00       97  |   -1.01 2744 |   -1.99 3179 |  -31.55 3203 |  Chicago St.
3154  Caden Hawkins             =  -3.02       76  |   -0.95 2692 |   -2.08 3191 |  -25.33 3141 |  Southern Ill.
3155  Tajae Jones               =  -3.03      123  |   -2.01 3173 |   -1.02 2767 |  -36.04 3228 |  Wagner
3156  Langston Reynolds         =  -3.04      214  |   -1.99 3166 |   -1.05 2789 |  -17.28 2893 |  Northern Colo.
3157  Tyler Spratt              =  -3.05      233  |   -1.40 2972 |   -1.64 3090 |  -22.28 3069 |  Detroit Mercy
3158  Dorian McMillian          =  -3.06      275  |   -2.64 3230 |   -0.42 2170 |  -22.24 3066 |  Jackson St.
3159  Antonio Baker Jr.         =  -3.06       96  |   -0.93 2675 |   -2.13 3197 |  -37.60 3234 |  Florida A&M
3160  Braylon Johnson           =  -3.06      118  |   -0.74 2479 |   -2.33 3222 |  -44.28 3247 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Mark Butler               =  -3.07      248  |   -1.89 3145 |   -1.17 2870 |  -21.66 3046 |  Rider
3162  Jayme Mitchell Jr.        =  -3.08      147  |   -2.36 3217 |   -0.72 2489 |  -22.78 3085 |  Hampton
3163  Darrion Sutton            =  -3.08      140  |   -1.15 2820 |   -1.94 3165 |  -24.40 3117 |  Southeast Mo. St.
3164  Christian Richardson      =  -3.09      146  |   -1.29 2900 |   -1.80 3141 |  -38.81 3239 |  Alcorn
3165  Khalil Farmer             =  -3.10      270  |   -1.23 2871 |   -1.87 3151 |  -20.61 3008 |  Rider
3166  Jordan Skyers             =  -3.10      277  |   -1.86 3137 |   -1.25 2909 |  -19.63 2971 |  Norfolk St.
3167  Jacen Holloway            =  -3.11      268  |   -2.37 3218 |   -0.75 2511 |  -11.18 2565 |  Army West Point
3168  Jason Kimbrough Jr.       =  -3.12      266  |   -0.76 2499 |   -2.36 3224 |  -23.27 3093 |  Texas Southern
3169  Tai Hamilton              =  -3.13      100  |   -1.94 3159 |   -1.19 2875 |  -28.34 3179 |  Winthrop
3170  Lance Stone               =  -3.13      195  |   -1.27 2889 |   -1.86 3147 |  -24.07 3110 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Ralph Martino Jr.         =  -3.14      123  |   -1.58 3057 |   -1.56 3059 |  -30.89 3198 |  Florida A&M
3172  Bahsil Laster             =  -3.14      265  |   -1.62 3070 |   -1.52 3052 |  -20.10 2991 |  Norfolk St.
3173  LeBron Thomas             =  -3.15       85  |   -1.53 3032 |   -1.62 3085 |  -31.15 3200 |  Green Bay
3174  Matt Anglo                =  -3.17      131  |   -1.22 2867 |   -1.95 3171 |  -34.37 3220 |  Mississippi Val.
3175  Gabe Pickens              =  -3.21       90  |   -0.84 2588 |   -2.37 3226 |  -28.33 3178 |  New Mexico St.
3176  Treven Raymon             =  -3.24      131  |   -1.79 3118 |   -1.45 3021 |  -21.17 3029 |  South Carolina St.
3177  Jalen Brown               =  -3.24      138  |   -1.32 2923 |   -1.93 3160 |  -22.83 3086 |  Montana
3178  Jhace Johnson             =  -3.25      172  |   -1.58 3055 |   -1.67 3105 |  -18.61 2937 |  Central Conn. St.
3179  Cahmai Crosby             =  -3.28      189  |   -1.64 3078 |   -1.63 3089 |  -20.94 3019 |  Omaha
3180  John Kelly                =  -3.28      206  |   -2.12 3187 |   -1.16 2860 |  -20.79 3014 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Kehlin Farooq             =  -3.29      230  |   -0.42 2155 |   -2.87 3243 |  -25.45 3142 |  Texas Southern
3182  Chas Lewless              =  -3.29      219  |   -1.93 3157 |   -1.36 2973 |  -18.09 2923 |  West Ga.
3183  Xavier Istomin-Monroe     =  -3.30      139  |   -1.36 2949 |   -1.94 3167 |  -30.86 3197 |  Detroit Mercy
3184  Jackson Skipper           =  -3.32      151  |   -1.27 2890 |   -2.06 3188 |  -24.63 3122 |  Gardner-Webb
3185  Tymias Williams           =  -3.33      239  |   -1.54 3034 |   -1.79 3138 |  -28.71 3182 |  Mississippi Val.
3186  Davius Loury              =  -3.33      130  |   -2.20 3195 |   -1.13 2841 |  -30.41 3193 |  Chicago St.
3187  Josh Pratt                =  -3.33      198  |   -1.70 3093 |   -1.63 3087 |   -7.09 2225 |  Columbia
3188  Nassim Mashhour           =  -3.33      315  |   -0.84 2590 |   -2.49 3235 |  -23.29 3094 |  Oakland
3189  Killian Gribben           =  -3.35      144  |   -2.33 3214 |   -1.01 2758 |  -21.97 3059 |  Maine
3190  Bryce Baker               =  -3.35      294  |   -0.98 2722 |   -2.37 3225 |  -21.30 3033 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Nikk Williams             =  -3.35      149  |   -2.63 3229 |   -0.72 2492 |  -30.73 3195 |  Jackson St.
3192  Nick Jones                =  -3.38      125  |   -1.64 3076 |   -1.74 3122 |  -28.80 3183 |  LSU New Orleans
3193  Drew McKenna              =  -3.39      186  |   -3.74 3252 |   +0.35 1209 |  -13.64 2720 |  New Hampshire
3194  Noah Limol                =  -3.39       84  |   -1.80 3120 |   -1.60 3072 |  -32.28 3209 |  Mount St. Mary's
3195  Taj Bryant                =  -3.40      168  |   -3.38 3246 |   -0.01 1673 |  -32.88 3214 |  Wagner
3196  Juaquin Dixon             =  -3.40      149  |   -2.33 3212 |   -1.08 2809 |  -24.11 3112 |  West Ga.
3197  Tanner Vogel              =  -3.41      174  |   -1.01 2740 |   -2.40 3227 |  -33.71 3216 |  Eastern Ill.
3198  Flash Burton              =  -3.41      231  |   -2.16 3191 |   -1.25 2910 |  -20.13 2995 |  UMBC
3199  Everett Barnes            =  -3.41      130  |   -2.28 3207 |   -1.13 2842 |  -29.94 3190 |  Loyola Maryland
3200  B.J. Davis-Ray            =  -3.42      264  |   -2.08 3184 |   -1.35 2968 |  -14.91 2784 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Vince Buzelis             =  -3.42      264  |   -1.67 3086 |   -1.75 3125 |   -9.31 2430 |  South Dakota
3202  Clarence Massamba         =  -3.45      207  |   -1.54 3033 |   -1.91 3157 |  -10.08 2482 |  UC Davis
3203  Deraje Agbaosi            =  -3.45      209  |   -2.87 3240 |   -0.58 2346 |  -22.55 3078 |  Mercyhurst
3204  Jordan Muller             =  -3.46      244  |   -1.31 2910 |   -2.15 3201 |  -11.37 2578 |  California Baptist
3205  Devin Ceaser              =  -3.47      186  |   -2.56 3227 |   -0.90 2647 |  -21.06 3025 |  UMBC
3206  Calvin Sirmans            =  -3.48      248  |   -1.32 2925 |   -2.16 3203 |  -32.67 3213 |  Alcorn
3207  Gabriel Martinez          =  -3.51      210  |   -1.52 3025 |   -1.99 3180 |  -30.78 3196 |  Mississippi Val.
3208  Kaden Stuckey             =  -3.51      118  |   -1.07 2770 |   -2.44 3229 |  -31.83 3205 |  Le Moyne
3209  Jinwoo Kim                =  -3.52      265  |   -1.58 3056 |   -1.94 3164 |  -16.00 2828 |  Navy
3210  Kahlil Singleton          =  -3.53      186  |   -1.92 3156 |   -1.61 3078 |  -23.21 3092 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Josh Powell               =  -3.53      148  |   -1.78 3113 |   -1.76 3129 |  -36.89 3231 |  Alcorn
3212  Elijah Elliott            =  -3.61      190  |   -1.67 3083 |   -1.94 3168 |  -20.16 2998 |  North Florida
3213  Ben Kalonji               =  -3.63      177  |   -2.65 3231 |   -0.98 2721 |  -25.32 3140 |  Chicago St.
3214  Alvin Cole                =  -3.64      205  |   -2.90 3241 |   -0.74 2507 |  -27.34 3169 |  UMES
3215  Bryan Akanmu              =  -3.67       70  |   -1.18 2849 |   -2.49 3233 |  -47.52 3251 |  Chicago St.
3216  Danny Stephens            =  -3.70      211  |   -2.35 3216 |   -1.35 2971 |  -17.39 2895 |  Western Ill.
3217  Nicholas McLean           =  -3.72      160  |   -1.46 3000 |   -2.25 3215 |  -22.38 3073 |  Queens (NC)
3218  Aidan Richard             =  -3.75      274  |   -2.87 3239 |   -0.88 2626 |  -17.66 2906 |  Holy Cross
3219  James Jones               =  -3.75      171  |   -2.18 3193 |   -1.57 3065 |  -21.14 3027 |  Central Conn. St.
3220  Brandon Weston            =  -3.78      174  |   -1.92 3152 |   -1.87 3149 |  -17.66 2904 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Preist Ryan               =  -3.79      291  |   -2.39 3219 |   -1.39 2996 |  -16.91 2876 |  Canisius
3222  Braylhan Thomas           =  -3.82      177  |   -2.21 3197 |   -1.61 3077 |  -34.65 3223 |  Alcorn
3223  Ries Naugle               =  -3.84      276  |   -1.90 3146 |   -1.94 3166 |  -13.92 2736 |  USC Upstate
3224  Jalen Tatum               =  -3.84      292  |   -1.95 3160 |   -1.90 3155 |  -36.60 3230 |  Ark.-Pine Bluff
3225  Saadiq Moore              =  -3.87      173  |   -2.26 3202 |   -1.61 3081 |  -30.34 3192 |  UMES
3226  Dayjaun Anderson          =  -3.91      331  |   -1.41 2975 |   -2.51 3237 |  -22.16 3064 |  ULM
3227  Grant Whitaker            =  -3.93      125  |   -1.16 2829 |   -2.77 3241 |  -31.95 3207 |  Bellarmine
3228  Ben Pearce                =  -3.94      323  |   -2.09 3185 |   -1.85 3146 |  -13.64 2719 |  Manhattan
3229  Pavle Stosic              =  -4.02      128  |   -1.56 3046 |   -2.46 3230 |  -31.29 3201 |  FDU
3230  Rayvon Griffith           =  -4.03      184  |   -0.30 2017 |   -3.73 3251 |  -22.98 3088 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Jesse Mcintosh            =  -4.05      121  |   -0.18 1868 |   -3.87 3252 |  -26.84 3165 |  William & Mary
3232  Daniel Dormu              =  -4.05      179  |   -1.81 3125 |   -2.24 3214 |  -33.91 3217 |  Southern U.
3233  Jahseem Felton            =  -4.08      135  |   -1.85 3136 |   -2.23 3212 |  -41.09 3243 |  Alcorn
3234  Carter Berg-McLean        =  -4.27      210  |   -2.50 3224 |   -1.77 3132 |  -24.59 3121 |  Loyola Maryland
3235  Marqueas Bell             =  -4.27      174  |   -1.78 3115 |   -2.49 3234 |  -25.06 3135 |  Southeast Mo. St.
3236  Trey Thomas               =  -4.27      253  |   -2.20 3196 |   -2.07 3190 |  -32.43 3211 |  Alcorn
3237  CJ Smith                  =  -4.33      217  |   -2.12 3186 |   -2.22 3211 |  -41.44 3244 |  Ark.-Pine Bluff
3238  Jai’chaunn Hayes          =  -4.34      231  |   -2.13 3189 |   -2.21 3209 |  -40.44 3241 |  Ark.-Pine Bluff
3239  Jaden Miller              =  -4.36      153  |   -0.92 2659 |   -3.44 3250 |  -41.06 3242 |  Eastern Ill.
3240  Kalli Johnson             =  -4.38      159  |   -1.49 3012 |   -2.89 3245 |  -45.17 3248 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Micah Bell                =  -4.40      158  |   -2.67 3233 |   -1.73 3119 |  -35.61 3227 |  Prairie View
3242  Jaden Kempson             =  -4.44      251  |   -3.12 3245 |   -1.31 2953 |  -26.10 3153 |  Florida A&M
3243  Trenton Ruth              =  -4.48      179  |   -2.22 3198 |   -2.27 3216 |  -28.91 3184 |  Stonehill
3244  MACALEAB.RICH             =  -4.50      139  |   -2.52 3226 |   -1.98 3178 |  -46.73 3249 |  Ark.-Pine Bluff
3245  Patrick O'Brien           =  -4.50      162  |   -3.50 3250 |   -1.00 2746 |  -31.30 3202 |  Bucknell
3246  Karris Bilal              =  -4.52      316  |   -2.80 3237 |   -1.72 3118 |  -24.83 3129 |  Texas Southern
3247  Malek Robinson            =  -4.83      255  |   -2.65 3232 |   -2.18 3205 |  -24.58 3120 |  Chicago St.
3248  Daisean Williford         =  -4.92      243  |   -2.46 3222 |   -2.47 3232 |  -27.49 3170 |  Florida A&M
3249  Clinton Efinda            =  -5.03      295  |   -2.05 3180 |   -2.97 3246 |  -19.27 2962 |  Canisius
3250  Ma'Kye Taylor             =  -5.04      222  |   -3.42 3248 |   -1.61 3080 |  -37.71 3236 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Markus Blackwell          =  -5.09       98  |   -3.42 3247 |   -1.67 3101 |  -52.38 3252 |  Eastern Ill.
3252  Creed Williamson          =  -6.72      256  |   -3.50 3249 |   -3.22 3249 |  -46.73 3250 |  Ark.-Pine Bluff
```
