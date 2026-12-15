# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-14. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 14 Monday, 1857 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 82+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 69.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.63      349  |   +3.02   39 |   +3.61    5 |  +31.32   14 |  Vanderbilt
   2  Motiejus Krivas           =  +6.42      328  |   +4.00    7 |   +2.42   53 |  +24.02   78 |  Arizona
   3  Quentin Coleman           =  +6.29      302  |   +4.75    2 |   +1.55  277 |  +31.29   16 |  Illinois
   4  Quinn Ellis               =  +6.26      409  |   +3.33   24 |   +2.93   20 |  +21.51  137 |  St. John's (NY)
   5  Dedan Thomas Jr.          =  +5.82      365  |   +3.36   21 |   +2.46   50 |  +23.63   87 |  Houston
   6  Austin Goosby             =  +5.78      312  |   +2.06  199 |   +3.71    4 |  +28.81   29 |  Texas
   7  Pryce Sandfort            =  +5.67      355  |   +4.45    3 |   +1.21  447 |  +21.51  138 |  Nebraska
   8  Dallin Hall               =  +5.66      365  |   +4.14    6 |   +1.53  287 |  +28.89   27 |  Utah St.
   9  Mason Falslev             =  +5.59      353  |   +4.15    5 |   +1.44  334 |  +29.31   25 |  Utah St.
  10  Andrej Stojakovic         =  +5.57      304  |   +4.98    1 |   +0.59  965 |  +30.64   19 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Brady Koehler             =  +5.46      379  |   +4.22    4 |   +1.24  436 |  +17.68  256 |  Notre Dame
  12  Caleb Holt                =  +5.36      362  |   +3.36   20 |   +2.01  117 |  +20.13  176 |  Arizona
  13  Tounde Yessoufou          =  +5.35      312  |   +1.83  277 |   +3.52    6 |  +23.69   84 |  St. John's (NY)
  14  Donovan Dent              =  +5.20      386  |   +2.35  123 |   +2.86   22 |  +22.14  117 |  LSU
  15  Tomislav Ivisic           =  +5.18      266  |   +3.67   11 |   +1.52  289 |  +33.16    9 |  Illinois
  16  Jaeden Mustaf             =  +5.11      317  |   +2.39  120 |   +2.72   29 |  +25.70   51 |  Indiana
  17  Sebastian Williams-Adams  =  +5.06      266  |   +2.84   50 |   +2.22   80 |  +32.52   10 |  Vanderbilt
  18  Zavier Zens               =  +5.04      264  |   +3.46   18 |   +1.59  261 |  +31.08   17 |  Illinois
  19  Cayden Boozer             =  +4.99      233  |   +1.91  243 |   +3.08   15 |  +23.38   91 |  Duke
  20  Peter Bandelj             =  +4.96      262  |   +1.84  271 |   +3.12   14 |  +21.08  151 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Brayden Shorter           =  +4.92      271  |   +2.34  124 |   +2.57   41 |  +28.32   31 |  Murray St.
  22  Urban Klavzar             =  +4.91      261  |   +2.97   41 |   +1.94  127 |  +21.56  134 |  Florida
  23  Johann Grünloh            =  +4.90      355  |   +1.77  297 |   +3.13   13 |  +23.61   88 |  Virginia
  24  Darren Harris             =  +4.85      326  |   +3.77   10 |   +1.08  546 |  +24.73   64 |  Indiana
  25  Ethan Brown               =  +4.82      319  |   +3.02   38 |   +1.80  169 |  +29.35   24 |  Illinois
  26  Michael Ruzic             =  +4.77      260  |   +2.54   97 |   +2.23   76 |  +27.24   36 |  LSU
  27  Tre Singleton             =  +4.76      318  |   +1.43  429 |   +3.33   10 |  +22.28  116 |  Iowa St.
  28  Simon Majok               =  +4.76      180  |   +1.60  360 |   +3.16   12 |  +26.85   39 |  Nevada
  29  Dovydas Butka             =  +4.73      329  |   +2.44  114 |   +2.29   70 |  +16.75  295 |  Boise St.
  30  Royce Parham              =  +4.72      335  |   +2.70   68 |   +2.02  115 |  +21.56  133 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Shelton Henderson         =  +4.71      369  |   +0.88  806 |   +3.84    2 |  +22.68  104 |  Miami (FL)
  32  Joseph Tugler             =  +4.71      312  |   +2.88   45 |   +1.83  157 |  +22.12  119 |  Houston
  33  Jeremy Dent-Smith         =  +4.69      337  |   +3.80    9 |   +0.88  680 |  +14.00  434 |  Saint Mary's (CA)
  34  Ace Glass III             =  +4.68      266  |   +2.44  113 |   +2.23   77 |  +31.61   12 |  Vanderbilt
  35  Brandon Williams          =  +4.62      188  |   +2.74   64 |   +1.88  138 |  +33.78    6 |  UCLA
  36  Tre White                 =  +4.61      328  |   +2.27  142 |   +2.34   64 |  +18.58  232 |  Kansas
  37  Tamin Lipsey              =  +4.59      327  |   +0.11 1568 |   +4.49    1 |  +22.54  110 |  Iowa St.
  38  Tyran Stokes              =  +4.58      257  |   +2.02  216 |   +2.56   42 |  +20.94  154 |  Kansas
  39  Thijs De Ridder           =  +4.56      323  |   +2.74   65 |   +1.82  161 |  +24.35   71 |  Virginia
  40  Asim Djulovic             =  +4.52      307  |   +3.58   15 |   +0.94  645 |  +15.26  366 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Lincoln Williams          =  +4.46      179  |   +3.34   23 |   +1.11  514 |  +33.72    7 |  Illinois
  42  Ryan Prather Jr.          =  +4.45      325  |   +2.12  178 |   +2.33   66 |  +22.03  121 |  Iowa St.
  43  Jaylen Petty              =  +4.44      311  |   +2.56   94 |   +1.88  137 |  +22.36  114 |  UCLA
  44  J.P. Estrella             =  +4.42      337  |   +3.54   16 |   +0.87  688 |  +11.87  567 |  Michigan
  45  David Punch               =  +4.38      318  |   +2.74   63 |   +1.64  237 |  +24.51   67 |  Texas
  46  Narcisse Ngoy             =  +4.37      159  |   +0.91  788 |   +3.46    8 |  +31.29   15 |  Auburn
  47  Adrien Stevens            =  +4.37      305  |   +2.58   88 |   +1.79  172 |  +21.54  135 |  Marquette
  48  Eric Dailey Jr.           =  +4.36      309  |   +1.91  250 |   +2.45   51 |  +22.64  105 |  UCLA
  49  Brent Bland               =  +4.36      184  |   +2.56   93 |   +1.79  170 |  +30.95   18 |  Miami (FL)
  50  Jeremy Fears Jr.          =  +4.35      321  |   +1.82  281 |   +2.53   45 |  +18.36  236 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Amari Allen               =  +4.35      348  |   +2.70   69 |   +1.65  231 |   +9.49  733 |  Alabama
  52  Jason Rivera-Torres       =  +4.33      251  |   +1.43  434 |   +2.90   21 |  +21.80  128 |  High Point
  53  Adam Clark                =  +4.32      324  |   +2.22  152 |   +2.11   97 |  +21.22  148 |  Ole Miss
  54  JJ Andrews                =  +4.32      213  |   +2.40  119 |   +1.93  129 |  +24.83   63 |  Arkansas
  55  Caleb Gaskins             =  +4.31      247  |   +1.54  378 |   +2.77   28 |  +30.07   21 |  Miami (FL)
  56  Alijah Arenas             =  +4.29      400  |   +2.13  174 |   +2.16   87 |  +16.38  308 |  Southern California
  57  Stefan Vaaks              =  +4.28      284  |   +3.23   29 |   +1.05  565 |  +28.99   26 |  Illinois
  58  Sam Lewis                 =  +4.26      332  |   +1.92  242 |   +2.35   62 |  +23.26   94 |  Virginia
  59  Sananda Fru               =  +4.25      273  |   +0.74  916 |   +3.50    7 |  +23.63   86 |  Marquette
  60  Cale Jacobsen             =  +4.23      303  |   +1.22  557 |   +3.01   17 |  +19.34  201 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jacob Walker              =  +4.23      310  |   +2.72   66 |   +1.51  293 |  +18.97  219 |  Oklahoma St.
  62  Matas Vokietaitis         =  +4.22      294  |   +1.56  370 |   +2.66   34 |  +25.95   47 |  Texas
  63  Toni Bryant               =  +4.21      289  |   +1.99  220 |   +2.23   79 |  +23.16   95 |  Missouri
  64  Cruz Davis                =  +4.20      344  |   +0.75  908 |   +3.45    9 |  +19.67  188 |  Texas Tech
  65  Ben Hammond               =  +4.20      331  |   +2.42  115 |   +1.77  173 |  +19.00  216 |  Virginia Tech
  66  Luka Bogavac              =  +4.19      170  |   +2.48  106 |   +1.72  200 |  +26.20   43 |  Oklahoma St.
  67  Martin Somerville         =  +4.17      218  |   +2.60   85 |   +1.57  265 |  +25.60   52 |  West Virginia
  68  Amadou Seini              =  +4.15      152  |   +1.52  388 |   +2.62   35 |  +31.52   13 |  West Virginia
  69  Adonis Ratliff            =  +4.13      226  |   +2.48  105 |   +1.65  230 |  +23.85   82 |  Southern California
  70  Isaac Asuma               =  +4.12      324  |   +2.08  190 |   +2.04  111 |  +14.72  395 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Layden Blocker            =  +4.12      310  |   +1.35  485 |   +2.77   27 |  +18.06  243 |  DePaul
  72  Josh Clark                =  +4.12      165  |   +2.64   78 |   +1.47  309 |  +29.75   22 |  Marquette
  73  Kael Combs                =  +4.10      203  |   +2.64   79 |   +1.46  323 |  +22.87   99 |  Iowa
  74  Ben Henshall              =  +4.09      243  |   +2.08  195 |   +2.01  116 |  +24.14   75 |  Ole Miss
  75  Jermaine O'Neal Jr.       =  +4.08      143  |   +2.34  125 |   +1.73  188 |  +35.79    4 |  SMU
  76  Tae Simmons               =  +4.05      224  |   +3.30   26 |   +0.75  799 |  +20.86  156 |  San Diego St.
  77  Moustapha Thiam           =  +4.04      229  |   +2.61   84 |   +1.43  346 |  +15.19  375 |  Michigan
  78  Kevair Kennedy            =  +4.02      360  |   +2.87   48 |   +1.16  494 |  +17.20  275 |  Wake Forest
  79  Thomas Haugh              =  +3.98      350  |   +3.16   31 |   +0.83  733 |  +14.79  390 |  Florida
  80  Elijah Perryman           =  +3.98      192  |   +2.62   83 |   +1.36  379 |  +26.14   45 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Chandler Bing             =  +3.97      280  |   +2.90   44 |   +1.07  560 |  +28.86   28 |  Vanderbilt
  82  Jordan Scott              =  +3.96      266  |   +1.67  332 |   +2.29   71 |  +17.57  263 |  Michigan St.
  83  Paul Djobet               =  +3.95      353  |   +2.29  137 |   +1.66  223 |  +20.45  168 |  Texas St.
  84  Blake Barkley             =  +3.95      233  |   +2.19  158 |   +1.76  178 |  +19.91  181 |  Grand Canyon
  85  Braden Huff               =  +3.93      314  |   +2.18  161 |   +1.74  182 |  +12.83  504 |  Gonzaga
  86  Ivan Kharchenkov          =  +3.92      351  |   +2.44  112 |   +1.48  307 |  +16.22  321 |  Arizona
  87  Trevin Jirak              =  +3.91      198  |   +3.07   36 |   +0.84  721 |  +24.29   72 |  Iowa
  88  Santiago Trouet           =  +3.90      210  |   +1.54  379 |   +2.36   61 |  +26.15   44 |  Ole Miss
  89  Miles Sadler              =  +3.89      296  |   +2.77   57 |   +1.11  515 |  +20.13  175 |  West Virginia
  90  Chase Foster              =  +3.86      311  |   +2.57   90 |   +1.29  419 |  +16.07  330 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Thomas Dowd               =  +3.86      250  |   +0.58 1077 |   +3.28   11 |  +21.46  139 |  Auburn
  92  Braylon Mullins           =  +3.83      274  |   +2.66   74 |   +1.17  481 |  +16.96  288 |  UConn
  93  Lucas Morillo             =  +3.83       88  |   +2.21  154 |   +1.62  245 |  +48.25    1 |  Illinois
  94  Nojus Indrusaitis         =  +3.83      294  |   +3.08   35 |   +0.74  804 |  +14.45  409 |  California
  95  Jalen Shelley             =  +3.82      280  |   +2.77   58 |   +1.05  569 |  +19.59  194 |  Texas A&M
  96  Mihailo Petrovic          =  +3.80      213  |   +1.01  681 |   +2.79   25 |  +18.23  239 |  Seton Hall
  97  Tyler Tejada              =  +3.80      284  |   +2.41  117 |   +1.39  360 |  +20.44  170 |  Cincinnati
  98  Isaiah Johnson            =  +3.80      324  |   +1.85  268 |   +1.94  125 |  +21.65  131 |  Texas
  99  Abdi Bashir Jr.           =  +3.79      266  |   +2.68   72 |   +1.12  513 |  +25.03   60 |  LSU
 100  Bryce Lindsay             =  +3.79      286  |   +2.87   47 |   +0.92  651 |  +22.38  113 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Kashie Natt               =  +3.79      311  |   +2.58   89 |   +1.21  454 |  +17.74  253 |  Oklahoma St.
 102  Leroy Blyden Jr.          =  +3.78      320  |   +1.19  579 |   +2.59   38 |  +17.59  261 |  Kansas
 103  Mason Williams            =  +3.78      241  |   +1.93  234 |   +1.84  152 |  +18.61  230 |  Seattle U
 104  Jake Hall                 =  +3.77      293  |   +1.91  246 |   +1.86  146 |  +14.09  424 |  New Mexico
 105  Sadiq White Jr.           =  +3.76      248  |   +1.90  252 |   +1.86  145 |  +18.67  229 |  Syracuse
 106  Jalil Bethea              =  +3.76      206  |   +2.05  206 |   +1.71  202 |  +19.65  189 |  Pittsburgh
 107  Robert Wright III         =  +3.76      225  |   +3.16   30 |   +0.59  956 |  +20.82  160 |  BYU
 108  Patrick Ngongba           =  +3.75      275  |   +1.56  372 |   +2.20   85 |  +18.02  244 |  Duke
 109  John Mobley Jr.           =  +3.75      355  |   +2.81   53 |   +0.94  639 |  +11.25  615 |  Ohio St.
 110  Zak Smrekar               =  +3.72      367  |   +2.37  122 |   +1.35  387 |  +15.40  357 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jackson Shelstad          =  +3.71      359  |   +1.58  367 |   +2.14   94 |   +9.90  710 |  Louisville
 112  Robert Fields             =  +3.70      292  |   +2.30  133 |   +1.40  356 |  +21.54  136 |  Texas St.
 113  Keanu Dawes               =  +3.70      234  |   +1.97  224 |   +1.73  191 |  +20.84  158 |  Kansas
 114  Chance Gladden            =  +3.69      271  |   +3.99    8 |   -0.29 1990 |  +17.04  282 |  San Diego St.
 115  Leon Bond III             =  +3.69      175  |   +1.21  563 |   +2.48   49 |  +25.23   57 |  Iowa St.
 116  Adam Olsen                =  +3.68      233  |   +1.75  305 |   +1.93  128 |  +21.38  142 |  Auburn
 117  Brandon Benjamin          =  +3.67      238  |   +1.62  351 |   +2.05  110 |  +21.23  147 |  Boston College
 118  Joe Philon III            =  +3.66      222  |   +2.45  111 |   +1.21  448 |  +25.71   50 |  UCLA
 119  Cooper Koch               =  +3.65      276  |   +2.28  138 |   +1.37  376 |  +18.79  226 |  Iowa
 120  Jayden Ross               =  +3.64      289  |   +1.83  278 |   +1.82  164 |  +16.64  301 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Vincent Iwuchukwu         =  +3.63      272  |   +3.50   17 |   +0.13 1495 |  +17.66  258 |  Georgetown
 122  Daniel Freitag            =  +3.63      322  |   +3.24   28 |   +0.39 1179 |  +19.13  210 |  Oregon St.
 123  Collin Chandler           =  +3.62      268  |   +3.60   13 |   +0.01 1622 |  +19.34  202 |  BYU
 124  Damarion Dennis           =  +3.61      204  |   +0.95  743 |   +2.67   33 |  +24.83   62 |  Texas Tech
 125  Coen Carr                 =  +3.61      237  |   +1.72  314 |   +1.89  133 |  +19.65  191 |  Michigan St.
 126  Leonardo Marangon         =  +3.61      190  |   +1.31  505 |   +2.30   69 |  +18.97  217 |  Providence
 127  Semaj Stampley            =  +3.60      210  |   +3.58   14 |   +0.02 1619 |  +16.33  312 |  South Dakota St.
 128  Davi Remagen              =  +3.58      287  |   +2.25  145 |   +1.33  399 |  +11.12  626 |  UT Martin
 129  Nikola Kusturica          =  +3.58      320  |   +1.71  320 |   +1.87  141 |  +19.84  183 |  UCLA
 130  Trey Kaufman-Renn         =  +3.57      289  |   +0.96  733 |   +2.61   37 |  +18.11  241 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Hampton Sanders           =  +3.57      244  |   +2.75   62 |   +0.82  738 |  +15.78  340 |  Columbia
 132  Sam Alexis                =  +3.55      201  |   +2.63   80 |   +0.92  653 |  +25.23   58 |  Indiana
 133  Juke Harris               =  +3.53      279  |   +1.18  581 |   +2.34   63 |  +12.77  510 |  Tennessee
 134  Nikos Chitikoudis         =  +3.51      192  |   +0.95  736 |   +2.56   43 |  +22.04  120 |  Xavier
 135  Kur Teng                  =  +3.51      172  |   +2.64   77 |   +0.86  696 |  +24.11   77 |  Michigan St.
 136  Berke Buyuktuncel         =  +3.50      272  |   +2.50  102 |   +0.99  605 |  +27.10   37 |  Vanderbilt
 137  Tim Ibukunoluwa           =  +3.50      438  |   +2.66   75 |   +0.84  725 |  +10.33  682 |  Siena
 138  JJ Mandaquit              =  +3.49      353  |   +1.83  276 |   +1.66  222 |  +16.20  322 |  Arizona
 139  Gavin Hightower           =  +3.49      225  |   -0.33 2016 |   +3.82    3 |  +18.49  234 |  Providence
 140  BJ Davis                  =  +3.49      336  |   +1.13  607 |   +2.36   60 |  +10.18  692 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jacob Cofie               =  +3.48      262  |   +0.66  998 |   +2.82   24 |  +19.11  211 |  Southern California
 142  Rodney Rice               =  +3.48      379  |   +1.75  306 |   +1.73  190 |  +15.97  334 |  Southern California
 143  Xavion Staton             =  +3.47      288  |   +3.11   32 |   +0.36 1217 |  +21.26  146 |  Oregon St.
 144  Quentin Jones             =  +3.47      355  |   +2.62   82 |   +0.84  718 |  +12.63  521 |  Saint Louis
 145  Baba Oladotun             =  +3.46      192  |   +1.37  464 |   +2.09  103 |  +14.78  391 |  Maryland
 146  Damarius Owens            =  +3.45      183  |   +1.30  511 |   +2.15   91 |  +26.39   41 |  Marquette
 147  Preston Edmead            =  +3.45      327  |   +3.66   12 |   -0.21 1901 |  +18.84  225 |  NC State
 148  Kingston Tosi             =  +3.44      294  |   +2.32  130 |   +1.13  505 |  +25.97   46 |  Utah St.
 149  Jayden Leverett           =  +3.44      101  |   +1.46  417 |   +1.98  123 |  +39.05    2 |  Vanderbilt
 150  Mercy Miller              =  +3.44      337  |   +2.67   73 |   +0.76  789 |  +20.09  177 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Omari Witherspoon         =  +3.43      268  |   +0.48 1181 |   +2.94   18 |  +22.81  101 |  George Washington
 152  Tyshawn Archie            =  +3.43      137  |   +1.25  534 |   +2.18   86 |  +34.15    5 |  Texas A&M
 153  Sonny Wilson              =  +3.42      397  |   +3.10   34 |   +0.32 1279 |  +12.78  508 |  South Fla.
 154  Kellen Pickett            =  +3.42      283  |   +2.30  134 |   +1.12  510 |  +14.66  398 |  Wright St.
 155  Jamichael Stillwell       =  +3.42      213  |   +1.11  622 |   +2.31   68 |  +20.26  174 |  Texas Tech
 156  Dame Sarr                 =  +3.41      274  |   +1.31  506 |   +2.11   98 |  +17.40  268 |  Duke
 157  Flory Bidunga             =  +3.41      310  |   +2.76   61 |   +0.66  902 |   +9.83  718 |  Louisville
 158  Alex Condon               =  +3.41      313  |   +1.96  228 |   +1.45  326 |  +14.89  387 |  Florida
 159  Baye Ndongo               =  +3.40      326  |   +1.76  302 |   +1.64  235 |  +14.34  416 |  Pittsburgh
 160  Seth Trimble              =  +3.40      246  |   +1.93  235 |   +1.47  316 |  +11.21  619 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Javan Buchanan            =  +3.40      203  |   +1.66  340 |   +1.74  184 |  +23.53   89 |  West Virginia
 162  Will Hornseth             =  +3.38      288  |   +2.49  104 |   +0.90  668 |  +27.65   33 |  Utah St.
 163  Damon Wilkinson           =  +3.38      194  |   +1.64  344 |   +1.74  183 |  +22.49  111 |  Nebraska
 164  Braedan Lue               =  +3.37      165  |   +1.43  427 |   +1.94  126 |  +18.36  235 |  Tennessee
 165  Rodney Brown Jr.          =  +3.37      198  |   +0.93  768 |   +2.44   52 |  +17.96  245 |  Seton Hall
 166  David Iweze               =  +3.36      114  |   +2.18  163 |   +1.18  472 |  +32.19   11 |  Cincinnati
 167  Seydou Traore             =  +3.34      204  |   +2.19  159 |   +1.15  496 |  +22.59  108 |  West Virginia
 168  Armelo Boone              =  +3.33      255  |   +0.74  913 |   +2.59   40 |   +8.28  833 |  Western Ky.
 169  Lovro Urbiha              =  +3.33      276  |   +1.88  258 |   +1.45  330 |  +21.59  132 |  George Washington
 170  Miles Heide               =  +3.32      198  |   +1.11  621 |   +2.20   84 |  +21.74  130 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Brandon Bass Jr.          =  +3.31      196  |   +2.54   98 |   +0.77  778 |  +21.16  149 |  Florida St.
 172  Jonathan Powell           =  +3.30      393  |   +1.21  564 |   +2.09  101 |  +13.15  483 |  Pittsburgh
 173  Keyshawn Hall             =  +3.29      384  |   +2.47  107 |   +0.82  739 |  +17.62  260 |  St. John's (NY)
 174  Brooks Bahr               =  +3.29      171  |   +1.66  337 |   +1.63  242 |  +21.08  150 |  BYU
 175  Ahmad Nowell              =  +3.28      213  |   +2.81   55 |   +0.47 1092 |  +17.78  252 |  VCU
 176  Mo Dioubate               =  +3.25      270  |   +1.86  267 |   +1.40  359 |  +21.37  143 |  LSU
 177  Solomon Callaghan         =  +3.25      302  |   +2.08  194 |   +1.18  476 |  +25.55   53 |  Utah St.
 178  Chauncey Wiggins          =  +3.23      154  |   +2.30  136 |   +0.93  648 |  +16.42  305 |  Gonzaga
 179  Corey Hadnot II           =  +3.23      209  |   +1.37  465 |   +1.86  148 |  +23.99   80 |  Houston
 180  Jackson McAndrew          =  +3.22      227  |   +2.76   59 |   +0.45 1112 |  +14.00  433 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Jaylen Crocker-Johnson    =  +3.22      309  |   +2.95   42 |   +0.27 1333 |  +12.20  548 |  Minnesota
 182  Abass Bodija              =  +3.22      262  |   +0.84  841 |   +2.38   56 |  +13.87  446 |  Fordham
 183  Andrija Jelavic           =  +3.22      264  |   +1.87  261 |   +1.34  392 |  +13.11  485 |  Ohio St.
 184  William Berg              =  +3.21      270  |   +1.82  279 |   +1.39  362 |  +14.97  384 |  Wichita St.
 185  MJ Collins                =  +3.20      298  |   +1.68  331 |   +1.52  288 |  +18.67  228 |  Cincinnati
 186  Trent Pierce              =  +3.18      270  |   +1.82  282 |   +1.36  380 |  +19.51  195 |  Missouri
 187  DJ Hall                   =  +3.18      335  |   +2.54   96 |   +0.64  923 |  +18.89  221 |  Texas St.
 188  Samet Yigitoglu           =  +3.18      235  |   +1.38  455 |   +1.79  171 |  +24.24   73 |  Indiana
 189  Benjamin Bill             =  +3.16      302  |   +2.25  144 |   +0.91  662 |  +13.19  481 |  St. Bonaventure
 190  Ben Roseborough           =  +3.16      275  |   +2.13  176 |   +1.03  580 |  +12.94  493 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  RJ Keene                  =  +3.16      113  |   +1.92  241 |   +1.24  439 |  +29.57   23 |  NC State
 192  Na'jai Hines              =  +3.15      234  |   +2.59   86 |   +0.56  998 |  +17.65  259 |  UConn
 193  Ryan Moesch               =  +3.15      282  |   +1.80  289 |   +1.36  382 |  +17.03  283 |  Syracuse
 194  Somto Cyril               =  +3.15      249  |   +1.05  653 |   +2.10  100 |  +24.11   76 |  Miami (FL)
 195  Elijah Williams           =  +3.15      206  |   +2.32  129 |   +0.83  735 |  +20.46  167 |  Baylor
 196  Chase McCarty             =  +3.14      198  |   +0.83  855 |   +2.32   67 |  +21.42  140 |  Houston
 197  Jamichael Davis           =  +3.14      199  |   +2.53   99 |   +0.61  947 |  +15.07  379 |  Rutgers
 198  Luke Almodovar            =  +3.14      254  |   +2.46  109 |   +0.68  875 |   +8.00  854 |  Memphis
 199  Justin Ray                =  +3.13      291  |   +3.40   19 |   -0.27 1954 |  +17.05  280 |  Wake Forest
 200  Nick Dorn                 =  +3.13      240  |   +1.44  425 |   +1.69  211 |  +22.46  112 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Chance Westry             =  +3.12      228  |   +1.51  390 |   +1.62  247 |  +19.67  187 |  Xavier
 202  Derek Dixon               =  +3.12      360  |   +1.74  311 |   +1.39  364 |  +15.51  352 |  Arizona
 203  Michael Gray Jr.          =  +3.11      192  |   +1.00  697 |   +2.12   96 |  +15.94  335 |  Wichita St.
 204  Ryder Frost               =  +3.11      172  |   +1.52  389 |   +1.59  258 |  +26.48   40 |  George Washington
 205  Dante Allen               =  +3.10      345  |   +1.61  353 |   +1.49  302 |  +19.74  184 |  Miami (FL)
 206  Dra Gibbs-Lawhorn         =  +3.10      274  |   +1.25  535 |   +1.85  150 |  +19.01  215 |  Texas Tech
 207  Silas Demary Jr.          =  +3.10      306  |   +2.05  207 |   +1.05  567 |  +13.88  444 |  UConn
 208  Ilias Kamardine           =  +3.09      280  |   +0.48 1190 |   +2.62   36 |  +20.26  173 |  Ole Miss
 209  Mason Williams            =  +3.09      201  |   +2.15  169 |   +0.94  640 |  +15.33  361 |  Kentucky
 210  Connor May                =  +3.09      161  |   +0.68  980 |   +2.41   55 |   +9.67  724 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Brock Harding             =  +3.08      372  |   +2.32  128 |   +0.76  793 |  +14.71  397 |  TCU
 212  Joel Foxwell              =  +3.08      375  |   +1.36  474 |   +1.72  198 |  +13.72  453 |  Arizona St.
 213  Gavin Walsh               =  +3.08      313  |   +2.84   51 |   +0.24 1371 |  +11.77  574 |  UNCW
 214  Isaac Garrett             =  +3.07      277  |   +2.28  139 |   +0.79  763 |  +19.02  214 |  High Point
 215  Tyler Boston              =  +3.07      294  |   +0.05 1637 |   +3.02   16 |  +15.50  353 |  Seattle U
 216  Dior Johnson              =  +3.06      362  |   +2.21  155 |   +0.86  701 |   +8.65  805 |  UCF
 217  Jalen Stokes              =  +3.06      285  |   +1.38  453 |   +1.68  215 |  +11.27  611 |  UC Davis
 218  Jordan Butler             =  +3.06      157  |   +1.68  330 |   +1.38  367 |  +18.59  231 |  Furman
 219  Vangelis Zougris          =  +3.05      346  |   +2.88   46 |   +0.18 1447 |  +11.50  594 |  Saint Mary's (CA)
 220  Josh Hubbard              =  +3.05      358  |   +1.62  350 |   +1.43  342 |   +9.54  730 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  KJ Lewis                  =  +3.05      303  |   +1.29  518 |   +1.76  177 |  +17.40  267 |  Southern California
 222  Christian Collins         =  +3.04      191  |   +1.32  498 |   +1.72  196 |  +18.84  224 |  Southern California
 223  Juan Fernández            =  +3.04      261  |   +1.36  475 |   +1.68  213 |  +15.93  336 |  South Carolina
 224  Kyler Theophile           =  +3.04      247  |   +1.85  270 |   +1.19  466 |  +12.02  557 |  Kennesaw St.
 225  Jesse McCulloch           =  +3.03       90  |   +1.76  301 |   +1.27  426 |  +28.64   30 |  Michigan St.
 226  Efrem Johnson             =  +3.02      211  |   +2.13  177 |   +0.90  670 |  +18.89  222 |  Virginia Tech
 227  Isiah Harwell             =  +3.02      285  |   +2.45  110 |   +0.57  978 |  +12.24  542 |  Gonzaga
 228  Warren Keel               =  +3.02      257  |   +1.92  239 |   +1.09  535 |   +2.66 1341 |  Radford
 229  Dylan Mingo               =  +3.01      248  |   +1.36  477 |   +1.65  227 |  +17.88  250 |  Baylor
 230  Anthony Robinson II       =  +3.00      230  |   +1.76  304 |   +1.25  435 |  +20.36  171 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  London Jemison            =  +3.00      184  |   +2.94   43 |   +0.05 1583 |  +16.33  315 |  Alabama
 232  Jalen Reece               =  +2.98      159  |   +1.23  549 |   +1.75  181 |  +26.25   42 |  Texas A&M
 233  Thierry Darlan            =  +2.97      241  |   +3.33   25 |   -0.36 2066 |  +11.14  622 |  Santa Clara
 234  Arafan Diane              =  +2.96      177  |   +1.13  608 |   +1.83  156 |  +25.20   59 |  Houston
 235  Brenen Lorient            =  +2.95      254  |   +2.15  168 |   +0.80  752 |  +19.63  193 |  West Virginia
 236  Karson Templin            =  +2.95      251  |   +2.58   87 |   +0.36 1212 |  +25.90   48 |  Utah St.
 237  Chance Mallory            =  +2.94      314  |   +2.71   67 |   +0.24 1375 |  +20.35  172 |  Virginia
 238  Nasir Meyer               =  +2.94      336  |   +1.38  454 |   +1.55  269 |  +14.25  421 |  Wyoming
 239  Armoni Zeigler            =  +2.94      376  |   +1.29  519 |   +1.65  232 |  +13.52  462 |  Boston College
 240  Gustav Winther            =  +2.93      189  |   +2.08  191 |   +0.85  705 |  +10.50  671 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Trevan Leonhardt          =  +2.92      190  |   +2.08  196 |   +0.84  717 |  +23.85   81 |  Nebraska
 242  Luke Ertel                =  +2.91      223  |   +2.26  143 |   +0.66  895 |  +11.25  614 |  Purdue
 243  Churchill Abass           =  +2.91      162  |   +2.25  148 |   +0.66  893 |  +14.06  426 |  UCF
 244  Donovan Atwell            =  +2.91      240  |   +0.08 1599 |   +2.83   23 |  +17.66  257 |  Texas Tech
 245  Nolan Adekunle            =  +2.90      268  |   +1.87  264 |   +1.03  579 |  +22.62  106 |  Virginia
 246  Aidan Mahaney             =  +2.88      217  |   +1.87  259 |   +1.01  595 |  +17.37  269 |  UC Santa Barbara
 247  Delrecco Gillespie        =  +2.87      267  |   +1.12  618 |   +1.75  180 |  +18.96  220 |  Houston
 248  Mike McNair, Jr.          =  +2.86      284  |   +2.33  127 |   +0.54 1022 |   +8.31  829 |  Maryland
 249  Caden Hinker              =  +2.86      255  |   +2.86   49 |   +0.00 1639 |  +12.83  503 |  Lamar University
 250  Jack Stanton              =  +2.84      268  |   +2.09  185 |   +0.75  802 |   +7.39  908 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Kenny Noland              =  +2.84      145  |   +0.77  893 |   +2.07  108 |  +17.72  255 |  Michigan
 252  Braden Hausen             =  +2.83      295  |   +1.03  667 |   +1.80  168 |  +17.00  286 |  High Point
 253  DJ Thomas                 =  +2.83      269  |   +0.24 1432 |   +2.59   39 |  +17.30  273 |  TCU
 254  Garrett Sundra            =  +2.83      260  |   +1.52  387 |   +1.31  413 |  +11.58  586 |  James Madison
 255  Taj DeGourville           =  +2.83      191  |   +1.41  440 |   +1.41  352 |  +19.48  199 |  Nebraska
 256  Rowan Brumbaugh           =  +2.82      244  |   +1.38  459 |   +1.45  329 |  +15.20  372 |  SMU
 257  Latrell Allmond           =  +2.82      165  |   +1.15  600 |   +1.67  218 |  +22.72  103 |  Oklahoma St.
 258  Damari Wheeler-Thomas     =  +2.82      329  |   +2.50  103 |   +0.32 1271 |  +12.63  520 |  Boise St.
 259  Malik Presley             =  +2.82      143  |   +1.43  430 |   +1.39  363 |  +23.77   83 |  George Mason
 260  Christian Bliss           =  +2.81      235  |   +1.15  598 |   +1.66  225 |  +15.19  374 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Riley Allenspach          =  +2.81      140  |   +2.65   76 |   +0.16 1464 |  +25.38   56 |  Cincinnati
 262  Isaiah Denis              =  +2.81      113  |   +1.45  422 |   +1.36  383 |  +21.27  145 |  North Carolina
 263  Aiden Sherrell            =  +2.80      322  |   +1.80  287 |   +1.00  603 |  +21.91  124 |  Indiana
 264  Paul McNeil, Jr.          =  +2.80      347  |   +2.09  187 |   +0.71  851 |  +16.63  302 |  NC State
 265  Nick Janowski             =  +2.79      368  |   +1.43  432 |   +1.36  381 |  +14.55  403 |  Davidson
 266  Brayden Fagbemi           =  +2.79      121  |   +0.27 1392 |   +2.52   46 |  +22.12  118 |  UC Davis
 267  Jakai Newton              =  +2.79      330  |   +0.57 1087 |   +2.21   82 |   +6.17 1006 |  UMass Lowell
 268  Jason Schofield           =  +2.78      214  |   +2.14  173 |   +0.65  911 |  +12.55  528 |  Loyola Chicago
 269  Jasper Johnson            =  +2.78      159  |   +0.93  760 |   +1.85  149 |  +15.72  342 |  Oregon
 270  Rylan Griffen             =  +2.78      267  |   +0.00 1679 |   +2.78   26 |  +14.99  383 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Billy Richmond III        =  +2.78      344  |   +1.74  309 |   +1.04  576 |  +14.54  404 |  Arkansas
 272  Ismaila Diagne            =  +2.77      230  |   +0.78  884 |   +1.99  120 |  +11.13  623 |  San Francisco
 273  Kimani Hamilton           =  +2.76      263  |   +1.47  413 |   +1.30  416 |  +11.59  585 |  Mississippi St.
 274  Kellen Thames             =  +2.76      258  |   +1.12  617 |   +1.64  234 |  +15.29  363 |  Saint Louis
 275  John Blackwell            =  +2.76      284  |   +0.72  936 |   +2.04  112 |  +15.05  381 |  Duke
 276  Jeremiah Wilkinson        =  +2.76      212  |   +0.92  777 |   +1.84  153 |  +20.85  157 |  Arkansas
 277  Dimp Pernell              =  +2.75      284  |   +0.59 1067 |   +2.15   88 |  +21.28  144 |  Texas St.
 278  Tomislav Buljan           =  +2.74      233  |   +2.14  172 |   +0.61  948 |  +10.55  669 |  Maryland
 279  Kahmare Holmes            =  +2.74      190  |   +2.07  197 |   +0.67  888 |  +20.62  165 |  DePaul
 280  Carmelo Pacheco           =  +2.72      215  |   +3.11   33 |   -0.38 2091 |  +10.68  658 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Tristan Reed              =  +2.71      206  |   +1.48  404 |   +1.23  444 |  +12.10  552 |  Mississippi St.
 282  Felix Kossaras            =  +2.70      240  |   +0.98  706 |   +1.73  193 |  +23.00   97 |  George Washington
 283  Isaiah West               =  +2.70      230  |   +0.02 1667 |   +2.68   31 |   +9.37  741 |  Belmont
 284  Junior County             =  +2.70      166  |   +1.91  248 |   +0.79  762 |  +17.91  247 |  UConn
 285  Luigi Suigo               =  +2.69      259  |   +0.74  919 |   +1.95  124 |  +11.73  577 |  Villanova
 286  Jonah Butler              =  +2.69      120  |   +1.23  546 |   +1.46  317 |  +22.73  102 |  Stony Brook
 287  Trent Perry               =  +2.68      308  |   +0.65 1006 |   +2.03  113 |  +19.65  192 |  UCLA
 288  Oziyah Sellers            =  +2.68      365  |   +1.00  693 |   +1.68  214 |  +13.09  488 |  SMU
 289  Marcus Scurry             =  +2.67      199  |   +1.94  232 |   +0.73  824 |  +11.57  587 |  SFA
 290  Xaivian Lee               =  +2.66      251  |   -0.28 1969 |   +2.94   19 |  +12.58  526 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Isaac Carr                =  +2.66      257  |   +1.23  542 |   +1.43  345 |  +16.10  325 |  Wake Forest
 292  Brian Carter Jr.          =  +2.66      256  |   +1.23  541 |   +1.43  347 |   +4.83 1130 |  William & Mary
 293  Kolby King                =  +2.66      183  |   +1.56  374 |   +1.10  527 |  +19.50  197 |  Auburn
 294  Sebastian Wilkins         =  +2.66      174  |   +0.95  742 |   +1.71  205 |  +18.16  240 |  Duke
 295  Isaac Williams            =  +2.66      236  |   +0.93  758 |   +1.72  197 |  +17.82  251 |  Baylor
 296  Divine Ugochukwu          =  +2.65      236  |   +0.65 1004 |   +2.00  118 |  +21.95  122 |  LSU
 297  Blake Harper              =  +2.65      291  |   +2.03  214 |   +0.62  939 |  +11.89  563 |  VCU
 298  Darin Smith, Jr.          =  +2.65      193  |   +2.46  108 |   +0.19 1436 |  +15.11  378 |  Rutgers
 299  Alex Samodurov            =  +2.64      123  |   +0.98  708 |   +1.67  219 |  +19.18  208 |  North Carolina
 300  Zymicah Wilkins           =  +2.64      163  |   +3.28   27 |   -0.65 2360 |  +23.32   92 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Wes Enis                  =  +2.64      360  |   +2.19  157 |   +0.44 1124 |   +8.14  844 |  Creighton
 302  Amari Evans               =  +2.62      198  |   +2.08  193 |   +0.55 1011 |  +26.99   38 |  Texas
 303  Kam Williams              =  +2.62      159  |   +0.25 1411 |   +2.37   58 |  +12.89  498 |  Kentucky
 304  Acaden Lewis              =  +2.62      394  |   +1.38  456 |   +1.24  438 |  +19.65  190 |  Miami (FL)
 305  Christian Brown           =  +2.62       88  |   +1.07  644 |   +1.55  270 |  +33.66    8 |  Ole Miss
 306  Pavle Nikolic             =  +2.62      152  |   +0.72  943 |   +1.90  132 |  +24.53   66 |  Murray St.
 307  Jordan Ross               =  +2.62      283  |   +2.08  189 |   +0.53 1028 |  +11.36  608 |  California
 308  Josiah Lake II            =  +2.60      359  |   +2.28  140 |   +0.32 1270 |  +17.20  277 |  Oregon St.
 309  Taylen Kinney             =  +2.60      299  |   +1.66  338 |   +0.94  637 |  +15.52  351 |  Kansas
 310  Jordan Pope               =  +2.60      305  |   +1.91  245 |   +0.69  867 |  +16.20  323 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Myles Colvin              =  +2.58      201  |   +1.56  371 |   +1.02  584 |  +19.20  206 |  Cincinnati
 312  Mackenzie Mgbako          =  +2.58      309  |   +0.97  718 |   +1.61  250 |  +16.79  294 |  Texas A&M
 313  Talis Soulhac             =  +2.58      255  |   +0.68  979 |   +1.89  134 |  +21.92  123 |  Murray St.
 314  Dillon Battie             =  +2.57      260  |   +2.13  175 |   +0.44 1125 |  +12.66  517 |  Wichita St.
 315  Jerrell Colbert           =  +2.57      153  |   +1.02  673 |   +1.55  275 |  +16.80  292 |  McNeese
 316  Kayden Mingo              =  +2.56      287  |   +1.60  358 |   +0.96  620 |  +13.95  436 |  Baylor
 317  Fredrick King             =  +2.56      151  |   +2.06  201 |   +0.50 1063 |  +13.25  475 |  Creighton
 318  Robert Miller III         =  +2.56      198  |   +1.57  369 |   +0.99  608 |  +22.85  100 |  Miami (FL)
 319  Kristian Payne            =  +2.55      123  |   +0.86  826 |   +1.70  208 |  +14.29  418 |  CSU Bakersfield
 320  Blake Ellwein             =  +2.55       88  |   +0.95  746 |   +1.61  252 |  +23.42   90 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Trey Parker               =  +2.55      234  |   +0.72  947 |   +1.84  154 |  +13.84  448 |  Seton Hall
 322  Tyler Betsey              =  +2.55      309  |   +1.79  290 |   +0.76  792 |  +14.24  422 |  BYU
 323  Jayden Reid               =  +2.54      386  |   +1.37  461 |   +1.17  485 |   +5.69 1046 |  Memphis
 324  Gavin Ward                =  +2.54      234  |   +1.79  293 |   +0.75  800 |   +4.98 1119 |  William & Mary
 325  Daniel Culberson          =  +2.54      132  |   +0.93  766 |   +1.61  249 |  +12.69  513 |  CSUN
 326  Eemeli Yalaho             =  +2.53      165  |   +2.42  116 |   +0.11 1519 |  +20.88  155 |  NC State
 327  Arden Conyers             =  +2.52      164  |   +1.36  472 |   +1.16  488 |  +17.73  254 |  Charlotte
 328  Kamrin Oriol              =  +2.52      140  |   +1.67  334 |   +0.86  703 |  +17.07  279 |  Akron
 329  Jakub Nečas               =  +2.52      250  |   +1.43  435 |   +1.09  536 |  +17.20  276 |  South Carolina
 330  Bruce Branch III          =  +2.52      324  |   +0.11 1574 |   +2.42   54 |  +14.49  408 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Elijah Crawford           =  +2.51      325  |   +1.38  457 |   +1.13  500 |  +11.04  632 |  Villanova
 332  Jaylen Lawal              =  +2.51      249  |   +0.74  915 |   +1.77  174 |  +14.09  425 |  Tulsa
 333  Malique Ewin              =  +2.51      225  |   +2.25  147 |   +0.26 1349 |   +9.85  717 |  Oregon
 334  Keitenn Bristow           =  +2.50      147  |   +1.06  651 |   +1.45  327 |  +16.91  291 |  Alabama
 335  Gabriel Pozzato           =  +2.50      204  |   +1.75  307 |   +0.76  794 |  +19.16  209 |  Xavier
 336  Ethan Roberts             =  +2.50      310  |   +0.96  721 |   +1.54  280 |  +14.76  393 |  Notre Dame
 337  Darrion Williams          =  +2.50      254  |   +1.47  411 |   +1.03  582 |  +16.39  306 |  Texas Tech
 338  Blue Cain                 =  +2.50      340  |   +1.34  487 |   +1.16  490 |  +10.57  665 |  Georgia
 339  Michael Cooper            =  +2.50      293  |   +1.92  240 |   +0.58  975 |   +9.83  719 |  California
 340  George Kimble III         =  +2.50      181  |   +1.09  633 |   +1.40  357 |  +19.09  212 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Sebastian Rancik          =  +2.48      349  |   +2.79   56 |   -0.31 2007 |  +15.07  380 |  Florida St.
 342  Antwone Woolfolk          =  +2.48      203  |   +0.48 1192 |   +2.00  119 |  +11.43  602 |  Miami (OH)
 343  Parker Gerrits            =  +2.48      281  |   +0.88  802 |   +1.60  253 |  +15.00  382 |  Wyoming
 344  Jared Turner              =  +2.47      260  |   +1.59  364 |   +0.88  684 |   +9.04  768 |  Old Dominion
 345  Colin Porter              =  +2.47      137  |   +1.37  468 |   +1.10  530 |  +21.78  129 |  Marquette
 346  Tru Washington            =  +2.46      342  |   +0.91  783 |   +1.55  274 |  +13.21  479 |  Xavier
 347  Khadim Mboup              =  +2.46      195  |   +0.65 1012 |   +1.81  166 |  +16.93  290 |  BYU
 348  Latrell Davis             =  +2.43      289  |   +2.10  182 |   +0.33 1251 |  +13.23  477 |  San Diego St.
 349  Tom Koppens               =  +2.43      210  |   +2.22  151 |   +0.22 1397 |   +8.70  799 |  CSU Bakersfield
 350  Kyan Evans                =  +2.43      336  |   +1.65  341 |   +0.77  773 |  +10.29  684 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Andrija Grbovic           =  +2.42      133  |   +1.01  683 |   +1.42  350 |  +21.06  152 |  Oklahoma St.
 352  Jacob Bannarbie           =  +2.42      244  |   +0.89  792 |   +1.53  284 |  +12.62  523 |  Providence
 353  Jacobe Coleman            =  +2.42      274  |   +0.59 1070 |   +1.83  155 |   -0.05 1591 |  Sam Houston
 354  Rakim Chaney              =  +2.42      306  |   +0.87  816 |   +1.55  276 |   +7.53  889 |  Valparaiso
 355  Elijah Fisher             =  +2.41      289  |   +1.23  545 |   +1.18  467 |  +12.18  549 |  Seton Hall
 356  Jaylon Dean-Vines         =  +2.41      204  |   +1.49  398 |   +0.92  655 |  +12.49  530 |  McNeese
 357  François Wibaut           =  +2.40      193  |   +1.32  499 |   +1.09  542 |  +11.00  638 |  Penn St.
 358  Ege Demir                 =  +2.40      188  |   +1.45  421 |   +0.95  633 |  +15.66  343 |  Duquesne
 359  Lateef Patrick Jr         =  +2.40      306  |   +3.03   37 |   -0.63 2348 |  +11.30  610 |  Fordham
 360  Jacob Patrick             =  +2.39       97  |   +1.38  458 |   +1.01  591 |  +24.42   68 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Joson Sanon               =  +2.38      210  |   +1.97  222 |   +0.41 1157 |  +20.63  164 |  West Virginia
 362  Landen Joseph             =  +2.36      273  |   +0.92  780 |   +1.44  331 |   +8.92  780 |  Dayton
 363  Enel St. Bernard          =  +2.35      237  |   +1.20  574 |   +1.16  493 |   +1.08 1472 |  Sam Houston
 364  Rubén Prey                =  +2.35      317  |   +0.82  865 |   +1.54  283 |  +16.29  318 |  St. John's (NY)
 365  Ben Kopetzki              =  +2.35      308  |   +1.27  525 |   +1.08  548 |   +5.20 1094 |  App State
 366  Jake Fiegen               =  +2.35      347  |   +0.21 1465 |   +2.14   93 |  +10.60  662 |  Villanova
 367  Caleb Williams            =  +2.35      240  |   +1.95  230 |   +0.40 1164 |  +15.38  358 |  Georgetown
 368  Baraka Okojie             =  +2.35      302  |   +0.43 1232 |   +1.91  130 |  +15.49  354 |  George Mason
 369  ROBBIE.AVILA              =  +2.34      132  |   +1.50  392 |   +0.84  713 |  +16.11  324 |  TCU
 370  DeShawn Harris-Smith      =  +2.34      298  |   +0.93  765 |   +1.41  351 |   +7.65  873 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Matt Able                 =  +2.34      283  |   +1.85  269 |   +0.49 1079 |   +9.43  734 |  North Carolina
 372  Braden East               =  +2.34      132  |   +1.13  612 |   +1.21  450 |  +25.45   55 |  Houston
 373  Jaden Toombs              =  +2.33      302  |   +1.88  257 |   +0.45 1115 |  +14.62  400 |  SMU
 374  Benjamin Ahmed            =  +2.33      128  |   +0.84  837 |   +1.49  303 |  +23.99   79 |  Oklahoma St.
 375  Alex Mack                 =  +2.33      181  |   +0.61 1047 |   +1.72  199 |   -0.21 1602 |  Canisius
 376  Jan Vide                  =  +2.33      116  |   +0.51 1144 |   +1.82  162 |  +25.54   54 |  Virginia
 377  Jake Ensminger            =  +2.33      348  |   +0.69  969 |   +1.64  239 |   +8.70  798 |  Santa Clara
 378  Drew Cooper               =  +2.33      154  |   +1.13  611 |   +1.20  458 |   +2.31 1370 |  Southeast Mo. St.
 379  Jordan Burks              =  +2.32      268  |   +2.34  126 |   -0.02 1674 |  +15.54  349 |  Oklahoma St.
 380  Kanon Catchings           =  +2.32      307  |   +0.98  707 |   +1.34  397 |  +10.02  704 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Drew Fielder              =  +2.31      247  |   +2.25  149 |   +0.06 1569 |   +7.60  881 |  Alabama
 382  Matas Deniusas            =  +2.31      241  |   +1.21  568 |   +1.11  523 |  +16.24  320 |  Rhode Island
 383  Alvaro Folgueiras         =  +2.31      271  |   +2.05  202 |   +0.26 1355 |   +9.09  762 |  Louisville
 384  Tyler Johnson             =  +2.31      242  |   +0.72  945 |   +1.59  259 |  +15.88  338 |  Virginia Tech
 385  Dominick Stewart          =  +2.31      320  |   +1.48  405 |   +0.82  736 |   +8.30  831 |  Richmond
 386  Patton Pinkins            =  +2.31      262  |   +0.75  907 |   +1.55  268 |  +19.85  182 |  Ole Miss
 387  Martin Carrere            =  +2.30      119  |   +1.28  522 |   +1.02  586 |  +28.19   32 |  Virginia
 388  Jason Jakstys             =  +2.30       84  |   +1.74  312 |   +0.57  993 |  +37.87    3 |  Illinois
 389  Dylan Grant               =  +2.30      192  |   +0.67  985 |   +1.63  243 |  +15.25  368 |  Charlotte
 390  Rihards Vavers            =  +2.30      330  |   +1.54  380 |   +0.76  788 |   +5.89 1031 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Xzayvier Brown            =  +2.30      274  |   +0.69  971 |   +1.61  251 |   +8.88  785 |  Oklahoma
 392  Jean Aranguren            =  +2.29      265  |   +1.71  319 |   +0.57  981 |  +19.99  179 |  George Washington
 393  Mantas Juzenas            =  +2.29      418  |   +2.10  184 |   +0.19 1433 |   +9.00  774 |  Saint Mary's (CA)
 394  Cam Hutson                =  +2.28      187  |   +2.09  186 |   +0.19 1434 |  +17.49  264 |  Saint Louis
 395  Azavier Robinson          =  +2.28      193  |   +2.52  101 |   -0.24 1926 |  +21.85  126 |  UCLA
 396  Derin Saran               =  +2.28      341  |   +2.70   70 |   -0.42 2121 |   +8.08  849 |  Richmond
 397  Trent Lincoln             =  +2.28      145  |   +0.21 1464 |   +2.07  107 |  +22.56  109 |  TCU
 398  Jalen Haynes              =  +2.28      325  |   +2.07  198 |   +0.21 1410 |   +8.78  791 |  Southern Ill.
 399  Alex Steen                =  +2.26      193  |   +2.39  121 |   -0.13 1798 |  +17.90  249 |  Florida St.
 400  Miro Little               =  +2.26      196  |   +0.67  984 |   +1.58  262 |  +16.62  303 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Aaron Bradshaw            =  +2.25      193  |   +0.83  852 |   +1.42  348 |   +5.80 1036 |  Tennessee St.
 402  Antwane Daniels           =  +2.25      148  |   +0.16 1522 |   +2.09  102 |  +13.22  478 |  Kennesaw St.
 403  Jaden Matingou            =  +2.24      190  |   +0.38 1289 |   +1.87  142 |  +10.76  651 |  Hawaii
 404  Jalen Cox                 =  +2.24      137  |   +0.43 1237 |   +1.82  163 |  +24.23   74 |  Southern California
 405  Kalu Anya                 =  +2.24      160  |   +0.60 1059 |   +1.64  233 |  +22.31  115 |  Virginia
 406  Jarin Stevenson           =  +2.24      261  |   +0.91  785 |   +1.33  400 |   +9.95  708 |  North Carolina
 407  Bryson Tiller             =  +2.24      294  |   +1.10  631 |   +1.14  499 |  +16.62  304 |  Missouri
 408  Davion Thompson           =  +2.23      299  |   +2.11  180 |   +0.12 1504 |  +14.94  385 |  Arkansas
 409  Lefteris Liotopoulos      =  +2.23      192  |   +1.00  692 |   +1.23  441 |  +18.34  237 |  St. John's (NY)
 410  Khaden Bennett            =  +2.23      320  |   +1.81  286 |   +0.43 1140 |  +13.11  486 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Evan Ipsaro               =  +2.23      241  |   +1.39  449 |   +0.84  722 |   +9.35  742 |  Miami (OH)
 412  Keyshuan Tillery          =  +2.23      324  |   +1.87  262 |   +0.36 1221 |   +9.54  729 |  Charlotte
 413  James Scott               =  +2.22      289  |   +1.49  401 |   +0.73  821 |  +10.95  641 |  Georgia
 414  Emmanuel Manyuon          =  +2.22      280  |   +0.13 1548 |   +2.09  104 |   +9.42  736 |  Marshall
 415  Zacch Wiggins             =  +2.21      312  |   +1.35  483 |   +0.86  700 |   +7.40  904 |  Old Dominion
 416  Christian Gurdak          =  +2.21      228  |   +2.04  211 |   +0.17 1458 |  +10.68  659 |  Rutgers
 417  Tahaad Pettiford          =  +2.20      233  |   +1.91  249 |   +0.30 1304 |  +16.08  328 |  Auburn
 418  Tahj Staveskie            =  +2.20      215  |   +0.34 1325 |   +1.86  144 |  +11.72  580 |  Akron
 419  Bol Agu                   =  +2.20      207  |   +1.02  675 |   +1.18  473 |   +2.69 1336 |  FDU
 420  Cade Phillips             =  +2.18      125  |   +0.50 1162 |   +1.69  209 |  +30.43   20 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Shaun Arnold              =  +2.18      206  |   +1.00  696 |   +1.18  468 |  +10.26  685 |  Tennessee Tech
 422  Blake Buchanan            =  +2.18      214  |   +0.10 1580 |   +2.08  105 |  +20.75  161 |  Iowa St.
 423  Jahari Williamson         =  +2.18      303  |   +0.30 1362 |   +1.88  139 |   +7.76  868 |  Pepperdine
 424  Mading Kuany              =  +2.17      112  |   +1.01  684 |   +1.17  484 |  +19.44  200 |  Georgia
 425  Aaron McGee               =  +2.17      271  |   +1.18  583 |   +0.99  609 |  +10.25  686 |  Arkansas St.
 426  Fedor Zugic               =  +2.17      235  |   +0.62 1042 |   +1.55  272 |  +11.25  616 |  Santa Clara
 427  Jahnathan Lamothe         =  +2.17      240  |   +0.49 1170 |   +1.68  217 |  +10.18  693 |  UNCW
 428  Franck Kepnang            =  +2.16       98  |   -0.07 1748 |   +2.23   78 |  +17.91  248 |  Kentucky
 429  Kalek House               =  +2.15      227  |   +0.66 1001 |   +1.50  297 |  +13.60  457 |  Xavier
 430  Micah Robinson            =  +2.14      365  |   +1.97  223 |   +0.17 1455 |  +13.00  490 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Tavari Johnson            =  +2.14      300  |   +1.77  299 |   +0.38 1194 |   +5.15 1098 |  Col. of Charleston
 432  Kaspar Sepp               =  +2.14      221  |   +1.31  500 |   +0.83  734 |   +8.86  786 |  Cornell
 433  Nikola Dzepina            =  +2.13      328  |   +1.39  450 |   +0.74  806 |   +6.62  960 |  Washington
 434  Logan Carey               =  +2.13      167  |   +1.14  603 |   +0.99  607 |  +12.30  538 |  Saint Joseph's
 435  Luke Wilson               =  +2.13      213  |   +1.36  476 |   +0.77  784 |  +15.27  365 |  Syracuse
 436  Markus Burton             =  +2.12      310  |   +1.82  280 |   +0.30 1292 |  +19.29  203 |  Indiana
 437  Tyler Perkins             =  +2.12      355  |   +0.06 1618 |   +2.06  109 |   +9.25  749 |  Villanova
 438  Shon Abaev                =  +2.12      191  |   +0.87  812 |   +1.25  433 |  +21.86  125 |  Florida St.
 439  Ted Neal                  =  +2.12      178  |   +0.92  770 |   +1.20  457 |   +9.26  747 |  App State
 440  Brady Dunlap              =  +2.12      185  |   +0.42 1241 |   +1.70  207 |  +14.50  407 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  CJ Brown                  =  +2.12      284  |   +1.10  625 |   +1.02  589 |  +16.37  309 |  High Point
 442  Jahari Long               =  +2.12      291  |   +0.48 1188 |   +1.64  236 |  +11.86  568 |  Wichita St.
 443  Austin Herro              =  +2.12      226  |   +1.74  308 |   +0.38 1196 |   +7.88  860 |  St. Thomas (MN)
 444  Tajh Ariza                =  +2.12      167  |   +0.83  847 |   +1.29  422 |   +9.25  750 |  Oregon
 445  Joah Chappelle            =  +2.11      200  |   +0.80  866 |   +1.31  414 |   +7.64  874 |  Tulane
 446  Roko Prkačin              =  +2.10      275  |   +1.99  221 |   +0.12 1511 |   +7.51  890 |  Penn St.
 447  Gallagher Placide         =  +2.10      225  |   +0.91  790 |   +1.19  463 |  +17.35  270 |  Wake Forest
 448  Fawaz "Tacko" Ifaola      =  +2.10      177  |   +1.99  219 |   +0.11 1517 |  +10.21  689 |  Fla. Atlantic
 449  Garwey Dual               =  +2.10      157  |   +1.44  423 |   +0.66  899 |  +11.86  569 |  Syracuse
 450  Jalen Jackson             =  +2.10      336  |   +1.23  544 |   +0.87  695 |  +10.10  700 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Dillan Shaw               =  +2.09      380  |   +1.41  442 |   +0.69  868 |  +12.00  558 |  Arizona St.
 452  Arminas Vilkas            =  +2.09      227  |   +1.25  533 |   +0.84  726 |   +9.03  771 |  UT Martin
 453  Christian Hammond         =  +2.09      258  |   +1.68  329 |   +0.40 1160 |  +17.05  281 |  NC State
 454  Jordan Smith Jr           =  +2.09      303  |   +2.30  131 |   -0.22 1907 |  +12.63  522 |  Arkansas
 455  Jason Crowe Jr            =  +2.08      344  |   +1.35  484 |   +0.74  815 |  +15.82  339 |  Missouri
 456  Jaden Henley              =  +2.08      320  |   -0.26 1951 |   +2.34   65 |  +11.72  579 |  Grand Canyon
 457  Cole Franklin             =  +2.08      231  |   +1.05  655 |   +1.03  583 |   +7.47  897 |  North Texas
 458  Jaxon Kohler              =  +2.08      266  |   +1.92  238 |   +0.16 1466 |  +14.37  411 |  BYU
 459  Evan Sterck               =  +2.08      202  |   +1.35  480 |   +0.73  827 |   -3.76 1953 |  Jacksonville
 460  Dez White                 =  +2.08      162  |   +1.74  310 |   +0.34 1241 |   +7.46  898 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Petar Majstorovic         =  +2.07      299  |   +1.54  383 |   +0.54 1021 |   +7.88  859 |  Pepperdine
 462  Fred Payne                =  +2.07      279  |   +2.81   52 |   -0.74 2450 |   +7.49  892 |  Oregon
 463  Denzel Aberdeen           =  +2.07      302  |   +2.03  212 |   +0.04 1603 |  +12.14  550 |  Florida
 464  Anthony Brown Jr          =  +2.07      182  |   +0.67  991 |   +1.40  358 |  +24.35   70 |  Vanderbilt
 465  Gabe Oldham               =  +2.07      199  |   +0.60 1065 |   +1.47  311 |   +6.21  999 |  Drake
 466  Tylik Weeks               =  +2.06      336  |   +0.87  814 |   +1.20  462 |   +5.49 1067 |  Memphis
 467  Jacob Lanier              =  +2.05      101  |   +1.09  636 |   +0.97  619 |  +27.46   35 |  Nebraska
 468  Josiah Moseley            =  +2.04      154  |   -0.66 2363 |   +2.70   30 |  +22.62  107 |  Texas Tech
 469  Austin Rapp               =  +2.04      223  |   +1.26  529 |   +0.78  769 |   +9.03  770 |  Wisconsin
 470  Andrea Holden             =  +2.04      241  |   +1.09  637 |   +0.95  627 |  +12.68  514 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Mason Bendinger           =  +2.04      177  |   +1.91  244 |   +0.12 1505 |  +11.76  575 |  Western Mich.
 472  Avantae Parker            =  +2.04      307  |   +0.88  803 |   +1.16  489 |   +0.37 1551 |  Queens (NC)
 473  Jojo McIver               =  +2.03      252  |   +0.77  888 |   +1.26  427 |   +6.66  957 |  Colorado St.
 474  Ayden Evans               =  +2.03      251  |   +0.32 1342 |   +1.71  203 |   +1.10 1469 |  Maine
 475  Jonah Hinton              =  +2.03      300  |   +1.71  321 |   +0.32 1267 |  +13.94  437 |  Rhode Island
 476  Rueben Chinyelu           =  +2.03      259  |   +2.57   91 |   -0.54 2254 |  +13.89  442 |  Florida
 477  Gavin Placide             =  +2.03      327  |   +0.95  740 |   +1.08  550 |  +14.06  428 |  Wake Forest
 478  Alex Zakheim              =  +2.02      163  |   +1.21  562 |   +0.80  749 |  +11.37  606 |  Boston U.
 479  Eric Dibami               =  +2.01      163  |   +0.78  883 |   +1.23  442 |  +17.16  278 |  UC Santa Barbara
 480  Zvonimir Ivisic           =  +2.01      126  |   +0.47 1193 |   +1.53  285 |  +27.50   34 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Aleksas Bieliauskas       =  +2.01      243  |   +0.37 1293 |   +1.63  240 |  +13.57  459 |  South Carolina
 482  T.O. Barrett              =  +2.00      146  |   -0.15 1842 |   +2.15   90 |  +25.82   49 |  Vanderbilt
 483  Zayden High               =  +2.00      289  |   +0.57 1088 |   +1.43  344 |  +13.93  440 |  South Fla.
 484  David Douglas Jr.         =  +2.00      311  |   +2.05  205 |   -0.05 1702 |   +5.98 1023 |  NIU
 485  Chris Tadjo               =  +2.00      213  |   +0.66  997 |   +1.33  398 |  +12.21  545 |  Santa Clara
 486  Hudson Greer              =  +1.99      212  |   +0.26 1406 |   +1.73  189 |   +9.39  739 |  Creighton
 487  Jovan Milicevic           =  +1.99      314  |   +0.71  949 |   +1.28  425 |  +13.61  456 |  Xavier
 488  Aleks Alston              =  +1.99      205  |   +0.94  751 |   +1.05  570 |   +6.81  947 |  UAB
 489  Isaia Howard              =  +1.98      243  |   +1.65  342 |   +0.34 1245 |  +14.31  417 |  Iowa
 490  Kamai Samuels             =  +1.98      251  |   +2.30  135 |   -0.32 2017 |   +8.74  793 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Nolan Minessale           =  +1.98      209  |   +0.27 1391 |   +1.71  204 |  +19.29  204 |  Marquette
 492  Ousmane Ndiaye            =  +1.98      170  |   +1.79  292 |   +0.19 1438 |  +11.22  618 |  Kentucky
 493  Mike Nwoko                =  +1.98      278  |   +0.56 1096 |   +1.42  349 |  +13.77  451 |  Xavier
 494  Eduardo Klafke            =  +1.98      336  |   +2.63   81 |   -0.65 2370 |   +9.30  745 |  Butler
 495  Noah Taitz                =  +1.97      153  |   +0.85  831 |   +1.12  509 |   +3.14 1294 |  Lindenwood
 496  Quel'Ron House            =  +1.97      235  |   +1.63  349 |   +0.34 1238 |  +16.32  316 |  Texas St.
 497  Brett Decker Jr.          =  +1.96      232  |   +1.69  326 |   +0.27 1335 |  +17.00  285 |  Baylor
 498  Peyton Law                =  +1.96      195  |   +0.46 1211 |   +1.51  292 |   +9.22  752 |  South Alabama
 499  Tate Sage                 =  +1.96      218  |   +1.22  556 |   +0.74  813 |  +16.37  310 |  Iowa
 500  Sharron Young             =  +1.96      291  |   +0.53 1133 |   +1.43  338 |   +3.40 1271 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  C.J. Cox                  =  +1.96      297  |   +2.30  132 |   -0.34 2039 |   +8.16  842 |  Purdue
 502  Tre Holloman              =  +1.96      293  |   +1.02  677 |   +0.94  642 |  +10.14  695 |  Grand Canyon
 503  Tristan Beckford          =  +1.95      235  |   +1.63  346 |   +0.32 1274 |   +7.48  896 |  Bowling Green
 504  Torey Alston              =  +1.95      235  |   +2.99   40 |   -1.04 2738 |  +12.95  491 |  VCU
 505  Dusty Stromer             =  +1.95      348  |   +1.58  366 |   +0.37 1205 |   +9.07  765 |  San Diego
 506  Andrew Phillips           =  +1.95      181  |   +1.93  236 |   +0.02 1617 |  +20.98  153 |  George Washington
 507  Caleb Embeya              =  +1.95      195  |   +1.37  463 |   +0.57  979 |  +11.56  590 |  Towson
 508  Brayden Gross             =  +1.95      210  |   +2.17  166 |   -0.22 1914 |   +6.39  979 |  NIU
 509  Jevon Hill                =  +1.94      229  |   +2.01  217 |   -0.07 1720 |  +11.88  566 |  San Diego
 510  Will Heimbrodt            =  +1.94      303  |   +0.13 1545 |   +1.81  167 |  +13.34  470 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Terry Copeland Jr.        =  +1.94      154  |   +0.08 1603 |   +1.87  143 |  +15.35  359 |  Seton Hall
 512  Brandon Lee               =  +1.94      268  |   +2.04  209 |   -0.10 1772 |   +8.91  781 |  James Madison
 513  ZZ Clark                  =  +1.93      204  |   +1.13  610 |   +0.81  747 |   +4.39 1174 |  William & Mary
 514  Decarl Payne              =  +1.93      113  |   +0.97  709 |   +0.96  624 |  +14.54  405 |  ETSU
 515  Colben Landrew            =  +1.93      294  |   +0.95  734 |   +0.97  617 |  +10.88  647 |  UConn
 516  Roman Siulepa             =  +1.92      138  |   +0.16 1518 |   +1.76  176 |  +21.41  141 |  Ole Miss
 517  Daniel Jacobsen           =  +1.92      315  |   +1.77  300 |   +0.15 1470 |   +7.98  855 |  Purdue
 518  Joe Sterling              =  +1.92      144  |   +1.27  524 |   +0.65  914 |  +24.66   65 |  Texas
 519  Elyjah Freeman            =  +1.92      269  |   +1.07  642 |   +0.84  712 |  +20.84  159 |  Texas
 520  Curtis Givens III         =  +1.91      128  |   +0.47 1197 |   +1.44  332 |  +13.87  445 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Anthony Felesi            =  +1.91      290  |   -0.23 1924 |   +2.14   92 |  +14.36  414 |  Oklahoma St.
 522  Trey Green                =  +1.91      319  |   +2.25  146 |   -0.34 2037 |   +9.61  726 |  Saint Louis
 523  Andrew Meadow             =  +1.91      262  |   +1.93  237 |   -0.02 1667 |   +6.88  944 |  Oregon
 524  Brigham Rogers            =  +1.91      297  |   +0.14 1537 |   +1.77  175 |  +19.68  186 |  Murray St.
 525  Teodor Simic              =  +1.90      185  |   +1.33  491 |   +0.57  989 |   +4.44 1165 |  UT Arlington
 526  Reed Bailey               =  +1.90      140  |   +0.82  863 |   +1.08  549 |  +19.48  198 |  St. John's (NY)
 527  Jax Kerr                  =  +1.89      175  |   +1.91  247 |   -0.02 1665 |  +16.70  297 |  Saint Louis
 528  Skyy Clark                =  +1.89      356  |   +1.86  266 |   +0.03 1607 |  +16.72  296 |  LSU
 529  Patrick Wessler           =  +1.89      320  |   +1.63  348 |   +0.26 1353 |   +9.25  748 |  UNCW
 530  Jackson Fields            =  +1.89      260  |   +1.71  318 |   +0.17 1454 |   +9.67  723 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Dylan Ducommun            =  +1.89      225  |   +0.97  717 |   +0.92  654 |   +2.09 1388 |  Buffalo
 532  Xavier Edmonds            =  +1.88      270  |   +0.99  701 |   +0.90  669 |  +14.71  396 |  TCU
 533  Aziz Olajuwon             =  +1.88      280  |   +1.60  355 |   +0.28 1321 |  +10.43  673 |  Stanford
 534  Preston Squire            =  +1.88      226  |   +0.28 1376 |   +1.60  254 |   +7.77  867 |  Bowling Green
 535  Chris Davis Jr            =  +1.88      346  |   +1.45  420 |   +0.43 1138 |  +10.89  646 |  South Fla.
 536  Luca Vincini              =  +1.88      133  |   +0.83  844 |   +1.04  572 |  +17.33  271 |  San Diego St.
 537  Spencer Mahoney           =  +1.87      130  |   +0.98  705 |   +0.89  673 |   +4.66 1148 |  Denver
 538  Efe Demirel               =  +1.87      264  |   +0.49 1175 |   +1.38  365 |  +11.79  573 |  Grand Canyon
 539  Chris Loofe               =  +1.87      209  |   +0.78  880 |   +1.08  544 |  +13.77  452 |  Tulsa
 540  Chase Thompson            =  +1.86      294  |   +0.24 1429 |   +1.62  244 |   +5.88 1032 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Mekhi Wallace             =  +1.86       95  |   +1.25  532 |   +0.61  946 |   +3.37 1273 |  A&M-Corpus Christi
 542  Grant Randall             =  +1.86      317  |   +1.32  495 |   +0.54 1023 |   +7.39  907 |  Dayton
 543  Jaden Brown               =  +1.85      135  |   +0.19 1485 |   +1.66  224 |  +12.72  511 |  Fairfield
 544  Bangot Dak                =  +1.85      167  |   +1.01  682 |   +0.84  719 |  +24.42   69 |  Vanderbilt
 545  Chris Howell              =  +1.85      166  |   +1.21  567 |   +0.64  919 |  +13.44  467 |  New Mexico
 546  Justin Pippen             =  +1.84      313  |   +2.15  170 |   -0.31 2001 |   +7.83  864 |  Ohio St.
 547  Kendyl Sanders            =  +1.84      114  |   +1.19  575 |   +0.65  912 |  +16.38  307 |  Mississippi St.
 548  Brogan Madson             =  +1.84      213  |   +1.13  606 |   +0.71  847 |   +8.46  821 |  St. Thomas (MN)
 549  DeWayne Brown II          =  +1.84      299  |   +0.16 1519 |   +1.68  216 |   +6.99  937 |  Tennessee
 550  CJ Worsham                =  +1.83      171  |   +1.38  460 |   +0.46 1105 |   +2.31 1369 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Iyran Francis Jr.         =  +1.83      210  |   +0.99  700 |   +0.85  710 |   +8.93  778 |  Louisiana Tech
 552  Mekhi Lowery              =  +1.83      249  |   +0.96  729 |   +0.88  686 |   +9.20  755 |  UIC
 553  Matthew Willenborg        =  +1.83      257  |   +1.31  504 |   +0.52 1032 |   +5.31 1085 |  Cal St. Fullerton
 554  Ari Fulton                =  +1.83      291  |   +0.96  732 |   +0.87  687 |  +11.49  595 |  St. Bonaventure
 555  Sekou Konneh              =  +1.83      212  |   +1.78  294 |   +0.05 1590 |  +12.95  492 |  San Diego
 556  Elias Rapieque            =  +1.83      165  |   -0.70 2401 |   +2.53   44 |   +8.81  789 |  Loyola Chicago
 557  Acen Jimenez              =  +1.83      138  |   +1.33  494 |   +0.50 1060 |   +9.97  707 |  Dartmouth
 558  Boden Kapke               =  +1.83      221  |   +1.46  419 |   +0.37 1202 |  +16.08  329 |  Nebraska
 559  Caleb Williams            =  +1.83      176  |   +1.47  407 |   +0.35 1225 |  +15.30  362 |  Auburn
 560  Mark Morano               =  +1.82      190  |   +0.69  970 |   +1.13  501 |  +19.72  185 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Trent Perry               =  +1.82      128  |   +2.15  171 |   -0.33 2023 |  +17.58  262 |  Kansas
 562  Jaden Bailes              =  +1.82      172  |   +0.75  909 |   +1.07  554 |  +15.35  360 |  Seattle U
 563  Elzie Harrington          =  +1.82      284  |   +1.16  594 |   +0.65  906 |  +12.26  540 |  San Diego St.
 564  Ilija Milijasevic         =  +1.82      252  |   +1.23  543 |   +0.58  968 |  +11.57  588 |  Wright St.
 565  Imanuel Zorgvol           =  +1.82      201  |   +0.57 1092 |   +1.25  434 |   +1.43 1442 |  Hofstra
 566  Jack Benter               =  +1.81      270  |   +1.32  497 |   +0.49 1068 |   +9.01  773 |  Purdue
 567  Austin Maurer             =  +1.81      251  |   -0.86 2533 |   +2.68   32 |   +9.20  756 |  Stanford
 568  Morris Ugusuk             =  +1.81      236  |   +1.54  382 |   +0.28 1324 |  +11.01  636 |  Stony Brook
 569  Isaiah Elohim             =  +1.81      259  |   +1.15  599 |   +0.66  894 |  +15.17  377 |  Virginia Tech
 570  Ofri Naveh                =  +1.81      253  |   +0.92  771 |   +0.89  675 |   +3.69 1243 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Legend Smiley             =  +1.80      316  |   +2.52  100 |   -0.72 2434 |  +16.10  326 |  Oregon St.
 572  Bobby Durkin              =  +1.80      266  |   +1.39  448 |   +0.40 1162 |  +11.08  628 |  Minnesota
 573  Aden Holloway             =  +1.80      280  |   +1.59  362 |   +0.20 1417 |   +3.71 1242 |  Alabama
 574  Jonathan Barton           =  +1.79      181  |   -0.47 2171 |   +2.26   73 |  +10.93  642 |  Towson
 575  Sader Servilus            =  +1.79      118  |   +0.50 1154 |   +1.29  418 |  +12.81  505 |  Valparaiso
 576  Nordin Kapic              =  +1.79      295  |   +1.49  403 |   +0.30 1296 |   +2.23 1375 |  Campbell
 577  Martin Kalu               =  +1.79      236  |   +1.27  527 |   +0.52 1031 |   +4.60 1152 |  Col. of Charleston
 578  Kevin Overton             =  +1.78      209  |   -0.20 1891 |   +1.98  122 |  +16.70  298 |  Auburn
 579  Braeden Shrewsberry       =  +1.77      373  |   +2.40  118 |   -0.63 2349 |  +10.69  656 |  Notre Dame
 580  Kash Polk                 =  +1.77      181  |   +1.10  630 |   +0.67  887 |   +4.60 1154 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Jeremiah Anderson         =  +1.76      227  |   +0.80  868 |   +0.96  621 |   +1.28 1457 |  Merrimack
 582  Andrew Alekseyenko        =  +1.76      234  |   +0.48 1185 |   +1.28  423 |   +1.22 1460 |  Colgate
 583  Styles Phipps             =  +1.75      284  |   +0.45 1218 |   +1.30  415 |  +12.24  541 |  Nevada
 584  Braden Pierce             =  +1.75      201  |   +0.37 1291 |   +1.38  370 |   +7.19  918 |  Col. of Charleston
 585  Josh Scovens              =  +1.75      385  |   +1.02  672 |   +0.73  823 |  +12.66  516 |  Davidson
 586  Brad Longcor III          =  +1.75      313  |   +1.83  272 |   -0.08 1742 |   +8.24  837 |  Santa Clara
 587  Aaron McBride             =  +1.75      275  |   +0.47 1202 |   +1.28  424 |   +5.62 1053 |  LMU (CA)
 588  Maper Maker               =  +1.75      100  |   +2.03  215 |   -0.28 1974 |  +21.82  127 |  Arkansas
 589  Cooper Bowser             =  +1.74      290  |   +0.28 1381 |   +1.47  314 |  +14.06  427 |  Arkansas
 590  Trey McKenney             =  +1.74      401  |   +2.18  162 |   -0.44 2144 |   +6.23  997 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Amani Hansberry           =  +1.74      316  |   +1.70  322 |   +0.04 1599 |  +13.89  443 |  Virginia Tech
 592  Jakub Szumert             =  +1.74      254  |   +0.30 1361 |   +1.44  337 |  +15.46  355 |  SMU
 593  KJ Younger                =  +1.74      182  |   +0.80  870 |   +0.93  646 |  +16.67  299 |  Texas St.
 594  Marcus Spears Jr.         =  +1.73      240  |   +0.24 1424 |   +1.49  299 |  +20.06  178 |  Texas
 595  Logan Imes                =  +1.73      250  |   +0.73  924 |   +1.00  597 |  +10.72  654 |  Notre Dame
 596  CJ Shaw                   =  +1.73      219  |   +0.27 1390 |   +1.46  320 |  +14.77  392 |  UC Santa Barbara
 597  Niccolo Moretti           =  +1.73      291  |   +1.34  489 |   +0.39 1178 |  +10.59  663 |  Lamar University
 598  Jace Whiting              =  +1.72      218  |   +1.44  426 |   +0.29 1315 |  +10.34  681 |  UTEP
 599  Arne Osojnik              =  +1.72      109  |   -0.02 1703 |   +1.74  186 |   +4.80 1134 |  Northwestern St.
 600  Joshua Dent               =  +1.72      412  |   +1.80  288 |   -0.08 1741 |   +8.08  850 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Derwin Hodge              =  +1.72      160  |   +0.54 1114 |   +1.18  474 |   +4.31 1186 |  South Carolina St.
 602  Jaxon Johnson             =  +1.71      147  |   +1.01  680 |   +0.70  858 |   +9.38  740 |  Utah
 603  Kaden Gumbs               =  +1.71      226  |   +0.96  730 |   +0.75  797 |  +19.51  196 |  Texas St.
 604  Marcus Millender          =  +1.71      302  |   +1.31  503 |   +0.40 1165 |   +9.88  713 |  Georgia
 605  Dorian Finister           =  +1.71      204  |   -0.02 1706 |   +1.73  195 |  +10.18  691 |  Charlotte
 606  Efeosa Oliogu-Elabor      =  +1.71      242  |   +0.83  853 |   +0.88  683 |  +15.56  347 |  George Mason
 607  Max Weisbrod              =  +1.70      340  |   +3.35   22 |   -1.65 3071 |   +4.97 1120 |  NIU
 608  Qayden Samuels            =  +1.70      232  |   +1.82  284 |   -0.12 1792 |   +6.01 1021 |  Alabama
 609  DeMarcus Surratt          =  +1.70      201  |   +0.96  727 |   +0.74  816 |   +0.01 1580 |  Bellarmine
 610  Braydon Hawthorne         =  +1.69      161  |   +1.04  662 |   +0.65  910 |  +11.65  584 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Anthony Ponga             =  +1.69      250  |   +1.30  512 |   +0.39 1174 |   +4.35 1181 |  Cal St. Fullerton
 612  Jayden Tyler              =  +1.69      140  |   +0.54 1110 |   +1.15  495 |   +4.28 1187 |  Youngstown St.
 613  Garret Dutro              =  +1.68      131  |   +0.92  776 |   +0.77  786 |   +2.07 1390 |  Montana
 614  Martin Kheil              =  +1.68      166  |   -0.30 1993 |   +1.99  121 |   +9.80  720 |  Iona
 615  Brooklyn Hicks            =  +1.68      302  |   +0.58 1079 |   +1.10  525 |   +2.39 1360 |  CSUN
 616  Eric Michaels             =  +1.68      237  |   +0.40 1270 |   +1.29  421 |   +4.40 1172 |  American
 617  Tyler Bike                =  +1.68      367  |   +0.33 1338 |   +1.35  385 |   +0.11 1574 |  New Hampshire
 618  Barrington Hargress       =  +1.68      326  |   +0.96  731 |   +0.72  833 |   +5.92 1030 |  Colorado
 619  Koren Johnson             =  +1.68      144  |   +0.18 1499 |   +1.49  300 |   +9.93  709 |  Portland St.
 620  Tristan Vukotic           =  +1.68      106  |   +1.20  573 |   +0.48 1082 |  +13.53  461 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Cord Stansberry           =  +1.67       96  |   +1.05  658 |   +0.63  930 |  +19.18  207 |  Missouri
 622  Finley Bizjack            =  +1.67      249  |   +0.58 1081 |   +1.10  534 |  +15.53  350 |  West Virginia
 623  Chaz Watson               =  +1.67      244  |   +1.40  445 |   +0.27 1339 |   +7.73  869 |  Arkansas St.
 624  Kyle Jorgensen            =  +1.67      321  |   +0.60 1060 |   +1.07  555 |   +5.61 1055 |  Colorado St.
 625  Justin Neely              =  +1.67      183  |   +2.08  192 |   -0.41 2117 |   +9.03  769 |  Colorado
 626  Samis Calderon            =  +1.66      242  |   +0.13 1553 |   +1.54  281 |   +9.60  727 |  Butler
 627  Max Vanlaningham          =  +1.66      112  |   +0.16 1517 |   +1.50  296 |   +3.94 1224 |  Long Beach St.
 628  Connor Igoe               =  +1.66      326  |   -0.10 1796 |   +1.76  179 |   +7.25  914 |  Columbia
 629  Layne Taylor              =  +1.65      383  |   +0.98  703 |   +0.67  883 |   +5.20 1095 |  Arkansas St.
 630  Filip Petkovski           =  +1.65      250  |   +0.72  946 |   +0.94  644 |   +7.36  909 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Michael Phillips II       =  +1.65      134  |   +0.69  972 |   +0.96  622 |  +23.11   96 |  Marquette
 632  Jimmy Oladokun Jr.        =  +1.65      245  |   +0.14 1541 |   +1.51  290 |   +7.54  888 |  Rice
 633  Kobi Pearson              =  +1.65      136  |   +0.52 1137 |   +1.13  508 |  +10.84  649 |  SFA
 634  Mekhi Mason               =  +1.65      364  |   +1.19  576 |   +0.45 1111 |   +8.11  847 |  San Jose St.
 635  Rikus Schulte             =  +1.64      178  |   +1.09  635 |   +0.55 1005 |  +12.93  494 |  Fordham
 636  Myles Rigsby              =  +1.64      247  |   -0.24 1935 |   +1.88  135 |  +11.48  598 |  Tulsa
 637  Owen Freeman              =  +1.64      142  |   +2.22  150 |   -0.58 2294 |  +16.80  293 |  Auburn
 638  Jackson Keith             =  +1.64      226  |   +0.92  781 |   +0.72  834 |  +13.45  466 |  Davidson
 639  Zach Bleshoy              =  +1.63      223  |   +1.67  335 |   -0.03 1681 |   +7.54  887 |  Chattanooga
 640  Magoon Gwath              =  +1.63      217  |   -0.04 1715 |   +1.67  221 |  +14.21  423 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Juslin Bodo Bodo          =  +1.63      150  |   +1.15  601 |   +0.48 1081 |  +18.09  242 |  Baylor
 642  Emmanuel Kanga            =  +1.63      189  |   +0.25 1413 |   +1.38  369 |  +16.33  314 |  George Mason
 643  Denton Forsythe           =  +1.63      137  |   +0.67  992 |   +0.96  625 |  +16.97  287 |  Tulsa
 644  Jaland Lowe               =  +1.63      384  |   +1.83  273 |   -0.21 1898 |  +10.38  680 |  Georgetown
 645  Kyran Tilley              =  +1.62      288  |   +0.21 1460 |   +1.41  353 |   +6.40  975 |  Louisiana Tech
 646  Courterius Scott          =  +1.62      116  |   -0.53 2230 |   +2.15   89 |  +11.90  562 |  SFA
 647  Eric Mahaffey             =  +1.62      176  |   +0.56 1097 |   +1.06  563 |  +14.88  388 |  Cincinnati
 648  Elisee Assui              =  +1.62      239  |   +1.12  616 |   +0.50 1067 |  +13.51  463 |  Florida St.
 649  Terrence Hill Jr.         =  +1.61      284  |   +0.04 1650 |   +1.57  264 |   +7.61  878 |  Tennessee
 650  Josh Pascarelli           =  +1.61      365  |   +0.32 1349 |   +1.30  417 |   +3.58 1251 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Aiden Argabright          =  +1.61      327  |   +0.87  807 |   +0.73  818 |   +7.29  910 |  Richmond
 652  Jordan Frison             =  +1.61      254  |   +1.69  328 |   -0.08 1743 |  +10.67  660 |  Wichita St.
 653  Brewer Carruth            =  +1.60      111  |   -0.10 1797 |   +1.71  206 |   +4.34 1183 |  Southern Miss.
 654  Tariq Francis             =  +1.60      272  |   +1.42  437 |   +0.18 1448 |   +8.44  824 |  Rutgers
 655  Harry Bates               =  +1.60      219  |   +0.29 1369 |   +1.31  410 |   +0.45 1539 |  Denver
 656  Isaiah Sy                 =  +1.60      203  |   -0.14 1836 |   +1.74  185 |  +12.64  519 |  San Diego St.
 657  TJ Nadeau                 =  +1.59      294  |   +1.06  647 |   +0.53 1026 |   +3.79 1236 |  Tulane
 658  Noah Barnett              =  +1.59      303  |   +2.57   92 |   -0.97 2681 |   +0.78 1498 |  Vermont
 659  Will Felton               =  +1.59      211  |   +0.41 1256 |   +1.18  469 |   +7.56  885 |  N.C. A&T
 660  Money Williams            =  +1.59      291  |   +1.20  570 |   +0.38 1182 |   +9.85  714 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Jayden Thomas             =  +1.59      159  |   +0.65 1008 |   +0.94  643 |   +3.19 1290 |  North Dakota
 662  Sam Hughes                =  +1.58      324  |   +0.51 1146 |   +1.07  551 |   +4.25 1190 |  Boston U.
 663  Matas Buteliauskas        =  +1.58       91  |   -0.29 1986 |   +1.87  140 |  +10.11  699 |  Buffalo
 664  Justin Nordin             =  +1.58      126  |   +0.11 1565 |   +1.47  315 |   +0.96 1478 |  Navy
 665  Darrel Yepdo              =  +1.58      163  |   +1.09  632 |   +0.49 1078 |   +4.10 1203 |  Vermont
 666  Jaquay Randolph           =  +1.58      321  |   +1.22  561 |   +0.36 1216 |   +0.49 1533 |  Portland St.
 667  Jake Wilkins              =  +1.57      259  |   +1.19  577 |   +0.38 1187 |   +9.32  743 |  California
 668  Amare Bynum               =  +1.57      351  |   +1.88  256 |   -0.31 2008 |   +7.26  912 |  Ohio St.
 669  Panagiotis Pagonis        =  +1.57      223  |   +0.71  953 |   +0.86  699 |   +3.80 1234 |  Drexel
 670  Paulius Murauskas         =  +1.57      391  |   +0.98  704 |   +0.59  961 |  +11.45  600 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Riccardo Greppi           =  +1.57      169  |   -0.16 1862 |   +1.73  187 |   +0.44 1542 |  Sam Houston
 672  Jamari McDowell           =  +1.57      251  |   +2.17  167 |   -0.60 2321 |  +12.78  509 |  Wake Forest
 673  Dorian Grosber            =  +1.57      420  |   +0.91  784 |   +0.65  903 |   +0.38 1549 |  Northeastern
 674  Jaxson Thompson           =  +1.56      292  |   +1.47  410 |   +0.09 1536 |   +6.17 1005 |  Rice
 675  Rashad King               =  +1.56      418  |   +0.67  994 |   +0.90  671 |   +0.35 1554 |  Northeastern
 676  Zaide Lowery              =  +1.56      198  |   -0.15 1846 |   +1.72  201 |   +8.68  803 |  Dayton
 677  Ian Jackson               =  +1.56      314  |   +0.61 1052 |   +0.95  631 |  +15.20  369 |  St. John's (NY)
 678  Yanis Bamba               =  +1.56      169  |   -0.72 2413 |   +2.28   72 |   -0.34 1608 |  Maine
 679  AJ Levine                 =  +1.55      127  |   +0.42 1238 |   +1.13  503 |   +8.94  777 |  Penn
 680  Jimmie Williams           =  +1.55      202  |   +0.94  755 |   +0.61  944 |   +9.98  706 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Malachi Richmond          =  +1.55      195  |   +1.02  676 |   +0.53 1025 |   -2.74 1848 |  Eastern Wash.
 682  Gavin Sykes               =  +1.55      253  |   +0.21 1469 |   +1.35  389 |  +12.45  533 |  TCU
 683  Davion Hill               =  +1.54      241  |   +2.05  203 |   -0.51 2229 |  +10.74  653 |  San Diego
 684  Renars Sondors            =  +1.54      179  |   +2.10  183 |   -0.56 2272 |  +12.22  544 |  Wyoming
 685  RJ Smith                  =  +1.53      183  |   -0.13 1821 |   +1.67  220 |  +14.27  419 |  UC Santa Barbara
 686  BJ Plummer                =  +1.53      208  |   -0.02 1705 |   +1.55  273 |   -0.39 1611 |  North Florida
 687  Josh Gatete               =  +1.53      189  |   +0.95  737 |   +0.58  970 |   +5.65 1048 |  Air Force
 688  Chase Walker              =  +1.53      191  |   +2.76   60 |   -1.23 2846 |   +8.63  807 |  Illinois St.
 689  Riley Kugel               =  +1.53      261  |   +1.78  295 |   -0.25 1933 |   +7.39  905 |  UCF
 690  Brayden O'Connor          =  +1.53      324  |   -0.08 1773 |   +1.62  248 |  +13.35  469 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Makaih Williams           =  +1.53      173  |   +1.13  609 |   +0.40 1169 |  +15.90  337 |  Grand Canyon
 692  Bruno Alocen              =  +1.52      163  |   +0.31 1351 |   +1.21  455 |   +9.00  775 |  Valparaiso
 693  Adrian Myers              =  +1.52      257  |   +0.43 1230 |   +1.09  541 |   +7.98  856 |  James Madison
 694  Christian Jeffrey         =  +1.52      209  |   -0.70 2393 |   +2.22   81 |   +8.88  784 |  Loyola Chicago
 695  Isaiah Brown              =  +1.52      138  |   +0.95  735 |   +0.56  995 |  +14.00  432 |  Florida
 696  Corey Stephenson          =  +1.52      264  |   +0.19 1486 |   +1.33  401 |  +16.96  289 |  Ole Miss
 697  Jordy Barnes              =  +1.52      287  |   +0.47 1198 |   +1.05  571 |   +3.99 1215 |  Utah Valley
 698  Jelani Hamilton           =  +1.52      229  |   +2.11  181 |   -0.59 2315 |   +5.29 1087 |  Fla. Atlantic
 699  Grayson Grove             =  +1.51      207  |   +1.67  333 |   -0.16 1834 |  +11.46  599 |  Minnesota
 700  Parker Robinson           =  +1.51      123  |   +1.24  539 |   +0.27 1330 |  +20.73  162 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Mark Mitchell             =  +1.51      242  |   +1.55  377 |   -0.04 1685 |  +16.33  313 |  Missouri
 702  Jayden Jones              =  +1.51      187  |   -0.15 1841 |   +1.66  226 |   +1.94 1405 |  Tennessee St.
 703  Davion Hannah             =  +1.51      130  |   -0.22 1914 |   +1.73  194 |  +19.24  205 |  South Carolina
 704  Amarri Monroe             =  +1.50      211  |   +1.76  303 |   -0.26 1950 |  +14.06  429 |  Syracuse
 705  Koree Cotton              =  +1.50      263  |   +0.01 1674 |   +1.48  305 |  +13.87  447 |  DePaul
 706  Michael Zanoni            =  +1.49      368  |   +1.49  399 |   +0.00 1635 |   +3.90 1229 |  Penn
 707  Ahmere Carson             =  +1.49      259  |   +1.03  670 |   +0.47 1096 |   -0.09 1595 |  Green Bay
 708  Kennard Davis Jr.         =  +1.49      294  |   +0.44 1229 |   +1.05  566 |  +13.39  468 |  Missouri
 709  Eli Herbert               =  +1.49      228  |   +1.50  393 |   -0.01 1654 |   +4.53 1158 |  Liberty
 710  Mason Klabo               =  +1.49      251  |   +2.28  141 |   -0.79 2496 |   +7.43  901 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Trent Egbiremolen         =  +1.49      431  |   +1.49  395 |   -0.01 1649 |   +7.23  916 |  Siena
 712  Edwin Suarez Jr.          =  +1.49       96  |   +1.60  361 |   -0.11 1777 |   +6.18 1003 |  Temple
 713  Bubz Alvarez              =  +1.48      187  |   +0.76  904 |   +0.73  830 |   +7.45  899 |  Houston Christian
 714  Lamine Niang              =  +1.48       88  |   +0.24 1428 |   +1.24  440 |  +10.84  648 |  CSUN
 715  Teagan Moore              =  +1.47      279  |   +0.49 1169 |   +0.98  611 |   +3.31 1277 |  Western Ky.
 716  Chuck Bailey III          =  +1.47      240  |   +1.05  654 |   +0.42 1148 |   +9.13  760 |  Delaware
 717  Eli Shetlar               =  +1.47      200  |   +0.26 1404 |   +1.21  456 |   +6.14 1008 |  Drake
 718  Maxim Klitschko           =  +1.47      159  |   +0.83  850 |   +0.64  920 |   +6.35  984 |  East Carolina
 719  M.J. Wardlow              =  +1.47      171  |   +1.55  376 |   -0.08 1740 |   +9.12  761 |  Lamar University
 720  Kajus Kublickas           =  +1.47      268  |   +0.54 1117 |   +0.93  650 |   +1.09 1471 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Tanner Toolson            =  +1.47      294  |   +1.94  233 |   -0.47 2182 |  +13.58  458 |  TCU
 722  Kory Mincy                =  +1.46      286  |   +0.34 1324 |   +1.12  511 |  +12.21  547 |  South Carolina
 723  Malachi Moreno            =  +1.46      281  |   +2.19  156 |   -0.73 2446 |   +6.65  958 |  Kentucky
 724  PJ Haggerty               =  +1.46      323  |   +0.15 1532 |   +1.31  408 |  +10.98  639 |  Texas A&M
 725  David Tubek               =  +1.46      246  |   +0.62 1036 |   +0.83  728 |   -1.97 1777 |  USC Upstate
 726  Kaleb Banks               =  +1.46      153  |   +0.48 1184 |   +0.97  616 |  +12.60  524 |  Tulsa
 727  CJ O'Hara                 =  +1.45      267  |   +0.76  905 |   +0.70  861 |  +10.42  674 |  Wright St.
 728  Chadlyn Traylor           =  +1.45      226  |   +0.96  725 |   +0.49 1076 |  +12.47  531 |  Wright St.
 729  Elijah Price              =  +1.45      299  |   +1.12  620 |   +0.33 1255 |  +10.56  667 |  Nevada
 730  Jadis Jones               =  +1.44      175  |   -0.21 1908 |   +1.65  228 |  +12.08  555 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Todd Brogna               =  +1.44      252  |   -0.01 1698 |   +1.45  328 |   -0.97 1666 |  Merrimack
 732  Elliot Cadeau             =  +1.44      383  |   +0.34 1329 |   +1.10  533 |   +6.57  963 |  Michigan
 733  Lino Mark                 =  +1.44      275  |   +1.35  479 |   +0.08 1553 |   +8.24  836 |  Rutgers
 734  Elijah Moore              =  +1.43      296  |   +1.31  502 |   +0.12 1502 |   +7.60  879 |  McNeese
 735  Davante Hackett           =  +1.43      193  |   +1.22  552 |   +0.21 1411 |   +7.49  895 |  Tennessee Tech
 736  Josiah Sanders            =  +1.43       99  |   +1.33  493 |   +0.10 1527 |   -0.00 1587 |  Montana
 737  RJ Johnson                =  +1.43      277  |   +0.06 1615 |   +1.36  377 |   +7.21  917 |  Mississippi St.
 738  Fynn Lastring             =  +1.43      166  |   +0.64 1021 |   +0.79  759 |   +8.58  808 |  New Mexico
 739  Diego Trejo-Delgado       =  +1.43      163  |   +0.97  711 |   +0.45 1114 |   +2.09 1387 |  Idaho
 740  Michael Mora              =  +1.42      218  |   +0.59 1071 |   +0.83  727 |  +12.80  506 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Jermaine Washington       =  +1.42      260  |   +0.65 1007 |   +0.77  775 |   -2.35 1821 |  New Mexico St.
 742  Alex Dickeson             =  +1.42      284  |   +0.88  800 |   +0.54 1013 |   +6.89  943 |  Colorado
 743  Dominic Eason             =  +1.42      219  |   +1.07  639 |   +0.34 1239 |   +8.18  840 |  Lamar University
 744  Pop Isaacs                =  +1.41      297  |   +0.71  954 |   +0.71  852 |   +8.71  796 |  Oklahoma
 745  Roor Akhuar               =  +1.41      199  |   +0.31 1350 |   +1.10  529 |  +11.25  613 |  Fordham
 746  Rob Lee Jr.               =  +1.41      225  |   +1.05  656 |   +0.36 1215 |   +7.63  876 |  Western Mich.
 747  Aleksa Milenkovic         =  +1.41      127  |   +0.50 1156 |   +0.91  661 |   +3.44 1269 |  California Baptist
 748  Rolyns Aligbe             =  +1.41      174  |   -0.21 1900 |   +1.62  246 |  +15.66  344 |  Xavier
 749  Derrion Reid              =  +1.41      299  |   +0.17 1512 |   +1.24  437 |   +8.93  779 |  Oklahoma
 750  Shane Pendergrass         =  +1.40      153  |   +0.64 1017 |   +0.76  790 |  +17.01  284 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Joey Chammaa              =  +1.40      366  |   +0.77  892 |   +0.63  925 |   +6.93  942 |  San Jose St.
 752  Kai Shinholster           =  +1.40      151  |   +0.48 1183 |   +0.92  656 |   +6.13 1009 |  Minnesota
 753  Louie Semona              =  +1.40      151  |   +1.17  591 |   +0.23 1385 |  +10.38  679 |  Illinois St.
 754  Brant Byers               =  +1.40      232  |   +0.02 1666 |   +1.38  371 |   +6.96  939 |  Penn St.
 755  Rob Dockery               =  +1.40      236  |   +0.23 1448 |   +1.17  483 |   +4.39 1173 |  La Salle
 756  Bubu Benjamin             =  +1.40      260  |   +0.30 1366 |   +1.10  528 |   +6.50  971 |  Old Dominion
 757  Corneilous Williams       =  +1.40      183  |   +2.19  160 |   -0.79 2500 |   +5.32 1081 |  Memphis
 758  Derek Rollins             =  +1.40      127  |   +0.61 1045 |   +0.78  765 |   +1.26 1458 |  Lindenwood
 759  Dellquan Warren           =  +1.40      266  |   +1.18  580 |   +0.21 1406 |   +8.49  817 |  McNeese
 760  Tyler Jackson             =  +1.40      130  |   +0.95  744 |   +0.45 1119 |   -1.23 1688 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Garrett Johnson           =  +1.39      292  |   +1.72  317 |   -0.33 2024 |  +10.40  677 |  South Fla.
 762  Taj Manning               =  +1.39      151  |   +0.39 1279 |   +1.00  598 |  +20.69  163 |  Iowa St.
 763  Quan Lax                  =  +1.39      142  |   +1.41  444 |   -0.02 1668 |   -1.80 1757 |  North Ala.
 764  Kachi Nzeh                =  +1.39      252  |   +0.39 1281 |   +1.00  602 |   +6.50  969 |  Delaware
 765  Jurian Dixon              =  +1.38       96  |   +0.92  779 |   +0.47 1097 |  +23.66   85 |  Virginia
 766  Augustinas Kiudulas       =  +1.38      221  |   -0.09 1786 |   +1.48  308 |   +8.52  813 |  Western Mich.
 767  Jalen Pitre               =  +1.38      141  |   +0.92  773 |   +0.46 1102 |   +3.04 1307 |  Buffalo
 768  Dominik Robinson          =  +1.37      132  |   +1.29  520 |   +0.09 1548 |   +4.35 1182 |  Washington St.
 769  Jeremiah Jackson          =  +1.37      319  |   +1.89  253 |   -0.53 2243 |   +6.68  956 |  Southern Ill.
 770  Kavien Jones              =  +1.37      138  |   +0.37 1299 |   +1.00  600 |   +6.09 1015 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Joaquim Boumtje Boumtje   =  +1.36      231  |   +0.24 1437 |   +1.13  507 |  +11.90  561 |  Duke
 772  Marcus Kell               =  +1.36      265  |   +1.72  316 |   -0.35 2057 |   +8.45  823 |  Furman
 773  Donovan Criss             =  +1.36      145  |   +0.37 1297 |   +0.99  606 |  +13.78  450 |  UTEP
 774  Neiko Mundey              =  +1.36       86  |   +0.72  937 |   +0.64  922 |  +24.92   61 |  Texas A&M
 775  Frankquon Sherman         =  +1.36      199  |   +0.25 1412 |   +1.11  521 |  +14.50  406 |  High Point
 776  AJ Bates                  =  +1.36      133  |   +0.07 1610 |   +1.29  420 |  +22.87   98 |  Utah St.
 777  Halvine Dzellat           =  +1.36      257  |   +0.10 1583 |   +1.26  431 |  +12.59  525 |  Seattle U
 778  Christian Reeves          =  +1.36      109  |   +1.30  510 |   +0.05 1582 |  +16.65  300 |  Kansas
 779  Taj Au-Duke               =  +1.36      331  |   +0.30 1358 |   +1.05  568 |   +9.14  759 |  St. Bonaventure
 780  Ade Popoola               =  +1.36      272  |   +0.85  829 |   +0.51 1052 |  +11.49  597 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Jake Wahlin               =  +1.36      247  |   +0.40 1262 |   +0.95  628 |  +12.46  532 |  BYU
 782  Caleb Foster              =  +1.35      211  |   +0.57 1084 |   +0.78  767 |  +11.55  591 |  Duke
 783  Robert Vaihola            =  +1.35      292  |   +0.39 1273 |   +0.96  623 |   +9.07  766 |  San Jose St.
 784  Alex Lloyd                =  +1.35      117  |   +1.29  521 |   +0.06 1568 |  +19.06  213 |  Florida
 785  Mervedi Miteo             =  +1.34       92  |   +0.94  756 |   +0.41 1155 |  +15.73  341 |  Rutgers
 786  Nils Cooper               =  +1.34      242  |   +0.31 1353 |   +1.03  581 |   +5.72 1044 |  UC Irvine
 787  Luke Moore                =  +1.34      225  |   +0.28 1387 |   +1.07  558 |   -3.58 1932 |  Central Ark.
 788  Jonovan Wilkinson         =  +1.34      181  |   +1.00  688 |   +0.33 1250 |   +7.17  919 |  St. Thomas (MN)
 789  Caleb Sanders             =  +1.34      326  |   +2.68   71 |   -1.34 2914 |   +3.61 1250 |  Tennessee Tech
 790  Kobe McDowell-White       =  +1.33      268  |   +1.47  409 |   -0.14 1808 |   +5.17 1097 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  EJ Horton                 =  +1.33      131  |   -0.77 2455 |   +2.10   99 |   +9.31  744 |  North Texas
 792  Marcus Johnson            =  +1.33      245  |   +1.16  596 |   +0.17 1456 |  +10.66  661 |  South Carolina
 793  Johan Munch               =  +1.33      187  |   +0.82  859 |   +0.50 1053 |  +12.04  556 |  SMU
 794  Billy White III           =  +1.32      222  |   +2.18  164 |   -0.85 2558 |  +11.70  582 |  SMU
 795  Terrence Brown            =  +1.32      296  |   +0.49 1172 |   +0.83  729 |   +7.00  935 |  North Carolina
 796  Promis N'Landu            =  +1.32      199  |   +0.92  774 |   +0.40 1163 |  +18.70  227 |  George Washington
 797  Kam Craft                 =  +1.32      327  |   +1.28  523 |   +0.04 1604 |   +8.28  834 |  Georgia Tech
 798  Arness Lawson             =  +1.31      178  |   +0.78  882 |   +0.53 1027 |  +10.40  678 |  Duquesne
 799  DaKari Spear              =  +1.31      138  |   -1.19 2789 |   +2.50   48 |  +20.58  166 |  Texas Tech
 800  Caden Powell              =  +1.31      190  |   +0.65 1002 |   +0.66  897 |  +13.05  489 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Taylor Bol Bowen          =  +1.31      122  |   +0.91  782 |   +0.39 1173 |  +12.56  527 |  Oregon
 802  Owen Foxwell              =  +1.31      319  |   +0.50 1157 |   +0.81  744 |   +4.76 1141 |  Wisconsin
 803  Cooper Campbell           =  +1.31      251  |   +1.37  471 |   -0.06 1708 |   +3.96 1221 |  Liberty
 804  Reid Cason                =  +1.31      132  |   +0.59 1072 |   +0.72  842 |  +11.84  570 |  UTEP
 805  Kolton Mitchell           =  +1.31      228  |   +1.53  384 |   -0.23 1915 |   +6.99  936 |  Ohio
 806  Parker Friedrichsen       =  +1.30      139  |   +1.00  689 |   +0.30 1294 |   +9.04  767 |  Washington
 807  Kaiden Bailey             =  +1.30      145  |   +0.44 1227 |   +0.86  697 |  +11.67  583 |  Georgia Tech
 808  Trent Mosquera            =  +1.30      287  |   +1.39  452 |   -0.09 1745 |   +5.15 1099 |  Tennessee Tech
 809  JRob Croy                 =  +1.30      203  |   +1.60  356 |   -0.31 2006 |  +15.61  346 |  Arizona St.
 810  Malik Reneau              =  +1.30      207  |   +1.00  687 |   +0.29 1306 |  +16.04  331 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Jacolb Fredson-Cole       =  +1.30      337  |   +1.70  325 |   -0.40 2105 |   +5.23 1091 |  Georgia St.
 812  Troy Plumtree             =  +1.29      139  |   +2.05  204 |   -0.76 2461 |   +0.73 1503 |  Cal Poly
 813  Tanner Davis              =  +1.29      100  |   +1.18  584 |   +0.11 1516 |  +11.26  612 |  Utah Valley
 814  Noah Meeusen              =  +1.29      272  |   +1.23  547 |   +0.06 1571 |  +11.00  637 |  DePaul
 815  Ryan Jackson, Jr.         =  +1.29      110  |   +0.92  778 |   +0.37 1200 |  +12.71  512 |  UTEP
 816  Chris Johnson             =  +1.29      282  |   +1.46  414 |   -0.18 1857 |  +15.20  370 |  Oregon St.
 817  Macon Emory               =  +1.29      174  |   +0.67  993 |   +0.62  937 |  +12.88  499 |  Tulsa
 818  Nathan De Sousa           =  +1.28      169  |   +1.87  265 |   -0.58 2297 |   +8.58  809 |  Gonzaga
 819  Roddie Anderson III       =  +1.28      273  |   +0.11 1571 |   +1.18  477 |  +10.70  655 |  Seton Hall
 820  Shane Cherry              =  +1.27      209  |   +0.94  748 |   +0.33 1253 |   -1.29 1700 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Lachlan Crate             =  +1.27      214  |   -0.12 1810 |   +1.39  361 |  +18.50  233 |  Murray St.
 822  Evan Chatman              =  +1.27      171  |   -0.80 2483 |   +2.07  106 |  +14.58  401 |  Baylor
 823  Devin Williams            =  +1.27      198  |   +0.71  948 |   +0.56 1003 |  +10.91  644 |  Seton Hall
 824  Giannos Xanthopoulos      =  +1.27       99  |   -0.55 2249 |   +1.81  165 |   +3.92 1225 |  New Hampshire
 825  Pharaoh Compton           =  +1.27      130  |   +1.26  530 |   +0.01 1631 |   +7.12  924 |  Oregon
 826  Mike James                =  +1.27      322  |   -0.39 2080 |   +1.65  229 |  +10.58  664 |  South Fla.
 827  Bilal Abdur-Rahman        =  +1.26      156  |   -0.09 1779 |   +1.35  384 |   +0.78 1497 |  Alabama A&M
 828  Ben Waller                =  +1.26      147  |   +1.46  415 |   -0.20 1890 |   +1.93 1407 |  UC Riverside
 829  Deron Rippey Jr.          =  +1.26      110  |   -0.18 1876 |   +1.44  335 |  +17.26  274 |  Duke
 830  Gabriel Landeira          =  +1.26      143  |   +0.77  894 |   +0.49 1069 |  +13.68  455 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Brayden Boe               =  +1.26      151  |   +0.76  902 |   +0.50 1061 |  +23.32   93 |  Utah St.
 832  Christian Martin          =  +1.25      109  |   +0.15 1533 |   +1.11  522 |   +7.04  932 |  Massachusetts
 833  Will Garlock              =  +1.25      172  |   +0.48 1187 |   +0.77  780 |   +5.36 1078 |  Wisconsin
 834  Ven-Allen Lubin           =  +1.24      311  |   +0.70  959 |   +0.54 1016 |  +14.04  431 |  NC State
 835  Darnell Lloyd IV          =  +1.24      167  |   -1.01 2660 |   +2.26   74 |   +7.57  884 |  Boston U.
 836  Tunde Vahlberg Fasasi     =  +1.24      257  |   +0.73  927 |   +0.51 1044 |   +9.89  712 |  New Mexico
 837  Davis Fogle               =  +1.24      340  |   +0.26 1402 |   +0.98  612 |   +6.73  954 |  Gonzaga
 838  Alex Wilkins              =  +1.24      267  |   +1.29  516 |   -0.05 1705 |   +6.01 1020 |  Kentucky
 839  DANIEL.JAMES              =  +1.24      134  |   +0.03 1660 |   +1.21  451 |   +5.95 1026 |  Central Conn. St.
 840  Moussa Konare             =  +1.24      153  |   +0.20 1476 |   +1.04  574 |   +5.00 1116 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Eetu Heinonen             =  +1.24      125  |   +0.06 1616 |   +1.17  480 |  +17.32  272 |  Davidson
 842  Zach Halligan             =  +1.23      148  |   -0.14 1831 |   +1.37  375 |  +10.57  666 |  Akron
 843  London Praytor            =  +1.23      122  |   +0.29 1371 |   +0.94  641 |   +1.98 1397 |  Montana St.
 844  Cole Cloer                =  +1.23      233  |   +0.72  933 |   +0.50 1057 |   +5.14 1102 |  Alabama
 845  Jack Janicki              =  +1.23      104  |   +0.78  881 |   +0.44 1128 |  +13.48  464 |  Wisconsin
 846  Caden Wilkins             =  +1.22      217  |   +1.12  619 |   +0.11 1523 |   +5.80 1037 |  St. Thomas (MN)
 847  Tyrell Ward               =  +1.22       98  |   +1.09  634 |   +0.13 1492 |  +17.47  266 |  VCU
 848  Drayton Jones             =  +1.22      270  |   +0.80  869 |   +0.42 1145 |   +8.71  795 |  Butler
 849  Kayde Dotson              =  +1.22      120  |   +0.24 1425 |   +0.98  613 |   +3.19 1291 |  UC San Diego
 850  Cam Miles                 =  +1.22      326  |   +1.70  323 |   -0.48 2191 |   +1.98 1399 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Lase Olalere              =  +1.22      234  |   +0.10 1576 |   +1.11  518 |   +2.55 1346 |  Charleston So.
 852  Damarien Yates            =  +1.22      116  |   -0.04 1722 |   +1.26  428 |   -1.05 1673 |  North Ala.
 853  Ernas Valauskas           =  +1.21      100  |   +0.43 1231 |   +0.78  770 |  +11.56  589 |  Dartmouth
 854  Kevin Patton Jr.          =  +1.21      201  |   +1.21  569 |   +0.01 1634 |   -5.06 2076 |  Bethune-Cookman
 855  Landon Vanderwarker       =  +1.21      161  |   -0.38 2076 |   +1.59  260 |   +5.95 1025 |  Kent St.
 856  Ty Owens                  =  +1.20      259  |   +1.03  669 |   +0.18 1449 |   +5.01 1112 |  Tennessee Tech
 857  Kaden Johnson             =  +1.20      197  |   +0.07 1609 |   +1.13  502 |   +5.51 1063 |  Eastern Mich.
 858  Dominick Nelson           =  +1.20      292  |   +0.32 1348 |   +0.88  681 |   +2.72 1330 |  Utah Valley
 859  Jameel Brown              =  +1.20      167  |   -0.28 1977 |   +1.48  306 |   +8.63  806 |  Delaware
 860  Khoi Thurmon              =  +1.20      153  |   +0.02 1664 |   +1.17  478 |   +7.58  882 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Cam Scott                 =  +1.19      292  |   +2.17  165 |   -0.98 2684 |   +0.55 1524 |  Temple
 862  Jayden Riley              =  +1.19      104  |   +0.24 1418 |   +0.95  635 |   +3.46 1268 |  SIUE
 863  Luke Gray                 =  +1.19      220  |   +0.49 1167 |   +0.70  859 |   +0.29 1561 |  Oral Roberts
 864  TJ Drain                  =  +1.19      110  |   +1.01  685 |   +0.18 1443 |   +7.91  858 |  Liberty
 865  Tyler Doyle               =  +1.18      328  |   +1.03  671 |   +0.16 1468 |   -4.39 2008 |  Bellarmine
 866  Torian Lee                =  +1.18      111  |   +0.28 1384 |   +0.91  663 |   +9.41  738 |  UC Irvine
 867  Braeden Smith             =  +1.18      381  |   +1.77  298 |   -0.59 2303 |  +10.51  670 |  Notre Dame
 868  Kendall Campbell          =  +1.18      177  |   +0.72  939 |   +0.46 1103 |   +5.85 1035 |  ETSU
 869  Roman Domon               =  +1.18      379  |   +0.45 1215 |   +0.72  837 |  +16.34  311 |  Murray St.
 870  Brock Mendoza             =  +1.17      152  |   +1.21  566 |   -0.04 1683 |   -0.98 1668 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Braeden Carrington        =  +1.17      310  |   +0.52 1139 |   +0.66  901 |   +4.38 1176 |  Wisconsin
 872  Anthony Nimani            =  +1.17      246  |   +0.40 1263 |   +0.77  781 |   +5.59 1056 |  Cornell
 873  Josh Omojafo              =  +1.17      233  |   +1.16  595 |   +0.01 1628 |  +10.05  703 |  South Fla.
 874  Darren Buchanan Jr.       =  +1.17      259  |   +0.36 1306 |   +0.81  743 |   +7.43  900 |  Rutgers
 875  Trey Pearson              =  +1.17      111  |   -0.01 1694 |   +1.18  471 |  +18.97  218 |  High Point
 876  Isaac Hawkins             =  +1.17      161  |   +1.37  467 |   -0.20 1879 |   +4.51 1160 |  Utah Valley
 877  Miles Rubin               =  +1.17      240  |   +0.64 1016 |   +0.53 1030 |   +7.49  893 |  Tennessee
 878  Goc Malual                =  +1.17       83  |   -1.34 2886 |   +2.51   47 |  +12.33  537 |  Colorado
 879  Timothy Bollin            =  +1.16      255  |   -0.06 1741 |   +1.22  445 |   +2.37 1362 |  Brown
 880  Cameron Lomax             =  +1.16      117  |   +2.04  208 |   -0.88 2595 |  +16.09  327 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Sam Brown                 =  +1.16      348  |   +0.86  820 |   +0.30 1301 |  +11.41  605 |  Davidson
 882  Hayden Tibbits            =  +1.16      407  |   +1.56  373 |   -0.40 2104 |   +4.19 1193 |  St. Thomas (MN)
 883  Jonathan Sanderson        =  +1.16      186  |   +1.10  629 |   +0.06 1575 |  +10.33  683 |  Notre Dame
 884  Miles Byrd                =  +1.16      342  |   -0.18 1882 |   +1.34  396 |   +8.31  830 |  Providence
 885  Andreas Holst             =  +1.15       98  |   +1.82  283 |   -0.67 2378 |   +4.18 1197 |  FIU
 886  Rytis Petraitis           =  +1.15       86  |   +0.52 1136 |   +0.62  935 |  +12.86  501 |  New Mexico
 887  Adrian Wooley             =  +1.15      324  |   +1.37  470 |   -0.22 1906 |   +5.37 1076 |  Louisville
 888  Jerrin Samuel             =  +1.14      133  |   +0.20 1475 |   +0.95  632 |  +11.16  621 |  Furman
 889  Conrad Luczynski          =  +1.14      132  |   +0.88  804 |   +0.27 1340 |   -2.26 1807 |  Central Mich.
 890  Davian Williams           =  +1.14      193  |   +0.11 1575 |   +1.04  577 |  -10.81 2587 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Ryan Beasley              =  +1.14      368  |   +0.72  932 |   +0.42 1147 |   +4.73 1144 |  Washington
 892  Gicarri Harris            =  +1.14      235  |   +1.35  478 |   -0.22 1903 |   +6.79  948 |  Purdue
 893  Jasen Green               =  +1.14      184  |   +1.20  571 |   -0.06 1716 |   +5.35 1079 |  Creighton
 894  Bryce Slay                =  +1.14      321  |   +0.66  996 |   +0.47 1090 |   +6.46  973 |  Marshall
 895  Oskar Giltay              =  +1.13      145  |   -0.46 2159 |   +1.60  256 |  +12.41  534 |  UConn
 896  Jayson Petty              =  +1.13      261  |   -0.06 1733 |   +1.19  464 |   -3.36 1908 |  Central Mich.
 897  Sin'Cere Jones            =  +1.13       87  |   +0.05 1635 |   +1.08  543 |  +18.85  223 |  Virginia Tech
 898  Gavin Ripp                =  +1.13      287  |   +0.39 1277 |   +0.74  807 |   +5.97 1024 |  Pacific
 899  Marqus Marion             =  +1.13      233  |   +0.38 1286 |   +0.75  801 |   +2.29 1371 |  ETSU
 900  Ian Platteeuw             =  +1.13      292  |   -0.21 1902 |   +1.34  395 |  +11.74  576 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Denis Badalau             =  +1.13      112  |   +0.02 1671 |   +1.11  519 |  +10.41  676 |  Towson
 902  Trevon Lewis              =  +1.13      119  |   +0.40 1265 |   +0.73  831 |   -9.41 2460 |  Texas Southern
 903  Dax Hall                  =  +1.13      173  |   +1.94  231 |   -0.82 2526 |  +12.33  536 |  New Mexico
 904  Kenyon Giles              =  +1.12      294  |   +1.43  428 |   -0.31 2005 |  +10.49  672 |  Wichita St.
 905  Anton Bonke               =  +1.12      132  |   -0.09 1777 |   +1.21  449 |  +16.02  333 |  Michigan St.
 906  Brian Harris              =  +1.12       98  |   +0.41 1250 |   +0.71  846 |   +4.50 1161 |  South Carolina St.
 907  Colin White               =  +1.12      108  |   +0.28 1377 |   +0.84  720 |  +10.76  652 |  Akron
 908  Khaafiq Myers             =  +1.12      300  |   +0.56 1094 |   +0.56  997 |   +5.86 1034 |  Saint Joseph's
 909  Keoni Sacco               =  +1.12       85  |   +1.30  513 |   -0.18 1862 |  +13.27  473 |  Saint Joseph's
 910  Vaughn Weems              =  +1.11      278  |   +0.86  823 |   +0.25 1358 |  +10.05  702 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Kameron Foman             =  +1.11      262  |   +0.57 1090 |   +0.55 1010 |   -6.24 2184 |  Chicago St.
 912  Thomas Bassong            =  +1.11      227  |   +0.47 1201 |   +0.64  917 |   +8.47  819 |  Mississippi St.
 913  Lathan Sommerville        =  +1.11      188  |   +1.35  481 |   -0.24 1930 |   +5.61 1054 |  Washington
 914  Beckett Currie            =  +1.11      313  |   +0.79  876 |   +0.32 1272 |   +0.18 1569 |  Lafayette
 915  Tamiel Green              =  +1.11      149  |   +0.88  805 |   +0.23 1378 |   -0.47 1623 |  Northern Ariz.
 916  Kaden House               =  +1.11      231  |   +1.10  627 |   +0.01 1632 |   +4.54 1157 |  Maryland
 917  Justin Román              =  +1.11      202  |   -0.00 1686 |   +1.11  520 |   +4.36 1180 |  FIU
 918  Boubacar Djigo            =  +1.11      112  |   +0.35 1313 |   +0.75  795 |  +11.06  630 |  Marshall
 919  Vincent Delano            =  +1.11      214  |   +0.94  752 |   +0.17 1461 |   -5.21 2097 |  Northern Colo.
 920  Jaylen Alexander          =  +1.11      217  |   -1.14 2761 |   +2.25   75 |   +0.39 1546 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Trevor Mullin             =  +1.11      344  |   +0.86  828 |   +0.25 1363 |   -3.31 1905 |  Yale
 922  Dylan Williamson          =  +1.10      293  |   +0.34 1328 |   +0.77  785 |  +11.89  564 |  Rhode Island
 923  Rashaud Marshall          =  +1.10      187  |   -0.21 1907 |   +1.32  406 |   +0.22 1567 |  Austin Peay
 924  Arrinten Page             =  +1.10      214  |   +0.61 1055 |   +0.49 1070 |   +8.19  839 |  Providence
 925  Ruben Dominguez           =  +1.10      215  |   -0.33 2020 |   +1.43  339 |  +14.37  413 |  Xavier
 926  Nick Townsend             =  +1.10      381  |   +0.74  920 |   +0.36 1211 |   +8.12  846 |  Stanford
 927  Jahmere Tripp             =  +1.10      220  |   +1.23  550 |   -0.12 1795 |  +13.32  471 |  Rhode Island
 928  Ronnie Harrison           =  +1.10      267  |   +0.76  896 |   +0.34 1244 |   +0.99 1476 |  Washington St.
 929  Jaxon Prunty              =  +1.10      130  |   +0.83  856 |   +0.27 1329 |   -1.09 1676 |  Western Caro.
 930  Beau Billingsley          =  +1.10      134  |   -0.43 2120 |   +1.53  286 |   +0.91 1483 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Emmanuel Okorafor         =  +1.10      113  |   +0.87  810 |   +0.23 1387 |  +10.42  675 |  Wichita St.
 932  Zach Philipkoski          =  +1.10      319  |   +1.11  624 |   -0.01 1659 |   +9.07  764 |  St. Bonaventure
 933  Nino Carter-Smith         =  +1.10      111  |   +0.86  822 |   +0.24 1376 |   +7.93  857 |  NIU
 934  Damon Howard Jr           =  +1.09       90  |   -0.38 2075 |   +1.47  310 |  +11.95  560 |  Tennessee St.
 935  Karim Rtail               =  +1.09      179  |   +2.55   95 |   -1.46 2991 |   +3.52 1261 |  Campbell
 936  Javan Simmons             =  +1.09      240  |   +0.97  716 |   +0.12 1507 |   +5.34 1080 |  Ohio
 937  Elijah Jones              =  +1.09      216  |   +0.08 1598 |   +1.01  594 |  +13.90  441 |  George Mason
 938  RaSheed Jones             =  +1.09      174  |   +0.77  890 |   +0.32 1278 |   +8.41  827 |  Rutgers
 939  Cavin Holden              =  +1.09      265  |   +1.24  538 |   -0.15 1828 |   -1.92 1768 |  Montana St.
 940  Mouhamed Sylla            =  +1.09      197  |   +0.96  723 |   +0.13 1499 |  +14.79  389 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Michael Marcus Jr.        =  +1.08      101  |   +0.87  817 |   +0.22 1396 |  +18.25  238 |  George Mason
 942  Kanaan Carlyle            =  +1.08      334  |   +1.06  645 |   +0.02 1614 |   +3.16 1292 |  Fla. Atlantic
 943  Benicio Leons             =  +1.08      187  |   +0.43 1234 |   +0.66  900 |   -2.99 1870 |  Stonehill
 944  Luke Laczkowski           =  +1.08       88  |   +0.21 1467 |   +0.88  685 |  +15.64  345 |  Saint Louis
 945  Jaylen Benard             =  +1.08      323  |   +1.00  695 |   +0.09 1547 |   +0.53 1526 |  Longwood
 946  Ryan Mela                 =  +1.08      213  |   +0.38 1284 |   +0.70  862 |   +5.19 1096 |  Providence
 947  Isaiah Henry              =  +1.08      329  |   +0.86  824 |   +0.22 1393 |   -3.56 1928 |  Queens (NC)
 948  Jake DiMichele            =  +1.08      193  |   +0.93  767 |   +0.15 1472 |  +11.03  634 |  Duquesne
 949  Brandon Jennings          =  +1.08      245  |   +1.79  291 |   -0.71 2416 |   +8.80  790 |  VCU
 950  Jonathan Griman           =  +1.08      125  |   +0.38 1287 |   +0.69  864 |   +8.29  832 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Martay Barnes             =  +1.07      164  |   +0.41 1248 |   +0.66  891 |  +13.12  484 |  Florida St.
 952  Peyton McCollum           =  +1.07      139  |   +1.53  385 |   -0.46 2163 |  +16.32  317 |  Iowa
 953  Keelan Steele             =  +1.07      108  |   +0.63 1033 |   +0.45 1120 |   +4.14 1201 |  Mercer
 954  Malik Mack                =  +1.07      368  |   +0.61 1046 |   +0.46 1107 |   +7.16  921 |  Providence
 955  Luka Savanovic            =  +1.07      105  |   +0.89  794 |   +0.18 1445 |   +5.01 1113 |  Campbell
 956  Ben Defty                 =  +1.07      192  |   -0.01 1691 |   +1.07  553 |  +14.25  420 |  Arizona St.
 957  Justin Begg               =  +1.07      226  |   +0.71  951 |   +0.35 1224 |   -3.46 1918 |  Sam Houston
 958  Ishan Sharma              =  +1.06      324  |   +1.49  402 |   -0.43 2132 |   +8.70  800 |  Saint Louis
 959  Sage Mateo                =  +1.06       82  |   +0.71  957 |   +0.35 1226 |   +9.70  722 |  Cornell
 960  Peyton Marshall           =  +1.06      109  |   +0.92  769 |   +0.14 1489 |  +13.16  482 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Xabi Lopez                =  +1.06       97  |   +1.41  443 |   -0.35 2049 |   +4.77 1139 |  Abilene Christian
 962  Jamarion Batemon          =  +1.05      247  |   +0.62 1037 |   +0.43 1135 |  +16.03  332 |  Iowa St.
 963  Kamden McGilveary         =  +1.05      141  |   +1.20  572 |   -0.15 1819 |   -2.10 1790 |  Ball St.
 964  Triston Wilson            =  +1.05      316  |   +1.36  473 |   -0.32 2016 |   -3.47 1919 |  Presbyterian
 965  Kruz McClure              =  +1.05      221  |   -1.07 2709 |   +2.12   95 |  +13.93  439 |  DePaul
 966  Nedas Raupelis            =  +1.05      183  |   +0.76  901 |   +0.29 1316 |  +10.89  645 |  Rhode Island
 967  Marcis Ponder             =  +1.04      216  |   +0.89  793 |   +0.16 1469 |  +13.80  449 |  Florida St.
 968  Tristian Ford             =  +1.04      302  |   +2.12  179 |   -1.08 2765 |   +6.17 1004 |  Dayton
 969  Erik Makke                =  +1.04      245  |   +1.60  357 |   -0.56 2275 |   +3.76 1238 |  SFA
 970  Austin Parks              =  +1.04      248  |   +0.36 1303 |   +0.68  876 |   +2.26 1372 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Zoom Diallo               =  +1.03      282  |   +0.26 1396 |   +0.77  779 |   +6.24  996 |  Kentucky
 972  Mohammad Habhab           =  +1.03      302  |   -0.06 1731 |   +1.09  538 |   +4.37 1178 |  Eastern Mich.
 973  Jaylen Smith              =  +1.03      351  |   +1.12  614 |   -0.09 1753 |   +3.04 1305 |  Kansas City
 974  Jackson Rasmussen         =  +1.02       95  |   +0.48 1182 |   +0.54 1015 |  +19.98  180 |  Oregon St.
 975  Curtis Williams Jr.       =  +1.02      237  |   +0.29 1367 |   +0.73  826 |  +14.34  415 |  High Point
 976  Amarion Dickerson         =  +1.02      229  |   +1.22  553 |   -0.20 1893 |   +7.83  865 |  Grand Canyon
 977  Amael L'Etang             =  +1.02      280  |   +0.63 1034 |   +0.39 1172 |   +6.12 1012 |  Dayton
 978  Jemai Lake                =  +1.02      151  |   +0.96  720 |   +0.05 1580 |  +17.48  265 |  Oregon St.
 979  Jalen Vazquez             =  +1.02      228  |   +0.95  739 |   +0.07 1564 |   +3.90 1228 |  Lehigh
 980  Cade Norris               =  +1.02      283  |   +1.37  462 |   -0.36 2058 |   -0.18 1600 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Jabez Jenkins             =  +1.02      247  |   -0.53 2231 |   +1.55  278 |   +4.05 1211 |  Belmont
 982  Austin Swartz             =  +1.02      296  |   -0.04 1720 |   +1.06  564 |   +5.27 1089 |  Creighton
 983  Montana Wheeler           =  +1.01      155  |   +1.08  638 |   -0.06 1713 |   +3.91 1226 |  Kansas St.
 984  Dylan Darling             =  +1.01      323  |   -0.81 2493 |   +1.82  160 |  +10.02  705 |  Grand Canyon
 985  Jalen Wilson              =  +1.01      159  |   -0.42 2107 |   +1.43  343 |   -3.20 1895 |  UNI
 986  Kameron Taylor            =  +1.01      321  |   +1.77  296 |   -0.76 2471 |  +12.09  553 |  Florida St.
 987  B.J. Edwards              =  +1.01      303  |   +0.68  983 |   +0.33 1257 |   +7.42  902 |  Oklahoma
 988  Tylen Riley               =  +1.01      196  |   +0.48 1191 |   +0.53 1024 |  +11.83  571 |  Cincinnati
 989  CJ Luster                 =  +1.01      272  |   +1.88  255 |   -0.88 2585 |   +7.68  872 |  UNCW
 990  Alonzo Dodd               =  +1.01      266  |   +1.10  628 |   -0.09 1757 |   -5.14 2085 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Tama Isaac                =  +1.01      242  |   +0.28 1382 |   +0.73  825 |   +4.44 1167 |  UC Irvine
 992  Max Pikaar                =  +1.00      302  |   +1.47  412 |   -0.46 2175 |   +6.14 1007 |  Southern Ill.
 993  Dallas Gardner            =  +1.00      408  |   +0.53 1126 |   +0.47 1085 |   +0.33 1557 |  Ga. Southern
 994  Arturo Dean               =  +1.00      289  |   +0.76  897 |   +0.24 1369 |   +4.60 1153 |  UCF
 995  Kobi Williams             =  +1.00      216  |   +1.17  593 |   -0.16 1840 |  +10.20  690 |  Tulsa
 996  Brice Dessert             =  +1.00      206  |   +0.70  963 |   +0.31 1289 |  +14.56  402 |  LSU
 997  Andrew Osasuyi            =  +1.00      110  |   +0.23 1440 |   +0.77  782 |  +12.54  529 |  Georgia
 998  Salim London              =  +1.00      351  |   +0.71  952 |   +0.29 1312 |   +1.85 1414 |  UAB
 999  Nigel James Jr.           =  +1.00      304  |   -1.03 2672 |   +2.03  114 |  +15.42  356 |  Marquette
1000  Kenyon DeMuynck           =  +0.99      215  |   +0.94  757 |   +0.06 1574 |   -5.72 2143 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Caden Pierce              =  +0.99      255  |   +0.54 1112 |   +0.45 1117 |   +5.37 1075 |  Purdue
1002  Isaiah Johnson-Arigu      =  +0.99      261  |   +1.87  263 |   -0.88 2592 |   -4.13 1976 |  UNI
1003  Tyus Parrish-Tillman      =  +0.99      211  |   -0.08 1768 |   +1.07  556 |   -0.76 1646 |  UC Riverside
1004  LeJuan Watts              =  +0.99      322  |   +1.22  554 |   -0.24 1923 |   +4.22 1192 |  Washington
1005  Julien Gomez              =  +0.98      184  |   +0.54 1121 |   +0.45 1118 |   +7.04  931 |  Western Mich.
1006  Dontrez Williams          =  +0.98      233  |   +0.24 1426 |   +0.74  810 |   +2.87 1321 |  UNLV
1007  Uzziah Buntyn             =  +0.98      192  |   +1.03  668 |   -0.05 1700 |   +5.07 1108 |  NIU
1008  Solomon Ominu             =  +0.98      147  |   +0.21 1468 |   +0.77  777 |   -4.92 2063 |  LSU New Orleans
1009  Jalen Haralson            =  +0.97      181  |   +1.22  560 |   -0.24 1929 |   +5.03 1110 |  Tennessee
1010  Jaquan Womack             =  +0.97      296  |   +0.64 1013 |   +0.32 1269 |   +7.06  930 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Kai Rogers                =  +0.97      194  |   -0.26 1956 |   +1.23  443 |   +6.39  978 |  Oklahoma
1012  Will Shaver               =  +0.97      218  |   +0.17 1511 |   +0.80  753 |   +0.52 1528 |  Samford
1013  Devin Vanterpool          =  +0.96      116  |   +0.05 1636 |   +0.92  659 |  +11.42  604 |  Providence
1014  Ponce James               =  +0.96      221  |   -1.24 2822 |   +2.21   83 |   +6.19 1001 |  N.C. A&T
1015  Shane Kirker              =  +0.96      221  |   +1.23  548 |   -0.27 1953 |   -6.81 2230 |  Mercyhurst
1016  Diing Maiwen              =  +0.96       95  |   +0.34 1330 |   +0.62  934 |   +2.37 1363 |  FDU
1017  Elton James               =  +0.96      136  |   +0.69  974 |   +0.27 1336 |   +3.20 1289 |  Ga. Southern
1018  Chansey Willis Jr.        =  +0.96      286  |   +0.79  878 |   +0.17 1453 |   +1.54 1435 |  Kent St.
1019  Emmanuel Innocenti        =  +0.95      179  |   +0.70  961 |   +0.26 1356 |   +8.86  787 |  Arizona St.
1020  Connor Dubsky             =  +0.95      219  |   +2.03  213 |   -1.09 2773 |   -1.79 1755 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Hayden Jones              =  +0.94      136  |   +0.25 1410 |   +0.69  865 |   +2.68 1339 |  Wisconsin
1022  Massamba Diop             =  +0.94      238  |   +1.31  501 |   -0.37 2075 |   +8.71  797 |  Gonzaga
1023  Lance Waddles             =  +0.94      355  |   +1.81  285 |   -0.87 2578 |   -0.40 1615 |  Campbell
1024  Marqui Worthy             =  +0.94      264  |   +1.50  394 |   -0.56 2278 |   +7.86  861 |  San Diego
1025  Aidan Cammann             =  +0.93      169  |   +0.61 1048 |   +0.32 1273 |  +11.07  629 |  Stanford
1026  Preston Fowler            =  +0.93      301  |   +1.69  327 |   -0.76 2473 |   +6.36  982 |  James Madison
1027  Isaiah Williams           =  +0.93      133  |   +0.33 1333 |   +0.60  951 |  +10.13  696 |  Wright St.
1028  Matthieu Biembongo        =  +0.93      114  |   -0.92 2576 |   +1.85  151 |   -0.95 1664 |  Western Ill.
1029  Isaiah Lewis              =  +0.93      148  |   -0.09 1775 |   +1.02  590 |   -0.81 1655 |  A&M-Corpus Christi
1030  Gregory Dunson Jr         =  +0.93      144  |   +0.83  848 |   +0.10 1530 |   +5.63 1051 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Oliver Junker             =  +0.92      109  |   +0.48 1186 |   +0.44 1123 |   -0.46 1621 |  North Dakota St.
1032  John Carter               =  +0.92      210  |   -0.62 2317 |   +1.54  279 |  +11.82  572 |  Davidson
1033  Justin Kirby              =  +0.92      228  |   +0.08 1602 |   +0.85  711 |   +6.25  993 |  Miami (OH)
1034  Grant Neal                =  +0.92      160  |   +0.46 1204 |   +0.46 1108 |   -3.17 1890 |  Bellarmine
1035  Jackson Holt              =  +0.92      171  |   +0.32 1344 |   +0.60  950 |   -2.21 1803 |  Eastern Ky.
1036  EJ Vernon                 =  +0.92      175  |   -0.65 2352 |   +1.57  266 |   +6.39  977 |  Boston U.
1037  Samson Aletan             =  +0.92       91  |   -0.55 2253 |   +1.47  312 |  +12.91  497 |  Providence
1038  Anton Strelnikov          =  +0.92      158  |   +0.65 1010 |   +0.27 1337 |   +5.09 1104 |  Dartmouth
1039  Ariik Mawien              =  +0.91       84  |   +0.85  832 |   +0.07 1565 |   +1.71 1428 |  Northern Colo.
1040  Dallas Washington         =  +0.91      143  |   +0.17 1509 |   +0.74  808 |   -0.23 1604 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Marley Zeller             =  +0.91      132  |   +0.32 1346 |   +0.59  955 |   +3.95 1223 |  Cal St. Fullerton
1042  Kristian Gonzalez         =  +0.91      242  |   +0.63 1026 |   +0.28 1319 |   +0.23 1566 |  Idaho
1043  JaQualon "JQ" Roberts     =  +0.91      148  |   +0.35 1310 |   +0.56 1004 |  +13.20  480 |  Davidson
1044  Logan Duncomb             =  +0.91      312  |   +1.96  227 |   -1.05 2742 |  +11.36  607 |  Notre Dame
1045  KJ Cochran                =  +0.91       89  |   +1.37  469 |   -0.46 2169 |   +8.00  853 |  Santa Clara
1046  Pace Prosser              =  +0.91      454  |   +1.70  324 |   -0.79 2497 |   +5.94 1029 |  Siena
1047  Onyx Nnani                =  +0.91      293  |   -0.29 1983 |   +1.20  461 |   -4.25 1992 |  Bryant
1048  Buddy Hammer Jr.          =  +0.91      133  |   +0.03 1653 |   +0.87  692 |   +9.60  728 |  Akron
1049  Ali Assran                =  +0.90      134  |   -0.08 1762 |   +0.98  614 |   -1.97 1776 |  Cal Poly
1050  Dylan James               =  +0.90      268  |   -0.45 2136 |   +1.34  391 |  +17.94  246 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Dallas Thomas             =  +0.90      221  |   +0.36 1304 |   +0.54 1020 |   +3.97 1219 |  Clemson
1052  Lazar Milosevic           =  +0.90      201  |   +2.04  210 |   -1.15 2806 |   +0.54 1525 |  Longwood
1053  Khalil London             =  +0.89      239  |   +0.88  801 |   +0.02 1621 |  -12.64 2723 |  ULM
1054  Kris Keinys               =  +0.89      136  |   +0.39 1280 |   +0.51 1051 |   +8.67  804 |  Houston Christian
1055  Jaylin Stewart            =  +0.89      113  |   +1.39  451 |   -0.50 2209 |   +6.27  992 |  SMU
1056  Fabian Flores             =  +0.89      169  |   -0.18 1877 |   +1.07  557 |  +13.46  465 |  DePaul
1057  Trevon Payton             =  +0.89      254  |   -0.75 2432 |   +1.64  238 |   -0.88 1657 |  Bradley
1058  Josh Bowman               =  +0.89      101  |   +1.23  540 |   -0.35 2041 |   +8.50  816 |  Chattanooga
1059  Baron Walker              =  +0.89       87  |   +0.26 1408 |   +0.63  927 |   +8.43  825 |  Butler
1060  LA Pratt                  =  +0.88      345  |   +0.93  761 |   -0.05 1693 |   -1.14 1677 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Rene D'Amelio             =  +0.88      181  |   -0.14 1829 |   +1.02  587 |   +0.30 1560 |  California Baptist
1062  Jason Clarke Jr.          =  +0.88      176  |   +0.42 1244 |   +0.46 1100 |   +1.41 1445 |  IU Indy
1063  D.J. Wagner               =  +0.88      274  |   +0.68  982 |   +0.20 1426 |   +4.18 1198 |  Maryland
1064  Madden Collins            =  +0.87      356  |   +1.72  315 |   -0.84 2548 |   +0.30 1559 |  American
1065  Maximo Adams              =  +0.87      251  |   -0.81 2495 |   +1.69  210 |   +6.55  964 |  North Carolina
1066  Obinna Ekezie Jr.         =  +0.87      155  |   +0.40 1266 |   +0.47 1087 |   +7.64  875 |  Louisville
1067  Al Amadou                 =  +0.87       99  |   +1.40  447 |   -0.53 2242 |   -7.50 2298 |  Milwaukee
1068  Jalin Holland             =  +0.87      243  |   -0.51 2206 |   +1.38  368 |   +5.78 1039 |  Colorado
1069  Hank Alvey                =  +0.87      258  |   +0.47 1196 |   +0.40 1167 |   +2.17 1379 |  Lehigh
1070  Dai Dai Ames              =  +0.87      231  |   +0.60 1064 |   +0.27 1332 |   +5.20 1093 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Cooper Haynes             =  +0.87      103  |   +0.15 1529 |   +0.71  843 |   +6.95  941 |  Belmont
1072  Adriel Nyorha             =  +0.86      338  |   +0.79  879 |   +0.08 1554 |   +4.80 1133 |  Pacific
1073  Sam Orme                  =  +0.86      213  |   +0.22 1457 |   +0.64  916 |  +11.71  581 |  Nebraska
1074  Bo Ogden                  =  +0.86      131  |   +0.03 1657 |   +0.83  732 |  +20.45  169 |  Texas
1075  Isaiah Mbeng              =  +0.86      203  |   +0.63 1032 |   +0.24 1377 |   -1.30 1701 |  Elon
1076  Antoine Lorick III        =  +0.86      214  |   +0.18 1502 |   +0.68  877 |   +0.14 1570 |  Buffalo
1077  Donovan Williams Jr.      =  +0.85      111  |   +1.63  347 |   -0.78 2491 |  +14.75  394 |  Georgia
1078  Caleb Steger              =  +0.85       97  |   +0.83  851 |   +0.02 1615 |  +14.89  386 |  Texas St.
1079  William Whorton           =  +0.85      110  |   +0.99  702 |   -0.14 1807 |   +7.03  933 |  Memphis
1080  Zach Clemence             =  +0.85      225  |   +0.75  912 |   +0.10 1528 |  +11.44  601 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Elijah Mahi               =  +0.85      278  |   +0.94  753 |   -0.09 1755 |   +5.79 1038 |  Santa Clara
1082  Yonatan Levy              =  +0.84      189  |   +0.60 1062 |   +0.25 1367 |   +4.98 1118 |  Chattanooga
1083  Roddy Gayle Jr.           =  +0.84      286  |   +0.11 1567 |   +0.73  820 |   +3.90 1230 |  Michigan
1084  Korbin Dixon              =  +0.84       98  |   -0.42 2106 |   +1.26  430 |   +2.06 1392 |  Elon
1085  Darius Bivins             =  +0.84      312  |   +0.91  787 |   -0.07 1726 |   +6.95  940 |  Saint Mary's (CA)
1086  Johnny Kinziger           =  +0.83      346  |   +1.00  686 |   -0.17 1849 |   +4.15 1200 |  Illinois St.
1087  Jordan Watford            =  +0.83      354  |   +1.99  218 |   -1.16 2813 |   -3.22 1896 |  Queens (NC)
1088  Chendall Weaver           =  +0.83      191  |   +0.42 1240 |   +0.41 1152 |  +14.44  410 |  Houston
1089  Milhan Charles            =  +0.83      131  |   +0.51 1150 |   +0.33 1264 |   +6.31  987 |  Fla. Atlantic
1090  RJ Jones                  =  +0.83      151  |   +0.54 1123 |   +0.30 1303 |   +2.40 1359 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Aidan Hadaway             =  +0.83      161  |   -0.62 2321 |   +1.45  325 |   -1.24 1690 |  Green Bay
1092  Rory Hawke                =  +0.83       94  |   +1.31  507 |   -0.48 2193 |  +13.56  460 |  Saint Mary's (CA)
1093  Drae Vasser               =  +0.82      121  |   +0.45 1224 |   +0.38 1192 |   +2.64 1342 |  Eastern Ky.
1094  Adam Harakow              =  +0.82      237  |   +0.12 1559 |   +0.71  850 |   +6.44  974 |  Western Mich.
1095  Devin Royal               =  +0.82      341  |   +0.26 1403 |   +0.56 1002 |   +7.85  863 |  Villanova
1096  Sir Issac Herron          =  +0.82      108  |   +0.24 1430 |   +0.58  973 |   +2.72 1333 |  Temple
1097  Chris Riddle              =  +0.82       92  |   +0.93  763 |   -0.11 1783 |   +1.18 1462 |  Toledo
1098  Eternity Eguagie          =  +0.82      221  |   +1.27  526 |   -0.45 2157 |   +6.05 1017 |  Rice
1099  Dusan Makitan             =  +0.81      271  |   +1.46  418 |   -0.65 2359 |   +5.14 1101 |  Ohio
1100  Dhani Miller              =  +0.81      251  |   -0.19 1886 |   +1.00  599 |   +1.76 1422 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Ladji Coulibaly           =  +0.81      115  |   +0.22 1453 |   +0.59  959 |  +12.87  500 |  Seattle U
1102  Kamari Jones              =  +0.81      111  |   +0.24 1434 |   +0.57  977 |   -3.71 1943 |  LIU
1103  HARRY.BEAUCHAMP           =  +0.81       99  |   +0.18 1493 |   +0.63  932 |   -1.52 1729 |  Central Ark.
1104  Jonathan Moss             =  +0.81      162  |   +0.30 1363 |   +0.51 1043 |   +4.07 1206 |  App State
1105  Walter Campbell           =  +0.81      114  |   -0.08 1771 |   +0.89  674 |   -2.46 1831 |  LSU New Orleans
1106  Aginaldo Neto             =  +0.81      351  |   +0.74  918 |   +0.07 1566 |   +8.20  838 |  Boise St.
1107  Kaleb Glenn               =  +0.81      156  |   -0.38 2079 |   +1.19  465 |  +13.09  487 |  Michigan St.
1108  Jacob Dar                 =  +0.81      288  |   +0.34 1322 |   +0.46 1098 |   +3.35 1275 |  Rice
1109  Cobi Campbell             =  +0.80       88  |   +1.52  386 |   -0.72 2425 |   +6.32  985 |  Liberty
1110  Luke Winkel               =  +0.80      264  |   +0.66  999 |   +0.14 1486 |   +0.60 1516 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Antione West              =  +0.80      295  |   +0.50 1161 |   +0.30 1293 |   +5.51 1062 |  Purdue
1112  Jasai Miles               =  +0.80      343  |   +0.39 1271 |   +0.40 1161 |   +1.95 1403 |  LMU (CA)
1113  Brock McClure             =  +0.80       95  |   +1.18  586 |   -0.38 2083 |   +9.85  715 |  Southern Ill.
1114  Douglas Langford          =  +0.79      207  |   +0.74  914 |   +0.05 1589 |   +7.28  911 |  Columbia
1115  Chad Cook                 =  +0.79      132  |   -0.93 2588 |   +1.73  192 |   +6.38  980 |  Richmond
1116  Jackson Williams          =  +0.79      103  |   +0.29 1374 |   +0.51 1048 |  +15.20  371 |  Duquesne
1117  Jaion Pitt                =  +0.79      304  |   +0.30 1357 |   +0.49 1077 |   +4.42 1169 |  Pacific
1118  KJ LaMonte                =  +0.79      240  |   +0.34 1323 |   +0.45 1121 |   -3.62 1937 |  Mercer
1119  Akai Fleming              =  +0.79       96  |   +0.54 1120 |   +0.25 1364 |  +15.28  364 |  Cincinnati
1120  Orlando Lovejoy           =  +0.78      299  |   +0.28 1379 |   +0.51 1050 |   -1.41 1715 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Axton Perry               =  +0.78      168  |   +1.02  674 |   -0.24 1922 |   -4.87 2054 |  Southeast Mo. St.
1122  Jeremy Foumena            =  +0.78      128  |   +0.72  934 |   +0.06 1577 |   +4.19 1194 |  UNLV
1123  John Bol                  =  +0.78      240  |   +0.36 1308 |   +0.42 1142 |   +5.41 1073 |  UCF
1124  Braylon Wenger            =  +0.77      308  |   -0.32 2006 |   +1.09  537 |   +4.02 1213 |  Louisiana Tech
1125  Ben Oosterbaan            =  +0.77      195  |   -0.11 1805 |   +0.88  682 |   +8.17  841 |  San Francisco
1126  Gavin Gores               =  +0.77      211  |   -0.18 1872 |   +0.94  636 |  +11.10  627 |  Wyoming
1127  Mister Dean               =  +0.77       89  |   +0.64 1019 |   +0.13 1497 |   +3.04 1306 |  UCF
1128  Naithan George            =  +0.77      358  |   -0.03 1712 |   +0.79  754 |   +9.19  757 |  Pittsburgh
1129  Jon Mekonnen              =  +0.77      256  |   +1.59  363 |   -0.82 2533 |   +5.95 1028 |  South Dakota St.
1130  Noah Cleveland            =  +0.76      197  |   -0.49 2192 |   +1.26  432 |   +4.32 1184 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Jayden Harris             =  +0.76      283  |   +0.43 1233 |   +0.33 1260 |   +0.25 1565 |  UMass Lowell
1132  Tai Turnage               =  +0.76      223  |   +0.84  840 |   -0.08 1733 |   -0.80 1653 |  Quinnipiac
1133  Dasonte Bowen             =  +0.76      324  |   +1.18  587 |   -0.42 2119 |   +3.80 1235 |  Penn St.
1134  Jamari Phillips           =  +0.76      250  |   +0.04 1644 |   +0.72  841 |   +0.86 1488 |  Washington St.
1135  KC Ugwuakazi              =  +0.76      222  |   -0.61 2310 |   +1.37  374 |   -5.77 2148 |  Robert Morris
1136  Ian Inman                 =  +0.76      219  |   +0.41 1245 |   +0.34 1236 |   +5.51 1064 |  Colorado
1137  Youssouf Singare          =  +0.76      198  |   -1.10 2734 |   +1.86  147 |  -14.55 2842 |  Wagner
1138  Cale Barclay              =  +0.76      210  |   +0.46 1212 |   +0.30 1297 |   -7.97 2338 |  Southern Utah
1139  Riley Jacobs              =  +0.75      330  |   -0.01 1700 |   +0.77  783 |   -5.82 2154 |  UMBC
1140  Jevon Porter              =  +0.75      339  |   +1.04  664 |   -0.28 1978 |   +2.14 1381 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Lazar Djokovic            =  +0.75      276  |   -0.09 1778 |   +0.84  715 |   +8.50  815 |  VCU
1142  Vincent Neugebauer        =  +0.75      239  |   -0.33 2014 |   +1.08  545 |   +2.51 1349 |  Belmont
1143  Noah Feddersen            =  +0.75      262  |   -0.46 2151 |   +1.21  453 |   +4.43 1168 |  Colorado
1144  Milan Momcilovic          =  +0.75      355  |   +0.72  938 |   +0.03 1608 |   +4.38 1175 |  Kentucky
1145  Dante Censori-Hercules    =  +0.75      155  |   +0.04 1647 |   +0.71  848 |   -0.46 1622 |  Portland
1146  Jaylen Harrell            =  +0.75      313  |   +1.64  343 |   -0.89 2604 |   -1.36 1710 |  Washington St.
1147  Nolan Groves              =  +0.75      141  |   -1.61 3041 |   +2.36   59 |  +12.11  551 |  Minnesota
1148  Elijah Duval              =  +0.75      195  |   +0.82  860 |   -0.08 1732 |   +3.95 1222 |  UAB
1149  Reid Ducharme             =  +0.75      328  |   +1.37  466 |   -0.62 2341 |   +6.13 1010 |  Siena
1150  Javon Perry               =  +0.75       87  |   +0.24 1433 |   +0.51 1045 |  +15.18  376 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Elmarko Jackson           =  +0.75      350  |   +2.09  188 |   -1.35 2918 |   +9.08  763 |  Georgetown
1152  Julius Thedford           =  +0.74      185  |   +0.83  843 |   -0.09 1750 |   +4.41 1171 |  Memphis
1153  Hudson Mayes              =  +0.74      245  |   +1.23  551 |   -0.48 2199 |   +8.46  822 |  New Mexico
1154  Gage Lattimore            =  +0.74      129  |   -0.02 1702 |   +0.75  796 |   +4.07 1207 |  James Madison
1155  Josiah Cunningham         =  +0.74      223  |   +1.07  643 |   -0.33 2027 |   +7.40  903 |  Columbia
1156  Hunter Harding            =  +0.74      146  |   +1.19  578 |   -0.45 2160 |   -3.00 1876 |  Elon
1157  Luke Jack                 =  +0.73      142  |   -0.38 2071 |   +1.11  517 |   -3.56 1927 |  Lipscomb
1158  Jibbe Sicking             =  +0.73      262  |   -0.87 2535 |   +1.60  255 |   +3.36 1274 |  Kansas City
1159  Maxim Logue               =  +0.73       87  |   -0.22 1915 |   +0.95  629 |   +5.00 1115 |  Memphis
1160  Siebe Ledegen             =  +0.73      229  |   +1.32  496 |   -0.59 2316 |   +5.32 1083 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Brandon Fussell           =  +0.73      136  |   +0.68  978 |   +0.04 1598 |   +1.72 1427 |  Samford
1162  Julen Iturbe              =  +0.73      309  |   +0.46 1210 |   +0.27 1344 |   +1.06 1473 |  American
1163  Victor Payne              =  +0.72      157  |   +0.77  887 |   -0.05 1697 |   +0.93 1479 |  Central Conn. St.
1164  Josh Goodwin              =  +0.72      102  |   +0.05 1631 |   +0.67  885 |   +3.57 1253 |  Northeastern
1165  Kerem Konan               =  +0.72      294  |   +0.46 1207 |   +0.26 1351 |   +8.33  828 |  Duquesne
1166  Braden Frager             =  +0.72      327  |   +0.92  772 |   -0.20 1891 |  +12.66  518 |  Nebraska
1167  Jeremiah Cherry           =  +0.72      248  |   +0.88  799 |   -0.16 1841 |   +9.85  716 |  San Diego St.
1168  Spencer Ahrens            =  +0.71      319  |   +1.90  251 |   -1.19 2830 |   +8.04  851 |  Boise St.
1169  Sean Pouedet              =  +0.71       89  |   -0.13 1822 |   +0.84  714 |   +6.78  950 |  CSU Bakersfield
1170  Jeremy Clayville          =  +0.71      118  |   -0.46 2150 |   +1.16  486 |   -3.00 1875 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  LJ Hackman                =  +0.71      212  |   +0.88  796 |   -0.18 1858 |   +1.41 1446 |  Western Ky.
1172  Joshua Obiora             =  +0.71      316  |   +0.83  854 |   -0.12 1793 |   +1.45 1439 |  Delaware St.
1173  Billy Smith               =  +0.70      306  |   +1.41  441 |   -0.71 2412 |   +0.84 1491 |  IU Indy
1174  Uriah Tenette             =  +0.70      268  |   +0.42 1242 |   +0.28 1323 |   +7.12  925 |  New Mexico
1175  Desmond Kent Jr.          =  +0.70      169  |   +0.65 1003 |   +0.04 1596 |   -4.10 1973 |  A&M-Corpus Christi
1176  Langston Redfield         =  +0.70      124  |   +0.53 1129 |   +0.17 1459 |   +4.76 1142 |  UC Irvine
1177  Isaiah Sutherland         =  +0.70      172  |   +0.61 1050 |   +0.08 1550 |   -1.26 1692 |  Green Bay
1178  Lee Dort                  =  +0.69      100  |   +0.79  875 |   -0.09 1761 |   +7.60  880 |  California
1179  Antonio Dorn              =  +0.69      108  |   +0.62 1041 |   +0.08 1557 |  +12.85  502 |  Wake Forest
1180  Josiah Shackelford        =  +0.69      244  |   +1.43  431 |   -0.74 2448 |   +4.42 1170 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Uriyah Rojas              =  +0.69      276  |   +1.57  368 |   -0.88 2589 |   +9.79  721 |  Wyoming
1182  Guillaume Grotzinger      =  +0.69      269  |   -0.23 1918 |   +0.91  660 |   +5.07 1107 |  Loyola Chicago
1183  Jordan Clayton            =  +0.69      336  |   +0.42 1243 |   +0.27 1331 |   +0.12 1573 |  Massachusetts
1184  Conrad Martinez           =  +0.69      151  |   +0.03 1654 |   +0.65  905 |  +13.28  472 |  High Point
1185  Ryan Blount               =  +0.69      217  |   +0.37 1294 |   +0.32 1280 |   +2.31 1367 |  Tulane
1186  Trevon Carter-Givens      =  +0.68       95  |   -0.64 2338 |   +1.32  403 |  +11.03  633 |  Creighton
1187  Chidi Chiakwelu           =  +0.68      227  |   +0.24 1419 |   +0.44 1130 |   -3.09 1884 |  Presbyterian
1188  Bradley Floyd             =  +0.68      174  |   -1.01 2649 |   +1.68  212 |   -1.25 1691 |  Austin Peay
1189  Derrick Green             =  +0.68      178  |   -0.88 2548 |   +1.56  267 |   -1.41 1716 |  Coastal Carolina
1190  Tom Stoiber               =  +0.68       84  |   -0.63 2334 |   +1.31  409 |  +12.29  539 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Josiah Sanders            =  +0.68      284  |   +0.25 1414 |   +0.43 1137 |   +4.74 1143 |  Colorado
1192  Gasper Kocevar            =  +0.68      101  |   -0.04 1721 |   +0.72  835 |   +4.72 1146 |  Howard
1193  Jeff Nwankwo              =  +0.68      288  |   -0.16 1856 |   +0.84  724 |   -0.96 1665 |  Youngstown St.
1194  Malick Kordel             =  +0.67      151  |   -0.06 1734 |   +0.73  822 |   +9.02  772 |  Minnesota
1195  Clyde Walters             =  +0.67       92  |   -0.10 1793 |   +0.77  774 |  +12.21  546 |  Providence
1196  Trevian Carson            =  +0.67      119  |   +0.46 1206 |   +0.21 1403 |  +13.96  435 |  Cincinnati
1197  Demar Burton              =  +0.67      170  |   +0.54 1113 |   +0.13 1491 |   -9.99 2517 |  Eastern Ill.
1198  Christopher Kirkpatrick   =  +0.67      289  |   +0.91  786 |   -0.24 1925 |   +1.94 1406 |  Princeton
1199  Chandler Watts            =  +0.67      152  |   +0.40 1269 |   +0.28 1325 |   -3.16 1889 |  Southern Miss.
1200  Foday Sheriff             =  +0.67      195  |   +1.47  408 |   -0.80 2507 |   -6.81 2231 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Josh Irving               =  +0.67      147  |   -0.35 2048 |   +1.02  585 |  +15.20  373 |  Texas A&M
1202  Evan Stinson              =  +0.67      182  |   -0.70 2400 |   +1.37  372 |   +5.50 1065 |  Stanford
1203  K.J. Windham              =  +0.67      292  |   +0.62 1039 |   +0.05 1585 |   +6.00 1022 |  James Madison
1204  Kole Williams             =  +0.67      191  |   +0.36 1300 |   +0.30 1290 |   -3.74 1950 |  Le Moyne
1205  Martin Giant              =  +0.67      121  |   +0.82  862 |   -0.15 1823 |   -3.34 1906 |  UNC Greensboro
1206  Armandas Bancevicius      =  +0.67      129  |   -0.06 1738 |   +0.73  828 |   +4.97 1121 |  UT Martin
1207  Precious Idiaru           =  +0.66      255  |   +1.43  433 |   -0.76 2476 |   -0.25 1605 |  IU Indy
1208  Gabe Weis                 =  +0.66      121  |   +0.69  977 |   -0.02 1673 |   +2.41 1358 |  Western Ky.
1209  Zander Carter             =  +0.66      254  |   +0.73  931 |   -0.06 1715 |   +2.48 1352 |  Liberty
1210  Brett Freeman             =  +0.66      140  |   -0.48 2186 |   +1.15  497 |   -1.66 1742 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Ethan Elliott             =  +0.66      159  |   -0.06 1736 |   +0.72  838 |   +5.28 1088 |  Northern Ky.
1212  Noah Lewis                =  +0.66      123  |   +0.31 1354 |   +0.35 1230 |  +10.13  697 |  Wright St.
1213  David Terrell Jr.         =  +0.66      260  |   +0.15 1530 |   +0.51 1047 |  +10.22  688 |  SMU
1214  Jonas Nichols             =  +0.66      100  |   +1.12  615 |   -0.47 2178 |   +6.51  966 |  Houston Christian
1215  Tyler King                =  +0.65      132  |   -0.69 2386 |   +1.34  394 |   +4.59 1155 |  SIUE
1216  Khaman Maker              =  +0.65      155  |   -0.07 1760 |   +0.72  832 |   +7.25  915 |  Marshall
1217  Ryan Burbach              =  +0.65      152  |   -0.20 1897 |   +0.85  708 |   +4.61 1151 |  Cornell
1218  Manie Joses               =  +0.65      115  |   -0.72 2408 |   +1.36  378 |   +5.95 1027 |  Hawaii
1219  Sheek Pearson             =  +0.65      106  |   +0.52 1138 |   +0.13 1498 |  +11.42  603 |  Saint Louis
1220  Abdramane Siby            =  +0.64      140  |   +0.37 1298 |   +0.28 1322 |  +13.27  474 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Mike Broxton jr           =  +0.64      129  |   +1.40  446 |   -0.76 2472 |   -0.91 1659 |  UTSA
1222  Oscar Goodman             =  +0.64      110  |   +0.35 1318 |   +0.29 1311 |   +9.90  711 |  Michigan
1223  Nate Pickens              =  +0.64      164  |   +0.45 1217 |   +0.18 1442 |  +11.89  565 |  BYU
1224  Elijah Saunders           =  +0.64      148  |   +0.93  759 |   -0.30 1992 |   +7.55  886 |  Providence
1225  Ben Bradford              =  +0.63      298  |   -0.08 1765 |   +0.71  845 |   +1.98 1398 |  Col. of Charleston
1226  Isaiah Chappell           =  +0.63      267  |   +0.24 1422 |   +0.39 1177 |   +5.88 1033 |  UC Davis
1227  Nehemiah Pollard          =  +0.63       94  |   +0.63 1035 |   +0.01 1633 |   +3.27 1280 |  Portland St.
1228  Alex Couto                =  +0.63       98  |   +0.17 1515 |   +0.46 1099 |   +4.18 1195 |  Oral Roberts
1229  Julian Bowie              =  +0.63      190  |   +1.22  555 |   -0.59 2312 |   +6.78  951 |  Boise St.
1230  Will James, Jr.           =  +0.63      258  |   -0.18 1878 |   +0.81  745 |   -0.78 1649 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Kris Parker               =  +0.63      158  |   -1.28 2846 |   +1.91  131 |   +8.58  810 |  Kennesaw St.
1232  Xavier McKinney           =  +0.63      134  |   +1.49  397 |   -0.86 2568 |   -0.22 1603 |  Cleveland St.
1233  Caden Symons              =  +0.63      255  |   +0.53 1135 |   +0.10 1529 |   +1.77 1421 |  Evansville
1234  Cameron Fens              =  +0.63       98  |   +0.38 1290 |   +0.25 1362 |   +7.61  877 |  North Carolina
1235  Brayden Young             =  +0.63      221  |   -0.84 2513 |   +1.47  313 |   +0.21 1568 |  Northeastern
1236  Bryce Heard               =  +0.62      234  |   -0.08 1767 |   +0.71  853 |   +8.71  794 |  Wichita St.
1237  Kaseem Watson             =  +0.62      298  |   +0.06 1625 |   +0.57  990 |   +1.73 1425 |  East Carolina
1238  Gediminas Alisas          =  +0.62      207  |   +1.46  416 |   -0.84 2546 |   +3.12 1297 |  SFA
1239  LJ Smith                  =  +0.62      169  |   +1.07  641 |   -0.45 2161 |   +8.68  801 |  Ohio St.
1240  Bryce Quinet              =  +0.62      329  |   +0.70  967 |   -0.08 1729 |   +1.40 1447 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Avery Thomas II           =  +0.62      227  |   -0.28 1978 |   +0.90  667 |   +5.65 1049 |  Kennesaw St.
1242  Gerard O'Keefe            =  +0.62      319  |   +0.71  956 |   -0.09 1751 |   +5.41 1072 |  Columbia
1243  Cedric Taylor III         =  +0.62      383  |   -0.77 2456 |   +1.38  366 |   -0.40 1614 |  Howard
1244  Cole Certa                =  +0.61      336  |   -0.09 1774 |   +0.70  856 |   +1.74 1424 |  Clemson
1245  Kyle Evans                =  +0.61      144  |   -0.25 1948 |   +0.87  694 |  +13.23  476 |  NC State
1246  Chase Martin              =  +0.61      190  |   -0.06 1737 |   +0.67  880 |   +0.27 1563 |  Oral Roberts
1247  Emmanuel Stephen          =  +0.61      100  |   +0.85  834 |   -0.23 1920 |   +2.92 1317 |  CSUN
1248  A'lahn Sumler             =  +0.61      328  |   +0.56 1099 |   +0.05 1581 |   +9.27  746 |  Pittsburgh
1249  Griffen Goodbary          =  +0.61       86  |   +0.26 1399 |   +0.35 1231 |   +6.12 1013 |  Drake
1250  Alton Hamilton IV         =  +0.61      301  |   -0.01 1693 |   +0.61  945 |   -7.22 2268 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Dillon Watt               =  +0.61      279  |   +0.59 1068 |   +0.01 1625 |   -0.75 1644 |  Army West Point
1252  Ben Shtolzberg            =  +0.61      150  |   +0.45 1222 |   +0.16 1465 |  +15.25  367 |  Murray St.
1253  King Grace                =  +0.60      204  |   +1.42  436 |   -0.82 2529 |   +6.32  986 |  Mississippi St.
1254  Abou Magassa              =  +0.60      138  |   +1.07  640 |   -0.47 2183 |   -2.16 1796 |  UNC Asheville
1255  Kayvaun Mulready          =  +0.60      359  |   +1.61  354 |   -1.01 2710 |   +9.22  753 |  Georgetown
1256  Jaydon Young              =  +0.60      154  |   +0.75  906 |   -0.16 1832 |   +7.57  883 |  North Carolina
1257  Damien Mayo Jr.           =  +0.60      291  |   +0.96  719 |   -0.37 2072 |   +5.73 1043 |  Southern Ill.
1258  Jake Holmes               =  +0.60      159  |   +0.96  722 |   -0.37 2070 |   -2.47 1833 |  UC San Diego
1259  Isaac Celiscar            =  +0.59      235  |   -0.14 1834 |   +0.73  819 |  +10.68  657 |  Baylor
1260  Aaron Goldstein           =  +0.59      125  |   +1.10  626 |   -0.51 2227 |   +2.46 1355 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Mekai Johnson             =  +0.58      111  |   -0.52 2219 |   +1.10  526 |   +6.05 1018 |  Saint Joseph's
1262  Christian Doerr           =  +0.58      215  |   -0.07 1750 |   +0.65  907 |   +8.01  852 |  Towson
1263  RJ.YOUNG                  =  +0.58       87  |   -0.43 2115 |   +1.01  593 |   -2.67 1845 |  Central Ark.
1264  TJ Power                  =  +0.58      368  |   +0.54 1106 |   +0.04 1601 |   +1.88 1412 |  Penn
1265  Jaiden Glover-Toscano     =  +0.58      284  |   +0.03 1658 |   +0.55 1007 |   +6.05 1019 |  Saint Joseph's
1266  Jonas Boulefaa            =  +0.58      149  |   +0.73  925 |   -0.15 1827 |  +14.63  399 |  Murray St.
1267  Amadou Doumbia            =  +0.58      214  |   -0.28 1961 |   +0.85  706 |   +4.72 1145 |  Arkansas St.
1268  Seven Spurlock            =  +0.58      127  |   +0.86  819 |   -0.29 1979 |   +2.55 1345 |  Oregon
1269  Yoav Berman               =  +0.58      301  |   +0.75  910 |   -0.17 1851 |   +7.80  866 |  Duquesne
1270  Deywilk Tavarez           =  +0.57      128  |   +1.12  613 |   -0.55 2264 |   -3.76 1952 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Jamie Kaiser, Jr.         =  +0.57      339  |   +0.77  889 |   -0.20 1881 |   +4.47 1163 |  Richmond
1272  Joshua Dalton             =  +0.57      280  |   +0.49 1164 |   +0.08 1556 |   -4.25 1994 |  Elon
1273  Jacob Bascom              =  +0.57      147  |   -0.92 2582 |   +1.49  301 |   -2.18 1798 |  Central Mich.
1274  Boogie Fland              =  +0.57      122  |   +0.26 1400 |   +0.30 1291 |   +3.91 1227 |  Florida
1275  Bryson Lucas              =  +0.56      305  |   +1.95  229 |   -1.39 2946 |   -1.35 1706 |  FGCU
1276  Camden Heide              =  +0.56      249  |   +0.77  886 |   -0.21 1897 |   +8.84  788 |  South Carolina
1277  Dwayne Aristode           =  +0.56      150  |   +1.06  648 |   -0.50 2219 |   +4.03 1212 |  Oregon
1278  Jaidyn Coon               =  +0.56      105  |   +0.09 1593 |   +0.47 1089 |  +15.54  348 |  Iowa
1279  Sean Logan                =  +0.56      276  |   -0.85 2515 |   +1.41  355 |   +5.07 1106 |  Saint Joseph's
1280  Alonzo Clawson-Smith      =  +0.56      207  |   +0.80  867 |   -0.24 1932 |   -8.22 2358 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Adlan Elamin              =  +0.56      123  |   +0.11 1560 |   +0.44 1127 |  +12.09  554 |  Cincinnati
1282  Zati Loubaki              =  +0.56       91  |   -0.23 1928 |   +0.79  760 |   +7.07  929 |  Utah
1283  Tianhao (Howie) Wu        =  +0.55      124  |   +0.28 1383 |   +0.28 1320 |  -14.56 2843 |  Mississippi Val.
1284  Amon Dörries              =  +0.55      266  |   +1.83  274 |   -1.28 2877 |   +4.77 1138 |  Richmond
1285  Ashton Simmons            =  +0.55      100  |   +0.70  962 |   -0.15 1820 |   +6.51  967 |  SFA
1286  Armon Almuttar            =  +0.55       97  |   -0.11 1807 |   +0.66  892 |   -2.86 1860 |  Northwestern St.
1287  Jazz Gardner              =  +0.55      147  |   -0.49 2188 |   +1.04  575 |   +8.47  820 |  Saint Mary's (CA)
1288  Corey Chest               =  +0.55       89  |   +0.15 1534 |   +0.40 1158 |   +3.25 1284 |  McNeese
1289  Izan Almansa              =  +0.55      218  |   -0.62 2322 |   +1.17  482 |   +4.96 1122 |  Gonzaga
1290  Augustus Gerhart          =  +0.55      218  |   +0.45 1213 |   +0.09 1538 |   +3.20 1288 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Jalyn Collingwood         =  +0.54       90  |   +0.21 1459 |   +0.33 1262 |   +8.95  776 |  Mississippi St.
1292  Malchiah Marable          =  +0.54      121  |   -0.39 2081 |   +0.93  649 |   -4.63 2034 |  Central Ark.
1293  Hudson Scroggins          =  +0.54       83  |   +0.53 1127 |   +0.01 1629 |   +5.46 1068 |  Valparaiso
1294  Tristen Guillouette       =  +0.54      104  |   +0.83  845 |   -0.29 1989 |   +5.26 1090 |  FGCU
1295  Jahki Gupton              =  +0.54      151  |   +2.81   54 |   -2.27 3204 |   -7.46 2293 |  Norfolk St.
1296  Jamarion Davis-Fleming    =  +0.53      104  |   -0.93 2584 |   +1.46  321 |   +5.77 1040 |  Alabama
1297  Harrison Beauchamp        =  +0.53      100  |   +0.96  726 |   -0.43 2139 |   -5.50 2116 |  Central Ark.
1298  Ace Buckner               =  +0.53      346  |   +1.49  400 |   -0.96 2668 |   +1.33 1454 |  Clemson
1299  Kai Simpson               =  +0.52      273  |   +0.25 1409 |   +0.27 1327 |   -6.33 2192 |  Northwestern St.
1300  Rylie Marshall            =  +0.52       83  |   -0.14 1840 |   +0.67  889 |   -1.93 1770 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Benny Gealer              =  +0.52      243  |   +0.72  940 |   -0.20 1885 |   +5.55 1058 |  UIC
1302  Jaylen Fenner             =  +0.52      313  |   -0.03 1714 |   +0.55 1006 |   +3.74 1239 |  Louisiana Tech
1303  Terry McMorris            =  +0.52      204  |   -0.64 2340 |   +1.16  491 |   +4.69 1147 |  San Diego
1304  Dayton Forsythe           =  +0.52      138  |   +0.71  955 |   -0.19 1872 |   +7.49  894 |  Oklahoma
1305  Nick Allen                =  +0.52      113  |   -0.08 1763 |   +0.59  958 |   +6.75  953 |  Illinois St.
1306  Isaac Davis               =  +0.52      214  |   +0.56 1095 |   -0.04 1690 |   +2.43 1356 |  Utah Valley
1307  Nolan Winter              =  +0.51      278  |   -0.01 1695 |   +0.52 1033 |   +3.01 1311 |  Wisconsin
1308  Nes Emeneke               =  +0.51      142  |   -0.28 1966 |   +0.79  761 |   +4.51 1159 |  UC Irvine
1309  Zion Ibekwe               =  +0.51       97  |   +0.59 1069 |   -0.08 1739 |   -1.26 1694 |  Hampton
1310  Trey Harris III           =  +0.51      173  |   +0.19 1478 |   +0.31 1282 |   +0.46 1536 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Shane Blakeney            =  +0.50      129  |   +0.51 1140 |   -0.01 1653 |  +11.05  631 |  South Carolina
1312  Anthony Parker            =  +0.50      300  |   -0.09 1781 |   +0.59  954 |   +0.72 1505 |  Delaware St.
1313  Aidan McDowell            =  +0.50      284  |   +0.17 1507 |   +0.33 1258 |   -4.55 2024 |  Sam Houston
1314  Tajuan Simpkins           =  +0.50      218  |   +1.49  396 |   -0.99 2700 |   +6.70  955 |  Mississippi St.
1315  Wei Lin                   =  +0.50      142  |   +0.21 1463 |   +0.29 1307 |   +5.32 1082 |  Oregon
1316  Paulius Narvilas          =  +0.50      248  |   +0.79  874 |   -0.29 1982 |   +2.12 1383 |  VMI
1317  Stas Sivka                =  +0.50      173  |   +0.67  987 |   -0.17 1852 |   -0.05 1590 |  William & Mary
1318  Christophe Pare           =  +0.50      106  |   -0.96 2607 |   +1.46  324 |   -7.98 2339 |  UIW
1319  Maruan Cicic              =  +0.50      122  |   +1.00  698 |   -0.50 2212 |   -1.55 1731 |  Green Bay
1320  Jamier Jones              =  +0.50      228  |   +0.24 1427 |   +0.26 1354 |   +9.50  731 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Brady MacAdams            =  +0.50      100  |   -0.35 2052 |   +0.85  707 |   +2.37 1361 |  Marist
1322  Josiah Moore              =  +0.49      275  |   -0.36 2061 |   +0.86  702 |   +2.43 1357 |  Tulane
1323  Dominykas Daubaris        =  +0.49      146  |   +1.18  585 |   -0.69 2395 |   +8.91  782 |  California
1324  Ilia Ermakov              =  +0.48      300  |   +0.72  942 |   -0.24 1921 |   +7.50  891 |  St. Bonaventure
1325  Okku Federiko             =  +0.48      264  |   +0.49 1165 |   -0.01 1657 |   -1.00 1670 |  Northwestern
1326  Howie Keene               =  +0.48      200  |   +0.34 1327 |   +0.14 1482 |   -2.03 1782 |  Montana St.
1327  TreVaun Clark             =  +0.48      126  |   -0.05 1725 |   +0.53 1029 |   +0.00 1582 |  UT Arlington
1328  JT Pettigrew              =  +0.48      247  |   +0.73  928 |   -0.26 1943 |   +4.05 1210 |  Valparaiso
1329  Josh Lowe                 =  +0.47      220  |   +0.47 1194 |   -0.00 1641 |   -4.28 1998 |  Eastern Ky.
1330  Pearson Carmichael        =  +0.47      225  |   +0.41 1247 |   +0.06 1576 |   +8.13  845 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Kam Burton                =  +0.47      257  |   +1.83  275 |   -1.36 2929 |   -1.03 1671 |  La Salle
1332  Maksim Brnovic            =  +0.47      156  |   +0.97  712 |   -0.50 2218 |  +11.13  625 |  Arizona
1333  Lenny Anigbata            =  +0.47      229  |   +0.55 1103 |   -0.08 1738 |   +3.10 1301 |  Chattanooga
1334  DeShawn Gory              =  +0.47      347  |   +0.33 1339 |   +0.14 1485 |  +13.68  454 |  Oregon St.
1335  Erich Harding             =  +0.46      162  |   -1.09 2725 |   +1.55  271 |   +3.51 1264 |  Marshall
1336  Mookie Cook               =  +0.46      204  |   +0.57 1083 |   -0.11 1782 |   +5.43 1069 |  San Jose St.
1337  LaDricus Pittman          =  +0.46      268  |   +0.33 1335 |   +0.13 1496 |   +0.59 1517 |  Drexel
1338  Kiyan Anthony             =  +0.46      207  |   -0.24 1933 |   +0.70  857 |   +9.43  735 |  Syracuse
1339  Terrance Arceneaux        =  +0.46      150  |   +0.39 1278 |   +0.07 1563 |  +16.26  319 |  George Washington
1340  Trey Williams Jr          =  +0.46      131  |   +0.16 1525 |   +0.30 1300 |   +0.93 1480 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Aiden Disu                =  +0.45      258  |   -0.42 2104 |   +0.87  689 |   +3.56 1254 |  Iona
1342  Dylan Bordon              =  +0.45      342  |   -0.52 2225 |   +0.98  615 |   +4.10 1205 |  San Francisco
1343  Evan Ashe                 =  +0.45      174  |   +0.16 1521 |   +0.29 1305 |   -1.15 1679 |  Binghamton
1344  Jayden Pretty             =  +0.45      111  |   +0.10 1584 |   +0.36 1220 |   +0.77 1499 |  South Carolina St.
1345  Sean Cusano               =  +0.45      114  |   +1.05  657 |   -0.60 2324 |   +4.57 1156 |  Chattanooga
1346  Sean Jones                =  +0.45      377  |   +0.10 1589 |   +0.35 1223 |   -1.37 1711 |  Toledo
1347  Brandon Rechsteiner       =  +0.45      362  |   +0.10 1585 |   +0.35 1228 |   -2.15 1795 |  Kansas St.
1348  Scottie Hubbard           =  +0.45       87  |   +0.27 1394 |   +0.18 1446 |   +6.28  989 |  Old Dominion
1349  Sayon Keita               =  +0.45      202  |   +0.23 1446 |   +0.21 1401 |   +5.09 1103 |  North Carolina
1350  Sam Walters               =  +0.44      185  |   +0.46 1205 |   -0.02 1669 |   -2.78 1853 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Tyler Harris              =  +0.44      116  |   -0.77 2454 |   +1.21  452 |   +3.12 1299 |  UNLV
1352  Cade Bennett              =  +0.44      161  |   +1.18  588 |   -0.73 2443 |   -3.80 1956 |  Northern Ariz.
1353  Karl Poom                 =  +0.44      165  |   +0.93  764 |   -0.49 2202 |   -5.16 2089 |  North Dakota St.
1354  Linus Holmstrom           =  +0.44      254  |   +0.25 1415 |   +0.19 1432 |   -1.88 1764 |  Youngstown St.
1355  Fallou Diagne             =  +0.44       96  |   +0.55 1104 |   -0.11 1776 |   -2.04 1784 |  Southern Miss.
1356  Baye Fall                 =  +0.43      122  |   +0.05 1633 |   +0.38 1186 |   +2.72 1334 |  Fresno St.
1357  Malick Diallo             =  +0.43      135  |   -0.50 2198 |   +0.93  647 |   +2.77 1328 |  Loyola Chicago
1358  Devon Pryor               =  +0.43      226  |   -0.17 1864 |   +0.60  952 |   -2.30 1811 |  UTRGV
1359  Alliou Fall               =  +0.43      160  |   -1.03 2673 |   +1.46  322 |   +3.26 1282 |  Iona
1360  Gavin Lowe                =  +0.43      296  |   +0.72  941 |   -0.29 1985 |   -7.46 2290 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Jay Rodgers               =  +0.42       96  |   -0.01 1697 |   +0.43 1136 |   +6.84  946 |  Penn St.
1362  Tre Powell                =  +0.42      117  |   +0.80  872 |   -0.38 2082 |  -12.28 2693 |  Alabama St.
1363  Jeremiah Davis            =  +0.42      227  |   +1.61  352 |   -1.20 2831 |   -3.56 1929 |  Montana St.
1364  De'Ante Green             =  +0.41      275  |   +0.66 1000 |   -0.25 1935 |   +4.38 1177 |  Tennessee Tech
1365  Parker Jones              =  +0.41      286  |   +0.97  713 |   -0.56 2271 |   -3.55 1925 |  Colgate
1366  Matt Dann                 =  +0.41      102  |   +0.26 1401 |   +0.15 1476 |   -5.19 2094 |  Sam Houston
1367  Jaden Daughtry            =  +0.41      201  |   +0.24 1417 |   +0.17 1460 |   +7.16  920 |  Stony Brook
1368  Malik Shackleford         =  +0.41       83  |   +0.68  981 |   -0.27 1958 |  -12.84 2738 |  Coppin St.
1369  Gavin Doty                =  +0.41      189  |   +0.51 1149 |   -0.10 1766 |  +12.22  543 |  Syracuse
1370  Makhan Diouf              =  +0.41      161  |   -0.25 1938 |   +0.66  898 |   -2.23 1805 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Dominic Pangonis          =  +0.41      112  |   +0.62 1040 |   -0.21 1900 |  +11.49  596 |  Wright St.
1372  Jhett Carter              =  +0.40      208  |   +0.69  968 |   -0.29 1984 |   -1.05 1672 |  Wofford
1373  Olivier Rioux             =  +0.40      161  |   +0.35 1316 |   +0.04 1595 |   +2.96 1313 |  UC Irvine
1374  Nic Codie                 =  +0.39      142  |   -0.92 2583 |   +1.32  405 |   +8.16  843 |  SMU
1375  Michael Belle             =  +0.39      163  |   +0.19 1484 |   +0.20 1420 |   +7.14  922 |  VCU
1376  Nick Petronio             =  +0.39      281  |   +0.49 1177 |   -0.09 1758 |   +3.29 1278 |  Delaware
1377  Mikehi Williams           =  +0.39      180  |   +0.88  798 |   -0.49 2204 |   +3.51 1265 |  Cornell
1378  Nikas Stuknys             =  +0.39      172  |   +0.55 1100 |   -0.16 1842 |   +2.52 1348 |  UT Martin
1379  Cooper Schwieger          =  +0.39      140  |   -0.37 2067 |   +0.76  791 |  +12.92  496 |  Florida St.
1380  Federico Grani            =  +0.39      107  |   +0.06 1623 |   +0.33 1261 |   +9.65  725 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Eoin Dillon               =  +0.38      165  |   -0.45 2146 |   +0.84  723 |   +0.51 1530 |  Belmont
1382  Kevon Vanderhorst         =  +0.38      379  |   -1.10 2730 |   +1.48  304 |   +1.39 1449 |  Iona
1383  Darius Adams              =  +0.38      187  |   -0.24 1930 |   +0.62  940 |  +12.80  507 |  NC State
1384  Julius Price              =  +0.38      388  |   +0.63 1027 |   -0.25 1936 |   +6.57  961 |  Stanford
1385  Jeremiah Jones            =  +0.38      248  |   +0.50 1155 |   -0.12 1787 |   +7.12  923 |  Lamar University
1386  Abdullah Ahmed            =  +0.38      183  |   -1.25 2825 |   +1.63  241 |   -0.08 1594 |  Massachusetts
1387  Marcus Adams Jr.          =  +0.38      114  |   -1.22 2806 |   +1.60  257 |   +2.86 1322 |  Hawaii
1388  Jaden Tengan              =  +0.38      321  |   +1.96  225 |   -1.58 3047 |   -5.78 2149 |  Long Beach St.
1389  Ryan Hunt                 =  +0.38      126  |   +0.57 1085 |   -0.19 1877 |  +11.96  559 |  TCU
1390  Landon Clark              =  +0.38      273  |   +0.54 1118 |   -0.16 1837 |   +0.67 1509 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Jorke Aav                 =  +0.38      159  |   -0.51 2209 |   +0.89  677 |   -0.50 1626 |  Longwood
1392  Xavier Amos               =  +0.38      131  |   -0.58 2277 |   +0.95  630 |   +6.12 1011 |  Loyola Chicago
1393  BJ Ranson                 =  +0.37      286  |   -0.25 1940 |   +0.62  933 |   +4.62 1150 |  Saint Joseph's
1394  Marin Petkov              =  +0.37      101  |   -0.34 2031 |   +0.71  844 |   +3.55 1257 |  Ohio
1395  Evan Boisdur              =  +0.37      236  |   +0.28 1375 |   +0.09 1541 |   -2.03 1783 |  Abilene Christian
1396  Kaden Magwood             =  +0.37      125  |   -0.35 2046 |   +0.72  836 |  +10.56  668 |  Murray St.
1397  Brock Vice                =  +0.37      259  |   +0.91  789 |   -0.54 2255 |   -2.81 1856 |  Kansas St.
1398  Mason Jones               =  +0.37      240  |   -0.95 2600 |   +1.32  404 |   -4.70 2041 |  Ball St.
1399  Chace Holley              =  +0.36      183  |   -0.43 2116 |   +0.79  757 |   +4.81 1132 |  San Diego
1400  Tristan Burth             =  +0.36      213  |   -0.74 2426 |   +1.10  524 |   -1.95 1774 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Ethan Lin                 =  +0.36      197  |   +1.05  661 |   -0.68 2390 |   +2.26 1373 |  Penn
1402  Riley Massey              =  +0.36      362  |   +1.26  528 |   -0.90 2618 |   -5.67 2136 |  North Dakota St.
1403  Ozgur Cengiz              =  +0.36      135  |   +0.43 1235 |   -0.07 1722 |   +5.67 1047 |  Stony Brook
1404  Sam Wright                =  +0.36      245  |   +0.56 1093 |   -0.20 1887 |   -2.74 1849 |  Colgate
1405  James O'Donnell           =  +0.36      154  |   -0.06 1735 |   +0.42 1146 |   -0.52 1630 |  Portland
1406  Amaree Abram              =  +0.36      279  |   -0.96 2612 |   +1.32  402 |   +0.14 1572 |  Drexel
1407  Caden Bell                =  +0.36      212  |   +0.35 1312 |   +0.00 1637 |   -2.92 1865 |  UTRGV
1408  Jaziah Harper             =  +0.36      186  |   +1.73  313 |   -1.38 2937 |   -5.20 2096 |  North Dakota St.
1409  Tristan Hankins           =  +0.35      325  |   +0.74  922 |   -0.38 2090 |   -2.28 1808 |  UT Arlington
1410  Luke Rasmussen            =  +0.35      229  |   -0.22 1911 |   +0.57  988 |   +3.67 1245 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Justin Bolis              =  +0.35      240  |   +0.51 1142 |   -0.16 1839 |   -7.12 2257 |  Omaha
1412  CHRIS.JONES               =  +0.35      163  |   -0.01 1699 |   +0.36 1210 |   +6.57  962 |  Georgia St.
1413  Baboucarr Njie            =  +0.35      166  |   +0.23 1443 |   +0.12 1510 |   +1.11 1467 |  Temple
1414  Michael Madueme           =  +0.35      165  |   -1.15 2774 |   +1.50  295 |   +5.14 1100 |  Columbia
1415  Danny Delgardo III        =  +0.34      254  |   +0.01 1676 |   +0.34 1248 |   +2.67 1340 |  N.C. A&T
1416  Ty Pence                  =  +0.34      185  |   -0.35 2053 |   +0.69  866 |   +6.28  991 |  Akron
1417  Ethan Taylor              =  +0.33      127  |   +0.41 1252 |   -0.07 1727 |  +11.34  609 |  Michigan St.
1418  Damarion Winston          =  +0.33      122  |   -1.10 2735 |   +1.44  336 |   -4.92 2064 |  A&M-Corpus Christi
1419  Elijah Gertrude           =  +0.33      217  |   -0.23 1922 |   +0.56  999 |  +13.94  438 |  Virginia
1420  Jaden Steppe              =  +0.33      195  |   +0.70  960 |   -0.37 2077 |   -2.89 1863 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Alessandro Perotti        =  +0.33      171  |   -0.85 2514 |   +1.17  479 |   -2.07 1786 |  USC Upstate
1422  Izzy Miles                =  +0.33      124  |   +0.23 1441 |   +0.09 1537 |   -5.79 2150 |  Northwestern St.
1423  Je'Shawn Stevenson        =  +0.32      334  |   +0.51 1147 |   -0.19 1866 |   +0.91 1484 |  North Texas
1424  Tijan Saine Jr.           =  +0.32      308  |   +0.45 1220 |   -0.13 1797 |   +0.36 1553 |  FIU
1425  Tylis Jordan              =  +0.32      365  |   +1.64  345 |   -1.32 2897 |   +4.99 1117 |  Georgia Tech
1426  Jabri Fitzpatrick         =  +0.32      253  |   +0.23 1442 |   +0.09 1545 |   +3.00 1312 |  Eastern Mich.
1427  Jaheem Webber             =  +0.32      205  |   +0.36 1302 |   -0.04 1688 |   +5.65 1050 |  Southern Ill.
1428  Jaxson Terry              =  +0.32      126  |   +0.60 1058 |   -0.28 1975 |   +3.76 1237 |  Boston U.
1429  Jaxson Ford               =  +0.32      146  |   -0.34 2032 |   +0.66  896 |   -5.62 2131 |  East Texas A&M
1430  Jamal Sumlin              =  +0.32      250  |   +0.62 1043 |   -0.30 1997 |   +0.55 1522 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Marcus McDonald           =  +0.31      147  |   +0.02 1663 |   +0.29 1314 |   -8.46 2372 |  LSU New Orleans
1432  Brandon Garrison          =  +0.31      219  |   +1.60  359 |   -1.29 2882 |   +3.48 1267 |  Alabama
1433  Owen Bronston, Jr.        =  +0.31      134  |   +0.11 1570 |   +0.20 1419 |   -3.27 1901 |  Cleveland St.
1434  Zach Kinziger             =  +0.31      134  |   +0.65 1009 |   -0.34 2033 |   +3.90 1231 |  Wisconsin
1435  Kent Jackson              =  +0.31      303  |   -0.25 1944 |   +0.56 1001 |   -4.76 2046 |  North Florida
1436  Kaleb Popotte             =  +0.30       94  |   -0.73 2417 |   +1.03  578 |   -9.06 2427 |  Chicago St.
1437  Jayce Nathaniel           =  +0.30      188  |   +0.01 1675 |   +0.29 1309 |   +3.98 1218 |  UIC
1438  Mynor Strong              =  +0.30      379  |   -0.29 1980 |   +0.59  964 |   -1.66 1741 |  Toledo
1439  Tony Williams             =  +0.30      294  |   +0.14 1536 |   +0.16 1467 |   +2.05 1393 |  Fairfield
1440  Trap Johnson              =  +0.29      266  |   -0.34 2036 |   +0.63  924 |   +1.32 1455 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Tayshawn Comer            =  +0.28      253  |   -0.80 2478 |   +1.08  547 |   +3.03 1309 |  Washington
1442  Carlos Medlock Jr.        =  +0.28      136  |   +0.63 1025 |   -0.35 2046 |  +10.92  643 |  Michigan St.
1443  Yoav Vitlem               =  +0.28      314  |   -1.21 2801 |   +1.50  298 |   +3.81 1233 |  San Francisco
1444  Izaiah Pasha              =  +0.28      208  |   -0.18 1874 |   +0.46 1104 |   +7.68  871 |  Duquesne
1445  Isaiah Brown              =  +0.28      129  |   +0.02 1669 |   +0.26 1348 |   -0.00 1585 |  Howard
1446  Timoty van der Knaap      =  +0.28      175  |   -1.15 2773 |   +1.43  341 |   -2.37 1825 |  Bradley
1447  Yaroslav Nikonov          =  +0.28      316  |   +0.58 1082 |   -0.30 1998 |   -1.94 1772 |  Portland St.
1448  Jordan Marsh              =  +0.27      160  |   +0.18 1498 |   +0.09 1539 |   +0.45 1540 |  Temple
1449  Brock Felder              =  +0.27      106  |   +1.44  424 |   -1.17 2816 |   -6.09 2174 |  Weber St.
1450  Chike Ndefo               =  +0.27      117  |   -2.10 3167 |   +2.37   57 |   +7.11  926 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Filip Malesevic           =  +0.27       85  |   +0.67  995 |   -0.39 2100 |  +14.37  412 |  Arizona St.
1452  Frederik Erichsen         =  +0.27      247  |   -0.52 2222 |   +0.79  758 |   -3.73 1948 |  Radford
1453  James Morrow              =  +0.27      170  |   +0.35 1317 |   -0.08 1737 |   -8.43 2369 |  Jacksonville
1454  Chandler Jackson          =  +0.26      264  |   +1.13  605 |   -0.87 2579 |  -11.14 2617 |  Milwaukee
1455  TJ Burch                  =  +0.26      203  |   -0.36 2058 |   +0.62  936 |   +1.46 1437 |  Utah
1456  Aaron Ekwere              =  +0.26      288  |   -0.48 2184 |   +0.74  809 |   -3.72 1946 |  The Citadel
1457  Eric Parnell              =  +0.26      123  |   +0.73  926 |   -0.47 2185 |   +3.38 1272 |  Georgia St.
1458  Bryce Ruglass Dortch      =  +0.26      136  |   -0.16 1855 |   +0.42 1143 |   +9.23  751 |  Notre Dame
1459  Tanner Hayhurst           =  +0.26      251  |   -0.82 2497 |   +1.07  552 |   +4.14 1202 |  Western Mich.
1460  Dontae Russo-Nance        =  +0.25      169  |   -0.67 2366 |   +0.92  652 |   +7.10  928 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Marvin Christie III       =  +0.25      100  |   -0.26 1952 |   +0.51 1041 |   -0.91 1658 |  Jacksonville St.
1462  Rahmir Barno              =  +0.25      171  |   +1.16  597 |   -0.91 2621 |   -1.99 1779 |  UC San Diego
1463  Kany Musungay Tchanda     =  +0.25      126  |   +0.61 1054 |   -0.36 2065 |   -3.04 1878 |  Longwood
1464  Dallis Dillard            =  +0.25      167  |   +0.59 1075 |   -0.34 2034 |   -1.88 1765 |  Temple
1465  Krisnan-Cole Ioane        =  +0.24      157  |   -0.13 1825 |   +0.38 1195 |  -10.97 2601 |  UIW
1466  Tyran Mason               =  +0.24      290  |   +0.05 1641 |   +0.20 1427 |   +0.75 1501 |  ETSU
1467  Isaiah Miranda            =  +0.24       83  |   -0.13 1817 |   +0.37 1207 |  -10.93 2598 |  Grambling
1468  Mujahiid Burton           =  +0.24       91  |   +0.72  935 |   -0.48 2198 |   +0.91 1482 |  N.C. A&T
1469  CJ Beaumont               =  +0.24       97  |   -0.09 1782 |   +0.33 1259 |   +6.19 1002 |  Kennesaw St.
1470  Christian Williams        =  +0.24      282  |   +0.49 1166 |   -0.25 1938 |   -0.01 1588 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Kanye Clary               =  +0.24       90  |   +0.16 1524 |   +0.08 1555 |   +3.48 1266 |  Oklahoma St.
1472  Eren Banks                =  +0.23      179  |   +0.13 1551 |   +0.11 1522 |   +0.00 1583 |  App State
1473  Papa Amadou Kante         =  +0.23      163  |   +0.48 1180 |   -0.25 1937 |   -3.37 1909 |  Little Rock
1474  Myles Mayfield            =  +0.23      295  |   +0.49 1178 |   -0.25 1941 |   -4.73 2043 |  UNC Asheville
1475  Dillon Tingler            =  +0.23      179  |   -0.45 2137 |   +0.67  878 |   +0.45 1541 |  Drexel
1476  Caleb Hollenbeck          =  +0.23      199  |   +0.97  715 |   -0.74 2452 |   +3.84 1232 |  Tennessee Tech
1477  Oliver Kanden             =  +0.22      128  |   +1.04  663 |   -0.82 2522 |   +1.60 1433 |  Pepperdine
1478  Dennis Parker, Jr.        =  +0.22      124  |   +0.84  838 |   -0.62 2338 |   +7.86  862 |  Kansas
1479  Kedrick Curtis            =  +0.22      300  |   +1.66  336 |   -1.44 2969 |   -0.80 1651 |  Sacred Heart
1480  Kaden Tate                =  +0.22      173  |   -1.61 3036 |   +1.83  158 |   -6.21 2182 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Isaiah Watts              =  +0.22      259  |   -0.05 1730 |   +0.28 1326 |   -3.65 1939 |  UTSA
1482  Matt Mayock               =  +0.22      308  |   +0.96  724 |   -0.74 2453 |   -0.14 1597 |  American
1483  Elias Obenyah             =  +0.22      140  |   +0.18 1497 |   +0.04 1602 |   +4.86 1127 |  Stanford
1484  Cameron Holmes            =  +0.22      181  |   +0.94  754 |   -0.72 2428 |  +10.16  694 |  Arizona
1485  Edward Onyia              =  +0.21      169  |   -0.28 1962 |   +0.49 1073 |   -1.17 1681 |  Marist
1486  Mason Lee                 =  +0.21      209  |   +0.49 1176 |   -0.27 1961 |   -1.31 1703 |  North Florida
1487  Jack Graham               =  +0.21      274  |   -0.42 2108 |   +0.63  926 |   -1.61 1736 |  Marist
1488  Saliou Niang              =  +0.21      265  |   +0.44 1225 |   -0.23 1916 |  +14.04  430 |  LSU
1489  Braelon Green             =  +0.21      280  |   -0.68 2373 |   +0.89  678 |   +2.86 1323 |  Eastern Mich.
1490  CJ Jones                  =  +0.21      302  |   -0.92 2580 |   +1.13  506 |   +2.91 1318 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Aeneas Alexander          =  +0.21      208  |   -0.09 1783 |   +0.30 1299 |   +2.04 1395 |  North Texas
1492  Ethan Potter              =  +0.20      282  |   +0.22 1458 |   -0.01 1655 |   -6.26 2186 |  Utah Tech
1493  Christian Jones           =  +0.20      217  |   +0.27 1393 |   -0.06 1714 |  +12.68  515 |  Murray St.
1494  Cal Liston                =  +0.20      106  |   +0.24 1421 |   -0.04 1686 |   +1.67 1431 |  VMI
1495  Owen Larson               =  +0.20      316  |   -0.06 1744 |   +0.27 1345 |   +1.82 1416 |  Drake
1496  Sasha Savkov              =  +0.20      301  |   -0.44 2132 |   +0.64  921 |   +3.53 1258 |  UT Martin
1497  Josh Reed                 =  +0.20      282  |   +0.19 1482 |   +0.01 1627 |   +3.64 1248 |  Penn St.
1498  Sebastian Mack            =  +0.20      301  |   +0.40 1268 |   -0.20 1882 |   -0.29 1606 |  UNLV
1499  Kaia Isaac                =  +0.20      237  |   -1.02 2662 |   +1.22  446 |   -4.22 1988 |  Portland
1500  Makhi Leach               =  +0.20      262  |   +1.14  604 |   -0.94 2649 |   +3.23 1285 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Karter Knox               =  +0.20      297  |   +0.51 1143 |   -0.31 2012 |   +1.97 1400 |  Louisville
1502  Issac Williamson          =  +0.20      204  |   -1.15 2764 |   +1.34  393 |   -1.18 1682 |  UNLV
1503  Felipe Quinones           =  +0.20      323  |   +1.30  509 |   -1.11 2790 |   +1.39 1448 |  Fla. Atlantic
1504  Jason Fontenet II         =  +0.19      266  |   +0.05 1639 |   +0.14 1481 |   +9.49  732 |  Rhode Island
1505  Lucas Toukam              =  +0.19      242  |   +0.24 1435 |   -0.05 1694 |   -6.70 2221 |  Northern Ariz.
1506  Justin McBride            =  +0.19      108  |   +0.46 1209 |   -0.27 1959 |   +6.11 1014 |  Kentucky
1507  Dallas Hobbs              =  +0.19      207  |   -0.02 1707 |   +0.21 1414 |   +0.55 1520 |  Rice
1508  Jacob McFarland           =  +0.19       90  |   +0.27 1395 |   -0.08 1736 |   +3.68 1244 |  Pacific
1509  Connor Teasley            =  +0.19      108  |   -0.11 1808 |   +0.30 1298 |  -12.53 2714 |  Bethune-Cookman
1510  Jalen Langsy              =  +0.19      308  |   +0.46 1208 |   -0.27 1965 |   +1.59 1434 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Jarne Elouna Eyenga       =  +0.18      136  |   +1.22  558 |   -1.04 2735 |   +0.48 1534 |  Rice
1512  Chance Puryear            =  +0.18      204  |   +0.50 1163 |   -0.31 2010 |   -1.76 1753 |  Indiana St.
1513  Preston Turner            =  +0.18      138  |   -1.17 2779 |   +1.35  388 |   -1.49 1726 |  UTSA
1514  Eian Elmer                =  +0.18      215  |   -0.34 2029 |   +0.52 1036 |   +3.72 1241 |  Wisconsin
1515  Matija Samar              =  +0.17      187  |   +1.18  582 |   -1.01 2712 |   +2.88 1320 |  Kansas City
1516  RJ Nance                  =  +0.17      220  |   -0.66 2361 |   +0.83  730 |   -3.10 1886 |  Portland
1517  Jeremy Lorenz             =  +0.17      342  |   +1.15  602 |   -0.97 2680 |   +2.84 1325 |  St. Thomas (MN)
1518  Micah Smith               =  +0.17      179  |   -0.08 1770 |   +0.25 1360 |   -9.22 2437 |  West Ga.
1519  EJ Walker                 =  +0.16      180  |   +0.22 1451 |   -0.06 1707 |   +0.46 1535 |  Western Ky.
1520  Devyn Martin              =  +0.16       93  |   -0.25 1942 |   +0.41 1150 |   -1.37 1712 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Christian Alston          =  +0.16      168  |   +0.93  762 |   -0.77 2479 |   -1.28 1697 |  Tennessee St.
1522  Dylan Benner              =  +0.16      180  |   +0.28 1378 |   -0.12 1788 |   -2.29 1809 |  Army West Point
1523  Will Occomy               =  +0.16       99  |   -1.38 2904 |   +1.54  282 |   -3.44 1913 |  Robert Morris
1524  Brendan Coyle             =  +0.16      377  |   +0.05 1629 |   +0.11 1525 |   +4.82 1131 |  Siena
1525  Cauã Pacheco              =  +0.16      211  |   -0.33 2023 |   +0.49 1071 |   -2.77 1852 |  Troy
1526  Ty-Laur Johnson           =  +0.16      237  |   -0.76 2446 |   +0.92  657 |   -2.36 1824 |  Tennessee St.
1527  Tiefing Diawara           =  +0.16      117  |   +1.54  381 |   -1.38 2941 |   +6.79  949 |  South Fla.
1528  Josiah Parker             =  +0.15      207  |   +0.62 1044 |   -0.46 2172 |   +7.10  927 |  Georgetown
1529  Makuei Riek               =  +0.15      255  |   -0.54 2244 |   +0.70  863 |   +1.77 1419 |  Evansville
1530  Jacob Meyer               =  +0.15      390  |   -0.09 1785 |   +0.25 1366 |   +2.84 1324 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Lazerek Houston           =  +0.15      331  |   +1.29  515 |   -1.14 2805 |   -2.29 1810 |  Washington St.
1532  Dominykas Pleta           =  +0.15      191  |   -0.46 2160 |   +0.62  943 |  +12.35  535 |  Iowa St.
1533  Vasileious Pourlidas      =  +0.15      173  |   +1.24  536 |   -1.09 2778 |   +2.22 1376 |  N.C. A&T
1534  Blake Nettles             =  +0.15      111  |   +0.18 1495 |   -0.03 1682 |  -11.84 2662 |  Jackson St.
1535  Aidan Rice                =  +0.15      211  |   -0.07 1745 |   +0.22 1399 |   -3.07 1880 |  UC Riverside
1536  Victor Valdes             =  +0.15      279  |   +0.53 1134 |   -0.38 2081 |   +1.95 1404 |  Georgia Tech
1537  Darius Ratliff            =  +0.15      229  |   -0.05 1728 |   +0.20 1423 |  +12.93  495 |  Southern California
1538  Dayton Williams           =  +0.15       93  |   +0.47 1195 |   -0.33 2022 |   +5.36 1077 |  Loyola Chicago
1539  Luke Isaak                =  +0.14       84  |   -0.50 2203 |   +0.65  909 |   +5.71 1045 |  UC Irvine
1540  Ethan Sabec               =  +0.14       85  |   -0.40 2086 |   +0.54 1018 |   +0.92 1481 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Zack Davidson             =  +0.14      196  |   +0.05 1628 |   +0.09 1546 |   +3.52 1259 |  Hawaii
1542  Reese Miller              =  +0.14      246  |   -0.57 2266 |   +0.70  854 |   +5.52 1061 |  UTEP
1543  Peteris Pinnis            =  +0.14      134  |   +0.18 1492 |   -0.05 1696 |  +11.51  593 |  Oregon St.
1544  Akir Souare               =  +0.14      139  |   -0.20 1892 |   +0.33 1254 |   +8.41  826 |  Pittsburgh
1545  Nyk Lewis                 =  +0.14      281  |   +0.69  975 |   -0.55 2267 |   +7.25  913 |  VCU
1546  Josh Smith                =  +0.14      206  |   +0.58 1078 |   -0.44 2152 |   -5.69 2139 |  Southern Ind.
1547  Jackson Hicke             =  +0.13      369  |   -0.14 1830 |   +0.27 1338 |   +0.01 1581 |  Princeton
1548  Ne'quan Brown             =  +0.13      207  |   +0.72  944 |   -0.59 2306 |   -2.14 1794 |  Green Bay
1549  Victor Okojie             =  +0.13      374  |   +0.13 1547 |   -0.00 1642 |   -0.45 1619 |  UMass Lowell
1550  Ty'Reek Coleman           =  +0.13      159  |   +0.40 1267 |   -0.27 1957 |  +11.73  578 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Dragos Lungu              =  +0.13      324  |   +0.39 1274 |   -0.27 1951 |   +1.36 1452 |  Fresno St.
1552  Jefferson McLamb          =  +0.13      195  |   -0.10 1788 |   +0.22 1392 |   -2.47 1832 |  Charleston So.
1553  Charlie Dimmock           =  +0.12       98  |   -0.32 2007 |   +0.44 1126 |   -5.72 2142 |  Denver
1554  Louis OKeefe              =  +0.12      145  |   -0.82 2498 |   +0.94  638 |   +0.80 1494 |  Princeton
1555  Deke Cooper Jr            =  +0.12      171  |   +0.59 1074 |   -0.47 2180 |   +1.38 1450 |  Army West Point
1556  Daniel Ogunyemi           =  +0.12      267  |   +0.39 1272 |   -0.27 1962 |   -5.16 2091 |  Yale
1557  Cameron Elwer             =  +0.12      223  |   +0.97  710 |   -0.85 2555 |   +6.28  990 |  Furman
1558  Eli Pippins               =  +0.12      253  |   -0.40 2089 |   +0.52 1034 |  -19.47 3036 |  Mississippi Val.
1559  Anthony Isaac Jr.         =  +0.12      237  |   -0.06 1732 |   +0.17 1452 |   -4.22 1990 |  Purdue Fort Wayne
1560  Jeremy Elyzee             =  +0.12      310  |   +1.29  517 |   -1.17 2819 |   +0.55 1523 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  David Torresani           =  +0.12      107  |   -1.46 2959 |   +1.58  263 |   +9.41  737 |  San Diego St.
1562  Kyle Waltz                =  +0.11      176  |   +0.77  895 |   -0.65 2368 |   +2.57 1343 |  Miami (OH)
1563  Austin Williford          =  +0.11      210  |   -0.79 2477 |   +0.90  665 |   +5.53 1060 |  Saint Joseph's
1564  Jeremiah Johnson          =  +0.11      114  |   +0.13 1550 |   -0.02 1664 |   +7.73  870 |  Tulsa
1565  Jameel Morris             =  +0.11      196  |   -0.16 1847 |   +0.27 1346 |  -12.07 2676 |  Bethune-Cookman
1566  AJ Abrams                 =  +0.11      193  |   -0.36 2057 |   +0.47 1095 |  -19.69 3043 |  Mississippi Val.
1567  Chris Uwayo Jr            =  +0.11      108  |   -0.52 2223 |   +0.63  928 |   +0.00 1584 |  UTRGV
1568  Jaen Chatman              =  +0.11       84  |   +0.64 1023 |   -0.53 2244 |  +10.05  701 |  Rhode Island
1569  Seydina N'Diaye           =  +0.11      194  |   -0.67 2371 |   +0.78  768 |   +0.58 1518 |  FIU
1570  Jaylen Thompson           =  +0.11      193  |   -0.88 2547 |   +0.99  610 |   +2.07 1391 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Marvin McGhee IV          =  +0.10      163  |   +1.00  690 |   -0.90 2609 |   +9.21  754 |  UC Santa Barbara
1572  Will McClendon            =  +0.10      245  |   +0.87  808 |   -0.77 2482 |   +3.98 1217 |  Pepperdine
1573  Jackson Cooper            =  +0.10      257  |   -0.62 2316 |   +0.72  840 |   -1.86 1763 |  Indiana St.
1574  Del Jones                 =  +0.10      103  |   -0.92 2578 |   +1.02  588 |   +8.10  848 |  Seton Hall
1575  Levi Ball                 =  +0.10      199  |   -0.57 2275 |   +0.67  886 |   +5.42 1071 |  Kennesaw St.
1576  Andy Sigiscar             =  +0.09      188  |   -0.48 2178 |   +0.57  984 |   +0.85 1490 |  LMU (CA)
1577  Mikah Ballew              =  +0.09      271  |   +0.41 1255 |   -0.31 2011 |   -1.54 1730 |  CSUN
1578  Carter Bjerke             =  +0.09      344  |   +0.49 1174 |   -0.39 2098 |   +3.12 1298 |  St. Thomas (MN)
1579  B.B. Knight               =  +0.09       84  |   -0.23 1926 |   +0.32 1266 |   -1.51 1727 |  UTRGV
1580  Blake Forrest             =  +0.09      224  |   -0.28 1975 |   +0.37 1199 |   -4.37 2006 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Chance Trujillo           =  +0.09      280  |   -1.03 2671 |   +1.12  512 |   +2.71 1335 |  Hawaii
1582  Ognjen Stankovic          =  +0.09      263  |   -0.47 2174 |   +0.56  996 |   -4.41 2010 |  Manhattan
1583  Brandon Hall              =  +0.09       86  |   +0.45 1216 |   -0.36 2067 |   +6.25  994 |  Duquesne
1584  Isaiah Howard             =  +0.09      316  |   -0.15 1845 |   +0.24 1373 |   -2.80 1855 |  Grambling
1585  Jake Davis                =  +0.09      131  |   -1.42 2929 |   +1.51  294 |   -5.56 2122 |  Cal Poly
1586  Ali Diouf                 =  +0.09      103  |   +0.99  699 |   -0.90 2614 |   -3.81 1958 |  Quinnipiac
1587  Elijah Hulsewe            =  +0.09       84  |   +0.30 1364 |   -0.21 1902 |   +6.36  981 |  UCF
1588  Alex Atkinson             =  +0.08      146  |   -1.36 2893 |   +1.44  333 |   +5.29 1086 |  Towson
1589  Jasiah Jervis             =  +0.08      270  |   -0.59 2293 |   +0.67  882 |  +10.22  687 |  Michigan St.
1590  Brennan Miller            =  +0.08      219  |   +0.51 1141 |   -0.43 2135 |   -4.20 1985 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Elijah Parker             =  +0.08      150  |   +0.08 1595 |   -0.01 1648 |   -2.13 1793 |  Central Conn. St.
1592  Quintero Barnett          =  +0.08      284  |   -0.47 2167 |   +0.54 1014 |   -1.48 1722 |  Middle Tenn.
1593  Courtland Muldrew         =  +0.07      114  |   -0.24 1937 |   +0.32 1277 |  +10.11  698 |  Georgia Tech
1594  Vice Zanki                =  +0.07      105  |   +0.15 1531 |   -0.08 1730 |   -2.72 1847 |  La Salle
1595  Khani Rooths              =  +0.07      238  |   -1.04 2689 |   +1.11  516 |   +5.73 1042 |  Oklahoma
1596  Abijah Franklin           =  +0.07      246  |   +0.77  891 |   -0.70 2405 |   +5.49 1066 |  Furman
1597  Madison Durr              =  +0.07      267  |   -0.43 2123 |   +0.50 1059 |  -10.49 2557 |  Monmouth
1598  Xander Pintelon           =  +0.07      168  |   -0.39 2084 |   +0.46 1106 |   +6.97  938 |  Wake Forest
1599  Jayden Ndjigue            =  +0.07      110  |   -0.51 2204 |   +0.57  982 |   -4.40 2009 |  Massachusetts
1600  Shawn Simmons II          =  +0.07       83  |   +0.14 1540 |   -0.07 1724 |   +4.90 1126 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Amir Taylor               =  +0.07      218  |   -0.20 1894 |   +0.26 1347 |   +3.29 1279 |  Kennesaw St.
1602  Luke Skaljac              =  +0.07      212  |   +0.61 1056 |   -0.54 2260 |   +2.09 1385 |  Miami (OH)
1603  TJ Robinson               =  +0.07      226  |   +0.18 1500 |   -0.12 1785 |   -1.43 1718 |  Longwood
1604  Elidjah Savane            =  +0.06      225  |   -1.04 2678 |   +1.10  531 |   -1.06 1674 |  Ga. Southern
1605  Ethan Croley              =  +0.06      266  |   +1.06  650 |   -1.00 2702 |   -3.60 1935 |  Jacksonville St.
1606  Tahlan Pettway            =  +0.06      344  |   +1.21  565 |   -1.15 2809 |   +5.09 1105 |  UNCW
1607  Isaiah Malone             =  +0.06      161  |   +0.60 1063 |   -0.54 2256 |   +3.09 1302 |  UCF
1608  Tom House                 =  +0.06      294  |   +1.26  531 |   -1.20 2832 |   +5.53 1059 |  Furman
1609  Jack Medalie              =  +0.05      118  |   -0.56 2263 |   +0.62  942 |   -7.42 2288 |  Stonehill
1610  Gavin Headings            =  +0.05      115  |   +0.29 1373 |   -0.23 1917 |   -4.82 2049 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Jayden Harrington         =  +0.05      130  |   -1.04 2679 |   +1.09  539 |   -4.31 2004 |  Colgate
1612  Elijah Brooks             =  +0.05      195  |   -0.46 2156 |   +0.51 1039 |   -1.99 1778 |  FGCU
1613  Deng Garang               =  +0.05      105  |   +0.83  857 |   -0.78 2487 |   +3.51 1263 |  Illinois St.
1614  Dalton Scantlebury        =  +0.05      130  |   +0.11 1572 |   -0.06 1709 |   +0.90 1485 |  Penn
1615  Josh Hayes                =  +0.04      174  |   -1.00 2644 |   +1.04  573 |   -0.50 1627 |  Tarleton St.
1616  Ryan Zan                  =  +0.04      344  |   -0.43 2117 |   +0.47 1091 |   -2.11 1792 |  New Hampshire
1617  Brycen Blaine             =  +0.04      354  |   -0.96 2616 |   +1.00  596 |   +0.34 1556 |  East Carolina
1618  Tristan Thompson          =  +0.04      260  |   -1.40 2917 |   +1.43  340 |   -5.16 2088 |  Coastal Carolina
1619  Sasa Ciani                =  +0.03      133  |   -0.30 1996 |   +0.34 1243 |   -7.80 2325 |  Sacramento St.
1620  RJ Greer                  =  +0.03      140  |   +0.86  825 |   -0.82 2534 |   -3.72 1947 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Ernest Shelton            =  +0.03      250  |   +0.71  950 |   -0.68 2387 |  +10.96  640 |  Boston College
1622  TJ Crumble                =  +0.03      128  |   -0.85 2523 |   +0.88  679 |   +1.91 1409 |  North Texas
1623  Gioacchino Panzini        =  +0.03      119  |   -0.47 2168 |   +0.50 1064 |   +3.04 1308 |  Cornell
1624  Mikhail Pocknett          =  +0.03      213  |   +0.20 1474 |   -0.17 1848 |  -10.03 2519 |  Gardner-Webb
1625  Noah Pagotto              =  +0.03      321  |   -0.33 2017 |   +0.36 1218 |   -2.87 1861 |  Northern Ky.
1626  Jordan Pyke               =  +0.03      302  |   +0.53 1131 |   -0.50 2216 |   +5.21 1092 |  Arkansas St.
1627  Kareem Watson             =  +0.03      206  |   -0.64 2347 |   +0.67  884 |  -15.21 2874 |  Wagner
1628  Arterio Morris            =  +0.03      177  |   -0.48 2180 |   +0.50 1056 |   -2.26 1806 |  Tennessee St.
1629  Wyatt DeGraaf             =  +0.02      106  |   +0.12 1557 |   -0.10 1762 |   -0.44 1618 |  Brown
1630  Anthony Thompson          =  +0.02      199  |   -0.07 1757 |   +0.10 1533 |   +6.29  988 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Maki Johnson              =  +0.02      232  |   +1.87  260 |   -1.85 3132 |   +1.44 1440 |  ETSU
1632  Ashley Sims, II           =  +0.02      282  |   -0.34 2027 |   +0.36 1219 |  -10.80 2585 |  Southeastern La.
1633  Mantas Kocanas            =  +0.02      103  |   +0.14 1538 |   -0.12 1791 |   +5.03 1109 |  California
1634  Victory Onuetu            =  +0.02      107  |   -1.29 2854 |   +1.31  412 |   +3.12 1300 |  Wisconsin
1635  Charles Johnston          =  +0.02      268  |   +0.94  749 |   -0.92 2639 |   +4.84 1128 |  Furman
1636  BJ Omot                   =  +0.02      176  |   -0.22 1912 |   +0.23 1381 |   -3.44 1914 |  CSUN
1637  Kareem Thomas             =  +0.01       86  |   -1.81 3097 |   +1.83  159 |  +11.23  617 |  Seton Hall
1638  Cooper Noard              =  +0.01      298  |   +0.94  750 |   -0.93 2644 |   -2.35 1820 |  Samford
1639  DJ Sandi                  =  +0.01      134  |   -0.76 2448 |   +0.77  776 |   -1.49 1725 |  American
1640  Zsombor Maronka           =  +0.01      119  |   +1.00  691 |   -0.99 2696 |  +11.01  635 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Ashton Reynolds           =  +0.01      158  |   -0.34 2038 |   +0.35 1222 |   -6.78 2225 |  Central Conn. St.
1642  Katrelle Harmon           =  +0.01      230  |   +0.11 1566 |   -0.10 1769 |   +3.25 1283 |  Creighton
1643  Jaren Curtis              =  +0.01      107  |   +0.37 1296 |   -0.36 2062 |  -14.54 2841 |  Wagner
1644  Hamad Mousa               =  +0.01      261  |   +0.54 1115 |   -0.53 2247 |   -7.57 2306 |  Cal Poly
1645  Tyrin Jones               =  +0.01      357  |   +0.88  797 |   -0.87 2581 |   -1.22 1686 |  UNLV
1646  Mitchell Taylor           =  +0.01      189  |   -0.77 2463 |   +0.78  766 |   -2.33 1816 |  South Carolina St.
1647  Freddie Dilione V         =  +0.01      205  |   -1.87 3119 |   +1.88  136 |   +7.01  934 |  Georgia
1648  Javion Guy-King           =  +0.01      157  |   -0.55 2258 |   +0.56 1000 |   -2.30 1813 |  Ball St.
1649  Elhadji Diallo            =  +0.01      137  |   -1.46 2955 |   +1.46  319 |   -1.08 1675 |  UMass Lowell
1650  Boden Williams            =  -0.00      282  |   +0.19 1490 |   -0.19 1871 |   -4.26 1996 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Cameron Jackson           =  -0.00      179  |   +0.75  911 |   -0.75 2456 |   -3.81 1957 |  Radford
1652  Oliver Kullamäe           =  -0.00      183  |   +0.24 1431 |   -0.24 1928 |   +4.10 1204 |  San Jose St.
1653  Dimitri Clerc             =  -0.01       96  |   -0.25 1945 |   +0.25 1365 |   +0.39 1545 |  Massachusetts
1654  Max Majerle               =  -0.01      144  |   +1.31  508 |   -1.32 2896 |   -9.79 2498 |  Northern Ariz.
1655  Quentin Heady             =  -0.01      132  |   +1.33  492 |   -1.34 2913 |   -9.88 2511 |  Bethune-Cookman
1656  Shaun Wysocki             =  -0.01      387  |   +0.55 1102 |   -0.56 2282 |   -4.86 2053 |  Denver
1657  Chudi Dioramma            =  -0.02      160  |   +0.10 1586 |   -0.11 1781 |   +2.48 1351 |  CSU Bakersfield
1658  Jarred Hall               =  -0.02      135  |   +0.69  973 |   -0.71 2413 |   -1.46 1719 |  Middle Tenn.
1659  Cole Crissman             =  -0.02       88  |   -0.89 2558 |   +0.87  693 |   -1.85 1762 |  Ga. Southern
1660  Bowyn Beatty              =  -0.02      119  |   +0.41 1246 |   -0.43 2140 |   -3.74 1949 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Jaeden Roberts            =  -0.02      212  |   +0.21 1462 |   -0.23 1919 |   -7.63 2314 |  Western Caro.
1662  Nate Guerengomba          =  -0.02      146  |   +0.76  899 |   -0.79 2493 |   -6.50 2211 |  Quinnipiac
1663  Justus McNair             =  -0.03      213  |   +0.03 1659 |   -0.05 1706 |   +2.14 1380 |  Valparaiso
1664  Liam McChesney            =  -0.03      185  |   +0.35 1311 |   -0.38 2088 |   -4.97 2066 |  Manhattan
1665  Diego Garavaglia          =  -0.03       92  |   +0.61 1053 |   -0.64 2356 |   +8.77  792 |  Rutgers
1666  Assane Diop               =  -0.03      320  |   +1.06  649 |   -1.09 2777 |   +1.96 1402 |  Kansas City
1667  Chaze Harris              =  -0.03      194  |   +0.85  830 |   -0.88 2593 |   +4.16 1199 |  Charlotte
1668  Bradey Henige             =  -0.03      269  |   +0.95  741 |   -0.98 2692 |   +0.38 1548 |  Fresno St.
1669  Ryan Agarwal              =  -0.03      235  |   -0.38 2070 |   +0.34 1235 |   +2.05 1394 |  Loyola Chicago
1670  Nikola Janicic            =  -0.04      173  |   -0.78 2465 |   +0.74  814 |   +2.32 1366 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Tolu Samuels              =  -0.04       82  |   -0.05 1729 |   +0.02 1620 |   +4.80 1136 |  NIU
1672  Christopher Parker        =  -0.04      159  |   -1.21 2804 |   +1.18  475 |   -4.53 2017 |  South Carolina St.
1673  Mason Ritter              =  -0.04      263  |   +0.39 1282 |   -0.43 2131 |   +3.96 1220 |  Columbia
1674  Jayden Dawson             =  -0.04      234  |   -0.26 1949 |   +0.22 1398 |   +3.07 1304 |  Loyola Chicago
1675  Tyler Nelson              =  -0.04      267  |   +1.35  482 |   -1.39 2948 |   +5.32 1084 |  UNCW
1676  Jalen Lyn                 =  -0.04      193  |   +0.73  930 |   -0.77 2483 |   -4.74 2045 |  Little Rock
1677  Momo Nkugwa               =  -0.04      276  |   +0.87  815 |   -0.91 2622 |   -4.89 2057 |  Vermont
1678  James Brown               =  -0.04      304  |   -0.10 1791 |   +0.06 1579 |   -1.31 1704 |  Howard
1679  Josh Jones                =  -0.04      196  |   -0.69 2384 |   +0.65  913 |   -0.80 1650 |  North Dakota
1680  Bailey Nunn               =  -0.05      216  |   -0.14 1827 |   +0.09 1540 |   +0.26 1564 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Ndewedo Newbury           =  -0.05      189  |   -1.15 2768 |   +1.10  532 |   +4.80 1135 |  San Francisco
1682  Clayton Parker            =  -0.05      249  |   +1.66  339 |   -1.71 3097 |   -7.30 2277 |  Morehead St.
1683  Will Lovings-Watts        =  -0.05      290  |   +0.87  809 |   -0.92 2636 |   -9.88 2509 |  Chicago St.
1684  Quentin Duncan            =  -0.05      169  |   -0.45 2142 |   +0.40 1166 |   -8.53 2380 |  NJIT
1685  Tim Franks                =  -0.05      280  |   +0.09 1590 |   -0.15 1821 |   +1.73 1426 |  St. Thomas (MN)
1686  Taye Moore                =  -0.06      205  |   -0.70 2396 |   +0.64  915 |   -7.62 2311 |  Western Ill.
1687  Demetrius Lilley          =  -0.06      258  |   +0.04 1649 |   -0.10 1763 |   -1.18 1683 |  Binghamton
1688  Tan Yildizoglu            =  -0.06      269  |   -0.24 1936 |   +0.19 1441 |   +4.92 1124 |  Siena
1689  Tyler Behrend             =  -0.06      163  |   +0.18 1494 |   -0.24 1931 |   +6.51  968 |  Grand Canyon
1690  Alon Michaeli             =  -0.06      142  |   -0.54 2239 |   +0.48 1084 |   +4.44 1166 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Jasraj Gill               =  -0.06      281  |   +0.20 1471 |   -0.27 1956 |   -2.34 1819 |  Lafayette
1692  Mari Jordan               =  -0.07      212  |   -0.34 2034 |   +0.27 1328 |  -12.09 2677 |  Bethune-Cookman
1693  Jay Tyler                 =  -0.07      213  |   -0.02 1701 |   -0.05 1704 |   +0.97 1477 |  Louisiana Tech
1694  Christian King            =  -0.07      197  |   +0.64 1014 |   -0.72 2421 |   -4.25 1991 |  Montana St.
1695  Stefanos Spartalis        =  -0.07      335  |   -0.80 2481 |   +0.73  829 |  -10.02 2518 |  Monmouth
1696  Jean Lafleur              =  -0.07      110  |   -0.41 2094 |   +0.33 1252 |  -18.27 2998 |  ULM
1697  Bryson Wilson             =  -0.07      124  |   -0.47 2175 |   +0.40 1168 |   -5.83 2155 |  Saint Peter's
1698  Alier Maluk               =  -0.08      200  |   +0.95  738 |   -1.03 2725 |   +4.94 1123 |  McNeese
1699  Chuck Love III            =  -0.08      180  |   -0.07 1755 |   -0.00 1647 |   -6.20 2181 |  Austin Peay
1700  Timotej Malovec           =  -0.08      207  |   +0.82  861 |   -0.90 2608 |   -4.84 2051 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Tiger Cuff                =  -0.08       88  |   -0.46 2149 |   +0.38 1191 |   +2.68 1338 |  Hawaii
1702  Owen Mackay               =  -0.08      286  |   -0.01 1696 |   -0.07 1721 |   -6.28 2188 |  Utah Tech
1703  Danny Carbuccia           =  -0.08      287  |   -1.14 2762 |   +1.06  562 |   +0.07 1575 |  Massachusetts
1704  Malik Messina-Moore       =  -0.08      271  |   +0.85  833 |   -0.93 2645 |   +1.99 1396 |  Illinois St.
1705  Amari McCottry            =  -0.08      293  |   -0.83 2509 |   +0.75  798 |   +4.06 1208 |  Saint Louis
1706  Kevin Paul Jr.            =  -0.08      154  |   +0.48 1189 |   -0.56 2273 |   -4.29 1999 |  Alabama A&M
1707  Cam Thrower               =  -0.08      154  |   +0.05 1634 |   -0.13 1803 |   -5.02 2073 |  Elon
1708  Kade Sebastian            =  -0.09      146  |   +0.35 1314 |   -0.44 2151 |   -3.02 1877 |  American
1709  Oskar Stumer              =  -0.09      310  |   +0.32 1341 |   -0.41 2118 |   -5.06 2075 |  Denver
1710  KK Robinson               =  -0.09      132  |   -0.32 2003 |   +0.22 1390 |   -7.29 2276 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Bol Dengdit               =  -0.10      230  |   -0.57 2274 |   +0.48 1083 |   +2.78 1327 |  Hawaii
1712  Jack Payne                =  -0.10      313  |   -0.21 1904 |   +0.11 1518 |   -6.31 2191 |  Long Beach St.
1713  Zack Parks                =  -0.10      244  |   -0.06 1740 |   -0.04 1687 |   -1.70 1748 |  North Dakota
1714  Eli Sancomb               =  -0.10      259  |   +0.64 1018 |   -0.74 2454 |   +0.38 1547 |  Liberty
1715  Trashaun Combs-Pierce     =  -0.10       96  |   -0.59 2295 |   +0.49 1075 |   -4.98 2067 |  Louisiana Tech
1716  Kendrick De Luna          =  -0.10      165  |   -0.59 2301 |   +0.49 1072 |   -0.70 1641 |  Cal St. Fullerton
1717  Filip Borovicanin         =  -0.10      316  |   -0.07 1761 |   -0.03 1679 |   +8.57  811 |  Xavier
1718  Michael Walz              =  -0.11      187  |   -0.68 2380 |   +0.58  974 |   +4.37 1179 |  Charlotte
1719  Elías Pálsson             =  -0.11       82  |   +0.20 1473 |   -0.31 2002 |  -10.98 2606 |  Detroit Mercy
1720  Christian Nitu            =  -0.11      171  |   -0.28 1967 |   +0.17 1457 |   +3.99 1216 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Carlos Varela             =  -0.11      247  |   -1.12 2747 |   +1.01  592 |   -7.14 2258 |  UMBC
1722  Eric Acker                =  -0.11      339  |   -0.22 1916 |   +0.12 1513 |   -4.25 1993 |  Northern Ky.
1723  Mohamed Sankhe            =  -0.11      139  |   -0.81 2491 |   +0.70  860 |   -3.18 1891 |  Washington St.
1724  Bradyn Hubbard            =  -0.11      200  |   +1.34  488 |   -1.45 2987 |   -4.99 2070 |  Little Rock
1725  Rickey Ballard            =  -0.12      310  |   +0.32 1347 |   -0.43 2138 |   -5.69 2140 |  Queens (NC)
1726  Ryan Kalambay             =  -0.12      124  |   -1.11 2741 |   +1.00  604 |   +2.25 1374 |  St. Bonaventure
1727  Aliou Maiga               =  -0.12      103  |   +0.18 1503 |   -0.30 1995 |   +5.02 1111 |  Arkansas St.
1728  Trent Middleton Jr.       =  -0.12      139  |   -0.46 2162 |   +0.34 1233 |   -4.87 2056 |  Louisiana
1729  Mert Kocagozoglu          =  -0.12      127  |   +0.73  929 |   -0.85 2560 |   -7.78 2324 |  Bucknell
1730  Isaiah Abraham            =  -0.13      262  |   +0.06 1617 |   -0.19 1873 |   -1.29 1699 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Ramel Bethea              =  -0.13       85  |   -0.52 2226 |   +0.40 1171 |   -5.24 2099 |  The Citadel
1732  Keyon Kensie Jr.          =  -0.13      111  |   -0.18 1879 |   +0.05 1588 |   +3.33 1276 |  Nevada
1733  Kordrick Turner           =  -0.13      208  |   -0.59 2299 |   +0.46 1101 |   -7.28 2272 |  Northwestern St.
1734  Francis Chukwudebelu      =  -0.13       86  |   -0.47 2170 |   +0.34 1247 |   +1.90 1410 |  Santa Clara
1735  Anthony Smith lll         =  -0.14      310  |   +2.21  153 |   -2.34 3214 |   -8.22 2356 |  Winthrop
1736  Jeremiah Jenkins          =  -0.14      342  |   -0.14 1832 |   -0.00 1643 |   -1.68 1745 |  Brown
1737  Carter Evanson            =  -0.14      276  |   -0.11 1804 |   -0.03 1680 |   -1.62 1739 |  North Dakota
1738  Kota Suttle Jr.           =  -0.14      118  |   -0.13 1819 |   -0.01 1656 |   -2.30 1812 |  UNLV
1739  Mayar Wol                 =  -0.14       95  |   -0.83 2505 |   +0.69  869 |   +7.39  906 |  Seton Hall
1740  Ylan Esso Essis           =  -0.14      248  |   -0.32 2011 |   +0.18 1444 |   +2.08 1389 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Youssouf Traore           =  -0.15      167  |   +0.97  714 |   -1.12 2797 |   +4.78 1137 |  UTEP
1742  Kareem Stagg              =  -0.15      218  |   +1.50  391 |   -1.65 3072 |   +4.24 1191 |  Georgia
1743  Leo Ricketts              =  -0.15      245  |   -0.12 1814 |   -0.03 1675 |   -9.27 2443 |  Loyola Maryland
1744  Antoine Hurns             =  -0.15      140  |   -0.33 2013 |   +0.18 1450 |   +3.15 1293 |  N.C. A&T
1745  Dwayne Pierce             =  -0.15      295  |   +0.19 1489 |   -0.34 2030 |   -4.61 2031 |  Grambling
1746  Andrew Ball               =  -0.15      164  |   +0.41 1251 |   -0.56 2276 |   +1.80 1418 |  Richmond
1747  Malik Abdullahi           =  -0.15      215  |   -0.37 2066 |   +0.22 1395 |   -0.61 1637 |  Princeton
1748  Jaylen Washington         =  -0.16      274  |   -0.73 2420 |   +0.58  976 |   +3.66 1246 |  Western Mich.
1749  Akbar Waheed III          =  -0.16       88  |   -0.79 2471 |   +0.63  931 |   +2.72 1332 |  St. Bonaventure
1750  Brenden Moss              =  -0.16      131  |   -0.40 2090 |   +0.24 1372 |   -1.59 1735 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Kylan Howze               =  -0.17      201  |   -0.61 2306 |   +0.44 1129 |   +3.65 1247 |  Old Dominion
1752  Mathis Courbon            =  -0.17      115  |   -0.49 2187 |   +0.32 1275 |  +10.78  650 |  Murray St.
1753  Zamoku Weluche-Ume        =  -0.17       88  |   -0.31 2000 |   +0.14 1480 |   +0.42 1544 |  Old Dominion
1754  Jase Butler               =  -0.17      381  |   +1.17  589 |   -1.34 2912 |   +0.57 1519 |  Colorado St.
1755  Jed Miller                =  -0.17      226  |   +0.23 1449 |   -0.40 2102 |   -4.30 2001 |  Montana St.
1756  Tyler Lundblade           =  -0.17      207  |   -0.77 2452 |   +0.60  953 |   +5.00 1114 |  Tennessee
1757  Nate Malosa               =  -0.17      229  |   -1.52 2992 |   +1.35  386 |  -12.44 2707 |  Milwaukee
1758  Declan Wucherpfennig      =  -0.17      288  |   -1.48 2967 |   +1.31  411 |   +3.44 1270 |  Fairfield
1759  KC Ibekwe                 =  -0.17      172  |   -0.86 2526 |   +0.68  871 |   -2.57 1840 |  Portland St.
1760  Jaden Johnson             =  -0.18      256  |   +1.33  490 |   -1.51 3012 |   -2.57 1839 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Myles Walker              =  -0.18      109  |   -0.43 2130 |   +0.26 1357 |   +1.85 1415 |  Nevada
1762  Phat Phat Brooks          =  -0.18      321  |   +0.54 1109 |   -0.72 2432 |   -7.04 2251 |  Central Mich.
1763  Sash Gavalyugov           =  -0.18      228  |   +0.45 1221 |   -0.63 2350 |   +4.28 1188 |  Santa Clara
1764  Samuel Nosakhare          =  -0.19      223  |   +0.27 1389 |   -0.46 2174 |   -9.43 2463 |  Gardner-Webb
1765  Stephen Williams          =  -0.19      251  |   +0.84  836 |   -1.03 2730 |   +1.16 1465 |  South Alabama
1766  Anthony Ruffolo           =  -0.19      340  |   -0.02 1704 |   -0.17 1850 |   -0.67 1640 |  Charleston So.
1767  Jackson Paveletzke        =  -0.19      269  |   +0.35 1319 |   -0.54 2253 |   +2.68 1337 |  Ohio
1768  Nehemiah Lawrence         =  -0.19      106  |   -0.91 2570 |   +0.72  839 |  -12.78 2730 |  Hampton
1769  Drew Steffe               =  -0.19      262  |   -0.26 1953 |   +0.07 1561 |   -4.02 1968 |  Buffalo
1770  Junjie Wang               =  -0.19      284  |   -1.05 2695 |   +0.86  698 |   -1.35 1707 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Anquan Boldin Jr.         =  -0.19      207  |   +0.21 1466 |   -0.40 2106 |   -8.71 2394 |  Stonehill
1772  Leroy Kelly IV            =  -0.20      273  |   -1.26 2839 |   +1.07  561 |   -2.80 1854 |  Tarleton St.
1773  Noah Williams             =  -0.20      159  |   -1.34 2887 |   +1.14  498 |   -4.56 2025 |  Bradley
1774  Terrell Wright            =  -0.20      155  |   -0.51 2213 |   +0.31 1283 |   -4.69 2038 |  UTRGV
1775  Marcus Overstreet         =  -0.20       82  |   -0.10 1798 |   -0.10 1764 |   -7.20 2265 |  Southern Miss.
1776  Rashaad Williams          =  -0.20      221  |   +0.19 1483 |   -0.39 2099 |   -0.53 1632 |  Ga. Southern
1777  Osmar Garcia-Araujo       =  -0.20      115  |   -0.31 1998 |   +0.11 1524 |   -3.38 1910 |  Liberty
1778  Anthony Robinson          =  -0.20      241  |   +1.05  660 |   -1.25 2859 |   +3.08 1303 |  Pepperdine
1779  Todd Jones Jr.            =  -0.20       87  |   +0.06 1620 |   -0.27 1952 |   -6.84 2233 |  Louisiana
1780  Sheridan Sharp            =  -0.20      272  |   -0.89 2553 |   +0.68  872 |  -10.15 2526 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Colt Langdon              =  -0.21      106  |   +0.07 1606 |   -0.28 1971 |   +1.89 1411 |  Marshall
1782  Trevor Manhertz           =  -0.21      129  |   +0.63 1029 |   -0.83 2542 |  +11.52  592 |  Indiana
1783  Colton Watson             =  -0.21       91  |   -0.33 2018 |   +0.12 1503 |   -3.51 1920 |  Lehigh
1784  Josh Ahayere              =  -0.21      277  |   +0.74  917 |   -0.95 2660 |   -4.57 2026 |  Colgate
1785  Julian Adigun             =  -0.21       92  |   -0.18 1881 |   -0.03 1677 |  -10.48 2555 |  Harvard
1786  Eli Wilborn               =  -0.21      182  |   -1.62 3042 |   +1.41  354 |   -4.64 2035 |  Merrimack
1787  Stevie Elam               =  -0.21      215  |   +0.36 1301 |   -0.57 2291 |   +1.46 1438 |  Miami (OH)
1788  Japhet Moupadele          =  -0.21      184  |   -0.41 2099 |   +0.20 1424 |   -5.06 2077 |  Youngstown St.
1789  Victor Yimga Moukouri     =  -0.22      138  |   +0.17 1516 |   -0.38 2093 |   -4.58 2027 |  Abilene Christian
1790  Jaylen Colon              =  -0.22      326  |   +0.30 1360 |   -0.52 2238 |   -0.47 1625 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  MJ Thomas                 =  -0.22      153  |   +0.02 1668 |   -0.24 1927 |   -2.23 1804 |  UNLV
1792  Dace Pleasant             =  -0.22      152  |   -1.42 2928 |   +1.20  460 |  -10.49 2558 |  Omaha
1793  Tey Barbour               =  -0.22      265  |   +0.16 1520 |   -0.38 2092 |   -7.75 2322 |  Harvard
1794  Larry Johnson             =  -0.22      267  |   +0.82  864 |   -1.04 2739 |   +3.99 1214 |  McNeese
1795  Justin Moore              =  -0.23      321  |   -0.28 1968 |   +0.05 1586 |   -6.77 2224 |  Hofstra
1796  Joe Sayler                =  -0.23      300  |   +0.67  986 |   -0.90 2617 |   +3.52 1260 |  South Dakota St.
1797  Josh Harris               =  -0.23      276  |   +0.67  988 |   -0.90 2616 |   +1.11 1468 |  Fla. Atlantic
1798  Ruey Ruey                 =  -0.24      251  |   -0.32 2012 |   +0.09 1542 |   -2.52 1838 |  Niagara
1799  Erwann Bussing            =  -0.24      157  |   -0.62 2319 |   +0.38 1185 |   -5.36 2107 |  UAlbany
1800  Ja'Corey Lipkins          =  -0.24      225  |   -0.14 1833 |   -0.10 1765 |   -5.41 2112 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Ryan Lafferty             =  -0.24      153  |   -0.46 2158 |   +0.22 1389 |   -3.55 1926 |  Idaho
1802  Malik Ferguson            =  -0.24      169  |   -0.55 2256 |   +0.31 1286 |  -19.80 3048 |  Southern U.
1803  Ogbe Uagboe               =  -0.24      151  |   -0.27 1960 |   +0.03 1605 |   -5.23 2098 |  Cleveland St.
1804  Owen Kelly                =  -0.25      290  |   -0.33 2021 |   +0.09 1544 |   -2.63 1843 |  Lafayette
1805  Jack Daugherty            =  -0.25       84  |   -0.20 1899 |   -0.04 1689 |   -2.06 1785 |  NIU
1806  Carmelo Adkins            =  -0.25      301  |   -0.16 1850 |   -0.09 1754 |   +1.86 1413 |  Rice
1807  Luka Skoric               =  -0.25      142  |   -0.95 2603 |   +0.70  855 |   +6.50  970 |  San Diego St.
1808  Matt Bewley               =  -0.25      104  |   -0.55 2252 |   +0.30 1302 |  -10.80 2584 |  LIU
1809  Josiah Johnson            =  -0.25      192  |   -0.73 2415 |   +0.47 1088 |   +1.24 1459 |  UC Irvine
1810  Louis Hutchinson          =  -0.26      139  |   -0.46 2155 |   +0.20 1416 |  -13.51 2776 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Markus Maxwell-Grimes     =  -0.26      117  |   +0.41 1261 |   -0.66 2375 |  -10.67 2572 |  Mercyhurst
1812  Jack Karasinski           =  -0.26      230  |   +0.31 1355 |   -0.56 2281 |   -4.03 1970 |  Northwestern
1813  Amir Lindsey              =  -0.26      284  |   -0.17 1867 |   -0.09 1747 |   +4.91 1125 |  Fordham
1814  Anthony Gause             =  -0.26       88  |   -0.15 1843 |   -0.11 1778 |  -23.27 3131 |  Prairie View
1815  Daniel Rouzan             =  -0.26      137  |   +0.67  990 |   -0.93 2647 |  -14.13 2816 |  Bethune-Cookman
1816  Elijah Garner             =  -0.26      200  |   +0.44 1228 |   -0.70 2406 |   -9.37 2456 |  Idaho St.
1817  Joshua Skinner            =  -0.26      174  |   -1.43 2933 |   +1.16  487 |   -9.65 2482 |  LIU
1818  Cameron Ward              =  -0.26      207  |   +0.28 1380 |   -0.54 2258 |   +8.68  802 |  Michigan St.
1819  Aaron Gutman              =  -0.26      242  |   -0.50 2195 |   +0.23 1383 |   -1.30 1702 |  Evansville
1820  Hayden Johns              =  -0.26      190  |   -0.52 2227 |   +0.26 1350 |   -5.85 2157 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Almar Atlason             =  -0.27      221  |   +0.59 1073 |   -0.85 2559 |   +1.77 1420 |  Miami (OH)
1822  JaVaughn Hannah           =  -0.27      302  |   +0.63 1028 |   -0.90 2613 |   +4.18 1196 |  San Jose St.
1823  Caleb Jones               =  -0.27      354  |   +1.96  226 |   -2.23 3196 |   -7.54 2303 |  Queens (NC)
1824  Aiden Derkack             =  -0.27      327  |   -0.38 2074 |   +0.11 1521 |   +3.13 1296 |  Dayton
1825  Patrick Tivnan Jr.        =  -0.27      136  |   +0.17 1514 |   -0.44 2143 |   +0.64 1511 |  Dartmouth
1826  Aaron Womack III          =  -0.27      215  |   +0.23 1450 |   -0.50 2214 |  -12.07 2675 |  Milwaukee
1827  Aaron Clark               =  -0.27      259  |   +0.65 1005 |   -0.92 2642 |   -5.17 2092 |  Little Rock
1828  Dean Shepherd             =  -0.28      134  |   -0.13 1820 |   -0.14 1816 |   +0.61 1514 |  Delaware St.
1829  Collin O'Connor           =  -0.28      123  |   +0.07 1612 |   -0.34 2040 |   +1.70 1429 |  Stony Brook
1830  Pape N'Diaye              =  -0.28      122  |   -1.01 2656 |   +0.73  817 |   -4.61 2029 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Jaylen Hunter-Coleman     =  -0.28       97  |   -0.21 1901 |   -0.07 1728 |   +0.49 1532 |  San Francisco
1832  Julius Halaifonua         =  -0.28      237  |   +0.29 1370 |   -0.57 2290 |   +8.27  835 |  Oklahoma St.
1833  Colin Hardrick            =  -0.28      189  |   +0.58 1080 |   -0.86 2562 |   -0.39 1612 |  NIU
1834  TJ Coulter                =  -0.28      145  |   +0.19 1480 |   -0.48 2188 |   +5.58 1057 |  Nevada
1835  Luka Toews                =  -0.28      204  |   -0.74 2422 |   +0.45 1113 |   +4.45 1164 |  Furman
1836  Kyrone Alexander          =  -0.28      376  |   -0.27 1958 |   -0.01 1660 |   +1.10 1470 |  Boston U.
1837  Chase Cormier             =  -0.29      221  |   -0.67 2370 |   +0.38 1184 |   -5.98 2169 |  The Citadel
1838  Noah Otshudi              =  -0.29      340  |   -0.74 2427 |   +0.45 1110 |   +2.47 1353 |  Marshall
1839  Brandon Ivery             =  -0.29       95  |   -0.86 2531 |   +0.57  980 |   -0.35 1609 |  N.C. A&T
1840  Jaiden Martin             =  -0.29      195  |   +0.49 1173 |   -0.78 2490 |   +0.45 1538 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Tiernan Stynes            =  -0.29      245  |   +1.03  666 |   -1.32 2902 |   -0.91 1661 |  Cal St. Fullerton
1842  KJ Martin Jr.             =  -0.29      217  |   +0.54 1122 |   -0.83 2537 |   +3.63 1249 |  San Jose St.
1843  Quante Berry              =  -0.30      279  |   +0.54 1107 |   -0.84 2544 |   +4.77 1140 |  Lamar University
1844  Amar Hot                  =  -0.30      102  |   +0.50 1153 |   -0.80 2509 |  -11.47 2632 |  East Texas A&M
1845  AJ Casey                  =  -0.30      106  |   -0.16 1859 |   -0.13 1801 |   +0.86 1489 |  Evansville
1846  Musa Sagnia               =  -0.30      123  |   -0.52 2220 |   +0.22 1391 |   +6.53  965 |  Virginia Tech
1847  Mikhail Dulkay            =  -0.30      158  |   -0.94 2592 |   +0.64  918 |   -8.00 2340 |  Louisiana
1848  Felipe Patino             =  -0.30      195  |   -0.89 2557 |   +0.58  967 |   -8.19 2354 |  Stonehill
1849  Myles Blackley            =  -0.30      235  |   -0.67 2368 |   +0.36 1209 |   -4.61 2030 |  New Hampshire
1850  Terron Garrett            =  -0.31      226  |   +0.38 1285 |   -0.69 2400 |   +2.73 1329 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  David Thomas              =  -0.31      340  |   +0.61 1051 |   -0.92 2629 |   +2.13 1382 |  Georgia St.
1852  Rodrigo Farias            =  -0.31      127  |   -0.37 2064 |   +0.06 1572 |   -6.93 2244 |  West Florida
1853  Lionel Larvadain          =  -0.31      120  |   -0.98 2629 |   +0.67  881 |  -20.07 3061 |  Southern U.
1854  Luke Susko                =  -0.31      189  |   +0.23 1444 |   -0.54 2257 |   +3.20 1287 |  Southern Ill.
1855  Tayeshaun Smith           =  -0.31      142  |   -0.51 2211 |   +0.20 1415 |   -8.88 2410 |  Western Caro.
1856  Trevor Polite             =  -0.31      146  |   +1.55  375 |   -1.86 3136 |   -2.20 1801 |  NIU
1857  Easton Reagan             =  -0.31      209  |   -1.26 2834 |   +0.95  634 |   -3.25 1898 |  UC Riverside
1858  Angelo Ciaravino          =  -0.31      314  |   -0.16 1848 |   -0.15 1829 |   -2.81 1857 |  Northwestern
1859  Drew Fuquay               =  -0.31      150  |   -1.11 2743 |   +0.80  748 |   -7.61 2310 |  Coastal Carolina
1860  Josh Ward                 =  -0.31      308  |   +0.32 1345 |   -0.63 2347 |   -1.48 1723 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Ricky Liburd              =  -0.31      224  |   -0.12 1811 |   -0.19 1876 |   +2.96 1314 |  Michigan
1862  Janis Jünemann            =  -0.31       82  |   +0.34 1321 |   -0.66 2372 |   +1.74 1423 |  Western Mich.
1863  Mathieu Grujicic          =  -0.31      282  |   -0.42 2105 |   +0.10 1526 |   -5.71 2141 |  Radford
1864  Jacoby Hill               =  -0.32      247  |   -0.74 2425 |   +0.42 1141 |   +3.72 1240 |  Kennesaw St.
1865  Justin Houser             =  -0.32      191  |   -0.57 2270 |   +0.25 1361 |   -3.89 1962 |  FGCU
1866  Ryan Sabol                =  -0.32       89  |   -0.12 1809 |   -0.20 1892 |   +8.51  814 |  Providence
1867  BB.WASHINGTON             =  -0.32      148  |   +0.18 1501 |   -0.51 2221 |   -1.14 1678 |  FGCU
1868  Tony Duckett              =  -0.33      234  |   -0.05 1726 |   -0.27 1963 |   -4.13 1975 |  UC Riverside
1869  Chancellor Perkins        =  -0.33      102  |   -0.28 1965 |   -0.05 1701 |   -7.47 2294 |  Grambling
1870  Jack Browder              =  -0.33      121  |   +0.55 1101 |   -0.88 2590 |   -0.77 1648 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  JaVar Daniel              =  -0.33       89  |   -0.47 2176 |   +0.15 1479 |   -3.59 1934 |  Tarleton St.
1872  Robbie Long III           =  -0.33      159  |   -0.54 2240 |   +0.21 1413 |   -7.53 2301 |  Loyola Maryland
1873  Sammie Yeanay             =  -0.33      223  |   -0.54 2247 |   +0.21 1407 |   +6.20 1000 |  California
1874  Mason Fuentes             =  -0.33       94  |   -0.58 2278 |   +0.24 1368 |  -19.72 3045 |  Stetson
1875  Emanuel Richards          =  -0.33      238  |   -0.45 2145 |   +0.12 1508 |   +1.18 1463 |  Eastern Mich.
1876  Ty Robinson               =  -0.34      210  |   -0.28 1964 |   -0.06 1710 |   -8.99 2423 |  Central Ark.
1877  Alex Dupre                =  -0.34       95  |   +0.04 1646 |   -0.38 2087 |   +0.80 1495 |  Utah Tech
1878  Alexander Leeth           =  -0.34      140  |   -0.89 2554 |   +0.55 1008 |   -1.38 1713 |  Rice
1879  Ousseynou Sambe           =  -0.34      143  |   -0.68 2378 |   +0.34 1242 |   -1.27 1695 |  UT Martin
1880  Zach Howell               =  -0.34      255  |   +0.70  958 |   -1.05 2741 |   +1.49 1436 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Trent Sisley              =  -0.34      100  |   +0.30 1356 |   -0.65 2362 |  +11.21  620 |  Indiana
1882  Joe Hurlburt              =  -0.34      247  |   +0.54 1105 |   -0.89 2598 |   -5.76 2147 |  The Citadel
1883  Jared Taylor              =  -0.35      161  |   -1.43 2939 |   +1.09  540 |  -10.26 2537 |  Nicholls
1884  Angelo Brizzi             =  -0.35       95  |   +0.03 1655 |   -0.38 2086 |   +2.95 1315 |  North Carolina
1885  Zaxton King               =  -0.35      141  |   -1.61 3037 |   +1.26  429 |   +1.70 1430 |  Illinois St.
1886  BJ Ward                   =  -0.35      303  |   +0.34 1326 |   -0.69 2398 |   -1.56 1733 |  ETSU
1887  Dayan Nessah              =  -0.35      221  |   -0.35 2042 |   -0.00 1645 |   +2.81 1326 |  Loyola Chicago
1888  Krystian Lewis            =  -0.35      385  |   +0.28 1385 |   -0.63 2345 |   +0.45 1537 |  Tulane
1889  Cameron Grant             =  -0.35      275  |   +0.74  923 |   -1.09 2774 |   -7.43 2289 |  UNC Greensboro
1890  Tate McCubbin             =  -0.35      178  |   +1.34  486 |   -1.69 3089 |   -6.07 2173 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Greg Jones                =  -0.35      239  |   +0.33 1337 |   -0.68 2392 |   -2.75 1850 |  American
1892  Jovan Jester Jr.          =  -0.35      220  |   -0.19 1887 |   -0.17 1843 |   +0.50 1531 |  UC Irvine
1893  Andrew Urosevic           =  -0.36       91  |   -0.34 2037 |   -0.01 1658 |   -4.92 2062 |  Lehigh
1894  Luca Ace-Nasteski         =  -0.36      142  |   -1.12 2749 |   +0.77  787 |   -8.81 2403 |  Harvard
1895  Jackson Holcombe          =  -0.36      284  |   -0.50 2194 |   +0.14 1484 |   +0.44 1543 |  Utah
1896  Noah Treadwell            =  -0.36      218  |   -0.72 2414 |   +0.37 1206 |   -5.14 2087 |  South Carolina St.
1897  Juan Cranford, Jr.        =  -0.36      152  |   +0.30 1365 |   -0.66 2377 |   -1.24 1689 |  Bowling Green
1898  Osiris Grady              =  -0.37      204  |   -0.95 2602 |   +0.58  969 |   -9.43 2462 |  Sacramento St.
1899  Michelangelo Oberti       =  -0.37      266  |   +1.00  694 |   -1.37 2933 |   +0.03 1579 |  Boston U.
1900  Latief Lorenzano-White    =  -0.37      258  |   -0.24 1931 |   -0.14 1804 |   -1.83 1759 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Shareef Jackson           =  -0.37      254  |   -0.59 2298 |   +0.22 1394 |   -3.08 1883 |  Lafayette
1902  Rashund Washington Jr     =  -0.37      250  |   -0.19 1888 |   -0.19 1865 |   +3.03 1310 |  UIC
1903  Adante’ Holiman           =  -0.38      243  |   +1.05  659 |   -1.42 2960 |   +2.90 1319 |  Old Dominion
1904  Quincy Wadley             =  -0.38      107  |   +0.83  842 |   -1.21 2838 |   +3.51 1262 |  Oklahoma
1905  Preston Vandermyde        =  -0.38      144  |   +0.19 1487 |   -0.57 2284 |  -10.76 2581 |  Utah Tech
1906  Binael Basil              =  -0.38      147  |   -0.97 2622 |   +0.59  960 |   -8.68 2392 |  A&M-Corpus Christi
1907  Amire Robinson            =  -0.38       93  |   -0.03 1711 |   -0.35 2055 |   -7.21 2266 |  Oral Roberts
1908  Troy Henderson            =  -0.38      111  |   +0.08 1596 |   -0.46 2176 |   +2.49 1350 |  Tennessee
1909  Truman Claytor IV         =  -0.38      415  |   -1.30 2865 |   +0.92  658 |   -2.07 1787 |  Ga. Southern
1910  Kelvin Amoako             =  -0.38      221  |   -0.50 2196 |   +0.11 1515 |   -4.26 1995 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Ose Okojie                =  -0.38      105  |   -0.69 2388 |   +0.31 1287 |   -3.09 1885 |  Howard
1912  Curtis Stinson Jr.        =  -0.38      235  |   -1.29 2856 |   +0.90  666 |   -7.83 2326 |  Cleveland St.
1913  Turk Brown                =  -0.39      248  |   +0.94  747 |   -1.33 2907 |   -3.00 1873 |  FGCU
1914  CJ Happy                  =  -0.39      122  |   -0.59 2292 |   +0.20 1421 |   -1.70 1747 |  Princeton
1915  Mason Blazer              =  -0.39      180  |   +0.41 1258 |   -0.80 2506 |   -1.21 1685 |  FIU
1916  Trey Lewis                =  -0.39      236  |   +0.44 1226 |   -0.83 2538 |   -7.75 2323 |  Ball St.
1917  Carl Daughtery Jr.        =  -0.39      222  |   -0.29 1982 |   -0.11 1774 |   -0.65 1639 |  Kansas City
1918  Dezdrick Lindsay          =  -0.39      156  |   +0.20 1472 |   -0.60 2319 |   -5.54 2119 |  Kansas St.
1919  Erik Taylor               =  -0.40      223  |   +0.07 1614 |   -0.46 2173 |   -5.91 2161 |  Presbyterian
1920  Kosy Akametu              =  -0.40      111  |   -0.61 2309 |   +0.21 1405 |   -6.12 2179 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Lucas Lueth               =  -0.40      306  |   +0.26 1407 |   -0.66 2371 |   -0.45 1620 |  Penn
1922  Deshaun Jackson Jr.       =  -0.40      260  |   -0.97 2620 |   +0.57  986 |   -4.31 2003 |  South Carolina St.
1923  Gus Yalden                =  -0.40      128  |   +0.16 1526 |   -0.56 2269 |   -2.20 1799 |  Vermont
1924  Cameron Williams          =  -0.40      141  |   +0.51 1152 |   -0.90 2619 |   -2.99 1869 |  Kent St.
1925  Tylon Chatman             =  -0.40      210  |   -1.07 2712 |   +0.67  879 |   -4.74 2044 |  UNC Asheville
1926  Peyton Smith              =  -0.40      234  |   -0.63 2337 |   +0.23 1380 |   -0.17 1599 |  Fairfield
1927  Landon Williams           =  -0.40      196  |   +0.45 1214 |   -0.86 2563 |   -4.34 2005 |  Dartmouth
1928  Cam'Ron Fletcher          =  -0.40      198  |   -0.91 2574 |   +0.51 1042 |  +11.13  624 |  High Point
1929  Leif Moeller              =  -0.41      225  |   -0.35 2050 |   -0.05 1703 |   +3.21 1286 |  UTEP
1930  Jackson Crawford          =  -0.41      278  |   -0.03 1713 |   -0.37 2080 |   -1.95 1773 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Maurice Vassel            =  -0.41      130  |   -1.01 2651 |   +0.60  949 |  -13.92 2806 |  N.C. Central
1932  Darius Washington III     =  -0.41      247  |   -0.80 2479 |   +0.39 1180 |   -6.00 2170 |  Coastal Carolina
1933  Tim Hall Jr.              =  -0.41      114  |   -0.98 2633 |   +0.57  985 |   -9.42 2461 |  West Florida
1934  Jaden Alexander           =  -0.41      295  |   +0.19 1481 |   -0.60 2325 |   +1.06 1474 |  CSU Bakersfield
1935  Samuel Mbingazo           =  -0.41      124  |   -0.00 1685 |   -0.41 2114 |  -12.90 2740 |  Jacksonville
1936  Parker Seithel            =  -0.41      117  |   -0.43 2124 |   +0.02 1616 |   -7.54 2302 |  Lindenwood
1937  Grant Best                =  -0.41      315  |   -0.54 2243 |   +0.13 1494 |   -2.59 1841 |  Air Force
1938  Jah Hatchett              =  -0.41      302  |   -0.58 2282 |   +0.17 1462 |   +0.14 1571 |  Fairfield
1939  Lenni Kunzewitsch         =  -0.42      183  |   +1.42  439 |   -1.83 3126 |   +0.82 1493 |  South Alabama
1940  Elliot Tulip              =  -0.42      108  |   +0.00 1682 |   -0.42 2124 |   -3.07 1881 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  EJ King                   =  -0.42       82  |   +0.57 1089 |   -0.99 2693 |  -10.43 2551 |  North Ala.
1942  Jaden Jackson             =  -0.42      388  |   +0.60 1061 |   -1.02 2717 |   +1.65 1432 |  Georgia St.
1943  Amari Jedkins             =  -0.42      105  |   -0.46 2157 |   +0.04 1600 |  -10.68 2573 |  Montana
1944  Vernon Collins Jr.        =  -0.42      117  |   -1.04 2682 |   +0.62  941 |   -9.90 2513 |  UNC Greensboro
1945  Max Alexander             =  -0.42      242  |   +1.02  678 |   -1.44 2972 |   +0.79 1496 |  Houston Christian
1946  Roger Fabrega Urpina      =  -0.42      333  |   +0.30 1359 |   -0.73 2439 |   +0.89 1486 |  Fresno St.
1947  Quinn Gibson              =  -0.42      207  |   +0.84  839 |   -1.26 2869 |   +0.35 1555 |  Cornell
1948  Jackson Kiss              =  -0.42      187  |   -0.92 2581 |   +0.50 1066 |   -2.32 1815 |  UNLV
1949  Mikey Williams            =  -0.42      138  |   -1.77 3082 |   +1.34  390 |   -8.89 2414 |  Sacramento St.
1950  Bishop Boswell            =  -0.43      218  |   -0.59 2288 |   +0.16 1463 |   -0.71 1642 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Simeon Wilcher            =  -0.43      177  |   -0.40 2087 |   -0.03 1678 |   +6.36  983 |  Seton Hall
1952  Cade Kelderman            =  -0.43      390  |   +0.37 1292 |   -0.80 2508 |   -3.05 1879 |  South Dakota
1953  Cheick Sylla              =  -0.43      108  |   -0.33 2015 |   -0.10 1770 |   -3.34 1907 |  Massachusetts
1954  Ethan Kizer               =  -0.43      105  |   -0.09 1780 |   -0.34 2032 |   -2.42 1828 |  South Dakota
1955  Michael Eley              =  -0.44      221  |   -1.02 2667 |   +0.59  962 |  -18.15 2994 |  Prairie View
1956  Oliver Spence             =  -0.44      110  |   +0.14 1539 |   -0.58 2293 |   -8.92 2418 |  Morgan St.
1957  Ante Beljan               =  -0.44      142  |   +0.45 1219 |   -0.89 2600 |   -6.36 2195 |  UNC Greensboro
1958  Connor Sevilla            =  -0.44      214  |   -0.63 2327 |   +0.19 1439 |   +4.49 1162 |  UC Davis
1959  Jake West                 =  -0.44      372  |   +0.64 1022 |   -1.08 2769 |   -3.66 1941 |  Northwestern
1960  Ousmane Ndour             =  -0.44      184  |   -0.31 1999 |   -0.13 1802 |   -1.76 1752 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Liutauras Lelevicius      =  -0.44      282  |   -0.16 1860 |   -0.28 1973 |   +0.76 1500 |  Clemson
1962  Jacob Beccles             =  -0.44      210  |   -0.54 2242 |   +0.10 1532 |   +2.11 1384 |  Cornell
1963  Keshawn Fisher            =  -0.45      364  |   +1.89  254 |   -2.33 3211 |   -9.96 2515 |  Winthrop
1964  Jordan Stiemke            =  -0.45      342  |   +0.10 1588 |   -0.54 2259 |   -4.66 2036 |  Jacksonville St.
1965  Kaden Cooper              =  -0.45      187  |   -0.35 2043 |   -0.10 1768 |   -0.00 1586 |  East Carolina
1966  Amar Amkou                =  -0.45      174  |   -1.10 2736 |   +0.65  904 |   -2.50 1835 |  North Texas
1967  Nick Jefferson            =  -0.45      285  |   +0.05 1627 |   -0.51 2222 |   -7.21 2267 |  Hofstra
1968  Derek Goodman             =  -0.46      270  |   +0.56 1098 |   -1.01 2714 |   -9.36 2454 |  Mercer
1969  Alex Harper               =  -0.46      158  |   +0.10 1578 |   -0.56 2277 |   -2.85 1858 |  Charleston So.
1970  Jahvin Carter             =  -0.46      284  |   +0.02 1672 |   -0.48 2189 |   -2.50 1836 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Desmond Bellot Jr         =  -0.46       88  |   -1.26 2838 |   +0.80  751 |   -0.77 1647 |  Fordham
1972  Heri Bukinga              =  -0.46       86  |   -0.98 2628 |   +0.52 1037 |  -13.89 2801 |  Omaha
1973  Lincoln Goodwin           =  -0.46      313  |   +1.29  514 |   -1.75 3105 |   +1.92 1408 |  Kansas City
1974  Tucker Anderson           =  -0.46      133  |   -0.45 2139 |   -0.02 1666 |   -9.70 2487 |  Central Ark.
1975  Logan Woods               =  -0.47      344  |   +0.63 1024 |   -1.10 2782 |   -4.16 1979 |  Niagara
1976  Alex Charlotin            =  -0.47       88  |   -0.67 2369 |   +0.20 1418 |   -5.03 2074 |  Marshall
1977  Daemon Ely                =  -0.47      121  |   -0.56 2265 |   +0.09 1535 |   -4.93 2065 |  North Dakota
1978  Andrew Hilman             =  -0.47      245  |   -0.25 1943 |   -0.22 1909 |   +2.19 1378 |  San Francisco
1979  Isak Homelius             =  -0.47      186  |   +0.64 1020 |   -1.11 2791 |  -10.14 2525 |  Eastern Wash.
1980  Isaiah Walter             =  -0.47      313  |   +0.21 1461 |   -0.69 2396 |   -2.10 1789 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Samson Reilly             =  -0.48      242  |   +1.58  365 |   -2.06 3177 |   -3.82 1959 |  Sacred Heart
1982  Colin Smith               =  -0.48      165  |   -1.28 2845 |   +0.79  756 |   -5.34 2105 |  Northwestern
1983  Samuel Dada               =  -0.48      156  |   +0.54 1119 |   -1.02 2719 |   -8.99 2424 |  Western Caro.
1984  Karon Boyd                =  -0.49      305  |   -0.35 2039 |   -0.14 1811 |   -7.15 2261 |  Mercer
1985  Felipe Minzer             =  -0.49      260  |   -1.05 2696 |   +0.57  991 |   -6.47 2208 |  Austin Peay
1986  Deke Thompson             =  -0.49      239  |   -0.35 2044 |   -0.14 1809 |  -10.35 2547 |  Omaha
1987  Michael Montano           =  -0.49      112  |   -0.17 1870 |   -0.31 2014 |  -11.92 2667 |  Southern Miss.
1988  Aleksander Pachucki       =  -0.49      397  |   +0.01 1677 |   -0.50 2208 |  -10.78 2582 |  Bucknell
1989  Isaiah Wilks              =  -0.49      126  |   -1.28 2848 |   +0.79  755 |   -9.43 2464 |  Louisiana
1990  Taj Walters               =  -0.49      167  |   +0.80  873 |   -1.29 2883 |   -7.84 2327 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Cbo Newton                =  -0.49      104  |   -0.38 2078 |   -0.11 1775 |   -7.25 2270 |  Tennessee Tech
1992  Will Feagles              =  -0.49      132  |   +0.53 1128 |   -1.02 2720 |   -3.42 1912 |  William & Mary
1993  Jerimiyah Smith           =  -0.49      120  |   -0.44 2135 |   -0.05 1698 |   -5.69 2138 |  UT Arlington
1994  Gasper Skorjanc           =  -0.49      247  |   -1.56 3013 |   +1.07  559 |   -8.89 2412 |  East Texas A&M
1995  Spence Wewe               =  -0.49      138  |   -0.22 1913 |   -0.27 1964 |  -10.27 2538 |  Hofstra
1996  Julius Clark              =  -0.50      113  |   -1.00 2648 |   +0.51 1049 |  -10.68 2574 |  North Ala.
1997  Louis Bond                =  -0.50      398  |   +1.06  646 |   -1.56 3042 |   -2.95 1867 |  Northeastern
1998  Shey Eberwein             =  -0.50      193  |   -0.16 1854 |   -0.34 2035 |   -7.51 2299 |  UTSA
1999  Eze Wali                  =  -0.50      212  |   +0.18 1504 |   -0.68 2385 |   -6.10 2176 |  West Florida
2000  Souleymane Sylla          =  -0.50       87  |   -0.76 2442 |   +0.25 1359 |  -23.50 3136 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Trey Miller               =  -0.50      175  |   -0.96 2608 |   +0.46 1109 |  -17.77 2986 |  Alabama St.
2002  Darius Carr               =  -0.50      102  |   -0.64 2342 |   +0.14 1487 |   -7.40 2286 |  UTRGV
2003  Emondrek Erkins-Ford      =  -0.50      169  |   -0.33 2026 |   -0.17 1845 |   -3.13 1888 |  Western Ky.
2004  Adrame Diongue            =  -0.50      128  |   -0.94 2593 |   +0.44 1132 |   -8.74 2396 |  New Mexico St.
2005  Samuel Hincapie           =  -0.51      289  |   -0.42 2113 |   -0.09 1744 |   -3.00 1871 |  North Dakota
2006  Bo Aldridge               =  -0.51      232  |   +0.13 1543 |   -0.65 2361 |   -9.69 2486 |  East Texas A&M
2007  Cutter Sisk               =  -0.51      158  |   +0.60 1066 |   -1.11 2788 |   -7.58 2307 |  Wofford
2008  Matai Baptiste            =  -0.51      191  |   +0.51 1148 |   -1.02 2721 |   -0.52 1629 |  Boston U.
2009  Deng Deng                 =  -0.51      104  |   -0.77 2459 |   +0.26 1352 |   -4.21 1987 |  Utah Valley
2010  Ryan Williams             =  -0.52      116  |   +0.42 1239 |   -0.94 2653 |   -8.18 2353 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  DJ Hubbard                =  -0.52      280  |   -1.06 2704 |   +0.55 1009 |   -2.17 1797 |  Charleston So.
2012  Isaiah Langham            =  -0.52      200  |   +0.07 1608 |   -0.59 2307 |   -3.59 1933 |  Brown
2013  Colby Duggan              =  -0.52      243  |   -0.83 2503 |   +0.31 1285 |   +6.25  995 |  Boston College
2014  Connor Dow                =  -0.52      152  |   +0.04 1645 |   -0.56 2279 |   -4.54 2021 |  Oral Roberts
2015  JoJo Wallace              =  -0.52      180  |   +0.11 1563 |   -0.64 2352 |   -1.48 1724 |  Sacred Heart
2016  Malek Gomma               =  -0.52      140  |   -0.41 2093 |   -0.12 1789 |   -1.43 1717 |  Utah
2017  Isaiah Rogers             =  -0.52      140  |   -0.52 2216 |   -0.01 1650 |   +5.42 1070 |  Stanford
2018  Abdoulaye Fall            =  -0.53      186  |   -1.53 2995 |   +1.00  601 |   -7.29 2275 |  UAlbany
2019  Saxton Simley             =  -0.53      147  |   -0.36 2059 |   -0.17 1846 |   -0.51 1628 |  N.C. A&T
2020  Darnez Slater             =  -0.53      130  |   -0.95 2595 |   +0.42 1144 |   -8.33 2365 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Makhai Valentine          =  -0.53      248  |   -0.35 2051 |   -0.17 1854 |   +8.54  812 |  George Mason
2022  Chad Moodie               =  -0.53      231  |   +0.00 1681 |   -0.53 2249 |   -2.08 1788 |  App State
2023  Lucas Hobin               =  -0.53      308  |   +0.50 1159 |   -1.03 2727 |   -2.43 1830 |  Air Force
2024  Alexander Daushvili       =  -0.53      215  |   -0.85 2520 |   +0.31 1281 |   -1.56 1732 |  VMI
2025  Gerlouis Tokody           =  -0.54       91  |   -0.73 2416 |   +0.19 1430 |  -21.55 3092 |  UMES
2026  TJ Johnson                =  -0.54      296  |   -0.22 1910 |   -0.32 2019 |   -0.97 1667 |  VMI
2027  Justin Burns              =  -0.54      140  |   -0.23 1927 |   -0.30 1999 |   +1.29 1456 |  Drake
2028  Keegan Harvey             =  -0.54      302  |   -1.39 2913 |   +0.85  709 |   -7.55 2304 |  Bryant
2029  Cameron Hiatt             =  -0.54      202  |   +0.43 1236 |   -0.97 2672 |   -4.70 2040 |  Dartmouth
2030  Aidan Able                =  -0.54      344  |   -1.36 2894 |   +0.82  741 |   -8.86 2408 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Segun Ezekiel Obe         =  -0.54       98  |   +0.70  966 |   -1.24 2852 |  -20.02 3056 |  Rider
2032  Carter Hopoi              =  -0.54      264  |   -0.63 2326 |   +0.08 1551 |   +2.72 1331 |  Valparaiso
2033  Travis Perry              =  -0.54      120  |   -0.01 1692 |   -0.54 2251 |   +2.09 1386 |  Dayton
2034  Dennis Johnson III        =  -0.54      263  |   +0.80  871 |   -1.34 2916 |   -3.87 1960 |  Portland St.
2035  Sawyer Dotson             =  -0.55      144  |   -0.43 2126 |   -0.11 1780 |  -11.01 2608 |  Lipscomb
2036  Ayden Johnson             =  -0.55      325  |   -0.07 1746 |   -0.48 2195 |   -5.81 2151 |  Merrimack
2037  Mier Panoam               =  -0.55      328  |   +0.70  965 |   -1.25 2857 |   -4.26 1997 |  UT Arlington
2038  Sir Mohammed              =  -0.55       90  |   -0.69 2387 |   +0.14 1483 |   -6.68 2219 |  Penn
2039  Bryce Ford                =  -0.55      116  |   +0.62 1038 |   -1.17 2818 |   +6.47  972 |  Arizona St.
2040  Neil Summers              =  -0.56       95  |   +0.60 1057 |   -1.16 2811 |   +4.83 1129 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Gabriel Ferreira          =  -0.56      146  |   -1.37 2902 |   +0.82  740 |  -10.20 2529 |  Radford
2042  McCaden Adams             =  -0.56      335  |   +0.24 1416 |   -0.80 2511 |   -6.93 2243 |  Long Beach St.
2043  Seth Joba                 =  -0.56      221  |   +0.84  835 |   -1.40 2954 |   -3.92 1963 |  Idaho
2044  Dean Hogans               =  -0.56      138  |   -0.30 1994 |   -0.25 1942 |   -3.54 1923 |  American
2045  Justin Johnson            =  -0.56      270  |   -0.97 2619 |   +0.41 1156 |  -10.98 2604 |  LIU
2046  CJ Geathers               =  -0.56      147  |   +2.06  200 |   -2.62 3236 |   +1.43 1443 |  Arkansas St.
2047  Takai Simpkins            =  -0.56      266  |   +0.83  849 |   -1.39 2945 |   -8.57 2384 |  Lipscomb
2048  Amir Danforth             =  -0.56       90  |   +0.96  728 |   -1.52 3019 |   -9.71 2490 |  North Dakota St.
2049  MJ Williams               =  -0.56      303  |   +0.89  795 |   -1.45 2984 |   -2.90 1864 |  Longwood
2050  Hudson Franz              =  -0.57      338  |   -0.75 2438 |   +0.19 1440 |   -6.86 2238 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Yaniel Rivera             =  -0.57      239  |   -0.56 2264 |   -0.01 1652 |   -5.44 2113 |  Abilene Christian
2052  Jyi Dawkins               =  -0.57      122  |   -0.21 1903 |   -0.36 2064 |   -7.93 2335 |  Wofford
2053  Ronald Jessamy            =  -0.57      135  |   -0.39 2082 |   -0.18 1864 |   +9.15  758 |  Texas St.
2054  Marshal Destremau         =  -0.57       92  |   -1.07 2711 |   +0.50 1062 |  -15.49 2884 |  West Ga.
2055  Ryder Bradley             =  -0.57      297  |   +0.31 1352 |   -0.89 2596 |  -16.03 2908 |  Oakland
2056  Terry Coner Jr.           =  -0.57      338  |   -0.19 1890 |   -0.38 2089 |   -4.06 1972 |  California Baptist
2057  Randall Pettus II         =  -0.57      274  |   -0.30 1991 |   -0.28 1968 |   -7.34 2281 |  Elon
2058  Ilja Kurucs               =  -0.57       94  |   -0.00 1689 |   -0.57 2289 |   -3.07 1882 |  Georgia Tech
2059  Mambourou Mara            =  -0.58      183  |   -0.05 1724 |   -0.53 2245 |   +0.68 1507 |  Houston Christian
2060  Bryce Cofield             =  -0.58      247  |   -1.01 2661 |   +0.43 1134 |   +0.37 1550 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Evan Mahaffey             =  -0.59      203  |   -1.17 2778 |   +0.58  972 |   +3.14 1295 |  Akron
2062  Filip Brankovic           =  -0.59      111  |   -1.02 2664 |   +0.44 1133 |   +5.77 1041 |  High Point
2063  Kole Hanson               =  -0.59      216  |   -0.95 2597 |   +0.36 1213 |   -9.43 2465 |  Holy Cross
2064  Ethan Simmon              =  -0.59      158  |   -1.90 3128 |   +1.31  407 |   +4.06 1209 |  Stony Brook
2065  SIMMMARTEN.SAADI          =  -0.59      108  |   +0.26 1397 |   -0.86 2561 |  -12.95 2744 |  Central Ark.
2066  Amani Lyles               =  -0.60      116  |   -1.04 2684 |   +0.45 1122 |   +6.87  945 |  Cincinnati
2067  Hunter Carter             =  -0.60      116  |   -0.42 2111 |   -0.18 1856 |  -10.65 2570 |  Nicholls
2068  Carson Johnson            =  -0.60      418  |   -0.28 1979 |   -0.31 2013 |   -5.59 2127 |  Denver
2069  Jadin Collins-Roberts     =  -0.60      274  |   -1.38 2903 |   +0.78  771 |   -2.60 1842 |  Marist
2070  Samuel Obenjo             =  -0.60      242  |   -0.80 2484 |   +0.20 1425 |  -11.24 2621 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Christian Gibson          =  -0.60      283  |   +1.22  559 |   -1.82 3123 |   -7.50 2297 |  Utah Tech
2072  Josiah Dotzler            =  -0.60      312  |   -0.00 1683 |   -0.60 2322 |   -3.54 1924 |  South Dakota
2073  Eric Chatfield Jr         =  -0.60      178  |   +0.12 1554 |   -0.73 2441 |   -9.17 2433 |  Bryant
2074  Mike Evbagharu            =  -0.60      198  |   +1.04  665 |   -1.64 3066 |  -12.99 2746 |  North Ala.
2075  Cole McCormick            =  -0.61      181  |   +0.07 1611 |   -0.67 2382 |  -10.24 2534 |  Central Ark.
2076  Noah Mendy                =  -0.61      225  |   +0.02 1670 |   -0.63 2344 |   -0.99 1669 |  FIU
2077  Holden Pierre-Louis       =  -0.61       93  |   -0.99 2642 |   +0.38 1188 |  -10.35 2546 |  Quinnipiac
2078  Gabe Cupps                =  -0.61      213  |   -0.09 1784 |   -0.52 2236 |   +2.20 1377 |  UIC
2079  Jaden Winston             =  -0.62      200  |   -0.38 2072 |   -0.24 1924 |   +3.56 1256 |  Pacific
2080  Edouard Benoit            =  -0.62      216  |   +0.39 1283 |   -1.00 2708 |   -1.35 1708 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  EJ Ryans                  =  -0.62      286  |   +0.57 1091 |   -1.19 2827 |   +2.33 1365 |  South Dakota St.
2082  Ben Brown                 =  -0.63      144  |   -0.97 2623 |   +0.34 1232 |   +0.55 1521 |  Dartmouth
2083  Iliam Fevry               =  -0.63      194  |   +0.17 1508 |   -0.80 2505 |   -3.25 1899 |  South Dakota
2084  Tate Laczkowski           =  -0.63      257  |   -0.91 2567 |   +0.28 1318 |   -4.52 2016 |  Army West Point
2085  Jamar Livingston          =  -0.63      122  |   -1.52 2987 |   +0.89  672 |   -7.22 2269 |  Youngstown St.
2086  Anderson Diaz             =  -0.63      155  |   -0.45 2148 |   -0.17 1853 |   -1.72 1749 |  Alabama
2087  Melakih Cunningham        =  -0.63      199  |   +0.29 1368 |   -0.92 2638 |   -7.16 2262 |  Missouri St.
2088  Quinn Costello            =  -0.63      248  |   +0.58 1076 |   -1.22 2842 |   +1.37 1451 |  Michigan
2089  Isaiah Sullivan           =  -0.64      259  |   -0.05 1727 |   -0.58 2299 |   -0.60 1635 |  Delaware St.
2090  Bryson Wheatfall          =  -0.64       94  |   -0.75 2437 |   +0.12 1512 |  -12.33 2699 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Clen David Jacob Moore    =  -0.64      177  |   +0.54 1108 |   -1.18 2823 |   -6.69 2220 |  Merrimack
2092  Malachi Johnson           =  -0.64      259  |   -0.45 2138 |   -0.19 1878 |   -9.57 2474 |  Idaho St.
2093  Armonii Benjamin          =  -0.64       87  |   -0.58 2280 |   -0.07 1718 |  -25.59 3177 |  Southern U.
2094  Kwame Evans Jr.           =  -0.65      227  |   -1.23 2812 |   +0.58  971 |   +2.46 1354 |  Villanova
2095  Isaiah Brown              =  -0.65      104  |   +0.23 1447 |   -0.87 2582 |  -12.22 2687 |  North Florida
2096  Marcus Jackson            =  -0.65      122  |   -0.85 2516 |   +0.20 1422 |  -12.50 2712 |  Mercyhurst
2097  George Natsvlishvili      =  -0.65      200  |   +0.63 1030 |   -1.28 2873 |   -9.22 2438 |  Winthrop
2098  Christian Jones           =  -0.65      170  |   -1.13 2750 |   +0.48 1080 |   -7.53 2300 |  Long Beach St.
2099  Deuce Jones               =  -0.65      292  |   +0.24 1436 |   -0.89 2597 |   -1.28 1698 |  UAB
2100  Elijah Perkins            =  -0.65      142  |   -0.98 2636 |   +0.33 1249 |   -6.73 2223 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Tyler Kropp               =  -0.65      200  |   -1.46 2957 |   +0.81  746 |   -5.58 2124 |  Washington St.
2102  Novak Manojlovic          =  -0.66      119  |   -0.53 2236 |   -0.12 1794 |   -9.76 2492 |  Manhattan
2103  Paul Jones III            =  -0.66      211  |   -0.52 2215 |   -0.14 1810 |   +0.64 1512 |  James Madison
2104  Liam Koelsch              =  -0.66      133  |   +0.26 1405 |   -0.92 2628 |   -5.81 2152 |  Northeastern
2105  LoLo Rudolph              =  -0.66      131  |   -0.18 1880 |   -0.48 2190 |  -10.71 2577 |  Montana
2106  Jayson Peterson           =  -0.66      201  |   -1.11 2739 |   +0.45 1116 |   -7.14 2259 |  UTSA
2107  Drew Harris               =  -0.66      260  |   -0.85 2518 |   +0.19 1437 |   -3.57 1930 |  Howard
2108  Pharrel Payne             =  -0.66      298  |   +0.10 1577 |   -0.77 2477 |   -0.71 1643 |  Maryland
2109  Ivan Juric                =  -0.66      312  |   +0.08 1600 |   -0.74 2451 |   -0.21 1601 |  Penn St.
2110  Jaden Newell              =  -0.66      101  |   +0.54 1111 |   -1.20 2835 |  -17.22 2962 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Isaiah Carroll            =  -0.67      100  |   -0.78 2470 |   +0.12 1509 |   -5.98 2168 |  Penn
2112  Dylan Faulkner            =  -0.67      286  |   +0.77  885 |   -1.44 2978 |   +0.27 1562 |  Clemson
2113  Fynn Schott               =  -0.67       91  |   +0.74  921 |   -1.41 2958 |   -5.65 2134 |  Utah
2114  Connor Lyons              =  -0.67       88  |   -1.30 2866 |   +0.63  929 |  -13.09 2756 |  Bryant
2115  Semetri (TT) Carr         =  -0.67      217  |   +0.12 1558 |   -0.79 2495 |   +3.57 1252 |  California
2116  Vukasin Todorovic         =  -0.67       99  |   -1.15 2766 |   +0.47 1086 |   -6.44 2206 |  Niagara
2117  Romari Robinson           =  -0.67      111  |   -0.32 2009 |   -0.35 2047 |  -11.55 2635 |  Sacramento St.
2118  Jaden Slaughter           =  -0.67      236  |   -0.07 1747 |   -0.61 2330 |   -3.46 1917 |  Sacred Heart
2119  Peter Kramer              =  -0.67      116  |   +0.41 1260 |   -1.08 2766 |   -3.20 1894 |  Lehigh
2120  Kenyata Carbon            =  -0.67      136  |   +0.33 1336 |   -1.00 2709 |   -6.42 2204 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Chase DeGraffenried       =  -0.67      209  |   -0.80 2482 |   +0.12 1501 |  -10.95 2599 |  Southern Utah
2122  Alex Egbuonu              =  -0.68      102  |   +0.06 1622 |   -0.74 2449 |   +8.90  783 |  Marquette
2123  Evan Ramsey               =  -0.68      195  |   -0.27 1959 |   -0.41 2112 |   -7.56 2305 |  Wofford
2124  Kenyon Aguino             =  -0.68      104  |   -0.92 2575 |   +0.23 1379 |  -13.05 2753 |  Montana
2125  Jason Singleton           =  -0.68      207  |   +0.08 1597 |   -0.76 2475 |   -8.56 2382 |  Harvard
2126  Chris Morgan              =  -0.69      179  |   -0.32 2004 |   -0.37 2073 |   -6.57 2212 |  Purdue Fort Wayne
2127  Ryan Curry                =  -0.69      361  |   +0.19 1477 |   -0.88 2591 |   -4.17 1981 |  Army West Point
2128  Sebastian Akins           =  -0.69      232  |   -0.90 2563 |   +0.21 1408 |   -4.48 2014 |  Washington St.
2129  Josiah LeGree             =  -0.69      160  |   +0.32 1343 |   -1.01 2711 |   -8.49 2376 |  UTSA
2130  Eli Greenberg             =  -0.69      196  |   -1.07 2708 |   +0.38 1189 |  -10.63 2565 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  KJ Torbert                =  -0.69       94  |   +1.02  679 |   -1.71 3096 |   -5.00 2071 |  Bowling Green
2132  Hassan Washington         =  -0.70      157  |   -0.74 2428 |   +0.05 1591 |   -5.34 2106 |  Grambling
2133  Jacob Taylor              =  -0.70      307  |   -1.29 2853 |   +0.59  963 |   -2.21 1802 |  Charleston So.
2134  Franck Emmou              =  -0.70      246  |   -0.35 2045 |   -0.35 2052 |   -0.93 1662 |  Tarleton St.
2135  Abdou Yadd                =  -0.71      175  |   -0.43 2118 |   -0.28 1967 |   -5.13 2084 |  Sacred Heart
2136  Caleb Smith               =  -0.71      109  |   -0.53 2228 |   -0.18 1861 |   -5.12 2082 |  CSUN
2137  Brannon Martinsen         =  -0.71      116  |   -1.48 2968 |   +0.78  772 |   +0.65 1510 |  San Diego
2138  Clayton Jewell            =  -0.71       93  |   -0.41 2098 |   -0.30 1991 |  -13.88 2800 |  Southeast Mo. St.
2139  PHOENIX.WOODSON           =  -0.71       82  |   -0.18 1873 |   -0.53 2246 |   -7.38 2285 |  New Mexico St.
2140  Edwin Daniel              =  -0.71       99  |   -1.49 2974 |   +0.78  764 |   -1.64 1740 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Luca Soroa Schaller       =  -0.71      385  |   +0.03 1662 |   -0.73 2444 |  -10.92 2597 |  Bucknell
2142  KiJan Robinson            =  -0.71      119  |   -1.11 2737 |   +0.40 1170 |   -4.69 2039 |  Binghamton
2143  Steven Reynolds III       =  -0.71      197  |   -1.08 2719 |   +0.37 1203 |   -5.88 2159 |  California Baptist
2144  Peyton White              =  -0.71      227  |   -0.00 1690 |   -0.71 2410 |   +4.26 1189 |  Nevada
2145  Levi Valdo                =  -0.71      161  |   -0.16 1858 |   -0.55 2265 |  -10.30 2542 |  UNI
2146  Tyler Wagner              =  -0.71      168  |   -0.83 2502 |   +0.11 1514 |   -6.42 2203 |  North Dakota
2147  Fredy-Salam Sylla         =  -0.72      181  |   -0.67 2365 |   -0.05 1695 |   -8.61 2388 |  Southern Ind.
2148  Aleix Sempere             =  -0.72      156  |   -0.52 2218 |   -0.20 1884 |  -13.90 2802 |  West Ga.
2149  Jaiden Haynes             =  -0.72      330  |   -0.52 2224 |   -0.20 1880 |   -4.81 2047 |  Youngstown St.
2150  Xavier Booker             =  -0.72      174  |   +0.04 1648 |   -0.76 2466 |   +4.31 1185 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Markus Pastorcic-Straun   =  -0.72      166  |   -0.00 1684 |   -0.72 2422 |   -3.67 1942 |  IU Indy
2152  Duane Thompson            =  -0.72      252  |   -0.13 1823 |   -0.58 2300 |   -8.10 2346 |  Bryant
2153  Chase Konieczny           =  -0.72      335  |   +0.86  818 |   -1.58 3050 |   -3.31 1903 |  FGCU
2154  Trey Campbell             =  -0.72      336  |   -0.11 1803 |   -0.61 2337 |   -0.13 1596 |  Utah
2155  Jaylin Craine             =  -0.72       94  |   -0.87 2540 |   +0.15 1475 |  -25.17 3170 |  Alcorn
2156  Christian Green           =  -0.72      199  |   -0.36 2055 |   -0.37 2074 |   -1.67 1744 |  SFA
2157  Peyton Heiss              =  -0.73      237  |   -0.65 2353 |   -0.08 1734 |   -2.88 1862 |  IU Indy
2158  Trevor Roe                =  -0.73      347  |   -0.58 2279 |   -0.15 1826 |  -10.27 2539 |  Le Moyne
2159  Mike White                =  -0.73      179  |   +0.54 1116 |   -1.27 2871 |  -17.70 2980 |  ULM
2160  Marcus Whitlock           =  -0.73      201  |   +0.41 1257 |   -1.14 2804 |   -4.17 1980 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Jordan Pickett            =  -0.73      260  |   -0.81 2492 |   +0.07 1559 |   -7.06 2255 |  SIUE
2162  Isaac Dye                 =  -0.73      231  |   +0.90  791 |   -1.64 3065 |   -5.39 2111 |  Abilene Christian
2163  Zyree Collins             =  -0.73      298  |   -1.04 2687 |   +0.31 1288 |   -6.72 2222 |  Austin Peay
2164  Isaiah Kerr               =  -0.74       95  |   +0.35 1315 |   -1.09 2775 |   -4.18 1983 |  Hawaii
2165  Pedro Santos              =  -0.74      223  |   -0.54 2241 |   -0.20 1883 |   -9.21 2434 |  UAlbany
2166  Bryson Cokley             =  -0.74      233  |   +0.10 1587 |   -0.84 2543 |   -7.37 2283 |  Elon
2167  Kase Wynott               =  -0.74      308  |   +0.12 1556 |   -0.87 2572 |   -4.16 1978 |  Idaho
2168  Brian Amuneke             =  -0.74      321  |   +1.17  590 |   -1.92 3157 |   -0.58 1634 |  Fresno St.
2169  Jaxon Richardson          =  -0.75      161  |   -0.04 1717 |   -0.71 2414 |   -1.82 1758 |  Alabama
2170  Vuk Boskovic              =  -0.75      222  |   -1.65 3052 |   +0.90  664 |  -14.61 2846 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Adam Oumiddoch            =  -0.75      114  |   +0.36 1307 |   -1.11 2785 |   +3.26 1281 |  Villanova
2172  Tyler Rolison             =  -0.75      364  |   +0.23 1438 |   -0.99 2697 |  -11.72 2652 |  Southeastern La.
2173  AT Manyuon                =  -0.75      163  |   -1.25 2828 |   +0.50 1065 |  -19.89 3052 |  Jackson St.
2174  T.J. Caldwell             =  -0.76      227  |   +0.13 1544 |   -0.89 2602 |   -1.32 1705 |  UAB
2175  Jacobe Whitted            =  -0.76      139  |   -0.25 1946 |   -0.51 2225 |  -11.09 2615 |  North Ala.
2176  De'Vion Lavergne          =  -0.76      228  |   -1.03 2675 |   +0.27 1341 |   -8.61 2387 |  Louisiana
2177  Joseph Hunter             =  -0.77      125  |   -0.20 1898 |   -0.56 2280 |  -21.09 3082 |  Southern U.
2178  Adrian Shackleton         =  -0.77      198  |   -0.70 2399 |   -0.07 1717 |   -4.83 2050 |  Tarleton St.
2179  Jordan Ellerbee           =  -0.77      187  |   -1.06 2705 |   +0.29 1310 |   +0.72 1504 |  Butler
2180  Ethan Sage                =  -0.77      203  |   +0.04 1651 |   -0.81 2517 |   -1.62 1738 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  David Bolden              =  -0.77      453  |   -1.29 2855 |   +0.51 1038 |  -10.85 2591 |  NJIT
2182  Sami Pissis               =  -0.77      258  |   +0.07 1607 |   -0.85 2551 |   -6.41 2200 |  Alabama A&M
2183  Deuce Drake               =  -0.77      122  |   +0.53 1132 |   -1.30 2887 |   -5.66 2135 |  Temple
2184  AJ Rodriguez              =  -0.78      160  |   -1.12 2745 |   +0.34 1240 |  -20.50 3066 |  Wagner
2185  Treyson Anderson          =  -0.78      185  |   -0.17 1866 |   -0.61 2333 |   +0.37 1552 |  Butler
2186  Jayden Teat               =  -0.78      265  |   -0.38 2069 |   -0.40 2109 |  -10.70 2576 |  Le Moyne
2187  Martin Minarovjech        =  -0.78       93  |   -0.60 2304 |   -0.18 1859 |   -3.75 1951 |  Lamar University
2188  Mike Price                =  -0.78      302  |   +0.22 1452 |   -1.00 2706 |  -12.62 2720 |  Chicago St.
2189  David Fuchs               =  -0.78      177  |   -0.65 2351 |   -0.14 1805 |   -2.31 1814 |  Clemson
2190  Hamoudy Mashhour          =  -0.78      158  |   +0.13 1549 |   -0.91 2624 |  -18.05 2991 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Quinton Perkins II        =  -0.78      299  |   -0.10 1789 |   -0.69 2399 |   -9.36 2453 |  Mercer
2192  Xavier Thomas             =  -0.79      239  |   -1.97 3148 |   +1.18  470 |   -8.16 2349 |  Saint Peter's
2193  Kole Grandison            =  -0.79       89  |   -0.17 1865 |   -0.62 2340 |   +6.63  959 |  Texas St.
2194  Kellen Hampton            =  -0.79       93  |   +0.02 1673 |   -0.80 2514 |   -2.36 1823 |  Hawaii
2195  Jacob Zhu                 =  -0.79      167  |   +0.27 1388 |   -1.06 2751 |   -9.77 2495 |  Western Caro.
2196  Ray Cuevas                =  -0.79      208  |   -2.17 3181 |   +1.37  373 |   -4.91 2060 |  Brown
2197  Sentinel Moore            =  -0.80      197  |   -0.66 2358 |   -0.14 1815 |   -5.31 2103 |  Campbell
2198  Ross Candelino            =  -0.80      369  |   +0.28 1386 |   -1.07 2762 |   -0.80 1652 |  Fresno St.
2199  Filip Radaković           =  -0.80      107  |   -0.67 2372 |   -0.13 1796 |   -2.86 1859 |  Lamar University
2200  Nehemiah Reedus           =  -0.80      107  |   -1.16 2776 |   +0.36 1214 |   -9.71 2489 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Frank Oguche              =  -0.80      176  |   +0.00 1680 |   -0.80 2513 |   -0.06 1592 |  Charlotte
2202  Michael Parrotta          =  -0.80      131  |   -0.87 2539 |   +0.07 1560 |   -7.02 2248 |  Quinnipiac
2203  Trevion LaBeaux           =  -0.80      161  |   +0.06 1626 |   -0.86 2564 |   -3.76 1954 |  Western Ky.
2204  Kerrington Kiel           =  -0.80      256  |   -0.12 1815 |   -0.68 2386 |   -6.49 2210 |  Troy
2205  JJ Chaikovsky             =  -0.80      124  |   -0.29 1984 |   -0.51 2231 |   -9.22 2436 |  Long Beach St.
2206  Chris Mubiru              =  -0.81      222  |   +0.82  858 |   -1.63 3061 |   -0.08 1593 |  Houston Christian
2207  Nathan Kirk               =  -0.81      157  |   +0.18 1506 |   -0.98 2691 |   -0.75 1645 |  Iona
2208  Jayden Williams           =  -0.81      177  |   -0.17 1869 |   -0.64 2354 |   -4.20 1986 |  Ga. Southern
2209  Rickey Bradley            =  -0.81      281  |   -0.76 2451 |   -0.05 1692 |   -1.73 1750 |  VMI
2210  EESHER.SINGH.SARAI        =  -0.81      158  |   +0.32 1340 |   -1.13 2802 |  -15.68 2895 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Isaiah Manning            =  -0.81      177  |   -1.02 2666 |   +0.21 1402 |   -9.68 2485 |  Western Caro.
2212  Josh Ojianwuna            =  -0.81      114  |   +0.22 1454 |   -1.03 2726 |   +1.20 1461 |  Ohio St.
2213  Josiah Sabino             =  -0.81      337  |   -0.23 1921 |   -0.59 2301 |   -5.57 2123 |  Manhattan
2214  Matt Mbole                =  -0.81       94  |   -1.35 2890 |   +0.54 1017 |   -3.40 1911 |  UAB
2215  Jae'Coby Osborne          =  -0.81      274  |   -0.77 2457 |   -0.04 1691 |   -8.17 2352 |  New Mexico St.
2216  Trevor Best               =  -0.81      313  |   -0.81 2490 |   -0.01 1651 |   -1.41 1714 |  East Carolina
2217  Cole Scherer              =  -0.82      243  |   -1.15 2767 |   +0.33 1256 |  -11.71 2650 |  Eastern Wash.
2218  CADE.TYSON                =  -0.82       90  |   +0.22 1456 |   -1.04 2734 |  -10.91 2595 |  Minnesota
2219  Afan Trnka                =  -0.82      230  |   -1.01 2657 |   +0.19 1429 |   -9.05 2426 |  Southern Ind.
2220  Kayden Allen              =  -0.82      141  |   +0.39 1276 |   -1.21 2840 |   -1.83 1761 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  LJ Wells                  =  -0.82       97  |   -0.14 1828 |   -0.68 2393 |   -2.34 1818 |  Louisville
2222  Bennett Basich            =  -0.82      165  |   -1.20 2797 |   +0.38 1181 |   -2.68 1846 |  NIU
2223  Izaiah Day                =  -0.82      111  |   +0.86  821 |   -1.68 3087 |  -13.24 2765 |  Morehead St.
2224  Hassan Koureissi          =  -0.82      188  |   -1.69 3070 |   +0.87  690 |   +0.61 1513 |  Fordham
2225  Brandon Stores Jr.        =  -0.83      286  |   -1.33 2878 |   +0.50 1054 |  -11.58 2637 |  NJIT
2226  Jaylen Robinson           =  -0.83      228  |   +0.16 1523 |   -0.99 2695 |   -1.69 1746 |  Sacred Heart
2227  Kilian Brockhoff          =  -0.83      128  |   -0.85 2522 |   +0.02 1613 |   -3.77 1955 |  Eastern Mich.
2228  Etienne Strothers         =  -0.83      251  |   -0.92 2579 |   +0.09 1543 |   -9.24 2441 |  Hampton
2229  Tomas Valentiny           =  -0.83      102  |   -0.83 2504 |   -0.00 1640 |   +2.35 1364 |  Stony Brook
2230  Dalen Davis               =  -0.83      152  |   -1.45 2953 |   +0.62  938 |   -5.55 2120 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Thomas Batties II         =  -0.83      289  |   -1.66 3053 |   +0.82  737 |   -9.28 2444 |  Harvard
2232  Nick Coval                =  -0.83      111  |   -1.58 3017 |   +0.74  805 |   +2.55 1347 |  Davidson
2233  Alec Anigbata             =  -0.84      282  |   -1.21 2802 |   +0.38 1193 |   -0.94 1663 |  Utah
2234  Elijah Hayeems            =  -0.84       92  |   -1.40 2920 |   +0.57  994 |   -8.45 2371 |  Bryant
2235  Grant Stubblefield        =  -0.84      275  |   -0.77 2464 |   -0.07 1719 |   -9.31 2450 |  Omaha
2236  Mike Williams III         =  -0.84      100  |   -0.89 2560 |   +0.05 1584 |   -0.42 1617 |  Tulsa
2237  Belal El Shakery          =  -0.84      126  |   +0.38 1288 |   -1.22 2843 |  -20.22 3063 |  Oakland
2238  Sherman Weatherspoon IV   =  -0.84      128  |   -1.21 2803 |   +0.37 1198 |   -2.50 1834 |  Utah Valley
2239  Mateen Rafiq              =  -0.84      219  |   -0.25 1941 |   -0.59 2308 |   -0.63 1638 |  Cornell
2240  Jake Blackburn            =  -0.84      115  |   -0.44 2134 |   -0.40 2107 |   -5.62 2132 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Ethan Griffin             =  -0.84      112  |   -0.89 2562 |   +0.05 1587 |  -24.00 3147 |  Alcorn
2242  Keyshawn Mitchell         =  -0.84      281  |   -0.93 2585 |   +0.08 1549 |   -1.99 1780 |  Iona
2243  KaiMani Murdock           =  -0.85      133  |   -1.55 3008 |   +0.71  849 |   -8.02 2342 |  Lafayette
2244  Phoenix Gill              =  -0.85      185  |   -1.20 2795 |   +0.35 1227 |   -6.27 2187 |  Northwestern
2245  Jotham Nweke              =  -0.85      113  |   -0.04 1718 |   -0.81 2518 |   -0.14 1598 |  Old Dominion
2246  Andre Mills               =  -0.85      212  |   -0.30 1995 |   -0.55 2261 |   +1.16 1464 |  Maryland
2247  Kenneth Francis Jr.       =  -0.85      111  |   +0.33 1331 |   -1.19 2826 |   -5.96 2165 |  Brown
2248  Ray Adams                 =  -0.85      117  |   +0.06 1619 |   -0.92 2627 |   +3.56 1255 |  Seattle U
2249  Najimi George             =  -0.85      113  |   -0.48 2183 |   -0.37 2079 |   -7.28 2271 |  Samford
2250  Max Garcia-Plata          =  -0.86      104  |   -0.54 2248 |   -0.31 2009 |  -18.03 2990 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Alex Godley               =  -0.86      191  |   +0.79  877 |   -1.64 3068 |   -8.95 2421 |  West Florida
2252  Abdou Toure               =  -0.86      125  |   -0.21 1909 |   -0.65 2363 |   +8.49  818 |  Arkansas
2253  Dom Aekins                =  -0.86      297  |   -0.66 2362 |   -0.20 1888 |   -5.38 2110 |  Youngstown St.
2254  Travis Torain             =  -0.87      288  |   +0.49 1179 |   -1.35 2921 |   -8.48 2374 |  FDU
2255  Shamiere Green            =  -0.87      269  |   -1.38 2910 |   +0.52 1035 |   -6.86 2237 |  Lindenwood
2256  Jeremiah Evans            =  -0.87      102  |   -1.06 2699 |   +0.19 1435 |  -12.83 2737 |  Louisiana
2257  Jack Collins              =  -0.87      320  |   -1.26 2835 |   +0.39 1175 |  -11.63 2642 |  Monmouth
2258  Chamberlain Burgess       =  -0.87      178  |   -1.10 2729 |   +0.23 1382 |  -10.14 2523 |  Weber St.
2259  Casmir Chavis             =  -0.87      298  |   -1.72 3073 |   +0.85  704 |   -1.61 1737 |  North Texas
2260  Misha Bednostin           =  -0.87      110  |   -0.86 2525 |   -0.02 1663 |   -9.75 2491 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Carey Booth               =  -0.87      351  |   +0.19 1479 |   -1.07 2755 |   -0.33 1607 |  Colorado St.
2262  Neo Avdalas               =  -0.88      100  |   -0.08 1772 |   -0.79 2502 |   +2.31 1368 |  North Carolina
2263  Demari Williams           =  -0.88      107  |   +0.14 1542 |   -1.01 2715 |   -8.49 2375 |  UTSA
2264  Austin Goode              =  -0.88      182  |   -0.99 2639 |   +0.11 1520 |  -11.38 2628 |  Cal Poly
2265  Justin Menard             =  -0.88      237  |   -0.16 1857 |   -0.72 2427 |   -1.20 1684 |  Colorado St.
2266  Xavier Shegog             =  -0.88       82  |   -1.35 2889 |   +0.47 1093 |  -18.82 3017 |  West Ga.
2267  Duce Paschal              =  -0.88      156  |   -1.08 2716 |   +0.20 1428 |   -5.14 2086 |  Indiana St.
2268  Kelvin Odih               =  -0.88      169  |   -0.54 2245 |   -0.34 2031 |   -0.36 1610 |  Fordham
2269  Alec Squires              =  -0.88      171  |   -0.31 2001 |   -0.57 2287 |   +1.12 1466 |  South Dakota St.
2270  Ian Imegwu                =  -0.89      110  |   -0.43 2121 |   -0.46 2167 |   -3.58 1931 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Oliver Faubert            =  -0.89       85  |   -0.35 2047 |   -0.54 2252 |  -12.25 2691 |  Maine
2272  Regimantas Ciunys         =  -0.89      122  |   -1.48 2971 |   +0.59  957 |  -11.85 2663 |  UMBC
2273  Charles Barnes            =  -0.89      184  |   -0.45 2144 |   -0.44 2146 |   -9.87 2508 |  UNC Greensboro
2274  Timo George               =  -0.89      217  |   -0.23 1925 |   -0.66 2376 |   -7.62 2312 |  Portland
2275  Jack Whitbourn            =  -0.89      216  |   +0.09 1592 |   -0.99 2694 |   +1.42 1444 |  Fordham
2276  Davion Cunningham         =  -0.89      119  |   +0.04 1652 |   -0.93 2646 |  -10.64 2567 |  Morehead St.
2277  Ore Odutayo               =  -0.89      286  |   -0.96 2617 |   +0.07 1562 |   -1.95 1775 |  Iona
2278  Ahmad Henderson II        =  -0.90      175  |   -1.40 2921 |   +0.51 1046 |   +0.67 1508 |  UIC
2279  Mason Nicholson           =  -0.90      118  |   -0.28 1970 |   -0.62 2339 |   -3.63 1938 |  Georgia St.
2280  Isaiah Kalala             =  -0.90      100  |   -1.44 2948 |   +0.54 1012 |   -8.86 2406 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Roberts Blums             =  -0.90      102  |   -0.08 1766 |   -0.82 2527 |   -8.92 2419 |  Penn St.
2282  Kevin Gad                 =  -0.90       89  |   +0.20 1470 |   -1.10 2784 |   -3.51 1921 |  Saint Mary's (CA)
2283  Roi Behar                 =  -0.90      274  |   -1.05 2694 |   +0.15 1477 |   -8.77 2400 |  Bryant
2284  Jose Roberto Tanchyn      =  -0.90      201  |   -1.37 2898 |   +0.47 1094 |   +0.60 1515 |  San Diego
2285  Jaylen Jones              =  -0.90      163  |   +0.64 1015 |   -1.55 3032 |  -14.32 2827 |  Bethune-Cookman
2286  Mateo Esmeraldo           =  -0.91      375  |   +0.11 1564 |   -1.02 2718 |   -8.95 2420 |  Lipscomb
2287  Justin Payne              =  -0.91       92  |   -0.65 2350 |   -0.26 1946 |  -15.71 2897 |  Morehead St.
2288  David Jevtic              =  -0.91      262  |   +0.45 1223 |   -1.35 2922 |   -8.91 2416 |  FDU
2289  Isaac Taveras             =  -0.91      310  |   -1.88 3121 |   +0.97  618 |   -6.34 2194 |  Southern Miss.
2290  Mihailo Stijovic          =  -0.91       94  |   -1.42 2932 |   +0.51 1040 |  -19.87 3050 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Bukky Oboye               =  -0.91      169  |   +0.69  976 |   -1.60 3055 |   +6.07 1016 |  Auburn
2292  Hudson Ward               =  -0.91      236  |   +0.61 1049 |   -1.52 3020 |   -5.31 2104 |  Idaho
2293  Jordan Clark              =  -0.92      245  |   -1.41 2925 |   +0.49 1074 |  -11.78 2657 |  Montana
2294  Taison Chatman            =  -0.92      241  |   +0.19 1491 |   -1.11 2787 |   -1.26 1693 |  Utah
2295  Jaiun Simon               =  -0.92       98  |   -0.85 2521 |   -0.07 1723 |   +0.04 1577 |  Dayton
2296  Donovan Oday              =  -0.92      306  |   +0.87  813 |   -1.79 3117 |   -5.29 2102 |  Troy
2297  Ty Davis                  =  -0.92      241  |   +0.53 1130 |   -1.45 2986 |   -4.91 2061 |  Samford
2298  EJ Mosley                 =  -0.92      270  |   -0.10 1795 |   -0.82 2531 |   -5.68 2137 |  Purdue Fort Wayne
2299  AJ Patterson              =  -0.92      145  |   -0.47 2172 |   -0.45 2162 |   -6.63 2217 |  Air Force
2300  Bryan Ndjonga             =  -0.92      218  |   -0.74 2429 |   -0.18 1860 |   +2.94 1316 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Ismail Habib              =  -0.92      302  |   -0.50 2200 |   -0.42 2126 |  -13.24 2766 |  UIW
2302  Brandin Cummings          =  -0.93      132  |   +0.41 1259 |   -1.33 2908 |   -5.59 2125 |  Memphis
2303  David Wilson              =  -0.93      165  |   -0.62 2320 |   -0.31 2003 |   -9.64 2479 |  SIUE
2304  Isaiah Buckley            =  -0.93      109  |   -1.06 2698 |   +0.13 1493 |  -16.20 2921 |  N.C. Central
2305  Stefan Marjanovic         =  -0.93      122  |   -1.14 2758 |   +0.21 1409 |  -13.79 2792 |  Monmouth
2306  Mason Watkins             =  -0.93      252  |   -1.58 3023 |   +0.65  908 |   -9.36 2455 |  North Florida
2307  Darryl Simmons II         =  -0.93       99  |   -0.48 2182 |   -0.45 2156 |   +0.04 1578 |  Villanova
2308  Yoda Oke                  =  -0.93      222  |   +0.86  827 |   -1.79 3115 |   -9.28 2445 |  Sam Houston
2309  Jalik Dunkley             =  -0.93      263  |   -0.65 2354 |   -0.28 1972 |  -10.19 2528 |  Robert Morris
2310  James Graham              =  -0.93      267  |   -0.64 2343 |   -0.29 1983 |   -6.88 2240 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Robert Jennings           =  -0.93      119  |   -1.09 2723 |   +0.15 1473 |   -2.76 1851 |  Maryland
2312  Augusto Cassia            =  -0.94      203  |   -1.83 3104 |   +0.89  676 |   +1.96 1401 |  UTEP
2313  Dre Kindell               =  -0.94      304  |   +0.39 1275 |   -1.33 2905 |   -0.42 1616 |  Drake
2314  Chace Watley              =  -0.94      314  |   +0.09 1591 |   -1.03 2728 |   -7.33 2280 |  Wofford
2315  Bobby Crawford Jr         =  -0.94      167  |   -0.36 2056 |   -0.58 2295 |   -6.38 2196 |  UTRGV
2316  Parrish Edmond, Jr.       =  -0.94      175  |   -0.05 1723 |   -0.89 2603 |   -0.81 1654 |  Siena
2317  Sano Rutatika             =  -0.94      191  |   +0.53 1125 |   -1.47 2993 |   -8.75 2398 |  West Florida
2318  Leo Beath                 =  -0.94      238  |   -0.11 1801 |   -0.83 2541 |   -6.41 2201 |  UC San Diego
2319  Babacar Sane              =  -0.95      134  |   -0.26 1950 |   -0.69 2397 |   +5.40 1074 |  St. John's (NY)
2320  Ryan Tolliver             =  -0.95      172  |   -0.60 2302 |   -0.35 2044 |   -9.09 2429 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Matheo Coffi              =  -0.95      339  |   -0.79 2475 |   -0.16 1835 |  -10.85 2592 |  NJIT
2322  Luke Flynn                =  -0.95      173  |   -0.06 1743 |   -0.89 2599 |  -12.28 2695 |  Wofford
2323  Patrick McDonough         =  -0.95       87  |   -0.61 2305 |   -0.35 2043 |   -7.37 2284 |  Army West Point
2324  Trey Beamer               =  -0.95      306  |   -0.60 2303 |   -0.35 2051 |   -2.20 1800 |  FIU
2325  Matthew Hampton           =  -0.95      255  |   -0.43 2127 |   -0.52 2234 |   +0.53 1527 |  Chattanooga
2326  Mac Wrecke                =  -0.96       82  |   -1.91 3131 |   +0.95  626 |  -14.26 2823 |  Green Bay
2327  Yohandry Ortiz            =  -0.96      147  |   -0.02 1709 |   -0.94 2652 |  -14.64 2847 |  LSU New Orleans
2328  Ian Smikle                =  -0.96      132  |   +0.36 1309 |   -1.32 2895 |  -11.62 2641 |  UNI
2329  Dylan Sanders             =  -0.96      209  |   -0.04 1719 |   -0.92 2640 |  -14.26 2824 |  Southern Utah
2330  Kyler D'Augustino         =  -0.96      109  |   -1.23 2816 |   +0.27 1343 |   -4.00 1966 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Caden Diggs               =  -0.97      107  |   +0.24 1423 |   -1.21 2836 |  -10.84 2590 |  Troy
2332  Cam Cole                  =  -0.97      274  |   -1.71 3071 |   +0.74  812 |   -9.50 2469 |  Navy
2333  Cian Medley               =  -0.97      373  |   -0.71 2402 |   -0.26 1949 |   -1.51 1728 |  East Carolina
2334  Dwayne Wimbley, Jr.       =  -0.97      332  |   -1.51 2986 |   +0.54 1019 |   -2.35 1822 |  Massachusetts
2335  Rashaan Mbemba            =  -0.97      182  |   -0.41 2100 |   -0.56 2274 |   -3.52 1922 |  Colorado St.
2336  Desmond Williams          =  -0.98       84  |   -0.62 2312 |   -0.36 2063 |   -4.53 2020 |  South Alabama
2337  KJ Garris Jr              =  -0.98      237  |   -0.18 1875 |   -0.80 2512 |  -12.82 2734 |  Robert Morris
2338  Ras Elijah Godbolt        =  -0.98      129  |   -1.26 2841 |   +0.28 1317 |  -12.45 2709 |  FDU
2339  Lance Carr                =  -0.98      225  |   -1.33 2879 |   +0.35 1229 |  -17.33 2965 |  ULM
2340  Jaylan Ouwinga            =  -0.98      344  |   -0.79 2472 |   -0.19 1875 |   -4.30 2000 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Alex Constanza            =  -0.99      164  |   +0.24 1420 |   -1.23 2848 |   -1.28 1696 |  Pepperdine
2342  Tyler Mason               =  -0.99      269  |   -1.32 2869 |   +0.33 1265 |  -15.03 2864 |  N.C. Central
2343  Jamese Jordan             =  -0.99      149  |   -0.80 2485 |   -0.19 1868 |  -16.09 2911 |  Norfolk St.
2344  John Squire               =  -0.99      290  |   -0.58 2281 |   -0.41 2115 |   -5.12 2080 |  New Hampshire
2345  Josh Holloway             =  -0.99      134  |   -0.58 2283 |   -0.41 2116 |   -6.11 2177 |  Memphis
2346  Dionjahe Thomas           =  -0.99      116  |   -0.70 2395 |   -0.29 1988 |  -12.78 2731 |  Northwestern St.
2347  Cameron Love              =  -0.99      136  |   +0.10 1582 |   -1.09 2779 |   -2.38 1826 |  Kansas City
2348  Chiante Tramble           =  -0.99      108  |   +0.04 1642 |   -1.04 2737 |  -11.72 2651 |  Northern Colo.
2349  Jovani Ruff               =  -0.99      140  |   -1.83 3103 |   +0.83  731 |   -1.17 1680 |  California
2350  Yakhya Diop               =  -0.99      225  |   -1.04 2683 |   +0.05 1592 |   -6.40 2198 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  TJ.COPE                   =  -1.00      211  |   -1.08 2715 |   +0.07 1558 |   -6.82 2232 |  Tarleton St.
2352  Jordyn Kee                =  -1.00      114  |   -1.29 2860 |   +0.29 1308 |  -10.91 2596 |  Radford
2353  Redd Thompson Jr.         =  -1.00      337  |   -0.65 2357 |   -0.35 2045 |   -6.88 2239 |  Mount St. Mary's
2354  Junseok Yeo               =  -1.01      225  |   -1.75 3079 |   +0.74  811 |   +6.75  952 |  Seattle U
2355  Farouk Muntari            =  -1.01       88  |   -1.81 3095 |   +0.80  750 |   -6.48 2209 |  Delaware St.
2356  Evan Haywood              =  -1.01      310  |   +0.41 1249 |   -1.42 2961 |   +0.89 1487 |  Pepperdine
2357  Tristan Gross             =  -1.01      300  |   -1.22 2810 |   +0.21 1412 |   -7.61 2309 |  Radford
2358  Jeremiah Quigley          =  -1.02      326  |   -0.47 2173 |   -0.55 2262 |   -3.98 1965 |  Binghamton
2359  Jordan Brathwaite         =  -1.02      296  |   -0.86 2534 |   -0.16 1838 |   -8.64 2391 |  Yale
2360  Ben Ndour                 =  -1.03      223  |   -2.23 3190 |   +1.20  459 |  -17.47 2972 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Caleb Walker              =  -1.03      346  |   +0.06 1624 |   -1.08 2770 |   -3.72 1944 |  Air Force
2362  Tyler Mrus                =  -1.03      270  |   -0.13 1824 |   -0.89 2606 |   -6.98 2247 |  The Citadel
2363  Jaquan Johnson            =  -1.03      183  |   -0.10 1787 |   -0.94 2651 |   +6.21  998 |  Iowa St.
2364  ND Okafor                 =  -1.03      144  |   -1.25 2824 |   +0.21 1400 |   +0.82 1492 |  Mississippi St.
2365  Teshaun Steele            =  -1.03      311  |   -1.46 2958 |   +0.43 1139 |   -6.33 2193 |  New Haven
2366  Narit Chotikavanic        =  -1.03      254  |   -0.28 1976 |   -0.75 2457 |   -0.60 1636 |  SFA
2367  Gabrielius Jokubauskas    =  -1.04      144  |   +0.17 1513 |   -1.20 2834 |   -9.70 2488 |  Northern Ky.
2368  Aidan Braccia             =  -1.04      106  |   -0.69 2381 |   -0.35 2056 |   -3.11 1887 |  San Francisco
2369  Jacob Furphy              =  -1.04      119  |   -0.39 2083 |   -0.65 2366 |   +0.51 1529 |  Boston College
2370  Dan Mukuna                =  -1.04      221  |   -0.88 2541 |   -0.17 1844 |   -9.65 2481 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Da'Mori Lytch             =  -1.04      168  |   -0.32 2008 |   -0.72 2430 |   -4.68 2037 |  App State
2372  Jackson Furman            =  -1.04      272  |   -0.51 2208 |   -0.53 2248 |  -12.35 2701 |  Southeastern La.
2373  SAM.SIMMONS               =  -1.04      116  |   -0.13 1816 |   -0.92 2632 |   -5.45 2114 |  Richmond
2374  Abdou Khadre Kébé         =  -1.05      335  |   -0.88 2544 |   -0.17 1847 |   -7.16 2263 |  Mount St. Mary's
2375  Nasir Muhammad            =  -1.05      271  |   -0.92 2577 |   -0.13 1799 |   -0.58 1633 |  Delaware St.
2376  Caden Harris              =  -1.05      156  |   -0.34 2033 |   -0.71 2419 |  -16.42 2932 |  North Ala.
2377  Peter Da Cruz             =  -1.05      155  |   -1.12 2744 |   +0.06 1570 |  -13.91 2804 |  Hampton
2378  Jayshayne Woodard         =  -1.05      116  |   -0.39 2085 |   -0.66 2373 |   -6.63 2216 |  East Carolina
2379  Miles Mitchell            =  -1.06       96  |   -1.93 3139 |   +0.87  691 |  -17.06 2956 |  Norfolk St.
2380  Brandon Hardy             =  -1.06      286  |   -0.30 1989 |   -0.76 2470 |   -5.81 2153 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Khalon Hudson             =  -1.06      112  |   -0.63 2329 |   -0.43 2134 |  -12.48 2711 |  Presbyterian
2382  Colby Garland             =  -1.06      308  |   -0.55 2251 |   -0.51 2228 |   -1.94 1771 |  Georgia Tech
2383  Ethan Greenberg           =  -1.06      178  |   +0.41 1253 |   -1.47 2992 |   -5.73 2144 |  Air Force
2384  Clem Edomwonyin           =  -1.06      167  |   -0.85 2519 |   -0.22 1904 |   -5.52 2118 |  Drexel
2385  Kaidon Rayfield           =  -1.07      146  |   -1.29 2859 |   +0.23 1386 |  -12.30 2698 |  Northern Colo.
2386  MJ Russell                =  -1.07      211  |   -0.61 2311 |   -0.45 2159 |   -2.39 1827 |  SFA
2387  Gabrielius Bubnys         =  -1.07       96  |   -0.53 2232 |   -0.54 2250 |   -5.13 2083 |  UT Martin
2388  Eric Mejia                =  -1.07      126  |   -0.85 2517 |   -0.22 1910 |   -6.98 2246 |  Fairfield
2389  Lucius Gibson-Savadel     =  -1.07      257  |   -1.30 2867 |   +0.23 1384 |  -22.57 3121 |  UMES
2390  Noah Shelby               =  -1.07      278  |   +0.53 1124 |   -1.61 3057 |   -5.18 2093 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Samuele Miccoli           =  -1.07      307  |   -0.62 2324 |   -0.45 2158 |   -5.60 2129 |  Niagara
2392  Joshua Osayanrhion        =  -1.08      123  |   -0.33 2019 |   -0.75 2460 |  -13.64 2784 |  Queens (NC)
2393  Alex Cotton               =  -1.08      261  |   -1.41 2923 |   +0.32 1268 |   -4.53 2018 |  Howard
2394  JR Jacobs                 =  -1.09      274  |   -0.28 1973 |   -0.81 2515 |   -8.90 2415 |  FDU
2395  Carson Vis                =  -1.09      317  |   +0.17 1510 |   -1.26 2863 |   -8.71 2393 |  UNI
2396  Trey Pettigrew            =  -1.09      108  |   -1.11 2740 |   +0.03 1610 |  -12.58 2716 |  Morgan St.
2397  Alex Doyle                =  -1.09      152  |   -0.38 2073 |   -0.71 2409 |  -21.14 3083 |  Stetson
2398  Clayton Mpiana            =  -1.09      163  |   -0.59 2289 |   -0.50 2213 |  -14.92 2857 |  Montana
2399  Samuel Shoptaw            =  -1.09      153  |   -0.52 2217 |   -0.57 2286 |   -1.79 1756 |  South Alabama
2400  Thomas Allard             =  -1.09      294  |   +0.51 1151 |   -1.60 3054 |   +0.74 1502 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Jayden Cooper             =  -1.09      165  |   -1.94 3142 |   +0.84  716 |   -7.05 2253 |  ETSU
2402  Kade Speckman             =  -1.09       88  |   -0.34 2030 |   -0.76 2464 |  -12.24 2689 |  Indiana St.
2403  Carson Schwieger          =  -1.09      171  |   -0.74 2423 |   -0.36 2060 |   -1.67 1743 |  Tulane
2404  Vinny Sigona              =  -1.10      215  |   -0.32 2005 |   -0.78 2489 |  -13.77 2791 |  Canisius
2405  Sam Donald                =  -1.10      328  |   +0.40 1264 |   -1.50 3007 |   -8.82 2404 |  Bellarmine
2406  Malik Johnson             =  -1.10       86  |   -0.15 1844 |   -0.95 2658 |  -15.62 2891 |  Idaho St.
2407  Anthony Finkley           =  -1.10      267  |   -0.58 2285 |   -0.52 2233 |   -4.85 2052 |  La Salle
2408  Bencao Vungo              =  -1.10      302  |   -0.78 2467 |   -0.32 2020 |  -17.99 2989 |  Texas Southern
2409  Trey Patterson            =  -1.10      184  |   -0.69 2383 |   -0.42 2120 |   -9.80 2499 |  Saint Peter's
2410  T'Johnn Brown             =  -1.10       95  |   -0.53 2237 |   -0.57 2288 |  -11.01 2607 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Kaan Onat                 =  -1.11      172  |   -0.96 2615 |   -0.14 1814 |   -3.19 1893 |  UT Martin
2412  Chris Walker              =  -1.11      273  |   -1.38 2906 |   +0.27 1334 |  -15.07 2866 |  Norfolk St.
2413  Mohamed Diakite           =  -1.11      289  |   +0.09 1594 |   -1.19 2829 |  -10.27 2540 |  East Texas A&M
2414  Chris Komin               =  -1.11      275  |   +0.76  898 |   -1.87 3139 |   -9.57 2473 |  Northern Ariz.
2415  Josiah Lawson             =  -1.11      206  |   -0.82 2496 |   -0.29 1987 |   -3.87 1961 |  Howard
2416  TRE.BLASSINGAME           =  -1.11      186  |   -0.75 2430 |   -0.37 2068 |   -9.68 2483 |  William & Mary
2417  Jalen Haynes              =  -1.11      131  |   -0.48 2177 |   -0.64 2351 |   -2.92 1866 |  Dayton
2418  Damarion Bonds            =  -1.11      185  |   -0.86 2527 |   -0.26 1944 |  -20.08 3062 |  Alabama St.
2419  Tarris Bouie              =  -1.12      100  |   -0.86 2530 |   -0.25 1940 |   -2.01 1781 |  Alabama
2420  Collin Kuhl               =  -1.12      194  |   +0.76  900 |   -1.88 3141 |  -21.73 3098 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Eli DeLaurier             =  -1.12      160  |   -0.12 1813 |   -0.99 2701 |   -5.07 2078 |  East Carolina
2422  Treyvon Maddox            =  -1.12      129  |   -1.24 2820 |   +0.12 1500 |   -1.92 1767 |  UNCW
2423  Dusan Eric                =  -1.12       82  |   -1.15 2770 |   +0.03 1606 |  -12.00 2674 |  Manhattan
2424  Vince Dawson III          =  -1.12      238  |   +0.10 1579 |   -1.22 2845 |  -10.26 2536 |  Morehead St.
2425  RJ Taylor                 =  -1.12      251  |   -0.07 1751 |   -1.06 2745 |  -18.21 2996 |  Oakland
2426  Cam McDaniels             =  -1.13      186  |   -0.04 1716 |   -1.09 2776 |   +2.56 1344 |  UTEP
2427  Jack Riley                =  -1.13      311  |   -0.76 2447 |   -0.37 2071 |  -10.58 2562 |  Western Ill.
2428  Bastien Rieber            =  -1.13      318  |   -0.16 1861 |   -0.97 2673 |   -6.41 2199 |  Niagara
2429  Caleb Zhu                 =  -1.13      135  |   -1.12 2746 |   -0.01 1661 |   -9.28 2447 |  Elon
2430  Ralfs Rudusans            =  -1.13      107  |   -1.04 2686 |   -0.09 1749 |   -8.57 2385 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Eddrin Bronson            =  -1.13      198  |   -0.77 2453 |   -0.37 2069 |   -5.83 2156 |  The Citadel
2432  Kevin de Kovachich        =  -1.14       82  |   -1.16 2775 |   +0.02 1611 |   -8.75 2397 |  Middle Tenn.
2433  Josh Townley-Thomas       =  -1.14      185  |   -0.55 2250 |   -0.59 2309 |   -6.78 2227 |  South Dakota
2434  Kaiden Myers              =  -1.14       89  |   -0.41 2095 |   -0.73 2447 |   -6.38 2197 |  Rice
2435  Johann Pautsch            =  -1.14      134  |   -0.43 2125 |   -0.71 2415 |  -12.82 2735 |  Southern Ind.
2436  Will Davies               =  -1.14      387  |   +1.05  652 |   -2.20 3193 |   -4.89 2058 |  Vermont
2437  DJ Shine                  =  -1.15      247  |   -0.69 2385 |   -0.46 2164 |   -8.73 2395 |  West Florida
2438  Andre Wright Jr.          =  -1.15      341  |   -0.23 1919 |   -0.92 2634 |   -4.82 2048 |  Campbell
2439  Jack Smiley               =  -1.15      263  |   -0.35 2041 |   -0.80 2510 |   -3.44 1915 |  Belmont
2440  Daeshun Ruffin            =  -1.15      159  |   -1.81 3098 |   +0.66  890 |  -24.97 3166 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Jalyke Gaines-Wyatt       =  -1.15      398  |   -0.17 1868 |   -0.98 2688 |   -6.92 2242 |  Southern Miss.
2442  Mathok Majok              =  -1.15      128  |   -0.44 2133 |   -0.72 2424 |   -9.23 2439 |  Charleston So.
2443  Tim Walker                =  -1.15      210  |   -1.53 2994 |   +0.37 1201 |   -7.64 2315 |  New Haven
2444  Jasiah Cannady            =  -1.16      291  |   -1.59 3032 |   +0.44 1131 |   -3.72 1945 |  UMass Lowell
2445  Kayden Fish               =  -1.16      124  |   -0.07 1752 |   -1.09 2772 |   -5.96 2164 |  Belmont
2446  Dennis Evans              =  -1.16      153  |   -0.94 2590 |   -0.22 1911 |   +6.40  976 |  Oregon St.
2447  Yuto Yamanouchi-Williams  =  -1.16      131  |   -1.17 2781 |   +0.01 1623 |  -12.80 2733 |  Southern Ind.
2448  Jaevian Alston            =  -1.16      104  |   -0.33 2025 |   -0.83 2535 |  -12.62 2718 |  Coastal Carolina
2449  Xander Alarie             =  -1.16      156  |   -1.40 2918 |   +0.24 1374 |   -7.08 2256 |  Bradley
2450  Melian Martinez           =  -1.16       90  |   -0.64 2346 |   -0.52 2235 |  -21.46 3090 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Donovan Rakotonanahary    =  -1.17      195  |   -0.47 2169 |   -0.70 2404 |   -7.69 2319 |  Northern Ky.
2452  Camaren Sparrow           =  -1.17      296  |   -1.56 3012 |   +0.39 1176 |  -15.66 2894 |  Coppin St.
2453  Jacob Hogarth             =  -1.17      135  |   -0.57 2273 |   -0.60 2317 |   -4.87 2055 |  James Madison
2454  Stef van Bussel           =  -1.17      211  |   -0.57 2268 |   -0.60 2327 |   -5.96 2166 |  South Dakota
2455  Zion Sensley              =  -1.17      377  |   -0.30 1988 |   -0.88 2583 |   -1.58 1734 |  LMU (CA)
2456  Rashawn Inglemon          =  -1.17      350  |   +1.24  537 |   -2.41 3224 |   -4.22 1989 |  Campbell
2457  Tyler Thompson            =  -1.17      238  |   -0.95 2605 |   -0.22 1913 |  -12.28 2696 |  Montana
2458  Hunter Te Ratana          =  -1.18      174  |   -1.11 2742 |   -0.06 1712 |  -18.39 3002 |  Mercyhurst
2459  Junior Sileu              =  -1.18       97  |   -1.06 2702 |   -0.12 1784 |  -18.92 3021 |  Nicholls
2460  Alessio Calamita          =  -1.18      144  |   -1.08 2722 |   -0.09 1760 |   -6.95 2245 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Lucas Sekasi              =  -1.18      340  |   -0.75 2439 |   -0.42 2129 |   -6.07 2172 |  Quinnipiac
2462  Ben Tweedy                =  -1.18      197  |   -0.80 2486 |   -0.38 2084 |   -8.35 2366 |  Manhattan
2463  Omer Mayer                =  -1.18      150  |   -1.86 3115 |   +0.68  873 |   -3.46 1916 |  Purdue
2464  Kevin Kearney             =  -1.18      133  |   -0.36 2054 |   -0.83 2536 |  -12.88 2739 |  Manhattan
2465  Drew Haffner              =  -1.19      132  |   -0.42 2109 |   -0.77 2480 |   -8.79 2401 |  Abilene Christian
2466  Raúl Villar               =  -1.19      233  |   -0.31 1997 |   -0.88 2594 |   -9.33 2451 |  Elon
2467  Donovan Hunter            =  -1.19      155  |   -0.42 2110 |   -0.77 2485 |  -14.21 2819 |  Southern Ind.
2468  Rich Barron               =  -1.19      141  |   -0.99 2638 |   -0.21 1896 |  -10.22 2532 |  Toledo
2469  Alijah Curry              =  -1.20       89  |   -2.35 3207 |   +1.16  492 |  -13.79 2793 |  Jacksonville St.
2470  Tanner Thomas             =  -1.20      288  |   -0.72 2407 |   -0.48 2194 |   -8.86 2409 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Azmar Abdullah            =  -1.20      309  |   -0.59 2296 |   -0.60 2328 |   -1.78 1754 |  Boston U.
2472  Deion Ware                =  -1.20      112  |   -0.20 1893 |   -1.00 2705 |  -16.07 2909 |  Louisiana
2473  Kellen Robinson           =  -1.20      127  |   -1.04 2688 |   -0.16 1831 |  -10.97 2603 |  Lindenwood
2474  Timeo Pons                =  -1.20      201  |   +0.57 1086 |   -1.77 3108 |   -7.93 2334 |  Abilene Christian
2475  RJ Smith                  =  -1.20      173  |   -1.58 3025 |   +0.38 1183 |   -7.91 2333 |  La Salle
2476  Rollie Castineyra         =  -1.20       83  |   -1.52 2988 |   +0.32 1276 |   -8.89 2413 |  Massachusetts
2477  DJ Dudley                 =  -1.20      221  |   -1.54 3002 |   +0.34 1246 |  -11.05 2611 |  New Mexico St.
2478  Jordyn Buchanan           =  -1.20      185  |   -1.22 2805 |   +0.01 1624 |   -4.55 2023 |  East Carolina
2479  Quincy Allen              =  -1.20      262  |   +0.03 1661 |   -1.23 2849 |  -13.00 2749 |  Southeastern La.
2480  Seifeldin Hendawy         =  -1.20      312  |   -0.16 1852 |   -1.04 2740 |  -11.29 2624 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Isaac Johnson             =  -1.20      144  |   -0.96 2609 |   -0.25 1934 |   -7.17 2264 |  Manhattan
2482  Uchenna Amene             =  -1.21       90  |   -0.95 2598 |   -0.26 1945 |  -13.32 2768 |  Central Mich.
2483  Mark Brown                =  -1.21      263  |   +0.11 1562 |   -1.32 2900 |  -10.24 2535 |  Utah Tech
2484  JJ Gray                   =  -1.21      189  |   +0.23 1445 |   -1.44 2979 |  -11.37 2627 |  Long Beach St.
2485  Alexander Lesburt Jr.     =  -1.21      361  |   -0.88 2546 |   -0.33 2026 |   -5.59 2128 |  Merrimack
2486  David Simonovic           =  -1.21      202  |   +0.14 1535 |   -1.35 2924 |   -6.22 2183 |  Drexel
2487  Kjay Bradley              =  -1.21      263  |   -0.71 2406 |   -0.50 2220 |   -0.91 1660 |  CSU Bakersfield
2488  Isaiah Campbell-Finch     =  -1.22      136  |   -0.23 1917 |   -0.99 2699 |   -7.58 2308 |  Samford
2489  Davis Kern                =  -1.22      253  |   +0.22 1455 |   -1.43 2967 |   +0.69 1506 |  South Dakota St.
2490  Shadrak Lasu              =  -1.22      147  |   -1.48 2969 |   +0.27 1342 |  -11.44 2630 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Harrison Pickett          =  -1.22      121  |   -1.63 3045 |   +0.41 1153 |  -34.94 3238 |  Ark.-Pine Bluff
2492  Ethan Duncan              =  -1.22      221  |   -0.43 2119 |   -0.79 2499 |   -5.92 2162 |  California Baptist
2493  Cooper Kesler             =  -1.22      324  |   -0.50 2197 |   -0.72 2429 |   -5.55 2121 |  Lafayette
2494  Sidi Gueye                =  -1.22      153  |   +0.51 1145 |   -1.73 3102 |   -1.83 1760 |  Santa Clara
2495  Travelle Bryson           =  -1.22      150  |   -0.43 2128 |   -0.79 2494 |  -12.63 2722 |  Western Caro.
2496  Mykolaus Ivanauskas       =  -1.23      125  |   -0.81 2488 |   -0.42 2125 |   -4.17 1982 |  NIU
2497  Gage Howard               =  -1.23      144  |   -0.89 2550 |   -0.34 2038 |  -13.96 2810 |  Loyola Maryland
2498  Andre Ngomabie            =  -1.23      136  |   -0.72 2410 |   -0.51 2224 |   -8.30 2362 |  South Carolina St.
2499  Isaiah Barganier          =  -1.23      124  |   -1.23 2813 |   -0.00 1644 |  -23.49 3135 |  Alabama St.
2500  Niko Abusara              =  -1.23      154  |   +0.06 1621 |   -1.29 2884 |   -7.95 2337 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Matthew Zobrist           =  -1.23      162  |   -0.38 2077 |   -0.85 2552 |   -5.52 2117 |  Belmont
2502  Ryan Bewley               =  -1.23      167  |   -0.88 2543 |   -0.35 2054 |  -15.04 2865 |  LIU
2503  Jaylen Curry              =  -1.24      266  |   -0.78 2469 |   -0.46 2165 |   +4.66 1149 |  Virginia Tech
2504  Manasseh Stackhouse       =  -1.24      220  |   -0.63 2335 |   -0.60 2326 |   -3.96 1964 |  IU Indy
2505  RChaun King               =  -1.24      140  |   -1.10 2733 |   -0.14 1806 |  -25.17 3169 |  Southern U.
2506  Christian Henry           =  -1.24      195  |   -0.72 2412 |   -0.52 2237 |   -4.99 2068 |  Kent St.
2507  Jinup Dobuol              =  -1.24      132  |   -1.92 3138 |   +0.68  874 |  -15.54 2889 |  Monmouth
2508  Braden Housley            =  -1.24      230  |   -0.36 2060 |   -0.88 2588 |   -3.61 1936 |  Utah Valley
2509  David Simon               =  -1.24      129  |   -0.64 2341 |   -0.61 2329 |  -18.36 3000 |  West Ga.
2510  Kaleb Siler               =  -1.24      173  |   -1.38 2907 |   +0.14 1490 |   -6.01 2171 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Dylan Godfrey             =  -1.25      243  |   -0.28 1963 |   -0.97 2676 |   -5.19 2095 |  Binghamton
2512  Lureon Walker             =  -1.25       94  |   -1.46 2956 |   +0.21 1404 |  -17.61 2975 |  Monmouth
2513  Bobby Cannon              =  -1.25      184  |   -1.06 2703 |   -0.19 1867 |  -23.96 3145 |  Alcorn
2514  Antoine Almuttar          =  -1.25      239  |   -0.51 2212 |   -0.73 2445 |  -11.15 2618 |  Northwestern St.
2515  Taj Glover                =  -1.25       98  |   -0.88 2542 |   -0.37 2076 |  -15.58 2890 |  Sacramento St.
2516  William Kassi             =  -1.25      138  |   +0.01 1678 |   -1.26 2866 |  -22.03 3109 |  Oakland
2517  Nehemiah Turner           =  -1.25      125  |   -0.87 2538 |   -0.38 2085 |  -14.81 2853 |  Jacksonville
2518  Naas Cunningham           =  -1.25      253  |   -0.49 2189 |   -0.76 2474 |   -7.71 2320 |  Jacksonville St.
2519  Nedas Cholevinskas        =  -1.26       90  |   -0.53 2234 |   -0.73 2437 |  -12.18 2681 |  Quinnipiac
2520  Dylan Rowe                =  -1.26      149  |   -0.13 1818 |   -1.13 2801 |  -10.28 2541 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Brady Shoulders           =  -1.26      312  |   -0.08 1769 |   -1.18 2822 |  -10.46 2554 |  Mercer
2522  Hunter Vaughn             =  -1.26      175  |   -1.20 2794 |   -0.06 1711 |   -9.15 2432 |  Western Ill.
2523  Cameron Wallace           =  -1.26      262  |   -0.00 1687 |   -1.26 2867 |   -7.89 2332 |  Southern Miss.
2524  Hayden Wood               =  -1.26      205  |   +0.10 1581 |   -1.36 2928 |  -12.37 2702 |  Jacksonville
2525  Kyle Marshall             =  -1.26      119  |   -0.82 2499 |   -0.44 2148 |  -17.38 2968 |  Bucknell
2526  Jace Posey                =  -1.26      243  |   +0.36 1305 |   -1.62 3059 |   -6.85 2236 |  UTRGV
2527  Tycen McDaniels           =  -1.27      205  |   -0.75 2436 |   -0.51 2230 |   -7.48 2296 |  UT Arlington
2528  Richie Rosa               =  -1.27      149  |   -1.33 2876 |   +0.06 1573 |  -18.46 3005 |  Rider
2529  Amare Hereford            =  -1.27      326  |   +0.29 1372 |   -1.56 3038 |  -14.33 2828 |  Milwaukee
2530  Fidel Rotta               =  -1.27      217  |   -0.21 1905 |   -1.06 2748 |   -8.85 2405 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Ja'Caiden Cone            =  -1.28      100  |   -0.63 2336 |   -0.64 2358 |  -11.27 2622 |  South Carolina St.
2532  Oswin Erhunmwunse         =  -1.28      136  |   -1.00 2643 |   -0.28 1977 |   -1.36 1709 |  Creighton
2533  Isaac Ondekane            =  -1.28      183  |   +0.15 1527 |   -1.44 2975 |  -14.20 2818 |  Omaha
2534  Carl Parrish              =  -1.29      330  |   -0.08 1764 |   -1.21 2839 |   -8.36 2367 |  Presbyterian
2535  Jordan Gabriel            =  -1.29      207  |   -1.01 2658 |   -0.28 1969 |   -5.02 2072 |  Marist
2536  Robert Davis Jr.          =  -1.29      222  |   +0.08 1601 |   -1.37 2932 |   -9.81 2501 |  Troy
2537  Jerry Guerrero            =  -1.29      131  |   +0.19 1488 |   -1.48 2999 |  -15.09 2869 |  Canisius
2538  Lucas Scroggins           =  -1.30      149  |   -0.75 2431 |   -0.55 2263 |   -1.90 1766 |  UIC
2539  Zoumana Traore            =  -1.30      253  |   -2.81 3237 |   +1.51  291 |   -7.86 2328 |  New Haven
2540  Jonny Jordan Jr.          =  -1.30      244  |   -0.88 2549 |   -0.42 2122 |  -11.94 2668 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Steele Venters            =  -1.30      252  |   +0.50 1158 |   -1.80 3119 |   -0.40 1613 |  Washington
2542  Daye Kaba                 =  -1.31       82  |   -0.34 2035 |   -0.97 2671 |  -22.33 3115 |  Wagner
2543  Nasir Mann                =  -1.31      449  |   +1.17  592 |   -2.48 3230 |   -7.48 2295 |  Queens (NC)
2544  Rich Brisco               =  -1.31      290  |   -1.05 2693 |   -0.26 1948 |  -16.10 2912 |  Rider
2545  Delyle Williams           =  -1.31      163  |   -0.44 2131 |   -0.88 2586 |  -19.09 3025 |  Jackson St.
2546  Iverson King              =  -1.31      156  |   -0.33 2024 |   -0.98 2687 |  -10.85 2593 |  Presbyterian
2547  Zion Wilburn              =  -1.32      126  |   -0.64 2344 |   -0.68 2383 |   -2.33 1817 |  Georgia St.
2548  Josh Scott                =  -1.32      218  |   -0.57 2267 |   -0.76 2467 |  -11.31 2625 |  Lipscomb
2549  Kenyon Goodin             =  -1.33      294  |   -1.02 2663 |   -0.31 2000 |   -9.54 2472 |  Bellarmine
2550  Kam Sanders               =  -1.33      346  |   +0.50 1160 |   -1.83 3125 |   -4.53 2019 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Derek Edmond              =  -1.33      323  |   -1.48 2970 |   +0.15 1471 |   -7.05 2252 |  USC Upstate
2552  Mazi Mosley               =  -1.33      323  |   -0.89 2552 |   -0.45 2155 |   -1.92 1769 |  LMU (CA)
2553  Clayton Everett, Jr       =  -1.33      102  |   -1.13 2754 |   -0.20 1886 |  -12.21 2685 |  South Carolina St.
2554  Rokas Zilys               =  -1.34      185  |   -0.10 1794 |   -1.24 2850 |   -5.12 2081 |  VMI
2555  Erik Oliver-Bush          =  -1.34      264  |   -2.80 3236 |   +1.46  318 |   -6.85 2235 |  New Hampshire
2556  Omer Hamama               =  -1.34      145  |   -0.59 2286 |   -0.75 2458 |  -12.39 2703 |  Eastern Ky.
2557  Zion Pipkin               =  -1.34      220  |   -1.29 2858 |   -0.05 1699 |   -9.81 2503 |  Sam Houston
2558  Torrey Brooks Jr          =  -1.34      194  |   -0.48 2179 |   -0.87 2573 |  -12.40 2704 |  Monmouth
2559  Bobby Montgomery Jr.      =  -1.34      213  |   -1.85 3110 |   +0.50 1055 |   -7.15 2260 |  Binghamton
2560  Wilguens Junior Exacte    =  -1.35      301  |   -0.84 2511 |   -0.51 2226 |   -8.52 2379 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Evan Morton               =  -1.35      234  |   -0.77 2461 |   -0.58 2292 |  -11.79 2658 |  UMBC
2562  Tyler Weaver              =  -1.35      113  |   -0.71 2404 |   -0.64 2355 |   -8.22 2359 |  Utah Valley
2563  Tyler McKinley            =  -1.35      117  |   -1.07 2710 |   -0.28 1970 |   -2.66 1844 |  Charlotte
2564  Aidan Losiewicz           =  -1.35      132  |   -0.17 1871 |   -1.18 2821 |  -10.23 2533 |  New Haven
2565  Devin Brown               =  -1.35      137  |   -1.58 3020 |   +0.23 1388 |  -13.13 2761 |  Alabama A&M
2566  O'Marion Harvey           =  -1.35      125  |   -0.53 2238 |   -0.82 2532 |  -16.35 2927 |  Monmouth
2567  DeAndre Lewis             =  -1.35      162  |   -0.63 2330 |   -0.73 2438 |   -9.35 2452 |  Purdue Fort Wayne
2568  Melvin Bell Jr.           =  -1.36      347  |   +0.49 1168 |   -1.85 3129 |   -9.28 2446 |  North Dakota St.
2569  Cam Lowe                  =  -1.36      276  |   +1.48  406 |   -2.84 3245 |   -9.26 2442 |  Wofford
2570  Darius Kane               =  -1.36      231  |   -1.26 2832 |   -0.10 1771 |  -16.12 2915 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Isaiah Vick               =  -1.36      245  |   -1.67 3060 |   +0.31 1284 |  -10.61 2564 |  Northwestern St.
2572  Reece Robinson            =  -1.36      166  |   -0.27 1957 |   -1.09 2780 |   -5.64 2133 |  North Texas
2573  Brandon Arnold            =  -1.36      118  |   -1.37 2899 |   +0.01 1626 |   -9.83 2505 |  Marist
2574  Amont'e Allen-Johnson     =  -1.36      307  |   -0.28 1972 |   -1.08 2768 |   -7.41 2287 |  USC Upstate
2575  Maguire Mitchell          =  -1.36      268  |   -1.51 2985 |   +0.15 1478 |   -5.38 2109 |  Indiana St.
2576  Courtney Wallace          =  -1.36      263  |   -1.46 2960 |   +0.10 1531 |   -7.95 2336 |  Yale
2577  Ashton Walker             =  -1.36      274  |   -1.06 2700 |   -0.31 2004 |  -13.15 2762 |  Monmouth
2578  Bryce Eaton               =  -1.37      257  |   -1.94 3141 |   +0.57  992 |   -8.51 2378 |  Saint Peter's
2579  Sebastian Hartmann        =  -1.37      249  |   -0.91 2568 |   -0.46 2170 |   -3.25 1900 |  Kansas City
2580  Rylan Parsley             =  -1.37      118  |   -0.77 2460 |   -0.60 2320 |   -6.42 2202 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Daquan Davis              =  -1.37      395  |   -1.22 2807 |   -0.16 1830 |  -12.71 2727 |  LIU
2582  Jalen Harper              =  -1.37      104  |   -0.51 2207 |   -0.86 2566 |   +0.31 1558 |  Rhode Island
2583  Mekhi Connor              =  -1.37      203  |   -1.51 2984 |   +0.14 1488 |  -15.97 2904 |  UIW
2584  PJ Farmer                 =  -1.37      195  |   +0.26 1398 |   -1.64 3064 |  -12.76 2729 |  Southeast Mo. St.
2585  Villiam Garcia Adsten     =  -1.38      152  |   -1.95 3145 |   +0.57  983 |  -13.36 2769 |  Maine
2586  Dani Pounds               =  -1.38      153  |   -1.75 3078 |   +0.37 1208 |  -12.94 2742 |  Louisiana
2587  Jamil Miller              =  -1.38      312  |   -0.96 2610 |   -0.42 2128 |  -11.99 2673 |  Eastern Wash.
2588  Malik Olafioye            =  -1.38      154  |   -1.04 2690 |   -0.34 2036 |  -14.87 2854 |  Chicago St.
2589  Benjamin Thornbrue        =  -1.39      192  |   -1.06 2701 |   -0.33 2025 |   -8.77 2399 |  Bradley
2590  Ayuba Bryant Jr.          =  -1.39      225  |   -0.98 2632 |   -0.41 2113 |   -9.50 2468 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Nas Hart                  =  -1.39      227  |   -1.46 2954 |   +0.07 1567 |   -6.17 2180 |  Quinnipiac
2592  Anastasios Rozakeas       =  -1.39      140  |   -1.79 3089 |   +0.40 1159 |  -11.74 2654 |  Mount St. Mary's
2593  Larry Hughes II           =  -1.39      222  |   -1.45 2952 |   +0.06 1578 |  -12.45 2708 |  Sacramento St.
2594  Thomas Ndong              =  -1.40      110  |   -0.24 1932 |   -1.16 2810 |   -2.97 1868 |  Saint Mary's (CA)
2595  Cameron Brown             =  -1.40      114  |   -0.59 2290 |   -0.81 2519 |  -14.41 2835 |  Little Rock
2596  Gus Etchison              =  -1.40      265  |   +0.08 1604 |   -1.47 2996 |   -5.37 2108 |  IU Indy
2597  Justin McCarter           =  -1.40      183  |   +0.03 1656 |   -1.43 2964 |  -10.14 2524 |  Eastern Ky.
2598  Truman Byrne              =  -1.40      233  |   -0.37 2062 |   -1.03 2732 |  -13.63 2783 |  Lipscomb
2599  Jordan Briggs             =  -1.40      185  |   -1.05 2692 |   -0.35 2050 |  -16.68 2945 |  Detroit Mercy
2600  Jordan Cain               =  -1.40      111  |   -1.90 3127 |   +0.50 1058 |  -13.84 2798 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Edir Ortiz                =  -1.40      206  |   -0.25 1947 |   -1.15 2808 |   -9.94 2514 |  Purdue Fort Wayne
2602  Macarhy Morris            =  -1.40      298  |   -0.54 2246 |   -0.86 2565 |  -12.44 2706 |  Idaho St.
2603  Willan Marie-Anais        =  -1.41      185  |   -0.70 2397 |   -0.71 2408 |   -8.04 2344 |  Abilene Christian
2604  Joshua Ingram             =  -1.41      244  |   -0.55 2259 |   -0.85 2557 |   -4.03 1969 |  Lehigh
2605  Jayden Thomas             =  -1.41      155  |   -0.07 1756 |   -1.34 2910 |  -17.71 2981 |  UIW
2606  Jean Paul Ndong           =  -1.41      112  |   -0.91 2573 |   -0.50 2210 |  -16.39 2929 |  UMBC
2607  Max Frazier               =  -1.42      300  |   -1.42 2931 |   +0.01 1630 |  -11.73 2653 |  Hampton
2608  Rashaad Davis             =  -1.42      288  |   +0.23 1439 |   -1.65 3070 |  -14.37 2832 |  Southern Utah
2609  Max Langenfeld            =  -1.42      264  |   -0.10 1799 |   -1.31 2893 |   -3.30 1902 |  Evansville
2610  Deshawn Jean-Charles      =  -1.42      180  |   -0.55 2255 |   -0.87 2574 |  -14.70 2848 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Logan Threatt             =  -1.42      141  |   -0.53 2233 |   -0.89 2601 |  -11.65 2645 |  Denver
2612  Daivion Traylor           =  -1.42      238  |   -0.42 2102 |   -1.00 2707 |  -13.11 2759 |  Western Ill.
2613  Sean Stewart              =  -1.42       87  |   -0.42 2112 |   -1.00 2704 |   -4.14 1977 |  Oregon
2614  Thiago Sucatzky           =  -1.42      219  |   -0.03 1710 |   -1.40 2951 |  -22.90 3124 |  Stetson
2615  Miikka Muurinen           =  -1.42      202  |   -0.18 1885 |   -1.24 2851 |   +5.62 1052 |  Arkansas
2616  Isaiah Alexander          =  -1.42      229  |   -0.45 2143 |   -0.97 2677 |   -7.89 2331 |  West Florida
2617  Joao Panzo                =  -1.42       95  |   -1.67 3058 |   +0.24 1370 |  -10.09 2521 |  VMI
2618  Daniil Glazkov            =  -1.43      113  |   -1.42 2930 |   -0.00 1646 |  -13.93 2807 |  Vermont
2619  Jayden Wright             =  -1.43      232  |   -0.50 2199 |   -0.93 2643 |  -16.57 2939 |  Eastern Ill.
2620  Reece Hagy                =  -1.43      100  |   -1.03 2674 |   -0.40 2101 |  -11.65 2646 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Jerry Ashley Jr.          =  -1.43      251  |   -0.94 2589 |   -0.49 2207 |   -9.64 2480 |  Navy
2622  Miles Goodman             =  -1.43      101  |   -0.76 2450 |   -0.67 2379 |  -12.19 2682 |  UT Arlington
2623  Ryan Abelman              =  -1.43      259  |   +0.83  846 |   -2.26 3202 |  -10.52 2560 |  Northern Ariz.
2624  Ahmed Nedal Abdelrahman   =  -1.44      185  |   -0.12 1812 |   -1.31 2894 |  -20.51 3067 |  Texas Southern
2625  Jeremiah Hammond          =  -1.44      193  |   +0.11 1561 |   -1.55 3037 |  -13.07 2755 |  Northern Colo.
2626  Marcus Banks              =  -1.44      259  |   -0.59 2291 |   -0.85 2553 |   -8.17 2351 |  The Citadel
2627  Noah Collier              =  -1.44      267  |   -0.18 1884 |   -1.26 2865 |   -5.26 2100 |  La Salle
2628  Spencer Elliott           =  -1.44      130  |   -1.11 2738 |   -0.34 2028 |   -3.65 1940 |  UNCW
2629  Noah Amenhauser           =  -1.44      215  |   +0.35 1320 |   -1.79 3116 |  -10.65 2569 |  Long Beach St.
2630  Vophcy Prophete           =  -1.45      164  |   -0.49 2191 |   -0.95 2662 |  -13.44 2772 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Always Wright             =  -1.45      135  |   -0.02 1708 |   -1.43 2963 |  -11.90 2665 |  UTRGV
2632  Greyson Uelmen            =  -1.45      301  |   +0.46 1203 |   -1.91 3155 |   -9.40 2459 |  UNI
2633  N'famara Dabo             =  -1.45      302  |   -1.01 2650 |   -0.44 2149 |   -4.38 2007 |  Brown
2634  Treysen Eaglestaff        =  -1.45      200  |   -0.07 1754 |   -1.38 2939 |   -9.44 2467 |  UC San Diego
2635  Marcos Gonzales           =  -1.45       87  |   -0.06 1739 |   -1.39 2947 |  -16.67 2943 |  The Citadel
2636  Makhi Myles               =  -1.45      145  |   +0.95  745 |   -2.40 3221 |  -24.75 3160 |  Stetson
2637  Mikkel Tyne               =  -1.45      199  |   -0.32 2010 |   -1.13 2799 |   -7.03 2250 |  Buffalo
2638  Max Green                 =  -1.45      247  |   -0.76 2444 |   -0.69 2401 |   -3.31 1904 |  Col. of Charleston
2639  Trey Moss                 =  -1.45      201  |   +0.11 1573 |   -1.56 3040 |   -7.28 2273 |  La Salle
2640  Carson Smith              =  -1.45      111  |   +0.41 1254 |   -1.86 3137 |  -16.34 2926 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Will Mortimore            =  -1.45      140  |   +0.05 1632 |   -1.51 3010 |   -8.21 2355 |  Col. of Charleston
2642  Zach Matulu               =  -1.46      271  |   -0.51 2205 |   -0.95 2655 |   -9.31 2449 |  UAlbany
2643  Miles Klapper             =  -1.46      299  |   +0.12 1555 |   -1.58 3048 |   -5.98 2167 |  Idaho
2644  Antonio Shannon           =  -1.46      220  |   -0.06 1742 |   -1.40 2953 |   -8.62 2389 |  Grambling
2645  Robert Hinton             =  -1.46      284  |   -0.66 2364 |   -0.80 2504 |  -10.83 2588 |  Harvard
2646  Vasean Allette            =  -1.46      231  |   -1.03 2668 |   -0.44 2141 |  -14.06 2812 |  LIU
2647  JT Rock                   =  -1.47       85  |   -0.68 2379 |   -0.79 2492 |  -14.41 2834 |  Kansas St.
2648  Josh Akpovwa              =  -1.47      115  |   -1.43 2942 |   -0.04 1684 |  -26.37 3190 |  Texas Southern
2649  Declan Ryan               =  -1.47      105  |   -1.00 2647 |   -0.47 2181 |  -15.54 2888 |  Holy Cross
2650  Ebenezer Ogoh             =  -1.47       96  |   -0.70 2394 |   -0.78 2488 |  -24.94 3165 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Leandro Gysel             =  -1.47      256  |   -1.40 2915 |   -0.08 1735 |  -12.65 2724 |  Le Moyne
2652  Chip Brunt                =  -1.47      100  |   -1.26 2833 |   -0.22 1905 |  -23.65 3139 |  Jackson St.
2653  Brandon McCreesh          =  -1.47      297  |   -1.33 2875 |   -0.15 1818 |  -15.90 2901 |  UIW
2654  Xander Wedlow             =  -1.47      128  |   -1.38 2905 |   -0.10 1767 |  -19.74 3047 |  Texas Southern
2655  Jaelyn Lee                =  -1.48      161  |   -0.16 1853 |   -1.32 2899 |  -23.14 3128 |  Prairie View
2656  Jermaurhiyun Anderson     =  -1.48      103  |   -1.58 3018 |   +0.10 1534 |  -13.65 2785 |  UNC Asheville
2657  Griffin Barrouk           =  -1.48      320  |   +1.11  623 |   -2.59 3234 |   -4.62 2032 |  Sacred Heart
2658  Ashton Williamson         =  -1.49      135  |   -0.84 2512 |   -0.65 2369 |  -12.94 2741 |  Purdue Fort Wayne
2659  Jalen Kampen              =  -1.49      197  |   -0.29 1985 |   -1.20 2833 |  -10.97 2602 |  Central Mich.
2660  Langston Hackworth        =  -1.49      102  |   -0.63 2328 |   -0.86 2569 |  -16.32 2925 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Alex Kazanecki            =  -1.49      111  |   -0.93 2587 |   -0.56 2270 |   -8.30 2361 |  Delaware
2662  Josiah Davis              =  -1.49      298  |   -0.97 2621 |   -0.53 2241 |   -5.74 2145 |  CSUN
2663  DJ Daniel                 =  -1.49      148  |   -0.70 2398 |   -0.79 2501 |  -12.26 2692 |  Gardner-Webb
2664  Jaelon Germany            =  -1.50      284  |   -1.35 2888 |   -0.15 1824 |  -10.84 2589 |  Holy Cross
2665  Ziyade Ndancky            =  -1.50      210  |   -0.59 2287 |   -0.91 2623 |  -18.09 2992 |  ULM
2666  Alex Bruskotter           =  -1.50      148  |   -1.48 2966 |   -0.02 1670 |  -15.08 2868 |  Cleveland St.
2667  Zion Stanford             =  -1.50      287  |   -0.81 2489 |   -0.69 2402 |   +1.82 1417 |  Towson
2668  Stephen Osei              =  -1.50      103  |   -0.89 2555 |   -0.61 2336 |  -21.41 3088 |  Monmouth
2669  Daniel Thomas             =  -1.50      285  |   -0.67 2367 |   -0.83 2540 |   -9.38 2457 |  UNC Asheville
2670  Dalman Alexander          =  -1.50      187  |   -1.21 2799 |   -0.30 1994 |  -12.79 2732 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Carl Thompson III         =  -1.51      172  |   -0.86 2528 |   -0.65 2364 |  -10.05 2520 |  Purdue Fort Wayne
2672  Ace Talbert               =  -1.51      185  |   -0.75 2435 |   -0.76 2462 |  -14.07 2813 |  Gardner-Webb
2673  Ladji Dembele             =  -1.51      182  |   +0.07 1613 |   -1.57 3044 |   -9.77 2496 |  Washington St.
2674  John Broom                =  -1.51      322  |   +1.42  438 |   -2.93 3248 |   -4.70 2042 |  Vermont
2675  Davee Flowers             =  -1.51      166  |   -0.20 1896 |   -1.31 2892 |  -15.65 2892 |  Western Ill.
2676  Joven Dulay               =  -1.51      128  |   +0.33 1334 |   -1.85 3130 |  -14.23 2822 |  Idaho St.
2677  Andrew Alia               =  -1.51      258  |   +0.05 1640 |   -1.56 3039 |   -3.00 1874 |  Drake
2678  Corey Caulker             =  -1.52      243  |   -0.76 2445 |   -0.76 2463 |   -4.62 2033 |  FIU
2679  Nasir Whitlock            =  -1.52      247  |   -1.04 2685 |   -0.47 2187 |   -1.46 1720 |  Georgia Tech
2680  Malachi Brown             =  -1.52      213  |   -1.23 2811 |   -0.29 1981 |  -12.28 2694 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Arius Alijosius           =  -1.52      256  |   -1.94 3143 |   +0.42 1149 |  -11.09 2614 |  Holy Cross
2682  Marcus Eaves              =  -1.52      184  |   +0.47 1200 |   -1.99 3164 |  -15.26 2877 |  Southeast Mo. St.
2683  Doyel Cockrill III        =  -1.52      272  |   -0.80 2480 |   -0.73 2436 |  -12.61 2717 |  Nicholls
2684  Cole Kirouac              =  -1.52      137  |   -1.43 2938 |   -0.09 1752 |   -4.06 1971 |  Georgia Tech
2685  Garrett Shoemaker         =  -1.53      264  |   +0.33 1332 |   -1.86 3134 |  -13.75 2790 |  Southeastern La.
2686  Delang Muon               =  -1.53      215  |   -1.10 2732 |   -0.42 2130 |   -1.23 1687 |  Arkansas St.
2687  Yanis Ndjonga             =  -1.53      279  |   -0.78 2468 |   -0.75 2455 |  -12.34 2700 |  Southeastern La.
2688  Lyndell Buckingham Jr.    =  -1.53      130  |   -0.46 2154 |   -1.07 2757 |  -19.58 3041 |  Jacksonville
2689  Sean Griffin              =  -1.54      143  |   -0.81 2494 |   -0.73 2440 |  -13.51 2775 |  Navy
2690  Mason Blackwood           =  -1.54      142  |   -0.57 2269 |   -0.97 2679 |   -5.86 2158 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Levi Beckwith             =  -1.54      198  |   -1.10 2727 |   -0.44 2154 |  -23.86 3143 |  UMES
2692  Matar Diop                =  -1.54       96  |   -1.10 2728 |   -0.44 2147 |  -21.36 3087 |  Lindenwood
2693  Max Iversen               =  -1.54      386  |   +0.92  775 |   -2.46 3228 |   -8.89 2411 |  North Dakota St.
2694  K'Jei Parker              =  -1.54      160  |   -1.59 3027 |   +0.04 1597 |   -9.24 2440 |  Ball St.
2695  Makai Kvamme              =  -1.55      356  |   -0.48 2181 |   -1.07 2758 |  -10.79 2583 |  Western Ill.
2696  Mobi Ikegwuruka           =  -1.55      150  |   -0.50 2193 |   -1.05 2743 |  -11.10 2616 |  Troy
2697  Landyn Colyer             =  -1.55      192  |   -1.37 2901 |   -0.17 1855 |   -7.46 2291 |  Middle Tenn.
2698  Parby Kabamba             =  -1.55      109  |   -0.64 2348 |   -0.91 2620 |  -13.66 2786 |  Radford
2699  EJ Smith                  =  -1.55      140  |   -0.00 1688 |   -1.55 3031 |  -14.36 2829 |  Presbyterian
2700  Karmani Gregory           =  -1.55      304  |   -1.29 2851 |   -0.27 1955 |   -5.27 2101 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Luke Hunger               =  -1.56      200  |   -0.18 1883 |   -1.37 2934 |   +1.00 1475 |  Boston College
2702  Cameron Simpson           =  -1.56      129  |   -0.71 2405 |   -0.85 2554 |  -17.97 2987 |  Nicholls
2703  ArDarius Grayson          =  -1.57      248  |   +0.13 1546 |   -1.70 3093 |  -13.53 2778 |  Weber St.
2704  Diego Roman               =  -1.57      192  |   -1.29 2852 |   -0.29 1980 |   -4.00 1967 |  South Alabama
2705  Jamari Piercy             =  -1.57      219  |   -1.86 3114 |   +0.29 1313 |  -17.75 2985 |  Coppin St.
2706  Jaylen Peterson           =  -1.57      322  |   -0.89 2561 |   -0.68 2391 |   -9.76 2493 |  Presbyterian
2707  Dylan Warlick             =  -1.58      325  |   -0.47 2165 |   -1.11 2792 |  -12.99 2747 |  Weber St.
2708  Darrion Baker             =  -1.58      180  |   -1.31 2868 |   -0.27 1960 |  -10.45 2552 |  SIUE
2709  Andrija Radojevic         =  -1.59      110  |   -0.40 2091 |   -1.19 2825 |  -12.95 2743 |  North Dakota
2710  Trey Simmons              =  -1.59       92  |   -1.26 2840 |   -0.33 2021 |   -8.56 2383 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Isaiah Dorceus            =  -1.59      141  |   -0.96 2606 |   -0.64 2353 |  -18.75 3013 |  Milwaukee
2712  Wyatt Triestman           =  -1.60      148  |   -1.62 3043 |   +0.02 1612 |  -13.28 2767 |  Maine
2713  Caleb Cameron             =  -1.60      293  |   -0.63 2333 |   -0.97 2678 |  -23.66 3140 |  Mississippi Val.
2714  Jeremiah Kwarteng         =  -1.60      227  |   -1.09 2724 |   -0.52 2232 |  -10.75 2580 |  Morgan St.
2715  Jasir Rencher             =  -1.61       97  |   -1.13 2751 |   -0.48 2197 |   -8.10 2345 |  Washington
2716  Josh Dixon                =  -1.61      188  |   -0.07 1749 |   -1.55 3029 |   -7.06 2254 |  Ga. Southern
2717  Chuck Hare                =  -1.61      161  |   -0.69 2390 |   -0.92 2633 |  -15.65 2893 |  Holy Cross
2718  Kyle Grill                =  -1.62      155  |   -1.77 3083 |   +0.15 1474 |   -8.55 2381 |  Bradley
2719  Lohan Stephane Djiya      =  -1.62      146  |   -1.39 2911 |   -0.23 1918 |  -19.07 3024 |  Chicago St.
2720  Ace Meeks                 =  -1.62      131  |   -1.60 3033 |   -0.03 1676 |   -6.11 2178 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Marcus Wilson             =  -1.62      221  |   -0.71 2403 |   -0.92 2630 |  -13.01 2750 |  Sacramento St.
2722  Josh Pickett              =  -1.63      252  |   -2.01 3152 |   +0.38 1190 |  -13.79 2794 |  LIU
2723  Gavin Welch               =  -1.63      295  |   -0.35 2049 |   -1.28 2874 |  -17.71 2982 |  Eastern Ill.
2724  Cam Gillus                =  -1.63      369  |   -2.32 3205 |   +0.69  870 |   -4.20 1984 |  Howard
2725  Adrian Petkovic           =  -1.63      111  |   -1.20 2793 |   -0.43 2137 |   -8.26 2360 |  Drexel
2726  Justin Redmond            =  -1.63      237  |   -0.68 2374 |   -0.95 2664 |  -15.91 2902 |  West Ga.
2727  Landren Blocker           =  -1.63      147  |   -1.23 2815 |   -0.40 2108 |  -19.37 3034 |  Southeast Mo. St.
2728  Christian Barnes          =  -1.64       95  |   -1.15 2765 |   -0.49 2203 |  -16.39 2930 |  South Carolina St.
2729  Omer Suljanovic           =  -1.64      118  |   -0.14 1839 |   -1.50 3006 |   -4.45 2012 |  UC Davis
2730  Cam Ryans                 =  -1.64      227  |   -1.18 2788 |   -0.46 2168 |   -9.51 2470 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Dehrio McCaskill          =  -1.64      216  |   -0.96 2613 |   -0.68 2389 |  -10.21 2530 |  SIUE
2732  Danny Young               =  -1.65      201  |   -1.56 3011 |   -0.09 1746 |   -9.59 2475 |  New Haven
2733  Mekhi Fitts               =  -1.65      237  |   -1.44 2949 |   -0.20 1895 |  -10.64 2566 |  Grambling
2734  Will Fowler               =  -1.65      157  |   -1.63 3046 |   -0.02 1672 |  -14.47 2838 |  Canisius
2735  Jaden Vance               =  -1.65      122  |   -0.24 1934 |   -1.41 2959 |  -13.59 2782 |  UC San Diego
2736  Yvens Paul                =  -1.66      168  |   -1.08 2714 |   -0.58 2296 |  -14.42 2836 |  Eastern Ky.
2737  Leon Horner               =  -1.66      280  |   +0.76  903 |   -2.42 3225 |   -6.66 2218 |  Jacksonville St.
2738  Jordan Mathews            =  -1.66      143  |   -1.03 2669 |   -0.63 2346 |  -13.95 2809 |  Saint Peter's
2739  Mooda Gittens             =  -1.66      143  |   -0.59 2297 |   -1.07 2753 |  -10.88 2594 |  Sacred Heart
2740  Daylon Dickerson          =  -1.66      202  |   -0.33 2022 |   -1.33 2904 |  -10.37 2548 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Danilo Jovanovich         =  -1.66      355  |   +0.18 1496 |   -1.84 3128 |  -15.14 2871 |  Milwaukee
2742  Sebastian Robinson        =  -1.67      173  |   +0.63 1031 |   -2.29 3207 |  -13.49 2774 |  A&M-Corpus Christi
2743  Jacob Huggins             =  -1.67      186  |   -0.66 2360 |   -1.01 2713 |   -6.30 2190 |  Princeton
2744  Jayden Williams           =  -1.67      322  |   -1.54 3003 |   -0.13 1800 |  -13.39 2770 |  Bucknell
2745  Samu Adler                =  -1.67      221  |   -1.39 2912 |   -0.28 1976 |   -1.46 1721 |  Butler
2746  Jahki Howard              =  -1.67      274  |   +0.70  964 |   -2.37 3218 |  -13.02 2751 |  LIU
2747  Elton Smith               =  -1.67       90  |   -0.80 2487 |   -0.87 2580 |  -16.00 2906 |  ETSU
2748  Kam Martin                =  -1.67      332  |   -0.61 2308 |   -1.07 2754 |   -8.03 2343 |  Denver
2749  Chris Tshibola            =  -1.68      221  |   -1.58 3024 |   -0.09 1759 |   -4.90 2059 |  Lehigh
2750  Cameron McNamee           =  -1.68      206  |   +0.65 1011 |   -2.32 3210 |   -6.80 2228 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  All Wright                =  -1.68      339  |   -0.73 2418 |   -0.95 2659 |   -2.52 1837 |  LMU (CA)
2752  Antoine Shannon           =  -1.68      130  |   -1.33 2881 |   -0.35 2048 |  -15.33 2878 |  Grambling
2753  Duor Duor                 =  -1.68      202  |   -0.75 2433 |   -0.93 2648 |  -17.44 2971 |  N.C. Central
2754  Yesan Warren              =  -1.68      118  |   -1.13 2753 |   -0.55 2268 |  -15.20 2873 |  Southern Ind.
2755  Jah'Likai King            =  -1.68      294  |   +0.47 1199 |   -2.15 3189 |   -8.37 2368 |  Little Rock
2756  Seth Brown                =  -1.69      236  |   -1.33 2882 |   -0.36 2061 |  -14.50 2839 |  Gardner-Webb
2757  Jaden Schutt              =  -1.69      350  |   -1.19 2790 |   -0.50 2217 |   -5.93 2163 |  Kansas St.
2758  Tyrese Lacey              =  -1.69      179  |   -0.47 2163 |   -1.23 2847 |  -11.53 2634 |  Little Rock
2759  Ayomi Odetoyinbo          =  -1.69       93  |   -1.81 3099 |   +0.12 1506 |  -18.21 2997 |  Colgate
2760  Ty Tabales                =  -1.70      203  |   -0.62 2318 |   -1.08 2763 |  -12.25 2690 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Collin Tanner             =  -1.70      108  |   -1.25 2830 |   -0.44 2153 |   -8.14 2348 |  Richmond
2762  Gustav Knudsen            =  -1.70      307  |   -1.52 2989 |   -0.18 1863 |   -0.52 1631 |  San Francisco
2763  Alfredo Addesa            =  -1.70       86  |   -0.73 2419 |   -0.97 2675 |  -15.07 2867 |  Lehigh
2764  Chris Lockett Jr.         =  -1.71      353  |   -0.42 2114 |   -1.28 2881 |   -6.59 2213 |  Jacksonville St.
2765  Elijah Kelly              =  -1.71      191  |   -1.64 3051 |   -0.07 1725 |   -7.46 2292 |  Longwood
2766  Christian Matos           =  -1.71      125  |   -0.35 2040 |   -1.36 2931 |   -8.11 2347 |  Chattanooga
2767  Cal Furnish               =  -1.71      236  |   -0.76 2449 |   -0.95 2656 |   -9.09 2430 |  Oral Roberts
2768  Cayden Ward               =  -1.71      154  |   -0.64 2339 |   -1.07 2760 |  -16.89 2950 |  Cal Poly
2769  Hugo Tidare               =  -1.71      231  |   -0.41 2101 |   -1.30 2886 |  -12.53 2713 |  Lipscomb
2770  Martins Kilups            =  -1.71      123  |   -0.23 1923 |   -1.48 3000 |  -15.70 2896 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Robert Cowherd            =  -1.72      196  |   -0.23 1920 |   -1.49 3003 |  -20.79 3076 |  ULM
2772  Mason Abittan             =  -1.73      274  |   -0.28 1974 |   -1.44 2981 |  -12.20 2683 |  Weber St.
2773  Thomas Zorbas             =  -1.73      106  |   -0.79 2473 |   -0.94 2650 |  -16.00 2907 |  Oral Roberts
2774  Ethan Connery             =  -1.73      203  |   +0.11 1569 |   -1.83 3127 |  -12.30 2697 |  William & Mary
2775  Meechie White             =  -1.73      146  |   -0.83 2506 |   -0.89 2607 |   -8.51 2377 |  Indiana St.
2776  Jon Mani                  =  -1.73      240  |   -1.59 3029 |   -0.14 1812 |  -11.91 2666 |  UNC Greensboro
2777  Campbell Blogg            =  -1.73       96  |   -2.32 3204 |   +0.59  966 |  -20.68 3074 |  Northern Colo.
2778  KyeRon Lindsay-Martin     =  -1.73      126  |   +0.15 1528 |   -1.89 3147 |  -10.65 2568 |  UAB
2779  Keon Mitchell             =  -1.73      145  |   -1.26 2837 |   -0.47 2186 |  -21.82 3100 |  Norfolk St.
2780  Casey Jones               =  -1.74      130  |   -1.15 2771 |   -0.58 2298 |  -11.60 2639 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Tom Beattie               =  -1.74      183  |   -0.07 1758 |   -1.66 3080 |   -9.78 2497 |  UC San Diego
2782  Sublime Gbiegba           =  -1.74      181  |   -0.30 1992 |   -1.44 2977 |  -11.64 2643 |  Vermont
2783  Jordan Blair              =  -1.74      112  |   -1.59 3030 |   -0.15 1822 |  -16.15 2918 |  Missouri St.
2784  Niko Bundalo              =  -1.74      170  |   -1.08 2721 |   -0.66 2374 |  -11.83 2660 |  UT Arlington
2785  D'Andre Harrison          =  -1.75      207  |   -1.12 2748 |   -0.63 2343 |  -15.09 2870 |  Loyola Maryland
2786  David Castillo            =  -1.75      264  |   -0.40 2092 |   -1.34 2915 |   -0.47 1624 |  Santa Clara
2787  Symon Ghai                =  -1.75       86  |   -1.18 2787 |   -0.57 2283 |  -17.37 2967 |  Northwestern
2788  Jalen Calloway            =  -1.75      251  |   -0.47 2166 |   -1.28 2880 |  -16.44 2934 |  Eastern Ill.
2789  Halon Rawlins             =  -1.75      240  |   -1.30 2862 |   -0.46 2166 |   -3.00 1872 |  Fairfield
2790  Je'kel Cotton             =  -1.75      111  |   +0.13 1552 |   -1.88 3142 |  -20.80 3077 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Assane Mbaye              =  -1.75      138  |   -1.68 3063 |   -0.08 1731 |  -23.78 3141 |  Florida A&M
2792  Josh Ibukunoluwa          =  -1.75      119  |   -2.06 3161 |   +0.30 1295 |  -13.91 2805 |  Bradley
2793  Cade Orness               =  -1.75      139  |   -1.84 3107 |   +0.08 1552 |  -13.53 2779 |  Mount St. Mary's
2794  Ky Pernell                =  -1.76      110  |   -0.07 1753 |   -1.69 3088 |   -0.01 1589 |  Texas St.
2795  Tamaje Izuagbe            =  -1.76      151  |   -0.21 1906 |   -1.55 3030 |   -9.29 2448 |  Purdue Fort Wayne
2796  John Awoke                =  -1.77      156  |   -0.11 1806 |   -1.65 3075 |  -11.27 2623 |  Morgan St.
2797  Luke Jungers              =  -1.77      225  |   -1.16 2777 |   -0.61 2331 |   -5.16 2090 |  Iona
2798  Max Gaspa                 =  -1.77      204  |   -1.44 2943 |   -0.34 2029 |   -8.45 2370 |  Bradley
2799  Bradley Ballinger         =  -1.77       86  |   -0.28 1971 |   -1.50 3005 |  -16.58 2940 |  New Haven
2800  Jalyn Patterson           =  -1.78      309  |   -2.10 3168 |   +0.33 1263 |   -8.80 2402 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Mark Lavrenov             =  -1.78      229  |   -1.66 3055 |   -0.12 1790 |  -11.69 2648 |  New Mexico St.
2802  James Evans Jr.           =  -1.78       96  |   -1.81 3093 |   +0.03 1609 |  -16.11 2914 |  UC Riverside
2803  Dylan Anderson            =  -1.78      100  |   -1.07 2713 |   -0.70 2407 |  -22.41 3118 |  Northern Ariz.
2804  Fontaine Williams, Jr.    =  -1.78      296  |   -1.06 2697 |   -0.72 2431 |  -14.71 2849 |  Southeast Mo. St.
2805  Jaden Zimmerman           =  -1.78      152  |   -0.20 1895 |   -1.58 3049 |   -2.42 1829 |  Grand Canyon
2806  Brady Kennison            =  -1.78       90  |   -0.26 1954 |   -1.52 3017 |  -16.93 2952 |  Idaho
2807  Caleb McAbee              =  -1.78       90  |   -1.26 2836 |   -0.52 2240 |  -17.36 2966 |  Campbell
2808  Connor Dick               =  -1.79       99  |   -1.47 2964 |   -0.32 2018 |  -22.69 3123 |  Montana
2809  Jasteven Walker           =  -1.79      108  |   -1.08 2718 |   -0.71 2418 |  -27.87 3205 |  Alabama St.
2810  Jaxon Olvera              =  -1.79      314  |   -0.68 2375 |   -1.12 2796 |   -7.88 2330 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Tuscan Onuoha             =  -1.80       96  |   -1.58 3019 |   -0.22 1908 |  -27.05 3198 |  Florida A&M
2812  Christian Winborne        =  -1.80      199  |   -0.61 2307 |   -1.19 2828 |  -12.42 2705 |  Nicholls
2813  Eltramon Smith            =  -1.80      385  |   -0.40 2088 |   -1.40 2956 |   -4.49 2015 |  Ga. Southern
2814  Andrej Shoshkikj          =  -1.80      192  |   -0.43 2122 |   -1.37 2935 |   +1.43 1441 |  South Fla.
2815  Saxby Sunderland          =  -1.81      227  |   -0.77 2458 |   -1.03 2733 |  -23.81 3142 |  Alcorn
2816  Clarence Payia            =  -1.81      106  |   -0.83 2508 |   -0.98 2683 |  -16.25 2924 |  Green Bay
2817  Gavin Griffiths           =  -1.81      290  |   -0.14 1837 |   -1.67 3083 |   -6.09 2175 |  Temple
2818  Ben Eisendrath            =  -1.82      260  |   -1.14 2759 |   -0.68 2384 |  -11.52 2633 |  Harvard
2819  Gianni Cobb               =  -1.82      249  |   -1.82 3100 |   +0.00 1638 |   -9.80 2500 |  SIUE
2820  Aleksa Ristic             =  -1.82      162  |   -0.51 2210 |   -1.30 2889 |   -9.53 2471 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Jon Carroll               =  -1.82      268  |   -0.95 2604 |   -0.86 2567 |   -3.24 1897 |  Drake
2822  Xavier Spencer            =  -1.82      267  |   -1.56 3014 |   -0.25 1939 |  -10.66 2571 |  Lindenwood
2823  Greg Grays Jr.            =  -1.82      120  |   -0.86 2532 |   -0.96 2667 |  -21.15 3084 |  Detroit Mercy
2824  Akira Jacobs              =  -1.82      217  |   -0.48 2185 |   -1.34 2911 |   -1.75 1751 |  Fordham
2825  Andrew Crawford           =  -1.82      239  |   -1.23 2814 |   -0.59 2313 |  -13.56 2780 |  Northern Colo.
2826  JaJuan Nicholls           =  -1.82      203  |   -1.43 2934 |   -0.40 2103 |  -15.40 2883 |  Southern Utah
2827  Atuka Bakhtadze           =  -1.83      195  |   -0.50 2202 |   -1.33 2903 |   -5.61 2130 |  Kansas City
2828  D'Aundre Samuels          =  -1.84      189  |   -0.49 2190 |   -1.35 2919 |   -5.12 2079 |  Houston Christian
2829  Alex Chaikin              =  -1.84      153  |   +0.87  811 |   -2.71 3240 |  -12.68 2726 |  UC San Diego
2830  Isaac Palmer              =  -1.84       82  |   -0.94 2594 |   -0.90 2611 |  -25.22 3171 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Malek Archie              =  -1.84      107  |   -0.89 2556 |   -0.95 2663 |  -23.12 3126 |  Lindenwood
2832  Marcus Hall               =  -1.85      350  |   -0.07 1759 |   -1.77 3109 |   -7.35 2282 |  Green Bay
2833  Rajan Roberts             =  -1.85      138  |   -0.57 2272 |   -1.28 2876 |   -4.13 1974 |  Valparaiso
2834  Stephen Olowoniyi         =  -1.85       82  |   -1.08 2717 |   -0.77 2484 |   -5.45 2115 |  Duquesne
2835  Justas Stonkus            =  -1.85      279  |   -0.56 2261 |   -1.30 2885 |   -7.32 2278 |  California Baptist
2836  Tameron Ferguson          =  -1.86      343  |   -0.10 1790 |   -1.76 3106 |   +1.35 1453 |  Arkansas St.
2837  Haki Muhammad II          =  -1.86       91  |   -0.55 2257 |   -1.30 2890 |  -26.94 3197 |  Southeastern La.
2838  Lewis Walker              =  -1.86      142  |   +0.18 1505 |   -2.04 3172 |   -3.19 1892 |  UCF
2839  Cole Edelen               =  -1.87      140  |   -1.85 3111 |   -0.02 1662 |   -4.58 2028 |  Fairfield
2840  KJ Greene                 =  -1.87      371  |   -0.37 2065 |   -1.50 3004 |   -2.10 1791 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Ollie Engen               =  -1.88      432  |   -1.28 2849 |   -0.59 2311 |   -7.87 2329 |  UAlbany
2842  Ace Flagg                 =  -1.88      339  |   -1.53 3000 |   -0.35 2042 |  -10.50 2559 |  Maine
2843  Xavier Abreu              =  -1.88      213  |   -0.34 2028 |   -1.54 3026 |   -6.25 2185 |  Col. of Charleston
2844  AJ Dixon                  =  -1.88       98  |   -0.79 2476 |   -1.09 2771 |  -13.48 2773 |  Utah Valley
2845  Darrae Goodwin            =  -1.88      314  |   -1.36 2892 |   -0.52 2239 |  -16.45 2935 |  UIW
2846  Jacob Wassler             =  -1.88      245  |   -0.10 1800 |   -1.78 3110 |  -11.77 2656 |  Bellarmine
2847  Ezenwa Nwakamma           =  -1.88      168  |   -0.50 2201 |   -1.38 2940 |  -14.98 2861 |  LSU New Orleans
2848  Caleb Crawford            =  -1.88      191  |   -0.46 2153 |   -1.42 2962 |  -11.74 2655 |  Maine
2849  Jahni Summers             =  -1.89      312  |   -0.78 2466 |   -1.11 2789 |   -5.75 2146 |  South Dakota
2850  Josh Smith                =  -1.89      128  |   -0.77 2462 |   -1.11 2793 |   -4.46 2013 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Wyatt Nausadis            =  -1.89      235  |   -1.34 2885 |   -0.55 2266 |   -7.67 2316 |  American
2852  Julius Gizzi              =  -1.89      161  |   -0.25 1939 |   -1.64 3067 |  -15.78 2899 |  Bellarmine
2853  Aaron Bliss               =  -1.90      108  |   -0.55 2254 |   -1.35 2920 |  -20.56 3070 |  Utah Tech
2854  Stephaun Walker           =  -1.90      240  |   -1.15 2763 |   -0.76 2465 |   -9.88 2510 |  Alabama A&M
2855  Dan Civello               =  -1.90      126  |   -0.37 2063 |   -1.53 3024 |  -12.22 2686 |  Dartmouth
2856  Jayden Joseph             =  -1.91      154  |   -1.44 2945 |   -0.47 2179 |  -21.61 3096 |  Florida A&M
2857  Quaran McPherson          =  -1.92      183  |   -1.19 2791 |   -0.73 2435 |  -18.87 3019 |  ULM
2858  Kingston McKoy            =  -1.92      242  |   -1.43 2940 |   -0.49 2201 |   -9.60 2477 |  Colgate
2859  Adam Tokpah               =  -1.92      166  |   -2.34 3206 |   +0.41 1151 |  -26.40 3191 |  Alcorn
2860  Kaden Brown               =  -1.92      248  |   -2.30 3202 |   +0.38 1197 |  -11.64 2644 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Trey Brown                =  -1.92      271  |   -1.81 3094 |   -0.12 1786 |  -18.14 2993 |  N.C. Central
2862  Magnus Entenmann          =  -1.92      229  |   -0.45 2147 |   -1.47 2994 |  -24.57 3157 |  Stetson
2863  Rayzhon Bergersen         =  -1.93      151  |   -1.43 2937 |   -0.50 2211 |   -0.84 1656 |  Boise St.
2864  Iker Garmendia            =  -1.93      139  |   -1.84 3108 |   -0.09 1748 |  -14.97 2860 |  Elon
2865  Raphel Laurent            =  -1.94      253  |   -0.98 2630 |   -0.96 2665 |   -9.44 2466 |  Central Conn. St.
2866  Luke Soden                =  -1.94      273  |   +0.02 1665 |   -1.97 3163 |  -13.84 2796 |  Bucknell
2867  Ryan Pettis               =  -1.95      151  |   -1.74 3077 |   -0.20 1889 |  -24.54 3155 |  Wagner
2868  David Burnett             =  -1.95      302  |   -1.03 2677 |   -0.92 2626 |  -11.34 2626 |  Navy
2869  Eddie Placer              =  -1.95      219  |   -0.47 2164 |   -1.49 3001 |  -10.98 2605 |  North Florida
2870  Kevin McCarthy            =  -1.95      186  |   -0.17 1863 |   -1.79 3114 |  -14.37 2830 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Jeremy Nyakundi           =  -1.95      104  |   -1.53 2997 |   -0.42 2127 |  -35.10 3239 |  Ark.-Pine Bluff
2872  Elijah Crispin            =  -1.95      122  |   -2.13 3173 |   +0.17 1451 |  -20.58 3072 |  Bryant
2873  Dywane Chess              =  -1.96      263  |   -0.97 2618 |   -0.99 2698 |   -6.85 2234 |  Marist
2874  Phillip Tillman           =  -1.96      335  |   -1.49 2972 |   -0.47 2184 |  -19.22 3027 |  ULM
2875  Trey Simpson              =  -1.96      134  |   -1.58 3026 |   -0.37 2078 |   -9.82 2504 |  Kennesaw St.
2876  Hunter Adam               =  -1.96      354  |   -0.52 2221 |   -1.44 2971 |   -7.69 2318 |  Portland
2877  Jael Martin               =  -1.96      215  |   -0.96 2614 |   -1.00 2703 |   -8.63 2390 |  CSUN
2878  DaJohn Craig              =  -1.96      126  |   -1.26 2831 |   -0.71 2411 |  -15.38 2882 |  Coastal Carolina
2879  Jamias Ferere             =  -1.97      169  |   +0.67  989 |   -2.64 3237 |  -17.33 2964 |  Gardner-Webb
2880  Will Shortt               =  -1.98      160  |   -1.01 2655 |   -0.97 2670 |  -14.23 2821 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Max Ortega                =  -1.98      101  |   -1.63 3044 |   -0.35 2053 |  -21.77 3099 |  Loyola Maryland
2882  Riley Fox                 =  -1.98      325  |   -1.47 2965 |   -0.51 2223 |   -9.21 2435 |  Yale
2883  Abdullah Amzil            =  -1.99      150  |   -1.53 3001 |   -0.46 2171 |  -17.65 2977 |  Loyola Maryland
2884  Andrew Nagy               =  -2.00      257  |   -0.14 1835 |   -1.86 3133 |  -13.13 2760 |  North Dakota St.
2885  Mason Porter-Brown        =  -2.01      165  |   -1.33 2877 |   -0.68 2388 |   -8.01 2341 |  Fla. Atlantic
2886  Miles Webb                =  -2.01      251  |   -0.62 2323 |   -1.39 2943 |  -10.40 2550 |  USC Upstate
2887  Damone King               =  -2.01      217  |   -0.42 2103 |   -1.59 3053 |  -12.10 2678 |  Eastern Ky.
2888  Yoro Diallo               =  -2.01       84  |   -1.58 3016 |   -0.44 2142 |  -10.48 2556 |  Notre Dame
2889  Anthony Igiede            =  -2.02      349  |   -0.09 1776 |   -1.93 3159 |   -8.59 2386 |  Southern Miss.
2890  Rocco Lamuno              =  -2.02      322  |   -1.24 2823 |   -0.77 2486 |  -13.71 2788 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Daniel Michelini-Jackson  =  -2.02      250  |   -0.76 2441 |   -1.26 2870 |  -11.38 2629 |  A&M-Corpus Christi
2892  KJ Tenner                 =  -2.02      344  |   -0.53 2235 |   -1.49 3002 |   -7.33 2279 |  UTSA
2893  Veniamin Abosi            =  -2.03      163  |   -2.40 3209 |   +0.37 1204 |   -4.43 2011 |  UC Davis
2894  Jeromy Davis              =  -2.03      233  |   -0.69 2389 |   -1.34 2909 |   -7.67 2317 |  Ga. Southern
2895  Nasir Washington          =  -2.04       90  |   -1.17 2780 |   -0.87 2570 |  -30.25 3218 |  Rider
2896  Qadir Martin              =  -2.04      168  |   -0.68 2377 |   -1.36 2926 |   -8.31 2364 |  Fairfield
2897  Maleek Arington           =  -2.05      163  |   -0.97 2624 |   -1.07 2759 |   +0.06 1576 |  Seattle U
2898  Jamie Phillips Jr.        =  -2.05      280  |   +0.37 1295 |   -2.42 3226 |  -14.98 2862 |  Jacksonville
2899  Angel Montas Jr.          =  -2.05      273  |   -0.62 2315 |   -1.43 2968 |   -8.97 2422 |  Toledo
2900  Marquintez Dixon          =  -2.05      131  |   -1.40 2919 |   -0.65 2367 |  -25.93 3182 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Xinyi Li                  =  -2.05      108  |   -0.98 2626 |   -1.08 2764 |  -23.99 3146 |  LIU
2902  Adam Boyd                 =  -2.05      213  |   -1.34 2884 |   -0.72 2420 |   -6.42 2205 |  Louisiana Tech
2903  Hunter Caldwell           =  -2.05      216  |   -0.58 2276 |   -1.48 2997 |  -14.09 2814 |  Northern Colo.
2904  Roman Miller              =  -2.06       97  |   -0.98 2634 |   -1.07 2761 |  -31.11 3221 |  Stetson
2905  Cam Estevez               =  -2.06      237  |   -1.94 3144 |   -0.11 1779 |  -23.51 3137 |  Wagner
2906  Keith Richard             =  -2.06      260  |   -1.46 2961 |   -0.60 2323 |   -9.68 2484 |  Morgan St.
2907  Maxime Carrio             =  -2.06       91  |   -1.30 2864 |   -0.77 2478 |  -21.44 3089 |  East Texas A&M
2908  Dyllan Thompson           =  -2.07      137  |   +0.08 1605 |   -2.14 3188 |  -18.43 3004 |  Weber St.
2909  Caleb Middleton           =  -2.07      146  |   -0.16 1849 |   -1.91 3153 |  -15.25 2876 |  Coastal Carolina
2910  Emil Skytta               =  -2.08      142  |   -1.78 3086 |   -0.30 1996 |  -12.97 2745 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Joel Cwik                 =  -2.08      179  |   -1.32 2874 |   -0.76 2469 |  -20.91 3079 |  Winthrop
2912  Kaleb Myers               =  -2.08       96  |   -1.59 3031 |   -0.49 2206 |  -21.15 3085 |  New Hampshire
2913  Cham Okey                 =  -2.09      238  |   -0.68 2376 |   -1.41 2957 |  -13.70 2787 |  LSU New Orleans
2914  Sean Blake                =  -2.09      251  |   -2.09 3166 |   +0.00 1636 |  -10.97 2600 |  Ball St.
2915  Ta'Zir Smith              =  -2.09      276  |   -1.88 3123 |   -0.20 1894 |  -13.07 2754 |  Robert Morris
2916  Trey Perry                =  -2.09      287  |   -1.67 3061 |   -0.42 2123 |  -10.31 2544 |  Coastal Carolina
2917  Emmett Marquardt          =  -2.10      283  |   -1.51 2983 |   -0.59 2302 |  -14.05 2811 |  Eastern Wash.
2918  Jordan Wright             =  -2.10      101  |   -1.91 3132 |   -0.19 1874 |  -12.62 2719 |  Eastern Mich.
2919  Jaylen Cross              =  -2.11      266  |   -1.05 2691 |   -1.06 2747 |   -9.59 2476 |  Coastal Carolina
2920  Zavier Fitch              =  -2.11      167  |   -0.89 2551 |   -1.22 2844 |  -15.51 2886 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Sean Morgan               =  -2.11      137  |   -0.63 2331 |   -1.48 2998 |  -29.10 3209 |  Stetson
2922  Miles Rose                =  -2.12      161  |   +0.49 1171 |   -2.61 3235 |  -11.07 2613 |  UAlbany
2923  Ja'Corey Robinson         =  -2.12      213  |   -1.97 3149 |   -0.15 1817 |  -13.52 2777 |  Radford
2924  Andrej Acimovic           =  -2.12      195  |   -0.88 2545 |   -1.24 2854 |  -12.68 2725 |  Missouri St.
2925  Darren Williams           =  -2.13      241  |   -1.56 3010 |   -0.57 2285 |   -8.91 2417 |  FGCU
2926  Fazl Oshodi               =  -2.13      162  |   -1.15 2769 |   -0.98 2686 |   -6.63 2215 |  Marshall
2927  Riley Parker              =  -2.13      309  |   -1.41 2924 |   -0.72 2433 |   -9.05 2425 |  Portland
2928  Olavi Suutela             =  -2.13      112  |   -0.59 2300 |   -1.54 3025 |  -15.35 2879 |  UC San Diego
2929  Cristian Sanon            =  -2.13      284  |   -1.10 2731 |   -1.03 2731 |  -16.80 2949 |  N.C. Central
2930  Josh Baldwin              =  -2.13      202  |   -0.70 2392 |   -1.44 2973 |  -14.09 2815 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Gio Sanford               =  -2.14      197  |   -2.04 3158 |   -0.09 1756 |  -17.23 2963 |  Southeastern La.
2932  Cameron Johnson           =  -2.15      276  |   -2.04 3157 |   -0.11 1773 |  -15.81 2900 |  Mercyhurst
2933  Titas Sargiunas           =  -2.15      325  |   -0.76 2443 |   -1.39 2949 |  -11.17 2619 |  Lipscomb
2934  Deandre Jones             =  -2.15      147  |   -1.66 3054 |   -0.49 2205 |  -18.57 3007 |  Cleveland St.
2935  Roderick Williams Jr      =  -2.15      123  |   -0.83 2507 |   -1.32 2898 |  -11.95 2669 |  South Alabama
2936  Alfred Worrell Jr.        =  -2.15      295  |   -1.21 2800 |   -0.94 2654 |  -10.30 2543 |  Morgan St.
2937  Keziah Ekissi             =  -2.16      234  |   -0.95 2596 |   -1.21 2837 |   -7.62 2313 |  CSUN
2938  Jess Esso Essis           =  -2.16      244  |   -1.86 3116 |   -0.29 1986 |  -13.10 2758 |  Cal Poly
2939  Chandler Thomas           =  -2.16       96  |   -0.91 2571 |   -1.24 2856 |  -26.69 3194 |  N.C. Central
2940  Jamyron Keller            =  -2.16      206  |   -1.44 2947 |   -0.72 2423 |  -12.99 2748 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Nathan Amoran             =  -2.16      223  |   -1.76 3081 |   -0.41 2111 |  -14.89 2855 |  Idaho St.
2942  Dylan Veillette           =  -2.16      110  |   -1.00 2645 |   -1.16 2814 |  -19.55 3040 |  Merrimack
2943  Chris Arias               =  -2.16      251  |   -0.43 2129 |   -1.73 3101 |  -10.18 2527 |  Wofford
2944  Julien Smith              =  -2.16      100  |   -2.98 3244 |   +0.82  742 |  -18.92 3020 |  Mount St. Mary's
2945  Jalen StClair             =  -2.17      131  |   -1.69 3067 |   -0.48 2192 |  -10.70 2575 |  Delaware St.
2946  Austin Ball               =  -2.18      190  |   -1.25 2827 |   -0.92 2641 |  -13.90 2803 |  Eastern Ky.
2947  Ahmad Torrence            =  -2.18      114  |   -1.69 3069 |   -0.49 2200 |  -23.24 3130 |  Norfolk St.
2948  Nick Richart              =  -2.18      137  |   -0.84 2510 |   -1.34 2917 |  -12.23 2688 |  California Baptist
2949  Jaylen Wharton            =  -2.18      127  |   -1.01 2652 |   -1.17 2817 |  -30.08 3216 |  Prairie View
2950  Dom Clay                  =  -2.18      177  |   -2.23 3191 |   +0.05 1594 |  -14.44 2837 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Semaj Carter              =  -2.18      103  |   -1.37 2897 |   -0.82 2520 |  -24.86 3161 |  Montana
2952  Will Gerdes               =  -2.19      124  |   -1.06 2706 |   -1.13 2800 |  -18.67 3011 |  UNI
2953  Trevor Hennig             =  -2.19      212  |   -1.30 2861 |   -0.90 2612 |   -6.80 2229 |  ETSU
2954  Christian Thompson        =  -2.19      100  |   -1.71 3072 |   -0.48 2196 |  -19.24 3030 |  Missouri St.
2955  Isaiah Coleman            =  -2.20      189  |   +0.05 1630 |   -2.25 3201 |  -10.57 2561 |  UTSA
2956  Ty Bevins                 =  -2.20      303  |   -0.30 1990 |   -1.90 3151 |  -17.70 2979 |  Rider
2957  Kyrell Shaw               =  -2.21      106  |   -0.90 2564 |   -1.31 2891 |  -22.40 3117 |  Morehead St.
2958  Christian Jones           =  -2.21      370  |   -0.82 2500 |   -1.39 2942 |   -4.54 2022 |  UMass Lowell
2959  Damien King               =  -2.21      189  |   -1.50 2978 |   -0.71 2417 |  -17.73 2983 |  Le Moyne
2960  Mike Williams             =  -2.21      280  |   -2.19 3185 |   -0.02 1671 |  -23.47 3133 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Kam Wylie                 =  -2.22      144  |   -1.27 2842 |   -0.95 2661 |  -23.22 3129 |  Rider
2962  Dionte Neal               =  -2.22      270  |   -0.65 2349 |   -1.57 3045 |  -11.99 2672 |  UNC Greensboro
2963  Myles Parker              =  -2.22      152  |   -2.08 3165 |   -0.14 1813 |  -10.75 2579 |  Marist
2964  Tyler Ringgold            =  -2.23      280  |   -0.14 1838 |   -2.09 3182 |   -4.31 2002 |  Tulane
2965  Raysean Johnson           =  -2.23      142  |   -1.54 3005 |   -0.69 2403 |  -18.64 3010 |  FDU
2966  Latif Diouf               =  -2.24      207  |   -0.53 2229 |   -1.71 3098 |   -8.22 2357 |  Kent St.
2967  Brock Scholl              =  -2.24       97  |   -1.39 2914 |   -0.85 2550 |  -25.51 3175 |  Omaha
2968  Josiah Dunham             =  -2.24      177  |   -1.37 2896 |   -0.87 2576 |  -16.70 2946 |  Southern Ind.
2969  Tanner Cuff               =  -2.25      176  |   -1.20 2792 |   -1.06 2746 |   -4.99 2069 |  Hawaii
2970  Jaden Smith               =  -2.26      145  |   -1.90 3126 |   -0.36 2059 |  -17.11 2958 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Aris Rodriguez            =  -2.26      197  |   -1.36 2895 |   -0.90 2610 |  -14.94 2858 |  Utah Tech
2972  Isaiah Griffin            =  -2.26      287  |   -1.08 2720 |   -1.18 2820 |  -23.00 3125 |  UMES
2973  Brett Wright              =  -2.26      191  |   -0.41 2097 |   -1.85 3131 |  -13.04 2752 |  Long Beach St.
2974  Jalen Carruth             =  -2.26      105  |   -0.14 1826 |   -2.13 3187 |  -19.23 3028 |  Alabama A&M
2975  Rocco Awad                =  -2.27      230  |   -2.68 3229 |   +0.41 1154 |  -17.01 2955 |  NJIT
2976  Alex Montes               =  -2.27      135  |   -0.99 2641 |   -1.28 2875 |  -24.86 3162 |  Florida A&M
2977  Davis Bynum               =  -2.27      149  |   -1.68 3064 |   -0.59 2304 |  -26.27 3188 |  Prairie View
2978  Brady Loughlin            =  -2.27      292  |   -1.43 2935 |   -0.84 2545 |   -6.44 2207 |  Brown
2979  Kevin Stubblefield Jr     =  -2.27      204  |   -2.11 3171 |   -0.16 1833 |  -12.57 2715 |  Missouri St.
2980  Anthony Breland           =  -2.27      184  |   -1.01 2653 |   -1.26 2868 |  -18.32 2999 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Jacob Daniels             =  -2.27      283  |   -0.55 2260 |   -1.72 3099 |   -9.38 2458 |  Wofford
2982  Sebastien Emenalo         =  -2.28      185  |   -1.41 2922 |   -0.87 2575 |  -17.52 2974 |  Loyola Maryland
2983  Jack Sullivan             =  -2.28      259  |   -1.03 2676 |   -1.25 2860 |  -11.68 2647 |  Yale
2984  Jakai Sanders             =  -2.28      209  |   -1.61 3040 |   -0.67 2380 |  -18.56 3006 |  Monmouth
2985  Darius Lopes              =  -2.28      310  |   -1.85 3109 |   -0.44 2145 |  -11.23 2620 |  Maine
2986  Jayden Moore              =  -2.29      194  |   -1.89 3125 |   -0.39 2097 |  -10.73 2578 |  North Dakota
2987  Nassim Mashhour           =  -2.29      380  |   -0.11 1802 |   -2.18 3191 |  -19.99 3055 |  Oakland
2988  Marsai Mason              =  -2.29      211  |   -2.48 3217 |   +0.19 1431 |  -13.81 2795 |  Lindenwood
2989  Camden Thompson           =  -2.29      213  |   -0.75 2434 |   -1.54 3028 |  -22.57 3120 |  Oakland
2990  Seth Hubbard              =  -2.29      295  |   -0.93 2586 |   -1.36 2927 |  -13.43 2771 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Ken Walker                =  -2.30      129  |   -0.86 2529 |   -1.44 2970 |  -16.99 2954 |  Saint Peter's
2992  Sayed Sayed               =  -2.31      142  |   -2.65 3225 |   +0.34 1237 |  -24.56 3156 |  Texas Southern
2993  Jonas Zilinskas           =  -2.31      137  |   -0.95 2599 |   -1.36 2930 |  -13.88 2799 |  California Baptist
2994  Kelcy Phipps              =  -2.31      239  |   -1.18 2786 |   -1.13 2803 |  -12.15 2679 |  UNC Asheville
2995  Baasil Saunders           =  -2.32      239  |   -2.17 3180 |   -0.15 1825 |  -19.95 3053 |  Coppin St.
2996  Jalen Griffith            =  -2.32      161  |   -1.50 2979 |   -0.82 2523 |  -19.71 3044 |  Eastern Wash.
2997  Favour Aire               =  -2.33      108  |   -1.66 3056 |   -0.67 2381 |  -30.72 3220 |  Coppin St.
2998  Petar Ivancic             =  -2.35      118  |   -1.73 3076 |   -0.61 2335 |  -10.13 2522 |  CSU Bakersfield
2999  De'Undrae Perteete        =  -2.35      159  |   -1.53 2999 |   -0.82 2521 |  -14.58 2844 |  UC Riverside
3000  Marko Markovic            =  -2.35       95  |   -1.92 3136 |   -0.43 2136 |  -25.62 3179 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Dante Kearse              =  -2.36      209  |   -0.29 1987 |   -2.07 3179 |  -15.53 2887 |  Queens (NC)
3002  Jaxson Whitaker           =  -2.36      294  |   +0.04 1643 |   -2.41 3223 |  -12.18 2680 |  Central Mich.
3003  Augustine Ekwe            =  -2.36      334  |   -1.64 3049 |   -0.73 2442 |  -13.93 2808 |  Weber St.
3004  Daniel Johnson            =  -2.36      230  |   -1.01 2654 |   -1.35 2923 |  -19.87 3049 |  Bethune-Cookman
3005  Kameron Tinsley           =  -2.37      289  |   -0.70 2391 |   -1.67 3084 |   -5.90 2160 |  IU Indy
3006  Christian Valarezo        =  -2.37      149  |   -0.56 2262 |   -1.81 3122 |  -16.14 2917 |  West Florida
3007  Thomas Duchamp            =  -2.37      206  |   -1.73 3074 |   -0.64 2357 |  -16.19 2920 |  East Texas A&M
3008  Jozohn Price              =  -2.39      109  |   -0.87 2536 |   -1.52 3015 |  -27.77 3204 |  N.C. Central
3009  Tybo Bailey               =  -2.39      197  |   -1.27 2844 |   -1.11 2795 |  -16.70 2947 |  Southeastern La.
3010  Coen Collier              =  -2.39      165  |   -2.17 3182 |   -0.22 1912 |  -13.84 2797 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Luke Kearney              =  -2.39      146  |   -0.45 2141 |   -1.94 3160 |  -16.65 2942 |  Portland St.
3012  Kyle Morgan               =  -2.40      224  |   -0.87 2537 |   -1.53 3021 |  -15.99 2905 |  Winthrop
3013  Alan Gballou              =  -2.40       88  |   -1.56 3009 |   -0.85 2549 |  -25.30 3172 |  Eastern Wash.
3014  JJ Starling               =  -2.41      248  |   -1.49 2973 |   -0.92 2631 |   -8.86 2407 |  Buffalo
3015  Jinwoo Kim                =  -2.41      334  |   -0.91 2572 |   -1.50 3009 |  -11.69 2649 |  Navy
3016  Tre Norman                =  -2.42      295  |   -0.63 2332 |   -1.78 3113 |  -17.98 2988 |  Milwaukee
3017  Shay Stephens             =  -2.42      254  |   -0.98 2635 |   -1.44 2974 |  -15.37 2881 |  Western Ill.
3018  Papa Kounta               =  -2.43       87  |   -0.99 2637 |   -1.44 2976 |  -22.49 3119 |  UAlbany
3019  Jamai Felt                =  -2.43      124  |   -1.44 2946 |   -0.98 2690 |  -17.73 2984 |  Little Rock
3020  John Roland               =  -2.43      106  |   -0.98 2627 |   -1.45 2985 |  -23.14 3127 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Sean Van Dorn Jr.         =  -2.43      105  |   -0.19 1889 |   -2.24 3200 |  -35.79 3242 |  Southern U.
3022  Elijah Mitchell           =  -2.43      254  |   -1.53 2998 |   -0.90 2615 |  -23.48 3134 |  Prairie View
3023  Royal Blue Smith          =  -2.43      122  |   -0.63 2325 |   -1.81 3121 |  -10.45 2553 |  Arkansas St.
3024  Spence Sims               =  -2.43      358  |   +0.05 1638 |   -2.48 3231 |  -12.20 2684 |  Winthrop
3025  Quron Elliott             =  -2.45      249  |   -0.10 1792 |   -2.35 3215 |   -9.89 2512 |  Manhattan
3026  Chol Machot               =  -2.46      125  |   -1.63 3048 |   -0.82 2530 |   -6.78 2226 |  Georgetown
3027  Jaiden Feroah             =  -2.46      323  |   -1.67 3057 |   -0.79 2498 |  -16.18 2919 |  Southern Utah
3028  John St. Germain III      =  -2.46      131  |   -2.27 3197 |   -0.19 1870 |  -20.53 3068 |  Holy Cross
3029  Justin Jones              =  -2.46      231  |   -2.30 3201 |   -0.16 1836 |  -20.06 3060 |  Norfolk St.
3030  Deven Bates               =  -2.46       93  |   -1.18 2783 |   -1.28 2878 |  -18.93 3022 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Zine Eddine Bedri         =  -2.46      148  |   -0.58 2284 |   -1.88 3144 |   -7.03 2249 |  San Jose St.
3032  Miles Newton              =  -2.47       86  |   -1.60 3034 |   -0.87 2571 |  -17.09 2957 |  Northeastern
3033  Justyn Fernandez          =  -2.47      243  |   -1.50 2980 |   -0.97 2669 |   -5.59 2126 |  UAB
3034  Tyler Jones               =  -2.47      378  |   -2.28 3199 |   -0.19 1869 |   -9.63 2478 |  UAlbany
3035  B.J. Davis-Ray            =  -2.48      343  |   -1.68 3065 |   -0.80 2503 |   -8.31 2363 |  Northern Ky.
3036  Jaylin Payne              =  -2.48      104  |   -1.59 3028 |   -0.89 2605 |  -14.15 2817 |  FIU
3037  Josiah Coleman            =  -2.48      290  |   -3.61 3254 |   +1.13  504 |   -9.81 2502 |  New Hampshire
3038  Ayden Carter              =  -2.48      224  |   -0.37 2068 |   -2.11 3186 |  -18.81 3015 |  Detroit Mercy
3039  U-Mier Graham             =  -2.48      317  |   -1.61 3039 |   -0.87 2577 |  -11.62 2640 |  UAlbany
3040  Nick Jones                =  -2.49      217  |   -0.85 2524 |   -1.64 3063 |  -16.12 2916 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jhace Johnson             =  -2.50      216  |   -1.81 3096 |   -0.69 2394 |  -13.19 2763 |  Central Conn. St.
3042  Tai Hamilton              =  -2.50      108  |   -1.90 3129 |   -0.59 2314 |  -24.24 3151 |  Winthrop
3043  Jake Lemelman             =  -2.50      370  |   -0.91 2569 |   -1.59 3051 |  -15.02 2863 |  Mercyhurst
3044  Elijah Hernandez          =  -2.50      125  |   -1.85 3113 |   -0.65 2365 |  -41.27 3251 |  Ark.-Pine Bluff
3045  Brendan Johnson           =  -2.50      370  |   -1.58 3021 |   -0.92 2637 |  -18.82 3016 |  Coppin St.
3046  Terrence Hampton Jr.      =  -2.51      159  |   -1.53 2996 |   -0.98 2685 |  -27.71 3203 |  Alabama St.
3047  Darius Livingston         =  -2.51      322  |   -2.19 3184 |   -0.31 2015 |  -14.80 2852 |  Robert Morris
3048  Jordan Muller             =  -2.51      314  |   -0.46 2161 |   -2.04 3173 |   -7.72 2321 |  California Baptist
3049  Chase Dawson              =  -2.51      282  |   -0.41 2096 |   -2.10 3183 |  -13.20 2764 |  Morehead St.
3050  Mike Loughnane            =  -2.52      369  |   -0.75 2440 |   -1.76 3107 |   -6.59 2214 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Jackson Seastrunk         =  -2.52      116  |   -0.74 2421 |   -1.78 3112 |  -18.36 3001 |  Bradley
3052  Aaron Powell              =  -2.52      199  |   -2.31 3203 |   -0.21 1899 |  -16.56 2937 |  Weber St.
3053  Pearse McGuinn            =  -2.53      106  |   -0.26 1955 |   -2.27 3203 |  -25.73 3180 |  Stonehill
3054  Manning Shareef           =  -2.53      179  |   -1.07 2707 |   -1.46 2990 |  -17.38 2969 |  Northern Colo.
3055  Rontavious Blackshear     =  -2.53      109  |   -1.50 2981 |   -1.03 2729 |  -21.59 3095 |  Niagara
3056  Cortez Graham-Howard      =  -2.53      122  |   -1.18 2782 |   -1.36 2925 |  -26.58 3193 |  North Ala.
3057  Devon Malcolm             =  -2.53      140  |   -3.28 3249 |   +0.75  803 |  -14.95 2859 |  UC Riverside
3058  Tanner Vogel              =  -2.54      220  |   -0.16 1851 |   -2.38 3219 |  -24.15 3149 |  Eastern Ill.
3059  Ace Valentine             =  -2.54      244  |   -0.94 2591 |   -1.61 3056 |  -16.77 2948 |  Robert Morris
3060  Justin Hinds              =  -2.55      144  |   -0.98 2631 |   -1.57 3043 |  -11.59 2638 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Anton Safin               =  -2.55       97  |   -1.22 2809 |   -1.33 2906 |  -20.63 3073 |  California Baptist
3062  Cam Amboree               =  -2.55      131  |   -0.90 2566 |   -1.65 3069 |  -32.42 3229 |  Southern U.
3063  Keith McKnight            =  -2.55      321  |   -0.69 2382 |   -1.87 3138 |   -9.11 2431 |  Quinnipiac
3064  Jovan Ristic              =  -2.56      278  |   -2.15 3177 |   -0.40 2110 |  -14.37 2831 |  UMBC
3065  Michael Collins           =  -2.56      180  |   -0.66 2359 |   -1.90 3150 |   -7.29 2274 |  Lamar University
3066  Trenton Walters           =  -2.56       94  |   -1.80 3091 |   -0.76 2468 |  -26.77 3196 |  Niagara
3067  Jayden Kelsey             =  -2.56      168  |   -1.32 2870 |   -1.25 2858 |  -12.46 2710 |  Binghamton
3068  Jacoi Hutchinson          =  -2.59      280  |   -1.43 2936 |   -1.16 2812 |  -11.56 2636 |  Troy
3069  JJ Kelly                  =  -2.59      273  |   -1.20 2796 |   -1.39 2944 |  -10.81 2586 |  UTSA
3070  Shelton Henton            =  -2.59      171  |   -1.00 2646 |   -1.59 3052 |  -11.46 2631 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  DeAndre Williams          =  -2.59      376  |   -0.72 2409 |   -1.88 3140 |  -11.82 2659 |  Maine
3072  Jo Van Buggenhout         =  -2.60       92  |   -1.57 3015 |   -1.04 2736 |  -21.62 3097 |  Sacred Heart
3073  Kedrick Osby              =  -2.61      255  |   -1.58 3022 |   -1.03 2724 |  -15.50 2885 |  LSU New Orleans
3074  Ryan Archey               =  -2.61      164  |   -1.22 2808 |   -1.39 2950 |  -22.02 3108 |  N.C. Central
3075  Shaedon Simpson           =  -2.61      104  |   -1.50 2977 |   -1.12 2798 |  -21.90 3103 |  Saint Peter's
3076  Jordan Pennick            =  -2.61      308  |   -1.14 2760 |   -1.47 2995 |  -10.22 2531 |  Navy
3077  Chase Rawlins             =  -2.62      220  |   -1.38 2908 |   -1.24 2855 |   -6.29 2189 |  UC Davis
3078  Makoi Mabor Makoi         =  -2.63      224  |   -1.52 2991 |   -1.11 2786 |  -16.23 2923 |  Mercer
3079  Andrew Austin             =  -2.63       98  |   -1.79 3088 |   -0.84 2547 |  -29.26 3212 |  Eastern Ill.
3080  Kieran Mullen             =  -2.64      149  |   -2.01 3154 |   -0.63 2342 |  -11.02 2609 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Taj Bryant                =  -2.64      231  |   -3.21 3247 |   +0.57  987 |  -24.40 3154 |  Wagner
3082  DJ Davis                  =  -2.64      173  |   -1.13 2757 |   -1.51 3011 |  -27.15 3201 |  Jackson St.
3083  Cornelius Robinson Jr.    =  -2.65      183  |   -1.68 3066 |   -0.97 2674 |  -19.43 3035 |  Hampton
3084  Derrian Ford              =  -2.66      294  |   -0.62 2313 |   -2.04 3171 |   -8.16 2350 |  Temple
3085  Ibrahima Traore           =  -2.66      229  |   -2.27 3196 |   -0.39 2096 |  -11.99 2671 |  Morgan St.
3086  Tayshaun Wells            =  -2.66      194  |   -1.45 2950 |   -1.21 2841 |  -19.24 3029 |  Gardner-Webb
3087  Warren Marshall IV        =  -2.66      261  |   -1.03 2670 |   -1.63 3062 |  -21.51 3091 |  Oakland
3088  Kenneth Chime             =  -2.67      238  |   -0.62 2314 |   -2.05 3176 |  -19.68 3042 |  West Ga.
3089  Guzman Vasilic            =  -2.67      217  |   -0.65 2355 |   -2.02 3169 |  -16.41 2931 |  Cal Poly
3090  Tayeshawn Cunningham-Pemb =  -2.67      247  |   -1.42 2927 |   -1.26 2864 |  -10.40 2549 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Langston Reynolds         =  -2.67      292  |   -1.43 2941 |   -1.24 2853 |  -13.74 2789 |  Northern Colo.
3092  Aaron Hall                =  -2.67       93  |   -2.06 3162 |   -0.61 2334 |  -37.54 3246 |  Southern U.
3093  Alphonzo Billups III      =  -2.70      323  |   -1.18 2784 |   -1.52 3018 |   -6.90 2241 |  Longwood
3094  Gideon Ekukwai            =  -2.71      171  |   -1.04 2680 |   -1.67 3082 |   -9.85 2506 |  Delaware St.
3095  Victor Vanderstraeten     =  -2.72      411  |   -1.47 2962 |   -1.25 2861 |  -14.30 2826 |  NJIT
3096  Trent Edwards             =  -2.72      285  |   -2.77 3234 |   +0.05 1593 |  -11.89 2664 |  Morgan St.
3097  Bobby Gardner             =  -2.73      323  |   -1.76 3080 |   -0.98 2682 |  -23.52 3138 |  UMES
3098  Daniel Ntambwe            =  -2.73      185  |   -1.78 3087 |   -0.95 2657 |  -20.05 3059 |  Eastern Ill.
3099  Geon Hutchins             =  -2.73      180  |   -1.88 3120 |   -0.85 2556 |  -16.47 2936 |  UNI
3100  Dramane Camara            =  -2.73      215  |   -0.99 2640 |   -1.75 3104 |  -20.57 3071 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Tafara Gapare             =  -2.74      298  |   -1.92 3133 |   -0.82 2528 |  -19.49 3038 |  Coppin St.
3102  Antonio Baker Jr.         =  -2.74       96  |   -0.74 2424 |   -2.00 3166 |  -37.45 3245 |  Florida A&M
3103  Chandler Davis            =  -2.75      180  |   -1.87 3118 |   -0.88 2584 |  -25.61 3178 |  Florida A&M
3104  Ewan Steele               =  -2.75      128  |   -2.14 3175 |   -0.61 2332 |  -25.35 3173 |  Stonehill
3105  Ty Francis                =  -2.76      293  |   -2.78 3235 |   +0.02 1618 |  -14.38 2833 |  Le Moyne
3106  Nigel Thomas              =  -2.76      126  |   -1.49 2976 |   -1.27 2872 |  -35.25 3240 |  Alcorn
3107  Devin Dinkins             =  -2.77      124  |   -1.67 3059 |   -1.10 2783 |  -14.50 2840 |  Delaware
3108  Aaron Davis               =  -2.78      177  |   -2.19 3183 |   -0.59 2305 |  -19.20 3026 |  Hampton
3109  Jude Haigh                =  -2.78      142  |   -1.32 2873 |   -1.46 2988 |  -22.61 3122 |  Holy Cross
3110  Tayvion Tangiora          =  -2.79       96  |   -1.61 3035 |   -1.19 2824 |  -26.52 3192 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Elijah Elliott            =  -2.80      218  |   -1.28 2850 |   -1.51 3014 |  -15.17 2872 |  North Florida
3112  Carlos Lopez              =  -2.80       92  |   -0.79 2474 |   -2.01 3167 |  -25.55 3176 |  Hofstra
3113  Eddie Cooke III           =  -2.81      223  |   -3.15 3245 |   +0.34 1234 |  -17.14 2960 |  Robert Morris
3114  Tyrell Bowles             =  -2.81      257  |   -2.42 3213 |   -0.39 2095 |  -16.64 2941 |  LIU
3115  London Maiden             =  -2.81      215  |   -2.22 3189 |   -0.60 2318 |  -20.96 3080 |  Detroit Mercy
3116  Caden Hawkins             =  -2.82       89  |   -0.89 2559 |   -1.93 3158 |  -18.63 3009 |  Southern Ill.
3117  Noah Limol                =  -2.82      117  |   -2.01 3153 |   -0.81 2516 |  -20.04 3058 |  Mount St. Mary's
3118  Jason Kimbrough Jr.       =  -2.82      287  |   -0.59 2294 |   -2.23 3197 |  -21.55 3094 |  Texas Southern
3119  Hussain Williams          =  -2.83      194  |   -1.38 2909 |   -1.44 2982 |  -22.34 3116 |  Coppin St.
3120  Ralph Martino Jr.         =  -2.86      177  |   -1.21 2798 |   -1.65 3073 |  -26.18 3187 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Godswill Erheriene        =  -2.87      296  |   -0.95 2601 |   -1.91 3156 |  -18.81 3014 |  UIW
3122  Jordan Lowery             =  -2.87      173  |   -1.13 2752 |   -1.74 3103 |  -20.76 3075 |  Cleveland St.
3123  Kahlil Singleton          =  -2.87      302  |   -1.37 2900 |   -1.50 3008 |  -14.59 2845 |  LSU New Orleans
3124  JR Bartelus               =  -2.87      180  |   -2.58 3220 |   -0.30 1993 |  -19.37 3033 |  North Florida
3125  Jayden Mott               =  -2.88      153  |   -1.92 3137 |   -0.96 2666 |  -18.85 3018 |  Central Conn. St.
3126  Joshua DeCady             =  -2.91      285  |   -1.25 2829 |   -1.65 3074 |  -12.75 2728 |  Hofstra
3127  Khalil Williams           =  -2.91      271  |   -1.51 2982 |   -1.40 2955 |  -15.23 2875 |  Le Moyne
3128  Mark Butler               =  -2.91      310  |   -1.25 2826 |   -1.66 3079 |  -20.37 3065 |  Rider
3129  Devon Arlington           =  -2.91      227  |   -2.45 3215 |   -0.46 2177 |  -16.21 2922 |  Stonehill
3130  Ethan Blackmon            =  -2.92      110  |   -1.93 3140 |   -0.98 2689 |  -19.26 3031 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Tyler Spratt              =  -2.92      259  |   -1.54 3006 |   -1.38 2936 |  -20.54 3069 |  Detroit Mercy
3132  Khayri Dunn               =  -2.93      193  |   -0.64 2345 |   -2.29 3206 |  -17.13 2959 |  UNC Asheville
3133  Devin Booker              =  -2.93      239  |   -1.23 2817 |   -1.70 3092 |  -12.63 2721 |  La Salle
3134  Keenan Garner             =  -2.94      308  |   -0.57 2271 |   -2.37 3217 |  -12.83 2736 |  Central Mich.
3135  Nate Fouts                =  -2.94      279  |   -1.64 3050 |   -1.30 2888 |  -15.91 2903 |  Canisius
3136  Sadiku Ibine Ayo          =  -2.94      181  |   -1.24 2819 |   -1.70 3094 |  -11.96 2670 |  Iona
3137  Calvin Sirmans            =  -2.96      282  |   -1.30 2863 |   -1.66 3078 |  -29.10 3210 |  Alcorn
3138  Christian Richardson      =  -2.96      159  |   -1.24 2821 |   -1.72 3100 |  -36.19 3244 |  Alcorn
3139  Cole Farrell              =  -2.98      211  |   -1.95 3146 |   -1.02 2722 |  -16.08 2910 |  Niagara
3140  Xavier Istomin-Monroe     =  -2.98      148  |   -0.97 2625 |   -2.01 3168 |  -28.69 3207 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Bahsil Laster             =  -2.99      327  |   -1.61 3038 |   -1.38 2938 |  -18.17 2995 |  Norfolk St.
3142  Jah-Mel Bruce             =  -2.99      185  |   -1.45 2951 |   -1.54 3027 |  -20.32 3064 |  Nicholls
3143  James Dyson-Merwe         =  -2.99       89  |   -1.44 2944 |   -1.55 3036 |  -24.35 3153 |  Evansville
3144  Denver Anglin             =  -3.00      343  |   -0.83 2501 |   -2.17 3190 |   -9.96 2516 |  Merrimack
3145  Jaden Ellis               =  -3.00      132  |   -1.47 2963 |   -1.53 3022 |  -18.68 3012 |  Army West Point
3146  Jayme Mitchell Jr.        =  -3.01      153  |   -2.75 3231 |   -0.26 1947 |  -22.14 3113 |  Hampton
3147  Tymias Williams           =  -3.01      314  |   -1.69 3068 |   -1.32 2901 |  -26.17 3186 |  Mississippi Val.
3148  Drey Carter               =  -3.02      178  |   -0.24 1929 |   -2.79 3244 |  -22.06 3110 |  North Ala.
3149  Kehlin Farooq             =  -3.03      241  |   -0.29 1981 |   -2.74 3241 |  -23.96 3144 |  Texas Southern
3150  Kendall Blue              =  -3.03      184  |   -0.72 2411 |   -2.31 3208 |   -9.08 2428 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Anthony Arrington, Jr.    =  -3.04      263  |   -1.34 2883 |   -1.70 3095 |  -13.10 2757 |  Mount St. Mary's
3152  Kaden Rickard             =  -3.04      141  |   -1.42 2926 |   -1.63 3060 |   -9.86 2507 |  Kennesaw St.
3153  AJ Dent                   =  -3.05      309  |   -2.67 3228 |   -0.38 2094 |  -14.90 2856 |  Nicholls
3154  Matt Anglo                =  -3.08      132  |   -1.01 2659 |   -2.07 3178 |  -34.23 3235 |  Mississippi Val.
3155  Willie Foster             =  -3.09      223  |   -1.63 3047 |   -1.46 2989 |  -16.10 2913 |  Northern Ky.
3156  Jermaine Coleman          =  -3.09      114  |   -1.81 3092 |   -1.28 2879 |  -25.13 3168 |  Youngstown St.
3157  Kobe Edwards              =  -3.09      100  |   -1.40 2916 |   -1.70 3090 |  -21.92 3105 |  Col. of Charleston
3158  Arman Madi                =  -3.09      120  |   -2.22 3188 |   -0.88 2587 |  -24.58 3158 |  Sacramento St.
3159  Teon Tindal               =  -3.12      127  |   -1.15 2772 |   -1.97 3162 |  -20.89 3078 |  South Carolina St.
3160  Justin Page               =  -3.12      167  |   -0.65 2356 |   -2.47 3229 |  -32.14 3228 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Devin Davenport           =  -3.14      133  |   -1.88 3122 |   -1.26 2862 |  -33.01 3230 |  Eastern Ill.
3162  Devin Ceaser              =  -3.16      225  |   -2.66 3226 |   -0.50 2215 |  -16.95 2953 |  UMBC
3163  Cahmai Crosby             =  -3.17      229  |   -2.01 3151 |   -1.17 2815 |  -19.74 3046 |  Omaha
3164  Armari Carraway           =  -3.18      139  |   -1.18 2785 |   -2.00 3165 |  -27.05 3199 |  Chicago St.
3165  Lance Stone               =  -3.19      222  |   -1.52 2993 |   -1.66 3081 |  -22.25 3114 |  Detroit Mercy
3166  Geoff Sprouse             =  -3.19      319  |   -2.47 3216 |   -0.72 2426 |  -17.43 2970 |  Mercyhurst
3167  John Kelly                =  -3.19      260  |   -2.60 3221 |   -0.59 2310 |  -18.93 3023 |  NJIT
3168  Khalil Farmer             =  -3.20      330  |   -1.32 2871 |   -1.89 3146 |  -19.95 3054 |  Rider
3169  Ries Naugle               =  -3.22      337  |   -1.77 3084 |   -1.45 2983 |  -11.04 2610 |  USC Upstate
3170  Caleb Williams            =  -3.22      226  |   -1.13 2755 |   -2.09 3181 |  -20.03 3057 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Jalen Reed                =  -3.23       83  |   -2.20 3186 |   -1.03 2723 |  -19.87 3051 |  Michigan
3172  Gabe Pickens              =  -3.23      107  |   -1.32 2872 |   -1.91 3154 |  -26.12 3185 |  New Mexico St.
3173  Rob Diaz III              =  -3.23      303  |   -1.13 2756 |   -2.10 3184 |  -14.21 2820 |  North Dakota St.
3174  James Jones               =  -3.24      208  |   -2.12 3172 |   -1.11 2794 |  -16.56 2938 |  Central Conn. St.
3175  Dorian McMillian          =  -3.24      310  |   -2.97 3243 |   -0.28 1966 |  -24.02 3148 |  Jackson St.
3176  Juaquin Dixon             =  -3.25      163  |   -2.11 3169 |   -1.15 2807 |  -24.86 3163 |  West Ga.
3177  Chris Fields Jr.          =  -3.28      385  |   -0.96 2611 |   -2.32 3209 |  -21.92 3106 |  Oakland
3178  DeAndre Craig             =  -3.28      307  |   -0.52 2214 |   -2.77 3242 |  -10.34 2545 |  Purdue Fort Wayne
3179  Everett Barnes            =  -3.30      163  |   -2.24 3192 |   -1.06 2749 |  -23.27 3132 |  Loyola Maryland
3180  Paul McMillan IV          =  -3.30      242  |   -1.27 2843 |   -2.03 3170 |  -26.32 3189 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Daveyon Lydner            =  -3.30      124  |   -1.87 3117 |   -1.43 2966 |  -29.46 3213 |  Coppin St.
3182  Nathan Ojukwu             =  -3.36      130  |   -1.02 2665 |   -2.33 3212 |  -26.00 3183 |  Northwestern St.
3183  Khalil Badru              =  -3.38      225  |   -0.46 2152 |   -2.92 3247 |  -14.30 2825 |  Vermont
3184  Ben Kalonji               =  -3.39      221  |   -2.63 3222 |   -0.77 2481 |  -21.91 3104 |  Chicago St.
3185  Tristen Wilson            =  -3.41      308  |   -2.65 3224 |   -0.75 2459 |  -15.36 2880 |  Holy Cross
3186  Jordan Skyers             =  -3.45      348  |   -1.67 3062 |   -1.78 3111 |  -18.59 3008 |  Norfolk St.
3187  Danny Stephens            =  -3.46      239  |   -2.54 3218 |   -0.92 2635 |  -16.43 2933 |  Western Ill.
3188  Rex Stirling              =  -3.46      117  |   -1.78 3085 |   -1.68 3086 |  -33.27 3231 |  Jacksonville
3189  Zach Kraft                =  -3.47      244  |   -1.24 2818 |   -2.24 3199 |  -11.84 2661 |  North Dakota
3190  Andre Pasha               =  -3.47      298  |   -2.41 3211 |   -1.07 2752 |  -14.77 2851 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Victor Ezeh               =  -3.47      255  |   -2.41 3212 |   -1.06 2750 |  -25.76 3181 |  UMES
3192  Michael Wilson Jr.        =  -3.48      378  |   -1.96 3147 |   -1.52 3016 |  -14.75 2850 |  Canisius
3193  Jacen Holloway            =  -3.56      332  |   -2.74 3230 |   -0.82 2525 |   -9.77 2494 |  Army West Point
3194  Chas Lewless              =  -3.59      255  |   -1.92 3135 |   -1.67 3085 |  -21.35 3086 |  West Ga.
3195  Carter Berg-McLean        =  -3.59      269  |   -2.04 3159 |   -1.55 3035 |  -17.69 2978 |  Loyola Maryland
3196  Deraje Agbaosi            =  -3.60      295  |   -2.77 3233 |   -0.83 2539 |  -19.51 3039 |  Mercyhurst
3197  Grant Whitaker            =  -3.60      132  |   -1.04 2681 |   -2.56 3232 |  -28.25 3206 |  Bellarmine
3198  Nikk Williams             =  -3.61      175  |   -3.17 3246 |   -0.44 2150 |  -32.12 3227 |  Jackson St.
3199  LeBron Thomas             =  -3.62       89  |   -2.07 3163 |   -1.55 3033 |  -31.39 3226 |  Green Bay
3200  Deondrea Lindsey          =  -3.63      178  |   -2.55 3219 |   -1.08 2767 |  -18.41 3003 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Brandon Weston            =  -3.65      217  |   -1.55 3007 |   -2.10 3185 |  -17.15 2961 |  Southern Miss.
3202  Mike James                =  -3.65      198  |   -1.85 3112 |   -1.80 3120 |  -31.34 3224 |  Alabama St.
3203  Tory James Jr.            =  -3.66      204  |   -1.80 3090 |   -1.86 3135 |  -31.22 3222 |  Mississippi Val.
3204  Malek Robinson            =  -3.66      296  |   -2.11 3170 |   -1.55 3034 |  -19.47 3037 |  Chicago St.
3205  Jahmari Hamilton-Brown    =  -3.67      157  |   -2.16 3178 |   -1.51 3013 |  -45.97 3254 |  Ark.-Pine Bluff
3206  Kaden Stuckey             =  -3.69      146  |   -1.35 2891 |   -2.34 3213 |  -30.15 3217 |  Le Moyne
3207  Braylon Johnson           =  -3.70      195  |   -1.29 2857 |   -2.41 3222 |  -41.46 3252 |  Ark.-Pine Bluff
3208  Jalen Brown               =  -3.70      200  |   -2.27 3195 |   -1.43 2965 |  -21.87 3102 |  Montana
3209  Trenton Ruth              =  -3.70      235  |   -2.14 3174 |   -1.56 3041 |  -19.27 3032 |  Stonehill
3210  Flash Burton              =  -3.72      294  |   -2.27 3198 |   -1.44 2980 |  -17.52 2973 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Mario Tatum, Jr.          =  -3.72      369  |   -1.83 3105 |   -1.89 3148 |  -16.37 2928 |  NJIT
3212  Nicholas McLean           =  -3.72      181  |   -1.52 2990 |   -2.20 3194 |  -21.02 3081 |  Queens (NC)
3213  Alvin Cole                =  -3.73      235  |   -2.82 3238 |   -0.91 2625 |  -28.99 3208 |  UMES
3214  Davius Loury              =  -3.73      156  |   -2.64 3223 |   -1.10 2781 |  -29.50 3214 |  Chicago St.
3215  Aidan Richard             =  -3.73      320  |   -3.31 3250 |   -0.43 2133 |  -15.78 2898 |  Holy Cross
3216  Jackson Skipper           =  -3.78      165  |   -1.73 3075 |   -2.04 3175 |  -24.87 3164 |  Gardner-Webb
3217  Braylhan Thomas           =  -3.78      177  |   -2.16 3179 |   -1.62 3058 |  -34.51 3237 |  Alcorn
3218  Karris Bilal              =  -3.79      357  |   -2.40 3210 |   -1.40 2952 |  -21.83 3101 |  Texas Southern
3219  Josh Powell               =  -3.80      164  |   -2.14 3176 |   -1.66 3077 |  -35.82 3243 |  Alcorn
3220  Luke Mayberry             =  -3.83      140  |   -2.76 3232 |   -1.07 2756 |  -25.08 3167 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Rayvon Griffith           =  -3.88      195  |   -0.32 2002 |   -3.57 3256 |  -21.55 3093 |  Cleveland St.
3222  Jesse Mcintosh            =  -3.89      163  |   -0.45 2140 |   -3.45 3255 |  -24.35 3152 |  William & Mary
3223  Juok Riak                 =  -3.99      148  |   -1.28 2847 |   -2.70 3239 |  -29.68 3215 |  Southern Utah
3224  Tajae Jones               =  -4.00      160  |   -2.94 3242 |   -1.05 2744 |  -35.32 3241 |  Wagner
3225  Daniel Dormu              =  -4.01      190  |   -1.82 3102 |   -2.19 3192 |  -33.45 3232 |  Southern U.
3226  Darrion Sutton            =  -4.02      208  |   -1.33 2880 |   -2.69 3238 |  -25.43 3174 |  Southeast Mo. St.
3227  Trey Thomas               =  -4.08      294  |   -2.00 3150 |   -2.09 3180 |  -29.14 3211 |  Alcorn
3228  MACALEAB.RICH             =  -4.09      140  |   -2.29 3200 |   -1.80 3118 |  -46.55 3256 |  Ark.-Pine Bluff
3229  Vince Buzelis             =  -4.11      330  |   -1.83 3106 |   -2.28 3205 |  -11.07 2612 |  South Dakota
3230  Kean Webb                 =  -4.11      187  |   -2.20 3187 |   -1.90 3152 |  -24.16 3150 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Jaden Miller              =  -4.14      172  |   -0.90 2565 |   -3.24 3254 |  -33.55 3233 |  Eastern Ill.
3232  Josh Pratt                =  -4.15      236  |   -2.25 3194 |   -1.90 3149 |   -8.47 2373 |  Columbia
3233  Ben Pearce                =  -4.18      324  |   -2.24 3193 |   -1.94 3161 |  -13.58 2781 |  Manhattan
3234  Jai’chaunn Hayes          =  -4.23      297  |   -2.03 3155 |   -2.21 3195 |  -39.95 3249 |  Ark.-Pine Bluff
3235  Jahseem Felton            =  -4.27      136  |   -1.92 3134 |   -2.35 3216 |  -40.92 3250 |  Alcorn
3236  Clarence Massamba         =  -4.28      227  |   -2.05 3160 |   -2.24 3198 |  -10.61 2563 |  UC Davis
3237  Drew McKenna              =  -4.28      236  |   -3.27 3248 |   -1.01 2716 |  -17.65 2976 |  New Hampshire
3238  Pavle Stosic              =  -4.32      140  |   -1.54 3004 |   -2.78 3243 |  -30.34 3219 |  FDU
3239  Bryce Baker               =  -4.33      359  |   -1.09 2726 |   -3.23 3253 |  -22.12 3112 |  Rider
3240  Gabriel Martinez          =  -4.35      264  |   -1.91 3130 |   -2.45 3227 |  -31.27 3223 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Treven Raymon             =  -4.36      162  |   -2.66 3227 |   -1.70 3091 |  -21.97 3107 |  South Carolina St.
3242  CJ Smith                  =  -4.40      282  |   -1.82 3101 |   -2.59 3233 |  -39.69 3248 |  Ark.-Pine Bluff
3243  Micah Bell                =  -4.48      209  |   -2.44 3214 |   -2.04 3174 |  -31.37 3225 |  Prairie View
3244  Preist Ryan               =  -4.51      360  |   -2.85 3239 |   -1.66 3076 |  -16.67 2944 |  Canisius
3245  Patrick O'Brien           =  -4.54      194  |   -3.73 3257 |   -0.82 2524 |  -26.00 3184 |  Bucknell
3246  Dayjaun Anderson          =  -4.67      398  |   -1.49 2975 |   -3.18 3252 |  -22.10 3111 |  ULM
3247  Killian Gribben           =  -4.74      186  |   -2.92 3241 |   -1.82 3124 |  -26.71 3195 |  Maine
3248  Ma'Kye Taylor             =  -4.75      252  |   -2.87 3240 |   -1.88 3143 |  -34.01 3234 |  Alcorn
3249  Clinton Efinda            =  -4.77      367  |   -1.88 3124 |   -2.89 3246 |  -16.92 2951 |  Canisius
3250  Markus Blackwell          =  -4.90      111  |   -3.32 3252 |   -1.58 3046 |  -45.99 3255 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Marqueas Bell             =  -4.97      240  |   -2.03 3156 |   -2.94 3249 |  -24.59 3159 |  Southeast Mo. St.
3252  Daisean Williford         =  -5.11      304  |   -2.07 3164 |   -3.04 3250 |  -27.28 3202 |  Florida A&M
3253  Jalen Tatum               =  -5.19      405  |   -3.31 3251 |   -1.88 3145 |  -38.02 3247 |  Ark.-Pine Bluff
3254  Jaden Kempson             =  -5.22      314  |   -3.69 3256 |   -1.53 3023 |  -27.13 3200 |  Florida A&M
3255  Kalli Johnson             =  -5.44      243  |   -2.36 3208 |   -3.08 3251 |  -43.91 3253 |  Ark.-Pine Bluff
3256  Saadiq Moore              =  -6.01      248  |   -3.62 3255 |   -2.39 3220 |  -34.35 3236 |  UMES
3257  Creed Williamson          =  -7.42      323  |   -3.58 3253 |   -3.84 3257 |  -48.00 3257 |  Ark.-Pine Bluff
```
