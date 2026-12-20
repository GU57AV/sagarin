# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-19. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 19 Saturday, 2038 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 93+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 69.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +7.16      376  |   +3.29   28 |   +3.87    5 |  +32.25   11 |  Vanderbilt
   2  Motiejus Krivas           =  +6.58      368  |   +3.87   10 |   +2.71   34 |  +22.33  112 |  Arizona
   3  Quinn Ellis               =  +6.51      447  |   +3.45   20 |   +3.06   16 |  +21.00  149 |  St. John's (NY)
   4  Pryce Sandfort            =  +6.45      379  |   +5.16    1 |   +1.29  451 |  +24.49   70 |  Nebraska
   5  Quentin Coleman           =  +6.44      303  |   +4.80    3 |   +1.64  249 |  +31.27   12 |  Illinois
   6  Mason Falslev             =  +6.00      385  |   +4.36    4 |   +1.64  247 |  +28.64   26 |  Utah St.
   7  Dedan Thomas Jr.          =  +5.86      365  |   +3.36   23 |   +2.50   54 |  +23.61   82 |  Houston
   8  Dallin Hall               =  +5.78      398  |   +4.20    6 |   +1.58  276 |  +27.83   33 |  Utah St.
   9  Donovan Dent              =  +5.68      424  |   +2.96   55 |   +2.72   32 |  +23.23   95 |  LSU
  10  Andrej Stojakovic         =  +5.65      304  |   +5.01    2 |   +0.64  930 |  +30.62   15 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Brayden Shorter           =  +5.51      309  |   +2.83   66 |   +2.68   37 |  +28.47   27 |  Murray St.
  12  Brady Koehler             =  +5.48      380  |   +4.21    5 |   +1.27  460 |  +17.67  261 |  Notre Dame
  13  Jaeden Mustaf             =  +5.41      340  |   +2.73   79 |   +2.69   35 |  +27.23   39 |  Indiana
  14  Austin Goosby             =  +5.40      349  |   +1.99  229 |   +3.41   10 |  +26.49   46 |  Texas
  15  Tounde Yessoufou          =  +5.39      350  |   +1.83  280 |   +3.56    7 |  +22.53  107 |  St. John's (NY)
  16  Shelton Henderson         =  +5.25      397  |   +0.98  758 |   +4.27    1 |  +25.46   53 |  Miami (FL)
  17  Tomislav Ivisic           =  +5.25      266  |   +3.71   12 |   +1.53  297 |  +33.13    7 |  Illinois
  18  Robert Wright III         =  +5.20      290  |   +3.74   11 |   +1.46  341 |  +23.23   94 |  BYU
  19  Caleb Holt                =  +5.12      376  |   +3.12   41 |   +2.00  130 |  +19.24  207 |  Arizona
  20  Zavier Zens               =  +5.11      265  |   +3.46   19 |   +1.64  245 |  +31.06   13 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Ben Henshall              =  +5.08      299  |   +2.78   72 |   +2.30   80 |  +25.18   58 |  Ole Miss
  22  Darren Harris             =  +5.04      357  |   +4.04    7 |   +0.99  639 |  +25.74   50 |  Indiana
  23  Cruz Davis                =  +5.00      374  |   +1.08  667 |   +3.92    4 |  +22.78  104 |  Texas Tech
  24  Royce Parham              =  +4.98      361  |   +2.51  111 |   +2.47   56 |  +21.80  129 |  Marquette
  25  Ethan Brown               =  +4.95      319  |   +3.07   43 |   +1.88  163 |  +29.33   22 |  Illinois
  26  Johann Grünloh            =  +4.91      356  |   +1.78  299 |   +3.14   14 |  +23.59   84 |  Virginia
  27  Brent Bland               =  +4.88      206  |   +2.97   52 |   +1.91  151 |  +33.97    2 |  Miami (FL)
  28  Cayden Boozer             =  +4.83      281  |   +2.15  186 |   +2.68   36 |  +22.31  113 |  Duke
  29  Michael Ruzic             =  +4.81      283  |   +2.56  102 |   +2.26   85 |  +27.15   40 |  LSU
  30  Caleb Gaskins             =  +4.76      267  |   +1.56  401 |   +3.20   12 |  +32.71    9 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Joseph Tugler             =  +4.76      313  |   +2.87   58 |   +1.88  162 |  +22.10  119 |  Houston
  32  Asim Djulovic             =  +4.75      367  |   +3.33   24 |   +1.42  378 |  +16.45  307 |  Butler
  33  Jeremy Dent-Smith         =  +4.73      367  |   +3.68   13 |   +1.05  601 |  +13.80  438 |  Saint Mary's (CA)
  34  Tre White                 =  +4.70      329  |   +2.30  155 |   +2.40   65 |  +18.56  226 |  Kansas
  35  Jalil Bethea              =  +4.69      274  |   +2.35  143 |   +2.34   73 |  +21.94  122 |  Pittsburgh
  36  Adam Clark                =  +4.67      383  |   +2.70   84 |   +1.98  136 |  +21.68  133 |  Ole Miss
  37  Dovydas Butka             =  +4.66      359  |   +2.26  166 |   +2.40   63 |  +17.16  279 |  Boise St.
  38  Tyran Stokes              =  +4.62      257  |   +2.00  219 |   +2.62   44 |  +20.92  153 |  Kansas
  39  Brandon Williams          =  +4.62      188  |   +2.74   77 |   +1.88  161 |  +33.76    3 |  UCLA
  40  Lincoln Williams          =  +4.55      179  |   +3.39   22 |   +1.16  519 |  +33.70    5 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Narcisse Ngoy             =  +4.55      177  |   +1.09  658 |   +3.46    9 |  +30.55   17 |  Auburn
  42  Jermaine O'Neal Jr.       =  +4.54      166  |   +2.51  109 |   +2.03  127 |  +33.75    4 |  SMU
  43  Thijs De Ridder           =  +4.54      323  |   +2.71   80 |   +1.83  188 |  +24.33   73 |  Virginia
  44  Amari Allen               =  +4.53      390  |   +3.15   39 |   +1.38  391 |   +8.94  802 |  Alabama
  45  J.P. Estrella             =  +4.52      337  |   +3.61   15 |   +0.91  697 |  +11.86  567 |  Michigan
  46  Alijah Arenas             =  +4.50      421  |   +2.27  160 |   +2.23   92 |  +17.83  255 |  Southern California
  47  Urban Klavzar             =  +4.49      281  |   +2.59   98 |   +1.90  152 |  +19.39  203 |  Florida
  48  JJ Andrews                =  +4.43      245  |   +2.04  215 |   +2.40   66 |  +21.03  147 |  Arkansas
  49  Jaylen Petty              =  +4.43      311  |   +2.53  105 |   +1.90  153 |  +22.35  111 |  UCLA
  50  Josh Clark                =  +4.42      182  |   +3.00   49 |   +1.42  371 |  +29.65   21 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Tre Singleton             =  +4.42      356  |   +1.20  599 |   +3.22   11 |  +21.00  148 |  Iowa St.
  52  Ryan Prather Jr.          =  +4.39      351  |   +2.00  224 |   +2.39   67 |  +21.33  143 |  Iowa St.
  53  Braden Huff               =  +4.39      346  |   +2.43  131 |   +1.96  140 |  +12.44  520 |  Gonzaga
  54  Baba Oladotun             =  +4.39      239  |   +1.52  412 |   +2.86   23 |  +17.60  265 |  Maryland
  55  Stefan Vaaks              =  +4.38      284  |   +3.29   26 |   +1.08  577 |  +28.97   23 |  Illinois
  56  Eric Dailey Jr.           =  +4.38      309  |   +1.90  259 |   +2.48   55 |  +22.63  105 |  UCLA
  57  Jake Hall                 =  +4.37      359  |   +2.37  138 |   +2.00  131 |  +13.12  483 |  New Mexico
  58  Jordan Scott              =  +4.35      295  |   +1.88  265 |   +2.46   57 |  +16.86  289 |  Michigan St.
  59  Kevair Kennedy            =  +4.34      422  |   +3.20   33 |   +1.14  534 |  +16.40  309 |  Wake Forest
  60  John Mobley Jr.           =  +4.34      387  |   +3.29   27 |   +1.05  600 |  +12.48  518 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Chase Foster              =  +4.33      383  |   +2.82   67 |   +1.51  316 |  +17.65  263 |  Pittsburgh
  62  David Punch               =  +4.30      347  |   +2.77   73 |   +1.53  308 |  +23.52   88 |  Texas
  63  Ryan Moesch               =  +4.28      352  |   +2.26  167 |   +2.03  128 |  +20.91  154 |  Syracuse
  64  Samet Yigitoglu           =  +4.28      256  |   +1.70  333 |   +2.58   46 |  +27.98   31 |  Indiana
  65  Isaiah Johnson            =  +4.28      362  |   +2.10  199 |   +2.17  101 |  +21.61  134 |  Texas
  66  Damarion Dennis           =  +4.28      234  |   +1.36  500 |   +2.91   19 |  +28.23   28 |  Texas Tech
  67  Jeremy Fears Jr.          =  +4.25      352  |   +1.97  236 |   +2.27   82 |  +16.47  306 |  Michigan St.
  68  Sebastian Williams-Adams  =  +4.24      286  |   +2.51  112 |   +1.73  211 |  +30.22   19 |  Vanderbilt
  69  Sam Lewis                 =  +4.23      332  |   +1.91  255 |   +2.32   77 |  +23.24   92 |  Virginia
  70  Ace Glass III             =  +4.21      287  |   +2.36  139 |   +1.84  181 |  +30.24   18 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Adrien Stevens            =  +4.20      336  |   +2.46  126 |   +1.74  209 |  +20.88  156 |  Marquette
  72  Simon Majok               =  +4.20      195  |   +1.55  403 |   +2.64   42 |  +22.97   99 |  Nevada
  73  Amadou Seini              =  +4.19      168  |   +1.74  315 |   +2.44   60 |  +30.62   16 |  West Virginia
  74  Sananda Fru               =  +4.19      301  |   +0.50 1163 |   +3.69    6 |  +22.87  100 |  Marquette
  75  Jamichael Stillwell       =  +4.17      243  |   +1.32  522 |   +2.85   25 |  +24.14   75 |  Texas Tech
  76  Coen Carr                 =  +4.17      263  |   +1.95  249 |   +2.23   94 |  +19.59  194 |  Michigan St.
  77  Adonis Ratliff            =  +4.17      240  |   +2.58   99 |   +1.59  268 |  +24.53   67 |  Southern California
  78  Tyler Tejada              =  +4.17      317  |   +2.20  179 |   +1.96  139 |  +20.48  169 |  Cincinnati
  79  Braylon Mullins           =  +4.16      304  |   +3.12   40 |   +1.04  608 |  +19.60  191 |  UConn
  80  Cale Jacobsen             =  +4.12      326  |   +1.06  689 |   +3.06   15 |  +21.05  146 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Kashie Natt               =  +4.12      342  |   +2.81   69 |   +1.31  437 |  +18.32  236 |  Oklahoma St.
  82  Isaac Asuma               =  +4.12      357  |   +1.93  252 |   +2.19   99 |  +15.03  385 |  Minnesota
  83  Peter Bandelj             =  +4.12      287  |   +1.60  379 |   +2.52   51 |  +17.21  276 |  Nevada
  84  Matas Vokietaitis         =  +4.08      327  |   +1.41  475 |   +2.67   40 |  +24.44   71 |  Texas
  85  Moustapha Thiam           =  +4.07      230  |   +2.71   81 |   +1.36  399 |  +15.17  377 |  Michigan
  86  Miles Heide               =  +4.05      222  |   +1.34  514 |   +2.71   33 |  +22.29  116 |  Virginia Tech
  87  Thomas Haugh              =  +4.05      387  |   +3.47   18 |   +0.57  984 |  +13.92  426 |  Florida
  88  Jayden Ross               =  +4.04      321  |   +1.99  226 |   +2.04  125 |  +19.44  201 |  UConn
  89  Tae Simmons               =  +4.03      253  |   +3.15   38 |   +0.88  721 |  +18.37  234 |  San Diego St.
  90  Thomas Dowd               =  +4.02      270  |   +0.83  874 |   +3.19   13 |  +21.61  135 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Seydou Traore             =  +4.02      249  |   +2.62   95 |   +1.40  383 |  +23.05   97 |  West Virginia
  92  Elijah Perryman           =  +4.02      213  |   +2.69   87 |   +1.32  430 |  +25.32   55 |  Cincinnati
  93  Miles Sadler              =  +4.01      354  |   +2.92   56 |   +1.09  574 |  +20.00  181 |  West Virginia
  94  Chandler Bing             =  +4.00      297  |   +2.67   92 |   +1.33  427 |  +28.82   24 |  Vanderbilt
  95  Jacob Cofie               =  +4.00      288  |   +1.12  648 |   +2.89   21 |  +21.78  130 |  Southern California
  96  Mihailo Petrovic          =  +3.97      213  |   +0.99  745 |   +2.99   17 |  +18.22  240 |  Seton Hall
  97  Ivan Kharchenkov          =  +3.97      351  |   +2.63   94 |   +1.34  421 |  +16.21  323 |  Arizona
  98  Jacob Walker              =  +3.97      333  |   +2.26  168 |   +1.71  223 |  +18.41  232 |  Oklahoma St.
  99  Kael Combs                =  +3.96      225  |   +2.69   86 |   +1.26  463 |  +21.86  124 |  Iowa
 100  Cooper Koch               =  +3.96      305  |   +2.27  161 |   +1.69  228 |  +19.11  211 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Sadiq White Jr.           =  +3.95      285  |   +2.07  205 |   +1.88  166 |  +21.85  125 |  Syracuse
 102  Santiago Trouet           =  +3.94      254  |   +1.69  335 |   +2.25   87 |  +25.11   60 |  Ole Miss
 103  Bryce Lindsay             =  +3.93      312  |   +2.85   60 |   +1.08  586 |  +22.83  102 |  Indiana
 104  Layden Blocker            =  +3.91      334  |   +0.98  750 |   +2.93   18 |  +15.67  350 |  DePaul
 105  Martin Somerville         =  +3.90      264  |   +2.68   88 |   +1.21  491 |  +23.60   83 |  West Virginia
 106  Flory Bidunga             =  +3.87      375  |   +2.59   97 |   +1.27  459 |  +11.24  606 |  Louisville
 107  Brandon Bass Jr.          =  +3.86      222  |   +2.76   74 |   +1.10  569 |  +22.48  110 |  Florida St.
 108  Tyler Boston              =  +3.85      353  |   +0.30 1379 |   +3.55    8 |  +17.23  273 |  Seattle U
 109  Leon Bond III             =  +3.85      209  |   +1.06  686 |   +2.79   27 |  +24.69   65 |  Iowa St.
 110  Leroy Blyden Jr.          =  +3.84      320  |   +1.21  594 |   +2.63   43 |  +17.58  266 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Nojus Indrusaitis         =  +3.83      294  |   +3.01   48 |   +0.82  762 |  +14.44  407 |  California
 112  Kam Williams              =  +3.81      198  |   +1.14  634 |   +2.68   39 |  +16.82  290 |  Kentucky
 113  Mason Williams            =  +3.81      287  |   +2.13  191 |   +1.67  233 |  +18.51  229 |  Seattle U
 114  Robert Fields             =  +3.81      307  |   +2.50  116 |   +1.30  440 |  +20.73  160 |  Texas St.
 115  Tamin Lipsey              =  +3.78      354  |   -0.47 2159 |   +4.25    2 |  +20.38  170 |  Iowa St.
 116  Patrick Ngongba           =  +3.78      282  |   +0.95  775 |   +2.82   26 |  +18.00  252 |  Duke
 117  Jalen Shelley             =  +3.76      310  |   +2.75   76 |   +1.01  623 |  +19.65  188 |  Texas A&M
 118  Abdi Bashir Jr.           =  +3.76      292  |   +2.78   71 |   +0.98  656 |  +24.67   66 |  LSU
 119  Gavin Hightower           =  +3.74      235  |   -0.22 1926 |   +3.96    3 |  +17.68  260 |  Providence
 120  Hampton Sanders           =  +3.74      268  |   +2.96   54 |   +0.78  798 |  +16.30  319 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Keanu Dawes               =  +3.73      234  |   +2.00  223 |   +1.73  210 |  +20.83  158 |  Kansas
 122  Lovro Urbiha              =  +3.73      309  |   +2.26  162 |   +1.47  333 |  +20.95  150 |  George Washington
 123  Silas Demary Jr.          =  +3.70      338  |   +2.36  140 |   +1.34  419 |  +17.28  271 |  UConn
 124  Luka Bogavac              =  +3.70      183  |   +1.72  321 |   +1.98  135 |  +23.57   85 |  Oklahoma St.
 125  Brenen Lorient            =  +3.70      303  |   +2.53  106 |   +1.17  514 |  +20.89  155 |  West Virginia
 126  Zak Smrekar               =  +3.69      367  |   +2.33  148 |   +1.36  410 |  +15.39  370 |  Boston College
 127  Jackson Shelstad          =  +3.68      428  |   +1.22  588 |   +2.46   58 |  +10.21  694 |  Louisville
 128  Daniel Freitag            =  +3.68      355  |   +3.24   30 |   +0.44 1143 |  +20.06  180 |  Oregon St.
 129  Davi Remagen              =  +3.67      316  |   +2.52  107 |   +1.15  529 |   +9.36  758 |  UT Martin
 130  Joe Philon III            =  +3.67      222  |   +2.43  130 |   +1.24  476 |  +25.69   51 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Blake Ellwein             =  +3.66      109  |   +1.81  291 |   +1.86  176 |  +26.79   43 |  South Dakota St.
 132  Mo Dioubate               =  +3.66      298  |   +2.35  145 |   +1.31  436 |  +22.79  103 |  LSU
 133  Adam Olsen                =  +3.65      255  |   +1.46  444 |   +2.20   98 |  +20.93  151 |  Auburn
 134  JJ Mandaquit              =  +3.65      396  |   +1.70  332 |   +1.95  144 |  +15.36  371 |  Arizona
 135  Brandon Benjamin          =  +3.65      239  |   +1.59  386 |   +2.06  121 |  +21.21  144 |  Boston College
 136  Mike McNair, Jr.          =  +3.63      341  |   +2.27  158 |   +1.36  402 |  +11.30  601 |  Maryland
 137  Trey Kaufman-Renn         =  +3.62      289  |   +0.97  763 |   +2.65   41 |  +18.10  248 |  Kansas
 138  Pavle Nikolic             =  +3.62      190  |   +1.49  433 |   +2.14  108 |  +26.99   41 |  Murray St.
 139  Trevan Leonhardt          =  +3.62      206  |   +2.51  113 |   +1.11  560 |  +27.75   34 |  Nebraska
 140  Berke Buyuktuncel         =  +3.61      295  |   +2.46  125 |   +1.15  532 |  +27.58   36 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Nikola Kusturica          =  +3.60      321  |   +1.71  325 |   +1.89  160 |  +19.83  185 |  UCLA
 142  Jason Rivera-Torres       =  +3.60      294  |   +0.99  744 |   +2.61   45 |  +15.90  338 |  High Point
 143  Jalen Cox                 =  +3.59      163  |   +1.07  672 |   +2.52   52 |  +30.87   14 |  Southern California
 144  Omari Witherspoon         =  +3.57      297  |   +0.68  994 |   +2.89   20 |  +21.55  137 |  George Washington
 145  Tim Ibukunoluwa           =  +3.56      471  |   +2.39  133 |   +1.17  517 |  +10.06  708 |  Siena
 146  Aiden Sherrell            =  +3.55      349  |   +2.08  201 |   +1.47  331 |  +24.51   69 |  Indiana
 147  BJ Davis                  =  +3.55      361  |   +1.12  646 |   +2.43   62 |  +11.55  582 |  Creighton
 148  Baye Ndongo               =  +3.54      383  |   +2.26  165 |   +1.28  453 |  +15.48  366 |  Pittsburgh
 149  Trevin Jirak              =  +3.54      227  |   +2.70   83 |   +0.84  748 |  +22.23  117 |  Iowa
 150  Jayden Leverett           =  +3.54      111  |   +1.82  285 |   +1.72  217 |  +38.82    1 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Brayden Fagbemi           =  +3.53      140  |   +1.00  729 |   +2.53   49 |  +26.83   42 |  UC Davis
 152  Josh Hubbard              =  +3.52      384  |   +1.83  281 |   +1.68  230 |  +12.12  552 |  Mississippi St.
 153  Isaac Garrett             =  +3.51      302  |   +2.06  211 |   +1.45  351 |  +18.00  251 |  High Point
 154  Kur Teng                  =  +3.50      179  |   +2.67   91 |   +0.83  758 |  +23.31   91 |  Michigan St.
 155  Jackson McAndrew          =  +3.49      242  |   +3.21   32 |   +0.27 1336 |  +15.77  344 |  Creighton
 156  Mercy Miller              =  +3.48      337  |   +2.68   90 |   +0.81  775 |  +20.08  179 |  Houston
 157  Elijah Williams           =  +3.48      221  |   +2.47  123 |   +1.01  624 |  +20.56  167 |  Baylor
 158  Tyshawn Archie            =  +3.48      160  |   +1.54  408 |   +1.94  147 |  +32.78    8 |  Texas A&M
 159  Kellen Pickett            =  +3.47      310  |   +2.26  164 |   +1.20  501 |  +14.95  390 |  Wright St.
 160  Paul Djobet               =  +3.46      373  |   +1.96  240 |   +1.50  320 |  +18.51  228 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  David Iweze               =  +3.46      117  |   +2.34  147 |   +1.12  545 |  +32.36   10 |  Cincinnati
 162  Blake Barkley             =  +3.45      260  |   +2.01  218 |   +1.44  361 |  +16.13  325 |  Grand Canyon
 163  Keyshawn Hall             =  +3.45      414  |   +2.29  157 |   +1.15  524 |  +17.40  270 |  St. John's (NY)
 164  Vincent Iwuchukwu         =  +3.44      295  |   +3.55   17 |   -0.12 1787 |  +17.49  268 |  Georgetown
 165  Seth Trimble              =  +3.43      246  |   +2.33  149 |   +1.11  562 |  +11.21  609 |  Louisville
 166  Gavin Walsh               =  +3.42      340  |   +3.19   35 |   +0.22 1389 |  +13.54  455 |  UNCW
 167  Derek Dixon               =  +3.41      402  |   +1.61  370 |   +1.80  190 |  +14.93  391 |  Arizona
 168  Ilias Kamardine           =  +3.40      342  |   +1.19  604 |   +2.21   96 |  +20.61  161 |  Ole Miss
 169  Sam Alexis                =  +3.40      219  |   +2.81   68 |   +0.59  974 |  +24.52   68 |  Indiana
 170  Ben Hammond               =  +3.39      352  |   +1.95  247 |   +1.45  350 |  +16.94  286 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Trent Pierce              =  +3.39      293  |   +1.75  309 |   +1.64  248 |  +16.23  322 |  Missouri
 172  Damarius Owens            =  +3.39      208  |   +1.32  520 |   +2.06  120 |  +24.79   62 |  Marquette
 173  Toni Bryant               =  +3.38      309  |   +1.41  473 |   +1.97  137 |  +17.65  262 |  Missouri
 174  Chauncey Wiggins          =  +3.38      164  |   +2.18  181 |   +1.20  502 |  +15.67  349 |  Gonzaga
 175  Leonardo Marangon         =  +3.37      202  |   +1.48  435 |   +1.89  156 |  +15.86  342 |  Providence
 176  Na'jai Hines              =  +3.37      247  |   +2.55  104 |   +0.82  764 |  +19.97  182 |  UConn
 177  Latrell Allmond           =  +3.37      187  |   +1.65  354 |   +1.72  218 |  +23.66   79 |  Oklahoma St.
 178  Javan Buchanan            =  +3.36      241  |   +1.77  300 |   +1.58  275 |  +22.48  109 |  West Virginia
 179  Nick Dorn                 =  +3.35      255  |   +1.78  297 |   +1.57  280 |  +24.76   63 |  Miami (FL)
 180  Quentin Jones             =  +3.35      379  |   +2.85   61 |   +0.50 1073 |  +14.14  419 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Nikos Chitikoudis         =  +3.35      213  |   +0.97  764 |   +2.38   69 |  +17.83  256 |  Xavier
 182  Isaac Williams            =  +3.34      266  |   +1.46  443 |   +1.89  159 |  +18.22  242 |  Baylor
 183  Justin Ray                =  +3.33      348  |   +3.95    9 |   -0.62 2323 |  +15.94  336 |  Wake Forest
 184  Braedan Lue               =  +3.31      180  |   +1.24  577 |   +2.07  118 |  +18.71  221 |  Tennessee
 185  Alex Condon               =  +3.30      341  |   +2.00  221 |   +1.30  442 |  +13.83  434 |  Florida
 186  Junior County             =  +3.30      185  |   +1.79  296 |   +1.52  314 |  +21.36  142 |  UConn
 187  Somto Cyril               =  +3.30      267  |   +1.34  510 |   +1.95  143 |  +26.47   47 |  Miami (FL)
 188  Will Hornseth             =  +3.29      316  |   +2.57  100 |   +0.72  848 |  +26.19   48 |  Utah St.
 189  Armelo Boone              =  +3.28      281  |   +0.95  773 |   +2.33   75 |   +8.93  805 |  Western Ky.
 190  Ismaila Diagne            =  +3.28      291  |   +1.12  644 |   +2.15  106 |   +9.48  749 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Collin Chandler           =  +3.27      268  |   +3.56   16 |   -0.29 1944 |  +19.32  204 |  BYU
 192  John Blackwell            =  +3.27      339  |   +1.59  381 |   +1.68  232 |  +16.53  304 |  Duke
 193  Dante Allen               =  +3.27      372  |   +1.65  350 |   +1.62  255 |  +22.17  118 |  Miami (FL)
 194  Chance Gladden            =  +3.27      303  |   +3.25   29 |   +0.02 1640 |  +14.09  420 |  San Diego St.
 195  London Jemison            =  +3.26      216  |   +3.42   21 |   -0.16 1819 |  +14.98  388 |  Alabama
 196  Garwey Dual               =  +3.26      204  |   +2.00  222 |   +1.26  468 |  +17.22  274 |  Syracuse
 197  Preston Edmead            =  +3.25      397  |   +3.96    8 |   -0.71 2393 |  +14.04  422 |  NC State
 198  Layne Taylor              =  +3.25      434  |   +1.55  405 |   +1.69  227 |   +9.91  716 |  Arkansas St.
 199  Joel Foxwell              =  +3.24      375  |   +1.42  467 |   +1.82  189 |  +13.71  447 |  Arizona St.
 200  Corey Hadnot II           =  +3.23      209  |   +1.36  502 |   +1.87  169 |  +23.97   76 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Taj DeGourville           =  +3.23      209  |   +1.61  369 |   +1.61  256 |  +21.96  121 |  Nebraska
 202  MJ Collins                =  +3.23      328  |   +1.66  347 |   +1.57  283 |  +18.44  231 |  Cincinnati
 203  Christian Bliss           =  +3.22      263  |   +0.98  749 |   +2.24   89 |  +15.50  362 |  Stanford
 204  Dame Sarr                 =  +3.22      325  |   +1.26  567 |   +1.97  138 |  +17.22  275 |  Duke
 205  Abass Bodija              =  +3.22      262  |   +0.85  857 |   +2.37   70 |  +13.86  431 |  Fordham
 206  Dra Gibbs-Lawhorn         =  +3.21      296  |   +1.10  656 |   +2.11  111 |  +20.93  152 |  Texas Tech
 207  Mason Williams            =  +3.21      230  |   +2.37  137 |   +0.84  754 |  +15.68  348 |  Kentucky
 208  Christian Collins         =  +3.21      212  |   +1.67  344 |   +1.54  294 |  +20.58  162 |  Southern California
 209  Blake Harper              =  +3.20      310  |   +2.14  190 |   +1.06  590 |  +14.26  411 |  VCU
 210  Aidan Mahaney             =  +3.20      242  |   +1.97  237 |   +1.23  478 |  +18.41  233 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Chase McCarty             =  +3.18      198  |   +0.79  898 |   +2.39   68 |  +21.40  141 |  Houston
 212  Jaylen Crocker-Johnson    =  +3.18      345  |   +2.73   78 |   +0.44 1136 |  +12.77  505 |  Minnesota
 213  Michael Gray Jr.          =  +3.17      210  |   +0.60 1061 |   +2.58   47 |  +16.26  320 |  Wichita St.
 214  Semaj Stampley            =  +3.17      242  |   +2.99   51 |   +0.18 1427 |  +13.80  439 |  South Dakota St.
 215  Jason Schofield           =  +3.16      235  |   +2.50  118 |   +0.66  906 |  +14.17  417 |  Loyola Chicago
 216  Connor May                =  +3.15      161  |   +0.70  980 |   +2.46   59 |   +9.66  737 |  Yale
 217  Benjamin Bill             =  +3.15      302  |   +2.30  156 |   +0.86  738 |  +13.18  481 |  St. Bonaventure
 218  DJ Thomas                 =  +3.14      286  |   +0.39 1283 |   +2.76   29 |  +18.10  247 |  TCU
 219  Gustav Winther            =  +3.14      203  |   +2.08  202 |   +1.06  594 |  +10.34  687 |  Evansville
 220  Damon Wilkinson           =  +3.14      210  |   +1.25  569 |   +1.89  158 |  +22.52  108 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Brandon Lee               =  +3.12      318  |   +3.05   44 |   +0.07 1567 |  +12.26  535 |  James Madison
 222  Jamichael Davis           =  +3.12      226  |   +2.52  108 |   +0.60  959 |  +15.60  351 |  Rutgers
 223  Jalen Reece               =  +3.12      163  |   +1.41  477 |   +1.71  222 |  +26.62   45 |  Texas A&M
 224  Rodney Brown Jr.          =  +3.11      232  |   +0.96  771 |   +2.15  107 |  +16.38  311 |  Seton Hall
 225  Jalen Stokes              =  +3.09      305  |   +1.49  427 |   +1.59  270 |  +13.42  470 |  UC Davis
 226  Bryson Howard             =  +3.08      118  |   +1.45  446 |   +1.63  253 |  +28.09   30 |  Duke
 227  RJ Keene                  =  +3.08      161  |   +1.41  474 |   +1.67  237 |  +19.56  195 |  NC State
 228  Kyler Theophile           =  +3.08      247  |   +1.85  275 |   +1.23  482 |  +12.01  557 |  Kennesaw St.
 229  Tom Koppens               =  +3.07      245  |   +2.48  121 |   +0.59  967 |   +9.73  735 |  CSU Bakersfield
 230  Juke Harris               =  +3.07      294  |   +0.96  769 |   +2.10  112 |  +13.18  480 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Sonny Wilson              =  +3.06      438  |   +3.22   31 |   -0.16 1815 |  +10.68  655 |  South Fla.
 232  William Berg              =  +3.06      270  |   +1.53  410 |   +1.52  311 |  +14.96  389 |  Wichita St.
 233  Luke Wilson               =  +3.05      261  |   +1.63  365 |   +1.43  369 |  +20.13  176 |  Syracuse
 234  Solomon Callaghan         =  +3.05      333  |   +1.95  248 |   +1.11  558 |  +23.96   77 |  Utah St.
 235  Kimani Hamilton           =  +3.05      278  |   +1.61  372 |   +1.44  352 |  +13.86  430 |  Mississippi St.
 236  KJ Lewis                  =  +3.05      327  |   +1.20  598 |   +1.84  185 |  +18.57  225 |  Southern California
 237  Isaiah West               =  +3.05      254  |   +0.18 1497 |   +2.86   24 |  +10.40  683 |  Belmont
 238  Rodney Rice               =  +3.04      379  |   +1.51  418 |   +1.53  301 |  +15.96  333 |  Southern California
 239  Anthony Robinson II       =  +3.04      230  |   +1.85  274 |   +1.19  507 |  +20.34  171 |  Florida St.
 240  Efrem Johnson             =  +3.04      211  |   +2.16  183 |   +0.87  725 |  +18.87  217 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Isaac Carr                =  +3.03      285  |   +1.27  552 |   +1.76  202 |  +16.73  296 |  Wake Forest
 242  François Wibaut           =  +3.02      212  |   +1.60  376 |   +1.42  373 |  +14.22  414 |  Penn St.
 243  Luke Ertel                =  +3.02      223  |   +2.32  150 |   +0.70  874 |  +11.24  607 |  Purdue
 244  Aaron McGee               =  +3.01      322  |   +1.50  422 |   +1.51  317 |  +13.72  445 |  Arkansas St.
 245  Riley Allenspach          =  +3.00      161  |   +2.44  128 |   +0.56  992 |  +24.85   61 |  Cincinnati
 246  Isiah Harwell             =  +2.99      314  |   +2.67   93 |   +0.33 1260 |  +10.99  626 |  Gonzaga
 247  Kingston Tosi             =  +2.99      320  |   +1.86  272 |   +1.14  537 |  +23.93   78 |  Utah St.
 248  Chance Mallory            =  +2.98      314  |   +2.70   82 |   +0.28 1334 |  +20.34  172 |  Virginia
 249  Zymicah Wilkins           =  +2.98      196  |   +3.19   34 |   -0.21 1875 |  +19.72  187 |  NC State
 250  Tyler Betsey              =  +2.97      369  |   +1.82  284 |   +1.15  526 |  +15.49  365 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Joson Sanon               =  +2.97      270  |   +2.36  141 |   +0.61  951 |  +20.57  163 |  West Virginia
 252  Arafan Diane              =  +2.97      177  |   +1.13  641 |   +1.84  182 |  +25.18   57 |  Houston
 253  Ahmad Nowell              =  +2.97      229  |   +2.27  159 |   +0.70  871 |  +17.77  257 |  VCU
 254  Jaden Bailes              =  +2.95      233  |   +0.63 1035 |   +2.32   76 |  +18.60  224 |  Seattle U
 255  Thierry Darlan            =  +2.95      241  |   +3.30   25 |   -0.34 2008 |  +11.13  615 |  Santa Clara
 256  Juan Fernández            =  +2.95      320  |   +1.08  671 |   +1.87  168 |  +13.34  474 |  South Carolina
 257  Damari Wheeler-Thomas     =  +2.94      361  |   +2.56  101 |   +0.38 1201 |  +13.64  448 |  Boise St.
 258  Karson Templin            =  +2.94      279  |   +2.68   89 |   +0.26 1349 |  +24.71   64 |  Utah St.
 259  DJ Hall                   =  +2.93      361  |   +2.40  132 |   +0.53 1035 |  +17.20  277 |  Texas St.
 260  Delrecco Gillespie        =  +2.93      267  |   +1.13  638 |   +1.80  191 |  +18.94  215 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Tomislav Buljan           =  +2.92      285  |   +2.48  120 |   +0.44 1141 |  +11.95  560 |  Maryland
 262  Brian Carter Jr.          =  +2.92      291  |   +1.58  391 |   +1.34  417 |   +5.20 1107 |  William & Mary
 263  Chance Westry             =  +2.92      258  |   +1.21  592 |   +1.70  225 |  +15.04  383 |  Xavier
 264  Brooks Bahr               =  +2.91      182  |   +1.30  534 |   +1.61  258 |  +18.92  216 |  BYU
 265  Jack Stanton              =  +2.91      269  |   +2.16  185 |   +0.75  821 |   +7.38  921 |  Princeton
 266  Nasir Meyer               =  +2.90      336  |   +1.36  497 |   +1.54  295 |  +14.24  413 |  Wyoming
 267  Jonathan Powell           =  +2.90      469  |   +1.05  692 |   +1.85  180 |  +13.48  464 |  Pittsburgh
 268  Nolan Adekunle            =  +2.90      268  |   +1.87  268 |   +1.03  612 |  +22.60  106 |  Virginia
 269  Armoni Zeigler            =  +2.89      376  |   +1.26  565 |   +1.63  252 |  +13.51  460 |  Boston College
 270  Jasper Johnson            =  +2.88      159  |   +1.01  727 |   +1.88  167 |  +15.71  347 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Jarin Stevenson           =  +2.88      333  |   +1.61  371 |   +1.27  462 |   +6.81  961 |  North Carolina
 272  Kenny Noland              =  +2.87      145  |   +0.81  888 |   +2.06  122 |  +17.70  258 |  Michigan
 273  Caden Hinker              =  +2.86      256  |   +2.85   62 |   +0.01 1645 |  +12.82  501 |  Lamar University
 274  Brock Harding             =  +2.86      403  |   +2.31  153 |   +0.55 1009 |  +14.64  399 |  TCU
 275  Derrion Reid              =  +2.86      325  |   +1.09  665 |   +1.77  199 |  +14.60  402 |  Oklahoma
 276  Nick Janowski             =  +2.85      399  |   +1.30  537 |   +1.55  286 |  +14.63  401 |  Davidson
 277  DeWayne Brown II          =  +2.85      322  |   +0.68  992 |   +2.16  104 |  +11.20  610 |  Tennessee
 278  Dylan Mingo               =  +2.83      263  |   +0.93  789 |   +1.90  155 |  +16.73  294 |  Baylor
 279  Miro Little               =  +2.82      223  |   +1.19  605 |   +1.63  254 |  +18.48  230 |  UC Santa Barbara
 280  Kayden Mingo              =  +2.81      323  |   +1.77  305 |   +1.04  605 |  +13.62  451 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Luke Almodovar            =  +2.81      293  |   +2.44  129 |   +0.38 1204 |   +4.63 1151 |  Memphis
 282  Dillon Battie             =  +2.80      287  |   +2.50  117 |   +0.30 1299 |  +13.98  423 |  Wichita St.
 283  Kahmare Holmes            =  +2.79      209  |   +1.92  253 |   +0.87  726 |  +18.19  244 |  DePaul
 284  Kellen Thames             =  +2.79      281  |   +1.01  723 |   +1.78  195 |  +17.06  281 |  Saint Louis
 285  Jayden Reid               =  +2.79      422  |   +1.43  462 |   +1.36  407 |   +4.72 1139 |  Memphis
 286  Eduardo Klafke            =  +2.79      401  |   +2.51  114 |   +0.28 1330 |  +12.30  531 |  Butler
 287  Jahari Long               =  +2.78      318  |   +1.24  581 |   +1.54  292 |  +14.09  421 |  Wichita St.
 288  Legend Smiley             =  +2.78      347  |   +3.02   47 |   -0.24 1900 |  +19.09  212 |  Oregon St.
 289  Eemeli Yalaho             =  +2.77      177  |   +2.88   57 |   -0.11 1771 |  +19.45  200 |  NC State
 290  Andrija Jelavic           =  +2.77      288  |   +1.65  353 |   +1.12  546 |  +12.18  545 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Mark Morano               =  +2.76      251  |   +1.39  485 |   +1.37  393 |  +23.54   86 |  Syracuse
 292  Luigi Suigo               =  +2.75      259  |   +0.76  932 |   +2.00  132 |  +11.72  576 |  Villanova
 293  Aaron Bradshaw            =  +2.75      227  |   +1.08  669 |   +1.67  234 |   +8.80  816 |  Tennessee St.
 294  Jakai Newton              =  +2.75      331  |   +0.58 1080 |   +2.17  102 |   +6.16 1015 |  UMass Lowell
 295  Latrell Davis             =  +2.74      325  |   +2.25  171 |   +0.50 1072 |  +12.14  548 |  San Diego St.
 296  Divine Ugochukwu          =  +2.74      258  |   +0.71  969 |   +2.04  126 |  +22.29  115 |  LSU
 297  Acaden Lewis              =  +2.74      426  |   +1.46  439 |   +1.28  455 |  +22.00  120 |  Miami (FL)
 298  Antwone Woolfolk          =  +2.74      252  |   +0.82  885 |   +1.93  149 |  +12.36  525 |  Miami (OH)
 299  Tahj Staveskie            =  +2.74      251  |   +0.67 1005 |   +2.08  117 |  +12.90  497 |  Akron
 300  Darin Smith, Jr.          =  +2.74      206  |   +2.51  115 |   +0.23 1380 |  +16.02  331 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Ryder Frost               =  +2.72      186  |   +1.07  678 |   +1.65  243 |  +23.44   90 |  George Washington
 302  Malik Presley             =  +2.72      150  |   +1.20  600 |   +1.52  310 |  +23.24   93 |  George Mason
 303  Markus Burton             =  +2.72      332  |   +1.96  239 |   +0.75  818 |  +21.71  132 |  Indiana
 304  Trent Perry               =  +2.71      309  |   +0.64 1025 |   +2.07  119 |  +19.63  190 |  UCLA
 305  George Kimble III         =  +2.70      198  |   +1.44  458 |   +1.26  464 |  +19.26  205 |  Auburn
 306  Jaxon Kohler              =  +2.70      311  |   +2.21  177 |   +0.50 1074 |  +16.60  302 |  BYU
 307  Jordan Butler             =  +2.70      174  |   +1.64  361 |   +1.06  593 |  +16.97  285 |  Furman
 308  Bruce Branch III          =  +2.70      379  |   -0.07 1764 |   +2.77   28 |  +15.55  355 |  BYU
 309  Taylen Kinney             =  +2.69      300  |   +1.67  343 |   +1.02  617 |  +15.51  361 |  Kansas
 310  Anthony Brown Jr          =  +2.68      202  |   +1.02  713 |   +1.66  240 |  +26.69   44 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Amarri Monroe             =  +2.67      270  |   +2.23  175 |   +0.44 1137 |  +18.95  214 |  Syracuse
 312  Myles Colvin              =  +2.67      217  |   +1.04  700 |   +1.64  250 |  +19.06  213 |  Cincinnati
 313  Garrett Sundra            =  +2.67      300  |   +1.49  430 |   +1.18  510 |  +11.75  575 |  James Madison
 314  Cam Hutson                =  +2.67      202  |   +2.22  176 |   +0.45 1132 |  +20.24  174 |  Saint Louis
 315  Rowan Brumbaugh           =  +2.66      257  |   +0.88  838 |   +1.78  194 |  +13.84  432 |  SMU
 316  Dimp Pernell              =  +2.66      311  |   +0.43 1245 |   +2.23   93 |  +19.55  196 |  Texas St.
 317  Skyy Clark                =  +2.65      393  |   +2.24  172 |   +0.41 1167 |  +18.68  222 |  LSU
 318  Vangelis Zougris          =  +2.65      374  |   +2.76   75 |   -0.11 1777 |  +10.61  661 |  Saint Mary's (CA)
 319  Tristan Reed              =  +2.64      222  |   +1.35  507 |   +1.29  448 |  +13.74  444 |  Mississippi St.
 320  Xaivian Lee               =  +2.64      274  |   -0.10 1806 |   +2.74   31 |  +11.53  583 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Ben Roseborough           =  +2.63      297  |   +1.86  270 |   +0.77  800 |  +10.24  693 |  Towson
 322  Churchill Abass           =  +2.63      182  |   +2.10  198 |   +0.53 1034 |  +10.74  647 |  UCF
 323  Isaiah Denis              =  +2.63      115  |   +1.30  539 |   +1.33  426 |  +19.13  208 |  North Carolina
 324  Petar Majstorovic         =  +2.62      328  |   +1.84  278 |   +0.79  791 |   +8.79  817 |  Pepperdine
 325  Alex Samodurov            =  +2.62      128  |   +1.08  670 |   +1.54  291 |  +17.26  272 |  North Carolina
 326  Tate Sage                 =  +2.62      239  |   +1.19  606 |   +1.43  368 |  +18.19  245 |  Iowa
 327  Sharron Young             =  +2.62      318  |   +0.74  949 |   +1.88  165 |   +5.85 1048 |  Western Ky.
 328  T.O. Barrett              =  +2.61      166  |   +0.34 1324 |   +2.27   83 |  +28.74   25 |  Vanderbilt
 329  Jordan Ross               =  +2.60      283  |   +2.07  203 |   +0.53 1029 |  +11.35  599 |  California
 330  Patton Pinkins            =  +2.60      299  |   +0.76  928 |   +1.84  184 |  +20.84  157 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Rylan Griffen             =  +2.60      291  |   +0.16 1523 |   +2.44   61 |  +15.12  379 |  Texas A&M
 332  Elijah Crawford           =  +2.59      326  |   +1.42  470 |   +1.17  513 |  +11.03  623 |  Villanova
 333  Pop Isaacs                =  +2.59      325  |   +1.42  466 |   +1.17  518 |  +13.84  433 |  Oklahoma
 334  Christian Brown           =  +2.59       94  |   +1.15  627 |   +1.44  358 |  +33.35    6 |  Ole Miss
 335  Roko Prkačin              =  +2.58      330  |   +2.49  119 |   +0.09 1540 |   +9.91  718 |  Penn St.
 336  Davion Thompson           =  +2.58      337  |   +2.13  192 |   +0.45 1126 |  +13.14  482 |  Arkansas
 337  Xavion Staton             =  +2.57      310  |   +2.47  122 |   +0.10 1529 |  +20.10  178 |  Oregon St.
 338  Marcus Scurry             =  +2.56      200  |   +1.87  267 |   +0.70  875 |  +11.56  581 |  SFA
 339  Felix Kossaras            =  +2.55      275  |   +1.09  662 |   +1.46  337 |  +20.49  168 |  George Washington
 340  Boden Kapke               =  +2.55      239  |   +2.06  209 |   +0.49 1083 |  +20.56  166 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Trent Lincoln             =  +2.54      158  |   +0.68  996 |   +1.86  173 |  +23.54   87 |  TCU
 342  Tyler Johnson             =  +2.54      269  |   +0.77  915 |   +1.77  200 |  +15.33  373 |  Virginia Tech
 343  Mading Kuany              =  +2.54      120  |   +0.94  787 |   +1.60  264 |  +21.51  138 |  Georgia
 344  Bangot Dak                =  +2.54      186  |   +1.50  420 |   +1.03  611 |  +27.70   35 |  Vanderbilt
 345  Jerrell Colbert           =  +2.53      153  |   +0.95  778 |   +1.58  274 |  +16.79  293 |  McNeese
 346  Blue Cain                 =  +2.53      369  |   +1.35  508 |   +1.18  509 |  +11.61  579 |  Georgia
 347  Daniel Culberson          =  +2.53      133  |   +0.91  809 |   +1.61  257 |  +12.68  510 |  CSUN
 348  Jakub Nečas               =  +2.52      289  |   +0.99  739 |   +1.53  298 |  +15.55  356 |  South Carolina
 349  Kyle Jorgensen            =  +2.52      353  |   +1.29  542 |   +1.23  479 |   +6.07 1021 |  Colorado St.
 350  Rihards Vavers            =  +2.51      352  |   +1.64  359 |   +0.87  723 |   +5.53 1075 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Fredrick King             =  +2.51      151  |   +2.03  216 |   +0.48 1093 |  +13.24  476 |  Creighton
 352  Donovan Atwell            =  +2.51      240  |   -0.03 1730 |   +2.54   48 |  +17.65  264 |  Texas Tech
 353  Keitenn Bristow           =  +2.51      147  |   +0.96  768 |   +1.55  290 |  +16.90  287 |  Alabama
 354  Michael Cooper            =  +2.50      293  |   +1.89  261 |   +0.61  954 |   +9.82  727 |  California
 355  Gavin Ward                =  +2.50      267  |   +1.64  357 |   +0.86  737 |   +4.51 1165 |  William & Mary
 356  Keyshuan Tillery          =  +2.48      386  |   +1.84  279 |   +0.65  919 |   +9.78  730 |  Charlotte
 357  Jacob Bannarbie           =  +2.48      263  |   +1.22  587 |   +1.26  465 |  +10.61  662 |  Providence
 358  Josiah Lake II            =  +2.48      389  |   +2.14  187 |   +0.34 1249 |  +18.03  249 |  Oregon St.
 359  Ethan Roberts             =  +2.48      310  |   +0.95  776 |   +1.53  303 |  +14.75  395 |  Notre Dame
 360  Josiah Moseley            =  +2.48      168  |   -0.39 2092 |   +2.87   22 |  +25.86   49 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Fred Payne                =  +2.46      309  |   +3.00   50 |   -0.53 2218 |   +9.13  784 |  Oregon
 362  Parker Gerrits            =  +2.45      281  |   +0.88  839 |   +1.58  277 |  +14.99  387 |  Wyoming
 363  Warren Keel               =  +2.45      277  |   +2.07  207 |   +0.38 1198 |   -0.18 1595 |  Radford
 364  Elijah Fisher             =  +2.45      311  |   +1.33  516 |   +1.11  549 |  +12.13  551 |  Seton Hall
 365  Kyan Evans                =  +2.45      367  |   +1.47  436 |   +0.98  654 |  +10.97  629 |  Minnesota
 366  Chase Thompson            =  +2.45      348  |   +0.14 1539 |   +2.30   79 |   +5.54 1074 |  Clemson
 367  Nikola Dzepina            =  +2.45      355  |   +1.44  460 |   +1.01  629 |   +6.13 1017 |  Washington
 368  Tru Washington            =  +2.44      369  |   +0.75  938 |   +1.69  226 |  +11.05  621 |  Xavier
 369  Nolan Minessale           =  +2.44      230  |   +0.34 1322 |   +2.10  114 |  +20.33  173 |  Marquette
 370  Kolby King                =  +2.44      203  |   +1.62  366 |   +0.82  770 |  +18.31  237 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Oziyah Sellers            =  +2.43      395  |   +0.71  967 |   +1.72  214 |  +11.90  562 |  SMU
 372  Rubén Prey                =  +2.43      355  |   +0.72  959 |   +1.71  224 |  +15.87  340 |  St. John's (NY)
 373  Justin Begg               =  +2.42      293  |   +1.44  461 |   +0.98  648 |   +1.99 1395 |  Sam Houston
 374  Lateef Patrick Jr         =  +2.42      306  |   +3.05   45 |   -0.63 2335 |  +11.29  602 |  Fordham
 375  Drew Fielder              =  +2.42      274  |   +2.46  124 |   -0.04 1708 |   +7.24  936 |  Alabama
 376  Corey Stephenson          =  +2.41      321  |   +0.78  912 |   +1.63  251 |  +19.13  209 |  Ole Miss
 377  Evan Ipsaro               =  +2.41      295  |   +1.38  489 |   +1.03  614 |  +10.44  675 |  Miami (OH)
 378  Kristian Payne            =  +2.40      123  |   +0.85  863 |   +1.55  288 |  +14.27  410 |  CSU Bakersfield
 379  Ben Kopetzki              =  +2.40      308  |   +1.27  560 |   +1.13  538 |   +5.20 1106 |  App State
 380  Kalek House               =  +2.39      243  |   +1.11  649 |   +1.28  454 |  +12.19  544 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Jaden Toombs              =  +2.39      328  |   +2.07  204 |   +0.32 1276 |  +13.75  443 |  SMU
 382  Carmelo Pacheco           =  +2.39      258  |   +3.12   42 |   -0.73 2418 |   +7.92  878 |  UCF
 383  Colin Porter              =  +2.38      137  |   +1.35  506 |   +1.03  615 |  +21.76  131 |  Marquette
 384  Jake Fiegen               =  +2.38      347  |   +0.21 1464 |   +2.17  103 |  +10.60  665 |  Villanova
 385  Rakim Chaney              =  +2.37      344  |   +0.54 1123 |   +1.84  187 |   +7.42  917 |  Valparaiso
 386  Shaun Arnold              =  +2.37      221  |   +0.93  796 |   +1.44  356 |  +12.30  533 |  Tennessee Tech
 387  Cameron Williams          =  +2.37      115  |   +1.37  493 |   +1.00  638 |  +27.94   32 |  Duke
 388  Torey Alston              =  +2.36      252  |   +2.81   70 |   -0.45 2127 |  +15.06  382 |  VCU
 389  Tahaad Pettiford          =  +2.36      255  |   +1.91  254 |   +0.45 1128 |  +16.55  303 |  Auburn
 390  Mackenzie Mgbako          =  +2.36      333  |   +1.26  561 |   +1.10  564 |  +16.65  299 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Sebastian Wilkins         =  +2.35      199  |   +0.61 1046 |   +1.73  212 |  +17.09  280 |  Duke
 392  Dior Johnson              =  +2.35      427  |   +2.00  220 |   +0.34 1245 |   +5.47 1083 |  UCF
 393  Billy Richmond III        =  +2.34      375  |   +1.44  457 |   +0.90  704 |  +11.85  568 |  Arkansas
 394  Ty Owens                  =  +2.34      285  |   +1.56  400 |   +0.78  797 |   +9.77  732 |  Tennessee Tech
 395  Braden East               =  +2.33      132  |   +1.12  643 |   +1.21  496 |  +25.43   54 |  Houston
 396  Malachi Moreno            =  +2.33      312  |   +2.83   64 |   -0.50 2183 |   +9.76  733 |  Kentucky
 397  Kamrin Oriol              =  +2.32      162  |   +1.74  314 |   +0.58  977 |  +15.49  363 |  Akron
 398  Austin Herro              =  +2.32      250  |   +1.81  287 |   +0.51 1055 |   +9.19  781 |  St. Thomas (MN)
 399  Jalen Haynes              =  +2.32      358  |   +1.95  244 |   +0.37 1210 |   +9.33  761 |  Southern Ill.
 400  Dylan Grant               =  +2.32      235  |   +0.57 1087 |   +1.75  206 |  +13.81  437 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Dominick Stewart          =  +2.32      362  |   +1.31  530 |   +1.01  625 |   +7.34  928 |  Richmond
 402  Jan Vide                  =  +2.32      116  |   +0.53 1127 |   +1.79  193 |  +25.52   52 |  Virginia
 403  Jordan Burks              =  +2.32      268  |   +2.38  135 |   -0.07 1722 |  +15.53  359 |  Oklahoma St.
 404  Khadim Mboup              =  +2.31      234  |   +0.60 1062 |   +1.72  219 |  +16.00  332 |  BYU
 405  Jacob Patrick             =  +2.31      101  |   +1.38  490 |   +0.93  681 |  +23.47   89 |  SMU
 406  Jacobe Coleman            =  +2.31      336  |   +0.45 1223 |   +1.87  171 |   +1.13 1469 |  Sam Houston
 407  Willie Burnett III        =  +2.31       94  |   +0.93  798 |   +1.38  390 |  +25.12   59 |  Mississippi St.
 408  Jeremiah Wilkinson        =  +2.31      220  |   +0.78  910 |   +1.53  304 |  +18.30  238 |  Arkansas
 409  Jake Ensminger            =  +2.31      348  |   +0.66 1012 |   +1.65  242 |   +8.70  822 |  Santa Clara
 410  Terry Copeland Jr.        =  +2.31      169  |   -0.04 1738 |   +2.35   72 |  +16.81  292 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Amari Evans               =  +2.31      208  |   +1.79  295 |   +0.52 1047 |  +25.29   56 |  Texas
 412  Rueben Chinyelu           =  +2.30      293  |   +3.05   46 |   -0.74 2429 |  +13.51  461 |  Florida
 413  Robert Miller III         =  +2.30      198  |   +1.36  505 |   +0.94  675 |  +22.84  101 |  Miami (FL)
 414  Chris Howell              =  +2.30      222  |   +1.58  392 |   +0.72  842 |  +12.24  537 |  New Mexico
 415  Ofri Naveh                =  +2.29      300  |   +1.50  425 |   +0.80  782 |   +4.23 1195 |  Middle Tenn.
 416  James Scott               =  +2.29      318  |   +1.71  329 |   +0.58  980 |  +12.08  553 |  Georgia
 417  Bubz Alvarez              =  +2.28      244  |   +1.29  540 |   +0.99  642 |  +12.30  532 |  Houston Christian
 418  Drew Cooper               =  +2.28      154  |   +1.09  661 |   +1.19  506 |   +2.31 1370 |  Southeast Mo. St.
 419  Jonah Butler              =  +2.28      154  |   +1.49  428 |   +0.79  788 |  +16.36  313 |  Stony Brook
 420  Martin Carrere            =  +2.28      119  |   +1.27  551 |   +1.01  628 |  +28.16   29 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Azavier Robinson          =  +2.28      193  |   +2.51  110 |   -0.23 1890 |  +21.83  127 |  UCLA
 422  Juslin Bodo Bodo          =  +2.26      165  |   +1.54  407 |   +0.72  844 |  +19.60  192 |  Baylor
 423  Jayden Thomas             =  +2.26      178  |   +0.90  816 |   +1.36  405 |   +6.02 1027 |  North Dakota
 424  ZZ Clark                  =  +2.26      226  |   +1.44  459 |   +0.82  769 |   +5.28 1097 |  William & Mary
 425  Lefteris Liotopoulos      =  +2.26      202  |   +0.89  824 |   +1.37  396 |  +18.00  250 |  St. John's (NY)
 426  Jaxon Johnson             =  +2.25      181  |   +1.01  725 |   +1.24  473 |   +9.83  726 |  Utah
 427  Dillan Shaw               =  +2.25      380  |   +1.46  441 |   +0.79  789 |  +11.99  558 |  Arizona St.
 428  Cade Phillips             =  +2.25      143  |   +0.80  896 |   +1.45  348 |  +30.08   20 |  Texas A&M
 429  Chris Davis Jr            =  +2.25      384  |   +1.74  316 |   +0.50 1063 |  +10.08  705 |  South Fla.
 430  Logan Carey               =  +2.24      205  |   +0.99  746 |   +1.25  470 |  +15.04  384 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Avantae Parker            =  +2.24      343  |   +1.07  682 |   +1.17  515 |   +2.48 1357 |  Queens (NC)
 432  Josh Gatete               =  +2.24      216  |   +1.59  388 |   +0.65  916 |   +9.49  748 |  Air Force
 433  Jean Aranguren            =  +2.23      300  |   +1.99  227 |   +0.24 1373 |  +18.33  235 |  George Washington
 434  Tylik Weeks               =  +2.23      376  |   +1.07  674 |   +1.16  521 |   +4.14 1205 |  Memphis
 435  Christian Gurdak          =  +2.23      253  |   +2.14  189 |   +0.09 1538 |  +11.68  577 |  Rutgers
 436  Caleb Williams            =  +2.23      255  |   +1.68  339 |   +0.55 1008 |  +15.41  369 |  Georgetown
 437  Jaden Matingou            =  +2.23      190  |   +0.38 1289 |   +1.85  178 |  +10.75  646 |  Hawaii
 438  Gallagher Placide         =  +2.22      271  |   +1.32  526 |   +0.91  699 |  +16.60  301 |  Wake Forest
 439  Deron Rippey Jr.          =  +2.22      142  |   +0.35 1315 |   +1.87  172 |  +21.44  139 |  Duke
 440  Kanon Catchings           =  +2.22      337  |   +1.14  632 |   +1.08  583 |  +10.93  633 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Wes Enis                  =  +2.22      387  |   +1.57  397 |   +0.65  913 |   +8.81  815 |  Creighton
 442  Antwane Daniels           =  +2.22      148  |   +0.13 1548 |   +2.09  115 |  +13.21  479 |  Kennesaw St.
 443  Tyler Perkins             =  +2.21      355  |   +0.11 1570 |   +2.10  113 |   +9.24  776 |  Villanova
 444  Patrick Wessler           =  +2.21      341  |   +1.66  346 |   +0.54 1016 |  +11.11  617 |  UNCW
 445  Luke Moore                =  +2.21      265  |   +0.79  906 |   +1.42  375 |   +0.57 1527 |  Central Ark.
 446  Alvaro Folgueiras         =  +2.20      333  |   +1.75  310 |   +0.45 1125 |   +9.61  740 |  Louisville
 447  Andrija Grbovic           =  +2.20      145  |   +0.84  864 |   +1.35  414 |  +19.52  197 |  Oklahoma St.
 448  Jaden Henley              =  +2.20      350  |   +0.12 1553 |   +2.08  116 |  +10.48  672 |  Grand Canyon
 449  Kaspar Sepp               =  +2.20      221  |   +1.35  509 |   +0.85  743 |   +8.85  810 |  Cornell
 450  Kalu Anya                 =  +2.19      160  |   +0.60 1060 |   +1.59  269 |  +22.29  114 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Khaden Bennett            =  +2.18      321  |   +1.77  302 |   +0.41 1166 |  +13.10  486 |  Wyoming
 452  Sebastian Rancik          =  +2.17      380  |   +2.24  173 |   -0.06 1717 |  +14.69  398 |  Florida St.
 453  Derwin Hodge              =  +2.17      200  |   +0.52 1137 |   +1.65  244 |   +2.81 1326 |  South Carolina St.
 454  Jordan Watford            =  +2.17      421  |   +2.34  146 |   -0.17 1828 |   +1.30 1450 |  Queens (NC)
 455  Jordan Pope               =  +2.17      329  |   +1.78  298 |   +0.39 1189 |  +15.60  353 |  Texas A&M
 456  Baraka Okojie             =  +2.17      336  |   -0.01 1711 |   +2.17  100 |  +14.39  409 |  George Mason
 457  Colben Landrew            =  +2.17      325  |   +1.16  618 |   +1.00  632 |  +13.88  428 |  UConn
 458  Tavari Johnson            =  +2.16      335  |   +2.12  195 |   +0.05 1609 |   +5.55 1071 |  Col. of Charleston
 459  Efe Demirel               =  +2.16      297  |   +0.87  847 |   +1.29  447 |  +10.60  664 |  Grand Canyon
 460  Mantas Juzenas            =  +2.16      458  |   +2.11  197 |   +0.05 1602 |   +8.91  806 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  B.J. Edwards              =  +2.16      331  |   +1.42  465 |   +0.73  832 |  +12.31  530 |  Oklahoma
 462  Ted Neal                  =  +2.16      178  |   +0.90  818 |   +1.26  466 |   +9.26  773 |  App State
 463  Gabriel Pozzato           =  +2.15      212  |   +1.61  373 |   +0.55 1013 |  +16.35  314 |  Xavier
 464  Micah Robinson            =  +2.15      397  |   +2.12  193 |   +0.03 1626 |  +13.46  467 |  TCU
 465  Fedor Zugic               =  +2.14      235  |   +0.59 1068 |   +1.55  287 |  +11.24  608 |  Santa Clara
 466  Christian Hammond         =  +2.14      300  |   +2.10  200 |   +0.04 1611 |  +13.54  456 |  NC State
 467  Arminas Vilkas            =  +2.14      246  |   +1.38  486 |   +0.75  820 |   +7.38  922 |  UT Martin
 468  Elyjah Freeman            =  +2.13      302  |   +1.28  546 |   +0.85  741 |  +20.57  165 |  Texas
 469  Caleb Williams            =  +2.13      194  |   +1.97  235 |   +0.15 1455 |  +16.12  326 |  Auburn
 470  Shon Abaev                =  +2.13      191  |   +0.92  803 |   +1.21  497 |  +21.84  126 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Josh Scovens              =  +2.13      418  |   +1.01  722 |   +1.11  553 |  +13.21  478 |  Davidson
 472  Matas Deniusas            =  +2.12      265  |   +1.07  673 |   +1.04  606 |  +14.74  396 |  Rhode Island
 473  Malique Ewin              =  +2.11      249  |   +2.23  174 |   -0.13 1794 |   +9.26  771 |  Oregon
 474  Austin Rapp               =  +2.10      224  |   +1.26  562 |   +0.84  750 |   +9.02  797 |  Wisconsin
 475  Jaylen Lawal              =  +2.10      298  |   +0.51 1150 |   +1.59  267 |  +10.85  637 |  Tulsa
 476  Max Weisbrod              =  +2.10      367  |   +3.62   14 |   -1.52 2972 |   +6.69  967 |  NIU
 477  Terrence Hill Jr.         =  +2.10      306  |   +0.05 1642 |   +2.05  123 |  +10.61  663 |  Tennessee
 478  ROBBIE.AVILA              =  +2.10      159  |   +1.50  426 |   +0.60  958 |  +16.09  329 |  TCU
 479  Darrion Williams          =  +2.10      254  |   +1.34  512 |   +0.75  815 |  +16.37  312 |  Texas Tech
 480  Peyton Law                =  +2.09      223  |   +0.55 1109 |   +1.54  293 |   +6.10 1019 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Anthony Felesi            =  +2.08      322  |   -0.15 1842 |   +2.23   95 |  +15.02  386 |  Oklahoma St.
 482  Trey Parker               =  +2.08      257  |   +0.22 1457 |   +1.86  175 |  +12.44  519 |  Seton Hall
 483  Jahnathan Lamothe         =  +2.07      262  |   +0.21 1470 |   +1.86  174 |  +10.87  636 |  UNCW
 484  Emmanuel Manyuon          =  +2.07      338  |   -0.17 1875 |   +2.24   90 |   +8.40  839 |  Marshall
 485  Kamai Samuels             =  +2.07      266  |   +2.70   85 |   -0.63 2333 |  +10.05  709 |  Tennessee Tech
 486  Drayton Jones             =  +2.07      314  |   +1.53  411 |   +0.53 1028 |  +12.06  554 |  Butler
 487  DeMarcus Surratt          =  +2.06      245  |   +1.90  257 |   +0.16 1448 |   +1.22 1461 |  Bellarmine
 488  Denzel Aberdeen           =  +2.06      339  |   +2.26  163 |   -0.20 1863 |  +11.31  600 |  Florida
 489  Ayden Evans               =  +2.06      251  |   +0.31 1361 |   +1.75  207 |   +1.10 1473 |  Maine
 490  Zvonimir Ivisic           =  +2.06      126  |   +0.46 1197 |   +1.59  266 |  +27.48   37 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Samis Calderon            =  +2.05      298  |   +0.12 1556 |   +1.94  145 |  +11.82  570 |  Butler
 492  Caleb Embeya              =  +2.05      211  |   +1.57  396 |   +0.49 1084 |  +10.44  677 |  Towson
 493  Cole Franklin             =  +2.05      232  |   +1.15  626 |   +0.90  702 |   +7.46  915 |  North Texas
 494  Karim Rtail               =  +2.05      210  |   +3.18   36 |   -1.13 2734 |   +5.49 1081 |  Campbell
 495  Blake Buchanan            =  +2.05      250  |   -0.32 2034 |   +2.37   71 |  +19.83  184 |  Iowa St.
 496  Curtis Givens III         =  +2.04      151  |   +0.53 1131 |   +1.52  315 |  +14.21  415 |  Ohio St.
 497  Hudson Greer              =  +2.04      226  |   +0.03 1663 |   +2.01  129 |  +10.62  660 |  Creighton
 498  Josh Pascarelli           =  +2.04      398  |   +0.64 1028 |   +1.40  382 |   +3.38 1279 |  Colorado St.
 499  Aginaldo Neto             =  +2.04      383  |   +1.17  615 |   +0.87  722 |  +11.38  594 |  Boise St.
 500  Aden Holloway             =  +2.04      316  |   +1.71  328 |   +0.33 1257 |   +4.12 1209 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Enel St. Bernard          =  +2.04      289  |   +0.99  741 |   +1.05  603 |   +1.46 1433 |  Sam Houston
 502  Kevin Overton             =  +2.04      229  |   -0.20 1911 |   +2.24   91 |  +17.46  269 |  Auburn
 503  CJ Shaw                   =  +2.02      246  |   +0.60 1065 |   +1.42  370 |  +15.94  335 |  UC Santa Barbara
 504  Chris Loofe               =  +2.02      265  |   +0.82  886 |   +1.20  500 |  +12.36  524 |  Tulsa
 505  Louie Semona              =  +2.02      159  |   +1.31  527 |   +0.70  862 |  +11.43  591 |  Illinois St.
 506  Alex Zakheim              =  +2.01      163  |   +1.24  576 |   +0.78  799 |  +11.36  596 |  Boston U.
 507  Zoom Diallo               =  +2.01      314  |   +0.62 1041 |   +1.39  386 |   +9.56  743 |  Kentucky
 508  Jordan Smith Jr           =  +2.01      339  |   +1.99  228 |   +0.02 1634 |  +10.24  692 |  Arkansas
 509  Joah Chappelle            =  +2.01      230  |   +0.66 1013 |   +1.35  413 |   +7.84  887 |  Tulane
 510  Benjamin Ahmed            =  +2.01      139  |   +0.34 1321 |   +1.66  239 |  +21.94  123 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Kendyl Sanders            =  +2.00      127  |   +1.39  483 |   +0.62  949 |  +18.21  243 |  Mississippi St.
 512  Sayerr Senghore           =  +2.00       99  |   +1.81  286 |   +0.19 1418 |  +13.54  457 |  Binghamton
 513  Chris Tadjo               =  +2.00      213  |   +0.68  997 |   +1.32  431 |  +12.20  542 |  Santa Clara
 514  Jahari Williamson         =  +2.00      331  |   +0.49 1169 |   +1.51  318 |   +7.21  940 |  Pepperdine
 515  Mason Bendinger           =  +1.99      177  |   +1.86  273 |   +0.14 1468 |  +11.75  574 |  Western Mich.
 516  Joe Sterling              =  +1.99      154  |   +1.25  570 |   +0.75  823 |  +24.22   74 |  Texas
 517  Reed Bailey               =  +1.99      148  |   +0.91  812 |   +1.08  582 |  +19.25  206 |  St. John's (NY)
 518  Ege Demir                 =  +1.99      208  |   +0.98  756 |   +1.01  627 |  +13.39  472 |  Duquesne
 519  Gage Mayfield             =  +1.98       94  |   +0.54 1120 |   +1.44  354 |  +21.82  128 |  Oklahoma
 520  Dorian Grosber            =  +1.98      451  |   +1.37  496 |   +0.61  952 |   +0.66 1518 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Magoon Gwath              =  +1.97      233  |   +0.30 1369 |   +1.67  236 |  +13.77  440 |  DePaul
 522  Dusty Stromer             =  +1.97      349  |   +1.50  421 |   +0.47 1105 |   +9.06  793 |  San Diego
 523  Mike Nwoko                =  +1.97      296  |   +0.44 1231 |   +1.53  305 |  +11.88  565 |  Xavier
 524  Daniel Jacobsen           =  +1.97      315  |   +1.77  301 |   +0.19 1412 |   +7.98  873 |  Purdue
 525  Isaiah Sy                 =  +1.96      218  |   +0.28 1396 |   +1.68  231 |  +12.73  507 |  San Diego St.
 526  Mark Mitchell             =  +1.96      242  |   +1.69  334 |   +0.27 1343 |  +16.32  316 |  Missouri
 527  Xavier Edmonds            =  +1.96      295  |   +1.30  538 |   +0.66  904 |  +15.20  375 |  TCU
 528  Tariq Francis             =  +1.96      304  |   +1.60  375 |   +0.36 1231 |  +10.32  690 |  Rutgers
 529  Barrington Hargress       =  +1.95      356  |   +1.65  355 |   +0.31 1289 |   +7.35  925 |  Colorado
 530  Jimmie Williams           =  +1.95      229  |   +1.49  432 |   +0.46 1114 |  +11.09  618 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Jacob Lanier              =  +1.95      101  |   +1.02  715 |   +0.93  685 |  +27.44   38 |  Nebraska
 532  Jax Kerr                  =  +1.95      189  |   +1.89  263 |   +0.05 1595 |  +18.16  246 |  Saint Louis
 533  Josiah Sanders            =  +1.94      117  |   +1.31  528 |   +0.63  940 |   +2.75 1332 |  Montana
 534  Frankquon Sherman         =  +1.94      241  |   +0.48 1174 |   +1.46  343 |  +13.44  469 |  High Point
 535  Fawaz "Tacko" Ifaola      =  +1.94      196  |   +1.89  262 |   +0.05 1605 |   +6.96  956 |  Fla. Atlantic
 536  C.J. Cox                  =  +1.94      298  |   +2.25  169 |   -0.31 1975 |   +8.16  858 |  Purdue
 537  Jadis Jones               =  +1.94      192  |   +0.08 1602 |   +1.85  177 |  +15.41  368 |  Southern California
 538  Qayden Samuels            =  +1.93      262  |   +2.06  208 |   -0.13 1798 |   +5.93 1040 |  Alabama
 539  Naithan George            =  +1.93      427  |   +0.71  971 |   +1.22  486 |  +12.58  513 |  Pittsburgh
 540  Jevon Hill                =  +1.93      229  |   +1.94  250 |   -0.02 1683 |  +11.87  566 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Tajh Ariza                =  +1.92      192  |   +0.56 1105 |   +1.36  400 |   +9.06  791 |  Oregon
 542  Chuck Bailey III          =  +1.92      276  |   +1.27  553 |   +0.64  922 |   +8.66  825 |  Delaware
 543  Maper Maker               =  +1.92      108  |   +2.36  142 |   -0.44 2119 |  +21.18  145 |  Arkansas
 544  Paul McNeil, Jr.          =  +1.92      422  |   +1.60  378 |   +0.32 1272 |  +11.13  616 |  NC State
 545  Bryce Slay                =  +1.91      387  |   +1.28  547 |   +0.63  939 |   +7.52  912 |  Marshall
 546  Joshua Dent               =  +1.91      450  |   +2.00  225 |   -0.09 1745 |   +8.49  830 |  Saint Mary's (CA)
 547  Jaylen Benard             =  +1.91      386  |   +1.80  292 |   +0.10 1523 |   +3.01 1312 |  Longwood
 548  Alex Lloyd                =  +1.90      139  |   +2.12  194 |   -0.22 1878 |  +19.59  193 |  Florida
 549  Noah Taitz                =  +1.90      153  |   +0.82  882 |   +1.08  581 |   +3.14 1299 |  Lindenwood
 550  Aaron McBride             =  +1.89      303  |   +0.45 1213 |   +1.44  357 |   +5.22 1101 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Pharaoh Compton           =  +1.89      142  |   +1.58  390 |   +0.31 1278 |  +10.41  679 |  Oregon
 552  Franck Kepnang            =  +1.89      111  |   -0.27 1972 |   +2.16  105 |  +15.92  337 |  Kentucky
 553  Acen Jimenez              =  +1.89      154  |   +1.02  712 |   +0.87  731 |   +8.11  861 |  Dartmouth
 554  Brogan Madson             =  +1.89      225  |   +1.07  677 |   +0.82  771 |   +9.24  777 |  St. Thomas (MN)
 555  Imanuel Zorgvol           =  +1.88      201  |   +0.57 1097 |   +1.32  433 |   +1.43 1437 |  Hofstra
 556  Jacolb Fredson-Cole       =  +1.88      403  |   +1.98  232 |   -0.10 1758 |   +3.55 1263 |  Georgia St.
 557  Kam Craft                 =  +1.88      359  |   +1.42  471 |   +0.46 1107 |   +8.11  862 |  Georgia Tech
 558  DeShawn Harris-Smith      =  +1.88      327  |   +0.40 1272 |   +1.48  327 |   +6.00 1030 |  Delaware
 559  Tristian Ford             =  +1.88      354  |   +2.97   53 |   -1.09 2704 |   +7.24  933 |  Dayton
 560  Jackson Fields            =  +1.88      289  |   +1.67  342 |   +0.21 1397 |   +8.01  869 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Adrian Wooley             =  +1.87      392  |   +1.63  364 |   +0.24 1365 |   +7.80  894 |  Louisville
 562  Roman Domon               =  +1.87      437  |   +1.36  501 |   +0.51 1054 |  +17.70  259 |  Murray St.
 563  Andrea Holden             =  +1.87      274  |   +1.26  564 |   +0.61  956 |  +12.66  512 |  Wright St.
 564  Justin Kirby              =  +1.87      279  |   +0.61 1048 |   +1.25  469 |   +9.56  742 |  Miami (OH)
 565  Spencer Mahoney           =  +1.87      130  |   +0.97  762 |   +0.90  708 |   +4.66 1146 |  Denver
 566  Teodor Simic              =  +1.87      185  |   +1.32  521 |   +0.54 1014 |   +4.43 1171 |  UT Arlington
 567  Bryson Tiller             =  +1.87      324  |   +0.98  760 |   +0.89  710 |  +11.76  573 |  Missouri
 568  Jaden Brown               =  +1.87      135  |   +0.19 1484 |   +1.67  235 |  +12.71  508 |  Fairfield
 569  Braden Hausen             =  +1.86      350  |   +0.80  895 |   +1.06  589 |  +11.09  620 |  High Point
 570  Austin Swartz             =  +1.86      323  |   +0.64 1024 |   +1.22  487 |   +9.03  796 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Gavin Placide             =  +1.86      388  |   +1.06  690 |   +0.80  778 |  +13.08  488 |  Wake Forest
 572  Martin Kheil              =  +1.86      187  |   +0.11 1559 |   +1.75  208 |   +8.11  860 |  Iona
 573  Mekhi Wallace             =  +1.86       95  |   +1.27  555 |   +0.59  973 |   +3.37 1282 |  A&M-Corpus Christi
 574  Cooper Bowser             =  +1.86      300  |   +0.29 1387 |   +1.57  281 |  +13.50  462 |  Arkansas
 575  Keoni Sacco               =  +1.86      115  |   +1.56  398 |   +0.29 1310 |  +20.13  175 |  Saint Joseph's
 576  Elzie Harrington          =  +1.86      321  |   +0.97  761 |   +0.88  716 |  +10.69  654 |  San Diego St.
 577  Tre Holloman              =  +1.86      328  |   +1.09  664 |   +0.77  804 |   +8.29  846 |  Grand Canyon
 578  Jonah Hinton              =  +1.85      301  |   +1.45  447 |   +0.39 1185 |  +13.93  424 |  Rhode Island
 579  Sekou Konneh              =  +1.84      212  |   +1.75  312 |   +0.10 1532 |  +12.94  493 |  San Diego
 580  Trey McKenney             =  +1.84      401  |   +2.25  170 |   -0.41 2085 |   +6.23 1009 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Trent Perry               =  +1.84      128  |   +2.16  184 |   -0.32 1989 |  +17.56  267 |  Kansas
 582  Andrew Meadow             =  +1.84      287  |   +1.79  293 |   +0.05 1606 |   +7.61  902 |  Oregon
 583  Luca Vincini              =  +1.84      139  |   +0.93  790 |   +0.90  701 |  +16.31  318 |  San Diego St.
 584  Evan Chatman              =  +1.84      201  |   -0.47 2157 |   +2.31   78 |  +15.16  378 |  Baylor
 585  Amani Hansberry           =  +1.84      336  |   +1.68  337 |   +0.15 1458 |  +13.62  450 |  Virginia Tech
 586  Jack Benter               =  +1.83      271  |   +1.31  529 |   +0.52 1048 |   +9.00  800 |  Purdue
 587  Michael Phillips II       =  +1.83      144  |   +0.73  952 |   +1.09  571 |  +23.66   80 |  Marquette
 588  Zach Bleshoy              =  +1.82      281  |   +1.59  382 |   +0.23 1382 |   +7.38  920 |  Chattanooga
 589  Aleksas Bieliauskas       =  +1.82      290  |   +0.43 1246 |   +1.39  387 |  +10.98  627 |  South Carolina
 590  Efeosa Oliogu-Elabor      =  +1.82      268  |   +0.84  868 |   +0.98  652 |  +15.08  381 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Braeden Shrewsberry       =  +1.82      373  |   +2.38  136 |   -0.56 2249 |  +10.68  656 |  Notre Dame
 592  Ilija Milijasevic         =  +1.82      283  |   +1.23  582 |   +0.58  975 |  +12.13  549 |  Wright St.
 593  Davante Hackett           =  +1.82      210  |   +1.40  481 |   +0.42 1160 |  +10.43  678 |  Tennessee Tech
 594  Jaylon Dean-Vines         =  +1.81      226  |   +1.11  652 |   +0.70  861 |   +9.69  736 |  McNeese
 595  Jared Turner              =  +1.81      293  |   +1.64  356 |   +0.17 1438 |   +5.41 1087 |  Old Dominion
 596  Austin Parks              =  +1.80      270  |   +0.65 1017 |   +1.15  525 |   +4.60 1156 |  Toledo
 597  Marcus Spears Jr.         =  +1.80      264  |   +0.29 1390 |   +1.52  313 |  +19.44  202 |  Texas
 598  Ari Fulton                =  +1.80      324  |   +0.74  947 |   +1.06  591 |  +12.21  540 |  St. Bonaventure
 599  CJ Worsham                =  +1.80      171  |   +1.36  498 |   +0.44 1145 |   +2.31 1369 |  A&M-Corpus Christi
 600  Alex Steen                =  +1.80      208  |   +2.04  214 |   -0.24 1899 |  +16.12  327 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Kaden Gumbs               =  +1.79      226  |   +1.02  709 |   +0.77  805 |  +19.49  198 |  Texas St.
 602  Nate Pickens              =  +1.79      214  |   +0.79  900 |   +1.00  637 |  +15.45  367 |  BYU
 603  Andrew Phillips           =  +1.79      190  |   +1.59  383 |   +0.20 1409 |  +19.76  186 |  George Washington
 604  Martin Kalu               =  +1.79      266  |   +1.44  454 |   +0.34 1242 |   +5.00 1118 |  Col. of Charleston
 605  Macon Emory               =  +1.79      220  |   +0.73  951 |   +1.05  597 |  +11.95  559 |  Tulsa
 606  Joey Chammaa              =  +1.78      395  |   +1.00  731 |   +0.78  795 |   +6.73  966 |  San Jose St.
 607  Trey Green                =  +1.78      348  |   +2.06  210 |   -0.28 1939 |  +11.45  589 |  Saint Louis
 608  Matthew Willenborg        =  +1.78      257  |   +1.30  532 |   +0.48 1097 |   +5.30 1096 |  Cal St. Fullerton
 609  Bobby Durkin              =  +1.78      278  |   +1.27  556 |   +0.51 1061 |  +11.18  612 |  Minnesota
 610  Jayden Jones              =  +1.77      219  |   -0.36 2054 |   +2.13  109 |   +4.58 1158 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Ben Waller                =  +1.77      189  |   +1.98  234 |   -0.20 1866 |   +4.33 1186 |  UC Riverside
 612  David Douglas Jr.         =  +1.77      333  |   +1.60  377 |   +0.17 1430 |   +6.42  991 |  NIU
 613  Jeremiah Anderson         =  +1.77      227  |   +0.80  891 |   +0.97  659 |   +1.28 1454 |  Merrimack
 614  Austin Maurer             =  +1.77      252  |   -0.76 2406 |   +2.53   50 |   +9.19  782 |  Stanford
 615  Edwin Suarez Jr.          =  +1.77      121  |   +1.68  336 |   +0.08 1549 |   +8.39  841 |  Temple
 616  Logan Imes                =  +1.77      251  |   +0.75  934 |   +1.01  622 |  +10.71  653 |  Notre Dame
 617  Owen Freeman              =  +1.77      161  |   +2.19  180 |   -0.42 2096 |  +16.68  297 |  Auburn
 618  Braydon Hawthorne         =  +1.77      176  |   +0.95  779 |   +0.82  766 |  +12.55  514 |  Kentucky
 619  Trent Mosquera            =  +1.76      317  |   +1.34  511 |   +0.42 1158 |   +8.00  870 |  Tennessee Tech
 620  Nordin Kapic              =  +1.76      342  |   +1.72  323 |   +0.04 1614 |   +1.19 1468 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Jason Scott               =  +1.76       98  |   +1.66  348 |   +0.10 1527 |   +2.91 1319 |  Cal Poly
 622  Kash Polk                 =  +1.76      181  |   +1.09  659 |   +0.66  901 |   +4.60 1157 |  Jacksonville St.
 623  Panagiotis Pagonis        =  +1.75      251  |   +0.70  975 |   +1.05  599 |   +4.32 1187 |  Drexel
 624  Gavin Sykes               =  +1.75      278  |   +0.32 1348 |   +1.43  365 |  +13.52  459 |  TCU
 625  RJ Johnson                =  +1.75      296  |   +0.28 1400 |   +1.47  334 |   +9.87  723 |  Mississippi St.
 626  Teagan Moore              =  +1.75      311  |   +0.79  908 |   +0.96  667 |   +5.12 1110 |  Western Ky.
 627  Zayden High               =  +1.75      322  |   +0.58 1070 |   +1.16  520 |  +11.62  578 |  South Fla.
 628  Brooklyn Hicks            =  +1.74      303  |   +0.58 1071 |   +1.16  522 |   +2.39 1364 |  CSUN
 629  Cord Stansberry           =  +1.73      107  |   +1.02  714 |   +0.71  851 |  +14.89  393 |  Missouri
 630  Sader Servilus            =  +1.73      148  |   +0.07 1627 |   +1.67  238 |  +11.37  595 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Jace Whiting              =  +1.73      218  |   +1.41  476 |   +0.32 1269 |  +10.34  688 |  UTEP
 632  Mason Klabo               =  +1.73      277  |   +2.83   65 |   -1.10 2713 |   +5.80 1051 |  Illinois St.
 633  Zaide Lowery              =  +1.73      248  |   -0.04 1736 |   +1.77  201 |   +7.90  880 |  Dayton
 634  Jonas Nichols             =  +1.73      135  |   +1.71  327 |   +0.02 1635 |  +14.46  406 |  Houston Christian
 635  Braden Pierce             =  +1.73      229  |   +0.37 1301 |   +1.36  404 |   +7.22  938 |  Col. of Charleston
 636  Justin Pippen             =  +1.72      313  |   +1.83  282 |   -0.11 1769 |   +7.83  890 |  Ohio St.
 637  AJ Levine                 =  +1.72      139  |   +0.19 1486 |   +1.53  300 |   +9.84  725 |  Penn
 638  Cooper Campbell           =  +1.72      312  |   +1.68  338 |   +0.04 1615 |   +6.56  978 |  Liberty
 639  Paulius Murauskas         =  +1.72      391  |   +1.04  699 |   +0.68  892 |  +11.44  590 |  Arizona St.
 640  BJ Plummer                =  +1.72      227  |   +0.27 1408 |   +1.45  347 |   +1.22 1458 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Kevin Patton Jr.          =  +1.72      221  |   +1.68  340 |   +0.04 1612 |   -4.04 1960 |  Bethune-Cookman
 642  Brad Longcor III          =  +1.72      313  |   +1.77  304 |   -0.05 1711 |   +8.23  853 |  Santa Clara
 643  TJ Drain                  =  +1.71      150  |   +1.84  277 |   -0.12 1790 |  +11.48  587 |  Liberty
 644  Brayden Gross             =  +1.70      227  |   +1.71  326 |   -0.01 1673 |   +6.62  973 |  NIU
 645  Andrew Alekseyenko        =  +1.70      235  |   +0.46 1201 |   +1.24  474 |   +1.22 1459 |  Colgate
 646  Niccolo Moretti           =  +1.70      291  |   +1.32  523 |   +0.38 1202 |  +10.59  667 |  Lamar University
 647  CJ Brown                  =  +1.70      324  |   +1.14  631 |   +0.56  995 |  +12.36  526 |  High Point
 648  Brady Dunlap              =  +1.69      194  |   +0.19 1493 |   +1.51  319 |  +13.41  471 |  Georgia
 649  Tristan Vukotic           =  +1.69      106  |   +1.21  589 |   +0.47 1101 |  +13.52  458 |  Rice
 650  Caleb Sanders             =  +1.69      352  |   +2.84   63 |   -1.16 2757 |   +6.13 1016 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Jovan Milicevic           =  +1.69      338  |   +0.30 1367 |   +1.38  389 |  +10.90  634 |  Xavier
 652  Isaia Howard              =  +1.69      270  |   +1.45  449 |   +0.24 1376 |  +13.61  452 |  Iowa
 653  Tyler Bike                =  +1.68      367  |   +0.33 1340 |   +1.35  415 |   +0.11 1567 |  New Hampshire
 654  Bol Agu                   =  +1.68      231  |   +0.22 1460 |   +1.46  339 |   +1.37 1444 |  FDU
 655  Jeremiah Jackson          =  +1.68      349  |   +1.85  276 |   -0.17 1826 |   +7.87  883 |  Southern Ill.
 656  Marcus Millender          =  +1.67      333  |   +1.36  503 |   +0.31 1279 |  +10.80  643 |  Georgia
 657  Anton Bonke               =  +1.67      153  |   -0.05 1746 |   +1.72  215 |  +17.04  282 |  Michigan St.
 658  Shane Kirker              =  +1.67      243  |   +1.75  308 |   -0.08 1742 |   -5.04 2052 |  Mercyhurst
 659  Koren Johnson             =  +1.66      144  |   +0.20 1479 |   +1.46  336 |   +9.93  715 |  Portland St.
 660  Max Vanlaningham          =  +1.66      112  |   +0.17 1517 |   +1.50  323 |   +3.94 1222 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Rikus Schulte             =  +1.66      178  |   +1.10  655 |   +0.56  999 |  +12.92  496 |  Fordham
 662  Marcus Kell               =  +1.66      286  |   +1.81  290 |   -0.15 1811 |  +10.02  711 |  Furman
 663  Jayden Tyler              =  +1.66      160  |   +0.44 1229 |   +1.21  489 |   +0.50 1537 |  Youngstown St.
 664  Michael Zanoni            =  +1.65      406  |   +1.34  513 |   +0.31 1281 |   +4.79 1131 |  Penn
 665  Chaz Watson               =  +1.65      277  |   +1.19  603 |   +0.46 1110 |   +9.29  769 |  Arkansas St.
 666  Brewer Carruth            =  +1.65      111  |   -0.12 1823 |   +1.78  197 |   +4.34 1185 |  Southern Miss.
 667  Connor Igoe               =  +1.65      354  |   +0.08 1605 |   +1.57  284 |   +7.92  877 |  Columbia
 668  Brant Byers               =  +1.65      283  |   -0.29 2002 |   +1.94  146 |   +9.08  790 |  Penn St.
 669  PJ Haggerty               =  +1.64      323  |   +0.05 1641 |   +1.60  265 |  +10.97  628 |  Texas A&M
 670  Riccardo Greppi           =  +1.64      203  |   +0.03 1660 |   +1.60  263 |   +1.76 1410 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Zach Halligan             =  +1.64      172  |   +0.05 1636 |   +1.58  273 |  +12.13  550 |  Akron
 672  Eric Michaels             =  +1.63      238  |   +0.40 1261 |   +1.23  480 |   +4.39 1175 |  American
 673  Shawn Simmons II          =  +1.63      126  |   +0.81  889 |   +0.82  761 |  +17.19  278 |  Houston Christian
 674  Jimmy Oladokun Jr.        =  +1.63      246  |   +0.13 1545 |   +1.50  322 |   +7.53  909 |  Rice
 675  Anthony Ponga             =  +1.63      250  |   +1.27  559 |   +0.36 1219 |   +4.35 1184 |  Cal St. Fullerton
 676  Adrian Myers              =  +1.62      302  |   +0.61 1055 |   +1.02  619 |   +9.26  772 |  James Madison
 677  Styles Phipps             =  +1.62      316  |   +0.64 1026 |   +0.98  655 |  +10.74  648 |  Nevada
 678  Christian Jones           =  +1.62      255  |   +1.37  492 |   +0.24 1370 |  +17.88  254 |  Murray St.
 679  Conrad Martinez           =  +1.61      198  |   +0.67 1003 |   +0.94  670 |  +14.20  416 |  High Point
 680  Harry Bates               =  +1.61      219  |   +0.31 1355 |   +1.30  443 |   +0.45 1545 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Sam Hughes                =  +1.61      325  |   +0.52 1141 |   +1.09  575 |   +4.24 1194 |  Boston U.
 682  Justin Nordin             =  +1.61      126  |   +0.12 1552 |   +1.48  326 |   +0.96 1490 |  Navy
 683  Jake Wilkins              =  +1.60      259  |   +1.21  597 |   +0.40 1178 |   +9.31  763 |  California
 684  Noah Barnett              =  +1.60      303  |   +2.55  103 |   -0.95 2590 |   +0.78 1507 |  Vermont
 685  Amare Bynum               =  +1.60      382  |   +2.17  182 |   -0.57 2258 |   +7.80  893 |  Ohio St.
 686  Elijah Moore              =  +1.60      328  |   +1.52  415 |   +0.08 1559 |   +7.20  943 |  McNeese
 687  Kobi Pearson              =  +1.60      136  |   +0.48 1175 |   +1.11  552 |  +10.83  641 |  SFA
 688  Ladji Coulibaly           =  +1.60      146  |   +0.45 1218 |   +1.15  531 |  +17.02  283 |  Seattle U
 689  Matt Able                 =  +1.60      344  |   +2.11  196 |   -0.52 2198 |   +4.36 1182 |  North Carolina
 690  Jonathan Barton           =  +1.59      209  |   -0.60 2268 |   +2.20   97 |   +8.14  859 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Myles Rigsby              =  +1.59      308  |   -0.17 1870 |   +1.76  203 |   +9.99  712 |  Tulsa
 692  Mekhi Mason               =  +1.58      397  |   +0.90  819 |   +0.69  884 |   +6.94  958 |  San Jose St.
 693  Jaxson Thompson           =  +1.58      292  |   +1.48  434 |   +0.11 1513 |   +6.16 1014 |  Rice
 694  CJ O'Hara                 =  +1.58      287  |   +0.89  823 |   +0.69  881 |  +10.95  631 |  Wright St.
 695  Antonio Chol              =  +1.58       95  |   +0.82  880 |   +0.75  819 |  +21.43  140 |  UC Santa Barbara
 696  Davis Fogle               =  +1.57      371  |   +0.72  963 |   +0.86  735 |   +6.63  972 |  Gonzaga
 697  Davion Hannah             =  +1.57      171  |   -0.08 1774 |   +1.65  241 |  +16.40  308 |  South Carolina
 698  Jaquay Randolph           =  +1.57      321  |   +1.21  591 |   +0.36 1226 |   +0.49 1539 |  Portland St.
 699  Alex Dickeson             =  +1.57      310  |   +1.18  611 |   +0.39 1182 |   +7.99  872 |  Colorado
 700  Darrel Yepdo              =  +1.57      163  |   +1.08  668 |   +0.49 1080 |   +4.10 1210 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Kajus Kublickas           =  +1.57      268  |   +0.57 1095 |   +1.00  634 |   +1.08 1478 |  South Dakota
 702  Filip Petkovski           =  +1.56      281  |   +0.74  950 |   +0.83  757 |   +5.56 1070 |  UT Martin
 703  Maxim Logue               =  +1.56      106  |   +0.44 1234 |   +1.12  540 |   +7.06  950 |  Memphis
 704  Jojo McIver               =  +1.56      277  |   +0.77  920 |   +0.79  785 |   +4.07 1212 |  Colorado St.
 705  Andreas Holst             =  +1.56      117  |   +1.96  241 |   -0.40 2077 |   +5.11 1111 |  FIU
 706  Courterius Scott          =  +1.56      116  |   -0.57 2241 |   +2.12  110 |  +11.89  564 |  SFA
 707  Cooper Haynes             =  +1.56      117  |   +0.86  853 |   +0.70  868 |  +10.84  640 |  Belmont
 708  Gabe Oldham               =  +1.56      252  |   +0.39 1282 |   +1.17  516 |   +2.83 1325 |  Drake
 709  Zacch Wiggins             =  +1.55      350  |   +1.15  625 |   +0.40 1177 |   +4.17 1203 |  Old Dominion
 710  Yanis Bamba               =  +1.55      169  |   -0.74 2384 |   +2.29   81 |   -0.34 1606 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Justin Neely              =  +1.55      196  |   +1.98  230 |   -0.43 2113 |   +9.41  753 |  Colorado
 712  Emmanuel Kanga            =  +1.55      189  |   +0.27 1409 |   +1.28  456 |  +16.32  317 |  George Mason
 713  Grant Randall             =  +1.55      365  |   +1.75  311 |   -0.20 1860 |   +5.96 1036 |  Dayton
 714  Malachi Richmond          =  +1.55      196  |   +1.01  724 |   +0.53 1027 |   -2.73 1842 |  Eastern Wash.
 715  Promis N'Landu            =  +1.55      224  |   +1.28  548 |   +0.27 1341 |  +17.92  253 |  George Washington
 716  Derin Saran               =  +1.55      381  |   +2.30  154 |   -0.76 2438 |   +5.99 1032 |  Richmond
 717  Davion Hill               =  +1.55      241  |   +1.98  233 |   -0.43 2111 |  +10.73  651 |  San Diego
 718  Xzayvier Brown            =  +1.55      274  |   +0.19 1488 |   +1.36  412 |   +8.87  809 |  Oklahoma
 719  Money Williams            =  +1.54      291  |   +1.16  621 |   +0.38 1196 |   +9.84  724 |  Boston College
 720  Tanner Davis              =  +1.54      113  |   +1.05  691 |   +0.48 1092 |   +9.30  766 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Jordan Frison             =  +1.54      275  |   +1.47  437 |   +0.07 1576 |  +11.18  613 |  Wichita St.
 722  Tristan Beckford          =  +1.53      263  |   +1.57  395 |   -0.03 1697 |   +5.39 1089 |  Bowling Green
 723  Riley Kugel               =  +1.52      322  |   +1.71  330 |   -0.18 1844 |   +5.26 1100 |  UCF
 724  Makaih Williams           =  +1.52      173  |   +0.87  850 |   +0.66  908 |  +15.89  339 |  Grand Canyon
 725  Jalen Jackson             =  +1.52      336  |   +1.15  623 |   +0.36 1220 |  +10.09  703 |  Butler
 726  Renars Sondors            =  +1.51      180  |   +2.05  212 |   -0.54 2224 |  +12.21  541 |  Wyoming
 727  Alex Mack                 =  +1.51      206  |   +0.24 1444 |   +1.28  457 |   -7.54 2285 |  Canisius
 728  Parker Robinson           =  +1.51      140  |   +1.62  368 |   -0.10 1763 |  +20.10  177 |  Oklahoma St.
 729  Taj Manning               =  +1.51      159  |   +0.39 1274 |   +1.11  550 |  +20.82  159 |  Iowa St.
 730  Arne Osojnik              =  +1.51      112  |   -0.25 1956 |   +1.76  204 |   +3.96 1218 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Elliot Cadeau             =  +1.51      384  |   +0.39 1275 |   +1.11  551 |   +6.57  977 |  Michigan
 732  DaKari Spear              =  +1.50      157  |   -1.00 2619 |   +2.51   53 |  +23.21   96 |  Texas Tech
 733  Ian Platteeuw             =  +1.50      317  |   -0.21 1918 |   +1.71  221 |  +12.73  506 |  Davidson
 734  Elias Rapieque            =  +1.50      175  |   -0.90 2526 |   +2.40   64 |   +7.86  884 |  Loyola Chicago
 735  Talis Soulhac             =  +1.50      288  |   +0.10 1584 |   +1.40  384 |  +18.74  220 |  Murray St.
 736  Caden Wilkins             =  +1.49      233  |   +1.38  488 |   +0.11 1508 |   +7.22  939 |  St. Thomas (MN)
 737  Tyrell Ward               =  +1.49      115  |   +1.09  660 |   +0.40 1180 |  +19.11  210 |  VCU
 738  M.J. Wardlow              =  +1.49      172  |   +1.55  404 |   -0.06 1720 |   +9.12  787 |  Lamar University
 739  Isaiah Brown              =  +1.49      153  |   +1.15  624 |   +0.33 1256 |  +13.05  489 |  Florida
 740  Kavien Jones              =  +1.48      160  |   +0.27 1406 |   +1.21  495 |   +7.79  895 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Brayden Boe               =  +1.48      163  |   +0.54 1118 |   +0.94  677 |  +22.98   98 |  Utah St.
 742  Kachi Nzeh                =  +1.48      286  |   +0.27 1412 |   +1.21  494 |   +5.58 1067 |  Delaware
 743  Robert Vaihola            =  +1.47      320  |   +0.30 1372 |   +1.17  512 |   +8.28  848 |  San Jose St.
 744  Bruno Alocen              =  +1.47      176  |   +0.38 1290 |   +1.10  567 |   +8.58  827 |  Valparaiso
 745  Maxim Klitschko           =  +1.47      163  |   +0.75  939 |   +0.72  841 |   +5.70 1059 |  East Carolina
 746  Chase Walker              =  +1.47      209  |   +2.86   59 |   -1.40 2918 |   +6.17 1013 |  Illinois St.
 747  Dez White                 =  +1.46      181  |   +1.17  616 |   +0.30 1300 |   +5.54 1072 |  Temple
 748  Arden Conyers             =  +1.46      198  |   +0.92  805 |   +0.55 1012 |  +12.39  522 |  Charlotte
 749  Jakub Szumert             =  +1.46      275  |   +0.03 1668 |   +1.43  362 |  +13.83  435 |  SMU
 750  Iyran Francis Jr.         =  +1.46      229  |   +0.95  782 |   +0.52 1049 |   +7.53  910 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Brian Harris              =  +1.46      117  |   +0.38 1291 |   +1.08  580 |   +4.41 1173 |  South Carolina St.
 752  Jermaine Washington       =  +1.46      284  |   +0.38 1287 |   +1.08  585 |   -1.71 1733 |  New Mexico St.
 753  Kendall Campbell          =  +1.45      214  |   +0.69  990 |   +0.77  808 |   +7.82  891 |  ETSU
 754  Todd Brogna               =  +1.45      252  |   -0.00 1707 |   +1.46  345 |   -0.96 1660 |  Merrimack
 755  Morris Ugusuk             =  +1.45      301  |   +1.90  258 |   -0.45 2130 |   +8.37  842 |  Stony Brook
 756  Brayden O'Connor          =  +1.44      356  |   -0.16 1867 |   +1.61  261 |  +12.82  500 |  George Mason
 757  Jalen Wilson              =  +1.44      176  |   -0.28 1987 |   +1.72  216 |   -1.99 1762 |  UNI
 758  Trey Pearson              =  +1.44      151  |   +0.18 1506 |   +1.27  461 |  +16.90  288 |  High Point
 759  Kenyon Giles              =  +1.44      322  |   +1.88  266 |   -0.44 2117 |  +12.16  547 |  Wichita St.
 760  Denton Forsythe           =  +1.44      156  |   +0.49 1165 |   +0.95  669 |  +14.15  418 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Roor Akhuar               =  +1.44      200  |   +0.32 1343 |   +1.11  548 |  +11.24  605 |  Fordham
 762  Diego Trejo-Delgado       =  +1.44      163  |   +0.99  738 |   +0.44 1139 |   +2.09 1387 |  Idaho
 763  Ishan Sharma              =  +1.43      349  |   +1.77  307 |   -0.33 1997 |  +11.39  593 |  Saint Louis
 764  Jason Crowe Jr            =  +1.43      368  |   +1.24  572 |   +0.19 1416 |  +11.19  611 |  Missouri
 765  Denis Badalau             =  +1.42      129  |   +0.04 1657 |   +1.39  388 |   +9.34  760 |  Towson
 766  Tanner Toolson            =  +1.42      314  |   +1.81  289 |   -0.39 2052 |  +13.71  446 |  TCU
 767  Chadlyn Traylor           =  +1.42      254  |   +0.84  867 |   +0.58  981 |  +12.81  502 |  Wright St.
 768  Quel'Ron House            =  +1.42      260  |   +1.36  504 |   +0.06 1586 |  +13.36  473 |  Texas St.
 769  Ian Jackson               =  +1.41      346  |   +0.48 1177 |   +0.93  683 |  +14.63  400 |  St. John's (NY)
 770  Ousmane Ndiaye            =  +1.41      174  |   +1.33  517 |   +0.08 1558 |  +10.11  700 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Kobi Williams             =  +1.41      269  |   +1.52  413 |   -0.12 1786 |  +10.13  698 |  Tulsa
 772  Brice Dessert             =  +1.41      229  |   +1.04  701 |   +0.37 1213 |  +16.82  291 |  LSU
 773  Rashad King               =  +1.40      453  |   +0.77  923 |   +0.64  927 |   -0.18 1594 |  Northeastern
 774  Ernas Valauskas           =  +1.40      114  |   +0.28 1399 |   +1.12  541 |  +10.21  696 |  Dartmouth
 775  Pearson Carmichael        =  +1.40      248  |   +0.67 1002 |   +0.73  836 |  +11.89  563 |  Boise St.
 776  Kory Mincy                =  +1.40      345  |   +0.04 1649 |   +1.36  409 |  +10.35  686 |  South Carolina
 777  Grayson Grove             =  +1.40      212  |   +1.64  360 |   -0.24 1897 |  +10.85  638 |  Minnesota
 778  TJ Nadeau                 =  +1.40      327  |   +0.84  866 |   +0.56 1000 |   +4.05 1215 |  Tulane
 779  Tyler Jackson             =  +1.40      130  |   +0.91  813 |   +0.49 1081 |   -1.23 1687 |  Hampton
 780  Rob Lee Jr.               =  +1.40      225  |   +1.02  719 |   +0.38 1199 |   +7.62  901 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Aziz Olajuwon             =  +1.40      298  |   +1.37  494 |   +0.03 1627 |   +9.04  795 |  Stanford
 782  Rob Dockery               =  +1.39      236  |   +0.21 1467 |   +1.19  508 |   +4.39 1176 |  La Salle
 783  Hayden Tibbits            =  +1.39      435  |   +1.95  245 |   -0.55 2246 |   +5.58 1066 |  St. Thomas (MN)
 784  Dominic Eason             =  +1.39      219  |   +1.07  683 |   +0.33 1259 |   +8.17  856 |  Lamar University
 785  Michael Mora              =  +1.39      218  |   +0.57 1094 |   +0.83  759 |  +12.79  503 |  Wyoming
 786  Garrett Johnson           =  +1.39      318  |   +1.63  362 |   -0.24 1898 |   +9.31  765 |  South Fla.
 787  Aleks Alston              =  +1.39      221  |   +0.74  948 |   +0.65  917 |   +3.61 1257 |  UAB
 788  Keelan Steele             =  +1.39      131  |   +0.58 1074 |   +0.80  776 |   +4.67 1142 |  Mercer
 789  Jake Wahlin               =  +1.39      289  |   +0.33 1333 |   +1.05  596 |  +13.10  485 |  BYU
 790  Benjamin Schuch           =  +1.39       96  |   +1.23  583 |   +0.15 1456 |  +19.65  189 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Vincent Neugebauer        =  +1.39      267  |   +0.09 1596 |   +1.30  444 |   +4.79 1132 |  Belmont
 792  Derrick Green             =  +1.38      193  |   -0.66 2319 |   +2.05  124 |   +2.21 1374 |  Coastal Carolina
 793  DJ Hudson                 =  +1.38      129  |   +1.30  535 |   +0.08 1550 |  +12.85  499 |  UIC
 794  Jalen Haralson            =  +1.38      198  |   +1.79  294 |   -0.41 2083 |   +9.24  775 |  Tennessee
 795  Neiko Mundey              =  +1.38       96  |   +0.58 1081 |   +0.80  781 |  +24.37   72 |  Texas A&M
 796  Zach Philipkoski          =  +1.38      350  |   +1.25  568 |   +0.13 1480 |  +10.44  676 |  St. Bonaventure
 797  Dante Censori-Hercules    =  +1.38      177  |   +0.43 1240 |   +0.94  672 |   +1.21 1463 |  Portland
 798  Cole Cloer                =  +1.38      243  |   +0.75  936 |   +0.62  944 |   +5.40 1088 |  Alabama
 799  Taylor Bol Bowen          =  +1.37      122  |   +0.95  777 |   +0.42 1153 |  +12.55  515 |  Oregon
 800  Alex Wilkins              =  +1.37      287  |   +1.62  367 |   -0.25 1907 |   +7.41  919 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  JRob Croy                 =  +1.37      203  |   +1.64  358 |   -0.27 1924 |  +15.59  354 |  Arizona St.
 802  Jaland Lowe               =  +1.37      420  |   +1.67  341 |   -0.30 1958 |  +10.81  642 |  Georgetown
 803  Corneilous Williams       =  +1.37      196  |   +2.14  188 |   -0.77 2455 |   +4.14 1206 |  Memphis
 804  Jahmere Tripp             =  +1.37      243  |   +1.02  716 |   +0.35 1235 |  +13.31  475 |  Rhode Island
 805  Jalin Holland             =  +1.37      265  |   -0.06 1756 |   +1.43  366 |   +7.90  879 |  Colorado
 806  Owen Foxwell              =  +1.36      319  |   +0.49 1167 |   +0.87  727 |   +4.76 1137 |  Wisconsin
 807  Aleksa Milenkovic         =  +1.36      127  |   +0.46 1198 |   +0.90  707 |   +3.44 1273 |  California Baptist
 808  Lino Mark                 =  +1.36      275  |   +1.29  544 |   +0.07 1574 |   +8.23  852 |  Rutgers
 809  Christian Reeves          =  +1.36      109  |   +1.28  545 |   +0.07 1568 |  +16.63  300 |  Kansas
 810  Noah Meeusen              =  +1.36      302  |   +1.24  580 |   +0.12 1489 |   +8.85  812 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Finley Bizjack            =  +1.35      250  |   +0.23 1451 |   +1.13  539 |  +15.52  360 |  West Virginia
 812  Micah Smith               =  +1.35      234  |   +0.53 1126 |   +0.82  765 |   -5.54 2096 |  West Ga.
 813  Guillaume Grotzinger      =  +1.35      295  |   -0.09 1785 |   +1.43  363 |   +7.58  904 |  Loyola Chicago
 814  Kai Rogers                =  +1.35      214  |   +0.06 1634 |   +1.29  449 |  +10.45  674 |  Oklahoma
 815  Bilal Abdur-Rahman        =  +1.35      156  |   +0.01 1687 |   +1.33  425 |   +0.78 1506 |  Alabama A&M
 816  Trent Egbiremolen         =  +1.35      472  |   +1.54  409 |   -0.19 1852 |   +6.78  963 |  Siena
 817  Evan Sterck               =  +1.34      233  |   +0.50 1155 |   +0.84  755 |   -8.92 2422 |  Jacksonville
 818  Kaden Johnson             =  +1.34      218  |   +0.01 1686 |   +1.33  428 |   +4.43 1172 |  Eastern Mich.
 819  Landen Joseph             =  +1.34      316  |   +0.79  899 |   +0.55 1010 |   +5.58 1068 |  Dayton
 820  Jurian Dixon              =  +1.34       96  |   +0.89  827 |   +0.45 1124 |  +23.64   81 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Ade Popoola               =  +1.34      303  |   +0.68 1000 |   +0.66  905 |   +9.12  786 |  DePaul
 822  Christian Jeffrey         =  +1.34      227  |   -0.92 2541 |   +2.25   86 |   +8.73  820 |  Loyola Chicago
 823  DeShawn Gory              =  +1.34      383  |   +1.02  711 |   +0.31 1282 |  +16.52  305 |  Oregon St.
 824  Malik Reneau              =  +1.33      226  |   +0.85  858 |   +0.48 1089 |  +18.56  227 |  Miami (FL)
 825  Brigham Rogers            =  +1.33      330  |   -0.09 1788 |   +1.42  374 |  +18.29  239 |  Murray St.
 826  Ryan Beasley              =  +1.33      401  |   +0.88  835 |   +0.45 1130 |   +4.03 1217 |  Washington
 827  Ryan Jackson, Jr.         =  +1.33      110  |   +0.92  801 |   +0.40 1176 |  +12.70  509 |  UTEP
 828  Griffen Goodbary          =  +1.33      106  |   +0.33 1339 |   +1.00  635 |   +8.39  840 |  Drake
 829  Roman Siulepa             =  +1.32      156  |   -0.11 1812 |   +1.44  359 |  +19.48  199 |  Ole Miss
 830  Kole Williams             =  +1.32      220  |   +0.64 1023 |   +0.67  896 |   -0.88 1651 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Will Heimbrodt            =  +1.32      354  |   -0.14 1837 |   +1.46  340 |  +13.01  490 |  Seattle U
 832  Okku Federiko             =  +1.32      285  |   +0.83  875 |   +0.49 1082 |   +1.90 1403 |  Northwestern
 833  Thomas Bassong            =  +1.32      245  |   +0.70  979 |   +0.62  948 |  +10.84  639 |  Mississippi St.
 834  Cam Miles                 =  +1.32      343  |   +1.51  419 |   -0.19 1849 |   +1.80 1408 |  UNLV
 835  Aiden Argabright          =  +1.31      373  |   +0.61 1052 |   +0.71  856 |   +5.90 1043 |  Richmond
 836  Elmarko Jackson           =  +1.31      387  |   +2.32  151 |   -1.01 2640 |  +10.88  635 |  Georgetown
 837  Yoav Vitlem               =  +1.31      375  |   -0.95 2581 |   +2.27   84 |   +4.90 1124 |  San Francisco
 838  Donovan Criss             =  +1.31      145  |   +0.37 1293 |   +0.94  678 |  +13.77  441 |  UTEP
 839  Jaiden Glover-Toscano     =  +1.31      336  |   +0.24 1435 |   +1.07  587 |  +10.73  649 |  Saint Joseph's
 840  Arness Lawson             =  +1.31      178  |   +0.83  872 |   +0.48 1095 |  +10.39  684 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Chris Johnson             =  +1.31      304  |   +1.65  352 |   -0.34 2007 |  +16.39  310 |  Oregon St.
 842  Jonas Boulefaa            =  +1.31      176  |   +1.23  584 |   +0.08 1561 |  +18.61  223 |  Murray St.
 843  Reid Cason                =  +1.31      132  |   +0.60 1059 |   +0.71  857 |  +11.83  569 |  UTEP
 844  Isaiah Elohim             =  +1.30      288  |   +0.80  892 |   +0.49 1076 |  +13.09  487 |  Virginia Tech
 845  KJ Younger                =  +1.30      201  |   +0.33 1335 |   +0.96  662 |  +13.76  442 |  Texas St.
 846  Will Garlock              =  +1.29      172  |   +0.46 1205 |   +0.84  756 |   +5.35 1092 |  Wisconsin
 847  Augustinas Kiudulas       =  +1.29      221  |   -0.18 1887 |   +1.48  329 |   +8.52  829 |  Western Mich.
 848  Jaion Pitt                =  +1.29      352  |   +0.66 1008 |   +0.63  941 |   +4.96 1120 |  Pacific
 849  Lachlan Crate             =  +1.29      246  |   +0.06 1628 |   +1.22  485 |  +18.22  241 |  Murray St.
 850  Eric Dibami               =  +1.29      179  |   +0.31 1365 |   +0.98  653 |  +14.71  397 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Lase Olalere              =  +1.28      234  |   +0.01 1697 |   +1.28  458 |   +2.55 1352 |  Charleston So.
 852  Brandon Jennings          =  +1.28      266  |   +1.45  448 |   -0.17 1830 |  +10.78  644 |  VCU
 853  Nils Cooper               =  +1.28      272  |   +0.53 1132 |   +0.75  817 |   +5.36 1091 |  UC Irvine
 854  Kai Shinholster           =  +1.27      176  |   +0.05 1647 |   +1.23  481 |   +7.78  896 |  Minnesota
 855  Darnell Lloyd IV          =  +1.27      167  |   -0.97 2601 |   +2.25   88 |   +7.56  906 |  Boston U.
 856  Cam Scott                 =  +1.27      318  |   +2.44  127 |   -1.17 2769 |   +1.74 1413 |  Temple
 857  Torian Lee                =  +1.27      127  |   +0.74  942 |   +0.53 1038 |   +9.20  780 |  UC Irvine
 858  Oskar Giltay              =  +1.27      170  |   -0.25 1952 |   +1.52  312 |  +15.49  364 |  UConn
 859  Ryan Mela                 =  +1.27      237  |   +0.21 1466 |   +1.06  592 |   +3.36 1283 |  Providence
 860  Halvine Dzellat           =  +1.27      308  |   -0.07 1758 |   +1.33  422 |  +13.00  491 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Kyran Tilley              =  +1.27      327  |   -0.06 1753 |   +1.33  429 |   +5.51 1079 |  Louisiana Tech
 862  Marcus Johnson            =  +1.26      292  |   +1.13  642 |   +0.14 1471 |   +8.93  804 |  South Carolina
 863  Jack Janicki              =  +1.26      104  |   +0.77  916 |   +0.49 1086 |  +13.46  466 |  Wisconsin
 864  Giannos Xanthopoulos      =  +1.26       99  |   -0.54 2209 |   +1.79  192 |   +3.92 1227 |  New Hampshire
 865  Amarion Dickerson         =  +1.26      247  |   +1.52  414 |   -0.27 1927 |   +7.55  907 |  Grand Canyon
 866  Nolan Groves              =  +1.25      150  |   -1.49 2918 |   +2.74   30 |  +14.50  405 |  Minnesota
 867  Mekhi Lowery              =  +1.25      315  |   +0.44 1233 |   +0.81  772 |   +7.28  931 |  UIC
 868  AJ Bates                  =  +1.25      141  |   -0.12 1814 |   +1.37  398 |  +21.58  136 |  Utah St.
 869  Shane Pendergrass         =  +1.25      159  |   +0.58 1079 |   +0.67  899 |  +16.33  315 |  George Mason
 870  Mervedi Miteo             =  +1.24       93  |   +0.75  940 |   +0.50 1068 |  +15.09  380 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Nigel James Jr.           =  +1.24      331  |   -0.72 2370 |   +1.96  141 |  +16.09  328 |  Marquette
 872  Johan Munch               =  +1.24      200  |   +0.58 1073 |   +0.66  909 |  +11.26  603 |  SMU
 873  Elisee Assui              =  +1.24      261  |   +0.95  780 |   +0.29 1315 |  +12.68  511 |  Florida St.
 874  Ian Inman                 =  +1.23      243  |   +1.06  685 |   +0.17 1433 |   +7.87  882 |  Colorado
 875  Jameel Brown              =  +1.23      179  |   -0.37 2069 |   +1.61  259 |   +8.04  868 |  Delaware
 876  Anthony Nimani            =  +1.23      246  |   +0.44 1225 |   +0.79  790 |   +5.58 1065 |  Cornell
 877  Miles Rubin               =  +1.23      256  |   +0.68  998 |   +0.55 1007 |   +9.38  755 |  Tennessee
 878  Nick Townsend             =  +1.23      412  |   +0.51 1147 |   +0.72  847 |   +8.09  866 |  Stanford
 879  Eric Mahaffey             =  +1.23      179  |   +0.50 1164 |   +0.73  833 |  +13.55  454 |  Cincinnati
 880  London Praytor            =  +1.23      122  |   +0.28 1393 |   +0.94  674 |   +1.98 1397 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Isaiah Chappell           =  +1.22      288  |   +0.74  943 |   +0.48 1096 |   +9.77  731 |  UC Davis
 882  Justin Román              =  +1.22      214  |   +0.18 1498 |   +1.04  609 |   +4.87 1125 |  FIU
 883  Garret Dutro              =  +1.22      158  |   +0.70  977 |   +0.52 1044 |   -0.55 1622 |  Montana
 884  Ace Buckner               =  +1.22      410  |   +1.18  609 |   +0.04 1620 |   +1.61 1425 |  Clemson
 885  Siebe Ledegen             =  +1.21      280  |   +1.00  734 |   +0.21 1394 |   +6.33 1000 |  Ohio
 886  Keyon Kensie Jr.          =  +1.21      141  |   +0.56 1106 |   +0.65  912 |  +10.62  659 |  Nevada
 887  Kaiden Bailey             =  +1.20      165  |   +0.32 1346 |   +0.89  712 |   +9.52  746 |  Georgia Tech
 888  Trevon Lewis              =  +1.20      136  |   +0.24 1437 |   +0.96  661 |  -10.29 2531 |  Texas Southern
 889  Dylan Ducommun            =  +1.20      285  |   +0.83  877 |   +0.38 1203 |   -1.60 1720 |  Buffalo
 890  Braeden Smith             =  +1.20      381  |   +1.77  303 |   -0.57 2265 |  +10.50  669 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Zander Carter             =  +1.20      314  |   +1.38  487 |   -0.18 1842 |   +5.48 1082 |  Liberty
 892  Gabriel Landeira          =  +1.20      153  |   +0.69  986 |   +0.51 1060 |  +13.64  449 |  Georgetown
 893  Mohammad Habhab           =  +1.20      333  |   +0.09 1595 |   +1.11  561 |   +3.48 1268 |  Eastern Mich.
 894  Brock Mendoza             =  +1.20      152  |   +1.19  607 |   +0.01 1650 |   -0.98 1664 |  Central Mich.
 895  Braeden Carrington        =  +1.20      310  |   +0.51 1143 |   +0.68  888 |   +4.37 1179 |  Wisconsin
 896  Dylan Darling             =  +1.20      361  |   -0.29 1997 |   +1.48  328 |   +8.82  814 |  Grand Canyon
 897  Khalil London             =  +1.19      264  |   +0.70  978 |   +0.49 1075 |  -10.73 2560 |  ULM
 898  Eli Shetlar               =  +1.19      239  |   +0.19 1483 |   +1.00  636 |   +3.94 1223 |  Drake
 899  Decarl Payne              =  +1.19      134  |   +0.32 1353 |   +0.88  720 |  +10.41  682 |  ETSU
 900  Jalen Pitre               =  +1.19      184  |   +0.64 1029 |   +0.55 1004 |   -0.07 1582 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Tylen Riley               =  +1.19      212  |   +0.21 1473 |   +0.98  650 |  +12.26  536 |  Cincinnati
 902  Jaden Daughtry            =  +1.19      251  |   +1.14  630 |   +0.05 1603 |   +8.27  849 |  Stony Brook
 903  Walter Campbell           =  +1.18      129  |   +0.27 1407 |   +0.91  696 |   -1.86 1746 |  LSU New Orleans
 904  Landon Vanderwarker       =  +1.18      161  |   -0.41 2101 |   +1.59  272 |   +5.95 1037 |  Kent St.
 905  Koree Cotton              =  +1.18      278  |   -0.07 1768 |   +1.26  467 |  +11.95  561 |  DePaul
 906  Darren Buchanan Jr.       =  +1.18      281  |   +0.25 1429 |   +0.93  686 |   +8.41  838 |  Rutgers
 907  Jamarion Batemon          =  +1.18      263  |   +0.84  865 |   +0.34 1250 |  +15.96  334 |  Iowa St.
 908  King Grace                =  +1.18      222  |   +1.65  351 |   -0.48 2162 |  +10.11  701 |  Mississippi St.
 909  RaSheed Jones             =  +1.17      193  |   +0.93  797 |   +0.24 1364 |   +9.62  739 |  Rutgers
 910  Jemai Lake                =  +1.17      167  |   +0.88  836 |   +0.29 1311 |  +18.78  219 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Davian Williams           =  +1.17      193  |   +0.10 1573 |   +1.07  588 |  -10.80 2571 |  Prairie View
 912  Jayson Petty              =  +1.17      261  |   -0.03 1725 |   +1.20  503 |   -3.36 1894 |  Central Mich.
 913  Jonovan Wilkinson         =  +1.17      182  |   +0.88  843 |   +0.29 1308 |   +7.16  945 |  St. Thomas (MN)
 914  Sammy Jackson             =  +1.17       95  |   -0.36 2058 |   +1.53  307 |  +20.57  164 |  VCU
 915  Joaquim Boumtje Boumtje   =  +1.17      269  |   +0.26 1418 |   +0.90  700 |  +12.40  521 |  Duke
 916  Jonathan Griman           =  +1.17      125  |   +0.41 1257 |   +0.75  816 |   +8.29  847 |  Arizona St.
 917  CJ Luster                 =  +1.17      294  |   +2.32  152 |   -1.15 2751 |   +9.29  768 |  UNCW
 918  Eetu Heinonen             =  +1.17      130  |   -0.03 1727 |   +1.19  504 |  +16.67  298 |  Davidson
 919  Sam Brown                 =  +1.16      383  |   +0.52 1138 |   +0.64  926 |  +11.50  586 |  Davidson
 920  Cameron Lomax             =  +1.16      117  |   +2.03  217 |   -0.87 2538 |  +16.08  330 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Isaiah Henry              =  +1.16      364  |   +0.92  806 |   +0.24 1367 |   -1.56 1716 |  Queens (NC)
 922  Drae Vasser               =  +1.16      152  |   +0.37 1298 |   +0.79  786 |   +3.13 1302 |  Eastern Ky.
 923  Kennard Davis Jr.         =  +1.16      316  |   +0.50 1158 |   +0.66  907 |   +9.16  783 |  Missouri
 924  Gicarri Harris            =  +1.15      235  |   +1.33  519 |   -0.18 1838 |   +6.79  962 |  Purdue
 925  Billy White III           =  +1.15      242  |   +2.35  144 |   -1.20 2789 |  +10.47  673 |  SMU
 926  Jonathan Sanderson        =  +1.15      186  |   +1.09  663 |   +0.06 1585 |  +10.33  689 |  Notre Dame
 927  Derek Rollins             =  +1.14      141  |   +0.28 1404 |   +0.87  729 |   -0.85 1647 |  Lindenwood
 928  Gage Lattimore            =  +1.14      174  |   +0.21 1469 |   +0.94  680 |   +7.81  892 |  James Madison
 929  Nedas Raupelis            =  +1.14      201  |   +0.99  743 |   +0.15 1457 |  +10.63  657 |  Rhode Island
 930  Matas Buteliauskas        =  +1.14      120  |   -0.43 2118 |   +1.57  282 |   +3.71 1249 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Cedric Taylor III         =  +1.14      417  |   -0.63 2291 |   +1.77  198 |   +2.03 1392 |  Howard
 932  Goc Malual                =  +1.14       99  |   -1.54 2940 |   +2.68   38 |  +12.31  529 |  Colorado
 933  Ben Defty                 =  +1.14      192  |   +0.02 1678 |   +1.12  544 |  +14.24  412 |  Arizona St.
 934  Marcis Ponder             =  +1.14      237  |   +1.01  726 |   +0.13 1483 |  +14.57  403 |  Florida St.
 935  Dylan Williamson          =  +1.14      326  |   +0.62 1042 |   +0.52 1050 |  +11.17  614 |  Rhode Island
 936  Moussa Konare             =  +1.13      159  |   -0.10 1803 |   +1.23  477 |   +4.77 1134 |  Western Ky.
 937  Braden Frager             =  +1.13      354  |   +1.16  620 |   -0.03 1694 |  +15.75  345 |  Nebraska
 938  Conrad Luczynski          =  +1.13      132  |   +0.85  856 |   +0.28 1335 |   -2.26 1795 |  Central Mich.
 939  Trevor Mullin             =  +1.13      344  |   +0.85  859 |   +0.28 1333 |   -3.31 1888 |  Yale
 940  Elijah Jones              =  +1.13      231  |   +0.16 1519 |   +0.96  664 |  +13.87  429 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Timothy Bollin            =  +1.13      255  |   -0.09 1786 |   +1.21  493 |   +2.37 1366 |  Brown
 942  KJ LaMonte                =  +1.12      299  |   +0.66 1007 |   +0.46 1111 |   -3.02 1870 |  Mercer
 943  Ahmere Carson             =  +1.12      283  |   +0.84  869 |   +0.29 1322 |   -1.34 1695 |  Green Bay
 944  TJ Coulter                =  +1.12      172  |   +0.88  840 |   +0.24 1368 |  +11.48  588 |  Nevada
 945  Kent Jackson              =  +1.12      340  |   +0.21 1474 |   +0.92  694 |   -1.87 1748 |  North Florida
 946  Jordan Clayton            =  +1.12      367  |   +0.70  976 |   +0.42 1161 |   +2.18 1376 |  Massachusetts
 947  Cavin Holden              =  +1.12      265  |   +1.24  574 |   -0.13 1792 |   -1.92 1751 |  Montana St.
 948  Miles Byrd                =  +1.12      373  |   -0.49 2175 |   +1.61  262 |   +6.11 1018 |  Providence
 949  Shane Cherry              =  +1.11      239  |   +1.04  698 |   +0.07 1573 |   -1.82 1743 |  Mercer
 950  Triston Wilson            =  +1.10      316  |   +1.39  482 |   -0.29 1949 |   -3.47 1906 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Preston Squire            =  +1.10      254  |   -0.11 1811 |   +1.21  490 |   +4.51 1164 |  Bowling Green
 952  Diing Maiwen              =  +1.10      121  |   -0.19 1899 |   +1.29  446 |   +3.65 1255 |  FDU
 953  Colin White               =  +1.10      121  |   +0.23 1449 |   +0.87  728 |  +10.63  658 |  Akron
 954  LeJuan Watts              =  +1.10      360  |   +1.42  468 |   -0.32 1985 |   +3.36 1284 |  Washington
 955  Milan Momcilovic          =  +1.10      393  |   +1.13  639 |   -0.03 1695 |   +6.39  995 |  Kentucky
 956  John Carter               =  +1.10      233  |   -0.75 2400 |   +1.85  179 |  +12.32  528 |  Davidson
 957  Martay Barnes             =  +1.09      164  |   +0.46 1209 |   +0.64  929 |  +13.11  484 |  Florida St.
 958  Jaquan Womack             =  +1.09      327  |   +0.63 1032 |   +0.46 1112 |   +5.90 1044 |  Towson
 959  Dasonte Bowen             =  +1.09      383  |   +1.36  499 |   -0.27 1929 |   +6.21 1010 |  Penn St.
 960  Jackson Keith             =  +1.09      239  |   +0.63 1034 |   +0.46 1115 |  +12.05  555 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Tama Isaac                =  +1.09      273  |   +0.23 1447 |   +0.86  734 |   +4.52 1163 |  UC Irvine
 962  Kobe McDowell-White       =  +1.08      348  |   +1.03  706 |   +0.05 1593 |   +4.65 1147 |  Chattanooga
 963  Tyler Doyle               =  +1.08      401  |   +1.04  697 |   +0.04 1618 |   -3.89 1948 |  Bellarmine
 964  BJ Ranson                 =  +1.08      336  |   -0.07 1762 |   +1.15  528 |   +9.54  745 |  Saint Joseph's
 965  CHRIS.JONES               =  +1.08      215  |   +0.43 1248 |   +0.65  914 |   +4.57 1160 |  Georgia St.
 966  Cameron Fens              =  +1.08      127  |   +0.40 1270 |   +0.68  889 |   +5.89 1045 |  North Carolina
 967  Jake DiMichele            =  +1.07      220  |   +0.77  917 |   +0.30 1295 |  +10.03  710 |  Duquesne
 968  Sheek Pearson             =  +1.07      127  |   +0.76  930 |   +0.31 1277 |  +16.73  295 |  Saint Louis
 969  Luke Laczkowski           =  +1.07       94  |   +0.15 1527 |   +0.92  693 |  +16.98  284 |  Saint Louis
 970  Trevon Carter-Givens      =  +1.07      111  |   -0.37 2065 |   +1.44  355 |  +15.19  376 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  RJ Smith                  =  +1.07      203  |   -0.29 1998 |   +1.36  408 |  +13.23  477 |  UC Santa Barbara
 972  David Tubek               =  +1.07      268  |   +0.31 1362 |   +0.76  812 |   -5.23 2071 |  USC Upstate
 973  Caleb Foster              =  +1.05      245  |   +0.60 1064 |   +0.46 1117 |  +11.76  572 |  Duke
 974  Emmanuel Okorafor         =  +1.05      113  |   +0.85  855 |   +0.20 1407 |  +10.41  680 |  Wichita St.
 975  Kameron Foman             =  +1.05      262  |   +0.51 1154 |   +0.55 1011 |   -6.24 2162 |  Chicago St.
 976  Jeremy Clayville          =  +1.05      131  |   -0.06 1751 |   +1.11  556 |   -0.59 1625 |  Le Moyne
 977  Kruz McClure              =  +1.05      245  |   -0.93 2555 |   +1.98  133 |  +11.59  580 |  DePaul
 978  Nathan De Sousa           =  +1.05      187  |   +1.66  349 |   -0.60 2312 |   +6.64  971 |  Gonzaga
 979  EJ Horton                 =  +1.05      163  |   -0.90 2529 |   +1.95  142 |   +8.19  855 |  North Texas
 980  Mike James                =  +1.05      361  |   -0.37 2064 |   +1.42  379 |   +8.68  824 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Taj Au-Duke               =  +1.04      360  |   +0.11 1560 |   +0.93  687 |   +9.31  764 |  St. Bonaventure
 982  Tamiel Green              =  +1.04      174  |   +0.57 1088 |   +0.47 1102 |   -3.61 1924 |  Northern Ariz.
 983  Beau Billingsley          =  +1.04      134  |   -0.43 2124 |   +1.47  330 |   +0.91 1493 |  A&M-Corpus Christi
 984  Sean Pouedet              =  +1.04       96  |   -0.18 1882 |   +1.22  488 |   +9.21  779 |  CSU Bakersfield
 985  Emmanuel Innocenti        =  +1.04      179  |   +0.72  960 |   +0.32 1273 |   +8.85  811 |  Arizona St.
 986  Chaze Harris              =  +1.04      243  |   +1.86  271 |   -0.82 2496 |   +8.23  854 |  Charlotte
 987  Jeremy Foumena            =  +1.03      159  |   +0.69  988 |   +0.34 1243 |   +3.14 1300 |  UNLV
 988  Carlos Medlock Jr.        =  +1.03      153  |   +1.26  563 |   -0.24 1892 |  +12.89  498 |  Michigan St.
 989  Bubu Benjamin             =  +1.02      296  |   +0.14 1543 |   +0.89  711 |   +3.52 1265 |  Old Dominion
 990  Devin Vanterpool          =  +1.02      153  |   -0.30 2010 |   +1.32  432 |   +6.01 1028 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Damon Howard Jr           =  +1.01      107  |   -0.41 2099 |   +1.42  376 |  +12.22  538 |  Tennessee St.
 992  Dominik Robinson          =  +1.01      149  |   +0.53 1129 |   +0.49 1087 |   +0.46 1544 |  Washington St.
 993  Jeremiah Cherry           =  +1.01      281  |   +0.79  902 |   +0.22 1390 |   +9.12  785 |  San Diego St.
 994  Khaafiq Myers             =  +1.01      344  |   +0.36 1304 |   +0.65  921 |   +8.72  821 |  Saint Joseph's
 995  Gregory Dunson Jr         =  +1.01      166  |   +0.93  793 |   +0.08 1562 |   +3.70 1250 |  Colorado St.
 996  Preston Fowler            =  +1.00      356  |   +1.83  283 |   -0.83 2499 |   +7.88  881 |  James Madison
 997  Anthony Thompson          =  +1.00      223  |   +0.44 1224 |   +0.56 1002 |  +10.09  704 |  Ohio St.
 998  Mason Fuentes             =  +1.00      147  |   +0.18 1500 |   +0.82  767 |   -9.01 2429 |  Stetson
 999  Tristen Guillouette       =  +1.00      125  |   +1.17  614 |   -0.17 1825 |   +9.43  751 |  FGCU
1000  Javan Simmons             =  +1.00      310  |   +1.14  636 |   -0.14 1803 |   +5.11 1112 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Erik Makke                =  +1.00      245  |   +1.56  399 |   -0.56 2257 |   +3.75 1243 |  SFA
1002  Adriel Nyorha             =  +1.00      394  |   +1.11  653 |   -0.11 1775 |   +4.73 1138 |  Pacific
1003  Marqui Worthy             =  +0.99      264  |   +1.46  440 |   -0.47 2156 |   +7.86  885 |  San Diego
1004  Caden Pierce              =  +0.99      255  |   +0.53 1130 |   +0.46 1109 |   +5.36 1090 |  Purdue
1005  Nino Carter-Smith         =  +0.99      131  |   +0.57 1093 |   +0.42 1155 |   +8.85  813 |  NIU
1006  Arrinten Page             =  +0.99      231  |   +0.05 1645 |   +0.94  673 |   +5.76 1055 |  Providence
1007  Abou Magassa              =  +0.99      150  |   +1.16  617 |   -0.18 1839 |   -1.11 1675 |  UNC Asheville
1008  Jaylin Stewart            =  +0.98      113  |   +1.44  456 |   -0.46 2144 |   +6.26 1005 |  SMU
1009  Brett Freeman             =  +0.98      140  |   -0.45 2135 |   +1.43  367 |   -1.65 1727 |  Tarleton St.
1010  Jackson Holt              =  +0.98      197  |   +0.06 1630 |   +0.92  691 |   -2.31 1804 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Kolton Mitchell           =  +0.98      293  |   +1.37  495 |   -0.39 2050 |   +5.83 1049 |  Ohio
1012  Malchiah Marable          =  +0.98      138  |   +0.08 1608 |   +0.90  705 |   -0.55 1623 |  Central Ark.
1013  Matthieu Biembongo        =  +0.98      115  |   -0.89 2518 |   +1.87  170 |   -0.95 1657 |  Western Ill.
1014  Ashley Sims, II           =  +0.98      303  |   +0.09 1593 |   +0.88  714 |   -7.29 2264 |  Southeastern La.
1015  D.J. Wagner               =  +0.97      336  |   +0.90  814 |   +0.07 1570 |   +6.38  996 |  Maryland
1016  Jordy Barnes              =  +0.97      310  |   +0.09 1598 |   +0.88  713 |   +1.00 1483 |  Utah Valley
1017  Kaleb Glenn               =  +0.97      160  |   -0.07 1760 |   +1.04  607 |  +12.96  492 |  Michigan St.
1018  Alex Couto                =  +0.97      122  |   +0.36 1305 |   +0.61  957 |   +2.00 1393 |  Oral Roberts
1019  Jaydon Young              =  +0.97      209  |   +1.07  681 |   -0.10 1760 |   +4.63 1149 |  North Carolina
1020  Jalen Vazquez             =  +0.97      228  |   +0.90  815 |   +0.06 1579 |   +3.90 1230 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Al Amadou                 =  +0.97      101  |   +1.49  431 |   -0.52 2205 |   -7.32 2267 |  Milwaukee
1022  Boubacar Djigo            =  +0.97      142  |   +0.32 1351 |   +0.65  918 |   +8.69  823 |  Marshall
1023  Amadou Doumbia            =  +0.96      248  |   +0.11 1558 |   +0.85  742 |   +7.93  876 |  Arkansas St.
1024  Dontrez Williams          =  +0.96      255  |   +0.45 1211 |   +0.51 1059 |   +1.99 1394 |  UNLV
1025  Peyton Marshall           =  +0.96      136  |   +0.69  985 |   +0.27 1342 |  +11.78  571 |  Charlotte
1026  Roddy Gayle Jr.           =  +0.96      286  |   +0.18 1505 |   +0.78  796 |   +3.90 1231 |  Michigan
1027  Sam Orme                  =  +0.96      231  |   +0.28 1401 |   +0.68  893 |  +13.89  427 |  Nebraska
1028  Andrew Osasuyi            =  +0.96      110  |   +0.22 1459 |   +0.74  830 |  +12.53  516 |  Georgia
1029  Mouhamed Sylla            =  +0.95      234  |   +0.87  846 |   +0.08 1546 |  +14.51  404 |  West Virginia
1030  Cheikh Biteye             =  +0.95      113  |   -0.14 1838 |   +1.10  565 |   -3.95 1953 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Tyus Parrish-Tillman      =  +0.95      217  |   -0.16 1862 |   +1.11  557 |   -0.93 1656 |  UC Riverside
1032  Abdramane Siby            =  +0.95      170  |   +0.49 1166 |   +0.46 1116 |  +16.25  321 |  Syracuse
1033  Hayden Jones              =  +0.95      136  |   +0.26 1417 |   +0.69  885 |   +2.67 1342 |  Wisconsin
1034  RJ Jones                  =  +0.95      170  |   +0.14 1534 |   +0.80  779 |   +1.20 1466 |  Washington St.
1035  Jason Clarke Jr.          =  +0.95      176  |   +0.47 1194 |   +0.48 1090 |   +1.41 1440 |  IU Indy
1036  Mister Dean               =  +0.95      104  |   +0.95  781 |   +0.00 1662 |   +3.79 1239 |  UCF
1037  Isaiah Williams           =  +0.95      144  |   +0.39 1278 |   +0.56  997 |  +10.41  681 |  Wright St.
1038  Zach Clemence             =  +0.95      225  |   +0.69  987 |   +0.25 1353 |  +11.43  592 |  Texas A&M
1039  Joshua Dalton             =  +0.94      311  |   +0.82  884 |   +0.13 1485 |   -2.54 1824 |  Elon
1040  Dai Dai Ames              =  +0.94      245  |   +0.29 1389 |   +0.66  910 |   +7.35  926 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Jaylen Smith              =  +0.94      389  |   +0.88  842 |   +0.06 1583 |   +3.05 1308 |  Kansas City
1042  Baron Walker              =  +0.94      128  |   +0.88  831 |   +0.06 1592 |  +10.71  652 |  Butler
1043  Marley Zeller             =  +0.93      133  |   +0.33 1334 |   +0.60  960 |   +3.94 1220 |  Cal St. Fullerton
1044  Peyton McCollum           =  +0.93      150  |   +1.74  313 |   -0.81 2488 |  +14.86  394 |  Iowa
1045  Khoi Thurmon              =  +0.93      169  |   -0.27 1982 |   +1.20  499 |   +4.99 1119 |  Old Dominion
1046  EJ Vernon                 =  +0.93      176  |   -0.63 2286 |   +1.56  285 |   +6.39  993 |  Boston U.
1047  Uzziah Buntyn             =  +0.93      212  |   +0.93  800 |   +0.00 1658 |   +6.25 1006 |  NIU
1048  Roddie Anderson III       =  +0.93      305  |   +0.01 1696 |   +0.92  692 |  +10.11  699 |  Seton Hall
1049  Yonatan Levy              =  +0.93      244  |   +0.40 1271 |   +0.53 1031 |   +5.22 1102 |  Chattanooga
1050  Hudson Mayes              =  +0.93      245  |   +1.19  602 |   -0.27 1925 |   +8.45  833 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Khaman Maker              =  +0.92      192  |   +0.24 1438 |   +0.69  886 |   +7.95  875 |  Marshall
1052  Kaleb Banks               =  +0.92      184  |   +0.20 1481 |   +0.73  839 |   +8.94  803 |  Tulsa
1053  Kaden House               =  +0.92      249  |   +0.69  983 |   +0.23 1386 |   +4.83 1129 |  Maryland
1054  Lance Waddles             =  +0.92      420  |   +1.94  251 |   -1.01 2650 |   -1.08 1671 |  Campbell
1055  Vincent Delano            =  +0.92      230  |   +0.92  807 |   +0.01 1651 |   -6.25 2163 |  Northern Colo.
1056  Devin Royal               =  +0.92      341  |   +0.30 1371 |   +0.62  950 |   +7.84  888 |  Villanova
1057  Kayde Dotson              =  +0.92      149  |   +0.19 1492 |   +0.73  834 |   -1.13 1677 |  UC San Diego
1058  Jamari McDowell           =  +0.92      301  |   +1.91  256 |   -0.99 2631 |  +10.50  670 |  Wake Forest
1059  LA Pratt                  =  +0.92      385  |   +0.89  822 |   +0.02 1629 |   +0.03 1573 |  Northwestern
1060  Kameron Taylor            =  +0.92      356  |   +1.71  331 |   -0.79 2470 |  +12.39  523 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Onyx Nnani                =  +0.92      293  |   -0.31 2025 |   +1.23  483 |   -4.24 1981 |  Bryant
1062  Milhan Charles            =  +0.91      134  |   +0.58 1076 |   +0.33 1254 |   +5.30 1095 |  Fla. Atlantic
1063  Gabe Weis                 =  +0.91      129  |   +0.69  989 |   +0.22 1388 |   +4.45 1170 |  Western Ky.
1064  Jackson Rasmussen         =  +0.91       95  |   +0.40 1266 |   +0.51 1053 |  +19.96  183 |  Oregon St.
1065  Chansey Willis Jr.        =  +0.91      286  |   +0.74  946 |   +0.17 1431 |   +1.54 1431 |  Kent St.
1066  Logan Duncomb             =  +0.91      312  |   +1.95  243 |   -1.04 2672 |  +11.35  597 |  Notre Dame
1067  Isaiah Lewis              =  +0.91      148  |   -0.05 1749 |   +0.96  663 |   -0.81 1644 |  A&M-Corpus Christi
1068  Isaac Hawkins             =  +0.91      181  |   +1.00  728 |   -0.10 1753 |   +1.25 1455 |  Utah Valley
1069  Braylon Wenger            =  +0.91      340  |   -0.14 1831 |   +1.05  602 |   +4.36 1181 |  Louisiana Tech
1070  Brett Decker Jr.          =  +0.91      244  |   +0.93  791 |   -0.03 1686 |  +13.55  453 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Kristian Gonzalez         =  +0.91      242  |   +0.60 1056 |   +0.30 1292 |   +0.23 1561 |  Idaho
1072  Luke Jack                 =  +0.90      154  |   -0.39 2080 |   +1.29  450 |   -3.28 1886 |  Lipscomb
1073  Mookie Cook               =  +0.90      224  |   +0.82  883 |   +0.08 1553 |   +6.01 1029 |  San Jose St.
1074  Jerrin Samuel             =  +0.90      142  |   +0.00 1701 |   +0.90  706 |  +10.78  645 |  Furman
1075  Adlan Elamin              =  +0.90      146  |   +0.26 1421 |   +0.64  925 |  +13.48  463 |  Cincinnati
1076  Oliver Junker             =  +0.90      109  |   +0.49 1173 |   +0.41 1163 |   -0.46 1613 |  North Dakota St.
1077  Dominick Nelson           =  +0.90      318  |   -0.14 1830 |   +1.03  610 |   +0.49 1538 |  Utah Valley
1078  Grant Neal                =  +0.89      180  |   +0.31 1356 |   +0.58  982 |   -3.00 1864 |  Bellarmine
1079  Jacob Dar                 =  +0.89      288  |   +0.36 1310 |   +0.53 1030 |   +3.35 1286 |  Rice
1080  Chendall Weaver           =  +0.89      192  |   +0.44 1239 |   +0.45 1122 |  +14.43  408 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Scottie Hubbard           =  +0.88      107  |   +0.60 1057 |   +0.28 1329 |   +6.88  959 |  Old Dominion
1082  Rory Hawke                =  +0.88       98  |   +1.33  515 |   -0.45 2129 |  +13.48  465 |  Saint Mary's (CA)
1083  Isaiah Johnson-Arigu      =  +0.88      290  |   +1.57  393 |   -0.69 2384 |   -5.12 2061 |  UNI
1084  Julien Gomez              =  +0.88      184  |   +0.44 1226 |   +0.43 1146 |   +7.04  953 |  Western Mich.
1085  Donovan Williams Jr.      =  +0.87      125  |   +1.46  442 |   -0.59 2288 |  +15.53  358 |  Georgia
1086  Kayvaun Mulready          =  +0.87      398  |   +1.74  317 |   -0.87 2535 |  +10.52  668 |  Georgetown
1087  Cade Norris               =  +0.87      317  |   +1.45  450 |   -0.58 2271 |   -0.16 1592 |  Samford
1088  Solomon Ominu             =  +0.87      149  |   +0.30 1370 |   +0.57  988 |   -6.45 2180 |  LSU New Orleans
1089  Jaxson Ford               =  +0.86      177  |   -0.17 1872 |   +1.03  613 |   -4.38 1992 |  East Texas A&M
1090  Jonathan Moss             =  +0.86      162  |   +0.29 1384 |   +0.57  985 |   +4.07 1213 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Will Felton               =  +0.86      246  |   +0.01 1693 |   +0.85  740 |   +2.92 1317 |  N.C. A&T
1092  Dax Hall                  =  +0.86      215  |   +1.97  238 |   -1.11 2719 |   +9.58  741 |  New Mexico
1093  Rene D'Amelio             =  +0.86      181  |   -0.15 1845 |   +1.00  631 |   +0.29 1554 |  California Baptist
1094  Aidan McDowell            =  +0.86      342  |   +0.32 1347 |   +0.54 1023 |   -1.90 1749 |  Sam Houston
1095  Jelani Hamilton           =  +0.85      263  |   +1.32  525 |   -0.47 2151 |   +1.01 1482 |  Fla. Atlantic
1096  Julius Thedford           =  +0.85      192  |   +0.72  957 |   +0.12 1486 |   +4.25 1192 |  Memphis
1097  Antione West              =  +0.85      295  |   +0.49 1170 |   +0.36 1223 |   +5.51 1078 |  Purdue
1098  Hank Alvey                =  +0.85      258  |   +0.44 1238 |   +0.41 1168 |   +2.17 1378 |  Lehigh
1099  Orlando Lovejoy           =  +0.85      299  |   +0.20 1480 |   +0.65  920 |   -1.41 1703 |  Green Bay
1100  Josh Bowman               =  +0.84      137  |   +1.03  704 |   -0.19 1851 |   +7.35  927 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Rolyns Aligbe             =  +0.84      181  |   -0.39 2078 |   +1.23  484 |  +12.16  546 |  Xavier
1102  HARRY.BEAUCHAMP           =  +0.84       99  |   +0.09 1588 |   +0.74  829 |   -1.52 1712 |  Central Ark.
1103  Kris Keinys               =  +0.84      151  |   +0.78  911 |   +0.06 1587 |   +9.93  714 |  Houston Christian
1104  Madden Collins            =  +0.83      356  |   +1.73  319 |   -0.90 2564 |   +0.30 1552 |  American
1105  Kerem Konan               =  +0.83      322  |   +0.72  964 |   +0.12 1493 |   +8.10  865 |  Duquesne
1106  Christophe Pare           =  +0.83      126  |   -0.70 2355 |   +1.53  299 |   -8.30 2356 |  UIW
1107  Caden Powell              =  +0.83      215  |   +0.31 1360 |   +0.52 1040 |  +10.59  666 |  Baylor
1108  Montana Wheeler           =  +0.83      164  |   +0.90  817 |   -0.07 1724 |   +3.45 1272 |  Kansas St.
1109  Cameron Holmes            =  +0.83      198  |   +1.23  585 |   -0.40 2073 |  +12.01  556 |  Arizona
1110  Billy Smith               =  +0.83      306  |   +1.44  455 |   -0.62 2324 |   +0.84 1497 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Kanaan Carlyle            =  +0.82      368  |   +0.77  914 |   +0.05 1600 |   +0.69 1514 |  Fla. Atlantic
1112  Kamari Jones              =  +0.82      111  |   +0.26 1415 |   +0.56  998 |   -3.70 1931 |  LIU
1113  Owen Bronston, Jr.        =  +0.82      160  |   +0.16 1521 |   +0.66  903 |   -4.30 1984 |  Cleveland St.
1114  Elijah Mahi               =  +0.82      278  |   +0.89  829 |   -0.07 1723 |   +5.78 1053 |  Santa Clara
1115  Aidan Hadaway             =  +0.82      161  |   -0.71 2365 |   +1.53  306 |   -1.24 1688 |  Green Bay
1116  Dellquan Warren           =  +0.81      283  |   +0.92  804 |   -0.11 1765 |   +6.69  968 |  McNeese
1117  Axton Perry               =  +0.81      168  |   +1.02  718 |   -0.20 1867 |   -4.86 2032 |  Southeast Mo. St.
1118  Cameron Grant             =  +0.81      336  |   +1.41  478 |   -0.59 2300 |   -5.63 2108 |  UNC Greensboro
1119  Ozgur Cengiz              =  +0.81      196  |   +1.59  385 |   -0.79 2466 |   +5.99 1033 |  Stony Brook
1120  Jasen Green               =  +0.80      196  |   +0.79  905 |   +0.02 1636 |   +5.41 1086 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  LJ Smith                  =  +0.80      194  |   +1.45  452 |   -0.65 2347 |   +9.91  717 |  Ohio St.
1122  Jayden Harris             =  +0.80      283  |   +0.45 1221 |   +0.35 1236 |   +0.25 1559 |  UMass Lowell
1123  Pace Prosser              =  +0.79      495  |   +1.72  324 |   -0.92 2580 |   +5.61 1063 |  Siena
1124  Dhani Miller              =  +0.79      251  |   -0.20 1912 |   +0.99  640 |   +1.76 1411 |  Kent St.
1125  Kaden Magwood             =  +0.79      157  |   +0.46 1207 |   +0.33 1255 |  +12.93  495 |  Murray St.
1126  Michael Marcus Jr.        =  +0.78      110  |   +0.95  774 |   -0.17 1827 |  +15.72  346 |  George Mason
1127  Vaughn Weems              =  +0.78      310  |   +0.65 1015 |   +0.13 1479 |   +8.24  851 |  Nevada
1128  Malick Kordel             =  +0.78      174  |   -0.14 1834 |   +0.92  690 |  +11.03  624 |  Minnesota
1129  Cole Certa                =  +0.78      398  |   -0.20 1913 |   +0.99  645 |   +0.96 1489 |  Clemson
1130  Eli Sancomb               =  +0.78      319  |   +1.67  345 |   -0.88 2548 |   +4.47 1168 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Nick Petronio             =  +0.78      306  |   +0.72  956 |   +0.06 1590 |   +3.66 1251 |  Delaware
1132  Cade Bennett              =  +0.78      194  |   +1.14  633 |   -0.36 2020 |   -5.79 2129 |  Northern Ariz.
1133  Ven-Allen Lubin           =  +0.78      382  |   +0.48 1179 |   +0.30 1302 |   +9.38  754 |  NC State
1134  Ruben Dominguez           =  +0.78      229  |   -0.46 2151 |   +1.24  475 |  +11.35  598 |  Xavier
1135  Adam Harakow              =  +0.78      237  |   +0.06 1633 |   +0.72  846 |   +6.44  989 |  Western Mich.
1136  KC Ugwuakazi              =  +0.77      222  |   -0.57 2249 |   +1.35  416 |   -5.77 2126 |  Robert Morris
1137  Jasraj Gill               =  +0.77      302  |   +0.26 1416 |   +0.51 1056 |   -2.05 1775 |  Lafayette
1138  Javon Perry               =  +0.77      101  |   +0.41 1258 |   +0.36 1222 |  +13.46  468 |  Rhode Island
1139  Devin Williams            =  +0.77      220  |   +0.80  893 |   -0.03 1691 |   +9.25  774 |  Seton Hall
1140  Luke Winkel               =  +0.77      279  |   +0.68  995 |   +0.09 1541 |   +0.43 1547 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Malik Mack                =  +0.77      400  |   +0.43 1249 |   +0.34 1246 |   +4.58 1159 |  Providence
1142  Terrence Brown            =  +0.77      370  |   +0.12 1551 |   +0.64  923 |   +2.44 1360 |  North Carolina
1143  Sir Issac Herron          =  +0.76      108  |   +0.24 1434 |   +0.52 1042 |   +2.72 1334 |  Temple
1144  Hudson Scroggins          =  +0.76      103  |   +0.73  953 |   +0.03 1624 |   +7.16  947 |  Valparaiso
1145  Lazar Milosevic           =  +0.76      240  |   +2.07  206 |   -1.31 2861 |   +1.76 1412 |  Longwood
1146  Elias Obenyah             =  +0.76      162  |   +0.05 1635 |   +0.70  863 |   +7.65  899 |  Stanford
1147  Tai Turnage               =  +0.75      223  |   +0.85  861 |   -0.09 1748 |   -0.80 1643 |  Quinnipiac
1148  Eternity Eguagie          =  +0.75      221  |   +1.23  586 |   -0.47 2157 |   +6.05 1024 |  Rice
1149  Precious Idiaru           =  +0.75      255  |   +1.45  451 |   -0.70 2387 |   -0.25 1597 |  IU Indy
1150  Omarr Smith               =  +0.75       95  |   +0.03 1672 |   +0.73  837 |   +0.83 1498 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Gerard O'Keefe            =  +0.75      340  |   +0.95  772 |   -0.20 1862 |   +6.28 1002 |  Columbia
1152  Christopher Kirkpatrick   =  +0.75      289  |   +0.91  810 |   -0.16 1821 |   +1.94 1401 |  Princeton
1153  Cale Barclay              =  +0.75      210  |   +0.43 1242 |   +0.32 1275 |   -7.97 2328 |  Southern Utah
1154  Antoine Lorick III        =  +0.75      272  |   +0.12 1555 |   +0.63  935 |   -1.97 1759 |  Buffalo
1155  Gavin Gores               =  +0.75      212  |   -0.19 1888 |   +0.93  682 |  +11.09  619 |  Wyoming
1156  Ariik Mawien              =  +0.74      113  |   +0.70  982 |   +0.05 1604 |   -1.92 1752 |  Northern Colo.
1157  Luke Gray                 =  +0.74      251  |   +0.20 1475 |   +0.54 1024 |   -3.09 1876 |  Oral Roberts
1158  Liutauras Lelevicius      =  +0.74      341  |   +0.63 1037 |   +0.11 1507 |   +2.04 1391 |  Clemson
1159  Eoin Dillon               =  +0.74      193  |   -0.25 1955 |   +0.99  646 |   +2.70 1340 |  Belmont
1160  Chidi Chiakwelu           =  +0.74      227  |   +0.29 1382 |   +0.44 1138 |   -3.08 1875 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Elijah Price              =  +0.74      323  |   +1.07  676 |   -0.33 1998 |   +8.42  837 |  Nevada
1162  Akai Fleming              =  +0.74       96  |   +0.57 1086 |   +0.17 1441 |  +15.27  374 |  Cincinnati
1163  Jon Mekonnen              =  +0.73      281  |   +1.26  566 |   -0.53 2216 |   +5.93 1041 |  South Dakota St.
1164  Michael Belle             =  +0.73      178  |   +0.32 1345 |   +0.41 1172 |   +9.88  722 |  VCU
1165  Aaron Goldstein           =  +0.73      125  |   +1.18  608 |   -0.45 2134 |   +2.45 1359 |  South Alabama
1166  Elijah Duval              =  +0.73      202  |   +0.87  848 |   -0.14 1806 |   +3.21 1295 |  UAB
1167  Max Pikaar                =  +0.73      327  |   +1.55  406 |   -0.83 2501 |   +6.08 1020 |  Southern Ill.
1168  Marqus Marion             =  +0.72      269  |   +0.28 1394 |   +0.44 1140 |   +2.63 1345 |  ETSU
1169  JaQualon "JQ" Roberts     =  +0.72      156  |   +0.30 1380 |   +0.43 1149 |  +12.20  543 |  Davidson
1170  Julius Price              =  +0.72      414  |   +0.61 1049 |   +0.11 1510 |   +6.95  957 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Izzy Miles                =  +0.72      153  |   +0.63 1039 |   +0.10 1535 |   -2.79 1846 |  Northwestern St.
1172  Lee Dort                  =  +0.72      101  |   +0.80  897 |   -0.08 1740 |   +7.60  903 |  California
1173  Fynn Lastring             =  +0.72      202  |   +0.47 1193 |   +0.25 1359 |   +5.09 1113 |  New Mexico
1174  Dallis Dillard            =  +0.72      198  |   +0.46 1199 |   +0.26 1351 |   +1.64 1422 |  Temple
1175  David Terrell Jr.         =  +0.72      291  |   +0.47 1190 |   +0.24 1369 |   +9.82  728 |  SMU
1176  Elton James               =  +0.71      169  |   +0.51 1148 |   +0.20 1404 |   -0.51 1618 |  Ga. Southern
1177  Ben Bradford              =  +0.71      324  |   -0.07 1763 |   +0.78  792 |   +2.56 1350 |  Col. of Charleston
1178  Bryson Lucas              =  +0.71      327  |   +2.21  178 |   -1.50 2963 |   +0.96 1491 |  FGCU
1179  Demar Burton              =  +0.71      188  |   +0.33 1341 |   +0.38 1197 |  -10.74 2561 |  Eastern Ill.
1180  Maki Johnson              =  +0.71      289  |   +2.39  134 |   -1.68 3035 |   +4.87 1126 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Katrelle Harmon           =  +0.71      252  |   +0.77  919 |   -0.06 1721 |   +7.12  948 |  Creighton
1182  Parker Friedrichsen       =  +0.70      150  |   +0.49 1172 |   +0.21 1392 |   +5.21 1105 |  Washington
1183  Ryan Blount               =  +0.70      243  |   +0.45 1212 |   +0.25 1363 |   +3.16 1297 |  Tulane
1184  Hunter Harding            =  +0.70      160  |   +0.93  792 |   -0.23 1889 |   -2.07 1777 |  Elon
1185  Maruan Cicic              =  +0.70      145  |   +1.24  578 |   -0.54 2227 |   -0.99 1665 |  Green Bay
1186  Dimitri Clerc             =  +0.69      112  |   -0.00 1703 |   +0.69  876 |   +6.34  999 |  Massachusetts
1187  Reid Ducharme             =  +0.69      363  |   +1.52  416 |   -0.83 2502 |   +5.85 1047 |  Siena
1188  Ryan Burbach              =  +0.69      152  |   -0.16 1861 |   +0.85  746 |   +4.60 1155 |  Cornell
1189  John Bol                  =  +0.69      297  |   -0.00 1702 |   +0.69  882 |   +3.57 1261 |  UCF
1190  Quan Lax                  =  +0.68      193  |   +0.63 1038 |   +0.06 1589 |   -5.36 2082 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Marcus McDonald           =  +0.68      169  |   +0.57 1084 |   +0.11 1505 |   -8.09 2339 |  LSU New Orleans
1192  Luka Savanovic            =  +0.68      114  |   +0.67 1006 |   +0.02 1638 |   +1.90 1402 |  Campbell
1193  Jackson Williams          =  +0.68      128  |   -0.09 1790 |   +0.77  801 |  +12.50  517 |  Duquesne
1194  Will James, Jr.           =  +0.68      289  |   -0.28 1995 |   +0.97  660 |   +0.27 1556 |  Toledo
1195  Ethan Elliott             =  +0.68      193  |   -0.03 1731 |   +0.71  852 |   +2.51 1355 |  Northern Ky.
1196  Buddy Hammer Jr.          =  +0.68      151  |   +0.01 1695 |   +0.67  900 |   +8.98  801 |  Akron
1197  Joshua Obiora             =  +0.68      340  |   +1.14  635 |   -0.46 2147 |   -1.35 1696 |  Delaware St.
1198  Riley Jacobs              =  +0.68      330  |   -0.06 1755 |   +0.74  831 |   -5.81 2133 |  UMBC
1199  Dylan Bordon              =  +0.67      414  |   -0.43 2121 |   +1.10  563 |   +3.48 1270 |  San Francisco
1200  Julen Iturbe              =  +0.67      310  |   +0.47 1192 |   +0.20 1406 |   +1.06 1480 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Marin Petkov              =  +0.67      140  |   +0.15 1530 |   +0.52 1043 |   +5.15 1108 |  Ohio
1202  Dylan James               =  +0.67      292  |   -0.93 2552 |   +1.59  271 |  +16.18  324 |  George Washington
1203  Oscar Goodman             =  +0.66      110  |   +0.38 1288 |   +0.29 1321 |   +9.89  720 |  Michigan
1204  Emmanuel Stephen          =  +0.66      101  |   +0.88  832 |   -0.22 1877 |   +2.92 1318 |  CSUN
1205  Dallas Washington         =  +0.66      177  |   +0.36 1308 |   +0.30 1293 |   -0.35 1607 |  UC Riverside
1206  Korbin Dixon              =  +0.66      108  |   -0.45 2144 |   +1.11  554 |   +0.74 1512 |  Elon
1207  Foday Sheriff             =  +0.66      195  |   +1.43  464 |   -0.77 2450 |   -6.81 2212 |  Chicago St.
1208  Luke Skaljac              =  +0.66      277  |   +1.16  619 |   -0.50 2186 |   +5.32 1094 |  Miami (OH)
1209  Desmond Kent Jr.          =  +0.66      169  |   +0.65 1019 |   +0.01 1656 |   -4.10 1966 |  A&M-Corpus Christi
1210  Uriyah Rojas              =  +0.66      276  |   +1.56  402 |   -0.90 2571 |   +9.78  729 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Sean Logan                =  +0.66      321  |   -1.10 2695 |   +1.75  205 |   +8.48  831 |  Saint Joseph's
1212  Avery Thomas II           =  +0.65      227  |   -0.29 2004 |   +0.95  668 |   +5.64 1060 |  Kennesaw St.
1213  Dillon Watt               =  +0.65      279  |   +0.57 1090 |   +0.08 1552 |   -0.75 1640 |  Army West Point
1214  Will Shaver               =  +0.65      243  |   -0.08 1778 |   +0.73  835 |   -0.33 1602 |  Samford
1215  Xabi Lopez                =  +0.65      107  |   +1.21  590 |   -0.57 2263 |   +1.70 1415 |  Abilene Christian
1216  Caden Symons              =  +0.65      289  |   +0.82  881 |   -0.17 1832 |   +1.56 1428 |  Evansville
1217  Jayden Dawson             =  +0.64      263  |   +0.05 1648 |   +0.60  964 |   +5.94 1039 |  Loyola Chicago
1218  Tunde Vahlberg Fasasi     =  +0.64      328  |   +0.58 1075 |   +0.06 1584 |   +7.23  937 |  New Mexico
1219  Jaylen Thompson           =  +0.64      226  |   -0.66 2324 |   +1.31  438 |   +3.90 1229 |  Pacific
1220  Josh Reed                 =  +0.64      334  |   +0.25 1430 |   +0.39 1186 |   +6.31 1001 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Amon Dörries              =  +0.64      303  |   +1.73  320 |   -1.08 2700 |   +4.51 1166 |  Richmond
1222  Trey Harris III           =  +0.64      185  |   +0.53 1124 |   +0.11 1511 |   -0.88 1650 |  Tarleton St.
1223  Ndewedo Newbury           =  +0.64      259  |   -0.55 2224 |   +1.19  505 |   +4.31 1189 |  San Francisco
1224  Ronnie Harrison           =  +0.64      290  |   +0.52 1136 |   +0.11 1499 |   -2.00 1764 |  Washington St.
1225  Stas Sivka                =  +0.64      192  |   +0.45 1220 |   +0.19 1417 |   +0.11 1566 |  William & Mary
1226  Saliou Niang              =  +0.64      295  |   +0.54 1115 |   +0.09 1536 |  +15.87  341 |  LSU
1227  Mike Broxton jr           =  +0.63      129  |   +1.40  480 |   -0.77 2447 |   -0.91 1654 |  UTSA
1228  Augustus Gerhart          =  +0.63      243  |   +0.46 1196 |   +0.17 1439 |   +4.18 1201 |  Penn
1229  Mason Lee                 =  +0.63      245  |   +0.72  962 |   -0.09 1746 |   +1.31 1449 |  North Florida
1230  Josh Irving               =  +0.63      165  |   -0.14 1833 |   +0.77  803 |  +15.54  357 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Ben Shtolzberg            =  +0.63      179  |   +0.83  870 |   -0.21 1869 |  +15.83  343 |  Murray St.
1232  Jahki Gupton              =  +0.63      172  |   +3.17   37 |   -2.54 3203 |   -7.80 2314 |  Norfolk St.
1233  Brandon Garrison          =  +0.62      246  |   +1.72  322 |   -1.10 2711 |   +4.07 1214 |  Alabama
1234  RJ Nance                  =  +0.62      249  |   -0.32 2031 |   +0.94  676 |   -2.27 1797 |  Portland
1235  Lathan Sommerville        =  +0.62      214  |   +1.21  593 |   -0.59 2291 |   +2.36 1367 |  Washington
1236  Brandon Rechsteiner       =  +0.62      397  |   +0.41 1256 |   +0.21 1398 |   -0.66 1630 |  Kansas St.
1237  Rashaud Marshall          =  +0.62      241  |   -0.25 1960 |   +0.87  724 |   -3.65 1926 |  Austin Peay
1238  Tianhao (Howie) Wu        =  +0.62      129  |   +0.18 1503 |   +0.44 1142 |  -15.27 2845 |  Mississippi Val.
1239  Brennan Miller            =  +0.62      241  |   +0.98  752 |   -0.36 2030 |   -2.48 1819 |  SIUE
1240  Bryce Heard               =  +0.62      259  |   +0.07 1620 |   +0.54 1015 |   +9.76  734 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Jaheem Webber             =  +0.61      226  |   +0.36 1307 |   +0.25 1354 |   +7.37  924 |  Southern Ill.
1242  Nehemiah Pollard          =  +0.61       94  |   +0.62 1040 |   -0.01 1671 |   +3.27 1292 |  Portland St.
1243  Darius Adams              =  +0.61      198  |   -0.50 2190 |   +1.12  547 |  +11.51  584 |  NC State
1244  Ty Pence                  =  +0.61      218  |   +0.01 1688 |   +0.60  963 |   +7.55  908 |  Akron
1245  Ali Assran                =  +0.61      152  |   -0.35 2049 |   +0.96  665 |   -4.89 2035 |  Cal Poly
1246  Alonzo Clawson-Smith      =  +0.61      207  |   +0.80  894 |   -0.19 1850 |   -8.21 2354 |  Southeast Mo. St.
1247  Kareem Thomas             =  +0.61      110  |   -1.29 2810 |   +1.90  154 |  +15.35  372 |  Seton Hall
1248  Shane Blakeney            =  +0.61      129  |   +0.55 1108 |   +0.05 1596 |  +11.04  622 |  South Carolina
1249  Manie Joses               =  +0.60      115  |   -0.70 2356 |   +1.31  439 |   +5.94 1038 |  Hawaii
1250  Kris Parker               =  +0.60      158  |   -1.31 2826 |   +1.91  150 |   +8.57  828 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Jacob Bascom              =  +0.60      147  |   -0.90 2522 |   +1.49  324 |   -2.18 1785 |  Central Mich.
1252  Maksim Brnovic            =  +0.59      184  |   +1.18  612 |   -0.58 2277 |  +10.94  632 |  Arizona
1253  Noah Feddersen            =  +0.59      266  |   -0.81 2451 |   +1.41  381 |   +4.67 1144 |  Colorado
1254  Benny Gealer              =  +0.59      303  |   +0.98  754 |   -0.39 2051 |   +5.91 1042 |  UIC
1255  Jamarion Davis-Fleming    =  +0.59      104  |   -0.94 2561 |   +1.53  302 |   +5.76 1054 |  Alabama
1256  Deywilk Tavarez           =  +0.59      128  |   +1.12  647 |   -0.53 2210 |   -3.76 1939 |  Hofstra
1257  Jaylen Fenner             =  +0.59      354  |   -0.10 1798 |   +0.69  880 |   +3.87 1236 |  Louisiana Tech
1258  Dwayne Aristode           =  +0.59      172  |   +1.29  543 |   -0.70 2392 |   +5.73 1056 |  Oregon
1259  Josiah Cunningham         =  +0.59      246  |   +0.96  770 |   -0.37 2036 |   +7.99  871 |  Columbia
1260  Elidjah Savane            =  +0.59      261  |   -0.78 2423 |   +1.37  394 |   -0.76 1641 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Fabian Flores             =  +0.58      193  |   -0.50 2185 |   +1.08  579 |   +9.10  788 |  DePaul
1262  Armon Almuttar            =  +0.58      105  |   +0.07 1621 |   +0.51 1052 |   -2.58 1831 |  Northwestern St.
1263  Ylan Esso Essis           =  +0.58      274  |   -0.10 1802 |   +0.68  890 |   +6.27 1003 |  UC Davis
1264  Brandon Fussell           =  +0.58      148  |   +0.37 1297 |   +0.21 1395 |   +1.29 1452 |  Samford
1265  Jabez Jenkins             =  +0.58      272  |   -0.85 2492 |   +1.43  364 |   +3.38 1278 |  Belmont
1266  Alton Hamilton IV         =  +0.58      302  |   -0.00 1704 |   +0.58  976 |   -7.21 2253 |  Eastern Wash.
1267  Boogie Fland              =  +0.58      122  |   +0.17 1511 |   +0.41 1171 |   +3.91 1228 |  Florida
1268  Tyler Harris              =  +0.58      156  |   -0.73 2374 |   +1.30  441 |   +1.54 1430 |  UNLV
1269  Langston Redfield         =  +0.58      138  |   +0.40 1264 |   +0.17 1429 |   +4.03 1216 |  UC Irvine
1270  Aidan Cammann             =  +0.57      184  |   +0.39 1280 |   +0.19 1420 |   +9.30  767 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Tristan Burth             =  +0.57      237  |   -0.61 2270 |   +1.18  511 |   -3.42 1898 |  New Haven
1272  Tijan Saine Jr.           =  +0.57      339  |   +0.98  757 |   -0.41 2086 |   +1.00 1484 |  FIU
1273  Jay Rodgers               =  +0.57      101  |   +0.15 1529 |   +0.42 1159 |   +9.32  762 |  Penn St.
1274  Gediminas Alisas          =  +0.57      207  |   +1.43  463 |   -0.86 2531 |   +3.12 1305 |  SFA
1275  Jaylen Alexander          =  +0.57      242  |   -1.41 2869 |   +1.98  134 |   -0.34 1604 |  Kansas St.
1276  Matt Bewley               =  +0.56      124  |   -0.64 2297 |   +1.21  498 |   -7.06 2236 |  LIU
1277  Trevian Carson            =  +0.56      131  |   +0.01 1700 |   +0.55 1005 |  +12.94  494 |  Cincinnati
1278  Malick Diallo             =  +0.56      152  |   -0.91 2537 |   +1.47  332 |   +3.85 1237 |  Loyola Chicago
1279  Christian Doerr           =  +0.56      231  |   -0.14 1832 |   +0.70  873 |   +6.58  976 |  Towson
1280  Brayden Young             =  +0.56      230  |   -0.91 2535 |   +1.47  335 |   -0.31 1600 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Luke Rasmussen            =  +0.55      267  |   +0.08 1617 |   +0.48 1094 |   +4.23 1196 |  Marshall
1282  Josiah Sanders            =  +0.55      312  |   +0.83  873 |   -0.28 1935 |   +5.50 1080 |  Colorado
1283  Jamari Phillips           =  +0.55      275  |   -0.19 1898 |   +0.75  825 |   -1.64 1725 |  Washington St.
1284  Alliou Fall               =  +0.55      197  |   -0.47 2161 |   +1.03  616 |   +0.81 1501 |  Iona
1285  Caleb Hollenbeck          =  +0.55      213  |   +1.07  680 |   -0.52 2200 |   +6.42  990 |  Tennessee Tech
1286  Nes Emeneke               =  +0.55      161  |   -0.03 1726 |   +0.57  983 |   +4.62 1152 |  UC Irvine
1287  Damien Mayo Jr.           =  +0.55      325  |   +0.37 1300 |   +0.18 1423 |   +6.39  994 |  Southern Ill.
1288  Jayden Riley              =  +0.55      114  |   +0.03 1669 |   +0.52 1046 |   -0.70 1633 |  SIUE
1289  Ty-Laur Johnson           =  +0.55      265  |   -0.90 2525 |   +1.45  349 |   +0.59 1524 |  Tennessee St.
1290  Nic Codie                 =  +0.54      161  |   -0.74 2386 |   +1.29  452 |   +8.45  834 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Christian Martin          =  +0.54      127  |   -0.34 2044 |   +0.88  715 |   +4.13 1208 |  Massachusetts
1292  Johnny Kinziger           =  +0.54      385  |   +1.11  654 |   -0.56 2256 |   +1.65 1421 |  Illinois St.
1293  Frederik Erichsen         =  +0.54      247  |   -0.45 2138 |   +0.99  643 |   -3.72 1935 |  Radford
1294  Terry McMorris            =  +0.54      204  |   -0.67 2327 |   +1.21  492 |   +4.69 1140 |  San Diego
1295  Amael L'Etang             =  +0.54      310  |   -0.15 1840 |   +0.69  883 |   +4.63 1148 |  Dayton
1296  Nolan Winter              =  +0.54      278  |   -0.01 1714 |   +0.56 1003 |   +3.01 1311 |  Wisconsin
1297  Braelon Green             =  +0.54      317  |   -0.82 2456 |   +1.36  411 |   +2.14 1381 |  Eastern Mich.
1298  Isaiah Brown              =  +0.54      152  |   +0.17 1510 |   +0.37 1214 |   +2.89 1321 |  Howard
1299  Ashton Simmons            =  +0.54      101  |   +0.68  993 |   -0.15 1810 |   +6.50  985 |  SFA
1300  Kany Musungay Tchanda     =  +0.54      136  |   +0.78  913 |   -0.24 1901 |   +0.41 1548 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Jibbe Sicking             =  +0.53      295  |   -0.97 2597 |   +1.50  321 |   +3.12 1303 |  Kansas City
1302  Eli Herbert               =  +0.53      283  |   +1.49  429 |   -0.96 2610 |   +3.93 1225 |  Liberty
1303  Isaiah Sutherland         =  +0.53      203  |   +0.45 1219 |   +0.08 1560 |   -2.25 1792 |  Green Bay
1304  Tajuan Simpkins           =  +0.53      233  |   +1.51  417 |   -0.99 2628 |   +8.29  845 |  Mississippi St.
1305  Olivier Rioux             =  +0.53      176  |   +0.33 1336 |   +0.19 1411 |   +3.59 1258 |  UC Irvine
1306  Ryan Kalambay             =  +0.52      144  |   -0.96 2594 |   +1.49  325 |   +7.73  897 |  St. Bonaventure
1307  Josh Omojafo              =  +0.52      252  |   +1.13  640 |   -0.61 2313 |   +7.25  932 |  South Fla.
1308  Chad Cook                 =  +0.52      142  |   -1.17 2747 |   +1.69  229 |   +3.93 1224 |  Richmond
1309  Joe Sayler                =  +0.52      310  |   +1.31  531 |   -0.79 2468 |   +5.22 1103 |  South Dakota St.
1310  Anquan Boldin Jr.         =  +0.52      225  |   +0.54 1113 |   -0.03 1687 |   -7.11 2240 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Spencer Ahrens            =  +0.52      344  |   +1.59  380 |   -1.08 2697 |   +8.74  819 |  Boise St.
1312  Jack Browder              =  +0.51      193  |   +1.00  733 |   -0.49 2172 |   -0.03 1580 |  Campbell
1313  Jeremiah Johnson          =  +0.51      180  |   +0.37 1294 |   +0.14 1464 |   +7.48  914 |  Tulsa
1314  Ognjen Stankovic          =  +0.50      286  |   +0.13 1546 |   +0.37 1205 |   -2.96 1859 |  Manhattan
1315  Bo Ogden                  =  +0.50      134  |   -0.20 1916 |   +0.71  855 |  +18.85  218 |  Texas
1316  Mason Ritter              =  +0.50      289  |   +1.00  730 |   -0.50 2180 |   +6.26 1004 |  Columbia
1317  James Brown               =  +0.50      332  |   +0.11 1564 |   +0.39 1188 |   +1.46 1434 |  Howard
1318  Carter Bjerke             =  +0.50      363  |   +0.74  944 |   -0.24 1895 |   +4.93 1121 |  St. Thomas (MN)
1319  De'Ante Green             =  +0.50      304  |   +0.54 1116 |   -0.04 1705 |   +6.56  981 |  Tennessee Tech
1320  Brock Vice                =  +0.50      287  |   +1.01  720 |   -0.51 2191 |   -1.17 1680 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Xander Pintelon           =  +0.50      200  |   -0.26 1967 |   +0.76  811 |   +9.63  738 |  Wake Forest
1322  Dominykas Daubaris        =  +0.50      146  |   +1.16  622 |   -0.66 2356 |   +8.90  807 |  California
1323  Kevon Vanderhorst         =  +0.50      448  |   -0.66 2312 |   +1.16  523 |   -0.63 1629 |  Iona
1324  Jorke Aav                 =  +0.50      206  |   -0.20 1910 |   +0.70  866 |   +1.21 1465 |  Longwood
1325  Kamden McGilveary         =  +0.50      181  |   +0.48 1182 |   +0.02 1633 |   -5.66 2112 |  Ball St.
1326  Federico Grani            =  +0.50      123  |   +0.01 1689 |   +0.49 1085 |   +9.47  750 |  New Mexico
1327  Myles Walker              =  +0.50      121  |   -0.25 1951 |   +0.74  828 |   +6.59  975 |  Nevada
1328  Josiah Moore              =  +0.49      302  |   -0.28 1988 |   +0.77  802 |   +3.14 1298 |  Tulane
1329  Isaiah Abraham            =  +0.49      289  |   +0.44 1228 |   +0.05 1598 |   +1.22 1462 |  Kansas St.
1330  Kaia Isaac                =  +0.49      252  |   -0.84 2483 |   +1.33  424 |   -3.81 1942 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Parker Jones              =  +0.49      286  |   +1.00  737 |   -0.50 2185 |   -3.55 1914 |  Colgate
1332  Paulius Narvilas          =  +0.49      249  |   +0.77  924 |   -0.28 1934 |   +2.12 1384 |  VMI
1333  Jeff Nwankwo              =  +0.49      315  |   -0.22 1924 |   +0.70  858 |   -3.41 1897 |  Youngstown St.
1334  Cooper Schwieger          =  +0.49      157  |   -0.35 2051 |   +0.84  751 |  +13.82  436 |  Florida St.
1335  Brady MacAdams            =  +0.49      100  |   -0.36 2053 |   +0.84  749 |   +2.37 1365 |  Marist
1336  Zion Ibekwe               =  +0.49       97  |   +0.55 1110 |   -0.06 1715 |   -1.26 1690 |  Hampton
1337  Josh Smith                =  +0.49      250  |   +0.95  784 |   -0.46 2145 |   -4.62 2011 |  Southern Ind.
1338  Harrison Beauchamp        =  +0.49      100  |   +0.88  834 |   -0.40 2066 |   -5.49 2092 |  Central Ark.
1339  Andrew Hilman             =  +0.48      319  |   +0.24 1442 |   +0.25 1362 |   +2.93 1316 |  San Francisco
1340  Nyk Lewis                 =  +0.48      301  |   +0.96  767 |   -0.48 2168 |   +9.27  770 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Isaiah Mbeng              =  +0.48      214  |   +0.17 1512 |   +0.31 1283 |   -2.00 1765 |  Elon
1342  Isaac Celiscar            =  +0.48      257  |   -0.06 1754 |   +0.54 1019 |   +9.88  721 |  Baylor
1343  Jayce Nathaniel           =  +0.48      227  |   +0.40 1265 |   +0.08 1556 |   +4.90 1123 |  UIC
1344  Tom House                 =  +0.48      325  |   +1.24  579 |   -0.76 2441 |   +7.43  916 |  Furman
1345  Devon Pryor               =  +0.47      256  |   -0.55 2219 |   +1.02  618 |   -3.12 1881 |  UTRGV
1346  Yoav Berman               =  +0.47      330  |   +0.47 1191 |   +0.00 1660 |   +7.21  941 |  Duquesne
1347  Jeremy Elyzee             =  +0.47      330  |   +1.30  536 |   -0.83 2497 |   +0.49 1540 |  UAB
1348  Darius Ratliff            =  +0.47      251  |   -0.22 1927 |   +0.69  878 |  +15.60  352 |  Southern California
1349  Howie Keene               =  +0.47      200  |   +0.31 1359 |   +0.16 1451 |   -2.03 1771 |  Montana St.
1350  Kam Burton                =  +0.47      257  |   +1.81  288 |   -1.34 2884 |   -1.03 1667 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Ben Oosterbaan            =  +0.47      196  |   -0.28 1989 |   +0.75  824 |   +8.16  857 |  San Francisco
1352  Bradyn Hubbard            =  +0.46      243  |   +1.21  596 |   -0.74 2427 |   -2.69 1836 |  Little Rock
1353  Je'Shawn Stevenson        =  +0.46      369  |   +0.45 1217 |   +0.01 1643 |   +2.13 1383 |  North Texas
1354  Massamba Diop             =  +0.46      262  |   +1.25  571 |   -0.78 2461 |   +6.56  980 |  Gonzaga
1355  Brendan Coyle             =  +0.46      402  |   +0.10 1575 |   +0.36 1225 |   +5.34 1093 |  Siena
1356  Trey Williams Jr          =  +0.46      131  |   +0.28 1403 |   +0.19 1421 |   +0.93 1492 |  Missouri St.
1357  Chase Martin              =  +0.46      212  |   -0.02 1716 |   +0.48 1099 |   -2.02 1769 |  Oral Roberts
1358  Danny Carbuccia           =  +0.46      318  |   -1.12 2705 |   +1.58  278 |   +2.71 1338 |  Massachusetts
1359  Mikehi Williams           =  +0.46      180  |   +0.93  799 |   -0.47 2155 |   +3.50 1267 |  Cornell
1360  AJ Storr                  =  +0.46       93  |   -0.04 1740 |   +0.50 1064 |   -1.27 1691 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  JT Pettigrew              =  +0.45      281  |   +0.71  973 |   -0.25 1915 |   +4.25 1193 |  Valparaiso
1362  BJ Ward                   =  +0.45      368  |   +0.44 1236 |   +0.02 1642 |   +2.19 1375 |  ETSU
1363  Rahmir Barno              =  +0.45      171  |   +1.27  554 |   -0.82 2494 |   -1.99 1761 |  UC San Diego
1364  Chandler Watts            =  +0.45      158  |   +0.41 1260 |   +0.04 1610 |   -4.73 2020 |  Southern Miss.
1365  Dace Pleasant             =  +0.45      184  |   -0.91 2534 |   +1.36  403 |   -7.38 2270 |  Omaha
1366  TJ Power                  =  +0.45      400  |   +0.44 1235 |   +0.01 1649 |   +2.41 1362 |  Penn
1367  Marcus Adams Jr.          =  +0.45      115  |   -1.20 2764 |   +1.64  246 |   +2.86 1322 |  Hawaii
1368  Baye Fall                 =  +0.45      122  |   +0.07 1619 |   +0.37 1207 |   +2.71 1335 |  Fresno St.
1369  Jaiun Simon               =  +0.44      129  |   -0.21 1919 |   +0.65  911 |   +7.83  889 |  Dayton
1370  Quintero Barnett          =  +0.44      342  |   -0.15 1844 |   +0.59  970 |   -1.09 1673 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Karl Poom                 =  +0.44      166  |   +0.91  811 |   -0.47 2152 |   -5.15 2063 |  North Dakota St.
1372  Jevon Porter              =  +0.44      368  |   +0.83  871 |   -0.39 2054 |   +0.89 1495 |  LMU (CA)
1373  Landon Clark              =  +0.44      273  |   +0.52 1142 |   -0.07 1735 |   +0.67 1517 |  Princeton
1374  TreVaun Clark             =  +0.44      126  |   -0.08 1773 |   +0.52 1041 |   +0.00 1576 |  UT Arlington
1375  Connor Dubsky             =  +0.44      234  |   +1.73  318 |   -1.30 2851 |   -3.96 1955 |  UNC Asheville
1376  Owen Larson               =  +0.44      379  |   -0.09 1792 |   +0.53 1033 |   +1.21 1464 |  Drake
1377  Isaiah Malone             =  +0.43      161  |   +0.76  929 |   -0.32 1991 |   +3.09 1307 |  UCF
1378  Kenyon DeMuynck           =  +0.43      241  |   +0.56 1101 |   -0.13 1797 |   -8.58 2384 |  Idaho St.
1379  Lazar Djokovic            =  +0.43      294  |   -0.11 1808 |   +0.54 1020 |   +9.06  794 |  VCU
1380  Papa Amadou Kante         =  +0.43      211  |   +0.79  907 |   -0.36 2026 |   -2.04 1773 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Jabri Fitzpatrick         =  +0.42      282  |   +0.14 1536 |   +0.28 1332 |   +2.13 1382 |  Eastern Mich.
1382  Terrance Ford Jr.         =  +0.42      109  |   -1.15 2737 |   +1.57  279 |   -0.06 1581 |  UNLV
1383  Jeremiah Davis            =  +0.42      227  |   +1.60  374 |   -1.18 2778 |   -3.56 1917 |  Montana St.
1384  Dorian Finister           =  +0.42      241  |   -0.60 2262 |   +1.02  621 |   +5.80 1052 |  Charlotte
1385  Dallas Gardner            =  +0.42      460  |   +0.44 1227 |   -0.02 1685 |   -1.96 1757 |  Ga. Southern
1386  James Morrow              =  +0.42      212  |   -0.01 1710 |   +0.42 1156 |  -11.11 2593 |  Jacksonville
1387  Noah Lewis                =  +0.41      155  |   +0.76  925 |   -0.35 2016 |  +10.50  671 |  Wright St.
1388  Kai Simpson               =  +0.41      301  |   +0.33 1330 |   +0.07 1565 |   -5.87 2138 |  Northwestern St.
1389  Martin Giant              =  +0.41      148  |   +0.93  795 |   -0.52 2203 |   -5.06 2056 |  UNC Greensboro
1390  Abdullah Ahmed            =  +0.40      197  |   -1.48 2906 |   +1.88  164 |   +0.98 1488 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Josh Goodwin              =  +0.40      116  |   +0.11 1569 |   +0.30 1307 |   +1.08 1479 |  Northeastern
1392  Ilia Ermakov              =  +0.40      333  |   +0.56 1104 |   -0.15 1814 |   +8.46  832 |  St. Bonaventure
1393  Cobi Campbell             =  +0.40      127  |   +1.58  389 |   -1.19 2780 |   +6.05 1025 |  Liberty
1394  DUG.MCDANIEL              =  +0.40       93  |   -0.30 2019 |   +0.70  865 |  +10.73  650 |  Pacific
1395  Jeremiah Jones            =  +0.40      249  |   +0.50 1162 |   -0.10 1759 |   +7.12  949 |  Lamar University
1396  Armandas Bancevicius      =  +0.40      142  |   +0.23 1446 |   +0.16 1445 |   +2.27 1372 |  UT Martin
1397  Aleksa Dimitrijevic       =  +0.39      100  |   +0.34 1329 |   +0.06 1591 |   +8.09  867 |  Tulsa
1398  Tim Franks                =  +0.39      302  |   +0.30 1381 |   +0.10 1526 |   +3.94 1221 |  St. Thomas (MN)
1399  Sam Wright                =  +0.39      245  |   +0.56 1098 |   -0.17 1829 |   -2.73 1843 |  Colgate
1400  Jacob Meyer               =  +0.39      464  |   +0.11 1566 |   +0.28 1328 |   +0.99 1487 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Oliver Kanden             =  +0.39      139  |   +0.94  788 |   -0.55 2231 |   +2.65 1343 |  Pepperdine
1402  Kyle Evans                =  +0.39      159  |   -0.44 2125 |   +0.83  760 |   +9.01  799 |  NC State
1403  Jaylen Harrell            =  +0.39      338  |   +1.40  479 |   -1.01 2646 |   -3.74 1936 |  Washington St.
1404  Jaden Tengan              =  +0.39      322  |   +1.96  242 |   -1.57 2994 |   -5.78 2127 |  Long Beach St.
1405  Riley Massey              =  +0.39      363  |   +1.28  549 |   -0.89 2551 |   -5.67 2114 |  North Dakota St.
1406  Jayden Pretty             =  +0.39      111  |   +0.08 1609 |   +0.31 1285 |   +0.76 1508 |  South Carolina St.
1407  Makhan Diouf              =  +0.38      161  |   -0.26 1964 |   +0.64  928 |   -2.23 1791 |  Lindenwood
1408  Joshua Skinner            =  +0.38      205  |   -1.55 2946 |   +1.93  148 |   -8.60 2386 |  LIU
1409  Trevon Payton             =  +0.38      287  |   -0.98 2604 |   +1.36  406 |   -2.71 1840 |  Bradley
1410  Nick Allen                =  +0.37      123  |   -0.03 1729 |   +0.40 1175 |   +4.22 1197 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Ryan Agarwal              =  +0.37      256  |   -0.25 1950 |   +0.62  947 |   +4.38 1178 |  Loyola Chicago
1412  Ethan Lin                 =  +0.37      202  |   +1.15  628 |   -0.78 2462 |   +2.77 1330 |  Penn
1413  Jaziah Harper             =  +0.36      186  |   +1.77  306 |   -1.40 2922 |   -5.20 2068 |  North Dakota St.
1414  Youssouf Singare          =  +0.36      219  |   -1.53 2937 |   +1.89  157 |  -14.61 2815 |  Wagner
1415  Tayshawn Comer            =  +0.36      267  |   -0.79 2424 |   +1.14  533 |   +2.59 1347 |  Washington
1416  Jaxson Terry              =  +0.36      127  |   +0.63 1036 |   -0.27 1930 |   +3.76 1242 |  Boston U.
1417  Kiyan Anthony             =  +0.36      247  |   -0.57 2244 |   +0.93  684 |  +12.28  534 |  Syracuse
1418  Zach Kinziger             =  +0.36      134  |   +0.65 1020 |   -0.29 1948 |   +3.89 1232 |  Wisconsin
1419  Chace Holley              =  +0.36      184  |   -0.48 2172 |   +0.84  752 |   +4.81 1130 |  San Diego
1420  Dayton Forsythe           =  +0.35      157  |   +0.50 1160 |   -0.14 1807 |   +9.91  719 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Jaden Steppe              =  +0.35      196  |   +0.70  981 |   -0.34 2006 |   -2.89 1854 |  Montana St.
1422  Nathan Kirk               =  +0.35      214  |   +0.73  954 |   -0.37 2035 |   -0.38 1609 |  Iona
1423  Jamie Kaiser, Jr.         =  +0.35      373  |   +0.66 1009 |   -0.31 1973 |   +3.43 1275 |  Richmond
1424  Dayan Nessah              =  +0.35      247  |   -0.11 1807 |   +0.46 1118 |   +6.05 1023 |  Loyola Chicago
1425  Damarien Yates            =  +0.35      140  |   -0.50 2186 |   +0.85  744 |   -6.22 2160 |  North Ala.
1426  Josiah Shackelford        =  +0.35      283  |   +1.39  484 |   -1.04 2671 |   +2.85 1323 |  Bowling Green
1427  Ashton Reynolds           =  +0.34      174  |   -0.26 1965 |   +0.60  961 |   -7.11 2241 |  Central Conn. St.
1428  Josiah Johnson            =  +0.34      211  |   -0.29 1996 |   +0.63  942 |   +3.38 1280 |  UC Irvine
1429  Evan Stinson              =  +0.34      194  |   -0.91 2531 |   +1.25  471 |   +4.56 1161 |  Stanford
1430  Kaleb Popotte             =  +0.34       94  |   -0.74 2385 |   +1.08  584 |   -9.05 2431 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Tyler King                =  +0.33      166  |   -1.03 2643 |   +1.37  397 |   +1.23 1457 |  SIUE
1432  Isaac Davis               =  +0.33      236  |   +0.32 1352 |   +0.02 1641 |   -0.16 1591 |  Utah Valley
1433  Benicio Leons             =  +0.33      213  |   -0.08 1779 |   +0.41 1165 |   -6.56 2189 |  Stonehill
1434  Luke Isaak                =  +0.33       98  |   -0.29 2006 |   +0.62  943 |   +6.48  986 |  UC Irvine
1435  Rickey Ballard            =  +0.33      363  |   +0.22 1456 |   +0.11 1506 |   -2.33 1807 |  Queens (NC)
1436  Tyran Mason               =  +0.33      359  |   +0.08 1612 |   +0.25 1356 |   +2.94 1315 |  ETSU
1437  Paul Jones III            =  +0.33      250  |   -0.20 1905 |   +0.53 1036 |   +5.05 1115 |  James Madison
1438  Austin Williford          =  +0.33      248  |   -0.92 2542 |   +1.24  472 |   +9.37  756 |  Saint Joseph's
1439  Izaiah Pasha              =  +0.33      230  |   -0.24 1946 |   +0.57  989 |   +7.32  929 |  Duquesne
1440  Elijah Gertrude           =  +0.32      218  |   -0.24 1945 |   +0.57  990 |  +13.93  425 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Damarion Winston          =  +0.32      122  |   -1.09 2681 |   +1.41  380 |   -4.92 2041 |  A&M-Corpus Christi
1442  Troy Plumtree             =  +0.32      163  |   +2.05  213 |   -1.73 3050 |   -5.45 2088 |  Cal Poly
1443  Izan Almansa              =  +0.32      238  |   -0.81 2453 |   +1.14  536 |   +3.88 1234 |  Gonzaga
1444  Tolu Samuels              =  +0.32      100  |   +0.35 1319 |   -0.03 1690 |   +9.54  744 |  NIU
1445  Tahlan Pettway            =  +0.32      367  |   +1.10  657 |   -0.78 2457 |   +7.04  952 |  UNCW
1446  Krisnan-Cole Ioane        =  +0.32      225  |   -0.41 2102 |   +0.73  840 |  -11.58 2630 |  UIW
1447  Jamal Sumlin              =  +0.32      250  |   +0.61 1053 |   -0.29 1946 |   +0.55 1530 |  Kent St.
1448  Salim London              =  +0.32      382  |   +0.66 1010 |   -0.34 2005 |   -0.33 1603 |  UAB
1449  Charles Johnston          =  +0.31      299  |   +1.07  679 |   -0.75 2434 |   +6.76  964 |  Furman
1450  Julian Bowie              =  +0.31      203  |   +1.02  717 |   -0.71 2396 |   +6.53  984 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Dominykas Pleta           =  +0.31      192  |   -0.30 2012 |   +0.61  955 |  +12.34  527 |  Iowa St.
1452  Timotej Malovec           =  +0.31      233  |   +1.00  732 |   -0.69 2382 |   -2.06 1776 |  Kansas St.
1453  Tristan Hankins           =  +0.31      326  |   +0.72  955 |   -0.42 2095 |   -2.27 1798 |  UT Arlington
1454  Tiefing Diawara           =  +0.31      128  |   +1.63  363 |   -1.33 2871 |   +6.53  983 |  South Fla.
1455  Timoty van der Knaap      =  +0.30      194  |   -0.99 2609 |   +1.29  445 |   -2.54 1826 |  Bradley
1456  DANIEL.JAMES              =  +0.30      162  |   -0.85 2491 |   +1.15  527 |   -1.96 1756 |  Central Conn. St.
1457  Xavier Amos               =  +0.30      143  |   -0.61 2279 |   +0.91  695 |   +6.44  988 |  Loyola Chicago
1458  Aidan Rice                =  +0.30      249  |   +0.50 1157 |   -0.20 1865 |   -1.82 1742 |  UC Riverside
1459  Caleb Steger              =  +0.30      102  |   +0.68  999 |   -0.38 2042 |  +10.28  691 |  Texas St.
1460  Jason Fontenet II         =  +0.30      299  |   +0.41 1259 |   -0.11 1774 |   +9.10  789 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Sayon Keita               =  +0.30      255  |   +0.22 1452 |   +0.07 1569 |   +1.35 1446 |  North Carolina
1462  Gasper Kocevar            =  +0.30      107  |   -0.10 1799 |   +0.39 1183 |   +3.74 1244 |  Howard
1463  Jazz Gardner              =  +0.29      149  |   -0.71 2366 |   +1.00  633 |   +7.02  954 |  Saint Mary's (CA)
1464  Tony Williams             =  +0.29      294  |   +0.14 1535 |   +0.15 1461 |   +2.05 1390 |  Fairfield
1465  Dillon Tingler            =  +0.29      201  |   -0.69 2349 |   +0.98  649 |   -1.41 1702 |  Drexel
1466  Will McClendon            =  +0.29      271  |   +0.98  753 |   -0.69 2381 |   +4.49 1167 |  Pepperdine
1467  Matt Dann                 =  +0.29      138  |   -0.17 1873 |   +0.46 1119 |   -3.11 1880 |  Sam Houston
1468  Michael Walz              =  +0.28      232  |   +0.17 1508 |   +0.11 1501 |   +5.63 1062 |  Charlotte
1469  Antonio Dorn              =  +0.28      113  |   +0.24 1433 |   +0.04 1613 |   +9.06  792 |  Wake Forest
1470  Jaxon Prunty              =  +0.28      159  |   -0.00 1705 |   +0.29 1319 |   -6.46 2182 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Dallas Hobbs              =  +0.28      207  |   +0.03 1665 |   +0.25 1357 |   +0.55 1528 |  Rice
1472  Anton Strelnikov          =  +0.28      172  |   -0.01 1713 |   +0.30 1305 |   +1.39 1441 |  Dartmouth
1473  Kareem Stagg              =  +0.28      243  |   +1.95  246 |   -1.67 3030 |   +7.24  934 |  Georgia
1474  Trap Johnson              =  +0.28      266  |   -0.39 2079 |   +0.67  898 |   +1.32 1447 |  VMI
1475  Bryce Ruglass Dortch      =  +0.28      136  |   -0.14 1839 |   +0.43 1151 |   +9.23  778 |  Notre Dame
1476  Marvin Christie III       =  +0.28      100  |   -0.23 1932 |   +0.51 1058 |   -0.91 1653 |  Jacksonville St.
1477  Elijah Saunders           =  +0.27      164  |   +0.89  828 |   -0.62 2321 |   +3.87 1235 |  Providence
1478  Jasai Miles               =  +0.27      377  |   -0.18 1883 |   +0.45 1121 |   +0.52 1534 |  LMU (CA)
1479  Rytis Petraitis           =  +0.27      136  |   -0.03 1734 |   +0.31 1290 |   +6.35  998 |  New Mexico
1480  Travis Perry              =  +0.27      149  |   +0.37 1295 |   -0.10 1762 |   +7.05  951 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Uriah Tenette             =  +0.27      340  |   +0.31 1358 |   -0.04 1706 |   +5.52 1077 |  New Mexico
1482  Jarne Elouna Eyenga       =  +0.27      136  |   +1.27  557 |   -1.00 2637 |   +0.48 1542 |  Rice
1483  Yaroslav Nikonov          =  +0.27      316  |   +0.57 1083 |   -0.31 1966 |   -1.94 1754 |  Portland St.
1484  Sam Walters               =  +0.27      206  |   +0.33 1337 |   -0.06 1719 |   -3.32 1889 |  Troy
1485  Dennis Parker, Jr.        =  +0.26      124  |   +0.86  851 |   -0.60 2305 |   +7.86  886 |  Kansas
1486  DeMarco Johnson           =  +0.26      106  |   +0.10 1585 |   +0.16 1447 |   +5.80 1050 |  Marshall
1487  Mekai Johnson             =  +0.26      127  |   -0.56 2237 |   +0.82  763 |   +7.19  944 |  Saint Joseph's
1488  Evan Ashe                 =  +0.26      174  |   -0.04 1737 |   +0.30 1303 |   -1.15 1678 |  Binghamton
1489  BB.WASHINGTON             =  +0.26      170  |   +0.39 1284 |   -0.13 1795 |   +3.66 1252 |  FGCU
1490  Owen Mackay               =  +0.25      323  |   +0.20 1477 |   +0.05 1599 |   -4.70 2019 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Troy Henderson            =  +0.25      126  |   +0.50 1159 |   -0.25 1906 |   +8.26  850 |  Tennessee
1492  Dean Shepherd             =  +0.25      149  |   +0.01 1684 |   +0.24 1375 |   +0.83 1499 |  Delaware St.
1493  CJ Beaumont               =  +0.25       97  |   -0.09 1787 |   +0.34 1247 |   +6.18 1012 |  Kennesaw St.
1494  Justin McBride            =  +0.25      110  |   +0.45 1222 |   -0.19 1856 |   +7.16  946 |  Kentucky
1495  Tylis Jordan              =  +0.25      391  |   +1.50  424 |   -1.25 2823 |   +4.26 1191 |  Georgia Tech
1496  Eric Parnell              =  +0.25      123  |   +0.69  984 |   -0.45 2125 |   +3.38 1281 |  Georgia St.
1497  Makhi Leach               =  +0.25      298  |   +1.50  423 |   -1.25 2824 |   +2.71 1336 |  Bowling Green
1498  Kaseem Watson             =  +0.25      330  |   +0.07 1625 |   +0.18 1426 |   +0.58 1525 |  East Carolina
1499  Zach Howell               =  +0.25      279  |   +0.76  926 |   -0.52 2196 |   +2.44 1361 |  Bowling Green
1500  Tristan Thompson          =  +0.24      293  |   -0.89 2520 |   +1.14  535 |   -3.43 1900 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Baboucarr Njie            =  +0.24      166  |   +0.25 1426 |   -0.01 1675 |   +1.11 1471 |  Temple
1502  Cameron Elwer             =  +0.24      256  |   +0.66 1011 |   -0.42 2093 |   +7.63  900 |  Furman
1503  Eren Banks                =  +0.24      179  |   +0.14 1541 |   +0.10 1522 |   +0.00 1577 |  App State
1504  Isaiah Wilks              =  +0.24      156  |   -0.61 2277 |   +0.85  739 |   -5.84 2134 |  Louisiana
1505  Ryan Hunt                 =  +0.24      135  |   +0.56 1102 |   -0.32 1986 |  +11.51  585 |  TCU
1506  Terrance Arceneaux        =  +0.24      159  |   +0.08 1604 |   +0.16 1453 |  +14.90  392 |  George Washington
1507  Kaden Tate                =  +0.24      173  |   -1.60 2971 |   +1.84  183 |   -6.21 2158 |  North Dakota St.
1508  Christian Alston          =  +0.23      185  |   +1.21  595 |   -0.98 2615 |   +0.75 1509 |  Tennessee St.
1509  Eian Elmer                =  +0.23      216  |   -0.33 2038 |   +0.56  994 |   +3.71 1248 |  Wisconsin
1510  Sean Cusano               =  +0.23      150  |   +0.95  786 |   -0.72 2410 |   +3.58 1259 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Bryce Quinet              =  +0.22      366  |   +0.75  935 |   -0.53 2212 |   +0.48 1541 |  Evansville
1512  Preston Turner            =  +0.22      139  |   -1.14 2723 |   +1.36  401 |   -1.49 1710 |  UTSA
1513  Elijah Garner             =  +0.22      200  |   +0.75  933 |   -0.54 2222 |   -9.36 2458 |  Idaho St.
1514  Erich Harding             =  +0.22      181  |   -1.62 2980 |   +1.84  186 |   +2.69 1341 |  Marshall
1515  Tylon Chatman             =  +0.21      224  |   -0.79 2434 |   +1.01  626 |   -3.34 1893 |  UNC Asheville
1516  Dragos Lungu              =  +0.21      325  |   +0.39 1276 |   -0.18 1835 |   +1.36 1445 |  Fresno St.
1517  Jack Graham               =  +0.21      274  |   -0.43 2120 |   +0.64  924 |   -1.61 1722 |  Marist
1518  Ponce James               =  +0.21      257  |   -1.40 2863 |   +1.61  260 |   +1.88 1404 |  N.C. A&T
1519  Devyn Martin              =  +0.21       93  |   -0.33 2037 |   +0.54 1025 |   -1.37 1699 |  Lipscomb
1520  Madison Durr              =  +0.21      314  |   -0.49 2176 |   +0.70  864 |   -9.81 2493 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Antoine Hurns             =  +0.21      168  |   -0.14 1829 |   +0.35 1241 |   +2.15 1379 |  N.C. A&T
1522  Chudi Dioramma            =  +0.21      182  |   +0.09 1600 |   +0.12 1487 |   +3.74 1245 |  CSU Bakersfield
1523  Alonzo Dodd               =  +0.21      279  |   +0.92  802 |   -0.72 2408 |   -7.64 2295 |  East Texas A&M
1524  Sebastian Mack            =  +0.21      302  |   +0.43 1243 |   -0.23 1883 |   -0.29 1599 |  UNLV
1525  RJ.YOUNG                  =  +0.20      108  |   -0.58 2253 |   +0.78  793 |   -2.97 1861 |  Central Ark.
1526  Edward Onyia              =  +0.20      169  |   -0.26 1969 |   +0.47 1103 |   -1.17 1682 |  Marist
1527  Bryson Wilson             =  +0.20      133  |   -0.36 2059 |   +0.56  996 |   -4.81 2025 |  Saint Peter's
1528  Jackson Hicke             =  +0.20      369  |   -0.17 1868 |   +0.37 1218 |   +0.01 1575 |  Princeton
1529  Will Occomy               =  +0.20       99  |   -1.32 2832 |   +1.52  309 |   -3.43 1901 |  Robert Morris
1530  Jhett Carter              =  +0.20      222  |   +0.63 1031 |   -0.43 2114 |   -1.86 1745 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Gavin Ripp                =  +0.20      336  |   +0.06 1629 |   +0.13 1474 |   +3.76 1241 |  Pacific
1532  K.J. Windham              =  +0.19      292  |   +0.16 1522 |   +0.04 1619 |   +6.00 1031 |  James Madison
1533  Dusan Makitan             =  +0.19      332  |   +1.05  693 |   -0.86 2523 |   +3.96 1219 |  Ohio
1534  Marvin McGhee IV          =  +0.19      177  |   +0.98  748 |   -0.79 2475 |  +10.07  707 |  UC Santa Barbara
1535  Hamad Mousa               =  +0.19      287  |   +0.88  837 |   -0.69 2380 |   -8.02 2330 |  Cal Poly
1536  Seven Spurlock            =  +0.19      150  |   +0.54 1119 |   -0.35 2019 |   +2.77 1331 |  Oregon
1537  Elijah Parker             =  +0.19      167  |   +0.10 1574 |   +0.08 1551 |   -3.81 1943 |  Central Conn. St.
1538  Dontae Russo-Nance        =  +0.19      189  |   -0.66 2310 |   +0.84  747 |   +6.60  974 |  Pepperdine
1539  Christian Williams        =  +0.19      283  |   +0.49 1171 |   -0.30 1959 |   -0.01 1579 |  Cal St. Fullerton
1540  Akbar Waheed III          =  +0.19       98  |   -0.62 2282 |   +0.81  774 |   +6.97  955 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Matt Mayock               =  +0.18      308  |   +0.99  740 |   -0.81 2483 |   -0.14 1589 |  American
1542  Josiah Parker             =  +0.18      235  |   +0.79  901 |   -0.61 2317 |   +8.44  836 |  Georgetown
1543  Mason Jones               =  +0.18      283  |   -1.55 2945 |   +1.73  213 |   -5.97 2144 |  Ball St.
1544  David Torresani           =  +0.18      111  |   -1.37 2853 |   +1.55  289 |   +9.36  757 |  San Diego St.
1545  Peyton White              =  +0.18      235  |   +0.39 1277 |   -0.21 1874 |   +7.52  911 |  Nevada
1546  Ethan Potter              =  +0.18      321  |   +0.10 1587 |   +0.08 1555 |   -5.42 2086 |  Utah Tech
1547  Isaiah Watts              =  +0.17      259  |   -0.06 1752 |   +0.23 1381 |   -3.65 1927 |  UTSA
1548  Jayden Williams           =  +0.17       97  |   -0.14 1836 |   +0.32 1274 |  -16.82 2927 |  Jackson St.
1549  Frank Oguche              =  +0.17      216  |   +0.57 1091 |   -0.40 2069 |   +4.61 1154 |  Charlotte
1550  Beckett Currie            =  +0.17      337  |   +0.36 1303 |   -0.19 1854 |   -3.40 1896 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Issac Williamson          =  +0.17      204  |   -1.15 2734 |   +1.32  434 |   -1.18 1683 |  UNLV
1552  Esyah Pippa-White         =  +0.16       95  |   +0.85  860 |   -0.68 2374 |   +8.77  818 |  Houston Christian
1553  Seydina N'Diaye           =  +0.16      209  |   -0.83 2470 |   +0.99  641 |   +1.11 1472 |  FIU
1554  Wei Lin                   =  +0.16      167  |   +0.03 1664 |   +0.13 1478 |   +5.26 1099 |  Oregon
1555  Daniel Ogunyemi           =  +0.16      267  |   +0.40 1269 |   -0.23 1891 |   -5.16 2064 |  Yale
1556  Louis OKeefe              =  +0.16      145  |   -0.82 2455 |   +0.98  657 |   +0.80 1502 |  Princeton
1557  Tucker Anderson           =  +0.16      163  |   -0.11 1810 |   +0.27 1339 |   -4.02 1957 |  Central Ark.
1558  Charlie Dimmock           =  +0.16       98  |   -0.29 1999 |   +0.45 1133 |   -5.71 2121 |  Denver
1559  Blake Forrest             =  +0.15      224  |   -0.27 1975 |   +0.42 1157 |   -4.36 1987 |  Colgate
1560  Chike Ndefo               =  +0.15      123  |   -2.18 3152 |   +2.34   74 |   +5.54 1073 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Grant Best                =  +0.15      346  |   -0.29 2003 |   +0.44 1135 |   +0.78 1505 |  Air Force
1562  BRAXTON.STACKER           =  +0.15      113  |   +0.08 1613 |   +0.07 1572 |   -9.16 2440 |  UNC Greensboro
1563  Jaden Alexander           =  +0.15      330  |   +0.42 1251 |   -0.28 1938 |   +2.64 1344 |  CSU Bakersfield
1564  Cal Liston                =  +0.14      107  |   +0.21 1461 |   -0.07 1726 |   +1.67 1419 |  VMI
1565  Dylan Benner              =  +0.14      180  |   +0.24 1432 |   -0.10 1756 |   -2.28 1802 |  Army West Point
1566  Turk Brown                =  +0.14      277  |   +1.24  575 |   -1.10 2714 |   +1.00 1486 |  FGCU
1567  Justin Bolis              =  +0.14      268  |   +0.09 1589 |   +0.05 1608 |   -7.73 2306 |  Omaha
1568  Levi Ball                 =  +0.14      200  |   -0.54 2215 |   +0.68  887 |   +5.42 1085 |  Kennesaw St.
1569  Brock McClure             =  +0.14      109  |   +0.86  852 |   -0.73 2416 |   +5.98 1034 |  Southern Ill.
1570  Mari Jordan               =  +0.14      238  |   -0.50 2181 |   +0.63  933 |  -11.81 2652 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Connor Teasley            =  +0.14      108  |   -0.15 1851 |   +0.29 1320 |  -12.52 2692 |  Bethune-Cookman
1572  Sean Jones                =  +0.13      408  |   +0.30 1373 |   -0.17 1823 |   -1.56 1715 |  Toledo
1573  Del Jones                 =  +0.13      103  |   -0.92 2547 |   +1.05  595 |   +8.10  864 |  Seton Hall
1574  Tre Powell                =  +0.13      142  |   +0.97  766 |   -0.84 2510 |  -13.87 2777 |  Alabama St.
1575  Tanner Hayhurst           =  +0.13      251  |   -0.92 2549 |   +1.05  598 |   +4.14 1204 |  Western Mich.
1576  Jayden Ndjigue            =  +0.13      132  |   -0.75 2398 |   +0.88  717 |   -1.25 1689 |  Massachusetts
1577  Victor Okojie             =  +0.12      374  |   +0.14 1542 |   -0.01 1680 |   -0.44 1612 |  UMass Lowell
1578  Clayton Parker            =  +0.12      305  |   +1.46  445 |   -1.33 2878 |   -7.27 2258 |  Morehead St.
1579  Reese Miller              =  +0.12      246  |   -0.55 2222 |   +0.67  897 |   +5.52 1076 |  UTEP
1580  Roberts Blums             =  +0.12      157  |   +0.47 1195 |   -0.35 2012 |   +1.62 1424 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Douglas Langford          =  +0.12      221  |   +0.18 1501 |   -0.06 1718 |   +5.72 1057 |  Columbia
1582  Deke Cooper Jr            =  +0.11      172  |   +0.57 1085 |   -0.46 2141 |   +1.38 1442 |  Army West Point
1583  Kayden Allen              =  +0.11      153  |   +0.51 1144 |   -0.40 2076 |   +1.95 1400 |  Georgia Tech
1584  Mikah Ballew              =  +0.10      271  |   +0.37 1302 |   -0.26 1922 |   -1.54 1713 |  CSUN
1585  Nate Malosa               =  +0.10      250  |   -1.24 2788 |   +1.34  418 |  -11.44 2620 |  Milwaukee
1586  Vice Zanki                =  +0.10      105  |   +0.17 1516 |   -0.07 1728 |   -2.72 1841 |  La Salle
1587  Christian Gibson          =  +0.09      318  |   +1.90  260 |   -1.80 3077 |   -5.04 2051 |  Utah Tech
1588  Noah Cleveland            =  +0.09      222  |   -0.75 2402 |   +0.85  745 |   +0.09 1569 |  Illinois St.
1589  Samson Reilly             =  +0.09      262  |   +1.89  264 |   -1.79 3074 |   -3.09 1878 |  Sacred Heart
1590  Victor Yimga Moukouri     =  +0.09      145  |   +0.48 1176 |   -0.39 2060 |   -3.20 1883 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Amir Taylor               =  +0.09      218  |   -0.20 1903 |   +0.28 1324 |   +3.29 1291 |  Kennesaw St.
1592  Jayden Harrington         =  +0.09      131  |   -1.02 2632 |   +1.11  559 |   -4.31 1986 |  Colgate
1593  Anthony Smith lll         =  +0.09      334  |   +2.59   96 |   -2.51 3199 |   -7.23 2255 |  Winthrop
1594  Ali Diouf                 =  +0.08      103  |   +1.00  735 |   -0.92 2577 |   -3.81 1944 |  Quinnipiac
1595  Aliou Maiga               =  +0.08      122  |   +0.26 1423 |   -0.18 1834 |   +7.49  913 |  Arkansas St.
1596  Darius Bivins             =  +0.08      331  |   +0.53 1125 |   -0.45 2138 |   +5.21 1104 |  Saint Mary's (CA)
1597  Zack Davidson             =  +0.08      196  |   +0.07 1622 |   +0.01 1652 |   +3.52 1266 |  Hawaii
1598  Felipe Patino             =  +0.07      223  |   -0.69 2344 |   +0.76  813 |   -7.67 2300 |  Stonehill
1599  Dominic Pangonis          =  +0.07      129  |   +0.39 1285 |   -0.31 1976 |  +10.17  697 |  Wright St.
1600  Abijah Franklin           =  +0.07      273  |   +0.76  931 |   -0.68 2376 |   +6.56  979 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Lenny Anigbata            =  +0.06      291  |   +0.06 1631 |   +0.00 1657 |   +2.60 1346 |  Chattanooga
1602  Josh Lowe                 =  +0.06      235  |   +0.29 1386 |   -0.23 1884 |   -5.68 2118 |  Eastern Ky.
1603  Sasa Ciani                =  +0.06      133  |   -0.28 1994 |   +0.34 1244 |   -7.79 2312 |  Sacramento St.
1604  Anthony Isaac Jr.         =  +0.06      237  |   -0.08 1780 |   +0.14 1462 |   -4.22 1977 |  Purdue Fort Wayne
1605  Obinna Ekezie Jr.         =  +0.06      180  |   -0.19 1900 |   +0.25 1358 |   +4.77 1135 |  Louisville
1606  Ose Okojie                =  +0.06      131  |   -0.66 2323 |   +0.72  843 |   +1.78 1409 |  Howard
1607  Dalton Scantlebury        =  +0.06      145  |   -0.05 1745 |   +0.11 1514 |   +2.17 1377 |  Penn
1608  Gioacchino Panzini        =  +0.05      119  |   -0.44 2130 |   +0.49 1077 |   +3.04 1309 |  Cornell
1609  Justus McNair             =  +0.05      218  |   +0.37 1296 |   -0.32 1979 |   +2.08 1388 |  Valparaiso
1610  Ne'quan Brown             =  +0.05      230  |   +0.99  747 |   -0.93 2586 |   -2.90 1855 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Peteris Pinnis            =  +0.05      146  |   +0.51 1145 |   -0.46 2148 |  +12.77  504 |  Oregon St.
1612  Ethan Croley              =  +0.05      266  |   +1.04  695 |   -1.00 2635 |   -3.60 1922 |  Jacksonville St.
1613  Victory Onuetu            =  +0.05      107  |   -1.29 2807 |   +1.33  423 |   +3.12 1306 |  Wisconsin
1614  Bradley Floyd             =  +0.05      235  |   -1.04 2647 |   +1.09  576 |   -5.14 2062 |  Austin Peay
1615  William Whorton           =  +0.04      121  |   +0.44 1230 |   -0.40 2067 |   +0.67 1516 |  Memphis
1616  Ernest Shelton            =  +0.04      250  |   +0.72  961 |   -0.68 2369 |  +10.95  630 |  Boston College
1617  Jamier Jones              =  +0.04      251  |   -0.02 1715 |   +0.06 1588 |   +4.66 1145 |  Missouri
1618  Courtland Muldrew         =  +0.04      114  |   -0.25 1961 |   +0.29 1314 |  +10.10  702 |  Georgia Tech
1619  Lucas Toukam              =  +0.04      277  |   +0.24 1431 |   -0.21 1870 |   -8.89 2420 |  Northern Ariz.
1620  Adrame Diongue            =  +0.04      143  |   -1.06 2665 |   +1.10  568 |   -5.35 2081 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Evan Boisdur              =  +0.03      259  |   +0.13 1547 |   -0.09 1749 |   -3.07 1874 |  Abilene Christian
1622  Cauã Pacheco              =  +0.03      250  |   -0.45 2142 |   +0.48 1091 |   -3.00 1865 |  Troy
1623  Jackson Holcombe          =  +0.03      337  |   -0.69 2343 |   +0.72  850 |   +1.44 1435 |  Utah
1624  Blake Nettles             =  +0.03      147  |   +0.46 1206 |   -0.43 2108 |  -14.36 2805 |  Jackson St.
1625  Ryan Zan                  =  +0.03      344  |   -0.45 2136 |   +0.47 1100 |   -2.11 1780 |  New Hampshire
1626  Daemar Kelly              =  +0.03       99  |   -0.25 1959 |   +0.28 1331 |   -8.51 2375 |  Mercyhurst
1627  Nate Guerengomba          =  +0.03      147  |   +0.74  945 |   -0.71 2405 |   -6.49 2185 |  Quinnipiac
1628  Mantas Kocanas            =  +0.02      103  |   +0.14 1540 |   -0.12 1789 |   +5.03 1117 |  California
1629  Bradey Henige             =  +0.02      269  |   +0.95  785 |   -0.93 2582 |   +0.38 1549 |  Fresno St.
1630  Kevin Paul Jr.            =  +0.02      177  |   +0.65 1022 |   -0.63 2331 |   -5.05 2053 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Wyatt DeGraaf             =  +0.01      107  |   +0.11 1567 |   -0.10 1750 |   -0.44 1611 |  Brown
1632  Zsombor Maronka           =  +0.01      119  |   +1.03  707 |   -1.01 2649 |  +11.01  625 |  St. John's (NY)
1633  Dallas Thomas             =  +0.01      250  |   -0.78 2422 |   +0.79  784 |   +0.53 1532 |  Clemson
1634  Tomas Valentiny           =  +0.01      136  |   -0.54 2216 |   +0.56 1001 |   +7.37  923 |  Stony Brook
1635  Shaun Wysocki             =  +0.01      387  |   +0.56 1100 |   -0.55 2247 |   -4.85 2030 |  Denver
1636  Linus Holmstrom           =  +0.01      281  |   +0.14 1537 |   -0.14 1801 |   -4.96 2044 |  Youngstown St.
1637  Chance Trujillo           =  +0.01      280  |   -1.00 2617 |   +1.00  630 |   +2.71 1337 |  Hawaii
1638  Jeremy Lorenz             =  +0.00      358  |   +0.85  862 |   -0.84 2513 |   +3.48 1269 |  St. Thomas (MN)
1639  BJ Omot                   =  +0.00      176  |   -0.27 1973 |   +0.27 1338 |   -3.43 1902 |  CSUN
1640  Diego Garavaglia          =  +0.00      101  |   +0.89  826 |   -0.89 2552 |   +9.96  713 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Taye Moore                =  -0.00      205  |   -0.70 2353 |   +0.70  870 |   -7.62 2292 |  Western Ill.
1642  Leo Ricketts              =  -0.00      273  |   -0.54 2208 |   +0.54 1026 |   -8.34 2360 |  Loyola Maryland
1643  Derek Goodman             =  -0.00      333  |   +0.71  966 |   -0.71 2404 |   -7.82 2316 |  Mercer
1644  Colt Langdon              =  -0.00      149  |   +0.25 1428 |   -0.25 1917 |   +3.24 1294 |  Marshall
1645  LJ Hackman                =  -0.00      236  |   +1.02  710 |   -1.03 2662 |   +0.46 1543 |  Western Ky.
1646  Cooper Noard              =  -0.01      330  |   +1.06  687 |   -1.07 2691 |   -1.90 1750 |  Samford
1647  Elhadji Diallo            =  -0.01      137  |   -1.46 2900 |   +1.46  344 |   -1.08 1672 |  UMass Lowell
1648  Ousmane Ndour             =  -0.01      198  |   -0.38 2074 |   +0.37 1206 |   +0.82 1500 |  North Texas
1649  Alex Atkinson             =  -0.01      158  |   -1.72 3029 |   +1.72  220 |   +3.53 1264 |  Towson
1650  DJ Sandi                  =  -0.01      134  |   -0.74 2381 |   +0.73  838 |   -1.49 1709 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Christian King            =  -0.01      197  |   +0.65 1016 |   -0.66 2359 |   -4.24 1979 |  Montana St.
1652  Felipe Quinones           =  -0.02      352  |   +1.38  491 |   -1.39 2915 |   -0.75 1639 |  Fla. Atlantic
1653  Max Majerle               =  -0.02      144  |   +1.29  541 |   -1.31 2859 |   -9.78 2491 |  Northern Ariz.
1654  Alier Maluk               =  -0.02      226  |   +1.12  645 |   -1.14 2740 |   +4.41 1174 |  McNeese
1655  Takai Simpkins            =  -0.02      304  |   +1.57  394 |   -1.60 3005 |   -8.11 2342 |  Lipscomb
1656  Bowyn Beatty              =  -0.02      119  |   +0.42 1254 |   -0.44 2120 |   -3.74 1937 |  La Salle
1657  Jean Lafleur              =  -0.02      110  |   -0.37 2068 |   +0.35 1238 |  -17.83 2957 |  ULM
1658  Drew Fuquay               =  -0.02      166  |   -0.96 2590 |   +0.94  679 |   -4.91 2040 |  Coastal Carolina
1659  Chuck Love III            =  -0.03      185  |   -0.02 1719 |   -0.01 1669 |   -6.87 2219 |  Austin Peay
1660  Keshawn Fisher            =  -0.03      388  |   +1.98  231 |   -2.01 3135 |   -8.75 2402 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Jacob McFarland           =  -0.03      113  |   -0.12 1819 |   +0.09 1544 |   +2.15 1380 |  Pacific
1662  Oliver Kullamäe           =  -0.04      184  |   +0.33 1331 |   -0.37 2032 |   +4.09 1211 |  San Jose St.
1663  Tyrin Jones               =  -0.04      357  |   +0.92  808 |   -0.96 2601 |   -1.22 1686 |  UNLV
1664  Bailey Nunn               =  -0.04      216  |   -0.12 1817 |   +0.07 1564 |   +0.26 1558 |  Cal St. Fullerton
1665  Justin Houser             =  -0.04      205  |   -0.27 1980 |   +0.23 1385 |   -0.95 1658 |  FGCU
1666  Momo Nkugwa               =  -0.04      276  |   +0.83  878 |   -0.87 2536 |   -4.88 2034 |  Vermont
1667  Kyle Waltz                =  -0.04      206  |   +0.36 1312 |   -0.40 2070 |   +3.40 1277 |  Miami (OH)
1668  Boden Williams            =  -0.04      312  |   +0.13 1544 |   -0.18 1837 |   -5.63 2106 |  Oral Roberts
1669  Alon Michaeli             =  -0.05      145  |   -0.55 2217 |   +0.50 1071 |   +5.70 1058 |  Saint Louis
1670  Darius Washington III     =  -0.05      274  |   -0.24 1948 |   +0.20 1410 |   -4.08 1965 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Felipe Minzer             =  -0.05      283  |   -1.09 2691 |   +1.05  604 |   -7.23 2254 |  Austin Peay
1672  Jaren Curtis              =  -0.05      123  |   +0.52 1135 |   -0.57 2269 |  -13.26 2738 |  Wagner
1673  Jordan Ellerbee           =  -0.05      225  |   -0.48 2164 |   +0.42 1154 |   +5.57 1069 |  Butler
1674  Rashund Washington Jr     =  -0.05      310  |   -0.09 1793 |   +0.04 1616 |   +4.38 1177 |  UIC
1675  Jake Holmes               =  -0.06      178  |   +0.59 1067 |   -0.65 2343 |   -6.02 2148 |  UC San Diego
1676  Cole Crissman             =  -0.06      105  |   -0.64 2295 |   +0.58  979 |   -3.02 1869 |  Ga. Southern
1677  Liam McChesney            =  -0.06      217  |   +0.53 1128 |   -0.59 2285 |   -4.06 1963 |  Manhattan
1678  Hamoudy Mashhour          =  -0.06      172  |   +0.51 1152 |   -0.57 2259 |  -13.99 2783 |  Oakland
1679  Filip Borovicanin         =  -0.06      348  |   -0.08 1772 |   +0.02 1632 |   +6.54  982 |  Xavier
1680  Jase Butler               =  -0.06      419  |   +1.32  524 |   -1.38 2906 |   -0.07 1583 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Michael Madueme           =  -0.06      174  |   -1.51 2929 |   +1.45  346 |   +4.18 1202 |  Columbia
1682  RJ Greer                  =  -0.06      153  |   +0.74  941 |   -0.81 2484 |   -3.50 1910 |  UNC Greensboro
1683  CJ Geathers               =  -0.06      186  |   +1.86  269 |   -1.93 3117 |   +6.03 1026 |  Arkansas St.
1684  Jason Asemota             =  -0.07       95  |   -0.22 1931 |   +0.16 1452 |   +4.13 1207 |  UCF
1685  KiJan Robinson            =  -0.07      158  |   -0.42 2115 |   +0.35 1233 |   -0.08 1585 |  Binghamton
1686  Quentin Duncan            =  -0.07      169  |   -0.48 2162 |   +0.41 1174 |   -8.52 2377 |  NJIT
1687  Jack Payne                =  -0.07      313  |   -0.20 1907 |   +0.13 1481 |   -6.31 2171 |  Long Beach St.
1688  Parker Seithel            =  -0.07      147  |   -0.09 1796 |   +0.02 1630 |   -5.98 2146 |  Lindenwood
1689  Deng Garang               =  -0.08      121  |   +0.66 1014 |   -0.73 2419 |   +0.75 1510 |  Illinois St.
1690  Ja'Corey Lipkins          =  -0.08      246  |   -0.21 1922 |   +0.13 1472 |   -5.60 2104 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Jaidyn Coon               =  -0.08      117  |   -0.16 1860 |   +0.07 1566 |  +11.25  604 |  Iowa
1692  Curtis Williams Jr.       =  -0.09      279  |   -0.38 2070 |   +0.29 1313 |   +8.88  808 |  High Point
1693  Perry Smith Jr.           =  -0.09       98  |   -0.15 1850 |   +0.06 1582 |   -2.89 1852 |  Delaware St.
1694  Mujahiid Burton           =  -0.09       94  |   +0.54 1114 |   -0.63 2336 |   -3.00 1867 |  N.C. A&T
1695  Dayton Williams           =  -0.09       98  |   +0.29 1383 |   -0.38 2043 |   +4.67 1143 |  Loyola Chicago
1696  MJ Williams               =  -0.09      358  |   +1.27  558 |   -1.36 2896 |   -0.31 1601 |  Longwood
1697  Brycen Blaine             =  -0.09      390  |   -0.80 2439 |   +0.70  859 |   -0.41 1610 |  East Carolina
1698  Malik Abdullahi           =  -0.09      216  |   -0.38 2071 |   +0.28 1325 |   -0.61 1627 |  Princeton
1699  Camden Heide              =  -0.09      292  |   +0.50 1156 |   -0.60 2303 |   +6.06 1022 |  South Carolina
1700  Andy Sigiscar             =  -0.10      201  |   -0.84 2480 |   +0.74  827 |   -0.20 1596 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Ras Elijah Godbolt        =  -0.10      145  |   -0.71 2369 |   +0.62  946 |   -6.66 2200 |  FDU
1702  Quentin Heady             =  -0.10      132  |   +1.27  550 |   -1.37 2901 |   -9.88 2499 |  Bethune-Cookman
1703  Kota Suttle Jr.           =  -0.10      125  |   -0.19 1890 |   +0.09 1542 |   -2.19 1787 |  UNLV
1704  Oskar Stumer              =  -0.10      310  |   +0.32 1349 |   -0.42 2094 |   -5.05 2054 |  Denver
1705  Josh Ahayere              =  -0.10      277  |   +0.79  904 |   -0.89 2549 |   -4.57 2008 |  Colgate
1706  Colin Hardrick            =  -0.10      210  |   +0.76  927 |   -0.86 2527 |   +2.10 1386 |  NIU
1707  Christian Nitu            =  -0.10      185  |   -0.12 1815 |   +0.01 1644 |   +3.65 1254 |  McNeese
1708  Mert Kocagozoglu          =  -0.11      127  |   +0.75  937 |   -0.86 2524 |   -7.78 2310 |  Bucknell
1709  Larry Johnson             =  -0.11      296  |   +1.24  573 |   -1.35 2886 |   +3.93 1226 |  McNeese
1710  Arturo Dean               =  -0.11      336  |   +0.08 1606 |   -0.19 1848 |   +1.10 1475 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Xavier McKinney           =  -0.11      155  |   +1.05  694 |   -1.15 2753 |   -6.25 2164 |  Cleveland St.
1712  Joshua Osayanrhion        =  -0.11      166  |   -0.10 1800 |   -0.01 1677 |   -4.49 2000 |  Queens (NC)
1713  Gasper Skorjanc           =  -0.11      247  |   -1.65 2992 |   +1.54  296 |   -8.88 2418 |  East Texas A&M
1714  Jameel Morris             =  -0.11      209  |   -0.44 2131 |   +0.32 1265 |  -13.24 2737 |  Bethune-Cookman
1715  Maximo Adams              =  -0.12      298  |   -1.48 2910 |   +1.37  395 |   +1.22 1460 |  North Carolina
1716  Kanye Clary               =  -0.12      102  |   -0.40 2098 |   +0.29 1318 |   +2.70 1339 |  Oklahoma St.
1717  David Thomas              =  -0.12      414  |   +0.77  918 |   -0.89 2560 |   +0.18 1562 |  Georgia St.
1718  Kade Sebastian            =  -0.12      146  |   +0.35 1318 |   -0.47 2159 |   -3.01 1868 |  American
1719  LaDricus Pittman          =  -0.12      338  |   +0.43 1247 |   -0.55 2244 |   -2.36 1810 |  Drexel
1720  Elijah Brooks             =  -0.13      211  |   -0.23 1937 |   +0.10 1516 |   -1.04 1668 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Tyler Wagner              =  -0.13      196  |   -0.38 2075 |   +0.25 1355 |   -2.84 1849 |  North Dakota
1722  Cam Thrower               =  -0.13      166  |   +0.03 1666 |   -0.16 1817 |   -4.43 1996 |  Elon
1723  Victor Payne              =  -0.13      181  |   +0.43 1244 |   -0.56 2253 |   -4.90 2037 |  Central Conn. St.
1724  Chris Mubiru              =  -0.13      283  |   +1.19  601 |   -1.32 2869 |   +5.45 1084 |  Houston Christian
1725  Jaylen Colon              =  -0.13      326  |   +0.33 1338 |   -0.46 2143 |   -0.47 1615 |  App State
1726  Makuei Riek               =  -0.13      289  |   -0.64 2298 |   +0.51 1057 |   +0.88 1496 |  Evansville
1727  Jefferson McLamb          =  -0.13      218  |   -0.02 1724 |   -0.11 1772 |   -3.70 1932 |  Charleston So.
1728  Caleb McAbee              =  -0.14      115  |   -0.30 2013 |   +0.16 1446 |   -4.92 2042 |  Campbell
1729  Zati Loubaki              =  -0.14      124  |   -0.75 2395 |   +0.61  953 |   +2.25 1373 |  Utah
1730  Isaiah Howard             =  -0.14      349  |   -0.08 1782 |   -0.05 1712 |   -5.51 2093 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Dezdrick Lindsay          =  -0.14      162  |   +0.27 1414 |   -0.41 2082 |   -3.79 1941 |  Kansas St.
1732  Kendrick De Luna          =  -0.14      166  |   -0.61 2271 |   +0.46 1108 |   -0.70 1632 |  Cal St. Fullerton
1733  Jeremiah Jenkins          =  -0.14      342  |   -0.17 1879 |   +0.03 1623 |   -1.68 1730 |  Brown
1734  KK Robinson               =  -0.14      132  |   -0.24 1947 |   +0.10 1528 |   -7.29 2263 |  New Mexico St.
1735  Carlos Varela             =  -0.14      247  |   -1.16 2742 |   +1.02  620 |   -7.13 2243 |  UMBC
1736  Cameron Jackson           =  -0.14      198  |   +0.44 1232 |   -0.58 2281 |   -5.67 2113 |  Radford
1737  Connor Sevilla            =  -0.15      232  |   -0.10 1804 |   -0.04 1704 |   +7.97  874 |  UC Davis
1738  Mitchell Taylor           =  -0.15      233  |   -1.01 2624 |   +0.86  732 |   -4.81 2023 |  South Carolina St.
1739  Elijah Hulsewe            =  -0.15      101  |   +0.40 1263 |   -0.55 2232 |   +3.30 1290 |  UCF
1740  Donavin Young             =  -0.15       93  |   -0.01 1709 |   -0.14 1805 |   +3.14 1301 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Jaeden Roberts            =  -0.15      227  |   +0.32 1350 |   -0.47 2153 |   -8.73 2401 |  Western Caro.
1742  Caden Bell                =  -0.15      237  |   +0.21 1463 |   -0.37 2031 |   -5.18 2066 |  UTRGV
1743  Chase Cormier             =  -0.15      241  |   -0.34 2042 |   +0.18 1424 |   -7.96 2326 |  The Citadel
1744  Carl Daughtery Jr.        =  -0.16      230  |   -0.08 1775 |   -0.08 1736 |   +0.08 1571 |  Kansas City
1745  Ethan Taylor              =  -0.16      144  |   +0.62 1045 |   -0.77 2452 |   +7.21  942 |  Michigan St.
1746  Trashaun Combs-Pierce     =  -0.16      109  |   -0.79 2426 |   +0.63  938 |   -4.06 1964 |  Louisiana Tech
1747  Kelvin Amoako             =  -0.16      246  |   -0.10 1805 |   -0.05 1713 |   -5.73 2122 |  Youngstown St.
1748  Julius Halaifonua         =  -0.16      265  |   +0.70  974 |   -0.86 2530 |   +9.50  747 |  Oklahoma St.
1749  Carter Evanson            =  -0.16      302  |   +0.04 1653 |   -0.20 1858 |   -1.33 1693 |  North Dakota
1750  Demetrius Lilley          =  -0.16      290  |   +0.19 1494 |   -0.35 2015 |   -0.52 1620 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Ty'Reek Coleman           =  -0.16      170  |   +0.08 1618 |   -0.24 1893 |  +10.36  685 |  Iowa
1752  Justin Johnson            =  -0.16      293  |   -1.02 2633 |   +0.86  736 |  -10.53 2543 |  LIU
1753  Kaden Cooper              =  -0.16      212  |   -0.29 2000 |   +0.13 1484 |   +0.74 1511 |  East Carolina
1754  Brandon Ivery             =  -0.16      113  |   -0.66 2320 |   +0.50 1066 |   -1.71 1736 |  N.C. A&T
1755  Jovan Jester Jr.          =  -0.17      251  |   -0.06 1750 |   -0.11 1770 |   +1.23 1456 |  UC Irvine
1756  Phat Phat Brooks          =  -0.17      321  |   +0.54 1122 |   -0.71 2395 |   -7.04 2235 |  Central Mich.
1757  Jed Miller                =  -0.17      226  |   +0.23 1450 |   -0.39 2062 |   -4.30 1983 |  Montana St.
1758  Declan Wucherpfennig      =  -0.17      288  |   -1.48 2909 |   +1.32  435 |   +3.44 1274 |  Fairfield
1759  Keyshawn Mitchell         =  -0.17      336  |   -0.15 1843 |   -0.02 1684 |   -2.51 1820 |  Iona
1760  Samuel Mbingazo           =  -0.17      132  |   -0.06 1757 |   -0.11 1764 |  -12.77 2707 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Sheridan Sharp            =  -0.17      272  |   -0.66 2317 |   +0.49 1078 |  -10.14 2522 |  Nicholls
1762  Marcus Jackson            =  -0.17      154  |   -0.52 2198 |   +0.35 1237 |  -10.14 2521 |  Mercyhurst
1763  Justin Moore              =  -0.17      321  |   -0.31 2023 |   +0.14 1467 |   -6.77 2208 |  Hofstra
1764  Anthony Ruffolo           =  -0.17      384  |   +0.22 1454 |   -0.39 2063 |   -1.01 1666 |  Charleston So.
1765  Jaden Johnson             =  -0.18      257  |   +1.33  518 |   -1.51 2968 |   -2.56 1828 |  La Salle
1766  Luke Susko                =  -0.18      205  |   -0.26 1962 |   +0.08 1563 |   +4.37 1180 |  Southern Ill.
1767  Josiah Lawson             =  -0.18      224  |   -0.39 2081 |   +0.21 1401 |   +0.73 1513 |  Howard
1768  Trey Campbell             =  -0.18      412  |   -0.02 1723 |   -0.16 1816 |   +1.05 1481 |  Utah
1769  Marcus Whitlock           =  -0.18      245  |   +0.71  965 |   -0.90 2565 |   -2.51 1821 |  Middle Tenn.
1770  Josh Jones                =  -0.18      224  |   -0.59 2260 |   +0.41 1170 |   -0.86 1649 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Bol Dengdit               =  -0.18      231  |   -0.56 2229 |   +0.37 1208 |   +2.78 1329 |  Hawaii
1772  KC Ibekwe                 =  -0.19      172  |   -0.88 2509 |   +0.69  877 |   -2.57 1829 |  Portland St.
1773  Tyler Rolison             =  -0.19      387  |   +0.58 1072 |   -0.77 2451 |   -9.31 2455 |  Southeastern La.
1774  Jalen Lyn                 =  -0.19      256  |   +1.00  736 |   -1.18 2779 |   -4.30 1985 |  Little Rock
1775  Sentinel Moore            =  -0.19      234  |   -0.51 2193 |   +0.32 1271 |   -3.76 1940 |  Campbell
1776  Brenden Moss              =  -0.19      131  |   -0.42 2112 |   +0.23 1387 |   -1.59 1718 |  Kent St.
1777  Youssouf Traore           =  -0.19      168  |   +0.97  765 |   -1.16 2763 |   +4.78 1133 |  UTEP
1778  Alex Charlotin            =  -0.19      100  |   -0.48 2171 |   +0.29 1316 |   -1.99 1763 |  Marshall
1779  Eli Wilborn               =  -0.20      182  |   -1.62 2978 |   +1.42  372 |   -4.64 2012 |  Merrimack
1780  EJ Walker                 =  -0.20      210  |   +0.61 1050 |   -0.81 2486 |   +1.69 1418 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Sasha Savkov              =  -0.20      329  |   -0.46 2152 |   +0.26 1346 |   +1.63 1423 |  UT Martin
1782  Cbo Newton                =  -0.20      118  |   -0.39 2091 |   +0.19 1414 |   -3.03 1871 |  Tennessee Tech
1783  Terron Garrett            =  -0.20      267  |   +0.24 1439 |   -0.44 2123 |   +3.64 1256 |  Valparaiso
1784  Tey Barbour               =  -0.21      265  |   +0.11 1563 |   -0.32 1982 |   -7.75 2307 |  Harvard
1785  Corey Chest               =  -0.21      109  |   -0.15 1856 |   -0.05 1714 |   -1.65 1726 |  McNeese
1786  Ilja Kurucs               =  -0.21      116  |   +0.22 1455 |   -0.43 2106 |   -1.34 1694 |  Georgia Tech
1787  Will Lovings-Watts        =  -0.21      290  |   +0.83  876 |   -1.04 2669 |   -9.87 2498 |  Chicago St.
1788  Gavin Doty                =  -0.21      189  |   +0.31 1364 |   -0.52 2197 |  +12.21  539 |  Syracuse
1789  Sash Gavalyugov           =  -0.21      228  |   +0.48 1187 |   -0.69 2377 |   +4.28 1190 |  Santa Clara
1790  Chace Watley              =  -0.21      349  |   +0.39 1279 |   -0.60 2306 |   -5.81 2132 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Carmelo Adkins            =  -0.21      301  |   -0.12 1818 |   -0.10 1752 |   +1.86 1405 |  Rice
1792  James O'Donnell           =  -0.22      179  |   -0.54 2206 |   +0.32 1270 |   -3.56 1916 |  Portland
1793  Stevie Elam               =  -0.22      269  |   +0.17 1513 |   -0.38 2046 |   +2.91 1320 |  Miami (OH)
1794  Markus Maxwell-Grimes     =  -0.22      117  |   +0.43 1241 |   -0.65 2349 |  -10.67 2554 |  Mercyhurst
1795  Nikola Janicic            =  -0.22      190  |   -0.93 2559 |   +0.71  853 |   +0.65 1520 |  UT Martin
1796  Khani Rooths              =  -0.22      260  |   -0.98 2602 |   +0.76  814 |   +7.57  905 |  Oklahoma
1797  Rodrigo Farias            =  -0.22      127  |   -0.23 1938 |   +0.01 1647 |   -6.93 2227 |  West Florida
1798  Mikhail Pocknett          =  -0.22      237  |   +0.31 1354 |   -0.54 2219 |  -13.06 2730 |  Gardner-Webb
1799  JaVaughn Hannah           =  -0.22      333  |   +0.67 1004 |   -0.89 2558 |   +3.43 1276 |  San Jose St.
1800  Amire Robinson            =  -0.22      105  |   +0.01 1685 |   -0.24 1894 |   -7.19 2248 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Erwann Bussing            =  -0.22      157  |   -0.56 2232 |   +0.33 1251 |   -5.35 2080 |  UAlbany
1802  Almar Atlason             =  -0.23      277  |   +0.87  845 |   -1.10 2717 |   +3.81 1238 |  Miami (OH)
1803  Jaylen Hunter-Coleman     =  -0.23      122  |   +0.05 1637 |   -0.28 1940 |   -0.34 1605 |  San Francisco
1804  Tyler Lundblade           =  -0.23      218  |   -0.91 2533 |   +0.68  891 |   +6.24 1008 |  Tennessee
1805  Nehemiah Lawrence         =  -0.23      107  |   -0.92 2544 |   +0.69  879 |  -12.77 2705 |  Hampton
1806  Amir Lindsey              =  -0.23      284  |   -0.12 1816 |   -0.11 1779 |   +4.91 1122 |  Fordham
1807  Ryan Lafferty             =  -0.23      153  |   -0.47 2156 |   +0.24 1378 |   -3.55 1915 |  Idaho
1808  Jalen Langsy              =  -0.24      340  |   +0.48 1181 |   -0.72 2409 |   -1.40 1701 |  South Alabama
1809  Mynor Strong              =  -0.24      416  |   -0.33 2040 |   +0.09 1537 |   -1.97 1758 |  Toledo
1810  Fallou Diagne             =  -0.24      109  |   -0.05 1742 |   -0.19 1855 |   -6.52 2186 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  MJ Thomas                 =  -0.24      162  |   +0.15 1528 |   -0.39 2059 |   -2.56 1827 |  UNLV
1812  Kordrick Turner           =  -0.24      208  |   -0.80 2443 |   +0.56  993 |   -7.27 2259 |  Northwestern St.
1813  Jacob Zhu                 =  -0.24      189  |   +0.34 1323 |   -0.58 2283 |   -8.21 2352 |  Western Caro.
1814  Angelo Brizzi             =  -0.24      125  |   +0.25 1425 |   -0.50 2178 |   +0.79 1503 |  North Carolina
1815  Freddie Dilione V         =  -0.24      228  |   -2.02 3117 |   +1.78  196 |   +7.69  898 |  Georgia
1816  Marcus Overstreet         =  -0.25      101  |   -0.31 2026 |   +0.07 1577 |   -8.29 2355 |  Southern Miss.
1817  Junjie Wang               =  -0.25      306  |   -0.95 2569 |   +0.70  867 |   -0.07 1584 |  Massachusetts
1818  Mayar Wol                 =  -0.25      111  |   -0.95 2570 |   +0.70  869 |   +7.42  918 |  Seton Hall
1819  Jordan Pyke               =  -0.25      336  |   +0.48 1186 |   -0.72 2415 |   +6.67  969 |  Arkansas St.
1820  Kyrone Alexander          =  -0.25      376  |   -0.25 1954 |   -0.00 1663 |   +1.10 1474 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Evan Mahaffey             =  -0.25      237  |   -0.60 2266 |   +0.35 1234 |   +5.07 1114 |  Akron
1822  Hayden Johns              =  -0.25      190  |   -0.52 2197 |   +0.27 1340 |   -5.84 2135 |  Vermont
1823  Cameron Hiatt             =  -0.25      231  |   +0.71  972 |   -0.96 2603 |   -4.66 2015 |  Dartmouth
1824  Caleb Jones               =  -0.25      414  |   +1.46  438 |   -1.72 3045 |   -4.98 2045 |  Queens (NC)
1825  Lazerek Houston           =  -0.25      360  |   +0.99  742 |   -1.24 2814 |   -4.77 2021 |  Washington St.
1826  Emondrek Erkins-Ford      =  -0.25      190  |   -0.16 1865 |   -0.09 1747 |   -0.09 1586 |  Western Ky.
1827  Tan Yildizoglu            =  -0.25      278  |   -0.50 2189 |   +0.25 1361 |   +4.18 1200 |  Siena
1828  Assane Diop               =  -0.26      356  |   +0.77  921 |   -1.03 2661 |   +1.85 1406 |  Kansas City
1829  Mohamed Sankhe            =  -0.26      151  |   -0.63 2285 |   +0.37 1216 |   -5.03 2049 |  Washington St.
1830  AJ Abrams                 =  -0.26      247  |   -0.63 2289 |   +0.37 1215 |  -21.10 3071 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Luka Skoric               =  -0.27      156  |   -1.01 2626 |   +0.75  822 |   +5.63 1061 |  San Diego St.
1832  Ricky Liburd              =  -0.27      224  |   -0.09 1791 |   -0.18 1833 |   +2.95 1313 |  Michigan
1833  Isaac Dye                 =  -0.27      264  |   +1.30  533 |   -1.57 2997 |   -3.83 1945 |  Abilene Christian
1834  Jaylen Washington         =  -0.28      274  |   -0.84 2485 |   +0.57  987 |   +3.66 1253 |  Western Mich.
1835  Daniel Rouzan             =  -0.28      137  |   +0.71  968 |   -0.99 2625 |  -14.12 2792 |  Bethune-Cookman
1836  Aaron Ekwere              =  -0.28      326  |   -0.69 2351 |   +0.41 1164 |   -7.57 2288 |  The Citadel
1837  Lucas Lueth               =  -0.28      329  |   +0.53 1133 |   -0.81 2487 |   +0.55 1529 |  Penn
1838  Jacoby Hill               =  -0.29      248  |   -0.75 2399 |   +0.47 1104 |   +3.72 1247 |  Kennesaw St.
1839  TJ Burch                  =  -0.29      249  |   -0.42 2114 |   +0.13 1475 |   +0.26 1557 |  Utah
1840  Akir Souare               =  -0.29      145  |   -0.45 2137 |   +0.16 1449 |   +6.41  992 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Jordan Marsh              =  -0.29      180  |   -0.15 1854 |   -0.14 1800 |   -0.71 1634 |  Temple
1842  Pharrel Payne             =  -0.29      356  |   +0.24 1436 |   -0.53 2213 |   +2.78 1328 |  Maryland
1843  Quante Berry              =  -0.29      279  |   +0.55 1112 |   -0.83 2507 |   +4.76 1136 |  Lamar University
1844  Jay Tyler                 =  -0.29      224  |   -0.39 2087 |   +0.10 1524 |   +0.54 1531 |  Louisiana Tech
1845  Jaylen Jones              =  -0.29      184  |   +1.07  675 |   -1.37 2898 |  -12.17 2673 |  Bethune-Cookman
1846  Kedrick Curtis            =  -0.30      339  |   +1.45  453 |   -1.74 3055 |   -3.44 1903 |  Sacred Heart
1847  Mikey Williams            =  -0.30      138  |   -1.72 3026 |   +1.42  377 |   -8.89 2419 |  Sacramento St.
1848  Victor Valdes             =  -0.30      306  |   -0.12 1822 |   -0.18 1840 |   +0.08 1570 |  Georgia Tech
1849  Josh Ward                 =  -0.30      309  |   +0.35 1317 |   -0.65 2354 |   -1.48 1708 |  Cal St. Fullerton
1850  Sammie Yeanay             =  -0.31      223  |   -0.57 2245 |   +0.27 1344 |   +6.20 1011 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Zack Parks                =  -0.31      261  |   -0.28 1991 |   -0.03 1688 |   -2.02 1770 |  North Dakota
1852  Jacobe Whitted            =  -0.31      174  |   +0.26 1420 |   -0.57 2266 |   -8.84 2411 |  North Ala.
1853  Alexander Leeth           =  -0.31      140  |   -0.85 2490 |   +0.54 1022 |   -1.38 1700 |  Rice
1854  Stefanos Spartalis        =  -0.31      404  |   -0.90 2524 |   +0.59  972 |  -10.10 2514 |  Monmouth
1855  Kenyata Carbon            =  -0.31      169  |   +0.24 1441 |   -0.55 2230 |   -4.81 2024 |  Morehead St.
1856  Jotham Nweke              =  -0.31      127  |   +0.17 1515 |   -0.48 2164 |   +1.50 1432 |  Old Dominion
1857  Greg Jones                =  -0.31      239  |   +0.39 1281 |   -0.70 2391 |   -2.74 1844 |  American
1858  Anthony Robinson          =  -0.31      262  |   +1.08  666 |   -1.40 2919 |   +2.85 1324 |  Pepperdine
1859  Pape N'Diaye              =  -0.31      123  |   -1.02 2631 |   +0.70  860 |   -4.55 2006 |  Kansas St.
1860  JoJo Wallace              =  -0.31      200  |   +0.03 1671 |   -0.34 2002 |   -2.12 1781 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  AJ Casey                  =  -0.31      127  |   -0.41 2108 |   +0.10 1533 |   +0.36 1550 |  Evansville
1862  Shareef Jackson           =  -0.32      270  |   -0.39 2093 |   +0.08 1557 |   -4.38 1990 |  Lafayette
1863  Alex Harper               =  -0.32      167  |   +0.28 1392 |   -0.60 2307 |   -2.46 1817 |  Charleston So.
1864  Noah Mendy                =  -0.32      250  |   +0.23 1445 |   -0.55 2238 |   -0.11 1587 |  FIU
1865  Roger Fabrega Urpina      =  -0.32      333  |   +0.30 1366 |   -0.62 2329 |   +0.89 1494 |  Fresno St.
1866  Karter Knox               =  -0.32      346  |   -0.21 1920 |   -0.11 1773 |   +1.97 1398 |  Louisville
1867  Jasiah Jervis             =  -0.32      293  |   -0.83 2471 |   +0.51 1062 |   +8.32  843 |  Michigan St.
1868  Trevor Polite             =  -0.32      147  |   +1.59  384 |   -1.91 3113 |   -2.20 1789 |  NIU
1869  Luca Ace-Nasteski         =  -0.33      142  |   -1.14 2727 |   +0.82  768 |   -8.80 2408 |  Harvard
1870  Myles Blackley            =  -0.33      236  |   -0.68 2340 |   +0.36 1229 |   -4.61 2010 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Jayshayne Woodard         =  -0.33      137  |   -0.05 1747 |   -0.27 1932 |   -2.46 1816 |  East Carolina
1872  Jake Davis                =  -0.33      154  |   -1.29 2813 |   +0.96  666 |   -8.79 2407 |  Cal Poly
1873  Ruey Ruey                 =  -0.33      273  |   -0.08 1783 |   -0.25 1912 |   -2.89 1853 |  Niagara
1874  Quinn Gibson              =  -0.33      208  |   +0.89  830 |   -1.22 2799 |   +0.35 1551 |  Cornell
1875  Matija Samar              =  -0.33      205  |   +0.78  909 |   -1.12 2727 |   +1.43 1436 |  Kansas City
1876  Alex Dupre                =  -0.34      131  |   -0.08 1784 |   -0.25 1914 |   +0.18 1563 |  Utah Tech
1877  Tyler Behrend             =  -0.34      172  |   +0.31 1357 |   -0.65 2345 |   +4.68 1141 |  Grand Canyon
1878  Simeon Wilcher            =  -0.34      177  |   -0.40 2097 |   +0.07 1575 |   +6.35  997 |  Seton Hall
1879  Ethan Simmon              =  -0.34      199  |   -1.67 3000 |   +1.34  420 |   +4.63 1150 |  Stony Brook
1880  Cade Kelderman            =  -0.34      391  |   +0.38 1286 |   -0.72 2411 |   -3.05 1872 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Levi Valdo                =  -0.34      168  |   +0.02 1675 |   -0.36 2025 |   -8.67 2392 |  UNI
1882  Aeneas Alexander          =  -0.34      233  |   -0.47 2160 |   +0.13 1477 |   +1.28 1453 |  North Texas
1883  Tiernan Stynes            =  -0.34      245  |   +1.01  721 |   -1.36 2894 |   -0.91 1655 |  Cal St. Fullerton
1884  Fynn Schott               =  -0.35      138  |   +0.95  783 |   -1.29 2847 |   -2.28 1799 |  Utah
1885  Amar Amkou                =  -0.35      211  |   -1.45 2885 |   +1.10  570 |   +0.24 1560 |  North Texas
1886  Treyvon Maddox            =  -0.35      150  |   -0.46 2147 |   +0.10 1517 |   +3.88 1233 |  UNCW
1887  Trey Miller               =  -0.36      228  |   -0.66 2321 |   +0.31 1286 |  -15.91 2876 |  Alabama St.
1888  Treyson Anderson          =  -0.36      215  |   -0.19 1896 |   -0.17 1822 |   +4.22 1198 |  Butler
1889  Jackson Cooper            =  -0.36      316  |   -0.24 1949 |   -0.11 1776 |   -5.31 2077 |  Indiana St.
1890  Angelo Ciaravino          =  -0.36      348  |   -0.35 2048 |   -0.01 1676 |   -1.61 1723 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Aiden Derkack             =  -0.36      364  |   -0.57 2239 |   +0.20 1402 |   +2.81 1327 |  Dayton
1892  Osiris Grady              =  -0.36      204  |   -0.96 2588 |   +0.60  966 |   -9.42 2466 |  Sacramento St.
1893  Zaxton King               =  -0.36      154  |   -1.46 2896 |   +1.09  572 |   -0.01 1578 |  Illinois St.
1894  Gavin Lowe                =  -0.37      360  |   +0.16 1520 |   -0.53 2206 |  -12.40 2682 |  Weber St.
1895  Yoda Oke                  =  -0.37      277  |   +1.06  688 |   -1.43 2937 |   -5.17 2065 |  Sam Houston
1896  Nick Jefferson            =  -0.37      285  |   +0.03 1661 |   -0.40 2079 |   -7.20 2249 |  Hofstra
1897  Peyton Smith              =  -0.37      234  |   -0.63 2288 |   +0.26 1347 |   -0.17 1593 |  Fairfield
1898  CJ Happy                  =  -0.37      122  |   -0.63 2287 |   +0.26 1348 |   -1.70 1732 |  Princeton
1899  Michael Eley              =  -0.37      221  |   -1.00 2620 |   +0.63  936 |  -18.13 2965 |  Prairie View
1900  Michelangelo Oberti       =  -0.38      266  |   +0.98  759 |   -1.35 2891 |   +0.03 1574 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Jake West                 =  -0.38      372  |   +0.64 1030 |   -1.01 2647 |   -3.66 1928 |  Northwestern
1902  Josh Hayes                =  -0.38      193  |   -1.49 2916 |   +1.11  555 |   -4.41 1995 |  Tarleton St.
1903  Tim Hall Jr.              =  -0.38      114  |   -0.88 2510 |   +0.50 1070 |   -9.42 2465 |  West Florida
1904  Marshal Destremau         =  -0.38      109  |   -0.71 2364 |   +0.33 1261 |  -12.45 2686 |  West Ga.
1905  Collin O'Connor           =  -0.38      123  |   -0.17 1877 |   -0.21 1871 |   +1.70 1416 |  Stony Brook
1906  Brock Felder              =  -0.38      120  |   +1.13  637 |   -1.51 2970 |  -11.58 2629 |  Weber St.
1907  Erik Taylor               =  -0.38      224  |   +0.09 1590 |   -0.48 2161 |   -5.90 2140 |  Presbyterian
1908  Sebastian Akins           =  -0.38      233  |   -0.62 2283 |   +0.24 1372 |   -4.47 1998 |  Washington St.
1909  Bryce Cofield             =  -0.39      280  |   -0.98 2603 |   +0.60  965 |   +1.31 1448 |  CSU Bakersfield
1910  Kareem Watson             =  -0.39      231  |   -0.40 2096 |   +0.01 1648 |  -14.89 2831 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Jacob Hogarth             =  -0.39      163  |   -0.20 1904 |   -0.20 1857 |   +1.60 1426 |  James Madison
1912  Evan Haywood              =  -0.39      337  |   +0.61 1047 |   -1.01 2641 |   +2.39 1363 |  Pepperdine
1913  Andrew Ball               =  -0.39      179  |   +0.16 1518 |   -0.56 2250 |   +0.30 1553 |  Richmond
1914  Deion Ware                =  -0.40      158  |   +0.11 1562 |   -0.51 2190 |   -8.37 2363 |  Louisiana
1915  Gus Yalden                =  -0.40      128  |   +0.10 1578 |   -0.51 2187 |   -2.20 1788 |  Vermont
1916  Danny Delgardo III        =  -0.40      291  |   -0.49 2173 |   +0.08 1547 |   -1.11 1676 |  N.C. A&T
1917  Kylan Howze               =  -0.41      215  |   -0.79 2429 |   +0.38 1195 |   +1.56 1429 |  Old Dominion
1918  Brandon Hall              =  -0.41       99  |   +0.17 1507 |   -0.58 2279 |   +2.54 1354 |  Duquesne
1919  Ty Robinson               =  -0.41      250  |   -0.21 1921 |   -0.20 1859 |   -6.27 2166 |  Central Ark.
1920  Jackson Paveletzke        =  -0.41      340  |   +0.24 1440 |   -0.65 2346 |   +2.73 1333 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Noah Pagotto              =  -0.41      351  |   -0.53 2205 |   +0.12 1491 |   -4.65 2013 |  Northern Ky.
1922  Binael Basil              =  -0.42      147  |   -0.95 2573 |   +0.53 1032 |   -8.68 2397 |  A&M-Corpus Christi
1923  Jaden Winston             =  -0.42      200  |   -0.45 2145 |   +0.04 1617 |   +3.55 1262 |  Pacific
1924  Trey Patterson            =  -0.42      237  |   -0.05 1744 |   -0.37 2033 |   -6.92 2224 |  Saint Peter's
1925  Myles Mayfield            =  -0.42      330  |   +0.04 1659 |   -0.46 2139 |   -6.93 2228 |  UNC Asheville
1926  Tyler Nelson              =  -0.42      283  |   +1.18  610 |   -1.60 3006 |   +5.61 1064 |  UNCW
1927  Jack Karasinski           =  -0.42      265  |   +0.26 1422 |   -0.68 2372 |   -2.43 1814 |  Northwestern
1928  Aaron Clark               =  -0.42      315  |   +0.33 1332 |   -0.76 2435 |   -4.77 2022 |  Little Rock
1929  Jah Hatchett              =  -0.42      302  |   -0.59 2256 |   +0.17 1442 |   +0.14 1565 |  Fairfield
1930  Cam'Ron Fletcher          =  -0.42      244  |   -0.79 2433 |   +0.37 1212 |   +9.01  798 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Ethan Kizer               =  -0.43      105  |   -0.08 1777 |   -0.35 2009 |   -2.42 1812 |  South Dakota
1932  Cameron Williams          =  -0.43      141  |   +0.47 1188 |   -0.90 2569 |   -2.99 1862 |  Kent St.
1933  Bennett Basich            =  -0.43      180  |   -0.61 2273 |   +0.18 1425 |   +0.58 1526 |  NIU
1934  Vernon Collins Jr.        =  -0.43      133  |   -1.53 2936 |   +1.10  566 |   -9.59 2474 |  UNC Greensboro
1935  Arterio Morris            =  -0.43      209  |   -0.55 2223 |   +0.12 1490 |   -0.97 1662 |  Tennessee St.
1936  Luka Toews                =  -0.44      204  |   -0.80 2442 |   +0.37 1217 |   +4.45 1169 |  Furman
1937  Max Alexander             =  -0.44      299  |   +0.90  820 |   -1.33 2877 |   +4.36 1183 |  Houston Christian
1938  Chiante Tramble           =  -0.44      128  |   +0.72  958 |   -1.16 2760 |   -8.35 2361 |  Northern Colo.
1939  Nikas Stuknys             =  -0.44      186  |   +0.37 1292 |   -0.81 2489 |   -1.70 1731 |  UT Martin
1940  Quinton Perkins II        =  -0.44      357  |   -0.12 1820 |   -0.32 1981 |   -8.07 2338 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Owen Kelly                =  -0.44      316  |   -0.31 2024 |   -0.13 1793 |   -4.83 2027 |  Lafayette
1942  Jacob Beccles             =  -0.44      210  |   -0.53 2202 |   +0.09 1543 |   +2.11 1385 |  Cornell
1943  TJ Robinson               =  -0.44      260  |   +0.01 1691 |   -0.45 2136 |   -1.45 1705 |  Longwood
1944  Trent Sisley              =  -0.44      106  |   +0.21 1465 |   -0.65 2351 |  +10.21  695 |  Indiana
1945  Jackson Kiss              =  -0.44      187  |   -0.90 2527 |   +0.46 1120 |   -2.32 1806 |  UNLV
1946  Jordan Stiemke            =  -0.45      342  |   +0.10 1582 |   -0.55 2228 |   -4.66 2014 |  Jacksonville St.
1947  Ousseynou Sambe           =  -0.45      149  |   -0.61 2274 |   +0.16 1450 |   -2.54 1825 |  UT Martin
1948  Aleksander Pachucki       =  -0.45      398  |   +0.01 1692 |   -0.46 2146 |  -10.77 2566 |  Bucknell
1949  Trey Beamer               =  -0.45      338  |   -0.39 2089 |   -0.06 1716 |   -1.06 1670 |  FIU
1950  Spence Wewe               =  -0.45      138  |   -0.23 1934 |   -0.22 1881 |  -10.26 2530 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Cheick Sylla              =  -0.45      108  |   -0.32 2036 |   -0.13 1796 |   -3.34 1892 |  Massachusetts
1952  Terrell Wright            =  -0.45      172  |   -0.62 2284 |   +0.17 1436 |   -6.29 2168 |  UTRGV
1953  Trent Middleton Jr.       =  -0.45      189  |   -0.76 2407 |   +0.30 1298 |   -4.44 1997 |  Louisiana
1954  Liam Koelsch              =  -0.46      152  |   +0.42 1252 |   -0.88 2545 |   -4.52 2003 |  Northeastern
1955  Adante’ Holiman           =  -0.46      274  |   +1.04  702 |   -1.49 2960 |   +1.09 1477 |  Old Dominion
1956  Preston Vandermyde        =  -0.46      159  |   +0.55 1111 |   -1.00 2638 |  -10.22 2529 |  Utah Tech
1957  DJ Hubbard                =  -0.46      315  |   -1.09 2688 |   +0.63  932 |   -2.19 1786 |  Charleston So.
1958  Ogbe Uagboe               =  -0.46      167  |   -0.46 2150 |   -0.00 1665 |   -8.07 2336 |  Cleveland St.
1959  CADE.TYSON                =  -0.47      116  |   +0.34 1327 |   -0.81 2482 |   -2.32 1805 |  Minnesota
1960  Mason Blazer              =  -0.47      191  |   +0.30 1368 |   -0.77 2449 |   -1.16 1679 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Chad Moodie               =  -0.47      231  |   +0.02 1676 |   -0.49 2173 |   -2.07 1778 |  App State
1962  Leif Moeller              =  -0.47      225  |   -0.36 2061 |   -0.11 1767 |   +3.21 1296 |  UTEP
1963  Julian Greer              =  -0.47       97  |   -0.35 2046 |   -0.12 1791 |  -23.69 3120 |  Southern U.
1964  Abdou Toure               =  -0.47      142  |   -0.03 1728 |   -0.44 2122 |   +8.62  826 |  Arkansas
1965  Hassan Washington         =  -0.47      175  |   -0.54 2207 |   +0.07 1578 |   -6.56 2187 |  Grambling
1966  Adrian Shackleton         =  -0.47      207  |   -0.19 1902 |   -0.28 1936 |   -5.57 2099 |  Tarleton St.
1967  Ahmad Henderson II        =  -0.47      217  |   -1.60 2968 |   +1.12  543 |   +3.32 1289 |  UIC
1968  Delang Muon               =  -0.48      251  |   -0.56 2235 |   +0.08 1554 |   +4.86 1127 |  Arkansas St.
1969  Samuel Nosakhare          =  -0.48      246  |   +0.14 1538 |   -0.62 2328 |  -12.47 2687 |  Gardner-Webb
1970  Chandler Jackson          =  -0.48      298  |   +0.81  887 |   -1.30 2850 |  -12.51 2691 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Amari McCottry            =  -0.48      309  |   -1.25 2791 |   +0.76  810 |   +5.04 1116 |  Saint Louis
1972  Isaiah Walter             =  -0.49      313  |   +0.23 1448 |   -0.72 2407 |   -2.10 1779 |  UMass Lowell
1973  Isak Homelius             =  -0.49      186  |   +0.65 1018 |   -1.14 2739 |  -10.14 2519 |  Eastern Wash.
1974  Shey Eberwein             =  -0.49      194  |   -0.14 1827 |   -0.36 2022 |   -7.50 2281 |  UTSA
1975  Matai Baptiste            =  -0.49      191  |   +0.52 1139 |   -1.01 2651 |   -0.52 1619 |  Boston U.
1976  Abdoulaye Fall            =  -0.49      186  |   -1.42 2872 |   +0.93  688 |   -7.29 2262 |  UAlbany
1977  Osmar Garcia-Araujo       =  -0.49      132  |   -0.48 2166 |   -0.02 1681 |   -2.25 1794 |  Liberty
1978  Taj Walters               =  -0.50      208  |   +1.04  696 |   -1.54 2983 |   -6.45 2181 |  Little Rock
1979  Tate McCubbin             =  -0.50      209  |   +0.89  825 |   -1.39 2911 |   -7.52 2282 |  UNI
1980  Emanuel Richards          =  -0.50      266  |   -0.99 2606 |   +0.48 1088 |   -0.16 1590 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Mikhail Dulkay            =  -0.50      203  |   -1.30 2814 |   +0.79  783 |   -7.15 2246 |  Louisiana
1982  Darnez Slater             =  -0.50      130  |   -0.95 2576 |   +0.45 1134 |   -8.32 2358 |  Montana St.
1983  Armonii Benjamin          =  -0.50       95  |   -0.62 2280 |   +0.11 1502 |  -22.71 3103 |  Southern U.
1984  Trevor Roe                =  -0.51      379  |   -0.26 1970 |   -0.24 1903 |   -8.65 2390 |  Le Moyne
1985  Jamar Livingston          =  -0.51      125  |   -1.50 2924 |   +0.99  644 |   -7.40 2272 |  Youngstown St.
1986  Deng Deng                 =  -0.51      117  |   -0.75 2396 |   +0.24 1379 |   -5.45 2089 |  Utah Valley
1987  Jerimiyah Smith           =  -0.51      120  |   -0.44 2133 |   -0.07 1727 |   -5.68 2119 |  UT Arlington
1988  Isaiah Langham            =  -0.52      200  |   +0.04 1658 |   -0.55 2241 |   -3.58 1919 |  Brown
1989  Segun Ezekiel Obe         =  -0.52       98  |   +0.71  970 |   -1.22 2803 |  -20.00 3039 |  Rider
1990  Will Feagles              =  -0.52      144  |   +0.30 1378 |   -0.81 2491 |   -3.10 1879 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Alexander Daushvili       =  -0.52      216  |   -0.86 2502 |   +0.35 1239 |   -1.56 1714 |  VMI
1992  Jarred Hall               =  -0.52      144  |   +0.46 1203 |   -0.98 2614 |   -3.23 1884 |  Middle Tenn.
1993  Jaylin Craine             =  -0.52      115  |   -0.41 2104 |   -0.11 1768 |  -26.73 3172 |  Alcorn
1994  Eric Chatfield Jr         =  -0.52      178  |   +0.15 1533 |   -0.67 2360 |   -9.16 2439 |  Bryant
1995  Ayden Johnson             =  -0.52      326  |   -0.07 1759 |   -0.45 2132 |   -5.80 2130 |  Merrimack
1996  Amaree Abram              =  -0.52      336  |   -1.15 2735 |   +0.63  937 |   -3.09 1877 |  Drexel
1997  Keegan Harvey             =  -0.52      302  |   -1.40 2865 |   +0.88  718 |   -7.54 2286 |  Bryant
1998  Max Garcia-Plata          =  -0.52      118  |   -0.52 2196 |   -0.01 1670 |  -16.24 2897 |  UIW
1999  RChaun King               =  -0.52      179  |   +0.35 1314 |   -0.88 2544 |  -19.97 3037 |  Southern U.
2000  Iliam Fevry               =  -0.53      194  |   +0.19 1491 |   -0.71 2400 |   -3.25 1885 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Sir Mohammed              =  -0.53      119  |   -0.64 2294 |   +0.11 1509 |   -2.70 1839 |  Penn
2002  Josiah Dotzler            =  -0.53      312  |   +0.01 1694 |   -0.54 2221 |   -3.54 1913 |  South Dakota
2003  Bryce Ford                =  -0.53      116  |   +0.63 1033 |   -1.16 2759 |   +6.47  987 |  Arizona St.
2004  Quinn Costello            =  -0.53      249  |   +0.62 1043 |   -1.15 2752 |   +1.37 1443 |  Michigan
2005  Colby Duggan              =  -0.54      243  |   -0.84 2479 |   +0.30 1297 |   +6.25 1007 |  Boston College
2006  T'Johnn Brown             =  -0.54      110  |   -0.36 2055 |   -0.18 1841 |   -7.67 2301 |  UTRGV
2007  Karon Boyd                =  -0.54      373  |   -0.47 2155 |   -0.07 1732 |   -6.90 2222 |  Mercer
2008  Melian Martinez           =  -0.54      111  |   -0.68 2339 |   +0.14 1466 |  -17.28 2941 |  Bethune-Cookman
2009  Amari Jedkins             =  -0.54      120  |   -0.44 2128 |   -0.11 1766 |  -10.42 2538 |  Montana
2010  Josh Harris               =  -0.54      311  |   +0.27 1405 |   -0.82 2492 |   -1.57 1717 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Jyi Dawkins               =  -0.54      140  |   -0.17 1869 |   -0.38 2040 |   -7.46 2276 |  Wofford
2012  Trevor Manhertz           =  -0.54      141  |   +0.62 1044 |   -1.16 2762 |  +10.07  706 |  Indiana
2013  Isaiah Carroll            =  -0.54      123  |   -1.17 2746 |   +0.62  945 |   -2.28 1803 |  Penn
2014  McCaden Adams             =  -0.55      336  |   +0.26 1424 |   -0.80 2477 |   -6.92 2225 |  Long Beach St.
2015  Stephen Williams          =  -0.55      271  |   +0.61 1051 |   -1.15 2754 |   -1.60 1721 |  South Alabama
2016  Bryson Cokley             =  -0.55      267  |   +0.54 1117 |   -1.09 2707 |   -5.53 2095 |  Elon
2017  Connor Dow                =  -0.55      182  |   +0.05 1644 |   -0.60 2302 |   -6.62 2196 |  Oral Roberts
2018  Todd Jones Jr.            =  -0.55      133  |   -0.15 1846 |   -0.40 2078 |   -5.74 2124 |  Louisiana
2019  Dennis Johnson III        =  -0.55      263  |   +0.81  890 |   -1.35 2892 |   -3.86 1946 |  Portland St.
2020  TJ Crumble                =  -0.55      148  |   -0.95 2572 |   +0.40 1181 |   +0.28 1555 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Lionel Larvadain          =  -0.55      136  |   -1.35 2846 |   +0.80  780 |  -19.75 3030 |  Southern U.
2022  EESHER.SINGH.SARAI        =  -0.55      175  |   +0.51 1149 |   -1.06 2688 |  -13.54 2757 |  Winthrop
2023  Chase Konieczny           =  -0.55      363  |   +1.14  629 |   -1.69 3041 |   -0.75 1636 |  FGCU
2024  Pedro Santos              =  -0.55      262  |   -0.14 1828 |   -0.42 2092 |   -9.36 2460 |  UAlbany
2025  Seth Joba                 =  -0.56      222  |   +0.82  879 |   -1.38 2909 |   -3.92 1950 |  Idaho
2026  Terry Coner Jr.           =  -0.56      338  |   -0.17 1881 |   -0.38 2045 |   -4.05 1962 |  California Baptist
2027  Quincy Wadley             =  -0.56      124  |   +0.87  849 |   -1.43 2933 |   +5.13 1109 |  Oklahoma
2028  Jared Taylor              =  -0.56      210  |   -2.00 3110 |   +1.44  360 |   -9.95 2504 |  Nicholls
2029  Makhai Valentine          =  -0.56      279  |   -0.65 2304 |   +0.09 1545 |   +8.45  835 |  George Mason
2030  Fredy-Salam Sylla         =  -0.56      210  |   -0.68 2338 |   +0.12 1495 |   -8.33 2359 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Aaron Womack III          =  -0.56      246  |   -0.20 1914 |   -0.36 2029 |  -12.48 2689 |  Milwaukee
2032  Malik Messina-Moore       =  -0.57      300  |   +0.51 1153 |   -1.07 2695 |   -0.85 1648 |  Illinois St.
2033  Landon Williams           =  -0.57      221  |   +0.45 1216 |   -1.02 2654 |   -5.48 2091 |  Dartmouth
2034  TJ Johnson                =  -0.57      296  |   -0.27 1974 |   -0.30 1962 |   -0.97 1661 |  VMI
2035  Noah Williams             =  -0.57      176  |   -1.56 2950 |   +0.99  647 |   -6.12 2153 |  Bradley
2036  Japhet Moupadele          =  -0.57      197  |   -0.73 2375 |   +0.15 1454 |   -7.76 2309 |  Youngstown St.
2037  Hudson Franz              =  -0.57      338  |   -0.79 2428 |   +0.22 1391 |   -6.86 2217 |  Maine
2038  Louis Hutchinson          =  -0.57      174  |   -0.30 2017 |   -0.27 1931 |  -14.02 2785 |  West Ga.
2039  Carson Johnson            =  -0.57      418  |   -0.26 1968 |   -0.31 1974 |   -5.59 2102 |  Denver
2040  Tyler McKinley            =  -0.57      146  |   -0.49 2174 |   -0.09 1744 |   +2.56 1349 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Neil Summers              =  -0.58       95  |   +0.59 1069 |   -1.16 2764 |   +4.83 1128 |  Wyoming
2042  Tate Laczkowski           =  -0.58      257  |   -0.91 2536 |   +0.33 1252 |   -4.52 2002 |  Army West Point
2043  Dean Hogans               =  -0.58      138  |   -0.28 1990 |   -0.30 1960 |   -3.54 1912 |  American
2044  Matt Mbole                =  -0.58       99  |   -1.24 2785 |   +0.65  915 |   -2.01 1768 |  UAB
2045  Aidan Able                =  -0.59      344  |   -1.39 2861 |   +0.80  777 |   -8.85 2412 |  UMBC
2046  Cutter Sisk               =  -0.59      158  |   +0.58 1078 |   -1.17 2768 |   -7.58 2289 |  Wofford
2047  LoLo Rudolph              =  -0.59      131  |   -0.20 1906 |   -0.39 2056 |  -10.71 2559 |  Montana
2048  Austin Goode              =  -0.59      203  |   -0.57 2243 |   -0.02 1682 |  -10.77 2567 |  Cal Poly
2049  Elijah Perkins            =  -0.59      188  |   -0.76 2409 |   +0.17 1432 |   -6.39 2175 |  Saint Peter's
2050  Sawyer Dotson             =  -0.59      163  |   -0.32 2033 |   -0.27 1928 |  -11.05 2589 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Jordan Pickett            =  -0.59      293  |   -0.77 2415 |   +0.18 1422 |   -6.14 2154 |  SIUE
2052  Nehemiah Reedus           =  -0.59      107  |   -1.04 2649 |   +0.45 1123 |   -9.70 2482 |  Delaware St.
2053  AJ Rodriguez              =  -0.59      167  |   -1.02 2635 |   +0.43 1148 |  -19.41 3013 |  Wagner
2054  JaVar Daniel              =  -0.60      110  |   +0.07 1623 |   -0.67 2361 |   -7.07 2237 |  Tarleton St.
2055  Kwame Evans Jr.           =  -0.61      227  |   -1.18 2756 |   +0.57  986 |   +2.46 1358 |  Villanova
2056  Holden Pierre-Louis       =  -0.61       93  |   -1.00 2618 |   +0.39 1190 |  -10.34 2534 |  Quinnipiac
2057  Ben Brown                 =  -0.61      158  |   -1.21 2773 |   +0.60  962 |   -0.50 1617 |  Dartmouth
2058  Mier Panoam               =  -0.61      328  |   +0.68 1001 |   -1.29 2844 |   -4.26 1982 |  UT Arlington
2059  Jadin Collins-Roberts     =  -0.61      274  |   -1.38 2857 |   +0.77  806 |   -2.59 1833 |  Marist
2060  Malek Gomma               =  -0.61      140  |   -0.36 2052 |   -0.26 1920 |   -1.43 1704 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Malik Ferguson            =  -0.62      188  |   -0.73 2377 |   +0.12 1492 |  -19.74 3029 |  Southern U.
2062  Dwayne Pierce             =  -0.62      322  |   +0.19 1496 |   -0.80 2479 |   -7.47 2277 |  Grambling
2063  Clem Edomwonyin           =  -0.62      222  |   -0.91 2539 |   +0.30 1306 |   -4.14 1969 |  Drexel
2064  Tyler Mason               =  -0.62      299  |   -1.38 2858 |   +0.76  809 |  -14.85 2827 |  N.C. Central
2065  Jaylen Curry              =  -0.62      282  |   -0.39 2083 |   -0.23 1885 |   +5.96 1035 |  Virginia Tech
2066  Samuel Hincapie           =  -0.62      317  |   -0.28 1986 |   -0.34 2004 |   -2.95 1858 |  North Dakota
2067  Clen David Jacob Moore    =  -0.62      177  |   +0.56 1103 |   -1.18 2774 |   -6.68 2202 |  Merrimack
2068  Aiden Disu                =  -0.62      293  |   -0.85 2495 |   +0.23 1384 |   -0.82 1645 |  Iona
2069  Caleb Smith               =  -0.63      109  |   -0.48 2168 |   -0.15 1808 |   -5.12 2060 |  CSUN
2070  Tayeshaun Smith           =  -0.63      164  |   -0.96 2585 |   +0.33 1258 |  -10.64 2552 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Bryson Wheatfall          =  -0.63       94  |   -0.73 2376 |   +0.10 1520 |  -12.32 2681 |  A&M-Corpus Christi
2072  A'lahn Sumler             =  -0.63      356  |   -0.24 1939 |   -0.40 2065 |   +7.30  930 |  Pittsburgh
2073  Jahvin Carter             =  -0.63      344  |   -0.29 2005 |   -0.34 2000 |   -2.97 1860 |  Middle Tenn.
2074  Samuel Obenjo             =  -0.63      242  |   -0.82 2461 |   +0.19 1419 |  -11.23 2601 |  Robert Morris
2075  Daemon Ely                =  -0.64      129  |   -0.74 2382 |   +0.10 1521 |   -5.26 2073 |  North Dakota
2076  Isaac Taveras             =  -0.64      310  |   -1.79 3045 |   +1.15  530 |   -6.34 2172 |  Southern Miss.
2077  Edouard Benoit            =  -0.64      216  |   +0.36 1311 |   -1.00 2636 |   -1.35 1698 |  Lehigh
2078  Ryan Curry                =  -0.64      361  |   +0.17 1509 |   -0.81 2490 |   -4.16 1972 |  Army West Point
2079  Rashawn Inglemon          =  -0.64      416  |   +1.03  708 |   -1.67 3031 |   -3.49 1908 |  Campbell
2080  Elliot Tulip              =  -0.65      116  |   -0.22 1929 |   -0.43 2105 |   -4.56 2007 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Robbie Long III           =  -0.65      194  |   -1.07 2672 |   +0.43 1150 |   -7.84 2319 |  Loyola Maryland
2082  Dom Aekins                =  -0.65      330  |   -0.28 1992 |   -0.37 2034 |   -6.89 2221 |  Youngstown St.
2083  Dylan Godfrey             =  -0.65      272  |   +0.02 1674 |   -0.68 2368 |   -2.59 1832 |  Binghamton
2084  Ryan Williams             =  -0.65      122  |   +0.19 1489 |   -0.84 2517 |   -8.70 2400 |  Northeastern
2085  Amani Lyles               =  -0.65      117  |   -0.99 2608 |   +0.33 1253 |   +6.86  960 |  Cincinnati
2086  DJ Dudley                 =  -0.66      249  |   -1.45 2886 |   +0.79  787 |   -8.04 2333 |  New Mexico St.
2087  Semetri (TT) Carr         =  -0.66      217  |   +0.08 1611 |   -0.73 2423 |   +3.57 1260 |  California
2088  Bryce Adams               =  -0.66       97  |   -0.37 2067 |   -0.29 1943 |  -12.85 2714 |  South Carolina St.
2089  Lincoln Goodwin           =  -0.66      346  |   +1.41  472 |   -2.07 3150 |   +1.81 1407 |  Kansas City
2090  Alex Egbuonu              =  -0.66      105  |   +0.02 1683 |   -0.67 2366 |   +9.43  752 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Alex Godley               =  -0.66      249  |   +0.30 1377 |   -0.95 2598 |   -6.60 2193 |  West Florida
2092  Eric Acker                =  -0.66      375  |   -0.54 2214 |   -0.12 1782 |   -6.08 2151 |  Northern Ky.
2093  Jason Singleton           =  -0.66      207  |   +0.05 1640 |   -0.71 2399 |   -8.55 2381 |  Harvard
2094  Mathis Courbon            =  -0.66      128  |   -0.91 2538 |   +0.25 1360 |   +9.35  759 |  Murray St.
2095  Novak Manojlovic          =  -0.66      119  |   -0.61 2276 |   -0.05 1710 |   -9.75 2486 |  Manhattan
2096  Brian Amuneke             =  -0.66      321  |   +1.17  613 |   -1.84 3088 |   -0.58 1624 |  Fresno St.
2097  Sam Donald                =  -0.66      389  |   +0.57 1096 |   -1.23 2808 |   -6.70 2204 |  Bellarmine
2098  Mathieu Grujicic          =  -0.67      306  |   -0.25 1957 |   -0.42 2090 |   -7.64 2297 |  Radford
2099  Dionjahe Thomas           =  -0.67      137  |   -0.32 2029 |   -0.35 2017 |   -9.27 2448 |  Northwestern St.
2100  Jaden Jackson             =  -0.67      388  |   +0.45 1214 |   -1.12 2730 |   +1.65 1420 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Randall Pettus II         =  -0.67      311  |   -0.16 1866 |   -0.51 2188 |   -6.11 2152 |  Elon
2102  Luca Soroa Schaller       =  -0.67      385  |   +0.02 1673 |   -0.69 2385 |  -10.91 2582 |  Bucknell
2103  Chris Uwayo Jr            =  -0.67      127  |   -0.87 2506 |   +0.20 1408 |   -5.67 2116 |  UTRGV
2104  Kellen Robinson           =  -0.67      153  |   -0.50 2188 |   -0.17 1824 |   -8.18 2350 |  Lindenwood
2105  Gavin Headings            =  -0.67      127  |   +0.22 1458 |   -0.89 2553 |  -10.11 2516 |  Cleveland St.
2106  Kevin Gad                 =  -0.67      107  |   +0.57 1082 |   -1.24 2817 |   +0.45 1546 |  Saint Mary's (CA)
2107  KJ Martin Jr.             =  -0.67      235  |   -0.03 1732 |   -0.64 2340 |   +1.71 1414 |  San Jose St.
2108  Juan Cranford, Jr.        =  -0.67      176  |   +0.08 1615 |   -0.75 2432 |   -2.66 1835 |  Bowling Green
2109  Ayuba Bryant Jr.          =  -0.68      257  |   -0.69 2346 |   +0.01 1646 |   -5.51 2094 |  North Florida
2110  Jeremiah Evans            =  -0.68      122  |   -1.07 2668 |   +0.39 1194 |  -10.11 2515 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Kam Sanders               =  -0.68      377  |   +1.11  650 |   -1.79 3073 |   -1.09 1674 |  Air Force
2112  Christian Jones           =  -0.68      170  |   -1.13 2716 |   +0.45 1129 |   -7.53 2283 |  Long Beach St.
2113  Krystian Lewis            =  -0.68      423  |   -0.14 1835 |   -0.54 2226 |   +0.78 1504 |  Tulane
2114  EJ Ryans                  =  -0.68      322  |   +0.39 1273 |   -1.08 2698 |   +2.57 1348 |  South Dakota St.
2115  Steven Reynolds III       =  -0.69      198  |   -1.08 2675 |   +0.39 1187 |   -5.87 2137 |  California Baptist
2116  Jayden Williams           =  -0.69      193  |   -0.55 2226 |   -0.14 1799 |   -5.10 2057 |  Ga. Southern
2117  Jayson Peterson           =  -0.69      202  |   -1.10 2693 |   +0.41 1169 |   -7.13 2244 |  UTSA
2118  KaiMani Murdock           =  -0.69      154  |   -2.09 3134 |   +1.40  385 |   -8.94 2424 |  Lafayette
2119  Yohandry Ortiz            =  -0.69      147  |   +0.04 1652 |   -0.73 2422 |  -14.62 2817 |  LSU New Orleans
2120  Cameron Brown             =  -0.69      139  |   -0.15 1858 |   -0.54 2225 |   -8.47 2369 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Latief Lorenzano-White    =  -0.69      329  |   -0.22 1930 |   -0.47 2154 |   -3.50 1909 |  Drexel
2122  Chase DeGraffenried       =  -0.69      209  |   -0.79 2431 |   +0.10 1530 |  -10.94 2583 |  Southern Utah
2123  DJ Shine                  =  -0.69      295  |   -0.81 2448 |   +0.11 1500 |   -6.22 2161 |  West Florida
2124  Romari Robinson           =  -0.70      111  |   -0.32 2035 |   -0.38 2037 |  -11.54 2625 |  Sacramento St.
2125  Peter Kramer              =  -0.70      116  |   +0.36 1306 |   -1.06 2684 |   -3.20 1882 |  Lehigh
2126  Brannon Martinsen         =  -0.70      116  |   -1.51 2928 |   +0.81  773 |   +0.65 1519 |  San Diego
2127  Markus Pastorcic-Straun   =  -0.70      166  |   +0.01 1698 |   -0.71 2397 |   -3.67 1929 |  IU Indy
2128  Clayton Jewell            =  -0.70       93  |   -0.43 2117 |   -0.28 1937 |  -13.87 2776 |  Southeast Mo. St.
2129  Timo George               =  -0.70      240  |   -0.47 2158 |   -0.23 1887 |   -7.21 2251 |  Portland
2130  Peyton Heiss              =  -0.70      237  |   -0.66 2311 |   -0.05 1709 |   -2.88 1851 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Kaidon Rayfield           =  -0.71      163  |   -1.11 2699 |   +0.40 1179 |  -10.56 2544 |  Northern Colo.
2132  Chris Morgan              =  -0.71      179  |   -0.33 2039 |   -0.38 2041 |   -6.56 2188 |  Purdue Fort Wayne
2133  Jerry Guerrero            =  -0.71      137  |   +0.45 1215 |   -1.16 2761 |  -13.86 2774 |  Canisius
2134  Caleb Walker              =  -0.71      377  |   +0.31 1363 |   -1.02 2657 |   -0.98 1663 |  Air Force
2135  Adam Oumiddoch            =  -0.71      114  |   +0.34 1325 |   -1.06 2681 |   +3.26 1293 |  Villanova
2136  Jordan Clark              =  -0.72      275  |   -1.31 2827 |   +0.59  968 |  -10.63 2550 |  Montana
2137  Sami Pissis               =  -0.72      258  |   +0.19 1495 |   -0.91 2576 |   -6.40 2177 |  Alabama A&M
2138  Xavier Booker             =  -0.72      174  |   +0.02 1682 |   -0.74 2425 |   +4.31 1188 |  UCLA
2139  Kase Wynott               =  -0.72      308  |   +0.10 1581 |   -0.83 2498 |   -4.16 1971 |  Idaho
2140  Maurice Vassel            =  -0.73      132  |   -1.09 2680 |   +0.36 1227 |  -16.11 2895 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Jaiden Martin             =  -0.73      208  |   +0.18 1499 |   -0.91 2574 |   -1.51 1711 |  Eastern Mich.
2142  Ross Candelino            =  -0.73      370  |   +0.30 1374 |   -1.03 2664 |   -0.80 1642 |  Fresno St.
2143  Jacob Taylor              =  -0.74      340  |   -1.06 2664 |   +0.32 1268 |   -2.47 1818 |  Charleston So.
2144  Chance Puryear            =  -0.74      262  |   +0.54 1121 |   -1.28 2838 |   -6.71 2205 |  Indiana St.
2145  JR Jacobs                 =  -0.74      304  |   -0.31 2020 |   -0.43 2110 |   -6.95 2229 |  FDU
2146  Josiah LeGree             =  -0.74      160  |   +0.32 1344 |   -1.06 2687 |   -8.48 2372 |  UTSA
2147  Ray Cuevas                =  -0.74      208  |   -2.19 3154 |   +1.44  353 |   -4.90 2039 |  Brown
2148  Neo Avdalas               =  -0.74      100  |   -0.13 1826 |   -0.61 2320 |   +2.31 1368 |  North Carolina
2149  Bukky Oboye               =  -0.74      190  |   +0.64 1027 |   -1.39 2912 |   +7.24  935 |  Auburn
2150  Duane Thompson            =  -0.75      253  |   -0.16 1859 |   -0.59 2294 |   -8.09 2341 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Jaquan Johnson            =  -0.75      203  |   -0.18 1884 |   -0.57 2264 |   +8.10  863 |  Iowa St.
2152  Izaiah Day                =  -0.75      148  |   +0.46 1202 |   -1.21 2791 |  -12.18 2675 |  Morehead St.
2153  Jack Medalie              =  -0.75      140  |   -1.03 2645 |   +0.29 1323 |  -11.65 2637 |  Stonehill
2154  Chancellor Perkins        =  -0.75      107  |   -0.44 2126 |   -0.31 1977 |  -11.20 2596 |  Grambling
2155  JJ Chaikovsky             =  -0.75      125  |   -0.28 1985 |   -0.47 2160 |   -9.21 2443 |  Long Beach St.
2156  Isaiah Manning            =  -0.75      199  |   -1.13 2712 |   +0.37 1209 |  -10.03 2509 |  Western Caro.
2157  Robert Jennings           =  -0.75      139  |   -0.96 2591 |   +0.21 1399 |   +0.52 1533 |  Maryland
2158  Isaiah Kerr               =  -0.75       95  |   +0.36 1309 |   -1.11 2722 |   -4.18 1973 |  Hawaii
2159  Duce Paschal              =  -0.76      206  |   -0.51 2192 |   -0.25 1908 |   -6.79 2210 |  Indiana St.
2160  Edwin Daniel              =  -0.76       99  |   -1.52 2935 |   +0.77  807 |   -1.63 1724 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Filip Radaković           =  -0.76      107  |   -0.66 2318 |   -0.10 1751 |   -2.86 1850 |  Lamar University
2162  Drew Steffe               =  -0.76      336  |   -0.17 1878 |   -0.59 2287 |   -6.02 2147 |  Buffalo
2163  Ryder Bradley             =  -0.76      329  |   +0.48 1180 |   -1.24 2813 |  -15.34 2847 |  Oakland
2164  Benjamin Thornbrue        =  -0.76      210  |   -0.57 2240 |   -0.19 1853 |   -6.47 2183 |  Bradley
2165  Garrett Shoemaker         =  -0.76      284  |   +1.11  651 |   -1.87 3101 |  -10.12 2518 |  Southeastern La.
2166  Christian Green           =  -0.76      200  |   -0.38 2073 |   -0.39 2049 |   -1.67 1728 |  SFA
2167  Jeremiah Quigley          =  -0.77      366  |   -0.05 1748 |   -0.71 2403 |   -2.25 1793 |  Binghamton
2168  Vasileious Pourlidas      =  -0.77      196  |   +0.88  841 |   -1.64 3023 |   -2.94 1857 |  N.C. A&T
2169  Aaron Gutman              =  -0.77      265  |   -0.65 2307 |   -0.12 1783 |   -2.83 1847 |  Evansville
2170  Donovan Rakotonanahary    =  -0.77      212  |   -0.39 2084 |   -0.38 2044 |   -6.91 2223 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Lance Carr                =  -0.77      251  |   -1.66 2997 |   +0.89  709 |  -15.26 2844 |  ULM
2172  Grant Stubblefield        =  -0.77      275  |   -0.70 2357 |   -0.07 1725 |   -9.30 2454 |  Omaha
2173  Michael Parrotta          =  -0.77      131  |   -0.89 2517 |   +0.12 1494 |   -7.01 2234 |  Quinnipiac
2174  Davion Cunningham         =  -0.77      119  |   +0.12 1557 |   -0.89 2555 |  -10.63 2551 |  Morehead St.
2175  Jalen Harper              =  -0.77      130  |   +0.44 1237 |   -1.21 2792 |   +3.47 1271 |  Rhode Island
2176  Jaxon Richardson          =  -0.77      161  |   -0.15 1841 |   -0.63 2334 |   -1.82 1741 |  Alabama
2177  Martin Minarovjech        =  -0.78       93  |   -0.61 2278 |   -0.16 1820 |   -3.74 1938 |  Lamar University
2178  Ethan Griffin             =  -0.78      112  |   -0.89 2519 |   +0.12 1498 |  -23.98 3124 |  Alcorn
2179  Vukasin Todorovic         =  -0.78      105  |   -1.16 2743 |   +0.38 1200 |   -6.86 2218 |  Niagara
2180  Isaiah Buckley            =  -0.78      121  |   -0.93 2556 |   +0.15 1460 |  -15.53 2861 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  ND Okafor                 =  -0.78      152  |   -1.23 2781 |   +0.45 1127 |   +4.20 1199 |  Mississippi St.
2182  Cole McCormick            =  -0.78      212  |   +0.28 1402 |   -1.06 2682 |   -7.98 2329 |  Central Ark.
2183  Lureon Walker             =  -0.78      111  |   -0.95 2578 |   +0.17 1440 |  -13.34 2742 |  Monmouth
2184  Amare Hereford            =  -0.78      357  |   +0.29 1385 |   -1.07 2694 |  -13.10 2734 |  Milwaukee
2185  Andrew Alia               =  -0.79      300  |   +0.37 1299 |   -1.16 2755 |   -1.35 1697 |  Drake
2186  Musa Sagnia               =  -0.79      129  |   -0.78 2419 |   -0.01 1678 |   +3.73 1246 |  Virginia Tech
2187  Josiah Sabino             =  -0.79      369  |   -0.02 1718 |   -0.77 2446 |   -4.88 2033 |  Manhattan
2188  LJ Wells                  =  -0.79       97  |   -0.00 1706 |   -0.78 2465 |   -2.33 1808 |  Louisville
2189  Noah Otshudi              =  -0.79      402  |   -1.04 2651 |   +0.25 1352 |   +1.99 1396 |  Marshall
2190  Etienne Strothers         =  -0.79      251  |   -0.94 2563 |   +0.15 1459 |   -9.23 2445 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  George Natsvlishvili      =  -0.79      221  |   +0.30 1376 |   -1.09 2705 |   -9.51 2471 |  Winthrop
2192  Isaiah Sullivan           =  -0.79      284  |   +0.15 1524 |   -0.95 2594 |   -3.92 1949 |  Delaware St.
2193  Hassan Koureissi          =  -0.80      188  |   -1.70 3012 |   +0.90  703 |   +0.61 1522 |  Fordham
2194  Deshaun Jackson Jr.       =  -0.80      297  |   -1.09 2682 |   +0.29 1312 |   -6.59 2192 |  South Carolina St.
2195  Trey Lewis                =  -0.80      304  |   +0.07 1624 |   -0.87 2534 |   -8.76 2404 |  Ball St.
2196  Mambourou Mara            =  -0.80      215  |   +0.02 1679 |   -0.82 2493 |   +3.02 1310 |  Houston Christian
2197  Thomas Batties II         =  -0.80      289  |   -1.71 3020 |   +0.91  698 |   -9.27 2447 |  Harvard
2198  David Bolden              =  -0.80      454  |   -1.34 2841 |   +0.54 1021 |  -10.84 2574 |  NJIT
2199  Brandon Stores Jr.        =  -0.81      286  |   -1.33 2836 |   +0.53 1037 |  -11.57 2627 |  NJIT
2200  Mark Brown                =  -0.81      293  |   +0.21 1468 |   -1.02 2653 |   -7.90 2322 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Deke Thompson             =  -0.81      271  |   -0.55 2218 |   -0.26 1923 |  -10.90 2581 |  Omaha
2202  Kellen Hampton            =  -0.81       93  |   +0.01 1690 |   -0.82 2495 |   -2.36 1809 |  Hawaii
2203  Mateen Rafiq              =  -0.81      219  |   -0.23 1933 |   -0.58 2278 |   -0.63 1628 |  Cornell
2204  Cole Scherer              =  -0.81      243  |   -1.11 2701 |   +0.30 1301 |  -11.70 2642 |  Eastern Wash.
2205  Alessandro Perotti        =  -0.82      189  |   -1.12 2706 |   +0.30 1296 |   -8.68 2396 |  USC Upstate
2206  Xavier Thomas             =  -0.83      300  |   -1.92 3090 |   +1.09  573 |   -8.67 2393 |  Saint Peter's
2207  Anderson Diaz             =  -0.83      172  |   -0.51 2191 |   -0.32 1984 |   -2.59 1834 |  Alabama
2208  Nick Coval                =  -0.83      111  |   -1.47 2902 |   +0.63  931 |   +2.54 1353 |  Davidson
2209  Gabe Cupps                =  -0.83      252  |   -0.45 2139 |   -0.39 2048 |   +2.06 1389 |  UIC
2210  Justin Burns              =  -0.83      146  |   -0.48 2165 |   -0.36 2023 |   -0.12 1588 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Mike Price                =  -0.83      302  |   +0.19 1487 |   -1.02 2659 |  -12.61 2698 |  Chicago St.
2212  Brady Shoulders           =  -0.84      375  |   -0.27 1976 |   -0.57 2262 |   -8.98 2426 |  Mercer
2213  Eli Greenberg             =  -0.84      218  |   -1.25 2793 |   +0.42 1162 |  -11.52 2624 |  Stonehill
2214  KJ Torbert                =  -0.84       97  |   +0.89  821 |   -1.74 3052 |   -6.20 2157 |  Bowling Green
2215  Noah Treadwell            =  -0.84      261  |   -1.15 2738 |   +0.31 1280 |   -7.83 2318 |  South Carolina St.
2216  Patrick Tivnan Jr.        =  -0.84      147  |   -0.29 2001 |   -0.55 2239 |   -2.69 1837 |  Dartmouth
2217  Jaylen Robinson           =  -0.84      266  |   +0.21 1471 |   -1.05 2677 |   -3.61 1923 |  Sacred Heart
2218  Mihailo Stijovic          =  -0.84       94  |   -1.40 2864 |   +0.55 1006 |  -19.85 3033 |  Florida A&M
2219  CJ Jones                  =  -0.85      372  |   -1.34 2843 |   +0.50 1067 |   +1.29 1451 |  Pacific
2220  Tony Duckett              =  -0.85      274  |   -0.07 1761 |   -0.78 2458 |   -4.24 1980 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Dalen Davis               =  -0.85      152  |   -1.52 2933 |   +0.68  895 |   -5.54 2097 |  Princeton
2222  Sherman Weatherspoon IV   =  -0.85      132  |   -1.17 2751 |   +0.33 1262 |   -3.94 1952 |  Utah Valley
2223  Rickey Bradley            =  -0.85      281  |   -0.81 2446 |   -0.04 1702 |   -1.73 1737 |  VMI
2224  Dre Kindell               =  -0.85      365  |   +0.47 1189 |   -1.32 2867 |   -0.75 1637 |  Drake
2225  Kole Hanson               =  -0.85      254  |   -1.12 2709 |   +0.27 1337 |  -11.82 2654 |  Holy Cross
2226  Alex Doyle                =  -0.85      207  |   +0.48 1185 |   -1.33 2876 |  -16.04 2884 |  Stetson
2227  Thomas Allard             =  -0.86      337  |   +0.40 1262 |   -1.26 2829 |   +3.34 1287 |  Penn St.
2228  Eli Rice                  =  -0.86       94  |   -0.50 2187 |   -0.36 2024 |  -11.82 2656 |  Middle Tenn.
2229  Kelvin Odih               =  -0.86      169  |   -0.52 2199 |   -0.34 1999 |   -0.36 1608 |  Fordham
2230  Vuk Boskovic              =  -0.86      249  |   -1.94 3099 |   +1.08  578 |  -15.24 2842 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Ian Imegwu                =  -0.86      111  |   -0.41 2103 |   -0.45 2137 |   -3.58 1918 |  Cornell
2232  Deuce Jones               =  -0.86      322  |   +0.02 1680 |   -0.88 2547 |   -2.43 1815 |  UAB
2233  Roi Behar                 =  -0.86      274  |   -1.06 2663 |   +0.19 1413 |   -8.76 2405 |  Bryant
2234  Maleek Arington           =  -0.86      199  |   -0.42 2116 |   -0.44 2121 |   +6.67  970 |  Seattle U
2235  Oswin Erhunmwunse         =  -0.87      150  |   -0.62 2281 |   -0.25 1911 |   +3.35 1285 |  Creighton
2236  Ty Davis                  =  -0.87      268  |   +0.61 1054 |   -1.47 2958 |   -4.03 1959 |  Samford
2237  Jaiden Haynes             =  -0.87      356  |   -0.48 2169 |   -0.39 2053 |   -6.69 2203 |  Youngstown St.
2238  Evan Ramsey               =  -0.87      195  |   -0.38 2072 |   -0.49 2175 |   -7.56 2287 |  Wofford
2239  Jack Whitbourn            =  -0.87      216  |   +0.11 1568 |   -0.98 2623 |   +1.42 1439 |  Fordham
2240  Filip Brankovic           =  -0.88      132  |   -1.16 2741 |   +0.28 1327 |   +4.56 1162 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Bobby Crawford Jr         =  -0.88      181  |   -0.40 2095 |   -0.48 2163 |   -6.61 2194 |  UTRGV
2242  Drew Harris               =  -0.88      286  |   -0.93 2560 |   +0.05 1597 |   -2.26 1796 |  Howard
2243  Malachi Johnson           =  -0.88      284  |   -0.58 2252 |   -0.30 1963 |  -11.97 2662 |  Idaho St.
2244  Zyree Collins             =  -0.88      373  |   -1.09 2689 |   +0.21 1396 |   -7.61 2290 |  Austin Peay
2245  Mike Williams III         =  -0.88      101  |   -1.01 2625 |   +0.13 1482 |   -1.21 1685 |  Tulsa
2246  Lucas Hobin               =  -0.88      334  |   +0.34 1328 |   -1.22 2801 |   -1.05 1669 |  Air Force
2247  Jose Roberto Tanchyn      =  -0.88      201  |   -1.43 2876 |   +0.54 1017 |   +0.60 1523 |  San Diego
2248  Hudson Ward               =  -0.89      236  |   +0.58 1077 |   -1.47 2957 |   -5.31 2078 |  Idaho
2249  Regimantas Ciunys         =  -0.89      122  |   -1.48 2908 |   +0.59  969 |  -11.84 2657 |  UMBC
2250  Deuce Drake               =  -0.89      123  |   +0.50 1161 |   -1.39 2910 |   -5.66 2110 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Jackson Crawford          =  -0.89      312  |   -0.20 1908 |   -0.69 2379 |   -3.43 1899 |  Charleston So.
2252  Demari Williams           =  -0.89      107  |   +0.13 1549 |   -1.02 2655 |   -8.48 2371 |  UTSA
2253  Julius Clark              =  -0.90      131  |   -1.21 2770 |   +0.31 1288 |  -12.57 2695 |  North Ala.
2254  Braden Housley            =  -0.90      242  |   -0.17 1876 |   -0.73 2421 |   -3.62 1925 |  Utah Valley
2255  Jack Smiley               =  -0.90      294  |   +0.02 1677 |   -0.92 2579 |   -1.98 1760 |  Belmont
2256  Jake Blackburn            =  -0.91      134  |   -0.36 2056 |   -0.55 2242 |   -4.01 1956 |  Binghamton
2257  Matthew Zobrist           =  -0.91      175  |   +0.20 1476 |   -1.12 2723 |   -3.32 1890 |  Belmont
2258  Kevin de Kovachich        =  -0.91      117  |   -0.72 2372 |   -0.19 1847 |   -6.47 2184 |  Middle Tenn.
2259  Afan Trnka                =  -0.91      230  |   -1.27 2795 |   +0.36 1228 |   -9.05 2430 |  Southern Ind.
2260  Javion Guy-King           =  -0.91      194  |   -1.05 2659 |   +0.14 1465 |   -6.38 2173 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Alessio Calamita          =  -0.92      177  |   -0.57 2246 |   -0.34 2003 |   -7.49 2280 |  Indiana St.
2262  Gabrielius Jokubauskas    =  -0.92      162  |   +0.18 1502 |   -1.10 2712 |   -9.67 2479 |  Northern Ky.
2263  Dante Kearse              =  -0.92      251  |   +0.09 1594 |   -1.01 2642 |   -7.39 2271 |  Queens (NC)
2264  Ben Tweedy                =  -0.92      227  |   -0.39 2088 |   -0.53 2208 |   -6.73 2207 |  Manhattan
2265  Colin Smith               =  -0.92      185  |   -1.23 2780 |   +0.31 1284 |   -5.63 2107 |  Northwestern
2266  Belal El Shakery          =  -0.92      135  |   +0.15 1532 |   -1.07 2690 |  -19.34 3009 |  Oakland
2267  Kilian Brockhoff          =  -0.92      136  |   -1.01 2629 |   +0.09 1539 |   -4.40 1994 |  Eastern Mich.
2268  Ivan Juric                =  -0.92      327  |   +0.20 1482 |   -1.12 2729 |   +0.68 1515 |  Penn St.
2269  Isaiah Vick               =  -0.92      271  |   -1.42 2875 |   +0.50 1065 |   -8.40 2365 |  Northwestern St.
2270  O'Marion Harvey           =  -0.92      163  |   -0.07 1765 |   -0.85 2519 |  -12.99 2724 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Darryl Simmons II         =  -0.93       99  |   -0.50 2180 |   -0.43 2109 |   +0.04 1572 |  Villanova
2272  Donovan Oday              =  -0.93      306  |   +0.98  751 |   -1.91 3112 |   -5.29 2076 |  Troy
2273  Stefan Marjanovic         =  -0.93      122  |   -1.10 2694 |   +0.17 1435 |  -13.78 2770 |  Monmouth
2274  Isaiah Rogers             =  -0.93      143  |   -0.65 2306 |   -0.28 1941 |   +3.33 1288 |  Stanford
2275  Melakih Cunningham        =  -0.93      232  |   -0.10 1801 |   -0.83 2505 |   -9.61 2476 |  Missouri St.
2276  ArDarius Grayson          =  -0.94      294  |   +0.60 1063 |   -1.54 2981 |  -14.02 2784 |  Weber St.
2277  Matheo Coffi              =  -0.94      339  |   -0.82 2462 |   -0.11 1781 |  -10.85 2575 |  NJIT
2278  Josh Ojianwuna            =  -0.94      114  |   +0.04 1654 |   -0.98 2617 |   +1.20 1467 |  Ohio St.
2279  Christopher Parker        =  -0.94      187  |   -2.31 3172 |   +1.37  392 |   -8.93 2423 |  South Carolina St.
2280  Zion Sensley              =  -0.94      406  |   -0.35 2047 |   -0.59 2296 |   -1.67 1729 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Dylan Sanders             =  -0.94      209  |   -0.04 1739 |   -0.90 2570 |  -14.25 2800 |  Southern Utah
2282  Darius Carr               =  -0.95      122  |   -0.80 2438 |   -0.15 1813 |  -10.15 2523 |  UTRGV
2283  Jordyn Kee                =  -0.95      132  |   -1.11 2704 |   +0.16 1443 |  -11.49 2622 |  Radford
2284  Dwayne Wimbley, Jr.       =  -0.95      360  |   -1.47 2901 |   +0.51 1051 |   -0.84 1646 |  Massachusetts
2285  Logan Woods               =  -0.95      379  |   +0.35 1316 |   -1.30 2856 |   -5.06 2055 |  Niagara
2286  Kenneth Francis Jr.       =  -0.95      111  |   +0.32 1342 |   -1.28 2837 |   -5.95 2142 |  Brown
2287  Eli Pippins               =  -0.95      296  |   -0.80 2444 |   -0.15 1812 |  -22.41 3097 |  Mississippi Val.
2288  Eli DeLaurier             =  -0.95      168  |   -0.08 1776 |   -0.87 2542 |   -4.83 2028 |  East Carolina
2289  Ethan Connery             =  -0.95      238  |   +0.51 1151 |   -1.46 2955 |   -8.75 2403 |  William & Mary
2290  Kyler D'Augustino         =  -0.95      141  |   -1.13 2713 |   +0.17 1434 |   -2.14 1784 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Shamiere Green            =  -0.96      303  |   -1.55 2943 |   +0.59  971 |   -7.01 2233 |  Lindenwood
2292  Jack Collins              =  -0.96      389  |   -1.54 2939 |   +0.58  978 |  -11.21 2598 |  Monmouth
2293  Kosy Akametu              =  -0.96      124  |   -0.78 2421 |   -0.18 1836 |   -9.36 2461 |  Iona
2294  Thiago Sucatzky           =  -0.96      289  |   +0.48 1183 |   -1.44 2945 |  -18.35 2975 |  Stetson
2295  EJ Mosley                 =  -0.96      270  |   -0.12 1824 |   -0.84 2512 |   -5.68 2117 |  Purdue Fort Wayne
2296  Augusto Cassia            =  -0.96      203  |   -1.83 3059 |   +0.87  730 |   +1.96 1399 |  UTEP
2297  Jaevian Alston            =  -0.97      108  |   -0.36 2057 |   -0.61 2315 |  -10.67 2556 |  Coastal Carolina
2298  David Jevtic              =  -0.97      290  |   +0.42 1250 |   -1.39 2914 |   -7.61 2291 |  FDU
2299  Anthony Parker            =  -0.97      334  |   -1.20 2769 |   +0.24 1377 |   -5.70 2120 |  Delaware St.
2300  Dylan Faulkner            =  -0.97      334  |   +0.40 1267 |   -1.37 2900 |   -0.74 1635 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Carson Vis                =  -0.97      348  |   +0.17 1514 |   -1.14 2741 |   -8.77 2406 |  UNI
2302  Isaiah Kalala             =  -0.97      117  |   -1.28 2802 |   +0.31 1287 |   -7.21 2250 |  Longwood
2303  Cam Cole                  =  -0.97      274  |   -1.69 3011 |   +0.72  849 |   -9.50 2469 |  Navy
2304  Curtis Stinson Jr.        =  -0.98      262  |   -1.34 2839 |   +0.36 1221 |  -11.04 2588 |  Cleveland St.
2305  Caden Diggs               =  -0.98      107  |   +0.28 1398 |   -1.26 2826 |  -10.83 2573 |  Troy
2306  Delyle Williams           =  -0.98      195  |   -0.19 1889 |   -0.79 2473 |  -18.41 2979 |  Jackson St.
2307  Mason Nicholson           =  -0.98      154  |   -0.27 1977 |   -0.72 2406 |   -6.15 2155 |  Georgia St.
2308  Ore Odutayo               =  -0.98      287  |   -1.28 2805 |   +0.30 1304 |   -1.95 1755 |  Iona
2309  Chris Komin               =  -0.99      312  |   +0.79  903 |   -1.77 3063 |  -10.75 2563 |  Northern Ariz.
2310  Cooper Kesler             =  -0.99      354  |   -0.38 2077 |   -0.60 2311 |   -6.66 2201 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  DeVontes Cobbs            =  -0.99      111  |   -0.10 1797 |   -0.89 2554 |  -10.02 2508 |  Alabama A&M
2312  Raúl Villar               =  -0.99      267  |   +0.10 1583 |   -1.09 2701 |   -7.21 2252 |  Elon
2313  Tyler Kropp               =  -0.99      224  |   -1.93 3095 |   +0.94  671 |   -7.67 2299 |  Washington St.
2314  Yaniel Rivera             =  -0.99      268  |   -0.96 2582 |   -0.03 1696 |   -6.21 2159 |  Abilene Christian
2315  Jaylan Ouwinga            =  -0.99      377  |   -0.54 2213 |   -0.45 2133 |   -3.59 1921 |  Toledo
2316  Justin Payne              =  -0.99      107  |   -1.11 2703 |   +0.12 1488 |  -16.49 2907 |  Morehead St.
2317  Jordan Brathwaite         =  -1.00      297  |   -0.88 2511 |   -0.12 1784 |   -8.63 2389 |  Yale
2318  Casmir Chavis             =  -1.00      336  |   -1.92 3092 |   +0.92  689 |   -0.48 1616 |  North Texas
2319  Kerrington Kiel           =  -1.00      297  |   -0.23 1935 |   -0.77 2445 |   -6.30 2170 |  Troy
2320  Khalon Hudson             =  -1.00      112  |   -0.60 2261 |   -0.40 2080 |  -12.47 2688 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  John Squire               =  -1.00      290  |   -0.60 2265 |   -0.40 2075 |   -5.12 2058 |  New Hampshire
2322  Bobby Cannon              =  -1.00      191  |   -0.92 2545 |   -0.08 1741 |  -24.55 3132 |  Alcorn
2323  Jayden Teat               =  -1.00      265  |   -0.54 2210 |   -0.46 2149 |  -10.69 2558 |  Le Moyne
2324  Louis Bond                =  -1.00      432  |   +1.04  703 |   -2.04 3139 |   -3.69 1930 |  Northeastern
2325  Bryan Ndjonga             =  -1.00      273  |   -0.96 2593 |   -0.04 1700 |   +2.49 1356 |  Stony Brook
2326  Donovan Hunter            =  -1.00      193  |   +0.11 1561 |   -1.12 2724 |  -12.91 2719 |  Southern Ind.
2327  AT Manyuon                =  -1.00      195  |   -1.14 2721 |   +0.14 1469 |  -21.36 3077 |  Jackson St.
2328  Da'Mori Lytch             =  -1.00      168  |   -0.30 2009 |   -0.71 2394 |   -4.67 2017 |  App State
2329  Dani Pounds               =  -1.01      182  |   -1.70 3017 |   +0.70  872 |   -9.38 2464 |  Louisiana
2330  Easton Reagan             =  -1.01      222  |   -1.67 2998 |   +0.66  902 |   -5.23 2069 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  David Wilson              =  -1.01      185  |   -1.14 2728 |   +0.13 1473 |   -9.30 2453 |  SIUE
2332  KJ Garris Jr              =  -1.01      237  |   -0.15 1855 |   -0.86 2526 |  -12.81 2709 |  Robert Morris
2333  Jalik Dunkley             =  -1.01      263  |   -0.69 2348 |   -0.32 1987 |  -10.18 2526 |  Robert Morris
2334  Ante Beljan               =  -1.01      150  |   +0.41 1255 |   -1.43 2934 |   -8.45 2368 |  UNC Greensboro
2335  Alec Squires              =  -1.01      171  |   -0.32 2028 |   -0.70 2389 |   +1.12 1470 |  South Dakota St.
2336  Kenyon Goodin             =  -1.02      363  |   -0.77 2413 |   -0.25 1910 |   -7.30 2265 |  Bellarmine
2337  Bencao Vungo              =  -1.02      329  |   -0.95 2575 |   -0.07 1729 |  -17.87 2958 |  Texas Southern
2338  Shadrak Lasu              =  -1.02      170  |   -1.34 2842 |   +0.33 1264 |  -10.34 2535 |  Eastern Ky.
2339  Jack Riley                =  -1.02      312  |   -0.72 2373 |   -0.30 1955 |  -10.57 2546 |  Western Ill.
2340  Jovani Ruff               =  -1.02      140  |   -1.86 3073 |   +0.84  753 |   -1.17 1681 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  RJ Taylor                 =  -1.02      275  |   +0.10 1576 |   -1.13 2732 |  -16.90 2930 |  Oakland
2342  Cameron Ward              =  -1.03      220  |   -0.04 1741 |   -0.98 2622 |   +5.27 1098 |  Michigan St.
2343  Cam Gillus                =  -1.03      398  |   -1.89 3083 |   +0.86  733 |   -1.48 1707 |  Howard
2344  Eltramon Smith            =  -1.04      385  |   -0.16 1864 |   -0.88 2543 |   -4.49 1999 |  Ga. Southern
2345  TRE.BLASSINGAME           =  -1.04      214  |   -1.05 2655 |   +0.01 1654 |   -8.48 2370 |  William & Mary
2346  Jacob Furphy              =  -1.04      119  |   -0.39 2085 |   -0.65 2348 |   +0.51 1536 |  Boston College
2347  Peter Da Cruz             =  -1.04      155  |   -1.15 2732 |   +0.10 1519 |  -13.90 2778 |  Hampton
2348  Jayden Cooper             =  -1.05      214  |   -1.77 3039 |   +0.72  845 |   -3.00 1866 |  ETSU
2349  Timeo Pons                =  -1.05      238  |   +0.65 1021 |   -1.69 3043 |   -6.65 2197 |  Abilene Christian
2350  Drew Haffner              =  -1.05      152  |   -0.08 1781 |   -0.96 2609 |   -7.53 2284 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Ian Smikle                =  -1.05      151  |   +0.09 1599 |   -1.14 2738 |  -12.16 2670 |  UNI
2352  Dan Mukuna                =  -1.05      221  |   -0.86 2499 |   -0.19 1846 |   -9.64 2478 |  A&M-Corpus Christi
2353  Niko Abusara              =  -1.05      183  |   +0.10 1586 |   -1.15 2749 |   -7.37 2269 |  Dartmouth
2354  Hunter Carter             =  -1.05      187  |   -1.05 2657 |   -0.00 1666 |  -11.32 2608 |  Nicholls
2355  Yuto Yamanouchi-Williams  =  -1.05      166  |   -1.38 2856 |   +0.33 1263 |  -11.85 2658 |  Southern Ind.
2356  Colby Garland             =  -1.05      308  |   -0.56 2228 |   -0.50 2181 |   -1.94 1753 |  Georgia Tech
2357  Jamese Jordan             =  -1.05      149  |   -0.94 2564 |   -0.11 1778 |  -16.07 2889 |  Norfolk St.
2358  Tarris Bouie              =  -1.06      101  |   -0.87 2508 |   -0.18 1845 |   -2.01 1767 |  Alabama
2359  Gabriel Ferreira          =  -1.06      161  |   -1.08 2676 |   +0.02 1639 |  -12.88 2716 |  Radford
2360  Eric Mejia                =  -1.06      126  |   -0.82 2464 |   -0.24 1896 |   -6.97 2230 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Miles Mitchell            =  -1.06      106  |   -1.85 3066 |   +0.78  794 |  -16.61 2913 |  Norfolk St.
2362  De'Vion Lavergne          =  -1.07      267  |   -1.45 2890 |   +0.39 1193 |   -7.79 2313 |  Louisiana
2363  Chuck Hare                =  -1.07      188  |   -0.46 2146 |   -0.61 2318 |  -14.05 2788 |  Holy Cross
2364  Jaden Slaughter           =  -1.07      264  |   -0.30 2011 |   -0.77 2454 |   -5.81 2131 |  Sacred Heart
2365  Mason Watkins             =  -1.07      279  |   -1.61 2975 |   +0.54 1018 |   -8.45 2367 |  North Florida
2366  Luke Flynn                =  -1.07      190  |   +0.12 1554 |   -1.19 2785 |  -11.82 2653 |  Wofford
2367  Anthony Finkley           =  -1.07      267  |   -0.57 2247 |   -0.50 2182 |   -4.85 2029 |  La Salle
2368  Mathok Majok              =  -1.08      128  |   -0.50 2184 |   -0.58 2276 |   -9.22 2444 |  Charleston So.
2369  Chris Walker              =  -1.08      306  |   -1.04 2648 |   -0.04 1701 |  -15.00 2836 |  Norfolk St.
2370  Rich Barron               =  -1.08      151  |   -0.85 2493 |   -0.23 1886 |   -9.37 2462 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Stef van Bussel           =  -1.09      212  |   -0.56 2231 |   -0.53 2211 |   -5.96 2143 |  South Dakota
2372  Nehemiah Turner           =  -1.09      154  |   -0.71 2368 |   -0.38 2038 |  -16.10 2894 |  Jacksonville
2373  Adrian Petkovic           =  -1.09      123  |   -0.95 2579 |   -0.14 1802 |   -6.80 2211 |  Drexel
2374  Robert Davis Jr.          =  -1.09      261  |   +0.11 1571 |   -1.20 2787 |   -8.19 2351 |  Troy
2375  Ryan Bewley               =  -1.09      195  |   -1.06 2666 |   -0.03 1693 |  -14.78 2824 |  LIU
2376  Antoine Almuttar          =  -1.09      266  |   -0.46 2148 |   -0.63 2337 |   -9.58 2473 |  Northwestern St.
2377  Seifeldin Hendawy         =  -1.10      336  |   -0.04 1735 |   -1.06 2685 |  -10.60 2549 |  Winthrop
2378  Joseph Hunter             =  -1.10      142  |   +0.03 1662 |   -1.13 2737 |  -21.40 3079 |  Southern U.
2379  Noah Shelby               =  -1.10      278  |   +0.53 1134 |   -1.63 3012 |   -5.18 2067 |  UT Arlington
2380  Ronald Jessamy            =  -1.10      150  |   -0.71 2363 |   -0.40 2068 |   +5.86 1046 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  David Simon               =  -1.10      150  |   -0.64 2300 |   -0.46 2142 |  -16.06 2886 |  West Ga.
2382  Josh Townley-Thomas       =  -1.10      186  |   -0.53 2203 |   -0.57 2268 |   -6.78 2209 |  South Dakota
2383  Lenni Kunzewitsch         =  -1.11      201  |   +0.93  794 |   -2.04 3142 |   -3.59 1920 |  South Alabama
2384  Jae'Coby Osborne          =  -1.11      299  |   -0.91 2530 |   -0.20 1861 |   -7.88 2321 |  New Mexico St.
2385  Hunter Te Ratana          =  -1.11      178  |   -1.14 2720 |   +0.03 1625 |  -18.44 2981 |  Mercyhurst
2386  Tristan Gross             =  -1.11      320  |   -1.63 2983 |   +0.52 1045 |   -8.87 2415 |  Radford
2387  Devin Brown               =  -1.11      153  |   -1.55 2947 |   +0.44 1144 |  -12.01 2664 |  Alabama A&M
2388  Tyler Thompson            =  -1.11      264  |   -0.86 2503 |   -0.25 1909 |  -11.69 2641 |  Montana
2389  Cameron Love              =  -1.11      142  |   +0.22 1453 |   -1.34 2879 |   -2.76 1845 |  Kansas City
2390  Vince Dawson III          =  -1.11      281  |   +0.34 1326 |   -1.45 2949 |  -10.22 2528 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Alex Bruskotter           =  -1.12      161  |   -1.15 2736 |   +0.04 1621 |  -14.16 2795 |  Cleveland St.
2392  Phoenix Gill              =  -1.12      214  |   -1.46 2897 |   +0.34 1248 |   -5.03 2050 |  Northwestern
2393  Zavier Fitch              =  -1.12      224  |   -0.52 2200 |   -0.60 2310 |  -11.43 2619 |  UNC Greensboro
2394  Will Davies               =  -1.12      387  |   +1.03  705 |   -2.16 3162 |   -4.89 2036 |  Vermont
2395  Narit Chotikavanic        =  -1.12      254  |   -0.37 2062 |   -0.76 2436 |   -0.60 1626 |  SFA
2396  Jalyke Gaines-Wyatt       =  -1.13      419  |   -0.36 2060 |   -0.77 2444 |   -7.62 2294 |  Southern Miss.
2397  Ray Adams                 =  -1.13      125  |   -0.15 1848 |   -0.98 2621 |   +2.95 1314 |  Seattle U
2398  Karmani Gregory           =  -1.14      304  |   -1.46 2899 |   +0.32 1266 |   -5.27 2075 |  Indiana St.
2399  D'Aundre Samuels          =  -1.14      233  |   -0.24 1942 |   -0.90 2568 |   +1.70 1417 |  Houston Christian
2400  Steele Venters            =  -1.14      278  |   +0.60 1058 |   -1.74 3053 |   -0.67 1631 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Quincy Allen              =  -1.14      283  |   +0.10 1579 |   -1.24 2815 |  -11.06 2591 |  Southeastern La.
2402  Farouk Muntari            =  -1.14       94  |   -2.11 3139 |   +0.97  658 |   -8.67 2395 |  Delaware St.
2403  Tanner Thomas             =  -1.14      288  |   -0.74 2392 |   -0.40 2064 |   -8.85 2413 |  Hofstra
2404  Bishop Boswell            =  -1.14      236  |   -0.70 2361 |   -0.44 2118 |   -2.53 1823 |  Maryland
2405  MJ Russell                =  -1.14      211  |   -0.66 2322 |   -0.48 2165 |   -2.39 1811 |  SFA
2406  Kaan Onat                 =  -1.15      173  |   -1.03 2640 |   -0.12 1785 |   -4.11 1967 |  UT Martin
2407  Dennis Evans              =  -1.15      168  |   -1.24 2789 |   +0.10 1531 |   +8.30  844 |  Oregon St.
2408  Travis Torain             =  -1.15      318  |   +0.28 1397 |   -1.43 2939 |   -7.80 2315 |  FDU
2409  Saxton Simley             =  -1.15      162  |   -0.82 2463 |   -0.33 1992 |   -4.92 2043 |  N.C. A&T
2410  Gerlouis Tokody           =  -1.15      105  |   -1.36 2847 |   +0.21 1400 |  -26.07 3165 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Truman Claytor IV         =  -1.15      477  |   -1.38 2859 |   +0.23 1383 |   -4.39 1993 |  Ga. Southern
2412  Jalen Haynes              =  -1.15      162  |   -0.09 1789 |   -1.06 2686 |   -1.47 1706 |  Dayton
2413  Brandin Cummings          =  -1.15      142  |   +0.28 1395 |   -1.43 2942 |   -7.25 2257 |  Memphis
2414  Stephen Osei              =  -1.15      115  |   -0.85 2487 |   -0.31 1972 |  -18.06 2962 |  Monmouth
2415  Thomas Zorbas             =  -1.16      121  |   -0.83 2473 |   -0.33 1993 |  -13.10 2733 |  Oral Roberts
2416  Josh Holloway             =  -1.16      146  |   -0.68 2337 |   -0.48 2167 |   -7.75 2308 |  Memphis
2417  Azmar Abdullah            =  -1.16      309  |   -0.58 2250 |   -0.59 2286 |   -1.78 1740 |  Boston U.
2418  Carter Hopoi              =  -1.16      283  |   -1.06 2667 |   -0.10 1761 |   +1.42 1438 |  Valparaiso
2419  Jasiah Cannady            =  -1.16      291  |   -1.59 2966 |   +0.43 1147 |   -3.71 1933 |  UMass Lowell
2420  Samuel Dada               =  -1.17      177  |   +0.10 1580 |   -1.27 2832 |  -12.20 2676 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Omer Mayer                =  -1.17      150  |   -1.88 3079 |   +0.71  854 |   -3.46 1904 |  Purdue
2422  Cam McDaniels             =  -1.17      186  |   -0.02 1717 |   -1.15 2750 |   +2.55 1351 |  UTEP
2423  Mike White                =  -1.17      198  |   +0.20 1478 |   -1.37 2902 |  -17.81 2956 |  ULM
2424  Ethan Duncan              =  -1.17      222  |   -0.39 2082 |   -0.78 2464 |   -5.91 2141 |  California Baptist
2425  Ralfs Rudusans            =  -1.17      107  |   -1.10 2692 |   -0.07 1734 |   -8.57 2383 |  Lehigh
2426  RJ Smith                  =  -1.17      173  |   -1.56 2953 |   +0.39 1192 |   -7.90 2323 |  La Salle
2427  Parrish Edmond, Jr.       =  -1.18      188  |   +0.08 1607 |   -1.26 2827 |   -1.59 1719 |  Siena
2428  Alec Anigbata             =  -1.18      327  |   -1.31 2820 |   +0.13 1476 |   -1.18 1684 |  Utah
2429  Caleb Zhu                 =  -1.18      135  |   -1.20 2765 |   +0.02 1637 |   -9.28 2450 |  Elon
2430  Harrison Pickett          =  -1.18      121  |   -1.57 2956 |   +0.39 1184 |  -34.92 3213 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Rickey Paulding III       =  -1.18      123  |   -1.18 2760 |   +0.00 1661 |   -9.14 2436 |  Drexel
2432  Max Langenfeld            =  -1.18      265  |   -0.15 1857 |   -1.03 2663 |   -3.30 1887 |  Evansville
2433  Manasseh Stackhouse       =  -1.19      220  |   -0.63 2293 |   -0.55 2240 |   -3.96 1954 |  IU Indy
2434  Lucas Sekasi              =  -1.19      341  |   -0.74 2383 |   -0.45 2126 |   -6.06 2150 |  Quinnipiac
2435  Alexander Lesburt Jr.     =  -1.19      361  |   -0.87 2507 |   -0.32 1983 |   -5.59 2103 |  Merrimack
2436  Jayden Thomas             =  -1.19      185  |   -0.63 2290 |   -0.56 2251 |  -16.66 2920 |  UIW
2437  Aleix Sempere             =  -1.19      208  |   -0.68 2336 |   -0.51 2192 |  -14.25 2799 |  West Ga.
2438  Carson Schwieger          =  -1.20      173  |   -0.82 2460 |   -0.38 2039 |   -1.87 1747 |  Tulane
2439  Hayden Wood               =  -1.20      266  |   +0.19 1490 |   -1.39 2913 |  -14.52 2812 |  Jacksonville
2440  Josh Baldwin              =  -1.20      245  |   -0.19 1892 |   -1.01 2645 |   -9.51 2472 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  SAM.SIMMONS               =  -1.20      122  |   -0.21 1923 |   -0.99 2629 |   -6.62 2195 |  Richmond
2442  Alex Constanza            =  -1.20      171  |   +0.11 1565 |   -1.31 2863 |   -1.75 1739 |  Pepperdine
2443  Jonny Jordan Jr.          =  -1.20      280  |   -0.56 2236 |   -0.64 2342 |  -11.13 2594 |  Omaha
2444  Landyn Colyer             =  -1.20      218  |   -1.46 2898 |   +0.26 1350 |   -6.40 2176 |  Middle Tenn.
2445  Justin Menard             =  -1.21      248  |   -0.37 2066 |   -0.84 2508 |   -2.28 1801 |  Colorado St.
2446  Sidi Gueye                =  -1.21      153  |   +0.48 1178 |   -1.69 3039 |   -1.83 1744 |  Santa Clara
2447  Gianni Cobb               =  -1.21      283  |   -1.84 3063 |   +0.63  934 |   -7.64 2296 |  SIUE
2448  Hunter Vaughn             =  -1.21      175  |   -1.18 2754 |   -0.04 1698 |   -9.14 2437 |  Western Ill.
2449  Carl Parrish              =  -1.22      330  |   -0.02 1722 |   -1.19 2783 |   -8.35 2362 |  Presbyterian
2450  Mateo Esmeraldo           =  -1.22      408  |   +0.21 1472 |   -1.42 2932 |   -9.89 2501 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Rollie Castineyra         =  -1.22       95  |   -1.61 2972 |   +0.39 1191 |   -6.98 2231 |  Massachusetts
2452  Jaelon Germany            =  -1.22      336  |   -0.92 2548 |   -0.30 1957 |  -11.65 2635 |  Holy Cross
2453  JJ Gray                   =  -1.23      189  |   +0.24 1443 |   -1.46 2953 |  -11.36 2612 |  Long Beach St.
2454  Najimi George             =  -1.23      125  |   -0.59 2257 |   -0.64 2339 |   -8.53 2378 |  Samford
2455  Kevin Kearney             =  -1.23      133  |   -0.45 2140 |   -0.78 2459 |  -12.87 2715 |  Manhattan
2456  Taj Glover                =  -1.23       98  |   -0.84 2486 |   -0.39 2047 |  -15.57 2863 |  Sacramento St.
2457  Clayton Everett, Jr       =  -1.23      138  |   -1.64 2986 |   +0.41 1173 |  -12.14 2669 |  South Carolina St.
2458  Mekhi Connor              =  -1.23      208  |   -1.45 2884 |   +0.21 1393 |  -16.89 2929 |  UIW
2459  Joe Hurlburt              =  -1.23      283  |   +0.05 1638 |   -1.29 2841 |  -10.50 2542 |  The Citadel
2460  Trevion LaBeaux           =  -1.23      184  |   +0.12 1550 |   -1.36 2895 |   -3.51 1911 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Michael Montano           =  -1.23      130  |   -0.34 2045 |   -0.89 2562 |  -15.93 2878 |  Southern Miss.
2462  Kheni Briggs              =  -1.24       93  |   -0.66 2314 |   -0.58 2273 |  -14.18 2796 |  New Haven
2463  Truman Byrne              =  -1.24      253  |   +0.01 1699 |   -1.24 2816 |  -13.39 2746 |  Lipscomb
2464  Leo Beath                 =  -1.24      259  |   +0.08 1616 |   -1.32 2864 |   -8.06 2335 |  UC San Diego
2465  Gage Howard               =  -1.24      144  |   -0.88 2513 |   -0.36 2028 |  -13.95 2781 |  Loyola Maryland
2466  Yanis Ndjonga             =  -1.24      299  |   -0.66 2315 |   -0.58 2282 |  -10.15 2524 |  Southeastern La.
2467  Sebastian Hartmann        =  -1.24      279  |   -0.82 2457 |   -0.43 2104 |   -2.04 1774 |  Kansas City
2468  Kaleb Siler               =  -1.24      206  |   -1.15 2730 |   -0.10 1757 |   -6.03 2149 |  Middle Tenn.
2469  Treysen Eaglestaff        =  -1.25      200  |   -0.01 1712 |   -1.24 2812 |   -9.44 2467 |  UC San Diego
2470  Sean Stewart              =  -1.25       95  |   -0.48 2167 |   -0.77 2456 |   -1.30 1692 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Kyle Marshall             =  -1.26      119  |   -0.83 2477 |   -0.42 2102 |  -17.37 2942 |  Bucknell
2472  JT Rock                   =  -1.26       94  |   -0.68 2335 |   -0.58 2275 |  -10.86 2577 |  Kansas St.
2473  Phillip Tillman           =  -1.26      368  |   -1.18 2759 |   -0.08 1739 |  -16.62 2915 |  ULM
2474  Mohamed Diakite           =  -1.26      362  |   +0.34 1320 |   -1.60 3007 |  -10.14 2520 |  East Texas A&M
2475  Richie Rosa               =  -1.26      149  |   -1.31 2821 |   +0.05 1601 |  -18.45 2982 |  Rider
2476  Kenyon Aguino             =  -1.26      130  |   -1.23 2784 |   -0.03 1689 |  -14.13 2793 |  Montana
2477  Xander Wedlow             =  -1.26      146  |   -1.50 2923 |   +0.24 1374 |  -18.90 3001 |  Texas Southern
2478  David Fuchs               =  -1.26      211  |   -1.19 2762 |   -0.07 1731 |   -4.37 1988 |  Clemson
2479  Josh Akpovwa              =  -1.27      126  |   -1.62 2982 |   +0.36 1224 |  -24.80 3136 |  Texas Southern
2480  Lucas Scroggins           =  -1.27      173  |   -1.05 2662 |   -0.22 1876 |   -0.96 1659 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Kjay Bradley              =  -1.27      293  |   -0.96 2592 |   -0.31 1970 |   -0.28 1598 |  CSU Bakersfield
2482  Collin Kuhl               =  -1.27      194  |   +0.51 1146 |   -1.78 3065 |  -21.71 3085 |  Stetson
2483  Tycen McDaniels           =  -1.27      205  |   -0.74 2388 |   -0.53 2217 |   -7.48 2278 |  UT Arlington
2484  Jaden Newell              =  -1.27      137  |   +0.08 1610 |   -1.35 2889 |  -22.41 3096 |  Jacksonville
2485  Mobi Ikegwuruka           =  -1.27      163  |   -0.30 2016 |   -0.97 2613 |   -9.20 2441 |  Troy
2486  Iverson King              =  -1.27      156  |   -0.32 2032 |   -0.96 2602 |  -10.85 2576 |  Presbyterian
2487  Jackson Furman            =  -1.28      305  |   -0.37 2063 |   -0.91 2575 |  -10.95 2584 |  Southeastern La.
2488  Christian Henry           =  -1.28      195  |   -0.75 2401 |   -0.52 2204 |   -4.98 2046 |  Kent St.
2489  Andre Mills               =  -1.28      252  |   -0.39 2086 |   -0.89 2557 |   +1.10 1476 |  Maryland
2490  Travelle Bryson           =  -1.28      162  |   -0.26 1963 |   -1.03 2660 |  -13.13 2736 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Johann Pautsch            =  -1.28      174  |   -0.19 1895 |   -1.09 2708 |  -13.57 2759 |  Southern Ind.
2492  Antonio Shannon           =  -1.28      220  |   -0.17 1880 |   -1.11 2721 |   -8.61 2387 |  Grambling
2493  Gavin Griffiths           =  -1.28      323  |   -0.18 1886 |   -1.10 2718 |   -3.48 1907 |  Temple
2494  Ashton Walker             =  -1.28      340  |   -1.49 2911 |   +0.20 1405 |  -12.13 2668 |  Monmouth
2495  Sean Blake                =  -1.29      306  |   -1.38 2860 |   +0.10 1534 |   -9.27 2446 |  Ball St.
2496  Naas Cunningham           =  -1.29      253  |   -0.51 2194 |   -0.78 2460 |   -7.71 2303 |  Jacksonville St.
2497  Magnus Entenmann          =  -1.30      306  |   +0.29 1388 |   -1.58 3001 |  -18.82 2994 |  Stetson
2498  Isaiah Brown              =  -1.30      110  |   -0.07 1769 |   -1.22 2800 |  -16.00 2881 |  North Florida
2499  Dalman Alexander          =  -1.30      212  |   -1.18 2757 |   -0.12 1788 |  -12.21 2677 |  Morehead St.
2500  Ismail Habib              =  -1.30      372  |   -0.96 2586 |   -0.34 2001 |  -14.94 2832 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Jordan Gabriel            =  -1.30      207  |   -1.03 2644 |   -0.27 1926 |   -5.01 2048 |  Marist
2502  Miikka Muurinen           =  -1.30      218  |   -0.09 1794 |   -1.21 2790 |   +4.62 1153 |  Arkansas
2503  Misha Bednostin           =  -1.30      127  |   -1.55 2944 |   +0.24 1366 |  -13.31 2740 |  Lafayette
2504  Andrej Shoshkikj          =  -1.31      206  |   -0.31 2021 |   -1.00 2639 |   +2.30 1371 |  South Fla.
2505  Teshaun Steele            =  -1.31      342  |   -1.37 2855 |   +0.06 1580 |   -8.68 2398 |  New Haven
2506  Babacar Sane              =  -1.31      140  |   -0.24 1944 |   -1.07 2693 |   +3.76 1240 |  St. John's (NY)
2507  Nasir Muhammad            =  -1.31      301  |   -1.31 2822 |   -0.01 1668 |   -4.38 1991 |  Delaware St.
2508  Melvin Bell Jr.           =  -1.32      347  |   +0.52 1140 |   -1.84 3090 |   -9.28 2449 |  North Dakota St.
2509  Robert Cowherd            =  -1.32      229  |   -0.43 2119 |   -0.89 2559 |  -17.46 2947 |  ULM
2510  Mikkel Tyne               =  -1.32      250  |   +0.21 1462 |   -1.54 2980 |   -7.15 2245 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Bastien Rieber            =  -1.32      342  |   -0.17 1874 |   -1.16 2756 |   -6.65 2198 |  Niagara
2512  Rashaan Mbemba            =  -1.33      202  |   -0.53 2201 |   -0.80 2480 |   -5.66 2111 |  Colorado St.
2513  Camaren Sparrow           =  -1.33      354  |   -1.51 2926 |   +0.18 1428 |  -16.05 2885 |  Coppin St.
2514  Cam Lowe                  =  -1.33      308  |   +1.59  387 |   -2.92 3224 |   -8.50 2374 |  Wofford
2515  Malek Archie              =  -1.33      118  |   -0.88 2515 |   -0.45 2131 |  -18.95 3004 |  Lindenwood
2516  Courtney Wallace          =  -1.33      263  |   -1.48 2907 |   +0.14 1463 |   -7.94 2324 |  Yale
2517  Fidel Rotta               =  -1.34      240  |   +0.09 1597 |   -1.43 2935 |   -8.50 2373 |  Niagara
2518  Rokas Zilys               =  -1.34      185  |   -0.11 1813 |   -1.22 2802 |   -5.12 2059 |  VMI
2519  Leroy Kelly IV            =  -1.34      302  |   -1.44 2883 |   +0.11 1512 |   -7.16 2247 |  Tarleton St.
2520  Dylan Anderson            =  -1.34      114  |   -0.74 2380 |   -0.60 2309 |  -20.01 3041 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Rylan Parsley             =  -1.34      119  |   -0.77 2417 |   -0.57 2260 |   -6.41 2178 |  Fresno St.
2522  Junseok Yeo               =  -1.34      226  |   -1.84 3062 |   +0.50 1069 |   +6.75  965 |  Seattle U
2523  Rich Brisco               =  -1.34      291  |   -1.09 2683 |   -0.25 1916 |  -16.08 2891 |  Rider
2524  Daivion Traylor           =  -1.34      238  |   -0.33 2041 |   -1.01 2644 |  -13.10 2732 |  Western Ill.
2525  Gus Etchison              =  -1.34      265  |   +0.09 1591 |   -1.44 2944 |   -5.37 2083 |  IU Indy
2526  All Wright                =  -1.35      339  |   -0.41 2105 |   -0.93 2587 |   -2.51 1822 |  LMU (CA)
2527  Elton Smith               =  -1.35      117  |   -0.74 2393 |   -0.61 2314 |   -8.57 2382 |  ETSU
2528  Erik Oliver-Bush          =  -1.35      264  |   -2.81 3207 |   +1.46  338 |   -6.85 2216 |  New Hampshire
2529  Caden Harris              =  -1.35      213  |   -0.87 2505 |   -0.48 2169 |  -15.46 2857 |  North Ala.
2530  Ethan Sage                =  -1.36      212  |   -0.44 2127 |   -0.92 2578 |   -3.07 1873 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Carey Booth               =  -1.36      378  |   +0.10 1577 |   -1.46 2952 |   -1.71 1735 |  Colorado St.
2532  Rashaad Davis             =  -1.36      288  |   +0.25 1427 |   -1.61 3008 |  -14.36 2808 |  Southern Utah
2533  Evan Morton               =  -1.36      234  |   -0.80 2440 |   -0.56 2254 |  -11.78 2649 |  UMBC
2534  Vophcy Prophete           =  -1.36      185  |   -0.27 1978 |   -1.09 2706 |  -11.42 2618 |  FDU
2535  Larry Hughes II           =  -1.37      222  |   -1.43 2877 |   +0.06 1581 |  -12.44 2684 |  Sacramento St.
2536  Arius Alijosius           =  -1.37      295  |   -1.72 3030 |   +0.36 1230 |  -11.66 2638 |  Holy Cross
2537  Parby Kabamba             =  -1.37      125  |   -0.27 1971 |   -1.10 2715 |  -12.97 2723 |  Radford
2538  Brandon Arnold            =  -1.37      119  |   -1.36 2848 |   -0.01 1679 |   -9.82 2495 |  Marist
2539  Ryan Abelman              =  -1.37      294  |   +0.86  854 |   -2.23 3172 |  -11.72 2645 |  Northern Ariz.
2540  T.J. Caldwell             =  -1.37      246  |   -0.12 1821 |   -1.25 2822 |   -3.88 1947 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Joshua Ingram             =  -1.37      244  |   -0.56 2238 |   -0.81 2485 |   -4.03 1958 |  Lehigh
2542  PJ Farmer                 =  -1.37      195  |   +0.27 1411 |   -1.64 3022 |  -12.75 2704 |  Southeast Mo. St.
2543  DJ Daniel                 =  -1.37      156  |   -0.70 2354 |   -0.68 2370 |  -13.47 2749 |  Gardner-Webb
2544  Chamberlain Burgess       =  -1.38      244  |   -0.83 2469 |   -0.55 2234 |  -14.60 2814 |  Weber St.
2545  Makhi Myles               =  -1.38      180  |   +0.46 1210 |   -1.84 3087 |  -20.53 3059 |  Stetson
2546  Griffin Barrouk           =  -1.38      353  |   +1.06  684 |   -2.45 3194 |   -5.67 2115 |  Sacred Heart
2547  Carson Smith              =  -1.39      111  |   +0.46 1200 |   -1.85 3094 |  -16.32 2901 |  North Dakota St.
2548  Jayden Hastings           =  -1.39       94  |   -1.13 2718 |   -0.26 1918 |   -2.14 1782 |  Cincinnati
2549  Abdou Yadd                =  -1.39      208  |   -0.44 2132 |   -0.95 2595 |   -8.86 2414 |  Sacred Heart
2550  Thomas Duchamp            =  -1.39      245  |   -1.35 2845 |   -0.04 1703 |  -12.95 2721 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Junior Sileu              =  -1.39      106  |   -0.81 2449 |   -0.59 2284 |  -19.68 3025 |  Nicholls
2552  Daquan Davis              =  -1.40      395  |   -1.09 2684 |   -0.31 1968 |  -12.70 2701 |  LIU
2553  SIMMMARTEN.SAADI          =  -1.40      131  |   -0.25 1958 |   -1.15 2747 |  -13.48 2750 |  Central Ark.
2554  Jamil Miller              =  -1.40      312  |   -0.94 2565 |   -0.46 2140 |  -11.98 2663 |  Eastern Wash.
2555  Mykolaus Ivanauskas       =  -1.40      138  |   -1.04 2653 |   -0.36 2021 |   -2.84 1848 |  NIU
2556  Villiam Garcia Adsten     =  -1.40      153  |   -1.97 3106 |   +0.56  991 |  -13.35 2743 |  Maine
2557  Torrey Brooks Jr          =  -1.40      265  |   -0.57 2248 |   -0.83 2504 |  -11.32 2606 |  Monmouth
2558  Tim Walker                =  -1.40      231  |   -1.76 3037 |   +0.36 1232 |   -9.90 2502 |  New Haven
2559  Nas Hart                  =  -1.40      227  |   -1.43 2878 |   +0.03 1628 |   -6.16 2156 |  Quinnipiac
2560  DeAndre Lewis             =  -1.40      162  |   -0.66 2313 |   -0.75 2431 |   -9.34 2457 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Franck Emmou              =  -1.41      278  |   -0.80 2441 |   -0.61 2316 |   -4.83 2026 |  Tarleton St.
2562  Jermaurhiyun Anderson     =  -1.41      103  |   -1.45 2891 |   +0.05 1607 |  -13.64 2763 |  UNC Asheville
2563  Casey Jones               =  -1.41      138  |   -1.18 2753 |   -0.23 1888 |  -10.38 2536 |  Washington St.
2564  Makai Kvamme              =  -1.41      356  |   -0.40 2094 |   -1.01 2648 |  -10.78 2568 |  Western Ill.
2565  Thomas Ndong              =  -1.41      111  |   -0.17 1871 |   -1.25 2819 |   -3.33 1891 |  Saint Mary's (CA)
2566  Reece Hagy                =  -1.41      100  |   -1.01 2627 |   -0.40 2074 |  -11.64 2634 |  IU Indy
2567  Noah Amenhauser           =  -1.41      216  |   +0.35 1313 |   -1.77 3062 |  -10.64 2553 |  Long Beach St.
2568  Reece Robinson            =  -1.41      166  |   -0.19 1897 |   -1.22 2804 |   -5.64 2109 |  North Texas
2569  Jordan Cain               =  -1.42      111  |   -1.91 3088 |   +0.49 1079 |  -13.83 2773 |  Western Ill.
2570  Trey Moss                 =  -1.42      201  |   +0.10 1572 |   -1.52 2977 |   -7.28 2260 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Derek Edmond              =  -1.42      346  |   -1.79 3047 |   +0.37 1211 |   -9.00 2428 |  USC Upstate
2572  Max Frazier               =  -1.42      300  |   -1.47 2905 |   +0.05 1594 |  -11.72 2643 |  Hampton
2573  Noah Collier              =  -1.42      267  |   -0.19 1894 |   -1.23 2810 |   -5.26 2072 |  La Salle
2574  Always Wright             =  -1.42      135  |   +0.04 1656 |   -1.46 2951 |  -11.90 2659 |  UTRGV
2575  Daniil Glazkov            =  -1.42      113  |   -1.45 2889 |   +0.03 1622 |  -13.92 2779 |  Vermont
2576  Alex Kazanecki            =  -1.42      119  |   -1.00 2615 |   -0.43 2103 |   -7.71 2304 |  Delaware
2577  Chip Brunt                =  -1.42      108  |   -1.41 2870 |   -0.01 1674 |  -23.41 3113 |  Jackson St.
2578  Robert Hinton             =  -1.42      284  |   -0.70 2358 |   -0.72 2414 |  -10.82 2572 |  Harvard
2579  Taison Chatman            =  -1.43      291  |   -0.44 2134 |   -0.98 2620 |   -2.28 1800 |  Utah
2580  Logan Threatt             =  -1.43      141  |   -0.55 2220 |   -0.88 2546 |  -11.64 2633 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Christian Barnes          =  -1.43      114  |   -0.65 2305 |   -0.79 2467 |  -15.57 2864 |  South Carolina St.
2582  Ollie Engen               =  -1.43      511  |   -1.23 2778 |   -0.21 1868 |   -8.07 2337 |  UAlbany
2583  Jean Paul Ndong           =  -1.43      113  |   -0.93 2554 |   -0.50 2184 |  -16.38 2903 |  UMBC
2584  Corey Caulker             =  -1.44      266  |   -0.60 2264 |   -0.84 2514 |   -4.05 1961 |  FIU
2585  Joao Panzo                =  -1.44       95  |   -1.68 3007 |   +0.24 1371 |  -10.08 2513 |  VMI
2586  Ethan Greenberg           =  -1.44      196  |   +0.57 1092 |   -2.01 3133 |   -4.86 2031 |  Air Force
2587  Rashaad Williams          =  -1.44      275  |   -1.05 2658 |   -0.39 2058 |   -5.38 2085 |  Ga. Southern
2588  Jaelyn Lee                =  -1.44      161  |   -0.15 1847 |   -1.30 2853 |  -23.12 3107 |  Prairie View
2589  Edir Ortiz                =  -1.45      206  |   -0.27 1979 |   -1.18 2772 |   -9.93 2503 |  Purdue Fort Wayne
2590  Ahmed Nedal Abdelrahman   =  -1.45      185  |   -0.03 1733 |   -1.41 2927 |  -20.49 3057 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Miles Goodman             =  -1.45      101  |   -0.78 2418 |   -0.67 2364 |  -12.18 2674 |  UT Arlington
2592  Max Iversen               =  -1.45      386  |   +0.98  755 |   -2.43 3191 |   -8.88 2417 |  North Dakota St.
2593  N'famara Dabo             =  -1.45      302  |   -1.05 2654 |   -0.40 2081 |   -4.37 1989 |  Brown
2594  Jordan Briggs             =  -1.45      185  |   -1.10 2698 |   -0.35 2013 |  -16.67 2921 |  Detroit Mercy
2595  Miles Klapper             =  -1.45      300  |   +0.08 1601 |   -1.54 2982 |   -5.97 2145 |  Idaho
2596  Deshawn Jean-Charles      =  -1.45      200  |   -0.44 2129 |   -1.01 2652 |  -15.04 2837 |  LIU
2597  Dylan Rowe                =  -1.45      171  |   -0.30 2008 |   -1.16 2758 |  -12.02 2665 |  Missouri St.
2598  Davee Flowers             =  -1.46      166  |   -0.18 1885 |   -1.27 2835 |  -15.63 2868 |  Western Ill.
2599  Josiah Davis              =  -1.46      298  |   -1.00 2614 |   -0.46 2150 |   -5.74 2123 |  CSUN
2600  Jayden Wright             =  -1.46      255  |   -0.76 2412 |   -0.70 2388 |  -16.64 2918 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Antoine Shannon           =  -1.46      141  |   -0.97 2600 |   -0.49 2174 |  -15.61 2865 |  Grambling
2602  Eze Wali                  =  -1.47      240  |   -0.24 1940 |   -1.23 2807 |   -8.37 2364 |  West Florida
2603  Willan Marie-Anais        =  -1.47      207  |   -0.70 2362 |   -0.76 2442 |   -7.94 2325 |  Abilene Christian
2604  Desmond Williams          =  -1.47       99  |   -0.93 2557 |   -0.54 2220 |   -9.50 2470 |  South Alabama
2605  Jerry Ashley Jr.          =  -1.47      252  |   -0.92 2546 |   -0.55 2233 |   -9.63 2477 |  Navy
2606  Austin Ball               =  -1.47      212  |   -1.17 2749 |   -0.30 1965 |  -10.90 2580 |  Eastern Ky.
2607  AJ Patterson              =  -1.48      157  |   -0.95 2580 |   -0.52 2202 |   -6.57 2190 |  Air Force
2608  Jordan Blair              =  -1.48      126  |   -1.95 3102 |   +0.48 1098 |  -14.63 2818 |  Missouri St.
2609  Bo Aldridge               =  -1.48      305  |   +0.29 1391 |   -1.76 3061 |  -11.23 2602 |  East Texas A&M
2610  Kayden Fish               =  -1.48      132  |   -0.13 1825 |   -1.35 2888 |   -7.13 2242 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Malik Olafioye            =  -1.48      154  |   -1.05 2661 |   -0.43 2107 |  -14.86 2828 |  Chicago St.
2612  Darius Kane               =  -1.48      246  |   -1.23 2782 |   -0.25 1905 |  -17.07 2937 |  N.C. Central
2613  Aidan Braccia             =  -1.48      116  |   -1.08 2674 |   -0.41 2084 |   -5.56 2098 |  San Francisco
2614  Jalen Kampen              =  -1.49      197  |   -0.31 2022 |   -1.18 2775 |  -10.96 2585 |  Central Mich.
2615  Cian Medley               =  -1.49      405  |   -1.14 2726 |   -0.35 2010 |   -2.69 1838 |  East Carolina
2616  John Awoke                =  -1.49      156  |   +0.03 1670 |   -1.52 2974 |  -11.26 2604 |  Morgan St.
2617  Darrion Baker             =  -1.49      199  |   -1.46 2892 |   -0.04 1699 |   -9.46 2468 |  SIUE
2618  Matar Diop                =  -1.50      108  |   -1.27 2799 |   -0.22 1880 |  -19.62 3022 |  Lindenwood
2619  Max Green                 =  -1.50      273  |   -0.66 2316 |   -0.84 2509 |   -2.57 1830 |  Col. of Charleston
2620  Amar Hot                  =  -1.50      130  |   +0.49 1168 |   -1.99 3128 |  -15.10 2839 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Davis Kern                =  -1.50      286  |   +0.06 1632 |   -1.55 2990 |   +0.52 1535 |  South Dakota St.
2622  Assane Mbaye              =  -1.50      156  |   -1.70 3015 |   +0.20 1403 |  -23.60 3118 |  Florida A&M
2623  Ashton Williamson         =  -1.50      135  |   -0.83 2474 |   -0.67 2362 |  -12.93 2720 |  Purdue Fort Wayne
2624  John Broom                =  -1.50      322  |   +1.42  469 |   -2.92 3223 |   -4.70 2018 |  Vermont
2625  Marcus Eaves              =  -1.50      184  |   +0.48 1184 |   -1.98 3126 |  -15.25 2843 |  Southeast Mo. St.
2626  EJ Smith                  =  -1.50      140  |   +0.02 1681 |   -1.52 2975 |  -14.35 2804 |  Presbyterian
2627  Jaylen Peterson           =  -1.51      323  |   -0.85 2494 |   -0.65 2352 |   -9.76 2487 |  Presbyterian
2628  Grayson Bennett           =  -1.51       98  |   +0.04 1655 |   -1.55 2987 |   -5.23 2070 |  Arkansas St.
2629  Matthew Hampton           =  -1.51      312  |   -0.79 2435 |   -0.71 2401 |   +0.10 1568 |  Chattanooga
2630  TJ.COPE                   =  -1.51      239  |   -1.34 2837 |   -0.17 1831 |  -10.04 2510 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Mooda Gittens             =  -1.51      147  |   -0.67 2325 |   -0.84 2516 |  -10.59 2548 |  Sacred Heart
2632  Langston Hackworth        =  -1.51      103  |   -0.64 2301 |   -0.87 2539 |  -16.31 2900 |  Presbyterian
2633  Lewis Walker              =  -1.51      155  |   +0.56 1107 |   -2.07 3151 |   -2.43 1813 |  UCF
2634  Lyndell Buckingham Jr.    =  -1.52      183  |   -0.30 2018 |   -1.21 2796 |  -20.65 3063 |  Jacksonville
2635  Sean Van Dorn Jr.         =  -1.53      163  |   +0.57 1089 |   -2.09 3156 |  -24.84 3138 |  Southern U.
2636  Hugo Tidare               =  -1.53      249  |   -0.09 1795 |   -1.43 2940 |  -12.09 2666 |  Lipscomb
2637  Dehrio McCaskill          =  -1.53      224  |   -1.00 2616 |   -0.53 2215 |   -9.15 2438 |  SIUE
2638  Kade Speckman             =  -1.53      111  |   -0.96 2584 |   -0.57 2267 |  -15.56 2862 |  Indiana St.
2639  Alex Cotton               =  -1.53      261  |   -1.63 2984 |   +0.10 1525 |   -4.53 2004 |  Howard
2640  Abdou Khadre Kébé         =  -1.53      391  |   -1.23 2779 |   -0.30 1961 |  -12.57 2694 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Gabrielius Bubnys         =  -1.53      121  |   -0.77 2414 |   -0.76 2439 |   -8.04 2332 |  UT Martin
2642  Zoumana Traore            =  -1.53      278  |   -2.99 3218 |   +1.46  342 |   -9.89 2500 |  New Haven
2643  Nelson Lamizana           =  -1.53       98  |   -0.94 2566 |   -0.59 2293 |  -28.19 3185 |  Coppin St.
2644  Maxime Carrio             =  -1.53      119  |   -0.86 2498 |   -0.67 2367 |  -15.35 2849 |  East Texas A&M
2645  Doyel Cockrill III        =  -1.54      349  |   -0.95 2568 |   -0.59 2295 |  -11.80 2650 |  Nicholls
2646  Jaden Schutt              =  -1.54      386  |   -1.10 2697 |   -0.44 2115 |   -4.15 1970 |  Kansas St.
2647  Will Mortimore            =  -1.54      150  |   +0.30 1375 |   -1.84 3089 |   -7.78 2311 |  Col. of Charleston
2648  Jon Carroll               =  -1.54      331  |   -1.13 2715 |   -0.41 2087 |   -2.94 1856 |  Drake
2649  Jinup Dobuol              =  -1.54      137  |   -1.87 3074 |   +0.32 1267 |  -16.62 2914 |  Monmouth
2650  Brandon Hardy             =  -1.55      312  |   -0.30 2014 |   -1.25 2818 |   -8.67 2391 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Leandro Gysel             =  -1.55      283  |   -1.32 2830 |   -0.23 1882 |  -11.32 2607 |  Le Moyne
2652  Tom Beattie               =  -1.55      184  |   -0.00 1708 |   -1.55 2988 |   -9.78 2490 |  UC San Diego
2653  Omer Suljanovic           =  -1.56      131  |   -0.20 1917 |   -1.36 2893 |   -2.21 1790 |  UC Davis
2654  Carl Thompson III         =  -1.56      172  |   -0.89 2521 |   -0.67 2363 |  -10.04 2511 |  Purdue Fort Wayne
2655  Andrija Radojevic         =  -1.57      113  |   -0.28 1983 |   -1.29 2846 |  -12.28 2680 |  North Dakota
2656  Gavin Welch               =  -1.57      318  |   -0.58 2254 |   -0.99 2624 |  -17.65 2953 |  Eastern Ill.
2657  Kyle Grill                =  -1.57      155  |   -1.88 3078 |   +0.31 1291 |   -8.54 2379 |  Bradley
2658  Ace Meeks                 =  -1.57      168  |   -1.67 3001 |   +0.10 1518 |   -2.14 1783 |  James Madison
2659  Sean Griffin              =  -1.58      143  |   -0.79 2437 |   -0.78 2463 |  -13.50 2753 |  Navy
2660  Ebenezer Ogoh             =  -1.58      109  |   -0.96 2587 |   -0.62 2327 |  -25.80 3161 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  De'Undrae Perteete        =  -1.58      189  |   -0.92 2551 |   -0.66 2355 |   -8.99 2427 |  UC Riverside
2662  Darren Williams           =  -1.58      263  |   -1.23 2783 |   -0.35 2011 |   -5.26 2074 |  FGCU
2663  Luke Hunger               =  -1.58      200  |   -0.19 1891 |   -1.39 2917 |   +1.00 1485 |  Boston College
2664  Mekhi Fitts               =  -1.59      257  |   -1.30 2816 |   -0.29 1945 |  -12.17 2672 |  Grambling
2665  Zach Matulu               =  -1.59      334  |   -0.60 2267 |   -0.99 2626 |  -10.44 2539 |  UAlbany
2666  Zion Stanford             =  -1.59      322  |   -1.03 2641 |   -0.56 2252 |   +0.62 1521 |  Towson
2667  Camarion Bead             =  -1.59       94  |   -0.97 2599 |   -0.62 2325 |  -18.28 2970 |  Central Ark.
2668  EJ King                   =  -1.60       99  |   -0.27 1981 |   -1.33 2870 |  -18.37 2977 |  North Ala.
2669  Jalyn Patterson           =  -1.60      326  |   -2.27 3168 |   +0.68  894 |   -9.95 2506 |  USC Upstate
2670  Joven Dulay               =  -1.60      140  |   -0.19 1893 |   -1.41 2924 |  -14.94 2834 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Jordan Mathews            =  -1.60      181  |   -1.30 2815 |   -0.30 1964 |  -13.50 2754 |  Saint Peter's
2672  Marcus Wilson             =  -1.60      222  |   -0.67 2333 |   -0.93 2585 |  -12.99 2725 |  Sacramento St.
2673  Eddie Placer              =  -1.61      253  |   +0.03 1667 |   -1.64 3019 |   -7.96 2327 |  North Florida
2674  Chris Tshibola            =  -1.62      221  |   -1.57 2955 |   -0.04 1707 |   -4.90 2038 |  Lehigh
2675  Sebastian Robinson        =  -1.62      173  |   +0.68  991 |   -2.31 3178 |  -13.48 2751 |  A&M-Corpus Christi
2676  Wyatt Triestman           =  -1.62      148  |   -1.64 2988 |   +0.02 1631 |  -13.27 2739 |  Maine
2677  Lohan Stephane Djiya      =  -1.62      147  |   -1.42 2873 |   -0.20 1864 |  -19.05 3007 |  Chicago St.
2678  Isaiah Campbell-Finch     =  -1.62      155  |   -0.65 2303 |   -0.98 2619 |   -8.16 2348 |  Samford
2679  Justin Redmond            =  -1.63      305  |   -0.69 2347 |   -0.94 2588 |  -14.10 2791 |  West Ga.
2680  Kam Martin                =  -1.63      333  |   -0.58 2251 |   -1.05 2676 |   -8.02 2331 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Marsai Mason              =  -1.63      240  |   -1.92 3091 |   +0.29 1317 |  -11.00 2587 |  Lindenwood
2682  Malik Johnson             =  -1.63       98  |   -0.48 2170 |   -1.15 2748 |  -20.32 3049 |  Idaho St.
2683  Trevor Best               =  -1.63      343  |   -1.04 2650 |   -0.59 2289 |   -3.38 1895 |  East Carolina
2684  Jeremiah Hammond          =  -1.63      211  |   +0.15 1525 |   -1.78 3066 |  -13.53 2756 |  Northern Colo.
2685  Jasir Rencher             =  -1.63       97  |   -1.11 2702 |   -0.52 2201 |   -8.09 2340 |  Washington
2686  Landren Blocker           =  -1.64      147  |   -1.22 2774 |   -0.42 2091 |  -19.36 3011 |  Southeast Mo. St.
2687  Maguire Mitchell          =  -1.64      327  |   -1.92 3093 |   +0.28 1326 |   -7.82 2317 |  Indiana St.
2688  Jayden Williams           =  -1.64      322  |   -1.54 2942 |   -0.10 1754 |  -13.38 2745 |  Bucknell
2689  Lucius Gibson-Savadel     =  -1.64      276  |   -1.65 2991 |   +0.00 1659 |  -24.90 3140 |  UMES
2690  Bryce Eaton               =  -1.64      313  |   -1.91 3087 |   +0.26 1345 |   -9.32 2456 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Jah'Likai King            =  -1.65      350  |   +0.46 1204 |   -2.11 3157 |   -7.49 2279 |  Little Rock
2692  Samuel Shoptaw            =  -1.65      181  |   -1.12 2708 |   -0.53 2209 |   -6.38 2174 |  South Alabama
2693  Josh Scott                =  -1.65      242  |   -0.79 2432 |   -0.85 2522 |  -12.49 2690 |  Lipscomb
2694  Josh Pickett              =  -1.65      252  |   -1.94 3097 |   +0.29 1309 |  -13.78 2771 |  LIU
2695  Jacob Huggins             =  -1.65      186  |   -0.67 2331 |   -0.98 2618 |   -6.30 2169 |  Princeton
2696  Daye Kaba                 =  -1.65      104  |   -0.15 1849 |   -1.51 2967 |  -19.60 3021 |  Wagner
2697  Hunter Caldwell           =  -1.66      230  |   -0.49 2177 |   -1.16 2765 |  -12.72 2702 |  Northern Colo.
2698  Martins Kilups            =  -1.66      128  |   -0.08 1771 |   -1.58 3000 |  -15.70 2870 |  Oral Roberts
2699  Leon Horner               =  -1.66      280  |   +0.77  922 |   -2.43 3189 |   -6.66 2199 |  Jacksonville St.
2700  Clayton Mpiana            =  -1.66      177  |   -0.53 2204 |   -1.13 2731 |  -16.68 2922 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Jace Posey                =  -1.66      267  |   +0.15 1526 |   -1.82 3082 |   -8.15 2347 |  UTRGV
2702  Ayomi Odetoyinbo          =  -1.67       93  |   -1.80 3051 |   +0.14 1470 |  -18.20 2968 |  Colgate
2703  Xander Alarie             =  -1.67      178  |   -1.08 2673 |   -0.59 2297 |   -8.94 2425 |  Bradley
2704  Ryan Tolliver             =  -1.67      195  |   -0.82 2466 |   -0.84 2515 |  -11.91 2660 |  Northern Ky.
2705  Abdullah Amzil            =  -1.67      172  |   -1.09 2690 |   -0.58 2270 |  -14.45 2810 |  Loyola Maryland
2706  Ben Ndour                 =  -1.67      247  |   -2.65 3196 |   +0.98  651 |  -20.56 3060 |  Florida A&M
2707  Yvens Paul                =  -1.67      174  |   -0.95 2577 |   -0.72 2412 |  -14.62 2816 |  Eastern Ky.
2708  Ty Tabales                =  -1.67      203  |   -0.61 2272 |   -1.07 2689 |  -12.24 2679 |  Bryant
2709  Jalen Calloway            =  -1.67      280  |   -0.45 2141 |   -1.22 2805 |  -16.28 2899 |  Eastern Ill.
2710  Seth Brown                =  -1.68      264  |   -1.08 2677 |   -0.60 2304 |  -16.27 2898 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Yesan Warren              =  -1.68      157  |   -1.19 2763 |   -0.48 2170 |  -14.76 2822 |  Southern Ind.
2712  Kevin Stubblefield Jr     =  -1.68      232  |   -2.13 3142 |   +0.45 1131 |  -11.57 2628 |  Missouri St.
2713  Declan Ryan               =  -1.68      151  |   -0.50 2183 |   -1.18 2777 |  -18.57 2986 |  Holy Cross
2714  Veniamin Abosi            =  -1.68      181  |   -2.43 3184 |   +0.74  826 |   -0.91 1652 |  UC Davis
2715  Charles Barnes            =  -1.69      216  |   -0.72 2371 |   -0.97 2612 |  -11.92 2661 |  UNC Greensboro
2716  Bobby Montgomery Jr.      =  -1.69      234  |   -2.15 3145 |   +0.46 1113 |   -6.84 2214 |  Binghamton
2717  Spencer Elliott           =  -1.70      149  |   -1.15 2731 |   -0.55 2236 |   -2.04 1772 |  UNCW
2718  Damarion Bonds            =  -1.70      215  |   -0.90 2528 |   -0.79 2476 |  -21.03 3068 |  Alabama St.
2719  Fazl Oshodi               =  -1.70      178  |   -0.65 2308 |   -1.05 2673 |   -4.23 1978 |  Marshall
2720  Mike Evbagharu            =  -1.70      251  |   -0.24 1943 |   -1.46 2954 |  -15.72 2873 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Will Shortt               =  -1.71      171  |   -0.95 2571 |   -0.76 2443 |  -13.33 2741 |  Northern Ky.
2722  Cam Estevez               =  -1.71      253  |   -1.72 3025 |   +0.01 1655 |  -21.45 3081 |  Wagner
2723  Cal Furnish               =  -1.71      261  |   -0.85 2496 |   -0.86 2525 |  -10.06 2512 |  Oral Roberts
2724  Samu Adler                =  -1.71      257  |   -1.69 3010 |   -0.03 1692 |   +1.57 1427 |  Butler
2725  Trey Pettigrew            =  -1.72      138  |   -1.71 3019 |   -0.01 1672 |  -18.57 2985 |  Morgan St.
2726  Semaj Carter              =  -1.72      118  |   -1.13 2714 |   -0.59 2298 |  -19.72 3028 |  Montana
2727  Cameron Wallace           =  -1.72      271  |   -0.15 1852 |   -1.57 2996 |   -9.70 2483 |  Southern Miss.
2728  Jahki Howard              =  -1.72      311  |   +0.46 1208 |   -2.18 3165 |  -13.64 2762 |  LIU
2729  Atuka Bakhtadze           =  -1.72      195  |   -0.41 2106 |   -1.31 2862 |   -5.61 2105 |  Kansas City
2730  Finley Sheridan           =  -1.73      104  |   -1.29 2809 |   -0.44 2116 |  -24.96 3142 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Tyrese Lacey              =  -1.73      222  |   -0.52 2195 |   -1.21 2797 |   -9.10 2433 |  Little Rock
2732  Chris Lockett Jr.         =  -1.73      353  |   -0.43 2123 |   -1.30 2852 |   -6.58 2191 |  Jacksonville St.
2733  Sublime Gbiegba           =  -1.73      182  |   -0.32 2030 |   -1.41 2926 |  -11.63 2632 |  Vermont
2734  Halon Rawlins             =  -1.73      241  |   -1.28 2804 |   -0.45 2135 |   -2.99 1863 |  Fairfield
2735  James Evans Jr.           =  -1.73       96  |   -1.85 3068 |   +0.12 1496 |  -16.10 2893 |  UC Riverside
2736  Keon Mitchell             =  -1.73      145  |   -1.34 2838 |   -0.40 2072 |  -21.81 3086 |  Norfolk St.
2737  Isaac Ondekane            =  -1.74      201  |   -0.31 2027 |   -1.42 2930 |  -15.29 2846 |  Omaha
2738  D'Andre Harrison          =  -1.74      207  |   -0.95 2574 |   -0.79 2469 |  -15.08 2838 |  Loyola Maryland
2739  Alex Chaikin              =  -1.74      174  |   +0.88  833 |   -2.62 3209 |  -12.63 2700 |  UC San Diego
2740  Danny Young               =  -1.74      222  |   -1.60 2969 |   -0.15 1809 |  -11.20 2597 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  David Castillo            =  -1.74      264  |   -0.41 2110 |   -1.33 2875 |   -0.47 1614 |  Santa Clara
2742  James Graham              =  -1.75      303  |   -1.16 2739 |   -0.59 2292 |   -9.36 2459 |  Alabama A&M
2743  Ace Talbert               =  -1.75      208  |   -0.91 2540 |   -0.84 2511 |  -16.54 2909 |  Gardner-Webb
2744  Vinny Sigona              =  -1.75      239  |   -0.59 2255 |   -1.17 2770 |  -18.44 2980 |  Canisius
2745  Tamaje Izuagbe            =  -1.76      151  |   -0.22 1925 |   -1.54 2985 |   -9.28 2451 |  Purdue Fort Wayne
2746  Fontaine Williams, Jr.    =  -1.76      296  |   -1.04 2652 |   -0.71 2402 |  -14.70 2819 |  Southeast Mo. St.
2747  Ziyade Ndancky            =  -1.76      220  |   -0.55 2225 |   -1.21 2794 |  -18.04 2961 |  ULM
2748  Je'kel Cotton             =  -1.76      111  |   +0.09 1592 |   -1.86 3096 |  -20.78 3065 |  Detroit Mercy
2749  Niko Bundalo              =  -1.77      170  |   -1.09 2686 |   -0.68 2373 |  -11.82 2655 |  UT Arlington
2750  Nasir Mann                =  -1.78      515  |   +0.59 1066 |   -2.37 3182 |   -5.48 2090 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Nassim Mashhour           =  -1.78      410  |   +0.27 1413 |   -2.05 3148 |  -18.01 2960 |  Oakland
2752  Isaac Johnson             =  -1.78      153  |   -1.34 2840 |   -0.44 2124 |   -9.37 2463 |  Manhattan
2753  Greyson Uelmen            =  -1.79      330  |   +0.08 1603 |   -1.87 3099 |  -10.29 2532 |  UNI
2754  Akira Jacobs              =  -1.79      217  |   -0.47 2153 |   -1.32 2866 |   -1.75 1738 |  Fordham
2755  Ben Eisendrath            =  -1.79      261  |   -1.18 2755 |   -0.61 2319 |  -11.51 2623 |  Harvard
2756  Isaiah Alexander          =  -1.79      295  |   -0.83 2468 |   -0.96 2608 |   -6.92 2226 |  West Florida
2757  Andre Ngomabie            =  -1.79      151  |   -1.23 2777 |   -0.56 2255 |  -11.37 2614 |  South Carolina St.
2758  Jahni Summers             =  -1.79      312  |   -0.76 2408 |   -1.03 2668 |   -5.74 2125 |  South Dakota
2759  Samuele Miccoli           =  -1.79      347  |   -0.96 2589 |   -0.83 2506 |   -6.81 2213 |  Niagara
2760  Oliver Sassella           =  -1.80       93  |   -1.29 2806 |   -0.52 2195 |  -15.47 2859 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  David Simonovic           =  -1.80      213  |   -0.22 1928 |   -1.59 3004 |   -8.15 2346 |  Drexel
2762  Jayden Joseph             =  -1.80      154  |   -1.37 2854 |   -0.43 2112 |  -21.59 3083 |  Florida A&M
2763  Ahmad Torrence            =  -1.81      130  |   -1.52 2930 |   -0.29 1952 |  -20.66 3064 |  Norfolk St.
2764  Adam Boyd                 =  -1.81      251  |   -1.14 2724 |   -0.67 2365 |   -4.18 1974 |  Louisiana Tech
2765  K'Jei Parker              =  -1.81      180  |   -1.52 2934 |   -0.29 1950 |   -9.75 2485 |  Ball St.
2766  Kingston McKoy            =  -1.82      242  |   -1.40 2867 |   -0.41 2089 |   -9.59 2475 |  Colgate
2767  Greg Grays Jr.            =  -1.82      120  |   -0.86 2501 |   -0.96 2606 |  -21.13 3072 |  Detroit Mercy
2768  Anastasios Rozakeas       =  -1.82      161  |   -2.01 3113 |   +0.19 1415 |  -16.96 2933 |  Mount St. Mary's
2769  Collin Tanner             =  -1.83      124  |   -1.19 2761 |   -0.64 2341 |   -8.04 2334 |  Richmond
2770  Mason Porter-Brown        =  -1.83      186  |   -1.31 2818 |   -0.53 2207 |   -8.17 2349 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Christian Thompson        =  -1.83      131  |   -1.58 2957 |   -0.26 1919 |  -17.43 2945 |  Missouri St.
2772  Ky Pernell                =  -1.84      112  |   -0.15 1853 |   -1.68 3037 |   -0.75 1638 |  Texas St.
2773  William Kassi             =  -1.84      149  |   -0.16 1863 |   -1.68 3034 |  -23.37 3112 |  Oakland
2774  Dan Civello               =  -1.84      142  |   +0.05 1639 |   -1.89 3108 |  -11.65 2636 |  Dartmouth
2775  Jaxon Olvera              =  -1.84      348  |   -0.75 2394 |   -1.09 2709 |   -8.15 2345 |  Portland
2776  Max Gaspa                 =  -1.85      231  |   -1.35 2844 |   -0.49 2176 |   -8.51 2376 |  Bradley
2777  Cameron McNamee           =  -1.85      234  |   +0.56 1099 |   -2.41 3186 |   -7.68 2302 |  Dartmouth
2778  Dylan Warlick             =  -1.85      387  |   -0.35 2050 |   -1.50 2964 |  -15.77 2874 |  Weber St.
2779  JaJuan Nicholls           =  -1.85      203  |   -1.49 2919 |   -0.36 2027 |  -15.38 2851 |  Southern Utah
2780  Isaiah Dorceus            =  -1.85      159  |   -1.30 2817 |   -0.55 2235 |  -18.84 2996 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Marcus Hall               =  -1.85      385  |   +0.18 1504 |   -2.03 3137 |   -7.11 2239 |  Green Bay
2782  Cole Edelen               =  -1.85      140  |   -1.85 3069 |   -0.00 1664 |   -4.58 2009 |  Fairfield
2783  Sano Rutatika             =  -1.86      237  |   +0.07 1626 |   -1.92 3115 |   -9.73 2484 |  West Florida
2784  Justas Stonkus            =  -1.86      279  |   -0.57 2242 |   -1.29 2843 |   -7.32 2266 |  California Baptist
2785  Marcus Banks              =  -1.86      285  |   -0.99 2612 |   -0.86 2532 |  -11.35 2611 |  The Citadel
2786  Jacob Daniels             =  -1.86      308  |   -0.60 2263 |   -1.26 2830 |   -7.88 2320 |  Wofford
2787  Christian Winborne        =  -1.86      199  |   -0.43 2122 |   -1.43 2938 |  -12.41 2683 |  Nicholls
2788  Omer Hamama               =  -1.86      153  |   -0.74 2390 |   -1.12 2728 |  -14.86 2829 |  Eastern Ky.
2789  Campbell Blogg            =  -1.87       98  |   -2.33 3175 |   +0.47 1106 |  -21.42 3080 |  Northern Colo.
2790  Sadiku Ibine Ayo          =  -1.87      216  |   -0.75 2397 |   -1.12 2725 |   -8.54 2380 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Andrew Crawford           =  -1.87      275  |   -1.00 2621 |   -0.86 2529 |  -13.44 2748 |  Northern Colo.
2792  Isaiah Griffin            =  -1.87      287  |   -0.81 2452 |   -1.05 2679 |  -22.98 3105 |  UMES
2793  Ace Flagg                 =  -1.87      339  |   -1.55 2948 |   -0.32 1978 |  -10.49 2541 |  Maine
2794  Jaylen Cross              =  -1.87      301  |   -1.14 2719 |   -0.74 2424 |   -7.42 2273 |  Coastal Carolina
2795  Jasteven Walker           =  -1.88      134  |   -1.71 3024 |   -0.16 1818 |  -24.85 3139 |  Alabama St.
2796  Trey Perry                =  -1.88      324  |   -1.32 2834 |   -0.55 2243 |   -8.14 2343 |  Coastal Carolina
2797  Aidan Losiewicz           =  -1.88      147  |   -0.30 2015 |   -1.58 2999 |  -14.15 2794 |  New Haven
2798  Xavier Abreu              =  -1.89      242  |   -0.74 2389 |   -1.14 2745 |   -4.66 2016 |  Col. of Charleston
2799  Cameron Simpson           =  -1.89      165  |   -1.31 2825 |   -0.58 2272 |  -17.43 2944 |  Nicholls
2800  Josh Smith                =  -1.89      137  |   -0.59 2258 |   -1.30 2854 |   -4.22 1976 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Kevin McCarthy            =  -1.90      186  |   -0.20 1915 |   -1.69 3042 |  -14.36 2806 |  Army West Point
2802  Luke Soden                =  -1.90      273  |   +0.04 1651 |   -1.94 3121 |  -13.82 2772 |  Bucknell
2803  Wyatt Nausadis            =  -1.90      235  |   -1.29 2811 |   -0.62 2322 |   -7.66 2298 |  American
2804  Jordyn Buchanan           =  -1.91      199  |   -1.66 2996 |   -0.24 1904 |   -7.42 2274 |  East Carolina
2805  Jamari Piercy             =  -1.91      257  |   -1.66 2994 |   -0.25 1913 |  -18.67 2990 |  Coppin St.
2806  Justin McCarter           =  -1.91      202  |   -0.25 1953 |   -1.66 3028 |  -11.76 2647 |  Eastern Ky.
2807  Jeremy Nyakundi           =  -1.91      104  |   -1.49 2912 |   -0.42 2097 |  -35.07 3214 |  Ark.-Pine Bluff
2808  Zion Wilburn              =  -1.91      153  |   -0.96 2595 |   -0.95 2591 |   -6.87 2220 |  Georgia St.
2809  Mazi Mosley               =  -1.91      352  |   -1.32 2833 |   -0.59 2290 |   -3.47 1905 |  LMU (CA)
2810  Wilguens Junior Exacte    =  -1.91      355  |   -0.99 2607 |   -0.93 2581 |  -14.21 2798 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Caleb Crawford            =  -1.91      191  |   -0.49 2178 |   -1.42 2931 |  -11.73 2646 |  Maine
2812  Chol Machot               =  -1.92      142  |   -1.61 2973 |   -0.31 1971 |   -1.71 1734 |  Georgetown
2813  Eddrin Bronson            =  -1.92      237  |   -1.22 2775 |   -0.69 2383 |  -10.75 2564 |  The Citadel
2814  Jacob Wassler             =  -1.92      305  |   -0.07 1767 |   -1.85 3093 |   -9.77 2489 |  Bellarmine
2815  Clarence Payia            =  -1.93      109  |   -0.88 2514 |   -1.05 2674 |  -16.54 2910 |  Green Bay
2816  Christian Matos           =  -1.93      147  |   -0.64 2296 |   -1.29 2848 |   -7.43 2275 |  Chattanooga
2817  Ty Francis                =  -1.94      318  |   -2.10 3135 |   +0.16 1444 |  -11.08 2592 |  Le Moyne
2818  Trey Simpson              =  -1.94      134  |   -1.59 2961 |   -0.35 2018 |   -9.81 2494 |  Kennesaw St.
2819  Elijah Crispin            =  -1.94      122  |   -2.11 3138 |   +0.17 1437 |  -20.57 3061 |  Bryant
2820  Malachi Brown             =  -1.94      239  |   -1.61 2974 |   -0.33 1995 |  -13.96 2782 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Riley Fox                 =  -1.94      325  |   -1.47 2904 |   -0.47 2158 |   -9.21 2442 |  Yale
2822  Micah Davis               =  -1.95       99  |   -0.93 2558 |   -1.02 2656 |  -28.30 3186 |  Winthrop
2823  Dywane Chess              =  -1.95      263  |   -0.96 2583 |   -0.99 2634 |   -6.84 2215 |  Marist
2824  Andrew Nagy               =  -1.95      257  |   -0.11 1809 |   -1.84 3092 |  -13.12 2735 |  North Dakota St.
2825  David Burnett             =  -1.96      303  |   -1.03 2642 |   -0.93 2583 |  -11.33 2609 |  Navy
2826  Jael Martin               =  -1.96      215  |   -1.01 2623 |   -0.95 2597 |   -8.62 2388 |  CSUN
2827  Tyler Mrus                =  -1.96      293  |   -0.69 2350 |   -1.27 2833 |  -11.44 2621 |  The Citadel
2828  Cam Amboree               =  -1.97      200  |   +0.26 1419 |   -2.24 3174 |  -24.48 3129 |  Southern U.
2829  Will Fowler               =  -1.97      168  |   -1.79 3048 |   -0.18 1843 |  -18.29 2971 |  Canisius
2830  Jaden Vance               =  -1.98      135  |   -0.34 2043 |   -1.64 3020 |  -15.72 2872 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Rocco Lamuno              =  -1.99      322  |   -1.24 2787 |   -0.75 2430 |  -13.70 2768 |  Bucknell
2832  Isaiah Barganier          =  -1.99      146  |   -1.68 3005 |   -0.31 1967 |  -25.42 3153 |  Alabama St.
2833  Caleb Cameron             =  -1.99      348  |   -1.01 2628 |   -0.98 2616 |  -24.38 3128 |  Mississippi Val.
2834  Duor Duor                 =  -2.00      236  |   -1.14 2722 |   -0.85 2521 |  -18.68 2991 |  N.C. Central
2835  Dom Clay                  =  -2.00      200  |   -2.08 3132 |   +0.08 1548 |  -12.81 2710 |  Lindenwood
2836  Rayzhon Bergersen         =  -2.00      160  |   -1.51 2927 |   -0.50 2177 |   +0.17 1564 |  Boise St.
2837  Gio Sanford               =  -2.01      218  |   -1.80 3050 |   -0.21 1873 |  -14.53 2813 |  Southeastern La.
2838  Cole Kirouac              =  -2.01      140  |   -1.73 3032 |   -0.27 1933 |   -6.27 2165 |  Georgia Tech
2839  Levi Beckwith             =  -2.01      220  |   -1.49 2915 |   -0.52 2199 |  -25.95 3163 |  UMES
2840  Kyle Morgan               =  -2.01      250  |   -0.79 2430 |   -1.22 2798 |  -13.94 2780 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Tsvet Sotirov             =  -2.01      117  |   -0.85 2489 |   -1.17 2767 |  -14.04 2786 |  Ga. Southern
2842  Brock Scholl              =  -2.02      109  |   -1.05 2660 |   -0.96 2611 |  -22.06 3092 |  Omaha
2843  Xavier Spencer            =  -2.02      301  |   -1.94 3098 |   -0.07 1733 |  -10.67 2555 |  Lindenwood
2844  Ladji Dembele             =  -2.02      196  |   -0.23 1936 |   -1.79 3068 |  -12.54 2693 |  Washington St.
2845  Daniel Thomas             =  -2.02      313  |   -0.94 2567 |   -1.07 2696 |  -11.00 2586 |  UNC Asheville
2846  DaJohn Craig              =  -2.02      129  |   -1.25 2792 |   -0.77 2448 |  -14.99 2835 |  Coastal Carolina
2847  Cristian Sanon            =  -2.02      324  |   -1.17 2748 |   -0.85 2520 |  -16.95 2932 |  N.C. Central
2848  Dionte Neal               =  -2.02      327  |   -0.39 2090 |   -1.63 3014 |  -11.25 2603 |  UNC Greensboro
2849  Jalen StClair             =  -2.02      146  |   -1.60 2970 |   -0.42 2100 |  -11.21 2599 |  Delaware St.
2850  Tuscan Onuoha             =  -2.03      106  |   -1.73 3034 |   -0.30 1953 |  -29.07 3192 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Kedrick Osby              =  -2.03      283  |   -1.07 2671 |   -0.96 2600 |  -14.83 2826 |  LSU New Orleans
2852  Petar Ivancic             =  -2.03      136  |   -1.68 3006 |   -0.35 2014 |   -7.08 2238 |  CSU Bakersfield
2853  Daylon Dickerson          =  -2.03      245  |   -0.79 2425 |   -1.25 2820 |   -9.68 2481 |  West Florida
2854  Keith Richard             =  -2.03      334  |   -1.71 3021 |   -0.32 1988 |  -12.81 2712 |  Morgan St.
2855  Quaran McPherson          =  -2.03      183  |   -1.15 2729 |   -0.89 2550 |  -18.86 2999 |  ULM
2856  Jayden Moore              =  -2.04      221  |   -1.65 2993 |   -0.39 2055 |   -8.14 2344 |  North Dakota
2857  Kaden Brown               =  -2.05      300  |   -1.96 3103 |   -0.09 1743 |  -12.79 2708 |  Southern Ind.
2858  Miles Rose                =  -2.05      216  |   +0.87  844 |   -2.92 3225 |  -11.18 2595 |  UAlbany
2859  Qadir Martin              =  -2.05      168  |   -0.67 2330 |   -1.38 2905 |   -8.31 2357 |  Fairfield
2860  Damone King               =  -2.05      247  |   -0.69 2345 |   -1.36 2897 |  -11.42 2617 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Vasean Allette            =  -2.06      247  |   -1.16 2745 |   -0.89 2561 |  -16.07 2888 |  LIU
2862  Daniel Michelini-Jackson  =  -2.06      250  |   -0.76 2410 |   -1.29 2849 |  -11.37 2613 |  A&M-Corpus Christi
2863  Nathan Amoran             =  -2.06      246  |   -1.77 3040 |   -0.29 1947 |  -15.70 2871 |  Idaho St.
2864  Kenneth Chime             =  -2.06      305  |   -0.67 2329 |   -1.39 2916 |  -15.92 2877 |  West Ga.
2865  Kaleb Myers               =  -2.07       96  |   -1.59 2962 |   -0.49 2171 |  -21.13 3073 |  New Hampshire
2866  Cam Ryans                 =  -2.08      292  |   -1.39 2862 |   -0.68 2375 |  -10.12 2517 |  Austin Peay
2867  Emil Skytta               =  -2.08      142  |   -1.79 3044 |   -0.30 1954 |  -12.96 2722 |  Portland St.
2868  Ta'Zir Smith              =  -2.09      276  |   -1.87 3075 |   -0.22 1879 |  -13.06 2729 |  Robert Morris
2869  KJ Greene                 =  -2.09      393  |   -0.68 2342 |   -1.41 2923 |   -2.00 1766 |  Tulane
2870  Xinyi Li                  =  -2.10      119  |   -1.11 2700 |   -0.99 2627 |  -23.51 3116 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Emmett Marquardt          =  -2.10      283  |   -1.50 2921 |   -0.60 2308 |  -14.04 2787 |  Eastern Wash.
2872  Diego Roman               =  -2.10      217  |   -1.52 2931 |   -0.58 2274 |   -7.23 2256 |  South Alabama
2873  KJ Tenner                 =  -2.10      344  |   -0.55 2227 |   -1.55 2986 |   -7.32 2268 |  UTSA
2874  Saxby Sunderland          =  -2.11      244  |   -0.97 2598 |   -1.14 2744 |  -26.67 3170 |  Alcorn
2875  Jon Mani                  =  -2.11      285  |   -2.04 3120 |   -0.07 1730 |  -12.45 2685 |  UNC Greensboro
2876  Brandon McCreesh          =  -2.11      369  |   -1.79 3043 |   -0.33 1994 |  -17.43 2946 |  UIW
2877  Redd Thompson Jr.         =  -2.11      403  |   -1.12 2707 |   -0.99 2632 |  -13.62 2761 |  Mount St. Mary's
2878  Tre Norman                =  -2.12      328  |   -0.70 2360 |   -1.41 2925 |  -16.58 2912 |  Milwaukee
2879  Mason Blackwood           =  -2.12      162  |   -0.78 2420 |   -1.34 2880 |   -5.35 2079 |  St. Bonaventure
2880  Mike Loughnane            =  -2.12      397  |   -0.55 2221 |   -1.57 2995 |   -5.79 2128 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Aaron Bliss               =  -2.12      114  |   -0.48 2163 |   -1.65 3025 |  -20.36 3055 |  Utah Tech
2882  Caleb Middleton           =  -2.13      168  |   +0.27 1410 |   -2.40 3185 |  -13.72 2769 |  Coastal Carolina
2883  Connor Dick               =  -2.13      104  |   -1.62 2981 |   -0.51 2189 |  -24.24 3127 |  Montana
2884  Marquintez Dixon          =  -2.13      148  |   -1.12 2711 |   -1.01 2643 |  -24.81 3137 |  Alabama St.
2885  Andre Wright Jr.          =  -2.14      399  |   -0.64 2302 |   -1.49 2961 |   -6.73 2206 |  Campbell
2886  Jaylen Wharton            =  -2.15      127  |   -1.01 2622 |   -1.14 2743 |  -30.06 3200 |  Prairie View
2887  Danilo Jovanovich         =  -2.15      371  |   +0.15 1531 |   -2.30 3177 |  -16.01 2883 |  Milwaukee
2888  Dylan Veillette           =  -2.15      110  |   -1.02 2634 |   -1.13 2733 |  -19.53 3020 |  Merrimack
2889  Jaden Zimmerman           =  -2.15      155  |   -0.61 2269 |   -1.55 2989 |   -3.92 1951 |  Grand Canyon
2890  Rajan Roberts             =  -2.15      158  |   -0.69 2352 |   -1.46 2950 |   -4.12 1968 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Jess Esso Essis           =  -2.16      275  |   -1.62 2977 |   -0.55 2229 |  -13.37 2744 |  Cal Poly
2892  Josh Dixon                =  -2.16      230  |   +0.42 1253 |   -2.58 3206 |   -8.42 2366 |  Ga. Southern
2893  Ja'Caiden Cone            =  -2.17      123  |   -0.82 2459 |   -1.35 2890 |  -16.00 2882 |  South Carolina St.
2894  Ezenwa Nwakamma           =  -2.17      191  |   -0.83 2476 |   -1.34 2881 |  -16.99 2934 |  LSU New Orleans
2895  Nick Richart              =  -2.17      137  |   -0.83 2472 |   -1.34 2885 |  -12.22 2678 |  California Baptist
2896  Oliver Spence             =  -2.17      137  |   -0.87 2504 |   -1.31 2860 |  -20.34 3052 |  Morgan St.
2897  Amont'e Allen-Johnson     =  -2.17      326  |   -0.42 2113 |   -1.76 3060 |  -10.80 2569 |  USC Upstate
2898  Raphel Laurent            =  -2.17      278  |   -1.31 2819 |   -0.87 2537 |  -11.35 2610 |  Central Conn. St.
2899  Aleksa Ristic             =  -2.18      167  |   -0.74 2387 |   -1.44 2947 |  -10.44 2540 |  Belmont
2900  Cameron Johnson           =  -2.18      281  |   -2.30 3170 |   +0.11 1503 |  -16.08 2890 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Gustav Knudsen            =  -2.18      307  |   -1.77 3041 |   -0.41 2088 |   -0.52 1621 |  San Francisco
2902  Raysean Johnson           =  -2.19      143  |   -1.49 2920 |   -0.69 2386 |  -18.63 2988 |  FDU
2903  Chris Arias               =  -2.19      271  |   -0.26 1966 |   -1.93 3119 |   -9.67 2480 |  Wofford
2904  Keziah Ekissi             =  -2.19      234  |   -1.00 2613 |   -1.19 2784 |   -7.62 2293 |  CSUN
2905  Iker Garmendia            =  -2.19      168  |   -1.54 2941 |   -0.65 2344 |  -13.09 2731 |  Elon
2906  Isaiah Coleman            =  -2.19      190  |   +0.04 1650 |   -2.23 3173 |  -10.56 2545 |  UTSA
2907  Ty Bevins                 =  -2.19      304  |   -0.29 2007 |   -1.90 3110 |  -17.68 2955 |  Rider
2908  Jordan Wright             =  -2.19      101  |   -1.87 3077 |   -0.32 1980 |  -12.61 2697 |  Eastern Mich.
2909  Daeshun Ruffin            =  -2.20      215  |   -2.12 3140 |   -0.08 1737 |  -28.15 3184 |  Jackson St.
2910  Brett Wright              =  -2.20      192  |   -0.38 2076 |   -1.81 3081 |  -13.03 2728 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Baasil Saunders           =  -2.21      258  |   -2.32 3174 |   +0.12 1497 |  -19.50 3017 |  Coppin St.
2912  Christian Jones           =  -2.21      371  |   -0.81 2450 |   -1.40 2920 |   -4.53 2005 |  UMass Lowell
2913  Jonas Zilinskas           =  -2.22      137  |   -0.90 2523 |   -1.32 2868 |  -13.87 2775 |  California Baptist
2914  Mark Lavrenov             =  -2.23      241  |   -1.98 3109 |   -0.24 1902 |  -12.11 2667 |  New Mexico St.
2915  Myles Parker              =  -2.23      152  |   -2.09 3133 |   -0.14 1804 |  -10.74 2562 |  Marist
2916  Ethan Blackmon            =  -2.23      126  |   -1.75 3035 |   -0.48 2166 |  -13.00 2726 |  Louisiana Tech
2917  Andrej Acimovic           =  -2.23      219  |   -0.76 2411 |   -1.47 2956 |  -13.70 2767 |  Missouri St.
2918  Tameron Ferguson          =  -2.23      391  |   -0.02 1720 |   -2.21 3170 |   +3.12 1304 |  Arkansas St.
2919  Warren Marshall IV        =  -2.23      293  |   -0.41 2109 |   -1.82 3083 |  -18.85 2997 |  Oakland
2920  Davis Bynum               =  -2.24      149  |   -1.68 3008 |   -0.55 2248 |  -26.24 3166 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Jhace Johnson             =  -2.25      234  |   -1.72 3028 |   -0.53 2214 |  -13.67 2766 |  Central Conn. St.
2922  Hussain Williams          =  -2.25      248  |   -1.46 2895 |   -0.79 2472 |  -19.35 3010 |  Coppin St.
2923  Yakhya Diop               =  -2.25      266  |   -1.59 2963 |   -0.66 2357 |  -14.30 2803 |  Mount St. Mary's
2924  Kam Wylie                 =  -2.25      144  |   -1.29 2808 |   -0.96 2607 |  -23.20 3108 |  Rider
2925  Justyn Fernandez          =  -2.25      243  |   -1.50 2922 |   -0.75 2433 |   -5.58 2101 |  UAB
2926  Darius Lopes              =  -2.25      310  |   -1.86 3072 |   -0.39 2061 |  -11.22 2600 |  Maine
2927  Mason Abittan             =  -2.25      294  |   -0.59 2259 |   -1.66 3029 |  -15.52 2860 |  Weber St.
2928  Nasir Whitlock            =  -2.26      267  |   -1.08 2678 |   -1.17 2771 |   -3.71 1934 |  Georgia Tech
2929  Rocco Awad                =  -2.26      230  |   -2.69 3198 |   +0.43 1152 |  -17.00 2935 |  NJIT
2930  Sean Morgan               =  -2.26      188  |   -0.45 2143 |   -1.81 3079 |  -23.65 3119 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Macarhy Morris            =  -2.26      332  |   -0.94 2562 |   -1.33 2873 |  -15.41 2852 |  Idaho St.
2932  Tyler Ringgold            =  -2.26      289  |   -0.19 1901 |   -2.07 3152 |   -4.19 1975 |  Tulane
2933  Brendan Johnson           =  -2.27      438  |   -1.32 2829 |   -0.95 2596 |  -18.27 2969 |  Coppin St.
2934  Coen Collier              =  -2.27      180  |   -2.19 3157 |   -0.08 1738 |  -14.72 2820 |  USC Upstate
2935  Brady Loughlin            =  -2.27      292  |   -1.45 2888 |   -0.83 2500 |   -6.44 2179 |  Brown
2936  Jalen Griffith            =  -2.28      161  |   -1.49 2914 |   -0.79 2474 |  -19.70 3026 |  Eastern Wash.
2937  Daniel Johnson            =  -2.28      259  |   -0.84 2482 |   -1.44 2946 |  -19.52 3019 |  Bethune-Cookman
2938  Spence Sims               =  -2.28      386  |   -0.08 1770 |   -2.21 3169 |  -11.38 2615 |  Winthrop
2939  Latif Diouf               =  -2.29      207  |   -0.56 2230 |   -1.73 3051 |   -8.21 2353 |  Kent St.
2940  Seth Hubbard              =  -2.29      295  |   -0.99 2610 |   -1.30 2855 |  -13.42 2747 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Elijah Kelly              =  -2.29      205  |   -2.20 3158 |   -0.10 1755 |   -8.87 2416 |  Longwood
2942  Zion Pipkin               =  -2.30      250  |   -1.56 2949 |   -0.74 2426 |  -10.88 2578 |  Sam Houston
2943  Anthony Breland           =  -2.30      184  |   -1.03 2639 |   -1.27 2831 |  -18.30 2972 |  Southern Utah
2944  Jack Sullivan             =  -2.30      259  |   -1.05 2656 |   -1.25 2821 |  -11.67 2639 |  Yale
2945  Tanner Cuff               =  -2.30      176  |   -1.17 2750 |   -1.13 2736 |   -4.98 2047 |  Hawaii
2946  Cayden Ward               =  -2.30      180  |   -0.41 2107 |   -1.89 3107 |  -18.75 2992 |  Cal Poly
2947  Sayed Sayed               =  -2.31      142  |   -2.61 3189 |   +0.30 1294 |  -24.54 3131 |  Texas Southern
2948  Mike Williams             =  -2.31      295  |   -2.31 3171 |   -0.00 1667 |  -25.06 3148 |  Jackson St.
2949  U-Mier Graham             =  -2.31      376  |   -1.81 3054 |   -0.50 2179 |  -11.59 2631 |  UAlbany
2950  Taj Bryant                =  -2.32      259  |   -2.84 3210 |   +0.53 1039 |  -21.08 3069 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Terrence Hampton Jr.      =  -2.32      180  |   -1.47 2903 |   -0.85 2518 |  -25.44 3154 |  Alabama St.
2952  Jake Lemelman             =  -2.33      408  |   -0.80 2445 |   -1.52 2976 |  -14.51 2811 |  Mercyhurst
2953  Kameron Tinsley           =  -2.33      289  |   -0.70 2359 |   -1.63 3011 |   -5.90 2139 |  IU Indy
2954  Jakai Sanders             =  -2.33      221  |   -1.70 3018 |   -0.62 2330 |  -18.46 2983 |  Monmouth
2955  Shay Stephens             =  -2.33      255  |   -0.92 2543 |   -1.42 2929 |  -15.36 2850 |  Western Ill.
2956  Trevor Hennig             =  -2.33      231  |   -1.28 2803 |   -1.05 2678 |   -5.57 2100 |  ETSU
2957  AJ Dixon                  =  -2.33      113  |   -1.03 2638 |   -1.31 2858 |  -16.64 2919 |  Utah Valley
2958  Kieran Mullen             =  -2.33      161  |   -2.04 3122 |   -0.29 1951 |  -10.90 2579 |  Fla. Atlantic
2959  Jaxson Whitaker           =  -2.34      295  |   +0.05 1646 |   -2.39 3184 |  -12.17 2671 |  Central Mich.
2960  Jamias Ferere             =  -2.35      190  |   +0.40 1268 |   -2.75 3216 |  -19.99 3038 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  DJ Davis                  =  -2.35      173  |   -1.14 2725 |   -1.21 2793 |  -27.13 3179 |  Jackson St.
2962  JJ Starling               =  -2.36      316  |   -1.68 3002 |   -0.68 2371 |   -8.83 2410 |  Buffalo
2963  Ja'Corey Robinson         =  -2.36      239  |   -2.24 3163 |   -0.11 1780 |  -14.77 2823 |  Radford
2964  Olavi Suutela             =  -2.36      135  |   -0.64 2299 |   -1.72 3047 |  -15.99 2880 |  UC San Diego
2965  Hunter Adam               =  -2.37      384  |   -1.08 2679 |   -1.29 2842 |   -8.67 2394 |  Portland
2966  Jozohn Price              =  -2.38      129  |   -0.74 2391 |   -1.63 3015 |  -26.73 3173 |  N.C. Central
2967  Kyrell Shaw               =  -2.38      143  |   -0.63 2292 |   -1.75 3057 |  -20.19 3047 |  Morehead St.
2968  Josh Ibukunoluwa          =  -2.38      141  |   -2.08 3131 |   -0.30 1956 |  -15.69 2869 |  Bradley
2969  Jaylin Payne              =  -2.39      107  |   -1.44 2879 |   -0.95 2593 |  -12.77 2706 |  FIU
2970  Favour Aire               =  -2.40      108  |   -1.71 3022 |   -0.69 2378 |  -30.70 3203 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Elijah Mitchell           =  -2.40      254  |   -1.53 2938 |   -0.87 2540 |  -23.46 3114 |  Prairie View
2972  Luke Kearney              =  -2.40      147  |   -0.46 2149 |   -1.94 3122 |  -16.63 2916 |  Portland St.
2973  Andrew Austin             =  -2.41      113  |   -1.84 3065 |   -0.57 2261 |  -26.46 3167 |  Eastern Ill.
2974  Justin Jones              =  -2.42      256  |   -2.16 3149 |   -0.26 1921 |  -19.38 3012 |  Norfolk St.
2975  Derrian Ford              =  -2.42      327  |   -0.41 2100 |   -2.02 3136 |   -5.86 2136 |  Temple
2976  Damien King               =  -2.42      200  |   -2.00 3111 |   -0.42 2098 |  -17.61 2951 |  Le Moyne
2977  Cole Farrell              =  -2.43      231  |   -1.67 2999 |   -0.76 2440 |  -13.66 2764 |  Niagara
2978  Manning Shareef           =  -2.44      179  |   -1.16 2740 |   -1.28 2839 |  -17.37 2943 |  Northern Colo.
2979  Trey Brown                =  -2.44      288  |   -2.16 3148 |   -0.28 1942 |  -19.70 3027 |  N.C. Central
2980  Jamyron Keller            =  -2.44      272  |   -1.91 3086 |   -0.54 2223 |  -10.59 2547 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Will Gerdes               =  -2.45      128  |   -1.10 2696 |   -1.35 2887 |  -19.90 3034 |  UNI
2982  Haki Muhammad II          =  -2.45      105  |   -0.75 2403 |   -1.70 3044 |  -26.79 3176 |  Southeastern La.
2983  Devon Malcolm             =  -2.45      140  |   -3.33 3227 |   +0.88  719 |  -14.94 2833 |  UC Riverside
2984  Jaiden Feroah             =  -2.45      324  |   -1.68 3004 |   -0.77 2453 |  -16.16 2896 |  Southern Utah
2985  Justin Page               =  -2.46      225  |   +0.08 1614 |   -2.54 3202 |  -25.66 3156 |  Southern U.
2986  Miles Webb                =  -2.46      273  |   -0.79 2427 |   -1.67 3032 |  -12.90 2717 |  USC Upstate
2987  Anthony Igiede            =  -2.47      375  |   -0.28 1993 |   -2.19 3166 |  -10.01 2507 |  Southern Miss.
2988  Stephaun Walker           =  -2.47      267  |   -1.44 2882 |   -1.03 2665 |  -11.72 2644 |  Alabama A&M
2989  Jinwoo Kim                =  -2.47      335  |   -0.91 2532 |   -1.56 2993 |  -11.68 2640 |  Navy
2990  Jeromy Davis              =  -2.47      288  |   -0.68 2341 |   -1.79 3071 |   -9.10 2434 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Daniel Ntambwe            =  -2.48      201  |   -1.52 2932 |   -0.95 2599 |  -19.04 3006 |  Eastern Ill.
2992  Ryan Pettis               =  -2.48      164  |   -2.05 3124 |   -0.42 2099 |  -25.06 3146 |  Wagner
2993  Pearse McGuinn            =  -2.48      106  |   -0.20 1909 |   -2.28 3176 |  -25.71 3158 |  Stonehill
2994  Julius Gizzi              =  -2.48      183  |   -1.20 2767 |   -1.28 2836 |  -16.42 2906 |  Bellarmine
2995  Jackson Seastrunk         =  -2.49      116  |   -0.81 2447 |   -1.69 3038 |  -18.34 2974 |  Bradley
2996  Elijah Hernandez          =  -2.49      125  |   -1.90 3084 |   -0.60 2301 |  -41.23 3227 |  Ark.-Pine Bluff
2997  Ayden Carter              =  -2.49      224  |   -0.41 2111 |   -2.08 3153 |  -18.80 2993 |  Detroit Mercy
2998  Camden Thompson           =  -2.49      213  |   -0.99 2605 |   -1.51 2969 |  -22.55 3100 |  Oakland
2999  Jamai Felt                =  -2.50      153  |   -1.62 2979 |   -0.87 2541 |  -15.12 2840 |  Little Rock
3000  Josiah Coleman            =  -2.50      290  |   -3.62 3230 |   +1.12  542 |   -9.80 2492 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Devin Dinkins             =  -2.50      150  |   -1.59 2965 |   -0.91 2573 |  -11.42 2616 |  Delaware
3002  Deven Bates               =  -2.50       93  |   -1.18 2758 |   -1.32 2865 |  -18.91 3002 |  Louisiana Tech
3003  Geon Hutchins             =  -2.50      193  |   -2.05 3123 |   -0.45 2128 |  -15.35 2848 |  UNI
3004  Jalen Carruth             =  -2.50      117  |   -0.24 1941 |   -2.27 3175 |  -19.96 3036 |  Alabama A&M
3005  Jordan Muller             =  -2.51      314  |   -0.47 2154 |   -2.05 3146 |   -7.72 2305 |  California Baptist
3006  Guzman Vasilic            =  -2.52      218  |   -0.89 2516 |   -1.63 3017 |  -16.40 2904 |  Cal Poly
3007  Justin Hinds              =  -2.53      158  |   -0.74 2379 |   -1.80 3075 |   -8.91 2421 |  Air Force
3008  Quron Elliott             =  -2.53      283  |   +0.05 1643 |   -2.58 3205 |   -8.70 2399 |  Manhattan
3009  Anton Safin               =  -2.54       97  |   -1.21 2772 |   -1.33 2872 |  -20.61 3062 |  California Baptist
3010  Meechie White             =  -2.54      212  |   -0.85 2488 |   -1.69 3040 |  -12.81 2711 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Adam Tokpah               =  -2.54      186  |   -2.65 3195 |   +0.11 1504 |  -30.82 3205 |  Alcorn
3012  Tai Hamilton              =  -2.54      109  |   -1.90 3085 |   -0.64 2338 |  -23.97 3123 |  Winthrop
3013  Luke Jungers              =  -2.54      275  |   -1.64 2989 |   -0.90 2563 |   -8.59 2385 |  Iona
3014  Cham Okey                 =  -2.54      265  |   -0.75 2404 |   -1.79 3067 |  -15.96 2879 |  LSU New Orleans
3015  Cahmai Crosby             =  -2.54      257  |   -1.46 2894 |   -1.09 2702 |  -16.80 2926 |  Omaha
3016  Christian Valarezo        =  -2.54      188  |   -0.82 2465 |   -1.72 3046 |  -13.67 2765 |  West Florida
3017  Aaron Hall                =  -2.55      100  |   -2.12 3141 |   -0.42 2101 |  -33.93 3212 |  Southern U.
3018  Darius Livingston         =  -2.55      322  |   -2.22 3160 |   -0.33 1996 |  -14.79 2825 |  Robert Morris
3019  Michael Collins           =  -2.55      180  |   -0.67 2328 |   -1.88 3105 |   -7.28 2261 |  Lamar University
3020  Aaron Powell              =  -2.56      226  |   -1.83 3060 |   -0.72 2413 |  -18.15 2966 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Jayden Kelsey             =  -2.56      172  |   -1.18 2752 |   -1.38 2907 |  -11.54 2626 |  Binghamton
3022  Keith McKnight            =  -2.56      322  |   -0.67 2326 |   -1.89 3106 |   -9.11 2435 |  Quinnipiac
3023  Trenton Walters           =  -2.56       94  |   -1.84 3061 |   -0.73 2417 |  -26.75 3174 |  Niagara
3024  Ace Valentine             =  -2.56      244  |   -0.93 2553 |   -1.64 3018 |  -16.75 2925 |  Robert Morris
3025  Cade Orness               =  -2.58      167  |   -2.19 3155 |   -0.39 2057 |  -20.36 3054 |  Mount St. Mary's
3026  Dyllan Thompson           =  -2.58      171  |   -0.07 1766 |   -2.51 3198 |  -21.67 3084 |  Weber St.
3027  Chandler Thomas           =  -2.59       99  |   -1.07 2669 |   -1.52 2973 |  -29.84 3199 |  N.C. Central
3028  Riley Parker              =  -2.59      338  |   -1.63 2985 |   -0.96 2605 |  -10.18 2525 |  Portland
3029  Matt Anglo                =  -2.59      172  |   -0.84 2484 |   -1.75 3056 |  -29.02 3191 |  Mississippi Val.
3030  Kelcy Phipps              =  -2.59      259  |   -1.45 2887 |   -1.15 2746 |  -12.91 2718 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Jovan Ristic              =  -2.60      278  |   -2.20 3159 |   -0.40 2071 |  -14.36 2807 |  UMBC
3032  B.J. Davis-Ray            =  -2.60      367  |   -1.85 3070 |   -0.74 2428 |   -9.06 2432 |  Northern Ky.
3033  DeAndre Williams          =  -2.60      376  |   -0.77 2416 |   -1.82 3084 |  -11.81 2651 |  Maine
3034  Jaden Smith               =  -2.62      188  |   -1.82 3056 |   -0.79 2471 |  -17.02 2936 |  Ball St.
3035  Ibrahima Traore           =  -2.62      269  |   -2.10 3136 |   -0.51 2194 |  -14.39 2809 |  Morgan St.
3036  Deandre Jones             =  -2.63      169  |   -1.70 3013 |   -0.93 2584 |  -20.96 3067 |  Cleveland St.
3037  JJ Kelly                  =  -2.63      273  |   -1.20 2766 |   -1.43 2936 |  -10.80 2570 |  UTSA
3038  Jason Kimbrough Jr.       =  -2.64      311  |   -0.66 2309 |   -1.99 3127 |  -21.16 3074 |  Texas Southern
3039  Paul McMillan IV          =  -2.65      271  |   -1.36 2852 |   -1.28 2840 |  -23.37 3111 |  Alabama St.
3040  Angel Montas Jr.          =  -2.65      295  |   -0.84 2478 |   -1.81 3080 |   -9.82 2496 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  John St. Germain III      =  -2.66      149  |   -1.86 3071 |   -0.80 2478 |  -21.18 3075 |  Holy Cross
3042  Tayeshawn Cunningham-Pemb =  -2.67      248  |   -1.42 2871 |   -1.25 2825 |  -10.39 2537 |  Quinnipiac
3043  Jordan Pennick            =  -2.67      308  |   -1.13 2717 |   -1.54 2984 |  -10.21 2527 |  Navy
3044  John Roland               =  -2.67      110  |   -1.22 2776 |   -1.45 2948 |  -23.26 3109 |  William & Mary
3045  Tybo Bailey               =  -2.67      197  |   -1.58 2958 |   -1.09 2710 |  -16.69 2923 |  Southeastern La.
3046  Cornelius Robinson Jr.    =  -2.68      183  |   -1.72 3027 |   -0.96 2604 |  -19.41 3014 |  Hampton
3047  Alex Montes               =  -2.68      157  |   -0.84 2481 |   -1.84 3091 |  -27.82 3183 |  Florida A&M
3048  KyeRon Lindsay-Martin     =  -2.68      157  |   -0.05 1743 |   -2.63 3211 |  -13.49 2752 |  UAB
3049  Ewan Steele               =  -2.68      129  |   -2.06 3127 |   -0.62 2326 |  -25.33 3151 |  Stonehill
3050  Tanner Vogel              =  -2.70      233  |   -0.28 1984 |   -2.43 3190 |  -24.49 3130 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Titas Sargiunas           =  -2.71      352  |   -0.82 2454 |   -1.89 3109 |  -12.59 2696 |  Lipscomb
3052  Alphonzo Billups III      =  -2.72      385  |   -0.79 2436 |   -1.92 3116 |   -4.52 2001 |  Longwood
3053  Victor Vanderstraeten     =  -2.73      411  |   -1.50 2925 |   -1.23 2809 |  -14.29 2802 |  NJIT
3054  Dramane Camara            =  -2.73      245  |   -0.86 2497 |   -1.88 3103 |  -20.01 3040 |  Norfolk St.
3055  Roderick Williams Jr      =  -2.73      144  |   -1.20 2768 |   -1.53 2979 |  -15.47 2858 |  South Alabama
3056  Aaron Davis               =  -2.74      178  |   -2.18 3151 |   -0.55 2245 |  -19.19 3008 |  Hampton
3057  Caleb Williams            =  -2.75      272  |   -0.83 2475 |   -1.92 3114 |  -20.07 3043 |  Jacksonville
3058  Augustine Ekwe            =  -2.75      377  |   -2.04 3121 |   -0.71 2398 |  -16.69 2924 |  Weber St.
3059  Khalil Williams           =  -2.76      298  |   -1.56 2951 |   -1.20 2788 |  -13.02 2727 |  Le Moyne
3060  Eddie Cooke III           =  -2.76      223  |   -3.11 3221 |   +0.35 1240 |  -17.12 2938 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Antonio Baker Jr.         =  -2.76       96  |   -0.71 2367 |   -2.05 3147 |  -37.42 3220 |  Florida A&M
3062  Langston Reynolds         =  -2.78      328  |   -1.09 2685 |   -1.68 3036 |  -13.57 2758 |  Northern Colo.
3063  Tyler Jones               =  -2.78      438  |   -2.85 3211 |   +0.07 1571 |  -10.69 2557 |  UAlbany
3064  Nigel Thomas              =  -2.78      130  |   -1.73 3033 |   -1.05 2675 |  -36.43 3217 |  Alcorn
3065  Tyler Weaver              =  -2.80      133  |   -1.68 3003 |   -1.12 2726 |  -16.55 2911 |  Utah Valley
3066  Max Ortega                =  -2.80      109  |   -1.75 3036 |   -1.05 2680 |  -25.23 3150 |  Loyola Maryland
3067  Armani Mighty             =  -2.80       95  |   -2.22 3161 |   -0.58 2280 |   -8.80 2409 |  Pittsburgh
3068  Roman Miller              =  -2.81      135  |   -1.03 2637 |   -1.78 3064 |  -29.68 3196 |  Stetson
3069  London Maiden             =  -2.82      216  |   -2.23 3162 |   -0.59 2299 |  -20.95 3066 |  Detroit Mercy
3070  Marcos Gonzales           =  -2.83      113  |   -0.86 2500 |   -1.96 3125 |  -25.00 3143 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Aris Rodriguez            =  -2.84      215  |   -1.46 2893 |   -1.38 2908 |  -15.61 2866 |  Utah Tech
3072  Jamie Phillips Jr.        =  -2.85      348  |   -0.02 1721 |   -2.83 3219 |  -18.38 2978 |  Jacksonville
3073  Tafara Gapare             =  -2.85      341  |   -2.19 3156 |   -0.66 2358 |  -19.49 3016 |  Coppin St.
3074  Joshua DeCady             =  -2.86      285  |   -1.27 2797 |   -1.59 3003 |  -12.74 2703 |  Hofstra
3075  Chris Fields Jr.          =  -2.90      422  |   -0.56 2234 |   -2.34 3180 |  -19.82 3032 |  Oakland
3076  Jayden Mott               =  -2.91      167  |   -1.96 3105 |   -0.94 2589 |  -19.67 3024 |  Central Conn. St.
3077  Devin Booker              =  -2.91      239  |   -1.24 2786 |   -1.67 3033 |  -12.62 2699 |  La Salle
3078  Rontavious Blackshear     =  -2.91      134  |   -1.57 2954 |   -1.34 2882 |  -20.33 3051 |  Niagara
3079  Jude Haigh                =  -2.92      149  |   -1.73 3031 |   -1.19 2782 |  -22.58 3101 |  Holy Cross
3080  Jah-Mel Bruce             =  -2.93      185  |   -1.28 2801 |   -1.65 3026 |  -20.30 3048 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Kendall Blue              =  -2.93      199  |   -0.50 2182 |   -2.43 3192 |   -7.00 2232 |  St. Thomas (MN)
3082  Mark Butler               =  -2.93      310  |   -1.28 2800 |   -1.65 3027 |  -20.35 3053 |  Rider
3083  Keenan Garner             =  -2.93      308  |   -0.56 2233 |   -2.37 3183 |  -12.82 2713 |  Central Mich.
3084  Willie Foster             =  -2.93      223  |   -1.56 2952 |   -1.37 2903 |  -16.08 2892 |  Northern Ky.
3085  Cortez Graham-Howard      =  -2.93      136  |   -1.44 2880 |   -1.49 2962 |  -28.84 3188 |  North Ala.
3086  Tayshaun Wells            =  -2.94      214  |   -1.60 2967 |   -1.34 2883 |  -21.33 3076 |  Gardner-Webb
3087  Josiah Dunham             =  -2.95      200  |   -1.62 2976 |   -1.33 2874 |  -18.84 2995 |  Southern Ind.
3088  Darrae Goodwin            =  -2.95      359  |   -1.66 2995 |   -1.29 2845 |  -20.06 3042 |  UIW
3089  Tristen Wilson            =  -2.95      371  |   -2.26 3164 |   -0.70 2390 |  -15.43 2854 |  Holy Cross
3090  Khayri Dunn               =  -2.95      210  |   -0.54 2212 |   -2.42 3187 |  -17.47 2948 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Tyler Spratt              =  -2.96      259  |   -1.59 2964 |   -1.37 2899 |  -20.52 3058 |  Detroit Mercy
3092  Zine Eddine Bedri         =  -2.96      156  |   -0.92 2550 |   -2.04 3140 |   -9.29 2452 |  San Jose St.
3093  Denver Anglin             =  -2.97      344  |   -0.82 2458 |   -2.15 3161 |   -9.95 2505 |  Merrimack
3094  Joel Cwik                 =  -2.97      198  |   -2.02 3116 |   -0.95 2592 |  -22.69 3102 |  Winthrop
3095  Jeremiah Kwarteng         =  -2.98      277  |   -1.84 3064 |   -1.14 2742 |  -17.16 2939 |  Morgan St.
3096  Jaden Ellis               =  -2.99      132  |   -1.49 2917 |   -1.50 2965 |  -18.66 2989 |  Army West Point
3097  Xavier Istomin-Monroe     =  -3.00      148  |   -0.99 2611 |   -2.00 3132 |  -28.66 3187 |  Detroit Mercy
3098  Jordan Skyers             =  -3.01      379  |   -1.36 2851 |   -1.65 3024 |  -17.58 2950 |  Norfolk St.
3099  Kaden Rickard             =  -3.02      141  |   -1.41 2868 |   -1.61 3009 |   -9.85 2497 |  Kennesaw St.
3100  Tory James Jr.            =  -3.02      220  |   -1.58 2960 |   -1.43 2943 |  -28.91 3190 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Ken Walker                =  -3.02      173  |   -1.09 2687 |   -1.93 3118 |  -18.17 2967 |  Saint Peter's
3102  Sebastien Emenalo         =  -3.02      217  |   -1.95 3100 |   -1.07 2692 |  -18.07 2964 |  Loyola Maryland
3103  Jacoi Hutchinson          =  -3.03      319  |   -1.76 3038 |   -1.27 2834 |  -11.30 2605 |  Troy
3104  Caden Hawkins             =  -3.03       95  |   -1.25 2790 |   -1.79 3069 |  -18.62 2987 |  Southern Ill.
3105  James Dyson-Merwe         =  -3.05       97  |   -1.29 2812 |   -1.76 3059 |  -23.04 3106 |  Evansville
3106  Chase Rawlins             =  -3.05      244  |   -2.15 3146 |   -0.90 2567 |   -5.38 2084 |  UC Davis
3107  Julien Smith              =  -3.05      121  |   -3.16 3222 |   +0.10 1515 |  -25.57 3155 |  Mount St. Mary's
3108  Makoi Mabor Makoi         =  -3.05      257  |   -1.89 3081 |   -1.17 2766 |  -16.06 2887 |  Mercer
3109  Tymias Williams           =  -3.06      370  |   -1.98 3107 |   -1.08 2699 |  -25.67 3157 |  Mississippi Val.
3110  Ryan Archey               =  -3.06      181  |   -1.27 2798 |   -1.79 3070 |  -23.47 3115 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Kehlin Farooq             =  -3.07      253  |   -0.61 2275 |   -2.45 3195 |  -23.89 3121 |  Texas Southern
3112  Noah Limol                =  -3.07      143  |   -1.87 3076 |   -1.20 2786 |  -24.07 3125 |  Mount St. Mary's
3113  Rob Diaz III              =  -3.08      303  |   -1.04 2646 |   -2.04 3143 |  -14.20 2797 |  North Dakota St.
3114  Jayme Mitchell Jr.        =  -3.08      153  |   -2.77 3205 |   -0.31 1969 |  -22.13 3094 |  Hampton
3115  Arman Madi                =  -3.08      120  |   -2.18 3153 |   -0.90 2566 |  -24.56 3133 |  Sacramento St.
3116  Christian Richardson      =  -3.09      183  |   -0.96 2596 |   -2.13 3160 |  -37.54 3221 |  Alcorn
3117  Kobe Edwards              =  -3.11      117  |   -1.02 2630 |   -2.09 3155 |  -18.07 2963 |  Col. of Charleston
3118  Bobby Gardner             =  -3.11      347  |   -2.08 3130 |   -1.03 2666 |  -25.01 3145 |  UMES
3119  Gabe Pickens              =  -3.12      121  |   -1.49 2913 |   -1.63 3013 |  -22.47 3099 |  New Mexico St.
3120  Daveyon Lydner            =  -3.12      158  |   -1.94 3096 |   -1.18 2773 |  -25.82 3162 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Tyrell Bowles             =  -3.15      272  |   -2.50 3186 |   -0.65 2353 |  -17.67 2954 |  LIU
3122  Devon Arlington           =  -3.16      262  |   -2.84 3208 |   -0.32 1990 |  -16.51 2908 |  Stonehill
3123  Trent Edwards             =  -3.17      357  |   -2.97 3215 |   -0.21 1872 |  -15.44 2855 |  Morgan St.
3124  Calvin Sirmans            =  -3.18      298  |   -1.31 2824 |   -1.87 3097 |  -31.23 3207 |  Alcorn
3125  John Kelly                =  -3.19      260  |   -2.63 3193 |   -0.55 2237 |  -18.91 3003 |  NJIT
3126  Devin Ceaser              =  -3.20      225  |   -2.69 3199 |   -0.51 2193 |  -16.94 2931 |  UMBC
3127  Nick Jones                =  -3.21      235  |   -1.27 2796 |   -1.93 3120 |  -19.02 3005 |  LSU New Orleans
3128  Shelton Henton            =  -3.22      184  |   -1.21 2771 |   -2.01 3134 |  -14.86 2830 |  Lafayette
3129  Lance Stone               =  -3.22      222  |   -1.58 2959 |   -1.64 3021 |  -22.23 3095 |  Detroit Mercy
3130  Armari Carraway           =  -3.23      139  |   -1.16 2744 |   -2.07 3149 |  -27.03 3178 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Khalil Farmer             =  -3.23      331  |   -1.36 2849 |   -1.87 3100 |  -19.93 3035 |  Rider
3132  Chase Dawson              =  -3.24      337  |   -0.75 2405 |   -2.49 3197 |  -14.06 2789 |  Morehead St.
3133  Alfred Worrell Jr.        =  -3.25      347  |   -1.69 3009 |   -1.56 2992 |  -15.45 2856 |  Morgan St.
3134  Zach Kraft                =  -3.25      258  |   -1.03 2636 |   -2.23 3171 |  -10.76 2565 |  North Dakota
3135  Aidan Richard             =  -3.29      374  |   -2.27 3167 |   -1.02 2658 |  -15.63 2867 |  Holy Cross
3136  Shaedon Simpson           =  -3.32      129  |   -2.11 3137 |   -1.21 2795 |  -23.91 3122 |  Saint Peter's
3137  Drey Carter               =  -3.32      242  |   -0.67 2332 |   -2.65 3212 |  -19.51 3018 |  North Ala.
3138  DeAndre Craig             =  -3.33      307  |   -0.54 2211 |   -2.79 3217 |  -10.34 2533 |  Purdue Fort Wayne
3139  Ralph Martino Jr.         =  -3.34      211  |   -1.44 2881 |   -1.90 3111 |  -28.85 3189 |  Florida A&M
3140  Victor Ezeh               =  -3.36      276  |   -2.73 3200 |   -0.63 2332 |  -25.76 3160 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Tajae Jones               =  -3.36      176  |   -2.63 3192 |   -0.73 2420 |  -30.11 3201 |  Wagner
3142  Clarence Massamba         =  -3.36      250  |   -1.96 3104 |   -1.40 2921 |   -5.43 2087 |  UC Davis
3143  Bahsil Laster             =  -3.37      362  |   -1.64 2987 |   -1.72 3048 |  -18.55 2984 |  Norfolk St.
3144  Pavle Stosic              =  -3.37      151  |   -0.74 2378 |   -2.63 3210 |  -23.54 3117 |  FDU
3145  Khalil Badru              =  -3.38      225  |   -0.49 2179 |   -2.89 3221 |  -14.29 2801 |  Vermont
3146  Jermaine Coleman          =  -3.39      132  |   -1.81 3053 |   -1.58 2998 |  -26.55 3168 |  Youngstown St.
3147  AJ Dent                   =  -3.39      386  |   -3.40 3228 |   +0.01 1653 |  -14.10 2790 |  Nicholls
3148  Royal Blue Smith          =  -3.39      139  |   -1.31 2823 |   -2.08 3154 |  -11.78 2648 |  Arkansas St.
3149  Danny Stephens            =  -3.40      239  |   -2.53 3187 |   -0.86 2533 |  -16.41 2905 |  Western Ill.
3150  Nathan Ojukwu             =  -3.40      140  |   -0.88 2512 |   -2.52 3201 |  -24.61 3135 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Teon Tindal               =  -3.42      158  |   -1.42 2874 |   -1.99 3129 |  -21.46 3082 |  South Carolina St.
3152  Andre Pasha               =  -3.43      298  |   -2.40 3181 |   -1.03 2667 |  -14.75 2821 |  Bryant
3153  Devin Davenport           =  -3.44      143  |   -1.80 3052 |   -1.63 3016 |  -33.63 3210 |  Eastern Ill.
3154  Ben Kalonji               =  -3.45      221  |   -2.62 3190 |   -0.83 2503 |  -21.90 3089 |  Chicago St.
3155  Michael Wilson Jr.        =  -3.47      401  |   -1.95 3101 |   -1.52 2971 |  -16.87 2928 |  Canisius
3156  Anthony Arrington, Jr.    =  -3.48      316  |   -1.36 2850 |   -2.12 3159 |  -18.34 2973 |  Mount St. Mary's
3157  Gideon Ekukwai            =  -3.49      190  |   -1.33 2835 |   -2.16 3163 |  -15.15 2841 |  Delaware St.
3158  Grant Whitaker            =  -3.49      151  |   -1.07 2670 |   -2.42 3188 |  -25.01 3144 |  Bellarmine
3159  Jacen Holloway            =  -3.51      332  |   -2.75 3201 |   -0.76 2437 |   -9.76 2488 |  Army West Point
3160  Jalen Brown               =  -3.52      200  |   -2.26 3165 |   -1.26 2828 |  -21.85 3088 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Marko Markovic            =  -3.55      114  |   -2.42 3182 |   -1.13 2735 |  -29.55 3194 |  East Texas A&M
3162  Godswill Erheriene        =  -3.55      353  |   -1.70 3016 |   -1.85 3095 |  -20.15 3046 |  UIW
3163  James Jones               =  -3.56      229  |   -2.91 3213 |   -0.65 2350 |  -18.35 2976 |  Central Conn. St.
3164  Rayvon Griffith           =  -3.56      219  |   +0.19 1485 |   -3.76 3232 |  -21.10 3070 |  Cleveland St.
3165  Tayvion Tangiora          =  -3.57      140  |   -2.33 3176 |   -1.24 2811 |  -24.23 3126 |  Morehead St.
3166  Geoff Sprouse             =  -3.58      348  |   -2.68 3197 |   -0.90 2572 |  -17.93 2959 |  Mercyhurst
3167  Daniel Dormu              =  -3.59      251  |   -1.15 2733 |   -2.45 3193 |  -27.62 3181 |  Southern U.
3168  Everett Barnes            =  -3.64      178  |   -2.76 3203 |   -0.89 2556 |  -23.31 3110 |  Loyola Maryland
3169  Braylhan Thomas           =  -3.65      184  |   -2.03 3118 |   -1.61 3010 |  -35.38 3216 |  Alcorn
3170  Ries Naugle               =  -3.65      364  |   -2.07 3128 |   -1.58 3002 |  -13.51 2755 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Mike James                =  -3.66      259  |   -1.70 3014 |   -1.96 3124 |  -26.59 3169 |  Alabama St.
3172  Jahmari Hamilton-Brown    =  -3.66      157  |   -2.15 3147 |   -1.51 2966 |  -45.94 3230 |  Ark.-Pine Bluff
3173  Elijah Elliott            =  -3.66      244  |   -1.83 3058 |   -1.83 3086 |  -15.83 2875 |  North Florida
3174  Braylon Johnson           =  -3.67      195  |   -1.31 2828 |   -2.35 3181 |  -41.43 3228 |  Ark.-Pine Bluff
3175  Kahlil Singleton          =  -3.70      327  |   -1.91 3089 |   -1.79 3072 |  -17.24 2940 |  LSU New Orleans
3176  Malek Robinson            =  -3.71      297  |   -2.18 3150 |   -1.53 2978 |  -19.45 3015 |  Chicago St.
3177  Mario Tatum, Jr.          =  -3.72      369  |   -1.85 3067 |   -1.87 3098 |  -16.36 2902 |  NJIT
3178  Davius Loury              =  -3.73      156  |   -2.64 3194 |   -1.09 2703 |  -29.48 3193 |  Chicago St.
3179  Juaquin Dixon             =  -3.74      173  |   -2.63 3191 |   -1.11 2720 |  -25.71 3159 |  West Ga.
3180  Nate Fouts                =  -3.74      305  |   -2.01 3112 |   -1.73 3049 |  -20.33 3050 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Jackson Skipper           =  -3.74      181  |   -1.79 3049 |   -1.95 3123 |  -25.22 3149 |  Gardner-Webb
3182  Trenton Ruth              =  -3.74      262  |   -2.55 3188 |   -1.19 2781 |  -18.90 3000 |  Stonehill
3183  Kean Webb                 =  -3.75      224  |   -2.31 3173 |   -1.43 2941 |  -22.01 3091 |  UAlbany
3184  Flash Burton              =  -3.78      295  |   -2.29 3169 |   -1.48 2959 |  -17.51 2949 |  UMBC
3185  Chandler Davis            =  -3.78      200  |   -2.36 3179 |   -1.42 2928 |  -29.80 3198 |  Florida A&M
3186  Nikk Williams             =  -3.79      215  |   -2.93 3214 |   -0.86 2528 |  -31.91 3209 |  Jackson St.
3187  LeBron Thomas             =  -3.81      113  |   -1.93 3094 |   -1.88 3104 |  -26.95 3177 |  Green Bay
3188  Deondrea Lindsey          =  -3.81      202  |   -2.75 3202 |   -1.06 2683 |  -15.42 2853 |  Tennessee St.
3189  Jesse Mcintosh            =  -3.81      177  |   -0.68 2334 |   -3.14 3229 |  -22.46 3098 |  William & Mary
3190  JR Bartelus               =  -3.83      189  |   -2.84 3209 |   -0.99 2630 |  -21.81 3087 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Luke Mayberry             =  -3.86      141  |   -2.76 3204 |   -1.10 2716 |  -25.06 3147 |  Navy
3192  Carter Berg-McLean        =  -3.87      305  |   -2.13 3144 |   -1.74 3054 |  -16.64 2917 |  Loyola Maryland
3193  Kaden Stuckey             =  -3.91      153  |   -1.71 3023 |   -2.20 3167 |  -29.69 3197 |  Le Moyne
3194  Chas Lewless              =  -3.92      330  |   -1.89 3082 |   -2.03 3138 |  -18.86 2998 |  West Ga.
3195  Juok Riak                 =  -3.93      148  |   -1.26 2794 |   -2.67 3214 |  -29.65 3195 |  Southern Utah
3196  Rex Stirling              =  -3.98      128  |   -1.98 3108 |   -2.00 3131 |  -36.66 3218 |  Jacksonville
3197  Darrion Sutton            =  -3.99      208  |   -1.32 2831 |   -2.66 3213 |  -25.41 3152 |  Southeast Mo. St.
3198  Karris Bilal              =  -4.00      396  |   -2.81 3206 |   -1.18 2776 |  -21.90 3090 |  Texas Southern
3199  Nicholas McLean           =  -4.02      181  |   -1.40 2866 |   -2.61 3208 |  -21.37 3078 |  Queens (NC)
3200  Vince Buzelis             =  -4.02      330  |   -1.82 3055 |   -2.20 3168 |  -11.06 2590 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Josh Pratt                =  -4.05      261  |   -2.01 3115 |   -2.04 3141 |   -6.28 2167 |  Columbia
3202  Jahseem Felton            =  -4.05      136  |   -1.89 3080 |   -2.17 3164 |  -40.89 3226 |  Alcorn
3203  Alvin Cole                =  -4.06      254  |   -3.02 3219 |   -1.04 2670 |  -30.22 3202 |  UMES
3204  MACALEAB.RICH             =  -4.07      140  |   -2.26 3166 |   -1.80 3078 |  -46.51 3232 |  Ark.-Pine Bluff
3205  Jordan Lowery             =  -4.07      192  |   -2.08 3129 |   -2.00 3130 |  -24.94 3141 |  Cleveland St.
3206  Deraje Agbaosi            =  -4.10      326  |   -2.87 3212 |   -1.23 2806 |  -20.11 3044 |  Mercyhurst
3207  Jai’chaunn Hayes          =  -4.13      297  |   -2.01 3114 |   -2.12 3158 |  -39.92 3224 |  Ark.-Pine Bluff
3208  Trey Thomas               =  -4.17      324  |   -2.37 3180 |   -1.80 3076 |  -31.03 3206 |  Alcorn
3209  Ben Pearce                =  -4.24      324  |   -2.49 3185 |   -1.75 3058 |  -13.57 2760 |  Manhattan
3210  Drew McKenna              =  -4.28      237  |   -3.29 3224 |   -0.99 2633 |  -17.63 2952 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Gabriel Martinez          =  -4.29      300  |   -1.82 3057 |   -2.47 3196 |  -30.73 3204 |  Mississippi Val.
3212  Bryce Baker               =  -4.32      359  |   -1.12 2710 |   -3.20 3230 |  -22.10 3093 |  Rider
3213  Jaden Miller              =  -4.35      183  |   -0.83 2467 |   -3.52 3231 |  -33.72 3211 |  Eastern Ill.
3214  CJ Smith                  =  -4.37      283  |   -1.78 3042 |   -2.58 3207 |  -39.66 3223 |  Ark.-Pine Bluff
3215  Micah Bell                =  -4.47      209  |   -2.42 3183 |   -2.05 3145 |  -31.35 3208 |  Prairie View
3216  Dayjaun Anderson          =  -4.51      431  |   -1.64 2990 |   -2.87 3220 |  -20.41 3056 |  ULM
3217  Dorian McMillian          =  -4.51      371  |   -3.21 3223 |   -1.31 2857 |  -26.78 3175 |  Jackson St.
3218  Patrick O'Brien           =  -4.54      194  |   -3.74 3232 |   -0.81 2481 |  -25.98 3164 |  Bucknell
3219  Brandon Weston            =  -4.61      243  |   -1.79 3046 |   -2.82 3218 |  -19.78 3031 |  Southern Miss.
3220  Treven Raymon             =  -4.67      196  |   -2.13 3143 |   -2.54 3204 |  -22.94 3104 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Josh Powell               =  -4.68      194  |   -2.34 3177 |   -2.34 3179 |  -40.05 3225 |  Alcorn
3222  Killian Gribben           =  -4.79      186  |   -2.97 3216 |   -1.83 3085 |  -26.68 3171 |  Maine
3223  Markus Blackwell          =  -4.87      111  |   -3.31 3225 |   -1.56 2991 |  -45.96 3231 |  Eastern Ill.
3224  Daisean Williford         =  -4.97      334  |   -2.06 3126 |   -2.91 3222 |  -27.59 3180 |  Florida A&M
3225  Marqueas Bell             =  -4.99      241  |   -2.03 3119 |   -2.95 3227 |  -24.57 3134 |  Southeast Mo. St.
3226  Clinton Efinda            =  -5.00      395  |   -2.06 3125 |   -2.95 3226 |  -19.65 3023 |  Canisius
3227  Jaden Kempson             =  -5.09      343  |   -3.72 3231 |   -1.37 2904 |  -27.66 3182 |  Florida A&M
3228  Preist Ryan               =  -5.11      388  |   -3.07 3220 |   -2.05 3144 |  -20.13 3045 |  Canisius
3229  Jalen Tatum               =  -5.21      405  |   -3.33 3226 |   -1.87 3102 |  -37.99 3222 |  Ark.-Pine Bluff
3230  Kalli Johnson             =  -5.37      243  |   -2.34 3178 |   -3.02 3228 |  -43.87 3229 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Ma'Kye Taylor             =  -5.65      288  |   -2.99 3217 |   -2.67 3215 |  -37.34 3219 |  Alcorn
3232  Saadiq Moore              =  -6.57      277  |   -4.06 3233 |   -2.52 3200 |  -35.37 3215 |  UMES
3233  Creed Williamson          =  -7.37      323  |   -3.60 3229 |   -3.77 3233 |  -47.96 3233 |  Ark.-Pine Bluff
```
