# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-05. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 05 Saturday, 1512 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 65+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.9 points
per 40 minutes; pace = 70.2 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Quinn Ellis               =  +6.65      341  |   +3.56   11 |   +3.09    9 |  +24.50   90 |  St. John's (NY)
   2  Tyler Tanner              =  +6.27      283  |   +2.74   37 |   +3.53    4 |  +32.03   17 |  Vanderbilt
   3  Dedan Thomas Jr.          =  +6.23      304  |   +3.14   21 |   +3.09    8 |  +29.39   29 |  Houston
   4  Andrej Stojakovic         =  +5.88      274  |   +4.87    1 |   +1.01  546 |  +32.12   15 |  Illinois
   5  Motiejus Krivas           =  +5.63      295  |   +3.24   17 |   +2.39   45 |  +22.26  137 |  Arizona
   6  Zavier Zens               =  +5.62      223  |   +3.61    9 |   +2.01   96 |  +34.99    6 |  Illinois
   7  Tounde Yessoufou          =  +5.41      262  |   +1.94  179 |   +3.47    6 |  +26.15   64 |  St. John's (NY)
   8  Asim Djulovic             =  +5.38      243  |   +3.80    5 |   +1.59  215 |  +23.61  109 |  Butler
   9  Thijs De Ridder           =  +5.15      285  |   +3.13   22 |   +2.02   94 |  +25.06   79 |  Virginia
  10  Toni Bryant               =  +5.10      239  |   +2.46   77 |   +2.65   25 |  +32.96   10 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Isaac Asuma               =  +5.09      279  |   +3.03   26 |   +2.06   82 |  +20.57  179 |  Minnesota
  12  Joseph Tugler             =  +5.09      251  |   +2.59   56 |   +2.50   33 |  +28.81   36 |  Houston
  13  Brady Koehler             =  +5.02      322  |   +3.90    4 |   +1.12  464 |  +17.73  282 |  Notre Dame
  14  Donovan Dent              =  +5.00      329  |   +2.13  141 |   +2.87   14 |  +23.28  115 |  LSU
  15  Eric Dailey Jr.           =  +4.92      290  |   +2.53   64 |   +2.39   44 |  +24.97   81 |  UCLA
  16  Austin Goosby             =  +4.89      245  |   +1.15  553 |   +3.74    1 |  +29.18   31 |  Texas
  17  Simon Majok               =  +4.85      139  |   +1.79  233 |   +3.06   10 |  +31.92   19 |  Nevada
  18  Quentin Coleman           =  +4.84      243  |   +4.46    2 |   +0.38 1176 |  +29.12   32 |  Illinois
  19  Cayden Boozer             =  +4.80      198  |   +1.96  168 |   +2.84   16 |  +26.01   67 |  Duke
  20  Jaeden Mustaf             =  +4.80      257  |   +1.79  231 |   +3.01   11 |  +29.02   35 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Pryce Sandfort            =  +4.72      280  |   +3.90    3 |   +0.81  711 |  +21.40  157 |  Nebraska
  22  Sebastian Williams-Adams  =  +4.69      216  |   +2.77   35 |   +1.92  124 |  +33.33    9 |  Vanderbilt
  23  Jaylen Petty              =  +4.64      279  |   +2.23  122 |   +2.42   39 |  +24.57   89 |  UCLA
  24  Caleb Holt                =  +4.64      326  |   +2.65   49 |   +1.98  104 |  +18.55  246 |  Arizona
  25  Ethan Brown               =  +4.61      260  |   +3.25   16 |   +1.37  321 |  +30.40   25 |  Illinois
  26  Shelton Henderson         =  +4.60      326  |   +0.96  704 |   +3.64    3 |  +26.23   62 |  Miami (FL)
  27  Jermaine O'Neal Jr.       =  +4.60      142  |   +2.57   58 |   +2.03   90 |  +35.93    5 |  SMU
  28  Sam Lewis                 =  +4.59      286  |   +2.25  117 |   +2.34   47 |  +23.07  120 |  Virginia
  29  Jeremy Dent-Smith         =  +4.56      269  |   +3.65    8 |   +0.91  622 |  +16.30  346 |  Saint Mary's (CA)
  30  Amari Allen               =  +4.54      271  |   +2.47   76 |   +2.07   81 |  +13.84  476 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Tre Singleton             =  +4.47      240  |   +1.60  307 |   +2.87   15 |  +20.17  192 |  Iowa St.
  32  Darren Harris             =  +4.47      267  |   +3.56   12 |   +0.91  625 |  +27.22   50 |  Indiana
  33  J.P. Estrella             =  +4.44      246  |   +3.60   10 |   +0.84  687 |  +14.69  418 |  Michigan
  34  Michael Ruzic             =  +4.34      218  |   +2.35   95 |   +1.99  101 |  +28.68   38 |  LSU
  35  Mercy Miller              =  +4.34      276  |   +3.23   19 |   +1.11  470 |  +26.95   55 |  Houston
  36  Robert Wright III         =  +4.33      153  |   +3.74    6 |   +0.59  914 |  +29.91   26 |  BYU
  37  Baye Ndongo               =  +4.32      268  |   +2.26  115 |   +2.06   84 |  +20.41  186 |  Pittsburgh
  38  Chandler Bing             =  +4.30      229  |   +2.97   28 |   +1.32  338 |  +30.67   23 |  Vanderbilt
  39  Dovydas Butka             =  +4.28      302  |   +2.13  140 |   +2.14   67 |  +15.23  395 |  Boise St.
  40  Jacob Walker              =  +4.27      273  |   +2.78   33 |   +1.48  257 |  +21.87  147 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Kael Combs                =  +4.25      135  |   +2.22  124 |   +2.04   89 |  +34.03    8 |  Iowa
  42  Adam Clark                =  +4.22      254  |   +1.83  214 |   +2.39   43 |  +21.11  167 |  Ole Miss
  43  Jalil Bethea              =  +4.19      178  |   +2.06  150 |   +2.14   68 |  +25.28   77 |  Pittsburgh
  44  Tyran Stokes              =  +4.14      185  |   +1.67  280 |   +2.47   35 |  +24.64   87 |  Kansas
  45  Damon Wilkinson           =  +4.13      161  |   +2.00  158 |   +2.13   70 |  +28.09   41 |  Nebraska
  46  Isaiah Johnson            =  +4.12      262  |   +2.27  113 |   +1.85  140 |  +23.80  107 |  Texas
  47  Ace Glass III             =  +4.12      213  |   +2.22  125 |   +1.90  129 |  +32.20   13 |  Vanderbilt
  48  Luka Bogavac              =  +4.11      147  |   +2.31  105 |   +1.80  157 |  +29.08   33 |  Oklahoma St.
  49  Alijah Arenas             =  +4.10      330  |   +2.24  119 |   +1.85  138 |  +18.61  243 |  Southern California
  50  Tomislav Ivisic           =  +4.09      212  |   +3.23   18 |   +0.85  673 |  +32.12   16 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Kashie Natt               =  +4.06      272  |   +2.66   47 |   +1.40  305 |  +21.05  169 |  Oklahoma St.
  52  Joe Philon III            =  +4.05      201  |   +2.05  152 |   +2.00  100 |  +28.56   40 |  UCLA
  53  Jacob Cofie               =  +4.04      215  |   +1.49  360 |   +2.55   31 |  +23.81  104 |  Southern California
  54  Chase Foster              =  +4.04      250  |   +2.73   39 |   +1.31  343 |  +20.40  188 |  Pittsburgh
  55  Urban Klavzar             =  +4.01      211  |   +2.68   46 |   +1.34  331 |  +17.95  275 |  Florida
  56  Peter Bandelj             =  +3.98      208  |   +1.30  457 |   +2.68   20 |  +20.54  181 |  Nevada
  57  Jeremy Fears Jr.          =  +3.98      258  |   +1.96  169 |   +2.02   93 |  +18.70  237 |  Michigan St.
  58  Jalen Shelley             =  +3.97      227  |   +2.53   65 |   +1.44  287 |  +19.87  201 |  Texas A&M
  59  Jake Hall                 =  +3.96      223  |   +2.13  142 |   +1.83  145 |  +17.95  274 |  New Mexico
  60  Mo Dioubate               =  +3.95      227  |   +1.68  271 |   +2.27   52 |  +24.91   82 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Brent Bland               =  +3.95      177  |   +2.45   78 |   +1.50  248 |  +30.76   22 |  Miami (FL)
  62  Santiago Trouet           =  +3.95      170  |   +1.85  206 |   +2.10   74 |  +27.04   53 |  Ole Miss
  63  David Punch               =  +3.94      250  |   +2.49   71 |   +1.45  282 |  +25.30   76 |  Texas
  64  David Iweze               =  +3.92       96  |   +1.94  176 |   +1.98  107 |  +38.56    2 |  Cincinnati
  65  Dra Gibbs-Lawhorn         =  +3.91      217  |   +1.95  173 |   +1.96  109 |  +23.28  114 |  Texas Tech
  66  Caleb Gaskins             =  +3.91      230  |   +1.40  402 |   +2.51   32 |  +31.65   21 |  Miami (FL)
  67  Collin Chandler           =  +3.89      267  |   +3.45   14 |   +0.44 1098 |  +19.41  217 |  BYU
  68  DJ Hall                   =  +3.88      276  |   +3.06   25 |   +0.83  697 |  +22.21  139 |  Texas St.
  69  Brandon Williams          =  +3.87      173  |   +2.15  136 |   +1.72  176 |  +32.74   11 |  UCLA
  70  Thomas Haugh              =  +3.87      289  |   +3.08   24 |   +0.79  741 |  +12.34  576 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jason Rivera-Torres       =  +3.86      216  |   +1.44  382 |   +2.42   38 |  +21.12  166 |  High Point
  72  Matas Vokietaitis         =  +3.86      235  |   +1.59  313 |   +2.28   51 |  +26.38   61 |  Texas
  73  Cruz Davis                =  +3.86      275  |   +0.63  977 |   +3.23    7 |  +20.80  175 |  Texas Tech
  74  John Mobley Jr.           =  +3.85      288  |   +2.68   44 |   +1.16  431 |  +14.78  410 |  Ohio St.
  75  Paul Djobet               =  +3.85      291  |   +2.61   54 |   +1.24  378 |  +22.24  138 |  Texas St.
  76  Juke Harris               =  +3.84      230  |   +1.03  640 |   +2.81   18 |  +18.76  236 |  Tennessee
  77  Damarion Dennis           =  +3.83      157  |   +1.07  604 |   +2.76   19 |  +29.08   34 |  Texas Tech
  78  Trey Kaufman-Renn         =  +3.83      233  |   +0.94  717 |   +2.88   13 |  +21.33  160 |  Kansas
  79  Cooper Koch               =  +3.81      200  |   +1.92  190 |   +1.90  130 |  +25.97   68 |  Iowa
  80  Jonathan Powell           =  +3.81      325  |   +1.77  243 |   +2.04   88 |  +17.47  292 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Dallin Hall               =  +3.81      264  |   +3.08   23 |   +0.73  783 |  +24.40   92 |  Utah St.
  82  Elijah Perryman           =  +3.80      148  |   +2.36   92 |   +1.44  286 |  +26.82   57 |  Cincinnati
  83  Tae Simmons               =  +3.75      205  |   +2.61   53 |   +1.14  457 |  +20.42  185 |  San Diego St.
  84  Keanu Dawes               =  +3.75      195  |   +1.81  221 |   +1.94  118 |  +23.94  100 |  Kansas
  85  Stefan Vaaks              =  +3.72      229  |   +2.48   74 |   +1.24  374 |  +29.59   28 |  Illinois
  86  Sonny Wilson              =  +3.70      319  |   +2.77   36 |   +0.93  609 |  +15.50  383 |  South Fla.
  87  Vincent Iwuchukwu         =  +3.66      220  |   +3.32   15 |   +0.34 1216 |  +19.02  229 |  Georgetown
  88  Patrick Ngongba           =  +3.66      247  |   +1.68  273 |   +1.98  105 |  +19.23  220 |  Duke
  89  Warren Keel               =  +3.64      223  |   +2.38   88 |   +1.26  362 |   +7.95  895 |  Radford
  90  Robert Fields             =  +3.62      248  |   +2.34   96 |   +1.28  351 |  +22.97  122 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Jackson Shelstad          =  +3.59      291  |   +1.58  314 |   +2.00   99 |  +13.08  518 |  Louisville
  92  Mason Falslev             =  +3.58      257  |   +3.14   20 |   +0.44 1104 |  +24.33   94 |  Utah St.
  93  Ivan Kharchenkov          =  +3.58      323  |   +2.15  132 |   +1.43  298 |  +14.78  411 |  Arizona
  94  Narcisse Ngoy             =  +3.58      119  |   +0.63  973 |   +2.94   12 |  +26.23   63 |  Auburn
  95  Trevin Jirak              =  +3.56      132  |   +2.86   31 |   +0.70  808 |  +32.01   18 |  Iowa
  96  Layden Blocker            =  +3.56      246  |   +0.74  873 |   +2.82   17 |  +18.36  255 |  DePaul
  97  Braylon Mullins           =  +3.54      212  |   +2.40   84 |   +1.15  446 |  +16.79  330 |  UConn
  98  Ben Henshall              =  +3.54      191  |   +1.52  348 |   +2.02   92 |  +23.19  117 |  Ole Miss
  99  Na'jai Hines              =  +3.54      183  |   +2.53   62 |   +1.00  555 |  +19.18  221 |  UConn
 100  Tre White                 =  +3.54      258  |   +1.73  251 |   +1.80  154 |  +19.51  211 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jordan Scott              =  +3.51      210  |   +1.67  277 |   +1.84  143 |  +17.66  286 |  Michigan St.
 102  Coen Carr                 =  +3.51      198  |   +1.79  229 |   +1.71  180 |  +19.68  209 |  Michigan St.
 103  Kellen Pickett            =  +3.49      248  |   +2.43   80 |   +1.06  500 |  +17.10  312 |  Wright St.
 104  Adonis Ratliff            =  +3.48      199  |   +1.72  255 |   +1.76  168 |  +24.84   84 |  Southern California
 105  Bryce Lindsay             =  +3.46      236  |   +2.14  138 |   +1.32  339 |  +23.86  103 |  Indiana
 106  Brayden Shorter           =  +3.45      229  |   +1.02  644 |   +2.43   37 |  +24.86   83 |  Murray St.
 107  Hampton Sanders           =  +3.44      199  |   +2.52   66 |   +0.93  613 |  +17.32  300 |  Columbia
 108  Martin Somerville         =  +3.44      182  |   +1.62  296 |   +1.82  147 |  +21.72  149 |  West Virginia
 109  Cale Jacobsen             =  +3.43      243  |   +1.07  603 |   +2.36   46 |  +18.21  264 |  Nebraska
 110  Mason Williams            =  +3.42      211  |   +1.76  248 |   +1.66  197 |  +19.18  222 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Seth Trimble              =  +3.40      235  |   +2.07  149 |   +1.34  332 |  +12.44  563 |  Louisville
 112  Berke Buyuktuncel         =  +3.38      219  |   +2.23  121 |   +1.15  441 |  +27.68   45 |  Vanderbilt
 113  Flory Bidunga             =  +3.37      242  |   +2.94   29 |   +0.43 1118 |  +13.98  467 |  Louisville
 114  Ryan Prather Jr.          =  +3.37      249  |   +1.42  399 |   +1.95  113 |  +18.01  271 |  Iowa St.
 115  Nasir Meyer               =  +3.37      231  |   +1.41  401 |   +1.96  110 |  +19.74  207 |  Wyoming
 116  Corey Hadnot II           =  +3.36      167  |   +1.16  539 |   +2.20   59 |  +30.45   24 |  Houston
 117  Xavion Staton             =  +3.36      223  |   +2.66   48 |   +0.70  812 |  +23.30  113 |  Oregon St.
 118  Ben Hammond               =  +3.35      272  |   +2.24  120 |   +1.11  469 |  +15.04  404 |  Virginia Tech
 119  Abdi Bashir Jr.           =  +3.35      227  |   +2.39   86 |   +0.96  580 |  +24.73   86 |  LSU
 120  Ryder Frost               =  +3.34      122  |   +1.54  335 |   +1.80  155 |  +32.14   14 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Blake Barkley             =  +3.33      178  |   +2.27  114 |   +1.06  502 |  +20.90  172 |  Grand Canyon
 122  Josh Clark                =  +3.32      120  |   +1.67  281 |   +1.66  199 |  +28.60   39 |  Marquette
 123  Nojus Indrusaitis         =  +3.31      207  |   +1.97  164 |   +1.34  330 |  +15.79  364 |  California
 124  Braden Huff               =  +3.29      256  |   +2.36   93 |   +0.93  603 |  +11.82  620 |  Gonzaga
 125  Jayden Ross               =  +3.27      229  |   +1.72  256 |   +1.55  232 |  +15.65  377 |  UConn
 126  Kevair Kennedy            =  +3.26      291  |   +2.50   69 |   +0.76  756 |  +13.07  519 |  Wake Forest
 127  Michael Gray Jr.          =  +3.24      171  |   +1.07  605 |   +2.17   62 |  +18.36  256 |  Wichita St.
 128  Rodney Rice               =  +3.23      341  |   +1.43  389 |   +1.79  162 |  +17.29  303 |  Southern California
 129  Arafan Diane              =  +3.22      143  |   +1.17  533 |   +2.05   86 |  +32.22   12 |  Houston
 130  Somto Cyril               =  +3.21      223  |   +0.89  769 |   +2.32   49 |  +27.73   44 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Royce Parham              =  +3.21      246  |   +1.51  354 |   +1.70  188 |  +15.73  369 |  Marquette
 132  Acaden Lewis              =  +3.20      359  |   +1.35  430 |   +1.85  139 |  +23.32  112 |  Miami (FL)
 133  William Berg              =  +3.20      254  |   +1.72  254 |   +1.48  266 |  +16.53  337 |  Wichita St.
 134  Javan Buchanan            =  +3.20      174  |   +1.17  532 |   +2.02   91 |  +20.88  173 |  West Virginia
 135  Jordan Butler             =  +3.19      131  |   +1.55  332 |   +1.64  202 |  +20.56  180 |  Furman
 136  Jordan Burks              =  +3.19      235  |   +2.70   41 |   +0.49 1039 |  +20.26  190 |  Oklahoma St.
 137  Samet Yigitoglu           =  +3.18      205  |   +1.60  306 |   +1.58  222 |  +26.81   58 |  Indiana
 138  Tyler Tejada              =  +3.18      212  |   +1.60  305 |   +1.57  225 |  +19.45  215 |  Cincinnati
 139  Daniel Freitag            =  +3.18      213  |   +2.39   85 |   +0.79  744 |  +22.20  140 |  Oregon St.
 140  Chance Mallory            =  +3.17      291  |   +2.68   45 |   +0.49 1044 |  +19.48  213 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jamichael Stillwell       =  +3.16      150  |   +1.37  417 |   +1.78  164 |  +23.03  121 |  Texas Tech
 142  Brian Carter Jr.          =  +3.15      200  |   +1.21  503 |   +1.94  121 |  +11.86  617 |  William & Mary
 143  Leroy Blyden Jr.          =  +3.15      258  |   +1.16  546 |   +1.99  102 |  +18.42  251 |  Kansas
 144  Jesse McCulloch           =  +3.15       90  |   +1.79  232 |   +1.36  323 |  +28.75   37 |  Michigan St.
 145  Moustapha Thiam           =  +3.14      196  |   +1.77  240 |   +1.37  318 |  +13.92  471 |  Michigan
 146  Lucas Morillo             =  +3.14       81  |   +1.81  222 |   +1.33  333 |  +44.83    1 |  Illinois
 147  Isiah Harwell             =  +3.13      227  |   +2.32  101 |   +0.80  721 |  +12.88  531 |  Gonzaga
 148  Antwone Woolfolk          =  +3.12      186  |   +0.97  687 |   +2.15   65 |  +16.83  327 |  Miami (OH)
 149  Armelo Boone              =  +3.12      209  |   +0.86  797 |   +2.26   55 |   +8.45  861 |  Western Ky.
 150  Elijah Williams           =  +3.10      189  |   +2.29  108 |   +0.81  712 |  +20.42  183 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Churchill Abass           =  +3.10      124  |   +2.62   51 |   +0.47 1061 |  +18.98  232 |  UCF
 152  Sadiq White Jr.           =  +3.09      203  |   +1.30  460 |   +1.80  160 |  +14.60  425 |  Syracuse
 153  Chase McCarty             =  +3.09      162  |   +1.12  568 |   +1.97  108 |  +25.82   71 |  Houston
 154  Andrija Jelavic           =  +3.08      214  |   +1.80  226 |   +1.28  352 |  +16.13  350 |  Ohio St.
 155  John Blackwell            =  +3.08      259  |   +1.01  659 |   +2.07   79 |  +17.00  318 |  Duke
 156  DJ Thomas                 =  +3.07      231  |   +0.41 1205 |   +2.66   23 |  +17.39  293 |  TCU
 157  MJ Collins                =  +3.06      238  |   +1.58  315 |   +1.48  262 |  +18.13  268 |  Cincinnati
 158  Isaac Garrett             =  +3.06      249  |   +2.15  134 |   +0.91  620 |  +18.58  245 |  High Point
 159  Solomon Callaghan         =  +3.06      243  |   +2.15  135 |   +0.91  626 |  +24.00   99 |  Utah St.
 160  BJ Davis                  =  +3.05      302  |   +0.91  752 |   +2.14   66 |  +10.00  748 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Brandon Bass Jr.          =  +3.04      167  |   +2.38   89 |   +0.66  844 |  +23.81  105 |  Florida St.
 162  JJ Mandaquit              =  +3.04      321  |   +1.29  472 |   +1.75  172 |  +14.56  428 |  Arizona
 163  Dante Allen               =  +3.03      305  |   +1.56  325 |   +1.47  268 |  +22.85  124 |  Miami (FL)
 164  Kur Teng                  =  +3.03      141  |   +2.47   75 |   +0.56  960 |  +23.80  106 |  Michigan St.
 165  Tamin Lipsey              =  +3.03      246  |   -0.48 2237 |   +3.51    5 |  +17.65  287 |  Iowa St.
 166  Dame Sarr                 =  +3.03      240  |   +0.96  698 |   +2.06   83 |  +18.15  267 |  Duke
 167  Thomas Dowd               =  +3.02      206  |   +0.39 1233 |   +2.63   26 |  +15.72  370 |  Auburn
 168  Nikola Kusturica          =  +3.01      295  |   +1.74  250 |   +1.28  353 |  +19.84  205 |  UCLA
 169  Lateef Patrick Jr         =  +3.01      247  |   +2.62   50 |   +0.38 1170 |  +12.91  529 |  Fordham
 170  Luke Almodovar            =  +3.01      217  |   +2.57   59 |   +0.44 1108 |   +9.38  796 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Jeremiah Wilkinson        =  +3.01      168  |   +0.90  757 |   +2.10   73 |  +22.30  136 |  Arkansas
 172  Rihards Vavers            =  +3.00      304  |   +1.97  167 |   +1.04  521 |   +8.25  875 |  Memphis
 173  Isaia Howard              =  +3.00      161  |   +1.52  352 |   +1.48  260 |  +24.30   95 |  Iowa
 174  Dior Johnson              =  +2.99      304  |   +1.97  165 |   +1.02  541 |   +9.42  793 |  UCF
 175  Anthony Robinson II       =  +2.98      229  |   +1.92  188 |   +1.06  497 |  +20.44  182 |  Florida St.
 176  Jamichael Davis           =  +2.98      160  |   +2.42   81 |   +0.56  957 |  +17.37  295 |  Rutgers
 177  Kalek House               =  +2.98      199  |   +0.88  780 |   +2.10   75 |  +17.32  301 |  Xavier
 178  Kyler Theophile           =  +2.97      209  |   +1.79  237 |   +1.19  416 |  +13.77  482 |  Kennesaw St.
 179  Trey Parker               =  +2.97      192  |   +0.97  691 |   +2.01   97 |  +15.85  359 |  Seton Hall
 180  Mihailo Petrovic          =  +2.97      176  |   +1.10  583 |   +1.87  135 |  +15.39  386 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Markus Burton             =  +2.96      256  |   +1.95  175 |   +1.02  540 |  +23.68  108 |  Indiana
 182  Jaylen Crocker-Johnson    =  +2.96      239  |   +2.88   30 |   +0.08 1581 |  +16.92  322 |  Minnesota
 183  Kingston Tosi             =  +2.95      209  |   +1.72  257 |   +1.23  380 |  +23.54  111 |  Utah St.
 184  Garrett Sundra            =  +2.95      215  |   +1.58  316 |   +1.37  320 |  +13.14  517 |  James Madison
 185  Dylan Mingo               =  +2.95      219  |   +1.52  349 |   +1.43  296 |  +17.86  277 |  Baylor
 186  Oziyah Sellers            =  +2.93      306  |   +1.32  446 |   +1.61  206 |  +12.75  542 |  SMU
 187  Trent Pierce              =  +2.92      234  |   +1.77  241 |   +1.15  442 |  +24.58   88 |  Missouri
 188  Derek Dixon               =  +2.91      327  |   +1.59  311 |   +1.32  336 |  +14.41  436 |  Arizona
 189  Kimani Hamilton           =  +2.91      233  |   +1.31  451 |   +1.60  211 |  +12.94  527 |  Mississippi St.
 190  Keyshawn Hall             =  +2.91      314  |   +2.02  157 |   +0.89  642 |  +18.64  240 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Evan Ipsaro               =  +2.91      209  |   +1.82  219 |   +1.09  481 |  +15.16  397 |  Miami (OH)
 192  Lincoln Williams          =  +2.90      138  |   +2.28  110 |   +0.62  885 |  +29.19   30 |  Illinois
 193  Omari Witherspoon         =  +2.88      198  |   +0.23 1395 |   +2.65   24 |  +22.41  133 |  George Washington
 194  Davi Remagen              =  +2.87      205  |   +1.67  278 |   +1.20  401 |  +10.88  679 |  UT Martin
 195  Preston Edmead            =  +2.87      264  |   +2.98   27 |   -0.11 1812 |  +18.26  261 |  NC State
 196  Braedan Lue               =  +2.87      144  |   +1.03  633 |   +1.84  144 |  +20.78  176 |  Tennessee
 197  Taj DeGourville           =  +2.87      157  |   +1.17  535 |   +1.70  187 |  +22.15  141 |  Nebraska
 198  Adrien Stevens            =  +2.87      239  |   +1.68  274 |   +1.19  414 |  +14.64  422 |  Marquette
 199  Isaiah Denis              =  +2.85      113  |   +1.42  392 |   +1.43  297 |  +21.36  159 |  North Carolina
 200  Tyler Betsey              =  +2.85      249  |   +2.69   42 |   +0.15 1475 |  +17.08  313 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Thierry Darlan            =  +2.85      200  |   +2.53   63 |   +0.31 1256 |  +13.84  475 |  Santa Clara
 202  Juan Fernández            =  +2.84      195  |   +1.77  244 |   +1.07  489 |  +17.60  290 |  South Carolina
 203  Miles Sadler              =  +2.84      243  |   +1.99  162 |   +0.85  675 |  +15.85  360 |  West Virginia
 204  Jasper Johnson            =  +2.84      159  |   +0.97  689 |   +1.87  137 |  +15.78  366 |  Oregon
 205  Antwane Daniels           =  +2.84      132  |   +0.60 1007 |   +2.24   56 |  +17.17  306 |  Kennesaw St.
 206  Alex Condon               =  +2.84      257  |   +1.45  373 |   +1.39  311 |  +11.24  652 |  Florida
 207  Connor May                =  +2.83      140  |   +0.90  758 |   +1.93  122 |  +10.84  681 |  Yale
 208  Gavin Walsh               =  +2.83      281  |   +2.70   40 |   +0.13 1508 |  +11.71  627 |  UNCW
 209  Zymicah Wilkins           =  +2.83      123  |   +2.62   52 |   +0.21 1382 |  +27.05   52 |  NC State
 210  Zak Smrekar               =  +2.82      271  |   +1.60  310 |   +1.23  384 |  +14.77  412 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Arden Conyers             =  +2.82      142  |   +1.18  524 |   +1.63  204 |  +19.08  226 |  Charlotte
 212  François Wibaut           =  +2.81      160  |   +1.37  418 |   +1.44  289 |  +19.87  202 |  Penn St.
 213  Will Hornseth             =  +2.81      207  |   +2.59   57 |   +0.22 1365 |  +25.33   75 |  Utah St.
 214  Quentin Jones             =  +2.81      287  |   +1.98  163 |   +0.83  693 |  +11.11  660 |  Saint Louis
 215  Dillon Battie             =  +2.80      228  |   +2.33  100 |   +0.47 1056 |  +15.13  399 |  Wichita St.
 216  Jason Crowe Jr            =  +2.79      278  |   +1.82  217 |   +0.97  576 |  +24.37   93 |  Missouri
 217  Tate Sage                 =  +2.79      142  |   +1.30  458 |   +1.49  253 |  +27.02   54 |  Iowa
 218  Austin Rapp               =  +2.79      172  |   +1.49  359 |   +1.30  347 |  +18.50  248 |  Wisconsin
 219  Delrecco Gillespie        =  +2.79      223  |   +1.51  353 |   +1.27  354 |  +22.86  123 |  Houston
 220  Latrell Davis             =  +2.77      267  |   +2.31  106 |   +0.47 1067 |  +14.14  450 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Sam Alexis                =  +2.77      164  |   +1.50  358 |   +1.27  356 |  +25.17   78 |  Indiana
 222  KJ Lewis                  =  +2.77      244  |   +1.30  455 |   +1.46  272 |  +19.65  210 |  Southern California
 223  Tru Washington            =  +2.75      264  |   +0.69  919 |   +2.06   85 |  +14.41  435 |  Xavier
 224  Shaun Arnold              =  +2.75      186  |   +1.10  581 |   +1.65  200 |  +15.06  401 |  Tennessee Tech
 225  Latrell Allmond           =  +2.74      137  |   +1.17  534 |   +1.57  224 |  +25.57   72 |  Oklahoma St.
 226  Lachlan Crate             =  +2.73      181  |   +0.79  841 |   +1.94  115 |  +23.89  102 |  Murray St.
 227  Jayden Leverett           =  +2.73       78  |   +1.22  501 |   +1.51  246 |  +37.06    4 |  Vanderbilt
 228  Robert Miller III         =  +2.73      182  |   +1.57  322 |   +1.15  438 |  +25.92   69 |  Miami (FL)
 229  Roko Prkačin              =  +2.72      232  |   +1.66  286 |   +1.07  494 |  +16.35  343 |  Penn St.
 230  Armoni Zeigler            =  +2.71      283  |   +0.96  703 |   +1.75  173 |  +13.70  485 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Amadou Seini              =  +2.70      125  |   +0.81  826 |   +1.89  131 |  +24.03   98 |  West Virginia
 232  Jakai Newton              =  +2.70      238  |   +0.82  822 |   +1.88  133 |   +9.58  778 |  UMass Lowell
 233  Chauncey Wiggins          =  +2.70      113  |   +1.82  218 |   +0.87  657 |  +16.30  345 |  Gonzaga
 234  Jack Stanton              =  +2.69      205  |   +1.54  336 |   +1.15  440 |   +9.06  819 |  Princeton
 235  Kamai Samuels             =  +2.69      220  |   +2.08  148 |   +0.62  886 |  +13.99  465 |  Tennessee Tech
 236  Matas Deniusas            =  +2.68      216  |   +1.73  252 |   +0.95  586 |  +19.84  204 |  Rhode Island
 237  Tyler Boston              =  +2.68      258  |   +0.01 1662 |   +2.67   22 |  +15.50  382 |  Seattle U
 238  Brock Harding             =  +2.65      315  |   +1.90  194 |   +0.75  760 |  +12.46  560 |  TCU
 239  Layne Taylor              =  +2.65      313  |   +1.28  474 |   +1.36  322 |   +8.95  829 |  Arkansas St.
 240  Johann Grünloh            =  +2.64      304  |   +1.06  607 |   +1.58  218 |  +18.26  262 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Elias Rapieque            =  +2.64      132  |   +0.09 1562 |   +2.55   30 |  +12.57  553 |  Loyola Chicago
 242  Aaron McGee               =  +2.63      214  |   +1.70  265 |   +0.93  607 |  +14.37  437 |  Arkansas St.
 243  Marcus Scurry             =  +2.63      142  |   +2.32  102 |   +0.31 1260 |  +13.16  516 |  SFA
 244  Keitenn Bristow           =  +2.62      146  |   +1.21  512 |   +1.41  301 |  +16.98  319 |  Alabama
 245  Christian Gurdak          =  +2.61      198  |   +2.15  133 |   +0.46 1069 |  +12.77  540 |  Rutgers
 246  Josh Hubbard              =  +2.61      295  |   +1.38  407 |   +1.23  383 |  +10.12  736 |  Mississippi St.
 247  Jacobe Coleman            =  +2.61      219  |   +0.94  729 |   +1.67  195 |   +0.86 1523 |  Sam Houston
 248  Taylen Kinney             =  +2.60      231  |   +1.36  425 |   +1.24  373 |  +18.77  235 |  Kansas
 249  Benjamin Bill             =  +2.60      239  |   +1.75  249 |   +0.85  674 |  +15.85  361 |  St. Bonaventure
 250  Blake Ellwein             =  +2.59       77  |   +1.01  662 |   +1.58  217 |  +25.41   74 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Trent Perry               =  +2.59      274  |   +0.15 1488 |   +2.44   36 |  +20.94  171 |  UCLA
 252  Gavin Hightower           =  +2.58      189  |   -1.07 2790 |   +3.64    2 |  +13.91  472 |  Providence
 253  Benjamin Ahmed            =  +2.57      122  |   +0.94  720 |   +1.63  205 |  +27.33   48 |  Oklahoma St.
 254  Chance Gladden            =  +2.57      243  |   +3.45   13 |   -0.88 2657 |  +14.49  432 |  San Diego St.
 255  Ethan Roberts             =  +2.57      266  |   +0.99  678 |   +1.58  219 |  +14.91  406 |  Notre Dame
 256  Karson Templin            =  +2.56      190  |   +1.42  398 |   +1.15  447 |  +22.61  129 |  Utah St.
 257  Anthony Felesi            =  +2.56      268  |   +0.15 1481 |   +2.40   40 |  +17.79  280 |  Oklahoma St.
 258  Jackson McAndrew          =  +2.55      193  |   +2.60   55 |   -0.05 1750 |  +13.36  507 |  Creighton
 259  Eduardo Klafke            =  +2.55      266  |   +2.74   38 |   -0.19 1890 |  +15.66  374 |  Butler
 260  George Kimble III         =  +2.55      144  |   +1.10  582 |   +1.45  281 |  +17.34  297 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Braeden Carrington        =  +2.55      223  |   +1.71  263 |   +0.84  686 |  +14.65  421 |  Wisconsin
 262  Kristian Payne            =  +2.54      123  |   +0.83  816 |   +1.72  179 |  +14.34  438 |  CSU Bakersfield
 263  Wes Enis                  =  +2.54      326  |   +2.13  143 |   +0.41 1147 |   +8.64  848 |  Creighton
 264  Andrea Holden             =  +2.53      203  |   +1.29  463 |   +1.23  381 |  +16.57  335 |  Wright St.
 265  Tristan Reed              =  +2.53      162  |   +1.72  258 |   +0.81  714 |  +14.88  407 |  Mississippi St.
 266  Dimp Pernell              =  +2.52      239  |   +1.06  609 |   +1.46  270 |  +22.31  135 |  Texas St.
 267  Ismaila Diagne            =  +2.52      205  |   +1.38  414 |   +1.15  445 |  +10.93  676 |  San Francisco
 268  Nikos Chitikoudis         =  +2.52      149  |   +0.26 1368 |   +2.26   54 |  +19.69  208 |  Xavier
 269  Fredrick King             =  +2.52      127  |   +1.93  182 |   +0.58  924 |  +14.95  405 |  Creighton
 270  Rylan Griffen             =  +2.50      219  |   +0.42 1191 |   +2.08   76 |  +13.89  473 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Blake Harper              =  +2.50      240  |   +1.80  224 |   +0.69  820 |  +11.05  664 |  VCU
 272  Daniel Culberson          =  +2.50      113  |   +1.28  481 |   +1.22  388 |  +14.26  441 |  CSUN
 273  Damari Wheeler-Thomas     =  +2.50      300  |   +2.08  147 |   +0.41 1141 |  +11.13  658 |  Boise St.
 274  Christian Collins         =  +2.49      129  |   +1.62  299 |   +0.88  654 |  +24.08   97 |  Southern California
 275  Jackson Fields            =  +2.49      239  |   +1.92  186 |   +0.56  946 |  +12.77  539 |  Georgia Tech
 276  Marcus Millender          =  +2.49      246  |   +2.02  156 |   +0.46 1068 |  +12.67  545 |  Georgia
 277  Chris Tadjo               =  +2.48      183  |   +0.73  886 |   +1.75  171 |  +16.02  353 |  Santa Clara
 278  Lefteris Liotopoulos      =  +2.48      168  |   +0.79  838 |   +1.68  191 |  +21.19  161 |  St. John's (NY)
 279  Garwey Dual               =  +2.47      156  |   +1.78  239 |   +0.69  821 |  +11.91  611 |  Syracuse
 280  Kolby King                =  +2.47      143  |   +1.36  426 |   +1.11  468 |  +17.05  314 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jalen Cox                 =  +2.47      125  |   +0.34 1286 |   +2.13   71 |  +26.55   60 |  Southern California
 282  Kamrin Oriol              =  +2.47      140  |   +1.63  293 |   +0.83  691 |  +17.14  310 |  Akron
 283  Aiden Sherrell            =  +2.46      260  |   +1.29  464 |   +1.17  423 |  +24.10   96 |  Indiana
 284  Amari Evans               =  +2.46      174  |   +2.06  151 |   +0.41 1148 |  +26.09   66 |  Texas
 285  Ilias Kamardine           =  +2.46      225  |   -0.12 1815 |   +2.59   27 |  +18.32  258 |  Ole Miss
 286  Emmanuel Manyuon          =  +2.46      254  |   +0.13 1504 |   +2.33   48 |   +9.93  755 |  Marshall
 287  Silas Demary Jr.          =  +2.46      235  |   +1.61  304 |   +0.85  672 |  +12.20  584 |  UConn
 288  Jayden Reid               =  +2.46      346  |   +1.47  368 |   +0.99  569 |   +6.24 1021 |  Memphis
 289  Ahmad Nowell              =  +2.45      170  |   +2.00  160 |   +0.45 1093 |  +15.18  396 |  VCU
 290  Jahari Long               =  +2.45      256  |   +0.69  920 |   +1.76  169 |  +14.10  454 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  DeShawn Harris-Smith      =  +2.44      261  |   +1.14  554 |   +1.30  345 |   +6.89  970 |  Delaware
 292  Mantas Juzenas            =  +2.44      351  |   +2.33   98 |   +0.10 1543 |  +10.53  705 |  Saint Mary's (CA)
 293  Damarius Owens            =  +2.44      130  |   +1.19  522 |   +1.25  369 |  +21.62  150 |  Marquette
 294  Jonah Hinton              =  +2.44      265  |   +1.70  264 |   +0.73  780 |  +17.34  298 |  Rhode Island
 295  Aidan Mahaney             =  +2.43      157  |   +2.12  144 |   +0.30 1267 |  +17.16  307 |  UC Santa Barbara
 296  Landen Joseph             =  +2.42      238  |   +1.03  639 |   +1.40  306 |  +10.53  706 |  Dayton
 297  Caden Hinker              =  +2.42      164  |   +2.29  109 |   +0.13 1504 |  +18.80  234 |  Lamar University
 298  Xaivian Lee               =  +2.42      203  |   +0.02 1644 |   +2.40   42 |  +12.22  582 |  Gonzaga
 299  Kash Polk                 =  +2.42      157  |   +1.13  560 |   +1.28  350 |   +9.20  808 |  Jacksonville St.
 300  Jared Turner              =  +2.41      201  |   +1.81  220 |   +0.60  902 |  +12.06  595 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Tom Koppens               =  +2.41      209  |   +2.22  123 |   +0.18 1429 |   +8.74  844 |  CSU Bakersfield
 302  Kahmare Holmes            =  +2.40      150  |   +1.26  491 |   +1.14  450 |  +21.79  148 |  DePaul
 303  Ben Roseborough           =  +2.40      242  |   +1.99  161 |   +0.41 1144 |  +10.55  704 |  Towson
 304  Jordan Ross               =  +2.40      209  |   +1.55  328 |   +0.85  679 |  +11.88  613 |  California
 305  Nick Dorn                 =  +2.40      209  |   +1.14  555 |   +1.26  366 |  +23.89  101 |  Miami (FL)
 306  Cam Hutson                =  +2.40      141  |   +1.85  205 |   +0.55  976 |  +18.38  254 |  Saint Louis
 307  Malik Presley             =  +2.40      110  |   +0.94  728 |   +1.46  276 |  +22.55  130 |  George Mason
 308  Brogan Madson             =  +2.39      153  |   +1.92  187 |   +0.47 1058 |  +11.45  642 |  St. Thomas (MN)
 309  Paul McNeil, Jr.          =  +2.39      284  |   +1.95  172 |   +0.44 1100 |  +16.06  352 |  NC State
 310  Josiah Sanders            =  +2.39       80  |   +1.55  333 |   +0.84  682 |  +12.04  597 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Justin Pippen             =  +2.38      251  |   +2.19  128 |   +0.20 1405 |  +12.21  583 |  Ohio St.
 312  Justin Ray                =  +2.38      228  |   +2.69   43 |   -0.30 2041 |  +12.53  557 |  Wake Forest
 313  Magoon Gwath              =  +2.38      167  |   +0.57 1041 |   +1.82  148 |  +19.43  216 |  DePaul
 314  Brandon Benjamin          =  +2.38      167  |   +0.22 1401 |   +2.15   64 |  +19.06  227 |  Boston College
 315  Eemeli Yalaho             =  +2.38      147  |   +2.30  107 |   +0.08 1587 |  +20.59  178 |  NC State
 316  Kenny Noland              =  +2.38      107  |   +1.08  597 |   +1.29  349 |  +19.93  199 |  Michigan
 317  Koree Cotton              =  +2.37      228  |   +1.00  663 |   +1.37  319 |  +16.66  333 |  DePaul
 318  Dylan Grant               =  +2.37      162  |   +0.24 1382 |   +2.13   69 |  +15.32  391 |  Charlotte
 319  Colin Porter              =  +2.37      107  |   +1.63  292 |   +0.73  777 |  +21.13  165 |  Marquette
 320  Parker Gerrits            =  +2.36      201  |   +1.04  627 |   +1.32  335 |  +18.28  259 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Sebastian Wilkins         =  +2.36      162  |   +0.88  782 |   +1.48  256 |  +18.07  270 |  Duke
 322  Sananda Fru               =  +2.36      210  |   -0.22 1949 |   +2.58   28 |  +16.01  354 |  Marquette
 323  Baraka Okojie             =  +2.36      249  |   +0.45 1158 |   +1.91  127 |  +15.76  367 |  George Mason
 324  Mark Mitchell             =  +2.35      194  |   +1.83  213 |   +0.52  991 |  +26.10   65 |  Missouri
 325  Domen Petrovic            =  +2.35       74  |   +0.41 1210 |   +1.95  114 |  +25.55   73 |  Florida
 326  Tyler Bike                =  +2.35      279  |   -0.15 1855 |   +2.50   34 |   +6.87  973 |  New Hampshire
 327  Vangelis Zougris          =  +2.35      280  |   +2.56   60 |   -0.21 1930 |  +11.67  630 |  Saint Mary's (CA)
 328  Kellen Thames             =  +2.34      200  |   +0.54 1067 |   +1.80  158 |  +14.17  448 |  Saint Louis
 329  Rikus Schulte             =  +2.33      134  |   +1.27  483 |   +1.06  501 |  +17.10  311 |  Fordham
 330  Gavin Ward                =  +2.33      178  |   +1.16  547 |   +1.17  426 |  +10.60  702 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Josiah Moseley            =  +2.30      130  |   -0.38 2142 |   +2.68   21 |  +24.82   85 |  Texas Tech
 332  Luigi Suigo               =  +2.29      200  |   +0.77  853 |   +1.52  241 |  +11.83  619 |  Villanova
 333  Andrija Grbovic           =  +2.29      132  |   +0.86  790 |   +1.43  293 |  +21.14  162 |  Oklahoma St.
 334  Styles Phipps             =  +2.29      225  |   +0.58 1019 |   +1.70  186 |  +14.19  446 |  Nevada
 335  Arness Lawson             =  +2.28      167  |   +1.33  435 |   +0.95  590 |  +13.95  468 |  Duquesne
 336  Mason Bendinger           =  +2.28      142  |   +1.93  185 |   +0.35 1214 |  +13.59  492 |  Western Mich.
 337  Gabriel Pozzato           =  +2.28      158  |   +1.72  260 |   +0.56  945 |  +20.23  191 |  Xavier
 338  Ilija Milijasevic         =  +2.28      212  |   +1.33  439 |   +0.95  588 |  +15.12  400 |  Wright St.
 339  Stas Sivka                =  +2.27      128  |   +1.33  433 |   +0.94  595 |  +14.05  457 |  William & Mary
 340  RJ Smith                  =  +2.27      139  |   +0.39 1231 |   +1.88  134 |  +18.24  263 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Austin Herro              =  +2.26      154  |   +1.56  327 |   +0.70  811 |   +8.91  833 |  St. Thomas (MN)
 342  PJ Haggerty               =  +2.26      290  |   +0.37 1256 |   +1.89  132 |  +13.07  520 |  Texas A&M
 343  Jalen Stokes              =  +2.26      261  |   +1.00  666 |   +1.26  367 |   +7.72  911 |  UC Davis
 344  Joey Chammaa              =  +2.26      272  |   +1.25  497 |   +1.00  557 |   +9.65  771 |  San Jose St.
 345  Isaac Carr                =  +2.25      223  |   +1.06  610 |   +1.19  408 |  +12.28  578 |  Wake Forest
 346  Bobby Durkin              =  +2.25      231  |   +1.02  649 |   +1.23  382 |  +15.36  388 |  Minnesota
 347  Renars Sondors            =  +2.25      121  |   +2.27  112 |   -0.02 1708 |  +20.40  187 |  Wyoming
 348  Owen Foxwell              =  +2.24      237  |   +1.44  384 |   +0.80  719 |  +13.31  509 |  Wisconsin
 349  Seydou Traore             =  +2.24      161  |   +0.68  923 |   +1.56  229 |  +16.96  320 |  West Virginia
 350  Jalen Haynes              =  +2.24      262  |   +1.53  341 |   +0.70  810 |   +7.41  938 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Jason Schofield           =  +2.23      170  |   +1.52  347 |   +0.71  799 |  +11.03  666 |  Loyola Chicago
 352  JJ Andrews                =  +2.23      149  |   +1.26  489 |   +0.97  574 |  +17.03  316 |  Arkansas
 353  Brett Decker Jr.          =  +2.23      209  |   +1.89  198 |   +0.34 1220 |  +17.71  283 |  Baylor
 354  Christian Bliss           =  +2.22      186  |   +0.36 1276 |   +1.87  136 |  +13.56  493 |  Stanford
 355  Jahnathan Lamothe         =  +2.22      219  |   +0.74  878 |   +1.49  254 |  +10.79  684 |  UNCW
 356  Jordan Pope               =  +2.22      251  |   +1.42  397 |   +0.80  720 |  +14.61  423 |  Texas A&M
 357  Abass Bodija              =  +2.21      215  |   -0.06 1739 |   +2.27   53 |  +10.98  673 |  Fordham
 358  Ege Demir                 =  +2.21      131  |   +1.21  511 |   +1.01  553 |  +15.48  384 |  Duquesne
 359  Joe Sterling              =  +2.21      124  |   +1.66  283 |   +0.55  971 |  +26.89   56 |  Texas
 360  Braden Hausen             =  +2.21      255  |   +0.70  909 |   +1.51  245 |  +15.32  390 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Josiah Lake II            =  +2.21      269  |   +1.36  421 |   +0.85  681 |  +18.16  266 |  Oregon St.
 362  Cole Franklin             =  +2.21      179  |   +1.04  628 |   +1.17  425 |   +9.87  758 |  North Texas
 363  Leon Bond III             =  +2.20       92  |   +0.45 1161 |   +1.76  170 |  +23.59  110 |  Iowa St.
 364  Cavin Holden              =  +2.20      205  |   +1.83  215 |   +0.37 1184 |   +4.78 1129 |  Montana St.
 365  Mike McNair, Jr.          =  +2.20      215  |   +2.18  129 |   +0.02 1656 |  +10.66  698 |  Maryland
 366  Zayden High               =  +2.20      235  |   +0.81  824 |   +1.38  312 |  +16.13  351 |  South Fla.
 367  Isaac Williams            =  +2.19      209  |   +0.66  949 |   +1.54  237 |  +16.30  347 |  Baylor
 368  Dillan Shaw               =  +2.19      273  |   +1.38  411 |   +0.82  710 |  +14.33  439 |  Arizona St.
 369  Kyan Evans                =  +2.19      276  |   +0.95  711 |   +1.23  379 |  +13.36  508 |  Minnesota
 370  Noah Taitz                =  +2.19      152  |   +0.76  862 |   +1.43  294 |   +3.15 1292 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Jarin Stevenson           =  +2.18      200  |   +0.70  912 |   +1.48  261 |  +10.98  674 |  North Carolina
 372  Leonardo Marangon         =  +2.17      157  |   +0.72  896 |   +1.45  278 |  +12.53  556 |  Providence
 373  Jacolb Fredson-Cole       =  +2.17      238  |   +1.91  193 |   +0.26 1321 |   +7.82  906 |  Georgia St.
 374  Joel Foxwell              =  +2.17      263  |   +1.16  538 |   +1.01  552 |  +14.68  419 |  Arizona St.
 375  Tyshawn Archie            =  +2.17      103  |   +1.14  556 |   +1.03  532 |  +27.13   51 |  Texas A&M
 376  Alex Samodurov            =  +2.16       95  |   +0.95  708 |   +1.21  395 |  +21.89  145 |  North Carolina
 377  Kayden Mingo              =  +2.16      256  |   +1.53  342 |   +0.63  875 |  +12.64  549 |  Baylor
 378  ZZ Clark                  =  +2.16      159  |   +1.02  647 |   +1.13  462 |  +10.74  690 |  William & Mary
 379  Brooks Bahr               =  +2.16      135  |   +1.11  573 |   +1.04  515 |  +19.16  223 |  BYU
 380  Braden East               =  +2.16      122  |   +1.15  550 |   +1.01  551 |  +27.55   47 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Gicarri Harris            =  +2.16      195  |   +1.66  285 |   +0.49 1033 |  +12.10  591 |  Purdue
 382  Garret Dutro              =  +2.15       71  |   +0.94  726 |   +1.21  392 |  +14.55  429 |  Montana
 383  Kaden Gumbs               =  +2.15      210  |   +1.06  606 |   +1.08  483 |  +22.00  143 |  Texas St.
 384  Trent Lincoln             =  +2.14      118  |   +0.84  805 |   +1.30  344 |  +22.65  127 |  TCU
 385  Jacob Lanier              =  +2.14      101  |   +1.13  559 |   +1.01  550 |  +27.57   46 |  Nebraska
 386  Bryson Tiller             =  +2.14      243  |   +1.15  549 |   +0.98  570 |  +22.72  126 |  Missouri
 387  Michael Cooper            =  +2.13      215  |   +1.09  593 |   +1.04  519 |  +10.36  722 |  California
 388  Nick Janowski             =  +2.13      271  |   +0.59 1018 |   +1.54  233 |  +14.03  460 |  Davidson
 389  Zaide Lowery              =  +2.13      164  |   -0.17 1884 |   +2.30   50 |  +12.41  568 |  Dayton
 390  Myles Colvin              =  +2.13      173  |   +1.30  459 |   +0.83  698 |  +17.48  291 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Semaj Stampley            =  +2.12      145  |   +2.33   99 |   -0.21 1924 |  +13.04  522 |  South Dakota St.
 392  Sebastian Rancik          =  +2.12      304  |   +2.52   67 |   -0.39 2151 |  +16.89  324 |  Florida St.
 393  Brayden Gross             =  +2.12      186  |   +2.48   72 |   -0.36 2121 |   +7.95  894 |  NIU
 394  Aleksa Milenkovic         =  +2.11       94  |   +1.09  590 |   +1.02  536 |  +12.01  601 |  California Baptist
 395  Marcus Spears Jr.         =  +2.11      200  |   +0.40 1225 |   +1.71  182 |  +21.48  156 |  Texas
 396  Tyler Johnson             =  +2.10      206  |   +0.46 1145 |   +1.65  201 |  +13.65  487 |  Virginia Tech
 397  Jason Jakstys             =  +2.10       77  |   +1.70  266 |   +0.40 1155 |  +37.50    3 |  Illinois
 398  Dez White                 =  +2.09      128  |   +1.52  351 |   +0.58  928 |  +10.04  745 |  Temple
 399  Ousmane Ndiaye            =  +2.09      148  |   +1.90  196 |   +0.20 1408 |  +11.42  643 |  Kentucky
 400  Khaden Bennett            =  +2.09      228  |   +1.67  282 |   +0.43 1122 |  +16.51  338 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Christian Hammond         =  +2.09      216  |   +2.03  154 |   +0.06 1603 |  +17.15  309 |  NC State
 402  Jordan Frison             =  +2.09      231  |   +1.86  203 |   +0.23 1354 |  +13.31  510 |  Wichita St.
 403  Alvaro Folgueiras         =  +2.09      236  |   +1.63  290 |   +0.45 1082 |  +10.77  688 |  Louisville
 404  Mackenzie Mgbako          =  +2.09      256  |   +0.29 1343 |   +1.79  161 |  +14.66  420 |  Texas A&M
 405  Trey Green                =  +2.09      268  |   +2.14  137 |   -0.05 1755 |  +10.07  742 |  Saint Louis
 406  Lovro Urbiha              =  +2.08      201  |   +0.89  763 |   +1.19  411 |  +18.89  233 |  George Washington
 407  Dorian Finister           =  +2.08      183  |   +0.40 1216 |   +1.68  193 |  +11.34  648 |  Charlotte
 408  Peyton Law                =  +2.08      161  |   +0.72  891 |   +1.35  325 |   +9.46  791 |  South Alabama
 409  Rubén Prey                =  +2.08      269  |   +0.88  776 |   +1.20  405 |  +16.80  328 |  St. John's (NY)
 410  Martin Kalu               =  +2.07      172  |   +1.06  611 |   +1.01  543 |   +9.31  800 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Ari Fulton                =  +2.06      245  |   +0.86  795 |   +1.21  396 |  +14.49  431 |  St. Bonaventure
 412  Will Heimbrodt            =  +2.06      268  |   +0.37 1251 |   +1.69  189 |  +14.03  459 |  Seattle U
 413  Eric Dibami               =  +2.06      120  |   +1.16  543 |   +0.90  629 |  +18.10  269 |  UC Santa Barbara
 414  Tim Ibukunoluwa           =  +2.06      329  |   +1.80  227 |   +0.26 1322 |   +5.24 1103 |  Siena
 415  Dorian Grosber            =  +2.06      318  |   +1.47  369 |   +0.60  908 |   +2.01 1413 |  Northeastern
 416  Terry Copeland Jr.        =  +2.06      125  |   +0.46 1141 |   +1.60  210 |  +17.35  296 |  Seton Hall
 417  Aiden Argabright          =  +2.05      271  |   +1.13  562 |   +0.92  615 |   +8.34  867 |  Richmond
 418  Jax Kerr                  =  +2.05      133  |   +1.57  320 |   +0.48 1054 |  +17.97  272 |  Saint Louis
 419  Trevan Leonhardt          =  +2.05      165  |   +1.80  225 |   +0.25 1332 |  +20.09  193 |  Nebraska
 420  Kory Mincy                =  +2.05      225  |   +1.09  587 |   +0.96  583 |  +14.78  409 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Tahj Staveskie            =  +2.05      214  |   +0.21 1416 |   +1.84  141 |  +11.77  622 |  Akron
 422  Blue Cain                 =  +2.05      280  |   +1.34  431 |   +0.71  801 |  +10.41  719 |  Georgia
 423  Bol Agu                   =  +2.05      174  |   +0.29 1349 |   +1.76  166 |   +3.67 1234 |  FDU
 424  Ade Popoola               =  +2.04      234  |   +1.21  508 |   +0.83  696 |  +13.86  474 |  DePaul
 425  Ahmere Carson             =  +2.04      213  |   +0.88  778 |   +1.16  433 |   +0.19 1587 |  Green Bay
 426  Chadlyn Traylor           =  +2.04      195  |   +1.43  391 |   +0.61  893 |  +16.49  339 |  Wright St.
 427  Dominick Stewart          =  +2.03      264  |   +1.38  412 |   +0.66  851 |   +8.09  885 |  Richmond
 428  Jayden Jones              =  +2.03      145  |   +0.43 1175 |   +1.60  209 |   -1.66 1761 |  Tennessee St.
 429  Shon Abaev                =  +2.02      190  |   +0.86  787 |   +1.16  435 |  +21.95  144 |  Florida St.
 430  Carmelo Pacheco           =  +2.02      179  |   +2.54   61 |   -0.52 2290 |   +9.58  779 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Justin Neely              =  +2.02      148  |   +2.42   82 |   -0.40 2156 |  +11.47  641 |  Colorado
 432  DeWayne Brown II          =  +2.02      245  |   +0.11 1529 |   +1.90  128 |  +11.92  609 |  Tennessee
 433  Jake Wilkins              =  +2.02      188  |   +1.61  300 |   +0.40 1154 |  +11.99  604 |  California
 434  Martin Kheil              =  +2.02      133  |   +0.20 1425 |   +1.81  150 |  +10.77  687 |  Iona
 435  Talis Soulhac             =  +2.01      211  |   +0.28 1352 |   +1.73  175 |  +19.85  203 |  Murray St.
 436  Darin Smith, Jr.          =  +2.00      143  |   +2.13  139 |   -0.14 1835 |  +15.71  372 |  Rutgers
 437  Mekhi Wallace             =  +1.99       74  |   +1.02  655 |   +0.98  571 |   +5.27 1101 |  A&M-Corpus Christi
 438  Caden Wilkins             =  +1.99      169  |   +1.79  236 |   +0.21 1386 |   +9.03  823 |  St. Thomas (MN)
 439  Donovan Atwell            =  +1.99      204  |   +0.23 1394 |   +1.76  167 |  +15.47  385 |  Texas Tech
 440  Zach Philipkoski          =  +1.99      253  |   +1.40  403 |   +0.59  912 |  +14.32  440 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Roman Siulepa             =  +1.99      138  |   +0.33 1295 |   +1.66  198 |  +21.50  154 |  Ole Miss
 442  Miles Byrd                =  +1.99      302  |   +0.19 1449 |   +1.80  156 |   +7.55  925 |  Providence
 443  Cord Stansberry           =  +1.99       66  |   +1.36  424 |   +0.63  871 |  +34.10    7 |  Missouri
 444  Yanis Bamba               =  +1.98      152  |   -0.23 1964 |   +2.22   58 |   +3.52 1249 |  Maine
 445  Christian Jeffrey         =  +1.98      165  |   -0.08 1763 |   +2.07   80 |  +10.49  709 |  Loyola Chicago
 446  Azavier Robinson          =  +1.98      177  |   +2.40   83 |   -0.42 2180 |  +21.89  146 |  UCLA
 447  Ishan Sharma              =  +1.98      266  |   +1.47  366 |   +0.51 1017 |  +10.04  746 |  Saint Louis
 448  Tristan Beckford          =  +1.98      234  |   +1.69  268 |   +0.29 1291 |   +7.51  929 |  Bowling Green
 449  Caleb Williams            =  +1.98      145  |   +1.39  405 |   +0.58  918 |  +13.92  470 |  Auburn
 450  Mike Nwoko                =  +1.97      209  |   +0.96  697 |   +1.01  548 |  +14.55  430 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Elijah Crawford           =  +1.97      259  |   +1.21  505 |   +0.76  758 |  +10.47  713 |  Villanova
 452  Nate Pickens              =  +1.97      146  |   +0.72  895 |   +1.25  370 |  +18.50  249 |  BYU
 453  Cooper Bowser             =  +1.97      212  |   +0.22 1405 |   +1.75  174 |  +13.23  514 |  Arkansas
 454  Dominic Eason             =  +1.97      122  |   +0.93  736 |   +1.03  526 |  +18.35  257 |  Lamar University
 455  Emmanuel Kanga            =  +1.97      188  |   +0.59 1011 |   +1.37  316 |  +16.39  340 |  George Mason
 456  Tomislav Buljan           =  +1.96      186  |   +1.45  377 |   +0.52 1003 |  +11.71  626 |  Maryland
 457  Kennard Davis Jr.         =  +1.96      236  |   +0.95  707 |   +1.01  549 |  +21.38  158 |  Missouri
 458  Mading Kuany              =  +1.96       91  |   +0.76  858 |   +1.20  404 |  +19.04  228 |  Georgia
 459  Promis N'Landu            =  +1.96      148  |   +0.66  943 |   +1.30  346 |  +23.26  116 |  George Washington
 460  Juslin Bodo Bodo          =  +1.96      134  |   +1.32  444 |   +0.64  866 |  +20.00  197 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Caleb Sanders             =  +1.95      287  |   +2.35   94 |   -0.40 2157 |   +8.10  883 |  Tennessee Tech
 462  Torey Alston              =  +1.95      196  |   +2.78   34 |   -0.83 2612 |  +11.99  605 |  VCU
 463  Baba Oladotun             =  +1.95      145  |   +0.63  975 |   +1.32  337 |  +13.52  498 |  Maryland
 464  Drew Fielder              =  +1.95      191  |   +1.86  202 |   +0.09 1572 |   +9.50  787 |  Alabama
 465  Riley Allenspach          =  +1.95       99  |   +1.72  259 |   +0.23 1360 |  +22.51  131 |  Cincinnati
 466  Zvonimir Ivisic           =  +1.94      115  |   +0.37 1254 |   +1.57  226 |  +27.32   49 |  Illinois
 467  David Douglas Jr.         =  +1.94      280  |   +2.44   79 |   -0.49 2261 |   +6.67  991 |  NIU
 468  Will Garlock              =  +1.94      116  |   +0.95  714 |   +0.99  566 |  +16.92  321 |  Wisconsin
 469  Aziz Olajuwon             =  +1.94      228  |   +1.63  291 |   +0.30 1271 |   +9.81  760 |  Stanford
 470  Zacch Wiggins             =  +1.93      243  |   +1.12  566 |   +0.81  716 |   +9.27  805 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Jaxon Kohler              =  +1.92      210  |   +2.16  130 |   -0.24 1963 |  +16.34  344 |  BYU
 472  Isaiah West               =  +1.92      176  |   +0.20 1429 |   +1.72  178 |   +7.95  896 |  Belmont
 473  Jahmere Tripp             =  +1.92      195  |   +1.67  275 |   +0.24 1338 |  +17.84  278 |  Rhode Island
 474  Elijah Fisher             =  +1.91      255  |   +1.05  615 |   +0.86  666 |  +10.04  744 |  Seton Hall
 475  Braeden Smith             =  +1.91      331  |   +2.21  126 |   -0.30 2037 |  +11.57  639 |  Notre Dame
 476  Reed Bailey               =  +1.91      111  |   +0.33 1305 |   +1.58  220 |  +22.61  128 |  St. John's (NY)
 477  London Jemison            =  +1.91      145  |   +1.91  192 |   -0.00 1681 |  +16.80  329 |  Alabama
 478  Xzayvier Brown            =  +1.91      217  |   +0.93  733 |   +0.97  573 |   +9.32  799 |  Oklahoma
 479  Divine Ugochukwu          =  +1.91      192  |   +0.20 1428 |   +1.70  185 |  +21.58  152 |  LSU
 480  Preston Squire            =  +1.90      225  |   +0.33 1302 |   +1.57  227 |   +7.81  908 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Patton Pinkins            =  +1.90      211  |   +0.38 1247 |   +1.52  239 |  +18.40  253 |  Ole Miss
 482  Darius Bivins             =  +1.90      261  |   +1.27  484 |   +0.63  876 |  +10.74  691 |  Saint Mary's (CA)
 483  Patrick Wessler           =  +1.89      282  |   +1.85  207 |   +0.04 1623 |   +9.68  768 |  UNCW
 484  Adam Olsen                =  +1.89      189  |   +0.89  768 |   +1.00  560 |  +12.11  590 |  Auburn
 485  Miles Heide               =  +1.89      156  |   +0.42 1196 |   +1.47  267 |  +14.47  433 |  Virginia Tech
 486  Teodor Simic              =  +1.88      140  |   +0.73  888 |   +1.16  434 |   +9.53  784 |  UT Arlington
 487  Kaspar Sepp               =  +1.88      169  |   +1.33  434 |   +0.55  970 |   +9.04  821 |  Cornell
 488  Gavin Sykes               =  +1.88      215  |   +0.62  985 |   +1.26  360 |  +12.07  594 |  TCU
 489  Zach Bleshoy              =  +1.88      222  |   +1.85  204 |   +0.03 1637 |   +7.57  922 |  Chattanooga
 490  Rodney Brown Jr.          =  +1.88      141  |   +0.81  829 |   +1.07  490 |  +13.60  491 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Sharron Young             =  +1.88      226  |   +0.49 1121 |   +1.39  309 |   +3.35 1267 |  Western Ky.
 492  Logan Carey               =  +1.88      126  |   +1.13  563 |   +0.75  768 |  +13.79  480 |  Saint Joseph's
 493  Rowan Brumbaugh           =  +1.87      189  |   +0.83  813 |   +1.04  524 |  +12.45  561 |  SMU
 494  Josh Scovens              =  +1.87      286  |   +0.96  700 |   +0.91  627 |  +12.97  525 |  Davidson
 495  Brenen Lorient            =  +1.87      213  |   +1.66  284 |   +0.21 1390 |  +14.57  427 |  West Virginia
 496  Jackson Keith             =  +1.86      187  |   +0.72  892 |   +1.14  455 |  +14.75  413 |  Davidson
 497  Rakim Chaney              =  +1.86      275  |   +0.91  753 |   +0.95  591 |   +4.46 1159 |  Valparaiso
 498  Nordin Kapic              =  +1.85      249  |   +0.99  677 |   +0.86  663 |   +3.68 1232 |  Campbell
 499  Naithan George            =  +1.85      283  |   +0.64  963 |   +1.21  394 |  +14.61  424 |  Pittsburgh
 500  Jace Whiting              =  +1.84      217  |   +1.45  374 |   +0.39 1163 |  +10.39  721 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Fred Payne                =  +1.84      248  |   +2.79   32 |   -0.95 2725 |   +5.74 1060 |  Oregon
 502  Amani Hansberry           =  +1.84      265  |   +2.32  104 |   -0.48 2248 |  +11.25  651 |  Virginia Tech
 503  RJ Keene                  =  +1.84       69  |   +0.58 1025 |   +1.26  364 |  +27.82   43 |  NC State
 504  Austin Maurer             =  +1.83      224  |   -0.40 2151 |   +2.23   57 |   +8.93  831 |  Stanford
 505  Gavin Gores               =  +1.83      165  |   +0.31 1329 |   +1.52  240 |  +17.65  288 |  Wyoming
 506  Niccolo Moretti           =  +1.82      211  |   +1.55  331 |   +0.28 1305 |  +14.21  442 |  Lamar University
 507  Fawaz "Tacko" Ifaola      =  +1.82      159  |   +1.93  181 |   -0.11 1811 |  +10.62  699 |  Fla. Atlantic
 508  Max Weisbrod              =  +1.82      303  |   +3.73    7 |   -1.90 3188 |   +5.83 1053 |  NIU
 509  Mekhi Mason               =  +1.82      265  |   +1.38  409 |   +0.44 1101 |   +9.18  810 |  San Jose St.
 510  Shane Cherry              =  +1.82      190  |   +1.30  456 |   +0.52 1001 |   +2.36 1381 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Brayden Fagbemi           =  +1.81       97  |   +0.22 1408 |   +1.59  212 |  +16.58  334 |  UC Davis
 512  Jaxon Prunty              =  +1.81      108  |   +1.21  510 |   +0.60  896 |   +8.63  849 |  Western Caro.
 513  Jaylen Harrell            =  +1.81      231  |   +2.39   87 |   -0.58 2364 |   +2.10 1406 |  Washington St.
 514  EJ Horton                 =  +1.81       79  |   -0.36 2113 |   +2.17   61 |  +18.63  241 |  North Texas
 515  Tajh Ariza                =  +1.81      148  |   +0.63  970 |   +1.18  419 |   +7.15  956 |  Oregon
 516  Darrion Williams          =  +1.81      200  |   +1.06  613 |   +0.75  762 |  +15.25  393 |  Texas Tech
 517  Maper Maker               =  +1.81       85  |   +2.20  127 |   -0.39 2149 |  +22.43  132 |  Arkansas
 518  Brant Byers               =  +1.80      199  |   +0.37 1259 |   +1.44  290 |  +13.69  486 |  Penn St.
 519  Connor Igoe               =  +1.80      266  |   -0.19 1892 |   +1.99  103 |   +8.86  834 |  Columbia
 520  Aleksas Bieliauskas       =  +1.80      196  |   +0.54 1072 |   +1.26  363 |  +14.20  444 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Dai Dai Ames              =  +1.80      196  |   +0.96  702 |   +0.84  689 |  +11.87  616 |  Tennessee
 522  Tylik Weeks               =  +1.80      305  |   +0.84  811 |   +0.96  581 |   +5.78 1057 |  Memphis
 523  Hudson Greer              =  +1.80      192  |   +0.22 1412 |   +1.58  221 |   +9.77  763 |  Creighton
 524  Jalen Reece               =  +1.79      125  |   +0.77  851 |   +1.02  539 |  +18.64  239 |  Texas A&M
 525  Qayden Samuels            =  +1.79      182  |   +1.95  171 |   -0.17 1873 |   +9.43  792 |  Alabama
 526  Chris Davis Jr            =  +1.79      279  |   +1.61  302 |   +0.17 1448 |  +12.10  593 |  South Fla.
 527  Quel'Ron House            =  +1.78      191  |   +1.58  319 |   +0.21 1388 |  +16.55  336 |  Texas St.
 528  Pavle Nikolic             =  +1.78      120  |   -0.22 1946 |   +2.00   98 |  +19.48  212 |  Murray St.
 529  Micah Robinson            =  +1.78      316  |   +1.79  234 |   -0.00 1682 |  +10.88  680 |  TCU
 530  Jasen Green               =  +1.78      170  |   +1.60  308 |   +0.18 1440 |   +8.42  862 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Kruz McClure              =  +1.78      202  |   -0.23 1959 |   +2.01   95 |  +15.04  402 |  DePaul
 532  Felix Kossaras            =  +1.78      167  |   -0.03 1707 |   +1.81  152 |  +22.13  142 |  George Washington
 533  Ofri Naveh                =  +1.78      252  |   +0.92  740 |   +0.85  676 |   +3.71 1229 |  Middle Tenn.
 534  Kaden House               =  +1.78      212  |   +1.26  487 |   +0.51 1012 |   +8.08  887 |  Maryland
 535  Mason Williams            =  +1.77      176  |   +1.58  318 |   +0.19 1415 |   +9.53  785 |  Kentucky
 536  Derin Saran               =  +1.77      276  |   +2.49   70 |   -0.73 2519 |   +7.34  942 |  Richmond
 537  Adrian Myers              =  +1.76      207  |   +0.30 1331 |   +1.46  273 |   +9.13  813 |  James Madison
 538  Shane Pendergrass         =  +1.76      133  |   +0.90  759 |   +0.86  662 |  +17.39  294 |  George Mason
 539  Aleks Alston              =  +1.76      162  |   +0.87  784 |   +0.89  644 |   +9.68  769 |  UAB
 540  Keyshuan Tillery          =  +1.76      292  |   +1.09  588 |   +0.67  840 |   +8.04  889 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Jake Ensminger            =  +1.76      295  |   +0.67  936 |   +1.09  477 |   +9.48  789 |  Santa Clara
 542  Adrian Wooley             =  +1.76      275  |   +1.95  174 |   -0.19 1898 |   +9.07  818 |  Louisville
 543  ROBBIE.AVILA              =  +1.76       90  |   +1.94  178 |   -0.19 1891 |   +9.99  749 |  TCU
 544  Jahari Williamson         =  +1.76      211  |   +1.18  528 |   +0.58  931 |   +5.35 1096 |  Pepperdine
 545  Jake Fiegen               =  +1.75      285  |   +0.24 1387 |   +1.52  244 |   +9.97  751 |  Villanova
 546  Noah Barnett              =  +1.75      237  |   +2.50   68 |   -0.74 2538 |   +3.14 1294 |  Vermont
 547  Alex Steen                =  +1.75      164  |   +2.32  103 |   -0.57 2358 |  +19.02  230 |  Florida St.
 548  Christian Brown           =  +1.75       68  |   +0.66  942 |   +1.09  478 |  +29.62   27 |  Ole Miss
 549  Alex Wilkins              =  +1.75      228  |   +1.55  330 |   +0.20 1395 |   +6.45 1002 |  Kentucky
 550  Legend Smiley             =  +1.75      245  |   +2.24  118 |   -0.50 2265 |  +17.86  276 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Khadim Mboup              =  +1.75      157  |   +0.08 1576 |   +1.67  194 |  +16.14  349 |  BYU
 552  Marcus Johnson            =  +1.74      192  |   +1.52  345 |   +0.22 1377 |  +12.66  546 |  South Carolina
 553  Jonathan Barton           =  +1.74      165  |   -0.66 2430 |   +2.40   41 |  +10.52  708 |  Towson
 554  Jaden Henley              =  +1.74      228  |   -0.22 1947 |   +1.96  111 |  +12.80  536 |  Grand Canyon
 555  Gabe Weis                 =  +1.73      104  |   +1.59  312 |   +0.15 1482 |  +10.15  733 |  Western Ky.
 556  Chris Loofe               =  +1.73      168  |   +1.00  668 |   +0.73  776 |  +11.05  665 |  Tulsa
 557  Davion Thompson           =  +1.73      209  |   +1.69  269 |   +0.05 1616 |  +11.85  618 |  Arkansas
 558  Malique Ewin              =  +1.73      199  |   +1.72  253 |   +0.01 1669 |   +6.27 1019 |  Oregon
 559  Arminas Vilkas            =  +1.72      167  |   +1.77  246 |   -0.04 1746 |   +9.29  803 |  UT Martin
 560  Drew Cooper               =  +1.71      111  |   +1.29  471 |   +0.42 1125 |   +2.64 1342 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Benjamin Schuch           =  +1.70       70  |   +1.42  396 |   +0.29 1295 |  +28.01   42 |  New Mexico
 562  Franck Kepnang            =  +1.70       83  |   -0.40 2156 |   +2.11   72 |  +14.02  462 |  Kentucky
 563  Makaih Williams           =  +1.70      172  |   +1.06  612 |   +0.64  858 |  +15.96  356 |  Grand Canyon
 564  James Scott               =  +1.70      247  |   +1.37  415 |   +0.33 1233 |  +10.41  718 |  Georgia
 565  Alex Dickeson             =  +1.70      220  |   +1.09  594 |   +0.61  888 |   +7.98  891 |  Colorado
 566  Pharaoh Compton           =  +1.70      122  |   +1.62  297 |   +0.08 1588 |   +9.57  782 |  Oregon
 567  Chris Johnson             =  +1.70      209  |   +1.42  394 |   +0.28 1306 |  +18.17  265 |  Oregon St.
 568  Nolan Minessale           =  +1.69      146  |   +0.01 1653 |   +1.68  192 |  +16.66  332 |  Marquette
 569  Jaylen Lawal              =  +1.69      201  |   +0.69  917 |   +1.00  562 |   +9.57  783 |  Tulsa
 570  Cade Norris               =  +1.69      251  |   +1.87  200 |   -0.19 1895 |   +2.39 1376 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Ben Defty                 =  +1.68      137  |   +0.59 1008 |   +1.09  479 |  +19.92  200 |  Arizona St.
 572  DeMarcus Surratt          =  +1.68      201  |   +0.97  686 |   +0.71  805 |   +0.01 1605 |  Bellarmine
 573  Cameron Williams          =  +1.68       74  |   +0.44 1171 |   +1.24  372 |  +25.90   70 |  Duke
 574  Miro Little               =  +1.68      143  |   +0.66  938 |   +1.02  542 |  +15.15  398 |  UC Santa Barbara
 575  Ty Owens                  =  +1.68      236  |   +1.48  363 |   +0.20 1400 |   +9.04  820 |  Tennessee Tech
 576  Billy Richmond III        =  +1.67      250  |   +1.16  541 |   +0.51 1008 |  +10.47  714 |  Arkansas
 577  Chris Howell              =  +1.67      156  |   +1.26  492 |   +0.42 1134 |  +13.64  488 |  New Mexico
 578  Brigham Rogers            =  +1.67      239  |   -0.25 1980 |   +1.91  126 |  +18.99  231 |  Murray St.
 579  Elisee Assui              =  +1.66      213  |   +1.36  422 |   +0.30 1279 |  +15.66  376 |  Florida St.
 580  Mark Morano               =  +1.65      146  |   +0.05 1614 |   +1.61  207 |  +17.31  302 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Kobe McDowell-White       =  +1.65      266  |   +1.68  270 |   -0.03 1716 |   +5.19 1106 |  Chattanooga
 582  Corey Stephenson          =  +1.65      205  |   -0.12 1819 |   +1.78  165 |  +16.38  341 |  Ole Miss
 583  Jimmie Williams           =  +1.65      179  |   +1.02  650 |   +0.63  873 |  +12.34  577 |  Ohio St.
 584  CJ O'Hara                 =  +1.65      230  |   +0.83  817 |   +0.82  702 |  +12.79  537 |  Wright St.
 585  Denzel Aberdeen           =  +1.65      248  |   +1.80  228 |   -0.15 1853 |   +8.51  857 |  Florida
 586  Ryan Zan                  =  +1.65      260  |   -0.33 2078 |   +1.98  106 |   +6.23 1023 |  New Hampshire
 587  Courterius Scott          =  +1.65       82  |   +0.11 1538 |   +1.54  234 |  +13.71  484 |  SFA
 588  Eli Herbert               =  +1.65      227  |   +1.57  324 |   +0.08 1582 |   +4.54 1153 |  Liberty
 589  Uriyah Rojas              =  +1.64      186  |   +1.49  362 |   +0.16 1472 |  +15.66  375 |  Wyoming
 590  Anthony Ponga             =  +1.64      203  |   +1.89  199 |   -0.24 1964 |   +5.95 1043 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Ronnie Harrison           =  +1.64      182  |   +0.45 1156 |   +1.20  407 |   +3.34 1268 |  Washington St.
 592  Spencer Mahoney           =  +1.64       77  |   +0.16 1474 |   +1.48  263 |   +6.71  985 |  Denver
 593  CJ Luster                 =  +1.64      256  |   +1.84  209 |   -0.20 1907 |   +9.03  822 |  UNCW
 594  Elzie Harrington          =  +1.64      256  |   +1.09  589 |   +0.54  977 |  +11.88  614 |  San Diego St.
 595  Nolan Adekunle            =  +1.64      229  |   +1.28  477 |   +0.36 1204 |  +18.27  260 |  Virginia
 596  C.J. Cox                  =  +1.64      244  |   +2.03  155 |   -0.40 2155 |   +8.96  828 |  Purdue
 597  Tavari Johnson            =  +1.64      231  |   +1.08  595 |   +0.55  968 |   +7.24  947 |  Col. of Charleston
 598  Jaden Brown               =  +1.64      119  |   +0.04 1627 |   +1.60  208 |  +12.69  544 |  Fairfield
 599  Jayden Thomas             =  +1.64      106  |   +1.08  600 |   +0.56  959 |   +6.30 1013 |  North Dakota
 600  Mervedi Miteo             =  +1.63       84  |   +1.27  485 |   +0.36 1197 |  +19.10  225 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Efrem Johnson             =  +1.63      163  |   +1.65  288 |   -0.02 1697 |  +11.39  645 |  Virginia Tech
 602  Ryan Moesch               =  +1.63      215  |   +0.68  925 |   +0.95  589 |  +10.08  739 |  Syracuse
 603  Jakub Nečas               =  +1.63      192  |   +1.05  623 |   +0.58  926 |  +16.36  342 |  South Carolina
 604  CJ Brown                  =  +1.62      247  |   +0.65  951 |   +0.96  578 |  +14.70  417 |  High Point
 605  Justin Begg               =  +1.62      201  |   +1.04  626 |   +0.58  927 |   -1.30 1732 |  Sam Houston
 606  Ben Waller                =  +1.61      137  |   +1.53  344 |   +0.09 1575 |   +5.35 1097 |  UC Riverside
 607  Braydon Hawthorne         =  +1.61      130  |   +1.05  621 |   +0.56  950 |  +10.15  734 |  Kentucky
 608  Ben Kopetzki              =  +1.61      280  |   +0.69  916 |   +0.92  619 |   +2.34 1382 |  App State
 609  Terrence Hill Jr.         =  +1.61      236  |   -0.31 2042 |   +1.92  125 |  +11.68  629 |  Tennessee
 610  King Grace                =  +1.61      167  |   +1.84  208 |   -0.23 1948 |  +11.32  649 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Kobi Pearson              =  +1.61       93  |   +1.03  643 |   +0.58  925 |  +12.57  554 |  SFA
 612  Colben Landrew            =  +1.60      225  |   +0.82  821 |   +0.79  742 |   +8.81  836 |  UConn
 613  BJ Plummer                =  +1.60      190  |   +0.04 1624 |   +1.56  230 |   -0.84 1694 |  North Florida
 614  Elyjah Freeman            =  +1.60      207  |   +1.25  494 |   +0.35 1213 |  +21.13  164 |  Texas
 615  Lino Mark                 =  +1.60      211  |   +1.83  216 |   -0.23 1945 |  +10.03  747 |  Rutgers
 616  Joshua Dent               =  +1.60      340  |   +1.89  197 |   -0.30 2026 |   +8.93  830 |  Saint Mary's (CA)
 617  Fedor Zugic               =  +1.60      212  |   +0.43 1180 |   +1.16  429 |  +10.61  700 |  Santa Clara
 618  Michael Mora              =  +1.59      177  |   +1.31  453 |   +0.28 1303 |  +15.80  363 |  Wyoming
 619  Kameron Taylor            =  +1.59      286  |   +1.67  279 |   -0.08 1782 |  +15.62  379 |  Florida St.
 620  London Praytor            =  +1.59      101  |   +0.33 1308 |   +1.26  361 |   +7.91  900 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Luke Ertel                =  +1.58      142  |   +0.92  746 |   +0.66  842 |  +12.13  587 |  Purdue
 622  Gregory Dunson Jr         =  +1.58       92  |   +1.20  516 |   +0.38 1177 |  +14.05  456 |  Colorado St.
 623  Timothy Bollin            =  +1.58      221  |   +0.36 1268 |   +1.22  391 |   +3.83 1215 |  Brown
 624  Jeremiah Anderson         =  +1.57      153  |   +0.53 1083 |   +1.04  520 |   +3.97 1202 |  Merrimack
 625  Dusty Stromer             =  +1.57      254  |   +1.18  526 |   +0.39 1166 |  +10.44  716 |  San Diego
 626  Davante Hackett           =  +1.57      166  |   +0.75  867 |   +0.82  709 |  +12.34  574 |  Tennessee Tech
 627  Ben Bradford              =  +1.57      230  |   +0.74  876 |   +0.83  700 |   +7.14  957 |  Col. of Charleston
 628  Alex Mack                 =  +1.57      138  |   +0.32 1319 |   +1.25  371 |   -2.01 1793 |  Canisius
 629  Caleb Steger              =  +1.57       82  |   +0.94  721 |   +0.62  881 |  +21.59  151 |  Texas St.
 630  Riccardo Greppi           =  +1.56      141  |   -0.39 2148 |   +1.96  112 |   +0.85 1527 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Keelan Steele             =  +1.56       94  |   +1.04  629 |   +0.53  990 |  +10.23  729 |  Mercer
 632  Isaiah Brown              =  +1.56       84  |   +0.96  699 |   +0.60  909 |  +11.03  667 |  Howard
 633  Hayden Tibbits            =  +1.56      306  |   +1.31  452 |   +0.24 1339 |   +4.76 1131 |  St. Thomas (MN)
 634  Tunde Vahlberg Fasasi     =  +1.55      182  |   +0.95  709 |   +0.60  901 |  +13.28  513 |  New Mexico
 635  Roman Domon               =  +1.55      313  |   +0.39 1229 |   +1.16  430 |  +16.24  348 |  Murray St.
 636  Gabe Oldham               =  +1.55      174  |   +0.06 1598 |   +1.50  252 |   +2.53 1354 |  Drake
 637  Martin Carrere            =  +1.55       91  |   +0.99  676 |   +0.56  958 |  +25.00   80 |  Virginia
 638  Jelani Hamilton           =  +1.54      201  |   +1.90  195 |   -0.35 2107 |   +6.99  965 |  Fla. Atlantic
 639  Kevin Patton Jr.          =  +1.54      140  |   +1.35  429 |   +0.19 1420 |   -0.40 1651 |  Bethune-Cookman
 640  Elijah Jones              =  +1.54      182  |   +0.22 1404 |   +1.32  342 |  +15.23  394 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  AJ Bates                  =  +1.54      102  |   +0.14 1499 |   +1.40  303 |  +23.17  118 |  Utah St.
 642  Vaughn Weems              =  +1.54      228  |   +1.01  661 |   +0.53  987 |  +10.98  672 |  Nevada
 643  Amarion Dickerson         =  +1.54      165  |   +1.37  420 |   +0.17 1452 |  +12.34  575 |  Grand Canyon
 644  Andrew Meadow             =  +1.54      229  |   +1.38  413 |   +0.16 1468 |   +4.69 1136 |  Oregon
 645  Jaydon Young              =  +1.54      119  |   +0.43 1181 |   +1.11  471 |  +14.46  434 |  North Carolina
 646  Anthony Brown Jr          =  +1.52      146  |   +0.45 1160 |   +1.08  486 |  +21.54  153 |  Vanderbilt
 647  Ian Jackson               =  +1.52      261  |   +0.79  839 |   +0.73  786 |  +15.71  371 |  St. John's (NY)
 648  Salim London              =  +1.52      283  |   +0.97  693 |   +0.55  965 |   +5.50 1084 |  UAB
 649  Jan Vide                  =  +1.52       86  |   +0.59 1015 |   +0.93  605 |  +22.40  134 |  Virginia
 650  Mike James                =  +1.52      255  |   -0.32 2063 |   +1.84  142 |  +12.89  530 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Darrel Yepdo              =  +1.51      162  |   +1.21  506 |   +0.30 1269 |   +4.12 1189 |  Vermont
 652  Braden Pierce             =  +1.51      154  |   -0.03 1699 |   +1.54  236 |   +9.89  756 |  Col. of Charleston
 653  Chuck Bailey III          =  +1.51      202  |   +1.00  669 |   +0.51 1011 |   +8.28  872 |  Delaware
 654  Mekhi Lowery              =  +1.51      218  |   +0.49 1125 |   +1.02  535 |   +8.65  847 |  UIC
 655  Curtis Givens III         =  +1.51       98  |   +0.24 1379 |   +1.26  359 |  +16.91  323 |  Ohio St.
 656  Gustav Winther            =  +1.50      136  |   +1.43  390 |   +0.08 1584 |   +4.34 1172 |  Evansville
 657  Teagan Moore              =  +1.50      211  |   +0.37 1261 |   +1.14  460 |   +3.44 1259 |  Western Ky.
 658  Javon Perry               =  +1.50       69  |   +0.35 1282 |   +1.15  439 |  +26.66   59 |  Rhode Island
 659  Jaland Lowe               =  +1.50      312  |   +1.45  376 |   +0.06 1606 |  +10.46  715 |  Georgetown
 660  KJ Younger                =  +1.50      158  |   +0.30 1341 |   +1.21  397 |  +17.27  304 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Frankquon Sherman         =  +1.50      180  |   +0.55 1063 |   +0.95  584 |  +14.86  408 |  High Point
 662  Justin Nordin             =  +1.50      117  |   +0.01 1652 |   +1.49  255 |   +0.73 1537 |  Navy
 663  Tyler Perkins             =  +1.50      284  |   -0.21 1930 |   +1.71  184 |   +8.33  868 |  Villanova
 664  CHRIS.JONES               =  +1.49       89  |   +0.55 1062 |   +0.95  593 |  +16.00  355 |  Georgia St.
 665  Chase Thompson            =  +1.49      234  |   +0.93  739 |   +0.57  943 |   +5.54 1076 |  Clemson
 666  Grant Randall             =  +1.49      282  |   +1.16  545 |   +0.33 1223 |   +7.70  914 |  Dayton
 667  Andrew Alekseyenko        =  +1.49      217  |   +0.20 1438 |   +1.29  348 |   +2.41 1371 |  Colgate
 668  Andrew Phillips           =  +1.48      137  |   +1.27  486 |   +0.21 1383 |  +20.06  195 |  George Washington
 669  Grayson Grove             =  +1.48      179  |   +1.77  242 |   -0.29 2019 |  +14.59  426 |  Minnesota
 670  Enel St. Bernard          =  +1.48      199  |   +0.98  685 |   +0.50 1025 |   -1.72 1767 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Jaquay Randolph           =  +1.47      285  |   +1.19  520 |   +0.28 1298 |   -0.41 1652 |  Portland St.
 672  Marcis Ponder             =  +1.47      200  |   +0.94  723 |   +0.53  985 |  +17.16  308 |  Florida St.
 673  Lamine Niang              =  +1.47       71  |   +0.31 1330 |   +1.17  428 |  +13.51  499 |  CSUN
 674  Jojo McIver               =  +1.47      162  |   +0.62  986 |   +0.86  670 |   +7.87  905 |  Colorado St.
 675  Kanon Catchings           =  +1.47      262  |   +0.25 1372 |   +1.22  390 |   +8.45  860 |  Georgia
 676  Jacob Dar                 =  +1.47      286  |   +0.81  830 |   +0.66  843 |   +3.36 1266 |  Rice
 677  Samis Calderon            =  +1.47      217  |   +0.55 1065 |   +0.92  617 |  +11.26  650 |  Butler
 678  Cooper Campbell           =  +1.47      250  |   +1.44  379 |   +0.02 1644 |   +3.98 1201 |  Liberty
 679  Peyton McCollum           =  +1.47      119  |   +1.60  309 |   -0.13 1828 |  +21.50  155 |  Iowa
 680  Gus Yalden                =  +1.47       78  |   +0.30 1334 |   +1.16  432 |  +12.36  571 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Braeden Shrewsberry       =  +1.45      311  |   +2.34   97 |   -0.88 2661 |   +9.95  753 |  Notre Dame
 682  Montana Wheeler           =  +1.45      127  |   +1.21  513 |   +0.25 1336 |   +5.37 1094 |  Kansas St.
 683  DANIEL.JAMES              =  +1.45       83  |   +0.43 1173 |   +1.01  545 |  +10.08  740 |  Central Conn. St.
 684  Matthew Willenborg        =  +1.45      200  |   +1.47  364 |   -0.03 1720 |   +6.24 1022 |  Cal St. Fullerton
 685  Jaden Matingou            =  +1.44      157  |   +0.24 1383 |   +1.20  398 |   +6.37 1007 |  Hawaii
 686  Ernas Valauskas           =  +1.44      100  |   +0.64  959 |   +0.80  724 |  +11.61  636 |  Dartmouth
 687  Amare Bynum               =  +1.44      286  |   +1.57  321 |   -0.13 1829 |   +9.64  772 |  Ohio St.
 688  Jacob Bannarbie           =  +1.44      205  |   +0.45 1147 |   +0.99  568 |   +7.42  937 |  Providence
 689  Marley Zeller             =  +1.44      113  |   +0.68  924 |   +0.76  755 |   +9.29  802 |  Cal St. Fullerton
 690  Jaxson Thompson           =  +1.44      265  |   +1.63  295 |   -0.19 1899 |   +3.76 1223 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  CJ Worsham                =  +1.43      105  |   +1.11  574 |   +0.32 1247 |   -0.25 1633 |  A&M-Corpus Christi
 692  Nikas Stuknys             =  +1.43      117  |   +1.06  608 |   +0.37 1191 |   +9.75  765 |  UT Martin
 693  Jerrell Colbert           =  +1.43       69  |   +0.66  944 |   +0.77  754 |  +11.68  628 |  McNeese
 694  Trey Pearson              =  +1.42      107  |   -0.04 1712 |   +1.46  271 |  +20.42  184 |  High Point
 695  Rueben Chinyelu           =  +1.42      210  |   +2.37   91 |   -0.95 2713 |   +9.13  814 |  Florida
 696  Bryce Slay                =  +1.42      292  |   +0.91  755 |   +0.51 1005 |   +6.83  976 |  Marshall
 697  Eric Mahaffey             =  +1.42      154  |   +0.53 1082 |   +0.89  646 |  +13.93  469 |  Cincinnati
 698  Beckett Currie            =  +1.42      277  |   +1.29  466 |   +0.13 1512 |   +1.24 1493 |  Lafayette
 699  Devin Royal               =  +1.42      275  |   +0.63  978 |   +0.79  734 |   +9.27  806 |  Villanova
 700  Jevon Porter              =  +1.42      251  |   +1.77  247 |   -0.35 2102 |   +6.99  966 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Donovan Criss             =  +1.42      144  |   +0.38 1237 |   +1.03  528 |  +13.84  478 |  UTEP
 702  Baron Walker              =  +1.41       67  |   +0.41 1198 |   +1.00  561 |  +19.24  219 |  Butler
 703  Jaxon Johnson             =  +1.41      119  |   +0.81  825 |   +0.60  906 |   +9.02  825 |  Utah
 704  Sergej Macura             =  +1.41       73  |   +0.82  820 |   +0.59  917 |  +31.91   20 |  UCLA
 705  Josh Omojafo              =  +1.41      199  |   +0.88  771 |   +0.52  997 |  +12.00  603 |  South Fla.
 706  Willie Piggott Jr         =  +1.40       79  |   +0.57 1031 |   +0.82  703 |   +7.19  953 |  Troy
 707  Tristian Ford             =  +1.40      284  |   +1.94  180 |   -0.54 2328 |   +7.57  923 |  Dayton
 708  Xavier Edmonds            =  +1.39      223  |   +0.88  773 |   +0.51 1014 |  +11.75  623 |  TCU
 709  Jonah Butler              =  +1.39       94  |   +0.40 1219 |   +0.99  565 |  +15.28  392 |  Stony Brook
 710  CJ Shaw                   =  +1.39      156  |   +0.46 1143 |   +0.93  600 |  +14.01  464 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Quan Lax                  =  +1.39       99  |   +0.94  730 |   +0.46 1076 |   -0.16 1627 |  North Ala.
 712  Brad Longcor III          =  +1.39      248  |   +1.44  378 |   -0.05 1754 |  +10.05  743 |  Santa Clara
 713  Brewer Carruth            =  +1.39       91  |   -0.30 2036 |   +1.69  190 |   +6.58  996 |  Southern Miss.
 714  Elijah Price              =  +1.39      237  |   +0.90  762 |   +0.49 1035 |  +10.39  720 |  Nevada
 715  Jakub Szumert             =  +1.38      216  |   +0.21 1419 |   +1.18  420 |  +13.72  483 |  SMU
 716  Nathan De Sousa           =  +1.38      129  |   +1.77  245 |   -0.39 2144 |   +9.41  794 |  Gonzaga
 717  Bruno Alocen              =  +1.38      141  |   +0.24 1385 |   +1.14  452 |   +5.85 1050 |  Valparaiso
 718  Garrett Johnson           =  +1.38      231  |   +1.91  191 |   -0.54 2323 |  +12.10  592 |  South Fla.
 719  Will Shaver               =  +1.37      192  |   +0.69  918 |   +0.68  833 |   +2.79 1329 |  Samford
 720  Amael L'Etang             =  +1.37      251  |   +0.80  833 |   +0.57  938 |   +7.76  909 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Derwin Hodge              =  +1.37      117  |   +0.83  818 |   +0.54  978 |   +4.16 1186 |  South Carolina St.
 722  RJ Johnson                =  +1.37      226  |   +0.57 1036 |   +0.80  722 |   +8.31  869 |  Mississippi St.
 723  David Tubek               =  +1.37      198  |   +1.05  620 |   +0.32 1245 |   -1.66 1760 |  USC Upstate
 724  Jordy Barnes              =  +1.37      229  |   +0.57 1029 |   +0.79  732 |   +3.19 1285 |  Utah Valley
 725  M.J. Wardlow              =  +1.37      113  |   +0.76  857 |   +0.60  899 |  +14.73  415 |  Lamar University
 726  Torian Lee                =  +1.37       73  |   +0.44 1166 |   +0.93  611 |   +8.74  842 |  UC Irvine
 727  Pietro Iannuzzi           =  +1.37       76  |   +0.33 1307 |   +1.04  523 |  +12.53  555 |  CSU Bakersfield
 728  Jalen Jackson             =  +1.36      291  |   +1.05  616 |   +0.31 1259 |  +11.64  633 |  Butler
 729  Maxim Klitschko           =  +1.36      131  |   +0.56 1047 |   +0.80  717 |   +9.52  786 |  East Carolina
 730  Pop Isaacs                =  +1.36      230  |   +0.67  929 |   +0.69  824 |   +8.49  858 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Obinna Ekezie Jr.         =  +1.36      127  |   +0.55 1060 |   +0.81  713 |  +12.85  533 |  Louisville
 732  Finley Bizjack            =  +1.35      234  |   +0.88  774 |   +0.47 1059 |  +12.64  548 |  West Virginia
 733  Paulius Murauskas         =  +1.35      283  |   +1.38  406 |   -0.03 1723 |  +12.71  543 |  Arizona St.
 734  Dasonte Bowen             =  +1.35      263  |   +1.36  423 |   -0.01 1685 |  +12.42  565 |  Penn St.
 735  Josiah Cunningham         =  +1.35      170  |   +1.32  445 |   +0.03 1633 |  +10.13  735 |  Columbia
 736  Taylor Bol Bowen          =  +1.35      122  |   +0.94  725 |   +0.41 1140 |  +12.61  551 |  Oregon
 737  Joaquim Boumtje Boumtje   =  +1.35      205  |   +0.30 1340 |   +1.05  506 |  +12.81  535 |  Duke
 738  Jeremiah Jackson          =  +1.35      265  |   +1.54  334 |   -0.19 1906 |   +5.00 1116 |  Southern Ill.
 739  Brayden Young             =  +1.35      159  |   -0.59 2344 |   +1.94  119 |   +4.03 1196 |  Northeastern
 740  Dylan Ducommun            =  +1.35      204  |   +0.66  941 |   +0.69  827 |   -2.40 1828 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Ryan Jackson, Jr.         =  +1.35      109  |   +0.94  732 |   +0.41 1137 |  +12.76  541 |  UTEP
 742  Jacob Patrick             =  +1.35       81  |   +1.25  496 |   +0.10 1557 |  +15.95  357 |  SMU
 743  Terrence Hayes Jr.        =  +1.35       66  |   +0.41 1201 |   +0.94  599 |  +17.74  281 |  Wright St.
 744  Caleb Williams            =  +1.34      201  |   +1.19  521 |   +0.16 1470 |  +13.03  523 |  Georgetown
 745  Khoi Thurmon              =  +1.34      123  |   +0.14 1495 |   +1.20  402 |  +10.68  695 |  Old Dominion
 746  Trent Egbiremolen         =  +1.34      331  |   +1.55  329 |   -0.21 1925 |   +3.47 1254 |  Siena
 747  Lase Olalere              =  +1.34      217  |   +0.40 1214 |   +0.94  597 |   +3.46 1256 |  Charleston So.
 748  Victor Payne              =  +1.33      118  |   +0.77  855 |   +0.56  948 |   +4.29 1178 |  Central Conn. St.
 749  Isaiah Watts              =  +1.33      187  |   +0.73  889 |   +0.61  892 |   +4.57 1146 |  UTSA
 750  Ian Platteeuw             =  +1.33      219  |   +0.07 1584 |   +1.26  365 |  +12.79  538 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Nikola Dzepina            =  +1.33      266  |   +1.01  658 |   +0.32 1250 |   +5.43 1087 |  Washington
 752  Kam Williams              =  +1.33      115  |   +0.11 1540 |   +1.22  385 |   +5.94 1044 |  Kentucky
 753  Wesley Yates III          =  +1.33       67  |   +0.82  819 |   +0.50 1024 |  +23.14  119 |  Washington
 754  D.J. Wagner               =  +1.33      252  |   +1.32  448 |   +0.01 1662 |   +6.27 1020 |  Maryland
 755  Luke Winkel               =  +1.32      220  |   +1.26  493 |   +0.07 1596 |   +3.82 1216 |  North Dakota
 756  Owen Freeman              =  +1.32      111  |   +1.65  287 |   -0.33 2066 |  +12.84  534 |  Auburn
 757  Uzziah Buntyn             =  +1.32      169  |   +1.64  289 |   -0.31 2050 |   +7.50  930 |  NIU
 758  Matt Mayock               =  +1.32      231  |   +1.51  356 |   -0.19 1900 |   +3.96 1204 |  American
 759  Isaiah Elohim             =  +1.32      203  |   +1.08  598 |   +0.24 1351 |  +11.01  668 |  Virginia Tech
 760  Aaron McBride             =  +1.32      213  |   +0.55 1061 |   +0.77  753 |   +7.64  919 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Ilia Ermakov              =  +1.32      237  |   +0.88  772 |   +0.43 1115 |  +12.41  569 |  St. Bonaventure
 762  Deron Rippey Jr.          =  +1.32      109  |   -0.14 1844 |   +1.46  277 |  +17.33  299 |  Duke
 763  Eetu Heinonen             =  +1.32       80  |   -0.07 1751 |   +1.38  313 |  +20.07  194 |  Davidson
 764  Miles Rubin               =  +1.31      199  |   -0.07 1748 |   +1.38  314 |  +12.03  598 |  Tennessee
 765  Johan Munch               =  +1.31      158  |   +0.57 1040 |   +0.74  769 |  +10.67  696 |  SMU
 766  Isaac Hawkins             =  +1.31      161  |   +1.11  578 |   +0.20 1401 |   +4.53 1154 |  Utah Valley
 767  Reid Cason                =  +1.31      131  |   +0.58 1026 |   +0.73  778 |  +11.88  612 |  UTEP
 768  RaSheed Jones             =  +1.31      135  |   +0.68  926 |   +0.63  868 |  +11.09  661 |  Rutgers
 769  Barrington Hargress       =  +1.30      256  |   +0.82  823 |   +0.49 1040 |   +5.18 1107 |  Colorado
 770  Trent Perry               =  +1.30      117  |   +2.12  145 |   -0.82 2602 |  +15.79  365 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Brady Dunlap              =  +1.30      144  |   +0.27 1361 |   +1.03  527 |  +11.92  610 |  Georgia
 772  Kaia Isaac                =  +1.30      177  |   -0.42 2178 |   +1.72  177 |   +0.48 1556 |  Portland
 773  K.J. Windham              =  +1.29      236  |   +0.92  742 |   +0.37 1183 |   +7.75  910 |  James Madison
 774  Gallagher Placide         =  +1.29      179  |   +0.36 1272 |   +0.94  598 |  +12.02  600 |  Wake Forest
 775  Justin Kirby              =  +1.29      204  |   +0.43 1174 |   +0.86  667 |  +10.32  726 |  Miami (OH)
 776  Brock Mendoza             =  +1.29      146  |   +1.18  530 |   +0.11 1527 |   +0.94 1516 |  Central Mich.
 777  Jeremiah Jones            =  +1.29      163  |   +1.03  634 |   +0.26 1327 |  +14.72  416 |  Lamar University
 778  Shane Kirker              =  +1.29      159  |   +1.15  551 |   +0.14 1491 |   -5.19 2091 |  Mercyhurst
 779  Rene D'Amelio             =  +1.28      142  |   +0.02 1647 |   +1.27  358 |   +4.56 1148 |  California Baptist
 780  Eli Shetlar               =  +1.28      176  |   +0.07 1581 |   +1.21  393 |   +4.05 1194 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Parker Robinson           =  +1.28      115  |   +1.08  599 |   +0.20 1396 |  +21.14  163 |  Oklahoma St.
 782  Kolton Mitchell           =  +1.27      227  |   +1.50  357 |   -0.23 1956 |   +7.02  963 |  Ohio
 783  Danny Carbuccia           =  +1.27      208  |   -0.80 2570 |   +2.07   78 |   +6.69  988 |  Massachusetts
 784  Dominick Nelson           =  +1.27      228  |   +1.03  637 |   +0.24 1349 |   +2.73 1336 |  Utah Valley
 785  Darren Buchanan Jr.       =  +1.26      201  |   +0.98  683 |   +0.28 1301 |   +8.52  856 |  Rutgers
 786  Ayden Evans               =  +1.26      215  |   +0.12 1517 |   +1.14  456 |   +1.49 1470 |  Maine
 787  Sam Hughes                =  +1.26      261  |   +0.62  984 |   +0.64  862 |   +3.74 1225 |  Boston U.
 788  Malik Reneau              =  +1.26      190  |   +1.12  570 |   +0.14 1488 |  +18.58  244 |  Miami (FL)
 789  Michael Marcus Jr.        =  +1.26       70  |   +0.52 1097 |   +0.74  774 |  +21.02  170 |  George Mason
 790  Jamari McDowell           =  +1.25      195  |   +1.69  267 |   -0.44 2205 |   +8.75  840 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Dominykas Daubaris        =  +1.25      102  |   +0.94  724 |   +0.31 1255 |  +15.75  368 |  California
 792  Dax Hall                  =  +1.25      129  |   +1.80  223 |   -0.55 2338 |  +15.65  378 |  New Mexico
 793  Alex Lloyd                =  +1.25       74  |   +0.95  712 |   +0.30 1273 |  +18.62  242 |  Florida
 794  Brandon Fussell           =  +1.25      112  |   +1.29  470 |   -0.04 1733 |   +5.61 1071 |  Samford
 795  Efe Demirel               =  +1.25      174  |   +0.43 1182 |   +0.82  705 |  +12.13  588 |  Grand Canyon
 796  Jayson Petty              =  +1.25      197  |   +0.57 1028 |   +0.68  834 |   -0.99 1706 |  Central Mich.
 797  Kyle Jorgensen            =  +1.25      220  |   +0.59 1016 |   +0.66  845 |   +6.17 1032 |  Colorado St.
 798  Denton Forsythe           =  +1.24       94  |   +0.56 1050 |   +0.69  826 |  +13.84  477 |  Tulsa
 799  Michael Phillips II       =  +1.24       99  |   +0.49 1119 |   +0.75  761 |  +20.30  189 |  Marquette
 800  TJ Drain                  =  +1.24      110  |   +1.02  654 |   +0.22 1372 |   +7.94  897 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Jeremiah Davis            =  +1.24      176  |   +2.00  159 |   -0.77 2556 |   +2.16 1396 |  Montana St.
 802  Josiah Parker             =  +1.23      165  |   +1.28  473 |   -0.05 1751 |  +11.21  655 |  Georgetown
 803  Lathan Sommerville        =  +1.23      145  |   +1.47  365 |   -0.24 1959 |   +6.98  968 |  Washington
 804  Max Vanlaningham          =  +1.23       97  |   -0.03 1697 |   +1.26  368 |   +2.89 1315 |  Long Beach St.
 805  Rashaud Marshall          =  +1.23      143  |   +0.12 1528 |   +1.11  467 |   -0.84 1695 |  Austin Peay
 806  Trey McKenney             =  +1.22      287  |   +2.11  146 |   -0.89 2662 |   +6.12 1038 |  Michigan
 807  Koren Johnson             =  +1.21      124  |   +0.11 1531 |   +1.10  474 |   +8.02  890 |  Portland St.
 808  Bilal Abdur-Rahman        =  +1.21      124  |   -0.20 1908 |   +1.41  300 |   +7.40  940 |  Alabama A&M
 809  Adlan Elamin              =  +1.21      104  |   +0.51 1108 |   +0.71  804 |  +15.81  362 |  Cincinnati
 810  William Whorton           =  +1.21      101  |   +1.10  580 |   +0.11 1531 |   +9.63  774 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Kaden Johnson             =  +1.21      154  |   +0.16 1477 |   +1.05  507 |   +5.73 1061 |  Eastern Mich.
 812  Jaden Bailes              =  +1.21      144  |   +0.75  864 |   +0.46 1070 |  +14.15  449 |  Seattle U
 813  Jalen Pitre               =  +1.21      122  |   +0.92  749 |   +0.30 1280 |   -0.78 1687 |  Buffalo
 814  Dallas Washington         =  +1.21      117  |   -0.22 1936 |   +1.43  295 |   +4.37 1167 |  UC Riverside
 815  Drayton Jones             =  +1.21      214  |   +0.74  872 |   +0.46 1071 |  +13.29  511 |  Butler
 816  Tariq Francis             =  +1.21      215  |   +1.44  385 |   -0.23 1951 |   +8.41  864 |  Rutgers
 817  Dylan Darling             =  +1.20      235  |   -0.46 2218 |   +1.66  196 |  +12.24  581 |  Grand Canyon
 818  Augustinas Kiudulas       =  +1.20      172  |   -0.39 2146 |   +1.59  213 |   +8.14  881 |  Western Mich.
 819  Ryan Burbach              =  +1.20      116  |   -0.19 1896 |   +1.39  310 |   +7.22  950 |  Cornell
 820  Taj Au-Duke               =  +1.20      265  |   +0.19 1446 |   +1.00  556 |  +11.72  624 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Gavin Placide             =  +1.20      263  |   +0.40 1224 |   +0.80  728 |   +8.98  827 |  Wake Forest
 822  Gerard O'Keefe            =  +1.20      264  |   +0.67  927 |   +0.52  993 |   +7.88  903 |  Columbia
 823  Onyx Nnani                =  +1.19      256  |   -0.16 1863 |   +1.35  326 |   +0.13 1591 |  Bryant
 824  Christian Martin          =  +1.19       68  |   +0.63  976 |   +0.56  949 |  +13.62  489 |  Massachusetts
 825  Brayden O'Connor          =  +1.19      265  |   -0.63 2389 |   +1.82  149 |  +12.05  596 |  George Mason
 826  Morris Ugusuk             =  +1.19      204  |   +1.28  480 |   -0.09 1788 |   +7.60  921 |  Stony Brook
 827  Caleb Embeya              =  +1.19      176  |   +1.12  569 |   +0.07 1592 |   +8.08  888 |  Towson
 828  Josiah Moore              =  +1.19      211  |   +0.56 1046 |   +0.62  880 |   +4.30 1177 |  Tulane
 829  Filip Petkovski           =  +1.18      180  |   +1.03  632 |   +0.15 1480 |   +6.32 1011 |  UT Martin
 830  Luca Vincini              =  +1.18      119  |   -0.01 1678 |   +1.19  417 |  +13.42  503 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Jack Benter               =  +1.18      204  |   +1.21  507 |   -0.03 1728 |   +9.62  776 |  Purdue
 832  Tre Holloman              =  +1.18      192  |   +0.99  673 |   +0.18 1432 |  +10.20  730 |  Grand Canyon
 833  Jamier Jones              =  +1.18      170  |   +0.38 1240 |   +0.80  730 |  +19.76  206 |  Missouri
 834  Ted Neal                  =  +1.17      152  |   +0.13 1508 |   +1.05  510 |   +4.24 1181 |  App State
 835  Brian Harris              =  +1.17       97  |   +0.40 1217 |   +0.77  752 |   +4.52 1155 |  South Carolina St.
 836  Camden Heide              =  +1.17      201  |   +1.00  670 |   +0.17 1447 |  +11.01  669 |  South Carolina
 837  Tylen Riley               =  +1.17      155  |   +0.32 1314 |   +0.85  677 |  +11.88  615 |  Cincinnati
 838  Trent Mosquera            =  +1.17      250  |   +0.56 1052 |   +0.61  887 |   +8.19  879 |  Tennessee Tech
 839  Xabi Lopez                =  +1.17       80  |   +1.47  371 |   -0.30 2023 |   +7.34  943 |  Abilene Christian
 840  Ernest Shelton            =  +1.17      206  |   +0.99  679 |   +0.18 1439 |  +13.56  494 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jake Wahlin               =  +1.16      191  |   +0.35 1284 |   +0.82  708 |  +13.41  506 |  BYU
 842  Isaiah Johnson-Arigu      =  +1.16      236  |   +1.67  276 |   -0.51 2284 |   -2.99 1888 |  UNI
 843  Jaylon Dean-Vines         =  +1.16       88  |   +0.54 1077 |   +0.62  879 |   +3.76 1221 |  McNeese
 844  Armandas Bancevicius      =  +1.16       99  |   +0.02 1649 |   +1.14  449 |   +9.36  798 |  UT Martin
 845  Oscar Goodman             =  +1.16       80  |   +0.63  974 |   +0.53  986 |  +16.87  325 |  Michigan
 846  Seven Spurlock            =  +1.16      117  |   +1.27  482 |   -0.12 1820 |   +5.51 1080 |  Oregon
 847  Trevon Payton             =  +1.15      221  |   -0.66 2427 |   +1.81  153 |   +0.41 1567 |  Bradley
 848  Kaleb Banks               =  +1.15      122  |   +0.01 1655 |   +1.14  459 |   +8.55  852 |  Tulsa
 849  Avantae Parker            =  +1.15      188  |   +0.94  718 |   +0.20 1391 |   -0.37 1647 |  Queens (NC)
 850  Kamden McGilveary         =  +1.15      118  |   +0.93  738 |   +0.22 1378 |   -1.26 1728 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Kachi Nzeh                =  +1.14      220  |   +0.32 1315 |   +0.82  707 |   +4.54 1152 |  Delaware
 852  Halvine Dzellat           =  +1.14      225  |   +0.12 1520 |   +1.02  538 |  +12.42  567 |  Seattle U
 853  Tyler Doyle               =  +1.13      327  |   +1.02  656 |   +0.12 1523 |   -4.41 2019 |  Bellarmine
 854  Troy Plumtree             =  +1.13       97  |   +1.93  184 |   -0.80 2585 |   +2.23 1391 |  Cal Poly
 855  Rrezon Elezaj             =  +1.13       72  |   +0.57 1035 |   +0.56  952 |   +9.29  804 |  App State
 856  Elliot Cadeau             =  +1.13      280  |   +0.30 1336 |   +0.83  695 |   +6.89  971 |  Michigan
 857  Jaden Daughtry            =  +1.13      180  |   +0.76  860 |   +0.37 1189 |   +7.97  892 |  Stony Brook
 858  Nick Allen                =  +1.13       87  |   +0.57 1038 |   +0.56  954 |   +8.72  846 |  Illinois St.
 859  Marcus Kell               =  +1.13      207  |   +0.94  727 |   +0.19 1418 |   +7.95  893 |  Furman
 860  Julien Gomez              =  +1.13      139  |   +0.43 1185 |   +0.70  813 |   +8.37  865 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Dylan Williamson          =  +1.13      258  |   +0.40 1226 |   +0.73  782 |  +14.11  453 |  Rhode Island
 862  Corneilous Williams       =  +1.13      157  |   +2.38   90 |   -1.25 2943 |   +5.20 1105 |  Memphis
 863  Sader Servilus            =  +1.12       91  |   +0.33 1296 |   +0.79  733 |   +6.48 1000 |  Valparaiso
 864  Rolyns Aligbe             =  +1.12      144  |   -0.08 1759 |   +1.20  400 |  +14.13  451 |  Xavier
 865  Mason Klabo               =  +1.12      194  |   +1.53  343 |   -0.41 2171 |   +3.39 1263 |  Illinois St.
 866  Mekai Johnson             =  +1.12       79  |   +0.04 1626 |   +1.08  484 |  +12.50  559 |  Saint Joseph's
 867  Chaz Watson               =  +1.12      196  |   +0.81  827 |   +0.31 1263 |   +7.23  948 |  Arkansas St.
 868  Davion Hill               =  +1.12      175  |   +1.53  340 |   -0.42 2182 |  +11.14  657 |  San Diego
 869  Eugene Alvin              =  +1.12       70  |   +0.80  837 |   +0.32 1241 |   +9.38  797 |  Delaware
 870  Langston Redfield         =  +1.12      104  |   +0.41 1203 |   +0.71  803 |   +5.72 1062 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Zach Halligan             =  +1.12      147  |   -0.23 1957 |   +1.35  328 |  +10.61  701 |  Akron
 872  Josh Gatete               =  +1.12      144  |   +1.31  454 |   -0.20 1911 |   +4.40 1162 |  Air Force
 873  Tayshawn Comer            =  +1.11      245  |   -0.45 2207 |   +1.56  228 |   +5.26 1102 |  Washington
 874  Parker Jones              =  +1.11      195  |   +0.95  716 |   +0.17 1454 |   +1.82 1433 |  Colgate
 875  Sam Brown                 =  +1.11      250  |   +0.40 1218 |   +0.71  802 |  +11.34  647 |  Davidson
 876  Hunter Harding            =  +1.11      127  |   +1.44  383 |   -0.33 2073 |   +0.36 1574 |  Elon
 877  Kanaan Carlyle            =  +1.11      303  |   +1.00  665 |   +0.11 1539 |   +4.30 1175 |  Fla. Atlantic
 878  Sir Issac Herron          =  +1.11       90  |   +0.75  870 |   +0.36 1203 |   +6.42 1003 |  Temple
 879  Drew Scharnowski          =  +1.10       72  |   +0.59 1014 |   +0.51 1016 |  +15.67  373 |  Duke
 880  Imanuel Zorgvol           =  +1.10      128  |   +0.04 1628 |   +1.06  498 |   +1.28 1490 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Xavier Amos               =  +1.10      109  |   -0.25 1983 |   +1.35  327 |   +9.15  812 |  Loyola Chicago
 882  Trevon Carter-Givens      =  +1.10       92  |   -0.36 2115 |   +1.46  274 |  +13.99  466 |  Creighton
 883  Cedric Taylor III         =  +1.09      276  |   -0.13 1826 |   +1.22  387 |   +2.75 1332 |  Howard
 884  Anthony Nimani            =  +1.09      197  |   +0.23 1391 |   +0.86  664 |   +5.58 1072 |  Cornell
 885  TreVaun Clark             =  +1.09      109  |   +0.68  922 |   +0.42 1133 |   +6.16 1034 |  UT Arlington
 886  Evan Ashe                 =  +1.09      144  |   +0.54 1076 |   +0.56  962 |   +2.81 1326 |  Binghamton
 887  KJ LaMonte                =  +1.09      209  |   +0.54 1075 |   +0.55  966 |   -0.90 1698 |  Mercer
 888  Isaiah Lewis              =  +1.09       91  |   +0.05 1608 |   +1.04  522 |   -0.42 1654 |  A&M-Corpus Christi
 889  Kenyon DeMuynck           =  +1.09      199  |   +1.13  557 |   -0.04 1745 |   -3.98 1978 |  Idaho St.
 890  Kenyon Giles              =  +1.09      258  |   +1.35  427 |   -0.26 1993 |  +11.62  634 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Joah Chappelle            =  +1.09      140  |   +0.57 1044 |   +0.52  992 |   +4.62 1141 |  Tulane
 892  Antonio Dorn              =  +1.09       91  |   +0.99  675 |   +0.10 1551 |  +13.45  501 |  Wake Forest
 893  Jalen Haralson            =  +1.09      144  |   +0.85  801 |   +0.24 1346 |   +9.98  750 |  Tennessee
 894  Damarien Yates            =  +1.09       84  |   +0.15 1484 |   +0.94  596 |   -0.46 1659 |  North Ala.
 895  Kyler Fox                 =  +1.09       69  |   +0.71  902 |   +0.38 1179 |  +19.14  224 |  Tennessee Tech
 896  Jalen Vazquez             =  +1.09      227  |   +0.92  748 |   +0.17 1453 |   +3.92 1211 |  Lehigh
 897  Bubz Alvarez              =  +1.09      131  |   -0.06 1737 |   +1.14  454 |  +11.62  635 |  Houston Christian
 898  Brandon Lee               =  +1.08      215  |   +1.47  370 |   -0.38 2141 |   +7.41  939 |  James Madison
 899  Trevor Mullin             =  +1.08      313  |   +1.10  585 |   -0.01 1695 |   -2.73 1862 |  Yale
 900  Junior County             =  +1.08      132  |   +0.99  682 |   +0.10 1556 |  +10.47  712 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Kayvaun Mulready          =  +1.08      282  |   +1.93  183 |   -0.85 2634 |  +10.08  741 |  Georgetown
 902  Ven-Allen Lubin           =  +1.08      253  |   +0.75  865 |   +0.33 1230 |  +13.53  496 |  NC State
 903  Arne Osojnik              =  +1.08       87  |   -0.33 2071 |   +1.41  302 |   +2.33 1383 |  Northwestern St.
 904  Taj Manning               =  +1.08      125  |   +0.34 1288 |   +0.74  773 |  +17.02  317 |  Iowa St.
 905  Acen Jimenez              =  +1.08      117  |   +0.92  741 |   +0.15 1473 |   +6.17 1033 |  Dartmouth
 906  Jayden Tyler              =  +1.07      112  |   +0.01 1664 |   +1.07  495 |   +2.51 1357 |  Youngstown St.
 907  Tahaad Pettiford          =  +1.07      196  |   +1.23  500 |   -0.16 1858 |   +8.29  871 |  Auburn
 908  Darius Ratliff            =  +1.07      204  |   +0.65  954 |   +0.42 1124 |  +17.68  284 |  Southern California
 909  Austin Swartz             =  +1.07      278  |   +0.33 1306 |   +0.74  770 |   +5.45 1086 |  Creighton
 910  Bubu Benjamin             =  +1.07      194  |   +0.34 1291 |   +0.73  784 |   +8.25  874 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jaidyn Coon               =  +1.06       77  |   +0.49 1116 |   +0.57  937 |  +24.49   91 |  Iowa
 912  Isaiah Brown              =  +1.06      108  |   +0.86  796 |   +0.21 1389 |   +9.96  752 |  Florida
 913  Colin White               =  +1.06      107  |   +0.23 1399 |   +0.83  692 |  +10.80  683 |  Akron
 914  Kobi Williams             =  +1.06      172  |   +1.20  517 |   -0.14 1844 |   +7.48  933 |  Tulsa
 915  Quante Berry              =  +1.05      185  |   +0.92  744 |   +0.13 1499 |  +12.60  552 |  Lamar University
 916  Jaylin Stewart            =  +1.05      112  |   +1.54  339 |   -0.48 2247 |   +6.29 1017 |  SMU
 917  Gavin Doty                =  +1.05      188  |   +0.99  674 |   +0.06 1607 |  +12.27  579 |  Syracuse
 918  T.O. Barrett              =  +1.05      117  |   -0.89 2646 |   +1.94  117 |  +20.77  177 |  Vanderbilt
 919  Will Felton               =  +1.05      144  |   -0.48 2238 |   +1.53  238 |   +7.32  944 |  N.C. A&T
 920  Yonatan Levy              =  +1.04      188  |   +0.72  890 |   +0.32 1243 |   +5.00 1117 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Malick Kordel             =  +1.04      123  |   +0.24 1386 |   +0.80  718 |  +14.01  463 |  Minnesota
 922  Jacob Bascom              =  +1.04      100  |   -0.29 2025 |   +1.33  334 |   +3.61 1238 |  Central Mich.
 923  Sam Wright                =  +1.04      174  |   +0.86  793 |   +0.18 1444 |   +2.45 1366 |  Colgate
 924  Fynn Lastring             =  +1.03      110  |   +0.65  950 |   +0.38 1175 |   +7.89  902 |  New Mexico
 925  Kaden Magwood             =  +1.03       91  |   -0.04 1719 |   +1.08  487 |  +14.03  461 |  Murray St.
 926  Javan Simmons             =  +1.03      239  |   +0.94  719 |   +0.09 1567 |   +5.36 1095 |  Ohio
 927  Duke Brennan              =  +1.03       74  |   +0.60 1005 |   +0.44 1110 |  +21.06  168 |  Oklahoma
 928  Noah Lewis                =  +1.03      110  |   +0.43 1177 |   +0.60  905 |  +13.45  500 |  Wright St.
 929  Michael Zanoni            =  +1.03      290  |   +0.93  734 |   +0.09 1561 |   +2.52 1356 |  Penn
 930  Jordan Smith Jr           =  +1.02      209  |   +1.29  462 |   -0.27 1998 |   +6.86  975 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Jovan Milicevic           =  +1.02      227  |   -0.15 1851 |   +1.17  427 |  +12.00  602 |  Xavier
 932  Luke Wilson               =  +1.02      172  |   +0.41 1208 |   +0.62  884 |   +8.56  851 |  Syracuse
 933  Evan Chatman              =  +1.02      156  |   -1.06 2787 |   +2.08   77 |  +13.17  515 |  Baylor
 934  Seydina N'Diaye           =  +1.02      147  |   -0.01 1686 |   +1.03  529 |   +6.18 1031 |  FIU
 935  Korbin Dixon              =  +1.02       75  |   -0.26 1989 |   +1.27  355 |   +6.45 1001 |  Elon
 936  Xavier McKinney           =  +1.01      116  |   +1.32  449 |   -0.30 2040 |   +1.88 1426 |  Cleveland St.
 937  Nils Cooper               =  +1.01      181  |   -0.05 1732 |   +1.06  499 |   +1.98 1415 |  UC Irvine
 938  Kole Williams             =  +1.01      142  |   +0.96  706 |   +0.05 1609 |   +0.12 1592 |  Le Moyne
 939  Griffen Goodbary          =  +1.01       73  |   +0.30 1333 |   +0.70  807 |   +8.72  845 |  Drake
 940  Ben Oosterbaan            =  +1.01      195  |   -0.22 1935 |   +1.22  386 |   +8.20  877 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Jeremiah Cherry           =  +1.00      225  |   +1.33  441 |   -0.32 2059 |  +10.69  694 |  San Diego St.
 942  Diing Maiwen              =  +1.00       79  |   +0.10 1542 |   +0.90  635 |   +3.56 1246 |  FDU
 943  Sekou Konneh              =  +1.00      151  |   +1.25  498 |   -0.25 1974 |  +11.71  625 |  San Diego
 944  Quin Gorman               =  +1.00       65  |   +0.53 1084 |   +0.47 1063 |  +12.42  566 |  Stony Brook
 945  LA Pratt                  =  +1.00      303  |   +1.01  657 |   -0.01 1694 |   +0.67 1541 |  Northwestern
 946  Jay Rodgers               =  +1.00       88  |   +0.49 1123 |   +0.51 1013 |  +15.60  380 |  Penn St.
 947  Skyy Clark                =  +1.00      296  |   +1.15  548 |   -0.16 1861 |  +15.36  387 |  LSU
 948  Alonzo Dodd               =  +0.99      192  |   +1.25  495 |   -0.26 1990 |   -3.38 1932 |  East Texas A&M
 949  Kendall Campbell          =  +0.99      133  |   +1.00  664 |   -0.01 1691 |   +5.72 1063 |  ETSU
 950  Drae Vasser               =  +0.99       80  |   +0.54 1079 |   +0.45 1079 |   +3.97 1203 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jean Aranguren            =  +0.99      186  |   +0.33 1300 |   +0.66  848 |  +15.89  358 |  George Washington
 952  Joson Sanon               =  +0.99      167  |   +0.90  761 |   +0.09 1568 |  +13.41  504 |  West Virginia
 953  Tylis Jordan              =  +0.99      297  |   +1.58  317 |   -0.59 2381 |   +8.78  837 |  Georgia Tech
 954  Ty'Reek Coleman           =  +0.99      119  |   +0.74  877 |   +0.25 1331 |  +20.04  196 |  Iowa
 955  Kamari Jones              =  +0.98      105  |   -0.06 1743 |   +1.04  517 |   -1.16 1719 |  LIU
 956  Greg Jones                =  +0.98      213  |   +0.62  981 |   +0.36 1201 |   +2.13 1401 |  American
 957  Clyde Walters             =  +0.98       91  |   +0.08 1570 |   +0.90  638 |  +12.26  580 |  Providence
 958  Jayden Harris             =  +0.98      235  |   +0.51 1107 |   +0.47 1062 |   +3.03 1305 |  UMass Lowell
 959  Josh Ward                 =  +0.98      241  |   +1.02  652 |   -0.04 1741 |   +2.59 1345 |  Cal St. Fullerton
 960  LJ Smith                  =  +0.98      152  |   +0.89  770 |   +0.09 1565 |  +11.98  606 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Kayde Dotson              =  +0.97      104  |   +0.06 1594 |   +0.91  624 |   +4.44 1160 |  UC San Diego
 962  Davion Hannah             =  +0.97       99  |   -0.17 1877 |   +1.14  458 |  +18.50  247 |  South Carolina
 963  Kerem Konan               =  +0.97      209  |   +0.40 1222 |   +0.57  936 |   +7.44  936 |  Duquesne
 964  Jake Holmes               =  +0.97      143  |   +0.80  831 |   +0.16 1458 |   +1.03 1510 |  UC San Diego
 965  Zach Clemence             =  +0.97      193  |   +1.44  380 |   -0.47 2237 |  +10.33  725 |  Texas A&M
 966  Tanner Toolson            =  +0.96      245  |   +1.83  210 |   -0.87 2648 |  +10.72  692 |  TCU
 967  Ryan Beasley              =  +0.96      306  |   +0.66  939 |   +0.30 1278 |   +4.35 1171 |  Washington
 968  Josh Bowman               =  +0.96      101  |   +1.28  476 |   -0.32 2058 |   +8.53  853 |  Chattanooga
 969  Derek Rollins             =  +0.96      110  |   +0.58 1020 |   +0.37 1182 |   -1.08 1713 |  Lindenwood
 970  Cam Miles                 =  +0.95      301  |   +1.28  479 |   -0.33 2065 |   +2.39 1377 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Giannos Xanthopoulos      =  +0.95       85  |   -0.63 2395 |   +1.59  216 |   +6.13 1036 |  New Hampshire
 972  Brycen Blaine             =  +0.95      290  |   -0.49 2251 |   +1.44  288 |   +4.56 1149 |  East Carolina
 973  Vincent Neugebauer        =  +0.95      192  |   +0.05 1613 |   +0.89  639 |   +2.90 1314 |  Belmont
 974  Karim Rtail               =  +0.94      148  |   +2.04  153 |   -1.10 2850 |   +4.39 1165 |  Campbell
 975  Matthieu Biembongo        =  +0.94      111  |   -0.98 2732 |   +1.92  123 |   -0.22 1631 |  Western Ill.
 976  Jeremy Clayville          =  +0.94       89  |   +0.09 1563 |   +0.85  678 |   +0.00 1606 |  Le Moyne
 977  Chandler Jackson          =  +0.94      213  |   +1.16  540 |   -0.23 1946 |   -9.65 2497 |  Milwaukee
 978  Nick Townsend             =  +0.93      320  |   +0.54 1066 |   +0.39 1165 |   +6.67  990 |  Stanford
 979  Jonovan Wilkinson         =  +0.93      166  |   +1.37  419 |   -0.43 2203 |   +5.96 1042 |  St. Thomas (MN)
 980  Hank Alvey                =  +0.93      257  |   +0.44 1163 |   +0.49 1043 |   +2.18 1395 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Amon Dörries              =  +0.93      223  |   +2.16  131 |   -1.23 2928 |   +6.21 1025 |  Richmond
 982  Malachi Richmond          =  +0.93      142  |   +0.61  990 |   +0.32 1248 |   -7.25 2284 |  Eastern Wash.
 983  Adriel Nyorha             =  +0.93      275  |   +1.10  584 |   -0.17 1876 |   +5.20 1104 |  Pacific
 984  Dominik Robinson          =  +0.93      121  |   +1.19  523 |   -0.26 1986 |   +2.99 1309 |  Washington St.
 985  Jacob McFarland           =  +0.93       67  |   +0.96  701 |   -0.04 1731 |  +11.67  631 |  Pacific
 986  Khaafiq Myers             =  +0.92      235  |   +0.38 1246 |   +0.55  974 |   +6.80  978 |  Saint Joseph's
 987  Conrad Martinez           =  +0.92      141  |   +0.26 1366 |   +0.66  841 |  +14.19  445 |  High Point
 988  Nino Carter-Smith         =  +0.92       88  |   +0.88  777 |   +0.04 1619 |   +7.54  927 |  NIU
 989  Anthony Isaac Jr.         =  +0.92      161  |   +0.21 1422 |   +0.72  794 |   +3.95 1206 |  Purdue Fort Wayne
 990  Caleb Foster              =  +0.92      190  |   +0.32 1318 |   +0.60  898 |  +10.70  693 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Bo Ogden                  =  +0.92      114  |   +0.05 1606 |   +0.86  661 |  +19.99  198 |  Texas
 992  Luke Laczkowski           =  +0.92       84  |   +0.28 1353 |   +0.64  864 |  +13.41  505 |  Saint Louis
 993  Foday Sheriff             =  +0.91      189  |   +1.61  301 |   -0.70 2492 |   -5.07 2083 |  Chicago St.
 994  Curtis Williams Jr.       =  +0.91      216  |   +0.21 1420 |   +0.70  809 |  +13.00  524 |  High Point
 995  Conrad Luczynski          =  +0.91      131  |   +0.57 1034 |   +0.34 1221 |   -2.27 1817 |  Central Mich.
 996  Christian Jones           =  +0.91      181  |   +0.38 1242 |   +0.53  989 |  +14.12  452 |  Murray St.
 997  Joshua Dalton             =  +0.90      248  |   +0.57 1027 |   +0.33 1228 |   -2.04 1797 |  Elon
 998  Kris Keinys               =  +0.90      121  |   +0.42 1192 |   +0.48 1047 |  +10.93  677 |  Houston Christian
 999  Jaden Tengan              =  +0.90      254  |   +1.94  177 |   -1.04 2800 |   -2.41 1829 |  Long Beach St.
1000  Chris Riddle              =  +0.90       91  |   +1.03  642 |   -0.13 1826 |   +1.19 1498 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Josh Reed                 =  +0.90      244  |   +0.84  808 |   +0.06 1602 |  +10.78  686 |  Penn St.
1002  Cooper Schwieger          =  +0.90      128  |   +0.42 1187 |   +0.47 1060 |  +17.21  305 |  Florida St.
1003  Terrence Brown            =  +0.89      226  |   +0.40 1213 |   +0.49 1036 |   +6.51  998 |  North Carolina
1004  Terrance Arceneaux        =  +0.89      136  |   +0.76  861 |   +0.14 1495 |  +16.74  331 |  George Washington
1005  Elijah Parker             =  +0.89      111  |   +0.09 1560 |   +0.80  723 |   +1.43 1479 |  Central Conn. St.
1006  Matt Able                 =  +0.89      214  |   +1.44  386 |   -0.54 2333 |   +6.65  992 |  North Carolina
1007  Jameel Morris             =  +0.89      139  |   +0.27 1360 |   +0.63  877 |   -6.07 2176 |  Bethune-Cookman
1008  Brooklyn Hicks            =  +0.89      232  |   +0.05 1610 |   +0.83  690 |   +1.19 1497 |  CSUN
1009  Todd Brogna               =  +0.89      251  |   -0.03 1706 |   +0.92  618 |   -0.97 1704 |  Merrimack
1010  Rashad King               =  +0.88      314  |   +0.59 1009 |   +0.29 1290 |   -0.33 1642 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Jayce Nathaniel           =  +0.88      170  |   +0.43 1183 |   +0.45 1084 |   +6.05 1039 |  UIC
1012  Grant Neal                =  +0.88      159  |   +0.45 1157 |   +0.43 1114 |   -3.19 1914 |  Bellarmine
1013  Ashley Sims, II           =  +0.88      212  |   +0.53 1080 |   +0.35 1215 |   -7.90 2350 |  Southeastern La.
1014  Isaiah Sy                 =  +0.88      185  |   -0.92 2679 |   +1.80  159 |   +9.95  754 |  San Diego St.
1015  Jackson Holt              =  +0.88      121  |   -0.32 2060 |   +1.20  403 |   -0.66 1676 |  Eastern Ky.
1016  Aginaldo Neto             =  +0.87      320  |   +0.85  800 |   +0.02 1648 |   +7.01  964 |  Boise St.
1017  Massamba Diop             =  +0.87      195  |   +0.84  804 |   +0.03 1642 |   +7.29  945 |  Gonzaga
1018  Damien Mayo Jr.           =  +0.87      241  |   +1.44  387 |   -0.57 2357 |   +4.51 1157 |  Southern Ill.
1019  Cobi Campbell             =  +0.87       88  |   +1.54  337 |   -0.67 2459 |   +6.35 1009 |  Liberty
1020  Jackson Hicke             =  +0.86      298  |   -0.11 1802 |   +0.97  572 |   +1.91 1421 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Amadou Doumbia            =  +0.86      183  |   -0.26 1992 |   +1.12  463 |   +7.06  962 |  Arkansas St.
1022  Samson Aletan             =  +0.86       71  |   -0.11 1795 |   +0.97  577 |  +10.28  727 |  Providence
1023  Jordan Watford            =  +0.86      224  |   +1.97  166 |   -1.11 2854 |   -3.02 1892 |  Queens (NC)
1024  Ladji Coulibaly           =  +0.86      105  |   +0.32 1312 |   +0.54  980 |  +13.78  481 |  Seattle U
1025  Efeosa Oliogu-Elabor      =  +0.86      187  |   -0.03 1702 |   +0.89  647 |  +13.05  521 |  George Mason
1026  Trevon Lewis              =  +0.86       91  |   +0.17 1470 |   +0.69  829 |  -11.38 2628 |  Texas Southern
1027  Panagiotis Pagonis        =  +0.85      191  |   +0.63  968 |   +0.22 1373 |   +1.55 1456 |  Drexel
1028  Jaen Chatman              =  +0.85       77  |   +0.99  671 |   -0.14 1842 |  +17.67  285 |  Rhode Island
1029  Matas Buteliauskas        =  +0.85       74  |   -0.57 2327 |   +1.43  299 |   +1.78 1438 |  Buffalo
1030  Anton Bonke               =  +0.85      105  |   +0.13 1505 |   +0.72  789 |  +14.73  414 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Abou Magassa              =  +0.85      127  |   +0.97  688 |   -0.12 1822 |   -0.76 1683 |  UNC Asheville
1032  A'lahn Sumler             =  +0.85      272  |   +0.86  789 |   -0.01 1696 |  +12.43  564 |  Pittsburgh
1033  Jaxson Bell               =  +0.85       78  |   +0.22 1402 |   +0.62  878 |   +9.24  807 |  Furman
1034  Darnell Lloyd IV          =  +0.85      115  |   -0.86 2629 |   +1.71  183 |   +5.39 1091 |  Boston U.
1035  Jorke Aav                 =  +0.84      125  |   -0.27 2006 |   +1.12  466 |   +2.89 1316 |  Longwood
1036  John Carter               =  +0.84      138  |   -0.35 2103 |   +1.20  406 |  +11.22  654 |  Davidson
1037  Boogie Fland              =  +0.84      121  |   +0.45 1155 |   +0.40 1158 |   +3.92 1210 |  Florida
1038  Hamad Mousa               =  +0.84      201  |   +1.29  468 |   -0.45 2215 |   -5.13 2085 |  Cal Poly
1039  Shane Blakeney            =  +0.84      121  |   +0.47 1133 |   +0.37 1187 |  +13.81  479 |  South Carolina
1040  Buddy Hammer Jr.          =  +0.84      133  |   -0.00 1677 |   +0.84  684 |   +9.63  773 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Triston Wilson            =  +0.83      231  |   +1.18  529 |   -0.34 2094 |   -5.83 2157 |  Presbyterian
1042  Peteris Pinnis            =  +0.83       92  |   +0.11 1537 |   +0.73  788 |  +17.82  279 |  Oregon St.
1043  RJ Jones                  =  +0.83      100  |   +0.54 1069 |   +0.29 1293 |   +2.94 1310 |  Washington St.
1044  Money Williams            =  +0.83      197  |   +1.03  631 |   -0.20 1922 |   +7.91  899 |  Boston College
1045  Christopher Kirkpatrick   =  +0.83      217  |   +0.86  794 |   -0.03 1717 |   +3.17 1290 |  Princeton
1046  Mason Ritter              =  +0.83      235  |   +0.95  710 |   -0.12 1824 |   +7.68  916 |  Columbia
1047  Jah Hatchett              =  +0.83      212  |   +0.42 1188 |   +0.41 1145 |   +6.61  994 |  Fairfield
1048  CJ Beaumont               =  +0.82       86  |   +0.13 1509 |   +0.70  815 |  +11.12  659 |  Kennesaw St.
1049  Jack Janicki              =  +0.82      104  |   +0.52 1094 |   +0.30 1268 |  +13.53  497 |  Wisconsin
1050  Gavin Ripp                =  +0.82      231  |   +0.56 1049 |   +0.27 1316 |   +5.32 1099 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Jevon Hill                =  +0.82      169  |   +1.29  469 |   -0.47 2230 |   +9.46  790 |  San Diego
1052  Marqui Worthy             =  +0.82      188  |   +1.17  537 |   -0.34 2091 |   +9.18  809 |  San Diego
1053  Macon Emory               =  +0.82      146  |   +0.37 1263 |   +0.46 1077 |   +8.47  859 |  Tulsa
1054  Bangot Dak                =  +0.82      136  |   +0.18 1459 |   +0.64  865 |  +19.46  214 |  Vanderbilt
1055  Emmanuel Innocenti        =  +0.82      100  |   +0.63  969 |   +0.19 1426 |  +10.27  728 |  Arizona St.
1056  Zander Carter             =  +0.82      253  |   +0.81  828 |   +0.01 1666 |   +2.49 1362 |  Liberty
1057  Desmond Kent Jr.          =  +0.82      107  |   +0.63  972 |   +0.18 1428 |   -5.43 2121 |  A&M-Corpus Christi
1058  Austin Parks              =  +0.82      192  |   -0.08 1764 |   +0.90  633 |   +1.89 1423 |  Toledo
1059  Caden Powell              =  +0.81      168  |   +0.60 1003 |   +0.21 1381 |  +10.44  717 |  Baylor
1060  Akai Fleming              =  +0.81       96  |   +0.65  955 |   +0.16 1460 |  +15.34  389 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Chendall Weaver           =  +0.81      152  |   +0.11 1541 |   +0.70  806 |  +18.48  250 |  Houston
1062  Gabriel Landeira          =  +0.81      115  |   +0.60 1006 |   +0.21 1384 |  +12.52  558 |  Georgetown
1063  Hunter Carter             =  +0.81       67  |   +0.09 1567 |   +0.72  791 |   +2.39 1375 |  Nicholls
1064  Aden Holloway             =  +0.81      209  |   +0.61  995 |   +0.20 1407 |   +3.59 1241 |  Alabama
1065  Jaden Toombs              =  +0.80      248  |   +1.18  531 |   -0.37 2131 |  +10.16  732 |  SMU
1066  Dallas Gardner            =  +0.80      345  |   +0.74  875 |   +0.06 1598 |   +0.05 1598 |  Ga. Southern
1067  Jeff Nwankwo              =  +0.80      225  |   +0.14 1494 |   +0.66  852 |   -0.53 1664 |  Youngstown St.
1068  Ethan Taylor              =  +0.80      105  |   +0.35 1277 |   +0.45 1096 |  +14.09  455 |  Michigan St.
1069  Jazz Gardner              =  +0.80      138  |   -0.22 1944 |   +1.02  537 |   +9.58  781 |  Saint Mary's (CA)
1070  Neiko Mundey              =  +0.80       66  |   +0.70  913 |   +0.10 1548 |  +17.63  289 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Roor Akhuar               =  +0.80      155  |   -0.60 2351 |   +1.40  308 |   +7.71  912 |  Fordham
1072  Justin Román              =  +0.80      166  |   +0.22 1407 |   +0.58  929 |   +4.98 1118 |  FIU
1073  Jake Davis                =  +0.80      101  |   -0.78 2547 |   +1.58  223 |   -0.04 1614 |  Cal Poly
1074  BJ Ranson                 =  +0.80      225  |   -0.06 1740 |   +0.86  671 |   +6.77  980 |  Saint Joseph's
1075  Luke Moore                =  +0.80      193  |   -0.02 1695 |   +0.82  706 |   -5.01 2074 |  Central Ark.
1076  LaDricus Pittman          =  +0.79      212  |   +0.79  844 |   +0.01 1667 |   +0.63 1545 |  Drexel
1077  Brett Freeman             =  +0.79      103  |   +0.00 1666 |   +0.79  737 |   +4.26 1180 |  Tarleton St.
1078  Erik Makke                =  +0.79      161  |   +1.43  388 |   -0.64 2435 |   +3.37 1265 |  SFA
1079  Andrija Vukovic           =  +0.79       74  |   +1.21  509 |   -0.42 2186 |  +19.29  218 |  George Washington
1080  Tyus Parrish-Tillman      =  +0.79      210  |   +0.07 1588 |   +0.72  790 |   -0.77 1684 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Oliver Kanden             =  +0.79      100  |   +1.71  262 |   -0.92 2698 |   +3.46 1258 |  Pepperdine
1082  Martay Barnes             =  +0.79      133  |   +0.52 1093 |   +0.27 1317 |  +15.54  381 |  Florida St.
1083  Ethan Croley              =  +0.79      229  |   +1.52  346 |   -0.73 2527 |   -0.60 1671 |  Jacksonville St.
1084  Izaiah Pasha              =  +0.79      160  |   +0.28 1355 |   +0.51 1021 |   +8.74  841 |  Duquesne
1085  Goc Malual                =  +0.79       65  |   -1.15 2849 |   +1.94  120 |  +11.07  662 |  Colorado
1086  Jayden Dawson             =  +0.79      183  |   +0.04 1625 |   +0.75  767 |   +3.93 1208 |  Loyola Chicago
1087  Sean Logan                =  +0.78      215  |   -0.81 2582 |   +1.59  214 |   +7.07  960 |  Saint Joseph's
1088  Izan Almansa              =  +0.78      172  |   +0.05 1611 |   +0.73  779 |   +4.73 1133 |  Gonzaga
1089  Rob Lee Jr.               =  +0.78      162  |   +0.33 1292 |   +0.45 1090 |   +5.91 1046 |  Western Mich.
1090  Peyton Marshall           =  +0.78       90  |   +0.71  904 |   +0.08 1585 |  +10.57  703 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Lazar Djokovic            =  +0.78      222  |   +0.00 1669 |   +0.78  747 |   +7.70  913 |  VCU
1092  Tianhao (Howie) Wu        =  +0.78       87  |   +1.13  564 |   -0.35 2097 |  -11.66 2650 |  Mississippi Val.
1093  Chance Westry             =  +0.78      152  |   +0.32 1311 |   +0.46 1078 |  +12.35  573 |  Xavier
1094  Dante Censori-Hercules    =  +0.78      135  |   -0.10 1785 |   +0.88  652 |   +0.35 1576 |  Portland
1095  Stefanos Spartalis        =  +0.77      273  |   -0.69 2456 |   +1.46  269 |   -9.24 2464 |  Monmouth
1096  Gediminas Alisas          =  +0.77      146  |   +1.33  436 |   -0.56 2350 |   +3.93 1209 |  SFA
1097  Luka Savanovic            =  +0.77       94  |   +0.42 1190 |   +0.35 1206 |   +3.40 1260 |  Campbell
1098  Emmanuel Okorafor         =  +0.77       99  |   +0.60 1000 |   +0.17 1450 |   +9.81  761 |  Wichita St.
1099  Kyran Tilley              =  +0.77      223  |   -0.09 1771 |   +0.86  665 |   +2.50 1358 |  Louisiana Tech
1100  Jalen Wilson              =  +0.77      149  |   -0.40 2155 |   +1.17  424 |   -3.70 1959 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Boubacar Djigo            =  +0.77       91  |   +0.21 1421 |   +0.56  953 |   +9.68  770 |  Marshall
1102  CJ Jones                  =  +0.76      232  |   -0.14 1843 |   +0.90  630 |   +4.52 1156 |  Pacific
1103  Kyle Evans                =  +0.76      143  |   -0.17 1879 |   +0.93  606 |  +13.29  512 |  NC State
1104  Carter Bjerke             =  +0.76      252  |   +0.94  722 |   -0.18 1888 |   +4.03 1197 |  St. Thomas (MN)
1105  Josiah Sanders            =  +0.76      223  |   -0.13 1834 |   +0.89  645 |   +4.72 1134 |  Colorado
1106  LeJuan Watts              =  +0.75      264  |   +0.73  884 |   +0.03 1643 |   +4.05 1193 |  Washington
1107  LJ Hackman                =  +0.75      171  |   +1.02  648 |   -0.27 2000 |   +1.40 1480 |  Western Ky.
1108  Iyran Francis Jr.         =  +0.75      155  |   +0.73  879 |   +0.01 1657 |   +3.80 1219 |  Louisiana Tech
1109  Logan Imes                =  +0.75      209  |   +0.05 1605 |   +0.69  819 |   +7.35  941 |  Notre Dame
1110  Cade Phillips             =  +0.75       89  |   -0.41 2159 |   +1.15  437 |  +22.84  125 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Moussa Konare             =  +0.75      118  |   -0.28 2014 |   +1.03  533 |   +2.73 1333 |  Western Ky.
1112  Aaron Bradshaw            =  +0.75      136  |   +0.14 1496 |   +0.60  895 |   -7.06 2266 |  Tennessee St.
1113  Jordan Pyke               =  +0.75      244  |   +1.02  651 |   -0.27 2008 |   +8.53  854 |  Arkansas St.
1114  Christian King            =  +0.75      146  |   +0.86  791 |   -0.12 1818 |   +2.03 1412 |  Montana St.
1115  Josiah Shackelford        =  +0.74      243  |   +1.47  367 |   -0.72 2516 |   +4.44 1161 |  Bowling Green
1116  Ruben Dominguez           =  +0.74      144  |   -1.44 3019 |   +2.18   60 |  +15.04  403 |  Xavier
1117  Devin Williams            =  +0.74      171  |   +0.41 1207 |   +0.33 1224 |   +8.19  878 |  Seton Hall
1118  Kalu Anya                 =  +0.74      115  |   +0.47 1134 |   +0.27 1313 |  +14.18  447 |  Virginia
1119  Elijah Moore              =  +0.74      133  |   +0.75  869 |   -0.01 1692 |   -0.06 1616 |  McNeese
1120  Dusan Makitan             =  +0.74      270  |   +1.42  395 |   -0.68 2471 |   +5.16 1109 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Tristan Burth             =  +0.74      183  |   -0.22 1937 |   +0.95  585 |   -1.37 1737 |  New Haven
1122  Abdramane Siby            =  +0.73      113  |   +0.54 1071 |   +0.19 1413 |  +11.37  646 |  Syracuse
1123  Malachi Moreno            =  +0.73      228  |   +2.25  116 |   -1.52 3070 |   +3.68 1231 |  Kentucky
1124  Nehemiah Pollard          =  +0.73       85  |   +0.44 1165 |   +0.29 1292 |   +3.76 1222 |  Portland St.
1125  Elton James               =  +0.73      126  |   +1.02  646 |   -0.30 2022 |   +2.11 1405 |  Ga. Southern
1126  Sam Orme                  =  +0.73      151  |   -0.01 1682 |   +0.74  775 |  +12.97  526 |  Nebraska
1127  Isaiah Mbeng              =  +0.73      178  |   +0.60  998 |   +0.12 1514 |   -0.32 1640 |  Elon
1128  Brayden Boe               =  +0.72       87  |   +0.50 1111 |   +0.22 1371 |  +20.83  174 |  Utah St.
1129  Vice Zanki                =  +0.72       91  |   +0.53 1081 |   +0.19 1425 |   +2.13 1402 |  La Salle
1130  Chase Martin              =  +0.72      133  |   -0.11 1801 |   +0.83  694 |   +1.88 1427 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Myles Blackley            =  +0.72      189  |   -0.79 2555 |   +1.51  247 |   +2.14 1398 |  New Hampshire
1132  Ian Inman                 =  +0.72      182  |   +0.62  983 |   +0.10 1558 |   +5.57 1073 |  Colorado
1133  Rory Hawke                =  +0.71       94  |   +1.29  461 |   -0.58 2374 |  +13.61  490 |  Saint Mary's (CA)
1134  Kevin Paul Jr.            =  +0.71      113  |   +0.55 1064 |   +0.16 1457 |   +6.34 1010 |  Alabama A&M
1135  Aidan Cammann             =  +0.71      147  |   +0.57 1037 |   +0.14 1487 |   +9.41  795 |  Stanford
1136  Samuel Hincapie           =  +0.71      242  |   +0.21 1413 |   +0.49 1034 |   +1.40 1481 |  North Dakota
1137  Jhett Carter              =  +0.70      196  |   +1.19  519 |   -0.49 2254 |   -0.56 1666 |  Wofford
1138  Jerrin Samuel             =  +0.70       93  |   -0.01 1689 |   +0.72  793 |   +9.89  757 |  Furman
1139  Nolan Groves              =  +0.70      140  |   -1.47 3031 |   +2.17   63 |  +12.15  586 |  Minnesota
1140  Ali Assran                =  +0.70       89  |   -0.21 1927 |   +0.91  623 |   -1.68 1764 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Pearson Carmichael        =  +0.70      209  |   +0.20 1435 |   +0.50 1031 |   +7.88  904 |  Boise St.
1142  Ethan Lin                 =  +0.69      181  |   +1.26  488 |   -0.57 2355 |   +3.29 1275 |  Penn
1143  Jalyn Collingwood         =  +0.69       90  |   +0.31 1326 |   +0.38 1181 |   +8.99  826 |  Mississippi St.
1144  Khaman Maker              =  +0.69      144  |   -0.18 1888 |   +0.87  659 |   +7.21  952 |  Marshall
1145  Benicio Leons             =  +0.68      156  |   +0.06 1597 |   +0.62  882 |   -4.12 1989 |  Stonehill
1146  Matt Dann                 =  +0.68       68  |   +0.50 1115 |   +0.18 1431 |   -3.68 1953 |  Sam Houston
1147  Jimmy Oladokun Jr.        =  +0.68      221  |   -0.46 2225 |   +1.14  453 |   +2.20 1393 |  Rice
1148  Siebe Ledegen             =  +0.68      228  |   +1.29  465 |   -0.61 2403 |   +5.34 1098 |  Ohio
1149  Kylan Howze               =  +0.68      168  |   +0.02 1648 |   +0.66  846 |   +7.70  915 |  Old Dominion
1150  Dontrez Williams          =  +0.68      220  |   +0.53 1087 |   +0.15 1478 |   +2.82 1324 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Max Pikaar                =  +0.67      245  |   +0.95  715 |   -0.27 2002 |   +3.81 1217 |  Southern Ill.
1152  Omaha Biliew              =  +0.67       65  |   +0.79  843 |   -0.11 1815 |  +17.96  273 |  Grand Canyon
1153  Sean Pouedet              =  +0.67       89  |   -0.18 1887 |   +0.85  680 |   +6.81  977 |  CSU Bakersfield
1154  Jasai Miles               =  +0.67      254  |   +0.38 1245 |   +0.29 1283 |   +4.56 1150 |  LMU (CA)
1155  Jemai Lake                =  +0.67      120  |   +0.73  882 |   -0.06 1765 |  +17.04  315 |  Oregon St.
1156  Evan Boisdur              =  +0.67      207  |   +0.22 1410 |   +0.45 1088 |   -1.19 1720 |  Abilene Christian
1157  Aidan Rice                =  +0.67      181  |   -0.05 1728 |   +0.72  792 |   +0.66 1543 |  UC Riverside
1158  De'Ante Green             =  +0.67      248  |   +0.39 1234 |   +0.28 1299 |   +7.81  907 |  Tennessee Tech
1159  Maxim Logue               =  +0.66       87  |   -0.27 2002 |   +0.93  602 |   +5.02 1114 |  Memphis
1160  Lazerek Houston           =  +0.66      244  |   +1.38  410 |   -0.72 2506 |   -1.02 1708 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Chike Ndefo               =  +0.66      113  |   -1.90 3181 |   +2.56   29 |   +8.41  863 |  Towson
1162  Lenny Anigbata            =  +0.66      229  |   +0.66  940 |   -0.00 1680 |   +3.11 1297 |  Chattanooga
1163  Tai Turnage               =  +0.65      170  |   +0.92  743 |   -0.27 1997 |   -0.09 1619 |  Quinnipiac
1164  Dominykas Pleta           =  +0.65      152  |   -0.14 1847 |   +0.80  731 |  +11.60  637 |  Iowa St.
1165  Riley Jacobs              =  +0.65      231  |   +0.73  880 |   -0.08 1784 |   -7.08 2267 |  UMBC
1166  AJ Levine                 =  +0.65       78  |   -0.15 1854 |   +0.80  727 |   +4.08 1191 |  Penn
1167  Harris Reynolds           =  +0.65       66  |   +0.04 1623 |   +0.61  894 |   +7.93  898 |  Clemson
1168  Josh Ahayere              =  +0.65      183  |   +0.91  750 |   -0.27 1996 |   +0.85 1526 |  Colgate
1169  Dean Shepherd             =  +0.64      102  |   +0.12 1514 |   +0.52  995 |   +3.13 1296 |  Delaware St.
1170  Adam Harakow              =  +0.64      168  |   -0.22 1942 |   +0.86  660 |   +6.41 1004 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Antoine Hurns             =  +0.64       78  |   -0.55 2300 |   +1.19  412 |  +11.24  653 |  N.C. A&T
1172  Tyrell Ward               =  +0.64       80  |   +0.23 1393 |   +0.40 1150 |  +12.44  562 |  VCU
1173  Jaylen Benard             =  +0.64      254  |   +0.41 1197 |   +0.22 1370 |   +0.46 1558 |  Longwood
1174  Abdullah Ahmed            =  +0.64      133  |   -1.15 2850 |   +1.79  163 |   +4.92 1121 |  Massachusetts
1175  Isaiah Williams           =  +0.64      124  |   -0.00 1672 |   +0.64  867 |   +9.62  775 |  Wright St.
1176  Aaron Goldstein           =  +0.63      124  |   +1.03  636 |   -0.40 2153 |   +2.47 1364 |  South Alabama
1177  Evan Stinson              =  +0.63      164  |   -0.57 2326 |   +1.20  399 |   +4.40 1163 |  Stanford
1178  AJ Clark                  =  +0.63       80  |   +0.25 1375 |   +0.38 1173 |   +3.60 1239 |  VMI
1179  Antione West              =  +0.63      225  |   +0.73  885 |   -0.10 1799 |   +6.77  981 |  Purdue
1180  Michael Belle             =  +0.63      126  |   +0.65  952 |   -0.02 1707 |   +7.57  924 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Jayden Riley              =  +0.63       86  |   +0.15 1486 |   +0.48 1053 |   -2.32 1824 |  SIUE
1182  Chandler Watts            =  +0.63      119  |   +0.39 1232 |   +0.24 1342 |   -0.34 1644 |  Southern Miss.
1183  Jamarion Davis-Fleming    =  +0.63      103  |   -0.82 2587 |   +1.45  280 |   +5.79 1056 |  Alabama
1184  Noah Cleveland            =  +0.63      181  |   -0.38 2131 |   +1.00  559 |   +1.80 1435 |  Illinois St.
1185  Amarri Monroe             =  +0.63      165  |   +0.99  681 |   -0.36 2116 |   +7.54  926 |  Syracuse
1186  Jay Tyler                 =  +0.62      172  |   +0.31 1321 |   +0.31 1254 |   +1.87 1429 |  Louisiana Tech
1187  Edward Onyia              =  +0.62      157  |   +0.18 1463 |   +0.45 1095 |   +0.22 1583 |  Marist
1188  Milhan Charles            =  +0.62      123  |   +0.49 1118 |   +0.13 1506 |   +6.13 1037 |  Fla. Atlantic
1189  Elijah Mahi               =  +0.62      221  |   +1.08  601 |   -0.45 2222 |   +7.49  932 |  Santa Clara
1190  Cayden Vasko              =  +0.62       68  |   +0.34 1287 |   +0.28 1302 |  +12.64  547 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Isaiah Barganier          =  +0.62       78  |   -0.04 1710 |   +0.66  850 |   -7.14 2275 |  Alabama St.
1192  Kam Craft                 =  +0.62      264  |   +1.19  518 |   -0.58 2367 |   +8.77  838 |  Georgia Tech
1193  Kiyan Anthony             =  +0.62      178  |   +0.26 1370 |   +0.36 1200 |   +6.71  986 |  Syracuse
1194  Victor Okojie             =  +0.61      284  |   +0.64  956 |   -0.03 1722 |   +2.10 1407 |  UMass Lowell
1195  Thomas Bassong            =  +0.61      185  |   +0.19 1442 |   +0.42 1127 |   +6.99  967 |  Mississippi St.
1196  Bruce Branch III          =  +0.61      256  |   -0.16 1870 |   +0.77  750 |  +11.59  638 |  BYU
1197  Kaleb Popotte             =  +0.61       83  |   -0.53 2285 |   +1.14  451 |   -5.55 2131 |  Chicago St.
1198  Reid Ducharme             =  +0.61      250  |   +0.83  815 |   -0.22 1943 |   +2.47 1363 |  Siena
1199  Je'Shawn Stevenson        =  +0.60      259  |   +0.97  696 |   -0.36 2117 |   +2.37 1379 |  North Texas
1200  Olivier Rioux             =  +0.60      125  |   +0.23 1392 |   +0.37 1188 |   +1.45 1475 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Jed Miller                =  +0.60      183  |   +0.77  852 |   -0.17 1878 |   +1.07 1507 |  Montana St.
1202  DaKari Spear              =  +0.60      104  |   -1.45 3021 |   +2.05   87 |  +18.67  238 |  Texas Tech
1203  Preston Fowler            =  +0.60      239  |   +1.10  586 |   -0.49 2263 |   +5.76 1058 |  James Madison
1204  Makhan Diouf              =  +0.60      160  |   -0.32 2059 |   +0.92  616 |   -2.24 1813 |  Lindenwood
1205  Will McClendon            =  +0.60      164  |   +0.62  980 |   -0.02 1709 |   +2.87 1320 |  Pepperdine
1206  Yoav Berman               =  +0.60      209  |   +0.66  946 |   -0.06 1763 |   +5.64 1070 |  Duquesne
1207  Ryan Blount               =  +0.60      167  |   +0.32 1310 |   +0.27 1309 |   +1.90 1422 |  Tulane
1208  Alon Michaeli             =  +0.59      127  |   -0.16 1860 |   +0.75  764 |   +7.46  935 |  Saint Louis
1209  Eric Chatfield Jr         =  +0.59      123  |   +0.71  903 |   -0.12 1817 |   +0.72 1539 |  Bryant
1210  Sean Jones                =  +0.59      316  |   -0.16 1873 |   +0.75  759 |   -1.38 1740 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Jahki Gupton              =  +0.59      120  |   +2.48   73 |   -1.89 3186 |   -6.82 2245 |  Norfolk St.
1212  Gasper Kocevar            =  +0.59       80  |   +0.08 1572 |   +0.51 1019 |   +7.52  928 |  Howard
1213  Julius Thedford           =  +0.59      172  |   +0.85  803 |   -0.26 1985 |   +4.08 1192 |  Memphis
1214  Mohammad Habhab           =  +0.59      235  |   +0.15 1489 |   +0.44 1099 |   +3.06 1302 |  Eastern Mich.
1215  Wyatt DeGraaf             =  +0.59       94  |   +0.15 1483 |   +0.43 1113 |   +3.79 1220 |  Brown
1216  Diego Garavaglia          =  +0.59       80  |   +0.75  871 |   -0.16 1867 |  +14.04  458 |  Rutgers
1217  Sheridan Sharp            =  +0.58      227  |   -0.48 2242 |   +1.06  496 |   -5.81 2155 |  Nicholls
1218  Dallas Thomas             =  +0.58      185  |   +0.46 1144 |   +0.12 1517 |   +2.65 1340 |  Clemson
1219  Shey Eberwein             =  +0.58      133  |   +0.67  930 |   -0.09 1787 |   +1.93 1418 |  UTSA
1220  Felipe Quinones           =  +0.58      290  |   +1.61  303 |   -1.03 2786 |   +3.19 1286 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Paulius Narvilas          =  +0.58      221  |   +0.64  967 |   -0.06 1756 |   +2.58 1346 |  VMI
1222  Jeremy Elyzee             =  +0.58      267  |   +1.62  298 |   -1.04 2798 |   +3.83 1214 |  UAB
1223  Solomon Ominu             =  +0.58      128  |   +0.06 1599 |   +0.52  999 |   -7.52 2318 |  LSU New Orleans
1224  Kris Parker               =  +0.58      146  |   -1.06 2785 |   +1.64  203 |   +8.53  855 |  Kennesaw St.
1225  Malachi Johnson           =  +0.58      229  |   +0.35 1280 |   +0.22 1367 |   -5.36 2109 |  Idaho St.
1226  Jarne Elouna Eyenga       =  +0.58      130  |   +1.35  428 |   -0.78 2567 |   +1.73 1443 |  Rice
1227  Bryce Heard               =  +0.57      218  |   +0.02 1646 |   +0.56  964 |   +9.74  766 |  Wichita St.
1228  Hudson Mayes              =  +0.57      179  |   +1.42  393 |   -0.85 2630 |   +9.31  801 |  New Mexico
1229  Tama Isaac                =  +0.57      192  |   -0.24 1965 |   +0.81  715 |   +0.41 1568 |  UC Irvine
1230  Jayden Pretty             =  +0.57      111  |   +0.12 1516 |   +0.45 1086 |   +0.77 1534 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jeremy Foumena            =  +0.57      128  |   +0.60 1004 |   -0.03 1714 |   +4.20 1182 |  UNLV
1232  Tyler Harris              =  +0.57       83  |   -0.91 2666 |   +1.48  259 |   +5.87 1048 |  UNLV
1233  Ayden Johnson             =  +0.57      233  |   -0.11 1789 |   +0.67  836 |   -1.60 1757 |  Merrimack
1234  Elias Obenyah             =  +0.57      113  |   +0.12 1527 |   +0.45 1087 |   +4.60 1142 |  Stanford
1235  Kameron Foman             =  +0.56      249  |   +0.55 1058 |   +0.01 1660 |   -6.85 2250 |  Chicago St.
1236  Jackson Rasmussen         =  +0.56       76  |   +0.24 1384 |   +0.32 1234 |  +18.41  252 |  Oregon St.
1237  Myles Rigsby              =  +0.56      203  |   -0.80 2563 |   +1.36  324 |   +5.52 1079 |  Tulsa
1238  Dillon Watt               =  +0.56      246  |   +0.21 1423 |   +0.35 1210 |   -0.33 1643 |  Army West Point
1239  Landon Vanderwarker       =  +0.56      114  |   -0.92 2676 |   +1.48  264 |   +1.79 1437 |  Kent St.
1240  Harrison Beauchamp        =  +0.56      100  |   +1.08  596 |   -0.53 2303 |   -5.52 2129 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  JaQualon "JQ" Roberts     =  +0.56      107  |   -0.37 2124 |   +0.93  612 |  +10.76  689 |  Davidson
1242  Dylan James               =  +0.55      188  |   -0.63 2397 |   +1.19  415 |  +16.83  326 |  George Washington
1243  TJ Power                  =  +0.55      296  |   +0.15 1485 |   +0.39 1160 |   +0.93 1518 |  Penn
1244  Elmarko Jackson           =  +0.54      280  |   +1.45  375 |   -0.90 2682 |   +8.61  850 |  Georgetown
1245  Sean Cusano               =  +0.54      113  |   +1.12  567 |   -0.58 2370 |   +4.58 1145 |  Chattanooga
1246  Tyler Wagner              =  +0.54      120  |   -0.20 1913 |   +0.75  766 |   +0.74 1536 |  North Dakota
1247  Chansey Willis Jr.        =  +0.54      219  |   +0.43 1184 |   +0.11 1530 |   -1.07 1712 |  Kent St.
1248  Zack Davidson             =  +0.54      177  |   +0.09 1568 |   +0.45 1080 |   +3.19 1284 |  Hawaii
1249  Jason Fontenet II         =  +0.54      240  |   +0.38 1243 |   +0.16 1461 |  +12.17  585 |  Rhode Island
1250  Isaiah Chappell           =  +0.54      246  |   +0.26 1367 |   +0.28 1304 |   +3.60 1240 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Riley Kugel               =  +0.54      206  |   +1.18  525 |   -0.65 2441 |   +6.13 1035 |  UCF
1252  Terry McMorris            =  +0.53      147  |   +0.33 1297 |   +0.20 1398 |   +8.35  866 |  San Diego
1253  Okku Federiko             =  +0.53      250  |   +0.05 1615 |   +0.48 1046 |   -0.14 1623 |  Northwestern
1254  Logan Duncomb             =  +0.53      258  |   +1.83  211 |   -1.30 2970 |  +10.35  724 |  Notre Dame
1255  Nigel James Jr.           =  +0.53      220  |   -1.42 3009 |   +1.94  116 |   +9.84  759 |  Marquette
1256  Rylie Marshall            =  +0.52       83  |   -0.11 1793 |   +0.63  872 |   -1.94 1786 |  Central Ark.
1257  Ethan Sabec               =  +0.52       81  |   -0.11 1792 |   +0.63  874 |   +4.93 1120 |  Princeton
1258  Malik Mack                =  +0.52      313  |   +0.36 1274 |   +0.16 1459 |   +3.30 1273 |  Providence
1259  Erwann Bussing            =  +0.52      133  |   -0.15 1856 |   +0.67  839 |   +0.29 1581 |  UAlbany
1260  Tyler Behrend             =  +0.51      134  |   +0.37 1260 |   +0.15 1481 |  +10.66  697 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Jaden Slaughter           =  +0.51      148  |   +0.54 1074 |   -0.03 1727 |   +0.39 1569 |  Sacred Heart
1262  Maruan Cicic              =  +0.50       94  |   +1.20  514 |   -0.70 2488 |   -3.12 1904 |  Green Bay
1263  Davis Fogle               =  +0.50      276  |   +0.30 1338 |   +0.20 1394 |   +4.70 1135 |  Gonzaga
1264  Eren Banks                =  +0.50      178  |   +0.36 1267 |   +0.14 1486 |   +0.00 1607 |  App State
1265  Mikah Ballew              =  +0.50      214  |   +0.84  812 |   -0.34 2081 |   -0.44 1658 |  CSUN
1266  Eric Michaels             =  +0.50      181  |   -0.04 1716 |   +0.54  979 |   +1.54 1457 |  American
1267  Blake Buchanan            =  +0.50      151  |   -1.02 2762 |   +1.52  242 |  +12.11  589 |  Iowa St.
1268  Dillon Tingler            =  +0.50      139  |   +0.21 1415 |   +0.29 1297 |   +0.87 1522 |  Drexel
1269  Mookie Cook               =  +0.49      138  |   +0.47 1131 |   +0.02 1650 |   +5.70 1064 |  San Jose St.
1270  Cam Thrower               =  +0.49      130  |   +0.37 1249 |   +0.12 1526 |   -1.00 1707 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Precious Idiaru           =  +0.49      201  |   +0.62  979 |   -0.14 1839 |   +1.51 1465 |  IU Indy
1272  Jameel Brown              =  +0.48      138  |   -0.91 2669 |   +1.40  307 |   +4.56 1151 |  Delaware
1273  Luke Skaljac              =  +0.48      182  |   +0.38 1244 |   +0.10 1542 |   +6.37 1006 |  Miami (OH)
1274  Lance Waddles             =  +0.48      292  |   +1.56  326 |   -1.08 2832 |   -0.24 1632 |  Campbell
1275  Louie Semona              =  +0.48      104  |   +0.78  848 |   -0.30 2027 |   +2.85 1321 |  Illinois St.
1276  Mohamed Sankhe            =  +0.48       87  |   -0.55 2308 |   +1.03  530 |   -0.95 1702 |  Washington St.
1277  Jalin Holland             =  +0.48      186  |   -0.30 2037 |   +0.77  748 |   +4.33 1173 |  Colorado
1278  Mikehi Williams           =  +0.47      137  |   +0.48 1126 |   -0.01 1689 |   +3.99 1200 |  Cornell
1279  Connor Dubsky             =  +0.47      198  |   +1.44  381 |   -0.97 2736 |   -3.09 1900 |  UNC Asheville
1280  Marqus Marion             =  +0.47      160  |   -0.21 1925 |   +0.68  832 |   -0.02 1611 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Blake Forrest             =  +0.47      153  |   +0.12 1524 |   +0.35 1208 |   -0.15 1624 |  Colgate
1282  Derrion Reid              =  +0.47      223  |   +0.12 1526 |   +0.35 1212 |   +7.07  961 |  Oklahoma
1283  Jon Mekonnen              =  +0.47      193  |   +1.11  575 |   -0.64 2436 |   +4.27 1179 |  South Dakota St.
1284  Spencer Ahrens            =  +0.47      293  |   +1.79  230 |   -1.32 2981 |   +6.21 1027 |  Boise St.
1285  Wei Lin                   =  +0.47      129  |   +0.64  965 |   -0.17 1881 |   +4.64 1140 |  Oregon
1286  Bryson Lucas              =  +0.46      215  |   +1.96  170 |   -1.49 3057 |   -2.25 1815 |  FGCU
1287  Jaylen Alexander          =  +0.46      160  |   -1.09 2814 |   +1.56  231 |   -2.49 1838 |  Kansas St.
1288  Ryan Hunt                 =  +0.46      109  |   +0.71  905 |   -0.24 1967 |  +10.95  675 |  TCU
1289  Daniel Jacobsen           =  +0.46      234  |   +0.70  915 |   -0.23 1955 |   +6.61  995 |  Purdue
1290  Sasa Ciani                =  +0.46       92  |   +0.37 1257 |   +0.09 1564 |   -2.94 1885 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Linus Holmstrom           =  +0.46      184  |   +0.61  991 |   -0.15 1854 |   -1.90 1785 |  Youngstown St.
1292  Jean Lafleur              =  +0.46       91  |   -0.04 1723 |   +0.50 1023 |  -13.24 2734 |  ULM
1293  Sam Walters               =  +0.46      184  |   +0.47 1136 |   -0.01 1686 |   -2.79 1866 |  Troy
1294  Eric Acker                =  +0.46      274  |   +0.16 1478 |   +0.30 1276 |   -5.39 2115 |  Northern Ky.
1295  Jayden Williams           =  +0.46       65  |   -0.23 1960 |   +0.69  823 |  -10.46 2560 |  Jackson St.
1296  Darius Adams              =  +0.46      173  |   -0.04 1715 |   +0.50 1030 |  +12.39  570 |  NC State
1297  Isaiah Howard             =  +0.46      280  |   -0.21 1933 |   +0.67  837 |   -2.72 1861 |  Grambling
1298  Boden Kapke               =  +0.45      170  |   +0.80  834 |   -0.35 2098 |  +11.18  656 |  Nebraska
1299  Isaac Celiscar            =  +0.45      212  |   -0.14 1846 |   +0.60  910 |   +9.58  780 |  Baylor
1300  Brandon Garrison          =  +0.45      173  |   +1.32  443 |   -0.87 2647 |   +6.36 1008 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Mathieu Grujicic          =  +0.45      252  |   +0.24 1388 |   +0.21 1379 |   -1.94 1787 |  Radford
1302  Dallas Hobbs              =  +0.45      206  |   +0.18 1465 |   +0.27 1310 |   +0.56 1549 |  Rice
1303  Robert Vaihola            =  +0.45      216  |   +0.41 1199 |   +0.04 1629 |   +7.21  951 |  San Jose St.
1304  Christian Reeves          =  +0.45       87  |   +1.15  552 |   -0.70 2493 |  +13.54  495 |  Kansas
1305  Mouhamed Sylla            =  +0.44      159  |   +0.15 1490 |   +0.29 1286 |   +9.81  762 |  West Virginia
1306  Hudson Scroggins          =  +0.43       73  |   +0.71  901 |   -0.28 2009 |   +2.82 1323 |  Valparaiso
1307  Phat Phat Brooks          =  +0.43      252  |   +1.12  565 |   -0.69 2480 |   -4.50 2030 |  Central Mich.
1308  Luke Jack                 =  +0.43      125  |   -0.63 2388 |   +1.06  503 |   -5.73 2150 |  Lipscomb
1309  Akir Souare               =  +0.43      114  |   -0.09 1765 |   +0.51 1007 |  +13.44  502 |  Pittsburgh
1310  Isaiah Henry              =  +0.43      236  |   +0.93  737 |   -0.50 2276 |   -5.63 2143 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Christophe Pare           =  +0.43       92  |   -0.72 2489 |   +1.14  448 |   -6.93 2256 |  UIW
1312  Zoom Diallo               =  +0.42      229  |   +0.32 1313 |   +0.10 1546 |   +3.20 1281 |  Kentucky
1313  Milan Momcilovic          =  +0.42      296  |   +0.91  751 |   -0.49 2257 |   +1.87 1428 |  Kentucky
1314  James Graham              =  +0.42      207  |   -0.17 1878 |   +0.58  921 |   +2.50 1359 |  Alabama A&M
1315  Al Amadou                 =  +0.42       94  |   +1.13  558 |   -0.72 2507 |   -9.76 2506 |  Milwaukee
1316  Braden Frager             =  +0.41      260  |   +0.93  735 |   -0.52 2300 |  +11.78  621 |  Nebraska
1317  Augustus Gerhart          =  +0.41      171  |   -0.05 1731 |   +0.46 1075 |   +2.83 1322 |  Penn
1318  Kevon Vanderhorst         =  +0.40      324  |   -0.97 2721 |   +1.37  315 |   -0.60 1672 |  Iona
1319  Federico Grani            =  +0.40       89  |   -0.01 1681 |   +0.41 1142 |  +12.36  572 |  New Mexico
1320  Noah Feddersen            =  +0.40      218  |   -0.61 2369 |   +1.01  544 |   +3.31 1272 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  JRob Croy                 =  +0.40      150  |   +1.23  499 |   -0.83 2618 |  +14.21  443 |  Arizona St.
1322  Jonas Boulefaa            =  +0.40      124  |   +0.41 1206 |   -0.01 1687 |  +12.03  599 |  Murray St.
1323  Zach White                =  +0.40       66  |   -0.07 1754 |   +0.47 1066 |  +10.99  671 |  San Diego St.
1324  Marin Petkov              =  +0.40      101  |   -0.34 2096 |   +0.74  771 |   +3.57 1244 |  Ohio
1325  Brandon Jennings          =  +0.40      193  |   +1.57  323 |   -1.17 2892 |   +5.46 1085 |  VCU
1326  Jaden Johnson             =  +0.40      192  |   +1.92  189 |   -1.52 3071 |   -0.16 1626 |  La Salle
1327  Dennis Parker, Jr.        =  +0.39      123  |   +0.99  672 |   -0.60 2394 |   +7.89  901 |  Kansas
1328  Marcus Adams Jr.          =  +0.39       98  |   -0.85 2612 |   +1.24  376 |   +0.43 1564 |  Hawaii
1329  Bradley Floyd             =  +0.39      139  |   -1.05 2780 |   +1.44  285 |   -4.70 2050 |  Austin Peay
1330  Howie Keene               =  +0.39      174  |   +0.13 1507 |   +0.26 1325 |   +0.13 1590 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Roi Behar                 =  +0.39      238  |   -0.11 1804 |   +0.50 1028 |   -1.85 1780 |  Bryant
1332  HARRY.BEAUCHAMP           =  +0.39       74  |   -0.02 1691 |   +0.40 1151 |   -3.72 1960 |  Central Ark.
1333  Tom Stoiber               =  +0.39       65  |   -0.86 2620 |   +1.24  375 |  +10.19  731 |  Davidson
1334  Cal Liston                =  +0.38      101  |   +0.25 1371 |   +0.13 1510 |   +2.53 1355 |  VMI
1335  Tanner Davis              =  +0.38       65  |   +0.54 1070 |   -0.16 1860 |   +3.63 1237 |  Utah Valley
1336  Benny Gealer              =  +0.38      211  |   +0.26 1364 |   +0.12 1513 |   +5.07 1111 |  UIC
1337  Jaeden Roberts            =  +0.38      185  |   +0.30 1339 |   +0.08 1577 |   -2.91 1881 |  Western Caro.
1338  Victory Onuetu            =  +0.37       88  |   -1.07 2795 |   +1.45  283 |   +9.77  764 |  Wisconsin
1339  Jaylen Smith              =  +0.37      234  |   +0.51 1103 |   -0.14 1838 |   +1.49 1471 |  Kansas City
1340  Jason Clarke Jr.          =  +0.37      133  |   +0.40 1215 |   -0.03 1719 |   +1.36 1484 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Thomas Allard             =  +0.37      241  |   +0.87  783 |   -0.50 2272 |  +10.78  685 |  Penn St.
1342  JT Pettigrew              =  +0.37      229  |   +0.45 1150 |   -0.08 1780 |   +1.92 1419 |  Valparaiso
1343  Jordan Marsh              =  +0.37      127  |   +0.13 1501 |   +0.24 1352 |   +2.44 1367 |  Temple
1344  Josh Irving               =  +0.37      124  |   -0.21 1929 |   +0.58  923 |  +10.36  723 |  Texas A&M
1345  Adrian Shackleton         =  +0.37      160  |   +0.07 1585 |   +0.30 1277 |   +0.31 1579 |  Tarleton St.
1346  Tristan Vukotic           =  +0.37       87  |   +0.43 1186 |   -0.06 1760 |   +3.10 1299 |  Rice
1347  Joshua Skinner            =  +0.37      124  |   -1.07 2789 |   +1.43  292 |   -4.46 2026 |  LIU
1348  Preston Turner            =  +0.37      131  |   -1.45 3022 |   +1.81  151 |   +1.71 1445 |  UTSA
1349  Isaiah Malone             =  +0.37      160  |   +0.77  849 |   -0.41 2173 |   +3.10 1298 |  UCF
1350  Ethan Simmon              =  +0.36      146  |   -1.16 2857 |   +1.52  243 |   +6.31 1012 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Lazar Milosevic           =  +0.36      147  |   +0.90  760 |   -0.54 2327 |   +0.00 1608 |  Longwood
1352  Trap Johnson              =  +0.36      245  |   -0.14 1838 |   +0.50 1032 |   +1.43 1478 |  VMI
1353  Tamiel Green              =  +0.36      127  |   +0.47 1135 |   -0.11 1810 |   -6.07 2174 |  Northern Ariz.
1354  Rob Dockery               =  +0.36      162  |   -0.34 2087 |   +0.70  816 |   +3.95 1205 |  La Salle
1355  Alonzo Clawson-Smith      =  +0.36      171  |   +0.57 1039 |   -0.21 1926 |   -6.64 2227 |  Southeast Mo. St.
1356  Aidan McDowell            =  +0.36      221  |   +0.00 1670 |   +0.35 1209 |   -5.62 2142 |  Sam Houston
1357  B.J. Edwards              =  +0.35      221  |   +0.61  997 |   -0.25 1975 |   +5.39 1090 |  Oklahoma
1358  Eli Pippins               =  +0.35      174  |   +0.20 1436 |   +0.16 1471 |  -18.00 2965 |  Mississippi Val.
1359  Tyrin Jones               =  +0.35      323  |   +1.03  641 |   -0.67 2460 |   +0.16 1589 |  UNLV
1360  Vincent Delano            =  +0.35      176  |   +0.32 1320 |   +0.04 1628 |   -7.26 2286 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Nedas Raupelis            =  +0.35      165  |   +0.59 1012 |   -0.24 1960 |  +10.11  737 |  Rhode Island
1362  Jaiden Martin             =  +0.35      157  |   +0.84  807 |   -0.49 2255 |   +2.62 1343 |  Eastern Mich.
1363  Devon Pryor               =  +0.35      195  |   +0.18 1464 |   +0.17 1446 |   -1.22 1724 |  UTRGV
1364  TJ Nadeau                 =  +0.35      245  |   +0.31 1322 |   +0.04 1626 |   +0.51 1552 |  Tulane
1365  Maki Johnson              =  +0.35      141  |   +1.03  635 |   -0.68 2468 |   +2.55 1351 |  ETSU
1366  Erich Harding             =  +0.35      150  |   -1.09 2815 |   +1.44  284 |   +2.73 1335 |  Marshall
1367  Isaac Davis               =  +0.35      188  |   +0.70  906 |   -0.35 2103 |   +0.66 1542 |  Utah Valley
1368  Sheek Pearson             =  +0.35       92  |   +0.44 1167 |   -0.09 1791 |   +8.83  835 |  Saint Louis
1369  Jermaine Washington       =  +0.35      193  |   +0.29 1344 |   +0.05 1611 |   -2.94 1884 |  New Mexico St.
1370  Ognjen Stankovic          =  +0.34      262  |   -0.34 2092 |   +0.69  828 |   -4.43 2021 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Izzy Miles                =  +0.34       68  |   +0.33 1294 |   +0.01 1661 |   -2.25 1816 |  Northwestern St.
1372  DJ Sandi                  =  +0.34       83  |   -0.80 2564 |   +1.14  461 |   +1.39 1482 |  American
1373  Karl Poom                 =  +0.34      132  |   +1.01  660 |   -0.67 2458 |   -4.44 2023 |  North Dakota St.
1374  Camden Cerese             =  +0.34       73  |   -0.23 1962 |   +0.57  935 |   -0.56 1667 |  Southern Miss.
1375  Kavien Jones              =  +0.34       84  |   +0.33 1293 |   +0.00 1675 |   -7.67 2334 |  Tennessee St.
1376  Cam Scott                 =  +0.33      244  |   +1.83  212 |   -1.50 3058 |   -0.84 1696 |  Temple
1377  Bailey Nunn               =  +0.33      167  |   +0.33 1298 |   +0.00 1677 |   +3.76 1224 |  Cal St. Fullerton
1378  Avery Thomas II           =  +0.33      190  |   -0.25 1975 |   +0.58  932 |   +5.68 1066 |  Kennesaw St.
1379  Devin Vanterpool          =  +0.33       68  |   -0.60 2358 |   +0.93  601 |   +3.54 1248 |  Providence
1380  Jefferson McLamb          =  +0.33      186  |   -0.15 1859 |   +0.48 1048 |   -1.54 1750 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Aaron Ekwere              =  +0.33      248  |   -0.30 2041 |   +0.63  869 |   -2.69 1855 |  The Citadel
1382  Deke Thompson             =  +0.33      211  |   +0.09 1554 |   +0.23 1357 |   -5.46 2124 |  Omaha
1383  Dean Hogans               =  +0.33      103  |   +0.30 1332 |   +0.02 1646 |   +1.16 1500 |  American
1384  Jordan Clayton            =  +0.33      223  |   +0.18 1458 |   +0.14 1484 |   +2.88 1317 |  Massachusetts
1385  Isaiah Sutherland         =  +0.33      141  |   +0.37 1262 |   -0.04 1740 |   -4.66 2046 |  Green Bay
1386  Nyk Lewis                 =  +0.33      229  |   +0.73  881 |   -0.41 2168 |   +6.87  974 |  VCU
1387  Kany Musungay Tchanda     =  +0.32      125  |   +0.91  756 |   -0.58 2373 |   -3.06 1895 |  Longwood
1388  Amaree Abram              =  +0.32      214  |   -0.67 2432 |   +0.99  567 |   -1.11 1714 |  Drexel
1389  Turk Brown                =  +0.32      161  |   +1.33  440 |   -1.00 2769 |   -2.71 1859 |  FGCU
1390  Ace Buckner               =  +0.32      283  |   +1.38  408 |   -1.06 2820 |   +1.21 1495 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Elijah Duval              =  +0.32      168  |   +0.59 1013 |   -0.27 2001 |   +3.70 1230 |  UAB
1392  Zach Kinziger             =  +0.32       98  |   +0.43 1176 |   -0.11 1814 |   +9.09  816 |  Wisconsin
1393  Terron Garrett            =  +0.32      197  |   +0.75  866 |   -0.43 2199 |   +2.14 1400 |  Valparaiso
1394  Kyle Waltz                =  +0.32      145  |   +1.11  576 |   -0.80 2582 |   +6.68  989 |  Miami (OH)
1395  Kyrone Alexander          =  +0.31      284  |   -0.57 2321 |   +0.88  649 |   +1.29 1489 |  Boston U.
1396  Caden Pierce              =  +0.31      187  |   -0.11 1800 |   +0.42 1123 |   +5.31 1100 |  Purdue
1397  Tristan Hankins           =  +0.31      251  |   +0.53 1086 |   -0.22 1931 |   +0.97 1513 |  UT Arlington
1398  Tyler Mason               =  +0.31      142  |   -0.28 2018 |   +0.59  913 |   -6.50 2211 |  N.C. Central
1399  Anton Strelnikov          =  +0.31      135  |   +0.20 1432 |   +0.11 1535 |   +1.77 1439 |  Dartmouth
1400  Kelvin Odih               =  +0.31      148  |   -0.38 2132 |   +0.69  830 |   +4.05 1195 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Manie Joses               =  +0.31       94  |   -0.64 2406 |   +0.95  592 |   +1.69 1447 |  Hawaii
1402  Del Jones                 =  +0.31       97  |   -0.87 2630 |   +1.17  421 |   +9.03  824 |  Seton Hall
1403  Keoni Sacco               =  +0.30       69  |   +1.02  645 |   -0.72 2511 |   +7.67  918 |  Saint Joseph's
1404  Dominic Pangonis          =  +0.30      111  |   +0.57 1042 |   -0.26 1991 |  +11.53  640 |  Wright St.
1405  Madden Collins            =  +0.30      270  |   +1.41  400 |   -1.10 2851 |   +0.44 1562 |  American
1406  Dhani Miller              =  +0.30      189  |   -0.59 2348 |   +0.89  641 |   -1.23 1725 |  Kent St.
1407  Timoty van der Knaap      =  +0.30      153  |   -1.20 2891 |   +1.50  249 |   -2.47 1837 |  Bradley
1408  Tanner Hayhurst           =  +0.30      193  |   -0.76 2537 |   +1.06  504 |   +3.73 1227 |  Western Mich.
1409  Nehemiah Lawrence         =  +0.29      103  |   -0.75 2523 |   +1.04  516 |   -8.53 2403 |  Hampton
1410  Boden Williams            =  +0.29      213  |   +0.45 1154 |   -0.16 1863 |   -3.24 1919 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Issac Williamson          =  +0.29      188  |   -1.16 2859 |   +1.45  279 |   -0.21 1630 |  UNLV
1412  Tiefing Diawara           =  +0.29       91  |   +1.13  561 |   -0.85 2628 |  +10.10  738 |  South Fla.
1413  Malik Shackleford         =  +0.28       83  |   +0.76  859 |   -0.47 2242 |  -12.89 2717 |  Coppin St.
1414  Gage Lattimore            =  +0.28      108  |   -0.55 2309 |   +0.84  688 |   +1.85 1431 |  James Madison
1415  Ousseynou Sambe           =  +0.28      102  |   -0.32 2065 |   +0.61  891 |   +2.13 1403 |  UT Martin
1416  Petar Majstorovic         =  +0.28      202  |   +0.72  897 |   -0.44 2208 |   +0.88 1521 |  Pepperdine
1417  Max Majerle               =  +0.28      143  |   +1.51  355 |   -1.24 2932 |   -9.83 2514 |  Northern Ariz.
1418  Armon Almuttar            =  +0.27       84  |   -0.13 1833 |   +0.40 1152 |   -4.74 2054 |  Northwestern St.
1419  Evan Sterck               =  +0.27      145  |   +0.23 1390 |   +0.03 1631 |  -10.56 2569 |  Jacksonville
1420  Aliou Maiga               =  +0.27       87  |   +0.73  887 |   -0.46 2224 |   +7.25  946 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Dellquan Warren           =  +0.27      108  |   +0.80  832 |   -0.54 2322 |   -1.30 1731 |  McNeese
1422  Ben Shtolzberg            =  +0.27      122  |   +0.51 1106 |   -0.24 1966 |  +12.94  528 |  Murray St.
1423  Jabez Jenkins             =  +0.27      179  |   -0.32 2061 |   +0.59  916 |   +1.35 1485 |  Belmont
1424  Yaroslav Nikonov          =  +0.26      277  |   +0.54 1078 |   -0.27 2003 |   -3.07 1897 |  Portland St.
1425  Jackson Holcombe          =  +0.26      217  |   -0.76 2538 |   +1.02  534 |   +2.39 1378 |  Utah
1426  Trey Miller               =  +0.26      102  |   -0.14 1839 |   +0.40 1156 |   -6.57 2217 |  Alabama St.
1427  Nate Guerengomba          =  +0.26       94  |   +0.22 1411 |   +0.04 1620 |   -5.45 2122 |  Quinnipiac
1428  Arturo Dean               =  +0.26      233  |   +0.60 1002 |   -0.34 2086 |   +2.93 1311 |  UCF
1429  Tom House                 =  +0.26      241  |   +0.79  845 |   -0.53 2306 |   +5.51 1082 |  Furman
1430  Cooper Noard              =  +0.26      263  |   +1.31  450 |   -1.06 2817 |   -1.12 1716 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Sammie Yeanay             =  +0.25      166  |   -0.30 2029 |   +0.55  972 |   +7.68  917 |  California
1432  Sebastian Mack            =  +0.25      279  |   +0.37 1252 |   -0.12 1821 |   +0.73 1538 |  UNLV
1433  Tajuan Simpkins           =  +0.25      180  |   +1.16  544 |   -0.91 2684 |   +5.69 1065 |  Mississippi St.
1434  Luka Toews                =  +0.25      198  |   -0.31 2050 |   +0.57  944 |   +5.40 1088 |  Furman
1435  Matija Samar              =  +0.25      131  |   +0.78  847 |   -0.53 2302 |   +3.08 1301 |  Kansas City
1436  Carl Thompson III         =  +0.25      120  |   +0.45 1153 |   -0.20 1916 |   +1.52 1462 |  Purdue Fort Wayne
1437  Karter Knox               =  +0.25      227  |   +0.45 1159 |   -0.20 1909 |   +4.35 1169 |  Louisville
1438  Jamie Kaiser, Jr.         =  +0.25      278  |   +0.68  921 |   -0.43 2197 |   +3.57 1242 |  Richmond
1439  Vernon Collins Jr.        =  +0.25       92  |   -0.35 2098 |   +0.60  907 |   -2.63 1851 |  UNC Greensboro
1440  Alexander Leeth           =  +0.25      122  |   -0.44 2199 |   +0.69  822 |   -0.25 1634 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Jase Butler               =  +0.25      284  |   +0.97  692 |   -0.72 2508 |   +1.44 1477 |  Colorado St.
1442  Carl Daughtery Jr.        =  +0.25      174  |   +0.26 1362 |   -0.02 1698 |   +1.65 1449 |  Kansas City
1443  Quentin Duncan            =  +0.25      121  |   -0.12 1809 |   +0.37 1194 |   -5.32 2106 |  NJIT
1444  Chris Mubiru              =  +0.25      159  |   +0.60 1001 |   -0.35 2104 |   +7.47  934 |  Houston Christian
1445  Omer Mayer                =  +0.25      126  |   -0.83 2591 |   +1.07  488 |   +4.81 1127 |  Purdue
1446  Johnny Kinziger           =  +0.25      282  |   +0.61  993 |   -0.37 2125 |   -0.27 1636 |  Illinois St.
1447  Devyn Martin              =  +0.25       92  |   -0.17 1881 |   +0.42 1132 |   -1.38 1739 |  Lipscomb
1448  Chase Walker              =  +0.25      148  |   +1.79  235 |   -1.54 3077 |   +0.81 1531 |  Illinois St.
1449  Noah Mendy                =  +0.25      177  |   +0.34 1290 |   -0.09 1790 |   +3.04 1304 |  FIU
1450  Elijah Flowers            =  +0.25       80  |   -0.19 1898 |   +0.44 1111 |   -5.57 2135 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Deke Cooper Jr            =  +0.24      146  |   +0.28 1354 |   -0.04 1736 |   +2.49 1361 |  Army West Point
1452  Max Alexander             =  +0.24      181  |   +0.64  960 |   -0.40 2161 |   +6.61  993 |  Houston Christian
1453  Kareem Stagg              =  +0.24      178  |   +1.33  437 |   -1.09 2836 |   +5.89 1047 |  Georgia
1454  Angelo Ciaravino          =  +0.24      276  |   +0.26 1365 |   -0.02 1700 |   -0.16 1625 |  Northwestern
1455  Alliou Fall               =  +0.24      133  |   -0.85 2614 |   +1.09  476 |   +1.53 1461 |  Iona
1456  Will James, Jr.           =  +0.24      196  |   -0.55 2303 |   +0.79  739 |   -1.84 1778 |  Toledo
1457  Cameron Lomax             =  +0.24       94  |   +1.05  622 |   -0.81 2596 |   +8.74  843 |  SMU
1458  Chaze Harris              =  +0.24      167  |   +0.84  809 |   -0.60 2391 |   +3.51 1250 |  Charlotte
1459  Kendrick De Luna          =  +0.24      118  |   +0.35 1281 |   -0.11 1813 |   +2.45 1365 |  Cal St. Fullerton
1460  Oskar Giltay              =  +0.24      123  |   -0.42 2175 |   +0.66  847 |   +6.50  999 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Markus Maxwell-Grimes     =  +0.24       96  |   +0.58 1022 |   -0.34 2088 |   -6.33 2198 |  Mercyhurst
1462  Trevian Carson            =  +0.24       86  |   -0.81 2578 |   +1.04  513 |  +10.91  678 |  Cincinnati
1463  Kristian Gonzalez         =  +0.23      165  |   +0.06 1603 |   +0.18 1442 |   -3.34 1926 |  Idaho
1464  Xavier Brown              =  +0.23       67  |   -0.09 1766 |   +0.32 1246 |   +7.22  949 |  UNCW
1465  Ryan Mela                 =  +0.23      182  |   -0.23 1954 |   +0.46 1073 |   -0.03 1613 |  Providence
1466  Luke Gray                 =  +0.23      170  |   +0.18 1461 |   +0.05 1613 |   -2.95 1886 |  Oral Roberts
1467  Donovan Williams Jr.      =  +0.23       92  |   +1.00  667 |   -0.77 2555 |   +9.15  811 |  Georgia
1468  Noah Meeusen              =  +0.23      206  |   +0.45 1146 |   -0.22 1944 |   +8.10  884 |  DePaul
1469  Alex Atkinson             =  +0.23      129  |   -1.31 2955 |   +1.54  235 |   +5.07 1112 |  Towson
1470  Papa Amadou Kante         =  +0.23      136  |   +0.07 1586 |   +0.16 1466 |   -3.36 1928 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Jerry Easter II           =  +0.23       72  |   +0.24 1380 |   -0.01 1693 |   -0.44 1657 |  Oregon
1472  Chad Cook                 =  +0.23      105  |   -1.25 2914 |   +1.48  265 |   +2.28 1388 |  Richmond
1473  Kajus Kublickas           =  +0.23      229  |   -0.41 2168 |   +0.64  861 |   -2.07 1801 |  South Dakota
1474  Tony Williams             =  +0.23      202  |   -0.16 1869 |   +0.39 1169 |   +4.74 1132 |  Fairfield
1475  Ethan Kizer               =  +0.22       99  |   +0.19 1450 |   +0.04 1630 |   +1.52 1463 |  South Dakota
1476  Cauã Pacheco              =  +0.22      210  |   -0.27 1999 |   +0.49 1041 |   -2.78 1865 |  Troy
1477  Andrew Osasuyi            =  +0.22       91  |   -0.33 2081 |   +0.55  969 |   +6.18 1029 |  Georgia
1478  Makhi Leach               =  +0.21      261  |   +1.17  536 |   -0.95 2723 |   +3.24 1278 |  Bowling Green
1479  Dwayne Pierce             =  +0.21      258  |   +0.12 1510 |   +0.09 1573 |   -4.64 2045 |  Grambling
1480  Gioacchino Panzini        =  +0.21       92  |   -0.45 2210 |   +0.67  838 |   +3.48 1253 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Ponce James               =  +0.21      178  |   -1.11 2824 |   +1.32  340 |   +2.93 1312 |  N.C. A&T
1482  Oliver Junker             =  +0.21       76  |   -0.21 1917 |   +0.41 1138 |   -3.08 1898 |  North Dakota St.
1483  Carlos Medlock Jr.        =  +0.21      109  |   +0.67  935 |   -0.46 2227 |   +9.58  777 |  Michigan St.
1484  Tyler King                =  +0.20      101  |   -0.68 2442 |   +0.88  651 |   +0.86 1525 |  SIUE
1485  Michael Madueme           =  +0.20      160  |   -1.12 2831 |   +1.32  341 |   +6.28 1018 |  Columbia
1486  Kaseem Watson             =  +0.20      290  |   -0.29 2019 |   +0.49 1038 |   +3.16 1291 |  East Carolina
1487  Charlie Dimmock           =  +0.20       92  |   +0.11 1533 |   +0.09 1562 |   -4.72 2052 |  Denver
1488  Tyler Nelson              =  +0.20      235  |   +1.71  261 |   -1.51 3068 |   +5.85 1051 |  UNCW
1489  Xander Pintelon           =  +0.20      136  |   -0.57 2322 |   +0.77  751 |   +3.55 1247 |  Wake Forest
1490  Reese Miller              =  +0.20      245  |   -0.58 2332 |   +0.78  746 |   +5.55 1074 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Jaden Steppe              =  +0.20      149  |   +0.50 1112 |   -0.30 2030 |   -0.17 1628 |  Montana St.
1492  Kai Simpson               =  +0.20      220  |   -0.12 1814 |   +0.32 1244 |   -6.59 2219 |  Northwestern St.
1493  Kai Shinholster           =  +0.20       86  |   -0.46 2213 |   +0.65  853 |   +6.53  997 |  Minnesota
1494  Austin Williford          =  +0.19      191  |   -0.63 2394 |   +0.83  699 |   +5.65 1068 |  Saint Joseph's
1495  Tijan Saine Jr.           =  +0.19      233  |   +0.51 1110 |   -0.31 2048 |   +2.01 1414 |  FIU
1496  Chidi Chiakwelu           =  +0.19      159  |   +0.07 1587 |   +0.12 1518 |   -6.90 2255 |  Presbyterian
1497  Cole Cloer                =  +0.19      201  |   -0.12 1810 |   +0.31 1266 |   +3.09 1300 |  Alabama
1498  Parker Friedrichsen       =  +0.19      122  |   -0.04 1721 |   +0.23 1355 |   +3.19 1287 |  Washington
1499  Brady MacAdams            =  +0.18       93  |   -0.38 2133 |   +0.56  951 |   -0.03 1612 |  Marist
1500  Billy White III           =  +0.18      184  |   +1.28  475 |   -1.10 2849 |   +6.74  983 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Damarion Bonds            =  +0.18      123  |   +0.35 1279 |   -0.17 1880 |   -8.50 2398 |  Alabama St.
1502  Krisnan-Cole Ioane        =  +0.18      106  |   -0.35 2101 |   +0.53  984 |   -8.30 2375 |  UIW
1503  Jaheem Webber             =  +0.18      170  |   -0.16 1868 |   +0.34 1217 |   +3.18 1288 |  Southern Ill.
1504  Cian Medley               =  +0.18      313  |   -0.33 2075 |   +0.51 1015 |   +2.81 1327 |  East Carolina
1505  Kevin Overton             =  +0.18      163  |   -0.92 2677 |   +1.10  475 |   +5.66 1067 |  Auburn
1506  B.B. Knight               =  +0.18       83  |   -0.30 2030 |   +0.47 1055 |   -1.51 1747 |  UTRGV
1507  Jabri Fitzpatrick         =  +0.18      219  |   +0.65  953 |   -0.47 2235 |   +1.46 1474 |  Eastern Mich.
1508  Katrelle Harmon           =  +0.17      204  |   +0.19 1441 |   -0.02 1703 |   +4.02 1198 |  Creighton
1509  KC Ugwuakazi              =  +0.17      155  |   -0.24 1966 |   +0.41 1143 |   -9.04 2448 |  Robert Morris
1510  Malchiah Marable          =  +0.17      101  |   -0.73 2496 |   +0.90  637 |   -6.37 2200 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Didier Maleng             =  +0.17       78  |   -0.22 1940 |   +0.39 1168 |   -5.14 2086 |  Southern Ind.
1512  Ryan Lafferty             =  +0.17      110  |   +0.30 1337 |   -0.13 1831 |   -3.68 1956 |  Idaho
1513  Tre Powell                =  +0.17       86  |   +0.85  802 |   -0.68 2469 |   -8.60 2413 |  Alabama St.
1514  Malick Diallo             =  +0.17      114  |   -0.62 2379 |   +0.79  743 |   +0.80 1532 |  Loyola Chicago
1515  Ty Pence                  =  +0.17      184  |   -0.47 2228 |   +0.63  870 |   +6.30 1014 |  Akron
1516  Josh Smith                =  +0.16      174  |   +0.79  842 |   -0.62 2415 |   -6.27 2190 |  Southern Ind.
1517  Hudson Franz              =  +0.16      280  |   -0.13 1830 |   +0.29 1284 |   -3.14 1906 |  Maine
1518  KiJan Robinson            =  +0.16      105  |   -0.32 2056 |   +0.48 1051 |   +1.50 1467 |  Binghamton
1519  Tolu Samuels              =  +0.16       70  |   +0.08 1571 |   +0.08 1576 |   +6.88  972 |  NIU
1520  TJ Burch                  =  +0.16      166  |   -0.28 2010 |   +0.44 1106 |   +1.46 1473 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  John Bol                  =  +0.16      188  |   -0.28 2011 |   +0.44 1102 |   +4.39 1164 |  UCF
1522  KJ Martin Jr.             =  +0.16      161  |   +1.05  618 |   -0.89 2670 |   +4.88 1124 |  San Jose St.
1523  Mitchell Taylor           =  +0.16      129  |   -0.31 2045 |   +0.47 1064 |   -1.86 1782 |  South Carolina St.
1524  Jayden Fort               =  +0.16       73  |   +1.54  338 |   -1.38 3010 |   +1.94 1417 |  Charlotte
1525  Vasileious Pourlidas      =  +0.16      100  |   +0.36 1269 |   -0.20 1918 |   +4.47 1158 |  N.C. A&T
1526  Maximo Adams              =  +0.16      198  |   -0.12 1811 |   +0.27 1308 |   +5.51 1083 |  North Carolina
1527  Blake Nettles             =  +0.16      106  |   +0.29 1342 |   -0.14 1840 |  -10.57 2570 |  Jackson St.
1528  Deuce Jones               =  +0.15      241  |   +0.58 1021 |   -0.43 2190 |   +3.20 1283 |  UAB
1529  Jack Payne                =  +0.15      272  |   +0.05 1617 |   +0.11 1537 |   -4.47 2028 |  Long Beach St.
1530  Orlando Lovejoy           =  +0.15      231  |   +0.05 1616 |   +0.10 1541 |   -4.72 2053 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Qadir Martin              =  +0.15      121  |   +0.37 1258 |   -0.22 1936 |   +3.67 1233 |  Fairfield
1532  Jackson Kiss              =  +0.15      175  |   -0.42 2180 |   +0.57  934 |   +0.49 1555 |  UNLV
1533  Malachi Palmer            =  +0.15       67  |   -0.25 1982 |   +0.40 1159 |  +11.41  644 |  Minnesota
1534  JaVaughn Hannah           =  +0.14      248  |   +0.86  792 |   -0.72 2509 |   +5.11 1110 |  San Jose St.
1535  Jaxson Ford               =  +0.14      110  |   -0.90 2655 |   +1.04  518 |   -5.91 2165 |  East Texas A&M
1536  Marvin McGhee IV          =  +0.14      120  |   +1.09  591 |   -0.95 2719 |   +7.63  920 |  UC Santa Barbara
1537  Brendan Coyle             =  +0.14      290  |   +0.47 1138 |   -0.32 2062 |   +0.98 1512 |  Siena
1538  Andre Mills               =  +0.14      190  |   +0.50 1113 |   -0.36 2120 |   +5.65 1069 |  Maryland
1539  Simeon Wilcher            =  +0.14      176  |   -0.25 1981 |   +0.38 1171 |   +6.38 1005 |  Seton Hall
1540  Paul Jones III            =  +0.13      178  |   -0.16 1864 |   +0.29 1287 |   +3.40 1261 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Nic Codie                 =  +0.13      111  |   -1.30 2950 |   +1.44  291 |   +5.39 1089 |  SMU
1542  Billy Smith               =  +0.13      239  |   +1.11  577 |   -0.98 2746 |   +1.50 1466 |  IU Indy
1543  Alex Zakheim              =  +0.13      111  |   +0.66  948 |   -0.53 2310 |   +1.54 1459 |  Boston U.
1544  EJ Vernon                 =  +0.13      117  |   -0.77 2542 |   +0.90  631 |   +1.71 1446 |  Boston U.
1545  Braylon Wenger            =  +0.13      250  |   -0.51 2270 |   +0.64  863 |   +0.47 1557 |  Louisiana Tech
1546  Mike Williams III         =  +0.13       81  |   -0.75 2518 |   +0.87  656 |   +1.51 1464 |  Tulsa
1547  Cade Bennett              =  +0.13      131  |   +0.97  690 |   -0.84 2623 |   -7.78 2341 |  Northern Ariz.
1548  Josh Pascarelli           =  +0.12      267  |   +0.47 1139 |   -0.34 2087 |   +1.25 1491 |  Colorado St.
1549  Ivan Juric                =  +0.12      250  |   +0.12 1511 |   -0.00 1678 |   +8.92  832 |  Penn St.
1550  Mantas Kocanas            =  +0.12      102  |   +0.32 1309 |   -0.20 1920 |   +5.05 1113 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  George Natsvlishvili      =  +0.12      124  |   +0.05 1609 |   +0.07 1594 |   -0.68 1678 |  Winthrop
1552  Kanye Clary               =  +0.12       89  |   +0.09 1558 |   +0.03 1638 |   +3.49 1251 |  Oklahoma St.
1553  Rykan Woo                 =  +0.12       75  |   -0.02 1690 |   +0.14 1489 |   +1.57 1452 |  Brown
1554  Marcus Eaves              =  +0.11      127  |   +1.04  625 |   -0.93 2702 |   -7.35 2297 |  Southeast Mo. St.
1555  Josh Pickett              =  +0.11      198  |   -0.91 2668 |   +1.03  531 |   -5.85 2158 |  LIU
1556  Chance Trujillo           =  +0.11      255  |   -0.76 2534 |   +0.87  658 |   +0.79 1533 |  Hawaii
1557  Landon Clark              =  +0.11      225  |   +0.48 1128 |   -0.37 2130 |   +0.34 1577 |  Princeton
1558  Antoine Lorick III        =  +0.11      193  |   -0.21 1922 |   +0.32 1238 |   -5.03 2079 |  Buffalo
1559  Tylon Chatman             =  +0.11      205  |   -0.62 2380 |   +0.73  781 |   -3.68 1957 |  UNC Asheville
1560  Samuel Dada               =  +0.11      131  |   +0.91  754 |   -0.80 2586 |   -2.52 1842 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Cameron Holmes            =  +0.11      157  |   +0.38 1241 |   -0.27 2004 |   +9.49  788 |  Arizona
1562  Arrinten Page             =  +0.10      169  |   -0.48 2240 |   +0.58  922 |   +1.92 1420 |  Providence
1563  Courtland Muldrew         =  +0.10      103  |   -0.34 2095 |   +0.45 1091 |  +11.93  608 |  Georgia Tech
1564  Jeremiah Jenkins          =  +0.10      307  |   -0.06 1736 |   +0.16 1465 |   -1.35 1735 |  Brown
1565  Peter Da Cruz             =  +0.10       94  |   -0.11 1788 |   +0.21 1387 |   -8.51 2399 |  Hampton
1566  Elhadji Diallo            =  +0.10      122  |   -1.30 2943 |   +1.40  304 |   +1.15 1501 |  UMass Lowell
1567  Melakih Cunningham        =  +0.10      143  |   +0.67  934 |   -0.57 2352 |   -1.52 1748 |  Missouri St.
1568  Ja'Corey Lipkins          =  +0.10      199  |   +0.06 1596 |   +0.04 1621 |   -4.30 2010 |  UNC Asheville
1569  Kuol Atak                 =  +0.10       65  |   +1.04  630 |   -0.94 2708 |   +5.81 1054 |  Virginia Tech
1570  Gavin Headings            =  +0.10      112  |   +0.53 1090 |   -0.43 2193 |   -5.37 2113 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Eric Parnell              =  +0.10      122  |   +0.62  987 |   -0.52 2294 |   +3.39 1264 |  Georgia St.
1572  Anthony Robinson          =  +0.10      160  |   +1.16  542 |   -1.06 2819 |   +1.12 1503 |  Pepperdine
1573  Marcus McDonald           =  +0.10      138  |   -0.13 1824 |   +0.22 1369 |   -9.91 2519 |  LSU New Orleans
1574  Isak Homelius             =  +0.09      151  |   +1.02  653 |   -0.92 2699 |  -11.24 2620 |  Eastern Wash.
1575  Josh Harris               =  +0.09      240  |   +0.70  907 |   -0.61 2397 |   +3.29 1274 |  Fla. Atlantic
1576  Keshawn Fisher            =  +0.09      270  |   +1.37  416 |   -1.28 2963 |   -5.46 2123 |  Winthrop
1577  David Torresani           =  +0.09       97  |   -1.63 3098 |   +1.71  181 |   +9.08  817 |  San Diego St.
1578  Dylan Benner              =  +0.09      154  |   -0.35 2105 |   +0.44 1105 |   -2.28 1818 |  Army West Point
1579  Chase Konieczny           =  +0.09      224  |   +1.40  404 |   -1.31 2974 |   -3.02 1891 |  FGCU
1580  Ne'quan Brown             =  +0.09      171  |   +0.61  996 |   -0.52 2299 |   -3.87 1971 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Chris Morgan              =  +0.08      124  |   -0.06 1738 |   +0.14 1485 |   +1.56 1455 |  Purdue Fort Wayne
1582  Jaion Pitt                =  +0.08      239  |   +0.02 1639 |   +0.06 1600 |   +2.91 1313 |  Pacific
1583  Miles Mitchell            =  +0.08       74  |   -1.11 2827 |   +1.19  410 |   -9.72 2502 |  Norfolk St.
1584  Jaxson Terry              =  +0.08       67  |   +0.12 1525 |   -0.04 1729 |   -0.09 1620 |  Boston U.
1585  David Fuchs               =  +0.08      148  |   +0.01 1654 |   +0.07 1595 |   +1.32 1487 |  Clemson
1586  Daemon Ely                =  +0.08       91  |   -0.15 1853 |   +0.23 1364 |   -0.28 1637 |  North Dakota
1587  Ante Beljan               =  +0.08      101  |   +0.55 1059 |   -0.47 2241 |   -1.88 1783 |  UNC Greensboro
1588  Ethan Elliott             =  +0.08       83  |   -0.19 1899 |   +0.27 1318 |   +1.47 1472 |  Northern Ky.
1589  Isaiah Miranda            =  +0.08       83  |   -0.21 1928 |   +0.29 1296 |  -10.97 2595 |  Grambling
1590  Khalil London             =  +0.07      208  |   +0.58 1023 |   -0.50 2275 |  -15.69 2863 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Levi Ball                 =  +0.07      187  |   -0.23 1953 |   +0.30 1272 |   +5.38 1093 |  Kennesaw St.
1592  Jaiden Glover-Toscano     =  +0.07      213  |   -0.45 2202 |   +0.52 1000 |   +6.21 1024 |  Saint Joseph's
1593  Musa Sagnia               =  +0.07      100  |   -0.27 1997 |   +0.34 1219 |   +6.04 1040 |  Virginia Tech
1594  Jonathan Griman           =  +0.07       68  |   -0.10 1784 |   +0.17 1449 |   +1.18 1499 |  Arizona St.
1595  Matai Baptiste            =  +0.07      146  |   +0.29 1347 |   -0.22 1938 |   +1.32 1488 |  Boston U.
1596  Alex Egbuonu              =  +0.07       88  |   +0.19 1447 |   -0.12 1823 |  +10.81  682 |  Marquette
1597  Aeneas Alexander          =  +0.07      169  |   -0.24 1971 |   +0.31 1261 |   +3.20 1282 |  North Texas
1598  Andrew Ball               =  +0.07      141  |   +0.41 1202 |   -0.35 2095 |   +2.05 1410 |  Richmond
1599  Jerimiyah Smith           =  +0.06       92  |   +0.03 1636 |   +0.03 1632 |   +0.96 1515 |  UT Arlington
1600  Quintero Barnett          =  +0.06      283  |   -0.44 2196 |   +0.51 1022 |   -1.48 1745 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Julius Price              =  +0.06      324  |   +0.41 1211 |   -0.34 2092 |   +4.65 1139 |  Stanford
1602  Hayden Johns              =  +0.06      149  |   -0.10 1782 |   +0.16 1462 |   -2.42 1830 |  Vermont
1603  Eian Elmer                =  +0.06      174  |   -0.65 2420 |   +0.71  797 |   +8.30  870 |  Wisconsin
1604  Liam McChesney            =  +0.06      184  |   +0.39 1227 |   -0.33 2077 |   -4.99 2073 |  Manhattan
1605  Guillaume Grotzinger      =  +0.06      203  |   -0.24 1974 |   +0.30 1270 |   +1.56 1454 |  Loyola Chicago
1606  Semetri (TT) Carr         =  +0.06      158  |   +0.12 1513 |   -0.07 1771 |   +5.75 1059 |  California
1607  Jamari Phillips           =  +0.05      176  |   -0.13 1825 |   +0.18 1436 |   -1.66 1762 |  Washington St.
1608  Kalen Garry               =  +0.05       73  |   -0.69 2460 |   +0.75  765 |   +1.10 1505 |  South Dakota St.
1609  Mikhail Dulkay            =  +0.05      115  |   -0.80 2571 |   +0.86  669 |   -8.07 2361 |  Louisiana
1610  Braelon Green             =  +0.05      222  |   -0.60 2350 |   +0.65  854 |   +1.44 1476 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Trey Williams Jr          =  +0.05      131  |   -0.18 1890 |   +0.23 1356 |   +0.93 1519 |  Missouri St.
1612  Bryce Ford                =  +0.05      110  |   +0.95  713 |   -0.90 2677 |   +9.74  767 |  Arizona St.
1613  Filip Malesevic           =  +0.05       78  |   +0.52 1092 |   -0.47 2239 |  +12.88  532 |  Arizona St.
1614  Kent Jackson              =  +0.05      265  |   -0.51 2271 |   +0.56  956 |   -6.49 2208 |  North Florida
1615  EESHER.SINGH.SARAI        =  +0.05      117  |   +0.72  893 |   -0.68 2466 |   -8.26 2372 |  Winthrop
1616  Louis Hutchinson          =  +0.05      125  |   -0.24 1969 |   +0.29 1294 |   -9.29 2468 |  West Ga.
1617  Saxton Simley             =  +0.05       95  |   +0.04 1621 |   +0.00 1673 |   +2.14 1399 |  N.C. A&T
1618  Sayon Keita               =  +0.04      163  |   +0.94  731 |   -0.89 2671 |   +3.28 1276 |  North Carolina
1619  Jasiah Cannady            =  +0.04      223  |   -0.65 2416 |   +0.69  825 |   +0.36 1575 |  UMass Lowell
1620  Jibbe Sicking             =  +0.04      166  |   -0.57 2323 |   +0.61  890 |   +0.76 1535 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Junjie Wang               =  +0.04      197  |   -0.75 2522 |   +0.79  735 |   +2.30 1386 |  Massachusetts
1622  Denis Badalau             =  +0.04       85  |   -0.41 2169 |   +0.45 1081 |   +3.31 1271 |  Towson
1623  Mert Kocagozoglu          =  +0.04      104  |   +0.75  863 |   -0.71 2501 |   -9.02 2446 |  Bucknell
1624  Caden Symons              =  +0.04      194  |   +0.19 1455 |   -0.15 1850 |   -1.61 1759 |  Evansville
1625  Bryce Quinet              =  +0.04      255  |   +0.55 1056 |   -0.51 2288 |   -1.67 1763 |  Evansville
1626  Samuel Nosakhare          =  +0.04      164  |   +0.05 1618 |   -0.01 1684 |  -11.15 2612 |  Gardner-Webb
1627  Terrance Ford Jr.         =  +0.04       65  |   -1.14 2843 |   +1.17  422 |   +1.08 1506 |  UNLV
1628  Jayson Peterson           =  +0.03      134  |   -0.40 2150 |   +0.43 1120 |   +0.29 1580 |  UTSA
1629  Mike Evbagharu            =  +0.03      142  |   +1.05  617 |   -1.02 2778 |  -10.13 2532 |  North Ala.
1630  Eli Sancomb               =  +0.03      258  |   +0.73  883 |   -0.70 2491 |   +0.38 1571 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Mikhail Pocknett          =  +0.03      150  |   -0.17 1883 |   +0.20 1393 |  -13.11 2728 |  Gardner-Webb
1632  Edwin Daniel              =  +0.03       76  |   -0.79 2559 |   +0.82  704 |   +1.53 1460 |  SFA
1633  Douglas Langford          =  +0.03      165  |   +0.05 1612 |   -0.02 1711 |   +4.57 1147 |  Columbia
1634  Mier Panoam               =  +0.02      254  |   +0.57 1030 |   -0.55 2335 |   +0.05 1599 |  UT Arlington
1635  Mister Dean               =  +0.02       78  |   -0.16 1872 |   +0.19 1422 |   -1.58 1754 |  UCF
1636  Ramel Bethea              =  +0.02       81  |   -0.55 2297 |   +0.57  939 |   -4.01 1982 |  The Citadel
1637  Kendyl Sanders            =  +0.02       77  |   +0.56 1048 |   -0.53 2319 |   +6.01 1041 |  Mississippi St.
1638  Chace Holley              =  +0.02      139  |   -0.34 2088 |   +0.36 1202 |   +5.54 1075 |  San Diego
1639  Derrick Green             =  +0.02      135  |   -1.04 2773 |   +1.06  505 |   -7.14 2273 |  Coastal Carolina
1640  Bowyn Beatty              =  +0.02       90  |   +0.49 1117 |   -0.48 2245 |   -3.16 1911 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Brock Felder              =  +0.01       87  |   +1.28  478 |   -1.27 2955 |   -9.02 2447 |  Weber St.
1642  Assane Diop               =  +0.01      214  |   +0.71  900 |   -0.70 2489 |   +1.68 1448 |  Kansas City
1643  Jalen Langsy              =  +0.01      267  |   +0.54 1068 |   -0.53 2314 |   +0.04 1601 |  South Alabama
1644  Diego Trejo-Delgado       =  +0.01       88  |   -0.01 1680 |   +0.02 1651 |   -6.02 2170 |  Idaho
1645  Josh Lowe                 =  +0.01      169  |   +0.02 1642 |   -0.01 1688 |   -5.02 2077 |  Eastern Ky.
1646  Danny Delgardo III        =  +0.01      169  |   -0.89 2648 |   +0.90  628 |   +2.36 1380 |  N.C. A&T
1647  Jaziah Harper             =  +0.01      106  |   +0.89  766 |   -0.88 2652 |   -4.66 2047 |  North Dakota St.
1648  Kennedy Okpara            =  +0.01       70  |   +0.36 1266 |   -0.35 2106 |   -2.20 1808 |  Lipscomb
1649  Jackson Cooper            =  +0.01      201  |   -0.19 1897 |   +0.20 1409 |   -0.59 1670 |  Indiana St.
1650  Logan Woods               =  +0.01      304  |   +0.85  799 |   -0.85 2627 |   -4.59 2037 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Dwayne Wimbley, Jr.       =  +0.01      217  |   -0.93 2690 |   +0.93  604 |   +2.88 1318 |  Massachusetts
1652  Louis OKeefe              =  +0.00       99  |   -1.08 2798 |   +1.08  485 |   +0.12 1593 |  Princeton
1653  Larry Johnson             =  +0.00      119  |   +0.10 1548 |   -0.10 1794 |   -3.32 1925 |  McNeese
1654  David Wilson              =  +0.00      149  |   +0.11 1536 |   -0.11 1804 |   -7.14 2274 |  SIUE
1655  Mateen Rafiq              =  +0.00      179  |   -0.12 1813 |   +0.12 1521 |   +1.76 1440 |  Cornell
1656  Cameron Jackson           =  +0.00      157  |   +1.21  504 |   -1.21 2916 |   -1.79 1773 |  Radford
1657  TJ Robinson               =  +0.00      171  |   -0.44 2193 |   +0.44 1107 |   -0.93 1700 |  Longwood
1658  Isaiah Manning            =  -0.00      158  |   -0.45 2206 |   +0.45 1089 |   -3.01 1890 |  Western Caro.
1659  Christopher Parker        =  -0.00      108  |   -1.27 2927 |   +1.27  357 |   -6.23 2186 |  South Carolina St.
1660  Isaiah Walter             =  -0.00      227  |   +0.25 1376 |   -0.25 1972 |   -0.40 1650 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Trashaun Combs-Pierce     =  -0.00       79  |   -0.14 1845 |   +0.14 1490 |   -6.64 2228 |  Louisiana Tech
1662  Romari Robinson           =  -0.01       75  |   +0.88  775 |   -0.89 2664 |   -5.85 2159 |  Sacramento St.
1663  Dylan Bordon              =  -0.01      303  |   -0.36 2109 |   +0.35 1211 |   +3.02 1307 |  San Francisco
1664  Chris Uwayo Jr            =  -0.01      100  |   -0.37 2128 |   +0.37 1193 |   -0.77 1685 |  UTRGV
1665  Terry Coner Jr.           =  -0.01      282  |   +0.33 1303 |   -0.34 2085 |   -1.47 1743 |  California Baptist
1666  Davian Williams           =  -0.01      135  |   -0.03 1696 |   +0.02 1655 |  -15.08 2834 |  Prairie View
1667  Cam'Ron Fletcher          =  -0.01      185  |   -1.01 2749 |   +1.00  563 |  +11.94  607 |  High Point
1668  Sami Pissis               =  -0.01      212  |   +0.36 1271 |   -0.37 2129 |   +0.84 1528 |  Alabama A&M
1669  Kaden Tate                =  -0.01      172  |   -1.51 3048 |   +1.50  250 |   -6.24 2188 |  North Dakota St.
1670  Colin Hardrick            =  -0.01      171  |   +0.43 1172 |   -0.45 2213 |   +1.21 1496 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Will Feagles              =  -0.01      105  |   +0.67  931 |   -0.68 2475 |   +2.87 1319 |  William & Mary
1672  TJ Crumble                =  -0.01       87  |   -0.81 2581 |   +0.80  729 |   +2.80 1328 |  North Texas
1673  Zsombor Maronka           =  -0.01      119  |   +1.06  614 |   -1.07 2826 |  +11.06  663 |  St. John's (NY)
1674  Tiger Cuff                =  -0.01       82  |   -0.59 2349 |   +0.58  930 |   +1.88 1425 |  Hawaii
1675  Benjamin Thornbrue        =  -0.01      166  |   -0.45 2203 |   +0.43 1116 |   -4.12 1990 |  Bradley
1676  Chudi Dioramma            =  -0.02      159  |   +0.10 1549 |   -0.12 1816 |   +2.49 1360 |  CSU Bakersfield
1677  Segun Ezekiel Obe         =  -0.02       66  |   +0.16 1479 |   -0.18 1885 |  -15.68 2862 |  Rider
1678  Sebastian Akins           =  -0.02      170  |   -0.50 2261 |   +0.48 1045 |   -3.28 1922 |  Washington St.
1679  Aiden Disu                =  -0.02      206  |   -0.62 2385 |   +0.60  897 |   +0.00 1609 |  Iona
1680  Dimitri Clerc             =  -0.02       66  |   -0.00 1673 |   -0.02 1706 |   +3.03 1306 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Brenden Moss              =  -0.02       92  |   -0.21 1916 |   +0.18 1430 |   -2.76 1863 |  Kent St.
1682  Beau Billingsley          =  -0.02       70  |   -0.71 2479 |   +0.69  831 |  -10.84 2586 |  A&M-Corpus Christi
1683  Jonathan Moss             =  -0.02      128  |   -0.64 2407 |   +0.62  883 |   -1.58 1753 |  App State
1684  Liutauras Lelevicius      =  -0.02      227  |   +0.80  836 |   -0.82 2607 |   +1.24 1492 |  Clemson
1685  Cole Crissman             =  -0.02       88  |   -0.93 2689 |   +0.90  632 |   -1.85 1779 |  Ga. Southern
1686  Harry Bates               =  -0.03      138  |   -1.15 2847 |   +1.12  465 |   -6.28 2192 |  Denver
1687  Jayden Johnson            =  -0.03       68  |   +0.70  908 |   -0.72 2514 |   +0.71 1540 |  Bowling Green
1688  Max Green                 =  -0.03      199  |   -0.49 2256 |   +0.47 1065 |   +2.58 1348 |  Col. of Charleston
1689  Myles Mayfield            =  -0.03      260  |   +0.27 1356 |   -0.30 2031 |   -5.19 2092 |  UNC Asheville
1690  Ricky Liburd              =  -0.03      162  |   +0.05 1619 |   -0.07 1774 |   +4.59 1144 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Will Lovings-Watts        =  -0.03      254  |   +0.89  765 |   -0.92 2695 |   -8.53 2402 |  Chicago St.
1692  Ryan Kalambay             =  -0.03      115  |   -0.86 2621 |   +0.82  701 |   +3.46 1257 |  St. Bonaventure
1693  Misha Bednostin           =  -0.04       98  |   -0.56 2312 |   +0.52  998 |   -4.91 2066 |  Lafayette
1694  Tayeshaun Smith           =  -0.04      122  |   -0.62 2381 |   +0.58  920 |   -4.19 1999 |  Western Caro.
1695  Micah Smith               =  -0.04      153  |   -0.21 1923 |   +0.17 1455 |   -5.26 2098 |  West Ga.
1696  AT Manyuon                =  -0.05      136  |   -0.76 2535 |   +0.71  796 |  -13.84 2779 |  Jackson St.
1697  Jadis Jones               =  -0.05      119  |   -0.22 1950 |   +0.18 1438 |   +8.15  880 |  Southern California
1698  Kam Burton                =  -0.05      199  |   +1.49  361 |   -1.54 3075 |   -1.90 1784 |  La Salle
1699  Carlos Varela             =  -0.05      192  |   -0.41 2163 |   +0.36 1198 |   -8.32 2380 |  UMBC
1700  Michelangelo Oberti       =  -0.05      207  |   +0.87  786 |   -0.91 2692 |   +0.19 1586 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  BJ Ward                   =  -0.05      216  |   +0.01 1663 |   -0.06 1761 |   -1.97 1788 |  ETSU
1702  James O'Donnell           =  -0.05       99  |   -0.18 1886 |   +0.12 1515 |   -2.00 1790 |  Portland
1703  Justin McBride            =  -0.05       93  |   +0.20 1427 |   -0.26 1984 |   +2.41 1373 |  Kentucky
1704  Leroy Kelly IV            =  -0.05      205  |   -0.70 2470 |   +0.65  855 |   -1.54 1749 |  Tarleton St.
1705  Tahlan Pettway            =  -0.06      302  |   +1.63  294 |   -1.69 3134 |   +4.90 1123 |  UNCW
1706  Devin Brown               =  -0.06       90  |   -0.66 2428 |   +0.60  904 |   -0.43 1656 |  Alabama A&M
1707  James Brown               =  -0.06      226  |   +0.32 1316 |   -0.38 2138 |   +0.07 1595 |  Howard
1708  Kaden Cooper              =  -0.06      158  |   +0.25 1373 |   -0.31 2046 |   +4.30 1174 |  East Carolina
1709  Takai Simpkins            =  -0.06      222  |   +0.86  788 |   -0.93 2700 |   -8.06 2359 |  Lipscomb
1710  Jaquan Womack             =  -0.06      263  |   +0.39 1230 |   -0.45 2220 |   +3.40 1262 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Jack Graham               =  -0.07      241  |   -0.59 2342 |   +0.52  994 |   -2.49 1839 |  Marist
1712  Jarred Hall               =  -0.07      135  |   +0.64  957 |   -0.71 2497 |   -1.46 1742 |  Middle Tenn.
1713  Baye Fall                 =  -0.07       89  |   -0.50 2265 |   +0.44 1109 |   -2.63 1850 |  Fresno St.
1714  Damarion Winston          =  -0.07       77  |   -1.57 3081 |   +1.50  251 |  -11.67 2652 |  A&M-Corpus Christi
1715  Joe Sayler                =  -0.07      229  |   +0.23 1398 |   -0.30 2032 |   +2.65 1341 |  South Dakota St.
1716  Rylan Parsley             =  -0.07       80  |   -0.26 1993 |   +0.19 1416 |   -4.12 1991 |  Fresno St.
1717  Caden Bell                =  -0.07      187  |   +0.20 1434 |   -0.27 2005 |   -3.58 1946 |  UTRGV
1718  Dontae Russo-Nance        =  -0.07       99  |   -0.18 1885 |   +0.10 1549 |   +3.32 1270 |  Pepperdine
1719  Deywilk Tavarez           =  -0.08       93  |   +0.77  850 |   -0.85 2631 |   -5.56 2133 |  Hofstra
1720  Duce Paschal              =  -0.08      118  |   -0.61 2367 |   +0.54  981 |   -0.39 1649 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Kenneth Francis Jr.       =  -0.08       80  |   +0.55 1055 |   -0.63 2423 |   -2.71 1860 |  Brown
1722  Demar Burton              =  -0.08      123  |   +0.60  999 |   -0.68 2470 |  -18.93 3003 |  Eastern Ill.
1723  Rahmir Barno              =  -0.08      170  |   +0.77  856 |   -0.85 2633 |   -2.00 1791 |  UC San Diego
1724  Jordan Ellerbee           =  -0.08      153  |   -0.78 2549 |   +0.70  814 |   +6.70  987 |  Butler
1725  Christian Nitu            =  -0.09       71  |   +0.07 1580 |   -0.16 1866 |   -2.21 1810 |  McNeese
1726  Uriah Tenette             =  -0.09      204  |   +0.13 1503 |   -0.22 1934 |   +5.93 1045 |  New Mexico
1727  Shaun Wysocki             =  -0.09      250  |   -0.32 2069 |   +0.24 1348 |   -6.73 2237 |  Denver
1728  Jaret Valencia            =  -0.09       71  |   -0.45 2208 |   +0.37 1192 |   +2.81 1325 |  Wichita St.
1729  Jonas Nichols             =  -0.09       69  |   +0.72  899 |   -0.80 2590 |   +5.00 1115 |  Houston Christian
1730  Francis Chukwudebelu      =  -0.09       83  |   -0.54 2294 |   +0.45 1083 |   +2.42 1369 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Jaden Jackson             =  -0.09      280  |   +0.44 1164 |   -0.53 2320 |   +1.85 1430 |  Georgia St.
1732  Elijah Gertrude           =  -0.09      181  |   -0.02 1693 |   -0.07 1770 |  +10.49  710 |  Virginia
1733  Julian Bowie              =  -0.09      169  |   +1.20  515 |   -1.29 2965 |   +2.44 1368 |  Boise St.
1734  EJ Walker                 =  -0.09      132  |   -0.11 1806 |   +0.02 1647 |   -2.42 1831 |  Western Ky.
1735  Jake DiMichele            =  -0.09      112  |   +0.28 1351 |   -0.38 2135 |   +2.11 1404 |  Duquesne
1736  Caleb Hollenbeck          =  -0.10      198  |   +1.18  527 |   -1.28 2961 |   +3.85 1213 |  Tennessee Tech
1737  Dace Pleasant             =  -0.10      125  |   -1.17 2860 |   +1.07  493 |   -6.02 2169 |  Omaha
1738  Jaylen Thompson           =  -0.10      156  |   -0.83 2592 |   +0.73  787 |   +1.54 1458 |  Pacific
1739  Larry Hughes II           =  -0.10      151  |   -0.41 2166 |   +0.31 1264 |   -7.35 2296 |  Sacramento St.
1740  Mooda Gittens             =  -0.10       89  |   +0.42 1195 |   -0.52 2295 |   -4.53 2031 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Darius Washington III     =  -0.10      199  |   -0.64 2403 |   +0.53  983 |   -7.83 2345 |  Coastal Carolina
1742  Collin O'Connor           =  -0.11      123  |   +0.13 1502 |   -0.24 1958 |   +1.71 1444 |  Stony Brook
1743  Chuck Love III            =  -0.11      170  |   -0.32 2068 |   +0.22 1375 |   -7.24 2282 |  Austin Peay
1744  Jacob Beccles             =  -0.11      162  |   -0.08 1758 |   -0.03 1724 |   +2.57 1349 |  Cornell
1745  Latief Lorenzano-White    =  -0.11      214  |   -0.30 2032 |   +0.19 1421 |   -2.39 1827 |  Drexel
1746  Yakhya Diop               =  -0.11      182  |   -0.64 2411 |   +0.53  982 |   -4.62 2041 |  Mount St. Mary's
1747  Michael Walz              =  -0.11      185  |   -0.38 2136 |   +0.27 1311 |   +4.18 1183 |  Charlotte
1748  Kaleb Glenn               =  -0.11      128  |   -0.72 2492 |   +0.61  889 |   +8.76  839 |  Michigan St.
1749  Alec Anigbata             =  -0.11      229  |   -1.22 2900 |   +1.10  473 |   +1.37 1483 |  Utah
1750  Nolan Winter              =  -0.11      195  |   +0.18 1457 |   -0.30 2025 |   +7.08  959 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Sash Gavalyugov           =  -0.12      227  |   +0.52 1091 |   -0.64 2434 |   +4.30 1176 |  Santa Clara
1752  Jack Medalie              =  -0.12      102  |   -0.55 2306 |   +0.43 1119 |   -9.78 2508 |  Stonehill
1753  Jose Roberto Tanchyn      =  -0.12      151  |   -0.21 1921 |   +0.09 1571 |   +4.77 1130 |  San Diego
1754  Nate Malosa               =  -0.12      176  |   -1.30 2946 |   +1.18  418 |  -13.45 2750 |  Milwaukee
1755  AJ Casey                  =  -0.12      106  |   -0.10 1783 |   -0.02 1704 |   +0.86 1524 |  Evansville
1756  Krystian Lewis            =  -0.12      312  |   +0.21 1417 |   -0.33 2070 |   +0.06 1597 |  Tulane
1757  MJ Williams               =  -0.12      244  |   +0.96  705 |   -1.08 2830 |   -1.82 1775 |  Longwood
1758  Curtis Stinson Jr.        =  -0.12      208  |   -0.84 2602 |   +0.71  798 |   -8.29 2374 |  Cleveland St.
1759  Eoin Dillon               =  -0.13      141  |   -0.44 2192 |   +0.31 1258 |   -2.56 1845 |  Belmont
1760  Kordrick Turner           =  -0.13      154  |   -0.43 2189 |   +0.31 1265 |   -6.50 2212 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Treyson Anderson          =  -0.13      143  |   +0.51 1102 |   -0.64 2432 |   +6.30 1016 |  Butler
1762  Vuk Boskovic              =  -0.13      168  |   -0.68 2444 |   +0.55  973 |  -11.41 2630 |  Bethune-Cookman
1763  Malik Abdullahi           =  -0.13      176  |   -0.44 2195 |   +0.31 1262 |   -0.34 1646 |  Princeton
1764  RJ Nance                  =  -0.13      176  |   -1.03 2767 |   +0.90  634 |   -4.08 1988 |  Portland
1765  KK Robinson               =  -0.13       96  |   -0.18 1891 |   +0.05 1614 |   -5.87 2163 |  New Mexico St.
1766  Mari Jordan               =  -0.13      158  |   +0.42 1194 |   -0.55 2340 |  -10.39 2551 |  Bethune-Cookman
1767  Jaylen Fenner             =  -0.14      250  |   -0.29 2023 |   +0.15 1474 |   +0.18 1588 |  Louisiana Tech
1768  Kai Rogers                =  -0.14      119  |   -0.27 2003 |   +0.13 1503 |   +2.61 1344 |  Oklahoma
1769  Jayden Harrington         =  -0.14       77  |   -0.78 2545 |   +0.64  860 |   -4.16 1995 |  Colgate
1770  Sawyer Dotson             =  -0.14      120  |   -0.52 2273 |   +0.38 1180 |  -11.05 2602 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Owen Bronston, Jr.        =  -0.14      110  |   +0.03 1635 |   -0.17 1879 |   -6.59 2218 |  Cleveland St.
1772  Quentin Heady             =  -0.14      132  |   +1.12  572 |   -1.26 2946 |   -9.92 2520 |  Bethune-Cookman
1773  Dallis Dillard            =  -0.14      142  |   +0.26 1369 |   -0.40 2160 |   -3.35 1927 |  Temple
1774  Cade Kelderman            =  -0.15      320  |   +0.12 1523 |   -0.26 1992 |   -2.50 1840 |  South Dakota
1775  Jasiah Jervis             =  -0.15      219  |   -0.71 2480 |   +0.56  947 |   +9.12  815 |  Michigan St.
1776  Tristan Gross             =  -0.15      263  |   -0.56 2314 |   +0.41 1136 |   -3.65 1952 |  Radford
1777  Yvens Paul                =  -0.15      121  |   -0.94 2697 |   +0.79  738 |   -5.28 2100 |  Eastern Ky.
1778  Jackson Crawford          =  -0.15      254  |   +0.55 1057 |   -0.70 2490 |   -0.94 1701 |  Charleston So.
1779  Jacob Meyer               =  -0.15      275  |   -0.07 1749 |   -0.08 1785 |   +1.76 1441 |  Georgia St.
1780  Makuei Riek               =  -0.15      180  |   -0.90 2656 |   +0.75  763 |   -0.64 1675 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Tyran Mason               =  -0.15      198  |   -0.71 2478 |   +0.56  961 |   -1.20 1721 |  ETSU
1782  Roddie Anderson III       =  -0.15      220  |   -0.13 1828 |   -0.03 1713 |   +5.79 1055 |  Seton Hall
1783  Kelvin Amoako             =  -0.16      176  |   -0.12 1812 |   -0.04 1737 |   -4.16 1994 |  Youngstown St.
1784  Jaden Ghoreishi           =  -0.16       66  |   -1.17 2865 |   +1.01  547 |   +3.94 1207 |  Colorado St.
1785  Gabriel Ferreira          =  -0.16      131  |   -1.19 2881 |   +1.03  525 |   -6.19 2184 |  Radford
1786  Jordan Clark              =  -0.16      176  |   -0.71 2484 |   +0.56  963 |   -8.43 2392 |  Montana
1787  McCaden Adams             =  -0.16      272  |   +0.53 1088 |   -0.69 2477 |   -4.44 2022 |  Long Beach St.
1788  JJ Gray                   =  -0.16      150  |   +0.46 1142 |   -0.62 2414 |   -6.66 2231 |  Long Beach St.
1789  Frederik Erichsen         =  -0.16      246  |   -0.84 2606 |   +0.67  835 |   -3.74 1962 |  Radford
1790  Caleb Smith               =  -0.16       74  |   +0.09 1564 |   -0.25 1978 |   -3.29 1923 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Freddie Dilione V         =  -0.16      178  |   -1.98 3200 |   +1.82  146 |   +6.30 1015 |  Georgia
1792  Shawn Simmons II          =  -0.17       83  |   +0.17 1468 |   -0.34 2083 |   +4.92 1122 |  Houston Christian
1793  Youssouf Traore           =  -0.17      167  |   +0.89  764 |   -1.06 2818 |   +4.80 1128 |  UTEP
1794  Will Occomy               =  -0.17       66  |   -1.32 2959 |   +1.15  444 |   -8.31 2379 |  Robert Morris
1795  Jonathan Sanderson        =  -0.17      155  |   +0.28 1350 |   -0.45 2221 |   +4.09 1190 |  Notre Dame
1796  Holden Pierre-Louis       =  -0.17       75  |   -0.83 2598 |   +0.66  849 |   -7.50 2315 |  Quinnipiac
1797  Alex Dupre                =  -0.17       69  |   -0.28 2012 |   +0.11 1536 |   +0.50 1554 |  Utah Tech
1798  Mike Broxton jr           =  -0.17       99  |   +0.41 1209 |   -0.58 2368 |   -1.76 1771 |  UTSA
1799  Amir Danforth             =  -0.17       71  |   +1.11  579 |   -1.28 2962 |   -6.44 2205 |  North Dakota St.
1800  Michael Parrotta          =  -0.17      113  |   -0.43 2182 |   +0.25 1330 |   -3.16 1912 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Luke Rasmussen            =  -0.18      193  |   -0.74 2514 |   +0.57  941 |   +0.82 1529 |  Marshall
1802  Bryce Ruglass Dortch      =  -0.18      112  |   -0.44 2200 |   +0.27 1319 |   +5.52 1078 |  Notre Dame
1803  Joseph Hunter             =  -0.18      103  |   +0.20 1437 |   -0.38 2136 |  -18.61 2991 |  Southern U.
1804  Marshal Destremau         =  -0.18       80  |   -1.02 2763 |   +0.84  685 |   -8.77 2424 |  West Ga.
1805  Dwayne Aristode           =  -0.18      121  |   +0.79  840 |   -0.98 2743 |   -2.31 1820 |  Oregon
1806  Jamal Sumlin              =  -0.18      180  |   +0.44 1170 |   -0.62 2409 |   -3.19 1915 |  Kent St.
1807  Heri Bukinga              =  -0.18       75  |   -0.67 2433 |   +0.48 1050 |   -9.11 2455 |  Omaha
1808  Grant Best                =  -0.19      258  |   -0.34 2084 |   +0.15 1477 |   -2.93 1883 |  Air Force
1809  Aleks Szymczyk            =  -0.19       76  |   -0.32 2064 |   +0.13 1500 |   -1.04 1711 |  UC Davis
1810  Isaiah Abraham            =  -0.19      210  |   +0.40 1223 |   -0.59 2379 |   -2.55 1844 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Bryson Wilson             =  -0.19      112  |   -0.83 2600 |   +0.64  859 |   -8.67 2418 |  Saint Peter's
1812  Amir Taylor               =  -0.19      197  |   -0.28 2016 |   +0.09 1566 |   +2.42 1370 |  Kennesaw St.
1813  Tim Franks                =  -0.19      219  |   -0.26 1990 |   +0.07 1593 |   +0.51 1553 |  St. Thomas (MN)
1814  Justin Bolis              =  -0.19      216  |   +0.49 1122 |   -0.68 2474 |   -6.30 2193 |  Omaha
1815  Dezdrick Lindsay          =  -0.20      155  |   +0.17 1472 |   -0.36 2114 |   -5.56 2134 |  Kansas St.
1816  Javion Guy-King           =  -0.20      127  |   -0.71 2474 |   +0.51 1018 |   -2.85 1872 |  Ball St.
1817  Colton Watson             =  -0.20       91  |   -0.38 2135 |   +0.18 1435 |   -3.52 1940 |  Lehigh
1818  Alexander Daushvili       =  -0.20      191  |   -0.69 2457 |   +0.49 1037 |   -0.69 1679 |  VMI
1819  Tyler Lundblade           =  -0.20      179  |   -1.25 2913 |   +1.05  512 |   +8.13  882 |  Tennessee
1820  Mason Jones               =  -0.20      217  |   -1.29 2938 |   +1.08  482 |   -6.30 2194 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Alex Charlotin            =  -0.20       86  |   -0.58 2328 |   +0.37 1186 |   -3.25 1921 |  Marshall
1822  Isaiah Wilks              =  -0.20      125  |   -1.13 2837 |   +0.93  610 |   -9.47 2485 |  Louisiana
1823  RJ.YOUNG                  =  -0.21       70  |   -0.40 2157 |   +0.20 1403 |   -9.19 2459 |  Central Ark.
1824  BJ Omot                   =  -0.21      175  |   -0.40 2153 |   +0.19 1419 |   -3.45 1937 |  CSUN
1825  Tey Barbour               =  -0.21      264  |   +0.27 1358 |   -0.48 2246 |   -7.78 2342 |  Harvard
1826  Kedrick Curtis            =  -0.21      207  |   +1.78  238 |   -1.99 3213 |   -2.00 1792 |  Sacred Heart
1827  DeShawn Gory              =  -0.21      250  |   +0.03 1631 |   -0.25 1968 |  +12.63  550 |  Oregon St.
1828  Trey Harris III           =  -0.21      125  |   +0.56 1053 |   -0.77 2558 |   -0.70 1680 |  Tarleton St.
1829  Ty Robinson               =  -0.21      179  |   -0.31 2048 |   +0.10 1555 |   -9.19 2460 |  Central Ark.
1830  LJ Wells                  =  -0.22       78  |   +0.22 1403 |   -0.44 2207 |   +3.90 1212 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  D'Aundre Samuels          =  -0.22      135  |   -0.22 1938 |   +0.00 1676 |   +4.65 1138 |  Houston Christian
1832  Osmar Garcia-Araujo       =  -0.22      114  |   -0.28 2017 |   +0.06 1599 |   -3.40 1933 |  Liberty
1833  Almar Atlason             =  -0.22      194  |   +0.31 1327 |   -0.53 2311 |   +4.67 1137 |  Miami (OH)
1834  Nemanja Popovic           =  -0.22       70  |   -1.27 2932 |   +1.05  508 |   +4.81 1126 |  Memphis
1835  KC Ibekwe                 =  -0.22      148  |   -0.93 2694 |   +0.71  800 |   -4.04 1984 |  Portland St.
1836  Ashton Reynolds           =  -0.23      125  |   -0.40 2158 |   +0.18 1443 |   -9.23 2462 |  Central Conn. St.
1837  Yohann Sissoko            =  -0.23       74  |   -0.71 2475 |   +0.48 1052 |   -5.40 2119 |  Long Beach St.
1838  Alton Hamilton IV         =  -0.23      232  |   -0.63 2398 |   +0.40 1149 |  -12.81 2713 |  Eastern Wash.
1839  Ndewedo Newbury           =  -0.23      163  |   -0.99 2736 |   +0.76  757 |   +4.13 1188 |  San Francisco
1840  Axton Perry               =  -0.23      116  |   +0.88  779 |   -1.11 2856 |   -8.12 2366 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Anthony Ruffolo           =  -0.23      301  |   +0.26 1363 |   -0.50 2264 |   -0.48 1661 |  Charleston So.
1842  Fabian Flores             =  -0.23      144  |   -1.31 2952 |   +1.07  491 |   +7.49  931 |  DePaul
1843  Ian Imegwu                =  -0.23       91  |   -0.09 1772 |   -0.14 1845 |   +0.02 1604 |  Cornell
1844  Truman Claytor IV         =  -0.23      342  |   -0.73 2504 |   +0.50 1026 |   -2.04 1796 |  Ga. Southern
1845  Amari Owens               =  -0.23       68  |   -0.09 1773 |   -0.14 1846 |   -8.33 2383 |  Eastern Ky.
1846  Bryson Bahl               =  -0.24       68  |   +0.31 1323 |   -0.55 2337 |   -2.86 1874 |  Drake
1847  Hudson Ward               =  -0.24      164  |   +0.67  937 |   -0.91 2683 |   -5.60 2139 |  Idaho
1848  Nick Jefferson            =  -0.24      219  |   +0.09 1553 |   -0.34 2082 |   -6.87 2252 |  Hofstra
1849  Michael Montano           =  -0.24       76  |   -0.39 2145 |   +0.15 1479 |   -7.93 2352 |  Southern Miss.
1850  Miikka Muurinen           =  -0.24      146  |   +0.02 1643 |   -0.26 1994 |   +7.09  958 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Keegan Harvey             =  -0.24      260  |   -1.40 3002 |   +1.16  436 |   -3.37 1931 |  Bryant
1852  Stef van Bussel           =  -0.25      186  |   +0.03 1637 |   -0.27 2007 |   -2.69 1854 |  South Dakota
1853  Babacar Faye              =  -0.25       70  |   -0.69 2450 |   +0.44 1103 |   +1.05 1509 |  Utah
1854  Robert Jennings           =  -0.25      100  |   -0.67 2431 |   +0.42 1129 |   +2.73 1334 |  Maryland
1855  Noah Williams             =  -0.25      158  |   -1.35 2977 |   +1.10  472 |   -4.57 2035 |  Bradley
1856  Ruey Ruey                 =  -0.25      214  |   -0.27 2009 |   +0.03 1639 |   -4.45 2024 |  Niagara
1857  Jinup Dobuol              =  -0.25       98  |   -1.29 2941 |   +1.04  514 |  -12.72 2706 |  Monmouth
1858  Oskar Stumer              =  -0.25      195  |   -0.38 2139 |   +0.14 1496 |   -7.16 2277 |  Denver
1859  Amari McCottry            =  -0.25      252  |   -1.40 3000 |   +1.15  443 |   +3.02 1308 |  Saint Louis
1860  Mouhamed Sow              =  -0.25       69  |   -0.27 2000 |   +0.02 1652 |   +5.38 1092 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Marvin Christie III       =  -0.25       74  |   -1.05 2778 |   +0.80  725 |   -4.99 2072 |  Jacksonville St.
1862  Jordan Pickett            =  -0.25      229  |   -0.47 2233 |   +0.22 1368 |   -7.66 2332 |  SIUE
1863  Carson Johnson            =  -0.25      277  |   -0.85 2610 |   +0.59  911 |   -6.78 2240 |  Denver
1864  Boston Harker             =  -0.25       66  |   -0.58 2333 |   +0.33 1225 |   -9.05 2449 |  Utah Tech
1865  Maksim Brnovic            =  -0.25      135  |   +0.36 1264 |   -0.62 2406 |   +6.94  969 |  Arizona
1866  Demetrius Lilley          =  -0.25      239  |   +0.22 1409 |   -0.47 2234 |   -0.79 1688 |  Binghamton
1867  Cale Barclay              =  -0.25      150  |   +0.34 1289 |   -0.59 2380 |  -12.38 2687 |  Southern Utah
1868  Nick Petronio             =  -0.25      257  |   -0.09 1777 |   -0.16 1865 |   +0.46 1559 |  Delaware
1869  Connor Teasley            =  -0.25       80  |   +0.18 1462 |   -0.43 2201 |  -15.84 2872 |  Bethune-Cookman
1870  Isaiah Buckley            =  -0.26       74  |   -0.83 2596 |   +0.57  933 |   -9.81 2513 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Shareef Jackson           =  -0.26      226  |   -0.34 2082 |   +0.08 1580 |   -2.90 1878 |  Lafayette
1872  Filip Borovicanin         =  -0.26      234  |   -0.83 2593 |   +0.57  940 |   +7.19  954 |  Xavier
1873  Mynor Strong              =  -0.26      319  |   -0.52 2276 |   +0.26 1324 |   -3.11 1902 |  Toledo
1874  Jackson Paveletzke        =  -0.26      268  |   +0.31 1325 |   -0.57 2353 |   +2.69 1338 |  Ohio
1875  Zamoku Weluche-Ume        =  -0.26       88  |   -0.36 2118 |   +0.11 1540 |   +0.42 1565 |  Old Dominion
1876  Madison Durr              =  -0.26      231  |   -0.21 1924 |   -0.05 1752 |  -11.96 2672 |  Monmouth
1877  Kareem Watson             =  -0.26      152  |   -0.46 2216 |   +0.20 1404 |  -19.02 3006 |  Wagner
1878  Pape N'Diaye              =  -0.26      105  |   -1.05 2779 |   +0.79  736 |   -5.75 2153 |  Kansas St.
1879  Tyler Rolison             =  -0.26      283  |   +0.36 1275 |   -0.62 2410 |  -10.85 2588 |  Southeastern La.
1880  David Terrell Jr.         =  -0.26      203  |   -0.18 1889 |   -0.08 1783 |   +6.21 1026 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Julian Adigun             =  -0.27       92  |   -0.19 1894 |   -0.08 1778 |  -10.52 2565 |  Harvard
1882  Oliver Spence             =  -0.27       88  |   +0.01 1650 |   -0.28 2012 |   -5.37 2111 |  Morgan St.
1883  Drew Steffe               =  -0.27      241  |   +0.09 1555 |   -0.36 2113 |   -7.41 2304 |  Buffalo
1884  Jaylen Colon              =  -0.27      294  |   +0.24 1377 |   -0.51 2285 |   -2.29 1819 |  App State
1885  Kosy Akametu              =  -0.27      111  |   -0.59 2338 |   +0.32 1252 |   -6.14 2182 |  Iona
1886  Stevie Elam               =  -0.27      182  |   +0.38 1239 |   -0.65 2442 |   +4.17 1184 |  Miami (OH)
1887  Drew Harris               =  -0.27      199  |   -0.08 1762 |   -0.19 1893 |   -1.13 1717 |  Howard
1888  Andy Sigiscar             =  -0.27      146  |   -0.52 2274 |   +0.25 1333 |   +1.64 1450 |  LMU (CA)
1889  KaiMani Murdock           =  -0.27      125  |   -1.16 2854 |   +0.88  648 |   -4.70 2049 |  Lafayette
1890  Will Mortimore            =  -0.27      109  |   +0.16 1480 |   -0.43 2198 |   -0.59 1669 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Jack Daugherty            =  -0.27       83  |   -0.31 2049 |   +0.04 1622 |   -2.06 1800 |  NIU
1892  Samson Reilly             =  -0.27      175  |   +1.68  272 |   -1.95 3200 |   -3.68 1954 |  Sacred Heart
1893  Clen David Jacob Moore    =  -0.27      126  |   +0.48 1130 |   -0.75 2545 |   -3.92 1974 |  Merrimack
1894  Youssouf Singare          =  -0.27      144  |   -1.20 2890 |   +0.93  608 |  -21.19 3073 |  Wagner
1895  Alec Squires              =  -0.27      129  |   +0.06 1595 |   -0.33 2075 |   +2.03 1411 |  South Dakota St.
1896  Stephen Williams          =  -0.27      218  |   +0.92  745 |   -1.19 2901 |   -0.34 1645 |  South Alabama
1897  Kheni Briggs              =  -0.28       76  |   -0.37 2130 |   +0.10 1553 |   -4.75 2058 |  New Haven
1898  Abijah Franklin           =  -0.28      191  |   +0.08 1573 |   -0.36 2115 |   +3.74 1226 |  Furman
1899  Josiah Dotzler            =  -0.28      268  |   +0.29 1346 |   -0.57 2361 |   -2.20 1807 |  South Dakota
1900  Jerry Ashley Jr.          =  -0.28      217  |   -0.20 1914 |   -0.08 1775 |   -6.78 2241 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Jack Karasinski           =  -0.28      196  |   +0.18 1460 |   -0.46 2228 |   -2.92 1882 |  Northwestern
1902  Oliver Faubert            =  -0.28       66  |   -0.00 1674 |   -0.28 2011 |   -6.05 2173 |  Maine
1903  Yoav Vitlem               =  -0.28      282  |   -1.25 2911 |   +0.96  579 |   +2.26 1389 |  San Francisco
1904  Deng Deng                 =  -0.28       75  |   -0.14 1842 |   -0.15 1847 |   -3.83 1967 |  Utah Valley
1905  Fallou Diagne             =  -0.29       77  |   +0.37 1253 |   -0.66 2450 |   -5.16 2090 |  Southern Miss.
1906  Mason Blazer              =  -0.29      146  |   +0.20 1440 |   -0.48 2249 |   -0.06 1615 |  FIU
1907  CJ Happy                  =  -0.29      104  |   -0.64 2413 |   +0.35 1207 |   -0.80 1691 |  Princeton
1908  Ronald Jessamy            =  -0.29      113  |   -0.43 2183 |   +0.14 1494 |  +11.00  670 |  Texas St.
1909  Rollie Castineyra         =  -0.29       68  |   -1.08 2800 |   +0.79  740 |   -0.30 1639 |  Massachusetts
1910  Lucas Toukam              =  -0.29      213  |   -0.32 2055 |   +0.03 1641 |  -10.55 2568 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Jovan Jester Jr.          =  -0.29      176  |   +0.21 1418 |   -0.50 2268 |   -2.57 1847 |  UC Irvine
1912  Saliou Niang              =  -0.29      232  |   +0.10 1543 |   -0.40 2154 |  +11.66  632 |  LSU
1913  Filip Brankovic           =  -0.30      101  |   -0.85 2613 |   +0.55  967 |   +6.74  982 |  High Point
1914  Josh Hayes                =  -0.30      122  |   -0.62 2382 |   +0.32 1236 |   -0.98 1705 |  Tarleton St.
1915  Jaylen Washington         =  -0.30      203  |   -0.62 2383 |   +0.32 1237 |   +2.54 1352 |  Western Mich.
1916  Myles Walker              =  -0.30       96  |   -0.26 1995 |   -0.04 1734 |   +0.02 1603 |  Nevada
1917  LoLo Rudolph              =  -0.30       93  |   -0.07 1752 |   -0.23 1954 |   -7.81 2343 |  Montana
1918  Aaron Clark               =  -0.30      202  |   +0.17 1469 |   -0.47 2240 |   -4.74 2056 |  Little Rock
1919  Jasraj Gill               =  -0.31      252  |   +0.11 1539 |   -0.41 2175 |   -2.90 1879 |  Lafayette
1920  Miguel Allen              =  -0.31       72  |   -0.24 1972 |   -0.06 1768 |   -0.85 1697 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Zach Howell               =  -0.31      254  |   +0.78  846 |   -1.09 2840 |   +1.49 1468 |  Bowling Green
1922  Isaac Munkadi             =  -0.31       65  |   -0.05 1727 |   -0.26 1987 |   +3.73 1228 |  Fairfield
1923  Roger Fabrega Urpina      =  -0.31      224  |   +0.64  964 |   -0.94 2711 |   -2.67 1853 |  Fresno St.
1924  Cole Certa                =  -0.31      278  |   +0.12 1512 |   -0.43 2202 |   +0.05 1600 |  Clemson
1925  Alex Constanza            =  -0.31      135  |   +0.66  945 |   -0.97 2738 |   -1.25 1727 |  Pepperdine
1926  Eternity Eguagie          =  -0.31      198  |   +0.51 1109 |   -0.82 2604 |   -0.12 1621 |  Rice
1927  Jaelyn Lee                =  -0.32      108  |   -0.21 1932 |   -0.10 1803 |  -20.40 3047 |  Prairie View
1928  Rashaad Williams          =  -0.32      171  |   -0.33 2076 |   +0.01 1659 |   -0.71 1681 |  Ga. Southern
1929  RJ Greer                  =  -0.32      140  |   +0.59 1010 |   -0.91 2690 |   -3.74 1961 |  UNC Greensboro
1930  Ryder Bradley             =  -0.32      275  |   +0.45 1148 |   -0.77 2559 |  -14.38 2808 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Martin Giant              =  -0.32       86  |   +0.51 1104 |   -0.83 2616 |   -6.83 2248 |  UNC Greensboro
1932  Rashaad Davis             =  -0.32      205  |   +0.58 1024 |   -0.90 2676 |  -12.36 2684 |  Southern Utah
1933  Momo Nkugwa               =  -0.32      193  |   +0.86  798 |   -1.18 2896 |   -4.05 1986 |  Vermont
1934  Juan Cranford, Jr.        =  -0.32      151  |   +0.37 1250 |   -0.70 2486 |   -1.24 1726 |  Bowling Green
1935  Cole McCormick            =  -0.33      159  |   -0.16 1874 |   -0.16 1870 |   -9.69 2500 |  Central Ark.
1936  Andrew Urosevic           =  -0.33       91  |   -0.34 2090 |   +0.01 1658 |   -4.94 2068 |  Lehigh
1937  Jaden Winston             =  -0.33      199  |   -0.61 2365 |   +0.28 1300 |   +3.57 1243 |  Pacific
1938  Brice Dessert             =  -0.33      162  |   -0.25 1986 |   -0.08 1776 |  +10.49  711 |  LSU
1939  Alessandro Perotti        =  -0.33      136  |   -0.98 2726 |   +0.65  857 |   -4.98 2071 |  USC Upstate
1940  Luca Ace-Nasteski         =  -0.33      142  |   -1.03 2766 |   +0.70  818 |   -8.84 2433 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Tate Laczkowski           =  -0.33      239  |   -0.39 2144 |   +0.05 1610 |   -3.86 1970 |  Army West Point
1942  Caleb Jones               =  -0.34      237  |   +2.27  111 |   -2.61 3273 |   -9.13 2456 |  Queens (NC)
1943  TJ Johnson                =  -0.34      265  |   +0.03 1638 |   -0.36 2123 |   -0.63 1674 |  VMI
1944  Josh Ojianwuna            =  -0.34      103  |   +0.52 1099 |   -0.86 2636 |   +4.81 1125 |  Ohio St.
1945  Jaren Curtis              =  -0.34       83  |   +0.19 1448 |   -0.53 2316 |  -19.70 3023 |  Wagner
1946  Luka Skoric               =  -0.34      123  |   -0.63 2399 |   +0.29 1285 |   +5.53 1077 |  San Diego St.
1947  Kaan Onat                 =  -0.34      151  |   -0.41 2164 |   +0.07 1597 |   +0.37 1573 |  UT Martin
1948  Joe Hurlburt              =  -0.34      210  |   +0.66  947 |   -1.00 2766 |   -5.25 2097 |  The Citadel
1949  Jacoby Hill               =  -0.34      209  |   -0.59 2340 |   +0.24 1340 |   +4.02 1199 |  Kennesaw St.
1950  Ryan Sabol                =  -0.35       72  |   -0.09 1770 |   -0.26 1981 |   +4.93 1119 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Mikey Williams            =  -0.35       98  |   -1.59 3087 |   +1.24  377 |   -7.61 2327 |  Sacramento St.
1952  Terrell Wright            =  -0.35      135  |   -0.21 1931 |   -0.13 1833 |   -4.84 2062 |  UTRGV
1953  Anquan Boldin Jr.         =  -0.35      177  |   +0.08 1574 |   -0.42 2189 |  -10.14 2533 |  Stonehill
1954  Elliot Tulip              =  -0.35      108  |   +0.09 1559 |   -0.44 2210 |   -3.08 1899 |  Southern Miss.
1955  Demarion Burch            =  -0.35       70  |   +0.07 1590 |   -0.42 2183 |  -10.41 2554 |  Illinois St.
1956  Michael Eley              =  -0.35      158  |   -1.13 2842 |   +0.79  745 |  -18.91 3001 |  Prairie View
1957  Brock Vice                =  -0.35      203  |   +0.64  958 |   -0.99 2759 |   -6.46 2206 |  Kansas St.
1958  Amire Robinson            =  -0.35       76  |   +0.07 1593 |   -0.42 2179 |   -5.66 2146 |  Oral Roberts
1959  Malik Ferguson            =  -0.35      145  |   -0.53 2286 |   +0.18 1434 |  -20.98 3066 |  Southern U.
1960  Levi Valdo                =  -0.35      148  |   +0.15 1487 |   -0.50 2277 |   -8.45 2394 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Anthony Parker            =  -0.36      205  |   -0.65 2417 |   +0.29 1288 |   -5.62 2141 |  Delaware St.
1962  Trent Sisley              =  -0.36       99  |   +0.52 1098 |   -0.88 2651 |  +10.52  707 |  Indiana
1963  Ray Adams                 =  -0.36      105  |   +0.45 1162 |   -0.81 2593 |   +6.18 1030 |  Seattle U
1964  Jeremy Lorenz             =  -0.36      258  |   +0.31 1324 |   -0.67 2462 |   +0.60 1547 |  St. Thomas (MN)
1965  Christian Doerr           =  -0.36      192  |   -0.32 2067 |   -0.04 1738 |   +3.56 1245 |  Towson
1966  Thomas Zorbas             =  -0.36       80  |   -0.11 1796 |   -0.26 1982 |   -7.25 2283 |  Oral Roberts
1967  Baboucarr Njie            =  -0.37      137  |   -0.78 2550 |   +0.41 1135 |   -1.82 1776 |  Temple
1968  Elías Pálsson             =  -0.37       77  |   +0.07 1591 |   -0.44 2209 |  -13.34 2738 |  Detroit Mercy
1969  Sir Mohammed              =  -0.37       89  |   -0.49 2248 |   +0.11 1528 |   -6.71 2234 |  Penn
1970  David Bolden              =  -0.37      355  |   -0.57 2325 |   +0.19 1410 |   -9.26 2465 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Gavin Lowe                =  -0.38      230  |   +0.16 1475 |   -0.54 2324 |  -11.91 2667 |  Weber St.
1972  Rashaan Mbemba            =  -0.38      141  |   -0.05 1725 |   -0.33 2069 |   -1.51 1746 |  Colorado St.
1973  Chance Puryear            =  -0.38      161  |   -0.19 1893 |   -0.19 1905 |   -2.24 1814 |  Indiana St.
1974  Rickey Bradley            =  -0.38      252  |   -0.48 2245 |   +0.10 1547 |   -0.81 1692 |  VMI
1975  Pace Prosser              =  -0.38      340  |   +0.77  854 |   -1.15 2886 |   +0.03 1602 |  Siena
1976  Jaden Newell              =  -0.38       87  |   +0.53 1085 |   -0.91 2693 |  -16.48 2903 |  Jacksonville
1977  Evan Ramsey               =  -0.38      162  |   +0.03 1630 |   -0.42 2185 |   -7.99 2356 |  Wofford
1978  Sasha Savkov              =  -0.38      206  |   -0.21 1926 |   -0.17 1884 |   +1.10 1504 |  UT Martin
1979  Elijah Brooks             =  -0.39      131  |   -0.06 1735 |   -0.33 2071 |   -4.39 2015 |  FGCU
1980  Charles Johnston          =  -0.39      208  |   +1.05  619 |   -1.44 3035 |   +2.78 1330 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Xinyi Li                  =  -0.39       68  |   -0.29 2022 |   -0.10 1798 |  -10.58 2572 |  LIU
1982  Cameron Grant             =  -0.39      220  |   +0.49 1124 |   -0.87 2650 |   -5.52 2130 |  UNC Greensboro
1983  David Thomas              =  -0.39      250  |   +0.52 1095 |   -0.91 2688 |   +1.57 1453 |  Georgia St.
1984  Kaiden Bailey             =  -0.39       93  |   +0.19 1443 |   -0.58 2372 |   +8.25  876 |  Georgia Tech
1985  Desmond Bellot Jr         =  -0.39       77  |   -1.27 2929 |   +0.88  650 |   -1.60 1756 |  Fordham
1986  Justin Moore              =  -0.39      230  |   -0.63 2393 |   +0.24 1343 |   -7.13 2272 |  Hofstra
1987  Pedro Santos              =  -0.39      165  |   -0.39 2149 |   +0.00 1671 |   -5.63 2144 |  UAlbany
1988  John Squire               =  -0.39      223  |   -0.87 2635 |   +0.48 1049 |   +0.41 1566 |  New Hampshire
1989  Kota Suttle Jr.           =  -0.39      115  |   -0.52 2272 |   +0.12 1516 |   -3.07 1896 |  UNLV
1990  Elidjah Savane            =  -0.39      199  |   -1.17 2863 |   +0.77  749 |   -2.81 1868 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Tate McCubbin             =  -0.39      154  |   +1.26  490 |   -1.65 3119 |   -5.49 2127 |  UNI
1992  Clayton Parker            =  -0.40      217  |   +1.52  350 |   -1.91 3189 |  -10.34 2547 |  Morehead St.
1993  Jovani Ruff               =  -0.40      115  |   -0.98 2728 |   +0.58  919 |   +2.06 1409 |  California
1994  Quinn Costello            =  -0.40      209  |   +0.49 1120 |   -0.89 2665 |   +1.14 1502 |  Michigan
1995  Tony Duckett              =  -0.40      200  |   -0.65 2424 |   +0.26 1328 |   -2.61 1849 |  UC Riverside
1996  Jon Mani                  =  -0.40      193  |   -0.61 2370 |   +0.21 1380 |   -5.90 2164 |  UNC Greensboro
1997  Dayton Williams           =  -0.40       77  |   -0.46 2217 |   +0.06 1604 |   -0.53 1665 |  Loyola Chicago
1998  Malek Gomma               =  -0.40      125  |   -0.47 2234 |   +0.07 1589 |   +0.64 1544 |  Utah
1999  Leif Moeller              =  -0.41      224  |   -0.36 2117 |   -0.04 1743 |   +3.22 1279 |  UTEP
2000  Alex Cotton               =  -0.41      207  |   -0.61 2361 |   +0.20 1402 |   -2.15 1804 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Jacob Zhu                 =  -0.41      143  |   +0.62  982 |   -1.03 2784 |   -5.37 2112 |  Western Caro.
2002  Joshua Obiora             =  -0.41      214  |   +0.20 1431 |   -0.61 2400 |   -5.39 2114 |  Delaware St.
2003  Dennis Johnson III        =  -0.41      229  |   +0.56 1051 |   -0.96 2735 |   -4.91 2065 |  Portland St.
2004  Owen Kelly                =  -0.41      252  |   -0.46 2227 |   +0.05 1612 |   -2.85 1871 |  Lafayette
2005  O'Marion Harvey           =  -0.41       99  |   +0.45 1149 |   -0.87 2644 |  -12.98 2722 |  Monmouth
2006  Ty Davis                  =  -0.41      217  |   +1.32  447 |   -1.73 3146 |   -3.02 1893 |  Samford
2007  Tristan Thompson          =  -0.42      209  |   -1.42 3010 |   +1.00  558 |   -9.83 2515 |  Coastal Carolina
2008  Binael Basil              =  -0.42       99  |   -0.81 2577 |   +0.39 1164 |  -11.66 2651 |  A&M-Corpus Christi
2009  Ethan Potter              =  -0.42      250  |   -0.16 1867 |   -0.26 1980 |  -10.00 2523 |  Utah Tech
2010  Niko Bundalo              =  -0.42      117  |   -0.59 2347 |   +0.17 1445 |   -3.47 1938 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Taye Moore                =  -0.42      161  |   -1.13 2839 |   +0.72  795 |   -7.45 2310 |  Western Ill.
2012  Josh Jones                =  -0.42      157  |   -0.67 2434 |   +0.25 1334 |   -1.22 1723 |  North Dakota
2013  Mason Lee                 =  -0.42      189  |   +0.16 1476 |   -0.58 2371 |   -4.13 1992 |  North Florida
2014  Jake West                 =  -0.42      328  |   +0.70  914 |   -1.12 2863 |   -2.44 1834 |  Northwestern
2015  Huascar Cuevas            =  -0.42       66  |   -0.92 2682 |   +0.50 1027 |   -2.46 1835 |  FIU
2016  Justin Johnson            =  -0.42      207  |   -0.91 2665 |   +0.49 1042 |   -8.32 2382 |  LIU
2017  Josiah LeGree             =  -0.43      125  |   +0.61  989 |   -1.04 2796 |   -3.52 1941 |  UTSA
2018  Derek Goodman             =  -0.43      236  |   +0.48 1129 |   -0.90 2681 |   -8.15 2368 |  Mercer
2019  Amar Hot                  =  -0.43      101  |   +0.45 1152 |   -0.88 2654 |  -11.52 2637 |  East Texas A&M
2020  Ogbe Uagboe               =  -0.43      124  |   -0.11 1805 |   -0.32 2052 |   -7.30 2292 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Jeremiah Johnson          =  -0.43       86  |   -0.19 1895 |   -0.24 1965 |   -0.96 1703 |  Tulsa
2022  Jalen Lyn                 =  -0.43      158  |   +0.00 1668 |   -0.43 2200 |   -6.17 2183 |  Little Rock
2023  Tim Hall Jr.              =  -0.43      113  |   -0.91 2663 |   +0.47 1057 |   -9.46 2484 |  West Florida
2024  JaVar Daniel              =  -0.43       68  |   -0.46 2221 |   +0.03 1640 |   -4.70 2048 |  Tarleton St.
2025  Declan Wucherpfennig      =  -0.44      254  |   -1.81 3157 |   +1.37  317 |   +2.31 1385 |  Fairfield
2026  Stephaun Walker           =  -0.44      190  |   -0.54 2291 |   +0.10 1545 |   -0.67 1677 |  Alabama A&M
2027  Jared Taylor              =  -0.44      137  |   -1.63 3100 |   +1.19  409 |   -9.40 2475 |  Nicholls
2028  Colin Smith               =  -0.44      137  |   -0.84 2605 |   +0.40 1157 |   -4.08 1987 |  Northwestern
2029  Julen Iturbe              =  -0.44      241  |   +0.10 1551 |   -0.54 2325 |   -1.31 1733 |  American
2030  Cutter Sisk               =  -0.44      157  |   +0.51 1100 |   -0.96 2729 |   -7.61 2328 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Emondrek Erkins-Ford      =  -0.44      136  |   +0.00 1667 |   -0.45 2214 |   -3.85 1969 |  Western Ky.
2032  Rodrigo Farias            =  -0.44      127  |   -0.35 2100 |   -0.09 1793 |   -6.96 2258 |  West Florida
2033  Najimi George             =  -0.45      100  |   -0.38 2141 |   -0.06 1764 |   -4.57 2034 |  Samford
2034  Nasir Mann                =  -0.45      312  |   +1.86  201 |   -2.31 3255 |   -7.48 2313 |  Queens (NC)
2035  Ethan Marten-Coney        =  -0.45       67  |   -0.52 2278 |   +0.08 1586 |  -14.80 2824 |  Bucknell
2036  T'Johnn Brown             =  -0.45       87  |   -0.14 1840 |   -0.31 2045 |   -6.53 2214 |  UTRGV
2037  Jaden Alexander           =  -0.45      294  |   +0.19 1445 |   -0.64 2433 |   +1.07 1508 |  CSU Bakersfield
2038  Gabe Cupps                =  -0.45      194  |   -0.07 1750 |   -0.38 2140 |   +2.24 1390 |  UIC
2039  Patrick Tivnan Jr.        =  -0.45      117  |   -0.29 2027 |   -0.15 1856 |   -1.69 1765 |  Dartmouth
2040  Kole Hanson               =  -0.45      215  |   -0.90 2659 |   +0.45 1085 |   -9.47 2486 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Mike Price                =  -0.45      290  |   +0.50 1114 |   -0.95 2718 |  -11.19 2615 |  Chicago St.
2042  Jonny Jordan Jr.          =  -0.45      215  |   -0.31 2044 |   -0.15 1848 |   -7.06 2265 |  Omaha
2043  Justin Redmond            =  -0.45      199  |   -0.07 1756 |   -0.38 2137 |   -8.67 2417 |  West Ga.
2044  Yuto Yamanouchi-Williams  =  -0.45      120  |   -0.44 2194 |   -0.02 1699 |  -10.34 2548 |  Southern Ind.
2045  Camarion Bead             =  -0.46       75  |   -0.21 1919 |   -0.25 1973 |  -13.34 2739 |  Central Ark.
2046  AJ Rodriguez              =  -0.46      139  |   -0.79 2554 |   +0.33 1226 |  -20.64 3056 |  Wagner
2047  Gabrielius Jokubauskas    =  -0.46      129  |   +0.35 1285 |   -0.81 2595 |   -8.58 2408 |  Northern Ky.
2048  Alier Maluk               =  -0.46       78  |   -0.36 2107 |   -0.11 1806 |   -6.66 2230 |  McNeese
2049  Jeremiah Quigley          =  -0.46      292  |   -0.35 2099 |   -0.12 1819 |   -2.11 1802 |  Binghamton
2050  Kingston McKoy            =  -0.46      150  |   -0.97 2723 |   +0.51 1020 |   -4.01 1980 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Jahvin Carter             =  -0.47      283  |   -0.01 1683 |   -0.46 2226 |   -2.51 1841 |  Middle Tenn.
2052  Darryl Simmons II         =  -0.47       87  |   -0.14 1837 |   -0.33 2076 |   +3.24 1277 |  Villanova
2053  Chancellor Perkins        =  -0.47      101  |   -0.32 2053 |   -0.16 1857 |   -7.93 2353 |  Grambling
2054  Nehemiah Reedus           =  -0.47      107  |   -0.89 2644 |   +0.42 1130 |   -9.75 2504 |  Delaware St.
2055  Trey Brown                =  -0.48      170  |   -1.52 3056 |   +1.05  511 |  -10.39 2550 |  N.C. Central
2056  Joshua Osayanrhion        =  -0.48       68  |   -0.14 1836 |   -0.34 2089 |  -13.60 2761 |  Queens (NC)
2057  Christian Henry           =  -0.48      170  |   -0.29 2020 |   -0.19 1902 |   -4.30 2009 |  Kent St.
2058  Roddy Gayle Jr.           =  -0.48      196  |   -0.31 2047 |   -0.17 1877 |   -0.41 1653 |  Michigan
2059  Bol Dengdit               =  -0.48      207  |   -0.44 2201 |   -0.04 1735 |   -0.61 1673 |  Hawaii
2060  Max Langenfeld            =  -0.48      230  |   +0.40 1220 |   -0.88 2659 |   -3.23 1918 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  TJ Coulter                =  -0.48      104  |   +0.20 1426 |   -0.69 2476 |   +3.14 1295 |  Nevada
2062  Anthony Gause             =  -0.48       86  |   -0.09 1776 |   -0.39 2148 |  -22.94 3131 |  Prairie View
2063  Peyton Smith              =  -0.48      146  |   -1.00 2741 |   +0.51 1006 |   +1.33 1486 |  Fairfield
2064  Eze Wali                  =  -0.48      183  |   -0.20 1902 |   -0.29 2014 |   -7.54 2321 |  West Florida
2065  Neo Avdalas               =  -0.48      100  |   -0.06 1741 |   -0.42 2188 |   +2.32 1384 |  North Carolina
2066  Alexander Lesburt Jr.     =  -0.49      280  |   -0.41 2162 |   -0.08 1777 |   -4.19 2000 |  Merrimack
2067  Jordyn Buchanan           =  -0.49      152  |   -0.54 2293 |   +0.06 1608 |   -0.79 1689 |  East Carolina
2068  Jayden Cooper             =  -0.49      140  |   -1.46 3029 |   +0.97  575 |   -5.14 2088 |  ETSU
2069  Jaylen Curry              =  -0.49      243  |   -0.62 2387 |   +0.14 1497 |   +4.60 1143 |  Virginia Tech
2070  DJ Hubbard                =  -0.49      243  |   -0.65 2419 |   +0.16 1464 |   -2.04 1798 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Randall Pettus II         =  -0.49      244  |   -0.26 1988 |   -0.23 1953 |   -6.10 2179 |  Elon
2072  Khani Rooths              =  -0.49      173  |   -0.78 2553 |   +0.29 1282 |   +3.05 1303 |  Oklahoma
2073  Jacob Taylor              =  -0.49      268  |   -0.89 2647 |   +0.40 1153 |   -1.48 1744 |  Charleston So.
2074  Tan Yildizoglu            =  -0.49      215  |   -0.30 2035 |   -0.19 1904 |   +0.08 1594 |  Siena
2075  Malik Messina-Moore       =  -0.49      243  |   +0.63  971 |   -1.12 2870 |   -1.72 1766 |  Illinois St.
2076  Christian Green           =  -0.49      137  |   -0.72 2487 |   +0.22 1366 |   -2.69 1856 |  SFA
2077  Jyi Dawkins               =  -0.49      112  |   +0.20 1433 |   -0.69 2481 |   -8.34 2387 |  Wofford
2078  James Morrow              =  -0.49      121  |   -0.16 1862 |   -0.33 2079 |  -13.42 2748 |  Jacksonville
2079  Jacobe Whitted            =  -0.50      103  |   -0.08 1760 |   -0.42 2181 |  -11.59 2644 |  North Ala.
2080  Justin Menard             =  -0.50      201  |   +0.23 1400 |   -0.72 2518 |   -0.29 1638 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Christian Jones           =  -0.50      146  |   -0.33 2072 |   -0.17 1883 |   -5.72 2149 |  Long Beach St.
2082  Trey Campbell             =  -0.50      264  |   -0.58 2331 |   +0.08 1579 |   +0.45 1560 |  Utah
2083  Eli Wilborn               =  -0.50      138  |   -1.40 3001 |   +0.89  640 |   -5.20 2094 |  Merrimack
2084  Matheo Coffi              =  -0.50      267  |   -0.35 2097 |   -0.16 1862 |   -8.70 2420 |  NJIT
2085  Trevor Polite             =  -0.50      146  |   +1.33  438 |   -1.83 3170 |   -2.21 1811 |  NIU
2086  Adam Oumiddoch            =  -0.51      112  |   +0.45 1151 |   -0.96 2730 |   +4.38 1166 |  Villanova
2087  Aidan Hadaway             =  -0.51      101  |   -1.35 2979 |   +0.84  683 |  -11.11 2607 |  Green Bay
2088  Abdou Toure               =  -0.51       91  |   -0.05 1729 |   -0.46 2223 |   +7.17  955 |  Arkansas
2089  Cameron Elwer             =  -0.51      156  |   +0.75  868 |   -1.26 2945 |   +3.48 1252 |  Furman
2090  Daniel Ogunyemi           =  -0.51      245  |   +0.01 1651 |   -0.53 2305 |   -6.60 2220 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Damone King               =  -0.52      158  |   -0.72 2491 |   +0.20 1397 |   -6.79 2243 |  Eastern Ky.
2092  Jordan Stiemke            =  -0.52      279  |   +0.24 1378 |   -0.76 2552 |   -4.33 2011 |  Jacksonville St.
2093  Edir Ortiz                =  -0.52      146  |   +0.20 1424 |   -0.73 2522 |   -2.56 1846 |  Purdue Fort Wayne
2094  Darius Carr               =  -0.52       85  |   -0.22 1943 |   -0.30 2033 |   -6.38 2202 |  UTRGV
2095  Christian Williams        =  -0.52      211  |   +0.51 1101 |   -1.04 2794 |   -1.22 1722 |  Cal St. Fullerton
2096  MJ Thomas                 =  -0.53      140  |   +0.09 1557 |   -0.62 2408 |   -3.31 1924 |  UNLV
2097  Nikola Janicic            =  -0.53      110  |   -0.23 1952 |   -0.30 2035 |   -0.81 1693 |  UT Martin
2098  Josiah Lawson             =  -0.53      151  |   -0.34 2083 |   -0.20 1908 |   -0.58 1668 |  Howard
2099  Daniel Rouzan             =  -0.53      137  |   +0.24 1381 |   -0.77 2560 |  -14.19 2795 |  Bethune-Cookman
2100  Demari Williams           =  -0.53       74  |   +0.22 1406 |   -0.75 2546 |   -3.95 1976 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Luke Susko                =  -0.53      146  |   +0.41 1200 |   -0.94 2710 |   -0.79 1690 |  Southern Ill.
2102  Travis Perry              =  -0.54      117  |   -0.16 1871 |   -0.37 2133 |   +2.53 1353 |  Dayton
2103  Deshaun Jackson Jr.       =  -0.54      205  |   -0.67 2435 |   +0.13 1509 |   -5.85 2160 |  South Carolina St.
2104  Nes Emeneke               =  -0.54      107  |   -0.73 2502 |   +0.19 1411 |   -4.89 2064 |  UC Irvine
2105  Jordyn Kee                =  -0.55      101  |   -1.06 2783 |   +0.51 1010 |   -6.80 2244 |  Radford
2106  Tyler Kropp               =  -0.55      161  |   -1.00 2745 |   +0.46 1074 |   -4.95 2070 |  Washington St.
2107  Seth Amunrud              =  -0.55       73  |   -0.88 2636 |   +0.33 1231 |   -4.38 2013 |  Montana St.
2108  Timotej Malovec           =  -0.55      157  |   +0.05 1607 |   -0.61 2395 |   -8.63 2415 |  Kansas St.
2109  Isaac Dye                 =  -0.55      188  |   +0.43 1178 |   -0.98 2748 |   -5.39 2116 |  Abilene Christian
2110  Preston Vandermyde        =  -0.56      133  |   +0.03 1634 |   -0.59 2378 |  -13.33 2737 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Kwame Evans Jr.           =  -0.56      176  |   -1.00 2744 |   +0.44 1097 |   +1.82 1432 |  Villanova
2112  Bryson Wheatfall          =  -0.56       80  |   -0.90 2650 |   +0.34 1222 |  -12.48 2692 |  A&M-Corpus Christi
2113  Trey Boyd III             =  -0.56       80  |   -0.53 2284 |   -0.03 1718 |  -12.44 2691 |  Hofstra
2114  Isaiah Coleman            =  -0.56      159  |   +0.61  988 |   -1.18 2894 |   -0.43 1655 |  UTSA
2115  Edouard Benoit            =  -0.56      215  |   +0.39 1235 |   -0.95 2716 |   -1.36 1736 |  Lehigh
2116  Jordan Blair              =  -0.56       70  |   -0.59 2345 |   +0.02 1645 |   -7.45 2309 |  Missouri St.
2117  Erik Taylor               =  -0.56      137  |   +0.17 1471 |   -0.73 2525 |  -10.01 2524 |  Presbyterian
2118  Sebastian Robinson        =  -0.57      117  |   +0.89  767 |   -1.45 3044 |  -12.23 2678 |  A&M-Corpus Christi
2119  David Simon               =  -0.57      119  |   -0.24 1973 |   -0.33 2064 |  -13.53 2758 |  West Ga.
2120  Zoumana Traore            =  -0.57      232  |   -2.05 3211 |   +1.48  258 |   -6.82 2246 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Stefan Marjanovic         =  -0.57      101  |   -0.86 2625 |   +0.29 1289 |  -12.62 2701 |  Monmouth
2122  Luke Hunger               =  -0.57      162  |   +0.84  810 |   -1.41 3024 |   +3.65 1236 |  Boston College
2123  Kayden Allen              =  -0.57      116  |   -0.06 1745 |   -0.51 2283 |   +2.58 1347 |  Georgia Tech
2124  Nick Coval                =  -0.58       96  |   -1.30 2947 |   +0.73  785 |   +3.32 1269 |  Davidson
2125  Adante’ Holiman           =  -0.58      193  |   +0.54 1073 |   -1.12 2862 |   +3.67 1235 |  Old Dominion
2126  Lureon Walker             =  -0.58       74  |   -0.69 2449 |   +0.11 1533 |  -15.19 2841 |  Monmouth
2127  Rashund Washington Jr     =  -0.59      221  |   -0.23 1958 |   -0.35 2108 |   +2.16 1397 |  UIC
2128  Josiah Sabino             =  -0.59      305  |   -0.01 1685 |   -0.57 2363 |   -6.94 2257 |  Manhattan
2129  Ryan Agarwal              =  -0.59      192  |   -0.70 2465 |   +0.11 1534 |   -1.03 1709 |  Loyola Chicago
2130  Osiris Grady              =  -0.59      140  |   -0.71 2472 |   +0.12 1524 |   -9.40 2477 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Quinton Perkins II        =  -0.59      264  |   +0.19 1454 |   -0.78 2563 |   -7.88 2349 |  Mercer
2132  Amar Amkou                =  -0.59      121  |   -1.11 2826 |   +0.52 1002 |   -3.92 1975 |  North Texas
2133  Farouk Muntari            =  -0.59       84  |   -1.54 3060 |   +0.94  594 |   -5.35 2108 |  Delaware St.
2134  Bradyn Hubbard            =  -0.59      148  |   +0.67  933 |   -1.26 2950 |   -6.32 2197 |  Little Rock
2135  Ali Diouf                 =  -0.59       88  |   +0.41 1204 |   -1.00 2768 |   -9.06 2450 |  Quinnipiac
2136  Chase Cormier             =  -0.60      192  |   -0.43 2184 |   -0.17 1875 |   -6.49 2210 |  The Citadel
2137  PHOENIX.WOODSON           =  -0.60       82  |   -0.19 1900 |   -0.41 2167 |   -7.41 2306 |  New Mexico St.
2138  Hassan Washington         =  -0.60      131  |   -0.99 2739 |   +0.39 1162 |   -6.43 2204 |  Grambling
2139  Timo George               =  -0.60      187  |   -0.30 2031 |   -0.30 2038 |   -6.49 2209 |  Portland
2140  Ty-Laur Johnson           =  -0.60      179  |   -0.89 2645 |   +0.29 1281 |  -12.50 2694 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Spence Wewe               =  -0.60      117  |   -0.33 2080 |   -0.27 1999 |   -9.27 2466 |  Hofstra
2142  Aaron Gutman              =  -0.61      189  |   -0.59 2337 |   -0.02 1705 |   -4.84 2061 |  Evansville
2143  Zion Stanford             =  -0.61      266  |   -0.51 2269 |   -0.10 1800 |   +2.41 1372 |  Towson
2144  Justin Burns              =  -0.62      132  |   -0.49 2247 |   -0.13 1827 |   -0.09 1618 |  Drake
2145  Isaiah Langham            =  -0.62      187  |   -0.21 1934 |   -0.40 2163 |   -3.59 1947 |  Brown
2146  Jamarion Batemon          =  -0.62      193  |   -0.31 2043 |   -0.31 2047 |   +8.09  886 |  Iowa St.
2147  Kiir Kuany                =  -0.62       66  |   -0.98 2727 |   +0.36 1199 |   -4.29 2008 |  Ohio
2148  Troy Henderson            =  -0.62      100  |   -0.36 2110 |   -0.26 1989 |   +3.21 1280 |  Tennessee
2149  Victor Valdes             =  -0.62      183  |   +0.07 1579 |   -0.70 2484 |   +3.80 1218 |  Georgia Tech
2150  Brendan Martin            =  -0.62       67  |   -0.95 2708 |   +0.33 1227 |   -7.20 2280 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Cole Kirouac              =  -0.62      107  |   -0.80 2561 |   +0.17 1451 |   +2.65 1339 |  Georgia Tech
2152  Alex Godley               =  -0.63      171  |   +0.64  961 |   -1.27 2957 |   -9.87 2518 |  West Florida
2153  Luke Flynn                =  -0.63      145  |   -0.06 1744 |   -0.57 2356 |  -12.71 2704 |  Wofford
2154  Owen Mackay               =  -0.63      257  |   -0.29 2021 |   -0.34 2093 |   -9.56 2493 |  Utah Tech
2155  Austin Ball               =  -0.64      125  |   -0.75 2525 |   +0.12 1525 |   -7.96 2354 |  Eastern Ky.
2156  Novak Manojlovic          =  -0.64      118  |   -0.58 2334 |   -0.05 1753 |   -9.80 2512 |  Manhattan
2157  Brannon Martinsen         =  -0.64       89  |   -1.00 2743 |   +0.36 1196 |   +1.75 1442 |  San Diego
2158  Vukasin Todorovic         =  -0.64       87  |   -0.76 2532 |   +0.12 1520 |   -8.31 2377 |  Niagara
2159  Isaac Taveras             =  -0.64      255  |   -1.98 3202 |   +1.35  329 |   -3.91 1973 |  Southern Miss.
2160  PJ Farmer                 =  -0.64      133  |   +1.03  638 |   -1.67 3123 |   -9.86 2517 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Pharrel Payne             =  -0.64      230  |   +0.00 1665 |   -0.65 2439 |   +1.02 1511 |  Maryland
2162  Duran Parish              =  -0.64       67  |   -1.25 2910 |   +0.60  900 |  -24.00 3150 |  Southern U.
2163  Kenyata Carbon            =  -0.64      115  |   +0.24 1389 |   -0.88 2653 |   -8.33 2385 |  Morehead St.
2164  Lucas Hobin               =  -0.65      243  |   +0.72  894 |   -1.37 3007 |   -3.81 1965 |  Air Force
2165  Bradey Henige             =  -0.65      196  |   +0.98  684 |   -1.63 3110 |   -5.31 2103 |  Fresno St.
2166  Dragos Lungu              =  -0.65      226  |   +0.33 1301 |   -0.98 2745 |   -4.45 2025 |  Fresno St.
2167  Caden Harris              =  -0.65      106  |   -0.10 1779 |   -0.55 2342 |  -15.46 2852 |  North Ala.
2168  David Simonovic           =  -0.65      191  |   +0.20 1439 |   -0.85 2626 |   -4.48 2029 |  Drexel
2169  Connor Dow                =  -0.65       87  |   -0.03 1704 |   -0.62 2407 |   -7.41 2305 |  Oral Roberts
2170  Peter Kramer              =  -0.66      116  |   +0.40 1221 |   -1.06 2814 |   -3.21 1916 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Carter Hopoi              =  -0.66      235  |   -0.61 2373 |   -0.04 1742 |   -0.18 1629 |  Valparaiso
2172  Eric Mejia                =  -0.66       68  |   -0.55 2304 |   -0.11 1808 |   -5.32 2107 |  Fairfield
2173  Torrey Brooks Jr          =  -0.66      141  |   -0.33 2070 |   -0.33 2074 |  -12.50 2693 |  Monmouth
2174  Landon Williams           =  -0.66      174  |   -0.05 1733 |   -0.61 2396 |   -6.22 2185 |  Dartmouth
2175  AJ Abrams                 =  -0.66      134  |   -0.37 2121 |   -0.29 2020 |  -22.68 3120 |  Mississippi Val.
2176  Zack Parks                =  -0.66      199  |   -0.30 2033 |   -0.36 2119 |   -2.86 1875 |  North Dakota
2177  Emanuel Richards          =  -0.66      193  |   -0.76 2531 |   +0.10 1554 |   -1.04 1710 |  Eastern Mich.
2178  Isaiah Kalala             =  -0.66       78  |   -1.11 2825 |   +0.45 1092 |   -7.74 2339 |  Longwood
2179  Willan Marie-Anais        =  -0.67      168  |   +0.11 1534 |   -0.78 2564 |   -5.71 2147 |  Abilene Christian
2180  Felipe Minzer             =  -0.67      219  |   -1.06 2782 |   +0.39 1167 |   -9.48 2487 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Lincoln Goodwin           =  -0.67      191  |   +1.21  502 |   -1.88 3184 |   +0.92 1520 |  Kansas City
2182  Jamari Piercy             =  -0.67      144  |   -1.86 3172 |   +1.19  413 |  -18.70 2993 |  Coppin St.
2183  Jae'Coby Osborne          =  -0.67      214  |   -0.68 2443 |   +0.00 1670 |   -7.11 2269 |  New Mexico St.
2184  Robbie Long III           =  -0.68      127  |   -0.72 2490 |   +0.04 1617 |  -11.38 2627 |  Loyola Maryland
2185  Ryan Tolliver             =  -0.68      125  |   -0.75 2517 |   +0.07 1591 |  -12.16 2676 |  Northern Ky.
2186  Owen Larson               =  -0.68      289  |   -0.86 2627 |   +0.19 1424 |   -1.73 1769 |  Drake
2187  Jaxon Richardson          =  -0.68      138  |   +0.17 1473 |   -0.84 2622 |   -0.26 1635 |  Alabama
2188  Jordi Rodriguez-Stegemeij =  -0.68       71  |   -0.42 2173 |   -0.26 1988 |   -1.72 1768 |  Charlotte
2189  Fredy-Salam Sylla         =  -0.68      160  |   -0.46 2222 |   -0.22 1935 |   -9.45 2481 |  Southern Ind.
2190  Matt Mbole                =  -0.68       86  |   -1.20 2887 |   +0.52  996 |   -1.39 1741 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Mathis Courbon            =  -0.68      101  |   -0.95 2705 |   +0.27 1315 |   +5.87 1049 |  Murray St.
2192  Bryce Cofield             =  -0.68      246  |   -1.01 2752 |   +0.33 1229 |   +0.37 1572 |  CSU Bakersfield
2193  Parker Seithel            =  -0.68       97  |   -0.46 2223 |   -0.22 1940 |  -10.30 2545 |  Lindenwood
2194  Steven Reynolds III       =  -0.68      165  |   -0.69 2453 |   +0.01 1668 |   -5.57 2136 |  California Baptist
2195  Quinn Gibson              =  -0.68      168  |   +0.88  781 |   -1.56 3083 |   -1.38 1738 |  Cornell
2196  Jason Singleton           =  -0.69      206  |   +0.14 1497 |   -0.83 2611 |   -8.59 2409 |  Harvard
2197  Noah Treadwell            =  -0.69      172  |   -0.73 2495 |   +0.04 1624 |   -7.41 2307 |  South Carolina St.
2198  Patrick McDonough         =  -0.69       84  |   -0.49 2250 |   -0.20 1915 |   -5.74 2152 |  Army West Point
2199  Elijah Saunders           =  -0.69      111  |   +0.01 1660 |   -0.70 2482 |   -2.88 1877 |  Providence
2200  Jaylan Ouwinga            =  -0.69      281  |   -0.87 2634 |   +0.18 1427 |   -4.40 2018 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Sano Rutatika             =  -0.69      171  |   +0.42 1193 |   -1.11 2853 |   -9.34 2473 |  West Florida
2202  Junseok Yeo               =  -0.69      225  |   -1.74 3137 |   +1.05  509 |   +6.78  979 |  Seattle U
2203  Jalen Harper              =  -0.69       97  |   +0.11 1530 |   -0.81 2592 |   +5.83 1052 |  Rhode Island
2204  Raúl Villar               =  -0.69      212  |   -0.04 1709 |   -0.66 2448 |   -7.02 2263 |  Elon
2205  Brandin Cummings          =  -0.70      128  |   +0.57 1043 |   -1.26 2951 |   -4.26 2004 |  Memphis
2206  Antoine Arnett            =  -0.70       68  |   -0.93 2693 |   +0.24 1353 |   -7.05 2264 |  IU Indy
2207  Anthony Thompson          =  -0.70      171  |   -0.62 2376 |   -0.08 1781 |   +5.51 1081 |  Ohio St.
2208  Trevor Best               =  -0.70      257  |   -0.83 2601 |   +0.14 1498 |   +0.62 1546 |  East Carolina
2209  Matthew Hampton           =  -0.70      254  |   -0.27 1998 |   -0.44 2204 |   +0.53 1550 |  Chattanooga
2210  Amari Jedkins             =  -0.70       71  |   -0.53 2283 |   -0.17 1882 |  -10.83 2584 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Kyle Marshall             =  -0.71      117  |   -0.67 2437 |   -0.04 1732 |  -15.39 2848 |  Bucknell
2212  Colby Garland             =  -0.71      220  |   -0.55 2301 |   -0.16 1859 |   +1.49 1469 |  Georgia Tech
2213  Armonii Benjamin          =  -0.71       78  |   -0.62 2378 |   -0.09 1786 |  -26.15 3194 |  Southern U.
2214  Dusan Eric                =  -0.71       77  |   -0.84 2604 |   +0.13 1507 |  -10.75 2579 |  Manhattan
2215  Isaiah Carroll            =  -0.71       78  |   -0.61 2372 |   -0.10 1795 |   -8.18 2370 |  Penn
2216  Rickey Ballard            =  -0.71      198  |   +0.61  992 |   -1.32 2978 |   -8.75 2423 |  Queens (NC)
2217  Justin Houser             =  -0.71      134  |   -0.03 1700 |   -0.68 2472 |   -6.83 2247 |  FGCU
2218  Ben Ndour                 =  -0.71      186  |   -1.60 3093 |   +0.89  643 |  -16.16 2890 |  Florida A&M
2219  Anthony Smith lll         =  -0.71      263  |   +1.45  372 |   -2.17 3238 |   -7.63 2331 |  Winthrop
2220  Noah Amenhauser           =  -0.72      182  |   +0.64  962 |   -1.35 2997 |   -6.77 2239 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Afan Trnka                =  -0.72      204  |   -0.71 2481 |   -0.01 1683 |   -9.80 2510 |  Southern Ind.
2222  Ethan Griffin             =  -0.72      111  |   -0.86 2619 |   +0.14 1493 |  -24.09 3152 |  Alcorn
2223  DJ Shine                  =  -0.72      231  |   -0.41 2160 |   -0.32 2051 |   -8.07 2360 |  West Florida
2224  Jacob Furphy              =  -0.72       94  |   +0.09 1556 |   -0.82 2603 |   +0.22 1584 |  Boston College
2225  Abdou Yadd                =  -0.72       85  |   -0.24 1968 |   -0.48 2251 |   -8.71 2421 |  Sacred Heart
2226  Kerrington Kiel           =  -0.73      255  |   -0.05 1730 |   -0.67 2465 |   -6.52 2213 |  Troy
2227  Aidan Losiewicz           =  -0.73      104  |   -0.09 1768 |   -0.64 2430 |  -11.09 2606 |  New Haven
2228  Jack Riley                =  -0.73      278  |   -0.22 1939 |   -0.51 2281 |   -8.57 2407 |  Western Ill.
2229  Jayshayne Woodard         =  -0.73       77  |   -0.32 2052 |   -0.41 2177 |   -4.24 2003 |  East Carolina
2230  Zach Matulu               =  -0.73      218  |   +0.08 1575 |   -0.80 2591 |   -4.75 2057 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Kaiden Myers              =  -0.73       74  |   -0.34 2093 |   -0.39 2142 |   -6.01 2168 |  Rice
2232  Clayton Jewell            =  -0.73       93  |   -0.48 2236 |   -0.25 1977 |  -13.93 2786 |  Southeast Mo. St.
2233  Cbo Newton                =  -0.73      103  |   -0.22 1945 |   -0.51 2282 |   -7.28 2290 |  Tennessee Tech
2234  JoJo Wallace              =  -0.73      153  |   -0.20 1910 |   -0.53 2308 |   -2.99 1889 |  Sacred Heart
2235  EJ Ryans                  =  -0.73      221  |   +0.51 1105 |   -1.24 2938 |   +0.45 1561 |  South Dakota St.
2236  Evan Haywood              =  -0.73      210  |   +0.44 1169 |   -1.17 2891 |   -2.44 1833 |  Pepperdine
2237  Jadin Collins-Roberts     =  -0.73      240  |   -1.33 2969 |   +0.60  903 |   -3.15 1908 |  Marist
2238  Jayden Williams           =  -0.74      176  |   -0.23 1963 |   -0.50 2271 |   -4.22 2001 |  Ga. Southern
2239  Hamoudy Mashhour          =  -0.74      146  |   +0.20 1430 |   -0.94 2707 |  -17.20 2940 |  Oakland
2240  Zaxton King               =  -0.74      105  |   -1.01 2748 |   +0.27 1312 |   -4.58 2036 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Bukky Oboye               =  -0.74      139  |   +0.40 1212 |   -1.14 2879 |   +2.40 1374 |  Auburn
2242  Samuel Mbingazo           =  -0.74      100  |   -0.12 1821 |   -0.62 2405 |  -16.54 2907 |  Jacksonville
2243  Elijah Garner             =  -0.74      199  |   +0.09 1569 |   -0.83 2610 |   -9.40 2476 |  Idaho St.
2244  KJ Torbert                =  -0.74       94  |   +1.04  624 |   -1.79 3159 |   -5.02 2078 |  Bowling Green
2245  Evan Mahaffey             =  -0.74      202  |   -1.27 2926 |   +0.53  988 |   +3.15 1293 |  Akron
2246  Jalik Dunkley             =  -0.74      177  |   -0.11 1803 |   -0.63 2422 |  -12.38 2686 |  Robert Morris
2247  Trey Lewis                =  -0.74      204  |   +0.12 1518 |   -0.86 2641 |   -9.18 2458 |  Ball St.
2248  Bo Aldridge               =  -0.75      171  |   -0.00 1675 |   -0.74 2536 |  -10.11 2530 |  East Texas A&M
2249  Markus Pastorcic-Straun   =  -0.75      139  |   +0.38 1238 |   -1.13 2872 |   -3.53 1942 |  IU Indy
2250  Hassan Koureissi          =  -0.75      160  |   -1.26 2921 |   +0.51 1009 |   -0.52 1662 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Ray Cuevas                =  -0.75      195  |   -1.97 3197 |   +1.22  389 |   -4.63 2043 |  Brown
2252  Dalton Scantlebury        =  -0.75      102  |   -0.21 1918 |   -0.54 2330 |   -5.50 2128 |  Penn
2253  Trevor Roe                =  -0.75      281  |   -0.65 2418 |   -0.10 1802 |   -9.41 2478 |  Le Moyne
2254  Julius Clark              =  -0.75       87  |   -0.95 2710 |   +0.20 1399 |  -14.39 2810 |  North Ala.
2255  Jaylen Hunter-Coleman     =  -0.75       75  |   -0.24 1967 |   -0.52 2291 |   -3.54 1944 |  San Francisco
2256  Aidan Able                =  -0.75      258  |   -0.69 2463 |   -0.06 1762 |  -10.85 2587 |  UMBC
2257  Adrame Diongue            =  -0.76      112  |   -0.70 2468 |   -0.06 1757 |  -10.05 2526 |  New Mexico St.
2258  Ben Brown                 =  -0.76      126  |   -0.96 2714 |   +0.20 1392 |   -1.59 1755 |  Dartmouth
2259  Donovan Oday              =  -0.76      305  |   +0.97  695 |   -1.73 3145 |   -5.31 2105 |  Troy
2260  Jack Smiley               =  -0.76      236  |   -0.33 2077 |   -0.43 2192 |   -3.37 1930 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Anderson Diaz             =  -0.76      141  |   -0.20 1905 |   -0.56 2351 |   -1.75 1770 |  Alabama
2262  Jaylen Robinson           =  -0.76      194  |   +0.04 1629 |   -0.80 2584 |   -1.77 1772 |  Sacred Heart
2263  Cameron Ward              =  -0.76      163  |   +0.36 1273 |   -1.12 2868 |   +6.18 1028 |  Michigan St.
2264  Trevor Frank              =  -0.77       67  |   -0.90 2657 |   +0.13 1502 |  -13.70 2770 |  Portland St.
2265  Christian Gibson          =  -0.77      251  |   +0.87  785 |   -1.63 3112 |  -10.05 2527 |  Utah Tech
2266  Oliver Kullamäe           =  -0.77      116  |   +0.13 1506 |   -0.90 2675 |   -0.32 1641 |  San Jose St.
2267  Jaiden Haynes             =  -0.77      268  |   -0.54 2288 |   -0.23 1950 |   -6.08 2177 |  Youngstown St.
2268  Karon Boyd                =  -0.77      304  |   -0.63 2392 |   -0.14 1837 |   -7.18 2279 |  Mercer
2269  Antoine Almuttar          =  -0.77      200  |   -0.03 1703 |   -0.74 2530 |   -9.80 2511 |  Northwestern St.
2270  Japhet Moupadele          =  -0.77      146  |   -0.69 2454 |   -0.08 1779 |   -8.53 2404 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Noah Pagotto              =  -0.77      249  |   -0.36 2114 |   -0.41 2170 |   -7.53 2320 |  Northern Ky.
2272  Gasper Skorjanc           =  -0.77      194  |   -1.77 3144 |   +0.99  564 |   -9.49 2489 |  East Texas A&M
2273  Ousmane Ndour             =  -0.77      149  |   -0.34 2094 |   -0.43 2196 |   -3.24 1920 |  North Texas
2274  Josiah Johnson            =  -0.77      148  |   -1.04 2774 |   +0.27 1314 |   -4.87 2063 |  UC Irvine
2275  DaCory Porter             =  -0.78       69  |   +0.00 1671 |   -0.78 2565 |   -4.39 2016 |  Eastern Mich.
2276  Xavier Booker             =  -0.78      147  |   -0.10 1780 |   -0.68 2467 |   +4.35 1168 |  UCLA
2277  Marcus Whitlock           =  -0.78      200  |   +0.37 1255 |   -1.15 2884 |   -4.18 1998 |  Middle Tenn.
2278  Malik Olafioye            =  -0.78      137  |   -0.67 2441 |   -0.11 1805 |  -11.50 2636 |  Chicago St.
2279  Aleix Sempere             =  -0.78      128  |   -0.75 2521 |   -0.03 1721 |   -9.09 2453 |  West Ga.
2280  Justus McNair             =  -0.78      199  |   -0.14 1849 |   -0.64 2428 |   -1.98 1789 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  JJ Kelly                  =  -0.78      181  |   -0.43 2187 |   -0.35 2099 |   -2.16 1805 |  UTSA
2282  Aaron Womack III          =  -0.78      172  |   -0.48 2239 |   -0.31 2043 |  -15.15 2840 |  Milwaukee
2283  Colt Langdon              =  -0.78       87  |   -0.49 2252 |   -0.29 2021 |   -2.78 1864 |  Marshall
2284  Thomas Batties II         =  -0.79      288  |   -1.53 3059 |   +0.74  772 |   -9.32 2469 |  Harvard
2285  Chad Moodie               =  -0.79      215  |   -0.26 1987 |   -0.53 2315 |   -4.28 2006 |  App State
2286  Lucius Gibson-Savadel     =  -0.79      196  |   -0.92 2685 |   +0.14 1492 |  -19.97 3036 |  UMES
2287  Chase DeGraffenried       =  -0.79      139  |   -0.59 2339 |   -0.20 1917 |  -13.10 2727 |  Southern Utah
2288  Jotham Nweke              =  -0.79       97  |   -0.12 1818 |   -0.66 2452 |   +0.60 1548 |  Old Dominion
2289  Kevin Kearney             =  -0.79      129  |   -0.00 1676 |   -0.78 2574 |  -11.71 2654 |  Manhattan
2290  Kameron Tinsley           =  -0.79      243  |   +0.18 1466 |   -0.97 2739 |   -1.28 1729 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Mambourou Mara            =  -0.79      139  |   -0.30 2040 |   -0.49 2256 |   +3.18 1289 |  Houston Christian
2292  Keyon Kensie Jr.          =  -0.79       81  |   -0.20 1909 |   -0.59 2382 |   -3.81 1964 |  Nevada
2293  Cameron Love              =  -0.79       78  |   +0.19 1444 |   -0.99 2754 |   -3.63 1949 |  Kansas City
2294  Trey Patterson            =  -0.80      164  |   -0.97 2724 |   +0.18 1441 |  -11.53 2639 |  Saint Peter's
2295  Karmani Gregory           =  -0.80      237  |   -0.75 2524 |   -0.04 1748 |   -2.70 1857 |  Indiana St.
2296  Alex Harper               =  -0.80      140  |   +0.02 1645 |   -0.82 2605 |   -4.36 2012 |  Charleston So.
2297  Dayton Forsythe           =  -0.80       86  |   -0.69 2462 |   -0.11 1809 |   -0.08 1617 |  Oklahoma
2298  Deuce Drake               =  -0.80       99  |   +0.39 1228 |   -1.19 2903 |   -6.63 2225 |  Temple
2299  ND Okafor                 =  -0.80      130  |   -1.30 2948 |   +0.50 1029 |   +0.94 1517 |  Mississippi St.
2300  Matthew Zobrist           =  -0.80      133  |   -0.32 2057 |   -0.49 2253 |   -4.61 2039 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Tomas Valentiny           =  -0.81       89  |   -0.81 2576 |   -0.00 1679 |   +0.00 1610 |  Stony Brook
2302  Desmond Williams          =  -0.81       70  |   -0.07 1753 |   -0.74 2531 |   -5.31 2104 |  South Alabama
2303  Charles Barnes            =  -0.81      146  |   -0.10 1778 |   -0.72 2505 |   -7.76 2340 |  UNC Greensboro
2304  Kyle Jones                =  -0.82       66  |   -0.24 1970 |   -0.58 2366 |  -13.18 2731 |  Buffalo
2305  Julius Halaifonua         =  -0.82      217  |   -0.08 1761 |   -0.74 2534 |   +8.25  873 |  Oklahoma St.
2306  Samuel Obenjo             =  -0.82      180  |   -1.09 2809 |   +0.26 1323 |  -14.26 2800 |  Robert Morris
2307  Ryan Curry                =  -0.82      323  |   -0.30 2039 |   -0.52 2298 |   -4.29 2007 |  Army West Point
2308  Justin Payne              =  -0.82       91  |   -0.63 2390 |   -0.20 1913 |  -15.77 2868 |  Morehead St.
2309  Wyatt Triestman           =  -0.83      133  |   -1.25 2916 |   +0.43 1121 |   -7.23 2281 |  Maine
2310  Joey Hart                 =  -0.83       69  |   -0.37 2122 |   -0.46 2225 |  -17.01 2933 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Daniil Glazkov            =  -0.83       97  |   -1.15 2848 |   +0.32 1239 |   -8.31 2378 |  Vermont
2312  Evan Morton               =  -0.83      159  |   +0.09 1566 |   -0.92 2694 |  -12.86 2716 |  UMBC
2313  Ace Talbert               =  -0.83      142  |   -0.74 2507 |   -0.09 1789 |  -14.05 2789 |  Gardner-Webb
2314  Lionel Larvadain          =  -0.83      102  |   -1.24 2907 |   +0.41 1146 |  -23.86 3147 |  Southern U.
2315  Leandro Gysel             =  -0.83      207  |   -1.25 2918 |   +0.42 1128 |  -10.41 2555 |  Le Moyne
2316  Brandon Rechsteiner       =  -0.84      293  |   -0.37 2123 |   -0.47 2233 |   -6.23 2187 |  Kansas St.
2317  Jalen StClair             =  -0.84      111  |   -0.55 2302 |   -0.29 2018 |   -7.28 2288 |  Delaware St.
2318  Kaidon Rayfield           =  -0.84      130  |   -1.03 2770 |   +0.19 1412 |  -12.60 2700 |  Northern Colo.
2319  Joven Dulay               =  -0.84      103  |   +0.83  814 |   -1.67 3128 |  -11.83 2659 |  Idaho St.
2320  Tarik Fadel Mula          =  -0.84       74  |   -0.94 2698 |   +0.09 1559 |   -7.12 2270 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Davis Molnar              =  -0.84       70  |   -1.72 3132 |   +0.88  655 |   -2.33 1825 |  Furman
2322  Jeremiah Evans            =  -0.85       78  |   -0.91 2662 |   +0.06 1601 |  -16.35 2897 |  Louisiana
2323  Andrew Alia               =  -0.85      235  |   +0.19 1452 |   -1.04 2793 |   -3.15 1909 |  Drake
2324  Brennan Miller            =  -0.85      193  |   -0.11 1798 |   -0.74 2535 |   -9.32 2471 |  SIUE
2325  Cheick Sylla              =  -0.85       75  |   -0.49 2255 |   -0.36 2112 |   -4.27 2005 |  Massachusetts
2326  Mason Watkins             =  -0.86      222  |   -1.75 3140 |   +0.90  636 |  -10.60 2574 |  North Florida
2327  Justas Stonkus            =  -0.86      231  |   -0.28 2013 |   -0.59 2376 |   -3.82 1966 |  California Baptist
2328  Carey Booth               =  -0.87      265  |   +0.33 1299 |   -1.20 2906 |   -0.75 1682 |  Colorado St.
2329  Kilian Brockhoff          =  -0.87      105  |   -0.71 2473 |   -0.16 1868 |   -5.36 2110 |  Eastern Mich.
2330  Bencao Vungo              =  -0.87      277  |   -0.57 2320 |   -0.30 2034 |  -18.35 2979 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Duor Duor                 =  -0.87      127  |   -0.96 2715 |   +0.09 1563 |  -11.64 2648 |  N.C. Central
2332  Max Garcia-Plata          =  -0.87       95  |   -0.62 2377 |   -0.25 1976 |  -18.04 2967 |  UIW
2333  Melvin Bell Jr.           =  -0.87      259  |   +0.35 1278 |   -1.23 2925 |   -7.38 2301 |  North Dakota St.
2334  Mykolaus Ivanauskas       =  -0.87      112  |   -0.47 2231 |   -0.40 2165 |   -2.21 1809 |  NIU
2335  Ross Candelino            =  -0.88      266  |   +0.56 1045 |   -1.44 3038 |   -5.06 2081 |  Fresno St.
2336  Augusto Cassia            =  -0.88      202  |   -1.84 3165 |   +0.96  582 |   +1.96 1416 |  UTEP
2337  Jamar Livingston          =  -0.88      104  |   -1.11 2828 |   +0.23 1359 |  -10.40 2552 |  Youngstown St.
2338  Arterio Morris            =  -0.88      126  |   -0.92 2671 |   +0.03 1634 |  -15.52 2854 |  Tennessee St.
2339  Cameron Hiatt             =  -0.88      177  |   -0.04 1713 |   -0.84 2624 |   -7.13 2271 |  Dartmouth
2340  Babacar Sane              =  -0.88       99  |   -0.23 1955 |   -0.66 2447 |   +4.16 1185 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Zion Sensley              =  -0.88      285  |   -0.29 2024 |   -0.59 2384 |   +0.96 1514 |  LMU (CA)
2342  Felipe Patino             =  -0.89      166  |   -1.05 2776 |   +0.16 1463 |  -11.76 2656 |  Stonehill
2343  Mason Fuentes             =  -0.89       74  |   -0.76 2539 |   -0.13 1825 |  -24.39 3156 |  Stetson
2344  Colby Duggan              =  -0.89      174  |   -0.87 2631 |   -0.02 1702 |   +4.14 1187 |  Boston College
2345  Bryan Ndjonga             =  -0.89      192  |   -0.68 2447 |   -0.21 1923 |   +0.81 1530 |  Stony Brook
2346  Leopold Levillain         =  -0.89       67  |   -0.82 2586 |   -0.07 1772 |  -13.24 2733 |  New Mexico St.
2347  Ebenezer Ogoh             =  -0.90       72  |   -0.28 2015 |   -0.62 2412 |  -21.78 3092 |  UMES
2348  Jaylin Craine             =  -0.90       85  |   -1.31 2957 |   +0.41 1139 |  -26.76 3201 |  Alcorn
2349  Jayden Hastings           =  -0.90       72  |   -0.74 2510 |   -0.16 1869 |   -1.14 1718 |  Cincinnati
2350  Zyree Collins             =  -0.90      255  |   -1.02 2756 |   +0.11 1529 |   -9.40 2474 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Thomas Ndong              =  -0.90       92  |   -0.38 2138 |   -0.52 2297 |   +1.88 1424 |  Saint Mary's (CA)
2352  Jaiun Simon               =  -0.90       96  |   -0.89 2642 |   -0.02 1701 |   +0.44 1563 |  Dayton
2353  Derek Edmond              =  -0.90      260  |   -1.00 2746 |   +0.10 1550 |   -6.62 2223 |  USC Upstate
2354  Darius Lopes              =  -0.91      253  |   -0.94 2704 |   +0.04 1627 |   -6.31 2196 |  Maine
2355  Cristian Sanon            =  -0.91      168  |   -0.73 2494 |   -0.18 1887 |  -11.47 2633 |  N.C. Central
2356  Samu Adler                =  -0.91      166  |   -1.98 3201 |   +1.07  492 |   +4.35 1170 |  Butler
2357  Nicholas Errica           =  -0.91       72  |   -0.69 2461 |   -0.22 1937 |  -11.58 2643 |  Charleston So.
2358  Riley Massey              =  -0.91      271  |   -0.12 1820 |   -0.79 2577 |   -7.36 2298 |  North Dakota St.
2359  Corey Caulker             =  -0.92      197  |   -0.70 2467 |   -0.22 1942 |   -2.03 1795 |  FIU
2360  Amani Lyles               =  -0.92       95  |   -0.70 2471 |   -0.22 1932 |   +2.09 1408 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Veniamin Abosi            =  -0.92      150  |   -1.84 3166 |   +0.91  621 |   -1.61 1758 |  UC Davis
2362  T.J. Caldwell             =  -0.93      193  |   +0.47 1137 |   -1.39 3017 |   -1.12 1715 |  UAB
2363  Rashawn Inglemon          =  -0.93      284  |   +1.12  571 |   -2.04 3219 |   -3.14 1905 |  Campbell
2364  Dom Aekins                =  -0.93      228  |   -0.53 2280 |   -0.40 2159 |   -6.63 2226 |  Youngstown St.
2365  Brandon McCreesh          =  -0.93      235  |   -1.10 2817 |   +0.17 1456 |  -13.63 2765 |  UIW
2366  Chace Watley              =  -0.93      313  |   -0.04 1717 |   -0.89 2667 |   -7.36 2299 |  Wofford
2367  Treysen Eaglestaff        =  -0.93      172  |   +0.52 1096 |   -1.45 3040 |   -6.07 2175 |  UC San Diego
2368  Ethan Sage                =  -0.94      153  |   +0.04 1622 |   -0.98 2744 |   -3.53 1943 |  Belmont
2369  Ebo Wilson                =  -0.94       70  |   -0.72 2488 |   -0.22 1941 |  -23.00 3133 |  Jackson St.
2370  Jacob Huggins             =  -0.94      143  |   -0.03 1701 |   -0.91 2689 |   -4.02 1983 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Isaiah Rogers             =  -0.94      129  |   -0.75 2527 |   -0.19 1897 |   +2.78 1331 |  Stanford
2372  Teshaun Steele            =  -0.94      275  |   -1.36 2984 |   +0.42 1126 |   -7.45 2311 |  New Haven
2373  Martin Minarovjech        =  -0.94       66  |   -0.27 2004 |   -0.67 2457 |   -5.71 2148 |  Lamar University
2374  Will Davies               =  -0.94      300  |   +1.07  602 |   -2.02 3216 |   -3.64 1951 |  Vermont
2375  Azmar Abdullah            =  -0.95      237  |   -0.81 2583 |   -0.13 1830 |   -1.83 1777 |  Boston U.
2376  Jordan Brathwaite         =  -0.95      266  |   -0.81 2574 |   -0.14 1841 |   -8.40 2389 |  Yale
2377  Josiah Davis              =  -0.95      225  |   -0.88 2639 |   -0.07 1769 |   -5.15 2089 |  CSUN
2378  Xavier Shegog             =  -0.95       76  |   -1.38 2992 |   +0.43 1117 |  -17.20 2938 |  West Ga.
2379  Tyler Thompson            =  -0.95      169  |   -0.92 2680 |   -0.03 1715 |  -11.20 2617 |  Montana
2380  Nas Hart                  =  -0.95      191  |   -0.75 2526 |   -0.20 1912 |   -4.61 2038 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Marcus Banks              =  -0.95      233  |   -0.12 1808 |   -0.83 2619 |   -6.60 2221 |  The Citadel
2382  Davis Kern                =  -0.95      191  |   -0.20 1915 |   -0.75 2542 |   -0.47 1660 |  South Dakota St.
2383  Regimantas Ciunys         =  -0.95       70  |   -0.79 2557 |   -0.16 1864 |  -21.28 3076 |  UMBC
2384  Mike White                =  -0.95      137  |   -0.14 1848 |   -0.81 2597 |  -18.72 2998 |  ULM
2385  Victor Yimga Moukouri     =  -0.95      124  |   -0.27 1996 |   -0.69 2478 |   -8.49 2397 |  Abilene Christian
2386  Kyler D'Augustino         =  -0.95      109  |   -1.23 2901 |   +0.27 1307 |   -4.01 1981 |  Ohio
2387  AJ Dixon                  =  -0.95       69  |   -0.65 2423 |   -0.30 2036 |  -10.44 2558 |  Utah Valley
2388  Caden Diggs               =  -0.96      107  |   +0.25 1374 |   -1.20 2911 |  -10.88 2592 |  Troy
2389  Logan Rodriguez           =  -0.96       67  |   -1.91 3185 |   +0.95  587 |  -14.05 2790 |  Marist
2390  Tom Beattie               =  -0.96      156  |   +0.57 1033 |   -1.53 3073 |   -5.29 2102 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Julius King, Jr.          =  -0.96       70  |   -0.10 1781 |   -0.86 2640 |  -14.38 2809 |  West Florida
2392  Ethan Greenberg           =  -0.96      135  |   +0.38 1236 |   -1.35 2994 |   -8.33 2384 |  Air Force
2393  Tamaje Izuagbe            =  -0.97      123  |   +0.12 1515 |   -1.09 2835 |   -2.95 1887 |  Purdue Fort Wayne
2394  Ismail Habib              =  -0.97      239  |   -0.60 2357 |   -0.37 2128 |  -11.75 2655 |  UIW
2395  Clem Edomwonyin           =  -0.97      125  |   -0.50 2262 |   -0.47 2231 |   -8.30 2376 |  Drexel
2396  Izaiah Day                =  -0.97      101  |   +0.74  874 |   -1.71 3143 |  -16.83 2920 |  Morehead St.
2397  Etienne Strothers         =  -0.97      157  |   -0.93 2695 |   -0.04 1739 |  -13.47 2752 |  Hampton
2398  Mac Wrecke                =  -0.98       81  |   -1.85 3171 |   +0.88  653 |  -15.99 2881 |  Green Bay
2399  Peyton Heiss              =  -0.98      190  |   -1.03 2765 |   +0.05 1615 |   -2.32 1822 |  IU Indy
2400  Eli DeLaurier             =  -0.98      130  |   -0.04 1720 |   -0.94 2706 |   -3.69 1958 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Andrew Hilman             =  -0.98      209  |   -0.30 2034 |   -0.68 2473 |   +0.32 1578 |  San Francisco
2402  Assane Mbaye              =  -0.98      107  |   -1.18 2874 |   +0.20 1406 |  -19.76 3026 |  Florida A&M
2403  Josh Smith                =  -0.98      120  |   -0.46 2220 |   -0.52 2301 |   -2.43 1832 |  Duquesne
2404  Jaevian Alston            =  -0.98       81  |   -0.66 2426 |   -0.32 2061 |  -15.76 2867 |  Coastal Carolina
2405  Akbar Waheed III          =  -0.98       74  |   -1.21 2897 |   +0.23 1362 |   -2.70 1858 |  St. Bonaventure
2406  Elijah Hayeems            =  -0.98       86  |   -1.30 2951 |   +0.32 1240 |   -7.16 2276 |  Bryant
2407  Junior Sileu              =  -0.98       78  |   -1.20 2889 |   +0.22 1374 |  -16.99 2929 |  Nicholls
2408  Isaiah Brown              =  -0.99       90  |   +0.11 1532 |   -1.10 2847 |  -16.53 2906 |  North Florida
2409  Da'Mori Lytch             =  -0.99      150  |   +0.10 1545 |   -1.09 2839 |   -6.10 2180 |  App State
2410  Adrian Petkovic           =  -0.99       80  |   -1.10 2823 |   +0.11 1532 |   -8.48 2395 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Louis Bond                =  -0.99      300  |   +0.56 1054 |   -1.55 3078 |   -3.97 1977 |  Northeastern
2412  Davee Flowers             =  -1.00      144  |   +0.03 1633 |   -1.03 2785 |  -13.50 2753 |  Western Ill.
2413  Davis Bynum               =  -1.00      113  |   -0.61 2363 |   -0.39 2146 |  -22.38 3113 |  Prairie View
2414  Makhai Valentine          =  -1.01      186  |   -0.87 2633 |   -0.13 1832 |   +5.17 1108 |  George Mason
2415  Isaiah Kerr               =  -1.01       73  |   +0.03 1632 |   -1.04 2797 |  -11.53 2638 |  Hawaii
2416  Abdoulaye Fall            =  -1.01      185  |   -1.81 3156 |   +0.80  726 |   -7.32 2293 |  UAlbany
2417  Tarris Bouie              =  -1.01      100  |   -0.77 2540 |   -0.24 1962 |   -2.02 1794 |  Alabama
2418  EJ Mosley                 =  -1.01      188  |   -0.15 1857 |   -0.86 2637 |   -2.23 1812 |  Purdue Fort Wayne
2419  Kellen Hampton            =  -1.01       81  |   -0.47 2230 |   -0.54 2331 |   -7.34 2294 |  Hawaii
2420  Uchenna Amene             =  -1.01       79  |   -0.76 2530 |   -0.26 1983 |  -11.33 2623 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Daylon Dickerson          =  -1.02      174  |   -0.40 2152 |   -0.62 2411 |  -10.17 2536 |  West Florida
2422  Caleb Walker              =  -1.02      266  |   +0.47 1132 |   -1.49 3056 |   -5.20 2093 |  Air Force
2423  JR Jacobs                 =  -1.02      241  |   -0.82 2584 |   -0.20 1919 |   -9.46 2483 |  FDU
2424  Keyshawn Mitchell         =  -1.02      235  |   -0.92 2672 |   -0.11 1807 |   -5.29 2101 |  Iona
2425  Darius Kane               =  -1.02      155  |   -0.09 1774 |   -0.93 2705 |  -13.51 2755 |  N.C. Central
2426  Jaquan Johnson            =  -1.03      149  |   -0.41 2167 |   -0.61 2404 |   +2.71 1337 |  Iowa St.
2427  Taison Chatman            =  -1.03      176  |   -0.64 2401 |   -0.40 2152 |   -2.52 1843 |  Utah
2428  Ian Smikle                =  -1.03      116  |   +0.08 1577 |   -1.11 2855 |  -12.27 2680 |  UNI
2429  Max Iversen               =  -1.03      306  |   +0.80  835 |   -1.83 3171 |   -7.28 2289 |  North Dakota St.
2430  DJ Daniel                 =  -1.03       91  |   -0.48 2241 |   -0.56 2345 |  -14.94 2829 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Jaylen Jones              =  -1.04      162  |   +0.33 1304 |   -1.36 3002 |  -14.38 2807 |  Bethune-Cookman
2432  Taj Glover                =  -1.04       69  |   -0.84 2607 |   -0.20 1910 |  -15.02 2831 |  Sacramento St.
2433  Jalen Haynes              =  -1.04      117  |   -0.78 2552 |   -0.25 1979 |   -2.83 1870 |  Dayton
2434  Ryan Bewley               =  -1.04      125  |   -0.71 2477 |   -0.33 2068 |  -14.36 2805 |  LIU
2435  Cameron Williams          =  -1.04      110  |   -0.01 1688 |   -1.03 2783 |   -8.94 2441 |  Kent St.
2436  Peyton White              =  -1.04      172  |   -0.20 1901 |   -0.84 2625 |   +1.21 1494 |  Nevada
2437  Noah Otshudi              =  -1.04      307  |   -1.10 2819 |   +0.06 1605 |   +0.39 1570 |  Marshall
2438  Jordan Cain               =  -1.04       95  |   -1.41 3008 |   +0.37 1190 |  -11.13 2610 |  Western Ill.
2439  Jeremiah Kwarteng         =  -1.04      162  |   -1.06 2786 |   +0.02 1654 |   -7.87 2348 |  Morgan St.
2440  Lenni Kunzewitsch         =  -1.04      150  |   +1.09  592 |   -2.13 3236 |   -3.79 1963 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Jalen Kampen              =  -1.05      173  |   -0.04 1711 |   -1.01 2772 |   -8.60 2412 |  Central Mich.
2442  Tyler Mrus                =  -1.05      231  |   +0.01 1659 |   -1.05 2811 |   -6.74 2238 |  The Citadel
2443  U-Mier Graham             =  -1.05      251  |   -0.81 2575 |   -0.24 1961 |   -6.37 2199 |  UAlbany
2444  Makai Kvamme              =  -1.05      292  |   +0.09 1565 |   -1.14 2876 |   -8.64 2416 |  Western Ill.
2445  Grant Chamberlain         =  -1.05       74  |   -0.09 1767 |   -0.96 2731 |  -24.67 3164 |  ULM
2446  Easton Reagan             =  -1.05      189  |   -1.64 3101 |   +0.59  915 |   -4.42 2020 |  UC Riverside
2447  Brandon Arnold            =  -1.05      113  |   -1.21 2896 |   +0.16 1467 |   -8.54 2405 |  Marist
2448  Bennett Basich            =  -1.05      146  |   -1.20 2883 |   +0.14 1483 |   -3.84 1968 |  NIU
2449  Dionjahe Thomas           =  -1.05       97  |   -0.68 2445 |   -0.37 2132 |  -14.30 2804 |  Northwestern St.
2450  Jace Posey                =  -1.05      214  |   +0.48 1127 |   -1.54 3076 |   -5.85 2161 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Frank Oguche              =  -1.05      158  |   -0.02 1692 |   -1.03 2787 |   -2.32 1823 |  Charlotte
2452  Cameron Wallace           =  -1.06      218  |   -0.13 1823 |   -0.93 2703 |   -5.62 2140 |  Southern Miss.
2453  William Kassi             =  -1.06      119  |   +0.44 1168 |   -1.50 3062 |  -20.39 3046 |  Oakland
2454  AJ Patterson              =  -1.06      115  |   -0.42 2174 |   -0.64 2429 |  -10.21 2540 |  Air Force
2455  BB.WASHINGTON             =  -1.06       85  |   +0.38 1248 |   -1.43 3033 |   -9.56 2494 |  FGCU
2456  Casmir Chavis             =  -1.06      241  |   -1.44 3020 |   +0.38 1174 |   -2.18 1806 |  North Texas
2457  Jahki Howard              =  -1.06      178  |   +0.70  911 |   -1.76 3154 |   -9.22 2461 |  LIU
2458  Ashton Walker             =  -1.06      228  |   -1.10 2822 |   +0.04 1625 |  -13.88 2781 |  Monmouth
2459  Zion Wilburn              =  -1.06       73  |   -0.33 2073 |   -0.74 2529 |   -4.94 2069 |  Georgia St.
2460  Clayton Everett, Jr       =  -1.06       73  |   -0.62 2375 |   -0.45 2212 |  -14.29 2803 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Jake Blackburn            =  -1.06      108  |   -0.61 2371 |   -0.45 2217 |   -6.73 2236 |  Binghamton
2462  Ore Odutayo               =  -1.07      260  |   -0.64 2404 |   -0.43 2191 |   -4.17 1996 |  Iona
2463  Hunter Te Ratana          =  -1.07      156  |   -1.07 2792 |   +0.00 1674 |  -16.94 2925 |  Mercyhurst
2464  Lance Carr                =  -1.07      202  |   -1.39 2995 |   +0.32 1251 |  -18.37 2980 |  ULM
2465  Latif Diouf               =  -1.07      168  |   -0.04 1708 |   -1.03 2788 |   -6.71 2235 |  Kent St.
2466  Dayan Nessah              =  -1.07      172  |   -1.01 2751 |   -0.06 1766 |   -2.06 1799 |  Loyola Chicago
2467  Sebastian Hartmann        =  -1.07      166  |   -0.44 2190 |   -0.64 2425 |   -4.56 2033 |  Kansas City
2468  Kam Sanders               =  -1.07      275  |   +0.72  898 |   -1.79 3160 |   -5.48 2126 |  Air Force
2469  Manasseh Stackhouse       =  -1.07      186  |   +0.36 1265 |   -1.44 3034 |   -3.10 1901 |  IU Indy
2470  Elijah Perkins            =  -1.07      114  |   -1.19 2882 |   +0.12 1519 |  -12.56 2697 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Courtney Wallace          =  -1.08      237  |   -0.88 2640 |   -0.19 1901 |   -6.97 2259 |  Yale
2472  Bryson Cokley             =  -1.08      218  |   +0.05 1604 |   -1.13 2874 |   -7.51 2317 |  Elon
2473  Gio Sanford               =  -1.08      146  |   -1.27 2924 |   +0.19 1414 |  -13.68 2769 |  Southeastern La.
2474  Tyler McKinley            =  -1.08      100  |   -1.02 2760 |   -0.06 1759 |   -3.15 1910 |  Charlotte
2475  Yaniel Rivera             =  -1.08      209  |   -1.54 3063 |   +0.46 1072 |   -7.47 2312 |  Abilene Christian
2476  Josh Scott                =  -1.08      182  |   -0.75 2528 |   -0.33 2063 |  -11.88 2663 |  Lipscomb
2477  Mason Nicholson           =  -1.08      101  |   -0.20 1907 |   -0.88 2656 |   -5.40 2117 |  Georgia St.
2478  Malachi Brown             =  -1.08      186  |   -0.84 2608 |   -0.24 1957 |   -8.00 2357 |  Western Caro.
2479  Nedas Cholevinskas        =  -1.08       79  |   -0.59 2341 |   -0.49 2262 |  -11.87 2661 |  Quinnipiac
2480  Kevin de Kovachich        =  -1.08       82  |   -1.10 2821 |   +0.02 1649 |   -8.78 2425 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Trevor Manhertz           =  -1.08      116  |   -0.17 1880 |   -0.91 2691 |   +6.72  984 |  Indiana
2482  Aiden Derkack             =  -1.08      296  |   -0.63 2396 |   -0.45 2218 |   +1.80 1436 |  Dayton
2483  Malik Johnson             =  -1.09       67  |   -0.12 1822 |   -0.96 2733 |  -17.82 2958 |  Idaho St.
2484  Sean Stewart              =  -1.09       83  |   -0.36 2119 |   -0.73 2520 |   -2.90 1880 |  Oregon
2485  Cameron Brown             =  -1.10      104  |   -0.32 2062 |   -0.77 2561 |  -13.42 2749 |  Little Rock
2486  Collin Kuhl               =  -1.10      193  |   +0.70  910 |   -1.79 3162 |  -21.81 3096 |  Stetson
2487  Belal El Shakery          =  -1.10      107  |   +0.14 1500 |   -1.23 2930 |  -21.15 3070 |  Oakland
2488  Alex Kazanecki            =  -1.10       99  |   -0.59 2343 |   -0.51 2280 |   -7.71 2337 |  Delaware
2489  SIMMMARTEN.SAADI          =  -1.10       93  |   +0.12 1521 |   -1.22 2919 |  -17.86 2960 |  Central Ark.
2490  Samuele Miccoli           =  -1.10      270  |   -0.71 2483 |   -0.39 2143 |   -7.27 2287 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Liam Koelsch              =  -1.10      111  |   -0.10 1786 |   -1.00 2760 |   -9.54 2492 |  Northeastern
2492  Mihailo Stijovic          =  -1.10       88  |   -1.47 3034 |   +0.37 1185 |  -21.83 3097 |  Florida A&M
2493  Leo Beath                 =  -1.10      211  |   +0.01 1656 |   -1.11 2861 |   -5.14 2087 |  UC San Diego
2494  Shia Francis              =  -1.10       79  |   +0.14 1491 |   -1.25 2941 |  -30.24 3233 |  Eastern Ill.
2495  Kam Martin                =  -1.10      214  |   -0.76 2536 |   -0.35 2096 |   -9.57 2495 |  Denver
2496  MJ Russell                =  -1.11      145  |   -0.68 2448 |   -0.42 2187 |   -4.74 2055 |  SFA
2497  Naas Cunningham           =  -1.11      222  |   -0.54 2290 |   -0.57 2354 |   -6.61 2222 |  Jacksonville St.
2498  Jacob Hudson              =  -1.11       76  |   -1.35 2976 |   +0.24 1350 |  -28.56 3223 |  Gardner-Webb
2499  Cooper Kesler             =  -1.11      294  |   -0.56 2313 |   -0.55 2341 |   -5.43 2120 |  Lafayette
2500  JT Rock                   =  -1.11       78  |   -0.49 2254 |   -0.62 2413 |  -13.72 2772 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  K'Jei Parker              =  -1.11      132  |   -1.81 3159 |   +0.70  817 |   -8.43 2391 |  Ball St.
2502  Alex Montes               =  -1.11       87  |   -1.01 2754 |   -0.10 1801 |  -16.99 2930 |  Florida A&M
2503  Kai McGrew                =  -1.12       78  |   -0.90 2652 |   -0.22 1939 |  -13.93 2785 |  Ball St.
2504  Makhi Myles               =  -1.12      126  |   +0.99  680 |   -2.10 3227 |  -22.82 3129 |  Stetson
2505  Grant Gondrezick II       =  -1.12       68  |   -0.13 1831 |   -0.99 2753 |  -14.54 2815 |  Jacksonville St.
2506  Mohamed Diakite           =  -1.12      221  |   +0.07 1592 |   -1.19 2899 |  -10.31 2546 |  East Texas A&M
2507  Sam Donald                =  -1.12      327  |   +0.43 1179 |   -1.55 3080 |   -8.86 2434 |  Bellarmine
2508  Akira Jacobs              =  -1.12      191  |   +0.10 1550 |   -1.22 2923 |   -0.12 1622 |  Fordham
2509  Ralfs Rudusans            =  -1.12      107  |   -1.09 2810 |   -0.04 1730 |   -8.61 2414 |  Lehigh
2510  Shamiere Green            =  -1.13      234  |   -1.32 2961 |   +0.19 1417 |   -8.37 2388 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Cam Gillus                =  -1.13      276  |   -1.64 3104 |   +0.52 1004 |   -2.31 1821 |  Howard
2512  Lucas Lueth               =  -1.13      237  |   -0.48 2243 |   -0.65 2440 |   -3.68 1955 |  Penn
2513  Aidan Braccia             =  -1.13       95  |   -0.50 2260 |   -0.63 2420 |   -4.40 2017 |  San Francisco
2514  Gavin Edwards             =  -1.13       76  |   -0.37 2129 |   -0.76 2548 |  -24.91 3170 |  Wagner
2515  All Wright                =  -1.13      265  |   -0.20 1911 |   -0.93 2704 |   +0.23 1582 |  LMU (CA)
2516  Ahmad Henderson II        =  -1.14      155  |   -1.51 3051 |   +0.38 1178 |   -0.78 1686 |  UIC
2517  Brady Shoulders           =  -1.14      277  |   +0.01 1658 |   -1.14 2881 |   -9.33 2472 |  Mercer
2518  Will Fowler               =  -1.14      142  |   -1.38 2989 |   +0.24 1344 |  -12.67 2702 |  Canisius
2519  Leo Ricketts              =  -1.14      191  |   -0.58 2335 |   -0.56 2346 |  -15.04 2832 |  Loyola Maryland
2520  Trey Moss                 =  -1.14      168  |   +0.10 1552 |   -1.24 2936 |   -5.97 2166 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Tucker Anderson           =  -1.15      112  |   -0.74 2512 |   -0.40 2162 |  -13.98 2788 |  Central Ark.
2522  Gage Howard               =  -1.15      123  |   -0.80 2565 |   -0.35 2100 |  -15.68 2861 |  Loyola Maryland
2523  Alessio Calamita          =  -1.15      112  |   -0.75 2520 |   -0.40 2158 |   -7.51 2316 |  Indiana St.
2524  Will Shortt               =  -1.15      144  |   -0.79 2558 |   -0.36 2109 |  -12.76 2711 |  Northern Ky.
2525  DaJohn Craig              =  -1.15      109  |   -1.46 3028 |   +0.31 1257 |  -13.39 2744 |  Coastal Carolina
2526  Carson Schwieger          =  -1.15      158  |   -0.80 2567 |   -0.35 2101 |   -2.81 1869 |  Tulane
2527  Jaylen Peterson           =  -1.15      226  |   -0.11 1791 |   -1.04 2801 |  -12.41 2690 |  Presbyterian
2528  Finley Sheridan           =  -1.15       66  |   -1.49 3041 |   +0.34 1218 |  -25.75 3185 |  Stetson
2529  Caleb Zhu                 =  -1.15      132  |   -1.14 2846 |   -0.01 1690 |   -8.94 2440 |  Elon
2530  Jeremiah Hammond          =  -1.15      168  |   +0.23 1397 |   -1.38 3014 |  -11.66 2649 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Jayden Wright             =  -1.15      178  |   -0.45 2211 |   -0.70 2487 |  -20.41 3048 |  Eastern Ill.
2532  Ziyade Ndancky            =  -1.16      186  |   -0.66 2425 |   -0.50 2273 |  -18.08 2970 |  ULM
2533  Abdou Khadre Kébé         =  -1.16      259  |   -0.74 2515 |   -0.41 2176 |   -9.28 2467 |  Mount St. Mary's
2534  Mason Blackwood           =  -1.16      103  |   -0.64 2410 |   -0.51 2289 |   -3.47 1939 |  St. Bonaventure
2535  Semaj Carter              =  -1.16       74  |   -0.64 2408 |   -0.52 2292 |  -17.87 2961 |  Montana
2536  Phoenix Gill              =  -1.16      180  |   -1.40 3003 |   +0.24 1345 |   -6.69 2233 |  Northwestern
2537  Spence Sims               =  -1.16      279  |   +0.27 1357 |   -1.43 3032 |   -6.37 2201 |  Winthrop
2538  Fidel Rotta               =  -1.16      203  |   -0.37 2127 |   -0.79 2581 |   -9.07 2452 |  Niagara
2539  Bobby Crawford Jr         =  -1.16      150  |   -0.36 2112 |   -0.80 2587 |   -6.62 2224 |  UTRGV
2540  Ras Elijah Godbolt        =  -1.17      121  |   -1.18 2872 |   +0.01 1665 |  -14.19 2796 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Ben Tweedy                =  -1.17      163  |   -1.02 2759 |   -0.15 1851 |  -12.52 2695 |  Manhattan
2542  Dylan Godfrey             =  -1.17      224  |   -0.25 1977 |   -0.92 2696 |   -4.55 2032 |  Binghamton
2543  Samuel Shoptaw            =  -1.17      125  |   -0.61 2368 |   -0.56 2348 |   -4.76 2059 |  South Alabama
2544  Narit Chotikavanic        =  -1.17      172  |   -0.50 2258 |   -0.67 2463 |   -2.80 1867 |  SFA
2545  Danny Young               =  -1.17      181  |   -1.02 2761 |   -0.15 1852 |   -9.32 2470 |  New Haven
2546  Dre Kindell               =  -1.17      277  |   +0.23 1396 |   -1.40 3021 |   -2.86 1876 |  Drake
2547  Jordan Gabriel            =  -1.17      183  |   -0.78 2551 |   -0.39 2147 |   -5.24 2095 |  Marist
2548  Carmelo Adkins            =  -1.17      270  |   -0.69 2452 |   -0.49 2252 |   -3.11 1903 |  Rice
2549  Chris Lockett Jr.         =  -1.18      288  |   +0.12 1519 |   -1.29 2967 |   -5.25 2096 |  Jacksonville St.
2550  Sentinel Moore            =  -1.18      161  |   -0.37 2120 |   -0.81 2598 |   -6.43 2203 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Taj Walters               =  -1.18      130  |   -0.13 1832 |   -1.05 2802 |  -11.32 2622 |  Little Rock
2552  Tameron Ferguson          =  -1.18      269  |   -0.17 1882 |   -1.01 2773 |   +3.47 1255 |  Arkansas St.
2553  Nasir Whitlock            =  -1.19      180  |   -0.85 2611 |   -0.34 2084 |   +2.20 1392 |  Georgia Tech
2554  Griffin Barrouk           =  -1.19      216  |   +1.32  442 |   -2.51 3269 |   -5.06 2082 |  Sacred Heart
2555  Gregory Lawson            =  -1.19       81  |   -1.20 2886 |   +0.01 1663 |   -8.72 2422 |  Eastern Mich.
2556  Kellen Robinson           =  -1.19      104  |   -0.92 2688 |   -0.26 1995 |  -12.70 2703 |  Lindenwood
2557  Jack Collins              =  -1.19      261  |   -1.55 3074 |   +0.36 1195 |  -13.78 2773 |  Monmouth
2558  Isaac Ondekane            =  -1.19      162  |   +0.36 1270 |   -1.55 3079 |  -11.92 2668 |  Omaha
2559  Drew Haffner              =  -1.19      119  |   -0.23 1951 |   -0.96 2734 |   -9.75 2505 |  Abilene Christian
2560  Arop Arop                 =  -1.19       66  |   -0.21 1920 |   -0.99 2751 |  -17.92 2963 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  TJ.COPE                   =  -1.20      146  |   -0.59 2346 |   -0.61 2401 |   -8.09 2362 |  Tarleton St.
2562  Christian Winborne        =  -1.20      181  |   -0.41 2161 |   -0.79 2579 |   -8.59 2410 |  Nicholls
2563  Rich Barron               =  -1.20      119  |   -1.31 2953 |   +0.11 1538 |  -11.04 2600 |  Toledo
2564  Seth Hubbard              =  -1.21      186  |   -0.61 2364 |   -0.60 2388 |  -13.96 2787 |  Hampton
2565  Maurice Vassel            =  -1.21       82  |   -0.80 2566 |   -0.41 2169 |  -19.39 3017 |  N.C. Central
2566  Maguire Mitchell          =  -1.21      230  |   -1.47 3035 |   +0.27 1320 |   -4.17 1997 |  Indiana St.
2567  Nathan Kirk               =  -1.21      111  |   -0.10 1787 |   -1.10 2852 |   -6.87 2251 |  Iona
2568  Julian Greer              =  -1.21       74  |   -0.56 2310 |   -0.65 2443 |  -32.43 3249 |  Southern U.
2569  Cam McDaniels             =  -1.21      185  |   -0.16 1861 |   -1.05 2810 |   +2.57 1350 |  UTEP
2570  Brandon Stores Jr.        =  -1.21      229  |   -0.80 2568 |   -0.41 2172 |  -12.26 2679 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Dalen Davis               =  -1.21      133  |   -0.91 2661 |   -0.31 2042 |   -6.03 2171 |  Princeton
2572  Noah Shelby               =  -1.21      218  |   -0.20 1906 |   -1.01 2776 |   -3.23 1917 |  UT Arlington
2573  Darius Livingston         =  -1.21      257  |   -0.99 2734 |   -0.23 1947 |  -13.51 2754 |  Robert Morris
2574  Chris Walker              =  -1.21      243  |   -1.47 3032 |   +0.25 1329 |  -15.93 2878 |  Norfolk St.
2575  Cam Lowe                  =  -1.22      239  |   +1.29  467 |   -2.51 3268 |  -10.29 2544 |  Wofford
2576  Isaiah Alexander          =  -1.22      195  |   -0.73 2503 |   -0.48 2250 |   -8.82 2432 |  West Florida
2577  DeVontes Cobbs            =  -1.22       80  |   -0.26 1991 |   -0.96 2728 |   -7.44 2308 |  Alabama A&M
2578  Darnez Slater             =  -1.22      100  |   -1.78 3148 |   +0.56  955 |  -11.54 2640 |  Montana St.
2579  Jalyke Gaines-Wyatt       =  -1.22      335  |   +0.01 1661 |   -1.23 2926 |   -5.56 2132 |  Southern Miss.
2580  RJ Taylor                 =  -1.22      221  |   -0.01 1679 |   -1.22 2920 |  -17.70 2953 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Gavin Griffiths           =  -1.22      228  |   -0.33 2074 |   -0.89 2673 |   -4.71 2051 |  Temple
2582  Isaiah Campbell-Finch     =  -1.22      119  |   -0.27 2008 |   -0.95 2717 |   -7.69 2335 |  Samford
2583  Aleksander Pachucki       =  -1.23      331  |   +0.07 1582 |   -1.30 2969 |  -14.88 2826 |  Bucknell
2584  Meechie White             =  -1.23      111  |   -0.85 2609 |   -0.38 2139 |   -7.55 2324 |  Indiana St.
2585  Diego Roman               =  -1.23      182  |   -0.86 2626 |   -0.37 2127 |   -3.57 1945 |  South Alabama
2586  Jean Paul Ndong           =  -1.23      107  |   -1.08 2803 |   -0.15 1849 |  -15.28 2844 |  UMBC
2587  Austin Goode              =  -1.23      140  |   -0.92 2673 |   -0.32 2053 |  -13.84 2778 |  Cal Poly
2588  Mathok Majok              =  -1.23      104  |   -0.35 2102 |   -0.88 2660 |  -10.72 2578 |  Charleston So.
2589  Stephen Osei              =  -1.24       87  |   -0.74 2505 |   -0.50 2269 |  -21.99 3102 |  Monmouth
2590  Kaleb Siler               =  -1.24      173  |   -1.32 2963 |   +0.08 1578 |   -6.03 2172 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Ja'Caiden Cone            =  -1.24       74  |   -0.52 2279 |   -0.71 2502 |  -14.72 2819 |  South Carolina St.
2592  Dalman Alexander          =  -1.24      173  |   -0.94 2702 |   -0.30 2029 |  -13.85 2780 |  Morehead St.
2593  Joao Panzo                =  -1.24       86  |   -1.48 3039 |   +0.24 1341 |  -10.23 2542 |  VMI
2594  Grant Stubblefield        =  -1.24      261  |   -0.89 2641 |   -0.36 2111 |   -8.87 2435 |  Omaha
2595  Mateo Esmeraldo           =  -1.24      328  |   -0.12 1816 |   -1.12 2866 |  -10.84 2585 |  Lipscomb
2596  Ty Tabales                =  -1.24      163  |   -0.64 2414 |   -0.60 2392 |   -7.85 2346 |  Bryant
2597  Dionte Neal               =  -1.25      214  |   -0.40 2154 |   -0.85 2632 |   -8.03 2358 |  UNC Greensboro
2598  Ozgur Cengiz              =  -1.25      111  |   -0.60 2360 |   -0.65 2437 |   -5.40 2118 |  Stony Brook
2599  Robert Davis Jr.          =  -1.25      221  |   +0.10 1546 |   -1.35 2998 |   -9.85 2516 |  Troy
2600  Tyler Weaver              =  -1.26       87  |   -0.64 2412 |   -0.61 2402 |  -10.43 2557 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Bryce Eaton               =  -1.26      233  |   -2.26 3243 |   +1.01  554 |  -10.57 2571 |  Saint Peter's
2602  Yohandry Ortiz            =  -1.26      137  |   -0.20 1903 |   -1.06 2822 |  -17.20 2939 |  LSU New Orleans
2603  Davion Cunningham         =  -1.26      101  |   +0.08 1578 |   -1.34 2989 |  -15.73 2866 |  Morehead St.
2604  JJ Chaikovsky             =  -1.26      102  |   -0.48 2235 |   -0.79 2576 |  -10.80 2583 |  Long Beach St.
2605  Amir Lindsey              =  -1.26      223  |   -1.05 2775 |   -0.22 1933 |   +0.53 1551 |  Fordham
2606  Anthony Finkley           =  -1.26      190  |   -0.48 2246 |   -0.78 2571 |   -5.66 2145 |  La Salle
2607  Kjay Bradley              =  -1.26      262  |   -0.68 2446 |   -0.58 2375 |   -0.92 1699 |  CSU Bakersfield
2608  Elijah Kelly              =  -1.27      153  |   -1.49 3043 |   +0.23 1361 |   -6.30 2195 |  Longwood
2609  Eddrin Bronson            =  -1.27      197  |   -1.12 2834 |   -0.14 1843 |   -5.86 2162 |  The Citadel
2610  Daivion Traylor           =  -1.27      186  |   -0.32 2054 |   -0.95 2721 |  -11.63 2647 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  KJ Garris Jr              =  -1.27      217  |   -0.63 2391 |   -0.64 2431 |  -14.53 2814 |  Robert Morris
2612  Dylan Faulkner            =  -1.27      229  |   +0.59 1017 |   -1.86 3177 |   -2.12 1803 |  Clemson
2613  Andre Wright Jr.          =  -1.27      286  |   +0.19 1456 |   -1.45 3043 |   -4.64 2044 |  Campbell
2614  Ashton Williamson         =  -1.27      108  |   -0.67 2439 |   -0.60 2393 |   -9.10 2454 |  Purdue Fort Wayne
2615  Ylan Esso Essis           =  -1.27      224  |   -0.73 2500 |   -0.54 2326 |   -3.44 1936 |  UC Davis
2616  Thiago Sucatzky           =  -1.27      191  |   -0.03 1698 |   -1.25 2939 |  -22.10 3104 |  Stetson
2617  Franck Emmou              =  -1.27      212  |   -0.95 2709 |   -0.32 2056 |   -3.90 1972 |  Tarleton St.
2618  Gianni Cobb               =  -1.27      225  |   -1.52 3055 |   +0.25 1335 |   -9.98 2521 |  SIUE
2619  Lucas Scroggins           =  -1.28      140  |   -0.58 2330 |   -0.70 2483 |   -2.58 1848 |  UIC
2620  Seifeldin Hendawy         =  -1.28      226  |   -0.50 2259 |   -0.78 2568 |   -8.79 2429 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Spencer Elliott           =  -1.28      111  |   -0.89 2643 |   -0.39 2145 |   -3.63 1950 |  UNCW
2622  Doyel Cockrill III        =  -1.28      224  |   -0.90 2660 |   -0.37 2134 |  -10.15 2534 |  Nicholls
2623  Hunter Vaughn             =  -1.28      173  |   -1.23 2904 |   -0.05 1749 |   -8.78 2427 |  Western Ill.
2624  Andrija Radojevic         =  -1.29       98  |   -0.11 1794 |   -1.18 2897 |  -11.61 2646 |  North Dakota
2625  Macarhy Morris            =  -1.29      270  |   -0.25 1979 |   -1.04 2799 |  -11.35 2625 |  Idaho St.
2626  Tim Walker                =  -1.29      187  |   -1.38 2991 |   +0.09 1574 |   -9.67 2499 |  New Haven
2627  Sherman Weatherspoon IV   =  -1.29       90  |   -0.85 2618 |   -0.44 2206 |   -8.99 2444 |  Utah Valley
2628  Sidi Gueye                =  -1.29      111  |   +0.12 1522 |   -1.41 3025 |   -1.55 1751 |  Santa Clara
2629  Alex Bruskotter           =  -1.30      131  |   -1.32 2966 |   +0.03 1636 |  -16.55 2910 |  Cleveland St.
2630  Jacob Hogarth             =  -1.30      104  |   -0.93 2696 |   -0.36 2122 |   -7.63 2330 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Alijah Curry              =  -1.30       66  |   -2.39 3252 |   +1.09  480 |  -18.56 2987 |  Jacksonville St.
2632  Jordan Briggs             =  -1.30      162  |   -1.01 2755 |   -0.29 2016 |  -18.26 2975 |  Detroit Mercy
2633  Kole Grandison            =  -1.31       78  |   +0.06 1601 |   -1.36 3004 |   +1.81 1434 |  Texas St.
2634  Jerrell Barron Jr.        =  -1.31       71  |   -0.64 2400 |   -0.67 2461 |   -8.49 2396 |  Brown
2635  Gus Etchison              =  -1.31      223  |   +0.27 1359 |   -1.58 3088 |   -4.38 2014 |  IU Indy
2636  Jack Whitbourn            =  -1.31      186  |   -0.54 2289 |   -0.77 2562 |   -1.56 1752 |  Fordham
2637  Brian Amuneke             =  -1.31      228  |   +0.92  747 |   -2.23 3245 |   -6.53 2215 |  Fresno St.
2638  Marcus Wilson             =  -1.31      162  |   -0.55 2298 |   -0.76 2553 |  -11.37 2626 |  Sacramento St.
2639  Raphel Laurent            =  -1.31      191  |   -0.60 2354 |   -0.71 2499 |  -10.24 2543 |  Central Conn. St.
2640  Ayuba Bryant Jr.          =  -1.32      198  |   -1.13 2836 |   -0.19 1892 |  -11.12 2608 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Lohan Stephane Djiya      =  -1.32      137  |   -1.35 2980 |   +0.03 1635 |  -17.49 2945 |  Chicago St.
2642  Gustav Knudsen            =  -1.32      305  |   -1.68 3114 |   +0.35 1205 |   -0.52 1663 |  San Francisco
2643  Jozohn Price              =  -1.32       78  |   -0.43 2186 |   -0.89 2668 |  -20.89 3063 |  N.C. Central
2644  Connor Sevilla            =  -1.32      187  |   -0.83 2594 |   -0.50 2266 |   -1.28 1730 |  UC Davis
2645  Carl Parrish              =  -1.32      225  |   +0.18 1467 |   -1.50 3064 |  -12.01 2674 |  Presbyterian
2646  Jerry Guerrero            =  -1.32      126  |   +0.32 1317 |   -1.64 3114 |  -15.55 2856 |  Canisius
2647  Jeremy Nyakundi           =  -1.33       75  |   -0.80 2562 |   -0.53 2312 |  -34.31 3255 |  Ark.-Pine Bluff
2648  Brandon Hardy             =  -1.33      253  |   -0.30 2028 |   -1.04 2790 |   -7.63 2329 |  Grambling
2649  Keith McKnight            =  -1.33      258  |   -0.50 2266 |   -0.83 2615 |   -6.54 2216 |  Quinnipiac
2650  Delyle Williams           =  -1.34      156  |   -0.34 2086 |   -1.00 2761 |  -18.67 2992 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Richie Rosa               =  -1.34      123  |   -1.49 3042 |   +0.15 1476 |  -19.82 3029 |  Rider
2652  Trey Pettigrew            =  -1.34       88  |   -1.28 2935 |   -0.06 1767 |  -12.34 2682 |  Morgan St.
2653  Trevion LaBeaux           =  -1.35      127  |   -0.55 2296 |   -0.80 2588 |   -7.86 2347 |  Western Ky.
2654  Aleksa Ristic             =  -1.35      132  |   -0.69 2451 |   -0.66 2451 |   -9.23 2463 |  Belmont
2655  David Castillo            =  -1.35      225  |   -0.82 2588 |   -0.53 2313 |   +1.57 1451 |  Santa Clara
2656  Kenyon Goodin             =  -1.35      293  |   -1.03 2768 |   -0.32 2060 |   -9.58 2496 |  Bellarmine
2657  Leon Horner               =  -1.35      222  |   +0.64  966 |   -1.99 3212 |   -5.79 2154 |  Jacksonville St.
2658  Quincy Allen              =  -1.36      194  |   -0.16 1865 |   -1.20 2907 |  -14.82 2825 |  Southeastern La.
2659  Joshua Ingram             =  -1.36      243  |   -0.57 2318 |   -0.79 2580 |   -4.05 1985 |  Lehigh
2660  Cal Furnish               =  -1.36      188  |   -0.31 2051 |   -1.05 2805 |   -8.45 2393 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Parby Kabamba             =  -1.36       98  |   -0.55 2305 |   -0.81 2601 |  -11.54 2641 |  Radford
2662  Tyrese Lacey              =  -1.36      129  |   -0.31 2046 |   -1.05 2813 |  -11.41 2631 |  Little Rock
2663  Redd Thompson Jr.         =  -1.37      264  |   -0.37 2126 |   -1.00 2763 |   -9.41 2479 |  Mount St. Mary's
2664  Carter Evanson            =  -1.37      225  |   -0.61 2366 |   -0.76 2549 |   -4.62 2040 |  North Dakota
2665  Lukas Bojovic             =  -1.38       72  |   -1.78 3146 |   +0.39 1161 |   -5.01 2076 |  Wake Forest
2666  Andrin Njock              =  -1.38       70  |   -1.71 3126 |   +0.32 1235 |  -14.60 2816 |  App State
2667  Mike Loughnane            =  -1.38      300  |   -0.02 1694 |   -1.36 3001 |   -5.06 2080 |  Northeastern
2668  Bastien Rieber            =  -1.39      281  |   -0.22 1941 |   -1.17 2889 |   -8.54 2406 |  Niagara
2669  Bobby Montgomery Jr.      =  -1.39      197  |   -1.51 3044 |   +0.12 1522 |   -6.89 2254 |  Binghamton
2670  Cameron Simpson           =  -1.39       91  |   -0.82 2585 |   -0.57 2359 |  -17.90 2962 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Ky Pernell                =  -1.39      101  |   +0.01 1657 |   -1.40 3020 |   +2.20 1394 |  Texas St.
2672  Miles Goodman             =  -1.39       87  |   -0.34 2091 |   -1.05 2808 |  -10.98 2596 |  UT Arlington
2673  Jamese Jordan             =  -1.40      144  |   -0.98 2730 |   -0.42 2178 |  -18.05 2969 |  Norfolk St.
2674  Hayden Wood               =  -1.40      159  |   -0.38 2140 |   -1.01 2775 |  -13.47 2751 |  Jacksonville
2675  Levi Beckwith             =  -1.40      150  |   -0.93 2692 |   -0.47 2236 |  -22.39 3114 |  UMES
2676  Josh Akpovwa              =  -1.40      106  |   -1.17 2866 |   -0.23 1949 |  -27.08 3206 |  Texas Southern
2677  Dylan Veillette           =  -1.40       67  |   -0.62 2386 |   -0.78 2569 |  -15.89 2876 |  Merrimack
2678  Jaelon Germany            =  -1.40      283  |   -1.24 2909 |   -0.16 1872 |  -10.88 2591 |  Holy Cross
2679  Vince Dawson III          =  -1.41      209  |   -0.05 1724 |   -1.36 2999 |  -13.40 2745 |  Morehead St.
2680  Hermann Koffi             =  -1.41       68  |   -0.84 2603 |   -0.57 2360 |  -14.52 2813 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Gavin Welch               =  -1.41      229  |   -0.09 1775 |   -1.32 2980 |  -22.80 3127 |  Eastern Ill.
2682  JaJuan Nicholls           =  -1.42      171  |   -1.20 2893 |   -0.21 1928 |  -16.38 2898 |  Southern Utah
2683  Isaiah Sullivan           =  -1.42      168  |   -0.07 1755 |   -1.35 2993 |   -8.12 2365 |  Delaware St.
2684  Alex Doyle                =  -1.42      138  |   -0.53 2287 |   -0.89 2663 |  -22.69 3122 |  Stetson
2685  Filip Radaković           =  -1.42       70  |   -0.79 2560 |   -0.63 2418 |   -6.08 2178 |  Lamar University
2686  Jaden Zimmerman           =  -1.42      118  |   -0.16 1866 |   -1.26 2952 |   -1.80 1774 |  Grand Canyon
2687  Trey Beamer               =  -1.42      238  |   -0.83 2590 |   -0.60 2390 |   -2.46 1836 |  FIU
2688  Andrej Acimovic           =  -1.43      136  |   -0.44 2191 |   -0.99 2756 |   -8.81 2430 |  Missouri St.
2689  Jermaurhiyun Anderson     =  -1.43      102  |   -1.52 3053 |   +0.09 1570 |  -13.70 2771 |  UNC Asheville
2690  Tiernan Stynes            =  -1.43      194  |   +0.42 1189 |   -1.85 3174 |   -4.16 1993 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Elijah Crispin            =  -1.43      113  |   -1.85 3168 |   +0.42 1131 |  -16.12 2886 |  Bryant
2692  Miles Rose                =  -1.43      144  |   +0.67  932 |   -2.10 3228 |   -7.56 2325 |  UAlbany
2693  Ashton Williams           =  -1.43       66  |   -0.74 2513 |   -0.69 2479 |  -26.57 3200 |  Florida A&M
2694  Lucas Sekasi              =  -1.43      276  |   -0.86 2624 |   -0.57 2362 |   -6.48 2207 |  Quinnipiac
2695  Carson Vis                =  -1.43      285  |   -0.34 2085 |   -1.10 2843 |   -9.17 2457 |  UNI
2696  Jayden Teat               =  -1.43      244  |   -0.36 2116 |   -1.07 2827 |  -11.09 2604 |  Le Moyne
2697  Reece Robinson            =  -1.44      160  |   -0.36 2111 |   -1.08 2829 |   -5.82 2156 |  North Texas
2698  Amare Hereford            =  -1.44      266  |   +0.14 1498 |   -1.58 3091 |  -15.89 2877 |  Milwaukee
2699  Sublime Gbiegba           =  -1.45      128  |   +0.29 1348 |   -1.74 3149 |  -10.06 2528 |  Vermont
2700  Clayton Mpiana            =  -1.45      107  |   -0.43 2185 |   -1.02 2779 |  -17.58 2947 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Xander Alarie             =  -1.45      130  |   -1.71 3128 |   +0.26 1326 |   -8.82 2431 |  Bradley
2702  Isaiah Vick               =  -1.45      190  |   -1.75 3138 |   +0.30 1274 |  -11.19 2614 |  Northwestern St.
2703  Arius Alijosius           =  -1.45      255  |   -1.84 3164 |   +0.38 1172 |  -11.13 2609 |  Holy Cross
2704  SAM.SIMMONS               =  -1.45       87  |   +0.02 1640 |   -1.48 3052 |  -10.55 2567 |  Richmond
2705  Seth Joba                 =  -1.45      148  |   +0.04 1620 |   -1.50 3061 |  -10.59 2573 |  Idaho
2706  Daquan Davis              =  -1.45      317  |   -0.83 2597 |   -0.63 2417 |  -10.75 2580 |  LIU
2707  Robert Hinton             =  -1.46      283  |   -0.57 2319 |   -0.89 2669 |  -10.87 2590 |  Harvard
2708  David Jevtic              =  -1.46      226  |   -0.27 2005 |   -1.18 2898 |  -11.08 2603 |  FDU
2709  ArDarius Grayson          =  -1.46      188  |   +0.30 1335 |   -1.76 3155 |  -16.59 2911 |  Weber St.
2710  Antonio Shannon           =  -1.46      196  |   -0.12 1807 |   -1.34 2992 |  -10.13 2531 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Travis Torain             =  -1.46      252  |   -0.04 1714 |   -1.42 3030 |  -10.61 2575 |  FDU
2712  Mekhi Fitts               =  -1.46      221  |   -1.64 3105 |   +0.18 1433 |  -10.49 2561 |  Grambling
2713  Mazi Mosley               =  -1.46      241  |   -1.48 3037 |   +0.02 1653 |   -0.37 1648 |  LMU (CA)
2714  Kayden Fish               =  -1.46       91  |   -0.46 2215 |   -1.00 2770 |  -11.21 2618 |  Belmont
2715  Erik Oliver-Bush          =  -1.47      200  |   -2.92 3275 |   +1.46  275 |   -4.22 2002 |  New Hampshire
2716  Kyle Grill                =  -1.47      141  |   -1.65 3107 |   +0.18 1437 |   -8.28 2373 |  Bradley
2717  Justin Hinds              =  -1.47      121  |   -0.15 1850 |   -1.32 2982 |   -9.45 2480 |  Air Force
2718  Anastasios Rozakeas       =  -1.47      115  |   -1.71 3130 |   +0.24 1337 |  -14.75 2820 |  Mount St. Mary's
2719  Bishop Boswell            =  -1.47      166  |   -1.32 2960 |   -0.15 1855 |   -3.17 1913 |  Maryland
2720  Shadrak Lasu              =  -1.48      146  |   -1.17 2867 |   -0.31 2044 |  -11.48 2635 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Connor Dick               =  -1.48       78  |   -1.43 3018 |   -0.04 1744 |  -19.92 3033 |  Montana
2722  Danilo Jovanovich         =  -1.48      290  |   -0.06 1742 |   -1.42 3029 |  -16.10 2885 |  Milwaukee
2723  Declan Ryan               =  -1.48      105  |   -0.93 2691 |   -0.55 2344 |  -15.60 2858 |  Holy Cross
2724  Jael Martin               =  -1.48      187  |   -0.71 2485 |   -0.77 2557 |   -7.17 2278 |  CSUN
2725  Clarence Payia            =  -1.48      105  |   -0.60 2355 |   -0.88 2658 |  -16.31 2896 |  Green Bay
2726  Logan Threatt             =  -1.49      110  |   -0.97 2722 |   -0.51 2287 |  -15.23 2842 |  Denver
2727  Dylan Sanders             =  -1.49      154  |   -0.29 2026 |   -1.20 2904 |  -18.86 3000 |  Southern Utah
2728  Travelle Bryson           =  -1.49      134  |   -0.52 2275 |   -0.97 2737 |  -11.70 2653 |  Western Caro.
2729  Hugo Tidare               =  -1.49      231  |   -0.12 1817 |   -1.37 3005 |  -12.58 2698 |  Lipscomb
2730  Daeshun Ruffin            =  -1.49      142  |   -1.72 3131 |   +0.23 1363 |  -24.85 3169 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Mason Porter-Brown        =  -1.49      152  |   -1.08 2802 |   -0.41 2174 |   -5.58 2138 |  Fla. Atlantic
2732  Mobi Ikegwuruka           =  -1.50      150  |   -0.46 2214 |   -1.04 2795 |  -11.14 2611 |  Troy
2733  Max Gaspa                 =  -1.50      183  |   -1.17 2871 |   -0.32 2057 |   -7.66 2333 |  Bradley
2734  Jaden Smith               =  -1.50      117  |   -1.25 2915 |   -0.25 1970 |  -15.38 2847 |  Ball St.
2735  Duane Thompson            =  -1.50      235  |   -0.51 2267 |   -0.99 2757 |   -7.83 2344 |  Bryant
2736  Cam Ryans                 =  -1.50      191  |   -0.45 2209 |   -1.05 2806 |  -12.16 2675 |  Austin Peay
2737  Riley Parker              =  -1.50      245  |   -0.32 2066 |   -1.18 2895 |   -7.98 2355 |  Portland
2738  N'famara Dabo             =  -1.50      278  |   -0.83 2599 |   -0.67 2464 |   -4.77 2060 |  Brown
2739  Cameron McNamee           =  -1.51      179  |   +0.10 1544 |   -1.61 3103 |   -8.09 2363 |  Dartmouth
2740  Zine Eddine Bedri         =  -1.52      111  |   -0.37 2125 |   -1.15 2882 |   -5.01 2075 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Tre Norman                =  -1.52      250  |   -0.05 1734 |   -1.47 3047 |  -16.90 2923 |  Milwaukee
2742  Josh Dixon                =  -1.52      158  |   +0.61  994 |   -2.13 3235 |   -7.91 2351 |  Ga. Southern
2743  Ahmed Nedal Abdelrahman   =  -1.52      181  |   -0.20 1912 |   -1.32 2977 |  -21.44 3081 |  Texas Southern
2744  Dylan Rowe                =  -1.53      115  |   +0.09 1561 |   -1.62 3108 |  -10.16 2535 |  Missouri St.
2745  Donovan Rakotonanahary    =  -1.53      164  |   -0.50 2264 |   -1.03 2782 |  -11.90 2666 |  Northern Ky.
2746  Atuka Bakhtadze           =  -1.53      127  |   -0.80 2573 |   -0.73 2521 |   -7.29 2291 |  Kansas City
2747  Trey Simmons              =  -1.53       91  |   -1.24 2905 |   -0.30 2024 |   -8.60 2411 |  Bowling Green
2748  Tyler Ringgold            =  -1.54      256  |   +0.06 1602 |   -1.59 3095 |   -3.44 1935 |  Tulane
2749  Chase Rawlins             =  -1.54      203  |   -0.91 2664 |   -0.63 2419 |   -4.63 2042 |  UC Davis
2750  Vophcy Prophete           =  -1.54      136  |   -0.99 2733 |   -0.55 2343 |  -14.91 2827 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  EJ McQuillan              =  -1.54       75  |   -1.35 2981 |   -0.19 1894 |  -14.27 2801 |  Indiana St.
2752  Steele Venters            =  -1.55      196  |   +0.10 1547 |   -1.65 3116 |   -1.86 1781 |  Washington
2753  Adam Tokpah               =  -1.55      148  |   -1.68 3117 |   +0.13 1501 |  -26.56 3199 |  Alcorn
2754  Donovan Hunter            =  -1.55      138  |   -0.83 2595 |   -0.72 2513 |  -17.43 2943 |  Southern Ind.
2755  Jamil Miller              =  -1.56      247  |   -1.25 2917 |   -0.30 2039 |  -16.65 2913 |  Eastern Wash.
2756  Jordan Mathews            =  -1.56      127  |   -0.96 2713 |   -0.60 2387 |  -16.66 2915 |  Saint Peter's
2757  Hunter Adam               =  -1.56      276  |   -0.54 2295 |   -1.02 2777 |   -7.39 2303 |  Portland
2758  Kevin Stubblefield Jr     =  -1.56      139  |   -1.09 2805 |   -0.48 2243 |   -8.90 2437 |  Missouri St.
2759  Lyndell Buckingham Jr.    =  -1.56      101  |   -0.50 2263 |   -1.06 2816 |  -23.35 3138 |  Jacksonville
2760  Khalil Williams           =  -1.56      213  |   -0.62 2374 |   -0.95 2712 |  -11.48 2634 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Quincy Wadley             =  -1.57       78  |   -0.15 1852 |   -1.42 3028 |   -9.48 2488 |  Oklahoma
2762  Ace Meeks                 =  -1.57      104  |   -1.70 3124 |   +0.13 1505 |   -7.70 2336 |  James Madison
2763  Mekhi Connor              =  -1.57      172  |   -1.02 2757 |   -0.56 2349 |  -15.82 2870 |  UIW
2764  Mikkel Tyne               =  -1.58      180  |   -0.47 2229 |   -1.11 2859 |  -10.86 2589 |  Buffalo
2765  Jayden Thomas             =  -1.58      142  |   +0.06 1600 |   -1.64 3113 |  -17.96 2964 |  UIW
2766  Sean Blake                =  -1.58      220  |   -1.38 2990 |   -0.20 1921 |  -10.19 2538 |  Ball St.
2767  Tuscan Onuoha             =  -1.58       83  |   -1.45 3023 |   -0.13 1834 |  -26.41 3197 |  Florida A&M
2768  Iverson King              =  -1.59      122  |   -0.36 2108 |   -1.23 2931 |  -14.77 2821 |  Presbyterian
2769  Landyn Colyer             =  -1.59      192  |   -1.35 2975 |   -0.25 1969 |   -7.49 2314 |  Middle Tenn.
2770  Justyn Fernandez          =  -1.60      190  |   -0.99 2737 |   -0.61 2398 |   -1.32 1734 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Che Brogan                =  -1.60       72  |   -0.89 2649 |   -0.70 2494 |  -12.22 2677 |  Ohio
2772  Yoda Oke                  =  -1.60      160  |   +0.14 1492 |   -1.74 3150 |  -14.49 2812 |  Sam Houston
2773  KyeRon Lindsay-Martin     =  -1.60       79  |   +0.57 1032 |   -2.17 3240 |  -13.51 2756 |  UAB
2774  Victor Ezeh               =  -1.60      181  |   -1.54 3066 |   -0.06 1758 |  -19.71 3025 |  UMES
2775  Marquintez Dixon          =  -1.60       91  |   -1.07 2796 |   -0.53 2304 |  -21.51 3084 |  Alabama St.
2776  Eli Greenberg             =  -1.60      177  |   -1.82 3161 |   +0.22 1376 |  -15.12 2838 |  Stonehill
2777  Niko Abusara              =  -1.60      137  |   -0.27 2007 |   -1.33 2984 |  -11.01 2598 |  Dartmouth
2778  Nathan Amoran             =  -1.60      197  |   -1.10 2818 |   -0.51 2279 |  -12.98 2721 |  Idaho St.
2779  TRE.BLASSINGAME           =  -1.61      163  |   -0.74 2508 |   -0.87 2645 |  -10.51 2564 |  William & Mary
2780  Will Harper III           =  -1.61       65  |   -1.39 2999 |   -0.21 1929 |  -13.61 2764 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Kade Sebastian            =  -1.61       93  |   -0.78 2546 |   -0.83 2613 |  -12.91 2719 |  American
2782  Daniel Thomas             =  -1.61      255  |   -0.56 2315 |   -1.05 2807 |  -10.02 2525 |  UNC Asheville
2783  DeAndre Craig             =  -1.61      221  |   +0.11 1535 |   -1.72 3144 |   -3.36 1929 |  Purdue Fort Wayne
2784  Jalen Carruth             =  -1.61       75  |   +0.47 1140 |   -2.08 3224 |  -12.56 2696 |  Alabama A&M
2785  Dylan Warlick             =  -1.61      260  |   -0.72 2486 |   -0.90 2674 |  -16.12 2887 |  Weber St.
2786  Alex Chaikin              =  -1.62      126  |   +1.33  432 |   -2.95 3281 |  -10.45 2559 |  UC San Diego
2787  Christian Matos           =  -1.62      124  |   -0.26 1994 |   -1.35 2996 |   -8.14 2367 |  Chattanooga
2788  Iliam Fevry               =  -1.62      149  |   -0.38 2134 |   -1.24 2935 |   -8.79 2428 |  South Dakota
2789  Mark Brown                =  -1.62      236  |   -0.16 1875 |   -1.45 3045 |  -13.52 2757 |  Utah Tech
2790  Phillip Tillman           =  -1.62      269  |   -1.39 2996 |   -0.23 1952 |  -19.19 3013 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Trent Middleton Jr.       =  -1.63       78  |   -1.20 2888 |   -0.43 2194 |  -17.03 2934 |  Louisiana
2792  Chamberlain Burgess       =  -1.63      144  |   -1.26 2922 |   -0.37 2126 |  -15.87 2874 |  Weber St.
2793  Omer Suljanovic           =  -1.63      108  |   -0.13 1827 |   -1.51 3067 |   -6.98 2260 |  UC Davis
2794  Greyson Uelmen            =  -1.63      269  |   +0.07 1589 |   -1.70 3141 |   -9.66 2498 |  UNI
2795  Chuck Hare                =  -1.63      160  |   -0.73 2499 |   -0.90 2679 |  -15.71 2865 |  Holy Cross
2796  Chip Brunt                =  -1.63       99  |   -1.39 2997 |   -0.25 1971 |  -23.74 3145 |  Jackson St.
2797  Oliver Sassella           =  -1.64       78  |   -1.30 2945 |   -0.34 2080 |  -15.30 2845 |  Iona
2798  Jaxson Whitaker           =  -1.64      229  |   +0.53 1089 |   -2.16 3237 |  -10.40 2553 |  Central Mich.
2799  Horace Simmons Jr.        =  -1.64       66  |   -1.13 2840 |   -0.51 2278 |  -25.63 3182 |  Rider
2800  Jahni Summers             =  -1.64      252  |   -0.42 2171 |   -1.22 2924 |   -6.28 2191 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Alfred Worrell Jr.        =  -1.64      225  |   -1.37 2988 |   -0.27 2006 |   -8.34 2386 |  Morgan St.
2802  EJ Smith                  =  -1.64      109  |   +0.21 1414 |   -1.86 3176 |  -18.50 2983 |  Presbyterian
2803  Landren Blocker           =  -1.64       86  |   -0.86 2628 |   -0.78 2570 |  -23.03 3134 |  Southeast Mo. St.
2804  Ashton Hardaway           =  -1.65       67  |   -1.31 2958 |   -0.33 2072 |  -26.23 3195 |  Coastal Carolina
2805  Harrison Pickett          =  -1.65      121  |   -1.85 3170 |   +0.21 1385 |  -35.08 3259 |  Ark.-Pine Bluff
2806  DJ Dudley                 =  -1.65      167  |   -1.65 3108 |   +0.00 1672 |  -12.72 2705 |  New Mexico St.
2807  Casey Jones               =  -1.65      105  |   -1.17 2870 |   -0.48 2244 |  -12.81 2714 |  Washington St.
2808  Chris Tshibola            =  -1.65      220  |   -1.62 3096 |   -0.03 1712 |   -4.92 2067 |  Lehigh
2809  KJ Greene                 =  -1.65      296  |   -0.35 2104 |   -1.30 2968 |   -3.14 1907 |  Tulane
2810  Caleb Middleton           =  -1.65      125  |   -0.70 2464 |   -0.96 2727 |  -16.85 2921 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Damien King               =  -1.65      160  |   -1.25 2912 |   -0.41 2166 |  -15.44 2851 |  Le Moyne
2812  Je'kel Cotton             =  -1.66       97  |   +0.14 1493 |   -1.80 3164 |  -22.57 3117 |  Detroit Mercy
2813  Ryan Abelman              =  -1.66      227  |   +0.67  928 |   -2.33 3258 |  -14.06 2791 |  Northern Ariz.
2814  Max Ortega                =  -1.66       76  |   -1.33 2968 |   -0.33 2067 |  -25.10 3176 |  Loyola Maryland
2815  Mike Williams             =  -1.66      244  |   -1.57 3082 |   -0.09 1792 |  -20.36 3045 |  Jackson St.
2816  Ty Bevins                 =  -1.66      269  |   -0.06 1747 |   -1.60 3097 |  -16.67 2916 |  Rider
2817  Ladji Dembele             =  -1.67      146  |   -0.20 1904 |   -1.47 3049 |  -11.02 2599 |  Washington St.
2818  Malek Archie              =  -1.67      102  |   -0.72 2493 |   -0.94 2709 |  -22.82 3128 |  Lindenwood
2819  Christian Jones           =  -1.67      289  |   -0.38 2137 |   -1.29 2964 |   -3.06 1894 |  UMass Lowell
2820  Iker Garmendia            =  -1.67      128  |   -1.57 3084 |   -0.10 1796 |  -13.07 2726 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Anthony Igiede            =  -1.67      304  |   +0.19 1453 |   -1.86 3178 |   -6.85 2249 |  Southern Miss.
2822  Dylan Anderson            =  -1.68       90  |   -0.69 2458 |   -0.98 2749 |  -24.73 3165 |  Northern Ariz.
2823  Bobby Cannon              =  -1.68      154  |   -1.34 2973 |   -0.33 2078 |  -27.77 3213 |  Alcorn
2824  Andrej Shoshkikj          =  -1.68      176  |   -0.53 2282 |   -1.15 2885 |   +2.30 1387 |  South Fla.
2825  Braden Housley            =  -1.68      180  |   -0.39 2143 |   -1.29 2966 |   -6.65 2229 |  Utah Valley
2826  Justin McCarter           =  -1.68      123  |   -0.79 2556 |   -0.89 2672 |  -13.36 2741 |  Eastern Ky.
2827  Martins Kilups            =  -1.69      105  |   -0.23 1961 |   -1.45 3042 |  -16.65 2914 |  Oral Roberts
2828  Alfredo Addesa            =  -1.69       85  |   -0.73 2501 |   -0.95 2724 |  -15.13 2839 |  Lehigh
2829  Miles Newton              =  -1.69       74  |   -0.96 2716 |   -0.72 2515 |  -12.74 2710 |  Northeastern
2830  Riley Fox                 =  -1.69      294  |   -1.20 2884 |   -0.49 2259 |   -8.42 2390 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Darrion Baker             =  -1.70      153  |   -1.06 2788 |   -0.63 2421 |  -13.60 2762 |  SIUE
2832  De'Vion Lavergne          =  -1.70      163  |   -1.51 3045 |   -0.19 1896 |  -14.24 2798 |  Louisiana
2833  Steven Solano             =  -1.70       74  |   -0.98 2729 |   -0.72 2503 |  -19.59 3021 |  Delaware
2834  Josh Ibukunoluwa          =  -1.70       99  |   -1.88 3178 |   +0.19 1423 |  -14.78 2822 |  Bradley
2835  Christian Alston          =  -1.70      119  |   -0.42 2177 |   -1.28 2958 |  -19.86 3032 |  Tennessee St.
2836  RJ Smith                  =  -1.70      131  |   -2.27 3244 |   +0.57  942 |  -11.19 2616 |  La Salle
2837  Robert Cowherd            =  -1.70      142  |   -0.14 1841 |   -1.56 3082 |  -22.63 3118 |  ULM
2838  Josh Townley-Thomas       =  -1.70      139  |   -0.88 2637 |   -0.82 2608 |  -11.34 2624 |  South Dakota
2839  Rokas Zilys               =  -1.70      160  |   -0.75 2516 |   -0.96 2726 |   -7.58 2326 |  VMI
2840  RChaun King               =  -1.70      129  |   -1.54 3064 |   -0.16 1871 |  -27.58 3212 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Jamias Ferere             =  -1.70      141  |   +0.84  806 |   -2.54 3270 |  -18.71 2995 |  Gardner-Webb
2842  Jaroslavs Pihtovs         =  -1.71       69  |   -0.45 2204 |   -1.26 2944 |  -13.12 2729 |  San Francisco
2843  Win Miller                =  -1.71       66  |   -1.18 2876 |   -0.53 2309 |  -15.49 2853 |  Samford
2844  Miles Klapper             =  -1.71      200  |   -0.81 2579 |   -0.90 2678 |  -10.37 2549 |  Idaho
2845  Symon Ghai                =  -1.71       71  |   -0.97 2719 |   -0.74 2537 |  -18.14 2973 |  Northwestern
2846  Villiam Garcia Adsten     =  -1.71      152  |   -2.15 3224 |   +0.44 1112 |  -13.42 2747 |  Maine
2847  Ja'Corey Robinson         =  -1.71      194  |   -1.94 3195 |   +0.23 1358 |  -10.99 2597 |  Radford
2848  Timeo Pons                =  -1.71      166  |   -0.04 1718 |   -1.67 3127 |  -10.95 2594 |  Abilene Christian
2849  Lewis Walker              =  -1.71      135  |   +0.15 1482 |   -1.87 3179 |   -3.42 1934 |  UCF
2850  Amont'e Allen-Johnson     =  -1.71      268  |   -0.60 2353 |   -1.11 2858 |   -9.06 2451 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Vinny Sigona              =  -1.72      150  |   -0.92 2678 |   -0.80 2583 |  -18.03 2966 |  Canisius
2852  Jordan Wright             =  -1.72       78  |   -1.81 3158 |   +0.09 1569 |  -12.73 2707 |  Eastern Mich.
2853  Treyvon Maddox            =  -1.72      109  |   -1.00 2742 |   -0.72 2517 |   -5.99 2167 |  UNCW
2854  Zion Walker               =  -1.72       76  |   -0.55 2307 |   -1.17 2890 |  -20.25 3044 |  Radford
2855  Wyatt Nausadis            =  -1.72      177  |   -1.65 3109 |   -0.07 1773 |   -7.72 2338 |  American
2856  Andre Ngomabie            =  -1.73       95  |   -0.45 2205 |   -1.28 2960 |  -14.79 2823 |  South Carolina St.
2857  Jaiden Feroah             =  -1.73      217  |   -0.78 2548 |   -0.95 2714 |  -17.09 2936 |  Southern Utah
2858  Josh Holloway             =  -1.73      116  |   -0.73 2498 |   -1.00 2762 |  -11.17 2613 |  Memphis
2859  Or Ashkenazi              =  -1.73       79  |   -0.25 1985 |   -1.48 3053 |  -26.80 3202 |  Lipscomb
2860  Ethan Connery             =  -1.74      162  |   -0.13 1835 |   -1.60 3098 |  -11.23 2619 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Mason Abittan             =  -1.74      219  |   +0.19 1451 |   -1.93 3192 |  -15.27 2843 |  Weber St.
2862  De'Undrae Perteete        =  -1.74      130  |   -1.70 3122 |   -0.04 1747 |  -11.84 2660 |  UC Riverside
2863  Carson Smith              =  -1.74       79  |   -0.07 1757 |   -1.67 3129 |  -21.97 3101 |  North Dakota St.
2864  Christian Barnes          =  -1.75       93  |   -1.34 2974 |   -0.40 2164 |  -17.66 2952 |  South Carolina St.
2865  Josh Baldwin              =  -1.75      157  |   -0.67 2436 |   -1.08 2831 |  -11.93 2670 |  William & Mary
2866  Tafara Gapare             =  -1.76      204  |   -1.91 3186 |   +0.16 1469 |  -21.22 3074 |  Coppin St.
2867  Dan Mukuna                =  -1.76      150  |   -1.56 3077 |   -0.20 1914 |  -17.05 2935 |  A&M-Corpus Christi
2868  Caleb Crawford            =  -1.76      166  |   -0.39 2147 |   -1.37 3006 |   -9.70 2501 |  Maine
2869  Dan Civello               =  -1.76      111  |   -0.66 2429 |   -1.10 2848 |  -13.37 2742 |  Dartmouth
2870  Tycen McDaniels           =  -1.76      151  |   -0.94 2699 |   -0.82 2606 |   -7.26 2285 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Hunter Caldwell           =  -1.76      188  |   -0.74 2509 |   -1.02 2780 |  -14.25 2799 |  Northern Colo.
2872  Brady Loughlin            =  -1.76      270  |   -1.03 2764 |   -0.74 2528 |   -5.48 2125 |  Brown
2873  Mark Lavrenov             =  -1.77      192  |   -1.31 2956 |   -0.45 2219 |  -11.87 2662 |  New Mexico St.
2874  Jayden Mott               =  -1.77      132  |   -1.17 2864 |   -0.60 2386 |  -15.94 2879 |  Central Conn. St.
2875  Kobe Edwards              =  -1.77       82  |   -0.65 2422 |   -1.12 2867 |  -13.61 2763 |  Col. of Charleston
2876  Deshawn Jean-Charles      =  -1.78      104  |   -0.74 2511 |   -1.04 2792 |  -15.96 2880 |  LIU
2877  Ben Eisendrath            =  -1.78      259  |   -1.04 2771 |   -0.74 2539 |  -11.56 2642 |  Harvard
2878  Jalyn Patterson           =  -1.78      249  |   -1.64 3106 |   -0.14 1836 |   -9.46 2482 |  USC Upstate
2879  Dehrio McCaskill          =  -1.78      193  |   -0.98 2725 |   -0.81 2594 |  -12.73 2708 |  SIUE
2880  Rajan Roberts             =  -1.78      124  |   -0.57 2317 |   -1.22 2918 |   -6.25 2189 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Cam Cole                  =  -1.78      209  |   -2.43 3255 |   +0.65  856 |  -13.35 2740 |  Navy
2882  AJ Dent                   =  -1.78      248  |   -2.08 3214 |   +0.30 1275 |  -10.79 2582 |  Nicholls
2883  Jah'Likai King            =  -1.79      218  |   -0.05 1726 |   -1.74 3148 |   -9.01 2445 |  Little Rock
2884  Bradley Ballinger         =  -1.79       65  |   -0.47 2232 |   -1.32 2976 |  -24.41 3158 |  New Haven
2885  DeAndre Lewis             =  -1.79      111  |   -0.46 2226 |   -1.32 2983 |   -9.79 2509 |  Purdue Fort Wayne
2886  Oswin Erhunmwunse         =  -1.79      123  |   -1.00 2740 |   -0.79 2578 |   -4.46 2027 |  Creighton
2887  Darren Williams           =  -1.79      180  |   -1.27 2931 |   -0.52 2293 |   -9.78 2507 |  FGCU
2888  Sean Morgan               =  -1.79      114  |   -0.60 2352 |   -1.19 2902 |  -27.57 3211 |  Stetson
2889  Tyler Jones               =  -1.80      336  |   -1.87 3176 |   +0.08 1583 |   -6.79 2242 |  UAlbany
2890  Always Wright             =  -1.80      115  |   -0.01 1684 |   -1.79 3161 |  -13.90 2782 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Chris Komin               =  -1.81      242  |   +0.29 1345 |   -2.10 3226 |  -14.09 2792 |  Northern Ariz.
2892  Maleek Arington           =  -1.82      162  |   -0.98 2731 |   -0.83 2617 |   +0.06 1596 |  Seattle U
2893  Will Gerdes               =  -1.82      107  |   -0.81 2580 |   -1.01 2774 |  -17.62 2948 |  UNI
2894  Jaxon Olvera              =  -1.82      239  |   -0.46 2219 |   -1.36 3000 |   -8.52 2401 |  Portland
2895  Cameron Johnson           =  -1.82      223  |   -1.93 3190 |   +0.10 1544 |  -16.15 2888 |  Mercyhurst
2896  Tayeshawn Cunningham-Pemb =  -1.82      198  |   -1.08 2797 |   -0.75 2544 |   -8.51 2400 |  Quinnipiac
2897  Shay Stephens             =  -1.82      197  |   -0.62 2384 |   -1.20 2908 |  -13.40 2746 |  Western Ill.
2898  Keith Richard             =  -1.83      190  |   -1.52 3052 |   -0.31 2049 |   -8.16 2369 |  Morgan St.
2899  Fazl Oshodi               =  -1.83      157  |   -0.97 2718 |   -0.86 2642 |   -5.57 2137 |  Marshall
2900  Antoine Shannon           =  -1.84      128  |   -1.55 3071 |   -0.29 2013 |  -15.67 2860 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Xavier Thomas             =  -1.84      211  |   -2.70 3270 |   +0.86  668 |  -13.79 2774 |  Saint Peter's
2902  Ollie Engen               =  -1.84      354  |   -1.12 2833 |   -0.72 2512 |   -5.08 2084 |  UAlbany
2903  Terrence Hampton Jr.      =  -1.85      101  |   -0.65 2415 |   -1.20 2909 |  -21.85 3098 |  Alabama St.
2904  Bryce James               =  -1.85       65  |   -0.33 2079 |   -1.51 3069 |   -2.67 1852 |  Arizona
2905  Delang Muon               =  -1.85      188  |   -1.03 2769 |   -0.81 2600 |   -2.35 1826 |  Arkansas St.
2906  Darrae Goodwin            =  -1.85      245  |   -1.46 3027 |   -0.39 2150 |  -15.56 2857 |  UIW
2907  Jaxson Fugate             =  -1.85       65  |   -0.90 2658 |   -0.95 2720 |  -17.74 2954 |  Southern Ill.
2908  Bobby Gardner             =  -1.86      250  |   -1.20 2885 |   -0.66 2449 |  -20.77 3060 |  UMES
2909  Keziah Ekissi             =  -1.86      193  |   -0.77 2544 |   -1.08 2834 |   -7.00 2261 |  CSUN
2910  Or Faran Frenkel          =  -1.86       66  |   -1.57 3083 |   -0.29 2017 |  -31.12 3239 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Halon Rawlins             =  -1.86      179  |   -1.55 3069 |   -0.32 2054 |   -3.61 1948 |  Fairfield
2912  Anthony Breland           =  -1.87      112  |   -0.77 2543 |   -1.10 2844 |  -21.31 3078 |  Southern Utah
2913  Parrish Edmond, Jr.       =  -1.88      128  |   -1.36 2983 |   -0.51 2286 |  -10.21 2539 |  Siena
2914  Cole Scherer              =  -1.88      195  |   -1.59 3088 |   -0.29 2015 |  -18.82 2999 |  Eastern Wash.
2915  Cade Orness               =  -1.88      114  |   -1.35 2978 |   -0.53 2307 |  -17.57 2946 |  Mount St. Mary's
2916  Eltramon Smith            =  -1.88      327  |   -0.48 2244 |   -1.40 3019 |   -5.28 2099 |  Ga. Southern
2917  CJ Geathers               =  -1.88      120  |   +0.97  694 |   -2.85 3277 |   -5.73 2151 |  Arkansas St.
2918  Nehemiah Turner           =  -1.88       83  |   -1.21 2898 |   -0.67 2456 |  -23.62 3144 |  Jacksonville
2919  Dennis Evans              =  -1.88      100  |   -1.14 2844 |   -0.75 2543 |   +0.22 1585 |  Oregon St.
2920  Kase Wynott               =  -1.88      201  |   -0.58 2329 |   -1.31 2972 |  -10.49 2562 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Cornelius Robinson Jr.    =  -1.89      131  |   -1.17 2869 |   -0.72 2504 |  -19.17 3011 |  Hampton
2922  Khalon Hudson             =  -1.89       76  |   -0.64 2405 |   -1.25 2942 |  -24.78 3166 |  Presbyterian
2923  Jayden Williams           =  -1.89      272  |   -1.34 2972 |   -0.55 2339 |  -16.90 2922 |  Bucknell
2924  Kobe Butler               =  -1.89       76  |   -0.80 2572 |   -1.09 2838 |  -29.33 3227 |  Jackson St.
2925  Aaron Bliss               =  -1.89      106  |   -0.42 2172 |   -1.48 3051 |  -21.24 3075 |  Utah Tech
2926  Jalen Griffith            =  -1.90      140  |   -1.26 2923 |   -0.64 2426 |  -21.48 3082 |  Eastern Wash.
2927  Angel Montas Jr.          =  -1.90      232  |   -0.57 2324 |   -1.33 2986 |   -9.50 2490 |  Toledo
2928  Keon Mitchell             =  -1.91      144  |   -1.28 2936 |   -0.62 2416 |  -21.91 3100 |  Norfolk St.
2929  D'Andre Harrison          =  -1.91      157  |   -1.21 2894 |   -0.70 2495 |  -20.12 3037 |  Loyola Maryland
2930  Garrett Shoemaker         =  -1.91      193  |   +0.02 1641 |   -1.93 3196 |  -15.69 2864 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Wilguens Junior Exacte    =  -1.91      239  |   -0.86 2623 |   -1.05 2812 |  -11.96 2673 |  Mount St. Mary's
2932  James Evans Jr.           =  -1.91       91  |   -1.82 3160 |   -0.10 1797 |  -16.53 2905 |  UC Riverside
2933  Vasean Allette            =  -1.92      230  |   -1.29 2939 |   -0.63 2424 |  -14.12 2793 |  LIU
2934  Jacob Wassler             =  -1.92      244  |   -0.11 1797 |   -1.82 3166 |  -11.81 2658 |  Bellarmine
2935  DJ Davis                  =  -1.93      153  |   -1.01 2750 |   -0.92 2697 |  -23.33 3137 |  Jackson St.
2936  Zavier Fitch              =  -1.93      137  |   -0.35 2106 |   -1.57 3087 |  -13.83 2777 |  UNC Greensboro
2937  John Awoke                =  -1.93      155  |   -0.11 1799 |   -1.82 3167 |  -11.32 2621 |  Morgan St.
2938  Matar Diop                =  -1.93       77  |   -1.19 2878 |   -0.74 2541 |  -27.96 3214 |  Lindenwood
2939  Coen Collier              =  -1.93      144  |   -1.90 3184 |   -0.03 1726 |  -12.84 2715 |  USC Upstate
2940  Guzman Vasilic            =  -1.93      178  |   -0.13 1829 |   -1.81 3165 |  -15.08 2833 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Julius Gizzi              =  -1.94      160  |   -0.27 2001 |   -1.67 3126 |  -15.85 2873 |  Bellarmine
2942  Ezenwa Nwakamma           =  -1.94      111  |   -0.70 2469 |   -1.24 2934 |  -19.54 3020 |  LSU New Orleans
2943  Cayden Ward               =  -1.94      153  |   -0.80 2569 |   -1.14 2877 |  -16.96 2926 |  Cal Poly
2944  Paul McMillan IV          =  -1.94      161  |   -0.95 2706 |   -0.99 2755 |  -18.32 2976 |  Alabama St.
2945  Shaedon Simpson           =  -1.94       98  |   -1.04 2772 |   -0.91 2686 |  -19.95 3034 |  Saint Peter's
2946  Magnus Entenmann          =  -1.94      195  |   -0.44 2197 |   -1.50 3065 |  -24.65 3162 |  Stetson
2947  Greg Grays Jr.            =  -1.94      111  |   -0.94 2701 |   -1.00 2767 |  -23.60 3142 |  Detroit Mercy
2948  Gideon Ekukwai            =  -1.94      124  |   -1.08 2804 |   -0.86 2638 |  -13.58 2760 |  Delaware St.
2949  Chris Eagan               =  -1.94       65  |   -0.99 2738 |   -0.95 2722 |  -19.64 3022 |  American
2950  DeAndre Williams          =  -1.95      322  |   -0.96 2712 |   -0.99 2750 |   -8.68 2419 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  KJ Tenner                 =  -1.95      250  |   -0.61 2362 |   -1.34 2990 |   -4.00 1979 |  UTSA
2952  Ryan Archey               =  -1.95       90  |   -0.46 2212 |   -1.50 3063 |  -22.29 3111 |  N.C. Central
2953  Isaac Palmer              =  -1.96       82  |   -1.09 2807 |   -0.87 2646 |  -25.32 3179 |  Idaho St.
2954  Roderick Williams Jr      =  -1.96      107  |   -0.54 2292 |   -1.42 3027 |  -13.26 2735 |  South Alabama
2955  Noah Collier              =  -1.96      195  |   -0.58 2336 |   -1.37 3008 |   -6.89 2253 |  La Salle
2956  Caleb McAbee              =  -1.96       84  |   -1.07 2791 |   -0.89 2666 |  -19.16 3010 |  Campbell
2957  Camaren Sparrow           =  -1.96      215  |   -2.03 3209 |   +0.07 1590 |  -21.72 3090 |  Coppin St.
2958  Reece Hagy                =  -1.96       88  |   -1.11 2829 |   -0.85 2629 |  -15.60 2859 |  IU Indy
2959  Collin Tanner             =  -1.96       89  |   -1.16 2855 |   -0.80 2589 |  -12.74 2709 |  Richmond
2960  Daveyon Lydner            =  -1.96       95  |   -0.96 2711 |   -1.00 2764 |  -25.80 3188 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Jon Carroll               =  -1.96      239  |   -0.91 2667 |   -1.05 2809 |   -6.13 2181 |  Drake
2962  Quaran McPherson          =  -1.97      182  |   -1.06 2784 |   -0.91 2685 |  -18.95 3004 |  ULM
2963  Aaron Davis               =  -1.97      111  |   -2.01 3204 |   +0.04 1618 |  -22.01 3103 |  Hampton
2964  Arman Madi                =  -1.97       85  |   -1.38 2993 |   -0.60 2385 |  -20.68 3057 |  Sacramento St.
2965  Omer Hamama               =  -1.98      102  |   -1.01 2747 |   -0.97 2741 |  -16.01 2883 |  Eastern Ky.
2966  Ethan Blackmon            =  -1.98       88  |   -1.45 3024 |   -0.53 2317 |  -17.66 2950 |  Louisiana Tech
2967  Isaac Johnson             =  -1.99      119  |   -1.63 3099 |   -0.36 2124 |  -15.89 2875 |  Manhattan
2968  David Burnett             =  -2.00      249  |   -0.92 2684 |   -1.07 2828 |  -12.38 2685 |  Navy
2969  Emil Skytta               =  -2.00      126  |   -1.41 3005 |   -0.59 2383 |  -14.60 2817 |  Portland St.
2970  Xander Wedlow             =  -2.00      103  |   -1.51 3050 |   -0.49 2258 |  -25.75 3186 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Kaden Brown               =  -2.01      231  |   -2.33 3248 |   +0.33 1232 |  -12.80 2712 |  Southern Ind.
2972  Jonathan Noudjihidi       =  -2.01       72  |   -1.58 3085 |   -0.43 2195 |  -24.92 3171 |  Saint Peter's
2973  Truman Byrne              =  -2.01      191  |   -0.52 2277 |   -1.48 3054 |  -18.35 2977 |  Lipscomb
2974  Jamai Felt                =  -2.01       85  |   -0.91 2670 |   -1.10 2845 |  -18.04 2968 |  Little Rock
2975  Baasil Saunders           =  -2.01      171  |   -2.25 3239 |   +0.24 1347 |  -23.89 3149 |  Coppin St.
2976  Brock Scholl              =  -2.01       83  |   -1.09 2808 |   -0.93 2701 |  -22.79 3126 |  Omaha
2977  Max Frazier               =  -2.02      197  |   -1.84 3163 |   -0.19 1889 |  -17.00 2932 |  Hampton
2978  Campbell Blogg            =  -2.02       75  |   -2.15 3225 |   +0.13 1511 |  -28.02 3216 |  Northern Colo.
2979  Rich Brisco               =  -2.03      252  |   -1.19 2879 |   -0.84 2621 |  -18.39 2982 |  Rider
2980  Luca Soroa Schaller       =  -2.03      315  |   -0.43 2181 |   -1.61 3102 |  -16.52 2904 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Yesan Warren              =  -2.04      106  |   -1.56 3078 |   -0.47 2238 |  -19.23 3014 |  Southern Ind.
2982  Jaden Vance               =  -2.04       91  |   -0.03 1705 |   -2.01 3215 |  -16.75 2918 |  UC San Diego
2983  Thomas Duchamp            =  -2.04      165  |   -1.33 2967 |   -0.71 2500 |  -15.53 2855 |  East Texas A&M
2984  Dante Kearse              =  -2.04      160  |   +0.07 1583 |   -2.12 3234 |  -17.65 2949 |  Queens (NC)
2985  Deandre Jones             =  -2.05      118  |   -1.70 3125 |   -0.34 2090 |  -22.68 3121 |  Cleveland St.
2986  Jaden Schutt              =  -2.05      286  |   -0.96 2717 |   -1.08 2833 |   -8.78 2426 |  Kansas St.
2987  Fontaine Williams, Jr.    =  -2.05      200  |   -0.92 2681 |   -1.13 2875 |  -16.22 2893 |  Southeast Mo. St.
2988  Kevin McCarthy            =  -2.05      161  |   -0.71 2482 |   -1.34 2991 |  -15.11 2837 |  Army West Point
2989  Drey Carter               =  -2.06      122  |   -0.11 1790 |   -1.95 3201 |  -21.32 3079 |  North Ala.
2990  Rayzhon Bergersen         =  -2.07      143  |   -1.49 3040 |   -0.58 2369 |   -2.86 1873 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Isaiah Griffin            =  -2.08      255  |   -1.43 3014 |   -0.65 2444 |  -20.52 3051 |  UMES
2992  Jayden Joseph             =  -2.08      132  |   -1.32 2962 |   -0.76 2551 |  -23.60 3143 |  Florida A&M
2993  Zion Pipkin               =  -2.08      156  |   -1.54 3061 |   -0.55 2334 |  -16.38 2899 |  Sam Houston
2994  Ryan Williams             =  -2.08       88  |   -0.69 2455 |   -1.39 3018 |  -20.14 3039 |  Northeastern
2995  Tanner Thomas             =  -2.09      213  |   -1.13 2838 |   -0.96 2732 |  -12.39 2688 |  Hofstra
2996  Kyrell Shaw               =  -2.10      105  |   -0.90 2653 |   -1.20 2912 |  -22.49 3115 |  Morehead St.
2997  Chol Machot               =  -2.10       98  |   -1.28 2934 |   -0.82 2609 |   -7.39 2302 |  Georgetown
2998  Xavier Abreu              =  -2.10      156  |   -0.42 2179 |   -1.68 3131 |   -6.67 2232 |  Col. of Charleston
2999  Isaiah Dorceus            =  -2.11      114  |   -1.53 3058 |   -0.59 2377 |  -23.86 3146 |  Milwaukee
3000  Maxime Carrio             =  -2.11       82  |   -1.08 2801 |   -1.03 2789 |  -22.27 3109 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Emmett Marquardt          =  -2.12      229  |   -1.45 3026 |   -0.67 2453 |  -18.38 2981 |  Eastern Wash.
3002  Raysean Johnson           =  -2.12      142  |   -1.34 2971 |   -0.78 2575 |  -18.72 2996 |  FDU
3003  Jackson Furman            =  -2.13      209  |   -0.74 2506 |   -1.39 3016 |  -16.28 2895 |  Southeastern La.
3004  Khayri Dunn               =  -2.13      171  |   -0.06 1746 |   -2.06 3221 |  -15.42 2849 |  UNC Asheville
3005  Kieran Mullen             =  -2.13      130  |   -1.92 3189 |   -0.21 1927 |   -8.32 2381 |  Fla. Atlantic
3006  Jaylin Payne              =  -2.13       89  |   -1.42 3013 |   -0.71 2498 |  -13.03 2724 |  FIU
3007  Nasir Muhammad            =  -2.14      180  |   -1.79 3151 |   -0.35 2105 |   -8.92 2439 |  Delaware St.
3008  Cortez Graham-Howard      =  -2.14       95  |   -0.76 2533 |   -1.38 3015 |  -25.75 3187 |  North Ala.
3009  Daniel Johnson            =  -2.14      175  |   -0.44 2198 |   -1.70 3139 |  -19.14 3009 |  Bethune-Cookman
3010  Jeromy Davis              =  -2.15      189  |   -0.70 2466 |   -1.45 3039 |   -9.53 2491 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Drew Fuquay               =  -2.16      116  |   -1.64 3102 |   -0.52 2296 |  -21.43 3080 |  Coastal Carolina
3012  Cole Edelen               =  -2.16      125  |   -1.97 3198 |   -0.19 1903 |   -7.02 2262 |  Fairfield
3013  Myles Parker              =  -2.17      132  |   -2.26 3241 |   +0.09 1560 |  -11.76 2657 |  Marist
3014  Justin Jones              =  -2.17      212  |   -2.14 3222 |   -0.03 1725 |  -19.78 3028 |  Norfolk St.
3015  Kam Wylie                 =  -2.18       93  |   -1.20 2892 |   -0.97 2740 |  -27.49 3210 |  Rider
3016  Shelton Henton            =  -2.18      152  |   -0.87 2632 |   -1.31 2973 |  -10.52 2566 |  Lafayette
3017  Eddie Placer              =  -2.18      189  |   -0.85 2615 |   -1.33 2985 |  -13.66 2768 |  North Florida
3018  Johann Pautsch            =  -2.18      107  |   -1.30 2944 |   -0.88 2655 |  -21.59 3086 |  Southern Ind.
3019  Dywane Chess              =  -2.18      233  |   -1.09 2812 |   -1.09 2841 |   -8.09 2364 |  Marist
3020  Ryan Pettis               =  -2.19      119  |   -1.68 3118 |   -0.50 2270 |  -29.20 3226 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Anthony Arrington, Jr.    =  -2.19      213  |   -0.92 2674 |   -1.27 2956 |  -13.18 2730 |  Mount St. Mary's
3022  Jacob Daniels             =  -2.19      251  |   -0.53 2281 |   -1.66 3120 |  -10.42 2556 |  Wofford
3023  Jovan Ristic              =  -2.19      212  |   -1.36 2982 |   -0.83 2614 |  -16.01 2884 |  UMBC
3024  Jake Lemelman             =  -2.19      262  |   -1.21 2895 |   -0.98 2747 |  -16.98 2928 |  Mercyhurst
3025  Hussain Williams          =  -2.19      116  |   -1.60 3091 |   -0.60 2389 |  -25.86 3190 |  Coppin St.
3026  Rontavious Blackshear     =  -2.20      103  |   -1.15 2851 |   -1.05 2804 |  -20.55 3052 |  Niagara
3027  Marsai Mason              =  -2.21      185  |   -2.18 3230 |   -0.02 1710 |  -15.10 2835 |  Lindenwood
3028  Ethan Duncan              =  -2.22      179  |   -1.08 2799 |   -1.14 2878 |   -8.91 2438 |  California Baptist
3029  Jack Sullivan             =  -2.23      241  |   -1.16 2858 |   -1.06 2823 |  -11.39 2629 |  Yale
3030  Abdullah Amzil            =  -2.24      130  |   -1.51 3047 |   -0.73 2526 |  -21.81 3094 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Jonas Zilinskas           =  -2.24      118  |   -0.67 2440 |   -1.57 3086 |  -13.81 2776 |  California Baptist
3032  Brett Wright              =  -2.25      152  |   -0.51 2268 |   -1.74 3147 |  -13.22 2732 |  Long Beach St.
3033  Michael Collins           =  -2.25      104  |   -0.64 2409 |   -1.60 3099 |   -7.55 2323 |  Lamar University
3034  Luke Kearney              =  -2.25      143  |   -0.49 2257 |   -1.75 3152 |  -16.46 2901 |  Portland St.
3035  Seth Brown                =  -2.25      180  |   -1.51 3046 |   -0.74 2540 |  -20.16 3040 |  Gardner-Webb
3036  Pearse McGuinn            =  -2.26      105  |   -0.04 1722 |   -2.21 3241 |  -25.84 3189 |  Stonehill
3037  Chris Arias               =  -2.27      221  |   -0.17 1876 |   -2.11 3230 |  -11.95 2671 |  Wofford
3038  Sayed Sayed               =  -2.27      141  |   -2.59 3265 |   +0.32 1242 |  -24.66 3163 |  Texas Southern
3039  Elijah Mitchell           =  -2.28      197  |   -1.74 3136 |   -0.54 2329 |  -24.82 3167 |  Prairie View
3040  Andrew Nagy               =  -2.29      191  |   -1.07 2794 |   -1.22 2921 |  -14.37 2806 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Sean Griffin              =  -2.29      116  |   -1.85 3167 |   -0.44 2211 |  -20.68 3059 |  Navy
3042  Ace Flagg                 =  -2.29      288  |   -1.55 3070 |   -0.74 2532 |  -10.00 2522 |  Maine
3043  Jakai Sanders             =  -2.29      195  |   -1.55 3072 |   -0.74 2533 |  -18.91 3002 |  Monmouth
3044  Ace Valentine             =  -2.30      196  |   -0.77 2541 |   -1.53 3072 |  -18.57 2988 |  Robert Morris
3045  Jordan Pennick            =  -2.30      243  |   -1.15 2853 |   -1.15 2883 |  -10.72 2577 |  Navy
3046  Daniel Ntambwe            =  -2.31      135  |   -1.24 2908 |   -1.07 2824 |  -26.14 3193 |  Eastern Ill.
3047  Warren Marshall IV        =  -2.31      228  |   -1.12 2832 |   -1.19 2900 |  -19.77 3027 |  Oakland
3048  Xavier Spencer            =  -2.31      232  |   -1.73 3133 |   -0.58 2365 |  -13.31 2736 |  Lindenwood
3049  Aaron Powell              =  -2.31      157  |   -1.64 3103 |   -0.67 2455 |  -19.42 3018 |  Weber St.
3050  Caleb Cameron             =  -2.32      218  |   -0.32 2058 |   -2.00 3214 |  -26.44 3198 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Mike James                =  -2.33      121  |   -0.86 2622 |   -1.47 3048 |  -25.00 3172 |  Alabama St.
3052  Rob Diaz III              =  -2.33      267  |   -0.25 1984 |   -2.08 3225 |  -11.89 2664 |  North Dakota St.
3053  Jess Esso Essis           =  -2.33      185  |   -1.79 3152 |   -0.54 2332 |  -15.78 2869 |  Cal Poly
3054  Kendall Blue              =  -2.34      146  |   -0.67 2438 |   -1.67 3122 |   -8.97 2442 |  St. Thomas (MN)
3055  Titas Sargiunas           =  -2.34      283  |   -1.11 2830 |   -1.23 2927 |  -12.97 2720 |  Lipscomb
3056  Derrian Ford              =  -2.35      229  |   -0.56 2311 |   -1.80 3163 |   -8.20 2371 |  Temple
3057  Cam Amboree               =  -2.36      101  |   -1.10 2816 |   -1.27 2954 |  -36.40 3264 |  Southern U.
3058  Saxby Sunderland          =  -2.36      194  |   -1.27 2930 |   -1.09 2837 |  -27.98 3215 |  Alcorn
3059  Ty Francis                =  -2.37      252  |   -2.20 3234 |   -0.17 1874 |  -12.98 2723 |  Le Moyne
3060  Petar Ivancic             =  -2.38      118  |   -1.71 3129 |   -0.67 2454 |  -10.17 2537 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Keenan Garner             =  -2.38      237  |   -0.01 1687 |   -2.37 3262 |  -11.93 2669 |  Central Mich.
3062  Deven Bates               =  -2.38       92  |   -1.15 2852 |   -1.23 2929 |  -19.00 3005 |  Louisiana Tech
3063  Nasir Washington          =  -2.39       67  |   -1.36 2985 |   -1.03 2781 |  -38.79 3272 |  Rider
3064  Jayden Moore              =  -2.39      149  |   -1.83 3162 |   -0.56 2347 |  -12.89 2718 |  North Dakota
3065  John St. Germain III      =  -2.40      131  |   -2.22 3238 |   -0.18 1886 |  -20.61 3054 |  Holy Cross
3066  Joel Cwik                 =  -2.41      116  |   -1.75 3139 |   -0.66 2446 |  -23.07 3135 |  Winthrop
3067  Jamyron Keller            =  -2.42      169  |   -1.41 3006 |   -1.01 2771 |  -16.54 2908 |  Louisiana
3068  Jayden Kelsey             =  -2.42      156  |   -1.21 2899 |   -1.20 2910 |  -11.90 2665 |  Binghamton
3069  John Roland               =  -2.43       84  |   -0.73 2497 |   -1.70 3140 |  -23.87 3148 |  William & Mary
3070  London Maiden             =  -2.43      194  |   -1.74 3134 |   -0.70 2485 |  -21.15 3071 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Daniel Michelini-Jackson  =  -2.44      167  |   -1.18 2875 |   -1.26 2949 |  -18.72 2997 |  A&M-Corpus Christi
3072  Christian Valarezo        =  -2.44      131  |   -0.46 2224 |   -1.98 3210 |  -19.31 3016 |  West Florida
3073  Sean Van Dorn Jr.         =  -2.44       78  |   -0.22 1948 |   -2.22 3243 |  -43.03 3280 |  Southern U.
3074  Kenneth Chime             =  -2.44      206  |   -0.49 2253 |   -1.95 3202 |  -16.54 2909 |  West Ga.
3075  Yanis Ndjonga             =  -2.45      204  |   -1.66 3113 |   -0.78 2573 |  -16.27 2894 |  Southeastern La.
3076  Jordan Lowery             =  -2.45      162  |   -1.17 2868 |   -1.28 2959 |  -20.47 3049 |  Cleveland St.
3077  Favour Aire               =  -2.45       85  |   -1.60 3090 |   -0.85 2635 |  -34.51 3257 |  Coppin St.
3078  Geoff Sprouse             =  -2.46      238  |   -1.36 2986 |   -1.10 2842 |  -17.84 2959 |  Mercyhurst
3079  Ewan Steele               =  -2.46      121  |   -2.18 3229 |   -0.28 2010 |  -25.70 3184 |  Stonehill
3080  Aris Rodriguez            =  -2.46      176  |   -1.75 3141 |   -0.71 2496 |  -18.19 2974 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Ahmad Torrence            =  -2.47      103  |   -1.93 3192 |   -0.53 2321 |  -26.83 3204 |  Norfolk St.
3082  Jahmari Hamilton-Brown    =  -2.47      122  |   -1.32 2965 |   -1.15 2887 |  -43.50 3281 |  Ark.-Pine Bluff
3083  Olavi Suutela             =  -2.48      100  |   -0.56 2316 |   -1.91 3190 |  -16.47 2902 |  UC San Diego
3084  Trey Simpson              =  -2.48      115  |   -1.70 3123 |   -0.78 2566 |  -14.23 2797 |  Kennesaw St.
3085  Miles Webb                =  -2.48      198  |   -0.88 2638 |   -1.60 3100 |  -13.57 2759 |  USC Upstate
3086  Nick Richart              =  -2.49      112  |   -1.28 2933 |   -1.21 2915 |  -14.64 2818 |  California Baptist
3087  Cham Okey                 =  -2.50      204  |   -1.26 2920 |   -1.25 2940 |  -16.18 2892 |  LSU New Orleans
3088  Sebastien Emenalo         =  -2.51      127  |   -2.02 3205 |   -0.49 2260 |  -25.12 3177 |  Loyola Maryland
3089  Kelcy Phipps              =  -2.51      223  |   -1.39 2998 |   -1.12 2869 |  -13.05 2725 |  UNC Asheville
3090  Luke Jungers              =  -2.52      178  |   -1.68 3116 |   -0.84 2620 |  -11.43 2632 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Adam Boyd                 =  -2.52      166  |   -1.43 3016 |   -1.10 2846 |  -12.40 2689 |  Louisiana Tech
3092  John Broom                =  -2.53      273  |   +0.35 1283 |   -2.88 3279 |   -7.38 2300 |  Vermont
3093  Yoro Diallo               =  -2.53       68  |   -1.88 3177 |   -0.65 2438 |  -20.56 3053 |  Notre Dame
3094  Andrew Austin             =  -2.53       69  |   -2.00 3203 |   -0.53 2318 |  -40.77 3276 |  Eastern Ill.
3095  J.C. Riley Jr.            =  -2.54       79  |   -0.43 2188 |   -2.11 3229 |  -31.84 3245 |  Norfolk St.
3096  Michael Wilson Jr.        =  -2.55      312  |   -1.17 2861 |   -1.38 3013 |  -14.28 2802 |  Canisius
3097  Andre Pasha               =  -2.55      243  |   -1.91 3187 |   -0.64 2427 |  -10.21 2541 |  Bryant
3098  Ayden Carter              =  -2.55      194  |   -0.25 1976 |   -2.31 3254 |  -21.07 3068 |  Detroit Mercy
3099  Alphonzo Billups III      =  -2.56      269  |   -1.10 2820 |   -1.46 3046 |   -7.34 2295 |  Longwood
3100  Joshua DeCady             =  -2.56      212  |   -1.24 2906 |   -1.32 2979 |  -13.37 2743 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Dom Clay                  =  -2.56      157  |   -2.20 3233 |   -0.36 2118 |  -17.77 2955 |  Lindenwood
3102  Denver Anglin             =  -2.57      247  |   -0.95 2707 |   -1.62 3107 |   -9.75 2503 |  Merrimack
3103  Royal Blue Smith          =  -2.57      122  |   -0.60 2356 |   -1.97 3207 |  -10.49 2563 |  Arkansas St.
3104  Camden Thompson           =  -2.57      212  |   -0.82 2589 |   -1.75 3151 |  -22.66 3119 |  Oakland
3105  Trenton Walters           =  -2.58       93  |   -1.86 3173 |   -0.72 2510 |  -25.92 3191 |  Niagara
3106  Jacoi Hutchinson          =  -2.58      279  |   -1.46 3030 |   -1.12 2865 |  -11.60 2645 |  Troy
3107  Tayshaun Wells            =  -2.58      152  |   -0.94 2700 |   -1.64 3115 |  -23.54 3141 |  Gardner-Webb
3108  Kyle Morgan               =  -2.58      174  |   -1.18 2877 |   -1.40 3023 |  -16.17 2891 |  Winthrop
3109  Bahsil Laster             =  -2.59      290  |   -1.48 3036 |   -1.11 2860 |  -18.09 2972 |  Norfolk St.
3110  Khalil Badru              =  -2.59      162  |   -0.25 1978 |   -2.35 3260 |  -12.58 2699 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Roman Miller              =  -2.60       77  |   -0.97 2720 |   -1.63 3111 |  -37.76 3271 |  Stetson
3112  Marcus Hall               =  -2.60      276  |   -0.49 2249 |   -2.11 3233 |  -12.32 2681 |  Green Bay
3113  Jordan Muller             =  -2.60      268  |   -0.90 2654 |   -1.70 3142 |   -7.55 2322 |  California Baptist
3114  Zach Kraft                =  -2.61      217  |   -0.64 2402 |   -1.97 3208 |   -8.88 2436 |  North Dakota
3115  Kedrick Osby              =  -2.61      187  |   -1.55 3073 |   -1.06 2815 |  -18.58 2989 |  LSU New Orleans
3116  Ibrahima Traore           =  -2.61      170  |   -2.26 3240 |   -0.36 2110 |  -12.36 2683 |  Morgan St.
3117  Andrew Crawford           =  -2.61      186  |   -2.12 3218 |   -0.50 2267 |  -17.80 2957 |  Northern Colo.
3118  Papa Kounta               =  -2.62       84  |   -1.05 2781 |   -1.56 3085 |  -23.39 3140 |  UAlbany
3119  Jackson Seastrunk         =  -2.63      107  |   -0.71 2476 |   -1.92 3191 |  -19.96 3035 |  Bradley
3120  Devon Malcolm             =  -2.64      139  |   -3.19 3279 |   +0.55  975 |  -15.01 2830 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Devin Booker              =  -2.65      172  |   -0.90 2651 |   -1.75 3153 |  -13.81 2775 |  La Salle
3122  Jalen Calloway            =  -2.65      183  |   -0.41 2170 |   -2.24 3246 |  -26.83 3203 |  Eastern Ill.
3123  Julien Smith              =  -2.65       77  |   -3.10 3277 |   +0.45 1094 |  -28.20 3218 |  Mount St. Mary's
3124  Jo Van Buggenhout         =  -2.66       92  |   -1.54 3067 |   -1.11 2857 |  -21.71 3088 |  Sacred Heart
3125  Devon Arlington           =  -2.66      207  |   -2.16 3227 |   -0.50 2274 |  -16.97 2927 |  Stonehill
3126  Nassim Mashhour           =  -2.68      354  |   -0.34 2089 |   -2.33 3259 |  -19.84 3031 |  Oakland
3127  Cam Estevez               =  -2.68      181  |   -2.02 3208 |   -0.65 2445 |  -29.53 3228 |  Wagner
3128  Kyle Pock                 =  -2.68       73  |   -1.01 2753 |   -1.67 3130 |  -27.13 3207 |  UNI
3129  Trent Edwards             =  -2.69      218  |   -3.00 3276 |   +0.31 1253 |  -11.04 2601 |  Morgan St.
3130  Justin Page               =  -2.69      143  |   -0.42 2176 |   -2.27 3251 |  -32.25 3246 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Chandler Davis            =  -2.70      126  |   -1.27 2925 |   -1.43 3031 |  -28.41 3222 |  Florida A&M
3132  Trevor Hennig             =  -2.70      165  |   -1.09 2806 |   -1.61 3105 |  -11.09 2605 |  ETSU
3133  Jamie Phillips Jr.        =  -2.71      207  |   +0.31 1328 |   -3.02 3283 |  -19.84 3030 |  Jacksonville
3134  Nigel Thomas              =  -2.71      126  |   -1.47 3033 |   -1.24 2937 |  -35.39 3261 |  Alcorn
3135  Devin Dinkins             =  -2.71      100  |   -1.68 3115 |   -1.04 2791 |  -19.18 3012 |  Delaware
3136  Dyllan Thompson           =  -2.71      119  |   -0.60 2359 |   -2.11 3232 |  -25.10 3175 |  Weber St.
3137  Victor Vanderstraeten     =  -2.71      322  |   -1.13 2841 |   -1.58 3089 |  -14.14 2794 |  NJIT
3138  Deondrea Lindsey          =  -2.72      140  |   -1.40 3004 |   -1.31 2975 |  -24.29 3155 |  Tennessee St.
3139  Luke Soden                =  -2.73      218  |   -0.09 1769 |   -2.64 3275 |  -19.52 3019 |  Bucknell
3140  JJ Starling               =  -2.73      221  |   -1.61 3094 |   -1.12 2864 |  -13.90 2783 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Eddie Cooke III           =  -2.75      164  |   -2.85 3272 |   +0.10 1552 |  -20.96 3065 |  Robert Morris
3142  Jude Haigh                =  -2.76      141  |   -1.32 2964 |   -1.44 3037 |  -22.70 3124 |  Holy Cross
3143  Nick Jones                =  -2.76      148  |   -0.92 2687 |   -1.84 3172 |  -21.81 3095 |  LSU New Orleans
3144  Dramane Camara            =  -2.76      193  |   -1.18 2873 |   -1.59 3092 |  -21.56 3085 |  Norfolk St.
3145  Josiah Coleman            =  -2.77      220  |   -3.69 3286 |   +0.93  614 |   -7.53 2319 |  New Hampshire
3146  Braylon Jackson           =  -2.78       68  |   -1.56 3080 |   -1.22 2917 |  -31.65 3243 |  South Carolina St.
3147  Jaylen Wharton            =  -2.78       97  |   -1.42 3011 |   -1.36 3003 |  -37.54 3267 |  Prairie View
3148  Rocco Lamuno              =  -2.79      265  |   -1.12 2835 |   -1.67 3125 |  -19.04 3007 |  Bucknell
3149  Manning Shareef           =  -2.80      140  |   -1.19 2880 |   -1.61 3101 |  -22.14 3105 |  Northern Colo.
3150  Nate Fouts                =  -2.80      227  |   -1.59 3089 |   -1.21 2914 |  -16.78 2919 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Geon Hutchins             =  -2.80      165  |   -2.02 3207 |   -0.78 2572 |  -17.00 2931 |  UNI
3152  Josiah Dunham             =  -2.80      150  |   -1.90 3183 |   -0.90 2680 |  -21.80 3093 |  Southern Ind.
3153  Brendan Johnson           =  -2.80      266  |   -1.94 3194 |   -0.87 2643 |  -22.69 3123 |  Coppin St.
3154  Jaden Ellis               =  -2.81      125  |   -1.43 3017 |   -1.38 3011 |  -18.55 2985 |  Army West Point
3155  Steven Huan               =  -2.81       76  |   -2.51 3259 |   -0.30 2028 |  -32.88 3252 |  UMBC
3156  Chase Dawson              =  -2.81      250  |   -0.55 2299 |   -2.27 3250 |  -16.40 2900 |  Morehead St.
3157  Caleb Williams            =  -2.83      180  |   -0.85 2617 |   -1.97 3209 |  -22.24 3107 |  Jacksonville
3158  Rocco Awad                =  -2.83      181  |   -2.28 3245 |   -0.55 2336 |  -19.70 3024 |  NJIT
3159  Ken Walker                =  -2.84      112  |   -1.51 3049 |   -1.33 2988 |  -24.26 3154 |  Saint Peter's
3160  Tybo Bailey               =  -2.85      154  |   -1.78 3149 |   -1.07 2825 |  -20.20 3042 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Tanner Cuff               =  -2.85      154  |   -1.38 2994 |   -1.47 3050 |  -10.63 2576 |  Hawaii
3162  Godswill Erheriene        =  -2.85      233  |   -1.16 2856 |   -1.70 3138 |  -18.52 2984 |  UIW
3163  Ta'Zir Smith              =  -2.86      184  |   -2.05 3210 |   -0.81 2599 |  -20.24 3043 |  Robert Morris
3164  Luke Mayberry             =  -2.87      130  |   -1.89 3179 |   -0.98 2742 |  -21.91 3099 |  Navy
3165  Rex Stirling              =  -2.88      101  |   -1.63 3097 |   -1.26 2947 |  -34.24 3254 |  Jacksonville
3166  Juok Riak                 =  -2.89       99  |   -0.92 2675 |   -1.97 3206 |  -30.20 3232 |  Southern Utah
3167  Augustine Ekwe            =  -2.89      269  |   -1.76 3143 |   -1.12 2871 |  -18.35 2978 |  Weber St.
3168  Aaron Hall                =  -2.90       92  |   -2.14 3223 |   -0.75 2547 |  -37.69 3269 |  Southern U.
3169  Quron Elliott             =  -2.91      216  |   -0.65 2421 |   -2.25 3248 |  -14.42 2811 |  Manhattan
3170  Jaylen Cross              =  -2.92      200  |   -1.87 3175 |   -1.05 2803 |  -17.17 2937 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Trey Perry                =  -2.93      233  |   -1.69 3120 |   -1.24 2933 |  -16.61 2912 |  Coastal Carolina
3172  Jermaine Coleman          =  -2.93      104  |   -1.55 3075 |   -1.38 3012 |  -26.35 3196 |  Youngstown St.
3173  Chris Fields Jr.          =  -2.94      348  |   -0.92 2686 |   -2.02 3217 |  -20.68 3058 |  Oakland
3174  Anton Safin               =  -2.95       82  |   -1.26 2919 |   -1.69 3136 |  -25.26 3178 |  California Baptist
3175  JR Bartelus               =  -2.95      168  |   -2.48 3257 |   -0.47 2232 |  -21.50 3083 |  North Florida
3176  Teon Tindal               =  -2.95      105  |   -1.29 2940 |   -1.66 3121 |  -23.38 3139 |  South Carolina St.
3177  Jacen Holloway            =  -2.96      312  |   -2.51 3258 |   -0.45 2216 |   -8.98 2443 |  Army West Point
3178  Tory James Jr.            =  -2.96      180  |   -1.65 3110 |   -1.30 2971 |  -29.87 3229 |  Mississippi Val.
3179  Armari Carraway           =  -2.96      108  |   -1.02 2758 |   -1.95 3197 |  -28.20 3217 |  Chicago St.
3180  Tanner Vogel              =  -2.96      202  |   -0.30 2038 |   -2.66 3276 |  -28.94 3225 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Dani Pounds               =  -2.97      114  |   -2.10 3215 |   -0.86 2639 |  -24.57 3159 |  Louisiana
3182  Nathan Ojukwu             =  -2.97      120  |   -0.69 2459 |   -2.28 3253 |  -25.07 3174 |  Northwestern St.
3183  Mario Tatum, Jr.          =  -2.98      288  |   -1.09 2813 |   -1.88 3185 |  -15.11 2836 |  NJIT
3184  Tyrell Bowles             =  -2.99      213  |   -2.67 3269 |   -0.32 2055 |  -16.71 2917 |  LIU
3185  Willie Foster             =  -2.99      222  |   -1.66 3111 |   -1.33 2987 |  -16.16 2889 |  Northern Ky.
3186  Tayvion Tangiora          =  -2.99       77  |   -1.54 3065 |   -1.45 3041 |  -35.17 3260 |  Morehead St.
3187  Langston Reynolds         =  -2.99      214  |   -1.93 3191 |   -1.06 2821 |  -17.28 2941 |  Northern Colo.
3188  Antonio Baker Jr.         =  -3.00       96  |   -0.92 2683 |   -2.07 3222 |  -37.60 3268 |  Florida A&M
3189  Sadiku Ibine Ayo          =  -3.00      154  |   -1.30 2949 |   -1.69 3137 |  -15.34 2846 |  Iona
3190  Tajae Jones               =  -3.01      123  |   -2.02 3206 |   -0.99 2752 |  -36.04 3263 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Caden Hawkins             =  -3.02       76  |   -0.94 2703 |   -2.07 3223 |  -25.33 3180 |  Southern Ill.
3192  Jah-Mel Bruce             =  -3.02      148  |   -1.80 3155 |   -1.22 2922 |  -20.86 3062 |  Nicholls
3193  Cole Farrell              =  -3.02      193  |   -2.07 3213 |   -0.95 2715 |  -17.44 2944 |  Niagara
3194  Jordan Skyers             =  -3.04      310  |   -1.45 3025 |   -1.59 3093 |  -18.55 2986 |  Norfolk St.
3195  Kaden Rickard             =  -3.04      128  |   -1.54 3062 |   -1.50 3066 |  -10.93 2593 |  Kennesaw St.
3196  Darrion Sutton            =  -3.07      140  |   -1.14 2845 |   -1.93 3194 |  -24.40 3157 |  Southeast Mo. St.
3197  Mark Butler               =  -3.07      248  |   -1.90 3182 |   -1.17 2893 |  -21.66 3087 |  Rider
3198  Braylon Johnson           =  -3.07      118  |   -0.75 2519 |   -2.33 3256 |  -44.28 3282 |  Ark.-Pine Bluff
3199  Dorian McMillian          =  -3.08      275  |   -2.66 3266 |   -0.42 2184 |  -22.24 3108 |  Jackson St.
3200  Jason Kimbrough Jr.       =  -3.08      266  |   -0.75 2529 |   -2.33 3257 |  -23.27 3136 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Khalil Farmer             =  -3.10      270  |   -1.23 2903 |   -1.87 3180 |  -20.61 3055 |  Rider
3202  Tyler Spratt              =  -3.11      233  |   -1.43 3015 |   -1.68 3132 |  -22.28 3110 |  Detroit Mercy
3203  Tai Hamilton              =  -3.11      100  |   -1.92 3188 |   -1.20 2905 |  -28.34 3220 |  Winthrop
3204  Christian Richardson      =  -3.12      146  |   -1.29 2942 |   -1.83 3168 |  -38.81 3273 |  Alcorn
3205  Jayme Mitchell Jr.        =  -3.13      147  |   -2.40 3253 |   -0.73 2524 |  -22.78 3125 |  Hampton
3206  LeBron Thomas             =  -3.15       85  |   -1.56 3076 |   -1.59 3094 |  -31.15 3240 |  Green Bay
3207  Lance Stone               =  -3.16      195  |   -1.28 2937 |   -1.88 3181 |  -24.07 3151 |  Detroit Mercy
3208  Ralph Martino Jr.         =  -3.17      123  |   -1.61 3095 |   -1.56 3081 |  -30.89 3238 |  Florida A&M
3209  Makoi Mabor Makoi         =  -3.19      202  |   -1.69 3119 |   -1.50 3060 |  -17.79 2956 |  Mercer
3210  Kahlil Singleton          =  -3.20      223  |   -1.71 3127 |   -1.50 3059 |  -18.70 2994 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Treven Raymon             =  -3.21      131  |   -1.77 3145 |   -1.44 3036 |  -21.17 3072 |  South Carolina St.
3212  Killian Gribben           =  -3.21      158  |   -2.21 3236 |   -0.99 2758 |  -20.50 3050 |  Maine
3213  Matt Anglo                =  -3.21      131  |   -1.23 2902 |   -1.98 3211 |  -34.37 3256 |  Mississippi Val.
3214  Gabe Pickens              =  -3.23       90  |   -0.85 2616 |   -2.38 3263 |  -28.33 3219 |  New Mexico St.
3215  Jalen Brown               =  -3.24      138  |   -1.31 2954 |   -1.93 3195 |  -22.83 3130 |  Montana
3216  Devin Davenport           =  -3.25      112  |   -1.76 3142 |   -1.49 3055 |  -39.78 3274 |  Eastern Ill.
3217  Kehlin Farooq             =  -3.26      230  |   -0.41 2165 |   -2.85 3278 |  -25.45 3181 |  Texas Southern
3218  Ben Kalonji               =  -3.28      192  |   -2.41 3254 |   -0.87 2649 |  -21.72 3089 |  Chicago St.
3219  Jhace Johnson             =  -3.28      172  |   -1.60 3092 |   -1.69 3135 |  -18.61 2990 |  Central Conn. St.
3220  John Kelly                =  -3.30      206  |   -2.14 3221 |   -1.17 2888 |  -20.79 3061 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Xavier Istomin-Monroe     =  -3.33      139  |   -1.37 2987 |   -1.96 3204 |  -30.86 3237 |  Detroit Mercy
3222  Jackson Skipper           =  -3.33      151  |   -1.27 2928 |   -2.06 3220 |  -24.63 3161 |  Gardner-Webb
3223  Tristen Wilson            =  -3.35      307  |   -2.58 3264 |   -0.77 2554 |  -15.42 2850 |  Holy Cross
3224  Chas Lewless              =  -3.35      219  |   -1.94 3196 |   -1.40 3022 |  -18.09 2971 |  West Ga.
3225  Bryce Baker               =  -3.35      294  |   -0.99 2735 |   -2.36 3261 |  -21.30 3077 |  Rider
3226  Tymias Williams           =  -3.37      239  |   -1.55 3068 |   -1.83 3169 |  -28.71 3224 |  Mississippi Val.
3227  Nikk Williams             =  -3.39      149  |   -2.66 3267 |   -0.73 2523 |  -30.73 3235 |  Jackson St.
3228  Taj Bryant                =  -3.39      168  |   -3.40 3282 |   +0.01 1664 |  -32.88 3251 |  Wagner
3229  Noah Limol                =  -3.39       84  |   -1.78 3147 |   -1.61 3106 |  -32.28 3247 |  Mount St. Mary's
3230  Clarence Massamba         =  -3.40      207  |   -1.52 3054 |   -1.88 3183 |  -10.08 2529 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Josh Pratt                =  -3.41      198  |   -1.74 3135 |   -1.67 3124 |   -7.09 2268 |  Columbia
3232  Drew McKenna              =  -3.43      186  |   -3.74 3287 |   +0.32 1249 |  -13.64 2767 |  New Hampshire
3233  Flash Burton              =  -3.43      231  |   -2.16 3228 |   -1.26 2953 |  -20.13 3038 |  UMBC
3234  Everett Barnes            =  -3.43      130  |   -2.29 3246 |   -1.14 2880 |  -29.94 3231 |  Loyola Maryland
3235  Cahmai Crosby             =  -3.45      205  |   -1.85 3169 |   -1.60 3096 |  -19.04 3008 |  Omaha
3236  Juaquin Dixon             =  -3.46      149  |   -2.33 3247 |   -1.13 2873 |  -24.11 3153 |  West Ga.
3237  Devin Ceaser              =  -3.47      186  |   -2.56 3263 |   -0.91 2687 |  -21.06 3067 |  UMBC
3238  B.J. Davis-Ray            =  -3.48      264  |   -2.13 3220 |   -1.35 2995 |  -14.91 2828 |  Northern Ky.
3239  Deraje Agbaosi            =  -3.49      209  |   -2.88 3273 |   -0.61 2399 |  -22.55 3116 |  Mercyhurst
3240  Calvin Sirmans            =  -3.50      248  |   -1.33 2970 |   -2.17 3239 |  -32.67 3250 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Jinwoo Kim                =  -3.53      265  |   -1.58 3086 |   -1.95 3199 |  -16.00 2882 |  Navy
3242  Kaden Stuckey             =  -3.54      118  |   -1.07 2793 |   -2.47 3266 |  -31.83 3244 |  Le Moyne
3243  Gabriel Martinez          =  -3.55      210  |   -1.52 3057 |   -2.02 3218 |  -30.78 3236 |  Mississippi Val.
3244  Josh Powell               =  -3.56      148  |   -1.79 3154 |   -1.77 3157 |  -36.89 3266 |  Alcorn
3245  Elijah Elliott            =  -3.59      190  |   -1.66 3112 |   -1.93 3193 |  -20.16 3041 |  North Florida
3246  Davius Loury              =  -3.60      137  |   -2.39 3251 |   -1.21 2913 |  -29.89 3230 |  Chicago St.
3247  Grant Whitaker            =  -3.66      132  |   -1.05 2777 |   -2.61 3274 |  -28.37 3221 |  Bellarmine
3248  Vince Buzelis             =  -3.66      284  |   -1.69 3121 |   -1.97 3205 |  -10.76 2581 |  South Dakota
3249  Nicholas McLean           =  -3.66      160  |   -1.42 3012 |   -2.24 3247 |  -22.38 3112 |  Queens (NC)
3250  Alvin Cole                =  -3.67      205  |   -2.91 3274 |   -0.76 2550 |  -27.34 3208 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Aidan Richard             =  -3.68      319  |   -3.22 3280 |   -0.46 2229 |  -15.84 2871 |  Holy Cross
3252  Kean Webb                 =  -3.72      133  |   -2.16 3226 |   -1.56 3084 |  -25.65 3183 |  UAlbany
3253  Danny Stephens            =  -3.73      211  |   -2.35 3249 |   -1.38 3009 |  -17.39 2942 |  Western Ill.
3254  Bryan Akanmu              =  -3.73       70  |   -1.17 2862 |   -2.56 3272 |  -47.52 3287 |  Chicago St.
3255  Brandon Weston            =  -3.77      174  |   -1.89 3180 |   -1.88 3182 |  -17.66 2951 |  Southern Miss.
3256  James Jones               =  -3.78      171  |   -2.20 3231 |   -1.58 3090 |  -21.14 3069 |  Central Conn. St.
3257  Preist Ryan               =  -3.80      291  |   -2.38 3250 |   -1.42 3026 |  -16.91 2924 |  Canisius
3258  Trenton Ruth              =  -3.82      209  |   -2.20 3232 |   -1.62 3109 |  -21.77 3091 |  Stonehill
3259  Braylhan Thomas           =  -3.83      177  |   -2.22 3237 |   -1.61 3104 |  -34.65 3258 |  Alcorn
3260  Jalen Tatum               =  -3.87      292  |   -1.98 3199 |   -1.89 3187 |  -36.60 3265 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Ries Naugle               =  -3.89      276  |   -1.94 3193 |   -1.95 3198 |  -13.92 2784 |  USC Upstate
3262  Saadiq Moore              =  -3.91      173  |   -2.26 3242 |   -1.65 3117 |  -30.34 3234 |  UMES
3263  Rayvon Griffith           =  -3.96      184  |   -0.23 1956 |   -3.74 3286 |  -22.98 3132 |  Cleveland St.
3264  Ben Pearce                =  -3.97      323  |   -2.11 3216 |   -1.86 3175 |  -13.64 2766 |  Manhattan
3265  Dayjaun Anderson          =  -3.97      331  |   -1.41 3007 |   -2.56 3271 |  -22.16 3106 |  ULM
3266  Jesse Mcintosh            =  -4.03      121  |   -0.15 1858 |   -3.88 3287 |  -26.84 3205 |  William & Mary
3267  Pavle Stosic              =  -4.03      128  |   -1.56 3079 |   -2.47 3265 |  -31.29 3241 |  FDU
3268  Daniel Dormu              =  -4.07      179  |   -1.79 3153 |   -2.28 3252 |  -33.91 3253 |  Southern U.
3269  Jahseem Felton            =  -4.08      135  |   -1.86 3174 |   -2.22 3242 |  -41.09 3278 |  Alcorn
3270  Marqueas Bell             =  -4.26      174  |   -1.78 3150 |   -2.48 3267 |  -25.06 3173 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3271  Carter Berg-McLean        =  -4.31      210  |   -2.52 3260 |   -1.78 3158 |  -24.59 3160 |  Loyola Maryland
3272  Trey Thomas               =  -4.31      253  |   -2.21 3235 |   -2.11 3231 |  -32.43 3248 |  Alcorn
3273  CJ Smith                  =  -4.34      217  |   -2.11 3217 |   -2.23 3244 |  -41.44 3279 |  Ark.-Pine Bluff
3274  Jaden Miller              =  -4.37      153  |   -1.09 2811 |   -3.28 3285 |  -41.06 3277 |  Eastern Ill.
3275  Malek Robinson            =  -4.37      280  |   -2.53 3262 |   -1.84 3173 |  -20.92 3064 |  Chicago St.
3276  Jai’chaunn Hayes          =  -4.39      231  |   -2.13 3219 |   -2.26 3249 |  -40.44 3275 |  Ark.-Pine Bluff
3277  Kalli Johnson             =  -4.40      159  |   -1.48 3038 |   -2.92 3280 |  -45.17 3283 |  Ark.-Pine Bluff
3278  Jaden Kempson             =  -4.42      251  |   -3.16 3278 |   -1.26 2948 |  -26.10 3192 |  Florida A&M
3279  Micah Bell                =  -4.43      158  |   -2.67 3268 |   -1.76 3156 |  -35.61 3262 |  Prairie View
3280  Karris Bilal              =  -4.47      316  |   -2.78 3271 |   -1.69 3133 |  -24.83 3168 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3281  MACALEAB.RICH             =  -4.48      139  |   -2.53 3261 |   -1.96 3203 |  -46.73 3285 |  Ark.-Pine Bluff
3282  Patrick O'Brien           =  -4.50      162  |   -3.50 3285 |   -1.00 2765 |  -31.30 3242 |  Bucknell
3283  Daisean Williford         =  -4.86      243  |   -2.45 3256 |   -2.41 3264 |  -27.49 3209 |  Florida A&M
3284  Markus Blackwell          =  -4.89      111  |   -3.36 3281 |   -1.53 3074 |  -46.18 3284 |  Eastern Ill.
3285  Clinton Efinda            =  -5.03      295  |   -2.05 3212 |   -2.98 3282 |  -19.27 3015 |  Canisius
3286  Ma'Kye Taylor             =  -5.08      222  |   -3.43 3283 |   -1.65 3118 |  -37.71 3270 |  Alcorn
3287  Creed Williamson          =  -6.70      256  |   -3.48 3284 |   -3.23 3284 |  -46.73 3286 |  Ark.-Pine Bluff
```
