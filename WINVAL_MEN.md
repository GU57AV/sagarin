# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-06. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 06 Sunday, 1567 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 66+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.8 points
per 40 minutes; pace = 70.1 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.79      316  |   +3.24   20 |   +3.55    4 |  +31.34   20 |  Vanderbilt
   2  Quinn Ellis               =  +6.64      341  |   +3.56   11 |   +3.08   12 |  +24.48   93 |  St. John's (NY)
   3  Dedan Thomas Jr.          =  +6.31      304  |   +3.19   22 |   +3.12   10 |  +29.37   29 |  Houston
   4  Andrej Stojakovic         =  +5.88      274  |   +4.86    1 |   +1.03  548 |  +32.10   11 |  Illinois
   5  Motiejus Krivas           =  +5.64      295  |   +3.24   19 |   +2.40   45 |  +22.25  141 |  Arizona
   6  Zavier Zens               =  +5.62      223  |   +3.61    9 |   +2.02   96 |  +34.96    6 |  Illinois
   7  Tounde Yessoufou          =  +5.43      262  |   +1.95  187 |   +3.48    6 |  +26.13   65 |  St. John's (NY)
   8  Thijs De Ridder           =  +5.18      285  |   +3.11   24 |   +2.07   85 |  +25.04   81 |  Virginia
   9  Joseph Tugler             =  +5.15      251  |   +2.64   54 |   +2.51   33 |  +28.79   37 |  Houston
  10  Brady Koehler             =  +5.11      323  |   +3.92    3 |   +1.19  429 |  +17.71  296 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Isaac Asuma               =  +5.06      279  |   +2.99   28 |   +2.08   82 |  +20.56  184 |  Minnesota
  12  Donovan Dent              =  +5.06      329  |   +2.20  134 |   +2.87   20 |  +23.26  121 |  LSU
  13  Tre White                 =  +5.02      290  |   +2.30  113 |   +2.72   25 |  +22.75  131 |  Kansas
  14  Asim Djulovic             =  +5.01      278  |   +3.71    7 |   +1.30  361 |  +19.87  201 |  Butler
  15  Eric Dailey Jr.           =  +4.91      290  |   +2.53   67 |   +2.38   49 |  +24.95   84 |  UCLA
  16  Austin Goosby             =  +4.89      246  |   +1.15  569 |   +3.74    1 |  +29.16   32 |  Texas
  17  Cayden Boozer             =  +4.88      198  |   +2.00  175 |   +2.88   19 |  +25.99   67 |  Duke
  18  Simon Majok               =  +4.86      139  |   +1.79  246 |   +3.07   13 |  +31.90   14 |  Nevada
  19  Quentin Coleman           =  +4.83      244  |   +4.44    2 |   +0.39 1165 |  +29.10   33 |  Illinois
  20  Tyran Stokes              =  +4.83      224  |   +1.93  197 |   +2.90   17 |  +25.02   82 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jaeden Mustaf             =  +4.82      258  |   +1.79  249 |   +3.03   14 |  +29.00   36 |  Indiana
  22  Pryce Sandfort            =  +4.69      280  |   +3.90    4 |   +0.79  735 |  +21.38  162 |  Nebraska
  23  Ace Glass III             =  +4.68      244  |   +2.77   37 |   +1.90  123 |  +31.37   19 |  Vanderbilt
  24  Caleb Holt                =  +4.67      326  |   +2.66   50 |   +2.01   99 |  +18.53  250 |  Arizona
  25  Shelton Henderson         =  +4.66      327  |   +0.99  684 |   +3.67    2 |  +26.21   63 |  Miami (FL)
  26  J.P. Estrella             =  +4.65      275  |   +3.57   10 |   +1.08  495 |  +14.71  424 |  Michigan
  27  Sebastian Williams-Adams  =  +4.64      243  |   +2.77   39 |   +1.87  133 |  +31.33   21 |  Vanderbilt
  28  Narcisse Ngoy             =  +4.64      143  |   +1.34  448 |   +3.30    7 |  +31.81   17 |  Auburn
  29  Jaylen Petty              =  +4.63      279  |   +2.22  128 |   +2.40   43 |  +24.55   92 |  UCLA
  30  Ethan Brown               =  +4.62      261  |   +3.25   18 |   +1.37  329 |  +30.38   24 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Sam Lewis                 =  +4.61      286  |   +2.22  129 |   +2.39   46 |  +23.05  126 |  Virginia
  32  Urban Klavzar             =  +4.60      237  |   +2.75   41 |   +1.85  141 |  +21.28  164 |  Florida
  33  Jermaine O'Neal Jr.       =  +4.59      143  |   +2.55   62 |   +2.03   94 |  +35.91    4 |  SMU
  34  Baye Ndongo               =  +4.58      298  |   +2.25  124 |   +2.33   53 |  +21.05  172 |  Pittsburgh
  35  Jeremy Dent-Smith         =  +4.57      269  |   +3.64    8 |   +0.93  611 |  +16.29  354 |  Saint Mary's (CA)
  36  Toni Bryant               =  +4.55      265  |   +2.20  131 |   +2.35   52 |  +26.88   55 |  Missouri
  37  Amari Allen               =  +4.53      271  |   +2.46   82 |   +2.07   83 |  +13.83  471 |  Alabama
  38  Darren Harris             =  +4.48      268  |   +3.55   12 |   +0.93  608 |  +27.20   51 |  Indiana
  39  Tre Singleton             =  +4.47      240  |   +1.58  326 |   +2.89   18 |  +20.16  193 |  Iowa St.
  40  Mercy Miller              =  +4.42      277  |   +3.28   17 |   +1.14  463 |  +26.93   54 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Jalil Bethea              =  +4.40      190  |   +2.02  169 |   +2.38   48 |  +25.74   72 |  Pittsburgh
  42  Michael Ruzic             =  +4.35      218  |   +2.38   91 |   +1.98  110 |  +28.66   39 |  LSU
  43  Robert Wright III         =  +4.32      153  |   +3.75    6 |   +0.57  952 |  +29.89   26 |  BYU
  44  Dovydas Butka             =  +4.31      302  |   +2.13  147 |   +2.17   69 |  +15.22  401 |  Boise St.
  45  Jacob Walker              =  +4.30      273  |   +2.81   34 |   +1.49  273 |  +21.85  152 |  Oklahoma St.
  46  Adam Clark                =  +4.25      254  |   +1.86  217 |   +2.39   47 |  +21.09  171 |  Ole Miss
  47  Kael Combs                =  +4.25      135  |   +2.19  135 |   +2.06   87 |  +34.01    8 |  Iowa
  48  Chase Foster              =  +4.19      287  |   +2.54   65 |   +1.64  207 |  +20.73  182 |  Pittsburgh
  49  Jalen Shelley             =  +4.14      246  |   +2.74   42 |   +1.40  320 |  +22.60  134 |  Texas A&M
  50  Luka Bogavac              =  +4.12      147  |   +2.32  111 |   +1.80  155 |  +29.06   34 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Damon Wilkinson           =  +4.10      161  |   +1.99  177 |   +2.11   75 |  +28.07   42 |  Nebraska
  52  Tomislav Ivisic           =  +4.09      212  |   +3.22   21 |   +0.87  661 |  +32.10   12 |  Illinois
  53  Alijah Arenas             =  +4.09      331  |   +2.27  120 |   +1.82  146 |  +18.59  246 |  Southern California
  54  Kashie Natt               =  +4.09      272  |   +2.69   47 |   +1.40  321 |  +21.03  174 |  Oklahoma St.
  55  Isaiah Johnson            =  +4.08      262  |   +2.26  122 |   +1.82  147 |  +23.78  113 |  Texas
  56  Adrien Stevens            =  +4.08      269  |   +2.34  101 |   +1.74  177 |  +18.79  237 |  Marquette
  57  Joe Philon III            =  +4.04      201  |   +2.05  164 |   +1.99  106 |  +28.53   40 |  UCLA
  58  Jacob Cofie               =  +4.01      215  |   +1.51  361 |   +2.50   34 |  +23.80  110 |  Southern California
  59  Peter Bandelj             =  +4.00      208  |   +1.32  463 |   +2.69   27 |  +20.52  185 |  Nevada
  60  Mo Dioubate               =  +4.00      227  |   +1.73  268 |   +2.28   57 |  +24.89   87 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jeremy Fears Jr.          =  +3.99      258  |   +1.95  186 |   +2.04   93 |  +18.68  240 |  Michigan St.
  62  Jake Hall                 =  +3.98      223  |   +2.14  146 |   +1.85  140 |  +17.94  284 |  New Mexico
  63  Brent Bland               =  +3.98      177  |   +2.46   81 |   +1.52  254 |  +30.73   22 |  Miami (FL)
  64  Santiago Trouet           =  +3.98      170  |   +1.88  211 |   +2.10   78 |  +27.02   52 |  Ole Miss
  65  Juke Harris               =  +3.98      250  |   +1.03  644 |   +2.94   16 |  +17.63  305 |  Tennessee
  66  Paul Djobet               =  +3.96      291  |   +2.64   55 |   +1.32  351 |  +22.22  142 |  Texas St.
  67  David Punch               =  +3.94      250  |   +2.50   73 |   +1.44  295 |  +25.28   78 |  Texas
  68  DJ Hall                   =  +3.94      276  |   +3.08   25 |   +0.86  673 |  +22.19  143 |  Texas St.
  69  Chandler Bing             =  +3.93      256  |   +2.65   53 |   +1.29  369 |  +28.37   41 |  Vanderbilt
  70  Caleb Gaskins             =  +3.93      230  |   +1.40  422 |   +2.53   32 |  +31.62   18 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Moustapha Thiam           =  +3.91      229  |   +2.36   95 |   +1.56  239 |  +15.23  399 |  Michigan
  72  Collin Chandler           =  +3.91      267  |   +3.45   14 |   +0.46 1066 |  +19.40  219 |  BYU
  73  Dra Gibbs-Lawhorn         =  +3.90      217  |   +1.94  188 |   +1.95  113 |  +23.26  120 |  Texas Tech
  74  Thomas Dowd               =  +3.87      228  |   +0.75  874 |   +3.13    9 |  +20.04  196 |  Auburn
  75  Matas Vokietaitis         =  +3.86      235  |   +1.60  321 |   +2.26   58 |  +26.36   62 |  Texas
  76  Josh Clark                =  +3.85      134  |   +2.20  132 |   +1.65  205 |  +30.35   25 |  Marquette
  77  Brandon Williams          =  +3.85      173  |   +2.14  144 |   +1.71  187 |  +32.72    9 |  UCLA
  78  Cruz Davis                =  +3.84      275  |   +0.63  982 |   +3.22    8 |  +20.78  181 |  Texas Tech
  79  Jason Rivera-Torres       =  +3.84      216  |   +1.42  406 |   +2.42   38 |  +21.11  170 |  High Point
  80  Damarion Dennis           =  +3.82      157  |   +1.07  624 |   +2.75   24 |  +29.06   35 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Cooper Koch               =  +3.81      200  |   +1.88  209 |   +1.93  120 |  +25.95   68 |  Iowa
  82  Dallin Hall               =  +3.81      264  |   +3.07   26 |   +0.74  774 |  +24.38   96 |  Utah St.
  83  Royce Parham              =  +3.79      275  |   +2.06  160 |   +1.73  178 |  +18.29  264 |  Marquette
  84  Berke Buyuktuncel         =  +3.78      249  |   +2.73   43 |   +1.05  518 |  +27.23   50 |  Vanderbilt
  85  David Iweze               =  +3.77      103  |   +2.33  107 |   +1.45  292 |  +35.89    5 |  Cincinnati
  86  Thomas Haugh              =  +3.77      316  |   +2.85   32 |   +0.92  623 |  +14.09  455 |  Florida
  87  Elijah Perryman           =  +3.76      166  |   +2.51   71 |   +1.25  400 |  +24.91   86 |  Cincinnati
  88  Tae Simmons               =  +3.76      206  |   +2.62   57 |   +1.14  469 |  +20.40  189 |  San Diego St.
  89  Trey Kaufman-Renn         =  +3.75      261  |   +0.93  745 |   +2.82   21 |  +21.15  166 |  Kansas
  90  Keanu Dawes               =  +3.74      216  |   +1.99  180 |   +1.75  171 |  +23.52  117 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Stefan Vaaks              =  +3.73      230  |   +2.47   78 |   +1.26  389 |  +29.57   28 |  Illinois
  92  Robert Fields             =  +3.71      248  |   +2.37   93 |   +1.35  339 |  +22.96  128 |  Texas St.
  93  Mason Williams            =  +3.71      240  |   +1.87  216 |   +1.84  143 |  +18.67  241 |  Seattle U
  94  Sonny Wilson              =  +3.70      319  |   +2.77   40 |   +0.93  609 |  +15.49  385 |  South Fla.
  95  Vincent Iwuchukwu         =  +3.68      220  |   +3.35   15 |   +0.33 1233 |  +19.01  232 |  Georgetown
  96  Jonathan Powell           =  +3.66      364  |   +1.49  374 |   +2.17   67 |  +17.46  306 |  Pittsburgh
  97  Patrick Ngongba           =  +3.66      247  |   +1.65  295 |   +2.01  101 |  +19.21  222 |  Duke
  98  Ivan Kharchenkov          =  +3.61      323  |   +2.16  138 |   +1.45  290 |  +14.77  417 |  Arizona
  99  Warren Keel               =  +3.61      223  |   +2.34  102 |   +1.27  383 |   +7.94  887 |  Radford
 100  Mason Falslev             =  +3.59      257  |   +3.14   23 |   +0.45 1083 |  +24.31   98 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Layden Blocker            =  +3.57      246  |   +0.77  857 |   +2.80   22 |  +18.35  259 |  DePaul
 102  Ben Henshall              =  +3.57      191  |   +1.56  338 |   +2.02   97 |  +23.17  122 |  Ole Miss
 103  Braylon Mullins           =  +3.57      212  |   +2.41   88 |   +1.16  454 |  +16.78  337 |  UConn
 104  Trevin Jirak              =  +3.56      132  |   +2.83   33 |   +0.73  783 |  +31.98   13 |  Iowa
 105  Na'jai Hines              =  +3.56      183  |   +2.55   63 |   +1.01  559 |  +19.17  224 |  UConn
 106  John Mobley Jr.           =  +3.53      321  |   +2.52   70 |   +1.01  556 |  +12.77  533 |  Ohio St.
 107  Ryder Frost               =  +3.53      142  |   +1.48  378 |   +2.05   91 |  +31.89   15 |  George Washington
 108  Martin Somerville         =  +3.53      182  |   +1.65  294 |   +1.87  132 |  +21.71  156 |  West Virginia
 109  Jordan Scott              =  +3.52      210  |   +1.66  293 |   +1.87  134 |  +17.64  302 |  Michigan St.
 110  Coen Carr                 =  +3.51      198  |   +1.77  255 |   +1.75  173 |  +19.66  210 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Kellen Pickett            =  +3.49      248  |   +2.42   84 |   +1.07  507 |  +17.09  323 |  Wright St.
 112  Bryce Lindsay             =  +3.48      236  |   +2.14  142 |   +1.34  343 |  +23.84  109 |  Indiana
 113  Hampton Sanders           =  +3.48      199  |   +2.53   68 |   +0.95  600 |  +17.30  313 |  Columbia
 114  Seth Trimble              =  +3.46      245  |   +1.83  226 |   +1.63  210 |  +11.25  638 |  Louisville
 115  Adonis Ratliff            =  +3.46      200  |   +1.74  262 |   +1.72  180 |  +24.82   89 |  Southern California
 116  Cale Jacobsen             =  +3.42      243  |   +1.09  610 |   +2.33   54 |  +18.20  270 |  Nebraska
 117  Brayden Shorter           =  +3.38      229  |   +0.95  707 |   +2.43   37 |  +24.84   88 |  Murray St.
 118  Kevair Kennedy            =  +3.38      330  |   +2.39   90 |   +1.00  569 |  +14.05  459 |  Wake Forest
 119  Corey Hadnot II           =  +3.38      167  |   +1.17  556 |   +2.21   63 |  +30.42   23 |  Houston
 120  Ben Hammond               =  +3.38      272  |   +2.27  119 |   +1.10  485 |  +15.03  410 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Abdi Bashir Jr.           =  +3.37      227  |   +2.42   85 |   +0.95  588 |  +24.71   91 |  LSU
 122  Ryan Prather Jr.          =  +3.37      249  |   +1.39  430 |   +1.98  108 |  +18.00  281 |  Iowa St.
 123  Nasir Meyer               =  +3.36      231  |   +1.41  413 |   +1.95  114 |  +19.72  209 |  Wyoming
 124  Xavion Staton             =  +3.36      224  |   +2.66   51 |   +0.70  810 |  +23.28  119 |  Oregon St.
 125  Leroy Blyden Jr.          =  +3.35      290  |   +0.94  733 |   +2.41   41 |  +19.13  226 |  Kansas
 126  Blake Barkley             =  +3.32      193  |   +2.04  165 |   +1.28  372 |  +19.63  213 |  Grand Canyon
 127  Braden Huff               =  +3.30      256  |   +2.35   97 |   +0.95  598 |  +11.81  608 |  Gonzaga
 128  Jayden Ross               =  +3.30      230  |   +1.74  264 |   +1.56  238 |  +15.64  377 |  UConn
 129  Alex Condon               =  +3.28      285  |   +1.79  248 |   +1.49  269 |  +14.37  441 |  Florida
 130  Jackson Shelstad          =  +3.28      331  |   +1.62  306 |   +1.66  201 |   +9.89  753 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Javan Buchanan            =  +3.27      174  |   +1.19  543 |   +2.08   81 |  +20.86  178 |  West Virginia
 132  Acaden Lewis              =  +3.26      360  |   +1.38  432 |   +1.88  126 |  +23.30  118 |  Miami (FL)
 133  Somto Cyril               =  +3.26      224  |   +0.91  760 |   +2.35   51 |  +27.71   44 |  Miami (FL)
 134  Arafan Diane              =  +3.25      143  |   +1.18  549 |   +2.06   86 |  +32.20   10 |  Houston
 135  Colin Porter              =  +3.25      120  |   +2.21  130 |   +1.03  541 |  +26.13   64 |  Marquette
 136  Rodney Rice               =  +3.24      341  |   +1.48  379 |   +1.77  165 |  +17.28  315 |  Southern California
 137  Michael Gray Jr.          =  +3.24      171  |   +1.06  630 |   +2.17   68 |  +18.35  260 |  Wichita St.
 138  Jordan Burks              =  +3.22      235  |   +2.73   44 |   +0.49 1030 |  +20.25  192 |  Oklahoma St.
 139  Andrija Jelavic           =  +3.22      240  |   +1.95  185 |   +1.27  376 |  +15.10  406 |  Ohio St.
 140  Chance Mallory            =  +3.22      291  |   +2.67   48 |   +0.55  980 |  +19.46  217 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  MJ Collins                =  +3.22      267  |   +1.72  269 |   +1.50  267 |  +17.86  287 |  Cincinnati
 142  Thierry Darlan            =  +3.22      227  |   +3.07   27 |   +0.15 1478 |  +12.91  523 |  Santa Clara
 143  Daniel Freitag            =  +3.20      213  |   +2.42   86 |   +0.79  734 |  +22.18  144 |  Oregon St.
 144  William Berg              =  +3.20      254  |   +1.72  271 |   +1.48  276 |  +16.52  343 |  Wichita St.
 145  Davi Remagen              =  +3.19      229  |   +1.70  279 |   +1.49  270 |  +10.27  725 |  UT Martin
 146  Samet Yigitoglu           =  +3.19      205  |   +1.60  319 |   +1.59  224 |  +26.78   57 |  Indiana
 147  Tyler Boston              =  +3.18      293  |   +0.08 1587 |   +3.10   11 |  +15.55  382 |  Seattle U
 148  Jeremiah Wilkinson        =  +3.18      184  |   +0.80  834 |   +2.38   50 |  +21.94  149 |  Arkansas
 149  Omari Witherspoon         =  +3.18      217  |   +0.39 1228 |   +2.79   23 |  +24.32   97 |  George Washington
 150  Jordan Butler             =  +3.17      141  |   +1.49  372 |   +1.68  198 |  +19.35  220 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Flory Bidunga             =  +3.16      279  |   +2.69   46 |   +0.47 1051 |  +10.52  699 |  Louisville
 152  Lucas Morillo             =  +3.15       81  |   +1.81  239 |   +1.35  337 |  +44.80    1 |  Illinois
 153  Jesse McCulloch           =  +3.15       90  |   +1.78  250 |   +1.37  330 |  +28.73   38 |  Michigan St.
 154  Jamichael Stillwell       =  +3.15      150  |   +1.37  435 |   +1.78  160 |  +23.01  127 |  Texas Tech
 155  Chase McCarty             =  +3.15      163  |   +1.17  560 |   +1.98  107 |  +25.81   71 |  Houston
 156  Nojus Indrusaitis         =  +3.15      236  |   +2.12  150 |   +1.03  549 |  +11.76  611 |  California
 157  Churchill Abass           =  +3.15      141  |   +2.66   49 |   +0.49 1036 |  +18.93  236 |  UCF
 158  Brian Carter Jr.          =  +3.14      200  |   +1.20  535 |   +1.95  116 |  +11.85  605 |  William & Mary
 159  Armelo Boone              =  +3.14      209  |   +0.89  778 |   +2.25   60 |   +8.44  851 |  Western Ky.
 160  Isiah Harwell             =  +3.13      228  |   +2.32  109 |   +0.82  709 |  +12.87  528 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Baba Oladotun             =  +3.11      170  |   +1.42  409 |   +1.69  192 |  +15.54  383 |  Maryland
 162  Sadiq White Jr.           =  +3.10      203  |   +1.31  465 |   +1.79  158 |  +14.59  430 |  Syracuse
 163  Dante Allen               =  +3.10      305  |   +1.60  320 |   +1.50  262 |  +22.84  130 |  Miami (FL)
 164  Elijah Williams           =  +3.08      189  |   +2.28  114 |   +0.79  728 |  +20.41  187 |  Baylor
 165  Trent Pierce              =  +3.07      248  |   +1.81  238 |   +1.27  384 |  +22.06  146 |  Missouri
 166  JJ Andrews                =  +3.07      170  |   +1.76  258 |   +1.31  355 |  +19.83  205 |  Arkansas
 167  Luke Almodovar            =  +3.07      217  |   +2.60   58 |   +0.47 1059 |   +9.37  791 |  Memphis
 168  John Blackwell            =  +3.07      259  |   +0.99  686 |   +2.08   80 |  +16.99  328 |  Duke
 169  JJ Mandaquit              =  +3.07      322  |   +1.29  487 |   +1.78  161 |  +14.55  435 |  Arizona
 170  DJ Thomas                 =  +3.07      231  |   +0.40 1212 |   +2.67   29 |  +17.38  307 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Solomon Callaghan         =  +3.06      244  |   +2.15  141 |   +0.92  621 |  +23.98  105 |  Utah St.
 172  Antwone Woolfolk          =  +3.06      186  |   +0.90  768 |   +2.17   70 |  +16.81  334 |  Miami (OH)
 173  Isaac Garrett             =  +3.06      250  |   +2.13  149 |   +0.93  615 |  +18.56  249 |  High Point
 174  BJ Davis                  =  +3.05      302  |   +0.92  749 |   +2.13   73 |   +9.99  747 |  Creighton
 175  Dame Sarr                 =  +3.05      240  |   +0.95  713 |   +2.10   79 |  +18.13  276 |  Duke
 176  Tyshawn Archie            =  +3.04      123  |   +1.33  453 |   +1.71  186 |  +34.55    7 |  Texas A&M
 177  Kur Teng                  =  +3.03      141  |   +2.48   77 |   +0.56  971 |  +23.79  112 |  Michigan St.
 178  Damarius Owens            =  +3.03      149  |   +1.32  462 |   +1.71  184 |  +24.42   95 |  Marquette
 179  Brandon Bass Jr.          =  +3.03      167  |   +2.35   98 |   +0.68  834 |  +23.80  111 |  Florida St.
 180  Tamin Lipsey              =  +3.02      246  |   -0.51 2266 |   +3.53    5 |  +17.64  303 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Nikola Kusturica          =  +3.01      295  |   +1.74  261 |   +1.27  379 |  +19.82  207 |  UCLA
 182  Lateef Patrick Jr         =  +3.01      248  |   +2.63   56 |   +0.38 1177 |  +12.90  524 |  Fordham
 183  Anthony Robinson II       =  +3.01      229  |   +1.91  200 |   +1.10  490 |  +20.42  186 |  Florida St.
 184  Rihards Vavers            =  +3.01      305  |   +1.97  182 |   +1.04  532 |   +8.25  865 |  Memphis
 185  Tyler Tejada              =  +3.00      247  |   +2.15  139 |   +0.84  691 |  +17.78  295 |  Cincinnati
 186  Isaia Howard              =  +2.99      161  |   +1.48  382 |   +1.51  257 |  +24.28   99 |  Iowa
 187  Jamichael Davis           =  +2.98      160  |   +2.42   87 |   +0.56  960 |  +17.36  309 |  Rutgers
 188  Braedan Lue               =  +2.98      155  |   +1.01  669 |   +1.97  111 |  +19.63  211 |  Tennessee
 189  Jayden Leverett           =  +2.97       85  |   +1.15  570 |   +1.82  148 |  +36.86    3 |  Vanderbilt
 190  Markus Burton             =  +2.97      256  |   +1.94  193 |   +1.03  545 |  +23.66  114 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Rylan Griffen             =  +2.97      237  |   +0.28 1350 |   +2.69   26 |  +17.88  286 |  Texas A&M
 192  Miles Sadler              =  +2.96      244  |   +2.05  163 |   +0.91  625 |  +15.84  364 |  West Virginia
 193  Mihailo Petrovic          =  +2.96      177  |   +1.08  620 |   +1.88  129 |  +15.38  391 |  Seton Hall
 194  Kimani Hamilton           =  +2.96      233  |   +1.34  450 |   +1.62  216 |  +12.93  518 |  Mississippi St.
 195  Kingston Tosi             =  +2.95      209  |   +1.71  272 |   +1.24  405 |  +23.52  116 |  Utah St.
 196  Jaylen Crocker-Johnson    =  +2.95      239  |   +2.86   31 |   +0.09 1551 |  +16.91  331 |  Minnesota
 197  Kyler Theophile           =  +2.95      209  |   +1.75  259 |   +1.20  426 |  +13.76  474 |  Kennesaw St.
 198  Sananda Fru               =  +2.94      232  |   -0.06 1759 |   +3.01   15 |  +18.61  245 |  Marquette
 199  Trey Parker               =  +2.94      192  |   +0.93  740 |   +2.01  100 |  +15.84  363 |  Seton Hall
 200  Preston Edmead            =  +2.94      297  |   +3.33   16 |   -0.39 2166 |  +16.69  338 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Derek Dixon               =  +2.94      328  |   +1.59  324 |   +1.35  338 |  +14.39  440 |  Arizona
 202  Dylan Mingo               =  +2.93      219  |   +1.51  359 |   +1.41  308 |  +17.84  289 |  Baylor
 203  Oziyah Sellers            =  +2.92      307  |   +1.30  480 |   +1.63  211 |  +12.75  537 |  SMU
 204  Mike McNair, Jr.          =  +2.92      246  |   +2.34  104 |   +0.59  930 |  +10.56  694 |  Maryland
 205  Aaron McGee               =  +2.92      243  |   +1.53  353 |   +1.39  325 |  +14.68  428 |  Arkansas St.
 206  Keyshawn Hall             =  +2.91      314  |   +2.01  171 |   +0.90  638 |  +18.63  243 |  St. John's (NY)
 207  Juan Fernández            =  +2.90      229  |   +1.19  544 |   +1.71  185 |  +16.43  346 |  South Carolina
 208  Lincoln Williams          =  +2.90      138  |   +2.26  121 |   +0.64  880 |  +29.17   31 |  Illinois
 209  Delrecco Gillespie        =  +2.88      223  |   +1.58  330 |   +1.30  362 |  +22.85  129 |  Houston
 210  Tyler Betsey              =  +2.86      250  |   +2.70   45 |   +0.16 1457 |  +17.06  324 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jack Stanton              =  +2.86      229  |   +1.85  221 |   +1.01  560 |   +8.48  849 |  Princeton
 212  Isaiah Denis              =  +2.85      113  |   +1.44  395 |   +1.42  305 |  +21.34  163 |  North Carolina
 213  Jasper Johnson            =  +2.85      159  |   +0.97  694 |   +1.87  131 |  +15.77  369 |  Oregon
 214  Taj DeGourville           =  +2.85      157  |   +1.16  562 |   +1.69  193 |  +22.13  145 |  Nebraska
 215  Evan Ipsaro               =  +2.84      210  |   +1.74  263 |   +1.11  481 |  +15.15  403 |  Miami (OH)
 216  Antwane Daniels           =  +2.82      132  |   +0.57 1048 |   +2.26   59 |  +17.16  318 |  Kennesaw St.
 217  Zak Smrekar               =  +2.82      272  |   +1.60  313 |   +1.22  412 |  +14.76  418 |  Boston College
 218  François Wibaut           =  +2.82      160  |   +1.41  418 |   +1.41  310 |  +19.86  203 |  Penn St.
 219  Will Hornseth             =  +2.82      207  |   +2.58   60 |   +0.23 1366 |  +25.31   77 |  Utah St.
 220  Dillon Battie             =  +2.81      228  |   +2.33  106 |   +0.48 1040 |  +15.12  404 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Connor May                =  +2.81      140  |   +0.89  771 |   +1.92  121 |  +10.83  671 |  Yale
 222  Latrell Davis             =  +2.81      267  |   +2.34  103 |   +0.47 1063 |  +14.13  451 |  San Diego St.
 223  Arden Conyers             =  +2.80      142  |   +1.16  566 |   +1.64  208 |  +19.07  229 |  Charlotte
 224  Aidan Mahaney             =  +2.79      184  |   +2.11  155 |   +0.69  827 |  +18.33  262 |  UC Santa Barbara
 225  Kenny Noland              =  +2.79      124  |   +0.94  726 |   +1.85  138 |  +20.12  194 |  Michigan
 226  Tate Sage                 =  +2.79      142  |   +1.28  495 |   +1.51  256 |  +27.00   53 |  Iowa
 227  Sam Alexis                =  +2.79      164  |   +1.50  364 |   +1.29  366 |  +25.15   80 |  Indiana
 228  Kalek House               =  +2.78      219  |   +0.97  697 |   +1.81  150 |  +14.09  456 |  Xavier
 229  Jason Crowe Jr            =  +2.78      314  |   +1.93  194 |   +0.85  689 |  +19.61  214 |  Missouri
 230  Dior Johnson              =  +2.77      327  |   +1.88  214 |   +0.90  640 |   +9.83  757 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Latrell Allmond           =  +2.76      137  |   +1.20  537 |   +1.56  236 |  +25.55   73 |  Oklahoma St.
 232  Gavin Walsh               =  +2.76      281  |   +2.65   52 |   +0.11 1524 |  +11.70  616 |  UNCW
 233  Amadou Seini              =  +2.75      125  |   +0.82  822 |   +1.94  117 |  +24.01  104 |  West Virginia
 234  Robert Miller III         =  +2.75      183  |   +1.59  323 |   +1.16  452 |  +25.90   69 |  Miami (FL)
 235  Quentin Jones             =  +2.75      287  |   +1.95  183 |   +0.79  729 |  +11.11  650 |  Saint Louis
 236  KJ Lewis                  =  +2.74      244  |   +1.30  472 |   +1.44  296 |  +19.63  212 |  Southern California
 237  Roko Prkačin              =  +2.74      232  |   +1.69  282 |   +1.05  519 |  +16.34  351 |  Penn St.
 238  Shaun Arnold              =  +2.73      186  |   +1.07  623 |   +1.65  204 |  +15.04  408 |  Tennessee Tech
 239  Armoni Zeigler            =  +2.72      283  |   +0.96  705 |   +1.76  166 |  +13.69  478 |  Boston College
 240  Johann Grünloh            =  +2.71      304  |   +1.08  616 |   +1.63  212 |  +18.24  268 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Justin Ray                =  +2.71      263  |   +2.58   61 |   +0.13 1504 |  +14.17  449 |  Wake Forest
 242  Chauncey Wiggins          =  +2.70      113  |   +1.82  229 |   +0.88  650 |  +16.29  353 |  Gonzaga
 243  Brock Harding             =  +2.69      316  |   +1.92  199 |   +0.77  750 |  +12.46  559 |  TCU
 244  Jakai Newton              =  +2.68      238  |   +0.78  848 |   +1.90  124 |   +9.57  773 |  UMass Lowell
 245  Josh Hubbard              =  +2.68      295  |   +1.41  412 |   +1.27  382 |  +10.12  733 |  Mississippi St.
 246  Lachlan Crate             =  +2.68      181  |   +0.73  891 |   +1.96  112 |  +23.87  108 |  Murray St.
 247  Nick Janowski             =  +2.67      308  |   +1.33  454 |   +1.34  344 |  +14.96  411 |  Davidson
 248  Eduardo Klafke            =  +2.67      300  |   +2.77   38 |   -0.11 1812 |  +14.00  464 |  Butler
 249  George Kimble III         =  +2.66      165  |   +1.50  367 |   +1.16  450 |  +18.59  247 |  Auburn
 250  Nikos Chitikoudis         =  +2.65      163  |   +0.56 1061 |   +2.10   77 |  +17.69  298 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Kamai Samuels             =  +2.65      220  |   +2.03  167 |   +0.62  900 |  +13.98  466 |  Tennessee Tech
 252  Matas Deniusas            =  +2.65      216  |   +1.72  270 |   +0.93  610 |  +19.82  206 |  Rhode Island
 253  Marcus Scurry             =  +2.64      142  |   +2.34  100 |   +0.30 1272 |  +13.15  508 |  SFA
 254  Alex Samodurov            =  +2.64      109  |   +1.14  583 |   +1.50  261 |  +21.74  155 |  North Carolina
 255  Ethan Roberts             =  +2.63      267  |   +1.01  662 |   +1.61  219 |  +14.90  413 |  Notre Dame
 256  Anthony Felesi            =  +2.62      268  |   +0.22 1418 |   +2.41   42 |  +17.78  294 |  Oklahoma St.
 257  Keitenn Bristow           =  +2.61      146  |   +1.21  528 |   +1.40  317 |  +16.97  329 |  Alabama
 258  Christian Gurdak          =  +2.61      198  |   +2.14  145 |   +0.47 1057 |  +12.76  535 |  Rutgers
 259  Dimp Pernell              =  +2.61      239  |   +1.08  619 |   +1.52  248 |  +22.30  140 |  Texas St.
 260  Tomislav Buljan           =  +2.60      207  |   +1.99  179 |   +0.61  905 |  +12.06  585 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Benjamin Bill             =  +2.60      240  |   +1.75  260 |   +0.85  684 |  +15.84  365 |  St. Bonaventure
 262  Elias Rapieque            =  +2.60      132  |   +0.12 1539 |   +2.48   36 |  +12.56  551 |  Loyola Chicago
 263  Chance Gladden            =  +2.60      243  |   +3.48   13 |   -0.88 2657 |  +14.48  438 |  San Diego St.
 264  Blake Ellwein             =  +2.60       77  |   +1.01  670 |   +1.59  223 |  +25.39   75 |  South Dakota St.
 265  Chris Tadjo               =  +2.59      195  |   +0.70  910 |   +1.89  125 |  +15.40  390 |  Santa Clara
 266  Tristan Reed              =  +2.58      162  |   +1.74  265 |   +0.84  690 |  +14.87  414 |  Mississippi St.
 267  Jaylon Dean-Vines         =  +2.58      112  |   +1.78  253 |   +0.80  720 |  +13.71  476 |  McNeese
 268  Benjamin Ahmed            =  +2.57      122  |   +0.95  718 |   +1.63  213 |  +27.31   48 |  Oklahoma St.
 269  Jacobe Coleman            =  +2.57      219  |   +0.91  759 |   +1.66  202 |   +0.86 1513 |  Sam Houston
 270  Ismaila Diagne            =  +2.57      205  |   +1.39  425 |   +1.17  441 |  +10.93  668 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Karson Templin            =  +2.56      190  |   +1.41  417 |   +1.15  459 |  +22.59  136 |  Utah St.
 272  Carmelo Pacheco           =  +2.56      198  |   +2.93   30 |   -0.36 2127 |  +12.10  580 |  UCF
 273  Gavin Hightower           =  +2.56      189  |   -1.08 2785 |   +3.64    3 |  +13.90  469 |  Providence
 274  Riley Allenspach          =  +2.56      121  |   +2.49   74 |   +0.07 1579 |  +23.93  106 |  Cincinnati
 275  Kristian Payne            =  +2.56      123  |   +0.84  805 |   +1.72  182 |  +14.33  442 |  CSU Bakersfield
 276  Trent Perry               =  +2.56      275  |   +0.14 1506 |   +2.42   39 |  +20.92  176 |  UCLA
 277  Taylen Kinney             =  +2.55      262  |   +1.42  411 |   +1.13  471 |  +18.48  253 |  Kansas
 278  Wes Enis                  =  +2.55      326  |   +2.14  143 |   +0.41 1143 |   +8.63  839 |  Creighton
 279  Jordan Pope               =  +2.55      271  |   +1.68  283 |   +0.87  667 |  +17.79  293 |  Texas A&M
 280  Andrea Holden             =  +2.53      203  |   +1.29  488 |   +1.24  404 |  +16.56  341 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Fredrick King             =  +2.53      127  |   +1.94  192 |   +0.59  929 |  +14.94  412 |  Creighton
 282  Damari Wheeler-Thomas     =  +2.52      300  |   +2.09  158 |   +0.44 1096 |  +11.13  647 |  Boise St.
 283  Jackson McAndrew          =  +2.52      193  |   +2.60   59 |   -0.08 1776 |  +13.35  497 |  Creighton
 284  Jake Wilkins              =  +2.52      216  |   +1.82  230 |   +0.70  807 |  +10.28  722 |  California
 285  Ilias Kamardine           =  +2.51      225  |   -0.06 1757 |   +2.57   30 |  +18.30  263 |  Ole Miss
 286  Kolby King                =  +2.50      159  |   +1.68  284 |   +0.82  706 |  +17.90  285 |  Auburn
 287  Jayden Reid               =  +2.50      346  |   +1.49  369 |   +1.01  563 |   +6.24 1013 |  Memphis
 288  Silas Demary Jr.          =  +2.50      236  |   +1.63  303 |   +0.87  666 |  +12.19  575 |  UConn
 289  Jordan Ross               =  +2.49      235  |   +1.69  281 |   +0.80  722 |   +9.42  788 |  California
 290  Lefteris Liotopoulos      =  +2.49      168  |   +0.81  829 |   +1.68  199 |  +21.17  165 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Blake Harper              =  +2.49      240  |   +1.80  241 |   +0.68  831 |  +11.04  657 |  VCU
 292  Adam Olsen                =  +2.48      209  |   +1.22  522 |   +1.26  388 |  +16.10  359 |  Auburn
 293  Jackson Fields            =  +2.48      240  |   +1.91  201 |   +0.57  950 |  +12.76  534 |  Georgia Tech
 294  Daniel Culberson          =  +2.48      113  |   +1.27  500 |   +1.21  415 |  +14.25  444 |  CSUN
 295  Aiden Sherrell            =  +2.48      260  |   +1.29  482 |   +1.18  430 |  +24.08  101 |  Indiana
 296  Marcus Millender          =  +2.47      246  |   +2.01  173 |   +0.47 1061 |  +12.66  543 |  Georgia
 297  Kamrin Oriol              =  +2.47      140  |   +1.63  301 |   +0.84  697 |  +17.13  321 |  Akron
 298  Christian Collins         =  +2.47      129  |   +1.62  305 |   +0.85  685 |  +24.07  102 |  Southern California
 299  Garwey Dual               =  +2.46      156  |   +1.78  251 |   +0.69  826 |  +11.90  600 |  Syracuse
 300  Amari Evans               =  +2.46      174  |   +2.06  161 |   +0.40 1159 |  +26.07   66 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Mantas Juzenas            =  +2.46      352  |   +2.32  108 |   +0.13 1496 |  +10.53  698 |  Saint Mary's (CA)
 302  Paul McNeil, Jr.          =  +2.45      315  |   +2.13  148 |   +0.32 1243 |  +14.75  419 |  NC State
 303  Tom Koppens               =  +2.45      209  |   +2.24  125 |   +0.21 1402 |   +8.73  834 |  CSU Bakersfield
 304  Jahari Long               =  +2.45      256  |   +0.68  931 |   +1.77  164 |  +14.09  457 |  Wichita St.
 305  Ahmad Nowell              =  +2.44      170  |   +2.01  172 |   +0.43 1108 |  +15.17  402 |  VCU
 306  Nick Dorn                 =  +2.44      209  |   +1.17  561 |   +1.28  373 |  +23.88  107 |  Miami (FL)
 307  Landen Joseph             =  +2.44      238  |   +1.02  655 |   +1.41  307 |  +10.52  700 |  Dayton
 308  Garrett Sundra            =  +2.43      232  |   +1.63  302 |   +0.80  721 |  +10.56  695 |  James Madison
 309  Myles Colvin              =  +2.43      183  |   +1.34  451 |   +1.10  489 |  +18.23  269 |  Cincinnati
 310  DeShawn Harris-Smith      =  +2.43      262  |   +1.10  600 |   +1.33  348 |   +6.89  957 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jalen Reece               =  +2.43      147  |   +1.09  608 |   +1.33  346 |  +25.38   76 |  Texas A&M
 312  Caden Hinker              =  +2.42      164  |   +2.28  118 |   +0.15 1480 |  +18.79  238 |  Lamar University
 313  Eemeli Yalaho             =  +2.42      156  |   +2.23  126 |   +0.19 1420 |  +19.80  208 |  NC State
 314  Xaivian Lee               =  +2.42      203  |   +0.02 1657 |   +2.40   44 |  +12.21  574 |  Gonzaga
 315  Gabriel Pozzato           =  +2.42      172  |   +1.83  225 |   +0.59  931 |  +18.09  278 |  Xavier
 316  DeWayne Brown II          =  +2.41      273  |   +0.34 1284 |   +2.07   84 |  +11.43  631 |  Tennessee
 317  Kahmare Holmes            =  +2.41      150  |   +1.26  511 |   +1.16  455 |  +21.78  153 |  DePaul
 318  Malik Presley             =  +2.41      110  |   +0.94  722 |   +1.47  285 |  +22.54  137 |  George Mason
 319  Jared Turner              =  +2.41      201  |   +1.79  245 |   +0.61  906 |  +12.05  589 |  Old Dominion
 320  Jonah Hinton              =  +2.40      265  |   +1.70  275 |   +0.70  815 |  +17.32  311 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jalen Cox                 =  +2.40      125  |   +0.36 1262 |   +2.04   92 |  +26.53   61 |  Southern California
 322  Sebastian Wilkins         =  +2.40      162  |   +0.88  786 |   +1.52  251 |  +18.05  279 |  Duke
 323  Luigi Suigo               =  +2.40      200  |   +0.83  812 |   +1.56  235 |  +11.82  606 |  Villanova
 324  Magoon Gwath              =  +2.40      167  |   +0.59 1025 |   +1.81  153 |  +19.42  218 |  DePaul
 325  Baraka Okojie             =  +2.39      249  |   +0.45 1154 |   +1.93  118 |  +15.75  370 |  George Mason
 326  Brandon Benjamin          =  +2.39      167  |   +0.23 1399 |   +2.16   72 |  +19.05  230 |  Boston College
 327  Josiah Sanders            =  +2.38       80  |   +1.56  336 |   +0.82  703 |  +12.03  591 |  Montana
 328  Koree Cotton              =  +2.38      228  |   +1.02  661 |   +1.36  334 |  +16.65  339 |  DePaul
 329  Lovro Urbiha              =  +2.36      224  |   +1.32  460 |   +1.04  530 |  +20.88  177 |  George Washington
 330  Rikus Schulte             =  +2.36      134  |   +1.30  479 |   +1.07  510 |  +17.09  322 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Dylan Grant               =  +2.36      162  |   +0.19 1443 |   +2.16   71 |  +15.31  396 |  Charlotte
 332  Ben Roseborough           =  +2.36      242  |   +1.95  184 |   +0.41 1149 |  +10.54  697 |  Towson
 333  Vangelis Zougris          =  +2.35      280  |   +2.55   64 |   -0.19 1909 |  +11.67  617 |  Saint Mary's (CA)
 334  Gavin Ward                =  +2.34      178  |   +1.15  573 |   +1.19  428 |  +10.59  692 |  William & Mary
 335  Parker Gerrits            =  +2.34      201  |   +1.02  658 |   +1.32  352 |  +18.26  266 |  Wyoming
 336  Mackenzie Mgbako          =  +2.34      276  |   +0.53 1084 |   +1.81  151 |  +17.79  292 |  Texas A&M
 337  Seydou Traore             =  +2.33      161  |   +0.71  899 |   +1.62  217 |  +16.95  330 |  West Virginia
 338  Andrija Grbovic           =  +2.33      132  |   +0.90  763 |   +1.43  300 |  +21.13  167 |  Oklahoma St.
 339  Felix Kossaras            =  +2.33      189  |   +0.34 1290 |   +1.99  105 |  +24.95   85 |  George Washington
 340  Kash Polk                 =  +2.32      165  |   +0.82  818 |   +1.50  266 |   +7.01  950 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Tyler Bike                =  +2.32      279  |   -0.17 1875 |   +2.49   35 |   +6.86  959 |  New Hampshire
 342  Cam Hutson                =  +2.32      141  |   +1.83  227 |   +0.49 1037 |  +18.37  258 |  Saint Louis
 343  Styles Phipps             =  +2.30      225  |   +0.60 1010 |   +1.70  189 |  +14.18  447 |  Nevada
 344  Josiah Moseley            =  +2.30      130  |   -0.38 2143 |   +2.68   28 |  +24.80   90 |  Texas Tech
 345  Stas Sivka                =  +2.30      128  |   +1.34  445 |   +0.95  585 |  +14.04  460 |  William & Mary
 346  Mason Bendinger           =  +2.30      142  |   +1.94  189 |   +0.35 1213 |  +13.58  484 |  Western Mich.
 347  Kellen Thames             =  +2.29      200  |   +0.54 1079 |   +1.75  170 |  +14.16  450 |  Saint Louis
 348  Cole Franklin             =  +2.28      179  |   +1.02  659 |   +1.26  394 |   +9.87  756 |  North Texas
 349  Ilija Milijasevic         =  +2.27      212  |   +1.32  461 |   +0.95  587 |  +15.11  405 |  Wright St.
 350  Gregory Dunson Jr         =  +2.27      116  |   +1.30  477 |   +0.98  578 |  +13.46  490 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Domen Petrovic            =  +2.27       74  |   +0.39 1226 |   +1.88  127 |  +25.53   74 |  Florida
 352  Alvaro Folgueiras         =  +2.26      256  |   +2.02  168 |   +0.24 1355 |   +9.46  783 |  Louisville
 353  Josh Scovens              =  +2.25      314  |   +1.20  529 |   +1.05  522 |  +14.11  452 |  Davidson
 354  RJ Smith                  =  +2.25      164  |   +0.37 1249 |   +1.88  130 |  +17.66  301 |  UC Santa Barbara
 355  Bobby Durkin              =  +2.24      231  |   +0.98  691 |   +1.27  385 |  +15.35  393 |  Minnesota
 356  Renars Sondors            =  +2.24      121  |   +2.28  116 |   -0.04 1726 |  +20.39  190 |  Wyoming
 357  Kaden Gumbs               =  +2.24      210  |   +1.09  614 |   +1.15  460 |  +21.99  148 |  Texas St.
 358  Zymicah Wilkins           =  +2.24      146  |   +2.98   29 |   -0.74 2529 |  +20.57  183 |  NC State
 359  Arness Lawson             =  +2.24      167  |   +1.29  484 |   +0.94  602 |  +13.94  468 |  Duquesne
 360  Gavin Placide             =  +2.23      301  |   +0.93  736 |   +1.30  364 |  +12.35  567 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Josiah Lake II            =  +2.23      269  |   +1.38  434 |   +0.85  683 |  +18.15  275 |  Oregon St.
 362  Joe Sterling              =  +2.23      124  |   +1.66  292 |   +0.56  964 |  +26.87   56 |  Texas
 363  Jason Schofield           =  +2.22      171  |   +1.54  343 |   +0.68  835 |  +11.02  658 |  Loyola Chicago
 364  Abass Bodija              =  +2.22      216  |   -0.06 1754 |   +2.28   56 |  +10.97  664 |  Fordham
 365  Jalen Stokes              =  +2.22      261  |   +0.98  687 |   +1.24  407 |   +7.71  903 |  UC Davis
 366  Christian Bliss           =  +2.22      186  |   +0.36 1270 |   +1.86  137 |  +13.55  485 |  Stanford
 367  Kaspar Sepp               =  +2.20      198  |   +1.50  363 |   +0.70  808 |   +8.91  821 |  Cornell
 368  Jahnathan Lamothe         =  +2.20      219  |   +0.73  888 |   +1.47  280 |  +10.78  674 |  UNCW
 369  Leon Bond III             =  +2.20       92  |   +0.44 1162 |   +1.76  169 |  +23.57  115 |  Iowa St.
 370  Zayden High               =  +2.20      235  |   +0.81  827 |   +1.39  324 |  +16.11  358 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Braden Hausen             =  +2.19      255  |   +0.67  941 |   +1.52  250 |  +15.31  395 |  High Point
 372  Brett Decker Jr.          =  +2.19      209  |   +1.88  212 |   +0.31 1258 |  +17.70  297 |  Baylor
 373  Jalen Haynes              =  +2.19      263  |   +1.51  362 |   +0.68  833 |   +7.41  930 |  Southern Ill.
 374  RJ Keene                  =  +2.18       90  |   +1.31  471 |   +0.88  654 |  +24.16  100 |  NC State
 375  Kyan Evans                =  +2.17      276  |   +0.90  764 |   +1.27  378 |  +13.35  498 |  Minnesota
 376  Leonardo Marangon         =  +2.17      157  |   +0.71  902 |   +1.46  288 |  +12.52  555 |  Providence
 377  Brooks Bahr               =  +2.17      135  |   +1.11  596 |   +1.06  517 |  +19.14  225 |  BYU
 378  Ege Demir                 =  +2.17      131  |   +1.17  559 |   +1.00  567 |  +15.46  386 |  Duquesne
 379  Arminas Vilkas            =  +2.17      195  |   +1.54  347 |   +0.63  881 |   +8.82  825 |  UT Martin
 380  Kayden Mingo              =  +2.17      257  |   +1.53  348 |   +0.63  883 |  +12.63  545 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Gicarri Harris            =  +2.17      195  |   +1.68  285 |   +0.49 1035 |  +12.09  582 |  Purdue
 382  Dorian Grosber            =  +2.17      358  |   +1.49  371 |   +0.67  846 |   +2.68 1332 |  Northeastern
 383  Aleksas Bieliauskas       =  +2.16      216  |   +0.40 1218 |   +1.77  163 |  +14.72  422 |  South Carolina
 384  Brayden Gross             =  +2.16      187  |   +2.50   72 |   -0.34 2100 |   +7.94  886 |  NIU
 385  Isaac Williams            =  +2.16      209  |   +0.65  961 |   +1.51  258 |  +16.28  355 |  Baylor
 386  Semaj Stampley            =  +2.16      145  |   +2.35   99 |   -0.19 1898 |  +13.03  512 |  South Dakota St.
 387  Cavin Holden              =  +2.16      205  |   +1.83  228 |   +0.33 1236 |   +4.78 1123 |  Montana St.
 388  ZZ Clark                  =  +2.16      159  |   +1.00  674 |   +1.15  461 |  +10.74  677 |  William & Mary
 389  Joel Foxwell              =  +2.16      298  |   +0.94  732 |   +1.22  413 |  +13.51  488 |  Arizona St.
 390  Sebastian Rancik          =  +2.15      305  |   +2.52   69 |   -0.36 2128 |  +16.88  333 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Emmanuel Manyuon          =  +2.15      279  |   +0.09 1570 |   +2.06   89 |   +9.45  786 |  Marshall
 392  Noah Taitz                =  +2.15      152  |   +0.75  876 |   +1.40  322 |   +3.15 1286 |  Lindenwood
 393  Braden East               =  +2.15      122  |   +1.14  579 |   +1.00  566 |  +27.53   46 |  Houston
 394  Garret Dutro              =  +2.14       71  |   +0.94  729 |   +1.20  422 |  +14.54  436 |  Montana
 395  Dez White                 =  +2.14      128  |   +1.57  331 |   +0.57  958 |  +10.04  742 |  Temple
 396  Dillan Shaw               =  +2.14      306  |   +1.25  512 |   +0.89  644 |  +13.17  506 |  Arizona St.
 397  Tru Washington            =  +2.14      290  |   +0.89  772 |   +1.25  403 |  +10.50  703 |  Xavier
 398  Trent Lincoln             =  +2.14      118  |   +0.83  813 |   +1.30  363 |  +22.63  133 |  TCU
 399  Layne Taylor              =  +2.13      345  |   +1.11  598 |   +1.02  554 |   +7.88  895 |  Arkansas St.
 400  Tyler Johnson             =  +2.12      206  |   +0.48 1129 |   +1.64  209 |  +13.64  480 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Jacolb Fredson-Cole       =  +2.12      272  |   +2.11  154 |   +0.01 1647 |   +7.60  913 |  Georgia St.
 402  Bryson Tiller             =  +2.12      272  |   +1.06  631 |   +1.06  512 |  +18.40  256 |  Missouri
 403  Jacob Lanier              =  +2.12      101  |   +1.15  576 |   +0.97  581 |  +27.55   45 |  Nebraska
 404  Tahj Staveskie            =  +2.12      214  |   +0.25 1381 |   +1.87  135 |  +11.76  612 |  Akron
 405  Zaide Lowery              =  +2.11      165  |   -0.17 1868 |   +2.28   55 |  +12.40  563 |  Dayton
 406  Eric Dibami               =  +2.11      142  |   +1.04  642 |   +1.07  501 |  +18.18  272 |  UC Santa Barbara
 407  Aleksa Milenkovic         =  +2.11       94  |   +1.08  621 |   +1.03  542 |  +12.01  593 |  California Baptist
 408  Jason Jakstys             =  +2.11       77  |   +1.70  278 |   +0.41 1144 |  +37.47    2 |  Illinois
 409  Marcus Spears Jr.         =  +2.11      200  |   +0.39 1221 |   +1.71  183 |  +21.46  161 |  Texas
 410  Blue Cain                 =  +2.10      280  |   +1.36  439 |   +0.74  773 |  +10.40  714 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Jordan Frison             =  +2.09      231  |   +1.85  219 |   +0.24 1351 |  +13.30  501 |  Wichita St.
 412  Peyton Law                =  +2.09      161  |   +0.73  886 |   +1.36  332 |   +9.45  785 |  South Alabama
 413  Elijah Crawford           =  +2.09      259  |   +1.28  492 |   +0.81  716 |  +10.46  708 |  Villanova
 414  Jakub Nečas               =  +2.09      218  |   +1.21  525 |   +0.87  656 |  +16.90  332 |  South Carolina
 415  Khaden Bennett            =  +2.09      228  |   +1.68  288 |   +0.41 1142 |  +16.49  344 |  Wyoming
 416  Ousmane Ndiaye            =  +2.09      148  |   +1.88  210 |   +0.20 1406 |  +11.41  632 |  Kentucky
 417  Rubén Prey                =  +2.08      269  |   +0.88  780 |   +1.20  425 |  +16.79  335 |  St. John's (NY)
 418  Ari Fulton                =  +2.07      245  |   +0.86  796 |   +1.21  418 |  +14.48  437 |  St. Bonaventure
 419  Tim Ibukunoluwa           =  +2.06      329  |   +1.81  235 |   +0.25 1342 |   +5.24 1094 |  Siena
 420  Jake Ensminger            =  +2.06      316  |   +0.56 1049 |   +1.50  263 |   +9.22  800 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Jean Aranguren            =  +2.06      216  |   +1.04  640 |   +1.02  551 |  +20.80  180 |  George Washington
 422  Shon Abaev                =  +2.06      191  |   +0.90  765 |   +1.16  458 |  +21.93  150 |  Florida St.
 423  Dorian Finister           =  +2.06      183  |   +0.38 1245 |   +1.68  197 |  +11.33  636 |  Charlotte
 424  Chadlyn Traylor           =  +2.05      196  |   +1.43  401 |   +0.62  897 |  +16.48  345 |  Wright St.
 425  Ade Popoola               =  +2.05      234  |   +1.24  517 |   +0.82  707 |  +13.84  470 |  DePaul
 426  Terry Copeland Jr.        =  +2.05      125  |   +0.43 1181 |   +1.62  215 |  +17.34  310 |  Seton Hall
 427  Ahmere Carson             =  +2.05      213  |   +0.88  788 |   +1.17  444 |   +0.19 1578 |  Green Bay
 428  Aiden Argabright          =  +2.05      271  |   +1.12  591 |   +0.93  612 |   +8.34  858 |  Richmond
 429  Bol Agu                   =  +2.04      174  |   +0.30 1334 |   +1.75  174 |   +3.67 1228 |  FDU
 430  Jaden Henley              =  +2.04      258  |   -0.06 1760 |   +2.10   76 |  +12.69  539 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Will Heimbrodt            =  +2.04      302  |   +0.16 1486 |   +1.88  128 |  +13.38  496 |  Seattle U
 432  Xzayvier Brown            =  +2.04      241  |   +0.46 1148 |   +1.57  231 |   +8.28  861 |  Oklahoma
 433  Trevan Leonhardt          =  +2.03      165  |   +1.81  233 |   +0.22 1390 |  +20.07  195 |  Nebraska
 434  Dominick Stewart          =  +2.03      264  |   +1.36  437 |   +0.66  853 |   +8.09  877 |  Richmond
 435  Roman Siulepa             =  +2.02      138  |   +0.38 1242 |   +1.65  206 |  +21.48  159 |  Ole Miss
 436  Trey Green                =  +2.02      269  |   +2.12  152 |   -0.10 1804 |  +10.06  738 |  Saint Louis
 437  Jayden Jones              =  +2.01      145  |   +0.41 1200 |   +1.61  220 |   -1.66 1757 |  Tennessee St.
 438  Zach Philipkoski          =  +2.01      253  |   +1.41  419 |   +0.60  921 |  +14.31  443 |  St. Bonaventure
 439  Mekhi Mason               =  +2.01      295  |   +1.34  449 |   +0.67  849 |   +7.58  914 |  San Jose St.
 440  Nate Pickens              =  +2.00      146  |   +0.73  882 |   +1.26  387 |  +18.48  252 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Jax Kerr                  =  +2.00      133  |   +1.56  337 |   +0.44 1093 |  +17.96  282 |  Saint Louis
 442  Christian Hammond         =  +2.00      234  |   +2.11  156 |   -0.11 1815 |  +15.89  362 |  NC State
 443  Darin Smith, Jr.          =  +1.99      143  |   +2.12  151 |   -0.13 1839 |  +15.69  373 |  Rutgers
 444  Isaac Carr                =  +1.99      242  |   +0.82  824 |   +1.18  440 |  +12.32  570 |  Wake Forest
 445  Mekhi Wallace             =  +1.99       74  |   +1.01  667 |   +0.98  577 |   +5.26 1091 |  A&M-Corpus Christi
 446  Braeden Smith             =  +1.98      332  |   +2.23  127 |   -0.24 1971 |  +11.56  626 |  Notre Dame
 447  Donovan Atwell            =  +1.98      204  |   +0.23 1397 |   +1.75  172 |  +15.46  387 |  Texas Tech
 448  Miles Byrd                =  +1.98      302  |   +0.18 1460 |   +1.80  156 |   +7.54  918 |  Providence
 449  Mading Kuany              =  +1.98       91  |   +0.77  859 |   +1.21  414 |  +19.02  231 |  Georgia
 450  Zacch Wiggins             =  +1.98      243  |   +1.13  586 |   +0.85  687 |   +9.26  797 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Emmanuel Kanga            =  +1.97      188  |   +0.60 1011 |   +1.37  328 |  +16.38  348 |  George Mason
 452  Tristan Beckford          =  +1.97      234  |   +1.66  290 |   +0.30 1263 |   +7.51  923 |  Bowling Green
 453  David Douglas Jr.         =  +1.97      281  |   +2.46   83 |   -0.49 2259 |   +6.67  976 |  NIU
 454  Alex Lloyd                =  +1.97       95  |   +1.45  389 |   +0.51 1015 |  +25.16   79 |  Florida
 455  Isaiah Brown              =  +1.97      121  |   +1.30  476 |   +0.67  851 |  +17.05  325 |  Florida
 456  Dominic Eason             =  +1.96      122  |   +0.92  755 |   +1.04  534 |  +18.34  261 |  Lamar University
 457  Azavier Robinson          =  +1.96      177  |   +2.39   89 |   -0.43 2207 |  +21.87  151 |  UCLA
 458  Martin Kalu               =  +1.96      205  |   +1.28  494 |   +0.68  840 |   +6.29 1005 |  Col. of Charleston
 459  Christian Jeffrey         =  +1.96      165  |   -0.07 1762 |   +2.02   95 |  +10.49  704 |  Loyola Chicago
 460  Talis Soulhac             =  +1.96      212  |   +0.22 1415 |   +1.74  175 |  +19.84  204 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Sharron Young             =  +1.95      226  |   +0.53 1083 |   +1.42  306 |   +3.35 1267 |  Western Ky.
 462  Torey Alston              =  +1.95      196  |   +2.79   36 |   -0.83 2605 |  +11.98  595 |  VCU
 463  Zvonimir Ivisic           =  +1.95      115  |   +0.37 1250 |   +1.58  230 |  +27.30   49 |  Illinois
 464  Isaiah West               =  +1.95      176  |   +0.21 1429 |   +1.74  176 |   +7.94  888 |  Belmont
 465  KJ Cochran                =  +1.95       72  |   +1.43  403 |   +0.52 1005 |  +19.86  202 |  Santa Clara
 466  Brenen Lorient            =  +1.95      214  |   +1.70  277 |   +0.25 1350 |  +14.55  434 |  West Virginia
 467  Jaxon Kohler              =  +1.94      210  |   +2.18  136 |   -0.23 1958 |  +16.33  352 |  BYU
 468  Divine Ugochukwu          =  +1.94      192  |   +0.25 1384 |   +1.70  190 |  +21.57  158 |  LSU
 469  Drew Fielder              =  +1.94      191  |   +1.85  222 |   +0.10 1547 |   +9.49  781 |  Alabama
 470  Caleb Williams            =  +1.94      161  |   +1.71  274 |   +0.24 1359 |  +15.10  407 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Aziz Olajuwon             =  +1.94      228  |   +1.64  297 |   +0.30 1275 |   +9.80  758 |  Stanford
 472  Patton Pinkins            =  +1.94      211  |   +0.41 1201 |   +1.53  246 |  +18.39  257 |  Ole Miss
 473  Juslin Bodo Bodo          =  +1.94      134  |   +1.31  464 |   +0.62  891 |  +19.98  199 |  Baylor
 474  Yanis Bamba               =  +1.94      152  |   -0.27 1987 |   +2.20   65 |   +3.51 1248 |  Maine
 475  Eric Mahaffey             =  +1.93      166  |   +0.66  949 |   +1.27  381 |  +15.81  366 |  Cincinnati
 476  Caleb Sanders             =  +1.93      287  |   +2.32  110 |   -0.38 2156 |   +8.10  875 |  Tennessee Tech
 477  Gavin Sykes               =  +1.92      216  |   +0.64  973 |   +1.29  365 |  +12.06  587 |  TCU
 478  Antonio Chol              =  +1.92       70  |   +0.56 1060 |   +1.37  331 |  +26.68   59 |  UC Santa Barbara
 479  Rueben Chinyelu           =  +1.92      234  |   +2.47   79 |   -0.55 2325 |  +12.93  519 |  Florida
 480  Darius Bivins             =  +1.92      262  |   +1.26  508 |   +0.66  860 |  +10.73  678 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Jahmere Tripp             =  +1.91      196  |   +1.68  287 |   +0.23 1368 |  +17.83  290 |  Rhode Island
 482  Reed Bailey               =  +1.91      112  |   +0.34 1297 |   +1.57  232 |  +22.59  135 |  St. John's (NY)
 483  Joey Chammaa              =  +1.90      309  |   +0.85  803 |   +1.05  523 |   +6.79  963 |  San Jose St.
 484  Miles Heide               =  +1.90      156  |   +0.43 1178 |   +1.47  284 |  +14.46  439 |  Virginia Tech
 485  DANIEL.JAMES              =  +1.90      112  |   +0.64  972 |   +1.26  390 |  +11.13  646 |  Central Conn. St.
 486  London Jemison            =  +1.89      145  |   +1.90  205 |   -0.00 1678 |  +16.79  336 |  Alabama
 487  Braeden Carrington        =  +1.89      250  |   +1.35  444 |   +0.55  978 |   +8.57  842 |  Wisconsin
 488  Ishan Sharma              =  +1.89      266  |   +1.44  393 |   +0.45 1081 |  +10.03  743 |  Saint Louis
 489  Preston Squire            =  +1.89      225  |   +0.32 1319 |   +1.57  234 |   +7.80  899 |  Bowling Green
 490  Logan Carey               =  +1.89      126  |   +1.13  587 |   +0.76  757 |  +13.78  473 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Barrington Hargress       =  +1.89      289  |   +0.87  794 |   +1.02  552 |   +7.21  939 |  Colorado
 492  Justin Neely              =  +1.88      167  |   +2.54   66 |   -0.66 2443 |  +10.69  680 |  Colorado
 493  Elijah Fisher             =  +1.88      255  |   +1.01  671 |   +0.87  662 |  +10.04  741 |  Seton Hall
 494  Braden Pierce             =  +1.88      177  |   +0.44 1163 |   +1.43  298 |   +9.09  806 |  Col. of Charleston
 495  Teodor Simic              =  +1.88      140  |   +0.73  892 |   +1.15  462 |   +9.53  778 |  UT Arlington
 496  Rodney Brown Jr.          =  +1.87      141  |   +0.76  864 |   +1.11  479 |  +13.59  483 |  Seton Hall
 497  Nordin Kapic              =  +1.87      249  |   +0.97  693 |   +0.90  633 |   +3.68 1226 |  Campbell
 498  Owen Foxwell              =  +1.87      262  |   +1.28  496 |   +0.60  923 |   +8.52  847 |  Wisconsin
 499  Jake Fiegen               =  +1.87      285  |   +0.30 1333 |   +1.57  233 |   +9.96  750 |  Villanova
 500  Jaden Bailes              =  +1.87      171  |   +0.77  858 |   +1.10  488 |  +15.40  389 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  PJ Haggerty               =  +1.87      291  |   +0.18 1457 |   +1.68  194 |  +13.06  509 |  Texas A&M
 502  Amani Hansberry           =  +1.86      266  |   +2.35   96 |   -0.49 2264 |  +11.25  639 |  Virginia Tech
 503  Rowan Brumbaugh           =  +1.86      189  |   +0.82  820 |   +1.03  539 |  +12.44  560 |  SMU
 504  Max Weisbrod              =  +1.86      303  |   +3.75    5 |   -1.90 3187 |   +5.83 1046 |  NIU
 505  Fred Payne                =  +1.85      248  |   +2.79   35 |   -0.94 2703 |   +5.73 1052 |  Oregon
 506  Gallagher Placide         =  +1.85      200  |   +0.44 1169 |   +1.41  309 |  +14.57  433 |  Wake Forest
 507  Austin Maurer             =  +1.85      224  |   -0.37 2122 |   +2.21   62 |   +8.92  819 |  Stanford
 508  Mike Nwoko                =  +1.85      227  |   +0.57 1038 |   +1.27  374 |  +11.77  609 |  Xavier
 509  Zach Bleshoy              =  +1.85      222  |   +1.81  232 |   +0.03 1630 |   +7.57  915 |  Chattanooga
 510  Fawaz "Tacko" Ifaola      =  +1.84      159  |   +1.93  196 |   -0.09 1782 |  +10.61  688 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  EJ Horton                 =  +1.84       79  |   -0.36 2117 |   +2.20   64 |  +18.61  244 |  North Texas
 512  Cord Stansberry           =  +1.84       71  |   +1.14  580 |   +0.70  819 |  +29.17   30 |  Missouri
 513  Rakim Chaney              =  +1.84      275  |   +0.90  767 |   +0.94  604 |   +4.45 1159 |  Valparaiso
 514  Jaxon Prunty              =  +1.84      108  |   +1.24  518 |   +0.60  918 |   +8.63  840 |  Western Caro.
 515  Connor Igoe               =  +1.83      267  |   -0.18 1878 |   +2.01  102 |   +8.85  822 |  Columbia
 516  Niccolo Moretti           =  +1.83      211  |   +1.53  351 |   +0.30 1267 |  +14.20  445 |  Lamar University
 517  Tajh Ariza                =  +1.83      149  |   +0.63  976 |   +1.20  427 |   +7.15  943 |  Oregon
 518  Jarin Stevenson           =  +1.83      231  |   +0.57 1045 |   +1.26  391 |   +8.81  826 |  North Carolina
 519  Ben Defty                 =  +1.82      161  |   +0.52 1098 |   +1.31  358 |  +18.50  251 |  Arizona St.
 520  CJ Shaw                   =  +1.82      185  |   +0.64  967 |   +1.18  436 |  +15.75  371 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Patrick Wessler           =  +1.82      283  |   +1.80  242 |   +0.02 1640 |   +9.67  763 |  UNCW
 522  Tylik Weeks               =  +1.82      305  |   +0.86  798 |   +0.96  583 |   +5.77 1050 |  Memphis
 523  Brant Byers               =  +1.82      200  |   +0.41 1196 |   +1.40  318 |  +13.68  479 |  Penn St.
 524  Gavin Gores               =  +1.82      165  |   +0.31 1325 |   +1.51  259 |  +17.64  304 |  Wyoming
 525  Curtis Givens III         =  +1.82      102  |   +0.49 1121 |   +1.33  347 |  +18.16  273 |  Ohio St.
 526  Denton Forsythe           =  +1.81      117  |   +0.69  921 |   +1.13  473 |  +16.42  347 |  Tulsa
 527  ROBBIE.AVILA              =  +1.81       90  |   +1.99  178 |   -0.18 1890 |   +9.98  748 |  TCU
 528  Quel'Ron House            =  +1.81      191  |   +1.58  327 |   +0.23 1372 |  +16.54  342 |  Texas St.
 529  Micah Robinson            =  +1.81      317  |   +1.79  244 |   +0.01 1650 |  +10.87  670 |  TCU
 530  Jace Whiting              =  +1.80      217  |   +1.42  407 |   +0.38 1176 |  +10.38  716 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Shane Cherry              =  +1.80      191  |   +1.29  490 |   +0.52 1008 |   +2.35 1375 |  Mercer
 532  Alex Wilkins              =  +1.80      228  |   +1.57  332 |   +0.23 1378 |   +6.44  988 |  Kentucky
 533  Aleks Alston              =  +1.80      162  |   +0.86  797 |   +0.94  605 |   +9.67  764 |  UAB
 534  Jasen Green               =  +1.79      170  |   +1.60  315 |   +0.19 1418 |   +8.41  852 |  Creighton
 535  Trey McKenney             =  +1.79      325  |   +2.47   80 |   -0.68 2461 |   +7.64  910 |  Michigan
 536  Mason Williams            =  +1.79      176  |   +1.58  328 |   +0.21 1398 |   +9.52  779 |  Kentucky
 537  Kruz McClure              =  +1.79      202  |   -0.23 1944 |   +2.02   98 |  +15.03  409 |  DePaul
 538  Qayden Samuels            =  +1.79      183  |   +1.94  190 |   -0.16 1875 |   +9.42  787 |  Alabama
 539  Chris Davis Jr            =  +1.78      279  |   +1.61  310 |   +0.18 1439 |  +12.09  584 |  South Fla.
 540  Darrion Williams          =  +1.78      200  |   +1.05  635 |   +0.73  779 |  +15.24  398 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Keyshuan Tillery          =  +1.78      292  |   +1.07  627 |   +0.72  794 |   +8.03  880 |  Charlotte
 542  Jackson Keith             =  +1.78      206  |   +0.67  940 |   +1.11  480 |  +14.59  431 |  Davidson
 543  Promis N'Landu            =  +1.78      166  |   +0.53 1086 |   +1.25  402 |  +22.46  138 |  George Washington
 544  Ofri Naveh                =  +1.78      253  |   +0.92  754 |   +0.85  682 |   +3.70 1222 |  Middle Tenn.
 545  Hudson Greer              =  +1.77      192  |   +0.22 1417 |   +1.56  240 |   +9.76  761 |  Creighton
 546  Derin Saran               =  +1.77      276  |   +2.48   75 |   -0.71 2493 |   +7.34  934 |  Richmond
 547  Alex Steen                =  +1.77      165  |   +2.33  105 |   -0.56 2331 |  +19.00  233 |  Florida St.
 548  Shane Pendergrass         =  +1.77      133  |   +0.90  766 |   +0.87  669 |  +17.37  308 |  George Mason
 549  Denzel Aberdeen           =  +1.76      270  |   +1.81  240 |   -0.04 1731 |  +10.93  667 |  Florida
 550  Justin Pippen             =  +1.76      277  |   +1.81  231 |   -0.05 1744 |   +9.60  771 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Khadim Mboup              =  +1.76      157  |   +0.08 1586 |   +1.68  196 |  +16.13  357 |  BYU
 552  Legend Smiley             =  +1.76      246  |   +2.25  123 |   -0.49 2257 |  +17.85  288 |  Oregon St.
 553  Davion Thompson           =  +1.76      236  |   +1.91  203 |   -0.15 1864 |  +11.65  620 |  Arkansas
 554  Christian Brown           =  +1.76       68  |   +0.66  948 |   +1.09  491 |  +29.59   27 |  Ole Miss
 555  Brayden Fagbemi           =  +1.75       97  |   +0.22 1409 |   +1.53  245 |  +16.56  340 |  UC Davis
 556  Chris Loofe               =  +1.75      193  |   +0.66  957 |   +1.10  487 |  +11.44  629 |  Tulsa
 557  Sam Brown                 =  +1.75      285  |   +0.89  770 |   +0.86  671 |  +12.92  521 |  Davidson
 558  Gabe Weis                 =  +1.75      104  |   +1.60  317 |   +0.15 1475 |  +10.14  730 |  Western Ky.
 559  Maper Maker               =  +1.74       90  |   +2.10  157 |   -0.36 2119 |  +22.03  147 |  Arkansas
 560  Iyran Francis Jr.         =  +1.74      182  |   +1.10  603 |   +0.64  873 |   +9.01  814 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Austin Rapp               =  +1.74      192  |   +1.20  531 |   +0.54  987 |  +10.35  717 |  Wisconsin
 562  Andrew Phillips           =  +1.74      152  |   +1.64  300 |   +0.10 1546 |  +21.74  154 |  George Washington
 563  Jonathan Barton           =  +1.74      165  |   -0.68 2438 |   +2.41   40 |  +10.51  702 |  Towson
 564  Franck Kepnang            =  +1.73       84  |   -0.39 2146 |   +2.12   74 |  +14.01  463 |  Kentucky
 565  James Scott               =  +1.73      248  |   +1.39  428 |   +0.34 1230 |  +10.40  713 |  Georgia
 566  Jaylen Lawal              =  +1.72      232  |   +0.54 1076 |   +1.18  437 |  +10.15  729 |  Tulsa
 567  Trent Perry               =  +1.72      126  |   +2.30  112 |   -0.58 2362 |  +18.18  271 |  Kansas
 568  Makaih Williams           =  +1.72      173  |   +1.08  622 |   +0.64  874 |  +15.95  360 |  Grand Canyon
 569  Chris Johnson             =  +1.72      209  |   +1.43  399 |   +0.28 1294 |  +18.15  274 |  Oregon St.
 570  Tavari Johnson            =  +1.72      264  |   +1.41  415 |   +0.31 1259 |   +5.42 1074 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Pharaoh Compton           =  +1.72      122  |   +1.63  304 |   +0.09 1558 |   +9.57  776 |  Oregon
 572  Malique Ewin              =  +1.72      199  |   +1.71  273 |   +0.00 1658 |   +6.27 1010 |  Oregon
 573  Benjamin Schuch           =  +1.71       70  |   +1.42  410 |   +0.29 1280 |  +27.99   43 |  New Mexico
 574  Pavle Nikolic             =  +1.71      120  |   -0.28 2013 |   +2.00  104 |  +19.46  216 |  Murray St.
 575  Marcus Johnson            =  +1.71      219  |   +1.50  366 |   +0.21 1397 |  +12.17  576 |  South Carolina
 576  Miro Little               =  +1.70      167  |   +0.65  963 |   +1.05  520 |  +15.42  388 |  UC Santa Barbara
 577  Terrence Hill Jr.         =  +1.70      263  |   -0.10 1795 |   +1.80  154 |  +10.66  686 |  Tennessee
 578  Drew Cooper               =  +1.70      111  |   +1.29  483 |   +0.41 1147 |   +2.64 1336 |  Southeast Mo. St.
 579  Will Garlock              =  +1.69      137  |   +0.98  690 |   +0.71  798 |   +9.97  749 |  Wisconsin
 580  Cameron Williams          =  +1.69       74  |   +0.43 1177 |   +1.26  392 |  +25.88   70 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Cooper Bowser             =  +1.69      242  |   +0.19 1448 |   +1.50  264 |  +11.88  602 |  Arkansas
 582  Chris Howell              =  +1.69      156  |   +1.26  506 |   +0.42 1127 |  +13.63  481 |  New Mexico
 583  Nolan Minessale           =  +1.69      166  |   -0.08 1772 |   +1.76  167 |  +17.14  320 |  Marquette
 584  Jojo McIver               =  +1.69      188  |   +0.60 1016 |   +1.09  492 |   +6.31  998 |  Colorado St.
 585  Elisee Assui              =  +1.68      213  |   +1.36  440 |   +0.32 1241 |  +15.64  376 |  Florida St.
 586  Corey Stephenson          =  +1.68      206  |   -0.09 1781 |   +1.77  162 |  +16.36  349 |  Ole Miss
 587  Nolan Adekunle            =  +1.68      229  |   +1.30  478 |   +0.38 1173 |  +18.26  267 |  Virginia
 588  Jahari Williamson         =  +1.68      245  |   +1.01  668 |   +0.67  848 |   +5.42 1075 |  Pepperdine
 589  Cade Norris               =  +1.68      251  |   +1.88  213 |   -0.20 1921 |   +2.39 1367 |  Samford
 590  Naithan George            =  +1.68      323  |   +0.21 1423 |   +1.47  286 |  +14.87  415 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Mark Morano               =  +1.68      146  |   +0.07 1593 |   +1.60  221 |  +17.30  314 |  Syracuse
 592  DeMarcus Surratt          =  +1.67      201  |   +0.95  711 |   +0.71  796 |   +0.01 1594 |  Bellarmine
 593  Elzie Harrington          =  +1.67      257  |   +1.12  589 |   +0.54  983 |  +11.87  604 |  San Diego St.
 594  T.O. Barrett              =  +1.67      130  |   -0.34 2091 |   +2.01  103 |  +23.06  125 |  Vanderbilt
 595  Mark Mitchell             =  +1.66      222  |   +1.59  325 |   +0.07 1584 |  +18.94  235 |  Missouri
 596  CJ O'Hara                 =  +1.66      230  |   +0.83  815 |   +0.83  700 |  +12.78  532 |  Wright St.
 597  Darrel Yepdo              =  +1.66      163  |   +1.33  455 |   +0.33 1239 |   +4.12 1187 |  Vermont
 598  Spencer Mahoney           =  +1.66       77  |   +0.17 1475 |   +1.49  275 |   +6.70  972 |  Denver
 599  C.J. Cox                  =  +1.66      244  |   +2.05  162 |   -0.40 2168 |   +8.95  817 |  Purdue
 600  Jamari McDowell           =  +1.65      228  |   +1.81  237 |   -0.15 1871 |  +11.12  648 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  King Grace                =  +1.65      167  |   +1.87  215 |   -0.22 1945 |  +11.32  637 |  Mississippi St.
 602  Justin Nordin             =  +1.65      126  |   +0.23 1396 |   +1.42  304 |   +0.96 1502 |  Navy
 603  Efrem Johnson             =  +1.65      163  |   +1.65  296 |   +0.00 1669 |  +11.38  634 |  Virginia Tech
 604  Courterius Scott          =  +1.65       82  |   +0.12 1545 |   +1.53  247 |  +13.70  477 |  SFA
 605  Ben Kopetzki              =  +1.65      280  |   +0.71  903 |   +0.94  606 |   +2.34 1376 |  App State
 606  Ryan Moesch               =  +1.64      215  |   +0.69  928 |   +0.95  586 |  +10.07  736 |  Syracuse
 607  Jayden Thomas             =  +1.64      106  |   +1.09  611 |   +0.55  979 |   +6.30 1001 |  North Dakota
 608  Chase Thompson            =  +1.64      267  |   +0.59 1023 |   +1.05  528 |   +7.54  921 |  Clemson
 609  Tyler Perkins             =  +1.64      284  |   -0.13 1829 |   +1.76  168 |   +8.32  859 |  Villanova
 610  Uriyah Rojas              =  +1.64      187  |   +1.49  370 |   +0.14 1489 |  +15.65  375 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Brigham Rogers            =  +1.63      239  |   -0.28 2004 |   +1.91  122 |  +18.97  234 |  Murray St.
 612  Ben Waller                =  +1.63      137  |   +1.55  341 |   +0.08 1565 |   +5.34 1085 |  UC Riverside
 613  Mervedi Miteo             =  +1.63       84  |   +1.26  509 |   +0.37 1195 |  +19.08  228 |  Rutgers
 614  BJ Plummer                =  +1.63      190  |   +0.04 1629 |   +1.58  227 |   -0.84 1680 |  North Florida
 615  Billy Richmond III        =  +1.63      284  |   +1.13  584 |   +0.49 1028 |  +10.04  740 |  Arkansas
 616  Ryan Zan                  =  +1.62      260  |   -0.35 2108 |   +1.98  109 |   +6.22 1015 |  New Hampshire
 617  Ty Owens                  =  +1.62      236  |   +1.42  408 |   +0.20 1405 |   +9.03  809 |  Tennessee Tech
 618  Braydon Hawthorne         =  +1.62      130  |   +1.04  637 |   +0.58  937 |  +10.14  731 |  Kentucky
 619  Elyjah Freeman            =  +1.62      207  |   +1.27  505 |   +0.35 1210 |  +21.12  169 |  Texas
 620  Kameron Taylor            =  +1.62      286  |   +1.67  289 |   -0.05 1746 |  +15.61  380 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Jelani Hamilton           =  +1.62      202  |   +1.93  195 |   -0.31 2066 |   +6.99  952 |  Fla. Atlantic
 622  Jaden Brown               =  +1.62      119  |   +0.02 1653 |   +1.60  222 |  +12.68  541 |  Fairfield
 623  Jalen Jackson             =  +1.62      331  |   +1.09  613 |   +0.53  996 |  +10.60  691 |  Butler
 624  Dai Dai Ames              =  +1.61      212  |   +0.92  748 |   +0.69  823 |  +10.20  727 |  Tennessee
 625  Kobe McDowell-White       =  +1.61      267  |   +1.64  298 |   -0.03 1711 |   +5.19 1099 |  Chattanooga
 626  Caleb Steger              =  +1.61       82  |   +0.95  716 |   +0.66  856 |  +21.58  157 |  Texas St.
 627  Anthony Ponga             =  +1.61      203  |   +1.89  208 |   -0.28 2023 |   +5.95 1033 |  Cal St. Fullerton
 628  Joshua Dent               =  +1.61      341  |   +1.89  207 |   -0.28 2031 |   +8.93  818 |  Saint Mary's (CA)
 629  Lino Mark                 =  +1.60      212  |   +1.81  234 |   -0.21 1932 |  +10.02  744 |  Rutgers
 630  CJ Brown                  =  +1.60      247  |   +0.63  983 |   +0.97  579 |  +14.69  427 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Colben Landrew            =  +1.60      225  |   +0.82  823 |   +0.78  741 |   +8.80  827 |  UConn
 632  Kobi Pearson              =  +1.60       93  |   +1.02  657 |   +0.57  946 |  +12.56  552 |  SFA
 633  Luke Ertel                =  +1.60      143  |   +0.95  717 |   +0.65  866 |  +12.12  579 |  Purdue
 634  Alex Mack                 =  +1.60      163  |   +0.02 1655 |   +1.58  229 |   -1.50 1732 |  Canisius
 635  Dusty Stromer             =  +1.59      254  |   +1.23  520 |   +0.36 1201 |  +10.43  711 |  San Diego
 636  Jeremiah Anderson         =  +1.59      153  |   +0.55 1074 |   +1.05  526 |   +3.97 1201 |  Merrimack
 637  Martin Carrere            =  +1.59       91  |   +1.03  650 |   +0.56  966 |  +24.98   83 |  Virginia
 638  Michael Mora              =  +1.59      177  |   +1.32  457 |   +0.27 1321 |  +15.78  368 |  Wyoming
 639  Michael Cooper            =  +1.59      243  |   +1.12  594 |   +0.47 1053 |   +6.04 1031 |  California
 640  Jan Vide                  =  +1.58       86  |   +0.60 1009 |   +0.98  576 |  +22.39  139 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  KJ Younger                =  +1.58      158  |   +0.31 1323 |   +1.27  375 |  +17.26  316 |  Texas St.
 642  Amarion Dickerson         =  +1.58      189  |   +1.61  308 |   -0.03 1712 |  +11.19  643 |  Grand Canyon
 643  Dominick Nelson           =  +1.58      259  |   +0.77  860 |   +0.81  711 |   +5.23 1096 |  Utah Valley
 644  Eli Herbert               =  +1.58      228  |   +1.53  350 |   +0.05 1601 |   +4.54 1148 |  Liberty
 645  London Praytor            =  +1.58      101  |   +0.32 1312 |   +1.26  396 |   +7.90  891 |  Montana St.
 646  Tunde Vahlberg Fasasi     =  +1.58      183  |   +0.95  709 |   +0.62  893 |  +13.27  504 |  New Mexico
 647  Teagan Moore              =  +1.57      212  |   +0.41 1197 |   +1.16  448 |   +3.44 1257 |  Western Ky.
 648  Andrew Meadow             =  +1.56      230  |   +1.38  433 |   +0.18 1435 |   +4.69 1131 |  Oregon
 649  CJ Luster                 =  +1.56      256  |   +1.78  252 |   -0.22 1942 |   +9.03  811 |  UNCW
 650  Keelan Steele             =  +1.56       94  |   +1.04  641 |   +0.52 1009 |  +10.22  726 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Justin Begg               =  +1.56      201  |   +0.99  683 |   +0.56  962 |   -1.30 1713 |  Sam Houston
 652  Vaughn Weems              =  +1.55      228  |   +1.03  652 |   +0.53  994 |  +10.97  663 |  Nevada
 653  Elijah Jones              =  +1.55      182  |   +0.23 1401 |   +1.32  349 |  +15.22  400 |  George Mason
 654  Braeden Shrewsberry       =  +1.55      312  |   +2.37   92 |   -0.82 2599 |   +9.94  751 |  Notre Dame
 655  Isaiah Brown              =  +1.55       84  |   +0.94  730 |   +0.61  910 |  +11.02  659 |  Howard
 656  Jaland Lowe               =  +1.55      312  |   +1.49  373 |   +0.06 1588 |  +10.45  709 |  Georgetown
 657  Gabe Oldham               =  +1.55      175  |   +0.06 1605 |   +1.49  274 |   +2.53 1345 |  Drake
 658  Drayton Jones             =  +1.55      241  |   +0.81  831 |   +0.74  771 |  +12.83  530 |  Butler
 659  Davante Hackett           =  +1.54      166  |   +0.72  897 |   +0.83  702 |  +12.34  569 |  Tennessee Tech
 660  AJ Bates                  =  +1.54      102  |   +0.14 1513 |   +1.41  313 |  +23.15  123 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Fedor Zugic               =  +1.54      212  |   +0.41 1207 |   +1.13  472 |  +10.60  689 |  Santa Clara
 662  Kanon Catchings           =  +1.53      262  |   +0.30 1336 |   +1.24  408 |   +8.44  850 |  Georgia
 663  Matt Able                 =  +1.53      250  |   +1.68  286 |   -0.15 1868 |   +7.45  927 |  North Carolina
 664  Mike James                =  +1.53      255  |   -0.32 2058 |   +1.84  142 |  +12.88  527 |  South Fla.
 665  Grant Randall             =  +1.52      282  |   +1.15  572 |   +0.37 1185 |   +7.70  906 |  Dayton
 666  Josh Gatete               =  +1.52      168  |   +1.19  539 |   +0.33 1237 |   +7.07  946 |  Air Force
 667  Elliot Cadeau             =  +1.52      313  |   +0.51 1102 |   +1.01  557 |   +7.95  883 |  Michigan
 668  Salim London              =  +1.52      283  |   +0.95  715 |   +0.57  951 |   +5.50 1069 |  UAB
 669  Ian Jackson               =  +1.51      261  |   +0.78  846 |   +0.73  778 |  +15.69  372 |  St. John's (NY)
 670  Riccardo Greppi           =  +1.51      141  |   -0.44 2191 |   +1.95  115 |   +0.85 1516 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Kory Mincy                =  +1.51      256  |   +0.48 1131 |   +1.03  547 |  +12.67  542 |  South Carolina
 672  Devin Royal               =  +1.50      275  |   +0.70  915 |   +0.80  719 |   +9.26  798 |  Villanova
 673  Javon Perry               =  +1.50       69  |   +0.34 1287 |   +1.16  453 |  +26.64   60 |  Rhode Island
 674  Marcis Ponder             =  +1.50      200  |   +0.95  714 |   +0.55  977 |  +17.14  319 |  Florida St.
 675  Gus Yalden                =  +1.50       78  |   +0.34 1295 |   +1.16  451 |  +12.35  566 |  Vermont
 676  Victor Payne              =  +1.50      141  |   +0.88  784 |   +0.62  899 |   +5.32 1088 |  Central Conn. St.
 677  Tahaad Pettiford          =  +1.50      211  |   +1.47  385 |   +0.03 1634 |  +12.06  588 |  Auburn
 678  Amare Bynum               =  +1.49      317  |   +1.76  256 |   -0.27 2018 |   +8.83  823 |  Ohio St.
 679  Chuck Bailey III          =  +1.49      202  |   +0.94  731 |   +0.55  974 |   +8.28  862 |  Delaware
 680  Mekhi Lowery              =  +1.48      218  |   +0.50 1117 |   +0.99  573 |   +8.64  838 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Martin Kheil              =  +1.48      153  |   -0.33 2077 |   +1.81  149 |   +7.76  901 |  Iona
 682  Peyton McCollum           =  +1.48      119  |   +1.60  316 |   -0.12 1828 |  +21.48  160 |  Iowa
 683  Roman Domon               =  +1.48      313  |   +0.29 1345 |   +1.18  431 |  +16.23  356 |  Murray St.
 684  Frankquon Sherman         =  +1.47      181  |   +0.51 1101 |   +0.96  584 |  +14.85  416 |  High Point
 685  Jordy Barnes              =  +1.47      259  |   +0.63  977 |   +0.84  694 |   +5.17 1100 |  Utah Valley
 686  Neiko Mundey              =  +1.47       83  |   +0.60 1006 |   +0.86  670 |  +26.71   58 |  Texas A&M
 687  Lamine Niang              =  +1.46       71  |   +0.31 1329 |   +1.16  457 |  +13.50  489 |  CSUN
 688  Grayson Grove             =  +1.46      179  |   +1.73  267 |   -0.27 2019 |  +14.57  432 |  Minnesota
 689  Montana Wheeler           =  +1.46      127  |   +1.21  526 |   +0.25 1343 |   +5.37 1083 |  Kansas St.
 690  Jaydon Young              =  +1.46      140  |   +0.92  750 |   +0.54  988 |  +12.06  586 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Alex Dickeson             =  +1.45      252  |   +0.86  799 |   +0.59  926 |   +7.78  900 |  Colorado
 692  Finley Bizjack            =  +1.45      234  |   +0.93  741 |   +0.52 1004 |  +12.63  544 |  West Virginia
 693  Jacob Bannarbie           =  +1.45      205  |   +0.46 1147 |   +0.98  574 |   +7.42  929 |  Providence
 694  Davion Hannah             =  +1.44      116  |   -0.06 1756 |   +1.50  260 |  +20.02  198 |  South Carolina
 695  Tylen Riley               =  +1.44      176  |   +0.88  782 |   +0.56  965 |  +12.72  538 |  Cincinnati
 696  Jovan Milicevic           =  +1.44      256  |   +0.40 1210 |   +1.04  537 |  +10.32  720 |  Xavier
 697  Brogan Madson             =  +1.44      180  |   +1.39  426 |   +0.05 1604 |   +6.62  978 |  St. Thomas (MN)
 698  CJ Worsham                =  +1.44      106  |   +1.11  595 |   +0.32 1242 |   -0.25 1618 |  A&M-Corpus Christi
 699  Jaden Matingou            =  +1.44      157  |   +0.23 1403 |   +1.21  416 |   +6.36  994 |  Hawaii
 700  Ernas Valauskas           =  +1.43      100  |   +0.65  962 |   +0.78  740 |  +11.60  623 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Jaquay Randolph           =  +1.43      285  |   +1.18  551 |   +0.25 1336 |   -0.41 1633 |  Portland St.
 702  Gustav Winther            =  +1.43      136  |   +1.42  405 |   +0.01 1651 |   +4.34 1170 |  Evansville
 703  Jacob Dar                 =  +1.43      287  |   +0.78  844 |   +0.65  869 |   +3.36 1266 |  Rice
 704  Enel St. Bernard          =  +1.43      199  |   +0.94  724 |   +0.49 1032 |   -1.72 1765 |  Sam Houston
 705  Trey Pearson              =  +1.43      107  |   -0.03 1723 |   +1.46  287 |  +20.40  188 |  High Point
 706  Viljami Vartiainen        =  +1.43       72  |   +1.44  398 |   -0.01 1682 |  +22.64  132 |  UC Santa Barbara
 707  Jonovan Wilkinson         =  +1.43      176  |   +1.18  553 |   +0.25 1341 |   +7.17  942 |  St. Thomas (MN)
 708  Tristian Ford             =  +1.43      284  |   +1.92  198 |   -0.50 2270 |   +7.56  916 |  Dayton
 709  Jevon Porter              =  +1.42      251  |   +1.77  254 |   -0.35 2105 |   +6.99  953 |  LMU (CA)
 710  LJ Smith                  =  +1.42      159  |   +1.24  515 |   +0.18 1442 |  +12.98  516 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  RJ Johnson                =  +1.42      226  |   +0.57 1040 |   +0.85  688 |   +8.30  860 |  Mississippi St.
 712  Dominik Robinson          =  +1.42      131  |   +1.24  514 |   +0.17 1447 |   +4.36 1166 |  Washington St.
 713  Halvine Dzellat           =  +1.42      256  |   +0.11 1556 |   +1.31  359 |  +12.63  546 |  Seattle U
 714  Jaxson Thompson           =  +1.41      265  |   +1.61  311 |   -0.19 1906 |   +3.76 1216 |  Rice
 715  Marley Zeller             =  +1.41      113  |   +0.68  936 |   +0.74  775 |   +9.29  795 |  Cal St. Fullerton
 716  Xavier Edmonds            =  +1.41      223  |   +0.89  776 |   +0.52 1001 |  +11.74  613 |  TCU
 717  Matthew Willenborg        =  +1.41      200  |   +1.47  384 |   -0.06 1755 |   +6.23 1014 |  Cal St. Fullerton
 718  Josh Omojafo              =  +1.41      199  |   +0.88  781 |   +0.53  998 |  +11.99  594 |  South Fla.
 719  Jaxon Johnson             =  +1.40      119  |   +0.81  832 |   +0.60  922 |   +9.01  815 |  Utah
 720  Cooper Campbell           =  +1.40      250  |   +1.40  420 |   -0.00 1676 |   +3.97 1198 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Elijah Price              =  +1.40      238  |   +0.91  757 |   +0.49 1033 |  +10.39  715 |  Nevada
 722  Hayden Tibbits            =  +1.40      340  |   +1.28  493 |   +0.12 1519 |   +3.78 1214 |  St. Thomas (MN)
 723  Isaiah Henry              =  +1.40      260  |   +1.31  468 |   +0.09 1557 |   -1.70 1763 |  Queens (NC)
 724  Amael L'Etang             =  +1.40      251  |   +0.79  838 |   +0.61  912 |   +7.75  902 |  Dayton
 725  Quan Lax                  =  +1.39      100  |   +0.94  723 |   +0.45 1084 |   -0.16 1609 |  North Ala.
 726  Brewer Carruth            =  +1.39       91  |   -0.29 2027 |   +1.68  195 |   +6.57  981 |  Southern Miss.
 727  Caleb Williams            =  +1.39      202  |   +1.22  521 |   +0.16 1462 |  +13.02  513 |  Georgetown
 728  Caden Wilkins             =  +1.39      186  |   +1.48  377 |   -0.10 1797 |   +5.89 1037 |  St. Thomas (MN)
 729  Jonah Butler              =  +1.39       94  |   +0.39 1219 |   +0.99  570 |  +15.27  397 |  Stony Brook
 730  Ben Bradford              =  +1.38      260  |   +0.69  925 |   +0.70  816 |   +4.74 1128 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Adrian Myers              =  +1.38      237  |   +0.48 1128 |   +0.90  634 |   +7.14  944 |  James Madison
 732  Beckett Currie            =  +1.38      277  |   +1.29  486 |   +0.09 1552 |   +1.23 1481 |  Lafayette
 733  M.J. Wardlow              =  +1.38      113  |   +0.76  866 |   +0.62  898 |  +14.72  423 |  Lamar University
 734  Willie Piggott Jr         =  +1.38       79  |   +0.56 1057 |   +0.82  704 |   +7.19  941 |  Troy
 735  Nathan De Sousa           =  +1.38      129  |   +1.76  257 |   -0.38 2154 |   +9.41  789 |  Gonzaga
 736  Avantae Parker            =  +1.38      214  |   +0.75  873 |   +0.63  886 |   +1.37 1471 |  Queens (NC)
 737  Maxim Klitschko           =  +1.38      131  |   +0.58 1034 |   +0.80  724 |   +9.51  780 |  East Carolina
 738  Pietro Iannuzzi           =  +1.38       76  |   +0.33 1303 |   +1.05  527 |  +12.52  554 |  CSU Bakersfield
 739  Taylor Bol Bowen          =  +1.38      122  |   +0.95  710 |   +0.42 1126 |  +12.60  549 |  Oregon
 740  Kevin Patton Jr.          =  +1.38      176  |   +1.46  388 |   -0.08 1781 |   -2.34 1825 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Tanner Davis              =  +1.37       93  |   +1.06  628 |   +0.31 1253 |  +12.99  515 |  Utah Valley
 742  David Tubek               =  +1.37      198  |   +1.03  645 |   +0.34 1222 |   -1.65 1756 |  USC Upstate
 743  Torian Lee                =  +1.37       73  |   +0.45 1155 |   +0.92  618 |   +8.73  832 |  UC Irvine
 744  Garrett Johnson           =  +1.37      232  |   +1.91  204 |   -0.53 2309 |  +12.09  583 |  South Fla.
 745  Jakub Szumert             =  +1.37      216  |   +0.19 1444 |   +1.18  438 |  +13.71  475 |  SMU
 746  Dasonte Bowen             =  +1.37      263  |   +1.39  427 |   -0.02 1703 |  +12.41  562 |  Penn St.
 747  Sergej Macura             =  +1.37       73  |   +0.81  830 |   +0.56  968 |  +31.88   16 |  UCLA
 748  Bruno Alocen              =  +1.37      141  |   +0.23 1400 |   +1.14  468 |   +5.84 1042 |  Valparaiso
 749  CHRIS.JONES               =  +1.37      115  |   +0.50 1114 |   +0.87  665 |  +13.32  499 |  Georgia St.
 750  Will Shaver               =  +1.37      193  |   +0.70  917 |   +0.67  847 |   +2.78 1324 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Donovan Criss             =  +1.37      145  |   +0.33 1306 |   +1.04  536 |  +13.83  472 |  UTEP
 752  Josiah Cunningham         =  +1.36      171  |   +1.31  466 |   +0.05 1602 |  +10.12  732 |  Columbia
 753  Jacob Patrick             =  +1.36       81  |   +1.25  513 |   +0.10 1530 |  +15.94  361 |  SMU
 754  Derwin Hodge              =  +1.35      117  |   +0.80  835 |   +0.55  973 |   +4.16 1184 |  South Carolina St.
 755  Lase Olalere              =  +1.35      217  |   +0.40 1217 |   +0.95  591 |   +3.46 1255 |  Charleston So.
 756  Khoi Thurmon              =  +1.35      123  |   +0.14 1508 |   +1.21  417 |  +10.67  684 |  Old Dominion
 757  Nikola Dzepina            =  +1.35      266  |   +1.03  648 |   +0.32 1246 |   +5.42 1073 |  Washington
 758  Dylan Ducommun            =  +1.35      204  |   +0.70  909 |   +0.65  870 |   -2.40 1828 |  Buffalo
 759  Paulius Murauskas         =  +1.34      318  |   +1.18  554 |   +0.17 1454 |  +11.81  607 |  Arizona St.
 760  Uzziah Buntyn             =  +1.34      169  |   +1.64  299 |   -0.30 2048 |   +7.49  924 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Kobi Williams             =  +1.34      196  |   +0.91  758 |   +0.43 1119 |   +9.15  803 |  Tulsa
 762  Kam Williams              =  +1.34      115  |   +0.11 1553 |   +1.22  411 |   +5.93 1034 |  Kentucky
 763  Jeremiah Jackson          =  +1.33      265  |   +1.55  340 |   -0.22 1939 |   +4.99 1109 |  Southern Ill.
 764  Brady Dunlap              =  +1.33      145  |   +0.27 1357 |   +1.06  516 |  +11.91  599 |  Georgia
 765  Isaiah Elohim             =  +1.33      204  |   +1.12  590 |   +0.21 1400 |  +11.00  660 |  Virginia Tech
 766  Isaiah Watts              =  +1.33      187  |   +0.75  871 |   +0.57  945 |   +4.57 1140 |  UTSA
 767  Luke Winkel               =  +1.33      220  |   +1.26  510 |   +0.07 1586 |   +3.82 1211 |  North Dakota
 768  Wesley Yates III          =  +1.32       67  |   +0.79  840 |   +0.54  990 |  +23.12  124 |  Washington
 769  Kaleb Banks               =  +1.32      135  |   -0.09 1783 |   +1.41  311 |  +10.34  719 |  Tulsa
 770  Deron Rippey Jr.          =  +1.32      109  |   -0.16 1856 |   +1.48  279 |  +17.32  312 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  John Carter               =  +1.32      159  |   +0.05 1621 |   +1.27  380 |  +13.30  500 |  Davidson
 772  Troy Plumtree             =  +1.32      117  |   +2.07  159 |   -0.76 2538 |   +0.43 1552 |  Cal Poly
 773  Aaron McBride             =  +1.31      213  |   +0.56 1056 |   +0.76  758 |   +7.64  911 |  LMU (CA)
 774  Joaquim Boumtje Boumtje   =  +1.31      205  |   +0.24 1393 |   +1.08  498 |  +12.80  531 |  Duke
 775  Johan Munch               =  +1.31      159  |   +0.56 1055 |   +0.75  760 |  +10.66  685 |  SMU
 776  Noah Barnett              =  +1.31      257  |   +2.11  153 |   -0.80 2579 |   -0.51 1647 |  Vermont
 777  RaSheed Jones             =  +1.31      135  |   +0.67  943 |   +0.64  878 |  +11.08  653 |  Rutgers
 778  Ilia Ermakov              =  +1.31      238  |   +0.88  785 |   +0.43 1115 |  +12.40  564 |  St. Bonaventure
 779  Christian Reeves          =  +1.31      103  |   +1.56  335 |   -0.25 1993 |  +18.04  280 |  Kansas
 780  Trent Egbiremolen         =  +1.30      331  |   +1.54  344 |   -0.24 1970 |   +3.47 1253 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Shane Kirker              =  +1.30      159  |   +1.15  567 |   +0.15 1482 |   -5.19 2099 |  Mercyhurst
 782  Kyran Tilley              =  +1.30      260  |   +0.07 1596 |   +1.23  410 |   +5.39 1078 |  Louisiana Tech
 783  Malik Reneau              =  +1.30      190  |   +1.14  581 |   +0.16 1471 |  +18.57  248 |  Miami (FL)
 784  Rene D'Amelio             =  +1.30      142  |   +0.01 1669 |   +1.29  368 |   +4.56 1142 |  California Baptist
 785  Ryan Jackson, Jr.         =  +1.29      109  |   +0.88  787 |   +0.42 1131 |  +12.75  536 |  UTEP
 786  Jeremiah Jones            =  +1.29      163  |   +1.02  656 |   +0.27 1313 |  +14.71  425 |  Lamar University
 787  Joah Chappelle            =  +1.29      162  |   +0.52 1091 |   +0.77  752 |   +4.74 1126 |  Tulane
 788  Parker Jones              =  +1.29      228  |   +1.39  429 |   -0.09 1792 |   +3.11 1293 |  Colgate
 789  Timothy Bollin            =  +1.29      254  |   +0.04 1636 |   +1.25  397 |   +2.38 1372 |  Brown
 790  Kaia Isaac                =  +1.29      177  |   -0.43 2181 |   +1.72  181 |   +0.48 1546 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Reid Cason                =  +1.29      131  |   +0.55 1064 |   +0.73  782 |  +11.87  603 |  UTEP
 792  Samis Calderon            =  +1.29      241  |   +0.03 1646 |   +1.26  393 |   +9.63  766 |  Butler
 793  Parker Robinson           =  +1.28      115  |   +1.09  612 |   +0.19 1419 |  +21.12  168 |  Oklahoma St.
 794  Eli Shetlar               =  +1.28      177  |   +0.08 1585 |   +1.20  424 |   +4.05 1194 |  Drake
 795  Brock Mendoza             =  +1.28      146  |   +1.18  550 |   +0.10 1539 |   +0.94 1507 |  Central Mich.
 796  Kennard Davis Jr.         =  +1.28      274  |   +0.42 1184 |   +0.85  680 |  +14.61  429 |  Missouri
 797  Kaden House               =  +1.28      225  |   +1.00  673 |   +0.27 1307 |   +6.05 1028 |  Maryland
 798  Michael Marcus Jr.        =  +1.28       70  |   +0.53 1088 |   +0.75  764 |  +21.01  175 |  George Mason
 799  Jimmie Williams           =  +1.27      197  |   +0.84  808 |   +0.43 1106 |  +10.01  745 |  Ohio St.
 800  Chaz Watson               =  +1.27      223  |   +1.20  530 |   +0.07 1585 |   +7.95  884 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Darren Buchanan Jr.       =  +1.27      201  |   +0.98  692 |   +0.29 1285 |   +8.52  848 |  Rutgers
 802  Dax Hall                  =  +1.27      129  |   +1.81  236 |   -0.54 2317 |  +15.63  378 |  New Mexico
 803  Austin Herro              =  +1.27      174  |   +1.08  618 |   +0.18 1431 |   +4.23 1179 |  St. Thomas (MN)
 804  Kolton Mitchell           =  +1.26      227  |   +1.50  368 |   -0.23 1955 |   +7.01  949 |  Ohio
 805  Lathan Sommerville        =  +1.26      145  |   +1.52  356 |   -0.26 1999 |   +6.98  955 |  Washington
 806  Brad Longcor III          =  +1.26      281  |   +1.43  400 |   -0.17 1885 |   +8.19  869 |  Santa Clara
 807  Rob Dockery               =  +1.26      189  |   +0.18 1461 |   +1.08  497 |   +6.56  982 |  La Salle
 808  Josh Irving               =  +1.25      141  |   -0.08 1775 |   +1.33  345 |  +18.69  239 |  Texas A&M
 809  Josiah Parker             =  +1.25      165  |   +1.29  485 |   -0.04 1728 |  +11.20  642 |  Georgetown
 810  Brandon Fussell           =  +1.24      112  |   +1.29  489 |   -0.04 1734 |   +5.60 1060 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Brandon Lee               =  +1.24      238  |   +1.61  307 |   -0.37 2135 |   +7.02  948 |  James Madison
 812  Jayson Petty              =  +1.24      198  |   +0.59 1030 |   +0.66  859 |   -0.99 1690 |  Central Mich.
 813  Sam Hughes                =  +1.24      261  |   +0.61  999 |   +0.63  888 |   +3.74 1218 |  Boston U.
 814  Rashaud Marshall          =  +1.24      143  |   +0.12 1544 |   +1.12  478 |   -0.84 1681 |  Austin Peay
 815  Justin Kirby              =  +1.23      204  |   +0.36 1261 |   +0.87  657 |  +10.31  721 |  Miami (OH)
 816  Jordan Watford            =  +1.23      259  |   +2.16  137 |   -0.93 2697 |   -0.68 1665 |  Queens (NC)
 817  Blake Forrest             =  +1.22      176  |   +0.22 1414 |   +1.00  565 |   +3.51 1250 |  Colgate
 818  Gerard O'Keefe            =  +1.22      264  |   +0.68  934 |   +0.54  984 |   +7.88  894 |  Columbia
 819  Brayden O'Connor          =  +1.22      265  |   -0.61 2365 |   +1.83  144 |  +12.04  590 |  George Mason
 820  Anthony Nimani            =  +1.22      224  |   +0.27 1355 |   +0.94  601 |   +5.09 1103 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Oscar Goodman             =  +1.22       94  |   +0.77  856 |   +0.44 1087 |  +15.80  367 |  Michigan
 822  Bilal Abdur-Rahman        =  +1.21      124  |   -0.20 1909 |   +1.41  312 |   +7.40  931 |  Alabama A&M
 823  Dallas Washington         =  +1.21      117  |   -0.21 1928 |   +1.42  302 |   +4.37 1165 |  UC Riverside
 824  Ayden Evans               =  +1.21      216  |   +0.11 1558 |   +1.10  486 |   +1.49 1462 |  Maine
 825  Augustinas Kiudulas       =  +1.21      172  |   -0.38 2134 |   +1.58  228 |   +8.14  874 |  Western Mich.
 826  Filip Petkovski           =  +1.21      202  |   +0.68  929 |   +0.52 1003 |   +5.23 1095 |  UT Martin
 827  Jalen Pitre               =  +1.21      122  |   +0.94  728 |   +0.27 1319 |   -0.78 1673 |  Buffalo
 828  Tariq Francis             =  +1.21      216  |   +1.43  402 |   -0.22 1947 |   +8.40  854 |  Rutgers
 829  Jaylen Benard             =  +1.21      289  |   +0.84  811 |   +0.37 1191 |   +1.49 1463 |  Longwood
 830  Max Vanlaningham          =  +1.20       97  |   -0.05 1741 |   +1.25  401 |   +2.89 1313 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Emmanuel Innocenti        =  +1.20      126  |   +0.44 1170 |   +0.77  754 |  +11.22  641 |  Arizona St.
 832  TJ Drain                  =  +1.20      110  |   +1.00  679 |   +0.21 1403 |   +7.93  889 |  Liberty
 833  William Whorton           =  +1.20      101  |   +1.10  605 |   +0.10 1534 |   +9.62  768 |  Memphis
 834  Ted Neal                  =  +1.20      152  |   +0.14 1510 |   +1.06  513 |   +4.24 1178 |  App State
 835  Armandas Bancevicius      =  +1.20       99  |   +0.16 1488 |   +1.04  533 |   +9.35  793 |  UT Martin
 836  Isaiah Johnson-Arigu      =  +1.20      236  |   +1.69  280 |   -0.50 2268 |   -2.99 1887 |  UNI
 837  Taj Au-Duke               =  +1.20      266  |   +0.19 1442 |   +1.00  564 |  +11.72  614 |  St. Bonaventure
 838  Drae Vasser               =  +1.20       80  |   +0.52 1094 |   +0.68  837 |   +3.96 1202 |  Eastern Ky.
 839  Trevon Payton             =  +1.19      222  |   -0.66 2415 |   +1.85  139 |   +0.41 1555 |  Bradley
 840  Jack Benter               =  +1.19      204  |   +1.23  519 |   -0.04 1727 |   +9.61  770 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Luca Vincini              =  +1.19      119  |   +0.01 1667 |   +1.18  434 |  +13.41  492 |  San Diego St.
 842  Jeremiah Davis            =  +1.19      176  |   +2.00  176 |   -0.80 2586 |   +2.16 1391 |  Montana St.
 843  Kaden Johnson             =  +1.19      154  |   +0.13 1530 |   +1.07  511 |   +5.72 1053 |  Eastern Mich.
 844  Jake Wahlin               =  +1.18      191  |   +0.35 1281 |   +0.84  698 |  +13.40  495 |  BYU
 845  Anthony Brown Jr          =  +1.18      159  |   +0.01 1665 |   +1.17  445 |  +19.56  215 |  Vanderbilt
 846  Koren Johnson             =  +1.18      124  |   +0.07 1590 |   +1.11  482 |   +8.01  881 |  Portland St.
 847  Morris Ugusuk             =  +1.18      204  |   +1.27  501 |   -0.10 1794 |   +7.60  912 |  Stony Brook
 848  D.J. Wagner               =  +1.17      252  |   +1.21  527 |   -0.04 1723 |   +6.26 1011 |  Maryland
 849  Caleb Embeya              =  +1.17      176  |   +1.09  607 |   +0.08 1575 |   +8.07  879 |  Towson
 850  Myles Rigsby              =  +1.17      228  |   -0.23 1948 |   +1.40  319 |   +8.23  867 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Seven Spurlock            =  +1.17      117  |   +1.27  498 |   -0.10 1807 |   +5.51 1067 |  Oregon
 852  Baron Walker              =  +1.17       72  |   +0.44 1159 |   +0.73  790 |  +15.62  379 |  Butler
 853  Chance Westry             =  +1.17      166  |   +0.74  878 |   +0.42 1128 |  +11.56  627 |  Xavier
 854  Xabi Lopez                =  +1.16       80  |   +1.47  383 |   -0.31 2061 |   +7.33  935 |  Abilene Christian
 855  Nick Allen                =  +1.16       87  |   +0.59 1021 |   +0.57  957 |   +8.71  836 |  Illinois St.
 856  Zach Halligan             =  +1.16      147  |   -0.20 1914 |   +1.36  333 |  +10.60  690 |  Akron
 857  Kamden McGilveary         =  +1.16      118  |   +0.93  737 |   +0.22 1380 |   -1.25 1710 |  Ball St.
 858  Onyx Nnani                =  +1.15      256  |   -0.16 1864 |   +1.31  354 |   +0.13 1581 |  Bryant
 859  Brian Harris              =  +1.15       97  |   +0.37 1252 |   +0.78  742 |   +4.51 1152 |  South Carolina St.
 860  Jalen Haralson            =  +1.15      167  |   +1.41  414 |   -0.27 2008 |   +8.57  843 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Rrezon Elezaj             =  +1.15       72  |   +0.57 1043 |   +0.58  942 |   +9.29  796 |  App State
 862  Mason Klabo               =  +1.14      194  |   +1.53  354 |   -0.38 2155 |   +3.39 1261 |  Illinois St.
 863  Tre Holloman              =  +1.14      230  |   +1.03  646 |   +0.11 1523 |   +9.04  808 |  Grand Canyon
 864  Trent Mosquera            =  +1.14      251  |   +0.52 1092 |   +0.62  894 |   +8.18  871 |  Tennessee Tech
 865  Kris Keinys               =  +1.14      121  |   +0.38 1235 |   +0.75  759 |  +10.92  669 |  Houston Christian
 866  Kayvaun Mulready          =  +1.13      283  |   +1.98  181 |   -0.84 2616 |  +10.07  737 |  Georgetown
 867  Tayshawn Comer            =  +1.13      245  |   -0.42 2171 |   +1.55  241 |   +5.25 1092 |  Washington
 868  Adrian Wooley             =  +1.13      289  |   +1.46  387 |   -0.33 2087 |   +6.30 1000 |  Louisville
 869  Ernest Shelton            =  +1.13      206  |   +0.98  689 |   +0.15 1479 |  +13.55  486 |  Boston College
 870  Kanaan Carlyle            =  +1.13      303  |   +1.00  676 |   +0.13 1502 |   +4.30 1173 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Evan Sterck               =  +1.13      169  |   +0.78  850 |   +0.35 1214 |   -6.19 2190 |  Jacksonville
 872  Langston Redfield         =  +1.13      104  |   +0.43 1180 |   +0.70  811 |   +5.72 1054 |  UC Irvine
 873  Davion Hill               =  +1.13      175  |   +1.57  333 |   -0.44 2221 |  +11.13  645 |  San Diego
 874  Ian Platteeuw             =  +1.13      250  |   +0.13 1528 |   +1.00  568 |  +11.95  596 |  Davidson
 875  Tyler Doyle               =  +1.12      327  |   +1.00  677 |   +0.13 1510 |   -4.41 2031 |  Bellarmine
 876  Eugene Alvin              =  +1.12       70  |   +0.80  836 |   +0.33 1240 |   +9.37  792 |  Delaware
 877  Bangot Dak                =  +1.12      148  |   +0.42 1186 |   +0.70  809 |  +20.29  191 |  Vanderbilt
 878  Eetu Heinonen             =  +1.12       88  |   -0.04 1738 |   +1.16  447 |  +18.27  265 |  Davidson
 879  Julien Gomez              =  +1.12      139  |   +0.44 1164 |   +0.68  836 |   +8.36  856 |  Western Mich.
 880  Panagiotis Pagonis        =  +1.12      191  |   +0.73  884 |   +0.38 1174 |   +1.54 1450 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Imanuel Zorgvol           =  +1.12      128  |   +0.05 1615 |   +1.07  509 |   +1.27 1479 |  Hofstra
 882  Hunter Harding            =  +1.12      127  |   +1.45  391 |   -0.34 2096 |   +0.36 1560 |  Elon
 883  Sir Issac Herron          =  +1.12       90  |   +0.75  875 |   +0.37 1190 |   +6.42  989 |  Temple
 884  Sam Wright                =  +1.11      202  |   +1.26  507 |   -0.15 1862 |   +3.62 1233 |  Colgate
 885  Acen Jimenez              =  +1.11      117  |   +0.92  751 |   +0.19 1424 |   +6.17 1022 |  Dartmouth
 886  Sader Servilus            =  +1.11       92  |   +0.33 1302 |   +0.78  743 |   +6.48  985 |  Valparaiso
 887  Jaden Daughtry            =  +1.11      180  |   +0.75  870 |   +0.36 1207 |   +7.97  882 |  Stony Brook
 888  Corneilous Williams       =  +1.11      157  |   +2.36   94 |   -1.25 2937 |   +5.19 1098 |  Memphis
 889  Kachi Nzeh                =  +1.11      220  |   +0.27 1360 |   +0.84  696 |   +4.54 1147 |  Delaware
 890  Miles Rubin               =  +1.11      223  |   +0.27 1361 |   +0.84  695 |   +9.87  755 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Dylan Darling             =  +1.11      267  |   -0.59 2342 |   +1.70  188 |  +11.08  654 |  Grand Canyon
 892  Ven-Allen Lubin           =  +1.10      285  |   +0.95  719 |   +0.16 1468 |  +12.36  565 |  NC State
 893  Obinna Ekezie Jr.         =  +1.10      141  |   +0.47 1139 |   +0.63  885 |   +9.56  777 |  Louisville
 894  Mekai Johnson             =  +1.10       79  |   +0.02 1654 |   +1.08  496 |  +12.49  557 |  Saint Joseph's
 895  Kenyon Giles              =  +1.10      258  |   +1.35  441 |   -0.25 1991 |  +11.61  622 |  Wichita St.
 896  Boubacar Djigo            =  +1.10      112  |   +0.29 1343 |   +0.81  717 |  +11.09  651 |  Marshall
 897  Dylan Williamson          =  +1.10      258  |   +0.39 1224 |   +0.71  804 |  +14.10  454 |  Rhode Island
 898  JaQualon "JQ" Roberts     =  +1.10      117  |   +0.11 1552 |   +0.99  572 |  +14.71  426 |  Davidson
 899  Drew Scharnowski          =  +1.10       72  |   +0.59 1022 |   +0.50 1021 |  +15.66  374 |  Duke
 900  KJ LaMonte                =  +1.10      209  |   +0.51 1100 |   +0.58  933 |   -0.90 1685 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Cedric Taylor III         =  +1.09      276  |   -0.18 1880 |   +1.27  377 |   +2.75 1327 |  Howard
 902  Isaiah Lewis              =  +1.09       91  |   +0.05 1619 |   +1.04  531 |   -0.42 1635 |  A&M-Corpus Christi
 903  TreVaun Clark             =  +1.09      110  |   +0.69  920 |   +0.40 1157 |   +6.15 1023 |  UT Arlington
 904  Colin White               =  +1.09      107  |   +0.24 1386 |   +0.85  686 |  +10.79  673 |  Akron
 905  Kenyon DeMuynck           =  +1.09      199  |   +1.15  578 |   -0.06 1748 |   -3.98 1989 |  Idaho St.
 906  Damarien Yates            =  +1.09       84  |   +0.16 1481 |   +0.92  616 |   -0.46 1642 |  North Ala.
 907  Michael Zanoni            =  +1.09      290  |   +0.96  703 |   +0.13 1505 |   +2.52 1347 |  Penn
 908  Owen Freeman              =  +1.09      126  |   +2.00  174 |   -0.92 2684 |  +12.54  553 |  Auburn
 909  Austin Swartz             =  +1.09      278  |   +0.36 1273 |   +0.73  784 |   +5.45 1072 |  Creighton
 910  Jalen Vazquez             =  +1.09      228  |   +0.96  706 |   +0.13 1501 |   +3.91 1207 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Pop Isaacs                =  +1.09      249  |   +0.29 1347 |   +0.80  723 |   +6.71  971 |  Oklahoma
 912  Jerrell Colbert           =  +1.09       77  |   +0.36 1259 |   +0.72  792 |   +9.87  754 |  McNeese
 913  Junior County             =  +1.09      132  |   +0.99  685 |   +0.10 1542 |  +10.46  707 |  UConn
 914  Bubu Benjamin             =  +1.08      195  |   +0.32 1311 |   +0.76  756 |   +8.25  864 |  Old Dominion
 915  Jayden Tyler              =  +1.08      112  |   +0.00 1678 |   +1.08  494 |   +2.50 1349 |  Youngstown St.
 916  Isaac Hawkins             =  +1.08      161  |   +1.18  552 |   -0.10 1796 |   +4.52 1150 |  Utah Valley
 917  Kyle Jorgensen            =  +1.08      252  |   +0.30 1338 |   +0.79  736 |   +3.15 1288 |  Colorado St.
 918  Trevor Mullin             =  +1.08      313  |   +1.11  599 |   -0.03 1713 |   -2.73 1863 |  Yale
 919  Trevon Carter-Givens      =  +1.08       92  |   -0.35 2109 |   +1.43  297 |  +13.98  467 |  Creighton
 920  Arne Osojnik              =  +1.08       87  |   -0.33 2070 |   +1.41  316 |   +2.32 1377 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Gavin Doty                =  +1.08      189  |   +0.98  688 |   +0.09 1550 |  +12.26  571 |  Syracuse
 922  Jaylin Stewart            =  +1.07      112  |   +1.54  346 |   -0.46 2238 |   +6.29 1004 |  SMU
 923  Jack Janicki              =  +1.07      104  |   +0.61 1004 |   +0.47 1060 |  +13.52  487 |  Wisconsin
 924  Jaidyn Coon               =  +1.07       77  |   +0.49 1118 |   +0.58  944 |  +24.47   94 |  Iowa
 925  Riley Kugel               =  +1.07      228  |   +1.50  365 |   -0.43 2210 |   +8.70  837 |  UCF
 926  Joson Sanon               =  +1.07      167  |   +0.92  752 |   +0.14 1486 |  +13.40  493 |  West Virginia
 927  Jerrin Samuel             =  +1.07      113  |   +0.18 1470 |   +0.89  641 |  +10.65  687 |  Furman
 928  Xavier Amos               =  +1.07      109  |   -0.25 1966 |   +1.31  356 |   +9.14  804 |  Loyola Chicago
 929  Ben Oosterbaan            =  +1.07      195  |   -0.19 1894 |   +1.25  398 |   +8.20  868 |  San Francisco
 930  Josiah Sanders            =  +1.07      253  |   +0.19 1452 |   +0.88  649 |   +6.39  991 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Taj Manning               =  +1.06      125  |   +0.32 1320 |   +0.74  767 |  +17.01  327 |  Iowa St.
 932  Jaziah Harper             =  +1.06      135  |   +1.91  202 |   -0.84 2620 |   +1.06 1495 |  North Dakota St.
 933  Bryce Slay                =  +1.06      320  |   +0.62  996 |   +0.44 1089 |   +6.48  986 |  Marshall
 934  Efe Demirel               =  +1.06      206  |   +0.40 1211 |   +0.66  857 |  +10.43  710 |  Grand Canyon
 935  Quante Berry              =  +1.06      185  |   +0.91  762 |   +0.15 1477 |  +12.59  550 |  Lamar University
 936  Skyy Clark                =  +1.05      296  |   +1.20  532 |   -0.15 1867 |  +15.35  392 |  LSU
 937  Duke Brennan              =  +1.05       74  |   +0.66  952 |   +0.39 1169 |  +21.05  173 |  Oklahoma
 938  Justin Román              =  +1.05      182  |   -0.06 1751 |   +1.10  484 |   +5.89 1039 |  FIU
 939  Cade Phillips             =  +1.04      102  |   -0.24 1957 |   +1.28  370 |  +27.37   47 |  Texas A&M
 940  Kyler Fox                 =  +1.04       69  |   +0.67  938 |   +0.37 1189 |  +19.13  227 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Fynn Lastring             =  +1.04      110  |   +0.66  954 |   +0.38 1179 |   +7.88  893 |  New Mexico
 942  Darius Ratliff            =  +1.04      204  |   +0.68  930 |   +0.35 1209 |  +17.67  299 |  Southern California
 943  Will Felton               =  +1.04      144  |   -0.48 2248 |   +1.52  255 |   +7.31  936 |  N.C. A&T
 944  Jacob Bascom              =  +1.03      100  |   -0.28 2012 |   +1.32  353 |   +3.61 1234 |  Central Mich.
 945  Noah Lewis                =  +1.03      110  |   +0.43 1175 |   +0.60  919 |  +13.44  491 |  Wright St.
 946  Malick Kordel             =  +1.03      123  |   +0.21 1421 |   +0.82  708 |  +14.00  465 |  Minnesota
 947  Korbin Dixon              =  +1.03       75  |   -0.26 1977 |   +1.28  371 |   +6.44  987 |  Elon
 948  Javan Simmons             =  +1.03      240  |   +0.93  735 |   +0.09 1553 |   +5.36 1084 |  Ohio
 949  Luke Wilson               =  +1.03      172  |   +0.41 1203 |   +0.62  902 |   +8.55  844 |  Syracuse
 950  Zach Clemence             =  +1.03      208  |   +1.16  563 |   -0.14 1849 |  +13.29  502 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jeremiah Cherry           =  +1.02      225  |   +1.34  446 |   -0.32 2072 |  +10.68  682 |  San Diego St.
 952  Kaden Magwood             =  +1.02       92  |   -0.05 1745 |   +1.07  500 |  +14.02  462 |  Murray St.
 953  Sekou Konneh              =  +1.02      151  |   +1.27  502 |   -0.25 1987 |  +11.71  615 |  San Diego
 954  Nils Cooper               =  +1.02      181  |   -0.03 1718 |   +1.05  521 |   +1.97 1407 |  UC Irvine
 955  Yonatan Levy              =  +1.02      189  |   +0.70  907 |   +0.32 1248 |   +4.99 1110 |  Chattanooga
 956  Evan Ashe                 =  +1.01      144  |   +0.55 1073 |   +0.47 1062 |   +2.81 1320 |  Binghamton
 957  Cam Miles                 =  +1.01      301  |   +1.30  475 |   -0.29 2035 |   +2.39 1368 |  UNLV
 958  Elijah Parker             =  +1.01      129  |   +0.27 1356 |   +0.74  772 |   +2.80 1322 |  Central Conn. St.
 959  Jay Rodgers               =  +1.01       88  |   +0.51 1103 |   +0.50 1022 |  +15.58  381 |  Penn St.
 960  Evan Chatman              =  +1.00      156  |   -1.06 2772 |   +2.06   88 |  +13.16  507 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Camden Heide              =  +1.00      226  |   +0.96  701 |   +0.04 1619 |  +10.28  723 |  South Carolina
 962  Ty'Reek Coleman           =  +1.00      119  |   +0.73  887 |   +0.27 1317 |  +20.03  197 |  Iowa
 963  Ashley Sims, II           =  +0.99      212  |   +0.59 1029 |   +0.41 1150 |   -7.90 2356 |  Southeastern La.
 964  Griffen Goodbary          =  +0.99       73  |   +0.29 1342 |   +0.70  812 |   +8.71  835 |  Drake
 965  Seydina N'Diaye           =  +0.99      171  |   +0.11 1559 |   +0.88  647 |   +5.75 1051 |  FIU
 966  LA Pratt                  =  +0.99      303  |   +1.00  672 |   -0.02 1700 |   +0.67 1531 |  Northwestern
 967  Diing Maiwen              =  +0.98       79  |   +0.10 1568 |   +0.88  646 |   +3.56 1244 |  FDU
 968  Kendall Campbell          =  +0.98      144  |   +0.75  877 |   +0.23 1367 |   +5.50 1068 |  ETSU
 969  Tanner Toolson            =  +0.98      246  |   +1.84  223 |   -0.86 2638 |  +10.71  679 |  TCU
 970  Ryan Beasley              =  +0.98      306  |   +0.68  932 |   +0.30 1274 |   +4.34 1169 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Goc Malual                =  +0.98       72  |   -1.27 2916 |   +2.24   61 |  +12.68  540 |  Colorado
 972  Vincent Delano            =  +0.97      190  |   +0.70  914 |   +0.28 1303 |   -3.99 1990 |  Northern Colo.
 973  Vincent Neugebauer        =  +0.97      192  |   +0.06 1604 |   +0.91  627 |   +2.90 1312 |  Belmont
 974  Kayde Dotson              =  +0.97      104  |   +0.07 1595 |   +0.90  632 |   +4.44 1160 |  UC San Diego
 975  Tylis Jordan              =  +0.97      297  |   +1.53  349 |   -0.56 2342 |   +8.77  828 |  Georgia Tech
 976  Rashad King               =  +0.97      354  |   +0.54 1080 |   +0.43 1113 |   +0.61 1536 |  Northeastern
 977  Clyde Walters             =  +0.97       92  |   +0.07 1598 |   +0.90  636 |  +12.25  573 |  Providence
 978  Karim Rtail               =  +0.97      148  |   +2.04  166 |   -1.07 2823 |   +4.39 1163 |  Campbell
 979  Maki Johnson              =  +0.96      173  |   +1.59  322 |   -0.63 2419 |   +4.67 1132 |  ETSU
 980  Jake Holmes               =  +0.96      143  |   +0.82  821 |   +0.14 1491 |   +1.03 1498 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Lazar Milosevic           =  +0.96      175  |   +1.70  276 |   -0.74 2528 |   +1.73 1435 |  Longwood
 982  Macon Emory               =  +0.96      162  |   +0.49 1119 |   +0.46 1065 |   +9.66  765 |  Tulsa
 983  Brayden Young             =  +0.95      187  |   -0.71 2478 |   +1.67  200 |   +3.01 1304 |  Northeastern
 984  Alonzo Dodd               =  +0.95      193  |   +1.22  523 |   -0.27 2009 |   -3.38 1929 |  East Texas A&M
 985  Brycen Blaine             =  +0.95      290  |   -0.47 2232 |   +1.42  303 |   +4.56 1143 |  East Carolina
 986  Giannos Xanthopoulos      =  +0.95       85  |   -0.64 2397 |   +1.59  226 |   +6.12 1024 |  New Hampshire
 987  Josh Bowman               =  +0.95      101  |   +1.27  503 |   -0.32 2082 |   +8.53  845 |  Chattanooga
 988  Jamie Vinson              =  +0.94       68  |   +0.16 1485 |   +0.78  738 |  +24.06  103 |  Texas A&M
 989  Nino Carter-Smith         =  +0.94       88  |   +0.89  774 |   +0.05 1591 |   +7.54  920 |  NIU
 990  Nick Townsend             =  +0.94      321  |   +0.58 1033 |   +0.36 1202 |   +6.67  975 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Jayden Harris             =  +0.94      236  |   +0.48 1127 |   +0.45 1076 |   +3.03 1302 |  UMass Lowell
 992  Derek Rollins             =  +0.93      110  |   +0.58 1036 |   +0.36 1205 |   -1.08 1696 |  Lindenwood
 993  A'lahn Sumler             =  +0.93      305  |   +0.78  847 |   +0.15 1476 |  +13.25  505 |  Pittsburgh
 994  Amon Dörries              =  +0.93      223  |   +2.15  140 |   -1.23 2923 |   +6.21 1017 |  Richmond
 995  Khaafiq Myers             =  +0.93      235  |   +0.36 1266 |   +0.57  953 |   +6.80  962 |  Saint Joseph's
 996  Hank Alvey                =  +0.92      257  |   +0.48 1135 |   +0.45 1086 |   +2.18 1390 |  Lehigh
 997  Josh Reed                 =  +0.92      244  |   +0.87  789 |   +0.05 1606 |  +10.77  676 |  Penn St.
 998  Kerem Konan               =  +0.92      210  |   +0.35 1276 |   +0.57  959 |   +7.43  928 |  Duquesne
 999  Foday Sheriff             =  +0.92      189  |   +1.61  309 |   -0.70 2474 |   -5.06 2089 |  Chicago St.
1000  Jacob McFarland           =  +0.91       67  |   +0.96  704 |   -0.04 1735 |  +11.66  618 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Josh Ward                 =  +0.91      241  |   +1.03  649 |   -0.12 1821 |   +2.59 1339 |  Cal St. Fullerton
1002  Bubz Alvarez              =  +0.91      157  |   +0.10 1566 |   +0.81  713 |   +6.63  977 |  Houston Christian
1003  Matthieu Biembongo        =  +0.91      112  |   -1.02 2740 |   +1.93  119 |   -0.22 1613 |  Western Ill.
1004  Chandler Jackson          =  +0.91      213  |   +1.16  564 |   -0.25 1983 |   -9.64 2497 |  Milwaukee
1005  Conrad Martinez           =  +0.91      141  |   +0.24 1391 |   +0.67  844 |  +14.18  446 |  High Point
1006  Conrad Luczynski          =  +0.91      131  |   +0.59 1020 |   +0.31 1250 |   -2.26 1815 |  Central Mich.
1007  Jaden Tengan              =  +0.90      254  |   +1.94  191 |   -1.04 2787 |   -2.41 1829 |  Long Beach St.
1008  Cooper Schwieger          =  +0.90      128  |   +0.43 1183 |   +0.48 1044 |  +17.19  317 |  Florida St.
1009  Bo Ogden                  =  +0.90      114  |   +0.05 1624 |   +0.86  679 |  +19.97  200 |  Texas
1010  Adriel Nyorha             =  +0.90      275  |   +1.09  609 |   -0.19 1908 |   +5.20 1097 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Joshua Dalton             =  +0.90      248  |   +0.55 1071 |   +0.35 1216 |   -2.04 1795 |  Elon
1012  Aginaldo Neto             =  +0.89      320  |   +0.85  802 |   +0.04 1609 |   +7.01  951 |  Boise St.
1013  Isaiah Sy                 =  +0.89      185  |   -0.90 2641 |   +1.79  157 |   +9.94  752 |  San Diego St.
1014  Christopher Kirkpatrick   =  +0.89      249  |   +0.96  702 |   -0.07 1768 |   +2.40 1365 |  Princeton
1015  Curtis Williams Jr.       =  +0.89      216  |   +0.19 1453 |   +0.70  805 |  +12.99  514 |  High Point
1016  Todd Brogna               =  +0.89      251  |   -0.04 1734 |   +0.93  613 |   -0.97 1688 |  Merrimack
1017  Grant Neal                =  +0.88      159  |   +0.44 1167 |   +0.45 1085 |   -3.19 1911 |  Bellarmine
1018  Jordan Smith Jr           =  +0.88      241  |   +1.52  357 |   -0.63 2424 |   +6.76  967 |  Arkansas
1019  Ali Assran                =  +0.88      113  |   +0.01 1668 |   +0.87  658 |   -3.06 1893 |  Cal Poly
1020  Antonio Dorn              =  +0.88      107  |   +0.88  779 |   -0.00 1674 |  +12.89  526 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Ronnie Harrison           =  +0.88      216  |   +0.62  989 |   +0.26 1327 |   +0.09 1582 |  Washington St.
1022  Esyah Pippa-White         =  +0.88       69  |   +0.48 1126 |   +0.40 1164 |  +12.26  572 |  Houston Christian
1023  Christian Jones           =  +0.88      181  |   +0.34 1286 |   +0.54  992 |  +14.10  453 |  Murray St.
1024  Luke Laczkowski           =  +0.88       84  |   +0.27 1364 |   +0.61  911 |  +13.40  494 |  Saint Louis
1025  Massamba Diop             =  +0.88      195  |   +0.84  806 |   +0.04 1623 |   +7.28  937 |  Gonzaga
1026  Hayden Jones              =  +0.87       78  |   +0.99  682 |   -0.12 1831 |   +6.26 1012 |  Wisconsin
1027  Efeosa Oliogu-Elabor      =  +0.87      187  |   -0.02 1709 |   +0.89  642 |  +13.04  510 |  George Mason
1028  Buddy Hammer Jr.          =  +0.87      133  |   +0.01 1666 |   +0.86  675 |   +9.63  767 |  Akron
1029  Brooklyn Hicks            =  +0.87      232  |   +0.06 1607 |   +0.81  714 |   +1.19 1486 |  CSUN
1030  Ruben Dominguez           =  +0.87      169  |   -0.75 2518 |   +1.62  214 |  +11.43  630 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Chris Riddle              =  +0.87       92  |   +1.01  666 |   -0.14 1856 |   +1.18 1487 |  Toledo
1032  Matt Mayock               =  +0.87      255  |   +1.27  504 |   -0.40 2176 |   +0.77 1524 |  American
1033  Jayce Nathaniel           =  +0.86      171  |   +0.43 1176 |   +0.43 1107 |   +6.04 1029 |  UIC
1034  Will McClendon            =  +0.86      192  |   +0.76  863 |   +0.10 1540 |   +4.49 1155 |  Pepperdine
1035  Caleb Foster              =  +0.86      190  |   +0.24 1392 |   +0.62  892 |  +10.69  681 |  Duke
1036  Marqui Worthy             =  +0.86      189  |   +1.19  545 |   -0.33 2090 |   +9.18  801 |  San Diego
1037  Marqus Marion             =  +0.86      185  |   +0.02 1659 |   +0.84  692 |   +1.51 1456 |  ETSU
1038  Peteris Pinnis            =  +0.86       92  |   +0.12 1534 |   +0.73  780 |  +17.80  291 |  Oregon St.
1039  Mason Ritter              =  +0.85      235  |   +0.95  708 |   -0.10 1802 |   +7.68  908 |  Columbia
1040  Jaen Chatman              =  +0.85       77  |   +1.00  681 |   -0.14 1855 |  +17.66  300 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Anton Bonke               =  +0.85      106  |   +0.12 1533 |   +0.73  786 |  +14.72  421 |  Michigan St.
1042  Matas Buteliauskas        =  +0.85       74  |   -0.56 2309 |   +1.41  314 |   +1.78 1430 |  Buffalo
1043  Abou Magassa              =  +0.85      127  |   +0.97  696 |   -0.12 1833 |   -0.76 1668 |  UNC Asheville
1044  Samson Aletan             =  +0.85       71  |   -0.12 1823 |   +0.97  582 |  +10.27  724 |  Providence
1045  Trevon Lewis              =  +0.84       91  |   +0.13 1520 |   +0.71  800 |  -11.37 2625 |  Texas Southern
1046  Amadou Doumbia            =  +0.84      199  |   -0.11 1803 |   +0.95  594 |   +7.10  945 |  Arkansas St.
1047  RJ Jones                  =  +0.84      121  |   +0.56 1051 |   +0.28 1300 |   +2.75 1326 |  Washington St.
1048  Jevon Hill                =  +0.84      169  |   +1.33  452 |   -0.49 2260 |   +9.45  784 |  San Diego
1049  Ladji Coulibaly           =  +0.84      115  |   +0.21 1424 |   +0.63  887 |  +12.91  522 |  Seattle U
1050  Money Williams            =  +0.84      197  |   +1.02  654 |   -0.19 1895 |   +7.90  890 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Gabriel Landeira          =  +0.84      115  |   +0.62  994 |   +0.22 1387 |  +12.51  556 |  Georgetown
1052  CJ Beaumont               =  +0.84       86  |   +0.13 1527 |   +0.71  803 |  +11.11  649 |  Kennesaw St.
1053  Damien Mayo Jr.           =  +0.83      241  |   +1.40  423 |   -0.57 2351 |   +4.50 1154 |  Southern Ill.
1054  Aden Holloway             =  +0.83      210  |   +0.63  981 |   +0.20 1408 |   +3.58 1237 |  Alabama
1055  Jaxson Bell               =  +0.83       78  |   +0.23 1405 |   +0.61  913 |   +9.24  799 |  Furman
1056  DeMarco Johnson           =  +0.83       73  |   +0.54 1082 |   +0.29 1279 |  +11.64  621 |  Marshall
1057  Darnell Lloyd IV          =  +0.83      115  |   -0.87 2610 |   +1.70  191 |   +5.39 1080 |  Boston U.
1058  Elijah Moore              =  +0.83      166  |   +1.15  574 |   -0.32 2079 |   +3.01 1306 |  McNeese
1059  Cayden Vasko              =  +0.83       72  |   +0.57 1046 |   +0.26 1333 |  +14.74  420 |  UCF
1060  Desmond Kent Jr.          =  +0.83      108  |   +0.64  969 |   +0.19 1429 |   -5.43 2125 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Cobi Campbell             =  +0.82       88  |   +1.52  358 |   -0.69 2471 |   +6.34  996 |  Liberty
1062  Dellquan Warren           =  +0.82      143  |   +1.20  536 |   -0.38 2140 |   +4.34 1168 |  McNeese
1063  Dylan James               =  +0.82      215  |   -0.58 2326 |   +1.40  323 |  +19.18  223 |  George Washington
1064  Caden Powell              =  +0.82      168  |   +0.60 1008 |   +0.21 1393 |  +10.43  712 |  Baylor
1065  Jalen Wilson              =  +0.82      149  |   -0.39 2147 |   +1.21  421 |   -3.70 1966 |  UNI
1066  Luke Moore                =  +0.82      193  |   -0.04 1735 |   +0.86  674 |   -5.00 2083 |  Central Ark.
1067  Dallas Gardner            =  +0.82      345  |   +0.75  872 |   +0.07 1582 |   +0.05 1586 |  Ga. Southern
1068  Jeff Nwankwo              =  +0.82      225  |   +0.14 1509 |   +0.68  839 |   -0.53 1652 |  Youngstown St.
1069  Andrew Alekseyenko        =  +0.81      234  |   +0.04 1631 |   +0.77  751 |   +1.23 1483 |  Colgate
1070  Tyus Parrish-Tillman      =  +0.81      210  |   +0.09 1577 |   +0.73  791 |   -0.77 1669 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Logan Imes                =  +0.81      209  |   +0.06 1603 |   +0.75  762 |   +7.34  932 |  Notre Dame
1072  LJ Hackman                =  +0.81      171  |   +1.05  633 |   -0.24 1967 |   +1.40 1469 |  Western Ky.
1073  Nikas Stuknys             =  +0.81      137  |   +0.69  919 |   +0.12 1516 |   +4.52 1151 |  UT Martin
1074  Austin Parks              =  +0.81      192  |   -0.08 1774 |   +0.89  645 |   +1.89 1419 |  Toledo
1075  Kevin Overton             =  +0.81      183  |   -0.50 2258 |   +1.31  360 |  +10.95  665 |  Auburn
1076  Jazz Gardner              =  +0.81      139  |   -0.22 1943 |   +1.03  543 |   +9.57  775 |  Saint Mary's (CA)
1077  Chendall Weaver           =  +0.81      152  |   +0.11 1547 |   +0.69  821 |  +18.46  254 |  Houston
1078  Gavin Ripp                =  +0.81      231  |   +0.55 1067 |   +0.25 1338 |   +5.31 1089 |  Pacific
1079  Hunter Carter             =  +0.81       67  |   +0.09 1574 |   +0.71  797 |   +2.39 1366 |  Nicholls
1080  Tianhao (Howie) Wu        =  +0.80       88  |   +1.15  577 |   -0.34 2101 |  -11.65 2648 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Ethan Taylor              =  +0.80      105  |   +0.36 1258 |   +0.44 1094 |  +14.08  458 |  Michigan St.
1082  Jaden Toombs              =  +0.80      248  |   +1.16  565 |   -0.36 2117 |  +10.15  728 |  SMU
1083  Roor Akhuar               =  +0.80      155  |   -0.59 2333 |   +1.39  326 |   +7.70  904 |  Fordham
1084  Luka Savanovic            =  +0.80       94  |   +0.38 1234 |   +0.41 1139 |   +3.40 1259 |  Campbell
1085  Sean Logan                =  +0.79      215  |   -0.82 2572 |   +1.62  218 |   +7.07  947 |  Saint Joseph's
1086  Kamari Jones              =  +0.79      110  |   +0.15 1498 |   +0.64  875 |   -3.72 1969 |  LIU
1087  Anthony Isaac Jr.         =  +0.79      189  |   +0.31 1322 |   +0.48 1049 |   +3.38 1263 |  Purdue Fort Wayne
1088  Martay Barnes             =  +0.79      133  |   +0.52 1096 |   +0.27 1310 |  +15.53  384 |  Florida St.
1089  Izan Almansa              =  +0.79      172  |   +0.04 1628 |   +0.74  768 |   +4.72 1129 |  Gonzaga
1090  Peyton Marshall           =  +0.78       90  |   +0.69  922 |   +0.10 1548 |  +10.56  693 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  BJ Ranson                 =  +0.78      225  |   -0.07 1771 |   +0.86  676 |   +6.76  965 |  Saint Joseph's
1092  Jah Hatchett              =  +0.78      212  |   +0.39 1229 |   +0.39 1166 |   +6.61  979 |  Fairfield
1093  Malachi Moreno            =  +0.78      228  |   +2.28  115 |   -1.50 3064 |   +3.68 1224 |  Kentucky
1094  Danny Carbuccia           =  +0.78      223  |   -0.69 2451 |   +1.47  283 |   +2.96 1308 |  Massachusetts
1095  Gediminas Alisas          =  +0.78      147  |   +1.35  442 |   -0.57 2353 |   +3.93 1205 |  SFA
1096  Dante Censori-Hercules    =  +0.78      135  |   -0.08 1778 |   +0.87  668 |   +0.34 1563 |  Portland
1097  Erik Makke                =  +0.78      161  |   +1.44  397 |   -0.66 2445 |   +3.37 1264 |  SFA
1098  Lazar Djokovic            =  +0.78      222  |   +0.00 1673 |   +0.78  749 |   +7.70  905 |  VCU
1099  Michael Phillips II       =  +0.78      108  |   +0.34 1288 |   +0.44 1100 |  +17.95  283 |  Marquette
1100  TJ Nadeau                 =  +0.78      264  |   +0.35 1283 |   +0.43 1109 |   +1.10 1490 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Moussa Konare             =  +0.78      118  |   -0.25 1973 |   +1.03  544 |   +2.73 1328 |  Western Ky.
1102  Stefanos Spartalis        =  +0.78      273  |   -0.69 2459 |   +1.47  282 |   -9.23 2464 |  Monmouth
1103  Rolyns Aligbe             =  +0.78      153  |   -0.34 2096 |   +1.12  477 |  +10.99  662 |  Xavier
1104  Emmanuel Okorafor         =  +0.77       99  |   +0.60 1013 |   +0.18 1438 |   +9.80  759 |  Wichita St.
1105  Brett Freeman             =  +0.77      140  |   -0.48 2243 |   +1.25  399 |   -1.66 1758 |  Tarleton St.
1106  Triston Wilson            =  +0.77      231  |   +1.17  558 |   -0.40 2173 |   -5.83 2162 |  Presbyterian
1107  Izaiah Pasha              =  +0.77      160  |   +0.27 1365 |   +0.51 1019 |   +8.73  831 |  Duquesne
1108  Rob Lee Jr.               =  +0.77      162  |   +0.35 1278 |   +0.42 1129 |   +5.91 1036 |  Western Mich.
1109  Akai Fleming              =  +0.77       96  |   +0.50 1112 |   +0.26 1322 |  +15.33  394 |  Cincinnati
1110  Zander Carter             =  +0.76      253  |   +0.78  851 |   -0.01 1697 |   +2.49 1354 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Jaylen Harrell            =  +0.76      253  |   +2.28  117 |   -1.52 3072 |   -1.85 1779 |  Washington St.
1112  Christian Martin          =  +0.75       82  |   +0.14 1515 |   +0.61  907 |   +5.40 1076 |  Massachusetts
1113  Ian Inman                 =  +0.75      198  |   +0.62  990 |   +0.13 1500 |   +6.28 1008 |  Colorado
1114  Abdramane Siby            =  +0.75      114  |   +0.56 1052 |   +0.19 1428 |  +11.36  635 |  Syracuse
1115  Josiah Shackelford        =  +0.75      244  |   +1.47  386 |   -0.72 2500 |   +4.43 1161 |  Bowling Green
1116  LeJuan Watts              =  +0.75      264  |   +0.70  913 |   +0.05 1600 |   +4.05 1193 |  Washington
1117  Rory Hawke                =  +0.74       94  |   +1.30  473 |   -0.56 2330 |  +13.60  482 |  Saint Mary's (CA)
1118  Ethan Lin                 =  +0.74      181  |   +1.27  497 |   -0.53 2306 |   +3.29 1272 |  Penn
1119  Aaron Bradshaw            =  +0.73      136  |   +0.13 1525 |   +0.60  915 |   -7.05 2281 |  Tennessee St.
1120  Tristan Burth             =  +0.73      183  |   -0.22 1935 |   +0.95  593 |   -1.37 1717 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Kyle Evans                =  +0.73      143  |   -0.30 2038 |   +1.03  540 |  +13.28  503 |  NC State
1122  Dusan Makitan             =  +0.73      270  |   +1.41  416 |   -0.68 2462 |   +5.16 1102 |  Ohio
1123  Pearson Carmichael        =  +0.73      209  |   +0.20 1436 |   +0.53  995 |   +7.87  896 |  Boise St.
1124  Robert Vaihola            =  +0.73      243  |   +0.38 1243 |   +0.35 1211 |   +6.12 1026 |  San Jose St.
1125  Brayden Boe               =  +0.73       88  |   +0.50 1110 |   +0.23 1374 |  +20.81  179 |  Utah St.
1126  Jayden Dawson             =  +0.73      183  |   +0.05 1623 |   +0.68  832 |   +3.93 1204 |  Loyola Chicago
1127  Terrence Brown            =  +0.73      261  |   +0.39 1223 |   +0.34 1226 |   +5.33 1087 |  North Carolina
1128  CJ Jones                  =  +0.73      232  |   -0.15 1846 |   +0.88  653 |   +4.51 1153 |  Pacific
1129  Isaiah Mbeng              =  +0.73      178  |   +0.59 1026 |   +0.14 1495 |   -0.32 1625 |  Elon
1130  Dontrez Williams          =  +0.72      220  |   +0.55 1072 |   +0.18 1443 |   +2.82 1318 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Jhett Carter              =  +0.72      196  |   +1.19  547 |   -0.46 2237 |   -0.56 1654 |  Wofford
1132  Elton James               =  +0.72      126  |   +1.01  664 |   -0.30 2044 |   +2.11 1398 |  Ga. Southern
1133  Devin Williams            =  +0.72      171  |   +0.38 1238 |   +0.34 1229 |   +8.18  870 |  Seton Hall
1134  Nehemiah Pollard          =  +0.71       85  |   +0.44 1168 |   +0.28 1306 |   +3.76 1215 |  Portland St.
1135  Christian King            =  +0.71      146  |   +0.87  795 |   -0.15 1869 |   +2.03 1405 |  Montana St.
1136  Jeremy Clayville          =  +0.71      100  |   -0.30 2028 |   +1.01  561 |   -2.76 1865 |  Le Moyne
1137  Karl Poom                 =  +0.71      141  |   +1.09  615 |   -0.38 2139 |   -1.57 1741 |  North Dakota St.
1138  Dallas Thomas             =  +0.71      207  |   +0.15 1496 |   +0.56  969 |   +4.78 1122 |  Clemson
1139  Aidan Cammann             =  +0.71      147  |   +0.58 1032 |   +0.13 1507 |   +9.40  790 |  Stanford
1140  Kalu Anya                 =  +0.71      116  |   +0.42 1188 |   +0.29 1290 |  +14.17  448 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Kevin Paul Jr.            =  +0.71      113  |   +0.56 1063 |   +0.15 1474 |   +6.33  997 |  Alabama A&M
1142  Luke Gray                 =  +0.71      186  |   +0.39 1220 |   +0.31 1252 |   -1.59 1744 |  Oral Roberts
1143  Sam Orme                  =  +0.71      151  |   -0.04 1729 |   +0.74  766 |  +12.96  517 |  Nebraska
1144  Xavier McKinney           =  +0.71      133  |   +1.54  345 |   -0.84 2609 |   -0.23 1615 |  Cleveland St.
1145  Sean Pouedet              =  +0.71       89  |   -0.15 1854 |   +0.86  672 |   +6.80  961 |  CSU Bakersfield
1146  Je'Shawn Stevenson        =  +0.70      259  |   +0.95  712 |   -0.25 1989 |   +2.37 1373 |  North Texas
1147  Boogie Fland              =  +0.70      121  |   +0.41 1198 |   +0.29 1291 |   +3.92 1206 |  Florida
1148  Samuel Hincapie           =  +0.70      242  |   +0.21 1425 |   +0.49 1034 |   +1.40 1470 |  North Dakota
1149  Jackson Holt              =  +0.70      142  |   -0.01 1692 |   +0.70  806 |   -5.14 2096 |  Eastern Ky.
1150  Jalyn Collingwood         =  +0.70       90  |   +0.30 1337 |   +0.40 1158 |   +8.98  816 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Aidan Rice                =  +0.69      181  |   -0.04 1725 |   +0.73  787 |   +0.66 1532 |  UC Riverside
1152  Maxim Logue               =  +0.69       87  |   -0.26 1984 |   +0.95  589 |   +5.01 1108 |  Memphis
1153  Benicio Leons             =  +0.69      156  |   +0.07 1599 |   +0.62  895 |   -4.11 2003 |  Stonehill
1154  Joshua Skinner            =  +0.68      127  |   -1.18 2862 |   +1.86  136 |   -4.04 1996 |  LIU
1155  Myles Blackley            =  +0.68      189  |   -0.82 2568 |   +1.49  268 |   +2.14 1393 |  New Hampshire
1156  Kylan Howze               =  +0.68      168  |   -0.01 1691 |   +0.68  830 |   +7.69  907 |  Old Dominion
1157  Siebe Ledegen             =  +0.67      228  |   +1.28  491 |   -0.61 2393 |   +5.34 1086 |  Ohio
1158  Andrija Vukovic           =  +0.67       74  |   +1.12  593 |   -0.44 2220 |  +19.27  221 |  George Washington
1159  Jemai Lake                =  +0.67      120  |   +0.73  893 |   -0.06 1750 |  +17.03  326 |  Oregon St.
1160  Riley Jacobs              =  +0.67      231  |   +0.76  868 |   -0.09 1786 |   -7.07 2283 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Evan Boisdur              =  +0.67      208  |   +0.26 1374 |   +0.41 1138 |   -1.19 1702 |  Abilene Christian
1162  Chike Ndefo               =  +0.67      113  |   -1.90 3185 |   +2.57   31 |   +8.41  853 |  Towson
1163  Jimmy Oladokun Jr.        =  +0.67      221  |   -0.47 2230 |   +1.14  470 |   +2.20 1388 |  Rice
1164  Evan Stinson              =  +0.67      165  |   -0.51 2270 |   +1.18  439 |   +4.40 1162 |  Stanford
1165  Adam Harakow              =  +0.66      168  |   -0.19 1901 |   +0.85  681 |   +6.41  990 |  Western Mich.
1166  Malachi Richmond          =  +0.66      171  |   +0.63  979 |   +0.03 1633 |   -7.61 2332 |  Eastern Wash.
1167  Nolan Groves              =  +0.66      141  |   -1.52 3054 |   +2.18   66 |  +12.15  578 |  Minnesota
1168  Jasai Miles               =  +0.66      254  |   +0.36 1260 |   +0.30 1276 |   +4.55 1144 |  LMU (CA)
1169  Braylon Wenger            =  +0.66      275  |   -0.26 1978 |   +0.92  624 |   +3.49 1252 |  Louisiana Tech
1170  Thomas Bassong            =  +0.66      185  |   +0.22 1411 |   +0.43 1104 |   +6.98  954 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Antione West              =  +0.65      225  |   +0.76  867 |   -0.10 1805 |   +6.76  966 |  Purdue
1172  AJ Clark                  =  +0.65       80  |   +0.23 1407 |   +0.43 1122 |   +3.60 1235 |  VMI
1173  Dominykas Pleta           =  +0.65      152  |   -0.15 1853 |   +0.80  718 |  +11.59  624 |  Iowa St.
1174  Matt Dann                 =  +0.65       68  |   +0.47 1136 |   +0.18 1441 |   -3.67 1960 |  Sam Houston
1175  Tai Turnage               =  +0.65      170  |   +0.92  756 |   -0.27 2015 |   -0.09 1603 |  Quinnipiac
1176  Max Pikaar                =  +0.65      246  |   +0.93  738 |   -0.28 2030 |   +3.81 1212 |  Southern Ill.
1177  Tyrell Ward               =  +0.65       80  |   +0.24 1388 |   +0.41 1145 |  +12.43  561 |  VCU
1178  De'Ante Green             =  +0.65      248  |   +0.35 1280 |   +0.30 1270 |   +7.80  898 |  Tennessee Tech
1179  Kole Williams             =  +0.65      160  |   +0.36 1271 |   +0.29 1283 |   -3.19 1913 |  Le Moyne
1180  AJ Levine                 =  +0.65       78  |   -0.15 1844 |   +0.79  730 |   +4.08 1191 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  K.J. Windham              =  +0.64      264  |   +0.78  849 |   -0.14 1847 |   +5.40 1077 |  James Madison
1182  Noah Cleveland            =  +0.64      181  |   -0.37 2128 |   +1.01  555 |   +1.80 1427 |  Illinois St.
1183  Amarri Monroe             =  +0.64      165  |   +1.01  665 |   -0.37 2133 |   +7.54  919 |  Syracuse
1184  Josh Ahayere              =  +0.64      215  |   +1.00  680 |   -0.36 2113 |   +1.90 1417 |  Colgate
1185  B.J. Edwards              =  +0.64      251  |   +0.94  727 |   -0.30 2049 |   +4.77 1124 |  Oklahoma
1186  Bruce Branch III          =  +0.64      256  |   -0.15 1848 |   +0.79  731 |  +11.59  625 |  BYU
1187  Lenny Anigbata            =  +0.64      229  |   +0.64  970 |   -0.00 1673 |   +3.11 1294 |  Chattanooga
1188  Dominykas Daubaris        =  +0.64      118  |   +0.93  742 |   -0.29 2040 |   +8.15  872 |  California
1189  Dean Shepherd             =  +0.64      102  |   +0.12 1540 |   +0.52 1012 |   +3.13 1292 |  Delaware St.
1190  Antoine Hurns             =  +0.64       78  |   -0.55 2295 |   +1.18  433 |  +11.23  640 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Isaiah Williams           =  +0.64      124  |   -0.00 1684 |   +0.64  877 |   +9.62  769 |  Wright St.
1192  Jorke Aav                 =  +0.63      147  |   -0.43 2185 |   +1.07  508 |   +1.09 1492 |  Longwood
1193  Oliver Junker             =  +0.63       92  |   +0.42 1193 |   +0.22 1389 |   +0.54 1540 |  North Dakota St.
1194  Ace Buckner               =  +0.63      310  |   +1.60  318 |   -0.97 2731 |   +3.55 1245 |  Clemson
1195  Chandler Watts            =  +0.63      119  |   +0.39 1230 |   +0.24 1357 |   -0.34 1627 |  Southern Miss.
1196  Noah Feddersen            =  +0.63      242  |   -0.75 2519 |   +1.38  327 |   +4.95 1112 |  Colorado
1197  Kiyan Anthony             =  +0.62      179  |   +0.26 1366 |   +0.36 1206 |   +6.70  973 |  Syracuse
1198  Michael Belle             =  +0.62      126  |   +0.65  960 |   -0.03 1717 |   +7.56  917 |  VCU
1199  Jamarion Davis-Fleming    =  +0.62      103  |   -0.83 2577 |   +1.45  294 |   +5.78 1049 |  Alabama
1200  Kam Craft                 =  +0.62      264  |   +1.19  548 |   -0.57 2345 |   +8.76  829 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Khalil London             =  +0.62      239  |   +0.76  862 |   -0.14 1858 |  -12.69 2710 |  ULM
1202  DaKari Spear              =  +0.61      104  |   -1.44 3018 |   +2.06   90 |  +18.66  242 |  Texas Tech
1203  Felipe Quinones           =  +0.61      290  |   +1.61  312 |   -0.99 2756 |   +3.19 1281 |  Fla. Atlantic
1204  Preston Fowler            =  +0.61      270  |   +1.20  533 |   -0.59 2368 |   +5.25 1093 |  James Madison
1205  Isaiah Barganier          =  +0.61       78  |   -0.04 1728 |   +0.65  867 |   -7.14 2290 |  Alabama St.
1206  Reid Ducharme             =  +0.61      250  |   +0.84  807 |   -0.23 1953 |   +2.47 1356 |  Siena
1207  Paulius Narvilas          =  +0.61      248  |   +0.89  775 |   -0.28 2022 |   +2.13 1396 |  VMI
1208  Olivier Rioux             =  +0.61      125  |   +0.26 1372 |   +0.35 1215 |   +1.45 1467 |  UC Irvine
1209  Jeremy Foumena            =  +0.61      128  |   +0.62  995 |   -0.01 1688 |   +4.20 1180 |  UNLV
1210  Aaron Goldstein           =  +0.61      124  |   +1.02  653 |   -0.42 2190 |   +2.46 1357 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Khaman Maker              =  +0.60      154  |   -0.10 1796 |   +0.71  801 |   +7.27  938 |  Marshall
1212  Kaleb Popotte             =  +0.60       83  |   -0.54 2288 |   +1.14  465 |   -5.54 2132 |  Chicago St.
1213  Jameel Morris             =  +0.60      167  |   +0.41 1205 |   +0.20 1415 |   -7.72 2341 |  Bethune-Cookman
1214  Victor Okojie             =  +0.60      285  |   +0.61 1002 |   -0.01 1685 |   +2.10 1399 |  UMass Lowell
1215  Jeremy Elyzee             =  +0.60      267  |   +1.60  314 |   -1.00 2759 |   +3.83 1210 |  UAB
1216  Sheridan Sharp            =  +0.60      227  |   -0.47 2237 |   +1.07  504 |   -5.81 2159 |  Nicholls
1217  Milhan Charles            =  +0.60      123  |   +0.48 1130 |   +0.12 1518 |   +6.12 1025 |  Fla. Atlantic
1218  Jed Miller                =  +0.60      183  |   +0.77  855 |   -0.17 1886 |   +1.07 1493 |  Montana St.
1219  Sage Mateo                =  +0.60       71  |   +0.72  894 |   -0.13 1835 |   +5.57 1061 |  Cornell
1220  Julius Thedford           =  +0.60      173  |   +0.87  793 |   -0.27 2012 |   +4.08 1192 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Adlan Elamin              =  +0.60      115  |   +0.23 1394 |   +0.36 1203 |  +11.90  601 |  Cincinnati
1222  Jay Tyler                 =  +0.59      196  |   +0.41 1199 |   +0.18 1432 |   +3.07 1300 |  Louisiana Tech
1223  Hudson Mayes              =  +0.59      179  |   +1.42  404 |   -0.83 2604 |   +9.30  794 |  New Mexico
1224  Elmarko Jackson           =  +0.59      280  |   +1.48  376 |   -0.89 2662 |   +8.60  841 |  Georgetown
1225  TJ Power                  =  +0.59      296  |   +0.17 1472 |   +0.41 1137 |   +0.93 1509 |  Penn
1226  Shey Eberwein             =  +0.59      133  |   +0.69  924 |   -0.10 1803 |   +1.93 1413 |  UTSA
1227  Jahki Gupton              =  +0.58      120  |   +2.48   76 |   -1.90 3186 |   -6.81 2256 |  Norfolk St.
1228  Jayden Riley              =  +0.58       86  |   +0.12 1535 |   +0.46 1068 |   -2.32 1824 |  SIUE
1229  Elias Obenyah             =  +0.58      114  |   +0.15 1499 |   +0.44 1099 |   +4.60 1137 |  Stanford
1230  Diego Garavaglia          =  +0.58       80  |   +0.74  881 |   -0.15 1872 |  +14.03  461 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Bryce Heard               =  +0.58      218  |   +0.02 1660 |   +0.56  961 |   +9.73  762 |  Wichita St.
1232  Logan Duncomb             =  +0.58      258  |   +1.83  224 |   -1.25 2938 |  +10.35  718 |  Notre Dame
1233  Malachi Johnson           =  +0.58      230  |   +0.37 1254 |   +0.21 1396 |   -5.35 2115 |  Idaho St.
1234  Tama Isaac                =  +0.58      192  |   -0.21 1926 |   +0.79  732 |   +0.41 1556 |  UC Irvine
1235  Trevian Carson            =  +0.58      104  |   +0.31 1326 |   +0.27 1315 |  +12.89  525 |  Cincinnati
1236  Terrance Arceneaux        =  +0.58      144  |   +0.32 1317 |   +0.25 1339 |  +16.35  350 |  George Washington
1237  Jackson Rasmussen         =  +0.57       76  |   +0.25 1382 |   +0.33 1238 |  +18.40  255 |  Oregon St.
1238  Elijah Mahi               =  +0.57      244  |   +0.87  792 |   -0.30 2046 |   +6.28 1007 |  Santa Clara
1239  Sean Jones                =  +0.57      316  |   -0.16 1865 |   +0.73  776 |   -1.38 1720 |  Toledo
1240  Jalin Holland             =  +0.57      218  |   -0.72 2484 |   +1.29  367 |   +5.49 1070 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Makhan Diouf              =  +0.57      160  |   -0.33 2079 |   +0.90  631 |   -2.24 1813 |  Lindenwood
1242  Cole Certa                =  +0.57      303  |   +0.18 1463 |   +0.39 1171 |   +3.64 1232 |  Clemson
1243  Solomon Ominu             =  +0.57      128  |   +0.05 1625 |   +0.52 1007 |   -7.51 2323 |  LSU New Orleans
1244  Ayden Johnson             =  +0.57      234  |   -0.11 1806 |   +0.68  842 |   -1.60 1749 |  Merrimack
1245  Gasper Kocevar            =  +0.56       80  |   +0.07 1600 |   +0.50 1024 |   +7.52  922 |  Howard
1246  Arturo Dean               =  +0.56      259  |   +0.37 1251 |   +0.19 1422 |   +4.95 1111 |  UCF
1247  Eren Banks                =  +0.56      179  |   +0.38 1247 |   +0.18 1434 |   +0.00 1595 |  App State
1248  Dillon Watt               =  +0.56      246  |   +0.21 1419 |   +0.34 1221 |   -0.33 1626 |  Army West Point
1249  Isaiah Chappell           =  +0.56      246  |   +0.24 1389 |   +0.32 1249 |   +3.60 1236 |  UC Davis
1250  Yoav Berman               =  +0.56      209  |   +0.62  991 |   -0.06 1763 |   +5.64 1059 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Ethan Croley              =  +0.55      251  |   +1.48  375 |   -0.93 2689 |   -2.73 1862 |  Jacksonville St.
1252  Mohammad Habhab           =  +0.55      235  |   +0.12 1538 |   +0.43 1116 |   +3.06 1301 |  Eastern Mich.
1253  Kameron Foman             =  +0.55      250  |   +0.54 1075 |   +0.01 1655 |   -6.85 2260 |  Chicago St.
1254  Petar Majstorovic         =  +0.55      234  |   +0.63  978 |   -0.08 1778 |   +2.53 1343 |  Pepperdine
1255  Eric Michaels             =  +0.55      197  |   -0.20 1913 |   +0.75  763 |   +0.23 1573 |  American
1256  Jarne Elouna Eyenga       =  +0.55      130  |   +1.33  456 |   -0.78 2562 |   +1.73 1434 |  Rice
1257  Landon Vanderwarker       =  +0.55      114  |   -0.93 2666 |   +1.47  281 |   +1.79 1429 |  Kent St.
1258  Vice Zanki                =  +0.55       95  |   +0.30 1335 |   +0.25 1345 |   +1.62 1445 |  La Salle
1259  Tyler Harris              =  +0.54       84  |   -0.92 2657 |   +1.46  289 |   +5.86 1040 |  UNLV
1260  Terry McMorris            =  +0.54      147  |   +0.36 1274 |   +0.18 1430 |   +8.34  857 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Tyler Wagner              =  +0.54      120  |   -0.19 1905 |   +0.73  777 |   +0.73 1526 |  North Dakota
1262  Harrison Beauchamp        =  +0.54      100  |   +1.05  634 |   -0.51 2290 |   -5.51 2131 |  Central Ark.
1263  Oliver Kanden             =  +0.54      107  |   +1.40  424 |   -0.86 2641 |   +2.25 1384 |  Pepperdine
1264  Rylie Marshall            =  +0.53       83  |   -0.12 1815 |   +0.65  868 |   -1.93 1786 |  Central Ark.
1265  Kris Parker               =  +0.53      146  |   -1.12 2821 |   +1.66  203 |   +8.53  846 |  Kennesaw St.
1266  Zack Davidson             =  +0.53      177  |   +0.08 1588 |   +0.46 1072 |   +3.19 1279 |  Hawaii
1267  Alon Michaeli             =  +0.53      127  |   -0.18 1885 |   +0.71  799 |   +7.46  926 |  Saint Louis
1268  Erwann Bussing            =  +0.53      133  |   -0.15 1847 |   +0.68  838 |   +0.29 1567 |  UAlbany
1269  Mouhamed Sylla            =  +0.53      159  |   +0.21 1432 |   +0.32 1244 |   +9.80  760 |  West Virginia
1270  Marcus Kell               =  +0.53      232  |   +0.62  997 |   -0.09 1788 |   +5.53 1064 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Martin Giant              =  +0.53      103  |   +0.96  700 |   -0.44 2215 |   -0.67 1663 |  UNC Greensboro
1272  Jayden Pretty             =  +0.53      111  |   +0.05 1616 |   +0.47 1050 |   +0.77 1523 |  South Carolina St.
1273  Tyler Behrend             =  +0.53      143  |   +0.47 1137 |   +0.05 1593 |  +10.00  746 |  Grand Canyon
1274  Mookie Cook               =  +0.52      162  |   +0.50 1111 |   +0.02 1639 |   +4.08 1190 |  San Jose St.
1275  Sean Cusano               =  +0.52      114  |   +1.10  601 |   -0.58 2361 |   +4.58 1139 |  Chattanooga
1276  Brady MacAdams            =  +0.52       99  |   -0.35 2105 |   +0.87  659 |   +2.38 1371 |  Marist
1277  Precious Idiaru           =  +0.52      201  |   +0.67  942 |   -0.15 1861 |   +1.51 1457 |  IU Indy
1278  Sayon Keita               =  +0.52      189  |   +0.65  964 |   -0.13 1841 |   +4.53 1149 |  North Carolina
1279  Jason Fontenet II         =  +0.52      240  |   +0.38 1239 |   +0.14 1492 |  +12.16  577 |  Rhode Island
1280  Jameel Brown              =  +0.52      139  |   -0.90 2643 |   +1.42  301 |   +4.55 1145 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Augustus Gerhart          =  +0.52      171  |   +0.00 1677 |   +0.51 1014 |   +2.83 1316 |  Penn
1282  Davis Fogle               =  +0.51      277  |   +0.29 1339 |   +0.22 1384 |   +4.69 1130 |  Gonzaga
1283  Darius Adams              =  +0.51      175  |   -0.07 1769 |   +0.58  932 |  +12.48  558 |  NC State
1284  Malik Mack                =  +0.51      313  |   +0.34 1285 |   +0.17 1452 |   +3.30 1270 |  Providence
1285  Maruan Cicic              =  +0.51       94  |   +1.19  538 |   -0.69 2467 |   -3.12 1904 |  Green Bay
1286  Lance Waddles             =  +0.51      292  |   +1.55  342 |   -1.04 2786 |   -0.24 1617 |  Campbell
1287  Chansey Willis Jr.        =  +0.50      220  |   +0.39 1231 |   +0.12 1521 |   -1.07 1695 |  Kent St.
1288  Boden Williams            =  +0.50      248  |   +0.69  923 |   -0.19 1893 |   -3.40 1932 |  Oral Roberts
1289  Jon Mekonnen              =  +0.50      193  |   +1.11  597 |   -0.61 2398 |   +4.27 1176 |  South Dakota St.
1290  Okku Federiko             =  +0.50      250  |   +0.03 1647 |   +0.47 1058 |   -0.14 1607 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Zoom Diallo               =  +0.50      229  |   +0.36 1267 |   +0.14 1494 |   +3.20 1276 |  Kentucky
1292  Eric Chatfield Jr         =  +0.49      123  |   +0.70  911 |   -0.20 1925 |   +0.72 1528 |  Bryant
1293  Ethan Elliott             =  +0.49      116  |   -0.16 1860 |   +0.65  861 |   +4.47 1157 |  Northern Ky.
1294  Gage Lattimore            =  +0.49      119  |   -0.14 1839 |   +0.63  882 |   +3.08 1299 |  James Madison
1295  Cam Thrower               =  +0.49      130  |   +0.39 1222 |   +0.10 1545 |   -1.00 1691 |  Elon
1296  Louie Semona              =  +0.49      104  |   +0.79  839 |   -0.30 2053 |   +2.85 1315 |  Illinois St.
1297  LaDricus Pittman          =  +0.49      237  |   +0.74  880 |   -0.25 1986 |   -0.48 1645 |  Drexel
1298  Blake Buchanan            =  +0.49      151  |   -1.05 2762 |   +1.54  244 |  +12.10  581 |  Iowa St.
1299  Milan Momcilovic          =  +0.49      296  |   +0.94  720 |   -0.46 2234 |   +1.87 1424 |  Kentucky
1300  Daniel Jacobsen           =  +0.48      234  |   +0.72  896 |   -0.24 1963 |   +6.60  980 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Spencer Ahrens            =  +0.48      293  |   +1.79  247 |   -1.31 2967 |   +6.20 1019 |  Boise St.
1302  Tom Stoiber               =  +0.48       78  |   -0.68 2436 |   +1.16  456 |  +10.67  683 |  Davidson
1303  Cameron Fens              =  +0.48       75  |   +0.24 1390 |   +0.24 1354 |   +9.03  810 |  North Carolina
1304  Charles Johnston          =  +0.47      237  |   +1.48  381 |   -1.00 2761 |   +4.85 1118 |  Furman
1305  Mikah Ballew              =  +0.47      214  |   +0.82  817 |   -0.35 2111 |   -0.44 1640 |  CSUN
1306  Connor Dubsky             =  +0.47      198  |   +1.44  396 |   -0.97 2729 |   -3.09 1897 |  UNC Asheville
1307  Jaylen Alexander          =  +0.47      160  |   -1.08 2789 |   +1.55  242 |   -2.49 1838 |  Kansas St.
1308  Wei Lin                   =  +0.46      129  |   +0.63  986 |   -0.17 1880 |   +4.63 1136 |  Oregon
1309  Jordan Pyke               =  +0.46      277  |   +0.93  739 |   -0.47 2244 |   +7.94  885 |  Arkansas St.
1310  Brandon Garrison          =  +0.45      173  |   +1.31  470 |   -0.86 2634 |   +6.35  995 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Sam Walters               =  +0.45      185  |   +0.46 1150 |   -0.01 1690 |   -2.79 1867 |  Troy
1312  Isaiah Howard             =  +0.45      280  |   -0.21 1930 |   +0.66  855 |   -2.72 1861 |  Grambling
1313  Chase Martin              =  +0.44      162  |   -0.18 1884 |   +0.63  889 |   -0.66 1662 |  Oral Roberts
1314  Boden Kapke               =  +0.44      170  |   +0.81  826 |   -0.37 2136 |  +11.18  644 |  Nebraska
1315  Ryan Hunt                 =  +0.44      109  |   +0.69  926 |   -0.24 1977 |  +10.94  666 |  TCU
1316  Kevon Vanderhorst         =  +0.44      355  |   -0.91 2649 |   +1.35  336 |   +0.02 1592 |  Iona
1317  Angelo Brizzi             =  +0.44       85  |   +0.36 1263 |   +0.08 1574 |   +9.02  813 |  North Carolina
1318  Todd Jones Jr.            =  +0.44       74  |   +0.42 1189 |   +0.02 1645 |   -1.54 1736 |  Louisiana
1319  Isaac Celiscar            =  +0.43      212  |   -0.15 1845 |   +0.58  934 |   +9.57  774 |  Baylor
1320  Owen Bronston, Jr.        =  +0.43      134  |   +0.16 1487 |   +0.27 1309 |   -3.28 1920 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Trap Johnson              =  +0.43      265  |   -0.25 1972 |   +0.68  829 |   +1.32 1476 |  VMI
1322  Alier Maluk               =  +0.43      109  |   +0.56 1054 |   -0.13 1842 |   +3.71 1221 |  McNeese
1323  Hudson Scroggins          =  +0.43       73  |   +0.70  906 |   -0.28 2021 |   +2.82 1317 |  Valparaiso
1324  Al Amadou                 =  +0.43       94  |   +1.13  588 |   -0.70 2480 |   -9.75 2507 |  Milwaukee
1325  Phat Phat Brooks          =  +0.43      252  |   +1.15  575 |   -0.72 2501 |   -4.49 2040 |  Central Mich.
1326  Tijan Saine Jr.           =  +0.43      267  |   +0.93  743 |   -0.50 2279 |   +2.66 1333 |  FIU
1327  Linus Holmstrom           =  +0.42      184  |   +0.61 1001 |   -0.19 1901 |   -1.90 1784 |  Youngstown St.
1328  Federico Grani            =  +0.42       89  |   -0.01 1689 |   +0.43 1124 |  +12.35  568 |  New Mexico
1329  Christophe Pare           =  +0.42       92  |   -0.72 2489 |   +1.14  466 |   -6.92 2269 |  UIW
1330  Luke Jack                 =  +0.42      125  |   -0.64 2408 |   +1.06  514 |   -5.72 2156 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Tyrin Jones               =  +0.42      323  |   +1.03  647 |   -0.61 2399 |   +0.16 1579 |  UNLV
1332  James Graham              =  +0.42      207  |   -0.16 1862 |   +0.58  939 |   +2.49 1351 |  Alabama A&M
1333  Shane Blakeney            =  +0.42      129  |   +0.43 1179 |   -0.01 1691 |  +11.08  652 |  South Carolina
1334  Mathieu Grujicic          =  +0.41      252  |   +0.21 1422 |   +0.20 1409 |   -1.94 1787 |  Radford
1335  Marcus Adams Jr.          =  +0.41       98  |   -0.83 2578 |   +1.24  406 |   +0.43 1551 |  Hawaii
1336  Dallas Hobbs              =  +0.41      206  |   +0.15 1495 |   +0.26 1328 |   +0.56 1539 |  Rice
1337  Luke Skaljac              =  +0.41      182  |   +0.29 1346 |   +0.12 1514 |   +6.37  993 |  Miami (OH)
1338  Jordan Marsh              =  +0.41      127  |   +0.14 1511 |   +0.27 1316 |   +2.43 1359 |  Temple
1339  Erich Harding             =  +0.41      162  |   -1.12 2816 |   +1.52  253 |   +3.52 1247 |  Marshall
1340  HARRY.BEAUCHAMP           =  +0.40       74  |   -0.01 1698 |   +0.41 1136 |   -3.72 1970 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Jean Lafleur              =  +0.40       91  |   -0.11 1807 |   +0.51 1016 |  -13.23 2743 |  ULM
1342  Jaeden Roberts            =  +0.40      185  |   +0.33 1310 |   +0.07 1580 |   -2.90 1884 |  Western Caro.
1343  Brandon Jennings          =  +0.40      193  |   +1.57  334 |   -1.17 2888 |   +5.45 1071 |  VCU
1344  Greg Jones                =  +0.40      235  |   +0.59 1018 |   -0.20 1919 |   -1.45 1724 |  American
1345  Thomas Allard             =  +0.40      241  |   +0.89  769 |   -0.50 2269 |  +10.78  675 |  Penn St.
1346  Marin Petkov              =  +0.39      101  |   -0.35 2102 |   +0.74  769 |   +3.57 1242 |  Ohio
1347  Josiah Moore              =  +0.39      242  |   +0.13 1524 |   +0.26 1326 |   +1.27 1480 |  Tulane
1348  Eli Pippins               =  +0.39      174  |   +0.23 1406 |   +0.16 1464 |  -17.99 2988 |  Mississippi Val.
1349  Jason Clarke Jr.          =  +0.39      133  |   +0.43 1173 |   -0.05 1742 |   +1.36 1473 |  IU Indy
1350  Jaylen Smith              =  +0.38      234  |   +0.52 1099 |   -0.13 1845 |   +1.49 1464 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Bradley Floyd             =  +0.38      139  |   -1.05 2764 |   +1.43  299 |   -4.70 2056 |  Austin Peay
1352  Cam Scott                 =  +0.37      244  |   +1.85  220 |   -1.48 3056 |   -0.84 1682 |  Temple
1353  Braden Frager             =  +0.37      260  |   +0.94  734 |   -0.56 2340 |  +11.77  610 |  Nebraska
1354  Howie Keene               =  +0.37      174  |   +0.13 1521 |   +0.24 1360 |   +0.13 1580 |  Montana St.
1355  Luke Rasmussen            =  +0.37      229  |   -0.24 1962 |   +0.61  908 |   +3.68 1225 |  Marshall
1356  Tristan Vukotic           =  +0.37       87  |   +0.43 1182 |   -0.06 1757 |   +3.10 1296 |  Rice
1357  Jonas Boulefaa            =  +0.36      124  |   +0.36 1275 |   +0.01 1654 |  +12.02  592 |  Murray St.
1358  Jamier Jones              =  +0.36      206  |   +0.18 1456 |   +0.18 1437 |  +11.07  655 |  Missouri
1359  Ethan Simmon              =  +0.36      147  |   -1.16 2845 |   +1.52  252 |   +6.31  999 |  Stony Brook
1360  Benny Gealer              =  +0.36      211  |   +0.27 1354 |   +0.09 1563 |   +5.07 1104 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Devon Pryor               =  +0.35      195  |   +0.18 1465 |   +0.18 1440 |   -1.22 1706 |  UTRGV
1362  JT Pettigrew              =  +0.35      229  |   +0.44 1161 |   -0.09 1787 |   +1.92 1414 |  Valparaiso
1363  Tamiel Green              =  +0.35      127  |   +0.47 1144 |   -0.11 1819 |   -6.07 2181 |  Northern Ariz.
1364  Roi Behar                 =  +0.35      238  |   -0.11 1805 |   +0.46 1069 |   -1.85 1781 |  Bryant
1365  Izzy Miles                =  +0.35       68  |   +0.33 1301 |   +0.02 1642 |   -2.25 1814 |  Northwestern St.
1366  Anton Strelnikov          =  +0.35      135  |   +0.21 1431 |   +0.14 1493 |   +1.77 1431 |  Dartmouth
1367  Kam Burton                =  +0.35      221  |   +1.73  266 |   -1.39 3013 |   -0.35 1630 |  La Salle
1368  Landon Clark              =  +0.35      245  |   +0.47 1138 |   -0.13 1837 |   +0.63 1534 |  Princeton
1369  Jermaine Washington       =  +0.34      193  |   +0.29 1344 |   +0.05 1592 |   -2.94 1886 |  New Mexico St.
1370  Aaron Ekwere              =  +0.34      248  |   -0.26 1979 |   +0.60  917 |   -2.69 1858 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Jefferson McLamb          =  +0.34      186  |   -0.15 1852 |   +0.50 1025 |   -1.54 1735 |  Charleston So.
1372  John Bol                  =  +0.34      208  |   -0.09 1786 |   +0.44 1098 |   +6.28 1006 |  UCF
1373  Preston Turner            =  +0.34      131  |   -1.44 3019 |   +1.78  159 |   +1.71 1438 |  UTSA
1374  Nedas Raupelis            =  +0.34      165  |   +0.60 1014 |   -0.26 1998 |  +10.10  734 |  Rhode Island
1375  Nehemiah Lawrence         =  +0.34      103  |   -0.74 2497 |   +1.07  505 |   -8.52 2403 |  Hampton
1376  Josh Pascarelli           =  +0.34      299  |   +0.30 1331 |   +0.03 1627 |   -0.23 1616 |  Colorado St.
1377  Jaiden Martin             =  +0.34      157  |   +0.81  828 |   -0.47 2245 |   +2.62 1338 |  Eastern Mich.
1378  Derrion Reid              =  +0.34      244  |   -0.10 1791 |   +0.43 1110 |   +5.68 1055 |  Oklahoma
1379  Trey Williams Jr          =  +0.33      131  |   +0.04 1633 |   +0.29 1282 |   +0.93 1510 |  Missouri St.
1380  Jacob Beccles             =  +0.33      189  |   +0.21 1434 |   +0.12 1511 |   +3.65 1230 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Kelvin Odih               =  +0.33      148  |   -0.36 2118 |   +0.69  820 |   +4.04 1195 |  Fordham
1382  Camden Cerese             =  +0.33       73  |   -0.24 1953 |   +0.57  955 |   -0.56 1655 |  Southern Miss.
1383  Elijah Duval              =  +0.33      168  |   +0.57 1039 |   -0.24 1974 |   +3.70 1223 |  UAB
1384  Kavien Jones              =  +0.33       84  |   +0.33 1308 |   +0.00 1664 |   -7.67 2338 |  Tennessee St.
1385  Caden Pierce              =  +0.33      187  |   -0.10 1794 |   +0.43 1114 |   +5.31 1090 |  Purdue
1386  Noah Mendy                =  +0.33      202  |   +0.60 1012 |   -0.27 2013 |   +3.46 1254 |  FIU
1387  Ognjen Stankovic          =  +0.33      262  |   -0.35 2100 |   +0.67  845 |   -4.43 2033 |  Manhattan
1388  Nyk Lewis                 =  +0.32      230  |   +0.73  883 |   -0.41 2187 |   +6.86  960 |  VCU
1389  Sheek Pearson             =  +0.32       92  |   +0.44 1165 |   -0.12 1825 |   +8.82  824 |  Saint Louis
1390  Issac Williamson          =  +0.32      188  |   -1.17 2853 |   +1.49  271 |   -0.21 1612 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Dominic Pangonis          =  +0.32      111  |   +0.57 1047 |   -0.25 1984 |  +11.53  628 |  Wright St.
1392  Avery Thomas II           =  +0.32      191  |   -0.28 2006 |   +0.60  924 |   +5.67 1057 |  Kennesaw St.
1393  Devin Vanterpool          =  +0.32       68  |   -0.62 2367 |   +0.93  607 |   +3.54 1246 |  Providence
1394  Timoty van der Knaap      =  +0.32      153  |   -1.21 2880 |   +1.52  249 |   -2.47 1837 |  Bradley
1395  Alonzo Clawson-Smith      =  +0.32      171  |   +0.55 1068 |   -0.23 1959 |   -6.63 2239 |  Southeast Mo. St.
1396  Johnny Kinziger           =  +0.32      282  |   +0.63  980 |   -0.32 2069 |   -0.27 1621 |  Illinois St.
1397  Isaiah Sutherland         =  +0.31      141  |   +0.36 1265 |   -0.05 1736 |   -4.66 2054 |  Green Bay
1398  Sebastian Mack            =  +0.31      279  |   +0.38 1240 |   -0.07 1765 |   +0.73 1527 |  UNLV
1399  Manie Joses               =  +0.31       94  |   -0.64 2396 |   +0.95  592 |   +1.69 1440 |  Hawaii
1400  Mike Williams III         =  +0.31       83  |   -0.64 2406 |   +0.95  596 |   +3.90 1208 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Bailey Nunn               =  +0.30      167  |   +0.34 1296 |   -0.03 1720 |   +3.75 1217 |  Cal St. Fullerton
1402  Del Jones                 =  +0.30       98  |   -0.88 2622 |   +1.18  432 |   +9.02  812 |  Seton Hall
1403  Terron Garrett            =  +0.30      197  |   +0.74  879 |   -0.44 2218 |   +2.14 1395 |  Valparaiso
1404  Kyrone Alexander          =  +0.30      284  |   -0.57 2321 |   +0.87  663 |   +1.29 1478 |  Boston U.
1405  Keoni Sacco               =  +0.30       69  |   +1.01  663 |   -0.71 2491 |   +7.66  909 |  Saint Joseph's
1406  Chase Walker              =  +0.30      148  |   +1.80  243 |   -1.50 3066 |   +0.81 1519 |  Illinois St.
1407  Deke Thompson             =  +0.30      212  |   +0.08 1582 |   +0.21 1395 |   -5.46 2128 |  Omaha
1408  Jaylen Fenner             =  +0.30      286  |   -0.15 1855 |   +0.45 1080 |   +2.96 1309 |  Louisiana Tech
1409  Chris Morgan              =  +0.30      145  |   +0.32 1318 |   -0.03 1707 |   +2.73 1329 |  Purdue Fort Wayne
1410  Tristan Hankins           =  +0.29      251  |   +0.52 1095 |   -0.22 1949 |   +0.97 1501 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Dhani Miller              =  +0.29      189  |   -0.62 2373 |   +0.91  626 |   -1.23 1707 |  Kent St.
1412  Tiefing Diawara           =  +0.29       91  |   +1.13  585 |   -0.84 2619 |  +10.09  735 |  South Fla.
1413  Tyler Mason               =  +0.29      142  |   -0.31 2047 |   +0.60  920 |   -6.49 2223 |  N.C. Central
1414  Tajuan Simpkins           =  +0.29      180  |   +1.19  540 |   -0.91 2674 |   +5.68 1056 |  Mississippi St.
1415  Malik Shackleford         =  +0.29       83  |   +0.76  865 |   -0.48 2247 |  -12.88 2726 |  Coppin St.
1416  Jabez Jenkins             =  +0.28      179  |   -0.31 2053 |   +0.60  925 |   +1.35 1474 |  Belmont
1417  Tyran Mason               =  +0.28      226  |   -0.30 2041 |   +0.59  928 |   +0.38 1557 |  ETSU
1418  Bowyn Beatty              =  +0.28      104  |   +0.54 1081 |   -0.25 1995 |   -0.77 1670 |  La Salle
1419  Aidan McDowell            =  +0.28      221  |   -0.06 1752 |   +0.34 1228 |   -5.62 2148 |  Sam Houston
1420  Kyle Waltz                =  +0.28      145  |   +1.06  629 |   -0.78 2565 |   +6.68  974 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Kareem Stagg              =  +0.28      178  |   +1.35  443 |   -1.07 2820 |   +5.89 1038 |  Georgia
1422  Jack Graham               =  +0.28      273  |   -0.40 2152 |   +0.68  841 |   -1.61 1752 |  Marist
1423  Elijah Brooks             =  +0.28      155  |   +0.19 1447 |   +0.09 1562 |   -1.64 1755 |  FGCU
1424  Tanner Hayhurst           =  +0.27      193  |   -0.73 2495 |   +1.01  562 |   +3.73 1219 |  Western Mich.
1425  Markus Maxwell-Grimes     =  +0.27       96  |   +0.60 1007 |   -0.33 2094 |   -6.32 2203 |  Mercyhurst
1426  Donovan Williams Jr.      =  +0.27       92  |   +1.00  675 |   -0.74 2518 |   +9.15  802 |  Georgia
1427  Max Majerle               =  +0.26      143  |   +1.52  355 |   -1.26 2942 |   -9.82 2515 |  Northern Ariz.
1428  Armon Almuttar            =  +0.26       84  |   -0.13 1832 |   +0.39 1167 |   -4.74 2060 |  Northwestern St.
1429  Ben Shtolzberg            =  +0.26      122  |   +0.50 1115 |   -0.24 1964 |  +12.93  520 |  Murray St.
1430  Quentin Duncan            =  +0.26      121  |   -0.12 1826 |   +0.38 1175 |   -5.32 2110 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Matija Samar              =  +0.26      131  |   +0.77  853 |   -0.51 2288 |   +3.08 1298 |  Kansas City
1432  Jayden Harrington         =  +0.26       94  |   -0.78 2544 |   +1.04  529 |   -0.05 1601 |  Colgate
1433  Oskar Giltay              =  +0.26      123  |   -0.41 2164 |   +0.67  850 |   +6.50  984 |  UConn
1434  Deuce Jones               =  +0.26      241  |   +0.58 1035 |   -0.32 2077 |   +3.19 1278 |  UAB
1435  Omer Mayer                =  +0.26      126  |   -0.81 2567 |   +1.07  502 |   +4.81 1120 |  Purdue
1436  Jerry Easter II           =  +0.26       72  |   +0.25 1379 |   +0.01 1657 |   -0.43 1639 |  Oregon
1437  Ryan Mela                 =  +0.25      182  |   -0.20 1916 |   +0.46 1071 |   -0.03 1600 |  Providence
1438  Carl Daughtery Jr.        =  +0.25      175  |   +0.26 1368 |   -0.01 1693 |   +1.65 1443 |  Kansas City
1439  Edward Onyia              =  +0.25      168  |   -0.21 1920 |   +0.46 1067 |   -1.18 1701 |  Marist
1440  Cooper Noard              =  +0.25      263  |   +1.32  459 |   -1.07 2817 |   -1.12 1699 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Chaze Harris              =  +0.25      167  |   +0.82  819 |   -0.57 2356 |   +3.51 1249 |  Charlotte
1442  Jackson Holcombe          =  +0.25      217  |   -0.77 2533 |   +1.02  553 |   +2.39 1369 |  Utah
1443  Isaiah Malone             =  +0.25      160  |   +0.73  885 |   -0.49 2255 |   +3.10 1295 |  UCF
1444  Nate Guerengomba          =  +0.25       94  |   +0.21 1420 |   +0.03 1629 |   -5.45 2126 |  Quinnipiac
1445  Angelo Ciaravino          =  +0.25      276  |   +0.26 1371 |   -0.01 1698 |   -0.16 1608 |  Northwestern
1446  Victory Onuetu            =  +0.25       95  |   -1.31 2948 |   +1.56  237 |   +6.09 1027 |  Wisconsin
1447  Michael Madueme           =  +0.24      161  |   -1.10 2806 |   +1.34  342 |   +6.27 1009 |  Columbia
1448  Deke Cooper Jr            =  +0.24      146  |   +0.27 1358 |   -0.03 1710 |   +2.49 1353 |  Army West Point
1449  Noah Meeusen              =  +0.24      206  |   +0.49 1123 |   -0.24 1975 |   +8.10  876 |  DePaul
1450  Alexander Leeth           =  +0.24      122  |   -0.45 2219 |   +0.70  818 |   -0.25 1619 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  JRob Croy                 =  +0.24      157  |   +1.18  555 |   -0.93 2694 |  +13.03  511 |  Arizona St.
1452  Charlie Dimmock           =  +0.24       92  |   +0.14 1518 |   +0.10 1532 |   -4.72 2058 |  Denver
1453  Cameron Lomax             =  +0.24       94  |   +1.04  636 |   -0.80 2584 |   +8.73  833 |  SMU
1454  Jamie Kaiser, Jr.         =  +0.24      279  |   +0.67  945 |   -0.43 2202 |   +3.57 1239 |  Richmond
1455  Yaroslav Nikonov          =  +0.24      277  |   +0.53 1087 |   -0.29 2037 |   -3.07 1895 |  Portland St.
1456  Andrew Osasuyi            =  +0.24       92  |   -0.33 2083 |   +0.57  948 |   +6.18 1021 |  Georgia
1457  Devyn Martin              =  +0.24       92  |   -0.17 1869 |   +0.40 1152 |   -1.38 1719 |  Lipscomb
1458  Elijah Flowers            =  +0.24       80  |   -0.20 1910 |   +0.43 1111 |   -5.56 2138 |  Holy Cross
1459  Akir Souare               =  +0.23      124  |   -0.25 1969 |   +0.49 1038 |  +12.61  548 |  Pittsburgh
1460  Trey Miller               =  +0.23      102  |   -0.15 1850 |   +0.38 1178 |   -6.57 2231 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Will James, Jr.           =  +0.23      196  |   -0.55 2301 |   +0.78  746 |   -1.84 1778 |  Toledo
1462  Chad Cook                 =  +0.23      106  |   -1.25 2907 |   +1.48  278 |   +2.27 1382 |  Richmond
1463  Cal Liston                =  +0.23      106  |   +0.28 1352 |   -0.05 1740 |   +1.68 1441 |  VMI
1464  Mateen Rafiq              =  +0.22      202  |   +0.29 1341 |   -0.08 1774 |   +1.88 1423 |  Cornell
1465  Carlos Medlock Jr.        =  +0.21      110  |   +0.67  944 |   -0.46 2230 |   +9.58  772 |  Michigan St.
1466  Mantas Kocanas            =  +0.21      102  |   +0.32 1313 |   -0.11 1818 |   +5.05 1106 |  California
1467  Cauã Pacheco              =  +0.21      210  |   -0.28 2014 |   +0.50 1026 |   -2.78 1866 |  Troy
1468  Cian Medley               =  +0.21      314  |   -0.30 2034 |   +0.51 1018 |   +2.81 1321 |  East Carolina
1469  Tyler King                =  +0.21      101  |   -0.66 2426 |   +0.87  655 |   +0.86 1515 |  SIUE
1470  Ty Pence                  =  +0.21      184  |   -0.44 2190 |   +0.65  871 |   +6.30 1002 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Parker Friedrichsen       =  +0.21      122  |   -0.02 1706 |   +0.23 1379 |   +3.19 1282 |  Washington
1472  Isaac Davis               =  +0.21      208  |   +0.34 1291 |   -0.14 1848 |   +1.93 1412 |  Utah Valley
1473  Dwayne Pierce             =  +0.20      258  |   +0.12 1541 |   +0.08 1567 |   -4.64 2053 |  Grambling
1474  Austin Williford          =  +0.20      191  |   -0.65 2411 |   +0.86  677 |   +5.65 1058 |  Saint Joseph's
1475  Xavier Brown              =  +0.20       67  |   -0.11 1802 |   +0.31 1254 |   +7.21  940 |  UNCW
1476  Rykan Woo                 =  +0.20       75  |   +0.05 1626 |   +0.16 1470 |   +1.57 1448 |  Brown
1477  Makhi Leach               =  +0.20      262  |   +1.15  571 |   -0.95 2710 |   +3.24 1274 |  Bowling Green
1478  Damarion Bonds            =  +0.20      123  |   +0.38 1246 |   -0.18 1889 |   -8.49 2398 |  Alabama St.
1479  B.B. Knight               =  +0.20       83  |   -0.28 2007 |   +0.48 1042 |   -1.51 1734 |  UTRGV
1480  Ponce James               =  +0.20      178  |   -1.11 2814 |   +1.31  357 |   +2.93 1310 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Madden Collins            =  +0.20      300  |   +1.31  469 |   -1.11 2854 |   -1.63 1753 |  American
1482  Cole Cloer                =  +0.20      201  |   -0.11 1810 |   +0.31 1257 |   +3.09 1297 |  Alabama
1483  Alex Atkinson             =  +0.20      129  |   -1.34 2965 |   +1.54  243 |   +5.06 1105 |  Towson
1484  Kendrick De Luna          =  +0.19      118  |   +0.36 1269 |   -0.16 1877 |   +2.45 1358 |  Cal St. Fullerton
1485  Jordan Clayton            =  +0.19      260  |   -0.05 1740 |   +0.24 1356 |   -0.61 1659 |  Massachusetts
1486  Ethan Kizer               =  +0.19       99  |   +0.18 1466 |   +0.02 1641 |   +1.52 1454 |  South Dakota
1487  Mari Jordan               =  +0.19      185  |   +0.46 1146 |   -0.27 2016 |   -9.11 2457 |  Bethune-Cookman
1488  Segun Ezekiel Obe         =  +0.19       72  |   +0.33 1309 |   -0.13 1846 |  -12.62 2707 |  Rider
1489  Tony Williams             =  +0.19      202  |   -0.18 1887 |   +0.38 1182 |   +4.74 1127 |  Fairfield
1490  Josh Hayes                =  +0.19      149  |   -0.90 2635 |   +1.09  493 |   -1.92 1785 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Kai Simpson               =  +0.19      220  |   -0.12 1827 |   +0.31 1251 |   -6.59 2232 |  Northwestern St.
1492  Billy White III           =  +0.19      184  |   +1.27  499 |   -1.08 2836 |   +6.73  969 |  SMU
1493  Zach Kinziger             =  +0.19      108  |   +0.39 1233 |   -0.20 1920 |   +4.90 1115 |  Wisconsin
1494  Krisnan-Cole Ioane        =  +0.19      106  |   -0.35 2098 |   +0.53  993 |   -8.29 2381 |  UIW
1495  Jalen Lyn                 =  +0.19      175  |   +0.52 1093 |   -0.33 2092 |   -3.68 1961 |  Little Rock
1496  Malchiah Marable          =  +0.19      101  |   -0.73 2492 |   +0.92  622 |   -6.37 2207 |  Central Ark.
1497  Kaseem Watson             =  +0.19      290  |   -0.29 2018 |   +0.47 1055 |   +3.16 1285 |  East Carolina
1498  Jaden Johnson             =  +0.18      211  |   +1.44  394 |   -1.26 2941 |   -0.52 1651 |  La Salle
1499  Kajus Kublickas           =  +0.18      229  |   -0.44 2196 |   +0.62  896 |   -2.07 1800 |  South Dakota
1500  Jackson Sheffield         =  +0.18       66  |   -0.60 2348 |   +0.78  745 |  +18.12  277 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Junjie Wang               =  +0.18      228  |   -1.05 2765 |   +1.23  409 |   -0.29 1624 |  Massachusetts
1502  Jayden Fort               =  +0.18       73  |   +1.53  352 |   -1.35 2990 |   +1.93 1410 |  Charlotte
1503  Chidi Chiakwelu           =  +0.18      159  |   +0.07 1589 |   +0.10 1535 |   -6.89 2265 |  Presbyterian
1504  Jaden Steppe              =  +0.18      149  |   +0.50 1113 |   -0.33 2083 |   -0.17 1610 |  Montana St.
1505  Jackson Kiss              =  +0.17      175  |   -0.43 2184 |   +0.60  914 |   +0.49 1545 |  UNLV
1506  Kai Shinholster           =  +0.17       86  |   -0.47 2234 |   +0.64  872 |   +6.52  983 |  Minnesota
1507  Kanye Clary               =  +0.17       89  |   +0.15 1502 |   +0.02 1637 |   +3.49 1251 |  Oklahoma St.
1508  KC Ugwuakazi              =  +0.17      155  |   -0.25 1968 |   +0.42 1134 |   -9.04 2449 |  Robert Morris
1509  Dennis Parker, Jr.        =  +0.17      123  |   +0.91  761 |   -0.74 2519 |   +7.89  892 |  Kansas
1510  Nigel James Jr.           =  +0.16      246  |   -1.65 3109 |   +1.81  152 |  +10.55  696 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Jackson Hicke             =  +0.16      333  |   -0.28 2011 |   +0.44 1088 |   +0.01 1593 |  Princeton
1512  Paul Jones III            =  +0.16      194  |   -0.19 1900 |   +0.35 1212 |   +3.14 1289 |  James Madison
1513  Billy Smith               =  +0.16      240  |   +1.14  582 |   -0.98 2742 |   +1.50 1458 |  IU Indy
1514  Reese Miller              =  +0.16      245  |   -0.63 2382 |   +0.78  739 |   +5.54 1062 |  UTEP
1515  Ryan Lafferty             =  +0.16      110  |   +0.29 1348 |   -0.13 1843 |   -3.68 1963 |  Idaho
1516  Brendan Coyle             =  +0.16      290  |   +0.49 1120 |   -0.33 2095 |   +0.98 1500 |  Siena
1517  Vasileious Pourlidas      =  +0.15      100  |   +0.36 1268 |   -0.20 1922 |   +4.47 1156 |  N.C. A&T
1518  Kany Musungay Tchanda     =  +0.15      125  |   +0.69  927 |   -0.53 2303 |   -3.05 1892 |  Longwood
1519  TJ Burch                  =  +0.15      167  |   -0.27 2003 |   +0.43 1118 |   +1.46 1465 |  Utah
1520  Josh Smith                =  +0.15      206  |   +0.59 1028 |   -0.44 2217 |   -5.70 2151 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Mitchell Taylor           =  +0.15      129  |   -0.33 2072 |   +0.48 1045 |   -1.86 1783 |  South Carolina St.
1522  MJ Williams               =  +0.15      267  |   +1.15  568 |   -1.01 2765 |   -0.87 1684 |  Longwood
1523  Hamad Mousa               =  +0.15      229  |   +0.71  900 |   -0.57 2350 |   -8.29 2382 |  Cal Poly
1524  Tolu Samuels              =  +0.14       70  |   +0.07 1597 |   +0.07 1578 |   +6.87  958 |  NIU
1525  Kristian Gonzalez         =  +0.14      165  |   -0.02 1704 |   +0.16 1461 |   -3.33 1923 |  Idaho
1526  Orlando Lovejoy           =  +0.14      231  |   +0.03 1645 |   +0.11 1522 |   -4.72 2059 |  Green Bay
1527  Aeneas Alexander          =  +0.14      169  |   -0.26 1976 |   +0.40 1162 |   +3.20 1277 |  North Texas
1528  Karter Knox               =  +0.14      263  |   +0.40 1213 |   -0.26 2000 |   +2.51 1348 |  Louisville
1529  Ivan Juric                =  +0.14      251  |   +0.15 1501 |   -0.01 1680 |   +8.92  820 |  Penn St.
1530  Jabri Fitzpatrick         =  +0.14      219  |   +0.62  992 |   -0.48 2250 |   +1.46 1466 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Ryan Blount               =  +0.14      194  |   +0.15 1497 |   -0.01 1695 |   -0.28 1623 |  Tulane
1532  Tre Powell                =  +0.14       86  |   +0.84  804 |   -0.71 2487 |   -8.59 2414 |  Alabama St.
1533  Jack Payne                =  +0.14      272  |   +0.03 1637 |   +0.10 1536 |   -4.47 2037 |  Long Beach St.
1534  Katrelle Harmon           =  +0.13      204  |   +0.20 1438 |   -0.06 1762 |   +4.02 1196 |  Creighton
1535  Anthony Robinson          =  +0.13      190  |   +1.09  606 |   -0.96 2724 |   +2.06 1400 |  Pepperdine
1536  Nic Codie                 =  +0.13      111  |   -1.32 2953 |   +1.45  293 |   +5.39 1079 |  SMU
1537  Malachi Palmer            =  +0.13       67  |   -0.27 2002 |   +0.40 1156 |  +11.40  633 |  Minnesota
1538  EJ Vernon                 =  +0.13      117  |   -0.77 2531 |   +0.90  637 |   +1.70 1439 |  Boston U.
1539  Alex Couto                =  +0.12       72  |   -0.17 1874 |   +0.30 1277 |   -0.51 1646 |  Oral Roberts
1540  Jaheem Webber             =  +0.12      170  |   -0.21 1932 |   +0.34 1227 |   +3.18 1284 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Alex Zakheim              =  +0.12      111  |   +0.66  958 |   -0.53 2305 |   +1.54 1452 |  Boston U.
1542  Courtland Muldrew         =  +0.12      103  |   -0.33 2075 |   +0.45 1079 |  +11.92  598 |  Georgia Tech
1543  Tyler Nelson              =  +0.12      235  |   +1.66  291 |   -1.54 3079 |   +5.84 1043 |  UNCW
1544  Cade Bennett              =  +0.12      131  |   +0.97  695 |   -0.85 2627 |   -7.77 2345 |  Northern Ariz.
1545  Samuel Dada               =  +0.12      131  |   +0.92  746 |   -0.80 2587 |   -2.52 1841 |  Western Caro.
1546  Jaxson Ford               =  +0.12      110  |   -0.92 2659 |   +1.04  535 |   -5.91 2172 |  East Texas A&M
1547  Malick Diallo             =  +0.12      114  |   -0.61 2360 |   +0.73  789 |   +0.80 1520 |  Loyola Chicago
1548  Blake Nettles             =  +0.12      106  |   +0.23 1395 |   -0.12 1823 |  -10.56 2566 |  Jackson St.
1549  Gavin Headings            =  +0.12      115  |   +0.33 1305 |   -0.21 1931 |   -4.84 2068 |  Cleveland St.
1550  Cameron Holmes            =  +0.12      157  |   +0.38 1237 |   -0.27 2007 |   +9.48  782 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Jackson Cooper            =  +0.12      228  |   -0.33 2082 |   +0.45 1082 |   +0.00 1596 |  Indiana St.
1552  Peter Da Cruz             =  +0.12       94  |   -0.10 1797 |   +0.22 1385 |   -8.50 2399 |  Hampton
1553  Abdullah Ahmed            =  +0.11      155  |   -1.48 3032 |   +1.59  225 |   -0.79 1675 |  Massachusetts
1554  James Morrow              =  +0.11      144  |   +0.09 1575 |   +0.02 1638 |   -8.84 2437 |  Jacksonville
1555  Josh Harris               =  +0.11      240  |   +0.70  908 |   -0.59 2371 |   +3.29 1271 |  Fla. Atlantic
1556  Antoine Lorick III        =  +0.11      193  |   -0.19 1899 |   +0.30 1261 |   -5.03 2086 |  Buffalo
1557  Roddy Gayle Jr.           =  +0.11      223  |   +0.03 1648 |   +0.08 1568 |   +2.50 1350 |  Michigan
1558  KiJan Robinson            =  +0.11      105  |   -0.30 2029 |   +0.40 1153 |   +1.50 1459 |  Binghamton
1559  Filip Malesevic           =  +0.11       78  |   +0.59 1031 |   -0.48 2248 |  +12.87  529 |  Arizona St.
1560  Tylon Chatman             =  +0.11      205  |   -0.62 2377 |   +0.73  785 |   -3.68 1964 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Arrinten Page             =  +0.11      169  |   -0.47 2236 |   +0.58  941 |   +1.92 1415 |  Providence
1562  David Torresani           =  +0.10       97  |   -1.62 3098 |   +1.72  179 |   +9.08  807 |  San Diego St.
1563  Didier Maleng             =  +0.10       78  |   -0.24 1961 |   +0.35 1218 |   -5.13 2093 |  Southern Ind.
1564  Eric Parnell              =  +0.10      122  |   +0.57 1044 |   -0.47 2239 |   +3.39 1262 |  Georgia St.
1565  Dylan Benner              =  +0.10      155  |   -0.34 2087 |   +0.44 1090 |   -2.28 1817 |  Army West Point
1566  Ja'Corey Lipkins          =  +0.10      199  |   +0.06 1612 |   +0.04 1612 |   -4.30 2021 |  UNC Asheville
1567  Jaiden Glover-Toscano     =  +0.10      213  |   -0.45 2206 |   +0.54  982 |   +6.21 1016 |  Saint Joseph's
1568  Chance Trujillo           =  +0.10      255  |   -0.78 2536 |   +0.88  652 |   +0.79 1522 |  Hawaii
1569  Miles Mitchell            =  +0.10       74  |   -1.08 2783 |   +1.17  442 |   -9.71 2502 |  Norfolk St.
1570  Marcus McDonald           =  +0.10      138  |   -0.11 1813 |   +0.21 1399 |   -9.90 2523 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Qadir Martin              =  +0.09      121  |   +0.33 1304 |   -0.23 1960 |   +3.67 1227 |  Fairfield
1572  Simeon Wilcher            =  +0.09      176  |   -0.27 1996 |   +0.37 1197 |   +6.38  992 |  Seton Hall
1573  Julius Price              =  +0.09      325  |   +0.46 1153 |   -0.36 2125 |   +4.64 1135 |  Stanford
1574  Musa Sagnia               =  +0.09      100  |   -0.24 1963 |   +0.33 1232 |   +6.04 1030 |  Virginia Tech
1575  Jake Davis                =  +0.09      120  |   -1.08 2788 |   +1.17  443 |   -6.01 2176 |  Cal Poly
1576  Jaxson Terry              =  +0.09       67  |   +0.12 1543 |   -0.03 1715 |   -0.09 1604 |  Boston U.
1577  Bryson Lucas              =  +0.09      242  |   +1.45  392 |   -1.36 2999 |   -3.62 1951 |  FGCU
1578  Nolan Winter              =  +0.09      222  |   +0.16 1482 |   -0.08 1772 |   +4.10 1188 |  Wisconsin
1579  Bradyn Hubbard            =  +0.09      174  |   +1.19  542 |   -1.10 2849 |   -4.17 2008 |  Little Rock
1580  Daemon Ely                =  +0.09       92  |   -0.14 1838 |   +0.22 1383 |   -0.28 1622 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Isaiah Miranda            =  +0.08       83  |   -0.21 1924 |   +0.29 1278 |  -10.96 2594 |  Grambling
1582  Marcus Eaves              =  +0.08      127  |   +1.04  639 |   -0.96 2714 |   -7.34 2305 |  Southeast Mo. St.
1583  Ne'quan Brown             =  +0.08      171  |   +0.60 1015 |   -0.51 2292 |   -3.87 1979 |  Green Bay
1584  Nikola Janicic            =  +0.08      130  |   -0.37 2129 |   +0.45 1075 |   +1.51 1455 |  UT Martin
1585  Elhadji Diallo            =  +0.08      122  |   -1.33 2958 |   +1.41  315 |   +1.15 1488 |  UMass Lowell
1586  Ethan Sabec               =  +0.08       85  |   -0.38 2135 |   +0.46 1070 |   +0.93 1511 |  Princeton
1587  Hudson Franz              =  +0.08      281  |   -0.16 1857 |   +0.24 1362 |   -3.14 1906 |  Maine
1588  Kent Jackson              =  +0.07      265  |   -0.51 2264 |   +0.58  935 |   -6.48 2220 |  North Florida
1589  Andrew Ball               =  +0.07      141  |   +0.41 1208 |   -0.33 2093 |   +2.05 1401 |  Richmond
1590  Jerimiyah Smith           =  +0.07       92  |   +0.03 1642 |   +0.04 1615 |   +0.96 1504 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Quintero Barnett          =  +0.07      283  |   -0.44 2193 |   +0.51 1017 |   -1.48 1730 |  Middle Tenn.
1592  Tom House                 =  +0.07      266  |   +0.71  901 |   -0.64 2431 |   +4.65 1134 |  Furman
1593  Liam McChesney            =  +0.07      184  |   +0.39 1227 |   -0.32 2074 |   -4.99 2082 |  Manhattan
1594  Cameron Grant             =  +0.07      252  |   +0.97  698 |   -0.90 2666 |   -3.97 1987 |  UNC Greensboro
1595  Chase Konieczny           =  +0.07      260  |   +1.48  380 |   -1.41 3022 |   -3.51 1939 |  FGCU
1596  Larry Johnson             =  +0.07      145  |   +0.45 1157 |   -0.38 2149 |   +0.00 1597 |  McNeese
1597  Ryan Burbach              =  +0.07      131  |   -0.62 2375 |   +0.69  825 |   -0.84 1679 |  Cornell
1598  Tim Franks                =  +0.06      235  |   -0.08 1776 |   +0.14 1483 |   +0.80 1521 |  St. Thomas (MN)
1599  Bradey Henige             =  +0.06      225  |   +1.40  421 |   -1.34 2981 |   -0.35 1629 |  Fresno St.
1600  Latief Lorenzano-White    =  +0.06      236  |   -0.03 1721 |   +0.09 1555 |   -1.99 1789 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Wyatt DeGraaf             =  +0.06      106  |   +0.15 1493 |   -0.10 1795 |   -0.45 1641 |  Brown
1602  Jaion Pitt                =  +0.06      240  |   +0.02 1658 |   +0.04 1616 |   +2.91 1311 |  Pacific
1603  Jibbe Sicking             =  +0.05      167  |   -0.56 2315 |   +0.62  903 |   +0.76 1525 |  Kansas City
1604  Derrick Green             =  +0.05      149  |   -1.07 2777 |   +1.12  474 |   -5.39 2121 |  Coastal Carolina
1605  Matai Baptiste            =  +0.05      146  |   +0.28 1349 |   -0.23 1956 |   +1.31 1477 |  Boston U.
1606  Kalen Garry               =  +0.05       73  |   -0.69 2458 |   +0.75  765 |   +1.10 1491 |  South Dakota St.
1607  Douglas Langford          =  +0.05      165  |   +0.06 1611 |   -0.01 1679 |   +4.57 1141 |  Columbia
1608  Turk Brown                =  +0.05      185  |   +1.12  592 |   -1.07 2814 |   -4.51 2041 |  FGCU
1609  CJ Happy                  =  +0.05      117  |   -0.62 2372 |   +0.67  852 |   +0.99 1499 |  Princeton
1610  Elijah Hulsewe            =  +0.05       76  |   +0.31 1327 |   -0.26 2003 |   +7.85  897 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  BJ Ward                   =  +0.04      244  |   +0.25 1380 |   -0.21 1928 |   -1.40 1722 |  ETSU
1612  Saxton Simley             =  +0.04       95  |   +0.04 1634 |   +0.00 1661 |   +2.14 1394 |  N.C. A&T
1613  Kendyl Sanders            =  +0.04       77  |   +0.57 1041 |   -0.53 2304 |   +6.01 1032 |  Mississippi St.
1614  Jeremiah Jenkins          =  +0.04      341  |   -0.01 1700 |   +0.05 1597 |   -1.69 1761 |  Brown
1615  Levi Ball                 =  +0.04      187  |   -0.30 2040 |   +0.34 1223 |   +5.37 1082 |  Kennesaw St.
1616  Guillaume Grotzinger      =  +0.03      203  |   -0.22 1934 |   +0.25 1344 |   +1.56 1449 |  Loyola Chicago
1617  Louis Hutchinson          =  +0.03      125  |   -0.25 1970 |   +0.29 1293 |   -9.29 2467 |  West Ga.
1618  Chace Holley              =  +0.03      139  |   -0.31 2045 |   +0.34 1225 |   +5.54 1063 |  San Diego
1619  Ramel Bethea              =  +0.03       81  |   -0.53 2285 |   +0.56  963 |   -4.01 1993 |  The Citadel
1620  Edwin Daniel              =  +0.03       76  |   -0.79 2546 |   +0.82  705 |   +1.53 1453 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Dylan Bordon              =  +0.03      303  |   -0.34 2092 |   +0.37 1184 |   +3.02 1303 |  San Francisco
1622  Colin Hardrick            =  +0.03      171  |   +0.46 1151 |   -0.43 2205 |   +1.20 1485 |  NIU
1623  Alton Hamilton IV         =  +0.03      266  |   -0.45 2210 |   +0.48 1043 |  -11.01 2598 |  Eastern Wash.
1624  Mike Evbagharu            =  +0.03      142  |   +1.07  625 |   -1.04 2788 |  -10.12 2536 |  North Ala.
1625  Chudi Dioramma            =  +0.03      159  |   +0.10 1561 |   -0.07 1771 |   +2.49 1352 |  CSU Bakersfield
1626  Jayson Peterson           =  +0.02      134  |   -0.39 2144 |   +0.41 1141 |   +0.29 1566 |  UTSA
1627  Brock Felder              =  +0.02       87  |   +1.30  474 |   -1.28 2953 |   -9.02 2448 |  Weber St.
1628  Justin Houser             =  +0.02      161  |   -0.28 2010 |   +0.30 1266 |   -3.62 1952 |  FGCU
1629  Joshua Osayanrhion        =  +0.02       84  |   +0.44 1171 |   -0.42 2191 |   -6.53 2227 |  Queens (NC)
1630  Mier Panoam               =  +0.02      254  |   +0.58 1037 |   -0.56 2332 |   +0.05 1588 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Tiger Cuff                =  +0.02       82  |   -0.56 2311 |   +0.58  943 |   +1.88 1422 |  Hawaii
1632  Isaiah Manning            =  +0.02      158  |   -0.42 2173 |   +0.44 1097 |   -3.01 1889 |  Western Caro.
1633  Jasiah Cannady            =  +0.02      223  |   -0.68 2445 |   +0.70  813 |   +0.36 1561 |  UMass Lowell
1634  Denis Badalau             =  +0.01       85  |   -0.44 2194 |   +0.45 1078 |   +3.31 1269 |  Towson
1635  Jalen Langsy              =  +0.01      268  |   +0.55 1065 |   -0.54 2319 |   +0.04 1589 |  South Alabama
1636  Assane Diop               =  +0.01      214  |   +0.72  898 |   -0.70 2482 |   +1.68 1442 |  Kansas City
1637  Lazerek Houston           =  +0.01      270  |   +1.45  390 |   -1.44 3040 |   -3.40 1933 |  Washington St.
1638  Braelon Green             =  +0.01      222  |   -0.63 2387 |   +0.64  876 |   +1.44 1468 |  Eastern Mich.
1639  Shawn Simmons II          =  +0.01       83  |   +0.16 1491 |   -0.15 1866 |   +4.92 1114 |  Houston Christian
1640  Xander Pintelon           =  +0.01      151  |   -0.94 2683 |   +0.95  597 |   +3.97 1200 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Benjamin Thornbrue        =  +0.00      166  |   -0.45 2214 |   +0.45 1077 |   -4.12 2004 |  Bradley
1642  Takai Simpkins            =  +0.00      222  |   +0.87  790 |   -0.87 2646 |   -8.05 2364 |  Lipscomb
1643  Dillon Tingler            =  +0.00      161  |   -0.27 1992 |   +0.27 1312 |   -1.47 1728 |  Drexel
1644  Kennedy Okpara            =  -0.00       70  |   +0.36 1264 |   -0.36 2118 |   -2.20 1809 |  Lipscomb
1645  Danny Delgardo III        =  -0.00      169  |   -0.90 2637 |   +0.90  639 |   +2.36 1374 |  N.C. A&T
1646  Will Feagles              =  -0.00      106  |   +0.67  946 |   -0.67 2457 |   +2.87 1314 |  William & Mary
1647  Darius Washington III     =  -0.00      224  |   -0.63 2384 |   +0.63  890 |   -5.72 2154 |  Coastal Carolina
1648  TJ Crumble                =  -0.00       88  |   -0.81 2563 |   +0.81  715 |   +2.80 1323 |  North Texas
1649  Jonathan Moss             =  -0.00      128  |   -0.64 2402 |   +0.64  879 |   -1.58 1742 |  App State
1650  Ante Beljan               =  -0.00      131  |   +0.66  956 |   -0.66 2450 |   -1.75 1771 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Brenden Moss              =  -0.01       92  |   -0.19 1906 |   +0.19 1427 |   -2.76 1864 |  Kent St.
1652  EESHER.SINGH.SARAI        =  -0.01      126  |   +0.42 1191 |   -0.42 2195 |   -8.54 2406 |  Winthrop
1653  Sami Pissis               =  -0.01      212  |   +0.36 1256 |   -0.37 2138 |   +0.84 1517 |  Alabama A&M
1654  Chris Uwayo Jr            =  -0.01      100  |   -0.37 2130 |   +0.36 1200 |   -0.77 1671 |  UTRGV
1655  Terry Coner Jr.           =  -0.01      282  |   +0.34 1289 |   -0.35 2109 |   -1.47 1727 |  California Baptist
1656  Cole Crissman             =  -0.01       88  |   -0.92 2663 |   +0.91  628 |   -1.85 1780 |  Ga. Southern
1657  David Wilson              =  -0.01      149  |   +0.09 1572 |   -0.11 1811 |   -7.13 2289 |  SIUE
1658  Bryce Quinet              =  -0.01      256  |   +0.56 1058 |   -0.57 2354 |   -1.67 1759 |  Evansville
1659  Cameron Jackson           =  -0.02      157  |   +1.19  546 |   -1.20 2901 |   -1.79 1775 |  Radford
1660  Davian Williams           =  -0.02      135  |   -0.03 1720 |   +0.02 1643 |  -15.07 2846 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Christopher Parker        =  -0.02      108  |   -1.28 2928 |   +1.26  386 |   -6.22 2192 |  South Carolina St.
1662  Eli Sancomb               =  -0.02      258  |   +0.71  904 |   -0.73 2504 |   +0.38 1558 |  Liberty
1663  Harry Bates               =  -0.02      138  |   -1.14 2826 |   +1.12  475 |   -6.27 2199 |  Denver
1664  Cam'Ron Fletcher          =  -0.02      185  |   -1.03 2753 |   +1.01  558 |  +11.93  597 |  High Point
1665  Ryan Kalambay             =  -0.02      116  |   -0.85 2591 |   +0.83  701 |   +3.46 1256 |  St. Bonaventure
1666  Diego Trejo-Delgado       =  -0.02       88  |   -0.04 1730 |   +0.02 1646 |   -6.02 2178 |  Idaho
1667  Will Lovings-Watts        =  -0.02      255  |   +0.89  777 |   -0.91 2676 |   -8.52 2402 |  Chicago St.
1668  Zsombor Maronka           =  -0.02      119  |   +1.06  632 |   -1.08 2830 |  +11.05  656 |  St. John's (NY)
1669  Carter Bjerke             =  -0.02      278  |   +0.33 1300 |   -0.36 2115 |   +1.61 1446 |  St. Thomas (MN)
1670  Kai Rogers                =  -0.02      147  |   -0.50 2259 |   +0.47 1052 |   +1.58 1447 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Beau Billingsley          =  -0.02       70  |   -0.71 2475 |   +0.69  824 |  -10.83 2581 |  A&M-Corpus Christi
1672  Bryson Wilson             =  -0.02      124  |   -0.46 2225 |   +0.44 1095 |   -5.85 2163 |  Saint Peter's
1673  Jaden Jackson             =  -0.02      317  |   +0.73  890 |   -0.75 2535 |   +2.52 1346 |  Georgia St.
1674  Jayden Johnson            =  -0.03       68  |   +0.70  905 |   -0.73 2511 |   +0.71 1529 |  Bowling Green
1675  Caden Symons              =  -0.03      195  |   +0.18 1462 |   -0.21 1927 |   -1.61 1751 |  Evansville
1676  Micah Smith               =  -0.03      153  |   -0.19 1898 |   +0.16 1463 |   -5.25 2105 |  West Ga.
1677  Isaiah Walter             =  -0.03      227  |   +0.21 1427 |   -0.24 1968 |   -0.40 1632 |  UMass Lowell
1678  Tayeshaun Smith           =  -0.03      122  |   -0.60 2356 |   +0.57  949 |   -4.18 2011 |  Western Caro.
1679  Mister Dean               =  -0.03       78  |   -0.19 1902 |   +0.16 1466 |   -1.58 1743 |  UCF
1680  Myles Mayfield            =  -0.03      261  |   +0.27 1359 |   -0.30 2054 |   -5.19 2100 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Joe Sayler                =  -0.04      229  |   +0.23 1402 |   -0.26 2006 |   +2.64 1335 |  South Dakota St.
1682  Carlos Varela             =  -0.04      193  |   -0.41 2161 |   +0.37 1187 |   -8.31 2384 |  UMBC
1683  Luka Toews                =  -0.04      203  |   -0.42 2178 |   +0.39 1170 |   +4.47 1158 |  Furman
1684  Rahmir Barno              =  -0.04      170  |   +0.82  825 |   -0.85 2630 |   -2.00 1791 |  UC San Diego
1685  Mohamed Sankhe            =  -0.04       98  |   -0.83 2580 |   +0.79  726 |   -4.47 2038 |  Washington St.
1686  Justin McBride            =  -0.04       93  |   +0.19 1440 |   -0.23 1957 |   +2.40 1364 |  Kentucky
1687  Adrian Shackleton         =  -0.04      182  |   -0.28 2009 |   +0.24 1352 |   -3.49 1938 |  Tarleton St.
1688  Elijah Gertrude           =  -0.04      181  |   -0.01 1701 |   -0.03 1709 |  +10.49  705 |  Virginia
1689  TJ Robinson               =  -0.04      194  |   -0.12 1818 |   +0.08 1577 |   -1.20 1703 |  Longwood
1690  Sasa Ciani                =  -0.04      110  |   -0.13 1831 |   +0.09 1564 |   -7.95 2360 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Misha Bednostin           =  -0.04       98  |   -0.57 2322 |   +0.53  997 |   -4.91 2075 |  Lafayette
1692  Michelangelo Oberti       =  -0.05      208  |   +0.87  791 |   -0.92 2681 |   +0.19 1576 |  Boston U.
1693  Julen Iturbe              =  -0.05      268  |   +0.04 1635 |   -0.09 1790 |   -2.08 1801 |  American
1694  AT Manyuon                =  -0.06      136  |   -0.77 2528 |   +0.71  802 |  -13.83 2786 |  Jackson St.
1695  Trey Harris III           =  -0.06      154  |   +0.16 1492 |   -0.21 1934 |   -3.39 1930 |  Tarleton St.
1696  Jarred Hall               =  -0.06      135  |   +0.64  966 |   -0.70 2481 |   -1.46 1726 |  Middle Tenn.
1697  Kaden Cooper              =  -0.06      158  |   +0.26 1375 |   -0.32 2073 |   +4.30 1172 |  East Carolina
1698  Devin Brown               =  -0.06       90  |   -0.66 2417 |   +0.59  927 |   -0.43 1638 |  Alabama A&M
1699  EJ Walker                 =  -0.06      132  |   -0.10 1787 |   +0.03 1631 |   -2.42 1830 |  Western Ky.
1700  Roger Fabrega Urpina      =  -0.06      260  |   +0.80  833 |   -0.87 2642 |   +0.60 1537 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Damarion Winston          =  -0.06       77  |   -1.55 3072 |   +1.49  272 |  -11.66 2650 |  A&M-Corpus Christi
1702  Uriah Tenette             =  -0.07      204  |   +0.14 1507 |   -0.20 1926 |   +5.92 1035 |  New Mexico
1703  Connor Teasley            =  -0.07       96  |   +0.03 1644 |   -0.10 1793 |  -13.25 2746 |  Bethune-Cookman
1704  James Brown               =  -0.07      226  |   +0.27 1353 |   -0.34 2098 |   +0.07 1584 |  Howard
1705  Ashton Reynolds           =  -0.07      141  |   -0.24 1958 |   +0.17 1448 |   -6.98 2275 |  Central Conn. St.
1706  James O'Donnell           =  -0.07      100  |   -0.19 1892 |   +0.12 1517 |   -1.99 1790 |  Portland
1707  Alex Egbuonu              =  -0.07       88  |   +0.10 1560 |   -0.17 1887 |  +10.81  672 |  Marquette
1708  Julian Bowie              =  -0.07      169  |   +1.20  534 |   -1.27 2948 |   +2.43 1360 |  Boise St.
1709  Jadis Jones               =  -0.08      119  |   -0.27 1988 |   +0.19 1421 |   +8.15  873 |  Southern California
1710  Dontae Russo-Nance        =  -0.08      122  |   -0.69 2455 |   +0.61  909 |   +3.97 1199 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Shaun Wysocki             =  -0.08      250  |   -0.31 2052 |   +0.23 1363 |   -6.72 2248 |  Denver
1712  AJ Casey                  =  -0.08      106  |   -0.07 1767 |   -0.01 1689 |   +0.86 1514 |  Evansville
1713  Cameron Elwer             =  -0.08      191  |   +0.93  744 |   -1.01 2764 |   +4.54 1146 |  Furman
1714  Eoin Dillon               =  -0.08      141  |   -0.43 2182 |   +0.35 1217 |   -2.55 1847 |  Belmont
1715  Demar Burton              =  -0.08      123  |   +0.61 1003 |   -0.69 2469 |  -18.92 3025 |  Eastern Ill.
1716  Caden Bell                =  -0.08      187  |   +0.19 1446 |   -0.27 2020 |   -3.58 1948 |  UTRGV
1717  Jaret Valencia            =  -0.09       71  |   -0.46 2222 |   +0.37 1188 |   +2.81 1319 |  Wichita St.
1718  Liutauras Lelevicius      =  -0.09      257  |   +0.26 1373 |   -0.35 2106 |   +3.13 1291 |  Clemson
1719  Caleb Hollenbeck          =  -0.10      198  |   +1.17  557 |   -1.27 2951 |   +3.85 1209 |  Tennessee Tech
1720  Jose Roberto Tanchyn      =  -0.10      151  |   -0.18 1881 |   +0.08 1576 |   +4.76 1125 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Deywilk Tavarez           =  -0.10       94  |   +0.78  843 |   -0.89 2660 |   -5.56 2136 |  Hofstra
1722  Dallis Dillard            =  -0.10      142  |   +0.30 1330 |   -0.41 2181 |   -3.35 1926 |  Temple
1723  Tyler Kropp               =  -0.10      167  |   -0.94 2673 |   +0.83  699 |   -4.29 2019 |  Washington St.
1724  Baye Fall                 =  -0.10       90  |   -0.54 2291 |   +0.44 1102 |   -2.62 1852 |  Fresno St.
1725  Kaleb Glenn               =  -0.11      128  |   -0.72 2487 |   +0.62  904 |   +8.76  830 |  Michigan St.
1726  Maximo Adams              =  -0.11      216  |   -1.02 2745 |   +0.92  619 |   +4.26 1177 |  North Carolina
1727  Michael Walz              =  -0.11      185  |   -0.39 2148 |   +0.28 1302 |   +4.18 1181 |  Charlotte
1728  Jaylen Thompson           =  -0.11      156  |   -0.83 2576 |   +0.72  795 |   +1.54 1451 |  Pacific
1729  Jonathan Sanderson        =  -0.11      155  |   +0.31 1324 |   -0.43 2196 |   +4.09 1189 |  Notre Dame
1730  Jake DiMichele            =  -0.11      112  |   +0.26 1367 |   -0.38 2147 |   +2.11 1397 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Jack Medalie              =  -0.11      102  |   -0.54 2294 |   +0.43 1120 |   -9.78 2508 |  Stonehill
1732  Collin O'Connor           =  -0.11      123  |   +0.13 1523 |   -0.25 1979 |   +1.71 1436 |  Stony Brook
1733  Alec Anigbata             =  -0.12      229  |   -1.22 2886 |   +1.11  483 |   +1.36 1472 |  Utah
1734  Jaquan Womack             =  -0.12      263  |   +0.34 1292 |   -0.46 2232 |   +3.39 1260 |  Towson
1735  Gioacchino Panzini        =  -0.12      100  |   -0.61 2361 |   +0.49 1029 |   -0.80 1678 |  Cornell
1736  Chuck Love III            =  -0.12      171  |   -0.32 2066 |   +0.20 1404 |   -7.24 2297 |  Austin Peay
1737  Nate Malosa               =  -0.12      176  |   -1.30 2940 |   +1.18  435 |  -13.44 2759 |  Milwaukee
1738  Riley Massey              =  -0.12      307  |   +0.65  959 |   -0.78 2558 |   -4.38 2026 |  North Dakota St.
1739  Quentin Heady             =  -0.12      132  |   +1.10  604 |   -1.22 2920 |   -9.91 2524 |  Bethune-Cookman
1740  Mert Kocagozoglu          =  -0.12      117  |   +0.89  773 |   -1.01 2772 |   -8.74 2425 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Tahlan Pettway            =  -0.12      302  |   +1.58  329 |   -1.70 3138 |   +4.89 1116 |  UNCW
1742  Papa Amadou Kante         =  -0.13      145  |   +0.20 1437 |   -0.32 2081 |   -4.87 2072 |  Little Rock
1743  Aiden Disu                =  -0.13      234  |   -0.76 2522 |   +0.63  884 |   +0.35 1562 |  Iona
1744  Bryce Ford                =  -0.13      113  |   +0.94  725 |   -1.07 2815 |   +8.39  855 |  Arizona St.
1745  Dace Pleasant             =  -0.13      125  |   -1.17 2856 |   +1.05  525 |   -6.01 2177 |  Omaha
1746  Louis OKeefe              =  -0.13      119  |   -1.29 2931 |   +1.16  449 |   -1.23 1708 |  Princeton
1747  Ousseynou Sambe           =  -0.13      112  |   -0.36 2115 |   +0.23 1370 |   -1.59 1746 |  UT Martin
1748  RJ Nance                  =  -0.13      177  |   -1.02 2739 |   +0.89  643 |   -4.08 1999 |  Portland
1749  Sawyer Dotson             =  -0.13      120  |   -0.53 2281 |   +0.40 1160 |  -11.04 2602 |  Lipscomb
1750  Freddie Dilione V         =  -0.13      178  |   -1.95 3198 |   +1.82  145 |   +6.30 1003 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Jackson Crawford          =  -0.13      255  |   +0.56 1062 |   -0.69 2465 |   -0.94 1687 |  Charleston So.
1752  Kordrick Turner           =  -0.13      154  |   -0.43 2186 |   +0.30 1264 |   -6.50 2224 |  Northwestern St.
1753  Jonathan Griman           =  -0.13       79  |   -0.31 2044 |   +0.18 1444 |   +0.00 1598 |  Arizona St.
1754  KK Robinson               =  -0.13       96  |   -0.18 1883 |   +0.05 1599 |   -5.86 2167 |  New Mexico St.
1755  Youssouf Traore           =  -0.13      167  |   +0.92  747 |   -1.06 2806 |   +4.80 1121 |  UTEP
1756  Grant Best                =  -0.14      284  |   -0.33 2073 |   +0.19 1417 |   -1.60 1748 |  Air Force
1757  Kelvin Amoako             =  -0.14      176  |   -0.12 1820 |   -0.02 1702 |   -4.15 2007 |  Youngstown St.
1758  Alliou Fall               =  -0.14      143  |   -1.35 2968 |   +1.21  420 |   -0.22 1614 |  Iona
1759  Jasiah Jervis             =  -0.14      219  |   -0.71 2471 |   +0.57  954 |   +9.12  805 |  Michigan St.
1760  Jacob Meyer               =  -0.14      310  |   -0.07 1770 |   -0.07 1766 |   +2.32 1378 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Abdou Toure               =  -0.14       97  |   -0.02 1705 |   -0.12 1834 |  +10.05  739 |  Arkansas
1762  Bryce Ruglass Dortch      =  -0.15      112  |   -0.43 2180 |   +0.28 1298 |   +5.52 1066 |  Notre Dame
1763  Alex Dupre                =  -0.15       69  |   -0.27 2001 |   +0.13 1503 |   +0.50 1544 |  Utah Tech
1764  Mikey Williams            =  -0.15       98  |   -1.40 3003 |   +1.26  395 |   -7.60 2331 |  Sacramento St.
1765  Isaiah Abraham            =  -0.15      210  |   +0.41 1195 |   -0.56 2341 |   -2.54 1846 |  Kansas St.
1766  Amir Danforth             =  -0.15       74  |   +1.19  541 |   -1.34 2979 |   -4.83 2066 |  North Dakota St.
1767  Ogbe Uagboe               =  -0.15      151  |   -0.24 1956 |   +0.09 1560 |   -5.25 2103 |  Cleveland St.
1768  Elías Pálsson             =  -0.15       82  |   +0.18 1468 |   -0.33 2086 |  -11.02 2599 |  Detroit Mercy
1769  Roddie Anderson III       =  -0.15      220  |   -0.15 1849 |   +0.00 1667 |   +5.79 1047 |  Seton Hall
1770  Francis Chukwudebelu      =  -0.15       86  |   -0.45 2217 |   +0.30 1268 |   +1.90 1416 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  JJ Gray                   =  -0.16      151  |   +0.46 1152 |   -0.61 2400 |   -6.66 2242 |  Long Beach St.
1772  McCaden Adams             =  -0.16      272  |   +0.53 1085 |   -0.69 2466 |   -4.43 2034 |  Long Beach St.
1773  Tyler Rolison             =  -0.16      283  |   +0.38 1241 |   -0.54 2311 |  -10.84 2583 |  Southeastern La.
1774  Christian Nitu            =  -0.16       89  |   +0.16 1490 |   -0.32 2070 |   +0.05 1587 |  McNeese
1775  Eric Acker                =  -0.16      300  |   -0.17 1876 |   +0.01 1649 |   -5.88 2170 |  Northern Ky.
1776  Caleb Smith               =  -0.16       74  |   +0.09 1571 |   -0.25 1997 |   -3.29 1921 |  CSUN
1777  Tristan Gross             =  -0.16      263  |   -0.58 2327 |   +0.42 1133 |   -3.65 1955 |  Radford
1778  Jordan Clark              =  -0.17      176  |   -0.70 2466 |   +0.54  991 |   -8.42 2394 |  Montana
1779  Dezdrick Lindsay          =  -0.17      155  |   +0.19 1450 |   -0.35 2110 |   -5.56 2137 |  Kansas St.
1780  Mike Broxton jr           =  -0.17       99  |   +0.42 1187 |   -0.59 2372 |   -1.76 1773 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Holden Pierre-Louis       =  -0.17       75  |   -0.82 2574 |   +0.65  864 |   -7.49 2320 |  Quinnipiac
1782  Aliou Maiga               =  -0.17      102  |   +0.26 1370 |   -0.43 2209 |   +5.03 1107 |  Arkansas St.
1783  Cade Kelderman            =  -0.17      321  |   +0.11 1554 |   -0.28 2026 |   -2.50 1839 |  South Dakota
1784  Makuei Riek               =  -0.17      181  |   -0.87 2608 |   +0.69  822 |   -0.64 1660 |  Evansville
1785  George Natsvlishvili      =  -0.17      151  |   +0.44 1172 |   -0.61 2391 |   -3.18 1910 |  Winthrop
1786  Vernon Collins Jr.        =  -0.18       98  |   -0.72 2481 |   +0.54  986 |   -5.71 2153 |  UNC Greensboro
1787  Max Alexander             =  -0.18      211  |   +0.62  998 |   -0.80 2576 |   +2.03 1403 |  Houston Christian
1788  Jamal Sumlin              =  -0.18      180  |   +0.43 1174 |   -0.61 2401 |   -3.19 1912 |  Kent St.
1789  Gabriel Ferreira          =  -0.18      131  |   -1.21 2885 |   +1.03  546 |   -6.19 2189 |  Radford
1790  Amaree Abram              =  -0.19      246  |   -0.97 2703 |   +0.78  744 |   -2.42 1831 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Colton Watson             =  -0.19       91  |   -0.34 2093 |   +0.15 1472 |   -3.52 1940 |  Lehigh
1792  Matt Bewley               =  -0.19       67  |   -0.43 2188 |   +0.25 1349 |  -12.54 2700 |  LIU
1793  Marshal Destremau         =  -0.19       80  |   -1.03 2752 |   +0.84  693 |   -8.76 2426 |  West Ga.
1794  Trashaun Combs-Pierce     =  -0.19       87  |   -0.45 2204 |   +0.26 1330 |   -6.44 2213 |  Louisiana Tech
1795  DeShawn Gory              =  -0.19      250  |   +0.05 1620 |   -0.24 1965 |  +12.62  547 |  Oregon St.
1796  RJ.YOUNG                  =  -0.19       70  |   -0.40 2157 |   +0.21 1394 |   -9.18 2461 |  Central Ark.
1797  Ndewedo Newbury           =  -0.19      163  |   -0.98 2712 |   +0.79  737 |   +4.12 1186 |  San Francisco
1798  Mikhail Dulkay            =  -0.19      137  |   -0.86 2605 |   +0.67  843 |   -7.77 2344 |  Louisiana
1799  Nemanja Popovic           =  -0.19       70  |   -1.24 2897 |   +1.05  524 |   +4.81 1119 |  Memphis
1800  Sash Gavalyugov           =  -0.19      228  |   +0.50 1106 |   -0.70 2475 |   +4.30 1174 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Frederik Erichsen         =  -0.19      246  |   -0.85 2592 |   +0.66  858 |   -3.74 1972 |  Radford
1802  Dwayne Aristode           =  -0.20      121  |   +0.78  845 |   -0.98 2745 |   -2.30 1819 |  Oregon
1803  Jaden Slaughter           =  -0.20      175  |   +0.46 1149 |   -0.66 2448 |   -3.52 1942 |  Sacred Heart
1804  Michael Parrotta          =  -0.20      113  |   -0.44 2189 |   +0.24 1361 |   -3.16 1909 |  Quinnipiac
1805  Heri Bukinga              =  -0.20       75  |   -0.67 2429 |   +0.47 1056 |   -9.10 2456 |  Omaha
1806  Dimitri Clerc             =  -0.20       74  |   -0.27 1986 |   +0.06 1587 |   -0.59 1657 |  Massachusetts
1807  Mason Jones               =  -0.21      217  |   -1.28 2927 |   +1.07  499 |   -6.30 2201 |  Ball St.
1808  Ty Robinson               =  -0.21      179  |   -0.33 2080 |   +0.13 1506 |   -9.18 2462 |  Central Ark.
1809  Bryson Bahl               =  -0.21       68  |   +0.34 1293 |   -0.55 2323 |   -2.86 1875 |  Drake
1810  Marvin McGhee IV          =  -0.21      139  |   +0.80  837 |   -1.01 2766 |   +7.34  933 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Tey Barbour               =  -0.21      264  |   +0.27 1363 |   -0.48 2251 |   -7.78 2346 |  Harvard
1812  Curtis Stinson Jr.        =  -0.21      235  |   -1.17 2852 |   +0.95  590 |   -7.85 2351 |  Cleveland St.
1813  Jonas Nichols             =  -0.22       83  |   +0.78  842 |   -1.00 2760 |   +1.10 1489 |  Houston Christian
1814  Anthony Ruffolo           =  -0.22      301  |   +0.25 1378 |   -0.47 2241 |   -0.48 1644 |  Charleston So.
1815  Zamoku Weluche-Ume        =  -0.22       88  |   -0.34 2095 |   +0.13 1508 |   +0.42 1553 |  Old Dominion
1816  Jaylen Colon              =  -0.22      294  |   +0.25 1376 |   -0.47 2242 |   -2.28 1818 |  App State
1817  Justin Bolis              =  -0.22      216  |   +0.48 1133 |   -0.70 2476 |   -6.29 2200 |  Omaha
1818  Javion Guy-King           =  -0.22      127  |   -0.72 2480 |   +0.49 1027 |   -2.85 1873 |  Ball St.
1819  BJ Omot                   =  -0.22      175  |   -0.40 2158 |   +0.18 1436 |   -3.45 1935 |  CSUN
1820  RJ Greer                  =  -0.23      140  |   +0.66  950 |   -0.89 2659 |   -3.73 1971 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Fabian Flores             =  -0.23      144  |   -1.30 2935 |   +1.07  503 |   +7.49  925 |  DePaul
1822  David Thomas              =  -0.23      265  |   +0.68  935 |   -0.91 2673 |   +2.38 1370 |  Georgia St.
1823  Ruey Ruey                 =  -0.23      250  |   -0.27 1989 |   +0.04 1620 |   -2.53 1844 |  Niagara
1824  Noah Williams             =  -0.23      158  |   -1.37 2976 |   +1.14  467 |   -4.57 2045 |  Bradley
1825  Sebastian Akins           =  -0.23      197  |   -0.27 1998 |   +0.04 1613 |   -4.02 1994 |  Washington St.
1826  Truman Claytor IV         =  -0.23      343  |   -0.74 2501 |   +0.50 1020 |   -2.04 1794 |  Ga. Southern
1827  Colt Langdon              =  -0.24      106  |   +0.03 1640 |   -0.27 2010 |   +1.90 1418 |  Marshall
1828  DJ Sandi                  =  -0.24       96  |   -0.98 2714 |   +0.74  770 |   -4.60 2048 |  American
1829  Kareem Watson             =  -0.24      152  |   -0.45 2205 |   +0.21 1401 |  -19.00 3028 |  Wagner
1830  Youssouf Singare          =  -0.24      145  |   -1.18 2864 |   +0.95  599 |  -21.18 3095 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  KC Ibekwe                 =  -0.24      149  |   -0.94 2675 |   +0.70  814 |   -4.03 1995 |  Portland St.
1832  Michael Montano           =  -0.24       76  |   -0.38 2141 |   +0.14 1487 |   -7.92 2358 |  Southern Miss.
1833  Jinup Dobuol              =  -0.24       98  |   -1.30 2942 |   +1.06  515 |  -12.71 2714 |  Monmouth
1834  Yohann Sissoko            =  -0.24       74  |   -0.72 2483 |   +0.48 1047 |   -5.40 2123 |  Long Beach St.
1835  Marvin Christie III       =  -0.24       82  |   -0.86 2604 |   +0.62  901 |   -5.88 2169 |  Jacksonville St.
1836  Demetrius Lilley          =  -0.24      239  |   +0.21 1426 |   -0.45 2227 |   -0.78 1674 |  Binghamton
1837  Saliou Niang              =  -0.24      232  |   +0.16 1484 |   -0.40 2178 |  +11.66  619 |  LSU
1838  Madison Durr              =  -0.24      231  |   -0.22 1936 |   -0.02 1705 |  -11.95 2672 |  Monmouth
1839  Babacar Faye              =  -0.24       70  |   -0.68 2441 |   +0.44 1101 |   +1.05 1497 |  Utah
1840  Aleks Szymczyk            =  -0.25       76  |   -0.34 2085 |   +0.09 1556 |   -1.04 1694 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  David Terrell Jr.         =  -0.25      203  |   -0.19 1891 |   -0.06 1758 |   +6.21 1018 |  SMU
1842  Carl Thompson III         =  -0.25      139  |   +0.31 1321 |   -0.56 2339 |   -0.41 1634 |  Purdue Fort Wayne
1843  Chris Mubiru              =  -0.25      192  |   +0.62  987 |   -0.87 2647 |   +2.03 1402 |  Houston Christian
1844  LJ Wells                  =  -0.25       92  |   +0.08 1584 |   -0.33 2088 |   +1.99 1406 |  Louisville
1845  Keegan Harvey             =  -0.25      260  |   -1.39 2995 |   +1.14  464 |   -3.37 1928 |  Bryant
1846  Oskar Stumer              =  -0.25      196  |   -0.38 2136 |   +0.13 1498 |   -7.16 2292 |  Denver
1847  Pape N'Diaye              =  -0.25      106  |   -1.04 2759 |   +0.79  727 |   -5.74 2158 |  Kansas St.
1848  Amir Taylor               =  -0.25      197  |   -0.36 2110 |   +0.11 1528 |   +2.42 1362 |  Kennesaw St.
1849  Cale Barclay              =  -0.25      150  |   +0.34 1294 |   -0.59 2373 |  -12.37 2688 |  Southern Utah
1850  Krystian Lewis            =  -0.25      348  |   +0.18 1459 |   -0.44 2214 |   -0.52 1649 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Julian Adigun             =  -0.25       92  |   -0.18 1882 |   -0.08 1773 |  -10.51 2561 |  Harvard
1852  Kedrick Curtis            =  -0.26      230  |   +1.89  206 |   -2.15 3236 |   -3.19 1914 |  Sacred Heart
1853  Yoav Vitlem               =  -0.26      282  |   -1.24 2901 |   +0.99  571 |   +2.26 1383 |  San Francisco
1854  Noah Pagotto              =  -0.26      284  |   -0.33 2069 |   +0.07 1583 |   -4.94 2080 |  Northern Ky.
1855  Maksim Brnovic            =  -0.26      135  |   +0.37 1255 |   -0.62 2411 |   +6.93  956 |  Arizona
1856  Andy Sigiscar             =  -0.26      147  |   -0.51 2267 |   +0.25 1346 |   +1.64 1444 |  LMU (CA)
1857  Almar Atlason             =  -0.26      194  |   +0.25 1377 |   -0.52 2294 |   +4.67 1133 |  Miami (OH)
1858  Nick Petronio             =  -0.26      258  |   -0.13 1835 |   -0.13 1838 |   +0.46 1547 |  Delaware
1859  Mikhail Pocknett          =  -0.26      184  |   -0.16 1859 |   -0.10 1806 |  -12.44 2695 |  Gardner-Webb
1860  Osmar Garcia-Araujo       =  -0.26      114  |   -0.31 2043 |   +0.04 1610 |   -3.39 1931 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Jackson Paveletzke        =  -0.26      268  |   +0.30 1332 |   -0.56 2343 |   +2.69 1331 |  Ohio
1862  Dean Hogans               =  -0.26      110  |   -0.04 1731 |   -0.22 1948 |   -3.65 1956 |  American
1863  Mouhamed Sow              =  -0.27       69  |   -0.26 1983 |   -0.00 1677 |   +5.38 1081 |  Rhode Island
1864  Axton Perry               =  -0.27      116  |   +0.85  800 |   -1.12 2857 |   -8.12 2370 |  Southeast Mo. St.
1865  Drew Steffe               =  -0.27      241  |   +0.14 1514 |   -0.40 2179 |   -7.40 2311 |  Buffalo
1866  Sammie Yeanay             =  -0.27      181  |   -0.67 2431 |   +0.41 1146 |   +3.71 1220 |  California
1867  Stef van Bussel           =  -0.27      186  |   +0.02 1661 |   -0.28 2029 |   -2.68 1855 |  South Dakota
1868  Myles Walker              =  -0.27       96  |   -0.24 1954 |   -0.03 1719 |   +0.02 1591 |  Nevada
1869  Brice Dessert             =  -0.27      162  |   -0.21 1922 |   -0.06 1754 |  +10.48  706 |  LSU
1870  Jack Daugherty            =  -0.27       84  |   -0.30 2036 |   +0.03 1632 |   -2.06 1799 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Samuel Nosakhare          =  -0.27      191  |   +0.06 1609 |   -0.33 2085 |  -11.41 2628 |  Gardner-Webb
1872  Kaden Tate                =  -0.27      173  |   -1.77 3146 |   +1.50  265 |   -6.23 2194 |  North Dakota St.
1873  Alec Squires              =  -0.27      129  |   +0.04 1627 |   -0.32 2071 |   +2.03 1404 |  South Dakota St.
1874  Clen David Jacob Moore    =  -0.27      126  |   +0.48 1134 |   -0.75 2534 |   -3.92 1983 |  Merrimack
1875  Kheni Briggs              =  -0.27       76  |   -0.37 2131 |   +0.10 1543 |   -4.75 2063 |  New Haven
1876  Jovan Jester Jr.          =  -0.28      176  |   +0.24 1387 |   -0.52 2296 |   -2.57 1848 |  UC Irvine
1877  Nick Jefferson            =  -0.28      219  |   +0.10 1564 |   -0.38 2148 |   -6.87 2263 |  Hofstra
1878  Samson Reilly             =  -0.28      201  |   +2.01  170 |   -2.29 3252 |   -4.49 2039 |  Sacred Heart
1879  Drew Harris               =  -0.28      199  |   -0.12 1824 |   -0.16 1873 |   -1.13 1700 |  Howard
1880  Jack Karasinski           =  -0.28      196  |   +0.19 1455 |   -0.46 2236 |   -2.92 1885 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Isaiah Buckley            =  -0.28       74  |   -0.85 2594 |   +0.57  947 |   -9.80 2514 |  N.C. Central
1882  Ronald Jessamy            =  -0.28      113  |   -0.42 2177 |   +0.14 1484 |  +10.99  661 |  Texas St.
1883  Carson Johnson            =  -0.28      277  |   -0.86 2603 |   +0.58  936 |   -6.77 2253 |  Denver
1884  Mynor Strong              =  -0.28      319  |   -0.53 2282 |   +0.25 1348 |   -3.10 1900 |  Toledo
1885  Kosy Akametu              =  -0.28      111  |   -0.56 2308 |   +0.27 1308 |   -6.14 2188 |  Iona
1886  Ryder Bradley             =  -0.28      275  |   +0.49 1124 |   -0.77 2545 |  -14.37 2819 |  Oakland
1887  KaiMani Murdock           =  -0.28      125  |   -1.16 2840 |   +0.87  660 |   -4.70 2055 |  Lafayette
1888  Hudson Ward               =  -0.29      164  |   +0.66  951 |   -0.94 2705 |   -5.60 2143 |  Idaho
1889  Shareef Jackson           =  -0.29      226  |   -0.33 2076 |   +0.05 1605 |   -2.89 1881 |  Lafayette
1890  Mikehi Williams           =  -0.29      161  |   +0.32 1314 |   -0.61 2394 |   -1.30 1714 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Jase Butler               =  -0.29      316  |   +0.85  801 |   -1.14 2870 |   -1.38 1718 |  Colorado St.
1892  Stephen Williams          =  -0.29      218  |   +0.92  753 |   -1.21 2912 |   -0.34 1628 |  South Alabama
1893  Jordan Pickett            =  -0.29      229  |   -0.49 2257 |   +0.20 1411 |   -7.65 2336 |  SIUE
1894  Oliver Spence             =  -0.29       88  |   +0.01 1664 |   -0.30 2057 |   -5.36 2117 |  Morgan St.
1895  Fallou Diagne             =  -0.29       77  |   +0.37 1253 |   -0.66 2452 |   -5.16 2098 |  Southern Miss.
1896  Amari McCottry            =  -0.29      252  |   -1.42 3007 |   +1.12  476 |   +3.01 1305 |  Saint Louis
1897  Rashaad Williams          =  -0.30      171  |   -0.30 2032 |   -0.00 1670 |   -0.71 1666 |  Ga. Southern
1898  Jaylen Washington         =  -0.30      204  |   -0.60 2347 |   +0.30 1269 |   +2.54 1342 |  Western Mich.
1899  KJ Martin Jr.             =  -0.30      180  |   +0.64  975 |   -0.93 2696 |   +1.75 1432 |  San Jose St.
1900  Miguel Allen              =  -0.30       72  |   -0.24 1960 |   -0.06 1752 |   -0.85 1683 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Lucas Toukam              =  -0.30      213  |   -0.31 2055 |   +0.01 1648 |  -10.55 2565 |  Northern Ariz.
1902  Quinn Gibson              =  -0.30      187  |   +1.00  678 |   -1.30 2966 |   +0.19 1577 |  Cornell
1903  LoLo Rudolph              =  -0.31       94  |   -0.06 1753 |   -0.25 1981 |   -7.80 2347 |  Montana
1904  Stevie Elam               =  -0.31      183  |   +0.34 1298 |   -0.64 2432 |   +4.16 1182 |  Miami (OH)
1905  Eternity Eguagie          =  -0.32      198  |   +0.50 1116 |   -0.82 2596 |   -0.12 1605 |  Rice
1906  Jaelyn Lee                =  -0.32      108  |   -0.21 1929 |   -0.11 1814 |  -20.39 3064 |  Prairie View
1907  Jaren Curtis              =  -0.32       83  |   +0.20 1439 |   -0.52 2297 |  -19.69 3038 |  Wagner
1908  Alessandro Perotti        =  -0.32      136  |   -0.98 2709 |   +0.65  865 |   -4.97 2081 |  USC Upstate
1909  Luka Skoric               =  -0.32      123  |   -0.61 2364 |   +0.29 1288 |   +5.52 1065 |  San Diego St.
1910  Deng Deng                 =  -0.32       86  |   -0.58 2324 |   +0.25 1340 |   -1.42 1723 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Baboucarr Njie            =  -0.32      137  |   -0.78 2537 |   +0.46 1074 |   -1.82 1776 |  Temple
1912  Josiah Dotzler            =  -0.32      268  |   +0.27 1362 |   -0.59 2375 |   -2.20 1808 |  South Dakota
1913  Zach Howell               =  -0.33      254  |   +0.77  861 |   -1.09 2840 |   +1.49 1460 |  Bowling Green
1914  Cole McCormick            =  -0.33      159  |   -0.19 1895 |   -0.14 1851 |   -9.68 2500 |  Central Ark.
1915  Jeremy Lorenz             =  -0.33      287  |   +0.70  916 |   -1.02 2778 |   +0.51 1543 |  St. Thomas (MN)
1916  Brock Vice                =  -0.33      203  |   +0.66  953 |   -0.99 2752 |   -6.46 2215 |  Kansas St.
1917  Luca Ace-Nasteski         =  -0.33      142  |   -1.03 2747 |   +0.70  817 |   -8.83 2436 |  Harvard
1918  Filip Brankovic           =  -0.33      101  |   -0.88 2620 |   +0.55  976 |   +6.74  968 |  High Point
1919  Levi Valdo                =  -0.33      148  |   +0.16 1489 |   -0.49 2258 |   -8.45 2396 |  UNI
1920  Juan Cranford, Jr.        =  -0.33      151  |   +0.37 1248 |   -0.71 2485 |   -1.24 1709 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Rashaad Davis             =  -0.34      205  |   +0.56 1050 |   -0.90 2672 |  -12.35 2686 |  Southern Utah
1922  Connor Dow                =  -0.34      116  |   +0.13 1519 |   -0.48 2246 |   -5.87 2168 |  Oral Roberts
1923  Jasraj Gill               =  -0.34      252  |   +0.11 1557 |   -0.45 2224 |   -2.90 1882 |  Lafayette
1924  Demarion Burch            =  -0.34       70  |   +0.06 1610 |   -0.40 2172 |  -10.40 2554 |  Illinois St.
1925  Anquan Boldin Jr.         =  -0.34      177  |   +0.09 1581 |   -0.43 2204 |  -10.14 2538 |  Stonehill
1926  Terrell Wright            =  -0.34      135  |   -0.21 1925 |   -0.13 1844 |   -4.84 2069 |  UTRGV
1927  Andrew Urosevic           =  -0.34       91  |   -0.33 2081 |   -0.01 1692 |   -4.93 2078 |  Lehigh
1928  Treyson Anderson          =  -0.35      169  |   +0.45 1156 |   -0.80 2573 |   +3.95 1203 |  Butler
1929  Trent Sisley              =  -0.35      100  |   +0.52 1089 |   -0.87 2643 |  +10.51  701 |  Indiana
1930  Jaden Winston             =  -0.35      200  |   -0.61 2357 |   +0.26 1331 |   +3.57 1241 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Michael Eley              =  -0.35      159  |   -1.15 2833 |   +0.79  725 |  -18.89 3023 |  Prairie View
1932  Joe Hurlburt              =  -0.35      210  |   +0.66  947 |   -1.02 2774 |   -5.25 2102 |  The Citadel
1933  Semetri (TT) Carr         =  -0.36      176  |   -0.05 1746 |   -0.30 2056 |   +1.93 1411 |  California
1934  Tate Laczkowski           =  -0.36      239  |   -0.40 2150 |   +0.04 1622 |   -3.86 1978 |  Army West Point
1935  Romari Robinson           =  -0.36      102  |   +0.00 1672 |   -0.36 2122 |   -9.79 2513 |  Sacramento St.
1936  Anthony Parker            =  -0.36      206  |   -0.65 2412 |   +0.29 1287 |   -5.62 2147 |  Delaware St.
1937  Jacoby Hill               =  -0.36      209  |   -0.62 2378 |   +0.26 1329 |   +4.01 1197 |  Kennesaw St.
1938  Isak Homelius             =  -0.36      168  |   +0.84  810 |   -1.20 2900 |  -12.41 2692 |  Eastern Wash.
1939  Tristan Thompson          =  -0.36      231  |   -1.40 2999 |   +1.03  538 |   -7.82 2348 |  Coastal Carolina
1940  Tony Duckett              =  -0.37      200  |   -0.63 2383 |   +0.26 1325 |   -2.60 1850 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  JaVaughn Hannah           =  -0.37      273  |   +0.59 1017 |   -0.96 2721 |   +2.43 1361 |  San Jose St.
1942  Ryan Sabol                =  -0.37       72  |   -0.11 1814 |   -0.25 1994 |   +4.93 1113 |  Providence
1943  Aleksander Pachucki       =  -0.37      363  |   +0.50 1109 |   -0.87 2648 |  -11.45 2629 |  Bucknell
1944  Elidjah Savane            =  -0.37      199  |   -1.15 2837 |   +0.78  747 |   -2.80 1869 |  Ga. Southern
1945  Justin Johnson            =  -0.37      225  |   -0.89 2624 |   +0.51 1013 |   -9.78 2509 |  LIU
1946  Gavin Lowe                =  -0.37      230  |   +0.19 1441 |   -0.57 2348 |  -11.90 2667 |  Weber St.
1947  Evan Ramsey               =  -0.37      162  |   +0.00 1675 |   -0.38 2143 |   -7.99 2362 |  Wofford
1948  Kota Suttle Jr.           =  -0.37      115  |   -0.52 2274 |   +0.14 1490 |   -3.07 1894 |  UNLV
1949  Elliot Tulip              =  -0.38      108  |   +0.07 1591 |   -0.45 2223 |   -3.08 1896 |  Southern Miss.
1950  O'Marion Harvey           =  -0.38       99  |   +0.47 1142 |   -0.85 2623 |  -12.97 2733 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Chance Puryear            =  -0.38      181  |   -0.02 1711 |   -0.36 2114 |   -2.00 1792 |  Indiana St.
1952  Sir Mohammed              =  -0.38       90  |   -0.48 2252 |   +0.10 1533 |   -6.70 2245 |  Penn
1953  Jovani Ruff               =  -0.38      126  |   -1.15 2832 |   +0.76  755 |   +0.30 1565 |  California
1954  Kaiden Bailey             =  -0.39       93  |   +0.18 1464 |   -0.57 2352 |   +8.25  866 |  Georgia Tech
1955  Derek Goodman             =  -0.39      236  |   +0.47 1145 |   -0.86 2633 |   -8.14 2373 |  Mercer
1956  Pedro Santos              =  -0.39      165  |   -0.39 2149 |   +0.00 1668 |   -5.63 2149 |  UAlbany
1957  Noah Otshudi              =  -0.39      339  |   -0.83 2581 |   +0.44 1091 |   +2.48 1355 |  Marshall
1958  Malik Abdullahi           =  -0.39      195  |   -0.55 2299 |   +0.16 1469 |   -1.51 1733 |  Princeton
1959  Jeremiah Johnson          =  -0.39       99  |   -0.31 2048 |   -0.08 1779 |   +1.23 1482 |  Tulsa
1960  Dayton Williams           =  -0.39       77  |   -0.44 2199 |   +0.05 1596 |   -0.53 1653 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Mason Lee                 =  -0.39      189  |   +0.17 1479 |   -0.56 2334 |   -4.13 2005 |  North Florida
1962  Emondrek Erkins-Ford      =  -0.39      136  |   +0.03 1639 |   -0.43 2198 |   -3.85 1977 |  Western Ky.
1963  Alexander Daushvili       =  -0.39      215  |   -0.75 2515 |   +0.36 1204 |   -1.56 1740 |  VMI
1964  David Bolden              =  -0.40      355  |   -0.60 2349 |   +0.20 1407 |   -9.25 2465 |  NJIT
1965  Clayton Parker            =  -0.40      217  |   +1.51  360 |   -1.91 3189 |  -10.33 2549 |  Morehead St.
1966  Alex Cotton               =  -0.40      207  |   -0.65 2410 |   +0.25 1337 |   -2.15 1804 |  Howard
1967  Malek Gomma               =  -0.40      125  |   -0.47 2229 |   +0.07 1581 |   +0.64 1533 |  Utah
1968  Jaden Alexander           =  -0.40      294  |   +0.20 1435 |   -0.60 2383 |   +1.06 1494 |  CSU Bakersfield
1969  Abijah Franklin           =  -0.40      219  |   -0.00 1682 |   -0.40 2170 |   +2.96 1307 |  Furman
1970  Jerry Ashley Jr.          =  -0.40      238  |   -0.32 2065 |   -0.08 1777 |   -7.36 2307 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  TJ Johnson                =  -0.40      295  |   -0.11 1808 |   -0.29 2041 |   -0.97 1689 |  VMI
1972  Desmond Bellot Jr         =  -0.40       77  |   -1.28 2926 |   +0.88  651 |   -1.60 1747 |  Fordham
1973  Isaiah Wilks              =  -0.40      125  |   -1.31 2944 |   +0.90  629 |   -9.46 2481 |  Louisiana
1974  Jared Taylor              =  -0.40      137  |   -1.61 3095 |   +1.21  419 |   -9.39 2474 |  Nicholls
1975  Jacob Zhu                 =  -0.40      143  |   +0.64  974 |   -1.04 2791 |   -5.36 2118 |  Western Caro.
1976  Christian Doerr           =  -0.40      192  |   -0.35 2104 |   -0.06 1749 |   +3.56 1243 |  Towson
1977  Binael Basil              =  -0.41      100  |   -0.81 2560 |   +0.40 1161 |  -11.65 2649 |  A&M-Corpus Christi
1978  Pace Prosser              =  -0.41      341  |   +0.78  852 |   -1.18 2892 |   +0.03 1590 |  Siena
1979  Patrick Tivnan Jr.        =  -0.41      117  |   -0.29 2021 |   -0.12 1830 |   -1.69 1762 |  Dartmouth
1980  Malik Ferguson            =  -0.41      169  |   -0.64 2407 |   +0.23 1371 |  -19.87 3047 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Ethan Greenberg           =  -0.41      158  |   +0.64  968 |   -1.06 2804 |   -3.11 1902 |  Air Force
1982  Josh Jones                =  -0.41      157  |   -0.66 2418 |   +0.24 1353 |   -1.22 1705 |  North Dakota
1983  Ty Davis                  =  -0.42      218  |   +1.32  458 |   -1.74 3147 |   -3.02 1890 |  Samford
1984  Malik Messina-Moore       =  -0.42      243  |   +0.66  955 |   -1.08 2831 |   -1.72 1764 |  Illinois St.
1985  Dennis Johnson III        =  -0.42      229  |   +0.55 1070 |   -0.97 2738 |   -4.90 2074 |  Portland St.
1986  John Squire               =  -0.42      223  |   -0.90 2638 |   +0.47 1054 |   +0.41 1554 |  New Hampshire
1987  Leroy Kelly IV            =  -0.43      242  |   -1.28 2929 |   +0.86  678 |   -5.13 2092 |  Tarleton St.
1988  Josiah LeGree             =  -0.43      125  |   +0.62  993 |   -1.04 2794 |   -3.52 1941 |  UTSA
1989  Oliver Kullamäe           =  -0.43      143  |   +0.13 1522 |   -0.56 2333 |   +0.24 1570 |  San Jose St.
1990  Tim Hall Jr.              =  -0.43      114  |   -0.91 2645 |   +0.48 1046 |   -9.45 2480 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Keshawn Fisher            =  -0.43      303  |   +1.55  339 |   -1.98 3209 |   -6.93 2270 |  Winthrop
1992  Hayden Johns              =  -0.43      172  |   -0.60 2344 |   +0.16 1460 |   -7.90 2355 |  Vermont
1993  Joshua Obiora             =  -0.43      214  |   +0.18 1471 |   -0.61 2390 |   -5.38 2119 |  Delaware St.
1994  AJ Rodriguez              =  -0.43      139  |   -0.78 2538 |   +0.35 1220 |  -20.63 3077 |  Wagner
1995  Taye Moore                =  -0.43      161  |   -1.16 2846 |   +0.73  788 |   -7.44 2315 |  Western Ill.
1996  Rodrigo Farias            =  -0.43      127  |   -0.35 2103 |   -0.09 1785 |   -6.96 2272 |  West Florida
1997  Mike Price                =  -0.44      291  |   +0.50 1108 |   -0.94 2699 |  -11.18 2614 |  Chicago St.
1998  Darryl Simmons II         =  -0.44       87  |   -0.13 1830 |   -0.31 2062 |   +3.24 1273 |  Villanova
1999  Stephaun Walker           =  -0.44      191  |   -0.53 2284 |   +0.09 1549 |   -0.67 1664 |  Alabama A&M
2000  Tate McCubbin             =  -0.44      154  |   +1.24  516 |   -1.68 3131 |   -5.48 2129 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Ethan Potter              =  -0.44      250  |   -0.19 1893 |   -0.25 1985 |   -9.99 2528 |  Utah Tech
2002  Niko Bundalo              =  -0.44      117  |   -0.59 2338 |   +0.15 1473 |   -3.47 1936 |  UT Arlington
2003  Jacob Taylor              =  -0.44      269  |   -0.87 2607 |   +0.42 1125 |   -1.47 1729 |  Charleston So.
2004  Justin Moore              =  -0.44      230  |   -0.64 2401 |   +0.20 1412 |   -7.13 2288 |  Hofstra
2005  Aaron Clark               =  -0.44      233  |   -0.00 1685 |   -0.44 2219 |   -5.55 2134 |  Little Rock
2006  Nehemiah Reedus           =  -0.45      107  |   -0.88 2618 |   +0.43 1112 |   -9.74 2505 |  Delaware St.
2007  Rashaan Mbemba            =  -0.45      152  |   -0.10 1789 |   -0.35 2108 |   -2.45 1835 |  Colorado St.
2008  Najimi George             =  -0.45      100  |   -0.38 2139 |   -0.07 1764 |   -4.57 2044 |  Samford
2009  Rylan Parsley             =  -0.45      101  |   -0.02 1710 |   -0.43 2197 |   -2.82 1870 |  Fresno St.
2010  Cutter Sisk               =  -0.45      157  |   +0.52 1097 |   -0.97 2728 |   -7.61 2333 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Jake West                 =  -0.45      328  |   +0.68  933 |   -1.13 2862 |   -2.44 1834 |  Northwestern
2012  Lionel Larvadain          =  -0.45      119  |   -1.03 2751 |   +0.58  938 |  -20.13 3056 |  Southern U.
2013  T'Johnn Brown             =  -0.45       87  |   -0.14 1841 |   -0.31 2063 |   -6.53 2228 |  UTRGV
2014  Leif Moeller              =  -0.45      224  |   -0.40 2156 |   -0.05 1741 |   +3.22 1275 |  UTEP
2015  Jahvin Carter             =  -0.45      283  |   +0.00 1674 |   -0.45 2228 |   -2.51 1840 |  Middle Tenn.
2016  Anthony Thompson          =  -0.45      183  |   -0.74 2499 |   +0.29 1292 |   +5.84 1044 |  Ohio St.
2017  Owen Kelly                =  -0.45      252  |   -0.47 2233 |   +0.02 1644 |   -2.84 1872 |  Lafayette
2018  Amar Hot                  =  -0.45      101  |   +0.44 1166 |   -0.89 2663 |  -11.51 2635 |  East Texas A&M
2019  Anthony Gause             =  -0.46       86  |   -0.09 1784 |   -0.36 2124 |  -22.92 3146 |  Prairie View
2020  Justin Redmond            =  -0.46      200  |   -0.07 1764 |   -0.39 2159 |   -8.67 2419 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Camarion Bead             =  -0.46       75  |   -0.22 1933 |   -0.24 1969 |  -13.33 2750 |  Central Ark.
2022  Sasha Savkov              =  -0.46      234  |   -0.55 2300 |   +0.09 1554 |   +0.27 1568 |  UT Martin
2023  Samuel Mbingazo           =  -0.46      113  |   -0.04 1727 |   -0.42 2194 |  -13.74 2782 |  Jacksonville
2024  Kole Hanson               =  -0.46      215  |   -0.90 2639 |   +0.44 1092 |   -9.46 2482 |  Holy Cross
2025  Trevor Polite             =  -0.46      146  |   +1.36  438 |   -1.82 3165 |   -2.21 1812 |  NIU
2026  Jeremiah Quigley          =  -0.46      293  |   -0.35 2101 |   -0.12 1824 |   -2.11 1802 |  Binghamton
2027  Jaylen Curry              =  -0.46      244  |   -0.61 2362 |   +0.14 1485 |   +4.60 1138 |  Virginia Tech
2028  Gabe Cupps                =  -0.46      194  |   -0.06 1750 |   -0.41 2186 |   +2.24 1385 |  UIC
2029  Adam Oumiddoch            =  -0.47      112  |   +0.49 1125 |   -0.95 2712 |   +4.38 1164 |  Villanova
2030  Daniel Rouzan             =  -0.47      137  |   +0.26 1369 |   -0.73 2513 |  -14.18 2809 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Chancellor Perkins        =  -0.47      101  |   -0.31 2054 |   -0.16 1874 |   -7.92 2359 |  Grambling
2032  Trey Brown                =  -0.47      170  |   -1.54 3061 |   +1.07  506 |  -10.38 2551 |  N.C. Central
2033  DJ Hubbard                =  -0.47      244  |   -0.64 2393 |   +0.16 1458 |   -2.04 1796 |  Charleston So.
2034  Josh Lowe                 =  -0.47      188  |   -0.05 1748 |   -0.42 2193 |   -9.47 2484 |  Eastern Ky.
2035  Christian Green           =  -0.47      137  |   -0.69 2457 |   +0.22 1386 |   -2.69 1859 |  SFA
2036  Colin Smith               =  -0.47      137  |   -0.86 2600 |   +0.39 1172 |   -4.07 1998 |  Northwestern
2037  Kwame Evans Jr.           =  -0.47      176  |   -0.96 2694 |   +0.48 1041 |   +1.82 1425 |  Villanova
2038  Ricky Liburd              =  -0.47      175  |   -0.17 1873 |   -0.30 2055 |   +3.19 1280 |  Michigan
2039  Alexander Lesburt Jr.     =  -0.48      280  |   -0.40 2159 |   -0.07 1770 |   -4.18 2012 |  Merrimack
2040  TJ Coulter                =  -0.48      104  |   +0.21 1433 |   -0.68 2464 |   +3.13 1290 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Jaylen Robinson           =  -0.48      195  |   +0.02 1652 |   -0.50 2274 |   -1.77 1774 |  Sacred Heart
2042  Jordyn Buchanan           =  -0.48      152  |   -0.53 2280 |   +0.05 1598 |   -0.79 1676 |  East Carolina
2043  Duce Paschal              =  -0.48      139  |   -1.14 2827 |   +0.66  854 |   -1.73 1769 |  Indiana St.
2044  Eian Elmer                =  -0.48      189  |   -0.73 2494 |   +0.25 1347 |   +3.19 1283 |  Wisconsin
2045  David Fuchs               =  -0.48      159  |   -0.62 2369 |   +0.13 1497 |   +0.69 1530 |  Clemson
2046  Christian Jones           =  -0.49      146  |   -0.32 2061 |   -0.17 1879 |   -5.72 2155 |  Long Beach St.
2047  Logan Woods               =  -0.49      343  |   +0.67  939 |   -1.16 2881 |   -4.18 2009 |  Niagara
2048  Rickey Ballard            =  -0.49      224  |   +0.79  841 |   -1.28 2955 |   -6.36 2206 |  Queens (NC)
2049  Jonny Jordan Jr.          =  -0.49      215  |   -0.32 2062 |   -0.17 1881 |   -7.05 2280 |  Omaha
2050  Bol Dengdit               =  -0.49      207  |   -0.47 2228 |   -0.02 1704 |   -0.61 1658 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Aidan Hadaway             =  -0.49      101  |   -1.36 2975 |   +0.87  664 |  -11.10 2605 |  Green Bay
2052  Declan Wucherpfennig      =  -0.49      255  |   -1.85 3171 |   +1.35  335 |   +2.31 1380 |  Fairfield
2053  Jyi Dawkins               =  -0.49      112  |   +0.17 1477 |   -0.66 2451 |   -8.34 2388 |  Wofford
2054  Samu Adler                =  -0.50      188  |   -1.28 2930 |   +0.79  733 |   +4.89 1117 |  Butler
2055  Jacobe Whitted            =  -0.50      103  |   -0.07 1768 |   -0.43 2199 |  -11.59 2642 |  North Ala.
2056  Dragos Lungu              =  -0.50      255  |   +0.36 1257 |   -0.86 2640 |   -1.48 1731 |  Fresno St.
2057  Eze Wali                  =  -0.50      183  |   -0.21 1927 |   -0.29 2036 |   -7.54 2326 |  West Florida
2058  MJ Thomas                 =  -0.50      140  |   +0.10 1567 |   -0.60 2381 |   -3.31 1922 |  UNLV
2059  Eli Wilborn               =  -0.50      139  |   -1.40 3001 |   +0.90  635 |   -5.19 2101 |  Merrimack
2060  Christian Henry           =  -0.50      170  |   -0.32 2059 |   -0.19 1894 |   -4.30 2020 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Alex Charlotin            =  -0.50       87  |   -0.67 2430 |   +0.17 1451 |   -5.05 2088 |  Marshall
2062  Randall Pettus II         =  -0.51      244  |   -0.29 2024 |   -0.22 1940 |   -6.10 2185 |  Elon
2063  Matheo Coffi              =  -0.51      267  |   -0.37 2120 |   -0.15 1859 |   -8.69 2421 |  NJIT
2064  Melakih Cunningham        =  -0.51      168  |   +0.50 1107 |   -1.02 2773 |   -5.58 2142 |  Missouri St.
2065  Neo Avdalas               =  -0.51      100  |   +0.00 1676 |   -0.52 2295 |   +2.32 1379 |  North Carolina
2066  Mason Blazer              =  -0.52      166  |   +0.21 1428 |   -0.73 2503 |   -0.75 1667 |  FIU
2067  Josh Pickett              =  -0.52      224  |   -1.27 2920 |   +0.75  761 |   -9.83 2517 |  LIU
2068  Trey Campbell             =  -0.52      264  |   -0.60 2355 |   +0.08 1573 |   +0.45 1548 |  Utah
2069  Anthony Smith lll         =  -0.52      283  |   +1.85  218 |   -2.38 3259 |   -7.50 2321 |  Winthrop
2070  Darius Carr               =  -0.52       86  |   -0.22 1941 |   -0.30 2052 |   -6.38 2208 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Travis Perry              =  -0.53      117  |   -0.17 1867 |   -0.36 2116 |   +2.53 1344 |  Dayton
2072  Josiah Lawson             =  -0.53      151  |   -0.36 2112 |   -0.17 1884 |   -0.58 1656 |  Howard
2073  Daniel Ogunyemi           =  -0.53      246  |   +0.01 1663 |   -0.54 2318 |   -6.59 2233 |  Yale
2074  Peyton Smith              =  -0.53      146  |   -1.02 2741 |   +0.49 1031 |   +1.33 1475 |  Fairfield
2075  Nes Emeneke               =  -0.53      108  |   -0.72 2485 |   +0.19 1425 |   -4.89 2073 |  UC Irvine
2076  Isaiah Coleman            =  -0.53      159  |   +0.64  971 |   -1.17 2886 |   -0.43 1637 |  UTSA
2077  Amari Owens               =  -0.53       76  |   -0.54 2287 |   +0.00 1663 |  -13.64 2775 |  Eastern Ky.
2078  Isaac Dye                 =  -0.54      189  |   +0.47 1143 |   -1.00 2763 |   -5.39 2120 |  Abilene Christian
2079  Timotej Malovec           =  -0.54      157  |   +0.06 1602 |   -0.60 2384 |   -8.62 2416 |  Kansas St.
2080  JoJo Wallace              =  -0.54      153  |   -0.20 1917 |   -0.34 2097 |   -2.99 1888 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Max Langenfeld            =  -0.54      230  |   +0.40 1214 |   -0.94 2701 |   -3.23 1917 |  Evansville
2082  Bryson Wheatfall          =  -0.54       80  |   -0.89 2625 |   +0.35 1219 |  -12.47 2696 |  A&M-Corpus Christi
2083  Adante’ Holiman           =  -0.54      193  |   +0.54 1077 |   -1.08 2834 |   +3.66 1229 |  Old Dominion
2084  Demari Williams           =  -0.54       74  |   +0.23 1404 |   -0.77 2548 |   -3.94 1986 |  UTSA
2085  Christian Williams        =  -0.55      212  |   +0.51 1104 |   -1.05 2798 |   -1.21 1704 |  Cal St. Fullerton
2086  Kayden Allen              =  -0.55      116  |   -0.05 1742 |   -0.50 2275 |   +2.58 1340 |  Georgia Tech
2087  Luke Susko                =  -0.55      146  |   +0.42 1190 |   -0.97 2727 |   -0.79 1677 |  Southern Ill.
2088  Tan Yildizoglu            =  -0.55      215  |   -0.32 2056 |   -0.23 1961 |   +0.08 1583 |  Siena
2089  Amar Amkou                =  -0.55      121  |   -1.11 2811 |   +0.55  972 |   -3.92 1985 |  North Texas
2090  Caleb Jones               =  -0.56      262  |   +2.20  133 |   -2.75 3278 |   -8.45 2395 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Filip Borovicanin         =  -0.56      260  |   -0.35 2099 |   -0.21 1929 |   +4.28 1175 |  Xavier
2092  Tyler Lundblade           =  -0.56      194  |   -1.33 2960 |   +0.77  753 |   +5.79 1048 |  Tennessee
2093  Seth Amunrud              =  -0.56       73  |   -0.87 2612 |   +0.31 1255 |   -4.37 2024 |  Montana St.
2094  Melvin Bell Jr.           =  -0.56      291  |   +0.70  912 |   -1.26 2943 |   -5.45 2127 |  North Dakota St.
2095  Preston Vandermyde        =  -0.56      133  |   +0.02 1650 |   -0.59 2367 |  -13.32 2749 |  Utah Tech
2096  Edouard Benoit            =  -0.57      216  |   +0.41 1206 |   -0.97 2735 |   -1.36 1716 |  Lehigh
2097  Quinton Perkins II        =  -0.57      264  |   +0.18 1469 |   -0.74 2525 |   -7.87 2354 |  Mercer
2098  JaVar Daniel              =  -0.57       78  |   -0.41 2168 |   -0.15 1870 |   -7.75 2343 |  Tarleton St.
2099  Trey Boyd III             =  -0.57       80  |   -0.52 2275 |   -0.05 1743 |  -12.43 2694 |  Hofstra
2100  Sebastian Robinson        =  -0.57      117  |   +0.88  783 |   -1.45 3044 |  -12.22 2678 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Luke Flynn                =  -0.57      145  |   -0.03 1717 |   -0.54 2313 |  -12.70 2712 |  Wofford
2102  Jordyn Kee                =  -0.57      101  |   -1.10 2803 |   +0.52 1002 |   -6.79 2255 |  Radford
2103  Zoumana Traore            =  -0.57      232  |   -2.05 3214 |   +1.48  277 |   -6.82 2257 |  New Haven
2104  Luke Hunger               =  -0.57      162  |   +0.83  816 |   -1.40 3019 |   +3.65 1231 |  Boston College
2105  Stefan Marjanovic         =  -0.57      101  |   -0.86 2606 |   +0.29 1286 |  -12.62 2706 |  Monmouth
2106  Deshaun Jackson Jr.       =  -0.58      205  |   -0.72 2488 |   +0.15 1481 |   -5.85 2164 |  South Carolina St.
2107  Alex Constanza            =  -0.58      142  |   +0.61 1000 |   -1.19 2893 |   -2.04 1797 |  Pepperdine
2108  David Simon               =  -0.58      119  |   -0.25 1975 |   -0.33 2084 |  -13.52 2767 |  West Ga.
2109  Chase Cormier             =  -0.58      192  |   -0.39 2145 |   -0.20 1911 |   -6.49 2222 |  The Citadel
2110  Lureon Walker             =  -0.59       74  |   -0.69 2449 |   +0.10 1537 |  -15.18 2856 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Jadin Collins-Roberts     =  -0.59      273  |   -1.40 3002 |   +0.82  710 |   -2.61 1851 |  Marist
2112  Farouk Muntari            =  -0.59       84  |   -1.53 3057 |   +0.94  603 |   -5.35 2114 |  Delaware St.
2113  Khani Rooths              =  -0.59      190  |   -0.85 2590 |   +0.26 1332 |   +1.71 1437 |  Oklahoma
2114  Josiah Sabino             =  -0.59      306  |   -0.00 1687 |   -0.59 2366 |   -6.93 2271 |  Manhattan
2115  Timo George               =  -0.59      187  |   -0.29 2019 |   -0.31 2060 |   -6.49 2221 |  Portland
2116  Erik Taylor               =  -0.60      137  |   +0.16 1480 |   -0.76 2540 |  -10.00 2529 |  Presbyterian
2117  Justin Burns              =  -0.60      132  |   -0.48 2250 |   -0.12 1822 |   -0.09 1602 |  Drake
2118  PHOENIX.WOODSON           =  -0.60       82  |   -0.19 1907 |   -0.41 2182 |   -7.41 2312 |  New Mexico St.
2119  Hassan Washington         =  -0.60      131  |   -0.99 2721 |   +0.39 1168 |   -6.43 2211 |  Grambling
2120  Ali Diouf                 =  -0.60       88  |   +0.41 1204 |   -1.01 2770 |   -9.05 2450 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Rashund Washington Jr     =  -0.61      222  |   -0.22 1940 |   -0.38 2153 |   +2.16 1392 |  UIC
2122  Caleb Walker              =  -0.61      302  |   +0.56 1059 |   -1.17 2884 |   -2.53 1845 |  Air Force
2123  Kenyata Carbon            =  -0.61      115  |   +0.24 1385 |   -0.85 2632 |   -8.32 2386 |  Morehead St.
2124  Ty-Laur Johnson           =  -0.61      179  |   -0.91 2653 |   +0.30 1265 |  -12.49 2698 |  Tennessee St.
2125  Isaiah Langham            =  -0.62      199  |   -0.01 1690 |   -0.61 2396 |   -3.60 1949 |  Brown
2126  Landon Williams           =  -0.62      174  |   -0.04 1739 |   -0.58 2360 |   -6.21 2191 |  Dartmouth
2127  Quinn Costello            =  -0.62      213  |   +0.31 1328 |   -0.93 2687 |   +0.95 1505 |  Michigan
2128  Brannon Martinsen         =  -0.62       89  |   -0.99 2717 |   +0.37 1194 |   +1.75 1433 |  San Diego
2129  Jamarion Batemon          =  -0.62      193  |   -0.34 2084 |   -0.29 2038 |   +8.08  878 |  Iowa St.
2130  Novak Manojlovic          =  -0.63      118  |   -0.58 2330 |   -0.04 1732 |   -9.79 2512 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Vuk Boskovic              =  -0.63      197  |   -0.95 2688 |   +0.32 1245 |  -12.56 2702 |  Bethune-Cookman
2132  Bishop Boswell            =  -0.63      196  |   -0.85 2596 |   +0.22 1382 |   -0.64 1661 |  Maryland
2133  Cole Kirouac              =  -0.63      107  |   -0.82 2571 |   +0.19 1423 |   +2.65 1334 |  Georgia Tech
2134  Bryce Cofield             =  -0.63      246  |   -1.00 2724 |   +0.37 1198 |   +0.37 1559 |  CSU Bakersfield
2135  Matt Mbole                =  -0.63       86  |   -1.20 2877 |   +0.57  956 |   -1.38 1721 |  UAB
2136  Ryan Agarwal              =  -0.63      192  |   -0.67 2428 |   +0.04 1624 |   -1.03 1692 |  Loyola Chicago
2137  Alex Godley               =  -0.63      171  |   +0.62  988 |   -1.26 2940 |   -9.87 2521 |  West Florida
2138  Cheick Sylla              =  -0.63       91  |   -0.45 2202 |   -0.19 1904 |   -4.84 2070 |  Massachusetts
2139  Edir Ortiz                =  -0.64      162  |   +0.07 1594 |   -0.71 2486 |   -2.52 1842 |  Purdue Fort Wayne
2140  Isaac Taveras             =  -0.64      255  |   -1.99 3202 |   +1.34  341 |   -3.91 1982 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Jaevian Alston            =  -0.64       99  |   -0.31 2050 |   -0.33 2089 |   -9.73 2503 |  Coastal Carolina
2142  Zion Stanford             =  -0.65      266  |   -0.55 2296 |   -0.10 1800 |   +2.41 1363 |  Towson
2143  Jon Mani                  =  -0.65      214  |   -0.91 2648 |   +0.26 1323 |   -6.44 2214 |  UNC Greensboro
2144  Aaron Gutman              =  -0.65      189  |   -0.59 2332 |   -0.06 1756 |   -4.83 2067 |  Evansville
2145  Jamari Piercy             =  -0.65      144  |   -1.85 3174 |   +1.20  423 |  -18.69 3017 |  Coppin St.
2146  Owen Mackay               =  -0.65      257  |   -0.32 2060 |   -0.33 2091 |   -9.55 2491 |  Utah Tech
2147  Eric Mejia                =  -0.65       68  |   -0.55 2304 |   -0.10 1798 |   -5.32 2111 |  Fairfield
2148  Pharrel Payne             =  -0.65      260  |   +0.13 1526 |   -0.78 2561 |   +0.24 1571 |  Maryland
2149  Victor Valdes             =  -0.65      183  |   +0.02 1651 |   -0.67 2460 |   +3.80 1213 |  Georgia Tech
2150  Caden Harris              =  -0.65      106  |   -0.09 1779 |   -0.57 2344 |  -15.45 2868 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Peter Kramer              =  -0.65      116  |   +0.42 1192 |   -1.07 2819 |   -3.21 1915 |  Lehigh
2152  Lincoln Goodwin           =  -0.66      191  |   +1.22  524 |   -1.88 3179 |   +0.92 1512 |  Kansas City
2153  Zack Parks                =  -0.66      199  |   -0.30 2030 |   -0.36 2123 |   -2.86 1876 |  North Dakota
2154  Jamari Phillips           =  -0.66      202  |   -0.71 2469 |   +0.05 1603 |   -4.08 2000 |  Washington St.
2155  Huascar Cuevas            =  -0.66       67  |   -1.15 2830 |   +0.48 1039 |   -4.80 2065 |  FIU
2156  Torrey Brooks Jr          =  -0.66      141  |   -0.36 2113 |   -0.30 2058 |  -12.49 2697 |  Monmouth
2157  Willan Marie-Anais        =  -0.66      168  |   +0.15 1500 |   -0.81 2591 |   -5.71 2152 |  Abilene Christian
2158  Jaxon Richardson          =  -0.66      139  |   +0.18 1467 |   -0.84 2612 |   -0.26 1620 |  Alabama
2159  Elijah Perkins            =  -0.66      142  |   -1.09 2801 |   +0.43 1117 |   -6.75 2251 |  Saint Peter's
2160  Sherman Weatherspoon IV   =  -0.66      112  |   -0.75 2508 |   +0.08 1571 |   -1.11 1697 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Mathis Courbon            =  -0.67      102  |   -0.95 2686 |   +0.28 1297 |   +5.86 1041 |  Murray St.
2162  Jordi Rodriguez-Stegemeij =  -0.67       71  |   -0.41 2165 |   -0.25 1990 |   -1.72 1766 |  Charlotte
2163  Carter Hopoi              =  -0.67      235  |   -0.62 2374 |   -0.05 1738 |   -0.18 1611 |  Valparaiso
2164  PJ Farmer                 =  -0.67      133  |   +1.03  651 |   -1.70 3135 |   -9.85 2519 |  Southeast Mo. St.
2165  Antoine Arnett            =  -0.67       68  |   -0.90 2636 |   +0.23 1375 |   -7.04 2279 |  IU Indy
2166  Brandin Cummings          =  -0.67      128  |   +0.56 1053 |   -1.23 2926 |   -4.26 2016 |  Memphis
2167  Robbie Long III           =  -0.67      127  |   -0.70 2468 |   +0.03 1628 |  -11.37 2624 |  Loyola Maryland
2168  Felipe Minzer             =  -0.67      220  |   -1.05 2761 |   +0.38 1181 |   -9.47 2483 |  Austin Peay
2169  Isaiah Carroll            =  -0.67       78  |   -0.59 2340 |   -0.08 1775 |   -8.18 2376 |  Penn
2170  Jae'Coby Osborne          =  -0.67      214  |   -0.68 2433 |   +0.00 1665 |   -7.11 2285 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Rollie Castineyra         =  -0.67       80  |   -1.20 2876 |   +0.52 1000 |   -5.25 2104 |  Massachusetts
2172  Patrick McDonough         =  -0.67       84  |   -0.48 2251 |   -0.19 1905 |   -5.73 2157 |  Army West Point
2173  AJ Abrams                 =  -0.68      134  |   -0.38 2133 |   -0.30 2047 |  -22.66 3136 |  Mississippi Val.
2174  Spence Wewe               =  -0.68      117  |   -0.33 2074 |   -0.35 2103 |   -9.26 2466 |  Hofstra
2175  Steven Reynolds III       =  -0.68      165  |   -0.68 2446 |   +0.01 1656 |   -5.56 2139 |  California Baptist
2176  Vukasin Todorovic         =  -0.68       98  |   -1.15 2829 |   +0.47 1064 |   -6.46 2216 |  Niagara
2177  Ethan Marten-Coney        =  -0.68       72  |   -0.63 2391 |   -0.05 1737 |  -14.83 2839 |  Bucknell
2178  Amire Robinson            =  -0.68       90  |   -0.10 1788 |   -0.59 2369 |   -8.78 2430 |  Oral Roberts
2179  Evan Mahaffey             =  -0.68      202  |   -1.23 2894 |   +0.55  975 |   +3.15 1287 |  Akron
2180  Yvens Paul                =  -0.68      149  |   -0.66 2419 |   -0.03 1708 |  -11.78 2656 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Trevor Best               =  -0.68      258  |   -0.81 2562 |   +0.13 1509 |   +0.62 1535 |  East Carolina
2182  Elijah Saunders           =  -0.68      111  |   +0.01 1671 |   -0.69 2470 |   -2.88 1879 |  Providence
2183  Fredy-Salam Sylla         =  -0.69      180  |   -0.68 2437 |   -0.01 1696 |   -8.64 2418 |  Southern Ind.
2184  Jacob Furphy              =  -0.69       94  |   +0.09 1579 |   -0.78 2559 |   +0.22 1574 |  Boston College
2185  Parker Seithel            =  -0.69       97  |   -0.46 2226 |   -0.23 1954 |  -10.29 2547 |  Lindenwood
2186  Zaxton King               =  -0.69      105  |   -0.98 2711 |   +0.28 1295 |   -4.58 2046 |  Illinois St.
2187  Noah Treadwell            =  -0.69      172  |   -0.73 2490 |   +0.03 1626 |   -7.41 2313 |  South Carolina St.
2188  Cbo Newton                =  -0.70      103  |   -0.19 1904 |   -0.50 2280 |   -7.28 2301 |  Tennessee Tech
2189  Rickey Bradley            =  -0.70      280  |   -0.66 2425 |   -0.03 1721 |   -1.73 1768 |  VMI
2190  Jason Singleton           =  -0.70      206  |   +0.14 1517 |   -0.83 2607 |   -8.59 2410 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Emanuel Richards          =  -0.70      193  |   -0.76 2521 |   +0.06 1590 |   -1.04 1693 |  Eastern Mich.
2192  Jalen Harper              =  -0.70       97  |   +0.12 1542 |   -0.82 2600 |   +5.83 1045 |  Rhode Island
2193  Sano Rutatika             =  -0.70      171  |   +0.41 1202 |   -1.11 2852 |   -9.34 2472 |  West Florida
2194  Noah Amenhauser           =  -0.70      182  |   +0.65  965 |   -1.35 2985 |   -6.76 2252 |  Long Beach St.
2195  Robert Jennings           =  -0.70      108  |   -1.04 2758 |   +0.34 1224 |   -0.43 1636 |  Maryland
2196  Mooda Gittens             =  -0.70      107  |   +0.17 1474 |   -0.88 2649 |   -8.72 2423 |  Sacred Heart
2197  EJ Ryans                  =  -0.70      221  |   +0.50 1105 |   -1.21 2907 |   +0.45 1549 |  South Dakota St.
2198  Owen Larson               =  -0.71      289  |   -0.88 2616 |   +0.17 1450 |   -1.72 1767 |  Drake
2199  Amari Jedkins             =  -0.71       71  |   -0.52 2279 |   -0.18 1892 |  -10.82 2579 |  Montana
2200  Raúl Villar               =  -0.71      212  |   -0.08 1773 |   -0.63 2420 |   -7.02 2278 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Max Iversen               =  -0.71      333  |   +1.29  481 |   -2.00 3213 |   -5.33 2112 |  North Dakota St.
2202  James Martin              =  -0.71       68  |   -1.21 2884 |   +0.50 1023 |  -15.19 2857 |  Detroit Mercy
2203  Jayshayne Woodard         =  -0.71       77  |   -0.29 2026 |   -0.42 2192 |   -4.24 2015 |  East Carolina
2204  Zach Matulu               =  -0.71      218  |   +0.06 1601 |   -0.77 2554 |   -4.74 2062 |  UAlbany
2205  Ousmane Ndour             =  -0.71      149  |   -0.34 2090 |   -0.37 2134 |   -3.24 1918 |  North Texas
2206  Jaylan Ouwinga            =  -0.71      281  |   -0.88 2619 |   +0.17 1456 |   -4.40 2030 |  Toledo
2207  Kingston McKoy            =  -0.71      180  |   -0.91 2652 |   +0.20 1410 |   -3.34 1925 |  Colgate
2208  Jack Smiley               =  -0.72      236  |   -0.31 2051 |   -0.40 2177 |   -3.36 1927 |  Belmont
2209  Colby Garland             =  -0.72      220  |   -0.59 2336 |   -0.13 1840 |   +1.49 1461 |  Georgia Tech
2210  Kerrington Kiel           =  -0.72      256  |   -0.06 1761 |   -0.66 2446 |   -6.51 2226 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Dusan Eric                =  -0.72       77  |   -0.82 2573 |   +0.10 1541 |  -10.74 2574 |  Manhattan
2212  Ben Brown                 =  -0.72      126  |   -0.95 2692 |   +0.23 1373 |   -1.59 1745 |  Dartmouth
2213  Osiris Grady              =  -0.72      169  |   -1.01 2736 |   +0.29 1289 |  -10.88 2588 |  Sacramento St.
2214  Kenneth Francis Jr.       =  -0.72      110  |   +0.39 1232 |   -1.11 2853 |   -5.98 2173 |  Brown
2215  Ethan Griffin             =  -0.73      111  |   -0.83 2579 |   +0.10 1531 |  -24.07 3159 |  Alcorn
2216  Ben Ndour                 =  -0.73      186  |   -1.61 3094 |   +0.88  648 |  -16.15 2907 |  Florida A&M
2217  Markus Pastorcic-Straun   =  -0.73      139  |   +0.41 1194 |   -1.14 2871 |   -3.53 1943 |  IU Indy
2218  Hassan Koureissi          =  -0.73      161  |   -1.25 2903 |   +0.52 1006 |   -0.52 1648 |  Fordham
2219  DJ Shine                  =  -0.73      232  |   -0.42 2170 |   -0.31 2067 |   -8.06 2365 |  West Florida
2220  Aidan Losiewicz           =  -0.73      104  |   -0.09 1785 |   -0.64 2428 |  -11.09 2604 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Matthew Hampton           =  -0.73      254  |   -0.30 2039 |   -0.43 2203 |   +0.53 1541 |  Chattanooga
2222  Kaiden Myers              =  -0.73       74  |   -0.35 2107 |   -0.38 2144 |   -6.00 2175 |  Rice
2223  Nick Coval                =  -0.73      108  |   -1.39 2990 |   +0.65  863 |   +3.36 1265 |  Davidson
2224  Hamoudy Mashhour          =  -0.74      147  |   +0.22 1410 |   -0.96 2718 |  -17.19 2956 |  Oakland
2225  Jaylen Hunter-Coleman     =  -0.74       75  |   -0.23 1945 |   -0.51 2286 |   -3.54 1946 |  San Francisco
2226  Jordan Ellerbee           =  -0.74      161  |   -1.26 2911 |   +0.52 1010 |   +3.42 1258 |  Butler
2227  Troy Henderson            =  -0.74      105  |   -0.24 1964 |   -0.49 2262 |   +1.88 1420 |  Tennessee
2228  Josh Ojianwuna            =  -0.74      112  |   +0.17 1476 |   -0.91 2677 |   +1.96 1409 |  Ohio St.
2229  Elijah Garner             =  -0.74      200  |   +0.09 1573 |   -0.83 2603 |   -9.40 2475 |  Idaho St.
2230  Jotham Nweke              =  -0.74       97  |   -0.11 1800 |   -0.63 2421 |   +0.60 1538 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Yakhya Diop               =  -0.74      203  |   -1.14 2828 |   +0.40 1155 |   -5.90 2171 |  Mount St. Mary's
2232  Jalik Dunkley             =  -0.74      177  |   -0.12 1819 |   -0.62 2410 |  -12.37 2687 |  Robert Morris
2233  Anderson Diaz             =  -0.74      141  |   -0.19 1897 |   -0.55 2326 |   -1.75 1770 |  Alabama
2234  Justin Menard             =  -0.74      215  |   +0.05 1614 |   -0.80 2575 |   -2.69 1856 |  Colorado St.
2235  Trey Lewis                =  -0.74      204  |   +0.13 1531 |   -0.87 2645 |   -9.17 2460 |  Ball St.
2236  Xavier Thomas             =  -0.74      239  |   -2.07 3217 |   +1.32  350 |   -8.18 2377 |  Saint Peter's
2237  Chad Moodie               =  -0.74      215  |   -0.25 1967 |   -0.50 2271 |   -4.27 2017 |  App State
2238  Clayton Jewell            =  -0.75       93  |   -0.46 2224 |   -0.29 2033 |  -13.92 2794 |  Southeast Mo. St.
2239  Xavier Booker             =  -0.75      147  |   -0.09 1780 |   -0.66 2449 |   +4.35 1167 |  UCLA
2240  Marcus Whitlock           =  -0.75      200  |   +0.38 1236 |   -1.13 2866 |   -4.18 2010 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Jaiden Haynes             =  -0.75      268  |   -0.55 2305 |   -0.20 1915 |   -6.07 2183 |  Youngstown St.
2242  Jayden Williams           =  -0.75      176  |   -0.27 1990 |   -0.49 2253 |   -4.21 2013 |  Ga. Southern
2243  Trevor Frank              =  -0.75       67  |   -0.87 2614 |   +0.12 1515 |  -13.69 2779 |  Portland St.
2244  Adrame Diongue            =  -0.75      112  |   -0.70 2463 |   -0.06 1747 |  -10.04 2531 |  New Mexico St.
2245  Julius Clark              =  -0.76       87  |   -0.95 2690 |   +0.19 1416 |  -14.38 2821 |  North Ala.
2246  Jaden Newell              =  -0.76       94  |   +0.35 1279 |   -1.11 2851 |  -18.55 3010 |  Jacksonville
2247  Karon Boyd                =  -0.76      304  |   -0.65 2409 |   -0.11 1817 |   -7.17 2295 |  Mercer
2248  Cameron Ward              =  -0.76      163  |   +0.36 1272 |   -1.12 2855 |   +6.18 1020 |  Michigan St.
2249  Lucius Gibson-Savadel     =  -0.76      196  |   -0.90 2642 |   +0.14 1488 |  -19.95 3050 |  UMES
2250  KJ Torbert                =  -0.76       94  |   +1.04  638 |   -1.80 3161 |   -5.01 2085 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Duran Parish              =  -0.76       71  |   -1.34 2966 |   +0.58  940 |  -25.02 3178 |  Southern U.
2252  Trevor Roe                =  -0.76      312  |   -0.76 2523 |   -0.01 1684 |  -10.26 2545 |  Le Moyne
2253  De'Vion Lavergne          =  -0.76      197  |   -0.79 2547 |   +0.03 1636 |   -9.12 2458 |  Louisiana
2254  Kameron Tinsley           =  -0.77      243  |   +0.22 1412 |   -0.99 2755 |   -1.28 1711 |  IU Indy
2255  Kaan Onat                 =  -0.77      160  |   -0.66 2414 |   -0.11 1820 |   -2.16 1806 |  UT Martin
2256  Aleix Sempere             =  -0.77      128  |   -0.74 2500 |   -0.03 1718 |   -9.08 2452 |  West Ga.
2257  Aidan Able                =  -0.77      258  |   -0.69 2453 |   -0.08 1780 |  -10.84 2582 |  UMBC
2258  Japhet Moupadele          =  -0.77      147  |   -0.71 2474 |   -0.06 1760 |   -8.52 2404 |  Youngstown St.
2259  Josiah Johnson            =  -0.78      148  |   -1.03 2755 |   +0.26 1334 |   -4.86 2071 |  UC Irvine
2260  Antoine Almuttar          =  -0.78      200  |   -0.04 1726 |   -0.74 2524 |   -9.79 2511 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Donovan Oday              =  -0.78      305  |   +0.97  699 |   -1.74 3148 |   -5.31 2109 |  Troy
2262  Matthew Zobrist           =  -0.78      133  |   -0.31 2046 |   -0.47 2240 |   -4.60 2049 |  Belmont
2263  Dalton Scantlebury        =  -0.78      102  |   -0.22 1942 |   -0.56 2328 |   -5.50 2130 |  Penn
2264  Amani Lyles               =  -0.78      100  |   -0.75 2511 |   -0.03 1714 |   +3.58 1238 |  Cincinnati
2265  DaCory Porter             =  -0.78       69  |   -0.00 1686 |   -0.78 2557 |   -4.39 2027 |  Eastern Mich.
2266  Julius Halaifonua         =  -0.78      217  |   -0.05 1743 |   -0.74 2517 |   +8.25  863 |  Oklahoma St.
2267  Gabrielius Jokubauskas    =  -0.79      138  |   +0.14 1512 |   -0.92 2685 |   -9.51 2487 |  Northern Ky.
2268  JJ Kelly                  =  -0.79      181  |   -0.42 2172 |   -0.37 2130 |   -2.16 1805 |  UTSA
2269  Christian Gibson          =  -0.79      252  |   +0.84  809 |   -1.63 3110 |  -10.04 2532 |  Utah Tech
2270  Bo Aldridge               =  -0.79      171  |   -0.03 1719 |   -0.76 2537 |  -10.10 2534 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Maguire Mitchell          =  -0.79      250  |   -1.16 2849 |   +0.38 1180 |   -2.88 1880 |  Indiana St.
2272  Justus McNair             =  -0.79      199  |   -0.15 1851 |   -0.64 2425 |   -1.98 1788 |  Valparaiso
2273  Malik Olafioye            =  -0.79      137  |   -0.68 2439 |   -0.11 1816 |  -11.49 2632 |  Chicago St.
2274  Keyon Kensie Jr.          =  -0.79       81  |   -0.20 1915 |   -0.59 2370 |   -3.80 1974 |  Nevada
2275  Jack Riley                =  -0.79      278  |   -0.29 2015 |   -0.50 2281 |   -8.56 2408 |  Western Ill.
2276  Donovan Rakotonanahary    =  -0.79      185  |   -0.36 2119 |   -0.43 2200 |   -7.53 2325 |  Northern Ky.
2277  Ray Adams                 =  -0.79      116  |   +0.10 1565 |   -0.89 2664 |   +3.57 1240 |  Seattle U
2278  Davis Molnar              =  -0.79       74  |   -1.82 3162 |   +1.03  550 |   -1.67 1760 |  Furman
2279  Larry Hughes II           =  -0.79      183  |   -1.08 2792 |   +0.29 1284 |  -11.12 2607 |  Sacramento St.
2280  ND Okafor                 =  -0.79      130  |   -1.32 2955 |   +0.53  999 |   +0.94 1508 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Kevin Kearney             =  -0.79      129  |   -0.01 1695 |   -0.79 2566 |  -11.70 2653 |  Manhattan
2282  Chase DeGraffenried       =  -0.80      139  |   -0.60 2350 |   -0.20 1914 |  -13.09 2737 |  Southern Utah
2283  Aaron Womack III          =  -0.80      173  |   -0.49 2254 |   -0.31 2064 |  -15.13 2854 |  Milwaukee
2284  Desmond Williams          =  -0.80       70  |   -0.07 1765 |   -0.73 2510 |   -5.31 2108 |  South Alabama
2285  Thomas Batties II         =  -0.80      288  |   -1.53 3058 |   +0.73  781 |   -9.31 2468 |  Harvard
2286  Keyshawn Mitchell         =  -0.80      260  |   -0.66 2420 |   -0.14 1854 |   -3.54 1945 |  Iona
2287  Mambourou Mara            =  -0.80      166  |   -0.17 1877 |   -0.63 2413 |   +0.26 1569 |  Houston Christian
2288  Jordan Stiemke            =  -0.81      308  |   -0.17 1872 |   -0.63 2423 |   -6.06 2180 |  Jacksonville St.
2289  Dayton Forsythe           =  -0.81      106  |   -0.69 2452 |   -0.12 1827 |   -1.55 1738 |  Oklahoma
2290  Cameron Love              =  -0.81       78  |   +0.19 1451 |   -0.99 2757 |   -3.63 1953 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Gasper Skorjanc           =  -0.81      194  |   -1.79 3154 |   +0.98  575 |   -9.48 2485 |  East Texas A&M
2292  Brandon Rechsteiner       =  -0.81      293  |   -0.35 2106 |   -0.46 2235 |   -6.22 2193 |  Kansas St.
2293  Alex Harper               =  -0.81      141  |   -0.02 1703 |   -0.80 2578 |   -4.36 2023 |  Charleston So.
2294  Tomas Valentiny           =  -0.81       90  |   -0.81 2558 |   -0.01 1686 |   +0.00 1599 |  Stony Brook
2295  Evan Morton               =  -0.81      159  |   +0.10 1563 |   -0.92 2682 |  -12.85 2723 |  UMBC
2296  Justin Payne              =  -0.81       92  |   -0.63 2381 |   -0.19 1900 |  -15.76 2882 |  Morehead St.
2297  Ryan Curry                =  -0.82      324  |   -0.29 2022 |   -0.52 2300 |   -4.29 2018 |  Army West Point
2298  Evan Haywood              =  -0.82      241  |   +0.40 1209 |   -1.22 2919 |   -1.46 1725 |  Pepperdine
2299  Deuce Drake               =  -0.82       99  |   +0.40 1216 |   -1.22 2915 |   -6.62 2237 |  Temple
2300  Joey Hart                 =  -0.82       69  |   -0.37 2123 |   -0.45 2226 |  -17.00 2946 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Armonii Benjamin          =  -0.82       87  |   -0.67 2432 |   -0.15 1860 |  -25.67 3190 |  Southern U.
2302  Tarik Fadel Mula          =  -0.82       74  |   -0.92 2664 |   +0.10 1538 |   -7.11 2286 |  IU Indy
2303  Trent Middleton Jr.       =  -0.83      110  |   -0.64 2400 |   -0.19 1897 |   -8.74 2424 |  Louisiana
2304  Andre Mills               =  -0.83      197  |   -0.17 1866 |   -0.66 2454 |   +2.21 1386 |  Maryland
2305  Afan Trnka                =  -0.83      229  |   -1.05 2767 |   +0.22 1381 |   -9.08 2453 |  Southern Ind.
2306  Samuel Obenjo             =  -0.83      180  |   -1.10 2809 |   +0.27 1311 |  -14.25 2814 |  Robert Morris
2307  Cameron Hiatt             =  -0.83      177  |   -0.03 1712 |   -0.80 2582 |   -7.12 2287 |  Dartmouth
2308  Mykolaus Ivanauskas       =  -0.84      112  |   -0.44 2198 |   -0.39 2163 |   -2.21 1810 |  NIU
2309  DJ Daniel                 =  -0.84      123  |   -0.19 1903 |   -0.64 2435 |  -11.22 2618 |  Gardner-Webb
2310  Mason Watkins             =  -0.84      222  |   -1.75 3141 |   +0.92  620 |  -10.59 2568 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Lucas Hobin               =  -0.84      272  |   +0.75  869 |   -1.59 3099 |   -2.87 1878 |  Air Force
2312  Joven Dulay               =  -0.85      104  |   +0.83  814 |   -1.67 3129 |  -11.82 2659 |  Idaho St.
2313  Brian Amuneke             =  -0.85      263  |   +0.94  721 |   -1.79 3160 |   -2.31 1820 |  Fresno St.
2314  Jamar Livingston          =  -0.85      104  |   -1.12 2819 |   +0.27 1314 |  -10.39 2552 |  Youngstown St.
2315  Mason Nicholson           =  -0.85      105  |   -0.23 1950 |   -0.62 2405 |   -3.67 1958 |  Georgia St.
2316  Jalen StClair             =  -0.85      111  |   -0.56 2313 |   -0.29 2039 |   -7.28 2300 |  Delaware St.
2317  Redd Thompson Jr.         =  -0.85      302  |   -0.45 2220 |   -0.40 2171 |   -6.90 2268 |  Mount St. Mary's
2318  AJ Patterson              =  -0.86      132  |   -0.32 2063 |   -0.54 2310 |   -6.39 2209 |  Air Force
2319  Ross Candelino            =  -0.86      295  |   +0.52 1090 |   -1.38 3009 |   -2.68 1853 |  Fresno St.
2320  Wyatt Triestman           =  -0.86      133  |   -1.27 2917 |   +0.41 1148 |   -7.22 2296 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Duor Duor                 =  -0.86      127  |   -0.98 2715 |   +0.12 1520 |  -11.63 2646 |  N.C. Central
2322  Taj Walters               =  -0.87      146  |   +0.09 1580 |   -0.96 2716 |   -9.57 2494 |  Little Rock
2323  Zion Sensley              =  -0.87      285  |   -0.27 1999 |   -0.60 2378 |   +0.96 1503 |  LMU (CA)
2324  Austin Goode              =  -0.87      160  |   -1.07 2776 |   +0.20 1413 |  -12.90 2729 |  Cal Poly
2325  Thomas Ndong              =  -0.87       92  |   -0.38 2132 |   -0.50 2272 |   +1.88 1421 |  Saint Mary's (CA)
2326  Colby Duggan              =  -0.88      175  |   -0.88 2621 |   +0.00 1662 |   +4.13 1185 |  Boston College
2327  Felipe Patino             =  -0.88      166  |   -1.04 2757 |   +0.16 1465 |  -11.75 2655 |  Stonehill
2328  Max Garcia-Plata          =  -0.88       96  |   -0.62 2379 |   -0.25 1996 |  -18.03 2989 |  UIW
2329  Bencao Vungo              =  -0.88      277  |   -0.56 2314 |   -0.32 2068 |  -18.34 3001 |  Texas Southern
2330  Derek Edmond              =  -0.88      261  |   -1.01 2732 |   +0.13 1499 |   -6.61 2235 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Justas Stonkus            =  -0.88      231  |   -0.27 1997 |   -0.61 2386 |   -3.82 1975 |  California Baptist
2332  Carson Schwieger          =  -0.88      166  |   -0.64 2392 |   -0.25 1978 |   -2.21 1811 |  Tulane
2333  Brennan Miller            =  -0.88      193  |   -0.11 1811 |   -0.77 2546 |   -9.32 2470 |  SIUE
2334  Louis Bond                =  -0.88      336  |   +0.63  984 |   -1.51 3070 |   -2.69 1857 |  Northeastern
2335  Babacar Sane              =  -0.88       99  |   -0.23 1947 |   -0.65 2442 |   +4.16 1183 |  St. John's (NY)
2336  Ray Cuevas                =  -0.88      207  |   -2.23 3238 |   +1.34  340 |   -4.92 2077 |  Brown
2337  Andrew Alia               =  -0.89      235  |   +0.19 1449 |   -1.08 2828 |   -3.15 1907 |  Drake
2338  Ma'Shy Hill               =  -0.89       71  |   -0.94 2678 |   +0.05 1594 |  -12.90 2728 |  Jacksonville St.
2339  Rashawn Inglemon          =  -0.89      285  |   +1.10  602 |   -1.99 3211 |   -3.14 1905 |  Campbell
2340  Isaiah Kalala             =  -0.89       86  |   -1.32 2956 |   +0.43 1105 |   -8.81 2434 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  T.J. Caldwell             =  -0.89      193  |   +0.47 1141 |   -1.36 2998 |   -1.12 1698 |  UAB
2342  Joseph Hunter             =  -0.89      125  |   -0.26 1980 |   -0.63 2415 |  -21.16 3094 |  Southern U.
2343  Arterio Morris            =  -0.89      126  |   -0.93 2671 |   +0.04 1614 |  -15.50 2869 |  Tennessee St.
2344  Nicholas Errica           =  -0.89       72  |   -0.67 2427 |   -0.23 1950 |  -11.57 2641 |  Charleston So.
2345  Leopold Levillain         =  -0.89       67  |   -0.82 2570 |   -0.07 1769 |  -13.23 2742 |  New Mexico St.
2346  Jaiun Simon               =  -0.89       96  |   -0.89 2627 |   -0.01 1681 |   +0.44 1550 |  Dayton
2347  Augusto Cassia            =  -0.90      202  |   -1.85 3172 |   +0.95  595 |   +1.96 1408 |  UTEP
2348  Clem Edomwonyin           =  -0.90      147  |   -0.60 2351 |   -0.30 2045 |   -6.82 2258 |  Drexel
2349  Ebenezer Ogoh             =  -0.90       72  |   -0.29 2016 |   -0.61 2392 |  -21.76 3114 |  UMES
2350  Nasir Mann                =  -0.90      348  |   +1.31  467 |   -2.21 3245 |   -6.64 2240 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Bryan Ndjonga             =  -0.90      192  |   -0.68 2442 |   -0.22 1941 |   +0.81 1518 |  Stony Brook
2352  Mason Fuentes             =  -0.90       74  |   -0.76 2525 |   -0.14 1853 |  -24.37 3163 |  Stetson
2353  Jayden Cooper             =  -0.90      153  |   -1.55 3069 |   +0.65  862 |   -6.54 2230 |  ETSU
2354  Kilian Brockhoff          =  -0.90      105  |   -0.74 2502 |   -0.16 1876 |   -5.35 2116 |  Eastern Mich.
2355  Jordan Brathwaite         =  -0.90      267  |   -0.77 2532 |   -0.13 1836 |   -8.39 2390 |  Yale
2356  Brendan Martin            =  -0.90       70  |   -1.03 2749 |   +0.12 1513 |   -8.54 2407 |  Air Force
2357  Junseok Yeo               =  -0.90      225  |   -1.72 3132 |   +0.81  712 |   +6.78  964 |  Seattle U
2358  Miikka Muurinen           =  -0.91      165  |   -0.24 1965 |   -0.66 2455 |   +4.31 1171 |  Arkansas
2359  Ethan Sage                =  -0.91      153  |   +0.05 1618 |   -0.96 2719 |   -3.53 1944 |  Belmont
2360  Logan Rodriguez           =  -0.91       80  |   -1.88 3180 |   +0.97  580 |  -12.06 2674 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Veniamin Abosi            =  -0.91      150  |   -1.84 3169 |   +0.93  614 |   -1.61 1750 |  UC Davis
2362  Treysen Eaglestaff        =  -0.91      173  |   +0.55 1069 |   -1.46 3047 |   -6.07 2182 |  UC San Diego
2363  Dwayne Wimbley, Jr.       =  -0.91      251  |   -1.52 3051 |   +0.60  916 |   -2.46 1836 |  Massachusetts
2364  Zyree Collins             =  -0.91      256  |   -1.01 2734 |   +0.10 1544 |   -9.39 2473 |  Austin Peay
2365  Dom Aekins                =  -0.92      228  |   -0.54 2292 |   -0.37 2137 |   -6.63 2238 |  Youngstown St.
2366  Chace Watley              =  -0.92      313  |   -0.04 1733 |   -0.88 2654 |   -7.36 2306 |  Wofford
2367  Davis Kern                =  -0.92      191  |   -0.21 1919 |   -0.71 2490 |   -0.46 1643 |  South Dakota St.
2368  Cristian Sanon            =  -0.92      168  |   -0.75 2510 |   -0.17 1882 |  -11.46 2630 |  N.C. Central
2369  Ian Imegwu                =  -0.92      100  |   -0.43 2183 |   -0.49 2263 |   -6.33 2204 |  Cornell
2370  Chiante Tramble           =  -0.93       90  |   -0.27 1995 |   -0.66 2444 |   -9.95 2525 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Xinyi Li                  =  -0.93       85  |   -0.20 1912 |   -0.73 2515 |  -17.03 2948 |  LIU
2372  Brandon McCreesh          =  -0.93      235  |   -1.10 2807 |   +0.17 1453 |  -13.62 2772 |  UIW
2373  Jaylin Craine             =  -0.94       85  |   -1.33 2962 |   +0.40 1163 |  -26.74 3204 |  Alcorn
2374  Victor Yimga Moukouri     =  -0.94      124  |   -0.24 1955 |   -0.70 2483 |   -8.49 2397 |  Abilene Christian
2375  Nas Hart                  =  -0.94      191  |   -0.75 2516 |   -0.19 1902 |   -4.60 2047 |  Quinnipiac
2376  Regimantas Ciunys         =  -0.94       70  |   -0.80 2548 |   -0.15 1865 |  -21.27 3100 |  UMBC
2377  Tom Beattie               =  -0.95      156  |   +0.59 1027 |   -1.54 3076 |   -5.28 2107 |  UC San Diego
2378  Teshaun Steele            =  -0.95      275  |   -1.37 2977 |   +0.42 1130 |   -7.45 2316 |  New Haven
2379  Ebo Wilson                =  -0.95       70  |   -0.73 2496 |   -0.21 1936 |  -22.98 3148 |  Jackson St.
2380  Da'Mori Lytch             =  -0.95      150  |   +0.11 1551 |   -1.06 2810 |   -6.10 2186 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Marcus Banks              =  -0.95      234  |   -0.10 1792 |   -0.85 2624 |   -6.60 2234 |  The Citadel
2382  Tyler Thompson            =  -0.95      169  |   -0.91 2650 |   -0.04 1730 |  -11.19 2615 |  Montana
2383  Xavier Shegog             =  -0.95       76  |   -1.38 2985 |   +0.43 1121 |  -17.18 2954 |  West Ga.
2384  Isaiah Rogers             =  -0.95      129  |   -0.75 2517 |   -0.20 1918 |   +2.78 1325 |  Stanford
2385  Kyler D'Augustino         =  -0.95      109  |   -1.23 2889 |   +0.28 1305 |   -4.01 1992 |  Ohio
2386  Will Davies               =  -0.96      323  |   +1.07  626 |   -2.02 3216 |   -5.81 2160 |  Vermont
2387  Peyton Heiss              =  -0.96      190  |   -0.99 2723 |   +0.04 1618 |   -2.32 1822 |  IU Indy
2388  Jacob Hogarth             =  -0.96      125  |   -0.87 2609 |   -0.09 1789 |   -4.10 2002 |  James Madison
2389  Azmar Abdullah            =  -0.96      237  |   -0.81 2564 |   -0.14 1857 |   -1.83 1777 |  Boston U.
2390  Andrew Hilman             =  -0.96      209  |   -0.30 2033 |   -0.66 2447 |   +0.32 1564 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  DeAndre Lewis             =  -0.96      130  |   -0.11 1801 |   -0.85 2625 |   -3.67 1957 |  Purdue Fort Wayne
2392  Josiah Davis              =  -0.96      225  |   -0.88 2617 |   -0.09 1784 |   -5.15 2097 |  CSUN
2393  AJ Dixon                  =  -0.96       82  |   -0.59 2331 |   -0.38 2145 |   -6.87 2261 |  Utah Valley
2394  Akbar Waheed III          =  -0.96       74  |   -1.20 2879 |   +0.24 1358 |   -2.70 1860 |  St. Bonaventure
2395  Mike White                =  -0.97      147  |   +0.18 1458 |   -1.15 2873 |  -17.87 2982 |  ULM
2396  Caden Diggs               =  -0.97      107  |   +0.25 1383 |   -1.21 2914 |  -10.88 2587 |  Troy
2397  TJ.COPE                   =  -0.97      183  |   -0.97 2699 |   -0.00 1675 |   -9.41 2476 |  Tarleton St.
2398  Mac Wrecke                =  -0.97       81  |   -1.87 3178 |   +0.90  630 |  -15.98 2894 |  Green Bay
2399  Kade Speckman             =  -0.97       68  |   -0.73 2493 |   -0.24 1966 |  -10.53 2563 |  Indiana St.
2400  Elijah Hayeems            =  -0.97       86  |   -1.30 2939 |   +0.33 1234 |   -7.15 2291 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Ismail Habib              =  -0.97      239  |   -0.60 2354 |   -0.37 2132 |  -11.74 2654 |  UIW
2402  Julius King, Jr.          =  -0.97       70  |   -0.10 1798 |   -0.87 2644 |  -14.37 2820 |  West Florida
2403  Darius Lopes              =  -0.98      254  |   -0.94 2681 |   -0.04 1722 |   -6.31 2202 |  Maine
2404  Isaiah Brown              =  -0.98       90  |   +0.12 1546 |   -1.10 2841 |  -16.52 2927 |  North Florida
2405  Junior Sileu              =  -0.98       78  |   -1.20 2875 |   +0.22 1391 |  -16.98 2942 |  Nicholls
2406  Makhai Valentine          =  -0.98      186  |   -0.86 2602 |   -0.12 1829 |   +5.16 1101 |  George Mason
2407  Etienne Strothers         =  -0.98      157  |   -0.94 2674 |   -0.05 1739 |  -13.46 2761 |  Hampton
2408  Grant Gondrezick II       =  -0.98       68  |   -0.05 1744 |   -0.94 2698 |  -14.53 2827 |  Jacksonville St.
2409  Assane Mbaye              =  -0.99      108  |   -1.18 2859 |   +0.19 1426 |  -19.75 3041 |  Florida A&M
2410  Eli DeLaurier             =  -0.99      130  |   -0.04 1732 |   -0.95 2709 |   -3.69 1965 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Davis Bynum               =  -0.99      113  |   -0.62 2376 |   -0.37 2131 |  -22.36 3130 |  Prairie View
2412  Casmir Chavis             =  -0.99      241  |   -1.45 3022 |   +0.46 1073 |   -2.18 1807 |  North Texas
2413  Kaidon Rayfield           =  -0.99      142  |   -1.32 2957 |   +0.33 1235 |  -11.57 2640 |  Northern Colo.
2414  Ian Smikle                =  -0.99      116  |   +0.09 1578 |   -1.08 2833 |  -12.26 2680 |  UNI
2415  Josh Smith                =  -0.99      120  |   -0.47 2240 |   -0.52 2298 |   -2.42 1832 |  Duquesne
2416  Robert Cowherd            =  -1.00      166  |   +0.23 1398 |   -1.23 2925 |  -17.35 2958 |  ULM
2417  Peyton White              =  -1.00      173  |   -0.16 1861 |   -0.84 2611 |   +1.21 1484 |  Nevada
2418  Ryan Bewley               =  -1.00      130  |   -0.97 2707 |   -0.03 1706 |  -15.04 2845 |  LIU
2419  Izaiah Day                =  -1.00      101  |   +0.73  889 |   -1.73 3144 |  -16.82 2934 |  Morehead St.
2420  Ore Odutayo               =  -1.01      270  |   -0.95 2689 |   -0.06 1753 |   -3.70 1967 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Bennett Basich            =  -1.01      146  |   -1.18 2858 |   +0.16 1459 |   -3.84 1976 |  NIU
2422  Dylan Faulkner            =  -1.01      259  |   +0.63  985 |   -1.64 3112 |   +1.05 1496 |  Clemson
2423  Darius Kane               =  -1.01      155  |   -0.11 1804 |   -0.91 2675 |  -13.50 2764 |  N.C. Central
2424  Tarris Bouie              =  -1.02      100  |   -0.77 2529 |   -0.25 1980 |   -2.02 1793 |  Alabama
2425  Charles Barnes            =  -1.02      160  |   -0.29 2017 |   -0.73 2509 |   -8.28 2380 |  UNC Greensboro
2426  Anthony Finkley           =  -1.02      211  |   -0.37 2121 |   -0.65 2439 |   -3.97 1988 |  La Salle
2427  Uchenna Amene             =  -1.02       79  |   -0.76 2520 |   -0.26 2005 |  -11.32 2621 |  Central Mich.
2428  Jaquan Johnson            =  -1.02      149  |   -0.42 2174 |   -0.60 2379 |   +2.71 1330 |  Iowa St.
2429  Daylon Dickerson          =  -1.02      175  |   -0.40 2154 |   -0.62 2407 |  -10.16 2540 |  West Florida
2430  Jaylen Jones              =  -1.02      162  |   +0.32 1315 |   -1.35 2984 |  -14.36 2818 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Abdoulaye Fall            =  -1.02      185  |   -1.80 3157 |   +0.78  748 |   -7.32 2303 |  UAlbany
2432  Jake Blackburn            =  -1.03      108  |   -0.62 2380 |   -0.40 2174 |   -6.72 2247 |  Binghamton
2433  Elijah Kelly              =  -1.03      177  |   -1.34 2964 |   +0.31 1256 |   -4.93 2079 |  Longwood
2434  Trey Patterson            =  -1.04      183  |   -0.75 2513 |   -0.28 2032 |   -9.83 2516 |  Saint Peter's
2435  JR Jacobs                 =  -1.04      241  |   -0.81 2561 |   -0.23 1951 |   -9.45 2479 |  FDU
2436  Jalen Haynes              =  -1.04      117  |   -0.78 2540 |   -0.26 2001 |   -2.83 1871 |  Dayton
2437  Tyler Mrus                =  -1.04      231  |   +0.03 1638 |   -1.07 2826 |   -6.73 2250 |  The Citadel
2438  Gio Sanford               =  -1.04      146  |   -1.27 2921 |   +0.23 1369 |  -13.67 2778 |  Southeastern La.
2439  Deion Ware                =  -1.04       87  |   -0.16 1863 |   -0.88 2658 |  -17.53 2964 |  Louisiana
2440  Jace Posey                =  -1.04      214  |   +0.49 1122 |   -1.53 3075 |   -5.85 2165 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Frank Oguche              =  -1.04      159  |   -0.04 1736 |   -1.00 2762 |   -2.32 1823 |  Charlotte
2442  Manasseh Stackhouse       =  -1.05      187  |   +0.40 1215 |   -1.44 3039 |   -3.10 1898 |  IU Indy
2443  Taison Chatman            =  -1.05      176  |   -0.66 2416 |   -0.39 2161 |   -2.52 1843 |  Utah
2444  Cameron Williams          =  -1.05      110  |   -0.03 1714 |   -1.02 2775 |   -8.94 2445 |  Kent St.
2445  William Kassi             =  -1.05      119  |   +0.45 1158 |   -1.50 3065 |  -20.37 3063 |  Oakland
2446  Quincy Wadley             =  -1.05       88  |   +0.38 1244 |   -1.43 3032 |   -5.61 2144 |  Oklahoma
2447  Abdou Khadre Kébé         =  -1.05      299  |   -0.84 2587 |   -0.21 1930 |   -7.64 2335 |  Mount St. Mary's
2448  Lucas Lueth               =  -1.05      237  |   -0.45 2216 |   -0.60 2382 |   -3.68 1962 |  Penn
2449  Kellen Hampton            =  -1.05       81  |   -0.51 2271 |   -0.54 2315 |   -7.33 2304 |  Hawaii
2450  Alessio Calamita          =  -1.06      135  |   -0.79 2545 |   -0.27 2011 |   -5.34 2113 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Dalen Davis               =  -1.06      151  |   -1.47 3029 |   +0.41 1135 |   -5.56 2140 |  Princeton
2452  Jalen Kampen              =  -1.06      173  |   -0.03 1716 |   -1.03 2779 |   -8.59 2413 |  Central Mich.
2453  Yaniel Rivera             =  -1.06      210  |   -1.48 3034 |   +0.43 1123 |   -7.47 2317 |  Abilene Christian
2454  U-Mier Graham             =  -1.06      251  |   -0.80 2552 |   -0.26 2002 |   -6.36 2205 |  UAlbany
2455  Malachi Brown             =  -1.06      187  |   -0.81 2565 |   -0.24 1976 |   -7.99 2363 |  Western Caro.
2456  Dionjahe Thomas           =  -1.06       98  |   -0.68 2440 |   -0.38 2150 |  -14.29 2817 |  Northwestern St.
2457  Lenni Kunzewitsch         =  -1.06      150  |   +1.08  617 |   -2.14 3235 |   -3.78 1973 |  South Alabama
2458  Davee Flowers             =  -1.06      145  |   -0.00 1683 |   -1.06 2809 |  -13.49 2762 |  Western Ill.
2459  Jeremiah Kwarteng         =  -1.06      163  |   -1.07 2778 |   +0.01 1653 |   -7.86 2353 |  Morgan St.
2460  Jordan Buzzard            =  -1.06       69  |   -0.98 2713 |   -0.09 1783 |  -17.79 2974 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Aiden Derkack             =  -1.06      297  |   -0.63 2390 |   -0.43 2206 |   +1.80 1428 |  Dayton
2462  Josh Scott                =  -1.06      182  |   -0.76 2527 |   -0.30 2051 |  -11.87 2664 |  Lipscomb
2463  Isaiah Kerr               =  -1.07       73  |   -0.03 1722 |   -1.03 2784 |  -11.52 2636 |  Hawaii
2464  Shia Francis              =  -1.07       79  |   +0.14 1504 |   -1.21 2911 |  -30.21 3239 |  Eastern Ill.
2465  Leo Beath                 =  -1.07      211  |   +0.05 1617 |   -1.12 2856 |   -5.14 2094 |  UC San Diego
2466  Jordan Cain               =  -1.07       95  |   -1.43 3014 |   +0.36 1199 |  -11.13 2609 |  Western Ill.
2467  Easton Reagan             =  -1.07      189  |   -1.63 3104 |   +0.56  967 |   -4.42 2032 |  UC Riverside
2468  Belal El Shakery          =  -1.07      107  |   +0.15 1503 |   -1.22 2917 |  -21.13 3092 |  Oakland
2469  Jayden Teat               =  -1.07      264  |   -0.47 2235 |   -0.60 2385 |  -10.73 2573 |  Le Moyne
2470  Latif Diouf               =  -1.07      169  |   -0.06 1755 |   -1.01 2771 |   -6.71 2246 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Ashton Walker             =  -1.08      228  |   -1.12 2818 |   +0.04 1611 |  -13.87 2788 |  Monmouth
2472  Hunter Te Ratana          =  -1.08      156  |   -1.07 2782 |   -0.00 1671 |  -16.92 2938 |  Mercyhurst
2473  Courtney Wallace          =  -1.08      237  |   -0.88 2615 |   -0.20 1924 |   -6.96 2273 |  Yale
2474  Sebastian Hartmann        =  -1.08      166  |   -0.44 2192 |   -0.64 2433 |   -4.55 2043 |  Kansas City
2475  Jacob Hudson              =  -1.08       76  |   -1.28 2923 |   +0.20 1414 |  -28.54 3224 |  Gardner-Webb
2476  Trevor Manhertz           =  -1.08      116  |   -0.17 1870 |   -0.91 2678 |   +6.72  970 |  Indiana
2477  Braden Housley            =  -1.08      204  |   -0.17 1871 |   -0.91 2679 |   -2.11 1803 |  Utah Valley
2478  David Simonovic           =  -1.08      201  |   -0.02 1708 |   -1.06 2812 |   -6.24 2195 |  Drexel
2479  Cameron Wallace           =  -1.09      218  |   -0.14 1842 |   -0.94 2704 |   -5.61 2145 |  Southern Miss.
2480  Akira Jacobs              =  -1.09      191  |   +0.11 1549 |   -1.20 2898 |   -0.12 1606 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Thomas Zorbas             =  -1.09       98  |   -0.34 2086 |   -0.75 2533 |  -12.42 2693 |  Oral Roberts
2482  Alex Kazanecki            =  -1.09       99  |   -0.59 2341 |   -0.50 2266 |   -7.70 2340 |  Delaware
2483  Bukky Oboye               =  -1.09      151  |   +0.55 1066 |   -1.64 3116 |   +2.63 1337 |  Auburn
2484  Makai Kvamme              =  -1.09      292  |   +0.03 1641 |   -1.12 2858 |   -8.63 2417 |  Western Ill.
2485  Makhi Myles               =  -1.09      126  |   +1.04  643 |   -2.13 3232 |  -22.80 3144 |  Stetson
2486  Tyler McKinley            =  -1.09      100  |   -1.03 2754 |   -0.06 1761 |   -3.15 1908 |  Charlotte
2487  JT Rock                   =  -1.09       78  |   -0.48 2245 |   -0.62 2403 |  -13.71 2781 |  Kansas St.
2488  Malik Johnson             =  -1.09       67  |   -0.13 1833 |   -0.97 2726 |  -17.81 2975 |  Idaho St.
2489  Bryson Cokley             =  -1.10      218  |   +0.03 1643 |   -1.13 2860 |   -7.51 2322 |  Elon
2490  SIMMMARTEN.SAADI          =  -1.10       93  |   +0.11 1555 |   -1.21 2905 |  -17.85 2980 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Nedas Cholevinskas        =  -1.10       79  |   -0.60 2345 |   -0.50 2276 |  -11.86 2662 |  Quinnipiac
2492  Mihailo Stijovic          =  -1.10       88  |   -1.47 3030 |   +0.37 1186 |  -21.81 3118 |  Florida A&M
2493  Sean Stewart              =  -1.11       83  |   -0.38 2137 |   -0.72 2502 |   -2.90 1883 |  Oregon
2494  Dayan Nessah              =  -1.11      172  |   -1.00 2730 |   -0.10 1808 |   -2.06 1798 |  Loyola Chicago
2495  Collin Kuhl               =  -1.11      194  |   +0.72  895 |   -1.83 3168 |  -21.80 3117 |  Stetson
2496  K'Jei Parker              =  -1.11      132  |   -1.80 3156 |   +0.69  828 |   -8.42 2393 |  Ball St.
2497  Clayton Everett, Jr       =  -1.11       73  |   -0.68 2434 |   -0.43 2213 |  -14.28 2816 |  South Carolina St.
2498  Brady Shoulders           =  -1.11      277  |   -0.01 1697 |   -1.10 2847 |   -9.32 2471 |  Mercer
2499  Kevin de Kovachich        =  -1.11       82  |   -1.11 2815 |   +0.00 1666 |   -8.77 2427 |  Middle Tenn.
2500  MJ Russell                =  -1.11      145  |   -0.68 2444 |   -0.43 2208 |   -4.74 2061 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Gavin Edwards             =  -1.11       76  |   -0.37 2127 |   -0.74 2526 |  -24.89 3175 |  Wagner
2502  Aidan Braccia             =  -1.12       95  |   -0.49 2253 |   -0.63 2417 |   -4.40 2029 |  San Francisco
2503  Samuele Miccoli           =  -1.12      306  |   -0.61 2358 |   -0.51 2285 |   -5.62 2146 |  Niagara
2504  Ralfs Rudusans            =  -1.12      107  |   -1.05 2768 |   -0.06 1759 |   -8.60 2415 |  Lehigh
2505  Taj Glover                =  -1.12       81  |   -0.48 2249 |   -0.64 2426 |  -15.80 2883 |  Sacramento St.
2506  All Wright                =  -1.12      266  |   -0.19 1890 |   -0.93 2693 |   +0.23 1572 |  LMU (CA)
2507  Alex Montes               =  -1.12       87  |   -1.01 2737 |   -0.11 1813 |  -16.98 2943 |  Florida A&M
2508  Luca Soroa Schaller       =  -1.12      351  |   +0.04 1630 |   -1.17 2885 |  -12.66 2708 |  Bucknell
2509  Cam Gillus                =  -1.12      276  |   -1.68 3121 |   +0.56  970 |   -2.31 1821 |  Howard
2510  Kai McGrew                =  -1.12       78  |   -0.90 2633 |   -0.23 1952 |  -13.92 2793 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Tucker Anderson           =  -1.13      112  |   -0.75 2514 |   -0.38 2146 |  -13.97 2798 |  Central Ark.
2512  Jeremiah Evans            =  -1.13       88  |   -1.30 2941 |   +0.17 1449 |  -16.16 2908 |  Louisiana
2513  Momo Nkugwa               =  -1.13      220  |   +0.16 1483 |   -1.29 2964 |   -9.79 2510 |  Vermont
2514  Vinny Sigona              =  -1.13      184  |   -0.59 2339 |   -0.54 2312 |  -12.80 2719 |  Canisius
2515  RJ Smith                  =  -1.13      150  |   -1.54 3059 |   +0.40 1151 |   -7.25 2298 |  La Salle
2516  Yuto Yamanouchi-Williams  =  -1.13      131  |   -1.16 2843 |   +0.03 1635 |  -12.84 2722 |  Southern Ind.
2517  Raphel Laurent            =  -1.14      224  |   -0.41 2163 |   -0.73 2512 |   -7.47 2318 |  Central Conn. St.
2518  Sentinel Moore            =  -1.14      161  |   -0.36 2111 |   -0.78 2564 |   -6.42 2210 |  Campbell
2519  Leo Ricketts              =  -1.14      191  |   -0.57 2318 |   -0.58 2359 |  -15.03 2844 |  Loyola Maryland
2520  Gage Howard               =  -1.14      123  |   -0.78 2535 |   -0.36 2121 |  -15.66 2878 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Kam Martin                =  -1.14      214  |   -0.78 2534 |   -0.36 2126 |   -9.56 2493 |  Denver
2522  Mason Blackwood           =  -1.14      103  |   -0.64 2398 |   -0.50 2277 |   -3.47 1937 |  St. Bonaventure
2523  Jayden Wright             =  -1.14      178  |   -0.44 2200 |   -0.70 2478 |  -20.40 3065 |  Eastern Ill.
2524  Shadrak Lasu              =  -1.15      146  |   -1.21 2882 |   +0.06 1589 |  -11.47 2631 |  Eastern Ky.
2525  Ahmad Henderson II        =  -1.15      155  |   -1.51 3046 |   +0.36 1208 |   -0.78 1672 |  UIC
2526  Cooper Kesler             =  -1.15      294  |   -0.55 2306 |   -0.60 2377 |   -5.42 2124 |  Lafayette
2527  D'Aundre Samuels          =  -1.15      168  |   -0.34 2097 |   -0.81 2590 |   -2.68 1854 |  Houston Christian
2528  Dylan Godfrey             =  -1.15      224  |   -0.25 1971 |   -0.90 2668 |   -4.54 2042 |  Binghamton
2529  Sam Donald                =  -1.15      327  |   +0.39 1225 |   -1.54 3080 |   -8.85 2438 |  Bellarmine
2530  Caleb Zhu                 =  -1.15      132  |   -1.15 2836 |   -0.01 1683 |   -8.93 2444 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Cam Lowe                  =  -1.16      240  |   +1.34  447 |   -2.50 3266 |  -10.28 2546 |  Wofford
2532  Bobby Crawford Jr         =  -1.16      150  |   -0.36 2114 |   -0.80 2581 |   -6.62 2236 |  UTRGV
2533  Mohamed Diakite           =  -1.16      221  |   +0.04 1632 |   -1.20 2899 |  -10.30 2548 |  East Texas A&M
2534  Semaj Carter              =  -1.16       74  |   -0.63 2385 |   -0.53 2302 |  -17.85 2981 |  Montana
2535  Narit Chotikavanic        =  -1.16      172  |   -0.47 2239 |   -0.69 2468 |   -2.80 1868 |  SFA
2536  Lance Carr                =  -1.16      224  |   -1.44 3020 |   +0.28 1299 |  -17.38 2960 |  ULM
2537  Samuel Shoptaw            =  -1.16      125  |   -0.60 2352 |   -0.56 2337 |   -4.75 2064 |  South Alabama
2538  Tyler Weaver              =  -1.16       98  |   -0.42 2176 |   -0.74 2522 |   -6.72 2249 |  Utah Valley
2539  Cam McDaniels             =  -1.16      185  |   -0.11 1809 |   -1.05 2799 |   +2.56 1341 |  UTEP
2540  Cameron Brown             =  -1.16      104  |   -0.34 2094 |   -0.82 2601 |  -13.41 2758 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Christian Winborne        =  -1.17      181  |   -0.38 2142 |   -0.78 2563 |   -8.59 2411 |  Nicholls
2542  Johann Pautsch            =  -1.17      133  |   -0.45 2203 |   -0.72 2498 |  -12.87 2724 |  Southern Ind.
2543  Shamiere Green            =  -1.17      234  |   -1.33 2959 |   +0.16 1467 |   -8.36 2389 |  Lindenwood
2544  Arop Arop                 =  -1.17       66  |   -0.19 1908 |   -0.98 2743 |  -17.91 2985 |  Nicholls
2545  Danny Young               =  -1.18      181  |   -1.03 2748 |   -0.15 1863 |   -9.31 2469 |  New Haven
2546  Ras Elijah Godbolt        =  -1.18      121  |   -1.17 2857 |   -0.01 1687 |  -14.18 2810 |  FDU
2547  Gavin Griffiths           =  -1.18      228  |   -0.33 2078 |   -0.85 2629 |   -4.71 2057 |  Temple
2548  Gregory Lawson            =  -1.19       81  |   -1.23 2891 |   +0.05 1607 |   -8.71 2422 |  Eastern Mich.
2549  Liam Koelsch              =  -1.19      111  |   -0.12 1817 |   -1.07 2827 |   -9.53 2490 |  Northeastern
2550  Jack Collins              =  -1.19      262  |   -1.56 3077 |   +0.37 1193 |  -13.77 2783 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Phoenix Gill              =  -1.19      180  |   -1.42 3008 |   +0.23 1377 |   -6.68 2243 |  Northwestern
2552  Rich Barron               =  -1.19      119  |   -1.30 2937 |   +0.11 1527 |  -11.03 2600 |  Toledo
2553  Dre Kindell               =  -1.20      277  |   +0.22 1413 |   -1.42 3028 |   -2.86 1877 |  Drake
2554  Bastien Rieber            =  -1.20      317  |   -0.16 1858 |   -1.04 2796 |   -6.43 2212 |  Niagara
2555  Melian Martinez           =  -1.20       68  |   -0.33 2067 |   -0.88 2652 |  -21.22 3098 |  Bethune-Cookman
2556  Mathok Majok              =  -1.20      104  |   -0.33 2068 |   -0.88 2656 |  -10.71 2572 |  Charleston So.
2557  Jaylen Peterson           =  -1.21      226  |   -0.13 1834 |   -1.08 2829 |  -12.40 2691 |  Presbyterian
2558  Max Green                 =  -1.21      227  |   -0.96 2698 |   -0.24 1972 |   -2.35 1827 |  Col. of Charleston
2559  RJ Taylor                 =  -1.21      222  |   -0.00 1680 |   -1.21 2904 |  -17.68 2970 |  Oakland
2560  Brandon Stores Jr.        =  -1.21      229  |   -0.81 2566 |   -0.39 2165 |  -12.26 2679 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  DeVontes Cobbs            =  -1.21       80  |   -0.25 1974 |   -0.95 2713 |   -7.44 2314 |  Alabama A&M
2562  Carmelo Adkins            =  -1.21      270  |   -0.72 2479 |   -0.49 2265 |   -3.11 1901 |  Rice
2563  Kellen Robinson           =  -1.21      104  |   -0.93 2668 |   -0.28 2027 |  -12.69 2711 |  Lindenwood
2564  Nasir Whitlock            =  -1.21      181  |   -0.89 2631 |   -0.32 2075 |   +2.20 1387 |  Georgia Tech
2565  Austin Ball               =  -1.21      152  |   -0.81 2557 |   -0.41 2183 |  -13.92 2792 |  Eastern Ky.
2566  Maurice Vassel            =  -1.21       82  |   -0.81 2556 |   -0.41 2184 |  -19.37 3034 |  N.C. Central
2567  Jean Paul Ndong           =  -1.21      108  |   -1.08 2784 |   -0.14 1852 |  -15.26 2861 |  UMBC
2568  Seth Hubbard              =  -1.21      187  |   -0.61 2359 |   -0.61 2387 |  -13.95 2797 |  Hampton
2569  Isaiah Campbell-Finch     =  -1.22      119  |   -0.27 1991 |   -0.95 2707 |   -7.69 2339 |  Samford
2570  Drew Haffner              =  -1.22      119  |   -0.22 1937 |   -1.00 2758 |   -9.75 2506 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Amir Lindsey              =  -1.22      223  |   -1.02 2743 |   -0.20 1913 |   +0.53 1542 |  Fordham
2572  Andre Wright Jr.          =  -1.22      286  |   +0.17 1478 |   -1.38 3012 |   -4.63 2052 |  Campbell
2573  Noah Shelby               =  -1.22      218  |   -0.21 1923 |   -1.01 2768 |   -3.23 1916 |  UT Arlington
2574  Darius Livingston         =  -1.22      258  |   -1.00 2729 |   -0.22 1943 |  -13.50 2763 |  Robert Morris
2575  Chris Walker              =  -1.22      244  |   -1.50 3041 |   +0.28 1301 |  -15.91 2891 |  Norfolk St.
2576  Stephen Osei              =  -1.22       87  |   -0.71 2477 |   -0.51 2283 |  -21.98 3122 |  Monmouth
2577  Jordan Gabriel            =  -1.22      206  |   -1.02 2746 |   -0.20 1917 |   -5.03 2087 |  Marist
2578  Jayden Hastings           =  -1.22       79  |   -0.84 2585 |   -0.39 2158 |   -3.10 1899 |  Cincinnati
2579  Isaac Ondekane            =  -1.23      162  |   +0.35 1282 |   -1.57 3091 |  -11.91 2668 |  Omaha
2580  Ben Tweedy                =  -1.23      163  |   -1.01 2738 |   -0.21 1933 |  -12.51 2699 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Jacob Huggins             =  -1.23      168  |   -0.31 2049 |   -0.92 2683 |   -5.54 2133 |  Princeton
2582  Isaiah Alexander          =  -1.23      195  |   -0.74 2506 |   -0.49 2254 |   -8.82 2435 |  West Florida
2583  Kaleb Siler               =  -1.23      173  |   -1.31 2947 |   +0.08 1570 |   -6.03 2179 |  Middle Tenn.
2584  Abdou Yadd                =  -1.23      116  |   -0.40 2153 |   -0.83 2606 |  -10.92 2590 |  Sacred Heart
2585  Dalman Alexander          =  -1.24      173  |   -0.94 2684 |   -0.29 2042 |  -13.84 2787 |  Morehead St.
2586  Diego Roman               =  -1.24      182  |   -0.85 2598 |   -0.39 2157 |   -3.57 1947 |  South Alabama
2587  Kjay Bradley              =  -1.24      262  |   -0.68 2447 |   -0.56 2329 |   -0.91 1686 |  CSU Bakersfield
2588  Davion Cunningham         =  -1.24      101  |   +0.08 1583 |   -1.32 2973 |  -15.72 2881 |  Morehead St.
2589  Ashton Williamson         =  -1.24      108  |   -0.63 2389 |   -0.61 2389 |   -9.09 2454 |  Purdue Fort Wayne
2590  Mateo Esmeraldo           =  -1.24      328  |   -0.14 1843 |   -1.10 2844 |  -10.83 2580 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Darnez Slater             =  -1.24      100  |   -1.78 3151 |   +0.54  989 |  -11.53 2637 |  Montana St.
2592  Tamaje Izuagbe            =  -1.24      137  |   -0.28 2008 |   -0.96 2720 |   -3.90 1981 |  Purdue Fort Wayne
2593  Jerry Guerrero            =  -1.25      126  |   +0.44 1160 |   -1.69 3133 |  -15.15 2855 |  Canisius
2594  Jalyke Gaines-Wyatt       =  -1.25      335  |   -0.01 1694 |   -1.24 2929 |   -5.55 2135 |  Southern Miss.
2595  Eddrin Bronson            =  -1.25      198  |   -1.09 2794 |   -0.16 1878 |   -5.85 2166 |  The Citadel
2596  Yohandry Ortiz            =  -1.25      137  |   -0.18 1886 |   -1.07 2816 |  -17.19 2955 |  LSU New Orleans
2597  Dylan Rowe                =  -1.25      133  |   -0.00 1688 |   -1.25 2933 |   -9.64 2496 |  Missouri St.
2598  Doyel Cockrill III        =  -1.25      224  |   -0.89 2626 |   -0.37 2129 |  -10.14 2539 |  Nicholls
2599  Rokas Zilys               =  -1.25      184  |   -0.03 1713 |   -1.22 2921 |   -5.14 2095 |  VMI
2600  Quincy Allen              =  -1.26      195  |   -0.12 1825 |   -1.13 2867 |  -14.81 2838 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Cal Furnish               =  -1.26      214  |   -0.23 1949 |   -1.03 2780 |   -8.14 2374 |  Oral Roberts
2602  Robert Davis Jr.          =  -1.26      221  |   +0.10 1562 |   -1.36 3000 |   -9.84 2518 |  Troy
2603  Franck Emmou              =  -1.26      212  |   -0.61 2366 |   -0.65 2437 |   -3.89 1980 |  Tarleton St.
2604  Ozgur Cengiz              =  -1.26      111  |   -0.60 2353 |   -0.66 2453 |   -5.40 2122 |  Stony Brook
2605  JJ Chaikovsky             =  -1.26      102  |   -0.47 2231 |   -0.79 2570 |  -10.79 2578 |  Long Beach St.
2606  Naas Cunningham           =  -1.26      252  |   -0.49 2256 |   -0.77 2555 |   -7.74 2342 |  Jacksonville St.
2607  Donovan Hunter            =  -1.27      155  |   -0.48 2244 |   -0.79 2569 |  -14.25 2815 |  Southern Ind.
2608  Alijah Curry              =  -1.27       78  |   -2.43 3255 |   +1.16  446 |  -16.87 2935 |  Jacksonville St.
2609  Daivion Traylor           =  -1.27      186  |   -0.33 2071 |   -0.94 2706 |  -11.62 2645 |  Western Ill.
2610  Grant Stubblefield        =  -1.27      262  |   -0.90 2634 |   -0.38 2142 |   -8.86 2439 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Gus Etchison              =  -1.27      224  |   +0.33 1307 |   -1.60 3103 |   -4.38 2025 |  IU Indy
2612  Connor Sevilla            =  -1.28      187  |   -0.82 2569 |   -0.46 2231 |   -1.28 1712 |  UC Davis
2613  KJ Garris Jr              =  -1.28      217  |   -0.64 2395 |   -0.64 2430 |  -14.52 2826 |  Robert Morris
2614  Karmani Gregory           =  -1.28      270  |   -1.17 2855 |   -0.11 1810 |   -3.26 1919 |  Indiana St.
2615  Hunter Vaughn             =  -1.28      173  |   -1.24 2899 |   -0.04 1725 |   -8.78 2429 |  Western Ill.
2616  Ylan Esso Essis           =  -1.28      224  |   -0.76 2524 |   -0.52 2299 |   -3.44 1934 |  UC Davis
2617  Thiago Sucatzky           =  -1.28      191  |   -0.00 1681 |   -1.28 2958 |  -22.08 3124 |  Stetson
2618  Daniil Glazkov            =  -1.29      113  |   -1.27 2914 |   -0.02 1701 |  -13.97 2799 |  Vermont
2619  Ja'Caiden Cone            =  -1.29       74  |   -0.59 2335 |   -0.70 2473 |  -14.71 2833 |  South Carolina St.
2620  Lucas Scroggins           =  -1.29      141  |   -0.57 2320 |   -0.72 2496 |   -2.58 1849 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Bryce Eaton               =  -1.29      257  |   -2.01 3209 |   +0.72  793 |   -8.53 2405 |  Saint Peter's
2622  Ty Tabales                =  -1.29      163  |   -0.66 2421 |   -0.63 2418 |   -7.84 2350 |  Bryant
2623  Jeremiah Hammond          =  -1.29      168  |   +0.13 1529 |   -1.42 3027 |  -11.65 2647 |  Northern Colo.
2624  Andrija Radojevic         =  -1.29       98  |   -0.10 1790 |   -1.19 2895 |  -11.61 2644 |  North Dakota
2625  Spencer Elliott           =  -1.29      111  |   -0.89 2628 |   -0.40 2175 |   -3.63 1954 |  UNCW
2626  Macarhy Morris            =  -1.29      271  |   -0.23 1952 |   -1.06 2808 |  -11.34 2623 |  Idaho St.
2627  Tim Walker                =  -1.29      187  |   -1.38 2983 |   +0.08 1566 |   -9.66 2499 |  New Haven
2628  Gustav Knudsen            =  -1.29      306  |   -1.66 3115 |   +0.37 1192 |   -0.52 1650 |  San Francisco
2629  Trevion LaBeaux           =  -1.30      127  |   -0.52 2276 |   -0.77 2553 |   -7.85 2352 |  Western Ky.
2630  Gianni Cobb               =  -1.30      225  |   -1.53 3056 |   +0.23 1376 |   -9.97 2526 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Ayuba Bryant Jr.          =  -1.30      198  |   -1.12 2820 |   -0.18 1888 |  -11.11 2606 |  North Florida
2632  Kole Grandison            =  -1.31       78  |   +0.06 1608 |   -1.37 3002 |   +1.81 1426 |  Texas St.
2633  Jack Whitbourn            =  -1.31      187  |   -0.54 2290 |   -0.77 2549 |   -1.56 1739 |  Fordham
2634  Will Fowler               =  -1.31      147  |   -1.48 3033 |   +0.17 1446 |  -13.26 2747 |  Canisius
2635  Lohan Stephane Djiya      =  -1.31      137  |   -1.35 2971 |   +0.04 1617 |  -17.48 2963 |  Chicago St.
2636  Will Mortimore            =  -1.31      126  |   +0.09 1576 |   -1.40 3021 |   -7.56 2330 |  Col. of Charleston
2637  Kam Sanders               =  -1.32      306  |   +0.77  854 |   -2.09 3226 |   -4.44 2035 |  Air Force
2638  Julian Greer              =  -1.32       76  |   -0.55 2303 |   -0.77 2547 |  -32.81 3254 |  Southern U.
2639  EJ Mosley                 =  -1.32      220  |   -0.34 2088 |   -0.98 2749 |   -2.27 1816 |  Purdue Fort Wayne
2640  N'famara Dabo             =  -1.32      301  |   -0.91 2646 |   -0.42 2189 |   -4.39 2028 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Jozohn Price              =  -1.33       78  |   -0.45 2211 |   -0.88 2651 |  -20.88 3086 |  N.C. Central
2642  Trey Beamer               =  -1.33      267  |   -0.92 2658 |   -0.41 2188 |   -1.63 1754 |  FIU
2643  Harrison Pickett          =  -1.33      121  |   -1.62 3100 |   +0.29 1281 |  -35.06 3262 |  Ark.-Pine Bluff
2644  Aleksa Ristic             =  -1.33      132  |   -0.68 2435 |   -0.65 2441 |   -9.23 2463 |  Belmont
2645  Ryan Tolliver             =  -1.33      136  |   -0.74 2504 |   -0.59 2374 |  -14.47 2823 |  Northern Ky.
2646  Corey Caulker             =  -1.33      217  |   -0.71 2472 |   -0.62 2409 |   -3.12 1903 |  FIU
2647  Alex Bruskotter           =  -1.33      148  |   -1.37 2978 |   +0.03 1625 |  -15.13 2853 |  Cleveland St.
2648  Brandon Hardy             =  -1.34      253  |   -0.30 2035 |   -1.04 2792 |   -7.62 2334 |  Grambling
2649  Carey Booth               =  -1.34      286  |   +0.01 1670 |   -1.34 2982 |   -3.34 1924 |  Colorado St.
2650  Ky Pernell                =  -1.34      101  |   +0.02 1649 |   -1.36 3001 |   +2.20 1389 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Keith McKnight            =  -1.34      258  |   -0.50 2260 |   -0.84 2615 |   -6.53 2229 |  Quinnipiac
2652  Mike Loughnane            =  -1.34      333  |   -0.12 1816 |   -1.22 2922 |   -3.92 1984 |  Northeastern
2653  Brandon Arnold            =  -1.35      118  |   -1.39 2994 |   +0.04 1621 |   -9.86 2520 |  Marist
2654  Joao Panzo                =  -1.35       95  |   -1.62 3099 |   +0.27 1318 |  -10.12 2537 |  VMI
2655  Cameron Simpson           =  -1.35       92  |   -0.80 2551 |   -0.56 2327 |  -17.88 2983 |  Nicholls
2656  Kyle Marshall             =  -1.36      119  |   -1.04 2756 |   -0.32 2076 |  -17.44 2962 |  Bucknell
2657  Joshua Ingram             =  -1.36      243  |   -0.55 2298 |   -0.81 2592 |   -4.04 1997 |  Lehigh
2658  Fidel Rotta               =  -1.36      216  |   -0.23 1946 |   -1.13 2863 |   -8.88 2441 |  Niagara
2659  Carter Evanson            =  -1.36      225  |   -0.60 2343 |   -0.77 2551 |   -4.62 2050 |  North Dakota
2660  Carl Parrish              =  -1.37      226  |   +0.19 1454 |   -1.55 3084 |  -12.01 2673 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Delyle Williams           =  -1.37      156  |   -0.38 2138 |   -0.99 2753 |  -18.66 3016 |  Jackson St.
2662  Trey Pettigrew            =  -1.37       88  |   -1.32 2951 |   -0.06 1751 |  -12.33 2683 |  Morgan St.
2663  Kenyon Goodin             =  -1.37      293  |   -1.05 2763 |   -0.32 2080 |   -9.57 2495 |  Bellarmine
2664  Gavin Welch               =  -1.38      230  |   -0.08 1777 |   -1.29 2963 |  -22.78 3142 |  Eastern Ill.
2665  Dylan Veillette           =  -1.38       67  |   -0.61 2363 |   -0.77 2544 |  -15.88 2889 |  Merrimack
2666  Carson Smith              =  -1.38       90  |   +0.15 1494 |   -1.53 3074 |  -16.30 2917 |  North Dakota St.
2667  Carson Vis                =  -1.38      285  |   -0.32 2064 |   -1.06 2807 |   -9.16 2459 |  UNI
2668  Reece Robinson            =  -1.38      160  |   -0.36 2116 |   -1.02 2776 |   -5.81 2161 |  North Texas
2669  Andrin Njock              =  -1.38       70  |   -1.72 3130 |   +0.33 1231 |  -14.58 2829 |  App State
2670  Seifeldin Hendawy         =  -1.39      259  |   -0.45 2212 |   -0.94 2700 |   -8.97 2446 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Parby Kabamba             =  -1.39       98  |   -0.58 2325 |   -0.81 2595 |  -11.53 2638 |  Radford
2672  Cole Scherer              =  -1.39      215  |   -1.76 3142 |   +0.37 1196 |  -16.18 2910 |  Eastern Wash.
2673  Bobby Montgomery Jr.      =  -1.39      198  |   -1.52 3053 |   +0.12 1512 |   -6.88 2264 |  Binghamton
2674  David Castillo            =  -1.40      252  |   -0.48 2247 |   -0.92 2680 |   +0.95 1506 |  Santa Clara
2675  Miles Goodman             =  -1.40       87  |   -0.34 2089 |   -1.05 2801 |  -10.98 2595 |  UT Arlington
2676  Levi Beckwith             =  -1.40      150  |   -0.92 2655 |   -0.48 2252 |  -22.38 3131 |  UMES
2677  Hermann Koffi             =  -1.40       68  |   -0.83 2583 |   -0.57 2346 |  -14.51 2825 |  App State
2678  JaJuan Nicholls           =  -1.40      171  |   -1.20 2874 |   -0.20 1923 |  -16.36 2920 |  Southern Utah
2679  Jamese Jordan             =  -1.40      144  |   -0.99 2718 |   -0.41 2185 |  -18.04 2990 |  Norfolk St.
2680  Jaelon Germany            =  -1.40      283  |   -1.23 2892 |   -0.17 1883 |  -10.87 2586 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  BB.WASHINGTON             =  -1.40      105  |   +0.06 1606 |   -1.46 3050 |  -11.40 2627 |  FGCU
2682  DaJohn Craig              =  -1.41      122  |   -1.15 2831 |   -0.26 2004 |  -12.81 2720 |  Coastal Carolina
2683  Vince Dawson III          =  -1.41      209  |   -0.05 1747 |   -1.36 2996 |  -13.39 2755 |  Morehead St.
2684  RChaun King               =  -1.41      139  |   -1.16 2847 |   -0.25 1988 |  -25.25 3185 |  Southern U.
2685  Anastasios Rozakeas       =  -1.41      130  |   -1.93 3196 |   +0.52 1011 |  -12.35 2685 |  Mount St. Mary's
2686  Darren Williams           =  -1.42      198  |   -1.31 2945 |   -0.11 1809 |   -8.12 2371 |  FGCU
2687  Josh Akpovwa              =  -1.42      106  |   -1.20 2873 |   -0.22 1944 |  -27.06 3211 |  Texas Southern
2688  Jordan Briggs             =  -1.42      184  |   -1.10 2805 |   -0.32 2078 |  -16.73 2931 |  Detroit Mercy
2689  Filip Radaković           =  -1.42       70  |   -0.80 2550 |   -0.62 2406 |   -6.08 2184 |  Lamar University
2690  Xander Alarie             =  -1.42      130  |   -1.70 3125 |   +0.28 1304 |   -8.81 2433 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Casey Jones               =  -1.43      106  |   -1.16 2841 |   -0.27 2014 |  -12.80 2718 |  Washington St.
2692  Jermaurhiyun Anderson     =  -1.43      102  |   -1.52 3052 |   +0.09 1561 |  -13.69 2780 |  UNC Asheville
2693  Alex Doyle                =  -1.44      138  |   -0.51 2268 |   -0.93 2686 |  -22.67 3137 |  Stetson
2694  Kayden Fish               =  -1.44       92  |   -0.45 2215 |   -0.98 2751 |  -11.20 2616 |  Belmont
2695  Lucas Sekasi              =  -1.44      276  |   -0.85 2593 |   -0.59 2365 |   -6.48 2219 |  Quinnipiac
2696  Jordan Blair              =  -1.44       90  |   -1.25 2909 |   -0.19 1899 |  -14.74 2834 |  Missouri St.
2697  Mazi Mosley               =  -1.45      242  |   -1.46 3024 |   +0.01 1652 |   -0.37 1631 |  LMU (CA)
2698  SAM.SIMMONS               =  -1.45       87  |   +0.02 1656 |   -1.47 3052 |  -10.54 2564 |  Richmond
2699  Miles Rose                =  -1.45      144  |   +0.69  918 |   -2.14 3234 |   -7.55 2329 |  UAlbany
2700  Clayton Mpiana            =  -1.45      107  |   -0.42 2169 |   -1.03 2785 |  -17.56 2966 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Elijah Crispin            =  -1.45      113  |   -1.86 3175 |   +0.41 1140 |  -16.10 2900 |  Bryant
2702  ArDarius Grayson          =  -1.45      189  |   +0.33 1299 |   -1.79 3159 |  -16.58 2930 |  Weber St.
2703  Arius Alijosius           =  -1.45      255  |   -1.83 3167 |   +0.37 1183 |  -11.12 2608 |  Holy Cross
2704  Isaiah Vick               =  -1.45      190  |   -1.75 3140 |   +0.30 1273 |  -11.18 2613 |  Northwestern St.
2705  Amare Hereford            =  -1.46      266  |   +0.14 1516 |   -1.59 3100 |  -15.88 2890 |  Milwaukee
2706  Caleb Middleton           =  -1.46      142  |   -0.05 1749 |   -1.40 3020 |  -13.08 2736 |  Coastal Carolina
2707  Isaiah Sullivan           =  -1.46      168  |   -0.10 1799 |   -1.35 2993 |   -8.11 2369 |  Delaware St.
2708  Tiernan Stynes            =  -1.46      194  |   +0.42 1185 |   -1.88 3181 |   -4.15 2006 |  Cal St. Fullerton
2709  Marcus Wilson             =  -1.46      197  |   -0.97 2701 |   -0.50 2267 |  -12.57 2704 |  Sacramento St.
2710  Zion Wilburn              =  -1.46       88  |   -0.22 1939 |   -1.24 2930 |   -5.65 2150 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Robert Hinton             =  -1.46      283  |   -0.56 2316 |   -0.90 2665 |  -10.86 2585 |  Harvard
2712  Lukas Bojovic             =  -1.47       72  |   -1.77 3144 |   +0.30 1271 |   -5.01 2084 |  Wake Forest
2713  Mekhi Fitts               =  -1.47      222  |   -1.64 3108 |   +0.17 1445 |  -10.48 2557 |  Grambling
2714  Antonio Shannon           =  -1.47      196  |   -0.12 1822 |   -1.35 2988 |  -10.12 2535 |  Grambling
2715  Kyle Grill                =  -1.47      141  |   -1.64 3106 |   +0.17 1455 |   -8.27 2379 |  Bradley
2716  Clarence Payia            =  -1.47      106  |   -0.62 2368 |   -0.86 2635 |  -16.30 2915 |  Green Bay
2717  Travis Torain             =  -1.47      252  |   -0.03 1715 |   -1.44 3041 |  -10.61 2569 |  FDU
2718  Trey Moss                 =  -1.48      173  |   +0.10 1569 |   -1.57 3092 |   -6.50 2225 |  La Salle
2719  David Jevtic              =  -1.48      226  |   -0.27 1994 |   -1.21 2906 |  -11.07 2603 |  FDU
2720  Cameron McNamee           =  -1.48      179  |   +0.11 1548 |   -1.59 3098 |   -8.08 2367 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Connor Dick               =  -1.48       78  |   -1.44 3017 |   -0.04 1729 |  -19.90 3048 |  Montana
2722  Hugo Tidare               =  -1.48      231  |   -0.14 1837 |   -1.35 2983 |  -12.57 2703 |  Lipscomb
2723  Logan Threatt             =  -1.48      110  |   -0.97 2705 |   -0.51 2284 |  -15.22 2858 |  Denver
2724  Travelle Bryson           =  -1.49      134  |   -0.51 2273 |   -0.97 2737 |  -11.69 2652 |  Western Caro.
2725  Declan Ryan               =  -1.49      105  |   -0.93 2670 |   -0.56 2336 |  -15.59 2873 |  Holy Cross
2726  Max Gaspa                 =  -1.49      183  |   -1.18 2860 |   -0.31 2065 |   -7.66 2337 |  Bradley
2727  Jayden Williams           =  -1.49      298  |   -1.29 2933 |   -0.20 1916 |  -13.93 2796 |  Bucknell
2728  Kade Sebastian            =  -1.49      103  |   -0.64 2404 |   -0.85 2622 |  -13.11 2739 |  American
2729  Lyndell Buckingham Jr.    =  -1.49      116  |   -0.46 2227 |   -1.03 2781 |  -20.55 3072 |  Jacksonville
2730  Daeshun Ruffin            =  -1.49      142  |   -1.71 3128 |   +0.22 1392 |  -24.84 3174 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Nathan Kirk               =  -1.50      134  |   -0.18 1888 |   -1.31 2969 |   -6.27 2197 |  Iona
2732  Riley Parker              =  -1.50      245  |   -0.31 2042 |   -1.19 2894 |   -7.97 2361 |  Portland
2733  Mobi Ikegwuruka           =  -1.50      150  |   -0.46 2221 |   -1.04 2793 |  -11.14 2610 |  Troy
2734  Jaden Smith               =  -1.50      117  |   -1.25 2908 |   -0.25 1982 |  -15.37 2864 |  Ball St.
2735  Jael Martin               =  -1.50      187  |   -0.71 2476 |   -0.79 2567 |   -7.17 2294 |  CSUN
2736  Erik Oliver-Bush          =  -1.50      200  |   -2.95 3278 |   +1.45  291 |   -4.22 2014 |  New Hampshire
2737  Dylan Sanders             =  -1.50      154  |   -0.29 2025 |   -1.21 2909 |  -18.85 3021 |  Southern Utah
2738  Danilo Jovanovich         =  -1.50      291  |   -0.07 1766 |   -1.43 3034 |  -16.09 2899 |  Milwaukee
2739  Cam Ryans                 =  -1.50      191  |   -0.45 2208 |   -1.06 2803 |  -12.15 2676 |  Austin Peay
2740  Mason Porter-Brown        =  -1.50      152  |   -1.07 2781 |   -0.43 2212 |   -5.57 2141 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Lewis Walker              =  -1.51      139  |   +0.35 1277 |   -1.87 3173 |   -1.54 1737 |  UCF
2742  Ace Talbert               =  -1.52      163  |   -1.08 2790 |   -0.43 2211 |  -15.93 2892 |  Gardner-Webb
2743  Seth Joba                 =  -1.52      148  |   -0.01 1693 |   -1.51 3069 |  -10.58 2567 |  Idaho
2744  Steele Venters            =  -1.52      196  |   +0.13 1532 |   -1.65 3118 |   -1.86 1782 |  Washington
2745  Tre Norman                =  -1.52      250  |   -0.06 1758 |   -1.46 3049 |  -16.89 2936 |  Milwaukee
2746  Ahmed Nedal Abdelrahman   =  -1.53      181  |   -0.24 1959 |   -1.29 2961 |  -21.42 3104 |  Texas Southern
2747  Atuka Bakhtadze           =  -1.53      127  |   -0.80 2555 |   -0.73 2508 |   -7.29 2302 |  Kansas City
2748  Richie Rosa               =  -1.53      130  |   -1.61 3097 |   +0.08 1569 |  -20.04 3051 |  Rider
2749  Jaden Zimmerman           =  -1.53      129  |   -0.04 1737 |   -1.49 3062 |   -2.35 1826 |  Grand Canyon
2750  Trey Simmons              =  -1.54       92  |   -1.24 2896 |   -0.30 2050 |   -8.59 2412 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Josh Dixon                =  -1.54      158  |   +0.59 1019 |   -2.14 3233 |   -7.90 2357 |  Ga. Southern
2752  Vophcy Prophete           =  -1.55      136  |   -0.98 2708 |   -0.57 2355 |  -14.90 2841 |  FDU
2753  Wyatt Nausadis            =  -1.55      196  |   -1.35 2972 |   -0.20 1910 |   -8.57 2409 |  American
2754  Duane Thompson            =  -1.55      236  |   -0.51 2272 |   -1.04 2790 |   -7.83 2349 |  Bryant
2755  Tameron Ferguson          =  -1.55      306  |   -0.40 2155 |   -1.15 2876 |   +3.32 1268 |  Arkansas St.
2756  Hunter Adam               =  -1.55      276  |   -0.53 2283 |   -1.02 2777 |   -7.39 2310 |  Portland
2757  Chase Rawlins             =  -1.56      203  |   -0.94 2677 |   -0.62 2404 |   -4.63 2051 |  UC Davis
2758  Mekhi Connor              =  -1.56      172  |   -1.01 2733 |   -0.55 2322 |  -15.81 2884 |  UIW
2759  Jahki Howard              =  -1.56      215  |   +0.59 1024 |   -2.15 3237 |  -13.24 2744 |  LIU
2760  Marquintez Dixon          =  -1.56       91  |   -1.05 2760 |   -0.51 2291 |  -21.49 3106 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Victor Ezeh               =  -1.56      181  |   -1.55 3065 |   -0.02 1699 |  -19.70 3040 |  UMES
2762  Adam Tokpah               =  -1.57      148  |   -1.67 3118 |   +0.11 1525 |  -26.54 3203 |  Alcorn
2763  Will Shortt               =  -1.57      151  |   -0.96 2693 |   -0.61 2395 |  -14.03 2803 |  Northern Ky.
2764  Elijah Hernandez          =  -1.57       71  |   -0.84 2588 |   -0.73 2514 |  -46.46 3284 |  Ark.-Pine Bluff
2765  Niko Abusara              =  -1.58      137  |   -0.26 1985 |   -1.31 2970 |  -11.00 2597 |  Dartmouth
2766  DeAndre Craig             =  -1.58      256  |   -0.02 1707 |   -1.56 3087 |   -2.43 1833 |  Purdue Fort Wayne
2767  Mikkel Tyne               =  -1.58      180  |   -0.45 2209 |   -1.13 2869 |  -10.85 2584 |  Buffalo
2768  Tuscan Onuoha             =  -1.58       83  |   -1.45 3021 |   -0.14 1850 |  -26.39 3201 |  Florida A&M
2769  Sean Blake                =  -1.58      220  |   -1.37 2980 |   -0.21 1938 |  -10.19 2542 |  Ball St.
2770  TRE.BLASSINGAME           =  -1.59      163  |   -0.74 2507 |   -0.84 2617 |  -10.50 2560 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Jayden Thomas             =  -1.59      142  |   +0.05 1613 |   -1.64 3113 |  -17.94 2986 |  UIW
2772  Alex Chaikin              =  -1.59      126  |   +1.36  436 |   -2.95 3283 |  -10.44 2556 |  UC San Diego
2773  Chris Lockett Jr.         =  -1.59      323  |   -0.21 1921 |   -1.38 3011 |   -7.07 2282 |  Jacksonville St.
2774  Greyson Uelmen            =  -1.59      269  |   +0.07 1592 |   -1.66 3126 |   -9.65 2498 |  UNI
2775  Che Brogan                =  -1.60       72  |   -0.89 2632 |   -0.70 2479 |  -12.21 2677 |  Ohio
2776  Landyn Colyer             =  -1.60      192  |   -1.35 2970 |   -0.25 1992 |   -7.48 2319 |  Middle Tenn.
2777  Nathan Amoran             =  -1.60      197  |   -1.09 2797 |   -0.51 2287 |  -12.97 2732 |  Idaho St.
2778  Eli Greenberg             =  -1.60      177  |   -1.82 3163 |   +0.22 1388 |  -15.11 2850 |  Stonehill
2779  Grant Chamberlain         =  -1.61       77  |   -0.28 2005 |   -1.33 2978 |  -28.66 3226 |  ULM
2780  Jalen Carruth             =  -1.61       75  |   +0.47 1140 |   -2.08 3222 |  -12.55 2701 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  David Burnett             =  -1.61      290  |   -0.81 2559 |   -0.80 2583 |  -11.15 2611 |  Navy
2782  Hayden Wood               =  -1.61      169  |   -0.37 2124 |   -1.24 2931 |  -13.81 2785 |  Jacksonville
2783  Daniel Thomas             =  -1.61      255  |   -0.56 2310 |   -1.06 2802 |  -10.01 2530 |  UNC Asheville
2784  Jordan Mathews            =  -1.61      143  |   -1.07 2775 |   -0.55 2321 |  -13.99 2802 |  Saint Peter's
2785  Ziyade Ndancky            =  -1.62      209  |   -0.64 2394 |   -0.98 2746 |  -18.15 2995 |  ULM
2786  KyeRon Lindsay-Martin     =  -1.62       79  |   +0.57 1042 |   -2.19 3243 |  -13.50 2765 |  UAB
2787  Chamberlain Burgess       =  -1.62      144  |   -1.22 2888 |   -0.39 2160 |  -15.86 2887 |  Weber St.
2788  Justyn Fernandez          =  -1.62      190  |   -1.02 2744 |   -0.60 2380 |   -1.32 1715 |  UAB
2789  Nehemiah Turner           =  -1.62      102  |   -0.93 2667 |   -0.70 2477 |  -17.95 2987 |  Jacksonville
2790  Christian Matos           =  -1.62      124  |   -0.27 2000 |   -1.35 2987 |   -8.13 2372 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Noah Collier              =  -1.63      217  |   -0.27 1993 |   -1.36 2995 |   -5.10 2091 |  La Salle
2792  Omer Suljanovic           =  -1.63      108  |   -0.12 1828 |   -1.50 3067 |   -6.98 2274 |  UC Davis
2793  Landren Blocker           =  -1.63       86  |   -0.82 2575 |   -0.81 2588 |  -23.02 3149 |  Southeast Mo. St.
2794  Oliver Sassella           =  -1.63       78  |   -1.25 2904 |   -0.38 2151 |  -15.29 2862 |  Iona
2795  Mark Brown                =  -1.63      236  |   -0.19 1889 |   -1.45 3042 |  -13.51 2766 |  Utah Tech
2796  Chris Tshibola            =  -1.63      220  |   -1.60 3089 |   -0.04 1724 |   -4.92 2076 |  Lehigh
2797  Dylan Warlick             =  -1.63      260  |   -0.70 2465 |   -0.93 2690 |  -16.11 2901 |  Weber St.
2798  Jerrell Barron Jr.        =  -1.63       73  |   -0.84 2589 |   -0.79 2568 |  -11.51 2633 |  Brown
2799  Cam Cole                  =  -1.64      247  |   -2.12 3221 |   +0.48 1048 |  -12.32 2682 |  Navy
2800  Chuck Hare                =  -1.64      161  |   -0.74 2505 |   -0.90 2669 |  -15.70 2880 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Ace Meeks                 =  -1.65      119  |   -1.91 3190 |   +0.27 1320 |   -6.70 2244 |  James Madison
2802  DJ Dudley                 =  -1.65      167  |   -1.65 3111 |   +0.00 1659 |  -12.71 2713 |  New Mexico St.
2803  Yoda Oke                  =  -1.65      161  |   +0.11 1550 |   -1.76 3152 |  -14.48 2824 |  Sam Houston
2804  Jaxson Whitaker           =  -1.65      229  |   +0.54 1078 |   -2.19 3242 |  -10.39 2553 |  Central Mich.
2805  Iverson King              =  -1.65      122  |   -0.37 2125 |   -1.28 2954 |  -14.76 2835 |  Presbyterian
2806  Chip Brunt                =  -1.65      100  |   -1.41 3005 |   -0.24 1973 |  -23.72 3155 |  Jackson St.
2807  Alfred Worrell Jr.        =  -1.65      225  |   -1.38 2987 |   -0.27 2017 |   -8.33 2387 |  Morgan St.
2808  Josh Ibukunoluwa          =  -1.65       99  |   -1.89 3181 |   +0.23 1365 |  -14.76 2836 |  Bradley
2809  Vasean Allette            =  -1.66      230  |   -1.18 2863 |   -0.48 2249 |  -14.11 2806 |  LIU
2810  Max Ortega                =  -1.66       76  |   -1.31 2950 |   -0.35 2102 |  -25.08 3182 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Dylan Anderson            =  -1.66       90  |   -0.69 2454 |   -0.97 2739 |  -24.71 3170 |  Northern Ariz.
2812  Andrej Shoshkikj          =  -1.67      176  |   -0.52 2278 |   -1.14 2872 |   +2.29 1381 |  South Fla.
2813  Yesan Warren              =  -1.67      118  |   -1.12 2817 |   -0.55 2324 |  -15.25 2859 |  Southern Ind.
2814  Andrew Nagy               =  -1.67      220  |   -0.20 1911 |   -1.47 3054 |  -10.70 2571 |  North Dakota St.
2815  Rich Brisco               =  -1.67      284  |   -1.00 2728 |   -0.67 2458 |  -16.30 2916 |  Rider
2816  Jahni Summers             =  -1.67      252  |   -0.43 2187 |   -1.24 2927 |   -6.27 2198 |  South Dakota
2817  Ryan Abelman              =  -1.67      227  |   +0.67  937 |   -2.34 3258 |  -14.05 2804 |  Northern Ariz.
2818  EJ Smith                  =  -1.67      110  |   +0.19 1445 |   -1.87 3174 |  -18.49 3003 |  Presbyterian
2819  Iker Garmendia            =  -1.68      128  |   -1.61 3092 |   -0.07 1767 |  -13.06 2735 |  Elon
2820  Sidi Gueye                =  -1.68      131  |   +0.28 1351 |   -1.95 3198 |   -4.09 2001 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Malek Archie              =  -1.68      102  |   -0.73 2491 |   -0.95 2711 |  -22.80 3143 |  Lindenwood
2822  Iliam Fevry               =  -1.68      149  |   -0.42 2175 |   -1.26 2945 |   -8.78 2431 |  South Dakota
2823  Ashton Hardaway           =  -1.68       67  |   -1.40 3000 |   -0.28 2028 |  -26.21 3199 |  Coastal Carolina
2824  Christian Jones           =  -1.69      289  |   -0.41 2160 |   -1.28 2957 |   -3.05 1891 |  UMass Lowell
2825  Alfredo Addesa            =  -1.69       86  |   -0.72 2482 |   -0.97 2732 |  -15.12 2851 |  Lehigh
2826  Riley Fox                 =  -1.69      294  |   -1.19 2868 |   -0.50 2278 |   -8.42 2392 |  Yale
2827  Noa Zemljić               =  -1.69       70  |   -1.41 3006 |   -0.28 2024 |  -17.82 2976 |  Massachusetts
2828  Anthony Igiede            =  -1.70      304  |   +0.17 1473 |   -1.87 3175 |   -6.84 2259 |  Southern Miss.
2829  Mike Williams             =  -1.70      244  |   -1.61 3093 |   -0.09 1791 |  -20.35 3061 |  Jackson St.
2830  Or Ashkenazi              =  -1.70       79  |   -0.26 1981 |   -1.44 3036 |  -26.78 3205 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Jaroslavs Pihtovs         =  -1.70       69  |   -0.44 2195 |   -1.26 2946 |  -13.11 2738 |  San Francisco
2832  Christian Alston          =  -1.71      119  |   -0.45 2207 |   -1.26 2944 |  -19.84 3046 |  Tennessee St.
2833  CJ Geathers               =  -1.71      130  |   +1.02  660 |   -2.73 3276 |   -3.71 1968 |  Arkansas St.
2834  Daquan Davis              =  -1.71      345  |   -0.91 2651 |   -0.80 2574 |  -12.68 2709 |  LIU
2835  Damien King               =  -1.71      176  |   -1.51 3050 |   -0.20 1912 |  -15.66 2876 |  Le Moyne
2836  Timeo Pons                =  -1.71      167  |   -0.01 1699 |   -1.70 3137 |  -10.94 2592 |  Abilene Christian
2837  Ethan Connery             =  -1.71      162  |   -0.13 1836 |   -1.58 3093 |  -11.22 2617 |  William & Mary
2838  Symon Ghai                =  -1.71       71  |   -0.97 2702 |   -0.75 2530 |  -18.12 2993 |  Northwestern
2839  Amont'e Allen-Johnson     =  -1.71      269  |   -0.62 2371 |   -1.10 2842 |   -9.05 2451 |  USC Upstate
2840  Bobby Cannon              =  -1.72      154  |   -1.36 2974 |   -0.36 2120 |  -27.75 3217 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  EJ McQuillan              =  -1.72       79  |   -1.33 2961 |   -0.38 2152 |  -15.12 2852 |  Indiana St.
2842  Jordan Wright             =  -1.72       78  |   -1.80 3158 |   +0.08 1572 |  -12.72 2715 |  Eastern Mich.
2843  Adrian Petkovic           =  -1.72       95  |   -0.94 2679 |   -0.78 2560 |  -11.88 2665 |  Drexel
2844  Tafara Gapare             =  -1.72      204  |   -1.90 3186 |   +0.18 1433 |  -21.20 3096 |  Coppin St.
2845  Darrion Baker             =  -1.72      153  |   -1.07 2780 |   -0.65 2438 |  -13.59 2771 |  SIUE
2846  Steven Solano             =  -1.72       74  |   -0.99 2722 |   -0.73 2507 |  -19.57 3037 |  Delaware
2847  Zion Walker               =  -1.73       76  |   -0.57 2323 |   -1.16 2879 |  -20.23 3060 |  Radford
2848  Josh Holloway             =  -1.73      116  |   -0.74 2503 |   -0.99 2754 |  -11.16 2612 |  Memphis
2849  Mason Abittan             =  -1.73      219  |   +0.22 1416 |   -1.95 3196 |  -15.26 2860 |  Weber St.
2850  Phillip Tillman           =  -1.73      304  |   -1.29 2934 |   -0.44 2216 |  -17.90 2984 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Josh Townley-Thomas       =  -1.73      139  |   -0.89 2629 |   -0.84 2614 |  -11.34 2622 |  South Dakota
2852  Treyvon Maddox            =  -1.73      109  |   -1.00 2726 |   -0.74 2516 |   -5.98 2174 |  UNCW
2853  Jah'Likai King            =  -1.73      259  |   -0.09 1782 |   -1.65 3117 |   -8.81 2432 |  Little Rock
2854  Damone King               =  -1.74      180  |   -0.90 2644 |   -0.83 2602 |  -14.20 2811 |  Eastern Ky.
2855  Dan Mukuna                =  -1.74      150  |   -1.55 3066 |   -0.19 1907 |  -17.04 2950 |  A&M-Corpus Christi
2856  Jaiden Feroah             =  -1.74      218  |   -0.78 2543 |   -0.96 2717 |  -17.08 2953 |  Southern Utah
2857  Ja'Corey Robinson         =  -1.74      194  |   -1.98 3201 |   +0.23 1364 |  -10.98 2596 |  Radford
2858  Dan Civello               =  -1.75      111  |   -0.66 2424 |   -1.08 2837 |  -13.36 2751 |  Dartmouth
2859  De'Undrae Perteete        =  -1.75      130  |   -1.70 3126 |   -0.04 1733 |  -11.83 2660 |  UC Riverside
2860  Kam Wylie                 =  -1.75      119  |   -1.09 2802 |   -0.65 2440 |  -20.86 3084 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Villiam Garcia Adsten     =  -1.75      152  |   -2.19 3232 |   +0.44 1103 |  -13.41 2757 |  Maine
2862  Spence Sims               =  -1.75      298  |   +0.12 1536 |   -1.87 3177 |   -8.08 2366 |  Winthrop
2863  Miles Newton              =  -1.75       79  |   -1.19 2867 |   -0.57 2347 |  -12.08 2675 |  Northeastern
2864  AJ Dent                   =  -1.75      249  |   -2.06 3216 |   +0.31 1260 |  -10.79 2577 |  Nicholls
2865  Griffin Barrouk           =  -1.75      248  |   +1.38  431 |   -3.14 3286 |   -7.16 2293 |  Sacred Heart
2866  Jeremy Nyakundi           =  -1.75       83  |   -0.99 2719 |   -0.76 2542 |  -38.32 3274 |  Ark.-Pine Bluff
2867  Wilguens Junior Exacte    =  -1.76      272  |   -0.92 2656 |   -0.84 2618 |   -9.88 2522 |  Mount St. Mary's
2868  Tyler Ringgold            =  -1.76      279  |   +0.01 1662 |   -1.78 3156 |   -4.32 2022 |  Tulane
2869  Josh Baldwin              =  -1.76      157  |   -0.69 2456 |   -1.07 2821 |  -11.92 2670 |  William & Mary
2870  Andre Ngomabie            =  -1.76       95  |   -0.51 2265 |   -1.26 2939 |  -14.78 2837 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Ladji Dembele             =  -1.76      155  |   +0.21 1430 |   -1.97 3205 |  -12.39 2690 |  Washington St.
2872  Omer Hamama               =  -1.76      124  |   -0.48 2246 |   -1.28 2959 |  -17.06 2952 |  Eastern Ky.
2873  Mark Lavrenov             =  -1.77      192  |   -1.31 2946 |   -0.45 2229 |  -11.86 2663 |  New Mexico St.
2874  Tycen McDaniels           =  -1.77      151  |   -0.95 2691 |   -0.82 2597 |   -7.25 2299 |  UT Arlington
2875  Je'kel Cotton             =  -1.77      111  |   +0.12 1537 |   -1.90 3185 |  -20.87 3085 |  Detroit Mercy
2876  Ben Eisendrath            =  -1.78      260  |   -1.03 2750 |   -0.75 2532 |  -11.55 2639 |  Harvard
2877  Jalyn Patterson           =  -1.78      250  |   -1.66 3113 |   -0.12 1832 |   -9.45 2478 |  USC Upstate
2878  Will Gerdes               =  -1.78      107  |   -0.80 2554 |   -0.98 2744 |  -17.61 2967 |  UNI
2879  Rajan Roberts             =  -1.78      124  |   -0.56 2317 |   -1.22 2916 |   -6.24 2196 |  Valparaiso
2880  Sean Morgan               =  -1.78      114  |   -0.56 2307 |   -1.23 2924 |  -27.55 3216 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Ibrahim Olajuwon          =  -1.78       75  |   -1.17 2851 |   -0.62 2402 |  -32.45 3251 |  Southern U.
2882  Christian Barnes          =  -1.79       93  |   -1.39 2993 |   -0.40 2169 |  -17.65 2969 |  South Carolina St.
2883  Zine Eddine Bedri         =  -1.79      122  |   -0.54 2293 |   -1.25 2934 |   -6.89 2267 |  San Jose St.
2884  Miles Klapper             =  -1.79      200  |   -0.86 2601 |   -0.93 2692 |  -10.36 2550 |  Idaho
2885  Oswin Erhunmwunse         =  -1.79      123  |   -0.98 2716 |   -0.81 2589 |   -4.46 2036 |  Creighton
2886  Tyrese Lacey              =  -1.79      154  |   -0.71 2470 |   -1.09 2838 |  -12.96 2731 |  Little Rock
2887  Always Wright             =  -1.80      115  |   -0.01 1696 |   -1.79 3158 |  -13.89 2789 |  UTRGV
2888  Cameron Johnson           =  -1.80      223  |   -1.91 3187 |   +0.10 1529 |  -16.14 2904 |  Mercyhurst
2889  Caleb Crawford            =  -1.80      166  |   -0.41 2167 |   -1.39 3014 |   -9.69 2501 |  Maine
2890  Tyler Jones               =  -1.81      336  |   -1.86 3176 |   +0.05 1595 |   -6.79 2254 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Leon Horner               =  -1.81      245  |   +0.48 1132 |   -2.29 3253 |   -8.09 2368 |  Jacksonville St.
2892  Martins Kilups            =  -1.82      112  |   -0.21 1931 |   -1.60 3104 |  -16.91 2937 |  Oral Roberts
2893  Jaxon Olvera              =  -1.82      239  |   -0.45 2213 |   -1.37 3003 |   -8.51 2401 |  Portland
2894  Dehrio McCaskill          =  -1.82      193  |   -1.00 2727 |   -0.82 2598 |  -12.72 2716 |  SIUE
2895  Greg Grays Jr.            =  -1.82      119  |   -0.87 2611 |   -0.95 2708 |  -21.21 3097 |  Detroit Mercy
2896  Chris Komin               =  -1.82      242  |   +0.29 1340 |   -2.11 3231 |  -14.08 2805 |  Northern Ariz.
2897  Leandro Gysel             =  -1.82      226  |   -1.63 3105 |   -0.19 1896 |  -13.99 2801 |  Le Moyne
2898  Garrett Shoemaker         =  -1.83      193  |   +0.05 1622 |   -1.87 3178 |  -15.68 2879 |  Southeastern La.
2899  Bobby Gardner             =  -1.83      250  |   -1.18 2865 |   -0.64 2434 |  -20.75 3080 |  UMES
2900  Terrence Hampton Jr.      =  -1.83      102  |   -0.63 2388 |   -1.20 2896 |  -21.84 3119 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Antoine Shannon           =  -1.83      128  |   -1.55 3067 |   -0.29 2034 |  -15.66 2877 |  Grambling
2902  Tayeshawn Cunningham-Pemb =  -1.84      198  |   -1.07 2779 |   -0.76 2543 |   -8.51 2400 |  Quinnipiac
2903  Drew Fuquay               =  -1.84      123  |   -1.27 2915 |   -0.57 2357 |  -17.85 2979 |  Coastal Carolina
2904  Shay Stephens             =  -1.85      197  |   -0.64 2403 |   -1.20 2903 |  -13.39 2756 |  Western Ill.
2905  Ollie Engen               =  -1.85      354  |   -1.10 2810 |   -0.75 2531 |   -5.08 2090 |  UAlbany
2906  Darrae Goodwin            =  -1.85      245  |   -1.46 3025 |   -0.39 2164 |  -15.55 2872 |  UIW
2907  Seth Brown                =  -1.85      214  |   -1.46 3026 |   -0.39 2162 |  -16.52 2926 |  Gardner-Webb
2908  Keith Richard             =  -1.85      191  |   -1.50 3040 |   -0.35 2112 |   -8.16 2375 |  Morgan St.
2909  Joel Cwik                 =  -1.86      129  |   -1.37 2979 |   -0.49 2256 |  -18.52 3005 |  Winthrop
2910  Delang Muon               =  -1.86      201  |   -0.96 2697 |   -0.90 2667 |   -1.75 1772 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Eltramon Smith            =  -1.86      327  |   -0.47 2238 |   -1.39 3015 |   -5.28 2106 |  Ga. Southern
2912  Anthony Breland           =  -1.87      112  |   -0.78 2542 |   -1.08 2835 |  -21.30 3101 |  Southern Utah
2913  Cayden Ward               =  -1.87      153  |   -0.69 2460 |   -1.18 2891 |  -16.95 2939 |  Cal Poly
2914  Paul McMillan IV          =  -1.87      161  |   -0.91 2647 |   -0.96 2722 |  -18.30 2997 |  Alabama St.
2915  Dennis Evans              =  -1.87      100  |   -1.13 2825 |   -0.74 2527 |   +0.22 1575 |  Oregon St.
2916  Keziah Ekissi             =  -1.88      193  |   -0.77 2530 |   -1.11 2850 |   -7.00 2276 |  CSUN
2917  Cornelius Robinson Jr.    =  -1.89      131  |   -1.17 2854 |   -0.72 2495 |  -19.16 3031 |  Hampton
2918  Devin Booker              =  -1.90      198  |   -0.50 2261 |   -1.39 3016 |   -9.51 2488 |  La Salle
2919  Keon Mitchell             =  -1.90      145  |   -1.28 2925 |   -0.62 2412 |  -21.89 3120 |  Norfolk St.
2920  Kobe Butler               =  -1.91       76  |   -0.83 2584 |   -1.07 2822 |  -29.31 3232 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Angel Montas Jr.          =  -1.91      232  |   -0.58 2328 |   -1.33 2977 |   -9.49 2486 |  Toledo
2922  Dionte Neal               =  -1.91      245  |   -0.63 2386 |   -1.28 2956 |   -9.09 2455 |  UNC Greensboro
2923  D'Andre Harrison          =  -1.91      157  |   -1.20 2878 |   -0.71 2488 |  -20.11 3053 |  Loyola Maryland
2924  James Evans Jr.           =  -1.91       92  |   -1.81 3161 |   -0.10 1799 |  -16.52 2925 |  UC Riverside
2925  Parrish Edmond, Jr.       =  -1.91      128  |   -1.38 2984 |   -0.53 2307 |  -10.20 2543 |  Siena
2926  Khalon Hudson             =  -1.92       76  |   -0.64 2405 |   -1.27 2950 |  -24.76 3171 |  Presbyterian
2927  Aaron Bliss               =  -1.92      106  |   -0.45 2201 |   -1.48 3057 |  -21.22 3099 |  Utah Tech
2928  Daveyon Lydner            =  -1.92       95  |   -0.95 2687 |   -0.97 2740 |  -25.78 3194 |  Coppin St.
2929  Halon Rawlins             =  -1.92      179  |   -1.57 3081 |   -0.35 2107 |   -3.60 1950 |  Fairfield
2930  Kaden Brown               =  -1.92      247  |   -2.33 3248 |   +0.40 1154 |  -11.68 2651 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Dywane Chess              =  -1.93      262  |   -0.96 2695 |   -0.97 2733 |   -6.87 2262 |  Marist
2932  DJ Davis                  =  -1.93      153  |   -1.00 2731 |   -0.93 2688 |  -23.32 3151 |  Jackson St.
2933  Jacob Wassler             =  -1.93      244  |   -0.12 1821 |   -1.81 3162 |  -11.80 2657 |  Bellarmine
2934  Julius Gizzi              =  -1.93      160  |   -0.26 1982 |   -1.67 3127 |  -15.83 2886 |  Bellarmine
2935  Matar Diop                =  -1.93       77  |   -1.19 2871 |   -0.74 2520 |  -27.94 3218 |  Lindenwood
2936  Ezenwa Nwakamma           =  -1.93      111  |   -0.68 2443 |   -1.25 2935 |  -19.52 3036 |  LSU New Orleans
2937  Camaren Sparrow           =  -1.93      216  |   -2.02 3211 |   +0.09 1559 |  -21.71 3112 |  Coppin St.
2938  Coen Collier              =  -1.94      144  |   -1.93 3193 |   -0.01 1694 |  -12.83 2721 |  USC Upstate
2939  Reece Hagy                =  -1.94       88  |   -1.08 2787 |   -0.86 2637 |  -15.59 2874 |  IU Indy
2940  Maleek Arington           =  -1.94      162  |   -0.96 2696 |   -0.98 2748 |   +0.06 1585 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  John Awoke                =  -1.94      155  |   -0.11 1812 |   -1.83 3167 |  -11.31 2620 |  Morgan St.
2942  Roderick Williams Jr      =  -1.94      108  |   -0.53 2286 |   -1.41 3023 |  -13.25 2745 |  South Alabama
2943  KJ Tenner                 =  -1.95      250  |   -0.59 2337 |   -1.35 2989 |   -3.99 1991 |  UTSA
2944  Magnus Entenmann          =  -1.95      196  |   -0.40 2151 |   -1.55 3081 |  -24.63 3168 |  Stetson
2945  Collin Tanner             =  -1.95       89  |   -1.16 2842 |   -0.79 2571 |  -12.73 2717 |  Richmond
2946  Caleb McAbee              =  -1.95       84  |   -1.06 2771 |   -0.89 2661 |  -19.15 3030 |  Campbell
2947  Gideon Ekukwai            =  -1.95      124  |   -1.09 2800 |   -0.86 2639 |  -13.57 2770 |  Delaware St.
2948  Aaron Davis               =  -1.96      112  |   -2.00 3205 |   +0.04 1608 |  -21.99 3123 |  Hampton
2949  Hunter Caldwell           =  -1.96      201  |   -0.54 2289 |   -1.42 3026 |  -13.38 2754 |  Northern Colo.
2950  Jamai Felt                =  -1.96      111  |   -1.40 2998 |   -0.56 2338 |  -16.14 2905 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Kase Wynott               =  -1.96      201  |   -0.64 2399 |   -1.32 2972 |  -10.48 2558 |  Idaho
2952  Isaac Palmer              =  -1.97       82  |   -1.09 2799 |   -0.88 2650 |  -25.30 3186 |  Idaho St.
2953  Deandre Jones             =  -1.97      146  |   -1.54 3062 |   -0.43 2201 |  -18.63 3014 |  Cleveland St.
2954  KJ Greene                 =  -1.98      333  |   -0.38 2140 |   -1.59 3102 |   -3.67 1959 |  Tulane
2955  Kevin Stubblefield Jr     =  -1.98      171  |   -1.77 3147 |   -0.21 1937 |  -11.26 2619 |  Missouri St.
2956  Baasil Saunders           =  -1.98      171  |   -2.24 3242 |   +0.26 1335 |  -23.87 3158 |  Coppin St.
2957  Ryan Archey               =  -1.99       90  |   -0.48 2241 |   -1.51 3071 |  -22.28 3128 |  N.C. Central
2958  Quaran McPherson          =  -1.99      182  |   -1.19 2870 |   -0.80 2577 |  -18.94 3026 |  ULM
2959  Ayomi Odetoyinbo          =  -1.99       73  |   -1.99 3203 |   -0.00 1672 |  -20.91 3088 |  Colgate
2960  Truman Byrne              =  -2.00      191  |   -0.52 2277 |   -1.48 3060 |  -18.33 2998 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Jon Carroll               =  -2.01      239  |   -0.94 2676 |   -1.07 2813 |   -6.13 2187 |  Drake
2962  Xavier Abreu              =  -2.01      182  |   -0.18 1879 |   -1.83 3169 |   -6.89 2266 |  Col. of Charleston
2963  Jalen Griffith            =  -2.01      160  |   -1.19 2872 |   -0.81 2594 |  -19.78 3044 |  Eastern Wash.
2964  Meechie White             =  -2.01      136  |   -1.08 2786 |   -0.93 2695 |   -9.43 2477 |  Indiana St.
2965  Emil Skytta               =  -2.01      126  |   -1.40 3004 |   -0.61 2388 |  -14.59 2830 |  Portland St.
2966  Max Frazier               =  -2.02      198  |   -1.83 3166 |   -0.19 1903 |  -16.98 2945 |  Hampton
2967  Xander Wedlow             =  -2.02      103  |   -1.50 3042 |   -0.51 2293 |  -25.73 3192 |  Texas Southern
2968  Brock Scholl              =  -2.02       83  |   -1.09 2793 |   -0.93 2691 |  -22.78 3141 |  Omaha
2969  Jaden Schutt              =  -2.02      286  |   -0.94 2685 |   -1.07 2824 |   -8.77 2428 |  Kansas St.
2970  Rayzhon Bergersen         =  -2.02      143  |   -1.49 3037 |   -0.53 2308 |   -2.85 1874 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  DeAndre Williams          =  -2.02      323  |   -0.98 2710 |   -1.04 2795 |   -8.68 2420 |  Maine
2972  Nasir Washington          =  -2.03       80  |   -1.39 2991 |   -0.64 2427 |  -30.48 3241 |  Rider
2973  Isaac Johnson             =  -2.03      119  |   -1.62 3101 |   -0.40 2180 |  -15.87 2888 |  Manhattan
2974  Jaden Vance               =  -2.04       91  |   -0.01 1702 |   -2.02 3217 |  -16.74 2932 |  UC San Diego
2975  Jamil Miller              =  -2.05      278  |   -1.38 2988 |   -0.67 2456 |  -16.34 2919 |  Eastern Wash.
2976  Jackson Furman            =  -2.05      209  |   -0.70 2461 |   -1.35 2994 |  -16.26 2914 |  Southeastern La.
2977  Isaiah Griffin            =  -2.05      256  |   -1.43 3012 |   -0.63 2414 |  -20.50 3070 |  UMES
2978  Drey Carter               =  -2.06      122  |   -0.10 1793 |   -1.96 3201 |  -21.30 3102 |  North Ala.
2979  Chol Machot               =  -2.06       98  |   -1.26 2912 |   -0.80 2585 |   -7.39 2309 |  Georgetown
2980  Justin McCarter           =  -2.06      146  |   -0.57 2319 |   -1.49 3063 |  -17.03 2949 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Thomas Duchamp            =  -2.07      165  |   -1.34 2967 |   -0.73 2505 |  -15.51 2870 |  East Texas A&M
2982  Kevin McCarthy            =  -2.07      161  |   -0.70 2464 |   -1.37 3007 |  -15.10 2849 |  Army West Point
2983  Cade Orness               =  -2.07      132  |   -1.78 3150 |   -0.29 2043 |  -15.39 2865 |  Mount St. Mary's
2984  Fontaine Williams, Jr.    =  -2.08      200  |   -0.92 2654 |   -1.16 2883 |  -16.20 2911 |  Southeast Mo. St.
2985  Jayden Joseph             =  -2.09      132  |   -1.32 2952 |   -0.77 2552 |  -23.58 3154 |  Florida A&M
2986  Kyrell Shaw               =  -2.10      105  |   -0.90 2640 |   -1.20 2897 |  -22.47 3132 |  Morehead St.
2987  Guzman Vasilic            =  -2.11      195  |   -0.22 1938 |   -1.88 3182 |  -15.99 2895 |  Cal Poly
2988  Isaiah Dorceus            =  -2.11      114  |   -1.52 3055 |   -0.58 2364 |  -23.84 3156 |  Milwaukee
2989  Zion Pipkin               =  -2.12      156  |   -1.56 3073 |   -0.56 2335 |  -16.37 2921 |  Sam Houston
2990  Jonathan Noudjihidi       =  -2.12       72  |   -1.68 3119 |   -0.45 2222 |  -24.90 3176 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Ryan Williams             =  -2.12       88  |   -0.69 2450 |   -1.43 3035 |  -20.12 3055 |  Northeastern
2992  Maxime Carrio             =  -2.12       82  |   -1.08 2791 |   -1.04 2789 |  -22.25 3126 |  East Texas A&M
2993  Kieran Mullen             =  -2.12      130  |   -1.91 3189 |   -0.21 1935 |   -8.31 2385 |  Fla. Atlantic
2994  Raysean Johnson           =  -2.13      142  |   -1.32 2954 |   -0.81 2593 |  -18.70 3019 |  FDU
2995  Adam Boyd                 =  -2.14      182  |   -1.23 2893 |   -0.90 2671 |   -8.40 2391 |  Louisiana Tech
2996  Khayri Dunn               =  -2.14      171  |   -0.07 1763 |   -2.07 3219 |  -15.41 2866 |  UNC Asheville
2997  Christian Thompson        =  -2.14       76  |   -1.90 3184 |   -0.24 1962 |  -20.57 3073 |  Missouri St.
2998  Tanner Thomas             =  -2.14      213  |   -1.13 2822 |   -1.01 2769 |  -12.38 2689 |  Hofstra
2999  Cortez Graham-Howard      =  -2.14       95  |   -0.75 2509 |   -1.40 3017 |  -25.73 3193 |  North Ala.
3000  Nasir Muhammad            =  -2.15      180  |   -1.80 3159 |   -0.35 2104 |   -8.91 2443 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Brady Loughlin            =  -2.15      291  |   -1.28 2922 |   -0.88 2655 |   -6.47 2217 |  Brown
3002  Jeromy Davis              =  -2.16      189  |   -0.71 2473 |   -1.45 3043 |   -9.52 2489 |  Ga. Southern
3003  Andrej Acimovic           =  -2.16      161  |   -0.78 2539 |   -1.38 3008 |  -12.60 2705 |  Missouri St.
3004  Jayden Mott               =  -2.16      145  |   -1.45 3023 |   -0.71 2484 |  -15.54 2871 |  Central Conn. St.
3005  Hussain Williams          =  -2.16      116  |   -1.59 3084 |   -0.57 2358 |  -25.84 3196 |  Coppin St.
3006  Luke Jungers              =  -2.16      202  |   -1.51 3047 |   -0.65 2436 |   -8.29 2383 |  Iona
3007  Justin Jones              =  -2.16      212  |   -2.13 3222 |   -0.03 1716 |  -19.76 3043 |  Norfolk St.
3008  Jacob Daniels             =  -2.16      251  |   -0.50 2262 |   -1.66 3122 |  -10.41 2555 |  Wofford
3009  Eddie Placer              =  -2.16      189  |   -0.84 2586 |   -1.32 2974 |  -13.65 2776 |  North Florida
3010  Sublime Gbiegba           =  -2.17      154  |   -0.20 1918 |   -1.96 3203 |  -16.12 2902 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Ryan Pettis               =  -2.17      119  |   -1.68 3120 |   -0.49 2261 |  -29.17 3231 |  Wagner
3012  Jake Lemelman             =  -2.17      262  |   -1.21 2883 |   -0.96 2723 |  -16.97 2941 |  Mercyhurst
3013  Jovan Ristic              =  -2.17      212  |   -1.34 2963 |   -0.84 2610 |  -16.00 2896 |  UMBC
3014  John Broom                =  -2.19      273  |   +0.61 1005 |   -2.80 3279 |   -7.37 2308 |  Vermont
3015  Shelton Henton            =  -2.21      152  |   -0.85 2597 |   -1.35 2991 |  -10.51 2562 |  Lafayette
3016  Alan Gballou              =  -2.22       77  |   -1.21 2881 |   -1.01 2767 |  -28.55 3225 |  Eastern Wash.
3017  Myles Parker              =  -2.22      152  |   -2.12 3220 |   -0.10 1801 |  -10.78 2576 |  Marist
3018  Fazl Oshodi               =  -2.22      162  |   -1.17 2850 |   -1.05 2797 |   -6.65 2241 |  Marshall
3019  Ethan Duncan              =  -2.22      179  |   -1.07 2773 |   -1.15 2878 |   -8.90 2442 |  California Baptist
3020  Cole Edelen               =  -2.23      125  |   -2.01 3206 |   -0.22 1946 |   -7.01 2277 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Jack Sullivan             =  -2.23      241  |   -1.15 2835 |   -1.08 2832 |  -11.38 2626 |  Yale
3022  Josiah Dunham             =  -2.23      177  |   -1.38 2982 |   -0.85 2626 |  -16.75 2933 |  Southern Ind.
3023  Jaylin Payne              =  -2.23       96  |   -1.26 2913 |   -0.97 2736 |  -12.87 2725 |  FIU
3024  Michael Collins           =  -2.24      104  |   -0.65 2413 |   -1.58 3096 |   -7.55 2328 |  Lamar University
3025  Luke Kearney              =  -2.24      143  |   -0.48 2242 |   -1.76 3150 |  -16.45 2923 |  Portland St.
3026  Abdullah Amzil            =  -2.24      130  |   -1.50 3039 |   -0.74 2523 |  -21.79 3115 |  Loyola Maryland
3027  Luke Soden                =  -2.24      247  |   +0.14 1505 |   -2.38 3261 |  -15.63 2875 |  Bucknell
3028  Marsai Mason              =  -2.24      185  |   -2.19 3235 |   -0.05 1745 |  -15.09 2847 |  Lindenwood
3029  Jonas Zilinskas           =  -2.25      118  |   -0.66 2423 |   -1.59 3097 |  -13.80 2784 |  California Baptist
3030  Brett Wright              =  -2.25      153  |   -0.51 2269 |   -1.74 3146 |  -13.21 2741 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Pearse McGuinn            =  -2.25      106  |   -0.03 1724 |   -2.22 3248 |  -25.82 3195 |  Stonehill
3032  Warren Marshall IV        =  -2.26      228  |   -1.09 2795 |   -1.17 2890 |  -19.75 3042 |  Oakland
3033  Chris Arias               =  -2.27      222  |   -0.19 1896 |   -2.08 3221 |  -11.94 2671 |  Wofford
3034  Khalil Williams           =  -2.27      244  |   -1.42 3009 |   -0.84 2621 |  -13.93 2795 |  Le Moyne
3035  Jakai Sanders             =  -2.27      195  |   -1.56 3079 |   -0.71 2489 |  -18.90 3024 |  Monmouth
3036  Campbell Blogg            =  -2.27       89  |   -2.69 3270 |   +0.42 1132 |  -24.54 3166 |  Northern Colo.
3037  Ken Walker                =  -2.28      129  |   -0.93 2672 |   -1.34 2980 |  -17.05 2951 |  Saint Peter's
3038  Elijah Mitchell           =  -2.28      197  |   -1.75 3139 |   -0.52 2301 |  -24.80 3172 |  Prairie View
3039  Sayed Sayed               =  -2.28      141  |   -2.59 3265 |   +0.32 1247 |  -24.64 3169 |  Texas Southern
3040  Daniel Johnson            =  -2.28      196  |   -0.62 2370 |   -1.66 3123 |  -18.65 3015 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Mike James                =  -2.28      121  |   -0.83 2582 |   -1.45 3045 |  -24.98 3177 |  Alabama St.
3042  Manning Shareef           =  -2.28      167  |   -1.13 2823 |   -1.15 2877 |  -16.06 2898 |  Northern Colo.
3043  Dani Pounds               =  -2.29      133  |   -2.17 3229 |   -0.12 1826 |  -18.52 3006 |  Louisiana
3044  Caleb Cameron             =  -2.30      218  |   -0.30 2037 |   -1.99 3212 |  -26.42 3202 |  Mississippi Val.
3045  Daniel Ntambwe            =  -2.30      135  |   -1.23 2890 |   -1.07 2818 |  -26.12 3198 |  Eastern Ill.
3046  Ace Valentine             =  -2.31      196  |   -0.78 2541 |   -1.52 3073 |  -18.55 3012 |  Robert Morris
3047  Mark Butler               =  -2.31      281  |   -1.35 2969 |   -0.97 2725 |  -18.13 2994 |  Rider
3048  Aaron Powell              =  -2.32      157  |   -1.62 3102 |   -0.70 2472 |  -19.41 3035 |  Weber St.
3049  Derrian Ford              =  -2.32      229  |   -0.56 2312 |   -1.76 3151 |   -8.19 2378 |  Temple
3050  Jamias Ferere             =  -2.32      154  |   +0.22 1408 |   -2.55 3270 |  -20.59 3075 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Titas Sargiunas           =  -2.32      283  |   -1.11 2813 |   -1.21 2913 |  -12.96 2730 |  Lipscomb
3052  Emmett Marquardt          =  -2.33      260  |   -1.55 3070 |   -0.78 2556 |  -17.29 2957 |  Eastern Wash.
3053  Ty Francis                =  -2.33      270  |   -2.60 3266 |   +0.26 1324 |  -13.37 2753 |  Le Moyne
3054  Zavier Fitch              =  -2.34      145  |   -0.74 2498 |   -1.61 3106 |  -15.34 2863 |  UNC Greensboro
3055  Xavier Spencer            =  -2.34      232  |   -1.75 3138 |   -0.59 2376 |  -13.30 2748 |  Lindenwood
3056  Saxby Sunderland          =  -2.35      195  |   -1.25 2906 |   -1.10 2846 |  -27.95 3219 |  Alcorn
3057  Petar Ivancic             =  -2.35      118  |   -1.71 3129 |   -0.64 2429 |  -10.16 2541 |  CSU Bakersfield
3058  Andrew Crawford           =  -2.36      208  |   -1.38 2989 |   -0.97 2734 |  -14.57 2828 |  Northern Colo.
3059  Yanis Ndjonga             =  -2.37      204  |   -1.64 3107 |   -0.73 2506 |  -16.26 2913 |  Southeastern La.
3060  Ace Flagg                 =  -2.39      288  |   -1.59 3087 |   -0.79 2572 |   -9.99 2527 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Keenan Garner             =  -2.39      237  |   -0.00 1679 |   -2.39 3262 |  -11.92 2669 |  Central Mich.
3062  Jess Esso Essis           =  -2.39      212  |   -1.89 3182 |   -0.50 2273 |  -16.01 2897 |  Cal Poly
3063  Jayden Moore              =  -2.39      149  |   -1.81 3160 |   -0.58 2363 |  -12.88 2727 |  North Dakota
3064  Jayden Kelsey             =  -2.39      156  |   -1.22 2887 |   -1.17 2887 |  -11.89 2666 |  Binghamton
3065  John Roland               =  -2.40       84  |   -0.72 2486 |   -1.68 3130 |  -23.85 3157 |  William & Mary
3066  Dante Kearse              =  -2.40      171  |   -0.23 1951 |   -2.17 3239 |  -17.54 2965 |  Queens (NC)
3067  Deshawn Jean-Charles      =  -2.41      134  |   -1.09 2796 |   -1.32 2971 |  -20.49 3069 |  LIU
3068  John St. Germain III      =  -2.41      131  |   -2.23 3239 |   -0.18 1891 |  -20.59 3074 |  Holy Cross
3069  Kyle Morgan               =  -2.41      190  |   -0.97 2706 |   -1.44 3038 |  -14.86 2840 |  Winthrop
3070  Justin Hinds              =  -2.42      142  |   -0.99 2720 |   -1.43 3033 |  -10.94 2593 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Tayshaun Wells            =  -2.42      175  |   -1.10 2804 |   -1.32 2975 |  -20.36 3062 |  Gardner-Webb
3072  Nate Fouts                =  -2.43      253  |   -1.47 3031 |   -0.96 2715 |  -14.25 2813 |  Canisius
3073  Daniel Michelini-Jackson  =  -2.43      167  |   -1.18 2861 |   -1.25 2936 |  -18.71 3020 |  A&M-Corpus Christi
3074  Ty Bevins                 =  -2.43      282  |   -0.45 2218 |   -1.98 3207 |  -17.75 2971 |  Rider
3075  Alphonzo Billups III      =  -2.44      294  |   -0.80 2553 |   -1.64 3115 |   -6.47 2218 |  Longwood
3076  Christian Valarezo        =  -2.44      131  |   -0.46 2223 |   -1.98 3208 |  -19.29 3033 |  West Florida
3077  Kenneth Chime             =  -2.45      206  |   -0.49 2255 |   -1.96 3200 |  -16.53 2929 |  West Ga.
3078  Arman Madi                =  -2.45      106  |   -1.88 3179 |   -0.57 2349 |  -22.27 3127 |  Sacramento St.
3079  Favour Aire               =  -2.45       85  |   -1.60 3090 |   -0.85 2628 |  -34.49 3260 |  Coppin St.
3080  Jordan Pennick            =  -2.46      282  |   -1.36 2973 |   -1.10 2848 |  -10.91 2589 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Ahmad Torrence            =  -2.46      103  |   -1.92 3192 |   -0.54 2314 |  -26.81 3207 |  Norfolk St.
3082  Kobe Edwards              =  -2.46       92  |   -0.92 2662 |   -1.54 3078 |  -18.54 3009 |  Col. of Charleston
3083  Kendall Blue              =  -2.46      158  |   -0.68 2448 |   -1.78 3157 |   -9.56 2492 |  St. Thomas (MN)
3084  Ewan Steele               =  -2.46      121  |   -2.18 3231 |   -0.28 2025 |  -25.68 3191 |  Stonehill
3085  Geoff Sprouse             =  -2.47      238  |   -1.37 2981 |   -1.10 2845 |  -17.83 2978 |  Mercyhurst
3086  Olavi Suutela             =  -2.48      100  |   -0.55 2297 |   -1.93 3192 |  -16.45 2924 |  UC San Diego
3087  Deven Bates               =  -2.48       92  |   -1.19 2869 |   -1.29 2960 |  -18.99 3027 |  Louisiana Tech
3088  Aris Rodriguez            =  -2.48      177  |   -1.76 3143 |   -0.71 2492 |  -18.17 2996 |  Utah Tech
3089  Sean Griffin              =  -2.49      120  |   -1.72 3133 |   -0.76 2541 |  -21.36 3103 |  Navy
3090  Ayden Carter              =  -2.49      224  |   -0.37 2126 |   -2.11 3229 |  -18.87 3022 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Sebastien Emenalo         =  -2.49      127  |   -1.98 3200 |   -0.51 2289 |  -25.10 3183 |  Loyola Maryland
3092  Miles Webb                =  -2.50      198  |   -0.87 2613 |   -1.62 3109 |  -13.56 2768 |  USC Upstate
3093  Yoro Diallo               =  -2.50       68  |   -1.87 3177 |   -0.63 2416 |  -20.54 3071 |  Notre Dame
3094  Ethan Blackmon            =  -2.51       98  |   -1.67 3117 |   -0.84 2608 |  -18.36 3002 |  Louisiana Tech
3095  Cham Okey                 =  -2.51      204  |   -1.25 2902 |   -1.26 2947 |  -16.17 2909 |  LSU New Orleans
3096  Sean Van Dorn Jr.         =  -2.51      104  |   -0.29 2023 |   -2.22 3247 |  -35.91 3266 |  Southern U.
3097  Nick Richart              =  -2.51      112  |   -1.27 2919 |   -1.24 2932 |  -14.63 2831 |  California Baptist
3098  Kelcy Phipps              =  -2.51      223  |   -1.39 2992 |   -1.13 2861 |  -13.04 2734 |  UNC Asheville
3099  Julien Smith              =  -2.53       93  |   -3.08 3280 |   +0.55  981 |  -22.52 3133 |  Mount St. Mary's
3100  Trey Simpson              =  -2.53      115  |   -1.77 3149 |   -0.76 2539 |  -14.22 2812 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Jo Van Buggenhout         =  -2.53       92  |   -1.57 3080 |   -0.97 2730 |  -21.69 3110 |  Sacred Heart
3102  Royal Blue Smith          =  -2.54      122  |   -0.58 2329 |   -1.95 3197 |  -10.49 2559 |  Arkansas St.
3103  Andrew Austin             =  -2.54       69  |   -1.99 3204 |   -0.54 2320 |  -40.74 3278 |  Eastern Ill.
3104  J.C. Riley Jr.            =  -2.54       79  |   -0.44 2197 |   -2.10 3227 |  -31.82 3248 |  Norfolk St.
3105  Rontavious Blackshear     =  -2.54      109  |   -1.48 3035 |   -1.06 2805 |  -21.66 3109 |  Niagara
3106  Camden Thompson           =  -2.56      212  |   -0.80 2549 |   -1.77 3154 |  -22.64 3135 |  Oakland
3107  Rocco Lamuno              =  -2.57      294  |   -1.10 2808 |   -1.47 3055 |  -16.22 2912 |  Bucknell
3108  Denver Anglin             =  -2.57      247  |   -0.97 2700 |   -1.61 3105 |   -9.74 2504 |  Merrimack
3109  Dom Clay                  =  -2.58      157  |   -2.20 3237 |   -0.38 2141 |  -17.76 2972 |  Lindenwood
3110  Bahsil Laster             =  -2.59      290  |   -1.50 3043 |   -1.09 2839 |  -18.08 2992 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Marcus Hall               =  -2.59      276  |   -0.51 2263 |   -2.09 3225 |  -12.31 2681 |  Green Bay
3112  Ibrahima Traore           =  -2.60      171  |   -2.26 3243 |   -0.34 2099 |  -12.35 2684 |  Morgan St.
3113  Shaedon Simpson           =  -2.60      104  |   -1.51 3044 |   -1.10 2843 |  -21.97 3121 |  Saint Peter's
3114  Zach Kraft                =  -2.60      217  |   -0.60 2346 |   -2.01 3214 |   -8.87 2440 |  North Dakota
3115  Roman Miller              =  -2.60       77  |   -0.94 2682 |   -1.66 3124 |  -37.74 3273 |  Stetson
3116  Joshua DeCady             =  -2.60      212  |   -1.25 2905 |   -1.35 2992 |  -13.36 2752 |  Hofstra
3117  Jordan Muller             =  -2.61      268  |   -0.89 2630 |   -1.72 3140 |   -7.54 2327 |  California Baptist
3118  Andre Pasha               =  -2.61      243  |   -1.93 3194 |   -0.68 2463 |  -10.21 2544 |  Bryant
3119  Jackson Seastrunk         =  -2.61      107  |   -0.70 2467 |   -1.90 3188 |  -19.95 3049 |  Bradley
3120  Cam Amboree               =  -2.61      131  |   -0.97 2704 |   -1.64 3114 |  -32.52 3252 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Papa Kounta               =  -2.61       84  |   -1.06 2769 |   -1.56 3085 |  -23.38 3153 |  UAlbany
3122  Kedrick Osby              =  -2.61      187  |   -1.56 3078 |   -1.05 2800 |  -18.56 3013 |  LSU New Orleans
3123  Jacoi Hutchinson          =  -2.62      279  |   -1.49 3036 |   -1.13 2868 |  -11.59 2643 |  Troy
3124  Jalen Calloway            =  -2.62      183  |   -0.41 2166 |   -2.21 3246 |  -26.81 3206 |  Eastern Ill.
3125  Devon Malcolm             =  -2.63      139  |   -3.18 3282 |   +0.54  985 |  -15.00 2843 |  UC Riverside
3126  Nassim Mashhour           =  -2.64      354  |   -0.30 2031 |   -2.34 3257 |  -19.83 3045 |  Oakland
3127  Cam Estevez               =  -2.64      181  |   -2.01 3207 |   -0.63 2422 |  -29.50 3233 |  Wagner
3128  Devon Arlington           =  -2.65      208  |   -2.15 3226 |   -0.51 2282 |  -16.95 2940 |  Stonehill
3129  Jamyron Keller            =  -2.66      169  |   -1.60 3091 |   -1.06 2811 |  -16.53 2928 |  Louisiana
3130  Kyle Pock                 =  -2.67       73  |   -1.01 2735 |   -1.66 3120 |  -27.11 3212 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Dyllan Thompson           =  -2.69      119  |   -0.59 2334 |   -2.10 3228 |  -25.08 3181 |  Weber St.
3132  Chandler Davis            =  -2.69      126  |   -1.27 2918 |   -1.43 3031 |  -28.39 3223 |  Florida A&M
3133  Trenton Walters           =  -2.70       94  |   -1.82 3164 |   -0.88 2653 |  -26.86 3209 |  Niagara
3134  Jamie Phillips Jr.        =  -2.70      244  |   +0.32 1316 |   -3.03 3285 |  -17.43 2961 |  Jacksonville
3135  Nigel Thomas              =  -2.71      126  |   -1.47 3028 |   -1.24 2928 |  -35.37 3264 |  Alcorn
3136  Trey Perry                =  -2.71      254  |   -1.58 3083 |   -1.13 2864 |  -13.99 2800 |  Coastal Carolina
3137  Victor Vanderstraeten     =  -2.71      323  |   -1.15 2834 |   -1.57 3089 |  -14.13 2807 |  NJIT
3138  JJ Starling               =  -2.72      222  |   -1.56 3074 |   -1.16 2882 |  -13.89 2790 |  Buffalo
3139  Jhace Johnson             =  -2.72      195  |   -1.65 3112 |   -1.07 2825 |  -14.14 2808 |  Central Conn. St.
3140  Deondrea Lindsey          =  -2.73      140  |   -1.43 3011 |   -1.30 2965 |  -24.27 3162 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Trent Edwards             =  -2.73      218  |   -3.01 3279 |   +0.28 1296 |  -11.03 2601 |  Morgan St.
3142  Jude Haigh                =  -2.74      141  |   -1.30 2943 |   -1.44 3037 |  -22.69 3139 |  Holy Cross
3143  Devin Dinkins             =  -2.75      100  |   -1.72 3131 |   -1.03 2783 |  -19.16 3032 |  Delaware
3144  Eddie Cooke III           =  -2.75      165  |   -2.86 3273 |   +0.11 1526 |  -20.94 3089 |  Robert Morris
3145  Nick Jones                =  -2.76      148  |   -0.93 2669 |   -1.83 3170 |  -21.80 3116 |  LSU New Orleans
3146  Anthony Arrington, Jr.    =  -2.76      232  |   -1.39 2996 |   -1.37 3004 |  -13.44 2760 |  Mount St. Mary's
3147  Dramane Camara            =  -2.76      193  |   -1.18 2866 |   -1.58 3094 |  -21.54 3107 |  Norfolk St.
3148  Geon Hutchins             =  -2.76      165  |   -2.01 3208 |   -0.75 2536 |  -16.98 2944 |  UNI
3149  Khalil Farmer             =  -2.77      305  |   -1.00 2725 |   -1.77 3155 |  -18.34 3000 |  Rider
3150  Brendan Johnson           =  -2.77      266  |   -1.93 3195 |   -0.84 2613 |  -22.68 3138 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Tybo Bailey               =  -2.78      155  |   -1.75 3136 |   -1.03 2782 |  -20.18 3058 |  Southeastern La.
3152  Braylon Jackson           =  -2.79       68  |   -1.59 3086 |   -1.20 2902 |  -31.62 3247 |  South Carolina St.
3153  Josiah Coleman            =  -2.79      220  |   -3.72 3288 |   +0.92  617 |   -7.52 2324 |  New Hampshire
3154  Jaylen Cross              =  -2.79      232  |   -1.24 2900 |   -1.55 3083 |  -13.57 2769 |  Coastal Carolina
3155  Jaylen Wharton            =  -2.80       97  |   -1.43 3015 |   -1.37 3005 |  -37.52 3269 |  Prairie View
3156  Jaden Ellis               =  -2.81      125  |   -1.43 3013 |   -1.38 3010 |  -18.54 3007 |  Army West Point
3157  Chase Dawson              =  -2.81      251  |   -0.55 2302 |   -2.26 3251 |  -16.39 2922 |  Morehead St.
3158  Steven Huan               =  -2.82       76  |   -2.51 3260 |   -0.31 2059 |  -32.85 3256 |  UMBC
3159  Michael Wilson Jr.        =  -2.82      353  |   -1.67 3116 |   -1.16 2880 |  -13.17 2740 |  Canisius
3160  Rob Diaz III              =  -2.82      272  |   -0.86 2599 |   -1.97 3204 |  -11.84 2661 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Godswill Erheriene        =  -2.84      234  |   -1.15 2838 |   -1.69 3134 |  -18.50 3004 |  UIW
3162  Quron Elliott             =  -2.85      216  |   -0.66 2422 |   -2.19 3241 |  -14.41 2822 |  Manhattan
3163  Rocco Awad                =  -2.85      181  |   -2.31 3247 |   -0.54 2316 |  -19.69 3039 |  NJIT
3164  Ta'Zir Smith              =  -2.85      184  |   -2.06 3215 |   -0.80 2580 |  -20.22 3059 |  Robert Morris
3165  Aaron Hall                =  -2.86       92  |   -2.14 3223 |   -0.72 2494 |  -37.66 3271 |  Southern U.
3166  London Maiden             =  -2.86      215  |   -2.24 3241 |   -0.62 2408 |  -21.03 3090 |  Detroit Mercy
3167  Juok Riak                 =  -2.88       99  |   -0.92 2665 |   -1.96 3202 |  -30.17 3238 |  Southern Utah
3168  Jordan Lowery             =  -2.89      172  |   -1.16 2844 |   -1.73 3145 |  -20.83 3082 |  Cleveland St.
3169  Tanner Cuff               =  -2.89      154  |   -1.42 3010 |   -1.47 3053 |  -10.62 2570 |  Hawaii
3170  Augustine Ekwe            =  -2.89      270  |   -1.74 3135 |   -1.15 2875 |  -18.33 2999 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Chris Fields Jr.          =  -2.90      348  |   -0.88 2623 |   -2.02 3215 |  -20.66 3078 |  Oakland
3172  Langston Reynolds         =  -2.90      253  |   -1.92 3191 |   -0.98 2750 |  -13.67 2777 |  Northern Colo.
3173  Jermaine Coleman          =  -2.91      104  |   -1.59 3085 |   -1.33 2976 |  -26.33 3200 |  Youngstown St.
3174  Tory James Jr.            =  -2.92      180  |   -1.63 3103 |   -1.29 2962 |  -29.85 3234 |  Mississippi Val.
3175  Tanner Vogel              =  -2.93      202  |   -0.29 2020 |   -2.65 3274 |  -28.92 3229 |  Eastern Ill.
3176  Anton Safin               =  -2.94       82  |   -1.24 2898 |   -1.70 3136 |  -25.24 3184 |  California Baptist
3177  Jacen Holloway            =  -2.95      312  |   -2.50 3259 |   -0.45 2225 |   -8.98 2447 |  Army West Point
3178  Armari Carraway           =  -2.96      108  |   -1.02 2742 |   -1.94 3194 |  -28.18 3220 |  Chicago St.
3179  Willie Foster             =  -2.96      222  |   -1.55 3063 |   -1.42 3025 |  -16.15 2906 |  Northern Ky.
3180  JR Bartelus               =  -2.96      168  |   -2.49 3257 |   -0.47 2243 |  -21.48 3105 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Chris Eagan               =  -2.97       80  |   -1.51 3045 |   -1.46 3048 |  -26.99 3210 |  American
3182  Teon Tindal               =  -2.97      105  |   -1.31 2949 |   -1.66 3121 |  -23.36 3152 |  South Carolina St.
3183  B.J. Davis-Ray            =  -2.98      300  |   -2.04 3213 |   -0.94 2702 |  -11.51 2634 |  Northern Ky.
3184  Tai Hamilton              =  -2.99      102  |   -1.77 3145 |   -1.22 2918 |  -27.30 3213 |  Winthrop
3185  Mario Tatum, Jr.          =  -2.99      288  |   -1.11 2812 |   -1.88 3180 |  -15.10 2848 |  NJIT
3186  Tajae Jones               =  -2.99      123  |   -2.01 3210 |   -0.98 2747 |  -36.02 3267 |  Wagner
3187  Nathan Ojukwu             =  -2.99      120  |   -0.70 2462 |   -2.30 3254 |  -25.05 3180 |  Northwestern St.
3188  Noah Limol                =  -2.99      101  |   -1.68 3122 |   -1.31 2968 |  -24.10 3161 |  Mount St. Mary's
3189  Antonio Baker Jr.         =  -3.00       96  |   -0.92 2660 |   -2.08 3224 |  -37.57 3270 |  Florida A&M
3190  Jah-Mel Bruce             =  -3.00      148  |   -1.79 3155 |   -1.21 2910 |  -20.84 3083 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Khalil Badru              =  -3.00      181  |   -0.41 2162 |   -2.60 3273 |  -16.32 2918 |  Vermont
3192  Tayvion Tangiora          =  -3.01       77  |   -1.55 3064 |   -1.46 3046 |  -35.14 3263 |  Morehead St.
3193  Tyler Spratt              =  -3.02      258  |   -1.59 3088 |   -1.42 3029 |  -20.61 3076 |  Detroit Mercy
3194  Caden Hawkins             =  -3.02       76  |   -0.94 2680 |   -2.08 3223 |  -25.31 3187 |  Southern Ill.
3195  Jordan Skyers             =  -3.03      310  |   -1.46 3027 |   -1.57 3090 |  -18.54 3008 |  Norfolk St.
3196  Trevor Hennig             =  -3.05      173  |   -1.49 3038 |   -1.56 3086 |  -11.81 2658 |  ETSU
3197  Kaden Rickard             =  -3.06      128  |   -1.58 3082 |   -1.48 3061 |  -10.92 2591 |  Kennesaw St.
3198  Darrion Sutton            =  -3.09      140  |   -1.13 2824 |   -1.95 3199 |  -24.38 3164 |  Southeast Mo. St.
3199  Caleb Williams            =  -3.09      211  |   -0.92 2661 |   -2.17 3240 |  -20.69 3079 |  Jacksonville
3200  Jason Kimbrough Jr.       =  -3.10      266  |   -0.76 2526 |   -2.34 3256 |  -23.25 3150 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Jayme Mitchell Jr.        =  -3.11      147  |   -2.39 3252 |   -0.72 2499 |  -22.76 3140 |  Hampton
3202  Christian Richardson      =  -3.11      147  |   -1.29 2932 |   -1.82 3164 |  -38.78 3275 |  Alcorn
3203  Dorian McMillian          =  -3.13      275  |   -2.73 3271 |   -0.40 2167 |  -22.23 3125 |  Jackson St.
3204  LeBron Thomas             =  -3.14       85  |   -1.56 3076 |   -1.58 3095 |  -31.13 3245 |  Green Bay
3205  Makoi Mabor Makoi         =  -3.16      202  |   -1.69 3123 |   -1.47 3051 |  -17.78 2973 |  Mercer
3206  Sadiku Ibine Ayo          =  -3.16      163  |   -1.44 3016 |   -1.73 3143 |  -14.94 2842 |  Iona
3207  Cole Farrell              =  -3.16      211  |   -2.03 3212 |   -1.13 2865 |  -16.13 2903 |  Niagara
3208  Ralph Martino Jr.         =  -3.17      123  |   -1.61 3096 |   -1.56 3088 |  -30.87 3244 |  Florida A&M
3209  Xavier Istomin-Monroe     =  -3.18      147  |   -1.07 2774 |   -2.11 3230 |  -28.78 3228 |  Detroit Mercy
3210  Luke Mayberry             =  -3.20      138  |   -2.34 3250 |   -0.85 2631 |  -22.97 3147 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Kahlil Singleton          =  -3.21      223  |   -1.70 3124 |   -1.51 3068 |  -18.69 3018 |  LSU New Orleans
3212  Devin Davenport           =  -3.22      112  |   -1.75 3137 |   -1.48 3058 |  -39.75 3277 |  Eastern Ill.
3213  Jinwoo Kim                =  -3.22      302  |   -1.51 3048 |   -1.71 3139 |  -14.68 2832 |  Navy
3214  Jahmari Hamilton-Brown    =  -3.23      138  |   -1.83 3165 |   -1.40 3018 |  -47.21 3286 |  Ark.-Pine Bluff
3215  Matt Anglo                =  -3.23      131  |   -1.24 2895 |   -1.99 3210 |  -34.34 3259 |  Mississippi Val.
3216  Gabe Pickens              =  -3.23       90  |   -0.85 2595 |   -2.38 3260 |  -28.31 3221 |  New Mexico St.
3217  Tyrell Bowles             =  -3.23      224  |   -2.56 3263 |   -0.67 2459 |  -18.55 3011 |  LIU
3218  Killian Gribben           =  -3.24      158  |   -2.26 3244 |   -0.98 2741 |  -20.49 3068 |  Maine
3219  Jalen Brown               =  -3.24      138  |   -1.30 2938 |   -1.94 3195 |  -22.81 3145 |  Montana
3220  Kehlin Farooq             =  -3.26      230  |   -0.43 2179 |   -2.83 3280 |  -25.43 3188 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Treven Raymon             =  -3.26      131  |   -1.84 3168 |   -1.42 3030 |  -21.15 3093 |  South Carolina St.
3222  Ben Kalonji               =  -3.26      192  |   -2.40 3254 |   -0.86 2636 |  -21.71 3111 |  Chicago St.
3223  Lance Stone               =  -3.27      221  |   -1.55 3071 |   -1.72 3141 |  -22.32 3129 |  Detroit Mercy
3224  Justin Page               =  -3.29      167  |   -0.75 2512 |   -2.54 3268 |  -32.24 3249 |  Southern U.
3225  Jackson Skipper           =  -3.31      157  |   -1.38 2986 |   -1.93 3193 |  -24.41 3165 |  Gardner-Webb
3226  John Kelly                =  -3.32      206  |   -2.14 3224 |   -1.17 2889 |  -20.78 3081 |  NJIT
3227  Tristen Wilson            =  -3.33      307  |   -2.56 3264 |   -0.77 2550 |  -15.41 2867 |  Holy Cross
3228  Rex Stirling              =  -3.33      117  |   -1.66 3114 |   -1.67 3128 |  -33.37 3257 |  Jacksonville
3229  Chas Lewless              =  -3.35      220  |   -1.94 3197 |   -1.41 3024 |  -18.07 2991 |  West Ga.
3230  Tymias Williams           =  -3.37      239  |   -1.54 3060 |   -1.83 3171 |  -28.68 3227 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Clarence Massamba         =  -3.38      207  |   -1.55 3068 |   -1.83 3166 |  -10.07 2533 |  UC Davis
3232  Josh Pratt                =  -3.39      198  |   -1.74 3134 |   -1.65 3119 |   -7.09 2284 |  Columbia
3233  Taj Bryant                =  -3.39      168  |   -3.39 3285 |   +0.00 1660 |  -32.85 3255 |  Wagner
3234  Nikk Williams             =  -3.41      149  |   -2.69 3269 |   -0.72 2497 |  -30.70 3242 |  Jackson St.
3235  Flash Burton              =  -3.42      231  |   -2.15 3225 |   -1.27 2952 |  -20.11 3054 |  UMBC
3236  Everett Barnes            =  -3.43      130  |   -2.28 3246 |   -1.15 2874 |  -29.92 3236 |  Loyola Maryland
3237  Cahmai Crosby             =  -3.44      205  |   -1.85 3173 |   -1.59 3101 |  -19.02 3029 |  Omaha
3238  Drew McKenna              =  -3.45      186  |   -3.75 3290 |   +0.30 1262 |  -13.63 2774 |  New Hampshire
3239  Devin Ceaser              =  -3.45      187  |   -2.55 3262 |   -0.90 2670 |  -21.04 3091 |  UMBC
3240  Juaquin Dixon             =  -3.46      149  |   -2.34 3249 |   -1.12 2859 |  -24.09 3160 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Kaden Stuckey             =  -3.47      139  |   -1.40 2997 |   -2.08 3220 |  -29.07 3230 |  Le Moyne
3242  Nicholas McLean           =  -3.48      167  |   -1.25 2910 |   -2.22 3250 |  -20.48 3067 |  Queens (NC)
3243  Deraje Agbaosi            =  -3.49      210  |   -2.88 3275 |   -0.61 2397 |  -22.53 3134 |  Mercyhurst
3244  Calvin Sirmans            =  -3.51      248  |   -1.30 2936 |   -2.21 3244 |  -32.64 3253 |  Alcorn
3245  Gabriel Martinez          =  -3.54      210  |   -1.51 3049 |   -2.03 3218 |  -30.76 3243 |  Mississippi Val.
3246  Bryce Baker               =  -3.54      330  |   -1.06 2770 |   -2.49 3264 |  -20.08 3052 |  Rider
3247  Josh Powell               =  -3.55      148  |   -1.79 3153 |   -1.76 3153 |  -36.87 3268 |  Alcorn
3248  Elijah Elliott            =  -3.57      190  |   -1.65 3110 |   -1.92 3191 |  -20.15 3057 |  North Florida
3249  Davius Loury              =  -3.60      137  |   -2.39 3253 |   -1.21 2908 |  -29.87 3235 |  Chicago St.
3250  Grant Whitaker            =  -3.64      132  |   -1.05 2766 |   -2.59 3272 |  -28.34 3222 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Alvin Cole                =  -3.64      205  |   -2.91 3276 |   -0.74 2521 |  -27.31 3214 |  UMES
3252  Aidan Richard             =  -3.67      319  |   -3.21 3283 |   -0.46 2233 |  -15.83 2885 |  Holy Cross
3253  James Jones               =  -3.67      193  |   -2.19 3236 |   -1.48 3059 |  -17.82 2977 |  Central Conn. St.
3254  Vince Buzelis             =  -3.68      284  |   -1.71 3127 |   -1.97 3206 |  -10.75 2575 |  South Dakota
3255  Bryan Akanmu              =  -3.70       70  |   -1.15 2839 |   -2.54 3269 |  -47.49 3288 |  Chicago St.
3256  Kean Webb                 =  -3.72      133  |   -2.17 3228 |   -1.55 3082 |  -25.63 3189 |  UAlbany
3257  Danny Stephens            =  -3.75      212  |   -2.38 3251 |   -1.37 3006 |  -17.37 2959 |  Western Ill.
3258  Brandon Weston            =  -3.78      175  |   -1.90 3183 |   -1.89 3183 |  -17.65 2968 |  Southern Miss.
3259  Braylhan Thomas           =  -3.80      177  |   -2.19 3234 |   -1.62 3107 |  -34.63 3261 |  Alcorn
3260  Trenton Ruth              =  -3.81      210  |   -2.19 3233 |   -1.62 3108 |  -21.75 3113 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Saadiq Moore              =  -3.87      173  |   -2.24 3240 |   -1.64 3111 |  -30.31 3240 |  UMES
3262  Ries Naugle               =  -3.87      276  |   -1.96 3199 |   -1.92 3190 |  -13.91 2791 |  USC Upstate
3263  Rayvon Griffith           =  -3.88      194  |   -0.32 2057 |   -3.57 3289 |  -21.62 3108 |  Cleveland St.
3264  Ben Pearce                =  -3.98      323  |   -2.10 3219 |   -1.89 3184 |  -13.63 2773 |  Manhattan
3265  Jesse Mcintosh            =  -4.00      121  |   -0.14 1840 |   -3.86 3290 |  -26.82 3208 |  William & Mary
3266  Dayjaun Anderson          =  -4.02      368  |   -1.28 2924 |   -2.74 3277 |  -20.46 3066 |  ULM
3267  Pavle Stosic              =  -4.05      128  |   -1.56 3075 |   -2.49 3265 |  -31.27 3246 |  FDU
3268  Jahseem Felton            =  -4.06      135  |   -1.84 3170 |   -2.22 3249 |  -41.06 3280 |  Alcorn
3269  Braylon Johnson           =  -4.09      144  |   -1.16 2848 |   -2.93 3282 |  -48.28 3290 |  Ark.-Pine Bluff
3270  MACALEAB.RICH             =  -4.14      139  |   -2.27 3245 |   -1.87 3176 |  -46.70 3285 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3271  Daniel Dormu              =  -4.23      189  |   -1.91 3188 |   -2.32 3255 |  -33.56 3258 |  Southern U.
3272  Preist Ryan               =  -4.23      329  |   -2.87 3274 |   -1.36 2997 |  -15.94 2893 |  Canisius
3273  Marqueas Bell             =  -4.29      175  |   -1.77 3148 |   -2.52 3267 |  -25.04 3179 |  Southeast Mo. St.
3274  Carter Berg-McLean        =  -4.31      210  |   -2.50 3258 |   -1.81 3163 |  -24.57 3167 |  Loyola Maryland
3275  Trey Thomas               =  -4.34      253  |   -2.18 3230 |   -2.16 3238 |  -32.40 3250 |  Alcorn
3276  Jaden Miller              =  -4.35      153  |   -1.09 2798 |   -3.26 3287 |  -41.02 3279 |  Eastern Ill.
3277  Malek Robinson            =  -4.36      280  |   -2.53 3261 |   -1.84 3172 |  -20.90 3087 |  Chicago St.
3278  Jaden Kempson             =  -4.43      252  |   -3.16 3281 |   -1.27 2949 |  -26.08 3197 |  Florida A&M
3279  Micah Bell                =  -4.43      159  |   -2.68 3268 |   -1.76 3149 |  -35.58 3265 |  Prairie View
3280  Karris Bilal              =  -4.48      316  |   -2.80 3272 |   -1.68 3132 |  -24.81 3173 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3281  Jalen Tatum               =  -4.66      333  |   -2.94 3277 |   -1.72 3142 |  -39.54 3276 |  Ark.-Pine Bluff
3282  Kalli Johnson             =  -4.81      181  |   -1.78 3152 |   -3.02 3284 |  -47.30 3287 |  Ark.-Pine Bluff
3283  CJ Smith                  =  -4.81      240  |   -2.16 3227 |   -2.65 3275 |  -43.72 3282 |  Ark.-Pine Bluff
3284  Daisean Williford         =  -4.86      244  |   -2.45 3256 |   -2.42 3263 |  -27.47 3215 |  Florida A&M
3285  Markus Blackwell          =  -4.89      111  |   -3.35 3284 |   -1.54 3077 |  -46.14 3283 |  Eastern Ill.
3286  Clinton Efinda            =  -4.93      334  |   -2.09 3218 |   -2.84 3281 |  -17.00 2947 |  Canisius
3287  Patrick O'Brien           =  -5.02      176  |   -3.67 3287 |   -1.35 2986 |  -30.06 3237 |  Bucknell
3288  Ma'Kye Taylor             =  -5.06      222  |   -3.40 3286 |   -1.66 3125 |  -37.68 3272 |  Alcorn
3289  Jai’chaunn Hayes          =  -5.19      260  |   -2.62 3267 |   -2.57 3271 |  -43.67 3281 |  Ark.-Pine Bluff
3290  Creed Williamson          =  -7.08      291  |   -3.73 3289 |   -3.34 3288 |  -48.02 3289 |  Ark.-Pine Bluff
```
