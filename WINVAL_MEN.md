# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-10. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 10 Thursday, 1714 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 75+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 70.0 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.87      316  |   +3.27   24 |   +3.60    4 |  +31.28   14 |  Vanderbilt
   2  Quinn Ellis               =  +6.58      372  |   +3.55   14 |   +3.03   14 |  +24.94   74 |  St. John's (NY)
   3  Dedan Thomas Jr.          =  +6.21      341  |   +3.61   12 |   +2.61   34 |  +26.96   49 |  Houston
   4  Andrej Stojakovic         =  +6.16      304  |   +5.43    1 |   +0.74  800 |  +30.68   20 |  Illinois
   5  Quentin Coleman           =  +5.81      273  |   +4.43    2 |   +1.38  340 |  +29.59   25 |  Illinois
   6  Motiejus Krivas           =  +5.73      295  |   +3.32   20 |   +2.41   51 |  +22.20  134 |  Arizona
   7  Austin Goosby             =  +5.47      275  |   +1.62  341 |   +3.85    2 |  +31.26   16 |  Texas
   8  Brady Koehler             =  +5.36      347  |   +3.98    4 |   +1.38  334 |  +18.73  233 |  Notre Dame
   9  Pryce Sandfort            =  +5.30      316  |   +4.23    3 |   +1.07  526 |  +22.53  128 |  Nebraska
  10  Tounde Yessoufou          =  +5.30      289  |   +1.73  296 |   +3.57    6 |  +26.31   56 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Joseph Tugler             =  +5.17      284  |   +3.10   27 |   +2.07   91 |  +26.45   55 |  Houston
  12  Tre White                 =  +5.15      290  |   +2.35  112 |   +2.80   24 |  +22.70  121 |  Kansas
  13  Jaeden Mustaf             =  +5.05      288  |   +2.20  147 |   +2.86   23 |  +27.49   42 |  Indiana
  14  Asim Djulovic             =  +5.00      279  |   +3.71    8 |   +1.29  383 |  +19.83  199 |  Butler
  15  Cayden Boozer             =  +4.96      232  |   +1.93  217 |   +3.03   15 |  +23.41  103 |  Duke
  16  Eric Dailey Jr.           =  +4.96      291  |   +2.52   90 |   +2.44   47 |  +24.90   76 |  UCLA
  17  Zavier Zens               =  +4.95      244  |   +3.31   22 |   +1.63  221 |  +30.47   22 |  Illinois
  18  Thijs De Ridder           =  +4.90      303  |   +3.01   29 |   +1.89  144 |  +24.35   85 |  Virginia
  19  Brayden Shorter           =  +4.90      271  |   +2.30  123 |   +2.60   35 |  +28.36   33 |  Murray St.
  20  Tre Singleton             =  +4.89      289  |   +1.63  339 |   +3.26   10 |  +20.61  172 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Tyran Stokes              =  +4.85      224  |   +1.93  214 |   +2.91   18 |  +24.98   73 |  Kansas
  22  Dallin Hall               =  +4.83      334  |   +3.71    9 |   +1.13  488 |  +25.76   62 |  Utah St.
  23  Darren Harris             =  +4.81      293  |   +3.91    6 |   +0.91  650 |  +26.51   54 |  Indiana
  24  Donovan Dent              =  +4.80      354  |   +2.22  141 |   +2.58   36 |  +22.53  129 |  LSU
  25  Caleb Holt                =  +4.78      327  |   +2.74   56 |   +2.04  101 |  +18.50  246 |  Arizona
  26  Ace Glass III             =  +4.75      245  |   +2.79   43 |   +1.96  121 |  +31.31   13 |  Vanderbilt
  27  Mason Falslev             =  +4.74      321  |   +3.41   17 |   +1.33  364 |  +26.15   58 |  Utah St.
  28  Urban Klavzar             =  +4.72      237  |   +2.79   44 |   +1.93  132 |  +21.24  154 |  Florida
  29  Narcisse Ngoy             =  +4.71      144  |   +1.36  474 |   +3.35    8 |  +31.75   10 |  Auburn
  30  Jeremy Dent-Smith         =  +4.71      299  |   +3.61   11 |   +1.09  509 |  +15.80  361 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Sebastian Williams-Adams  =  +4.69      243  |   +2.80   42 |   +1.89  141 |  +31.27   15 |  Vanderbilt
  32  Shelton Henderson         =  +4.67      327  |   +1.01  695 |   +3.66    3 |  +26.16   57 |  Miami (FL)
  33  Jaylen Petty              =  +4.66      279  |   +2.24  135 |   +2.42   48 |  +24.51   83 |  UCLA
  34  Simon Majok               =  +4.64      156  |   +1.64  331 |   +3.00   16 |  +28.71   28 |  Nevada
  35  Amari Allen               =  +4.62      310  |   +2.58   82 |   +2.04  100 |  +10.92  657 |  Alabama
  36  David Punch               =  +4.58      277  |   +2.71   60 |   +1.88  146 |  +27.85   38 |  Texas
  37  Toni Bryant               =  +4.58      266  |   +2.20  146 |   +2.38   57 |  +26.83   50 |  Missouri
  38  Peter Bandelj             =  +4.53      237  |   +1.63  338 |   +2.90   20 |  +20.71  167 |  Nevada
  39  J.P. Estrella             =  +4.48      311  |   +3.42   16 |   +1.06  538 |  +11.68  612 |  Michigan
  40  Ben Henshall              =  +4.45      223  |   +2.27  131 |   +2.18   73 |  +25.05   72 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Tomislav Ivisic           =  +4.43      242  |   +3.25   25 |   +1.19  451 |  +30.70   19 |  Illinois
  42  Adrien Stevens            =  +4.43      288  |   +2.58   79 |   +1.85  150 |  +21.72  147 |  Marquette
  43  Lincoln Williams          =  +4.39      157  |   +3.36   19 |   +1.03  561 |  +33.58    7 |  Illinois
  44  Michael Ruzic             =  +4.37      235  |   +2.44  102 |   +1.93  129 |  +28.30   35 |  LSU
  45  Jacob Walker              =  +4.34      273  |   +2.91   36 |   +1.44  302 |  +21.81  144 |  Oklahoma St.
  46  Tamin Lipsey              =  +4.31      300  |   -0.02 1673 |   +4.33    1 |  +19.76  203 |  Iowa St.
  47  Alijah Arenas             =  +4.31      371  |   +1.99  201 |   +2.33   62 |  +17.44  298 |  Southern California
  48  Isaac Asuma               =  +4.30      306  |   +2.23  140 |   +2.07   92 |  +16.00  354 |  Minnesota
  49  Dovydas Butka             =  +4.28      303  |   +2.14  161 |   +2.14   79 |  +15.19  396 |  Boise St.
  50  Ethan Brown               =  +4.27      290  |   +2.74   57 |   +1.53  255 |  +27.59   40 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Royce Parham              =  +4.26      303  |   +2.55   84 |   +1.71  190 |  +21.37  152 |  Marquette
  52  Josh Clark                =  +4.26      150  |   +2.68   64 |   +1.58  238 |  +32.16    9 |  Marquette
  53  Collin Chandler           =  +4.24      268  |   +3.67   10 |   +0.57  968 |  +19.36  215 |  BYU
  54  Cruz Davis                =  +4.23      307  |   +0.86  815 |   +3.37    7 |  +22.67  123 |  Texas Tech
  55  Jermaine O'Neal Jr.       =  +4.19      143  |   +2.48   97 |   +1.72  188 |  +35.84    4 |  SMU
  56  Adam Clark                =  +4.19      293  |   +1.83  252 |   +2.36   58 |  +20.64  171 |  Ole Miss
  57  Jalen Shelley             =  +4.18      246  |   +2.74   55 |   +1.44  301 |  +22.56  127 |  Texas A&M
  58  Sam Lewis                 =  +4.14      305  |   +1.82  254 |   +2.32   63 |  +22.14  135 |  Virginia
  59  Kashie Natt               =  +4.13      272  |   +2.76   51 |   +1.36  352 |  +20.99  162 |  Oklahoma St.
  60  Layden Blocker            =  +4.11      278  |   +1.07  646 |   +3.04   13 |  +20.29  185 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jeremy Fears Jr.          =  +4.10      292  |   +1.91  225 |   +2.19   70 |  +17.14  314 |  Michigan St.
  62  Vincent Iwuchukwu         =  +4.10      245  |   +3.91    5 |   +0.19 1401 |  +21.41  151 |  Georgetown
  63  Juke Harris               =  +4.10      250  |   +1.13  601 |   +2.97   17 |  +17.60  294 |  Tennessee
  64  Moustapha Thiam           =  +4.09      229  |   +2.58   81 |   +1.51  267 |  +15.21  395 |  Michigan
  65  Luka Bogavac              =  +4.09      147  |   +2.34  115 |   +1.76  177 |  +29.01   27 |  Oklahoma St.
  66  Joe Philon III            =  +4.09      201  |   +2.08  178 |   +2.01  107 |  +28.48   30 |  UCLA
  67  Kevair Kennedy            =  +4.09      359  |   +2.90   38 |   +1.19  444 |  +17.23  309 |  Wake Forest
  68  Jake Hall                 =  +4.09      254  |   +2.03  188 |   +2.05   96 |  +17.02  322 |  New Mexico
  69  Ben Hammond               =  +4.08      302  |   +2.53   89 |   +1.55  246 |  +18.02  270 |  Virginia Tech
  70  Kael Combs                =  +4.06      187  |   +2.50   93 |   +1.56  244 |  +21.81  145 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Damarion Dennis           =  +4.04      183  |   +1.12  611 |   +2.91   19 |  +29.98   23 |  Texas Tech
  72  Cale Jacobsen             =  +4.00      274  |   +1.23  538 |   +2.77   28 |  +20.11  188 |  Nebraska
  73  Chandler Bing             =  +3.99      256  |   +2.68   63 |   +1.31  377 |  +28.32   34 |  Vanderbilt
  74  Brent Bland               =  +3.98      178  |   +2.45  100 |   +1.52  257 |  +30.68   21 |  Miami (FL)
  75  Mercy Miller              =  +3.98      309  |   +3.01   30 |   +0.96  600 |  +24.05   91 |  Houston
  76  Solomon Callaghan         =  +3.97      302  |   +2.75   54 |   +1.23  421 |  +25.58   64 |  Utah St.
  77  Martin Somerville         =  +3.96      202  |   +2.26  132 |   +1.70  192 |  +23.13  109 |  West Virginia
  78  Bryce Lindsay             =  +3.96      261  |   +2.78   46 |   +1.18  462 |  +24.23   88 |  Indiana
  79  Caleb Gaskins             =  +3.94      231  |   +1.41  443 |   +2.53   40 |  +31.56   11 |  Miami (FL)
  80  Thomas Dowd               =  +3.93      228  |   +0.77  882 |   +3.16   11 |  +20.01  193 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Jacob Cofie               =  +3.93      252  |   +1.13  610 |   +2.80   25 |  +20.93  163 |  Southern California
  82  Jayden Ross               =  +3.92      261  |   +1.74  292 |   +2.18   72 |  +19.00  224 |  UConn
  83  Brandon Williams          =  +3.88      174  |   +2.18  152 |   +1.71  191 |  +32.65    8 |  UCLA
  84  Thomas Haugh              =  +3.87      316  |   +2.90   37 |   +0.97  597 |  +14.07  454 |  Florida
  85  Matas Vokietaitis         =  +3.87      263  |   +1.15  588 |   +2.72   29 |  +27.38   43 |  Texas
  86  Chase Foster              =  +3.86      311  |   +2.59   78 |   +1.27  396 |  +16.09  352 |  Pittsburgh
  87  Tae Simmons               =  +3.85      206  |   +2.73   58 |   +1.12  494 |  +20.36  183 |  San Diego St.
  88  Berke Buyuktuncel         =  +3.84      250  |   +2.75   53 |   +1.09  513 |  +27.18   47 |  Vanderbilt
  89  Miles Sadler              =  +3.84      275  |   +2.43  104 |   +1.41  321 |  +18.38  250 |  West Virginia
  90  Keanu Dawes               =  +3.83      216  |   +2.01  198 |   +1.83  154 |  +23.48  102 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Robert Fields             =  +3.83      267  |   +2.29  126 |   +1.54  252 |  +22.80  118 |  Texas St.
  92  Trey Kaufman-Renn         =  +3.83      261  |   +0.94  752 |   +2.89   22 |  +21.11  157 |  Kansas
  93  Nojus Indrusaitis         =  +3.83      265  |   +2.63   70 |   +1.20  439 |  +13.94  466 |  California
  94  Sananda Fru               =  +3.82      254  |   +0.50 1125 |   +3.32    9 |  +22.82  117 |  Marquette
  95  David Iweze               =  +3.82      103  |   +2.35  110 |   +1.47  286 |  +35.82    5 |  Cincinnati
  96  Mason Williams            =  +3.81      241  |   +1.92  222 |   +1.89  142 |  +18.63  238 |  Seattle U
  97  Jason Rivera-Torres       =  +3.78      217  |   +1.38  462 |   +2.41   52 |  +21.07  161 |  High Point
  98  Jalil Bethea              =  +3.77      205  |   +2.04  185 |   +1.73  184 |  +19.68  206 |  Pittsburgh
  99  Jordan Scott              =  +3.75      240  |   +1.83  251 |   +1.93  131 |  +16.29  348 |  Michigan St.
 100  Elijah Perryman           =  +3.75      167  |   +2.54   86 |   +1.20  436 |  +24.86   77 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Damon Wilkinson           =  +3.73      177  |   +1.82  256 |   +1.92  135 |  +25.30   68 |  Nebraska
 102  Damarius Owens            =  +3.71      168  |   +1.54  378 |   +2.17   74 |  +28.39   31 |  Marquette
 103  Nikos Chitikoudis         =  +3.69      182  |   +1.02  681 |   +2.66   30 |  +22.87  114 |  Xavier
 104  Abdi Bashir Jr.           =  +3.69      252  |   +2.42  106 |   +1.27  398 |  +25.15   70 |  LSU
 105  Sam Alexis                =  +3.69      177  |   +2.32  120 |   +1.37  350 |  +27.92   36 |  Indiana
 106  Ivan Kharchenkov          =  +3.69      323  |   +2.24  138 |   +1.45  293 |  +14.74  414 |  Arizona
 107  Hampton Sanders           =  +3.68      218  |   +2.76   49 |   +0.92  637 |  +16.57  337 |  Columbia
 108  Patrick Ngongba           =  +3.68      275  |   +1.55  366 |   +2.12   81 |  +18.04  268 |  Duke
 109  Isaiah Johnson            =  +3.67      282  |   +1.80  264 |   +1.87  147 |  +23.93   95 |  Texas
 110  Trevin Jirak              =  +3.67      171  |   +3.01   31 |   +0.66  875 |  +22.90  113 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ryder Frost               =  +3.65      160  |   +1.81  261 |   +1.84  152 |  +30.93   17 |  George Washington
 112  Na'jai Hines              =  +3.64      212  |   +2.60   75 |   +1.04  557 |  +21.12  156 |  UConn
 113  Javan Buchanan            =  +3.63      188  |   +1.57  360 |   +2.06   94 |  +22.68  122 |  West Virginia
 114  Ryan Prather Jr.          =  +3.63      295  |   +1.70  306 |   +1.93  127 |  +18.12  266 |  Iowa St.
 115  John Mobley Jr.           =  +3.63      322  |   +2.62   73 |   +1.01  573 |  +12.75  532 |  Ohio St.
 116  Braylon Mullins           =  +3.61      240  |   +2.61   74 |   +1.00  578 |  +18.83  229 |  UConn
 117  Jamichael Stillwell       =  +3.61      180  |   +1.04  662 |   +2.56   37 |  +25.30   67 |  Texas Tech
 118  Mo Dioubate               =  +3.58      248  |   +1.91  224 |   +1.67  202 |  +23.24  105 |  LSU
 119  Mihailo Petrovic          =  +3.57      194  |   +1.13  609 |   +2.44   46 |  +18.99  225 |  Seton Hall
 120  Blake Barkley             =  +3.55      213  |   +2.19  149 |   +1.37  349 |  +19.93  197 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Seth Trimble              =  +3.54      245  |   +1.92  223 |   +1.63  222 |  +11.23  636 |  Louisville
 122  Warren Keel               =  +3.54      223  |   +2.33  117 |   +1.21  428 |   +7.93  873 |  Radford
 123  Adonis Ratliff            =  +3.52      206  |   +1.75  289 |   +1.77  170 |  +24.02   92 |  Southern California
 124  Dra Gibbs-Lawhorn         =  +3.51      242  |   +1.31  501 |   +2.20   69 |  +22.95  112 |  Texas Tech
 125  Nasir Meyer               =  +3.50      265  |   +1.55  370 |   +1.95  123 |  +18.25  258 |  Wyoming
 126  Robert Wright III         =  +3.49      191  |   +3.28   23 |   +0.21 1381 |  +20.00  194 |  BYU
 127  Paul Djobet               =  +3.48      320  |   +2.27  130 |   +1.21  431 |  +20.68  168 |  Texas St.
 128  Kellen Pickett            =  +3.47      283  |   +2.29  127 |   +1.18  456 |  +14.68  418 |  Wright St.
 129  Zak Smrekar               =  +3.46      333  |   +2.27  129 |   +1.19  447 |  +16.62  334 |  Boston College
 130  Leroy Blyden Jr.          =  +3.46      291  |   +0.98  714 |   +2.48   42 |  +19.10  220 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Chance Mallory            =  +3.45      313  |   +2.89   40 |   +0.57  974 |  +20.38  181 |  Virginia
 132  Johann Grünloh            =  +3.45      333  |   +1.22  544 |   +2.23   67 |  +20.01  192 |  Virginia
 133  Brandon Benjamin          =  +3.45      221  |   +1.06  647 |   +2.39   56 |  +22.06  137 |  Boston College
 134  Kur Teng                  =  +3.44      155  |   +2.69   62 |   +0.76  782 |  +24.22   89 |  Michigan St.
 135  Baba Oladotun             =  +3.44      192  |   +1.36  473 |   +2.08   89 |  +14.80  413 |  Maryland
 136  Keyshawn Hall             =  +3.44      345  |   +2.26  133 |   +1.18  453 |  +20.66  170 |  St. John's (NY)
 137  Quentin Jones             =  +3.44      320  |   +2.38  108 |   +1.06  533 |  +13.87  470 |  Saint Louis
 138  Sonny Wilson              =  +3.43      359  |   +2.89   39 |   +0.54 1001 |  +14.09  449 |  South Fla.
 139  DJ Hall                   =  +3.42      303  |   +2.59   77 |   +0.83  710 |  +20.41  178 |  Texas St.
 140  Davi Remagen              =  +3.42      256  |   +2.10  171 |   +1.32  374 |  +11.22  638 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Leon Bond III             =  +3.41      147  |   +1.39  454 |   +2.02  105 |  +22.56  126 |  Iowa St.
 142  Alex Condon               =  +3.40      286  |   +1.84  246 |   +1.56  242 |  +14.34  439 |  Florida
 143  Baye Ndongo               =  +3.40      326  |   +1.76  287 |   +1.65  214 |  +14.36  438 |  Pittsburgh
 144  Jamichael Davis           =  +3.39      179  |   +2.79   45 |   +0.60  935 |  +17.68  291 |  Rutgers
 145  Corey Hadnot II           =  +3.35      189  |   +1.33  492 |   +2.03  103 |  +27.89   37 |  Houston
 146  Dame Sarr                 =  +3.34      273  |   +1.30  507 |   +2.04   99 |  +17.42  300 |  Duke
 147  Chase McCarty             =  +3.33      181  |   +0.87  808 |   +2.46   44 |  +24.70   80 |  Houston
 148  Jackson Shelstad          =  +3.33      332  |   +1.69  308 |   +1.64  217 |   +9.88  735 |  Louisville
 149  Rodney Rice               =  +3.33      342  |   +1.83  248 |   +1.49  274 |  +17.24  308 |  Southern California
 150  Cooper Koch               =  +3.32      255  |   +2.16  156 |   +1.16  472 |  +17.08  318 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Amadou Seini              =  +3.32      137  |   +1.24  534 |   +2.08   90 |  +26.56   53 |  West Virginia
 152  Stefan Vaaks              =  +3.32      259  |   +2.64   68 |   +0.68  850 |  +25.91   60 |  Illinois
 153  William Berg              =  +3.31      255  |   +1.80  270 |   +1.51  264 |  +16.49  339 |  Wichita St.
 154  Jonathan Powell           =  +3.30      392  |   +1.22  552 |   +2.09   88 |  +13.16  507 |  Pittsburgh
 155  Omari Witherspoon         =  +3.30      238  |   +0.64 1001 |   +2.66   31 |  +24.68   81 |  George Washington
 156  Michael Gray Jr.          =  +3.29      171  |   +1.13  599 |   +2.16   77 |  +18.31  256 |  Wichita St.
 157  DJ Thomas                 =  +3.29      248  |   +0.39 1234 |   +2.90   21 |  +18.74  232 |  TCU
 158  Andrija Jelavic           =  +3.28      241  |   +2.03  192 |   +1.26  407 |  +15.07  404 |  Ohio St.
 159  Acaden Lewis              =  +3.28      360  |   +1.40  449 |   +1.89  143 |  +23.26  104 |  Miami (FL)
 160  Thierry Darlan            =  +3.28      227  |   +3.11   26 |   +0.17 1445 |  +12.88  524 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Arafan Diane              =  +3.27      160  |   +1.28  513 |   +1.99  113 |  +29.75   24 |  Houston
 162  Sadiq White Jr.           =  +3.25      228  |   +1.61  347 |   +1.65  213 |  +15.10  401 |  Syracuse
 163  Santiago Trouet           =  +3.25      190  |   +1.20  564 |   +2.05   95 |  +24.01   93 |  Ole Miss
 164  MJ Collins                =  +3.25      267  |   +1.78  277 |   +1.48  285 |  +17.83  283 |  Cincinnati
 165  Jordan Burks              =  +3.25      236  |   +2.78   47 |   +0.47 1086 |  +20.21  187 |  Oklahoma St.
 166  Somto Cyril               =  +3.24      224  |   +0.90  787 |   +2.34   61 |  +27.66   39 |  Miami (FL)
 167  Luke Almodovar            =  +3.23      217  |   +2.64   67 |   +0.59  945 |   +9.36  773 |  Memphis
 168  Braden Huff               =  +3.23      281  |   +2.31  122 |   +0.92  632 |  +13.20  502 |  Gonzaga
 169  Ethan Roberts             =  +3.21      289  |   +1.22  548 |   +1.99  114 |  +17.10  316 |  Notre Dame
 170  Abass Bodija              =  +3.21      261  |   +0.87  805 |   +2.34   60 |  +13.89  468 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Flory Bidunga             =  +3.21      279  |   +2.76   50 |   +0.44 1113 |  +10.50  693 |  Louisville
 172  Justin Ray                =  +3.20      291  |   +3.44   15 |   -0.23 1937 |  +17.07  319 |  Wake Forest
 173  Daniel Freitag            =  +3.20      253  |   +2.71   59 |   +0.49 1060 |  +20.29  184 |  Oregon St.
 174  Churchill Abass           =  +3.19      141  |   +2.69   61 |   +0.50 1050 |  +18.90  228 |  UCF
 175  Samet Yigitoglu           =  +3.18      218  |   +1.55  371 |   +1.64  219 |  +25.75   63 |  Indiana
 176  Lucas Morillo             =  +3.18       81  |   +1.77  284 |   +1.42  318 |  +44.71    1 |  Illinois
 177  Rylan Griffen             =  +3.17      238  |   +0.38 1249 |   +2.79   27 |  +17.85  280 |  Texas A&M
 178  Elijah Williams           =  +3.17      206  |   +2.30  124 |   +0.87  678 |  +20.48  177 |  Baylor
 179  Coen Carr                 =  +3.16      214  |   +1.40  448 |   +1.76  173 |  +17.51  296 |  Michigan St.
 180  Ahmad Nowell              =  +3.16      189  |   +2.77   48 |   +0.39 1169 |  +18.34  254 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Jordan Butler             =  +3.16      141  |   +1.52  391 |   +1.64  218 |  +19.31  216 |  Furman
 182  JJ Andrews                =  +3.15      190  |   +1.94  208 |   +1.21  432 |  +20.53  174 |  Arkansas
 183  JJ Mandaquit              =  +3.15      322  |   +1.36  471 |   +1.78  164 |  +14.52  431 |  Arizona
 184  Caden Hinker              =  +3.15      224  |   +3.00   32 |   +0.14 1470 |  +18.01  271 |  Lamar University
 185  Trent Pierce              =  +3.14      249  |   +1.84  247 |   +1.31  379 |  +22.02  138 |  Missouri
 186  Oziyah Sellers            =  +3.14      332  |   +1.19  569 |   +1.95  122 |  +15.14  399 |  SMU
 187  Tyler Boston              =  +3.14      293  |   +0.08 1579 |   +3.06   12 |  +15.52  378 |  Seattle U
 188  Isiah Harwell             =  +3.13      255  |   +2.48   95 |   +0.66  880 |  +14.47  433 |  Gonzaga
 189  Amari Evans               =  +3.12      193  |   +2.63   71 |   +0.49 1061 |  +29.34   26 |  Texas
 190  Rihards Vavers            =  +3.12      305  |   +2.03  187 |   +1.08  516 |   +8.23  851 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Armelo Boone              =  +3.11      229  |   +0.64  997 |   +2.47   43 |   +6.63  971 |  Western Ky.
 192  Jesse McCulloch           =  +3.11       90  |   +1.79  271 |   +1.31  375 |  +28.67   29 |  Michigan St.
 193  Antwone Woolfolk          =  +3.10      186  |   +0.93  755 |   +2.17   75 |  +16.78  331 |  Miami (OH)
 194  BJ Davis                  =  +3.10      302  |   +0.97  724 |   +2.13   80 |   +9.98  728 |  Creighton
 195  Jaylen Crocker-Johnson    =  +3.09      272  |   +2.54   87 |   +0.55  992 |  +13.71  474 |  Minnesota
 196  Nikola Kusturica          =  +3.09      295  |   +1.77  283 |   +1.32  372 |  +19.78  202 |  UCLA
 197  Brock Harding             =  +3.09      341  |   +2.19  148 |   +0.90  654 |  +14.47  434 |  TCU
 198  Dante Allen               =  +3.08      306  |   +1.58  356 |   +1.50  271 |  +22.79  119 |  Miami (FL)
 199  Trevan Leonhardt          =  +3.08      189  |   +2.17  154 |   +0.91  644 |  +23.89   96 |  Nebraska
 200  Braedan Lue               =  +3.07      155  |   +1.08  641 |   +1.99  112 |  +19.60  210 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Anthony Robinson II       =  +3.06      229  |   +1.94  206 |   +1.12  490 |  +20.38  180 |  Florida St.
 202  Kyler Theophile           =  +3.06      246  |   +1.86  236 |   +1.20  440 |  +12.03  588 |  Kennesaw St.
 203  Tyler Tejada              =  +3.04      248  |   +2.22  143 |   +0.83  717 |  +17.75  290 |  Cincinnati
 204  François Wibaut           =  +3.04      175  |   +1.46  414 |   +1.58  236 |  +17.92  275 |  Penn St.
 205  Derek Dixon               =  +3.03      328  |   +1.67  315 |   +1.36  353 |  +14.37  437 |  Arizona
 206  Tristan Reed              =  +3.03      175  |   +1.81  257 |   +1.21  426 |  +17.42  301 |  Mississippi St.
 207  Brandon Bass Jr.          =  +3.02      167  |   +2.34  113 |   +0.68  848 |  +23.75   99 |  Florida St.
 208  Isaac Garrett             =  +3.01      250  |   +2.13  162 |   +0.88  669 |  +18.53  244 |  High Point
 209  Rowan Brumbaugh           =  +3.01      213  |   +1.43  431 |   +1.58  237 |  +18.00  273 |  SMU
 210  Preston Edmead            =  +3.00      298  |   +3.36   18 |   -0.36 2066 |  +16.66  333 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Lovro Urbiha              =  +3.00      247  |   +1.61  346 |   +1.39  327 |  +22.83  115 |  George Washington
 212  Dylan Mingo               =  +3.00      247  |   +1.33  488 |   +1.67  203 |  +17.90  276 |  Baylor
 213  Dimp Pernell              =  +3.00      265  |   +0.99  709 |   +2.01  109 |  +22.64  124 |  Texas St.
 214  Chauncey Wiggins          =  +2.99      133  |   +2.16  159 |   +0.83  711 |  +18.78  230 |  Gonzaga
 215  Nick Janowski             =  +2.99      336  |   +1.77  285 |   +1.22  422 |  +15.35  386 |  Davidson
 216  Jayden Leverett           =  +2.99       85  |   +1.16  584 |   +1.82  156 |  +36.79    2 |  Vanderbilt
 217  Joel Foxwell              =  +2.98      335  |   +1.19  568 |   +1.79  160 |  +15.60  374 |  Arizona St.
 218  Gustav Winther            =  +2.97      189  |   +2.10  169 |   +0.87  679 |  +10.51  692 |  Evansville
 219  Tim Ibukunoluwa           =  +2.97      405  |   +2.63   69 |   +0.33 1239 |   +7.62  893 |  Siena
 220  Dillon Battie             =  +2.96      229  |   +2.45  101 |   +0.52 1028 |  +15.09  402 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Colin Porter              =  +2.96      121  |   +2.03  189 |   +0.93  623 |  +26.08   59 |  Marquette
 222  Latrell Davis             =  +2.96      268  |   +2.48   96 |   +0.48 1071 |  +14.11  448 |  San Diego St.
 223  Delrecco Gillespie        =  +2.94      246  |   +1.17  579 |   +1.77  169 |  +21.56  149 |  Houston
 224  Jack Stanton              =  +2.93      230  |   +1.84  245 |   +1.09  510 |   +8.47  837 |  Princeton
 225  Tyshawn Archie            =  +2.93      123  |   +1.28  515 |   +1.65  211 |  +34.48    6 |  Texas A&M
 226  Jason Schofield           =  +2.93      191  |   +1.97  203 |   +0.96  603 |  +13.65  478 |  Loyola Chicago
 227  Juan Fernández            =  +2.93      229  |   +1.23  537 |   +1.70  194 |  +16.40  341 |  South Carolina
 228  Rodney Brown Jr.          =  +2.92      167  |   +0.90  788 |   +2.02  104 |  +19.66  208 |  Seton Hall
 229  Gavin Hightower           =  +2.92      209  |   -0.66 2390 |   +3.58    5 |  +16.00  355 |  Providence
 230  Miles Heide               =  +2.92      174  |   +0.91  780 |   +2.01  108 |  +20.10  189 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Kimani Hamilton           =  +2.92      250  |   +1.53  381 |   +1.39  333 |  +13.66  477 |  Mississippi St.
 232  Seydou Traore             =  +2.92      181  |   +1.33  493 |   +1.59  232 |  +19.60  209 |  West Virginia
 233  Marcus Scurry             =  +2.92      186  |   +2.32  118 |   +0.59  942 |  +13.42  489 |  SFA
 234  Aaron McGee               =  +2.91      244  |   +1.52  389 |   +1.39  330 |  +14.65  424 |  Arkansas St.
 235  Garrett Sundra            =  +2.90      260  |   +1.57  358 |   +1.33  367 |  +11.60  618 |  James Madison
 236  Markus Burton             =  +2.90      283  |   +2.07  182 |   +0.83  709 |  +22.32  132 |  Indiana
 237  Isaiah Denis              =  +2.87      113  |   +1.47  412 |   +1.40  326 |  +21.30  153 |  North Carolina
 238  KJ Lewis                  =  +2.86      275  |   +1.26  524 |   +1.60  226 |  +18.47  247 |  Southern California
 239  Josh Hubbard              =  +2.86      324  |   +1.82  255 |   +1.04  551 |  +11.52  625 |  Mississippi St.
 240  Jason Crowe Jr            =  +2.85      315  |   +1.95  204 |   +0.91  649 |  +19.57  211 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Evan Ipsaro               =  +2.85      210  |   +1.76  286 |   +1.09  511 |  +15.12  400 |  Miami (OH)
 242  Dior Johnson              =  +2.85      328  |   +1.94  210 |   +0.91  646 |   +9.81  737 |  UCF
 243  Jasper Johnson            =  +2.84      159  |   +1.01  696 |   +1.83  153 |  +15.74  364 |  Oregon
 244  Jeremiah Wilkinson        =  +2.84      194  |   +0.62 1021 |   +2.22   68 |  +21.20  155 |  Arkansas
 245  Jakai Newton              =  +2.83      298  |   +0.65  985 |   +2.18   71 |   +6.85  950 |  UMass Lowell
 246  Kenny Noland              =  +2.83      136  |   +0.86  817 |   +1.97  117 |  +18.02  269 |  Michigan
 247  Aiden Sherrell            =  +2.83      289  |   +1.85  238 |   +0.98  594 |  +23.48  101 |  Indiana
 248  Malik Presley             =  +2.82      133  |   +1.39  455 |   +1.43  306 |  +24.93   75 |  George Mason
 249  Mike McNair, Jr.          =  +2.81      284  |   +2.32  121 |   +0.50 1054 |   +8.32  843 |  Maryland
 250  Mason Williams            =  +2.81      191  |   +2.11  168 |   +0.70  835 |  +14.67  420 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Benjamin Bill             =  +2.80      273  |   +2.23  139 |   +0.57  970 |  +14.20  446 |  St. Bonaventure
 252  Silas Demary Jr.          =  +2.79      268  |   +1.78  279 |   +1.01  571 |  +15.23  394 |  UConn
 253  Efrem Johnson             =  +2.78      186  |   +2.11  167 |   +0.67  869 |  +17.26  307 |  Virginia Tech
 254  Robert Miller III         =  +2.77      183  |   +1.59  352 |   +1.18  461 |  +25.85   61 |  Miami (FL)
 255  Latrell Allmond           =  +2.76      138  |   +1.25  531 |   +1.51  266 |  +25.50   65 |  Oklahoma St.
 256  Aidan Mahaney             =  +2.75      184  |   +2.09  173 |   +0.66  876 |  +18.29  257 |  UC Santa Barbara
 257  Jacobe Coleman            =  +2.75      245  |   +0.70  936 |   +2.05   97 |   +2.39 1349 |  Sam Houston
 258  Connor May                =  +2.75      141  |   +0.87  809 |   +1.88  145 |  +10.81  664 |  Yale
 259  Kellen Thames             =  +2.75      229  |   +1.02  682 |   +1.72  187 |  +16.91  327 |  Saint Louis
 260  Isaac Carr                =  +2.75      257  |   +1.26  522 |   +1.48  279 |  +16.12  351 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Shaun Arnold              =  +2.74      186  |   +1.07  643 |   +1.67  201 |  +15.02  409 |  Tennessee Tech
 262  George Kimble III         =  +2.73      165  |   +1.53  382 |   +1.20  437 |  +18.55  241 |  Auburn
 263  Gavin Walsh               =  +2.73      282  |   +2.67   65 |   +0.06 1577 |  +11.68  613 |  UNCW
 264  Armoni Zeigler            =  +2.72      341  |   +1.13  607 |   +1.59  231 |  +14.67  419 |  Boston College
 265  Ilias Kamardine           =  +2.71      249  |   +0.08 1573 |   +2.63   32 |  +18.76  231 |  Ole Miss
 266  Daniel Culberson          =  +2.71      123  |   +1.44  425 |   +1.26  399 |  +13.45  487 |  CSUN
 267  Chance Gladden            =  +2.70      243  |   +3.60   13 |   -0.90 2600 |  +14.45  435 |  San Diego St.
 268  Tomislav Buljan           =  +2.70      232  |   +2.12  164 |   +0.58  964 |  +10.56  687 |  Maryland
 269  Taj DeGourville           =  +2.69      171  |   +1.38  463 |   +1.32  373 |  +20.78  166 |  Nebraska
 270  Isaiah West               =  +2.69      209  |   +0.28 1352 |   +2.41   50 |   +9.59  755 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Taylen Kinney             =  +2.69      263  |   +1.47  408 |   +1.22  425 |  +18.44  248 |  Kansas
 272  Xaivian Lee               =  +2.69      224  |   +0.16 1477 |   +2.53   41 |  +14.64  425 |  Gonzaga
 273  Martin Carrere            =  +2.69      107  |   +1.55  372 |   +1.14  482 |  +31.44   12 |  Virginia
 274  Trent Perry               =  +2.68      275  |   +0.22 1416 |   +2.46   45 |  +20.88  165 |  UCLA
 275  Christian Bliss           =  +2.67      211  |   +0.57 1066 |   +2.11   84 |  +14.63  427 |  Stanford
 276  Luigi Suigo               =  +2.67      228  |   +0.87  807 |   +1.80  158 |  +11.93  593 |  Villanova
 277  Gabriel Pozzato           =  +2.67      193  |   +1.92  219 |   +0.74  789 |  +19.93  196 |  Xavier
 278  Karson Templin            =  +2.67      230  |   +1.88  231 |   +0.78  749 |  +23.23  106 |  Utah St.
 279  Anthony Felesi            =  +2.66      268  |   +0.31 1317 |   +2.35   59 |  +17.75  289 |  Oklahoma St.
 280  Isaac Williams            =  +2.66      236  |   +0.90  783 |   +1.76  175 |  +17.85  281 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  John Blackwell            =  +2.66      284  |   +0.70  939 |   +1.96  120 |  +15.07  405 |  Duke
 282  Keitenn Bristow           =  +2.65      147  |   +1.22  547 |   +1.43  312 |  +16.93  326 |  Alabama
 283  Brian Carter Jr.          =  +2.65      256  |   +1.26  527 |   +1.39  328 |   +4.84 1127 |  William & Mary
 284  Matas Deniusas            =  +2.64      217  |   +1.72  298 |   +0.92  631 |  +19.79  201 |  Rhode Island
 285  Sebastian Wilkins         =  +2.64      174  |   +0.97  722 |   +1.67  204 |  +18.19  261 |  Duke
 286  Brooks Bahr               =  +2.64      150  |   +1.65  329 |   +0.99  583 |  +18.54  242 |  BYU
 287  Wes Enis                  =  +2.64      327  |   +2.18  153 |   +0.46 1093 |   +8.61  831 |  Creighton
 288  Kamai Samuels             =  +2.63      220  |   +2.02  195 |   +0.61  920 |  +13.96  462 |  Tennessee Tech
 289  Eduardo Klafke            =  +2.63      301  |   +2.76   52 |   -0.13 1816 |  +13.98  459 |  Butler
 290  Alex Samodurov            =  +2.63      109  |   +1.15  589 |   +1.48  284 |  +21.69  148 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Pavle Nikolic             =  +2.62      151  |   +0.69  951 |   +1.93  128 |  +24.56   82 |  Murray St.
 292  Chris Tadjo               =  +2.62      195  |   +0.72  916 |   +1.90  139 |  +15.37  385 |  Santa Clara
 293  Kingston Tosi             =  +2.61      263  |   +1.36  469 |   +1.25  409 |  +22.10  136 |  Utah St.
 294  Will Hornseth             =  +2.60      262  |   +2.04  186 |   +0.56  977 |  +23.99   94 |  Utah St.
 295  Carmelo Pacheco           =  +2.60      198  |   +2.96   35 |   -0.36 2079 |  +12.08  582 |  UCF
 296  Ismaila Diagne            =  +2.60      205  |   +1.39  452 |   +1.21  429 |  +10.91  660 |  San Francisco
 297  Cole Franklin             =  +2.60      208  |   +1.31  502 |   +1.29  385 |  +10.98  654 |  North Texas
 298  Benjamin Ahmed            =  +2.59      122  |   +0.98  715 |   +1.61  225 |  +27.26   45 |  Oklahoma St.
 299  Riley Allenspach          =  +2.58      121  |   +2.50   92 |   +0.08 1540 |  +23.88   97 |  Cincinnati
 300  Adam Olsen                =  +2.58      209  |   +1.28  514 |   +1.30  381 |  +16.07  353 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Christian Collins         =  +2.58      162  |   +1.22  545 |   +1.36  354 |  +20.55  173 |  Southern California
 302  Arden Conyers             =  +2.58      163  |   +1.42  436 |   +1.16  470 |  +17.75  288 |  Charlotte
 303  Jordan Pope               =  +2.57      272  |   +1.69  307 |   +0.88  670 |  +17.76  287 |  Texas A&M
 304  Jayden Reid               =  +2.57      347  |   +1.53  384 |   +1.04  553 |   +6.23 1008 |  Memphis
 305  Ege Demir                 =  +2.56      173  |   +1.22  543 |   +1.34  362 |  +15.64  370 |  Duquesne
 306  Jackson McAndrew          =  +2.56      193  |   +2.62   72 |   -0.06 1719 |  +13.33  494 |  Creighton
 307  Talis Soulhac             =  +2.55      255  |   +0.64  991 |   +1.91  136 |  +21.95  139 |  Murray St.
 308  Kayden Mingo              =  +2.55      287  |   +1.57  357 |   +0.98  592 |  +13.96  461 |  Baylor
 309  Kolby King                =  +2.55      160  |   +1.71  304 |   +0.84  705 |  +17.87  279 |  Auburn
 310  Fredrick King             =  +2.54      128  |   +1.94  213 |   +0.61  930 |  +14.91  410 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Rubén Prey                =  +2.54      290  |   +1.01  691 |   +1.53  256 |  +19.05  223 |  St. John's (NY)
 312  London Jemison            =  +2.54      158  |   +2.59   76 |   -0.05 1712 |  +17.27  306 |  Alabama
 313  Blake Harper              =  +2.54      266  |   +1.93  215 |   +0.61  929 |  +11.67  614 |  VCU
 314  Jahari Long               =  +2.53      257  |   +0.75  896 |   +1.77  168 |  +14.06  456 |  Wichita St.
 315  Semaj Stampley            =  +2.53      176  |   +2.97   34 |   -0.45 2161 |  +13.96  463 |  South Dakota St.
 316  Gavin Ward                =  +2.52      234  |   +1.80  267 |   +0.72  814 |   +4.98 1115 |  William & Mary
 317  Damari Wheeler-Thomas     =  +2.52      300  |   +2.11  166 |   +0.41 1151 |  +11.10  643 |  Boise St.
 318  Kristian Payne            =  +2.52      123  |   +0.81  856 |   +1.71  189 |  +14.30  442 |  CSU Bakersfield
 319  DeWayne Brown II          =  +2.52      274  |   +0.43 1191 |   +2.09   87 |  +11.40  630 |  Tennessee
 320  Kahmare Holmes            =  +2.51      167  |   +1.81  258 |   +0.70  837 |  +22.40  131 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Paul McNeil, Jr.          =  +2.51      316  |   +2.17  155 |   +0.34 1226 |  +14.72  415 |  NC State
 322  Torey Alston              =  +2.49      216  |   +3.32   21 |   -0.83 2552 |  +14.64  426 |  VCU
 323  Vangelis Zougris          =  +2.48      308  |   +2.56   83 |   -0.08 1749 |  +11.60  617 |  Saint Mary's (CA)
 324  Jared Turner              =  +2.47      223  |   +1.66  320 |   +0.81  733 |  +11.61  616 |  Old Dominion
 325  Eemeli Yalaho             =  +2.47      157  |   +2.28  128 |   +0.19 1407 |  +19.76  204 |  NC State
 326  Tru Washington            =  +2.47      312  |   +1.10  621 |   +1.37  348 |  +12.96  518 |  Xavier
 327  Landen Joseph             =  +2.47      238  |   +1.02  688 |   +1.45  295 |  +10.50  694 |  Dayton
 328  Tom Koppens               =  +2.46      209  |   +2.22  142 |   +0.24 1354 |   +8.71  824 |  CSU Bakersfield
 329  Myles Colvin              =  +2.45      184  |   +1.37  468 |   +1.09  514 |  +18.19  260 |  Cincinnati
 330  Kamrin Oriol              =  +2.45      140  |   +1.65  327 |   +0.80  738 |  +17.09  317 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Jalen Reece               =  +2.45      147  |   +1.10  626 |   +1.35  356 |  +25.33   66 |  Texas A&M
 332  Parker Gerrits            =  +2.44      229  |   +1.38  456 |   +1.06  544 |  +17.03  320 |  Wyoming
 333  Joe Sterling              =  +2.43      137  |   +1.59  355 |   +0.85  702 |  +28.38   32 |  Texas
 334  Nick Dorn                 =  +2.42      209  |   +1.16  585 |   +1.26  401 |  +23.83   98 |  Miami (FL)
 335  Garwey Dual               =  +2.42      156  |   +1.64  335 |   +0.78  761 |  +11.88  600 |  Syracuse
 336  Chris Johnson             =  +2.42      241  |   +1.90  230 |   +0.52 1024 |  +19.29  217 |  Oregon St.
 337  Jacob Patrick             =  +2.41       97  |   +1.50  401 |   +0.92  629 |  +24.46   84 |  SMU
 338  Trey Parker               =  +2.41      209  |   +0.46 1156 |   +1.95  124 |  +15.27  390 |  Seton Hall
 339  Darin Smith, Jr.          =  +2.40      169  |   +2.43  105 |   -0.02 1666 |  +16.37  343 |  Rutgers
 340  Renars Sondors            =  +2.40      138  |   +2.35  109 |   +0.05 1591 |  +19.92  198 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Darrion Williams          =  +2.40      225  |   +1.46  416 |   +0.94  617 |  +18.67  235 |  Texas Tech
 342  Jonah Hinton              =  +2.40      266  |   +1.72  300 |   +0.68  847 |  +17.29  304 |  Rhode Island
 343  Chance Westry             =  +2.40      194  |   +1.36  470 |   +1.03  558 |  +17.89  277 |  Xavier
 344  Dylan Grant               =  +2.39      192  |   +0.73  910 |   +1.65  212 |  +15.27  391 |  Charlotte
 345  Mason Bendinger           =  +2.38      155  |   +2.07  179 |   +0.31 1265 |  +13.18  505 |  Western Mich.
 346  Mackenzie Mgbako          =  +2.38      277  |   +0.54 1086 |   +1.84  151 |  +17.76  286 |  Texas A&M
 347  Jaylon Dean-Vines         =  +2.38      163  |   +1.27  519 |   +1.11  498 |  +13.34  492 |  McNeese
 348  Kalek House               =  +2.37      219  |   +0.80  859 |   +1.57  240 |  +14.06  455 |  Xavier
 349  Ryan Moesch               =  +2.37      249  |   +1.28  518 |   +1.09  512 |  +12.54  551 |  Syracuse
 350  Divine Ugochukwu          =  +2.37      211  |   +0.59 1047 |   +1.77  167 |  +22.83  116 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Lateef Patrick Jr         =  +2.36      305  |   +3.04   28 |   -0.68 2411 |  +11.31  633 |  Fordham
 352  Christian Gurdak          =  +2.35      199  |   +2.18  150 |   +0.17 1435 |  +12.74  534 |  Rutgers
 353  Kyan Evans                =  +2.35      299  |   +1.47  409 |   +0.88  671 |  +11.53  624 |  Minnesota
 354  Josiah Lake II            =  +2.34      302  |   +1.66  319 |   +0.68  851 |  +17.44  299 |  Oregon St.
 355  Felix Kossaras            =  +2.34      210  |   +0.70  938 |   +1.64  216 |  +24.78   78 |  George Washington
 356  Gavin Sykes               =  +2.34      234  |   +0.91  776 |   +1.43  311 |  +14.34  440 |  TCU
 357  Davion Thompson           =  +2.34      268  |   +2.15  160 |   +0.19 1410 |  +14.48  432 |  Arkansas
 358  Aziz Olajuwon             =  +2.33      253  |   +1.68  312 |   +0.65  884 |  +10.92  658 |  Stanford
 359  Ben Roseborough           =  +2.33      243  |   +1.93  218 |   +0.40 1157 |  +10.52  691 |  Towson
 360  Andrija Grbovic           =  +2.33      133  |   +0.95  750 |   +1.38  335 |  +21.09  158 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  DeShawn Harris-Smith      =  +2.33      298  |   +0.90  789 |   +1.44  305 |   +7.66  892 |  Delaware
 362  Alvaro Folgueiras         =  +2.33      256  |   +2.09  172 |   +0.24 1355 |   +9.44  770 |  Louisville
 363  Baraka Okojie             =  +2.32      270  |   +0.47 1154 |   +1.85  148 |  +16.46  340 |  George Mason
 364  Ousmane Ndiaye            =  +2.32      162  |   +1.81  263 |   +0.51 1038 |  +13.27  497 |  Kentucky
 365  Jalen Haynes              =  +2.31      293  |   +1.66  318 |   +0.65  887 |   +9.09  793 |  Southern Ill.
 366  Franck Kepnang            =  +2.31       91  |   -0.10 1772 |   +2.41   55 |  +19.46  214 |  Kentucky
 367  Jalen Cox                 =  +2.31      137  |   +0.42 1204 |   +1.89  140 |  +24.26   87 |  Southern California
 368  Xavion Staton             =  +2.31      246  |   +2.08  176 |   +0.22 1372 |  +19.07  221 |  Oregon St.
 369  Keyshuan Tillery          =  +2.30      323  |   +1.94  207 |   +0.36 1209 |   +9.56  758 |  Charlotte
 370  Roko Prkačin              =  +2.30      247  |   +1.64  334 |   +0.66  877 |  +12.58  547 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Kash Polk                 =  +2.29      166  |   +0.85  830 |   +1.45  294 |   +7.00  937 |  Jacksonville St.
 372  Kam Williams              =  +2.29      129  |   +0.40 1225 |   +1.90  138 |  +13.08  509 |  Kentucky
 373  Blake Ellwein             =  +2.29       85  |   +0.86  814 |   +1.42  313 |  +21.94  140 |  South Dakota St.
 374  Antwane Daniels           =  +2.28      147  |   +0.19 1449 |   +2.09   85 |  +13.24  501 |  Kennesaw St.
 375  Dillan Shaw               =  +2.28      341  |   +1.36  472 |   +0.92  634 |  +14.07  453 |  Arizona St.
 376  Trent Lincoln             =  +2.27      140  |   +0.52 1108 |   +1.75  178 |  +23.14  108 |  TCU
 377  Matthew Willenborg        =  +2.25      231  |   +1.74  290 |   +0.50 1045 |  +10.05  722 |  Cal St. Fullerton
 378  Brayden Gross             =  +2.24      187  |   +2.51   91 |   -0.28 1975 |   +7.93  872 |  NIU
 379  RJ Keene                  =  +2.23       91  |   +1.35  479 |   +0.88  667 |  +24.12   90 |  NC State
 380  Elijah Fisher             =  +2.23      267  |   +1.20  560 |   +1.03  562 |  +12.61  545 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Zymicah Wilkins           =  +2.23      146  |   +2.98   33 |   -0.75 2481 |  +20.53  175 |  NC State
 382  Braden East               =  +2.23      125  |   +1.06  656 |   +1.17  466 |  +27.17   48 |  Houston
 383  Donovan Atwell            =  +2.23      224  |   +0.07 1585 |   +2.16   76 |  +17.48  297 |  Texas Tech
 384  RJ Smith                  =  +2.23      164  |   +0.38 1245 |   +1.85  149 |  +17.62  293 |  UC Santa Barbara
 385  Brenen Lorient            =  +2.23      237  |   +1.81  260 |   +0.41 1145 |  +16.13  350 |  West Virginia
 386  Mantas Juzenas            =  +2.22      378  |   +2.02  194 |   +0.20 1391 |   +9.89  734 |  Saint Mary's (CA)
 387  Nordin Kapic              =  +2.22      271  |   +1.46  417 |   +0.77  772 |   +3.27 1280 |  Campbell
 388  Drew Fielder              =  +2.22      215  |   +2.21  144 |   +0.01 1629 |   +8.22  853 |  Alabama
 389  Elijah Crawford           =  +2.21      295  |   +1.44  426 |   +0.76  778 |  +10.41  698 |  Villanova
 390  Tyler Betsey              =  +2.20      283  |   +2.03  191 |   +0.17 1432 |  +12.31  568 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Sebastian Rancik          =  +2.20      305  |   +2.55   85 |   -0.35 2057 |  +16.85  329 |  Florida St.
 392  Jahnathan Lamothe         =  +2.20      220  |   +0.75  894 |   +1.44  298 |  +10.76  667 |  UNCW
 393  Marcus Millender          =  +2.20      281  |   +1.85  239 |   +0.34 1224 |   +9.10  792 |  Georgia
 394  Jordan Ross               =  +2.18      253  |   +1.48  404 |   +0.70  832 |   +9.35  774 |  California
 395  Aleksas Bieliauskas       =  +2.18      217  |   +0.43 1197 |   +1.76  176 |  +14.69  417 |  South Carolina
 396  Jaden Henley              =  +2.18      285  |   +0.02 1631 |   +2.16   78 |  +13.17  506 |  Grand Canyon
 397  Josiah Moseley            =  +2.18      145  |   -0.43 2166 |   +2.61   33 |  +25.16   69 |  Texas Tech
 398  Layne Taylor              =  +2.17      345  |   +1.13  602 |   +1.04  552 |   +7.86  878 |  Arkansas St.
 399  Zayden High               =  +2.17      270  |   +0.88  800 |   +1.29  387 |  +15.19  397 |  South Fla.
 400  Khaden Bennett            =  +2.17      260  |   +1.56  364 |   +0.61  922 |  +15.47  381 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Emmanuel Manyuon          =  +2.17      280  |   +0.12 1526 |   +2.05   98 |   +9.43  771 |  Marshall
 402  Josh Scovens              =  +2.17      353  |   +1.18  574 |   +0.99  586 |  +13.69  476 |  Davidson
 403  Bryson Tiller             =  +2.16      273  |   +1.06  652 |   +1.10  501 |  +18.36  253 |  Missouri
 404  Andrew Phillips           =  +2.16      172  |   +1.87  234 |   +0.30 1283 |  +23.19  107 |  George Washington
 405  Kaspar Sepp               =  +2.16      220  |   +1.32  498 |   +0.84  708 |   +8.87  812 |  Cornell
 406  Mading Kuany              =  +2.16       97  |   +0.76  891 |   +1.40  325 |  +18.68  234 |  Georgia
 407  CJ Worsham                =  +2.15      157  |   +1.64  330 |   +0.51 1035 |   +6.11 1023 |  A&M-Corpus Christi
 408  Christian Brown           =  +2.15       80  |   +1.16  586 |   +1.00  580 |  +30.86   18 |  Ole Miss
 409  Jahari Williamson         =  +2.15      272  |   +0.83  840 |   +1.32  370 |   +6.98  941 |  Pepperdine
 410  Ari Fulton                =  +2.15      263  |   +1.12  615 |   +1.03  560 |  +13.65  479 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Braden Hausen             =  +2.15      255  |   +0.66  981 |   +1.49  277 |  +15.28  388 |  High Point
 412  Jeremiah Anderson         =  +2.15      204  |   +0.99  710 |   +1.16  473 |   +5.36 1081 |  Merrimack
 413  Jordan Frison             =  +2.14      231  |   +1.91  226 |   +0.23 1363 |  +13.27  498 |  Wichita St.
 414  Enel St. Bernard          =  +2.14      225  |   +1.33  489 |   +0.81  732 |   +1.68 1421 |  Sam Houston
 415  Logan Carey               =  +2.14      167  |   +1.13  597 |   +1.00  575 |  +12.32  566 |  Saint Joseph's
 416  Michael Cooper            =  +2.14      266  |   +1.61  344 |   +0.52 1019 |   +8.25  849 |  California
 417  Marcus Spears Jr.         =  +2.14      222  |   +0.63 1009 |   +1.50  270 |  +22.78  120 |  Texas
 418  Cam Hutson                =  +2.13      169  |   +1.85  241 |   +0.28 1305 |  +18.63  239 |  Saint Louis
 419  Shon Abaev                =  +2.13      191  |   +0.94  754 |   +1.20  441 |  +21.89  142 |  Florida St.
 420  Leonardo Marangon         =  +2.13      165  |   +0.53 1095 |   +1.60  227 |  +13.08  510 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Bol Agu                   =  +2.13      206  |   +0.96  739 |   +1.17  468 |   +2.69 1318 |  FDU
 422  Caleb Williams            =  +2.12      219  |   +1.95  205 |   +0.18 1427 |  +16.81  330 |  Georgetown
 423  Jalen Stokes              =  +2.12      262  |   +0.99  711 |   +1.14  485 |   +7.70  888 |  UC Davis
 424  Jake Ensminger            =  +2.12      317  |   +0.62 1017 |   +1.50  273 |   +9.21  785 |  Santa Clara
 425  Ian Jackson               =  +2.12      291  |   +0.97  720 |   +1.14  479 |  +18.62  240 |  St. John's (NY)
 426  Gallagher Placide         =  +2.12      225  |   +0.91  775 |   +1.20  435 |  +17.37  303 |  Wake Forest
 427  Noah Taitz                =  +2.11      153  |   +0.78  872 |   +1.33  365 |   +3.15 1292 |  Lindenwood
 428  Zacch Wiggins             =  +2.11      277  |   +1.06  655 |   +1.05  545 |   +9.00  804 |  Old Dominion
 429  Isaiah Elohim             =  +2.11      231  |   +1.61  343 |   +0.49 1056 |  +15.08  403 |  Virginia Tech
 430  Jason Jakstys             =  +2.10       79  |   +1.55  367 |   +0.55  994 |  +36.28    3 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Gavin Placide             =  +2.10      326  |   +0.97  727 |   +1.13  487 |  +14.08  450 |  Wake Forest
 432  Jakub Nečas               =  +2.09      219  |   +1.24  535 |   +0.85  694 |  +16.86  328 |  South Carolina
 433  Tahj Staveskie            =  +2.09      215  |   +0.30 1334 |   +1.79  161 |  +11.73  610 |  Akron
 434  Evan Sterck               =  +2.09      202  |   +1.41  442 |   +0.68  844 |   -3.77 1954 |  Jacksonville
 435  Elias Rapieque            =  +2.09      145  |   -0.19 1878 |   +2.28   65 |  +10.06  721 |  Loyola Chicago
 436  Andrea Holden             =  +2.09      240  |   +1.09  629 |   +1.00  579 |  +12.70  537 |  Wright St.
 437  Quel'Ron House            =  +2.09      210  |   +1.37  465 |   +0.71  820 |  +17.38  302 |  Texas St.
 438  Yanis Bamba               =  +2.08      161  |   -0.34 2053 |   +2.42   49 |   +3.13 1295 |  Maine
 439  Decarl Payne              =  +2.08       89  |   +0.99  712 |   +1.10  504 |  +19.81  200 |  ETSU
 440  Eric Dibami               =  +2.08      142  |   +1.03  672 |   +1.05  548 |  +18.14  263 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Zaide Lowery              =  +2.07      165  |   -0.17 1859 |   +2.25   66 |  +12.38  562 |  Dayton
 442  Bryson Howard             =  +2.06       78  |   +0.58 1057 |   +1.48  282 |  +24.70   79 |  Duke
 443  Finley Bizjack            =  +2.06      249  |   +1.04  668 |   +1.02  564 |  +15.55  377 |  West Virginia
 444  Maper Maker               =  +2.05       94  |   +2.26  134 |   -0.20 1895 |  +24.33   86 |  Arkansas
 445  Christian Hammond         =  +2.04      234  |   +2.13  163 |   -0.09 1764 |  +15.86  359 |  NC State
 446  Jacob Lanier              =  +2.03      101  |   +1.07  642 |   +0.96  604 |  +27.50   41 |  Nebraska
 447  Derwin Hodge              =  +2.03      136  |   +0.90  790 |   +1.13  486 |   +7.20  927 |  South Carolina St.
 448  Caleb Williams            =  +2.03      161  |   +1.73  297 |   +0.30 1276 |  +15.07  406 |  Auburn
 449  Isaiah Brown              =  +2.03      121  |   +1.32  500 |   +0.71  823 |  +17.02  323 |  Florida
 450  Zvonimir Ivisic           =  +2.03      115  |   +0.37 1251 |   +1.66  208 |  +27.25   46 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Dez White                 =  +2.02      142  |   +1.43  434 |   +0.60  936 |   +7.97  868 |  Temple
 452  Peyton Law                =  +2.02      195  |   +0.54 1091 |   +1.49  278 |   +9.24  780 |  South Alabama
 453  Alex Lloyd                =  +2.02       95  |   +1.46  415 |   +0.56  988 |  +25.11   71 |  Florida
 454  Brandon Lee               =  +2.02      268  |   +2.11  165 |   -0.10 1779 |   +8.92  810 |  James Madison
 455  David Douglas Jr.         =  +2.01      281  |   +2.46   99 |   -0.45 2167 |   +6.65  969 |  NIU
 456  Courterius Scott          =  +2.01      107  |   -0.01 1663 |   +2.01  106 |  +15.42  382 |  SFA
 457  Austin Rapp               =  +2.00      210  |   +1.44  427 |   +0.56  975 |  +10.20  710 |  Wisconsin
 458  Will Heimbrodt            =  +2.00      302  |   +0.19 1451 |   +1.81  157 |  +13.36  491 |  Seattle U
 459  Tristan Beckford          =  +1.99      235  |   +1.67  317 |   +0.33 1246 |   +7.49  906 |  Bowling Green
 460  Aleksa Milenkovic         =  +1.99      109  |   +1.08  639 |   +0.91  639 |   +9.53  763 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Jean Aranguren            =  +1.98      234  |   +1.33  491 |   +0.65  883 |  +21.08  159 |  George Washington
 462  Trey Green                =  +1.98      289  |   +2.10  170 |   -0.12 1798 |  +10.75  668 |  Saint Louis
 463  Barrington Hargress       =  +1.98      290  |   +0.95  743 |   +1.02  565 |   +7.20  926 |  Colorado
 464  ROBBIE.AVILA              =  +1.98      109  |   +1.65  325 |   +0.32 1252 |  +13.89  467 |  TCU
 465  Sekou Konneh              =  +1.98      189  |   +1.88  232 |   +0.10 1522 |  +12.12  578 |  San Diego
 466  Legend Smiley             =  +1.98      261  |   +2.54   88 |   -0.56 2298 |  +17.87  278 |  Oregon St.
 467  Brett Decker Jr.          =  +1.98      231  |   +1.69  311 |   +0.29 1297 |  +17.02  321 |  Baylor
 468  Eric Mahaffey             =  +1.97      166  |   +0.70  944 |   +1.27  395 |  +15.78  363 |  Cincinnati
 469  Mekhi Wallace             =  +1.96       85  |   +1.06  654 |   +0.91  648 |   +6.51  975 |  A&M-Corpus Christi
 470  Sam Hughes                =  +1.96      307  |   +0.75  898 |   +1.21  434 |   +3.95 1214 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Jake Fiegen               =  +1.96      319  |   +0.21 1429 |   +1.75  179 |   +9.80  738 |  Villanova
 472  Azavier Robinson          =  +1.95      177  |   +2.35  111 |   -0.40 2103 |  +21.83  143 |  UCLA
 473  Austin Maurer             =  +1.95      251  |   -0.59 2323 |   +2.53   39 |   +9.21  784 |  Stanford
 474  Imanuel Zorgvol           =  +1.95      172  |   +0.52 1111 |   +1.43  309 |   +2.60 1326 |  Hofstra
 475  Jayden Thomas             =  +1.95      129  |   +1.02  677 |   +0.92  628 |   +6.46  981 |  North Dakota
 476  Martin Kalu               =  +1.94      206  |   +1.30  504 |   +0.64  895 |   +6.28  999 |  Col. of Charleston
 477  Caleb Sanders             =  +1.94      288  |   +2.30  125 |   -0.36 2069 |   +8.08  861 |  Tennessee Tech
 478  PJ Haggerty               =  +1.94      291  |   +0.24 1389 |   +1.70  193 |  +13.03  514 |  Texas A&M
 479  Rueben Chinyelu           =  +1.94      234  |   +2.48   94 |   -0.54 2269 |  +12.91  522 |  Florida
 480  C.J. Cox                  =  +1.94      282  |   +2.34  114 |   -0.40 2112 |   +6.76  963 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Roman Siulepa             =  +1.94      138  |   +0.25 1380 |   +1.69  197 |  +21.44  150 |  Ole Miss
 482  Jackson Fields            =  +1.94      260  |   +1.84  244 |   +0.09 1529 |   +9.68  747 |  Georgia Tech
 483  Tylik Weeks               =  +1.94      306  |   +0.91  774 |   +1.02  567 |   +5.76 1051 |  Memphis
 484  Lino Mark                 =  +1.93      244  |   +1.80  268 |   +0.13 1480 |  +10.85  662 |  Rutgers
 485  Owen Foxwell              =  +1.93      293  |   +0.96  731 |   +0.97  598 |   +7.52  903 |  Wisconsin
 486  Kalu Anya                 =  +1.93      137  |   +0.34 1274 |   +1.58  235 |  +20.67  169 |  Virginia
 487  ZZ Clark                  =  +1.92      204  |   +1.14  595 |   +0.78  751 |   +4.40 1171 |  William & Mary
 488  Justin Neely              =  +1.92      167  |   +2.58   80 |   -0.66 2401 |  +10.67  672 |  Colorado
 489  Bobby Durkin              =  +1.92      251  |   +1.05  658 |   +0.87  682 |  +12.04  586 |  Minnesota
 490  Arminas Vilkas            =  +1.92      204  |   +1.20  565 |   +0.72  817 |   +8.66  828 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Dominic Eason             =  +1.91      185  |   +1.09  630 |   +0.82  720 |  +14.28  444 |  Lamar University
 492  Preston Squire            =  +1.91      225  |   +0.31 1316 |   +1.60  228 |   +7.78  883 |  Bowling Green
 493  Reed Bailey               =  +1.91      123  |   +0.36 1259 |   +1.55  249 |  +22.51  130 |  St. John's (NY)
 494  Brigham Rogers            =  +1.90      296  |   +0.11 1540 |   +1.79  162 |  +19.71  205 |  Murray St.
 495  Miles Byrd                =  +1.90      320  |   +0.17 1472 |   +1.73  185 |   +9.00  805 |  Providence
 496  Max Weisbrod              =  +1.89      303  |   +3.76    7 |   -1.86 3144 |   +5.82 1045 |  NIU
 497  Jayden Jones              =  +1.89      169  |   -0.08 1752 |   +1.97  116 |   +2.15 1376 |  Tennessee St.
 498  Jarin Stevenson           =  +1.89      231  |   +0.62 1024 |   +1.27  394 |   +8.80  816 |  North Carolina
 499  Denzel Aberdeen           =  +1.89      271  |   +1.86  235 |   +0.02 1616 |  +10.91  659 |  Florida
 500  Jaxon Kohler              =  +1.88      242  |   +2.24  136 |   -0.36 2070 |  +12.69  541 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Jaden Bailes              =  +1.87      172  |   +0.81  851 |   +1.06  542 |  +15.37  384 |  Seattle U
 502  Justin Pippen             =  +1.87      278  |   +1.92  221 |   -0.05 1702 |   +9.59  756 |  Ohio St.
 503  Billy Richmond III        =  +1.87      313  |   +1.39  453 |   +0.48 1070 |  +11.93  592 |  Arkansas
 504  Cameron Williams          =  +1.86       79  |   +0.55 1082 |   +1.31  378 |  +26.68   51 |  Duke
 505  Ilija Milijasevic         =  +1.86      252  |   +1.23  536 |   +0.63  904 |  +11.59  620 |  Wright St.
 506  Thomas Bassong            =  +1.86      211  |   +0.75  904 |   +1.11  495 |  +12.38  563 |  Mississippi St.
 507  Junior County             =  +1.86      150  |   +1.42  435 |   +0.43 1121 |  +15.71  366 |  UConn
 508  Styles Phipps             =  +1.85      251  |   +0.33 1290 |   +1.52  259 |  +12.55  550 |  Nevada
 509  Fred Payne                =  +1.85      248  |   +2.84   41 |   -0.99 2685 |   +5.72 1055 |  Oregon
 510  Jaden Toombs              =  +1.85      273  |   +1.57  359 |   +0.28 1307 |  +14.82  412 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Braden Pierce             =  +1.84      177  |   +0.48 1142 |   +1.36  351 |   +9.08  795 |  Col. of Charleston
 512  Amani Hansberry           =  +1.84      292  |   +2.16  157 |   -0.32 2036 |  +12.93  521 |  Virginia Tech
 513  Aaron Bradshaw            =  +1.83      167  |   +0.42 1205 |   +1.41  320 |   +3.11 1298 |  Tennessee St.
 514  Tajh Ariza                =  +1.83      149  |   +0.69  957 |   +1.14  480 |   +7.13  933 |  Oregon
 515  Jaxon Prunty              =  +1.83      108  |   +1.23  539 |   +0.60  934 |   +8.61  832 |  Western Caro.
 516  Chris Howell              =  +1.83      161  |   +1.33  495 |   +0.50 1051 |  +13.72  473 |  New Mexico
 517  Kobi Pearson              =  +1.82      123  |   +0.84  836 |   +0.99  587 |  +13.30  495 |  SFA
 518  Chris Davis Jr            =  +1.82      315  |   +1.79  272 |   +0.04 1599 |  +11.73  611 |  South Fla.
 519  Anthony Ponga             =  +1.82      228  |   +1.52  390 |   +0.30 1275 |   +8.07  862 |  Cal St. Fullerton
 520  Koree Cotton              =  +1.82      245  |   +0.23 1396 |   +1.59  234 |  +15.66  368 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Ofri Naveh                =  +1.82      253  |   +0.98  716 |   +0.84  707 |   +3.70 1233 |  Middle Tenn.
 522  Khadim Mboup              =  +1.82      173  |   +0.25 1378 |   +1.57  241 |  +14.00  458 |  BYU
 523  Zach Philipkoski          =  +1.82      286  |   +1.52  388 |   +0.29 1290 |  +12.07  583 |  St. Bonaventure
 524  Hudson Greer              =  +1.82      192  |   +0.27 1355 |   +1.54  250 |   +9.74  742 |  Creighton
 525  DANIEL.JAMES              =  +1.81      112  |   +0.64  998 |   +1.17  464 |  +11.11  642 |  Central Conn. St.
 526  Blue Cain                 =  +1.81      317  |   +0.97  725 |   +0.84  704 |   +7.44  913 |  Georgia
 527  Denton Forsythe           =  +1.81      117  |   +0.71  923 |   +1.10  503 |  +16.39  342 |  Tulsa
 528  Curtis Givens III         =  +1.81      103  |   +0.53 1096 |   +1.28  391 |  +18.12  265 |  Ohio St.
 529  Magoon Gwath              =  +1.81      186  |   -0.11 1792 |   +1.92  134 |  +17.58  295 |  DePaul
 530  Dominick Stewart          =  +1.81      292  |   +1.03  673 |   +0.78  760 |   +6.34  990 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Terrence Hill Jr.         =  +1.81      263  |   -0.02 1676 |   +1.83  155 |  +10.64  675 |  Tennessee
 532  Jax Kerr                  =  +1.80      150  |   +1.64  336 |   +0.17 1438 |  +18.38  251 |  Saint Louis
 533  Rakim Chaney              =  +1.80      276  |   +0.86  818 |   +0.94  616 |   +4.44 1167 |  Valparaiso
 534  KJ Younger                =  +1.80      165  |   +0.41 1212 |   +1.39  332 |  +18.13  264 |  Texas St.
 535  Jahmere Tripp             =  +1.80      196  |   +1.64  333 |   +0.16 1456 |  +17.79  284 |  Rhode Island
 536  Patton Pinkins            =  +1.80      236  |   +0.51 1118 |   +1.29  388 |  +17.94  274 |  Ole Miss
 537  Trent Perry               =  +1.80      126  |   +2.32  119 |   -0.53 2259 |  +18.15  262 |  Kansas
 538  Connor Igoe               =  +1.79      293  |   -0.23 1937 |   +2.03  102 |   +7.50  905 |  Columbia
 539  Jaland Lowe               =  +1.79      343  |   +2.08  177 |   -0.28 1981 |  +12.53  552 |  Georgetown
 540  Elzie Harrington          =  +1.79      257  |   +1.26  523 |   +0.53 1011 |  +11.85  603 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Derin Saran               =  +1.79      306  |   +2.64   66 |   -0.85 2567 |   +6.25 1005 |  Richmond
 542  Fawaz "Tacko" Ifaola      =  +1.79      159  |   +1.90  227 |   -0.11 1794 |  +10.59  679 |  Fla. Atlantic
 543  Patrick Wessler           =  +1.79      283  |   +1.81  262 |   -0.02 1667 |   +9.66  749 |  UNCW
 544  Terry Copeland Jr.        =  +1.79      133  |   +0.12 1530 |   +1.67  200 |  +17.22  310 |  Seton Hall
 545  CJ Shaw                   =  +1.79      185  |   +0.63 1008 |   +1.15  474 |  +15.72  365 |  UC Santa Barbara
 546  Jasen Green               =  +1.78      170  |   +1.59  353 |   +0.19 1406 |   +8.39  840 |  Creighton
 547  Alex Steen                =  +1.78      165  |   +2.33  116 |   -0.56 2293 |  +18.97  226 |  Florida St.
 548  Jaden Brown               =  +1.78      119  |   +0.16 1482 |   +1.62  223 |  +12.66  542 |  Fairfield
 549  Jace Whiting              =  +1.77      218  |   +1.43  430 |   +0.33 1242 |  +10.36  702 |  UTEP
 550  Teodor Simic              =  +1.76      165  |   +0.87  804 |   +0.89  661 |   +6.50  976 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Brayden Fagbemi           =  +1.76       97  |   +0.22 1411 |   +1.54  253 |  +16.53  338 |  UC Davis
 552  Money Williams            =  +1.76      259  |   +1.35  480 |   +0.41 1144 |  +11.88  599 |  Boston College
 553  Shane Pendergrass         =  +1.76      150  |   +0.83  839 |   +0.93  625 |  +18.43  249 |  George Mason
 554  Mike Nwoko                =  +1.76      243  |   +0.50 1126 |   +1.26  404 |  +13.00  515 |  Xavier
 555  Grayson Grove             =  +1.76      200  |   +1.82  253 |   -0.07 1738 |  +12.86  527 |  Minnesota
 556  Tre Holloman              =  +1.75      259  |   +1.16  587 |   +0.59  950 |  +11.17  640 |  Grand Canyon
 557  Brant Byers               =  +1.75      221  |   +0.36 1253 |   +1.38  338 |  +10.21  709 |  Penn St.
 558  Zach Bleshoy              =  +1.74      223  |   +1.75  288 |   -0.01 1649 |   +7.55  897 |  Chattanooga
 559  Braydon Hawthorne         =  +1.74      147  |   +1.15  592 |   +0.60  938 |  +12.25  571 |  Kentucky
 560  Gregory Dunson Jr         =  +1.74      131  |   +1.29  510 |   +0.45 1107 |   +9.54  762 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Jake Wilkins              =  +1.74      234  |   +1.13  604 |   +0.61  924 |   +8.76  818 |  California
 562  Luke Ertel                =  +1.74      195  |   +1.31  503 |   +0.43 1124 |   +6.78  961 |  Purdue
 563  Nate Pickens              =  +1.74      155  |   +0.71  931 |   +1.03  559 |  +15.63  371 |  BYU
 564  Pharaoh Compton           =  +1.74      123  |   +1.69  309 |   +0.05 1595 |   +9.55  759 |  Oregon
 565  Malique Ewin              =  +1.73      199  |   +1.77  281 |   -0.04 1691 |   +6.25 1003 |  Oregon
 566  Dusty Stromer             =  +1.73      322  |   +1.22  553 |   +0.52 1026 |   +7.25  922 |  San Diego
 567  Marcus Johnson            =  +1.73      219  |   +1.54  377 |   +0.20 1399 |  +12.15  576 |  South Carolina
 568  Jonathan Barton           =  +1.73      165  |   -0.67 2403 |   +2.41   53 |  +10.49  695 |  Towson
 569  Chris Loofe               =  +1.73      193  |   +0.65  986 |   +1.08  518 |  +11.42  629 |  Tulsa
 570  Ben Waller                =  +1.73      137  |   +1.60  350 |   +0.13 1484 |   +5.33 1083 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Promis N'Landu            =  +1.72      186  |   +0.61 1025 |   +1.11  497 |  +21.91  141 |  George Washington
 572  Emmanuel Kanga            =  +1.72      189  |   +0.38 1247 |   +1.35  358 |  +16.35  345 |  George Mason
 573  Lefteris Liotopoulos      =  +1.72      177  |   +0.44 1179 |   +1.28  393 |  +18.25  259 |  St. John's (NY)
 574  Elisee Assui              =  +1.72      214  |   +1.37  466 |   +0.35 1214 |  +15.61  372 |  Florida St.
 575  Joey Chammaa              =  +1.72      343  |   +0.87  803 |   +0.85  700 |   +6.73  964 |  San Jose St.
 576  Ade Popoola               =  +1.72      245  |   +0.87  812 |   +0.86  690 |  +14.07  452 |  DePaul
 577  Nikola Dzepina            =  +1.72      294  |   +1.05  661 |   +0.68  860 |   +7.51  904 |  Washington
 578  Jaylen Lawal              =  +1.72      233  |   +0.57 1070 |   +1.15  475 |  +10.13  715 |  Tulsa
 579  Isaiah Henry              =  +1.72      308  |   +1.26  525 |   +0.46 1092 |   -2.55 1839 |  Queens (NC)
 580  Jimmy Oladokun Jr.        =  +1.72      245  |   +0.20 1444 |   +1.52  262 |   +7.55  898 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Dai Dai Ames              =  +1.71      213  |   +0.99  707 |   +0.72  815 |  +10.18  712 |  Tennessee
 582  Lamine Niang              =  +1.71       81  |   +0.47 1143 |   +1.24  415 |  +12.74  533 |  CSUN
 583  Iyran Francis Jr.         =  +1.71      182  |   +1.08  640 |   +0.64  894 |   +9.00  806 |  Louisiana Tech
 584  T.O. Barrett              =  +1.71      130  |   -0.35 2076 |   +2.06   93 |  +23.02  111 |  Vanderbilt
 585  Jacolb Fredson-Cole       =  +1.71      300  |   +1.78  278 |   -0.07 1739 |   +5.92 1035 |  Georgia St.
 586  Johan Munch               =  +1.71      177  |   +0.85  820 |   +0.85  696 |  +14.30  443 |  SMU
 587  Makaih Williams           =  +1.71      173  |   +1.12  612 |   +0.59  955 |  +15.92  358 |  Grand Canyon
 588  Ayden Evans               =  +1.70      235  |   +0.11 1538 |   +1.59  230 |   +1.17 1452 |  Maine
 589  Dorian Finister           =  +1.70      204  |   +0.02 1638 |   +1.68  198 |  +10.19  711 |  Charlotte
 590  RJ Johnson                =  +1.70      247  |   +0.32 1300 |   +1.37  347 |  +10.37  700 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Corey Stephenson          =  +1.70      237  |   -0.07 1730 |   +1.77  172 |  +16.68  332 |  Ole Miss
 592  DeMarcus Surratt          =  +1.70      201  |   +0.96  733 |   +0.74  796 |   +0.01 1561 |  Bellarmine
 593  Tristan Vukotic           =  +1.69      106  |   +1.22  554 |   +0.48 1075 |  +13.55  483 |  Rice
 594  Aleks Alston              =  +1.69      182  |   +0.77  886 |   +0.93  624 |   +8.34  842 |  UAB
 595  Peyton McCollum           =  +1.69      128  |   +1.90  229 |   -0.21 1902 |  +19.05  222 |  Iowa
 596  Skyy Clark                =  +1.69      327  |   +1.74  291 |   -0.05 1705 |  +16.98  324 |  LSU
 597  Micah Robinson            =  +1.69      335  |   +1.72  299 |   -0.03 1678 |  +11.80  606 |  TCU
 598  Isaia Howard              =  +1.69      220  |   +1.50  398 |   +0.18 1424 |  +12.00  589 |  Iowa
 599  Nolan Minessale           =  +1.68      184  |   -0.01 1665 |   +1.69  196 |  +19.13  219 |  Marquette
 600  Chase Thompson            =  +1.68      267  |   +0.62 1023 |   +1.06  535 |   +7.52  902 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Kameron Taylor            =  +1.68      286  |   +1.71  303 |   -0.03 1687 |  +15.58  375 |  Florida St.
 602  Jovan Milicevic           =  +1.67      277  |   +0.50 1127 |   +1.17  463 |  +12.69  539 |  Xavier
 603  Mekhi Mason               =  +1.67      329  |   +1.21  558 |   +0.46 1090 |   +7.16  931 |  San Jose St.
 604  Miro Little               =  +1.67      167  |   +0.64  994 |   +1.03  563 |  +15.40  383 |  UC Santa Barbara
 605  Ty Owens                  =  +1.67      237  |   +1.41  438 |   +0.25 1339 |   +9.02  798 |  Tennessee Tech
 606  Tavari Johnson            =  +1.67      264  |   +1.38  457 |   +0.28 1304 |   +5.41 1078 |  Col. of Charleston
 607  Will Felton               =  +1.67      187  |   +0.18 1452 |   +1.48  280 |  +10.06  720 |  N.C. A&T
 608  Efeosa Oliogu-Elabor      =  +1.66      208  |   +0.66  977 |   +1.00  577 |  +16.94  325 |  George Mason
 609  Ishan Sharma              =  +1.66      297  |   +1.73  293 |   -0.07 1742 |  +10.87  661 |  Saint Louis
 610  James Scott               =  +1.66      275  |   +1.22  542 |   +0.44 1115 |   +8.04  864 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Max Vanlaningham          =  +1.66      112  |   +0.23 1398 |   +1.43  308 |   +3.95 1213 |  Long Beach St.
 612  M.J. Wardlow              =  +1.66      146  |   +1.41  444 |   +0.25 1340 |  +14.05  457 |  Lamar University
 613  Filip Petkovski           =  +1.66      221  |   +0.66  975 |   +0.99  582 |   +7.46  911 |  UT Martin
 614  Sharron Young             =  +1.66      262  |   +0.47 1155 |   +1.19  448 |   +1.05 1463 |  Western Ky.
 615  Darius Bivins             =  +1.65      287  |   +1.17  580 |   +0.48 1067 |   +9.75  741 |  Saint Mary's (CA)
 616  Jakub Szumert             =  +1.65      233  |   +0.10 1553 |   +1.55  248 |  +16.31  347 |  SMU
 617  Braeden Smith             =  +1.65      354  |   +1.94  209 |   -0.30 2002 |  +11.81  605 |  Notre Dame
 618  Kaden Gumbs               =  +1.64      226  |   +0.91  777 |   +0.73  802 |  +19.53  212 |  Texas St.
 619  Kanon Catchings           =  +1.64      289  |   +0.40 1219 |   +1.24  412 |   +6.79  956 |  Georgia
 620  Ben Kopetzki              =  +1.64      281  |   +0.69  949 |   +0.95  611 |   +2.34 1354 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Massamba Diop             =  +1.64      222  |   +1.51  395 |   +0.13 1487 |  +11.83  604 |  Gonzaga
 622  Koren Johnson             =  +1.64      144  |   +0.25 1376 |   +1.38  337 |   +9.95  729 |  Portland St.
 623  Justin Nordin             =  +1.63      126  |   +0.21 1430 |   +1.42  314 |   +0.96 1469 |  Navy
 624  Giannos Xanthopoulos      =  +1.63       96  |   -0.49 2236 |   +2.12   82 |   +7.07  935 |  New Hampshire
 625  Juslin Bodo Bodo          =  +1.62      150  |   +1.14  594 |   +0.48 1074 |  +18.12  267 |  Baylor
 626  Mark Mitchell             =  +1.61      222  |   +1.54  379 |   +0.08 1552 |  +18.90  227 |  Missouri
 627  Cade Norris               =  +1.61      251  |   +1.90  228 |   -0.29 1996 |   +2.39 1347 |  Samford
 628  Jackson Keith             =  +1.61      216  |   +0.83  838 |   +0.77  769 |  +13.70  475 |  Davidson
 629  Aiden Argabright          =  +1.61      295  |   +0.78  881 |   +0.83  714 |   +6.31  993 |  Richmond
 630  Brewer Carruth            =  +1.61      111  |   -0.06 1716 |   +1.66  207 |   +4.35 1177 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Jaxson Thompson           =  +1.61      291  |   +1.53  386 |   +0.08 1546 |   +6.18 1013 |  Rice
 632  Nolan Adekunle            =  +1.61      242  |   +1.22  549 |   +0.38 1177 |  +18.31  255 |  Virginia
 633  Dominick Nelson           =  +1.60      259  |   +0.83  841 |   +0.78  766 |   +5.22 1095 |  Utah Valley
 634  Jalen Jackson             =  +1.60      332  |   +1.09  631 |   +0.51 1030 |  +10.58  683 |  Butler
 635  Matt Able                 =  +1.60      250  |   +1.72  301 |   -0.12 1802 |   +7.44  912 |  North Carolina
 636  Andrew Meadow             =  +1.59      230  |   +1.48  405 |   +0.12 1501 |   +4.68 1143 |  Oregon
 637  Ben Defty                 =  +1.59      178  |   +0.33 1286 |   +1.26  405 |  +17.78  285 |  Arizona St.
 638  BJ Plummer                =  +1.59      191  |   +0.06 1593 |   +1.53  254 |   -0.84 1645 |  North Florida
 639  Tahaad Pettiford          =  +1.59      212  |   +1.51  393 |   +0.08 1549 |  +12.03  587 |  Auburn
 640  Adrian Myers              =  +1.59      257  |   +0.49 1132 |   +1.09  506 |   +7.99  867 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Jelani Hamilton           =  +1.58      202  |   +1.87  233 |   -0.29 1989 |   +6.97  943 |  Fla. Atlantic
 642  Tyler Perkins             =  +1.58      321  |   -0.06 1715 |   +1.64  220 |   +8.10  860 |  Villanova
 643  Luke Wilson               =  +1.58      195  |   +0.96  734 |   +0.62  916 |  +10.95  655 |  Syracuse
 644  Austin Herro              =  +1.58      198  |   +1.40  445 |   +0.17 1437 |   +5.97 1032 |  St. Thomas (MN)
 645  Davante Hackett           =  +1.57      167  |   +0.72  920 |   +0.85  692 |  +12.31  567 |  Tennessee Tech
 646  Alex Mack                 =  +1.57      163  |   +0.02 1641 |   +1.56  245 |   -1.50 1724 |  Canisius
 647  Christian Jeffrey         =  +1.57      182  |   -0.44 2174 |   +2.01  111 |   +8.87  813 |  Loyola Chicago
 648  Ruben Dominguez           =  +1.57      191  |   -0.44 2179 |   +2.01  110 |  +15.98  356 |  Xavier
 649  Eetu Heinonen             =  +1.56      108  |   +0.13 1519 |   +1.44  304 |  +20.02  191 |  Davidson
 650  Joshua Dent               =  +1.56      374  |   +1.92  220 |   -0.36 2071 |   +8.73  821 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Jamari McDowell           =  +1.56      251  |   +2.18  151 |   -0.62 2360 |  +12.80  530 |  Wake Forest
 652  Ahmere Carson             =  +1.56      258  |   +1.06  653 |   +0.50 1046 |   -0.09 1577 |  Green Bay
 653  Dorian Grosber            =  +1.56      389  |   +1.03  675 |   +0.53 1013 |   +0.08 1553 |  Northeastern
 654  Sam Brown                 =  +1.56      319  |   +0.85  825 |   +0.71  825 |  +12.30  569 |  Davidson
 655  Xavier Edmonds            =  +1.56      244  |   +1.13  608 |   +0.43 1125 |  +13.48  486 |  TCU
 656  Fedor Zugic               =  +1.56      213  |   +0.44 1183 |   +1.12  492 |  +10.58  680 |  Santa Clara
 657  Amare Bynum               =  +1.56      318  |   +1.85  242 |   -0.29 1995 |   +8.81  815 |  Ohio St.
 658  Grant Randall             =  +1.55      282  |   +1.18  572 |   +0.38 1186 |   +7.68  890 |  Dayton
 659  CJ Brown                  =  +1.55      247  |   +0.62 1019 |   +0.93  622 |  +14.67  421 |  High Point
 660  Drayton Jones             =  +1.55      241  |   +0.82  844 |   +0.73  805 |  +12.80  529 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Colben Landrew            =  +1.55      256  |   +0.45 1166 |   +1.10  505 |  +11.49  628 |  UConn
 662  Jevon Hill                =  +1.55      209  |   +1.48  406 |   +0.07 1554 |   +9.22  782 |  San Diego
 663  Elyjah Freeman            =  +1.54      232  |   +0.71  925 |   +0.83  712 |  +22.29  133 |  Texas
 664  Cavin Holden              =  +1.54      236  |   +1.65  324 |   -0.11 1793 |   +1.46 1434 |  Montana St.
 665  Tyler Johnson             =  +1.54      224  |   +0.28 1347 |   +1.26  403 |  +12.71  536 |  Virginia Tech
 666  Chuck Bailey III          =  +1.54      239  |   +1.03  670 |   +0.51 1036 |   +9.15  788 |  Delaware
 667  Davion Hill               =  +1.54      219  |   +1.67  316 |   -0.12 1812 |   +9.28  777 |  San Diego
 668  Rikus Schulte             =  +1.54      177  |   +1.05  659 |   +0.49 1059 |  +12.95  520 |  Fordham
 669  Tariq Francis             =  +1.54      240  |   +1.42  437 |   +0.12 1492 |   +9.46  768 |  Rutgers
 670  Eli Herbert               =  +1.54      228  |   +1.56  365 |   -0.02 1660 |   +4.53 1158 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  King Grace                =  +1.54      184  |   +1.77  282 |   -0.23 1933 |  +11.75  609 |  Mississippi St.
 672  Alex Dickeson             =  +1.53      252  |   +0.96  735 |   +0.58  967 |   +7.76  884 |  Colorado
 673  Tyler Bike                =  +1.53      336  |   -0.12 1801 |   +1.66  209 |   +0.71 1494 |  New Hampshire
 674  Kory Mincy                =  +1.53      256  |   +0.53 1098 |   +1.01  574 |  +12.65  543 |  South Carolina
 675  AJ Levine                 =  +1.53      127  |   +0.43 1188 |   +1.09  507 |   +8.96  809 |  Penn
 676  Elliot Cadeau             =  +1.53      347  |   +0.30 1336 |   +1.23  418 |   +6.33  991 |  Michigan
 677  Neiko Mundey              =  +1.52       83  |   +0.62 1022 |   +0.90  652 |  +26.66   52 |  Texas A&M
 678  Josh Gatete               =  +1.52      189  |   +1.02  685 |   +0.50 1052 |   +5.66 1060 |  Air Force
 679  Marcis Ponder             =  +1.52      200  |   +0.97  726 |   +0.55  996 |  +17.11  315 |  Florida St.
 680  Niccolo Moretti           =  +1.52      285  |   +1.54  374 |   -0.03 1673 |  +11.64  615 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  JaQualon "JQ" Roberts     =  +1.51      133  |   +0.45 1172 |   +1.06  532 |  +16.59  336 |  Davidson
 682  Rashad King               =  +1.51      386  |   +0.75  903 |   +0.77  773 |   -0.05 1570 |  Northeastern
 683  Jaquay Randolph           =  +1.51      320  |   +1.25  532 |   +0.26 1329 |   +0.49 1514 |  Portland St.
 684  Bubz Alvarez              =  +1.50      187  |   +0.74  905 |   +0.76  781 |   +7.46  910 |  Houston Christian
 685  Brogan Madson             =  +1.50      205  |   +1.25  530 |   +0.25 1342 |   +7.17  930 |  St. Thomas (MN)
 686  Kaia Isaac                =  +1.50      219  |   -0.42 2154 |   +1.92  133 |   +0.74 1490 |  Portland
 687  Brady Dunlap              =  +1.50      163  |   +0.27 1361 |   +1.23  417 |  +10.57  685 |  Georgia
 688  Mekhi Lowery              =  +1.50      219  |   +0.52 1104 |   +0.98  595 |   +8.63  830 |  UIC
 689  CJ Luster                 =  +1.50      256  |   +1.77  280 |   -0.28 1977 |   +9.01  801 |  UNCW
 690  Jaydon Young              =  +1.49      140  |   +0.96  737 |   +0.54 1007 |  +12.04  585 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Cooper Bowser             =  +1.49      266  |   -0.10 1777 |   +1.59  229 |  +12.62  544 |  Arkansas
 692  Chadlyn Traylor           =  +1.49      225  |   +0.95  751 |   +0.54 1005 |  +12.48  555 |  Wright St.
 693  Kobe McDowell-White       =  +1.49      267  |   +1.57  362 |   -0.08 1758 |   +5.18 1098 |  Chattanooga
 694  Gabe Oldham               =  +1.48      175  |   +0.04 1613 |   +1.44  297 |   +2.53 1334 |  Drake
 695  CJ O'Hara                 =  +1.48      266  |   +0.75  897 |   +0.73  804 |  +10.44  697 |  Wright St.
 696  Mervedi Miteo             =  +1.48       88  |   +1.10  623 |   +0.39 1175 |  +17.84  282 |  Rutgers
 697  Mike James                =  +1.48      289  |   -0.32 2031 |   +1.80  159 |  +12.23  574 |  South Fla.
 698  Jan Vide                  =  +1.48       98  |   +0.10 1558 |   +1.38  336 |  +20.40  179 |  Virginia
 699  Jordy Barnes              =  +1.48      259  |   +0.68  964 |   +0.80  740 |   +5.16 1100 |  Utah Valley
 700  Lathan Sommerville        =  +1.48      163  |   +1.61  349 |   -0.13 1813 |   +9.30  775 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Tylen Riley               =  +1.48      176  |   +0.92  773 |   +0.56  979 |  +12.69  540 |  Cincinnati
 702  Dominik Robinson          =  +1.48      131  |   +1.32  496 |   +0.15 1459 |   +4.36 1176 |  Washington St.
 703  Harry Bates               =  +1.48      173  |   -0.47 2209 |   +1.95  126 |   +0.55 1511 |  Denver
 704  Torian Lee                =  +1.48       93  |   +0.13 1507 |   +1.34  359 |  +10.73  669 |  UC Irvine
 705  Gicarri Harris            =  +1.47      223  |   +1.54  376 |   -0.07 1737 |   +6.81  954 |  Purdue
 706  Michael Zanoni            =  +1.47      367  |   +1.48  403 |   -0.01 1659 |   +3.91 1220 |  Penn
 707  Davion Hannah             =  +1.46      116  |   -0.03 1689 |   +1.49  276 |  +19.98  195 |  South Carolina
 708  Michael Marcus Jr.        =  +1.46       85  |   +1.03  671 |   +0.43 1129 |  +23.06  110 |  George Mason
 709  Josiah Sanders            =  +1.46       99  |   +1.34  485 |   +0.12 1502 |   -0.00 1568 |  Montana
 710  Tristian Ford             =  +1.45      284  |   +1.94  212 |   -0.49 2217 |   +7.55  899 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Pop Isaacs                =  +1.44      271  |   +0.33 1288 |   +1.11  496 |   +9.74  743 |  Oklahoma
 712  Garrett Johnson           =  +1.44      262  |   +1.85  243 |   -0.40 2115 |  +11.77  608 |  South Fla.
 713  Arness Lawson             =  +1.44      178  |   +1.01  693 |   +0.43 1128 |  +10.41  699 |  Duquesne
 714  Jachai Cantave            =  +1.43       78  |   -0.09 1760 |   +1.52  260 |  +10.27  706 |  New Mexico St.
 715  Trey McKenney             =  +1.43      367  |   +2.20  145 |   -0.77 2500 |   +5.10 1105 |  Michigan
 716  Boden Kapke               =  +1.43      195  |   +1.35  475 |   +0.08 1551 |  +15.96  357 |  Nebraska
 717  LJ Smith                  =  +1.43      159  |   +1.28  512 |   +0.14 1469 |  +12.95  519 |  Ohio St.
 718  Frankquon Sherman         =  +1.43      181  |   +0.50 1123 |   +0.92  627 |  +14.82  411 |  High Point
 719  Xzayvier Brown            =  +1.42      241  |   +0.20 1445 |   +1.23  420 |   +8.27  848 |  Oklahoma
 720  Halvine Dzellat           =  +1.42      257  |   +0.14 1504 |   +1.28  392 |  +12.60  546 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Avantae Parker            =  +1.42      281  |   +0.63 1012 |   +0.79  743 |   -1.22 1688 |  Queens (NC)
 722  Joson Sanon               =  +1.41      187  |   +1.35  476 |   +0.06 1572 |  +15.15  398 |  West Virginia
 723  Darren Buchanan Jr.       =  +1.41      232  |   +0.82  845 |   +0.59  951 |   +9.14  789 |  Rutgers
 724  Roor Akhuar               =  +1.40      199  |   +0.33 1295 |   +1.08  520 |  +11.27  635 |  Fordham
 725  Jaden Matingou            =  +1.40      157  |   +0.22 1410 |   +1.18  455 |   +6.35  989 |  Hawaii
 726  Quan Lax                  =  +1.40      142  |   +1.41  439 |   -0.01 1658 |   -1.80 1766 |  North Ala.
 727  Ernas Valauskas           =  +1.40      100  |   +0.64 1003 |   +0.76  775 |  +11.58  621 |  Dartmouth
 728  Amarion Dickerson         =  +1.40      207  |   +1.41  441 |   -0.01 1657 |  +10.53  690 |  Grand Canyon
 729  DaKari Spear              =  +1.40      127  |   -1.40 2945 |   +2.80   26 |  +23.66  100 |  Texas Tech
 730  Victor Payne              =  +1.40      141  |   +0.88  802 |   +0.52 1022 |   +5.31 1088 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Alex Wilkins              =  +1.40      247  |   +1.38  460 |   +0.02 1622 |   +6.81  955 |  Kentucky
 732  Darrel Yepdo              =  +1.40      163  |   +1.04  666 |   +0.36 1207 |   +4.11 1200 |  Vermont
 733  B.J. Edwards              =  +1.40      278  |   +1.38  461 |   +0.02 1624 |   +8.91  811 |  Oklahoma
 734  Jermaine Washington       =  +1.39      259  |   +0.69  946 |   +0.70  833 |   -2.35 1819 |  New Mexico St.
 735  Uzziah Buntyn             =  +1.39      170  |   +1.65  326 |   -0.26 1956 |   +7.48  908 |  NIU
 736  David Tubek               =  +1.39      223  |   +0.54 1090 |   +0.86  691 |   -1.63 1740 |  USC Upstate
 737  Nils Cooper               =  +1.39      211  |   +0.11 1548 |   +1.29  390 |   +5.31 1087 |  UC Irvine
 738  Elijah Jones              =  +1.39      196  |   +0.33 1285 |   +1.06  543 |  +15.52  379 |  George Mason
 739  Amael L'Etang             =  +1.39      251  |   +0.80  858 |   +0.59  953 |   +7.74  886 |  Dayton
 740  Jonovan Wilkinson         =  +1.39      181  |   +1.10  620 |   +0.29 1303 |   +7.18  928 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Martin Kheil              =  +1.39      153  |   -0.40 2123 |   +1.78  166 |   +7.75  885 |  Iona
 742  Jojo McIver               =  +1.38      219  |   +0.30 1328 |   +1.08  521 |   +5.11 1104 |  Colorado St.
 743  Devin Royal               =  +1.38      315  |   +0.49 1129 |   +0.88  668 |   +8.75  820 |  Villanova
 744  Khoi Thurmon              =  +1.38      137  |   +0.08 1576 |   +1.30  382 |  +10.25  708 |  Old Dominion
 745  Pietro Iannuzzi           =  +1.38       77  |   +0.31 1318 |   +1.07  530 |  +12.50  554 |  CSU Bakersfield
 746  Salim London              =  +1.38      319  |   +0.75  895 |   +0.62  911 |   +4.43 1168 |  UAB
 747  Kam Craft                 =  +1.38      327  |   +1.44  429 |   -0.06 1721 |   +8.29  846 |  Georgia Tech
 748  Tunde Vahlberg Fasasi     =  +1.37      219  |   +0.69  950 |   +0.69  843 |  +11.93  591 |  New Mexico
 749  Malik Reneau              =  +1.37      190  |   +1.20  562 |   +0.17 1434 |  +18.53  243 |  Miami (FL)
 750  Kachi Nzeh                =  +1.37      252  |   +0.36 1255 |   +1.01  572 |   +6.51  974 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Cooper Campbell           =  +1.37      250  |   +1.44  428 |   -0.07 1740 |   +3.97 1210 |  Liberty
 752  Braeden Shrewsberry       =  +1.37      337  |   +2.05  184 |   -0.68 2408 |  +10.58  682 |  Notre Dame
 753  Arne Osojnik              =  +1.37      105  |   -0.27 1977 |   +1.64  215 |   +1.93 1393 |  Northwestern St.
 754  Michael Mora              =  +1.37      191  |   +0.76  888 |   +0.61  927 |  +14.26  445 |  Wyoming
 755  Drew Cooper               =  +1.37      131  |   +0.86  816 |   +0.51 1037 |   -2.40 1824 |  Southeast Mo. St.
 756  Rob Dockery               =  +1.36      216  |   +0.20 1434 |   +1.16  471 |   +6.13 1019 |  La Salle
 757  Jaxon Johnson             =  +1.36      135  |   +0.75  902 |   +0.62  919 |   +8.23  852 |  Utah
 758  Riccardo Greppi           =  +1.36      153  |   -0.21 1915 |   +1.57  239 |   +1.02 1465 |  Sam Houston
 759  Efe Demirel               =  +1.36      231  |   +0.49 1133 |   +0.87  673 |  +11.77  607 |  Grand Canyon
 760  Taylor Bol Bowen          =  +1.36      122  |   +1.00  704 |   +0.37 1197 |  +12.57  549 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Christian Reeves          =  +1.36      103  |   +1.57  361 |   -0.21 1901 |  +18.01  272 |  Kansas
 762  Willie Piggott Jr         =  +1.36       79  |   +0.55 1085 |   +0.81  730 |   +7.17  929 |  Troy
 763  Michael Phillips II       =  +1.36      123  |   +0.69  955 |   +0.67  866 |  +22.59  125 |  Marquette
 764  Tate Sage                 =  +1.36      195  |   +0.86  813 |   +0.49 1058 |  +13.14  508 |  Iowa
 765  Austin Parks              =  +1.36      225  |   +0.36 1258 |   +1.00  581 |   +4.45 1166 |  Toledo
 766  Kaleb Banks               =  +1.35      136  |   -0.05 1709 |   +1.41  322 |  +10.32  703 |  Tulsa
 767  Tanner Davis              =  +1.35       93  |   +1.08  637 |   +0.27 1320 |  +12.96  517 |  Utah Valley
 768  Donovan Criss             =  +1.35      145  |   +0.35 1269 |   +1.00  576 |  +13.80  472 |  UTEP
 769  Jimmie Williams           =  +1.35      198  |   +0.91  781 |   +0.44 1112 |   +9.99  726 |  Ohio St.
 770  Kavien Jones              =  +1.35      114  |   +0.79  866 |   +0.56  984 |   +5.19 1096 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Kennard Davis Jr.         =  +1.35      275  |   +0.43 1192 |   +0.92  633 |  +14.58  430 |  Missouri
 772  Kobi Williams             =  +1.34      197  |   +0.92  762 |   +0.42 1135 |   +9.13  791 |  Tulsa
 773  EJ Horton                 =  +1.34      103  |   -1.06 2718 |   +2.41   54 |  +14.38  436 |  North Texas
 774  Troy Plumtree             =  +1.34      117  |   +2.09  174 |   -0.74 2472 |   +0.43 1527 |  Cal Poly
 775  Ben Bradford              =  +1.34      261  |   +0.67  969 |   +0.67  871 |   +4.73 1140 |  Col. of Charleston
 776  Uriyah Rojas              =  +1.34      214  |   +1.40  446 |   -0.06 1724 |  +13.44  488 |  Wyoming
 777  Trey Pearson              =  +1.34      107  |   -0.06 1727 |   +1.40  324 |  +20.36  182 |  High Point
 778  London Praytor            =  +1.34      111  |   +0.11 1545 |   +1.23  419 |   +4.71 1141 |  Montana St.
 779  Nathan De Sousa           =  +1.33      146  |   +1.83  250 |   -0.50 2230 |  +11.06  649 |  Gonzaga
 780  Gavin Gores               =  +1.33      179  |   -0.17 1855 |   +1.50  269 |  +14.69  416 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Rene D'Amelio             =  +1.33      163  |   +0.27 1359 |   +1.06  539 |   +4.03 1206 |  California Baptist
 782  Ryan Jackson, Jr.         =  +1.33      109  |   +0.93  759 |   +0.40 1163 |  +12.72  535 |  UTEP
 783  Jacob Bannarbie           =  +1.33      224  |   +0.44 1176 |   +0.88  666 |   +8.75  819 |  Providence
 784  Bruno Alocen              =  +1.33      141  |   +0.23 1407 |   +1.10  502 |   +5.83 1041 |  Valparaiso
 785  Christian Martin          =  +1.33       97  |   +0.51 1117 |   +0.82  724 |   +8.32  844 |  Massachusetts
 786  Elijah Price              =  +1.32      271  |   +1.01  697 |   +0.32 1259 |   +9.98  727 |  Nevada
 787  Will Shaver               =  +1.32      193  |   +0.71  934 |   +0.62  918 |   +2.78 1317 |  Samford
 788  Brad Longcor III          =  +1.32      281  |   +1.48  402 |   -0.16 1852 |   +8.17  856 |  Santa Clara
 789  Malachi Moreno            =  +1.32      251  |   +2.39  107 |   -1.07 2748 |   +7.00  938 |  Kentucky
 790  Kolton Mitchell           =  +1.32      228  |   +1.53  383 |   -0.21 1908 |   +7.00  936 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Jonah Butler              =  +1.32       95  |   +0.36 1261 |   +0.96  605 |  +15.24  392 |  Stony Brook
 792  Montana Wheeler           =  +1.31      147  |   +1.11  619 |   +0.21 1383 |   +5.13 1103 |  Kansas St.
 793  Caden Powell              =  +1.31      190  |   +0.64  995 |   +0.67  864 |  +13.07  511 |  Baylor
 794  Josh Irving               =  +1.30      141  |   -0.07 1738 |   +1.38  344 |  +18.66  237 |  Texas A&M
 795  Gabriel Landeira          =  +1.30      134  |   +0.96  732 |   +0.34 1236 |  +15.56  376 |  Georgetown
 796  Beau Billingsley          =  +1.30      121  |   -0.32 2032 |   +1.61  224 |   +4.32 1180 |  A&M-Corpus Christi
 797  Reid Cason                =  +1.29      132  |   +0.57 1067 |   +0.72  813 |  +11.85  602 |  UTEP
 798  Mason Klabo               =  +1.29      221  |   +1.73  294 |   -0.44 2151 |   +5.60 1064 |  Illinois St.
 799  Justin Begg               =  +1.29      202  |   +0.85  822 |   +0.44 1118 |   -1.30 1701 |  Sam Houston
 800  Eli Shetlar               =  +1.29      177  |   +0.11 1533 |   +1.18  459 |   +4.04 1205 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Rolyns Aligbe             =  +1.29      165  |   -0.23 1930 |   +1.52  263 |  +15.06  408 |  Xavier
 802  Andrew Alekseyenko        =  +1.29      234  |   +0.09 1561 |   +1.20  442 |   +1.22 1448 |  Colgate
 803  AJ Bates                  =  +1.29      114  |   +0.17 1469 |   +1.12  491 |  +21.77  146 |  Utah St.
 804  Braeden Carrington        =  +1.29      281  |   +0.92  764 |   +0.36 1199 |   +6.09 1025 |  Wisconsin
 805  Parker Robinson           =  +1.28      115  |   +1.12  614 |   +0.16 1453 |  +21.08  160 |  Oklahoma St.
 806  JRob Croy                 =  +1.28      185  |   +1.66  323 |   -0.38 2090 |  +17.18  311 |  Arizona St.
 807  Jevon Porter              =  +1.28      313  |   +1.45  423 |   -0.17 1860 |   +4.79 1133 |  LMU (CA)
 808  Logan Imes                =  +1.28      227  |   +0.33 1289 |   +0.95  615 |   +9.93  730 |  Notre Dame
 809  Chaz Watson               =  +1.27      223  |   +1.21  559 |   +0.06 1567 |   +7.93  870 |  Arkansas St.
 810  Brayden O'Connor          =  +1.27      290  |   -0.47 2210 |   +1.74  181 |  +13.48  485 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Aaron McBride             =  +1.27      251  |   +0.33 1292 |   +0.94  619 |   +6.17 1014 |  LMU (CA)
 812  Dallas Washington         =  +1.27      117  |   -0.16 1843 |   +1.43  310 |   +4.36 1174 |  UC Riverside
 813  Justin Kirby              =  +1.27      205  |   +0.40 1223 |   +0.87  674 |  +10.29  705 |  Miami (OH)
 814  Evan Chatman              =  +1.27      170  |   -0.82 2518 |   +2.09   86 |  +14.60  429 |  Baylor
 815  Joaquim Boumtje Boumtje   =  +1.27      231  |   +0.20 1439 |   +1.07  531 |  +11.92  595 |  Duke
 816  Qayden Samuels            =  +1.26      203  |   +1.30  509 |   -0.03 1685 |   +5.48 1074 |  Alabama
 817  Caleb Foster              =  +1.26      210  |   +0.54 1089 |   +0.72  816 |  +11.56  622 |  Duke
 818  Mark Morano               =  +1.26      163  |   +0.48 1140 |   +0.78  757 |  +15.60  373 |  Syracuse
 819  Armandas Bancevicius      =  +1.26      120  |   +0.18 1458 |   +1.08  522 |   +9.01  800 |  UT Martin
 820  Samis Calderon            =  +1.26      242  |   +0.01 1649 |   +1.25  410 |   +9.62  751 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Kayde Dotson              =  +1.26      120  |   +0.24 1394 |   +1.02  569 |   +3.19 1288 |  UC San Diego
 822  Ilia Ermakov              =  +1.26      272  |   +1.06  649 |   +0.19 1402 |  +10.53  689 |  St. Bonaventure
 823  Lachlan Crate             =  +1.26      214  |   -0.16 1847 |   +1.42  317 |  +18.52  245 |  Murray St.
 824  Shane Kirker              =  +1.25      203  |   +1.22  551 |   +0.04 1604 |   -3.86 1960 |  Mercyhurst
 825  Deron Rippey Jr.          =  +1.25      109  |   -0.16 1842 |   +1.41  319 |  +17.28  305 |  Duke
 826  Dylan Ducommun            =  +1.25      204  |   +0.63 1007 |   +0.62  912 |   -2.39 1822 |  Buffalo
 827  Peteris Pinnis            =  +1.25      105  |   +0.26 1365 |   +0.99  589 |  +19.68  207 |  Oregon St.
 828  Todd Brogna               =  +1.25      251  |   -0.14 1817 |   +1.39  329 |   -0.97 1657 |  Merrimack
 829  Luca Vincini              =  +1.25      120  |   +0.07 1584 |   +1.18  457 |  +13.38  490 |  San Diego St.
 830  Fynn Lastring             =  +1.25      137  |   +0.71  926 |   +0.53 1010 |   +9.28  778 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Jayden Tyler              =  +1.24      120  |   +0.21 1426 |   +1.04  556 |   +4.32 1182 |  Youngstown St.
 832  Vaughn Weems              =  +1.24      253  |   +0.97  728 |   +0.28 1309 |  +10.07  719 |  Nevada
 833  Joah Chappelle            =  +1.24      163  |   +0.52 1105 |   +0.72  818 |   +4.73 1139 |  Tulane
 834  Mouhamed Sylla            =  +1.24      180  |   +0.68  966 |   +0.56  983 |  +13.34  493 |  West Virginia
 835  Anthony Brown Jr          =  +1.23      160  |   +0.04 1611 |   +1.19  449 |  +19.52  213 |  Vanderbilt
 836  Sir Issac Herron          =  +1.23      101  |   +0.51 1121 |   +0.73  810 |   +5.69 1059 |  Temple
 837  Marqus Marion             =  +1.23      207  |   +0.32 1307 |   +0.91  638 |   +3.20 1287 |  ETSU
 838  Jerrell Colbert           =  +1.23      118  |   +0.38 1242 |   +0.85  701 |  +12.25  572 |  McNeese
 839  Kyle Jorgensen            =  +1.22      291  |   +0.31 1315 |   +0.91  642 |   +4.14 1198 |  Colorado St.
 840  Lase Olalere              =  +1.22      234  |   +0.12 1528 |   +1.10  500 |   +2.55 1330 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Paulius Murauskas         =  +1.22      354  |   +0.98  717 |   +0.24 1348 |  +12.42  559 |  Arizona St.
 842  Jalen Haralson            =  +1.22      167  |   +1.45  419 |   -0.24 1939 |   +8.55  834 |  Tennessee
 843  Myles Rigsby              =  +1.22      229  |   -0.20 1904 |   +1.42  315 |   +8.21  854 |  Tulsa
 844  Adrian Wooley             =  +1.22      289  |   +1.54  375 |   -0.33 2041 |   +6.29  995 |  Louisville
 845  Corneilous Williams       =  +1.22      157  |   +2.43  103 |   -1.22 2860 |   +5.18 1097 |  Memphis
 846  Drae Vasser               =  +1.22       80  |   +0.52 1100 |   +0.69  839 |   +3.96 1211 |  Eastern Ky.
 847  Miles Rubin               =  +1.22      223  |   +0.35 1265 |   +0.86  685 |   +9.85  736 |  Tennessee
 848  Shane Cherry              =  +1.21      208  |   +0.89  792 |   +0.32 1254 |   -1.29 1699 |  Mercer
 849  Seven Spurlock            =  +1.21      117  |   +1.35  478 |   -0.14 1824 |   +5.50 1072 |  Oregon
 850  Noah Barnett              =  +1.21      278  |   +2.24  137 |   -1.03 2714 |   +0.21 1545 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Jayden Riley              =  +1.21      104  |   +0.30 1330 |   +0.91  641 |   +3.47 1262 |  SIUE
 852  Ted Neal                  =  +1.21      153  |   +0.14 1505 |   +1.07  525 |   +4.23 1190 |  App State
 853  Damarien Yates            =  +1.21      116  |   -0.05 1710 |   +1.26  402 |   -1.05 1669 |  North Ala.
 854  TJ Drain                  =  +1.21      110  |   +1.02  684 |   +0.19 1415 |   +7.92  874 |  Liberty
 855  Brandon Fussell           =  +1.21      112  |   +1.30  506 |   -0.10 1775 |   +5.59 1066 |  Samford
 856  Kayvaun Mulready          =  +1.21      321  |   +2.16  158 |   -0.96 2657 |  +12.07  584 |  Georgetown
 857  Maxim Klitschko           =  +1.20      143  |   +0.65  983 |   +0.55  995 |   +7.60  894 |  East Carolina
 858  Kyran Tilley              =  +1.20      260  |   +0.03 1628 |   +1.18  458 |   +5.38 1080 |  Louisiana Tech
 859  William Whorton           =  +1.20      101  |   +1.10  622 |   +0.10 1519 |   +9.60  754 |  Memphis
 860  Timothy Bollin            =  +1.20      255  |   -0.02 1679 |   +1.22  423 |   +2.37 1351 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jameel Brown              =  +1.20      167  |   -0.28 1990 |   +1.48  281 |   +8.64  829 |  Delaware
 862  Isaiah Johnson-Arigu      =  +1.19      236  |   +1.69  310 |   -0.49 2227 |   -2.98 1880 |  UNI
 863  Jordan Smith Jr           =  +1.19      275  |   +1.86  237 |   -0.67 2402 |   +9.46  767 |  Arkansas
 864  Anthony Nimani            =  +1.19      246  |   +0.41 1210 |   +0.78  762 |   +5.59 1065 |  Cornell
 865  Desmond Kent Jr.          =  +1.19      148  |   +0.92  766 |   +0.27 1323 |   +0.45 1522 |  A&M-Corpus Christi
 866  Tyler Doyle               =  +1.19      328  |   +1.02  683 |   +0.16 1449 |   -4.40 2008 |  Bellarmine
 867  Kendyl Sanders            =  +1.19       97  |   +1.17  578 |   +0.02 1627 |  +15.86  360 |  Mississippi St.
 868  Bubu Benjamin             =  +1.18      225  |   +0.32 1303 |   +0.86  686 |   +8.01  865 |  Old Dominion
 869  Malik Mack                =  +1.18      340  |   +0.69  945 |   +0.49 1063 |   +6.45  982 |  Providence
 870  Will Garlock              =  +1.18      154  |   +0.57 1064 |   +0.61  921 |   +6.79  958 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Jack Janicki              =  +1.18      104  |   +0.72  918 |   +0.46 1096 |  +13.49  484 |  Wisconsin
 872  Bangot Dak                =  +1.18      148  |   +0.45 1173 |   +0.73  808 |  +20.25  186 |  Vanderbilt
 873  Tanner Toolson            =  +1.17      269  |   +2.01  196 |   -0.84 2561 |  +12.58  548 |  TCU
 874  Ven-Allen Lubin           =  +1.17      285  |   +0.97  723 |   +0.20 1400 |  +12.34  565 |  NC State
 875  Vincent Neugebauer        =  +1.17      219  |   -0.16 1848 |   +1.33  368 |   +3.66 1236 |  Belmont
 876  Caleb Embeya              =  +1.16      176  |   +1.08  635 |   +0.08 1544 |   +8.06  863 |  Towson
 877  Hayden Tibbits            =  +1.16      375  |   +1.47  407 |   -0.31 2018 |   +3.81 1226 |  St. Thomas (MN)
 878  Kruz McClure              =  +1.16      221  |   -0.82 2514 |   +1.98  115 |  +13.95  464 |  DePaul
 879  Jalen Pitre               =  +1.16      123  |   +0.89  799 |   +0.27 1315 |   -0.77 1643 |  Buffalo
 880  Xabi Lopez                =  +1.15       80  |   +1.44  424 |   -0.29 2000 |   +7.32  920 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Jeremiah Cherry           =  +1.15      225  |   +1.47  411 |   -0.32 2029 |  +10.66  673 |  San Diego St.
 882  Jeremiah Jackson          =  +1.15      294  |   +1.39  451 |   -0.24 1945 |   +6.18 1012 |  Southern Ill.
 883  Riley Kugel               =  +1.15      228  |   +1.55  369 |   -0.40 2111 |   +8.69  825 |  UCF
 884  Zach Halligan             =  +1.15      148  |   -0.16 1850 |   +1.31  376 |  +10.58  681 |  Akron
 885  RaSheed Jones             =  +1.14      160  |   +0.55 1080 |   +0.59  948 |   +9.66  748 |  Rutgers
 886  Arrinten Page             =  +1.14      194  |   +0.30 1331 |   +0.84  703 |   +7.90  875 |  Providence
 887  Beckett Currie            =  +1.14      313  |   +0.83  842 |   +0.31 1261 |   +0.18 1547 |  Lafayette
 888  Kevin Patton Jr.          =  +1.14      200  |   +1.15  591 |   -0.01 1648 |   -5.07 2066 |  Bethune-Cookman
 889  Landon Vanderwarker       =  +1.14      140  |   -0.65 2379 |   +1.79  163 |   +5.45 1075 |  Kent St.
 890  Tamiel Green              =  +1.14      149  |   +0.89  794 |   +0.25 1343 |   -0.47 1612 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Kenyon Giles              =  +1.14      259  |   +1.38  464 |   -0.24 1944 |  +11.59  619 |  Wichita St.
 892  Isaac Hawkins             =  +1.14      161  |   +1.25  529 |   -0.11 1796 |   +4.52 1160 |  Utah Valley
 893  Trent Mosquera            =  +1.14      251  |   +0.51 1122 |   +0.63  902 |   +8.17  857 |  Tennessee Tech
 894  Teagan Moore              =  +1.13      247  |   +0.19 1447 |   +0.94  618 |   +0.66 1501 |  Western Ky.
 895  Brian Harris              =  +1.13       97  |   +0.47 1149 |   +0.66  873 |   +4.51 1162 |  South Carolina St.
 896  Samson Aletan             =  +1.13       86  |   -0.25 1956 |   +1.38  341 |  +13.59  480 |  Providence
 897  Obinna Ekezie Jr.         =  +1.13      141  |   +0.49 1130 |   +0.63  896 |   +9.54  761 |  Louisville
 898  Augustinas Kiudulas       =  +1.13      195  |   -0.61 2351 |   +1.74  182 |   +7.37  914 |  Western Mich.
 899  Jaylen Benard             =  +1.13      290  |   +0.78  875 |   +0.35 1221 |   +1.49 1433 |  Longwood
 900  Josiah Sanders            =  +1.13      253  |   +0.27 1363 |   +0.86  687 |   +6.38  985 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Luke Laczkowski           =  +1.13       87  |   +0.31 1321 |   +0.82  725 |  +15.66  367 |  Saint Louis
 902  Owen Freeman              =  +1.13      126  |   +2.03  193 |   -0.90 2604 |  +12.51  553 |  Auburn
 903  Rashaud Marshall          =  +1.12      187  |   -0.20 1895 |   +1.32  371 |   +0.22 1544 |  Austin Peay
 904  Roman Domon               =  +1.12      378  |   +0.38 1246 |   +0.74  794 |  +16.36  344 |  Murray St.
 905  Jack Benter               =  +1.12      243  |   +0.82  847 |   +0.30 1279 |   +6.07 1026 |  Purdue
 906  Aden Holloway             =  +1.11      241  |   +1.02  689 |   +0.10 1524 |   +2.51 1335 |  Alabama
 907  Zach Clemence             =  +1.11      208  |   +1.22  555 |   -0.10 1784 |  +13.26  499 |  Texas A&M
 908  Darnell Lloyd IV          =  +1.11      153  |   -0.85 2547 |   +1.96  119 |   +5.63 1062 |  Boston U.
 909  Peyton Marshall           =  +1.11      109  |   +0.96  738 |   +0.15 1461 |  +13.18  504 |  Charlotte
 910  Devin Williams            =  +1.11      181  |   +0.65  984 |   +0.46 1099 |  +11.28  634 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Khaafiq Myers             =  +1.11      299  |   +0.52 1103 |   +0.59  956 |   +5.87 1039 |  Saint Joseph's
 912  Nick Townsend             =  +1.10      351  |   +0.62 1020 |   +0.48 1068 |   +7.35  915 |  Stanford
 913  Petar Majstorovic         =  +1.10      267  |   +0.99  708 |   +0.11 1508 |   +4.77 1135 |  Pepperdine
 914  Panagiotis Pagonis        =  +1.10      192  |   +0.70  935 |   +0.40 1162 |   +1.54 1430 |  Drexel
 915  Cam Miles                 =  +1.10      302  |   +1.37  467 |   -0.27 1964 |   +2.39 1348 |  UNLV
 916  Keoni Sacco               =  +1.10       85  |   +1.29  511 |   -0.19 1876 |  +13.29  496 |  Saint Joseph's
 917  Taj Au-Duke               =  +1.09      299  |   +0.31 1320 |   +0.78  750 |  +10.00  725 |  St. Bonaventure
 918  Sader Servilus            =  +1.09       92  |   +0.33 1291 |   +0.76  777 |   +6.46  979 |  Valparaiso
 919  LeJuan Watts              =  +1.09      285  |   +0.92  768 |   +0.17 1433 |   +6.13 1021 |  Washington
 920  Daniel Jacobsen           =  +1.09      287  |   +1.01  694 |   +0.08 1543 |   +4.76 1137 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Kaden Johnson             =  +1.09      168  |   +0.20 1436 |   +0.89  665 |   +3.57 1247 |  Eastern Mich.
 922  Luke Winkel               =  +1.09      241  |   +0.95  744 |   +0.14 1477 |   +2.31 1359 |  North Dakota
 923  Morris Ugusuk             =  +1.09      204  |   +1.22  550 |   -0.13 1821 |   +7.58  895 |  Stony Brook
 924  Boubacar Djigo            =  +1.09      112  |   +0.33 1298 |   +0.76  780 |  +11.07  646 |  Marshall
 925  Austin Swartz             =  +1.09      278  |   +0.33 1287 |   +0.75  785 |   +5.44 1076 |  Creighton
 926  Damien Mayo Jr.           =  +1.09      272  |   +1.18  571 |   -0.10 1776 |   +6.84  951 |  Southern Ill.
 927  Keelan Steele             =  +1.08      108  |   +0.64 1000 |   +0.45 1110 |   +4.15 1197 |  Mercer
 928  Bryce Slay                =  +1.08      321  |   +0.65  988 |   +0.43 1126 |   +6.46  980 |  Marshall
 929  Jemai Lake                =  +1.08      129  |   +0.89  797 |   +0.19 1408 |  +18.66  236 |  Oregon St.
 930  Isaiah Lewis              =  +1.08      132  |   -0.06 1728 |   +1.14  481 |   +1.83 1405 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Dylan Williamson          =  +1.08      259  |   +0.40 1221 |   +0.68  856 |  +14.08  451 |  Rhode Island
 932  Javan Simmons             =  +1.08      240  |   +0.98  713 |   +0.09 1530 |   +5.35 1082 |  Ohio
 933  Colin White               =  +1.07      107  |   +0.27 1357 |   +0.81  736 |  +10.77  666 |  Akron
 934  Caleb Steger              =  +1.07       87  |   +0.80  860 |   +0.27 1319 |  +17.14  313 |  Texas St.
 935  Jerrin Samuel             =  +1.07      113  |   +0.20 1435 |   +0.87  683 |  +10.63  676 |  Furman
 936  Acen Jimenez              =  +1.07      118  |   +0.90  785 |   +0.17 1442 |   +6.16 1016 |  Dartmouth
 937  Eric Michaels             =  +1.07      215  |   +0.25 1386 |   +0.82  721 |   +0.44 1524 |  American
 938  Parker Jones              =  +1.07      257  |   +1.61  345 |   -0.54 2280 |   -0.33 1598 |  Colgate
 939  Nick Allen                =  +1.07       98  |   +0.63 1006 |   +0.43 1123 |   +9.02  797 |  Illinois St.
 940  Hunter Harding            =  +1.06      128  |   +1.41  440 |   -0.35 2061 |   +0.36 1536 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Kaden House               =  +1.06      231  |   +1.08  633 |   -0.02 1664 |   +4.54 1156 |  Maryland
 942  Brock Mendoza             =  +1.06      152  |   +0.95  749 |   +0.11 1509 |   -0.99 1662 |  Central Mich.
 943  Dax Hall                  =  +1.06      153  |   +1.78  274 |   -0.72 2452 |  +13.58  481 |  New Mexico
 944  Ryan Beasley              =  +1.06      334  |   +0.75  901 |   +0.31 1264 |   +5.90 1036 |  Washington
 945  Chansey Willis Jr.        =  +1.06      253  |   +0.73  913 |   +0.33 1245 |   +1.44 1435 |  Kent St.
 946  Jaden Daughtry            =  +1.06      180  |   +0.72  921 |   +0.34 1229 |   +7.95  869 |  Stony Brook
 947  Vincent Delano            =  +1.06      190  |   +0.73  912 |   +0.32 1251 |   -3.98 1970 |  Northern Colo.
 948  Alonzo Dodd               =  +1.05      266  |   +1.17  581 |   -0.12 1805 |   -5.14 2074 |  East Texas A&M
 949  Rob Lee Jr.               =  +1.05      196  |   +0.69  952 |   +0.36 1206 |   +6.11 1024 |  Western Mich.
 950  Gavin Ripp                =  +1.05      253  |   +0.65  990 |   +0.40 1160 |   +4.83 1129 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jalen Vazquez             =  +1.04      228  |   +0.95  745 |   +0.09 1528 |   +3.91 1219 |  Lehigh
 952  Noah Meeusen              =  +1.04      239  |   +0.94  753 |   +0.10 1517 |  +12.40  560 |  DePaul
 953  Jayson Petty              =  +1.04      233  |   +0.28 1349 |   +0.76  783 |   -2.24 1808 |  Central Mich.
 954  Zoom Diallo               =  +1.04      251  |   +0.41 1214 |   +0.63  898 |   +6.72  966 |  Kentucky
 955  Sage Mateo                =  +1.04       82  |   +0.71  928 |   +0.33 1248 |   +9.71  744 |  Cornell
 956  Trevon Carter-Givens      =  +1.04       92  |   -0.37 2092 |   +1.40  323 |  +13.95  465 |  Creighton
 957  Jaylen Harrell            =  +1.03      282  |   +2.07  180 |   -1.04 2720 |   -1.10 1672 |  Washington St.
 958  Louie Semona              =  +1.03      131  |   +0.79  868 |   +0.25 1344 |   +7.69  889 |  Illinois St.
 959  Reid Ducharme             =  +1.03      304  |   +1.51  397 |   -0.48 2206 |   +4.74 1138 |  Siena
 960  Trevor Mullin             =  +1.03      314  |   +1.14  596 |   -0.11 1785 |   -2.73 1856 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Justin Román              =  +1.03      182  |   -0.04 1702 |   +1.07  524 |   +5.88 1037 |  FIU
 962  Dellquan Warren           =  +1.03      208  |   +1.27  520 |   -0.24 1941 |   +8.15  858 |  McNeese
 963  Preston Fowler            =  +1.03      300  |   +1.78  276 |   -0.75 2482 |   +6.37  986 |  James Madison
 964  Kamden McGilveary         =  +1.03      141  |   +1.17  577 |   -0.15 1834 |   -2.10 1793 |  Ball St.
 965  Kanaan Carlyle            =  +1.02      303  |   +0.95  746 |   +0.07 1555 |   +4.29 1183 |  Fla. Atlantic
 966  Korbin Dixon              =  +1.02       75  |   -0.27 1973 |   +1.29  389 |   +6.43  984 |  Elon
 967  Billy White III           =  +1.01      204  |   +1.73  295 |   -0.72 2444 |  +11.92  596 |  SMU
 968  Gasper Kocevar            =  +1.01       91  |   +0.16 1486 |   +0.85  695 |   +9.25  779 |  Howard
 969  Luka Savanovic            =  +1.01       97  |   +0.57 1065 |   +0.44 1114 |   +4.56 1154 |  Campbell
 970  Camden Heide              =  +1.01      227  |   +1.00  702 |   +0.01 1630 |  +10.26  707 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Blake Buchanan            =  +1.01      191  |   -0.52 2253 |   +1.52  258 |  +13.98  460 |  Iowa St.
 972  Jasai Miles               =  +1.00      311  |   +0.61 1030 |   +0.39 1170 |   +4.08 1201 |  LMU (CA)
 973  Conrad Luczynski          =  +1.00      131  |   +0.64  999 |   +0.36 1204 |   -2.26 1810 |  Central Mich.
 974  Foday Sheriff             =  +1.00      189  |   +1.63  337 |   -0.64 2378 |   -5.05 2062 |  Chicago St.
 975  Connor Dubsky             =  +0.99      219  |   +2.07  181 |   -1.07 2749 |   -1.79 1764 |  UNC Asheville
 976  Walter Campbell           =  +0.99       90  |   +0.18 1462 |   +0.81  729 |   -0.90 1651 |  LSU New Orleans
 977  Elijah Moore              =  +0.99      232  |   +1.08  638 |   -0.09 1771 |   +6.78  960 |  McNeese
 978  Tama Isaac                =  +0.98      222  |   -0.08 1753 |   +1.07  529 |   +3.95 1212 |  UC Irvine
 979  Elton James               =  +0.98      131  |   +1.06  648 |   -0.08 1754 |   +3.60 1242 |  Ga. Southern
 980  Roddie Anderson III       =  +0.98      243  |   +0.20 1433 |   +0.78  765 |  +11.18  639 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Robert Vaihola            =  +0.98      269  |   +0.34 1279 |   +0.64  890 |   +7.16  932 |  San Jose St.
 982  Isaiah Sy                 =  +0.98      185  |   -0.80 2497 |   +1.77  171 |   +9.92  731 |  San Diego St.
 983  Max Pikaar                =  +0.98      271  |   +0.67  972 |   +0.30 1270 |   +6.13 1020 |  Southern Ill.
 984  Macon Emory               =  +0.98      162  |   +0.53 1099 |   +0.45 1105 |   +9.64  750 |  Tulsa
 985  Gabe Weis                 =  +0.97      120  |   +0.85  826 |   +0.12 1494 |   +3.43 1265 |  Western Ky.
 986  Spencer Mahoney           =  +0.97      108  |   +0.29 1338 |   +0.68  855 |   +0.36 1535 |  Denver
 987  Nino Carter-Smith         =  +0.97       89  |   +0.89  793 |   +0.08 1547 |   +7.52  900 |  NIU
 988  Seydina N'Diaye           =  +0.96      171  |   +0.10 1550 |   +0.86  688 |   +5.74 1053 |  FIU
 989  Isaiah Williams           =  +0.96      133  |   +0.34 1284 |   +0.63  906 |  +10.15  713 |  Wright St.
 990  Kris Keinys               =  +0.96      136  |   +0.41 1215 |   +0.56  989 |   +8.68  826 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Aidan McDowell            =  +0.96      252  |   +0.47 1144 |   +0.49 1064 |   -2.09 1792 |  Sam Houston
 992  Ben Oosterbaan            =  +0.96      195  |   -0.23 1933 |   +1.19  450 |   +8.18  855 |  San Francisco
 993  Hayden Jones              =  +0.96      107  |   +0.48 1137 |   +0.47 1078 |   +5.71 1058 |  Wisconsin
 994  Kenyon DeMuynck           =  +0.95      215  |   +0.95  748 |   +0.00 1635 |   -5.73 2126 |  Idaho St.
 995  Diego Trejo-Delgado       =  +0.95      129  |   +0.55 1081 |   +0.40 1161 |   +2.12 1379 |  Idaho
 996  Milan Momcilovic          =  +0.95      320  |   +1.18  573 |   -0.23 1919 |   +4.85 1126 |  Kentucky
 997  Yonatan Levy              =  +0.95      189  |   +0.66  982 |   +0.29 1298 |   +4.98 1114 |  Chattanooga
 998  Lazar Milosevic           =  +0.95      176  |   +1.70  305 |   -0.76 2489 |   +1.73 1415 |  Longwood
 999  Diing Maiwen              =  +0.94       95  |   +0.34 1281 |   +0.60  932 |   +2.37 1352 |  FDU
1000  Caden Wilkins             =  +0.94      203  |   +0.93  760 |   +0.01 1632 |   +4.81 1131 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Cedric Taylor III         =  +0.94      351  |   -0.32 2036 |   +1.26  406 |   +1.27 1446 |  Howard
1002  Trevon Payton             =  +0.94      253  |   -0.72 2436 |   +1.66  210 |   -0.89 1649 |  Bradley
1003  Emmanuel Innocenti        =  +0.93      152  |   +0.27 1362 |   +0.67  868 |  +11.10  645 |  Arizona St.
1004  Jeremiah Davis            =  +0.93      204  |   +1.93  216 |   -1.00 2688 |   +0.16 1548 |  Montana St.
1005  Noah Cleveland            =  +0.93      197  |   -0.31 2018 |   +1.24  414 |   +4.32 1181 |  Illinois St.
1006  LA Pratt                  =  +0.93      304  |   +1.00  700 |   -0.07 1744 |   +0.67 1498 |  Northwestern
1007  Isaiah Brown              =  +0.93      113  |   +0.43 1194 |   +0.50 1041 |   +5.29 1089 |  Howard
1008  Derek Rollins             =  +0.93      110  |   +0.60 1036 |   +0.33 1250 |   -1.08 1671 |  Lindenwood
1009  Matthieu Biembongo        =  +0.93      112  |   -1.00 2664 |   +1.93  130 |   -0.22 1589 |  Western Ill.
1010  Langston Redfield         =  +0.92      111  |   +0.56 1078 |   +0.37 1195 |   +5.72 1056 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Nigel James Jr.           =  +0.92      273  |   -1.19 2811 |   +2.11   83 |  +15.23  393 |  Marquette
1012  Izan Almansa              =  +0.92      193  |   +0.01 1651 |   +0.92  635 |   +7.52  901 |  Gonzaga
1013  Josh Bowman               =  +0.92      101  |   +1.26  526 |   -0.34 2047 |   +8.51  835 |  Chattanooga
1014  Tyus Parrish-Tillman      =  +0.92      210  |   +0.18 1454 |   +0.74  797 |   -0.76 1640 |  UC Riverside
1015  Cade Phillips             =  +0.92      102  |   -0.28 1986 |   +1.20  438 |  +27.31   44 |  Texas A&M
1016  TreVaun Clark             =  +0.92      117  |   +0.28 1351 |   +0.64  892 |   +4.07 1204 |  UT Arlington
1017  Elijah Duval              =  +0.92      182  |   +1.02  678 |   -0.11 1789 |   +5.78 1047 |  UAB
1018  Alex Zakheim              =  +0.92      141  |   +1.02  690 |   -0.10 1780 |   +5.77 1048 |  Boston U.
1019  Joshua Dalton             =  +0.92      249  |   +0.54 1087 |   +0.37 1190 |   -2.04 1788 |  Elon
1020  Elijah Parker             =  +0.91      129  |   +0.22 1415 |   +0.70  836 |   +2.79 1315 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Kamari Jones              =  +0.91      111  |   +0.31 1324 |   +0.60  931 |   -3.71 1945 |  LIU
1022  Marley Zeller             =  +0.91      119  |   +0.57 1069 |   +0.34 1227 |   +7.47  909 |  Cal St. Fullerton
1023  Brayden Boe               =  +0.91      125  |   +0.75  899 |   +0.16 1457 |  +20.50  176 |  Utah St.
1024  Cooper Schwieger          =  +0.91      129  |   +0.43 1193 |   +0.48 1073 |  +17.16  312 |  Florida St.
1025  Adam Harakow              =  +0.91      209  |   +0.01 1646 |   +0.89  657 |   +6.14 1018 |  Western Mich.
1026  Gavin Doty                =  +0.91      189  |   +0.79  863 |   +0.11 1506 |  +12.24  573 |  Syracuse
1027  Sam Wright                =  +0.90      221  |   +1.02  687 |   -0.12 1797 |   +0.43 1526 |  Colgate
1028  Grant Neal                =  +0.90      160  |   +0.46 1160 |   +0.44 1111 |   -3.18 1900 |  Bellarmine
1029  Aginaldo Neto             =  +0.90      321  |   +0.87  811 |   +0.04 1602 |   +7.00  939 |  Boise St.
1030  Tayshawn Comer            =  +0.90      245  |   -0.48 2217 |   +1.38  342 |   +5.24 1090 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Jacob Dar                 =  +0.90      287  |   +0.43 1196 |   +0.47 1079 |   +3.35 1272 |  Rice
1032  Ali Assran                =  +0.90      113  |   +0.00 1652 |   +0.90  655 |   -3.05 1888 |  Cal Poly
1033  Amadou Doumbia            =  +0.89      199  |   -0.09 1761 |   +0.98  591 |   +7.09  934 |  Arkansas St.
1034  Christopher Kirkpatrick   =  +0.89      249  |   +0.96  741 |   -0.06 1729 |   +2.40 1346 |  Princeton
1035  Guillaume Grotzinger      =  +0.89      238  |   +0.30 1332 |   +0.59  946 |   +5.22 1093 |  Loyola Chicago
1036  Hank Alvey                =  +0.89      258  |   +0.47 1145 |   +0.42 1136 |   +2.17 1373 |  Lehigh
1037  Tyrell Ward               =  +0.89       92  |   +0.84  833 |   +0.05 1593 |  +15.65  369 |  VCU
1038  Aidan Hadaway             =  +0.89      161  |   -0.62 2360 |   +1.51  268 |   -1.24 1691 |  Green Bay
1039  Trevon Lewis              =  +0.89       91  |   +0.15 1489 |   +0.73  803 |  -11.35 2612 |  Texas Southern
1040  Davis Fogle               =  +0.88      301  |   +0.25 1383 |   +0.63  899 |   +7.49  907 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Josh Omojafo              =  +0.88      217  |   +0.79  867 |   +0.09 1534 |   +9.51  764 |  South Fla.
1042  CHRIS.JONES               =  +0.87      143  |   +0.06 1599 |   +0.82  723 |   +8.68  827 |  Georgia St.
1043  Danny Delgardo III        =  +0.87      216  |   -0.19 1871 |   +1.06  540 |   +6.29  996 |  N.C. A&T
1044  Gediminas Alisas          =  +0.87      184  |   +1.80  266 |   -0.93 2627 |   +4.78 1134 |  SFA
1045  Jurian Dixon              =  +0.87       83  |   +0.76  887 |   +0.11 1514 |  +20.05  190 |  Virginia
1046  Dhani Miller              =  +0.87      223  |   -0.32 2038 |   +1.19  446 |   +1.65 1426 |  Kent St.
1047  Kevin Overton             =  +0.87      183  |   -0.46 2202 |   +1.33  363 |  +10.93  656 |  Auburn
1048  Braden Frager             =  +0.87      290  |   +1.03  674 |   -0.16 1849 |  +13.88  469 |  Nebraska
1049  Moussa Konare             =  +0.87      137  |   -0.22 1921 |   +1.08  517 |   +1.76 1413 |  Western Ky.
1050  Conrad Martinez           =  +0.87      141  |   +0.24 1393 |   +0.63  907 |  +14.15  447 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Josh Ward                 =  +0.86      271  |   +0.92  770 |   -0.05 1711 |   +4.51 1161 |  Cal St. Fullerton
1052  Julien Gomez              =  +0.86      168  |   +0.45 1168 |   +0.41 1150 |   +6.25 1004 |  Western Mich.
1053  Alier Maluk               =  +0.86      161  |   +0.80  861 |   +0.06 1568 |   +8.72  823 |  McNeese
1054  Buddy Hammer Jr.          =  +0.86      133  |   +0.03 1625 |   +0.83  718 |   +9.61  752 |  Akron
1055  Luke Moore                =  +0.86      193  |   -0.04 1694 |   +0.89  662 |   -4.99 2055 |  Central Ark.
1056  Cameron Lomax             =  +0.85      111  |   +1.67  313 |   -0.83 2546 |  +15.07  407 |  SMU
1057  Bo Ogden                  =  +0.85      126  |   +0.12 1529 |   +0.73  809 |  +20.90  164 |  Texas
1058  Ladji Coulibaly           =  +0.84      115  |   +0.23 1404 |   +0.62  917 |  +12.88  523 |  Seattle U
1059  Josh Pascarelli           =  +0.84      331  |   +0.09 1559 |   +0.75  787 |   +1.64 1427 |  Colorado St.
1060  Amarri Monroe             =  +0.84      185  |   +1.32  497 |   -0.48 2210 |   +9.08  794 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jaen Chatman              =  +0.84       77  |   +0.99  706 |   -0.15 1844 |  +17.62  292 |  Rhode Island
1062  Riley Jacobs              =  +0.84      294  |   +0.24 1391 |   +0.60  937 |   -4.89 2044 |  UMBC
1063  Kaleb Glenn               =  +0.84      144  |   -0.24 1944 |   +1.08  519 |  +12.48  556 |  Michigan St.
1064  Orlando Lovejoy           =  +0.83      298  |   +0.33 1294 |   +0.50 1044 |   -1.41 1712 |  Green Bay
1065  Jayce Nathaniel           =  +0.83      171  |   +0.45 1175 |   +0.39 1176 |   +6.03 1030 |  UIC
1066  Eternity Eguagie          =  +0.83      221  |   +1.28  516 |   -0.45 2164 |   +6.06 1027 |  Rice
1067  Karim Rtail               =  +0.83      158  |   +2.06  183 |   -1.23 2869 |   +2.57 1328 |  Campbell
1068  D.J. Wagner               =  +0.83      274  |   +0.64  993 |   +0.19 1416 |   +4.18 1193 |  Maryland
1069  Bruce Branch III          =  +0.83      289  |   -0.08 1754 |   +0.91  640 |   +9.44  769 |  BYU
1070  John Carter               =  +0.83      183  |   -0.55 2289 |   +1.38  343 |  +11.55  623 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Dusan Makitan             =  +0.83      270  |   +1.47  410 |   -0.65 2385 |   +5.15 1102 |  Ohio
1072  Bilal Abdur-Rahman        =  +0.83      155  |   -0.20 1889 |   +1.02  566 |   +0.78 1485 |  Alabama A&M
1073  Garret Dutro              =  +0.82      101  |   +0.44 1180 |   +0.38 1180 |   -1.68 1745 |  Montana
1074  Cobi Campbell             =  +0.82       88  |   +1.53  385 |   -0.71 2434 |   +6.33  992 |  Liberty
1075  Curtis Williams Jr.       =  +0.82      216  |   +0.16 1487 |   +0.66  874 |  +12.96  516 |  High Point
1076  Devin Vanterpool          =  +0.82       91  |   -0.32 2039 |   +1.14  483 |  +10.45  696 |  Providence
1077  Brandon Garrison          =  +0.82      198  |   +1.78  275 |   -0.97 2664 |   +5.39 1079 |  Alabama
1078  Nikas Stuknys             =  +0.82      165  |   +0.88  801 |   -0.06 1726 |   +5.04 1110 |  UT Martin
1079  Ashley Sims, II           =  +0.82      249  |   +0.14 1497 |   +0.67  863 |   -7.87 2317 |  Southeastern La.
1080  Jacob Bascom              =  +0.82      123  |   -0.25 1958 |   +1.06  537 |   +0.99 1466 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Lee Dort                  =  +0.81       85  |   +0.52 1102 |   +0.29 1294 |   +6.94  946 |  California
1082  Jaylen Smith              =  +0.81      317  |   +1.20  563 |   -0.39 2098 |   +2.85 1311 |  Kansas City
1083  Jaxson Bell               =  +0.81       79  |   +0.22 1414 |   +0.60  939 |   +9.22  783 |  Furman
1084  Rory Hawke                =  +0.81       94  |   +1.34  483 |   -0.53 2265 |  +13.57  482 |  Saint Mary's (CA)
1085  Kendall Campbell          =  +0.81      163  |   +0.41 1211 |   +0.40 1164 |   +4.85 1125 |  ETSU
1086  Jaylin Stewart            =  +0.81      113  |   +1.43  432 |   -0.62 2365 |   +6.28  998 |  SMU
1087  Luke Gray                 =  +0.81      186  |   +0.43 1195 |   +0.38 1181 |   -1.58 1733 |  Oral Roberts
1088  Emmanuel Okorafor         =  +0.80       99  |   +0.64 1002 |   +0.16 1446 |   +9.79  740 |  Wichita St.
1089  Nolan Groves              =  +0.80      141  |   -1.49 2994 |   +2.29   64 |  +12.12  579 |  Minnesota
1090  Ian Inman                 =  +0.80      199  |   +0.68  962 |   +0.12 1499 |   +6.27 1002 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Onyx Nnani                =  +0.80      293  |   -0.35 2067 |   +1.15  477 |   -4.25 1998 |  Bryant
1092  Parker Friedrichsen       =  +0.80      133  |   +0.60 1035 |   +0.20 1398 |   +7.68  891 |  Washington
1093  Clyde Walters             =  +0.80       92  |   -0.01 1670 |   +0.81  731 |  +12.23  575 |  Providence
1094  Aidan Cammann             =  +0.80      154  |   +0.61 1029 |   +0.19 1414 |  +10.05  723 |  Stanford
1095  Jibbe Sicking             =  +0.79      234  |   -0.80 2498 |   +1.59  233 |   +3.78 1227 |  Kansas City
1096  Martay Barnes             =  +0.79      133  |   +0.51 1112 |   +0.27 1311 |  +15.50  380 |  Florida St.
1097  Terrence Brown            =  +0.79      261  |   +0.44 1184 |   +0.35 1218 |   +5.32 1086 |  North Carolina
1098  Aidan Rice                =  +0.78      182  |   +0.04 1612 |   +0.74  793 |   +0.66 1503 |  UC Riverside
1099  Abdramane Siby            =  +0.78      125  |   +0.46 1158 |   +0.32 1255 |  +11.93  594 |  Syracuse
1100  Jalen Wilson              =  +0.78      150  |   -0.39 2119 |   +1.17  469 |   -3.69 1942 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Chris Riddle              =  +0.78       92  |   +0.92  767 |   -0.14 1828 |   +1.18 1451 |  Toledo
1102  Chandler Jackson          =  +0.78      240  |   +1.35  481 |   -0.57 2304 |   -9.90 2505 |  Milwaukee
1103  Chase Walker              =  +0.78      169  |   +2.00  199 |   -1.23 2867 |   +4.58 1152 |  Illinois St.
1104  KJ LaMonte                =  +0.77      240  |   +0.32 1308 |   +0.45 1102 |   -3.62 1935 |  Mercer
1105  Josiah Cunningham         =  +0.77      198  |   +1.01  698 |   -0.24 1943 |   +7.32  919 |  Columbia
1106  Dontrez Williams          =  +0.77      221  |   +0.59 1046 |   +0.18 1426 |   +2.82 1313 |  UNLV
1107  Tyler King                =  +0.77      132  |   -0.53 2265 |   +1.30  380 |   +4.60 1151 |  SIUE
1108  K.J. Windham              =  +0.77      291  |   +0.70  943 |   +0.07 1560 |   +6.01 1031 |  James Madison
1109  Kyle Evans                =  +0.76      144  |   -0.30 2003 |   +1.05  546 |  +13.25  500 |  NC State
1110  Gage Lattimore            =  +0.76      129  |   +0.01 1648 |   +0.75  786 |   +4.07 1203 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Akai Fleming              =  +0.76       96  |   +0.51 1114 |   +0.24 1347 |  +15.30  387 |  Cincinnati
1112  IJ Ezuma                  =  +0.76       76  |   -0.03 1685 |   +0.78  756 |   -4.75 2037 |  Bethune-Cookman
1113  Brooklyn Hicks            =  +0.75      261  |   +0.23 1397 |   +0.51 1031 |   -0.93 1653 |  CSUN
1114  Benicio Leons             =  +0.75      157  |   +0.11 1536 |   +0.63  897 |   -4.10 1984 |  Stonehill
1115  Josiah Shackelford        =  +0.74      244  |   +1.46  413 |   -0.72 2449 |   +4.43 1169 |  Bowling Green
1116  Ponce James               =  +0.74      221  |   -1.02 2683 |   +1.76  174 |   +6.20 1009 |  N.C. A&T
1117  Elmarko Jackson           =  +0.74      314  |   +1.99  200 |   -1.25 2889 |  +10.72  670 |  Georgetown
1118  Jackson Holt              =  +0.74      142  |   +0.04 1618 |   +0.70  834 |   -5.14 2073 |  Eastern Ky.
1119  Quante Berry              =  +0.73      249  |   +0.79  862 |   -0.06 1717 |  +10.37  701 |  Lamar University
1120  Dasonte Bowen             =  +0.73      293  |   +1.02  686 |   -0.29 1987 |   +7.74  887 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Sam Orme                  =  +0.73      177  |   +0.46 1159 |   +0.27 1310 |  +12.46  557 |  Nebraska
1122  Siebe Ledegen             =  +0.73      229  |   +1.33  494 |   -0.60 2338 |   +5.33 1085 |  Ohio
1123  Zander Carter             =  +0.73      254  |   +0.82  850 |   -0.08 1759 |   +2.48 1339 |  Liberty
1124  Omarr Smith               =  +0.73       76  |   +0.58 1056 |   +0.15 1466 |   +0.07 1554 |  New Mexico St.
1125  Isaiah Sutherland         =  +0.73      171  |   +0.63 1004 |   +0.10 1523 |   -1.26 1693 |  Green Bay
1126  Taj Manning               =  +0.73      139  |   +0.05 1608 |   +0.68  845 |  +15.78  362 |  Iowa St.
1127  Solomon Ominu             =  +0.73      141  |   +0.08 1574 |   +0.65  885 |   -6.54 2199 |  LSU New Orleans
1128  TJ Nadeau                 =  +0.73      264  |   +0.34 1277 |   +0.39 1173 |   +1.09 1456 |  Tulane
1129  Al Amadou                 =  +0.73       99  |   +1.38  458 |   -0.66 2393 |   -7.51 2287 |  Milwaukee
1130  Alonzo Clawson-Smith      =  +0.73      207  |   +0.79  865 |   -0.06 1727 |   -8.23 2349 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Jamie Kaiser, Jr.         =  +0.73      308  |   +0.93  761 |   -0.20 1891 |   +3.73 1231 |  Richmond
1132  Pearson Carmichael        =  +0.72      209  |   +0.19 1446 |   +0.53 1015 |   +7.86  879 |  Boise St.
1133  Andy Sigiscar             =  +0.72      170  |   -0.03 1691 |   +0.75  784 |   +4.69 1142 |  LMU (CA)
1134  Isaiah Mbeng              =  +0.72      178  |   +0.59 1053 |   +0.14 1478 |   -0.32 1596 |  Elon
1135  Bradley Floyd             =  +0.72      174  |   -0.97 2642 |   +1.69  195 |   -1.25 1692 |  Austin Peay
1136  Sean Jones                =  +0.72      347  |   +0.22 1417 |   +0.50 1043 |   -0.10 1578 |  Toledo
1137  AJ Clark                  =  +0.72       80  |   +0.26 1364 |   +0.45 1101 |   +3.59 1243 |  VMI
1138  Olivier Rioux             =  +0.72      141  |   +0.46 1165 |   +0.26 1326 |   +3.77 1229 |  UC Irvine
1139  Kaseem Watson             =  +0.72      291  |   +0.26 1366 |   +0.45 1103 |   +3.16 1291 |  East Carolina
1140  Dallas Thomas             =  +0.72      208  |   +0.16 1483 |   +0.56  982 |   +4.77 1136 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Will James, Jr.           =  +0.71      226  |   -0.27 1980 |   +0.99  585 |   +1.06 1460 |  Toledo
1142  Noah Feddersen            =  +0.71      243  |   -0.67 2396 |   +1.38  339 |   +4.94 1119 |  Colorado
1143  Derrick Green             =  +0.71      177  |   -0.85 2539 |   +1.56  243 |   -1.41 1713 |  Coastal Carolina
1144  Jake DiMichele            =  +0.71      163  |   +0.78  876 |   -0.07 1736 |   +7.87  877 |  Duquesne
1145  Naithan George            =  +0.71      357  |   -0.07 1736 |   +0.78  752 |   +9.20  786 |  Pittsburgh
1146  Jeremiah Jones            =  +0.71      225  |   +0.47 1150 |   +0.24 1351 |  +11.02  653 |  Lamar University
1147  Antonio Dorn              =  +0.71      107  |   +0.62 1016 |   +0.08 1541 |  +12.86  526 |  Wake Forest
1148  Ryan Zan                  =  +0.71      315  |   -0.34 2062 |   +1.05  549 |   -0.17 1583 |  New Hampshire
1149  Jadis Jones               =  +0.70      151  |   -0.74 2453 |   +1.44  299 |  +10.83  663 |  Southern California
1150  Xavier McKinney           =  +0.70      133  |   +1.56  363 |   -0.86 2571 |   -0.22 1591 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Ryan Burbach              =  +0.70      152  |   -0.17 1852 |   +0.87  677 |   +4.61 1149 |  Cornell
1152  Kai Shinholster           =  +0.70      121  |   -0.01 1662 |   +0.71  829 |   +4.36 1175 |  Minnesota
1153  Cam Scott                 =  +0.70      271  |   +2.01  197 |   -1.32 2914 |   -0.93 1654 |  Temple
1154  Jason Clarke Jr.          =  +0.70      151  |   +0.17 1466 |   +0.52 1021 |   +2.17 1374 |  IU Indy
1155  Trent Egbiremolen         =  +0.69      396  |   +1.22  541 |   -0.53 2267 |   +3.82 1225 |  Siena
1156  Dallas Gardner            =  +0.69      375  |   +0.69  947 |   +0.00 1637 |   +0.15 1551 |  Ga. Southern
1157  Kris Parker               =  +0.69      158  |   -1.21 2822 |   +1.90  137 |   +8.59  833 |  Kennesaw St.
1158  Oscar Goodman             =  +0.69      109  |   +0.34 1282 |   +0.35 1212 |   +9.91  732 |  Michigan
1159  Noah Lewis                =  +0.69      123  |   +0.32 1302 |   +0.36 1200 |  +10.14  714 |  Wright St.
1160  Boogie Fland              =  +0.68      121  |   +0.41 1209 |   +0.27 1316 |   +3.91 1218 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Amon Dörries              =  +0.68      249  |   +2.08  175 |   -1.40 2970 |   +4.26 1187 |  Richmond
1162  Jonas Nichols             =  +0.68      100  |   +1.13  600 |   -0.45 2175 |   +6.52  973 |  Houston Christian
1163  Bryce Quinet              =  +0.68      329  |   +0.73  909 |   -0.05 1713 |   +1.40 1439 |  Evansville
1164  Maxim Logue               =  +0.68       87  |   -0.29 1991 |   +0.96  601 |   +5.00 1113 |  Memphis
1165  Dylan James               =  +0.67      238  |   -0.54 2269 |   +1.21  433 |  +19.14  218 |  George Washington
1166  Elijah Mahi               =  +0.67      244  |   +0.93  758 |   -0.26 1961 |   +6.27 1001 |  Santa Clara
1167  Jeremy Foumena            =  +0.67      128  |   +0.66  978 |   +0.01 1631 |   +4.19 1192 |  UNLV
1168  Matt Dann                 =  +0.67       80  |   +0.32 1309 |   +0.35 1213 |   -1.22 1686 |  Sam Houston
1169  Ace Buckner               =  +0.67      311  |   +1.62  342 |   -0.95 2650 |   +3.54 1254 |  Clemson
1170  Evan Boisdur              =  +0.67      208  |   +0.21 1422 |   +0.46 1094 |   -1.19 1682 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Jeremy Clayville          =  +0.67      101  |   -0.31 2019 |   +0.98  593 |   -2.76 1858 |  Le Moyne
1172  Sean Pouedet              =  +0.66       89  |   -0.20 1887 |   +0.86  689 |   +6.79  957 |  CSU Bakersfield
1173  Ian Platteeuw             =  +0.66      270  |   -0.12 1798 |   +0.79  748 |  +10.62  677 |  Davidson
1174  Jamarion Davis-Fleming    =  +0.66      103  |   -0.79 2492 |   +1.45  292 |   +5.77 1050 |  Alabama
1175  Abou Magassa              =  +0.66      138  |   +1.13  606 |   -0.47 2191 |   -2.16 1798 |  UNC Asheville
1176  Lazar Djokovic            =  +0.66      245  |   -0.24 1945 |   +0.90  653 |   +7.99  866 |  VCU
1177  Brett Freeman             =  +0.66      140  |   -0.54 2270 |   +1.19  443 |   -1.66 1742 |  Tarleton St.
1178  Bryce Heard               =  +0.65      218  |   +0.07 1583 |   +0.58  961 |   +9.71  745 |  Wichita St.
1179  Caden Symons              =  +0.65      255  |   +0.55 1084 |   +0.11 1515 |   +1.77 1410 |  Evansville
1180  Malachi Richmond          =  +0.65      171  |   +0.62 1018 |   +0.03 1609 |   -7.59 2297 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Tylis Jordan              =  +0.65      341  |   +1.85  240 |   -1.20 2849 |   +6.99  940 |  Georgia Tech
1182  Johnny Kinziger           =  +0.65      311  |   +1.10  624 |   -0.45 2166 |   +2.30 1361 |  Illinois St.
1183  Chendall Weaver           =  +0.65      171  |   +0.36 1263 |   +0.29 1292 |  +16.61  335 |  Houston
1184  Lance Waddles             =  +0.65      326  |   +1.66  321 |   -1.01 2695 |   -1.18 1681 |  Campbell
1185  Trevian Carson            =  +0.65      104  |   +0.36 1257 |   +0.29 1302 |  +12.86  525 |  Cincinnati
1186  Jalin Holland             =  +0.64      219  |   -0.65 2377 |   +1.29  386 |   +5.48 1073 |  Colorado
1187  De'Ante Green             =  +0.64      249  |   +0.34 1273 |   +0.29 1288 |   +7.79  882 |  Tennessee Tech
1188  Jorke Aav                 =  +0.63      147  |   -0.43 2165 |   +1.07  528 |   +1.09 1457 |  Longwood
1189  Chike Ndefo               =  +0.63      113  |   -1.90 3153 |   +2.54   38 |   +8.39  841 |  Towson
1190  Khalil London             =  +0.63      239  |   +0.79  864 |   -0.16 1848 |  -12.66 2705 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Triston Wilson            =  +0.63      283  |   +1.21  556 |   -0.58 2319 |   -6.17 2166 |  Presbyterian
1192  Fabian Flores             =  +0.63      159  |   -0.36 2086 |   +0.99  584 |  +13.03  513 |  DePaul
1193  Khaman Maker              =  +0.62      155  |   -0.09 1757 |   +0.71  822 |   +7.26  921 |  Marshall
1194  Avery Thomas II           =  +0.62      226  |   -0.25 1951 |   +0.87  676 |   +5.66 1061 |  Kennesaw St.
1195  A'lahn Sumler             =  +0.62      327  |   +0.59 1052 |   +0.04 1601 |   +9.28  776 |  Pittsburgh
1196  Kameron Foman             =  +0.62      250  |   +0.60 1040 |   +0.03 1612 |   -6.83 2223 |  Chicago St.
1197  Jake Holmes               =  +0.62      159  |   +0.98  718 |   -0.36 2067 |   -2.48 1833 |  UC San Diego
1198  Chandler Watts            =  +0.62      151  |   +0.41 1208 |   +0.21 1385 |   -3.16 1897 |  Southern Miss.
1199  Dominykas Daubaris        =  +0.62      135  |   +1.14  593 |   -0.52 2257 |   +8.97  807 |  California
1200  Cole Certa                =  +0.62      304  |   +0.21 1419 |   +0.41 1155 |   +3.63 1239 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Kaleb Popotte             =  +0.62       83  |   -0.56 2299 |   +1.18  454 |   -5.53 2101 |  Chicago St.
1202  Adriel Nyorha             =  +0.62      307  |   +0.78  874 |   -0.16 1851 |   +3.36 1271 |  Pacific
1203  Anton Bonke               =  +0.62      122  |   -0.15 1828 |   +0.76  776 |  +12.12  580 |  Michigan St.
1204  Julius Thedford           =  +0.62      173  |   +0.87  806 |   -0.25 1952 |   +4.07 1202 |  Memphis
1205  Adlan Elamin              =  +0.62      115  |   +0.24 1392 |   +0.38 1183 |  +11.87  601 |  Cincinnati
1206  Kajus Kublickas           =  +0.62      239  |   -0.18 1865 |   +0.80  742 |   -0.81 1644 |  South Dakota
1207  Blake Forrest             =  +0.62      199  |   +0.11 1537 |   +0.50 1042 |   -1.26 1694 |  Colgate
1208  Stefanos Spartalis        =  +0.62      304  |   -0.62 2362 |   +1.24  416 |   -8.41 2364 |  Monmouth
1209  Boden Williams            =  +0.61      249  |   +0.73  911 |   -0.12 1807 |   -3.39 1916 |  Oral Roberts
1210  Jazz Gardner              =  +0.61      147  |   -0.38 2102 |   +0.99  588 |   +8.48  836 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Nehemiah Pollard          =  +0.61       94  |   +0.64  996 |   -0.03 1680 |   +3.28 1279 |  Portland St.
1212  Tyler Jackson             =  +0.61      109  |   +0.66  979 |   -0.06 1714 |   -9.17 2434 |  Hampton
1213  Jake Wahlin               =  +0.60      220  |   +0.30 1327 |   +0.30 1280 |   +8.73  822 |  BYU
1214  Evan Stinson              =  +0.60      175  |   -0.55 2281 |   +1.14  478 |   +4.36 1173 |  Stanford
1215  Aaron Goldstein           =  +0.60      125  |   +1.09  627 |   -0.49 2229 |   +2.46 1341 |  South Alabama
1216  Nic Codie                 =  +0.60      124  |   -0.91 2583 |   +1.50  272 |  +10.62  678 |  SMU
1217  Jackson Williams          =  +0.60       81  |   +0.13 1515 |   +0.47 1088 |  +12.38  564 |  Duquesne
1218  Jordan Watford            =  +0.59      319  |   +1.79  273 |   -1.19 2841 |   -4.15 1986 |  Queens (NC)
1219  Ben Shtolzberg            =  +0.59      150  |   +0.42 1199 |   +0.17 1444 |  +15.27  389 |  Murray St.
1220  Ryan Hunt                 =  +0.59      122  |   +0.71  932 |   -0.12 1799 |  +13.04  512 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Jahki Gupton              =  +0.59      121  |   +2.47   98 |   -1.88 3148 |   -6.80 2219 |  Norfolk St.
1222  Jackson Rasmussen         =  +0.59       77  |   +0.22 1418 |   +0.37 1192 |  +18.37  252 |  Oregon St.
1223  Kiyan Anthony             =  +0.59      185  |   -0.08 1745 |   +0.66  872 |   +7.33  916 |  Syracuse
1224  Kerem Konan               =  +0.59      270  |   +0.15 1492 |   +0.44 1119 |   +6.84  953 |  Duquesne
1225  Dylan Darling             =  +0.58      291  |   -0.75 2459 |   +1.33  366 |  +10.02  724 |  Grand Canyon
1226  Arturo Dean               =  +0.58      260  |   +0.38 1238 |   +0.20 1397 |   +4.94 1118 |  UCF
1227  Dominykas Pleta           =  +0.58      175  |   -0.20 1894 |   +0.78  758 |  +11.94  590 |  Iowa St.
1228  Sayon Keita               =  +0.58      189  |   +0.69  953 |   -0.11 1788 |   +4.52 1159 |  North Carolina
1229  Oliver Junker             =  +0.58      103  |   +0.39 1237 |   +0.19 1409 |   -1.16 1677 |  North Dakota St.
1230  Josh Goodwin              =  +0.58       90  |   -0.05 1711 |   +0.63  901 |   +2.23 1369 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Rylie Marshall            =  +0.58       83  |   -0.10 1775 |   +0.68  858 |   -1.93 1774 |  Central Ark.
1232  Bryce Ruglass Dortch      =  +0.58      127  |   -0.21 1905 |   +0.78  759 |  +11.14  641 |  Notre Dame
1233  Braylon Wenger            =  +0.58      275  |   -0.30 2001 |   +0.87  675 |   +3.48 1261 |  Louisiana Tech
1234  Kole Williams             =  +0.57      160  |   +0.34 1278 |   +0.24 1360 |   -3.19 1901 |  Le Moyne
1235  Jeff Nwankwo              =  +0.57      254  |   -0.15 1830 |   +0.72  811 |   +0.02 1558 |  Youngstown St.
1236  Jaidyn Coon               =  +0.57       93  |   +0.39 1232 |   +0.18 1419 |  +14.61  428 |  Iowa
1237  Jalyn Collingwood         =  +0.57       90  |   +0.23 1405 |   +0.34 1225 |   +8.96  808 |  Mississippi St.
1238  Jaiden Glover-Toscano     =  +0.57      284  |   -0.01 1666 |   +0.58  965 |   +6.05 1029 |  Saint Joseph's
1239  Matija Samar              =  +0.57      171  |   +1.45  422 |   -0.88 2585 |   +4.83 1130 |  Kansas City
1240  Kaiden Bailey             =  +0.57      127  |   +0.05 1603 |   +0.52 1025 |  +11.37  631 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Josiah Parker             =  +0.57      187  |   +0.85  821 |   -0.29 1986 |  +10.07  718 |  Georgetown
1242  Derrion Reid              =  +0.57      264  |   -0.09 1759 |   +0.66  878 |   +8.28  847 |  Oklahoma
1243  Isaac Celiscar            =  +0.57      235  |   -0.18 1862 |   +0.74  790 |  +10.70  671 |  Baylor
1244  Sean Logan                =  +0.57      276  |   -0.87 2558 |   +1.44  303 |   +5.07 1106 |  Saint Joseph's
1245  Paulius Narvilas          =  +0.57      248  |   +0.89  798 |   -0.32 2033 |   +2.12 1378 |  VMI
1246  Harrison Beauchamp        =  +0.56      100  |   +1.07  644 |   -0.51 2247 |   -5.50 2099 |  Central Ark.
1247  Jaziah Harper             =  +0.56      161  |   +1.80  265 |   -1.24 2876 |   -2.65 1849 |  North Dakota St.
1248  Jonathan Sanderson        =  +0.56      170  |   +0.67  974 |   -0.11 1786 |   +8.46  838 |  Notre Dame
1249  Ousseynou Sambe           =  +0.56      134  |   -0.28 1985 |   +0.84  706 |   +3.38 1270 |  UT Martin
1250  Lenny Anigbata            =  +0.56      229  |   +0.60 1037 |   -0.04 1693 |   +3.10 1299 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Zack Davidson             =  +0.56      178  |   +0.13 1518 |   +0.43 1127 |   +3.19 1289 |  Hawaii
1252  Bryson Lucas              =  +0.56      274  |   +1.67  314 |   -1.12 2785 |   -2.61 1847 |  FGCU
1253  Jonas Boulefaa            =  +0.56      149  |   +0.69  948 |   -0.13 1823 |  +14.65  423 |  Murray St.
1254  Linus Holmstrom           =  +0.55      216  |   +0.61 1026 |   -0.06 1720 |   +0.03 1557 |  Youngstown St.
1255  Mekai Johnson             =  +0.55      111  |   -0.57 2303 |   +1.12  493 |   +6.06 1028 |  Saint Joseph's
1256  Milhan Charles            =  +0.55      124  |   +0.48 1138 |   +0.07 1563 |   +6.11 1022 |  Fla. Atlantic
1257  Jay Tyler                 =  +0.55      196  |   +0.38 1239 |   +0.16 1447 |   +3.07 1301 |  Louisiana Tech
1258  Chase Martin              =  +0.55      162  |   -0.14 1819 |   +0.69  838 |   -0.66 1627 |  Oral Roberts
1259  Jay Rodgers               =  +0.55       93  |   +0.21 1420 |   +0.33 1238 |  +10.53  688 |  Penn St.
1260  Antoine Hurns             =  +0.54      114  |   -0.63 2365 |   +1.17  467 |   +9.80  739 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Mitchell Taylor           =  +0.54      154  |   -0.54 2279 |   +1.08  515 |   +0.26 1543 |  South Carolina St.
1262  Tyler Harris              =  +0.54       84  |   -0.90 2579 |   +1.44  300 |   +5.85 1040 |  UNLV
1263  Precious Idiaru           =  +0.54      231  |   +0.95  742 |   -0.42 2129 |   +0.29 1542 |  IU Indy
1264  Tai Turnage               =  +0.54      211  |   +0.86  819 |   -0.32 2032 |   -1.99 1782 |  Quinnipiac
1265  Jason Fontenet II         =  +0.53      241  |   +0.40 1220 |   +0.13 1481 |  +12.13  577 |  Rhode Island
1266  Christian Williams        =  +0.53      246  |   +0.87  810 |   -0.34 2048 |   +4.18 1194 |  Cal St. Fullerton
1267  Douglas Langford          =  +0.53      180  |   +0.31 1314 |   +0.21 1378 |   +5.96 1033 |  Columbia
1268  Jamarion Batemon          =  +0.52      229  |   +0.16 1485 |   +0.37 1198 |  +12.38  561 |  Iowa St.
1269  Kai Rogers                =  +0.52      166  |   -0.29 1999 |   +0.82  728 |   +6.47  978 |  Oklahoma
1270  Darius Adams              =  +0.52      175  |   -0.06 1724 |   +0.58  958 |  +12.45  558 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Felipe Quinones           =  +0.52      290  |   +1.55  368 |   -1.03 2715 |   +3.18 1290 |  Fla. Atlantic
1272  Ryan Lafferty             =  +0.52      139  |   -0.06 1725 |   +0.58  959 |   +0.35 1538 |  Idaho
1273  RJ Jones                  =  +0.52      141  |   +0.49 1131 |   +0.03 1610 |   +0.85 1479 |  Washington St.
1274  Makhan Diouf              =  +0.52      160  |   -0.31 2023 |   +0.83  715 |   -2.23 1807 |  Lindenwood
1275  Martin Giant              =  +0.52      103  |   +0.98  719 |   -0.46 2179 |   -0.67 1628 |  UNC Greensboro
1276  Ernest Shelton            =  +0.52      239  |   +0.77  883 |   -0.25 1954 |  +12.78  531 |  Boston College
1277  Jon Mekonnen              =  +0.52      227  |   +1.45  421 |   -0.93 2638 |   +5.23 1092 |  South Dakota St.
1278  Maruan Cicic              =  +0.52      122  |   +1.04  665 |   -0.53 2260 |   -1.55 1728 |  Green Bay
1279  Elijah Gertrude           =  +0.51      196  |   -0.04 1703 |   +0.56  981 |  +13.18  503 |  Virginia
1280  Cameron Fens              =  +0.51       75  |   +0.25 1381 |   +0.26 1325 |   +9.01  799 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Ethan Croley              =  +0.51      251  |   +1.50  399 |   -0.99 2682 |   -2.72 1855 |  Jacksonville St.
1282  Gus Yalden                =  +0.51      101  |   +0.49 1134 |   +0.02 1614 |   +3.75 1230 |  Vermont
1283  Marcus Kell               =  +0.51      233  |   +0.68  967 |   -0.17 1854 |   +5.52 1070 |  Furman
1284  Jeremy Lorenz             =  +0.51      312  |   +1.23  540 |   -0.72 2445 |   +3.03 1304 |  St. Thomas (MN)
1285  Deywilk Tavarez           =  +0.51      124  |   +1.11  618 |   -0.60 2345 |   -3.92 1964 |  Hofstra
1286  Gerard O'Keefe            =  +0.51      292  |   +0.20 1438 |   +0.30 1271 |   +4.94 1120 |  Columbia
1287  Brandon Jennings          =  +0.51      221  |   +1.46  418 |   -0.95 2652 |   +6.84  952 |  VCU
1288  Chad Cook                 =  +0.51      114  |   -1.24 2835 |   +1.75  180 |   +3.52 1257 |  Richmond
1289  TJ Power                  =  +0.51      367  |   +0.51 1115 |   -0.01 1647 |   +1.88 1399 |  Penn
1290  Mohammad Habhab           =  +0.51      267  |   +0.16 1481 |   +0.35 1222 |   +1.34 1442 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Tyrin Jones               =  +0.50      324  |   +1.10  625 |   -0.59 2336 |   +0.16 1549 |  UNLV
1292  Jaylen Alexander          =  +0.50      190  |   -1.47 2983 |   +1.97  118 |   -1.03 1666 |  Kansas St.
1293  Sean Cusano               =  +0.50      114  |   +1.09  628 |   -0.59 2327 |   +4.57 1153 |  Chattanooga
1294  Jayden Pretty             =  +0.50      111  |   +0.16 1475 |   +0.34 1233 |   +0.77 1488 |  South Carolina St.
1295  Jhett Carter              =  +0.50      207  |   +0.76  889 |   -0.26 1955 |   -1.05 1668 |  Wofford
1296  Oskar Giltay              =  +0.50      134  |   -0.45 2189 |   +0.95  614 |   +9.55  760 |  UConn
1297  Tianhao (Howie) Wu        =  +0.50      124  |   +0.26 1371 |   +0.23 1362 |  -14.58 2816 |  Mississippi Val.
1298  Erik Makke                =  +0.50      215  |   +1.26  521 |   -0.77 2497 |   +3.03 1303 |  SFA
1299  Brady MacAdams            =  +0.49       99  |   -0.33 2046 |   +0.82  719 |   +2.38 1350 |  Marist
1300  David Terrell Jr.         =  +0.49      226  |   -0.10 1769 |   +0.59  949 |  +11.02  652 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Stas Sivka                =  +0.49      172  |   +0.71  933 |   -0.21 1905 |   -0.05 1571 |  William & Mary
1302  Isaiah Howard             =  +0.49      281  |   -0.13 1814 |   +0.63  905 |   -2.71 1853 |  Grambling
1303  Spencer Ahrens            =  +0.49      294  |   +1.81  259 |   -1.32 2918 |   +6.19 1011 |  Boise St.
1304  Marqui Worthy             =  +0.49      243  |   +1.12  613 |   -0.63 2373 |   +4.97 1116 |  San Diego
1305  Jayden Ndjigue            =  +0.49       82  |   -0.21 1919 |   +0.70  831 |   -1.08 1670 |  Massachusetts
1306  Andrew Osasuyi            =  +0.49       95  |   -0.28 1981 |   +0.77  774 |   +7.23  925 |  Georgia
1307  Eren Banks                =  +0.49      179  |   +0.30 1333 |   +0.19 1413 |   +0.00 1562 |  App State
1308  LaDricus Pittman          =  +0.49      237  |   +0.72  919 |   -0.23 1926 |   -0.48 1614 |  Drexel
1309  Oliver Kanden             =  +0.49      109  |   +1.34  486 |   -0.85 2565 |   +1.79 1407 |  Pepperdine
1310  Augustus Gerhart          =  +0.48      218  |   +0.41 1207 |   +0.07 1564 |   +3.20 1285 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jamier Jones              =  +0.48      207  |   +0.25 1377 |   +0.23 1366 |  +11.05  650 |  Missouri
1312  Ethan Elliott             =  +0.48      116  |   -0.17 1853 |   +0.65  886 |   +4.46 1164 |  Northern Ky.
1313  Alon Michaeli             =  +0.48      131  |   -0.19 1875 |   +0.67  870 |   +7.84  880 |  Saint Louis
1314  Wei Lin                   =  +0.48      130  |   +0.71  927 |   -0.23 1936 |   +4.63 1147 |  Oregon
1315  Cam Thrower               =  +0.47      130  |   +0.38 1243 |   +0.09 1535 |   -0.99 1663 |  Elon
1316  Tom Stoiber               =  +0.47       78  |   -0.65 2383 |   +1.12  489 |  +10.65  674 |  Davidson
1317  Jordan Pyke               =  +0.47      278  |   +0.93  756 |   -0.47 2193 |   +7.93  871 |  Arkansas St.
1318  Dillon Watt               =  +0.46      247  |   +0.21 1425 |   +0.26 1335 |   -0.33 1599 |  Army West Point
1319  Terry McMorris            =  +0.46      192  |   -0.34 2056 |   +0.80  737 |   +3.55 1252 |  San Diego
1320  Jayden Harrington         =  +0.46      111  |   -0.81 2510 |   +1.27  397 |   -1.12 1675 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Jerimiyah Smith           =  +0.46      103  |   +0.04 1619 |   +0.42 1132 |   +2.36 1353 |  UT Arlington
1322  Ethan Taylor              =  +0.46      118  |   +0.51 1119 |   -0.05 1704 |  +11.50  627 |  Michigan St.
1323  Dante Censori-Hercules    =  +0.46      144  |   -0.07 1740 |   +0.53 1014 |   -0.76 1639 |  Portland
1324  Angelo Brizzi             =  +0.46       85  |   +0.38 1241 |   +0.07 1553 |   +9.00  803 |  North Carolina
1325  Cade Bennett              =  +0.45      160  |   +1.18  570 |   -0.73 2458 |   -3.81 1956 |  Northern Ariz.
1326  Baye Fall                 =  +0.45      108  |   +0.04 1615 |   +0.41 1143 |   +3.52 1255 |  Fresno St.
1327  Christophe Pare           =  +0.45      105  |   -1.00 2665 |   +1.46  290 |   -7.99 2333 |  UIW
1328  Malick Kordel             =  +0.45      131  |   +0.10 1551 |   +0.35 1219 |   +9.16  787 |  Minnesota
1329  Armon Almuttar            =  +0.45       89  |   -0.11 1783 |   +0.56  987 |   -4.00 1975 |  Northwestern St.
1330  Chace Holley              =  +0.45      169  |   -0.62 2356 |   +1.07  527 |   +3.97 1209 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Dominic Pangonis          =  +0.45      111  |   +0.65  987 |   -0.20 1893 |  +11.50  626 |  Wright St.
1332  Sam Walters               =  +0.45      185  |   +0.48 1139 |   -0.03 1679 |   -2.78 1862 |  Troy
1333  Logan Duncomb             =  +0.45      281  |   +1.71  302 |   -1.27 2891 |  +11.10  644 |  Notre Dame
1334  Okku Federiko             =  +0.44      250  |   +0.03 1623 |   +0.41 1153 |   -0.14 1580 |  Northwestern
1335  Mikehi Williams           =  +0.44      179  |   +0.90  786 |   -0.46 2182 |   +3.51 1259 |  Cornell
1336  Evan Ashe                 =  +0.44      174  |   +0.23 1402 |   +0.21 1379 |   -1.15 1676 |  Binghamton
1337  Shane Blakeney            =  +0.44      129  |   +0.44 1187 |   +0.00 1638 |  +11.06  647 |  South Carolina
1338  Mike Broxton jr           =  +0.44      118  |   +0.69  958 |   -0.25 1951 |   -1.83 1769 |  UTSA
1339  Nikola Janicic            =  +0.44      159  |   -0.35 2075 |   +0.79  747 |   +4.26 1186 |  UT Martin
1340  LJ Hackman                =  +0.44      189  |   +0.73  908 |   -0.30 2008 |   -1.22 1687 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Hudson Mayes              =  +0.43      214  |   +1.13  598 |   -0.70 2431 |   +8.77  817 |  New Mexico
1342  Jaden Tengan              =  +0.43      321  |   +1.98  202 |   -1.55 3038 |   -5.79 2134 |  Long Beach St.
1343  Tyler Behrend             =  +0.42      155  |   +0.39 1231 |   +0.03 1607 |   +9.39  772 |  Grand Canyon
1344  Marcus Adams Jr.          =  +0.42       99  |   -0.79 2489 |   +1.21  427 |   +0.43 1525 |  Hawaii
1345  Ashton Simmons            =  +0.42       87  |   +0.61 1033 |   -0.18 1874 |   +6.97  944 |  SFA
1346  Luke Skaljac              =  +0.42      182  |   +0.30 1335 |   +0.13 1489 |   +6.36  988 |  Miami (OH)
1347  Devon Pryor               =  +0.42      225  |   -0.15 1827 |   +0.57  969 |   -2.30 1813 |  UTRGV
1348  Charles Johnston          =  +0.42      238  |   +1.51  394 |   -1.09 2764 |   +4.84 1128 |  Furman
1349  Jean Lafleur              =  +0.42       91  |   -0.13 1808 |   +0.55  998 |  -13.21 2736 |  ULM
1350  Jaeden Roberts            =  +0.42      185  |   +0.30 1329 |   +0.11 1507 |   -2.90 1874 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Mookie Cook               =  +0.41      185  |   +0.61 1028 |   -0.20 1888 |   +4.24 1189 |  San Jose St.
1352  Terrance Arceneaux        =  +0.41      145  |   +0.21 1427 |   +0.20 1389 |  +16.32  346 |  George Washington
1353  Kendrick De Luna          =  +0.41      143  |   +0.24 1387 |   +0.17 1439 |   +5.06 1108 |  Cal St. Fullerton
1354  Isaiah Chappell           =  +0.41      246  |   +0.23 1400 |   +0.18 1418 |   +3.59 1244 |  UC Davis
1355  Kai Simpson               =  +0.41      245  |   +0.10 1557 |   +0.31 1262 |   -7.06 2246 |  Northwestern St.
1356  Erich Harding             =  +0.41      162  |   -1.11 2745 |   +1.52  261 |   +3.51 1258 |  Marshall
1357  Kevin Paul Jr.            =  +0.41      137  |   +0.47 1153 |   -0.06 1722 |   +0.95 1471 |  Alabama A&M
1358  Jeremy Elyzee             =  +0.40      288  |   +1.39  450 |   -0.99 2681 |   +2.80 1314 |  UAB
1359  Jonathan Griman           =  +0.40      102  |   -0.11 1789 |   +0.52 1029 |   +6.72  967 |  Arizona St.
1360  Fallou Diagne             =  +0.40       96  |   +0.56 1075 |   -0.16 1847 |   -2.04 1789 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Sebastian Mack            =  +0.40      280  |   +0.45 1167 |   -0.05 1710 |   +0.73 1493 |  UNLV
1362  Kristian Gonzalez         =  +0.40      216  |   +0.54 1088 |   -0.14 1830 |   -0.72 1635 |  Idaho
1363  Izaiah Pasha              =  +0.40      193  |   -0.28 1982 |   +0.67  862 |   +7.24  924 |  Duquesne
1364  Trap Johnson              =  +0.39      265  |   -0.23 1934 |   +0.63  908 |   +1.32 1443 |  VMI
1365  Luke Jack                 =  +0.39      125  |   -0.67 2398 |   +1.06  536 |   -5.71 2124 |  Lipscomb
1366  Gavin Lowe                =  +0.39      295  |   +0.72  917 |   -0.33 2042 |   -7.47 2283 |  Weber St.
1367  Ronnie Harrison           =  +0.39      242  |   +0.33 1293 |   +0.06 1566 |   -1.43 1715 |  Washington St.
1368  Owen Bronston, Jr.        =  +0.39      134  |   +0.16 1476 |   +0.23 1368 |   -3.28 1906 |  Cleveland St.
1369  Marin Petkov              =  +0.39      101  |   -0.34 2060 |   +0.73  807 |   +3.56 1250 |  Ohio
1370  Landon Clark              =  +0.39      246  |   +0.47 1148 |   -0.09 1761 |   +0.62 1506 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Vasileious Pourlidas      =  +0.38      137  |   +0.85  823 |   -0.47 2190 |   +5.92 1034 |  N.C. A&T
1372  Yoav Berman               =  +0.38      269  |   +0.52 1109 |   -0.13 1822 |   +5.87 1038 |  Duquesne
1373  Brycen Blaine             =  +0.38      328  |   -0.99 2660 |   +1.37  346 |   +2.68 1320 |  East Carolina
1374  Malick Diallo             =  +0.38      133  |   -0.64 2369 |   +1.02  570 |   +2.54 1332 |  Loyola Chicago
1375  Kevon Vanderhorst         =  +0.38      356  |   -0.96 2635 |   +1.34  361 |   +0.02 1559 |  Iona
1376  Mason Jones               =  +0.38      239  |   -0.96 2638 |   +1.34  360 |   -4.70 2031 |  Ball St.
1377  Tijan Saine Jr.           =  +0.38      267  |   +0.93  757 |   -0.56 2289 |   +2.66 1322 |  FIU
1378  Michael Belle             =  +0.37      144  |   +0.38 1248 |   -0.00 1640 |   +6.89  948 |  VCU
1379  Christian King            =  +0.37      172  |   +0.96  730 |   -0.59 2325 |   -0.36 1602 |  Montana St.
1380  Daemon Ely                =  +0.37      103  |   -0.14 1816 |   +0.51 1033 |   +0.86 1478 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Federico Grani            =  +0.37       97  |   -0.02 1675 |   +0.39 1172 |  +11.06  648 |  New Mexico
1382  Victor Okojie             =  +0.37      347  |   +0.07 1587 |   +0.30 1272 |   +0.10 1552 |  UMass Lowell
1383  Pace Prosser              =  +0.37      417  |   +1.51  392 |   -1.14 2806 |   +3.00 1306 |  Siena
1384  Elias Obenyah             =  +0.37      123  |   -0.01 1661 |   +0.38 1185 |   +3.92 1217 |  Stanford
1385  Benny Gealer              =  +0.37      211  |   +0.31 1323 |   +0.06 1571 |   +5.06 1107 |  UIC
1386  Darius Ratliff            =  +0.37      213  |   +0.44 1177 |   -0.08 1748 |  +14.65  422 |  Southern California
1387  Tajuan Simpkins           =  +0.37      202  |   +1.54  380 |   -1.17 2823 |   +7.57  896 |  Mississippi St.
1388  Damarion Winston          =  +0.37      109  |   -1.15 2779 |   +1.51  265 |   -2.99 1882 |  A&M-Corpus Christi
1389  Zach Kinziger             =  +0.36      117  |   +0.78  873 |   -0.42 2130 |   +5.57 1067 |  Wisconsin
1390  Cole Cloer                =  +0.36      219  |   +0.13 1523 |   +0.24 1352 |   +2.58 1327 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Nick Petronio             =  +0.36      281  |   +0.46 1161 |   -0.09 1770 |   +3.30 1276 |  Delaware
1392  Timoty van der Knaap      =  +0.36      175  |   -1.09 2735 |   +1.45  291 |   -2.38 1821 |  Bradley
1393  Kaden Magwood             =  +0.36      125  |   -0.37 2091 |   +0.72  812 |  +10.57  686 |  Murray St.
1394  Nedas Raupelis            =  +0.36      165  |   +0.63 1013 |   -0.27 1970 |  +10.09  717 |  Rhode Island
1395  Caden Bell                =  +0.36      212  |   +0.39 1236 |   -0.03 1677 |   -2.93 1877 |  UTRGV
1396  Trey Williams Jr          =  +0.35      131  |   +0.06 1591 |   +0.29 1293 |   +0.93 1473 |  Missouri St.
1397  Tre Powell                =  +0.35      110  |   +0.92  772 |   -0.56 2300 |  -10.86 2577 |  Alabama St.
1398  John Bol                  =  +0.35      209  |   -0.08 1744 |   +0.43 1131 |   +6.27 1000 |  UCF
1399  Jayden Dawson             =  +0.35      209  |   -0.19 1885 |   +0.54 1000 |   +3.64 1238 |  Loyola Chicago
1400  Issac Williamson          =  +0.35      188  |   -1.11 2750 |   +1.46  287 |   -0.21 1588 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Elijah Brooks             =  +0.35      177  |   +0.26 1373 |   +0.09 1533 |   -1.73 1754 |  FGCU
1402  Joshua Skinner            =  +0.34      146  |   -1.32 2902 |   +1.66  205 |   -7.96 2329 |  LIU
1403  BJ Ranson                 =  +0.34      285  |   -0.31 2024 |   +0.65  882 |   +4.62 1148 |  Saint Joseph's
1404  JT Pettigrew              =  +0.34      230  |   +0.43 1198 |   -0.09 1760 |   +1.92 1395 |  Valparaiso
1405  CJ Jones                  =  +0.33      267  |   -0.54 2267 |   +0.87  684 |   +1.96 1390 |  Pacific
1406  Preston Turner            =  +0.33      134  |   -1.12 2755 |   +1.45  296 |   -0.39 1606 |  UTSA
1407  Jaxson Ford               =  +0.33      146  |   -0.30 2007 |   +0.62  910 |   -5.62 2115 |  East Texas A&M
1408  Karl Poom                 =  +0.32      148  |   +1.03  669 |   -0.71 2438 |   -4.40 2009 |  North Dakota St.
1409  Jordan Clayton            =  +0.32      303  |   +0.10 1556 |   +0.22 1375 |   -0.39 1605 |  Massachusetts
1410  Saliou Niang              =  +0.32      257  |   +0.47 1146 |   -0.15 1842 |  +13.84  471 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Tristan Burth             =  +0.32      213  |   -0.74 2455 |   +1.06  541 |   -1.95 1778 |  New Haven
1412  Ryan Mela                 =  +0.32      191  |   -0.24 1941 |   +0.56  990 |   +1.65 1425 |  Providence
1413  Luke Rasmussen            =  +0.32      229  |   -0.20 1902 |   +0.52 1023 |   +3.67 1235 |  Marshall
1414  Bailey Nunn               =  +0.32      184  |   +0.26 1368 |   +0.05 1581 |   +5.33 1084 |  Cal St. Fullerton
1415  Myles Mayfield            =  +0.31      295  |   +0.52 1106 |   -0.21 1900 |   -4.74 2034 |  UNC Asheville
1416  Vice Zanki                =  +0.31       99  |   +0.18 1456 |   +0.13 1483 |   -0.06 1573 |  La Salle
1417  Manie Joses               =  +0.31       94  |   -0.58 2311 |   +0.89  663 |   +1.68 1419 |  Hawaii
1418  Mike Williams III         =  +0.31       83  |   -0.65 2381 |   +0.96  602 |   +3.89 1222 |  Tulsa
1419  Kam Burton                =  +0.31      237  |   +1.80  269 |   -1.49 3016 |   -0.21 1587 |  La Salle
1420  Anton Strelnikov          =  +0.31      135  |   +0.19 1450 |   +0.12 1498 |   +1.76 1412 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Ethan Simmon              =  +0.31      147  |   -1.19 2805 |   +1.49  275 |   +6.30  994 |  Stony Brook
1422  Isaiah Malone             =  +0.31      160  |   +0.78  871 |   -0.48 2208 |   +3.10 1300 |  UCF
1423  Jacob McFarland           =  +0.31       79  |   +0.59 1045 |   -0.29 1990 |   +3.83 1224 |  Pacific
1424  Michael Madueme           =  +0.30      165  |   -1.05 2699 |   +1.35  357 |   +5.15 1101 |  Columbia
1425  Ethan Lin                 =  +0.30      197  |   +0.99  705 |   -0.69 2422 |   +2.26 1364 |  Penn
1426  Mathieu Grujicic          =  +0.30      253  |   +0.18 1457 |   +0.12 1500 |   -1.94 1775 |  Radford
1427  Anthony Isaac Jr.         =  +0.30      215  |   +0.11 1546 |   +0.19 1405 |   -1.86 1771 |  Purdue Fort Wayne
1428  Victory Onuetu            =  +0.30       99  |   -1.26 2848 |   +1.55  247 |   +5.80 1046 |  Wisconsin
1429  Josiah Moore              =  +0.29      243  |   +0.08 1569 |   +0.21 1382 |   +1.27 1445 |  Tulane
1430  Kyle Waltz                =  +0.29      145  |   +1.07  645 |   -0.78 2507 |   +6.67  968 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Cale Barclay              =  +0.29      190  |   +0.42 1201 |   -0.13 1819 |   -9.07 2426 |  Southern Utah
1432  Jayden Harris             =  +0.29      278  |   +0.21 1432 |   +0.08 1542 |   -0.31 1595 |  UMass Lowell
1433  Xavier Amos               =  +0.29      117  |   -0.50 2240 |   +0.79  745 |   +5.17 1099 |  Loyola Chicago
1434  Terron Garrett            =  +0.29      197  |   +0.71  922 |   -0.43 2139 |   +2.13 1377 |  Valparaiso
1435  Dwayne Pierce             =  +0.28      258  |   +0.21 1424 |   +0.07 1557 |   -4.63 2027 |  Grambling
1436  Noah Mendy                =  +0.28      202  |   +0.59 1050 |   -0.31 2014 |   +3.46 1263 |  FIU
1437  Jabez Jenkins             =  +0.28      213  |   -0.69 2410 |   +0.97  599 |   +1.50 1431 |  Belmont
1438  Joshua Obiora             =  +0.28      279  |   +0.60 1039 |   -0.32 2031 |   -0.97 1660 |  Delaware St.
1439  Ose Okojie                =  +0.28       79  |   +0.09 1565 |   +0.19 1411 |   +3.54 1253 |  Howard
1440  Quentin Duncan            =  +0.28      152  |   -0.11 1793 |   +0.39 1168 |   -6.86 2226 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Brayden Young             =  +0.28      205  |   -1.20 2816 |   +1.48  283 |   -1.17 1679 |  Northeastern
1442  Sheek Pearson             =  +0.27      103  |   +0.28 1348 |   -0.01 1655 |   +9.46  765 |  Saint Louis
1443  Oliver Kullamäe           =  +0.26      172  |   +0.45 1169 |   -0.19 1880 |   +4.65 1145 |  San Jose St.
1444  Donovan Williams Jr.      =  +0.26       92  |   +1.06  651 |   -0.80 2517 |   +9.13  790 |  Georgia
1445  Justin Bolis              =  +0.26      240  |   +0.43 1190 |   -0.17 1859 |   -7.13 2254 |  Omaha
1446  Jaden Steppe              =  +0.26      172  |   +0.76  892 |   -0.49 2226 |   -0.90 1650 |  Montana St.
1447  Malik Shackleford         =  +0.26       83  |   +0.71  929 |   -0.45 2162 |  -12.85 2716 |  Coppin St.
1448  CJ Beaumont               =  +0.26       97  |   -0.10 1779 |   +0.36 1205 |   +6.20 1010 |  Kennesaw St.
1449  Dallas Hobbs              =  +0.26      206  |   +0.06 1598 |   +0.20 1396 |   +0.56 1510 |  Rice
1450  Andrija Vukovic           =  +0.26       77  |   +1.28  517 |   -1.02 2708 |  +16.25  349 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Caden Pierce              =  +0.26      232  |   -0.10 1778 |   +0.36 1208 |   +1.99 1388 |  Purdue
1452  Uriah Tenette             =  +0.25      232  |   -0.04 1700 |   +0.30 1281 |   +6.96  945 |  New Mexico
1453  Abdullah Ahmed            =  +0.25      171  |   -1.41 2950 |   +1.66  206 |   -0.70 1632 |  Massachusetts
1454  Carlos Varela             =  +0.25      222  |   -0.81 2511 |   +1.06  534 |   -5.79 2133 |  UMBC
1455  Nes Emeneke               =  +0.25      123  |   -0.60 2336 |   +0.85  697 |   +1.78 1408 |  UC Irvine
1456  EJ Vernon                 =  +0.25      155  |   -0.74 2450 |   +0.99  590 |   +2.07 1382 |  Boston U.
1457  Japhet Moupadele          =  +0.25      162  |   -0.29 1992 |   +0.54 1009 |   -2.26 1809 |  Youngstown St.
1458  James O'Donnell           =  +0.25      127  |   -0.44 2184 |   +0.69  841 |   -0.00 1567 |  Portland
1459  Makhi Leach               =  +0.25      262  |   +1.17  576 |   -0.93 2630 |   +3.23 1282 |  Bowling Green
1460  Yaroslav Nikonov          =  +0.24      315  |   +0.61 1027 |   -0.37 2081 |   -1.95 1776 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Aaron Ekwere              =  +0.24      288  |   -0.47 2213 |   +0.71  821 |   -3.72 1947 |  The Citadel
1462  Jalen Langsy              =  +0.24      307  |   +0.56 1079 |   -0.31 2022 |   +1.59 1428 |  South Alabama
1463  Justin McBride            =  +0.24      106  |   +0.22 1413 |   +0.02 1620 |   +6.23 1007 |  Kentucky
1464  Filip Malesevic           =  +0.24       82  |   +0.58 1054 |   -0.35 2056 |  +14.31  441 |  Arizona St.
1465  Elijah Flowers            =  +0.24       80  |   -0.17 1860 |   +0.41 1147 |   -5.55 2105 |  Holy Cross
1466  Christopher Parker        =  +0.23      132  |   -1.16 2784 |   +1.39  331 |   -3.33 1911 |  South Carolina St.
1467  Dayton Williams           =  +0.23       85  |   +0.02 1643 |   +0.22 1376 |   +5.22 1094 |  Loyola Chicago
1468  Brock Felder              =  +0.23      106  |   +1.43  433 |   -1.20 2848 |   -6.09 2161 |  Weber St.
1469  Ty-Laur Johnson           =  +0.23      208  |   -0.32 2033 |   +0.55  999 |   -4.22 1996 |  Tennessee St.
1470  Brenden Moss              =  +0.23      114  |   -0.25 1957 |   +0.48 1077 |   -0.06 1572 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Jaylen Thompson           =  +0.23      178  |   -0.67 2395 |   +0.89  659 |   +1.58 1429 |  Pacific
1472  Rahmir Barno              =  +0.22      171  |   +1.13  603 |   -0.91 2608 |   -1.99 1783 |  UC San Diego
1473  Carlos Medlock Jr.        =  +0.22      118  |   +0.57 1062 |   -0.35 2059 |   +9.58  757 |  Michigan St.
1474  Tristan Hankins           =  +0.22      289  |   +0.65  989 |   -0.42 2134 |   -0.68 1630 |  UT Arlington
1475  Jaylen Fenner             =  +0.22      287  |   -0.20 1893 |   +0.42 1134 |   +2.96 1309 |  Louisiana Tech
1476  Erwann Bussing            =  +0.22      146  |   -0.60 2330 |   +0.82  727 |   -2.18 1801 |  UAlbany
1477  Tristen Guillouette       =  +0.22       81  |   +0.49 1135 |   -0.27 1967 |   -0.45 1611 |  FGCU
1478  Jackson Kiss              =  +0.22      176  |   -0.39 2116 |   +0.61  926 |   +0.48 1515 |  UNLV
1479  Angelo Ciaravino          =  +0.22      277  |   +0.26 1369 |   -0.05 1699 |   -0.16 1581 |  Northwestern
1480  Isaac Davis               =  +0.21      208  |   +0.36 1260 |   -0.14 1831 |   +1.92 1394 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Malchiah Marable          =  +0.21      101  |   -0.72 2440 |   +0.93  621 |   -6.36 2179 |  Central Ark.
1482  James Morrow              =  +0.21      170  |   +0.32 1304 |   -0.11 1792 |   -8.44 2367 |  Jacksonville
1483  Dragos Lungu              =  +0.21      291  |   +0.90  784 |   -0.69 2423 |   +2.33 1356 |  Fresno St.
1484  Cal Liston                =  +0.21      106  |   +0.28 1353 |   -0.07 1741 |   +1.68 1422 |  VMI
1485  Jackson Hicke             =  +0.21      334  |   -0.28 1984 |   +0.48 1066 |   +0.01 1560 |  Princeton
1486  Dennis Parker, Jr.        =  +0.21      123  |   +0.92  771 |   -0.71 2437 |   +7.87  876 |  Kansas
1487  Krisnan-Cole Ioane        =  +0.21      156  |   -0.18 1864 |   +0.38 1178 |  -10.98 2586 |  UIW
1488  Edward Onyia              =  +0.21      169  |   -0.23 1929 |   +0.43 1122 |   -1.17 1680 |  Marist
1489  Kylan Howze               =  +0.20      192  |   -0.14 1818 |   +0.34 1223 |   +5.71 1057 |  Old Dominion
1490  Jarne Elouna Eyenga       =  +0.20      135  |   +1.25  528 |   -1.05 2729 |   +0.48 1517 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Cooper Haynes             =  +0.20       85  |   +0.02 1632 |   +0.18 1422 |   +1.83 1404 |  Belmont
1492  Ty Pence                  =  +0.20      184  |   -0.40 2128 |   +0.60  933 |   +6.29  997 |  Akron
1493  Jalen Lyn                 =  +0.20      176  |   +0.52 1101 |   -0.33 2039 |   -3.67 1941 |  Little Rock
1494  Hamad Mousa               =  +0.20      229  |   +0.70  940 |   -0.50 2238 |   -8.28 2351 |  Cal Poly
1495  Danny Carbuccia           =  +0.20      255  |   -1.16 2788 |   +1.35  355 |   +1.06 1461 |  Massachusetts
1496  Demar Burton              =  +0.20      148  |   +0.70  937 |   -0.50 2243 |  -16.74 2921 |  Eastern Ill.
1497  Nolan Winter              =  +0.20      253  |   +0.06 1590 |   +0.13 1482 |   +3.62 1240 |  Wisconsin
1498  Alex Atkinson             =  +0.20      129  |   -1.35 2915 |   +1.54  251 |   +5.05 1109 |  Towson
1499  Karter Knox               =  +0.19      263  |   +0.48 1141 |   -0.28 1980 |   +2.50 1336 |  Louisville
1500  Matt Mayock               =  +0.19      283  |   +1.08  634 |   -0.89 2594 |   -2.56 1840 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Jack Browder              =  +0.19       94  |   +0.82  846 |   -0.63 2374 |   +0.70 1495 |  Campbell
1502  Charlie Dimmock           =  +0.19       94  |   +0.04 1614 |   +0.15 1465 |   -4.65 2028 |  Denver
1503  Ognjen Stankovic          =  +0.19      263  |   -0.44 2178 |   +0.63  903 |   -4.42 2011 |  Manhattan
1504  Jack Graham               =  +0.19      273  |   -0.38 2100 |   +0.56  976 |   -1.61 1737 |  Marist
1505  Isaiah Miranda            =  +0.19       83  |   -0.13 1813 |   +0.32 1256 |  -10.94 2582 |  Grambling
1506  Cooper Noard              =  +0.19      263  |   +1.34  482 |   -1.16 2817 |   -1.12 1674 |  Samford
1507  Dontae Russo-Nance        =  +0.19      144  |   -0.48 2227 |   +0.67  867 |   +6.17 1015 |  Pepperdine
1508  Lucas Toukam              =  +0.18      242  |   +0.25 1384 |   -0.06 1730 |   -6.71 2208 |  Northern Ariz.
1509  Christian Jones           =  +0.18      217  |   +0.23 1408 |   -0.04 1694 |  +12.69  538 |  Murray St.
1510  Makuei Riek               =  +0.18      254  |   -0.51 2244 |   +0.69  842 |   +1.77 1409 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Anthony Parker            =  +0.18      261  |   -0.53 2260 |   +0.71  826 |   -1.67 1744 |  Delaware St.
1512  Cameron Holmes            =  +0.18      157  |   +0.42 1203 |   -0.24 1947 |   +9.46  766 |  Arizona
1513  Connor Teasley            =  +0.18      108  |   -0.12 1800 |   +0.30 1274 |  -12.55 2700 |  Bethune-Cookman
1514  Eric Parnell              =  +0.17      123  |   +0.68  959 |   -0.51 2249 |   +3.38 1269 |  Georgia St.
1515  David Torresani           =  +0.17       97  |   -1.56 3024 |   +1.73  186 |   +9.06  796 |  San Diego St.
1516  Blake Nettles             =  +0.17      111  |   +0.23 1401 |   -0.06 1725 |  -11.86 2653 |  Jackson St.
1517  Jordan Marsh              =  +0.17      149  |   +0.36 1256 |   -0.19 1887 |   -0.10 1579 |  Temple
1518  Josh Smith                =  +0.17      206  |   +0.62 1014 |   -0.46 2180 |   -5.69 2120 |  Southern Ind.
1519  Freddie Dilione V         =  +0.16      195  |   -1.78 3114 |   +1.95  125 |   +5.74 1054 |  Georgia
1520  Ne'quan Brown             =  +0.16      207  |   +0.73  914 |   -0.57 2305 |   -2.15 1797 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Tanner Hayhurst           =  +0.16      225  |   -0.73 2446 |   +0.89  664 |   +3.20 1286 |  Western Mich.
1522  Elidjah Savane            =  +0.16      211  |   -1.06 2711 |   +1.22  424 |   -0.57 1619 |  Ga. Southern
1523  Mantas Kocanas            =  +0.16      103  |   +0.33 1297 |   -0.17 1861 |   +5.04 1111 |  California
1524  Chidi Chiakwelu           =  +0.15      203  |   +0.05 1604 |   +0.11 1516 |   -6.75 2213 |  Presbyterian
1525  Anthony Pacciarelli       =  +0.15       75  |   +0.21 1421 |   -0.06 1716 |   +0.50 1513 |  Manhattan
1526  Reese Miller              =  +0.15      246  |   -0.58 2315 |   +0.73  801 |   +5.53 1069 |  UTEP
1527  Kanye Clary               =  +0.15       89  |   +0.13 1521 |   +0.03 1613 |   +3.48 1260 |  Oklahoma St.
1528  Kany Musungay Tchanda     =  +0.15      125  |   +0.68  961 |   -0.53 2266 |   -3.05 1887 |  Longwood
1529  Devyn Martin              =  +0.15       93  |   -0.20 1903 |   +0.36 1210 |   -1.38 1708 |  Lipscomb
1530  Del Jones                 =  +0.15       98  |   -0.90 2577 |   +1.05  550 |   +9.01  802 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Marcus McDonald           =  +0.15      139  |   -0.05 1712 |   +0.20 1393 |   -9.88 2502 |  LSU New Orleans
1532  Brock Vice                =  +0.15      230  |   +0.95  747 |   -0.80 2525 |   -3.65 1939 |  Kansas St.
1533  Jayden Fort               =  +0.15       80  |   +1.52  387 |   -1.38 2951 |   +2.67 1321 |  Charlotte
1534  Julius Price              =  +0.15      357  |   +0.44 1178 |   -0.30 2003 |   +5.24 1091 |  Stanford
1535  Jefferson McLamb          =  +0.14      195  |   -0.07 1734 |   +0.21 1377 |   -2.48 1832 |  Charleston So.
1536  Brennan Miller            =  +0.14      219  |   +0.57 1068 |   -0.43 2136 |   -4.20 1994 |  SIUE
1537  Ryan Blount               =  +0.14      194  |   +0.14 1496 |   -0.00 1641 |   -0.28 1592 |  Tulane
1538  Madison Durr              =  +0.14      249  |   -0.20 1899 |   +0.34 1230 |   -9.96 2508 |  Monmouth
1539  Roddy Gayle Jr.           =  +0.14      256  |   +0.00 1654 |   +0.14 1476 |   +1.07 1458 |  Michigan
1540  Isaiah Watts              =  +0.13      236  |   -0.49 2230 |   +0.62  913 |   -3.54 1929 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Chris Uwayo Jr            =  +0.13      108  |   -0.49 2231 |   +0.62  914 |   +0.00 1563 |  UTRGV
1542  Ali Diouf                 =  +0.13      103  |   +1.04  663 |   -0.91 2612 |   -3.82 1957 |  Quinnipiac
1543  Akir Souare               =  +0.13      139  |   -0.21 1913 |   +0.34 1228 |   +8.42  839 |  Pittsburgh
1544  Jackson Cooper            =  +0.13      228  |   -0.32 2029 |   +0.45 1108 |   +0.00 1564 |  Indiana St.
1545  Cauã Pacheco              =  +0.13      210  |   -0.34 2061 |   +0.47 1080 |   -2.78 1861 |  Troy
1546  Samuel Dada               =  +0.13      131  |   +0.91  782 |   -0.78 2505 |   -2.51 1835 |  Western Caro.
1547  B.B. Knight               =  +0.12       83  |   -0.20 1892 |   +0.32 1253 |   -1.51 1726 |  UTRGV
1548  Katrelle Harmon           =  +0.12      205  |   +0.17 1473 |   -0.05 1698 |   +4.01 1207 |  Creighton
1549  Dallis Dillard            =  +0.12      147  |   +0.27 1358 |   -0.15 1836 |   -2.70 1852 |  Temple
1550  Josh Hayes                =  +0.12      149  |   -0.93 2603 |   +1.05  547 |   -1.92 1773 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Chance Trujillo           =  +0.12      255  |   -0.71 2430 |   +0.83  716 |   +0.78 1486 |  Hawaii
1552  Deke Cooper Jr            =  +0.12      146  |   +0.24 1390 |   -0.13 1817 |   +2.48 1338 |  Army West Point
1553  Jake Davis                =  +0.11      120  |   -1.10 2736 |   +1.21  430 |   -6.00 2150 |  Cal Poly
1554  Oskar Stumer              =  +0.11      261  |   -0.30 2012 |   +0.42 1138 |   -4.60 2024 |  Denver
1555  Gavin Headings            =  +0.11      115  |   +0.34 1275 |   -0.23 1924 |   -4.83 2040 |  Cleveland St.
1556  Quintero Barnett          =  +0.11      284  |   -0.37 2097 |   +0.48 1065 |   -1.48 1721 |  Middle Tenn.
1557  Madden Collins            =  +0.11      332  |   +1.61  348 |   -1.49 3019 |   -3.28 1907 |  American
1558  Didier Maleng             =  +0.11       78  |   -0.22 1927 |   +0.33 1241 |   -5.12 2071 |  Southern Ind.
1559  Levi Ball                 =  +0.11      199  |   -0.57 2307 |   +0.68  846 |   +5.43 1077 |  Kennesaw St.
1560  Jed Miller                =  +0.11      203  |   +0.29 1344 |   -0.18 1872 |   -1.61 1738 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Izzy Miles                =  +0.11       94  |   +0.02 1642 |   +0.09 1532 |   -6.79 2218 |  Northwestern St.
1562  Ethan Sabec               =  +0.10       85  |   -0.37 2096 |   +0.48 1076 |   +0.92 1474 |  Princeton
1563  Austin Williford          =  +0.10      209  |   -0.80 2507 |   +0.90  651 |   +5.54 1068 |  Saint Joseph's
1564  Antoine Lorick III        =  +0.10      193  |   -0.20 1890 |   +0.29 1286 |   -5.02 2058 |  Buffalo
1565  Bradyn Hubbard            =  +0.10      175  |   +1.20  561 |   -1.11 2778 |   -4.16 1987 |  Little Rock
1566  Shawn Simmons II          =  +0.10       83  |   +0.13 1517 |   -0.03 1684 |   +4.91 1122 |  Houston Christian
1567  BJ Omot                   =  +0.09      175  |   -0.24 1942 |   +0.33 1240 |   -3.44 1921 |  CSUN
1568  Jaheem Webber             =  +0.09      190  |   -0.02 1678 |   +0.11 1511 |   +4.95 1117 |  Southern Ill.
1569  Elhadji Diallo            =  +0.09      133  |   -1.70 3082 |   +1.78  165 |   +0.07 1555 |  UMass Lowell
1570  Billy Smith               =  +0.09      277  |   +1.06  650 |   -0.97 2669 |   +0.47 1519 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Kent Jackson              =  +0.09      266  |   -0.47 2214 |   +0.56  980 |   -6.47 2194 |  North Florida
1572  Justin Houser             =  +0.09      173  |   -0.16 1841 |   +0.25 1346 |   -3.63 1937 |  FGCU
1573  Joe Sayler                =  +0.09      263  |   +0.53 1093 |   -0.44 2156 |   +3.94 1216 |  South Dakota St.
1574  MJ Williams               =  +0.08      267  |   +1.11  617 |   -1.03 2713 |   -0.87 1647 |  Longwood
1575  Xander Pintelon           =  +0.08      168  |   -0.38 2111 |   +0.47 1089 |   +6.98  942 |  Wake Forest
1576  Tyran Mason               =  +0.08      266  |   -0.33 2050 |   +0.41 1146 |   +0.77 1487 |  ETSU
1577  Nyk Lewis                 =  +0.08      251  |   +0.67  968 |   -0.60 2340 |   +6.89  949 |  VCU
1578  Will McClendon            =  +0.08      220  |   +0.84  835 |   -0.76 2493 |   +2.79 1316 |  Pepperdine
1579  Greg Jones                =  +0.08      239  |   +0.37 1250 |   -0.29 2001 |   -2.75 1857 |  American
1580  Ryan Agarwal              =  +0.08      223  |   -0.43 2163 |   +0.51 1039 |   +2.32 1357 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Tristan Thompson          =  +0.08      259  |   -1.36 2923 |   +1.43  307 |   -5.16 2076 |  Coastal Carolina
1582  Tyler Nelson              =  +0.08      235  |   +1.66  322 |   -1.59 3053 |   +5.83 1042 |  UNCW
1583  Jacob Meyer               =  +0.08      349  |   -0.10 1781 |   +0.18 1425 |   +2.27 1362 |  Georgia St.
1584  Jackson Holcombe          =  +0.08      244  |   -0.51 2243 |   +0.58  960 |   +1.65 1423 |  Utah
1585  Tony Williams             =  +0.07      265  |   -0.03 1693 |   +0.11 1512 |   +0.46 1521 |  Fairfield
1586  Lincoln Goodwin           =  +0.07      290  |   +1.62  340 |   -1.55 3036 |   +3.32 1273 |  Kansas City
1587  Josh Reed                 =  +0.07      270  |   +0.32 1313 |   -0.24 1948 |   +5.75 1052 |  Penn St.
1588  Colin Hardrick            =  +0.07      171  |   +0.47 1147 |   -0.40 2109 |   +1.20 1449 |  NIU
1589  CJ Happy                  =  +0.07      117  |   -0.61 2345 |   +0.68  849 |   +0.99 1467 |  Princeton
1590  Dalton Scantlebury        =  +0.07      129  |   +0.11 1534 |   -0.05 1697 |   +0.90 1475 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Elijah Hulsewe            =  +0.07       77  |   +0.30 1326 |   -0.24 1942 |   +7.84  881 |  UCF
1592  Eli Pippins               =  +0.07      253  |   -0.38 2109 |   +0.45 1109 |  -19.49 3016 |  Mississippi Val.
1593  Courtland Muldrew         =  +0.07      114  |   -0.19 1883 |   +0.26 1330 |  +10.12  716 |  Georgia Tech
1594  Gioacchino Panzini        =  +0.06      119  |   -0.45 2191 |   +0.51 1032 |   +3.04 1302 |  Cornell
1595  Rashaad Williams          =  +0.06      194  |   +0.34 1283 |   -0.27 1972 |   +0.81 1482 |  Ga. Southern
1596  Jabri Fitzpatrick         =  +0.06      226  |   +0.56 1073 |   -0.50 2239 |   +0.34 1540 |  Eastern Mich.
1597  Ivan Juric                =  +0.06      277  |   +0.10 1552 |   -0.04 1696 |   +5.63 1063 |  Penn St.
1598  Myles Blackley            =  +0.06      217  |   -0.83 2528 |   +0.89  660 |   -3.23 1904 |  New Hampshire
1599  Josh Harris               =  +0.06      241  |   +0.68  965 |   -0.62 2366 |   +3.29 1278 |  Fla. Atlantic
1600  Ty'Reek Coleman           =  +0.06      141  |   +0.62 1015 |   -0.57 2301 |  +10.32  704 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Thomas Allard             =  +0.06      271  |   +1.08  636 |   -1.03 2712 |   +6.79  959 |  Penn St.
1602  Tiger Cuff                =  +0.06       83  |   -0.53 2258 |   +0.58  963 |   +1.88 1401 |  Hawaii
1603  Khani Rooths              =  +0.05      213  |   -0.68 2409 |   +0.74  795 |   +6.58  972 |  Oklahoma
1604  Amir Taylor               =  +0.05      218  |   -0.21 1908 |   +0.26 1331 |   +3.29 1277 |  Kennesaw St.
1605  Shaun Wysocki             =  +0.05      319  |   -0.02 1683 |   +0.08 1548 |   -5.00 2056 |  Denver
1606  Cameron Grant             =  +0.05      253  |   +0.97  729 |   -0.92 2616 |   -3.96 1969 |  UNC Greensboro
1607  Baboucarr Njie            =  +0.05      153  |   -0.07 1739 |   +0.12 1497 |   -0.65 1626 |  Temple
1608  Louis Hutchinson          =  +0.05      125  |   -0.21 1909 |   +0.25 1336 |   -9.27 2440 |  West Ga.
1609  Riley Massey              =  +0.05      331  |   +1.00  701 |   -0.95 2653 |   -5.06 2063 |  North Dakota St.
1610  Tom House                 =  +0.04      267  |   +0.77  884 |   -0.73 2457 |   +4.64 1146 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Ethan Kizer               =  +0.04      101  |   +0.16 1474 |   -0.12 1808 |   +0.67 1499 |  South Dakota
1612  Jonathan Moss             =  +0.04      128  |   -0.60 2334 |   +0.64  893 |   -1.58 1731 |  App State
1613  Diego Garavaglia          =  +0.04       89  |   +0.56 1071 |   -0.53 2264 |   +9.90  733 |  Rutgers
1614  Brendan Coyle             =  +0.03      348  |   -0.11 1787 |   +0.15 1467 |   +2.34 1355 |  Siena
1615  Assane Diop               =  +0.03      293  |   +1.35  477 |   -1.32 2912 |   +2.24 1367 |  Kansas City
1616  Wyatt DeGraaf             =  +0.03      106  |   +0.13 1522 |   -0.09 1769 |   -0.45 1609 |  Brown
1617  Will Lovings-Watts        =  +0.03      255  |   +0.97  721 |   -0.94 2647 |   -8.51 2374 |  Chicago St.
1618  Bowyn Beatty              =  +0.03      112  |   +0.51 1113 |   -0.48 2214 |   -2.18 1802 |  La Salle
1619  Brandon Hall              =  +0.03       75  |   +0.25 1385 |   -0.22 1913 |   +4.33 1179 |  Duquesne
1620  Isaiah Manning            =  +0.02      158  |   -0.44 2170 |   +0.46 1097 |   -3.00 1883 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Brandon Ivery             =  +0.02       81  |   -0.83 2524 |   +0.85  699 |   +3.14 1294 |  N.C. A&T
1622  AJ Abrams                 =  +0.02      193  |   -0.32 2035 |   +0.34 1232 |  -19.71 3019 |  Mississippi Val.
1623  Deng Garang               =  +0.02       84  |   +0.78  880 |   -0.76 2490 |   +1.05 1464 |  Illinois St.
1624  Mister Dean               =  +0.02       78  |   -0.16 1836 |   +0.17 1436 |   -1.58 1732 |  UCF
1625  Cian Medley               =  +0.01      349  |   -0.63 2363 |   +0.64  888 |   +1.71 1416 |  East Carolina
1626  Jameel Morris             =  +0.01      195  |   -0.21 1917 |   +0.23 1369 |  -12.09 2669 |  Bethune-Cookman
1627  Chaze Harris              =  +0.01      194  |   +0.89  791 |   -0.88 2588 |   +4.16 1195 |  Charlotte
1628  Kaden Tate                =  +0.01      173  |   -1.66 3070 |   +1.67  199 |   -6.22 2171 |  North Dakota St.
1629  EESHER.SINGH.SARAI        =  +0.01      126  |   +0.46 1162 |   -0.44 2157 |   -8.52 2377 |  Winthrop
1630  Tyler Wagner              =  +0.01      146  |   -0.51 2247 |   +0.52 1020 |   -2.98 1879 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Jovan Jester Jr.          =  +0.01      198  |   +0.30 1337 |   -0.29 1992 |   +0.76 1489 |  UC Irvine
1632  Jaiden Martin             =  +0.01      178  |   +0.61 1032 |   -0.60 2348 |   -0.18 1585 |  Eastern Mich.
1633  Alton Hamilton IV         =  +0.01      267  |   -0.46 2200 |   +0.47 1084 |  -10.98 2587 |  Eastern Wash.
1634  Denis Badalau             =  +0.01       85  |   -0.46 2203 |   +0.47 1085 |   +3.30 1275 |  Towson
1635  Markus Maxwell-Grimes     =  +0.00      105  |   +0.44 1186 |   -0.43 2148 |   -7.29 2263 |  Mercyhurst
1636  Dillon Tingler            =  +0.00      161  |   -0.25 1960 |   +0.25 1341 |   -1.47 1719 |  Drexel
1637  Dylan Bordon              =  +0.00      303  |   -0.33 2043 |   +0.33 1247 |   +3.01 1305 |  San Francisco
1638  Maki Johnson              =  +0.00      200  |   +1.45  420 |   -1.45 2988 |   +1.68 1420 |  ETSU
1639  Bradey Henige             =  -0.00      246  |   +1.18  575 |   -1.18 2828 |   +1.29 1444 |  Fresno St.
1640  Davian Williams           =  -0.00      167  |   -0.37 2098 |   +0.37 1194 |  -14.11 2793 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Tyler Kropp               =  -0.00      183  |   -0.96 2630 |   +0.96  607 |   -3.93 1965 |  Washington St.
1642  Latief Lorenzano-White    =  -0.00      236  |   -0.08 1749 |   +0.08 1550 |   -1.98 1781 |  Drexel
1643  Brice Dessert             =  -0.00      181  |   +0.06 1594 |   -0.06 1728 |  +12.27  570 |  LSU
1644  Javion Guy-King           =  -0.01      157  |   -0.59 2326 |   +0.58  957 |   -2.31 1815 |  Ball St.
1645  Aeneas Alexander          =  -0.01      184  |   -0.57 2301 |   +0.56  985 |   +3.22 1283 |  North Texas
1646  Maximo Adams              =  -0.01      217  |   -0.96 2631 |   +0.95  613 |   +4.26 1188 |  North Carolina
1647  Mikah Ballew              =  -0.01      247  |   +0.57 1060 |   -0.59 2323 |   -3.16 1896 |  CSUN
1648  Phat Phat Brooks          =  -0.01      292  |   +1.01  699 |   -1.02 2703 |   -5.78 2132 |  Central Mich.
1649  TJ Burch                  =  -0.01      187  |   -0.40 2133 |   +0.39 1167 |   +0.90 1476 |  Utah
1650  Jarred Hall               =  -0.01      135  |   +0.71  930 |   -0.72 2451 |   -1.46 1718 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Liam McChesney            =  -0.02      184  |   +0.35 1267 |   -0.37 2080 |   -4.98 2054 |  Manhattan
1652  Ante Beljan               =  -0.02      131  |   +0.64  992 |   -0.66 2400 |   -1.75 1757 |  UNC Greensboro
1653  Cole Crissman             =  -0.02       88  |   -0.94 2605 |   +0.92  636 |   -1.85 1770 |  Ga. Southern
1654  Jaden Johnson             =  -0.02      239  |   +1.54  373 |   -1.56 3045 |   -1.02 1665 |  La Salle
1655  Samuel Hincapie           =  -0.02      263  |   -0.20 1898 |   +0.18 1423 |   -1.28 1697 |  North Dakota
1656  Je'Shawn Stevenson        =  -0.02      295  |   +0.26 1370 |   -0.29 1991 |   +1.84 1403 |  North Texas
1657  Dylan Benner              =  -0.02      155  |   -0.35 2077 |   +0.33 1243 |   -2.27 1811 |  Army West Point
1658  Tayeshaun Smith           =  -0.02      123  |   -0.62 2355 |   +0.59  944 |   -4.17 1991 |  Western Caro.
1659  Howie Keene               =  -0.03      186  |   -0.07 1742 |   +0.05 1596 |   -2.43 1829 |  Montana St.
1660  Jack Payne                =  -0.03      312  |   -0.17 1857 |   +0.14 1471 |   -6.32 2176 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Chudi Dioramma            =  -0.03      160  |   +0.06 1597 |   -0.09 1766 |   +2.48 1337 |  CSU Bakersfield
1662  Julian Bowie              =  -0.03      170  |   +1.22  546 |   -1.26 2890 |   +2.43 1343 |  Boise St.
1663  Sasa Ciani                =  -0.03      111  |   -0.10 1780 |   +0.07 1561 |   -7.93 2326 |  Sacramento St.
1664  Youssouf Singare          =  -0.04      170  |   -1.06 2710 |   +1.02  568 |  -21.53 3075 |  Wagner
1665  Jasraj Gill               =  -0.04      281  |   +0.23 1395 |   -0.27 1973 |   -2.34 1817 |  Lafayette
1666  Micah Smith               =  -0.04      154  |   -0.15 1835 |   +0.11 1510 |   -5.24 2082 |  West Ga.
1667  Max Majerle               =  -0.04      144  |   +1.34  484 |   -1.38 2955 |   -9.80 2493 |  Northern Ariz.
1668  Kedrick Curtis            =  -0.04      263  |   +1.59  354 |   -1.63 3071 |   -1.96 1779 |  Sacred Heart
1669  Quentin Heady             =  -0.04      132  |   +1.30  505 |   -1.34 2928 |   -9.90 2504 |  Bethune-Cookman
1670  Cam'Ron Fletcher          =  -0.04      185  |   -0.99 2662 |   +0.95  612 |  +11.90  598 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Isaiah Walter             =  -0.05      279  |   +0.18 1461 |   -0.22 1916 |   -1.77 1761 |  UMass Lowell
1672  Liutauras Lelevicius      =  -0.05      257  |   +0.26 1375 |   -0.30 2011 |   +3.12 1297 |  Clemson
1673  Trevor Manhertz           =  -0.05      124  |   +0.59 1049 |   -0.64 2379 |  +12.82  528 |  Indiana
1674  Eli Sancomb               =  -0.05      259  |   +0.74  906 |   -0.79 2512 |   +0.38 1533 |  Liberty
1675  Adrian Shackleton         =  -0.05      182  |   -0.22 1922 |   +0.16 1448 |   -3.48 1924 |  Tarleton St.
1676  Demetrius Lilley          =  -0.05      258  |   +0.07 1582 |   -0.13 1814 |   -1.19 1683 |  Binghamton
1677  TJ Robinson               =  -0.06      195  |   -0.13 1807 |   +0.07 1556 |   -1.20 1685 |  Longwood
1678  Jaion Pitt                =  -0.06      272  |   -0.12 1804 |   +0.07 1562 |   +1.41 1437 |  Pacific
1679  Hudson Franz              =  -0.06      309  |   -0.44 2181 |   +0.38 1179 |   -4.79 2039 |  Maine
1680  Truman Claytor IV         =  -0.06      379  |   -0.80 2499 |   +0.74  799 |   -1.32 1703 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Zsombor Maronka           =  -0.06      119  |   +1.02  679 |   -1.09 2760 |  +11.03  651 |  St. John's (NY)
1682  Eian Elmer                =  -0.06      205  |   -0.43 2167 |   +0.37 1193 |   +3.90 1221 |  Wisconsin
1683  Caleb Hollenbeck          =  -0.06      198  |   +1.15  590 |   -1.21 2856 |   +3.84 1223 |  Tennessee Tech
1684  Sasha Savkov              =  -0.06      270  |   -0.43 2169 |   +0.37 1191 |   +2.63 1324 |  UT Martin
1685  Luka Toews                =  -0.06      203  |   -0.38 2101 |   +0.31 1260 |   +4.46 1165 |  Furman
1686  Mayar Wol                 =  -0.06       81  |   -0.77 2476 |   +0.71  828 |   +9.61  753 |  Seton Hall
1687  Abdou Toure               =  -0.06      111  |   +0.08 1572 |   -0.15 1833 |  +12.11  581 |  Arkansas
1688  Chuck Love III            =  -0.07      179  |   -0.04 1697 |   -0.03 1676 |   -6.21 2170 |  Austin Peay
1689  Kareem Thomas             =  -0.07       78  |   -1.81 3127 |   +1.74  183 |  +11.92  597 |  Seton Hall
1690  Clayton Parker            =  -0.07      249  |   +1.64  332 |   -1.71 3104 |   -7.31 2268 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Michael Walz              =  -0.08      187  |   -0.65 2376 |   +0.57  971 |   +4.37 1172 |  Charlotte
1692  Terry Coner Jr.           =  -0.08      314  |   +0.35 1270 |   -0.43 2138 |   -1.69 1748 |  California Baptist
1693  Mert Kocagozoglu          =  -0.08      127  |   +0.77  885 |   -0.85 2563 |   -7.79 2313 |  Bucknell
1694  Victor Valdes             =  -0.08      246  |   +0.17 1465 |   -0.25 1953 |   +3.64 1237 |  Georgia Tech
1695  Roger Fabrega Urpina      =  -0.08      294  |   +0.82  848 |   -0.90 2601 |   +2.46 1342 |  Fresno St.
1696  Ramel Bethea              =  -0.08       85  |   -0.50 2238 |   +0.42 1139 |   -5.24 2083 |  The Citadel
1697  Bryson Wilson             =  -0.08      124  |   -0.46 2201 |   +0.38 1182 |   -5.83 2135 |  Saint Peter's
1698  Ryan Sabol                =  -0.09       87  |   +0.15 1493 |   -0.23 1935 |   +9.22  781 |  Providence
1699  Jeremiah Jenkins          =  -0.09      341  |   -0.09 1766 |   +0.01 1633 |   -1.68 1746 |  Brown
1700  Carter Bjerke             =  -0.09      311  |   +0.29 1340 |   -0.38 2096 |   +2.08 1381 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Collin O'Connor           =  -0.09      123  |   +0.14 1503 |   -0.23 1929 |   +1.71 1417 |  Stony Brook
1702  Dean Shepherd             =  -0.09      130  |   -0.02 1677 |   -0.07 1745 |   +0.62 1507 |  Delaware St.
1703  Nate Guerengomba          =  -0.10      117  |   +0.39 1233 |   -0.49 2215 |   -7.83 2314 |  Quinnipiac
1704  Camden Cerese             =  -0.10       78  |   -0.32 2037 |   +0.22 1374 |   -5.04 2061 |  Southern Miss.
1705  Cade Kelderman            =  -0.10      351  |   +0.27 1356 |   -0.37 2084 |   -2.18 1800 |  South Dakota
1706  Cameron Jackson           =  -0.10      157  |   +1.19  567 |   -1.29 2905 |   -1.78 1763 |  Radford
1707  Papa Amadou Kante         =  -0.10      145  |   +0.20 1437 |   -0.31 2013 |   -4.86 2041 |  Little Rock
1708  Cameron Elwer             =  -0.11      191  |   +0.96  736 |   -1.07 2740 |   +4.54 1157 |  Furman
1709  Takai Simpkins            =  -0.11      223  |   +0.85  829 |   -0.96 2659 |   -8.03 2336 |  Lipscomb
1710  Jaden Slaughter           =  -0.11      211  |   +0.15 1490 |   -0.26 1962 |   -2.55 1837 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Alliou Fall               =  -0.11      144  |   -1.37 2930 |   +1.25  408 |   -0.22 1590 |  Iona
1712  BJ Ward                   =  -0.11      273  |   +0.32 1306 |   -0.43 2146 |   -0.98 1661 |  ETSU
1713  James Graham              =  -0.12      241  |   -0.41 2134 |   +0.29 1296 |   -2.00 1785 |  Alabama A&M
1714  Mason Ritter              =  -0.12      263  |   +0.58 1058 |   -0.70 2429 |   +3.97 1208 |  Columbia
1715  Mier Panoam               =  -0.12      294  |   +0.69  954 |   -0.81 2529 |   -1.64 1741 |  UT Arlington
1716  Trey Harris III           =  -0.12      154  |   +0.16 1484 |   -0.28 1976 |   -3.39 1914 |  Tarleton St.
1717  Ashton Reynolds           =  -0.12      141  |   -0.31 2026 |   +0.19 1403 |   -6.97 2237 |  Central Conn. St.
1718  Youssouf Traore           =  -0.12      167  |   +1.00  703 |   -1.12 2790 |   +4.79 1132 |  UTEP
1719  Elías Pálsson             =  -0.12       82  |   +0.20 1441 |   -0.32 2030 |  -11.00 2588 |  Detroit Mercy
1720  Tyler Mason               =  -0.12      211  |   -0.98 2646 |   +0.85  693 |   -8.51 2375 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  KK Robinson               =  -0.12      132  |   -0.30 2016 |   +0.18 1420 |   -7.30 2266 |  New Mexico St.
1722  Tiefing Diawara           =  -0.12       97  |   +1.03  676 |   -1.15 2815 |   +6.24 1006 |  South Fla.
1723  Tahlan Pettway            =  -0.13      303  |   +1.59  351 |   -1.72 3108 |   +4.88 1123 |  UNCW
1724  Jaquan Womack             =  -0.13      263  |   +0.32 1311 |   -0.45 2159 |   +3.39 1268 |  Towson
1725  Antione West              =  -0.13      270  |   -0.27 1976 |   +0.14 1474 |   +1.89 1397 |  Purdue
1726  Louis OKeefe              =  -0.13      120  |   -1.29 2876 |   +1.15  476 |   -1.23 1689 |  Princeton
1727  Anthony Robinson          =  -0.14      216  |   +1.21  557 |   -1.35 2930 |   +2.21 1371 |  Pepperdine
1728  Sami Pissis               =  -0.14      227  |   +0.26 1372 |   -0.40 2105 |   -1.49 1723 |  Alabama A&M
1729  Jack Medalie              =  -0.14      102  |   -0.61 2350 |   +0.47 1081 |   -9.76 2484 |  Stonehill
1730  Anthony Ruffolo           =  -0.14      339  |   +0.03 1624 |   -0.18 1871 |   -0.67 1629 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Ricky Liburd              =  -0.14      200  |   +0.03 1629 |   -0.17 1862 |   +2.94 1310 |  Michigan
1732  Noah Williams             =  -0.15      159  |   -1.32 2903 |   +1.18  460 |   -4.56 2022 |  Bradley
1733  Amaree Abram              =  -0.15      247  |   -0.92 2596 |   +0.77  770 |   -2.41 1825 |  Drexel
1734  Hayden Johns              =  -0.15      183  |   -0.42 2153 |   +0.27 1313 |   -5.64 2117 |  Vermont
1735  Stephen Williams          =  -0.16      251  |   +0.92  769 |   -1.07 2750 |   +1.16 1454 |  South Alabama
1736  Aliou Maiga               =  -0.16      103  |   +0.26 1374 |   -0.41 2126 |   +5.02 1112 |  Arkansas St.
1737  Jaxson Terry              =  -0.16      111  |   +0.71  924 |   -0.87 2579 |   -1.19 1684 |  Boston U.
1738  Francis Chukwudebelu      =  -0.16       86  |   -0.45 2190 |   +0.29 1300 |   +1.90 1396 |  Santa Clara
1739  Sebastian Akins           =  -0.16      227  |   -0.51 2248 |   +0.35 1215 |   -3.17 1898 |  Washington St.
1740  Josh Ahayere              =  -0.16      246  |   +0.91  778 |   -1.07 2746 |   -3.01 1885 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Mikey Williams            =  -0.16       99  |   -1.41 2949 |   +1.24  411 |   -7.59 2296 |  Sacramento St.
1742  Justin Moore              =  -0.16      289  |   -0.40 2127 |   +0.24 1361 |   -6.81 2221 |  Hofstra
1743  Ogbe Uagboe               =  -0.17      151  |   -0.22 1925 |   +0.05 1587 |   -5.24 2081 |  Cleveland St.
1744  Eli Wilborn               =  -0.17      168  |   -1.63 3058 |   +1.46  289 |   -2.88 1871 |  Merrimack
1745  Dwayne Aristode           =  -0.17      122  |   +0.82  843 |   -0.99 2686 |   -2.30 1814 |  Oregon
1746  Marshal Destremau         =  -0.17       80  |   -0.98 2647 |   +0.81  735 |   -8.75 2396 |  West Ga.
1747  Jamal Sumlin              =  -0.17      217  |   +0.45 1174 |   -0.62 2363 |   -1.58 1730 |  Kent St.
1748  Nehemiah Lawrence         =  -0.18      106  |   -0.80 2506 |   +0.63  909 |  -12.79 2710 |  Hampton
1749  Ja'Corey Lipkins          =  -0.18      225  |   -0.12 1796 |   -0.06 1718 |   -5.41 2095 |  UNC Asheville
1750  Vernon Collins Jr.        =  -0.18       99  |   -0.69 2417 |   +0.52 1027 |   -5.70 2123 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Brandon Rechsteiner       =  -0.18      330  |   -0.20 1886 |   +0.02 1625 |   -3.59 1932 |  Kansas St.
1752  Emmanuel Stephen          =  -0.18       75  |   +0.36 1254 |   -0.54 2278 |   -5.17 2077 |  CSUN
1753  George Natsvlishvili      =  -0.18      152  |   +0.51 1116 |   -0.69 2420 |   -3.18 1899 |  Winthrop
1754  Marcus Jackson            =  -0.18      106  |   -0.75 2458 |   +0.57  973 |   -7.31 2267 |  Mercyhurst
1755  Mathis Courbon            =  -0.18      115  |   -0.52 2252 |   +0.34 1235 |  +10.80  665 |  Murray St.
1756  Ty Robinson               =  -0.18      179  |   -0.34 2054 |   +0.16 1458 |   -9.16 2433 |  Central Ark.
1757  EJ Walker                 =  -0.18      148  |   -0.06 1717 |   -0.12 1811 |   -3.75 1951 |  Western Ky.
1758  Eric Acker                =  -0.18      301  |   -0.17 1854 |   -0.01 1654 |   -5.87 2139 |  Northern Ky.
1759  Carmelo Adkins            =  -0.18      301  |   -0.09 1758 |   -0.09 1772 |   +1.86 1402 |  Rice
1760  Zaxton King               =  -0.18      123  |   -1.48 2985 |   +1.29  384 |   +0.97 1468 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Sash Gavalyugov           =  -0.19      228  |   +0.53 1094 |   -0.71 2440 |   +4.29 1184 |  Santa Clara
1762  Jasiah Jervis             =  -0.19      246  |   -0.61 2340 |   +0.42 1133 |   +8.12  859 |  Michigan St.
1763  Mari Jordan               =  -0.19      212  |   -0.41 2136 |   +0.22 1373 |  -12.11 2670 |  Bethune-Cookman
1764  Eoin Dillon               =  -0.19      141  |   -0.42 2146 |   +0.23 1365 |   -2.55 1838 |  Belmont
1765  Jackson Paveletzke        =  -0.19      269  |   +0.36 1264 |   -0.54 2279 |   +2.68 1319 |  Ohio
1766  KJ Martin Jr.             =  -0.19      197  |   +0.69  956 |   -0.87 2580 |   +2.83 1312 |  San Jose St.
1767  Ryan Kalambay             =  -0.19      123  |   -1.15 2778 |   +0.96  606 |   +2.25 1366 |  St. Bonaventure
1768  Timotej Malovec           =  -0.19      179  |   +0.84  834 |   -1.03 2719 |   -5.59 2112 |  Kansas St.
1769  Isaiah Abraham            =  -0.19      234  |   +0.09 1567 |   -0.28 1974 |   -1.45 1717 |  Kansas St.
1770  Mynor Strong              =  -0.19      352  |   -0.30 2009 |   +0.11 1513 |   -1.78 1762 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Terrell Wright            =  -0.19      155  |   -0.49 2237 |   +0.30 1277 |   -4.70 2029 |  UTRGV
1772  Jayshayne Woodard         =  -0.19       95  |   -0.33 2049 |   +0.14 1475 |   +0.43 1528 |  East Carolina
1773  Declan Wucherpfennig      =  -0.19      255  |   -1.61 3051 |   +1.42  316 |   +2.30 1360 |  Fairfield
1774  Ndewedo Newbury           =  -0.20      164  |   -0.94 2609 |   +0.75  788 |   +4.12 1199 |  San Francisco
1775  Ayden Johnson             =  -0.20      293  |   -0.03 1686 |   -0.17 1856 |   -3.01 1884 |  Merrimack
1776  Hudson Ward               =  -0.20      215  |   +1.09  632 |   -1.28 2899 |   -3.08 1892 |  Idaho
1777  Maksim Brnovic            =  -0.20      135  |   +0.40 1218 |   -0.60 2343 |   +6.92  947 |  Arizona
1778  Zamoku Weluche-Ume        =  -0.20       88  |   -0.26 1969 |   +0.06 1565 |   +0.42 1530 |  Old Dominion
1779  Gabriel Ferreira          =  -0.20      131  |   -1.24 2833 |   +1.04  554 |   -6.18 2167 |  Radford
1780  Jaden Jackson             =  -0.20      357  |   +0.50 1128 |   -0.70 2426 |   +1.77 1411 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Colton Watson             =  -0.20       91  |   -0.34 2057 |   +0.14 1473 |   -3.51 1925 |  Lehigh
1782  Jah Hatchett              =  -0.20      282  |   -0.47 2205 |   +0.27 1324 |   -0.28 1593 |  Fairfield
1783  Sawyer Dotson             =  -0.20      121  |   -0.58 2313 |   +0.38 1188 |  -11.02 2590 |  Lipscomb
1784  Jaylen Colon              =  -0.20      294  |   +0.24 1388 |   -0.45 2163 |   -2.28 1812 |  App State
1785  Almar Atlason             =  -0.21      194  |   +0.28 1346 |   -0.49 2222 |   +4.66 1144 |  Miami (OH)
1786  Nate Malosa               =  -0.21      200  |   -1.45 2971 |   +1.24  413 |  -13.42 2753 |  Milwaukee
1787  Dezdrick Lindsay          =  -0.21      156  |   +0.28 1350 |   -0.49 2220 |   -5.55 2104 |  Kansas St.
1788  Jaylen Washington         =  -0.21      241  |   -0.61 2347 |   +0.40 1158 |   +2.65 1323 |  Western Mich.
1789  Aaron Gutman              =  -0.22      241  |   -0.48 2221 |   +0.26 1332 |   -1.30 1700 |  Evansville
1790  Jayson Peterson           =  -0.22      180  |   -0.90 2576 |   +0.68  859 |   -5.56 2108 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  RJ Greer                  =  -0.22      140  |   +0.68  963 |   -0.90 2603 |   -3.73 1948 |  UNC Greensboro
1792  KC Ibekwe                 =  -0.22      172  |   -0.86 2554 |   +0.64  891 |   -2.57 1842 |  Portland St.
1793  Alec Squires              =  -0.22      148  |   +0.18 1455 |   -0.41 2118 |   +3.45 1264 |  South Dakota St.
1794  Josiah Lawson             =  -0.23      189  |   -0.33 2047 |   +0.10 1518 |   +0.42 1529 |  Howard
1795  KC Ugwuakazi              =  -0.23      201  |   -0.77 2472 |   +0.54 1008 |  -11.16 2605 |  Robert Morris
1796  Sheridan Sharp            =  -0.23      271  |   -0.89 2569 |   +0.66  879 |  -10.17 2523 |  Nicholls
1797  Aiden Disu                =  -0.24      234  |   -0.79 2493 |   +0.56  991 |   +0.34 1539 |  Iona
1798  Ruey Ruey                 =  -0.24      250  |   -0.29 1997 |   +0.06 1579 |   -2.53 1836 |  Niagara
1799  Alessandro Perotti        =  -0.24      152  |   -0.95 2612 |   +0.71  824 |   -4.18 1993 |  USC Upstate
1800  Braelon Green             =  -0.24      243  |   -0.40 2131 |   +0.17 1441 |   -0.49 1615 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Julian Adigun             =  -0.24       92  |   -0.19 1870 |   -0.05 1707 |  -10.49 2548 |  Harvard
1802  Kosy Akametu              =  -0.24      111  |   -0.56 2300 |   +0.33 1249 |   -6.13 2165 |  Iona
1803  Luka Skoric               =  -0.24      124  |   -0.55 2286 |   +0.31 1267 |   +5.51 1071 |  San Diego St.
1804  LJ Wells                  =  -0.24       92  |   +0.10 1555 |   -0.34 2053 |   +1.99 1387 |  Louisville
1805  Carson Johnson            =  -0.24      352  |   -0.66 2386 |   +0.41 1141 |   -5.34 2087 |  Denver
1806  AJ Casey                  =  -0.24      106  |   -0.12 1799 |   -0.12 1806 |   +0.86 1477 |  Evansville
1807  Kheni Briggs              =  -0.25       76  |   -0.33 2042 |   +0.08 1545 |   -4.74 2033 |  New Haven
1808  Colt Langdon              =  -0.25      106  |   +0.07 1586 |   -0.31 2021 |   +1.89 1398 |  Marshall
1809  Marvin McGhee IV          =  -0.25      140  |   +0.78  879 |   -1.02 2710 |   +7.33  917 |  UC Santa Barbara
1810  Trashaun Combs-Pierce     =  -0.25       87  |   -0.45 2194 |   +0.21 1388 |   -6.43 2188 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Nick Jefferson            =  -0.25      268  |   +0.35 1272 |   -0.60 2342 |   -6.77 2214 |  Hofstra
1812  Mikhail Dulkay            =  -0.25      137  |   -0.89 2572 |   +0.64  889 |   -7.75 2310 |  Louisiana
1813  Jasiah Cannady            =  -0.25      270  |   -0.83 2523 |   +0.58  966 |   -1.48 1722 |  UMass Lowell
1814  Aleks Szymczyk            =  -0.25       76  |   -0.31 2025 |   +0.06 1570 |   -1.04 1667 |  UC Davis
1815  Julen Iturbe              =  -0.25      285  |   +0.08 1578 |   -0.33 2044 |   -3.47 1923 |  American
1816  Osmar Garcia-Araujo       =  -0.25      115  |   -0.31 2021 |   +0.06 1575 |   -3.39 1915 |  Liberty
1817  Curtis Stinson Jr.        =  -0.25      235  |   -1.16 2790 |   +0.91  643 |   -7.84 2315 |  Cleveland St.
1818  Marcus Overstreet         =  -0.25       82  |   -0.11 1786 |   -0.14 1832 |   -7.21 2259 |  Southern Miss.
1819  Ousmane Ndour             =  -0.25      169  |   -0.13 1810 |   -0.12 1810 |   +0.21 1546 |  North Texas
1820  Kareem Stagg              =  -0.26      200  |   +1.32  499 |   -1.57 3049 |   +2.03 1384 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Malek Gomma               =  -0.26      125  |   -0.51 2251 |   +0.26 1333 |   +0.64 1504 |  Utah
1822  Adante’ Holiman           =  -0.26      216  |   +0.76  890 |   -1.02 2701 |   +4.49 1163 |  Old Dominion
1823  Tylon Chatman             =  -0.26      210  |   -1.00 2666 |   +0.74  791 |   -4.75 2036 |  UNC Asheville
1824  Owen Kelly                =  -0.26      290  |   -0.32 2028 |   +0.05 1582 |   -2.63 1848 |  Lafayette
1825  Yoav Vitlem               =  -0.26      283  |   -1.22 2824 |   +0.96  608 |   +2.26 1365 |  San Francisco
1826  Malik Ferguson            =  -0.27      169  |   -0.56 2297 |   +0.29 1299 |  -19.83 3023 |  Southern U.
1827  Tristan Gross             =  -0.27      263  |   -0.58 2318 |   +0.31 1263 |   -3.64 1938 |  Radford
1828  Frederik Erichsen         =  -0.27      247  |   -0.88 2565 |   +0.61  925 |   -3.73 1949 |  Radford
1829  Filip Borovicanin         =  -0.27      280  |   -0.21 1910 |   -0.07 1735 |   +7.24  923 |  Xavier
1830  Marvin Christie III       =  -0.28       82  |   -0.87 2556 |   +0.59  947 |   -5.87 2138 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Mikhail Pocknett          =  -0.28      185  |   -0.10 1782 |   -0.17 1858 |  -12.42 2688 |  Gardner-Webb
1832  Quincy Wadley             =  -0.28      107  |   +0.84  832 |   -1.12 2792 |   +3.52 1256 |  Oklahoma
1833  EJ King                   =  -0.28       82  |   +0.67  970 |   -0.95 2654 |  -10.44 2543 |  North Ala.
1834  Noah Pagotto              =  -0.28      285  |   -0.33 2048 |   +0.05 1585 |   -4.93 2052 |  Northern Ky.
1835  Drew Fuquay               =  -0.28      149  |   -1.08 2727 |   +0.80  739 |   -7.62 2301 |  Coastal Carolina
1836  Jacoby Hill               =  -0.28      247  |   -0.70 2419 |   +0.41 1149 |   +3.72 1232 |  Kennesaw St.
1837  Dimitri Clerc             =  -0.29       83  |   -0.27 1972 |   -0.02 1663 |   -0.97 1659 |  Massachusetts
1838  Maurice Vassel            =  -0.29      114  |   -0.96 2633 |   +0.67  861 |  -10.65 2555 |  N.C. Central
1839  RJ Nance                  =  -0.29      199  |   -1.16 2791 |   +0.87  672 |   -4.03 1978 |  Portland
1840  Deng Deng                 =  -0.29       86  |   -0.53 2259 |   +0.24 1353 |   -1.42 1714 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Dace Pleasant             =  -0.29      152  |   -1.46 2980 |   +1.17  465 |  -10.50 2549 |  Omaha
1842  Momo Nkugwa               =  -0.29      247  |   +0.66  980 |   -0.95 2655 |   -5.75 2128 |  Vermont
1843  Alex Egbuonu              =  -0.29       98  |   +0.16 1479 |   -0.45 2177 |  +11.34  632 |  Marquette
1844  Saxton Simley             =  -0.29      127  |   +0.20 1443 |   -0.49 2221 |   +1.99 1385 |  N.C. A&T
1845  Stevie Elam               =  -0.29      183  |   +0.34 1276 |   -0.63 2377 |   +4.16 1196 |  Miami (OH)
1846  Cameron Ward              =  -0.30      190  |   +0.18 1459 |   -0.48 2207 |   +7.32  918 |  Michigan St.
1847  Cole McCormick            =  -0.30      160  |   -0.19 1876 |   -0.11 1791 |   -9.66 2476 |  Central Ark.
1848  Levi Valdo                =  -0.30      148  |   +0.15 1491 |   -0.45 2165 |   -8.43 2366 |  UNI
1849  Lazerek Houston           =  -0.30      294  |   +1.11  616 |   -1.41 2975 |   -3.94 1967 |  Washington St.
1850  Tony Duckett              =  -0.30      201  |   -0.60 2337 |   +0.30 1273 |   -2.60 1845 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Makhai Valentine          =  -0.30      215  |   -0.20 1888 |   -0.10 1783 |   +9.71  746 |  George Mason
1852  Tey Barbour               =  -0.30      265  |   +0.17 1468 |   -0.47 2195 |   -7.76 2311 |  Harvard
1853  Jack Daugherty            =  -0.30       84  |   -0.30 2008 |   -0.00 1639 |   -2.06 1790 |  NIU
1854  Dean Hogans               =  -0.30      122  |   +0.02 1640 |   -0.32 2026 |   -4.93 2051 |  American
1855  Christian Alston          =  -0.30      145  |   +0.53 1097 |   -0.83 2553 |   -5.60 2113 |  Tennessee St.
1856  Caleb Jones               =  -0.31      320  |   +2.03  190 |   -2.33 3225 |   -8.42 2365 |  Queens (NC)
1857  Zach Howell               =  -0.31      254  |   +0.75  893 |   -1.06 2736 |   +1.49 1432 |  Bowling Green
1858  Dayan Nessah              =  -0.31      197  |   -0.51 2249 |   +0.20 1392 |   +2.27 1363 |  Loyola Chicago
1859  Simeon Wilcher            =  -0.31      176  |   -0.40 2132 |   +0.09 1527 |   +6.36  987 |  Seton Hall
1860  Samuel Nosakhare          =  -0.31      192  |   +0.10 1554 |   -0.41 2122 |  -11.39 2615 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Alexander Leeth           =  -0.31      139  |   -0.85 2542 |   +0.54 1006 |   -1.38 1710 |  Rice
1862  Jack Karasinski           =  -0.31      196  |   +0.21 1431 |   -0.52 2253 |   -2.91 1876 |  Northwestern
1863  Jase Butler               =  -0.31      353  |   +0.92  763 |   -1.24 2873 |   -0.41 1607 |  Colorado St.
1864  Anthony Gause             =  -0.31       86  |   +0.03 1627 |   -0.34 2052 |  -22.88 3114 |  Prairie View
1865  Turk Brown                =  -0.31      209  |   +0.78  870 |   -1.10 2769 |   -5.68 2119 |  FGCU
1866  Kota Suttle Jr.           =  -0.32      115  |   -0.47 2212 |   +0.15 1460 |   -3.06 1889 |  UNLV
1867  Daniel Rouzan             =  -0.32      137  |   +0.59 1043 |   -0.91 2614 |  -14.15 2796 |  Bethune-Cookman
1868  Amar Hot                  =  -0.32      101  |   +0.52 1110 |   -0.84 2558 |  -11.49 2623 |  East Texas A&M
1869  Jared Taylor              =  -0.32      161  |   -1.40 2944 |   +1.07  523 |  -10.28 2533 |  Nicholls
1870  Pape N'Diaye              =  -0.32      114  |   -1.28 2871 |   +0.95  609 |   -5.40 2094 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Souleymane Sylla          =  -0.33       80  |   -0.61 2343 |   +0.28 1306 |  -21.45 3071 |  UMES
1872  Amir Lindsey              =  -0.33      283  |   -0.15 1833 |   -0.18 1869 |   +4.92 1121 |  Fordham
1873  Chase Cormier             =  -0.33      221  |   -0.68 2406 |   +0.35 1217 |   -5.99 2149 |  The Citadel
1874  Junjie Wang               =  -0.34      263  |   -1.17 2793 |   +0.83  713 |   -1.74 1756 |  Massachusetts
1875  Josiah Dotzler            =  -0.34      294  |   +0.11 1549 |   -0.44 2154 |   -2.14 1796 |  South Dakota
1876  Romari Robinson           =  -0.34      102  |   +0.04 1616 |   -0.38 2092 |   -9.78 2490 |  Sacramento St.
1877  Michael Eley              =  -0.34      193  |   -1.13 2762 |   +0.78  753 |  -17.21 2941 |  Prairie View
1878  David Thomas              =  -0.34      303  |   +0.60 1038 |   -0.94 2648 |   +1.65 1424 |  Georgia St.
1879  Gerlouis Tokody           =  -0.34       81  |   -0.47 2207 |   +0.12 1493 |  -19.87 3025 |  UMES
1880  Lucius Gibson-Savadel     =  -0.35      233  |   -0.65 2375 |   +0.30 1278 |  -20.24 3038 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Matai Baptiste            =  -0.35      181  |   +0.39 1229 |   -0.74 2469 |   -1.02 1664 |  Boston U.
1882  Edwin Daniel              =  -0.35       96  |   -1.27 2861 |   +0.92  630 |   +0.81 1483 |  SFA
1883  Lenni Kunzewitsch         =  -0.35      182  |   +1.50  400 |   -1.85 3140 |   +0.82 1480 |  South Alabama
1884  Jeremiah Johnson          =  -0.35       99  |   -0.28 1983 |   -0.07 1747 |   +1.23 1447 |  Tulsa
1885  Chance Puryear            =  -0.35      181  |   -0.04 1698 |   -0.31 2016 |   -2.00 1784 |  Indiana St.
1886  Elijah Garner             =  -0.35      200  |   +0.46 1157 |   -0.81 2534 |   -9.38 2448 |  Idaho St.
1887  Tiernan Stynes            =  -0.36      220  |   +1.04  667 |   -1.39 2966 |   +2.03 1383 |  Cal St. Fullerton
1888  Andrew Urosevic           =  -0.36       91  |   -0.35 2068 |   -0.01 1652 |   -4.92 2049 |  Lehigh
1889  Juan Cranford, Jr.        =  -0.36      152  |   +0.32 1301 |   -0.68 2414 |   -1.24 1690 |  Bowling Green
1890  Darius Washington III     =  -0.36      246  |   -0.76 2468 |   +0.40 1159 |   -6.01 2151 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  JaVaughn Hannah           =  -0.36      274  |   +0.66  976 |   -1.02 2711 |   +2.42 1344 |  San Jose St.
1892  Luca Ace-Nasteski         =  -0.36      142  |   -1.10 2740 |   +0.74  798 |   -8.82 2406 |  Harvard
1893  Connor Dow                =  -0.36      116  |   +0.11 1542 |   -0.47 2201 |   -5.86 2137 |  Oral Roberts
1894  Anquan Boldin Jr.         =  -0.36      178  |   +0.05 1602 |   -0.41 2128 |  -10.12 2518 |  Stonehill
1895  Axton Perry               =  -0.36      148  |   +0.78  878 |   -1.14 2804 |  -11.06 2595 |  Southeast Mo. St.
1896  Krystian Lewis            =  -0.37      349  |   +0.16 1488 |   -0.52 2255 |   -0.52 1616 |  Tulane
1897  Jackson Crawford          =  -0.37      277  |   +0.01 1647 |   -0.38 2088 |   -1.95 1777 |  Charleston So.
1898  Mike Price                =  -0.37      291  |   +0.57 1063 |   -0.94 2646 |  -11.16 2606 |  Chicago St.
1899  Malik Abdullahi           =  -0.37      196  |   -0.55 2280 |   +0.18 1429 |   -1.51 1725 |  Princeton
1900  Drew Steffe               =  -0.37      241  |   +0.06 1589 |   -0.44 2150 |   -7.39 2275 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Noah Otshudi              =  -0.37      339  |   -0.78 2486 |   +0.41 1148 |   +2.47 1340 |  Marshall
1902  Zack Parks                =  -0.37      217  |   -0.14 1822 |   -0.23 1922 |   -2.06 1791 |  North Dakota
1903  Musa Sagnia               =  -0.37      113  |   -0.34 2059 |   -0.03 1683 |   +4.60 1150 |  Virginia Tech
1904  Filip Brankovic           =  -0.37      101  |   -0.90 2580 |   +0.53 1016 |   +6.72  965 |  High Point
1905  Shareef Jackson           =  -0.38      254  |   -0.58 2317 |   +0.21 1384 |   -3.08 1891 |  Lafayette
1906  Samson Reilly             =  -0.38      232  |   +1.83  249 |   -2.21 3209 |   -4.02 1977 |  Sacred Heart
1907  Semetri (TT) Carr         =  -0.38      195  |   -0.10 1774 |   -0.28 1978 |   +3.39 1267 |  California
1908  Taye Moore                =  -0.38      161  |   -1.16 2783 |   +0.77  768 |   -7.43 2280 |  Western Ill.
1909  Mason Lee                 =  -0.38      189  |   +0.20 1442 |   -0.58 2317 |   -4.12 1985 |  North Florida
1910  Grant Best                =  -0.39      314  |   -0.48 2223 |   +0.09 1526 |   -2.60 1844 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Joe Hurlburt              =  -0.39      247  |   +0.55 1083 |   -0.93 2640 |   -5.76 2129 |  The Citadel
1912  Isak Homelius             =  -0.39      168  |   +0.82  849 |   -1.20 2851 |  -12.38 2683 |  Eastern Wash.
1913  Kordrick Turner           =  -0.39      177  |   -0.62 2354 |   +0.22 1371 |   -8.58 2385 |  Northwestern St.
1914  Max Alexander             =  -0.39      242  |   +1.02  680 |   -1.42 2977 |   +0.79 1484 |  Houston Christian
1915  Jaden Winston             =  -0.39      200  |   -0.44 2171 |   +0.04 1598 |   +3.56 1249 |  Pacific
1916  Rodrigo Farias            =  -0.40      127  |   -0.31 2022 |   -0.09 1762 |   -6.94 2234 |  West Florida
1917  Tate McCubbin             =  -0.40      154  |   +1.24  533 |   -1.64 3077 |   -5.47 2098 |  UNI
1918  Jacob Beccles             =  -0.40      209  |   -0.52 2255 |   +0.12 1496 |   +2.11 1380 |  Cornell
1919  Treyson Anderson          =  -0.40      169  |   +0.41 1216 |   -0.80 2528 |   +3.94 1215 |  Butler
1920  Jacob Zhu                 =  -0.40      143  |   +0.63 1010 |   -1.03 2717 |   -5.35 2090 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  AJ Rodriguez              =  -0.40      151  |   -0.79 2490 |   +0.39 1171 |  -20.87 3060 |  Wagner
1922  Trey Lewis                =  -0.40      236  |   +0.43 1189 |   -0.84 2559 |   -7.76 2312 |  Ball St.
1923  Miikka Muurinen           =  -0.41      187  |   +0.04 1610 |   -0.45 2169 |   +8.30  845 |  Arkansas
1924  Emondrek Erkins-Ford      =  -0.41      153  |   -0.05 1704 |   -0.36 2073 |   -4.76 2038 |  Western Ky.
1925  Christian Green           =  -0.41      183  |   -0.47 2204 |   +0.06 1574 |   -0.53 1618 |  SFA
1926  Aaron Clark               =  -0.41      233  |   -0.00 1655 |   -0.41 2120 |   -5.54 2103 |  Little Rock
1927  Lionel Larvadain          =  -0.41      119  |   -1.01 2669 |   +0.59  941 |  -20.09 3035 |  Southern U.
1928  James Brown               =  -0.41      287  |   -0.44 2180 |   +0.03 1608 |   -1.38 1709 |  Howard
1929  Jahvin Carter             =  -0.42      284  |   +0.05 1607 |   -0.46 2184 |   -2.51 1834 |  Middle Tenn.
1930  Shey Eberwein             =  -0.42      181  |   +0.03 1622 |   -0.45 2171 |   -7.13 2253 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Samuel Mbingazo           =  -0.42      124  |   +0.04 1621 |   -0.45 2174 |  -12.91 2719 |  Jacksonville
1932  Jacob Furphy              =  -0.42      112  |   -0.24 1946 |   -0.18 1870 |   +4.55 1155 |  Boston College
1933  Trent Sisley              =  -0.42      100  |   +0.36 1262 |   -0.78 2504 |  +11.23  637 |  Indiana
1934  Abijah Franklin           =  -0.42      219  |   +0.05 1605 |   -0.47 2198 |   +2.96 1308 |  Furman
1935  Josh Lowe                 =  -0.42      188  |   -0.00 1657 |   -0.42 2133 |   -9.45 2457 |  Eastern Ky.
1936  Elliot Tulip              =  -0.42      108  |   -0.01 1664 |   -0.41 2127 |   -3.07 1890 |  Southern Miss.
1937  Alexander Daushvili       =  -0.42      215  |   -0.73 2448 |   +0.31 1269 |   -1.56 1729 |  VMI
1938  Alec Anigbata             =  -0.42      251  |   -1.24 2838 |   +0.82  726 |   +0.16 1550 |  Utah
1939  Isaiah Wilks              =  -0.43      126  |   -1.32 2896 |   +0.89  658 |   -9.44 2455 |  Louisiana
1940  Felipe Minzer             =  -0.43      260  |   -1.01 2673 |   +0.58  962 |   -6.48 2195 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Oliver Spence             =  -0.43      110  |   +0.17 1470 |   -0.59 2337 |   -8.93 2416 |  Morgan St.
1942  Keshawn Fisher            =  -0.43      304  |   +1.65  328 |   -2.07 3187 |   -6.92 2231 |  Winthrop
1943  Leif Moeller              =  -0.43      225  |   -0.36 2090 |   -0.06 1732 |   +3.22 1284 |  UTEP
1944  Ethan Potter              =  -0.43      250  |   -0.12 1802 |   -0.30 2012 |   -9.98 2510 |  Utah Tech
1945  Lucas Lueth               =  -0.43      306  |   +0.25 1379 |   -0.68 2412 |   -0.45 1610 |  Penn
1946  Tate Laczkowski           =  -0.43      239  |   -0.35 2069 |   -0.08 1757 |   -3.85 1959 |  Army West Point
1947  Tyler Rolison             =  -0.44      338  |   +0.81  852 |   -1.25 2883 |  -10.52 2550 |  Southeastern La.
1948  Anthony Thompson          =  -0.44      183  |   -0.68 2404 |   +0.24 1356 |   +5.83 1043 |  Ohio St.
1949  Quinn Gibson              =  -0.44      207  |   +0.84  837 |   -1.27 2894 |   +0.35 1537 |  Cornell
1950  Trevor Polite             =  -0.44      146  |   +1.38  459 |   -1.82 3134 |   -2.21 1805 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Gabe Cupps                =  -0.44      194  |   -0.03 1687 |   -0.41 2123 |   +2.24 1368 |  UIC
1952  Gasper Skorjanc           =  -0.44      246  |   -1.48 2986 |   +1.04  555 |   -8.90 2411 |  East Texas A&M
1953  Ross Candelino            =  -0.44      331  |   +0.81  855 |   -1.25 2886 |   +0.41 1532 |  Fresno St.
1954  Patrick Tivnan Jr.        =  -0.44      117  |   -0.31 2017 |   -0.14 1826 |   -1.68 1747 |  Dartmouth
1955  David Fuchs               =  -0.44      159  |   -0.57 2305 |   +0.13 1491 |   +0.69 1496 |  Clemson
1956  Tyler Lundblade           =  -0.44      195  |   -1.23 2827 |   +0.79  744 |   +5.77 1049 |  Tennessee
1957  Aidan Able                =  -0.44      314  |   -1.03 2687 |   +0.59  952 |   -8.18 2347 |  UMBC
1958  TJ Johnson                =  -0.45      295  |   -0.10 1776 |   -0.35 2058 |   -0.97 1658 |  VMI
1959  Duce Paschal              =  -0.45      140  |   -1.12 2754 |   +0.67  865 |   -1.73 1753 |  Indiana St.
1960  Jaden Alexander           =  -0.45      294  |   +0.13 1512 |   -0.58 2314 |   +1.06 1459 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Christian Doerr           =  -0.45      193  |   -0.36 2078 |   -0.10 1777 |   +3.55 1251 |  Towson
1962  Jerry Ashley Jr.          =  -0.45      238  |   -0.36 2080 |   -0.10 1774 |   -7.34 2273 |  Navy
1963  Colin Smith               =  -0.46      138  |   -0.83 2525 |   +0.38 1187 |   -4.07 1982 |  Northwestern
1964  Tim Hall Jr.              =  -0.46      114  |   -0.91 2592 |   +0.46 1091 |   -9.44 2454 |  West Florida
1965  Najimi George             =  -0.46      100  |   -0.38 2104 |   -0.08 1750 |   -4.56 2021 |  Samford
1966  Elijah Saunders           =  -0.46      126  |   +0.42 1202 |   -0.88 2582 |   +0.93 1472 |  Providence
1967  Deshaun Jackson Jr.       =  -0.46      228  |   -0.92 2597 |   +0.47 1087 |   -4.56 2020 |  South Carolina St.
1968  Brannon Martinsen         =  -0.46      102  |   -1.17 2799 |   +0.72  819 |   +0.74 1492 |  San Diego
1969  Andrew Ball               =  -0.46      151  |   +0.29 1342 |   -0.75 2477 |   -0.69 1631 |  Richmond
1970  Chancellor Perkins        =  -0.46      101  |   -0.28 1987 |   -0.18 1868 |   -7.91 2324 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Bishop Boswell            =  -0.46      218  |   -0.60 2331 |   +0.14 1472 |   -0.71 1633 |  Maryland
1972  TJ Coulter                =  -0.46      125  |   +0.21 1428 |   -0.67 2403 |   +4.22 1191 |  Nevada
1973  MJ Thomas                 =  -0.46      140  |   +0.14 1502 |   -0.60 2347 |   -3.30 1908 |  UNLV
1974  Bol Dengdit               =  -0.46      208  |   -0.38 2112 |   -0.08 1755 |   -0.61 1623 |  Hawaii
1975  Tan Yildizoglu            =  -0.46      245  |   -0.46 2199 |   -0.00 1642 |   +1.99 1386 |  Siena
1976  Derek Goodman             =  -0.47      270  |   +0.59 1048 |   -1.06 2732 |   -9.38 2447 |  Mercer
1977  Cutter Sisk               =  -0.47      157  |   +0.63 1005 |   -1.10 2775 |   -7.59 2298 |  Wofford
1978  Justin Redmond            =  -0.47      200  |   -0.01 1660 |   -0.46 2187 |   -8.65 2392 |  West Ga.
1979  Clen David Jacob Moore    =  -0.47      158  |   +0.75  900 |   -1.22 2862 |   -4.04 1981 |  Merrimack
1980  McCaden Adams             =  -0.47      335  |   +0.29 1339 |   -0.76 2495 |   -6.94 2233 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Julius Clark              =  -0.47      113  |   -0.97 2645 |   +0.50 1048 |  -10.69 2561 |  North Ala.
1982  Robbie Long III           =  -0.47      141  |   -0.81 2513 |   +0.34 1234 |  -10.20 2525 |  Loyola Maryland
1983  Desmond Bellot Jr         =  -0.48       88  |   -1.26 2854 |   +0.78  755 |   -0.77 1641 |  Fordham
1984  Emanuel Richards          =  -0.48      213  |   -0.40 2126 |   -0.08 1753 |   -1.31 1702 |  Eastern Mich.
1985  Ty Davis                  =  -0.48      218  |   +1.33  490 |   -1.81 3127 |   -3.02 1886 |  Samford
1986  DJ Hubbard                =  -0.48      279  |   -1.03 2685 |   +0.55  997 |   -2.17 1799 |  Charleston So.
1987  Leroy Kelly IV            =  -0.48      242  |   -1.24 2839 |   +0.76  779 |   -5.12 2070 |  Tarleton St.
1988  Alex Harper               =  -0.48      157  |   +0.11 1532 |   -0.60 2344 |   -2.85 1867 |  Charleston So.
1989  Kyrone Alexander          =  -0.48      350  |   -0.54 2273 |   +0.05 1580 |   -0.76 1637 |  Boston U.
1990  Logan Woods               =  -0.49      344  |   +0.67  971 |   -1.16 2819 |   -4.17 1988 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Jake West                 =  -0.49      329  |   +0.70  942 |   -1.18 2829 |   -2.44 1831 |  Northwestern
1992  Preston Vandermyde        =  -0.49      133  |   +0.09 1566 |   -0.58 2312 |  -13.29 2744 |  Utah Tech
1993  Dayton Forsythe           =  -0.49      121  |   -0.19 1872 |   -0.30 2009 |   +3.58 1245 |  Oklahoma
1994  Zion Ibekwe               =  -0.49       75  |   -0.09 1765 |   -0.40 2104 |  -13.84 2774 |  Hampton
1995  Randall Pettus II         =  -0.49      245  |   -0.28 1989 |   -0.20 1897 |   -6.08 2157 |  Elon
1996  Alex Charlotin            =  -0.49       87  |   -0.67 2401 |   +0.18 1421 |   -5.04 2060 |  Marshall
1997  Davide Poser              =  -0.49       76  |   -1.17 2797 |   +0.68  857 |  -10.38 2540 |  New Hampshire
1998  Melakih Cunningham        =  -0.49      169  |   +0.52 1107 |   -1.01 2700 |   -5.57 2110 |  Missouri St.
1999  Justin Menard             =  -0.49      231  |   +0.11 1539 |   -0.61 2355 |   -0.94 1656 |  Colorado St.
2000  TJ Crumble                =  -0.50      105  |   -1.32 2895 |   +0.82  722 |   +1.19 1450 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Kevin Gad                 =  -0.50       75  |   +0.22 1412 |   -0.72 2446 |   -0.18 1584 |  Saint Mary's (CA)
2002  Drew Harris               =  -0.50      236  |   -0.75 2457 |   +0.25 1345 |   -2.39 1823 |  Howard
2003  Karon Boyd                =  -0.50      305  |   -0.35 2070 |   -0.15 1838 |   -7.16 2256 |  Mercer
2004  T.J. Caldwell             =  -0.50      215  |   +0.38 1240 |   -0.88 2587 |   +0.48 1518 |  UAB
2005  Lucas Hobin               =  -0.50      307  |   +0.61 1031 |   -1.11 2780 |   -2.43 1830 |  Air Force
2006  Amari McCottry            =  -0.50      270  |   -1.28 2873 |   +0.78  763 |   +3.69 1234 |  Saint Louis
2007  Anthony Smith lll         =  -0.50      283  |   +1.94  211 |   -2.45 3231 |   -7.49 2285 |  Winthrop
2008  Amari Owens               =  -0.50       77  |   -0.50 2239 |   -0.01 1645 |  -13.61 2768 |  Eastern Ky.
2009  Travis Perry              =  -0.51      117  |   -0.14 1823 |   -0.36 2077 |   +2.53 1333 |  Dayton
2010  Adrame Diongue            =  -0.51      128  |   -0.91 2584 |   +0.40 1165 |   -8.75 2397 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Kole Hanson               =  -0.51      215  |   -0.92 2598 |   +0.42 1140 |   -9.44 2456 |  Holy Cross
2012  Jamari Phillips           =  -0.51      226  |   -0.55 2285 |   +0.04 1600 |   -3.31 1909 |  Washington St.
2013  Hunter Carter             =  -0.51      116  |   -0.36 2083 |   -0.15 1841 |  -10.67 2559 |  Nicholls
2014  Darius Carr               =  -0.51      102  |   -0.64 2368 |   +0.12 1495 |   -7.41 2278 |  UTRGV
2015  Hassan Washington         =  -0.51      131  |   -0.92 2593 |   +0.40 1156 |   -6.42 2184 |  Grambling
2016  Jordan Clark              =  -0.51      222  |   -1.07 2723 |   +0.56  986 |  -11.01 2589 |  Montana
2017  Will Feagles              =  -0.51      132  |   +0.53 1092 |   -1.05 2727 |   -3.43 1917 |  William & Mary
2018  Luke Susko                =  -0.52      173  |   +0.35 1271 |   -0.86 2574 |   +2.22 1370 |  Southern Ill.
2019  Samu Adler                =  -0.52      188  |   -1.29 2884 |   +0.78  764 |   +4.88 1124 |  Butler
2020  Deuce Jones               =  -0.52      268  |   -0.05 1713 |   -0.47 2188 |   +0.66 1500 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Kwame Evans Jr.           =  -0.52      203  |   -0.82 2516 |   +0.30 1282 |   +2.18 1372 |  Villanova
2022  Cheick Sylla              =  -0.52       95  |   -0.54 2278 |   +0.02 1621 |   -3.75 1952 |  Massachusetts
2023  Noah Treadwell            =  -0.53      197  |   -0.82 2515 |   +0.29 1295 |   -5.70 2122 |  South Carolina St.
2024  Anderson Diaz             =  -0.53      155  |   -0.33 2044 |   -0.20 1892 |   -1.73 1751 |  Alabama
2025  Mambourou Mara            =  -0.53      183  |   -0.02 1680 |   -0.50 2242 |   +0.68 1497 |  Houston Christian
2026  DJ Sandi                  =  -0.53      114  |   -1.07 2721 |   +0.54 1002 |   -7.70 2307 |  American
2027  Isaac Dye                 =  -0.53      189  |   +0.44 1185 |   -0.97 2665 |   -5.38 2092 |  Abilene Christian
2028  Eze Wali                  =  -0.53      183  |   -0.21 1916 |   -0.32 2028 |   -7.52 2289 |  West Florida
2029  Christian Nitu            =  -0.53      120  |   -0.25 1950 |   -0.28 1983 |   +1.36 1441 |  McNeese
2030  Bo Aldridge               =  -0.53      232  |   +0.17 1464 |   -0.71 2433 |   -9.71 2480 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Jaiden Haynes             =  -0.53      302  |   -0.58 2316 |   +0.05 1588 |   -3.93 1966 |  Youngstown St.
2032  Dennis Johnson III        =  -0.54      262  |   +0.85  828 |   -1.38 2956 |   -3.87 1961 |  Portland St.
2033  Heri Bukinga              =  -0.54       86  |   -1.03 2689 |   +0.50 1055 |  -13.91 2781 |  Omaha
2034  Brian Amuneke             =  -0.54      295  |   +1.17  582 |   -1.70 3100 |   +0.57 1509 |  Fresno St.
2035  Daniel Ogunyemi           =  -0.54      246  |   +0.06 1595 |   -0.60 2346 |   -6.58 2201 |  Yale
2036  Kaden Cooper              =  -0.54      170  |   -0.09 1764 |   -0.45 2170 |   +1.40 1440 |  East Carolina
2037  Bryce Ford                =  -0.54      115  |   +0.67  973 |   -1.21 2857 |   +6.48  977 |  Arizona St.
2038  Arterio Morris            =  -0.54      153  |   -0.86 2552 |   +0.32 1258 |   -6.77 2215 |  Tennessee St.
2039  Mason Blazer              =  -0.55      167  |   +0.22 1409 |   -0.77 2502 |   -0.75 1636 |  FIU
2040  Stefan Marjanovic         =  -0.55      115  |   -1.02 2679 |   +0.47 1083 |  -11.04 2593 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Binael Basil              =  -0.55      131  |   -1.05 2705 |   +0.50 1047 |   -7.97 2330 |  A&M-Corpus Christi
2042  Justin Burns              =  -0.55      133  |   -0.44 2183 |   -0.11 1790 |   -0.09 1576 |  Drake
2043  Segun Ezekiel Obe         =  -0.55       97  |   +0.68  960 |   -1.24 2871 |  -20.04 3032 |  Rider
2044  Jinup Dobuol              =  -0.55      110  |   -1.82 3128 |   +1.26  400 |  -13.13 2734 |  Monmouth
2045  Neo Avdalas               =  -0.56      100  |   +0.00 1653 |   -0.56 2292 |   +2.31 1358 |  North Carolina
2046  Aleksander Pachucki       =  -0.56      397  |   -0.01 1667 |   -0.55 2283 |  -10.79 2566 |  Bucknell
2047  Omer Mayer                =  -0.56      143  |   -1.65 3068 |   +1.09  508 |   -1.45 1716 |  Purdue
2048  Sammie Yeanay             =  -0.56      205  |   -0.61 2346 |   +0.05 1589 |   +4.42 1170 |  California
2049  Matt Mbole                =  -0.56       90  |   -1.16 2786 |   +0.59  943 |   -0.87 1648 |  UAB
2050  Jyi Dawkins               =  -0.56      121  |   -0.19 1881 |   -0.37 2082 |   -7.94 2327 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Myles Walker              =  -0.56      101  |   -0.42 2152 |   -0.14 1829 |   -1.16 1678 |  Nevada
2052  David Simon               =  -0.57      119  |   -0.21 1906 |   -0.36 2072 |  -13.49 2759 |  West Ga.
2053  Markus Pastorcic-Straun   =  -0.57      157  |   +0.29 1341 |   -0.86 2572 |   -2.86 1869 |  IU Indy
2054  Deke Thompson             =  -0.57      239  |   -0.40 2129 |   -0.17 1857 |  -10.36 2539 |  Omaha
2055  Eric Chatfield Jr         =  -0.57      178  |   +0.13 1516 |   -0.70 2430 |   -9.18 2435 |  Bryant
2056  Isaiah Langham            =  -0.57      200  |   +0.02 1633 |   -0.60 2339 |   -3.59 1933 |  Brown
2057  Tim Franks                =  -0.58      253  |   -0.30 2014 |   -0.27 1971 |   -0.38 1604 |  St. Thomas (MN)
2058  Chase Konieczny           =  -0.58      292  |   +0.89  795 |   -1.46 2997 |   -5.07 2065 |  FGCU
2059  Michael Montano           =  -0.58      112  |   -0.18 1863 |   -0.40 2108 |  -11.94 2657 |  Southern Miss.
2060  Mason Nicholson           =  -0.58      111  |   -0.06 1718 |   -0.52 2254 |   -2.42 1828 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Jordyn Kee                =  -0.58      101  |   -1.09 2731 |   +0.51 1040 |   -6.78 2217 |  Radford
2062  Keyon Kensie Jr.          =  -0.58       96  |   -0.37 2094 |   -0.21 1907 |   -0.76 1638 |  Nevada
2063  Rashund Washington Jr     =  -0.58      222  |   -0.19 1869 |   -0.40 2106 |   +2.15 1375 |  UIC
2064  Peyton Heiss              =  -0.58      219  |   -0.55 2287 |   -0.04 1688 |   -2.01 1786 |  IU Indy
2065  Rickey Ballard            =  -0.59      279  |   -0.01 1669 |   -0.57 2310 |   -7.55 2292 |  Queens (NC)
2066  Regimantas Ciunys         =  -0.59      112  |   -1.48 2989 |   +0.90  656 |  -10.36 2538 |  UMBC
2067  JaVar Daniel              =  -0.59       78  |   -0.41 2141 |   -0.17 1867 |   -7.74 2309 |  Tarleton St.
2068  Nehemiah Reedus           =  -0.59      107  |   -0.95 2619 |   +0.36 1202 |   -9.72 2481 |  Delaware St.
2069  Amir Danforth             =  -0.59       79  |   +0.96  740 |   -1.55 3037 |   -9.52 2461 |  North Dakota St.
2070  Sir Mohammed              =  -0.59       90  |   -0.68 2405 |   +0.08 1539 |   -6.69 2207 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Josiah Johnson            =  -0.59      167  |   -1.13 2770 |   +0.54 1004 |   -1.67 1743 |  UC Irvine
2072  Cameron Williams          =  -0.59      129  |   +0.45 1171 |   -1.04 2722 |   -4.56 2019 |  Kent St.
2073  Bryce Cofield             =  -0.59      247  |   -1.03 2690 |   +0.44 1116 |   +0.37 1534 |  CSU Bakersfield
2074  Will Occomy               =  -0.59       81  |   -1.79 3117 |   +1.19  445 |  -12.06 2666 |  Robert Morris
2075  Kareem Watson             =  -0.60      179  |   -0.67 2400 |   +0.07 1558 |  -21.24 3066 |  Wagner
2076  Peyton White              =  -0.60      205  |   -0.06 1720 |   -0.54 2268 |   +3.77 1228 |  Nevada
2077  Pedro Santos              =  -0.60      200  |   -0.43 2158 |   -0.17 1864 |   -7.65 2304 |  UAlbany
2078  Carter Evanson            =  -0.60      249  |   -0.28 1988 |   -0.32 2027 |   -2.42 1827 |  North Dakota
2079  Darryl Simmons II         =  -0.60       93  |   -0.34 2063 |   -0.26 1959 |   +1.74 1414 |  Villanova
2080  Mike Evbagharu            =  -0.60      198  |   +1.04  664 |   -1.65 3079 |  -13.00 2724 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Paul Jones III            =  -0.60      210  |   -0.49 2229 |   -0.12 1803 |   +0.64 1505 |  James Madison
2082  Edouard Benoit            =  -0.60      216  |   +0.39 1228 |   -1.00 2687 |   -1.36 1706 |  Lehigh
2083  Novak Manojlovic          =  -0.61      119  |   -0.56 2296 |   -0.05 1708 |   -9.78 2489 |  Manhattan
2084  Spence Wewe               =  -0.62      138  |   -0.26 1962 |   -0.36 2075 |  -10.28 2534 |  Hofstra
2085  Carl Daughtery Jr.        =  -0.62      208  |   -0.22 1924 |   -0.40 2110 |   -1.28 1696 |  Kansas City
2086  Owen Mackay               =  -0.62      258  |   -0.23 1932 |   -0.39 2101 |   -9.53 2462 |  Utah Tech
2087  Rashaan Mbemba            =  -0.62      167  |   -0.38 2107 |   -0.24 1946 |   -2.69 1851 |  Colorado St.
2088  Justin Johnson            =  -0.62      247  |   -1.41 2948 |   +0.78  754 |  -12.00 2663 |  LIU
2089  Miguel Allen              =  -0.63       77  |   -0.29 1994 |   -0.34 2050 |   -2.77 1860 |  Charlotte
2090  Evan Ramsey               =  -0.63      195  |   -0.23 1935 |   -0.40 2107 |   -7.57 2295 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Keegan Harvey             =  -0.63      301  |   -1.44 2964 |   +0.81  734 |   -7.56 2294 |  Bryant
2092  Christian Jones           =  -0.63      170  |   -1.11 2752 |   +0.48 1069 |   -7.54 2291 |  Long Beach St.
2093  Jaylen Robinson           =  -0.63      195  |   +0.14 1501 |   -0.77 2503 |   -1.77 1760 |  Sacred Heart
2094  Amire Robinson            =  -0.64       90  |   -0.09 1762 |   -0.55 2282 |   -8.76 2400 |  Oral Roberts
2095  Yvens Paul                =  -0.64      149  |   -0.61 2349 |   -0.02 1671 |  -11.76 2645 |  Eastern Ky.
2096  Elijah Perkins            =  -0.64      142  |   -1.01 2672 |   +0.37 1196 |   -6.74 2211 |  Saint Peter's
2097  Jacob Taylor              =  -0.64      307  |   -1.24 2830 |   +0.60  940 |   -2.21 1806 |  Charleston So.
2098  Holden Pierre-Louis       =  -0.64       83  |   -1.00 2667 |   +0.36 1201 |  -12.07 2667 |  Quinnipiac
2099  Willan Marie-Anais        =  -0.64      169  |   +0.11 1531 |   -0.76 2491 |   -5.69 2121 |  Abilene Christian
2100  Jadin Collins-Roberts     =  -0.65      273  |   -1.35 2920 |   +0.71  827 |   -2.60 1846 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Akbar Waheed III          =  -0.65       85  |   -0.98 2651 |   +0.34 1237 |   -0.48 1613 |  St. Bonaventure
2102  Carl Thompson III         =  -0.65      160  |   -0.03 1690 |   -0.61 2359 |   -5.06 2064 |  Purdue Fort Wayne
2103  Zion Stanford             =  -0.65      267  |   -0.55 2293 |   -0.10 1781 |   +2.40 1345 |  Towson
2104  Jamar Livingston          =  -0.65      118  |   -1.21 2821 |   +0.55  993 |   -7.12 2251 |  Youngstown St.
2105  Amar Amkou                =  -0.65      147  |   -1.18 2801 |   +0.52 1018 |   -1.59 1735 |  North Texas
2106  Xavier Booker             =  -0.66      147  |   -0.08 1747 |   -0.58 2316 |   +4.34 1178 |  UCLA
2107  Clayton Jewell            =  -0.66       93  |   -0.44 2172 |   -0.22 1918 |  -13.90 2779 |  Southeast Mo. St.
2108  Cbo Newton                =  -0.66      103  |   -0.20 1901 |   -0.46 2183 |   -7.26 2261 |  Tennessee Tech
2109  Brandin Cummings          =  -0.67      128  |   +0.58 1055 |   -1.25 2887 |   -4.25 1997 |  Memphis
2110  Malachi Johnson           =  -0.67      259  |   -0.44 2173 |   -0.23 1925 |   -9.58 2467 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Dan Mukuna                =  -0.67      202  |   -0.55 2292 |   -0.11 1795 |   -7.00 2240 |  A&M-Corpus Christi
2112  Jon Mani                  =  -0.67      215  |   -0.91 2589 |   +0.24 1350 |   -6.43 2189 |  UNC Greensboro
2113  Marcus Eaves              =  -0.67      170  |   +0.78  877 |   -1.45 2989 |  -13.23 2739 |  Southeast Mo. St.
2114  Landon Williams           =  -0.67      175  |   -0.07 1731 |   -0.60 2354 |   -6.20 2169 |  Dartmouth
2115  Ryder Bradley             =  -0.67      297  |   +0.31 1319 |   -0.98 2677 |  -16.05 2879 |  Oakland
2116  Jovani Ruff               =  -0.67      134  |   -1.45 2969 |   +0.77  767 |   -0.32 1597 |  California
2117  Jordan Pickett            =  -0.68      260  |   -0.73 2445 |   +0.05 1586 |   -7.07 2247 |  SIUE
2118  KJ Torbert                =  -0.68       94  |   +1.05  657 |   -1.73 3113 |   -5.01 2057 |  Bowling Green
2119  Isaiah Carroll            =  -0.68      100  |   -0.78 2480 |   +0.10 1521 |   -5.99 2148 |  Penn
2120  Vukasin Todorovic         =  -0.68       99  |   -1.13 2764 |   +0.45 1106 |   -6.45 2190 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Jaden Newell              =  -0.68      101  |   +0.56 1076 |   -1.24 2874 |  -17.24 2945 |  Jacksonville
2122  Peter Kramer              =  -0.68      116  |   +0.41 1213 |   -1.09 2762 |   -3.20 1902 |  Lehigh
2123  Martin Minarovjech        =  -0.68       83  |   -0.47 2216 |   -0.21 1899 |   -1.82 1768 |  Lamar University
2124  Raúl Villar               =  -0.68      213  |   -0.08 1748 |   -0.60 2349 |   -7.00 2242 |  Elon
2125  Kenyata Carbon            =  -0.68      136  |   +0.33 1296 |   -1.01 2693 |   -6.43 2187 |  Morehead St.
2126  Osiris Grady              =  -0.68      169  |   -0.95 2623 |   +0.27 1318 |  -10.86 2576 |  Sacramento St.
2127  Owen Larson               =  -0.68      289  |   -0.83 2530 |   +0.15 1464 |   -1.72 1750 |  Drake
2128  Carter Hopoi              =  -0.69      236  |   -0.66 2391 |   -0.02 1670 |   -0.18 1586 |  Valparaiso
2129  Adam Oumiddoch            =  -0.69      113  |   +0.35 1266 |   -1.04 2721 |   +3.27 1281 |  Villanova
2130  Troy Henderson            =  -0.69      105  |   -0.19 1884 |   -0.49 2224 |   +1.88 1400 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Trey Miller               =  -0.69      151  |   -0.89 2570 |   +0.20 1394 |  -16.36 2897 |  Alabama St.
2132  Louis Bond                =  -0.69      367  |   +0.84  831 |   -1.54 3033 |   -3.76 1953 |  Northeastern
2133  Chad Moodie               =  -0.69      215  |   -0.21 1912 |   -0.48 2213 |   -4.26 1999 |  App State
2134  Sherman Weatherspoon IV   =  -0.69      112  |   -0.75 2460 |   +0.05 1583 |   -1.10 1673 |  Utah Valley
2135  Zyree Collins             =  -0.70      297  |   -0.99 2655 |   +0.29 1291 |   -6.73 2210 |  Austin Peay
2136  Parrish Edmond, Jr.       =  -0.70      169  |   +0.33 1299 |   -1.02 2709 |   -1.47 1720 |  Siena
2137  Connor Lyons              =  -0.70       88  |   -1.31 2893 |   +0.62  915 |  -13.10 2732 |  Bryant
2138  Trey Boyd III             =  -0.70       81  |   -0.62 2359 |   -0.08 1752 |  -12.41 2687 |  Hofstra
2139  Liam Koelsch              =  -0.70      118  |   +0.27 1354 |   -0.98 2673 |   -7.24 2260 |  Northeastern
2140  Matheo Coffi              =  -0.70      323  |   -0.75 2461 |   +0.05 1592 |  -10.03 2512 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Jalen Harper              =  -0.71       97  |   +0.12 1525 |   -0.83 2550 |   +5.82 1044 |  Rhode Island
2142  Caleb Smith               =  -0.71       85  |   -0.14 1820 |   -0.56 2297 |   -8.54 2379 |  CSUN
2143  Damarion Bonds            =  -0.71      165  |   -0.54 2274 |   -0.17 1855 |  -16.72 2918 |  Alabama St.
2144  Marcus Whitlock           =  -0.71      200  |   +0.44 1181 |   -1.15 2811 |   -4.17 1990 |  Middle Tenn.
2145  KiJan Robinson            =  -0.71      119  |   -1.05 2707 |   +0.35 1220 |   -4.70 2030 |  Binghamton
2146  Armonii Benjamin          =  -0.71       87  |   -0.60 2339 |   -0.10 1782 |  -25.62 3159 |  Southern U.
2147  Evan Mahaffey             =  -0.71      202  |   -1.20 2815 |   +0.49 1062 |   +3.15 1293 |  Akron
2148  JoJo Wallace              =  -0.71      153  |   -0.13 1806 |   -0.58 2321 |   -2.99 1881 |  Sacred Heart
2149  Luca Soroa Schaller       =  -0.71      384  |   +0.05 1606 |   -0.76 2485 |  -10.94 2581 |  Bucknell
2150  Parker Seithel            =  -0.71       97  |   -0.43 2161 |   -0.28 1979 |  -10.27 2532 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Ethan Sage                =  -0.72      182  |   -0.06 1714 |   -0.66 2397 |   -2.11 1795 |  Belmont
2152  Will Davies               =  -0.72      358  |   +1.33  487 |   -2.05 3185 |   -4.17 1992 |  Vermont
2153  Chris Morgan              =  -0.72      165  |   -0.42 2155 |   -0.29 1998 |   -5.15 2075 |  Purdue Fort Wayne
2154  Trey Campbell             =  -0.72      298  |   -0.48 2228 |   -0.23 1931 |   -0.01 1569 |  Utah
2155  DaCory Porter             =  -0.72       78  |   +0.08 1577 |   -0.80 2515 |   -4.87 2042 |  Eastern Mich.
2156  Ethan Griffin             =  -0.72      111  |   -0.82 2517 |   +0.10 1520 |  -24.03 3131 |  Alcorn
2157  Fredy-Salam Sylla         =  -0.72      181  |   -0.66 2392 |   -0.06 1715 |   -8.62 2391 |  Southern Ind.
2158  Bryson Wheatfall          =  -0.72       81  |   -1.02 2678 |   +0.29 1287 |  -12.45 2691 |  A&M-Corpus Christi
2159  KJ Garris Jr              =  -0.72      217  |   -0.07 1733 |   -0.65 2391 |  -14.49 2812 |  Robert Morris
2160  Steven Reynolds III       =  -0.73      179  |   -0.86 2550 |   +0.14 1479 |   -5.37 2091 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Jaylen Hunter-Coleman     =  -0.73       75  |   -0.22 1926 |   -0.50 2244 |   -3.53 1928 |  San Francisco
2162  Larry Johnson             =  -0.73      206  |   +0.47 1151 |   -1.20 2844 |   +1.70 1418 |  McNeese
2163  Deuce Drake               =  -0.73      115  |   +0.56 1077 |   -1.29 2900 |   -6.10 2162 |  Temple
2164  Josh Jones                =  -0.73      178  |   -0.95 2622 |   +0.23 1370 |   -2.90 1873 |  North Dakota
2165  Alex Godley               =  -0.73      171  |   +0.59 1051 |   -1.32 2913 |   -9.85 2499 |  West Florida
2166  DJ Shine                  =  -0.73      232  |   -0.40 2130 |   -0.33 2040 |   -8.05 2337 |  West Florida
2167  Alex Constanza            =  -0.73      163  |   +0.28 1345 |   -1.02 2705 |   -1.28 1698 |  Pepperdine
2168  Julius Halaifonua         =  -0.73      218  |   +0.04 1620 |   -0.77 2501 |   +8.23  850 |  Oklahoma St.
2169  Amani Lyles               =  -0.74      100  |   -0.73 2444 |   -0.01 1653 |   +3.57 1246 |  Cincinnati
2170  Christian Henry           =  -0.74      171  |   -0.44 2185 |   -0.29 1999 |   -4.29 2002 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Rickey Bradley            =  -0.74      281  |   -0.65 2380 |   -0.09 1765 |   -1.73 1752 |  VMI
2172  Malik Olafioye            =  -0.74      137  |   -0.59 2320 |   -0.15 1843 |  -11.47 2619 |  Chicago St.
2173  Matthew Zobrist           =  -0.74      151  |   -0.36 2082 |   -0.38 2094 |   -3.77 1955 |  Belmont
2174  Maguire Mitchell          =  -0.74      250  |   -1.16 2787 |   +0.42 1137 |   -2.88 1870 |  Indiana St.
2175  Abdou Yadd                =  -0.74      141  |   -0.53 2264 |   -0.21 1903 |   -6.68 2206 |  Sacred Heart
2176  Jason Singleton           =  -0.74      206  |   +0.06 1588 |   -0.81 2531 |   -8.57 2383 |  Harvard
2177  Christian Gibson          =  -0.75      252  |   +0.92  765 |   -1.67 3087 |  -10.02 2511 |  Utah Tech
2178  Rylan Parsley             =  -0.75      107  |   -0.22 1923 |   -0.53 2262 |   -2.71 1854 |  Fresno St.
2179  Jacobe Whitted            =  -0.75      139  |   -0.23 1931 |   -0.52 2252 |  -11.11 2601 |  North Ala.
2180  BB.WASHINGTON             =  -0.75      122  |   +0.21 1423 |   -0.96 2663 |   -6.99 2239 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Josh Ojianwuna            =  -0.75      112  |   +0.18 1463 |   -0.93 2628 |   +1.95 1392 |  Ohio St.
2182  Ben Brown                 =  -0.75      126  |   -0.96 2629 |   +0.21 1387 |   -1.59 1734 |  Dartmouth
2183  PHOENIX.WOODSON           =  -0.75       82  |   -0.19 1879 |   -0.56 2295 |   -7.39 2276 |  New Mexico St.
2184  Ronald Jessamy            =  -0.75      122  |   -0.70 2424 |   -0.05 1700 |   +8.84  814 |  Texas St.
2185  Patrick McDonough         =  -0.75       84  |   -0.48 2226 |   -0.27 1968 |   -5.72 2125 |  Army West Point
2186  Frank Oguche              =  -0.75      176  |   +0.05 1601 |   -0.80 2526 |   -0.06 1574 |  Charlotte
2187  Aleix Sempere             =  -0.75      128  |   -0.69 2416 |   -0.06 1723 |   -9.06 2424 |  West Ga.
2188  Sano Rutatika             =  -0.75      171  |   +0.39 1227 |   -1.15 2810 |   -9.32 2444 |  West Florida
2189  Fynn Schott               =  -0.76       79  |   +0.81  854 |   -1.57 3046 |   -7.87 2318 |  Utah
2190  Niko Bundalo              =  -0.76      147  |   -0.55 2282 |   -0.21 1904 |   -6.09 2160 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Kayden Allen              =  -0.76      125  |   -0.13 1811 |   -0.63 2369 |   +0.41 1531 |  Georgia Tech
2192  Zion Sensley              =  -0.76      355  |   -0.19 1873 |   -0.57 2309 |   +0.46 1520 |  LMU (CA)
2193  Jordan Ellerbee           =  -0.76      161  |   -1.28 2870 |   +0.51 1034 |   +3.41 1266 |  Butler
2194  Pharrel Payne             =  -0.77      297  |   +0.02 1636 |   -0.79 2510 |   -0.71 1634 |  Maryland
2195  AT Manyuon                =  -0.77      163  |   -1.26 2857 |   +0.49 1057 |  -19.92 3028 |  Jackson St.
2196  De'Vion Lavergne          =  -0.77      198  |   -0.80 2509 |   +0.03 1606 |   -9.10 2430 |  Louisiana
2197  Isaiah Barganier          =  -0.77      111  |   -1.02 2682 |   +0.25 1338 |  -19.83 3024 |  Alabama St.
2198  Joshua Osayanrhion        =  -0.77      112  |   -0.03 1688 |   -0.74 2473 |  -12.77 2708 |  Queens (NC)
2199  Trevor Roe                =  -0.78      312  |   -0.73 2443 |   -0.05 1706 |  -10.24 2527 |  Le Moyne
2200  Kenneth Francis Jr.       =  -0.78      111  |   +0.37 1252 |   -1.14 2807 |   -5.97 2144 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Donovan Rakotonanahary    =  -0.78      185  |   -0.35 2071 |   -0.43 2144 |   -7.51 2288 |  Northern Ky.
2202  Larry Hughes II           =  -0.78      184  |   -1.04 2697 |   +0.26 1327 |  -11.10 2598 |  Sacramento St.
2203  Chris Mubiru              =  -0.78      222  |   +0.81  857 |   -1.58 3052 |   -0.08 1575 |  Houston Christian
2204  Peyton Smith              =  -0.78      204  |   -0.98 2654 |   +0.20 1390 |   -2.95 1878 |  Fairfield
2205  Jayden Cooper             =  -0.78      156  |   -1.72 3088 |   +0.94  620 |   -5.89 2141 |  ETSU
2206  Ethan Marten-Coney        =  -0.78       75  |   -0.63 2367 |   -0.15 1837 |  -15.33 2848 |  Bucknell
2207  JJ Chaikovsky             =  -0.78      124  |   -0.30 2005 |   -0.49 2216 |   -9.23 2437 |  Long Beach St.
2208  Isaiah Sullivan           =  -0.79      220  |   -0.39 2114 |   -0.40 2113 |   -2.91 1875 |  Delaware St.
2209  Rollie Castineyra         =  -0.79       82  |   -1.38 2933 |   +0.59  954 |   -6.08 2156 |  Massachusetts
2210  Gabrielius Jokubauskas    =  -0.79      138  |   +0.13 1508 |   -0.93 2625 |   -9.49 2459 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Xavier Thomas             =  -0.79      239  |   -1.98 3162 |   +1.18  452 |   -8.17 2344 |  Saint Peter's
2212  Josiah LeGree             =  -0.79      159  |   +0.48 1136 |   -1.28 2895 |   -8.50 2372 |  UTSA
2213  Duane Thompson            =  -0.79      252  |   -0.16 1838 |   -0.64 2380 |   -8.11 2341 |  Bryant
2214  EJ Ryans                  =  -0.80      249  |   +0.39 1226 |   -1.19 2838 |   +1.40 1438 |  South Dakota St.
2215  Michelangelo Oberti       =  -0.80      245  |   +0.74  907 |   -1.53 3032 |   -2.42 1826 |  Boston U.
2216  Trevor Best               =  -0.80      291  |   -1.06 2715 |   +0.26 1328 |   +0.00 1565 |  East Carolina
2217  Jaren Curtis              =  -0.80       91  |   -0.05 1708 |   -0.75 2476 |  -24.13 3135 |  Wagner
2218  Joseph Hunter             =  -0.80      125  |   -0.21 1907 |   -0.59 2333 |  -21.12 3063 |  Southern U.
2219  Mykolaus Ivanauskas       =  -0.80      112  |   -0.45 2192 |   -0.35 2060 |   -2.20 1803 |  NIU
2220  John Squire               =  -0.80      268  |   -0.82 2521 |   +0.02 1615 |   -4.40 2007 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Derek Edmond              =  -0.80      299  |   -1.41 2952 |   +0.61  923 |   -6.01 2152 |  USC Upstate
2222  Kole Grandison            =  -0.80       89  |   -0.13 1809 |   -0.67 2406 |   +6.64  970 |  Texas St.
2223  RJ Smith                  =  -0.80      165  |   -1.43 2961 |   +0.63  900 |   -5.10 2068 |  La Salle
2224  Matt Bewley               =  -0.81       76  |   -0.90 2575 |   +0.09 1531 |  -18.33 2991 |  LIU
2225  Mason Watkins             =  -0.81      223  |   -1.73 3090 |   +0.92  626 |  -10.57 2552 |  North Florida
2226  Michael Parrotta          =  -0.81      120  |   -0.55 2288 |   -0.26 1957 |   -7.61 2300 |  Quinnipiac
2227  Hamoudy Mashhour          =  -0.81      157  |   +0.13 1514 |   -0.94 2643 |  -18.07 2981 |  Oakland
2228  Erik Taylor               =  -0.81      195  |   -0.04 1699 |   -0.77 2496 |   -9.62 2472 |  Presbyterian
2229  Stef van Bussel           =  -0.81      196  |   -0.39 2120 |   -0.42 2132 |   -4.38 2004 |  South Dakota
2230  Quinton Perkins II        =  -0.81      299  |   -0.10 1768 |   -0.72 2442 |   -9.37 2446 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Samuel Obenjo             =  -0.81      223  |   -1.27 2862 |   +0.46 1098 |  -13.82 2773 |  Robert Morris
2232  Jayden Williams           =  -0.82      177  |   -0.27 1978 |   -0.54 2277 |   -4.21 1995 |  Ga. Southern
2233  Taj Walters               =  -0.82      146  |   +0.11 1535 |   -0.93 2634 |   -9.55 2463 |  Little Rock
2234  Colby Duggan              =  -0.82      211  |   -1.25 2846 |   +0.43 1120 |   +6.43  983 |  Boston College
2235  Kaan Onat                 =  -0.82      169  |   -0.88 2564 |   +0.06 1576 |   -1.35 1705 |  UT Martin
2236  Justus McNair             =  -0.82      200  |   -0.17 1851 |   -0.66 2394 |   -1.98 1780 |  Valparaiso
2237  David Bolden              =  -0.82      415  |   -0.95 2616 |   +0.13 1490 |  -10.91 2579 |  NJIT
2238  Afan Trnka                =  -0.82      229  |   -1.01 2671 |   +0.18 1417 |   -9.07 2425 |  Southern Ind.
2239  Izaiah Day                =  -0.82      111  |   +0.85  827 |   -1.67 3090 |  -13.26 2740 |  Morehead St.
2240  Matthew Hampton           =  -0.83      255  |   -0.36 2079 |   -0.47 2194 |   +0.53 1512 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Torrey Brooks Jr          =  -0.83      163  |   -0.60 2329 |   -0.23 1928 |  -11.07 2596 |  Monmouth
2242  Clayton Everett, Jr       =  -0.83       87  |   -0.79 2488 |   -0.04 1692 |   -9.61 2471 |  South Carolina St.
2243  Ray Adams                 =  -0.83      117  |   +0.08 1575 |   -0.91 2611 |   +3.56 1248 |  Seattle U
2244  Anthony Finkley           =  -0.83      243  |   -0.36 2085 |   -0.47 2199 |   -2.79 1864 |  La Salle
2245  Ray Cuevas                =  -0.83      208  |   -2.21 3196 |   +1.37  345 |   -4.91 2048 |  Brown
2246  Jack Riley                =  -0.83      278  |   -0.34 2055 |   -0.49 2228 |   -8.55 2380 |  Western Ill.
2247  Mateen Rafiq              =  -0.83      219  |   -0.25 1961 |   -0.58 2318 |   -0.63 1624 |  Cornell
2248  Hassan Koureissi          =  -0.83      188  |   -1.69 3077 |   +0.85  698 |   +0.62 1508 |  Fordham
2249  Josiah Sabino             =  -0.84      337  |   -0.24 1943 |   -0.60 2341 |   -5.58 2111 |  Manhattan
2250  Iliam Fevry               =  -0.84      172  |   +0.02 1634 |   -0.86 2568 |   -4.17 1989 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Vuk Boskovic              =  -0.84      221  |   -1.70 3084 |   +0.87  681 |  -14.63 2820 |  Bethune-Cookman
2252  Isaiah Rogers             =  -0.84      133  |   -0.84 2533 |   -0.00 1643 |   +3.61 1241 |  Stanford
2253  Bencao Vungo              =  -0.84      278  |   -0.56 2295 |   -0.28 1984 |  -18.30 2988 |  Texas Southern
2254  Jaelyn Lee                =  -0.84      129  |   -0.18 1868 |   -0.66 2395 |  -20.76 3056 |  Prairie View
2255  Mihailo Stijovic          =  -0.84       94  |   -1.32 2898 |   +0.48 1072 |  -19.90 3027 |  Florida A&M
2256  Mohamed Sankhe            =  -0.84      118  |   -1.11 2749 |   +0.27 1317 |   -8.18 2345 |  Washington St.
2257  Misha Bednostin           =  -0.84      110  |   -0.83 2531 |   -0.01 1650 |   -9.76 2486 |  Lafayette
2258  Jake Blackburn            =  -0.84      115  |   -0.44 2176 |   -0.41 2116 |   -5.63 2116 |  Binghamton
2259  Kerrington Kiel           =  -0.84      256  |   -0.12 1795 |   -0.73 2456 |   -6.50 2198 |  Troy
2260  Malik Messina-Moore       =  -0.85      243  |   +0.45 1170 |   -1.30 2907 |   -1.72 1749 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Max Garcia-Plata          =  -0.85      104  |   -0.55 2291 |   -0.30 2004 |  -18.06 2980 |  UIW
2262  Jaylin Craine             =  -0.85       85  |   -1.31 2889 |   +0.46 1100 |  -26.69 3178 |  Alcorn
2263  Jae'Coby Osborne          =  -0.85      273  |   -0.73 2449 |   -0.12 1801 |   -8.18 2348 |  New Mexico St.
2264  Jasir Rencher             =  -0.85       84  |   -0.85 2541 |   -0.01 1644 |   -2.34 1816 |  Washington
2265  Chiante Tramble           =  -0.85       90  |   -0.23 1928 |   -0.63 2371 |   -9.93 2507 |  Northern Colo.
2266  Andre Mills               =  -0.86      211  |   -0.30 2010 |   -0.56 2290 |   +1.17 1453 |  Maryland
2267  Darius Kane               =  -0.86      204  |   -0.67 2399 |   -0.19 1885 |  -11.17 2607 |  N.C. Central
2268  Keyshawn Mitchell         =  -0.86      261  |   -0.71 2429 |   -0.16 1846 |   -3.53 1927 |  Iona
2269  Jaylan Ouwinga            =  -0.86      311  |   -0.98 2648 |   +0.12 1504 |   -3.33 1912 |  Toledo
2270  KaiMani Murdock           =  -0.87      133  |   -1.56 3022 |   +0.69  840 |   -8.03 2335 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Yohandry Ortiz            =  -0.87      147  |   +0.16 1478 |   -1.03 2716 |  -14.65 2822 |  LSU New Orleans
2272  Tomas Valentiny           =  -0.87       90  |   -0.83 2527 |   -0.04 1690 |   +0.00 1566 |  Stony Brook
2273  Belal El Shakery          =  -0.87      125  |   +0.38 1244 |   -1.25 2885 |  -20.24 3039 |  Oakland
2274  Isaiah Kalala             =  -0.87       87  |   -1.32 2897 |   +0.45 1104 |   -8.80 2404 |  Longwood
2275  Chase DeGraffenried       =  -0.87      181  |   -0.80 2501 |   -0.07 1746 |  -11.52 2625 |  Southern Utah
2276  Jordan Stiemke            =  -0.87      309  |   -0.14 1824 |   -0.73 2459 |   -6.04 2154 |  Jacksonville St.
2277  DJ Daniel                 =  -0.88      123  |   -0.15 1829 |   -0.72 2453 |  -11.20 2608 |  Gardner-Webb
2278  Timo George               =  -0.88      202  |   -0.29 1998 |   -0.59 2324 |   -6.60 2202 |  Portland
2279  Jack Whitbourn            =  -0.88      215  |   +0.13 1513 |   -1.01 2694 |   +1.42 1436 |  Fordham
2280  David Wilson              =  -0.88      165  |   -0.61 2352 |   -0.27 1965 |   -9.65 2475 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Chamberlain Burgess       =  -0.88      177  |   -1.12 2753 |   +0.24 1358 |  -10.15 2522 |  Weber St.
2282  Trent Middleton Jr.       =  -0.88      110  |   -0.70 2421 |   -0.18 1875 |   -8.72 2394 |  Louisiana
2283  Cameron Hiatt             =  -0.88      177  |   -0.06 1719 |   -0.82 2544 |   -7.11 2249 |  Dartmouth
2284  Ian Imegwu                =  -0.89      110  |   -0.42 2151 |   -0.47 2192 |   -3.59 1931 |  Cornell
2285  Travis Torain             =  -0.89      287  |   +0.46 1164 |   -1.35 2929 |   -8.49 2371 |  FDU
2286  Jaiun Simon               =  -0.89       96  |   -0.90 2574 |   +0.01 1634 |   +0.44 1523 |  Dayton
2287  Chace Watley              =  -0.89      314  |   +0.17 1467 |   -1.06 2735 |   -7.34 2272 |  Wofford
2288  Leo Beath                 =  -0.90      237  |   -0.10 1771 |   -0.80 2518 |   -6.42 2186 |  UC San Diego
2289  Rashaad Davis             =  -0.90      260  |   +0.56 1072 |   -1.46 2995 |  -13.03 2728 |  Southern Utah
2290  Austin Goode              =  -0.90      161  |   -1.10 2739 |   +0.20 1395 |  -12.88 2717 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Trey Moss                 =  -0.90      186  |   +0.39 1230 |   -1.29 2902 |   -3.99 1972 |  La Salle
2292  Davion Cunningham         =  -0.90      119  |   +0.04 1617 |   -0.94 2644 |  -10.65 2556 |  Morehead St.
2293  Quinn Costello            =  -0.90      221  |   +0.18 1460 |   -1.08 2753 |   -0.36 1603 |  Michigan
2294  Clem Edomwonyin           =  -0.90      147  |   -0.58 2312 |   -0.32 2035 |   -6.81 2222 |  Drexel
2295  Andrew Alia               =  -0.90      235  |   +0.19 1448 |   -1.09 2765 |   -3.15 1895 |  Drake
2296  Donovan Oday              =  -0.90      306  |   +0.91  779 |   -1.81 3131 |   -5.30 2084 |  Troy
2297  Nick Coval                =  -0.90      111  |   -1.61 3049 |   +0.70  830 |   +2.55 1331 |  Davidson
2298  Kelvin Odih               =  -0.91      169  |   -0.53 2266 |   -0.37 2086 |   -0.36 1601 |  Fordham
2299  Thomas Batties II         =  -0.91      288  |   -1.67 3072 |   +0.77  771 |   -9.29 2442 |  Harvard
2300  Jack Smiley               =  -0.91      237  |   -0.27 1971 |   -0.64 2383 |   -3.36 1913 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Elijah Hayeems            =  -0.91       92  |   -1.43 2963 |   +0.53 1017 |   -8.47 2369 |  Bryant
2302  Zach Matulu               =  -0.91      241  |   +0.06 1596 |   -0.97 2666 |   -5.97 2145 |  UAlbany
2303  Casmir Chavis             =  -0.91      271  |   -1.45 2970 |   +0.54 1003 |   -0.59 1622 |  North Texas
2304  Ilja Kurucs               =  -0.91       83  |   -0.00 1659 |   -0.91 2610 |   -4.43 2014 |  Georgia Tech
2305  Logan Rodriguez           =  -0.91       80  |   -1.87 3140 |   +0.95  610 |  -12.04 2665 |  Marist
2306  Justin Payne              =  -0.92       92  |   -0.63 2364 |   -0.29 1994 |  -15.73 2863 |  Morehead St.
2307  Mac Wrecke                =  -0.92       82  |   -1.89 3152 |   +0.97  596 |  -14.27 2803 |  Green Bay
2308  Justas Stonkus            =  -0.92      257  |   +0.02 1630 |   -0.95 2649 |   -3.59 1934 |  California Baptist
2309  Augusto Cassia            =  -0.92      203  |   -1.83 3132 |   +0.91  645 |   +1.96 1391 |  UTEP
2310  Rashawn Inglemon          =  -0.92      321  |   +1.30  508 |   -2.22 3210 |   -4.28 2001 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Felipe Patino             =  -0.92      167  |   -1.08 2730 |   +0.16 1452 |  -11.72 2643 |  Stonehill
2312  Isaac Taveras             =  -0.92      309  |   -1.83 3133 |   +0.91  647 |   -6.35 2178 |  Southern Miss.
2313  AJ McPeters               =  -0.92       81  |   +0.51 1120 |   -1.43 2982 |  -17.89 2974 |  Nicholls
2314  Josh Townley-Thomas       =  -0.93      164  |   -0.43 2156 |   -0.50 2240 |   -6.46 2192 |  South Dakota
2315  Dom Aekins                =  -0.93      260  |   -0.83 2526 |   -0.10 1778 |   -4.74 2035 |  Youngstown St.
2316  Bobby Crawford Jr         =  -0.93      167  |   -0.34 2052 |   -0.59 2335 |   -6.39 2180 |  UTRGV
2317  Stephaun Walker           =  -0.93      219  |   -0.80 2504 |   -0.13 1820 |   -4.61 2025 |  Alabama A&M
2318  Farouk Muntari            =  -0.93       88  |   -1.67 3073 |   +0.74  792 |   -6.48 2197 |  Delaware St.
2319  Victor Yimga Moukouri     =  -0.93      125  |   -0.29 1993 |   -0.65 2387 |   -8.47 2370 |  Abilene Christian
2320  Kelvin Amoako             =  -0.94      201  |   -0.60 2338 |   -0.33 2045 |   -5.46 2097 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Da'Mori Lytch             =  -0.94      150  |   +0.13 1520 |   -1.06 2737 |   -6.09 2158 |  App State
2322  David Jevtic              =  -0.94      262  |   +0.42 1200 |   -1.36 2939 |   -8.92 2415 |  FDU
2323  Uchenna Amene             =  -0.94       81  |   -0.78 2481 |   -0.16 1853 |  -11.03 2592 |  Central Mich.
2324  Caden Diggs               =  -0.94      107  |   +0.27 1360 |   -1.21 2853 |  -10.85 2574 |  Troy
2325  AJ Patterson              =  -0.94      145  |   -0.44 2186 |   -0.50 2237 |   -6.64 2204 |  Air Force
2326  Aaron Womack III          =  -0.94      194  |   -0.09 1756 |   -0.86 2569 |  -15.23 2844 |  Milwaukee
2327  Xavier Shegog             =  -0.95       76  |   -1.35 2921 |   +0.41 1152 |  -17.15 2938 |  West Ga.
2328  Grant Stubblefield        =  -0.95      274  |   -0.87 2557 |   -0.08 1751 |   -9.32 2445 |  Omaha
2329  Bryan Ndjonga             =  -0.95      193  |   -0.71 2431 |   -0.23 1930 |   +0.81 1481 |  Stony Brook
2330  Jaylen Jones              =  -0.95      162  |   +0.60 1034 |   -1.55 3042 |  -14.34 2805 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Taison Chatman            =  -0.95      206  |   -0.19 1874 |   -0.76 2492 |   -1.81 1767 |  Utah
2332  Tamaje Izuagbe            =  -0.95      137  |   -0.12 1803 |   -0.83 2547 |   -3.89 1963 |  Purdue Fort Wayne
2333  Luke Flynn                =  -0.96      173  |   -0.07 1741 |   -0.88 2589 |  -12.29 2678 |  Wofford
2334  Ryan Curry                =  -0.96      324  |   -0.26 1964 |   -0.70 2428 |   -4.28 2000 |  Army West Point
2335  Cameron Love              =  -0.96      132  |   +0.14 1494 |   -1.10 2772 |   -1.87 1772 |  Kansas City
2336  O'Marion Harvey           =  -0.96      112  |   -0.15 1826 |   -0.81 2535 |  -14.62 2819 |  Monmouth
2337  Isaiah Brown              =  -0.96       90  |   +0.12 1524 |   -1.08 2759 |  -16.49 2904 |  North Florida
2338  Desmond Williams          =  -0.96       84  |   -0.57 2304 |   -0.39 2102 |   -4.54 2018 |  South Alabama
2339  Roi Behar                 =  -0.97      273  |   -1.09 2734 |   +0.13 1488 |   -8.78 2402 |  Bryant
2340  Junseok Yeo               =  -0.97      225  |   -1.69 3081 |   +0.73  806 |   +6.76  962 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  AJ Dixon                  =  -0.97       82  |   -0.58 2314 |   -0.39 2099 |   -6.85 2224 |  Utah Valley
2342  Kyler D'Augustino         =  -0.97      109  |   -1.22 2825 |   +0.25 1337 |   -4.00 1973 |  Ohio
2343  Dalen Davis               =  -0.97      151  |   -1.44 2965 |   +0.47 1082 |   -5.55 2106 |  Princeton
2344  Andrew Hilman             =  -0.97      210  |   -0.26 1965 |   -0.71 2435 |   +0.32 1541 |  San Francisco
2345  Jack Collins              =  -0.97      288  |   -1.13 2769 |   +0.16 1451 |  -11.79 2647 |  Monmouth
2346  DeShawn Gory              =  -0.97      291  |   -0.23 1939 |   -0.74 2462 |  +10.57  684 |  Oregon St.
2347  Gage Howard               =  -0.97      143  |   -0.78 2484 |   -0.19 1882 |  -13.98 2789 |  Loyola Maryland
2348  Carson Schwieger          =  -0.97      166  |   -0.66 2385 |   -0.31 2020 |   -2.20 1804 |  Tulane
2349  Robert Jennings           =  -0.97      119  |   -1.12 2758 |   +0.15 1462 |   -2.76 1859 |  Maryland
2350  Mike White                =  -0.97      148  |   +0.20 1440 |   -1.17 2822 |  -17.84 2971 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Kaidon Rayfield           =  -0.97      142  |   -1.24 2840 |   +0.27 1312 |  -11.55 2627 |  Northern Colo.
2352  Easton Reagan             =  -0.97      190  |   -1.63 3057 |   +0.65  881 |   -4.41 2010 |  UC Riverside
2353  Devin Brown               =  -0.97      112  |   -0.95 2624 |   -0.02 1661 |   -8.90 2412 |  Alabama A&M
2354  Dwayne Wimbley, Jr.       =  -0.97      293  |   -1.51 3003 |   +0.53 1012 |   -2.36 1820 |  Massachusetts
2355  Ashton Walker             =  -0.98      251  |   -0.93 2600 |   -0.05 1709 |  -12.08 2668 |  Monmouth
2356  Carey Booth               =  -0.98      321  |   +0.17 1471 |   -1.15 2813 |   -1.34 1704 |  Colorado St.
2357  Ismail Habib              =  -0.98      302  |   -0.60 2328 |   -0.39 2100 |  -13.26 2741 |  UIW
2358  LoLo Rudolph              =  -0.99      113  |   -0.39 2121 |   -0.59 2334 |  -13.94 2783 |  Montana
2359  Veniamin Abosi            =  -0.99      151  |   -1.85 3139 |   +0.87  680 |   -1.61 1736 |  UC Davis
2360  Davis Kern                =  -0.99      214  |   +0.14 1495 |   -1.13 2801 |   +0.48 1516 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Kenyon Aguino             =  -0.99       83  |   -0.72 2442 |   -0.27 1966 |  -17.22 2944 |  Montana
2362  Bennett Basich            =  -0.99      146  |   -1.17 2794 |   +0.18 1428 |   -3.83 1958 |  NIU
2363  Kase Wynott               =  -0.99      269  |   -0.11 1784 |   -0.89 2591 |   -4.42 2013 |  Idaho
2364  Ben Ndour                 =  -0.99      223  |   -2.10 3177 |   +1.10  499 |  -17.50 2955 |  Florida A&M
2365  Cristian Sanon            =  -1.00      232  |   -1.05 2701 |   +0.05 1584 |  -10.68 2560 |  N.C. Central
2366  Caleb Walker              =  -1.00      345  |   +0.16 1480 |   -1.16 2818 |   -3.72 1946 |  Air Force
2367  Jotham Nweke              =  -1.00      108  |   -0.16 1844 |   -0.84 2560 |   -0.58 1620 |  Old Dominion
2368  Babacar Sane              =  -1.00      119  |   -0.30 2015 |   -0.69 2424 |   +6.15 1017 |  St. John's (NY)
2369  Robert Cowherd            =  -1.00      166  |   +0.23 1403 |   -1.23 2866 |  -17.32 2947 |  ULM
2370  Ian Smikle                =  -1.00      116  |   +0.08 1580 |   -1.08 2754 |  -12.24 2676 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Tarris Bouie              =  -1.00      100  |   -0.77 2474 |   -0.23 1938 |   -2.01 1787 |  Alabama
2372  Abdoulaye Fall            =  -1.00      185  |   -1.79 3119 |   +0.79  746 |   -7.30 2265 |  UAlbany
2373  Dylan Faulkner            =  -1.00      260  |   +0.63 1011 |   -1.63 3073 |   +1.05 1462 |  Clemson
2374  Eli DeLaurier             =  -1.00      153  |   -0.36 2088 |   -0.64 2382 |   -3.44 1919 |  East Carolina
2375  Brandon Stores Jr.        =  -1.01      262  |   -1.16 2785 |   +0.15 1463 |  -12.22 2675 |  NJIT
2376  Lureon Walker             =  -1.01       87  |   -1.03 2688 |   +0.02 1619 |  -16.15 2888 |  Monmouth
2377  Jordan Brathwaite         =  -1.02      267  |   -0.76 2465 |   -0.26 1958 |   -8.38 2360 |  Yale
2378  Teshaun Steele            =  -1.02      311  |   -1.41 2953 |   +0.40 1166 |   -6.34 2177 |  New Haven
2379  Charles Barnes            =  -1.02      161  |   -0.26 1968 |   -0.76 2488 |   -8.27 2350 |  UNC Greensboro
2380  Jaxon Richardson          =  -1.03      156  |   -0.02 1681 |   -1.00 2692 |   -3.44 1920 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Tanner Thomas             =  -1.03      265  |   -0.50 2242 |   -0.52 2258 |   -8.73 2395 |  Hofstra
2382  Jacob Hudson              =  -1.03       76  |   -1.24 2831 |   +0.21 1386 |  -28.49 3199 |  Gardner-Webb
2383  Jayden Teat               =  -1.03      265  |   -0.42 2149 |   -0.61 2357 |  -10.71 2563 |  Le Moyne
2384  Redd Thompson Jr.         =  -1.03      337  |   -0.65 2382 |   -0.38 2091 |   -6.89 2230 |  Mount St. Mary's
2385  Jalen Haynes              =  -1.03      117  |   -0.80 2505 |   -0.23 1934 |   -2.82 1865 |  Dayton
2386  Ore Odutayo               =  -1.03      271  |   -1.00 2668 |   -0.03 1675 |   -3.69 1943 |  Iona
2387  Yakhya Diop               =  -1.03      225  |   -1.07 2720 |   +0.04 1603 |   -6.41 2182 |  Mount St. Mary's
2388  Ras Elijah Godbolt        =  -1.03      129  |   -1.29 2882 |   +0.26 1334 |  -12.47 2695 |  FDU
2389  Kade Sebastian            =  -1.04      125  |   -0.12 1797 |   -0.91 2615 |  -11.44 2617 |  American
2390  Kam Martin                =  -1.04      276  |   -0.35 2073 |   -0.69 2418 |   -7.29 2264 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  TJ.COPE                   =  -1.04      183  |   -0.96 2632 |   -0.08 1756 |   -9.39 2450 |  Tarleton St.
2392  Aiden Derkack             =  -1.04      297  |   -0.61 2348 |   -0.43 2141 |   +1.80 1406 |  Dayton
2393  Malachi Brown             =  -1.04      187  |   -0.85 2544 |   -0.19 1883 |   -7.98 2331 |  Western Caro.
2394  Yaniel Rivera             =  -1.04      210  |   -1.54 3017 |   +0.50 1053 |   -7.45 2281 |  Abilene Christian
2395  Alessio Calamita          =  -1.05      135  |   -0.80 2508 |   -0.24 1949 |   -5.33 2086 |  Indiana St.
2396  Jeremiah Quigley          =  -1.05      326  |   -0.41 2135 |   -0.64 2381 |   -3.99 1971 |  Binghamton
2397  Jackson Furman            =  -1.05      242  |   -0.33 2051 |   -0.71 2441 |  -11.88 2654 |  Southeastern La.
2398  Samuel Shoptaw            =  -1.05      153  |   -0.45 2187 |   -0.60 2353 |   -1.79 1765 |  South Alabama
2399  Braden Housley            =  -1.05      204  |   -0.12 1794 |   -0.93 2637 |   -2.10 1794 |  Utah Valley
2400  Ethan Greenberg           =  -1.06      178  |   +0.47 1152 |   -1.52 3030 |   -5.74 2127 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Caden Harris              =  -1.06      156  |   -0.34 2058 |   -0.72 2443 |  -16.44 2900 |  North Ala.
2402  Antoine Almuttar          =  -1.06      215  |   -0.27 1979 |   -0.78 2508 |  -11.33 2611 |  Northwestern St.
2403  Elijah Kelly              =  -1.06      177  |   -1.35 2919 |   +0.29 1289 |   -4.92 2050 |  Longwood
2404  Bukky Oboye               =  -1.06      152  |   +0.56 1074 |   -1.62 3066 |   +2.63 1325 |  Auburn
2405  Gregory Lawson            =  -1.06       81  |   -1.25 2843 |   +0.19 1412 |   -8.60 2388 |  Eastern Mich.
2406  Shia Francis              =  -1.06       79  |   +0.11 1544 |   -1.17 2821 |  -30.16 3214 |  Eastern Ill.
2407  Thomas Zorbas             =  -1.06       99  |   -0.33 2041 |   -0.74 2463 |  -12.40 2686 |  Oral Roberts
2408  Tyler Mrus                =  -1.06      269  |   -0.13 1812 |   -0.93 2631 |   -6.99 2238 |  The Citadel
2409  Gavin Edwards             =  -1.06       76  |   -0.33 2045 |   -0.74 2465 |  -24.85 3149 |  Wagner
2410  Abdou Khadre Kébé         =  -1.06      335  |   -0.86 2551 |   -0.20 1896 |   -7.17 2257 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Narit Chotikavanic        =  -1.07      223  |   -0.24 1947 |   -0.82 2542 |   -0.29 1594 |  SFA
2412  Kellen Hampton            =  -1.07       81  |   -0.51 2246 |   -0.56 2291 |   -7.32 2270 |  Hawaii
2413  Daylon Dickerson          =  -1.07      175  |   -0.42 2147 |   -0.65 2392 |  -10.14 2520 |  West Florida
2414  Hunter Te Ratana          =  -1.07      156  |   -1.12 2757 |   +0.05 1590 |  -16.89 2926 |  Mercyhurst
2415  DeVontes Cobbs            =  -1.07       80  |   -0.18 1866 |   -0.89 2595 |   -7.43 2279 |  Alabama A&M
2416  Courtney Wallace          =  -1.07      238  |   -0.85 2540 |   -0.23 1921 |   -6.95 2235 |  Yale
2417  Makai Kvamme              =  -1.07      293  |   +0.01 1650 |   -1.08 2758 |   -8.61 2390 |  Western Ill.
2418  Malik Johnson             =  -1.07       86  |   -0.14 1821 |   -0.93 2632 |  -15.64 2860 |  Idaho St.
2419  Leo Ricketts              =  -1.08      220  |   -0.55 2284 |   -0.53 2263 |  -14.31 2804 |  Loyola Maryland
2420  Bryson Cokley             =  -1.08      219  |   +0.03 1626 |   -1.11 2779 |   -7.49 2286 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Manasseh Stackhouse       =  -1.08      208  |   -0.49 2234 |   -0.59 2330 |   -3.21 1903 |  IU Indy
2422  Kingston McKoy            =  -1.08      210  |   -0.89 2568 |   -0.19 1884 |   -6.28 2175 |  Colgate
2423  Dusan Eric                =  -1.08       82  |   -1.12 2759 |   +0.04 1597 |  -12.01 2664 |  Manhattan
2424  Hunter Adam               =  -1.08      317  |   -0.46 2196 |   -0.62 2367 |   -5.42 2096 |  Portland
2425  Sam Donald                =  -1.08      328  |   +0.42 1206 |   -1.50 3023 |   -8.84 2408 |  Bellarmine
2426  Tyler Thompson            =  -1.08      216  |   -1.05 2702 |   -0.03 1686 |  -12.46 2693 |  Montana
2427  Mooda Gittens             =  -1.08      132  |   -0.39 2117 |   -0.70 2425 |   -9.09 2429 |  Sacred Heart
2428  Deion Ware                =  -1.09       87  |   -0.16 1846 |   -0.93 2629 |  -17.50 2956 |  Louisiana
2429  Amari Jedkins             =  -1.09       83  |   -0.54 2272 |   -0.55 2286 |  -17.38 2952 |  Montana
2430  Eddrin Bronson            =  -1.09      198  |   -0.75 2463 |   -0.34 2051 |   -5.84 2136 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  JT Rock                   =  -1.10       82  |   -0.60 2335 |   -0.50 2233 |  -12.36 2682 |  Kansas St.
2432  SIMMMARTEN.SAADI          =  -1.10       93  |   +0.08 1568 |   -1.18 2834 |  -17.82 2970 |  Central Ark.
2433  Tucker Anderson           =  -1.10      113  |   -0.76 2466 |   -0.34 2054 |  -13.94 2784 |  Central Ark.
2434  T'Johnn Brown             =  -1.10       95  |   -0.51 2245 |   -0.59 2329 |  -11.02 2591 |  UTRGV
2435  Trey Patterson            =  -1.10      183  |   -0.69 2415 |   -0.41 2119 |   -9.81 2494 |  Saint Peter's
2436  David Simonovic           =  -1.10      202  |   -0.05 1705 |   -1.05 2731 |   -6.22 2172 |  Drexel
2437  Davee Flowers             =  -1.10      145  |   -0.07 1737 |   -1.03 2718 |  -13.46 2754 |  Western Ill.
2438  Aidan Braccia             =  -1.11       95  |   -0.48 2219 |   -0.63 2370 |   -4.39 2006 |  San Francisco
2439  Jordan Cain               =  -1.11       95  |   -1.46 2977 |   +0.35 1216 |  -11.10 2600 |  Western Ill.
2440  Mohamed Diakite           =  -1.11      289  |   +0.13 1510 |   -1.24 2879 |  -10.28 2535 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  TRE.BLASSINGAME           =  -1.11      186  |   -0.74 2452 |   -0.37 2087 |   -9.69 2478 |  William & Mary
2442  Ashton Williamson         =  -1.11      117  |   -0.56 2298 |   -0.56 2288 |  -10.07 2515 |  Purdue Fort Wayne
2443  Jamari Piercy             =  -1.11      200  |   -1.72 3087 |   +0.61  928 |  -14.37 2806 |  Coppin St.
2444  Kevin de Kovachich        =  -1.11       82  |   -1.11 2743 |   -0.01 1646 |   -8.76 2398 |  Middle Tenn.
2445  Jeremiah Evans            =  -1.11       88  |   -1.29 2880 |   +0.18 1431 |  -16.13 2887 |  Louisiana
2446  Melvin Bell Jr.           =  -1.12      317  |   +0.39 1235 |   -1.50 3024 |   -7.64 2302 |  North Dakota St.
2447  MJ Russell                =  -1.12      189  |   -0.38 2113 |   -0.73 2460 |   -2.57 1841 |  SFA
2448  Evan Morton               =  -1.12      210  |   -0.41 2139 |   -0.70 2432 |  -10.84 2570 |  UMBC
2449  All Wright                =  -1.12      313  |   -0.43 2168 |   -0.68 2416 |   -0.16 1582 |  LMU (CA)
2450  Makhi Myles               =  -1.12      126  |   +1.05  660 |   -2.16 3202 |  -22.76 3111 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Samuele Miccoli           =  -1.12      307  |   -0.61 2341 |   -0.51 2248 |   -5.60 2114 |  Niagara
2452  Josh Scott                =  -1.12      182  |   -0.79 2487 |   -0.33 2046 |  -11.85 2651 |  Lipscomb
2453  Yuto Yamanouchi-Williams  =  -1.12      131  |   -1.14 2774 |   +0.02 1618 |  -12.81 2713 |  Southern Ind.
2454  Chris Komin               =  -1.12      274  |   +0.79  869 |   -1.91 3157 |   -9.58 2466 |  Northern Ariz.
2455  Alexander Lesburt Jr.     =  -1.12      349  |   -0.65 2378 |   -0.47 2203 |   -4.42 2012 |  Merrimack
2456  Cam McDaniels             =  -1.12      186  |   -0.01 1668 |   -1.11 2782 |   +2.56 1329 |  UTEP
2457  JR Jacobs                 =  -1.12      273  |   -0.31 2027 |   -0.81 2532 |   -8.91 2413 |  FDU
2458  Jaevian Alston            =  -1.12      104  |   -0.29 1995 |   -0.83 2557 |  -12.63 2704 |  Coastal Carolina
2459  Ralfs Rudusans            =  -1.12      107  |   -1.05 2706 |   -0.07 1743 |   -8.59 2386 |  Lehigh
2460  ND Okafor                 =  -1.12      141  |   -1.25 2845 |   +0.13 1486 |   +1.11 1455 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Tim Walker                =  -1.13      210  |   -1.48 2987 |   +0.35 1211 |   -7.65 2303 |  New Haven
2462  Cameron Brown             =  -1.13      105  |   -0.32 2040 |   -0.80 2524 |  -13.39 2751 |  Little Rock
2463  Kaiden Myers              =  -1.13       89  |   -0.38 2103 |   -0.75 2479 |   -6.39 2181 |  Rice
2464  Jose Roberto Tanchyn      =  -1.13      185  |   -1.31 2890 |   +0.18 1430 |   -1.73 1755 |  San Diego
2465  Collin Kuhl               =  -1.13      194  |   +0.73  915 |   -1.86 3142 |  -21.76 3085 |  Stetson
2466  Trey Pettigrew            =  -1.13      108  |   -1.11 2751 |   -0.02 1662 |  -12.59 2702 |  Morgan St.
2467  Shadrak Lasu              =  -1.14      147  |   -1.20 2813 |   +0.06 1573 |  -11.45 2618 |  Eastern Ky.
2468  Taj Glover                =  -1.14       81  |   -0.49 2235 |   -0.65 2388 |  -15.77 2864 |  Sacramento St.
2469  Lance Carr                =  -1.14      225  |   -1.42 2954 |   +0.28 1308 |  -17.35 2951 |  ULM
2470  Mathok Majok              =  -1.14      127  |   -0.42 2150 |   -0.72 2450 |   -9.24 2438 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Jacob Hogarth             =  -1.14      135  |   -0.53 2262 |   -0.61 2358 |   -4.88 2043 |  James Madison
2472  Xander Alarie             =  -1.14      155  |   -1.37 2932 |   +0.23 1367 |   -7.09 2248 |  Bradley
2473  Tyler Weaver              =  -1.14       99  |   -0.37 2099 |   -0.77 2499 |   -6.71 2209 |  Utah Valley
2474  JJ Gray                   =  -1.15      189  |   +0.31 1325 |   -1.45 2990 |  -11.38 2614 |  Long Beach St.
2475  Sean Stewart              =  -1.15       83  |   -0.34 2064 |   -0.80 2521 |   -2.90 1872 |  Oregon
2476  Franck Emmou              =  -1.15      213  |   -0.48 2218 |   -0.67 2405 |   -3.89 1962 |  Tarleton St.
2477  Nasir Mann                =  -1.15      415  |   +1.19  566 |   -2.34 3226 |   -7.91 2323 |  Queens (NC)
2478  Johann Pautsch            =  -1.15      134  |   -0.41 2143 |   -0.74 2464 |  -12.84 2714 |  Southern Ind.
2479  Thomas Ndong              =  -1.15       95  |   -0.43 2157 |   -0.73 2455 |   -0.35 1600 |  Saint Mary's (CA)
2480  Vince Dawson III          =  -1.15      237  |   +0.09 1564 |   -1.24 2881 |  -10.27 2531 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Kilian Brockhoff          =  -1.16      119  |   -0.78 2482 |   -0.38 2093 |   -7.40 2277 |  Eastern Mich.
2482  Cal Furnish               =  -1.16      214  |   -0.20 1897 |   -0.96 2662 |   -8.13 2343 |  Oral Roberts
2483  Bastien Rieber            =  -1.16      317  |   -0.15 1825 |   -1.01 2698 |   -6.42 2185 |  Niagara
2484  Phoenix Gill              =  -1.16      180  |   -1.39 2943 |   +0.23 1364 |   -6.67 2205 |  Northwestern
2485  Daeshun Ruffin            =  -1.17      159  |   -1.84 3135 |   +0.68  854 |  -25.00 3150 |  Jackson St.
2486  U-Mier Graham             =  -1.17      284  |   -0.74 2451 |   -0.43 2143 |   -7.32 2269 |  UAlbany
2487  Junior Sileu              =  -1.17       97  |   -1.05 2700 |   -0.12 1800 |  -18.94 3011 |  Nicholls
2488  Isaac Johnson             =  -1.17      144  |   -0.95 2614 |   -0.22 1917 |   -7.18 2258 |  Manhattan
2489  Caleb Zhu                 =  -1.17      132  |   -1.15 2780 |   -0.02 1668 |   -8.91 2414 |  Elon
2490  Amare Hereford            =  -1.17      296  |   +0.34 1280 |   -1.51 3026 |  -14.53 2814 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Austin Ball               =  -1.17      153  |   -0.76 2469 |   -0.41 2121 |  -13.89 2778 |  Eastern Ky.
2492  Jayden Wright             =  -1.17      211  |   -0.04 1696 |   -1.13 2800 |  -19.30 3015 |  Eastern Ill.
2493  Darnez Slater             =  -1.17      114  |   -1.46 2976 |   +0.29 1301 |  -10.86 2575 |  Montana St.
2494  Ahmad Henderson II        =  -1.17      156  |   -1.49 2993 |   +0.32 1257 |   -0.77 1642 |  UIC
2495  Kai McGrew                =  -1.18       80  |   -0.77 2477 |   -0.41 2117 |  -14.05 2791 |  Ball St.
2496  Vinny Sigona              =  -1.18      184  |   -0.62 2353 |   -0.56 2299 |  -12.78 2709 |  Canisius
2497  Kevin Kearney             =  -1.18      133  |   -0.35 2066 |   -0.83 2554 |  -12.90 2718 |  Manhattan
2498  Jaquan Johnson            =  -1.18      169  |   -0.30 2004 |   -0.88 2590 |   +3.13 1296 |  Iowa St.
2499  RJ Taylor                 =  -1.19      251  |   -0.07 1735 |   -1.12 2789 |  -18.23 2985 |  Oakland
2500  Cole Kirouac              =  -1.19      123  |   -1.46 2978 |   +0.27 1314 |   -0.65 1625 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Colby Garland             =  -1.19      276  |   -0.74 2456 |   -0.45 2160 |   -0.85 1646 |  Georgia Tech
2502  Nedas Cholevinskas        =  -1.19       90  |   -0.47 2211 |   -0.72 2448 |  -12.19 2673 |  Quinnipiac
2503  Seth Joba                 =  -1.19      195  |   +0.13 1509 |   -1.33 2919 |   -5.94 2142 |  Idaho
2504  Cooper Kesler             =  -1.19      324  |   -0.46 2195 |   -0.74 2466 |   -5.56 2107 |  Lafayette
2505  Filip Radaković           =  -1.20       85  |   -1.04 2696 |   -0.16 1845 |   -2.78 1863 |  Lamar University
2506  Isaiah Alexander          =  -1.20      195  |   -0.71 2427 |   -0.50 2232 |   -8.80 2405 |  West Florida
2507  Donovan Hunter            =  -1.20      155  |   -0.42 2145 |   -0.79 2511 |  -14.23 2801 |  Southern Ind.
2508  Drew Haffner              =  -1.20      120  |   -0.25 1959 |   -0.95 2656 |   -9.73 2482 |  Abilene Christian
2509  Ozgur Cengiz              =  -1.20      111  |   -0.58 2310 |   -0.63 2368 |   -5.39 2093 |  Stony Brook
2510  Dre Kindell               =  -1.20      278  |   +0.23 1399 |   -1.43 2983 |   -2.86 1868 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Eric Mejia                =  -1.21      111  |   -0.85 2543 |   -0.36 2068 |  -10.05 2513 |  Fairfield
2512  Melian Martinez           =  -1.21       89  |   -0.67 2394 |   -0.54 2273 |  -21.49 3073 |  Bethune-Cookman
2513  Jeremiah Hammond          =  -1.21      169  |   +0.14 1506 |   -1.34 2926 |  -11.63 2635 |  Northern Colo.
2514  Jalyke Gaines-Wyatt       =  -1.21      398  |   -0.14 1815 |   -1.07 2744 |   -6.93 2232 |  Southern Miss.
2515  Clayton Mpiana            =  -1.21      144  |   -0.67 2397 |   -0.54 2275 |  -16.09 2880 |  Montana
2516  Max Iversen               =  -1.21      360  |   +1.40  447 |   -2.61 3240 |   -7.32 2271 |  North Dakota St.
2517  Isaiah Campbell-Finch     =  -1.21      119  |   -0.26 1963 |   -0.96 2661 |   -7.67 2305 |  Samford
2518  Kaleb Siler               =  -1.22      173  |   -1.30 2888 |   +0.09 1537 |   -6.02 2153 |  Middle Tenn.
2519  Isaiah Buckley            =  -1.22      106  |   -1.04 2698 |   -0.17 1866 |  -15.90 2871 |  N.C. Central
2520  Shamiere Green            =  -1.22      235  |   -1.27 2868 |   +0.06 1578 |   -8.35 2356 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Raphel Laurent            =  -1.22      224  |   -0.44 2177 |   -0.78 2506 |   -7.46 2282 |  Central Conn. St.
2522  Kjay Bradley              =  -1.22      263  |   -0.72 2441 |   -0.50 2235 |   -0.91 1652 |  CSU Bakersfield
2523  Ben Tweedy                =  -1.22      197  |   -0.80 2500 |   -0.42 2135 |   -8.36 2357 |  Manhattan
2524  Jacob Huggins             =  -1.22      169  |   -0.30 2013 |   -0.92 2617 |   -5.53 2102 |  Princeton
2525  Quincy Allen              =  -1.23      236  |   -0.05 1706 |   -1.18 2826 |  -12.91 2720 |  Southeastern La.
2526  DJ Dudley                 =  -1.23      221  |   -1.52 3010 |   +0.29 1285 |  -11.06 2594 |  New Mexico St.
2527  Jayden Hastings           =  -1.23       79  |   -0.80 2496 |   -0.43 2147 |   -3.09 1893 |  Cincinnati
2528  Yoda Oke                  =  -1.23      189  |   +0.58 1059 |   -1.81 3130 |   -9.77 2488 |  Sam Houston
2529  Demari Williams           =  -1.23       97  |   -0.38 2106 |   -0.85 2566 |  -11.60 2632 |  UTSA
2530  Ladji Dembele             =  -1.23      165  |   +0.25 1382 |   -1.48 3012 |   -9.75 2483 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Kellen Robinson           =  -1.23      104  |   -0.91 2591 |   -0.32 2034 |  -12.67 2706 |  Lindenwood
2532  Dylan Rowe                =  -1.24      133  |   +0.01 1644 |   -1.25 2888 |   -9.62 2473 |  Missouri St.
2533  Max Green                 =  -1.24      227  |   -0.97 2639 |   -0.27 1969 |   -2.34 1818 |  Col. of Charleston
2534  Dylan Godfrey             =  -1.25      243  |   -0.23 1936 |   -1.01 2697 |   -5.20 2078 |  Binghamton
2535  Langston Hackworth        =  -1.25       94  |   -0.68 2407 |   -0.57 2302 |  -16.54 2908 |  Presbyterian
2536  Jace Posey                =  -1.25      242  |   +0.40 1222 |   -1.65 3080 |   -6.86 2227 |  UTRGV
2537  Jean Paul Ndong           =  -1.25      109  |   -0.88 2566 |   -0.37 2085 |  -15.04 2835 |  UMBC
2538  Nehemiah Turner           =  -1.26      125  |   -0.87 2560 |   -0.38 2097 |  -14.82 2826 |  Jacksonville
2539  Karmani Gregory           =  -1.26      271  |   -1.17 2798 |   -0.09 1763 |   -3.25 1905 |  Indiana St.
2540  Dionjahe Thomas           =  -1.26      109  |   -0.91 2586 |   -0.35 2062 |  -15.39 2851 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Andre Wright Jr.          =  -1.26      320  |   +0.09 1560 |   -1.35 2935 |   -5.52 2100 |  Campbell
2542  Gio Sanford               =  -1.26      178  |   -1.24 2834 |   -0.02 1669 |  -13.53 2762 |  Southeastern La.
2543  Julian Greer              =  -1.27       77  |   -0.51 2250 |   -0.76 2483 |  -32.75 3231 |  Southern U.
2544  Daivion Traylor           =  -1.27      186  |   -0.35 2074 |   -0.92 2618 |  -11.60 2630 |  Western Ill.
2545  Josh Pickett              =  -1.27      244  |   -1.65 3066 |   +0.37 1189 |  -13.09 2731 |  LIU
2546  Zoumana Traore            =  -1.27      253  |   -2.74 3240 |   +1.46  288 |   -7.87 2319 |  New Haven
2547  Rokas Zilys               =  -1.28      184  |   -0.04 1695 |   -1.24 2877 |   -5.13 2072 |  VMI
2548  Jerry Guerrero            =  -1.28      126  |   +0.44 1182 |   -1.72 3107 |  -15.12 2842 |  Canisius
2549  Peter Da Cruz             =  -1.28      147  |   -1.13 2765 |   -0.15 1840 |  -16.83 2923 |  Hampton
2550  Naas Cunningham           =  -1.28      253  |   -0.46 2198 |   -0.82 2540 |   -7.72 2308 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  EJ Mosley                 =  -1.28      246  |   -0.20 1900 |   -1.08 2752 |   -5.10 2067 |  Purdue Fort Wayne
2552  Jordyn Buchanan           =  -1.28      172  |   -1.06 2712 |   -0.22 1915 |   -3.95 1968 |  East Carolina
2553  Alijah Curry              =  -1.28       78  |   -2.42 3221 |   +1.14  484 |  -16.84 2924 |  Jacksonville St.
2554  Harrison Pickett          =  -1.28      121  |   -1.69 3080 |   +0.41 1154 |  -34.99 3238 |  Ark.-Pine Bluff
2555  Alex Cotton               =  -1.28      261  |   -1.55 3021 |   +0.27 1321 |   -4.54 2016 |  Howard
2556  Jalik Dunkley             =  -1.29      237  |   -0.83 2529 |   -0.45 2176 |  -13.48 2756 |  Robert Morris
2557  Cam Lowe                  =  -1.29      275  |   +1.51  396 |   -2.80 3250 |   -9.28 2441 |  Wofford
2558  Lucas Scroggins           =  -1.29      141  |   -0.54 2276 |   -0.75 2475 |   -2.57 1843 |  UIC
2559  Andre Ngomabie            =  -1.29      116  |   -0.84 2532 |   -0.45 2173 |   -9.29 2443 |  South Carolina St.
2560  Spencer Elliott           =  -1.29      111  |   -0.88 2563 |   -0.41 2124 |   -3.62 1936 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Hunter Vaughn             =  -1.29      173  |   -1.24 2837 |   -0.05 1701 |   -8.76 2399 |  Western Ill.
2562  Chris Walker              =  -1.29      244  |   -1.53 3014 |   +0.24 1349 |  -15.88 2869 |  Norfolk St.
2563  Jaxon Olvera              =  -1.29      283  |   -0.25 1953 |   -1.04 2726 |   -6.08 2155 |  Portland
2564  Delyle Williams           =  -1.29      163  |   -0.41 2140 |   -0.88 2584 |  -19.11 3013 |  Jackson St.
2565  Sentinel Moore            =  -1.29      178  |   -0.66 2388 |   -0.63 2375 |   -7.93 2325 |  Campbell
2566  DeAndre Lewis             =  -1.30      151  |   -0.39 2122 |   -0.90 2605 |   -7.86 2316 |  Purdue Fort Wayne
2567  Noah Collier              =  -1.30      246  |   -0.06 1726 |   -1.23 2870 |   -3.55 1930 |  La Salle
2568  Thiago Sucatzky           =  -1.30      191  |   +0.01 1645 |   -1.31 2910 |  -22.04 3090 |  Stetson
2569  Aidan Losiewicz           =  -1.30      132  |   -0.16 1837 |   -1.14 2802 |  -10.25 2528 |  New Haven
2570  Robert Davis Jr.          =  -1.30      221  |   +0.09 1562 |   -1.40 2967 |   -9.82 2496 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Casey Jones               =  -1.30      123  |   -0.98 2649 |   -0.32 2038 |  -10.27 2530 |  Washington St.
2572  Kam Sanders               =  -1.30      346  |   +0.59 1042 |   -1.90 3156 |   -4.54 2017 |  Air Force
2573  Jordan Gabriel            =  -1.31      207  |   -0.99 2661 |   -0.31 2017 |   -5.02 2059 |  Marist
2574  Lohan Stephane Djiya      =  -1.31      137  |   -1.32 2899 |   +0.02 1623 |  -17.44 2954 |  Chicago St.
2575  Max Langenfeld            =  -1.31      264  |   -0.06 1723 |   -1.25 2882 |   -3.31 1910 |  Evansville
2576  RChaun King               =  -1.31      140  |   -1.09 2732 |   -0.22 1914 |  -25.20 3152 |  Southern U.
2577  Camaren Sparrow           =  -1.31      288  |   -1.58 3033 |   +0.27 1322 |  -14.59 2817 |  Coppin St.
2578  Will Mortimore            =  -1.31      127  |   +0.08 1581 |   -1.39 2957 |   -7.55 2293 |  Col. of Charleston
2579  Tarik Fadel Mula          =  -1.31       75  |   -1.08 2728 |   -0.23 1927 |  -10.12 2519 |  IU Indy
2580  Brady Shoulders           =  -1.31      311  |   -0.11 1785 |   -1.20 2850 |  -10.48 2547 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Zion Wilburn              =  -1.31      107  |   -0.34 2065 |   -0.97 2667 |   -3.74 1950 |  Georgia St.
2582  Hayden Wood               =  -1.31      204  |   +0.13 1511 |   -1.44 2986 |  -12.39 2684 |  Jacksonville
2583  Fidel Rotta               =  -1.31      216  |   -0.21 1911 |   -1.11 2777 |   -8.86 2410 |  Niagara
2584  Evan Haywood              =  -1.31      271  |   +0.31 1322 |   -1.62 3069 |   -1.36 1707 |  Pepperdine
2585  William Kassi             =  -1.31      138  |   -0.00 1656 |   -1.31 2911 |  -22.06 3091 |  Oakland
2586  Stephen Osei              =  -1.32       98  |   -0.64 2370 |   -0.68 2407 |  -20.43 3046 |  Monmouth
2587  Cameron Wallace           =  -1.32      262  |   -0.00 1658 |   -1.32 2915 |   -7.90 2322 |  Southern Miss.
2588  Rich Brisco               =  -1.32      290  |   -1.01 2670 |   -0.32 2025 |  -16.12 2884 |  Rider
2589  Ayuba Bryant Jr.          =  -1.33      199  |   -1.13 2767 |   -0.20 1890 |  -11.09 2597 |  North Florida
2590  Kyle Marshall             =  -1.33      119  |   -0.84 2534 |   -0.49 2218 |  -17.40 2953 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Kenyon Goodin             =  -1.33      293  |   -1.03 2691 |   -0.30 2007 |   -9.55 2464 |  Bellarmine
2592  Seifeldin Hendawy         =  -1.34      259  |   -0.32 2030 |   -1.02 2706 |   -8.95 2417 |  Winthrop
2593  Richie Rosa               =  -1.34      149  |   -1.36 2925 |   +0.02 1628 |  -18.49 2996 |  Rider
2594  Ryan Tolliver             =  -1.34      136  |   -0.75 2464 |   -0.59 2326 |  -14.44 2809 |  Northern Ky.
2595  Benjamin Thornbrue        =  -1.35      192  |   -1.02 2681 |   -0.32 2037 |   -8.78 2401 |  Bradley
2596  Josh Akpovwa              =  -1.35      107  |   -1.18 2800 |   -0.17 1863 |  -27.01 3185 |  Texas Southern
2597  Tyler McKinley            =  -1.35      117  |   -1.06 2709 |   -0.29 1997 |   -2.66 1850 |  Charlotte
2598  Will Fowler               =  -1.35      148  |   -1.51 3007 |   +0.16 1455 |  -13.23 2738 |  Canisius
2599  David Castillo            =  -1.35      253  |   -0.45 2188 |   -0.91 2607 |   +0.95 1470 |  Santa Clara
2600  Bobby Montgomery Jr.      =  -1.36      212  |   -1.81 3126 |   +0.46 1095 |   -7.16 2255 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Brandon Arnold            =  -1.36      118  |   -1.35 2912 |   -0.01 1651 |   -9.84 2498 |  Marist
2602  Brandon Hardy             =  -1.36      253  |   -0.26 1970 |   -1.10 2770 |   -7.61 2299 |  Grambling
2603  Isaac Ondekane            =  -1.36      183  |   +0.11 1541 |   -1.47 3006 |  -14.22 2799 |  Omaha
2604  Dennis Evans              =  -1.37      119  |   -0.82 2520 |   -0.54 2281 |   +4.28 1185 |  Oregon St.
2605  Wilguens Junior Exacte    =  -1.37      301  |   -0.84 2535 |   -0.53 2261 |   -8.53 2378 |  Mount St. Mary's
2606  Gustav Knudsen            =  -1.37      306  |   -1.68 3074 |   +0.31 1266 |   -0.52 1617 |  San Francisco
2607  Bryce Eaton               =  -1.38      257  |   -1.94 3157 |   +0.57  972 |   -8.52 2376 |  Saint Peter's
2608  Mateo Esmeraldo           =  -1.38      329  |   -0.19 1880 |   -1.18 2831 |  -10.81 2567 |  Lipscomb
2609  Mekhi Connor              =  -1.38      203  |   -1.57 3030 |   +0.19 1404 |  -15.99 2877 |  UIW
2610  Jonny Jordan Jr.          =  -1.38      244  |   -0.94 2606 |   -0.44 2152 |  -11.96 2659 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Trey Beamer               =  -1.38      267  |   -0.91 2587 |   -0.47 2197 |   -1.63 1739 |  FIU
2612  Corey Caulker             =  -1.38      217  |   -0.70 2422 |   -0.68 2413 |   -3.11 1894 |  FIU
2613  Carson Vis                =  -1.38      285  |   -0.32 2034 |   -1.06 2738 |   -9.15 2431 |  UNI
2614  Duor Duor                 =  -1.38      139  |   -1.20 2814 |   -0.19 1877 |  -13.49 2760 |  N.C. Central
2615  Joao Panzo                =  -1.38       95  |   -1.62 3054 |   +0.24 1357 |  -10.10 2517 |  VMI
2616  Joshua Ingram             =  -1.38      244  |   -0.55 2290 |   -0.83 2555 |   -4.03 1980 |  Lehigh
2617  SAM.SIMMONS               =  -1.39      104  |   -0.19 1877 |   -1.20 2846 |   -9.15 2432 |  Richmond
2618  Trevion LaBeaux           =  -1.39      144  |   -0.21 1920 |   -1.17 2825 |   -8.70 2393 |  Western Ky.
2619  Dylan Sanders             =  -1.39      192  |   -0.08 1751 |   -1.31 2909 |  -16.12 2886 |  Southern Utah
2620  Marcos Gonzales           =  -1.39       87  |   -0.02 1671 |   -1.38 2950 |  -16.69 2916 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Ylan Esso Essis           =  -1.39      224  |   -0.77 2471 |   -0.63 2372 |   -3.43 1918 |  UC Davis
2622  Sebastian Robinson        =  -1.40      147  |   +0.70  941 |   -2.09 3188 |  -11.60 2631 |  A&M-Corpus Christi
2623  Alex Bruskotter           =  -1.40      148  |   -1.38 2936 |   -0.01 1656 |  -15.10 2841 |  Cleveland St.
2624  Vasean Allette            =  -1.40      230  |   -0.90 2573 |   -0.50 2241 |  -14.08 2792 |  LIU
2625  Jermaurhiyun Anderson     =  -1.40      103  |   -1.50 2998 |   +0.10 1525 |  -13.67 2771 |  UNC Asheville
2626  Mekhi Fitts               =  -1.40      222  |   -1.55 3019 |   +0.15 1468 |  -10.46 2544 |  Grambling
2627  Jordan Briggs             =  -1.40      185  |   -1.07 2725 |   -0.33 2043 |  -16.70 2917 |  Detroit Mercy
2628  Cole Scherer              =  -1.40      215  |   -1.77 3108 |   +0.36 1203 |  -16.15 2889 |  Eastern Wash.
2629  Noah Amenhauser           =  -1.41      215  |   +0.32 1312 |   -1.72 3110 |  -10.66 2558 |  Long Beach St.
2630  Reece Robinson            =  -1.41      165  |   -0.27 1975 |   -1.14 2805 |   -5.65 2118 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Jaylen Curry              =  -1.41      252  |   -0.93 2604 |   -0.48 2209 |   +3.00 1307 |  Virginia Tech
2632  Treysen Eaglestaff        =  -1.41      200  |   -0.07 1729 |   -1.35 2932 |   -9.46 2458 |  UC San Diego
2633  Etienne Strothers         =  -1.42      212  |   -1.35 2917 |   -0.06 1733 |  -14.89 2828 |  Hampton
2634  Isaiah Vick               =  -1.42      216  |   -1.71 3085 |   +0.29 1284 |  -11.66 2638 |  Northwestern St.
2635  Marcus Wilson             =  -1.42      198  |   -0.90 2581 |   -0.51 2251 |  -12.54 2699 |  Sacramento St.
2636  Jamese Jordan             =  -1.42      144  |   -1.01 2674 |   -0.41 2125 |  -18.01 2976 |  Norfolk St.
2637  Jordan Blair              =  -1.42       90  |   -1.23 2826 |   -0.20 1889 |  -14.71 2823 |  Missouri St.
2638  Anastasios Rozakeas       =  -1.43      140  |   -1.81 3125 |   +0.39 1174 |  -11.75 2644 |  Mount St. Mary's
2639  Parby Kabamba             =  -1.43       98  |   -0.59 2325 |   -0.83 2556 |  -11.51 2624 |  Radford
2640  Riley Parker              =  -1.43      281  |   -0.62 2361 |   -0.81 2530 |   -6.80 2220 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Miles Klapper             =  -1.44      263  |   -0.06 1722 |   -1.38 2949 |   -5.88 2140 |  Idaho
2642  Mason Blackwood           =  -1.44      134  |   -0.55 2294 |   -0.89 2593 |   -4.72 2032 |  St. Bonaventure
2643  Noah Shelby               =  -1.44      254  |   +0.11 1543 |   -1.55 3040 |   -4.90 2045 |  UT Arlington
2644  Luke Hunger               =  -1.44      181  |   +0.04 1609 |   -1.49 3015 |   +1.97 1389 |  Boston College
2645  Macarhy Morris            =  -1.44      298  |   -0.52 2254 |   -0.92 2621 |  -12.46 2692 |  Idaho St.
2646  Iverson King              =  -1.45      145  |   -0.09 1767 |   -1.35 2933 |  -13.02 2726 |  Presbyterian
2647  N'famara Dabo             =  -1.45      301  |   -0.98 2653 |   -0.47 2189 |   -4.38 2005 |  Brown
2648  Connor Sevilla            =  -1.45      187  |   -0.88 2562 |   -0.57 2311 |   -1.27 1695 |  UC Davis
2649  Always Wright             =  -1.45      135  |   -0.02 1674 |   -1.43 2984 |  -11.92 2656 |  UTRGV
2650  Ryan Abelman              =  -1.45      258  |   +0.85  824 |   -2.30 3219 |  -10.53 2551 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Daniel Thomas             =  -1.45      285  |   -0.59 2322 |   -0.86 2575 |   -9.39 2449 |  UNC Asheville
2652  Alex Doyle                =  -1.45      138  |   -0.48 2222 |   -0.98 2674 |  -22.63 3105 |  Stetson
2653  Gus Etchison              =  -1.46      252  |   +0.46 1163 |   -1.91 3162 |   -5.35 2089 |  IU Indy
2654  Joven Dulay               =  -1.46      127  |   +0.35 1268 |   -1.81 3128 |  -14.25 2802 |  Idaho St.
2655  Jeremy Nyakundi           =  -1.46       85  |   -0.84 2538 |   -0.62 2361 |  -35.59 3240 |  Ark.-Pine Bluff
2656  Trey Brown                =  -1.46      205  |   -1.89 3148 |   +0.43 1130 |  -13.86 2776 |  N.C. Central
2657  Daniil Glazkov            =  -1.46      113  |   -1.43 2957 |   -0.04 1689 |  -13.95 2785 |  Vermont
2658  Andrija Radojevic         =  -1.46      105  |   -0.23 1938 |   -1.23 2868 |  -12.13 2671 |  North Dakota
2659  Garrett Shoemaker         =  -1.47      246  |   +0.81  853 |   -2.28 3215 |  -13.02 2727 |  Southeastern La.
2660  Jaylen Peterson           =  -1.47      294  |   -0.41 2142 |   -1.06 2733 |  -11.68 2641 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Travelle Bryson           =  -1.47      134  |   -0.55 2283 |   -0.93 2624 |  -11.67 2639 |  Western Caro.
2662  Ebenezer Ogoh             =  -1.47       87  |   -0.72 2434 |   -0.76 2484 |  -25.86 3165 |  UMES
2663  Lewis Walker              =  -1.47      139  |   +0.40 1224 |   -1.87 3147 |   -1.54 1727 |  UCF
2664  Chip Brunt                =  -1.47      100  |   -1.26 2852 |   -0.22 1911 |  -23.68 3126 |  Jackson St.
2665  Nasir Whitlock            =  -1.47      217  |   -1.26 2850 |   -0.22 1912 |   +0.74 1491 |  Georgia Tech
2666  Erik Oliver-Bush          =  -1.48      246  |   -2.80 3243 |   +1.32  369 |   -6.87 2228 |  New Hampshire
2667  Josh Smith                =  -1.48      122  |   -0.69 2414 |   -0.79 2513 |   -4.03 1979 |  Duquesne
2668  Marcus Banks              =  -1.49      258  |   -0.59 2319 |   -0.90 2602 |   -8.18 2346 |  The Citadel
2669  Ethan Duncan              =  -1.49      201  |   -0.47 2215 |   -1.01 2699 |   -5.97 2143 |  California Baptist
2670  Jayden Thomas             =  -1.49      155  |   -0.16 1845 |   -1.33 2920 |  -17.73 2965 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Antonio Shannon           =  -1.49      196  |   -0.08 1755 |   -1.41 2972 |  -10.10 2516 |  Grambling
2672  Alex Kazanecki            =  -1.50      111  |   -0.95 2625 |   -0.54 2276 |   -8.31 2355 |  Delaware
2673  Jaelon Germany            =  -1.50      284  |   -1.29 2878 |   -0.21 1906 |  -10.85 2573 |  Holy Cross
2674  Vophcy Prophete           =  -1.50      163  |   -0.52 2256 |   -0.98 2672 |  -13.46 2755 |  FDU
2675  EJ Smith                  =  -1.50      128  |   +0.32 1305 |   -1.82 3133 |  -16.11 2883 |  Presbyterian
2676  Jaden Zimmerman           =  -1.51      145  |   -0.10 1773 |   -1.41 2976 |   -0.93 1655 |  Grand Canyon
2677  Danilo Jovanovich         =  -1.51      320  |   +0.14 1499 |   -1.65 3082 |  -15.53 2855 |  Milwaukee
2678  Sublime Gbiegba           =  -1.52      165  |   -0.05 1707 |   -1.47 3000 |  -11.60 2629 |  Vermont
2679  Ahmed Nedal Abdelrahman   =  -1.52      181  |   -0.21 1914 |   -1.31 2908 |  -21.38 3068 |  Texas Southern
2680  Dalman Alexander          =  -1.52      187  |   -1.21 2820 |   -0.31 2019 |  -12.80 2711 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  K'Jei Parker              =  -1.52      159  |   -1.60 3047 |   +0.09 1538 |   -9.25 2439 |  Ball St.
2682  Brandon McCreesh          =  -1.53      297  |   -1.38 2937 |   -0.14 1827 |  -15.92 2873 |  UIW
2683  Lyndell Buckingham Jr.    =  -1.53      129  |   -0.42 2144 |   -1.11 2784 |  -19.61 3018 |  Jacksonville
2684  Nathan Kirk               =  -1.53      134  |   -0.17 1858 |   -1.36 2937 |   -6.25 2174 |  Iona
2685  Cameron McNamee           =  -1.53      179  |   +0.08 1571 |   -1.62 3062 |   -8.07 2339 |  Dartmouth
2686  Robert Hinton             =  -1.53      284  |   -0.67 2402 |   -0.86 2570 |  -10.84 2571 |  Harvard
2687  Hugo Tidare               =  -1.53      231  |   -0.16 1840 |   -1.37 2945 |  -12.54 2698 |  Lipscomb
2688  Landyn Colyer             =  -1.54      192  |   -1.27 2865 |   -0.26 1963 |   -7.47 2284 |  Middle Tenn.
2689  Tameron Ferguson          =  -1.54      307  |   -0.39 2118 |   -1.15 2812 |   +3.31 1274 |  Arkansas St.
2690  Darrion Baker             =  -1.54      180  |   -1.26 2849 |   -0.29 1988 |  -10.46 2545 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Ace Talbert               =  -1.54      164  |   -1.06 2713 |   -0.48 2212 |  -15.90 2870 |  Gardner-Webb
2692  Jahki Howard              =  -1.55      235  |   +0.57 1061 |   -2.12 3195 |  -14.48 2811 |  LIU
2693  Arius Alijosius           =  -1.55      255  |   -1.88 3145 |   +0.33 1244 |  -11.10 2599 |  Holy Cross
2694  Jalen Kampen              =  -1.55      184  |   -0.08 1746 |   -1.47 3003 |  -10.71 2562 |  Central Mich.
2695  Doyel Cockrill III        =  -1.55      272  |   -0.79 2494 |   -0.76 2487 |  -12.63 2703 |  Nicholls
2696  Jake Lemelman             =  -1.55      342  |   -0.53 2263 |   -1.02 2707 |  -11.68 2640 |  Mercyhurst
2697  Declan Ryan               =  -1.55      105  |   -0.98 2650 |   -0.57 2308 |  -15.56 2856 |  Holy Cross
2698  Ace Flagg                 =  -1.55      310  |   -1.32 2901 |   -0.23 1923 |   -9.02 2422 |  Maine
2699  Mobi Ikegwuruka           =  -1.55      150  |   -0.48 2225 |   -1.07 2745 |  -11.11 2602 |  Troy
2700  Tre Norman                =  -1.55      277  |   -0.15 1831 |   -1.40 2969 |  -16.30 2895 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Gavin Welch               =  -1.56      267  |   -0.03 1692 |   -1.52 3028 |  -21.57 3077 |  Eastern Ill.
2702  Horace Simmons Jr.        =  -1.56       76  |   -1.11 2748 |   -0.44 2155 |  -23.19 3120 |  Rider
2703  Mark Brown                =  -1.56      236  |   -0.10 1770 |   -1.46 2996 |  -13.48 2757 |  Utah Tech
2704  Diego Roman               =  -1.56      192  |   -1.26 2859 |   -0.30 2005 |   -4.00 1974 |  South Alabama
2705  Jaden Vance               =  -1.56      121  |   -0.20 1896 |   -1.36 2942 |  -13.61 2767 |  UC San Diego
2706  Adam Tokpah               =  -1.56      148  |   -1.65 3067 |   +0.09 1536 |  -26.49 3173 |  Alcorn
2707  Nasir Muhammad            =  -1.57      239  |   -1.61 3050 |   +0.05 1594 |   -3.51 1926 |  Delaware St.
2708  Lucas Sekasi              =  -1.57      310  |   -0.92 2599 |   -0.64 2384 |   -7.69 2306 |  Quinnipiac
2709  Josiah Davis              =  -1.57      259  |   -1.19 2808 |   -0.38 2095 |   -7.88 2320 |  CSUN
2710  Cameron Simpson           =  -1.57      129  |   -0.71 2426 |   -0.87 2577 |  -17.99 2975 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Mason Porter-Brown        =  -1.57      152  |   -1.10 2741 |   -0.47 2202 |   -5.56 2109 |  Fla. Atlantic
2712  Jeremiah Kwarteng         =  -1.58      227  |   -1.06 2717 |   -0.51 2250 |  -10.77 2565 |  Morgan St.
2713  Kyle Grill                =  -1.58      155  |   -1.74 3092 |   +0.16 1454 |   -8.56 2382 |  Bradley
2714  Eli Greenberg             =  -1.58      178  |   -1.79 3118 |   +0.21 1380 |  -15.08 2838 |  Stonehill
2715  Zion Pipkin               =  -1.58      191  |   -1.15 2781 |   -0.43 2142 |  -10.25 2529 |  Sam Houston
2716  Trey Simmons              =  -1.58       92  |   -1.27 2864 |   -0.31 2015 |   -8.57 2384 |  Bowling Green
2717  Darren Williams           =  -1.58      222  |   -1.23 2829 |   -0.35 2063 |   -8.39 2362 |  FGCU
2718  Rich Barron               =  -1.58      127  |   -1.55 3020 |   -0.03 1681 |  -11.97 2661 |  Toledo
2719  Will Shortt               =  -1.59      151  |   -0.97 2641 |   -0.62 2362 |  -14.01 2790 |  Northern Ky.
2720  Malek Archie              =  -1.59      102  |   -0.66 2384 |   -0.93 2633 |  -22.76 3110 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Ace Meeks                 =  -1.59      131  |   -1.56 3025 |   -0.03 1682 |   -6.12 2164 |  James Madison
2722  Cam Gillus                =  -1.60      344  |   -2.28 3207 |   +0.68  852 |   -3.45 1922 |  Howard
2723  Iker Garmendia            =  -1.60      129  |   -1.57 3028 |   -0.03 1674 |  -13.03 2729 |  Elon
2724  Gavin Griffiths           =  -1.60      264  |   -0.02 1672 |   -1.58 3051 |   -6.09 2159 |  Temple
2725  Levi Beckwith             =  -1.60      178  |   -1.14 2775 |   -0.46 2181 |  -24.21 3138 |  UMES
2726  Grant Chamberlain         =  -1.60       77  |   -0.31 2020 |   -1.29 2904 |  -28.61 3201 |  ULM
2727  Mikkel Tyne               =  -1.60      180  |   -0.48 2220 |   -1.13 2796 |  -10.83 2569 |  Buffalo
2728  Oliver Sassella           =  -1.61       79  |   -1.24 2841 |   -0.36 2074 |  -15.26 2845 |  Iona
2729  Cam Cole                  =  -1.61      247  |   -2.11 3180 |   +0.50 1049 |  -12.30 2679 |  Navy
2730  Jaxson Whitaker           =  -1.61      266  |   +0.60 1041 |   -2.20 3207 |   -9.79 2491 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Dehrio McCaskill          =  -1.61      216  |   -0.93 2601 |   -0.68 2417 |  -10.22 2526 |  SIUE
2732  Greyson Uelmen            =  -1.61      269  |   +0.05 1600 |   -1.67 3085 |   -9.63 2474 |  UNI
2733  Daniel Michelini-Jackson  =  -1.62      229  |   -0.43 2160 |   -1.19 2835 |   -8.97 2420 |  A&M-Corpus Christi
2734  Chuck Hare                =  -1.62      161  |   -0.69 2413 |   -0.92 2622 |  -15.67 2861 |  Holy Cross
2735  Tycen McDaniels           =  -1.62      172  |   -0.80 2502 |   -0.82 2539 |   -7.28 2262 |  UT Arlington
2736  Griffin Barrouk           =  -1.62      285  |   +1.17  583 |   -2.79 3249 |   -5.78 2131 |  Sacred Heart
2737  Elton Smith               =  -1.62       79  |   -0.42 2148 |   -1.21 2852 |  -16.98 2931 |  ETSU
2738  Miles Goodman             =  -1.62       93  |   -0.70 2425 |   -0.92 2619 |  -12.81 2712 |  UT Arlington
2739  Chris Lockett Jr.         =  -1.63      324  |   -0.17 1861 |   -1.45 2991 |   -7.06 2245 |  Jacksonville St.
2740  Cam Ryans                 =  -1.63      227  |   -1.13 2768 |   -0.50 2234 |   -9.52 2460 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Niko Abusara              =  -1.63      137  |   -0.30 2002 |   -1.33 2921 |  -10.98 2584 |  Dartmouth
2742  Carl Parrish              =  -1.63      295  |   +0.06 1592 |   -1.69 3096 |  -11.42 2616 |  Presbyterian
2743  Ziyade Ndancky            =  -1.63      210  |   -0.64 2374 |   -0.99 2680 |  -18.12 2982 |  ULM
2744  Danny Young               =  -1.63      201  |   -1.50 3002 |   -0.13 1815 |   -9.60 2469 |  New Haven
2745  Tuscan Onuoha             =  -1.63       92  |   -1.34 2910 |   -0.29 1993 |  -26.16 3170 |  Florida A&M
2746  Jael Martin               =  -1.63      201  |   -0.64 2373 |   -0.99 2683 |   -8.83 2407 |  CSUN
2747  Sidi Gueye                =  -1.63      131  |   +0.29 1343 |   -1.92 3165 |   -4.08 1983 |  Santa Clara
2748  Jalyn Patterson           =  -1.63      277  |   -1.75 3097 |   +0.12 1505 |   -8.37 2359 |  USC Upstate
2749  Davis Bynum               =  -1.63      133  |   -1.14 2773 |   -0.49 2223 |  -23.80 3129 |  Prairie View
2750  David Burnett             =  -1.64      291  |   -0.85 2545 |   -0.78 2509 |  -11.13 2603 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Yesan Warren              =  -1.64      118  |   -1.09 2733 |   -0.55 2284 |  -15.22 2843 |  Southern Ind.
2752  Villiam Garcia Adsten     =  -1.64      152  |   -2.08 3175 |   +0.44 1117 |  -13.38 2750 |  Maine
2753  Latif Diouf               =  -1.64      188  |   -0.30 2011 |   -1.34 2924 |   -7.11 2250 |  Kent St.
2754  Damien King               =  -1.64      177  |   -1.46 2973 |   -0.19 1879 |  -15.63 2858 |  Le Moyne
2755  Chris Tshibola            =  -1.64      221  |   -1.58 3035 |   -0.06 1731 |   -4.91 2047 |  Lehigh
2756  Edir Ortiz                =  -1.65      189  |   -0.36 2084 |   -1.29 2906 |   -9.56 2465 |  Purdue Fort Wayne
2757  Jalen StClair             =  -1.65      123  |   -1.11 2747 |   -0.54 2274 |   -9.76 2485 |  Delaware St.
2758  Mazi Mosley               =  -1.66      299  |   -1.07 2719 |   -0.59 2328 |   -1.41 1711 |  LMU (CA)
2759  Kayden Fish               =  -1.66      102  |   -0.41 2138 |   -1.25 2884 |  -11.47 2621 |  Belmont
2760  Christian Matos           =  -1.66      125  |   -0.29 1996 |   -1.37 2944 |   -8.12 2342 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Dylan Warlick             =  -1.67      325  |   -0.48 2224 |   -1.18 2833 |  -13.01 2725 |  Weber St.
2762  De'Undrae Perteete        =  -1.67      130  |   -1.64 3062 |   -0.02 1672 |  -11.81 2650 |  UC Riverside
2763  Jordan Mathews            =  -1.67      143  |   -1.02 2680 |   -0.65 2386 |  -13.97 2788 |  Saint Peter's
2764  Landren Blocker           =  -1.67      125  |   -0.77 2473 |   -0.91 2606 |  -22.58 3103 |  Southeast Mo. St.
2765  ArDarius Grayson          =  -1.67      248  |   +0.09 1563 |   -1.76 3122 |  -13.55 2763 |  Weber St.
2766  Christian Barnes          =  -1.67       95  |   -1.15 2782 |   -0.52 2256 |  -16.42 2899 |  South Carolina St.
2767  Bobby Cannon              =  -1.68      155  |   -1.32 2894 |   -0.36 2076 |  -27.70 3192 |  Alcorn
2768  Josh Holloway             =  -1.68      117  |   -0.71 2428 |   -0.97 2670 |  -11.14 2604 |  Memphis
2769  Damone King               =  -1.68      180  |   -0.85 2546 |   -0.83 2549 |  -14.17 2797 |  Eastern Ky.
2770  John Broom                =  -1.69      303  |   +1.13  605 |   -2.81 3253 |   -4.97 2053 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  PJ Farmer                 =  -1.69      171  |   +0.32 1310 |   -2.00 3179 |  -16.17 2890 |  Southeast Mo. St.
2772  Jah'Likai King            =  -1.69      259  |   -0.07 1732 |   -1.62 3068 |   -8.79 2403 |  Little Rock
2773  Timeo Pons                =  -1.69      167  |   -0.03 1684 |   -1.67 3086 |  -10.92 2580 |  Abilene Christian
2774  Treyvon Maddox            =  -1.69      109  |   -0.97 2644 |   -0.72 2447 |   -5.97 2146 |  UNCW
2775  Caleb Cameron             =  -1.69      293  |   -0.62 2357 |   -1.07 2747 |  -23.69 3127 |  Mississippi Val.
2776  Alfredo Addesa            =  -1.70       86  |   -0.73 2447 |   -0.97 2668 |  -15.09 2839 |  Lehigh
2777  Riley Fox                 =  -1.70      294  |   -1.15 2777 |   -0.55 2287 |   -8.40 2363 |  Yale
2778  Ibrahim Olajuwon          =  -1.70       75  |   -1.12 2760 |   -0.58 2315 |  -32.38 3228 |  Southern U.
2779  Tom Beattie               =  -1.70      183  |   -0.04 1701 |   -1.66 3084 |   -9.80 2492 |  UC San Diego
2780  EJ McQuillan              =  -1.70       79  |   -1.35 2916 |   -0.35 2065 |  -15.09 2840 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Chase Rawlins             =  -1.70      203  |   -0.95 2621 |   -0.75 2480 |   -4.62 2026 |  UC Davis
2782  Carson Smith              =  -1.71      109  |   +0.08 1570 |   -1.79 3126 |  -17.35 2950 |  North Dakota St.
2783  Josh Dixon                =  -1.71      176  |   -0.08 1750 |   -1.63 3070 |   -7.54 2290 |  Ga. Southern
2784  Wyatt Nausadis            =  -1.71      215  |   -1.26 2853 |   -0.45 2168 |   -9.88 2503 |  American
2785  CJ Geathers               =  -1.71      130  |   +1.01  692 |   -2.72 3244 |   -3.70 1944 |  Arkansas St.
2786  Mason Abittan             =  -1.71      273  |   -0.30 2006 |   -1.41 2974 |  -12.21 2674 |  Weber St.
2787  Miles Rose                =  -1.71      155  |   +0.59 1044 |   -2.30 3220 |   -9.07 2427 |  UAlbany
2788  Amont'e Allen-Johnson     =  -1.71      282  |   -0.47 2208 |   -1.24 2880 |   -8.50 2373 |  USC Upstate
2789  Zion Walker               =  -1.72       76  |   -0.57 2308 |   -1.14 2803 |  -20.20 3037 |  Radford
2790  Jayden Williams           =  -1.72      322  |   -1.55 3018 |   -0.17 1865 |  -13.41 2752 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Phillip Tillman           =  -1.72      304  |   -1.30 2887 |   -0.42 2131 |  -17.87 2972 |  ULM
2792  Bradley Ballinger         =  -1.73       85  |   -0.26 1966 |   -1.47 2999 |  -16.60 2912 |  New Haven
2793  Omer Suljanovic           =  -1.73      109  |   -0.15 1832 |   -1.57 3048 |   -6.97 2236 |  UC Davis
2794  Ryan Williams             =  -1.73       99  |   -0.37 2093 |   -1.36 2941 |  -17.59 2958 |  Northeastern
2795  Nas Hart                  =  -1.73      205  |   -1.60 3048 |   -0.13 1818 |   -8.59 2387 |  Quinnipiac
2796  Omer Hamama               =  -1.73      124  |   -0.44 2182 |   -1.29 2903 |  -17.03 2934 |  Eastern Ky.
2797  Adrian Petkovic           =  -1.74       95  |   -0.93 2602 |   -0.80 2527 |  -11.86 2652 |  Drexel
2798  Or Ashkenazi              =  -1.74       79  |   -0.26 1967 |   -1.48 3007 |  -26.73 3179 |  Lipscomb
2799  Khalon Hudson             =  -1.74       93  |   -0.53 2257 |   -1.21 2858 |  -20.62 3053 |  Presbyterian
2800  John Awoke                =  -1.75      156  |   -0.09 1763 |   -1.66 3083 |  -11.29 2610 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Antoine Shannon           =  -1.75      128  |   -1.45 2968 |   -0.30 2010 |  -15.63 2859 |  Grambling
2802  Caleb Crawford            =  -1.75      181  |   -0.36 2089 |   -1.39 2958 |  -10.42 2541 |  Maine
2803  Je'kel Cotton             =  -1.75      111  |   +0.14 1498 |   -1.89 3154 |  -20.83 3058 |  Detroit Mercy
2804  Max Gaspa                 =  -1.75      204  |   -1.43 2962 |   -0.32 2024 |   -8.46 2368 |  Bradley
2805  Gianni Cobb               =  -1.75      249  |   -1.76 3103 |   +0.00 1636 |   -9.82 2495 |  SIUE
2806  Sean Morgan               =  -1.75      114  |   -0.54 2275 |   -1.21 2859 |  -27.50 3189 |  Stetson
2807  Spence Sims               =  -1.76      299  |   +0.23 1406 |   -1.98 3174 |   -8.06 2338 |  Winthrop
2808  Xinyi Li                  =  -1.76      105  |   -0.72 2435 |   -1.04 2723 |  -22.85 3113 |  LIU
2809  Ethan Connery             =  -1.76      203  |   +0.11 1547 |   -1.87 3146 |  -12.31 2681 |  William & Mary
2810  Martins Kilups            =  -1.76      113  |   -0.17 1856 |   -1.59 3055 |  -16.88 2925 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Dan Civello               =  -1.77      111  |   -0.66 2393 |   -1.10 2776 |  -13.33 2746 |  Dartmouth
2812  Tyrese Lacey              =  -1.77      155  |   -0.69 2412 |   -1.08 2755 |  -12.94 2722 |  Little Rock
2813  Nick Richart              =  -1.77      128  |   -0.68 2408 |   -1.09 2763 |   -9.69 2477 |  California Baptist
2814  Atuka Bakhtadze           =  -1.77      177  |   -0.58 2309 |   -1.20 2847 |   -5.77 2130 |  Kansas City
2815  Tyler Jones               =  -1.78      337  |   -1.84 3134 |   +0.06 1569 |   -6.77 2216 |  UAlbany
2816  Clarence Payia            =  -1.78      106  |   -0.79 2491 |   -0.99 2679 |  -16.27 2894 |  Green Bay
2817  Brady Kennison            =  -1.78       80  |   -0.59 2324 |   -1.19 2836 |  -17.75 2966 |  Idaho
2818  Marcus Hall               =  -1.78      349  |   -0.02 1682 |   -1.76 3119 |   -7.36 2274 |  Green Bay
2819  Rajan Roberts             =  -1.78      124  |   -0.59 2321 |   -1.20 2842 |   -6.23 2173 |  Valparaiso
2820  Ty Tabales                =  -1.79      203  |   -0.66 2387 |   -1.13 2798 |  -12.27 2677 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Ayomi Odetoyinbo          =  -1.79       85  |   -1.74 3095 |   -0.05 1703 |  -18.87 3007 |  Colgate
2822  JJ Kelly                  =  -1.79      248  |   -0.97 2643 |   -0.82 2537 |   -9.00 2421 |  UTSA
2823  Ryan Pettis               =  -1.79      134  |   -1.59 3041 |   -0.20 1894 |  -27.59 3190 |  Wagner
2824  Josh Ibukunoluwa          =  -1.79      119  |   -2.10 3178 |   +0.31 1268 |  -13.93 2782 |  Bradley
2825  Will Gerdes               =  -1.80      107  |   -0.82 2519 |   -0.98 2671 |  -17.57 2957 |  UNI
2826  KyeRon Lindsay-Martin     =  -1.80      113  |   +0.14 1500 |   -1.94 3169 |  -10.64 2554 |  UAB
2827  Cade Orness               =  -1.80      139  |   -1.88 3144 |   +0.07 1559 |  -13.55 2764 |  Mount St. Mary's
2828  Cameron Johnson           =  -1.81      263  |   -1.97 3160 |   +0.17 1443 |  -13.52 2761 |  Mercyhurst
2829  Christian Winborne        =  -1.81      199  |   -0.61 2344 |   -1.20 2845 |  -12.44 2690 |  Nicholls
2830  Leandro Gysel             =  -1.81      226  |   -1.60 3046 |   -0.20 1898 |  -13.96 2787 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Tyler Ringgold            =  -1.81      280  |   +0.02 1637 |   -1.83 3137 |   -4.31 2003 |  Tulane
2832  Oswin Erhunmwunse         =  -1.81      124  |   -0.99 2656 |   -0.82 2541 |   -4.45 2015 |  Creighton
2833  Greg Grays Jr.            =  -1.81      119  |   -0.86 2555 |   -0.95 2651 |  -21.17 3064 |  Detroit Mercy
2834  Mark Lavrenov             =  -1.81      229  |   -1.63 3059 |   -0.18 1873 |  -11.70 2642 |  New Mexico St.
2835  Dylan Anderson            =  -1.81       99  |   -1.07 2722 |   -0.74 2474 |  -22.44 3100 |  Northern Ariz.
2836  Ky Pernell                =  -1.82      105  |   -0.06 1721 |   -1.76 3118 |   -0.44 1608 |  Texas St.
2837  Joel Cwik                 =  -1.82      129  |   -1.32 2904 |   -0.49 2225 |  -18.48 2994 |  Winthrop
2838  Steele Venters            =  -1.82      222  |   -0.25 1955 |   -1.57 3047 |   -0.58 1621 |  Washington
2839  Jordan Wright             =  -1.82       96  |   -1.78 3111 |   -0.04 1695 |  -12.40 2685 |  Eastern Mich.
2840  Collin Tanner             =  -1.82       92  |   -1.14 2776 |   -0.68 2410 |  -11.80 2648 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Shay Stephens             =  -1.82      197  |   -0.64 2372 |   -1.18 2830 |  -13.37 2749 |  Western Ill.
2842  Jayden Joseph             =  -1.82      153  |   -1.28 2875 |   -0.54 2271 |  -21.63 3081 |  Florida A&M
2843  Ja'Corey Robinson         =  -1.83      194  |   -1.99 3165 |   +0.17 1440 |  -10.96 2583 |  Radford
2844  Ryan Archey               =  -1.83      141  |   -0.84 2536 |   -0.99 2684 |  -16.22 2892 |  N.C. Central
2845  KJ Tenner                 =  -1.83      313  |   -0.99 2659 |   -0.84 2562 |   -7.04 2243 |  UTSA
2846  Azmar Abdullah            =  -1.83      286  |   -0.91 2585 |   -0.93 2623 |   -4.59 2023 |  Boston U.
2847  JaJuan Nicholls           =  -1.84      203  |   -1.49 2991 |   -0.35 2055 |  -15.42 2853 |  Southern Utah
2848  Qadir Martin              =  -1.84      159  |   -0.50 2241 |   -1.34 2922 |   -8.55 2381 |  Fairfield
2849  D'Aundre Samuels          =  -1.84      188  |   -0.49 2232 |   -1.35 2934 |   -5.12 2069 |  Houston Christian
2850  Cornelius Robinson Jr.    =  -1.84      173  |   -1.27 2866 |   -0.57 2303 |  -18.25 2986 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Sebastian Hartmann        =  -1.84      220  |   -0.86 2549 |   -0.99 2678 |   -5.35 2088 |  Kansas City
2852  Alex Chaikin              =  -1.84      153  |   +0.89  796 |   -2.73 3245 |  -12.70 2707 |  UC San Diego
2853  Akira Jacobs              =  -1.84      216  |   -0.46 2197 |   -1.39 2959 |   -1.75 1758 |  Fordham
2854  Leon Horner               =  -1.85      246  |   +0.50 1124 |   -2.35 3228 |   -8.07 2340 |  Jacksonville St.
2855  Cayden Ward               =  -1.85      154  |   -0.70 2423 |   -1.15 2814 |  -16.91 2927 |  Cal Poly
2856  Wyatt Triestman           =  -1.86      147  |   -1.76 3105 |   -0.09 1773 |  -13.29 2743 |  Maine
2857  Ben Eisendrath            =  -1.86      260  |   -1.13 2763 |   -0.73 2461 |  -11.53 2626 |  Harvard
2858  Matar Diop                =  -1.86       77  |   -1.13 2771 |   -0.73 2454 |  -27.89 3193 |  Lindenwood
2859  Delang Muon               =  -1.86      202  |   -0.96 2636 |   -0.90 2599 |   -1.75 1759 |  Arkansas St.
2860  Ezenwa Nwakamma           =  -1.86      137  |   -0.62 2358 |   -1.24 2875 |  -17.15 2937 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  James Evans Jr.           =  -1.86       92  |   -1.74 3093 |   -0.12 1809 |  -16.48 2902 |  UC Riverside
2862  Seth Brown                =  -1.86      215  |   -1.39 2942 |   -0.47 2196 |  -16.48 2903 |  Gardner-Webb
2863  Aaron Bliss               =  -1.87      107  |   -0.41 2137 |   -1.46 2993 |  -21.18 3065 |  Utah Tech
2864  Ja'Caiden Cone            =  -1.87       82  |   -0.77 2479 |   -1.09 2766 |  -17.65 2959 |  South Carolina St.
2865  Darius Lopes              =  -1.87      279  |   -1.56 3023 |   -0.31 2023 |   -9.76 2487 |  Maine
2866  Isaac Palmer              =  -1.87       82  |   -0.95 2615 |   -0.93 2626 |  -25.25 3153 |  Idaho St.
2867  Halon Rawlins             =  -1.88      215  |   -1.52 3011 |   -0.35 2064 |   -5.22 2079 |  Fairfield
2868  Caleb McAbee              =  -1.88       88  |   -1.25 2842 |   -0.63 2376 |  -18.21 2984 |  Campbell
2869  Reece Hagy                =  -1.88       88  |   -1.12 2756 |   -0.76 2494 |  -15.56 2857 |  IU Indy
2870  Kobe Butler               =  -1.89       81  |   -0.78 2483 |   -1.11 2781 |  -29.58 3209 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Ryan Bewley               =  -1.89      144  |   -1.29 2877 |   -0.60 2351 |  -19.95 3029 |  LIU
2872  Jacob Wassler             =  -1.89      244  |   -0.11 1791 |   -1.78 3125 |  -11.78 2646 |  Bellarmine
2873  Hunter Caldwell           =  -1.89      201  |   -0.54 2268 |   -1.36 2936 |  -13.36 2748 |  Northern Colo.
2874  Keon Mitchell             =  -1.89      145  |   -1.28 2874 |   -0.61 2356 |  -21.85 3087 |  Norfolk St.
2875  Julius Gizzi              =  -1.90      161  |   -0.25 1952 |   -1.65 3081 |  -15.80 2867 |  Bellarmine
2876  Kaden Brown               =  -1.91      247  |   -2.29 3208 |   +0.38 1184 |  -11.66 2637 |  Southern Ind.
2877  Andrew Nagy               =  -1.91      240  |   -0.15 1834 |   -1.76 3120 |  -11.95 2658 |  North Dakota St.
2878  Ollie Engen               =  -1.92      394  |   -1.32 2900 |   -0.59 2331 |   -6.19 2168 |  UAlbany
2879  Connor Dick               =  -1.92       99  |   -1.54 3016 |   -0.38 2089 |  -22.72 3108 |  Montana
2880  Jamai Felt                =  -1.92      111  |   -1.39 2938 |   -0.54 2270 |  -16.11 2882 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Dionte Neal               =  -1.93      246  |   -0.64 2371 |   -1.29 2901 |   -9.08 2428 |  UNC Greensboro
2882  Isaiah Coleman            =  -1.93      187  |   +0.18 1453 |   -2.12 3190 |   -9.41 2452 |  UTSA
2883  Max Frazier               =  -1.93      259  |   -1.77 3110 |   -0.16 1850 |  -16.51 2907 |  Hampton
2884  Darius Livingston         =  -1.93      321  |   -1.80 3123 |   -0.14 1825 |  -14.82 2825 |  Robert Morris
2885  Magnus Entenmann          =  -1.95      196  |   -0.40 2125 |   -1.55 3039 |  -24.59 3145 |  Stetson
2886  Tafara Gapare             =  -1.95      275  |   -2.08 3173 |   +0.13 1485 |  -15.83 2868 |  Coppin St.
2887  Keziah Ekissi             =  -1.95      213  |   -0.86 2548 |   -1.10 2768 |   -8.37 2358 |  CSUN
2888  Andrej Shoshkikj          =  -1.95      184  |   -0.76 2467 |   -1.19 2840 |   +0.66 1502 |  South Fla.
2889  Marquintez Dixon          =  -1.96      125  |   -1.46 2974 |   -0.50 2236 |  -24.21 3139 |  Alabama St.
2890  Cam Estevez               =  -1.96      214  |   -1.77 3109 |   -0.19 1878 |  -27.13 3186 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Aleksa Ristic             =  -1.96      142  |   -0.79 2495 |   -1.16 2820 |  -11.63 2634 |  Belmont
2892  Assane Mbaye              =  -1.96      123  |   -1.71 3086 |   -0.24 1950 |  -25.04 3151 |  Florida A&M
2893  Elijah Crispin            =  -1.96      121  |   -2.12 3184 |   +0.16 1450 |  -20.61 3052 |  Bryant
2894  Jeromy Davis              =  -1.96      200  |   -0.57 2306 |   -1.39 2964 |   -7.96 2328 |  Ga. Southern
2895  Kevin Stubblefield Jr     =  -1.96      171  |   -1.75 3099 |   -0.22 1910 |  -11.24 2609 |  Missouri St.
2896  Trey Simpson              =  -1.97      134  |   -1.59 3043 |   -0.37 2083 |   -9.84 2497 |  Kennesaw St.
2897  Darrae Goodwin            =  -1.97      313  |   -1.46 2981 |   -0.51 2245 |  -16.47 2901 |  UIW
2898  Jon Carroll               =  -1.97      240  |   -0.89 2571 |   -1.08 2757 |   -6.12 2163 |  Drake
2899  Luke Soden                =  -1.97      272  |   +0.02 1639 |   -1.99 3178 |  -13.85 2775 |  Bucknell
2900  DaJohn Craig              =  -1.98      125  |   -1.26 2860 |   -0.71 2436 |  -15.40 2852 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Meechie White             =  -1.99      136  |   -1.05 2708 |   -0.94 2645 |   -9.41 2453 |  Indiana St.
2902  Jalen Griffith            =  -1.99      160  |   -1.20 2812 |   -0.80 2519 |  -19.74 3021 |  Eastern Wash.
2903  Jaylen Wharton            =  -2.00      120  |   -0.95 2617 |   -1.05 2728 |  -28.44 3198 |  Prairie View
2904  Xander Wedlow             =  -2.01      103  |   -1.51 3006 |   -0.50 2231 |  -25.69 3162 |  Texas Southern
2905  Cole Edelen               =  -2.01      125  |   -1.85 3138 |   -0.15 1839 |   -7.00 2241 |  Fairfield
2906  Dywane Chess              =  -2.01      263  |   -0.94 2610 |   -1.06 2734 |   -6.85 2225 |  Marist
2907  Jaylen Cross              =  -2.01      266  |   -0.95 2618 |   -1.06 2739 |   -9.61 2470 |  Coastal Carolina
2908  Coen Collier              =  -2.01      154  |   -1.87 3141 |   -0.15 1835 |  -12.48 2696 |  USC Upstate
2909  Logan Threatt             =  -2.02      124  |   -1.36 2924 |   -0.66 2396 |  -16.41 2898 |  Denver
2910  Miles Webb                =  -2.02      230  |   -0.88 2561 |   -1.15 2808 |  -10.66 2557 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Kaleb Myers               =  -2.03       83  |   -1.60 3044 |   -0.43 2137 |  -23.01 3116 |  New Hampshire
2912  Maleek Arington           =  -2.03      162  |   -0.96 2634 |   -1.07 2743 |   +0.06 1556 |  Seattle U
2913  Dylan Veillette           =  -2.03       85  |   -0.80 2503 |   -1.24 2872 |  -17.67 2960 |  Merrimack
2914  Justin McCarter           =  -2.04      147  |   -0.54 2271 |   -1.50 3022 |  -17.00 2932 |  Eastern Ky.
2915  Emil Skytta               =  -2.04      141  |   -1.78 3112 |   -0.26 1960 |  -12.99 2723 |  Portland St.
2916  KJ Greene                 =  -2.04      333  |   -0.37 2095 |   -1.67 3089 |   -3.67 1940 |  Tulane
2917  Xavier Abreu              =  -2.04      182  |   -0.16 1849 |   -1.88 3149 |   -6.88 2229 |  Col. of Charleston
2918  Eltramon Smith            =  -2.04      361  |   -0.49 2233 |   -1.56 3043 |   -4.91 2046 |  Ga. Southern
2919  Yoro Diallo               =  -2.05       79  |   -1.59 3039 |   -0.46 2185 |  -11.64 2636 |  Notre Dame
2920  Nasir Washington          =  -2.05       90  |   -1.17 2796 |   -0.88 2586 |  -30.29 3215 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Guzman Vasilic            =  -2.05      196  |   -0.24 1948 |   -1.81 3129 |  -15.96 2875 |  Cal Poly
2922  Trey Perry                =  -2.05      287  |   -1.63 3056 |   -0.43 2140 |  -10.33 2537 |  Coastal Carolina
2923  Deandre Jones             =  -2.05      147  |   -1.58 3036 |   -0.47 2204 |  -18.60 3002 |  Cleveland St.
2924  Quaran McPherson          =  -2.06      182  |   -1.26 2856 |   -0.80 2514 |  -18.90 3008 |  ULM
2925  Keith Richard             =  -2.06      260  |   -1.48 2984 |   -0.58 2320 |   -9.69 2479 |  Morgan St.
2926  Yanis Ndjonga             =  -2.06      253  |   -0.94 2607 |   -1.12 2793 |  -13.49 2758 |  Southeastern La.
2927  Zine Eddine Bedri         =  -2.06      135  |   -0.35 2072 |   -1.71 3103 |   -6.74 2212 |  San Jose St.
2928  Rocco Lamuno              =  -2.06      321  |   -1.26 2855 |   -0.80 2522 |  -13.73 2772 |  Bucknell
2929  Jamil Miller              =  -2.07      279  |   -1.41 2947 |   -0.66 2398 |  -16.31 2896 |  Eastern Wash.
2930  Anthony Igiede            =  -2.07      349  |   -0.07 1743 |   -1.99 3176 |   -8.61 2389 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Jahni Summers             =  -2.07      276  |   -1.07 2724 |   -1.00 2690 |   -6.48 2196 |  South Dakota
2932  Max Ortega                =  -2.07       85  |   -1.39 2941 |   -0.68 2415 |  -26.93 3182 |  Loyola Maryland
2933  Kevin McCarthy            =  -2.08      161  |   -0.70 2420 |   -1.38 2954 |  -15.07 2837 |  Army West Point
2934  Caleb Middleton           =  -2.08      145  |   -0.16 1839 |   -1.92 3164 |  -15.27 2846 |  Coastal Carolina
2935  Angel Montas Jr.          =  -2.09      249  |   -0.61 2342 |   -1.48 3011 |   -8.85 2409 |  Toledo
2936  Baasil Saunders           =  -2.09      229  |   -2.20 3195 |   +0.12 1503 |  -18.01 2977 |  Coppin St.
2937  Dyllan Thompson           =  -2.09      137  |   +0.12 1527 |   -2.21 3208 |  -18.45 2993 |  Weber St.
2938  Chris Arias               =  -2.09      251  |   -0.38 2110 |   -1.71 3102 |  -10.19 2524 |  Wofford
2939  Sean Blake                =  -2.09      251  |   -2.12 3182 |   +0.02 1617 |  -10.98 2585 |  Ball St.
2940  Rayzhon Bergersen         =  -2.10      143  |   -1.50 3001 |   -0.59 2332 |   -2.85 1866 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jamie Phillips Jr.        =  -2.10      280  |   +0.40 1217 |   -2.50 3234 |  -15.00 2833 |  Jacksonville
2942  Jalen Carruth             =  -2.10       87  |   +0.02 1635 |   -2.12 3193 |  -17.34 2948 |  Alabama A&M
2943  Maxime Carrio             =  -2.10       91  |   -1.29 2881 |   -0.81 2533 |  -21.47 3072 |  East Texas A&M
2944  Miles Newton              =  -2.10       85  |   -1.36 2929 |   -0.74 2468 |  -15.02 2834 |  Northeastern
2945  Adam Boyd                 =  -2.10      183  |   -1.17 2795 |   -0.93 2636 |   -8.39 2361 |  Louisiana Tech
2946  Alfred Worrell Jr.        =  -2.10      295  |   -1.18 2804 |   -0.92 2620 |  -10.32 2536 |  Morgan St.
2947  Deshawn Jean-Charles      =  -2.11      156  |   -1.11 2744 |   -1.00 2689 |  -19.53 3017 |  LIU
2948  Truman Byrne              =  -2.11      191  |   -0.57 2302 |   -1.54 3035 |  -18.30 2987 |  Lipscomb
2949  Bobby Gardner             =  -2.12      293  |   -1.36 2927 |   -0.76 2486 |  -22.25 3097 |  UMES
2950  Devin Booker              =  -2.12      223  |   -0.91 2582 |   -1.21 2855 |   -9.21 2436 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Christian Thompson        =  -2.12       76  |   -1.89 3147 |   -0.24 1940 |  -20.53 3047 |  Missouri St.
2952  Roderick Williams Jr      =  -2.12      123  |   -0.78 2485 |   -1.34 2927 |  -11.97 2660 |  South Alabama
2953  Abdullah Amzil            =  -2.12      140  |   -1.62 3052 |   -0.51 2246 |  -20.58 3051 |  Loyola Maryland
2954  Kieran Mullen             =  -2.14      130  |   -1.91 3154 |   -0.23 1932 |   -8.30 2354 |  Fla. Atlantic
2955  Andrej Acimovic           =  -2.14      162  |   -0.76 2470 |   -1.38 2946 |  -12.58 2701 |  Missouri St.
2956  Daquan Davis              =  -2.14      379  |   -1.49 2995 |   -0.65 2390 |  -14.61 2818 |  LIU
2957  Josh Baldwin              =  -2.15      202  |   -0.69 2411 |   -1.46 2992 |  -14.11 2795 |  William & Mary
2958  Eddie Placer              =  -2.15      190  |   -0.81 2512 |   -1.34 2925 |  -13.63 2769 |  North Florida
2959  Hussain Williams          =  -2.15      169  |   -1.49 2996 |   -0.66 2399 |  -17.68 2961 |  Coppin St.
2960  Jasteven Walker           =  -2.15       95  |   -1.04 2693 |   -1.12 2787 |  -29.71 3211 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Elijah Hernandez          =  -2.16       94  |   -1.18 2803 |   -0.98 2675 |  -47.43 3259 |  Ark.-Pine Bluff
2962  Jaiden Feroah             =  -2.16      286  |   -1.34 2909 |   -0.82 2538 |  -15.78 2865 |  Southern Utah
2963  Luke Jungers              =  -2.17      203  |   -1.48 2988 |   -0.69 2419 |   -8.28 2352 |  Iona
2964  Fazl Oshodi               =  -2.18      162  |   -1.16 2789 |   -1.02 2702 |   -6.64 2203 |  Marshall
2965  Nathan Amoran             =  -2.18      223  |   -1.74 3096 |   -0.44 2149 |  -14.91 2830 |  Idaho St.
2966  Olavi Suutela             =  -2.19      112  |   -0.60 2332 |   -1.59 3054 |  -15.37 2849 |  UC San Diego
2967  Justin Jones              =  -2.19      213  |   -2.13 3185 |   -0.07 1734 |  -19.73 3020 |  Norfolk St.
2968  Julien Smith              =  -2.20      100  |   -3.00 3249 |   +0.80  741 |  -18.94 3010 |  Mount St. Mary's
2969  Jordan Muller             =  -2.20      297  |   -0.21 1918 |   -1.99 3175 |   -5.97 2147 |  California Baptist
2970  Kyrell Shaw               =  -2.21      105  |   -0.88 2567 |   -1.32 2917 |  -22.43 3099 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Mike Williams             =  -2.21      279  |   -2.19 3192 |   -0.02 1665 |  -23.50 3124 |  Jackson St.
2972  Tayeshawn Cunningham-Pemb =  -2.21      220  |   -1.27 2867 |   -0.94 2641 |  -10.43 2542 |  Quinnipiac
2973  Josiah Dunham             =  -2.21      177  |   -1.35 2913 |   -0.86 2573 |  -16.72 2919 |  Southern Ind.
2974  Jayden Mott               =  -2.21      145  |   -1.50 2997 |   -0.71 2439 |  -15.51 2854 |  Central Conn. St.
2975  Kameron Tinsley           =  -2.21      267  |   -0.53 2261 |   -1.68 3094 |   -5.32 2085 |  IU Indy
2976  Ty Bevins                 =  -2.22      303  |   -0.25 1949 |   -1.97 3173 |  -17.72 2963 |  Rider
2977  Alan Gballou              =  -2.22       77  |   -1.20 2819 |   -1.01 2696 |  -28.50 3200 |  Eastern Wash.
2978  Jack Sullivan             =  -2.22      241  |   -1.11 2742 |   -1.12 2786 |  -11.36 2613 |  Yale
2979  Kam Wylie                 =  -2.23      144  |   -1.27 2863 |   -0.96 2658 |  -23.25 3123 |  Rider
2980  Jacob Daniels             =  -2.23      282  |   -0.54 2277 |   -1.69 3095 |   -9.39 2451 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Fontaine Williams, Jr.    =  -2.23      261  |   -1.01 2675 |   -1.22 2861 |  -17.79 2968 |  Southeast Mo. St.
2982  Alex Montes               =  -2.23      104  |   -1.28 2869 |   -0.96 2660 |  -24.61 3147 |  Florida A&M
2983  Mike Loughnane            =  -2.24      354  |   -0.77 2475 |   -1.47 3001 |   -6.54 2200 |  Northeastern
2984  Myles Parker              =  -2.24      152  |   -2.05 3170 |   -0.19 1881 |  -10.76 2564 |  Marist
2985  Manning Shareef           =  -2.24      167  |   -1.13 2766 |   -1.12 2788 |  -16.03 2878 |  Northern Colo.
2986  Semaj Carter              =  -2.25      100  |   -1.34 2908 |   -0.91 2609 |  -25.59 3158 |  Montana
2987  Brett Wright              =  -2.25      191  |   -0.39 2115 |   -1.86 3143 |  -13.06 2730 |  Long Beach St.
2988  Andrew Austin             =  -2.25       88  |   -1.78 3113 |   -0.47 2200 |  -32.15 3224 |  Eastern Ill.
2989  D'Andre Harrison          =  -2.25      180  |   -1.19 2806 |   -1.07 2741 |  -20.25 3040 |  Loyola Maryland
2990  Sayed Sayed               =  -2.25      141  |   -2.59 3232 |   +0.34 1231 |  -24.59 3146 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Brock Scholl              =  -2.26       97  |   -1.39 2940 |   -0.87 2578 |  -25.54 3157 |  Omaha
2992  Elijah Mitchell           =  -2.26      226  |   -1.59 3042 |   -0.67 2404 |  -23.04 3118 |  Prairie View
2993  Andrew Crawford           =  -2.26      209  |   -1.37 2931 |   -0.89 2596 |  -14.54 2815 |  Northern Colo.
2994  Dani Pounds               =  -2.26      133  |   -2.16 3187 |   -0.11 1787 |  -18.48 2995 |  Louisiana
2995  Jaylin Payne              =  -2.27       96  |   -1.26 2858 |   -1.00 2691 |  -12.85 2715 |  FIU
2996  Khalil Williams           =  -2.27      245  |   -1.39 2939 |   -0.88 2581 |  -13.90 2780 |  Le Moyne
2997  Trevor Hennig             =  -2.27      199  |   -0.99 2657 |   -1.28 2897 |   -7.04 2244 |  ETSU
2998  Brady Loughlin            =  -2.27      291  |   -1.38 2935 |   -0.89 2592 |   -6.45 2191 |  Brown
2999  Raysean Johnson           =  -2.27      142  |   -1.57 3032 |   -0.70 2427 |  -18.67 3003 |  FDU
3000  Anthony Breland           =  -2.27      159  |   -1.05 2704 |   -1.22 2865 |  -18.94 3009 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Campbell Blogg            =  -2.27       89  |   -2.69 3238 |   +0.41 1142 |  -24.49 3143 |  Northern Colo.
3002  Marsai Mason              =  -2.28      186  |   -2.16 3186 |   -0.12 1804 |  -15.06 2836 |  Lindenwood
3003  Brendan Johnson           =  -2.28      343  |   -1.81 3124 |   -0.48 2205 |  -16.57 2910 |  Coppin St.
3004  Ken Walker                =  -2.29      129  |   -0.86 2553 |   -1.43 2980 |  -17.01 2933 |  Saint Peter's
3005  Jaden Smith               =  -2.29      145  |   -1.96 3159 |   -0.34 2049 |  -17.14 2936 |  Ball St.
3006  Ty Francis                =  -2.30      271  |   -2.54 3230 |   +0.24 1359 |  -13.35 2747 |  Le Moyne
3007  Jamias Ferere             =  -2.31      154  |   +0.26 1367 |   -2.57 3239 |  -20.56 3049 |  Gardner-Webb
3008  Seth Hubbard              =  -2.32      258  |   -1.00 2663 |   -1.32 2916 |  -17.21 2942 |  Hampton
3009  Christian Jones           =  -2.32      336  |   -0.98 2652 |   -1.34 2923 |   -5.24 2080 |  UMass Lowell
3010  Marko Markovic            =  -2.32       95  |   -1.88 3146 |   -0.44 2153 |  -25.65 3161 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Kelcy Phipps              =  -2.32      238  |   -1.19 2810 |   -1.13 2799 |  -12.16 2672 |  UNC Asheville
3012  Dante Kearse              =  -2.34      195  |   -0.20 1891 |   -2.14 3199 |  -16.55 2909 |  Queens (NC)
3013  Favour Aire               =  -2.34       96  |   -1.75 3101 |   -0.59 2322 |  -29.54 3208 |  Coppin St.
3014  Emmett Marquardt          =  -2.34      260  |   -1.57 3029 |   -0.77 2498 |  -17.26 2946 |  Eastern Wash.
3015  Petar Ivancic             =  -2.34      118  |   -1.74 3094 |   -0.60 2350 |  -10.14 2521 |  CSU Bakersfield
3016  Jayden Moore              =  -2.35      169  |   -1.79 3120 |   -0.56 2294 |  -11.80 2649 |  North Dakota
3017  Luke Kearney              =  -2.35      146  |   -0.45 2193 |   -1.90 3155 |  -16.67 2915 |  Portland St.
3018  Zavier Fitch              =  -2.35      145  |   -0.72 2437 |   -1.63 3072 |  -15.32 2847 |  UNC Greensboro
3019  Camden Thompson           =  -2.36      212  |   -0.72 2439 |   -1.64 3076 |  -22.60 3104 |  Oakland
3020  Xavier Spencer            =  -2.36      232  |   -1.68 3075 |   -0.68 2409 |  -13.27 2742 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Terrence Hampton Jr.      =  -2.37      138  |   -1.28 2872 |   -1.09 2767 |  -26.18 3171 |  Alabama St.
3022  Thomas Duchamp            =  -2.37      205  |   -1.73 3089 |   -0.65 2389 |  -16.21 2891 |  East Texas A&M
3023  Titas Sargiunas           =  -2.38      283  |   -1.10 2738 |   -1.28 2898 |  -12.93 2721 |  Lipscomb
3024  Pearse McGuinn            =  -2.38      106  |   -0.11 1788 |   -2.27 3214 |  -25.77 3164 |  Stonehill
3025  Keith McKnight            =  -2.39      293  |   -0.95 2626 |   -1.43 2981 |   -9.85 2500 |  Quinnipiac
3026  DeAndre Craig             =  -2.39      283  |   -0.29 2000 |   -2.10 3189 |   -7.13 2252 |  Purdue Fort Wayne
3027  Jess Esso Essis           =  -2.39      213  |   -1.93 3156 |   -0.46 2186 |  -15.98 2876 |  Cal Poly
3028  Kendall Blue              =  -2.40      171  |   -0.63 2366 |   -1.77 3123 |   -7.90 2321 |  St. Thomas (MN)
3029  Arman Madi                =  -2.40      106  |   -1.82 3129 |   -0.58 2313 |  -22.23 3096 |  Sacramento St.
3030  Aaron Davis               =  -2.40      157  |   -2.19 3193 |   -0.21 1909 |  -21.42 3069 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Jalen Calloway            =  -2.41      217  |   -0.25 1954 |   -2.16 3201 |  -23.64 3125 |  Eastern Ill.
3032  Nassim Mashhour           =  -2.41      379  |   -0.11 1790 |   -2.30 3218 |  -20.01 3031 |  Oakland
3033  Sean Van Dorn Jr.         =  -2.42      105  |   -0.24 1940 |   -2.18 3205 |  -35.84 3241 |  Southern U.
3034  Tayshaun Wells            =  -2.42      176  |   -1.03 2686 |   -1.39 2962 |  -20.32 3042 |  Gardner-Webb
3035  John St. Germain III      =  -2.42      131  |   -2.23 3202 |   -0.19 1886 |  -20.55 3048 |  Holy Cross
3036  Saxby Sunderland          =  -2.42      195  |   -1.21 2823 |   -1.21 2854 |  -27.90 3194 |  Alcorn
3037  Aris Rodriguez            =  -2.43      177  |   -1.69 3078 |   -0.74 2471 |  -18.14 2983 |  Utah Tech
3038  Kenneth Chime             =  -2.43      207  |   -0.44 2175 |   -1.99 3177 |  -16.50 2906 |  West Ga.
3039  Kyle Morgan               =  -2.43      191  |   -0.92 2595 |   -1.51 3027 |  -14.83 2827 |  Winthrop
3040  Augustine Ekwe            =  -2.44      334  |   -1.64 3060 |   -0.80 2516 |  -13.95 2786 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jaden Schutt              =  -2.44      319  |   -1.36 2928 |   -1.08 2751 |   -8.01 2334 |  Kansas St.
3042  John Roland               =  -2.44      106  |   -0.97 2640 |   -1.47 3004 |  -23.17 3119 |  William & Mary
3043  Ethan Blackmon            =  -2.45       98  |   -1.64 3064 |   -0.80 2523 |  -18.33 2990 |  Louisiana Tech
3044  Kobe Edwards              =  -2.45       93  |   -0.91 2588 |   -1.54 3034 |  -18.51 2999 |  Col. of Charleston
3045  DeAndre Williams          =  -2.46      354  |   -0.84 2537 |   -1.61 3061 |  -10.85 2572 |  Maine
3046  Jozohn Price              =  -2.46       99  |   -0.71 2432 |   -1.74 3114 |  -27.00 3184 |  N.C. Central
3047  Ayden Carter              =  -2.48      224  |   -0.36 2087 |   -2.12 3191 |  -18.84 3006 |  Detroit Mercy
3048  Nate Fouts                =  -2.48      253  |   -1.50 3000 |   -0.98 2676 |  -14.22 2800 |  Canisius
3049  Ahmad Torrence            =  -2.48      103  |   -1.92 3155 |   -0.56 2296 |  -26.76 3180 |  Norfolk St.
3050  Sean Griffin              =  -2.49      120  |   -1.75 3098 |   -0.74 2467 |  -21.32 3067 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Jonas Zilinskas           =  -2.49      126  |   -0.74 2454 |   -1.75 3116 |  -14.20 2798 |  California Baptist
3052  Justyn Fernandez          =  -2.49      210  |   -1.58 3037 |   -0.91 2613 |   -4.02 1976 |  UAB
3053  Christian Valarezo        =  -2.49      131  |   -0.47 2206 |   -2.03 3181 |  -19.26 3014 |  West Florida
3054  Daniel Johnson            =  -2.49      230  |   -1.08 2726 |   -1.42 2978 |  -19.89 3026 |  Bethune-Cookman
3055  Jackson Seastrunk         =  -2.50      116  |   -0.72 2438 |   -1.78 3124 |  -18.38 2992 |  Bradley
3056  Royal Blue Smith          =  -2.50      122  |   -0.59 2327 |   -1.91 3159 |  -10.47 2546 |  Arkansas St.
3057  Jovan Ristic              =  -2.50      249  |   -1.76 3106 |   -0.74 2470 |  -14.45 2810 |  UMBC
3058  Quron Elliott             =  -2.51      249  |   -0.13 1805 |   -2.38 3230 |   -9.90 2506 |  Manhattan
3059  Alphonzo Billups III      =  -2.51      295  |   -0.83 2522 |   -1.68 3093 |   -6.46 2193 |  Longwood
3060  Deven Bates               =  -2.51       93  |   -1.24 2832 |   -1.28 2896 |  -18.95 3012 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Ewan Steele               =  -2.53      121  |   -2.24 3203 |   -0.29 1985 |  -25.63 3160 |  Stonehill
3062  Isaiah Dorceus            =  -2.53      129  |   -1.43 2958 |   -1.10 2771 |  -24.58 3144 |  Milwaukee
3063  Shelton Henton            =  -2.53      171  |   -0.96 2627 |   -1.58 3050 |  -11.47 2620 |  Lafayette
3064  Jordan Pennick            =  -2.54      282  |   -1.36 2926 |   -1.18 2827 |  -10.89 2578 |  Navy
3065  Rontavious Blackshear     =  -2.54      109  |   -1.50 2999 |   -1.04 2725 |  -21.62 3080 |  Niagara
3066  Joshua DeCady             =  -2.55      260  |   -1.19 2807 |   -1.36 2938 |  -12.46 2694 |  Hofstra
3067  J.C. Riley Jr.            =  -2.56       79  |   -0.43 2164 |   -2.12 3197 |  -31.76 3223 |  Norfolk St.
3068  Chase Dawson              =  -2.56      281  |   -0.43 2162 |   -2.13 3198 |  -13.21 2737 |  Morehead St.
3069  Paul McMillan IV          =  -2.56      213  |   -0.95 2620 |   -1.61 3059 |  -22.81 3112 |  Alabama St.
3070  Justin Hinds              =  -2.56      144  |   -0.94 2608 |   -1.62 3063 |  -11.61 2633 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Cortez Graham-Howard      =  -2.56      122  |   -1.18 2802 |   -1.38 2952 |  -26.62 3176 |  North Ala.
3072  Jakai Sanders             =  -2.56      209  |   -1.73 3091 |   -0.83 2551 |  -18.58 3001 |  Monmouth
3073  Devon Malcolm             =  -2.56      140  |   -3.13 3250 |   +0.56  978 |  -14.97 2832 |  UC Riverside
3074  Jo Van Buggenhout         =  -2.57       92  |   -1.51 3008 |   -1.05 2730 |  -21.65 3082 |  Sacred Heart
3075  Cam Amboree               =  -2.57      131  |   -0.94 2611 |   -1.62 3067 |  -32.46 3229 |  Southern U.
3076  Tyrell Bowles             =  -2.57      238  |   -2.48 3226 |   -0.09 1768 |  -17.13 2935 |  LIU
3077  Jayden Kelsey             =  -2.57      168  |   -1.30 2886 |   -1.27 2893 |  -12.48 2697 |  Binghamton
3078  Aaron Powell              =  -2.58      198  |   -2.35 3214 |   -0.23 1920 |  -16.58 2911 |  Weber St.
3079  Papa Kounta               =  -2.58       87  |   -1.06 2714 |   -1.52 3029 |  -22.52 3102 |  UAlbany
3080  Roman Miller              =  -2.59       77  |   -0.92 2594 |   -1.67 3088 |  -37.66 3247 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Dom Clay                  =  -2.60      158  |   -2.18 3191 |   -0.43 2145 |  -17.72 2964 |  Lindenwood
3082  Jacoi Hutchinson          =  -2.61      280  |   -1.43 2959 |   -1.17 2824 |  -11.57 2628 |  Troy
3083  Rocco Awad                =  -2.61      212  |   -2.64 3235 |   +0.03 1605 |  -18.83 3004 |  NJIT
3084  Trenton Walters           =  -2.62       94  |   -1.79 3122 |   -0.83 2545 |  -26.81 3181 |  Niagara
3085  Tybo Bailey               =  -2.62      196  |   -1.49 2992 |   -1.13 2797 |  -16.72 2920 |  Southeastern La.
3086  Jamyron Keller            =  -2.62      170  |   -1.60 3045 |   -1.02 2704 |  -16.50 2905 |  Louisiana
3087  Chandler Davis            =  -2.62      149  |   -1.87 3143 |   -0.75 2478 |  -25.69 3163 |  Florida A&M
3088  DJ Davis                  =  -2.63      172  |   -1.14 2772 |   -1.49 3018 |  -27.18 3187 |  Jackson St.
3089  Ibrahima Traore           =  -2.64      229  |   -2.27 3206 |   -0.36 2078 |  -12.00 2662 |  Morgan St.
3090  Shaedon Simpson           =  -2.64      104  |   -1.49 2990 |   -1.15 2809 |  -21.93 3088 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Victor Vanderstraeten     =  -2.65      379  |   -1.26 2847 |   -1.39 2965 |  -14.37 2807 |  NJIT
3092  Chol Machot               =  -2.65      111  |   -1.76 3104 |   -0.89 2597 |   -7.99 2332 |  Georgetown
3093  Devon Arlington           =  -2.66      208  |   -2.11 3179 |   -0.55 2285 |  -16.92 2928 |  Stonehill
3094  Bahsil Laster             =  -2.66      291  |   -1.53 3013 |   -1.13 2795 |  -18.05 2979 |  Norfolk St.
3095  Nick Jones                =  -2.67      190  |   -0.91 2590 |   -1.75 3117 |  -18.31 2989 |  LSU New Orleans
3096  Cham Okey                 =  -2.67      213  |   -1.20 2817 |   -1.47 3005 |  -16.62 2913 |  LSU New Orleans
3097  Makoi Mabor Makoi         =  -2.68      224  |   -1.57 3031 |   -1.10 2773 |  -16.25 2893 |  Mercer
3098  Derrian Ford              =  -2.68      263  |   -0.36 2081 |   -2.32 3224 |   -8.96 2418 |  Temple
3099  Josiah Coleman            =  -2.68      273  |   -3.36 3256 |   +0.68  853 |   -9.96 2509 |  New Hampshire
3100  Nigel Thomas              =  -2.70      126  |   -1.46 2975 |   -1.24 2878 |  -35.30 3239 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Trent Edwards             =  -2.71      284  |   -2.74 3241 |   +0.03 1611 |  -11.91 2655 |  Morgan St.
3102  Victor Ezeh               =  -2.72      228  |   -1.85 3136 |   -0.88 2583 |  -24.06 3134 |  UMES
3103  Daniel Ntambwe            =  -2.73      163  |   -1.34 2911 |   -1.39 2960 |  -25.48 3156 |  Eastern Ill.
3104  Michael Collins           =  -2.74      143  |   -1.12 2761 |   -1.62 3064 |   -6.41 2183 |  Lamar University
3105  Jhace Johnson             =  -2.74      196  |   -1.66 3071 |   -1.08 2756 |  -14.11 2794 |  Central Conn. St.
3106  Antonio Baker Jr.         =  -2.75       96  |   -0.72 2433 |   -2.03 3182 |  -37.50 3244 |  Florida A&M
3107  Braylon Jackson           =  -2.75       75  |   -1.64 3061 |   -1.11 2783 |  -28.23 3196 |  South Carolina St.
3108  Warren Marshall IV        =  -2.76      260  |   -1.05 2703 |   -1.71 3101 |  -21.54 3076 |  Oakland
3109  Isaiah Griffin            =  -2.77      287  |   -1.42 2955 |   -1.35 2931 |  -23.03 3117 |  UMES
3110  Aaron Hall                =  -2.77       93  |   -2.08 3172 |   -0.69 2421 |  -37.59 3245 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Devin Dinkins             =  -2.78      124  |   -1.69 3079 |   -1.09 2761 |  -14.52 2813 |  Delaware
3112  Jude Haigh                =  -2.78      141  |   -1.31 2891 |   -1.47 3002 |  -22.64 3106 |  Holy Cross
3113  Carlos Lopez              =  -2.78       76  |   -0.87 2559 |   -1.91 3161 |  -30.34 3216 |  Hofstra
3114  Dramane Camara            =  -2.79      194  |   -1.19 2809 |   -1.60 3058 |  -21.50 3074 |  Norfolk St.
3115  Geon Hutchins             =  -2.79      165  |   -1.99 3164 |   -0.80 2520 |  -16.95 2929 |  UNI
3116  Sebastien Emenalo         =  -2.81      156  |   -1.68 3076 |   -1.12 2794 |  -24.15 3137 |  Loyola Maryland
3117  JJ Starling               =  -2.81      222  |   -1.63 3055 |   -1.18 2832 |  -13.87 2777 |  Buffalo
3118  Noah Limol                =  -2.82      117  |   -1.99 3163 |   -0.83 2548 |  -20.06 3034 |  Mount St. Mary's
3119  Kedrick Osby              =  -2.82      219  |   -1.75 3100 |   -1.07 2742 |  -17.88 2973 |  LSU New Orleans
3120  Langston Reynolds         =  -2.82      254  |   -1.89 3151 |   -0.93 2635 |  -13.64 2770 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Jordan Lowery             =  -2.82      173  |   -1.10 2737 |   -1.73 3111 |  -20.79 3057 |  Cleveland St.
3122  Jermaine Coleman          =  -2.83      109  |   -1.45 2972 |   -1.38 2947 |  -24.15 3136 |  Youngstown St.
3123  London Maiden             =  -2.83      215  |   -2.22 3200 |   -0.60 2352 |  -20.99 3061 |  Detroit Mercy
3124  Anton Safin               =  -2.84       86  |   -1.35 2918 |   -1.48 3014 |  -23.22 3122 |  California Baptist
3125  Tayvion Tangiora          =  -2.84       96  |   -1.65 3065 |   -1.19 2839 |  -26.55 3174 |  Morehead St.
3126  Ta'Zir Smith              =  -2.84      249  |   -2.27 3205 |   -0.57 2306 |  -17.80 2969 |  Robert Morris
3127  Keenan Garner             =  -2.84      276  |   -0.18 1867 |   -2.66 3242 |  -12.31 2680 |  Central Mich.
3128  Caden Hawkins             =  -2.86       82  |   -1.03 2692 |   -1.83 3136 |  -20.68 3055 |  Southern Ill.
3129  Tanner Cuff               =  -2.86      154  |   -1.36 2922 |   -1.51 3025 |  -10.60 2553 |  Hawaii
3130  Armari Carraway           =  -2.87      108  |   -0.96 2637 |   -1.91 3158 |  -28.12 3195 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Jayme Mitchell Jr.        =  -2.88      153  |   -2.60 3233 |   -0.28 1982 |  -22.17 3095 |  Hampton
3132  Michael Wilson Jr.        =  -2.89      353  |   -1.70 3083 |   -1.19 2837 |  -13.15 2735 |  Canisius
3133  Jaden Ellis               =  -2.89      125  |   -1.41 2951 |   -1.48 3013 |  -18.50 2997 |  Army West Point
3134  Godswill Erheriene        =  -2.90      295  |   -1.02 2677 |   -1.88 3151 |  -18.83 3005 |  UIW
3135  Denver Anglin             =  -2.90      311  |   -0.69 2418 |   -2.20 3206 |   -8.29 2353 |  Merrimack
3136  Tanner Vogel              =  -2.90      203  |   -0.38 2105 |   -2.52 3235 |  -28.86 3203 |  Eastern Ill.
3137  Khayri Dunn               =  -2.91      193  |   -0.60 2333 |   -2.31 3221 |  -17.15 2939 |  UNC Asheville
3138  Mark Butler               =  -2.92      309  |   -1.23 2828 |   -1.68 3092 |  -20.40 3044 |  Rider
3139  Chris Eagan               =  -2.92       80  |   -1.53 3012 |   -1.39 2963 |  -26.93 3183 |  American
3140  Daveyon Lydner            =  -2.92      116  |   -1.51 3004 |   -1.41 2973 |  -26.62 3177 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Willie Foster             =  -2.93      223  |   -1.52 3009 |   -1.41 2971 |  -16.12 2885 |  Northern Ky.
3142  Gideon Ekukwai            =  -2.94      153  |   -1.06 2716 |   -1.88 3150 |  -13.59 2765 |  Delaware St.
3143  Tyler Spratt              =  -2.95      258  |   -1.56 3026 |   -1.39 2961 |  -20.57 3050 |  Detroit Mercy
3144  JR Bartelus               =  -2.95      168  |   -2.47 3225 |   -0.48 2211 |  -21.44 3070 |  North Florida
3145  Ace Valentine             =  -2.97      213  |   -1.04 2695 |   -1.93 3168 |  -21.60 3079 |  Robert Morris
3146  Tai Hamilton              =  -2.97      102  |   -1.75 3102 |   -1.22 2864 |  -27.25 3188 |  Winthrop
3147  Drey Carter               =  -2.98      178  |   -0.19 1882 |   -2.78 3248 |  -22.09 3092 |  North Ala.
3148  B.J. Davis-Ray            =  -2.98      301  |   -2.04 3169 |   -0.94 2642 |  -11.49 2622 |  Northern Ky.
3149  Jah-Mel Bruce             =  -3.00      184  |   -1.44 2967 |   -1.56 3044 |  -20.35 3043 |  Nicholls
3150  James Dyson-Merwe         =  -3.02       89  |   -1.47 2982 |   -1.55 3041 |  -24.39 3142 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Steven Huan               =  -3.02       81  |   -2.45 3224 |   -0.57 2307 |  -33.16 3233 |  UMBC
3152  Xavier Istomin-Monroe     =  -3.02      148  |   -0.99 2658 |   -2.03 3183 |  -28.73 3202 |  Detroit Mercy
3153  Kaden Rickard             =  -3.04      141  |   -1.43 2956 |   -1.61 3060 |   -9.87 2501 |  Kennesaw St.
3154  Jordan Skyers             =  -3.05      311  |   -1.46 2979 |   -1.59 3056 |  -18.50 2998 |  Norfolk St.
3155  Anthony Arrington, Jr.    =  -3.06      263  |   -1.33 2906 |   -1.72 3109 |  -13.11 2733 |  Mount St. Mary's
3156  Christian Richardson      =  -3.06      147  |   -1.24 2836 |   -1.82 3132 |  -38.70 3248 |  Alcorn
3157  Kahlil Singleton          =  -3.07      264  |   -1.59 3040 |   -1.48 3009 |  -16.66 2914 |  LSU New Orleans
3158  AJ Dent                   =  -3.07      308  |   -2.66 3237 |   -0.40 2114 |  -14.92 2831 |  Nicholls
3159  Cole Farrell              =  -3.07      211  |   -1.95 3158 |   -1.12 2791 |  -16.10 2881 |  Niagara
3160  Deraje Agbaosi            =  -3.08      269  |   -2.54 3231 |   -0.54 2272 |  -16.82 2922 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Jason Kimbrough Jr.       =  -3.08      267  |   -0.77 2478 |   -2.31 3222 |  -23.21 3121 |  Texas Southern
3162  Khalil Badru              =  -3.09      203  |   -0.38 2108 |   -2.71 3243 |  -14.39 2808 |  Vermont
3163  Tymias Williams           =  -3.09      313  |   -1.65 3069 |   -1.44 2985 |  -26.20 3172 |  Mississippi Val.
3164  Sadiku Ibine Ayo          =  -3.10      164  |   -1.38 2934 |   -1.72 3106 |  -14.91 2829 |  Iona
3165  Jacen Holloway            =  -3.11      313  |   -2.49 3227 |   -0.62 2364 |   -8.96 2419 |  Army West Point
3166  Teon Tindal               =  -3.13      116  |   -1.29 2885 |   -1.84 3139 |  -22.11 3093 |  South Carolina St.
3167  Matt Anglo                =  -3.14      132  |   -1.01 2676 |   -2.12 3196 |  -34.28 3236 |  Mississippi Val.
3168  Justin Page               =  -3.14      167  |   -0.66 2389 |   -2.48 3233 |  -32.18 3226 |  Southern U.
3169  Geoff Sprouse             =  -3.16      294  |   -1.89 3150 |   -1.27 2892 |  -15.95 2874 |  Mercyhurst
3170  Devin Ceaser              =  -3.17      209  |   -2.72 3239 |   -0.45 2172 |  -17.22 2943 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Khalil Farmer             =  -3.17      330  |   -1.26 2851 |   -1.92 3163 |  -19.97 3030 |  Rider
3172  Rob Diaz III              =  -3.19      293  |   -1.16 2792 |   -2.02 3180 |  -13.33 2745 |  North Dakota St.
3173  Ben Kalonji               =  -3.19      192  |   -2.37 3217 |   -0.82 2543 |  -21.67 3083 |  Chicago St.
3174  Kehlin Farooq             =  -3.20      231  |   -0.40 2124 |   -2.80 3252 |  -25.38 3155 |  Texas Southern
3175  Zach Kraft                =  -3.21      234  |   -0.96 2628 |   -2.25 3212 |  -10.81 2568 |  North Dakota
3176  Lance Stone               =  -3.21      221  |   -1.51 3005 |   -1.70 3099 |  -22.28 3098 |  Detroit Mercy
3177  Vince Buzelis             =  -3.22      311  |   -1.40 2946 |   -1.82 3135 |   -9.06 2423 |  South Dakota
3178  Caleb Williams            =  -3.23      226  |   -1.08 2729 |   -2.15 3200 |  -20.05 3033 |  Jacksonville
3179  Dorian McMillian          =  -3.24      310  |   -2.94 3247 |   -0.30 2006 |  -24.05 3133 |  Jackson St.
3180  Gabe Pickens              =  -3.24      107  |   -1.29 2879 |   -1.95 3172 |  -26.16 3169 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Nathan Ojukwu             =  -3.24      130  |   -0.90 2578 |   -2.34 3227 |  -26.03 3167 |  Northwestern St.
3182  Luke Mayberry             =  -3.26      138  |   -2.39 3220 |   -0.87 2576 |  -22.93 3115 |  Navy
3183  Jinwoo Kim                =  -3.27      303  |   -1.58 3034 |   -1.70 3097 |  -14.65 2821 |  Navy
3184  Taj Bryant                =  -3.28      200  |   -3.30 3253 |   +0.02 1626 |  -31.26 3219 |  Wagner
3185  Mario Tatum, Jr.          =  -3.29      343  |   -1.44 2966 |   -1.85 3141 |  -15.71 2862 |  NJIT
3186  Jackson Skipper           =  -3.30      157  |   -1.35 2914 |   -1.95 3171 |  -24.37 3140 |  Gardner-Webb
3187  Mike James                =  -3.30      169  |   -1.43 2960 |   -1.86 3145 |  -29.59 3210 |  Alabama St.
3188  Cahmai Crosby             =  -3.30      228  |   -2.08 3176 |   -1.22 2863 |  -19.77 3022 |  Omaha
3189  Chas Lewless              =  -3.32      220  |   -1.87 3142 |   -1.44 2987 |  -18.04 2978 |  West Ga.
3190  Braylon Johnson           =  -3.37      174  |   -0.75 2462 |   -2.61 3241 |  -42.99 3255 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Kaden Stuckey             =  -3.38      139  |   -1.33 2905 |   -2.05 3184 |  -29.02 3204 |  Le Moyne
3192  John Kelly                =  -3.39      234  |   -2.35 3215 |   -1.04 2724 |  -20.65 3054 |  NJIT
3193  Chris Fields Jr.          =  -3.40      385  |   -0.95 2613 |   -2.45 3232 |  -21.95 3089 |  Oakland
3194  Darrion Sutton            =  -3.40      190  |   -1.11 2746 |   -2.29 3217 |  -25.31 3154 |  Southeast Mo. St.
3195  Deondrea Lindsey          =  -3.42      159  |   -2.06 3171 |   -1.36 2943 |  -21.07 3062 |  Tennessee St.
3196  Tristen Wilson            =  -3.42      307  |   -2.61 3234 |   -0.82 2536 |  -15.38 2850 |  Holy Cross
3197  Juaquin Dixon             =  -3.42      150  |   -2.27 3204 |   -1.16 2816 |  -24.04 3132 |  West Ga.
3198  Rex Stirling              =  -3.43      117  |   -1.76 3107 |   -1.67 3091 |  -33.31 3234 |  Jacksonville
3199  Clarence Massamba         =  -3.45      207  |   -1.57 3027 |   -1.88 3153 |  -10.05 2514 |  UC Davis
3200  Nicholas McLean           =  -3.45      177  |   -1.34 2907 |   -2.12 3192 |  -20.25 3041 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Calvin Sirmans            =  -3.48      248  |   -1.25 2844 |   -2.23 3211 |  -32.58 3230 |  Alcorn
3202  Jalen Brown               =  -3.52      187  |   -2.02 3167 |   -1.50 3021 |  -21.83 3086 |  Montana
3203  Elijah Elliott            =  -3.53      190  |   -1.62 3053 |   -1.91 3160 |  -20.11 3036 |  North Florida
3204  Josh Powell               =  -3.53      148  |   -1.79 3116 |   -1.75 3115 |  -36.80 3242 |  Alcorn
3205  Devin Davenport           =  -3.53      119  |   -2.17 3190 |   -1.36 2940 |  -40.57 3250 |  Eastern Ill.
3206  Tajae Jones               =  -3.54      148  |   -2.64 3236 |   -0.90 2598 |  -37.18 3243 |  Wagner
3207  Andre Pasha               =  -3.54      298  |   -2.43 3222 |   -1.10 2774 |  -14.78 2824 |  Bryant
3208  Davius Loury              =  -3.54      137  |   -2.34 3213 |   -1.20 2843 |  -29.81 3212 |  Chicago St.
3209  LeBron Thomas             =  -3.56       89  |   -2.03 3168 |   -1.53 3031 |  -31.43 3221 |  Green Bay
3210  Grant Whitaker            =  -3.59      132  |   -1.03 2684 |   -2.57 3237 |  -28.29 3197 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Nikk Williams             =  -3.60      175  |   -3.15 3251 |   -0.44 2158 |  -32.16 3225 |  Jackson St.
3212  Eddie Cooke III           =  -3.60      203  |   -3.51 3258 |   -0.09 1767 |  -22.51 3101 |  Robert Morris
3213  Juok Riak                 =  -3.63      131  |   -1.31 2892 |   -2.31 3223 |  -29.46 3206 |  Southern Utah
3214  Jahmari Hamilton-Brown    =  -3.69      143  |   -1.98 3161 |   -1.71 3105 |  -48.86 3261 |  Ark.-Pine Bluff
3215  James Jones               =  -3.70      194  |   -2.22 3199 |   -1.48 3008 |  -17.79 2967 |  Central Conn. St.
3216  Ries Naugle               =  -3.70      309  |   -2.21 3197 |   -1.49 3017 |  -12.42 2689 |  USC Upstate
3217  Tory James Jr.            =  -3.72      204  |   -1.79 3121 |   -1.93 3167 |  -31.26 3218 |  Mississippi Val.
3218  Aidan Richard             =  -3.74      320  |   -3.25 3252 |   -0.49 2219 |  -15.80 2866 |  Holy Cross
3219  Brandon Weston            =  -3.75      217  |   -1.58 3038 |   -2.17 3203 |  -17.18 2940 |  Southern Miss.
3220  Danny Stephens            =  -3.75      212  |   -2.38 3218 |   -1.38 2953 |  -17.34 2949 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Micah Bell                =  -3.76      188  |   -2.36 3216 |   -1.40 2968 |  -29.37 3205 |  Prairie View
3222  Kean Webb                 =  -3.76      160  |   -2.00 3166 |   -1.76 3121 |  -23.71 3128 |  UAlbany
3223  Braylhan Thomas           =  -3.76      177  |   -2.16 3189 |   -1.60 3057 |  -34.56 3237 |  Alcorn
3224  Flash Burton              =  -3.79      276  |   -2.33 3211 |   -1.46 2994 |  -17.70 2962 |  UMBC
3225  Everett Barnes            =  -3.80      144  |   -2.38 3219 |   -1.42 2979 |  -30.03 3213 |  Loyola Maryland
3226  Rayvon Griffith           =  -3.84      194  |   -0.27 1974 |   -3.57 3260 |  -21.58 3078 |  Cleveland St.
3227  Trenton Ruth              =  -3.85      210  |   -2.23 3201 |   -1.62 3065 |  -21.71 3084 |  Stonehill
3228  Alvin Cole                =  -3.90      220  |   -2.97 3248 |   -0.93 2639 |  -29.46 3207 |  UMES
3229  Killian Gribben           =  -3.91      169  |   -2.45 3223 |   -1.46 2998 |  -23.84 3130 |  Maine
3230  Jesse Mcintosh            =  -3.92      163  |   -0.43 2159 |   -3.49 3259 |  -24.39 3141 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Ralph Martino Jr.         =  -3.93      151  |   -2.29 3209 |   -1.64 3075 |  -31.56 3222 |  Florida A&M
3232  Dayjaun Anderson          =  -4.03      369  |   -1.29 2883 |   -2.73 3246 |  -20.42 3045 |  ULM
3233  MACALEAB.RICH             =  -4.06      140  |   -2.33 3212 |   -1.73 3112 |  -46.61 3257 |  Ark.-Pine Bluff
3234  Ben Pearce                =  -4.08      324  |   -2.19 3194 |   -1.88 3152 |  -13.60 2766 |  Manhattan
3235  Carter Berg-McLean        =  -4.10      235  |   -2.16 3188 |   -1.94 3170 |  -22.74 3109 |  Loyola Maryland
3236  Jahseem Felton            =  -4.10      136  |   -1.85 3137 |   -2.25 3213 |  -40.98 3253 |  Alcorn
3237  Daniel Dormu              =  -4.11      190  |   -1.83 3130 |   -2.29 3216 |  -33.49 3235 |  Southern U.
3238  Josh Pratt                =  -4.14      217  |   -2.22 3198 |   -1.92 3166 |   -9.60 2468 |  Columbia
3239  Treven Raymon             =  -4.15      148  |   -2.51 3229 |   -1.64 3078 |  -22.68 3107 |  South Carolina St.
3240  CJ Smith                  =  -4.22      257  |   -1.64 3063 |   -2.57 3238 |  -41.34 3254 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Drew McKenna              =  -4.23      215  |   -3.78 3260 |   -0.45 2178 |  -18.52 3000 |  New Hampshire
3242  Preist Ryan               =  -4.27      329  |   -2.89 3246 |   -1.38 2948 |  -15.91 2872 |  Canisius
3243  Trey Thomas               =  -4.29      253  |   -2.11 3181 |   -2.18 3204 |  -32.34 3227 |  Alcorn
3244  Bryce Baker               =  -4.31      359  |   -1.04 2694 |   -3.27 3257 |  -22.14 3094 |  Rider
3245  Malek Robinson            =  -4.32      281  |   -2.49 3228 |   -1.83 3138 |  -20.86 3059 |  Chicago St.
3246  Pavle Stosic              =  -4.33      140  |   -1.53 3015 |   -2.80 3251 |  -30.38 3217 |  FDU
3247  Karris Bilal              =  -4.42      317  |   -2.78 3242 |   -1.64 3074 |  -24.76 3148 |  Texas Southern
3248  Jai’chaunn Hayes          =  -4.44      288  |   -2.08 3174 |   -2.36 3229 |  -40.83 3251 |  Ark.-Pine Bluff
3249  Gabriel Martinez          =  -4.44      264  |   -1.89 3149 |   -2.55 3236 |  -31.31 3220 |  Mississippi Val.
3250  Jaden Miller              =  -4.45      154  |   -1.20 2818 |   -3.25 3256 |  -40.95 3252 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Patrick O'Brien           =  -4.58      193  |   -3.73 3259 |   -0.85 2564 |  -26.03 3168 |  Bucknell
3252  Marqueas Bell             =  -4.62      217  |   -1.78 3115 |   -2.83 3254 |  -25.89 3166 |  Southeast Mo. St.
3253  Jaden Kempson             =  -4.83      287  |   -3.34 3254 |   -1.50 3020 |  -26.62 3175 |  Florida A&M
3254  Markus Blackwell          =  -4.85      111  |   -3.37 3257 |   -1.48 3010 |  -46.05 3256 |  Eastern Ill.
3255  Saadiq Moore              =  -4.89      215  |   -2.83 3245 |   -2.06 3186 |  -32.80 3232 |  UMES
3256  Jalen Tatum               =  -4.93      370  |   -2.81 3244 |   -2.12 3194 |  -39.60 3249 |  Ark.-Pine Bluff
3257  Clinton Efinda            =  -4.98      335  |   -2.12 3183 |   -2.87 3255 |  -16.97 2930 |  Canisius
3258  Ma'Kye Taylor             =  -5.04      222  |   -3.34 3255 |   -1.70 3098 |  -37.61 3246 |  Alcorn
3259  Daisean Williford         =  -5.08      267  |   -2.31 3210 |   -2.77 3247 |  -27.68 3191 |  Florida A&M
3260  Kalli Johnson             =  -5.16      211  |   -1.83 3131 |   -3.33 3258 |  -46.81 3258 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Creed Williamson          =  -7.59      323  |   -3.84 3261 |   -3.74 3261 |  -48.06 3260 |  Ark.-Pine Bluff
```
